---
id: F101-webgpt-practice
question_id: F101
domain: factory-sim
source: webgpt-practice
title: 유사 공정 파형의 정렬과 패턴 구별
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 상태별 패턴 분화 단계
---
# F101 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F101 — 반복 공정 패턴과 신규 운전 패턴의 구별: 현장 실무·표준·벤더 근거

- 조사일: 2026-11-29.
- 적용 대상: TAKT 반도체 공장 시뮬레이터, AMS의 운전 상태 확인 → 정보 구간 추정 → 패턴 구별 → 정보 구간 재검사 → 대표 센서 및 원인 순위.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F101/webgpt.md (master의 blob efabad9f7f2223416221a5a0688a23b7ccce1212를 GitHub 플러그인으로 열람). 이미 조사한 DTW/motif 발견, 군집, 보정 및 학술 비교를 재조사하지 않고, 장비 데이터 계약·실제 공정 모니터링·상용 제품의 정렬 방식·산업 시험 데이터에 집중했다.
- 근거 표시: **표준** = 공식 표준 공개 범위에서 확인; **벤더 기능** = 공식 제품 문서에서 확인; **사례** = 공급사 또는 개발기관이 보고한 특정 사례(독립 검증 아님); **정의/계산** = 수학적 정의 또는 명시한 수치로부터의 계산; **제안** = TAKT용 설계·검증 조건; **not found** = 이번 조사에서 확인하지 못함. 표준 원문 전체를 구매하지 않았고, 공개 초록만으로 확인할 수 없는 규범적 세부사항은 추정하지 않는다.

## 0. 결론: 공정 진행도를 먼저 계측하고, 파형의 동등성과 물리 이상을 분리한다

**현장 실무에서 가장 강한 근거는 새로운 모양 거리 알고리즘이 아니라, 무엇과 무엇을 같은 운전으로 비교할 것인지 명시하는 장비 데이터 구조와 진행도 계측에 있다.** SEMI E157은 모듈의 레시피 단계 시작·종료와 추적/요약 데이터의 연결을 다룬다. 배치 제어의 IEC 61512 및 ISA-88은 절차와 장비의 관계를 명시하는 토대를 제공한다. 상용 SIMCA-online은 단계 내부의 물리적 진행도(maturity)를 시간 대신 사용할 수 있게 하고, Seeq는 사건 구간의 상대 시간 비교와 파형 모양·크기·레벨 비교를 분리한다. 각각의 근거: https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://webstore.iec.ch/en/publication/75287 ; https://www.isa.org/standards-and-publications/isa-standards/isa-88-standards ; https://www.sartorius.com/download/545250/technical-guide-simca-online-en-b-00040-sartorius-pdf-data.pdf ; https://support.seeq.com/R65/cloud/capsule-time ; https://support.seeq.com/R58/cloud/profile-search .

따라서 AMS에 다음 우선순위를 제안한다.

1. 설비·제품·레시피 버전·단계·상태가 확인된 발생을 우선 비교하고, 다르면 먼저 맥락 전이로 판정한다. 알려진 승인된 레시피 변경은 미등록 고장과 구별한다.
2. 실제 단계 시작과 센서 시각을 동기화한다. 물리적 진행도 센서가 있고 유효하다면 이를 사용한다. 진행도 없이 단순 시간 정규화 또는 제한 DTW를 쓰는 것은 별도 팔이다.
3. 원 단위의 센서 수준, 적분량, 단계 지속시간, 단계 순서, 품질 검사 결과를 별도로 보존한다. 정렬이 잘 되었다는 이유로 물리적 이상을 정상으로 바꾸지 않는다.
4. 진행도 자체가 고장에 오염되거나 사용할 수 없으면 보류/대체 경로로 간다. 새로운 기준 파형을 즉시 승인하지 않는다.
5. 지금 켜진 AMS를 대조군으로 봉인하고, 시간 교란이 있는 동일 공정과 실제 신규 공정 및 물리 고장을 분리한 홀드아웃으로 승인한다.

이것은 현장 문서들을 근거로 구성한 **제안**이다. SEMI·IEC·ISO가 이 특정 분류 규칙, DTW 밴드 또는 AMS 성능 목표치를 규정한다는 주장은 아니다. 상용 벤더도 동일 공정인지의 보편적 임계값을 공개하지 않는다(not found). 반도체 전 공정에 통용되는 반복 판정 정확도, false split 허용률, 신규 모드 누락 허용률 역시 not found.

기존 일반 보고서의 합성 실험은 시간 왜곡이 큰 정상 반복 20개 모두를 거절했다. 이 보고서에서는 별도의 물리적 진행도 기반 시험을 직접 실행했다. 진행도가 정확히 관측된 합성 조건에서는 해당 유형의 거절을 없앴지만, **진행도 센서가 잘못된 조건에서는 정상 20/20을 거절했다**. 따라서 진행도 신호의 독립 검증이 새 선결 조건이다. 이는 산업 정확도를 추정한 것이 아닌 아래 §6의 자체 반증 시험이다.

## 1. 질문 (a): 관측 단위·판정 대상·판정 당시 정보

### 1.1 TAKT의 적용 범위와 원인-조치 퍼널

내부 자료(사용자 제공 맥락 및 2026-11-28 작성 01-FACTORY-SIM-BRIEF.md, L5–32, 공개 URL not found)의 수치는 잠정값이다. 12단계는 세정, 레지스트 도포, DUV 노광, 현상, 플라즈마 식각, 식각 후 계측, 다이싱, 다이 어태치, 와이어 본딩, 몰딩, 최종 전기 검사, 마킹·포장이다. 운전 상태를 구별한 다음 정보 구간 추정, 패턴 구별, 정보 구간 재검사, PCA, 순위, 피시본, 확률 나무 및 레버 단계로 이어진다.

| 내부 지표 | 수치 | 해석 |
|---|---:|---|
| 고장 고정 관측 시점/채점 사건 | 62 / 81 | 서로 다른 단위 |
| 검출 | 59/65 | 검출 가능 사건 기준 |
| 정확 설비 | 14/71 | 복수 허용 42/71 |
| 정확 원인 | 8/71 | 원인 채점 분모 |
| 레버 연결 | 7/71 | 레버 채점 분모 |
| 실제 해결 | 0/81 | 해결의 경제적 조건 포함 |
| 최상위 의심 설비 정답 | 16/92 | 내부 순위 측정 |
| 진짜 설비 직접 정비 성공 | 5/5 | 직접 정비 사례에서 물리 제거 |
| 후보 평가 시간 | 약 79초/후보 | 결정 예산 120초, 통상 1개 후보 |

출처: 사용자 제공 내부 잠정값; 공개 원장 URL not found. 각 분모가 다르므로 이 값을 한 조건부 확률 사슬처럼 곱하지 않는다. F101의 패턴 구별이 현재 병목의 얼마를 설명하는지 not found. 특히 이미 정비 승인된 소모품, 짧고 저절로 끝나는 사람·사건·차량, 실제 레버 부족, 경제적 조건은 패턴 구별만 바꿔서는 해결되지 않는다. 아래의 목표는 관측/기준 파형 비교 오류를 줄이는 것이며 고장 해결률 개선은 별도 시험이다.

### 1.2 표준이 제공하는 관측 계약

| 문헌·기관·판 | 공개 범위에서 확인한 사항 | F101에 주는 의미(제안) |
|---|---|---|
| SEMI E157-1125, Specification for Module Process Tracking | 모듈 단위의 레시피 단계 및 시작·종료와 추적/요약 데이터의 연결. 단일 챔버만이 아니라 연속 흐름 및 기판이 시차를 두고 처리되는 장비도 범위에 포함. https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking | 웨이퍼/기판, job, 모듈, 레시피 단계 구분을 원시 이벤트에 남긴다. |
| SEMI E134, Data Collection Management | 데이터 수집 계획과 이벤트, 예외, 추적 데이터의 수집 관리. https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management | 상태별 수집 계획 ID, 주기, 발생 이벤트, 수집 실패를 기록한다. |
| SEMI E164-0414 (재승인 0721), EDA Common Metadata | EDA 공통 메타데이터의 모델링을 다루며 E120, E125, E148, E157 등과 관계. https://store-us.semi.org/products/e16400-semi-e164-specification-for-eda-common-metadata | 장비 교체·버전 변경에도 같은 의미의 센서와 이벤트인지 검증한다. E148의 구체 시계 동기화 성능 한계는 not found. |
| SEMI E151, Guide for Understanding Data Quality | 데이터 품질 이해를 위한 용어 및 안내. https://store-us.semi.org/products/e15100-semi-e151-guide-for-understanding-data-quality | 결측, 시각 품질, 단위, 센서 상태를 데이터와 함께 전송한다. |
| SEMI E160-1211 (재승인 0824), Communication of Data Quality | 장비 데이터 품질 지표의 전달에 관한 명세. https://store-us.semi.org/products/e16000-semi-e160-specification-for-communication-of-data-quality | 관측값 없음과 실제 0을 구별한다. 데이터 품질 실패를 새 패턴으로 등록하지 않는다. |
| IEC 61512-1:2026, Batch control — Part 1: Models and terminology, 제2판(2026-02-20 발행) | 배치 제어 모델과 용어, 레시피 절차와 장비 절차의 분리. https://webstore.iec.ch/en/publication/75287 | 공정 의미와 장비별 실행 시각을 분리한다. |
| ISA-88, ANSI/ISA-88.00.01-2010, Part 2(2001), Part 4(2006), ISA-TR88.00.02-2022 | 배치 모델·용어, 데이터 구조, 생산 기록 및 기계/유닛 상태 구현 관련 문서 목록. https://www.isa.org/standards-and-publications/isa-standards/isa-88-standards | 절차 계층, 생산 기록과 상태 전이의 연결. 반도체 장비별로 매핑은 별도 설계한다. |

관련 SEMI 표준 목록: https://www.semi.org/en/products-services/standards/information_and_control . E157의 구현 사례 설명은 Cimetrix의 공식 벤더 페이지에서도 확인된다. 조건에 따른 모듈 단위 추적 데이터 수집을 설명하며, Recipe ID, 모듈 및 job/기판 등 맥락을 함께 모델링하는 예가 있다. 출처: https://www.cimetrix.com/SEMI-E157-Standard . 이 사례의 필드 명세를 현재 판 E157의 모든 장비에 적용되는 필수 필드로 간주하지 않는다.

이 표준들은 센서가 정확히 같은 시각에 반복되어야 한다고 요구하는 근거가 아니다. 오히려 **공정 의미가 같은 자료를 찾기 위한 데이터 계약**에 가깝다는 것이 본 보고서의 해석이다. VDA, VDI, ASTM, SAE에서 본 질문의 반복/신규 패턴을 정의하고 수치 판정 임계값을 직접 제공하는 표준: not found. 관련 표준 전부의 부재를 주장하는 것은 아니다.

### 1.3 구별해야 할 실무 단위

아래 단위는 SEMI E157 및 IEC 61512/ISA-88의 모델에 근거하여 TAKT용으로 설계한 것이다. 출처: https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://webstore.iec.ch/en/publication/75287 ; https://www.isa.org/standards-and-publications/isa-standards/isa-88-standards .

| 구분 | AMS 관측 단위 제안 | 비교 전에 확인할 것 |
|---|---|---|
| 세정·도포·현상·식각 | 기판/모듈/레시피 버전/단계 발생 | 단계 순서, 약액/가스, 압력·온도·시간과 설정 |
| DUV·계측·최종 검사 | 노광/계측/시험 프로그램과 실제 실행 건 | 프로그램 버전, 제품·계측 조건 및 판정 결과의 가용 시각 |
| 다이싱·다이 어태치·와이어 본딩 | 장비 동작 또는 생산 사이클 | 장비 축 위치/이송 상태, 승인 속도, 공구·재료 ID |
| 몰딩 | 금형 또는 장비 사이클, 공정 단계 | 온도, 압력, 유지 시간, 제품/금형 조건 |
| 마킹·포장 | job/동작/작업 단위 | 장비 상태와 제품/작업 지시 |
| idle/off/ramp-up, 인적·운송 사건 | 상태 구간 또는 사건 | 상태 의미, 사건 유형, 시작·종료의 확인 여부 |

각 단계가 위 센서를 현재 제공한다는 사실은 not found. 실제로 있는 신호를 먼저 조사해야 한다. 연속 공정을 모두 임의의 고정 길이 창으로 잘라 배치처럼 취급하지 않고 상태/작업 이벤트 단위로 구간을 얻는다. 한 기판이 아니라 장비가 전체 관측 단위인 경우 해당 ID를 따로 저장한다. 하나의 장비에서 여러 기판 처리가 중첩되면 센서 채널과 기판의 매핑 가능성을 명시한다.

**결정 대상의 제안:** 동일 맥락의 알려진 패턴 유형에 대한 동등성 여부와 관측 신호의 물리 허용 조건 충족 여부를 서로 다른 출력으로 둔다.

| 출력 | 의미 |
|---|---|
| known-repeat | 승인된 맥락, 유효한 진행도/정렬, 허용 범위 내 형상과 물리 조건 |
| known-shape/abnormal | 알려진 형상에 가까우나 레벨·지속시간·단계 순서 등 물리 조건 위반 |
| unmatched | 기존 기준에 적합하지 않음. 신규 정상 모드·실제 고장·오계측 후보를 모두 포함 |
| approved-new-mode | 제품/레시피/운전 변경의 근거와 별도 승인 후 기준 라이브러리에 등록 |
| pending/invalid | 단계 진행 중, 관측 부족, 시각/센서 품질 실패, 충돌한 맥락 |

unmatched는 고장 확정이 아니다. known-repeat도 공정 품질이 확정적으로 양호하다는 뜻은 아니다. 공정 품질은 물리 검사와 후속 계측에서 판단한다. 상용 사례에서 형상·레벨·시간 조건을 별도 비교하는 근거: https://support.seeq.com/R58/cloud/profile-search ; https://www.sartorius.com/download/544940/8/simca-15-user-guide-en-b-00076-sartorius-data.pdf . 출력 상태표 자체는 제안이다.

### 1.4 당시 정보만 사용한다

판정 시각 t(초)에 대한 정보 집합을 다음처럼 구현할 것을 제안한다.

$$
\mathcal I(t)=\{(x_i,u_i,e_i,c_i,q_i,t_i,a_i): a_i\le t,\ t_i\le t\}\cup L^{(v)}_{<t}.
$$

x_i: 원 단위 센서 벡터, u_i: 설정·명령, e_i: 단계 시작·종료와 장비 이벤트, c_i: 맥락 ID, q_i: 데이터 품질/결측 표지, t_i: 장비가 기록한 사건 시각(초), a_i: 분석 서비스가 실제 수신한 시각(초), L: 판정 전에 승인한 버전 v의 기준 라이브러리. 원천 시계 오차와 수신 지연을 기록한다. 이 정보 계약은 SEMI E134/E151/E160/E164에 근거한 구현 제안이다(위 표의 공식 URL).

- 실행 중에는 현재 단계 및 실제로 확인된 진행도만 쓴다. 미래 종료 시각, 미래 측정 결과, 고장 주입 ID 및 미래 what-if 결과는 입력 금지.
- 완료 후에는 종료 시각·전 단계 지속시간 등을 쓸 수 있지만 온라인 성능과 섞지 않는다.
- 진행도 센서가 독립적으로 실제 장비에서 읽히는지, 상태 판정이 이미 다음 공정 값을 누출하고 있지 않은지 확인한다.
- 센서 단위, 표본 주기, 시각의 신뢰도, 설비·레시피 기준의 변경 이력을 버전 고정한다.

온라인에서 진행도 및 실행 간격을 다루는 실제 상용 문서: Sartorius, 2024-09-05, SIMCA-online Technical Guide, §4.1.6 p.17, https://www.sartorius.com/download/545250/technical-guide-simca-online-en-b-00040-sartorius-pdf-data.pdf . 위 정보 집합의 식은 해당 벤더의 구현 수식이 아니라 본 보고서의 평가용 정의다.

## 2. 질문 (b): 현장에서 쓰이는 위상·지속시간·진폭 처리

### 2.1 사건 기반 정렬 — 시계 시각이 아닌 공정의 시작

**벤더 기능.** Seeq Capsule Time은 시작 시각이 다른 사건 구간들을 상대 시간 좌표에서 겹쳐 비교할 수 있게 한다. 제품의 Reference Profile 기능은 선택한 참조 구간들에서 진행 위치별 기준 프로파일을 생성한다. 별도 Profile Search는 비교 대상 프로파일을 선택하고 유사도 설정 및 크기/레벨 제약을 지정할 수 있다. 출처: https://support.seeq.com/R65/cloud/capsule-time ; https://support.seeq.com/latest/cloud/reference-profile ; https://support.seeq.com/R58/cloud/profile-search .

공정 p의 실제 시작 시각을 a_{bp}, 종료 시각을 b_{bp}, 원시 시각을 t라 할 때:

$$
s_{bp}(t)=t-a_{bp},\qquad T_{bp}=b_{bp}-a_{bp}.
$$

s, T의 단위는 초. 배치 b에서 단계 p가 시작된 시각을 0으로 옮기면, 시작만 늦어진 두 관측을 직접 비교할 수 있다. 완료된 단계에만 다음의 선형 진행 위치를 사용할 수 있다.

$$
u_{bp}(t)=\frac{t-a_{bp}}{T_{bp}},\quad 0\le u_{bp}\le1.
$$

u는 무차원, T>0. 단순 선형 보간은 시작과 전체 길이의 차이를 흡수하지만 단계 내부의 비선형 속도 변동까지 해결하지 않는다(식의 귀결). T를 원래 초 단위로 따로 저장한다. 실행 중에는 실제 종료 b를 아직 알 수 없으므로 위 식을 실제 관측값이라고 사용할 수 없다.

Seeq Reference Profile 문서에는 참조 생산 구간을 사람이 선택하고, 서로 같은 길이의 구간을 만들며, 예로 첫 12시간 및 5분 격자를 쓰는 절차가 있다. 이 값들은 제품 예시이며 반도체 장비의 주기나 기준 표본 수가 아니다. 출처: https://support.seeq.com/latest/cloud/reference-profile . Capsule Time의 비교 사례에 최근 5–10 배치가 제시되지만 통계적 충분성에 대한 권고로 해석하지 않는다. 출처: https://support.seeq.com/R65/cloud/capsule-time .

**실무상 우선순위:** 실제 시작 이벤트를 사용할 수 있는데 먼저 무제한 파형 최적 정렬을 적용할 이유는 부족하다. 시작 이벤트 자체를 얻을 수 없는 구간에만 별도 구간 검출과 신호 정렬을 평가한다. Seeq Value Search는 값 비교와 지속시간, 짧은 구간/간격의 처리 등을 설정할 수 있다. 출처: https://support.seeq.com/latest/cloud/value-search . 예시와 달리 TAKT의 짧은 사람·사건·차량 이벤트는 일괄 제거해서는 안 된다. 이는 프로젝트의 고장 종류를 고려한 제안이다.

### 2.2 물리적 진행도(maturity) — 단계 길이가 달라질 때

**벤더 기능 및 운영상 제한.** Sartorius, SIMCA-online Technical Guide(2024-09-05), §4.1.6 p.17은 단계의 maturity가 증가해야 하며, 물리적으로 의미 있는 진행 척도(예: 탱크 수위)를 사용할 수 있음을 설명한다. 모델 실행 간격과 maturity의 읽기 간격 관계에도 주의하도록 한다. 시간 변수 $Time을 사용하면 단계 시작의 기준과 실행/표본 간격이 맞아야 기대한 진행 속도가 된다. 출처: https://www.sartorius.com/download/545250/technical-guide-simca-online-en-b-00040-sartorius-pdf-data.pdf .

SIMCA 15 User Guide(2020-06-10), §7.2.9.8 p.118에서는 maturity가 매끄럽고 단조로운 것이 바람직하며, 시작점 이동과 완료 배치의 maturity 정규화에 대한 옵션을 구별한다. 서로 다른 끝점을 선형으로 맞추는 정규화는 제한적으로 사용하고 온라인 모니터링에는 권하지 않는다고 설명한다. 출처: https://www.sartorius.com/download/544940/8/simca-15-user-guide-en-b-00076-sartorius-data.pdf . 이 운영상 제약은 AMS가 미래 종료 시각을 사용하지 않아야 한다는 요구와 맞는다.

**정의/제안.** 승인된 단계에 물리량 g(t)가 있고 시작/목표 범위 g_0, g_1을 당시에 알고 있으며 g_1>g_0라고 하자.

$$
u_g(t)=\frac{g(t)-g_0}{g_1-g_0},\qquad
v_g(t)=\frac{dg}{dt}.
$$

g의 단위는 해당 물리량(예: m, rad, 처리 수량, 무차원 단계 진행 지표), u_g는 무차원, v_g는 g 단위/초. 양의 진행과 유효 범위를 검증해야 한다. 모델에 입력하는 센서는 같은 진행 격자 u_j에서 보간한다.

$$
\tilde x_{b,d}(u_j)=\operatorname{interp}\{(u_g(t_i),x_{b,i,d})\}(u_j).
$$

d는 센서, x와 보간값의 단위는 동일. 단조성 실패, 진행도 정지 구간, 리셋, 데이터 결측, 역행이 있으면 수치 보간으로 은폐하지 않는다. 양의 진행이 없으면 새로운 참조 위치에 도달하지 않은 것으로 처리한다. 동작이 본질적으로 왕복하는 경우에는 각 구간의 방향/단계를 별도로 정의해야 한다.

완료 데이터의 시작/종료 성질을 맞추는 일반적인 선형 변환을 벤더 설명에 대응하는 수식으로 쓰면:

$$
g_b'(t)=a_{\mathrm{med}}+
(b_{\mathrm{med}}-a_{\mathrm{med}})
\frac{g_b(t)-a_b}{b_b-a_b}.
$$

a_b, b_b는 완료 배치 b의 진행도 시작/종료 값, a_med, b_med는 참조 시작/종료 중앙값(동일 단위). b_b>a_b. 이것은 벤더 문서의 선형 맞춤을 설명하기 위한 수식이며 그 소프트웨어 내부 수치 구현을 확인한 것은 아니다. 종료를 이미 아는 완료 배치에서만 정당하다.

**핵심 위험:** 물리 진행도 센서가 같은 고장의 영향을 받으면 파형을 정상 위치로 잘못 정렬하거나 정상 배치를 비정상으로 분리할 수 있다. 따라서 단계 이벤트, 명령/실행 위치, 진행 센서가 독립적인지를 점검하고 두 신호의 불일치와 절대 시간도 피처로 남긴다. §6에서는 진행도 오염을 의도적으로 시험했다.

### 2.3 회전 장비 — 시간 대신 축 각도와 회전 차수

**벤더 기능.** NI의 가변 속도 진동 분석은 회전 속도 신호를 사용하여 각도 위치로 재표본화하고 차수 분석(order tracking)을 수행하는 접근을 설명한다. 출처: https://www.ni.com/en/shop/labview/vibration-analysis-and-signal-processing-in-labview.html ; https://www.ni.com/docs/ne-NP/bundle/diadem/page/genmaths/genmaths/calc_oa_resampling.htm (NI DIAdem 문서, 2024).

$$
f_{\mathrm{rot}}(t)=\frac{\mathrm{RPM}(t)}{60},\qquad
\theta(t)=\theta_0+2\pi\int_{t_0}^{t} f_{\mathrm{rot}}(s)\,ds,
\qquad
o=\frac{f_{\mathrm{vib}}}{f_{\mathrm{rot}}}.
$$

RPM: rev/min, f_rot와 f_vib: Hz, theta: rad, o: 무차원 회전 차수(rev당 진동 사이클). 예를 들어 4차 성분이면 축 회전이 60 Hz에서 50 Hz로 변할 때 주파수는 240 Hz에서 200 Hz로 변한다(식의 계산 예). 이것을 별개의 장비 패턴이라고 자동 분리할 필요는 없다. 각도 재표본화는 회전과 동기화된 진동 성분에 대한 비교이며, 고정 주파수 외란이나 모든 화학 공정 신호에 그대로 적용하면 안 된다. 본 보고서의 적용 제안은 다이싱 등에서 실제 속도/위치 신호가 관측되는 회전·기계 동작에 한정한다. TAKT에서 해당 회전축 계측 신호를 제공하는지 not found.

### 2.4 파형 기반 정렬 — 맥락·진행도 정보가 부족할 때

**벤더 기능.** MathWorks Signal Processing Toolbox는 alignsignals(시간 지연 추정), finddelay(지연), findsignal(고정 및 가변 길이 부분 매칭), dtw(시간 왜곡 거리)를 문서화한다. 출처: https://www.mathworks.com/help/signal/ref/alignsignals.html ; https://it.mathworks.com/help/signal/ref/finddelay.html ; https://www.mathworks.com/help/signal/ref/findsignal.html ; https://www.mathworks.com/help/signal/ref/dtw.html .

동일한 표본 간격 Δt(초/샘플)에서 지연을 샘플 k로 찾는 일반적인 정규화 상호상관의 설명식:

$$
\rho(k)=\frac{\sum_i x_i y_{i+k}}{\sqrt{\sum_i x_i^2\sum_i y_i^2}},\qquad
\hat k=\arg\max_{k\in K}|\rho(k)|.
$$

x,y는 센서 또는 고정 전처리된 신호, 합은 선택한 전체 신호 및 영 패딩 규약에 따라 계산, 분모 비영, K는 허용 지연 샘플 집합. rho는 무차원, 지연 크기는 |k|Δt 초. finddelay의 출력 부호는 함수 정의에 맞춰 확인하며 주기 신호에서 최대 상관이 여러 위치에 생길 수 있다. 반대 극성까지 동일하다고 판단해서는 안 되는 센서의 경우 양의 상관 및 물리적 극성 조건을 별도 설정한다. 위 식은 함수 사용 원리를 보여 주는 것이며 제품별 경계와 부호 처리까지 동일하다고 주장하지 않는다.

alignsignals 공식 예시는 표본 주기 50 Hz의 20초 신호에서 상승 시각이 13초와 5초로 다른 경우를 다룬다. 차이는 8초, 즉 400샘플(계산). 진폭과 잡음이 달라 단순 상관이 부적합한 경우 상승점 기반 정렬을 설명한다. 출처: https://www.mathworks.com/help/signal/ref/alignsignals.html . 실공정에서 명령 전이나 상승점이 명확하면 이런 특징 기반 정렬을 우선 시험할 근거다. 8초를 일반 장비 허용 지연으로 사용할 근거는 not found.

시간 왜곡이 필요한 경우 MathWorks dtw는 단조 증가하고 인접한 경로를 따라 두 신호의 점 간 비용을 최소화하며, maxsamp로 대각선 주변 검색 범위를 제한한다. 기본 유클리드 점 비용에 대응하는 대표 정의:

$$
c(i,j)=\sqrt{\sum_{d=1}^{D}(x_{i,d}-y_{j,d})^2},\qquad
C(i,j)=c(i,j)+\min\{C(i-1,j),C(i,j-1),C(i-1,j-1)\}.
$$

C(0,0)=0, 유효한 양의 인덱스에서 축 경계 비용은 무한대. x,y가 서로 다른 물리 단위의 다변량이면 고정 학습 척도로 먼저 표준화하여 c 및 C를 무차원으로 만든다. 경로가 전체 시퀀스 양 끝을 연결할 때 C(n,m)가 누적 비용이며, 경로당 비용/길이 정규화 여부에 따라 다른 점수라는 점을 기록한다. n,m은 샘플 수, D는 센서 수. 밴드 w는 샘플 단위이며 특정 maxsamp 구현은 제품 설명 참조. 출처: https://www.mathworks.com/help/signal/ref/dtw.html . 공정 단계 교차 허용 여부, 가중치, 밴드, 길이 정규화 등은 AMS의 결정 사항이지 벤더의 공정 적합성 보장은 아니다.

MathWorks findsignal은 고정 길이 비교와 DTW 등 가변 길이 비교, 선택적 정규화 및 최대 거리 설정을 제공한다. 기본 최대 거리 무한대, 기본 최대 반환 구간 1은 함수 설정일 뿐 공정 판단 기준이 아니다. 출처: https://www.mathworks.com/help/signal/ref/findsignal.html . 예제에서 동일한 필기 신호가 다른 높이/속도로 나타나는 경우 중심화와 DTW로 찾는 시연도 확인할 수 있다. 출처: https://www.mathworks.com/help/signal/ug/finding-a-signal-in-data.html . 실제 제조 데이터나 독립 검증 성능이 아니다.

### 2.5 크기·레벨·형상의 분리: 벤더 UI도 하나의 유사도에 모든 의미를 넣지 않는다

Seeq Profile Search는 파형 유사도와 더불어 비슷한 크기(require similar size) 및 레벨(require similar level)을 요구할 수 있다. 문서의 예는 0–25 kW와 0–50 kW의 범위 차이 및 낮은 신호와 큰 수준 이동의 경우다. 출처: https://support.seeq.com/R58/cloud/profile-search . 내부 점수의 정확한 산식, 센서별 검증된 공통 임계값은 not found. 0–100% 유사도 표기를 고장 확률이나 신뢰수준으로 읽지 않는다.

JMP의 Peter Hersh, Preparing Functional Data for Analysis(공식 기술 안내, 발행 연도 not found)는 함수형 데이터 정렬과 정규화에 의해 위치와 레벨 정보가 달라질 수 있음을 설명한다. 해당 정보가 중요하면 제거하지 않는 것이 적절하다. 출처: https://www.jmp.com/en/analytics-in-practice/functional-data-analysis/preparing-functional-data-for-analysis .

AMS에서 별도로 보존할 수치의 **정의/제안**:

$$
\mu_{bd}=\frac{1}{n_b}\sum_{i=1}^{n_b}x_{bid},\quad
s_{bd}=\sqrt{\frac{1}{n_b}\sum_{i=1}^{n_b}(x_{bid}-\mu_{bd})^2},\quad
z_{bid}=\frac{x_{bid}-\mu_{bd}}{s_{bd}}.
$$

x, mu, s의 단위는 원 센서 단위, n_b는 샘플 수, z는 무차원, s>0. x'=a x+b, a>0인 선형 변환에서는 z(x')=z(x)가 된다(대수적 귀결). 따라서 레벨/이득 자체가 고장이면 정규화만으로 누락할 수 있다. 공정 절대 레벨이 중요한 경우에는 학습 참조의 고정 평균/척도 및 원 단위 값으로 비교한다.

$$
P_{bd}=\max_i x_{bid},\quad
A_{bd}=\sum_{i=1}^{n_b-1}\frac{x_{bid}+x_{b,i+1,d}}{2}(t_{i+1}-t_i),\quad
T_{bp}=b_{bp}-a_{bp}.
$$

P는 센서 단위, A는 센서 단위×초(등간격일 필요 없는 사다리꼴 적분), T는 초. 유량을 적분할 경우 단위를 먼저 통일한다(예: L/s×s=L). 전력을 kW로 적분하여 kWh가 필요하면 초 적분값을 3600으로 나눈다. 이는 계산 정의다. P, A, T가 실제 어떤 제품의 품질 조건인지와 허용값은 레시피/장비별 검증 필요(not found).

형상 거리 S와 별개로 물리 조건에 대한 통과 여부 G, 계측 품질 Q를 둔다.

$$
G_b=\mathbf1\{L_j\le h_j(x_b,T_b,u_b)\le U_j\ \forall j;\ \text{허용 단계 순서}\},\quad
R_b=\mathbf1\{\text{맥락 일치},\ S_b\le \tau,\ G_b=1,\ Q_b=1\}.
$$

h_j는 실제 센서 레벨·적분·단계 시간·설정과 실측 차이 등 정의된 피처, L_j/U_j는 같은 단위의 승인 공정 기준, tau는 해당 점수의 보정 기준. R=1은 기존 승인 기준에 대한 반복 수용이지 인과적 고장 배제 증명은 아니다. 이 수식은 본 보고서의 설계다. 벤더 기능 근거: https://support.seeq.com/R58/cloud/profile-search ; https://www.mathworks.com/help/signal/ref/findsignal.html ; https://www.jmp.com/en/analytics-in-practice/functional-data-analysis/preparing-functional-data-for-analysis .

### 2.6 SPC와 반복 패턴 판단은 다른 층이다

**표준/확립된 정의.** ISO 7870-2:2023은 Shewhart 관리도를, ISO/TR 11462-3:2020은 SPC 절차를 검증하는 참조 데이터 및 결과를 다룬다. ISO 22514-2:2026은 시간에 따라 변하는 공정의 연속 품질 특성에 대한 능력/성능에 관한 문서다. 공식 공개 범위: https://www.iso.org/standard/78859.html ; https://www.iso.org/standard/69644.html ; https://www.iso.org/standard/88883.html . 셋 모두 이 연구의 반복 패턴 임계값을 제공한다는 근거는 not found.

NIST/SEMATECH e-Handbook of Statistical Methods, Control Charts 및 ARL 설명: https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm ; https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc3231.htm .

관리 통계량 W의 중심 μ_W, 표준편차 σ_W에 대해 통상적인 관리한계는:

$$
UCL=\mu_W+k\sigma_W,\quad LCL=\mu_W-k\sigma_W.
$$

두 한계의 단위는 W와 동일하다. 정상 분포·독립 표본·모수 고정, k=3일 때 양측 한계 이탈 확률 p≈0.0027, 평균 런 길이 ARL=1/p≈370.37 관측점. NIST는 1σ 평균 이동일 때 3σ 관리도의 ARL이 약 44점인 예를 제시하며, WECO 추가 규칙 사용 시 정상 오경보 간 평균 간격이 약 91.75점으로 줄어드는 예도 설명한다(위 출처). 점 단위 이탈과 배치 단위 신규 패턴 판단은 다르다.

독립적인 m개의 정상 판정에 각각 p의 오경보 확률이 있다면 적어도 한 번 이탈할 확률은:

$$
p_{\mathrm{any}}=1-(1-p)^m.
$$

이는 독립 가정 아래의 계산식. 실제 동일 배치 내 시간·센서 의존성이 있어 그대로 적용하지 않는다. k=3은 절대 공정 규격 한계도 아니고 DTW 점수의 자동 임계값도 아니다. 관리도와 물리 규격, 형상 점수 및 레시피 적합성은 별도의 판정 층이다. AMS에서 q개의 센서마다 독립적인 경보를 만들면 어떤 배치/사건 분모에서 오경보를 집계할 것인지 먼저 결정하고 실제 홀드아웃으로 보정한다.

## 3. 질문 (c): 실무 수치와 전이 조건

아래 수치는 공개 자료의 측정 조건·문서 예시와 분모를 구분했다. 서로 다른 공정의 허용 범위를 합쳐 보편적인 추천 숫자로 만드는 것은 금지한다.

| 근거(기관·저자·연도·매체) | 공개 수치와 조건 | 적용 가능성과 한계 |
|---|---|---|
| Albert Fuchigami, PEER Group, SEMICON Japan EDA Workshop, 2024년 12월, 슬라이드 20 | 10,000 values/s=1,000개 변수×10 Hz; 아시아 fab 예시 20,000 values/s=2,000×10 Hz; 최소 40,000 values/s(4,000×10 Hz), 60,000 values/s 요청 사례. 10 Hz는 100 ms/샘플. | 워크숍에서 보고한 수집 성능·구매 요구 예시. E157의 규범적 최소치가 아님. CPU·네트워크·수집 계획의 실제 조합에서 검증 필요. https://www.semi.org/sites/semi.org/files/2025-10/SEMICON_Japan_EDA%20Workshop_December%202024_Fuchigami_Rev%201.1_0.pdf |
| Namjin Kim, Hojin Choi, Jaeho Chun, Jongpil Jeong, 2022, IEEE 33rd SEMI Advanced Semiconductor Manufacturing Conference(ASMC) | Fig.11–13의 모듈 단계 요약 및 단계 순서, 첫 추적점부터 상대 시간, 절대 날짜/시간 비교 화면. 같은 레시피의 챔버 간 유량 비교에서 범위 외 값 발견 예. false split/missed 패턴 수치 not found. | 실제 장비 인터페이스 개발·시뮬레이션 시험 및 디버깅 사례. 독립 fab 성능 보장이 아님. https://doi.org/10.1109/ASMC54647.2022.9792476 ; https://factory.skku.edu/factory/research.do?articleNo=135461&attachNo=101010&mode=download |
| INFICON FabGuard Tool Data Sensor 기술 노트(연도 not found), Fig.2–4 | 챔버별 센서/이벤트 및 레시피 설정-실측 비교. 램프 degas 예에서 40% 전력 설정, 15초, 약 23 A의 정상 전류, 고장에서는 idle 수준인 10 A를 넘지 않음. 세 lot에서 같은 고장 관찰. | 해당 장비·해당 설정의 예시. 10 A 또는 23 A를 다른 장비 기준으로 전이하지 않음. 전체 lot 분모·원시 공개 자료 not found. https://www.inficon.com/media/4893/download/Technical%20Note%20-%20FabGuard%20Tool%20Data%20Sensor%20for%20Equipment%20Data%20Collection%20and%20Diagnostics.pdf?v=1 |
| AspenTech, Multivariate Statistical Analysis Finds the Bad Actors in Out-of-Spec Batches, 공급사 사례(확정 발행 연도 not found) | 합성 고무 반응기 한 대, 5개월 55배치, 약 80변수, 3잠재변수. 정상 품질 배치와 불량 배치 간 단계 1/2의 시간 관계 및 온도·첨가제·촉매 등 차이 보고. | 길이 정규화로 시간 차이를 없애면 품질과 관계된 피처를 잃을 수 있음을 보여 주는 공급사 사례. 독립 홀드아웃, false split, missed, 정확한 단계 시간은 not found. https://www.aspentech.com/-/media/aspentech/home/resources/case-study/pdfs/fy18/q4/at-04291-cs-multivariate-statistical-analysis.pdf?sc_lang=ja ; https://www.aspentech.com/en/resources/case-studies/multivariate-statistical-analysis-finds-the-bad-actors-in-out-of-spec-batches |
| Seeq, Capsule Time / Reference Profile 공식 제품 문서 | 최근 5–10배치 겹쳐 보기 예, 참조의 첫 12h와 5분 격자 설정 예. Reference Profile 문서의 평균 주변 2 average deviations 설정 예. | UI 사용 예. 2 average deviations를 2σ라 해석하지 않는다. 반도체 주기, 보정 표본수 또는 합격률을 제공하지 않음. https://support.seeq.com/R65/cloud/capsule-time ; https://support.seeq.com/latest/cloud/reference-profile |
| MathWorks, alignsignals / dtw 공식 문서 | 50 Hz, 20s, 상승점 13s 및 5s의 지연 예. dtw 문서의 예제 신호 간 거리도 정의·신호에 종속. | 함수 동작 확인용. 공정 허용 lag·DTW 거리·실행 지연 수치 아님. https://www.mathworks.com/help/signal/ref/alignsignals.html ; https://www.mathworks.com/help/signal/ref/dtw.html |
| NIST/SEMATECH e-Handbook, 관리도 | 독립 정규 관측의 3σ 이탈 p≈0.0027/점; ARL≈370점, 1σ 평균 이동 예 약 44점, WECO 추가 규칙 정상 ARL 약 91.75점. | 관리도 가정이 성립하는 점 통계에 한정. 배치/장비의 신규 패턴 누락률로 이전 불가. https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm ; https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc3231.htm |

현장 수집 요구가 10 Hz라는 자료가 있더라도 TAKT의 시간 스텝과 같은 개념은 아니다. 데이터 수집 처리량은

$$
V=\sum_{d=1}^{D} f_d
$$

로 정의할 수 있다. V: values/s, f_d: 센서 d의 표본 빈도 samples/s. 한 값이 몇 바이트인지, 이벤트/메타데이터, 전송 오버헤드 및 수신 지연은 별도이며 위 숫자는 네트워크 비트율이 아니다. 예를 들어 4,000개 변수가 각 10 Hz면 40,000 values/s다(계산). 실제 AMS의 표본률, 타임스탬프 정확도, 보존량, 정렬 수행시간은 not found. 타 물류 시뮬레이션의 30초 틱을 본 반도체 분석의 센서 주기로 간주하지 않는다.

**실무에서 전이가 허용될 조건(제안):** (1) 같은 레시피와 장비 조건인지, (2) 같은 센서 물리 단위·교정·주파수 대역인지, (3) 같은 단계/동작 경계인지, (4) 승인된 속도·설정 변화인지, (5) 실제 공정 품질 규격 및 충분한 참조 배치가 있는지 확인한다. 수집기 교체, 장비 SW 변경, 센서 재교정 등 이후에는 기준 라이브러리를 재검증한다. E164와 Fuchigami 워크숍 슬라이드 19–20이 공통 메타데이터와 수집 검증 측면의 근거다. https://store-us.semi.org/products/e16400-semi-e164-specification-for-eda-common-metadata ; https://www.semi.org/sites/semi.org/files/2025-10/SEMICON_Japan_EDA%20Workshop_December%202024_Fuchigami_Rev%201.1_0.pdf .

별도로 Seeq의 Multivariate Pattern Search 문서는 기준 배치 집합을 설정하는 배치 모드와 연속 신호 패턴 검색을 구분한다. 센서별 기여와 상대 유사도는 후보 조사에 유용하지만 인과의 정답이라는 주장은 not found. 내부 계산 문서는 연속 모드의 DTW 관련 계산을 설명한다. 이를 배치 모드 전체가 동일한 알고리즘이라는 근거로 사용하지 않는다. 출처: https://seeq12.github.io/seeq-mps/introduction.html ; https://seeq12.github.io/seeq-mps/backend_calculations.html .

## 4. 질문 (d): 공개 검증 자료, 시간 교란과 이용 조건

### 4.1 동일 반도체 레시피의 고의 시간 교란 주석 원본

요구를 엄격히 해석하면 실제 fab 장비에서 같은 승인된 레시피를 의도적으로 서로 다른 단계 타이밍에 실행하고, 허용된 시간 변화·정상 반복·새 레시피·고장·단계별 경계를 명시한 공개 원시 데이터가 필요하다. 이 모든 조건을 함께 만족하는 자료는 **not found**. Kim 등의 화면 및 INFICON 기술 노트는 실무 관측 사례이나, 파일 단위 실측 원자료·정답·재배포 조건을 공개한 벤치마크가 아니다. 출처: https://doi.org/10.1109/ASMC54647.2022.9792476 ; https://www.inficon.com/media/4893/download/Technical%20Note%20-%20FabGuard%20Tool%20Data%20Sensor%20for%20Equipment%20Data%20Collection%20and%20Diagnostics.pdf?v=1 .

기존 F101 일반 조사가 다룬 Eigenvector 식각, PLC 단계 자료, TSMD 등은 여기서 다시 열거하지 않는다. 아래는 추가 산업 시험 자료이며 질문의 정확한 조건을 부분적으로만 충족한다.

### 4.2 유압 시스템: 반복 사이클과 고의로 설정한 밸브 지연

Helwig, Nikolai; Pignanelli, Eliseo; Schütze, Andreas, Condition monitoring of hydraulic systems, UCI Machine Learning Repository(데이터 인용 연도 2015, 등록 2018-04-25), DOI https://doi.org/10.24432/C5CW21 ; 공식 자료 https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems .

| 항목 | 데이터 명세 |
|---|---|
| 관측 단위 | 동일 길이 60초의 반복 부하 사이클 2,205건, 행 단위 |
| 압력 PS1–PS6 | bar, 100 Hz |
| 전력 EPS1 | W, 100 Hz |
| 유량 FS1–FS2 | L/min, 10 Hz |
| 온도 TS1–TS4 / 진동 VS1 | °C / mm/s, 1 Hz |
| 파생 특성 | 냉각 효율 CE(%), 냉각 전력 CP(kW), 시스템 효율 SE(%) |
| 라벨 | profile.txt의 냉각기 상태, 밸브 상태, 펌프 누설, 축압기 압력, 안정성 표지 |
| 정상 조건 예 | 냉각기 100%, 밸브 100%(optimal), 펌프 누설 0, 축압기 130 bar, 안정성 표지 0 |
| 밸브 타이밍 관련 라벨 | 90% small lag, 80% severe lag, 73% close to total failure. 정상 허용 시간 이동이 아닌 실험에서 설정한 열화 조건 |
| 접근/사용 조건 | 공식 UCI 자료, CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ ; 원자료 출처·변환을 명시하고 이용 |
| 한계 | 60초 구간별 상태 라벨은 있으나 사이클 내부 단계마다 독립 시작·종료 주석, 정상이라고 승인된 고의 시간 이동 라벨은 not found. 원자료 압축 약 73.1 MB, 이번 대화에서 내려받아 실행하지 않음. |

모든 데이터 수치·라벨 출처는 위 UCI 공식 문서. 이 자료의 장점은 고장이 실제로 지연으로 나타나는 경우를 시험한다는 것이다. AMS가 밸브 지연을 파형 정렬로 무조건 제거하면 검출 목적과 반대가 된다. 즉 데이터에서 반복 사이클의 정상 위상 차이와 고장 지연을 분리해서 평가할 수 있어야 한다는 것이 본 보고서의 제안이다.

### 4.3 베어링 장비: 고의 가변 속도와 반복 실험

Huan Huang, Natalie Baddour(2018), Bearing vibration data collected under time-varying rotational speed conditions, Data in Brief 21, 1745–1749, DOI https://doi.org/10.1016/j.dib.2018.11.019 ; 원논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC6249544/ . 데이터 제공기관 Mendeley Data v1: https://data.mendeley.com/datasets/v43hmbwxpm/1 ; v2(2019): https://data.mendeley.com/datasets/v43hmbwxpm/2 .

| 항목 | 확인한 내용 |
|---|---|
| 실험 단위 | 한 가변 속도 운전의 진동/속도 기록 |
| v1 / v2 | 최초 논문 36개 기록; v2의 총 60개 기록, 5개 베어링 상태×4개 속도 변화 유형×3회 시험 |
| 표본 | 200 kHz, 기록 길이 10초; 엔코더 1024 counts/rev 명세 |
| 속도 예(v1 논문) | H-A-1: 14.1→23.8 Hz; H-A-2: 14.1→29 Hz; H-A-3: 15.2→26.7 Hz. 건강한 베어링의 증가 속도 예 |
| 라벨 | 건강/고장 상태와 속도 변화 유형, 시험 ID |
| 접근 조건 | 공식 공개 Mendeley Data, v2 CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ |
| 한계 | 개별 회전 사이클별 독립 시작·종료 정답 주석 및 반도체 레시피 단계 라벨은 not found. 원자료를 이번에 내려받아 계산하지 않았음. |

이는 가변 속도를 독립적으로 설정한 실제 장비 실험이므로 §2.3 차수 분석에 대한 검증 후보가 된다. 엔코더가 실제 속도 Hz 신호인지 펄스 신호인지 파일 채널 정의를 확인한 뒤 사용해야 한다. 속도 변화 그 자체를 신규 고장으로 분류하지 않되, 특정 고장 유형이 각도 정렬 후에도 식별되어야 한다. 주어진 실험 라벨은 속도 프로파일과 건강 상태이며, 반도체 공정에 직접 전이되는 정량 정확도는 not found.

### 4.4 제품 시연과 SPC 검증 자료의 지위

| 자료 | 이용 가능한 검증 | 부족한 것 |
|---|---|---|
| MathWorks alignsignals / Finding a Signal in Data | 공개 예제에서 타이밍과 높이가 달라진 신호 정렬을 재현할 수 있는 코드·설명. https://www.mathworks.com/help/signal/ref/alignsignals.html ; https://www.mathworks.com/help/signal/ug/finding-a-signal-in-data.html | fab 원자료·공정별 주석·학습/테스트 분리·공개 데이터 자체의 별도 재배포 라이선스 not found. MATLAB 실행/라이선스는 별도. |
| ISO/TR 11462-3:2020 | SPC 구현 검증용 참조 데이터/결과를 다룬 공식 문서. https://www.iso.org/standard/69644.html | 표준 전체와 수치 자료를 이번 조사에서 구입하지 않음. 의도적 공정 시간 교란의 반복/신규 유형 벤치마크 아님. |
| Seeq Reference Profile | 상용 UI가 선택한 기준 구간에서 참조 프로파일을 만드는 절차. https://support.seeq.com/latest/cloud/reference-profile | 실제 배치 전체 원시 자료, 정답, 독립적인 실험 분할 및 공개 재배포 조건 not found. |

**결론:** 공개 시연의 코드와 데이터는 단위 테스트 또는 기능 검증, 유압/베어링은 제한된 실제 장비 시험, TAKT 자체의 고장 주입과 승인 레시피 변형은 제품 검증으로 역할을 구분한다. 원본 자료에 명시된 라벨을 존중한다. 합성 시간 변형으로 만들어 낸 정상 반복 라벨은 실제 공정 승인 자료가 아니라 별도 스트레스 시험으로 표시한다.

## 5. 질문 (e): 홀드아웃에서 재현 가능한 비교 — 현장 승인 프로토콜

### 5.1 비교 기준 및 분모

본 절은 위 실무 제품과 표준을 TAKT 평가에 반영하기 위한 설계이며 특정 표준이 요구하는 합격표는 아니다. 현재 제품이 켜 둔 기준 A0가 무엇인지 코드·실제 설정을 읽고 동결할 필요가 있다. 이번 조사에서는 현행 AMS 구현, 센서 시계, 배치 로그 및 개별 고장 라벨을 읽지 않았다(not found). 기존 일반 보고서에도 있었던 학술 알고리즘을 나열하는 대신 현장 계측의 효과를 분리한다.

| 실험 팔 | 차이점 |
|---|---|
| A0 | 현재 켜진 AMS 및 현재 수집 조건 그대로. 기준 코드/설정/참조 해시 고정 |
| A1 | 같은 맥락의 구간만 원래 시간에서 비교(현재와 중복되면 병합) |
| A2 | 실제 단계 시작 기준, 완료 구간에서만 단계 길이 선형 정렬, 원 시간 보존 |
| A3 | 유효하고 독립적인 실제 진행도 기반 비교, 원 시간·물리값 보존 |
| A4 | A2에 제한 lag/DTW 또는 특징점 정렬을 추가. 진행도가 불가능하거나 부족한 경우에만 시험 |
| A3-gate | A3와 같은 형상 점수, 진행도 품질 실패 시 보류/사전 동결 대체 경로 |
| Ablation | 원 단위 물리 검사 제거, 단계 경계 제거, 진행도 품질 검사 제거를 각각 독립 시험 |

근거: Seeq Capsule Time https://support.seeq.com/R65/cloud/capsule-time ; SIMCA-online https://www.sartorius.com/download/545250/technical-guide-simca-online-en-b-00040-sartorius-pdf-data.pdf ; MathWorks https://www.mathworks.com/help/signal/ref/dtw.html ; SEMI E157 https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking . 실제 제품마다 다른 입력 접근성을 보이므로 A3는 계측 추가를 포함한 시스템 비교로 별도 표시한다. A3만 정답 진행도를 제공하는 실험과 모든 방법이 동일 진행도를 제공받는 알고리즘 비교를 혼합하지 않는다.

각 홀드아웃 발생의 진실 라벨을 먼저 정의한다. r=알려진 정상 반복, n=신규 유형, f=물리 고장, d=계측 품질 실패(실제로 정상/고장인지는 별도 라벨), p=진행 중 정보 부족. 배치/사건 ID를 분모로 하고, 한 발생을 여러 표본 경보로 중복 채점하지 않는다. 기준 참조 등록이 완료된 유형인지와 정상/고장 상태는 별도다.

$$
FSR=\frac{\#\{r:\text{신규 또는 이상으로 확정 오판}\}}{N_r},\qquad
MNR=\frac{\#\{n:\text{기존 정상으로 수용}\}}{N_n},
$$

$$
MAR=\frac{\#\{f:\text{정상으로 수용}\}}{N_f},\qquad
MRR=\frac{\#\{r:\text{정확한 기존 유형으로 매칭되지 않음}\}}{N_r}.
$$

N_r, N_n, N_f는 각 라벨의 실제 홀드아웃 발생 수. 모든 지표는 비율(×100 하면 %). MRR에는 미검출·보류·잘못된 기존 유형 배정도 포함한다. FSR만 낮추려고 모든 발생을 보류하는 것을 방지하기 위해:

$$
\mathrm{coverage}=\frac{\#\{\text{확정 판정}\}}{N_{\mathrm{all}}},\qquad
D_{\mathrm{alert}}=t_{\mathrm{first\ valid}}-t_{\mathrm{onset}}.
$$

coverage는 비율, D_alert는 초. 누락 사건에 대해 임의 지연값을 부여하지 말고 누락 개수를 별도 표기한다. 신규 고장과 승인된 정상 변경을 잘못 혼동한 비율도 분리한다. 온라인과 완료 배치를 별도 집계한다. 발생 경계 검출을 포함하는 비교에서는 일대일 매칭, 사전 동결한 경계 허용오차와 미검출 분모를 사용한다. 0분모는 not applicable. 수식들은 연구용 정의이며 공식 산업 지표라고 주장하지 않는다.

### 5.2 공개 자료로 수행할 실험(미실행)

**유압 시스템.** 출처: https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems .

1. profile.txt의 5개 라벨, 원자료의 행 순서 및 센서별 샘플 수를 확인한다. 냉각·밸브·펌프·축압기 정상 조건 및 안정성 표지를 이용해 참조 후보를 고른다.
2. 획득 순서를 보존하는 정상 행의 앞 50%/다음 25%/마지막 25%를 초기 분할 제안으로 둔다. 연속 조건 블록과 실제 실험 캠페인 ID가 확인되면 블록 단위로 조정하고 먼저 봉인한다. 행들의 독립성은 가정하지 않는다. 실제 정상 행 수, 독립 캠페인 수, 분할별 수는 이번 조사에서 not found.
3. 홀드아웃 원본의 시작 위상을 +2초/+5초 이동시킨 사본 및 지속시간을 0.8배/1.2배로 변화시킨 사본을 별도의 합성 교란 팔로 만든다. 이는 시험용 사전 지정값이며 실제 유압 장비 승인 범위가 아니다. 순환 이동을 통해 마지막 신호가 처음으로 감기는 것을 금지한다. 물리 단위, 원래 시각, 변형 시각 및 유효 마스크를 보존하고, 압축 시 필요한 대역 제한도 고정한다. 이동/변형 사본은 같은 원본 발생과 함께 한 그룹으로 묶는다.
4. 밸브 90/80/73%의 지연 고장 중 다른 조건이 정상인 행을 가능한 별도 홀드아웃으로 분리한다. 숫자를 승인된 정상 위상 이동으로 재라벨하지 않는다. 실제 조건별 행 수는 파일로 확인한다.
5. 원본 및 고의 변형 사본의 false split, 지연 고장 missed, coverage를 동시에 평가한다. 원본 데이터를 처음부터 다시 검토하지 않는 한 동일 벤치마크의 결과를 보고 알고리즘을 튜닝하지 않는다.

**베어링 시스템.** 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC6249544/ ; https://data.mendeley.com/datasets/v43hmbwxpm/1 ; https://data.mendeley.com/datasets/v43hmbwxpm/2 .

1. 예비 실험으로 v1의 H-A-1 정상 기록을 참조, H-A-2를 보정, H-A-3을 정상 속도 변화 홀드아웃으로 고정한다. 같은 속도 유형의 실제 고장 시험(I-A-3/O-A-3 등)은 파일 이름과 메타데이터 확인 후 별도 평가한다. 이 최소 예에서 참조/보정 1개씩은 성능 확증에 부족하다.
2. 공식 데이터의 4개 속도 유형과 반복 시험 ID를 확인하여 더 많은 그룹 분할 및 시험 유형 전체 홀드아웃을 별도 등록한다. 나중에 한 기록을 여러 각도 구간으로 자르더라도 모든 구간은 같은 기록 그룹에 남긴다.
3. 시간축 진동 비교와 회전 차수축 비교를 짝으로 평가한다. 속도 센서 결측 및 오보정 조건을 따로 만들고 잘못된 진행도 채택에 대한 안전성도 본다.
4. 건강 상태를 반복 유형과 혼동하지 않는다. 건강한 베어링의 속도 설정은 승인된 변화로 가정할 수 있지만 그 가정의 범위는 해당 시험에 한정된다. 회전각의 각도별 절대 진동 수준과 실제 시간/회전속도를 보존한다.

이번에 위 원시 자료를 다운로드·실행하지 않았으므로 실험 수치: not found. 위 홀드아웃 분할은 제안이며 실제 데이터의 파일 수·라벨에 맞춰 분할 명세를 사전 봉인해야 한다.

### 5.3 TAKT 현장/시뮬레이터 승인 절차(미실행)

- 초기 단계: 식각의 실제 레시피 단계 이벤트, 명령값, 실측값의 관계를 E157 스타일로 계측한다. 이미 알려진 승인된 조건의 정상 배치를 참조로 사용한다. 데이터 품질, 시각 동기화, 중복/누락 이벤트, 버전 변경을 점검한다.
- 개발·보정·홀드아웃의 seed, 설비·레시피 조합, 운전 상태 및 배치 그룹을 분리한다. 같은 원본에서 파생된 사본들은 모두 동일 그룹에 둔다. 보정 자료로 만든 기준과 임계값의 버전, 운영 시각을 동결한다. 실제 분할 seed 번호와 배치 수는 not found.
- 다음 홀드아웃을 각각 별도 보고한다: 정상 반복(원래 타이밍), 승인된 전체 시작 이동, 승인된 단계 길이 변동, 국소 속도 변화, 물리 진폭 고장, 비정상 단계 지속시간, 신규 레시피/상태, 진행도 센서 이상, 짧은 자발 종료 사건. 승인된 범위를 실제 품질/명령 자료에서 얻지 못했다면 임의 수치를 운영 합격선으로 쓰지 않는다.
- 분석 입력을 사용할 수 있는 같은 결정 시점에서 A0–A4를 비교한다. 이벤트 경계를 제공한 비교와 자동 경계 검출까지 포함한 비교, 완료 배치와 온라인을 따로 측정한다.
- 재학습/새 패턴 등록은 별도 승인 이벤트로 기록한다. 홀드아웃 평가 중에 현재 결과를 보고 기준을 확장하지 않는다.
- 실제 운영 조건에서 각 팔의 분석 p50/p95 지연(초), 데이터 처리량(values/s), 메모리 및 기준 수, 누락 이벤트, 120초 예산 안에서 기존 what-if 후보 평가 가능 개수를 측정한다. 측정된 79초의 what-if 시간과 분석 시간을 합친 비용을 다시 평가한다. 고정 top-k 장비 후보를 임의 도입하지 않는다.
- 비교 단위가 같은 배치/시드인 짝 실험으로 효과와 불확실성을 보고한다. 독립성이 없는 센서 샘플을 배치 수로 취급하지 않는다. 그룹 단위 짝 재표본화 등의 통계 방식은 검증 전에 결정한다.
- 이후 AMS 퍼널 59/65, 14/71, 8/71, 7/71, 0/81 등 기존 정의에 맞는 사건별 성능을 다시 계측한다. 패턴 구별의 개선과 설비·원인·레버 성능 개선을 구별한다.

실무 근거: SEMI E134/E157/E160 https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://store-us.semi.org/products/e16000-semi-e160-specification-for-communication-of-data-quality ; Sartorius 온라인 진행도 문서 https://www.sartorius.com/download/545250/technical-guide-simca-online-en-b-00040-sartorius-pdf-data.pdf ; NIST 관리도 분모/가정 설명 https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc3231.htm . 실험 설계 자체는 제안이다.

### 5.4 기각 조건: 무엇이면 도입하지 않는가

A0 기준과 사전 합의한 FSR/MNR/MAR/coverage 비교에서 유의미한 개선 또는 비열등을 보이지 못하면 제안한 방식을 채택하지 않는다. 실제 숫자로 된 허용 손실과 통계 기준은 제품 소유자가 위험에 맞춰 봉인해야 하므로 not found; 이번 보고서는 운영 합격선을 임의로 정하지 않는다.

다음은 별도 기각 사유다.

- 동일 맥락의 정상 시간 변동에서 FSR이 줄지 않거나 보류·미검출로 옮겨 갈 뿐이다.
- 신규 모드 또는 고장 지연을 기존 정상으로 수용한다. 특히 형상만 맞추고 원래 단계 길이/절대 전력·압력 이상을 숨긴다.
- 진행도 센서가 고장과 함께 변해도 유효한 진행도로 수용하여 잘못 정렬한다.
- 실제 시각과 수신 시각을 혼동하거나 미래 단계 종료/검사 결과를 사용한다.
- 참조 라이브러리가 시험 데이터의 특징을 사후 학습했다.
- 분석 시간이 늘어 전체 결정 예산을 침해한다.
- 서로 다른 레시피나 장비 조건을 억지로 동일 파형으로 정렬한다.

이는 도입 심사를 위한 제안이다. 공개 벤더 수치만으로 위 시험의 합격을 대신할 수 없다.

## 6. 직접 실행한 소규모 재현 시험 — 계측된 진행도의 이점과 실패

### 6.1 목적 및 제한

기존 일반 보고서는 큰 정상 시간 교란에서도 제한 DTW가 항상 유리하지 않음을 이미 실증했다. 여기서는 그 실험을 반복하는 대신, **Sartorius/NI/SEMI 문서가 시사하는 독립 진행도·실제 단계 경계의 추가 정보가 어떤 차이를 만드는지**를 합성 배치로 시험한다. 이는 본 대화에서 실제 실행한 코드 및 출력이며 외부 실험 결과가 아니다. 산업 성능 추정이 아니며, 모든 물리량은 임의 단위(a.u.)다. 1초 샘플 간격, 121개 시간점, 단일 단계, 센서 2개, 40개 정상 학습(seed 0–39), 30개 정상 보정(seed 40–69), 홀드아웃 조건마다 20개씩 120개로 설계했다. NumPy 2.3.5 사용.

모델은 완료된 단계의 경계를 알고 있다. 진행도 기반 방법은 생성기에서 관측하도록 제공한 독립 진행도 proxy를 사용한다. 이 정보는 다른 팔에 제공된 시간/센서에 추가되는 정보이며, 공장에 해당 계측이 없다면 적용할 수 없다. 실제 AMS의 A0를 실행한 것이 아니다. 논문이나 표준의 정량 결과가 아닌 본문 코드가 결과의 직접 출처다.

| 조건(각 20개) | 진실값 | 생성기 조건 |
|---|---|---|
| normal | 정상 반복 | 시작 6–12s, 지속 44–52s, 진행 지수 0.85–1.15, gain 0.97–1.03 |
| shift | 정상 반복이라고 선언한 큰 시간 변동 | 시작 19–28s, 지속 53–60s, 진행 지수 1.25–1.55 |
| novel | 신규 형상/거절 대상 | 진행 위치 0.52 부근에 센서 1의 추가 펄스 |
| amplitude | 물리 이상 | gain 1.40 |
| duration | 물리 이상 | 지속 75s |
| maturity_bad | 공정 자체는 정상, 진행도 관측 오염 | 실제 진행도 g 대신 g^1.7을 관측 |

각 배치마다 표준편차 0.015 a.u.의 Gaussian 센서 잡음을 추가했다. 명시한 조건은 생성기 임의 설계이며 현장 허용 한계의 추정이 아니다. 실제 신호를 다음 진행도 변수로 정의했다.

$$
g(t)=\left(\frac{t-a}{T}\right)^\gamma,\quad a\le t\le a+T.
$$

a는 시작 초, T는 지속 초, gamma는 무차원 진행 지수. 세 팔은 다음과 같다.

| 팔 | 비교 피처 |
|---|---|
| wall | 전체 121점의 절대 시간에서 학습 참조 평균과 비교 |
| event | 완료 단계의 시작과 종료를 0–1에 선형 대응한 61점 |
| maturity | 실제로 관측된 진행도 g를 0–1의 61점에 보간 |

각 팔에서 동일한 40개 학습 배치의 위치별 산술 평균을 참조로 만들었다.

$$
\bar F_m(j,d)=\frac1{40}\sum_{b=1}^{40}F_m(b,j,d),\quad
S_m(b)=\frac1{J_m D}\sum_{j=1}^{J_m}\sum_{d=1}^{D}(F_m(b,j,d)-\bar F_m(j,d))^2.
$$

m은 비교 팔, J_m은 121 또는 61, D=2, S 단위는 a.u.². 고정 보정 정상 30개를 오름차순 정렬하여 순위 ceil((30+1)×0.95)=30번째 값을 각 팔의 임계값으로 사용했다. 95%는 실험 설정이며 산업 목표가 아니고, 보정 범위 바깥 조건에서 오경보 5%가 보장되는 것도 아니다. 동일 원 단위 검사 guard는 지속시간 40–60초 및 각 센서 최대값 범위 [2.8,3.3], [3.6,4.4] a.u.다. 이는 생성기 설계에서 정한 범위이므로 실제 산업 일반성을 주장하지 않는다. score>임계값 또는 guard 실패면 거절. guard가 없는 팔도 같이 산출한다.

### 6.2 실행 결과

보정 임계값(각 점수 단위 a.u.²): wall 0.034770270127381625, event 0.03645560466803202, maturity 0.009218600959476467. guard의 학습 및 보정 정상 거절은 각각 0/40, 0/30.

| 홀드아웃 조건 | wall | event | maturity | wall+guard | event+guard | maturity+guard |
|---|---:|---:|---:|---:|---:|---:|
| normal, 정상(20) | 1 | 0 | 0 | 1 | 0 | 0 |
| shift, 정상(20) | 20 | 20 | 0 | 20 | 20 | 0 |
| novel, 신규(20) | 0 | 13 | 20 | 0 | 13 | 20 |
| amplitude, 이상(20) | 20 | 20 | 20 | 20 | 20 | 20 |
| duration, 이상(20) | 20 | 0 | 1 | 20 | 20 | 20 |
| maturity_bad, 공정 정상(20) | 2 | 0 | 20 | 2 | 0 | 20 |

값은 20개 중 거절 수. normal, shift, maturity_bad는 낮을수록 좋고, novel 및 물리 이상은 높을수록 좋다. guard는 진폭·지속시간 이상 20개씩에서 실패하고 나머지는 통과했다. 해당 생성기에 대한 결과만 보고한다.

| 지표 | wall+guard | event+guard | maturity+guard |
|---|---:|---:|---:|
| 정상 반복 false split (normal+shift) | 21/40 | 20/40 | 0/40 |
| missed new shape (novel) | 20/20 | 7/20 | 0/20 |
| missed physical anomaly (amplitude+duration) | 0/40 | 0/40 | 0/40 |
| 진행도 오염 시 정상 거절(별도 스트레스) | 2/20 | 0/20 | 20/20 |
| 공정 정상 60개 전체 거절(오염 포함) | 23/60 | 20/60 | 20/60 |

guard 없이 물리 이상을 놓친 수는 wall 0/40, event 20/40, maturity 19/40이다. 원래 시간을 없앤 뒤 지속시간을 따로 검사하지 않으면 이 시험에서 대부분의 지속시간 고장이 사라진다. 또 정확한 진행도를 사용할 때의 큰 개선은 관측 진행도의 정확성이 보장된 상황에 국한된다. 진행도 센서 오류를 포함한 전체 공정 정상 발생에서는 maturity+guard가 event+guard보다 false split 총개수를 줄이지 못했다.

**판정:** 이 결과는 A3의 장점과 함께 A3-gate의 필수성을 지지하는 작은 반증 실험이다. A3-gate의 품질 검사 및 대체 경로 자체는 이 코드에서 구현·검증하지 않았으므로 그 효과는 not found. 생성기에서 실제 진행도를 제공한 것은 현실보다 유리한 가정이다. 독립 센서로 동일한 품질을 얻을 수 있는지, 다단계 실공정·온라인 판정·경계 검출에서도 성립하는지 not found. 기존 A0보다 실제로 개선된다는 증거로 쓰지 않는다.

### 6.3 재현 코드

아래는 실행한 코드의 전체다. Python, NumPy 2.3.5 기준. 표준 라이브러리 math 외 별도 데이터 의존성 없음. seed별 구간은 독립적으로 생성한 합성 사례이며 실제 공정 시드가 아니다.

~~~python
import numpy as np
from math import ceil
T=np.arange(121.)
U=np.linspace(0,1,61)

def batch(seed,kind='normal'):
    r=np.random.default_rng(seed)
    start=float(r.integers(6,13)); dur=float(r.integers(44,53)); power=r.uniform(.85,1.15)
    gain=r.uniform(.97,1.03)
    if kind=='shift': start=float(r.integers(19,29)); dur=float(r.integers(53,61)); power=r.uniform(1.25,1.55)
    if kind=='duration': dur=75.
    if kind=='amplitude': gain=1.40
    m=(T>=start)&(T<=start+dur)
    g=((T[m]-start)/dur)**power
    f=np.column_stack((2+np.exp(-((g-.3)/.10)**2)+.55*np.exp(-((g-.76)/.13)**2),3+.8*g+.55*np.exp(-((g-.55)/.09)**2)))
    if kind=='novel': f[:,0]+=0.9*np.exp(-((g-.52)/.07)**2)
    if kind=='maturity_bad': observed=g**1.7
    else: observed=g
    x=np.tile([2.,3.],(len(T),1)); x[m]=gain*f; x+=r.normal(0,.015,x.shape)
    return x,m,observed,dur

def interpolate(x,t,u): return np.column_stack([np.interp(u,t,c) for c in x.T])
def feat(b,method):
    x,m,g,d=b
    if method=='wall': return x
    if method=='event': return interpolate(x[m],np.linspace(0,1,m.sum()),U)
    return interpolate(x[m],g,U)
def guard(b):
    x,m,g,d=b
    a=x[m].max(0)
    return 40<=d<=60 and np.all((a>=np.array([2.8,3.6]))&(a<=np.array([3.3,4.4])))
methods=['wall','event','maturity']
train=[batch(i) for i in range(40)]
cal=[batch(i) for i in range(40,70)]
refs={m:np.mean([feat(b,m) for b in train],axis=0) for m in methods}
def score(b,m): return np.mean((feat(b,m)-refs[m])**2)
q={m:sorted(score(b,m) for b in cal)[ceil((len(cal)+1)*.95)-1] for m in methods}
print('numpy',np.__version__,'threshold',q,'guard train/cal',sum(not guard(b) for b in train),sum(not guard(b) for b in cal))
for k,kind in enumerate(['normal','shift','novel','amplitude','duration','maturity_bad']):
    bs=[batch(1000+100*k+i,kind) for i in range(20)]
    print(kind,[(m,sum(score(b,m)>q[m] for b in bs),sum(score(b,m)>q[m] or not guard(b) for b in bs)) for m in methods], 'guard',sum(not guard(b) for b in bs))
~~~

재현 시험의 설계 근거: SIMCA-online의 물리 진행도 설명 https://www.sartorius.com/download/545250/technical-guide-simca-online-en-b-00040-sartorius-pdf-data.pdf ; Seeq의 사건 기준 겹쳐 보기 https://support.seeq.com/R65/cloud/capsule-time ; Seeq의 형상/크기/레벨 비교 https://support.seeq.com/R58/cloud/profile-search . 숫자 자체의 출처는 위 코드의 자체 실행 출력이며 공개 외부 원자료 URL not found.

## 7. 학술적 방법과 현장 구현의 간격, AMS 구현 계약

| 학술적 모델에서 생기기 쉬운 가정 | 현장 문서가 제공하는 다른 관점 | AMS에 추가할 계약(제안) |
|---|---|---|
| 동일 길이 시계열 또는 자유로운 warp | E157 단계 시작·종료 및 모듈·job 맥락 | 먼저 recipe/step/module/substrate/event ID |
| 관측 시간은 항상 믿을 수 있음 | EDA 품질 및 메타데이터의 별도 명세 | event time, receive time, 품질·버전·결측 |
| 파형의 변환을 모두 nuisance로 취급 | SIMCA maturity, Seeq 크기/레벨 제약, AspenTech 단계 시간-품질 사례 | 원 시간, 실제 진행도, 원 단위의 별도 보관 및 경보 |
| 모든 변수를 자동 기준으로 사용 | Seeq 기준 구간 선택 및 SIMCA 모델 실행 간격 조건 | 승인 참조, 보정 자료, 기준의 유효 상태 |
| 거리나 기여도가 직접 고장 확률/원인 | 벤더는 패턴 검색, 기여도, 비교 도구로 제공 | 원인/레버는 별도 진단 단계에서 검증 |
| 완료 배치의 정렬 결과를 온라인 성능으로 보고 | Sartorius가 온라인 maturity 정규화에 주의 | 실시간 prefix·보류, 사후 평가 분리 |

출처: https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://store-us.semi.org/products/e16400-semi-e164-specification-for-eda-common-metadata ; https://store-us.semi.org/products/e16000-semi-e160-specification-for-communication-of-data-quality ; https://www.sartorius.com/download/545250/technical-guide-simca-online-en-b-00040-sartorius-pdf-data.pdf ; https://www.sartorius.com/download/544940/8/simca-15-user-guide-en-b-00076-sartorius-data.pdf ; https://support.seeq.com/latest/cloud/reference-profile ; https://support.seeq.com/R58/cloud/profile-search ; https://seeq12.github.io/seeq-mps/introduction.html ; https://www.aspentech.com/en/resources/case-studies/multivariate-statistical-analysis-finds-the-bad-actors-in-out-of-spec-batches .

이 표의 왼쪽은 일부 구현이 할 수 있는 가정을 예시한 것이며 학술 방법 전반이 실제로 그렇다는 주장이나 실무/학술 간 정확도 우열 통계는 아니다. 상용 제품이 실제로 DTW보다 우수하거나 모든 장비에 충분하다는 독립 비교 근거는 not found.

**AMS 인터페이스 제안(현행 코드 변경 없음):**

| 단계 | 최소 기록 및 산출 |
|---|---|
| 상태 확인 | 설비/모듈, 레시피 버전, 상태·단계 이벤트, 관측 시각/수신 시각 |
| 정보 구간 | 수집 계획 및 실제 표본 간격, 시계 오차, 결측, 구간 근거 |
| 패턴 구별 | 관측/기준 ID, 승인 맥락, 정렬 방식/버전, 원 구간, 진행도 품질, 원 단위 피처, 형상 점수/임계값, 물리 검사, 반복/이상/미등록/보류 사유 |
| 정보 구간 재검사 | 실제 지속시간·진행 속도·정렬 잔차, 전후 정보 손실, 참조 불일치 |
| 대표 센서/순위 | 정렬된 피처와 원 단위/시간 잔차의 구별, 동일 사건 ID |
| 원인/레버 | 현재 분석이 생성한 후보와 증거; 정비 승인 여부·변경 가능성 및 실제 what-if 비용 |

도입 순서: (i) 현재 A0의 계측과 기준을 보존, (ii) 식각 한 공정의 실제 단계 이벤트와 센서 맥락 검증, (iii) 실제 진행도 후보의 유효성과 독립성 평가, (iv) 조건부 및 종단 홀드아웃, (v) 승인된 경우에만 다른 공정 확대. 어떤 센서를 진행도로 사용할지, 허용 시간·크기 경계, 실제 후보 수는 현재 코드/장비 데이터를 바탕으로 판정한다. 고정 top-k를 도입하지 않는다.

## 8. 근거 수준과 조사 한계

- 확립된 것: SEMI의 모듈·레시피 단계 데이터 계약, 배치 제어의 절차/장비 모델, 관리도 통계와 표준화·보간·정렬 정의, 공식 제품 문서에 설명된 상대 시간·maturity·차수·형상/레벨 분리 기능. 각 출처는 해당 절에 기재했다.
- 사례에 한정된 것: Kim 등의 EDA 개발 시험, INFICON의 챔버/램프 사례, AspenTech 공급사의 55배치 사례, Fuchigami의 수집 성능 워크숍 수치. 사례 자료는 특정 조건에 한정되며 독립 제품 성능 검증으로 보지 않는다.
- 확인하지 못한 것: 모든 공정의 허용 지연/왜곡/진폭 범위, 보편적 유사도 임계값, 표준의 반복/신규 false split 및 missed 기준, 현장 독립 홀드아웃 수치, 같은 반도체 레시피의 승인된 의도적 타이밍 이동과 완전한 주석 공개 원자료, AMS 실제 데이터 및 실행시간: not found.
- 공개 자료 열람 제한: 표준 본문은 구매하지 않았으므로 공개 목적·범위와 공식 문서 수준만 사용했다. Kim 및 Fuchigami 등 일부 PDF의 관련 페이지는 화면으로도 확인했다. 일부 PDF는 스크린샷 도구의 캐시 오류가 있어 텍스트/공식 설명으로만 확인했다. 기업 사례의 발행 연도/원자료를 확인하지 못한 것은 not found로 표시했다.
- 이번에 실제 실행한 것은 §6의 자체 합성 비교뿐이다. UCI/Mendeley 원시 데이터 다운로드와 계산, 상용 제품을 실행한 비교, AMS의 실제 운전 코드/로그 검증은 수행하지 않았다. 사용자 미지정 시험 수치와 합성 분할은 연구용 결정이며 승인된 운영값이 아니다.
- 직접 검증한 진행도는 생성기의 proxy라는 유리한 가정이었다. 오염 조건의 실패를 포함했다. 실제 장비에서 진행도가 없거나 오염되면 다른 방식이 필요하다. F101 개선이 현재 0/81 실제 해결률을 개선한다는 증거는 not found.

## 9. 최종 표 — 현장 실무·표준·벤더 관점이 TAKT에 바꾸는 것

| 우리 사례에 대한 권고(채택 전 시험 대상) | 지지하는 원 출처 URL |
|---|---|
| 파형 군집보다 먼저 모듈·기판/job·레시피 단계와 시작/종료 이벤트를 계측한다. | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://doi.org/10.1109/ASMC54647.2022.9792476 ; https://webstore.iec.ch/en/publication/75287 |
| 원천 시각·수신 시각·단위·수집 계획·데이터 품질을 함께 기록하고, 실제 표본률을 측정한다. | https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://store-us.semi.org/products/e16000-semi-e160-specification-for-communication-of-data-quality ; https://store-us.semi.org/products/e16400-semi-e164-specification-for-eda-common-metadata ; https://www.semi.org/sites/semi.org/files/2025-10/SEMICON_Japan_EDA%20Workshop_December%202024_Fuchigami_Rev%201.1_0.pdf |
| 시작 이동은 실제 사건으로, 시간 변동은 검증된 진행도로 정렬한다. 진행도 품질에 실패하면 보류/대체 팔을 검증한다. | https://support.seeq.com/R65/cloud/capsule-time ; https://www.sartorius.com/download/545250/technical-guide-simca-online-en-b-00040-sartorius-pdf-data.pdf ; https://www.sartorius.com/download/544940/8/simca-15-user-guide-en-b-00076-sartorius-data.pdf ; 본 보고서 §6(자체 실행, 외부 URL not found) |
| 장비 회전·축 동작은 속도/위치 신호가 있을 때만 차수/위치 정렬을 시험한다. | https://www.ni.com/en/shop/labview/vibration-analysis-and-signal-processing-in-labview.html ; https://www.ni.com/docs/ne-NP/bundle/diadem/page/genmaths/genmaths/calc_oa_resampling.htm |
| 형상과 물리 레벨·적분량·지속시간·단계 순서를 분리하고, DTW는 맥락/진행도 없을 때의 제한된 후보로 둔다. | https://support.seeq.com/R58/cloud/profile-search ; https://www.mathworks.com/help/signal/ref/dtw.html ; https://www.inficon.com/media/4893/download/Technical%20Note%20-%20FabGuard%20Tool%20Data%20Sensor%20for%20Equipment%20Data%20Collection%20and%20Diagnostics.pdf?v=1 ; https://www.aspentech.com/en/resources/case-studies/multivariate-statistical-analysis-finds-the-bad-actors-in-out-of-spec-batches |
| 관리도 경보율을 배치 신규 패턴 확률로 오해하지 않고, 원 단위 규격과 반복 판단을 분리한다. | https://www.iso.org/standard/78859.html ; https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm ; https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc3231.htm |
| 승인된 시간 변형과 실제 고장 지연을 각각 시험한다. 공개 유압/베어링은 부분 검증, TAKT 홀드아웃은 별도. | https://doi.org/10.24432/C5CW21 ; https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems ; https://doi.org/10.1016/j.dib.2018.11.019 ; https://data.mendeley.com/datasets/v43hmbwxpm/2 |
| 현재 켜진 A0와 비교하고, false split 감소가 신규/고장 누락 및 보류 증가나 진행도 오염으로 상쇄되면 기각한다. | https://support.seeq.com/latest/cloud/reference-profile ; https://www.sartorius.com/download/545250/technical-guide-simca-online-en-b-00040-sartorius-pdf-data.pdf ; 본 보고서 §§5–6(제안 및 자체 시험, 외부 URL not found) |
