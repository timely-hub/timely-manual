# LangChain

LangChain에서도 같은 방식으로 `baseURL`만 바꾸면 돼요.

## 설치 { #install }

```bash
npm install @langchain/openai @langchain/core
```

## 기본 사용법 { #basic }

```typescript
import { ChatOpenAI } from "@langchain/openai";

const chat = new ChatOpenAI({
  model: "gpt-5.5",
  apiKey: process.env.TIMELY_API_KEY,
  configuration: {
    baseURL: "https://hello.timelyai.io/api/v2/chat/direct/openai/v1",
  },
});

const response = await chat.invoke([
  { role: "user", content: "안녕하세요!" },
]);

console.log(response.content);
```

## Solar 모델 쓰기 { #solar }

`ChatOpenAI`에 Solar용 주소와 모델 이름을 넣어요.

```typescript
const solar = new ChatOpenAI({
  model: "solar-pro4",
  apiKey: process.env.TIMELY_API_KEY,
  configuration: {
    baseURL: "https://hello.timelyai.io/api/v2/chat/direct/upstage/v1",
  },
});
```

!!! note "Claude와 Gemini는 형식이 달라요"
    Claude는 Anthropic Messages 형식, Gemini는 Gemini API 형식으로 호출해야 해서 `ChatOpenAI`로는 쓸 수 없어요. 각 공급사용 LangChain 패키지에 [기본 주소](../overview.md#base-url)를 지정해서 사용해 주세요.
