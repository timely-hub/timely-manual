# OpenCode

OpenCode처럼 **OpenAI 호환 공급자를 직접 등록할 수 있는 코딩 에이전트**는 설정 파일 하나로 연결돼요.

!!! warning "내장 「OpenAI」 공급자에 키만 넣으면 안 돼요"
    그러면 요청이 OpenAI 공식 서버로 전송돼요. 아래처럼 **별도 공급자를 추가**해 주세요.

## 설정 파일 { #config }

`opencode.json`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    "timely": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "Timely AI",
      "options": {
        "baseURL": "https://hello.timelyai.io/api/v2/chat/direct/openai/v1",
        "apiKey": "{env:TIMELY_API_KEY}"
      },
      "models": {
        "gpt-5.5": { "name": "GPT-5.5 (Timely)" },
        "gpt-5.3-codex": { "name": "GPT-5.3 Codex (Timely)" }
      }
    }
  },
  "model": "timely/gpt-5.5"
}
```

## 확인할 점 { #check }

- 모델 ID는 **공급사 공식 이름** 그대로 써요. [모델 목록](../getting-started/models.md)에서 골라 주세요.
- `model` 값은 `공급자ID/모델ID` 형식이에요. (`timely/gpt-5.5`)
- 연동 키는 `TIMELY_API_KEY` 환경 변수에 넣어 둬요. 이름을 바꿨다면 설정 파일의 `{env:...}`도 같이 바꿔 주세요.
