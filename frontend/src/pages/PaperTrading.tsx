import { FormEvent, useEffect, useState } from 'react';
import { api } from '../api/client';
import type { Portfolio } from '../types/models';

export function PaperTrading() {
  const [portfolio, setPortfolio] = useState<Portfolio | null>(null);
  const [symbol, setSymbol] = useState('BTC');
  const [quantity, setQuantity] = useState(0.001);
  const [message, setMessage] = useState('');
  const refresh = () => api.portfolio().then(setPortfolio);
  useEffect(() => { refresh(); }, []);
  const submit = (side: 'buy' | 'sell') => async (event: FormEvent) => { event.preventDefault(); setMessage('Risk warning: simulated order only. Never treat this as financial advice.'); try { setPortfolio(await api[side](symbol, quantity)); } catch (err) { setMessage(err instanceof Error ? err.message : 'Order failed'); } };
  return <section><h1>Paper Trading</h1><p className="warning">Simulation only. No real exchange order or real-money trading is implemented.</p><form className="trade-form"><select value={symbol} onChange={(e) => setSymbol(e.target.value)}>{['BTC','ETH','SOL','XRP','DOGE'].map((s) => <option key={s}>{s}</option>)}</select><input type="number" min="0" step="0.0001" value={quantity} onChange={(e) => setQuantity(Number(e.target.value))} /><button onClick={submit('buy')}>Sim Buy</button><button onClick={submit('sell')}>Sim Sell</button></form>{message && <p className="warning">{message}</p>}{portfolio && <div className="card"><h2>Portfolio</h2><p>Cash: ¥{portfolio.cash_balance.toFixed(2)} · Total: ¥{portfolio.total_value.toFixed(2)} · Realized P/L: ¥{portfolio.realized_pnl.toFixed(2)}</p><table><tbody>{portfolio.holdings.map((h) => <tr key={h.symbol}><td>{h.symbol}</td><td>{h.quantity}</td><td>Avg ${h.average_cost.toFixed(2)}</td><td>Value ${h.market_value.toFixed(2)}</td><td>P/L ${h.unrealized_pnl.toFixed(2)}</td></tr>)}</tbody></table><small>{portfolio.disclaimer}</small></div>}</section>;
}
