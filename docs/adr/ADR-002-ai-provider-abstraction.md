# ADR-002: AI Provider Abstraction

## Status
Accepted

## Context
Система должна поддерживать несколько AI providers и модели с различными API и форматом ответов.

## Decision
Вводится provider gateway:
- единый internal request/response contract;
- отдельный adapter на каждого provider;
- бизнес-логика работает только с normalized response.

## Consequences
### Positive
- проще добавлять новые providers;
- меньше vendor lock-in;
- проще тестировать.

### Negative
- нужен дополнительный слой маппинга;
- часть provider-specific возможностей придется капсулировать.
