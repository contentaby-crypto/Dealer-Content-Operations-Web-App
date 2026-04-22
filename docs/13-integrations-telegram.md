# 13. Telegram Integrations

## Назначение
Telegram используется как канал операционных уведомлений:
- пакет готов;
- ссылки на папки доступны;
- тексты готовы к проверке;
- задача упала с ошибкой;
- уведомление дилеру/ответственному отправлено.

## Use Cases
1. Уведомление внутреннему менеджеру о готовности пакета.
2. Уведомление оператору о необходимости загрузить видео.
3. Уведомление о сбое критичной интеграции.
4. Повторная отправка уведомления вручную.

## Компоненты
### TelegramTemplateService
Шаблоны сообщений:
- batch_ready
- assets_required
- task_failed
- handoff_ready

### TelegramDeliveryService
- send_message
- retry_message
- log_delivery_result

## Конфигурация
Должно настраиваться через UI/DB:
- bot token ref;
- recipient groups;
- chat ids / thread ids;
- шаблон по типу события.

## Ограничения
- rate limits;
- idempotent retries;
- логирование response payload;
- escape/formatting safety.

## Notification lifecycle
```text
created -> queued -> sending -> sent
                      ↘ failed -> retrying -> sent/failed_permanent
```

## Правила
- отправка не должна блокировать UI;
- отсутствие Telegram не должно откатывать утвержденный контент;
- повторная отправка не создает новую задачу.
