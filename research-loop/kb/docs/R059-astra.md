---
id: R059-astra
question_id: R059
domain: requirements-engineering
source: astra
title: 요구사항 커버리지 지표의 분모와 단계
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #29 — 어떤 단계에서 실제로 요구사항이 누락됐는지 분모와 경로가 명확한 커버리지로 표시한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R059 · 요구사항 커버리지 지표의 분모와 단계

- 조사: gpt-6.2-astra(high) · 2026-11-29 15:19 KST
- 질문 문서: queue/R059-scout-requirements-agents-29.md

## 요약

설계 할당, 구현 대응, 수용시험 명세, 실행으로 확인한 검증은 각각 다른 질문이다. 기준선을 고정한 뒤 네 값의 분자·분모와 누락 요구 ID를 따로 표시한다.[1][2][3]
실행 증거는 현재 빌드에서 필수 사례를 실제로 판별한 결과여야 한다. 시험 문서나 파일 링크의 존재만으로는 이 값을 올릴 수 없다.[2][3][4]
아래 수식·그래프 질의·예제 데이터는 공개 추적성 연구를 우리 판에 적용한 제안이다.[1][2][3]

### (a) 분모와 측정식

**관행을 응용한 정의.** 기준선 B는 승인 요구 리비전과 대상 빌드·구성·평가 시각의 불변 묶음이다. 원자 요구(atomic requirement)는 한 가지 의무를 독립적으로 판정할 수 있는 정본 ID다. 중복 별칭은 합치고 부모 요약·초안·대체된 버전은 집계에서 제외한다. 부모가 독자 의무도 가지면 이를 별도 원자 요구로 승격한 뒤 센다.[1][3]

단계 s의 모집단 Rₛ는 B의 승인 원자 요구 중 s가 적용되는 것으로 판정한 집합이다. 적용 여부 미상 Uₛ와 사유·승인자가 있는 해당 없음 Nₛ는 별도 집합이다. 적용은 확정됐으나 증거가 미상인 요구는 Rₛ에 남고 충족 분자는 올리지 않는다. Rₛ가 비면 백분율은 미정이다.[2][3]

| 측정값 | 정확한 로컬 정의 |
|---|---|
| 완전 충족률 | 요구 r의 단계별 필수 의무 집합 Oₛ(r)을 증거 조사 전에 고정한다. 올바른 경로와 증거로 충족한 부분집합을 Hₛ(r)라 두면, O가 비지 않고 H=O인 요구의 수 / ∣Rₛ∣이다. O 미정·빈 목록은 미상으로 남긴다.[2][3] |
| 부분 충족률 | qₛ(r)=∣Hₛ(r)∣/∣Oₛ(r)∣. 대시보드의 보수적 평균은 Σqₛ/∣Rₛ∣이며 미상 요구 기여를 0으로 둔 하한이라고 표시한다. 정상과 예외 두 의무 중 정상만 입증하면 해당 요구의 q는 1/2, 완전 충족 기여는 0이다.[2][3][4] |
| 위험 가중 충족률 | 검토 전 정한 양의 가중치 wᵣ에 대해 Σwᵣ·I(완전 충족)/Σwᵣ, 합의 범위는 Rₛ다. I는 조건이 참일 때 1이다. 부분 가중치는 I를 qₛ로 바꾼 값이다. 가중치 미정이 있으면 가중 집계를 보류한다.[2][3] |
| 고아 산출물(orphan artifact) | 해당 단계에서 요구로 역추적해야 하는 산출물 정본 집합 Aₛ 중 유효한 상위 요구·승인된 파생 근거가 전혀 없는 수 / ∣Aₛ∣. 인프라 등 면제는 사유와 별도 건수로 나타낸다.[1][2][3] |
| 양방향 완전성 | 정방향 F=요구된 하위 대응이 전부 확인된 요구 수/∣Rₛ∣, 역방향 V=필수 상위 대응이 전부 확인된 산출물 수/∣Aₛ∣. 둘 중 하나라도 비면 해당 비율은 미정이다. F와 V를 쌍으로 제시해 양쪽의 공백을 보존한다.[2][3] |

### (b) 기관 지침과 실측값의 차이

**확립·문서 범위.** NASA 핸드북의 배정 주소 SWE-047은 공급자가 추적 데이터를 전자 형태로 제공해 프로젝트가 검토할 수 있게 하는 항목이다. SWE-072는 시험 절차와 요구 간 양방향 추적을 다룬다. 앞 문서의 가용성과 뒤 문서의 대응성은 서로 다른 조건이다.[1][2]

**확립·한 산업 사례.** Lormans 등(2008)의 TMS 참조행렬에서 시험 범주로 연결된 요구는 85%, 개별 시험 사례로 연결된 요구는 79%였다. 복원된 연결로 계산하면 각각 83%, 74%였다. 이는 연결 복원의 오차까지 포함하며 시험 실행 성공률을 뜻하지 않는다.[3]

**확립·연구 범위.** Inozemtseva·Holmes(2014)는 Java 시스템 5개의 시험 묶음 31,000개에서 시험 개수를 통제하면 코드 커버리지와 변이 검출 효과의 상관이 낮거나 중간이라고 보고했다. TestSuiteBench 사전공개본(2026)의 대상은 오픈소스 응용 165개다. 생성 시험의 88%가 기준 구현에서 통과했지만 보고한 변이 점수는 60% 미만이었다. 변이 점수는 시험이 의도된 동작 변화가 들어간 구현을 얼마나 가려내는지 보는 별도 지표다.[4][5]

### (c) 같은 그래프에서 서로 다른 네 질의

**제안 질의 규약.** 유형과 정본 ID·리비전이 기준선 그래프에서 해소되고, 관계 의미가 검토된 간선만 VALID로 둔다. 이름 검색으로 발견한 후보나 단순 relatedTo는 미검토 목록으로 보낸다. 아래 식의 EXISTS는 의무 o마다 적합한 경로 하나 이상이 있다는 뜻이다. 경로가 여러 개여도 o는 한 번 센다.[1][2][3]

| 단계 s | 의무 o의 충족 조건 |
|---|---|
| D · 설계 할당 | EXISTS r →allocatedTo→ 설계조각 d. d가 유효 리비전이며 할당 범위에 o와 책임 컴포넌트가 명시돼야 한다.[3] |
| I · 구현 대응 | EXISTS r →allocatedTo→ d →realizedBy→ 구현 단위 c. c가 대상 빌드에 포함되고 검토된 대응이 o를 지칭한다. 실행 전에도 구현 대응만 기록할 수 있다.[1][3] |
| T · 수용시험 명세 | EXISTS 사례 t →specifiesTestFor→ (r,o). 전제·입력·기대 관찰값·판정 조건을 갖춘 현재 사례여야 한다. 파일 이름이나 공통 설치 절차만 가리키는 경로는 제외한다.[2][3] |
| V · 입증된 검증 | T를 만족하는 t에 대해 실행 e →executes→ t이고 e가 대상 빌드·구성·요구 리비전을 참조한다. 실제 관찰값이 기대와 일치하고 필요한 모든 사례의 유효 최신 실행이 통과해야 한다. 동등 조건의 상충 결과가 미해결이면 보류한다.[2][3][4] |

자료 수집이 끝난 그래프에 필수 경로가 없으면 미충족, 자료원이 누락됐으면 증거 미상, 실행이 실패하면 실패로 구분한다. 적용 여부 미상이 모두 적용된다고 볼 때도 함께 보려면 완전 충족 하한을 완전 충족 수/(∣Rₛ∣+∣Uₛ∣)로 추가 표시한다. 이 값은 적용 범위에 대한 민감도 분석이다.[2][3]

### (d) 지표가 속는 경우

동일 요구 복제는 별칭 병합표로, 다수의 사소한 링크는 의무 ID별 DISTINCT 집계로 막는다. 각 의무 목록은 시험 결과를 보기 전에 고정한다. 사후에 실패 분기를 삭제하면 기준선 변경으로 기록하고 이전 수치도 보존한다.[2][3]
실패해야 하는 예외에서 부작용이 없어야 한다면 “오류 응답 반환”과 “상태 불변”을 관찰해야 한다. 오류 코드만 보는 시험은 해당 의무의 부분 검증이다. 시험 자체의 판별력은 오답 구현·변이·경계 입력 표본으로 별도 감사한다. 보편적으로 적정한 커버리지 목표 백분율은 이 자료에서 찾지 못함.[2][4][5]

### (e) 대시보드의 예제 입력과 기대 출력

아래는 질의 회귀검사용 **합성 자료**다. 동일 기준선에서 D/I/T/V 모두 적용인 R1·R2·R3의 위험 가중치를 각각 1·3·2로 정하고, R4는 적용 미상, R5는 사유가 승인된 비적용으로 둔다. R1a는 R1의 별칭이다. 표의 분수는 충족 의무 수/필수 의무 수다.[2][3]

| ID | D | I | T | V | 기대 판정의 이유 |
|---|---:|---:|---:|---:|---|
| R1 | 1/1 | 1/1 | 1/1 | 1/1 | 현 빌드에 결과가 있다. 별칭과 반복 링크를 더해도 각 분자는 그대로다.[2][3] |
| R2 | 2/2 | 2/2 | 2/2 | 1/2 | 정상·거부 분기 모두 명세했다. 거부 분기 합격은 이전 빌드 결과만 있어 현재 검증에서 빠진다.[2][3] |
| R3 | 1/1 | 0/1 | 0/1 | 0/1 | 설계만 할당됐다. 비슷한 이름의 시험은 다른 요구 ID다.[2][3] |
| R4·R5 | — | — | — | — | 기본 분모에서 각각 U=1, N/A=1로 따로 표시한다.[2][3] |

기대 결과는 **완전 충족 D=3/3, I=2/3, T=2/3, V=1/3**이다. V의 부분 평균은 (1+1/2+0)/3=1/2, 위험 가중 완전 충족은 1/6, 위험 가중 부분 충족은 (1+3/2)/6=5/12이다. V의 적용 미상 포함 하한은 1/4이다.[2][3]
시험 명세 산출물 집합을 R1용 한 개, R2용 두 개, 유효한 상위 연결이 없는 한 개로 고정하면 T 단계 고아율은 1/4, 양방향 값은 (2/3, 3/4)이다. 화면에서 각 분자를 누르면 증거 경로, 분모를 누르면 미충족·부분·미상·면제 ID와 사유가 보이도록 한다.[1][2][3]

## 출처

[1] NASA · Software Engineering Handbook, SWE-047 — Traceability Data · 열람 판본의 게시연도 확인 못 함 · <https://swehb.nasa.gov/pages/viewpage.action?pageId=16456171>

[2] NASA · Software Engineering Handbook, SWE-072 — Bidirectional Traceability Between Software Test Procedures and Software Requirements · 열람 판본의 게시연도 확인 못 함 · <https://swehb.nasa.gov/spaces/7150/pages/16449898/SWE-072%2B-%2BBidirectional%2BTraceability%2BBetween%2BSoftware%2BTest%2BProcedures%2Band%2BSoftware%2BRequirements>

[3] Marco Lormans·Arie van Deursen·Hans-Gerhard Gross · An industrial case study in reconstructing requirements views · 2008 · <https://link.springer.com/article/10.1007/s10664-008-9078-4>

[4] Kazuki Egashira 등 · TestSuiteBench: Coding Agents Struggle to Generate Strong Test Suites from Specifications · 2026, 사전공개본 · <https://arxiv.org/abs/2610.13065>

[5] Laura Inozemtseva·Reid Holmes · Coverage Is Not Strongly Correlated with Test Suite Effectiveness · 2014 · <https://cs.uwaterloo.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 정본 요구와 적용 여부를 먼저 동결하고 단계별 분자를 분리한다. | [1](https://swehb.nasa.gov/pages/viewpage.action?pageId=16456171) · [2](https://swehb.nasa.gov/spaces/7150/pages/16449898/SWE-072%2B-%2BBidirectional%2BTraceability%2BBetween%2BSoftware%2BTest%2BProcedures%2Band%2BSoftware%2BRequirements) · [3](https://link.springer.com/article/10.1007/s10664-008-9078-4) |
| 검증은 현재 실행의 관찰값·예외 분기까지 대조한다. | [2](https://swehb.nasa.gov/spaces/7150/pages/16449898/SWE-072%2B-%2BBidirectional%2BTraceability%2BBetween%2BSoftware%2BTest%2BProcedures%2Band%2BSoftware%2BRequirements) · [3](https://link.springer.com/article/10.1007/s10664-008-9078-4) · [4](https://arxiv.org/abs/2610.13065) |
| 고아율과 반례 검출력을 커버리지 옆에 둔다. | [2](https://swehb.nasa.gov/spaces/7150/pages/16449898/SWE-072%2B-%2BBidirectional%2BTraceability%2BBetween%2BSoftware%2BTest%2BProcedures%2Band%2BSoftware%2BRequirements) · [3](https://link.springer.com/article/10.1007/s10664-008-9078-4) · [4](https://arxiv.org/abs/2610.13065) · [5](https://cs.uwaterloo.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf) |
