---
id: X113-astra
question_id: X113
domain: development-management
source: astra
title: 한 이름 두 엔드포인트의 식별 열쇠
origin: 대공사 3차 참조 점검 구멍 ③(claude/vcca-overhaul3-reference-check-20261129.md — D4 api.grapes.by_grape_id_path 하나에 GET · POST) — 무백 2026-11-29 15:3x 「응, 7건 다」
---
# X113 · 한 이름 두 엔드포인트의 식별 열쇠

- 조사: gpt-6.2-astra(high) · 2026-11-29 15:44:31 KST
- 질문 문서: queue/X113-overhaul3-operation-identity-key.md

## 요약

- **관행 제안** · 설계 ID는 자원을 계속 가리키게 두고, 그 아래에 동작별 ID를 둔다. 한 API 판본 안에서 코드·시험을 대조할 키는 **HTTP 메서드와 명세의 경로 템플릿**이다. 여러 API를 함께 색인하면 API 범위를 키에 포함한다. [1][2]
- **확립** · OpenAPI의 동작 식별자(operationId)는 선택 항목이며, 선언하면 해당 API가 기술하는 모든 동작 사이에서 유일해야 한다. 태그나 경로가 달라도 이 제약을 받는다. [1]

## (a) 자원과 동작의 식별 범위

**확립** · HTTP는 요청 메서드(method)로 요청의 의미를 나타낸다. OpenAPI 3.1.1의 경로 항목(Path Item)은 한 경로 템플릿에 get, post 등 메서드별 동작(Operation)을 놓는다. 이에 따라 동일 경로의 GET과 POST에는 각각의 파라미터·응답·권한 설명을 연결할 수 있다. operationId는 대소문자를 구별하고 도구가 이를 동작 식별에 사용할 수 있다. [1][2]

**관행 제안** · 조회 범위를 정한 뒤 K=(apiScope, method, pathTemplate)을 계산한다. apiScope는 서비스와 함께 배포·조회하는 계약 판본을 식별한다. method는 명세의 표준 동사 필드를 대응 HTTP 토큰으로 변환하고, pathTemplate은 호출 시 채운 URL 대신 명세의 템플릿을 쓴다. 경로 대소문자·끝 슬래시는 임의로 접지 않는다. 쿼리값과 요청 본문은 같은 동작 안의 입력으로 둔다. [1][2]

| 층 | 합성 예 | 연결 대상 |
| --- | --- | --- |
| 설계 자원 | R-JOBS | 작업 목록에 관한 설계와 설명을 연결한다. **관행 제안** [1][3] |
| 설계 동작 | OP-LIST / OP-CREATE | 안정된 두 ID를 R-JOBS의 하위 동작으로 등록한다. **관행 제안** [1][3] |
| 판본별 코드 관측 | (scheduler-v1, GET, /jobs) / (scheduler-v1, POST, /jobs) | 각각 OP-LIST와 OP-CREATE에 대응한다. 하나의 함수가 두 동사를 처리해도 관측은 두 건이다. **관행 제안** [1][5] |
| 시험 증거 | 조회 결과 검증 / 생성 후 상태 검증 | 실제 보낸 메서드와 템플릿으로 동작을 식별한다. 한 시험이 둘 다 호출하면 두 개의 구별되는 증거 링크를 만든다. **관행 제안** [1][3] |

## (b) 충돌과 별칭의 의미

**확립** · OSLC의 구성 관리(configuration management)는 여러 도구에서 온 버전화 자원을 한 구성에서 다룬다. SKOS의 정확 대응(exactMatch)은 추이적이고 근접 대응(closeMatch)은 추이적이지 않다. OWL의 sameAs는 두 이름이 동일 개체를 가리킨다는 강한 단언이다. 같은 표시 이름만으로 이런 동일성을 도출할 수 없다. [3][4]

**관행 제안** · 자원→동작은 ‘포함’, 동작→핸들러는 ‘구현’, 시험→동작은 ‘검증’으로 기록한다. 등록 키가 같은 서로 다른 동작은 충돌이다. 별칭(alias)은 과거와 현재의 이름이 같은 동작을 지칭한다는 근거가 있을 때만 둔다. 경로 하나를 공유하는 읽기와 쓰기를 동일 개체로 병합하면 조회 시험 하나가 생성 동작까지 검증한 것으로 보일 수 있다. [1][3][4]

**확립·응용** · OpenAPI는 같은 계층에서 변수 이름만 다른 두 템플릿을 동일하게 취급한다. 예컨대 /jobs/{id}와 /jobs/{name}을 별도 경로 항목으로 선언하면 잘못이다. 충돌 검사에서는 변수 위치를 정규화하되, 원래 이름·명세 위치는 증거에 보존한다. 구체 경로 /jobs/current는 변수 경로와 구별해 검사한다. [1]

## (c) 생성 문서에서 관찰한 실패

**확립 · 보고 범위** · Agno 이슈 #6885의 2026년 보고자는 2.5.6/2.5.7의 특정 설정에서 스텁 경로 30개 항목이 자동 생성 ID 6개를 공유했다고 기록했다. 서로 다른 다섯 HTTP 동사를 같은 핸들러에 등록한 결과였고, 보고자의 OpenAPI Generator 실행은 중복 ID 검증 오류 27건을 내고 클라이언트 생성을 중단했다. 이는 당사자 재현 보고이며 이 조사에서 재실행한 결과는 아니다. [5]

**관행** · FastAPI의 SDK 생성 안내는 함수명·경로·메서드를 이용한 이름 생성과, 짧은 메서드명을 위해 ID를 바꾸는 방법을 설명한다. 이름 변환 뒤의 충돌도 별도 검사할 이유가 있다. 예를 들어 코드 생성기가 대소문자를 접는다면 명세에서 서로 다른 이름이 같은 생성 심벌이 될 수 있다. 이 예의 발생 빈도는 주장하지 않는다. [1][6]

**논쟁·근거 한계** · 한 이슈로 다른 프레임워크의 결함률을 추정할 수 없다. 경로 단독 키 때문에 역공학 문서가 잘못된 시험을 연결하는 비율이나 VCCA의 실제 오연결 건수를 추정할 대표성 있는 측정은 **찾지 못함**. [5][6]

## (d) 키 변경과 과거 링크

| 변경 | 추적 레지스트리의 처리 | 기존 링크를 열었을 때 |
| --- | --- | --- |
| operationId 표기만 변경 | 동작 ID를 유지한다. 옛 이름에 유효 판본과 근거를 둔다. SDK 심벌 변경 영향은 별도 조사한다. **관행 제안** [1][3][6] | 옛 판본은 당시 이름, 현재 조회는 같은 동작과 새 이름을 보여 준다. [3] |
| 기능이 같은 동작이 다른 경로로 이동 | 동작 ID를 유지할 근거를 검토하고 옛 K를 종료해 새 K를 연다. HTTP 서비스까지 실제 이전할 때 메서드 보존 임시·영구 리디렉션은 각각 307·308이다. **관행 제안 / HTTP 의미는 확립** [1][2] | 이력 조회는 옛 위치를 보존한다. 레지스트리의 별칭 등록만으로 HTTP 리디렉션이 생기지 않는다. [2][3] |
| 옛 자원 이름이 두 동작으로 분할 | 자원 ID는 유지하고 두 하위 동작을 열거한다. 메서드가 없는 과거 시험은 ‘해결 필요’로 둔다. **관행 제안** [1][3][4] | 두 후보와 각 메서드를 보여 준다. 하나로 자동 전송하지 않는다. [1][4] |
| 동작 폐기 | 종료 판본·사유·후속 후보를 철회 표지(tombstone)에 보존한다. 재사용된 경로는 새 동작 ID를 받는다. **관행 제안** [2][3] | 현재 호출 불가와 과거 추적 가능을 구분한다. HTTP 410은 대상 자원 접근이 사라져 영구적일 가능성이 클 때의 상태다. 한 메서드만 폐기된 상황에 자원 전체의 410을 일반화하지 않는다. [2] |

## (e) 최소 검증기와 합격 조건

**관행 제안** · 한 판본에서 설계 동작, 명세 동작, 코드 라우트, 시험의 실제 요청을 각각 펼친다. 파일·함수명은 증거 위치로 둔다. 경로만 있는 옛 레코드는 자원 수준으로 보존하고 동작 단위 검증률의 분자에 넣지 않는다. [1][3][5]

| 검사 | 제안 판정 |
| --- | --- |
| 키 유일성과 누락 | K별 서로 다른 활성 설계 동작 수 n(K)에 대해 충돌 초과 건수 Σ max(0,n(K)−1)=0이어야 한다. 독립적으로 수집한 필수 코드 라우트에 대해 n(K)=0도 누락으로 센다. [1][3] |
| operationId와 생성 이름 | 선언된 operationId의 완전 일치 중복을 API 전체에서 거부한다. 생략 시 K로 연결한다. 생성기가 쓰는 이름 변환 후 중복은 별도 오류로 낸다. [1][5][6] |
| 별칭의 결정성 | 판본을 지정한 동작 별칭은 정확히 한 활성 목적지에 도달해야 한다. 순환·기간 중복·폐기 ID 재사용을 보고하고, 자원→여러 동작은 명시적인 포함 관계로 남긴다. [3][4] |
| 시험 범위 | 동작 검증률=요구된 검증을 통과하고 메서드까지 연결된 활성 필수 동작 수/전체 활성 필수 동작 수. 단위는 %, 분모가 0이면 미정이다. [1][3] |

**관행 제안 · 합성 인수 사례** · GET /jobs와 POST /jobs가 모두 필수이고 조회 시험만 통과했다면 기대 검증률은 1/2=50%다. 같은 조회 시험의 중복 실행은 분자를 늘리지 않는다. POST 생성과 상태 변화까지 검증하면 2/2가 된다. 두 동작에 동일한 operationId를 주면 문서 검사를 실패시키고, 옛 R-JOBS만 가진 기록은 자원으로 해석한다. [1][3][5]

## 출처

[1] OpenAPI Initiative, OpenAPI Specification 3.1.1, 2024 · <https://spec.openapis.org/oas/v3.1.1.html>

[2] R. Fielding 외, RFC 9110: HTTP Semantics, 2022 · <https://www.rfc-editor.org/rfc/rfc9110.html>

[3] OASIS Open Projects, OSLC Core Version 3.0 Part 1: Overview, 2021 · <https://docs.oasis-open-projects.org/oslc-op/core/v3.0/os/oslc-core.html>

[4] W3C, SKOS Simple Knowledge Organization System Reference, 2009 · <https://www.w3.org/TR/skos-reference/>

[5] Agno 프로젝트 이슈 #6885, _get_disabled_feature_router generates duplicate operationIds and pollutes OpenAPI schema, 2026 · <https://github.com/agno-agi/agno/issues/6885>

[6] FastAPI, Generating SDKs, 발행 연도 확인 못 함 · <https://fastapi.tiangolo.com/advanced/generate-clients/?h=generate>

## 우리 경우의 권고

| 권고 | 근거 출처 |
| --- | --- |
| 자원 ID 아래 동작을 두고 판본·메서드·템플릿으로 시험을 대조한다. | [1](https://spec.openapis.org/oas/v3.1.1.html) · [2](https://www.rfc-editor.org/rfc/rfc9110.html) · [3](https://docs.oasis-open-projects.org/oslc-op/core/v3.0/os/oslc-core.html) |
| 중복 operationId와 생성 심벌 충돌을 별도로 검사한다. | [1](https://spec.openapis.org/oas/v3.1.1.html) · [5](https://github.com/agno-agi/agno/issues/6885) · [6](https://fastapi.tiangolo.com/advanced/generate-clients/?h=generate) |
| 옛 이름의 일대다 분할과 같은 동작의 이름 변경을 구별한다. | [2](https://www.rfc-editor.org/rfc/rfc9110.html) · [3](https://docs.oasis-open-projects.org/oslc-op/core/v3.0/os/oslc-core.html) · [4](https://www.w3.org/TR/skos-reference/) |
