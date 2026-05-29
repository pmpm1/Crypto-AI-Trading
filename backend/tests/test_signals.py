from app.services.signals import SignalInput, build_signal


def test_possible_buy_dip_when_drop_and_sentiment_ok():
    signal = build_signal(SignalInput("BTC", -3.5, 1_000_000, 100_000_000, "positive", 0.5))
    assert signal["label"] == "possible buy dip"
    assert 0 <= signal["confidence"] <= 100


def test_high_risk_when_large_drop_and_negative_sentiment():
    signal = build_signal(SignalInput("ETH", -6, 1_000_000, 100_000_000, "negative", -0.7))
    assert signal["label"] == "high risk / wait"


def test_avoid_fomo_when_rise_too_fast():
    signal = build_signal(SignalInput("SOL", 12, 1_000_000, 100_000_000, "positive", 0.8))
    assert signal["label"] == "avoid FOMO"


def test_watch_when_volume_and_sentiment_positive():
    signal = build_signal(SignalInput("XRP", 1, 10_000_000, 100_000_000, "positive", 0.9))
    assert signal["label"] == "watch"
