# ADR-003: Google Drive as MVP Asset Storage

## Status
Accepted

## Context
Текущий процесс уже завязан на Google Drive и Google Docs. Полная миграция на собственное object storage увеличит срок запуска MVP.

## Decision
Для MVP Google Drive остается внешним хранилищем файлов и папок, но приложение хранит статус и linkage у себя в БД.

## Consequences
### Positive
- быстрый запуск;
- минимальная ломка текущего процесса;
- проще adoption командой.

### Negative
- зависимость от квот и прав доступа Google;
- хранение файлов вне основной системы;
- в будущем возможна миграция на S3-compatible storage.
