# 15. Statuses and Workflows

## Batch statuses
- draft
- ready
- generating
- generated_partial
- generated
- failed
- closed

## Task statuses
- created
- queued_for_generation
- generating
- generated
- generation_failed
- editing
- approved
- export_queued
- exported
- export_failed
- waiting_assets
- ready_for_handoff
- notification_queued
- notified
- notification_failed
- completed

## Основные переходы
```text
created -> queued_for_generation -> generating -> generated
generated -> editing -> approved
approved -> export_queued -> exported
exported -> waiting_assets -> ready_for_handoff
ready_for_handoff -> notification_queued -> notified -> completed
```

## Ошибочные переходы
- generating -> generation_failed
- export_queued -> export_failed
- notification_queued -> notification_failed

## Правила переходов
- approve возможен только после generated/editing;
- export возможен только после approved;
- notified не равен completed, если внутренний процесс не завершен;
- completed требует фиксированного handoff outcome.

## История статусов
Каждый переход обязан писать:
- from_status
- to_status
- actor
- reason
- timestamp

## UI отображение
- красный: failed states
- желтый: waiting / queued
- зеленый: approved / exported / completed
- серый: created/draft
