# API 연동 가이드

**Timely API**는 연동 키 하나로 OpenAI · Claude · Solar · Gemini 모델을 **각 공급사의 공식 API 형식 그대로** 호출하는 방식이에요.

이미 쓰고 있는 공식 SDK 코드에서 **주소(baseURL)와 API 키만 바꾸면** 바로 시작할 수 있고, 사용량은 타임리 AI 크레딧으로 차감돼요.

| 모델 | 호출 형식 | 사용하는 SDK |
|---|---|---|
| **OpenAI (GPT)** | OpenAI API (`chat/completions`, `responses`) | [OpenAI SDK](integrations/openai-sdk.md) |
| **Claude** | Anthropic Messages API (`/v1/messages`) | [Anthropic SDK](integrations/anthropic-sdk.md) |
| **Gemini (Google)** | Gemini API (`generateContent`) | [Google Gen AI SDK](integrations/gemini-sdk.md) |
| **Solar (Upstage)** | Upstage API (`chat/completions`, OpenAI 호환) | [OpenAI SDK](integrations/solar.md) |

## 기본 주소 (baseURL) { #base-url }

공급사마다 주소가 달라요. 쓰려는 모델에 맞는 주소를 SDK의 `baseURL`에 넣어요.

| 용도 | baseURL |
|---|---|
| **OpenAI SDK** | `https://hello.timelyai.io/api/v2/chat/direct/openai/v1` |
| **Anthropic SDK** | `https://hello.timelyai.io/api/v2/chat/direct/anthropic` |
| **Google Gen AI SDK** | `https://hello.timelyai.io/api/v2/chat/direct/google` |
| **OpenAI SDK (Solar)** | `https://hello.timelyai.io/api/v2/chat/direct/upstage/v1` |

- **스페이스에 평소 접속하는 주소**(`ai.example.ac.kr` 등)로는 API를 호출할 수 없어요. 그 주소에는 웹 화면만 연결되어 있어요.
- **Anthropic SDK**는 baseURL 뒤에 `/v1/messages`를 스스로 붙여요. baseURL에 `/v1`을 넣지 않아요.
- **Google Gen AI SDK**도 baseURL 뒤에 `/v1beta/models/...`를 스스로 붙여요. baseURL에 버전을 넣지 않아요.

!!! warning "baseURL을 꼭 바꿔 주세요"
    baseURL을 바꾸지 않으면 키가 공급사 공식 서버로 전송되어 거절돼요. `Incorrect API key provided: tgpt_sk_...` 또는 `invalid x-api-key` 오류가 보이면 **키가 아니라 주소 설정이 빠진 것**이에요.

## 전체 엔드포인트 { #endpoints }

경로는 위 baseURL 뒤에 붙는 부분이에요.

| 공급사 | Method | 경로 | 설명 |
|---|---|---|---|
| OpenAI | POST | `/chat/completions` | 채팅 (스트리밍 포함) |
| OpenAI | POST | `/responses` | Responses API (스트리밍 포함) |
| OpenAI | GET | `/models` · `/models/{id}` | 모델 목록 · 상세 |
| Claude | POST | `/v1/messages` | Messages API (스트리밍 포함) |
| Claude | GET | `/v1/models` | 모델 목록 |
| Gemini | POST | `/v1beta/models/{model}:generateContent` | 콘텐츠 생성 |
| Gemini | POST | `/v1beta/models/{model}:streamGenerateContent?alt=sse` | 스트리밍 |
| Gemini | GET | `/v1beta/models` · `/v1beta/models/{model}` | 모델 목록 · 상세 |
| Solar | POST | `/chat/completions` | 채팅 (스트리밍 포함) |
| Solar | GET | `/models` · `/models/{id}` | 모델 목록 · 상세 |

여기 없는 경로(임베딩, 이미지, 오디오, 파일, 배치 등)는 지원하지 않아요. 자세한 내용은 [지원 범위](reference/support.md)를 참고해 주세요.

## 인증 { #auth }

모든 호출에는 **연동 키**(`tgpt_sk_...`)가 필요해요. 각 SDK의 API 키 자리에 그대로 넣으면 돼요.

```bash
# OpenAI SDK · Anthropic SDK(authToken)
Authorization: Bearer tgpt_sk_...

# Anthropic SDK(apiKey)
x-api-key: tgpt_sk_...

# Google Gen AI SDK
x-goog-api-key: tgpt_sk_...
```

키를 발급받는 방법은 [인증](getting-started/authentication.md)을 참고해 주세요.

## 빠른 시작 { #quickstart }

=== "TypeScript"

    ```typescript
    import OpenAI from "openai";

    const client = new OpenAI({
      baseURL: "https://hello.timelyai.io/api/v2/chat/direct/openai/v1",
      apiKey: process.env.TIMELY_API_KEY,
    });

    const completion = await client.chat.completions.create({
      model: "gpt-5.5",
      messages: [{ role: "user", content: "안녕하세요!" }],
    });

    console.log(completion.choices[0].message.content);
    ```

=== "Python"

    ```python
    import os
    from openai import OpenAI

    client = OpenAI(
        base_url="https://hello.timelyai.io/api/v2/chat/direct/openai/v1",
        api_key=os.environ["TIMELY_API_KEY"],
    )

    completion = client.chat.completions.create(
        model="gpt-5.5",
        messages=[{"role": "user", "content": "안녕하세요!"}],
    )

    print(completion.choices[0].message.content)
    ```

=== "curl"

    ```bash
    curl https://hello.timelyai.io/api/v2/chat/direct/openai/v1/chat/completions \
      -H "Authorization: Bearer $TIMELY_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{"model":"gpt-5.5","messages":[{"role":"user","content":"안녕하세요!"}]}'
    ```

> 💡 예시의 `TIMELY_API_KEY`는 연동 키를 넣어 둔 **환경 변수**(프로그램 밖에 따로 저장해 두는 설정값)예요. 이름은 자유롭게 정해도 돼요.

## 공식 공급사 문서 { #official-docs }

요청과 응답 형식은 각 공급사의 공식 문서를 그대로 따라요.

| API | 공식 문서 |
|---|---|
| OpenAI Chat Completions | [platform.openai.com/docs/api-reference/chat](https://platform.openai.com/docs/api-reference/chat){ target="_blank" } |
| OpenAI Responses API | [platform.openai.com/docs/api-reference/responses](https://platform.openai.com/docs/api-reference/responses){ target="_blank" } |
| Anthropic Messages API | [docs.anthropic.com/en/api/messages](https://docs.anthropic.com/en/api/messages){ target="_blank" } |
| Google Gemini | [ai.google.dev/gemini-api/docs](https://ai.google.dev/gemini-api/docs){ target="_blank" } |
| Upstage Solar | [console.upstage.ai/docs/capabilities/chat](https://console.upstage.ai/docs/capabilities/chat){ target="_blank" } |

Timely API는 위 [전체 엔드포인트](#endpoints)에 나열된 경로만 지원해요. 공급사의 그 밖의 기능이 필요하면 공급사 API 키로 직접 호출해야 해요.

!!! note "기존 OpenAI 호환 모드를 쓰고 있었다면"
    `.../bridge/openai` 주소는 2026년 11월 18일에 종료됐어요. [기존 OpenAI 호환 모드에서 옮기기](reference/migration.md)를 참고해 주세요.
