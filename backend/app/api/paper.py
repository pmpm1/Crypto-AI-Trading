from fastapi import APIRouter, HTTPException

from backend.app.schemas.market import PaperPortfolioOut, PaperTradeCreate
from backend.app.services.paper_trading import Position, apply_paper_trade

router = APIRouter(prefix="/api/paper-trading", tags=["paper trading"])
POSITIONS: dict[tuple[str, str], Position] = {}
TRADES: list[dict] = []


def _serialize(position: Position) -> dict:
    return {
        "symbol": position.symbol,
        "asset_type": position.asset_type,
        "quantity": position.quantity,
        "average_cost": position.average_cost,
        "last_price": position.last_price,
        "market_value": position.market_value,
        "unrealized_pnl": position.unrealized_pnl,
        "realized_pnl": position.realized_pnl,
    }


@router.post("/trades", response_model=PaperPortfolioOut)
def create_paper_trade(trade: PaperTradeCreate):
    key = (trade.symbol.upper(), trade.asset_type)
    position = POSITIONS.setdefault(key, Position(symbol=key[0], asset_type=trade.asset_type, last_price=trade.price))
    try:
        apply_paper_trade(position, trade.side, trade.quantity, trade.price)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    TRADES.append(trade.model_dump() | {"symbol": key[0]})
    return _serialize(position)


@router.get("/portfolio", response_model=list[PaperPortfolioOut])
def get_portfolio():
    return [_serialize(position) for position in POSITIONS.values()]


@router.get("/trades")
def get_trades():
    return TRADES
