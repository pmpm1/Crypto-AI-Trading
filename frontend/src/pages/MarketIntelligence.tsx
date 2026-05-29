import { useEffect, useState } from "react";
import { Disclaimer } from "../components/Disclaimer";
import { apiGet } from "../services/api";

type Event = { id: number; title: string; event_type: string; sentiment: string; severity: number; affected_sectors: string[]; affected_stocks: string[]; possible_positive_assets: string[]; possible_negative_assets: string[]; explanation: string; confidence_score: number; source_url?: string };
type Sector = { sector: string; sentiment: string; risk_level: string; related_news_count: number };

export function MarketIntelligence() {
  const [events, setEvents] = useState<Event[]>([]);
  const [sectors, setSectors] = useState<Sector[]>([]);
  const [sentiment, setSentiment] = useState<{ summary: string; risk_level: string } | null>(null);
  useEffect(() => { apiGet<Event[]>("/api/macro-events").then(setEvents); apiGet<Sector[]>("/api/sector-analysis").then(setSectors); apiGet<{ summary: string; risk_level: string }>("/api/market-sentiment").then(setSentiment); }, []);
  return <main><Disclaimer /><h1>Market Intelligence</h1><section className="card"><h2>AI/rule summary</h2><p>{sentiment?.summary}</p><strong>Risk level: {sentiment?.risk_level}</strong></section><h2>Sector Heatmap</h2><section className="heatmap">{sectors.map((sector) => <div className={`tile ${sector.sentiment}`} key={sector.sector}><strong>{sector.sector}</strong><span>{sector.sentiment}</span><span>Risk: {sector.risk_level}</span><small>{sector.related_news_count} related news</small></div>)}</section><h2>Latest global market events</h2>{events.map((event) => <article className="card" key={event.id}><h3>{event.title}</h3><p>{event.event_type} · {event.sentiment} · severity {event.severity}/100 · confidence {event.confidence_score}/100</p><p>{event.explanation}</p><p>Affected sectors: {event.affected_sectors.join(", ")}</p><p>Affected stocks: {event.affected_stocks.join(", ") || "n/a"}</p><p>Possible winners: {event.possible_positive_assets.join(", ") || "n/a"}</p><p>Possible losers: {event.possible_negative_assets.join(", ") || "n/a"}</p>{event.source_url && <a href={event.source_url}>Source news link</a>}</article>)}</main>;
}
