# 기존 OpenAI 호환 모드에서 옮기기

기존 **OpenAI 호환 모드**(`.../api/v2/chat/bridge/openai`)는 **2026년 11월 18일에 종료**됐어요. 이 주소를 쓰고 있었다면 Timely API 주소로 옮겨 주세요.

## 종료 이후의 동작 { #retired }

기존 주소로 보낸 모든 요청은 **410**으로 응답해요. 모델과 경로에 관계없이 같고, 크레딧은 차감되지 않아요.

```json
{
  "error": {
    "message": "이 주소(OpenAI 호환 브리지)는 종료되었습니다. Timely API 로 옮겨 주세요: ...",
    "type": "invalid_request_error",
    "param": null,
    "code": "endpoint_retired"
  }
}
```

## 무엇이 달라졌나요 { #diff }

| 항목 | 기존 OpenAI 호환 모드 | Timely API |
|---|---|---|
| **주소** | `.../api/v2/chat/bridge/openai` | 공급사별 주소 4개 — [기본 주소](../overview.md#base-url) |
| **모델 이름** | `openai/gpt-5.5`, `anthropic/claude-sonnet-4.6`, `google/gemini-3.5-flash`, `upstage/solar-pro4` | `gpt-5.5`, `claude-sonnet-4-6`, `gemini-3.5-flash`, `solar-pro4` |
| **Claude 호출 형식** | OpenAI Chat Completions 형식 | Anthropic Messages 형식 |
| **Gemini 호출 형식** | OpenAI Chat Completions 형식 | Gemini API(`generateContent`) 형식 |
| **제공 모델** | OpenAI, Claude, Gemini, Grok, Solar 등 | OpenAI, Claude, Gemini, Solar |
| **모델 목록 조회** | 인증 없이 조회 | API 키 필요, 내가 쓸 수 있는 모델만 표시 |

## 옮기는 방법 { #how }

| 지금 쓰는 모델 | 옮길 곳 | 바꿀 것 |
|---|---|---|
| `openai/…` | `.../direct/openai/v1` | `baseURL`, 모델 이름에서 `openai/` 접두 제거 (`openai/gpt-5.5` → `gpt-5.5`) |
| `upstage/…` | `.../direct/upstage/v1` | `baseURL`, 모델 이름에서 `upstage/` 접두 제거 (`upstage/solar-pro4` → `solar-pro4`) |
| `anthropic/…` | `.../direct/anthropic` | **Anthropic SDK로 교체**, 모델 이름 변경 (`anthropic/claude-sonnet-4.6` → `claude-sonnet-4-6`) |
| `google/…` (Gemini) | `.../direct/google` | **Google Gen AI SDK로 교체**, 모델 이름에서 `google/` 접두 제거. 이미지 생성 모델은 제공하지 않아요 |
| Grok 등 그 밖의 모델 | 없음 | Timely API에서 제공하지 않아요 |

- **OpenAI · Solar 모델**은 요청과 응답 형식이 그대로예요. 주소와 모델 이름만 바꾸면 돼요.
- **Claude 모델**은 OpenAI SDK로 호출하던 코드를 [Anthropic SDK](../integrations/anthropic-sdk.md)로 옮겨야 해요.
- **Gemini 모델**도 [Google Gen AI SDK](../integrations/gemini-sdk.md)로 옮겨야 해요.

## Claude 코드를 옮길 때 달라지는 점 { #claude }

| 항목 | 지금 (OpenAI 형식) | 옮긴 뒤 (Anthropic Messages 형식) |
|---|---|---|
| `max_tokens` | 선택 | **필수** |
| 시스템 프롬프트 | `messages` 안의 `role: "system"` | 최상위 `system` 필드 |
| 도구 정의 | `tools[].function.{name, parameters}` | `tools[].{name, input_schema}` |
| 응답 본문 | `choices[0].message.content` (문자열) | `content[]` (블록 배열, `content[0].text`) |
| 종료 사유 | `choices[0].finish_reason` | `stop_reason` |
| 사용량 | `usage.prompt_tokens` · `completion_tokens` | `usage.input_tokens` · `output_tokens` |
| 스트리밍 | `chat.completion.chunk` 조각 + `[DONE]` | `message_start` … `message_stop` 이벤트 |
| 오류 본문 | `{ "error": { "message", "type", "code" } }` | `{ "type": "error", "error": { "type", "message" } }` |

## 함께 달라지는 점 { #also }

- `:batch` 같은 변형 접미사, `models` 대체 목록, `provider` · `reasoning` · `plugins` 등 OpenRouter 전용 파라미터는 Timely API에서 쓸 수 없어요.
- 비용은 사용한 토큰 수 × 모델별 단가로 계산돼요. [요금과 크레딧](pricing.md) 참고
- 모델 목록은 API 키로 조회하며, 내가 쓸 수 있는 모델만 표시돼요.
