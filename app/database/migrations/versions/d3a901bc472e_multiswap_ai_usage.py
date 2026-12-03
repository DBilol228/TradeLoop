"""MultiSwap composition and AI usage accounting; preserve existing trades."""
from alembic import op
import sqlalchemy as sa

revision = "d3a901bc472e"
down_revision = "05d0ac6c9d71"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table("trade_items",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("trade_id", sa.Integer(), sa.ForeignKey("trades.id", ondelete="CASCADE"), nullable=False),
        sa.Column("listing_id", sa.Integer(), sa.ForeignKey("listings.id"), nullable=False),
        sa.Column("side", sa.String(10), nullable=False),
        sa.CheckConstraint("side IN ('offered', 'requested')"),
        sa.UniqueConstraint("trade_id", "listing_id"))
    for column in ("trade_id", "listing_id"):
        op.create_index("ix_trade_items_" + column, "trade_items", [column])
    op.execute("INSERT INTO trade_items (trade_id, listing_id, side) SELECT id, offered_listing_id, 'offered' FROM trades")
    op.execute("INSERT INTO trade_items (trade_id, listing_id, side) SELECT id, requested_listing_id, 'requested' FROM trades")
    op.create_table("ai_usage",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="SET NULL")),
        sa.Column("operation", sa.String(30), nullable=False),
        sa.Column("model", sa.String(100), nullable=False),
        sa.Column("status", sa.String(20), nullable=False),
        sa.Column("prompt_tokens", sa.Integer()),
        sa.Column("completion_tokens", sa.Integer()),
        sa.Column("duration_ms", sa.Integer(), nullable=False),
        sa.Column("estimated_cost_usd", sa.Numeric(18, 8)),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    for column in ("user_id", "operation", "created_at"):
        op.create_index("ix_ai_usage_" + column, "ai_usage", [column])


def downgrade():
    # Downgrade would discard bundle composition: require an explicit data migration instead.
    raise RuntimeError("MultiSwap downgrade requires preserving bundle history first")
