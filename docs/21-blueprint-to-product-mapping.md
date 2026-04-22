# 21. Blueprint to Product Mapping

## Что было в blueprint
### 1. Создание папки дня
В продукте:
- `ensure_daily_folder(date)`

### 2. Создание папки `Видео`
В продукте:
- asset folder strategy inside drive service

### 3. JSON с дилерами и каналами
В продукте:
- таблицы `dealers` и `dealer_channels`

### 4. Чтение темы из Google Sheets по текущей дате
В продукте:
- `content_topics`
- optional sheets import bridge

### 5. Чтение промптов из Google Sheets
В продукте:
- `prompt_templates`

### 6. OpenAI generation
В продукте:
- provider gateway + provider adapters

### 7. Создание Google Doc
В продукте:
- export service + export_records

### 8. Telegram уведомления
В продукте:
- notification module + templates + logs

## Что улучшено
- отделены данные от интеграций;
- добавлена версия текста;
- добавлен status model;
- добавлен audit trail;
- добавлена мульти-модельная AI архитектура;
- добавлена возможность retry и наблюдаемость.
