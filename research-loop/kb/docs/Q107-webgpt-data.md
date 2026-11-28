---
id: Q107-webgpt-data
question_id: Q107
domain: logistics
source: webgpt-data
title: 항만 야드 압력과 공장 소진 위험을 함께 보는 호출 규칙
origin: platform_all/factory_automation_mvp_web/claude/handoff-v813-real-board-fable-20261108.md — 야드를 늘리면 공장 정지가 늘어난 메타모픽 위반
---
# Q107 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 항만 컨테이너 방출과 공장별 고갈시간: 재사용 가능한 증거와 재현 실험

조사일: 2026-11-29. Deep Research 미사용. 일반 채팅의 웹 검색으로 조사했다.

## 1. 결론 및 기존 조사와의 차이

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q107/webgpt.md 를 master에서 읽었다. 이미 다룬 VMI/IRP 일반론, 부산 항만 연구의 효과율, JIS 사례, TU Delft TAS 자료, Mendeley 자동차 생산망 자료, BTS 지표를 반복 설명하지 않는다. 이번 시각은 **외부에서 독립적으로 확보 가능한 입력, 기준해, 코드, 실행 계약 및 관측 로그**에 한정한다.

이번 조사에서 새롭게 확보할 수 있다고 확인한 가장 중요한 자료는 다음 세 종류다.

- 실제 터미널 이벤트 로그: 2021년 7~9월 95,648 case, 952,069 event의 익명화 공개 자료. 야드 위치 및 하역·적치·서류·반출 과정의 재구성에 유용하다. 출처: https://doi.org/10.1016/j.dib.2024.110906 ; https://data.mendeley.com/datasets/yvp2b4rtp3/1
- 인벤토리-라우팅 기준해: DIMACS의 1,040개 인스턴스와 독립 checker, 그리고 ROADEF/EURO Air Liquide 2016의 A/B/X 분리 및 checker. 결정의 실행가능성과 알고리즘 품질을 독립적으로 검증하기 좋다. 출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://roadef.org/challenge/2016/en/instances.php
- 확률적 야드 재배치 자료: 실측에서 유도한 retrieval probability matrix 및 계산 인스턴스. 단, 원 논문 학습자료는 수출용 40피트 컨테이너에 한정된다. 출처: https://data.mendeley.com/datasets/3j52cjrm52/3 ; https://doi.org/10.1016/j.aei.2025.103112

**핵심 결손:** 동일한 실제 컨테이너 ID/납품 창을 기준으로 항만 재고·용량·반출·운송·도착과 자동차 공장 SKU 재고 및 생산 소모를 연결한 공개 원자료는 이번 조사에서도 **not found**. 따라서 현실에서 정책 A가 정책 B보다 자동차 라인 정지를 줄인다는 독립적 실증 또는 개선율은 **not found**다. 서로 다른 출처를 시간축으로 붙인 합성 판은 재현 가능한 스트레스 테스트가 될 수 있지만 실측 공동 검증이 아니다.

판정 용어:
- **확인**: 공식 배포 페이지, 논문 또는 저장소에서 자료의 내용·규격을 확인했다.
- **부분 확인**: 메타데이터나 공개 본문 발췌를 확인했으나 파일 바이너리 전체 또는 전체 코드 실행은 검증하지 못했다.
- **제안**: TAKT에 옮기는 방법, 수식 및 수치 실험 설계. 문헌에 실린 결과가 아니다.
- **not found**: 조사 범위에서 확인하지 못함. 존재하지 않는다는 증명이 아니다.

이번 조사에서 파일을 실제 내려받아 전 행을 검사하거나 솔버를 빌드하고 벤치마크를 실행하지는 않았다. 공개 여부와 재현 경로를 확인하는 조사이며 실제 재현 성공을 주장하지 않는다. 일부 논문 페이지는 403/재인증 응답, 데이터 v2 및 AXIOM 사이트는 타임아웃으로 전체 접근이 불가능했다. 공개된 서지·본문 발췌와 공식 배포 자료에서 확인한 범위를 명시한다.

## 2. 실측 항만 데이터 및 관측 규격

### D1. Event Log Dwelling Time Dataset — 최우선 다운로드 대상

Prasetyo, H. N., Sarno, R., Wijaya, D. R., Budiraharjo, R., Waspada, I., Sungkono, K. R. (2024), “Data of dwelling time process at container terminal: Multi-perspective based dataset”, Data in Brief 57, 110906. 논문: https://doi.org/10.1016/j.dib.2024.110906 ; 공개 전문 색인: https://pmc.ncbi.nlm.nih.gov/articles/PMC11424786/ ; 저자 확인: https://pubmed.ncbi.nlm.nih.gov/39328964/

| 항목 | 확인한 내용 |
|---|---|
| 확보 방법 | Mendeley Data v1의 Download All 또는 XLSX. https://data.mendeley.com/datasets/yvp2b4rtp3/1 |
| 버전 | v1 2023-11-10, DOI https://doi.org/10.17632/yvp2b4rtp3.1 ; v2 2024-06-26, https://data.mendeley.com/datasets/yvp2b4rtp3/2 ; 논문이 인용한 것은 v1 |
| 라이선스 | CC BY 4.0, 데이터 페이지 명시. 조건: https://creativecommons.org/licenses/by/4.0/ |
| 크기 | v1 XLSX 표시 23.8 MB. 논문 표 1: 952,069 events, 95,648 cases, 20 activities, 12 attributes |
| 수집 기간·단위 | 정상 운영 중 2021년 7~9월 3개월. 한 case에 복수 활동이 기록됨. case와 행 수는 동일한 분모가 아님 |
| 주요 필드 | Case_id, CTR_SIZE, CTR_TYPE, GROSS, YARD_BLOCK, YARD_SLOT, JOB_DEL_DOCTYPE, activity, Start Timestamp, End Timestamp, Duration, Role |
| 관측 가능 | 하역, 적치, 통관 관련 처리, 인도 관련 활동 및 최종 터미널 출입 과정의 시간과 순서; 일부 위치·장비 역할 |
| 관측 불가 | 실제 목적 공장 ID, 품목별 수량·BOM, 공장 재고·소모, 차량 전체 리드타임, 전 야드의 시간별 가용 용량, 외부 터미널·환적 물량의 완전한 분모: not found |
| 알려진 제약 | 민감 정보 익명화; 논문 표 2의 일부 행에 크기·위치·중량 등이 비어 있음. v1/v2 차이 및 실제 중복률·결측률·시계 오차: not found |
| 재현 가능 수준 | 항만 과정 검증 A, 전체 야드 절대 점유율 검증 조건부, 자동차 공장 고갈 검증 불가 |

위 표의 자료 크기와 필드·예시 결측은 논문 표 1·2 및 배포 페이지에 근거한다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11424786/ ; https://data.mendeley.com/datasets/yvp2b4rtp3/1 ; https://data.mendeley.com/datasets/yvp2b4rtp3/2 . 952,069/95,648 ≈ 9.95는 case당 이벤트 수의 산술 평균이지 컨테이너당 트럭 방문 수가 아니다. 논문에서 사용한 case ID의 예에는 컨테이너 식별자와 날짜가 포함된다. 실제 유일 컨테이너 수는 case 중복 여부 검사 전에는 not found다.

#### D1에서 만들어야 할 계측치 (TAKT용 제안)

컨테이너 방문 case c의 하역 완료를 a_c, 물리적 gate-out을 g_c, 적치 완료를 b_c, 반출 작업 시작을 h_c로 정의한다. 원천 코드표와 이벤트 의미를 대조해서 추출한다. 단위는 분이며 저장은 원래 timestamp를 유지한다.

$$D_c^{port}=g_c-a_c,\qquad D_c^{stack}=h_c-b_c.$$

D_port는 항만 체류이지 release-to-plant-receipt lead time이 아니다. D_stack은 적치부터 실제 반출 작업 시작까지의 구간이며 h_c가 식별 가능한 경우만 계산한다. 논문 체류 정의 및 예시 이벤트: https://doi.org/10.1016/j.dib.2024.110906

$$Y^{obs}_t=\sum_{c\in \mathcal C_{obs}} s_c\,\mathbf{1}\{b_c\le t<h_c\}.$$

s_c는 선택한 점유 단위로 환산한 용량 소모(컨테이너 수이면 1, 실제 TEU로 비교한다면 유효 규격을 확인한 뒤 환산). 이 식은 관측 대상 부분집합의 적치 재고를 재구성하는 제안이다. 적치 위치별 추적이 불완전하면 블록별 재고는 계산하지 않는다. 전체 포트 수용량 K 또는 초기 재고 Y_0가 빠지면 전체 점유율 Y/K 및 overflow 횟수는 계산 불가능하다. 모호한 경계를 넘는 case는 좌측/우측 검열로 표시하고 누락 gate-out을 0으로 처리하지 않는다.

- release 가능한 시점은 관련 서류 이벤트 하나의 종료가 아니라 실제 가용성 조건 전체가 확인되는 시점이다. 데이터에 필요한 조건이 모두 있는지 not found.
- 리드타임 분포를 적합할 때 완료 case만 평균 내지 말고 관측 종료에서 열린 case 수, 제외 수 및 비율을 보고한다. 본 자료의 실제 P50/P90/P95와 분모별 관측 기간: not found (원시 파일 미실행).
- 7~8월을 적합, 9월을 미사용 검증 창으로 지정하는 것은 본 보고서의 제안이다. 월별 경계에 걸친 case는 미래 정보가 과거 의사결정 입력으로 누출되지 않도록 분리하고, 관측 초기 재고의 불완전성을 표시한다.
- 실제 시간의 초·분 정밀도, 현지 시간대 및 서머타임 처리 여부를 배포 파일에서 확인해야 한다. 30초 틱으로 보간해 가짜 정밀도를 만들지 않는다.

### D2. APM Terminals Container Event History — 접근 통제된 관측 후보

공식 API 설명은 container ID별 항만 이동·하역·yard 이동·customs hold 적용/해제·수거 가능·트럭 인도·게이트 출입의 이벤트와 일시를 제공한다고 명시한다. 계정 가입, plan 수락, 앱 등록 및 API key가 필요하고 운영 환경에서는 OAuth 2.0을 사용한다. 지원 예에는 Rotterdam Maasvlakte II, Los Angeles, Mobile 등이 있다. 출처 및 접속: https://developer.apmterminals.com/api/6 ; https://developer.apmterminals.com/node/57

- 관측 단위: 컨테이너 ID별 이벤트. 제공 범위는 터미널별 상이하다.
- 확보 방법: sandbox를 먼저 시험한 다음 해당 terminal과 plan의 조건에 따라 production 이용.
- 공개 원자료 다운로드: not found. 공개 재배포 라이선스, 과거 이력 보존기간, 가격, 행 수, 호출량 한도: not found.
- 검증 가능: D1과 별개로 이벤트 상태 머신 및 실제 반출 시각의 인터페이스 검증 후보. 실제 조회 권한이 있는 자사 화물에 대해서만 사업자 조건에 따라 운용.
- 검증 불가: 포트 전체 물량 또는 자동차 공장 ERP/MES 이력. 권한이 있어도 데이터 전체를 공개 데이터로 취급하지 않는다.

### D3. DCSA Track & Trace — 데이터가 아닌 교환 규격

Digital Container Shipping Association 공식 Track & Trace 표준 및 구현 가이드에는 표준 이벤트 교환과 OpenAPI, 테스트용 conformance sandbox 활용법이 있다. 출처: https://dcsa.org/standards/track-and-trace ; https://reference.dcsa.org/content/standards/guidelines/implementation-guides/implementing-track-and-trace

획득은 공식 Reference의 규격과 sandbox를 이용한다. 실측 로그 크기: 해당 없음. 구체 규격 버전의 코드/문서 재배포 라이선스: 이번 조사에서 not found. 실제 운영 endpoint 접근과 표준 공개는 별개다. TAKT의 eventTime(발생), observedAt(관측), planned/actual 구분 및 컨테이너-운송 이벤트 매핑을 설계할 참고자료다. conformance 통과는 형식·상호운용성의 증거이지 리드타임의 정확도나 정책 성능의 증거가 아니다.

### D4. 확률적 재배치 인스턴스 — 실측 파생 분포를 이용한 야드 불확실성

Zhang, Z., Tan, K. C., Qin, W., Chew, E. P., Li, Y. (2025), “A data-driven approach to solving the container relocation problem with uncertainties”, Advanced Engineering Informatics 65(A), 103112. 논문: https://doi.org/10.1016/j.aei.2025.103112 ; 원문 초록·학습자료 설명: https://www.sciencedirect.com/science/article/pii/S1474034625000059

배포: Zhang (2024), Probabilistic Container Relocation Problem, Mendeley Data V3, https://data.mendeley.com/datasets/3j52cjrm52/3 ; https://doi.org/10.17632/3j52cjrm52.3 .

| 항목 | 내용 |
|---|---|
| 확보 | Download All, retrieval_probability.json 및 Instances/ |
| 라이선스 | CC BY 4.0 (데이터 V3) |
| 규모 | 컨테이너별 12개 retrieval period 확률. 논문 학습자료는 216척 수출선박의 40피트 컨테이너 작업 기록 280,542건 |
| 주의 | 280,542는 원 논문의 학습용 작업 기록 수이며 공개 JSON 행 수가 아님. ZIP 용량·JSON 행 수·기간 길이 단위: not found |
| 재현 가능 | retrieval 순서 불확실성, 적치/재배치 비용, 분포 오차에 대한 민감도 |
| 재현 불가 | 수입차량의 실제 도착 예측, 전체 야드 점유 이력, 목적 공장별 고갈 및 품목 긴급성 |
| 코드 | V3 설명은 논문 채택 후 공개 예정이라고 기술. 별도 실행 가능 코드와 코드 라이선스: not found |

자료 출처: https://data.mendeley.com/datasets/3j52cjrm52/3 ; https://www.sciencedirect.com/science/article/pii/S1474034625000059 . 중요한 전이 제한은 학습 대상이 수출용이라는 사실이다. 수입 컨테이너의 확률분포로 그대로 보정하지 않는다.

공개 확률 벡터를 읽는 테스트 제안:

$$p_{c,k}=\Pr(\text{retrieve period}=k\mid \mathcal F_t),\quad p_{c,k}\ge0,\quad \sum_{k=1}^{12}p_{c,k}=1.$$

누락·반올림에 따른 합 오차를 원자료 검사에서 기록한다. 확률벡터의 공개 형식과 달리 실제 온라인 예측은 시점 t에 알 수 있는 자료만 사용해야 한다. 전체 미래 retrieval 순서를 정답으로 주면 야드 재배치 계산의 oracle이지 운영 정책이 아니다.

### D5. 확률적·정확 재배치 코드

| 자료·확보 방법 | 라이선스·규모 | 활용 및 한계 |
|---|---|---|
| Jin & Tanaka (2023), EJOR 304(2), 494–514, unrestricted CRP exact algorithm. C99 공식 및 단순 버전, data/, CMake. https://github.com/jinboszu/ucrp-idbb/ ; https://doi.org/10.1016/j.ejor.2022.04.006 | GPL-3.0; 인스턴스 파일 수·바이트 not found | 작은 적치장의 retrieval 순서에 필요한 최소 재배치 수에 대한 기준해. 공장 재고, truck dispatch, 시간당 처리능력은 제공하지 않음. 배포 제품에 소스 통합 시 GPL 의무 검토, 별도 평가 도구 우선 |
| Tricoire, Scagnetti & Beham (2018), Computers & Operations Research 89, 127–139, New insights on the block relocation problem. University of Vienna 배포에서 큰 instances, C++ code, Caserta/large solution data 및 포맷 다운로드. https://scm.univie.ac.at/research/blockrelocating/index.htm | 별도 코드·데이터 라이선스, 파일 수·용량 not found | 기존 재배치 알고리즘과 비교. 수입 출고·공장 수요는 범위 밖. 라이선스 확인 전 코드 재배포 금지 |
| StochasticCRP (2017 논문 재현 저장소), https://github.com/vgalle/StochasticCRP/blob/master/README.md | 크기 폴더마다 60 instances, 50% fill 30개 및 67% fill 30개. README 실험의 표본 5,000개, 일부 방법 시간제한 3,600초. 코드 라이선스·전체 개수 not found | MATLAB 실험 스크립트와 결과 재현 후보. 50/67%는 저자의 실험 설정이지 항만 권장 점유율이 아니다. 실제 MATLAB 실행 및 결과 일치 검증은 미수행 |

재배치 테스트의 정답은 컨테이너 위의 다른 박스를 옮긴 횟수이며, TAKT에서 실제 해당 기능이 존재하는 경우에만 매핑한다. 블록 재배치 수를 shortage minutes로 대체하지 않는다. 위 저장소 외부에 알려진 특정 버그 또는 공개 정오표: not found. 공개 저장소라고 자동으로 오픈소스가 되는 것은 아니다. 라이선스 미확인 코드는 통합하지 않는다. 근거: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository

## 3. 재고경로 벤치마크와 대회

### B1. DIMACS 12th Vehicle Routing Implementation Challenge — IRP 트랙

주최측 공식 문서와 인스턴스/해 검증기: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

| 항목 | 확인 |
|---|---|
| 확보 | small IRP, large IRP ZIP 다운로드, Python feasibility checker 및 BKS spreadsheet 링크 |
| 규모 | small 800, large 240, 합계 1,040; small T=3 또는 6 period, large T=6 |
| 자료의 구조 | 유클리드 거리; 공급 생산량 및 고객 소모량은 시간별 상수; 저/고 inventory cost 집합 |
| 평가 | 운송 거리 비용 + 공급자 및 고객 재고비용, 실행가능성 checker, 동일한 단일 스레드 시간 제한 및 CPU 보정 |
| 라이선스 | 데이터 및 checker의 명시적 재배포 라이선스 not found. 다운로드 가능성과 재배포 허가는 구분 |
| 검증 가능 | 재고 보존, 차량 용량, 방문 및 보충 계획, 비용 계산, BKS와 차이 |
| 검증 불가 | 항만/야드 물리 용량, 실제 입출고 gate 시간, 실측 공장 라인 정지, SKU 보완성, 실시간 예측 |
| 주최측 명시 결함 | Sabs5n5_5_L6 및 Sabs5n5_5_H6는 feasible solution 없음. 연결된 BKS 표는 small 600/800만 포함하고 large 240/240 포함. 문헌 인스턴스와 차량용량 반올림이 달라 해 값이 다를 수 있음 |

전부 공식 IRP 트랙 페이지 근거. 위 두 infeasible instance는 정상 최적화 성능 분모에서 제외하되 실패 검출 시험에는 포함할 수 있다. 별도 구현이 그 두 케이스에 실행 가능한 해를 반환하면 제약 위반 여부부터 조사한다. BKS 대조 시 인스턴스 이름뿐 아니라 실제 차량용량과 비용 정의를 비교한다.

DIMACS의 목적함수 골격을 독립 checker에 맞춰 재표현하면 다음과 같다.

$$J_{IRP}=\sum_{k,t}\sum_{(i,j)}d_{ij}x_{ijkt}+\sum_{i,t}h_i I_{it}.$$

i,j는 공급·고객 노드, k는 차량, t는 기간, d는 인스턴스의 거리 기반 비용, x는 경로 간선 사용 여부, h는 품목 단위/기간당 보관비, I는 해당 기간의 재고. 세부 재고 계측 시점·경로 제약 및 비용 스케일은 공식 checker와 일치시켜야 한다. 이 목적함수에는 TAKT의 라인 정지 및 종료시점 미완료 작지 지각비가 없다. 출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

$$gap_{BKS}=100\frac{J-J_{BKS}}{|J_{BKS}|}.$$

이는 양수 BKS를 가정한 본 보고서의 비교 정의이며 단위는 %. BKS는 반드시 최적해가 아니다. 알려진 feasible BKS보다 개선한 음수 gap은 곧바로 버그나 최적성 증명이 아니므로 checker 재검사 및 버전 확인이 필요하다. BKS=0이면 상대 gap 대신 절대 차이.

### B2. 시간변동·다품목·다단계 재고경로 인스턴스

| 자료·저자·연도·venue | 획득 경로 및 규모 | 검증 범위와 결손 |
|---|---|---|
| Archetti 등 원래 IRP 인스턴스 및 확장 | https://www.leandro-coelho.com/instances/inventory-routing/ 에서 instances/solutions 및 exact multi-vehicle solutions. 원본 차량용량을 차량수로 나누고 반올림한 변형이 있음 | 기초 보충과 재고 제약. ZIP 크기·명시적 라이선스 not found. 동일 이름과 목적값이라도 DIMACS 변형과 혼용 금지 |
| Coelho, Cordeau & Laporte (2014), Heuristics for dynamic and stochastic inventory-routing, Computers & Operations Research 52(A), 55–67 | https://www.leandro-coelho.com/instances/stochastic-and-dynamic-inventory-routing/ 에서 2012 기술보고서 기반 instances와 solutions 다운로드; 논문 https://doi.org/10.1016/j.cor.2014.07.001 | 점진적인 수요 공개와 시점별 의사결정 검증. 단일 품목·단일 차량. 전체 크기·명시적 라이선스 not found |
| Coelho & Laporte (2013), International Journal of Production Research 51(23–24), 7156–7169 | https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ 의 instances, solutions, README, XLS, C++ loader; 논문 https://doi.org/10.1080/00207543.2012.757668 | 품목별 재고와 차량 공유, 최대 재고. 변형 중 공급자 재고비 없음·공급 무한 가정이 따로 있으므로 포트 유한재고와 혼용하면 안 됨. 실제 BOM AND 조건·차량 운전법규 없음/검증 자료 not found. 크기와 라이선스 not found |
| The two-echelon inventory-routing problem with fleet management, Computers & Operations Research 121 (2020), 104944 | https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ 의 instances ZIP과 결과 XLS 3종; 논문 https://doi.org/10.1016/j.cor.2020.104944 | 석유화학 사례 기반 2단계 공급, 차량 임차·세척·운송 및 재고의 동시 결정. 자동차 부품 BOM·항만 야드 아님. 파일 크기, 데이터 라이선스 not found |

공개 기준자료가 논문과 동일한 버전인지 확인하고 파일 해시를 동결한다. 각 사이트가 별도 라이선스를 명시하지 않은 경우 공개 연구 참조 수준으로만 분류한다. 자동차 실제 공장 동기화 재고는 어느 행에도 없다.

### B3. 2024년 새로운 IRP 벤치마크 — 비정상 수요와 현실형 규모

Skålnes, J., Ben Ahmed, M., Hvattum, L. M., Stålhane, M. (2024), “New benchmark instances for the inventory routing problem”, European Journal of Operational Research 313(3), 992–1014. https://doi.org/10.1016/j.ejor.2023.08.010 ; https://www.sciencedirect.com/science/article/pii/S037722172300615X ; https://ideas.repec.org/a/eee/ejores/v313y2024i3p992-1014.html

논문에서 확인한 규모는 270개의 현실형 합성 인스턴스, 고객 10~200, 최대 12 periods. 시간변동 수요, 차량 수·용량 및 지리적 배치의 변형, 하한·상한을 제시한다. 기존 IRP 벤치마크의 부족한 다양성을 보완한다는 것이 논문의 목적이다.

확보 경로 후보: https://axiomresearchproject.com (연구진 관련 데이터 사이트; 이번 조사에서 사이트 fetch timeout). 원 논문과 연결된 특정 ZIP URL 및 데이터 라이선스: not found. 따라서 이 자료는 **메타데이터 확인/다운로드 미확인** 등급이다. HGS 후속 연구의 결과는 B4에서 확인되지만 그 저장소의 Data 폴더에서 새 270개 원본 전체를 확인하지 못했다. 확보 이전에는 재현 가능 자료의 개수에 산입하지 않는다.

TAKT의 비정상적 시간별 소모·수요 폭증에 대한 테스트 후보로 좋으나, 12 periods를 12시간 또는 12일로 자동 해석하지 않는다. 실제 시간 단위와 인스턴스 스케일 확인 전 30초 틱 보정 금지. 야드 점유·품목별 실재고 공동 이력은 제공되는 것으로 확인하지 못했다.

### B4. HGS-IRP — 공개 코드 및 결과표, 라이선스 확인 필요

Zhao, J., Archetti, C., Pham, T. A., Vidal, T. (2026), “Large neighborhood and hybrid genetic search for inventory routing problems”, European Journal of Operational Research 332(3), 808–821 (2025 DOI/프리프린트). https://doi.org/10.1016/j.ejor.2025.11.021 ; https://arxiv.org/abs/2506.03172 ; https://www.sciencedirect.com/science/article/pii/S0377221725009300

연구진 코드: https://github.com/vidalt/HGS-IRP . Data 포맷 설명: https://github.com/vidalt/HGS-IRP/tree/main/Data .

- 확보 방법: 공개 저장소의 지정 커밋, Makefile, Data/Small, Data/Big 및 결과 xlsx, 배치 스크립트. Data/README는 노드 수(공급자 포함), horizon, 차량용량; 공급자 좌표·초기재고·생산율·보관비; 고객 좌표·초기/최대/최소재고·일별 수요·보관비를 명시한다.
- README에 명시된 실행 예:

    make
    ./irp Data/Small/Istanze0105h3/abs1n10_1.dat -seed 1000 -type 38 -veh 2 -stock 100

  위는 문서의 예시 명령으로 이 조사에서 실행하지 않았다. stock 100은 예시 penalty parameter이며 TAKT의 화폐/정지 비용으로 옮기는 계수가 아니다.
- 논문 결과: 기존 1,040개 중 361개에서 새로운 best solution(소형 800 중 183, 대형 240 중 178), 신규 270개 중 191개에서 새로운 benchmark solution. 분모는 계산 인스턴스이며 현장 서비스 개선율이 아니다. 논문은 stock-out-allowed 모델도 다룬다.
- 라이선스: 확인한 루트/README에서 명시적 라이선스 not found. 파일별 제3자 권리 및 재배포 허용 별도 확인 필요. 빌드 재현 및 dependency/환경 버전 확인은 미수행. 공개 소스 참조로 분류하고 명시적 허가 전 복사 통합하지 않는다. https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository
- 검증 가능: 일정과 경로를 공동 탐색하는 알고리즘, stock-out penalty 포함/미포함 비교, seed 고정 및 기존 결과표 대조.
- 검증 불가: 항만 crane/gate 처리 시간, 실제 depletion prediction, 조립 동시 자재 조건, 미완료 작지의 지각 원가. 데이터·코드 번들의 정확한 행 수·용량 및 독립 실행 버그: not found.

### B5. ROADEF/EURO Challenge 2016 Air Liquide — 미사용 인스턴스와 독립 checker의 선례

주최: Eric Bourreau, Vincent Jost, Safia Kedad-Sidhoum, David Savourey, Air Liquide R&D 및 ROADEF/EURO (2015 규칙, 2016 대회). 공식 자료:
- 문제 정의: https://roadef.org/challenge/2016/en/sujet.php
- 인스턴스와 checker: https://roadef.org/challenge/2016/en/instances.php
- 예선 실행 규칙: https://roadef.org/challenge/2016/en/qualification.php
- 예선 결과: https://roadef.org/challenge/2016/en/QualifResult.php
- 최종 결과: https://roadef.org/challenge/2016/en/finalResults.php

A(v2.1), B(v2.5), 대회 당시 미공개였던 X와 v2.2 solution checker를 다운로드할 수 있다. v1.1 인스턴스와 checker도 아카이브에 남아 있으므로 섞지 않는다. 예선 결과표의 A 구형 ID는 11개(V_1.1~V_1.11); 최종 결과표 B+X에는 V_2.12~V_2.31 20개가 제시된다. 최신 ZIP의 개별 파일 수·용량, 데이터/checker의 명시적 오픈 라이선스: not found. 공식 문제 정의와 checker가 공개됐다고 참가 팀 구현 전부가 공개된 것은 아니다.

예선의 실행 계약은 시간제한, 인스턴스, 출력경로, seed를 명령행으로 받고 같은 seed로 결정론적 실행을 강제하도록 설계되어 있다. 30분 제한은 대회의 비교 설정이지 TAKT의 실시간 정책 계산 예산이 아니다. 한 번의 실행만 평가하는 규칙은 반복 DES 통계 추정에는 부적절하므로 seed-pair를 복수로 둔다. 출처: https://roadef.org/challenge/2016/en/qualification.php

검증 가능: 서로 다른 고객 수요에 대한 보충·차량·시간 계획의 실행가능성, checker 기반 평가, 미사용 평가 세트 분리. 검증 불가: 실제 항만과 자동차 공장 재고 이력, 자동차용 부품 단위 및 다품목 동시 필요, 야드 overflow와 자동차 OTIF. X는 지금 공개됐으므로 이미 열람하거나 튜닝에 사용했다면 진정한 held-out이 아니다. 본 연구에서는 내부 판과 시드로 별도 봉인한다.

## 4. 오픈소스 실행·검증 도구

| 도구·획득 | 라이선스·규모 | 사용 목적 | 실패 범위 |
|---|---|---|---|
| Jin/Tanaka exact CRP C99, https://github.com/jinboszu/ucrp-idbb/ | GPL-3.0, 위 D5 참조 | 작은 야드의 최소 재배치 횟수 기준해 | 실시간 불확실한 수입 release와 공장 부족시간은 별개 |
| Multimodal Analysis Port Simulation (MAPS), https://github.com/spartalab/port-simulation | MIT, 공개 v0.1 Beta, 예시 입력은 가상의 항만; 10개 항로 section 예시. 레포/입력 총 크기 not found | SimPy 기반 berth·crane·yard·truck·rail 자원과 큐, what-if/bottleneck 비교. 저장소 inputs, requirements, 문서 활용 | 개발·시험 중인 beta. 합성 예시가 실제 항만을 보증하지 않음; 자동차 SKU 재고 없음. 개별 결함률 not found |
| HiGHS, https://highs.info/ ; https://github.com/ERGO-Code/HiGHS ; https://ergo-code.github.io/HiGHS/stable/ | MIT 코어, LP/MIP/QP; 릴리스별 파일 크기는 not found. 일부 번들에 별도 Apache 조건 포함 가능하므로 패키지 확인 | 작은 deterministic release schedule의 MILP 기준해, 독립 최적성/실행가능성 비교. Python 인터페이스나 실행파일 확보 | 입력 모델 자체의 오류, DES와 물리 제약 누락, 미래 실현 정보 사용을 고쳐주지 않음; mixed-integer QP 미지원(문서) |
| DCSA sandbox, https://reference.dcsa.org/content/standards/guidelines/implementation-guides/implementing-track-and-trace | 규격·코드의 구체 라이선스 not found; 실측 행수 해당 없음 | 교환 이벤트 형식과 상태 검증 | 물류 처리량 및 성능 검증 아님 |

MAPS는 외부 비교 시뮬레이터 후보이지 검증된 디지털 트윈이 아니다. 코드 버전, Python 버전, 의존성, 입력 해시를 고정하고 작은 큐/용량 시험을 먼저 실시한다. HiGHS는 별도 도구로 쓰되 solver status, primal objective, dual bound, gap, 시간 제한 및 infeasibility를 별도 저장한다. 최적성 증명 없는 feasible incumbent는 optimum으로 기록하지 않는다. 출처: 위 도구의 각 공식 저장소/문서.

## 5. 의사결정과 공개 자료를 잇는 데이터 계약 (TAKT 제안)

기존 보고서의 release와 depletion 개념은 유지하되 이 시각에서는 **관측·재생·검증이 가능한 스키마**로 만든다. 아래는 본 보고서의 설계이지 외부 표준을 그대로 복제한 것이 아니다. 프로젝트의 입력 조건은 30초 tick, 유한 24,780 tick Leipzig 판, 모든 BOM 구성품이 있어야 batch start 가능, 품목 재고가 단일 수량이라는 내부 brief에 따른다. 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q107/webgpt.md

| 테이블(제안) | 키/필드 | 출처 및 범위 |
|---|---|---|
| port_event | container_visit_id, event_type, event_time, observed_at, yard_block/slot, size, quality_flag | D1 및 DCSA 필드 매핑. https://data.mendeley.com/datasets/yvp2b4rtp3/1 ; https://dcsa.org/standards/track-and-trace |
| yard_snapshot | yard_id, tick, physical_occupancy, usable_capacity, blocked_arrivals, unit | D1은 부분 적치 재구성 가능, 전체 capacity/initial occupancy not found |
| release_decision | tick, container_id, destination, eligible, ineligible_reason, policy, score, chosen_truck, slot, commit_time | TAKT 생성. DCSA 이벤트 및 B1 제약과 대응. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| transport_event | container_id, truck_id, gate_out, arrival, unload_end, usable_receipt, observed_at | APM API는 항만 구간만 확인. https://developer.apmterminals.com/api/6 |
| manifest | container_id, plant_id, item_id, quantity, unit | 실제 동일 window 공개 데이터 not found |
| plant_inventory | plant_id, item_id, tick, on_hand, usable, inbound_committed, consumption, receipts, source | IRP 인스턴스의 초기/최대 재고와 수요에 대응. 실제 stock history not found. https://github.com/vidalt/HGS-IRP/tree/main/Data |
| demand_batch | plant_id, line_id, order_id, planned_demand_weight, due_tick, BOM, ready_flag, material_block | TAKT 생성; 외부 실제 결합 자료 not found |
| run_manifest | board_id, policy_version, seed, input_sha256, code_sha, random_stream_id, clock_order, solver_time_limit | DIMACS/ROADEF 실행 계약에서 착안한 내부 제안. https://roadef.org/challenge/2016/en/qualification.php |

release 관측 단위는 (container_visit_id, decision_tick)이며 예약 확정과 gate-out을 분리한다. at-risk inventory의 단위는 (plant, item, tick)이고 생산 실패는 (line, tick)으로 둔다. 시간 t에서 정책이 쓰는 집합 F_t는 observed_at ≤ t의 정보, 확정된 과거/현재 상태, 현재 알려진 일정·예측만 포함한다. 실제 미래 소모와 실제 도착 시각은 오직 채점에 사용한다. 파일 결합 키는 명시적 manifest이며 단순 시간 근접 매칭으로 실제 물류 연결을 주장하지 않는다.

### 5.1. 최소 실행 모델 및 자료별 검증 관계

다음은 비교 목적의 축약 모델이다. B1/B2는 inventory/vehicle 제약, D1/D4/D5는 항만 사건과 재배치의 부분 검증 근거, B4는 일정 재탐색 및 shortage penalty의 기준 알고리즘 근거다.

각 tick t의 출고 선택 x_ct∈{0,1}, 물리적 gate-out g_ct∈{0,1}, 외생 적치 유입 a_ct, 크기 s_c, yard 점유 Y_t:

$$Y_{t+1}=Y_t+\sum_c s_c a_{ct}-\sum_c s_c g_{ct},\qquad O_t=[Y_t-K_t]_+.$$

K_t는 동일 점유 단위의 유효 용량. 예약만으로 g=1이 되는 오류를 방지한다. hard capacity이면 O_t=0이어야 하므로 거절 유입량과 외부 대기까지 별도 기록한다. soft threshold이면 O_t는 실제 물리 초과가 아니라 모델상 허용 임계치 초과임을 명시한다.

$$I_{pi,t+1}=I_{pi,t}+\sum_c q_{cpi}z_{ct}-\sum_b m_{pib}u_{pbt},\qquad I_{pi,t}\ge0.$$

z_ct는 usable receipt 사건, q_cpi는 컨테이너 c에 담긴 품목 i의 p행 수량, m_pib는 생산 batch b에 필요한 소모량, u_pbt는 batch 시작 여부. 실제 출발과 receipt의 차이 L_c는 야드 처리, gate/운송, 공장 수령·하역 등을 일관된 경계로 합산한 예측 리드타임이다. 상품별 질량, 팔레트 및 TEU는 별개 단위다. 재고/차량 모델 근거: https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; 사건 규격 근거: https://developer.apmterminals.com/api/6

정책 A와 B 모두 다음 제약을 동일하게 적용한다.

$$\sum_c x_{ct}\le G_t,\qquad \sum_{c\in k}v_c x_{ct}\le Q_{kt},\qquad \sum_t x_{ct}\le1.$$

G_t는 지금 새로 확정 가능한 예약/차량 작업 개수, v_c와 Q_kt는 일치하는 적재 단위. 실제 다중 tick 자원 점유는 별도 interval constraint로 검사하고, gate 처리량 제한은 g에 따로 부과한다. 수령 공간·하역능력, 통관 가용성 및 차량 운행법규도 기존 엔진의 동일한 제약을 그대로 사용한다. 위 식만으로 모든 경로 실행가능성이 보장되지 않는다.

각 후보의 no-new-release 전망에서 최초 부족시점을 계산한다.

$$T^{dep}_{pi}(t)=\inf\{\tau\ge0:\widehat I_{pi}(t+\tau)<m_{pi}^{next}(t+\tau)\}.$$

I_hat은 현재 알려진 확정 입고를 넣은 예상 사용가능 재고이며 전망 소비를 이미 차감한다. m_next는 해당 batch start의 필요량으로, 누적 수요를 이중 차감하지 않는다. 이미 고갈이면 T_dep=0, 전망 구간에서 부족이 없으면 미관측/∞로 표시한다.

$$S_c(t)=\min_{(p,i):q_{cpi}>0}\{T^{dep}_{pi}(t)-\widehat L_{c,p}(t)\}.$$

T와 L은 동일한 tick 또는 분, S는 여유 시간이다. 후보가 다른 품목 부족을 해소하지 못하면 단순 slack과 실제 생산효과가 달라진다. D4의 분포나 D1의 체류시간은 L의 일부를 검증할 수 있을 뿐 L 전체를 바로 주지 않는다. 부족위험을 시간차뿐 아니라 확률로 시험할 경우 P(T_dep<L | F_t)를 비교하지만, 수출 retrieval probability를 수입 plant delivery 분포로 전용하지 않는다.

### 5.2. 수치 이전의 허용 범위

| 출처의 숫자 | 분모·단위 | TAKT 이전 조건 |
|---|---|---|
| D1 95,648 cases, 952,069 events, 20 활동 종류, 2021년 3개월 | 방문 case/이벤트/종류/기간 | 터미널 유형·시점·누락·초기재고를 확인 후 하역·반출 간격의 부분분포만 비교. https://doi.org/10.1016/j.dib.2024.110906 |
| D4 216 export vessels, 280,542 40-ft operation records, 12 retrieval periods | 선박/작업 기록/확률 구간 | 수입 공장 긴급도와 직접 관계 없음. 합성 민감도 입력에만 사용. https://doi.org/10.1016/j.aei.2025.103112 ; https://data.mendeley.com/datasets/3j52cjrm52/3 |
| D5 50%, 67% | stochastic CRP 실험의 fill rate, 크기별 각각 30 instances | 시험 레벨 후보이지 현장 정상/위험 임계치가 아니다. https://github.com/vgalle/StochasticCRP/blob/master/README.md |
| B1 800+240, 3/6 periods | 벤치마크 사례 수/계획기간 | period의 시간 단위와 수요 가정 확인, 공장 라인 부족 측정과는 분리. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| B3 270, 10~200 고객, 최대 12 periods | 합성 인스턴스/고객/기간 | 원본 확보 후 변동수요 테스트. 실제 자동차 공장 수와 수요 규모 아님. https://doi.org/10.1016/j.ejor.2023.08.010 |
| B4 361/1,040 및 191/270 | 새 best solution을 얻은 계산 사례 비율의 분자/분모 | 알고리즘 benchmark 성과만; OTIF/정지 개선률이 아님. https://doi.org/10.1016/j.ejor.2025.11.021 |

BMW/Škoda/Toyota/Hyundai의 동일 delivery window의 port-to-usable-receipt 리드타임 P50/P90/P95, 유효 TEU capacity, 공장 SKU별 고갈시간 범위, 수요 가중 부족분, 정책 효과의 검증된 숫자: **not found**. 현장 계수를 추정해서 채우지 않는다.

## 6. 재현 실험: 자료별 독립 검사부터 내부 봉인 판까지

아래는 실험 사전등록안이며, 실제 엔진을 이번 조사에서 실행하지 않았다. 판단의 중심은 overflow와 demand-weighted shortage minutes이며, IRP 대회 checker처럼 정책과 별도 검사기를 둔다.

### 단계 0 — 데이터 획득·권리·고정

자료 목록 D1~D5/B1~B5를 다운로드하는 실행자에게 다음 manifest를 남기게 한다. URL, DOI, version, retrieval_date, SHA256, size_bytes, license, license_scope, source_columns, mapping_version, raw_row_count, eligible_row_count, exclusions, exclusion_reason, timezone, precision, observation_window, initial_state_known. 파일 접근 오류와 not found를 숨기지 않는다. 권리가 불명확한 자료의 원본이나 코드 재배포는 하지 않는다.

D1의 v1을 먼저 고정하고, v2는 차이를 확인한 후 새 실험으로 분리한다. B1은 two infeasible cases와 BKS coverage 문제를 별도 fixture로 남긴다. B3는 원본과 권한 확보 후에만 사용한다. 비교에 쓴 외부 공개 자료와 내부 생성 로그를 한 행에서 synthetic이라고 명시한다.

### 단계 1 — 독립 단위 검사

| 검증 ID | 입력 | 통과 조건 |
|---|---|---|
| U1 | D1의 시간 정렬된 case | 적치/반출 상태 전이와 재고 보존, 원본 case 수와 제외 분모 일치, negative dwell 검출, 미래 event 누출 없음 |
| U2 | D5의 작은 CRP 인스턴스 | 알려진 feasible/optimal relocation 수와 맞거나 미최적/불능 사유를 명시 |
| U3 | B1 소형 instance + checker | 모든 차량·재고 제약 통과 및 목적값 일치; BKS는 최적성 증명이 있는 경우만 정답 |
| U4 | B1 공식 infeasible 2종 | 해가 없음을 탐지하거나 탐색 제한 내 증명 불가를 명시; 제약 위반 해를 feasible로 처리 금지 |
| U5 | B2 다품목·확률 수요 | 품목별 수량 보존 및 future-demand masking 테스트 |
| U6 | HiGHS 소형 release 최적화 | 모든 후보 순서를 열거한 독립 정답과 비교; 동일한 objective/제약/시간 순서일 때만 정확 비교 |
| U7 | 아래 10 tick 합성 fixture | overflow와 DWSM을 손계산 정답과 정확히 일치시키기 |

근거: D1 https://data.mendeley.com/datasets/yvp2b4rtp3/1 ; D5 https://github.com/jinboszu/ucrp-idbb/ ; B1 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; B2 https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; HiGHS https://highs.info/

### 단계 2 — 지표의 정확한 분모·관측 구간

H ticks, Δ=0.5분. t=0,…,H−1에서 점유는 해당 구간에 유지되는 값으로 정의하고 t=-1은 시작 직전 상태로 고정한다.

$$N_O=\sum_{t=0}^{H-1}\mathbf1(Y_{t-1}\le K_{t-1},Y_t>K_t).$$

$$M_O=\Delta\sum_{t=0}^{H-1}\mathbf1(Y_t>K_t),\quad A_O=\Delta\sum_{t=0}^{H-1}[Y_t-K_t]_+.$$

N_O는 진입 사건 수, M_O는 초과 지속 분, A_O는 container-min 또는 TEU-min. 시작부터 초과인 경우 별도 left-censored flag를 남긴다. 야드 여러 곳이면 yard별 사건 및 노출분을 따로 합한다. 용량 hard cap에서는 overflow 발생수가 항상 0일 수 있으므로 blocked admission count, 대기 시간, 외부 대기 yard의 물량을 동시에 채점한다. event count만 낮추려고 장시간의 단일 overflow로 몰아가는 것을 방지한다.

각 생산 line l의 요청/미충족 상태를 구분한다. b_lt=1 iff line이 생산 수요를 갖고 설비·인력 등 다른 시작조건은 충족했지만 필요한 자재의 부족 때문에 batch를 시작하지 못한다. 여러 SKU가 부족해도 line당 tick 하나로 센다. w_lt는 외생 계획에서 동결한 비음수 수요 가중치(예: 그 시점 계획상 batch 요구수량; 반복 기회라면 이것을 명시). 정책의 실제 생산량으로 w를 다시 정하면 생산을 못한 정책이 유리해질 수 있으므로 금지한다.

$$DWSM=\Delta\sum_{l,t}w_{lt}b_{lt},\qquad E_D=\Delta\sum_{l,t}w_{lt}\mathbf1(\text{planned demand active}).$$

w가 수량이면 DWSM과 E_D는 quantity-minutes, w=1이면 line-minutes. w의 기준 스케줄·단위·반복계수는 모든 팔에서 고정한다. E_D>0일 때 DWSM/E_D는 무차원 수요 가중 부족 노출 비율이다. 이것을 생산수량당 실제 지연시간으로 부르지 않는다. E_D=0은 N/A. 단위와 정의가 동일한 DWSM의 외부 표준 벤치마크: not found. 본 보고서가 제안한 계측 계약이다.

기존 장부의 OTIF는 기간 내 due인 작지 전체 분모, 미완료는 정시 성공 아님. 종료시점 open-late count 및 quantity를 별도 기록한다. 닫혀야 발생하는 지각비의 비교 왜곡을 진단하기 위해 공식 비용은 유지하면서 다음 보조항을 기록한다.

$$C_{late}^{open}(H)=\sum_{o:\,\text{open at }H} [H-d_o]_+q_or_o.$$

d_o는 due tick, q_o는 작지 수량, r_o는 수량·tick당 지각비율. 부분납품 회계가 있는 경우 엔진 규칙에 맞추어 전체 주문량/미완료량 구분을 추가한다. 보조항은 최종 완료 지각비의 예측이 아니라 horizon까지 이미 경과한 지각 노출의 진단이다.

### 단계 3 — 손계산 가능한 정답 fixture (실측이 아닌 생성 예)

모든 값은 계산 검증을 위한 임의 설정이다. 외부 공장이나 항만 계수의 추정값이 아니다. 10 tick, t=0~9, 30초/tick. 시작 야드 A/B 두 컨테이너, 각각 1 slot. 관측 soft threshold K=2. B의 ready timestamp가 A보다 빠르다. gate-out 기회는 t=0 및 4에서 각각 1개; 다른 tick에는 없음. t=1에 배경 컨테이너 C,D가 각각 1 slot으로 새로 들어오고 해당 window에는 반출할 수 없다. 매 tick 사건순서: 외생 유입 → gate-out 및 receipt → 생산 소비 → 상태 표본. 후보 A/B는 초기부터 가용. gate-out 후 A의 lead=2 tick, B=1 tick, 컨테이너별 수량 10 units. 두 공장 모두 매 tick 1 unit의 새로운 생산기회가 있고 backlog는 이 단위 시험에서 재시도하지 않는다. A 초기재고 1, B 초기재고 10. 공장 저장상한은 이 시험에서 구속하지 않는 것으로 설정한다. w_A=w_B=1. 차량/도크는 해당 두 출고가 가능하도록 fixture에서 고정한다.

| t | FIFO: A 생산부족? | slack: A 생산부족? | 양팔의 야드 점유 |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 |
| 1 | 1 | 1 | 3 |
| 2 | 1 | 0 | 3 |
| 3 | 1 | 0 | 3 |
| 4 | 1 | 0 | 2 |
| 5 | 1 | 0 | 2 |
| 6 | 0 | 0 | 2 |
| 7 | 0 | 0 | 2 |
| 8 | 0 | 0 | 2 |
| 9 | 0 | 0 | 2 |

FIFO는 B를 t=0, A를 t=4 방출해서 A의 receipt가 t=6이다. slack은 A를 t=0 방출하여 t=2 receipt, B는 t=4 방출하여 t=5 receipt. B는 두 팔 모두 부족 없음.

| 기대 정답 (손계산) | FIFO | slack |
|---|---:|---:|
| overflow 진입 횟수 | 1 | 1 |
| overflow minutes | 1.5 | 1.5 |
| overflow slot-minutes | 1.5 | 1.5 |
| DWSM (w=1, line-min) | 2.5 | 0.5 |
| E_D (line-min) | 10 | 10 |
| DWSM/E_D | 0.25 | 0.05 |

즉 해당 fixture의 차이는 DWSM −2.0 line-min, overflow 0이다. **긴급도 우선으로 부족을 줄일 수 있지만 동일 출고수와 시점이면 야드 점유는 반드시 개선되는 것이 아님**을 검사한다. 이 사례는 알고리즘 유효성 단위시험일 뿐 실증 효과 크기가 아니다.

추가 부정 fixture: A와 B의 초기재고/리드타임을 교환하면 긴급도도 재계산해야 한다. A의 BOM에 미입고 필수품목 X를 추가하면 A 컨테이너만 빨리 가져와도 생산이 시작되지 않는 반례가 생긴다. hard capacity 모드에서 t=1 유입 하나가 막히면 overflow가 아닌 blocked-admission을 올바르게 계산해야 한다. 실제 처리시간이 정책과 무관한 고정값이라는 가정을 깨는 시험으로 A의 stack blocking을 추가하고 A의 gate-out이 지연되는지 확인한다. 각 시험의 기대 상태전이·이벤트 우선순위는 사전 고정한다.

### 단계 4 — 비교 팔 및 held-out 검증

실험 팔은 다음처럼 분리한다. 모두 같은 물리 제약 및 정보 가용시점을 사용한다.

| 팔 | 정책 | 역할 |
|---|---|---|
| A | eligible oldest-ready-first (동점 container ID) | FIFO 비교 기준; 운영상 실제 현행 로직도 별도 A0로 봉인 가능 |
| B | minimum slack S, 동점 oldest-ready-first | 공장 긴급도 추가 효과 |
| C | feasible candidates에서 긴급도와 yard 영향 공동 평가, 제한시간 내 해 | 본 연구의 주 가설 |
| D | C의 조건에서 공장 긴급도를 제거하거나 야드 항만 비용을 제거한 ablation 두 팔 | C가 어떤 신호로 효과를 얻는지 확인 |
| O | 소형 instance만 미래 실현 정보를 아는 offline exact oracle | 상한/하한 확인용, 현실 정책 순위와 섞지 않음 |

C의 후보 계획 비교 목적식 예:

$$\min_x \sum_{h=0}^{W-1}\{\alpha\Delta\sum_l w_{l,t+h}\widehat b_{l,t+h}+\beta\Delta[\widehat Y_{t+h}-K_{t+h}]_+ + \gamma\widehat C_{transport,t+h}\}.$$

W는 lookahead ticks, alpha·beta·gamma는 항의 단위를 비용으로 맞추거나 정규화하는 사전 동결 가중치. 대안으로 overflow를 허용 상한으로 제한하고 shortage를 최소화하는 epsilon-constraint 방식을 써서 가중치 추정 불확실성을 줄인다. 외부 논문이 제안한 TAKT 최적 가중치 또는 효과 수치: not found. 이 목적은 IRP 운송/재고 제약 및 MAPS 야드 모델의 검증 구조에 착안했지만 특정 논문 목적함수를 그대로 인용한 것이 아니다. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://github.com/spartalab/port-simulation

보드 분할 제안: Leipzig/Regensburg, Škoda, Mikawa, Asan 네 판을 설계·튜닝용으로, Spartanburg를 한 번만 개봉할 내부 held-out으로 지정한다. 기존에 Spartanburg에 튜닝했다면 새 unseen scenario와 seed bank를 봉인하며 원래 판을 held-out이라고 부르지 않는다. 추가 검증은 leave-one-board-out으로 하되 매 fold마다 별도 정책 선택과 hold-out 방식을 기록한다. 선택 이유는 지역/운송 네트워크를 바꾼 전이 시험이지 외부 자료로 Spartanburg가 검증됐다는 뜻이 아니다. B5의 A/B/X 분리 구조를 참조했다. https://roadef.org/challenge/2016/en/instances.php

8.6일 finite horizon, 30초 tick, 동일 시작상태·수요·선박 유입·장비 불능 등 외생 실현을 각 seed pair에서 공유한다. 정책별 의사결정 횟수가 다르므로 단순 동일 seed 호출 순서가 동일 외생 실현을 보장한다고 가정하지 않는다. 이벤트 key(유형, 자원, 고정된 외생 ID, 시각)에 의해 분리된 random stream 또는 미리 만든 exogenous tape를 사용한다. 경로에 의해 발생 여부가 달라지는 내생 사건을 억지로 같은 결과로 고정하지 않는다. seed=1000은 HGS 문서 예시일 뿐 내부 시드 선정과 무관하다. 기존 프로젝트 15쌍 사례는 참고하고 필요한 표본수는 pilot의 paired variance와 판정 계약으로 정하며 fixed n 또는 사전등록 sequential rule을 쓴다.

각 판에서 seed s에 대한 paired difference d_s=M_C,s−M_A,s를 계산한다. 평균 d_bar=(1/n)Σd_s 및 표본 표준편차 s_d를 저장한다. 독립 seed pair 및 적절한 분포 가정 하에서 paired t interval은 다음과 같다.

$$\bar d\ \pm\ t_{1-\alpha/2,n-1}\frac{s_d}{\sqrt n}.$$

0이 많은 overflow와 비대칭 차이는 paired bootstrap 또는 사전에 정한 민감도 분석을 함께 제안한다. 통계적 절차를 적용하기 전 seed 단위 독립성을 검사한다. 동일 seed의 tick들을 독립 표본처럼 사용하지 않는다. 실험 통계 기법 참고(기존 조사에 있는 CRN 원전): Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 . 판정 임계치·신뢰수준은 내부 계약으로 확정하고 사후 변경하지 않는다.

### 단계 5 — 반증 및 판단

사전등록 시 m_O(overflow event/duration/severity 허용 악화), m_D(최소 실질 DWSM 개선), m_C(비용), m_F(OTIF), 법규 및 blocked-order guardrail을 동결한다. 모든 margin의 현실적 수치: 공개 검증 근거 not found; 프로젝트 소유자가 정해야 하며 이 연구는 임의 수치를 보편 기준으로 제시하지 않는다.

- 주 성공 조건: held-out에서 C−A DWSM paired 차이의 사전선언 신뢰구간 상한이 −m_D 미만이고, overflow의 사건·지속·severity 및 hard-cap blocked admissions가 사전 허용 범위를 통과한다. OTIF·공식 비용·종료 open-late 진단 및 법규 조건도 동시에 확인.
- C−A DWSM이 개선되지 않거나 overflow/법규가 악화되어 계약 위반이면 C 채택 실패. 신뢰구간이 넓어 개선과 악화 모두 가능하면 결론 불충분으로 분류하고 개선 입증으로 해석하지 않는다.
- B의 slack 순위가 자주 바뀌지만 부족 시간 및 생산효과가 개선되지 않으면 depletion proxy 가설을 반증하는 결과로 본다. 특히 BOM X 반례 및 공급망 상류 지연의 영향 확인.
- C가 FIFO보다 성능이 좋더라도 oracle만 미래정보를 볼 수 있도록 한 masking 검사, 수량보존 검사, 재현 로그 검사 또는 외부 unit checker 중 하나가 실패하면 구현 결함을 먼저 수정한다.
- 실제 공장 공동 이력이 확보되기 전에는 현실에서의 효과를 검증했다고 보고하지 않는다. 현 단계에서 통과 가능한 것은 알고리즘 정합성, 독립 부분 모형 및 내부 합성 판에서의 비교뿐이다.

## 7. 이번 시각의 증거 수준과 남은 결손

| 증거 질문 | 판정 |
|---|---|
| 실제 터미널 case-level process event history 공개? | 확인: D1, CC BY 4.0. 항만 전량의 정확한 용량·점유 시계열은 조건부 |
| 실제 수입 화물의 release-to-plant usable-receipt 분포 공개? | not found |
| 동일 컨테이너의 목적공장·품목·입고·MES/ERP stock 및 소비 이력 공개? | not found |
| 실측에 근거한 yard retrieval 확률의 공개 파생 자료? | 확인: D4. 수출 40-ft 자료에 한정 |
| 야드 재배치 exact solver와 test data? | 확인: D5. 연구 목적 범위 내, 라이선스 구분 |
| 재고경로 공개 benchmark와 독립 checker? | 확인: B1/B5. 일반적 IRP/산업형 가스 물류이며 실제 자동차 항만 연계는 아님 |
| 시간변동 수요 신규 benchmark 전체 원본? | 논문 메타데이터 확인, 구체 다운로드 및 라이선스 not found |
| 실제 자동차 라인 정지/OTIF 개선율 및 적정 overflow 임계치? | not found |
| 이번 조사의 원자료 전 행 실행/재현? | 미수행. 공식 배포·메타데이터·공개 본문/README 확인과 독립 fixture 계산까지 수행 |

정리하면 공장별 고갈시간을 넣는 방법은 공개 연구의 입력과 알고리즘을 조합하여 **반증 가능한 가설로 설계**할 수 있다. 그러나 외부에서 재사용 가능한 데이터가 있다 해서 전체 도메인의 현장 성능이 검증된 것은 아니다. 이번 시각에서 가장 중요한 투자 대상은 더 많은 우선순위 공식을 찾는 것보다, D1의 관측 로그와 B1의 독립 checker를 연결할 수 있는 계측 및 재생 계약을 만드는 것이다.

## 8. 이번 시각이 TAKT에서 바꾸는 것 → 근거

| 권고 | 근거 URL |
|---|---|
| 실제 항만 이벤트 자료부터 수집해 discharge/stack/gate-out의 상태 머신 및 부분 체류분포를 검사 | https://data.mendeley.com/datasets/yvp2b4rtp3/1 ; https://doi.org/10.1016/j.dib.2024.110906 |
| 항만 처리시간과 공장 usable receipt를 분리하고 관측시점·발생시점을 기록 | https://developer.apmterminals.com/api/6 ; https://dcsa.org/standards/track-and-trace |
| 야드 재배치를 수입 정책 효과로 오인하지 말고 확률 오차 및 작은 적치장 기준해 검증에 이용 | https://data.mendeley.com/datasets/3j52cjrm52/3 ; https://doi.org/10.1016/j.aei.2025.103112 ; https://github.com/jinboszu/ucrp-idbb/ |
| IRP 1,040개 인스턴스/독립 checker로 재고와 차량 제약을 따로 검증하고 infeasible 2종을 부정 시험에 사용 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| 다품목·시간변동·다단계 인스턴스를 보완하며 자동차 BOM의 동시 필요성은 내부 시험으로 분리 | https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; https://www.leandro-coelho.com/instances/stochastic-and-dynamic-inventory-routing/ ; https://doi.org/10.1016/j.ejor.2023.08.010 |
| 작은 공동 release 모델은 MIT 솔버로 기준해를 생성하고 전체 DES 정책의 성능과 구분 | https://highs.info/ ; https://github.com/spartalab/port-simulation |
| A/B/X 방식의 독립 checker와 미사용 판/시드, 고정 실행시간 계약을 도입 | https://roadef.org/challenge/2016/en/instances.php ; https://roadef.org/challenge/2016/en/qualification.php |
| 실제 synchronized yard–plant stock 자료 없이는 외부 공동 실증을 주장하지 않고 overflow 및 DWSM을 내부 반증 지표로 계측 | https://data.mendeley.com/datasets/yvp2b4rtp3/1 ; https://github.com/vidalt/HGS-IRP/tree/main/Data ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q107/webgpt.md |
