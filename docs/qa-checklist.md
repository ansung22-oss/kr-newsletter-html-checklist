# 발송 전 QA 체크리스트

이슈·PR·노션에 그대로 붙여 쓰는 목록입니다. 각 항목의 이유와 방법은 저장소 [README](../README.md)에 있습니다.

## 내용

- [ ] 첫 화면에 이 메일이 무엇인지, 왜 보냈는지 보인다
- [ ] 프리헤더를 넣었고, 본문 첫 문장이 그대로 반복되지 않는다
- [ ] 이미지가 차단되어도 내용이 이해된다
- [ ] 모든 링크에 실제 목적지가 있고 추적 파라미터가 붙어 있다
- [ ] 오탈자와 `{{이름}}` 같은 치환 변수 잔여물이 없다
- [ ] 수신자 이름·회사명이 빈 경우에도 문장이 어색하지 않다

## 레이아웃

- [ ] 폭 600px, 모바일에서 가로 스크롤이 없다
- [ ] 레이아웃 표에 `role="presentation"`, `cellpadding="0"`, `cellspacing="0"`, `border="0"`
- [ ] 핵심 스타일이 인라인으로 들어가 있다
- [ ] 모든 텍스트에 `font-size`와 `line-height`를 지정했다
- [ ] Outlook(Windows)에서 여백이 유지된다
- [ ] 다크모드에서 로고·버튼·본문이 읽힌다

## 크기와 성능

- [ ] HTML이 80KB 이하다 (`python3 scripts/check_email_size.py mail.html`)
- [ ] base64 인라인 이미지가 없다
- [ ] 외부 이미지가 모두 `https` 절대 URL이고 200으로 응답한다
- [ ] 모든 `<img>`에 `width`·`height` 속성과 `alt`가 있다
- [ ] 트래킹 픽셀이 본문 위쪽에 있다

## 발송 설정

- [ ] 발신 도메인의 SPF·DKIM·DMARC가 통과한다 (https://ezsender.net/tools/domain-check)
- [ ] `From` 이름과 주소가 실제 운영 주소이고 `Reply-To`가 응답 받을 곳이다
- [ ] `List-Unsubscribe`·`List-Unsubscribe-Post` 헤더가 붙는다
- [ ] 수신거부 엔드포인트가 POST `List-Unsubscribe=One-Click`에 2xx로 응답한다
- [ ] 본문에 눈에 보이는 수신거부 링크가 있다
- [ ] 광고성 메일이면 제목에 `(광고)`, 본문에 전송자 정보·수신거부 방법이 있다
- [ ] 수신거부·반송·블랙리스트 주소가 명단에서 제외되어 있다
- [ ] 평문(text/plain) 대체 본문이 함께 생성된다

## 테스트

- [ ] Gmail·네이버 메일·Outlook(Windows)·모바일 Gmail·아이폰 메일에서 실제 수신 확인
- [ ] 모바일에서 제목이 잘리지 않는다 (https://ezsender.net/tools/subject-line-checker)
- [ ] 다크모드를 켠 상태에서 한 번 더 확인
- [ ] 수신거부 링크를 직접 눌러 명단에서 빠지는지 확인
