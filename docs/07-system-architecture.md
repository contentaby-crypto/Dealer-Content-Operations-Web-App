# 07. System Architecture

## Архитектурный стиль
MVP: modular monolith.

Причины:
- высокая связанность доменной логики;
- ограниченный объем команды;
- необходимость быстро собрать рабочую систему;
- сложность пока не требует микросервисов.

## Основные подсистемы
### Frontend
- Next.js admin application
- SSR/CSR hybrid
- pages:
  - dashboard
  - calendar
  - tasks
  - task detail
  - dealers
  - prompts
  - AI providers
  - logs

### Backend API
- FastAPI
- модульная структура:
  - auth
  - dealers
  - channels
  - topics
  - prompts
  - batches
  - tasks
  - versions
  - exports
  - notifications
  - ai
  - integrations
  - audit

### Async Layer
- Celery + Redis
- jobs:
  - create_drive_structure
  - generate_content
  - export_doc
  - send_telegram_message
  - retry_failed_operation
  - sync_provider_models (optional later)

### Database
- PostgreSQL
- источник истины для:
  - статусов;
  - версий;
  - ссылок;
  - конфигурации;
  - аудита.

### External Integrations
- Google Sheets (migration bridge or fallback)
- Google Drive
- Google Docs
- Telegram Bot API
- AI providers:
  - OpenAI
  - Gemini
  - Perplexity

## Высокоуровневая схема
```text
Next.js UI
   ↓
FastAPI REST API
   ↓
Application Services
   ├── Domain Services
   ├── Provider Gateway
   ├── Export Service
   ├── Notification Service
   └── Batch Orchestrator
   ↓
PostgreSQL / Redis
   ↓
External APIs
```

## Принцип разделения
- Domain layer не знает о Google/Telegram SDK.
- Provider Gateway возвращает normalized response.
- Интеграционные адаптеры не принимают продуктовых решений.

## Папочная структура backend (рекомендация)
```text
backend/
  app/
    api/
    core/
    db/
    domain/
    services/
    integrations/
      ai/
      google/
      telegram/
    jobs/
    schemas/
    models/
    repositories/
    tests/
```

## Папочная структура frontend (рекомендация)
```text
frontend/
  src/
    app/
    components/
    features/
      batches/
      tasks/
      dealers/
      prompts/
      providers/
    lib/
    api/
    hooks/
    types/
```
