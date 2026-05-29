import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { Disclaimer } from "../components/Disclaimer";
import { SimpleChart } from "../components/SimpleChart";
import { apiGet, apiPost } from "../services/api";

type Detail = { symbol: string; name: string; price: number; chart: { price: number; date: string }[]; company_info: Record<string, string>; recent_news: { id: number; title: string; sentiment: string; summary: string; possible_market_impact: string; url: string }[]; latest_signal: string; sentiment_score: number; related_macro_events: { title: string; event_type: string; explanation: string }[] };

export function StockDetail() {
  const { symbol = "" } = useParams();
  const [stock, setStock] = useState<Detail | null>(null);
  const paperTrade = (side: "buy" | "sell") => apiPost("/api/paper-trading/trades", { symbol, asset_type: "stock", side, quantity: 1, price: stock?.price ?? 1 }).then(() => alert(`Paper ${side} recorded. No real-money order was placed.`));
  useEffect(() => { apiGet<Detail>(`/api/stocks/${symbol}`).then(setStock); }, [symbol]);
  if (!stock) return <main>Loading...</main>;
  return <main><Disclaimer /><h1>{stock.symbol} · {stock.name}</h1><SimpleChart points={stock.chart} /><p>Current fallback/demo price: ${stock.price.toFixed(2)}</p><p>Company info: {stock.company_info.sector} · {stock.company_info.exchange}</p><p>Signal: <strong>{stock.latest_signal}</strong> · Sentiment score {stock.sentiment_score}</p><button onClick={() => paperTrade("buy")}>Paper Buy 1 Share</button><button onClick={() => paperTrade("sell")}>Paper Sell 1 Share</button><h2>Recent news</h2>{stock.recent_news.map((item) => <article className="card" key={item.id}><h3>{item.title}</h3><p>{item.sentiment}: {item.summary}</p><p>{item.possible_market_impact}</p><a href={item.url}>Source</a></article>)}<h2>Related macro events</h2>{stock.related_macro_events.map((event) => <article className="card" key={event.title}><strong>{event.event_type}</strong><p>{event.explanation}</p></article>)}</main>;
}
