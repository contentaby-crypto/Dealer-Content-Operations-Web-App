# Prompt Versioning

## Зачем
Нужно знать, какой именно шаблон дал хороший или плохой результат.

## Правила
1. Любое изменение prompt template увеличивает `version`.
2. Существующие задачи хранят номер версии, использованной при генерации.
3. Новая версия не перезаписывает исторические записи.
4. Можно клонировать старую версию в новую draft version.

## Статусы шаблонов
- draft
- active
- archived

## Принцип выбора
- active latest per channel по умолчанию;
- explicit override возможен на batch/task.

## Что хранить
- system prompt text
- user prompt template text
- metadata
- created_by
- created_at
- notes about change
