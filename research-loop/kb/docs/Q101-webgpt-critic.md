---
id: Q101-webgpt-critic
question_id: Q101
domain: logistics
source: webgpt-critic
title: 수요 사전 통보와 예측 오차의 분리
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 예측 오차 크기 레버 없음
---
# Q101 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 배송까지 남은 시간별 예측오차 모델링 — 반증, 실패 조건 및 채택 기각 기준

조사일: 2026-11-29. 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이터. 질문은 배송까지 남은 시간에 따라 수요 예측오차 분포를 달리 모형화할 근거가 무엇인가이다. 본 문서는 일반론이 아니라 그 방법을 **채택하지 말아야 할 조건, 오용하기 쉬운 가정, 반대 결론이 나오는 사례, 기각 가능한 시험**을 조사한다.

선행 문서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q101/webgpt.md 를 GitHub 플러그인으로 열어 읽었다. 그 문서가 정리한 Heath–Jackson MMFE, Nordhaus revision efficiency, PIT/CRPS, 자동차 주 단위 정확도, NESO/EIA/PJM 자료, 안전재고 공분산, 장부 종료 검열은 반복하지 않는다. 다만 반증에 필요한 정의와 한계는 다시 제시한다. 새로운 근거로 자동차 공급업체의 정보품질 사례, 반도체 장비의 전략적 예측 공유, 기업 판단 수정의 다중 자료 재분석, 복수 horizon 합리성 검정, 비대칭 손실, 정보공유의 음의 가치, 실제 재고 성과 평가, 공공 예측의 실패 사례를 우선했다.

## 0. 핵심 판정

**h(남은 시간)는 계측하고 검증해야 할 설명변수이지, 오차가 자동으로 작아지도록 강제할 물리 상수가 아니다.**

- 확립된 수학: 중첩된 정보집합에서 같은 목표량의 조건부 평균을 제곱오차로 평가하면 더 많은 정보는 기대 MSE를 증가시키지 않는다. 그러나 개별 상황의 조건부 분산, 편향된 공표 계획, 분위수 예측, 실현된 유한 표본의 MSE까지 단조 감소한다는 정리는 아니다. Patton & Timmermann (2012), Journal of Business & Economic Statistics, https://doi.org/10.1080/07350015.2012.634337 ; (2007), Journal of Econometrics, https://doi.org/10.1016/j.jeconom.2006.07.018
- 반대 실증: 스웨덴 자동차 협력업체에서 배송 일정 정보의 품질 결함은 추가 재계획, 재작업, 여유시간·재고 및 backlog 문제와 연결되었다. Myrelid (2017), Production Planning & Control, https://doi.org/10.1080/09537287.2016.1262079
- 반대 실증 및 재분석: 6개 선행 연구를 공통 기준으로 분석한 Fildes, Goodwin & De Baets (2025)는 판단 수정으로 정확도와 편향이 개선된 SKU가 절반을 조금 넘는 정도임을 보고했다. 정보의 추가·수정 자체가 품질 보증은 아니다. https://doi.org/10.1016/j.ijforecast.2024.07.006
- 반대 모형: Teunter et al. (2018)의 두 단계 공급망에서 무작위 보행 수요와 느린 적응의 조건에서는 정보공유 가치가 음수가 될 수 있었다. https://doi.org/10.1016/j.ejor.2018.04.040
- 실제 계산한 본 보고서의 반례: 합성 학습 자료에서 h 및 상태에 조건부인 평균·공분산 모형은 동일 체제 시험에서 우수했으나, 상태와 오차의 관계가 역전된 별도 시험에서는 단순 누적오차 기준보다 현저히 나빴다. 제6절에 실행 코드 및 전 결과를 수록한다. 이것은 논문 실측치가 아닌 자체 생성 반례이다.

결론은 h별 관측을 반대하는 것이 아니다. **h를 포함한 모형의 우월성을 사전 가정하지 말고, 단순 기준 모형을 상대로 새 체제와 새 공장에서도 검증될 때만 채택**하자는 것이다. Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg에 그대로 이식할 30초~일 단위 부품별 오차 계수: not found.

## 1. 관측 단위와 의사결정: 무엇이 잘못 정의되면 결과가 뒤집히는가

### 1.1 구별해야 할 다섯 시각 및 네 가지 수량

본 프로젝트의 운영 정의 제안이다. 시뮬레이터는 30초/tick, 약 8.6일/판이라는 사용자 제공 조건을 그대로 사용한다. 30초는 물리 진행 간격이지 반드시 예측 공표 또는 수요 계측 간격이 아니다. 서로 다른 시각을 하나의 lead time으로 합치지 않는다.

| 기호 | 정의 | 단위 / 관측 시 주의점 |
|---|---|---|
| s | 예측 발행 시각 | tick 또는 UTC timestamp |
| a | 정보가 의사결정자에게 실제 도착하여 사용 가능한 시각 | tick; 발행과 다를 수 있음 |
| d | 트럭 배차·수량 결정 시각 | tick; a ≤ d인 정보만 사용 |
| t | 고정된 목표 납기/소비 기간 끝 | tick 또는 bucket ID |
| C | 실제 납품 또는 작지 완료 시각 | tick; 의사결정 시 미지 |
| h | t−d, 결정 시점에서 목표까지 남은 시간 | tick, 시간 또는 일; t−s도 별도 보관 |
| L | 결정 이후 실제 보충 도착까지 걸린 물리적 리드타임 | tick; 확률변수일 수 있음 |
| Y | 자재가 부족하지 않았더라면 요청됐을 목표 기간 필요량 또는 확정 요청량 | EA(개)/bucket; 목표별 정의 잠금 |
| F | 시각 d에서 보이는 Y의 공표 점예측 | EA/bucket; 예측의 목적·발행자도 저장 |
| A | 실제 입고량 | EA/bucket; 공급 제약의 결과 |
| U | 실제 생산 투입/소비량 | EA/bucket; 생산중단에 의해 감소할 수 있음 |

관측 키는 (board, plant, item, target_bucket, forecast_version, issued_at, received_at)로 하고, 해당 결정과 연결하는 decision_id 및 계획 생성 모델 버전, firm/soft/cancelled 상태, 원래 납기와 수정 납기, 수량 수정의 원인·출처를 별도로 둔다. 수량이 양수인 행만 보관하는 방식은 금지한다. 0수요와 취소, 발행 누락, 목표 기간 이동이 다른 상태이기 때문이다. 이러한 설계는 다음 자동차 및 공급망 사례의 실패 구조에서 도출한 제안이다. Myrelid (2017), https://research.chalmers.se/en/publication/245614 ; Terwiesch et al. (2005), https://doi.org/10.1287/mnsc.1040.0317

예측오차와 수정량을 다음과 같이 부호 고정한다.

$$e_{t,h}=Y_t-F_{t|d},\qquad h=t-d.$$

양수 e는 과소예측(부족 위험), 음수 e는 과대예측이다. 짧은 horizon의 새로운 예측을 $F_S$, 긴 horizon의 이전 예측을 $F_L$로 하면:

$$r=F_S-F_L,\qquad e_L=e_S+r.$$

r은 새 예측에서 옛 예측을 뺀 값, 단위 EA이다. 같은 목표량을 쓰는 한 위 식은 정의에서 오는 항등식이다. 서로 다른 목표를 향하는 rolling forecasts끼리 뺀 값은 순수 revision이 아니다.

### 1.2 실패 A: 이미 지연된 물건만 관측하거나 실현 ETA로 horizon을 재정의

예를 들어 당시 납기가 80 tick 남았던 물건을 나중에 120 tick에 납품했다고 해서 120 tick 예측으로 다시 분류하면 h는 당시 정보가 아닌 결과에 의존한다. 실제 도착까지 남은 시간은 모형 교정의 설명변수가 될 수 있지만 온라인 정책 입력으로는 사용할 수 없다. 원래 요청 납기를 덮어쓰면 늦은 수정이나 취소의 오류가 통계에서 소거된다.

제안: 계획 납기/당시 ETA로 분류하는 ex ante 교정과 실제 리드타임을 이용한 사후 오차분해를 별도 표로 유지한다. 의사결정자에게 늦게 도착한 정보도 발행 시간만으로 포함하지 않는다. 자료에서 수정된 실제값의 공개 버전을 구분해야 한다는 실증상의 문제는 Philadelphia Fed 실시간 자료에도 명시된다. https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/real-time-data-set-for-macroeconomists

### 1.3 실패 B: 생산 소비량을 참수요로 간주

단순 예에서 자재 가용량 A가 수요 Y보다 적고 backlog를 따로 관측하지 않으면, 출고량 U는 다음과 같이 제한된다.

$$U=\min(Y,A),\qquad Y-U=(Y-A)^+.$$

따라서 U−F는 Y−F보다 항상 작거나 같다. 부족이 큰 정책에서 오히려 측정 수요가 낮게 나타나며, 실제 부족을 예측 과잉으로 오인할 수 있다. 자동차 조립의 동시 부품 필요 조건에서는 이 단순 식보다 더 복잡하게 다른 부품 부족이 해당 부품의 소비도 막는다. 이 부분은 프로젝트의 배치 시작 규칙에서 도출한 결과이다.

외부 실증 유사 사례: Conlon & Mortimer (2013), “Demand Estimation under Incomplete Product Availability,” American Economic Journal: Microeconomics 5(4), 1–30. 상품 가용성이 수시로 관측된 자판기 자료에서 품절을 고려한 수요 추정과 고려하지 않은 추정이 달랐으며, 전자는 품절의 수익 영향이 더 크다고 예측했다. 자동차 부품에 대한 효과 크기의 직접 추정은 아니다. 원 논문 및 재현자료 링크: https://www.aeaweb.org/articles?id=10.1257/mic.5.4.1 ; https://www.nber.org/papers/w14315

우리 판에서는 작지 요구량, BOM 전개량, 실제 투입량, 미충족량을 함께 기록해야 한다. BOM의 목표 소비 계획 자체가 정책과 함께 변경되면 계획 수요와 독립적인 외생 수요를 따로 정의한다. 미래 확정 작지를 미리 보는 oracle forecast는 운영 모형이 아니라 가능한 개선 상한 진단으로만 사용한다.

### 1.4 실패 C: 수정된 날짜만 추적하고 이동과 취소를 구별하지 않음

예를 들어 고정 목표 t1의 수량 20개가 취소되고 t2에 20개가 추가되는 경우, 한 주문 전체로 보면 순수량 변화는 0이다. 하지만 목표별 오차는 (+20, −20) 또는 부호 규약에 따라 그 반대이고, 총량만 보면 이 변동이 보이지 않는다. 따라서 물량 보존형 demand shifting과 순증감은 별도 사건이어야 한다. 확정 주문만 뽑아 비교하면 soft order가 취소되는 경우를 놓친다. 이 메커니즘의 실무적 관측 근거는 Terwiesch et al. (2005) 표 1의 날짜 수정 및 취소 예시이다. https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Empirical-Analysis-..-Semicon-Equip-..-Management-Science.pdf

## 2. 방법의 숨은 가정과 수학적 반례

### 2.1 단조 MSE 정리의 정확한 범위

긴 horizon 정보집합을 $\mathcal I_L$, 짧은 것을 $\mathcal I_S$로 하여 $\mathcal I_L\subseteq\mathcal I_S$, 같은 목표 $Y\in L^2$, $m_j=E[Y\mid\mathcal I_j]$라고 하자. 조건부기대의 직교성 때문에

$$E[(Y-m_L)^2]=E[(Y-m_S)^2]+E[(m_S-m_L)^2].$$

따라서 기대 MSE는 긴 horizon에서 작지 않다. 수정량 r=$m_S-m_L$의 평균은 0이고 $E[e_S r]=0$이다. 이 결과는 모형의 입력 정보가 실제로 중첩되고, 두 예측이 같은 목표의 제곱오차 최적 조건부 평균일 때의 결과이다. Patton & Timmermann (2012), “Forecast Rationality Tests Based on Multi-Horizon Bounds,” Journal of Business & Economic Statistics 30(1), 1–17. https://doi.org/10.1080/07350015.2012.634337 ; 원문 https://public.econ.duke.edu/~ap172/Patton_Timmermann_bounds_JBES_2012.pdf

**정리가 보장하지 않는 것:**

1. 각 수요일, SKU 또는 공급 상태마다 분산이 내려가는 것.
2. 날짜가 다른 표본을 horizon별로 비교했을 때 동일한 결과가 나오는 것.
3. 공표 MRP 일정이나 전략적 구매 신호가 조건부 평균이라는 것.
4. 더 많은 정보가 실제로 정책에 사용되거나 운송할 수 있는 시점 전에 도착하는 것.
5. 독립 Gaussian 혁신, 일정한 분산 비율, 시간에 비례하거나 제곱근에 비례하는 표준편차.

반례(자체 구성, 단위 EA): 긴 horizon에서 Y가 0일 확률 1/2, −10과 +10일 확률 각각 1/4인 중심화된 수요 편차라고 하자. 평균은 0, 분산은 50 EA²이다. 짧은 horizon에서 새 정보가 '고변동 상태'(Y가 −10 또는 +10인 상태)임을 알리면 조건부 분산은 100 EA²로 커진다. '조용한 상태'에서는 0이다. 전체 기대 조건부 분산은 50으로 동일하다. 수량 자체가 음수가 되지 않도록 상수 100을 더해도 결론은 변하지 않는다. 올바른 조건부 평균으로도 개별 상태의 분산 증가는 가능하다. 위 논문의 정리에서 도출한 수학적 예이며 실측 수치가 아니다.

### 2.2 수정이 오히려 악화되는 조건: 동일 대상에서 직접 검정

공표 예측을 조건부 평균이라고 가정하지 않으면 다음도 항등적으로 성립한다.

$$E[e_L^2]-E[e_S^2]=E[r^2]+2E[e_Sr].$$

또는 $e_S=e_L-r$이므로

$$E[e_L^2]-E[e_S^2]=2E[e_Lr]-E[r^2].$$

즉 수정량의 제곱이 $2E[e_Lr]$보다 크면 새 예측이 나쁘다. 평균이 0인 수정이라도 과도한 크기 또는 잘못된 방향 때문에 실패할 수 있다. 동일 목표·동일 실제값으로 관측한 점예측에서 이 차이를 구하면, 단순히 가까운 날의 표준편차를 비교하는 것보다 직접적으로 새 정보의 증분 가치를 평가할 수 있다.

제안하는 지표:

$$\widehat{FVA}_{L\to S}=\frac{1}{n}\sum_{i=1}^n[\ell(Y_i,F_{L,i})-\ell(Y_i,F_{S,i})].$$

n은 양쪽 vintage 및 실제값이 매칭된 동일 목표 관측 수, 제곱손실이면 EA², 절대손실이면 EA, 양수이면 수정의 증분 가치가 있다. 판단 수정과 실제 개선을 구별하는 FVA 연구: Fildes, Goodwin & De Baets (2025), International Journal of Forecasting 41(2), 649–669, https://doi.org/10.1016/j.ijforecast.2024.07.006 . 제안한 위 식은 특정 손실의 쌍차를 정의한 것으로 논문 모든 지표를 재현한 것은 아니다.

추가로 $P(r e_L>0\mid h,x)$, 수정 크기별 FVA, 양·음 수정별 FVA를 계산한다. 과거 수정 r, 기존 예측 F, 그때 알려진 확정도 x를 회귀에 넣되 동일 주문의 모든 수정이 독립이라고 가정하지 않는다. 제곱오차 기준에서는 다음 다중 수정 회귀가 귀무가설을 더 직접적으로 검증한다.

$$Y_t=\alpha+\beta F_{L,t}+\sum_{j=1}^k\gamma_j r_{t,j}+u_t.$$

최적 조건부 평균 모형의 귀무가설은 $\alpha=0,\beta=1,\gamma_1=\cdots=\gamma_k=1$이다. r은 긴 예측부터 짧은 예측까지의 중간 수정들이다. 각 계수가 1이라는 것은 새 정보가 공표 예측에 적절한 크기로 반영됐다는 가정이다. Patton & Timmermann (2012), 위 논문 제3절 및 표 3, https://public.econ.duke.edu/~ap172/Patton_Timmermann_bounds_JBES_2012.pdf

h별 검정 하나에서 기각되지 않았다는 이유로 MMFE를 승인하지 않는다. 이 논문의 Greenbook 실증은 전통 단일 horizon 회귀가 놓친 비최적성을 다중 horizon 검정이 발견할 수 있음을 보여준다(제3절 수치 표 참고).

### 2.3 비대칭 비용 때문에 평균 기준 revision bias 검정이 틀릴 수 있다

단위 부족비용 $c_u$와 초과비용 $c_o$가 일정하고 수량 결정 q에 대한 한 기간 손실이

$$\ell(Y,q)=c_u(Y-q)^++c_o(q-Y)^+$$

이면 최적 q는 조건부 분위수 $\tau=c_u/(c_u+c_o)$이다. c의 단위는 cost/EA이며, 연속분포라면 $P(Y\le q_\tau\mid\mathcal I)=\tau$이다. 이때 평균 오차가 0이어야 할 이유가 없다. 양수 shortage cost가 높아 높은 분위수를 제공하는 계획은 평균을 웃돌 수 있다. 이를 평균 예측의 '낙관 편향'으로 단정해 제거하면 의사결정의 목적과 충돌한다.

분위수 평가용 pinball loss와 일반화 오차는

$$\rho_\tau(e)=(\tau-\mathbf1\{e<0\})e,\quad g_\tau=\tau-\mathbf1\{Y\le q_\tau\}.$$

연속분포의 최적 분위수에서는 $E[g_\tau\mid\mathcal I]=0$을 검정한다. 정수 수요에서는 $P(Y<q_\tau)\le\tau\le P(Y\le q_\tau)$의 부등식으로 해석한다. 이것은 비용을 단순화한 수학적 예이지 TAKT 전체 장부의 최적 분위수 계산은 아니다. Patton & Timmermann (2007), “Properties of optimal forecasts under asymmetric loss and nonlinearity,” Journal of Econometrics 140, 884–918, https://doi.org/10.1016/j.jeconom.2006.07.018 ; https://public.econ.duke.edu/~ap172/Patton_Timmermann_JoE_oct07.pdf 는 비대칭 손실·비선형 자료생성과정에서 통상적 평균 기준 합리성 조건이 오해를 낳을 수 있음을 보여준다.

우리 판에서 조립 정지비용은 여러 부품의 동시 부족 및 자원 가용성에 의존하고, 지각 비용도 주문 단위로 발생한다. 따라서 단일 newsvendor 분위수를 자동 최적 배차량으로 이식하지 않는다. 대신 통계적 예측(평균/중앙값/분포)과 운용상의 안전 목표·주문량을 별도 자료로 보존한다. 전략적 과대 공표와 정당한 고분위수 계획을 구분한다.

### 2.4 calibration 실패: 주변적 coverage가 조건부 coverage를 보증하지 않음

연속 예측분포 G에 대한 PIT가 전체 표본에서 균등하다는 것만으로 모든 h, 품목, 공장, 교대, 확정도에서 적절하다고 결론 내릴 수 없다. 예를 들어 100건 중 50건인 집단 A의 90% 구간이 100%를 포함하고, 집단 B가 80%만 포함하면 전체 coverage는 정확히 90%이다. 그러나 A는 과도하게 보수적이고 B는 부족 위험을 과소평가했다. 이 예는 산술적 반례이다.

정수 수요에는 일반 PIT 대신 무작위화 PIT를 별도 진단으로 둘 수 있다.

$$U=G(Y^-)+V[G(Y)-G(Y^-)],\qquad V\sim U(0,1).$$

V는 독립 진단용 난수이며, G(Y−)는 Y 미만 누적확률이다. 정수 수요를 연속 분포처럼 다뤄 생기는 인공적인 PIT 패턴을 피한다. 참고: Gneiting et al. (2007)의 calibration 틀은 선행 보고서에 있으므로 여기서는 새로운 한계 근거를 사용한다. Barber, Candès, Ramdas & Tibshirani (2021), “The limits of distribution-free conditional predictive inference,” Information and Inference 10(2), 455–482, https://doi.org/10.1093/imaiai/iaaa017 . 이 논문은 분포에 관한 가정 없는 정확한 조건부 예측 coverage의 일반적 보증이 불가능함을 밝힌다. 따라서 표본 적은 공장·품목까지 95% coverage를 보장한다는 표기는 금지한다.

조건부 오차모형은 예를 들어

$$e_{t,h}=\mu(h,x)+\sigma(h,x)Z_{t,h},\quad E[Z\mid h,x]=0,\quad \operatorname{Var}(Z\mid h,x)=1$$

으로 쓸 수 있다. x는 해당 결정 전에 관측한 상태, $\mu$는 부호 있는 편향(EA), $\sigma$는 EA, Z는 무차원 표준화 잔차이다. Z의 분포 및 공분산을 검증하지 않고 표준정규라고 단정하지 않는다. 수요가 0인 상태, 대량 주문, 취소 점질량, 목표 날짜 이동은 필요하면 별도 혼합 성분으로 모형화한다. h가 짧아져 $\mu$가 0으로 수렴한다고도 강제하지 않는다.

제안하는 coverage 추정량:

$$\widehat c_{h,x}(\alpha)=n_{h,x}^{-1}\sum_{i\in(h,x)}\mathbf1\{l_i\le Y_i\le u_i\}.$$

구간의 명목 coverage는 $1-\alpha$이며 $n_{h,x}$는 해당 그룹의 매칭된 목표 수이다. 분위수 검정 및 구간 score를 함께 보고, 잔차 표본을 상태별로 지나치게 세분화하지 않는다. 소표본에는 shrinkage/부분 풀링을 후보로 두고, 완전 풀링과 별도 시험한다.

확률 모형을 비교하는 한 방법은 interval score:

$$IS_\alpha(l,u;y)=(u-l)+(2/\alpha)(l-y)\mathbf1\{y<l\}+(2/\alpha)(y-u)\mathbf1\{y>u\}.$$

단위는 y와 동일(EA). WIS는 여러 중앙 구간과 중앙값의 절대오차를 가중 평균하는 점수이다. 분위수 예측의 낮은 점수가 조건부 coverage를 자동으로 의미하지는 않는다. 실제 공개 예측에서 WIS와 coverage를 동시에 검증한 사례는 Mathis et al. (2024), Nature Communications 15, 6289, https://doi.org/10.1038/s41467-024-50601-9 및 CDC의 평가 방법 https://www.cdc.gov/flu-forecasting/evaluation/2023-2024-report.html 에 있다.

### 2.5 과대 적합 및 의사반복(pseudoreplication)

예측에 8.6일×30초 간격으로 수만 개 상태가 생겨도, 실제 발행이 하루 한 번이라면 같은 값을 복제한 tick을 독립 예측 수로 셀 수 없다. 같은 납기 목표에 대한 여러 vintage, 같은 부품을 쓰는 조립라인, 동일 주문의 수정, 중첩된 누적 리드타임 창은 각각 종속을 갖는다. 이 항목은 관측 설계의 논리적 귀결이다.

검정은 같은 target/date와 같은 seed를 묶어 시행한다. 단순 시계열 무작위 train/test split을 피하고 시간 순서와 공장 holdout을 결합한다. 점수 차이 $\Delta_i=S_H(i)-S_B(i)$를 정의하고 동일 목표로 짝을 맞춘다. 손실 기준에서 음수가 후보 우월이다. 시간 블록·품목군/시드 단위로 집계하거나 그 단위에서 bootstrap하고, 동일한 목표가 서로 다른 fold에 들어가는 것을 막는다. 조건부 성능 평가의 방법론은 Giacomini & White (2006), “Tests of Conditional Predictive Ability,” Econometrica 74(6), 1545–1578, https://doi.org/10.1111/j.1468-0262.2006.00718.x . 이 논문은 모형 오지정과 추정 불확실성까지 고려한 표본외 비교의 틀을 제시한다. 복잡한 군집 구조에 대해 본 문서가 해당 검정의 정확한 유한 표본 p값을 보장하는 것은 아니다.

## 3. 반대 증거와 수치: 실증·분석·재분석을 분리

### 3.1 자동차 직접 근거: 일정 공유가 정확도 개선의 충분조건이 아님

Paulina Myrelid (2017), “Information quality deficiencies in delivery schedules and their impact on production scheduling,” Production Planning & Control 28(3), 232–243. https://doi.org/10.1080/09537287.2016.1262079 ; 연구기관 공개 요약 https://research.chalmers.se/en/publication/245614 .

스웨덴 자동차 산업에서 1·2·3차 협력업체 역할을 하는 공급업체를 대상으로 한 사례 연구이다. 일정 수신 빈도, 계획 범위, 동결 기간, 수요 변동과 연계된 정보품질 결함이 확인되었으며, 공급업체가 추가 재계획과 재작업을 하고 여유 재고·시간 및 backlog 문제를 겪는 구조를 제시했다.

반증의 의미: 납기 직전에 더 자주 정보를 받는다는 사실은 예측이 더 유용하다는 충분조건이 아니다. 정보 갱신 횟수 자체와 정보가 실제로 만들어낸 FVA를 분리해야 한다. 또한 이 연구는 한 공급업체의 사례이므로 수치 보편화는 불가하다. 공개된 해당 업체의 원시 vintage/실현량 매칭 자료 및 horizon별 EA 표준편차: not found.

선행 보고서에 사용된 Shurrab et al. (2024), International Journal of Operations & Production Management, https://doi.org/10.1108/IJOPM-12-2022-0806 은 단순 외부 수요 외에 동결된 기간의 순서 변경, 재고 기록 보정, 폐기율 등 실제 일정 갱신에 영향을 주는 변수들을 다룬다. 여기서는 이를 다시 일반 조사하는 대신, h만으로 조건화했을 때 해당 교란이 잔차에 섞인다는 기존 증거와의 연결로만 사용한다.

### 3.2 산업 간 강한 반례: soft forecast의 과대 공표와 공급자의 대응

Christian Terwiesch, Z. Justin Ren, Teck H. Ho, Morris A. Cohen (2005), “An Empirical Analysis of Forecast Sharing in the Semiconductor Equipment Supply Chain,” Management Science 51(2), 208–220. https://doi.org/10.1287/mnsc.1040.0317 ; 저자 공개 원문 https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Empirical-Analysis-..-Semicon-Equip-..-Management-Science.pdf .

반도체 생산장비 구매자·공급업체의 공유 soft orders와 확정 주문을 연구했다. 구매자가 변경과 취소를 반복하면 공급자가 해당 예측을 신뢰하지 않아 납품 성과가 악화되는 연관성이 보고되었다. 반대로 공급자의 과거 지연 이력에 따라 구매자가 과대 예측을 하는 연관성도 발견됐다. 연구가 사용하는 duration/logit 모형과 관측 자료에 따른 결론이며, 자동차 트럭 배차에서 같은 인과계수가 확립됐다는 뜻이 아니다.

공개 원문 p.211 표 1은 날짜 수정이 거의 없어도 취소된 주문과, 요청 납기가 여러 차례 바뀐 뒤 늦게 납품된 주문의 예를 보여준다. p.217은 날짜 변경 한 달당 평균 추가 지연을 약 0.25개월로 추정한 경우와, 평균 요청 납기 변경 한 달 증가에 대한 약 0.16개월의 추가 리드타임을 보고한다. 이는 해당 연구의 장비·날짜 변동 정의에 따른 추정량으로, 부품 수량오차(EA), 트럭 ETA 오차(분) 또는 TAKT의 30초 tick 계수가 아니다. 원문 p.217~218의 여러 추정치와 검증은 관측 모형에 조건부이다.

이론적 뒷받침: Cachon & Lariviere (2001), “Contracting to Assure Supply: How to Share Demand Forecasts in a Supply Chain,” Management Science 47(5), 629–646. https://doi.org/10.1287/mnsc.47.5.629.10486 . 단일 중요 부품의 공급능력을 확보하기 위해 구매자가 초기 예측을 과대 보고할 유인이 존재하는 계약 모형이다. 공급자도 그 유인을 인식하면 정보공유 효과가 약화된다. 이는 계약 조건에 따른 이론 결과이지 자동차 OEM이 실제로 모두 같은 행동을 한다는 주장은 아니다.

Cohen, Ho, Ren & Terwiesch (2003), “Measuring Imputed Cost in the Semiconductor Equipment Supply Chain,” Management Science 49(12), 1653–1670. https://doi.org/10.1287/mnsc.49.12.1653.25115 . 동일 계열 산업의 공급업체가 주문 이행을 시작할 시점을 분석했다. 추정된 인지 비용은 지연비용 대비 취소비용 약 2배, 보유비용 약 3배였다. 합리적으로 시작시점을 선택한다는 연구의 가정 아래에서의 상대 비용 추정치이며, 우리 장부 비율을 의미하지 않는다. 두 연구는 같은 연구진/산업에 속해 독립적인 다수 산업 재현으로 세지 않는다.

### 3.3 기업 예측 수정: 다중 자료 재분석에서도 개선은 보편적이지 않음

Fildes, Goodwin, Lawrence & Nikolopoulos (2009), “Effective forecasting and judgmental adjustments: an empirical evaluation and strategies for improvement in supply-chain planning,” International Journal of Forecasting 25(1), 3–23. https://doi.org/10.1016/j.ijforecast.2008.11.010 ; 저자 기관 https://research.lancaster-university.uk/en/publications/effective-forecasting-and-judgmental-adjustments-an-empirical-eva/ .

4개 기업에서 60,000건 이상의 예측 및 실현값을 분석했다. 평균적으로 판단 수정이 정확도를 개선한 곳은 3개 기업이었다. 작은 수정은 종종 정확도를 낮췄고, 상향 수정은 하향 수정보다 개선 가능성이 작았다. 기업 수 3/4는 SKU나 모든 개별 예측 중 개선 비율이 아니다.

Fildes, Goodwin & De Baets (2025), “Forecast value added in demand planning,” International Journal of Forecasting 41(2), 649–669. https://doi.org/10.1016/j.ijforecast.2024.07.006 ; https://www.sciencedirect.com/science/article/pii/S0169207024000736 .

6개 선행 연구의 약 147,000건 자료를 공통 분석 틀로 다시 평가했다(본문에 결합 자료 147,131 forecasts/actuals, 10개 조직, 22개 사업단위). 편향과 정확도가 개선되는 SKU는 대체로 절반을 조금 넘었으며 자료마다 차이가 있었다. 상향 수정의 부정적 효과가 확인됐고, 알고리즘 밖의 유용한 정보를 사람들이 효과적으로 활용한다는 증거는 약했다. 편향 제거가 도움이 된 경우도 있었다.

이는 기존 문헌의 상충된 결과를 같은 평가 방법으로 다시 분석한 사례로 가치가 크지만, 2009 자료가 포함된 재분석이므로 2009 연구에 완전히 독립적인 새 표본으로 합산하지 않는다. 또한 forecast horizon 전 구간을 독립적으로 바꾼 자동차 실험은 아니다. 따라서 수정의 가치가 0 또는 음수일 수 있다는 근거이지, 모든 종류의 lead-time 교정 자체가 무용하다는 증거는 아니다.

Franses & Legerstee (2009), “Properties of expert adjustments of model-based SKU-level forecasts,” International Journal of Forecasting 25(1), 35–47. https://doi.org/10.1016/j.ijforecast.2008.11.009 ; https://repub.eur.nl/pub/20170/ . 37개국, 7개 제약 품목군의 1단계 앞 예측을 분석했다. 과거 전문가 자신의 수정량에 대한 추정 가중치가 과거 모형 예측오차에 대한 가중치의 약 3배라는 결과가 있었다. 수정이 이전 수정에 의존한다는 근거이나, 자동차 MMFE에서 r의 자기상관계수가 3이라는 뜻은 전혀 아니다.

오차 척도 자체도 순위를 바꿀 수 있다. Davydenko & Fildes (2013), “Measuring forecasting accuracy: The case of judgmental adjustments to SKU-level demand forecasts,” International Journal of Forecasting 29(3), 510–522, https://doi.org/10.1016/j.ijforecast.2012.09.002 는 SKU 자료의 특성 때문에 여러 기존 척도가 잘못된 결론을 낳을 수 있음을 분석했다. 우리 데이터에서는 분모 0인 MAPE 행을 삭제하지 않고, EA 단위 MAE 및 bias, 고정 scale을 사용한 집계, 각 SKU 동일 가중과 volume 가중을 별도 보고한다. 제안하는 pooled WAPE는 $\sum_i|Y_i-F_i|/\sum_i|Y_i|$ (분모 0일 때 정의하지 않음)이고, 개별 SKU MAPE 평균과 동일한 지표가 아니다.

### 3.4 다중 horizon 검정의 실제 반례 및 표본 선택 민감도

Patton & Timmermann (2012), 위 JBES 논문 표 3. https://public.econ.duke.edu/~ap172/Patton_Timmermann_bounds_JBES_2012.pdf ; https://doi.org/10.1080/07350015.2012.634337

미 연준 Greenbook 분기 예측 1980Q1–2004Q4, h=0~5분기. 같은 사건 시간으로 맞춘 표본 T=95, 전체 가용 관측 T=100에 대해 다음 p값을 보고했다. GDP 성장, GDP deflator 및 CPI 인플레이션은 서로 다른 목표변수이다.

| 검정 / 대상 | 사건 시간 정렬 T=95 | 전체 T=100 |
|---|---:|---:|
| MSE 증가 조건 / CPI | 0.403 | 0.000(논문 반올림) |
| 단기 Mincer–Zarnowitz / deflator | 0.204 | 0.003 |
| 다중 수정 최적 회귀 / deflator | 0.002 | 0.002 |
| 단기 Mincer–Zarnowitz / CPI | 0.848 | 0.038 |
| 다중 수정 최적 회귀 / CPI | 0.000(반올림) | 0.000(반올림) |

출처: 원문 표 3. p값은 무차원이며, 0.000은 유한 정밀도로 표시된 값이지 진짜 확률 0이라는 뜻이 아니다. 사건 시간 정렬 및 가용 표본 조건이 다르므로 단순 비교는 조심해야 한다. 그러나 같은 자료로도 검정 및 표본 선정에 따라 판정이 크게 달라질 수 있다는 직접 사례이다. 자동차 수요에 대한 수치 이식: not found.

### 3.5 정보공유의 가치가 음수가 되는 조건

Ruud H. Teunter, M. Zied Babai, Jos A. C. Bokhorst, Aris A. Syntetos (2018), “Revisiting the value of information sharing in two-stage supply chains,” European Journal of Operational Research 270(3), 1044–1052. https://doi.org/10.1016/j.ejor.2018.04.040 ; 저자 원문 https://orca.cardiff.ac.uk/id/eprint/111112/1/Teunter%20et%20al%20%282018%20-%20EJOR%29.pdf .

단일 소매업체와 상류 제조업체가 이동평균으로 예측하는 두 단계 모형을 분석했다. 정상 수요에서는 공유의 가치가 양수였으나 수요가 random walk이고 소매업체가 느리게 적응하는 조건에서는 음수가 될 수 있음을 보였다. 기존 일부 연구가 공정하지 않은 기준 비교로 정보공유의 가치를 과대평가했을 가능성도 논의한다. 더 많은 정보가 최적의 의사결정자에게 가질 수 있는 이론적 가치와, 기존 제한된 예측·보충 정책에 추가 정보가 주입될 때의 실제 성과를 구분해야 한다.

Li Chen & Hau L. Lee (2009), “Information Sharing and Order Variability Control Under a Generalized Demand Model,” Management Science 55(5), 781–797. https://doi.org/10.1287/mnsc.1080.0983 ; https://www.gsb.stanford.edu/faculty-research/publications/information-sharing-order-variability-control-under-generalized-demand . 공유 및 주문연기·평활화의 성과는 전체 노출기간의 예측 상관 구조에 의존하며, 총 공급망 성과가 개선되더라도 어떤 경우에는 주문 변동이 증폭될 수 있는 모형 결과를 보고한다.

Ojha, Sahin, Shockley & Sridharan (2019), “Is there a performance tradeoff in managing order fulfillment and the bullwhip effect in supply chains? The role of information sharing and information type,” International Journal of Production Economics 208, 529–543. https://doi.org/10.1016/j.ijpe.2018.12.021 . 다단계 모의실험의 정보 유형별 평가에서 주문충족 성과와 bullwhip의 상충을 보고했다. 모형 기반 결과이며 실공장의 수치 추정은 아니다.

우리 판의 대응: 장기·단기 예측을 같이 사용하더라도 정지 비용, OTIF, 트럭 주문변동, 빈 이동, 도크 대기, 재고가 서로 상충할 수 있다. 정보공유가 개선됐다는 이유로 이런 결과를 검정에서 제외하지 않는다.

### 3.6 예측 정확도 순위와 재고 성과 순위는 동일하지 않음

Petropoulos, Wang & Disney (2019), “The inventory performance of forecasting methods: Evidence from the M3 competition data,” International Journal of Forecasting 35(1), 251–265. https://doi.org/10.1016/j.ijforecast.2018.01.004 ; https://researchportal.bath.ac.uk/en/publications/the-inventory-performance-of-forecasting-methods-evidence-from-th/ .

M3의 월별 산업 시계열에 rolling order-up-to 시뮬레이션을 적용한 연구이다. 예측 결합 계열의 재고 성과가 우수했고, Naïve/Holt/Holt-Winters는 나쁜 성과를 보였다. 정확도·편향과 운용 효용이 동일한 평가가 아님을 명시했다. M3 자료는 실제 OEM 발행 vintage가 아니라 연구용 예측 생성에 사용되는 시계열이라는 한계가 있다.

Kourentzes, Trapero & Barrow (2020), “Optimising forecasting models for inventory planning,” International Journal of Production Economics 225, 107597. https://doi.org/10.1016/j.ijpe.2019.107597 ; 저자 공개 https://kourentzes.com/forecasting/2020/05/25/optimising-forecasting-models-for-inventory-planning/ . 재고 정책에 맞춰 예측 모형의 파라미터를 선택하는 실증·모의 최적화에서 적합오차의 최소화만으로 재고가 최적화되지 않는 문제를 다뤘다. 우리 판에서 안전재고 및 배차 레버를 비교할 때 같은 탐색 예산과 같은 비용·서비스 판정 계약을 써야 한다는 근거이다.

선행 문서에 이미 있는 Babai et al. (2022), European Journal of Operational Research 296(3), 846–861, https://doi.org/10.1016/j.ejor.2021.04.017 ; https://ideas.repec.org/a/eee/ejores/v296y2022i3p846-861.html 은 ARMA(1,1) 수요와 확률적 리드타임에 대한 비교에서 고전적 분산 추정이 대체로 부정확하나 **강한 음의 수요 자기상관의 경우는 예외**라고 보고했다. 이 예외는 선행 보고서가 강조한 양의 상관에서의 과소추정을 일반화하지 말아야 하는 이유다.

### 3.7 수치 근거를 어디까지 이전할 수 있는가

| 연구 / 조건 | 발표된 수치 및 분모 | 단위 | 전이 판단 |
|---|---|---|---|
| Terwiesch et al. (2005), 장비 soft orders | 날짜 변경 1개월과 관련한 추가 기대 지연 약 0.25개월, 평균 요청 날짜 변경 1개월에 약 0.16개월 | 월/월 | 방향·신뢰 피드백 가설만; 부품 수량이나 트럭 tick 계수는 아님. https://doi.org/10.1287/mnsc.1040.0317 |
| Cohen et al. (2003), 주문 시작 결정 | 지연비용 대비 취소 약 2배, 보유 약 3배 | 상대비용 | 기업의 추정된 인지비용; TAKT 비용률이 아님. https://doi.org/10.1287/mnsc.49.12.1653.25115 |
| Fildes et al. (2009), 4개 회사 | 60,000건 초과, 회사 3/4 평균 개선 | 예측 건, 회사 비율 | 수정 전후 같은 기준으로 비교하는 방법만. https://doi.org/10.1016/j.ijforecast.2008.11.010 |
| Fildes et al. (2025), 6개 연구 공통 재분석 | 147,131 forecasts/actuals, 10개 조직, 22개 사업단위; 개선 SKU 절반 조금 초과 | 건, 조직, SKU 비율 | 공급망 수정 실패의 재분석; 자동차 h별 sigma 추정은 아님. https://doi.org/10.1016/j.ijforecast.2024.07.006 |
| Franses & Legerstee (2009), 1-step | 37개국, 7개 품목군; 이전 수정 가중치가 이전 오류 가중치 약 3배 | 회귀 상대가중치 | 관성 있는 수정의 진단; 부품군 공분산이 아님. https://doi.org/10.1016/j.ijforecast.2008.11.009 |
| Patton & Timmermann (2012), Greenbook | 95/100 분기, 0~5분기 horizon, 표 3 p값 | 분기, p값 | 검정 재현용; 우리 시간/수요 척도와 다름. https://doi.org/10.1080/07350015.2012.634337 |
| Myrelid (2017), 자동차 협력업체 | h별 EA 오차 평균·분산 수치: not found | 해당 없음 | 자동차 운영 메커니즘의 직접 증거이나 숫자 이식 불가. https://doi.org/10.1080/09537287.2016.1262079 |
| 5개 지역 TAKT 판 / 30초~8.6일 | OEM별 동일 목표 forecast vintages, 분포계수, 수정 편향/공분산: not found | EA, EA², tick | 내부 원시 계측이 필요 |

상기 연구들에서 쓰인 정확도 비율, 회귀계수, p값, 서비스율, 주문 취소율을 모두 Gaussian sigma의 범위로 합쳐서는 안 된다. 각자의 분모·손실·기간·예측 생성 절차가 다르다.

**정식 복제 실패:** 특정 자동차 OEM의 동일 vintage 데이터와 동일 horizon 모형으로 독립 연구진이 원 연구를 그대로 재현하려다 실패했다는 공개된 명시적 replication study는 not found. Fildes et al. (2025)은 복수 자료를 공통 방법으로 재분석한 것이며, 이를 동일 자동차 원실험의 재현 실패로 과장하지 않는다. Teunter et al.은 조건을 바꾸면 반대 결과가 성립하는 분석적 반례이다.

## 4. 공개 검증자료: 어떤 자료가 반례를 재현할 수 있으며 무엇은 안 되는가

선행 문서의 NESO/EIA/PJM 외의 대안이다. 공공 데이터의 산업 도메인과 시간 단위의 차이를 보존한다. 데이터 및 코드 위치와 문서상 접근 조건을 확인했지만, 전체 원파일 다운로드 및 별도 held-out 재계산은 이번 조사에서 수행하지 않았다.

### 4.1 호주 AEMO: 같은 시간대의 전력 수요 예측과 실현값

공식 운영수요 자료: https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/operational-demand-data

공식 예측자료: https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/pre-dispatch

데이터 사전: https://visualisations.aemo.com.au/aemo/nemweb/mmsdatamodelreport/electricity/mms%20data%20model%20report_files/MMS_96.htm

AEMO의 DEMANDOPERATIONALFORECAST에는 INTERVAL_DATETIME(목표 구간), REGIONID, LOAD_DATE(예측 생성 시각), POE10/50/90 및 LASTCHANGED가 있다. DEMANDOPERATIONALACTUAL의 OPERATIONAL_DEMAND는 30분 평균 운영수요 MW이다. 파일 아카이브의 공식 보존 창은 half-hourly actual/forecast 자료에 대해 13개월(주간 파일)로 안내되어 있다. 원본 파일의 각 스냅샷을 가져와야 동일 목표에 대한 과거 vintages를 얻을 수 있다. 현재 DB의 기본키가 INTERVAL_DATETIME/REGIONID라는 점은 덮어쓴 최신 값만으로는 vintage를 잃을 수 있음을 보여준다.

POE는 초과 확률이므로 POE10은 90% 분위수, POE90은 10% 분위수에 대응한다. 두 방향을 뒤집으면 coverage 검정과 안전재고 해석이 틀린다.

구체적인 검증상의 함정:

- 자료의 actual 5분 값은 30분 값을 선형 보간한 값이라고 공식 설명한다. 이를 독립 5분 실측으로 보고 짧은 h의 분산을 추정하지 않는다.
- 실제값에 사후 SCADA/IT 보정이 있을 수 있고 별도 update 파일이 원래 자료를 대체한다. 첫 발표값과 수정값을 구분한다.
- 별개의 predispatch에는 30분 주기 갱신 및 다음 시장일까지의 예측, 5-minute predispatch에는 5분 주기 갱신 및 1시간 ahead 예측이 있다. scheduled demand와 operational demand 정의가 다를 수 있으므로 아무 actual 열이나 조인하지 않는다.
- 단위 MW는 전력률이고 EA/시간이 아니다. 누적 구간 에너지는 30분 평균 MW에 0.5h를 곱한 MWh로 정의한다. 이는 수량 누적분산 검증에 쓰되 물리 재고량으로 혼동하지 않는다.

접근 조건: 공식 페이지는 공개 CSV를 안내하지만 정보 제공용이며 상업적 사용 목적이 아니고 정확성·상시 가용성을 보장하지 않는다고 명시한다. 상업적인 게임/공장용 모형에 원자료 재배포 또는 계수 재이용 권한이 자동으로 주어졌다고 보지 않는다. 별도 상업적 사용 허락: not found.

다운로드 보조 소프트웨어: Prakash, Bruce & MacGill (2023), “NEMSEER,” Journal of Open Source Software 8(92), 5883, https://doi.org/10.21105/joss.05883 ; https://joss.theoj.org/papers/10.21105/joss.05883 . 소프트웨어 라이선스와 원자료 사용 조건을 구분해야 한다. 특정 historical operational-demand 아카이브의 모든 파일이 현재 도구에서 실제 내려받아지는지는 확인하지 않았다.

### 4.2 CDC FluSight: 과학적 확률 예측도 baseline에 실패하는 공개 사례

Mathis, Webber, León et al. (2024), “Evaluation of FluSight influenza forecasting in the 2021–22 and 2022–23 seasons with a new target laboratory-confirmed influenza hospitalizations,” Nature Communications 15, 6289. https://doi.org/10.1038/s41467-024-50601-9 ; https://www.nature.com/articles/s41467-024-50601-9

공개 자료(고정 가능한 아카이브): https://github.com/cdcepi/Flusight-forecast-data ; https://doi.org/10.5281/zenodo.12686773 ; https://github.com/cdcepi/Flusight-forecast-data/releases

재현 코드: https://github.com/cdcepi/FluSight-manuscripts ; https://doi.org/10.5281/zenodo.12625724

형식: https://github.com/cdcepi/Flusight-forecast-data/blob/master/data-forecasts/README.md

관측 단위는 모델×지역×목표 종료일×forecast_date×예측 종류/분위수이다. 2021–22 및 2022–23의 옛 archive에는 forecast_date, target, target_end_date, location, type, quantile, value 열이 있다. 1~4주 ahead 레이블과 역학 주의 규약을 사용한다. 1주 ahead가 발행 주 자체를 의미할 수 있으므로 이를 단순한 7일 후와 동일하게 취급하지 말고 목표 종료일과 규약으로 확인한다. 중앙값/23개 분위수 예측을 해당 주 신규 입원자 수(명/주)에 조인한다. release v2.0은 2023-06-23까지 보고된 ground truth를 명시하며, 다른 release에서는 truth snapshot이 다르다.

접근 조건: 기본적으로 개별 forecast는 CC BY 4.0이나 제출팀별 별도 라이선스가 가능하며, model metadata를 확인하라고 공식 저장소가 명시한다. https://github.com/cdcepi/Flusight-forecast-data ; https://creativecommons.org/licenses/by/4.0/ . 실현 자료와 분석 코드의 조건을 별도로 확인한다.

실증의 부정적 부분: 2021–22 시즌 평가 대상 23개 모델 중 baseline보다 WIS가 낮은 모델은 6개뿐이었다. 2022–23은 18개 중 12개였다. 26개 팀이 예측을 제출한 연구이며 6/23, 12/18의 분모는 평가 모델 수이지 예측 건수나 입원자 수가 아니다. ensemble과 대부분의 개별 모형은 장기 horizon에서 skill/95% coverage가 악화됐고 급격한 변화 구간은 어려웠다. 동일 방법이 시즌별로 달라지는 실패 가능성을 보여준다. 자동차에 전이 가능한 것은 baseline·시즌 holdout·구간 교정이라는 방법이고, 입원자 수 분산을 부품 분산으로 전이하지 않는다. 출처: 위 Nature Communications 원문.

후속 공개 평가 CDC (2025-04-01), 2023–24 시즌: https://www.cdc.gov/flu-forecasting/evaluation/2023-2024-report.html . 공개 표의 예:
 
| 모델 | relative WIS | 명목 95% coverage의 실측 (%) | 제출 비율 (%) |
|---|---:|---:|---:|
| UMass-flusion | 0.63 | 96.69 | 100 |
| FluSight-ensemble | 0.71 | 92.67 | 100 |
| CU-ensemble | 0.75 | 82.70 | 100 |
| MOBS-GLEAM_FLUH | 0.86 | 79.37 | 98 |

CDC 표 1의 보고값이며 상대 WIS는 무차원이고 coverage는 평가된 구간 중 실제값이 포함된 비율이다. 모델별 절대 평가 건수 및 각 지역·h별 정확한 분모는 본 표에 옮기지 않았고, 필요한 상세 분모는 원자료에서 재계산해야 한다. 상대 WIS가 모두 1보다 낮더라도 95% coverage는 일부 모델에서 크게 못 미친다. 정확도 개선과 calibration 통과는 별도 요구조건이어야 한다.

새 archive: https://github.com/cdcepi/FluSight-forecast-hub ; 고정 2023–24 release https://github.com/cdcepi/FluSight-forecast-hub/releases/tag/v1.0.0 ; truth 설명 https://github.com/cdcepi/FluSight-forecast-hub/blob/main/target-data/README.md . 후속 형식은 reference_date/horizon/output_type 등의 열을 쓰며 예전 형식과 섞지 않는다. 실현자료의 사후 수정과 제출자가 일부 목표를 제외할 수 있는 가능성 때문에 complete-case 성능만 발표하면 선택편향 위험이 있다.

### 4.3 Philadelphia Fed: 다중 horizon 효율성 및 실제값 개정 검정

공식 예측 자료 https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/greenbook 및 행 형태 자료 https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/philadelphia-data-set . Excel 행은 발행 날짜, 열은 해당 시점에서 보이는 과거값 및 최대 9개 이후 분기 예측(현재 분기 제외)을 제공한다. 규칙상 5년 지연으로 공개된다. 예측 데이터의 변화와 통계 자체의 개정을 따로 보는 자료는 https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/real-time-data-set-for-macroeconomists ; 최초/두 번째/세 번째 발표 자료 https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/first-second-third .

접근: 웹에서 내려받을 수 있으며, 상업 재배포에 대한 구체적 라이선스 확인: not found. 공개된 것은 기관 예측/거시경제값이지 자동차 수요가 아니다. 연준의 당시 예측은 정책 가정에도 조건부일 수 있다. GDP 성장의 단위와 변환(수준·증가율·연율)을 Excel documentation에서 확인한 뒤 first release와 latest revised truth를 별도 시험해야 한다.

이 자료는 제3.4절의 검정과 실제값 개정 민감도를 다시 구현하는 데 적합하지만, 재고분산의 물리적 단위 추정에는 부적합하다.

### 4.4 기업 예측 수정 데이터의 접근 가능성과 제한

Fildes et al. (2025)은 이전 6개 연구의 공개 자료를 결합했다고 명시하고, 원문 표 1에서 기업 유형·자료 수·주/월 간격 등을 제시한다. https://doi.org/10.1016/j.ijforecast.2024.07.006 . Fildes et al. (2009)의 시스템/수정 forecast 및 actual과 Franses & Legerstee의 제약 품목 사례가 중요한 후보이다. https://doi.org/10.1016/j.ijforecast.2008.11.010 ; https://repub.eur.nl/pub/20170/

다만 통합 147,131건 원파일의 독립 다운로드 URL, 모든 6개 데이터의 라이선스, 시스템 예측과 전문가 수정의 정확한 발행 timestamp 및 동일 목표의 여러 h가 모두 들어 있다는 증거는 이번 조사에서 not found. 공개 논문의 존재와 원자료 재배포권은 다른 것이다. 이 자료는 FVA의 실패 재현 후보이나, 다중 vintage 전체를 확보할 수 있다고 단정하지 않는다.

### 4.5 자료의 판정

| 자료 | vintages + realized | 강점 | 실패/접근 제한 | URL |
|---|---|---|---|---|
| AEMO 운영수요 | 공식 스냅샷과 실제 30분 MW, POE | 짧은 시간 간격과 구간 교정 | 5분 actual 보간; 정의·timestamp 검증; 상업 이용 안내 제한 | https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/operational-demand-data |
| FluSight 2021–23 | 제출별 예측 및 고정 release의 truth | 공개 부정/무효 성능 및 코드, 시즌 체제 전환 | 주 단위 의료자료, 실제값 개정, 모델별 라이선스 | https://doi.org/10.5281/zenodo.12686773 |
| Greenbook/Tealbook | 기관 발행일별 분기 예측·실시간 actual | 합리성 검정, target 측정오차 | 5년 공개 지연, 거시 변수, 상업조건 not found | https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/greenbook |
| 기업 FVA 6개 연구 | 논문상 예측 전후와 actual | 실제 업무에서 수정의 증분 가치 | 통합 원파일 URL/라이선스 및 다중 h 확인 not found | https://doi.org/10.1016/j.ijforecast.2024.07.006 |
| 자동차 5개 지역 | 공개 다중 vintage 원자료 not found | 내부 계측 대상 | 공개 전력·의료·거시 계수 이식 금지 | https://doi.org/10.1080/09537287.2016.1262079 |

## 5. 재고분산의 잘못된 해석과 반대 결론

### 5.1 h별 marginal 교정만으로 누적오차를 결정할 수 없음

결정 d에서 다음 L개 bucket의 예측 잔차 벡터를 $e_j=Y_{d+j}-F_{d+j|d}$로 두고, $\Sigma_{jk}=\operatorname{Cov}(e_j,e_k\mid\mathcal I_d)$라 하자. 이는 같은 발행 시각 d의 서로 다른 목표에 대한 공분산이다. 같은 목표를 향하는 여러 vintage의 공분산과 혼동하지 않는다.

$$E_L=\sum_{j=1}^{L}e_j,\quad
\operatorname{Var}(E_L\mid\mathcal I_d)=\mathbf 1^\top\Sigma\mathbf 1.$$

여기서 L은 물리 보충기간을 bucket 개수로 표현한 고정 정수이며, 단위 EA²이다. 랜덤 L은 별도 조건부 분석이 필요하다. 간단한 예로 모든 e의 분산이 $\sigma^2$이고 일정한 상관 $\rho$라면

$$V_L=L\sigma^2[1+(L-1)\rho].$$

예시(수학적 구성): L=2, 각각 분산 100 EA²일 때, 상관 +0.9면 누적 분산 380, 0이면 200, −0.9면 20 EA²이다. 두 기간 각각의 예측 분포가 동일해도 누적 위험은 19배까지 다를 수 있는 구성이다(이 예의 극단값 380/20). 음의 상관은 모든 L에서 임의의 −0.9로 설정할 수 없다. 동일 상관행렬의 양의 준정부호 조건은 $\rho\ge-1/(L-1)$이다.

이 반례는 시점 이동에 의해 상쇄가 생기거나, 공장 여러 목표에 공통 오차가 생길 때 중요하다. 선행 연구의 반대 조건은 Babai et al. (2022), https://doi.org/10.1016/j.ejor.2021.04.017 . 우리 판에서는 다음처럼 공분산을 따로 추정한다.

- 같은 target에 대해 서로 다른 vintage의 revision covariance.
- 같은 vintage의 서로 다른 미래 target에 대한 cumulative demand covariance.
- 같은 조립 BOM을 공유하는 여러 품목의 공동 부족 위험.
- 같은 경로/도크를 쓰는 트럭의 ETA 오차와 demand uncertainty의 상관.

실제 납품 리드타임 L과 미래 수요가 독립이 아니라면 다음 전분산 법칙을 사용해야 한다.

$$\operatorname{Var}(E_L\mid\mathcal I_d)=
E[\operatorname{Var}(E_L\mid L,\mathcal I_d)\mid\mathcal I_d]
+\operatorname{Var}(E[E_L\mid L,\mathcal I_d]\mid\mathcal I_d).$$

이는 $L$과 오차가 관련된 경우도 성립하는 항등식이다. 랜덤 L의 평균만 대입하는 것은 일반적으로 동등하지 않다. ETA에 대해 교정할 때는 그 당시 알려진 경로·도크 상태를 써야 한다. 실제 L을 미리 알고 적용하는 oracle은 운영 정책과 별개이다.

### 5.2 재고분산이 작아져도 개선을 의미하지 않는 예

단순 보충 노출기간의 시작 재고 목표를 $S_L=\widehat D_L+b_L$, 실제 누적 요구를 $D_L$이라 하고 해당 기간 끝 순재고를 $I_L=S_L-D_L=b_L-E_L$로 하자. b가 고정 상수이면

$$\operatorname{Var}(I_L)=\operatorname{Var}(E_L),\qquad E[I_L]=b_L-E[E_L].$$

따라서 점예측이 같은 상태에서 분포교정 방법이 고정 안전재고 b만 바꾸면, 이 단순 구조의 순재고분산은 전혀 바뀌지 않는다. 부족 확률과 평균 보유량은 바뀔 수 있다. 재고분산 감소를 분포교정의 필요조건으로 삼으면 참된 교정도 잘못 기각한다.

또한 실제 가용 재고 $I^+=\max(I,0)$의 분산은 부족 상태를 0으로 잘라내므로, 공급을 완전히 끊어 매번 0재고가 되는 정책은 분산 0이 될 수 있다. 결코 좋은 정책은 아니다. 다음 모두를 병기한다(자체 제안):

| 지표 | 정의 / 단위 |
|---|---|
| 순재고 분산 | $\operatorname{Var}(I)$, EA²; backlog를 음수로 표시 |
| 보유재고 평균 | $E[I^+]$, EA |
| backlog 평균 | $E[(-I)^+]$, EA |
| 부족 발생률 | $\sum_i\mathbf1(I_i<0)/n$, 평가 노출기간 기준 |
| 누적 미충족 수량 비율 | 충족되지 않은 EA / 전체 요구 EA; 중복 backlog 집계 규칙 별도 |
| 주문 변동 증폭 | $\operatorname{Var}(Q)/\operatorname{Var}(D)$, 무차원; 분모 양수일 때 |
| 운용비용 | 기존 장부와 수정 장부의 동일 horizon 비용 차이 |
| OTIF | 판 내부 due 작지 중 due까지 완결된 작지 수 / 해당 작지 수 |

재고·주문 변동과 서비스의 별도 평가 근거: Petropoulos et al. (2019), https://doi.org/10.1016/j.ijforecast.2018.01.004 ; Chen & Lee (2009), https://doi.org/10.1287/mnsc.1080.0983 .

## 6. 실제 실행한 재현 가능한 합성 반례

### 6.1 목적과 사전 정의

본 조사에서 실제로 Python/NumPy로 실행했다. 외부 원자료가 아닌 **의도적으로 만든 반례 및 검정기의 unit test**이다. 실제 자동차 실증 수치로 읽으면 안 된다.

한 보충 의사결정 에피소드에 하나의 발행 시각과 최대 8개 이후 목표 bucket이 있다고 가정한다. 단위는 EA 및 bucket이며 실제 자동차 시간으로 환산하지 않는다. 각 에피소드는 독립이며, 충분한 자재가 있으면 목표 stock-up-to에 즉시 맞춘 뒤 노출기간 동안 추가 입고가 없고, 종료 시 순재고와 backlog를 평가하는 한 기간 누적 수요 모형이다. 현실의 중첩 주문, 트럭 용량, 품목 BOM, 반복 보충 및 정책이 발생시키는 발행 스케줄은 제외한다.

원 공표 점예측 $F_j=100$ EA, 시각 d에서 관측 가능한 두 상태 $X=\pm1$을 각 확률 1/2로 선택한다. 편차 생성은

$$e_j=\theta X a_j+Z+U_j,\qquad a_j=2j,\quad j=1,\ldots,8.$$

$Z=\pm3$ EA 공통 충격(확률 각각 1/2), $U_j$는 −4~4 정수 균등 오차, 서로 독립. 실제 수요 $D_j=100+e_j$이므로 이 설정에서는 모두 음이 아닌 정수 EA이다. $\theta=1$은 학습 및 동일 체제 시험, $\theta=-1$은 학습 관계가 뒤집힌 별도 holdout이다. h=j bucket이며 X는 결정 전 알고 있으나 실제 e 및 Z/U는 알 수 없다. $\theta$는 시험에 알려주지 않는다.

각 에피소드에서 모든 팔의 실제 수요와 X를 동일하게 사용한다. 이는 정책을 비교할 때 예측 자체가 실제 수요를 바꾸는 오류를 제거한다. 표본: 학습 4,000개 episode (seed 101), 독립 holdout A 5,000개 (seed 102, $\theta=1$), 독립 holdout B 5,000개 (seed 103, $\theta=-1$). L=1,2,4,8을 비교하고 각 팔의 파라미터는 학습에서만 적합한다. A와 B는 서로 별도 체제 시험이며 A/B 사이의 난수 자체는 짝이 아니다. 각 체제 내 팔끼리 짝을 맞춘다.

### 6.2 기준과 후보

| 팔 | 평균 보정 | 누적오차 분산/안전재고 |
|---|---|---|
| B0 | 전체 h를 풀링한 평균 잔차×L | pooled variance×L, 95% normal quantile |
| B1 | 학습 에피소드 누적오차의 평균 | L별 누적오차의 직접 표본분산·경험적 95% 분위수; h별 잔차 모형 없음 |
| H-diag | X별·h별 평균 잔차 | 보정 잔차의 h별 분산 합, 공분산 무시, normal 95% 분위수 |
| H-joint | H-diag와 동일 평균 | 같은 origin의 누적 보정 잔차 경험적 분산 및 95% 분위수 |

B1은 단순 모형이지만 중요한 강한 기준이다. L을 전혀 고려하지 않는 허수아비만 이기는 것은 복잡한 h별 모형의 근거가 되지 않는다. B1은 순수 horizon 독립 모형이 아닌 **집계 수준의 리드타임 교정 모형**이다. B0 대비 B1의 차이, B1 대비 H-joint의 차이, H-diag 대비 H-joint의 차이를 별도로 해석한다. B0와 H-diag에 정규분포를, B1/H-joint에 경험적 분위수를 사용했으므로 공분산 효과와 분포 형태 효과를 완전히 인과 분리한 실험은 아니다. 실제 적용시에는 분포군을 동일하게 고정한 추가 factorial 시험이 필요하다.

각 팔의 $S_L=100L+\widehat\mu_L(X)+b_L$, $I_L=S_L-\sum_{j=1}^LD_j$. 표본분산은 ddof=1(EA²), 부족률은 부족 episode / 5,000×100(%), 비용은 $E[I_L^++9(-I_L)^+]$(cost/episode)이다. 비용 1:9는 예시 설계 파라미터로 TAKT 장부 추정치가 아니며, 95% 목표와 비용 최소 분위수 90%가 동일하지 않으므로 비용과 95% 서비스 목표를 구분해 판정한다.

### 6.3 재현 코드 — 실제 실행한 계산

NumPy가 설치된 Python에서 실행. RNG는 default_rng(seed)를 이용하며 학습·시험의 모든 생성 규칙과 분위수 방법을 고정했다. 패키지 버전에 따른 RNG 구현 변경 여부는 재현 환경에서 기록한다. 생성 과정에서 실제 파일이나 Git 저장소의 코드 변경은 하지 않았다.

~~~python
import numpy as np

def episodes(seed, n, flip=1):
    r = np.random.default_rng(seed)
    x = r.choice([-1, 1], n)
    a = np.arange(2, 17, 2)
    z = r.choice([-3, 3], n)
    u = r.integers(-4, 5, size=(n, 8))
    return x, flip*x[:, None]*a + z[:, None] + u

x, e = episodes(101, 4000)
bias = e.mean()
sig = e.std(ddof=1)
means = {s: e[x == s].mean(axis=0) for s in [-1, 1]}
res = e - np.array([means[s] for s in x])

for seed, flip in [(102, 1), (103, -1)]:
    xx, ee = episodes(seed, 5000, flip)
    mm = np.array([means[s] for s in xx])
    print("case", flip)
    for L in (1, 2, 4, 8):
        raw = ee[:, :L].sum(axis=1)
        etrain = e[:, :L].sum(axis=1)
        rtrain = res[:, :L].sum(axis=1)
        vs = res[:, :L].var(axis=0, ddof=1).sum()
        z = 1.6448536269514722
        arms = [
            ("B0", L*bias, z*sig*np.sqrt(L), L*sig**2),
            ("B1", etrain.mean(),
             np.quantile(etrain-etrain.mean(), .95, method="higher"),
             etrain.var(ddof=1)),
            ("H-diag", mm[:, :L].sum(axis=1), z*np.sqrt(vs), vs),
            ("H-joint", mm[:, :L].sum(axis=1),
             np.quantile(rtrain, .95, method="higher"),
             rtrain.var(ddof=1)),
        ]
        for arm, c, b, vpred in arms:
            I = b - (raw-c)
            metrics = [
                vpred,
                I.var(ddof=1),
                100*(I < 0).mean(),
                np.maximum(I, 0).mean() + 9*np.maximum(-I, 0).mean(),
                I.mean(),
            ]
            print(L, arm, *(round(float(t), 1) for t in metrics))
~~~

### 6.4 실행 결과

각 행은 5,000개 holdout episode의 결과이다. Vpred는 학습으로 예측한 누적 잔차 분산, VI는 holdout 순재고 분산, 부족률은 %, J는 평균 예시 비용(cost/episode). 모든 값은 직접 실행 출력의 소수 첫째 자리이다. Vpred는 holdout 두 체제에서 같아야 한다.

| L (bucket) | 팔 | Vpred (EA²) | A: VI (EA²) | A: 부족률 % | A: J | B: VI (EA²) | B: 부족률 % | B: J |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | B0 | 115.7 | 19.4 | 0.0 | 17.3 | 19.6 | 0.0 | 17.4 |
| 1 | B1 | 19.5 | 19.4 | 2.5 | 8.2 | 19.6 | 2.5 | 8.3 |
| 1 | H-diag | 15.8 | 15.4 | 5.1 | 6.8 | 30.9 | 13.5 | 9.8 |
| 1 | H-joint | 15.8 | 15.4 | 2.5 | 7.0 | 30.9 | 10.8 | 9.7 |
| 2 | B0 | 231.4 | 84.0 | 0.0 | 24.3 | 85.4 | 0.0 | 24.5 |
| 2 | B1 | 82.6 | 84.0 | 4.5 | 15.9 | 85.4 | 4.3 | 16.1 |
| 2 | H-diag | 31.1 | 48.7 | 8.8 | 11.1 | 187.9 | 28.8 | 31.1 |
| 2 | H-joint | 49.1 | 48.7 | 4.8 | 11.7 | 187.9 | 25.2 | 27.9 |
| 4 | B0 | 462.8 | 567.5 | 8.3 | 36.8 | 564.1 | 7.8 | 37.2 |
| 4 | B1 | 551.8 | 567.5 | 5.1 | 37.3 | 564.1 | 4.5 | 37.8 |
| 4 | H-diag | 61.8 | 168.8 | 21.2 | 21.1 | 1728.3 | 49.0 | 143.1 |
| 4 | H-joint | 167.5 | 168.8 | 4.4 | 19.7 | 1728.3 | 48.0 | 121.6 |
| 8 | B0 | 925.5 | 5803.3 | 39.2 | 177.2 | 5773.2 | 37.2 | 174.1 |
| 8 | B1 | 5687.7 | 5803.3 | 4.9 | 102.9 | 5773.2 | 4.3 | 105.3 |
| 8 | H-diag | 124.5 | 627.5 | 38.6 | 50.9 | 21058.5 | 49.0 | 630.6 |
| 8 | H-joint | 623.7 | 627.5 | 4.9 | 35.0 | 21058.5 | 49.0 | 573.5 |

평균 순재고도 다음과 같이 실제 출력했다. 이는 분산뿐 아니라 재고 수준의 차이가 운용비용과 부족률을 바꾸는 이유를 보여준다.

| L | 팔 | A 평균 순재고(EA) | B 평균 순재고(EA) |
|---:|---|---:|---:|
| 1 | B0 | 17.3 | 17.4 |
| 1 | B1 | 7.9 | 8.0 |
| 1 | H-diag | 6.5 | 6.6 |
| 1 | H-joint | 6.9 | 7.0 |
| 2 | B0 | 24.3 | 24.5 |
| 2 | B1 | 14.9 | 15.1 |
| 2 | H-diag | 9.3 | 9.5 |
| 2 | H-joint | 11.2 | 11.4 |
| 4 | B0 | 33.7 | 34.6 |
| 4 | B1 | 35.6 | 36.5 |
| 4 | H-diag | 13.0 | 13.9 |
| 4 | H-joint | 18.6 | 19.5 |
| 8 | B0 | 46.2 | 49.1 |
| 8 | B1 | 100.7 | 103.5 |
| 8 | H-diag | 18.6 | 21.5 |
| 8 | H-joint | 33.2 | 36.2 |

### 6.5 무엇을 반증했는가

1. A의 L=8에서 H-joint는 B1 대비 순재고분산 627.5 대 5803.3, 부족률은 두 팔 모두 4.9%로 나왔다. 조건부 평균과 공동오차 구조가 안정적으로 유지되는 이 합성 사례에서는 복잡한 교정이 가치 있다.
2. 같은 A에서 H-diag는 H-joint와 순재고분산이 627.5로 같지만, 부족률 38.6% 대 4.9%이다. 동일 점예측에서 고정 buffer를 바꾸면 분산은 변하지 않는다는 제5절 항등식의 실험 확인이다. 분산만 보고 두 정책을 동등하게 판단하면 실패한다.
3. B에서는 상태와 편향의 부호가 뒤집혔다. L=8에서 H-joint의 VI는 21,058.5 EA², 부족률 49.0%, 비용 573.5인 반면 B1은 각각 5,773.2 EA², 4.3%, 105.3이다. 학습에서 잘 맞던 조건부 분포를 고정했을 때 오히려 단순 집계가 훨씬 안정적일 수 있다.
4. 이 계산은 holdout의 방향 반전이 의도적으로 구성된 stress test이다. 실제 자동차에서 이런 빈도로 발생한다거나 이 수치 크기가 재현된다는 주장은 아니다. 외부 연구와의 연결은 Teunter et al. (2018)의 음의 정보공유 가치 https://doi.org/10.1016/j.ejor.2018.04.040 및 조건부 예측 성능 검정 Giacomini & White (2006) https://doi.org/10.1111/j.1468-0262.2006.00718.x 이다.

본 실험은 단일 발행 origin에서 여러 미래 target을 갖는 누적 수요 반례이다. 동일 target의 여러 발행 vintage에서 MMFE revision 효율성을 실제로 재현한 것은 아니다. 해당 실험은 아래 공개 데이터 또는 내부 계측으로 별도 진행해야 한다. 표본외 confidence interval, 실제 트럭 DES 정책 결과, 공개자료 holdout 실측 분산: 이번 조사에서는 not found.

## 7. 공개 자료로 다시 실행할 반증 시험

실제 자료로 확인해야 할 최소 시험을 다음과 같이 제안한다. 제6절과 달리 이 절은 실행 결과가 아닌 재현 절차이다.

### 7.1 공개 대조군: FluSight 고정 아카이브

데이터 https://doi.org/10.5281/zenodo.12686773 ; https://github.com/cdcepi/Flusight-forecast-data/releases ; 형식 https://github.com/cdcepi/Flusight-forecast-data/blob/master/data-forecasts/README.md ; 논문 재현 코드 https://doi.org/10.5281/zenodo.12625724 .

1. 위 archive의 고정 release를 저장하고 SHA-256과 출처, 모델별 이용 조건 및 truth 공개 버전을 기록한다. 2021–22와 2022–23 시즌별 truth는 논문 재현 코드의 snapshot을 우선 사용한다. 같은 release 기준 비교와 다른 truth snapshot 민감도를 별도로 기록한다.
2. 하나의 모델(FluSight ensemble) 및 고정 지역을 선택한다. 전체 지역도 수행하되 미국 합계와 주 합계를 중복 가중하지 않는다. model × location × target_end_date × forecast_date로 중복 제거하고, type=quantile/quantile=0.5로 점예측을 구성한다. target label에서 1~4주 horizon을 추출하고 실제 주 종료일과 일치하는지 확인한다. 0.025 및 0.975 분위수를 95% 구간으로 사용한다. 선택 기준과 결측을 로그에 남긴다.
3. 같은 target 날짜에 대한 여러 forecast_date를 사용해 r 및 MSE 차이를 구한다. 초단기와 장기를 비교할 때 같은 목표에서 양쪽 예측이 있는 paired cohort를 사용한다. 예측 누락 자체의 빈도와 이유도 집계한다.
4. 누적 수요 실험은 동일 forecast_date에서 다음 L=1,2,3,4개 주의 예측 중앙값과 실제 입원 수를 합한다. 여기서 주별 중앙값의 합을 합계분포의 중앙값이라고 부르지 않고 단지 누적 기준점으로 사용한다. 누적 오차의 empirical quantile은 origin별 잔차 벡터에서 추정한다.
5. 2021–22로 교정하고 2022–23을 완전 holdout으로 유지한다. B0/B1/H-diag/H-joint를 동일 완전 관측 origin에 적용한다. x를 사용한다면 예측 당시 관측 가능한 lagged truth만 사용한다. 최종 revision된 실제값으로 x를 구성하지 않는다. 실제 관측이 적은 그룹은 shrinkage를 쓰거나 평가 불능으로 남긴다.
6. 95% coverage, WIS, 동일 쌍점수 차이, $V_L^{\rm pred}/V_L^{\rm obs}$, 노출기간 끝 순재고와 부족률/평균 보유량을 계산한다. MWh나 입원 수를 실제 부품 EA로 환산하지 않는다.
7. 급격히 증가하는 실제 입원 구간을 평가 후 분류하여 stress subgroup 성능을 별도로 발표할 수 있다. 이 분류를 온라인 입력으로 되돌려 사용하지 않는다. 모델별 제출 공백과 그 분모를 별도 표시한다.

이미 발표된 6/23, 12/18 baseline 초과 성능은 이 공개 벤치마크에서 단순 모델을 이기지 못하는 경우가 많다는 외부 실증 근거이다. 새 B0/B1/H-diag/H-joint의 실제 season holdout 결과는 not found(이번 조사 미실행). https://doi.org/10.1038/s41467-024-50601-9

### 7.2 짧은 horizon 공개 검증: AEMO

공식 스냅샷과 half-hourly actual 자료를 동일 지역·INTERVAL_DATETIME으로 맞추고, 파일 공표시각이 결정시각 이전이라는 조건을 추가한다. $h=(\text{target interval end}-\text{available time})/30\text{min}$으로 정의한다. 1,2,4,8,16,24개 30분 구간을 예시 비교 범위로 선택할 수 있으나, 해당 범위의 각 h가 실제 자료에 존재하는지 먼저 확인해야 한다. 13개월 rolling 보존 범위 중 충분한 완전 기간을 내려받아 원시 파일을 고정하고, 시간상 앞 2/3를 학습, 뒤 1/3을 holdout으로 잠그는 것이 제안이다. 실제 보존 기간과 파일 버전 확인 전에는 날짜를 단정하지 않는다.

AEMO의 공식 operational actual/forecast와 scheduled demand predispatch의 정의가 맞는지 검증한다. POE50은 중앙값, POE90~POE10은 중앙 80% 구간으로 평가할 수 있다. 30분 평균 MW 값에 0.5h를 곱한 MWh로 누적 비교한다. 공식 자료는 상업적 사용 목적이 아니라는 제한이 있으므로 원자료를 프로젝트에 상업적으로 재배포하지 않는다. https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/operational-demand-data ; https://visualisations.aemo.com.au/aemo/nemweb/mmsdatamodelreport/electricity/mms%20data%20model%20report_files/MMS_96.htm

### 7.3 우리 시뮬레이터의 실험: 계측을 먼저, 분포 생성과 정책 평가를 분리

내부 작지·수요 진실값(시뮬레이션이 이미 생성한 외생 수요)과 실제 배차가 볼 수 있는 예측 스냅샷을 구분한다. 수요가 사전에 생성되더라도 예측 생성 모듈이나 배차 정책이 미래 실제값을 직접 조회하게 하지 않는다. 합성 예측 시나리오는 수요와 조건부 신호를 함께 생성하거나 외부 snapshot replay로 처리한다. 단순히 미래 실제값에 임의 노이즈를 더하는 방법은 실제 정보구조의 검증이 아닌 oracle 주변의 stress scenario로 표시한다.

제안 비교 팔:

| 팔 | 목적 |
|---|---|
| C0 | 현재 운영 기준판: 동일한 작지 생성기/트럭 정책/입력 정보, 예측 오차 설정 변경 없음 |
| C1 | 강한 단순 기준: 동일한 학습 자료의 누적 L별 residual 분포 또는 pooled/shrinkage 모형 |
| C2 | h별 분포, 수정 편향 및 평균·공분산 검증 후 도입, 동일 배차 정책 |
| C3 | C2 + 동일 예산에서 조정한 배차·안전재고 레버; C1도 같은 탐색 예산 허용 |
| C4 | 체제 변화, 취소, 납기 이동, 신뢰 하락, ETA 교란 stress; C1/C2 모두 동일 외생 경로에 노출 |

검증 설계는 다음 두 단계로 분리한다. ① 고정 데이터에서 확률 예측의 교정 능력을 확인한다. ② 공통 외생 demand path, 경로 충격 및 초기 재고에서 실제 정책을 비교한다. 두 단계 사이에서 test를 보고 파라미터를 다시 맞추지 않는다.

h는 예시로 0~30분, 30분~2시간, 2~8시간, 8~24시간, 1일 이상으로 분류할 수 있으나 이는 설계 제안일 뿐 관측 분포가 이 구간에서 달라진다는 근거가 아니다. 실제 발행·배차 cadence 및 표본 수에 맞춰 사전 고정한다. 30초/tick이므로 1시간=120 tick, 하루=2880 tick이라는 단위 환산만 적용한다. 8.6일보다 긴 미래를 검증하려면 여러 run을 독립적으로 이어 붙일 수 있는 외생 생성 규칙 또는 더 긴 자료가 필요하다. 기존 문헌의 주 단위 정확도를 30초마다 독립 noise로 전환하지 않는다.

holdout은 예를 들어 Leipzig 계열 학습·검증, Asan 또는 다른 독립 판의 완전 holdout으로 지정하고, 검증 후 나머지 판에 순차적으로 실시한다. 지역 고유 수요·업데이트 cadence·계약·route가 다르므로 지역 이름만으로 같은 계수를 추정하지 않는다. 실험 전에는 사용 가능한 원자료 및 판정 계약으로 실제 분할을 확정한다.

난수는 동일 seed뿐 아니라 외생 사건의 고정 ID/stream을 기준으로 묶는다. 정책 변경으로 난수 호출 순서가 바뀌어 demand가 달라지는 것을 검사한다. 같은 seed가 모든 이후 외생 충격을 동일하게 보장한다는 가정을 두지 않는다. 판별은 쌍별 비용·OTIF·재고 지표 차이에 기반하고, 겹치는 목표·반복 tick을 유효 표본 수로 세지 않는다.

### 7.4 종료 장부 때문에 좋은 예측을 나쁘게 판정할 수 있음

기존 장부가 완료 순간에만 지각비용을 부과하는 사용자 제공 정의에 따르면, 종료 H까지 아직 열린 지각 주문은 누적된 지각이 있음에도 평가 비용이 0이다. 이는 선행 보고서가 이미 지적한 결함이므로 여기서는 예측 교정 기각의 교란변수로만 사용한다.

종료시각 H, due $d_i$, 완료 $C_i$, 수량 $q_i$, 단위율 $r_i$를 고정하면 현재 장부와 종료까지 발생한 지각 누적 하한 장부는 다음처럼 구분된다.

$$C_{\rm close}(H)=\sum_{i:C_i\le H}r_iq_i(C_i-d_i)^+,$$
$$C_{\rm elapsed}(H)=\sum_{i:C_i\le H}r_iq_i(C_i-d_i)^+
+\sum_{i:C_i>H}r_iq_i(H-d_i)^+.$$

두 번째는 종료시 이미 경과한 지각만을 추가한 것이며 미래 지각은 포함하지 않는 하한이다. 마지막 식의 open order는 종료 시 미완료 작지이고, $r_i$의 단위는 cost/(EA·tick)이다. 부분완료의 과금 규칙이 기존 작지 단위와 다르면 그 규칙을 먼저 고정한다. $C_{\rm elapsed}$의 증가와 완료 시 지각 최종액은 동일 목표가 아니다.

따라서 C0~C4의 forecast 품질과 실제 정책 효과를 비교할 때 기존 장부, 종료 경과분 장부, 가능하다면 공통 종료 후 drain-down의 최종 작지 지각을 나란히 계산한다. drain-down이 실제로 종료될 보장은 따로 두며 불능인 주문을 별도 기록한다. due가 판 안에 있는 작지는 미완료라도 OTIF 분모에서 제외하지 않는다. 정지 비용·연장 운송비·재고의 귀속기간도 팔 사이에서 동일하게 사전 잠근다. 이 절은 현재 내부 장부 정의에서 도출한 자체 회계 조정 제안으로 외부 문헌 실증값을 인용한 것이 아니다.

## 8. 기각 계약: 어느 결과면 h별 모형을 채택하지 않는가

사전등록 시 표본 수, 유의수준/신뢰구간, 최소 경제적 차이 $\epsilon_J$, OTIF 허용 악화 $\epsilon_O$, coverage 허용오차 $\delta_h$를 프로젝트의 기존 판정 계약 및 계측 정밀도에 맞춰 확정해야 한다. 해당 숫자의 외부 보편 기준: not found. 아래는 제안할 판정 구조이다.

| 가설 | 비교/증거 | 기각·보류 조건 |
|---|---|---|
| H1: h에 따라 분포가 달라야 함 | pooled B0, aggregate B1, h별 H; 동일 목표 proper score 및 coverage | 표본외 차이가 일관되지 않거나, 강한 B1 대비 실용 개선이 없으면 추가 복잡도 보류 |
| H2: 가까운 수정은 정보 개선임 | matched FVA 및 다중 revision 회귀 | FVA 음수 또는 합리성 제약 반복 기각: 무편향 MMFE 강제 금지 |
| H3: 조건부 모형이 이전됨 | 분리된 판·시즌·업데이트 체제 | 특정 상태에서 현저한 coverage 붕괴, holdout에서 편향 방향 반전: 해당 범위 도입 금지 또는 fallback |
| H4: h별 marginal이 joint 위험을 표현 | L별 누적오차 실제 분산/분위수 vs 예측 | 누적 variance/coverage가 체계적으로 빗나가면 독립 residual 생성 금지 |
| H5: 좋은 예측이 운용 성과 개선으로 연결 | 동일 외생 수요·seed, 동일 정책 및 탐색 예산의 paired DES | OTIF/정지/지각/비용 개선 근거 없음, 서비스 악화 또는 새로운 법규 위반/blocked 작지: 정책 도입 불가 |
| H6: 기존 장부가 공정한 평가 | 종료 경과 장부와 원래 장부·drain-down 병기 | 미완료 주문을 밀어낸 효과가 절감 대부분이면 비용 개선 주장 기각 |

형식상 점수 개선은 $\Delta_S=S_H-S_B$로, 비용은 $\Delta_J=J_H-J_B$, 정시율은 $\Delta_O=O_H-O_B$로 계산한다. 사전에 예를 들어 CI 상한 $\Delta_J<-\epsilon_J$와 CI 하한 $\Delta_O>-\epsilon_O$를 요구하는 구조를 둘 수 있으나 수치 마진은 사용자 지정 전 확정하지 않는다. H1에서 표본외 성능 차이를 발견하지 못한 것은 두 모형이 동일하다는 증거가 아니다. 차이 검정이 약하거나 표본이 부족할 때는 inconclusive, 사전 정의한 동등성/비열등 기준을 통과할 때만 그 판정을 한다. 조건부 predictive ability 검정 및 모형 오지정 대응: Giacomini & White (2006), https://doi.org/10.1111/j.1468-0262.2006.00718.x .

업데이트된 계획이 늦어져 실제 행동이 불가능한 상황이라면 새 정보가 통계적으로 우수해도 기대 장부 개선은 0일 수 있다. 반대로 예측이 정확하지 않아도 보수적·평활화 정책이 장부에서 우수할 수 있다. 관련 연구: Chen & Lee (2009), https://doi.org/10.1287/mnsc.1080.0983 ; Teunter et al. (2018), https://doi.org/10.1016/j.ejor.2018.04.040 ; Kourentzes et al. (2020), https://doi.org/10.1016/j.ijpe.2019.107597 .

## 9. 확인 범위와 남은 결손

- 기존 Q101 일반 보고서를 실제로 열어 비교했다. 이미 사용한 자동차 논문, MMFE·calibration 기본 자료를 반복하는 대신 다른 반례를 우선했다.
- 원 논문 출판사/저자 기관 페이지 및 공개 원문, 공식 데이터 문서를 검색하고 확인했다. 일부 출판사 페이지는 403/429 또는 cache miss로 본문 접근이 안 되어 출판사 색인/초록 및 저자 기관 자료로 제한했다. PDF 화면 렌더링도 cache miss였으므로 수치 표는 확보된 PDF 텍스트에 근거했다. 모든 논문의 전체 본문·원자료를 독립적으로 재현했다고 주장하지 않는다.
- 합성 반례는 실제 Python 실행 결과이며, 8개 horizon·1:9 비용·95% 분위수·체제 반전은 자체 선택한 stress 설계다. 에피소드 기반 한 품목 모형이므로 다단계 실제 DES의 재고분산, 교통/도크/부품 동시성 결과가 아니다.
- 자동차 5개 지역의 공개 공급망 vintage–actual 자료, h별 EA 오차분포, firm/soft 수정확률, ETA 공동분포, 자동차 직접 replication failure, 단일한 적정 h별 숫자: not found.
- 공개 benchmark 데이터의 실제 다운로드·코드 전 과정 및 held-out 재고 결과: not found(이번 조사에서는 미실행). 공개 연구의 발표 수치와 자체 합성 실행값을 혼합하지 않았다.
- 본 문서는 원 저장소의 신규 연구 문서에 한정한 작업이며 시뮬레이터의 실제 코드, 판정 계약 또는 모델 파라미터를 변경하는 제안 승인은 아니다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 — 최종 권고표

| 우리 사례의 변경 사항 | 뒷받침하는 출처 URL |
|---|---|
| 30초마다 독립 오차를 만드는 대신 발행/수신/결정/고정 납기·수정 납기와 취소를 기록 | https://doi.org/10.1080/09537287.2016.1262079 ; https://doi.org/10.1287/mnsc.1040.0317 |
| 실제 투입량과 미충족 필요량을 구별하여 자재 부족 때문에 참수요가 축소된 것처럼 보이는 오류 방지 | https://doi.org/10.1257/mic.5.4.1 |
| 가까운 h의 MSE 감소나 평균 0 수정량을 강제하지 않고 다중 revision/FVA 및 손실 목적 검증 | https://doi.org/10.1080/07350015.2012.634337 ; https://doi.org/10.1016/j.jeconom.2006.07.018 ; https://doi.org/10.1016/j.ijforecast.2024.07.006 |
| 주변 coverage 통과를 조건부 교정 통과로 간주하지 않음; 누락·희소 상태 표본 수 보고 | https://doi.org/10.1093/imaiai/iaaa017 ; https://doi.org/10.1038/s41467-024-50601-9 |
| 단순 pooled 모델뿐 아니라 L별 누적오차를 직접 학습한 강한 기준 B1을 사용 | https://doi.org/10.1016/j.ejor.2021.04.017 ; https://doi.org/10.1016/j.ejor.2018.04.040 |
| 실제 재고분산만 목표로 하지 않고 shortage, 평균 재고, 주문변동 및 OTIF/비용을 함께 판정 | https://doi.org/10.1016/j.ijforecast.2018.01.004 ; https://doi.org/10.1016/j.ijpe.2019.107597 ; https://doi.org/10.1287/mnsc.1080.0983 |
| 공개 자료는 방법의 반례 검증용, 자동차 수치 교정은 내부 원시 데이터로만 | https://doi.org/10.5281/zenodo.12686773 ; https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/operational-demand-data ; https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/greenbook |
| 새 공장/체제 holdout에서 교정 붕괴를 명시적으로 기각하고 기준 모형 fallback | https://doi.org/10.1111/j.1468-0262.2006.00718.x ; https://doi.org/10.1016/j.ejor.2018.04.040 ; 본 보고서 제6절 실행 반례 |
