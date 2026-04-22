from uuid import UUID

from sqlalchemy import Select, func, select
from sqlalchemy.orm import Session

from app.models.entities import (
    ContentBatch,
    ContentTask,
    ContentTopic,
    ContentVersion,
    Dealer,
    DealerChannel,
    TaskStatus,
    User,
    VersionSource,
)


def create_batch_with_tasks(
    db: Session,
    *,
    date,
    topic_id: UUID,
    dealer_ids: list[UUID],
    user_id: UUID,
) -> ContentBatch:
    batch = ContentBatch(date=date, topic_id=topic_id, created_by=user_id)
    db.add(batch)
    db.flush()

    channels = db.scalars(
        select(DealerChannel).where(
            DealerChannel.dealer_id.in_(dealer_ids),
            DealerChannel.is_active.is_(True),
        )
    ).all()

    for channel in channels:
        task = ContentTask(
            batch_id=batch.id,
            dealer_id=channel.dealer_id,
            dealer_channel_id=channel.id,
            topic_id=topic_id,
            prompt_template_id=channel.prompt_template_id,
            status=TaskStatus.pending,
        )
        db.add(task)

    db.commit()
    db.refresh(batch)
    return batch


def list_tasks_stmt() -> Select:
    return (
        select(ContentTask, Dealer.name, DealerChannel.channel_type, ContentTopic.title)
        .join(Dealer, Dealer.id == ContentTask.dealer_id)
        .join(DealerChannel, DealerChannel.id == ContentTask.dealer_channel_id)
        .join(ContentTopic, ContentTopic.id == ContentTask.topic_id)
    )


def ensure_system_user(db: Session) -> UUID:
    user = db.scalar(select(User).where(User.email == "system@local"))
    if user:
        return user.id

    user = User(email="system@local", password_hash="disabled", role="system", is_active=True)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user.id


def add_manual_version(db: Session, task: ContentTask, text: str, user_id: UUID | None) -> ContentVersion:
    version = ContentVersion(
        task_id=task.id,
        source_type=VersionSource.human,
        text=text,
        created_by=user_id,
        created_at=func.now(),
    )
    task.current_text = text
    task.status = TaskStatus.review
    db.add(version)
    db.add(task)
    db.commit()
    db.refresh(version)
    return version
