from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class RecommendationItem(BaseModel):
    category: str
    resource_id: str | None = None
    resource_type: str | None = None
    current_config: str | None = None
    suggested_config: str | None = None
    estimated_monthly_saving: Decimal | None = None
    confidence: str | None = None
    explanation: str | None = None


class AnalysisRunResponse(BaseModel):
    id: UUID
    recommendations: list[RecommendationItem]
    summary: str | None = None
    total_potential_saving: Decimal | None = None
    model_used: str | None = None
    created_at: datetime


class AnalysisHistoryItem(BaseModel):
    id: UUID
    total_potential_saving: Decimal | None = None
    model_used: str | None = None
    recommendation_count: int
    data_source: str
    created_at: datetime


class AnalysisHistoryResponse(BaseModel):
    analyses: list[AnalysisHistoryItem]
    total: int
