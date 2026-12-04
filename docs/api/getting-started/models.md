# 모델 목록

모델 이름은 **공급사 공식 이름**을 그대로 써요. `openai/` · `anthropic/` · `google/` · `upstage/` 같은 접두는 붙이지 않아요.

## 사용 가능한 모델 { #list }

아래는 **2026년 11월 27일 기준** 목록이에요. 모델은 각 공급사와 타임리 AI 모델 카탈로그를 따르며, 바뀔 수 있어요.

| 공급사 | 모델 ID |
|---|---|
| **OpenAI** (23종) | `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-6-sol`, `gpt-6-astra`, `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-5.6-luna`, `gpt-5.5`, `gpt-5.5-pro`, `gpt-5.4`, `gpt-5.4-mini`, `gpt-5.4-nano`, `gpt-5.3-codex`, `gpt-5.2`, `gpt-5.1`, `gpt-5`, `gpt-5-mini`, `gpt-5-nano`, `gpt-4.1`, `gpt-4.1-mini`, `gpt-4o`, `gpt-4o-mini`, `o3` |
| **Claude** (13종) | `claude-fable-5-2`, `claude-fable-5-1`, `claude-fable-5`, `claude-opus-5-5`, `claude-opus-5`, `claude-opus-4-8`, `claude-opus-4-7`, `claude-opus-4-6`, `claude-sonnet-5-5`, `claude-sonnet-5`, `claude-sonnet-4-6`, `claude-sonnet-4-5`, `claude-haiku-4-5` |
| **Gemini** (9종) | `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.8-flash`, `gemini-3.7-flash`, `gemini-3.6-flash`, `gemini-3.5-flash`, `gemini-3.5-flash-lite`, `gemini-3.1-pro-preview`, `gemini-3-flash-preview` |
| **Solar** (2종) | `solar-pro4`, `solar-mini4` |

- `gpt-5.5-pro`와 `gpt-5.3-codex`는 **Responses API**(`/responses`)로만 호출할 수 있어요. Chat Completions로 호출하면 404가 반환돼요.
- 각 주소에서는 **그 공급사의 모델만** 호출할 수 있어요. (예: OpenAI 주소에서 Solar 모델은 404)
- Grok 등 그 밖의 공급사 모델은 Timely API에서 제공하지 않아요.

## 내 키로 쓸 수 있는 모델 확인하기 { #live }

지금 내 키로 호출할 수 있는 모델은 **API로 실시간 조회**할 수 있어요. 목록에는 내 스페이스 · 그룹에서 쓸 수 있는 모델만 나와요.

=== "OpenAI"

    ```bash
    curl https://hello.timelyai.io/api/v2/chat/direct/openai/v1/models \
      -H "Authorization: Bearer $TIMELY_API_KEY"
    ```

=== "Claude"

    ```bash
    curl https://hello.timelyai.io/api/v2/chat/direct/anthropic/v1/models \
      -H "x-api-key: $TIMELY_API_KEY"
    ```

=== "Gemini"

    ```bash
    curl https://hello.timelyai.io/api/v2/chat/direct/google/v1beta/models \
      -H "x-goog-api-key: $TIMELY_API_KEY"
    ```

=== "Solar"

    ```bash
    curl https://hello.timelyai.io/api/v2/chat/direct/upstage/v1/models \
      -H "Authorization: Bearer $TIMELY_API_KEY"
    ```

> 💡 **표에는 있는데 호출이 안 된다면** 스페이스나 소속 그룹에서 꺼 둔 모델일 수 있어요. 이때는 403이 반환돼요. 어드민에게 문의해 주세요.

모델별 특징과 요금은 [AI 모델별 특징 안내](../../ai-models.md)에서 볼 수 있어요.
