---
id: Q129-webgpt-adjacent
question_id: Q129
domain: logistics
source: webgpt-adjacent
title: 야드 · 도크 순서 시스템 — 슬롯 준수와 라인 커버 중 무엇이 먼저인가
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q129 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 하역 순서의 이웃 분야 연구: 혼잡 제어, 시간 민감도, 우선순위 검증, 의사결정 중심 학습

- 조사일: 2026-11-29
- 방법: Deep Research 미사용. GitHub 플러그인으로 master의 기존 일반 조사본을 읽은 후 일반 웹 검색으로 인접 분야의 논문, 기관 문서, 저자 공개 코드와 데이터 안내를 확인했다.
- 기준 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q129/webgpt.md (읽은 blob SHA: 15068f0f964154825dc15f51ae5cd396c71d3956). 기존 보고서의 INFORM, SAP, FCA, Wirth & Emde, Mahindra, MTU, 도크 MILP와 기본 실험 설계는 재조사하지 않는다. 필요한 공통 정의만 참조한다.
- 조사 범위: 항만·공항의 시간창 및 혼잡관리, 확률적 대기행렬과 제어, 응급의료의 우선순위 검증, 제조 스케줄링의 ML·OR 결합 및 경제적 의사결정. 2021–2026년 결과 중심이며, 이론의 전제 설명에 한해 이전 핵심 연구를 포함했다.
- 근거 구분: [정리] 특정 수학적 전제에서 증명된 결과; [현장] 기관의 실제 운영·관측 보고(독립적 인과 검증과는 별개); [계산] 논문의 모형 또는 데이터 기반 계산실험; [규격] 기관 문서에 명시된 운영 방식; [제안] TAKT에 맞춘 미검증 변환. not found는 이번 탐색에서 확인하지 못한 증거로, 존재하지 않는다는 단정이 아니다.
- 내부 조건: 사용자가 제시한 시뮬레이션 및 00-PROJECT-BRIEF.md(2026-11-28, 내부 자료로 공개 URL 없음)를 전제로 한다. 30초/틱, Leipzig 24,780틱, 배치별 모든 BOM 동시 확보, 종결 시 부과 지각 비용, 정지비용, 짝 시드를 따른다. 프로젝트 수치는 외부 실측값이 아니다.

## 1. 이 시각이 바꾸는 결론

기존 일반 조사본은 예약·실제 도착·자재 긴급도를 함께 쓰되 단순 커버리지와 전체 장부 한계가치를 분리하여 실험하자고 결론 내렸다. 이번 조사에서 그 위에 더할 것은 다음 다섯 가지다.

1. 예약(유입 제어)과 이미 대기 중인 차량의 선후관계(서비스 제어)를 별도의 레버로 둔다. 항만의 예약 슬롯 할당 연구와 공항의 출발 미터링은 도크 앞의 대기만 줄이는 것이 아니라 혼잡한 지점으로 들어가는 작업량 자체를 바꾸는 문제를 다룬다. 근거: Nadi et al. 2022 https://doi.org/10.1177/03611981221090940 ; NASA ATD-2 2022 https://www.nasa.gov/centers-and-facilities/ames/nasa-delivers-on-making-gate-to-gate-flights-more-efficient/
2. 대기의 가치가 시간에 따라 달라지면 고정된 우선순위보다 한계 손실률이 의미 있다. 그러나 cμ 계열의 최적성은 특정 대기행렬 가정 아래에서만 성립하며, 다품목 상호 보완성과 생산망 전파가 있는 TAKT의 최적성을 보장하지 않는다. 근거: Van Mieghem 1995 https://www.kellogg.northwestern.edu/academics-research/research/detail/1995/dynamic-scheduling-with-convex-delay-costs-the-generalized-c/ ; Aalto 2024 https://doi.org/10.1007/s00186-024-00877-w
3. 긴급 자재를 맞게 알아냈는가와 실제로 하역 대기열에서 앞당겼는가는 별개의 성능이다. 응급실 우선순위 연구의 이론상/실현 우선순위 효과 차이를 차용한다. 근거: Johansson et al. 2026 https://doi.org/10.1186/s12874-026-02918-w
4. ETA·하역시간 예측의 평균 오차보다 잘못된 순서 때문에 실제로 추가 발생한 비용을 검증한다. 근거: Elmachtoub & Grigas 2022 https://doi.org/10.1287/mnsc.2020.3922 ; Tang & Khalil 2024 https://doi.org/10.1007/s12532-024-00255-x
5. ML은 즉시 도입할 필요가 없다. 독립적으로 검증한 복수 후보의 반사실 비용을 모은 뒤 안전한 순서 선택기의 계산량을 줄이는 용도로 평가할 수 있다. 근거: van Remmerden et al. 2025 https://doi.org/10.1007/s10994-025-06826-w ; Reijnen et al. 2026 https://doi.org/10.1007/s10472-026-10007-3

**직접 답:** 실제 상용 제품의 내부 가중치를 새로 밝혀낸 것은 아니다. 이웃 분야는 슬롯, 도착, 적재 화물의 긴급도를 각각 수요 평준화, 서비스 가능 시점, 대기 한계손실의 역할로 분리하는 데 유용하다. 세 항목 사이의 일반적인 최적 가중치와 자동차 라인 커버리지 기반 하역 단독 효과의 실측 범위는 not found. 외부 결과를 TAKT의 달성 목표값으로 사용하지 않는다.

## 2. (a) 의사결정의 경계: 예약량, 서비스 순서, 실제 사용 가능성

[제안] 기존 보고서의 정의 위에 다음 세 층의 조작 가능한 결정을 분리한다.

| 층 | 결정 | 그 순간 실제로 알 수 있는 정보 | 이웃 분야 대응 |
|---|---|---|---|
| A. 유입 | 예약 구간별 할당량, 허가된 출발/도착시각, 대기 장소 | 예정 출하량, 예약 요청, ETA 분포, 작업자/도크 캘린더 | 항만 TAS, 항공 departure metering |
| B. 서비스 | 빈 도크에 어느 대기 트럭을 먼저 투입할지 | 확인 도착·등록, 호환성, 점유예측, manifest, 재고, 공개된 작지·생산 계획 | 다종 대기열, 응급실 triage, job shop |
| C. 후속 사용 | 하역이 끝난 화물을 검사·내부이송하여 실제 사용 가능 재고로 전환 | 도크 작업완료, 내부 처리 상태, 목적지 및 BOM | 항공 이정표, 조립 선행관계 |

예약을 먼저 했다는 사실, 실제 게이트에 먼저 도착했다는 사실, 빨리 공급하지 않으면 생산이 멈춘다는 사실은 서로 다른 물리량이다. 이 세 가지를 단일 가중합으로 넣기 전에 각각 제약·상태·목적으로 분류한다.

시각 t의 정보집합을 \(\mathcal F_t\)라 하고 의사결정을 \(\pi(\mathcal F_t)\)로 정의한다. 예약창 \([l_i,u_i]\) [tick], 게이트 도착 \(g_i\), 하역 가능 \(a_i\), 하역시간 예측 \(\hat p_{id}\), 도크 d 호환 여부 \(E_{id}\), 적재량 \(q_{ik}\) [개], 생산계획과 재고 \(I_{pk}\) [개]는 시점별 값이다. 미래 실제 도착·하역시간·랜덤 수요를 읽지 않는다. 사후 평가에만 미래 실현값을 쓴다.

- 슬롯: 계약에 따른 필수 조건인지, 단지 가급적 지킬 약속인지 구분한다. 예약이 없는 판에서는 null; 인위적으로 슬롯을 생성하지 않는다.
- 실제 도착: 도착·등록·안전조건을 충족하지 못하면 즉시 서비스 대상이 아니다. 미래 도착은 유입 제어 또는 명시적인 도크 유휴 허용 모형의 예측 입력이다.
- 커버리지: 현재 적재품이 다른 부족 품목과 함께 실제 작업을 해제하는지에 따른 상태 의존 비용을 생성한다. 미확인 manifest는 예측치로 표시한다.
- 우선순위 결정은 진행 중 하역을 끊지 않는 비선점식으로 제한한다. 여러 도크가 비면 트럭 하나를 중복 배정하지 않는다.

이 분류는 TAKT용 제안이며 SYNCROSUPPLY 내부 구현이 아니다. 항공 분야의 데이터 공유·상태 갱신 요구사항과 구분의 근거: EUROCONTROL A-CDM https://www.eurocontrol.int/concept/airport-collaborative-decision-making ; 2025년 규격 https://www.eurocontrol.int/publication/eurocontrol-specification-airport-collaborative-decision-making-cdm?trk=public_post_comment-text .

## 3. (b) 이웃 분야의 방법과 수식

### 3.1 항만 운영연구 및 경제학: 예약량과 실제 서비스 정책의 분리

[계산] Ali Nadi, Alex Nugteren, Maaike Snelder, J.W.C. van Lint, Jafar Rezaei (2022), Advisory-Based Time Slot Management System to Mitigate Waiting Time at Container Terminal Gates, Transportation Research Record 2676(10), 656–669. 로테르담 사례에서 운송사의 시간대 선호를 이산선택 모형으로 표현하고, DES 및 확률적 할당으로 일부 차량을 비혼잡 시간대로 옮기는 효과를 비교했다. https://doi.org/10.1177/03611981221090940 ; 기관 저장소 https://repository.tudelft.nl/record/uuid%3Acd878ce0-6b22-4bdd-988f-fec16c81a741

[계산] Cuijie Diao, Huiyun Yang, Zhihong Jin (2024), Data and Model Dual-Driven Approach Optimizing Appointment Quota of External Container Truck, International Maritime Transport and Logistics 13(1). 과거 자료에서 작업 유형별 도착량과 체류시간 관계를 Gaussian process regression으로 추정하고, 대기와 희망 시간대에서 벗어나는 비용을 함께 최소화하는 예약량 계획을 제안했다. https://apc.aast.edu/ojs/index.php/MARLOG/article/view/MARLOG.2024.13.1.57/0

[제안: 일반화한 예약 최적화식, 논문의 원문 식 복제 아님] 시간창 h에 배정한 유형 k 트럭 수 \(x_{kh}\) [대], 수요 \(n_k\) [대], 서비스 계획에 따라 추정한 최대 예약량 \(m_h\) [대], 총 도착량 \(\lambda_h=\sum_k x_{kh}\), 선호와 다른 구간에 배정하는 단위비용 \(b_{kh}\) [비용/대], 예상 체류 \(\hat W_{kh}(\boldsymbol{x})\) [tick], 차량 비용률 \(v_k\) [비용/(대·tick)]라고 놓는다.

$$
\min_{\boldsymbol{x}}\sum_{k,h}x_{kh}
   \left(v_k\hat W_{kh}(\boldsymbol{x})+b_{kh}\right),
\quad \sum_hx_{kh}=n_k,\quad \sum_kx_{kh}\le m_h.
$$

여기서 예약량 \(m_h\)는 안전한 실제 동시 도크 수와 같은 변수가 아니다. 직전 시간창에서 넘어온 작업량을 반영해야 한다. TAKT에서는 생산 손실과 출발 지연의 파급이 있으면 예약 최적화에 추가하되, Q129 1차 서비스 실험에서는 \(\boldsymbol{x}\)를 바꾸지 않는다. 트럭이 외부 업체인지 자체 차량인지에 따라 시간 변경의 수락 가능성·비용도 다르다. 실제 운송사 희망 시간대 분포와 이동 비용은 not found.

[제안: 경제적 해석] 시간창 용량 제약을 연속 완화한 문제의 라그랑주 승수 \(\eta_h\ge0\) [비용/대]는 해당 창에 한 대를 더 허용하는 한계 자원 희소성을 근사한다. 하지만 이는 해당 목적함수의 국소 값이지 실측 계약 요금도, 우리 트럭의 실제 시간 가치도 아니다. 정수·비볼록 문제에서는 그림자 가격으로 정확한 비용 절감을 주장하지 않고 유한 차분으로 확인한다. 목적함수에 이미 임금·연료·재고 비용을 넣었다면 다시 그림자 비용을 장부에 합산하지 않는다.

추가 실험은 2×2 설계로 분리한다. 유입 제어 A0/A1과 서비스 규칙 B0/B1을 서로 독립적으로 스위치하고, 차이의 차이 \(\Delta_{AB}=J_{11}-J_{10}-J_{01}+J_{00}\) [비용]로 상호작용을 계측한다. A1과 B1을 한 번에 바꾼 결과를 하역 우선순위 효과라고 부르지 않는다. 이는 위 항만 연구를 TAKT에 적용하는 설계 제안이다.

### 3.2 공항·제어: 대기 장소 변경과 단계별 예측 갱신

[현장] NASA ATD-2(2017–2021 시범, 2021 기술이전, 2022 최종 성과 소개)는 공항 택싱·출발을 조절하여 활주로 앞 엔진 작동 대기의 일부를 게이트 대기로 대체했다. 출발 순서, 항공기 준비 상황, 출발 허가 및 후속 공역의 용량을 함께 조율하는 방식이다. https://www.nasa.gov/news-release/nasa-transfers-air-traffic-management-tool-updates-to-faa/ ; https://www.nasa.gov/centers-and-facilities/ames/nasa-delivers-on-making-gate-to-gate-flights-more-efficient/

[규격] EUROCONTROL, Airport Collaborative Decision Making(A-CDM) Specification, 2025-01-30. 입국편과 후속 출국편을 연결하고 주요 이벤트마다 이후 시각의 예측과 경보를 갱신한다. https://www.eurocontrol.int/publication/eurocontrol-specification-airport-collaborative-decision-making-cdm?trk=public_post_comment-text . 스페인 ENAIRE Barcelona AIP의 구체적 예에서 TOBT는 준비 완료 예상시각, TSAT는 준비·이동·이륙 시간창과 공항 운영 능력에 근거한 시동 승인 예상시각이다. https://aip.enaire.es/AIP/contenido_AMDT/LE_Amdt_A_2026_11_AD_2_LEBL_en.html

[제안: 상태/흐름 보존식] 단순화한 야드에서 구간 \([t,t+1)\) 동안 등록 완료 유입 \(A_t\), 도크 진입 \(U_t\), 대기 수 \(Q_t\) (모두 대)라면

$$
Q_{t+1}=Q_t+A_t-U_t,\qquad
0\le U_t\le Q_t+A_t,\quad Q_{t+1}\le K .
$$

\(K\)는 실제 야드 용량[대]. 도크 작업 상태를 \(B_{dt}\in\{0,1\}\)로 따로 저장하고, 도크에 이미 예약된 차량도 별도 상태를 둔다. 같은 틱에 어느 이벤트가 앞서는지는 엔진에 맞춘다. 유입을 차단할 때 상류 대기 \(Q_t^{up}\)을 따로 기록하고, 물리적으로 안전한 대기 장소와 운전시간·휴게 제약을 확인한다.

운영 제어의 목적은 예를 들어 아래와 같은 receding horizon 문제로 표현할 수 있다(제안).

$$
\min_{\pi\in\Pi_{\rm feasible}}
 \mathbb E\left[
 \sum_{\ell=0}^{H-1}g(X_{t+\ell},u_{t+\ell})
 +\Phi(X_{t+H})\mid\mathcal F_t\right].
$$

\(X\): 도크·대기·재고·운전상태, \(u\): 해당 층에서 허용한 결정, \(g\): 틱 동안 발생한 비용, \(\Phi\): 지평 끝에 남은 상태의 평가[비용], \(H\): 예측 지평[tick]. 첫 행동만 실행하고 다음 이벤트에서 갱신한다. \(\Phi\)는 아직 발생하지 않은 비용의 모델링 가정이므로 별도로 보정·민감도 평가한다. 운전/휴게·야드 용량은 비용으로 상쇄할 수 없는 하드 제약이다.

TAKT에서 사용할 이정표 예시: 예정 출발→실제 출발→ETA 갱신→게이트 도착→등록 가능→도크 호출→하역 시작→하역 완료→품목 사용 가능→다음 생산 배치 시작. 각 이정표는 예측 timestamp, prediction version, actual timestamp를 구분한다. 공항 기법이 주는 교훈은 총 대기 장소를 기록하고 병목 앞으로 보내는 양을 조절하는 것이지, 비행기 이륙 규칙을 도크에 복사하는 것이 아니다. 공항 시범의 절감액을 자동차 공장 수익으로 환산할 근거는 not found.

### 3.3 확률적 대기행렬·OR: cμ 및 시간에 따라 변하는 손실

[정리: 고전] Jan A. Van Mieghem (1995), Dynamic Scheduling with Convex Delay Costs: The Generalized cμ Rule, Annals of Applied Probability 5(3), 809–833. 대기/체류 시간에 따른 볼록 손실 \(C_k(x)\)와 서비스율 \(\mu_k\)에 대해 각 유형에서 가장 오래 기다린 작업의 한계 비용률 \(c_k(x)=C'_k(x)\)을 사용하여 \(c_k(x)\mu_k\)가 큰 유형을 먼저 처리한다. 중부하 극한에서의 점근 최적성이지 모든 유한 문제에서의 정확한 최적해는 아니다. https://www.kellogg.northwestern.edu/academics-research/research/detail/1995/dynamic-scheduling-with-convex-delay-costs-the-generalized-c/

[정리] Avishai Mandelbaum, Alexander L. Stolyar (2004), Scheduling Flexible Servers with Convex Delay Costs: Heavy-Traffic Optimality of the Generalized cμ-Rule, Operations Research 52(6), 836–855. 여러 유연 서버와 대기열 길이 기반 볼록 비용 \(C_k(Q_k)\)에 대한 중부하 점근 결과를 보였다. https://doi.org/10.1287/opre.1040.0152 . 도크마다 처리율과 호환성이 다르면 서버 d의 \(\mu_{kd}\)를 구분하는 참고가 된다.

[2024 계산+정리] Samuli Aalto, Whittle index approach to the multi-class queueing systems with convex holding costs and IHR service times, Mathematical Methods of Operations Research 100, 603–634. 다종 M/G/1의 시간 볼록 비용 문제를 이산시간 폐쇄형 문제로 완화하여 특정 서비스시간 분포(IHR: 증가 위험률)에서 indexability와 지표를 유도했다. 수치실험에서는 정상 부하에서 generalized cμ보다 더 나은 경우를 보고했다. 선점 가능한 서비스와 모형의 독립성 가정을 TAKT에 그대로 적용할 수 없다. https://doi.org/10.1007/s00186-024-00877-w

그 연구의 서비스 완료 위험률 정의를 쓰면

$$
h_k(n)=P(S_k=n\mid S_k>n-1),\qquad n=1,2,\ldots
$$

\(S_k\): 정수 서비스시간[tick], \(h_k(n)\): 이미 n−1틱을 처리하고 살아남은 서비스가 다음 틱에 끝날 조건부 확률[무차원]. IHR은 n이 증가하면 이 위험률이 감소하지 않는다는 뜻이다. Aalto의 Whittle 계산은 별개 완화 문제의 지표를 구하는 것이므로 이 위험률 자체를 하역 우선순위라고 부르면 안 된다. TAKT 하역시간이 IHR이라는 실측 근거는 not found.

#### TAKT에 전이하는 가장 작은 모델: 인접 교환과 대기 한계비용

[제안: 직접 유도] 동일 도크에서 이미 등록된 A,B 두 차량, 확정적인 점유시간 \(p_A,p_B>0\) [tick], 각 작업의 완료까지 발생하는 선형 대기·체류 비용률 \(c_A,c_B\) [비용/tick], 다른 도착·이동·설정시간·BOM 결합 없음이라는 축약 상황을 생각한다.

$$
J_{AB}=c_Ap_A+c_B(p_A+p_B),\quad
J_{BA}=c_Bp_B+c_A(p_B+p_A).
$$

따라서 \(J_{AB}-J_{BA}=c_Bp_A-c_Ap_B\). A가 먼저인 것이 비용상 유리한 조건은

$$
\frac{c_A}{p_A}\ge\frac{c_B}{p_B}.
$$

이는 축약 상황의 대수적 결과로, 위 대기행렬 지표와 유사하다. 분자가 '한계 지연 비용률'이면 점수 단위는 비용/tick²이다. 다른 점수인 예상 총 회피비용 \(\Delta J\) [비용]를 점유시간으로 나눈 \(\Delta J/p\) [비용/tick]와 혼동하지 않는다.

현실적인 상태 의존형 대기비용을 만들려면 평가용 짧은 재생에서 차량 i의 사용가능 시각을 \(\delta\) [tick] 늦춘 반사실의 그림자 장부 \(J^*\)를 비교한다.

$$
\hat c_i(t;\delta,H)=
 \frac{\mathbb E[J^*_{\rm delay(i,\delta)}-J^*_{\rm ref}\mid\mathcal F_t]}{\delta}.
$$

동일 상태와 동일 미래 예측 시나리오, 동일 후속 정책을 사용한다. 이는 차량 i를 늦추는 조작이 물리적으로 가능한 경우에만 유효하며, 대체 차량의 이득을 포함할지 여부를 고정해야 한다. 음수면 그 상태에서 지연이 오히려 이득일 수 있으므로 무조건 절댓값을 쓰지 않는다. 가령 이미 충분한 다른 부품 또는 재고 공간 부족 때문에 즉시 하역하는 것이 손해일 수도 있다. A/B 교환으로 평가한 대체 비용과 별도 단일 지연 실험의 차이를 로그에 남긴다.

[제안] \(\hat c_i/\hat p_{id}\)는 값싼 근사 팔로 시험할 수 있지만, 작지 한 건이 여러 차량을 동시에 요구하면 비용이 가산적이지 않아 위 교환 정리의 조건이 깨진다. 정책별 재계획에 의해 도착 시각도 달라지고 도크가 여러 개일 수 있다. 따라서 최소 커버리지, 이 지표, 실제 인접 교환 비용의 세 가지를 동일 상태에서 비교해야 한다. 긴급도 고정 계수와 볼록도 보정값의 외부 실측은 not found.

### 3.4 응급의료·통계: 올바른 긴급도와 실제 우선순위 실행을 별도로 검증

[2026 관측+계산] André Johansson, Viktoria Fodor, Jakob Lundager Forberg, Anna Ekwall, Ulf Ekelund, Triage effectiveness: a framework for quantifying the effect of emergency triage prioritization, BMC Medical Research Methodology 26, 142, 2026-06-19. 8개 응급실의 방문 463,209건을 사용하여 시간 기준 WTE와 순위 기준 RTE를 제시했다. 이론상 배정 우선순위와 실제 실행 간 차이를 측정한다. https://doi.org/10.1186/s12874-026-02918-w ; https://link.springer.com/article/10.1186/s12874-026-02918-w (Methods, Discussion 및 Code availability 확인).

논문의 시간 기준 지표(Eq. 2)는 다음과 같다.

$$
WTE=1-
 \frac{\sum_{i\in U}W_i/|U|}{\sum_{i\in A}W_i/|A|}.
$$

\(A\)는 평가 대상 전체 방문, \(U\subseteq A\)는 외부 기준상 시간 민감 방문, \(W_i\)는 우선순위 부여 후 첫 의사 접촉까지의 대기시간[분], WTE는 무차원이다. 분모가 0이면 정의되지 않는다. 원문에서 같은 우선순위로 처리한 FCFS에 가까운 상태는 0에 해당하나, 도착시간 분포가 집단별로 다르면 실제 FCFS의 WTE가 정확히 0일 필요는 없다는 한계가 있다.

논문의 순위 지표는 단일 대기열 내 FCFS 위치 \(L_i\), 실제 서비스 순위 \(p_i\), 그 시점까지 고려할 시간민감 인원수 \(N_i\)를 비교한다. \(p_i\le N_i\)면 1, \(N_i<p_i\le L_i\)면 \((L_i-p_i)/(L_i-N_i)\), \(p_i>L_i\)면 \((L_i-p_i)/L_i\)를 부여하고 시간민감 사례 평균을 낸다. 원문 정의의 \(N_i\)는 서비스 접촉 사이의 대기열 구간으로 정의된다. 이 지표의 다중 도크·도크 호환성 확대는 원 연구에서 입증된 결과가 아니다. 출처: 위 DOI의 Methods, Rank-based triage effectiveness.

[제안: TAKT용 독립 라벨] 시간민감 트럭 집합을 현재 규칙이 붙인 긴급 태그만으로 정하면 자가 검증이 된다. 작은 독립 리플레이에서 다른 대기차량 대비 한계비용을 평가하거나, 시각 t에 봉인한 BOM·작지 일정으로 특정 부족 위험을 정의한다. 사후 오라클은 평가에만 쓴다. 서로 다른 자료 수준을 분리한다.

- 입력 신호 유효성: 예정 부족 전 사용 가능 여부, 실제 부족에 대한 sensitivity \(TP/(TP+FN)\), specificity \(TN/(TN+FP)\), precision \(TP/(TP+FP)\); 분모 0은 NA. 하나의 트럭이 여러 위험 배치를 구제할 수 있으므로 이벤트 단위와 차량 단위를 별도로 기록한다.
- 실행 충실도: 가능한 도크-트럭 후보 집합 \(A_e\)에서 사전 봉인 정책의 선호 후보 \(i_e^\pi\)와 실제 호출 차량 \(i_e^{obs}\)의 일치율. \(\sum_e1\{i_e^\pi=i_e^{obs}\}/N_{\rm competitive}\), 후보 2대 이상인 경쟁 이벤트만 분모. 동률 허용은 정책 계약으로 고정. 안전·작업자·호환성에 따른 제외와 fallback을 따로 분류한다.
- 실현 효과: 긴급 차량의 대기만이 아니라 재고 사용가능 시간, 실제 정지비용, 실제 작지 지각·미완료를 기록한다.
- 단일 호환 도크 큐에 대해 WTE/RTE 유사 지표를 계산하되, 복수 도크를 섞어 단일 순위처럼 취급하지 않는다. 각 seed에서 동일 방문 cohort의 FCFS 결과를 별도 계산하여 기준값을 확인한다. 경쟁 기회가 없는 경우에는 NA.

[제안: 상대 순위 손실] 복수 도크 문제에서는 실제 가능 행동 집합 \(\mathcal A_e\)를 사용한 다음 진단값이 더 직접적이다.

$$
R_e=J_e(i_e^{obs})-\min_{i\in\mathcal A_e}J_e(i)\ge0.
$$

\(J_e(i)\)는 동일 상태에서 i를 먼저 선택한 후 동일한 고정 후속정책으로 짧은 시간 H를 평가한 그림자 비용[비용]. 여러 도크 동시 선택이면 i는 배정 조합이다. \(R_e\)는 국소적 기회손실이지 전역 최적성 격차가 아니며, 반사실 비용 계산 자체가 틀리면 평가도 틀린다. 모든 반사실을 실제 실행에 미리 읽는 정책과 관측 가능한 입력만 쓰는 정책을 분리한다.

응급실 결과가 말해주는 것은 신호 판정과 실행을 분리할 필요성이다. 환자의 위험을 제조 비용과 동일시하거나, 의료 우선순위 분류를 그대로 자재에 이식하지 않는다. 의료 결과의 인과성과 실제 생산효과는 각각 별도로 검증해야 한다.

### 3.5 기계학습·경제적 손실: Predict-then-Optimize

[정리+계산] Adam N. Elmachtoub, Paul Grigas, Smart “Predict, then Optimize”, Management Science 68(1), 9–26, 2022(온라인 2021-03-12). 예측이 최종 최적화 결정에서 일으킨 비용 차이를 학습 손실로 사용하고, 선형 목적에 적용 가능한 볼록 대리 손실 SPO+를 도출한다. https://doi.org/10.1287/mnsc.2020.3922 ; 저자 원고 https://arxiv.org/abs/1710.08005

가능해 집합 \(\mathcal X\), 실제 비용 벡터 \(c\), 예측 \(\hat c\), 해 선택 \(x^*(c)\in\arg\min_{x\in\mathcal X}c^\top x\)에 대해, 고정 동률 규칙을 둔 SPO loss는

$$
\ell_{\mathrm{SPO}}(\hat c,c)
  =c^\top x^*(\hat c)-c^\top x^*(c).
$$

두 값의 차이는 예측에서 발생한 최적화 손실[비용]이다. 원 논문의 SPO+ 대리 손실(선형 목적, 최적해 존재 전제)은

$$
\ell_{\mathrm{SPO+}}(\hat c,c)
=\max_{x\in\mathcal X}(c-2\hat c)^\top x
   +2\hat c^\top x^*(c)-c^\top x^*(c).
$$

이는 \(\mathcal X\)가 고정이고 목적 계수만 예측되는 형태를 위한 식이다. TAKT에서는 도착 시간·호환성·재고 제약이 예측과 결정에 따라 바뀌므로 전체 문제에 대한 기존 이론 보장은 없다.

[2024 구현] Bo Tang, Elias B. Khalil, PyEPO: a PyTorch-based end-to-end predict-then-optimize library for linear and integer programming, Mathematical Programming Computation 16, 297–335. 여러 의사결정 손실을 구현한 오픈소스 도구이며 최단경로·배낭·TSP를 평가했다. https://doi.org/10.1007/s12532-024-00255-x ; https://github.com/khalil-research/PyEPO

[제안] TAKT에서는 ML 없이 먼저 비용 민감 평가를 구현한다. 후보 i마다 실제 하역시간 \(p_i\), 예측 \(\hat p_i\)의 MAE를 계산하더라도 그것만으로 모델을 선택하지 않는다. 고정 후보 집합과 동일 반사실 비용표의

$$
D_{\rm regret}=\frac{1}{N_{\rm comp}}\sum_e
  \left[J_e(\arg\min_i\hat J_e(i))-\min_i J_e(i)\right]
$$

를 주 진단량으로 둔다(비용/경쟁 이벤트). 이산 수요에서 커버리지 경계 근처의 시간 오차가 순서를 뒤집는지 별도로 표시한다. 예를 들어 합성 사례에서 실제 후보 비용이 (2,10), 예측 비용이 (8,7)이면 선택으로 추가 발생하는 비용은 8이다. 다른 예측이 (20,30)으로 절대 오차가 더 커도 첫 후보를 선택하면 순서 손실은 0이다. 모든 값은 교육용 합성 비용이며 실측 범위가 아니다.

정량적 위험 확률 \(p_{i,e}\)가 있다면 별도로 Brier score \(\sum (p-y)^2/N\) 및 확률 구간별 예측/실제 빈도(고정 bin)를 계산한다. 여기서 \(y\)는 정의가 봉인된 부족 위험 사건의 사후 발생 여부이며 정책이 이를 예방해 관측되지 않는 경우에는 기준 정책 리플레이의 라벨을 사용한다. 이 지표는 확률 예측 검증을 위한 보조량이고 순서 손실을 대체하지 않는다. Brier의 표준 정의는 Glenn W. Brier (1950), Verification of forecasts expressed in terms of probability, Monthly Weather Review 78(1), 1–3; 이번 조사에서 해당 원문 직접 검증은 not found. 위 식은 자체적으로 명시한 평가 제안이며 SPO의 식으로 주장하지 않는다.

### 3.6 제조 스케줄링: 규칙을 고르는 ML, 마스크, 오프라인 학습

[2023 계산] Yong Gui, Dunbing Tang, Haihua Zhu, Yi Zhang, Zequn Zhang, Dynamic scheduling for flexible job shop using a deep reinforcement learning approach, Computers & Industrial Engineering 180, 109255. 단일 고정 우선순위 대신 여러 dispatching rule의 가중치를 상황에 따라 선택하는 DDPG 기반 접근을 연구했으며 평균 지각을 목표로 하는 보상을 구성했다. https://doi.org/10.1016/j.cie.2023.109255 (공개 초록 수준; 정확한 비교 수치 not found).

[2025 계산] Jesse van Remmerden, Zaharah Bukhsh, Yingqian Zhang, Offline reinforcement learning for learning to dispatch for job shop scheduling, Machine Learning 114, article 191. CP 해와 교란을 포함한 오프라인 궤적으로 학습하고 가능 행동 마스크 및 보수적 Q 학습을 적용했다. https://doi.org/10.1007/s10994-025-06826-w ; https://github.com/jesserem/Offline-LD

[2026 구현] Robbert Reijnen, Igor G. Smit, Hongxiang Zhang, Yaoxin Wu, Zaharah Bukhsh, Yingqian Zhang, Job shop scheduling benchmark: environments and instances for learning and non-learning methods, Annals of Mathematics and Artificial Intelligence, 2026-05-30. 조립 선행 제약, 다중 가능한 기계, 순서 의존 설정시간, 온라인 도착을 포함하는 변형을 같은 벤치마크 환경에 모았다. https://doi.org/10.1007/s10472-026-10007-3 ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances

[제안: 최소 학습 대상] 각 도크 결정 e에서 상태 \(s_e\), 허용 행동 \(A_e\), 선택 \(a_e\), 다음 결정까지 발생한 비용 \(g_e\), 다음 상태 \(s_{e+1}\), 다음 결정까지 경과 \(\Delta_e\) [tick]를 저장한다. 할인하지 않는 유한 지평의 예시로

$$
Q_e^\pi(s,a)=\mathbb E\left[g_e+V_{e+1}^\pi(s_{e+1})\mid s,a\right],
\quad a^*(s)=\arg\min_{a\in A(s)}\hat Q(s,a).
$$

여기서 상태에는 현재 시각/남은 시뮬레이션 지평이 있어야 한다. \(g_e\)에는 이전 결정 이후 누적된 비용이 아니라 해당 결정 구간 비용만 포함한다. 동시 도크 이벤트는 같은 시각의 하나의 배정 결정 또는 명시한 순차 상태 전이로 처리한다. 안전조건·호환성이 불충족된 행동은 최적화 후보에서 제외한다(점수로 상쇄 불가).

장점은 느린 반복 시뮬레이션을 일부 결정에서 값싼 근사로 대체할 가능성이다. 그러나 과거 로그에서 관측되지 않은 행동의 가치는 알 수 없다. 한 기준정책의 로그로 다른 정책이 더 좋다고 선언하지 말고, 소수 후보 반사실을 저장하고 비용 민감 손실을 검증한다. 오프라인 학습이 참된 물리·재고·법규를 배우도록 기대하지 않고 엔진이 강제한다. 도크가 비어도 미래 차량을 위해 의도적으로 놀리는 행동은 기존 서비스 문제와 다른 팔로 분리한다.

## 4. (c) 2021–2026 수치 근거와 전이 조건

다음 수치는 서로 다른 KPI와 조건이다. 묶어서 단일 개선률 범위를 만들지 않는다.

| 연도·출처 | 실제 보고 수치 | 종류·조건·우리 사례에 옮길 수 없는 것 |
|---|---|---|
| 2021–2022 NASA ATD-2 | Charlotte에서 2017년 이후 시범 누계 100만 갤런 이상의 연료 절감; 북텍사스 2020-11-22~2021-09-17 관측 중 잠재 편익 측정조건을 충족한 84편에서 7,000갤런 이상 및 지연 24시간 절감 | [현장 기관 산정] 택싱/공역 허가 및 게이트 대기 변경의 통합 효과. 개별 도크 처리 시간/라인 정지와 단위 및 인과 경계가 다르다. https://www.nasa.gov/centers-and-facilities/ames/nasa-delivers-on-making-gate-to-gate-flights-more-efficient/ |
| 2022 Nadi et al., TRR | 트럭 일정 10% 이동으로 192시간 추가 생산성, 도로 컨테이너 운송 효율 10% 개선 가능이라는 논문 결론 | [계산] 로테르담, 유입 시간대 조절. 하역 선후 변경이 아니다. SAGE 검색 공개 결론과 TU Delft 서지 확인; 상세 분모·원시 입력 및 불확실성 not found. https://doi.org/10.1177/03611981221090940 ; https://repository.tudelft.nl/record/uuid%3Acd878ce0-6b22-4bdd-988f-fec16c81a741 |
| 2024 Diao et al., IMTL | polynomial regression 대비 관계 추정 오차 2% 낮음; 전통 모형 대비 총비용 −5.13%, 예약량 extreme variance −64% | [계산] 작업 유형 구분 및 예약량 최적화. 오차의 상세 분모, 실무 적용 전후 실측, CI는 초록에서 not found. https://apc.aast.edu/ojs/index.php/MARLOG/article/view/MARLOG.2024.13.1.57/0 |
| 2024 Aalto, MMOR | 연구 조건에서 generalized cμ 대비 Whittle 지표의 체계적 우세를 보고 | [계산/정리] 다종 M/G/1, 시간 볼록 비용, IHR 등. TAKT에 대응하는 효과 백분율은 not found; 지표의 최적성 전이 금지. https://doi.org/10.1007/s00186-024-00877-w |
| 2025 van Remmerden et al., Machine Learning | CP 해 100개 기반 학습; 생성 instance의 5개 크기 중 4개에서 기준 학습 방법보다 유의하게 우수, 공개 벤치마크 5개 크기 중 3개에서 우세. 훈련 50,000 step, 비교 온라인 L2D 최소 144만~최대 2,400만 step | [계산] 목적은 주로 makespan, JSSP. 30×20 및 Demirkol의 분포 차이에서는 약화. 훈련 GPU/모형과 TAKT 런타임·비용 목적은 다름. https://link.springer.com/article/10.1007/s10994-025-06826-w (§5.1–5.2) |
| 2026 Johansson et al., BMC MRM | 8 ED, 463,209 방문; 전체 RTE 61.3% (95% CI 59.5–63.1), 표준화 QTE 55.4% (54.5–56.3), 관측-이론 TE 차이 −8.4%~−33.9%(논문 표기) | [관측+계산] 우선순위 효과의 척도이지 대기 감소율 또는 생존 개선율이 아니다. 분류와 실행의 차이 및 제약 점검 용도. https://doi.org/10.1186/s12874-026-02918-w (Discussion) |
| 2026 Reijnen et al., AMAI | 여러 스케줄링 문제와 해법을 통합한 공개 환경 | [구현] 실차량 하역 비용 감소 수치 not found. 모델 입력과 목표를 다르게 설정해야 함. https://doi.org/10.1007/s10472-026-10007-3 |

전이 가능성의 판단은 다음과 같다(제안).

- 항만: 예약 수락·ETA·자원 부하·유입 평준화 메커니즘은 유사하다. 선박 적하/하역과 수출입 컨테이너 배치의 긴급성은 자동차 BOM 부족과 다르다. 도착을 옮겨도 부품 공급이 늦지 않는지 별도 검사한다.
- 공항: 단계별 시각 업데이트 및 낮은 비용 장소로 대기를 옮기는 제어는 유용하다. 게이트가 무한정 무료가 아니듯 공급사 대기·운전시간도 장부에 포함한다. 시간창이나 안전간격을 자동차에 그대로 대입하지 않는다.
- 의료: 업무 실행 여부와 긴급도 정확도를 분리하는 지표가 유용하다. 희귀 위험을 놓치는 손실이 크더라도 동일 위험률·비용·윤리 기준을 가정하지 않는다. 특히 원 논문은 일부 고정 서비스 시각을 사용하므로 실제 TAKT 네트워크의 서비스 시간 변화까지 검증하려면 전체 DES를 재실행한다.
- 대기행렬: 한계비용과 서비스율의 중요성은 직접적인 휴리스틱 후보를 제공한다. 다중 도크/복수 BOM/상류 의존/유한 지평에 대한 정리의 자동 전이는 성립하지 않는다.
- ML: 행동 마스크, 의사결정 손실, 학습/검증 환경 표준화는 유용하다. 정적 makespan 최적화의 성과를 작지 OTIF·비용으로 변환하지 않는다.

공개 자료에서 Leipzig, Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg의 실제 화물별 부족 예측·하역 순위·비용 연계 원시자료 및 슬롯/도착/커버리지의 세 요인별 실측 효과: not found.

## 5. (d) 공개 자료, 벤치마크, 코드 및 이용 조건

| 자원 | 무엇을 시험할 수 있는가 | 접근 조건·제한 |
|---|---|---|
| TriEff (Johansson et al. 2026) | 순위와 시간 기준 TE, 분류 오류 민감도, 합성 환자 흐름을 이용한 지표 단위시험 | R 코드·합성 자료, 논문 Code availability에 CC BY 4.0 명시. 실제 환자자료는 합리적 요청과 기밀 제한. OSF 직접 열기는 실패하여 개별 파일 권한은 not found. https://github.com/AndreJohanssonLund/TriEff ; https://andrejohanssonlund.github.io/TriEff/ ; https://doi.org/10.17605/OSF.IO/FJCSB ; https://doi.org/10.1186/s12874-026-02918-w |
| Offline-LD | CP 해 생성, 행동 마스크 및 오프라인 학습/검증 코드; 생성 인스턴스·결과 폴더 | 공개 GitHub, README에서 Python 3.11·PyTorch 2.1.2·Gymnasium 0.28.1·Minari 0.5.1 명시. LICENSE 파일 존재하나 직접 접근 실패로 라이선스 종류 not found. 실제 코드를 통합·재배포하기 전 확인. https://github.com/jesserem/Offline-LD |
| Job Shop Scheduling Benchmark | 정적/동적 도착, 조립 선행관계, 유연 자원, 순서별 설정 시간; 전통 및 학습 방법 비교 | MIT 라이선스가 저장소 페이지에 명시됨. 문제 유형별 지원 해법이 다름(모든 알고리즘이 모든 변형 지원하지 않음). 제3자 인스턴스의 권리는 별도 확인. https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances ; https://doi.org/10.1007/s10472-026-10007-3 |
| PyEPO | 예측오차보다 의사결정 손실 중심의 LP/MIP 모형 비교 | MIT 코드. 원 연구 재현용 MPC branch 안내. 사용 솔버별 라이선스는 별도; 현재 README에 OR-Tools 등 선택지. https://github.com/khalil-research/PyEPO ; https://github.com/khalil-research/PyEPO/blob/MPC ; https://doi.org/10.1007/s12532-024-00255-x |
| NASA ATD-2 | 대기 위치 변경, 연료·지연·이해관계자 비용을 별도로 분석하는 공개 운영 사례 | 정부 공개 설명·성과 자료 열람 가능. 본 연구에서 자동차와 직접 대응되는 행별 궤적/가중치 다운로드는 not found. https://www.nasa.gov/news-release/nasa-transfers-air-traffic-management-tool-updates-to-faa/ ; https://www.nasa.gov/centers-and-facilities/ames/nasa-delivers-on-making-gate-to-gate-flights-more-efficient/ |
| Nadi et al., TU Delft | 유입 제어 및 시간대 선호 논문 | 기관 저장소에 논문 목록. 실측 원시자료·재배포 라이선스는 not found. https://repository.tudelft.nl/record/uuid%3Acd878ce0-6b22-4bdd-988f-fec16c81a741 ; https://doi.org/10.1177/03611981221090940 |

공개 논문을 읽을 수 있다는 사실과 데이터·코드를 자유롭게 재배포할 수 있다는 사실은 다르다. 실제 환자 또는 공항 운영의 민감한 원시 데이터를 확보하지 않아도 합성 지표와 조립 선행관계 벤치마크로 방법의 단위 검증은 할 수 있다. 공개 데이터에서 실제 자동차 하역 순서에 따른 정지 손실을 보정할 수 있는 공통 자료는 not found.

## 6. (e) TAKT 재현 시험: 기존 설계를 확장하는 반증 계약

### 6.1 기존 판정과 새 계측

기존 일반 조사본의 기준판 B0, FCFS, 슬롯, 커버리지, 반사실 장부 팔 및 홀드아웃 원칙은 유지한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q129/webgpt.md

[제안] 기존 하역 정책 외 다른 레버(트럭 수, 머무름/빈복귀, 배차, 도크·작업자 수, 생산 계획)를 봉인하고 다음 입력/출력 로그만 추가한다.

| 새 로그 | 의미 |
|---|---|
| decision_id, plant, tick, eligible_pairs, exclusion_reason | 그 순간의 실제 선택 공간 및 제약 |
| arrival_plan, arrival_actual, eta_version, eta_asof | 예약·준비·ETA를 분리, 미래 누출 점검 |
| urgent_signal, label_version, baseline_risk_label | 실시간 신호와 사후 또는 봉인 기준 라벨 분리 |
| recommended_pair, executed_pair, override_reason | 분류 정확도와 실제 우선 처리 실행 차이 |
| predicted_use_tick, actual_use_tick, processing_prediction | 완료와 사용 가능 재고의 차이 |
| reference_candidate, alternate_candidate, H, scenario_id, projected_cost, realised_replay_cost | 비용 민감 예측과 국소 반사실 검증 |
| pre_gate_wait, yard_wait, dock_busy, post_unload_wait, truck_work_rest_state | 대기 장소 이동·법규 확인 |
| runtime_ms, timeout, fallback, model_version | 학습/최적화 비용을 포함한 운영 가능성 |

A/A 실행은 기존 비용·OTIF·종료상태가 같아야 한다. 동일 난수 시드를 지정하더라도 행동으로 난수 소비 순서가 바뀌지 않도록 외생 시나리오와 예측 시나리오를 분리한다. 도착 과정 중 정책으로 달라지는 내생 효과는 전체망 실험에서 그대로 허용한다.

### 6.2 장부가 만들어내는 착시 제거

기존 종결 지각을 변경하지 않고 별도의 그림자 장부를 계산한다. 실행 경계 \(T\), 작지 due \(d_j\), 종결 \(C_j\) (미종결 \(+\infty\)), 수량 \(q_j\), 지각 단가 \(\gamma_j\) [비용/(개·tick)]에 대해

$$
L_{\rm accrued}(T)=
 \sum_j\gamma_jq_j[\min(C_j,T)-\max(0,d_j)]_+,\qquad
 J^*=J_{\rm old}-L_{\rm closed}+L_{\rm accrued}.
$$

실행 전에 종결된 작지는 제외하고, 실행 전 연체분이 있다면 기존 장부의 opening balance를 별도 정렬한다. T 이후 비용을 추정한 것이 아니다. 종료 backlog 및 미처리 차량 적재량을 함께 기록한다. 이 식은 사용자 장부에서 유도된 기존 일반 조사본의 정의이며 외부 분야에서 입증된 TAKT 식이 아니다.

새 지표는 시간민감 신호의 precision/recall, 경쟁 이벤트 일치율, 후보의 국소 regret, 예측 오차와 비용 regret, 전체 도착 cohort의 누적 대기, 야드 외부 대기를 추가한다. 짝 시드별 정지/지각/실비/OTIF는 기존 분모를 그대로 유지한다. OTIF는 실행 내 due 작지 중 정시 종결 비율이고 미종결은 실패다. 원래 장부와 그림자 장부를 섞지 않는다.

### 6.3 비교 팔과 실행 순서

| 팔 | 한 번에 바꾸는 요소 | 주 검증 |
|---|---|---|
| B0 | 현재 실제 정책 그대로 | 기준 |
| B1–B3 | 기존 보고서의 FCFS/슬롯/커버리지 규칙 | 기본 비교 유지, 슬롯 없으면 해당 팔 NA |
| N1 | 도크가 비면 시간 한계손실률/예측 점유시간 최대 | cμ 계열 휴리스틱의 국소 비용 검증 |
| N2 | 경쟁 시 가능 후보의 인접 교환 비용 직접 비교 | 독립성·BOM 결합 실패 검출 및 N1의 국소 후회 |
| N3 | N2를 모방하는 비용 민감 순위모형(봉인 데이터) | 추론비용 감소와 후회 증가의 교환 |
| A1(별도) | 예약/출발 부하 평준화만 | 유입 제어의 독립 효과; 예약 없는 판에서는 별개 모델 변경 |
| A1×N1(별도) | 유입+서비스 2×2 | 혼잡 및 우선순위 상호작용 |

N1의 한계비용 근사는 처음부터 학습하지 않는다. 소형 결정에서 N2를 이용하여 검산한다. N2가 계산예산을 초과하면 N1 또는 B0로 복귀하고 복귀 횟수도 효과 계산에 포함한다. N3는 N2의 데이터 생성 조건과 계산 비용이 명시되고 독립 평가에서 유용할 때만 진행한다. 새 물리 모형이나 수요 분포를 만들지 않는다는 원칙을 지킨다.

### 6.4 작은 반증용 합성 사례(숫자는 모두 제안, 외부 실측 아님)

| ID | 입력과 사전 기대 | 반증/검산 |
|---|---|---|
| N-C1 선형 인접 교환 | 동일 빈 도크, A: p=4, c=2; B: p=2, c=3. A→B 비용 26, B→A 비용 18 | N1이 B를 앞에 놓지 않으면 단위/정렬 오류. 제약 없는 축약 문제에서만 정리 확인 |
| N-C2 비용 비가산 | 두 대가 서로 보완적인 X,Y를 싣고 있어 한 대만 내려서는 생산 재개 불가; 별도 Z 차량은 즉시 다른 배치 해제 가능 | N1 단독 점수의 보완성 한계 검출, N2에서 순서 조합 검토. 단일차량 점수가 항상 최적이라는 가설 반증 |
| N-C3 도착 불확실성 | 긴급 차량 아직 미도착, 일반 차량은 등록 완료. ETA 지연·오차를 별도 예측 분포로 주입 | 즉시 하역 정책은 미도착 차량을 선택하지 않아야 한다. 의도적 idle/wait는 별도 정책 |
| N-C4 triage 분리 | 모두 같은 도크 가능, 실제 긴급 1대, 정책이 긴급으로 잘 분류하나 운영자/자원 때문에 뒤로 밀리는 로그 합성 | precision=1이어도 실행 일치율 및 순위 효과 저하 검출. 단순 긴급도 정확도만의 채택 가설 기각 |
| N-C5 예측/결정 불일치 | 실제 후보 비용 (2,10), 예측 (8,7)과 (20,30) | 두 번째 예측의 MAE가 커도 regret 0; 첫 번째는 regret 8. 비용/예측 지표의 차이 확인 |
| N-C6 대기 위치 이동 | 동일 트럭 집합을 도크 앞 대신 상류에서 대기하게 조작하되 도크 시작 시각 같게 고정 | 야드 대기 감소 자체는 성공 아님. 전체 누적 대기 및 실비에서 개선이 확인되어야 함 |
| N-C7 종료 비용 | T=20, due=10, q=1, 단가=1; C=18과 미종결 비교 | 기존 지각 8 대 0, 그림자 지각 8 대 10. 비용 회피를 개선으로 인정하지 않음 |

C1의 단순 계산은 \(J_{AB}=2(4)+3(6)=26\), \(J_{BA}=3(2)+2(6)=18\). 나머지는 독립 상태 및 기대 순서가 있는 논리 시험으로서 구체 수요량과 서비스 시간은 해당 판의 단위 시험에서 명시해야 한다. N-C2에서 어떤 순서가 전체망 장부 최선인지는 비용과 후속 제약에 따라 달라지므로 특정 답을 강제하지 않는다.

### 6.5 개발·홀드아웃과 통계

[제안] 일반 보고서의 Leipzig 개발판, Mladá Boleslav 1차 홀드아웃을 그대로 활용한다. 다른 판(Mikawa, Asan, Spartanburg, Regensburg의 독립 구현 여부 확인 필요)을 추가 검증으로 사용한다. 기존 시드가 이미 봉인되었다면 그대로 사용한다. 새 실험의 예시 시드 그룹은 개발 129201–129215, 홀드아웃 129301–129330이고 이 수가 통계적으로 충분하다는 근거는 없다. 실제 시드 스키마와 이미 사용한 번호의 충돌을 검사한다.

개발에서 예측 지평·\(\delta\)·계산예산·동률 및 fallback을 선택한다. 기존 일반 보고서의 H=60/240/720틱 제안에 대해 동일 민감도를 보되 \(\delta\)는 1틱과 실제 가능한 다음 도크 기회까지의 지연을 비교한다. 실측 최적값이라고 부르지 않는다. 홀드아웃에서 이 설정을 다시 고르지 않는다. 부하 수준은 실제 경쟁기회 빈도 및 도크 가용률에 따라 나누며, 희귀 긴급도 오류·공유 지게차·상류 보완성·긴 하역·ETA 오류를 별도 스트레스 조건으로 넣는다. 변화시킨 입력은 명시하고 각 조건 안에서만 짝 비교한다.

기존 짝 신뢰구간 계획을 따르되, 추가적으로 N1의 regret 감소가 실제 그림자 장부 개선을 설명하는지 seed별 방향을 비교한다. 주 비교는 사전에 하나 지정한다(예: N1 vs B3, 기존 B0 비교도 유지). 시드가 독립 단위이며 결정 이벤트 수를 독립 표본 수로 부풀리지 않는다.

$$
D_s=J^*_{N1,s}-J^*_{B3,s},\quad
CI_{95}=\bar D\pm t_{0.975,n-1}s_D/\sqrt n.
$$

비용 우월성은 CI 상한 <0, OTIF 비열등성은 사전 승인된 마진 \(\epsilon_{\rm OTIF}\)에서 차이 CI 하한 \(\ge-\epsilon_{\rm OTIF}\)를 평가한다. 기존 프로젝트의 수치 마진은 not found이므로 새 마진을 확정하지 않는다. 다중 주비교는 사전 보정 계획을 사용한다. 통계적 계획의 근거는 일반 보고서에서 확인한 Law(2023)와 기존 계약을 재사용한다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q129/webgpt.md 참조); 이번 시각의 새 근거는 Johansson의 시점/순위 지표와 Elmachtoub의 의사결정 손실이다.

### 6.6 무엇이 제안을 무효화하는가

- 구현 무효: A/A 불일치, 미래 상태 누출, 동시 도크 중복 배정, 안전·호환·운전시간 위반, N-C1 부호 반대, N-C5 비용 regret 잘못 계산.
- cμ 계열 가설 기각: 충분한 경쟁기회가 있는 홀드아웃에서 N1이 B3보다 반사실 순서 비용 또는 실제 그림자 총비용을 명확히 악화시키거나 기존 판정 계약 위반. 신뢰구간이 0을 포함하면 방향 불명이지 무효의 증명은 아니다. N2와의 큰 격차가 보완성 상태에 몰리면 단일 지표 가정이 깨진 것으로 분류한다.
- triage 가설 기각: 긴급 태그의 precision/recall 또는 순위 효과가 개선되어도 실제 자재 사용가능 시점과 정지·지각 비용이 개선되지 않으면 우선순위 신호가 최종 경제효과를 설명한다는 가설이 지지되지 않는다. 도크 경쟁 자체가 희귀하면 적용 기회 부족으로 구분한다.
- 혼잡 제어 가설 기각: 야드 대기만 줄고 상류 대기·총 트럭 시간·정지/지각이 악화하면 큐를 옮긴 것뿐이다. 유입 변경으로 서비스 팔의 효과를 부풀렸으면 A×B 분해를 다시 실시한다.
- ML 가설 기각: MAE가 좋아졌지만 비용 regret이 나빠지거나, 보지 못한 판의 비용/OTIF가 악화되면 의사결정 개선으로 채택하지 않는다. 평균 추론시간이 짧아도 타임아웃·fallback이 많으면 운영상 장점 미입증.
- 장부/통계 가설 기각: 미종결 증가로 원 장부만 낮아지거나, 홀드아웃 튜닝 후 동일 홀드아웃을 시험으로 재사용하면 채택하지 않는다. 새 blocked 작지·법규 위반은 기존 계약에 따른 기각.

## 7. 불확실성·검색 한계·선택 사항

- INFORM 제품 내부 모델 및 실제 고객의 슬롯/도착/라인 커버리지 계수는 기존 조사에서도 not found이며, 이번 이웃 분야 탐색에서도 새 직접 증거를 발견하지 못했다.
- 최신 연구는 2026-11-29까지 검색에서 식별한 결과에 한정된다. 전체 문헌에 대한 체계적 리뷰/메타분석을 수행한 것은 아니다. 항만 일부 MDPI/ScienceDirect, Nadi의 SAGE 및 기관 원문 직접 열기가 차단되었다. Nadi는 공개 검색에 노출된 결론과 기관 서지/초록에 한정했다. Diao는 학술지 페이지의 초록을 직접 열었다. Gui는 초록 수준이다. EUROCONTROL 규격 자체 PDF와 Reijnen의 전체 PDF는 읽지 않고 공식 페이지/초록 및 저장소를 사용했다. 자료의 표나 그림을 PDF 원본 이미지로 분석하지 않았으므로 미확인된 표 수치를 기입하지 않았다.
- Aalto, Johansson, van Remmerden의 Springer HTML 본문 및 관련 방법·결과 단락을 열어 확인했다. PyEPO 논문은 공개 초록/코드·데이터 안내에 제한되었으며 공개 저장소로 구현 범위를 확인했다. SPO는 저자 공개 원고와 출판 서지를 확인했다. Offline-LD 라이선스 파일 및 TriEff OSF 세부 권리 확인 실패를 명시했다.
- 환자 데이터, 항만 차량 로그, 항공편 운영자료를 다운로드하거나 분석하지 않았다. 코드를 실행하거나 TAKT의 시뮬레이션을 돌리지 않았다. 인용된 성과는 출처가 제시한 관측/계산 결과이며 독립 재현은 아직 없다.
- N1/N2/N3, 2×2 설계, 예시 시드와 홀드아웃 선택, 유한 차분 방식, 진단 지표는 본 보고서가 제안한 선택이다. 최적 가중치, SLA 시간창, 위험 임계치, 보정된 CVaR 위험수준, 최적 계산예산 및 비용/OTIF 마진의 공개 근거는 not found. 임의 기본값을 채택하지 않는다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경 권고 | 근거 |
|---|---|
| 예약량 제어와 실제 대기열 서비스 순서를 별도 레버 및 2×2 실험으로 분리 | Nadi et al. 2022 https://doi.org/10.1177/03611981221090940 ; Diao et al. 2024 https://apc.aast.edu/ojs/index.php/MARLOG/article/view/MARLOG.2024.13.1.57/0 |
| 게이트·야드·도크·자재 사용 가능의 이정표와 각 위치 대기비용을 분리 | NASA ATD-2 https://www.nasa.gov/centers-and-facilities/ames/nasa-delivers-on-making-gate-to-gate-flights-more-efficient/ ; EUROCONTROL A-CDM https://www.eurocontrol.int/concept/airport-collaborative-decision-making |
| 커버리지 외에 한계 지연 비용률/서비스율 지표를 제한된 조건의 휴리스틱으로 비교 | Van Mieghem 1995 https://www.kellogg.northwestern.edu/academics-research/research/detail/1995/dynamic-scheduling-with-convex-delay-costs-the-generalized-c/ ; Mandelbaum & Stolyar 2004 https://doi.org/10.1287/opre.1040.0152 ; Aalto 2024 https://doi.org/10.1007/s00186-024-00877-w |
| 긴급 판정의 정확도, 이론상 순서, 실제 순서, 장부 효과를 각각 검증 | Johansson et al. 2026 https://doi.org/10.1186/s12874-026-02918-w ; 합성 지표 코드 https://github.com/AndreJohanssonLund/TriEff |
| ETA·커버리지 예측의 MAE 외에 선택으로 발생한 반사실 regret 계측 | Elmachtoub & Grigas 2022 https://doi.org/10.1287/mnsc.2020.3922 ; Tang & Khalil 2024 https://doi.org/10.1007/s12532-024-00255-x |
| 비용 민감 오프라인 후보 학습은 정확한 반사실 평가와 마스크 이후에 검토 | van Remmerden et al. 2025 https://doi.org/10.1007/s10994-025-06826-w ; Reijnen et al. 2026 https://doi.org/10.1007/s10472-026-10007-3 |
| 외부 성과율을 자동차 장부 목표로 강제하지 않고 판별 홀드아웃·종료 장부·반증 시험 사용 | 위 모든 연구의 서로 다른 대상/목적과 한계; 기존 TAKT 평가 설계 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q129/webgpt.md |
