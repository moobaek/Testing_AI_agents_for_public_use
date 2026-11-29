---
id: R007-webgpt
question_id: R007
domain: requirements-engineering
source: webgpt
title: 요구사항 검증 가능성과 타당성 확인
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #7 — 제품 시험 결과와 별개로 설계에 들어가기 전 요구사항이 올바르고 검증 가능한지 판단하는 카드를 정의한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R007 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R007 — 설계 전 요구사항의 검증 가능성과 타당성 확립: 요구사항 V&V와 제품 V&V의 분리

조사 기준일: 2026-11-29. 일반 채팅에서 공개 웹 검색 및 원문 열람으로 작성. 대상: 소수 인간 감독자와 다수 AI 에이전트가 요구·결정·설계 조각·체크리스트·코드·시험·채택 결과를 지식 그래프로 연결하는 개발 관리 시스템.

## 0. 결론 및 판정 범위

**설계에 넘겨야 하는 것은 잘 다듬어진 요구사항 문장이 아니라, 이해관계자의 필요에 연결되고 나중에 독립적으로 합격·불합격을 판정할 수 있는 요구사항의 특정 버전이다.**

NASA의 Systems Engineering Handbook §4.2는 기술 요구사항을 이해관계자 기대, 임무 목적, 제약, 운용 개념, 성공 기준에 대조하여 검토하도록 설명하며, 그 결과를 설계 진행 여부의 판단에 활용한다. SEBoK는 요구사항 자체의 검증과 타당성 확인을 시스템 검증과 타당성 확인에서 명시적으로 구별한다. 출처: https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://sebokwiki.org/wiki/System_Requirements

우리 시스템에 대한 권고는 다음 네 판정을 독립된 레코드로 남기는 것이다.

1. **REQ-VER** — 요구사항 검증: 요구사항 문장 및 관련 명세가 정해진 품질 규칙에 부합하고, 실제 검증 경로가 정의되어 있는가?
2. **REQ-VAL** — 요구사항 타당성 확인: 그 요구사항이 실제 필요와 제약을 제대로 옮겼으며 달성할 이유와 가능성이 있는가?
3. **PROD-VER** — 제품 검증: 특정 코드·빌드가 승인된 요구사항을 충족했는가?
4. **PROD-VAL** — 제품 타당성 확인: 그 제품이 의도된 사용 상황에서 실제 필요를 충족하는가?

첫 두 판정은 설계 입력의 성숙도에 관한 것이고, 뒤 두 판정은 실현된 산출물에 관한 것이다. 설계 전에는 뒤 두 판정의 계획과 성공 기준을 마련하되 실행 성공을 주장하지 않는다. 본 네 코드명과 아래의 카드·수식·게이트는 이 프로젝트를 위한 제안이며 국제표준의 필수 필드나 기성 제품 기능으로 주장하지 않는다. 개념 근거: https://sebokwiki.org/wiki/System_Requirements ; https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/

### 0.1 전제와 근거 분류

- [표준/권위] 국제표준의 공개 범위, 기관의 공식 지침 및 기술 사양. 지침의 권고와 법적/계약상 의무를 혼동하지 않는다.
- [실증] 논문의 직접 관측 결과. 표본·측정 대상·방법·한계를 함께 기록한다.
- [관행] 공식 핸드북 또는 산업 사례에서 권장되거나 관찰된 방법. 모든 환경에서 우수하다고 가정하지 않는다.
- [제안] 우리 시스템의 온톨로지, 규칙, 측정식, 차단 정책. 인용 자료에서 착안했지만 효과가 실증된 것은 아니다.
- [논쟁/한계] 효과의 재현성, 관측 범위, 대리 지표 타당성, 판정 비용 등에 대한 불확실성.
- 'not found': 이번 검색 및 열람 범위에서 요청된 증거 또는 원문을 확보하지 못함. 존재하지 않는다는 뜻이 아니다.

질문의 운영 조건을 그대로 전제로 둔다. 채팅 요청은 초안의 근거이고, 그래프에는 스키마와 인스턴스 및 목적별 named graph가 있으며, 에이전트가 작성·실행하고 인간이 최종 의사결정을 맡는다. 한 명의 인간이 실제 사용자의 필요를 대변할 권한이 있는지는 요구사항마다 확인해야 한다. 사람의 매 작업 승인은 요구하지 않되, 미확인 의도에 대한 묵시적 동의도 허용하지 않는다. 이 보고서는 내부 코드나 실제 그래프를 검사한 결과가 아니며, 예시 식별자·임계값·시나리오는 설계 제안이다.

## 1. 표준 정의: 무엇을 무엇에 대조하는가

### 1.1 출발 자료 검증

| 출처 | 직접 확인한 내용 | 접근 범위 및 해석 |
|---|---|---|
| ISO/IEC/IEEE 29148:2018, Systems and software engineering — Life cycle processes — Requirements engineering | 2018년 11월 제2판. 공식 페이지는 2024년 검토·확인 후 유효하다고 표시하며 개정 예정 상태도 표시한다. 요구공학 활동·정보 항목·내용·형식에 관한 범위를 설명한다. | 공식 공개 초록 열람. 유료 본문 전체의 조문 원문 및 세부 문구: not found. 본 보고서는 비공개 조항을 직접 인용했다고 주장하지 않는다. https://www.iso.org/standard/72089.html |
| NASA, Systems Engineering Handbook, NASA/SP-2016-6105 Rev. 2, §4.2 Technical Requirements Definition | 기술 요구사항을 작성·검토·타당성 확인·기준선 설정하는 활동 및 검토 질문 확인. | 공식 웹 본문 열람. https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| NASA, 같은 핸드북, Appendix B–E | 용어, 좋은 요구사항 체크리스트, 요구사항 검증 매트릭스, 타당성 확인 매트릭스 확인. | 공식 웹 본문 열람. https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |
| SEBoK, System Requirements Definition, Tami Katz, Lou Wheatcraft, Mike Ryan | 요구사항 검증과 타당성 확인을 구분하고 요구사항 생성 시 검증 방법·전략·성공 기준을 계획하는 관행을 설명. | 공개 편집형 지식체계, 표준 원문 그 자체는 아님. https://sebokwiki.org/wiki/System_Requirements |
| NASA §2.4 및 §5.3 | 제품의 명세 적합 여부와 의도된 환경·목적 적합 여부의 차이 및 제품 검증 방법. | 공식 웹 본문 및 공개 검색 본문. https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ ; https://www.nasa.gov/reference/5-3-product-verification/ |

### 1.2 네 종류의 V&V

정의는 각 출처의 의미를 보존해 한국어로 옮긴 것이다. 기관에 따라 요구사항 validation의 범위에 작성 품질·검증 가능성 검사도 포함한다. 따라서 단어 하나에 의존하기보다 검사 대상, 참조 기준, 증거를 함께 지정한다.

| 구분 | 검사 대상 | 대조 기준 | 질문 | 예시 증거 | 출처 |
|---|---|---|---|---|---|
| Requirement verification, 요구사항 검증 | 개별 요구사항 및 요구사항 집합 | 조직의 요구사항 작성 규칙·품질 특성·명세 규칙 | 요구사항이 올바른 형태와 구조로 정의되었는가? | 용어·ID·단일성·완전성·충돌 검사, 검증 가능성 검토, 독립 검토 기록 | https://sebokwiki.org/wiki/System_Requirements ; https://sebokwiki.org/wiki/System_Verification |
| Requirement validation, 요구사항 타당성 확인 | 요구사항 및 그 집합 | 이해관계자의 필요, 상위 요구사항, 목표·제약·운용 개념 | 우리가 필요한 것을 제대로 요구했는가? 달성 가능한가? | 원발화 근거, 예시·반례, 필요와 요구의 대조, 타당성·실현 가능성 검토, 이해관계자 확인 | https://sebokwiki.org/wiki/System_Requirements ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| Product verification, 제품 검증 | 실현된 제품·구성요소 또는 해당 단계의 실현물 | 승인된 요구사항·명세·구성 기준선 | 제품을 명세대로 만들었는가? | 시험 관측값, 분석 결과, 검사·시연 보고서 | https://www.nasa.gov/reference/5-3-product-verification/ |
| Product validation, 제품 타당성 확인 | 사용 가능한 실현 제품 | 이해관계자 기대, 사용 목적, ConOps(운용 개념) | 의도된 환경에서 실제 필요한 제품인가? | 대표 사용자의 실제/모사 운용, 목적 달성 평가, 사용자 확인 | https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ |

NASA NPR 7123.1D Appendix A는 요구사항 validation을 명료성, 완전성, 일관성, 개별 검증 가능성 및 상위 목표 추적성을 확보하는 계속적 과정으로 정의한다. 이는 SEBoK의 좁은 의미의 REQ-VER와 REQ-VAL을 일부 함께 포괄하는 용례다. NASA §4.2.1.2.4 역시 작성 형식 확인부터 이해관계자 적합성, 실현 가능성, 검증 가능성까지 여섯 단계로 다룬다. 용어 차이는 서로의 모순이라기보다 검사 범위의 차이로 해석해야 한다. 출처: https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=AppendixA ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/

### 1.3 NASA의 기술 요구사항 검토 질문을 실제 게이트로 바꾸기

NASA §4.2.1.2.4의 순서를 의미상 재구성하면 다음과 같다. 이는 원문을 그대로 복제한 체크리스트가 아니라 프로젝트 적용용 매핑이다.

| NASA 검토 주제 | 우리 팀의 검사 |
|---|---|
| 작성 형식의 적절성 | 의무문·행위 주체·대상·조건·결과·용어 ID가 규칙에 부합하는지 확인 |
| 기술적 정확성 | 상위 필요와 양방향 추적, 가정의 근거, 도메인 사실, 상호 충돌 확인 |
| 이해관계자 만족 | 실제 요청자 또는 권한 있는 대리인이 예시와 반례 및 기준에 동의하는지 확인 |
| 실현 가능성 | 자원·성능·기술·법적 제약으로 볼 때 달성 가능한 후보가 있는지 검토 |
| 검증 가능성 | 제품을 만든 후 독립 증거로 충족 여부를 판정할 방법이 있는지 확인 |
| 중복·과잉 명세 | 중복 의무 및 필요 없는 구현 제약, 다른 요구와의 겹침 확인 |

출처: https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/

**중요:** 정확한 문장이라고 타당한 요구는 아니다. 반대로 타당한 필요라고 바로 검증 가능한 명세도 아니다. 예를 들어 사용자가 “설계도 판이 더 믿을 만했으면 좋겠다”고 말했을 때, “문서마다 최신 날짜를 표시한다”는 요구사항은 검사 가능하지만 실제 관심사가 변경된 코드와 설계 간 불일치라면 부적절할 수 있다. 이 예시는 프로젝트 가설이다. 개념 근거: https://sebokwiki.org/wiki/System_Requirements

### 1.4 설계와 제품 사이의 중간 검사

설계 조각 자체에도 설계 검증(승인 요구에 대한 설계 적합성) 및 설계 타당성 확인(필요에 부합하는 결과를 만들 설계인지)이 있을 수 있다. 이를 REQ-VER나 PROD-VER에 합산하지 않는다. 예컨대 설계 문서에 요구가 할당되었다는 증거는 코드가 그 요구를 충족했다는 증거가 아니다. 설계 전 게이트는 미성숙한 요구로 본 설계를 승인하지 않게 하는 정책이지, 요구 분석에 필요한 개념 스케치·모형·탐색용 프로토타입까지 금지하는 폭포수 모델이 아니다. 근거: https://sebokwiki.org/wiki/System_Verification ; https://sebokwiki.org/wiki/System_Requirements

## 2. 검증 가능성의 구성 요소: 관측, 판정, 조건, 허용 오차

### 2.1 정의 및 필요조건

[표준/권위] NASA Appendix C는 해당 시스템 계층에서 요구사항을 검사·분석·시연·시험할 수 있는지, 충족 여부를 측정할 수 있는지, 성공 기준을 정의할 수 있는지 확인하도록 한다. 주관적 표현에 대해서는 구체적인 의미를 제공하도록 요구하며, 비현실적 또는 과도하게 엄격한 허용 오차도 검토 대상으로 든다. 출처: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/

[제안] 요구사항 r의 버전 v에 대해 다음 계약을 별도 구조로 기록한다.

$$
K(r,v)=(S,C,X,O,M,G,P,A,F,E)
$$

| 기호 | 정확한 의미 |
|---|---|
| S | 대상 시스템·경계·계층·버전 규칙 |
| C | 적용 조건: 선행 상태, 행위자, 데이터 크기·분포, 부하, 운용 모드, 오류 상태, 시간 창, 제외 조건 |
| X | 자극 또는 입력: 실행 가능한 이벤트·입력 집합 및 재현 절차 |
| O | 관측 가능량: 관측 위치, 사건, 출력, 상태 변화, 단위 |
| M | 관측 방법: 증거 취득·정제·집계·보관 방식, 측정기 또는 도구, 분해능과 불확실성 |
| G | 오라클(oracle): 실제 관측과 독립된 기대값 또는 기대 관계의 출처·버전 |
| P | 성공 판정 함수: 비교 연산, 임계값, 허용 오차, 범위, 분모 및 실패/미판정 규칙 |
| A | 필요에 대한 타당성 근거와 권한자의 확인 |
| F | 실현 및 검증 수행 가능성: 자원·시간·기술·위험, 가정과 증거 |
| E | 계획된 증거 레코드 형태: 입력·출력·대상 해시·실행 조건·담당자·판정 추적 정보 |

여기서 verifiable은 단순히 숫자가 있는 상태가 아니다. 주어진 C와 X에서 관측할 O가 있고 M이 그것을 수집할 수 있으며, G와 P에 의해 유한하고 실용적인 판정이 가능한 상태로 정의한다. 가능한 방법이 존재한다는 주장을 근거 없이 승인하지 않는다. 이 정의는 프로젝트 조작적 정의이다. 근거: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://sebokwiki.org/wiki/System_Requirements ; https://swehb.nasa.gov/plugins/viewsource/viewpagesrc.action?pageId=211386475

### 2.2 네 가지 제품 검증 방법 선택

NASA §5.3의 방법 구분을 소프트웨어와 그래프에 적용한다. 요구사항 검증을 수행하는 방식(문서 동료 검토, 정적 검사 등)과 카드에서 선택하는 미래의 제품 검증 방법을 별개로 적는다.

| 방법 | NASA의 취지(요약) | 우리 시스템에서 적합한 경우 | 반드시 남길 증거 | 한계 |
|---|---|---|---|---|
| Inspection, 검사 | 실물·기록·문서 등을 조사 | 그래프 필수 관계·문서 ID·권한 설정·금지 구성 점검 | 대상 스냅샷, 검사 규칙 버전, 결과 및 위반 위치 | 실제 동작이나 성능을 보장하지 않음 |
| Analysis, 분석 | 계산·수학 모형·시뮬레이션 등으로 적합성 평가 | 제약 충족 가능성, 그래프 도달 가능성, 최악 시간 상한, 상태 공간 분석 | 가정, 입력, 분석기·모형 버전, 증명/계산 결과 | 전제가 틀리거나 모델 범위 밖이면 결론이 제한됨 |
| Demonstration, 시연 | 기능이 수행되는 것을 보여 줌; 상세 계측보다 기본 능력 확인 | 작업 요청에서 근거 카드까지 사용 흐름 확인 | 시나리오, 수행 단계, 기대 관측, 화면/행위 기록 | 한 번 성공한 시연은 정량 성능 보증이 아님 |
| Test, 시험 | 통제된 조건에서 상세 관측 자료를 획득 | 실패 주입, 부하·응답시간·정합성·회귀 검사 | 입력, 실행환경, 실제 출력, 독립 기대값, 판정 및 로그 | 시험하지 않은 사례로 일반화할 때 위험 |
| 복합 방법 | 여러 방법을 결합 | 구조적 경로 검사 + 실제 API 시험 + 운영자 확인 | 각각의 근거와 충족 범위 | 동일 실패를 여러 번 세어 충족률을 부풀리지 않음 |

출처: https://www.nasa.gov/reference/5-3-product-verification/ ; https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/

선택 규칙 [제안]: 정적 존재·형식은 검사, 전칭 속성 또는 모델의 계산 가능한 명제는 분석, 사람이 실제 흐름을 수행할 수 있는지는 시연, 데이터·타이밍·오류 처리 등 실행 결과가 필요한 것은 시험을 우선 고려한다. 방법은 관측 결과와 판정 목적에 따라 복수 지정할 수 있다. 품질·위험에 따라 다른 방법을 선택한 근거를 기록한다. 아직 제품이 없더라도 방법과 성공 기준의 초안은 요구사항에 연결한다. 상세 절차는 설계와 시험환경이 구체화되며 변경 관리하에 완성할 수 있다. 근거: https://www.nasa.gov/reference/5-3-product-verification/ ; https://sebokwiki.org/wiki/System_Requirements

### 2.3 오라클: 관측과 판정을 분리하라

Barr, Harman, McMinn, Shahbaz, Yoo (2015), The Oracle Problem in Software Testing: A Survey, IEEE Transactions on Software Engineering 41(5), 507–525, DOI 10.1109/TSE.2014.2372785는 입력에 대한 실행 결과가 옳은지 그른지 구별하는 문제를 오라클 문제로 다루고, 명세·모형·계약·metamorphic testing(입력 변환 간 기대 관계 검사)·인간의 판단 등을 논한다. 출처: https://discovery.ucl.ac.uk/id/eprint/1471263/ ; https://doi.org/10.1109/TSE.2014.2372785

[제안] 관측 O와 오라클 G를 구별한다. O는 실제 관측값, G는 기대 행동의 독립 출처다. 가능한 오라클:

- 승인된 요구사항의 논리식 또는 상태 전이표.
- 외부 표준·검증된 업무 규칙 또는 독립 수기 계산.
- 변경 구현과 다른 방식으로 작성하고 고정한 참조 모형.
- 명시된 업무 규칙이 보장하는 불변량·입력 변환 간 관계. 예: 그래프 표현의 순서를 바꿔도 동일한 관계 집합이어야 한다는 계약.
- 이해관계자가 사전에 라벨링한 판정 사례와 반례. 주관적 판단이 필요하면 누가 어떤 기준으로 판정할지 지정.

오라클 독립성은 작성자 신원 분리만 뜻하지 않는다. 같은 코드 경로를 호출해 얻은 기대값, 변경 구현의 출력으로 갱신한 스냅샷, 동일한 오류 가정을 복제한 두 에이전트는 독립 근거가 아닐 수 있다. 출처(오라클의 종류와 한계): https://discovery.ucl.ac.uk/id/eprint/1471263/

### 2.4 관측 가능성과 식별 가능성의 차이

[제안: 형식화] 가능한 실행 이력 집합을 H, 관측 연산자를 m:H→Y, 요구사항의 진리값을 q:H→{0,1}이라 하자. Y는 관측값의 공간이고 q=1이면 요구가 참이다. 만약

$$
\exists h_1,h_2\in H:\quad m(h_1)=m(h_2)\ \land\ q(h_1)\ne q(h_2),
$$

라면 해당 관측만으로 모든 H에서 q를 정확히 판별하는 함수 f:Y→{0,1}은 존재할 수 없다. 동일 입력 f(m(h1))과 f(m(h2))가 서로 다른 결과를 내야 하기 때문이다. 이는 정의에서 도출한 논리적 반례 조건이지 문헌에서 인용한 성능 수치가 아니다. 적용 근거: https://discovery.ucl.ac.uk/id/eprint/1471263/ ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/

예: 정상 변경과 승인 우회를 통해 동일한 UI 배지가 표시된다면 배지 색만으로 승인 분리를 검증할 수 없다. 실제 승인 이벤트와 접근제어 기록 또는 통제된 우회 시도의 결과가 필요하다. 이력 자체가 존재하지 않으면 나중에 문자열 유사도를 계산해도 원래 증거는 복원되지 않는다. 이 경우 요구사항을 임의로 약화하지 말고 observation gap을 만들고 필요한 계측 또는 별도 검증 작업을 배정한다.

### 2.5 정량 기준과 단위

[제안] 양적 요구사항은 측정 대상, 모집단, 시간 창, 계산법, 단위, 상·하한, 경계 포함 여부를 하나의 계약으로 정의한다. 예를 들어 최대 시간 T_max [s]라면 t_end - t_start [s] ≤ T_max. 시작·종료 사건은 용어집의 event ID로 정의하고 동일 시계인지 지정한다. 평균 요구를 최대값 요구로 또는 그 반대로 바꾸지 않는다.

상대 개선율을 쓰는 경우 기준 B>0, 후보 N, 둘의 단위가 동일하다고 하면 비용 감소율은

$$
I=100(B-N)/B \quad [\%].
$$

B=0이면 정의되지 않으므로 별도 절대 차이 기준 또는 사전 정의한 정책을 적용한다. 백분율 변화와 퍼센트포인트 차이를 구분한다. [제안: 수학적 정의] 응답시간이나 오류율의 분모·부하·제외 조건은 아래 예시처럼 고정한다. 근거: https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/

정량이 아닌 요구도 판정할 수 있다. “승인 주체는 변경 작성자와 달라야 한다”는 참/거짓 관계 명세이며, 숫자 임계값을 억지로 붙일 필요는 없다. 다만 실제 승인 이벤트 전체를 관측할 수 있는지 별도 확인해야 한다. 방법 구분 근거: https://www.nasa.gov/reference/5-3-product-verification/

### 2.6 허용 오차, 측정 불확실성과 판정 규칙

[표준/권위] Joint Committee for Guides in Metrology (JCGM), 2012, JCGM 106:2012, Evaluation of measurement data – The role of measurement uncertainty in conformity assessment, §5.1 및 §8.3.2는 측정 결과와 규정된 요구를 비교해 의사결정을 하고, 허용 한계와 수락 한계를 구분하는 방법을 제시한다. 상한 T_U와 수락 한계 A_U에 대해 guard band 폭은 w=T_U-A_U이고 보수적 수락이면 w>0이다. 출처: https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1773318706539&version=1.18

[제안] 우리 카드에서 대칭 불확실성 범위를 사용하는 간단한 3값 판정 규칙의 예:

- 목표: 실제 측정량 x ≤ T (T는 규정 상한, x와 동일 단위).
- 관측값 y 및 사전에 정의한 확장불확실성 U≥0, 동일 단위.
- PASS: y+U≤T.
- FAIL: y-U>T.
- INCONCLUSIVE: 그 밖의 경우.

U가 해당 범위에 대한 확률적 확장불확실성이라면 위 규칙도 확률적 보장이지 절대적인 진실 판정이 아니다. U의 산정 방법, coverage factor 또는 보장 수준, 적용 조건을 기록한다. 이 3값 분류는 본 프로젝트 제안이고 JCGM이 모든 소프트웨어 측정에 이 규칙을 의무화했다는 뜻은 아니다. 예시로 T=1.00 s, U=0.05 s, y=0.96 s라면 1.01 s>1.00 s이며 0.91 s≤1.00 s이므로 INCONCLUSIVE. 이 값들은 설명용 가상 수치다.

결정론적 그래프 식별자 비교에는 일반적으로 물리 측정 불확실성을 붙이는 대신 ID 동일성, 데이터 완전성, 스냅샷 일치 조건을 확인한다. 요구 허용 오차와 측정 오차, 수치 계산 허용 오차, 검증 판정 여유를 각각 기록한다. 기준선을 나중 결과에 맞춰 바꾸는 것은 요구 변경이며 동일한 시험에서 합격으로 소급하지 않는다. 근거: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012

## 3. 검증 가능성 지표: 무엇을 분모로 세어야 하는가

[제안] 표준에서 우리 팀의 그래프·카드 구조에 그대로 적용할 보편적인 단일 verifiability score, 합격 임계값 및 분모를 지정한 공개 근거는 not found. 아래는 우리의 운영 정의다. NASA Appendix D는 의무문을 고유 ID 및 출처와 함께 검증 매트릭스에 담고, E는 이해관계자 필요 등에 대한 별도의 타당성 확인 계획을 다룬다. SEBoK는 TBD/TBR의 관리 및 요구의 추적성과 초기 검증 계획을 다룬다. 출처: https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://sebokwiki.org/wiki/System_Requirements

### 3.1 요구사항 단위 분모

R_b: 기준선 b에서 해당 설계 범위에 속하는 서로 다른 요구사항 버전의 고정 집합. 동일한 요구사항을 문서에 여러 번 인용해도 한 번 센다. 승인 대기 후보도 해당 게이트 평가 집합에 포함하고 버전 폐기·범위 제외는 이유와 별도 수치를 공개한다. N=|R_b| [개]. N=0이면 비율은 N/A(적용 불가)이며 100%가 아니다. 복합 요구를 원자 의무로 분해하는 경우 분해 전후 분모와 대응 관계를 보존한다.

V(r)=1 iff r의 대상·조건·관측·방법·독립 오라클·판정·검증 수행 가능성이 모두 해당 버전에 대해 증거로 충족되고 미해결 핵심 TBX가 없다. 아니면 0. W(r)=1 iff 작성 품질·일관성·추적 규칙을 통과하고 독립 REQ-VER 검토 기록이 있다. L(r)=1 iff 필요에 대한 추적, 필요 충족 및 실현 가능성의 근거와 권한자의 동일 버전 확인이 모두 있다. D(r)=1 iff 필요한 설계 진입 검사에 통과했다(§7 게이트 참조). 0은 미확인과 실패를 합산한 지표용 값이며 원인 상태를 별도로 집계한다.

$$
C_{\mathrm{verifiable}}=100\frac{\sum_{r\in R_b}V(r)}{N},\quad
C_{\mathrm{reqver}}=100\frac{\sum_{r\in R_b}W(r)}{N}
$$

$$
C_{\mathrm{reqval}}=100\frac{\sum_{r\in R_b}L(r)}{N},\quad
C_{\mathrm{designReady}}=100\frac{\sum_{r\in R_b}D(r)}{N}.
$$

모두 단위 %. 각각은 다른 측면의 성숙도를 나타내며, 임계값을 정하는 근거는 조직 정책이어야 한다. 요구사항 자체가 정량적이지 않더라도 부합 여부를 논리적으로 판정할 수 있으면 V=1이 가능하다. 제품 시험이 아직 수행되지 않았어도 V=1이 가능하지만 PROD-VER=PASS는 아니다.

| 보조 지표 | 식/분모 | 주의 |
|---|---|---|
| 검증 방법 계획률 | 100 × 방법이 근거와 함께 지정된 요구 수 / N | 방법 이름만으로 검증 가능하다고 하지 않음 |
| 독립 오라클 계획률 | 100 × 버전이 있는 독립 기대 근거를 가진 요구 수 / N | 독립성은 근거 경로까지 검사 |
| 이해관계자 확인률 | 100 × 해당 버전에 확인을 기록한 요구 수 / N | 오래된 버전 확인을 재사용하지 않음 |
| 불명확 필드율 | 100 × 미확인 필수 슬롯 수 / 적용되는 필수 슬롯 총수 | N/A는 근거와 승인 후에만 분모 제외 |
| 필수 경로 완결률 | 100 × 모든 해당 단계의 요구 경로를 가진 요구 수 / 해당 단계 대상 요구 수 | 설계 전에는 설계·코드·시험실행 경로를 강제하지 않음 |
| 제품 시험 판정률 | 100 × PASS 또는 FAIL 결과가 있는 제품 검증 의무 수 / 제품 검증 의무 총수 | 실행 횟수·테스트 케이스 수와 요구사항 수를 섞지 않음 |
| 제품 적합 확인률 | 100 × 모든 지정 방법으로 충족이 확인된 요구 수 / 제품 검증 대상 요구 수 | NOT_RUN, INCONCLUSIVE, WAIVED(면제)는 별도 표시 |

출처(지표의 설계 근거, 식 자체는 프로젝트 정의): https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://sebokwiki.org/wiki/System_Requirements

### 3.2 알려진 사실의 기록 완전성은 글자 수와 다르다

[제안] 요구사항 r의 독립적으로 확인된 기록 의무의 집합 K_r를 만든다. K_r는 원발화·권한 있는 결정·참조 명세·계측 정의 등에서 추출한 고유 사실 ID들의 집합이며 작성된 문서로부터 사후 생성하지 않는다. D_r를 해당 문서가 올바르게 진술 또는 명시적 참조하고 있으며 근거도 맞는 K_r의 부분집합으로 정의한다.

$$
C_{\mathrm{knownFact}}(r)=100|D_r|/|K_r|.
$$

|K_r|=0이면 N/A 및 '독립 사실 목록 미구성' 플래그를 반환한다. 잘못된 사실 삽입은 별도의 unsupported assertion 수 및 위반으로 기록한다. 분모는 문서 길이나 문단 수가 아니라 고정된 사실 ID 수다. K_r 자체가 불완전할 수 있어 이 지표가 100%라도 전체 세계에 대한 완전성을 증명하지 않는다. 요구사항 집합의 누락을 찾는 검토는 별도로 수행한다. 근거: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://sebokwiki.org/wiki/System_Requirements

### 3.3 자동 검사기의 검증과 실제 요구 검증 가능성의 구분

검사기 평가용 독립 정답 라벨을 준비하고 단위를 '요구사항-품질 결함 종류 쌍' 또는 '고유 결함 위치' 중 하나로 고정한다. 양성은 결함 존재로 정의한다.

$$
\mathrm{Precision}=\frac{TP}{TP+FP},\quad
\mathrm{Recall}=\frac{TP}{TP+FN},\quad
F_1=\frac{2TP}{2TP+FP+FN}.
$$

TP=실제 결함이며 탐지함, FP=실제 결함이 없으나 경고함, FN=실제 결함이나 탐지하지 못함. 분모가 0이면 해당 지표는 N/A로 보고한다. 0~1 무차원 값이다. 요구사항 검증 가능성 자체의 비율과 혼동하지 않는다. 유형별 수치와 전체 합산(micro: 모든 유형의 TP/FP/FN 합계로 계산), 유형별 점수 평균(macro: 정의 가능한 유형별 점수의 산술평균)을 구분한다. 근거: Femmer et al. (2017)의 검출 정확도 분석, https://arxiv.org/abs/1611.08847

예시(가상): R_b에 요구사항 10개가 있고 방법을 기록한 것이 9개, 완전한 검증 계약이 있는 것이 6개, 그중 확인까지 마친 것이 4개라면 방법 계획률 90%, 검증 가능률 60%, 전부 게이트 통과라고 가정할 경우 설계 진입률 40%이다. 숫자 하나로 이 차이를 없애지 않는다.

### 3.4 표본과 신뢰 수준

[제안] 전칭 요구사항(예: 승인 우회는 절대로 허용되지 않음)의 유한 시험은 시험 범위 내의 증거이며, 모든 가능한 미래 상태에 대한 증명이 아니다. 범위에 맞춰 분석이나 상태 공간 검증을 병행하거나 주장 범위를 축소해 승인받는다. 확률 요구사항에는 모집단·표본추출·시드 또는 부하 분포·관측 수·추정량·신뢰 수준·결측 처리를 기록한다.

독립·동일 베르누이 시행 n회에서 실패 0회인 단순 모형에서 실패 확률 p에 대한 단측 1-α 정확 상한 p_U는

$$
(1-p_U)^n=\alpha,\qquad p_U=1-\alpha^{1/n}.
$$

이는 실패 0회의 확률식을 역산한 수학적 예시이다. α는 유의수준, n은 독립 시행 수, p_U는 무차원 확률. 시뮬레이터의 같은 시드 내 사건이나 상호 의존 요청을 독립 표본으로 세지 않는다. 유한 표본의 통과가 p=0을 증명하지 못함을 보여 주는 용도로 사용한다. 일반적인 분석·시험 계획의 근거: https://www.nasa.gov/reference/5-3-product-verification/ . 이 프로젝트에 적정한 표본수·신뢰수준의 독립 실증 근거: not found.

## 4. 조기 요구사항 검증·타당성 확인에 대한 실증 연구

### 4.1 연구 결과와 근거의 강도

아래 논문은 요구사항 검사, 품질 결함 탐지, 테스트를 통한 의도 구체화 및 AI의 초안 생성/평가를 다룬다. 결과의 단위가 결함 발견, 판정 점수, 실무자 경험 등으로 다르므로 하나의 효과 크기로 합치지 않는다.

| 연구(저자·연도·학술지/학회) | 설계 및 보고 결과 | 직접 지원하는 결론 / 제한 | 원문 URL |
|---|---|---|---|
| Maldonado, Carver, Shull, Fabbri, Dória, Martimiano, Mendonça, Basili (2006), Perspective-Based Reading: A Replicated Experiment Focused on Individual Reviewer Effectiveness, Empirical Software Engineering 11, 119–142 | 요구사항 문서의 관점별 읽기(PBR)와 대조 검사법 비교. 원 실험의 일반 문서 두 개에서는 개인 검사 효과 차이가 유의했으나 NASA 특화 문서 개인 결과는 유의하지 않았다. 복제 실험에서는 ATM 문서 결함 발견률의 방향이 PBR에 유리했으나 p=.143, PG 문서는 체크리스트에 유리한 방향이며 p=.911. 효율도 두 문서 모두 유의하지 않음(p=.107, .51). | 조기 문서 결함 탐지에 관점 분리를 시험할 가치가 있으나 항상 체크리스트보다 우수하다는 결론은 지지되지 않음. 검사 방법과 집단 및 문서가 다름. 제품 성공률 연구가 아님. | https://www.cs.umd.edu/~basili/publications/journals/J101.pdf ; https://doi.org/10.1007/s10664-006-5967-6 |
| Femmer, Méndez Fernández, Wagner, Eder (2017), Rapid quality assurance with Requirements Smells, Journal of Systems and Software 123, 190–213 | 세 산업 환경 및 한 대학 환경의 사례로 Smella 평가. 유형별 평균 precision .59, recall .82. 논문 표에서 합산 precision 293/616≈.48, recall 174/200=.87 (서로 다른 평가 표본); recall 표본 4개 산출물, 16,271 단어. | 정적 검사기가 검토를 지원할 수 있으나 무경고는 무결함이 아니며 냄새 검출은 실제 결함 전체의 검출과 다름. 유형별 편차가 크고 완전한 의미적 검증/타당성 확인의 대체물이 아님. | https://arxiv.org/abs/1611.08847 ; https://doi.org/10.1016/j.jss.2016.02.047 |
| Bjarnason, Unterkalmsteiner, Borg, Engström (2016), A multi-case study of agile requirements engineering and the use of test cases as requirements, Information and Software Technology 77, 61–79 | 3개 기업, 인터뷰 14건 및 포커스 그룹 2건. 테스트를 요구 명세로 활용하는 다섯 변형을 식별. 직무 간 소통과 요구·시험 정렬의 편익, 고객 참여·품질 요구 구체화·수동 판정 편향·맥락 누락 등 도전 보고. | 구체적 예시와 수락 조건이 의사소통을 돕는 산업 근거. 인터뷰 사례의 결과이며 도입의 인과 효과, 정량 절감률 또는 모든 요구에 대한 성공 보장은 아님. | https://lucris.lub.lu.se/ws/files/7711971/TCR_IST_Published.pdf ; https://doi.org/10.1016/j.infsof.2016.03.008 |
| Montgomery, Fucci, Bouraffa, Scholz, Maalej (2022), Empirical research on requirements quality: a systematic mapping study, Requirements Engineering 27, 183–209 | 6개 데이터베이스의 6,905편을 선별해 105편의 1차 실증 연구 분석. 12개 품질 특성과 111개 하위 유형 확인. 품질 개선 기법 연구에 편중되고 근거 기반 품질 정의·평가 연구는 적었다고 보고. | 품질 특성의 중요성을 다루는 실증 분야가 있으나, 하나의 검증 가능성 점수나 임계값을 보편적이라고 주장할 근거는 약함. 이 논문은 2차 연구. | https://link.springer.com/article/10.1007/s00766-021-00367-z |
| Paiva, Canedo, Rocha Filho (2026), From issue titles to requirements: an empirical study of large language models and prompt engineering strategies, Requirements Engineering 31, article 7 | OSS 이슈 제목으로부터 o3-mini 및 DeepSeek R1 계열로 생성한 요구사항 900개, 두 모델×세 프롬프트. 인간 평가자 5명이 층화 표본 50개를 검토. DeepSeek R1 expert 프롬프트의 검증 가능성 점수 개선(평균 4.37/5, Kruskal–Wallis H=7.84, p=.020), 그러나 단일성 저하(평균 3.95/5). 정성 분석에서 원문에 없는 추측성 구체화 확인. | 채팅 요청→요구 초안에 직접 관련. 1–5점의 텍스트 중심 verifiability 평가는 실제 계측·운영 환경·이해관계자 확인을 검증하지 않음. 실현 가능성과 필요 일치 등은 문맥 부족으로 이 평가에서 제외됨. | https://link.springer.com/article/10.1007/s00766-026-00462-z |

### 4.2 효과를 해석할 때 특히 중요한 차이

**PBR**: 원 연구와 복제의 불일치는 관점 분리가 의미 있는 경우와 단순 역할 복제가 되는 경우를 구별해야 함을 시사한다. 서로 다른 결함을 발견하는 관점이 필요하다. 프로젝트 적용은 작성자, 반례·시험 설계 검토자, 이해관계자 관점 검토자를 분리하되, 실제 결함의 중복 탐지율과 새 결함 발견량을 측정하는 방식으로 시험한다. 모델 세 개의 찬성표를 독립 증거로 취급하지 않는다. 출처: https://doi.org/10.1007/s10664-006-5967-6

**Smella**: 논문에서 precision·recall의 분모가 요구사항 전체가 아니라 결함 경고와 실제 검출 대상임에 주의한다. 정적 경고 탐지는 '가능한 문제가 있다'는 신호다. 불명확 용어와 비교급을 경고하는 자동 규칙과 필수 슬롯이 없으면 차단하는 결정론적 규칙을 구분한다. 전자는 검토 대기, 후자는 명백한 구조 결함일 때 게이트 차단으로 운용한다. 출처: https://arxiv.org/abs/1611.08847

**테스트를 요구 명세로 사용**: Bjarnason 등의 연구에서는 테스트 중심 명세가 문서와 시험을 연결하는 장점이 있지만, 문맥 부족으로 변경 영향도 파악에 어려움이 생기고 복잡한 품질 요구에는 적절한 테스트 설계가 어렵다는 결과가 있다. 고객 인증용 시험 집합의 불완전성으로 고객 문제의 다수를 놓친 사례도 보고한다. 따라서 의도·가정·예시·판정 계약·시험 구현을 서로 연결하되 동일 노드로 합치지 않는다. 출처: https://lucris.lub.lu.se/ws/files/7711971/TCR_IST_Published.pdf

**LLM 평가**: Paiva 등의 논문은 측정 가능해 보이는 문장을 생성하는 능력과 문맥적으로 타당한 요구사항을 만들 수 있는 능력이 다름을 보여 준다. 텍스트 점수 개선을 설계 진입률 향상으로 해석하면 안 된다. 전문가 역할 프롬프트가 임의의 구현 조건이나 수치를 보탤 수 있으므로, 원발화에 없는 정보는 자동 확정하지 말고 제안/TBR로 보관한다. 해당 연구의 검증 가능성 점수는 1~5 순서형 척도이며, 점수가 4.37이라는 사실은 요구사항의 87.4%가 실제 검증 가능하다는 뜻이 아니다. 출처: https://link.springer.com/article/10.1007/s00766-026-00462-z

### 4.3 더 직접적인 질문에 대한 증거 공백

| 찾은 질문 | 조사 판정 |
|---|---|
| 설계 전에 완성한 V&V 카드가 AI 중심 소규모 팀에서 장기적인 재작업 비용을 얼마나 줄이는가? | not found — 위 연구는 해당 환경과 동일한 개입의 인과 효과를 측정하지 않았다. |
| 사람 한 명이 마지막에만 검토하는 AI 에이전트 팀에서 요구 타당성이 몇 % 보장되는가? | not found — 권한자 확인 및 미확인 상태 기록을 제안하되 보장 수치 없음. |
| 검증 가능률을 몇 % 이상으로 설정하면 제품 성공을 보장하는가? | not found — 본 보고서의 게이트 기준은 정책 제안, 실증 보장 아님. |
| 모든 비기능 요구에 적합한 자동 오라클과 표준 임계값이 있는가? | not found — 오라클 유형별 한계 및 사용 문맥에 따른 기준 설정 필요. https://discovery.ucl.ac.uk/id/eprint/1471263/ |
| ISO/IEC/IEEE 29148:2018의 유료 본문 세부 조문 및 원문 문구 전체 | not found — 공식 초록과 NASA·SEBoK의 공개 지침으로 본 보고서의 정의를 확인. https://www.iso.org/standard/72089.html |
| 국제표준이 지정한 AI 전용 요구사항 V&V 카드, 필드별 점수, 자동 승인 프로토콜 | not found — §7은 독자 설계 제안. |

[논쟁/한계] 조기 검토를 권장하는 공식 지침과 조기 검토의 평균적인 경제 효과가 실험적으로 확립되었다는 주장은 구별한다. 이번 검색에서는 보편적인 '초기 발견은 N배 저렴하다'는 수치의 직접 근거를 확인하지 못했으므로 사용하지 않는다. 출처: https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://link.springer.com/article/10.1007/s00766-021-00367-z

## 5. 발화에서 관측 방법·오라클·조건·타당성 확인을 도출하는 절차

[제안] 에이전트는 한 번의 문장 재작성으로 요구사항을 확정하지 않고 다음 순서로 실행한다. NASA의 기술 요구사항 정의, SEBoK의 검증 계획 조기 작성, 산업 테스트 명세 사례 및 오라클 연구에 근거한 조합이다. 출처: https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://sebokwiki.org/wiki/System_Requirements ; https://doi.org/10.1016/j.infsof.2016.03.008 ; https://discovery.ucl.ac.uk/id/eprint/1471263/

| 순서 | 작업 | 작성 결과 / 종료 조건 |
|---|---|---|
| 1 | 원발화 보존 | 원문 ID, 정확한 구절 위치, 발화자·시간·문맥 참조 |
| 2 | 필요와 제안 분리 | 해결하려는 문제, 기대 효과, 필수 제약, 제안된 해결책, 불확실한 해석 |
| 3 | 용어 해결 | 대상·행위자·상태·사건·측정량을 용어집의 고유 ID와 버전에 연결 |
| 4 | 원자 의무 작성 | 조건에서 시스템 주체가 해야 할 결과; 구현 방식은 정당한 제약인 경우만 포함 |
| 5 | 관측 설계 | 어디서 어떤 사건/상태/데이터를 얻어 무엇을 측정할지; 관측의 존재 근거 또는 계측 필요 |
| 6 | 오라클 설계 | 승인 규칙, 독립 기대 데이터, 참조 모형, 불변량, 권한자 판단 중 적합한 방식 |
| 7 | 판정 설계 | 정상·경계·반례, 임계값과 출처, 단위, 오차, 분모, 결측·실패 처리, 방법 |
| 8 | 타당성·실현 가능성 검토 | 상위 필요 및 다른 요구의 충돌, 기술·자원·권한 제약, 이해관계자 예시 확인 |
| 9 | 독립 검토 및 기준선 | 작성자 아닌 검토자와 권한자 확인. 버전 고정 및 설계 입력 승인 여부 기록 |

### 5.1 요구사항과 수락 조건 문형

[제안] 의무문:

> [정의된 조건]에서 [시스템/역할]은 [관측 가능한 결과]를 [명시된 성능/제약]에 맞게 제공해야 한다.

요구사항 옆에 둔 수락 조건:

> Given [고정된 초기 상태, 데이터, 부하, 환경], When [행위/자극], Then [독립적으로 정의된 기대 결과 또는 관계], 판정 [비교식·경계·예외]. 관측 [증거 수집 방식]. 실패 또는 관측 불능일 때 [규칙].

문형 자체가 타당성을 보장하지 않는다. 성공 조건은 요구의 일부를 설명하는 예시인지, 완전한 논리 계약인지 구분한다. 정상 시나리오 한 개만으로 전 범위 의무를 증명하지 않는다. 근거: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://lucris.lub.lu.se/ws/files/7711971/TCR_IST_Published.pdf

### 5.2 임계값 도출 순서

[제안] 아래 순서에 따라 출처를 찾고 기록한다. 출처가 없으면 TBD, 출처가 있으나 적용성이나 수치가 미확정이면 TBR로 둔다. 출처의 우선순위는 강제 제약이 있는지, 실제 사용자 필요를 충족하는지, 검증 가능한지에 따라 조정한다.

1. 적용되는 법규·외부 표준·계약의 한계가 실제로 존재하는지 검토.
2. 이해관계자 업무 허용치: 의사결정 시점, 실패의 결과, 허용할 수 있는 오류나 지연.
3. 기존 기준선 실측과 허용 가능한 개선/회귀 폭: 동일 조건 및 동일 정의로 비교.
4. 타 시스템 제약 또는 성능 예산을 분배하고 상위 요구와 일관성 확인.
5. 독립적인 계산·모형·프로토타입으로 실현 가능성과 관측 가능성 확인.
6. 의미 있는 경계 사례, 측정 오차와 위험에 따른 판정 여유를 검토하고 권한자의 확인을 받아 고정.

NASA Appendix C는 비현실적 성능과 지나치게 엄격한 허용 오차를 확인하도록 하고, §4.2는 성능 척도를 효과성 척도에서 도출하는 관계를 설명한다. 출처: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/

### 5.3 예시 A — 설계 조각과 코드의 추적 경로

원발화(가상): “요청을 누르면 무엇을 결정했고 어디를 고쳤고 무엇으로 검증했는지 바로 확인되게 해 줘.”

필요 후보: 검토자가 동일 요청의 실제 근거를 찾아 채택 여부를 결정할 수 있어야 한다. ‘바로’가 화면 전환 횟수인지 시간인지 미확정이다.

R-TRACE@1 초안: 채택 판단 대상인 변경에 대해 시스템은 동일 요구사항 버전에서 결정·설계 조각·코드 변경·시험 결과로 연결되는 승인된 유형의 경로와 각 근거의 식별자를 제시해야 한다. 누락된 필수 관계는 명시적으로 표시해야 한다. 실제 의무의 단일성 정책에 따라 누락 표시 의무는 별도 R-TRACE-GAP으로 분리하고 링크할 수 있다.

| 카드 요소 | 제안값 |
|---|---|
| 관측 | 고정 그래프 스냅샷에 대한 질의 결과의 고유 노드 ID와 버전, 렌더링된 결과, 누락 플래그 |
| 방법 | 분석/검사: 경로 질의 및 기준 규칙 대조. 시험: 정상·누락·다른 버전·잘못된 간선 fixture 입력 후 API 및 UI 관측 |
| 오라클 | 작성자가 아닌 검토자가 사전에 동결한 관계 fixture와 기대 노드 집합, 허용 간선 유형 목록 |
| 판정 | 각 fixture i에 실제 반환 ID 집합 A_i와 기대 집합 E_i가 정확히 일치(A_i=E_i); 기대 누락 플래그 일치. 같은 이름의 타 버전 연결은 FAIL |
| 적용 조건 | 채택 평가에 필요한 그래프 범위, 설계/코드/시험 존재 시점, 권한, 스냅샷 ID; 변경 없는 환경의 fixture |
| 성공 기준 미확인 | UI 응답시간 T_max는 TBD; 실제 사용자의 “바로” 의미도 TBR. 임의 초 단위 지정 금지 |
| 타당성 확인 | 정상 요청, 이전 버전 섞임, 관계 누락을 보여주고 실제 채택 판단을 지원하는지 권한자가 확인. 현재 상태는 PENDING |

이 표의 기대 동작은 제안이지 이미 승인된 내부 요구가 아니다. 시험의 A_i=E_i는 fixture 범위만 보장하며 실제 모든 개발 기록의 의미적 정합성을 증명하지 않는다. 근거: https://www.w3.org/TR/sparql11-query/ ; https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://discovery.ucl.ac.uk/id/eprint/1471263/

### 5.4 예시 B — 작성자와 승인자의 분리

원발화(가상): “변경 만든 에이전트가 자기 변경을 채택하지 못하게 해.”

R-SOD@1 초안: 시스템은 채택 권한을 가진 주체가 요청할 때만 채택을 기록하며, 해당 변경을 작성한 주체와 동일한 주체의 채택은 거부해야 한다. 권한 승인 의무와 작성자 분리 의무는 두 원자 요구로 분리 가능하다.

변경 c의 작성 책임 주체 집합 Maker(c), 채택 사건 a의 권한 있는 책임 주체 approver(a), 대상 변경 change(a)=c라고 정의한다. 프로젝트의 후보 불변량:

$$
\forall a\in A_{\mathrm{adopt}}:\ \mathrm{approver}(a)\notin\mathrm{Maker}(\mathrm{change}(a)).
$$

A_adopt는 성공적으로 기록된 채택 사건 집합이다. 이를 검사하는 것과, 우회 시도가 실제로 모두 거부되는지 제품 시험하는 것을 구분한다. 분모가 0이면 위반이 관측되지 않은 것일 뿐 운영상 분리 기능이 증명된 것이 아니다. 동일 에이전트의 별칭, 서비스 계정, 재시도, 프록시 승인, 작성자가 직접 데이터베이스를 수정하는 경로를 검토한다. 승인 가능한 역할과 actor ID의 동일성 규칙은 사전 정의해야 한다. 접근 권한·작성자 기록의 신뢰성과 운영 범위는 아직 미확인 가정이다.

오라클: 권한 정책과 독립 검토자가 확정한 양성/음성 접근 사례. 관측: 인증 주체 ID, 변경 버전, 승인 이벤트와 영속 저장소의 결과. 검사(관계), 분석(권한 경로), 시험(직접 호출 및 거부 후 상태 불변) 조합. 이해관계자 확인 질문: “누가 변경 작성 책임자이며 위임 승인은 허용되는가?” 권한 없는 에이전트가 만든 사람 동의 기록은 승인이 아니다. 이 규칙은 사용자 요청을 반영한 내부 정책 제안이며 NASA가 동일 계정 비교를 의무화한다는 뜻은 아니다. 개념 근거: https://www.nasa.gov/reference/5-3-product-verification/ ; https://sebokwiki.org/wiki/System_Requirements

### 5.5 예시 C — 사용자가 “빠르게”라고 말했을 때

원발화(가상): “그래프를 자동 갱신하고 설계도 판을 빠르게 보여 줘.”

R-LAT@1 초안: 정의된 대상 그래프 및 부하에서, 사용자 갱신 요청의 수신부터 새로운 스냅샷의 상태·근거 표시가 완료될 때까지의 지연시간에 대해 합의한 상한을 만족해야 한다. 자동 갱신 여부는 별도 기능 의무.

가령 95번째 백분위수를 택하는 경우 [제안], 성공/실패 요청 처리 정책에 따라 정해진 모집단에서 얻은 n개의 유효 지연시간 표본을 오름차순으로 정렬한 t_(1),...,t_(n) [s]에 대해 nearest-rank 방식으로

$$
Q_{0.95}=t_{(\lceil0.95n\rceil)}.
$$

n>0일 때 정의되며, ⌈·⌉는 올림. 판정은 Q_0.95≤T_95 및 별도 실패율 제한으로 설계할 수 있다. 0.95는 단지 예시 선택이며 실제 합의치가 아니다. 수신 후 타임아웃이나 오류가 난 요청을 조용히 제외하지 않는다. 사전 정의한 시간 초과 값을 적용하거나 실패율에 반영하는 정책을 확정한다.

카드의 미확인 필드: 대상 그래프 규모=TBD, 동시 요청 수=TBD, 데이터 저장소 상태·캐시 구분=TBD, T_95=TBD, 요구자가 실제 지연의 시작과 끝으로 기대하는 사건=TBR, 시험 반복 설계=TBD. 요구가 검증 가능하다는 판정은 이들이 해소되기 전에는 보류. 근거: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://sebokwiki.org/wiki/System_Requirements

### 5.6 예시 D — 알려진 사실 누락 없이 기록하기

원발화(가상): “설계 기록이 완전한지 판단할 때 긴 글을 잘 썼다고 통과시키지 마.”

R-FACT@1 후보: 해당 단계의 고정된 기록 의무 목록에 대해 모든 적용 가능한 확인 사실에 근거 링크가 있고, 아직 확인되지 않은 필수 정보는 미확인으로 명시되어야 한다. 별도의 요구로 근거 없는 사실을 확정 상태로 기록하지 못하게 한다.

관측: 단계별 사실 목록 K_r, 문서 조각의 assertion ID 및 연결, 각 근거의 내용과 버전. 판정: §3.2 C_knownFact 및 필수 미해결 정보의 명시 여부. 모든 확인 사실의 반영을 의무화하는 경우 C_knownFact=100%를 필요조건으로 제안할 수 있으나 K_r가 비어 있거나 작성 문서에서 역산된 경우 통과시키지 않는다. 독립적인 근거 추출 결과와 사람이 확인할 샘플을 함께 보존한다. 문장 수·토큰 수는 완전성의 오라클이 아니다. 개념 근거: https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://link.springer.com/article/10.1007/s00766-021-00367-z

## 6. 실패 모드와 반대 조건

| 실패 모드 | 사례(프로젝트 가상) | 방지/차단 규칙 [제안] | 근거 |
|---|---|---|---|
| 관측 불능 | 실제 의사결정 개선을 측정하겠다고 했지만 확인된 의사결정 기록이 없음 | 목표를 보존하고 관측 설계 또는 별도 계측 작업 발행. 근거 없이 PASS 금지 | https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ |
| 대리 지표 오용 | 링크 수가 늘었으므로 추적성이 좋아졌다고 판단 | 필요한 경로의 정확성·버전·업무 의도 확인과 별도 지표 유지 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 달성 불가능한 임계값 | 모든 그래프 규모에서 상수 시간 응답, 외부 호출까지 무조건 즉시 완료 | 현실적 운용 범위·자원과 실현 가능성 확인; 제약 충돌 시 결정 대기 | https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ |
| 순환 수락 조건 | “올바른 답변은 에이전트가 올바르다고 표시한 답변” | 독립적인 기대 결과/업무 규칙 및 실패 반례. 구현 출력으로 정답 생성 금지 | https://discovery.ucl.ac.uk/id/eprint/1471263/ |
| 숫자 꾸며 넣기 | 사용자가 빠르게라고 했는데 AI가 200 ms를 임의 확정 | 제안값과 승인값 구분, 출처·승인 없는 임계값 TBD/TBR | https://link.springer.com/article/10.1007/s00766-026-00462-z |
| 통과 사례에만 최적화 | fixture 몇 개를 통과했으므로 전체 시스템에서 항상 성립한다고 주장 | 대상 범위 및 미검증 사례 명시, 경계·음성·예외·분석 보완 | https://www.nasa.gov/reference/5-3-product-verification/ |
| 오라클의 공통 원인 오류 | 리뷰 에이전트와 작성 에이전트가 같은 잘못된 모델/가정 사용 | 근거 경로와 오라클 독립성 검토, 필요하면 외부 사실/사람 판정 | https://doi.org/10.1007/s10664-006-5967-6 ; https://discovery.ucl.ac.uk/id/eprint/1471263/ |
| 문장 검사에 의한 허위 확신 | 모호 용어 경고가 0개이므로 모든 필요가 만족됨 | 문장 검사와 문맥·타당성 확인 분리 | https://arxiv.org/abs/1611.08847 |
| 분모 변경 | 실패한 요구·미실행 시험을 분모에서 제외 | 스냅샷 기준선과 제외 사유 기록. 0분모는 N/A | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ |
| 허용 오차와 정확도 혼동 | 측정기 분해능보다 작은 허용 오차를 약속 | 요구 오차와 측정 불확실성 분리, 경계 미판정 정책 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| 채택 상태와 제품 동작 혼동 | 승인 기록이 있어 요구사항이 구현됐다고 결론 | REQ-VER/REQ-VAL/PROD-VER/PROD-VAL 각 증거 분리 | https://sebokwiki.org/wiki/System_Requirements ; https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ |
| 사후 기준 이동 | 시험 실패 뒤 임계값을 완화하고 기존 시험을 PASS 처리 | 기준 버전 변경, 영향 재평가, 재실행 또는 동일 원시 자료에 대한 새로운 판정 기록 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 지나친 사전 확정 | 설계를 탐색해야 검증 방법을 알 수 있는데 상세 시험절차 완성까지 강제 | 탐색은 허용, 범위 제한 및 결과 미승인 기록. 검증 전략·핵심 성공 기준의 성숙 여부로 본 설계 진입 판단 | https://sebokwiki.org/wiki/System_Requirements ; https://www.nasa.gov/reference/5-3-product-verification/ |

NASA §4.2.1.2.5의 MOE(Measure of Effectiveness: 이해관계자의 목적 관점 효과성 척도), MOP(Measure of Performance: 의도된 환경에서 시스템이 보여야 할 기술 성능 척도), TPM(Technical Performance Measure: 구현 중 추적하는 중요 기술 성능 척도) 관계는 대리 지표 혼동을 막는 데 유용하다. 다수의 정량 MOP가 하나의 MOE를 지원할 수 있지만 MOP 충족 자체가 MOE 충족을 자동으로 증명하는 것은 아니다. 출처: https://www.nasa.gov/reference/4-2-technical-requirements-definition/

우리 예시에서 MOE는 ‘검토자가 실제로 근거를 확인해 올바른 채택 결정을 내리는가’, MOP 후보는 근거 경로 정확도·누락 보고·응답시간 등이다. TPM 후보는 개발 중 경로 무결성 결함 수·지연시간 추세 등이다. 링크 수, 테스트 수, 녹색 배지 수는 독립적으로 타당성이 확인되기 전에는 MOE 대신 사용하지 않는다. [제안] 이 지표와 실제 인간 판정 품질 사이의 실증 상관·인과 효과: not found.

## 7. 설계 전 요구사항 V&V 카드: 실행 가능한 제안

### 7.1 필드 구조

NASA Appendix D/E 매트릭스 및 SEBoK의 초기 검증 전략·TBX 관리에서 출발하되, 에이전트가 확인 가능한 원자 필드로 정규화한다. 아래는 프로젝트 전용 카드 스키마로서 표준의 원문 템플릿이 아니다. 출처: https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://sebokwiki.org/wiki/System_Requirements

| 필드 | 형식과 의미 | 필수/차단 조건 |
|---|---|---|
| requirementId, revision, contentHash | 안정 ID, 버전, 승인 대상 내용 해시 | 모두 필수 |
| sourceUtteranceRef, sourceSpan | 원발화 IRI 및 위치, 원래 버전 참조 | 원발화/상위 근거 없으면 차단 |
| needRef, parentRequirementRefs, rationale | 해결하려는 필요 및 상위 의무, 도출 이유 | 최상위 필요는 parent N/A 가능, 이유 필요 |
| stakeholderRef, decisionAuthorityRef | 이해관계자 ID와 승인 권한 근거 | 권한 미확인 시 REQ-VAL 차단 |
| statement, obligationKind, subjectRef, scopeRef | 의무문, 종류, 주체 및 경계 | 품질 검사 대상 |
| glossaryRefs | 용어 IRI 및 버전, 동음이의어 해소 | 판정 관련 용어 미정 시 차단 |
| applicability, preconditions, stimulus, domain | 적용 범위, 초기 상태, 입력/자극, 모집단 | 중요 조건 미정 시 차단 |
| observables | 관측량/사건, 위치, 단위, 접근성 | 실현 가능한 취득 경로 또는 승인된 계측 계획 필요 |
| observationMethod | 취득 절차·도구·수집 범위·정제·집계·저장 | 핵심 취득 방식 부재 시 차단 |
| verificationMethods | Inspection/Analysis/Demonstration/Test 및 복수 방법의 분담 | 모든 원자 의무에 적어도 하나의 적합 방법 |
| oracleRef, oracleProvenance | 독립 기대값/관계의 참조 및 유래·버전 | 부재·순환 의존 시 차단 |
| successPredicate | 비교식, 논리식, 허용 범위, 경계 포함, 합격/불합격/미판정 | 핵심 값 미정 시 차단 |
| units, denominator, samplingPlan, missingPolicy | 단위, 분모, 표본 계획, 실패·결측 처리 | 해당되는 항목에 UNKNOWN 있으면 차단 |
| tolerance, uncertainty, decisionRule | 허용치, 불확실성, 판정 규칙 | 정량 판정에 해당되면 필수; N/A에는 이유 |
| thresholdProvenance | 임계값 근거(표준·실측·의도·결정)와 유효 조건 | 임의 수치 확정 금지 |
| positiveExamples, negativeExamples, boundaryCases | 정상·반례·경계와 기대 결과 | 대상의 유형·위험에 맞춰 정의; 미정은 사유 기록 |
| feasibilityEvidenceRefs | 달성 및 검증 자원 가능성 근거·가정 | 중대한 실현 불가/미확인 차단 |
| validationEvidenceRefs | 의도 대조, 시나리오 확인, 대안·반례 확인 | 요구사항 버전별 근거 |
| stakeholderConfirmation | 권한자, 확인 대상 해시, 결정, 조건, 시간, 확인 출처 | 없거나 다른 버전이면 REQ-VAL PENDING/STALE |
| authorRef, independentReviewerRef | 작성 책임자와 독립 검토 책임자 | 동일 책임자 자기 승인 차단 |
| reqVerificationStatus, reqValidationStatus | 각각의 판정 및 근거 | 별개 상태 유지 |
| plannedProductVerificationRefs, plannedProductValidationRefs | 향후 제품 증거 계획, 책임자 | 실제 결과와 구분 |
| unknowns | 필드별 상태, 이유, 필요한 작업, 담당, 해결 예정 시점 | 중요 미확인 항목은 차단 |
| dependencies, conflicts, impactScope | 관련 요구 버전 및 충돌 여부 | 중대 충돌 미해결 시 차단 |
| gateDecision, gateEvidenceRefs, supersedes | 설계 진입 결정, 판정 근거, 이전 버전 | 권한 및 정확한 버전 결속 |

### 7.2 미확인 정보를 다루는 규칙

NASA Appendix C와 SEBoK는 TBD(To Be Determined/Defined, 값 미정), TBR(To Be Resolved, 확정되지 않은 후보·해결 과제)와 책임자를 통한 해소를 설명한다. 출처: https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://sebokwiki.org/wiki/System_Requirements

[제안] 카드에서 사실의 상태를 다음과 같이 엄격하게 분리한다.

| 상태 | 정의 |
|---|---|
| KNOWN | 근거가 확인되고 해당 범위에 적용되는 값 |
| TBD | 값 또는 정의가 없음 |
| TBR | 후보값 또는 해석은 있으나 적용 근거·확인·충돌 해결이 미완료 |
| N/A | 해당 필드가 적용되지 않는 이유가 있고 확인됨 |
| CONFLICT | 서로 양립할 수 없는 근거/값이 존재 |
| STALE | 참조한 근거 또는 승인 대상의 버전이 변경되어 재검토 필요 |

각 미확인 레코드는 fieldId, state, proposedValue(있을 때만), reason, evidenceNeeded, owner, dueOrMilestone, criticality, resolutionRef를 가진다. KNOWN은 LLM의 자신감 표현이 아니라 근거 확인의 결과다. 출처를 찾지 못했으면 reason에 'not found'를 기록한다. 빈 문자열, null, 숫자 0, N/A를 서로 치환하지 않는다. 약한 에이전트는 승인된 사실을 복사하거나 단위·ID를 표준 형태로 정규화할 수 있지만 추정치를 KNOWN으로 승격하지 않는다.

### 7.3 카드의 실제 작성 예(구조화 데이터)

가상의 R-TRACE@1. 아래는 YAML 스타일 의사 레코드이며 기존 저장소의 스키마와 호환 검증한 코드는 아니다.

    requirementId: R-TRACE
    revision: 1
    contentHash:
      state: TBD
      reason: canonical serialization not yet fixed
    sourceUtteranceRef: illustrative:U-001
    needRef: illustrative:N-audit-decision
    statement: 채택 판단 대상 변경의 근거 경로와 해당 버전을 제시해야 한다.
    glossaryRefs:
      - illustrative:term/requirement
      - illustrative:term/adoption
    scopeRef: illustrative:scope/adoption-review
    observables:
      - returnedNodeIds
      - returnedRevisions
      - explicitMissingEvidence
    observationMethod:
      state: TBR
      proposedValue: fixed snapshot query + UI observation
      evidenceNeeded: actual graph and interface schema
    verificationMethods:
      - Inspection
      - Analysis
      - Test
    oracleRef:
      state: TBD
      evidenceNeeded: independent reviewed fixture and expected nodes
    successPredicate:
      state: TBR
      proposedValue: returned ID-version set equals expected set per fixture
    denominator:
      state: TBR
      proposedValue: all fixed fixture cases, report N and all missing outcomes
    tolerance:
      state: N/A
      reason: proposed fixture identity comparison is exact
    stakeholderConfirmation:
      state: TBD
      evidenceNeeded: authorized confirmation of intended workflow and scope
    authorRef: illustrative:agent/drafter
    independentReviewerRef:
      state: TBD
    reqVerificationStatus: PENDING
    reqValidationStatus: PENDING
    plannedProductVerificationStatus: NOT_RUN
    plannedProductValidationStatus: NOT_RUN
    unknowns:
      - fieldId: threshold.responseLatency
        state: TBD
        reason: "바로"의 시간 기준 미확인
        owner: requirements-owner
        criticality: blocking-for-latency-requirement
        evidenceNeeded: stakeholder decision or operational measurement
      - fieldId: oracleRef
        state: TBD
        reason: 독립 fixture 없음
        owner: verification-reviewer
        criticality: blocking
    gateDecision: BLOCKED

예시의 N/A는 ID 동등 비교의 허용 오차에만 해당하며 데이터 자체의 완전성/무결성 문제가 사라진다는 뜻은 아니다. 시간 성능이 독립 요구로 분리되면 시간 TBD가 경로 기능의 설계까지 반드시 차단하는지 영향 범위에서 판단한다. 반면 독립 오라클 미정은 해당 경로 기능의 게이트를 차단한다.

### 7.4 게이트 상태 및 논리

[제안] 상태 기계:

CAPTURED → DRAFT → REVIEW_PENDING → DESIGN_READY → DESIGN_IN_PROGRESS → IMPLEMENTED → PRODUCT_VERIFIED → ADOPTED

이는 간단한 대표 진행 상태이고 PROD-VAL과 PROD-VER는 병행·반복될 수 있으므로 개별 V&V 결과 상태는 별도 필드로 관리한다. 채택에 필요한 제품 검증/타당성 확인을 충족해야 ADOPTED가 되도록 한다.

게이트의 입력:

- H: 현재 버전·해시 일치.
- W: 작성 품질 및 집합 수준 충돌 검사와 독립 검토 통과.
- V: 검증 가능성 계약 통과(§3 정의).
- L: 필요·제약·실현 가능성 및 권한자 확인 통과(§3 정의).
- B: 이 요구와 설계 범위에 영향을 주는 차단 TBX 또는 미해결 충돌 존재.
- I: 작성자와 승인자 분리 및 오라클 근거 독립성 정책 통과.

각 값은 Boolean이며 아직 확인되지 않은 조건은 게이트 평가에서 참으로 취급하지 않는다.

$$
\mathrm{DESIGN\_READY}(r,v)=H\land W\land V\land L\land \neg B\land I.
$$

임계 조건을 가중 평균으로 상쇄하지 않는다. 예컨대 모든 필드 중 95%를 채웠어도 독립 오라클이 빠지면 해당 요구는 차단한다(95%는 가상 예). 이 식은 프로젝트 정책이며 국제표준의 수식이 아니다. 근거: https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://sebokwiki.org/wiki/System_Requirements

| 차단 코드 | 의미 | 해결 조치 |
|---|---|---|
| B01 | 원발화·필요·권한자 미확인 | 원문과 결정 근거 조회, 권한자 확인 대기 |
| B02 | 주체·대상·용어·범위 모호 | 용어 ID 해소, 범위/원자 의무 재작성 |
| B03 | 관측 가능량 또는 계측 경로 없음 | 관측 계획/계측 요구 생성, feasibility spike |
| B04 | 독립 오라클 또는 합격 판정 규칙 없음/순환 | 독립 fixture·업무 규칙·참조 결과 준비 |
| B05 | 핵심 임계값·단위·분모·결측·조건 미정 | 근거 찾아 제안, 결정 필요 사항 등록 |
| B06 | 달성 불가능 또는 검증 수행 불가능 | 상위 요구 재협상, 자원·위험 검토 |
| B07 | 의미·상위 필요·다른 요구 간 충돌 | 충돌 근거와 대안 결정 기록 |
| B08 | 독립 승인자 없음 또는 동일 주체 자기 승인 | 권한 있는 다른 검토자/인간에게 이관 |
| B09 | 승인과 현재 요구 버전 불일치 | 영향 분석 후 재검토 |
| B10 | 그래프 스냅샷/증거의 신뢰 또는 완전성 결함 | 출처 및 버전 복구, 재검사 |

판정 상태는 PASS, FAIL, PENDING(근거/행동 미완료), INCONCLUSIVE(관측·검토를 수행했으나 결론 없음), STALE, NOT_RUN, WAIVED(권한 있는 면제/예외 승인) 등으로 기록한다. 면제는 통과로 집계하지 않는다. 설계 단계에서 검증 도구·상세 구현 선택이 남아 있더라도 독립적인 확인 전략을 수립할 수 있다면 비핵심 TBD를 남길 수 있다. 단, 해결 책임자·시점·범위·영향을 기록한다. 미확정 핵심 요구에 의존하는 본 설계 대신 되돌릴 수 있는 탐색/개념 검토만 예외적으로 진행한다. 근거: https://sebokwiki.org/wiki/System_Requirements ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/

### 7.5 사람을 마지막에 두는 팀의 운영

[제안] 사람 한 명을 계속 호출하는 방식 대신 검토 배치를 사용한다.

- 수집/작성 에이전트: 채팅에서 필요와 초안 추출, 근거·용어·unknown 등록.
- 규칙 검사기: 형식, 필수 슬롯, 버전, 간선 유형, 수치·단위, 자기 승인 위반 점검.
- 독립 검토 에이전트: 의도 오해·누락·반례·오라클 순환·실현 가능성에 대한 이의 기록.
- 인간 감독자: 권한 있는 의도 확인 및 상충 선택, 임계값·위험·면제에 관한 의사결정. 준비된 카드와 핵심 반례만 묶어 보고 결정.
- 제품 개발 에이전트: 승인된 범위에서만 본 설계·구현 수행. 시험 실행 결과를 원래 계획과 연결.
- 최종 채택 판단: 제품 V&V 증거와 예외를 대조하여 권한 있는 주체가 결정.

사전에 확정된 업무 규칙을 재사용하는 경우 규칙의 승인 권한·버전·위임 적용 범위를 기록할 수 있다. 새로운 의미·임계값 결정은 규칙 재사용으로 위장하지 않는다. 사람이 최종 채택 때 한 번만 판단하겠다는 제약을 엄격하게 적용한다면, 미확정 의도의 요구사항은 그 시점 전까지 REQ-VAL=PENDING이다. 설계 전 정식 확정과 마지막 한 번의 확인이라는 두 조건을 동시에 일반적으로 만족시킬 방법은 not found. 인간 판단을 줄일 수는 있어도 실제로 하지 않은 확인을 했다고 기록할 수는 없다. [제안] 따라서 이미 확인된 정책으로 해소 가능한 작업과 탐색 작업은 자율 수행하고, 신규 핵심 요구가 본 설계 기준선이 되는 순간에는 모아서 권한자 확인을 받는다. 근거: https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://link.springer.com/article/10.1007/s00766-026-00462-z

## 8. 지식 그래프 구현 원칙

### 8.1 스키마와 인스턴스 분리

[제안] 아래 명칭은 내부 기존 온톨로지를 조회해 매핑한 것이 아닌 후보 개념이다.

TBox: Utterance, StakeholderNeed, RequirementVersion, Decision, VerificationPlan, ObservationDefinition, Oracle, AcceptanceCriterion, ValidationEvidence, DesignPieceVersion, CodeChange, ChecklistItem, TestCaseVersion, TestRun, AdoptionVerdict, UnknownField, Actor, GlossaryTerm, EvidenceArtifact 등의 클래스.

RBox: expressesNeed, derivedFromNeed, sourcedFrom, hasDecision, hasVerificationPlan, hasObservable, hasOracle, hasCriterion, validatedBy, confirmedBy, addressedByDesign, realizedByChange, verifiedByTestCase, executedAs, evaluatedAgainst, supportsVerdict, supersedes, authoredBy 등의 관계와 방향·허용 도메인/범위.

ABox: 특정 요청·요구 버전·설계 조각·코드 커밋·실행 기록·승인자·미확인 이슈와 실제 간선.

예시 추적 경로(방향과 형식을 사전에 승인):

    Utterance --expressesNeed--> StakeholderNeed
    RequirementVersion --derivedFromNeed--> StakeholderNeed
    RequirementVersion --hasDecision--> Decision
    RequirementVersion --hasVerificationPlan--> VerificationPlan
    VerificationPlan --hasObservable--> ObservationDefinition
    VerificationPlan --hasOracle--> Oracle
    VerificationPlan --hasCriterion--> AcceptanceCriterion
    RequirementVersion --validatedBy--> ValidationEvidence
    RequirementVersion --addressedByDesign--> DesignPieceVersion
    DesignPieceVersion --realizedByChange--> CodeChange
    RequirementVersion --verifiedByTestCase--> TestCaseVersion
    TestCaseVersion --executedAs--> TestRun
    TestRun --evaluatedAgainst--> AcceptanceCriterion
    TestRun --supportsVerdict--> AdoptionVerdict

선택한 관계 경로가 존재한다는 사실은 그래프 데이터 안에서의 연결 증거다. 간선의 주장이 실제 세계에서도 참인지는 근거 출처, 버전, 검토가 필요하다. 양방향 추적은 논리적으로 역방향 탐색 가능성을 뜻하며 중복 역방향 삼중항을 반드시 저장해야 한다는 뜻은 아니다. 출처: https://sebokwiki.org/wiki/System_Requirements ; https://www.w3.org/TR/sparql11-query/

### 8.2 Named graph의 범위와 SPARQL

[표준/권위] W3C, SPARQL 1.1 Query Language, Recommendation (2013), §§9, 13 및 18은 property path와 named graph 질의를 정의한다. property path는 하나의 그래프에서 경로를 평가하며 데이터셋의 여러 그래프를 자동 횡단하지 않는다. 출처: https://www.w3.org/TR/sparql11-query/

[제안] 요구·결정·설계·개발·검증·승격 그래프를 목적별로 분리한다. 관계를 임의 문자열로 이어 붙이지 말고 동일 버전 IRI로 명시적 GRAPH 조인을 수행하거나, 출처 보존과 버전 동기화를 갖춘 승인된 조회용 합성 그래프를 사용한다.

예시(가상 namespace, 실제 배포 전 스키마 적응 및 질의 검증 필요):

    PREFIX ex: <https://example.invalid/research/>
    SELECT DISTINCT ?req ?need ?design ?change ?case ?run
    WHERE {
      GRAPH ex:requirements {
        ?req a ex:RequirementVersion ;
             ex:derivedFromNeed ?need ;
             ex:addressedByDesign ?design .
      }
      GRAPH ex:design {
        ?design ex:realizedByChange ?change .
      }
      GRAPH ex:verification {
        ?req ex:verifiedByTestCase ?case .
        ?case ex:executedAs ?run .
        ?run ex:testedChange ?change .
      }
    }

이 질의는 관계 존재 확인 예시이며 최신 버전·해시·권한·스냅샷 필터 및 오라클의 의미 검토를 생략한 상태다. 완결률의 분모는 결과로 반환된 요구가 아니라 기준선의 전체 대상 요구 집합이다. 관계가 없으면 INNER JOIN 결과에서 사라지므로, 누락 검출에는 기준선에서 시작하여 FILTER NOT EXISTS 또는 OPTIONAL로 누락을 찾아야 한다. 여러 경로 때문에 결과 행 수가 증가해도 동일 요구 버전은 한 번만 센다. 출처: https://www.w3.org/TR/sparql11-query/

### 8.3 SHACL은 형태 검증기이지 이해관계자 타당성 판정기가 아니다

[표준/권위] W3C, Shapes Constraint Language (SHACL), Recommendation (2017), RDF 데이터 그래프에 shapes graph의 제약을 적용하고 결과를 생성한다. sh:minCount, sh:maxCount, sh:datatype, sh:class, sh:in, SHACL-SPARQL 등의 수단을 제공한다. 출처: https://www.w3.org/TR/shacl/

[제안] 초안에 대해 엄격한 필수 슬롯 검사를 적용해 모두 차단하기보다, 설계 진입 후보 클래스에 게이트용 shapes를 적용하고 별도 초안 shapes로 미확인 기록의 형식을 검사한다. 예시:

    @prefix sh: <http://www.w3.org/ns/shacl#> .
    @prefix ex: <https://example.invalid/research/> .
    @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

    ex:DesignCandidateShape a sh:NodeShape ;
      sh:targetClass ex:DesignCandidate ;
      sh:property [
        sh:path ex:contentHash ;
        sh:minCount 1 ; sh:maxCount 1 ;
        sh:datatype xsd:string ;
      ] ;
      sh:property [
        sh:path ex:derivedFromNeed ;
        sh:minCount 1 ; sh:class ex:StakeholderNeed ;
      ] ;
      sh:property [
        sh:path ex:hasVerificationPlan ;
        sh:minCount 1 ; sh:class ex:VerificationPlan ;
      ] ;
      sh:property [
        sh:path ex:confirmedBy ;
        sh:minCount 1 ; sh:class ex:ValidationEvidence ;
      ] .

추가 규칙에서 승인된 계획의 각 원자 의무별 관측·오라클·판정, 필수 unknown, 버전 일치, 작성자/승인자 비교를 검사한다. SHACL의 데이터 그래프 범위와 추론/합성 정책을 명시한다. 위 코드는 최소 예시로 실제 실행하지 않았다. sh:minCount가 만족되더라도 필드 값이 사실인지, 올바른 요구인지, 참조 증거가 적합한지 알 수 없다. SHACL conformance를 REQ-VAL=PASS로 변환하지 않는다. 출처: https://www.w3.org/TR/shacl/ ; https://sebokwiki.org/wiki/System_Requirements

### 8.4 변경 후 동기화와 재판정

[제안] 요구사항 버전, 설계 조각 버전, 코드 commit, 시험 입력/출력, 실행환경, 오라클 버전을 불변 식별자로 연결한다. 변경 전 요구를 삭제하거나 기존 PASS를 새 버전에 덮어쓰지 않는다. 예시 규칙:

- RequirementVersion@v2가 v1을 대체하면 영향을 받은 설계·시험·승인 레코드를 STALE 후보로 표시한다. 변경 영향이 없다는 독립 근거가 있으면 그 결정을 명시한다.
- 제품 시험이 실패했는데 기준을 변경하면 새로운 criterion 버전과 평가 결과를 생성하고 원래 결과를 보존한다.
- 설계/코드 불일치가 확인되면 어떤 연결과 주장이 깨졌는지 checklist/issue로 만들고 필요한 재검토 경로를 계산한다.
- 동기화 성공과 증거의 타당성 판정은 별도 이벤트다.

근거: NASA의 기준선·구성관리 및 검증 매트릭스, SEBoK의 변경과 양방향 추적: https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://sebokwiki.org/wiki/System_Requirements

## 9. 도입 평가 계획: 무엇을 측정해 실제 효과를 확인할 것인가

[제안] 문헌의 효과를 우리 팀에 그대로 전이하지 말고 같은 요청 데이터에서 현행 처리와 V&V 카드 처리의 차이를 평가한다.

고정된 요청 목록과 독립 검토 기준을 만든다. 모호한 요구, 명확한 요구, 비기능 요구, 구현 제약, 변경·충돌·부정 조건을 층화한다. 현행/카드 두 방식에 동일한 작업 범위·정보 접근·시간/모델 예산을 부여하거나 차이를 기록한다. 동일 요청으로 비교할 때는 학습·정답 누설을 막고 결과 순서를 무작위화하는 방안을 고려한다. 사람이 평가할 때 처리 방식을 가능하면 숨기고, 작성 에이전트와 정답 판정자는 분리한다. 근거(검토 실험 및 LLM 평가의 직접 관련 사례): https://doi.org/10.1007/s10664-006-5967-6 ; https://link.springer.com/article/10.1007/s00766-026-00462-z

| 평가 항목 | 측정 및 분모 |
|---|---|
| 검증 가능성 발견 | 같은 고정 요청에서 독립 검토 기준으로 V=1인 요구 비율 및 PENDING/FAIL의 원인 |
| 의도 왜곡 | 독립적으로 분류한 원발화와 승인 의도 대비 부적절한 추가·누락·범위 변경 수 / 해당 판정 단위 수 |
| 결함 탐지 | 독립 라벨 결함에 대한 TP/FP/FN과 precision/recall. 결함 종류별 공개 |
| 검토 비용 | 실제 인간 검토 시간 [min]/요청, 결정이 필요한 고유 질문 수/요청 |
| 후속 재작업 | 요구 결함에 기인한다고 독립 분류한 수정 시간/대상 작업, 재설계 횟수/대상 작업 |
| 뒤 단계 누수 | 이미 DESIGN_READY였으나 나중에 발견된 요구 결함 수 / 해당 기간 설계 진입 요구 수(추적 기간 고정) |
| 부당 차단 | 독립 검토 기준상 진행 가능하지만 차단한 요구 수 / 독립 검토상 진행 가능 요구 수 |
| 허위 통과 | 독립 검토 기준상 차단해야 하지만 통과한 요구 수 / 독립 검토상 차단 대상 요구 수 |
| 판정 일치 | 동일 요구 버전에 대한 독립 리뷰 결과의 일치/불일치 건수 및 원인 |

비교 결과는 paired 요청 단위의 원시 값과 차이를 남긴다. 설계 진입 건수가 적어졌다는 것만으로 개선이라 판단하지 않는다. 중요한 결함 누수·재작업·인간 검토 비용과 부당 차단의 균형을 평가한다. 실제 적정 표본수·효과크기·절감률·최적 모델 조합: not found. 이 평가 계획은 아직 실행하지 않았다.

## 10. 조사 접근 및 한계

- 일반 웹 검색으로 ISO 공식 페이지, NASA Handbook §4.2/Appendix/§2.4, SEBoK, W3C, 연구 논문 공개 원문·저자본·기관 기록을 찾아 대조했다. Deep Research는 사용하지 않았다.
- ISO의 유료 전문과 일부 출판사 페이지는 직접 전체 열람이 불가능했다. 공개 원문이 있는 연구는 저자본/기관본으로 확인했다. NASA SWE-055 및 일부 출판사 본문 요청은 타임아웃/접근 제한이 있었고, PDF 일부 페이지의 시각 확인 요청은 실패했다. 따라서 해당 부분을 전문 정밀 대조했다고 주장하지 않는다. JCGM과 Bjarnason 등의 자료는 열람된 공개 PDF 텍스트에 기반한다.
- 이 조사는 체계적 문헌고찰의 검색 프로토콜을 사전등록하고 모든 후보 논문을 이중 선별한 연구가 아니다. 보편 효과값을 도출하지 않는다.
- 표준의 정의·지침을 본 시스템에 옮기는 결정, 수식, 스키마 명칭, 단계·차단 코드, 예시 값은 프로젝트 제안이다. 기존 레포의 실제 온톨로지/코드/데이터를 검사하거나 제안 질의를 실행해 검증하지 않았다. 용어집, 버전 규칙, 승인 위임, 실제 사용 상황은 구현 전에 기존 시스템과 대조해야 한다.
- 조사 자료의 발행 연도와 서지는 아래 표에 제공한 URL로 확인 가능하다. 원문에서 직접 확보하지 못한 수치·기준은 'not found'로 남겼다.

## 11. 출처별 최종 적용 권고표

| 권고 | 이 프로젝트에서 바뀌는 것 | 근거 수준 | 출처 URL |
|---|---|---|---|
| REQ-VER/REQ-VAL과 PROD-VER/PROD-VAL 분리 | 상태 하나로 모든 V&V를 표시하지 않음 | 권위 지침; 구체 상태는 제안 | https://sebokwiki.org/wiki/System_Requirements ; https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ |
| 요구사항 작성과 동시에 관측·방법·성공 기준 계획 | 설계 전 요구사항 V&V 카드 생성 | 권위 지침 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://sebokwiki.org/wiki/System_Requirements |
| 검사/분석/시연/시험을 목적에 따라 선택 | 시험만을 검증으로 강제하지 않음 | 권위 지침 | https://www.nasa.gov/reference/5-3-product-verification/ |
| 관측과 기대 오라클 분리 | 구현 출력 또는 AI 자신의 평가를 기대값으로 사용하는 순환 금지 | 문헌 종합, 구체 정책은 제안 | https://discovery.ucl.ac.uk/id/eprint/1471263/ |
| 정량 요구의 모집단·분모·단위·오차·경계 고정 | 사후 분모 변경, 측정 불확실성 무시 금지 | 권위 지침 및 제안 | https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| 성능 척도와 실제 효과성 구분 | 링크 수·녹색 배지·문서량은 의도 충족의 증거가 아님 | NASA 지침에 따른 적용 제안 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 알려진 사실 목록으로 기록 완전성 판단 | 글 길이 대신 고정 사실 ID와 출처 대조 | 자체 지표 제안, 효과 not found | https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/ ; https://link.springer.com/article/10.1007/s00766-021-00367-z |
| 기계적 품질 검사와 의미 검토를 구분 | 약한 에이전트는 빈 슬롯과 용어를 확인·보완하되 타당성을 자동 확정하지 않음 | 정적 검사 실증 및 권위 지침 | https://arxiv.org/abs/1611.08847 ; https://sebokwiki.org/wiki/System_Requirements |
| 미확인 값과 근거 없는 추측을 명시 | TBD/TBR, 담당, 해결 조건, 중요도, 차단 상태 등록 | 권위 지침 및 LLM 실증 | https://www.nasa.gov/reference/system-engineering-handbook-appendix/ ; https://sebokwiki.org/wiki/System_Requirements ; https://link.springer.com/article/10.1007/s00766-026-00462-z |
| 원발화의 의도·예시·반례를 권한자가 확인 | 최종 감독자는 근거와 결정 필요 사항을 묶어서 검토; 확인 전은 PENDING | 권위 지침 및 산업 사례 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://doi.org/10.1016/j.infsof.2016.03.008 |
| 작성자 아닌 검토자와 독립 오라클 | 에이전트의 자가 승인 금지, 관점의 실제 독립성 확인 | 사용자 정책과 혼합된 실증 근거(효과는 혼재) | https://doi.org/10.1007/s10664-006-5967-6 ; https://discovery.ucl.ac.uk/id/eprint/1471263/ |
| 고유 요구 버전과 관계 경로 사용 | named graph 간 명시 조인, 동일 이름 문자열 매칭 금지 | W3C 표준 및 추적성 지침 | https://www.w3.org/TR/sparql11-query/ ; https://sebokwiki.org/wiki/System_Requirements |
| SHACL과 별도 의미 검토 | 형식 적합성은 자동 차단/통과 가능하나 실제 필요 확인을 대체하지 않음 | W3C 표준 및 권위 지침 | https://www.w3.org/TR/shacl/ ; https://sebokwiki.org/wiki/System_Requirements |
| 변경 시 영향과 재검토 기록 | 기존 PASS를 새 요구 버전으로 복사하지 않고 영향 범위별 STALE/재판정 | 권위 지침, 버전 정책은 제안 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://sebokwiki.org/wiki/System_Requirements |
| 현행 방식과 카드 방식의 비교 평가 | 결함 누수, 검토 시간, 허위 통과·부당 차단을 실제 요청으로 측정 | 프로젝트 평가 제안, 직접 효과 not found | https://link.springer.com/article/10.1007/s00766-021-00367-z ; https://doi.org/10.1007/s10664-006-5967-6 ; https://link.springer.com/article/10.1007/s00766-026-00462-z |
