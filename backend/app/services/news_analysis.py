POSITIVE_WORDS = {"growth", "demand", "beats", "boom", "benefit", "record", "upgrade", "profit"}
NEGATIVE_WORDS = {"risk", "falls", "war", "shortage", "lawsuit", "miss", "cut", "crisis", "recession"}
SECTOR_KEYWORDS = {
    "Semiconductor": {"chip", "semiconductor", "ai", "data center", "nvidia", "tsmc"},
    "Defense": {"war", "defense", "missile", "geopolitical"},
    "Energy": {"oil", "gas", "energy", "opec"},
    "Technology": {"cloud", "software", "ai", "iphone", "search"},
    "Banking": {"rate", "interest", "bank"},
}


def analyze_stock_news(title: str, symbol: str, company: str, body: str = "") -> dict:
    text = f"{title} {body}".lower()
    score = sum(word in text for word in POSITIVE_WORDS) - sum(word in text for word in NEGATIVE_WORDS)
    sentiment = "positive" if score > 0 else "negative" if score < 0 else "neutral"
    sector = next((sector for sector, words in SECTOR_KEYWORDS.items() if any(word in text for word in words)), "Technology")
    direction = "upward pressure" if sentiment == "positive" else "downside risk" if sentiment == "negative" else "mixed impact"
    return {
        "sentiment": sentiment,
        "sentiment_score": max(-1, min(1, score / 3)),
        "affected_company": company,
        "affected_sector": sector,
        "summary": f"{title[:140]} This may affect {company} with {sentiment} tone.",
        "possible_market_impact": f"Possible {direction}; use caution and compare against price/volume confirmation.",
    }
