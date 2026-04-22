from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.entities import ContentTask, ContentTopic, Dealer, VersionSource
from app.schemas.common import (
    BatchCreate,
    BatchRead,
    DealerCreate,
    DealerRead,
    ManualVersionCreate,
    TaskDetail,
    TaskRead,
    TaskUpdate,
    TopicCreate,
    TopicRead,
    VersionRead,
)
from app.services.tasks import add_manual_version, create_batch_with_tasks, ensure_system_user, list_tasks_stmt

router = APIRouter()


@router.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/dealers", response_model=list[DealerRead])
def list_dealers(db: Session = Depends(get_db)):
    return db.scalars(select(Dealer).order_by(Dealer.created_at.desc())).all()


@router.post("/dealers", response_model=DealerRead)
def create_dealer(payload: DealerCreate, db: Session = Depends(get_db)):
    dealer = Dealer(**payload.model_dump())
    db.add(dealer)
    db.commit()
    db.refresh(dealer)
    return dealer


@router.get("/topics", response_model=list[TopicRead])
def list_topics(db: Session = Depends(get_db)):
    return db.scalars(select(ContentTopic).order_by(ContentTopic.date.desc())).all()


@router.post("/topics", response_model=TopicRead)
def create_topic(payload: TopicCreate, db: Session = Depends(get_db)):
    topic = ContentTopic(**payload.model_dump())
    db.add(topic)
    db.commit()
    db.refresh(topic)
    return topic


@router.post("/batches", response_model=BatchRead)
def create_batch(payload: BatchCreate, db: Session = Depends(get_db)):
    user_id = ensure_system_user(db)
    batch = create_batch_with_tasks(
        db,
        date=payload.date,
        topic_id=payload.topic_id,
        dealer_ids=payload.dealer_ids,
        user_id=user_id,
    )
    return batch


@router.get("/tasks", response_model=list[TaskRead])
def list_tasks(
    db: Session = Depends(get_db),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=200),
    status: str | None = None,
):
    stmt = list_tasks_stmt()
    if status:
        stmt = stmt.where(ContentTask.status == status)

    rows = db.execute(stmt.offset((page - 1) * page_size).limit(page_size)).all()
    items = []
    for task, dealer_name, channel_type, topic_title in rows:
        items.append(
            TaskRead(
                id=task.id,
                batch_id=task.batch_id,
                dealer_id=task.dealer_id,
                dealer_name=dealer_name,
                channel_type=channel_type.value,
                topic_title=topic_title,
                status=task.status.value,
                provider_code=task.provider_code,
                model_code=task.model_code,
                current_text=task.current_text,
                assigned_to=task.assigned_to,
                updated_at=task.updated_at,
            )
        )
    return items


@router.get("/tasks/{task_id}", response_model=TaskDetail)
def get_task(task_id: UUID, db: Session = Depends(get_db)):
    row = db.execute(list_tasks_stmt().where(ContentTask.id == task_id)).first()
    if not row:
        raise HTTPException(status_code=404, detail="Task not found")

    task, dealer_name, channel_type, topic_title = row
    return TaskDetail(
        id=task.id,
        batch_id=task.batch_id,
        dealer_id=task.dealer_id,
        dealer_name=dealer_name,
        channel_type=channel_type.value,
        topic_title=topic_title,
        status=task.status.value,
        provider_code=task.provider_code,
        model_code=task.model_code,
        current_text=task.current_text,
        approved_text=task.approved_text,
        assigned_to=task.assigned_to,
        updated_at=task.updated_at,
    )


@router.patch("/tasks/{task_id}", response_model=TaskDetail)
def update_task(task_id: UUID, payload: TaskUpdate, db: Session = Depends(get_db)):
    task = db.get(ContentTask, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    if payload.assigned_to is not None:
        task.assigned_to = payload.assigned_to
    if payload.status is not None:
        task.status = payload.status

    db.add(task)
    db.commit()
    return get_task(task_id, db)


@router.get("/tasks/{task_id}/versions", response_model=list[VersionRead])
def list_versions(task_id: UUID, db: Session = Depends(get_db)):
    from app.models.entities import ContentVersion

    rows = db.scalars(
        select(ContentVersion).where(ContentVersion.task_id == task_id).order_by(ContentVersion.created_at.desc())
    ).all()
    return [
        VersionRead(
            id=row.id,
            task_id=row.task_id,
            source_type=row.source_type.value,
            text=row.text,
            provider_code=row.provider_code,
            model_code=row.model_code,
        )
        for row in rows
    ]


@router.post("/tasks/{task_id}/versions/manual", response_model=VersionRead)
def create_manual_version(task_id: UUID, payload: ManualVersionCreate, db: Session = Depends(get_db)):
    task = db.get(ContentTask, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    version = add_manual_version(db, task, payload.text, user_id=None)
    return VersionRead(
        id=version.id,
        task_id=version.task_id,
        source_type=VersionSource.human.value,
        text=version.text,
        provider_code=version.provider_code,
        model_code=version.model_code,
    )
