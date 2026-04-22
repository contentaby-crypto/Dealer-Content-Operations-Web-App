# 14. Generation Pipeline

## Цель
Оркестрировать массовую генерацию контента предсказуемо, прозрачно и повторяемо.

## Pipeline stages
1. Resolve batch
2. Resolve topic
3. Expand dealer channels
4. Resolve prompt template
5. Build prompt payload
6. Resolve provider/model
7. Enqueue task generation
8. Call AI provider
9. Normalize response
10. Save content version
11. Update task status
12. Optionally export doc
13. Optionally notify operator

## Prompt building
### Input variables
- topic title
- topic brief
- dealer name
- city
- channel type
- char limit
- style profile
- brand constraints
- prompt template version

### Output
- system prompt
- user prompt
- metadata

## Queue behavior
- batch job splits into task-level jobs;
- concurrency configurable;
- provider-specific rate limits respected;
- failures isolated per task.

## Validation before generation
- topic exists;
- channel active;
- prompt template exists;
- provider enabled;
- model enabled;
- provider supports requested mode.

## Validation after generation
- output not empty;
- optional char limit check;
- optional forbidden phrases check;
- structured response parsable if schema expected.

## Retry matrix
| Failure type | Retry |
|---|---|
| timeout | yes |
| 429 | yes |
| transient 5xx | yes |
| invalid prompt config | no |
| provider auth error | no until config fixed |
| schema parse error | maybe once with fallback |

## Fallback strategy
Опционально в phase 2:
- primary provider fails;
- use fallback provider/model if task policy allows.
