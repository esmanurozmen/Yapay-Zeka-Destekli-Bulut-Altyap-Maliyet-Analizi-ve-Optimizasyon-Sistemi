import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, Query
from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import ChatMessage
from app.schemas.chat import ChatHistoryItem, ChatHistoryResponse, ChatMessageRequest, ChatMessageResponse
from app.schemas.common import APIResponse
from app.services.ai_service import AIService
from app.services import data_service

router = APIRouter()


@router.get("/sessions", response_model=APIResponse)
async def list_chat_sessions(
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    stmt = (
        select(
            ChatMessage.session_id,
            func.min(ChatMessage.created_at).label("started_at"),
            func.max(ChatMessage.created_at).label("last_at"),
            func.count(ChatMessage.id).label("msg_count"),
        )
        .group_by(ChatMessage.session_id)
        .order_by(func.max(ChatMessage.created_at).desc())
        .limit(limit)
    )
    result = await db.execute(stmt)
    rows = result.all()

    sessions = []
    for row in rows:
        preview_stmt = (
            select(ChatMessage.content)
            .where(ChatMessage.session_id == row.session_id, ChatMessage.role == "user")
            .order_by(ChatMessage.created_at.asc())
            .limit(1)
        )
        preview_result = await db.execute(preview_stmt)
        first_msg = preview_result.scalar()

        sessions.append({
            "session_id": str(row.session_id),
            "started_at": row.started_at.isoformat() if row.started_at else None,
            "last_at": row.last_at.isoformat() if row.last_at else None,
            "message_count": row.msg_count,
            "preview": (first_msg[:80] + "...") if first_msg and len(first_msg) > 80 else first_msg,
        })

    return APIResponse(data={"sessions": sessions, "total": len(sessions)})


@router.post("/message", response_model=APIResponse[ChatMessageResponse])
async def send_message(
    request: ChatMessageRequest,
    db: AsyncSession = Depends(get_db),
):
    user_msg = ChatMessage(
        id=uuid.uuid4(),
        session_id=request.session_id,
        role="user",
        content=request.message,
    )
    db.add(user_msg)
    await db.flush()

    context = await data_service.get_cost_summary(db, data_source="all", days=30)
    resources = await data_service.get_resources(db, data_source="all")
    context["resources"] = [
        {"name": r.name, "type": r.resource_type, "region": r.region, "status": r.status}
        for r in resources[:20]
    ]

    history_stmt = (
        select(ChatMessage)
        .where(ChatMessage.session_id == request.session_id)
        .order_by(ChatMessage.created_at.asc())
    )
    history_result = await db.execute(history_stmt)
    history_msgs = history_result.scalars().all()
    history = [{"role": m.role, "content": m.content} for m in history_msgs]

    ai_svc = AIService()
    ai_response = await ai_svc.chat_response(
        user_message=request.message,
        context=context,
        history=history,
    )

    assistant_msg = ChatMessage(
        id=uuid.uuid4(),
        session_id=request.session_id,
        role="assistant",
        content=ai_response,
        context_data={"resource_count": len(resources), "total_cost": str(context.get("total_cost", 0))},
    )
    db.add(assistant_msg)
    await db.flush()

    return APIResponse(
        data=ChatMessageResponse(
            session_id=request.session_id,
            role="assistant",
            content=ai_response,
            created_at=datetime.now(timezone.utc),
        ),
    )


@router.get("/history/{session_id}", response_model=APIResponse[ChatHistoryResponse])
async def get_chat_history(
    session_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    stmt = (
        select(ChatMessage)
        .where(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.created_at.asc())
    )
    result = await db.execute(stmt)
    messages = result.scalars().all()

    items = [ChatHistoryItem.model_validate(m) for m in messages]
    return APIResponse(
        data=ChatHistoryResponse(
            session_id=session_id,
            messages=items,
            total=len(items),
        ),
    )


@router.delete("/session/{session_id}", response_model=APIResponse)
async def delete_chat_session(
    session_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    stmt = delete(ChatMessage).where(ChatMessage.session_id == session_id)
    await db.execute(stmt)
    return APIResponse(
        success=True,
        message="Sohbet kayıtları silindi.",
        data={"deleted_session_id": str(session_id)},
    )
