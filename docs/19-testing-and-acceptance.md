# 19. Testing and Acceptance

## Виды тестов
### Unit
- prompt builder
- status transition rules
- provider resolver
- validation logic

### Integration
- API endpoints
- DB repositories
- job orchestration
- export service with mocks
- telegram service with mocks

### Contract
- provider adapters
- normalized response shape
- structured output compatibility

### E2E
- create topic
- create batch
- generate
- edit
- approve
- export
- notify

## Acceptance Criteria for MVP
1. Админ может создать дилера и каналы.
2. Контент-менеджер может создать тему на дату.
3. Контент-менеджер может создать batch.
4. Система создает задачи по активным каналам.
5. Система может сгенерировать текст через выбранный provider.
6. Редактор может изменить и утвердить текст.
7. Система может создать Google Doc и сохранить ссылку.
8. Система может создать Drive-папки и сохранить ссылки.
9. Система может отправить Telegram-уведомление.
10. При ошибке доступны лог и retry.

## Test data
Нужны fixtures:
- 3 дилера
- 6 каналов
- 2 prompt templates
- 1 тема на дату
- 1 provider per vendor
- mocked provider responses
