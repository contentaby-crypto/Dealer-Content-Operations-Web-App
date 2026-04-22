# 18. Observability and Security

## Логирование
Структурированные логи обязательны для:
- API requests
- background jobs
- provider calls
- Google integrations
- Telegram deliveries

Обязательные поля:
- request_id
- job_id
- task_id
- batch_id
- dealer_id
- provider_code
- model_code
- external_request_id
- status
- error_code

## Мониторинг
- health endpoints
- queue depth
- job failure rate
- provider latency
- export failure rate
- notification failure rate

## Error tracking
- Sentry for backend/frontend
- source maps for frontend
- release tagging

## Security
- secrets only in secret manager/env;
- encrypt provider credentials at rest;
- rotate tokens;
- CSRF protection if cookie auth;
- rate limiting for login and critical endpoints.

## Access control
- RBAC by role
- audit log for admin actions
- masking secrets in UI
- no secret values in logs

## Backup and recovery
- daily DB backups
- migration rollback plan
- exportable audit data
