---
id: Q137-webgpt-critic
question_id: Q137
domain: logistics
source: webgpt-critic
title: 매트릭스 · 유연 생산의 부품 공급 동기화(2019 – 2026)
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q137 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q137 비판적 연구보고서 — 매트릭스·유연 생산에서 자재 공급 동기화가 실패하는 조건 (2019–2026)

조사 기준일: 2026-11-29. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q137/webgpt.md (master, blob 445578f19d329e97fa531fb5d262d86e50c2bedb)를 먼저 읽었다. 그 보고서의 AND-join, 역산 슬랙, 통합 스케줄링, 축약 장부, 홀드아웃 실험을 반복 설명하기보다는 각각의 실패 조건을 조사했다. 일반 웹 검색만 사용했다. 검색어는 matrix production material supply order freeze, assembly supply variability asymmetrical feeding, tugger collision RTLS, milk run uncertain due dates, flexible job shop transportation conflict-free, online scheduling benchmark generalization 등이다. 2019–2026년 직접 관련 연구를 우선하고, 통계 방법론에 한하여 이전 연구를 별도 표시한다. 체계적 전수 고찰은 아니다.

## 0. 결론: 기존 권고에 추가할 거부권

**공급 동기화의 필요성과 동기화 최적화 정책의 경제적 우월성은 다르다.** 필요한 모든 부품이 있어야 배치를 시작한다는 엔진의 논리는 유지한다. 그러나 이 논리에서 '부품을 동시에 도착시켜야 한다', '가장 부족한 부품부터 배송해야 한다', '모든 후보를 한꺼번에 최적화하면 경제적으로 유리하다'는 결론은 나오지 않는다.

| 반대 증거 또는 제한 | 근거 분류 | 우리 판의 함의 |
|---|---|---|
| 공급 변동성을 조립으로 이전했을 때의 효과는 총 변동성 및 병목 위치에 따라 달라지며, 일부 비교는 유의하지 않음 | 직접 관련 DES, 기존 결과와 충돌하는 부분 및 조건부 역전 | 평균 ETA만 보거나 모든 공급 변동을 동일하게 억제하는 정책 금지. https://doi.org/10.1080/00207543.2022.2086085 |
| 주문 동결 없이 매트릭스에 기존 공급방식을 적용하면 공급 장소·수량·시각이 불확실 | 직접 MMS 연구의 설계 제약 | 공개 시점/운송 리드타임의 불일치가 근본 문제라면 배차 순위 변경으로 해결되지 않음. https://doi.org/10.1007/978-3-031-18326-3_22 |
| 기존 휴리스틱의 차량 종류 사전 고정은 60개 인스턴스 중 27개에서 실행불가인 경우가 있으나, 실행 가능한 강한 기준과의 추가 비용 차이는 1% 미만인 경우도 있음 | 직접 관련 계산 실험 | 복잡도 증가의 이득과 실행 가능성 확보를 따로 판정. https://doi.org/10.1016/j.omega.2021.102544 |
| 실제 자동차 부품 생산 공급에서 견인차 경로 충돌 9건/월, 잘못된 스캔 11건/월 | 관측 기반 사례 | 도크 경합·오배송 등 실제 서비스 교란이 없다는 가정으로 얻은 JIT 성능을 믿지 않음. https://doi.org/10.3390/app15169102 |
| 유연 생산의 RL 일정 정책이 기존 벤치마크 일부에서 SPT보다 나쁘고 일부에서는 차이가 거의 없음 | 인접 문제의 벤치마크 결과 | 더 복잡한 정책이나 더 높은 훈련점수가 일반화를 보장하지 않음. https://www.dfki.de/fileadmin/user_upload/import/15372_esaim_benchmark.pdf |
| 공장 간 JIT 밀크런에서 납기 불확실성을 다룬 확률계획도 70개 중 62개만 최적해를 증명 | 직접 공장 간 연구 | 확정된 미래 납기로 최적화한 해를 현장 정책의 성능으로 오인 금지. https://doi.org/10.1287/trsc.2025.0189 |

**근거 판정:** 위는 각 연구의 명시적 결과/가정이다. 동일한 BMW Leipzig/Regensburg, Škoda, Mikawa, Asan, Spartanburg 모델과 동일한 30초 틱·8.6일 장부에서 동기화 정책을 독립 반복하여 실패를 재현한 논문은 **not found**. 특정 논문의 부정행위, 철회, 독립 복제 실패도 이번 검색에서는 **not found**. 따라서 본 보고서의 반례는 (1) 실제 관측 실패, (2) 논문 내부의 열등·무차이·조건부 결과, (3) 이론적 또는 산술적 반례, (4) 우리 판의 반증 실험 제안으로 구분하며 서로 대체하지 않는다.

## 1. (a) 문제의 운영 정의: 미래를 모르고, 이미 움직이는 차량을 되돌릴 수 없는 상태

프로젝트 내부 브리프(00-PROJECT-BRIEF.md, 2026-11-28)에 따르면 Leipzig 판 길이는 24,780틱, 한 틱 30초, 차량은 투어 묶음과 보충 순위로 배차되며 재고는 공장·품목별 집계값이다. 재고에서 배치로 이동한 실제 로트 식별은 없다. 정지비와 작지 종료 지각비가 장부의 큰 부분을 차지한다. 내부 수치는 잠정 측정이며 공개 URL은 **not found**. 기존 연구에서의 내부 인용 및 프로젝트 요약: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q137/webgpt.md .

### 1.1 '공급 동기화'를 두 문제로 분리한다

- 정보 문제: 어느 공장에서 어느 품목이 얼마만큼 언제 필요할 것인가?
- 실행 문제: 그 정보를 관측한 시점 이후, 합법적 차량·상류 공급·도크·공정 제약 아래 실제로 늦지 않게 도착시킬 수 있는가?

Ranke & Bauernhansl (2022), Cost-Minimal Selection of Material Supply Strategies in Matrix Production Systems, FAIM 2022, Lecture Notes in Mechanical Engineering, pp.217–226, §2.2는 작업 순서와 작업장 배분의 유연성으로 수요의 시간, 장소, 수량이 불확실해지고 주문 동결 없이는 운영상 공급 대응이 늦을 수 있음을 지적한다. https://doi.org/10.1007/978-3-031-18326-3_22 . 이는 MMS에서 운송 유연성의 가치가 생기는 이유이기도 하지만, 동시에 생산 유연성과 공급 예측 가능성 사이의 충돌이다. 주문 동결의 보편적 시간 길이, 동결 비용의 실측 분포는 **not found**.

다음은 본 보고서의 운영 정의 및 진단식이다(문헌 공식의 전재가 아님). 요청 r의 실제 필요 틱을 $n_r$, 필요 수량·장소가 배차 시스템에 처음 관측되는 틱을 $u_r$, 관측 당시의 합법적 최단 준비+운송+서비스 리드타임을 $\ell_r^{min}(u_r)$라 하자. 모두 틱 단위이다.

$$
m_r=n_r-u_r-\ell_r^{min}(u_r)
$$

$m_r<0$이면, 해당 요청을 처음 관측한 뒤 출발하여 필요시각에 맞추는 경로는 존재하지 않는다(현재고로 충족 가능하거나 이미 이동 중인 물량은 제외). 여기서 $\ell^{min}$은 실제 미래 통행시간을 훔쳐 읽은 값이 아니라 현재 확정 상태에서 도출한 낙관적 하한이다. 하한에서도 음수이면 정보 부족/실행 불가능 문제이고, 양수라도 다른 요청과의 자원 경쟁 때문에 실행 가능성은 보장되지 않는다.

$$
R_{impossible}=\frac{\sum_{r\in\mathcal R}\mathbf1\{m_r<0\}}{|\mathcal R|}
$$

$\mathcal R$은 실험 전에 정한 코호트의 외생 요구 중 현재고 및 이미 확정된 이동으로 충족되지 않는 신규 요구 집합이다. 단위는 비율, 빈 분모 NA. 정책마다 내생 요청을 더 잘게 분할하여 분모를 변경하지 않도록 원 요구 식별자를 유지한다. 이 진단은 연구 제안이다. 구조적 배경: https://doi.org/10.1007/978-3-031-18326-3_22 ; https://doi.org/10.1287/trsc.2025.0189 .

| 결정 시점에 알려진 것 | 실제 결정에서 제외할 것 | 잘못 사용하면 |
|---|---|---|
| 공개 작지, 당시 BOM/목적지, 실재고와 확정 예약, ETA 예측 버전 | 아직 공개되지 않은 실제 순서, 미래 교란의 실현값 | 사실상 완전정보 오라클 |
| 현재 차량 위치, 운행/휴식 잔량, 이미 시작한 작업, 도크 현황 | 모델 분기에서 뒤늦게 밝혀진 정지 원인이나 최적 경로 | 정책의 성능 부풀림 |
| 예측 시나리오 분포 및 공개된 신호 | 실제 평가용 RNG 상태를 정책의 미래 입력으로 읽는 행위 | 짝 시드가 정보 누출 수단이 됨 |

표는 비예견성 점검 계약의 제안이다. 두 단계 확률계획의 정보 구조 근거: Baals, Emde, Jabali (2026), https://doi.org/10.1287/trsc.2025.0189 .

## 2. (b,c) 방법별 반대 증거와 수치

### 2.1 고정된 납기에서 역방향 JIT: 계획 변경은 예외가 아니라 별도의 의사결정 구조다

Julian Baals, Simon Emde, Ola Jabali (2026), Optimal Assignment of Shipments to Milk Runs for Just-in-Time Part Supply Under Uncertain Due Dates, Transportation Science 60(4), 652–674. https://doi.org/10.1287/trsc.2025.0189 ; 출판사 원문 기록 https://pubsonline.informs.org/doi/10.1287/trsc.2025.0189 .

이 연구의 대상은 작업장 내부 AGV가 아니라 OEM에 부품을 공급하는 물류 서비스 제공자의 공장 간 밀크런으로, 우리 판에 직접적으로 가까운 반대 근거이다. 경로는 먼저 고정되지만 생산 순서가 변경되면 출하물 필요시점도 달라진다. 저자들은 먼저 출하물을 투어에 배정하고 변경이 공개되면 도착시각을 조정하거나 특송을 사용하는 두 단계 확률계획을 제시했다. 실무적 시험자료 70개 중 62개에 대해 최적해를 증명했다. 8개는 최적성 미증명이지 반드시 실행불가 또는 품질 불량이라는 뜻이 아니다. 겹치는 밀크런 경로와 특송이 불확실성 완화에 유용하다는 결과는 저자 보고이다. 전체 비용 절감률, 도로 운전자 제약과 우리 장부의 동일성, 실제 OEM 독립 재현은 **not found**.

문제의 구조를 우리 판에 축약한 식(본 보고서 재정식화, 원 논문 정확한 계수 아님):

$$
\min_{x\in X}\left\{c(x)+\sum_{\omega\in\Omega}p_\omega Q(x,\omega)\right\}
$$

$$
Q(x,\omega)=\min_{y\in Y(x,\omega)}\sum_r
  \{h_r[n_r^\omega-A_r(x,y,\omega)]_+
  +b_r[A_r(x,y,\omega)-n_r^\omega]_+
  +f_r e_r\}.
$$

$x$는 사전 투어/물량 배정, $y$는 정보 공개 이후 허용되는 도착 조정, $e_r\in\{0,1\}$은 비상 운송 사용, $n_r^\omega$는 시나리오별 필요 틱, $A_r$은 하역 완료 틱, $p_\omega$는 시나리오 확률(합 1), $h_r,b_r$은 요청 전체의 조기/지각 비용률(비용/틱), $f_r$은 특송비(비용), $c$는 사전 비용, $X,Y$는 타당한 결정집합. $[z]_+=\max(z,0)$. 특송 가능 여부는 기존 엔진의 차량·법규·도크로 제약해야 하며 무제한 무료 외부 차량을 가정하지 않는다. $b_r$의 운송 요청 지각은 실제 작지 지각과 구별하고, 최종 장부에 이 항을 다시 더하지 않는다.

**반대 결론의 조건:** 계획이 안정되고 충분히 일찍 공개되면 고정 투어가 복잡한 확률 재계획과 같은 행동을 선택할 수 있다. 반대로 공개 시점이 늦거나 물량이 동시 급증하면 역산 시점이 이미 지나 버려 재계획만으로 해결되지 않는다. 이때 사전 비축이나 실제로 허용된 대체 운송의 가치가 생긴다. 어느 정책이 실제 비용 최저인지는 검증 대상이다. 배경: 위 Baals et al.; Ranke & Bauernhansl, https://doi.org/10.1007/978-3-031-18326-3_22 .

### 2.2 공급 변동성의 통제: 평균과 분산을 분리하지 않으면 반대 결과가 나온다

Rodrigo Romero-Silva, Margarita Hurtado-Hernández (2023; online 2022), The effects of supply variability on the performance of assembly systems, International Journal of Production Research 61(15), 4973–4990. https://doi.org/10.1080/00207543.2022.2086085 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2022.2086085 .

이 연구는 2개 공급 작업장과 1개 조립 작업장으로 구성된 단순 조립계에서 선행 연구 간 상충하는 결과를 분석했다. 공급 버퍼 용량은 각각 1, 상류는 원재료 부족이 없고 버퍼가 차면 정지, 설비 고장은 없고 처리시간은 로그정규분포이다. 전체 작업량과 전체 변동성을 고정한 요인실험 1,368개에서 분산과 작업을 작업장 사이에 옮겼다. §3–6의 정의:

$$
\mu_1+\mu_2+\mu_A=3,\quad
SumVar=v_1+v_2+v_A,\quad
SumSCV=\sum_{i\in\{1,2,A\}}\frac{v_i}{\mu_i^2}.
$$

$\mu_i=E[P_i]$, $v_i=Var(P_i)$, $P_i$는 작업장 i의 처리시간; 시간은 논문의 정규화 단위, 분산은 그 제곱, SCV는 무차원이다. 3은 정규화 작업량 합이며 물리적 3초나 3틱이 아니다.

| 원문에서 확인한 조건 | 관측된 결과 | 비판 |
|---|---|---|
| 전체적으로 공급측 분산을 조립측으로 이전 | 산출률에 유리한 경향 | 개별 공급 분산만 감소시킨 독립 효과를 추정하지 못함 |
| 비대칭 XYY, $SumVar\le3$, $\mu_1>1.6$의 심한 공급 병목 | 분산이 세 작업장에 균등한 경우 산출률 최상; 차이는 작지만 통계적으로 유의한 경우 | 변동성을 특정 위치로 몰아내는 단일 규칙의 반례 |
| 공급 병목이면서 그 공급처의 분산이 0인 일부 조건 | 공급 작업을 조립측 등으로 이전하는 편이 기존의 역방향 규칙보다 유리 | 일반화된 작업량 이전 방향의 역전 |
| 전체 변동성이 낮은 경우와 높은 경우 | 평균 조립 체류시간을 줄이는 분산 이전 방향이 다름 | 산출률, 조립 대기시간이 같은 목적함수 아님 |
| 일부 유사 시나리오 간 Duncan 검정 | 유의 차이 없음 | 차이가 없다는 증명은 아니며 모든 순위 차이를 효과로 간주 금지 |

출처: 위 논문 §4.2.1 및 §6. 정확한 범용 개선 백분율 **not found**. 이 논문의 실험 설계는 공급 분산이 증가할 때 조립 분산이 감소하도록 했기 때문에 조립 분산을 고정한 채 교통 지연만 악화시키는 우리 개입과 다르다. 독립 재현의 우선순위는 변동성 총합 고정 실험과 조립 분산 고정 실험을 분리하는 것이다.

#### 평균 ETA와 조합 성공률의 차이

$A_i$를 배치의 필요 부품 i 확보 시점, $n$을 동일 필요시각이라 할 때:

$$
P(Ready(n))=P\left(\bigcap_i\{A_i\le n\}\right).
$$

개별 성공확률 $p_i=P(A_i\le n)$에 대해 항상

$$
\max(0,\sum_i p_i-(k-1))\le P(Ready(n))\le\min_i p_i .
$$

독립일 때만 $\prod_i p_i$이다. 예를 들어 두 부품 각각 정시 확률 0.9라면 전체 정시는 0.8~0.9 사이이고 독립이면 0.81이다. 이는 집합 확률의 대수적 귀결이며 공장 실측값이 아니다. 또한 $E[\max_i A_i]\ge\max_i E[A_i]$이다. 각각의 평균 ETA를 최대화/최소화하여 실제 마지막 도착의 평균으로 사용하는 것은 위험하다. 공통 도크나 도로 혼잡은 상관구조를 바꿀 수 있으므로 공급처별 독립 ETA를 무조건 곱하지 않는다. 모델의 변수 선택 배경: https://doi.org/10.1080/00207543.2022.2086085 .

### 2.3 차량과 공급방식을 통합하면 언제나 충분히 이득인가: 거의 0인 증분 및 실행불가

Ebenezer Olatunde Adenipekun, Veronique Limère, Nico André Schmid (2022), The impact of transportation optimisation on assembly line feeding, Omega 107, 102544. https://doi.org/10.1016/j.omega.2021.102544 ; 공개 원문 https://hal.science/hal-03602663v1/file/1-s2.0-S0305048321001535-main.pdf . 특히 Tables 5, 6, 8, 9.

자재별 공급방식 및 차량 유형을 함께 선택하는 전술 계획이다. 60개 생성 인스턴스에서 단일 공급방식 투어(VS)와 여러 공급방식을 혼합한 투어(VM)의 평균 목적값을 비교한다. 원문의 비용은 총 feeding cost를 부품 전체 수요량 합으로 나눈 €/unit이며 우리 정지비 포함 작지 장부가 아니다.

| 설정 | 실행가능/전체 | 평균 최적화 대비 사전 고정 방식 비용 차이(원문 표) |
|---|---:|---:|
| 차량 자유 선택 | 60/60 | 기준 |
| 시나리오 1: 지게차 line stocking, 나머지 견인차 | 54/60 | 7.54–7.56% |
| 시나리오 2: 대부분 AGV, travelling kitting은 견인차 | 33/60 | 1.57–1.63% |
| 시나리오 3: stationary/travelling kitting 견인차, 나머지 AGV | 33/60 | 1.05–1.30% |
| 시나리오 4: 모두 AGV | 33/60 | 0.83–0.84% |

비용 차이는 각 사전 고정 정책이 실행 가능한 동일 부분집합에서 비교한 값이며, 27개 누락을 비용 0으로 넣지 않는다. 전체 60개에 대해 혼합을 허용한 VM이 VS보다 비용 0.05% 감소에 불과하다. 지게차를 금지한 추가 시험은 실행가능 사례에서는 비용 차이 0.01% 미만이지만 거의 절반이 불가능했다. 공급정책별 차량 구성도 이질적이다: Table 6의 혼합 경로 설정에서 line stocking의 AGV 비율 83.79%, travelling kitting의 견인차 비율 65.77%. 한 차량 유형이 항상 우월하다는 주장을 지지하지 않는다.

| 알고리즘/투어 유형 | 최적 증명/60 | 평균 시간(초) | 평균 gap |
|---|---:|---:|---:|
| Gurobi 9 / 단일 | 24 | 2545 | 0.53% |
| Cut and Branch / 단일 | 29 | 2040 | 0.37% |
| Gurobi 9 / 혼합 | 3 | 3502 | 1.48% |
| Cut and Branch / 혼합 | 28 | 2037 | 0.35% |

위 표는 Table 5. 실제로 강한 계산모형이 작은 평균 gap을 달성했으나 운영 시간 예산에 맞는다는 근거가 아니다. 논문의 전술 문제와 우리 실시간 투어 문제는 다르다. **우리 실험에서 0.05%를 기대 절감값으로 적용하지 않는다.** 대신 이미 강한 기준 정책이 갖춘 묶음 기능을 제거한 약한 기준으로 새 알고리즘의 우월성을 주장하지 않는다는 교훈이다.

인접 연구로 같은 저자들의 Part Feeding and Internal Transportation Decision Making for a Machinery Manufacturer, INFORMS Journal on Applied Analytics 55(2), 154–177 (2025 권호; 2024 온라인), https://doi.org/10.1287/inte.2023.0039 는 현행 대비 자유 배정의 비용 절감 56%와 추가 투자 필요성을 함께 보고하며, 현실 제약을 추가한 대안의 최소 절감은 23%라고 한다. 이 차이는 투자를 제한하면 같은 해가 실행되지 않는다는 사례이지, 자동차 트럭 배차의 절감 범위가 아니다. 전문 직접 확인은 **not found**, 출판사 초록 수준.

### 2.4 차량 도착을 한꺼번에 맞추면 도크/통로가 병목이 될 수 있다

Miriam Pekarčíková, Marek Kliment, Jana Kronová, Peter Trebuňa, Anton Hovana (2025), Simulation-Based Optimization of Material Supply in Automotive Production Using RTLS Data, Applied Sciences 15(16), 9102. https://doi.org/10.3390/app15169102 ; https://www.mdpi.com/2076-3417/15/16/9102 .

자동차 관련 생산의 Kanban 보충을 RTLS 및 관찰로 계측한 사례이다. 한 달 관측에서 견인차 충돌 9건, 절차를 벗어난 작업자 개입 17건, 바코드 오스캔 11건(Table 1). 통로 폭으로 동시 교행이 어려웠다. 실제 측정과 시뮬레이션 검증안을 구별하면:

| 지표 | 관측 상태 | 시뮬레이션 제안 검증 상태 |
|---|---:|---:|
| 월 충돌 수 | 9 | 0 |
| 생산능력(개/라인) | 825 | 950 |
| 견인차 적재시간 | <120분 | <105분 |
| 생산홀 내 견인차 소요시간 | <44분 | <20분 |
| Kanban 보충시간 | <1.32분 | <2분 |

출처 Table 3. 생산능력의 시간 분모를 우리 교대당/판당 기준으로 변환할 충분한 정보는 **not found**. 특히 마지막 지표는 상한이 개선됐다고 단정할 수 없다. 보고된 제안 상태는 실제 후속 월의 완전한 실증 결과가 아니라 시뮬레이션 평가이다. 원문은 평균 충돌 관련 정지 25분 및 48 EUR/분을 사용해 10,800 EUR/월을 계산한다. $25\times9\times48=10800$으로 일치하지만 이 정지비를 우리 판의 계수로 옮길 수 없다.

저자들은 경로 정리 및 서로 다른 초기 재고로 공급 차량 도착을 엇갈리게 하는 대안도 제시한다. 즉, 모든 차량의 동시 도착이 목표가 아니다. 현장 증거의 한계: 특정 공장의 4개 라인과 2개 견인차, 사람의 통로 방해를 생략한 시뮬레이션, 원시 RTLS 로그의 공개 다운로드는 **not found**. 근거: 위 논문 §2 및 Table 3.

본 보고서의 반례: 하나의 도크에 서비스 시간이 $s$틱인 트럭 $k$대가 동시에 도착하면, 다른 제약이 없고 FIFO일 때 마지막 하역 완료는 도착 후 $ks$틱이고 총 대기는 $s k(k-1)/2$ 차량-틱이다. 도착시점이 같아도 부품이 준비되는 시점은 다르다. 필요시각 $n$보다 앞서 첫 서비스를 시작하여 마지막 완료를 $n$에 맞추는 일정은 동일한 총 도착 분산을 목표로 하는 정책보다 생산 정지를 줄일 수 있다. 실측 대기 분포 및 최적 분산은 자체 판에서 확인해야 한다.

공유 자원 $g$의 동시 사용 상한 $K_g$를 둔 정식화(제안):

$$
\sum_{r:g(r)=g}\mathbf1\{B_r\le t<C_r^{dock}\}\le K_g,\quad
A_r=C_r^{dock}=B_r+s_r,\quad B_r\ge E_r .
$$

$E_r$은 차량 도착, $B_r$은 실제 도크 시작, $s_r$은 서비스시간, $A_r$은 부품 사용 가능 시각(품질 확인 등 추가 지연이 없다는 가정), 모두 틱. 같은 도크를 공유하는 운송의 ETA는 서로 독립적인 상수가 아니다. 참고: 위 RTLS 연구; van Os & Basten (2026), https://doi.org/10.1016/j.cor.2025.107342 .

### 2.5 유연성 자체의 효과와 알고리즘의 효과가 섞이는 문제

Amon Göppert, Jonas Rachner, Robert H. Schmitt (2020), Automated scenario analysis of reinforcement learning controlled line-less assembly systems, Procedia CIRP 93, 1091–1096. https://publications.rwth-aachen.de/record/818178/files/818178.pdf .

첫 비교에서 작업시간 63–165초, 작업 50개, 작업장 6개, 도착 간격 170초 또는 110초를 사용했다. 170초의 낮은 부하에서는 두 구조의 평균 설비 이용률이 같은 낮은 수준이었다(Fig.3 본문 설명). 후속 고장 실험은 8개 작업장, 200작업, 운송 유닛 10개, 복제 20회/설정, 총 1,680회로 구성되었다(Table 2). 유연한 구조의 고장 대응 이점이 있었지만 저자는 추가 작업장에 의한 유연성의 비용을 경제적으로 비교할 필요와 MCTS 대 단순 휴리스틱의 추가 비교 필요성을 명시했다(§6).

우리 판에서 **고정 차량·설비·재고용량으로 정책만 변경한 효과**, 자원 증설 효과, 대체 공장/생산 경로의 허용 효과를 다른 실험 팔로 분리한다. 고장·부하가 적으면 더 유연한 정책의 선택지가 사용되지 않아 평균 효과가 거의 0일 수 있다. 반대로 동적 운송 자체가 늘어 차량 경합 및 비용을 올릴 수 있다. 후자는 우리 반증 가설이지 이 논문에서 입증된 비용 악화가 아니다.

### 2.6 새 온라인 스케줄러의 일반화 실패: 강한 단순 규칙과 동등한 경우

Katharina Hengel, Achim Wagner, Martin Ruskowski (2024), LOS data set: A Large Scale Online Scheduling Benchmark for Flexible Job Shop Problems with Setup and Transportation Times, ESAIM 2024. DFKI 공식 기록 https://www.dfki.de/web/forschung/projekte-publikationen/publikation/15372 ; 공개 원고 https://www.dfki.de/fileadmin/user_upload/import/15372_esaim_benchmark.pdf ; 편저 https://doi.org/10.1007/978-3-031-86489-6_16 .

저자들은 기존 FJSP 인스턴스들에서 RL과 SIRO(무작위 순서), SPT(최단 처리 중심) 사이 결과 분포가 상당히 겹쳤으며, Fig.1–4 중 SPT가 더 우수한 데이터셋도 있음을 보고했다. 일부에서 RL과 SPT는 거의 동일하다. 논문의 해석은 제한된 일반화와 기존 오프라인용 데이터셋의 한계이다. 이는 독립 복제 실패가 아니라 원 연구 내부의 반대/무차이 결과다.

반면 신규 LOS 설정(기계 25개, 작업 100개, 작업당 기술 5–8개, 처리시간 10–100, setup 10–50, 운송 스케일 20)에서 8,000개 이상 인스턴스를 생성하고 100개를 평가했다. 보고된 평균 makespan(논문 시간 단위, 실시간 초로 변환하는 근거 **not found**):

| 정책 | 평균 makespan |
|---|---:|
| RL | 3007.3 |
| SST+SPT | 3308.8 |
| SPT | 3466.35 |
| SST | 4262.19 |
| SIRO | 4287.16 |

출처 §4–5, Table 3 및 Fig.5. 저자 자신의 생성분포에서는 RL이 우수하다. 원 연구의 분포 밖에서도 더 우수하다는 결론은 불가하다. 우리 판에는 기계 처리·setup·운송시간만 있는 FJSP와 달리 여러 부품의 재고 결합 및 장부가 존재하므로, 위 makespan 수치를 우리 비용 개선율로 옮기지 않는다. 평가에는 복잡한 모델과 예측 기반 단순 규칙, 현행 실제 배차를 모두 포함한다.

### 2.7 최적화 모델의 누락: 차량 운송시간만 쓰는 것과 차량 자원을 모델링하는 것은 다르다

Lucas Berterottière, Stéphane Dauzère-Pérès, Claude Yugma (2024), Flexible job-shop scheduling with transportation resources, European Journal of Operational Research 312(3), 890–909. https://doi.org/10.1016/j.ejor.2023.07.036 . 기존 FJSP에 운송 자원을 명시적으로 결합하며 새로운 벤치마크를 생성했다. 정확한 수치와 데이터 라이선스는 이번 접근에서 **not found**(출판사 초록).

Roel W.M. van Os, Twan Basten (2026; online 2025), An exact decomposition-based approach to the conflict-free-transportation-constrained flexible job-shop scheduling problem, Computers & Operations Research 187, 107342. https://doi.org/10.1016/j.cor.2025.107342 ; https://research.tue.nl/en/publications/an-exact-decomposition-based-approach-to-the-conflict-free-transp/ .

후자는 생산 일정과 충돌 없는 이동을 함께 다루는 LBBD(CP+ILP)로 기존 휴리스틱 비교에서 약 절반의 벤치마크 makespan을 10% 이상, 최상 사례 35% 개선했다고 보고한다. 일부 인스턴스는 제한시간 내 최적성 미증명이다. 이전 휴리스틱 해가 약할 수 있다는 근거이나, 기존의 모든 충돌 미고려 정책이 실제로 불가능했다는 증거는 아니다. 또한 반제품 이동 문제와 다부품 공급 재고 문제는 다르다. 초록과 기관 기록 확인, 전문 PDF는 접근 차단되어 세부 변수·시간제한·원시 코드 라이선스 **not found**.

일정 모델의 완화와 실행 검증 관계(본 보고서 재정식화): $X_{full}\subseteq X_{relax}$이고 동일한 최소화 목적 $J$이면

$$
\min_{x\in X_{relax}}J(x)\le\min_{x\in X_{full}}J(x).
$$

따라서 충돌/도크/휴식 조건을 뺀 낙관적 모델의 목적값은 실행 가능 비용을 보장하지 않는다. 다만 목적 또는 입력이 달라지면 위 하한 관계도 성립하지 않을 수 있다. 최소화 문제에서 가능한 해 $U$와 증명된 하한 $L$이 있으면 $U\ge J^\star\ge L$이다. 양의 비용이면 검증용 상대 gap $(U-L)/U$를 별도로 기록할 수 있다($U=0$이면 절대차와 NA). 이 정의는 본 연구의 기록 계약으로, 위 논문이 사용한 gap과 동일하다고 주장하지 않는다.

### 2.8 논문 숫자의 분모 오류 사례: 경제효과를 다시 계산해야 하는 이유

Ilaria Papa, Martina Panico (2026), Simulation-based logistics optimisation in automotive manufacturing: from route rationalisation to smart agv implementation, The International Journal of Advanced Manufacturing Technology 144, 3001–3015. https://doi.org/10.1007/s00170-026-18039-z ; https://link.springer.com/article/10.1007/s00170-026-18039-z .

§3–5에서 초기 수요 감소 후 기존 경로의 부하 불균형(55–85%), 경로 재편 및 AGV 적용을 평가했다. 저자는 확률적 교란·고장·동적 배차를 모델에 넣지 않았음을 명시하고 단일 산업 사례의 직접 일반화를 경고한다. 특히 §3.3 및 §4.4의 8시간 교대 에너지비로 수동 견인차 10.65 EUR, AGV 두 대 3.48 EUR, 절감률 34.67%를 제시한다. 동일 분모 및 비교 대상이라면 표시된 두 금액으로 재계산한 값은

$$
1-\frac{3.48}{10.65}=0.673239\ldots\approx67.32\%,\qquad
\frac{3.48}{10.65}\approx32.68\%.
$$

34.67%와 일치하지 않는다. 다른 계산 근거 또는 정정 자료는 **not found**. 원문 수치를 허위라고 단정하지 않으며 원시 데이터와 산식 확인 전에는 어느 절감률도 우리 모델에 입력하지 않는다. 연간 인력비 절감 역시 경로 제거와 자동화가 합쳐진 효과이며 배차 알고리즘 단독 효과가 아니다. 원시 데이터는 요청 제공이라고 명시된다. 이 사례는 논문 수치에 대해 분모·단위·재계산 검사를 하는 직접적인 이유이다.

## 3. 동기화 지표가 오히려 나쁜 정책을 선택하는 구성 반례

이 절은 공개 연구가 아니라 우리 엔진 정의에서 도출한 정확한 합성 반례이다. 모든 숫자는 예시로 정한 값이다. 이론 배경은 앞의 공급 변동성, 도크 간섭, 납기 불확실성 연구이다. 실제 공장 수치로 전이 금지.

### 3.1 동시성, 조기 보유, 자재 정지의 불일치

배치 필요시각 $n=10$, A와 B 각각 한 개가 필요하고 자재가 충분하면 틱 10에 착수한다. 기존 일반 보고서의 산포 지표 $W=|A_A-A_B|$를 비교한다.

| 정책 | A 확보 틱 | B 확보 틱 | 산포 W | 필요시점 대비 전체 준비 지연 | 자재 정지 |
|---|---:|---:|---:|---:|---:|
| 미리 분산 공급 | 2 | 10 | 8 | 0 | 0 |
| 완벽한 동시 지각 | 12 | 12 | 0 | 2 | 2틱 |
| 완벽한 동시 조기 | 2 | 2 | 0 | 0 | 0 |

일관된 수량 배분, 같은 틱에 사용 가능, 설비 가용, 다른 수요 없음의 조건이다. 첫 정책은 조기 부품-틱 8, 세 번째는 16이다. 보유비가 양수이면 첫 정책이 세 번째보다 싸다. 따라서 산포 단독 최소화는 생산 정지 및 보유비를 동시에 최소화하지 않는다. 원 일반 조사 지표 및 정의: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q137/webgpt.md ; 불확실성 관련 직접 근거 https://doi.org/10.1080/00207543.2022.2086085 .

### 3.2 가장 긴급한 작지가 가장 좋은 공급 대상이라는 착각

단일 트럭, 시점 0, 같은 운송시간·물량·비용의 요청 A, B. A는 납기가 더 이르지만 조립에 추가 부품 X가 필요하고 X는 틱 100까지 공급 불가능하다. B는 A보다 늦은 납기지만 나머지 부품이 충분하다. 틱 1에 B를 공급하면 즉시 배치를 시작할 수 있고 A를 공급하면 여전히 정지한다. 틱 1~99만 비교하고 B를 나중에 공급하지 못하는 설정이면 B가 자재 정지 절감에서 엄격하게 우위이다. 반대로 X의 공급이 임박했고 이후 A 공급이 장시간 불가능하면 A를 미리 배송하는 편이 더 좋을 수 있다.

이는 단일 부품 슬랙과 AND-join의 관계에서 생긴 구성 반례이다. 기존 보고서는 이 효과를 반영하려 하나, 고정된 짧은 탐색 지평이 길게 지연된 X의 가치를 버릴 수 있다. 근거 구조: https://doi.org/10.1287/trsc.2025.0189 ; https://doi.org/10.1080/00207543.2022.2086085 .

### 3.3 축약 장부에서 이겨도 총 장부에서 질 수 있다

정지 및 지각 장부를 $J_R$, 차량·재고·기타를 $J_O$로 하자. 현행 A 대비 신규 B의 차이를 $\Delta J_R=J_R^B-J_R^A$, $\Delta J_O=J_O^B-J_O^A$라 하면

$$
\Delta J=\Delta J_R+\Delta J_O.
$$

$\Delta J_R=-10$이고 $\Delta J_O=+15$ 비용 단위라면 실제 $\Delta J=+5$이다. 축약 장부를 검색 점수로 이용하더라도 신규 정책의 최종 경제 평가로 대신할 수 없다. 이것은 사용자 장부의 항등식이고, 다른 비용을 동시에 평가하는 근거는 https://doi.org/10.1016/j.omega.2021.102544 .

### 3.4 탐색 지평과 판 종료: 누적 지각 보정도 미래 지각의 정확한 값은 아니다

$H$를 판 종료, $C_j$를 실제 작지 완료 틱(미완료면 $+\infty$), $d_j$를 납기, $q_j$를 수량, $k_j$를 단가라 한다. 원 장부의 종료 지각 누락을 보정한 기존 일반 보고서의 식은 $L_H=\sum_jk_jq_j[\min(C_j,H)-d_j]_+$이다. 미완료 작지에 대한 $L_H$는 종료 시점까지의 누적 손실만 계산한다.

새로운 반례: $H=10,d=5,q=k=1$인 작지가 두 정책에서 모두 미완료이면 두 정책의 $L_H=5$이다. 그러나 종료 이후 A에서는 11틱에 완료, B에서는 100틱에 완료된다면 동일 조건에서 최종 지각은 각각 6과 95이다. 따라서 보정 후 비용이 같아도 향후 수행 가능성이 같지 않다.

실험에서는 원 장부, 누적 장부, 미완료 수량, 종료 시점의 필요품 부족과 차량 위치, 별도로 신규 수요 유입을 중단하고 같은 후속 정책으로 drain한 종료 코호트 지각을 구분한다. drain의 최대 시간은 사전 고정하고 실패 건수를 별도로 남긴다. 미래 비용의 할인/잔존가치 계수에 대한 이 공장망의 산업 실측 근거 **not found**. 임의 종료 벌점으로 결론을 뒤집지 않는다. 원 장부 및 기존 보정식 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q137/webgpt.md .

## 4. (d) 재현성 감사: 추가 공개 자료와 접근 조건

| 공개 자료/논문 | 실제 확인 범위·접근 조건 | 독립 검증에서 할 수 있는 것과 없는 것 |
|---|---|---|
| Romero-Silva & Hurtado-Hernández 데이터(2022) https://doi.org/10.6084/m9.figshare.20079775 ; WUR 기관 데이터 기록 https://research.wur.nl/en/datasets/the-effects-of-supply-variability-on-the-performance-of-assembly-/ | 기관에서 데이터 DOI와 저자를 확인. Figshare 직접 접속 불가, 파일 구성 및 데이터 라이선스 **not found**. 논문은 별도로 자료 요청 가능 명시 | 분산 이동·무차이 결과의 독립 재계산 후보. 원시 판 이벤트 전체와 실제 차량망은 미확인. |
| Deliktaş, Özcan, Ustun, Torkul (2023) Mendeley Data V1, https://data.mendeley.com/datasets/rtzby7pv7m/1 ; 데이터 논문 Data in Brief 52 (2024), 109946, https://doi.org/10.1016/j.dib.2023.109946 | 43개 인스턴스, Instances.rar, 247KB, CC BY 4.0. 다운로드 목록과 라이선스 확인; 실제 압축 해제·실행은 하지 않음 | setup, 공장 셀 간 이동, makespan/총 지각의 다목적 해 검증. 여러 BOM 부품의 재고·트럭 근무·도크·유한 지평 장부는 별도 구축. |
| Hengel et al. LOS (2024), https://www.dfki.de/fileadmin/user_upload/import/15372_esaim_benchmark.pdf | 생성 매개변수 및 규칙 공개. 원 생성기 저장소, 원 8,000+ 인스턴스의 다운로드 및 라이선스 **not found** | 논문의 생성법을 참고한 별도의 재구현은 가능하나 동일 난수·데이터 복제라고 부르지 않음. |
| van Os & Basten (2026), https://doi.org/10.1016/j.cor.2025.107342 ; https://research.tue.nl/en/publications/an-exact-decomposition-based-approach-to-the-conflict-free-transp/ | 논문 CC BY, 출판사 초록은 GitHub 도구 및 벤치마크 제공을 명시. 정확한 저장소 URL과 코드 라이선스 **not found** | 충돌 없는 경로 및 생산 일정 하위 검증 후보; 링크를 확인하기 전 설치/재사용 주장 금지. |
| Baals et al. (2026), https://pubsonline.informs.org/doi/10.1287/trsc.2025.0189 | 출판사 supplementary material 안내 확인. 데이터 원본 파일 및 독립 이용조건 **not found** | 불확실 납기와 비상 운송 모델 검증 후보. 현재 직접 실행할 패키지 확인 못함. |
| Pekarčíková et al. (2025), https://doi.org/10.3390/app15169102 | 논문 CC BY, Data Availability Statement에 적용 없음으로 표시. 실제 RTLS 월 로그 공개 **not found** | 관측 빈도/측정 방법을 반례 동기로 사용; 우리 도크의 지연계수로 전이 금지. |
| Adenipekun et al. (2022), https://hal.science/hal-03602663v1/file/1-s2.0-S0305048321001535-main.pdf | CC BY 4.0 원문. 60개 인스턴스 전체와 실제 solver 구성의 다운로드는 **not found** | Tables 5–9 수치와 가정을 재검토; 전체 실행 재현 여부 별개. |

라이선스는 논문, 코드, 데이터별로 확인한다. 논문 CC BY라는 사실만으로 별도 공장 실측 데이터의 공개·재배포 허가를 가정하지 않는다. 독립 복제 실패 문헌이 없다는 것과 복제 성공이 입증됐다는 것은 다르다. 위에서 가장 즉시 사용 가능한 데이터는 Deliktaş의 43개 문제이며, 진짜 공급 동기화 전체 벤치마크는 **not found**. 해당 자동차 공장 간 BOM/입고/작지/차량/정지 원시 로그의 공개 접근 조건도 **not found**.

## 5. (e) 우리 판을 반증하는 시험: 기존 일반 조사에 추가할 시험만

현재 엔진을 실행하거나 저장소 코드의 정책 구현을 조사한 결과가 아니다. 아래 설정은 사전등록 제안이다. 기존 일반 보고서의 B0~B5, U1~U9, Leipzig 훈련/검증과 Škoda 홀드아웃 계약을 유지한다. 이 보고서의 핵심은 그 위에 **강한 비교군과 의도적으로 반대 결론을 만들 수 있는 조건**을 추가하는 것이다.

### 5.1 추가 팔: 강한 기준과 부정 대조

| 팔 | 제안한 행동 | 고정하거나 분리할 사항 |
|---|---|---|
| C0 | 현재 배포된 B0 | 차량 대수, 생산 순서, 도크, 비용, 동일 관측 |
| C1 | 훈련판에서 보정한 단순 최소부족 슬랙 + 품목 안전재고/시간 여유, 현행 투어 묶음 유지 | 강한 저비용 비교군. 단순 규칙을 의도적으로 약하게 설정 금지 |
| C2 | 일반 보고서에서 검증할 배치 결합·축약 장부 정책 | C1과 동일 시간/정보/차량 예산. 탐색 타임아웃 fallback 포함 |
| C3 | C2와 동일하되 운송마다 전체 ETA 시나리오(공통 충격 포함), 재고 완충을 적용 | 확률적 처리의 증분 분리 |
| C4 | C2의 신규 부품 조합 및 순위 중 하나씩 제거 | 정지 절감의 원인 식별, 추가 기능 무효 검증 |
| O | 매우 작은 상태의 완전탐색 + 독립 feasibility 검사 | 계산시간 제한 없이 작은 문제만 |
| O+ | 미래 실현값까지 아는 별도 완전정보 상한 | 정책과 경쟁시키지 않고 정보 가치의 최대 범위만 진단 |

구현 근거 방향: 단순 규칙 비교 https://www.dfki.de/fileadmin/user_upload/import/15372_esaim_benchmark.pdf ; 실행가능·추가 가치 분리 https://doi.org/10.1016/j.omega.2021.102544 ; 확률적 정보 https://doi.org/10.1287/trsc.2025.0189 .

### 5.2 반대 결과를 찾기 위한 요인 설계

아래 숫자는 문헌 실측값이 아니라 재현 가능한 민감도 격자로 제안한다. 각 조합에서 C0~C4의 초기조건 및 외생 충격을 짝짓는다. 원래 설정이 지원하지 않는 요인은 미구현으로 기록하고 효과를 0으로 간주하지 않는다.

| 요인 | 수준/구성 | 예상 반대 결론(사전 가설) |
|---|---|---|
| 정보 여유 | 원 요청 공개시점, 공개만 늦추어 예상 $m_r$ 분포 축소, 필요 직전 공개 | 비예견 C2가 정밀한 역산을 해도 불가능한 공급의 비중 증가 |
| 수요/부하 | 원 입력의 0.75, 1.0, 1.25배 강도(해당 판 생성기에서 가능할 때) | 저부하에서는 C1과 동일, 과부하에서는 도크 병목으로 C2 우위 소멸 |
| ETA 분포 | 원, 평균 보존 변동성 증가, 공급지 공통 지연 충격 | 평균 ETA 휴리스틱 순위 역전 |
| 조립/공급 변동 분리 | 상류 분산만 변화 vs 총 분산 고정 이동 | 두 실험의 효과 방향이 같지 않을 수 있음 |
| 도크 | 기존 용량, 최소 1을 유지한 병목 도크 용량 감축, 서비스시간 1.5배 | 공급 몰림으로 차량 대기/정지 증가 |
| 미래 지평 | 120/480/1440틱 및 사전 공개 장거리 리드타임 분위수 기반 지평 | 짧은 지평으로 인해 상류 이점 소실; 지나치게 긴 지평의 예측오차 |
| 종료 | 원 $H$, 동일 수요 코호트의 보조 drain | 장부 순위 및 미완료 위험 역전 |
| 차량 자원 | 원 차량 수 고정이 주시험, 별도 원 설정의 차량 수 변화 | 정책 효과와 증설 효과 구별 |

관련 근거: https://doi.org/10.1080/00207543.2022.2086085 ; https://doi.org/10.3390/app15169102 ; https://doi.org/10.1287/trsc.2025.0189 . 추가 합성 4개(3.1~3.4)와 도크 반례(2.4)는 U1~U9에 이어 U10~U14로 추가한다. U10 동시성/조기재고, U11 부족품 우선순위, U12 축약/총비용 역전, U13 종료 후 차이, U14 단일 도크 동시 도착이다. 각 반례의 기대값은 본문에 계산되어 있다.

홀드아웃은 일반 보고서의 SKODA 및 새 시드 3001–3030을 정책의 튜닝에 사용하지 않고 잠근다. 이 판이 이미 정책에 사용된 경우 결과 확인 전에 Mikawa/Asan/Spartanburg 중 미사용 판을 정한다. 필요하면 스트레스 조건 중 원본과 공통 도크 지연 하나를 주 홀드아웃으로 사전 지정하고 나머지는 탐색 결과로 표시한다. 30쌍은 제안된 초기 시험 크기일 뿐 검정력 보증이 아니다. 훈련판으로 필요한 표본수를 산정해 추가한다. 시드 ID가 엔진에서 실제 사용 가능한지 **not found**.

### 5.3 근거를 잃지 않기 위한 로그와 비교 지표

추가 기록은 다음과 같다.

| 계측 | 정의 |
|---|---|
| 정보 한계 | release/first-visible, 예측 버전, 실제 need, 최단 리드타임 하한, margin $m_r$ |
| 지연 분해 | 차량 이동, 출발 준비, 도크 대기, 하역, 상류 공정 지연, 최종 배치 시작 |
| 계획 불안정 | 이전 계획과 변경 계획에서 미실행 요청의 차량/목적지/시간 변경 횟수, 취소/재배정 비용이 엔진에 실제 존재하면 그 항 |
| 조합 실패 | 각 후보 번들 내 실제 타당성 검사 통과 여부, 동일 자원 경합 사유, 미선택 후보의 예측값/실현값 |
| 서비스·경제 | 기존/보정 비용, 미완료, 기존 정의 OTIF, 작지별 $q_j$, 정지 공장-틱, 도크 대기, 차량 own cost |
| 계산 | 결정당 wall time, 평가 후보 수, 타임아웃, fallback, 최적성 증명 여부 및 하한 |

기존 엔진의 집계 재고에서 임의 로트 ID를 발명하지 않는다. 수량 배분 규칙을 봉인하고 바꾸었을 때 KPI가 변하는지 기록한다. OTIF는 사용자 정의인 기한 도래 작지 건수 기준을 유지하되, 수량으로 가중한 별도 지표를 보조로 둔다.

$$
OTIF_q=100\frac{\sum_{j\in\mathcal J_H}q_j\mathbf1\{C_j\le d_j\}}{\sum_{j\in\mathcal J_H}q_j}.
$$

단위 %, 미완료는 0, 분모는 같은 외생 코호트의 제품 수량. 이 지표는 프로젝트 정의를 대체하지 않는다. 작은 작지의 선별 처리로 건수 정시율만 올라가는지를 진단한다. 정의와 정책 효과는 우리 연구 제안이다.

### 5.4 공통 난수(CRN)도 항상 통계 검정력을 높이지 않는다

방법론 예외(2019년 이전): R.D. Wright, T.E. Ramsay Jr. (1979), On the Effectiveness of Common Random Numbers, Management Science 25(7), 649–656. https://doi.org/10.1287/mnsc.25.7.649 . 재고 모델의 시뮬레이션에서 CRN이 음의 상관을 유도하여 차이 추정 분산을 오히려 증가시킨 사례를 보고한다. Paul Glasserman, David D. Yao (1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38(6), 884–908. https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers . 시간 사건의 단조성/연속성 조건과 CRN 효과를 다룬다.

$$
Var(J_P-J_B)=Var(J_P)+Var(J_B)-2Cov(J_P,J_B).
$$

$Cov<0$이면 독립 난수 비교 대비 차이 분산이 커진다. 따라서 같은 seed가 곧 좁은 신뢰구간 또는 공정한 외생 사건 대응을 보장하지 않는다. 올바른 주변분포가 유지되고 독립 seed 쌍이면 음의 상관 자체가 평균 차이를 편향시키는 것은 아니다.

기존의 짝 비교 계약을 폐기할 이유는 없다. 대신 서로 다른 정책에서도 동일 외생 사건 ID에 같은 난수를 매핑하고, 정책 탐색 난수와 외생 난수를 분리하며, 짝 비용 상관과 짝차 분산을 기록한다. 훈련판에서 별도 독립 난수 대조를 해 분산 감소 여부를 확인한다. 홀드아웃 결과를 보고 난수 매핑을 바꾸지 않는다.

### 5.5 순위의 정확도보다 선택 손실이 중요한 경우

축약 모델의 정확도 진단을 원 일반 조사의 pairwise 순위 일치율에만 맡기지 않는다. 작은 검증 스냅숏에서 동일 후보 집합 $\mathcal A_t$에 대해 완전 분기 결과 $J_t(a)$를 계산한다. 축약 모델이 고른 후보를 $\hat a_t$라 하면

$$
Regret_t=J_t(\hat a_t)-\min_{a\in\mathcal A_t}J_t(a)\ge0.
$$

단위 비용. 외생 시나리오 집합과 지평, 타당한 후보를 동일하게 고정했을 때의 비교이다. 순위 일치율이 높아도 1위만 뒤집혀 큰 손실을 내는 반례를 포착한다. 후보 생성 자체의 누락은 별도 오라클에서 진단하며, 후보 내부 regret가 0이어도 생성되지 않은 최적 행동의 손실은 알 수 없다. 평균·상위 꼬리·최악 regret와 타임아웃 포함 정책 전체의 비용을 함께 보고한다. 미래 실현값을 보는 진단용 완전 분기는 평가에만 쓰고 실제 선택기에 제공하지 않는다. 연구 제안의 배경: https://doi.org/10.1016/j.cor.2025.107342 ; https://www.dfki.de/fileadmin/user_upload/import/15372_esaim_benchmark.pdf .

### 5.6 무엇을 보고 실패라고 판정할 것인가

비용 차이 $D_s=J_{C2,s}-J_{C1,s}$를 독립 seed 쌍 단위로 계산한다. 비용은 보정 총 장부, 원 장부는 이차 결과. 기준판 $J_{C1,s}>0$일 때 별도로 상대차 $100D_s/J_{C1,s}$를 기록한다. 정시율 차이 $O_s=OTIF_{C2,s}-OTIF_{C1,s}$의 단위는 %p. 기존 일반 보고서의 짝 t 구간을 적용하되 전체 seed 및 원시 결과를 보존한다.

$$
CI(D)=\bar D\pm t_{0.975,n-1}s_D/\sqrt n .
$$

짝의 독립성과 차이 분포 조건 아래 해석한다. 출처: NIST/SEMATECH https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm (기존 보고서와 공통 방법론). 차이의 CI가 0을 포함하면 우월성 미입증이지 동등성 입증이 아니다. 비용상 실질 무차이 범위 $\epsilon>0$를 결과를 보기 전 사용자 판정 계약으로 고정하면, 충분히 좁은 신뢰구간이 $[-\epsilon,+\epsilon]$에 들어오는지를 별도로 판단할 수 있다. 허용 마진의 외부 표준값은 **not found**. 새 마진을 임의로 기존 사용자 계약에 덮어쓰지 않는다.

| 관찰 | 판정 |
|---|---|
| C2가 합법성 위반, 음수 재고, 미래 정보 누출 또는 U10~U14의 정답을 위반 | 구현 무효. 비용 성과와 무관 |
| 사전 고정 홀드아웃에서 C2–C1 비용 CI 하한 > 0이고 정시율에도 계약된 보상이 없음 | 통합 동기화 우월성의 반대 증거 |
| CI가 0 포함, 넓은 구간 | 불충분한 증거. 추가 시험은 원 계획에 따라 수행 |
| 비용/서비스 모두 사전 실질 동등범위 안, 복잡한 정책이 더 오래 걸림 | 동일 효과의 단순 정책을 우선할 실용적 근거 |
| C2 이점이 오라클 O+ 또는 미공개 미래 정보에서만 나타남 | 현장 적용 가능성 미입증 |
| C2가 기본 판에는 성공하지만 도크/정보변경 홀드아웃에서는 현행보다 악화 | 보편적 채택 거부, 조건부 gate 필요 |
| 원 장부만 개선, 보정/종료 코호트 drain은 악화 | 종료 편향 또는 목적함수 누락으로 해석, 채택 거부 |
| 동일 후보 C2의 regret 악화, 새로운 후보 생성의 효과만 확인 | 평가 모델이 아닌 후보 생성만 채택 검토 |
| 특정 조건만 C3 승리 | 불확실성 대응을 조건부로 활성화하는 정책을 새 시험에서 검증 |

복수 비교에서 유리한 판만 선택하지 않는다. 사전 지정한 주 대비 C2–C1 및 C2–C0를 공개하고, 기존 승인 비용/정시율/법규/blocked 작지 판정 계약을 우선한다. 나머지 요인은 효과 이질성을 찾는 탐색 분석으로 표시하며, 그 조건으로 만든 새 정책은 다시 새로운 봉인 판에서 평가한다.

### 5.7 재현용 실행 절차(개발 지시가 아니라 시험 명세)

~~~text
seal baseline commit, board hash, ledger definitions, event order
seal training/validation/held-out seeds and stress-factor manifests
for case in [U10, U11, U12, U13, U14]:
    assert exact outcomes in section 2.4 and section 3
for training_board, seed, stress in training_manifest:
    compare C0-C4 with equal information, fleet and decision budget
    log first-visible and ETA distribution; do not expose realized future
    derive strong simple baseline and freeze one main candidate
for sealed_board, seed, stress in heldout_manifest:
    run baseline and frozen candidate with event-keyed common shocks
    record original and accrued ledgers, fixed-cohort OTIF, legal violations
    retain failed, timed-out and unfinished outcomes; do not drop them
    for selected sealed snapshots only:
        enumerate feasible small candidate set offline
        record full-branch regret and feasibility mismatch
    run separate fixed-cohort drain with the same follow-on policy
report paired differences by board and stress, plus complete failure log
evaluate predetermined contract; do not tune and retest on same holdout
~~~

재현 manifest에는 기존 일반 보고서 필드에 추가하여 정보공개 지연, ETA 공동충격 ID, 도크 용량, 수요 변화, 원래 투어 묶음 모드, 후보/계산 예산, 종료 drain 정책 및 최대 길이, 사전 판단 마진을 기록한다. 이 파일에서는 새로운 설정 파일이나 코드 파일을 만들지 않는다.

## 6. 증거의 한계 및 확인하지 못한 것

- 실제 공장 간 트럭망에서 매트릭스/AGV 동기화가 직접 실패했다는 독립 실험: **not found**.
- 동일한 원시 로그를 다른 연구팀이 재실행하여 결과를 뒤집은 공식 재현 연구: **not found**. LOS 및 Romero-Silva의 반대 결과는 해당 연구 내 비교, RTLS 사례는 실제 관측이다.
- 보편적인 정시 공급/동기화 합격률, 실제 BMW/Škoda/Toyota/Hyundai 공장 도크 지연과 공급시점 예측오차 분포, 동일 장부로 평가한 산업 단가: **not found**.
- 2019–2026년 전체 문헌의 음성결과 빈도나 출판 편향의 크기: **not found**. 긍정 사례를 더 많이 발견한다고 성공 확률을 추정하지 않는다.
- 직접 접근 성공: Ranke & Bauernhansl 및 Papa & Panico의 출판사 본문, Adenipekun 및 Göppert, Hengel의 기관 공개 PDF 텍스트, Baals의 출판사 초록·서지, Mendeley Data 저장소. Romero-Silva와 Pekarčíková는 검색 색인된 원문 절 및 표를 확인했으나 출판사 직접 열기는 각각 403/429. van Os 논문은 출판사/기관 초록 확인, 기관 전문 PDF 403. PDF 3건의 페이지 화면 캡처를 요청했으나 캐시 오류로 실패하여 읽을 수 있는 텍스트 표와 저자 본문에 한정했다. 코드, 다운로드 데이터 바이트, 실험 재실행은 확인하지 않았다.
- 기존 보고서의 정책군, 판 분리, 장부 정의는 읽었으나 실제 엔진 소스와 설정의 현재 상태를 감사하지 않았다. 본문에서 제안한 강한 단순 기준, 부하 격자, 추가 반례, 분포 교란 및 판정 규칙은 사용자 승인 산업 표준이 아니다. 그대로 구현 전에 기존 판정 계약 및 실제 엔진 능력을 확인한다.

## 7. 이 관점이 우리 판에 바꾸는 것 → 출처

| 바뀌는 권고 | 지원 출처 |
|---|---|
| 공급 동기화를 절대적인 시간 일치가 아니라 정보 공개 여유·합법적 실제 사용 가능 시점으로 진단 | https://doi.org/10.1007/978-3-031-18326-3_22 ; https://doi.org/10.1287/trsc.2025.0189 |
| 평균 ETA와 개별 정시율만으로 배치 전체 정시 가능성을 추정하지 말고 공동 지연 및 병목을 시험 | https://doi.org/10.1080/00207543.2022.2086085 |
| 도크·차량·상류 공급 경합을 독립 타당성 검증기에 포함, 도착 몰림 반례 추가 | https://doi.org/10.3390/app15169102 ; https://doi.org/10.1016/j.cor.2025.107342 |
| 더 많은 후보 또는 더 많은 유연성을 무조건 채택하지 말고 강한 단순 기준과 증분 및 실행불가를 비교 | https://doi.org/10.1016/j.omega.2021.102544 ; https://publications.rwth-aachen.de/record/818178/files/818178.pdf ; https://www.dfki.de/fileadmin/user_upload/import/15372_esaim_benchmark.pdf |
| 비용 퍼센트 재계산, 원 장부·누적 장부·종료 잔여를 모두 검증 | https://doi.org/10.1007/s00170-026-18039-z ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q137/webgpt.md (사용자 장부의 대수적 반례, 외부 직접 검증 not found) |
| CRN의 실제 상관 및 짝 분산 확인, 미입증과 역전 구별 | https://doi.org/10.1287/mnsc.25.7.649 ; https://doi.org/10.1287/mnsc.38.6.884 ; https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm |
| 공개 43개 셀 스케줄링 자료로 하위 모형 검증하되 공장 간 전체 성능은 별도 홀드아웃 | https://data.mendeley.com/datasets/rtzby7pv7m/1 ; https://doi.org/10.1016/j.dib.2023.109946 |
