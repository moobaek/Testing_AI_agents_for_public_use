---
id: Q124-webgpt
question_id: Q124
domain: simulation-evaluation
source: webgpt
title: 물류 시뮬레이션(디지털 트윈) 타당성 확인 — 현장이 받아들이는 오차
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q124 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q124 연구 보고서 — 공장 물류 시뮬레이션·디지털 트윈의 실측 검증과 의사결정 적합성

조사일: 2026-11-28. 조사 방식: 일반 채팅에서 웹 검색, 원문 및 공식 표준·데이터 저장소 확인. Deep Research 미사용.

## 0. 결론 및 증거 판정

**핵심 결론: 공장 물류 시뮬레이터의 합격은 '전체 평균이 현실과 5% 이내'라는 한 줄로 정의할 수 없다. 사용 목적, 적용 영역, 실측 기준, KPI별 허용 오차, 독립 표본 단위, 불확실성과 정책 판정 오류를 먼저 정해야 한다.** VDI 3633 Blatt 13의 공개 초안과 Sargent의 시뮬레이션 V&V 연구는 이 목적 중심 접근을 지지한다. 근거: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://doi.org/10.1057/jos.2012.20 .

- **확립:** 개념 모델, 입력 데이터, 실행 모델 및 운영 출력의 적합성은 별도로 평가한다. 개발 데이터와 검증 데이터의 분리, 반복 실행의 통계 분석 및 사용 목적에 따른 허용 범위 사전 정의가 중요하다. 출처: Sargent (2013), Journal of Simulation 7, 12–24, https://ics-websites.science.uu.nl/docs/vakken/msosi/VerificationValidationSargent.pdf ; Rabe, Spieckermann, Wenzel (2009), Winter Simulation Conference (WSC), https://informs-sim.org/wsc09papers/242.pdf .
- **사례·관행:** 과거 생산실적과의 비교, 현장 전문가의 검토, 공정·자원별 분포, 극단 조건, 민감도 분석 및 복수 반복 실행을 결합한다. 처리량 오차 5% 이내라는 사례가 있으나, 이는 실험 조건별 실측 결과 또는 해당 연구의 합격 기준이지 국제 보편 기준이 아니다. 출처: Miqueo et al. (2022), Procedia CIRP, https://doi.org/10.1016/j.procir.2022.05.175 ; Sargent (2013), 위 원문.
- **쟁점/주의:** 실제 데이터와의 평균 차이가 통계적으로 유의하지 않다는 사실은 실용적 동등성의 증명이 아니다. 평균 처리량이 맞더라도 재공품, 대기시간, 이용률, 정책 순위가 틀릴 수 있다. 출처: Lakens (2017), Social Psychological and Personality Science, https://doi.org/10.1177/1948550617697177 ; Behrendt et al. (2025 온라인/2026 권호), Journal of Intelligent Manufacturing, https://doi.org/10.1007/s10845-025-02572-x .
- **not found:** 모든 자동차 OEM, 모든 물류망, 모든 운용 상태에 적용되는 throughput ±5%, lead time ±10%, utilisation ±5% 같은 규범적 합격표; VDI 3633 Blatt 13 최종판 전문 및 그 안의 일률적 수치 규정; BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 실제 입고·트럭·도크·작지·재고를 동일 시계열로 연결한 공개 원자료와 해당 공장별 공식 검증 오차. 본 검색 범위에서 확인하지 못했다. 미확인은 부존재 증명이 아니다.

### 0.1 조사 범위와 가정

프로젝트가 제공한 00-PROJECT-BRIEF.md(2026-11-28)를 배경으로 사용했다. 이 내부 요약에 따르면 TAKT 자동차 인바운드 물류 판은 허브, 부품 공급·상류 공장, 조립 공장, 트럭을 모델링하고, 틱은 30초, Leipzig 판은 24,780틱이다. 계산상 743,400초 = 206.5시간 = 약 8.604일이다. 작지는 release/due/quantity를 가지며 조립 배치는 재고·수요·라인 상태에 의존한다. 정지 및 지각 비용과 차량 비용을 장부에 기록하고 동일 시드 짝으로 정책을 비교한다. 내부 요약은 잠정 측정이며 공개 논문이나 실제 OEM 실측 자료가 아니다. 내부 파일의 외부 공개 URL: not found. 이 보고서는 OEM과 협력 관계 또는 실제 공장 검증 완료를 가정하지 않는다.

연구 대상은 현장의 업무 의사결정용 DES 및 실제 상태와 연계된 디지털 트윈이다. 게임의 재미·난이도 조정은 별도 목적이다. 아래 수식의 KPI 정의, 테스트 설계, 초기 허용 범위는 TAKT에 대한 제안이며 코드나 실측 원장을 실행한 결과가 아니다.

증거 등급: A = 표준 공식 공개 자료·정식 방법론 원문; B = 산업 사례 논문에서의 직접 관측 비교; C = 학위논문·실험실·제한적 자료 또는 검색에서만 확인된 발행기관 기록; P = 본 보고서의 설계 제안. B/C의 개별 수치는 보편 규칙으로 승격하지 않는다.

## 1. 표준과 문헌 — 무엇을 검증하는가

| ID | 문헌·기관·연도 | 확인한 내용 및 범위 | 원문 URL |
|---|---|---|---|
| S1 | VDI, VDI 3633 Blatt 1, 2014-12, Fundamentals | 물류·물자흐름·생산 시스템의 시뮬레이션 연구 준비, 수행, 평가의 기본 틀. 공식 페이지 확인; 전문은 유료 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| S2 | VDI, VDI 3633 Blatt 13, 2023-02, Verification and validation | 공개 공식 페이지는 Entwurf/Draft, 14쪽, 독일어, 이의제기 기한 2023-07-31로 표시. 데이터·모델·결과의 정확성과 목적 적합성 검토; 공식 공개 목차/서론에 합격 기준, 책임, 문서화, 단계별 활동이 명시됨. 본문 전체 미열람 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://www.vdi.de/fileadmin/pages/vdi_de/redakteure/richtlinien/inhaltsverzeichnisse/3318788.pdf |
| S3 | Robert G. Sargent, 2013, Verification and validation of simulation models, Journal of Simulation 7(1), 12–24 | 목적 및 적용 범위별 허용 정확도, 개념/데이터/코드/운영 타당성, 검증 기법, 문서화. 원문 확인 | https://doi.org/10.1057/jos.2012.20 ; https://ics-websites.science.uu.nl/docs/vakken/msosi/VerificationValidationSargent.pdf |
| S4 | Markus Rabe, Sven Spieckermann, Sigrid Wenzel, 2008, VDI-Buch, Springer; 2009, WSC | 독일 생산·물류 분야의 단계별 V&V 절차. 각 단계의 산출물과 전제조건을 평가. 2009 WSC 원문, 2008 도서 소개 확인 | https://doi.org/10.1007/978-3-540-35282-2 ; https://informs-sim.org/wsc09papers/242.pdf ; https://doi.org/10.1109/WSC.2009.5429641 |
| S5 | ISO 23247 시리즈, 2021; Guodong Shao, Joe Hightower, William Schindel, Manufacturing Letters 35, 24–28 (2023 권호, NIST 기록 2022-12-16) | 제조 디지털 트윈의 틀과 전 수명주기 VVUQ(verification, validation, uncertainty quantification) 필요성. 신뢰도는 VVUQ 외 요소도 포함. NIST 공식 서지 및 초록 확인 | https://www.nist.gov/programs-projects/digital-twins-advanced-manufacturing ; https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933097 |
| S6 | Robert G. Sargent, 2015, An interval statistical procedure for use in validation of simulation models, Journal of Simulation 9(3), 232–237 | 허용 정확도 구간과 검정의 두 종류 오류를 고려하는 절차. 초록 확인, 유료 본문은 not found | https://doi.org/10.1057/jos.2014.30 |
| S7 | Daniël Lakens, 2017, Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses, Social Psychological and Personality Science 8(4), 355–362 | TOST, 최소 중요 효과 크기에 근거한 동등성 한계 사전 설정. 검색에서 제공된 원문 발췌 확인, 발행사 직접 열기는 timeout | https://doi.org/10.1177/1948550617697177 ; https://pure.tue.nl/ws/files/80918653/lakeequi2017.pdf |
| S8 | Averill M. Law, 2023, Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas, WSC | 반복 실행, 초기화·실행 기간과 출력의 통계 정밀도 분석. 원문 확인 | https://www.informs-sim.org/wsc23papers/124.pdf |

**VDI 규범에 대한 해석 한계:** S2 공개 목차 5.1은 합격 기준의 수립, 6.3은 V&V 기록, 6.4는 적용별 계획을 다룬다. 따라서 특정 퍼센트를 VDI 강제 기준이라고 인용하지 않는다. 최종판 유무 및 유료 본문에 있는 세부 규칙은 not found. ISO 23247도 제조 디지털 트윈의 구조·연계를 다루는 틀이며 아래 제안 수치의 출처가 아니다. 근거: S2 및 S5 URL.

### 1.1 TAKT에 필요한 검증 층위 (P)

| 층위 | 질문 | 통과 증거 |
|---|---|---|
| 개념 타당성 | 실제 작업의 중요한 인과·제약을 반영했는가? | 공정도, 배차·휴식·도크·재고/배치 규칙, 현장 담당자 서명 |
| 데이터 타당성 | 기록의 시간·단위·누락·대표성이 적절한가? | 데이터 사전, 수집 시각, 관측 누락률, 시각 보정, 모집단 구성 |
| 구현 검증 | 명세를 코드가 그대로 수행하는가? | 단위·불변식·경계·결정론적 추적·복원 재현 테스트 |
| 운영 타당성 | 특정 사용 영역에서 실제 출력과 충분히 일치하는가? | 봉인된 기간·현장에 대한 KPI 오차, 분포, 예측구간, 실패 사례 |
| 정책 타당성 | 대안 정책의 효과와 순위를 맞히는가? | 현장 개입 또는 독립적인 미래 대조의 효과 차이와 불확실성 |
| 운영 중 신뢰성 | 시간이 지나도 유효한가? | 데이터 신선도, 버전·보정 이력, drift/재검증·사용 중지 규칙 |

앞 네 층위는 Sargent/Rabe 절차의 프로젝트용 구체화, 마지막 두 층위는 운영 목적 및 NIST VVUQ의 확장 제안이다. 출처: https://doi.org/10.1057/jos.2012.20 ; https://informs-sim.org/wsc09papers/242.pdf ; https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing .

## 2. (a) 결정 및 측정량의 운영적 정의

### 2.1 결정 시점과 정보 집합 (P)

시점 t에서 배차 정책 π는 관측 가능한 정보 집합 I_t로부터 행동 a_t = π(I_t)를 선택한다. t는 의사결정 틱; a_t는 다음 적재·배송·경유·대기·복귀 등 허용된 배차 행동이다. I_t에는 관측된 차량 위치/가용/적재 상태, 누적 운전 및 휴식 시간, 공장별 현재 재고·라인 상태, 당시 발행·수신된 주문 및 수요 계획, 도크 예약과 수신된 교통·설비 정보만 포함한다. 예고된 미래 계획은 그 시점의 버전만 허용한다. 미래의 실제 고장, 교통, 주문 취소, 완료된 납기, 내부 난수 및 고장 주입 정답은 정책 입력이 아니다.

모든 이벤트에 event_time(실제 발생), observed_at(시스템이 수신하여 사용 가능해진 시각), revision_id(수정 버전), source를 둔다. 재현에서 event_time ≤ t 및 observed_at ≤ t인 상태만 사용한다. 미래 입력을 실측값으로 고정해 비교하는 retrospective replay는 원인 분해용이며 prospective forecast와 결과를 분리한다.

- 목적 1: 기존 정책에서 다음 8.6일의 물류·생산 KPI를 예측한다.
- 목적 2: 기존 정책 대비 배차 대안의 비용·정시율·정지 시간 개선을 예측한다.
- 목적 3: AMS의 경우 실제 감지 가능 시점의 정보로 조치 후보를 선택하고 물리 해소 및 경제 조건을 검증한다. 시뮬레이터 내부의 정답은 평가용으로만 사용한다.

이 구분은 IBM의 단기 공장 시뮬레이션에서 역사 자료 기반 예측과 사후 실제 장비 가용률을 사용한 비교를 나누었던 사례에서 영감을 얻은 제안이다. 출처: Bagchi et al. (2008), WSC, https://www.informs-sim.org/wsc08papers/250.pdf .

### 2.2 배포 모집단과 추정 대상 (P)

모집단을 '자동차 OEM 전체'로 선언하지 말고 버전 v, 대상 판 b, 실제 가동 조건 h, 기간 길이 H, 기존 정책 A 및 후보 B, 관측 정보 계약 I_t로 정의한다. 정상/피크 수요, 주말/교대, 도크 병목, 공급 차질, 차량 부족 등은 사전에 배타적 층으로 정하거나 복합 원인 그룹을 정의한다.

비용을 낮추는 정책의 효과는 다음과 같이 정의한다.

$$
\Delta_C = E_{X\sim P_*}[C_A(X)-C_B(X)] .
$$

$X$는 하나의 독립 배포 에피소드의 초기 상태와 외생 환경; $P_*$는 실제 배포 목표의 분포; $C$는 동일 시간 구간의 비용(장부 화폐 단위/에피소드). 양수는 B의 절감. 정시율 개선은 $\Delta_O=E[O_B-O_A]$로 정의하고 O를 0~100%로 보고하면 단위는 퍼센트포인트(pp)이다. 해당 평균은 에피소드 동일 가중인지 작지/생산량 가중인지 선등록한다. 별도로 총비용 비율을 평가하려면 $100(1-E[C_B]/E[C_A])$를 사용하며 각 에피소드 비율의 평균과 같다고 가정하지 않는다.

실측 배포 비중이 없으면 판/고장 균등 평균은 '벤치마크 평균'이고 실제 배포 평균은 not found. 같은 시드 여러 팔, 같은 초기 상태에서 여러 고장을 주입한 결과는 독립 현장 표본을 늘리지 않는다. 방법 근거: Law (2023), https://www.informs-sim.org/wsc23papers/124.pdf ; Penn State STAT 506 층화 추정, https://online.stat.psu.edu/stat506/Lesson06 .

### 2.3 KPI 사전 — 분자·분모·경계 일치 (P)

시간 구간 $[t_0,t_1)$, 길이 $H=t_1-t_0$ [h], 완료량 $q_j$ [개], 완료 시각 $c_j$ [h], release $r_j$ [h], due $d_j$ [h], 설비 집합 $R$를 사용한다. H를 시간으로 변환할 때 프로젝트 틱당 30초를 적용한다. 구간 경계의 이벤트 순서(종료 틱 포함 여부)는 측정·모델 모두 동일하게 한다.

| KPI | 정의 및 단위 | 동일 비교를 위한 조건 |
|---|---|---|
| 처리량 TH | $\sum_{j:c_j\in[t_0,t_1)}q_j/H$ [양품 개/h]; 별도 완료 작지 건/h | 배치 시작량이 아니라 완료된 양품, 제품군·집계 경계·달력시간 통일 |
| 생산 리드타임 LT | $L_j=c_j-r_j$ [h]; 평균 $\sum L_j/n$, 중앙값, P90 | release→양품 완결, 완료 cohort와 release cohort 구별 |
| 운송 리드타임 | $t_{\mathrm{receipt}}-t_{\mathrm{dispatch}}$ [min/h] | 출발, 도착, 도크 접안, 하역완료, 재고 사용 가능을 구분; 공급 요청→가용도 별도 |
| 도크 대기 | $t_{\mathrm{dock\ start}}-t_{\mathrm{gate\ arrival}}$ [min] | 예약시간과 실도착을 혼동하지 않음; 대기 중인 미완료 차량 포함 별도 |
| 자원 이용률 U | $100\sum_{r\in R}T_{\mathrm{busy},r}/\sum_{r\in R}T_{\mathrm{eligible},r}$ [%] | busy/eligible 정의 고정; 예정시간, 전체시간, uptime 기준을 따로 보고 |
| 가용률 A | $100 T_{\mathrm{up}}/T_{\mathrm{scheduled}}$ [%] | 고장·예방정비·교대의 포함 여부 명시. U와 A, OEE 혼용 금지 |
| 트럭 상태별 시간 | $100T_{\mathrm{state}}/\sum_s T_s$ [%] | 적재 주행, 빈 주행, 적하역, 대기, 휴식, 비가용 상호 배타 분류 |
| 평균 재고/WIP | $\int_{t_0}^{t_1}W(t)dt/H$ [개]; 틱 합으로 적분 | 같은 보관·운송 경계, SKU 및 재공/완제품 구분 |
| 결품 정지시간 | $\Delta t\sum_t 1\{\text{수요 있음, 라인 사용 가능, 필요한 자재 부족}\}$ [h 또는 plant-h] | 고장·계획 휴업·다른 제약과 분리, 라인 중복 집계 규칙 명시 |
| 프로젝트 정시율 | $100\sum_{j\in D}1\{c_j\le d_j,\ c_j\le t_1\}/|D|$, $D=\{j:d_j\in[t_0,t_1)\}$ | due cohort 고정; 미완료는 실패, 분모 0이면 NA. 수량 충족을 별도로 검증하지 않으면 일반 OTIF(정시·정량)와 구별 |
| 미완료 | $N_{\mathrm{open}}(t_1)$ [작지 건], 잔여수량 [개], 이미 지각한 작지 수 | 종료 조건에 관계없이 별도 기록 |
| 지각 노출 | $\sum_j q_j[\min(c_j,t_1)-d_j]_+$ [개·h], 미완료 $c_j=+\infty$ | due가 시작 이전이면 시작 이전 누적분을 빼거나 초기 부채로 명시; 수량 원장과 일치 |

위 정의는 프로젝트용 계약이다. 실제 문헌에서 route별 처리량·cycle time, machine group별 uptime·utilisation을 비교한 근거: Behrendt et al., https://doi.org/10.1007/s10845-025-02572-x . Sargent의 목적별 출력 정의: https://doi.org/10.1057/jos.2012.20 . 실제 자원 이용률 분모 불일치 사례: van den Heuvel (2021), https://pure.tue.nl/ws/portalfiles/portal/174234088/Master_Thesis_Sander_van_den_Heuvel.pdf .

**종료 절단:** 완료 작지만 리드타임을 계산하면 긴 미완료 작지를 누락한다. 제안: release cohort에 대해 후속 관측 기간을 별도로 두거나, 고정 H의 완료 비율·미완료 나이와 함께 보고한다. 추가로 모든 시작/미완료를 포함하는 제한 평균 리드타임 $\operatorname{RMST}(\tau)=\int_0^\tau S_L(u)du$를 사용할 수 있다. $S_L(u)=P(L>u)$; u, τ는 시간이며 우측 검열이 독립적이라는 조건을 점검한다. 단순한 고정 관측 구간에서는 최초 release 시각별 검열 차이도 기록한다. 이 프로젝트의 종료 시 미완료 지각 비용 0 문제는 내부 요약의 잠정 가설로, 새 평가 장부와 구 장부를 병행해 검증할 것을 제안한다. 일반 역사 검증 원칙: https://ics-websites.science.uu.nl/docs/vakken/msosi/VerificationValidationSargent.pdf . TAKT 전용 절단 보정 및 허용 기준을 확정한 외부 연구: not found.

## 3. (b) 운영 검증 기법과 수식

### 3.1 현장 기준 데이터와 단계별 시험

Sargent (2013), Rabe et al. (2009)의 원문을 기반으로 한 TAKT 매핑이다. https://ics-websites.science.uu.nl/docs/vakken/msosi/VerificationValidationSargent.pdf ; https://informs-sim.org/wsc09papers/242.pdf .

| 기법 | 수행 방법 (P) | 실패의 사례 |
|---|---|---|
| Face validation | 배차 담당, 라인·도크·자재 담당자와 명세·애니메이션·로그 검토 | 실제로 불가능한 동시 배치/하역 허용 |
| Trace/event validity | 차량·작지 식별자 기준 실제와 모델의 이벤트 순서, 발생수, 대기 분포 비교 | 같은 팔레트 중복 인수, 도착 이전 하역 |
| Historical validation | 앞 기간에서 보정, 뒤의 봉인 기간으로 평가 | 같은 실제 KPI에 적합시킨 뒤 동일 기간에서 정확도 주장 |
| Extreme/degenerate tests | 수요 0, 전 부품 결품, 도크 0, 공급 무제한, 단일 차량, 과부하 | 소비·출하가 불가능한 상황에서 정상 생산 |
| Internal validity | 동일 입력 조건에서 독립 난수로 복수 반복 | 시드별 변동이 큰데 단일 결과만 보고 |
| Operational graphics | 시간대별 재고·큐·정지·처리량 및 자원 상태 비교 | 주간 평균 일치하나 교대 직후 피크 누락 |
| Sensitivity | 수요, 처리시간, 도크, 차량수, 고장/수리분포 변화에 대한 반응 비교 | 실측에서는 부족이 증가하는데 모델은 감소 |
| Predictive validation | 과거에서 동결한 예측을 미래 관측과 대조 | 실제 미래의 고장 정보를 미리 제공한 예측만 성공 |
| Independent review | 구현 담당자 이외 판정자, 모델 가정과 증거를 기록 | 모델 작성자 자신이 합격 기준을 결과 보고 난 뒤 완화 |

실측 데이터 우선 목록(P): MES/ERP 작지·BOM·생산 완료·폐기·라인 정지, WMS 재고 입출고·가용시각, TMS/GPS 운송 및 법정 휴식, 도크 gate-in/out·하역 이벤트, 교대·정비 캘린더, 당시 계획 버전과 실제 변경, 비용 항목별 근거. 물류 판에 물리 lot identity가 없으면 실제 lot 추적 검증을 주장하지 말고 SKU/수량 흐름까지만 인정한다(내부 제약). 관측할 수 없는 작업은 not found로 표시한다. NIST의 실제 제조 데이터 수집 사례: https://www.nist.gov/laboratories/tools-instruments/smart-manufacturing-systems-sms-test-bed ; lot 및 resource state 기반 실제 공장 모델 사례: https://doi.org/10.1007/s10845-025-02572-x .

### 3.2 결정론적 불변식 및 해석적 검증 (P)

SKU별 보존식:

$$
I_{p,k}(t+\Delta t)-I_{p,k}(t)=A_{p,k}(t)-D_{p,k}(t)-B_{p,k}(t)+M_{p,k}(t).
$$

I는 공장 p의 품목 k 재고 [개], A는 기간 내 입고, D는 출고, B는 생산 투입, M은 순 생산/조정 [개]. 동일 이벤트 이중 계상 금지; 손실·스크랩·외부 유입은 별도 부호 및 장부. 차량 수량/용량, 트럭 상태 시간, 도크 capacity, 작지 종료의 유일성도 불변식으로 둔다. 배치 변환에는 BOM 및 수율을 반영한다.

정상상태의 대기열 점검: Little (1961), Operations Research 9(3), 383–387, $L=\lambda W$ (L: 시스템 내 평균 수량 [개], λ: 유효 흐름률 [개/h], W: 평균 체류 [h]). 원 논문의 정상성·유한 평균 등 조건에 유의. 출처: https://doi.org/10.1287/opre.9.3.383 .

유한기간 비정상 판에서는 다음의 표본경로 면적식을 검증에 사용한다.

$$
\int_{t_0}^{t_1}N(t)dt
=\sum_j [\min(c_j,t_1)-\max(r_j,t_0)]_+ .
$$

N(t)는 동일 경계 내 개체 수; 구간에 존재하는 모든 개체(초기 WIP 및 종료 시 미완료 포함)를 합한다. 좌우는 개·h이다. 위 식은 시간구간 교집합의 면적 항등식으로, 구현이 틀리면 불일치한다. 종료 cohort 완료 평균만으로 Little 식을 기계적으로 적용하지 않는다. Little의 표본경로 설명: https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf (John D. C. Little, 2011, Operations Research, 50주년 논문).

### 3.3 오차 정의와 동등성 (P)

독립 현장 검증 블록 i = 1,…,n (예: 독립 생산 주 또는 공장-기간); 실제 KPI $y_i$; 같은 초기 상태 및 당시 정보로 실행한 R개 시드의 평균 $\hat y_i=R^{-1}\sum_{r=1}^R y^{sim}_{ir}$. 단위는 원 KPI 단위. 오차 $e_i=\hat y_i-y_i$.

$$
\mathrm{Bias}=\frac1n\sum_i e_i,\quad
\mathrm{MAE}=\frac1n\sum_i|e_i|,\quad
\mathrm{RMSE}=\sqrt{\frac1n\sum_i e_i^2}.
$$

$$
\mathrm{RE}_i=100\frac{e_i}{y_i},\quad
\mathrm{APE}_i=|\mathrm{RE}_i|,\quad
\mathrm{MAPE}=\frac1n\sum_i\mathrm{APE}_i,\quad
\mathrm{WAPE}=100\frac{\sum_i|e_i|}{\sum_i|y_i|}.
$$

RE/APE/MAPE는 $y_i\ne0$일 때만 정의. WAPE도 분모 양수일 때만. 0에 가까운 결품 정지, 고장, 지각 등은 절대 오차(분/건/개)와 발생 여부로 평가한다. 이용률은 두 값을 0~100%로 표시한 뒤 $e_i=U^{sim}_i-U^{obs}_i$ [pp]를 기본 지표로 쓴다. 예: 80%→76%는 −4pp, 상대 오차 −5%이며 둘은 다르다. 편향 상쇄를 피하기 위해 signed bias와 MAE/WAPE, 분포 꼬리를 함께 표시한다. 식은 산술적 정의; 상대 오차 비교의 실제 사례: https://doi.org/10.1016/j.procir.2022.05.175 ; https://pure.tue.nl/ws/portalfiles/portal/174234088/Master_Thesis_Sander_van_den_Heuvel.pdf .

독립 블록의 오차 평균 $\bar e$와 표본 표준편차 $s_e=\sqrt{\sum_i(e_i-\bar e)^2/(n-1)}$에 대해:

$$
CI_{1-\alpha}=\bar e\pm t_{1-\alpha/2,n-1}\frac{s_e}{\sqrt n}.
$$

$t$는 Student t 분위수. 블록 차이의 독립성과 정규성(또는 평균의 적절한 근사)이 전제이며, 하루 안에 수천 이벤트가 있어도 n이 그 수가 되는 것은 아니다. 연속 일자에 강한 자기상관이 있으면 더 긴 독립 블록을 설정하거나 시간 블록 재표본추출을 사용한다. 반복 실행 자체의 평균 CI는 현실의 모형 오차를 포함하지 않는다. 출처: Law (2023), https://www.informs-sim.org/wsc23papers/124.pdf .

**동등성 판정:** 목표가 '오차가 허용 구간 안'임을 보이는 것이라면 차이 0에 대한 일반 t-test 대신 TOST를 사용한다. 사전 허용 하한 $-\delta$ 및 상한 $+\delta$를 원 단위 또는 상대 오차 단위로 정한다.

$$
H_0:\mu_e\le -\delta\ \text{or}\ \mu_e\ge\delta,\qquad
H_1:-\delta<\mu_e<\delta.
$$

$$
t_L=(\bar e+\delta)/(s_e/\sqrt n),\quad
t_U=(\bar e-\delta)/(s_e/\sqrt n).
$$

α=0.05에서 두 단측 검정 모두 통과하는 것은 동일 가정 아래 90% 양측 CI가 사전 허용 범위 내부에 있는 것과 대응한다. 95% 양측 CI 전체가 들어와야 합격이라고 별도 계약할 수 있으나 이는 더 엄격한 기준이다. 'p>0.05'로 동등성을 선언하지 않는다. 오차 CI가 경계와 겹치면 미확정(추가 독립 자료 필요), 명백히 범위 밖이면 실패, 전부 내부이면 해당 KPI의 평균 동등성 통과. 평균의 동등성은 개별 에피소드 예측 정확도나 꼬리 정확도의 증거가 아니다. 출처: Lakens (2017), https://doi.org/10.1177/1948550617697177 ; Sargent (2015), https://doi.org/10.1057/jos.2014.30 (후자는 허용구간 기반 별도 통계 절차이며 TOST와 동일하다고 주장하지 않는다).

### 3.4 분포·예측구간·조건별 정확도 (P)

평균만으로 평가하지 않고 route/SKU/공장/부하 상태별 ECDF, P50/P90, 정지 길이, 최대 큐, 재고 부족 지속 시간, WIP 시계열을 비교한다. 예측분포 $\hat F_i$의 중앙 90% 구간 $[l_i,u_i]$에 대한 경험적 coverage:

$$
\widehat{\mathrm{cov}}=\frac1n\sum_i1\{l_i\le y_i\le u_i\}.
$$

구간 폭 $\frac1n\sum_i(u_i-l_i)$와 함께 보고한다. 평균 추정의 CI와 개별 미래의 예측구간은 구분하며, 모델 파라미터·관측·구조 불확실성도 가능한 범위에서 포함한다. 명목 coverage의 검증은 독립 블록 단위로 수행; 표본이 적을 때 90%에 가까운 숫자를 강제로 기대하지 않는다. 실제 공장의 KPI 분포 비교 사례: https://doi.org/10.1007/s10845-025-02572-x ; 디지털 트윈 수명주기 UQ 근거: https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing .

### 3.5 같은 시드·공유 기준판·희귀 고장 (P)

동일 조건 h의 독립 시드 짝 i에서 비용 개선 $D_{hi}=C_{A,hi}-C_{B,hi}$를 저장한다. $n_h$는 독립 짝 개수이다. $\bar D_h$ 및 $s_{D,h}$로 짝지은 평균 차이 CI를 계산한다. 동일 시드는 공통 난수(CRN) 설계의 출발점이고, 정책에 따라 난수 소비 순서가 변하면 의도한 외생 사건의 대응이 깨질 수 있으므로 주문·교통·고장·수리 등 외생 스트림을 별도 관리하고 이벤트 키로 검증한다.

$$
\operatorname{Var}(\bar D)=\frac{\sigma_A^2+\sigma_B^2-2\operatorname{Cov}(A,B)}{n}.
$$

공분산 양수이면 차이 분산이 줄고 음수이면 커질 수 있다. 이 수식은 독립 짝의 분산 항등식이다. 참고: 1990 WSC, Use of common random numbers in comparing alternatives, https://doi.org/10.1109/WSC.1990.129543 (초록 확인, 직접 본문 접근 차단); Law (2023), https://www.informs-sim.org/wsc23papers/124.pdf .

A를 B 및 C와 비교하며 동일 baseline run을 재사용하면 $D_1=A-B$, $D_2=A-C$이고,

$$
\operatorname{Cov}(D_1,D_2)=\operatorname{Var}(A)-\operatorname{Cov}(A,C)-\operatorname{Cov}(A,B)+\operatorname{Cov}(B,C).
$$

공유 baseline 때문에 두 개선치의 독립성을 가정할 수 없다. 동일 시드 블록의 모든 팔을 한 행에 보관하고 블록 단위 재표본추출 또는 동시 대비를 사용한다. 여러 정책을 후보 탐색한 뒤 가장 좋은 정책만 사후 보고하지 말고 개발 시드에서 선정하고 봉인 시드·현장으로 확인한다. 여러 독립 개선 주장을 동시에 채택하려면 가족별 오류율을 관리하는 Bonferroni/Holm 등 사전 선택된 절차를 적용한다. 예: m개 구간이면 Bonferroni 양측 각 구간 $1-\alpha/m$. 모든 필수 지표가 통과해야 하는 단일 결합 동등성 주장과 개별 복수 주장도 구분한다. 방법 참고: https://www.informs-sim.org/wsc23papers/124.pdf ; https://tpavlic.github.io/asu-simulating-stochastic-systems/output_analysis/output_analyzer/output_analyzer.html (교육용 통계 구현 및 참조 문헌).

희귀 고장을 의도적으로 과대표집했으면 고장 유형 h의 실제 배포 비율 $w_h$, $\sum_h w_h=1$로 평균을 재가중한다.

$$
\widehat\Delta_*=\sum_h w_h\bar D_h,\qquad
\widehat{\operatorname{Var}}(\widehat\Delta_*)=\sum_h w_h^2\frac{s_{D,h}^2}{n_h}.
$$

이 식은 층 내부 독립 짝, 층 간 독립, 고정된 알려진 가중치, 대규모/복원 표집 또는 시뮬레이션 모집단을 전제로 한다. 유한 모집단 비복원 표집이면 유한모집단 보정, 층 간 같은 시드/초기 상태가 공유되면 공분산 항, $w_h$를 추정하면 가중치 불확실성을 반영한다. 출처: Penn State STAT 506, https://online.stat.psu.edu/stat506/Lesson06 .

예시(가상, 산술 설명): 정상 90%, 희귀 10%의 실제 비중을 가진 배포에서 정상 효과 +2, 희귀 효과 −8 비용 단위이고 두 층을 각각 절반 실험했다면 실험 균등 평균 −3, 배포 평균 0.9×2+0.1×(−8)=+1이다. 실제 비중이 미확인이면 +1을 주장할 수 없다. 정상 조건도 반드시 표집한다. AMS의 주입 고장 별 감지·원인·조치·해소율도 stage별 eligible 분모를 분리하고, 동일 주입 또는 동일 판·시드의 사건은 클러스터로 처리한다. 의도적 희귀고장 샘플의 평균 해소율은 실제 공장의 해소율이 아니다. 실제 TAKT 배포 고장 빈도: not found.

## 4. (c) 산업에서 보고된 오차와 전이 한계

### 4.1 실제 사례 비교 — 절대 오차, 상대 오차, 목표 오차 분리

| 산업·문헌 | 조건 및 비교 | 보고된 수치·판정 | 전이 한계와 원문 URL |
|---|---|---|---|
| 자동차 차체공장 인트라물류, Ilaria Papa, Martina Panico (2026), International Journal of Advanced Manufacturing Technology 144, 3001–3015 | 현장 측정 route cycle time·작업부하와 DES 비교; 결정론 이동시간은 해석식으로 교차 검증 | 연구진은 정상 가동의 집계 목적에 적합하다고 판단. 정량적인 모델 오차 허용 범위 및 실제-모델 쌍별 오차 수치: not found. 기존 route saturation 55–85%, 재편 후 60–85%는 가동 수준이며 오차가 아님 | 공장 내부 AGV/수동 운송 사례이지 공장 간 도로 물류가 아님. https://doi.org/10.1007/s00170-026-18039-z |
| 가전 다품종 소량 조립, Adrian Miqueo, Marta Torralba, José A. Yagüe-Fabra (2022), Procedia CIRP 107, 1461–1466, Fig. 5 | 두 실제 조립라인, 파라메트릭과 FlexSim DES(변동성 있음/없음), 라인간 버퍼·배치 등 반영 | 전체 모델 비교에서 Output 절대 상대오차 <1%, throughput 및 line productivity <5%, labour productivity <3%; 평균 상대오차 1.63%, 최대 4.9%. 변동성 있는 DES의 throughput 상대오차 +1.0%, +2.5% | 공급 결함, 라인 외부 물류 문제, 일부 고장 미모델링; 모델은 처리량을 과대 추정. 외부 물류 제약이 핵심인 TAKT에 수치 직접 전이 불가. https://doi.org/10.1016/j.procir.2022.05.175 ; https://zaguan.unizar.es/record/121198/files/texto_completo.pdf |
| Seagate 기록 헤드 웨이퍼 fab, Navdeep S. Grewal, Alvin C. Bruska, Timbur M. Wulf, Jennifer K. Robinson (1999), WSC, 843–849 | 램프업 공장의 설비 수·이용률은 비교적 비슷했으나 cycle time 과소 예측; 실제 시작량·설비 수·작업자·재작업·dedication 등 수정 | 프로젝트 목표는 전체 cycle time이 실측 대비 25% 이내. 주요 흐름에 대부분의 상세 사항 추가 후 실측보다 약 5% 높아짐; 전담 작업자 그룹 상세를 추가하면 더 높아짐 | 25%는 당시 프로젝트 목표, 5%는 특정 수정 및 검증 기간 결과. 독립 홀드아웃 및 최종 전체 SKU 정확도: not found. https://www.informs-sim.org/wsc99papers/122.PDF |
| IBM East Fishkill 300mm fab, Sugato Bagchi, Ching-Hua Chen-Ritzo, Sameer T. Shikalgar, Michael Toner (2008), WSC, 2021–2029 | 매일 현재 WIP 기반 수일 예측; 날짜별 20회 반복; 실제 가용률 사후 적용 비교를 별도 제시 | 7일 horizon×4 시작일의 X-factor(대기+처리시간/순수 처리시간) 상대 편차: 생산 lot +4.3,+4.3,+1.2,+9.2%; 개발 lot −5.1,−4.1,+1.5,+0.2%. 저자는 4주 평균 오차 <5%라 기술. 개별 오차는 이를 넘는다 | X-factor는 원시 LT의 단순 오차와 동일하지 않음. ±2 SD 그래프는 평균 CI가 아님. 미래 실제 설비 가용률 입력 비교를 실제 사전 예측 정확도로 사용 금지. https://www.informs-sim.org/wsc08papers/250.pdf |
| 실제 반도체 두 생산 시스템, Sebastian Behrendt, Thomas Altenmüller, Marvin Carl May, Andreas Kuhnle, Gisela Lanza (2025 온라인, 2026 권호), Journal of Intelligent Manufacturing 37, 829–848 | lot tracking 2개월, resource state 6개월, 시뮬레이션 300일; 일별 KPI 분포, route 및 machine group 비교 | uptime 평균 상대 차이 최대 7.5%라는 보고. 이용률은 대부분 유사하나 일부 metrology/loader 그룹 크게 불일치; 전 그룹 공통 이용률 및 cycle time 수치 밴드: not found. 제한된 운송 자원 모델링으로 WIP와 cycle time이 현실에 접근하나 일부 그룹 오차 잔존 | uptime은 가용 관련 지표이지 uptime utilization 오차와 다름. 운송 자료 누락과 이상치 제거가 제약. 실측 원자료는 기밀이라 공개되지 않음. https://doi.org/10.1007/s10845-025-02572-x |
| 바이오의약 포장 생산, S. G. J. van den Heuvel (2021), TU Eindhoven 석사논문, Table 4.1 (C 등급) | 1년 생산, 125회 실행, 기밀로 실측값을 스케일한 대표 표 | 평균 LT 83.41→82.66h(논문 −0.91%), 생산 blister +0.79%, pack −1.15%, order −0.70%. BL1 이용률 75.69→74.90%(−0.79pp; 논문 −1.05% 상대), BL2 71.78→73.96%(+2.18pp), CL2 63.33→66.35%(+3.02pp); SA1 70.16→55.40%(−14.76pp; 논문 −21.04% 상대) | SA1은 실제에서 생산한 교대만 분모로 잡은 점을 저자가 지적. 실제 운영 캘린더에 대한 추가 검증 필요. 스케일된 값이고 학위논문이므로 업계 규범 아님. https://pure.tue.nl/ws/portalfiles/portal/174234088/Master_Thesis_Sander_van_den_Heuvel.pdf |

이 표의 수치들은 원문에서 명시한 실측 비교 또는 원문 표를 이용한 pp 계산이다. 사례 간 집계 단위·분모·보정·검증 분리가 다르므로 통합 메타분석을 하지 않았다. Miqueo 논문의 최대 4.9%와 Seagate의 25%는 각각 관측 최대 및 목표이므로 같은 종류의 오차가 아니다. IBM은 시간 예측뿐 아니라 재공품 위치에 관심을 둔 점에서 TAKT의 단기 배차 검증과 유사하나, 가변 운송 네트워크나 30초 단위 전체 공장을 검증한 연구는 아니다. 독립 홀드아웃에서 미래 정책 효과까지 정확히 맞춘 사례별 원시 쌍 자료: not found.

추가 실무 근거: Chen-Ritzo, Bagchi, Burns, Catlett (2011), European Journal of Industrial Engineering, IBM East Fishkill 실제 공장에서 수일~수주 전망을 매일 자동 실행한 운영 적용을 설명한다. 해당 논문의 공식 IBM 초록을 확인했으며 구체적인 정책 개선 실측 오차는 not found. https://research.ibm.com/publications/experiences-in-implementing-simulation-based-support-for-operational-decision-making-in-semiconductor-manufacturing .

### 4.2 허용 오차 제안 — 표준이 아니라 TAKT 사전 판정 계약 (P)

아래 수치는 문헌의 개별 결과를 참고해 설정한 **검토 시작값**이다. 실제 현장 의사결정 손실과 측정 정확도로 수정해야 하며, 프로젝트 소유자 승인 전까지 공식 합격 기준이 아니다. 목표는 평균 및 블록별 오차를 동시에 드러내는 것이다.

| KPI | 초기 검토 기준(가정) | 추가 조건 |
|---|---|---|
| 판/주당 양품 처리량 | 평균 signed 상대 오차 동등성 ±5%, WAPE ≤5% | 공장별도 보고, 수요 0이면 절대량 기준 |
| 공급 운송 및 작지 LT | 평균/중앙값 상대 오차 ±10%를 우선 검토, P90 상대오차 ≤15% | 실제 설비정지·결품 판단에 필요한 분 단위 한계를 별도 사전 설정 |
| 설비·트럭·도크 이용률 | ±5pp, 병목 자원은 ±3pp | 상태·eligible 시간 분모 통일; 전체 평균으로 실패 상쇄 금지 |
| 정시율 | ±3pp | due cohort, 미완료 및 정량 여부; 서비스 약정에 맞춰 조정 |
| 결품 정지 | 상대 오차 대신 현장 허용 분/plant-day 및 발생 누락률 | 허용 분 수에 대한 실측 근거: not found; 승인 전 미확정 |
| 정책 효과 | 평균 비용 차이 CI와 OTIF 비열등/안전 가드 | 허용 비용·서비스 마진을 승인받고 현장 정책 효과로 별도 검증 |

위 5/10/15% 및 3/5pp는 외부 표준 수치가 아니라 이 보고서의 제안이다. 사례 참고 근거: https://doi.org/10.1016/j.procir.2022.05.175 ; https://www.informs-sim.org/wsc99papers/122.PDF ; https://www.informs-sim.org/wsc08papers/250.pdf ; https://pure.tue.nl/ws/portalfiles/portal/174234088/Master_Thesis_Sander_van_den_Heuvel.pdf ; 목적별 기준 원칙 https://doi.org/10.1057/jos.2012.20 .

**마진의 경제적 유도:** 현장 전문가가 KPI x의 예측 오차 ε가 의사결정 손실에 미치는 민감도 $g=|\partial C/\partial x|$ [비용 단위/KPI 단위], 허용 손실 $B$ [비용 단위]를 제공할 수 있다면 국소 선형 근사에서 $\delta_x\le B/g$를 시작값으로 쓸 수 있다. 비선형·결품 임계·복수 지표 상호작용이 있으면 시나리오별 손실 함수로 직접 검사한다. $g,B$의 실제 값은 not found. 이 공식은 제안한 국소 근사이지 VDI 공식이 아니다.

### 4.3 예측 정확도와 정책 정확도의 차이 (P)

정책별 예측 편향 $b_A=\hat C_A-C_A$, $b_B=\hat C_B-C_B$라 두면 예측 절감의 오차는

$$
(\hat C_A-\hat C_B)-(C_A-C_B)=b_A-b_B.
$$

공통 편향은 상쇄될 수 있으나 정책별 오차는 상쇄되지 않는다. 두 팔의 절대 오차가 각각 $m_A,m_B$ 이하임을 보였을 때 효과 오차는 삼각부등식으로 $m_A+m_B$ 이하이다. 예를 들어 두 팔 실제 비용이 각각 100과 98, 모델 비용이 95와 101이면 절대 상대오차는 각각 5%, 약 3.06%인데 실제는 B가 2 절감, 모델은 B가 6 증가라고 잘못 순위를 준다(가상 예시). 따라서 기존 정책 실측 적합성만으로 새로운 정책을 승인할 수 없다. 출처(의사결정 목적/모형 범위): https://doi.org/10.1057/jos.2012.20 ; 운송·재고·cycle time의 구조적 오류 사례 https://doi.org/10.1007/s10845-025-02572-x .

## 5. (d) 공개 데이터·벤치마크·구현과 접근 조건

| 자료 | 종류 및 제공 내용 | 접근 및 사용 조건 | TAKT 용도 및 제한 | URL |
|---|---|---|---|---|
| Dafna Levy (2014), Production Analysis with Process Mining Technology, 4TU.ResearchData | 실제 생산 process log, case/activity/resource/timestamp 포함, data.zip. 공식 저장소 확인 | 공개 내려받기 링크; 4TU General Terms of Use 명시. CC BY/MIT로 임의 표기 금지, 재배포 전 약관 확인 | 작지·자원 trace, 처리·대기·완료 cohort 검증. 자동차 도크·차량 정보: not found | https://data.4tu.nl/articles/_/12697997/1 ; https://doi.org/10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399 |
| NIST Smart Manufacturing Systems Test Bed, Hedberg, Helu, Barnard Feeney (2016), TDP | 실제 실험 제조시설의 MTConnect, CAD/CAM 및 관련 데이터, 상태 및 측정 자료 | NIST 공식 데이터 공개, 물리시설 접근은 승인 필요. 개별 패키지 재배포 라이선스 및 현재 endpoint 가용성은 다운로드 시 확인; 통일 라이선스 not found | 설비 상태 타임라인 및 시간 정합 검증, OEM 입고 네트워크 대체 불가 | https://www.nist.gov/laboratories/tools-instruments/smart-manufacturing-systems-sms-test-bed ; https://www.nist.gov/publications/technical-data-packages-tdps-smart-manufacturing-systems-sms-test-bed ; https://catalog.data.gov/dataset/technical-data-packages-tdps-from-the-smart-manufacturing-systems-sms-test-bed |
| Gabriel Augusto David, Paulo Monteiro de Carvalho Monson, Cristiano Soares Junior (2026), Industrial Production Time-Series Dataset from a Beverage Bottling Line | 실제 음료 충전 공장, 2022-07~2023-02, 시간/일 생산·가동·다운타임, downtime event log | Zenodo 발행자 레코드의 CC BY 4.0, 파일 production_raw.xlsx; 레코드 검색에 상세 원문 노출, 직접 열기 HTTP 429, 파일 다운로드 미수행 | 처리량·가동·다운타임 집계 및 예측 테스트. 작지별 LT/트럭은 not found | https://zenodo.org/records/18146866 ; https://doi.org/10.5281/zenodo.18146866 ; 원 연구 David et al. (2024), IEEE Internet of Things Journal, https://doi.org/10.1109/JIOT.2024.3447579 |
| Dominik Kopp, Michael Hassoun, Adar Kalir, Lars Mönch (2020), SMT2020, IEEE Transactions on Semiconductor Manufacturing 33(4), 522–531 | 현대 반도체 제조를 대표하도록 설계된 공개 시뮬레이션 시험대, 생산·엔지니어링 lot 포함 네 모델 | 논문은 public use 명시, FernUniversität Hagen 공식 다운로드 목록 확인. 구체적 재배포·변경 라이선스 not found | 정책 간 비교와 코드 독립 검증. 합성/모델 데이터이지 실제 OEM 실측이 아님 | https://doi.org/10.1109/TSM.2020.3001933 ; https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ ; https://p2schedgen.fernuni-hagen.de/downloads/simulation |
| MIMAC 및 공급망 모델, FernUniversität Hagen | 벤치마크 모델 다운로드 목록 | 공식 목록 확인; 각 ZIP의 라이선스·세부 실측 여부 not found, 이용 전에 확인 | 제조 흐름 및 공급망 로직 비교용; 실제 공장 정확도 증명 불가 | https://p2schedgen.fernuni-hagen.de/downloads/simulation |
| SimPy, Ontje Lünsdorf, Stefan Scherfke 등 | 독립 이산사건 실행기의 후보 | MIT, 저작권 및 허가문 유지 | 작은 도크/차량/배치 보존식·큐의 독립 구현. 같은 가정을 사용한 모델 대조는 verification이며 현실 validation이 아님 | https://simpy.readthedocs.io/en/latest/ ; https://simpy.readthedocs.io/en/latest/about/license.html |

보완 자료: University of St.Gallen의 Seiger, Franceschetti, Weber 연구(2023, Future Internet 15(2),77) 관련 Fischertechnik Smart Factory 기록은 센서·액추에이터 및 워크플로 로그/BPMN을 공개 저장소에 제시한다. 소형 물리 모델의 데이터로서 시간·상태 추적 보조 자료이다. 검색 발췌 확인, 직접 열기는 HTTP 429, 라이선스 상세 및 파일 열람 not found. https://zenodo.org/records/7440490 ; https://doi.org/10.3390/fi15020077 .

**우선 선택:** 4TU 실제 작지 기록 + NIST 실험시설 + 음료 생산 시계열로 서로 다른 검증 부분을 독립 테스트하고, SMT2020/SimPy로 모형 계산을 검증한다. 이 어느 것도 TAKT의 특정 자동차 공장에 대한 실측 검증으로 승격하지 않는다. 동일한 자동차 공장의 외부 물류와 조립을 연결한 공장별 공개 log, 실제 배차 개입 실험, 공개된 시드별 정책 비교 장부: not found.

## 6. (e) 재현 가능한 TAKT 시험안 Q124-V1 (P)

### 6.1 목표, 기존 기준판, 봉인 사례

목표 H1(운영): 현행 배차 A의 실제 처리량·LT·이용률·결품·정시율을 8.6일 앞까지 목적별 허용 범위로 재현한다. H2(정책): 후보 B의 실제 효과가 예측 효과와 방향·크기 면에서 일치하고 법적·서비스 제약을 지킨다.

기존에 켜진 배차 정책을 A로 봉인한다(프로젝트 내부 원칙). 예시 B는 빈 복귀 강제 제거 또는 새 replenishment ranking 중 하나를 명시하고 한 번에 한 변경만 평가한다. 동일 비용 장부 버전과 이벤트 정의를 두 팔에 적용한다. A의 재사용은 허용하되 블록 ID와 해시로 연결한다. 아래는 프로토콜 제안이며 실제 저장소 시뮬레이션 실행을 하지 않았다.

| 세트 | 예시 설계 | 사용 제한 |
|---|---|---|
| DEV | Leipzig 판의 기존 학습/탐색 시드, 과거 실측 시 보정용 전반 기간 | 파라미터·정책 개발 가능 |
| CAL | 같은 공장의 DEV 이후 별도 기간, 별도 난수 | KPI 스케일, UQ, 후보와 허용 기준 점검. 최종 전에 봉인 |
| HOLD-T | 미래로 분리된 Leipzig 실제 초기 상태/연속 로그; 비중복 독립 에피소드 | 정상 및 피크·결품이 존재하는 기간 사전 선정, 사후 필터 금지 |
| HOLD-S | 독립 판 예: Škoda Mladá Boleslav 판의 미사용 상태·시드 | 판 전이 stress test; 실제 OEM 실측이 없다면 내부 검증으로만 인정 |
| HOLD-F | AMS를 포함하면 미사용 고장 유형/발생 위치 또는 공장-시드 클러스터, 정상 무고장 포함 | 학습·정답 누설 금지; 실제 빈도 모르면 고장별 결과/벤치마크 평균만 |
| FIELD | 실제 현장 승인 후 정책 A/B 적용 구간 또는 독립적인 관측 개입 | H2에 대한 직접 증거. 안전·법적 제한 준수, 실제 운영 개입 전 승인 |

판/기간 선택은 제안이며 미사용인지 확인 필요. 기존 코드가 이미 모든 판·시드를 탐색했다면 새 현장 기간·새 시드·새 조건을 확보해야 한다. 보정 구간과 실제 홀드아웃이 동일하면 외부 검증 통과를 선언하지 않는다. 출처(역사 검증): https://ics-websites.science.uu.nl/docs/vakken/msosi/VerificationValidationSargent.pdf .

### 6.2 데이터 동결 및 분석 재현 계약

입력 manifest에 board_id, plant_id, config_hash, simulator_commit, policy_hash, metric_version, ledger_version, time_zone, tick_seconds, horizon_ticks, observed_snapshot_hash, population_id, scenario_stratum, real_episode_id, seed_id, stream_schema, calibration_version, source_file_hash, missingness_rule, eligibility_rule, exclusion_reason, split_id, candidate_id, baseline_run_id, forecast_origin, information_cutoff 및 기록 변경 이력을 저장한다. 프로젝트의 30초 해상도에서 동시 발생 이벤트의 우선순위를 명시하고, 더 짧은 현장 이벤트가 집계 결과에 민감하면 15초 이하를 구현할 수 있을 경우 시간 해상도 민감도를 별도로 테스트한다(15초는 제안 비교값). 원본 시간은 가능한 한 보존한다.

관측 기간 처음의 실제 재고, 운송중 수량, 열려 있는 작지, 기진행 도크 작업, 차량 잔여 휴식·운전시간, 라인 상태를 초기화한다. 유한기간 업무 예측은 초기조건 자체가 관심 대상이므로 정상상태 warm-up을 무조건 삭제하지 않는다. 별도 장기 정상상태 목적이라면 초기 편향 제거 계획을 새로 정한다. 출처: Law (2023), https://www.informs-sim.org/wsc23papers/124.pdf ; IBM 단기 예측, https://www.informs-sim.org/wsc08papers/250.pdf .

실측 기간별 반복은 초기 제안 R=30회 시드로 시작하되, R은 난수 오차의 허용 half-width로 결정한다. 예시 목표: 시뮬레이션 평균의 MC half-width가 KPI 허용 마진의 1/3 이하. pilot 표준편차 s와 목표 half-width h_MC를 사용한 근사 계획:

$$
R \simeq \left\lceil(z_{1-\alpha/2}s/h_{MC})^2\right\rceil .
$$

α는 신뢰수준 설정, z는 표준정규 분위수, s와 h_MC 단위 동일. 실제 paired 차이 표준편차로 바꾸면 정책 짝 수 계획에도 사용할 수 있다. 작은 pilot의 s 불확실성·비정규성·다중비교를 반영해 별도 고정 표본 크기 또는 적법한 순차 방법으로 확정한다. 30회나 1/3은 표준 강제치가 아니다. 독립 실측 블록 n은 R과 별개이며, n=1이면 조건부 MC 오차만 계산할 수 있고 현장 일반화는 미확정이다. 출처: https://www.informs-sim.org/wsc23papers/124.pdf .

### 6.3 실행 절차 및 최소 재현 알고리즘

1. 실제 raw event log를 읽고 clock/unit/ID 정합성과 보존을 확인한다. 제외 기준을 사전 기록하며 실제 불편한 고장 데이터를 사후 삭제하지 않는다.
2. deterministic mini-board에 단일 차량·단일 도크·정해진 운송/처리시간·BOM을 입력해 수량 보존, event trace, 비용 및 저장/복원 동일성을 검증한다. 공급 없음 또는 horizon 종료 직전 작지 같은 적대 조건을 포함한다.
3. DEV로 입력 분포·매개변수를 추정. CAL에서 모델·KPI 정의·마진·시드 계획을 동결.
4. HOLD-T의 각 실제 episode i마다 동일한 I_t를 이용해 A를 R회 실행; 미래의 실제 exogenous data를 제공하는 replay는 별도 팔로 라벨링. 실제 y_i 및 모델 평균, 분산, 예측구간, event trace를 저장.
5. 동일 episode 및 seed_id별 A/B를 실행하여 정책 효과를 계산; 시드 단위의 baseline 재사용을 명시. HOLD-S와 HOLD-F 결과는 동일 설계로 분리 보고.
6. 모든 KPI의 평균/MAE/WAPE/P90 및 동등성 CI, 예측구간 coverage, 미완료 분모, 자원별 실패 목록을 작성한다. 실제 운송 흐름의 예측과 실측을 route별로 시각화한다.
7. 독립 검증자에게 봉인 manifest 및 원시 결과를 제공한다. 합격 후 새 모델 업데이트나 배포 조건 drift 시 HOLD 계약을 재실행한다.
8. 실제 정책 효과는 FIELD에서 가능한 경우 무작위 기간/사이트 배정 또는 간섭·순서효과를 통제한 교차 설계로 평가한다. 물류망 내 간섭이 강하면 공장/네트워크-기간 전체를 배정 단위로 하고 기존 정책의 다음 기간 영향을 washout 또는 명시적 상태로 처리한다. 기존 정책 A의 역사 관측만으로 B의 실제 반사실적 효과를 증명했다고 주장하지 않는다.

근거: Sargent, https://doi.org/10.1057/jos.2012.20 ; Rabe et al., https://informs-sim.org/wsc09papers/242.pdf ; Law, https://www.informs-sim.org/wsc23papers/124.pdf ; 제조 디지털 트윈 credibility, https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing . 개별 단계/배정·washout 설계는 현장 적용 제안이다.

구현 의사코드(실제 실행 코드 아님):

    freeze(model, policy_A, policy_B, metric_contract, splits, seed_plan)
    for case in held_out_cases:
        real = compute_kpis(case.observed_events, frozen_contract)
        for seed in case.seed_plan:
            X = build_exogenous_streams(case.as_of_snapshot, seed)
            A = run(policy_A, case.snapshot, X, H)
            B = run(policy_B, case.snapshot, X, H)
            check_invariants(A, B)
            write_pair(case.id, seed, A, B, real)
        write_block_summary(case.id, real, mean_sim_A, prediction_interval_A)
    # resample whole independent case/seed blocks, not events or individual arms
    assess_operational_equivalence(block_summaries, predeclared_margins)
    assess_policy_contrasts(pairs, population_weights, multiplicity_plan)
    if no_field_intervention_evidence:
        label_policy_effect("simulation-only")
    publish_all_failures_and_denominators()

### 6.4 반증 조건 (사전 판정)

| 코드 | 반증 또는 미확정 결과 | 결정 |
|---|---|---|
| F1 | 음수 재고/이중 작지 종료/트럭·도크 상태 중복/수량·시간 보존 불일치/비결정적 replay | 해당 모델 버전 구현 실패; 정책 우월 주장 중단 |
| F2 | HOLD-T의 필수 KPI 동등성 CI가 허용 영역 밖에 놓이거나 병목 자원의 실용적 오차가 한계를 넘음 | 해당 적용 영역의 운영 타당성 실패 |
| F3 | CI가 경계와 겹침, 실제 블록 부족, 실측 KPI 또는 가중치 not found | 미확정; 합격으로 처리 금지 |
| F4 | 평균은 맞으나 반복적인 결품 피크·도크 대기 P90·병목 순위를 놓침 | 배차/용량 결정 목적에 실패, 평균 예측 목적만 별도 인정 가능 |
| F5 | baseline 장부가 종료 미완료 지각을 누락하여 순위 역전; 적법한 장부 보정 전후 결론 불안정 | 개선 주장 보류; 장부 계약부터 검증 |
| F6 | FIELD에서 B의 효과가 A 대비 예측과 반대 방향이고 사전 중요 마진 밖임, 또는 새로운 법규 위반/안전 실패 | 정책 방법 반증 또는 해당 영역 배포 중지 |
| F7 | HOLD-S/희귀 고장 층의 효과가 크게 반전되고 실제 비중도 불명 | 전체 배포 우월성 불인정; 층별 제한 사용 검토 |
| F8 | 미래 실제 정보를 제공한 replay만 통과하고 시점 정보 제한 예측 실패 | 사전 예측 도구로 불인정; 사후 분석 용도로만 평가 |

명백한 실패는 모델이 모든 목적에서 무용하다는 뜻이 아니라 선언한 범위와 목적의 실패다. 신규 실제 자료가 없으면 검증 방법의 실행 결과는 not found이고, 가상 예시나 같은 엔진을 기준으로 삼은 실험을 현실 합격으로 기록하지 않는다. 근거: https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1177/1948550617697177 ; https://doi.org/10.1007/s10845-025-02572-x .

## 7. 지식베이스에 등록할 결과 구조 (P)

각 개선 주장 하나당 다음 필드를 반드시 갖도록 권고한다.

| 필드 | 의미 |
|---|---|
| claim_id / intended_use | 무엇을 어떤 의사결정에 쓸 것인지 |
| validation_level / evidence_grade | internal verification / synthetic benchmark / operational validation / field policy validation 및 A/B/C/P |
| model, baseline, candidate, ledger versions | 비교 대상의 동결 해시 |
| deployment_population / strata / weights / weight_source | 어떤 판·기간·고장·부하를 대표하며 무엇으로 가중했는지 |
| sampling_unit / cluster_id / n_independent / n_runs / n_events | 독립 표본 수와 반복 수, 사건 수를 구분 |
| paired_block / shared_baseline_id / split_id | 짝짓기·기준판 공유·개발 및 홀드아웃 |
| metric_formula / units / numerator / denominator / censoring | 지표 정의와 미완료·NA 처리 |
| as_of_time / available_features / replay_mode | 당시 알 수 있었던 정보와 사후 분석 여부 |
| point_estimate / CI / interval_type / margin / decision_rule | 효과, 신뢰/예측구간, 허용 기준, 합격/실패/미확정 |
| source_url / access / provenance_hash | 원문 URL, 원문/초록/목차 수준, 데이터 버전 |
| invalidation_rule / failed_conditions / owner_signoff | 반증, 실패 조건, 독립 승인 |
| status / next_validation_date | 목적별 결과와 모델·운영 변경 시 재검증 시점 |

자료가 없는 필드는 not found 또는 미측정으로 남긴다. 동일 A 기준판을 사용한 서로 다른 연구의 개선값을 단순 독립 표본으로 합성하지 않는다. 이 스키마는 VDI 단계 산출물, Sargent 목적별 유효성 및 Law의 반복 통계에 대한 프로젝트용 구조화 제안이다. 출처: https://www.vdi.de/fileadmin/pages/vdi_de/redakteure/richtlinien/inhaltsverzeichnisse/3318788.pdf ; https://informs-sim.org/wsc09papers/242.pdf ; https://doi.org/10.1057/jos.2012.20 ; https://www.informs-sim.org/wsc23papers/124.pdf .

## 8. 제한 사항과 검토가 필요한 결정

- 검색은 영어·독일어 중심이며 모든 사내 OEM 보고서를 조사한 것은 아니다. VDI 3633 Blatt 13은 공식 공개 초안과 목차/서론을 확인했으며 전문은 확보하지 못했다. 최종판 및 일률 허용 수치는 not found.
- 일부 발행사 직접 열기, PDF 페이지 화면 확인 및 Zenodo 직접 열기에 캐시 오류/접근 제한이 있었다. 접근 가능한 본문 텍스트와 공식 레코드에 근거를 한정하고, 초록이나 검색 발췌만 본 자료는 그렇게 표시했다. 실측 ZIP/XLSX 파일의 내용·체크섬을 독립 다운로드 검증하거나 재분석하지 않았다.
- 이 보고서가 선택한 ±5%, ±10%, P90 15%, ±3/5pp, 30회 초기 반복 및 표본분할 사례는 명시적 사용자 승인 없이 만든 설계 제안이다. 문헌에서 보고된 숫자와 분리했다. 운영 목적별 비용 민감도와 실제 데이터에 따라 바꿔야 한다.
- 실제 OEM 자료, 현재 코드 및 계측 원장, 배포 모집단·고장 빈도, 실제 정책 개입 결과는 미확인이다. 그러므로 현장 적용 성공, 실제 정책 효과 및 절대 정확도를 보증하지 않는다.
- 프로젝트 내부 00-PROJECT-BRIEF.md를 배경으로 사용했으나 원 보고서의 잠정 수치를 독립 검증한 것이 아니다. 본 조사에서 실제 엔진을 실행하거나 보정하지 않았다.

## 9. 최종 권고 — 근거 URL 대응표

| 권고 ID | 권고 | 판정 및 적용 | 근거 URL(전체) |
|---|---|---|---|
| Q124-R01 | 목적·적용영역·허용 KPI 및 승인 책임을 먼저 등록 | 채택 권고; VDI 준거의 절차, 수치 보편화 금지 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://doi.org/10.1057/jos.2012.20 |
| Q124-R02 | 단계별 V&V 문서와 개념/데이터/실행/운영 검증을 구분 | 채택 권고 | https://informs-sim.org/wsc09papers/242.pdf ; https://doi.org/10.1007/978-3-540-35282-2 ; https://www.vdi.de/fileadmin/pages/vdi_de/redakteure/richtlinien/inhaltsverzeichnisse/3318788.pdf |
| Q124-R03 | 결정 시점 snapshot, 실제 가용 정보, 사후 replay를 분리 | 채택 권고; 미래 정보 누설 테스트 | https://www.informs-sim.org/wsc08papers/250.pdf ; https://research.ibm.com/publications/experiences-in-implementing-simulation-based-support-for-operational-decision-making-in-semiconductor-manufacturing |
| Q124-R04 | 처리량·LT·이용률·WIP·정지·정시율의 경계와 분모 명시 | 채택 권고 | https://doi.org/10.1007/s10845-025-02572-x ; https://pure.tue.nl/ws/portalfiles/portal/174234088/Master_Thesis_Sander_van_den_Heuvel.pdf ; https://doi.org/10.1287/opre.9.3.383 |
| Q124-R05 | 불변식, 단일 도크 기준, 사건 추적, 극단 테스트 후 운영 비교 | 채택 권고 | https://ics-websites.science.uu.nl/docs/vakken/msosi/VerificationValidationSargent.pdf ; https://informs-sim.org/wsc09papers/242.pdf ; https://simpy.readthedocs.io/en/latest/about/license.html |
| Q124-R06 | 현장 데이터와 개발/봉인 기간 분리, 다층 KPI와 꼬리 검증 | 채택 권고 | https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1007/s10845-025-02572-x ; https://www.informs-sim.org/wsc99papers/122.PDF |
| Q124-R07 | 동등성 구간·CI, 실패/미확정/통과 분리 | 채택 권고; p>0.05 단독 합격 금지 | https://doi.org/10.1057/jos.2014.30 ; https://doi.org/10.1177/1948550617697177 ; https://www.informs-sim.org/wsc23papers/124.pdf |
| Q124-R08 | 처리량 ±5%, LT ±10%, 이용률 ±5pp 등의 초기 마진 | 실측/경제 기준으로 검토 후 승인; 규범 수치는 not found | https://doi.org/10.1016/j.procir.2022.05.175 ; https://www.informs-sim.org/wsc99papers/122.PDF ; https://pure.tue.nl/ws/portalfiles/portal/174234088/Master_Thesis_Sander_van_den_Heuvel.pdf ; https://doi.org/10.1057/jos.2012.20 |
| Q124-R09 | 공통 난수 짝, 공유 baseline 공분산, 독립 블록·다중비교 관리 | 채택 권고 | https://doi.org/10.1109/WSC.1990.129543 ; https://www.informs-sim.org/wsc23papers/124.pdf ; https://tpavlic.github.io/asu-simulating-stochastic-systems/output_analysis/output_analyzer/output_analyzer.html |
| Q124-R10 | 고장 과대표집은 실제 비중으로 재가중; 미확인 시 층별·벤치마크 결과만 | 채택 권고 | https://online.stat.psu.edu/stat506/Lesson06 ; https://www.informs-sim.org/wsc23papers/124.pdf |
| Q124-R11 | 실제 생산 로그와 합성 벤치마크를 별도 증거로 등록 | 채택 권고, 데이터별 사용 약관 확인 | https://doi.org/10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399 ; https://www.nist.gov/laboratories/tools-instruments/smart-manufacturing-systems-sms-test-bed ; https://doi.org/10.5281/zenodo.18146866 ; https://doi.org/10.1109/TSM.2020.3001933 ; https://p2schedgen.fernuni-hagen.de/downloads/simulation |
| Q124-R12 | 실제 정책 효과 검증·예측 순위 반전 테스트를 외부 합격의 별도 관문으로 | 채택 권고, 현장 개입은 승인 후 | https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1007/s10845-025-02572-x ; https://doi.org/10.1007/s00170-026-18039-z |
| Q124-R13 | 디지털 트윈은 관측 신선도·파라미터 업데이트·불확실성·drift 이력을 남겨 재검증 | 채택 권고 | https://www.nist.gov/programs-projects/digital-twins-advanced-manufacturing ; https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing ; https://research.ibm.com/publications/experiences-in-implementing-simulation-based-support-for-operational-decision-making-in-semiconductor-manufacturing |

