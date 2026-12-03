"""Add private text messages for trade participants."""
from alembic import op
import sqlalchemy as sa

revision = "a1d52e3b7890"
down_revision = "c810d2cb4c96"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table("trade_messages",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("trade_id", sa.Integer(), sa.ForeignKey("trades.id", ondelete="CASCADE"), nullable=False),
        sa.Column("sender_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("client_id", sa.Uuid(), nullable=False),
        sa.Column("body", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("read_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint("length(trim(body)) BETWEEN 1 AND 2000", name="message_body_length"),
        sa.UniqueConstraint("trade_id", "sender_id", "client_id", name="uq_message_sender_client"))
    op.create_index("ix_trade_messages_trade_id_id", "trade_messages", ["trade_id", "id"])


def downgrade():
    op.drop_table("trade_messages")
