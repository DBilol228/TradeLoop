"""Add reviews from completed exchanges."""
from alembic import op
import sqlalchemy as sa

revision = "b2e63f4c8901"
down_revision = "a1d52e3b7890"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table("reviews",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("trade_id", sa.Integer(), sa.ForeignKey("trades.id"), nullable=False),
        sa.Column("author_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("recipient_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("rating", sa.Integer(), nullable=False),
        sa.Column("comment", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.CheckConstraint("rating BETWEEN 1 AND 5", name="review_rating_range"),
        sa.CheckConstraint("author_id != recipient_id", name="review_not_self"),
        sa.CheckConstraint("comment IS NULL OR length(comment) BETWEEN 1 AND 2000", name="review_comment_length"),
        sa.UniqueConstraint("trade_id", "author_id", name="uq_review_trade_author"))
    op.create_index("ix_reviews_recipient_id_id", "reviews", ["recipient_id", "id"])


def downgrade():
    op.drop_table("reviews")
