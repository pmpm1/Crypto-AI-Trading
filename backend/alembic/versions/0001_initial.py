"""initial schema

Revision ID: 0001_initial
Revises:
Create Date: 2026-05-29
"""
from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table("coin_markets", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("symbol", sa.String(16), nullable=False), sa.Column("name", sa.String(64), nullable=False), sa.Column("coingecko_id", sa.String(64), nullable=False), sa.Column("price", sa.Float(), nullable=False), sa.Column("change_24h", sa.Float(), nullable=False), sa.Column("change_7d", sa.Float(), nullable=False), sa.Column("volume", sa.Float(), nullable=False), sa.Column("market_cap", sa.Float(), nullable=False), sa.Column("sparkline", sa.Text(), nullable=False), sa.Column("updated_at", sa.DateTime(), nullable=False), sa.UniqueConstraint("coingecko_id"), sa.UniqueConstraint("symbol"))
    op.create_index("ix_coin_markets_symbol", "coin_markets", ["symbol"])
    op.create_table("news_items", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("external_id", sa.String(128), nullable=False), sa.Column("title", sa.String(512), nullable=False), sa.Column("url", sa.String(1024), nullable=False), sa.Column("source", sa.String(128), nullable=False), sa.Column("symbol", sa.String(16)), sa.Column("sentiment", sa.String(16), nullable=False), sa.Column("sentiment_score", sa.Float(), nullable=False), sa.Column("published_at", sa.DateTime(), nullable=False), sa.Column("created_at", sa.DateTime(), nullable=False), sa.UniqueConstraint("external_id"))
    op.create_index("ix_news_items_external_id", "news_items", ["external_id"])
    op.create_index("ix_news_items_symbol", "news_items", ["symbol"])
    op.create_table("portfolios", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("cash_balance", sa.Float(), nullable=False), sa.Column("realized_pnl", sa.Float(), nullable=False), sa.Column("updated_at", sa.DateTime(), nullable=False))
    op.create_table("trades", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("symbol", sa.String(16), nullable=False), sa.Column("side", sa.String(8), nullable=False), sa.Column("quantity", sa.Float(), nullable=False), sa.Column("price", sa.Float(), nullable=False), sa.Column("notional", sa.Float(), nullable=False), sa.Column("created_at", sa.DateTime(), nullable=False))
    op.create_index("ix_trades_symbol", "trades", ["symbol"])
    op.create_table("alerts", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("symbol", sa.String(16), nullable=False), sa.Column("metric", sa.String(32), nullable=False), sa.Column("direction", sa.String(8), nullable=False), sa.Column("threshold", sa.Float(), nullable=False), sa.Column("active", sa.Boolean(), nullable=False), sa.Column("created_at", sa.DateTime(), nullable=False))
    op.create_index("ix_alerts_symbol", "alerts", ["symbol"])
    op.create_table("holdings", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("portfolio_id", sa.Integer(), nullable=False), sa.Column("symbol", sa.String(16), nullable=False), sa.Column("quantity", sa.Float(), nullable=False), sa.Column("average_cost", sa.Float(), nullable=False), sa.ForeignKeyConstraint(["portfolio_id"], ["portfolios.id"]), sa.UniqueConstraint("portfolio_id", "symbol", name="uq_portfolio_symbol"))
    op.create_index("ix_holdings_symbol", "holdings", ["symbol"])


def downgrade():
    op.drop_table("holdings")
    op.drop_table("alerts")
    op.drop_table("trades")
    op.drop_table("portfolios")
    op.drop_table("news_items")
    op.drop_table("coin_markets")
