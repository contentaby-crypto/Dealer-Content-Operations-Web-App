# Prompt Contract

## Цель
Зафиксировать единый формат работы с prompt templates, чтобы менять промпты без изменения кода.

## Структура шаблона
### System Prompt
Определяет:
- роль модели;
- брендовые ограничения;
- tone of voice;
- запрещенные формулировки;
- требования к формату.

### User Prompt Template
Использует переменные:
- `{{topic_title}}`
- `{{topic_brief}}`
- `{{dealer_name}}`
- `{{dealer_city}}`
- `{{channel_type}}`
- `{{char_limit}}`
- `{{style_profile}}`

## Пример
```text
Напиши пост для канала {{channel_type}}.
Тема: {{topic_title}}
Контекст: {{topic_brief}}
Дилер: {{dealer_name}} ({{dealer_city}})
Ограничение длины: {{char_limit}}
```

## Выход
Предпочтительно structured output:
```json
{
  "title": "optional",
  "body": "post text",
  "warnings": []
}
```

Если structured output недоступен:
- сохраняется raw text;
- downstream validation извлекает body.

## Валидация
Перед отправкой в provider:
- все обязательные переменные заменены;
- prompt не пустой;
- длина не превышает технический лимит провайдера.
