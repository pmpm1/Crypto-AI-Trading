from datetime import datetime
from pydantic import BaseModel, Field

DISCLAIMER = "This app is for education only. It is not financial advice. Predictions are not guaranteed."


class StockSummary(BaseModel):
    symbol: str
    name: str
    sector: str | None = None
    price: float
    change_1d: float
    change_5d: float
    change_1m: float
    volume: float
    market_cap: float | None = None
    latest_signal: str
    latest_sentiment: str
    chart: list[dict]
    disclaimer: str = DISCLAIMER


class StockDetail(StockSummary):
    company_info: dict
    recent_news: list[dict]
    sentiment_score: float
    related_macro_events: list[dict]


class WatchlistCreate(BaseModel):
    symbol: str
    asset_type: str = "stock"


class SignalOut(BaseModel):
    signal_type: str
    confidence_score: int = Field(ge=0, le=100)
    reason: str
    related_news_ids: list[int] = []
    related_macro_event_ids: list[int] = []
    timestamp: datetime
    disclaimer: str = "This is not financial advice."


class MacroEventOut(BaseModel):
    id: int
    title: str
    event_type: str
    sentiment: str
    severity: int
    affected_sectors: list[str]
    affected_stocks: list[str]
    possible_positive_assets: list[str]
    possible_negative_assets: list[str]
    explanation: str
    confidence_score: int
    source_url: str | None = None
    created_at: datetime
    disclaimer: str = DISCLAIMER


class PaperTradeCreate(BaseModel):
    symbol: str
    asset_type: str = Field(pattern="^(crypto|stock)$")
    side: str = Field(pattern="^(buy|sell)$")
    quantity: float = Field(gt=0)
    price: float = Field(gt=0)


class PaperPortfolioOut(BaseModel):
    symbol: str
    asset_type: str
    quantity: float
    average_cost: float
    last_price: float
    market_value: float
    unrealized_pnl: float
    realized_pnl: float
