# Crypto AI Assistant

Crypto AI Assistant is an education-only market dashboard that combines crypto tracking with an MVP stock dashboard, stock news analysis, rule-based signals, macro-event intelligence, sector heatmaps, and simulated paper trading.

> **Safety disclaimer:** This app is for education only. It is not financial advice. Predictions are not guaranteed. The app does not connect broker APIs, does not place real orders, and does not auto-buy or auto-sell real money.

## Features

- Crypto overview endpoint and navigation retained for existing crypto workflows.
- Stock dashboard at `/stocks` with price, 1d/5d/1m changes, volume, market cap, simple charts, latest signal, and latest sentiment.
- Stock detail page at `/stocks/:symbol` with company info, recent news, sentiment, signal context, related macro events, and paper buy/sell buttons.
- Stock news analysis that classifies positive, neutral, or negative tone, affected company/sector, summaries, and possible market impact.
- Macro intelligence at `/market-intelligence` for events such as war, geopolitical tension, oil crisis, inflation, interest rate changes, AI boom, chip shortage, and broader market news.
- Sector heatmap for Technology, Semiconductor, Defense, Energy, Airline, Tourism, Banking, Real Estate, Healthcare, and Crypto.
- Rule-based stock signals using safer wording such as possible, may, watch, caution, and risk increased.
- Paper trading simulation for both `crypto` and `stock` asset types with portfolio P/L calculations.

## Tech Stack

- React + TypeScript + Vite frontend
- FastAPI + Python backend
- PostgreSQL via Docker Compose
- SQLAlchemy models
- Pydantic schemas
- Alembic migration scaffold

## Setup

1. Copy environment variables:

   ```bash
   cp .env.example .env
   ```

2. Add optional API keys to `.env`:

   ```env
   STOCK_API_PROVIDER=alpha_vantage
   ALPHA_VANTAGE_API_KEY=
   FINNHUB_API_KEY=
   OPENAI_API_KEY=
   ```

   The MVP includes deterministic fallback/demo data so the app can run locally without paid market-data access. Alpha Vantage and Finnhub keys are reserved for production provider integrations, and OpenAI-compatible APIs should only be used for summaries, event classification, market-impact explanation, and sentiment explanation.

3. Start the full app:

   ```bash
   docker compose up --build
   ```

4. Open:

   - Frontend: <http://localhost:5173>
   - Backend docs: <http://localhost:8000/docs>

## Backend Endpoints

### Stocks

- `GET /api/stocks`
- `GET /api/stocks/{symbol}`
- `GET /api/stocks/{symbol}/history`
- `GET /api/stocks/{symbol}/news`
- `GET /api/stocks/{symbol}/signals`
- `POST /api/stocks/watchlist`
- `GET /api/stocks/watchlist`
- `DELETE /api/stocks/watchlist/{symbol}`

### Macro Intelligence

- `GET /api/macro-events`
- `GET /api/macro-events/{event_id}`
- `GET /api/sector-analysis`
- `GET /api/market-sentiment`

### Paper Trading

- `POST /api/paper-trading/trades`
- `GET /api/paper-trading/trades`
- `GET /api/paper-trading/portfolio`

## MVP Stock List

The initial stock universe includes AAPL, MSFT, NVDA, TSLA, AMZN, META, GOOG, TSM, Toyota (`TM`), Sony (`SONY`), and Mitsubishi Heavy Industries fallback symbol (`MHVYF`).

## Development

Run backend tests locally:

```bash
cd backend
PYTHONPATH=.. pytest
```

Build the frontend locally:

```bash
cd frontend
npm install
npm run build
```

## Financial Safety Rules

- Paper trading only.
- No broker API connections.
- No real-money trading.
- No guaranteed-profit language.
- Signals are rule-based risk indicators, not instructions.
- AI output, when enabled, must be phrased as probabilistic/risk-style commentary and must never guarantee predictions.
