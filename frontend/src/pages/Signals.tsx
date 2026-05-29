import { useEffect, useState } from 'react';
import { api } from '../api/client';
import type { Signal } from '../types/models';

export function Signals() {
  const [signals, setSignals] = useState<Signal[]>([]);
  useEffect(() => { api.signals().then(setSignals); }, []);
  return <section><h1>Rule-Based Signals</h1><div className="grid">{signals.map((signal) => <article className="card" key={signal.symbol}><h2>{signal.symbol}: {signal.label}</h2><progress value={signal.confidence} max="100" /><p>Confidence: {signal.confidence}/100</p><p>{signal.rationale}</p><small>{signal.disclaimer}</small></article>)}</div></section>;
}
