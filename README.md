# 한국어 뉴스레터 이메일 HTML 체크리스트

> **이 문서는 이메일 마케팅 플랫폼 [이지센더(EZSender)](https://ezsender.net)를 직접 개발·운영하며 정리한 것입니다.** 한국어 뉴스레터를 만들고 보내는 팀이 발송 버튼을 누르기 전에 확인할 항목을 한 장에 모았습니다. 뉴스레터 플랫폼을 쓰든 자체 발송 서버를 쓰든 상관없이 그대로 적용됩니다.
>
> 브라우저에서 바로 써 볼 수 있는 무료 도구 — [가입 없는 에디터 체험](https://ezsender.net/demo) · [제목 길이 체커](https://ezsender.net/tools/subject-line-checker) · [발신 도메인 진단](https://ezsender.net/tools/domain-check) · [이메일 마케팅 가이드](https://ezsender.net/guide)

이메일 HTML은 브라우저 HTML의 부분집합입니다. 화면에서 잘 보이던 페이지를 그대로 붙여 넣으면 Outlook에서 간격이 무너지고, Gmail에서 본문이 잘리고, 다크모드에서 로고가 사라집니다. 이 문서는 그 세 가지(레이아웃 · 크기 · 수신거부)를 기준으로 정리했습니다.

- 예제 도메인은 모두 `example.com`입니다. 그대로 복사하지 말고 자기 도메인으로 바꿔 쓰세요.
- 바로 쓸 수 있는 파일: [헤더 샘플](examples/list-unsubscribe-headers.txt) · [뼈대 템플릿](examples/email-boilerplate.html) · [크기 검사 스크립트](scripts/check_email_size.py)
- 영어 요약은 문서 맨 아래에 있습니다.

---

## 30초 요약

| 점검 항목 | 기준 | 넘겼을 때 |
| --- | --- | --- |
| HTML 코드 크기 | **80KB 이하 권장**, 102KB 초과하면 Gmail이 클리핑 | 본문 잘림, 표 깨짐, 하단 트래킹 픽셀·수신거부 링크 소실 |
| 레이아웃 | 표(table) + 인라인 CSS, 폭 600px | Outlook(Windows)·일부 앱에서 여백과 정렬 붕괴 |
| 이미지 | 절대 `https` URL, `width`/`height` 속성, `alt` | 이미지 차단 시 빈 화면, 레이아웃 흔들림 |
| 다크모드 | 순수 흰색(`#ffffff`) 배경 회피, 글자는 이미지에 굽지 않기 | 로고·버튼이 배경에 묻혀 안 보임 |
| 수신거부 | `List-Unsubscribe` + `List-Unsubscribe-Post` 헤더 + 본문 링크 | Gmail 벌크 발신 요건 미충족, 스팸 신고율 상승 |
| 한글 인코딩 | 본문 UTF-8, 제목은 MIME 인코딩 | 제목 깨짐, 스팸 판정 사유 |

---

## 1. 이메일 HTML은 브라우저 HTML의 부분집합입니다

### 1.1 지금도 표(table)로 짜는 이유

Outlook(Windows)은 Word 렌더링 엔진으로 메일을 그립니다. `display:flex`, `display:grid`, `max-width`, `position`을 무시하고, 여백도 `margin`이 아니라 `padding`으로만 안정적으로 계산합니다. 그래서 지금도 표 레이아웃이 가장 예측 가능한 선택입니다.

```html
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#f7f7f7;">
  <tr>
    <td align="center" style="padding:24px 12px;">
      <table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"
             style="width:600px; max-width:600px; background:#ffffff;">
        <tr><td style="padding:32px 24px; font-family:'Apple SD Gothic Neo','Malgun Gothic',sans-serif; font-size:16px; line-height:1.7; color:#222222;">
          본문
        </td></tr>
      </table>
    </td>
  </tr>
</table>
```

- `role="presentation"`은 레이아웃용 표라는 뜻입니다. 화면 읽기 프로그램이 표로 읽지 않게 합니다.
- 폭은 `width="600"` 속성과 `style="width:600px"`을 같이 둡니다. 속성만 있으면 반응형 미디어쿼리에서 바꾸기 어렵고, 스타일만 있으면 Outlook이 무시합니다.
- 모바일은 `width:100%`와 미디어쿼리를 같이 두는 유동형(fluid-hybrid) 방식이 무난합니다. 미디어쿼리가 무시되는 앱에서도 600px 표가 화면 밖으로 넘치지 않게 `max-width:100%`를 함께 두세요.

### 1.2 스타일은 인라인으로, `<style>`은 보조로

Gmail은 머리의 `<style>`과 미디어쿼리를 어느 정도 지원하지만, 앱 버전과 클라이언트에 따라 머리 스타일을 통째로 버리는 경우가 있습니다. 핵심 서체·색·여백은 **모든 요소의 `style` 속성**에 넣고, `<style>`에는 미디어쿼리와 다크모드 보정만 두세요.

- 인라인 스타일은 우선순위가 높아 `:hover`, 미디어쿼리를 덮습니다. 반응형에서 바꿔야 하는 값에는 `!important`를 붙입니다.
- 클래스 선택자만 믿지 마세요. 클래스는 `<style>`이 살아 있는 클라이언트에서만 동작합니다.
- 외부 CSS(`<link>`, `@import`)는 거의 모든 클라이언트가 제거합니다.

### 1.3 쓰지 않는 편이 안전한 것

| 쓰지 않는 것이 안전한 것 | 이유 | 대안 |
| --- | --- | --- |
| `flex`, `grid` | Outlook(Windows) 미지원 | 표 + `td` 정렬, 또는 미디어쿼리 안에서만 |
| `position:absolute` | Outlook·일부 앱 무시 | 표 셀 정렬 |
| `div`의 `max-width` | Outlook 무시 | 표의 `width` + MSO 조건부 주석 |
| `div`의 `background-image` | Outlook 무시 | VML 배경 또는 단색 배경 + 텍스트 |
| `border-radius`, `box-shadow` | Outlook 무시 | 각진 모양으로도 읽히게 설계 |
| SVG, `<video>`, `<iframe>` | 대부분 차단·제거 | PNG/JPG 이미지 + 링크 |
| `<form>`, `<input>`, `<select>` | Gmail 등에서 제거되거나 동작 안 함 | 설문·신청은 링크로 |
| `@import`, `<link rel="stylesheet">` | 전 클라이언트 제거 | 인라인 |
| 웹폰트(`@font-face`) | 일부만 지원, 한글 웹폰트는 더 불안정 | 시스템 폰트 스택 |
| `:hover`, `transition`, `animation` | 부분 지원·무시 | 마우스 없이도 읽히는 정적 상태 |
| `<ul>`/`<ol>` 기본 불릿 | Outlook 들여쓰기가 다름 | 표 또는 `·` 문자 |

한국어 서체는 시스템 폰트 스택으로 충분합니다.

```css
font-family: 'Apple SD Gothic Neo', 'Malgun Gothic', '맑은 고딕', 'Nanum Gothic', '나눔고딕', sans-serif;
```

### 1.4 이미지

- 주소는 절대 URL(`https`)로만 씁니다. 상대 경로는 클라이언트에 따라 깨집니다.
- `<img>`에 `width`, `height` 속성과 `style="display:block; border:0;"`을 함께 둡니다. 속성이 없으면 로딩 전후로 레이아웃이 흔들립니다.
- `alt`는 비워 두지 마세요. 이미지 차단이 기본인 앱이 많아, `alt`와 배경색이 사실상 본문 역할을 합니다. 장식용 이미지에만 `alt=""`를 씁니다.
- 글자를 이미지에 구워 넣지 마세요. 이미지가 차단되면 내용이 통째로 사라집니다. 로고·배너만 이미지로 두고, 안내 문구는 실제 텍스트로 씁니다.
- 파일 크기는 보통 200KB 이하, 가로 1200px 이내(2배 화면 대응)면 충분합니다. 이미지 파일 크기는 아래 102KB 클리핑 계산에 포함되지 않습니다.

### 1.5 다크모드

클라이언트마다 다크모드 처리 방식이 다릅니다. 같은 코드가 어떤 곳에서는 그대로 보이고, 어떤 곳에서는 색이 반전됩니다.

| 클라이언트 | 처리 방식 | `prefers-color-scheme` |
| --- | --- | --- |
| Apple Mail (Mac·iOS) | 대체로 그대로, 순수 흰색 배경은 반전 | 지원 |
| Outlook.com | 밝은 배경을 어둡게 부분 반전 | 미지원 |
| Outlook 앱 (iOS·Android) | 부분 반전 | 미지원 |
| Gmail 앱 (iOS) | 전체 색 반전 | 미지원 |
| Gmail 앱 (Android) | 부분 반전 | 미지원 |
| Outlook 2021 (Windows) | 전체 반전 | 미지원 |
| Gmail 웹 | 변화 없음 | 미지원 |

출처: Litmus 다크모드 가이드(2025-02), caniemail 지원표. 클라이언트 업데이트로 바뀌므로 실제 발송 전에 각 앱에서 확인하는 편이 정확합니다.

실무 규칙 네 가지입니다.

1. 배경은 `#ffffff` 대신 `#f7f7f7`, `#fbfbfb`처럼 살짝 낮춘 흰색을 씁니다. 순수 흰색은 Apple Mail이 반전 대상으로 삼습니다.
2. 로고는 투명 PNG에 밝은 배경 박스를 두거나, 어두운 배경에서도 보이도록 외곽선을 넣습니다. 검은 글자 로고를 투명 배경으로 두면 반전된 화면에서 사라집니다.
3. 버튼은 배경색과 글자색의 대비를 확보합니다. 반전되어도 읽히도록 중간 톤(예: `#1f6feb` 배경 + 흰 글자)을 쓰고, 테두리를 함께 둡니다.
4. `prefers-color-scheme`는 보정용으로만 씁니다. Gmail과 Outlook Windows는 이 미디어쿼리를 무시하므로, 이 블록이 없어도 읽히게 만드는 것이 먼저입니다.

```html
<style>
  @media (prefers-color-scheme: dark) {
    .dark-bg { background:#1b1b1b !important; }
    .dark-text { color:#f2f2f2 !important; }
  }
</style>
```

### 1.6 한글 본문과 헤더

- 본문은 UTF-8로 보내고 `<meta charset="utf-8">`를 넣습니다. 직접 SMTP로 보낼 때는 `Content-Type: text/html; charset=UTF-8`을 함께 지정합니다.
- 제목·발신자 이름 같은 헤더의 한글은 MIME 인코딩(RFC 2047)이 필요합니다. `=?UTF-8?B?7J2066Ck7JWEIOuTpOyWseyalA==?=` 형태입니다. 인코딩하지 않은 8비트 한글 헤더는 깨져 보이고 스팸 판정 사유가 됩니다.
- 줄바꿈은 `<br>`로 합니다. 소프트 줄바꿈에 기대면 클라이언트마다 다르게 접힙니다.
- 줄 간격은 `line-height:1.6` 이상을 권합니다. 한글은 영문보다 세로로 빽빽해 보입니다.

---

## 2. Gmail 102KB 클리핑

### 2.1 기준

Gmail은 메시지가 일정 크기를 넘으면 본문 앞부분만 보여 주고 **"[메시지가 잘렸습니다]"** 안내와 **"전체 메시지 보기"** 링크를 붙입니다. 데스크톱·웹 기준으로 흔히 **102KB**가 언급됩니다.

숫자를 외우기보다 알아 둘 것은 세 가지입니다.

1. **세는 대상은 HTML 코드입니다.** 텍스트, 인라인 스타일, 링크 URL, 추적 코드가 모두 포함됩니다. 외부 이미지 파일 크기는 포함되지 않습니다(URL 문자열만 포함).
2. **잘리는 지점은 발송 직전 코드가 아니라, 받는 서버가 본 HTML 파트입니다.** 발송 서비스가 링크를 추적 URL로 바꾸고, 인코딩을 붙이는 과정에서 원본보다 커집니다. 그래서 102KB에 딱 맞추면 이미 늦습니다. **80KB 이하를 목표**로 두세요.
3. **모바일 앱은 한도가 더 작습니다.** Gmail iOS 앱에서 20KB 근처에서 잘린 사례가 보고되고, 다른 모바일 앱은 75KB 근처로 알려져 있습니다. 모바일 열람 비중이 높다면 더 줄여야 합니다.

### 2.2 클리핑되면 실제로 생기는 일

- 표나 `div`가 중간에서 끊겨 레이아웃이 깨집니다. 닫는 태그가 잘리기 때문입니다.
- 하단의 **수신거부 링크와 트래킹 픽셀이 사라집니다.** 오픈율 집계가 누락되고, 원클릭 수신거부 경로도 함께 사라집니다.
- "전체 메시지 보기"로 연 화면은 원본과 다릅니다. Gmail이 일부 스타일을 제거한 상태로 보여 주므로, 레이아웃이 더 어긋나 보일 수 있습니다.
- 같은 제목으로 테스트 메일을 여러 번 보내면 Gmail이 한 스레드로 묶어 크기가 불어납니다. 테스트는 제목을 바꿔서 보내세요.

### 2.3 줄이는 방법

- **base64 인라인 이미지 제거.** 코드 안에 들어가므로 그대로 계산됩니다. 이미지 한두 장만 넣어도 한도를 넘습니다. 외부 URL로 바꾸세요.
- **중복 인라인 스타일 정리.** 같은 스타일을 수십 개 셀에 반복하면 금방 커집니다. 표 전체에 상속되는 값은 위쪽 셀에만 둡니다.
- **불필요한 래퍼 표 제거.** 에디터가 자동으로 감싼 `table > tr > td > table > tr > td` 구조를 확인하세요.
- **주석 제거.** 제작용 주석과 조건부 주석(`<!--[if mso]>`)이 많으면 눈에 띄게 줄어듭니다. 조건부 주석은 Outlook 대응에 필요하니, 정말 필요한 것만 남깁니다.
- **트래킹 픽셀을 위쪽으로.** 크기는 줄지 않지만, 클리핑되어도 오픈 집계는 남습니다.
- **긴 글은 "전문 보기" 링크로.** 한 통에 다 담지 말고 웹 버전으로 나눕니다. Gmail이 붙이는 링크보다 눈에 띄게 배치하세요.

### 2.4 측정

- 발송 서비스가 보여 주는 메시지 크기를 확인합니다.
- Gmail로 테스트 발송한 뒤 **원본 보기**로 실제 크기를 봅니다. 서비스가 붙인 추적 코드까지 포함된 값입니다.
- 이 저장소의 스크립트로 파일 크기를 근사합니다. 발송 전에 빠르게 거르는 용도입니다.

```bash
python3 scripts/check_email_size.py examples/email-boilerplate.html
```

---

## 3. 원클릭 수신거부 (RFC 8058)

### 3.1 헤더 두 개

```text
List-Unsubscribe: <https://example.com/u/9f3c1a7d>, <mailto:unsub@example.com?subject=unsubscribe>
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```

- `List-Unsubscribe`는 RFC 2369, `-Post`는 RFC 8058입니다. **두 헤더가 모두 있어야** 원클릭으로 인정됩니다.
- URI는 **`https`를 먼저**, `mailto`를 보조로 둡니다. Gmail은 `https` URI와 `-Post` 헤더 조합을 원클릭으로 봅니다. `mailto`만 있는 헤더는 Gmail 기준 원클릭 요건을 충족하지 못합니다.
- 헤더 한 줄은 998자를 넘지 않게 합니다(RFC 5322). URI가 여러 개면 줄을 접어(folding) 넣으세요.
- 본문에도 **눈에 보이는 수신거부 링크**를 둡니다. 헤더만으로는 수신자가 직접 찾을 수 없습니다.

복사해서 쓰는 샘플은 [examples/list-unsubscribe-headers.txt](examples/list-unsubscribe-headers.txt)에 있습니다.

### 3.2 수신거부 엔드포인트가 지켜야 하는 것

메일 클라이언트가 `https://example.com/u/9f3c1a7d`로 보내는 요청은 사람이 누르는 페이지가 아니라 **기계가 보내는 POST**입니다.

```text
POST /u/9f3c1a7d HTTP/1.1
Host: example.com
Content-Type: application/x-www-form-urlencoded
Content-Length: 26

List-Unsubscribe=One-Click
```

- **POST를 받아 즉시 처리하고 2xx로 응답**합니다. 로그인, 확인 페이지, 추가 동의를 요구하면 원클릭이 아닙니다.
- **GET은 사람용 페이지**로 둡니다. 브라우저로 열었을 때 "수신거부되었습니다"를 보여 주면 됩니다.
- **멱등**이어야 합니다. 같은 요청이 여러 번 와도 같은 결과여야 하고, 오류를 내면 안 됩니다.
- **수신자 식별은 토큰으로.** URL에 이메일 주소를 평문으로 넣으면 주소가 유출되고, 제3자가 남의 주소를 수신거부시킬 수 있습니다.
- 처리 후에는 **명단에서 즉시 제외**하고, 발송 직전에 한 번 더 확인합니다. 수신거부 요청은 48시간 안에 반영하는 것이 권장 기준입니다(즉시가 안전).
- 응답을 200으로 돌려주면서 실제로는 처리하지 않는 구현이 가장 흔한 실수입니다. 다음 발송에서 또 받으면 신고로 이어집니다.

### 3.3 Gmail·Yahoo 벌크 발신 요건

2024년 2월부터 Gmail은 하루 5,000통 이상(같은 기본 도메인 합산)을 보내는 발신자에게 아래를 요구합니다.

- SPF와 DKIM 인증, DMARC(`p=none` 허용)
- 발송 도메인·IP의 정방향·역방향 DNS(PTR), TLS 연결
- Postmaster Tools 기준 스팸 신고율 0.3% 미만
- RFC 5322 형식 준수, `From` 도메인과 SPF/DKIM 도메인 정렬
- 광고·구독 메일은 **원클릭 수신거부 헤더와 본문의 눈에 보이는 수신거부 링크**가 함께 있어야 합니다

한 번이라도 기준을 충족하면 계속 벌크 발신자로 봅니다. Yahoo도 같은 시기에 벌크 발신자에게 인증·수신거부·신고율 요건을 적용했고, 원클릭은 RFC 8058 POST 방식을 권장하며 `mailto`도 허용합니다. 두 곳 모두 수신거부는 2일 안에 처리해야 합니다.

5,000통 미만이라도 원클릭을 넣는 편이 좋습니다. 스팸 신고율이 낮아지고, 나중에 발송량이 늘 때 그대로 쓸 수 있습니다.

### 3.4 국내 법적 요건은 따로

기술 헤더와 별개로, 국내 수신자에게 영리 목적 광고성 정보를 보낼 때는 정보통신망법이 적용됩니다.

- 사전 수신 동의를 받고 그 기록을 보관합니다.
- 제목 맨 앞에 `(광고)`를 표시합니다.
- 본문에 전송자 명칭, 연락처, 수신거부 방법을 명시합니다.
- 수신거부 의사를 밝힌 주소는 즉시 제외하고 재발송하지 않습니다.

법률 판단은 별도 검토가 필요한 영역입니다. 이 문서는 실무 체크 항목으로만 다룹니다.

### 3.5 동작 확인

```bash
curl -i -X POST https://example.com/u/9f3c1a7d \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "List-Unsubscribe=One-Click"
```

- 2xx가 오는지, 명단에서 실제로 빠지는지 확인합니다.
- Gmail로 테스트 발송하면 발신자 옆에 수신거부 버튼이 뜹니다(평판·참여도가 쌓인 발신자에게만 표시됩니다). 버튼이 안 보여도 헤더가 틀렸다는 뜻은 아닙니다.
- Yahoo는 웹메일에서 확인하는 편이 정확합니다.

---

## 4. 발송 전 QA 체크리스트

### 내용

- [ ] 첫 화면(스크롤 없이 보이는 영역)에 이 메일이 무엇인지, 왜 보냈는지 보인다
- [ ] 프리헤더를 넣었고, 본문 첫 문장이 그대로 반복되지 않는다
- [ ] 이미지가 차단되어도 내용이 이해된다 (글자를 이미지에 굽지 않았다)
- [ ] 모든 링크에 실제 목적지가 있고, 추적 파라미터가 붙어 있다
- [ ] 오탈자와 `{{이름}}` 같은 치환 변수 잔여물이 없다
- [ ] 수신자 이름·회사명이 비어 있을 때 문장이 어색하지 않다

### 레이아웃

- [ ] 폭은 600px, 모바일에서 가로 스크롤이 없다
- [ ] 레이아웃 표에 `role="presentation"`, `cellpadding="0"`, `cellspacing="0"`, `border="0"`
- [ ] 핵심 스타일이 인라인으로 들어가 있다
- [ ] 모든 텍스트에 `font-size`와 `line-height`를 지정했다 (상속에 기대지 않았다)
- [ ] Outlook(Windows)에서 여백이 유지된다
- [ ] 다크모드에서 로고·버튼·본문이 읽힌다

### 크기와 성능

- [ ] HTML이 80KB 이하다 (`python3 scripts/check_email_size.py`)
- [ ] base64 인라인 이미지가 없다
- [ ] 외부 이미지가 모두 `https` 절대 URL이고 200으로 응답한다
- [ ] 모든 `<img>`에 `width`·`height` 속성과 `alt`가 있다
- [ ] 트래킹 픽셀이 본문 위쪽에 있다

### 발송 설정

- [ ] 발신 도메인의 SPF·DKIM·DMARC가 통과한다 ([도메인 진단](https://ezsender.net/tools/domain-check))
- [ ] `From` 이름과 주소가 실제 운영 주소이고, `Reply-To`가 응답 받을 곳이다
- [ ] `List-Unsubscribe`·`List-Unsubscribe-Post` 헤더가 붙고, 엔드포인트가 POST에 2xx로 응답한다
- [ ] 본문에 눈에 보이는 수신거부 링크가 있다
- [ ] 광고성 메일이면 제목에 `(광고)`, 본문에 전송자 정보·수신거부 방법이 있다
- [ ] 수신거부·반송·블랙리스트 주소가 명단에서 제외되어 있다
- [ ] 평문(text/plain) 대체 본문이 함께 생성된다

### 테스트

- [ ] Gmail·네이버 메일·Outlook(Windows)·모바일 Gmail·아이폰 메일에서 실제 수신 확인
- [ ] 모바일에서 제목이 잘리지 않는다 ([제목 길이 체커](https://ezsender.net/tools/subject-line-checker))
- [ ] 다크모드를 켠 상태에서 한 번 더 확인
- [ ] 수신거부 링크를 직접 눌러 명단에서 빠지는지 확인

같은 목록을 이슈·PR 템플릿으로 쓰려면 [docs/qa-checklist.md](docs/qa-checklist.md)를 복사하세요.

---

## 5. 증상별 원인

| 증상 | 흔한 원인 | 확인할 곳 |
| --- | --- | --- |
| Outlook에서만 간격이 사라짐 | `div`의 `margin`, Word 엔진 | `td`의 `padding`으로 바꾸고 MSO 조건부 주석 사용 |
| Gmail 앱에서 글자가 작아짐 | 폰트 크기 미지정, 상속 | 모든 텍스트 요소에 `font-size` 지정 |
| 이미지가 안 보임 | 상대 경로, `http` 주소, 이미지 차단 | 절대 `https` URL, `alt`, 배경색 |
| 버튼이 파란 밑줄 링크로 보임 | `<a>`에 스타일 미적용 | `td`에 배경색, `a`에 인라인 스타일과 `text-decoration:none` |
| 다크모드에서 로고가 사라짐 | 검은 로고 + 투명 배경 | 밝은 배경 박스, 외곽선, 반전 대응 이미지 |
| 일부 수신자만 레이아웃이 깨짐 | 102KB 클리핑 | 원본 보기로 크기 확인 |
| 제목이 깨져 보임 | 헤더 미인코딩 | RFC 2047 MIME 인코딩 |
| 네이버에서 스팸함으로 감 | 인증 미비, 이미지 비중 과다, 본문 빈약 | SPF·DKIM·DMARC, 텍스트 비중, 수신거부 |
| 표가 중간에서 끊김 | 클리핑 또는 닫는 태그 누락 | 크기 확인, 태그 검증 |
| 수신거부 버튼이 안 보임 | 헤더 누락 또는 발신 평판 부족 | 헤더 확인, 발송 이력 관리 |

---

## 6. 뉴스레터 플랫폼·대량메일 발송 업체를 고를 때 같이 볼 것

이 문서의 항목은 발송 도구가 대신 처리해 주기도 하고, 전혀 처리해 주지 않기도 합니다. 뉴스레터 플랫폼이나 대량메일 발송 업체를 고를 때는 아래를 확인해 보세요.

- **에디터가 만들어 내는 HTML을 볼 수 있는가.** 블록으로 조립한 결과가 표 레이아웃과 인라인 스타일로 나오는지, `flex`·`div`만 남는지에 따라 위 1장의 문제가 그대로 발생합니다.
- 발송 전에 **크기와 이미지 대체 텍스트(alt)** 를 점검해 주는가.
- **원클릭 수신거부 헤더를 자동으로 붙여 주는가.** 서비스가 대신 처리하지 않으면 사용자가 직접 설정해야 합니다.
- **테스트 메일과 미리보기**가 실제 클라이언트 기준인가.
- 가입 전에 **에디터를 써 볼 수 있는가**. 가입 없이 미리보기까지 해 볼 수 있으면 판단이 빨라집니다.

이지센더는 이 과정을 직접 겪으며 만들었습니다. 에디터까지 100% 자체 제작이라 블록이 곧 이메일용 HTML로 렌더링되고, 같은 렌더러가 미리보기와 발송 본문을 함께 만듭니다. 아래 도구는 모두 무료이고, 가입 없이 쓸 수 있는 것도 있습니다.

| 도구 | 하는 일 |
| --- | --- |
| [에디터 체험 `/demo`](https://ezsender.net/demo) | 가입 없이 템플릿을 고르고 뉴스레터 본문을 편집·미리보기 |
| [제목 길이 체커 `/tools/subject-line-checker`](https://ezsender.net/tools/subject-line-checker) | 제목·프리헤더 글자 수와 모바일·PC 잘림 지점 비교 (브라우저에서만 계산, 서버 전송 없음) |
| [발신 도메인 진단 `/tools/domain-check`](https://ezsender.net/tools/domain-check) | SPF·DKIM·DMARC·MX를 한 화면에서 무료 점검 |
| [이메일 마케팅 가이드 `/guide`](https://ezsender.net/guide) | 수신 동의, 주소록 정리, 첫 발송, 도달률·오픈율·클릭률 개선 순서 |

무료 플랜은 수신자 500명까지 보관하고 월 2회, 회당 500명까지 보낼 수 있습니다. 발송 메일에 스폰서 배너가 붙고, 제공 이미지에는 워터마크가 표시됩니다. 자세한 범위는 [무료로 시작하기](https://ezsender.net/free)에 정리되어 있습니다.

같은 방식으로 정리한 발신 인증 문서도 있습니다 → [한국 이메일 발송 인증 체크리스트 (SPF·DKIM·DMARC)](https://github.com/ansung22-oss/kr-email-auth-checklist)

### 외부에서 함께 보는 자료

- [caniemail.com](https://www.caniemail.com/) — 클라이언트별 CSS·HTML 지원표. 기능별로 실제 테스트 결과를 볼 수 있습니다.
- [Litmus 다크모드 가이드](https://www.litmus.com/blog/the-ultimate-guide-to-dark-mode-for-email-marketers) — 클라이언트별 다크모드 처리 방식.
- [mail-tester.com](https://www.mail-tester.com/) — SPF·DKIM·DMARC와 스팸 점수 확인.
- Gmail 발신자 가이드라인 — <https://support.google.com/mail/answer/81126?hl=ko>
- RFC 2369 (List-Unsubscribe) — <https://www.rfc-editor.org/rfc/rfc2369>
- RFC 8058 (원클릭 수신거부) — <https://www.rfc-editor.org/rfc/rfc8058>
- RFC 5322 (인터넷 메시지 형식) — <https://www.rfc-editor.org/rfc/rfc5322>

---

## 7. 저장소 구성

```text
README.md                              이 문서
docs/qa-checklist.md                   발송 전 QA 체크리스트 (복사용)
examples/list-unsubscribe-headers.txt  수신거부 헤더 샘플
examples/email-boilerplate.html        600px 표 레이아웃 뼈대 (다크모드·한글 서체 반영)
scripts/check_email_size.py            HTML 크기·외부 이미지·alt 누락 점검
```

스크립트는 표준 라이브러리만 씁니다. 파이썬 3.8 이상이면 바로 실행됩니다.

```bash
# 파일 하나
python3 scripts/check_email_size.py mail.html

# 여러 개, 문제가 있으면 종료 코드 1 (CI에서 사용)
python3 scripts/check_email_size.py out/*.html
```

---

## 이 문서에 대하여

이 체크리스트는 이메일 마케팅 플랫폼 [이지센더](https://ezsender.net)를 직접 만들면서 정리한 것입니다. 클라이언트 동작과 수신사 정책은 예고 없이 바뀌므로, 실제 발송 전에는 위 공식 문서와 각 앱에서의 실제 수신 결과를 함께 확인하세요.

- 수정·추가는 이슈와 PR로 받습니다. 근거 문서 링크를 같이 적어 주세요.
- 문서 라이선스: [CC BY 4.0](LICENSE) (출처를 밝히면 상업적 이용 포함 자유롭게 사용 가능)

---

## English summary

A practical checklist for building HTML newsletters that survive Korean and global email clients.

**Layout**

1. Use tables with `role="presentation"`, 600px wide, and put every essential style inline. Outlook for Windows ignores `flex`, `grid`, `max-width` on `div`, and `margin` for spacing.
2. Avoid SVG, video, iframes, form controls, external CSS, web fonts and `position:absolute`. Keep `border-radius` and `box-shadow` as decoration only.
3. Images: absolute `https` URLs, `width`/`height` attributes, `alt` text, and never put body copy inside an image.
4. Dark mode: avoid pure `#ffffff` backgrounds (Apple Mail inverts them), keep logos visible on dark backgrounds, and treat `prefers-color-scheme` as an enhancement — Gmail and Outlook for Windows ignore it.

**Gmail 102KB clipping**

Gmail clips messages around 102KB of HTML (text, styles, links and tracking code — not image files) and hides the rest behind "View entire message". The threshold that matters is the HTML part as the receiving server sees it, after your sending service rewrites links, so target **80KB or less**. Mobile apps clip earlier (reported around 20KB on Gmail for iOS). Remove base64 images, duplicate inline styles, wrapper tables and unused comments; move the tracking pixel near the top.

**One-click unsubscribe (RFC 8058)**

```text
List-Unsubscribe: <https://example.com/u/TOKEN>, <mailto:unsub@example.com?subject=unsubscribe>
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```

The endpoint must accept `POST` with the body `List-Unsubscribe=One-Click`, process it without a login or confirmation page, answer 2xx, and be idempotent. Identify the recipient by token, never by a plain email address in the URL. Put a visible unsubscribe link in the message body too. Gmail requires one-click unsubscribe plus a body link for bulk senders (5,000+ messages/day per primary domain), and honors requests within two days.

**Check before sending**: size under 80KB, no base64 images, DMARC passing, both unsubscribe headers present, visible unsubscribe link, `(광고)` prefix and sender details for Korean commercial mail.

**Tool**: `python3 scripts/check_email_size.py mail.html` reports byte size, external images and missing `alt`.
