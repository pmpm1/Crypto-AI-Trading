import { useEffect, useState } from 'react';
import { api } from '../api/client';
import type { NewsItem } from '../types/models';

export function News() {
  const [news, setNews] = useState<NewsItem[]>([]);
  useEffect(() => { api.news().then(setNews); }, []);
  return <section><h1>Crypto News + Sentiment</h1><div className="list">{news.map((item) => <article className="card" key={item.id}><h3><a href={item.url} target="_blank">{item.title}</a></h3><p>{item.symbol ?? 'Market'} · {item.source} · <strong className={item.sentiment}>{item.sentiment}</strong> ({item.sentiment_score.toFixed(2)})</p></article>)}</div></section>;
}
