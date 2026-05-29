import pytest

from backend.app.services.paper_trading import Position, apply_paper_trade


def test_stock_paper_trade_pnl_calculation():
    position = Position(symbol="AAPL", asset_type="stock")
    apply_paper_trade(position, "buy", 10, 100)
    apply_paper_trade(position, "buy", 10, 120)
    assert position.quantity == 20
    assert position.average_cost == 110
    apply_paper_trade(position, "sell", 5, 130)
    assert position.realized_pnl == 100
    assert position.quantity == 15


def test_cannot_sell_more_than_fake_position():
    position = Position(symbol="BTC", asset_type="crypto", quantity=1, average_cost=100, last_price=100)
    with pytest.raises(ValueError):
        apply_paper_trade(position, "sell", 2, 120)
