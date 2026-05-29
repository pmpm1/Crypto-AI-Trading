from datetime import datetime
from fastapi import APIRouter, HTTPException

from backend.app.schemas.market import MacroEventOut
from backend.app.services.macro_intelligence import classify_macro_event, sector_impact

router = APIRouter(tags=["macro"])

SEED_NEWS = [
    (1, "AI boom lifts data center semiconductor demand", "https://example.com/ai-boom"),
    (2, "Geopolitical tension raises oil and defense-sector risk", "https://example.com/geopolitical-risk"),
    (3, "Central bank interest rate change expectations move markets", "https://example.com/rates"),
]


def _event(row):
    event_id, title, url = row
    return {"id": event_id, "title": title, "source_url": url, "created_at": datetime.utcnow(), **classify_macro_event(title)}


@router.get("/api/macro-events", response_model=list[MacroEventOut])
def macro_events():
    return [_event(row) for row in SEED_NEWS]


@router.get("/api/macro-events/{event_id}", response_model=MacroEventOut)
def macro_event_detail(event_id: int):
    row = next((row for row in SEED_NEWS if row[0] == event_id), None)
    if not row:
        raise HTTPException(status_code=404, detail="Macro event not found")
    return _event(row)


@router.get("/api/sector-analysis")
def sector_analysis():
    events = [_event(row) for row in SEED_NEWS]
    merged = {row["sector"]: row for event in events for row in sector_impact(event)}
    return list(merged.values())


@router.get("/api/market-sentiment")
def market_sentiment():
    events = [_event(row) for row in SEED_NEWS]
    avg_severity = sum(event["severity"] for event in events) / len(events)
    return {
        "label": "cautiously constructive",
        "score": 0.18,
        "risk_level": "medium" if avg_severity < 70 else "high",
        "summary": "AI demand is a possible tailwind, while geopolitical and rate risks may increase volatility.",
        "disclaimer": "This app is for education only. It is not financial advice. Predictions are not guaranteed.",
    }
