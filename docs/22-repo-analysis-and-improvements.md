# 22. Repo Analysis and Improvement Proposals

## Цель
Зафиксировать текущую зрелость репозитория и предложить минимальные инкременты, которые ускорят переход от набора спецификаций к исполнимому MVP.

## Текущее состояние
1. Репозиторий содержит детальную продуктовую и архитектурную документацию, включая доменную модель, API, интеграции, pipeline и roadmap.
2. В репозитории отсутствуют backend/frontend директории и исполнимый код (скелет проекта и инфраструктурные файлы).
3. Присутствуют только 3 ADR (monolith-first, AI provider abstraction, Google Drive as MVP storage).

## Сильные стороны
- Хорошо описан целевой домен вокруг `ContentTask` и статусов.
- Зафиксированы ограничения по AI provider abstraction и требованиям к воспроизводимости генераций.
- Есть фазовый план и базовые acceptance criteria для MVP.

## Выявленные пробелы
### 1) Нет bootstrap-инфраструктуры для реализации Phase 0
Roadmap ожидает foundation-слой (backend/frontend skeleton, auth, DB + Alembic), но в репозитории нет кода и стартовых конфигураций.

### 2) Недоопределен operational baseline
Документы описывают observability/security на уровне требований, но нет минимального operational runbook:
- как запускать локально;
- какие env-переменные обязательны;
- как валидировать health/readiness;
- как включается structured logging и tracing.

### 3) Не зафиксирован versioning policy в CI-процессе
Есть правило изменения версии, но не описано:
- где хранится версия (single source of truth);
- кто и когда повышает;
- как это проверяется в CI.

### 4) Не определена стратегия идемпотентности для jobs
Требование есть, но не формализованы:
- idempotency key schema;
- дедупликация повторных запусков;
- правила retry + backoff + dead-letter handling.

### 5) Недостаточно contract-уровня для интеграций
Есть high-level контракт API и provider layer, но не хватает executable contracts:
- OpenAPI source file;
- JSON Schema для payload'ов jobs;
- canonical fixtures для provider adapters.

## Рекомендуемый план улучшений (минимальные инкременты)

### Increment A (1 PR): Foundation bootstrap
- Создать `backend/` (FastAPI app, settings, health endpoints, Alembic init).
- Создать `frontend/` (Next.js app shell, базовый layout, страница tasks list заглушка).
- Добавить `docker-compose.yml` (postgres, redis, backend, frontend).
- Добавить `Makefile`/`justfile` с командами `dev`, `test`, `lint`, `migrate`.

**Критерий готовности:** проект поднимается одной командой, `/health` отвечает 200.

### Increment B (1 PR): Domain vertical slice
- Реализовать минимальные сущности: `Dealer`, `DealerChannel`, `Topic`, `ContentBatch`, `ContentTask`.
- Прогнать миграции только через Alembic.
- Добавить `GET /tasks` с фильтрацией и пагинацией (как основной экран).

**Критерий готовности:** можно получить список задач со статусами без интеграций.

### Increment C (1 PR): Job orchestration baseline
- Добавить Celery worker + Redis broker.
- Реализовать job `generate_task_content` с idempotency key.
- Ввести таблицу `job_runs`/`generation_runs` с полями воспроизводимости (provider, model, template_version, raw_response, error).

**Критерий готовности:** повторный запуск job с тем же ключом не создает дубликаты.

### Increment D (1 PR): Provider gateway contract tests
- Ввести internal provider contract в коде (DTO + mapper).
- Добавить хотя бы 1 adapter (OpenAI) через gateway интерфейс.
- Написать contract tests на normalized response shape.

**Критерий готовности:** доменная логика не зависит от vendor-specific response.

### Increment E (1 PR): Integration safety baseline
- Обертки внешних клиентов (Google/Telegram) с timeout/retry/structured logging.
- Стандартизовать обработку ошибок интеграций и маппинг в статус задач.

**Критерий готовности:** интеграционная ошибка видна в task/job status и пригодна для retry.

## Новые документы/ADR, которые стоит добавить
1. `ADR-004-job-idempotency-and-retry-policy.md`
2. `ADR-005-versioning-and-release-policy.md`
3. `docs/22-repo-bootstrap-plan.md` (пошаговый bootstrap checklist)
4. `docs/23-local-development-runbook.md`
5. `docs/24-api-openapi-source.md` (single source of truth)

## Приоритет на ближайшие 2 недели
1. Increment A
2. Increment B
3. Increment C

Это даст исполнимый каркас, позволит рано валидировать доменную модель и подготовит безопасное подключение AI/интеграций без vendor lock-in.
