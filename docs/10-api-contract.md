# 10. API Contract

## Общие правила
- Base path: `/api/v1`
- JSON only
- Auth required for all admin endpoints
- Pagination for lists: `page`, `page_size`, `sort`, `filter`
- Long-running operations return job reference

## Auth
### POST /auth/login
Request:
```json
{"email":"admin@example.com","password":"***"}
```

### POST /auth/refresh
### POST /auth/logout
### GET /auth/me

## Dealers
### GET /dealers
### POST /dealers
### GET /dealers/{dealer_id}
### PATCH /dealers/{dealer_id}
### DELETE /dealers/{dealer_id}  # soft delete preferred

## Dealer Channels
### GET /dealers/{dealer_id}/channels
### POST /dealers/{dealer_id}/channels
### PATCH /dealer-channels/{id}
### DELETE /dealer-channels/{id}

## Topics
### GET /topics
### POST /topics
### GET /topics/{id}
### PATCH /topics/{id}

## Prompt Templates
### GET /prompt-templates
### POST /prompt-templates
### PATCH /prompt-templates/{id}
### POST /prompt-templates/{id}/clone

## Batches
### GET /batches
### POST /batches
Body example:
```json
{
  "date": "2026-04-22",
  "topic_id": "uuid",
  "dealer_ids": ["uuid1", "uuid2"],
  "mode": "active_channels_only"
}
```

### POST /batches/{batch_id}/generate
Body example:
```json
{
  "provider": "openai",
  "model": "gpt-5.4",
  "override_prompt_template_id": null,
  "priority": "normal"
}
```

Response:
```json
{
  "batch_id": "uuid",
  "job_id": "uuid",
  "status": "queued"
}
```

### GET /batches/{batch_id}
### GET /batches/{batch_id}/tasks

## Tasks
### GET /tasks
Filters:
- date
- dealer_id
- channel_type
- status
- provider
- assigned_to

### GET /tasks/{task_id}
### PATCH /tasks/{task_id}
Editable fields:
- assigned_to
- notes
- manual flags

### POST /tasks/{task_id}/regenerate
### POST /tasks/{task_id}/approve
### POST /tasks/{task_id}/reject
### POST /tasks/{task_id}/export
### POST /tasks/{task_id}/send-notification

## Versions
### GET /tasks/{task_id}/versions
### POST /tasks/{task_id}/versions/manual
Request:
```json
{
  "text": "manual edited text"
}
```

## AI Providers
### GET /ai/providers
### POST /ai/providers
### PATCH /ai/providers/{id}
### GET /ai/models
### POST /ai/models
### PATCH /ai/models/{id}

## Jobs
### GET /jobs/{job_id}
Response:
```json
{
  "id": "uuid",
  "type": "generate_batch",
  "status": "running",
  "progress": 0.42,
  "error": null
}
```

## Notifications
### GET /notifications
### POST /notifications/{id}/retry

## Exports
### GET /exports
### POST /exports/{id}/retry
