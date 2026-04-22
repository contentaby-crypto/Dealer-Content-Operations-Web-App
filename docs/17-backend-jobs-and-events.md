# 17. Backend Jobs and Events

## Jobs
### create_batch_job
Создает задачи для выбранного набора дилеров/каналов.

### generate_task_job
Выполняет:
- prompt build
- provider call
- response normalization
- save version
- status update

### export_task_doc_job
Создает/обновляет Google Doc и сохраняет export record.

### ensure_drive_structure_job
Создает нужные папки и сохраняет linkage.

### send_notification_job
Отправляет Telegram notification.

### retry_failed_job
Переиспользует payload для повторной попытки.

## События
- batch.created
- task.created
- task.generation.succeeded
- task.generation.failed
- task.approved
- task.export.succeeded
- task.export.failed
- notification.sent
- notification.failed

## Оркестрация
MVP:
- orchestration на уровне application services + Celery chain/group/chord.

## Идемпотентность
Каждый job должен иметь:
- idempotency key;
- проверку current status;
- безопасный повтор без дублей.

## Dead letter policy
Если после N попыток операция неуспешна:
- статус `failed_permanent`;
- создается alert/log record;
- UI показывает действие для ручного retry.
