from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class PaginationParams(BaseModel):
    page: int = 1
    page_size: int = 20


class PaginatedResponse(BaseModel):
    items: list
    total: int
    page: int
    page_size: int


class DealerBase(BaseModel):
    name: str
    city: str
    status: str = "active"


class DealerCreate(DealerBase):
    pass


class DealerRead(DealerBase):
    id: UUID
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class TopicCreate(BaseModel):
    date: date
    title: str
    brief: str
    notes: str | None = None
    status: str = "draft"


class TopicRead(TopicCreate):
    id: UUID
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class BatchCreate(BaseModel):
    date: date
    topic_id: UUID
    dealer_ids: list[UUID]
    mode: str = "active_channels_only"


class BatchRead(BaseModel):
    id: UUID
    date: date
    topic_id: UUID
    status: str
    created_by: UUID
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class TaskRead(BaseModel):
    id: UUID
    batch_id: UUID
    dealer_id: UUID
    dealer_name: str
    channel_type: str
    topic_title: str
    status: str
    provider_code: str | None
    model_code: str | None
    current_text: str | None
    assigned_to: UUID | None
    updated_at: datetime


class TaskDetail(TaskRead):
    approved_text: str | None


class TaskUpdate(BaseModel):
    assigned_to: UUID | None = None
    status: str | None = None


class ManualVersionCreate(BaseModel):
    text: str


class VersionRead(BaseModel):
    id: UUID
    task_id: UUID
    source_type: str
    text: str
    provider_code: str | None
    model_code: str | None
