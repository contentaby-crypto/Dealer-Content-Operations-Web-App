# 12. Google Integrations

## Состав
- Google Drive API
- Google Docs API
- Google Sheets API (bridge / migration phase)

## Drive use cases
- создание папки дня;
- создание папки дилера;
- создание подпапки `Видео`;
- сохранение ссылок;
- опционально поиск существующих папок для идемпотентности.

## Docs use cases
- создание документа с текстом поста;
- обновление документа при повторном экспорте;
- связывание doc id с задачей.

## Sheets use cases
MVP bridge:
- импорт темы дня;
- импорт legacy prompts;
- migration helper.

## Требования к реализации
### DriveFolderService
Методы:
- ensure_daily_folder(date)
- ensure_dealer_folder(daily_folder_id, dealer_name)
- ensure_assets_folder(dealer_folder_id, name="Видео")

### DocsExportService
Методы:
- create_document(task, content)
- update_document(doc_id, content)
- export_task(task_id)

### SheetsImportService
Методы:
- fetch_topic_by_date(date)
- fetch_prompt_templates()
- run_migration()

## Идемпотентность
- повторный вызов ensure не должен создавать дубликаты;
- нужно хранить `external_id` и проверять existing linkage;
- если связь потеряна, допускается controlled relink.

## Права доступа
- service account или OAuth connection для серверной интеграции;
- публичный `anyone reader` не должен быть обязательной стратегией для внутренней системы;
- политика шаринга должна быть конфигурируемой.

## Ошибки
- quota exceeded;
- permission denied;
- missing folder;
- document update conflict.

Все ошибки логируются и отражаются в export_records.
