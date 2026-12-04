# Solar (Upstage)

Upstage Solar는 **OpenAI Chat Completions 호환 API**예요. OpenAI SDK에 Solar용 `baseURL`을 지정해서 사용해요.

| 항목 | 값 |
|---|---|
| **baseURL** | `https://hello.timelyai.io/api/v2/chat/direct/upstage/v1` |
| **API 키** | 연동 키 (`tgpt_sk_...`) |
| **모델** | `solar-pro4`, `solar-mini4` — [모델 목록](../getting-started/models.md) |

## 기본 사용법 { #basic }

=== "TypeScript"

    ```typescript
    import OpenAI from "openai";

    const solar = new OpenAI({
      baseURL: "https://hello.timelyai.io/api/v2/chat/direct/upstage/v1",
      apiKey: process.env.TIMELY_API_KEY,
    });

    const completion = await solar.chat.completions.create({
      model: "solar-pro4",
      messages: [{ role: "user", content: "안녕하세요!" }],
    });

    console.log(completion.choices[0].message.content);
    ```

=== "Python"

    ```python
    import os
    from openai import OpenAI

    solar = OpenAI(
        base_url="https://hello.timelyai.io/api/v2/chat/direct/upstage/v1",
        api_key=os.environ["TIMELY_API_KEY"],
    )

    completion = solar.chat.completions.create(
        model="solar-pro4",
        messages=[{"role": "user", "content": "안녕하세요!"}],
    )

    print(completion.choices[0].message.content)
    ```

## 스트리밍과 함수 호출 { #more }

[OpenAI SDK](openai-sdk.md)의 Chat Completions 예시와 같은 방식으로 사용해요.

!!! note "OpenAI 모델과는 클라이언트를 따로 만들어요"
    OpenAI 모델과 Solar 모델은 `baseURL`이 달라요. 둘 다 쓴다면 클라이언트를 각각 만들어 주세요.

## 지원하지 않는 기능 { #unsupported }

임베딩, 문서 파싱 등 그 밖의 Upstage API는 404가 반환돼요. [지원 범위](../reference/support.md#solar)를 참고해 주세요.
