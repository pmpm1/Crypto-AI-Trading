from backend.app.services.macro_intelligence import classify_macro_event, sector_impact


def test_ai_boom_maps_to_semiconductors():
    event = classify_macro_event("AI boom increases data center accelerator demand")
    assert event["event_type"] == "ai_boom"
    assert "Semiconductor" in event["affected_sectors"]
    assert "NVDA" in event["affected_stocks"]


def test_war_sector_impact_high_risk():
    event = classify_macro_event("War and geopolitical tension disrupt shipping")
    sectors = sector_impact(event)
    defense = next(row for row in sectors if row["sector"] == "Defense")
    assert defense["risk_level"] == "high"
    assert defense["related_news_count"] == 1
