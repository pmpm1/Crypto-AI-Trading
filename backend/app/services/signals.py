from dataclasses import dataclass


@dataclass(frozen=True)
class SignalInput:
    symbol: str
    change_24h: float
    volume: float
    market_cap: float
    sentiment: str
    sentiment_score: float


def build_signal(item: SignalInput) -> dict:
    sentiment_good = item.sentiment in {"neutral", "positive"}
    if item.change_24h <= -5 and item.sentiment == "negative":
        label = "high risk / wait"
        confidence = min(95, 75 + int(abs(item.change_24h)))
        rationale = "Price dropped 5%+ while sentiment is negative. Capital preservation is prioritized."
    elif item.change_24h <= -3 and sentiment_good:
        label = "possible buy dip"
        confidence = min(90, 60 + int(abs(item.change_24h) * 4) + int(max(item.sentiment_score, 0) * 10))
        rationale = "Price dropped 3%+ and sentiment is neutral or positive. Consider only paper-trade sizing."
    elif item.change_24h >= 10:
        label = "avoid FOMO"
        confidence = min(90, 65 + int(item.change_24h))
        rationale = "Price rose more than 10% in 24h, increasing pullback risk."
    elif item.volume > item.market_cap * 0.08 and item.sentiment == "positive":
        label = "watch"
        confidence = min(85, 55 + int(item.sentiment_score * 25))
        rationale = "Volume is unusually strong relative to market cap and sentiment is positive."
    else:
        label = "watch"
        confidence = 50 + int(abs(item.sentiment_score) * 20)
        rationale = "No strong rule triggered. Monitor price, news, and risk before acting."
    return {
        "symbol": item.symbol,
        "label": label,
        "confidence": max(0, min(100, confidence)),
        "rationale": rationale,
        "disclaimer": "This app is for education only, not financial advice.",
    }
