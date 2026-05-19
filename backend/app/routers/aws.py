import logging
from datetime import date, timedelta

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.common import APIResponse
from app.services import aws_service, cost_service, data_service

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/fetch", response_model=APIResponse)
async def fetch_aws_data(db: AsyncSession = Depends(get_db)):
    try:
        resources = await aws_service.fetch_all_resources()
    except Exception as e:
        logger.error("AWS resource fetch failed: %s", e)
        raise HTTPException(status_code=502, detail=f"AWS bağlantı hatası: {str(e)}")

    resources_synced = await data_service.upsert_resources(db, resources, data_source="aws_live")

    end_date = date.today()
    start_date = end_date - timedelta(days=30)
    try:
        cost_records = await cost_service.fetch_cost_and_usage(start_date, end_date)
    except Exception as e:
        logger.error("Cost Explorer fetch failed: %s", e)
        cost_records = []

    costs_synced = await data_service.insert_cost_records(db, cost_records, data_source="aws_live")

    services_found = list({r["service_name"] for r in cost_records}) if cost_records else []

    return APIResponse(
        message="AWS verileri başarıyla çekildi",
        data={
            "resources_synced": resources_synced,
            "cost_records_synced": costs_synced,
            "services_found": services_found,
            "period": {"start": start_date.isoformat(), "end": end_date.isoformat()},
        },
    )


@router.get("/status", response_model=APIResponse)
async def aws_status(db: AsyncSession = Depends(get_db)):
    from sqlalchemy import func, select
    from app.models import Resource, CostRecord

    res_count = await db.execute(
        select(func.count(Resource.id)).where(Resource.data_source == "aws_live")
    )
    cost_count = await db.execute(
        select(func.count(CostRecord.id)).where(CostRecord.data_source == "aws_live")
    )
    last_update_result = await db.execute(
        select(func.max(Resource.updated_at)).where(Resource.data_source == "aws_live")
    )
    last_sync_value = last_update_result.scalar()

    return APIResponse(
        data={
            "resource_count": res_count.scalar() or 0,
            "cost_record_count": cost_count.scalar() or 0,
            "last_sync": last_sync_value.isoformat() if last_sync_value else None,
        }
    )
