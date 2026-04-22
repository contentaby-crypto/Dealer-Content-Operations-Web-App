# 09. Database Schema

## Таблицы

### users
- id UUID PK
- email UNIQUE
- password_hash
- role
- is_active
- created_at
- updated_at

### dealers
- id UUID PK
- name
- city
- status
- created_at
- updated_at

### dealer_channels
- id UUID PK
- dealer_id FK -> dealers.id
- channel_type
- is_active
- char_limit
- style_profile JSONB NULL
- prompt_template_id FK NULL
- created_at
- updated_at

### content_topics
- id UUID PK
- date DATE
- title
- brief TEXT
- notes TEXT NULL
- status
- created_at
- updated_at

### prompt_templates
- id UUID PK
- name
- channel_type
- system_prompt TEXT
- user_prompt_template TEXT
- version INT
- is_active BOOL
- created_at
- updated_at

### content_batches
- id UUID PK
- date DATE
- topic_id FK -> content_topics.id
- status
- created_by FK -> users.id
- created_at
- updated_at

### content_tasks
- id UUID PK
- batch_id FK
- dealer_id FK
- dealer_channel_id FK
- topic_id FK
- prompt_template_id FK
- status
- current_version_id FK NULL
- approved_version_id FK NULL
- assigned_to FK NULL -> users.id
- provider_code NULL
- model_code NULL
- drive_folder_id NULL
- drive_folder_url NULL
- asset_folder_id NULL
- asset_folder_url NULL
- doc_id NULL
- doc_url NULL
- error_code NULL
- error_message NULL
- created_at
- updated_at

### content_versions
- id UUID PK
- task_id FK
- source_type
- text TEXT
- provider_code NULL
- model_code NULL
- prompt_template_version INT NULL
- request_payload JSONB NULL
- raw_response JSONB NULL
- structured_output JSONB NULL
- citations JSONB NULL
- usage JSONB NULL
- created_by FK NULL
- created_at

### task_status_history
- id UUID PK
- task_id FK
- from_status NULL
- to_status
- reason NULL
- actor_user_id NULL
- created_at

### export_records
- id UUID PK
- task_id FK
- export_type
- status
- external_id NULL
- external_url NULL
- payload JSONB NULL
- response JSONB NULL
- error_message NULL
- created_at
- updated_at

### notifications
- id UUID PK
- task_id FK NULL
- batch_id FK NULL
- channel
- recipient
- template_name
- status
- payload JSONB
- response JSONB NULL
- error_message NULL
- sent_at NULL
- created_at

### ai_provider_configs
- id UUID PK
- code UNIQUE
- display_name
- is_enabled
- base_url
- auth_type
- encrypted_secret_ref
- default_model_code NULL
- capabilities JSONB
- settings JSONB
- created_at
- updated_at

### ai_model_configs
- id UUID PK
- provider_id FK
- code
- display_name
- is_enabled
- supports_json_output BOOL
- supports_citations BOOL
- supports_web_search BOOL
- supports_streaming BOOL
- input_modalities JSONB
- output_modalities JSONB
- settings JSONB
- created_at
- updated_at

## Индексы
- unique (content_tasks.batch_id, dealer_id, dealer_channel_id)
- index content_tasks(status, created_at desc)
- index content_batches(date)
- index content_topics(date)
- index content_versions(task_id, created_at desc)
- index notifications(status, created_at desc)

## Замечания
- внешние id Drive/Docs хранятся отдельно от URL;
- JSONB используется для provider-specific данных;
- provider/model коды денормализуются в `content_versions` для надежного аудита.
