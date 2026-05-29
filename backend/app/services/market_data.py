import json
from datetime import datetime
import httpx
from sqlalchemy.orm import Session
from app.core.config import get_settings
from app.models import CoinMarket, NewsItem
from app.services.sentiment import analyze_sentiment

TRACKED_COINS = {
    "BTC": {"id": "bitcoin", "name": "Bitcoin"},
    "ETH": {"id": "ethereum", "name": "Ethereum"},
    "SOL": {"id": "solana", "name": "Solana"},
    "XRP": {"id": "ripple", "name": "XRP"},
    "DOGE": {"id": "dogecoin", "name": "Dogecoin"},
}

FALLBACK_MARKETS = {
    "BTC": (68000, -3.2, 2.5, 30_000_000_000, 1_300_000_000_000),
    "ETH": (3600, 1.4, -1.2, 15_000_000_000, 430_000_000_000),
    "SOL": (165, 11.2, 18.1, 4_000_000_000, 75_000_000_000),
    "XRP": (0.62, -5.5, -4.0, 2_000_000_000, 34_000_000_000),
    "DOGE": (0.15, 0.4, 3.0, 1_500_000_000, 21_000_000_000),
}


def _headers() -> dict[str, str]:
    settings = get_settings()
    return {"x-cg-demo-api-key": settings.coingecko_api_key} if settings.coingecko_api_key else {}


async def refresh_markets(db: Session) -> list[CoinMarket]:
    settings = get_settings()
    ids = ",".join(c["id"] for c in TRACKED_COINS.values())
    params = {
        "vs_currency": "usd",
        "ids": ids,
        "price_change_percentage": "24h,7d",
        "sparkline": "true",
    }
    try:
        async with httpx.AsyncClient(timeout=12) as client:
            response = await client.get(f"{settings.coingecko_base_url}/coins/markets", params=params, headers=_headers())
            if response.status_code == 429:
                raise httpx.HTTPStatusError("CoinGecko rate limit reached", request=response.request, response=response)
            response.raise_for_status()
            payload = response.json()
    except (httpx.HTTPError, ValueError):
        payload = _fallback_payload()

    markets: list[CoinMarket] = []
    for raw in payload:
        symbol = raw.get("symbol", "").upper()
        if symbol not in TRACKED_COINS:
            continue
        market = db.query(CoinMarket).filter(CoinMarket.symbol == symbol).one_or_none() or CoinMarket(symbol=symbol)
        market.name = raw.get("name") or TRACKED_COINS[symbol]["name"]
        market.coingecko_id = raw.get("id") or TRACKED_COINS[symbol]["id"]
        market.price = float(raw.get("current_price") or 0)
        market.change_24h = float(raw.get("price_change_percentage_24h_in_currency") or raw.get("price_change_percentage_24h") or 0)
        market.change_7d = float(raw.get("price_change_percentage_7d_in_currency") or 0)
        market.volume = float(raw.get("total_volume") or 0)
        market.market_cap = float(raw.get("market_cap") or 0)
        market.sparkline = json.dumps(raw.get("sparkline_in_7d", {}).get("price", []))
        market.updated_at = datetime.utcnow()
        db.add(market)
        markets.append(market)
    db.commit()
    return markets


async def refresh_news(db: Session) -> list[NewsItem]:
    settings = get_settings()
    payload = []
    if settings.cryptopanic_api_key:
        try:
            async with httpx.AsyncClient(timeout=12) as client:
                response = await client.get(
                    f"{settings.cryptopanic_base_url}/posts/",
                    params={"auth_token": settings.cryptopanic_api_key, "currencies": ",".join(TRACKED_COINS)},
                )
                if response.status_code == 429:
                    raise httpx.HTTPStatusError("CryptoPanic rate limit reached", request=response.request, response=response)
                response.raise_for_status()
                payload = response.json().get("results", [])
        except (httpx.HTTPError, ValueError):
            payload = []
    if not payload:
        payload = _fallback_news()

    saved: list[NewsItem] = []
    for raw in payload[:40]:
        external_id = str(raw.get("id") or raw.get("url") or raw.get("title"))
        title = raw.get("title", "Untitled crypto news")
        sentiment, score = analyze_sentiment(title)
        currencies = raw.get("currencies") or []
        symbol = None
        if currencies:
            symbol = (currencies[0].get("code") or "").upper()
        symbol = symbol if symbol in TRACKED_COINS else _infer_symbol(title)
        item = db.query(NewsItem).filter(NewsItem.external_id == external_id).one_or_none() or NewsItem(external_id=external_id)
        item.title = title
        item.url = raw.get("url") or "https://cryptopanic.com/"
        item.source = (raw.get("source") or {}).get("title") if isinstance(raw.get("source"), dict) else raw.get("source", "CryptoPanic")
        item.symbol = symbol
        item.sentiment = sentiment
        item.sentiment_score = score
        item.published_at = _parse_date(raw.get("published_at"))
        db.add(item)
        saved.append(item)
    db.commit()
    return saved


def _fallback_payload() -> list[dict]:
    return [
        {
            "id": TRACKED_COINS[symbol]["id"],
            "symbol": symbol.lower(),
            "name": TRACKED_COINS[symbol]["name"],
            "current_price": price,
            "price_change_percentage_24h": change_24h,
            "price_change_percentage_7d_in_currency": change_7d,
            "total_volume": volume,
            "market_cap": market_cap,
            "sparkline_in_7d": {"price": [price * (1 + (i - 12) / 1000) for i in range(24)]},
        }
        for symbol, (price, change_24h, change_7d, volume, market_cap) in FALLBACK_MARKETS.items()
    ]


def _fallback_news() -> list[dict]:
    return [
        {"id": "demo-btc", "title": "Bitcoin adoption growth keeps sentiment neutral positive", "url": "https://cryptopanic.com/", "source": {"title": "Demo"}},
        {"id": "demo-xrp", "title": "XRP lawsuit risk weighs on market after price drops", "url": "https://cryptopanic.com/", "source": {"title": "Demo"}},
        {"id": "demo-sol", "title": "Solana rally sees strong volume and partnership buzz", "url": "https://cryptopanic.com/", "source": {"title": "Demo"}},
    ]


def _infer_symbol(title: str) -> str | None:
    upper = title.upper()
    for symbol in TRACKED_COINS:
        if symbol in upper or TRACKED_COINS[symbol]["name"].upper() in upper:
            return symbol
    return None


def _parse_date(value: str | None) -> datetime:
    if not value:
        return datetime.utcnow()
    return datetime.fromisoformat(value.replace("Z", "+00:00")).replace(tzinfo=None)
