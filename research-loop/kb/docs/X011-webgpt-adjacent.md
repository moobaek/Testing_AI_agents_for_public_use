---
id: X011-webgpt-adjacent
question_id: X011
domain: logistics
source: webgpt-adjacent
title: 생산 소로트와 이송 배치 분리
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #11 — 상류 부품을 더 빨리 공급하려면 배차 점수만 바꾸지 말고 생산 완료분의 출고 단위도 검토해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X011 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X011 이웃 분야 연구 — 조립 결품을 줄이는 소로트와 희소한 차량시간: 동적 합적, 혼잡 제어, 기회비용, 맥락별 정책 선택

조사 기준일: 2026-11-28 KST. 대상: TAKT 자동차 인바운드 물류 DES. 일반 웹 검색 및 GitHub 열람, 독립 결정론적 Python 계산. Deep Research 미사용.

## 0. 결론: 기존 연구에 추가되는 판정

**소로트의 가치가 출고 가능 시각 그 자체에 있지는 않다. 가치가 생기는 것은 다른 필수 부품과 차량시간을 동시에 확보해 실제 조립 착수 가능량을 앞당길 때이다.** 특히 운송이 묶인 판에서는 완성 즉시 출고 후보를 공개하는 기능과 즉시 출발하는 제어를 분리하는 것만으로 부족하다. 다음 세 결정을 독립적으로 평가해야 한다.

1. 언제 어느 부분을 공개할 수 있는가(생산·품질·포장).
2. 현재 공개된 화물을 지금 운송할지, 합적이나 상대 부품 도착을 기다릴지(동적 발차).
3. 그 발차 때문에 다른 화물의 차량·도크·운전자 시간이 줄어드는 효과를 어떻게 판단할지(미래 자원 기회비용).

출발 보류를 적극적인 제어로 보는 근거는 Lan et al. (2024, Transportation Science) https://doi.org/10.1287/trsc.2023.0111 ; 생산시설의 사전 수요정보와 상태별 출고 문턱은 Ralfs et al. (2025, EJOR) https://doi.org/10.1016/j.ejor.2025.01.020 ; 차량의 미래 업무량을 고려하는 근거는 Soeffker et al. (2024, OR Spectrum) https://doi.org/10.1007/s00291-024-00747-1 및 Fleckenstein et al. (2025, Transportation Science; 2024 online) https://doi.org/10.1287/trsc.2024.0644 이다. 위 세 가지의 결합은 TAKT에 대한 연구 제안이지 논문들이 검증한 자동차 정책은 아니다.

| 증거 층위 | 판정 |
|---|---|
| 확립/수학적 | 같은 수량의 물리 가공을 유지하고 출고 후보 집합만 넓히면, 기존 발차 계획을 그대로 선택할 수 있는 최적화 문제의 실행가능집합은 축소되지 않는다. 단, 실제 정책의 비용이 반드시 감소하는 것은 아니다. §2에서 조건과 증명 제시. |
| 인접 분야 사례 | 동적 합적, 미래 가용차량 보존, 반도체 운반차의 혼잡 및 공차 제어, 혈액 유통의 다층 재고-운송 통합이 유사한 시간/용량 갈등을 다룬다. 각 사례의 목적함수와 물리적 한계가 다르므로 효과 크기를 이전할 수 없다. |
| 직접 계산 | 1대/29대 합성 판에 다른 BOM 부품과 공유 차량 경쟁을 명시하였다. 즉시 개별 발차보다 상대 부품 확인+합적이 유리한 경우 및 그 정책도 실패하는 경우를 모두 얻었다. |
| 실제 EU-LEIPZIG | 실제 엔진 실행, 품목별 분할 가능 목록, 원래 판의 수요와 법규 전체 상태, 쌍체 시드 성과: not found. 연구 가설 유지, 실제 채택 보류. |

### 0.1 기존 보고서와 차별성 및 조사 방법

GitHub plugin으로 master의 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X011/webgpt.md 를 열었다(조회 blob SHA b9a5cb1787981ade6389773d052959dbf5137316). 기존 보고서의 기본 lot streaming 정식화, 출고 게이트 대조, 가구 사례, 합성 스윕, Y형 FJSP/ALSP 인스턴스 및 구현 제안은 다시 일반 서베이하지 않는다. 여기에서는 기존 보고서에 없는 물류 서비스·반도체 OHT·의료·경제적 기회비용·통계적 맥락별 선택을 추가하고, BOM 상대부품과 출발 보류라는 독립적인 실패 기전을 수치로 시험한다.

지정한 출발 자료의 식별은 다시 확인하였다. 세 ScienceDirect 페이지 직접 열기는 HTTP 403이었다. 검색 서비스에 노출된 출판사 초록/섹션과 기존 보고서의 확인 범위까지만 사용한다.
- Hao Wang, Tao Peng, Xinyu Li, Junke He, Weipeng Liu, Renzhong Tang (2025), Computers & Industrial Engineering, 110790. https://www.sciencedirect.com/science/article/abs/pii/S0360835224009124 ; https://doi.org/10.1016/j.cie.2024.110790 : 가구 사례에서 유한/이질 운송능력과 셋업이 분할 효과를 제약한다. 혼합 소로트 크기를 연구했다.
- Lixin Cheng, Qiuhua Tang, Liping Zhang (2024), Engineering Applications of Artificial Intelligence 130, 107729. https://www.sciencedirect.com/science/article/pii/S0952197623019139 ; https://doi.org/10.1016/j.engappai.2023.107729 : 처리-배치이송-혼류조립을 별도로 결정한다.
- Mohammad Rohaninejad, Zdeněk Hanzálek (2023), International Journal of Production Economics 263, 108958. https://www.sciencedirect.com/science/article/pii/S0925527323001901 ; https://doi.org/10.1016/j.ijpe.2023.108958 : 다단계 생산 및 물질수지 모델의 기존 보고서 근거. 이번 조사에서 전문 재확인 및 수치 표: not found.

새 자료는 논문 출판사 본문(가능한 경우), 대학 연구기록, 저자 GitHub, 공개 데이터의 메타데이터 순으로 교차 확인하였다. 일부 Elsevier, Taylor & Francis, MDPI의 직접 열기가 403/429/cache miss로 제한되어 검색에 노출된 출판사 초록/본문 발췌만 읽었다. 전문과 코드 실행을 확인하지 못한 경우 이를 명시한다. 조사일 현재의 문헌을 선별했으며 체계적 문헌고찰의 완전성이나 모든 2026년 자료의 포괄성은 주장하지 않는다.

### 0.2 우리 판의 고정 조건과 알려지지 않은 부분

내부 프로젝트 자료는 잠정 측정치이다. H=24,780틱, 30초/틱, 약 8.6일. 조립은 BOM의 모든 부품이 있어야 시작한다. 29대 EU-LEIPZIG에서 가용차가 전혀 없는 틱의 비중이 약 90%로 기록되었다. 2.16 G/트럭틱은 29→40대 구간의 평균 추정치이지 국소 한계가격이 아니다. 현행 지각비는 종료 순간에만 부과한다. 공장×품목 단일 재고 계정에는 입고 후 물리 로트 ID가 없다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md .

실제 수요, 주문의 수량/납기/분모, 초기 상태, 공장·트럭·운전자·법 제약, 기존 장부는 비교 팔에서 변경하지 않는다. 다른 배차 레버를 함께 바꿀 때는 별도의 팔로 표시한다. 저장소 루트 및 research-loop/context/files를 조회했으나 이 조사에서 실행 가능한 실제 판, 고정된 입력과 엔진 실행 방법을 확정하지 못했다. 실제 29대 판의 실행 결과는 not found. 아래 29대 합성 판은 동일한 차량 수와 시간 단위만 공유하며 실제 지리·수요·공장 수·비용을 재현하지 않는다.

## 1. 이웃 분야에서 가져올 것과 가져오지 않을 것

| 분야 | 2021–2026의 핵심 변화/대표 연구 | TAKT로 옮길 개념 | 옮기면 안 되는 가정 |
|---|---|---|---|
| 당일 배송 OR | 정적 경로보다 발차 시점과 미래 요청을 함께 고려: Lan et al. 2024 https://doi.org/10.1287/trsc.2023.0111 | 지금/보류/미정, 짧은 다중 미래 시나리오 | 고객이 아직 외부 주문을 안 했다는 상황과 내부 생산완료 불확실성은 다름. |
| 소매 재고 제어 | 수요 예고, 시간·수량 기반 출고 문턱: Ralfs et al. 2025 https://doi.org/10.1016/j.ejor.2025.01.020 ; Wei et al. 2023 https://doi.org/10.1016/j.tre.2023.103135 | 재고·납기 여유·빈 슬롯에 따른 hold | 충분한 창고재고, 무한 기간, 필요 시 추가 외부운송을 가정하면 실제 29대 판이 아님. |
| 선박·항공·철도형 MTO | 고정 출발시간과 비선형 운송비를 생산계획에 통합: Wang, Liu & Li 2024 https://www.sciencedirect.com/science/article/pii/S0377221723006604 | 이미 계획된 투어의 남은 용량에 끼워 넣기, 발차 시간창과 release gate 분리 | 고정 출발·정해진 도착 시간창과 TAKT 동적 배차를 동일시 금지. 확인된 출판사 URL https://www.sciencedirect.com/science/article/pii/S0377221723006604 |
| 물류 경제학 | 현재 운송이 미래 서비스에 미치는 비용을 가치함수로 표현: Fleckenstein et al. 2025 https://doi.org/10.1287/trsc.2024.0644 | 차 한 대를 지금 써서 다른 운송이 밀리는 효과 | 수익 최대화·요청 거절·가격조절은 외부 수요 고정인 우리 판에 금지. |
| 반도체 OHT/AMHS | 생산-운송 연동 이벤트와 혼잡 제어: Ahn et al. 2026 https://doi.org/10.3390/systems14111336 ; Koo et al. 2026 https://doi.org/10.1080/00207543.2026.2656773 | 운반차 위치·혼잡·픽업 대기·다음 공정 지연을 동시에 관측 | 실내 레일의 통행시간, 차량 단위, 교대/휴게를 공장 간 트럭으로 수치 전용 금지. |
| 혈액 공급 | 부족, 이동시간, 호환성, 재고를 통합하는 강건 inventory routing: Qing et al. 2026 https://doi.org/10.1016/j.ejor.2025.05.036 | 중요/호환 품목의 다단계 가용성, 이동 불확실성 | 혈액 호환 대체, 유효기간, 선택적 미서비스는 자동차에 자동으로 적용할 수 없음. |
| ML/유연 작업장 | 계층형·그래프 기반 의사결정: Wang et al. 2025 https://doi.org/10.1080/00207543.2025.2511239 ; Dong et al. 2025 https://doi.org/10.1007/s40747-025-01828-6 | 후보 생성, 차량/공정 선택의 분리, 실제 행동은 법 게이트로 검증 | makespan 학습 보상, AGV 작업장 데이터의 결과를 자동차 정지비·OTIF로 환산 금지. |
| 통계/시뮬레이션 최적화 | 맥락별 순위 선택, 입력 불확실성 및 예산 배분: Keslin et al. 2024 online https://doi.org/10.1287/opre.2023.0378 ; Li et al. 2026 https://doi.org/10.1016/j.ejor.2025.08.042 | 고정 q 하나보다 공장/수요/운송 상태별 후보; 독립 확인 표본 | 불연속적인 법 게이트와 BOM 병목을 매끄러운 회귀식이 항상 설명한다고 가정 금지. |

이 표에서 이동 개념과 비이동 가정은 연구자의 비교 해석이다.

## 2. 생산 완료의 정보가 가치를 만드는 조건 — 제어 및 경제학

### 2.1 상태, 사건, 행동의 명확한 구분

기존 보고서의 용어와 맞추어 부모 작지 j의 수량 Q_j, 납기 d_j, 생산 캠페인(초기 셋업 s_j, 단위 가공 p_j, 공정별 추가 셋업/처리 h_jk)을 고정한다. 이송 가능 부분 q_jk의 합은 Q_j이다. 공정 완료 C_jk, 품질 승인 G_jk, 포장 승인 P_jk 및 출고 공개 R_jk=max(C_jk,G_jk,P_jk), 적재 L_jk, 입고 U_jk를 별개 사건으로 둔다. 완료 예상치 \hat R_jk는 물리적 재고가 아니다. 차량 적재 용량은 kg, m³, 승인 용기 슬롯 등 차종별 각각의 한도를 만족해야 한다. 원천 및 예약 차감 후 승인 가용량만 배차에 공개한다. 출처: 기존 보고서 §1–2 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X011/webgpt.md ; Cheng et al. https://doi.org/10.1016/j.engappai.2023.107729 .

아래는 추가적인 제어 모형 제안이다. X_t=(I_t,WIP_t,R_t,V_t,D_t,O_t)에서 I는 실제 승인 재고 및 예약, WIP는 가공 진행과 관측가능 예상, R은 공개 화물, V는 위치·적재·운전/휴게·예약, D는 도크, O는 외부 작지와 BOM이다. 행동 a_t=(q_t,eligible_t,dispatch_t,route_t,hold_t)는 허용 분할 크기, 공개, 적재/발차, 경로, 보류의 조합이다. 실제로 생산 크기는 캠페인 시작 전에 결정하며 이미 시작된 로트에 임의로 소급 적용하지 않는다. 외생 사건 \xi_t에는 동일 시드로 생성되는 고장, 작업시간, 교통 등을 둔다.

$$
X_{t+1}=f(X_t,a_t,\xi_t),\qquad a_t\in\mathcal A_{\mathrm{legal}}(X_t).
$$

$$
V_t(x)=\min_{a\in\mathcal A_{\mathrm{legal}}(x)}
E[c_t(x,a,\xi_t)+V_{t+1}(f(x,a,\xi_t))\mid X_t=x],\quad V_H(x)=0.
$$

c_t는 원 엔진이 실제로 비용을 계상하는 이벤트·틱에 따른 G 단위 비용이다. 종료시점 지각 누락을 진단하려고 V_H를 자동 수정하지 않는다. 비용/수요/법을 바꾼 별도의 대안 목적함수는 별도 실험만 가능하다. 이 Bellman 식은 TAKT용 유도이며 Ralfs의 출고 상태모형 및 Fleckenstein의 MDP와 구조적으로 관련된다. https://doi.org/10.1016/j.ejor.2025.01.020 ; https://doi.org/10.1287/trsc.2024.0644 .

### 2.2 공개 가능 집합의 포함 관계와 실제 정책의 반례

물리 생산, 승인 시점, 차량·도크·운전자, 외부 주문, 비용, 그 밖의 제약이 **완전히 동일**하고, I 정책에서 공개된 부분을 꼭 즉시 발차할 의무가 없다고 하자. F는 부모 로트 승인 완료 뒤만 출고를 허용하고 I는 부분 승인 후 허용한다.

$$
R^I_{jk}=R^{phys}_{jk},\quad R^F_{jk}=\max_l R^{phys}_{jl}.
$$

모든 F 실행가능 경로는 I에서도 합법이다. 따라서 공통 외생 사건을 가진 동일 정보 구조에서 최적 정책의 집합이 포함되면

$$
\Pi_F\subseteq\Pi_I,\qquad J_I^*=\inf_{\pi\in\Pi_I}E[J(\pi)]\le J_F^*.
$$

증명: F의 최적 또는 임의의 \epsilon-최적 정책이 I에서도 부모 전체 승인까지 기다리면 실행 가능하기 때문이다. 이는 본 보고서의 직접 유도이다. 다음 경우에는 위 정리를 적용할 수 없다.

- 분할로 셋업이 늘어 실제 상류 생산 스케줄이 달라짐.
- 개별 부분이 승인되지 않아 새 후보 자체가 물리적으로 불법임.
- I가 매번 새 트럭 발차·예약을 강제함.
- 배차 규칙이 새 정보에 과잉 반응해 원래 선택을 하지 못함.
- 가격, 외부 수요, OTIF 분모, 초기 재고가 달라짐.

따라서 **가능집합을 넓히는 것이 안전하다는 수학적 사실과 구현한 정책이 개선된다는 실험 사실은 다르다**. 소로트 공개로 차량을 먼저 차지해 타 부품을 지연시키는 것은 정리와 모순되지 않는다. 문헌의 동적 발차/합적 결정을 도입할 이유는 여기에 있다. https://doi.org/10.1287/trsc.2023.0111 ; https://doi.org/10.1016/j.tre.2023.103135 .

### 2.3 BOM의 AND 게이트는 가치가 부가적인 점수로 분해되지 않음을 뜻한다

다음 식은 우리 판에 맞춘 직접 유도이다. 조립품 a의 부품 i 사용계수 \beta_{ai} [부품 개/완제품 개], 착수 배치 b_a [완제품 개], 자유재고 I_{ai}(t) [개]라 할 때

$$
K_a(t)=\min_{i:\beta_{ai}>0}\left\lfloor I_{ai}(t)/\beta_{ai}\right\rfloor.
$$

반사실적으로 화물 x를 입고시켜 \delta_{ai} 만큼 재고를 증가시켰을 때 즉시 늘어나는 조립 배치 수의 상한:

$$
\Delta B_a(x,t)=
\left\lfloor \frac{K_a(I+\delta(x))}{b_a}\right\rfloor-
\left\lfloor \frac{K_a(I)}{b_a}\right\rfloor.
$$

실제 대기 작지와 설비 여유를 추가해 잘라야 한다. 예를 들어 A와 B가 각각 1개씩 필요하고 b=20, 현재 A=B=0이면 A 20개만 또는 B 20개만 입고할 때 \Delta B=0, 함께 입고할 때 1이다. 반대로 다른 부품이 이미 충분하면 분할품 하나의 도착이 실제 조립 착수로 이어진다. 이 수학적 보완성 때문에 부품별 단독 납기나 출고 수량의 선형 가산을 배차 가치로 쓰면 부족한 조합을 놓칠 수 있다. 내부 BOM 조건 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 조립 선행의 연구 근거 https://doi.org/10.1016/j.engappai.2023.107729 .

현재 즉시 효과가 0이라고 미래 가치도 0인 것은 아니다. 이동 리드타임 동안 B가 들어오거나 A의 미래 부족을 막을 수 있다. 그래서 기계적으로 \Delta B=0이면 모든 운송을 금지하는 정책도 권하지 않는다. 현재/예상 도착 각각으로 시나리오를 평가한다.

### 2.4 차량의 기회비용: 직접 차량 원가와 이중계산하지 말 것

Fleckenstein, Klein, Klein & Steinhardt (2025, Transportation Science 59(1), 125–142; online 2024), https://doi.org/10.1287/trsc.2024.0644 , §3.3 Definition 2와 §4. 논문은 서비스 요청 수락이 미래에 밀려나는 수익과 서비스 제공비 변화 양쪽을 유발한다고 정식화한다. 비선형 routing이 있을 때 각각의 성분이 음수일 가능성도 다룬다. 수익 최적화의 수락/거절 문제이므로 이 논문의 성질을 TAKT에 무조건 적용하지 않는다.

우리의 외부 수요는 고정. 발차 전후 두 상태 x^{do},x^{hold}에서 후속 비용의 차를 정의한다.

$$
OC_t(b)= E[J_{t:H}^{others}\mid x^{do}]-E[J_{t:H}^{others}\mid x^{hold}].
$$

단위 G. others는 후보 b의 직접 수혜 작지를 제외하고 지연되는 다른 작지, 차·도크의 미래 배치, 기타 후속 비용으로 명시한다. 간접 효과가 좋은 방향이면 음수일 수 있다. b의 직접 절감 B_t(b) [G], 직접 추가 차량/재고비 C_t^{dir}(b) [G]를 따로 정의할 경우

$$
\text{dispatch if }B_t(b)-C_t^{dir}(b)-OC_t(b)>0
$$

는 비교 가능한 후보의 경제적 휴리스틱이다. 반면 전체 네트워크 do/hold의 기존 장부 차이 J(hold)-J(do)를 이미 사용했다면 OC나 직접 비용을 다시 빼면 이중계산이다. 실제 출발 보류에는 deadline과 법·작지 계약에 따른 실행가능성 확인이 먼저다.

차량 시간 자원의 느슨함을 나타내는 한 가지 진단은 해당 시간창 w와 차량군 v에 대한 완화문제의 dual \lambda_{vw} [G/트럭틱]. 실험적으로는 기존 장부와 수요를 보존한 별도의 자원 민감도 팔에서, 운송 가능 시간을 한정된 \delta>0 만큼 늘렸을 때

$$
\widehat\lambda_{vw}(\delta)=
\{E[J^*(C)]-E[J^*(C+\delta e_{vw})]\}/\delta.
$$

정수 문제에서 미분/고정 그림자가격의 존재를 가정하지 않는다. 실제로 모든 차량이 완전히 바쁘지 않아도 특정 도크, 운전자 법적 잔여시간, 특정 구간에 있는 적합차량은 희소할 수 있다. 이 식은 설계용 진단이며 가격을 원 장부에 신규 부과하는 제안이 아니다. 실제 29대 지점의 \lambda 값: not found. 내부의 평균 2.16을 그대로 사용하지 않는다. 이웃 근거: https://doi.org/10.1287/trsc.2024.0644 ; https://doi.org/10.1007/s00291-024-00747-1 ; 내부 자료 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 3. 인접 분야 최근 연구의 구체적 결과와 이동 한계

### 3.1 동적 배송: 발차하지 않는 것도 행동이다

Leon Lan, Jasper M. H. van Doorn, Niels A. Wouda, Arpan Rijal, Sandjai Bhulai (2024), Transportation Science 58(4), 726–740, “An Iterative Sample Scenario Approach for the Dynamic Dispatch Waves Problem”. 출판사 https://pubsonline.informs.org/doi/10.1287/trsc.2023.0111 ; 저자 초안 https://arxiv.org/abs/2308.14476 ; 코드 https://github.com/leonlan/dynamic-dispatch-waves .

저자들은 고정된 의사결정 시점마다 현재 드러난 배송 요청의 출발/연기를 정하고, 미래의 알 수 없는 요청을 표본 시나리오로 생성한다. 여러 시나리오를 푼 뒤 확실한 출발/연기 요청을 먼저 확정하는 ICD를 제안한다. 출판사 초록은 2022 EURO–NeurIPS 차량 경로 대회의 ML 우승 전략과 근접한 성능을 보고한다. 정확한 표의 개선율은 이번 접근 범위에서 not found. 공식 대회 https://ortec.github.io/euro-neurips-vrp-2022/ .

TAKT 전용 변형(원 논문의 수치/식이 아님): t에서 법적으로 가능한 후보 b의 S개 미래 시나리오를 구성하고 각 시나리오의 동일한 외생 입력 아래 do/hold 장부 차 D_s를 얻는다.

$$
D_s(b)=J_s(hold)-J_s(do),\quad
\widehat p_b=\frac1S\sum_{s=1}^S\mathbf1[D_s(b)>0].
$$

\hat p_b는 예측 모델·정책·시나리오에 조건부인 경험비율이지, 최종 독립 seed 실험의 신뢰구간이 아니다. S와 문턱은 실측 시간 예산과 위험 허용 범위로 사전 고정한다. 높은/낮은/중간 확신으로 후보를 분리하고, 미정만 추가 계산한다. release 미래값은 예측 입력일 뿐이며 실제 상차는 승인된 현물에만 적용한다. 조립 결품이 발생할 때까지 기다리라는 규칙이 아니라, 미래에 더 중요한 상대부품 및 차량 사용을 고려하는 방법이다.

주의: 배송 연구의 보장된 서비스 시간창은 TAKT의 지각 비용 및 원 OTIF 계약과 다르다. 파라미터와 경로를 그대로 가져오지 않는다.

Alexander M. Stroh, Alan L. Erera, Alejandro Toriello (2022, online 2021), Management Science 68(5), 3444–3463, “Tactical Design of Same-Day Delivery Systems”. https://doi.org/10.1287/mnsc.2021.4041 . 단일 출발지의 연속근사로 단일/대규모 차량군과 유한 차량의 휴리스틱을 제시한다. 애틀랜타 지리와 인구자료를 사용하는 상세 운영모델 대조에서 평균 서비스 주문 수와 발차시각을 1% 이내로 예측했다고 보고했다. 이는 저자의 비교 사례이지 공장 네트워크 예측 오차의 보장이 아니다. TAKT에는 작은 근사모형을 전체 DES와 교차검증하는 전술적 접근만 전이한다.

### 3.2 재고-출고의 이중 문턱, 사전 수요정보(ADI)

Bo Wei, Sıla Çetinkaya, Daren B. H. Cline (2023), Transportation Research Part E 175, 103135, https://doi.org/10.1016/j.tre.2023.103135 . 물류 창고의 보충과 출고에 고정 및 단위 운송비가 있는 상황에서 확률 수요와 시간적 합적을 연구한다. 출판사 공개 초록/하이라이트를 확인했고 상세 수치표: not found.

Jana Ralfs, Dai T. Pham, Gudrun P. Kiesmüller (2025), European Journal of Operational Research 324(1), 92–103, https://doi.org/10.1016/j.ejor.2025.01.020 . 검색으로 노출된 출판사 §3–7 본문을 확인했다. 일정 주기로 출고하는 창고에서 이미 납기가 된 수요와 사전 주문을 구별하고, 상태 의존 발송 수량의 문턱과 post-decision state의 가치함수 근사를 연구한다. 소형 문제에서 value iteration 기준 DRL 평균 최적성 gap 0.08%를 보고한다. dispatch-up-to가 적재율은 높일 수 있으나 비용 최적이 아닐 수 있다는 결과도 있다. 저자의 수치조건은 단일 품목·충분한 원천 재고·무한 계획기간·추가 운송 옵션이며 본 판과 다르다.

Changhee Yang, Yongjin Lee, Chulung Lee (2025), Sustainability 17(3), 848, https://doi.org/10.3390/su17030848 ; 대학 연구기록 https://pure.korea.ac.kr/en/publications/data-driven-order-consolidation-with-vehicle-routing-optimization/ . 시간 기반과 수량 기반 합적을 VRP와 비교한다. 저자 실험에서는 안정 수요에서 시간 기반, 변동 수요에서 수량 기반의 장점을 보고한다. 이는 보편 최적 정책에 대한 정리가 아니다. 원문 직접 접근 429, 숫자표: not found.

이를 TAKT에 옮기는 간단한 제어 후보(제안)는 최소 출고 단위 q, 현재 실제 승인/미예약량 z, 출고 후의 예상 BOM 결품까지 여유 m_t [틱], 가용차량 및 타 후보 업무량 w_t로 다음 세 가지를 구분하는 것이다.

- 기본: 승인량이 충분하고 다음 기존 투어에 적재 가능하면 합적.
- 긴급: 대기 시 타 필수 부품과 동시에 착수할 수 있는 기회를 잃고, 전체 네트워크 do/hold 원 장부상 손실이 증가할 것으로 판단되면 소량 발차.
- 보류: 현물 승인량이 적고 더 큰 배치를 기다려도 최종 BOM·납기와 기존 계약을 위반하지 않을 때; 또는 차를 지금 보내면 더 중요한 화물이 밀리는 경우.

문턱 m_t나 고정 q 값은 not found. 당장 학습을 넣기 전에 기존 고정 판과 같은 행동의 기준을 확보하고, 이후 실제 입력 상태를 사용하는 후보를 비교한다.

### 3.3 운송 경제학과 유한 차량: 평균 활용률보다 지역·시간별 여유가 중요

Ninja Soeffker, Marlin W. Ulmer, Dirk C. Mattfeld (2024), OR Spectrum 46, 331–373, https://doi.org/10.1007/s00291-024-00747-1 . 전문 §초록 및 실험 결과 확인. 기존 서비스는 유지한 채 미래의 동적 요청을 더 많이 서비스하는 문제이다. 저자 ASSP에서 초기 경로를 균형화한 m=1.0과 효율 위주 m=0.0을 비교했을 때 동적 요청에 대한 해 품질의 평균 개선은 10.75%(비교 범위 3.32–22.73%)로 보고하였다. 특성 선택 간의 평균 차이는 5.71%였다. 수치는 기존 주문을 서비스하는 전제에서 저자가 정의한 성과이며 TAKT 정지비 개선율이 아니다.

옮길 것: 지역별 적합 차량의 복귀 예상시각 분포, 남은 합법 운전시간, 긴급 후보의 예상 발생창과 현재 점유를 함께 보고, 한 차 또는 한 도크에 업무를 몰아넣지 않는 후보를 별도 비교한다. 옮기지 않을 것: 신규 외부 주문을 선택적으로 수락하여 성과를 늘리는 구조. 우리 판은 모든 수요를 보존하고 미처리로 이익을 얻으면 안 된다.

Soman & Patil (2023 online), Expert Systems with Applications, https://doi.org/10.1016/j.eswa.2023.120862 ; https://www.sciencedirect.com/science/article/abs/pii/S0957417423013647 . 공개 출판사 초록의 문제는 주문 release date와 deadline을 가진 2차원 적재/경로를 통합하고 운송비·재고비·지각비를 함께 최소화한다. 공개 출처에서 상세 알고리즘 비교표 및 자동차 용기의 수치적 적재 효과: not found. TAKT에서는 용기 단위가 다르면 수량 하나의 차 용량만으로 결정하지 않는다.

Julong Wang, Zhixue Liu, Feng Li (2024), European Journal of Operational Research 313(3), 883–904, “Integrated production and transportation scheduling problem under nonlinear cost structures”, 출판사 https://www.sciencedirect.com/science/article/pii/S0377221723006604 . 고정 출발 시각 및 비선형 운송 비용과 함께 분할 배송 허용/불허를 각각 모델링한다. 부분배송 비교의 상세 원표/DOI 독립 확인: not found. 기존 투어의 빈 공간에 싣는 것과 새 차량을 출발시키는 한계비용이 다르다는 모델링 시각을 가져온다. 철도/선박 등의 출발시간·운임 구조 자체는 옮기지 않는다.

### 3.4 반도체 공장: 혼잡 완화와 조기 이동은 별도의 레버

Kuo-Hao Chang & Robert Cuckler (2021 online), “Applying Simulation Optimization for Agile Vehicle Fleet Sizing of Automated Material Handling Systems in Semiconductor Manufacturing”, https://doi.org/10.1142/S0217595921500184 . 적은 OHT 차량은 대기를, 지나치게 많은 차량은 혼잡을 유발할 수 있는 문제를 다룬다. 권호/정확한 최적 차량 수와 개선량: not found. 공장 간 도로 차량을 늘리면 같은 형태의 혼잡이 발생한다는 직접 증거는 아니다.

Che-Wei Chou, Wei-Cheng Chiu, Yu-Teng Hsu (2025), Computers & Industrial Engineering, 111109, https://doi.org/10.1016/j.cie.2025.111109 . 웨이퍼 공정 상태에 따라 변하는 운반 수요를 다중 에이전트 RL로 배분하는 연구. 생산 계획과 운반 수요의 결합을 상태로 표현하는 아이디어가 유용하다. 숫자표·코드: not found.

Bonwoo Koo, Yonggab Kim, Jaekoung Choi, Sungbum Jun, Youngchul Shin (2026 online), International Journal of Production Research, https://doi.org/10.1080/00207543.2026.2656773 ; 대학 연구기록 https://cau.scholarworks.kr/item/1e8edbf8-30e2-4776-9168-cc3dfe7fc86b . OHT의 구역별 동적 링크 가중치 제어를 RL로 연구하고 규칙기반 대비 처리량/lead time 개선을 보고하였다. 데이터는 저자 요청 조건으로 공개 설명되어 있으며 직접 다운로드 가능한 원시 시뮬레이션 자료와 상세 수치: not found. TAKT에 실제 도로 혼잡 모델이 없다면 가중치만 낮추어 이동시간을 줄였다고 판정할 수 없다.

가장 직접적인 2026년 교훈: Jungwoo Ahn, Jihoon Bae, Hyojin Ahn, Seongjun Yu, In-Beom Park, Kwanho Kim (2026), Systems 14(11), 1336, https://doi.org/10.3390/systems14111336 ; https://www.mdpi.com/2079-8954/14/11/1336 . 검색에 노출된 출판사 본문 §3–6을 읽었다. SOMOS는 실제 공정완료→운송요청→입고→다음 공정 착수의 사건을 연결한다. 120대 OHT, 24h, 시드 1–20 비교에서 HUNGARIAN 할당을 유지하고 유휴차를 사전 배치하는 SEVD를 시험했다.

| 지표 | HUNGARIAN | SEVD 또는 보고 변화 |
|---|---:|---:|
| 할당 이후 공차 접근시간 평균 | 96.82 s | 71.23 s |
| 픽업 원천 대기 p90 | 428.74 s | 399.34 s |
| 전체 공차 이동 | 기준 | +17.8% |
| 전체 이동거리 | 기준 | +6.8% |

수치 근거: https://doi.org/10.3390/systems14111336 . 앞의 두 지표 개선과 전체 이동의 증가는 동시에 일어났다. 저자들은 정밀 생산 스케줄 예측 자체의 추가 효과가 통계적으로 검출되지 않았고, 사전 공간 재배치 효과가 더 명확했다고 기술한다. 내부 이벤트의 검증이지 실제 공장 외부 측정에 의한 검증이 아니라고도 구별한다. SOMOS 코드 및 원시 시드 결과 직접 다운로드: not found.

이 결과가 우리에게 중요한 이유: 배차 지연 한 종류 또는 첫 물량 도착만 개선되면 성공이라는 판정을 금지해야 한다. 소로트로 첫 조립 착수는 빨라져도 전체 트럭 업무량과 두 번째 필수 부품 대기가 증가하면 원 장부가 악화할 수 있다. 예측 가용량, 배치 재배치, 발차 정책을 한 팔에서 바꾸지 않는다. 생산 정보 자체의 가치와 차량 배치 변경의 가치를 ablation으로 분리한다. 이는 본 연구의 이동 해석이다.

### 3.5 의료와 철도 제조: 부분적인 교훈만 가져오기

Monireh Ahmadimanesh, Hamid Reza Safabakhsh, Sedigheh Sadeghi (2023), BMC Health Services Research 23, 1304, https://doi.org/10.1186/s12913-023-10240-0 . 이란 Khorasan Razavi 지역의 본 거점 1, 지역 거점 6, 병원 54를 포함하는 혈액 재고·수요 예측·배차의 통합 모형이다. 저자 본문은 기존 무계획 수거와 중앙 거점의 동시 차량 집중 문제를 설명한다. 제안된 모형의 실제 대규모 운영 도입 성과는 not found. 우리 판에서는 중앙 허브와 여러 조립처의 출고 요청 몰림을 평가한다. 혈액 유효기간과 혈액형 대체를 부품에 가정하지 않는다.

Ling Qing, Yunqiang Yin, Joshua Ignatius, Dujuan Wang (2026), EJOR 328(1), 137–161, https://doi.org/10.1016/j.ejor.2025.05.036 . 충칭 혈액센터 사례의 다기간 강건 생산/재고/배송 및 수요·공급·이동시간 불확실성을 연구한다. 선택적 미서비스에 벌점을 허용한다는 점은 명시적으로 비이동 대상이다. 수요를 버리지 않고 강건한 시간창·재고 부족 위험을 평가한다는 부분만 이동할 수 있다. 출판사 초록 확인, 수치 비교표: not found.

철도 제조 관련 공개 자료는 Derya Deliktaş, Ender Özcan, Ozden Ustun, Orhan Torkul (2024, Data in Brief 52, 109946), https://doi.org/10.1016/j.dib.2023.109946 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10751839/ . 43개 셀 작업장 스케줄링 인스턴스와 셋업/셀간 운송시간, 납기 등이 제공되며 하나는 튀르키예 기관차/객차 제조 사례에 기반한다. 이 데이터로 자동차 수치를 추정하지 않는다. §5 참조.

### 3.6 ML이 실제로 해결하는 문제와 못 하는 문제

Xiaoting Dong, Guangxi Wan, Peng Zeng (2025), Complex & Intelligent Systems 11, 210, https://doi.org/10.1007/s40747-025-01828-6 ; https://link.springer.com/article/10.1007/s40747-025-01828-6 . 전문의 Table 6 설명 확인. HA-DQN이 작업·기계·AGV 선택을 함께 모델링하며, LAHC 대비 mt10xyz, mt10xxxt, seti5cc에서 Cmax를 각각 12.63%, 11.29%, 10.97% 줄였다고 보고한다. 분모는 각각 LAHC의 makespan. 실제 트럭, 고정 원 장부, 분할 전후 비교가 아니다. 학습은 후보 축소 및 순위 제안에만 먼저 사용한다.

Wenda Wang, Yi Zhang, Yong Wang, Ge Pan, Yiping Feng (2025 online), International Journal of Production Research, https://doi.org/10.1080/00207543.2025.2511239 ; 코드 https://github.com/ClouDaDaDa/DFJSPT_code . 동적 flexible job shop에서 job→machine→transbot의 3단 계층으로 행동을 분리하고 모방학습을 병행한다. 저자 초록과 저장소 README에서 구조 확인. 정확한 수치표: not found. TAKT의 대응은 (출고 후보 묶음/부품)→(가능 투어)→(가능 트럭/도크)로 분리할 수 있으나 합적 및 BOM의 상호효과를 최종 공동평가해야 한다.

Sihoon Moon, Sanghoon Lee, Kyung-Joon Park (2024), Journal of Manufacturing Systems 77, 356–367, https://doi.org/10.1016/j.jmsy.2024.09.011 . 이질 그래프의 작업·기계·차량 노드를 이용한 HGS 연구에서 저자들은 규모 일반화 및 makespan 성과를 보고했다. 정량 표, 실제 자동차 도로판 적용: not found. 우리 시스템에서는 공장-품목-작지-차량-도크 그래프를 배차 후보 모델의 입력으로 검토하되, legal mask와 수량보존은 모델이 아니라 엔진이 강제해야 한다.

2021–2026의 연구가 보여주는 방향은 단순한 분할 수 최적화에서 현재 상태·미래 수요·운송자원·공정의 결합 제어로 이동하는 것이다(본 보고서의 선별 문헌 해석). 어떤 신경망도 여기서 실제 29대 판에 대한 이득을 보장하지 않는다. 학습 정책이 원 장부의 종료시점 결손을 활용하거나, 외부 주문을 버리거나, 가공 중 수량을 적재하는 경우 무조건 무효다.

## 4. 숫자로 본 손익분기: 문헌과 유도를 분리

### 4.1 출판물에서 실제 확인된 숫자와 해석

| 자료 | 보고 수치/비교 대상 | TAKT에 대한 한계 |
|---|---|---|
| Wang et al. 2025 가구 https://doi.org/10.1016/j.cie.2024.110790 | 유한 자원·셋업으로 분할 makespan 이득이 줄거나 소멸; 혼합 크기 이득. Fig.1 정확한 시간/임계치 not found | 문제와 가장 근접하지만 동일한 도로 운송, 납기, 장부가 아니다. |
| Ralfs et al. 2025 https://doi.org/10.1016/j.ejor.2025.01.020 | DRL의 평균 최적성 gap 0.08%, 소형 value iteration 비교 | 충분한 원천 재고와 추가 운송 옵션; 실제 분할 출고의 근거 수치 아님. |
| Soeffker et al. 2024 https://doi.org/10.1007/s00291-024-00747-1 | 초기 업무량 균형화의 ASSP 해 품질 평균 +10.75% | 미래 동적 요청 수락 성과, 정지비 아님. |
| Dong et al. 2025 https://doi.org/10.1007/s40747-025-01828-6 | mt10xyz에서 LAHC 대비 Cmax 12.63% 감소 | 스케줄링 알고리즘 비교, 분할의 인과효과 아님. |
| Ahn et al. 2026 https://doi.org/10.3390/systems14111336 | 공차 접근시간 감소와 총 공차 이동 +17.8%가 공존 | 유한 운반차의 국소/전체 지표 역전 사례. |
| 자동차 BMW/Skoda/Toyota/Hyundai 실제 배치 | SKU별 허용 소로트 크기, 분할 품질 승인 시간, 실제 법정 차량 운행과 연동된 break-even 데이터: not found | 임의로 20/40/60개를 운영 허용량으로 추정하지 않는다. |

위 자료에서 수치적 개선량은 각 논문 본래의 기준에만 해당한다. **2021–2026 공개 논문에서 자동차 도로 트럭의 차량수·소로트 크기·추가 운행수·조립 정지비를 함께 통제한 짝체 break-even 원시표는 not found.** 가구 사례의 정성적 반례는 있지만 다른 산업의 개선율을 자동차의 분할 손익분기로 바꿔 쓰지 않는다.

### 4.2 시간창 용량의 필요조건과 반례

직접 유도. 기간 W 내 동일 차량 v의 남은 합법 점유 가능시간 A_v(W) [틱]을 정의한다. 한 번 운송의 주행·상하차·공차 이동 등 서로소 점유가 \tau_b [트럭틱]이고 해당 창에서 끝내야 하는 운송 집합 \mathcal T(W)라면

$$
\sum_{b\in\mathcal T(W)}\tau_b\le\sum_{v\in V(W)}A_v(W)
$$

가 필요하다. 도크·차종·운전자·시간창의 적합성까지 고려하면 필요조건은 더욱 엄격해진다. 운행 종료가 창 밖이어도 되는 문제에서는 겹치는 점유 부분만 계산한다. 이 합계 조건을 만족해도 시간 순서, 특정 구간의 가용성, BOM 때문에 실패할 수 있다.

한 SKU의 승인 부분 수 q, 전체 Q, 차량 적재가능 수량 C인 단일 품목 가정에서 각 부분을 개별 발차하면

$$
n_I=\sum_{k=1}^{n}\lceil q_k/C\rceil,\qquad
n_F=\lceil Q/C\rceil,\qquad
\Delta n=n_I-n_F\ge0.
$$

합적이 허용되면 n_I는 상계이고, 추가 발차가 전혀 없을 수도 있다. 실제 혼합 적재는 질량·부피·포장·노선까지 검증한다. 예시 Q=C=120, q=20이면 A의 개별 발차는 6번 vs F 1번이다. B라는 필수 부품의 1번까지 포함하면 작지당 7번 vs 2번이다. §6의 29대 합성판에서 하루 29개 작지, 540틱 고정 근무창, \tau=128틱이면 29×floor(540/128)=116회가 하루 전체 이론적 상한. 개별 q=20은 29×7=203회가 필요하여 그날 모두 운송하는 것이 불가능하다. q=40은 116회로 상한과 같지만 실제 승인 시점 때문에 처음부터 운송할 수 없어 실제로 모자란다. 이 수치는 본 보고서 가정의 정확한 산술이지 OEM 실측이 아니다.

운송 수요가 창마다 평균적으로 초과하는 안정성 문제와 일시적으로 승인들이 몰리는 finite-horizon 문제를 구별한다. 예를 들어 일일 합계 여유가 있어도 오전의 선행 수요를 못 채우면 정지비가 발생한다. 일반 배송의 finite-fleet 전술 근거 https://doi.org/10.1287/mnsc.2021.4041 ; 제조 이동 사례 근거 https://doi.org/10.1016/j.cie.2024.110790 .

### 4.3 상류 생산능력의 제약

단위시간 p [틱/개], 캠페인 셋업 s [틱], n개의 소로트로 분리할 때 추가 기계 점유 h [틱/경계]로 가정하면

$$
T_{up}=s+pQ+(n-1)h,\quad
\mu_{up}(q)=Q/T_{up}.
$$

직접 유도. 동일 셋업의 연속 가공일 때 q가 공개 간격만 조절하고 실제 생산은 멈추지 않으면 h=0. 검사·포장 작업으로 설비가 중지되는 경우 h>0, 또는 별도 검사/포장 인력이 묶이는 경우 그 자원 점유를 따로 모델링한다. 이 질문의 엄격한 반증 기준은 상류 능력이 떨어지면 조립 장부가 개선되어도 채택하지 않는 것이다. 실제 공정별 h와 불가분 캐비티/열처리/검사/용기 제약: not found. 문헌 동기 https://doi.org/10.1016/j.engappai.2023.107729 ; https://doi.org/10.1016/j.cie.2024.110790 .

### 4.4 비용 손익분기와 원 장부

원 장부를 아래처럼 유지한다(기존 보고서 및 프로젝트 브리프).

$$
J=J_{stop}+J_{late}+J_{truck}+J_{holding}+J_{other},\quad
J_{late}=\sum_{j:C_j\le H}r_j^{late}Q_j(C_j-d_j)^+.
$$

$$
OTIF=\frac{\#\{j:d_j\in[0,H],\, C_j\le d_j\}}
{\#\{j:d_j\in[0,H]\}}.
$$

단위 지각 요율 r [G/(개·틱)], 정지 요율 [G/(공장·틱)]. 현행 엔진 정확한 경계(0/H 포함 여부)는 원 코드와 같게 유지한다. 아래 실험은 모든 납기가 H 내부이다. 조립 배치마다 별도 작지를 만들어 분모나 지각 부과 횟수를 늘리지 않는다.

두 정책 F,I의 차(원 장부)를 \Delta J=J_I-J_F로 보고하며, 정지비/지각비 절감이 기타 증가비를 초과할 때 \Delta J<0이다. 동일 작지의 미종료로 지각비를 회피하는 경우는 채택하지 않는다. 별도 진단:

$$
L_H^{diag}=\sum_{j:C_j>H\text{ 또는 미종료}}r_j^{late}Q_j(H-d_j)^+ .
$$

이는 H까지 이미 발생한 지각을 표시하는 하한형 진단이지 기존 장부의 수정이나 실제 최종 지각의 추정이 아니다. 내부 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

§6 합성29, h=0, L=60, q=60, I vs F 기준의 직접 계산: 정지 217틱 감소, 지각비 130,200 G 감소, 추가 203회×128=25,984 트럭틱, 재고 적분 증가 239,400 개·틱. 총 정지+지각 절감=151,900 G, 재고비 추가=4,788 G, 변동 차량비 3×25,984=77,952 G. 순 절감 69,160 G이다. 이 **같은 경로를 고정**한 비용률의 사후 손익분기점

$$
c^*=(151900-4788)/25984\approx5.66\ {\rm G/truck\ tick}.
$$

추가로 계측되는 별도 기회비용이 있고 이미 원 장부 차이에 포함되지 않았다면 여유는 약 2.66 G/트럭틱이다. 이는 3 G의 가상 요율을 쓰는 합성판의 민감도이며 실제 29대의 한계가격이나 재최적화된 결과가 아니다. 단가를 바꾸면 최적 발차가 달라질 수 있기 때문에 이 임계값은 이 두 경로에 대해서만 성립한다.

## 5. 신규 공개 인스턴스 및 실행 코드 후보

기존 보고서에 있는 ScheduleOpt Y형 job-shop, ALSP, kennedy94/FJS, OR-Tools, SimPy의 일반 자료는 되풀이하지 않고 아래를 추가한다. 공개는 내려받기 가능함을 의미하고, 이번 조사에서 설치 및 논문 수치 재현까지 완료했다는 의미는 아니다.

| 자료와 URL | 실제 확인한 데이터/코드 | 추가해야 하는 것 |
|---|---|---|
| Lan et al. 2024, MIT, https://github.com/leonlan/dynamic-dispatch-waves | README, instances, data, ddwp, configs, experiments, PyVRP dispatch-window 확장. 2024-03-19 archive. | 다중 BOM·고정 외부수요·유한 트럭/법·공정완료를 연결. |
| EURO Meets NeurIPS 2022 VRP https://ortec.github.io/euro-neurips-vrp-2022/ | 정적 및 동적 VRPTW 대회 데이터/환경의 공개 안내 | 생산·조립과 분할 단위 검증이 아님. |
| W. Wang et al. 2025 https://github.com/ClouDaDaDa/DFJSPT_code | GPL-3.0, DFJSPT 폴더, 데이터 생성기·Hurink 데이터·규칙 환경·학습·테스트 및 radar/microwave 사례 코드 안내 | 도로 트럭과 BOM, 합적, 현 장부. GPL 적용범위 검토 전에 그대로 제품에 삽입하지 않음. |
| Ponsich, Hatami, Berengué, Carbonell (2025 데이터), CORA.RDR, https://doi.org/10.34810/data2426 ; https://b2find.eudat.eu/dataset/68e9c131-0d0d-5c94-86b7-e6dd559462a3 | CC0 1.0 메타데이터; 작업/기계/AGV 수, 가공시간, 이동 행렬, 순서 의존 셋업. 관련 CIE52 proceedings 2026 https://hdl.handle.net/2117/462882 (본문 접근 제한). | 조립 DAG, 가공 로트 크기, 차량 kg/m³/슬롯과 법 제약은 별도. 실제 파일 실행: not found. |
| Deliktaş et al. 2024, Data in Brief https://doi.org/10.1016/j.dib.2023.109946 ; https://data.mendeley.com/datasets/rtzby7pv7m/1 | 공개 43개 인스턴스와 해, 셀간 운송 및 순서 의존 셋업. | 유한 트럭을 직접 모델링하는지는 메타데이터만으로 단정 못 함. BOM, 실제 판 장부 추가. |
| Dataset-for-DFJSPT https://github.com/jiaoxiaobao/Dataset-for-DFJSPT | DataSet, DataSet_txt.7z 및 동적 유연 작업장+운송 자원 데이터 설명. | 전체 솔버, 허용 라이선스, 구체적 원 논문 서지 확인: not found. |

기존 보고서의 공개 assembly instances(Y형 작업 선행)와 위의 운송/셋업 데이터를 연결하려는 경우 원본을 변형한 새 합성 benchmark라고 명시한다. 하나의 공개 benchmark가 실제 자동차 조립 선행, lot streaming, 유한 이질 도로 트럭, 운전자 법, 도크, 기존 TAKT 장부를 모두 포함한다는 근거: not found.

Lan 저장소의 README에 따라 재현 명령을 확인했다(실행하지 않음).

~~~bash
git clone https://github.com/leonlan/dynamic-dispatch-waves.git
cd dynamic-dispatch-waves
poetry install
poetry run benchmark instances/hg/C1_10_1.txt \
  --env_seed 1 --num_requests_per_epoch 75 75 75 75 75 75 75 75 \
  --sampling_method TW2 --agent_config_loc configs/icd-hamming-distance.toml \
  --epoch_tlim 5 --strategy_tlim 3
~~~

Python 3.9+, Poetry 1.2+, C++20이 README 요구사항이다. 아카이브 상태 때문에 최신 종속성 호환은 재검증해야 한다. 코드 URL: https://github.com/leonlan/dynamic-dispatch-waves . 이 실험은 논문의 동적 차량경로 재현용으로만 사용한다.

## 6. 직접 실행한 새로운 합성 실험: BOM 상대부품의 운송권 경쟁

### 6.1 목적과 가정

기존 보고서의 균등 분할/합적 모형과 달리 이번에는 A만 소로트로 나누고 B는 변하지 않는 대조재로 둔다. A와 B가 모두 필요한 조립에서 조기 공개된 A가 먼저 차량을 차지하는가, B의 운송을 확인하고 A를 합적할 때 악화를 피할 수 있는가를 시험한다. 이것은 전체 TAKT 엔진의 대체물이 아니다.

| 요소 | 값(본 보고서의 합성 가정; 외부 실측 아님) |
|---|---|
| 시간 | H=24,780틱, 30초/틱, 하루 2,880틱. 운송일 0,1,2,3,4,7,8; 매일 시작부터 540틱의 고정 근무창. |
| 규모 | 작은 망: 상류 A/B 공급원 각 1, 조립 1, 트럭 1. 합성29: 상류 A/B 공급원 쌍 29, 조립 29, 공유 트럭 29. 한 허브에 생산 출고구역이 인접, 모든 트럭 허브 출발·복귀. |
| 외부 작지 | 각 조립처·각 운송일마다 Q=120 완제품 주문 1건. 납기는 r+400+(j mod 3)×20틱. 모든 팔 동일. 작은 망 7작지/840개; 합성29 203작지/24,360개. |
| BOM | A/B 각 1개/완제품, 조립 착수 배치 20개, 가공시간 35틱/배치. 최초 재고 0. 선입작지 처리, 작지 간 동일 품목 재고 사용. |
| 상류 | A의 승인 시각 r+12+2q(k+1)+hk, k=0..Q/q-1. B는 항상 120개, r+100+(j mod 3)×40틱 승인. 상류 원자재·검사·포장 자원은 충분하며 A/B는 독립 처리. |
| 수량 및 셋업 스윕 | q ∈ {120,60,40,20} 개; 승인 용기 20개 단위라고 가정. h ∈ {0,4,12} 틱/추가 경계. 생산 수량과 캠페인 셋업 12틱은 고정. 실제 SKU 허용 q/h: not found. |
| 운송 | 차 용량 120개(이 합성품의 kg/m³/슬롯 모두 만족한다고 가정), 한 투어 한 목적지·한 SKU, L ∈ {10,30,60} 틱 편도, 상·하차 4틱씩, 총 점유 2L+8틱. FIFO 대기, 근무창에 왕복 완료해야 함. |
| 법 | 법적 위반을 피하기 위해 더 좁은 공통 근무창을 적용한다. 연속·일일 운전이 540틱 이하, 일간 휴식 최소 2,340틱, 5·6일 휴무로 연속 45시간 이상 휴식. 주간 운전 56h 미만. 처음과 끝의 외부 근무가 없다고 가정. |
| 비용 | 기존 장부의 형식 유지: 100 G/정지틱, 5 G/(개·지각틱), 0.5 G/(보유 차량·틱) 고정 및 3 G/점유 트럭틱 변동 합성 차량비(임금·연료·감가의 대용), 0.02 G/(개·틱) 원천/조립 재고비. 별도 통행료 등은 합성에서 0. |
| 동일성 | q/h/L 조건마다 F, I, W 비교; h와 L 스트레스는 각 대조에서 동일한 물리적 입력. 기준은 q=120,h=0,F. 외부 주문과 모든 차량/운송일·시간창·비용률을 유지. |

EU 법령의 일반 기준 및 예외는 https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en . 실제 판에서 법 규칙을 이 합성 근무창으로 대체하라는 제안은 아니다. 코드가 강제하는 것은 위 합성창에 왕복 완료, 단일 차 동시 사용 금지 및 적재량이다. 시간창으로 휴게·휴식 및 주간 조건을 보수적으로 제한한 것이지, 실제 국가별 모든 노동/중량/운행 제약을 검증하는 법규 엔진이 아니다. 실제 영업차량과 운전자 교대·허브 도크·도로 네트워크·중량 데이터: not found.

### 6.2 팔과 계산 절차

- F(q,h,L): 같은 물리적 A 부분 완료 시각이지만 전체 A 승인 후 Q를 출고 후보로 공개한다. FIFO로 발차. 기준 F(120,0,L)와 F(q,h,L)의 비교는 추가 셋업 및 분할 재고 적분의 효과를 보인다.
- I(q,h,L): 승인 A 소로트마다 별도 운송 요청, 개별 FIFO로 가능한 순간에 발차한다. B는 기존처럼 1회. 현재 공개된 화물이 법과 용량을 만족하면 보류하지 않는 부정 대조다.
- W(q,h,L): A의 해당 작지 B가 이미 발차 배정되었거나 A가 전량 승인된 경우에만 A를 후보로 둔다. B를 우선하고, 동일 생산 작지·목적지·SKU의 현재 승인 A끼리 최대 120개까지 합적한다. 새 외부수요 또는 미래 미승인 A를 미리 적재하지 않는다.

W는 상대부품 확인, B 우선순위 및 합적의 세 변화가 결합된 명시적인 별도 정책이다. W의 성과를 오직 hold의 효과라고 주장하지 않는다. 실제 판에서는 각각 ablation이 필요하다. W 또한 너무 보수적이거나 B가 장시간 부족하면 실패할 수 있다. 세 팔 모두 동일 요구수량을 투입하고, 배송 미완료는 결과로 남긴다. FIFO ties는 공개시각/일/조립처ID/SKU/수량 순의 결정론적 순서. 운송·생산·조립의 사건을 결합한 단순 Python 모형을 실행했다. 조립은 운송 결과의 후처리로 계산하며 배차가 조립의 새 사건에 피드백 받는 실제 폐루프 엔진은 아니다.

### 6.3 전체 장부 스윕: 작은 망

아래 표는 실제 실행 결과를 G 단위 정수로 반올림한 것이다. 셀 F / I / W는 각각 해당 L의 고정 기준 F(120,0,L) 대비 \Delta J이다. 음수가 개선, 양수가 악화. q=120 기준은 각 L에서 0. 전체 H와 7작지를 유지했다. 기준 장부는 L=10: 544,194; L=30: 643,874; L=60: 793,394 G. 모든 기준 작지 완료. h>0인 모든 q<120은 상류 능력 감소로 엄격 채택 기준에 실패하며 음수도 채택하지 않는다.

| h(틱) | L(틱) | q=60 F/I/W | q=40 F/I/W | q=20 F/I/W |
|---:|---:|---:|---:|---:|
| 0 | 10 | 1008 / -411684 / -411684 | 1344 / -430315 / -424446 | 1680 / -428215 / -422934 |
| 0 | 30 | 1008 / -411986 / -411986 | 1344 / -449691 / -410222 | 1680 / 169445 / -409886 |
| 0 | 60 | 1008 / -1624 / -1624 | 1344 / 14490932 / -114374 | 1680 / 15612667 / -114038 |
| 4 | 10 | 20709 / -408850 / -408850 | 40746 / -430382 / -424514 | 100184 / -425449 / -423102 |
| 4 | 30 | 20709 / -412020 / -412020 | 40746 / -449758 / -410290 | 100184 / 169277 / -410054 |
| 4 | 60 | 20709 / -1658 / -1658 | 40746 / 14490865 / -114442 | 100184 / 15612499 / -114206 |
| 12 | 10 | 60110 / -403183 / -403183 | 119549 / -419138 / -418958 | 297192 / -417155 / -417088 |
| 12 | 30 | 60110 / -412087 / -412087 | 119549 / -449893 / -410424 | 297192 / 168353 / -266700 |
| 12 | 60 | 60110 / -1725 / -1725 | 119549 / 14490730 / -114576 | 297192 / 15609747 / -114542 |

h=0,L=30,q=20,I에서는 첫 조립 착수가 기준 290틱보다 226틱으로 빨라지지만 총 정지틱 2,030→2,261, 투어 14→49, 비용 +169,445 G이다. 조기 착수만으로 성공이라 볼 수 없다는 반례. W에서는 28투어, 총 정지 1,442틱, 비용 -409,886 G. L=60,q=40,I는 7건 중 6건 완료, W는 7건 완료. 미완료는 실패이며 잔여 지각 진단을 별도로 기록했다.

### 6.4 전체 장부 스윕: 합성 29대 판

동일 구조의 29개 조립처에 공유차 29대, 203작지를 고정하고 위 스윕을 실행했다. 기준 장부 L=10: 13,410,810; L=30: 16,301,530; L=60: 23,913,520.4 G. 기준 203개 모두 완료. 기준 OTIF는 모든 L에서 0/203이며 납기가 빠르게 설정된 합성 스트레스 모형임을 의미한다. 실제 자동차 OTIF 추정치는 아니다.

| h(틱) | L(틱) | q=60 F/I/W | q=40 F/I/W | q=20 F/I/W |
|---:|---:|---:|---:|---:|
| 0 | 10 | 29232 / -9268801 / -9355690 | 38976 / -9452229 / -9518673 | 48720 / -9244609 / -9556893 |
| 0 | 30 | 29232 / -9354974 / -10222694 | 38976 / -8849915 / -9005657 | 48720 / 6678448 / -9300026 |
| 0 | 60 | 29232 / -69160 / -2184000 | 38976 / 417313178 / -2000208 | 48720 / 450967246 / 1779658 |
| 4 | 10 | 600555 / -9241103 / -9302188 | 1181622 / -9427768 / -9436868 | 2905336 / -9419676 / -9690290 |
| 4 | 30 | 600555 / -9344479 / -10212199 | 1181622 / -8606786 / -8872175 | 2905336 / 4928235 / -9136809 |
| 4 | 60 | 225602 / -70134 / -2184974 | 431715 / 417311230 / -2002157 | 1227912 / 450878509 / -1971144 |
| 12 | 10 | 1743202 / -9185708 / -9195183 | 3466915 / -9471459 / -9469096 | 8618568 / -9395876 / -9412340 |
| 12 | 30 | 1743202 / -9205890 / -10073610 | 3466915 / -10820824 / -9678721 | 8618568 / 4903349 / -5846792 |
| 12 | 60 | 618341 / -72083 / -763672 | 1611882 / 417291271 / -1981862 | 5342658 / 450812384 / 2277654 |

h=0의 대표 지표 원값(전부 직접 계산):

| L | q/팔 | 정지 공장틱 | 투어 | 완료/203 | 정시/203 | J(G) | 미종료 지각 진단(G) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 30 | 120/F | 58870 | 406 | 203 | 0 | 16301530.0 | 0 |
| 30 | 20/I | 68026 | 1421 | 203 | 0 | 22979978.0 | 0 |
| 30 | 20/W | 44653 | 749 | 203 | 105 | 7001503.6 | 0 |
| 60 | 120/F | 69608 | 406 | 203 | 0 | 23913520.4 | 0 |
| 60 | 60/I | 69391 | 609 | 203 | 0 | 23844360.4 | 0 |
| 60 | 60/W | 66458 | 476 | 203 | 0 | 21729520.4 | 0 |
| 60 | 40/I | 678020 | 783 | 174 | 0 | 441226698.8 | 22980000 |
| 60 | 40/W | 66668 | 546 | 203 | 0 | 21913312.4 | 0 |
| 60 | 20/I | 695275 | 783 | 87 | 0 | 474880766.8 | 593040000 |
| 60 | 20/W | 72023 | 546 | 203 | 0 | 25693178.0 | 0 |

결과 해석:
- 29대 판 L=30,q=20,I는 모든 주문을 완료해도 전체 장부가 악화한다. W는 투어를 1,421→749로 줄이고 정지를 개선한다. OTIF 105/203는 합성 기준의 극단적으로 낮은 정시율과 대비되는 수치이지 실제 개선 예측이 아니다.
- 29대 L=60,q=40,I에서 미완료 29건, q=20,I에서 미완료 116건. 둘 다 즉시 기각. 마지막 *완료된* 작지의 Cmax만 보면 오히려 작아질 수 있다(각각 23,178, 20,391 vs 기준 23,626). 미완료가 있는 Cmax를 완료 성과로 해석하지 않는다.
- W도 만능이 아니다. L=60,q=20,W는 첫 착수 평균 301.5틱(기준 342.9)으로 개선되지만 정지는 +2,415 공장틱, 원 장부 +1,779,657.6 G이다. 전량 완료/법적 합성창 충족에도 반증된다.
- 상류 가공능력은 h=0일 때 A 120/252 개/틱. h=4이면 q=60/40/20에 대해 120/256,120/260,120/272; h=12이면 120/264,120/276,120/312. 모두 h=0보다 작다. 따라서 h>0 팔이 장부상 큰 이득을 보여도 본 질문의 엄격 기준에 실패한다.

이 표의 모든 값은 아래 독립 코드의 실행 결과이다. 결정론적 계산이므로 CI, paired seed의 확률적 개선량, 실제 판의 모델 타당성: not found. 모든 팔에서 수요 총량 동일, 양품 승인 전 픽업 없음, 초과 적재 없음, 같은 차량 동시 사용 없음, 재고 적분 비음성을 검사했다. 이 코드에서 법규는 고정 근무창으로 보수화했고 생산 수요로부터 실시간 dispatch 피드백·공장 공용 도크·개별 운전자 배치·다품목 혼합적재·교통 변동·상류 투입품 부족은 생략했다. 실제 엔진과 법/원가/재고 장부의 수치 동등성을 주장하지 않는다.

### 6.5 실행 재현 코드(외부 패키지 없음)

다음은 실행한 Python 모형이다. 실행 시 모든 2규모×3h×3L×3q×3팔 및 기준 결과가 출력된다. 수치는 §6.1의 가정이다.

~~~python
from collections import defaultdict, deque
import heapq
H=24780; DAYS=(0,1,2,3,4,7,8); DAY=2880; SHIFT=540
Q=120; B=20; P=35

def run(N,V,q,h,L,mode):
    req=[]; prod=defaultdict(list); demand=defaultdict(list)
    for day in DAYS:
        r=day*DAY
        for j in range(N):
            d=r+400+(j%3)*20; demand[j].append((r,d))
            rb=r+100+(j%3)*40
            req.append((rb,day,j,1,Q)); prod[j,1].append((rb,Q))
            times=[r+12+2*q*(k+1)+h*k for k in range(Q//q)]
            for t in times:
                prod[j,0].append((t,q))
                if mode!='F': req.append((t,day,j,0,q))
            if mode=='F': req.append((times[-1],day,j,0,Q))
    req.sort(); ix=0; pending=[]; sentB=set()
    pick=defaultdict(list); arr=defaultdict(list)
    trips=0; tau=2*L+8
    for day in DAYS:
        t=day*DAY; stop=t+SHIFT
        fleet=[t]*V; heapq.heapify(fleet)
        while t+tau<=stop:
            t=max(t,fleet[0])
            if t+tau>stop: break
            while ix<len(req) and req[ix][0]<=t:
                pending.append(req[ix]); ix+=1
            if mode=='W':
                amounts=defaultdict(int)
                for e in pending: amounts[e[1:4]]+=e[4]
                eligible=[(0 if e[3]==1 else 1,e,k)
                          for k,e in enumerate(pending)
                          if e[3]==1 or (e[1],e[2]) in sentB
                          or amounts[e[1:4]]==Q]
                k=min(eligible)[2] if eligible else None
            else:
                k=min(range(len(pending)),key=lambda k:pending[k]) if pending else None
            if k is None:
                if ix==len(req) or req[ix][0]+tau>stop: break
                t=max(t+1,req[ix][0]); continue
            e=pending.pop(k); _,dd,j,i,z=e
            if mode=='W':
                rest=[]
                for f in pending:
                    if f[1:4]==e[1:4] and z+f[4]<=Q: z+=f[4]
                    else: rest.append(f)
                pending=rest
            if i==1: sentB.add((dd,j))
            assert 0<z<=Q
            pick[j,i].append((t+4,z))
            arr[j,i].append((t+L+8,z))
            heapq.heapreplace(fleet,t+tau); trips+=1
    idle=late=done=ontime=hold=rem=terminal=0; first=[]; cmax=0
    area=lambda ev:sum(z*max(0,H-t) for t,z in ev)
    for j in range(N):
        a=[deque(sorted(arr[j,i])) for i in (0,1)]
        inv=[0,0]; cons=[[],[]]; cursor=0
        for r,d in demand[j]:
            t=max(r,cursor); n=0
            while t<H and n<Q:
                for i in (0,1):
                    while a[i] and a[i][0][0]<=t:
                        inv[i]+=a[i].popleft()[1]
                if min(inv)>=B:
                    if n==0: first.append(t-r)
                    for i in (0,1):
                        inv[i]-=B; cons[i].append((t,B))
                    t+=P; n+=B
                else:
                    nxt=min([H]+[x[0][0] for x in a if x])
                    assert nxt>t
                    idle+=nxt-t; t=nxt
            cursor=t
            if n==Q and t<=H:
                done+=1; ontime+=t<=d
                late+=Q*5*max(0,t-d); cmax=max(cmax,t)
            else: terminal+=Q*5*max(0,H-d)
        for i in (0,1):
            hp=area(prod[j,i])-area(pick[j,i])
            hd=area(arr[j,i])-area(cons[i])
            assert min(hp,hd)>=0
            hold+=hp+hd
            rem+=sum(z for _,z in prod[j,i])-sum(z for _,z in cons[i])
            assert rem>=0
    assert trips*tau<=V*len(DAYS)*SHIFT
    cost=100*idle+late+0.5*V*H+3*trips*tau+0.02*hold
    return dict(idle=idle,late=late,trip=trips,hold=hold,
                done=done,on=ontime,terminal=terminal,cmax=cmax,
                first=round(sum(first)/len(first),1) if first else None,
                up=252+(Q//q-1)*h,remain=rem,J=round(cost,2))

for N in (1,29):
    for h in (0,4,12):
        for L in (10,30,60):
            b=run(N,N,120,0,L,'F')
            print(N,h,L,'baseline',b)
            for q in (60,40,20):
                for m in ('F','I','W'):
                    x=run(N,N,q,h,L,m)
                    print(q,m,x,round(x['J']-b['J'],2))
~~~

first는 첫 착수가 있는 작지에 한한 평균이며 미착수 작지의 대기를 평균에서 제외하므로 단독 판정 지표로 부적합하다. cmax는 완료된 작지만의 마지막 종료시각. remain은 생산된 부품에서 착수 소비된 부품을 뺀 값. 종료 시 가공 중 완제품은 소비 시점에 재고에서 이미 빠질 수 있으므로 단순 remain만으로 완료 여부를 판정하지 않는다. 실행 원자료의 모든 수치는 코드와 같은 파라미터로 재현할 수 있다.

## 7. 통계와 실제 판에 적용하는 검증 계약

### 7.1 2021–2026의 통계적 진전

Gregory Keslin, Barry L. Nelson, Bernardo Pagnoncelli, Matthew Plumlee, Hamed Rahimian (2024 online; Operations Research 73(5), 2695–2707), https://doi.org/10.1287/opre.2023.0378 . 공변량에 따라 대안 순위를 오프라인으로 학습하고 관찰된 맥락에서 분류해 선택하는 ranking and contextual selection을 연구한다. 정해진 조건에서 좋은 선택 확률과 최적성 gap 상계의 보장을 유도한다. 우리에게 의미하는 것은 모든 품목/시간창에 한 소로트 크기를 고정하기보다, 맥락별 후보의 성과를 비교할 수 있다는 것이다. 그 보장을 우리 비정상·정수·법적 게이트에 자동 적용하지 않는다.

Dongyang Li, Ek Peng Chew, Haobin Li, Enver Yücesan, Chun-Hung Chen (2026), EJOR 328(3), 862–876, https://doi.org/10.1016/j.ejor.2025.08.042 . 이차 평균함수 구조를 가정한 Bayesian simulation budget allocation과 맥락별 최선 대안 선택을 제안한다. 수치 실험에서 기존 알고리즘 대비 성과를 보고하지만 정확한 효과 표 및 자동차 데이터: not found. 불연속적인 BOM, 정수 운송 및 법 휴게 때문에 단일 이차곡선을 무리하게 외삽하지 않는다.

Di Wu, Yuhao Wang, Enlu Zhou (2024 권호, online 2022), Operations Research 72(2), 781–795, https://doi.org/10.1287/opre.2022.2375 . 입력 불확실성까지 고려한 data-driven ranking and selection 연구이다. 우리 경우 고장/이동시간 분포와 SKU별 q/h 허용 범위 추정이 불확실하면 시드 차이만으로 이를 모두 포착할 수 없다는 연구 동기다.

기초 통계: Barry L. Nelson & Frank J. Matejcik (1995), Management Science 41(12), 1935–1945, https://doi.org/10.1287/mnsc.41.12.1935 . 공통 난수를 이용한 선택 및 다중비교 절차. 이 자료는 2021–2026의 진전으로 세지 않고 실험 원리의 근거로만 둔다.

### 7.2 실제 기준판 재실행에 필요한 고정 정보

다음은 연구 제안이며 actual board의 실행 결과가 아니다. 실제 엔진 commit, board hash, seed별 외생 사건 목록/난수 스트림, 초기 재고, 전체 작지 목록과 납기, 실제 법 게이트, 품목별 승인 크기·셋업 및 도크 시간, 원 판정 계약의 margin과 통계 방법을 먼저 봉인한다. 실제 값: not found. 내부 계약 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

계측 추가가 기존 동작을 변경하지 않아야 한다. 승인량과 ETA를 구별하고 (plant,item,qty,approvalTick,packUnit,parentWorkOrder,releaseId,reserveId,truckId,dockId,BOMDeficit) 및 차량의 도착·업무·법 상태를 기록한다. 주요 계측은 물량 증가보다 **첫 착수까지 필요한 마지막 부족 부품**이다.

### 7.3 시험 팔: W의 결합 효과를 분해

| 팔 | 공개 | 발차/합적 | 목적 |
|---|---|---|---|
| A | 현행 | 기존 투어·기존 배차 | 실제 기준 |
| A2 | 동일 물리 분할을 기록하되 부모 로트 승인 뒤 공개 | 기존 | 추가 셋업/재고만 비교 |
| I0 | 부분 승인 직후 | 기존 배차 그대로 | 출고 후보의 정보 가치 |
| I1 | 부분 승인 직후 | 개별 즉시 운송 요청 | 운송과잉 부정 대조 |
| M | 부분 승인 직후 | 기존 허용 투어에서만 합적, 기존 순위 유지 | 운송 횟수 변화 |
| G | 부분 승인 직후 | 상대 필수 부품·납기 여유 기반 보류, 합적 및 순위는 동일 | 순수 출발 보류 |
| P | 부분 승인 직후 | 상대 부품 우선순위 변경만 | 경쟁 화물 순위 |
| W | 부분 승인 직후 | M+G+P | 상호작용 |
| S (별도) | 부분 승인 직후 | 시나리오 do/hold 및 차량시간 기회비용으로 후보 평가 | 장부 기반 제어 고도화 |

A→A2와 A2→I0 및 I0→M/G/P가 중요한 독립 대조다. W의 합성 결과를 I0나 G 단독 효과라고 해석하지 않는다. 외부 수요, 차량수 29, 납기, 원 장부/OTIF, 법, 빈 복귀 및 기타 기존 레버를 유지한다. 일부 실제 계약과 상충하는 부정 대조 팔은 안전 법 게이트 안에서 연구로만 실행한다.

q 집합은 SKU별 독립 승인·포장·운송 적합성에 따라 만들고, q=120/60/40/20은 본 합성 사례에만 사용한다. 실제 상류 h, 도크·왕복시간 및 시간창은 측정 범위에서 스윕한다. 한 팔에서 교통 시나리오가 달라지면 다른 팔도 같은 외생 교통 시나리오를 사용한다. 독립 seed에서 최종 검증하며, 실제 판의 법 상태를 합성 shift로 바꾸지 않는다.

### 7.4 다중 후보, paired 통계 및 맥락별 채택

실제 seed s마다 A와 후보 b의 동일 외생 사건을 사용하고 차이 D_{bs}=J_{bs}-J_{As}, E_{bs}=OTIF_{bs}-OTIF_{As} [pp로 변환 보고]를 기록한다.

$$
\bar D_b=\frac1n\sum_s D_{bs},\quad
s^2_{D_b}=\frac1{n-1}\sum_s(D_{bs}-\bar D_b)^2.
$$

독립 seed 쌍 간 분포의 평균에 대한 t 구간을 쓸 조건이 맞고 계약이 허용하면

$$
\bar D_b\pm t_{n-1,1-\alpha/2}s_{D_b}/\sqrt n.
$$

공통 난수로 얻는 차이 분산은 Var(J_b)+Var(J_A)-2Cov(J_b,J_A)이며 양의 공분산일 때 정밀도가 개선된다. 동일 seed 번호를 줘도 분기에서 RNG 호출이 달라지는 문제를 해결하기 위해 외생 이벤트별 독립 키/고정 시나리오를 권고한다. 근거: Nelson & Matejcik https://doi.org/10.1287/mnsc.41.12.1935 ; 내부 같은 시드 계약 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

동일 seed에서 k개 q/문턱을 모두 비교하며 유리한 것만 고를 때 단일 후보 95% 구간을 선택 후 그대로 사용하지 않는다. 예를 들어 탐색과 독립 확인 표본을 분리하고, 필요하면 Bonferroni 수준 \alpha/k의 비교를 사전 지정한다. 여기서 k는 확인 대상으로 등록한 비교 수이며 여러 지표에 대한 동시 보장이 필요하면 지표 수도 포함한다. 실제 기존 판정 계약의 표본수와 비용·정시율 margin 값: not found. 2026 contextual 선택 문헌은 탐색 단계의 보조 수단이지 판정 계약을 바꾸는 권한이 아니다. https://doi.org/10.1287/opre.2023.0378 ; https://doi.org/10.1016/j.ejor.2025.08.042 .

맥락 후보 c=(품목/포장, BOM 결품까지 여유, 다음 투어 예상 적재 여유, 도크 대기, 가용차량 위치·법상 잔여시간, h)는 합법적이고 물리적으로 관측 가능해야 한다. q^*(c) 추정이 실패하거나 불확실하면 기존 정책을 유지하는 fallback을 둔다. 새로운 q를 미래 seed를 보고 소급 선택하지 않는다. 동일 경계의 다양한 공장과 시간창을 독립 검증한다.

### 7.5 기각 기준

1. 부모 작지 수·총수량·납기·초기상태·기존 엔진 법/품질/BOM/적재/도크 제약 또는 ledger 정의가 다르면 비교 무효.
2. 신규 법 위반, blocked/미종료 증가, 물질보존 불일치, 미승인품 상차, 상류 능력 저하는 기각.
3. 첫 출고/착수는 빨라졌어도 조립 자재 부족 정지틱이 줄지 않으면 가설 반증. 전체 장부가 악화하거나 추가 비용이 절감을 상쇄하면 기각.
4. 원 OTIF, 원 장부와 현행 프로젝트의 paired 판정 계약을 모두 만족해야 한다. 종료 지각 진단은 따로 제시하며 누락에 기대는 개선은 기각.
5. 시드 및 SKU/공장 조건별 효과가 갈리면 고정 q의 일반화는 보류. 맥락별 정책을 재검증하되 특정 공장이나 상류의 희생을 숨기지 않는다.

1–4는 사용자 요구와 프로젝트 내부 계약을 구체화한 제안이며 5는 맥락별 선택 문헌의 이동 제안이다. 실제 판의 결과: not found.

## 8. 최종 증거 판정 및 남은 한계

이웃 산업에서는 생산 완료 정보의 활용, 차량의 적절한 배치, 발차 보류/합적, 미래 용량의 가치, 계층형 후보 선택을 함께 연구한다. 하지만 각 분야의 자원·수요·비용·법적 제약이 다르다. 본 조사에서 새 문헌의 quantitative 결과를 확인했지만 그것은 각 연구의 원래 지표에 한정된다. 직접 계산한 합성 반례에서는 생산 능력 손실 없이도 작은 소로트의 즉시 개별 운송이 실패했다. 또 B 우선·A 보류·합적을 결합한 W도 긴 이동시간과 q=20에서 실패했다. 따라서 분할 공개가 가능하면 항상 이득이라는 정책 명제는 거짓이며, 실제 최적 정책의 실행 가능 집합에 대한 포함 관계와 혼동해서는 안 된다.

실제 29대 EU-LEIPZIG를 비롯한 각 OEM 기반 판의 분할 운송 실험 결과·원자료·공정별 승인 포장 규격·상류 h·실제 법 전체 상태·정확한 판정 margin: not found. 기존 세 논문의 full-text PDF와 차량별 raw 데이터: not found. 일부 추가 문헌도 출판사 접근 제한 때문에 초록 또는 검색 노출 본문만 확인했다. 공개 외부 코드의 실제 설치 및 원 논문 수치 재현: not found. 이번 실험은 결정론적이며 원 판의 다중 시드 통계적 결과를 주장하지 않는다. W의 구성 요소는 결합되어 있으므로 그 효과의 분리는 실제 검증 팔의 과제이다. 모든 수치적 사례에서 물리적 수량/시간 및 가상 요율을 명시했으나 실제 OEM 운송수단의 제약은 측정 없이는 알 수 없다.

판정: **연구 가설 유지, 실제 채택 보류.** 먼저 물리적으로 승인된 부분을 배차 후보로 노출하는 비행동 계측, 기존 배차 그대로 I0, M/G/P 분해, 실제 원 장부 기준의 W/S 순서로 검증하는 것을 권고한다.

## 9. 이 시각에서 바뀌는 우리 판의 권고 → 출처

| 이웃 분야로 인해 달라지는 권고 | 이를 뒷받침하는 원 출처 |
|---|---|
| 출고 가능과 실제 발차를 분리하고 보류를 정식 행동으로 둔다. | Lan et al. 2024 https://doi.org/10.1287/trsc.2023.0111 ; Ralfs et al. 2025 https://doi.org/10.1016/j.ejor.2025.01.020 |
| 부분 공개만이 아니라 BOM 상대 부품과 차량·도크 용량을 확인한다. M/G/P를 분리하여 검증한다. | Cheng et al. 2024 https://doi.org/10.1016/j.engappai.2023.107729 ; Soeffker et al. 2024 https://doi.org/10.1007/s00291-024-00747-1 ; 본 보고서 §2,6 직접 계산 |
| 차량시간은 시간창·위치·차종의 기회비용으로 진단하되 원 장부에 중복 부과하지 않는다. | Fleckenstein et al. 2025 https://doi.org/10.1287/trsc.2024.0644 ; Soman & Patil https://doi.org/10.1016/j.eswa.2023.120862 |
| 조기 착수/픽업 대기만 평가하지 말고 전체 차량 업무량·정지·종료 부족을 확인한다. 예측 자체의 추가 효과도 ablation한다. | Ahn et al. 2026 https://doi.org/10.3390/systems14111336 ; Wang et al. 2025 https://doi.org/10.1016/j.cie.2024.110790 |
| 공개 DDWP 및 AGV benchmark에서 발차 보류와 유한자원 동작을 독립 검증한다. | https://github.com/leonlan/dynamic-dispatch-waves ; https://github.com/ClouDaDaDa/DFJSPT_code ; https://doi.org/10.34810/data2426 ; https://data.mendeley.com/datasets/rtzby7pv7m/1 |
| ML은 합법 후보 순위와 시나리오 축소부터 적용, q는 맥락별 탐색 후 독립 seed로 확인한다. | Dong et al. 2025 https://doi.org/10.1007/s40747-025-01828-6 ; Keslin et al. https://doi.org/10.1287/opre.2023.0378 ; Li et al. 2026 https://doi.org/10.1016/j.ejor.2025.08.042 |
| 수요·법·원 장부·상류 능력을 보존하며 실제 29대 판에서 최종 반증. 합성 결과로 채택 금지. | 내부 기준 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; Nelson & Matejcik https://doi.org/10.1287/mnsc.41.12.1935 ; 본 보고서 §6–7 |
