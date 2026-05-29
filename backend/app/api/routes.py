import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.config import get_settings
from app.db.session import get_db
from app.models import Alert, CoinMarket, Holding, NewsItem, Portfolio, Trade
from app.schemas.api import AlertCreate, AlertView, Coin, News, PortfolioView, Signal, TradeRequest
from app.services.market_data import refresh_markets, refresh_news
from app.services.signals import SignalInput, build_signal

router = APIRouter(prefix="/api")


def _coin_to_schema(coin: CoinMarket) -> Coin:
    return Coin(
        symbol=coin.symbol,
        name=coin.name,
        coingecko_id=coin.coingecko_id,
        price=coin.price,
        change_24h=coin.change_24h,
        change_7d=coin.change_7d,
        volume=coin.volume,
        market_cap=coin.market_cap,
        sparkline=json.loads(coin.sparkline or "[]"),
        updated_at=coin.updated_at,
    )


async def _ensure_markets(db: Session) -> list[CoinMarket]:
    markets = db.query(CoinMarket).order_by(CoinMarket.symbol).all()
    if not markets:
        markets = await refresh_markets(db)
    return markets


@router.get("/coins", response_model=list[Coin])
async def get_coins(db: Session = Depends(get_db)):
    markets = await refresh_markets(db)
    return [_coin_to_schema(coin) for coin in markets]


@router.get("/coins/{symbol}", response_model=Coin)
async def get_coin(symbol: str, db: Session = Depends(get_db)):
    await _ensure_markets(db)
    coin = db.query(CoinMarket).filter(CoinMarket.symbol == symbol.upper()).one_or_none()
    if not coin:
        raise HTTPException(status_code=404, detail="Coin not tracked")
    return _coin_to_schema(coin)


@router.get("/news", response_model=list[News])
async def get_news(db: Session = Depends(get_db)):
    await refresh_news(db)
    return db.query(NewsItem).order_by(NewsItem.published_at.desc()).limit(50).all()


@router.get("/signals", response_model=list[Signal])
async def get_signals(db: Session = Depends(get_db)):
    markets = await _ensure_markets(db)
    if not db.query(NewsItem).first():
        await refresh_news(db)
    signals = []
    for coin in markets:
        news = db.query(NewsItem).filter(NewsItem.symbol == coin.symbol).order_by(NewsItem.published_at.desc()).limit(10).all()
        avg_score = sum(n.sentiment_score for n in news) / len(news) if news else 0
        sentiment = "positive" if avg_score > 0.15 else "negative" if avg_score < -0.15 else "neutral"
        signals.append(build_signal(SignalInput(coin.symbol, coin.change_24h, coin.volume, coin.market_cap, sentiment, avg_score)))
    return signals


def _portfolio(db: Session) -> Portfolio:
    settings = get_settings()
    portfolio = db.query(Portfolio).first()
    if not portfolio:
        portfolio = Portfolio(cash_balance=settings.default_paper_balance)
        db.add(portfolio)
        db.commit()
        db.refresh(portfolio)
    return portfolio


def _market_price(db: Session, symbol: str) -> float:
    coin = db.query(CoinMarket).filter(CoinMarket.symbol == symbol.upper()).one_or_none()
    if not coin:
        raise HTTPException(status_code=404, detail="Coin not tracked")
    return coin.price


@router.post("/paper-trade/buy", response_model=PortfolioView)
async def paper_buy(order: TradeRequest, db: Session = Depends(get_db)):
    await _ensure_markets(db)
    symbol = order.symbol.upper()
    price = _market_price(db, symbol)
    notional = price * order.quantity
    portfolio = _portfolio(db)
    if notional > portfolio.cash_balance:
        raise HTTPException(status_code=400, detail="Paper balance is insufficient. This is simulation only; reduce size.")
    holding = db.query(Holding).filter(Holding.portfolio_id == portfolio.id, Holding.symbol == symbol).one_or_none()
    if not holding:
        holding = Holding(portfolio_id=portfolio.id, symbol=symbol, quantity=0, average_cost=0)
        db.add(holding)
    new_qty = holding.quantity + order.quantity
    holding.average_cost = ((holding.quantity * holding.average_cost) + notional) / new_qty
    holding.quantity = new_qty
    portfolio.cash_balance -= notional
    db.add(Trade(symbol=symbol, side="buy", quantity=order.quantity, price=price, notional=notional))
    db.commit()
    return await portfolio_view(db)


@router.post("/paper-trade/sell", response_model=PortfolioView)
async def paper_sell(order: TradeRequest, db: Session = Depends(get_db)):
    await _ensure_markets(db)
    symbol = order.symbol.upper()
    price = _market_price(db, symbol)
    portfolio = _portfolio(db)
    holding = db.query(Holding).filter(Holding.portfolio_id == portfolio.id, Holding.symbol == symbol).one_or_none()
    if not holding or holding.quantity < order.quantity:
        raise HTTPException(status_code=400, detail="Not enough paper holdings to sell. No real exchange order was placed.")
    notional = price * order.quantity
    portfolio.cash_balance += notional
    portfolio.realized_pnl += (price - holding.average_cost) * order.quantity
    holding.quantity -= order.quantity
    db.add(Trade(symbol=symbol, side="sell", quantity=order.quantity, price=price, notional=notional))
    db.commit()
    return await portfolio_view(db)


@router.get("/paper-trade/portfolio", response_model=PortfolioView)
async def portfolio_view(db: Session = Depends(get_db)):
    await _ensure_markets(db)
    portfolio = _portfolio(db)
    holdings = []
    total = portfolio.cash_balance
    for holding in portfolio.holdings:
        current_price = _market_price(db, holding.symbol)
        market_value = current_price * holding.quantity
        total += market_value
        holdings.append({
            "symbol": holding.symbol,
            "quantity": holding.quantity,
            "average_cost": holding.average_cost,
            "current_price": current_price,
            "market_value": market_value,
            "unrealized_pnl": (current_price - holding.average_cost) * holding.quantity,
        })
    trades = [
        {"symbol": t.symbol, "side": t.side, "quantity": t.quantity, "price": t.price, "notional": t.notional, "created_at": t.created_at.isoformat()}
        for t in db.query(Trade).order_by(Trade.created_at.desc()).limit(20).all()
    ]
    return {"cash_balance": portfolio.cash_balance, "realized_pnl": portfolio.realized_pnl, "total_value": total, "holdings": holdings, "trades": trades}


@router.post("/alerts", response_model=AlertView)
def create_alert(alert: AlertCreate, db: Session = Depends(get_db)):
    entity = Alert(symbol=alert.symbol.upper(), metric=alert.metric, direction=alert.direction, threshold=alert.threshold)
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return entity


@router.get("/alerts", response_model=list[AlertView])
def list_alerts(db: Session = Depends(get_db)):
    return db.query(Alert).order_by(Alert.created_at.desc()).all()
