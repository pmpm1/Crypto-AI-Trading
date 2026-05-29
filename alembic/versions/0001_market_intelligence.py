"""market intelligence tables

Revision ID: 0001_market_intelligence
Revises:
Create Date: 2026-05-29
"""
from alembic import op
import sqlalchemy as sa

revision = "0001_market_intelligence"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table("assets", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("symbol", sa.String(32), nullable=False), sa.Column("name", sa.String(128), nullable=False), sa.Column("asset_type", sa.String(16), nullable=False), sa.Column("sector", sa.String(64)), sa.Column("exchange", sa.String(64)), sa.Column("market_cap", sa.Float()), sa.UniqueConstraint("symbol", "asset_type", name="uq_asset_symbol_type"))
    op.create_table("stock_prices", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("symbol", sa.String(32), nullable=False), sa.Column("price", sa.Float(), nullable=False), sa.Column("change_1d", sa.Float(), nullable=False), sa.Column("change_5d", sa.Float(), nullable=False), sa.Column("change_1m", sa.Float(), nullable=False), sa.Column("volume", sa.Float(), nullable=False), sa.Column("market_cap", sa.Float()), sa.Column("timestamp", sa.DateTime(), nullable=False))
    op.create_table("stock_news", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("symbol", sa.String(32), nullable=False), sa.Column("title", sa.String(255), nullable=False), sa.Column("url", sa.String(512), nullable=False), sa.Column("source", sa.String(128), nullable=False), sa.Column("published_at", sa.DateTime(), nullable=False), sa.Column("sentiment", sa.String(16), nullable=False), sa.Column("sentiment_score", sa.Float(), nullable=False), sa.Column("affected_company", sa.String(128)), sa.Column("affected_sector", sa.String(64)), sa.Column("summary", sa.Text(), nullable=False), sa.Column("possible_market_impact", sa.Text(), nullable=False))
    op.create_table("macro_events", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("title", sa.String(255), nullable=False), sa.Column("event_type", sa.String(64), nullable=False), sa.Column("sentiment", sa.String(16), nullable=False), sa.Column("severity", sa.Integer(), nullable=False), sa.Column("affected_sectors", sa.JSON(), nullable=False), sa.Column("affected_stocks", sa.JSON(), nullable=False), sa.Column("possible_positive_assets", sa.JSON(), nullable=False), sa.Column("possible_negative_assets", sa.JSON(), nullable=False), sa.Column("explanation", sa.Text(), nullable=False), sa.Column("confidence_score", sa.Integer(), nullable=False), sa.Column("source_url", sa.String(512)), sa.Column("created_at", sa.DateTime(), nullable=False))
    op.create_table("sector_analysis", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("sector", sa.String(64), unique=True, nullable=False), sa.Column("sentiment", sa.String(16), nullable=False), sa.Column("risk_level", sa.String(16), nullable=False), sa.Column("related_news_count", sa.Integer(), nullable=False), sa.Column("updated_at", sa.DateTime(), nullable=False))
    op.create_table("market_sentiment", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("label", sa.String(32), nullable=False), sa.Column("score", sa.Float(), nullable=False), sa.Column("risk_level", sa.String(16), nullable=False), sa.Column("summary", sa.Text(), nullable=False), sa.Column("created_at", sa.DateTime(), nullable=False))
    op.create_table("watchlist", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("symbol", sa.String(32), nullable=False), sa.Column("asset_type", sa.String(16), nullable=False), sa.Column("created_at", sa.DateTime(), nullable=False), sa.UniqueConstraint("symbol", "asset_type", name="uq_watchlist_symbol_type"))
    op.create_table("signals", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("symbol", sa.String(32), nullable=False), sa.Column("asset_type", sa.String(16), nullable=False), sa.Column("signal_type", sa.String(64), nullable=False), sa.Column("confidence_score", sa.Integer(), nullable=False), sa.Column("reason", sa.Text(), nullable=False), sa.Column("related_news_ids", sa.JSON(), nullable=False), sa.Column("related_macro_event_ids", sa.JSON(), nullable=False), sa.Column("created_at", sa.DateTime(), nullable=False))
    op.create_table("paper_trades", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("symbol", sa.String(32), nullable=False), sa.Column("asset_type", sa.String(16), nullable=False), sa.Column("side", sa.String(8), nullable=False), sa.Column("quantity", sa.Float(), nullable=False), sa.Column("price", sa.Float(), nullable=False), sa.Column("created_at", sa.DateTime(), nullable=False))
    op.create_table("paper_portfolio", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("symbol", sa.String(32), nullable=False), sa.Column("asset_type", sa.String(16), nullable=False), sa.Column("quantity", sa.Float(), nullable=False), sa.Column("average_cost", sa.Float(), nullable=False), sa.Column("last_price", sa.Float(), nullable=False), sa.Column("realized_pnl", sa.Float(), nullable=False), sa.Column("updated_at", sa.DateTime(), nullable=False), sa.UniqueConstraint("symbol", "asset_type", name="uq_portfolio_symbol_type"))


def downgrade():
    for table in ["paper_portfolio", "paper_trades", "signals", "watchlist", "market_sentiment", "sector_analysis", "macro_events", "stock_news", "stock_prices", "assets"]:
        op.drop_table(table)
