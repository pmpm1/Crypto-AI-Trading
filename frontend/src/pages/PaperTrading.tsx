import { useEffect, useState } from "react";
import { Disclaimer } from "../components/Disclaimer";
import { apiGet, apiPost } from "../services/api";

type Position = { symbol: string; asset_type: string; quantity: number; average_cost: number; last_price: number; market_value: number; unrealized_pnl: number; realized_pnl: number };

export function PaperTrading() {
  const [positions, setPositions] = useState<Position[]>([]);
  const [form, setForm] = useState({ symbol: "NVDA", asset_type: "stock", side: "buy", quantity: 1, price: 100 });
  const refresh = () => apiGet<Position[]>("/api/paper-trading/portfolio").then(setPositions);
  useEffect(refresh, []);
  const submit = () => apiPost("/api/paper-trading/trades", form).then(refresh);
  return <main><Disclaimer /><h1>Paper Trading</h1><p>Simulation only: no broker API, no real order execution, and no real-money trading.</p><section className="card form"><input value={form.symbol} onChange={(e) => setForm({ ...form, symbol: e.target.value.toUpperCase() })} /><select value={form.asset_type} onChange={(e) => setForm({ ...form, asset_type: e.target.value })}><option value="stock">stock</option><option value="crypto">crypto</option></select><select value={form.side} onChange={(e) => setForm({ ...form, side: e.target.value })}><option value="buy">buy</option><option value="sell">sell</option></select><input type="number" value={form.quantity} onChange={(e) => setForm({ ...form, quantity: Number(e.target.value) })} /><input type="number" value={form.price} onChange={(e) => setForm({ ...form, price: Number(e.target.value) })} /><button onClick={submit}>Record fake trade</button></section><h2>Combined crypto and stock performance</h2>{positions.map((position) => <article className="card" key={`${position.asset_type}-${position.symbol}`}><h3>{position.symbol} ({position.asset_type})</h3><p>Qty {position.quantity} · Avg ${position.average_cost.toFixed(2)} · Last ${position.last_price.toFixed(2)}</p><p>Value ${position.market_value.toFixed(2)} · Unrealized P/L ${position.unrealized_pnl.toFixed(2)} · Realized P/L ${position.realized_pnl.toFixed(2)}</p></article>)}</main>;
}
