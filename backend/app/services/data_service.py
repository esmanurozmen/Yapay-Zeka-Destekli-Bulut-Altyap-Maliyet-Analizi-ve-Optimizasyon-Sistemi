import uuid
from datetime import date, timedelta
from decimal import Decimal

from sqlalchemy import delete, func, select
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import AIAnalysis, ChatMessage, CostRecord, Resource


def _apply_data_source_filter(stmt, model, data_source: str | None):
    if data_source and data_source != "all":
        stmt = stmt.where(model.data_source == data_source)
    return stmt


async def get_resources(
    db: AsyncSession,
    data_source: str | None = "all",
    resource_type: str | None = None,
) -> list[Resource]:
    stmt = select(Resource).order_by(Resource.created_at.desc())
    stmt = _apply_data_source_filter(stmt, Resource, data_source)
    if resource_type:
        stmt = stmt.where(Resource.resource_type == resource_type)
    result = await db.execute(stmt)
    return list(result.scalars().all())


async def get_cost_summary(
    db: AsyncSession,
    data_source: str | None = "all",
    days: int = 30,
) -> dict:
    cutoff = date.today() - timedelta(days=days)

    total_stmt = select(func.coalesce(func.sum(CostRecord.amount), 0)).where(
        CostRecord.period_start >= cutoff
    )
    total_stmt = _apply_data_source_filter(total_stmt, CostRecord, data_source)
    total_result = await db.execute(total_stmt)
    total_cost = total_result.scalar() or Decimal("0")

    by_service_stmt = (
        select(
            CostRecord.service_name,
            func.sum(CostRecord.amount).label("total_amount"),
        )
        .where(CostRecord.period_start >= cutoff)
        .group_by(CostRecord.service_name)
        .order_by(func.sum(CostRecord.amount).desc())
    )
    by_service_stmt = _apply_data_source_filter(by_service_stmt, CostRecord, data_source)
    service_result = await db.execute(by_service_stmt)
    services = service_result.all()

    by_service = []
    for svc in services:
        pct = float(svc.total_amount / total_cost * 100) if total_cost else 0.0
        by_service.append(
            {"service_name": svc.service_name, "total_amount": svc.total_amount, "percentage": round(pct, 2)}
        )

    resource_count_stmt = select(func.count(Resource.id))
    resource_count_stmt = _apply_data_source_filter(resource_count_stmt, Resource, data_source)
    rc_result = await db.execute(resource_count_stmt)
    resource_count = rc_result.scalar() or 0

    return {
        "total_cost": total_cost,
        "currency": "USD",
        "period_days": days,
        "by_service": by_service,
        "resource_count": resource_count,
    }


async def get_cost_trend(
    db: AsyncSession,
    data_source: str | None = "all",
    days: int = 30,
) -> list[dict]:
    cutoff = date.today() - timedelta(days=days)
    stmt = (
        select(
            CostRecord.period_start.label("date"),
            func.sum(CostRecord.amount).label("amount"),
        )
        .where(CostRecord.period_start >= cutoff)
        .group_by(CostRecord.period_start)
        .order_by(CostRecord.period_start)
    )
    stmt = _apply_data_source_filter(stmt, CostRecord, data_source)
    result = await db.execute(stmt)
    return [{"date": row.date, "amount": row.amount} for row in result.all()]


async def get_cost_by_region(
    db: AsyncSession,
    data_source: str | None = "all",
    days: int = 30,
) -> list[dict]:
    cutoff = date.today() - timedelta(days=days)
    stmt = (
        select(
            Resource.region,
            func.sum(CostRecord.amount).label("total_amount"),
        )
        .join(Resource, CostRecord.resource_id == Resource.id, isouter=True)
        .where(CostRecord.period_start >= cutoff)
        .group_by(Resource.region)
        .order_by(func.sum(CostRecord.amount).desc())
    )
    stmt = _apply_data_source_filter(stmt, CostRecord, data_source)
    result = await db.execute(stmt)
    return [{"region": row.region or "unknown", "total_amount": row.total_amount} for row in result.all()]


async def get_dashboard_data(
    db: AsyncSession,
    data_source: str | None = "all",
    days: int = 30,
) -> dict:
    summary = await get_cost_summary(db, data_source, days)
    trend = await get_cost_trend(db, data_source, days)
    by_region = await get_cost_by_region(db, data_source, days)

    top_service = summary["by_service"][0]["service_name"] if summary["by_service"] else None

    latest_analysis_stmt = (
        select(AIAnalysis.total_potential_saving)
        .order_by(AIAnalysis.created_at.desc())
        .limit(1)
    )
    analysis_result = await db.execute(latest_analysis_stmt)
    potential_saving = analysis_result.scalar()

    return {
        "total_cost": summary["total_cost"],
        "currency": "USD",
        "resource_count": summary["resource_count"],
        "top_service": top_service,
        "potential_saving": potential_saving,
        "by_service": summary["by_service"],
        "cost_trend": trend,
        "by_region": by_region,
    }


async def upsert_resources(
    db: AsyncSession,
    resources: list[dict],
    data_source: str = "aws_live",
) -> int:
    if not resources:
        return 0

    count = 0
    for res in resources:
        res["data_source"] = data_source
        res.setdefault("id", uuid.uuid4())
        stmt = pg_insert(Resource).values(**res)
        stmt = stmt.on_conflict_do_update(
            index_elements=["resource_id"],
            set_={
                "name": stmt.excluded.name,
                "region": stmt.excluded.region,
                "details": stmt.excluded.details,
                "status": stmt.excluded.status,
                "data_source": stmt.excluded.data_source,
                "updated_at": func.now(),
            },
        )
        await db.execute(stmt)
        count += 1

    return count


async def insert_cost_records(
    db: AsyncSession,
    records: list[dict],
    data_source: str = "aws_live",
) -> int:
    if not records:
        return 0

    for rec in records:
        rec["data_source"] = data_source
        rec.setdefault("id", uuid.uuid4())

    await db.execute(CostRecord.__table__.insert(), records)
    return len(records)


async def delete_by_data_source(
    db: AsyncSession,
    data_source: str,
) -> dict:
    r1 = await db.execute(delete(CostRecord).where(CostRecord.data_source == data_source))
    r2 = await db.execute(delete(AIAnalysis).where(AIAnalysis.data_source == data_source))
    r3 = await db.execute(delete(Resource).where(Resource.data_source == data_source))
    return {
        "cost_records_deleted": r1.rowcount,
        "analyses_deleted": r2.rowcount,
        "resources_deleted": r3.rowcount,
    }


async def get_dummy_status(db: AsyncSession) -> dict:
    res_count = await db.execute(
        select(func.count(Resource.id)).where(Resource.data_source == "dummy_seed")
    )
    cost_count = await db.execute(
        select(func.count(CostRecord.id)).where(CostRecord.data_source == "dummy_seed")
    )
    date_range = await db.execute(
        select(
            func.min(CostRecord.period_start),
            func.max(CostRecord.period_end),
        ).where(CostRecord.data_source == "dummy_seed")
    )
    row = date_range.one_or_none()
    return {
        "resource_count": res_count.scalar() or 0,
        "cost_record_count": cost_count.scalar() or 0,
        "date_range_start": row[0] if row else None,
        "date_range_end": row[1] if row else None,
    }
