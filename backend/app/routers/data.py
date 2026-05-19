from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.common import APIResponse
from app.schemas.cost import CostSummaryResponse, CostTrendResponse, DashboardResponse
from app.schemas.resource import ResourceListResponse, ResourceResponse
from app.services import data_service

router = APIRouter()


@router.get("/resources", response_model=APIResponse[ResourceListResponse])
async def get_resources(
    data_source: str = Query("all", description="aws_live, dummy_seed veya all"),
    resource_type: str | None = Query(None, description="ec2, s3, rds, ebs"),
    db: AsyncSession = Depends(get_db),
):
    resources = await data_service.get_resources(db, data_source, resource_type)
    items = [ResourceResponse.model_validate(r) for r in resources]
    return APIResponse(data=ResourceListResponse(resources=items, total=len(items)))


@router.get("/costs/summary", response_model=APIResponse[CostSummaryResponse])
async def get_cost_summary(
    data_source: str = Query("all"),
    days: int = Query(30, ge=1, le=365),
    db: AsyncSession = Depends(get_db),
):
    summary = await data_service.get_cost_summary(db, data_source, days)
    return APIResponse(data=CostSummaryResponse(**summary))


@router.get("/costs/trend", response_model=APIResponse[CostTrendResponse])
async def get_cost_trend(
    data_source: str = Query("all"),
    days: int = Query(30, ge=1, le=365),
    db: AsyncSession = Depends(get_db),
):
    trend = await data_service.get_cost_trend(db, data_source, days)
    return APIResponse(data=CostTrendResponse(trend=trend, period_days=days))


@router.get("/dashboard", response_model=APIResponse[DashboardResponse])
async def get_dashboard(
    data_source: str = Query("all"),
    days: int = Query(30, ge=1, le=365),
    db: AsyncSession = Depends(get_db),
):
    data = await data_service.get_dashboard_data(db, data_source, days)
    return APIResponse(data=DashboardResponse(**data))
