import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../api/client';
import { PriceChart } from '../components/PriceChart';
import type { Coin } from '../types/models';

const money = (value: number) => new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: value > 1 ? 2 : 6 }).format(value);
const pct = (value: number) => <span className={value >= 0 ? 'up' : 'down'}>{value.toFixed(2)}%</span>;

export function Dashboard() {
  const [coins, setCoins] = useState<Coin[]>([]);
  const [error, setError] = useState('');
  useEffect(() => { api.coins().then(setCoins).catch((err) => setError(err.message)); }, []);
  return <section><h1>Crypto AI Assistant Dashboard</h1>{error && <p className="error">{error}</p>}<div className="grid">{coins.map((coin) => <article className="card" key={coin.symbol}><Link to={`/coins/${coin.symbol}`}><h2>{coin.symbol} <small>{coin.name}</small></h2></Link><p className="price">{money(coin.price)}</p><p>24h {pct(coin.change_24h)} · 7d {pct(coin.change_7d)}</p><p>Volume {money(coin.volume)} · MCap {money(coin.market_cap)}</p><PriceChart prices={coin.sparkline.slice(-48)} /></article>)}</div></section>;
}
