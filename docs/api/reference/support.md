# 지원 범위

Timely API가 받는 경로와, 거절하는 기능을 공급사별로 정리했어요.

- 표에 **❌ (404)**로 적힌 경로는 제공하지 않아요.
- "400으로 거절"되는 기능은 경로는 맞지만 그 옵션을 쓸 수 없다는 뜻이에요.

## OpenAI { #openai }

| 경로 | 지원 |
|---|---|
| `POST /chat/completions` | ✅ (스트리밍 포함) |
| `POST /responses` | ✅ (스트리밍 포함) |
| `GET /models`, `GET /models/{id}` | ✅ |
| 임베딩, 이미지, 오디오, 파일, 배치, Assistants 등 | ❌ (404) |

다음 기능은 요청하면 **400으로 거절**돼요.

- Responses API의 내장 도구: `web_search`, `file_search`, `code_interpreter`, `image_generation`, `computer_use`, 원격 `mcp` 등 (`function` · `custom` 도구만 사용 가능)
- Responses API의 `background: true`
- Chat Completions의 `web_search_options`
- `service_tier`의 `priority` · `flex`

## Claude { #claude }

| 경로 | 지원 |
|---|---|
| `POST /v1/messages` | ✅ (스트리밍 포함) |
| `GET /v1/models` | ✅ |
| `POST /v1/messages/count_tokens`, 배치, 파일 등 | ❌ (404) |

다음 기능은 요청하면 **400으로 거절**돼요.

- 서버 도구: `web_search`, `web_fetch`, `code_execution`
- `mcp_servers`

직접 정의한 도구와 클라이언트에서 실행하는 도구(`bash`, `text_editor`, `computer`)는 사용할 수 있어요.

## Gemini { #gemini }

| 경로 | 지원 |
|---|---|
| `POST /v1beta/models/{model}:generateContent` | ✅ |
| `POST /v1beta/models/{model}:streamGenerateContent?alt=sse` | ✅ |
| `GET /v1beta/models`, `GET /v1beta/models/{model}` | ✅ |
| `countTokens`, `embedContent`, `cachedContents`, 파일, 배치, Live API 등 | ❌ (404) |

다음 기능은 요청하면 **400으로 거절**돼요.

- 내장 도구: `googleSearch`, `codeExecution`, `urlContext` 등 (`functionDeclarations`만 사용 가능)
- `cachedContent`(명시적 캐시). 자동 캐시는 그대로 적용돼요
- `fileData`(파일 주소 참조). 파일은 `inlineData`로 보내요
- 오디오 · 영상 입력
- 글 이외의 출력(`responseModalities`에 `IMAGE` · `AUDIO`), `candidateCount` 2 이상

## Solar { #solar }

| 경로 | 지원 |
|---|---|
| `POST /chat/completions` | ✅ (스트리밍 포함) |
| `GET /models`, `GET /models/{id}` | ✅ |
| 임베딩, 문서 파싱 등 그 밖의 Upstage API | ❌ (404) |
