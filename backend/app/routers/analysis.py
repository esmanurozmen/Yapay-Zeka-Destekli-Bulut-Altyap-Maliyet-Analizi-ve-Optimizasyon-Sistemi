import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import AIAnalysis
from app.schemas.common import APIResponse
from app.schemas.analysis import AnalysisHistoryItem, AnalysisHistoryResponse, AnalysisRunResponse, RecommendationItem
from app.services.ai_service import AIService
from app.services import data_service

router = APIRouter()


@router.post("/run", response_model=APIResponse[AnalysisRunResponse])
async def run_analysis(
    include_dummy: bool = Query(False, description="Dummy verileri analize dahil et"),
    db: AsyncSession = Depends(get_db),
):
    ds = "all" if include_dummy else "aws_live"

    summary = await data_service.get_cost_summary(db, data_source=ds, days=30)
    resources = await data_service.get_resources(db, data_source=ds)

    resource_summary = {
        "total_resources": len(resources),
        "by_type": {},
        "resource_details": [],
    }
    for r in resources:
        rtype = r.resource_type
        resource_summary["by_type"][rtype] = resource_summary["by_type"].get(rtype, 0) + 1
        resource_summary["resource_details"].append({
            "resource_id": r.resource_id,
            "type": r.resource_type,
            "name": r.name,
            "region": r.region,
            "status": r.status,
            "details": r.details,
        })

    ai_svc = AIService()
    try:
        result = await ai_svc.analyze_costs(resource_summary, summary)
    except Exception as e:
        error_msg = str(e)
        if "429" in error_msg or "quota" in error_msg.lower():
            raise HTTPException(status_code=429, detail="Gemini API rate limit aşıldı. Lütfen birkaç dakika bekleyip tekrar deneyin.")
        raise HTTPException(status_code=502, detail=f"Gemini API hatası: {error_msg[:200]}")

    analysis = AIAnalysis(
        id=uuid.uuid4(),
        resource_summary=resource_summary,
        prompt_sent=result["prompt_sent"],
        recommendations=result["recommendations"],
        total_potential_saving=result["total_potential_saving"],
        model_used=result["model_used"],
        data_source=ds,
    )
    db.add(analysis)
    await db.flush()

    recs_raw = result["recommendations"].get("recommendations", [])
    recommendations = [RecommendationItem(**r) for r in recs_raw]
    analysis_summary = result["recommendations"].get("summary", "")

    return APIResponse(
        message="Analiz tamamlandı",
        data=AnalysisRunResponse(
            id=analysis.id,
            recommendations=recommendations,
            summary=analysis_summary,
            total_potential_saving=result["total_potential_saving"],
            model_used=result["model_used"],
            created_at=datetime.now(timezone.utc),
        ),
    )


@router.get("/latest", response_model=APIResponse)
async def get_latest_analysis(db: AsyncSession = Depends(get_db)):
    stmt = select(AIAnalysis).order_by(AIAnalysis.created_at.desc()).limit(1)
    result = await db.execute(stmt)
    analysis = result.scalar_one_or_none()

    if not analysis:
        return APIResponse(message="Henüz analiz yapılmadı", data=None)

    recs = analysis.recommendations.get("recommendations", []) if analysis.recommendations else []
    return APIResponse(
        data={
            "id": str(analysis.id),
            "recommendations": recs,
            "summary": analysis.recommendations.get("summary", "") if analysis.recommendations else "",
            "total_potential_saving": float(analysis.total_potential_saving) if analysis.total_potential_saving else 0,
            "model_used": analysis.model_used,
            "data_source": analysis.data_source,
            "created_at": analysis.created_at.isoformat() if analysis.created_at else None,
        },
    )


@router.get("/detail/{analysis_id}", response_model=APIResponse)
async def get_analysis_detail(
    analysis_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    stmt = select(AIAnalysis).where(AIAnalysis.id == analysis_id)
    result = await db.execute(stmt)
    analysis = result.scalar_one_or_none()

    if not analysis:
        raise HTTPException(status_code=404, detail="Analiz bulunamadı")

    recs = analysis.recommendations.get("recommendations", []) if analysis.recommendations else []
    return APIResponse(
        data={
            "id": str(analysis.id),
            "recommendations": recs,
            "summary": analysis.recommendations.get("summary", "") if analysis.recommendations else "",
            "total_potential_saving": float(analysis.total_potential_saving) if analysis.total_potential_saving else 0,
            "model_used": analysis.model_used,
            "data_source": analysis.data_source,
            "created_at": analysis.created_at.isoformat() if analysis.created_at else None,
        },
    )


@router.get("/history", response_model=APIResponse[AnalysisHistoryResponse])
async def get_analysis_history(
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: AsyncSession = Depends(get_db),
):
    count_stmt = select(func.count(AIAnalysis.id))
    count_result = await db.execute(count_stmt)
    total = count_result.scalar() or 0

    stmt = (
        select(AIAnalysis)
        .order_by(AIAnalysis.created_at.desc())
        .limit(limit)
        .offset(offset)
    )
    result = await db.execute(stmt)
    analyses = result.scalars().all()

    items = []
    for a in analyses:
        rec_count = len(a.recommendations.get("recommendations", [])) if a.recommendations else 0
        items.append(
            AnalysisHistoryItem(
                id=a.id,
                total_potential_saving=a.total_potential_saving,
                model_used=a.model_used,
                recommendation_count=rec_count,
                data_source=a.data_source,
                created_at=a.created_at,
            )
        )

    return APIResponse(data=AnalysisHistoryResponse(analyses=items, total=total))
