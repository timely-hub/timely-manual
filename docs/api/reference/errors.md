# 에러

오류 응답은 **각 공급사의 형식**을 그대로 따라요. 그래서 공식 SDK의 오류 처리 코드를 바꾸지 않고 쓸 수 있어요.

## 응답 형식 { #format }

```javascript
// OpenAI · Solar 경로
{ "error": { "message": "...", "type": "insufficient_quota", "param": null, "code": "insufficient_quota" } }

// Claude 경로
{ "type": "error", "error": { "type": "billing_error", "message": "..." } }

// Gemini 경로
{ "error": { "code": 402, "message": "...", "status": "RESOURCE_EXHAUSTED" } }
```

## 상태 코드 { #codes }

| 상태 코드 | 의미 | 해결 방법 |
|---|---|---|
| **400** | 잘못된 요청 또는 지원하지 않는 기능 | 요청 파라미터와 [지원 범위](support.md)를 확인해 주세요 |
| **401** | 인증 실패 | API 키와 `baseURL`을 확인해 주세요. 키를 재발급하면 이전 키는 꺼져요 |
| **402** | 크레딧 부족 또는 한도 초과 | 메시지에 어느 한도(스페이스 크레딧 · 멤버 제한량 · 그룹 월별 총량 · 부서 · 개인 한도)인지 나와요. 어드민에게 문의해 주세요 |
| **403** | 사용이 제한된 모델, 또는 허용되지 않은 IP 주소 | 스페이스나 소속 그룹에서 꺼 둔 모델이거나, 스페이스의 IP 접속 제한에 걸린 주소예요. 어드민에게 문의해 주세요 |
| **404** | 제공하지 않는 모델 또는 경로 | [모델 목록](../getting-started/models.md)의 이름을 사용해 주세요 |
| **410** | 종료된 주소 | 기존 OpenAI 호환 모드 주소예요. [옮기는 방법](migration.md)을 참고해 주세요 |
| **429** | 호출 제한 초과 | 잠시 후 다시 시도해 주세요. [호출 제한](rate-limit.md) 참고 |
| **502** | 모델 공급사 연결 실패 | 잠시 후 다시 시도하고, 계속되면 어드민에게 문의해 주세요 |
| **503** | 크레딧 확인 일시 실패 | 잠시 후 다시 시도해 주세요 |

!!! tip "402는 자동 재시도에서 빼 주세요"
    402는 다시 시도해도 해결되지 않아요. 자동 재시도 대상에서 제외하는 것을 권장해요.

## 오류 처리 예시 { #example }

```typescript
import OpenAI from "openai";

try {
  const completion = await client.chat.completions.create({
    model: "gpt-5.5",
    messages: [{ role: "user", content: "안녕하세요!" }],
  });
  console.log(completion.choices[0].message.content);
} catch (error) {
  if (error instanceof OpenAI.APIError) {
    if (error.status === 401) {
      console.error("인증 실패: API 키와 baseURL을 확인하세요");
    } else if (error.status === 402) {
      console.error("크레딧 부족: 어드민에게 문의하세요");
    } else if (error.status === 429) {
      console.error("호출 제한 초과: 잠시 후 다시 시도하세요");
    } else {
      console.error("API 오류:", error.status, error.message);
    }
  } else {
    throw error;
  }
}
```

## 인증 오류 구분하기 { #auth }

`Incorrect API key provided: tgpt_sk_...`처럼 **공급사 이름이 들어간 안내**가 보이면 키가 아니라 주소 문제예요. 자세한 구분법은 [인증 — 인증 오류가 날 때](../getting-started/authentication.md#troubleshoot)를 참고해 주세요.
