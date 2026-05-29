from backend.app.services.signals import generate_stock_signal


def test_possible_buy_dip_signal():
    signal = generate_stock_signal(symbol="NVDA", change_1d=-3.5, price=100, moving_average_20d=98, volume=100, average_volume=100, sentiment="positive")
    assert signal["signal_type"] in {"possible buy dip", "sector tailwind"}
    assert "not financial advice" in signal["reason"].lower()


def test_macro_risk_overrides_falling_stock():
    signal = generate_stock_signal(symbol="TSM", change_1d=-2, price=90, moving_average_20d=95, volume=100, average_volume=100, sentiment="neutral", sector_macro_sentiment="negative")
    assert signal["signal_type"] == "macro risk caution"
    assert signal["confidence_score"] >= 78
