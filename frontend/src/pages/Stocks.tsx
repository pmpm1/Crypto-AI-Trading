import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Disclaimer } from "../components/Disclaimer";
import { SimpleChart } from "../components/SimpleChart";
import { apiGet } from "../services/api";

type Stock = { symbol: string; name: string; price: number; change_1d: number; change_5d: number; change_1m: number; volume: number; market_cap?: number; latest_signal: string; latest_sentiment: string; chart: { price: number }[] };

export function Stocks() {
  const [stocks, setStocks] = useState<Stock[]>([]);
  useEffect(() => { apiGet<Stock[]>("/api/stocks").then(setStocks); }, []);
  return <main><Disclaimer /><h1>Stock Dashboard</h1><section className="grid">{stocks.map((stock) => <Link className="card" to={`/stocks/${stock.symbol}`} key={stock.symbol}><h2>{stock.symbol}</h2><p>{stock.name}</p><strong>${stock.price.toFixed(2)}</strong><SimpleChart points={stock.chart} /><p>1d {stock.change_1d}% · 5d {stock.change_5d}% · 1m {stock.change_1m}%</p><p>Volume {stock.volume.toLocaleString()}</p><p>Market cap {stock.market_cap ? `$${(stock.market_cap / 1_000_000_000).toFixed(1)}B` : "n/a"}</p><p>Signal: {stock.latest_signal}</p><p>Sentiment: {stock.latest_sentiment}</p></Link>)}</section></main>;
}
