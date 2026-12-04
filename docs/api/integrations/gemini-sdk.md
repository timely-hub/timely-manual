# Google Gen AI SDK (Gemini)

Gemini 모델은 Google의 **Gemini API(`generateContent`) 형식**으로 호출해요. Google Gen AI SDK에 `baseUrl`과 API 키만 지정하면 돼요.

| 항목 | 값 |
|---|---|
| **baseUrl** | `https://hello.timelyai.io/api/v2/chat/direct/google` |
| **API 키** | 연동 키 (`tgpt_sk_...`) |
| **모델** | `gemini-3.5-flash` 등 Google 공식 이름 — [모델 목록](../getting-started/models.md) |

!!! warning "baseUrl에 버전을 넣지 않아요"
    Google Gen AI SDK는 baseUrl 뒤에 `/v1beta/models/...`를 스스로 붙여요.

## 설치와 설정 { #setup }

=== "TypeScript"

    ```bash
    npm install @google/genai
    ```

    ```typescript
    import { GoogleGenAI } from "@google/genai";

    const ai = new GoogleGenAI({
      apiKey: process.env.TIMELY_API_KEY,
      httpOptions: { baseUrl: "https://hello.timelyai.io/api/v2/chat/direct/google" },
    });
    ```

=== "Python"

    ```bash
    pip install google-genai
    ```

    ```python
    import os
    from google import genai
    from google.genai import types

    client = genai.Client(
        api_key=os.environ["TIMELY_API_KEY"],
        http_options=types.HttpOptions(
            base_url="https://hello.timelyai.io/api/v2/chat/direct/google"
        ),
    )
    ```

## generateContent { #generate }

=== "TypeScript"

    ```typescript
    const response = await ai.models.generateContent({
      model: "gemini-3.5-flash",
      contents: "안녕하세요!",
    });

    console.log(response.text);
    ```

=== "Python"

    ```python
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents="안녕하세요!",
    )

    print(response.text)
    ```

## 스트리밍 { #streaming }

=== "TypeScript"

    ```typescript
    const stream = await ai.models.generateContentStream({
      model: "gemini-3.5-flash",
      contents: "긴 이야기를 들려주세요.",
    });

    for await (const chunk of stream) {
      process.stdout.write(chunk.text ?? "");
    }
    ```

=== "Python"

    ```python
    for chunk in client.models.generate_content_stream(
        model="gemini-3.5-flash",
        contents="긴 이야기를 들려주세요.",
    ):
        print(chunk.text or "", end="")
    ```

토큰 사용량(`usageMetadata`)은 스트림의 **마지막 조각**에 담겨 와요.

## 그대로 쓸 수 있는 기능 { #features }

아래 기능은 Google 공식 문서의 방식 그대로 사용할 수 있어요.

- 시스템 지시문(`systemInstruction`)
- 함수 호출(`functionDeclarations`)
- 구조화 출력(`responseSchema`)
- 이미지 입력(`inlineData`)
- 사고 설정(`thinkingConfig`)

## 지원하지 않는 기능 { #unsupported }

- 내장 도구(`googleSearch`, `codeExecution`, `urlContext` 등)는 400으로 거절돼요.
- 파일은 주소 참조(`fileData`) 대신 **`inlineData`**로 보내요.
- 오디오 · 영상 입력과 이미지 · 오디오 출력은 지원하지 않아요.

전체 목록은 [지원 범위](../reference/support.md#gemini)를 참고해 주세요.
