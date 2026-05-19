from datetime import datetime
from uuid import UUID
from typing import Any

from pydantic import BaseModel


class ResourceResponse(BaseModel):
    id: UUID
    resource_id: str
    resource_type: str
    name: str | None = None
    region: str | None = None
    details: dict[str, Any] | None = None
    status: str | None = None
    data_source: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class ResourceListResponse(BaseModel):
    resources: list[ResourceResponse]
    total: int
