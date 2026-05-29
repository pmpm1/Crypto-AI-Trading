from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api import macro, paper, stocks
from backend.app.core.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Crypto AI Assistant", description="Education-only crypto, stock, news, macro intelligence, and paper trading API.")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(stocks.router)
app.include_router(macro.router)
app.include_router(paper.router)


@app.get("/api/crypto")
def crypto_overview():
    return {
        "assets": [
            {"symbol": "BTC", "name": "Bitcoin", "price": 68000, "change_1d": 1.2},
            {"symbol": "ETH", "name": "Ethereum", "price": 3500, "change_1d": 0.8},
        ],
        "disclaimer": "This app is for education only. It is not financial advice. Predictions are not guaranteed.",
    }


@app.get("/api/health")
def health():
    return {"status": "ok"}
