POSITIVE_WORDS = {"bullish", "surge", "gain", "gains", "rally", "adoption", "approved", "partnership", "record", "up", "growth"}
NEGATIVE_WORDS = {"bearish", "crash", "drop", "drops", "hack", "lawsuit", "ban", "fear", "down", "risk", "selloff", "fraud"}


def analyze_sentiment(text: str) -> tuple[str, float]:
    words = {word.strip(".,!?;:()[]{}\"'").lower() for word in text.split()}
    positive = len(words & POSITIVE_WORDS)
    negative = len(words & NEGATIVE_WORDS)
    raw_score = positive - negative
    if raw_score > 0:
        return "positive", min(1.0, raw_score / 3)
    if raw_score < 0:
        return "negative", max(-1.0, raw_score / 3)
    return "neutral", 0.0
