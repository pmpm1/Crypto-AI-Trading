from fastapi import APIRouter, HTTPException

from backend.app.schemas.market import SignalOut, StockDetail, StockSummary, WatchlistCreate
from backend.app.services.macro_intelligence import classify_macro_event
from backend.app.services.news_analysis import analyze_stock_news
from backend.app.services.signals import generate_stock_signal
from backend.app.services.stock_data import MVP_STOCKS, history_for, stock_snapshot

router = APIRouter(prefix="/api/stocks", tags=["stocks"])
WATCHLIST: set[str] = {"AAPL", "MSFT", "NVDA"}


def _news_for(symbol: str) -> list[dict]:
    stock = next((s for s in MVP_STOCKS if s["symbol"] == symbol), {"name": symbol})
    titles = [
        f"{stock['name']} demand increases due to AI data center growth",
        f"Analysts watch {stock['name']} valuation risk after recent move",
    ]
    return [{"id": idx + 1, "symbol": symbol, "title": title, "url": f"https://example.com/{symbol}/{idx}", **analyze_stock_news(title, symbol, stock["name"])} for idx, title in enumerate(titles)]


def _signal_for(snapshot: dict) -> dict:
    news = _news_for(snapshot["symbol"])
    sentiment = news[0]["sentiment"] if news else "neutral"
    macro = classify_macro_event("AI boom lifts data center semiconductor demand")
    sector_macro = macro["sentiment"] if snapshot.get("sector") in macro["affected_sectors"] else "neutral"
    return generate_stock_signal(
        symbol=snapshot["symbol"],
        change_1d=snapshot["change_1d"],
        price=snapshot["price"],
        moving_average_20d=sum(p["price"] for p in history_for(snapshot["symbol"], 20)) / 20,
        volume=snapshot["volume"],
        average_volume=snapshot["volume"] * 0.8,
        sentiment=sentiment,
        sector_macro_sentiment=sector_macro,
        related_news_ids=[n["id"] for n in news],
        related_macro_event_ids=[1],
    )


@router.get("", response_model=list[StockSummary])
def list_stocks():
    rows = []
    for stock in MVP_STOCKS:
        snapshot = stock_snapshot(stock["symbol"])
        signal = _signal_for(snapshot)
        news = _news_for(stock["symbol"])
        rows.append({**snapshot, "latest_signal": signal["signal_type"], "latest_sentiment": news[0]["sentiment"]})
    return rows


@router.get("/watchlist")
def get_watchlist():
    return [{"symbol": symbol, "asset_type": "stock"} for symbol in sorted(WATCHLIST)]


@router.post("/watchlist")
def add_watchlist(item: WatchlistCreate):
    WATCHLIST.add(item.symbol.upper())
    return {"symbol": item.symbol.upper(), "asset_type": item.asset_type, "status": "added"}


@router.delete("/watchlist/{symbol}")
def delete_watchlist(symbol: str):
    WATCHLIST.discard(symbol.upper())
    return {"symbol": symbol.upper(), "status": "removed"}


@router.get("/{symbol}", response_model=StockDetail)
def get_stock(symbol: str):
    snapshot = stock_snapshot(symbol)
    if not snapshot:
        raise HTTPException(status_code=404, detail="Stock not found in MVP list")
    news = _news_for(snapshot["symbol"])
    macro = {"id": 1, "title": "AI boom lifts data center semiconductor demand", **classify_macro_event("AI boom lifts data center semiconductor demand")}
    signal = _signal_for(snapshot)
    return {
        **snapshot,
        "latest_signal": signal["signal_type"],
        "latest_sentiment": news[0]["sentiment"],
        "company_info": {"name": snapshot["name"], "sector": snapshot["sector"], "exchange": "demo/fallback"},
        "recent_news": news,
        "sentiment_score": news[0]["sentiment_score"],
        "related_macro_events": [macro],
    }


@router.get("/{symbol}/history")
def get_stock_history(symbol: str):
    if not stock_snapshot(symbol):
        raise HTTPException(status_code=404, detail="Stock not found in MVP list")
    return history_for(symbol.upper())


@router.get("/{symbol}/news")
def get_stock_news(symbol: str):
    if not stock_snapshot(symbol):
        raise HTTPException(status_code=404, detail="Stock not found in MVP list")
    return _news_for(symbol.upper())


@router.get("/{symbol}/signals", response_model=SignalOut)
def get_stock_signal(symbol: str):
    snapshot = stock_snapshot(symbol)
    if not snapshot:
        raise HTTPException(status_code=404, detail="Stock not found in MVP list")
    return _signal_for(snapshot)
