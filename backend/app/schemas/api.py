from datetime import datetime
from pydantic import BaseModel, Field, HttpUrl


class Coin(BaseModel):
    symbol: str
    name: str
    coingecko_id: str
    price: float
    change_24h: float
    change_7d: float
    volume: float
    market_cap: float
    sparkline: list[float] = []
    updated_at: datetime | None = None

    model_config = {"from_attributes": True}


class News(BaseModel):
    id: int
    title: str
    url: str
    source: str
    symbol: str | None
    sentiment: str
    sentiment_score: float
    published_at: datetime

    model_config = {"from_attributes": True}


class Signal(BaseModel):
    symbol: str
    label: str
    confidence: int = Field(ge=0, le=100)
    rationale: str
    disclaimer: str = "This app is for education only, not financial advice."


class TradeRequest(BaseModel):
    symbol: str = Field(min_length=2, max_length=16)
    quantity: float = Field(gt=0)


class HoldingView(BaseModel):
    symbol: str
    quantity: float
    average_cost: float
    current_price: float
    market_value: float
    unrealized_pnl: float


class PortfolioView(BaseModel):
    cash_balance: float
    realized_pnl: float
    total_value: float
    holdings: list[HoldingView]
    trades: list[dict]
    disclaimer: str = "Paper trading only. No real exchange orders or real money trading are supported."


class AlertCreate(BaseModel):
    symbol: str = Field(min_length=2, max_length=16)
    metric: str = Field(pattern="^(price_change_24h|sentiment)$")
    direction: str = Field(pattern="^(above|below|negative)$")
    threshold: float = 0


class AlertView(AlertCreate):
    id: int
    active: bool
    created_at: datetime

    model_config = {"from_attributes": True}
