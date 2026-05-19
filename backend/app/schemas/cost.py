from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class CostRecordResponse(BaseModel):
    id: UUID
    resource_id: UUID | None = None
    service_name: str
    amount: Decimal
    currency: str
    period_start: date
    period_end: date
    granularity: str
    data_source: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ServiceCostItem(BaseModel):
    service_name: str
    total_amount: Decimal
    percentage: float


class CostSummaryResponse(BaseModel):
    total_cost: Decimal
    currency: str = "USD"
    period_days: int
    by_service: list[ServiceCostItem]
    resource_count: int


class CostTrendItem(BaseModel):
    date: date
    amount: Decimal


class CostTrendResponse(BaseModel):
    trend: list[CostTrendItem]
    period_days: int


class DashboardResponse(BaseModel):
    total_cost: Decimal
    currency: str = "USD"
    resource_count: int
    top_service: str | None = None
    potential_saving: Decimal | None = None
    by_service: list[ServiceCostItem]
    cost_trend: list[CostTrendItem]
    by_region: list[dict] | None = None
