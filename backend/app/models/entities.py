from __future__ import annotations

import enum
import uuid
from datetime import date, datetime

from sqlalchemy import Boolean, Date, DateTime, Enum, ForeignKey, Integer, String, Text, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.models.common import TimestampMixin, UUIDPrimaryKeyMixin


class DealerStatus(str, enum.Enum):
    active = "active"
    inactive = "inactive"


class ChannelType(str, enum.Enum):
    telegram = "telegram"
    instagram = "instagram"
    facebook = "facebook"


class TopicStatus(str, enum.Enum):
    draft = "draft"
    approved = "approved"


class BatchStatus(str, enum.Enum):
    draft = "draft"
    queued = "queued"
    generating = "generating"
    completed = "completed"
    failed = "failed"


class TaskStatus(str, enum.Enum):
    pending = "pending"
    generating = "generating"
    generated = "generated"
    review = "review"
    approved = "approved"
    exported = "exported"
    failed = "failed"


class VersionSource(str, enum.Enum):
    ai = "ai"
    human = "human"


class User(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(64), nullable=False, default="admin")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


class Dealer(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "dealers"

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    city: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[DealerStatus] = mapped_column(Enum(DealerStatus), default=DealerStatus.active)


class PromptTemplate(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "prompt_templates"

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    channel_type: Mapped[ChannelType] = mapped_column(Enum(ChannelType), nullable=False)
    system_prompt: Mapped[str] = mapped_column(Text, nullable=False)
    user_prompt_template: Mapped[str] = mapped_column(Text, nullable=False)
    version: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


class DealerChannel(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "dealer_channels"

    dealer_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("dealers.id"), nullable=False)
    channel_type: Mapped[ChannelType] = mapped_column(Enum(ChannelType), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    char_limit: Mapped[int] = mapped_column(Integer, nullable=False, default=1200)
    style_profile: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    prompt_template_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("prompt_templates.id"), nullable=True
    )

    dealer: Mapped[Dealer] = relationship()


class ContentTopic(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "content_topics"

    date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    brief: Mapped[str] = mapped_column(Text, nullable=False)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[TopicStatus] = mapped_column(Enum(TopicStatus), default=TopicStatus.draft)


class ContentBatch(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "content_batches"

    date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    topic_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("content_topics.id"), nullable=False)
    status: Mapped[BatchStatus] = mapped_column(Enum(BatchStatus), default=BatchStatus.draft)
    created_by: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)


class ContentTask(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "content_tasks"
    __table_args__ = (UniqueConstraint("batch_id", "dealer_id", "dealer_channel_id"),)

    batch_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("content_batches.id"), nullable=False)
    dealer_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("dealers.id"), nullable=False)
    dealer_channel_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("dealer_channels.id"), nullable=False)
    topic_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("content_topics.id"), nullable=False)
    prompt_template_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("prompt_templates.id"), nullable=True
    )
    status: Mapped[TaskStatus] = mapped_column(Enum(TaskStatus), default=TaskStatus.pending)
    current_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    approved_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    provider_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    model_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    assigned_to: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)

    dealer: Mapped[Dealer] = relationship()
    channel: Mapped[DealerChannel] = relationship()
    topic: Mapped[ContentTopic] = relationship()


class ContentVersion(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "content_versions"

    task_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("content_tasks.id"), nullable=False, index=True)
    source_type: Mapped[VersionSource] = mapped_column(Enum(VersionSource), nullable=False)
    text: Mapped[str] = mapped_column(Text, nullable=False)
    provider_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    model_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    prompt_template_version: Mapped[int | None] = mapped_column(Integer, nullable=True)
    raw_response: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    usage: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    citations: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    created_by: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)


class TaskStatusHistory(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "task_status_history"

    task_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("content_tasks.id"), nullable=False, index=True)
    from_status: Mapped[TaskStatus | None] = mapped_column(Enum(TaskStatus), nullable=True)
    to_status: Mapped[TaskStatus] = mapped_column(Enum(TaskStatus), nullable=False)
    reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    actor_user_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
