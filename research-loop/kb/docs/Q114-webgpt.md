---
id: Q114-webgpt
question_id: Q114
domain: logistics
source: webgpt
title: 빈 차 재배치 — 머무름 · 차고 복귀 · 미리 옮기기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q114 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q114 연구보고서 — 자동차 인바운드 물류의 공차 머무름·허브 복귀·예측 재배치

조사 기준일: 2026-11-28. 일반 웹 검색을 통한 문헌 조사이며 Deep Research는 사용하지 않았다.

## 0. 요약 및 판정

**권고: 허브 강제 복귀를 무조건 예측 이동으로 바꾸기보다, 머무름(STAY)을 대조군으로 유지하고, 허브 및 허용된 상류 픽업 대기점을 포함한 조건부 재배치(REPOSITION)를 별도 레버로 시험한다.** 이미 확정된 운송 요청에 대한 기존 배차는 그대로 유지한다. 공차를 실제로 이동시키는 것은 미래 생산 손실 감소의 조건부 기대값이 이동 및 혼잡 기회비용을 초과할 때뿐이다. 이 권고는 아래 문헌을 TAKT에 적용한 연구 가설이지, 자동차 공장 실증으로 확정된 정책이 아니다.

1. **확립된 모델 구조:** 시간·공간상 차량 공급을 추적하고 대기, 적재 운송, 공차 운송을 함께 결정하는 확률적 차량 배분 모델이 오래전부터 존재한다. Powell (1986), Transportation Science 20(2), 117–129, https://doi.org/10.1287/trsc.20.2.117 ; Powell (1987), Transportation Research Part B, https://doi.org/10.1016/0191-2615(87)90005-1 .
2. **비교 실험의 결론은 목적함수에 의존한다.** Larsen, Madsen & Solomon (2004)은 지각을 우선할 경우 근거리 재배치가 유리하고 거리와 지각을 함께 고려할 경우 현 위치 대기가 견고하다는 결과를 보고했다. Transportation Science 38(4), 459–472, https://doi.org/10.1287/trsc.1030.0070 .
3. **공장 간 운송의 직접 관련 자료:** Huawei ICAPS 2021 DPDP 공개 자료에는 동적으로 생성되는 공장 간 운송 요청, 도크 용량, 차량 용량, 적재·하역 및 시간 제한이 있다. 실제 생산 BOM·라인 정지 장부는 제공되지 않는다. Hao et al. (2022), arXiv:2202.01256, https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition .
4. **생산과 운송의 연계에서 중요한 반례:** Ahn et al. (2026)은 반도체 OHT의 예측 공차 재배치가 픽업 대기와 배정 후 접근 시간을 감소시키지만 총 공차 이동과 총 이동거리를 증가시킬 수 있음을 보고했다. 생산 성과에서도 모든 대조군을 이기지 못했다. Systems 14(11), 1336, https://doi.org/10.3390/systems14111336 .
5. **미발견:** BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 각각의 실제 운행 로그를 이용하여 마지막 하차지 대기·매회 허브 강제 복귀·예측 재배치 세 정책만 바꾼 무작위 또는 짝지은 비교, 그리고 동일 실험에서 라인 정지비·수량 가중 지각비·OTIF·공차비를 모두 보고한 공개 연구: **not found**. 따라서 공장별 절감률이나 보편적인 재배치 임계값은 제시하지 않는다.

### 0.1 조사 방법과 근거 수준

검색 범위: dynamic pickup and delivery problem (DPDP/PDPTW), waiting strategy, drive-first/wait-first, idle vehicle relocation, vehicle allocation, deadheading, anticipatory dispatch, dwell point, automotive inbound logistics, manufacturing dock constraints, factory-to-factory benchmark, OHT repositioning. 오래된 기반 연구부터 2026년까지 검색했다. 논문 본문을 열 수 있을 때 본문과 표/그림의 텍스트를 확인했으며, 출판사 초록만 확보한 연구는 그 범위를 넘는 수치를 인용하지 않았다. 학술지 원문 및 저자·기관 원고, 대회 공식 데이터, 공식 통계 및 법령을 우선했다. 체계적 문헌고찰(PRISMA)이나 메타분석은 아니다.

| 근거 구분 | 판정 기준 |
|---|---|
| 확립 | 수학적으로 정의된 모델 구조, 보존 법칙, 출판된 공식 정의, 공개 벤치마크의 확인된 특성 |
| 조건부 실험 근거 | 논문이 특정 데이터·목적함수·가정에서 확인한 결과. 다른 공장에 그대로 적용되는 효과 크기가 아님 |
| 관행 | 특정 연구에서 일반적으로 쓰인다고 설명하거나 대조군으로 사용한 정책. 모든 자동차 공장에서 사용된다는 의미가 아님 |
| 미확인/가설 | 외부 근거의 직접 전이가 검증되지 않았거나 이번 조사에서 확인하지 못한 자료. not found 또는 TAKT 제안으로 명기 |

일부 Elsevier/INFORMS/MDPI 페이지의 직접 열기에서 403, 429 또는 캐시 오류가 발생했다. Mitrović-Minić & Laporte (2004)는 공개 복제 원문 텍스트, Bent & Van Hentenryck 및 Ichoua 등은 기관 PDF의 추출 본문, Huawei는 저자 arXiv 원문, Horváth 등은 기관 PDF 및 출판사 본문 검색 결과를 이용했다. PDF 페이지 이미지 요청은 캐시 오류로 확인하지 못했으므로 수치가 불명확한 그림은 읽어 추정하지 않았다. Larsen 및 Powell의 상세 실험표, 지정 자동차 공장의 운행 원자료, 일부 데이터의 독립 이용허가: not found. 검색 결과는 원 연구의 재실행을 의미하지 않는다.

## 1. (a) 운영 정의와 의사결정 시점

### 1.1 연구 대상

DPDP는 운송 요청이 운영 중 알려지는 상태에서 같은 운송물의 출발지와 목적지를 연결하는 순차적 정책 문제다. 용량, 선후 관계, 시간창, 기존 확정 경로를 고려한다. 장거리 만차 운송과 여러 요청을 묶는 차량 경로 문제는 서로 다른 특수형이다. Berbeglia, Cordeau & Laporte (2010), European Journal of Operational Research 202(1), 8–15, https://www.sciencedirect.com/science/article/pii/S0377221709002999 ; Hao et al. (2022), https://arxiv.org/abs/2202.01256 .

본 연구의 대상은 차량이 마지막 적재물을 인도한 뒤, 실행해야 할 확정 픽업·인도 작업이 없는 시점의 공차 위치 선택이다. 다음 픽업이 이미 확정된 공차 접근 이동, 적재 운송, 공용 허브에서의 실제 상차, 필수 정비·운전자 교대·공용 용기 회수는 별도로 분류한다. 빈 팔레트·랙 등 회수물이 있으면 장비상 공차 여부와 물류상 운송 임무 여부를 별도 플래그로 기록한다. 자동차 인바운드에서 회수용 적재용기 흐름과 입고 처리량을 명시한 연구: Baller et al. (2022), Transportation Research Part E 163, 102734, https://doi.org/10.1016/j.tre.2022.102734 .

| 팔 | 의사결정 규칙 (TAKT 실험 정의) | 통제할 사항 |
|---|---|---|
| A: RETURN | 현행 투어 종료 시 지정 허브로 강제 공차 복귀. 기존 기준판의 실제 규칙 그대로 | 도중 새 주문으로 방향전환 가능한지 현행 설정 기록 |
| B: STAY | 마지막 인도지 또는 바로 인접한 합법적 대기점에서 기다림. 알려진 작업이 배정될 때 출발 | 주차 위치와 도크를 점유하지 않는 조건 명시 |
| C: STATIC | 예측 없이 훈련 기간의 시간대별 평균 수요 또는 고정 상류 대기점 분포에 따라 재배치 | 같은 이동 제약과 실제 배차 유지 |
| D: PROACTIVE | 현재 재고·작지·생산 예정·예측 수요·차량 공급을 이용해 현 위치, 허브, 다른 대기점 중 선택 | 훈련된 예측만 사용, 새로운 요청 발생 시 재판정 |
| E: ORACLE | 미래 실제 외생 이벤트를 미리 아는 동일한 휴리스틱/가능하면 완전 최적화 | 진단 전용. 휴리스틱 ORACLE의 비용은 수학적 하한이 아님 |

A의 복귀는 투어가 끝날 때마다 반복하는 의무다. 하루 종료 시 기지에 돌아오는 종단 제약과는 구별한다. 허브에 들어갔다가 곧바로 상차하는 차량은 재배치가 아닌 실제 작업 이행으로 기록한다. STAY에서도 새로운 작업의 픽업 지점까지 공차 주행이 생긴다. 유사한 분류는 AGV 분야의 drop-off, central-zone, distributed positioning에서 발견된다. Vis (2006), European Journal of Operational Research 170(3), 677–709, https://doi.org/10.1016/j.ejor.2005.01.036 . 도로 물류에서의 비교는 Larsen et al. (2004), https://doi.org/10.1287/trsc.1030.0070 ; Bent & Van Hentenryck (2007), IJCAI, https://www.ijcai.org/Proceedings/07/Papers/293.pdf .

### 1.2 관측 가능한 상태와 금지할 정보

다음은 TAKT 구현 제안이다. 현재 틱 t, 차량 집합 V, 공장 및 허용 대기점 집합 N, 허브 h, 차량 v의 위치 i_v(t)를 정의한다. 한 틱은 30초이며 Leipzig 판의 내부 설정은 24,780틱(약 8.6일)이다. 사용자 제공 조건 및 프로젝트 브리프 00-PROJECT-BRIEF.md, 5–16행에 근거한다(내부 문서 공개 URL: not found).

| 현재 시점에 사용 가능 | 상태/단위 | 주의 |
|---|---|---|
| 공개된 운송 요청 r | 출발지 p_r, 인도지 d_r, 공개 틱 a_r, 인도 기한 b_r, 수량 q_r, 적재 규격 | a_r ≤ t 인 요청만 확정 요청 |
| 차량 상태 | 위치/도로 구간, 잔여 이동·서비스 시간(틱), 적재량, 차종, 현재 경로, 가용 틱, 교대·휴식 상태 | 이동 중 차량을 목적지에 즉시 생성하지 않음 |
| 공장 상태 | 품목별 재고 I_{i,m}, 예약·운송 중 수량, BOM, 공개된 생산 일정, 현재 진행률, 도크 대기열과 주차 용량 | 아직 생산되지 않은 재고를 선적 확정하지 않음 |
| 이동 정보 | 관측 거리 d_ij(km), 조건부 예상 이동시간 τ_ij(틱), 통행료, 합법 주차 지점 | 실제 미래 교통 실현값 금지 |
| 과거 자료·공개 예고 | 시간대별 픽업 빈도, 주문·공급 일정, ETA의 조건부 분포 | 학습/검증 분리. 시드의 미래 이벤트 배열 직접 조회 금지 |

관측 정보 집합을 $\mathcal F_t$라고 한다. 정책 $\pi$는 $a_t=\pi(S_t,\mathcal F_t)$로 정의하고, 미래 실제 사건 $\xi_{t+1:T}$는 직접 입력하지 않는다. 순차 상태 및 요청의 실시간 공개에 대한 원문 근거: Hao et al. (2022), §2, https://arxiv.org/abs/2202.01256 ; Bent & Van Hentenryck (2007), §3, https://www.ijcai.org/Proceedings/07/Papers/293.pdf ; Noguchi (2026), Future Transportation 6(3), 125, https://doi.org/10.3390/futuretransp6030125 .

실험 팔 간 차이를 격리하기 위해 같은 이벤트 순서를 사용한다. 한 틱에서 (1) 외생 사건 공개, (2) 이동·하역·생산 완료와 재고 반영, (3) 기존 확정 요청의 동일 배차, (4) 잔여 차량 재배치, (5) 이동/대기 상태 확정, (6) 장부 계상 순서를 제안한다. 실제 엔진에 이미 정해진 동시 이벤트 순서가 있다면 기준판과 동일한 규칙을 우선하며, 이 순서를 새로 변경하지 않는다. 근거가 되는 시간·공간 내 차량 가용성 및 epoch event order: https://doi.org/10.3390/futuretransp6030125 .

## 2. (b) 표준적 방법 및 수식

아래 수식은 원문 모델을 TAKT의 틱·비용 단위로 재표현하거나 새로 제안한 것이다. 수식마다 출처와 적용 범위를 표시한다.

### 2.1 대기 시간 배분: drive-first, wait-first, dynamic waiting

Mitrović-Minić & Laporte (2004), Transportation Research Part B 38(7), 635–655, §4–6, https://doi.org/10.1016/j.trb.2003.09.002 ; 원문 열람본 https://www.academia.edu/114410854/Waiting_strategies_for_the_dynamic_pickup_and_delivery_problem_with_time_windows .

이미 계획된 방문 순서 $j=1,\ldots,L$에서 서비스가 가능한 시작 시간창을 $[e_j,l_j]$ (틱), 서비스 시간 $s_j$ (틱), 이전 위치에서의 이동 시간 $\tau_{j-1,j}$ (틱), 차량의 초기 가용 시간 $t$로 정의한다. 원문은 방문지 마감이 서비스 완료 시점인 표기를 사용하므로 여기서는 서비스 시작 마감으로 환산하여 기술한다.

$$E_1=\max(e_1,t+\tau_{0,1}),\qquad E_j=\max(e_j,E_{j-1}+s_{j-1}+\tau_{j-1,j}).$$

$$L_L=l_L,\qquad L_j=\min(l_j,L_{j+1}-s_j-\tau_{j,j+1}).$$

$E_j$는 가장 이른 시작, $L_j$는 가장 늦은 시작, $L_j-E_j$는 여유 시간(틱)이다. 모든 방문에서 $E_j\le L_j$이어야 한다. 일정상 다음 방문을 늦추더라도 확정된 후속 서비스가 불가능해지지 않도록 한다. 고정 이동시간 단순식으로, 시간 의존 주행·도크 대기·운전 휴식이 있으면 해당 자원 제약을 별도로 검사한다.

- DF: 가능한 즉시 다음 확정 방문지로 출발.
- WF: 다음 방문 및 후속 시간창이 허용하는 범위까지 현 위치에서 출발 지연.
- DW: 가까운 서비스 구역 내에서는 신속히 이동하고 구역 사이에서 대기.
- ADW: 구역 간에 전체 경로의 대기 여유를 분산.

이 연구는 배차가 이미 있는 경로의 시간 여유를 다룬다. DF는 매 투어마다 허브로 귀환하는 정책과 동일하지 않고 WF는 운송 작업이 없는 공차의 STAY와 동일하지 않다. Branke, Middendorf, Noeth & Dessouky (2005), Transportation Science 39(3), 298–312는 한 건의 추가 요청을 기존 경로에 편입할 확률을 최대화하는 대기 위치를 연구했다. https://doi.org/10.1287/trsc.1040.0095 . 두 문헌은 대기 위치가 미래 경로 수정 가능성에 영향을 준다는 근거이지, 우리 생산 비용의 효과 크기를 보장하지 않는다.

### 2.2 기대 접근 시간 최소화: 대기점/수요 분포

기존 AGV dwell-point 최적화의 핵심을 도로 운송에 맞춰 단순화한 모형이다. Egbelu (1993), European Journal of Operational Research, “Positioning of automated guided vehicles in a loop layout to improve response time”, https://www.sciencedirect.com/science/article/pii/037722179390258O ; Vis (2006), https://doi.org/10.1016/j.ejor.2005.01.036 ; Larsen et al. (2004), https://doi.org/10.1287/trsc.1030.0070 .

한 대가 즉시 이동할 수 있고 다음 요청의 출발지 분포가 $p_k(t)$ ($\sum_kp_k=1$)이며, 재배치가 다음 요청 전에 완료된다는 제한 가정에서는 다음을 계산할 수 있다.

$$j^*=\arg\min_{j\in N_{\rm park}}\left[c^{empty}_{ij}+\beta\sum_{k\in N}p_k(t)\tau_{jk}\right].$$

$i$는 현재 위치, $j$는 허용 대기점, $k$는 다음 픽업 장소, $c^{empty}_{ij}$는 공차 이동의 증분 비용(비용 단위), $\tau_{jk}$는 예상 접근 시간(틱), $\beta$는 시간당 서비스 가치(비용 단위/틱)다. $j=i$의 이동비는 0이며 STAY도 항상 비교한다. 식은 제안한 단순한 비용 가중 모델이며 원문 식을 그대로 인용한 것이 아니다. $\beta$의 자동차별 수치: not found. 다음 요청이 재배치 도중 발생하거나 대기 차량이 여러 대이면 단순식만으로는 충분하지 않다.

요청 시각 $\theta$까지 재배치 이동 중일 수 있는 상황에서는 $X_v^j(\theta)$를 차량 실제 위치, $\tau(X,k)$를 그 시점 위치에서 픽업지까지 가능한 이동시간으로 바꾸어 시나리오별 비용을 계산한다. 방향전환 금지 구간에 들어간 경우에는 남은 주행 시간도 포함한다. 동일 수요처로 공차를 몰아 보내지 않도록 복수 차량에 대해서는 아래 배분 모델을 사용한다.

### 2.3 시간 확장 네트워크: fleet allocation / min-cost flow

Powell (1986), Transportation Science 20(2), 117–129, https://doi.org/10.1287/trsc.20.2.117 ; Powell (1987), Transportation Research Part B, https://doi.org/10.1016/0191-2615(87)90005-1 ; Powell (1996), Transportation Science 30(3), 195–219, https://doi.org/10.1287/trsc.30.3.195 ; Noguchi (2026), Future Transportation 6(3), 125, https://doi.org/10.3390/futuretransp6030125 .

아래는 위 차량 배분 계열의 결정론적 rolling-horizon 근사식을 간략화한 것이다. 한 차량이 한 번의 만차 요청에 대응하는 집계 모델을 기본으로 한다. 실제 다품목 투어의 복잡한 적재 경로를 대체하지 않으며, 가용 공차의 위치 배분에 사용한다.

$A_{i,t}$: 틱 t의 결정 시점에 위치 i에서 가용인 차량 수(대), $x_{ij,t}$: i→j 공차 출발 대수, $y_{ij,t}$: i→j 확정 적재 출발 대수, $w_{i,t}$: i에서 대기하는 차량 대수, $b_{ij,t}$: 남은 요청 수(차량 한 대 단위), $l^{E}_{ij},l^{L}_{ij}$: 각각 공차/적재 차량의 가용 복귀까지 걸리는 양의 정수 틱, $a_{i,t}$: 모형 시작 이전에 출발하여 해당 시각에 가용해지는 차량 수(대).

$$w_{i,t}+\sum_{j\ne i}x_{ij,t}+\sum_j y_{ij,t}=A_{i,t},\qquad 0\le y_{ij,t}\le b_{ij,t}.$$

$$A_{i,t+1}=w_{i,t}+a_{i,t+1}+\sum_{j\ne i}x_{ji,t+1-l^E_{ji}}+\sum_j y_{ji,t+1-l^L_{ji}}.$$

음수 시점의 출발 변수는 0으로 처리하고 초기 운행 중 차량은 $a$에만 반영한다. 합산된 차량이 물리적으로 이동 중·서비스 중인지 포함해서 차량 수 보존을 확인한다. 도크 상차를 기다리는 동안에도 차량은 가용 집계에 중복 포함되지 않는다. 차량/운전자 속성이 중요하면 클래스별 상태를 따로 구성한다.

$$\min \sum_{t,i,j}(c^E_{ij,t}x_{ij,t}+c^L_{ij,t}y_{ij,t})+\sum_{t,i}c^W_{i,t}w_{i,t}+\sum_{t,r}p_{r,t}u_{r,t}+\Phi(S_{t+K}).$$

$c^E,c^L$은 이동과 서비스의 증분 비용(비용 단위/차량), $c^W$는 한 틱 대기 비용(비용 단위/차량), $u_{r,t}$는 미충족 또는 지각 상태의 요청 수, $p_{r,t}$는 그 한 틱 비용, $\Phi$는 구간 말 미래 비용 근사, $K$는 예측 구간(틱)이다. 수요 예측은 시나리오별로 달라질 수 있다. 알려진 주문을 취소하는 동작은 허용하지 않으며, 추정된 미래 주문과 실제 주문을 구분한다.

실제 생산 의존성은 단순한 요청별 벌점으로 정확히 표현되지 않을 수 있으므로 이 식은 후보 생성/공차 공급 계산용으로 먼저 적용한다. 허브는 노드 하나일 뿐 특별히 돌아가야 한다고 수식에 강제하지 않는다. 주차 상한, 차량 호환성, 운전자 근무, 도크 처리 가능성은 추가 제약이다. 매 시점 계획을 풀되 현재 행동만 시행하고 다시 관측한다.

### 2.4 예측 구간의 수요·공급 균형 (경량 구현)

Ahn et al. (2026), Systems 14(11), 1336, §4, https://doi.org/10.3390/systems14111336 은 실현 생산 상태와 예정 일정의 공간 수요 신호로 여유 차량을 재분배하고 실제 요청의 배차는 별도 기존 알고리즘에 맡긴다. 도로 차량을 위한 다음 설계는 해당 원리를 적용한 자체 근사식이다.

$$\widehat D_j(t,K)=\sum_{r:\,p_r=j}w_r\,P(a_r\in[t,t+K]\mid\mathcal F_t),$$

여기서 $r$은 미래 가능한 요청, $w_r$은 차량 필요량 환산치(대/요청)이며 이미 확정 배정된 요청은 제외한다. 계획 출고량이나 시간대별 과거 실적을 사용해 확률/기대 건수를 구한다. 실제로 요청이 생성되기 전이면 확정 업무로 취급하지 않는다. $j$별 도착 가능한 여유 차량 수 $\widehat A_j$는 현재 가용, 도착 예정, 기존 작업 및 운전자의 가용 상태를 고려해 산출한다.

$$g_j=\max(0,\widehat D_j-\widehat A_j).$$

$g_j$는 예측 구간의 차량 부족 대수 근사치다. 원칙적으로 여유 위치에서 부족 위치로 이동하고, 같은 곳으로 보내는 대수를 공동 배분한다.

$$\min_z\sum_{v,j}c^{move}_{vj}z_{vj}+\sum_j \rho_j\left[g_j-\sum_v z_{vj}\right]_+,\quad \sum_j z_{vj}\le1,\quad z_{vj}\in\{0,1\}.$$

$z_{vj}=1$은 현재 가용 차량 v를 j로 재배치, $\rho_j$는 부족 차량 1대의 기대 비용(비용 단위/대), $[x]_+=\max(0,x)$이다. $z$를 0으로 두면 STAY가 된다. 남는 차량을 제공하는 출발지에도 미래 부족이 생기는지 검사하고, 중복 이동 금지, 출발지 여유 대수, 도착 가능한 대기점 용량 및 $K$ 안의 이동 가능성을 제약에 추가한다. 이동에 따른 생산 효과가 실제 재고 제약과 맞지 않으면 다음 절의 반사실 방식으로 후보를 기각한다.

실증 $\rho_j$, 예측 시간 K, 공간 집계 크기, 공차 회송 임계값의 자동차 공장별 보편 값: not found. 훈련판에서만 선정한다. 운영 시점에 배차 정책의 새 파라미터를 임의로 정하지 않는다.

### 2.5 확률적 시나리오 / sample-average / rollout

Bent & Van Hentenryck (2007), Proceedings of the 20th IJCAI, 1816–1821, https://www.ijcai.org/Proceedings/07/Papers/293.pdf ; Ghiani, Manni, Quaranta & Triki (2009), Transportation Research Part E 45(1), 96–106, https://doi.org/10.1016/j.tre.2008.08.003 ; Ichoua, Gendreau & Potvin (2006), Transportation Science 40(2), 211–225, https://doi.org/10.1287/trsc.1050.0114 ; 저자 PDF https://www-labs.iro.umontreal.ca/~potvin/soumia3_ts.pdf .

예측으로 생성한 요청을 시나리오 계획에 넣되 실제 확정 요청과 구분한다. 논문들의 목적함수는 다르지만 공통적인 발상은 미래의 가능성에 따라 현재 행동을 정하는 것이다. TAKT에 적용할 때는 후보 행동 집합 $\mathcal A_t$를 STAY, RETURN, 허용된 REPOSITION으로 두고 같은 상태에서 각각의 후속 경로를 기존 배차로 실행한다.

$$\widehat Q_K(S_t,a)=\frac{1}{M}\sum_{m=1}^{M}\left[C_{t:t+K}(S_t,a,\xi^{(m)};\pi_0)+\widehat V(S_{t+K}^{(m)})\right].$$

$$a^*=\arg\min_{a\in\mathcal A_t}\widehat Q_K(S_t,a).$$

$M$: 조건부 미래 표본 수, $\xi^{(m)}$: 미래 공개/생산/이동 사건의 m번째 표본, $\pi_0$: 이후에 공통 적용하는 기존 배차 정책, $C$: 구간의 동일 장부에 따른 비용, $\widehat V$: 구간 말 잔여 비용. 상태 복제 기능이 있다면 후보별 비교를 시행할 수 있다. 후보간 동일한 조건부 표본을 공유하되 실제 평가의 숨은 미래 시드를 읽어서는 안 된다. 시나리오 계획 안에서 가상의 주문에 접근할 수 있지만 실재하지 않는 부품을 픽업하거나 배송 완료 처리해서는 안 된다.

정책 효과의 기대 이득을 다음과 같이 해석한다.

$$G(a)=\widehat Q_K(S_t,\mathrm{STAY})-\widehat Q_K(S_t,a).$$

$G(a)>0$이면 추정된 비용 이득이 양수다. 평가 오차를 고려한 임계값 $\delta$를 둔다면 $G(a)>\delta$일 때에만 이동한다. $\delta$는 추가 위험/추정오차에 대한 여유(비용 단위)로서 동일 이동 비용을 두 번 더하지 않는다. $\delta=0$을 최초 무보정 기준으로 둘 수 있고 이후 훈련 실험에서 검증한다. 이동 중 재배정, 휴식, 도크 대기는 동일 후속 정책으로 처리한다.

### 2.6 MDP/ADP와 차량 희소성 가격

유한 구간 비용 최소화 형태의 Bellman 식:

$$V_t(S_t)=\min_{a\in\mathcal A(S_t)}\{c_t(S_t,a)+\mathbb E[V_{t+1}(S_{t+1})\mid S_t,a]\},\qquad V_T(S)=\Phi(S).$$

$S$는 생산·재고·운송 상태, $c_t$는 이번 틱 증분 장부, $\Phi$는 종단 가치 또는 비용. 차량 한 대를 지역 j에 추가할 때의 한계 미래 절감 비용을 $\lambda_{j,t}=\widehat V_t(S)-\widehat V_t(S+e_j)$로 정의하면, 비용 최소화 관점에서 차를 i에서 j로 옮기는 대략적인 판단은 다음과 같다.

$$\lambda_{j,t+\tau_{ij}}-\lambda_{i,t}>c^{move}_{ij,t}.$$

$e_j$는 j에 가용 차량 한 대를 더하는 상태 변화, $\lambda$는 비용 단위/대, $c^{move}$는 그 이동에 귀속되는 비용 단위다. 출발지 차량의 기회비용 및 목적지 도착 시간을 반영한다. 이 식은 단순한 한계가치 휴리스틱이며 상태 보존과 다른 차량에 대한 간섭, 시간 가치, 도크 병목을 생략한 근사이다. Powell (1987), https://doi.org/10.1016/0191-2615(87)90005-1 ; Powell (1996), https://doi.org/10.1287/trsc.30.3.195 ; Simão, Day, George, Gifford, Nienow & Powell (2009), Transportation Science 43(2), 178–197, https://doi.org/10.1287/trsc.1080.0238 .

장거리 실제 운송사의 세밀한 운전자 상태를 모사한 ADP 연구는 정책 분석의 실용성을 뒷받침하지만 새 공차 규칙의 인과 효과를 분리하지 않는다. Simão et al. (2010), Interfaces 40(5), 342–352, https://doi.org/10.1287/inte.1100.0510 .

### 2.7 우리 생산 장부를 그대로 사용하는 이유

부품 i의 재고만 충분해져도 같은 작업에 필요한 다른 품목이 부족하면 조립은 시작되지 않는다. 이는 본 프로젝트의 생산 규칙이며, 외부 자동차 공장에 동일하다고 주장하지 않는다. BOM 수량 $b_{om}$, 가용 재고 $I_{pm}(t)$, 해당 작업의 배치 수 $n_o$, 라인 가용 여부 $F_p(t)$를 정의하면 다음은 그 규칙의 단순 표시다.

$$\mathrm{CanStart}_{po}(t)=\mathbf1\{F_p(t)=1,\ \forall m:I_{pm}(t)\ge n_ob_{om}\}.$$

$\mathbf1$은 조건이 참일 때 1인 지시 함수다. 실제 장부가 여러 배치를 어떻게 선택하는지는 현재 엔진과 동일하게 유지한다. 작업 하나의 지각비를 줄이는 효과와 라인 정지비를 줄이는 효과를 별도 추정하여 이중 계산하지 말고 두 장부 항목의 실제 변화를 기록한다. 공장 도크·재고 제약의 외부 근거: Baller et al. (2022), https://doi.org/10.1016/j.tre.2022.102734 ; Horváth, Kis & Györgyi (2025), https://doi.org/10.1016/j.multra.2025.100194 .

## 3. (c) 보고된 수치, 비교 가능성, 전이 한계

### 3.1 문헌의 직접 수치 및 비교 결과

아래 수치는 각각의 목적함수·분모로만 해석해야 한다. 비용 절감, 주문 미처리 감소, 차량 수 감소, 이동거리 감소를 하나의 평균 효과로 합치지 않았다.

| 연구/원문 위치 | 조건과 비교 | 발표 결과 | 우리 경우에 전이되는 것 / 전이되지 않는 것 |
|---|---|---|---|
| Mitrović-Minić & Laporte (2004), TR-B 38(7), 635–655, §6 표 1–2, https://doi.org/10.1016/j.trb.2003.09.002 ; https://www.academia.edu/114410854/Waiting_strategies_for_the_dynamic_pickup_and_delivery_problem_with_time_windows | 실제 택배 특성을 본뜬 100–1,000요청, 무허브 실험 포함, DF/WF/DW/ADW | 표 1의 WF는 거리 0.41% 증가~9.19% 감소, 차량 수 최대 17.06% 증가. ADW는 거리 1.98–7.17% 감소. 표 2 ADW 거리 1.20–7.11% 감소 | 대기 위치와 차량 필요량 사이 상충. 적재용량 비구속·차량 추가 가능 조건이므로 29대 고정 공장에 수치 전이 금지 |
| Larsen, Madsen & Solomon (2004), Transportation Science 38(4), 459–472, https://doi.org/10.1287/trsc.1030.0070 | 단일 차량 동적 TSPTW, 무작위 및 실제 사례, 마지막 위치 대기와 재배치 변형 | 지각만 우선하면 가까운 재배치가 대체로 유리; 거리·지각을 함께 고려하면 기본 대기 정책이 주로 우세. 정확한 개선율: not found | 현 위치 대기를 강한 대조군으로 두어야 한다. 다차량 BOM/도크는 추가 검증 |
| Branke et al. (2005), Transportation Science 39(3), 298–312, https://doi.org/10.1287/trsc.1040.0095 | 이미 운행 중인 경로에 추가 요청 한 건 편입 | 적절한 대기 전략이 요청 편입 확률 개선, 평균 우회 감소. 정확한 개선율: not found | 경로 여유 유지의 의미. 다수 동시 운송 및 라인 정지에 수치 전이 불가 |
| Bent & Van Hentenryck (2007), IJCAI, 그림 7–8, https://www.ijcai.org/Proceedings/07/Papers/293.pdf | Solomon 계열 동적 VRPTW, 각 인스턴스 50회. 예: class 5 rc104-4, DOD 89.7% | regret 기반 원 알고리즘 R의 평균 미처리 33.9건, 대기 RW 11.4건, 재배치 RR 7.44건. rc104-5, DOD 87.0%에서는 각각 28.3, 7.74, 3.66건 | 동적 요청이 많은 경우의 서비스 가능성 개선. 원 연구는 미처리 요청 최소화이고 공차 이동비를 주요 비용으로 최적화하지 않음 |
| Ichoua, Gendreau & Potvin (2006), Transportation Science 40(2), 211–225, §6.3.2, https://www-labs.iro.umontreal.ca/~potvin/soumia3_ts.pdf ; https://doi.org/10.1287/trsc.1050.0114 | 5시간 집화, 4/6대, 시나리오 1 평균 27건/시간, 시나리오 2 평균 36건/시간. 가상 고객 기반 예측 vs 기존 | 시나리오 2의 4대에서 10회 평균 미처리 고객 9.0% 감소, 이동시간+지각시간 합 4.2% 감소. 두 지표가 모두 개선된 일부 실행에서 각각 3.4–29.0%, 2.0–16.0% 감소 | 미래 수요가 있을 곳을 예상하는 방식. 물품은 중앙 시설로 수거하는 맥락이며 생산 연쇄비용이 아님 |
| Ghiani et al. (2009), TR-E 45(1), 96–106, https://doi.org/10.1016/j.tre.2008.08.003 | 몬테카를로 기반 단기 예측을 이용한 택배의 통합 배차·경로·대기·재배치 | 저자 초록에서 반응형보다 우수 보고. 이번에 확인한 출판사 공개 초록만으로 재배치 단독 개선 수치: not found | 복합 정책 성능을 재배치만의 효과로 해석할 수 없음 |
| Horváth, Kis & Györgyi (2025), Multimodal Transportation 4, 100194, §5.3.2 표 3, https://doi.org/10.1016/j.multra.2025.100194 ; https://real.mtak.hu/223167/1/03_horvath2025cost_offprint.pdf | Huawei DPDP, 64개 사례, 도크/LIFO 제약. 대기 및 유휴 차량 벌점 추가 | idle 차량 벌점 0/5/10에서 전체 평균 점수 1,597,918.2 / 2,495,689.4 / 2,501,234.0 (낮을수록 좋음). 50대 이하 그룹 다수는 개선되지만 100대 대규모 그룹은 악화. 전체 CFA의 종래 방법 대비 평균 개선은 50% 초과로 보고됨 | 놀고 있는 차량 자체에 벌점을 부여하는 것은 위험. 도크 대기와 미래 활용성을 함께 보아야 함. 벌점 5/10의 단위를 우리 비용으로 이식 금지 |
| Ahn, Bae, Ahn, Yu, Park & Kim (2026), Systems 14(11), 1336, §5 및 그림 9–10, https://www.mdpi.com/2079-8954/14/11/1336 ; https://doi.org/10.3390/systems14111336 | 24시간 반도체 생산 모사, 120대 OHT, 20개 공통 시드. HUNGARIAN 배차 동일, SEVD는 사전 공간 재배치 추가 | 배정 후 접근 96.82→71.23초(-26.4%); 원천 대기 p90 428.74→399.34초(-6.9%). 총 공차 이동 +17.8%, 총 거리 +6.8%. 생산 makespan attainment 차이는 유의하지 않음 | 생산 연계 운송의 가장 유용한 상충관계 검증 사례. 고정 철도·단거리·OHT 차량과 도로 트럭 운전 조건은 다름 |
| Noguchi (2026), Future Transportation 6(3), 125, https://doi.org/10.3390/futuretransp6030125 ; https://www.mdpi.com/2673-7590/6/3/125 | 장거리 도로화물 모형, lead time·픽업 시간창·매칭 불확실성, NR·myopic·static·price-guided RH | 정적 균형보다 비용/서비스 절충 개선 보고, 모든 지표에 일률 우세하지 않음. 이번 열람에서 상세 수치표의 정확한 수치: not found | 시간·공간 희소성, 선행 이동의 기회비용 구조. 공장 생산과 직접 연결되지 않음 |
| Baller, Fontaine, Minner & Lai (2022), TR-E 163, 102734, https://doi.org/10.1016/j.tre.2022.102734 | 독일 자동차 공장 570 공급업체, 3,927 SKU, 운송수단·우유수거식(milk-run)·수량·입고·재고를 함께 최적화 | 기존 계획 도구 대비 총비용 33.86%, CO2 74.66% 감소 보고 | 자동차 인바운드의 제약 및 평가 범위 근거. 공차 위치 레버의 절감률은 아님 |

Bent의 DOD(degree of dynamism)는 해당 연구의 동적 요청 비율 정의를 따르는 수치다. 예시에서 미처리 건수는 반복 평균이므로 분수로 나타난다. 원 연구는 사후 모든 정보를 알면 서비스가 가능하도록 만든 사례다. OHT 논문의 접근 시간 개선에 대한 짝지은 95% 신뢰구간은 감소량 16.25–35.04초, 원천 대기 p90은 14.89–39.31초이며, 각각 20개 짝 중 19개에서 개선되었다. 생산성과 운송을 동일시하지 않는 것이 핵심이다. 출처: Bent & Van Hentenryck (2007), 그림 8, https://www.ijcai.org/Proceedings/07/Papers/293.pdf ; Ahn et al. (2026), 그림 9, https://www.mdpi.com/2079-8954/14/11/1336 .

### 3.2 산업 실무와 거시 통계

Eurostat의 2024년 도로화물 여행 특성 공식 집계는 EU 공차 주행거리 비중 21.6%, 국내 운송 25.8%, 국제 운송 12.6%를 보고했다. 분모는 집계된 전체 차량 주행거리(vehicle-km)이다. 17개 EU 국가에서는 전체 도로화물 공차 비중이 15–30%였다고 보고한다. 자료: Eurostat, Road freight transport by journey characteristics, https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf ; 공식 데이터 접근 https://ec.europa.eu/eurostat/web/transport/information-data/road-transport .

이 수치는 실제 공차의 존재를 보여주는 관측 통계다. 허브 강제 복귀만의 거리 비중, 자동차 인바운드의 공차 시간 비중, 개별 OEM 개선 가능 비중이 아니다. 여러 표본 범위와 분모가 다를 수 있으므로 이 공식 보고서의 2024년 값만 사용하며 최신 다른 집계와 혼합하지 않는다. Leipzig 빈 복귀 차량-시간 비중과 직접 비교하지 않는다.

자동차 인바운드는 직행·지역 집하·밀크런을 혼합하는 전술적 네트워크 연구가 존재한다. Meyer & Amberg (2018), Transportation Research Part E, “Transport concept selection considering supplier milk runs – An integrated model and a case study from the automotive industry”, https://doi.org/10.1016/j.tre.2017.07.004 . 이는 여러 운송 개념을 선택하는 근거로, 모든 투어 후 공차 복귀가 표준이라고 말하는 근거는 아니다.

### 3.3 전이 조건: 무엇을 측정해야 하는가

다음 표의 조건은 문헌 결과를 우리 시스템에서 확인하기 위한 가설/진단 변수다. 숫자 범위를 강제하지 않는다.

| 조건 | STAY/RETURN/PROACTIVE 비교에서 예상되는 역할 | 확인할 값 | 근거 |
|---|---|---|---|
| 출발지-도착지 불균형 | 하류에서 차량이 쌓이고 상류에 부족하면 조건부 복귀 또는 재배치의 가치가 높아질 수 있음 | 품목 운송이 아닌 차량 도착·출발 흐름 차이, 시간대별 유휴 분포 | https://doi.org/10.1287/trsc.20.2.117 ; https://doi.org/10.3390/futuretransp6030125 |
| 픽업 기한과 이동시간 | 여유 시간보다 차량 접근이 오래 걸리면 선행 배치의 가치가 달라짐 | 요청 공개→필요 완료까지의 시간창, 이동/도크/서비스 시간 | https://doi.org/10.1287/trsc.1030.0070 ; https://doi.org/10.3390/futuretransp6030125 |
| 높은 동적 수요 | 동적 비율 자체보다 도착 시점의 분산·긴급성·정보 정확도를 구분해야 함 | 동적 요청 비율, 시간창 분포, 시간대별 도착 패턴 | van Lon et al. (2016), EJOR 253, 614–624, https://doi.org/10.1016/j.ejor.2016.03.021 |
| 부족 차량과 혼잡 | 여유 차량 수를 늘리는 것과 도크 접근 혼잡을 늘리는 것은 다른 효과 | 가용 공차 0인 틱 비중, 도크 대기 p50/p90, 대기장 포화 | https://doi.org/10.1016/j.multra.2025.100194 |
| 생산 공급 의존성 | 빠른 픽업이 병목 부품의 조립 정지 해소로 이어져야 경제 가치 발생 | BOM 부족의 동시성, 작업 개시, 실제 라인 정지 비용 | https://doi.org/10.1016/j.tre.2022.102734 ; https://doi.org/10.3390/systems14111336 |
| 의무 복귀 | 정비·운전자 교대·허브 출고·장비 호환성이 있으면 현 위치 대기가 불가능하거나 비경제적 | 의무 복귀 원인, 휴식 가능 위치, 허브 작업 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://doi.org/10.1016/j.tre.2022.102734 |

도로 운전과 휴식은 별도 제한이다. EU Regulation (EC) No 561/2006의 통합본 Art. 4, 6–8에 운전시간과 휴식 조건이 규정돼 있다. 일반 규정의 4.5시간 운전 후 45분 휴식, 일일 9시간(조건부 10시간), 일반 일일 휴식 11시간을 30초 틱으로 표현하면 각각 540, 90, 1,080(1,200), 1,320틱이다. 단순한 픽업 대기 시간이 자동으로 법정 휴식이 되는 것은 아니다. 예외, 주간·격주 제한, 차량 적용 대상 및 국가별 법령은 엔진에서 따로 검증한다. 미국·한국·일본 판에 EU 규칙을 그대로 강제할 근거: not found. 공식 법령: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

## 4. (d) 공개 데이터·벤치마크·오픈소스

### 4.1 우선순위 및 이용 조건

| 자료 | 데이터 또는 기능 | 접근/이용 조건 | 사용 목적 및 한계 |
|---|---|---|---|
| Huawei ICAPS 2021 DPDP | 실물 공장 간 운송의 마스킹된 데이터와 동적 시뮬레이터, 주문·차량·거리/시간 행렬·공장 도크. 공개 64 사례는 50–4,000 주문, 5–100 차량 | 공식 코드 README는 MIT 명시. 원자료와 파생 데이터의 독립 상업 이용 허가/별도 데이터 라이선스: not found. 재배포 전에 확인. https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1016/j.multra.2025.100194 | 1순위. 실제 공장 간 요청, 도크 병목에서 차량 위치/대기 정책 재시험. 생산 BOM·공장 정지 비용 없음 |
| van Lon et al. (2016) EJOR 연구 재현 코드 | 동적 PDPTW의 dynamism/urgency 실험 및 생성기 연결, 실험 결과 | Apache-2.0 코드. https://github.com/rinde/vanLon16-EJOR-code ; https://doi.org/10.1016/j.ejor.2016.03.021 . 원 논문의 기관판은 CC BY-NC-ND 4.0 표시 https://hdl.handle.net/11511/48067 ; 별도 데이터 항목별 재사용 조건 not found | 2순위. 시간창과 동적 요청 패턴 분리 검증 |
| van Lon & Holvoet (2015), “Towards systematic evaluation of multi-agent systems in large scale and dynamic logistics”, Springer (postprint) | 1,350개 생성 PDPTW 사례, 27조건×50개, 8h 시계, 긴급성 5/20/35분, scale 1/5/10, dynamism .2/.5/.8 | 논문과 생성기/벤치마크 공개를 확인. https://doi.org/10.1007/978-3-319-25524-8_16 ; https://lirias.kuleuven.be/bitstream/123456789/512404/1/van-Lon%2C-Holvoet-2015-Towards-systematic-evaluation-of-multi-agent-systems-in-large-scale-and-dynamic-logistics.pdf . 별도 데이터 라이선스 확인: not found | 동적 조건별 스트레스 테스트. 종단 허브 복귀 정의가 있으므로 우리 투어별 복귀와 혼동 금지 |
| RinSim | Java 이산시간 물류 시뮬레이터. 연구 버전 고정 권고. van Lon & Holvoet (2012), IEEE SASO, 231–232 | Apache-2.0, https://rinsim.rinde.nl/about/ ; https://github.com/rinde/RinSim | 동적 픽업/배송을 검산할 보조 도구. TAKT 생산비 장부는 추가해야 함 |
| dvrpsim | Python 3.8+, 외부 경로계획기 연결 가능. Horváth & Tamási (2025), EURO Journal on Transportation and Logistics 14, 100159 | MIT, https://github.com/sztaki-hu/dvrpsim ; https://pypi.org/project/dvrpsim/ | 독립 DES 구현, 기존 TS 엔진의 동적 이벤트 비교. 특정 공차 알고리즘 구현이 그대로 있는지는 not found |
| Jeong & Chae (2024), Mendeley Data v1 | 동적 PDPTW 파생 데이터, 복제당 360 요청, 요청·차량 위치·경로 스냅샷 JSON | CC BY 4.0 (저자 표시 등 조건), https://data.mendeley.com/datasets/5h526jk8j9/1 ; https://doi.org/10.17632/5h526jk8j9.1 | 주문 공개 패턴 실험. 새 정책 실행 시 기존 스냅샷 차량 위치/스케줄을 그대로 재생하지 말고 currOrder를 이용 |
| Ahn et al. (2026), SOMOS | OHT-생산 연계 연구의 데이터, 설정, 코드 공개를 논문에서 명시 | https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS- ; https://doi.org/10.3390/systems14111336 . 저장소 직접 열기 실패; 라이선스와 실행 파일 독립 확인: not found | 생산과 운송의 결합 및 공차 이동 분해 방식 참고. 도로용 코드로 바로 이식하지 않음 |
| Eurostat 도로화물 | 국가 단위 차량-km, 적재·공차 집계 및 교통 통계 | 공식 공개 데이터 열람: https://ec.europa.eu/eurostat/web/transport/information-data/road-transport ; https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf . 이 조사에서 원시 차량 운행 레코드 접근 및 재배포 조건 확인: not found | 외부 타당성 맥락만. 개별 공장 순회/부품 요청을 생성할 자료는 아님 |

공개 열람과 코드/데이터의 상업적 재사용 허가는 다른 문제다. 위 코드 라이선스 표시를 데이터 또는 논문에 자동 적용하지 않는다. 지정 OEM의 공차 GPS 궤적, 도크 이벤트, 부품별 BOM/작지·비용 원자료와 그 공개 라이선스: not found.

### 4.2 Huawei를 이용한 공장 간 검산

Hao, Lu, Li, Tong, Xiang, Yuan & Zhuo (2022), “Introduction to The Dynamic Pickup and Delivery Problem Benchmark — ICAPS 2021 Competition”, arXiv:2202.01256 (대회 소개 원고; 확정 학술지 게재 venue: not found), https://arxiv.org/abs/2202.01256 .

원자료는 30일 역사 데이터에서 유래했으며, 공개 벤치마크는 크기가 다른 하루 사례를 제공한다. 대회 구현은 10분 단위로 상태를 전달하며 모든 주문 완료까지 진행한다. 공개 실험의 64개 사례와 15 표준팔레트 용량, 4시간 약속 시간은 Horváth et al. (2025), §5.2, https://doi.org/10.1016/j.multra.2025.100194 에도 기술되어 있다. 10분은 TAKT의 20틱, 4시간은 480틱이다. 단위 환산일 뿐 현장 권장 시간은 아니다.

대회 목적함수를 원고 §2에 따라 정리하면,

$$f_1=\sum_{r=1}^R [a_d^r-t_l^r]_+,\qquad f_2=\frac{1}{|V|}\sum_{v\in V}\sum_{j=1}^{L_v-1}d_{n_j^v,n_{j+1}^v},$$

$f_1$은 전체 주문의 초 단위 지각, $f_2$는 대당 평균 주행거리(km/대), $a_d^r$는 원고에서 정의한 목적지 도착 시각, $t_l^r$는 약속 시각, $n_j^v$는 v의 j번째 방문, $L_v$는 방문 수다. 대회 평가 소스의 실제 완료 처리 시점과 세부 정규화는 구현 확인을 우선한다. 이 식은 TAKT의 수량 가중 작업지시 지각비와 다르다.

권장 절차: 공식 기준 알고리즘·버전·해시를 기록한 뒤 사례를 고정하고, 각 정책의 차량 초기 위치와 요청 공개 시각, 동일 도크 조건을 사용한다. 자료의 차량 가용/경로 API가 빈 픽업·인도 목록을 가진 재배치 방문을 인정하는지 코드 및 검증기를 먼저 확인한다. 허용되지 않을 때는 공식 채점기 결과라고 주장하지 말고 별도 어댑터 실험으로 표시한다. 제조업 DPDP에 대한 다른 통합 정책 검증은 Ma et al. (2021), NeurIPS 34, https://proceedings.neurips.cc/paper_files/paper/2021/hash/c6a01432c8138d46ba39957a8250e027-Abstract.html 를 참조할 수 있다. 해당 연구의 사내 운행 원자료 전체 공개 및 공차 정책만 분리한 수치: not found.

## 5. (e) TAKT 재현 실험: 판정 계약

다음은 이번 조사로 제안하는 사전등록 실험 설계다. 실제 엔진 실행 결과가 아니다. 기준판·시드·임계값을 연구 책임자가 확정하기 전에는 채택 판정으로 취급하지 않는다.

### 5.1 기준판과 홀드아웃

| 항목 | 재현 규칙 (제안) |
|---|---|
| 개발판 | EU-LEIPZIG, 기존 24,780틱, 29대(프로젝트 브리프의 비교 조건), 동일 초기 재고·작지·경로·운전자 법규 |
| 기준 팔 | A: 실제 현행 허브 강제 복귀 코드, B: 머무름 코드, C: 고정/평균 분포 재배치, D: 예측 재배치 |
| 첫 번째 홀드아웃 | Škoda Mladá Boleslav 판 하나를 개발/튜닝에 사용하지 않고 전체 지형을 보류. 보류 판의 현행 차량 수·초기화·정책을 그대로 둠 |
| 추가 일반화 | Toyota-area Mikawa, Hyundai Asan, BMW Spartanburg 및 가능하면 Regensburg 판. 개발 종료 뒤에만 별도 검증 |
| 시드 | 개발 15개 이상의 짝으로 탐색(제안), 별도 신규 30개 이상의 짝으로 최종 확인(제안). 예시 ID 10001–10015 및 20001–20030, 실제 보유 시드와 중복되면 사전에 대체 후 manifest에 기록 |
| 시간 구간 | 예측 구간 후보는 30/60/120/240분=60/120/240/480틱(탐색용 가정). 공장 간 이동 시간과 재고 부족까지의 시간을 고려해 다른 후보가 필요하면 훈련 단계에서만 등록 |
| 차단 | 통행·주차·도크·차량 호환성·기존 법규 위반 금지. 동일한 실행 제한 시간, 재계획 시점, 타이브레이크, 실제 주문 배차 |
| 보존 | 요구 공개·생산 규칙·운송·연료·임금·재고·단가를 팔별 동일하게 두고 공차 위치 레버만 바꿈 |

Škoda를 지정한 것은 특정 OEM 성과 예측이 아니라 타 지형 홀드아웃을 위한 조사자 선택이다. 홀드아웃에서 이미 정책을 튜닝한 사실이 있으면 그 판을 다시 홀드아웃이라고 부르지 말고 사전에 다른 미사용 판을 지정한다. seed 수와 시간 구간은 문헌에서 검증한 자동차 운영값이 아니다. 기존 시드 분산을 확인할 수 없으므로 필요한 검정력과 최종 표본 크기: not found.

### 5.2 재현 및 누설 방지

시드가 같은 것만으로 충분한 것은 아니다. 한 팔의 배차가 더 많은 이동을 발생시키면 순차 난수 호출 횟수가 달라질 수 있으므로 외생 사건(작지/품목/공급/교통/서비스 시간 등)에 대한 키를 분리하거나 사전 생성한다. 예: (board, seed, process, event_id), 차량 서비스 시간의 경우 공통으로 정의할 수 있는 이벤트 키만 공유한다. 정책 자체의 난수 스트림은 별도 기록한다. 팔마다 달라지는 내생 이벤트를 억지로 같은 시각에 고정하지 않는다. 공통 난수 짝 비교와 생산/운송의 순차 상태 구조를 적용한 설계이며, 참고: NIST/SEMATECH e-Handbook, https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; Ahn et al. (2026), https://doi.org/10.3390/systems14111336 .

실험 저장물(manifest): 엔진 Git SHA, 보드 데이터 SHA, 설정·단가 해시, seed 목록, 난수 키 규칙, 예측 모델 버전과 학습 구간, 후보 행동 목록 생성 규칙, 후보 탈락 사유, 실행 종료 조건, 공차/작지 이벤트 로그, 비용 항목별 결과, 실행 시간·fallback 횟수, 판정 계약. 판별 가능한 정보만 로그에 기록하며, 학습/튜닝을 거친 시드에서 얻은 성과를 최종 확증으로 사용하지 않는다.

시뮬레이션 복제/복원 가능 시에는 결정 시점의 상태 hash와 동일 팔 재생 결과 hash를 검증한다. 서로 다른 팔은 결정 이후 당연히 다른 상태로 갈 수 있다. 첫 몇 틱만 비교한 비용 차이를 전체 8.6일 비용 절감으로 보고하지 않는다.

### 5.3 실행 의사코드 (정책 공통 배차 유지)

    on_decision(t, state, observed_info):
        update_actual_requests_and_existing_commitments()
        assign_known_jobs_using_same_dispatch_rule()
        idle = available_empty_uncommitted_trucks()
        for v in idle:
            candidates[v] = feasible_stay_hub_and_parking_nodes(v, state)
        if arm == RETURN:
            apply_exact_baseline_return_rule()
        elif arm == STAY:
            keep_idle_trucks_at_legal_waiting_points()
        elif arm == STATIC:
            solve_joint_allocation_using_frozen_mean_demand()
        elif arm == PROACTIVE:
            forecast = model.predict(observed_info)
            options = generate_joint_moves(candidates, forecast)
            evaluate_options_against_stay_with_common_samples()
            execute_only_feasible_positive_net_benefit_moves()
        log_decisions_and_actual_movements()
        handle_new_real_requests_with_same_interrupt_rule()

기준 팔이 원래 알려진 작업보다 허브 복귀를 먼저 강제한다면 A에서는 원래 이벤트 순서를 유지하고, B/C/D의 공통 분기에서는 그 강제 복귀만 대체한다. 이러한 우선순위 차이 자체가 효과의 일부임을 기록한다. 중간 취소 및 방향전환 허용 여부의 효과도 별도 ablation으로 분리한다.

계산 시간이 제한되면 가장 단순한 joint allocation 또는 STAY로 fallback한다. 예측 재배치의 추가 실행 시간을 포함한 실제 배차 지연도 계측하며, 최종 시간 제한값은 운영 시스템의 허용 시간에 근거해 사전 지정한다. 문헌에 자동차별 표준 wall-clock 제한은 not found.

### 5.4 측정 지표와 분모

기존 장부를 보존한다. $T$는 동일 운영 기간의 마지막 경계 틱, $C_o$는 작업 o의 완료 시각(종료 시 미완이면 $+\infty$로 표기), $d_o$는 납기, $q_o$는 작업 수량(개), $\gamma_o$는 지각 단가(비용 단위/개/틱), $p$는 공장, $\alpha_p$는 정지 단가(비용 단위/틱), $B_p(t)$는 실제 자재 부족 때문에 작업을 시작하지 못하는 틱의 지시함수다.

$$C_{\rm stop}(T)=\sum_{t=0}^{T-1}\sum_p\alpha_p B_p(t).$$

$$C_{\rm late,close}(T)=\sum_{o:C_o\le T}\gamma_o q_o[C_o-d_o]_+.$$

$$C_{\rm total,old}=C_{\rm stop}+C_{\rm late,close}+C_{\rm wage}+C_{\rm fuel}+C_{\rm depreciation}+C_{\rm holding}+C_{\rm other}.$$

기존 장부가 이 식과 정확히 일치하는지 소스 코드·이벤트 로그로 확인한다. 수치 단가는 사용자 제공 및 내부 엔진의 정의이며 공개 외부 단가 URL: not found. 과거의 닫힌 작지에만 지각비를 청구하는 방식에서는 종료 시점의 지각 미완 작업이 빠질 수 있다. 본 문제에서는 이를 별도 계측하고 다음 식을 평가 장부 후보로 제안한다.

$$C_{\rm late,accrued}(T)=\sum_{o:a_o\le T}\gamma_o q_o[\min(C_o,T)-d_o]_+.$$

$a_o$는 작지 공개 틱이다. 작지 전체 수량에 완료 시 지각비가 부과되는 기존 규칙을 유지하는 조건이다. 부분 완료별 단가가 실제로 정의되어 있으면 별도 원장과 수량 단위로 모델링해야 하며, 이 식을 임의 변경하지 않는다. 미완 작업에 대한 누락분은 다음과 같다.

$$C_{\rm terminal,overdue}(T)=\sum_{o:a_o\le T<C_o}\gamma_o q_o[T-d_o]_+.$$

$$C_{\rm total,accrued}=C_{\rm total,old}+C_{\rm terminal,overdue}.$$

유한 구간에 이미 발생한 지각을 더하는 식이며 미래 실제 완결 시각을 알아야 하는 것이 아니다. 종료 이후에 발생할 손실 또는 아직 마감 전인 미완 주문의 가치는 포함하지 않으므로 완전한 종단 미래비용 $\Phi$의 대체는 아니다. 보고서의 자체 수학적 보정안이다. 비교하는 외부 공장 간 벤치마크는 모든 주문을 완료할 때까지 진행함으로써 다른 방식으로 종료 누락을 피한다: Hao et al. (2022), https://arxiv.org/abs/2202.01256 . 따라서 원장 정의를 바꾸면 모든 팔·기준판을 같은 방식으로 다시 계산한다. 생산·운송 비용 계약의 실제 변경 여부는 별도 결정한다.

사용자가 정의한 정시율:

$$OTIF(T)=\frac{\sum_{o\in\mathcal O_T}\mathbf1(C_o\le d_o)}{|\mathcal O_T|},\quad \mathcal O_T=\{o:\ d_o\in[0,T]\}.$$

마감이 운영 구간에 포함된 작지 수를 분모로 삼고, 미완도 분모에서 제거하지 않는다. 분모 0은 NA이다. 시작 전 누적 주문 포함 조건 및 종료 경계의 포함 여부는 현재 엔진과 맞춘다. 수량 가중 정시율을 보조 지표로 만들 수 있지만 주문 건수 비율과 혼용하지 않는다.

| 계측 항목 | 정의/분모 |
|---|---|
| 빈 복귀 차량 시간 비중 | hub-return 상태의 공차 주행 차량틱 / 전체 차량틱(또는 내부 원래 분모를 별도로 유지) |
| 총 공차거리율 | $\sum_{v}\mathrm{km}_{empty,v}/\sum_v\mathrm{km}_{all,v}$, 주행거리 0이면 NA |
| 공차거리 분해 | 허브 강제복귀, 사전 재배치, 확정 픽업 접근, 필수 기타 이동의 합. 상태와 적재량으로 분류하고 중복 금지 |
| 픽업 반응 | 요청 공개→실제 상차 시작(틱); 배정→도착(틱) 별도. 완료 요청의 평균/p50/p90, 미완 비율 및 종료까지 경과 시간 동시 보고 |
| 차량 부족 | 가용 차량 0대인 운영 틱 / 운영 전체 틱; 위치별 부족 차량틱도 별도 |
| 도크 혼잡 | 도착→서비스 시작 대기틱의 평균/p90 및 전체 누적 대기 차량틱. 주차 대기와 구별 |
| 생산 결과 | 정지비, 정지 시간, 생산량, 작업 완료 및 미완·지각미완 수·수량, 공장별 OTIF |
| 납기 기준 | due-in-horizon 작지 분모 고정. 정책으로 새 내생 작지가 생기거나 사라지는 경우 분모 차이와 사전에 정의된 외생 수요 cohort를 함께 보고 |
| 이동 비용 | 공차·적재의 거리/시간별 연료, 운전자 임금, 감가, 통행료 등 실제 비용 항목. 대기 임금도 원장 규칙에 따라 계상 |
| 정책 실행 | 재배치 횟수, 요청 전 이동 중 재지시 횟수, 헛재배치 횟수 및 거리, CPU 시간, 후보 평가 수, fallback 비율 |

Eurostat 공식 통계의 거리 기반 공차 분모 https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf ; 픽업 접근과 사전 재배치를 분리한 Ahn et al. (2026) https://doi.org/10.3390/systems14111336 ; 도크 대기의 중요성은 Horváth et al. (2025) https://doi.org/10.1016/j.multra.2025.100194 에 근거한다. 나머지는 우리 실험을 위해 제안한 계측 정의다.

필수 검산: 적재물 보존, 차량 상태 합계=전체 차량 수, 거리/틱 합계가 이동 로그와 일치, 주문 완료 이전에 OTIF에 들어가지 않음, 장부 합산 일치, 종료 미완 주문의 지각을 누락하지 않음, 허브 복귀 시간과 총 공차 시간 사이의 차이를 설명할 수 있음. 모든 오류가 0이어야 한다는 판정은 회계/보존의 정확성 조건이며 운영 효과에 대한 통계 가설과 구분한다.

### 5.5 짝 비교와 채택/기각

각 독립 seed s에 대해 기준 팔 B를 머무름으로 하고 후보 D를 다음과 같이 비교한다.

$$\Delta C_s=100\frac{C_{D,s}-C_{B,s}}{C_{B,s}},\qquad \Delta O_s=100(OTIF_{D,s}-OTIF_{B,s}).$$

$\Delta C_s$는 기준비용 대비 퍼센트, $\Delta O_s$는 퍼센트포인트다. 기준비용이 0이면 상대비용 대신 절대비용 차이를 보고한다. B vs A, D vs A, D vs C도 별도 표로 제시한다. 비율 평균과 평균 비용의 비율은 일치하지 않을 수 있으므로 어떤 통계를 사용했는지 명시한다.

독립 짝 $n$개에서 $d_s$는 해당 차이, $\bar d=\frac{1}{n}\sum_s d_s$, $s_d=\sqrt{\frac{1}{n-1}\sum_s(d_s-\bar d)^2}$이다.

$$CI_{95\%}=\bar d\pm t_{0.975,n-1}s_d/\sqrt n.$$

NIST/SEMATECH e-Handbook of Statistical Methods, §7.3.1.2, https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm . 독립 짝간 차이의 분포가 작은 표본에서 극단적이면 pair-level bootstrap을 보조로 사용한다. OHT 연구의 짝 비교 및 bootstrap 사례: https://doi.org/10.3390/systems14111336 . 0을 포함하는 신뢰구간은 차이 미확정이지 동등성의 증명이 아니다.

판정 계약은 기존 프로젝트 계약을 우선한다. 제공되지 않은 기존 상대 비용·OTIF 허용 마진의 숫자는 not found. 다음은 별도 보수적 검증 계약 제안(실험 수행 전 승인 대상)이다.

- D가 B보다 실제 누적 총비용을 개선하고 OTIF를 유지한다는 주가설: $\Delta C$의 사전 지정 신뢰구간 상한 < 0, $\Delta O$의 하한 ≥ $-\epsilon_O$. $\epsilon_O$는 사전 승인 정시율 비열등 마진이며 승인 전 제안값은 0 pp이다.
- 기존 계약이 비용 비열등 + OTIF 우월을 요구하면 비용 상한 ≤ $\epsilon_C$, OTIF 하한 > 0으로 별도 등록한다. $\epsilon_C$는 상대비용 허용 한도(%)이며 기존 값 not found.
- A와 B는 현행 복귀 제거 자체의 효과를 검증한다. D vs B가 실패해도 B가 A보다 나을 수 있다. D vs C는 미래 정보의 추가 효과를 검증한다.
- 비용 또는 OTIF가 승인한 허용 범위를 명백히 넘어 악화되거나, 새 법규 위반·막힌 작지·재고/차량 보존 오류가 한 번이라도 발생하면 해당 배포 후보를 기각한다. 신뢰구간이 개선·악화를 모두 허용하면 보류(미확정), 기각 근거로 과장하지 않는다.
- 개발판에서만 이기고 보류판에서 개선/비열등 계약을 통과하지 못하면 범용 정책이라는 주장을 기각한다. 현장별 선택 레버로 한정할 가능성은 별도 실험이다.
- 여러 예측 모델/보드/임계값을 동시에 확증 검정하면 주 비교와 보조 비교를 사전 지정한다. 다중비교 보정 방법으로 Holm을 사용할 수 있다(적용 사례 Ahn et al. 2026, https://doi.org/10.3390/systems14111336 ). 시드 내 틱이나 차량을 독립 반복으로 세지 않는다.

최종 보고: 절대비용 및 상대차이, OTIF 건수/분모, 짝별 차이, CI, 법규 및 미완, CPU와 공차 분해, 실패 사례를 각각 포함한다.

### 5.6 결과를 무효화할 반례 및 최소 시험

| 시험 | 기대되는 동작 또는 무효화 기준 |
|---|---|
| 단일 허브가 모든 픽업의 유일 공급원, 주차·휴식 제약 없음, 미래 픽업이 확실 | 조건부 정책이 허브 귀환 후보를 포함해야 함. 물리적으로 항상 더 유리한 복귀를 제외하면 후보 생성 오류 |
| 다음 픽업이 현재 마지막 하차지에 확정 | 재배치할 이유가 없는 조건을 구성한다. 불필요 이동이 있으면 점수 및 후보 우선순위를 검토 |
| 비대칭 두 공장, 알려진 예정 수요 | 도착시간을 포함하는 소규모 수작업 정답 또는 완전탐색 결과와 대조 |
| 예측 수요가 발생하지 않는 시나리오 | 허탕 공차의 비용이 원장에 들어가야 함. 존재하지 않는 픽업/완료 처리 금지 |
| 모든 공차가 같은 수요처로 몰림 | 공동 차량 배분과 주차 상한 검증. 과도한 재배치로 다른 병목이 악화되는지 확인 |
| 도크 포화 및 운전자 휴식 임박 | 이동을 강제하지 않으며 합법적인 대기/복귀 및 실제 도크 큐를 존중 |
| 생산 BOM에서 다른 품목이 부족 | 특정 부품의 빠른 배송이 곧 생산 정지 감소라고 가정하지 않음 |
| 종료 직전 이미 늦은 주문 | 닫힌 팔과 미완 팔의 지각 누적값이 같은 기준으로 계상되는지 검산 |
| 시드 짝에서 동일 외생 수요, 다른 정책 | 동일 외생 이벤트 키 및 데이터 해시가 유지되어야 함 |
| 전망 정보 무작위 섞기/제거 | D의 추가 성과가 사라지지 않으면 예측 정보의 인과적 기여는 미확인. C(공간 균형) 효과와 구별 |
| 계산량 제한 | 예측 처리 때문에 확정 주문의 배차가 늦거나 중단되면 운영 후보로는 실패 |

실험 강건성 조건은 우리 연구 설계이며, 외부 문헌은 조건의 중요성을 뒷받침하는 근거다: Powell (1986) https://doi.org/10.1287/trsc.20.2.117 ; Larsen et al. (2004) https://doi.org/10.1287/trsc.1030.0070 ; Horváth et al. (2025) https://doi.org/10.1016/j.multra.2025.100194 ; Ahn et al. (2026) https://doi.org/10.3390/systems14111336 .

### 5.7 프로젝트의 기존 결과와 해석

프로젝트 브리프 00-PROJECT-BRIEF.md의 2026-11-28 내부 검토 요약(공개 URL: not found, 원시 seed별 자료: not found)은 Leipzig 29대, 15개 짝 비교에서 강제 빈 복귀 제거 후 OTIF +3.06 pp, 보고된 구간 [+2.07,+4.11], 총비용 +3.27%, 구간 [-2.31,+8.82], 빈 복귀 차량시간 24.56%→거의 0%, 가용 공차 0 관련 틱 비중 90.35%→90.16%, 도크 대기 약 1.7배를 기록한다. 해당 수치는 내부 잠정 측정으로서 원본 실행이나 CI 산출 방식을 재검증하지 못했다. 실제 BMW 공장 측정값이 아니다.

이 결과는 빈 복귀 항목 감소를 전체 공차 주행/가용성의 개선으로 해석해서는 안 됨을 보여주는 우리 판의 검증 가설을 만든다. 총비용은 증가와 감소 가능성을 모두 포함한다. 생산량·작지 완료의 변화 및 미완 지각 장부 누락, 도크 혼잡이 원인일 수 있지만 각각의 기여를 아직 검증하지 않았으므로 인과적 결론은 내리지 않는다. 총비용의 방향을 새 실험으로 판정해야 하며, D vs B가 이번 Q114의 핵심 비교다.

도크 대기 증가 가능성은 제조업 DPDP 문헌의 병목 문제와 정합적이나 동일 원인이라는 증명은 아니다. https://doi.org/10.1016/j.multra.2025.100194 . 공차 이동이 다른 형태의 이동으로 바뀔 수 있다는 외부 생산 연계 근거는 https://doi.org/10.3390/systems14111336 .

## 6. 결론: 근거의 경계와 구현 순서

현재 문헌은 공차 대기 위치와 미래 수요에 대한 재배치가 동적 배차의 성능에 영향을 준다는 점을 충분히 뒷받침한다. 그러나 공장별 비용 절감률, 모든 상황에 적용되는 머무름/복귀 우열, 자동차 실물 공장 생산비의 최적 정책은 확립되지 않았다. 특히 이미 알려진 픽업을 수행하기 위한 공차 접근과 아직 모르는 수요를 위한 재배치를 분리해야 한다. 거리/반응 시간/미처리 고객 수의 개선은 우리 총비용 개선과 같지 않다. https://doi.org/10.1287/trsc.1030.0070 ; https://www.ijcai.org/Proceedings/07/Papers/293.pdf ; https://doi.org/10.3390/systems14111336 .

권고 구현 순서(조사자 제안): 먼저 기존 A/B 실험의 이벤트와 지각 장부를 검산한다. 다음으로 C(평균 공간 균형)와 D(생산 상태 기반 조건부 이동)의 후보 생성기를 작은 비용으로 구현한다. D의 이동 허용은 공차 비용 및 예상 생산 손실을 합한 기대 개선을 기준으로 하고 동일 현행 배차를 유지한다. 예측 정보를 넣지 않은 C와의 비교에서 효과가 없으면 예측 모델을 복잡하게 만들 이유가 없다. 그 후에만 시간 확장 네트워크, ADP, 전체 상태 rollout의 계산비용 대비 가치를 실험한다.

미확인 항목의 종합: 지정 자동차 OEM의 세 팔 대조 실증 not found; 위치별 수요 확률과 도크/주차 자료 not found; 우리 원장에 맞는 공차 한계가치 및 파라미터 not found; 재배치 효과를 식별하는 BMW 등 운영 데이터의 공개 라이선스 not found; 모든 논문의 원시 반복별 결과 not found; TAKT에서 제안한 신규 팔 및 홀드아웃 실험의 실행 결과 not found. 따라서 보고된 외부 수치를 엔진 기본값으로 등록하지 않는다. 실험 시간 구간·seed 수·홀드아웃 선정과 엄격한 판정 마진은 이번 보고서가 제안한 것이며 승인된 요구사항이 아니다.

## 7. 최종 권고 → 근거 URL 매핑

| 우리 경우에 적용할 권고 | 뒷받침하는 원 연구 또는 공식 자료 URL |
|---|---|
| 강제 빈 복귀와 머무름을 독립 대조군으로 보존 | https://doi.org/10.1287/trsc.1030.0070 ; https://doi.org/10.1016/j.ejor.2005.01.036 |
| 재배치 후보에는 현재 위치와 허브를 모두 포함하고 미래 가치가 이동비를 넘는 경우만 이동 | https://doi.org/10.1287/trsc.20.2.117 ; https://doi.org/10.1016/0191-2615(87)90005-1 ; https://doi.org/10.3390/futuretransp6030125 |
| 단기 시나리오 예측과 현재 확정 운송을 구별하고 경로 여유를 유지 | https://www.ijcai.org/Proceedings/07/Papers/293.pdf ; https://doi.org/10.1016/j.trb.2003.09.002 ; https://doi.org/10.1287/trsc.1050.0114 ; https://doi.org/10.1016/j.tre.2008.08.003 |
| 도크·재고·BOM·운전자 제약을 유지하고 공차 지표만으로 채택하지 않음 | https://doi.org/10.1016/j.tre.2022.102734 ; https://doi.org/10.1016/j.multra.2025.100194 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 확정 픽업 접근·재배치·강제 복귀의 공차 이동을 분해하고 생산 결과를 따로 검증 | https://doi.org/10.3390/systems14111336 ; https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf |
| 공개 공장 간 벤치마크 및 동적 요청 벤치마크에서 별도 검산 | https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://github.com/rinde/vanLon16-EJOR-code ; https://data.mendeley.com/datasets/5h526jk8j9/1 |
| 종료 미완 작업의 이미 발생한 지각을 병행 계상하고 작지 분모 고정 | https://arxiv.org/abs/2202.01256 (모든 주문 완료까지 진행하는 다른 종료 처리의 근거); 이 보고서 §5.4 자체 유도 및 사용자 장부 정의, 외부 동일 장부 연구 not found |
| 시드 짝 비교·홀드아웃·신뢰구간 및 실패 판정 계약으로 정책 채택 | https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; https://doi.org/10.3390/systems14111336 ; https://doi.org/10.1016/j.ejor.2016.03.021 |
