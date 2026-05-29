# Crypto AI Assistant MVP

Full-stack MVP for tracking crypto prices, news sentiment, rule-based signals, alerts, and safe paper trading simulation.

> **Safety:** This app is for education only, not financial advice. It does not place real exchange orders, does not support real-money auto trading, and does not promise guaranteed profit.

## Features

- Dashboard for BTC, ETH, SOL, XRP, and DOGE prices, 24h/7d change, volume, market cap, and lightweight price charts.
- FastAPI backend with PostgreSQL persistence and SQLAlchemy models.
- CoinGecko market-data integration with fallback demo data and HTTP error handling.
- CryptoPanic news integration with `.env` API key support and fallback demo news.
- Simple keyword sentiment classifier that stores positive/neutral/negative scores in the database.
- Rule-based signal engine:
  - 3%+ drop plus neutral/positive sentiment => `possible buy dip`
  - 5%+ drop plus negative sentiment => `high risk / wait`
  - 10%+ 24h rise => `avoid FOMO`
  - strong relative volume plus positive sentiment => `watch`
- Paper trading only with a default fake ¥100,000 balance, simulated buy/sell, holdings, and P/L tracking.
- Alerts UI and backend endpoints for price-change and sentiment alert definitions.
- Alembic initial migration and unit tests for the signal engine.

## Local setup

1. Copy environment defaults:

   ```bash
   cp .env.example .env
   ```

2. Optional: add API keys to `.env`:

   ```bash
   COINGECKO_API_KEY=your_key
   CRYPTOPANIC_API_KEY=your_key
   ```

3. Start the full stack:

   ```bash
   docker compose up --build
   ```

4. Open:

   - Frontend: http://localhost:5173
   - Backend docs: http://localhost:8000/docs
   - Health check: http://localhost:8000/health

## Backend endpoints

- `GET /api/coins`
- `GET /api/coins/{symbol}`
- `GET /api/news`
- `GET /api/signals`
- `POST /api/paper-trade/buy`
- `POST /api/paper-trade/sell`
- `GET /api/paper-trade/portfolio`
- `POST /api/alerts`
- `GET /api/alerts`

## Development commands

Backend:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=. pytest
uvicorn app.main:app --reload
```

Frontend:

```bash
cd frontend
npm install
npm run dev
npm run build
```

## Project structure

```text
backend/
  app/api/routes.py          FastAPI routes
  app/models/entities.py     SQLAlchemy models
  app/schemas/api.py         Pydantic schemas
  app/services/              Coin/news/sentiment/signal services
  alembic/                   Alembic config and initial migration
  tests/                     Unit tests
frontend/
  src/api/client.ts          Typed API client
  src/components/            Disclaimer and chart components
  src/pages/                 Dashboard, detail, news, signals, paper trading, settings
```

## Later work

Binance Spot Testnet integration can be added later only after paper trading works safely. Real-money auto trading is intentionally out of scope for this MVP.
