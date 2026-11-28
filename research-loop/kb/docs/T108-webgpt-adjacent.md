---
id: T108-webgpt-adjacent
question_id: T108
domain: quality-metrology-maintenance
source: webgpt-adjacent
title: 정비 주문이 줄어도 생산량이 감소하는 원인
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 생산 감소가 관찰된 16/62핀의 후속
---
# T108 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T108 — 고장 정지시간을 줄이는 정비의 생산능력 손실: 이웃 분야와 2021–2026년 동향

조사 기준일: 2026-11-29. 조사 방식: 일반 채팅과 웹 검색. Deep Research 미사용.

## 0. 요약 및 기존 조사와의 차별점

GitHub에서 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T108/webgpt.md 를 읽고 출처 목록과 내용을 확인했다. 기존 보고서가 다룬 제조라인 RAM/OEE, 직렬 라인의 기회정비, Weibull 모형, 공유 인력, 네 가지 반사실, 공개 제조 데이터와 2설비 직렬 예제를 재조사하는 대신, 풍력·철도·전력망·클라우드·의학·통계·머신러닝의 대응 방법 및 최근 발전을 조사했다.

**고장 정지시간 감소는 편익의 원인이 될 수 있으나 최종 생산능력 개선을 보장하지 않는다.** 인접 분야가 추가로 제공하는 핵심은 시간·공간별 서비스 기회비용, 예약과 실제 실행의 차이, 동시에 중단할 수 있는 능력의 한도, 불확실한 정비창과 공동자원, 관측 결과에서 개입의 인과효과를 식별하는 절차다.

| 증거 수준 | 이번 시각에서 추가로 확인한 내용 | 근거 |
|---|---|---|
| 확립된 표준/정의 | 풍력의 시간 기준 가용성과 생산 기준 가용성은 분리된 지표이며 중첩 상태의 분류 우선순위가 있다. | IEC 61400-26-1:2019, https://webstore.iec.ch/en/publication/62548 |
| 현장 관측 | 철도에서 예약된 정비창과 실제 수행된 정비가 상당히 불일치했다. | Ivina·Palmqvist(2023), https://doi.org/10.1016/j.trip.2023.100927 |
| 조건부 모형 결과 | 저발전 시점·출동·접근 조건을 함께 고려한 일정과 확률적 잔여수명 재계획이 특정 비교 정책보다 비용을 낮췄다. | Papadopoulos 등(2022), https://doi.org/10.1109/TSTE.2021.3104982 ; Borsotti 등(2026), https://doi.org/10.1016/j.oceaneng.2026.125424 |
| 구체적 운영 관행 | 클라우드는 자발적 중단을 제한하며 이미 발생한 비자발적 장애도 중단 예산에 반영한다. | https://kubernetes.io/docs/concepts/workloads/pods/disruptions/ |
| 방법론 및 한계 | 목표 비교시험을 먼저 명세하면 일부 관측 연구의 설계 편향을 방지할 수 있으나 미관측 교란과 측정 오류가 해결되는 것은 아니다. | Cashin 등(2025), https://doi.org/10.1136/bmj-2025-087179 ; Kausik 등(2024), https://proceedings.mlr.press/v238/kausik24a.html |
| 미확인 | 산업 공통의 양품 손실/정비시간 계수 및 정비·생산량·큐·인력·독립 기준양품·정책 개입이 모두 연결된 공개 실측 공장 데이터 | not found. 제5절 참조. |

권고는 정비창을 단순 유휴시간이 아니라 시나리오별 기회비용으로 계산하고, 공유 인력과 최소서비스 제약으로 후보를 제한한 후 최종 양품 차이를 검증하는 것이다. 정비가 설비의 참 물리 상태를 바꾼 것인지 계측기만 바꾼 것인지 별도 개입으로 표시한다. 이 권고는 공장 실측 검증 완료를 뜻하지 않는다.

### 0.1 범위, 확인 방법, 가정

- 2021–2026년 연구를 중심으로 하되 IEC의 2019년 표준, 2019년 클라우드 트레이스 등은 비교 기준 및 공개 자료로 사용했다. 기존 보고서에 등장하지 않았던 출처를 우선했다.
- IEEE, NSF 공개 저자본, NREL/NLR 기술보고서, 철도 운용 및 정비, ENTSO-E, Kubernetes 공식 문서, 의학 학술지, PMLR, OCEL, Zenodo 등의 자료를 검색하고 열어 확인했다.
- 일부 Elsevier/Wiley 페이지의 직접 접근은 403, 일부 Zenodo/기관 페이지는 429 또는 cache miss, PubMed/PMC 일부는 보안 확인 화면이 반환되었다. 접근 가능한 소속기관 초록, 검색 색인에 표시된 발행사 원문 일부, 공개 PDF 및 공식 설명을 사용했다. NSF와 NREL PDF의 표를 텍스트로 확인하고 페이지 이미지 조회도 시도했으나 실패했다. 확인하지 못한 세부 수치·접근 조건은 not found라고 적었다. 외부 원천 데이터의 전체 다운로드·재학습·정책 실증은 실행하지 않았다.
- TAKT 내부 브리프 01-FACTORY-SIM-BRIEF.md(2026-11-28, 잠정 내부자료)에서는 직접 정비로 물리적 고장이 해결되더라도 경제성 조건을 통과하지 못하는 사례와 후보 평가 시간이 오래 걸리는 문제가 나타난다. 외부 검증 통계와 혼합하지 않는다.
- 기본 평가 단위는 동일 달력기간, 초기 WIP와 외생 조건, 동일 제품 단위 및 독립 기준검사의 생산라인이다. 다품종 제품은 제품별 단위와 경로를 보존한다. 안전상 필수 정비를 생략하는 정책은 현실 적용이 아니라 시뮬레이터 내부 진단용에 한정한다.
- 다음의 수리식은 별도 표시하지 않는 한 출처의 아이디어를 공장에 이전한 연구 설계 및 유도식이다. 국제표준 원문 공식이나 검증된 공통 계수라고 주장하지 않는다.

## 1. (a) 결정 및 측정량의 운영 정의

### 1.1 설비 상태가 아니라 서비스 결과를 중심에 둔다

IEC 61400-26-1:2019, Wind energy generation systems — Availability for wind energy generation systems는 시간·생산 가용성을 유도하는 정보모형과 중첩 상태의 우선순위 및 진입·이탈 기준을 정의한다. 터빈 한 대뿐 아니라 여러 터빈과 발전소 계통 접속점도 평가 범위에 포함할 수 있다. 표준 전문은 유료여서 공개 초록의 범위로 한정한다. 공식 출처: https://webstore.iec.ch/en/publication/62548 .

철도의 정비는 선로 자원을 예약·점유하여 열차 운행과 충돌할 수 있다. 열차 시간표, 승강장, 정비를 공동 최적화하는 연구가 이 관계를 다룬다. Transportation Research Part B: Methodological 158, 210–238, 2022, https://doi.org/10.1016/j.trb.2022.02.002 (발행사 접근 제한으로 저자 전체 명단의 확인은 not found).

| 분야 | 결정 단위 | 실제 결과 단위 | 이전 가능 / 불가능 |
|---|---|---|---|
| 풍력 | 터빈 정비 시점, 접근창, 출동 | 터빈 또는 단지 MWh, 시간, 계량기 | 생산량 가중 기회비용 / 풍속-출력곡선 자체는 공장에 적용 불가. https://doi.org/10.1109/TSTE.2021.3104982 |
| 철도 | 선로 구간 점유와 재계획 | 열차 통과, 지연, 작업시간 | 예약과 실행의 분리 / 지연을 웨이퍼 수량으로 변환 불가. https://doi.org/10.1016/j.trip.2023.100927 ; https://doi.org/10.1016/j.omega.2023.102999 |
| 클라우드 | 노드 배제, 복제본 가용성 | 가용 복제본, 서비스 요청 | 동시 중단 한도 / 균질 복제본 가정을 재진입 공정에 그대로 적용 불가. https://kubernetes.io/docs/concepts/workloads/pods/disruptions/ |
| 의료·통계 | 특정 시점의 치료 전략 | 사전 지정 추적기간의 결과 | 자격·비교 정책·시간 원점 일치 / 개별 환자 독립성을 공유 인력·큐에 적용 불가. https://doi.org/10.1001/jama.2022.21383 ; https://doi.org/10.1136/bmj-2025-087179 |

공장용 결정 단위는 (라인 또는 공동자원으로 연결된 셀, 결정 시각, 대상 설비, 행동, 평가기간)이다. 개별 고장 건수, 정비사 작업 건수, 검사 알람 수는 중간 지표다. 다른 설비에 대한 정비가 공유 자원 및 큐를 통해 결과에 영향을 주면 각 설비를 독립 표본으로 취급하지 않는다.

### 1.2 시간 가용성, 서비스 가용성 및 정비시간당 손실

풍력의 시간 기준과 에너지 기준 가용성에서 착안한 공장 전용 정의:

$$
A_{\rm time}=1-D/T,\qquad
A_{\rm service}(a;b)=G_a(T)/G_b(T),\qquad
L(a;b)=G_b(T)-G_a(T).
$$

$T$ [h]는 비교기간, $D$ [h]는 사전에 정의한 비가용 상태의 중복 제거 시간, $a$는 후보 정책, $b$는 기준 정책 또는 명시된 이상 상태, $G_a$ [개]는 동일 제품 단위 및 고정 기준검사에서 해당 기간 내 최종 완료한 양품이다. 가용성 비율은 무차원이다. 여기서 $A_{\rm service}$는 비교 지표이므로 1을 초과할 수 있으며 IEC의 원래 지표라고 부르지 않는다. $G_b=0$이면 정의되지 않는다. $L$은 양수면 손실, 음수면 추가 생산이다. 참고: https://webstore.iec.ch/en/publication/62548 ; https://www.nlr.gov/wind/openoa .

$$
H_a^{PM}=\sum_i\int_0^T m_{i,a}(t)\,dt,\qquad
\ell_a=\frac{G_b-G_a}{H_a^{PM}}.
$$

$m_i(t)$는 해당 장비가 PM 때문에 잠겨 있는 지시함수, $H^{PM}$ [machine-h], $\ell$ [양품 개/machine-h]. PM 작업 인시 [person-h], 정비 실제 작업시간, 준비·대기·재가동 때문에 설비를 잠근 시간, 전체 벽시계 정비시간은 따로 보존한다. 분모 0은 NA. 같은 손실률이라도 분모가 다르면 직접 비교하지 않는다.

풍력에서 에너지 $E=\int P(t)dt$ [MWh], 전력 $P$ [MW], 시간 [h]이다. NREL/NLR의 OpenOA는 정상 생산 가정의 에너지, 비가동 손실, 전기적 손실을 구분한다. 단일 장비·무버퍼·무회복의 특별한 경우에 공장 직접손실을 다음과 같이 근사할 수 있다.

$$
L_{\rm direct}\approx\int_0^T r^*(t)m(t)\,dt .
$$

$r^*(t)$ [양품 개/h]는 정비를 하지 않았을 때의 추가 출구 생산률이지 단순 명목 장비 속도가 아니다. 버퍼, 생산회복, 재진입 및 다른 장비의 고장과 중복을 포함하는 일반 공장에서는 이 적분을 보편 공식으로 채택하지 않는다. 풍력 분야의 원리 근거: https://www.nlr.gov/wind/openoa ; https://doi.org/10.1109/TSTE.2021.3104982 .

### 1.3 결정 당시 공개된 정보와 독립 결과를 분리

Hernán, Wang, Leaf(2022), Target Trial Emulation: A Framework for Causal Inference From Observational Data, JAMA 328(24), 2446–2447, https://doi.org/10.1001/jama.2022.21383 . 의료에서는 비교 대상 개입과 자격, 추적기간을 먼저 정의한다. Cashin, Hansford, Hernán 등(2025), TARGET Statement, BMJ 390:e087179, https://doi.org/10.1136/bmj-2025-087179 는 비교효과·식별 가정·데이터 매핑과 민감도 보고를 요구하는 지침이다.

| 결정 당시 사용 허용 | 사후 채점 전용 |
|---|---|
| 현재 관측 센서, 계측기 교정 및 검사 이력 | 주입된 참 고장 원인, 실제 향후 고장시각 |
| 현재 큐·WIP·인력 위치와 예약 | 실제 정비 종료, 예상 초과, 후속 대기열 |
| 이미 발행된 수요·RUL·정지 지속시간 예측 | 실현 수요 및 예측 갱신 전에 몰랐던 실제 지속시간 |
| 사전 승인 안전조건과 정책 버전 | 독립 기준검사 및 사후 수정된 고장 라벨 |

기록 필드로 event_time, recorded_at, available_at, revision_id를 제안한다. 계획 정비와 실제 정비는 서로 다른 ID를 보존하고 연결한다. available_at이 결정 시각보다 늦은 값은 정책에서 읽지 못하게 한다. ENTSO-E는 계획 비가용과 실제 비가용, 업데이트의 보고 시점을 구분한다. 이 원칙의 전이 근거: https://transparencyplatform.zendesk.com/hc/en-us/articles/16652173943828-Planned-Unavailability-Changes-in-Actual-Availability-of-Generation-Production-Units-15-1-A-15-1-B-15-1-C-15-1-D ; https://doi.org/10.1136/bmj-2025-087179 .

## 2. (b) 기회정비·공유 인력·동시 병목 정지를 해결하는 방법

### 2.1 풍력 OR — 기회는 출동, 생산, 접근의 세 가지

Papadopoulos, Coit, Ezzat(2022, 온라인 2021), Seizing Opportunity: Maintenance Optimization in Offshore Wind Farms Considering Accessibility, Production, and Crew Dispatch, IEEE Transactions on Sustainable Energy 13(1), 111–121. DOI https://doi.org/10.1109/TSTE.2021.3104982 ; 공개 저자본 https://par.nsf.gov/servlets/purl/10343448 ; 소속기관 https://www.researchwithrutgers.org/en/publications/seizing-opportunity-maintenance-optimization-in-offshore-wind-far-2/ .

HOST는 인력 출동을 묶는 기회, 예상 저발전 시점, 실제 접근이 가능한 기회를 동시에 고려하는 다단계 rolling-horizon MILP를 제안했다. 실측 바람·파랑·발전 입력을 사용한 계산 실험이며 실제 정비정책을 무작위로 전환한 현장 시험은 아니다. 저자들은 기회정비의 정의가 문헌에서 일치하지 않는다는 점도 지적한다.

공장에 이전할 때 세 축을 별도로 둔다.

- 출동 기회: 동일 클린룸 구역에 자격 있는 정비사, 부품 및 도구가 이미 도착해 있다.
- 접근 기회: 안전 격리, 제품 배출 및 작업허가가 완료되어 실제 정비할 수 있다.
- 생산 기회: 그 장비를 일시 제거하더라도 대체 설비·버퍼 또는 하류 상태 때문에 최종 양품 한계손실이 작다.

출동 비용 절감이 생산 기회와 동일하지 않다. 병목 두 대를 같은 시점에 끄는 것이 인력 이동에는 효율적이어도 생산에는 불리할 수 있다. 이를 구별하는 제안의 근거는 위 HOST 연구이다.

### 2.2 철도 OR — 정비창과 생산일정의 공동 계획

Nijland, Gkiotsalitis, van Berkum(2021), Improving railway maintenance schedules by considering hindrance and capacity constraints, Transportation Research Part C 126:103108, https://doi.org/10.1016/j.trc.2021.103108 . 정비 중 주박 열차가 방해받는 정도와 용량을 MILP에서 함께 고려한다.

Ji, Wang, Zhang, Yin, Ma, Yang(2024), Optimization of train schedule with uncertain maintenance plans in high-speed railways: A stochastic programming approach, Omega, 102999, https://doi.org/10.1016/j.omega.2023.102999 . 정비계획의 불확실성을 2단계 확률계획으로 반영하며 분해법을 제안했다. 공장에 이전할 핵심은 먼저 결정할 정비 및 생산 일정과 차질이 현실화된 뒤의 허용 재계획을 구분하는 것이다.

Yang, Ye, Huo, Yang, Ni, Chen(2026), Robust rescheduling of train timetables and maintenance windows considering uncertain disruption duration: a generalized branch-and-Benders-cut approach, Transportation Research Part C 190:105781, https://doi.org/10.1016/j.trc.2026.105781 . 불확실한 운행중단 기간에서 정비창을 재배치하는 rolling-horizon 분포강건 최적화 접근을 제안한다. 이미 생긴 빈 용량을 활용하면서 정비를 반복 취소하는 손실도 고려한다. 발행사 초록 및 색인에 나타난 원문 일부를 확인했다. 전체 수식·독립 실측 검증은 not found.

공장 적용: 정비 창에 생산 일정만 맞추거나 반대로 생산 계획을 고정하고 정비만 맞추지 않는다. 투입·경로·정비 시점을 공동 후보로 평가하되 이미 확정한 납기·큐 대기·정비 안전기한을 장부에서 숨기지 않는다.

### 2.3 공동 일정의 최소 수리모형

아래는 HOST 및 철도 연구의 개념을 TAKT에 맞춰 재작성한 모형이다. 논문 수식의 직접 인용이 아니다.

$k=0,\ldots,K-1$ 틱, $\Delta t$ [h/tick], 정비작업 $j$의 시작 $u_{jk}\in\{0,1\}$, 작업 진행 여부 $m_{jk}\in\{0,1\}$, 정비시간 $d_j$ [tick], 허용 최초/최후 시작시각 $e_j,l_j$ [tick]라 하면:

$$
\sum_{k=e_j}^{l_j}u_{jk}=1,\qquad
m_{jk}=\sum_{\tau:\tau\le k<\tau+d_j}u_{j\tau}.
$$

필수 작업을 한 번만 시작하고 비선점 조건을 유지한다. 선택작업은 첫 식의 우변을 채택 변수 $v_j\in\{0,1\}$로 바꾼다. 확률적 작업시간은 시나리오별 점유로 표현한다.

$$
\sum_j a_{jc}m_{jk}+b_{ck}\le C_{ck}.
$$

$c$는 숙련 인력 그룹, $a_{jc}$ [person]는 작업에 필요한 인력, $b_{ck}$ [person]는 이미 예약된 사람, $C_{ck}$ [person]는 교대별 가용 인력이다. 공유 도구·부품·안전 허가도 자원으로 모델링 가능하다. 이동·준비·정비·재자격을 분리된 상태로 기록한다.

$$
\min_{u,\pi} E_\omega\left[
p_G(G_{\rm ref,\omega}-G_\omega(u,\pi))
+\sum_j c_jv_j+c_{\rm crew}H_{\rm lab,\omega}
+p_Q B_{\rm term,\omega}
\right].
$$

$\omega$는 사전에 정의한 불확실성 시나리오, $\pi$는 이후 관측에 따른 허용 재계획 정책. $p_G$ [원/양품], $c_j$ [원/작업], $c_{\rm crew}$ [원/person-h], $H_{\rm lab}$ [person-h], $B_{\rm term}$ [개]는 미완료량의 별도 평가분, $p_Q$ [원/개]는 사전 승인된 종료 페널티. $p_G$로 이미 청구한 동일 손실을 $p_Q$로 또 청구하면 안 된다. 물리량 비교에서는 화폐 항을 빼고 종료 WIP를 별도 보고한다. 산업 공통 $p_G,p_Q$는 not found.

첫 결정은 이후 실현 시나리오에 의존하지 않도록 비예견성을 강제한다. 이후 결정 때 새로 관측한 정보만 사용하여 재계획한다. 작은 후보의 열거 및 간단한 보존식부터 시작하여 필요한 경우 MILP/DES 혼합으로 확장한다. 관련 원리: https://doi.org/10.1109/TSTE.2021.3104982 ; https://doi.org/10.1016/j.omega.2023.102999 ; https://doi.org/10.1016/j.trc.2026.105781 .

### 2.4 클라우드 — 동시 중단 예산과 공동 병목

Kubernetes의 PodDisruptionBudget(PDB)은 v1.21부터 stable로 표시된다. Eviction API를 사용하는 자발적 중단에서 복제 애플리케이션의 가용 복제본 수를 보호한다. 이미 발생한 비자발적 장애는 예산을 소모하지만 PDB가 그런 장애를 예방하는 것은 아니다. 워크로드의 자체 rolling update는 별도 설정으로 제어한다. 공식: https://kubernetes.io/docs/concepts/workloads/pods/disruptions/ .

공장에서는 복제본 수 대신 유효 처리능력을 기준으로 한 admission control을 제안한다.

$$
C_g(k)=\sum_{i\in I_g}r_i z_i(k),\qquad
C_g(k)\ge C_g^{\min}(k).
$$

$g$는 대체 가능한 공정 자원 그룹, $I_g$는 레시피·제품 자격·보조자원 조건을 만족하는 설비 집합, $r_i$ [개/h]는 정상 처리률, $z_i(k)$는 가동 가능 여부(0/1), $C_g^{\min}$ [개/h]는 서비스와 안전에 필요한 최소 능력이다. 부분 성능 저하는 $z_i\in[0,1]$의 유효 능력 비율로 일반화할 수 있다. 직렬·재진입 설비를 단순 합산하지 않으며 경로와 공유 로봇 제약을 추가해야 한다. 공정마다 동일한 최소서비스 임계값을 쓸 근거: not found.

단순 출구 근사식은 다음과 같다.

$$
y(k)\le\min\{Q(k)+x(k),C_g(k)\Delta t,C_{\rm down}(k)\Delta t\}.
$$

$Q$ [개]는 이용 가능한 WIP, $x,y$ [개/tick]는 유입·완료량, $C_{\rm down}$ [개/h]는 하류 능력이다. 이 식은 최소 상한일 뿐 실제 DES의 이벤트 순서와 물질수지, 공정별 소요시간을 대체하지 않는다.

동시 정지의 손실은 시뮬레이터의 동일 스냅샷에 대상 중단만 적용하는 비교를 통해 정의한다.

$$
L_i=G(\varnothing)-G(i),\quad
L_{ij}=G(\varnothing)-G(i,j),\quad
\Gamma_{ij}=L_{ij}-L_i-L_j.
$$

$G$는 동일 경계 최종 양품 [개], $\Gamma$ [개]가 음수면 손실 중복 또는 완충, 양수면 상호 악화가 나타난다. 직렬 무버퍼에서는 동시 정지로 손실이 중복될 수 있고, 병렬 대체능력이 동시에 제거되는 경우 상호 악화도 가능하다. 이는 정의와 물리 제약에서 유도되는 관계다. 미래 건강을 변화시키는 정비에서는 즉시 중단 효과와 장기 정책 효과의 의미를 구별한다. 공유 인력 때문에 물리적으로 불가능한 동시 작업의 반사실은 NA로 남긴다. 원리 근거: https://kubernetes.io/docs/concepts/workloads/pods/disruptions/ ; https://doi.org/10.1016/j.trb.2022.02.002 .

### 2.5 제어 — 확률적 RUL과 MPC

Borsotti, Jiang, Negenborn(2026), Stochastic optimization of predictive maintenance scheduling for offshore wind farms, Ocean Engineering 357, 125424. https://doi.org/10.1016/j.oceaneng.2026.125424 ; https://resolver.tudelft.nl/uuid:f16d5751-6f6a-40fc-94af-ba586bd8c669 . 잔여수명에 대한 확률적 추정을 새 예측자료로 갱신하면서 정비 시각·작업 종류·선박을 다시 결정하는 MPC를 제안했다. 50기 모형 사례의 비용 감소는 제4절에 기록한다. 실제 정책 전환 현장 실증은 not found.

우리의 관측-제어 축을 위한 간략한 확률 상태:

$$
b_{k+1}(s')\propto p(o_{k+1}\mid s',a_k)\sum_s p(s'\mid s,a_k)b_k(s).
$$

$s$는 숨은 건강·열화 상태(범주 또는 물리량 격자), $b$는 상태 확률(합 1), $o$는 센서 관측(각 물리 단위), $a_k$는 정비·대기 등의 행동, $p$는 전이 및 관측 확률이다. 연속형은 적분으로 대체한다. 계측기 교정이 관측모형만 바꾸는 경우와 정비가 실제 상태전이를 바꾸는 경우를 분리해야 한다.

AMS는 확률 상태 및 큐·인력 스냅샷에서 후보를 생성하고 안전조건과 단순 용량 상한으로 후보를 제한한 뒤 상세 모형을 평가한다. 후보 수를 하드코딩하지 않고 불확실성과 계산 예산에 따라 결정한다. 공장 전체에 공통 적용 가능한 MPC 시간범위나 후보 수: not found.

## 3. 통계·ML·경제학 — 개입의 결과가 실제 효과인가

### 3.1 의료 target trial을 이전한 비교시험 명세

Hernán, Wang, Leaf(2022), JAMA, https://doi.org/10.1001/jama.2022.21383 ; Fu(2023), Journal of the American Society of Nephrology 34(8), 1305–1314, https://doi.org/10.1681/ASN.0000000000000152 ; Cashin, Hansford, Hernán 등(2025), JAMA 334(12), 1084–1093, https://doi.org/10.1001/jama.2025.13350 및 BMJ https://doi.org/10.1136/bmj-2025-087179 .

TARGET은 관측 연구를 비교시험처럼 투명하게 기술하는 보고 지침이며 관측자료를 자동으로 무작위 실험으로 만드는 알고리즘이 아니다. 공장 적용 시 아래 사항을 고정한다.

| 명세 | 공장용 제안 |
|---|---|
| 자격 | 두 전략 모두 안전·품질상 허용되고 정비 필요성이 결정 이전에 확인된 라인 시점 |
| 행동 | 현행 정책 A 대 새 정책 B, 둘 다 필수 정비 수행 |
| 시간 원점 | 자격 확인과 정책 배정의 시각; 정비 성공 확인 후로 이동하지 않음 |
| 추적 | 동일 달력기간 및 사전 명시 회복기간. 조기 실패·정비 지연을 누락하지 않음 |
| 결과 | 고정 독립 기준 양품, 인력·장비시간, 종료 큐, 서비스·안전 |
| 효과 | 라인 정책의 평균 효과 및 조건별 양품 손실/정비시간 |
| 배정 | 안전한 경우 라인/공동 자원 풀 단위로 비교 배정. 관측자료만 있으면 식별 가정과 결측 공개 |

건강 악화가 정비 행동을 유발하는 상황에서는 단순히 정비를 받았던 설비와 받지 않았던 설비의 이후 고장률을 비교하는 것이 인과효과가 아닐 수 있다. 미래에 정비받게 된 설비를 사전에 정비군으로 분류하면 시간 원점의 불일치가 생긴다. 의료 비교시험 설계의 관련 근거: https://doi.org/10.1001/jama.2022.21383 ; https://www.bmj.com/content/378/bmj-2022-071108.full ; https://doi.org/10.1136/bmj-2025-087179 .

한 시점의 이진 개입에 대한 역확률 가중 추정 예시:

$$
\hat\tau=\frac1n\sum_{j=1}^n\left[
\frac{A_jG_j}{\hat e(X_j)}
-\frac{(1-A_j)G_j}{1-\hat e(X_j)}
\right].
$$

$A_j=1$은 B, 0은 A, $X_j$는 결정 이전의 공변량(위험, 부하, 교대, 자원), $e(X)=P(A=1\mid X)$는 배정 확률, $G_j$ [개]는 고정 기간의 기준 양품, $n$은 비교 단위 수이다. $\hat\tau$ [개/단위]. 이 식의 인과 해석에는 일관성, 측정된 공변량으로 교란 조정 가능, 양의 배정확률, 적절한 단위에서의 간섭 처리 등이 필요하다. 반복 개입에는 단일 시점의 식 대신 이력 기반 g-methods나 복제·검열·가중 등을 검토한다. 공장의 모든 경우에 성립하는 무교란 가정: not found.

공유 인력·설비·큐 때문에 설비 단위 간 간섭이 발생하는 경우 인력 풀 또는 라인 전체를 정책 단위로 두는 것을 기본 제안으로 한다. 기간 단위 비교에도 초기 WIP, 열화의 이월 및 작업자 학습효과를 확인해야 한다.

### 3.2 오프라인 정책 평가 — 식별 불가능한 경우

Kausik, Lu, Tan, Makar, Wang, Tewari(2024), Offline Policy Evaluation and Optimization Under Confounding, Proceedings of AISTATS, PMLR 238:1459–1467, https://proceedings.mlr.press/v238/kausik24a.html . 미관측 교란의 구조에 따라 일관된 정책 가치 추정이 불가능한 상황을 분석하고 일부 조건에서 하한 추정법을 제시한다. 격자 환경과 모의 패혈증 환경에서 실험한 것으로 제조 정비의 실측 연구는 아니다.

공장 정책의 평가를 다음과 같이 표현할 수 있다.

$$
V(\pi)=E_\pi\left[\sum_{k=0}^{K-1}R_k\right],
\qquad R_k=g_k-c_{\rm eq}h_k.
$$

$g_k$ [양품 개/tick], $h_k$ [machine-h/tick], $c_{\rm eq}$ [양품 개/machine-h]는 별도 정비자원 가중치다. 생산량에 이미 반영된 직접 생산손실을 동일 가중치로 다시 청구하지 않는다. 이 식은 보상 설계의 예시이며 주 평가인 양품 손실/PMh와 구분한다.

과거 기록에서 어떤 위험 상태에서 항상 동일 행동만 선택했다면 다른 행동의 관측 지지집합이 없을 수 있다. 그런 행동의 결과를 정밀하게 학습했다고 주장하지 않고 모델 기반 예측 및 식별된 실제 효과를 분리한다. 보수적 하한 또는 새 실험 필요 여부를 표시한다. 근거: https://proceedings.mlr.press/v238/kausik24a.html .

### 3.3 경제적 예측 손실과 의사결정 후회

Elmachtoub, Grigas(2022, 온라인 2021), Smart “Predict, then Optimize”, Management Science 68(1), 9–26, https://doi.org/10.1287/mnsc.2020.3922 . 예측값의 사용 목적이 최적화 결정일 때 최적화 목적을 고려한 손실을 연구한다.

이전한 평가식:

$$
{\rm regret}(\hat x;\omega)=J(\hat x;\omega)-\min_{x\in\mathcal F}J(x;\omega).
$$

$J$ [원 또는 양품 개]는 미리 정한 손실, $\hat x$는 그때의 예측으로 정한 일정, $\mathcal F$는 동일 안전·자원 조건의 허용 일정 집합이다. 우변의 사후 최적 일정은 평가 전용이며 정책에게 미래 실현을 제공하지 않는다. 동일 시나리오에서 $\hat x\in\mathcal F$라면 regret는 0 이상이다.

고장 예측 AUC나 RUL 오차를 개선했다는 이유만으로 정비 정책을 채택하지 않고 실제 양품 손실, 안전기한·서비스 위반 및 계산시간을 별도 평가한다. 공장 전체에서 결정 중심 예측이 통계 정확도 중심 방법보다 우월하다는 실측 근거: not found.

### 3.4 제품과 계측기 오차를 개입에서 분리

풍력의 SCADA와 접속점의 별도 전력계는 기준 측정을 독립 보존하는 비유로 유용하다. OpenOA는 비가동 손실과 전기 손실을 분리하고, Kelmarsh와 Penmanshiel에는 가능한 기간에 별도 계량기 자료가 제공된다. https://www.nlr.gov/wind/openoa ; https://zenodo.org/records/16807551 ; https://zenodo.org/records/16807304 . 전력계는 반도체 품질 기준기와 동일하지 않으며 발전량 차이에는 계측 위치 및 전달 손실이 포함된다.

검사계획 $q$와 물리 정비 $a$를 별도 개입 축으로 기록한다.

$$
G^*_{a,q}=\sum_{\ell\in\mathcal C(a,q)}Z_\ell^*,\qquad
G^{obs}_{a,q}=\sum_{\ell\in\mathcal C(a,q)}\hat Z_{\ell,q}.
$$

$\mathcal C(a,q)$는 동일 달력기간 안에 완료한 고유 제품 집합, $Z^*$는 고정 기준검사의 판정(0/1), $\hat Z$는 통상 검사 판정(0/1), $G$ [개]이다. 검사계획이 재작업 경로나 처리시간도 바꾸면 완료 집합 자체가 달라진다.

$$
\Delta_{\rm obs}-\Delta_*=
(G^{obs}_B-G^*_B)-(G^{obs}_A-G^*_A).
$$

동일 평가경계에서 관측상 개선과 기준 양품 개선의 차이를 분리하는 항등식이다. 동일 제품의 두 검사 기록이 없으면 직접 측정하지 못할 수 있다. 기준기 불확도, 표본 선택 확률 및 교정 이력도 기록한다. 측정 오류와 결측에 대한 가정을 명시하는 근거: https://doi.org/10.1136/bmj-2025-087179 . 독립 품질 기준을 제공하지 않는 풍력 데이터로 반도체의 검사오류를 검증했다는 주장은 금지한다.

## 4. (c) 공개 수치와 이전 조건

표의 수치는 원문의 단위와 분모를 유지한다. 현장 관측, 모형 가정, 코드 대 코드 비교, 계산 성과를 섞어 평균 내지 않는다.

| 연구/출처 | 보고 수치, 단위 및 분모 | 증거와 전이 조건 |
|---|---|---|
| Ivina, Palmqvist(2023), Railway maintenance windows: Discrepancies between planning and practice in Sweden, Transportation Research Interdisciplinary Perspectives 22:100927 | 정비창 2–6 h, 전체 선로 용량의 10% 예약, 11%가 정비에 사용, 예약 용량의 34% 이용, 정비 작업의 68%가 창 밖에서 수행 | 2019–2020년 스웨덴 남부 한 노선의 관측. 예약과 실제 점유 구분에 직접 근거. 34%의 분모는 예약 용량, 68%의 분모는 전체 trackwork. 공장 양품 손실률로 이전 불가. https://doi.org/10.1016/j.trip.2023.100927 ; https://portal.research.lu.se/en/publications/railway-maintenance-windows-discrepancies-between-planning-and-pr/ |
| Papadopoulos 등(2022), IEEE TSTE | 두 팀×2명; 첫 사례 수리시간 8 h, 둘째 사례 평균 7.5 h·표준편차 3 h의 정규분포 기반 표본; 60일 기간, 이동한 날씨창 30시나리오 | 모형의 입력 및 실측 환경자료 구분. 두 번째 사례의 총비용이 BESN 대비 4.1%, PBOS 대비 5.2% 낮다고 본문 보고. 상대 비용 차이이고 양품/정비시간 아님. 30개 겹치는 날씨창을 독립 공장 표본으로 볼 수 없다. https://par.nsf.gov/servlets/purl/10343448 ; https://doi.org/10.1109/TSTE.2021.3104982 |
| 같은 HOST 연구 | 10·20·30 터빈에서 단일 반복 평균 1.2·2.5·4.6 s, 전체 일정 평균 35.2·130.9·205.2 s | Gurobi 9.1 및 논문의 노트북 조건(Table I). TAKT DES 속도의 근거 아님. 계산 규모별 예산 관리 방식만 이전. https://par.nsf.gov/servlets/purl/10343448 |
| Hammond, Cooperman(2022), Windfarm Operations and Maintenance cost-Benefit Analysis Tool, NREL/TP-5000-83712 | 비교 표 3의 시간 가용성 NOWIcob 93.3%, ECN 94.9%, WOMBAT 96.7%, WOMBAT* 90.5%; 에너지 가용성 각각 92.6%, 94.8%, 96.8%, 90.9% | 코드 대 코드 비교. 두 WOMBAT 경우는 소규모 고장·원격 리셋에서 수리 대기 동안 정상 생산을 허용할지 100% 감축을 적용할지 다르다. 실측 정책 효과 아님. 부분 성능 상태와 가정 민감도에 대한 근거. https://www.nrel.gov/docs/fy23osti/83712.pdf ; https://doi.org/10.2172/1894867 |
| Borsotti 등(2026), Ocean Engineering 357:125424 | 50기 사례에서 동적 예측 기반 일정이 전통 방법 대비 O&M 비용 8.7% 감소했다고 초록 보고 | 확률적 RUL·기상 접근·선박 일정의 계산 사례. O&M 비용 분모이고 공장 양품률 아님. 세부 비용·불확실성 구간·독립 원자료 재현 not found. https://doi.org/10.1016/j.oceaneng.2026.125424 ; https://resolver.tudelft.nl/uuid:f16d5751-6f6a-40fc-94af-ba586bd8c669 |
| ENTSO-E 공식 정의, 2025 갱신 | 발전 설비 계획/실제 비가용 변화의 100 MW 이상, 최소 한 시장시간 단위 등 보고 기준 | 실측 효과가 아니라 자료 공표 임계값이다. 작은 장애가 누락될 수 있다. 원인·가용 MW·시각·갱신의 구조만 이전. https://transparencyplatform.zendesk.com/hc/en-us/articles/16652173943828-Planned-Unavailability-Changes-in-Actual-Availability-of-Generation-Production-Units-15-1-A-15-1-B-15-1-C-15-1-D |
| Cashin 등(2025), TARGET | 21개 항목, 6개 구획 | 연구 보고 지침의 구성, 정비 생산성 효과 크기와 무관. https://doi.org/10.1136/bmj-2025-087179 |

정비창 사용률과 예약 용량의 실제 손실을 같은 숫자로 보지 않는 것이 중요하다. WOMBAT 비교처럼 수리 대기 중 부분 생산을 인정하느냐에 따라 추정 가용성도 달라질 수 있다. HOST 사례에서는 접근·인력·생산과 비용 목적 간의 절충이 존재한다.

산업 공통 양품 손실/정비 machine-h의 수치 범위: **not found**. 반도체 12개 공정의 재진입·배치·여러 레시피·공유 정비 인력을 포함하여 보편적인 순편익 범위: **not found**. 위 수치들을 공장의 기본 파라미터로 사용하지 않는다. 외부 모형 검증용 입력, 감도분석 시나리오 및 출처별 분모의 예시로만 활용한다.

## 5. (d) 공개 검증자료 — 타임스탬프, 생산량, 큐, 기준측정

### 5.1 실제 기록과 모형 데이터

| 자료/버전 | 정비·정지·생산 측정 | 큐·인력·개입의 범위 | 접근 조건 및 한계 |
|---|---|---|---|
| Plumley, Takeuchi(2025), Kelmarsh wind farm data v4, Zenodo https://doi.org/10.5281/zenodo.16807551 ; https://zenodo.org/records/16807551 | 영국 6기, 2016–2024년 10분 간격 SCADA 및 이벤트, 가능한 기간의 변전소/PMU 및 계통 전력계 | 정비 작업자 대기·인시, 제품 큐, 대안 정책 배정 not found | CC BY 4.0, as-is. 전 기간에 모든 신호가 있지는 않다. 저장소 설명·파일·라이선스 확인, 원본 ZIP 미다운로드. 실제 PM/CM 시작·종료 라벨의 완전성 not found. |
| Plumley, Takeuchi(2025), Penmanshiel wind farm data v3, Zenodo https://doi.org/10.5281/zenodo.16807304 ; https://zenodo.org/records/16807304 | 14기, 2016–2024년 10분 SCADA 및 이벤트, 가능한 별도 계측; WT03 없음 | 정비 지시·큐·인시·대안 정책 결과 not found | CC BY 4.0, as-is. 직접 접근 429; 색인 및 앞 버전 https://doi.org/10.5281/zenodo.5946808 확인. 터빈 형식과 기상 차이로 외부 보정 필요. |
| Gück, Roelofs(2025), Wind Turbine SCADA Data For Early Fault Detection v6, https://doi.org/10.5281/zenodo.15846963 ; 논문 https://doi.org/10.3390/data9120138 | 3개 단지 36기, 95개 데이터세트, 누적 89 turbine-years의 SCADA 이상 탐지 자료 | 실제 정비 배정·완료·큐·독립 손실 양품 not found | 공개 저장소 설명, 5.5 GB. 이전 버전 라벨 일부 수정 안내 https://zenodo.org/records/10958775 . v6 라이선스 세부 내용은 확인되지 않아 not found. 진단 라벨 검증에만 활용. |
| ENTSO-E Transparency Platform 15.1 A–D 및 16.1 A | 계획/실제 비가용의 원인·시각·가용 MW, 실제 발전량 항목 | 정비 인력·제품 큐·대안정책 not found | 약관에 따르며 자유 재사용 목록이 있다. CC BY 4.0 적용 목록은 있지만 각 항목·국가의 적용 여부는 이번 조사에서 미확인. 약관 https://transparencyplatform.zendesk.com/hc/en-us/articles/40921911218961-Legal-Terms-and-Conditions ; 정의 https://transparencyplatform.zendesk.com/hc/en-us/articles/16652173943828-Planned-Unavailability-Changes-in-Actual-Availability-of-Generation-Production-Units-15-1-A-15-1-B-15-1-C-15-1-D ; 항목 https://transparencyplatform.zendesk.com/hc/en-us/articles/17260622859412-Transparency-Platform-Help-page |
| John Wilkes/Google ClusterData2019, https://github.com/google/cluster-data/blob/master/ClusterData2019.md | 2019년 5월 8개 Borg 셀의 자원 요청 및 사용, 공동 자원 예약·작업 관계 | 작업 자원 경쟁의 분석 후보. PM/CM 라벨, 정비 인시, 기준품질 not found. 큐 재구성은 스키마 검토 후 가능 | CC BY 4.0. 약 2.4 TiB 압축 규모로 BigQuery에서 제공한다는 설명. 이번 쿼리·접근 비용 확인 미실행. 정비 인과검증 자료 아님. |
| Ivina, Palmqvist(2023), 스웨덴 철도 정비창 | 실제 예약과 정비 작업의 현장 통계 | 개별 기록, 독립 대기열 not found | 발행사에 자료 요청 시 제공이라고 표시. 즉시 다운로드 공개 자료로 분류하지 않음. https://doi.org/10.1016/j.trip.2023.100927 |
| HOST, Papadopoulos 등(2022), https://github.com/petros-pap/HOST | 저자 논문이 계산 재현용 입력·코드를 안내 | 정비 시각과 생산손실의 모형 결과. 공장 양품 실측 아님 | 저장소 페이지 확인, 코드와 데이터의 개별 라이선스 전문은 not found. Gurobi 등 실행 조건 필요. https://par.nsf.gov/servlets/purl/10343448 |
| WOMBAT, Hammond, Cooperman(2022), https://github.com/NLRWindSystems/WOMBAT ; https://doi.org/10.2172/1894867 | SimPy 기반 정비·기상·생산 모형, 가용성과 비용 | 모델 trace를 생성하여 비교 검증 가능. 실측 참값 아님 | 공개 소프트웨어. 개별 버전 라이선스 전문과 전체 예제 실행 결과는 이번 조사에서 not found. 기술보고서의 코드 간 비교 확인. |
| State-Aware Object-Centric Process Mining: Two Synthetic OCEL 2.0 Evaluation Logs(2026), https://zenodo.org/records/22140119 | 색인상 manufacturing-maintenance.ocel.json은 합성 사건 43,458개·객체 3,578개·leading machine 8개 | 공정·정비 객체 및 이벤트 형식 시험 후보. 실제 정비 효과 아님 | 직접 접근 cache miss. 파일·작성자 전체·라이선스·큐 의미 확인 not found. 실측과 혼용 금지. |

이번 탐색에서 실제 타임스탬프 정지 및 생산, 별도 계측에 가까운 자료는 풍력 SCADA/이벤트/계량기이다. 공유 인력과 작업지시, 물류 큐, 독립 기준 양품 및 대안정책 효과까지 결합한 공개 실측 자료는 **not found**. 공개 존재 자체를 부정하는 결론이 아니라 확인한 범위의 증거 부족이다.

### 5.2 공개 풍력자료의 부분 검증 프로토콜(미실행)

Kelmarsh v4를 개발용, Penmanshiel v3를 외부 held-out 후보로 사전 지정한다. 개발자료 내에서 2016–2022년과 2023–2024년을 구분하는 시간적 검증도 가능하지만 결측 및 계측 변경을 먼저 확인한다. 분할은 본 보고서의 제안이며 실제 원천 자료의 기간 및 구성을 확인한 근거는 https://zenodo.org/records/16807551 ; https://zenodo.org/records/16807304 이다.

1. 원본 버전·해시·신호 단위·시간대·이벤트 분류표 고정. 동시에 발생한 여러 원인 및 로그 수정 이력 처리.
2. 사전에 정상으로 분류된 기간에 기상-출력 관계를 보정한다. 저발전 구간이 검증 대상일 때 사후에 임의로 제외하지 않는다.
3. 정상 예상 에너지 $\hat E_0=\sum_k\hat P_{0,k}\Delta t$ [MWh], 실제 독립 계량 에너지 $E_{\rm meter}$ [MWh] 차이를 기록한다. 출력 제한, 전송 손실, 다른 터빈 정지, 기상과 계측 차이를 분리한다. 차이 전부를 정비 탓으로 귀속하지 않는다. OpenOA 참고: https://www.nlr.gov/wind/openoa .
4. 시작·종료와 실제 정비 종류가 식별된 사건만 정비 라벨로 이용한다. 인시가 없으면 MWh/person-h는 NA. 이벤트 정지시간을 실제 작업시간과 같다고 가정하지 않는다.
5. 계량기와 SCADA의 시간정렬 및 계측경계를 확인한다. 비가동 손실 모형과 측정오차의 합을 그대로 정비 효과라 부르지 않는다.
6. 외부 단지에서 실패하면 계측 위치·분포 차이·정비 모형을 각각 재검토한다.

원자료 전체를 이번에 다운로드하거나 계산하지 않았다. 따라서 이 프로토콜의 실측 손실률 및 독립 held-out 결과는 **not found**. 아래 합성 예제와 구별한다.

### 5.3 객체 중심 프로세스 마이닝 — 다중 객체 이벤트 계약

Berti, Koren, Adams, Park 등, OCEL 2.0 Specification, RWTH Aachen University(2023/2024). https://www.ocel-standard.org/ ; https://ocel-standard.org/specification/overview/ . 객체 중심 로그는 한 사건을 여러 객체와 연결하고 객체 간 관계 및 역할 한정자를 표현할 수 있다.

| 제안 객체 | 필수 필드 |
|---|---|
| MaintenanceOrder | 계획 버전, 대상·모드, 예약·승인·대기·착수·종료·적격성 확인, 기한 |
| Crew / Tool / Spare | 숙련, 위치·예약·점유, 이동, 부품 소비 |
| Equipment / Recipe | 상태 이벤트, 부분 능력, 레시피 자격, 교정 |
| Product / Lot / Buffer | 도착·처리·이송·완료, 재고, 계보, 재작업 |
| Inspection / ReferenceMeasurement | 기준·통상 검사, 제품 ID, 교정, 표본 선택 확률, 불확도 |
| Decision / Forecast / Run | 결정 당시 정보, 후보, 선택 정책, 예측 버전, 초기 스냅샷, 난수 식별자, held-out 표시 |

제안 검산식 $Q_{\rm end}=Q_{\rm start}+N_{\rm in}-N_{\rm out}-N_{\rm scrap}$, 모든 항은 동일 제품 단위 [개]. 정비사 점유 사건은 하나의 ID로 관리해 여러 라인에 복제된 집계가 인시로 중복 반영되지 않게 한다. OCEL은 교환 형식 및 추적 방법이지 인과효과를 증명하거나 계측 오차를 자동 보정하는 도구는 아니다.

## 6. (e) 재현 비교 — 병렬 장비, 두 PM, 공유 인력, 정지 시각 예측오차

기존 일반 조사에서는 직렬 2설비와 한 PM의 직접·순손실을 계산했다. 이번 예제는 병렬 대체 설비 두 대와 공통 하류 병목, 두 정비 작업, 한 기술자, 하류 중단 시각 예측의 실패를 비교한다. HOST, 철도의 확률적 일정 및 클라우드 중단 예산의 개념을 이전한 **합성 단위시험**이다. 아래 모든 입력 및 결과는 저자가 만든 모형의 실제 Python 계산이며 외부 실측 결과가 아니다. 원리 근거: https://doi.org/10.1109/TSTE.2021.3104982 ; https://doi.org/10.1016/j.omega.2023.102999 ; https://kubernetes.io/docs/concepts/workloads/pods/disruptions/ .

### 6.1 고정 입력과 정책

틱 1 h, 전체 T=12 h. A/B 병렬 설비의 정상 능력은 각 6개/h, 공통 C의 정상 처리능력 10개/h. 매 틱 상류 무한 큐에 10개 유입, 중간 버퍼 최대 12개, 초기 큐 모두 0. C가 틱 시작의 기존 중간 버퍼를 먼저 소비한 다음 A/B가 잔여 공간을 채운다. 최종 완료 제품은 모두 기준 양품이라고 가정한다. 실제 계측기 오차와 불량은 이 단위시험에 포함하지 않았다.

A와 B의 비선점 PM은 각각 2 h이며 공유 기술자 1명 때문에 겹칠 수 없다. 외부 예약 틱에는 정비 불가. 사전 승인 착수 가능 범위 A는 1–5, B는 1–7. 숨은 합성 고장 시각은 A가 t=7,8,9, B가 t=9,10,11이다(각 3 h). 해당 PM이 고장 시작 전 완료되면 완전히 예방한다는 가정을 둔다. 후보 정책은 실제 고장시각을 읽지 않고 사전 승인 범위와 예상 하류 용량만 사용한다. 실제 PM 성공확률이나 이 기한의 현장 근거는 not found. CM 인력 대기와 재가동은 이 작은 시험에서 명시하지 않았다.

| 정책 | 정의 |
|---|---|
| I, 이상 참조 | 대상 A/B 고장과 PM을 제거, 외생 C 정지는 유지 |
| N, PM 없음 | A/B의 숨은 고장 발생; 진단용 |
| A, 기준 | 승인 가능한 조합 중 (A 착수, B 착수)의 사전식 최소 |
| B, 예측 기회 | 예상 C 정지에서 최종 양품 최대; 동률이면 착수 시각 합 최소 및 사전식 최소 |
| R, 강건 후보 | 두 사전 시나리오에서 최악의 양품 최대, 동률이면 양품 합 최대·착수 합 최소·사전식 최소 |

개발 케이스의 C 정지는 t=3,4이고 예측과 일치한다. R의 두 사전 시나리오는 (3,4), (2,3). held-out의 실제 C 정지는 t=1,2로 이동하지만 당시 예측은 여전히 (3,4)이고 R의 시나리오도 고정한다. 후반 중단 스트레스는 실제 t=8,9, 기술자 예약 스트레스는 t=3 사전 예약. 합성 held-out은 독립 실측 사례가 아니라 저자가 설계한 반례 시험이다.

### 6.2 재현 코드(Python 3, 외부 의존성 없음)

~~~python
from itertools import product

T = 12
arr = [10] * T

def capacity(stops):
    return [0 if t in stops else 10 for t in range(T)]

def sim(arr, cap, busy, starts, fails=True, q=0, w=0):
    G = F = H = 0
    trace = []
    for t in range(T):
        q += arr[t]
        pm = [s is not None and s <= t < s+2 for s in starts]
        f = [fails and a <= t < b and (s is None or s+2 > a)
             for s, (a,b) in zip(starts, [(7,10), (9,12)])]
        assert sum(pm) <= 1
        assert not (t in busy and any(pm))
        y = min(w, cap[t])
        w -= y
        x = min(q, 12-w,
                6*sum(not p and not z for p,z in zip(pm,f)))
        q -= x
        w += x
        G += y
        F += sum(f)
        H += sum(pm)
        assert 0 <= w <= 12 and q >= 0
        assert G+q+w == sum(arr[:t+1])
        trace.append((t,q,w,y,x,sum(pm),sum(f)))
    return G,q,w,H,F,trace

def schedules(busy):
    return [(a,b) for a,b in product(range(1,6),range(1,8))
            if abs(a-b)>=2
            and not any(t in busy for s in (a,b)
                        for t in (s,s+1))]

forecast = capacity((3,4))
altern = capacity((2,3))

def choose(busy, mode):
    S = schedules(busy)
    if not S:
        raise ValueError("no feasible schedule")
    def g(s,c):
        return sim(arr,c,busy,s,False)[0]
    if mode == "A":
        return min(S)
    if mode == "B":
        return min(S,key=lambda s:(-g(s,forecast),sum(s),s))
    return min(S,key=lambda s:(
        -min(g(s,forecast),g(s,altern)),
        -g(s,forecast)-g(s,altern),sum(s),s))

cases = [
    ("development", (3,4), set()),
    ("heldout", (1,2), set()),
    ("late_stress", (8,9), set()),
    ("crew_stress", (3,4), {3}),
]
expected = {
    "development": (90,70,86,88,86),
    "heldout": (90,70,84,80,84),
    "late_stress": (90,88,74,74,74),
    "crew_stress": (90,70,84,84,84),
}
for name, stops, busy in cases:
    c = capacity(stops)
    ref = sim(arr,c,busy,(None,None),False)
    none = sim(arr,c,busy,(None,None))
    values = [ref[0],none[0]]
    print(name,"ideal",ref[:5],"none",none[:5])
    for mode in ("A","B","R"):
        s = choose(busy,mode)
        G,q,w,H,F,trace = sim(arr,c,busy,s)
        values.append(G)
        assert H==4 and F==0
        gross = (ref[0]-G)/H
        net = (none[0]-G)/H
        print(mode,s,G,q,w,H,F,gross,net)
        print("t,q,w,y,x,pm,failure",trace)
    assert tuple(values)==expected[name]
~~~

trace는 시각, 상류 큐, 중간 큐, 최종 양품, 병렬 처리량, PM 장비 수, 고장 장비 수를 저장한다. H는 합산 machine-h이고 이 예제에서 1명 상시 배정 가정 때문에 person-h도 같다. F는 대상 A/B 고장 machine-h이며 외생 C 정지는 별도다.

### 6.3 실행 결과

직접손실률 $\ell_{\rm direct}=(G_I-G_a)/H_a$, 순손실률 $\ell_{\rm net}=(G_N-G_a)/H_a$ [개/PM machine-h]. 이 예제에서는 PM이 대상 고장을 완전히 예방하므로 I 기준의 직접손실 해석이 가능하다. 불완전 정비에서는 기존 보고서의 네 갈래 반사실을 적용해야 한다.

| 사례 | 정책 | PM 시작(A,B), h | G, 개 | 종료 상류/중간 큐, 개 | PM machine-h | 대상 고장 machine-h | 직접 손실 개/PMh | 순손실 개/PMh |
|---|---|---|---:|---|---:|---:|---:|---:|
| 개발 | I | — | 90 | 18/12 | 0 | 0 | NA | NA |
| 개발 | N | — | 70 | 44/6 | 0 | 6 | NA | NA |
| 개발 | A | (1,3) | 86 | 22/12 | 4 | 0 | 1 | -4 |
| 개발 | B | (2,4) | 88 | 20/12 | 4 | 0 | 0.5 | -4.5 |
| 개발 | R | (1,3) | 86 | 22/12 | 4 | 0 | 1 | -4 |
| held-out | I | — | 90 | 18/12 | 0 | 0 | NA | NA |
| held-out | N | — | 70 | 44/6 | 0 | 6 | NA | NA |
| held-out | A | (1,3) | 84 | 24/12 | 4 | 0 | 1.5 | -3.5 |
| held-out | B | (2,4) | 80 | 28/12 | 4 | 0 | 2.5 | -2.5 |
| held-out | R | (1,3) | 84 | 24/12 | 4 | 0 | 1.5 | -3.5 |
| 후반 정지 | I | — | 90 | 18/12 | 0 | 0 | NA | NA |
| 후반 정지 | N | — | 88 | 26/6 | 0 | 6 | NA | NA |
| 후반 정지 | A/B/R | (1,3)/(2,4)/(1,3) | 74 | 34/12 | 4 | 0 | 4 | +3.5 |
| 인력 예약 | I | — | 90 | 18/12 | 0 | 0 | NA | NA |
| 인력 예약 | N | — | 70 | 44/6 | 0 | 6 | NA | NA |
| 인력 예약 | A/B/R | 모두 (1,4) | 84 | 24/12 | 4 | 0 | 1.5 | -3.5 |

출처: 바로 위 합성 입력과 Python 계산. 모든 정책의 동일 12 h 및 동일 제품 단위. 분모가 0이면 NA.

개발에서 B는 A보다 2개 증가, 직접손실률 1→0.5개/PMh. held-out에서 B는 A보다 4개 감소, 직접손실률 1.5→2.5개/PMh. R은 held-out에서 기준과 동률이며 개발에서 B보다 2개 적다. 강건 정책의 대가와 예측 오류의 중요성을 보여 주지만 강건 정책의 보편 우월성 증명은 아니다. 비교 정책의 PM 시간은 동일 4 h이므로 증분 PM 시간당 효과는 정의되지 않는다.

후반 정지 사례가 핵심이다. A/B 고장 정지시간이 6→0 machine-h로 줄었어도 최종 양품은 N의 88개에서 PM의 74개로 줄어 순손실이 +3.5개/PMh이다. C의 후반 외생 정지가 예방한 A/B 고장의 출구 손실을 상당 부분 이미 가린 탓이다. 인력 예약 스트레스에서는 가능한 일정이 줄고 정책의 차이가 사라진다.

각 실행에서 수량 보존 G+Q+W=120이 성립한다. 종료 WIP가 달라 장기 경제효과의 확정은 불가하다. 동일 달력기간 결과와 종료 재고 및 연장 회복 후 결과를 별도 보고해야 한다. 이 예제는 반례 및 코드 검증용이고 실제 공장 품질·확률적 수명·재진입·CM 인력의 타당화가 아니다.

### 6.4 실측 검증 및 기각 기준

실측 공개자료에서 위 공장모형의 정책 효과를 직접 검증한 결과: not found. 다음 계약을 제안한다.

- 학습/개발과 다른 라인·시간·부하·교대의 held-out을 봉인한다. 실제 평가의 기준은 현재 운영 정책으로 확정한다. 후보와 기한은 사전에 정의하며 필수 정비를 현실에서 생략하지 않는다.
- 짝 시드에서 같은 초기상태·외생 환경을 공유한다. 정책이 고장위험을 바꾸면 실제 고장시각 자체를 강제로 일치시키지 않는다. 예측오차·인력 포화·부분 성능·하류 동시정지를 감도 층으로 둔다.
- 짝 s의 $d_s=G_{B,s}-G_{A,s}$ [개], $h_s=H_{B,s}-H_{A,s}$ [machine-h], $\bar d=\sum_s d_s/n$ [개/짝]. 기준 대비 PM 노출당 손실을 $\sum_s(G_{A,s}-G_{B,s})/\sum_s H_{B,s}$로 표시하되 증분 분모 $\sum_s h_s$를 쓰는 지표와 혼동하지 않는다. 분모 0은 NA. 불확도는 짝 단위 재표본화 및 절대 G,H를 함께 보고한다.
- 기준 양품, 통상 검사, 정비 계획/실행, 인력, 생산 큐를 연결하고 target trial의 자격·결정·추적·결과 항목과 대응시킨다. 시뮬레이터 내부 참 원인을 정책에 주입하지 않는다.

| 반증 및 실패 조건 | 판단 |
|---|---|
| held-out에서 후보 기준양품이 기준 정책보다 낮고 사전 허용한계를 벗어남 | 생산 개선 가설 기각; 위 합성 B의 반례 확인 |
| 고장시간은 줄었지만 최종 양품 또는 회복·서비스가 나쁨 | 물리 정상복구만 인정, 경제성 채택 보류 |
| 동시에 정비 가능한 인력을 초과하거나 큐 보존 위반 | 실행 무효 |
| 통상 검사 결과만 좋아지고 독립 기준 결과 개선 없음 | 제품 개선 가설 기각, 계측효과로 분리 |
| 미관측 교란, 지지집합 부재, 사후 미래정보 사용 | 실제 인과효과 및 정책 평가 미확인 또는 무효 |
| 사전 지정한 개선 경계를 held-out 불확도 구간이 통과하고 안전·납기·품질·종료 WIP 조건 충족 | 해당 조건에서만 채택, 추가 전이 검증 필요 |

공장 공통 채택 마진, 충분한 표본 수, 허용오차: not found. 사전 계약에서 목적과 독립 계측 불확도를 반영한다. 실험 설계 및 식별한계 참고: https://doi.org/10.1136/bmj-2025-087179 ; https://proceedings.mlr.press/v238/kausik24a.html .

## 7. 2021–2026년 동향 종합과 적용 범위

| 시기 | 확인한 발전 | 우리 적용 |
|---|---|---|
| 2021–2022 | 철도 용량 제약 MILP, 풍력의 생산·접근·출동 공동 최적화, PDB stable, 결정 중심 예측 | 공동 제약, 최소서비스와 최종 목적에 맞춘 후보 평가. https://doi.org/10.1016/j.trc.2021.103108 ; https://doi.org/10.1109/TSTE.2021.3104982 ; https://kubernetes.io/docs/concepts/workloads/pods/disruptions/ ; https://doi.org/10.1287/mnsc.2020.3922 |
| 2022–2023 | WOMBAT 정비 DES의 공개 비교, OpenOA의 데이터 품질·시간별 생산 분석 개선, 철도 예약-실행 차이 관측, OCEL 2.0 | 코드 비교 시험과 별도 실측 검증, 다중 객체 원장, 예약과 실제 분리. https://doi.org/10.2172/1894867 ; https://www.nlr.gov/wind/openoa ; https://doi.org/10.1016/j.trip.2023.100927 ; https://www.ocel-standard.org/ |
| 2024 | 철도 정비 불확실성의 2단계 계획, 오프라인 정책 평가의 교란·식별 한계 | 시나리오 및 보수적 판단, 지지집합 없는 효과 보류. https://doi.org/10.1016/j.omega.2023.102999 ; https://proceedings.mlr.press/v238/kausik24a.html |
| 2025 | TARGET 지침, 풍력 SCADA 및 별도 계량기의 공개 데이터 갱신 | 비교시험 및 독립 측정의 데이터 계약, 외부 자료의 부분 검증. https://doi.org/10.1136/bmj-2025-087179 ; https://zenodo.org/records/16807551 ; https://zenodo.org/records/16807304 |
| 2026 | 확률적 RUL 기반 풍력 MPC, 철도 불확실 중단기간의 분포강건 재계획 | 조건부 연구: 예측 재계획 및 강건성의 대가를 held-out으로 평가. https://doi.org/10.1016/j.oceaneng.2026.125424 ; https://doi.org/10.1016/j.trc.2026.105781 |

종합 판정: 산업의 차이에도 불구하고 생산 또는 서비스의 손실을 상태시간과 분리하는 원리, 자원 및 안전제약, 사전 명세·독립 관측·held-out의 검증 방법은 이전할 수 있다. 각 산업의 손실 계수·가격·정비 기간·최적 정책·신뢰성 분포는 이전할 수 없다. 높은 예측 정확도 또는 낮은 유지보수 비용이 곧 독립 양품 증가라는 등식의 실측 근거: not found. 이 보고서가 선택한 합성 모형·기한·시나리오·기준은 명시적 설계 선택이며 실제 공장의 안전·품질 기준과 비용 승인이 추가로 필요하다.

## 8. 최종 표 — 이 시각이 우리 사례에 바꾸는 것 → 출처

| 변경 사항 | 채택 판단 | 출처 URL |
|---|---|---|
| 시간 가용성 외에 서비스/양품의 시간별 기회비용 별도 계산 | 정의 원리 채택, 현장 계수 보정 | https://webstore.iec.ch/en/publication/62548 ; https://www.nlr.gov/wind/openoa |
| 정비 기회를 생산·접근·출동으로 분리하여 생산·정비 일정 공동 평가 | 후보 생성과 비용 평가에 채택 | https://doi.org/10.1109/TSTE.2021.3104982 ; https://doi.org/10.1016/j.trb.2022.02.002 |
| 예약·실행·공표·수정 시점 별도 기록 | 계측 및 데이터 계약 채택 | https://doi.org/10.1016/j.trip.2023.100927 ; https://transparencyplatform.zendesk.com/hc/en-us/articles/16652173943828-Planned-Unavailability-Changes-in-Actual-Availability-of-Generation-Production-Units-15-1-A-15-1-B-15-1-C-15-1-D |
| 공유 인력 및 현재 장애까지 반영한 최소서비스·동시 중단 예산 | 제약식 채택, 클라우드 복제본 가정 제외 | https://kubernetes.io/docs/concepts/workloads/pods/disruptions/ ; https://doi.org/10.1016/j.omega.2023.102999 |
| 예측 오차 및 RUL 불확실성에 따른 재계획과 강건 후보 | 조건부, 합성 held-out에서 예측형 반례 확인 | https://doi.org/10.1016/j.oceaneng.2026.125424 ; https://doi.org/10.1016/j.trc.2026.105781 |
| 결정 regret·양품 손실·정비시간으로 후보 평가, 관측 지지집합 없는 행동은 보류 | 조건부, 실제 인과효과 미검증 | https://doi.org/10.1287/mnsc.2020.3922 ; https://proceedings.mlr.press/v238/kausik24a.html |
| target trial의 자격·비교 행동·시각·추적·독립 결과 및 식별 가정 명시 | 실험 계약 채택 | https://doi.org/10.1001/jama.2022.21383 ; https://doi.org/10.1136/bmj-2025-087179 |
| 실제 정비·생산 및 별도 기준측정 연결, 외부 held-out | 부분 검증 후보, 완전 공장 결합자료 not found | https://zenodo.org/records/16807551 ; https://zenodo.org/records/16807304 |
| 다중 객체 이벤트 원장으로 설비·작지·큐·인력·계측기 연결 | 계측 계약 채택, 인과 식별 별도 | https://www.ocel-standard.org/ |
| 코드 검증과 실측 타당화를 분리, 양품/PMh·절대 G,H·종료 큐를 함께 보고 | 합성 계산 완료, 실측 정책효과 not found | https://doi.org/10.2172/1894867 ; https://doi.org/10.1136/bmj-2025-087179 |
