export type Coin = { symbol: string; name: string; coingecko_id: string; price: number; change_24h: number; change_7d: number; volume: number; market_cap: number; sparkline: number[]; updated_at?: string };
export type NewsItem = { id: number; title: string; url: string; source: string; symbol?: string; sentiment: 'positive' | 'neutral' | 'negative'; sentiment_score: number; published_at: string };
export type Signal = { symbol: string; label: string; confidence: number; rationale: string; disclaimer: string };
export type Holding = { symbol: string; quantity: number; average_cost: number; current_price: number; market_value: number; unrealized_pnl: number };
export type Portfolio = { cash_balance: number; realized_pnl: number; total_value: number; holdings: Holding[]; trades: Record<string, string | number>[]; disclaimer: string };
export type Alert = { id: number; symbol: string; metric: string; direction: string; threshold: number; active: boolean; created_at: string };
