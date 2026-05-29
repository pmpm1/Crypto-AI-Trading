from dataclasses import dataclass


@dataclass
class Position:
    symbol: str
    asset_type: str
    quantity: float = 0
    average_cost: float = 0
    last_price: float = 0
    realized_pnl: float = 0

    @property
    def market_value(self) -> float:
        return self.quantity * self.last_price

    @property
    def unrealized_pnl(self) -> float:
        return (self.last_price - self.average_cost) * self.quantity


def apply_paper_trade(position: Position, side: str, quantity: float, price: float) -> Position:
    if quantity <= 0 or price <= 0:
        raise ValueError("quantity and price must be positive")
    if side == "buy":
        total_cost = position.average_cost * position.quantity + price * quantity
        position.quantity += quantity
        position.average_cost = total_cost / position.quantity
    elif side == "sell":
        if quantity > position.quantity:
            raise ValueError("cannot sell more than the paper position quantity")
        position.realized_pnl += (price - position.average_cost) * quantity
        position.quantity -= quantity
        if position.quantity == 0:
            position.average_cost = 0
    else:
        raise ValueError("side must be buy or sell")
    position.last_price = price
    return position
