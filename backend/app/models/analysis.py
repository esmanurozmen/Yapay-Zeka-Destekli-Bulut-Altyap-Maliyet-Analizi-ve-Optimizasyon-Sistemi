import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Index, Numeric, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class AIAnalysis(Base):
    __tablename__ = "ai_analyses"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    resource_summary: Mapped[dict | None] = mapped_column(JSONB)
    prompt_sent: Mapped[str | None] = mapped_column(Text)
    recommendations: Mapped[dict | None] = mapped_column(JSONB)
    total_potential_saving: Mapped[Decimal | None] = mapped_column(Numeric(12, 2))
    model_used: Mapped[str | None] = mapped_column(String(100))
    data_source: Mapped[str] = mapped_column(String(20), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    __table_args__ = (
        Index("idx_ai_analyses_created_at", created_at.desc()),
    )
