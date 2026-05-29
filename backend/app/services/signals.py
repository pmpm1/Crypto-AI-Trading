from datetime import datetime


def generate_stock_signal(
    *,
    symbol: str,
    change_1d: float,
    price: float,
    moving_average_20d: float,
    volume: float,
    average_volume: float,
    sentiment: str,
    sector_macro_sentiment: str = "neutral",
    is_falling: bool | None = None,
    related_news_ids: list[int] | None = None,
    related_macro_event_ids: list[int] | None = None,
) -> dict:
    related_news_ids = related_news_ids or []
    related_macro_event_ids = related_macro_event_ids or []
    is_falling = change_1d < 0 if is_falling is None else is_falling
    signal_type = "hold / watch"
    confidence = 50
    reason = f"{symbol} has mixed inputs; watch for confirmation before any paper-trade decision."

    if change_1d <= -5 and sentiment == "negative":
        signal_type, confidence = "high risk / wait", 82
        reason = "Price fell 5%+ while sentiment is negative, so risk may be increased."
    elif change_1d <= -3 and sentiment in {"positive", "neutral"}:
        signal_type, confidence = "possible buy dip", 68
        reason = "Price dropped 3%+ but news sentiment is not negative; this may be a dip-watch setup."
    elif change_1d >= 8:
        signal_type, confidence = "avoid FOMO", 76
        reason = "Price rose 8%+ in one day; chasing momentum may increase risk."
    elif volume >= average_volume * 1.5 and sentiment == "positive":
        signal_type, confidence = "watch", 66
        reason = "Volume is strongly above average and sentiment is positive."
    elif price > moving_average_20d and sentiment == "positive":
        signal_type, confidence = "uptrend watch", 70
        reason = "Price is above the 20-day moving average and sentiment is positive."
    elif price < moving_average_20d and sentiment == "negative":
        signal_type, confidence = "downtrend caution", 72
        reason = "Price is below the 20-day moving average and sentiment is negative."

    if sector_macro_sentiment == "positive" and sentiment == "positive":
        signal_type, confidence = "sector tailwind", max(confidence, 74)
        reason += " A related macro event may be positive for the sector."
    elif sector_macro_sentiment == "negative" and is_falling:
        signal_type, confidence = "macro risk caution", max(confidence, 78)
        reason += " A related macro event may add sector-level downside risk."

    return {
        "signal_type": signal_type,
        "confidence_score": min(100, max(0, confidence)),
        "reason": f"{reason} This is not financial advice.",
        "related_news_ids": related_news_ids,
        "related_macro_event_ids": related_macro_event_ids,
        "timestamp": datetime.utcnow(),
    }
