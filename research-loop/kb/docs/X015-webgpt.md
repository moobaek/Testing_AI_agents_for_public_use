---
id: X015-webgpt
question_id: X015
domain: dispatch-loading
source: webgpt
title: 의사결정 손실 중심 예측 교정
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #15 — 도착시각 예측 오차를 줄이는 것과 실제 더 좋은 배차를 고르는 것이 같은 목표인지 따로 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X015 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X015 연구보고서 — 예측 오차가 개선되지 않아도 배차 결정은 개선되는가?

조사일: 2026-11-28 (KST). 대상: TAKT 지역 제조 물류 시뮬레이션. 방법: 일반 웹 검색, 지정 논문의 출판 페이지 및 공개 본문, 후속 비교 연구, 저자 코드·데이터 저장소, 프로젝트의 master 문서 조회 및 별도의 작은 재현 실험. Deep Research는 사용하지 않았다.

## 0. 결론 및 판정

**가능하다. 그러나 TAKT에서 입증된 것은 아니다.** 예측 후 최적화(Predict-then-Optimize)의 목표는 운송 시간/배송 가치의 숫자를 가장 정확하게 맞히는 것과 반드시 일치하지 않는다. SPO/SPO+는 잘못 선택한 결정으로 인해 실제 발생하는 추가 비용(regret)에 학습을 맞춘다. 잘못 지정된 선형 예측 모델이나 얕은 트리에서 이점이 특히 관찰되지만, 잘 지정된 모델·충분한 데이터·강한 잡음·다른 최적화 구조에서는 일반 회귀가 동등하거나 더 우수할 수 있다. 근거: Adam N. Elmachtoub, Paul Grigas (2022, Management Science 68(1), 9–26; 온라인 2021-03-12), https://doi.org/10.1287/mnsc.2020.3922 ; Adam N. Elmachtoub, Jason Cheuk Nam Liang, Ryan McNellis (2020, ICML, PMLR 119, 2858–2867), https://proceedings.mlr.press/v119/elmachtoub20a.html ; Jayanta Mandi et al. (2024, JAIR 81, 1623–1701), https://doi.org/10.1613/jair.1.15320 .

권고는 **결정 시점의 공동 배차 후보를 동일하게 생성하고, 일반 MSE/MAE 회귀와 SPO+ 또는 SPO-tree 회귀만 교체하며, 같은 최적화기로 실행한 결과를 기존 전체 비용 장부와 정시율 및 법적·물리적 제약으로 평가**하는 것이다. 강화학습 정책, 보상함수 개조, 트럭 추가, 수요 재설계가 필요한 연구가 아니다.

| 항목 | 판정 | 근거 또는 제한 |
|---|---|---|
| 예측 오차와 결정 오차의 불일치 | 확립된 수학적 사실 | https://arxiv.org/abs/1710.08005 |
| SPO+의 선형 목적함수 적용·조건부 일관성 | 조건을 만족할 때 확립 | https://arxiv.org/pdf/1710.08005 |
| 작은 비선형 최단경로 문제의 이점 | 출판된 실험 근거 | https://proceedings.mlr.press/v119/elmachtoub20a/elmachtoub20a.pdf |
| MSE가 악화되면서 regret이 감소하는 사례 | 후속 실험 및 본 조사 소형 재현 | https://arxiv.org/pdf/2206.14234 |
| 모든 데이터·최적화기에 DFL 우위 | 부정됨; 문제별로 상이 | https://arxiv.org/html/2307.13565 |
| 실제 29대 트럭 판의 개선율, 학습 시드 및 실행 결과 | not found / 미실행 | 프로젝트 문서는 조회했지만 실행기·후보별 원시 라벨·미관측 시드 결과를 확보하지 못했다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md |

**증거 수준 표기**: [정리] 수학적 정의·정리, [실험] 논문이 보고한 특정 조건의 측정, [관행/설계] 재현·운영을 위한 선택으로 제안하는 사항, [미확인] 직접 근거 없음. 출판된 합성 문제를 실제 제조 물류의 검증으로 취급하지 않는다.

## 1. 프로젝트 경계와 연구 계약

내부 출처: 프로젝트 첨부 00-PROJECT-BRIEF.md (2026-11-28, 내부 요약·잠정 측정); 저장소의 공개 가능한 대응 문서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md 및 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md . 과제 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/prompts/X015.md .

내부 브리프의 Leipzig 판(EU-LEIPZIG)은 1틱 30초, 24,780틱(약 8.6일), 비교 대상 29대 차량이다. 공장에서는 수요·라인 가용성·모든 구성품 재고가 충족되어야 배치 착수가 가능하다. 기존 장부는 정지, 작지 닫힘 시 지각, 임금, 연료, 감가상각, 마모, 자본, 재고 보유, 통행료, 숙박 등이다. 지역 판과 법적 규칙은 현 엔진이 적용하는 것을 그대로 사용한다. 이 숫자는 문헌의 실측이 아닌 프로젝트 설정이다. 내부 근거: 위 두 프로젝트 문서.

내부 체크리스트에 따르면 빈 복귀 옵션의 기존 15짝 실험은 정시율 +3.06%p였지만 비용 개선 방향이 확정되지 않았다. 판정 계약을 만족하지 못했고 기본 복귀 레버 0을 유지하는 결정이 기록되어 있다. 29→40대에서 구한 차량시간 평균값 2.16은 개별 투어의 일정한 기회비용으로 간주하지 않는다. 본 과제에서 복귀 레버, 차량 수, 차량 종류·초기상태, 물리 모델, 법적 제약, 외생 수요 및 가격은 고정한다. 내부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

특히 현재 지각 장부가 닫히지 않은 작지에 비용을 부과하지 않는 구조라는 내부 문제제기가 있다. 원래 평가 장부는 바꾸지 않되, 미완료·연체 잔량을 별도 진단한다. 누락된 지각비를 실험 중 몰래 보정하지 않는다. 대안 장부 실험을 할 경우 별개의 명시적 팔과 판정으로 분리한다. 내부 근거: 같은 체크리스트 9절.

## 2. 지도학습의 정확한 문제 정의

### 2.1 결정 시점과 입력

[설계] 각 배차 기회 i의 시뮬레이션 시각 t_i 직전 상태 s_i, 공개된 정보의 집합 F_t, 가능한 공동 결정 집합 A(s_i)를 기록한다. 모델 입력 x_i = phi(F_t)만 허용한다. 정보 공개 시각 published_tick ≤ t_i와 실제 관측 시각 event_tick ≤ t_i를 둘 다 검사한다(미리 공개된 계획은 미래 계획 시각을 가질 수 있으나 실제 미래 사건은 불가). 기존 규칙이 현재 알 수 없는 엔진 내부 난수·숨은 고장도 모델이 직접 읽지 못하게 한다. 지도학습과 하류 최적화의 분리 근거: https://arxiv.org/pdf/1710.08005 ; https://arxiv.org/html/2307.13565 . 다음 스키마는 TAKT용 제안이다.

| 구분 | 허용 입력 및 단위 | 금지 / 유의 |
|---|---|---|
| 시간·도로 | 현재 틱, 교대, 공표된 운행시간표, 거리 km, 당시 알려진 도로속도 km/h, 공개 기상 예보, 최근 관측 지연 | 실제 미래 구간 시간, 완료 후 수정된 기록 |
| 트랙터·운전자 | 위치, 가용 시각, 현재 연결상태, 주행·휴게 누계 tick, 알려진 제원 kg·m | 미래 휴게 발생/위반 여부 |
| 트레일러 | 별도 ID, 공차중량 kg, 허용 용량 kg/m³, 구획·온도조건, 연결 호환성, 현재 적재 | 미래 하역 후 상태를 현재 사실로 입력 |
| 화물 | shipment ID, 품목, 수량과 단위, 중량 kg, 부피 m³, 상하차 장소, 공개된 release/due tick | 아직 공개되지 않은 작지, 실제 완료 시각 |
| 정차·도크 | 현 대기열, 예약 시간창, 알려진 도크 수, 하역량, 서비스시간의 과거 요약 | 실제 미래 도크 대기열, 미래 동시 도착 |
| 생산·재고 | 공장별 품목 잔량, 이미 공개된 BOM·수요·WIP, 동시 구성품 부족량, 주문 여유시간 | 실제 미래 생산 중단, 미래 수요 난수, 작지 최종 닫힘, 미래 재고 |
| 후보 운송 계획 | 정차 순서, 예정 시간·거리, 예정 상하차량, 예상 총/축중, 예정 복귀 상태 | 실제 실행 결과, 정답 최적 행동 |

유효한 과거 통계도 훈련 데이터만으로 적합한다. 시드 번호, 난수 상태, 판 전체를 돌린 후 얻은 통계, oracle의 선택, 결과 장부, 미래에 확정되는 실제 입고시간은 입력 금지다. 동일 실행에서 나온 여러 정차·후보·작지가 같은 미래 사건을 공유하므로 행별 무작위 train/test 분할 대신 전체 시드·실행 그룹을 분리한다. 이 항목은 누출 방지용 실험 설계이며, 원 논문이 TAKT의 스키마를 검증한 것은 아니다. 일반 학습 정의 출처 https://arxiv.org/html/2307.13565 .

### 2.2 라벨: 시간, 가치, 비용 벡터

(1) 순회 시간 라벨 T_ia = t_available_after − t_dispatch [tick], 초로는 30 T_ia. 시작을 배차 승인으로, 끝을 차량이 다음 일을 받을 수 있는 시각으로 고정한다. 이동, 상차대기, 상차, 하차대기, 하차, 필요한 휴게, 연결·해제 및 현 규칙의 복귀를 중복 없이 합산한다. 정차별 도착시간과 화물별 도착시간을 별도로 저장한다. 관측 지평 끝에 끝나지 않았으면 우측 검열(censor)로 표시하고 0이나 임의의 최종 시각으로 치환하지 않는다. [설계; 출발·복귀 정의는 프로젝트 문서] https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

(2) 가치 라벨은 동일 s_i, 동일 외생 난수 시나리오 omega, 동일 평가창 H_i와 후속 정책 pi_0에서 두 갈래를 재실행하여 정의한다.

$$
V_{ia}(\omega)=
C^{stop+late}_{H_i}(s_i,a_0;\omega,\pi_0)
-C^{stop+late}_{H_i}(s_i,a;\omega,\pi_0).
$$

a_0는 합법적인 보류 또는 현 기준 행동; 양수는 생산손실 감소 [판 비용 단위], 음수는 악화이다. 전체 장부로 라벨을 만들 경우 G_ia = C_full(a) − C_full(a_0) [비용 단위]로 최소화한다. 이때 운송 고유비용을 또 더하면 이중 계산이 된다. 축약 장부를 쓰는 경우에만 고유비용 K_ia와 합쳐 c_ia=K_ia−V_ia로 정의한다. V/T는 단위가 비용/tick인 별도 기존 휴리스틱일 뿐 최적 공동 결정의 일반 목적식이 아니다. H_i는 사전 정의한 창이며 사건별로 결과를 보고 조절하지 않는다. 전체 지평 비용 C_full은 최종 채택 심사에 계속 사용한다. [설계; 프로젝트의 do-versus-hold 계획] https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; 일반 결정비용 정의 https://arxiv.org/pdf/1710.08005 .

(3) 동일한 결정에서 대안별 c_i가 필요하다. 실행된 행동의 관측값만 있으면 다른 후보의 실제 시간·가치는 미관측 반사실이다. 지도학습 데이터로 만들려면 고정 후보집합에 대해 checkpoint 복원/공통난수로 분기하거나, 실행된 후보에 대한 편향을 통제할 수 있는 별도 수집 설계를 써야 한다. 미실행 행동의 라벨을 0으로 채우지 않는다. 현재 원시 기록의 후보 전체 및 도착예정 계측은 후속 단계로 남았다는 내부 기록이 있다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md . 잠재 미래를 감독 라벨 생성에만 사용하며 추론 입력으로 제공하지 않는다.

### 2.3 행동 집합과 물리·법적 제약

[설계] a는 트랙터 r, 운전자 d, 트레일러 b, 화물 묶음 L, 정차 순서 sigma, 계획 출발 tick, 도크 예약 및 보류 행동을 포함한다. 동시에 둘 이상의 트럭이 가용하면 각 트럭의 최고 점수 투어를 독립 선택하지 말고 기존 실행 가능 후보를 공동 최적화한다. 현재 엔진이 후보를 제공할 수 없는 조합은 새로 도입하지 않는다.

예를 들어 j를 후보 투어/예약 조합, w_j ∈ {0,1}을 선택 여부, a_rj를 자원 r 사용 여부, Q_r를 현재 자원 수량이라 하면

$$
S_i=\{w:\;Aw\le b,\quad w_j\in\{0,1\},\quad w\text{ passes all existing constraints}\}.
$$

$$
\sum_j a_{rj}w_j\le Q_r,\qquad
\sum_j q_{\ell j}w_j\le q_\ell^{available},
\qquad
\sum_j a_{g\tau j}w_j\le D_{g\tau}.
$$

첫 식은 중복 트랙터·트레일러·운전자 사용 금지, 둘째는 이미 공개된 화물의 중복 배정 방지(q: 품목별 수량, 같은 단위), 셋째는 도크 g의 시각 구간 tau에서 동시 예약 수가 용량 D 이하라는 제약이다. a_gτj는 예약점유 0/1이다. 차량별 보류/배차 중 하나의 선택 제약도 유지한다.

정차 k 후 적재상태는 화물별로 q_{l,k+1}=q_{l,k}+pickup_{l,k}−delivery_{l,k}, 모든 q≥0. 총중량 W_k = W_tractor + W_trailer + Σ_l m_l q_lk [kg], 부피 Σ_l v_l q_lk [m³], 축하중·구획·배치·결속·호환성은 별도 엔진 검사다. 공차와 화물 중량의 합을 축하중으로 오인하지 않는다. 각 화물은 선상차 후하차 및 공개 시간창을 만족해야 하며, 매 정차 뒤 적재변화·트레일러 연결/해제·누적 주행/휴게 상태를 갱신하고 재검사한다. 모든 팔에서 현행 검증기를 동일 호출한다. 새로운 법정 수치·지역별 적재 한도를 이 논문들로부터 정할 근거: not found; 본 연구의 범위는 점수 학습이고 기존 규칙의 개정이 아니다.

선형 목적계수 최적화에서 제약집합이 핵심이라는 문헌 근거: https://doi.org/10.1287/mnsc.2020.3922 . 예측값이 제약 안에 들어가면 실제 불능의 문제가 발생한다는 후속 연구: Jayanta Mandi, Marianne Defresne, Senne Berden, Tias Guns (2025, NeurIPS 38), https://papers.nips.cc/paper_files/paper/2025/hash/ef158a0d4f5364741a571b8d1d44fb1b-Abstract-Conference.html .

### 2.4 최적화와 regret

[정리] 최소화 문제에서 c_i∈R^d는 실제 비용계수 벡터, 예측값 ĉ_i=f_theta(x_i), w∈S_i는 결정 벡터이다. 고정 비용까지 포함해 모든 성분은 일관된 비용 단위(혹은 별도 순수 최단경로 시험의 시간 단위)로 변환한다.

$$
z_i^*(c)=\min_{w\in S_i} c^\top w,\qquad
w_i^*(c)\in\arg\min_{w\in S_i} c^\top w.
$$

예측 후 결정은 w_i^*(ĉ_i)이고, 실제 regret은

$$
r_i=c_i^\top w_i^*(\hat c_i)-z_i^*(c_i)\ge0.
$$

이 부등식은 두 결정이 같은 S_i에 있으며 정확한 최적값을 사용한다는 조건이다. 동률은 고정 순서로 처리한다. 소스: https://arxiv.org/pdf/1710.08005 .

동적 시뮬레이션의 정확한 유한 후보 평가는 J_i(a,omega)=C_full,H(s_i,a;omega,pi_0)로 하고

$$
R_i(a,\omega)=J_i(a,\omega)-\min_{b\in A(s_i)}J_i(b,\omega).
$$

후속 정책과 창이 고정된 국소 regret이며 전체 미래를 아는 최적 정책과 다르다. 최적화기 근사 오차가 있으면 참 최적값이나 확인된 하한과 incumbent를 함께 남긴다. 제한 후보 최저값을 사용했으면 '후보집합 기준 regret'이라고 표시한다. 실행된 상태별 비교와 동일 체크포인트 기준 비교를 구별한다. ex-post oracle은 평가용이며 실행 가능 정책이나 지도학습 입력이 아니다. 공통난수 다중 시나리오에서 min E[J]와 E[min J]는 서로 다르므로 clairvoyant와 기대비용 oracle을 혼동하지 않는다. 일반 regret 출처 https://arxiv.org/html/2307.13565 .

[설계] 안전성은 regret과 별도로 평가한다. 실제 운행시간이 계획보다 길어져 시간창·운전 규칙이 위태로울 때 동일한 기존 재계획/안전 fallback을 호출한다. 수치가 예측된다고 법적 제약을 soft penalty로 바꾸지 않는다.

## 3. SPO, SPO+ 및 해석 가능한 SPO-tree 도출

### 3.1 일반 지도학습과 결정 지향 지도학습

N개 결정 샘플, 샘플 i에서 라벨이 존재하는 성분 집합 M_i, M=Σ_i |M_i|. 동일 단위의 시간 또는 가치 타깃을 각각 평가한다.

$$
MAE={1\over M}\sum_i\sum_{j\in M_i}|\hat c_{ij}-c_{ij}|,
\quad
MSE={1\over M}\sum_i\sum_{j\in M_i}(\hat c_{ij}-c_{ij})^2,
\quad RMSE=\sqrt{MSE}.
$$

MAE, RMSE의 단위는 타깃과 같고, MSE는 타깃의 제곱 단위다. 후보 수가 많아지는 판이 지표를 지배하지 않게 결정별 평균 버전도 별도로 표기한다. 일반 MSE/MAE는 예측기 학습 시 하류 S를 이용하지 않는다. DFL은 다음 결정 비용을 학습의 목표로 한다. 근거: https://arxiv.org/html/2307.13565 .

예측이 꼭 더 정확해야 하는 것이 아님을 보이는 계산 예: 실제 두 후보의 비용 c=(10,12). 예측 A=(11.1,10.9)는 MSE=1.21, 선택 후보 2, regret=2. 예측 B=(1,2)는 MSE=90.5, 선택 후보 1, regret=0. 단위는 비용 및 비용². 이는 직접 구성한 산술 예이며 실측이 아니다. 양의 상수 α로 모든 목적계수를 동일 배율로 바꾸면 순위가 보존되지만 일부 계수만 바꾸거나 목적함수에 다른 고정비를 추가하면 일반적으로 보존되지 않는다.

### 3.2 원래 SPO loss

원논문의 oracle 기반 형태와 동률에 강건한 형태를 구별한다.

$$
\ell_{SPO}^{oracle}(\hat c,c)=c^\top w^*(\hat c)-z^*(c).
$$

$$
\ell_{SPO}(\hat c,c)=\max_{w\in W^*(\hat c)}c^\top w-z^*(c),
\qquad W^*(\hat c)=\arg\min_{w\in S}\hat c^\top w.
$$

두 번째 식은 예측 목적함수의 모든 최적해 중 실제 비용이 가장 큰 것까지 고려한다. 고정 동률 oracle에서는 첫 식으로 실제 배차를 평가하고, 동률 민감도도 기록한다. 정수 문제의 argmin은 예측계수 변화에 따라 불연속적으로 바뀔 수 있어 SPO 자체를 일반 미분법으로 학습하기 어렵다. 출처: Elmachtoub & Grigas, 2022, Management Science, Section 2–3, https://arxiv.org/pdf/1710.08005 .

### 3.3 SPO+의 유도

실제 최적해 w_c=w*(c), 예측 최적해 w_h=w*(ĉ)를 잡는다. 최적성에서 ĉᵀ(w_h−w_c)≤0. 따라서

$$
\begin{aligned}
c^\top(w_h-w_c)
&=(c-2\hat c)^\top(w_h-w_c)+2\hat c^\top(w_h-w_c)\\
&\le (c-2\hat c)^\top(w_h-w_c)\\
&\le\max_{w\in S}(c-2\hat c)^\top(w-w_c).
\end{aligned}
$$

마지막 항을 SPO+로 정의한다. 원논문 방식으로 표현하면

$$
\boxed{
\ell_{SPO+}(\hat c,c)
=\max_{w\in S}(c-2\hat c)^\top w
+2\hat c^\top w^*(c)-z^*(c)
}
$$

$$
= -z^*(2\hat c-c)+2\hat c^\top w^*(c)-z^*(c).
$$

이는 ĉ의 affine 함수들의 최대이므로 ĉ에 대해 볼록하다. 최적화 oracle로 얻는 부분기울기 하나는

$$
g_{\hat c}=2\,[w^*(c)-w^*(2\hat c-c)].
$$

선형 예측 ĉ=B x+b이면 훈련 목적은 (1/N)Σ_i ℓ_SPO+(f_theta(x_i),c_i)+λΩ(theta). B의 부분기울기는 g xᵀ, 절편은 g이다. 신경망도 chain rule로 학습하되 theta에 대한 전체 볼록성은 보장되지 않는다. w*(c_i)는 훈련 전 계산하여 캐시할 수 있으며 2ĉ−c에 대한 최적해는 학습 중 필요하다. 변형 목적계수는 음수가 될 수 있으므로 음수 비용을 처리하지 않는 Dijkstra에 무조건 넣으면 안 된다(유향 비순환 그래프의 DP, 정확한 LP/MILP 혹은 적합한 oracle 사용). 정해진 후보집합에 대한 전수 비교도 가능하다.

출처: Elmachtoub & Grigas (2022), Section 3, 5 및 부록, https://doi.org/10.1287/mnsc.2020.3922 ; https://arxiv.org/pdf/1710.08005 .

**일관성의 한계**: 위 논문의 Theorem 1은 조건부 비용 분포의 평균 대칭성, 연속성, 기대 비용의 최적해 유일성, S의 비어 있지 않은 내부 등의 가정 아래 SPO+의 Fisher consistency를 보인다. 고정 oracle 정의와 일부 완화에 관한 논의는 원문 참조. 공장 작지 비용의 이산화, 비대칭 대기시간 분포, 여러 동률, 작은 표본 및 상태 간 의존성이 있는 TAKT에 이를 그대로 적용할 수 있다는 증명은 not found. 동일 가정 아래 조건부 평균이 SPO와 제곱 손실 모두에 적합하므로, 정확한 조건부 평균을 추정할 수 있는 경우 DFL의 필연적 우위를 주장하지 않는다. https://arxiv.org/pdf/1710.08005 .

### 3.4 SPO-tree (SPOT), 숲, 비교 가능한 분할

훈련 표본의 leaf L에 대해 μ_L=(1/|L|)Σ_{i∈L} c_i. 동일 S 및 결정 시점의 공통 행동 벡터라면,

$$
\min_{w\in S}\sum_{i\in L}(c_i^\top w-z^*(c_i))
=\min_{w\in S}(\sum_{i\in L}c_i)^\top w-\sum_{i\in L}z^*(c_i).
$$

leaf의 비용 예측을 μ_L로 하면 oracle이 이 최적 결정을 낸다. 분할 x_k≤q의 왼쪽/오른쪽 leaf L,R에 대해

$$
score_{SPOT}(L,R)=|L|z^*(\mu_L)+|R|z^*(\mu_R)-\sum_{i\in L\cup R}z^*(c_i).
$$

CART는 같은 leaf 평균을 쓰되 Σ||c_i−μ_leaf||²로 분할을 선택한다. SPOT는 위 score로 결정에 유용한 특징과 경계값을 선택한다. 깊이·최소 leaf 크기를 같은 조건으로 제한하고 validation에서 pruning한다. 숲은 여러 트리의 비용 벡터를 평균한 뒤 동일 최적화기를 호출한다. 해석 출력 예: '현재 알려진 조립품목 세트 결손과 작지 잔여시간이 해당 leaf로 분류되며, 그 leaf의 예측 비용 벡터를 이용한 공동 최적해는 계획 P이다.' 트리 분할은 인과 효과 증명이나 법적 제약의 대체물이 아니다.

출처: Elmachtoub, Liang & McNellis (2020), ICML, Sections 3–5, https://proceedings.mlr.press/v119/elmachtoub20a/elmachtoub20a.pdf ; 코드 https://github.com/rtm2130/SPOTree .

S_i가 샘플마다 달라지는 경우 μ_L 하나로 위의 leaf 최적화 등식이 일반적으로 성립하지 않는다. 각 i에 대해 oracle w_i*(μ_L)를 호출하는 실제 leaf regret를 최소화하는 별도 방법, 공통 action schema와 feasible mask, 또는 동일 제약 유형별 모델을 사용한다. 원 논문의 고정 S에 대한 leaf 정리를 그대로 확대하지 않는다. 이 변형의 TAKT 성능 근거: not found.

### 3.5 비선형성·공유 자원·시간 제약의 처리

| 문제 | 추천 모델링 | 적용 한계 |
|---|---|---|
| x→비용이 비선형 | 선형 기준, 동일 특성의 작은 MLP, SPOT/CART 비교 | SPO+ 볼록성은 ĉ에 대한 것 |
| 비용 선형, 제약에 정수·비선형 포함 | 동일 결정가능집합 S 위 정확한 oracle로 SPO+ | 계산 가능성과 통계 일관성은 별개 |
| 목적함수에 알려진 비선형 항 | 보조변수/선형화, 또는 유한 계획 단위 전체 비용표 | 근사 오차를 실제 장부로 검사 |
| 운송시간이 제약계수 | 시간·법적·물리 제약에 보수적 가용 시간/기존 검증기; 제약예측 방법은 별도 팔 | 표준 SPO+는 예측값이 S 자체를 바꾸는 경우의 보장이 없음 |
| 동시 하역·상류 생산·BOM 보완재 | 공동 행동의 전체 비용 라벨, 또는 명시적 상호작용 변수 | 개별 V 단순합은 일반적으로 부정확 |
| 후속 행동으로 상태가 바뀜 | 한 결정/고정 horizon의 반사실 학습 후 닫힌 루프 전체 판 검증 | 단발 regret의 감소가 전체 지평 비용 감소를 보장하지 않음 |

근거: https://arxiv.org/pdf/1710.08005 ; https://arxiv.org/html/2307.13565 ; https://papers.nips.cc/paper_files/paper/2025/hash/ef158a0d4f5364741a571b8d1d44fb1b-Abstract-Conference.html .

[설계] 예를 들어 두 공동 계획 j,k의 상호작용 h_jk를 추정한다면, y_jk=w_jw_k를 보조 이진변수로 놓고 y_jk≤w_j, y_jk≤w_k, y_jk≥w_j+w_k−1을 부과해 목적식 Σ c_jw_j+Σ h_jk y_jk를 사용한다. 두 계획을 함께 실행한 실제 비용으로 h_jk=J(j,k)−J(j)−J(k)+J(hold)를 정의할 수 있다. 이는 쌍 이상의 고차 상호작용을 무시한 근사이므로, 누락된 상호작용을 검증한다. 전체 공동 후보 a를 one-hot으로 표현하면 각 행동 전체 비용을 c_a로 놓을 수 있어 선형 목적식이 정확하지만 가능한 후보 수가 증가한다. 후보 수·시간 예산을 사전에 제한하고 모든 팔에서 동일하게 사용한다.

시간 예측을 법적 제약에도 쓰고 싶으면 실제 적재/운전 검증과 실패 복구를 명시한다. 순수 DFL 점수는 물리적인 ETA로 재사용하지 않는 것이 안전하다. 예컨대 별도 보정된 MSE/MAE 시간 head를 모든 팔에서 공통 사용하고, 점수 head만 SPO+로 학습하는 1차 시험을 권고한다. 시간 head 자체의 DFL 효과를 시험하려면 목적계수 경로와 제약계수 경로를 구분하고 feasibility-aware 방식은 명시적으로 별도 검증한다.

[대안] 하류 oracle이 비선형 전체 시뮬레이터뿐이라면 유한 후보에 대한 직접 regret, 비용 가중 순위 학습, SPO-tree형 직접 분할 등의 감독학습을 시험한다. 미분 가능한 블랙박스 최적화(DBB)는 선형 목적계수에 대한 방법이며 임의 시뮬레이터에 무조건 적용되는 보장이 없다. Vlastelica, Paulus, Musil, Martius & Rolínek (2020, ICLR), https://arxiv.org/abs/1912.02175 . 알려진 일반화 방법 비교: https://arxiv.org/html/2307.13565 .

## 4. 문헌의 수치 증거: 어느 때 이기는가, 어느 때 지는가

### 4.1 Elmachtoub & Grigas (2022) — 원논문 확인

서지: Adam N. Elmachtoub, Paul Grigas, Smart “Predict, then Optimize”, Management Science 68(1), 9–26. 정식 DOI https://doi.org/10.1287/mnsc.2020.3922 ; 저자 공개본(v5, 2020-11-19) https://arxiv.org/pdf/1710.08005 . 공개 PDF §6.1/Figure 4를 열고 그림도 확인했다.

5×5 방향 격자, 동쪽/남쪽 간선 40개, 특성 5개. 생성식(논문 표기):

$$
x_i\sim N(0,I_p),\quad
c_{ij}=[((B^*x_i)_j/\sqrt p+3)^{deg}+1]\epsilon_{ij},
\quad
\epsilon_{ij}\sim U(1-\bar\epsilon,1+\bar\epsilon).
$$

p=5, 훈련 n∈{100,1000,5000}, deg∈{1,2,4,6,8}, noise half-width ∈{0,0.5}, 조건별 50회 독립 trial, 같은 생성구조의 독립 test 10,000개. 비교는 least squares, absolute loss, random forest, SPO+다. 정규화 regret은 Σ_i r_i/Σ_i z_i*(c_i)이고 양의 총 최적비용을 분모로 한다. 근거: https://arxiv.org/pdf/1710.08005 .

| 조건 (Figure 4) | MAE 훈련 | LS 훈련 | RF | SPO+ | 해석 |
|---|---:|---:|---:|---:|---|
| n=100, deg=8, 잡음 0 | 약 14% | 약 22% | 약 30% | 약 10% | 작은 데이터에서 이점 |
| n=1000, deg=8, 잡음 0 | 약 11% | 약 15–16% | 약 9% | 약 4–5% | misspecification에서 이점 |
| n=1000, deg=8, 잡음 0.5 | 약 16% | 약 21% | 약 15% | 약 10–11% | 잡음이 있어도 이점 |
| n=5000, deg=8, 잡음 0 | 약 10% | 약 16% | 약 4% | 약 4–5% | RF와 비슷 |
| deg 1–2 | 대체로 유사 | 잡음 0.5일 때 LS가 다소 우세 | 조건별 상이 | 항상 우수하지 않음 | 기준 모델이 잘 맞을 때 이점 축소 |

위 수치는 **boxplot 중앙선의 육안 근사 판독**으로 논문 표의 정밀 원시값이 아니다. 모든 행 출처: https://arxiv.org/pdf/1710.08005 (Figure 4, PDF 29쪽). 그림의 regret을 예측 MAE/MSE와 혼동하지 않는다. 해당 그림의 조건별 정확한 MSE–regret 쌍의 숫자 표: not found.

SPO+ ERM 한 번의 보고된 실행시간은 n=100에서 0.5–1초, 1000에서 5–30초, 5000에서 1–15분이다. 다른 비교방법은 수 초. 환경·구현 차이를 통제하지 않고 이 수치를 TAKT 예산으로 옮겨 쓰지 않는다. 출처 §6.1 https://arxiv.org/pdf/1710.08005 .

### 4.2 Elmachtoub, Liang & McNellis (2020) — 트리의 결정 경계

ICML 2020, PMLR 119:2858–2867. https://proceedings.mlr.press/v119/elmachtoub20a.html ; PDF https://proceedings.mlr.press/v119/elmachtoub20a/elmachtoub20a.pdf .

두 길의 합성 예: x∈U(0,1), c1=5x+1.9, c2=(5x+0.4)^2. 두 비용이 교차하는 지점은 x=0.28이다. 10,000개 데이터의 예시에서 깊이 1 SPOT은 이 경계를 찾아내는 반면 깊이 1 CART는 x≈0.62에서 분할하되 양쪽 leaf 모두 첫 길을 선택하여 특성값 약 28%에서 잘못 선택했다. 깊이 4 CART는 경계를 거의 회복했다. §3.1, Figure 2. 이 실험의 정확한 test MAE/MSE 수치: not found. https://proceedings.mlr.press/v119/elmachtoub20a/elmachtoub20a.pdf .

4×4 방향 격자, 간선 24개, 특성 5개; n=200/10,000. 각 조건 10개 데이터셋, 독립 test 1,000개, validation 훈련 데이터의 20%, leaf 최소 20개, 숲 100개 트리. n=200의 deg 2/10, 잡음 half-width 0/0.25 조건에서 평균 개선:

| 비교 | 정규화 추가 이동시간의 상대 감소 |
|---|---:|
| greedy SPOT vs CART, 깊이 1 | 26.7% |
| 깊이 2 | 26.8% |
| 깊이 3 | 23.1% |
| 제한 없는 깊이 | 23.6% |
| SPO forest vs CART forest | 20.5% |

개선율은 논문이 해당 네 조건에 걸쳐 평균한 상대 개선율이며 전체 이동시간이 그 비율만큼 줄었다는 뜻이 아니다. n=10,000에서는 차이가 작아졌고 유사한 결정 정확도를 내는 CART의 leaf 수가 두 배 이상인 경우를 저자들이 보고했다. 정확한 절대 MSE 표: not found. 출처 §5.1, Fig.3, 공개 PDF https://proceedings.mlr.press/v119/elmachtoub20a/elmachtoub20a.pdf . 주의: 논문의 실세계 데이터 예는 뉴스 클릭 추천이며 이 최단경로 실험은 합성 데이터다.

### 4.3 Tang & Khalil (2024) — MSE와 regret의 동시 비교

Bo Tang, Elias B. Khalil, PyEPO: a PyTorch-based end-to-end predict-then-optimize library for linear and integer programming, Mathematical Programming Computation (2024), https://doi.org/10.1007/s12532-024-00255-x ; 공개본 https://arxiv.org/pdf/2206.14234 (조회된 v3, 2026-04-17의 §6.5 Figure 13; 판본별 그림 번호 변경 가능). 정식 출판 DOI 페이지 접근은 실패했지만 저자 공개본과 공식 저장소를 확인했다. https://github.com/khalil-research/PyEPO .

Fig.13의 최단경로는 deg=4, 잡음 0.5, 반복 10회. 아래는 그림의 좌표를 눈으로 판독한 근삿값(정규화된 실험 계수 단위로서 실제 물류 시간²이 아님)이다.

| 훈련 n | 방법 | test MSE 약 | 정규화 regret 약 |
|---:|---|---:|---:|
| 100 | 2-stage LR | 0.2 | 9.5% |
| 100 | SPO+ | 1.4 | 10.2% |
| 100 | PFYL | 2.6 | 10.0% |
| 1000 | 2-stage LR | 0.2 | 8.8% |
| 1000 | SPO+ | 1.3 | 7.8% |
| 1000 | PFYL | 2.1 | 7.6% |

n=1000에서는 MSE 악화와 regret 개선이 동시에 관찰된다. n=100에서는 반대 우열이 될 수 있다는 점도 중요하다. 정확한 좌표·오차막대·개별 반복 원시값: not found(그림 판독값을 정밀 수치로 사용하지 말 것). 저자들은 목적계수의 배율 차이를 원인 중 하나로 지적하고, L1/L2 예측 정규화로 예측 오차와 regret의 균형을 개선하는 실험도 보고한다. §6.4–6.5, Fig.13–14, https://arxiv.org/pdf/2206.14234 .

동일 논문의 Warcraft 이미지 문제는 2-stage, SPO+, PFYL가 유사한 수준에 도달했다고 보고한다(§7). 따라서 모든 최단경로 문제에서 end-to-end 우위라고 결론내릴 수 없다. TSP/knapsack에서 Hamming distance를 사용한 DBB가 regret에 부적절한 결과를 보였다는 §6의 논의도 평가 목적의 정합성을 보여준다. https://arxiv.org/pdf/2206.14234 .

### 4.4 Mandi et al. (2024) — 독립 비교 및 실패 사례

Jayanta Mandi, James Kotary, Senne Berden, Maxime Mulamba, Victor Bucarey, Tias Guns, Ferdinando Fioretto. Decision-Focused Learning: Foundations, State of the Art, Benchmark and Future Opportunities, JAIR 81:1623–1701. https://doi.org/10.1613/jair.1.15320 ; 본문 https://arxiv.org/html/2307.13565 ; 코드 https://github.com/PredOpt/predopt-benchmarks ; 데이터 https://doi.org/10.48804/KT2P3Z .

| 조건 | 보고된 결정 성능 |
|---|---|
| 5×5 최단경로, n=1000, 잡음 0.5, deg=1 | PF(MSE)가 최저 regret, SPO는 근소하게 열세, 다른 DFL은 더 큰 regret |
| deg=2 | PF와 SPO가 최저권 |
| deg=8 | FY가 최저; 대부분 DFL이 PF보다 낮지만 Pairwise(diff)는 예외 |
| 포트폴리오, 이차 제약 | DBB, I-MLE, FY, QPTL 등이 PF보다 나쁜 경우, 제약 구조가 바뀌면 방법 적합성도 달라짐 |
| Warcraft 12–30 격자 | PF보다 DFL이 우세하다고 보고; 일부 방법 HSD/QPTL은 계산부담으로 실행하지 못함 |

출처 §5.2.1 https://arxiv.org/html/2307.13565 . PyEPO의 Warcraft 비교와 결론 차이는 모델·학습·방법 비교 프로토콜 차이 가능성이 있으므로, 어느 한쪽이 모든 상황을 대표한다고 할 수 없다. 동일 원시표·완전히 같은 architecture와 budget에서의 교차 재분석: not found.

### 4.5 전이 실패, 불확실성, 제약 변화

- [실험/정리] Noah Schutte, Krzysztof Postek, Neil Yorke-Smith (2024, IJCAI, 4868–4875), Robust Losses for Decision-Focused Learning. 관측 시나리오의 최적 선택에 지나치게 적합하면 기대비용 결정 품질이 악화될 수 있음을 분석하고 강건한 loss를 제안한다. 특히 라벨 불확실성이 큰 경우 경험 regret의 과적합을 검토해야 한다. https://doi.org/10.24963/ijcai.2024/538 ; https://www.ijcai.org/proceedings/2024/0538.pdf .
- [실험/방법] Kevin Ren, Yewon Byun, Bryan Wilder (2024, UAI, PMLR 244:3076–3093), Decision-Focused Evaluation of Worst-Case Distribution Shift. 예측 정확도의 최악 분포 변화와 공동 자원할당 결정의 최악 분포 변화가 다를 수 있음을 보인다. 이는 실제 도크 혼잡·부품 동시 부족의 공동분포가 달라지는 시험을 별도로 할 이유다. https://proceedings.mlr.press/v244/ren24a.html .
- [방법/실험] Shoki Yamao, Ken Kobayashi, Ryo Matsui, Shota Nagai, Naoki Nishimura, Kazuhide Nakata (2026, UAI, PMLR 337:7701–7736), Robust Decision-Focused Learning via Worst-Case Regret Minimization. 관측계수 오차 및 배포 시 분포 변화에 대해 최악 regret을 대상으로 하는 강건 손실을 제안한다. https://proceedings.mlr.press/v337/yamao26a.html .
- [정리/직접 구성 반례] S_train이 행동 1,2 중 하나이고 실제 비용이 (2,3,10)인 상황에서 예측 (20,30,1)은 훈련에서 regret 0이다. 새 제약/행동 집합 S_test가 1,2,3 중 하나로 확장되면 행동 3을 선택해 regret 8이 된다. 이는 과업 특화 예측이 새로운 행동집합에 잘못 전이될 수 있음을 보이는 수학적 예시다(본 보고서 구성, 정규화·비용 단위 임의). 이 예가 실제 DFL 훈련기의 필연적 결과라는 뜻은 아니다.
- 실제 제조 물류에서 한 지역·트럭 대수·도크 제약에서 훈련한 SPO+가 다른 지역 또는 대수로 전이했을 때의 regret 증감, 그리고 29대 트럭 실측의 정량 실패율: not found. 위 연구는 위험의 근거이지 이 시스템에서 발생할 크기의 근거는 아니다.

### 4.6 공통 해석

DFL이 학습된 비용을 더 정확한 물리적 추정량으로 보장하지 않는다. 절대 ETA 정확성이 필요한 법정 운전시간·예약에는 별도의 보정된 예측과 현재 실행 검증을 유지한다. 작은 예측 오차가 결정 경계 근처의 순위를 바꿀 수 있고, 큰 예측 오차도 모든 후보 순위를 보존하면 regret을 증가시키지 않을 수 있다. 원 논문 및 후속 비교: https://arxiv.org/pdf/1710.08005 ; https://arxiv.org/pdf/2206.14234 . 프로젝트에서 상류 가치 및 부품 보완재 상호작용이 크다는 내부 분석은 이러한 연구의 후보 동기이지 실제 이점의 확인은 아니다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

## 5. 공개 데이터·코드 및 고정 훈련/시험 규약

| 자료/저자/연도/발표처 | 데이터 또는 코드 | 재현 조건 및 제한 |
|---|---|---|
| Elmachtoub & Grigas, 2022, Management Science | https://doi.org/10.1287/mnsc.2020.3922 ; https://arxiv.org/pdf/1710.08005 | 5×5, 40간선, 위 생성식, n=100/1000/5000, test 10,000, 50 trial. 정확한 원본 고정 seed 파일/다운로드: not found |
| Elmachtoub, Liang & McNellis, 2020, ICML | https://github.com/rtm2130/SPOTree | Algorithms/Applications, 합성 shortest-path 포함, MIT, Python 2.7 및 Gurobi 의존. 4×4, 24간선, validation 20%, test 1000. 새 환경 이식 시 동등성 검사 |
| Tang & Khalil, 2024, Mathematical Programming Computation | https://github.com/khalil-research/PyEPO ; https://github.com/khalil-research/PyEPO/tree/MPC ; https://khalil-research.github.io/PyEPO/content/getting_started/data/generators.html | SPO+·DBB 등 PyTorch 학습 도구, 재현용 MPC branch. 현재 main과 논문 버전은 구별. generator seed로 같은 생성행렬을 보존. 독립 seed마다 B까지 새로 뽑아 train/test를 갈라버리지 않도록 함. PyEPO 문서 생성식은 3.5^deg 스케일이 들어간 판본이므로 원 논문 스케일과 혼용 금지 |
| Mandi et al., 2024, JAIR | https://github.com/PredOpt/predopt-benchmarks ; https://doi.org/10.48804/KT2P3Z | 공개 복제 데이터(CC BY 4.0로 표시), 코드 MIT; synthetic shortest path n=1000/test=10,000, noise 0.5, deg=1,2,4,6,8, 초기화 seed 0–9 보고. 저장 파일의 SHA와 실제 split manifest를 사용 |
| Vlastelica, Paulus, Musil, Martius & Rolínek, 2020, ICLR | https://arxiv.org/abs/1912.02175 ; https://github.com/martius-lab/blackbox-differentiation-combinatorial-solvers | Warcraft II 합성 이미지, k=12,18,24,30, 10,000 train 예제/크기, 지형별 비용과 최단경로. 원 README의 데이터 다운로드 링크 https://edmond.mpdl.mpg.de/imeji/collection/tGU9ok0_m2CVfHI8?q= 는 이번 접근 실패. 대안 JAIR 복제 자료 |
| PyEPO Warcraft 노트북 | https://colab.research.google.com/github/khalil-research/PyEPO/blob/main/notebooks/06%20Warcraft%20Shortest%20Path.ipynb | 이미지·비용·경로용 구현 예. 다운로드 받은 실제 train/val/test 배열의 해시를 기록하고 그 분할을 그대로 유지. 원 Warcraft 배포 파일의 정확한 validation/test manifest 확인: not found |

위 저장소들은 페이지/README 또는 논문을 확인한 것이며, 전체 다운로드·설치·모든 논문의 수치 재현을 완료한 것은 아니다. 실제 도로센서로 측정된, 결정 당시 특성 및 모든 대안의 실제 운송 시간·생산 가치를 함께 담은 지역 제조물류 공개 최단경로/배차 라벨: not found. Warcraft와 합성 격자는 물류 증거가 아니라 손실/solver 구현 검사용이다.

Warcraft 원논문의 Table 2에서 k=12의 optimal-cost path 비율은 Dijkstra 내장 96.0±0.3%, 일반 ResNet18 23.0±0.3%; k=30은 각각 94.0±0.3%, 0.0±0.0%(5회 재시작 표준편차). 이는 cost-optimal path 비율이지 MSE 기반 회귀+동일 최적화기 대비 regret 개선율이 아니다. 출처 https://arxiv.org/abs/1912.02175 .

### 5.1 구현 검증 절차

[설계] 우선 5×5 원논문 격자에서 동일 B와 같은 비용 생성식을 가진 훈련·검증·시험 세트를 따로 만들고, B seed / feature-noise seed / 모델 초기화 seed를 분리한다. B를 훈련과 시험에서 다르게 샘플링하는 실험은 구조 전이 팔로만 선언한다. solver의 그래프, 이동 방향, cost 단위, tie-break, 정규화 분모를 잠근다. 5×5와 Warcraft의 간선/셀 비용 및 4/8-neighbor 정의를 섞지 않는다. 근거: 원 벤치마크 https://arxiv.org/pdf/1710.08005 ; https://arxiv.org/html/2307.13565 .

SPO+ 구현 단위시험: c=ĉ이면 SPO+ 0, SPO+≥SPO≥0(허용 수치오차 안에서), oracle 반환해는 S에 속함, 유한차분으로 비동률 구간의 부분기울기 일치, 최대화 문제는 비용 부호 반전의 일관성, 보류 후보와 동률 테스트. 음수 목적계수에서도 oracle 정확성을 확인한다. 검증 후에만 TAKT로 이동한다. 근거 https://arxiv.org/pdf/1710.08005 .

## 6. 이번 채팅에서 실제 실행한 소형 지도학습 검증 (29대 판 아님)

실행 가능한 엔진 및 실제 29대 시드가 없어 논문 §3.1의 두 길 생성식에 대한 **별도 합성 실험**을 실행했다. 출처 생성식: https://proceedings.mlr.press/v119/elmachtoub20a/elmachtoub20a.pdf . 본 조사의 새 측정이며, 출판 논문의 측정 결과가 아니다. 다음 전체 코드를 같은 NumPy 환경에서 실행하면 재현 가능하다.

- train seed 15001, n=1000; test seed 15003, n=10000; 데이터 분리. 검증 세트는 사용하지 않았다(모델 깊이·최소 leaf 크기·후보 경계가 사전 고정된 단일 시험).
- 두 모델 모두 깊이 1, 최소 leaf 20, 가능한 모든 같은 분할점을 조사, leaf 비용은 평균, 같은 min-cost oracle(argmin, 첫 인덱스 동률 우선). 두 학습 목적의 연산량은 다르므로 동일 wall-clock 훈련 비용을 측정했다는 주장은 하지 않는다. 후보 경계 수와 추론 구조는 동일하다.
- 비용 단위는 합성 임의 단위, 정규화 regret 분모는 test 10,000개의 실제 최적비용 합계. wrong decision 분모는 test 사례 수.

| 모델 | 분할점 | test MSE | test MAE | 평균 regret | 정규화 regret | 잘못 선택 |
|---|---:|---:|---:|---:|---:|---:|
| MSE 트리 | 0.61903748 | 8.77218408 | 2.08968264 | 0.34148695 | 8.396448% | 28.01% |
| SPO-tree | 0.28218987 | 20.82480453 | 2.81141834 | 0.00004637 | 0.001140% | 0.30% |

해석: 같은 모델 복잡도에서 더 나쁜 예측 오차와 더 좋은 결정을 실제 계산으로 확인했다. 잡음 없는 두 후보 문제의 단일 시드 재현이며, 실물 물류·29대 공동 자원·시간제약·계산예산에 대한 확인이 전혀 아니다. 실제 판의 장부·정시율은 측정하지 않았다.

~~~python
import numpy as np

def data(seed, n):
    x = np.random.default_rng(seed).uniform(0, 1, n)
    c = np.c_[5*x+1.9, (5*x+0.4)**2]
    return x, c

x, c = data(15001, 1000)
xt, ct = data(15003, 10000)
order = np.argsort(x)
x, c = x[order], c[order]
n = len(x)
P = np.vstack([np.zeros(2), c.cumsum(0)])
Q = np.vstack([np.zeros(2), (c*c).cumsum(0)])
k = np.arange(20, n-19)
l = P[k]/k[:, None]
r = (P[-1]-P[k])/(n-k)[:, None]
mse = ((Q[k]-k[:, None]*l*l) +
       (Q[-1]-Q[k]-(n-k)[:, None]*r*r)).sum(1)
spo = P[k].min(1)+(P[-1]-P[k]).min(1)-c.min(1).sum()
for name, loss in [('MSE', mse), ('SPO-tree', spo)]:
    p = loss.argmin()
    s = (x[k[p]-1]+x[k[p]])/2
    pred = np.where((xt<s)[:, None], l[p], r[p])
    w = pred.argmin(1)
    chosen = ct[np.arange(len(ct)), w]
    opt = ct.min(1)
    print(name, s, np.mean((pred-ct)**2),
          np.mean(abs(pred-ct)), np.mean(chosen-opt),
          np.sum(chosen-opt)/np.sum(opt),
          np.mean(w != ct.argmin(1)))
~~~

## 7. 실제 29대 트럭 실험 설계 — 실행 가능한 사전등록안

**실행 상태: not found / NOT RUN.** master 재귀 트리 조회에서 원시 시뮬레이터 소스/실행기 및 후보별 훈련 라벨을 찾지 못했다. 첨부 파일은 브리프 3개뿐이다. 내부 체크리스트는 원시 자료가 SSD에 있고 계측 구현이 진행 중임을 기록한다. GitHub에서 이 연구의 대상 파일을 새로 만드는 것 외에 시뮬레이터나 다른 파일을 바꾸지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/tree/master .

### 7.1 실험 팔

| 팔 | 학습 | 추론/실행 |
|---|---|---|
| P0 현행 | 기존 규칙 | 현행 봉인판(실무 기준, optimizer 동일화 실험과 별도) |
| P1 MAE | 일반 비용/시간 회귀, 동일 모델군 | 공통 후보 생성기, 공통 optimizer O |
| P2 MSE | 일반 비용/시간 회귀, 동일 모델군 | 공통 O |
| D1 SPO+ | 동일 특성·모델군, SPO+ | 공통 O |
| D2 SPOT | 깊이/leaf 크기가 동일한 CART 대응 팔과 짝 | 공통 O |
| D3 hybrid(보조) | SPO+ + λ MSE(또는 MAE) | 공통 O |
| U oracle(평가 전용) | 실제 미래 라벨 사용 | 동일 후보 및 동일 S의 정확 또는 제한 후보 최저값 |

P1/P2/D1은 모델 용량·입력·라벨·결정창·후속 정책을 동일하게 하고, 주 비교는 P2와 D1(또는 사전 선택한 P1)을 한다. CART vs SPOT는 별도의 모델군 내 비교. P0와 학습 팔의 차이에는 optimizer 개선 효과가 섞일 수 있으므로 P0 비교는 적용 타당성, P2 vs D1 비교는 학습손실의 효과로 해석한다. D3는 λ를 validation에서 사전 정해진 후보로 선택한다. 시간 head 고정 실험과 시간 head 자체 DFL 실험을 섞지 않는다. 공통 학습 목적 근거 https://arxiv.org/pdf/1710.08005 ; https://proceedings.mlr.press/v119/elmachtoub20a.html ; 혼합 손실 실험 https://arxiv.org/pdf/2206.14234 .

### 7.2 시드, 표본, 계산예산

아래 숫자는 본 보고서가 제안하는 사전등록 초안이며 기존 프로젝트의 확정 시드 또는 검증된 최소 필요 표본이 아니다.

| 용도 | 시드 예시(전체 실행 단위, 서로소) | 사용 |
|---|---|---|
| train | 10000–10099 (100개) | 후보별 시간·비용 라벨 생성, 모든 학습 팔 동일 |
| validation | 20000–20029 (30개) | 전처리 제외 모델 선택, 손실 가중·깊이·early stopping |
| test | 30000–30069 (70개) | 동결 이후 각 시드를 29대 각 팔로 짝 실행 |
| stress/transfer | 40000–40029 (30개) | 별도 사전 선언된 혼잡/지역/대수 변화 팔에서 평가 |

번호는 기존 실험·학습 기록과 충돌 검사 후 실제 seed manifest로 잠근다. 사용자가 제공한 기확정 seed가 있다면 그 규약 우선. 시험 시드는 재학습·특징 선택·정규화·threshold 설정·solver 튜닝에 쓰지 않는다. 공통 난수는 외생 이벤트별 키(판·seed·이벤트 종류·물리 대상·발생 순서)를 사용하거나 외생 수요/사건 시나리오를 고정하는 방식으로 보존하고, 행동으로 생긴 내생 대기나 고장은 인위적으로 같게 강제하지 않는다. 동일 정수 seed만으로 동등한 난수 소비가 유지되는지 검사한다.

70짝은 제안이지 검정력 계산의 결론이 아니다. 내부 체크리스트는 이전 15짝으로 3% 내외 비용 효과 방향을 구분하기 어려웠다고 기록하며 50–70짝을 검토했다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md . 독립적인 pilot(훈련 또는 validation)에서 paired difference 표준편차 s_D와 최소 실용 효과 δ를 정하고 근사 표본수 n≈[(z_{1−α}+z_{1−β})s_D/δ]^2로 검토한다(단측 정규근사, 가정 명시; 이 수식은 설계용 근사). test 결과를 보고 n을 임의로 늘리지 않는다.

훈련 compute budget은 동일 하드웨어·최대 wall-clock·CPU/GPU·하이퍼파라미터 탐색 횟수·라벨 생성 비용을 사전 고정한다. DFL의 추가 oracle 호출 횟수와 전체 시간을 별도 보고한다. 추론 budget은 같은 optimizer, 후보 수 K, 허용 wall-clock B, solver 옵션, warm-start 규칙, MIP gap, timeout 및 fallback으로 고정한다. 프로젝트의 현재 허용 시간 숫자: not found. 운영 설정으로부터 읽어 동결하며 임의의 초값을 확정하지 않는다. 동일 epoch 비교는 추가 진단일 뿐 동일 wall-clock 비교를 대체하지 못한다. 결정 초과시간·fallback도 결과에 포함한다. 계산비용 위험의 문헌 근거 https://arxiv.org/pdf/2206.14234 ; https://arxiv.org/html/2307.13565 .

### 7.3 계측 및 반사실 라벨 생성

1. 기준판 엔진 commit, 레버 값, 29대, 지평, 비용표, 수요 trace hash, legal/physical validator 버전 및 판정 계약을 고정한다.
2. 행동에 영향 없는 별도 계측으로 decision_id, run_seed, snapshot_hash, feature_timestamp, action_id, feasible_mask 및 rejection reason, tractor/trailer/driver/freight/stop IDs를 출력한다. 기존 로그 hash를 깨지 않게 별도 출력한다.
3. train/validation 시드에서만 동일 상태와 공통 난수 시나리오로 각 후보+보류를 재실행한다. 모든 후보에 대해 라벨 생성 시 동일 horizon, 후속 정책 및 budget을 사용한다. 서로 결합된 후보들은 공동 행동으로 분기한다. 분기 후 원래 상태 복원이 hash와 후속 event trace에서 동일한지 검사한다.
4. checkpoint에 난수 상태, 진행 중인 이벤트, 공장/재고, 트랙터와 트레일러/화물 연결, 운전자·법규 타이머, 도크 대기열, 비용 누계를 포함한다. 과거 프로젝트에 틀이 존재하지만 전역 결합은 빠르게 갈라질 수 있다는 내부 기록을 고려한다. 속도 이득을 전제로 하지 않는다.
5. 학습을 시작하기 전 검열·라벨 누락·oracle gap·후보 다양성·후보 평가 실패율과 seed 분리 검사를 완료한다. 동일한 frozen benchmark decision states에서 선택 regret을 평가하고, 별도로 닫힌 루프 시드 전체를 다시 돌린다. 검증 test oracle은 추론 및 모델 선택에서 분리한다.

내부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md . 연구의 추가 계측 스키마 자체는 제안이며 현재 구현 완료를 의미하지 않는다.

### 7.4 전체 비용 장부와 서비스 지표(변경 금지)

프로젝트 브리프에 대응하는 장부 정의. H는 종료 tick, I_pt는 기존 엔진의 자재 부족 정지 표시(0/1), α_p는 정지 비용률 [비용/tick], Q_o는 작지 수량, β_o는 [비용/(tick·수량)], D_o는 due tick, F_o는 실제 완료 tick. 기존 단가·조건·rounding은 그대로 읽는다.

$$
C_{stop}=\sum_{p,t<H}\alpha_p I_{pt},
\quad
C_{late}=\sum_{o:F_o\le H}\beta_o Q_o\max(0,F_o-D_o).
$$

$$
C_{full}=C_{stop}+C_{late}+C_{wages}+C_{fuel}+C_{depr}
+C_{inventory}+C_{other}.
$$

실제 엔진의 비용 부과 시작/끝과 누적 범위를 우선한다(여기서 F_o≤H는 개념 표기; 경계 tick 처리 규칙은 기존 구현). 단가·수요·지평 밖 작지의 처리 규칙을 새로 변경하지 않는다. 미완료 작지는 원래 late 항에 0이므로 다음 진단을 같이 남긴다.

$$
OTIF={\#\{o: D_o\in[0,H],\, F_o\le D_o,\ o\text{ closed}\}
\over
\#\{o:D_o\in[0,H]\}}.
$$

이는 프로젝트에서 정의한 작지 수 기준 정시율이다. 일반 공급망에서 명칭에 포함될 수 있는 별도 수량 충족 지표와 혼동하지 않는다. 분모 0이면 NA로 표시하고 별도 수요 없는 판 처리 계약을 적용한다.

$$
U_H=\#\{o:D_o\le H,\,o\text{ not closed at }H\},
\quad
A_H=\sum_{o\text{ open},D_o\le H}\beta_o Q_o(H-D_o).
$$

A_H는 누락 지각 위험 진단량 [비용 단위]으로 **기존 전체 비용에 합산하지 않는다**. 부분완료 잔량과 due-overdue quantity도 별도 기록한다. 유효한 법적 위반 건수, 추가 차단 작지 수 및 정차별 적재 검사 실패는 기존 판정 계약으로 평가한다. 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

그 외 진단: 정차별 시간 예측 MAE/MSE, 가치 오차, top-1 후보 정확도(동률 허용 여부 명기), 후보집합 regret, 도크 대기 tick, 공차 운행 tick/전체 차량시간, 운전자별·트레일러별 점유, 공장별 stockout tick, 예측 및 optimizer latency, timeout rate. 목적이 다르면 지표를 섞지 않는다.

### 7.5 regret과 paired 통계·반증 계약

공통 체크포인트 표본 i와 동일 후보집합에서 regret R_i를 비교한다. test 상태는 고정된 기준 상태 모음과 별도로 각 정책 방문상태를 구분한다. 각 seed s의 결정별 regret 평균 rbar_s = (1/n_s)Σ_i R_si를 구해 seed별 동등 가중으로 주 지표를 정한다. 비용이 음수일 수 있는 증분 가치 문제에서는 normalized regret의 분모를 실제 비용의 합으로 무작정 나누지 않고 절대 regret [비용/결정]을 주지표로 사용한다. 양의 최적비용 합이 보장되는 벤치마크에서만 Σr/Σz*를 쓴다. PyEPO의 기본 metric은 절대 최적비용 합을 분모로 사용하는 별도 정의이므로 숫자를 비교할 때 명시한다. https://khalil-research.github.io/PyEPO/content/getting_started/evaluation.html ; https://arxiv.org/pdf/1710.08005 .

s마다 D_s^C=C_full,DFL,s−C_full,PFL,s [비용], D_s^R=rbar_DFL,s−rbar_PFL,s [비용/결정], D_s^O=OTIF_DFL,s−OTIF_PFL,s [비율]를 구한다. 평균 difference 및 seed 단위 paired bootstrap 또는 표본분포가 적절하면 paired t interval을 사용한다. 비용 상대차는 사전 정의한 (C_D−C_P)/C_P×100%의 seed별 평균 또는 합계 비용 차율로 정의하고 둘을 혼용하지 않는다. OTIF는 100 D_s^O [%p]. 시드 내부 여러 결정은 독립 표본 수로 세지 않는다. 신뢰구간의 방법·수준·다중 비교 보정과 판정 계약을 사전 고정한다. 이는 제안된 통계 설계이다.

**반증 기준(프로젝트 계약을 대체하지 않는 추가 가설 판정)**:

- DFL이 PFL 대비 regret 감소를 입증하지 못하면 '결정 지향 학습 우위'를 채택하지 않는다.
- regret이 줄더라도 원래 C_full이 개선되지 않으면 TAKT 적용 우위를 채택하지 않는다. 원 장부의 잠재적 지각 누락 문제를 결과 보고에 명시하되 장부를 재정의하여 승리로 만들지 않는다.
- 기존 OTIF 하한/비열등 마진, 추가 법적 위반 금지, 추가 차단 작지 금지 및 모든 기존 hard constraints를 통과하지 못하면 채택하지 않는다. 추가로 미완료 작지·잔량 악화를 확인한다. 숫자로 정해진 비용 허용 한계 및 OTIF margin은 현재 첨부 요약에서 정확한 값 not found; 원본 판정 계약을 읽어 잠그기 전 실행하지 않는다.
- 실무 개선의 제안 기준은 regret과 비용 paired 차의 단측 신뢰 상한이 0 미만이고 기존 서비스 제약 충족이다. 정시율 개선 자체를 별도 우위로 주장하려면 그 paired 하한이 0 초과해야 한다. 기존 비열등 허용치와 이 더 엄격한 연구 가설은 별도로 보고한다.
- 차가 작거나 CI가 0을 포함하는 경우 '우위 입증 실패/판정 보류', 유의하게 악화된 경우 '반증/열세'로 구분한다. 일반 예측 정확도가 더 나쁜 것은 그 자체로 실패가 아니지만 안전·시간 예측의 운영 허용오차는 지켜야 한다.
- 제약을 완화하거나 수요를 누락하거나 compute cap을 넘겨 얻은 이점은 무효 비교로 처리한다.

### 7.6 실행 골격(의사코드; 존재하지 않는 엔진 API 이름은 실제 함수가 아님)

~~~text
freeze(engine, board, 29 trucks, external_demand, ledger, legal,
       physical_checker, base_levers, candidate_generator, optimizer,
       compute_budget, judging_contract, seed_manifest)
for seed in TRAIN + VAL:
    for state in logged_decisions(seed, baseline_continuation):
        x = features_available_asof(state.tick)
        A = same_feasible_joint_candidates(state)
        for a in A:
            y = counterfactual_replay(state, a, fixed_external_scenario,
                                      same_horizon, same_continuation)
            record(x, A, a, y.duration, y.costs, y.censored, feasibility)
train(MAE, MSE, SPOplus, matched_CART, matched_SPOT, TRAIN)
select_and_freeze_models(VAL, predeclared_budget)
for seed in TEST:
    for arm in FROZEN_ARMS:
        run_29_truck_board(seed, common_external_demand, arm,
                           same_optimizer, same_budget)
    evaluate_fixed_snapshot_oracle(seed)  # evaluation only
compare_seed_pairs(costs, regret, service, violation, timeout)
apply_original_contract_and_predeclared_falsification()
~~~

### 7.7 결과표 — 빈칸을 성과처럼 채우지 않음

| 29대 test metric | MAE | MSE | SPO+ | SPOT | 상태 |
|---|---|---|---|---|---|
| 실제 train/val/test seed manifest | not found | not found | not found | not found | 미확보 |
| test duration MAE/MSE | not found | not found | not found | not found | 미실행 |
| test value MAE/MSE | not found | not found | not found | not found | 미실행 |
| 공통 후보 실제 regret | not found | not found | not found | not found | 미실행 |
| 전체 비용, 정지, 지각, 운송비 | not found | not found | not found | not found | 미실행 |
| 정시율 및 미완료 작지 | not found | not found | not found | not found | 미실행 |
| 정차별 물리·법적 위반 | not found | not found | not found | not found | 미실행 |
| 학습/추론 시간, oracle 호출 | not found | not found | not found | not found | 미실행 |

본 보고서에 존재하는 직접 실험은 §6의 합성 두 길 지도학습뿐이다. 그 결과를 위 표에 옮겨 넣지 않는다. 실제 29대 엔진과 계측 라벨을 사용할 수 있게 되면 위 규약으로 검증해야 한다.

## 8. 최종 평가와 근거 매핑

이 연구의 핵심은 더 정확한 시간 예측기를 반드시 더 좋은 배차기로 간주하지 않는 것이다. 그렇다고 예측기의 오차를 아무렇게나 허용하지도 않는다. 예측 정확도와 비용 regret, 실제 전체 장부, 법적·물리적 제약 및 서비스 성능을 별개로 평가하고 기존 규약을 유지하는 것이 추천된다. 현재 근거는 실험 발주에 충분하나 실제 판의 DFL 도입 승인에는 부족하다.

제한 및 공개한 결정: 논문 그림의 일부 수치는 육안 근사이며 원시 좌표를 얻지 못했다. 논문 버전과 공개 저장소 버전을 구별하였다. 실제 simulator 실행 및 29대 라벨 확보에 실패했고, 합성 예를 별도로 실행했다. 시드 구간, 비교 팔, 통계와 상호작용 근사 및 특징 스키마는 이 보고서의 제안이며 사용자가 승인한 기존 설정으로 가장하지 않는다. Deep Research는 사용하지 않았다.

| ID | TAKT 권고 | 근거 URL(전체) | 상태 |
|---|---|---|---|
| R01 | 예측 후 동일 최적화기, regret 중심 감독학습 | https://doi.org/10.1287/mnsc.2020.3922 ; https://arxiv.org/html/2307.13565 | 이론 확립, 프로젝트 미검증 |
| R02 | 현재 시점 특징과 완전 비용 벡터, 누출 금지 | https://arxiv.org/pdf/1710.08005 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md | 설계/계측 필요 |
| R03 | 동일 MSE/MAE vs SPO+ 비교, oracle 및 tie-break 동결 | https://arxiv.org/pdf/1710.08005 ; https://arxiv.org/pdf/2206.14234 | 우선 실험 |
| R04 | CART vs SPOT의 얕은 트리, 결정 분할 근거 표시 | https://proceedings.mlr.press/v119/elmachtoub20a/elmachtoub20a.pdf ; https://github.com/rtm2130/SPOTree | 합성 실험 근거 |
| R05 | 실제 시간 head와 결정 비용 head 분리, 예측 제약의 실행 검증 | https://papers.nips.cc/paper_files/paper/2025/hash/ef158a0d4f5364741a571b8d1d44fb1b-Abstract-Conference.html ; https://arxiv.org/pdf/2206.14234 | 조건부 권고 |
| R06 | 공동 트랙터·트레일러·화물·도크 제약, 정차 후 재검증 | https://doi.org/10.1287/mnsc.2020.3922 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/dispatch-loading.md | 프로젝트 제약 유지 |
| R07 | 공동 do/hold 가치 라벨, 보완재 비가산성 처리 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://arxiv.org/html/2307.13565 | 설계 가설 |
| R08 | 공개 합성 shortest-path 재현과 고정 split | https://github.com/khalil-research/PyEPO/tree/MPC ; https://github.com/PredOpt/predopt-benchmarks ; https://doi.org/10.48804/KT2P3Z | 자료 확인, 전체 재현 미실행 |
| R09 | 강건성, 잘 지정된 모델, OOD와 제약 변경 별도 검증 | https://arxiv.org/html/2307.13565 ; https://doi.org/10.24963/ijcai.2024/538 ; https://proceedings.mlr.press/v244/ren24a.html ; https://proceedings.mlr.press/v337/yamao26a.html | 전이 우위 보장 없음 |
| R10 | 29대, 외생 수요·기존 비용·법적 제약·예산 동일, seed별 paired test | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://arxiv.org/pdf/2206.14234 | not found / NOT RUN |
| R11 | regret·전체 장부·서비스 중 한 항이라도 판정 실패 시 미채택, 미완료 비용 진단만 분리 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://arxiv.org/pdf/1710.08005 | 반증 계약 제안, 기존 계약 우선 |
