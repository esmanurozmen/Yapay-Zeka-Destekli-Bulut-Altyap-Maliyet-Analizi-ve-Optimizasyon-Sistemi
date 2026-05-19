from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class ChatMessageRequest(BaseModel):
    session_id: UUID
    message: str


class ChatMessageResponse(BaseModel):
    session_id: UUID
    role: str
    content: str
    created_at: datetime


class ChatHistoryItem(BaseModel):
    id: UUID
    role: str
    content: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ChatHistoryResponse(BaseModel):
    session_id: UUID
    messages: list[ChatHistoryItem]
    total: int
