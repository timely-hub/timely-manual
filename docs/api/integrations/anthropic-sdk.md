# Anthropic SDK (Claude)

Claude 모델은 **Anthropic Messages API 형식**으로 호출해요. Anthropic 공식 SDK에서 `baseURL`과 `apiKey`만 바꾸면 돼요.

| 항목 | 값 |
|---|---|
| **baseURL** | `https://hello.timelyai.io/api/v2/chat/direct/anthropic` |
| **API 키** | 연동 키 (`tgpt_sk_...`) |
| **모델** | `claude-sonnet-4-6` 등 Anthropic 공식 이름 — [모델 목록](../getting-started/models.md) |

!!! warning "baseURL에 `/v1`을 넣지 않아요"
    Anthropic SDK는 baseURL 뒤에 `/v1/messages`를 스스로 붙여요.

## 설치와 설정 { #setup }

=== "TypeScript"

    ```bash
    npm install @anthropic-ai/sdk
    ```

    ```typescript
    import Anthropic from "@anthropic-ai/sdk";

    const client = new Anthropic({
      baseURL: "https://hello.timelyai.io/api/v2/chat/direct/anthropic",
      apiKey: process.env.TIMELY_API_KEY,
    });
    ```

=== "Python"

    ```bash
    pip install anthropic
    ```

    ```python
    import os
    from anthropic import Anthropic

    client = Anthropic(
        base_url="https://hello.timelyai.io/api/v2/chat/direct/anthropic",
        api_key=os.environ["TIMELY_API_KEY"],
    )
    ```

## Messages { #messages }

=== "TypeScript"

    ```typescript
    const message = await client.messages.create({
      model: "claude-sonnet-4-6",
      max_tokens: 1024,
      messages: [{ role: "user", content: "안녕하세요!" }],
    });

    console.log(message.content);
    ```

=== "Python"

    ```python
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": "안녕하세요!"}],
    )

    print(message.content)
    ```

> 💡 Messages API에서는 `max_tokens`가 **필수**예요.

## 스트리밍 { #streaming }

=== "TypeScript"

    ```typescript
    const stream = client.messages.stream({
      model: "claude-sonnet-4-6",
      max_tokens: 1024,
      messages: [{ role: "user", content: "긴 이야기를 들려주세요." }],
    });

    stream.on("text", (text) => process.stdout.write(text));
    const finalMessage = await stream.finalMessage();
    ```

=== "Python"

    ```python
    with client.messages.stream(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": "긴 이야기를 들려주세요."}],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="")
    ```

## 그대로 쓸 수 있는 기능 { #features }

아래 기능은 Anthropic 공식 문서의 방식 그대로 사용할 수 있어요.

- 도구 사용(tool use) — 직접 정의한 도구, 클라이언트에서 실행하는 도구(`bash`, `text_editor`, `computer`)
- 시스템 프롬프트
- 이미지 입력
- 확장 사고(thinking)
- 프롬프트 캐싱(`cache_control`)

응답의 `model` 값은 요청에 보낸 모델 이름과 같아요.

## 지원하지 않는 기능 { #unsupported }

- 서버 도구(`web_search`, `web_fetch`, `code_execution`)와 `mcp_servers`는 400으로 거절돼요.
- `count_tokens`, 배치, 파일 경로는 404가 반환돼요.

전체 목록은 [지원 범위](../reference/support.md#claude)를 참고해 주세요.
