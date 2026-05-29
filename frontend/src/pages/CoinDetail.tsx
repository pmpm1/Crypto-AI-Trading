import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { api } from '../api/client';
import { PriceChart } from '../components/PriceChart';
import type { Coin } from '../types/models';

export function CoinDetail() {
  const { symbol = 'BTC' } = useParams();
  const [coin, setCoin] = useState<Coin | null>(null);
  useEffect(() => { api.coin(symbol).then(setCoin); }, [symbol]);
  if (!coin) return <p>Loading coin...</p>;
  return <section className="card"><h1>{coin.name} ({coin.symbol})</h1><p className="price">${coin.price.toLocaleString()}</p><p>24h: {coin.change_24h.toFixed(2)}% · 7d: {coin.change_7d.toFixed(2)}%</p><p>Volume: ${coin.volume.toLocaleString()} · Market cap: ${coin.market_cap.toLocaleString()}</p><PriceChart prices={coin.sparkline} /></section>;
}
