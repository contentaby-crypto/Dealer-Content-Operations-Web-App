# 08. Domain Model

## Главные сущности

### Dealer
Представляет дилера/партнера, для которого создается контент.

Поля:
- id
- name
- city
- status
- created_at
- updated_at

### DealerChannel
Канал конкретного дилера.

Поля:
- id
- dealer_id
- channel_type
- is_active
- char_limit
- style_profile
- prompt_template_id (optional override)

### ContentTopic
Тема дня или темы контента.

Поля:
- id
- date
- title
- brief
- notes
- status

### PromptTemplate
Шаблон генерации.

Поля:
- id
- name
- channel_type
- system_prompt
- user_prompt_template
- version
- is_active

### ContentBatch
Набор задач на дату.

Поля:
- id
- date
- status
- topic_id
- created_by
- created_at

### ContentTask
Ключевая сущность системы.

Поля:
- id
- batch_id
- dealer_id
- dealer_channel_id
- topic_id
- prompt_template_id
- status
- current_text
- approved_text
- provider
- model
- drive_folder_url
- asset_folder_url
- doc_url
- assigned_to
- created_at
- updated_at

### ContentVersion
Версия текста.

Поля:
- id
- task_id
- source_type (`ai`, `human`)
- text
- provider
- model
- prompt_template_version
- raw_response_json
- usage_json
- citations_json
- created_by
- created_at

### TaskStatusHistory
История переходов статусов.

### Notification
Лог уведомления.

### ExportRecord
Лог экспорта в Google Docs / Drive.

### AIProviderConfig
Конфигурация AI-провайдера.

### AIModelConfig
Конфигурация модели внутри провайдера.

## Инварианты
- Task не существует без batch, dealer, channel и topic.
- Approved text не обязан совпадать с latest AI version.
- Одновременно только одна version может считаться current candidate.
- Статус задачи вычисляется по workflow, а не по факту наличия doc_url.

## Агрегаты
### Aggregate: ContentTask
Включает:
- task
- versions
- status history
- exports
- notifications

## Domain Events
- BatchCreated
- TaskCreated
- GenerationStarted
- GenerationSucceeded
- GenerationFailed
- TaskApproved
- ExportSucceeded
- ExportFailed
- NotificationSent
- NotificationFailed
