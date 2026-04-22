# 16. Frontend Spec

## Подход
- Next.js App Router
- TypeScript
- server actions optional, but API-first preferred
- component-driven architecture

## Основные экраны
### Dashboard
Виджеты:
- задачи на сегодня;
- по статусам;
- ошибки генерации;
- последние уведомления;
- последние батчи.

### Calendar / Content Plan
- дата;
- тема;
- количество задач;
- кнопка создания батча;
- статус дня.

### Tasks Table
Колонки:
- дата
- дилер
- канал
- тема
- статус
- provider/model
- длина текста
- ответственный
- updated_at
- actions

### Task Detail
Блоки:
- метаинформация
- current text
- approved text
- versions
- status history
- integrations
- notifications
- errors

### Dealers
- список дилеров
- каналы
- ограничения по каналам

### Prompt Templates
- шаблоны по каналам
- version history

### AI Providers
- provider cards
- models
- capabilities
- enable/disable

### Settings
- recipients
- integrations
- defaults

## UX требования
- не использовать модальные окна для длинной редактуры;
- status badges должны быть заметны;
- diff между версиями обязателен;
- retry actions должны быть явными.

## State management
- React Query / TanStack Query
- forms: react-hook-form + zod
- optimistic updates только там, где нет внешних побочных эффектов.

## Таблицы и фильтры
- server-side pagination
- saved filters optional later
- export CSV optional later
