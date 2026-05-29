import { FormEvent, useEffect, useState } from 'react';
import { api } from '../api/client';
import type { Alert } from '../types/models';

export function Settings() {
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [symbol, setSymbol] = useState('BTC');
  const [metric, setMetric] = useState('price_change_24h');
  const [direction, setDirection] = useState('below');
  const [threshold, setThreshold] = useState(-3);
  const refresh = () => api.alerts().then(setAlerts);
  useEffect(() => { refresh(); }, []);
  async function submit(event: FormEvent) { event.preventDefault(); await api.createAlert({ symbol, metric, direction, threshold }); refresh(); }
  return <section><h1>Settings + Alerts</h1><form className="trade-form" onSubmit={submit}><select value={symbol} onChange={(e) => setSymbol(e.target.value)}>{['BTC','ETH','SOL','XRP','DOGE'].map((s) => <option key={s}>{s}</option>)}</select><select value={metric} onChange={(e) => setMetric(e.target.value)}><option value="price_change_24h">24h change</option><option value="sentiment">Sentiment</option></select><select value={direction} onChange={(e) => setDirection(e.target.value)}><option value="below">drops below</option><option value="above">rises above</option><option value="negative">becomes negative</option></select><input type="number" value={threshold} onChange={(e) => setThreshold(Number(e.target.value))} /><button>Create alert</button></form><div className="list">{alerts.map((a) => <div className="card" key={a.id}>{a.symbol} {a.metric} {a.direction} {a.threshold} · {a.active ? 'active' : 'paused'}</div>)}</div></section>;
}
