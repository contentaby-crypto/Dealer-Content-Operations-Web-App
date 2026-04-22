# Dealer Content Operations Web App

Пакет документации для продолжения разработки в Codex.

## Назначение
Проект переводит текущий Make-automation blueprint в web-приложение для управления ежедневным производством контента для дилеров:
- планирование тем по датам;
- генерация постов по дилерам и каналам;
- редактура и согласование;
- работа с видео-ассетами и папками;
- уведомления через Telegram;
- экспорт в Google Docs / Google Drive;
- поддержка нескольких AI-провайдеров: OpenAI, Gemini, Perplexity.

## Исходная проблема
Текущий процесс живет внутри Make-сценария и смешивает:
- справочники дилеров;
- правила генерации;
- создание папок;
- интеграции с Sheets/Docs/Drive/Telegram;
- ручной операционный handoff.

В новой системе это разделяется на доменные сущности, интерфейсы и фоновые процессы.

## Что входит в пакет
- продуктовые требования;
- бизнес-правила;
- роли и доступы;
- user flows;
- API-контракты;
- архитектура backend/frontend;
- схема БД;
- интеграции;
- AI provider layer;
- тестирование и критерии приемки;
- ADR-решения;
- инструкция для Codex в `AGENTS.md`.

## Структура
```text
.
├── README.md
├── AGENTS.md
├── CONTRIBUTING.md
├── docs
│   ├── 00-context-and-goals.md
│   ├── 01-scope.md
│   ├── 02-business-rules.md
│   ├── 03-roles-and-access.md
│   ├── 04-user-flows.md
│   ├── 05-functional-requirements.md
│   ├── 06-non-functional-requirements.md
│   ├── 07-system-architecture.md
│   ├── 08-domain-model.md
│   ├── 09-database-schema.md
│   ├── 10-api-contract.md
│   ├── 11-ai-provider-gateway.md
│   ├── 12-integrations-google.md
│   ├── 13-integrations-telegram.md
│   ├── 14-generation-pipeline.md
│   ├── 15-statuses-and-workflows.md
│   ├── 16-frontend-spec.md
│   ├── 17-backend-jobs-and-events.md
│   ├── 18-observability-and-security.md
│   ├── 19-testing-and-acceptance.md
│   ├── 20-roadmap-and-phases.md
│   ├── 21-blueprint-to-product-mapping.md
│   ├── 22-repo-analysis-and-improvements.md
│   ├── prompts
│   │   ├── prompt-contract.md
│   │   └── prompt-versioning.md
│   └── adr
│       ├── ADR-001-monolith-first.md
│       ├── ADR-002-ai-provider-abstraction.md
│       └── ADR-003-google-drive-as-mvp-storage.md
```

## Рекомендуемый старт в Codex
1. Прочитать `AGENTS.md`.
2. Прочитать `docs/07-system-architecture.md`.
3. Прочитать `docs/08-domain-model.md`, `docs/09-database-schema.md`, `docs/10-api-contract.md`.
4. Реализовать MVP по фазе 1 из `docs/20-roadmap-and-phases.md`.
5. Все архитектурные компромиссы фиксировать новыми ADR.

## Definition of Done для MVP
- можно создать пакет контента на дату;
- система создает задачи по дилерам и каналам;
- AI provider выбирается конфигурацией;
- посты генерируются в фоне;
- результат можно редактировать и утверждать;
- создаются Drive-папки и документы;
- уведомления уходят через Telegram;
- статусы, версии и ошибки сохраняются в БД.

## Рекомендуемые шаги по созданию MVP

MVP 1
справочник дилеров и каналов
календарь тем
библиотека промптов
запуск генерации на дату
список задач
ручная редактура
экспорт в Google Docs
создание папок на Drive
Telegram-уведомления по шаблону


MVP 2
роли и права доступа
версия промптов
версия текстов
история изменений
журнал ошибок
ретраи задач
дашборд по производительности

MVP 3
dealer portal
загрузка видео прямо в web-интерфейс
согласование дилером
интеграция с публикацией в соцсети
аналитика: что сгенерировано, что утверждено, что ушло в публикацию
