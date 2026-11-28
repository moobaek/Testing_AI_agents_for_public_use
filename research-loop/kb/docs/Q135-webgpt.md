---
id: Q135-webgpt
question_id: Q135
domain: logistics
source: webgpt
title: 확률적 재고 경로 문제 — 보완 품목과 차량 대수 한도
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q135 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q135 연구 보고서 — 보완재 품목과 유한 차량을 가진 확률적 재고·생산·조립 경로 최적화

- 조사 기준일: 2026-11-28
- 대상: TAKT 자동차 부품 인바운드 이산사건 시뮬레이션
- 조사 범위: stochastic inventory routing (SIRP), dynamic stochastic inventory routing (DSIRP), multi-product multi-vehicle IRP (MMIRP), stochastic production routing (SPRP), assembly routing (ARP), assemble-to-order (ATO), 다단계 BOM 생산·운송, 규모 확장 휴리스틱 및 공개 데이터.
- 근거 구분: **확립** = 문헌의 문제 정의·수리적 결과 또는 직접 확인된 공개 자산; **보고 결과** = 특정 논문 실험의 수치; **권고/가설** = TAKT에 맞춘 연구자의 설계 제안(아직 검증되지 않음); **not found** = 이번 검색에서 필요한 원문·수치·접근 조건을 확인하지 못함. 논문 출판연도는 권호 기준을 우선한다.
- 방법: 일반 웹 검색으로 학술지 원문 페이지, 저자 원고, 대학·연구기관 자료, 벤치마크 제공자 페이지, 공개 코드 저장소를 교차 확인했다. 일부 Elsevier/INFORMS 본문 직접 열기는 403/429/cache miss로 실패하여 검색에 노출된 저자 초록·본문 일부 및 기관 원고로 제한했다. Renault 저자 원고 PDF와 Chitsaz 등 저자 원고 PDF는 텍스트를 열어 확인했으나 페이지 스크린샷 요청은 실패했다. 공개 ZIP을 다운로드하여 전체 인스턴스를 실행하거나 라이선스를 별도로 법률 검토하지 않았다. 따라서 전수 문헌조사, 독립 재현, 실측 결과가 아니다. Deep Research는 사용하지 않았다.

## 0. 요약 및 핵심 판정

**권고: BOM 기반 조립 가능량을 제약으로 두는 다품목·다단계 동적 IRP/ARP를 바탕으로, 짧은 확률적 롤링 호라이즌에서 차량별 실행 가능한 투어를 생성하고, 투어 묶음의 반사실적 정지·지각 비용 감소를 평가한 뒤 전역적으로 선택하는 정책을 먼저 실험한다.**

IRP의 핵심은 어느 공장에 언제, 얼마를, 어떤 경로로 배송할지를 함께 결정하는 것이다. PRP는 생산량·생산 세팅까지 결정한다. 인바운드 조립에 특히 가까운 ARP는 복수 공급자로부터 필요한 부품을 수거하면서 조립 계획을 함께 결정한다. TAKT는 이 세 유형을 결합하되, 부품의 동시 가용성, 상류 생산 리드타임, 유한 차량, 시간 단위의 정지 비용과 작지 납기 비용을 별도로 구현해야 한다.

- IRP 분류: Coelho, Cordeau, Laporte (2014), *Transportation Science* 48(1), 1–19. https://doi.org/10.1287/trsc.2013.0472
- PRP 분류: Adulyasak, Cordeau, Jans (2015), *Computers & Operations Research* 55, 141–152. https://doi.org/10.1016/j.cor.2014.01.011
- ARP: Chitsaz, Cordeau, Jans (2019), *INFORMS Journal on Computing* 31(1), 134–152. https://doi.org/10.1287/ijoc.2018.0817
- BOM 다단계 생산·운송: Quetschlich, Moetz, Otto (2021), *European Journal of Operational Research* 290(1), 144–158. https://doi.org/10.1016/j.ejor.2020.08.005

다품목을 취급한다는 사실만으로 보완재 조립이 모형화되는 것은 아니다. 한 부품이 아무리 많아도 함께 필요한 다른 부품이 없으면 해당 배치를 시작할 수 없다. 따라서 SKU별 재고부족 페널티의 합, 운송 거리 최소화, 트럭 활용률 최대화는 각각 유용한 보조 지표이나 단독 목표로는 충분하지 않다. 이는 아래 BOM 제약에서 직접 도출되며 주문 단위 성능을 연구한 ATO 문헌과도 일치한다. Lu, Song (2005), *Operations Research* 53(1), 151–169. https://doi.org/10.1287/opre.1040.0146

가장 유용한 공개 자산은 (1) Coelho의 다품목·다차량 IRP 및 확률적 IRP, (2) HEC Montréal의 ARP 인스턴스·결과, (3) Renault의 다품목 대규모 IRP 코드·71개 산업 인스턴스, (4) DIMACS IRP 테스트와 검사기다. 각각 다른 제약을 검증하므로 하나의 점수로 합치지 않는다. 출처: https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; https://www.leandro-coelho.com/instances/stochastic-and-dynamic-inventory-routing/ ; https://chairelogistique.hec.ca/data/arp/ ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; https://zenodo.org/records/8177237 ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

**not found:** 확률적 수요·공급·여러 단계의 보완재 BOM·동적 차량 위치 및 휴식·30초 정지 비용·종료 시 미완료 작지 지각·TAKT와 동일한 약 8.6일 평가를 모두 포함하고, 공개 코드와 원자료가 있는 독립 벤치마크는 확인하지 못했다. 특정 BMW/Škoda/Toyota/Hyundai 공장 판의 실제 주문·재고·트럭·원가 자료 역시 not found. 판이 실제 공장을 참고했다는 사실을 실제 공장 검증으로 바꾸어 해석하지 않는다.

## 1. (a) 결정 문제와 정보 경계

### 1.1 어느 문제를 풀 것인가

| 문제 | 결정 | 통상적인 경계 및 TAKT 적용 한계 | 근거 |
|---|---|---|---|
| VRP | 주어진 운송 요청의 차량 배정·방문 순서 | 요청량·시점이 주어져 있으면 적합; 생산에 필요한 보충량 자체는 외부 결정 | https://doi.org/10.1287/trsc.2013.0472 |
| IRP | 방문일, 보충량, 경로, 재고 | 생산 계획 또는 소비량 외생; 단일 품목 모형도 많음 | https://doi.org/10.1287/trsc.2013.0472 |
| MMIRP | 품목별 수량, 공유 유한 차량의 경로 | 다품목은 허용하지만 BOM 상호보완성이 자동 포함되지는 않음 | https://doi.org/10.1080/00207543.2012.757668 |
| SIRP/DSIRP | 확률적 정보로 보충·경로 정책 결정 | 시점에 공개되는 수요·공급과 예측을 구별해야 함 | https://doi.org/10.1016/j.omega.2020.102304 ; https://doi.org/10.1016/j.cor.2014.07.001 |
| PRP/SPRP | 생산 세팅·생산량, 재고, 배송량·경로 | 고전적 PRP는 단일 생산자에서 고객으로의 배송; 생산이 고정이면 결정 차원에서 제외 | https://doi.org/10.1016/j.cor.2014.01.011 ; https://doi.org/10.1287/opre.2015.1401 |
| ARP | 조립 생산 계획 및 인바운드 부품 수거 | TAKT의 조립 부품 결합에 가까움; 원 논문의 결정적 수급 및 단일 조립 공장 제약은 확장 필요 | https://doi.org/10.1287/ijoc.2018.0817 ; https://doi.org/10.1016/j.ejor.2019.10.007 |
| ATO | 부품 재고 수준·배분·주문 충족 | 주문 단위 결합을 다루지만 일반적으로 트럭 경로까지 풀지는 않음 | https://doi.org/10.1287/opre.51.2.292.12781 ; https://doi.org/10.1287/opre.1040.0146 |
| 다단계 BOM 네트워크 | 원재료·중간품·완성품 및 운송의 연결 | 중간 생산·조립·운송 소요시간 표현에 유용 | https://doi.org/10.1016/j.ejor.2020.08.005 |

권고: 현 단계의 배차 변경 연구는 생산 제어기를 바꾸지 않고 현재 생산 규칙에 따른 **정책 제약형 DSIRP/ARP**로 시작한다. 모델에서 생산 개시 여부는 물리적으로 가능한 배치 및 기존 작지 순서로 결정된다. 생산 세팅·순서까지 조정할 수 있는지 확인 후에만 공동 PRP 실험으로 확장한다. 경로 최적화가 실제로 가지지 않은 생산 결정권을 허용하면 비교 자체가 다른 문제가 된다.

### 1.2 TAKT 운영적 정의

사용자가 제시한 조건: 허브, 공급자, 부품 공장, 조립 공장 간 운송. Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg를 참고한 판. 평가 구간은 약 8.6일, 1틱=30초. 배치 개시는 수요·라인 가용성 및 필요한 모든 부품 가용성이 충족되어야 한다. 정지 비용은 결품으로 배치를 시작하지 못하는 틱마다 부과되며, 지각 비용은 작지 종료 시에 한 번 부과된다. 트럭 운행·재고 유지 비용이 추가된다. 같은 시드로 정책을 비교한다. 이 문단은 외부 문헌 사실이 아니라 사용자 제공 실험 조건이다.

| 의사결정 시점에 제공할 상태 | 단위 / 데이터 | 경계 |
|---|---|---|
| 재고 및 예약 | 공장 i, 품목 p별 사용 가능한 개수, 예약 개수, WIP, 운송 중 수량 | 물리 재고와 도착 예정 재고 구별 |
| 작지 | 공개된 release, due, quantity, 제품, BOM, 남은 배치, 라인 상태 | 아직 공개되지 않은 작지·실제 미래 지연 금지 |
| 차량 | 차량별 현 위치/진행 중 도로, 적재량·품목, 예정 투어, 남은 운전시간·휴식, 도크 예약 | 동일 차량 이중 예약 금지 |
| 수급/시간 예측 | 현재 공개된 생산 계획, 공급 완료 예상, 경험적 이동·대기시간 분포, 공개된 수요 예측 | 예측오차 및 공통 충격 분포 포함; 실현값 금지 |
| 의사결정 | 차량-투어 할당, 상·하차 순서와 양, 출발·대기·복귀/머무름, 가능한 분할 배송 | 생산 순서 변경은 별도 실험 |
| 의사결정 이벤트 | 차량 해제, 도착, 신규 공개 작지, 공급·도크 이벤트, 재계획 타이머 | 30초 물리 틱과 최적화 호출 간격을 구별 |

위 표는 제안하는 구현 계약이다. 정보의 시점 구분은 Coelho 등 (2014)의 DSIRP 및 Adulyasak 등 (2015)의 다단계 SPRP에서 뒷받침된다. https://doi.org/10.1016/j.cor.2014.07.001 ; https://doi.org/10.1287/opre.2015.1401

정책의 정보집합을 \(\mathcal F_t\)라고 하면 현재 행동 \(a_t=\pi_t(S_t)\)은 \(\mathcal F_t\)-가측이어야 한다. 즉 두 시나리오가 t까지 같은 공개 이력을 가지면 t의 행동도 같아야 한다. 다음 상태 \(S_{t+1}=f(S_t,a_t,\xi_{t+1})\)에서 \(\xi\)는 t 이후 드러나는 외생 난수/사건이다. 의사결정 시각 t에서 미래의 시뮬레이터 원본 RNG를 열어 실제 미래를 미리 읽으면 비선견성(nonanticipativity)을 위반한다. 계획용 시나리오 RNG는 평가 RNG와 분리한다. 이는 다단계 확률계획의 정보구조에 맞춘 권고다. https://doi.org/10.1287/opre.2015.1401

## 2. (b) 표준 모형, 방정식, 변수

### 2.1 결정적 다품목 유한 차량 모형

아래는 MMIRP/ARP 문헌을 TAKT에 맞게 재구성한 표준형이지 논문 방정식의 복제나 현 코드 구현이라는 주장이 아니다. 근거: Coelho, Laporte (2013), *International Journal of Production Research* 51(23–24), 7156–7169, https://doi.org/10.1080/00207543.2012.757668 ; Chitsaz 등 (2020), *EJOR* 282(3), 896–910, https://doi.org/10.1016/j.ejor.2019.10.007 ; Quetschlich 등 (2021), https://doi.org/10.1016/j.ejor.2020.08.005 .

| 기호 | 의미·단위 |
|---|---|
| \(i,j\in V\) | 공장·허브·공급 노드 |
| \(p\in P,\ g\in G\) | 부품/품목, 생산 제품·배치 종류 |
| \(v\in K\) | 물리 차량, 개수 \(|K|\) 제한 |
| \(t=0,\dots,H-1\) | 시뮬레이션 틱 또는 계획 구간 인덱스; 후자는 별도 매핑 |
| \(I_{ipt}\) | 틱 t의 실제 가용 재고 [개] |
| \(A_{ipt},D_{ipt}\) | 구간 동안 상·하차 완료에 따른 도착/출하량 [개]; 여기서 D는 출하이지 최종 수요가 아님 |
| \(b_{ipg}\) | 제품 g 한 배치에 필요한 부품 p [개/배치] |
| \(a_{ipg}\) | 제품 g 한 배치 완료 시 산출되는 품목 p [개/배치] |
| \(u_{igt}\) | 생산 시작 배치 수 [배치] |
| \(L_{ig}\) | 생산 완료까지 걸리는 시간 [틱] |
| \(R_{ipt},E_{ipt}\) | 외생 입고, 외생 소비/출고 [개] |
| \(w_p,\ell_p\) | 품목 한 단위 중량 [kg/개], 적재 공간 [m³/개 또는 팔레트/개] |
| \(Q_v^w,Q_v^\ell\) | 차량 중량·부피 용량 [kg, m³ 또는 팔레트] |
| \(U_{ip}\) | 재고 상한 [개] |
| \(x_{ijvt}\) | 해당 구간의 차량 v의 i→j 운행 시작 여부 [0/1] |
| \(y_{ivt}\) | 차량 v의 노드 i 방문 여부 [0/1] (단일 투어 내 표현) |
| \(q_{ipvt}\) | 노드 i에서 차량 v의 품목 p 하차량 [개] |
| \(h_{ip}\) | 재고 보유비 [비용단위/(개·틱)] |
| \(c_{ijv}\) | 이동 비용 [비용단위/구간 운행] |
| \(f_{ig}\), \(c^P_{ig}\) | 생산 세팅비, 생산 변동비 [비용단위/세팅, 비용단위/배치]; 실제 제어 범위일 경우만 |

틱 내부의 사건 순서를 명확히 하여 다음 보존식을 적용한다. 시점 t에 도착이 완료된 자재만 배치 시작에 쓸 수 있다. \(I_{ipt}\)를 의사결정 직전 재고라고 두고 \(A,D,R,E\) 및 생산 완료는 구간 [t,t+1)에서 발생했다고 정의하면,

$$
I_{ip,t+1}=I_{ipt}+A_{ipt}-D_{ipt}+R_{ipt}-E_{ipt}
+\sum_g a_{ipg}u_{ig,t-L_{ig}}-\sum_g b_{ipg}u_{igt}.
$$

여기서는 \(u_{ig,t-L_{ig}}\)의 산출물이 구간 t에 입고 완료된다고 정한 이산화 예시다. 실제 구현에서는 WIP 완료 이벤트와 정확히 일치하도록 인덱스를 조정한다. t 이전 시작 WIP는 초기 상태로 명시하고 중복 입고하지 않는다. 출하·생산 시작은 같은 재고를 두 번 사용하지 않도록 각 사건 직전 잔량을 검사한다. \(0\le I_{ipt}\le U_{ip}\), 정수 수량 조건을 둔다. 생산량은 현재 실제 배치 순서의 필요량을 넘지 않고, 동시에 가동할 라인 수·작업시간을 넘지 않는다.

고전적 단일 허브·당일 복귀 IRP의 경로 변수에 대해서는 다음과 같이 쓸 수 있다. t는 이 식에 한해 한 차량이 하나의 투어를 수행할 수 있는 계획 기간이다.

$$
\sum_{j\ne i}x_{ijvt}=\sum_{j\ne i}x_{jivt}=y_{ivt}\quad(i\ne0),
\qquad
\sum_{j\ne0}x_{0jvt}=\sum_{j\ne0}x_{j0vt}\le1.
$$

$$
0\le q_{ipvt}\le M_{ipvt}y_{ivt},\qquad
\sum_{i,p}w_p q_{ipvt}\le Q_v^w,\qquad
\sum_{i,p}\ell_p q_{ipvt}\le Q_v^\ell.
$$

\(M_{ipvt}\)는 재고상한·공급 가능량·차량 용량에 맞춰 얻는 유효 상한이다. 부분경로를 없애려면 방문된 고객 부분집합 \(S\subseteq V\setminus\{0\}\)에 대하여 \(\sum_{i\in S,j\notin S}x_{ijvt}\ge y_{kvt}\ (k\in S)\) 같은 연결 제약을 추가한다. 분할 배송 허용 여부에 따라 \(\sum_v y_{ivt}\le1\)은 선택적으로 둔다.

TAKT에서는 강제 허브 복귀나 기간 내 투어 완결 가정을 강제하지 않는다. 위 식은 공개 IRP 벤치마크의 단순 형태를 검증하는 용도다. 여러 기간에 걸친 트럭 이동은 출발·도착 이벤트를 가진 시간 확장 경로, 또는 차량별 실행 가능한 투어 묶음으로 표현한다. 상·하차가 섞인 경로는 각 구간에서 차량 적재 \(l_{vp}\)에 대해 \(l'_{vp}=l_{vp}+pickup_p-delivery_p\), \(l'_{vp}\ge0\), \(\sum_p w_pl'_{vp}\le Q_v^w\), \(\sum_p\ell_pl'_{vp}\le Q_v^\ell\)를 검사한다. 차량 가용시간, 근무·휴식, 도크 점유, 포장단위 및 재고 예약도 모든 구간에서 검사한다. 다기간 이동이 도착시점과 재고를 바꾸는 실제 산업 사례: Bouvier 등 (2024), *Transportation Science* 58(1), 131–151, https://doi.org/10.1287/trsc.2022.0342 ; 저자 원고 https://arxiv.org/pdf/2209.00412 .

### 2.2 보완재: 조립 가능량과 결품 시간

한 제품 g만 다음 배치 후보이고, \(I^{avail}_{ipt}\)가 예약을 제외한 실제 가용 재고이며, \(b_{ipg}>0\)인 부품 집합을 \(P_{ig}\)라고 하면 자재 기준 조립 가능 배치 수는 정확히

$$
K_{igt}=\min_{p\in P_{ig}}\left\lfloor\frac{I^{avail}_{ipt}}{b_{ipg}}\right\rfloor .
$$

여러 제품이 재고를 공유할 때 개별 \(K_{igt}\)를 더하면 안 된다. 대신 \(\sum_g b_{ipg}u_{igt}\le I^{avail}_{ipt}\)를 동시에 만족시켜야 한다. 또한 실제 생산은 수요, 작업 순서, 라인·금형·WIP 제약을 통과해야 한다. \(K\)는 자재상한이지 곧바로 실제 생산량이 아니다. 위 식은 BOM 수량보존의 직접적인 결과. 근거 모형: https://doi.org/10.1016/j.ejor.2019.10.007 ; https://doi.org/10.1016/j.ejor.2020.08.005

예측 소진 시간을 이용한 값싼 후보 생성은 다음과 같다. \(\widehat I_{ip}(t+\tau)\)는 이미 확정된 도착과 계획된 생산·소비를 반영한, 배치 필요량을 검사하기 직전의 예상 잔량이다.

$$
\tau^{kit}_{ig}=\inf\{\tau\ge0:\exists p\in P_{ig},
\widehat I_{ip}(t+\tau)<b_{ipg}
\ \land\ \text{해당 배치 시작 수요 존재}\}.
$$

소진 예측은 실제 소비가 결품으로 중단된 경우 잠재 수요와 실현 소비를 구별해야 한다. 과거 실현 소비량만으로 수요를 추정하면 정지 때문에 수요가 낮아 보이는 문제가 생길 수 있다(이 상황의 논리적 귀결). 예측 시나리오별 \(\tau^{kit}\)의 하위 분위수, \(\Pr(K_{igt}=0)\), 납기까지의 여유시간을 활용하되 단일 숫자로 확정하지 않는다.

주문을 충족하는 조건부 확률은 \(A_p=\{I_{ip}^{avail}\ge b_{ipg}\}\)라 할 때 \(P_{kit}=\Pr(\cap_{p\in P_{ig}}A_p\mid\mathcal F_t)\). 이 값은 독립일 때만 \(\prod_p\Pr(A_p\mid\mathcal F_t)\)와 같다. 주변 확률만 아는 경우 합집합 부등식으로 \(P_{kit}\ge\max(0,1-\sum_p\Pr(A_p^c\mid\mathcal F_t))\); 상계는 \(\min_p\Pr(A_p\mid\mathcal F_t)\). 예측 시 공통 생산 스케줄·공급 차질·도착 지연의 상관을 보존한다. ATO의 결합 분포·주문 충족 연구: Lu, Song, Yao (2003), *Operations Research* 51(2), 292–308, https://doi.org/10.1287/opre.51.2.292.12781 ; Lu, Song (2005), https://doi.org/10.1287/opre.1040.0146 .

예시(합성, 문헌 수치 아님): 한 배치에 A=1, B=1, 초기 재고 (0,0), 최대 2개를 운송 가능. A만 2개 운송하면 K=0, A=1 B=1이면 K=1. 서로 다른 차량이 A와 B를 각각 운송하더라도 두 배송이 모두 도착해야 1배치를 해제한다. 각각의 한계가치가 0인데 결합 가치가 양수일 수 있다. 이 반례 하나로 독립 품목 가치의 단순 합과 단일 품목 탐욕 정책의 보편 최적성은 부정된다. 다만 모든 상태에서 결합 이득이 크다는 결론은 아니다.

### 2.3 주문 단위 지각과 평가 장부

사용자 명세에 따른 원 장부:

$$
C_{\rm raw}=\sum_{t=0}^{H-1}\sum_i s_i Z_{it}
+\sum_{o:C_o\le H}\rho_o Q_o(C_o-d_o)^+
+C_{\rm truck}+C_{\rm holding}+C_{\rm other}.
$$

여기서 \(Z_{it}=1\)은 해당 틱의 정지 청구 조건(수요가 존재하고 자재 부족으로 배치 시작 불가)을 만족함, \(s_i\)는 비용단위/정지틱, \(C_o\)는 작지 종료틱(미완료면 \(+\infty\)), \(d_o\)는 납기틱, \(Q_o\)는 작지 수량[개], \(\rho_o\)는 비용단위/(개·틱), \(x^+=\max(0,x)\)이다. 실제 평가에서 \(H\)의 종료 사건 포함 여부는 엔진에 맞춰 고정한다. 트럭 임금·감가·연료·기타비는 현재 엔진의 실제 부과 이벤트 그대로, 재고 비용은 예컨대 \(\sum_{i,p,t}h_{ip}I_{ipt}\) 형태이되 원 장부가 샘플링하는 시점과 단위를 맞춘다. 시간당 요율이면 30초/3600초를 곱하여 틱당 요율로 바꾼다.

문제: 미완료 작지는 \(C_o>H\)이므로 지각 비용 합에서 빠진다. 다른 비용이 같은 두 정책에서 이미 지각한 주문을 닫은 정책만 비용을 부과받고 열린 정책은 0을 받는 사례가 존재한다. 이 사실은 사용자 장부식에서 바로 도출된다. 따라서 기존 비교의 재현성을 위해 원 장부를 보존하고, 동시에 아래 보정 장부를 별도로 계산한다. 승인 없이 공식 KPI 정의를 바꾸지 않는다.

$$
C_{\rm accrued}=C_{\rm raw}+
\sum_{o:C_o>H,\ d_o<H}\rho_o Q_o(H-d_o).
$$

이 식은 닫힌 작지의 원래 청구를 유지하고 미완료 작지에는 H까지 이미 발생한 지각만 인식한다. 관찰된 모든 작지에 대해 \(\rho_o Q_o[\min(C_o,H)-d_o]^+\)를 합한 것과 동일하다(종료 경계 규칙이 같고, 초기 시점 전 지각이 있다면 동일한 초기 발생분을 양 팔에서 차감). 종료 시점 이후의 미관측 지각을 추정한 것이 아니다. 열린 작지의 일부 배치가 완료된 경우도 원 장부가 작지 전체 수량에 부과하는 경우 그 계약을 유지한다. 잔량 기반 청구를 추가하고 싶다면 다른 KPI로 명시해야 한다. 주문 단위 비용과 품목 단위 비용이 다른 문제라는 문헌 근거: https://doi.org/10.1287/opre.1040.0146 . 보정식 자체는 이 보고서의 제안이다.

정시율(사용자 정의 OTIF):

$$
O=\{o:0\le d_o\le H\},\qquad
OTIF_H=\frac{\sum_{o\in O}\mathbf1(C_o\le d_o)}{|O|}.
$$

미완료·기한 경과 작지도 분모에 포함, 분자가 0이다. 분모 0이면 NA를 기록한다. 주문 집합과 due가 정책별로 달라질 수 있으면 외생 작지 모집단을 고정한 지표를 추가하고, 각 정책의 실제 모집단과 차이를 표시한다. 업계의 일반적인 납품 OTIF 정의를 이 시뮬레이터의 작지 정시율로 바꿔 쓰지 않는다.

정지/지각은 서로 다른 계약 비용이므로 두 항목 모두 원 장부에 남긴다. 같은 원인으로 두 비용을 예방했더라도 실제 장부의 차이면 이중계산이 아니다. 반대로 품목별 예상 절감액을 더하면서 같은 작지의 정지 예방액을 여러 번 더하는 것은 잘못이다. 보정 장부는 발생 지각을 비교하지만 H 이후의 장기 비용을 모두 반영하지 못한다. 동일 정책으로 추가 평가 구간을 설정하거나 공통 후속 정책을 써서 종료 상태의 민감도를 보조 실험할 수 있다. 이 변경은 새로운 실험 계약이며 not found인 실제 미래 지각을 숫자로 채우지 않는다.

### 2.4 확률적 모형: MDP/SDP, 두 단계·다단계 SAA

유한 호라이즌 기대비용 최소화:

$$
V_t(s)=\min_{a\in\mathcal A(s)}
\mathbb E\!\left[c_t(s,a,\xi_{t+1})+V_{t+1}(f(s,a,\xi_{t+1}))\mid\mathcal F_t\right],
\qquad V_H(s)=\Phi(s).
$$

\(\mathcal A(s)\)는 적재·차량 가용·도크·생산·법적 제약을 만족하는 행동 집합, \(c_t\)는 구간의 실제 비용단위 증가량, \(\Phi\)는 미청구 지각·종료 상태 가치이다. 동일 비용을 두 번 넣지 않는다. 예를 들어 지각을 틱별로 이미 발생주의로 기록했다면 종료 시 같은 항을 다시 넣지 않는다. 비할인 유한 호라이즌은 사용자 장부에 맞춘 선택이다. 확립된 SDP/rollout 연구: Bertazzi, Bosco, Guerriero, Laganà (2013), *Transportation Research Part C* 27, 89–107, https://doi.org/10.1016/j.trc.2011.06.003 ; Alarcon Ortega, Malicki, Dörner, Minner (2024), *Computers & Operations Research* 163, 106503, https://doi.org/10.1016/j.cor.2023.106503 .

두 단계 확률계획의 일반형:

$$
\min_{x\in X}\left[c^\top x+\sum_{\omega\in\Omega}p_\omega Q(x,\omega)\right],
\quad
Q(x,\omega)=\min_{y_\omega\in Y_\omega}
\{q_\omega^\top y_\omega:W_\omega y_\omega\ge h_\omega-T_\omega x\}.
$$

\(x\)는 공개 전 확정할 출발·방문·예약 등, \(y_\omega\)는 공개 후 변경 가능한 배송량·생산량·재고·백로그 등, \(\omega\)는 시나리오, \(p_\omega\ge0\), \(\sum p_\omega=1\), \(c,q\)는 비용 계수, \(W,T,h\)는 제약 계수와 우변이다. 균등 샘플의 SAA(sample average approximation)는 기대값을 \(m^{-1}\sum_{\omega=1}^m Q(x,\omega)\)로 바꾼다. 이 구조는 계획 시점에 전체 시나리오 미래를 볼 수 있는 정책을 뜻하지 않는다. 두 단계 모델의 두 번째 단계에서 전체 미래가 공개되는 가정은 온라인 TAKT보다 낙관적일 수 있다. 다단계에서는

$$
a_t^\omega=a_t^{\omega'}\quad
\text{if } \mathcal F_t^\omega=\mathcal F_t^{\omega'}
$$

를 적용한다. 현 시점의 확정 행동만 실행하고 새 정보가 공개될 때 재최적화한다.

- Adulyasak, Cordeau, Jans (2015), *Operations Research* 63(4), 851–867: 단일 품목 SPRP, 세팅·방문은 먼저, 생산 및 배송량은 이후 결정하는 구조에 Benders, SAA, rollout을 적용. https://doi.org/10.1287/opre.2015.1401 ; 연구기관 기술보고서 https://www.gerad.ca/en/papers/G-2012-57
- Alvarez, Cordeau, Jans, Munari, Morabito (2021), *Omega* 102, 102304: 수요와 공급이 모두 확률적이며, 경로를 먼저 정하고 수량·재고 및 대응은 이후 결정하는 모델. Progressive hedging 기반 휴리스틱으로 시나리오 수 확장. https://doi.org/10.1016/j.omega.2020.102304
- Geiger (2025; online 2024), *Central European Journal of Operations Research* 33, 121–144: 생산은 먼저 고정하고 배송 경로를 나중에 변경할 수 있는 SPRP의 SAA와 adjustable SAA. 공개 HTML에서 모델·실험 확인. https://link.springer.com/article/10.1007/s10100-024-00913-4
- Baals, Emde, Jabali (2026), *Transportation Science* 60(4), 652–674: 생산 순서 변경으로 배송 납기가 불확실한 고정 밀크런의 운송 요청 배정, 이후 도착 조정·급송을 포함한 두 단계 모형. https://doi.org/10.1287/trsc.2025.0189

공개 이후 실제로 바꿀 수 있는 결정이 많을수록 해당 정보구조의 실행가능 정책 집합이 넓어진다(집합 포함의 직접 귀결). 하지만 재계획 비용, 이미 움직이는 트럭, 변경이 금지된 운송 약속이 추가되면 실용적 성능은 별도 검증해야 한다. 평균 수요만 쓰는 정책의 이론적 한계는 Bertazzi, Bosco, Laganà (2015), *Omega* 56, 112–121에서 특정 운송 조달 IRP에 대해 증명된다. 일반 TAKT의 개선 폭은 not found. https://doi.org/10.1016/j.omega.2014.09.010

### 2.5 분해법 및 불확실성 처리

**Benders decomposition.** 두 번째 단계가 LP이고 쌍대 가능 영역이 \(\lambda\ge0, W_\omega^\top\lambda\le q_\omega\)일 때 \(\theta_\omega\ge\lambda^\top(h_\omega-T_\omega x)\)를 마스터에 순차 추가한다. 실행 불가능 시 feasibility cut도 필요하다. 생산 세팅과 경로 같은 이진 선택을 마스터에, 수량과 재고를 하위 문제에 둔다. 배치 정수성과 도크 충돌·정지 여부까지 하위 문제가 정수형이면 LP 쌍대 컷만으로 원 문제의 정확성을 주장할 수 없다. integer L-shaped/logic-based Benders 또는 완화 기반 bound와 실행가능 해를 분리해야 한다. 연구 근거: https://doi.org/10.1287/opre.2015.1401 ; https://doi.org/10.1287/trsc.2025.0189 .

**Progressive hedging.** 시나리오별 정책 후보 \(x^\omega\)를 분리하여 합의 \(\bar x=\sum_\omega p_\omega x^\omega\)를 향하도록, 하위 목적에 \(u_\omega^\top x^\omega+(\gamma/2)\|x^\omega-\bar x\|^2\)를 추가하고 \(u_\omega\leftarrow u_\omega+\gamma(x^\omega-\bar x)\)로 갱신한다. \(\gamma>0\), \(u_\omega\)는 합의 위반 페널티의 승수. 다단계이면 같은 공개 이력 그룹별로 합의한다. 정수 경로에서는 휴리스틱으로 활용하고 최적성 보장을 자동 주장하지 않는다. Alvarez 등 (2021)의 SIRP 적용: https://doi.org/10.1016/j.omega.2020.102304 .

**강건 최적화 및 chance constraints.** 확률 분포를 신뢰하기 어려우면 \(\min_{x\in X}\max_{\xi\in\mathcal U}C(x,\xi)\) 형태 또는 \(\Pr(\text{필수 배치의 모든 부품 충족}\mid\mathcal F_t)\ge1-\epsilon\)를 비교한다. \(\mathcal U\)는 보수적 외란 집합, \(\epsilon\)은 허용 결품 확률로 정책 파라미터다. 공동 확률 제약과 품목별 확률 제약은 다르다. Solyalı, Cordeau, Laporte (2012), *Transportation Science* 46(3), 327–340은 독립·대칭·범위 제한 수요 조건의 강건 단일품목 IRP를 연구한다. 이를 상관된 BOM 수요에 곧바로 동일 보장으로 옮길 수 없다. https://doi.org/10.1287/trsc.1110.0387 . 모든 작지의 합동 무결품을 강제할 경우 유한 차량에서는 실행불능일 수 있으므로, TAKT에서는 실제 정지 비용을 먼저 유지하고 서비스 제약은 민감도 분석으로 둔다. 실제 목표 \(\epsilon\)의 최적 값은 not found.

## 3. 규모 확장 방법: 무엇이 실용적인가

### 3.1 방법별 증거와 적용 순위

| 방법 | 계산 구조 | 장점 및 경계 | TAKT 권고 | 원전 |
|---|---|---|---|---|
| Exact MILP, branch-and-cut | 차량·방문·경로 정수변수, 수량·생산, 유효 부등식 | 최적성/하한 확인; 시나리오·틱이 늘면 계산 부담 | 소형 정답지 | Adulyasak 등 (2014), *INFORMS J. Comput.* 26(1), 103–120, https://doi.org/10.1287/ijoc.2013.0550 ; Chitsaz 등 (2020), https://doi.org/10.1016/j.ejor.2019.10.007 |
| Branch-and-price / route set partitioning | 열=실행 가능한 투어; master와 pricing | 경로의 수가 많을 때 강력, 시간·수량 제약 포함한 pricing은 복잡 | 후보 투어 MILP부터 시작; exact column generation은 이후 | Wang 등 (2025), *TR-E*, https://doi.org/10.1016/j.tre.2025.104297 |
| 생산·보충·경로 분해 matheuristic | 생산/보충계획 → VRP → 통합 재최적화 | 구조별 하위 문제 활용; 앞 단계 고정하면 최적해를 놓칠 수 있음 | 기본 설계 우선 | Cordeau, Laganà, Musmanno, Vocaturo (2015), *C&OR* 55, 153–166, https://doi.org/10.1016/j.cor.2014.06.007 ; Chitsaz 등 (2019), https://doi.org/10.1287/ijoc.2018.0817 |
| ALNS/LNS + 수량 최적화 | 투어·고객·품목 제거/재삽입, 수량 LP/MIP | 초기 실행가능 계획을 점진 개선; 시간 예산 제어 가능, 전역 최적성 보장 없음 | 다중 차량·BOM 묶음 재배치 | Adulyasak 등 (2014), *Transportation Science* 48(1), 20–45, https://doi.org/10.1287/trsc.1120.0443 ; Bouvier 등 (2024), https://doi.org/10.1287/trsc.2022.0342 |
| 롤링 호라이즌/rollout | 현재 상태에서 후보를 샘플 미래로 평가, 첫 행동 실행 | 정보 공개를 반영, 전체 미래 재계산은 비쌀 수 있음 | 가장 직접적인 온라인 정책 | Bertazzi 등 (2013), https://doi.org/10.1016/j.trc.2011.06.003 ; Coelho 등 (2014), https://doi.org/10.1016/j.cor.2014.07.001 |
| Benders/SAA/PH | 시나리오와 확정 결정을 분해 | 오프라인 기준과 불확실성 민감도에 적합, 정확성은 하위 구조에 의존 | 작은 참조 모델/느린 주기 | https://doi.org/10.1287/opre.2015.1401 ; https://doi.org/10.1016/j.omega.2020.102304 |
| 가격/가치함수 근사 | 자원의 기회비용 또는 상태 가치 추정 | 빠른 후보 평가, 결합 비용을 잘못 근사하면 편향 | 계산이 병목일 경우 2차 단계 | Adelman (2004), *Operations Research* 52(4), 499–514, https://doi.org/10.1287/opre.1040.0114 |
| 확률적 lookahead + 근사 경로 비용 | 시나리오 샘플, 축소 문제, 실제 경로 생성 | 복잡한 의사결정을 저렴하게 평가하지만 근사 보정 필요 | 상류/하류 축약 모형 검증 후 도입 | Cuellar-Usaquén, Ulmer, Gomez, Álvarez-Martínez (2024), *EJOR* 318(3), 1028–1041, https://doi.org/10.1016/j.ejor.2024.06.011 |

ALNS의 일반적 방법은 제거·복구 연산자를 선택하고 성과에 따라 가중치를 조정하는 것이다. Ropke, Pisinger (2006), *Transportation Science* 40(4), 455–472, https://doi.org/10.1287/trsc.1050.0135 . TAKT에선 랜덤 품목 제거만 아니라 동일 작지의 부족 부품 묶음, 상류 생산을 해제할 부품 묶음, 동일 도크 경쟁 투어, 임박 납기 그룹, 휴식 후 출발 가능 차량 그룹을 연산자 단위로 삼는다. 이는 권고이며 논문 연산자를 그대로 옮긴 것이 아니다.

### 3.2 후보 계획의 반사실 가치

현재 공개 상태 \(s\), 확정된 진행 작업 \(F\), 실행 가능한 후보 계획 \(A\), 공통 계획용 시나리오 \(\omega\)를 사용한다. 기준 정책 \(\pi_0\)는 후보 실행 여부 외에 동일하다. 평가 구간 \([t,t+L]\)에서

$$
B_{\rm plant}(A\mid s)=\frac1m\sum_{\omega=1}^{m}
[C_{\rm plant}(s,F,\mathrm{hold};\pi_0,\omega)
-C_{\rm plant}(s,F,A;\pi_0,\omega)] .
$$

\(C_{\rm plant}=C_{\rm stoppage}+C_{\rm accrued\ late}\); 계산량을 줄이기 위한 축약 장부다. hold는 무기한 차량 방치가 아니라 해당 결정점에서 후보를 수행하지 않고 공통 후속 정책으로 이어가는 명시적 대안이다. 비교 구간 시작의 기존 지각 발생분을 공통 상수로 빼고, 종료 보정 일치 및 이미 청구한 지각의 중복계산을 검사한다. 후보가 운송을 지연시켜 평가 구간 밖으로 비용을 밀어내지 않도록 동일 \(L\), 동일 종료 상태 규칙을 사용한다.

$$
B_{\rm net}(A)= B_{\rm plant}(A)-\Delta C_{\rm truck}(A)
-\Delta C_{\rm holding}(A)-\Delta C_{\rm other}(A).
$$

여기서 \(\Delta C\)는 후보-기준 비용 변화로, 음수이면 절감이다. 전체 정책의 선택과 최종 채택은 원·보정 **전체 장부**로 한다. 축약 장부만 감소하는 경우는 별도 기록한다.

차량 점유 \(\Delta T_v\) [차량·틱]의 가치를 추정하려면 \(B_{\rm plant}/\sum_v\Delta T_v\)를 후보 생성에 활용할 수 있다(분모 양수인 경우만). 그러나 이 비율의 순위는 차량의 위치·법적 가용성과 결합 투어를 고려하지 않는다. 가격 근사를 사용할 때 \(\lambda_{vt}\) [비용단위/차량·틱]를 상태별로 추정하고 이미 전역 rollout이 반영한 기회비용을 다시 공제하지 않는다. 일정 차량 수 변화에서 얻은 평균 한계비용을 모든 시간과 위치의 트럭 가치로 고정하지 않는다. 관련 근거는 Adelman (2004)의 운송비 할당·가치근사, Bertazzi 등 (2013)의 rollout이다. https://doi.org/10.1287/opre.1040.0114 ; https://doi.org/10.1016/j.trc.2011.06.003 . 이 절의 점수는 본 보고서의 제안이며 성능 not found.

상호작용은 \(\Gamma(A,B)=B_{\rm plant}(A\cup B)-B_{\rm plant}(A)-B_{\rm plant}(B)\)로 측정할 수 있다. \(\Gamma>0\)이면 두 투어의 결합 이득, \(\Gamma<0\)이면 중복 이득 또는 경쟁이다. 예를 들어 A·B가 서로 부족한 부품을 가져오면 단독 가치 0, 결합 가치 양수가 가능하다. 따라서 단독 상위 후보만 잘라서 결합을 평가하면 필요한 투어를 모두 놓칠 수 있다. BOM으로 연관된 후보는 단독 점수가 낮아도 묶음 후보를 적어도 한 개 생성해야 한다.

### 3.3 제한 차량에서 전역 선택

각 후보 \(r\in\mathcal R\)를 차량별로 실행 가능한 전체 투어(또는 여러 차량의 결합 투어)로 생성한다. \(z_r\in\{0,1\}\), \(a_{rvt}=1\)은 r이 해당 차량·틱을 점유, \(e_{ript}\)는 r의 출발 전 재고 예약량, \(d_{rit}\)는 도크 사용량이라고 하면 제한된 후보집합에서의 마스터 예시는

$$
\max_z \sum_r \widehat B_r z_r
$$

$$
\sum_r a_{rvt}z_r\le A_{vt},\quad
\sum_r e_{ript}z_r\le U^{avail}_{ipt},\quad
\sum_r d_{rit}z_r\le D^{dock}_{it}.
$$

\(A_{vt}\)는 기존 약속을 제외한 차량 가용성(0/1), \(U^{avail}\)은 확정 공급·기존 예약을 반영해 과잉 예약을 막는 수량, \(D^{dock}\)은 가용 도크 수이다. 동적 재고는 시간순 누적 수량제약으로 검증하고 도착 전 사용을 금지한다. 이미 예약된 계획·법규 위반 가능성은 hard constraint로 처리한다. 목적계수의 가산은 근사이며 \(\Gamma\)가 큰 쌍에 대해 보조 이진 변수 \(z_{rs}=z_rz_s\), \(z_{rs}\le z_r,z_s;\ z_{rs}\ge z_r+z_s-1\) 및 \(\widehat\Gamma_{rs}z_{rs}\)를 추가하거나 묶음 후보 자체를 열로 만든다. 이 중복 표현을 동시에 사용해 이득을 두 번 넣지 않는다. 후보집합 밖의 최적해를 보장하지 않는다. 최종 조합을 한 번 재평가해 충돌·가치 중복을 검사한다.

관련 방법: Chitsaz 등 (2019)의 통합 분해 https://doi.org/10.1287/ijoc.2018.0817 ; Wang 등 (2025)의 시간 인덱스/열 기반 경로 모델 https://doi.org/10.1016/j.tre.2025.104297 . 위 마스터는 TAKT 맞춤 설계다.

### 3.4 추천 온라인 실행 절차

1. 차량 해제, 도착, 계획 변경 등 이벤트에서 공개 상태를 스냅샷. 진행 중 약속은 고정한다.
2. 기존 정책의 계획을 반드시 후보에 넣고, 직접 보충·밀크런·다중 픽업/배송·머무름/복귀 대안을 생성한다. 수송 가능성은 차량 단위로 검사한다.
3. BOM 결합 기준으로 부족 부품을 연결한다. 하류 주문의 해제 가능성과 상류 생산 리드타임을 예측하고, 각 품목의 발송 가능량은 실제 공급/예약과 대조한다.
4. 값싼 도착시각·재고 전파로 후보를 줄인다. 단독 점수만으로 결합 후보를 제거하지 않는다.
5. 계획 전용 난수로 동일 미래 시나리오를 후보와 hold에 사용한다. 짧은 축약 시뮬레이션에서 반사실 장부 차이를 구하고 상위 후보를 전체 엔진의 분기 실행으로 재검증한다.
6. 차량·도크·자재 공유를 고려한 제한 마스터로 계획을 합친다. ALNS 교환 또는 BOM 단위 제거/복구 후 전체 비용을 검사한다.
7. 시간 예산까지 최선의 실행가능 계획을 유지하고 현재 확정 구간만 실행한다. 예산 초과 또는 실행가능 계획 없음이면 현재 안전 정책으로 복귀한다.
8. 다음 이벤트에서 재계획. 후보 생성 수, 거절 이유, 예측/실측 비용 차이, 계산시간, 선택/미선택 차량, fallback을 기록한다.

문헌은 위 구성요소의 근거이고 절차 전체는 검증 가설이다. https://doi.org/10.1016/j.cor.2023.106503 ; https://doi.org/10.1287/trsc.1120.0443 ; https://doi.org/10.1287/ijoc.2018.0817 ; https://doi.org/10.1016/j.ejor.2024.06.011

계산복잡도 관리: 계획시계를 실제 30초 물리시계와 분리한다. 시간 격자 크기는 후보 비교 파라미터이며, 모델에서 올림한 이동시간이 실제 도착보다 낙관적이지 않은지 확인한다. 예측된 결품과 실제 결품이 다른 경우 계획 간격을 좁히거나 정확한 이벤트 예측을 사용한다. 작은 부분 재실행은 전역 공유 상태가 바뀌면 이전 결과를 재사용할 수 없으므로 상태 의존성·캐시 키와 일치 검증이 필요하다. 권고하는 초기 탐색격자: 재계획 이벤트 + 10/30/60분 타이머, 예측길이 2/6/12/24시간, 시나리오 수 1/8/32, 의사결정 시간 상한 0.1/1/5초. 모두 조사자가 제안한 후보값이며 실제 현장 표준·문헌 권장값이 아니다. 현 엔진에서 처리량 측정 후 고정한다. 실제 최적 격자·시나리오 수·결정 시간 예산은 not found.

## 4. (c) 보고된 수치 및 전이 가능 범위

각 수치는 서로 다른 문제·목적·기준·컴퓨터를 사용한다. 개선률, 최적성 gap, 계산시간 단축률, 새 최선해 수는 서로 치환할 수 없다. 동일 자동차 공장 개선량을 의미하지 않는다.

| 연구(저자, 연도, 학술지) | 보고 수치와 비교 기준 | 조건과 전이 제한 | URL |
|---|---|---|---|
| Adulyasak, Cordeau, Jans, 2014, *INFORMS Journal on Computing* 26(1), 103–120 | ML(maximum-level)에서 35 고객, 3 기간, 3 차량까지 2시간 이내 최적해; 병렬로 IRP 45·PRP 50 고객까지 같은 3 기간/3 차량. OU(order-up-to)는 단일 코어에서 IRP 30 고객·3기간, PRP 30 고객·6기간·3차량까지 | 고전적 결정적 IRP/PRP; 30초 단위 네트워크 및 실시간 배차 아님 | https://doi.org/10.1287/ijoc.2013.0550 |
| Cordeau, Laganà, Musmanno, Vocaturo, 2015, *C&OR* 55, 153–166 | 50 고객·5 품목까지 3단계 휴리스틱 유효하다고 보고 | 결정적 수요, ML, 분할 배송, Java/CPLEX 12.2, i7 2.40GHz/32GB. 보완재 제약과 확률 수요 성능 not found | https://doi.org/10.1016/j.cor.2014.06.007 |
| Chitsaz, Cordeau, Jans, 2019, *INFORMS J. Comput.* 31(1), 134–152 | IRP·PRP 기존 2,628개 중 781개 새 최선해. 저자 원고 표 2의 ARP 기본 세트는 480개씩 3세트, 14/50/100 부품·공급자, 6기간; 일부는 차량 수 상한 없음 | 781은 IRP/PRP 결과이며 ARP 1,440개에 대한 최적해 개수가 아니다. ARP 소형 1차량, 큰 세트는 무제한 차량 조건이 포함됨 | https://doi.org/10.1287/ijoc.2018.0817 ; https://chairelogistique.hec.ca/wp-content/uploads/2017/10/CCJ_DH.pdf |
| Adulyasak, Cordeau, Jans, 2015, *Operations Research* 63(4), 851–867 | 선행 2012 GERAD 보고서: 재최적화 사용 시 Benders 비재최적화 대비 약 40–50%, branch-and-cut 대비 80% 초과의 계산시간 감소 | 단일품목, 비교된 시나리오·알고리즘에 해당하는 선행보고서 결과. 정지 비용 절감률 아님 | https://www.gerad.ca/en/papers/G-2012-57 ; https://doi.org/10.1287/opre.2015.1401 |
| Alarcon Ortega, Malicki, Dörner, Minner, 2024, *C&OR* 163, 106503 | 기간 내부 소진·수요를 고려한 계획이 전체 기간 집계 계획 대비 20% 초과 절감 가능하다고 보고 | 소매 수요, 기간 내부 독립 확률수요, 재고·실판매 손실·운송비. TAKT의 30초 최적화가 20% 절감한다는 뜻 아님. 전체 수치표 직접 접근 not found | https://doi.org/10.1016/j.cor.2023.106503 |
| Geiger, 2025, *CEJOR* 33, 121–144 | 180 합성 사례, 5/10/15/20 고객, 3–5기간, 2차량, 명목 수요 5–25, 명목값 ±30% 이산 균등. ASAA1st가 논문 EVP_LB 비교에서 평균 최대 6.1% 개선, SAA_GE는 평균 2.4% 개선으로 보고 | 단일품목·소형·합성분포·경로 변경 가능 구조. 해당 비교의 하한 정의와 사후 평가를 유지해야 함. TAKT 분포나 비용률로 직접 사용 금지 | https://link.springer.com/article/10.1007/s10100-024-00913-4 |
| Bouvier, Dalle, Parmentier, Vidal, 2024, *Transportation Science* 58(1), 131–151 | 71개 산업 인스턴스; 평균 30품목, 16거점, 600고객, 21일. 90분 예산 비교에서 초기+local search 평균 2.88M€, route-based matheuristic 2.48M€, LNS 2.10M€ (저자 원고 §7.3). 초기 대비 약 27.1%, route-based 대비 약 15.3% 감소(해당 평균값으로 계산) | Renault 역물류 포장재, 장거리 복수일 경로, 정지/작지 지각 미포함. 낮은 품질의 flow lower bound로 gap 과대평가 가능하다고 저자 명시. 유한 공유 차량과 BOM 동일 검증 아님. 90분은 온라인 30초 틱에서 실행 가능한 시간이 아님 | https://doi.org/10.1287/trsc.2022.0342 ; https://arxiv.org/pdf/2209.00412 |
| Wang, Zheng, Liang, Shi, 2025, *Transportation Research Part E* 104297 | 실제 규모를 모방한 합성 사례에서 최선 발견 하한 대비 평균 gap 4.42%, IP 직접 CPLEX 대비 계산시간 90% 초과 감소, ML 가속 평균 13% 단축 | 자동차 조립부품 포장단위·시간별 수요, 동일 차량, 수거→인바운드 창고. 비용은 운송·재고이며 확률 다단계 생산·정지 비용을 함께 검증하지 않음. 하한 기준 gap을 실제 최적해 대비 편차와 혼동 금지 | https://doi.org/10.1016/j.tre.2025.104297 |
| Baals, Emde, Jabali, 2026, *Transportation Science* 60(4), 652–674 | 70개 현실적 테스트 중 62개 최적해(정수 L-shaped) | 사전 고정 밀크런, 확률적 납기, 급송 가능. TAKT가 급송 또는 외부 차량을 허용하지 않으면 대응 집합이 다름 | https://doi.org/10.1287/trsc.2025.0189 |
| Skålnes, Ben Ahmed, Hvattum, Stålhane, 2024, *EJOR* 313(3), 992–1014 | 270개 현실 유사 인스턴스, 10–200고객, 최대 12기간, 비정상 수요 패턴·차량/지리 변화 | 비정상(non-stationary) 수요는 시간에 따라 달라진다는 의미이며 그 자체가 확률적 공개 구조를 뜻하지 않음. BOM 없음 | https://doi.org/10.1016/j.ejor.2023.08.010 |
| Ropke, Pisinger, 2006, *Transportation Science* 40(4), 455–472 | 350개 초과 pickup-delivery benchmark, 최대 500 요청, 50% 초과 사례에서 기존 최선해 갱신 | VRP 계열이며 IRP/ARP의 직접 성능 근거는 아님 | https://doi.org/10.1287/trsc.1050.0135 |

수치의 정확한 의미: 최적성 검증용 상대 gap을 통일해 저장할 때 \(g=(UB-LB)/|LB|\times100\%\)로 정의하고, \(LB=0\)이면 절대차를 별도 저장한다. 여기서 UB는 실행가능 해의 최소화 비용, LB는 수학적으로 유효한 하한이다. 논문에서 다른 분모를 사용하면 원 정의를 함께 기록하고 재계산하지 않은 수치를 억지로 통일하지 않는다. 계산시간 단축률은 동일 인스턴스·시간 측정 기준에서 \(1-T_{\rm new}/T_{\rm old}\). 기존 해 대비 비용 감소는 \(1-C_{\rm new}/C_{\rm old}\) (분모 양수). Renault 수치는 저자 원고에 나온 평균 비용끼리 계산한 것이므로 평균 개별 감소율이 아니다. 근거: https://arxiv.org/pdf/2209.00412 .

### 4.1 현실 조건 및 외삽 금지

- 확률모형: Geiger의 ±30% 균등 수요는 실험 생성 조건이다. TAKT 수요 CV, 공급 변동, 품목 수요 상관, 이동/도크 시간분포의 실제 공장별 적합 범위는 not found. 측정 데이터 또는 엔진의 공개 시나리오 생성 규칙을 사용하되 실제 공장 추정치라고 하지 않는다.
- 차량·기간: 문헌의 일/시간 단위 기간과 TAKT 물리 틱은 같지 않다. 8.6일 전 구간을 30초 정수계획으로 바로 펼치는 대신 이벤트·계획 구간으로 압축하고 정확한 물리 엔진에서 확인한다.
- ARP의 원문 모델은 중앙 조립 공장과 여러 공급자를 포함하지만 수급이 사전에 알려져 있고 결품·백로그를 허용하지 않는 버전이다. TAKT는 부족 상태에서도 계속 진행되어 비용을 지불하므로 모형의 hard demand 충족을 그대로 강제하면 공차량 부족 문제를 가려버릴 수 있다. https://doi.org/10.1016/j.ejor.2019.10.007
- Quetschlich 등 (2021)은 실제 다단계 자동차 생산 네트워크에 임의 BOM을 적용한 모델을 제시한다. 다만 해당 회사 원자료의 공개 다운로드 및 TAKT 장부와 동일한 정지·납기 비용 계수는 not found. https://doi.org/10.1016/j.ejor.2020.08.005
- **not found:** 실제 Leipzig·Regensburg·Mlada Boleslav·Mikawa·Asan·Spartanburg의 차량 가용수, 부품별 조립 상호보완성, 운송 시간분포, 정지 및 작지 지각 요율에 대한 동시 공개 검증 자료. 현장 비용 범위와 개선률을 추정하지 않는다.

## 5. (d) 공개 데이터, 벤치마크 및 오픈소스

### 5.1 우선 사용할 공개 자산

| 우선순위 / 자산 | 확인한 파일 및 문제 경계 | 접근·라이선스 | URL |
|---|---|---|---|
| 1. HEC Montréal ARP, Chitsaz 등 | ARP/Instance/에 ARP_Chitsaz, IRP_Archetti_2007/2012, PRP_Bertazzi, PRP_Boudia 디렉터리 확인. Results와 Read me도 있음 | 웹 공개 목록; 파일 재배포·상업 사용의 명시적 라이선스 not found. Read me 직접 열기 실패. 다운로드·해시·허용조건 확인 후 사용 | https://chairelogistique.hec.ca/data/arp/ ; https://chairelogistique.hec.ca/data/arp/Instance/ ; https://chairelogistique.hec.ca/en/scientific-data/ |
| 2. Coelho & Laporte MMIRP | 다품목·다차량 instances, solutions(XLS 포함), README, C++ 로더. 공급자 무한재고/보유비 없음 변형의 결과도 제공 | 저자 사이트 공개 링크, 개별 ZIP/로더 라이선스 not found; 공개 다운로드와 오픈소스는 별개 | https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ |
| 3. Coelho 등 DSIRP | 단일 차량·단일품목 확률적/동적 IRP 인스턴스 및 결과 | 저자 사이트 공개, 데이터 재사용 라이선스 not found. 차량/BOM 확장은 자체 파생 실험 | https://www.leandro-coelho.com/instances/stochastic-and-dynamic-inventory-routing/ |
| 4. Archetti IRP / 다차량 확장 | 2007/2012 고전적 인스턴스 및 해; 다차량 변환에 원래 차량 용량을 차량 수로 나눠 반올림한 방식이 명시됨 | 공개 링크, 명시적 데이터 라이선스 not found. 원본과 변환판 별도 ID 사용 | https://www.leandro-coelho.com/instances/inventory-routing/ |
| 5. Rutgers DIMACS IRP | 2022년 challenge, 소형 800개·대형 240개, 3/6기간 또는 6기간. 고정 소비·공급·유클리드 거리, 해 형식 및 Python feasibility checker. 소형 Sabs5n5_5_L6, Sabs5n5_5_H6 두 인스턴스는 infeasible이라고 주최자가 명시 | 공개 ZIP/검사기 링크; 각 자료의 재배포 라이선스 not found. 원 형식과 검사 규칙 그대로 사용 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| 6. Renault InventoryRoutingLNS.jl | Julia LNS, flow lower bound, 초기해, 경로 기반 matheuristic, 품목/고객 reinsertion, 재현 스크립트 | GitHub MIT 코드. 데이터 라이선스 별도 확인 필요 | https://github.com/LouisBouvier/InventoryRoutingLNS.jl |
| 7. Renault instances / solutions | Zenodo v1, 2023-07-24. instances.tar.gz 83.2 MB, MD5 5a557a2edd50bb308bf955f754b22503; solutions.tar.gz 13.8 MB, MD5 3c8c66e0a567c818b6f60443d0e9087f | 공개 다운로드 확인. 페이지 텍스트에서 구체적인 데이터 라이선스 이름 not found, API 열기 실패. 코드 MIT를 데이터에 적용하지 말고 메타데이터 확인 | https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 |
| 8. Two-echelon IRP fleet / PRP | 2E-IRPFM instances ZIP 및 상세 XLS, 2E-PRP instances와 결과. 상·하류 및 fleet 구조 검증 | 저자 사이트 공개 다운로드 링크; 데이터 라이선스 not found | https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ ; https://www.leandro-coelho.com/two-echelon-production-routing-problem/ |
| 9. Skålnes 등 270개 현실유사 데이터 | 논문이 인스턴스와 하한·상한 평가를 설명, Coelho online IRP 페이지가 Skålnes 결과를 제공 | 논문 및 결과 링크 확인; 원 인스턴스 ZIP의 직접 주소·데이터 라이선스 not found | https://doi.org/10.1016/j.ejor.2023.08.010 ; https://www.leandro-coelho.com/online-irp-algorithms/ |
| 10. Three-front parallel B&C PRP/IRP | 논문 저자 페이지에 instances and detailed results 링크 | 공개 링크, 라이선스 not found | https://www.leandro-coelho.com/three-front-parallel/ |
| 11. ALNS Python | 범용 destroy/repair/acceptance/selection/stopping 프레임워크; Wouda, Lan (2023), *Journal of Open Source Software* 8(81), 5028 | MIT 코드; Python 자체 구현 어댑터 필요. TAKT 완성 솔버는 아님 | https://github.com/N-Wouda/ALNS ; https://doi.org/10.21105/joss.05028 ; https://alns.readthedocs.io/en/stable/setup/installation.html |

접근 조건은 링크 제공 상태에 관한 이번 확인이다. 실제 파일 다운로드가 성공했다는 뜻이 아니다. Renault GitHub README의 재현 명령:

~~~julia
using Pkg
Pkg.activate(".")
Pkg.instantiate()
include("test/run_example.jl")
# 전체 71개 재현은 include("test/main.jl")
~~~

출처: https://github.com/LouisBouvier/InventoryRoutingLNS.jl . 저장소를 복제한 후 Julia REPL에서 실행하며 전체 실험은 매우 오래 걸린다고 저자가 주의한다. 의존 솔버와 데이터 라이선스를 별도로 확인한다. Julia 코드를 TS 엔진에 그대로 이식할 이유는 없다. 투어 구조, 품목별 수량 재최적화, 고객/품목 제거-복구, 검증용 비용 계산을 독립적으로 참조한다.

추가 참고: Wang 등 (2025) 자동차 인바운드 시간변동 수요 논문은 합성 테스트 생성의 존재를 확인했으나 원 인스턴스와 코드의 명확한 공개 다운로드는 not found (https://doi.org/10.1016/j.tre.2025.104297). Geiger (2025)의 생성 조건은 공개 원문 §4.1에서 확인되나 완전 원본 시드/코드 다운로드 not found (https://link.springer.com/article/10.1007/s10100-024-00913-4). Baals 등 (2026)의 supplementary material은 학술지 DOI 페이지에서 안내하지만 전체 인스턴스와 라이선스는 not found (https://doi.org/10.1287/trsc.2025.0189). 공개 PDF·논문 라이선스와 데이터/소스 코드 라이선스를 혼동하지 않는다.

### 5.2 계층별 검증 방법

- D0: DIMACS/Archetti로 단일품목 재고보존, 배송 전후 상한, 거리 반올림, 유한 차량, 경로 연결, 비용 계산을 일치시킨다. DIMACS 주최자의 설명에서 소비/배송 변수 표기 혼선이 있더라도 입력 형식·검사기 및 방문 전 상한을 우선하여 검증한다. 출처 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing .
- D1: MMIRP로 품목별 적재와 재고, split delivery 설정을 확인한다. 출처 https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ .
- D2: ARP로 모든 BOM 부품이 동시에 존재할 때만 생산이 가능한지 확인한다. 1차량/무제한 차량 원본 조건을 보존하고 제한 차량 변형은 별도 데이터셋으로 기록한다. 출처 https://chairelogistique.hec.ca/data/arp/ ; https://doi.org/10.1287/ijoc.2018.0817 .
- D3: Coelho stochastic instances로 미래 정보 은폐·시나리오 기반 선택을 검증한다. 출처 https://www.leandro-coelho.com/instances/stochastic-and-dynamic-inventory-routing/ .
- D4: Renault 공개 자료로 규모 증가에 따른 실행가능 투어와 재고/운송 비용, 알고리즘 계산량을 확인한다. 원 문제를 통과한 뒤 TAKT로 변환한다. 출처 https://zenodo.org/records/8177237 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl .
- D5: 실제 사용자 판으로 최종 정지·지각·OTIF·법규의 공동 평가. 공개 원본과 달라진 자원 수·시간·비용·BOM·난수 조건은 변환 명세에 기록한다.

각 데이터 파일에 출처 URL, 다운로드 날짜, SHA256, 원본 버전, 라이선스, 변환 코드 버전, 단위와 원본/파생 여부를 기록한다. 원본 해 값을 TAKT의 다른 목적함수에 대한 최적해로 쓰지 않는다. 위 절차는 제안이다.

## 6. (e) TAKT 재현 실험 계획

### 6.1 가설과 사전등록

H1: 다품목 동시 충족을 고려한 후보 묶음 평가가 현재 배차 대비 정지 및 발생 지각 비용을 감소시킨다.
H2: 확률적 롤링 호라이즌이 동일한 후보집합 및 계산 예산의 평균 예측 방식보다 보정 총비용 또는 정시율을 개선한다.
H3: 유한 차량의 전역 투어 선택이 개별 투어 탐욕 순위보다 공유 도크·재고·차량 충돌을 줄이며, 개선이 held-out 판에서도 나타난다.
H4: 축약/부분 재실행이 전체 시뮬레이션 기반 평가 대비 선택 오류를 허용 수준 이하로 유지하고, 비용 측정 및 시간예산을 만족한다.

위 네 가지는 검증 전 가설로, 실제 개선량은 not found. 판정 기준은 사전 고정하고 결과에 따라 변경하지 않는다. 사용자 기존 판정 계약이 있으면 우선하며, 아래의 수치와 분할은 본 조사자의 임시 권고다.

### 6.2 소형 완전탐색과 반례

작은 시간 확장 그래프를 완전탐색 또는 MILP로 풀어 최적 행동과 비용을 기록한다. 합성 예시 데이터(수치는 계산 검증용, 실제 공장 측정치 아님):

- 초기 t=0, 평가 H=8틱, 조립 공장 P, 공급자 S_A와 S_B, 차량 1대, 적재 2개. 초기 P 재고 A=B=0, 공급자 각각 A 또는 B 2개. 생산 배치 1개에 A=B=1, 생산시간 1틱, 작지 Q=1, release=0, due=4. 이동/상하차를 합친 한 공급자 직접 왕복이 2틱, 두 공급자 묶음 투어는 3틱에 두 부품을 동시에 하차 완료하는 예시. 실제 후보 경로를 해당 시각과 맞게 정의한다.
- 도착 직후 같은 틱에서 생산 시작 허용, 완료는 다음 틱. t=0,1,2에서 배치 개시 불가, t=3에서 묶음 투어가 해제, t=4 종료. A 2개만 가져오면 B가 없으므로 생산 불가. 직접 두 번 순차 수거라면 t=4 배치 시작, t=5 완료, 1틱 지각. 정지비 10/틱, 지각비 1/(개·틱), 다른 비용 동일이라는 시험 조건이면 묶음 투어 정지 30, 지각 0; 순차 직접 배송 정지 40, 지각 1; 완전 미배송 정지 80, 원 지각 0, 보정 지각 4. 엔진의 실제 사건 순서가 다르면 숫자가 바뀌므로 이 toy의 시각 계약을 그대로 구현하는 별도 단위시험이다.
- 정지비를 0으로 바꾸고 두 정책의 운송 비용도 동일하게 만든 별도 toy: 늦게 닫는 정책이 미완료 정책보다 원 지각 비용이 높은지, 보정 장부에서는 종료까지 실제 누적 지각을 일관되게 비교하는지 확인한다.
- 두 차량·한 도크의 동시 도착 경쟁, 동일 상류 재고를 두 차량이 동시에 예약하는 반례, 생산 완료 전에 출하하려는 반례, 도착 시각이 휴식 제약을 위반하는 반례, 시뮬레이션 종료 직전 작지, 초기 미완료 WIP, 분할 배송·포장량 반례를 각각 고정 seed 없이도 재현 가능한 테스트로 추가한다.
- 작은 문제에 대해서는 가능한 행동 순서와 배치를 모두 나열하여 참 최적값을 얻고, 후보 선택 regret \(C(a_{\rm heuristic})-\min_{a\in\mathcal A}C(a)\)를 같은 후속 규칙·시나리오로 계산한다. 완전탐색이 실제 엔진의 행동집합을 빠뜨리지 않았는지 확인한다.

모형 근거: https://doi.org/10.1016/j.ejor.2019.10.007 ; https://doi.org/10.1287/opre.1040.0146 . 숫자 및 toy는 본 보고서 생성.

### 6.3 팔(arm) 설계

| 팔 | 변경 사항 | 분리하려는 효과 |
|---|---|---|
| B0 | 현재 실제 활성 tour bundle 및 replenishment ranking, 설정·차량 수·원장부 그대로 동결 | 기준판 |
| B1 | B0와 같은 경로/후속 정책에서 단순 품목별 예상 소진·납기 여유 순위 | 값싼 일반 보충 baseline |
| B2 | BOM 조립 가능량/결합 부족 우선순위, 기존과 동일한 차량 후보·탐욕 선택 | 보완재 인식의 효과 |
| B3 | B2 + 결합 투어 후보·공유 차량/도크의 제한 마스터, 평균 예측(m=1) | 결합 행동과 전역 선택 효과 |
| B4 | B3 + 확률 시나리오 rollout, hold 대안, 공통 시나리오 | 불확실성 정보 효과 |
| B5 | B4 + ALNS 또는 수량 재최적화, 동일 총 계산시간 | 탐색 확장 효과 |
| O | 아주 작은 인스턴스에서 전체 행동 완전탐색/MILP, 별도 미래정보 oracle은 참고용 | 실제 정답, 낙관적 하한 구분 |

B3–B5 비교에서 계산 시간 예산, 하드웨어, 현재 의사결정 횟수, fallback 규칙을 기록한다. B4의 m=1은 평균예측으로 정의하고 확률 샘플 하나와 구별한다. B0의 기존 정책 계산량은 그대로 측정하며 강제로 느리게 만들지 않는다. 각 개선 팔마다 원 장부와 보정 장부를 같은 기록에서 산출한다. 미래 실현값을 직접 쓰는 oracle을 실용 정책과 경쟁시키거나 그 결과를 성능 채택 기준으로 쓰지 않는다.

### 6.4 데이터 분할 및 시드

권고 분할: Leipzig/Regensburg 판을 개발·조정용으로 사용하고, 다른 판 중 Mikawa를 구조가 다른 **주 held-out 판**으로 지정한다. Mlada Boleslav, Asan, Spartanburg는 추가 외부검증 판. 기존 판의 지리나 물류 구조에 이미 반복 튜닝했다면 진정한 미사용 판이 아닐 수 있으므로 작업 이력 확인 후 미사용 네트워크 변형과 새로운 시드를 봉인한다. 실제 판 ID 및 이미 사용된 시드 목록은 not found. 본문은 사용자가 제공한 판 이름을 사용하며 실제 비공개 파일을 읽어 확인한 것은 아니다.

고정 예시: 개발 시드 1001–1030, 설정 선택 검증 시드 2001–2030, held-out 시드 3001–3030. 이미 사용된 숫자가 있으면 시드 전용 namespace를 새로 만들고 시험 전에 manifest에 기록한다. 30쌍은 초기 연구 규모 제안이며 통계적 충분성을 보장하지 않는다. 검정력은 사전 파일럿에서 얻은 짝 차이의 표준편차 \(s_\Delta\)와 최소 의미 차이 \(\delta\)를 사용하여 근사 \(n\approx[(z_{1-\alpha/2}+z_{1-\beta})s_\Delta/\delta]^2\)로 정하거나 목표 CI 반폭 \(w\)에 맞춰 \(n\approx(z_{1-\alpha/2}s_\Delta/w)^2\)를 사전 선택한다. \(z_q\)는 표준정규 분위수, \(\alpha\)는 오류수준, \(1-\beta\)는 목표 검정력이다. 작은 표본이면 t 임계값 사용. 근사는 표준 오차 공식에서 도출한 설계식이며 실제 필요한 n은 not found. NIST 짝 자료 평균·분산·t 검정: https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm .

난수: 같은 시드 문자열만 전달해도 두 정책이 이벤트 순서가 달라 난수 소비 순서가 달라질 수 있다. 외생 작지·공급·이동·서비스 충격은 (시드, 이벤트 유형, 물리적으로 동일한 객체/외생 사건 ID, 발생 번호)의 독립 서브스트림이나 사전 생성 외생 테이프로 맞춘다. 정책이 다른 경로를 선택하면 서로 다른 물리 사건이 생기는 것은 허용하지만 같은 외생 사건을 일관되게 재생한다. 모델 예측 시나리오, ALNS 탐색 RNG, 평가 RNG를 분리한다. CRN으로 차이 분산이 줄어드는 조건은 양의 공분산이며 보편적 보장은 아니다. Var(X−Y)=Var(X)+Var(Y)−2Cov(X,Y). Sloan, Unwin (1990), *EJOR* 48(2), 252–259, https://doi.org/10.1016/0377-2217(90)90378-O .

### 6.5 스트레스 시나리오

원 판의 외생 입력과 초기조건을 봉인한 후, 다음 요인을 사전등록한 별도 파생 케이스에서 변동한다. 아래 값은 제안 실험 설정이지 현장 수치가 아니다.

| 요인 | 제안 수준 | 무엇을 검증 |
|---|---|---|
| 공유 차량 | 원 차량수 M; floor(0.75M), floor(0.9M), ceil(1.1M) (최소 1대) | 희소 차량에서 투어 전역선택이 작동하는지 |
| 부품 결합 | 기존 BOM, 독립 소비 대조, 두 부족품 동시 발생, 다단계 중간품 | 조립 가능량과 하류 효과 |
| 수요·공급 오차 | 실제 공개 시나리오 그대로, 상관 유지한 충격 크기 0.5/1/1.5배, 결정적 대조 | 평균예측과 확률예측의 차이 |
| 이동·도크 | 원 분포, 특정 공유 도크의 대기 증가, 일부 공급 완료 지연 | 병목 전파와 예약 충돌 |
| 계획 시간 | 10/30/60분 타이머와 사건 기반; 2/6/12/24시간 lookahead | 틱 정확도·지평선 민감도 |
| 비용 구조 | 원 요율, 정지/지각의 상대 비중 변화는 별도 민감도 팔 | 성능이 한 비용 설정에만 의존하는지 |
| 종료 | 원 H, 미완료 지각 발생 보정, 공통 후속 규칙으로 연장한 별도 H | 종료 경계 악용·비용 전가 |

먼저 하나씩 변동 후 제한된 상호작용 케이스를 정한다. held-out 결과를 보고 스트레스 케이스를 고르지 않는다. 충격 배수는 원 분포의 편차/잔차에 적용하며 수요·공급·시간이 음수가 되지 않게 물리적으로 허용된 생성 절차를 미리 명시한다. 변화한 차량수는 같은 케이스 내 모든 팔에 동일하다. 실험상 일부 케이스가 실행 불가능해도 차량을 몰래 추가하지 않는다.

### 6.6 산출물 및 통계 판정

모든 팔에 저장할 항목: manifest(코드 커밋·판 hash·BOM/초기상태 hash·장부 버전·난수 설정·하드웨어·파라미터), 각 시드별 원 총비용 및 보정 총비용, 정지 비용/틱/원인, 닫힌 작지 지각 비용, 종료시 미청구 지각 비용, 정시율의 분자·분모, 열린/닫힌/기한 경과 작지 수와 잔량, 트럭 운행·대기·복귀·휴식, 재고·도크, 차량·재고·법규 위반, 실행시간 p50/p95/p99와 최대, timeout/fallback, 후보 수·선택 계획·예측 및 실제 비용. 결과 CSV는 최소 board, seed, arm, metric, value, unit, denominator, version 필드를 둔다. 구현 세부는 권고다.

기준 B0와 정책 B의 시드 s별 차이:

$$
D_s=C^{B}_{{\rm accrued},s}-C^{B0}_{{\rm accrued},s},\qquad
r_s=100(C^{B}_{{\rm accrued},s}-C^{B0}_{{\rm accrued},s})/C^{B0}_{{\rm accrued},s}.
$$

$$
d_s=100(OTIF^{B}_s-OTIF^{B0}_s)\quad[\text{percentage points}].
$$

보정 총비용이 양수인 짝에서만 상대 변화율 \(r_s\)을 산출한다. 0인 경우 절대차 및 상대변화 NA. 짝 단위 표본평균 \(\bar X=n^{-1}\sum_sX_s\), 표본표준편차 \(s_X=\sqrt{\sum_s(X_s-\bar X)^2/(n-1)}\), 95% 양측 t 구간 \(\bar X\pm t_{0.975,n-1}s_X/\sqrt n\). 짝 차이 독립/근사 정규 조건을 점검하고 심한 비대칭이면 사전 명시한 시드 단위 bootstrap 민감도도 표시한다. 총비용 비율의 평균과 전체 합의 비율은 다르므로 둘을 구분한다. 30초 틱들을 독립 표본인 것처럼 사용하지 않는다. 짝 통계 근거: https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm .

권고 판정 계약(예시, 사용자 공식 계약이 우선; 아래 값은 문헌 수치가 아님): B4 대비 B0를 주 비교로 고정. 상대 비용 비열등 한계 +1%, 정시율 비열등 한계 −0.5 percentage point, 각 양측 95% CI 사용, 새로운 법규·재고보존·이중 차량예약 위반 0, 신규 blocked work order 0, p99 의사결정 계산시간은 사전 합의된 예산 이하. 비용 우월성을 주장하려면 보정 총비용 차이 CI 상한 <0; OTIF 개선을 주장하려면 정시율 차이 CI 하한 >0. 개선은 최소 하나의 우월성과 나머지 비열등성 및 하드 조건 충족으로 판단한다. 비용과 OTIF의 공동 확증 또는 여러 팔에 대한 확증 주장을 하면 사전등록한 검정 순서/다중비교 보정을 적용한다. 다른 판별 통계를 숨기지 않는다.

- **명확한 반증:** 작은 완전탐색에서 보완재 제약 위반, 실제 미래 참조, 물리적으로 불가능한 배송·생산, 정지/지각 장부 단위 오류 또는 기본 보존 위반. 하드 조건이 하나라도 발생하면 채택 금지. B4의 held-out 보정 비용 차이 CI 하한이 +1%보다 높거나 정시율 차이 CI 상한이 −0.5pp 미만이면 각각 비용·정시율 비열등 가설에 반하는 근거. 원 계약에서 허용하지 않는 추가 비용·blocked order가 있으면 원 계약에 따라 실패 처리.
- **미입증:** CI가 0 또는 비열등 경계를 가로질러 우월/비열등을 충분히 확인하지 못하면 개선이라고 주장하지 않는다. 통계적 불확실성과 반증을 구분한다.
- **종료 장부 검증:** 원 장부에선 이기지만 보정 총비용·종료 미완료 작지·공통 후속 평가에서 지속적으로 나쁜 경우 배차 개선이 아니라 종료 경계로 인한 성과 착시인지 분석. 원 장부 우월만으로 채택하지 않는다.
- **H2 반증:** 동일 후보·계산예산에서 B4가 B3 대비 사전 정의된 실질적 우위를 보이지 않거나 held-out에서 명확한 손해를 보이면 확률 rollout의 비용 대비 가치가 미입증/반증된다. B2의 BOM 효과와 구분한다.
- **H3 반증:** 결합·전역 선택이 B2 또는 같은 투어 집합의 개별 탐욕 대조보다 차량/도크 공유로 비용을 악화시키는 것이 확증되거나 신규 충돌을 만든다.
- **H4 반증:** 같은 상태/후보에 대해 축약 평가가 전체 엔진으로 검증한 비용의 순서를 지나치게 잘못 예측. 예시 사전등록 기준으로 최소 100개의 미사용 결정 상태에서 최상위 후보 선택 regret의 95분위와 순위 일치율을 보고, 선택 regret가 기준안 대비 절감액의 허용 몫(예: 10%)을 초과하면 축약 단독 선택을 금지. 절감액이 0 이하인 분모는 NA로 두고 절대 비용단위 오차를 본다. p99 계산 예산 초과 시 fallback 및 사용자 체감/처리량이 기준 미달이면 채택하지 않는다.

실제 판에 대해 실험은 수행하지 않았고 효과 크기, 검정력 및 시간 예산 달성 여부는 not found.

## 7. 증거 수준과 미해결 쟁점

**확립된 부분.** IRP는 보충·경로를 공동 결정하고 PRP는 생산을 더한다. ARP는 여러 공급자의 부품을 조립 생산과 연계한다. 생산 BOM 보존식은 상호보완성을 표현하며, 주문 기반 비용은 개별 품목 비용과 동일하지 않다. 확률계획은 공개 정보에 따른 결정 시점을 구분한다. Exact MILP, Benders, SAA, rollout, ALNS, 분해 휴리스틱의 연구 적용 사례가 있다. https://doi.org/10.1287/trsc.2013.0472 ; https://doi.org/10.1016/j.cor.2014.01.011 ; https://doi.org/10.1287/ijoc.2018.0817 ; https://doi.org/10.1287/opre.1040.0146 ; https://doi.org/10.1287/opre.2015.1401 ; https://doi.org/10.1287/trsc.1120.0443

**흔한 방법이지만 보장이 없는 부분.** 롤링 호라이즌, 수량과 경로의 분해, ALNS, 가격근사는 계산량을 조절하는 선택지다. 긴 lookahead가 언제나 좋지 않고 예측·계산비의 trade-off가 있다(Coelho 등, 2014의 실험에서도 더 긴 rolling step의 개선이 나타나지 않았다). https://doi.org/10.1016/j.cor.2014.07.001 . Geiger의 adjustable SAA와 고정 경로 SAA, Renault의 LNS 등은 서로 다른 조건에서 효과를 보였을 뿐 알고리즘 보편 우위를 증명하지 않는다. https://link.springer.com/article/10.1007/s10100-024-00913-4 ; https://doi.org/10.1287/trsc.2022.0342 .

**미확립/검증 가설.** 반사실 축약 장부 점수가 실제 전역 배차를 충분히 개선하는가, 단기 전역 근사와 상류 전파가 어떤 판에서도 안정적인가, 정지와 납기 비용을 동시에 개선하는가, 제한 마스터가 결합 투어의 조합폭발을 통제할 수 있는가. 이 질문에 대한 동일 조건의 외부 논문 수치는 not found. RL/학습 기반 후보 필터를 더하는 것도 이후 가능하지만 고정 모델의 정답지와 정책 자체의 정보경계·비용 계산 검증이 먼저다. Wang 등 (2025)의 ML 가속은 특정 pricing 가속 연구이지 임의 학습 정책이 현장 최적이라는 증거가 아니다. https://doi.org/10.1016/j.tre.2025.104297 .

**연구 한계.** 여러 출판사 본문의 접근 제한으로 모든 표·부록·원 데이터·수식의 항별 확인을 완료하지 못했다. 저자 공개 원고와 공개 HTML에서 읽힌 수치만 기록하고, 데이터 접근 가능성과 사용 권한을 구분했다. 공개 자산의 라이선스 미확인은 재배포 허가가 없다는 단정도, 자유 사용 가능하다는 뜻도 아니다. TAKT 자체 실행·소스 감사·실측 교정은 수행하지 않았다. 이 보고서가 독립적으로 제안한 실험 시드, held-out Mikawa, 수치 임계값, 재계획 격자, 점수 및 종료 보정은 채택 확정사항이 아니다. 기존 사내 판정 계약과 충돌하면 사용자 규칙을 유지한다.

## 8. 최종 권고 → 지원 원전

| TAKT 권고 | 지원 원전 및 근거의 한계 |
|---|---|
| BOM 조립 가능량을 1차 제약, 상류 생산완료·하류 납기 전파를 상태에 포함 | Chitsaz 등 (2019/2020), ARP: https://doi.org/10.1287/ijoc.2018.0817 ; https://doi.org/10.1016/j.ejor.2019.10.007 ; Quetschlich 등 (2021), 다단계 BOM: https://doi.org/10.1016/j.ejor.2020.08.005 |
| 단품목 부족 점수 대신 주문/부품 결합 및 결합 투어 후보 | Lu, Song, Yao (2003), https://doi.org/10.1287/opre.51.2.292.12781 ; Lu, Song (2005), https://doi.org/10.1287/opre.1040.0146 |
| 현재 공개 정보에 기반한 이벤트형 롤링 호라이즌, 평균예측과 확률 rollout 비교 | Coelho 등 (2014), https://doi.org/10.1016/j.cor.2014.07.001 ; Bertazzi 등 (2013), https://doi.org/10.1016/j.trc.2011.06.003 ; Alarcon Ortega 등 (2024), https://doi.org/10.1016/j.cor.2023.106503 |
| 차량별 시간·적재·재고·도크 제약을 둔 투어 제한 마스터 및 ALNS 개선 | Adulyasak 등 (2014), https://doi.org/10.1287/trsc.1120.0443 ; Wang 등 (2025), https://doi.org/10.1016/j.tre.2025.104297 ; Bouvier 등 (2024), https://doi.org/10.1287/trsc.2022.0342 |
| 작지 종료 지각 장부를 보존하고 발생주의 미완료 보정 병기 | 사용자 명세에서 도출한 수식; 주문 기반 비용의 관련 근거 Lu, Song (2005), https://doi.org/10.1287/opre.1040.0146 ; 동일 TAKT 장부 외부 근거 not found |
| 적은 시나리오/소형 정확해는 Benders/SAA; 큰 문제는 분해·LNS·휴리스틱 | https://doi.org/10.1287/opre.2015.1401 ; https://doi.org/10.1016/j.omega.2020.102304 ; https://doi.org/10.1016/j.cor.2014.06.007 |
| 단일품목→다품목→조립→확률→대규모 공개 데이터 순서로 검사 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; https://chairelogistique.hec.ca/data/arp/ ; https://www.leandro-coelho.com/instances/stochastic-and-dynamic-inventory-routing/ ; https://zenodo.org/records/8177237 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl |
| 시드 짝·정보 누출 방지·held-out 판·비열등성과 우월성의 분리 판정 | NIST 짝 비교 https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; Sloan, Unwin (1990), CRN https://doi.org/10.1016/0377-2217(90)90378-O ; 시드 분할과 채택 기준 자체는 본 조사 제안 |
