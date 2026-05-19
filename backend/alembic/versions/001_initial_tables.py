"""initial_tables

Revision ID: 001
Revises:
Create Date: 2026-04-12

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = "001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "resources",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("resource_id", sa.String(255), unique=True, nullable=False),
        sa.Column("resource_type", sa.String(50), nullable=False),
        sa.Column("name", sa.String(255), nullable=True),
        sa.Column("region", sa.String(50), nullable=True),
        sa.Column("details", postgresql.JSONB, nullable=True),
        sa.Column("status", sa.String(50), nullable=True),
        sa.Column("data_source", sa.String(20), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("idx_resources_type", "resources", ["resource_type"])
    op.create_index("idx_resources_data_source", "resources", ["data_source"])
    op.create_index("idx_resources_region", "resources", ["region"])

    op.create_table(
        "cost_records",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "resource_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("resources.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("service_name", sa.String(100), nullable=False),
        sa.Column("amount", sa.Numeric(12, 4), nullable=False),
        sa.Column("currency", sa.String(10), server_default="USD"),
        sa.Column("period_start", sa.Date, nullable=False),
        sa.Column("period_end", sa.Date, nullable=False),
        sa.Column("granularity", sa.String(20), server_default="daily"),
        sa.Column("data_source", sa.String(20), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("idx_cost_records_resource_id", "cost_records", ["resource_id"])
    op.create_index("idx_cost_records_service_name", "cost_records", ["service_name"])
    op.create_index("idx_cost_records_period", "cost_records", ["period_start", "period_end"])
    op.create_index("idx_cost_records_data_source", "cost_records", ["data_source"])

    op.create_table(
        "ai_analyses",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("resource_summary", postgresql.JSONB, nullable=True),
        sa.Column("prompt_sent", sa.Text, nullable=True),
        sa.Column("recommendations", postgresql.JSONB, nullable=True),
        sa.Column("total_potential_saving", sa.Numeric(12, 2), nullable=True),
        sa.Column("model_used", sa.String(100), nullable=True),
        sa.Column("data_source", sa.String(20), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("idx_ai_analyses_created_at", "ai_analyses", [sa.text("created_at DESC")])

    op.create_table(
        "chat_messages",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("session_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("role", sa.String(20), nullable=False),
        sa.Column("content", sa.Text, nullable=False),
        sa.Column("context_data", postgresql.JSONB, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("idx_chat_messages_session_id", "chat_messages", ["session_id"])
    op.create_index("idx_chat_messages_created_at", "chat_messages", [sa.text("created_at DESC")])


def downgrade() -> None:
    op.drop_table("chat_messages")
    op.drop_table("ai_analyses")
    op.drop_table("cost_records")
    op.drop_table("resources")
