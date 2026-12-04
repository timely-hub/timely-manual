# 인증

모든 Timely API 호출에는 **연동 키**가 필요해요. 연동 키는 `tgpt_sk_`로 시작하는 값이에요.

## 연동 키 발급받기 { #issue }

| 누가 | 어디에서 | 안내 |
|---|---|---|
| **유저** | 프로필 → [내 계정] → **[연동 키 관리]** | [계정 설정 — 연동 키 관리](../../user/getting-started/my-account.md#3) |
| **어드민** | [어드민 설정] → **[API KEY 관리]** → [+ API 키 만들기] | [API KEY 관리](../../admin/api-keys.md) |

- 키를 **재발급하면 이전 키는 바로 쓸 수 없게** 돼요.
- 키 전체 값은 만든 직후에만 볼 수 있어요. 안전한 곳에 보관해 주세요.

## 키 넣는 방법 { #headers }

연동 키를 각 SDK의 API 키 자리에 그대로 넣어요. 아래 헤더를 모두 받아요.

| 헤더 | 사용하는 곳 |
|---|---|
| `Authorization: Bearer tgpt_sk_...` | OpenAI SDK, Anthropic SDK의 `authToken` |
| `x-api-key: tgpt_sk_...` | Anthropic SDK의 `apiKey` |
| `x-goog-api-key: tgpt_sk_...` | Google Gen AI SDK의 `apiKey` |

## 환경 변수로 보관하기 { #env }

키는 코드에 직접 적지 말고 **환경 변수**(프로그램 밖에 따로 저장해 두는 설정값)로 넣어 주세요.

```bash
# .env 파일
TIMELY_API_KEY=tgpt_sk_...
```

```typescript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://hello.timelyai.io/api/v2/chat/direct/openai/v1",
  apiKey: process.env.TIMELY_API_KEY,
});
```

!!! warning "키는 다른 사람에게 보여 주지 마세요"
    키가 노출되면 다른 사람이 내 크레딧으로 AI를 쓸 수 있어요. 깃허브 같은 공개 저장소에 올라가지 않게 주의하고, 노출됐다면 바로 재발급해 주세요.

## IP 접속 제한 { #ip }

스페이스에 **IP 접속 제한**이 설정되어 있으면 API 호출에도 같은 제한이 적용돼요.

- 허용되지 않은 주소에서 호출하면 **403**이 반환돼요.
- 서버에서 호출할 때는 **그 서버의 공인 IPv4 주소**가 허용 목록에 있어야 해요.
- 허용 목록은 어드민이 [스페이스 보안 — IP 접근 허용 설정](../../admin/space/security.md#access)에서 관리해요.

## 연결 확인하기 { #check }

설정을 마친 뒤 모델 목록을 조회해 보면 연결이 됐는지 바로 알 수 있어요.

```bash
curl https://hello.timelyai.io/api/v2/chat/direct/openai/v1/models \
  -H "Authorization: Bearer $TIMELY_API_KEY"
```

JSON 목록이 나오면 정상이에요.

## 인증 오류가 날 때 { #troubleshoot }

오류 메시지를 보면 **어느 서버가 거절했는지** 알 수 있어요.

| 오류 메시지 | 거절한 곳 | 원인 |
|---|---|---|
| `Incorrect API key provided: tgpt_sk_...` (`platform.openai.com` 안내가 함께 나옴) | OpenAI | **baseURL이 적용되지 않았어요.** 키는 정상일 가능성이 높아요 |
| `invalid x-api-key` | Anthropic | **baseURL이 적용되지 않았어요.** |
| `유효하지 않은 API 키입니다` (한글) | Timely | 주소는 정상이에요. 키가 틀렸거나, 재발급해서 이전 키가 꺼진 경우예요 |
| `Missing Authorization header` · `Invalid Authorization header format` | Timely | 주소는 정상이에요. 키가 요청에 실리지 않았어요 (`apiKey` 설정 확인) |

가장 흔한 것은 첫 번째예요. 공급사 이름이 들어간 안내가 보이면 키 문제가 아니라 **주소 문제**이니 [기본 주소](../overview.md#base-url)를 다시 확인해 주세요.
