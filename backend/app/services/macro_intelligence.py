EVENT_RULES = {
    "war": {
        "keywords": {"war", "conflict", "geopolitical", "missile"},
        "sentiment": "negative",
        "sectors": ["Defense", "Energy", "Airline", "Tourism", "Semiconductor"],
        "positive": ["Defense stocks", "Oil", "Gold"],
        "negative": ["Airlines", "Tourism", "Supply-chain sensitive semiconductors"],
        "explanation": "Geopolitical tension may lift defense and energy while increasing travel and supply-chain risk.",
    },
    "oil_crisis": {
        "keywords": {"oil", "opec", "crude", "energy crisis"},
        "sentiment": "negative",
        "sectors": ["Energy", "Airline", "Tourism"],
        "positive": ["Energy producers"],
        "negative": ["Airlines", "Consumer discretionary"],
        "explanation": "Oil shocks may support producers but raise input costs for transport and consumers.",
    },
    "inflation": {
        "keywords": {"inflation", "cpi", "prices"},
        "sentiment": "negative",
        "sectors": ["Banking", "Real Estate", "Technology"],
        "positive": ["Some banks"],
        "negative": ["Rate-sensitive growth stocks", "Real Estate"],
        "explanation": "Inflation can increase rate concerns and pressure long-duration growth assets.",
    },
    "interest_rate_change": {
        "keywords": {"interest rate", "rate hike", "rate cut", "fed", "central bank"},
        "sentiment": "neutral",
        "sectors": ["Banking", "Technology", "Real Estate"],
        "positive": ["Banks during higher-rate periods", "Growth stocks during rate-cut expectations"],
        "negative": ["Real Estate during rate hikes", "High-valuation technology during hikes"],
        "explanation": "Rate changes may rotate leadership between banks, growth technology, and real estate.",
    },
    "ai_boom": {
        "keywords": {"ai", "artificial intelligence", "data center", "accelerator"},
        "sentiment": "positive",
        "sectors": ["Semiconductor", "Technology", "Crypto"],
        "positive": ["NVDA", "MSFT", "Cloud companies", "Semiconductor suppliers"],
        "negative": ["Companies without AI monetization"],
        "explanation": "AI demand may benefit semiconductor, cloud, and software platforms while raising valuation risk.",
    },
    "chip_shortage": {
        "keywords": {"chip shortage", "supply chain", "wafer"},
        "sentiment": "negative",
        "sectors": ["Semiconductor", "Automotive"],
        "positive": ["Suppliers with pricing power"],
        "negative": ["Automakers", "Hardware producers"],
        "explanation": "Chip constraints may pressure production while benefiting scarce suppliers.",
    },
}
SECTOR_STOCKS = {
    "Semiconductor": ["NVDA", "TSM"],
    "Technology": ["AAPL", "MSFT", "AMZN", "META", "GOOG", "SONY"],
    "Defense": ["MHVYF"],
    "Energy": [],
    "Airline": [],
    "Tourism": [],
    "Banking": [],
    "Real Estate": [],
    "Healthcare": [],
    "Crypto": ["BTC", "ETH"],
    "Automotive": ["TSLA", "TM"],
}


def classify_macro_event(title: str, body: str = "") -> dict:
    text = f"{title} {body}".lower()
    event_type = next((name for name, rule in EVENT_RULES.items() if any(k in text for k in rule["keywords"])), "market_news")
    rule = EVENT_RULES.get(event_type, {
        "sentiment": "neutral", "sectors": ["Technology"], "positive": [], "negative": [],
        "explanation": "General market news may have mixed effects; monitor confirmation and risk.",
    })
    affected_stocks = sorted({stock for sector in rule["sectors"] for stock in SECTOR_STOCKS.get(sector, [])})
    severity = 75 if rule["sentiment"] == "negative" and event_type != "market_news" else 60 if event_type != "market_news" else 40
    return {
        "event_type": event_type,
        "sentiment": rule["sentiment"],
        "severity": severity,
        "affected_sectors": rule["sectors"],
        "affected_stocks": affected_stocks,
        "possible_positive_assets": rule["positive"],
        "possible_negative_assets": rule["negative"],
        "explanation": rule["explanation"],
        "confidence_score": 78 if event_type != "market_news" else 45,
    }


def sector_impact(event: dict) -> list[dict]:
    rows = []
    for sector in ["Technology", "Semiconductor", "Defense", "Energy", "Airline", "Tourism", "Banking", "Real Estate", "Healthcare", "Crypto"]:
        impacted = sector in event.get("affected_sectors", [])
        sentiment = event.get("sentiment", "neutral") if impacted else "neutral"
        risk = "high" if impacted and event.get("severity", 0) >= 70 else "medium" if impacted else "low"
        rows.append({"sector": sector, "sentiment": sentiment, "risk_level": risk, "related_news_count": 1 if impacted else 0})
    return rows
