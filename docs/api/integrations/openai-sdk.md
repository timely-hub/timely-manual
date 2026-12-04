# OpenAI SDK

OpenAI 공식 SDK에서 `baseURL`과 `apiKey`만 바꾸면 GPT 모델을 호출할 수 있어요.

| 항목 | 값 |
|---|---|
| **baseURL** | `https://hello.timelyai.io/api/v2/chat/direct/openai/v1` |
| **API 키** | 연동 키 (`tgpt_sk_...`) |
| **모델** | `gpt-5.5` 등 OpenAI 공식 이름 — [모델 목록](../getting-started/models.md) |

## 설치와 설정 { #setup }

=== "TypeScript"

    ```bash
    npm install openai
    ```

    ```typescript
    import OpenAI from "openai";

    const client = new OpenAI({
      baseURL: "https://hello.timelyai.io/api/v2/chat/direct/openai/v1",
      apiKey: process.env.TIMELY_API_KEY,
    });
    ```

=== "Python"

    ```bash
    pip install openai
    ```

    ```python
    import os
    from openai import OpenAI

    client = OpenAI(
        base_url="https://hello.timelyai.io/api/v2/chat/direct/openai/v1",
        api_key=os.environ["TIMELY_API_KEY"],
    )
    ```

## Chat Completions { #chat }

=== "TypeScript"

    ```typescript
    const completion = await client.chat.completions.create({
      model: "gpt-5.5",
      messages: [{ role: "user", content: "안녕하세요!" }],
    });

    console.log(completion.choices[0].message.content);
    ```

=== "Python"

    ```python
    completion = client.chat.completions.create(
        model="gpt-5.5",
        messages=[{"role": "user", "content": "안녕하세요!"}],
    )

    print(completion.choices[0].message.content)
    ```

## 스트리밍 { #streaming }

=== "TypeScript"

    ```typescript
    const stream = await client.chat.completions.create({
      model: "gpt-5.5",
      messages: [{ role: "user", content: "긴 이야기를 들려주세요." }],
      stream: true,
    });

    for await (const chunk of stream) {
      process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
    }
    ```

=== "Python"

    ```python
    stream = client.chat.completions.create(
        model="gpt-5.5",
        messages=[{"role": "user", "content": "긴 이야기를 들려주세요."}],
        stream=True,
    )

    for chunk in stream:
        if chunk.choices:
            print(chunk.choices[0].delta.content or "", end="")
    ```

!!! note "마지막 조각에는 사용량이 담겨 와요"
    스트리밍 응답의 마지막에는 `choices`가 빈 배열이고 `usage`가 담긴 조각이 항상 한 번 와요. (`stream_options.include_usage`를 지정하지 않아도 서버가 켜요.) 위 예시처럼 `choices`가 비어 있는 경우를 건너뛰게 작성해 주세요.

## Responses API { #responses }

=== "TypeScript"

    ```typescript
    const response = await client.responses.create({
      model: "gpt-5.5",
      input: "서울의 봄 날씨를 한 문장으로 알려 주세요.",
    });

    console.log(response.output_text);
    ```

=== "Python"

    ```python
    response = client.responses.create(
        model="gpt-5.5",
        input="서울의 봄 날씨를 한 문장으로 알려 주세요.",
    )

    print(response.output_text)
    ```

> 💡 `gpt-5.5-pro`와 `gpt-5.3-codex`는 **Responses API로만** 호출할 수 있어요.

## 함수 호출 (Function calling) { #tools }

OpenAI 공식 문서의 방식 그대로 사용할 수 있어요.

```typescript
const completion = await client.chat.completions.create({
  model: "gpt-5.5",
  messages: [{ role: "user", content: "서울 날씨 알려 줘" }],
  tools: [
    {
      type: "function",
      function: {
        name: "get_weather",
        description: "도시의 현재 날씨를 조회합니다",
        parameters: {
          type: "object",
          properties: { city: { type: "string" } },
          required: ["city"],
        },
      },
    },
  ],
});
```

## 지원하지 않는 기능 { #unsupported }

- 임베딩 · 이미지 · 오디오 · 파일 · 배치 · Assistants 경로는 404가 반환돼요.
- Responses API의 내장 도구(`web_search`, `file_search`, `code_interpreter` 등)와 `background: true`는 400으로 거절돼요.

전체 목록은 [지원 범위](../reference/support.md#openai)를 참고해 주세요.
