from datetime import datetime, timedelta

MVP_STOCKS = [
    {"symbol": "AAPL", "name": "Apple", "sector": "Technology", "price": 190.2, "volume": 52_000_000, "market_cap": 2_900_000_000_000},
    {"symbol": "MSFT", "name": "Microsoft", "sector": "Technology", "price": 430.1, "volume": 24_000_000, "market_cap": 3_200_000_000_000},
    {"symbol": "NVDA", "name": "NVIDIA", "sector": "Semiconductor", "price": 1120.5, "volume": 45_000_000, "market_cap": 2_750_000_000_000},
    {"symbol": "TSLA", "name": "Tesla", "sector": "Technology", "price": 178.4, "volume": 91_000_000, "market_cap": 568_000_000_000},
    {"symbol": "AMZN", "name": "Amazon", "sector": "Technology", "price": 181.7, "volume": 39_000_000, "market_cap": 1_890_000_000_000},
    {"symbol": "META", "name": "Meta Platforms", "sector": "Technology", "price": 469.8, "volume": 16_000_000, "market_cap": 1_190_000_000_000},
    {"symbol": "GOOG", "name": "Alphabet", "sector": "Technology", "price": 174.6, "volume": 22_000_000, "market_cap": 2_150_000_000_000},
    {"symbol": "TSM", "name": "Taiwan Semiconductor", "sector": "Semiconductor", "price": 161.2, "volume": 13_000_000, "market_cap": 835_000_000_000},
    {"symbol": "TM", "name": "Toyota", "sector": "Automotive", "price": 210.4, "volume": 310_000, "market_cap": 280_000_000_000},
    {"symbol": "SONY", "name": "Sony", "sector": "Technology", "price": 86.9, "volume": 820_000, "market_cap": 106_000_000_000},
    {"symbol": "MHVYF", "name": "Mitsubishi Heavy Industries", "sector": "Defense", "price": 13.2, "volume": 120_000, "market_cap": 43_000_000_000},
]


def history_for(symbol: str, days: int = 30) -> list[dict]:
    base = next((s["price"] for s in MVP_STOCKS if s["symbol"] == symbol.upper()), 100.0)
    return [
        {
            "date": (datetime.utcnow() - timedelta(days=days - idx)).date().isoformat(),
            "price": round(base * (1 + ((idx % 7) - 3) / 100 + idx / 900), 2),
            "volume": 1_000_000 + idx * 75_000,
        }
        for idx in range(days)
    ]


def stock_snapshot(symbol: str) -> dict | None:
    stock = next((s for s in MVP_STOCKS if s["symbol"] == symbol.upper()), None)
    if not stock:
        return None
    history = history_for(stock["symbol"])
    current = history[-1]["price"]
    return {
        **stock,
        "price": current,
        "change_1d": round((current - history[-2]["price"]) / history[-2]["price"] * 100, 2),
        "change_5d": round((current - history[-6]["price"]) / history[-6]["price"] * 100, 2),
        "change_1m": round((current - history[0]["price"]) / history[0]["price"] * 100, 2),
        "chart": history[-12:],
    }
