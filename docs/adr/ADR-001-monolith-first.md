# ADR-001: Modular Monolith First

## Status
Accepted

## Context
Проект требует быстрой поставки MVP, а основные риски находятся в доменной логике и интеграциях, а не в межсервисном масштабировании.

## Decision
Строим modular monolith:
- единый backend deployable;
- явные модули;
- изоляция через application/domain boundaries.

## Consequences
### Positive
- быстрее delivery;
- проще локальная разработка;
- легче менять доменную модель.

### Negative
- в будущем может понадобиться extraction отдельных сервисов;
- нужно строго следить за границами модулей.
