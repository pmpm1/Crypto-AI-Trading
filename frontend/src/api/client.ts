import type { Alert, Coin, NewsItem, Portfolio, Signal } from '../types/models';

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000';
async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, { headers: { 'Content-Type': 'application/json' }, ...init });
  if (!response.ok) throw new Error(await response.text());
  return response.json() as Promise<T>;
}
export const api = {
  coins: () => request<Coin[]>('/api/coins'),
  coin: (symbol: string) => request<Coin>(`/api/coins/${symbol}`),
  news: () => request<NewsItem[]>('/api/news'),
  signals: () => request<Signal[]>('/api/signals'),
  portfolio: () => request<Portfolio>('/api/paper-trade/portfolio'),
  buy: (symbol: string, quantity: number) => request<Portfolio>('/api/paper-trade/buy', { method: 'POST', body: JSON.stringify({ symbol, quantity }) }),
  sell: (symbol: string, quantity: number) => request<Portfolio>('/api/paper-trade/sell', { method: 'POST', body: JSON.stringify({ symbol, quantity }) }),
  alerts: () => request<Alert[]>('/api/alerts'),
  createAlert: (payload: { symbol: string; metric: string; direction: string; threshold: number }) => request<Alert>('/api/alerts', { method: 'POST', body: JSON.stringify(payload) }),
};
