# curl

SDK 없이 **REST로 직접 호출**하는 방법이에요. 터미널에서 연결을 빠르게 확인할 때도 좋아요.

먼저 연동 키를 환경 변수로 넣어 둬요.

```bash
export TIMELY_API_KEY=tgpt_sk_...
```

## OpenAI { #openai }

```bash
curl https://hello.timelyai.io/api/v2/chat/direct/openai/v1/chat/completions \
  -H "Authorization: Bearer $TIMELY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"gpt-5.5","messages":[{"role":"user","content":"안녕하세요!"}]}'
```

## Claude { #claude }

```bash
curl https://hello.timelyai.io/api/v2/chat/direct/anthropic/v1/messages \
  -H "x-api-key: $TIMELY_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-sonnet-4-6","max_tokens":1024,"messages":[{"role":"user","content":"안녕하세요!"}]}'
```

## Gemini { #gemini }

```bash
curl "https://hello.timelyai.io/api/v2/chat/direct/google/v1beta/models/gemini-3.5-flash:generateContent" \
  -H "x-goog-api-key: $TIMELY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"contents":[{"role":"user","parts":[{"text":"안녕하세요!"}]}]}'
```

스트리밍은 `:streamGenerateContent?alt=sse`로 호출해요. **`alt=sse`가 없는 스트리밍 요청은 지원하지 않아요.**

## Solar { #solar }

```bash
curl https://hello.timelyai.io/api/v2/chat/direct/upstage/v1/chat/completions \
  -H "Authorization: Bearer $TIMELY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"solar-pro4","messages":[{"role":"user","content":"안녕하세요!"}]}'
```

## 모델 목록 조회 { #models }

```bash
# OpenAI 모델
curl https://hello.timelyai.io/api/v2/chat/direct/openai/v1/models \
  -H "Authorization: Bearer $TIMELY_API_KEY"

# Claude 모델
curl https://hello.timelyai.io/api/v2/chat/direct/anthropic/v1/models \
  -H "x-api-key: $TIMELY_API_KEY"

# Gemini 모델
curl https://hello.timelyai.io/api/v2/chat/direct/google/v1beta/models \
  -H "x-goog-api-key: $TIMELY_API_KEY"

# Solar 모델
curl https://hello.timelyai.io/api/v2/chat/direct/upstage/v1/models \
  -H "Authorization: Bearer $TIMELY_API_KEY"
```

> 💡 **JSON이 아니라 HTML이 돌아오면 주소가 잘못된 거예요.** 상태 코드가 200이어도 실패이니 응답 본문까지 확인해 주세요.
