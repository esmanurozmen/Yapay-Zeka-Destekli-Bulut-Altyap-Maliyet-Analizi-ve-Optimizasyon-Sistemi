import json
from datetime import date
from decimal import Decimal

from fastapi import APIRouter, Depends, UploadFile, File
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import CostRecord, Resource
from app.schemas.common import APIResponse
from app.services import data_service
from app.services.dummy_service import generate_cost_records, generate_resources

router = APIRouter()


class _Encoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, (date,)):
            return o.isoformat()
        if isinstance(o, Decimal):
            return float(o)
        return super().default(o)


class DummySeedRequest(BaseModel):
    days_back: int = Field(90, ge=7, le=365)
    num_ec2: int = Field(5, ge=0, le=20)
    num_s3: int = Field(3, ge=0, le=10)
    num_rds: int = Field(2, ge=0, le=10)
    num_ebs: int = Field(6, ge=0, le=20)


@router.post("/seed", response_model=APIResponse)
async def seed_dummy_data(
    config: DummySeedRequest | None = None,
    db: AsyncSession = Depends(get_db),
):
    if config is None:
        config = DummySeedRequest()

    resources = generate_resources(
        num_ec2=config.num_ec2,
        num_s3=config.num_s3,
        num_rds=config.num_rds,
        num_ebs=config.num_ebs,
    )

    resources_synced = await data_service.upsert_resources(db, resources, data_source="dummy_seed")

    cost_records = generate_cost_records(resources, days_back=config.days_back)
    costs_synced = await data_service.insert_cost_records(db, cost_records, data_source="dummy_seed")

    return APIResponse(
        message="Dummy data başarıyla yüklendi",
        data={
            "resources_created": resources_synced,
            "cost_records_created": costs_synced,
            "days_back": config.days_back,
        },
    )


@router.delete("/clear", response_model=APIResponse)
async def clear_dummy_data(db: AsyncSession = Depends(get_db)):
    result = await data_service.delete_by_data_source(db, "dummy_seed")
    return APIResponse(
        message="Dummy data temizlendi",
        data=result,
    )


@router.get("/status", response_model=APIResponse)
async def dummy_status(db: AsyncSession = Depends(get_db)):
    status = await data_service.get_dummy_status(db)
    return APIResponse(data=status)


@router.get("/export")
async def export_all_data(db: AsyncSession = Depends(get_db)):
    res_result = await db.execute(select(Resource))
    resources = res_result.scalars().all()

    cost_result = await db.execute(select(CostRecord))
    costs = cost_result.scalars().all()

    export = {
        "resources": [
            {
                "resource_id": r.resource_id,
                "resource_type": r.resource_type,
                "name": r.name,
                "region": r.region,
                "status": r.status,
                "details": r.details,
                "data_source": r.data_source,
            }
            for r in resources
        ],
        "costs": [
            {
                "service_name": c.service_name,
                "amount": c.amount,
                "currency": c.currency,
                "period_start": c.period_start,
                "period_end": c.period_end,
                "granularity": c.granularity,
                "data_source": c.data_source,
            }
            for c in costs
        ],
    }

    content = json.dumps(export, cls=_Encoder, ensure_ascii=False, indent=2)
    return JSONResponse(
        content=json.loads(content),
        headers={"Content-Disposition": "attachment; filename=finops_data_export.json"},
    )


@router.post("/import", response_model=APIResponse)
async def import_data(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
):
    raw = await file.read()
    data = json.loads(raw)

    imported_resources = data.get("resources", [])
    imported_costs = data.get("costs", [])

    for r in imported_resources:
        r.setdefault("data_source", "dummy_seed")
    for c in imported_costs:
        c.setdefault("data_source", "dummy_seed")
        if isinstance(c.get("period_start"), str):
            c["period_start"] = date.fromisoformat(c["period_start"])
        if isinstance(c.get("period_end"), str):
            c["period_end"] = date.fromisoformat(c["period_end"])

    res_count = await data_service.upsert_resources(db, imported_resources, data_source="dummy_seed")
    cost_count = await data_service.insert_cost_records(db, imported_costs, data_source="dummy_seed")

    return APIResponse(
        message="Veri başarıyla yüklendi",
        data={"resources_imported": res_count, "cost_records_imported": cost_count},
    )
