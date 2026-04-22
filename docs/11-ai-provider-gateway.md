# 11. AI Provider Gateway

## Цель
Обеспечить единый внутренний контракт для вызова нескольких AI-провайдеров:
- OpenAI
- Gemini
- Perplexity

## Почему это нужно
Без abstraction layer:
- prompt orchestration привяжется к SDK;
- бизнес-логика начнет зависеть от конкретных полей ответа;
- добавление нового provider потребует массового рефакторинга.

## Internal Interface
```python
class AIProviderGateway(Protocol):
    async def generate(self, request: GenerationRequest) -> GenerationResponse: ...
```

## GenerationRequest
- provider_code
- model_code
- system_prompt
- user_prompt
- messages[]
- temperature
- max_tokens
- response_mode (`text`, `json`)
- response_schema (optional)
- metadata
- timeout_seconds

## GenerationResponse
- provider_code
- model_code
- output_text
- structured_output
- citations[]
- usage
- finish_reason
- raw_response
- provider_request_id
- warnings[]

## Capability Matrix
| Capability | OpenAI | Gemini | Perplexity |
|---|---:|---:|---:|
| Text generation | ✅ | ✅ | ✅ |
| Structured output | ✅ | ✅ | ⚠️ via response format / own options |
| Built-in web grounding | ❌ | ⚠️ varies by feature/model | ✅ |
| Citations in response | ⚠️ depending on endpoint/features | ⚠️ depending on feature | ✅ |
| OpenAI-compatible shape | native | no | yes/mostly |

## Provider Adapters
### OpenAIAdapter
Отвечает за:
- mapping messages;
- json/structured response;
- usage normalization.

### GeminiAdapter
Отвечает за:
- mapping system/user input в Gemini request shape;
- JSON schema mode;
- response text extraction;
- usage normalization.

### PerplexityAdapter
Отвечает за:
- chat-completions compatible call;
- web-search options;
- citations/search results extraction;
- usage normalization.

## Правила нормализации
### Text
Всегда приводить ответ к `output_text: str | null`.

### Structured output
Если provider вернул JSON или schema-compliant body — положить в `structured_output`.

### Citations
Нормализовать как список:
```json
[
  {"title":"...", "url":"...", "snippet":"...", "source":"provider"}
]
```

### Usage
Минимальный набор:
```json
{
  "input_tokens": 0,
  "output_tokens": 0,
  "total_tokens": 0,
  "cost": null
}
```

## Strategy выбора provider
Приоритет выбора:
1. explicit override в задаче;
2. channel-level default;
3. global default provider.

## Failure strategy
- timeout -> retriable failure;
- 429 -> retriable with backoff;
- invalid request/schema -> permanent failure;
- provider unavailable -> retriable with circuit breaker.

## Пример orchestration
```text
Task -> BuildPrompt -> ResolveProvider -> ValidateCapabilities
     -> Call Adapter -> Normalize Response -> Save Version
     -> Update Status
```

## Vendor-specific notes for implementation
### Gemini
Использовать отдельный adapter, потому что Gemini не повторяет OpenAI request shape один в один: у него свой `generateContent` endpoint и свой request body, а для structured outputs используется JSON schema / response schema режим. Внутренний контракт должен скрывать эти различия.

### Perplexity
Perplexity удобно использовать через отдельный adapter, даже несмотря на chat-completions совместимость, потому что у него есть свои поля для web search, citations, search results и reasoning/search settings. Эти поля должны нормализоваться, а не протекать в domain layer.
