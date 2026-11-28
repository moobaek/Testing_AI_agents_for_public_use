---
id: X001-webgpt
question_id: X001
domain: dispatch-loading
source: webgpt
title: 다단계 코플로 배차
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #1 — 다음 키트 하나가 아니라 선행 생산과 후속 배송 전체의 완료 장벽을 배차 우선순위로 삼을 가치가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X001 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X001 연구 보고서 — 의존 코플로를 이용한 상류·조립 5종 완성 배치 운송 순서

조사일: 2026-11-28. 방법: 일반 채팅에서 직접 웹 검색, 논문 저자·학술기관·출판사 자료 및 공개 저장소 조사, 내부 연구 대기열 열람, 합성 사례 열거 실행. Deep Research 미사용. 이 문서는 새 정책을 채택하는 의사결정이 아니라 반증 가능한 연구 설계와 확인된 근거의 기록이다.

## 0. 결론과 판정

**조건부 유망. 채택 보류.** 코플로(coflow)의 핵심은 트럭 한 대 또는 부품 한 종류의 빠른 도착 자체가 아니라, 동일한 생산 작업에 필요한 모든 입력의 준비가 끝나는 시각을 최적화하는 것이다. 의존 코플로는 여기에 상류 원료 도착 → 상류 생산 → 후속 배송 → 조립의 선후행을 명시한다. 데이터센터 연구에서는 개별 흐름 또는 개별 코플로만 빠르게 끝내는 정책이 전체 작업의 완료시간을 악화시킬 수 있음이 제시되어 있다. 근거: Chowdhury & Stoica (2012), ACM HotNets XI, https://doi.org/10.1145/2390231.2390237 ; Tian et al. (2018), IEEE INFOCOM, https://dawww.nju.edu.cn/__local/A/CE/CE/2C1F221E0869EA9B788E85C2BBE_96336194_571FA.pdf?e=.pdf .

TAKT에 대한 직접 증거는 다르다. 기존 Leipzig kit score는 다섯 입력의 동시 준비 문제를 일부 완화했지만 상류 하차가 감소했고, 후속 도착을 확정하지 못하면 상류 가치 계산이 대부분 실패했다. 이때 필요한 것은 미래를 실제로 아는 예측기가 아니라 현재 공개된 작지·가용 재고·이미 확정된 운송을 근거로 만든 조건부 DAG와, 실현 가능한 투어의 순서 비교다. 근거(내부 잠정 측정): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

| 질문 | 판정 |
|---|---|
| 완전한 5종 투입을 하나의 코플로로 표현할 수 있는가? | 가능. 단, 재고·수량 예약·생산 가능 시각을 반영한 논리적 묶음이어야 한다. |
| DAG 순위가 항상 기존 kit score보다 우수한가? | 아니다. 아래 합성 반례에서 단순 임계경로 우선은 총 완료시간을 늘린다. |
| Parrot를 그대로 이식할 수 있는가? | 아니다. 반복적인 순차 코플로와 분할 가능한 네트워크 용량의 전제가 다르다. PAS 개념만 별도 팔로 시험한다. |
| 29대 Leipzig 실측 개선이 검증됐는가? | not found — 신규 DAG 정책과 동일 시드의 실행 결과를 얻지 못했다. |
| 부분 완료를 인정해 정시율을 올릴 것인가? | 금지. POCO는 누락 허용 작업을 위한 연구이며, 모든 입력이 필수인 현재 BOM·수요를 바꾸어서는 안 된다. |

**추천 순서:** (1) 수량 배분 기반 DAG 및 계측, (2) 기존 후보 생성기 위에서 CP/가중 작업잔량/LAS를 각각 별도 팔로 비교, (3) 제한된 두 투어 비교로 실제 합성 반례 검증, (4) 기존 15개 시드의 Leipzig 재생, (5) 새 시드로 판정 계약 검증. 기존 장부·트럭 수·법규 검사·외생 수요·복귀 설정을 고정한다. 이는 문헌을 응용한 제안이며 실측 성능의 약속이 아니다.

### 증거 구분

- [확립] 논문에서 정의·증명한 결과. 정리의 적용 조건을 함께 적는다.
- [보고] 논문 저자가 특정 실험에서 보고한 수치. 독립 재현이나 물류 일반화를 뜻하지 않는다.
- [실무] 공식 도구·법령 또는 프로젝트에서 이미 사용하는 운영 제약.
- [내부] 제공된 프로젝트 문서와 저장소에 기록된 자체 결과; 원시 로그 독립 검수와 다르다.
- [제안/가정] 본 보고서의 새 모델, 파라미터, 합성 입력, 실험 계획. 수치의 출처는 해당 정의 또는 실행 결과다.
- [미확인] not found. 검색 실패, 접근 제한, 실험 미실행을 구분한다.

## 1. 출발점과 적용 범위

### 1.1 내부 시스템에서 보존해야 할 것

[내부] EU-LEIPZIG는 24,780틱(틱당 30초, 8.60417일), 조립 A·B, 부품 공장 C·D·E·F, 허브 및 공급사로 구성된다. 조립에 필요한 다섯 품목은 배터리(C), 콕핏(D), 외장 성형품(F), 차체 원재료, 샤프트 원재료다. 각 품목 수량은 실제 BOM·작지에서 읽어야 하며 이 보고서가 가정하는 1개씩은 합성 사례에만 해당한다. 29대 복귀 설정 및 다중 정차 투어가 기존 실험 조건이다. 내부 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

[내부] 같은 시드의 이전 실험에서 다음 배치 kit score(모드 1)는 후보 비교의 84%에 점수를 계산했고, 평균 221회 중 약 60회 선택을 바꿨다. 그러나 상류의 값은 0이었다. 모드 2는 상류 후속 생산·운송의 값을 계산하려 했으나 후속 트럭/도크 시각을 모르는 문제로 213회 중 212회 기존 순서로 폴백했다. 따라서 DAG는 미래 배송을 확정된 것으로 가장하지 않으면서 그 후속 작업의 필요성만 표현해야 한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

| 내부 기준·관측 (15짝, 잠정) | 값 |
|---|---:|
| 조립 재료 부족 정지 틱, mode 1 - 기존 | -501, 95% bootstrap CI [-1,653, +520]; 기준 36,526 |
| B의 최대 부족 품목 점유율 | 83.1% → 48.0% |
| 조립 산출량 | +11.9개 [6.9, 16.8] |
| 닫힌 작지 | +4.6 [2.9, 6.3] |
| 정시율 | +0.95%p [-0.26, 2.00] |
| 상류 하차 | 163.5 → 108.3 (-34%) |
| 조립 하차 | +28.8 |
| 트럭 가용 0대 틱 비율 | 90.35% → 90.38% |
| 새로 막힌 작지가 있는 시드 | 6/15 |
| 지평까지 미결 지각을 계산한 별도 장부 차이 | -650,449 [-942,558, -337,913] |
| 기존 닫힐 때만 지각 부과 장부 차이 | +142,831, 방향 불확실 |

표 전체 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md . 이 수치는 DAG의 측정이 아니다. 동일한 데이터를 DAG 실적으로 재사용하면 안 된다.

[내부] 복귀 선택 실험(29대, 시드 9256–9270)은 빈 복귀 점유가 24.56%에서 거의 0으로 줄어도 가용 트럭 0대 비율이 90.35%에서 90.16%로만 변했고 도크 대기는 늘었음을 보고한다. 정시율 +3.06%p, 총비용 +3.27%의 구간은 [-2.31%, +8.82%]다. 기본 복귀 설정은 유지된 상태다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md . 해석: 단순 트럭 처리량 또는 특정 부품의 부족 비중만 개선하는 것은 충분하지 않다는 프로젝트 내부의 경고 신호다.

### 1.2 데이터센터에서 가져올 것과 버릴 것

[확립] 원래 코플로는 계산 단계 간 논리적으로 관련된 데이터 전송의 집합이다. 네트워크는 개별 플로의 지연뿐 아니라 묶음의 완료를 고려하도록 설계할 수 있다. 출처: Mosharaf Chowdhury, Ion Stoica, 2012, ACM HotNets XI, pp.31–36, https://amplab.cs.berkeley.edu/publication/coflow-a-networking-abstraction-for-cluster-applications/ ; 기술보고서 https://www2.eecs.berkeley.edu/Pubs/TechRpts/2012/EECS-2012-184.html .

| 네트워크 개념 | 물류 대응(제안) | 이식할 수 없는 전제 |
|---|---|---|
| flow | 품목·출발지·도착지·수량이 지정된 배송 요구 | byte를 임의로 나누듯 팔레트·실차·운송 계약을 분할하지 못함 |
| coflow | 하나의 생산 배치 착수에 필요한 입력 배송의 묶음 | 모든 배송이 반드시 동시에 출발할 필요는 없음 |
| job DAG | 현재 공개된 작지의 상류·조립 의존망 | 미래 수요와 미래 생산물은 아직 확정된 주문이 아님 |
| port capacity | 도크·상하차·출발/도착 처리능력 | 트랙터와 트레일러는 위치·운전자·결합 상태가 필요 |
| byte service | 차량 점유 틱·완료 수량 | 거리·휴식·빈 복귀가 자원을 소비하므로 톤 또는 수량만으로 비교 불가 |
| bandwidth allocation | 합법·실현 가능한 투어의 정수 선택 | 트럭 한 대를 동시에 여러 투어에 비율 배분하는 것은 불가 |
| packet preemption | 투어 사이의 재순위화 | 출발한 투어를 중간 취소·분할하는 것은 별도 운용 규칙이 없는 한 불가 |

근거와 한계: https://amplab.cs.berkeley.edu/publication/efficient-coflow-scheduling-with-varys/ ; https://par.nsf.gov/servlets/purl/10299242 ; 물리 경로와 적재 제약의 별개 존재: Männel & Bortfeldt (2018), European Journal of Operational Research 264(1), 119–137, https://doi.org/10.1016/j.ejor.2017.05.034 .

## 2. 코플로와 의존 DAG의 명시적 정의

아래 수식은 문헌의 추상화를 TAKT에 맞추어 작성한 제안이다. 재고 흐름과 우선순위는 실제 엔진과 독립된 읽기 전용 모델로 시작한다.

### 2.1 관측 가능한 정보 집합

시각 t(틱)에서 정책에 제공하는 정보:

$$
\mathcal F_t=\{j:r_j\le t,\ I_{pi}(t),\ R_{pi}(t),\ \mathcal A_t^{commit},\ \text{현재 차량/도크/설비 상태},\ \text{공개 BOM·공정시간·법규}\}.
$$

- j: 작지 ID; r_j, d_j: 공개·납기 틱; Q_j: 작지 생산 수량[개].
- p: 공장/재고 위치; i: 품목; I_pi: 실재고[해당 품목 단위]; R_pi: 다른 공개 작업에 이미 귀속되거나 선점된 수량[같은 단위].
- A_commit: 이미 출발·확정한 투어에서 수량과 하차 시각 또는 관측 ETA를 가진 입고. ETA는 확정된 실적과 다르므로 변동 시 재계산한다.
- 생산 중 WIP는 현재 알려진 상태와 남은 공정시간에 따라 조건부로 표시한다. 완료되지 않은 미래 제품을 가용 재고로 세지 않는다.

미래 난수, 미공개 작지, 후보를 실행한 뒤 실제로 발생할 트럭 배차·도크 슬롯, 미래를 포함한 전 로그 조회를 금지한다. 정책의 모든 입력은 시각 t의 상태 또는 시각 t 이전 관측으로 재현되어야 한다. 온라인 공개만 사용하는 취지는 Li et al. (2022) Parrot §4.1과 유사하나, TAKT의 상태·예약 규칙은 새 제안이다. https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf .

### 2.2 수량과 코플로의 구성

j의 b번째 배치가 요구하는 5개 입력 집합 K_jb, BOM 소요량 a_jbi [품목단위/배치], 목적지 p(j)를 정의한다. 배치 수량이 q_jb[개]이고 BOM이 개당 소요량 b_ji라면 a_jbi=b_ji q_jb이다. 한 작지가 여러 배치면 각각의 착수 배리어를 만들고 최종 작지 완료와 분리한다.

시각 s≥t의 조건부 가용량:

$$
A_{pi}(s|t)=I_{pi}(t)-R_{pi}(t)+\sum_{h\in\mathcal A_t^{commit}:p_h=p,i_h=i} q_h\mathbf{1}[\hat a_h\le s]-\widehat D_{pi}(t,s).
$$

q_h는 수량, a_hat_h는 관측 입고 예정 틱, D_hat은 t 이후 s까지 이미 공개된 소비의 보수적 배분량이다. 예약 R과 D_hat에 동일 소비를 중복 차감하지 않는다. 당장 필요한 순부족량:

$$
g_{jbi}(t)=[a_{jbi}-A_{p(j)i}(t|t)]_+,\qquad [x]_+=\max(0,x).
$$

코플로 c_jb는 다섯 품목의 필요량을 충족시키는 배송 요구의 논리적 집합이다. 재고 충족 품목은 운송량 0인 완료된 입력, 이미 확정된 입고는 committed, 아직 출발하지 않았지만 현 재고로 공급 가능한 것은 released-ready, 상류 생산을 기다리는 것은 blocked로 표시한다. 따라서 '5종 코플로'는 5대 트럭 또는 정확히 5개 물리 배송을 뜻하지 않는다. 다중 팔레트, 다중 투어, 여러 품목 혼적을 허용하되 기존 엔진의 허용 범위 내에서만 한다.

물량 배분 x_h,jbi≥0은 실제 h의 수량 중 각 배치에 귀속된 수량이다. 다음 보존조건을 만족시킨다.

$$
\sum_{j,b,i}x_{h,jbi}\le q_h,\quad \sum_h x_{h,jbi}+x^{stock}_{jbi}\ge a_{jbi}
$$

두 번째 식은 배치의 준비 판정에 쓰이며, 준비 전에는 미충족일 수 있다. 같은 재고에서 할당한 stock의 합은 가용 재고를 넘지 않는다. 공장별·품목별 stock 단위가 다른 경우 품목마다 식을 적용한다. 중복 수요 집계를 피하기 위해 기존 작지 소비 순서를 우선하고, 새 정책이 소비 순서까지 바꾸지 않는다. 공장 재고가 단일 숫자이고 입고 후 로트 식별이 사라진다는 내부 제약 때문에 이 연결은 물리 로트 추적이 아니라 수량 배분이다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 2.3 완료 배리어와 DAG

배치별 품목 충족 시각 T_jbi = inf{s≥r_j: 배분된 실입고와 실재고가 a_jbi 이상이며 아직 소비되지 않음}. 충족 불가능하면 +∞. 재고는 다른 작업이 소비할 수 있으므로 실제 착수 시점의 재검사가 필수이며, 예측에서 단조성을 쓰려면 이 배치에 배분한 수량을 논리적으로 보유해야 한다.

$$
C^{mat}_{jb}=\max_{i\in K_{jb}} T_{jbi},
\qquad S_{jb}=\inf\{s\ge r_j: \forall i,\ I^{available}_{pi}(s)\ge a_{jbi},\ \text{설비 가용}\}.
$$

물질이 배분·보유된 경우 S_jb=max(C_mat_jb, 설비 가용 틱, r_j)로 단순화할 수 있다. 생산시간 P_jb[틱] 동안 실제 공정이 진행된 후 C_jb=S_jb+P_jb(중단 없는 경우)이며, 최종 작지 C_j는 해당 작지의 모든 요구 배치/실제 종료 이벤트가 완료된 시각이다. 배송 도착을 작지 종료와 혼동하지 않는다.

예시 DAG:

~~~text
배터리 원료 배송 → C의 원료 준비 → C 생산 → 배터리 배송 ─┐
콕핏 원료 배송   → D의 원료 준비 → D 생산 → 콕핏 배송 ──┤
외장 원료 배송   → F의 원료 준비 → F 생산 → 외장 배송 ──┼→ 5종 AND → 조립 → 작지 종료
차체 원재료 배송 ──────────────────────────────────────┤
샤프트 원재료 배송 ────────────────────────────────────┘
~~~

[확립] Shafiee & Ghaderi는 Starts-After(선행 완료 후 후행 착수)와 Finishes-Before(후행의 종료만 제한, 파이프라인 허용)를 구분하고 주로 전자를 분석한다. TAKT에서는 해당 생산 배치의 원료 준비에 전자를 쓰되, 여러 배치 간 부분 생산·배송이 엔진에서 실제 허용되는 경우에는 배치 DAG를 더 작게 나눈다. 생산 전체를 한꺼번에 묶어 필요 없는 전역 배리어를 만들어서는 안 된다. 출처: Mehrnoosh Shafiee, Javad Ghaderi, 2022, IEEE/ACM Transactions on Networking 30(1), 450–463, https://doi.org/10.1109/TNET.2021.3116133 ; https://par.nsf.gov/servlets/purl/10299242 .

상류에서 공급하는 동일 품목이 조립 A·B에 동시에 필요하면 동일 배송을 두 배로 세지 않는다. 공통 조상 노드는 물량으로 배분하고, 공동 소비 요구가 있더라도 실제 출하 가능한 수량까지만 인정한다. 환적·회송 때문에 공장 수준의 그래프에 순환이 있어도, 작업 인스턴스와 생산/배송 이벤트를 시간 순서로 펼쳐 DAG를 구성한다. 순환 탐지 시 해당 DAG는 점수 대신 기존 폴백 및 오류 계측을 사용한다.

### 2.4 잔여 트럭시간: 한 값으로 축약하기 전에 자원별 분리

현재 가능한 투어 b의 잔여 점유시간 h_b [truck-tick]:

$$
h_b=h^{empty}_b+h^{loaded}_b+h^{load}_b+h^{unload}_b+h^{queue}_b+h^{rest}_b+h^{return}_b.
$$

각 항은 상호 배타적인 차량 점유 상태를 사용한다. 동일 휴게와 대기를 두 항으로 중복 합산하지 않는다. h_return은 기존 판 설정을 따르며 임의로 없애지 않는다. 드라이버, 트랙터, 트레일러 점유가 다르면 별도 h_b^driver, h_b^tractor, h_b^trailer와 dock-tick을 기록한다. 트레일러가 상하차 중에 트랙터가 자유로워지는 drop-and-hook은 현재 엔진이 지원하고 실험에 동일하게 허용된 경우에만 모델링한다.

후보 투어 집합 B_t, y_b∈{0,1}, 각 후보가 배치 c의 수량 부족 i에 배분할 수 있는 u_bci [품목단위], 후보 점유 h_b로 정의한다. 완전히 생성된 후보 집합에서 커버 하한/근사:

$$
W_c(t)=\min_y\sum_{b\in B_t}h_b y_b,\qquad \sum_b u_{bci}y_b\ge g_{ci}\quad \forall i.
$$

같은 물량·트랙터·트레일러 중복, 선행 생산, 도크, 시간창이 빠진 완화식은 하한 후보일 뿐이며 실제 투어 계획이 아니다. B_t가 불완전하면 계산값은 전역 하한으로 보장되지 않는다. 후속 운송이 아직 미확정이면 실제 경로의 최소 법정 가능 시간 등 관측 정보로 잔량의 하한과 시나리오를 추정한다. 값이 없으면 unknown으로 표시하고 0이나 무한 우선순위로 오해하지 않는다. W_j는 DAG 전부에 필요한 미실행 투어의 중복 없는 트럭시간 합 또는 자원 제약 커버 근사다. 이미 출발한 투어의 잔여 점유는 총 작업 W와 별도 표기하고 새 배차 소요량에 중복 산입하지 않는다.

네트워크에서 수신·송신 포트별 잔여 바이트를 D^in,D^out, 각 용량을 B[byte/s]라고 하면 유체적 하한은

$$
L_c^{net}=\max\{\max_i D_i^{out}/B_i^{out},\max_k D_k^{in}/B_k^{in}\}.
$$

이 값은 동시 전송·분할 가능 대역폭 모형의 병목 시간[초]이다. Varys의 effective bottleneck 개념과 관련된다. 출처: Chowdhury, Zhong, Stoica (2014), ACM SIGCOMM, https://people.csail.mit.edu/alizadeh/courses/6.888/papers/varys.pdf ; https://amplab.cs.berkeley.edu/publication/efficient-coflow-scheduling-with-varys/ . 물류에서 W_j/m은 m대 동일 자원의 이상적 병렬화 하한으로만 사용할 수 있다. m=0이면 실행 불가, 29대 보유가 현재 29대 가용을 의미하지 않는다.

## 3. 목적식 및 비선점 투어 우선순위 유도

### 3.1 코플로 완료시간과 최종 작업 완료시간

c의 필수 배송 f 각각의 하차 완료 틱 C_f, 코플로 공개/활성 틱 r_c에 대해 C_c=max_f C_f. CCT_c=C_c-r_c [틱]. 작업 j의 종단 노드 E_j에 대해 C_j=max_{v∈E_j} C_v이며 JCT_j=C_j-r_j [틱]. 코플로와 최종 작업의 가중 흐름시간 목적은 구별한다.

$$
F_C=\sum_c w_c(C_c-r_c),\qquad F_J=\sum_j w_j(C_j-r_j).
$$

w≥0은 무차원 우선순위라면 목적 단위는 가중 틱이다. 원/틱 등의 비용률을 사용하면 비용 단위가 된다. 가중평균 JCT의 분모는 Σ_j w_j(양수); 단순평균 분모는 작업 수 N이다. 동일 공개 시각·집합에서는 ΣwC와 Σw(C-r)의 순위는 같다. 다단계에서 F_C 최소와 F_J 최소는 일치하지 않는다는 결과는 Tian et al. (2018), IEEE INFOCOM의 Fig.1 및 Shafiee & Ghaderi (2022)에 근거한다. https://dawww.nju.edu.cn/__local/A/CE/CE/2C1F221E0869EA9B788E85C2BBE_96336194_571FA.pdf?e=.pdf ; https://doi.org/10.1109/TNET.2021.3116133 .

**TAKT의 채택 목적은 바꾸지 않는다.** F_C/F_J는 배차 순위 대리 지표 및 연구 계측이다. 기존 장부:

$$
L=\sum_{p,t} c^{idle}_p \mathbf{1}[\text{기존 정지 판정}] +\sum_{j:C_j\le H} c^{late}_j Q_j[C_j-d_j]_+ + L_{truck}+L_{holding}+L_{other}.
$$

H=24,780틱, c_idle[장부화폐/틱], c_late[장부화폐/(개·틱)], L_truck 등 기존 비용과 단가를 그대로 사용한다. 내부 설명의 정지 판정은 수요와 착수 실패에 관한 것이며 정확한 분류·단가·종료 이벤트는 원 엔진 그대로 고정한다. OTIF 프로젝트 정의는 N_due={j:d_j가 실행 구간에 포함}에 대해

$$
OTIF=\frac{\sum_{j\in N_{due}}\mathbf{1}[C_j\le d_j,\ C_j\le H]}{|N_{due}|}.
$$

분모가 0이면 NA; 미완료는 정시가 아니다. 기존 장부가 미결 지각을 0으로 부과하는 문제는 변경하지 않고 별도 진단값으로만 보고한다.

$$
L^{diag}_{late}(H)=\sum_{j:r_j\le H} c^{late}_j Q_j[\min(C_j,H)-d_j]_+,\quad C_j=+\infty\ \text{if open}.
$$

부분 수량에 이미 지각을 부과하는 기존 엔진이 있다면 진단도 그 정확한 의미에 맞춘다. 지평 이후의 납기 작업은 위 식에서 양의 지각을 만들지 않는다. 지평 내 닫힌 작지만의 JCT 평균은 느린 미완료작을 배제하는 선택 편향이 있으므로 완료율과 함께 표기하고, 미결에는 H-r_j까지의 관측 연령을 별도 기록한다. 프로젝트 장부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 3.2 가중 잔량 우선: Smith rule을 출발점으로

[확립/유도] 한 차량, 모든 작업이 현재 준비됨, 각 작업을 하나의 독립 비선점 구간 p_j[틱]으로 끝낼 수 있고, 설정/이동시간이 순서에 무관하며, 다른 선행·후행 제약이 없다고 하자. i→j의 가중 완료시간과 j→i의 차:

$$
\Delta=(w_i p_i+w_j(p_i+p_j))-(w_j p_j+w_i(p_j+p_i))=w_jp_i-w_ip_j.
$$

따라서 i를 먼저 하는 조건은 p_i/w_i≤p_j/w_j이다. 교환 논법을 모든 인접 쌍에 적용하면 이 단순 환경에서 가중 최단 처리시간(WSPT)이 최적이다. 출처: Wayne E. Smith (1956), Naval Research Logistics Quarterly 3(1–2), 59–66, https://doi.org/10.1002/nav.3800030106 ; 위 식은 본 보고서의 직접 유도.

[제안] 작업 잔량 W_j를 p_j의 대리로 쓰는 비선점 투어 순위:

$$
\rho_j^{W}(t)=W_j(t)/\max(\epsilon_w,w_j),\qquad \text{작은 }\rho\text{ 우선}.
$$

w=0이면 우선순위 제외 또는 별도 공정성 큐, epsilon_w>0은 수치 안정화용 무차원 상수다. 모든 후보가 실제로 준비된 작업의 일부일 때만 이 순위를 사용한다. 작업이 여러 투어·공장·도크를 공유하므로 이식된 순위는 정리가 아니라 휴리스틱이다. 특히 W가 작아도 생산을 오래 기다릴 수 있고, 잔여 W가 큰 작업의 선행 생산을 미리 시작해 놓는 편이 나을 수 있다. 29대의 정수 배차에 대한 근사비 보장: not found.

### 3.3 임계경로와 선행 작업의 가치

각 DAG 노드 v의 낙관적 지속시간 ell_v[틱]을 현재 상태에서 계산한다. 배송 노드는 관측 위치에서 최소 물리·법정 가능 시간, 생산 노드는 공개된 처리시간/잔량, committed는 관측된 잔여 ETA를 사용한다. 전용 도크와 트럭 대기시간을 미래 확정값으로 쓰지 않는다.

$$
E_v=\max\{r_v,\ \max_{u\in pred(v)}E_u\}+\ell_v,\qquad
R_v=\ell_v+\max_{u\in succ(v)}R_u,
$$

빈 max는 0, E_v는 절대 가장 빠른 종료 틱(이미 완료된 노드의 E는 실제 완료), R_v는 v부터 종단까지의 잔여 경로 길이이다. j의 CP_j=max_{v∈E_j}E_v-t의 양의 부분 또는 현재 미완료 노드의 최장 잔여 경로 길이. 이미 완료한 부분이 있으면 실제 종료 및 현재 tick을 반영한다. 선행 경로·자원 작업량의 하한 근사:

$$
LB_j(t)=\max\{CP_j(t), W_j(t)/m,\ \max_p D_{jp}^{dock}/k_p\}
$$

D_dock[도크-틱], k_p[동시 사용 가능한 도크 수]. m, k는 상한으로 쓰는 물리적 자원 수이며 대기 시간 추정과 혼동하지 않는다. LB가 진정한 하한이려면 모든 ell, W가 각각 낙관적이고 서로 중복되지 않아야 한다. 미확정 생산은 가능한 하한과 불확실성 표시로 남긴다. 자원 충돌로 실제 C_j는 더 커질 수 있다. Shafiee & Ghaderi (2022)는 일반 DAG에서 자연 하한과 최적의 간격이 클 수 있는 사례를 제시한다. https://par.nsf.gov/servlets/purl/10299242 .

납기 여유:

$$
slack_j=d_j-t-LB_j(t).
$$

작을수록 급하지만, 납기 지났다는 이유만으로 모든 자원을 독점하지 않도록 guard가 필요하다. 후보 b의 CP 우선순위는 실제로 새로 착수시킬 수 있는 노드 v의 downstream tail을 이용한다. 예: 동일 작업 가중치일 때 큰 R_v를 먼저, 그 다음 낮은 slack과 낮은 h_b. 고정된 longest-tail 순위는 반례가 존재하므로 실험 팔로만 사용한다.

더 직접적인 방법: 현재 투어를 보내는 세계와 보류하는 세계에서, **동일한** 낙관적/보수적 후속 배정 모형을 적용하여 예상 최종 준비·완료 틱을 비교한다.

$$
\Delta_b^{DAG}=\sum_{j\in\mathcal J_t}w_j(\widehat C_j^{hold}-\widehat C_j^{send(b)}),\qquad
\rho_b^{DAG}=\Delta_b^{DAG}/h_b.
$$

분자는 가중 틱, 분모는 새로 점유하는 truck-tick. hold는 무한 방치가 아니라 현재 의사결정에서 b를 안 보내고 동일 후보 집합으로 다음 가능 시각에 재검토하는 반사실이다. send와 hold는 같은 자원 수, 상태 추정, 제한된 계획 창을 사용한다. 서로 경쟁하는 다른 작지의 예상 지연도 분자에 포함한다. 하한만의 차이는 실제 절감액도 인과효과도 아니다. 추정값이 양쪽 모두 무한/unknown이면 계산 불능으로 기록하고 예비 순위로 폴백한다. 다중 후보의 Δ를 독립 합산해 이미 완성한 키트를 두 번 보상하지 않는다.

기존 장부와 연결하려면 동일한 제한된 창에서 정지·지각 차이의 근사를 계산하되 현재 ledger rate를 사용한다. 새 임의 cost weight는 채택 판정에 쓰지 않는다.

$$
\widehat V_b=\widehat L_{idle}^{hold}+\widehat L_{late}^{hold}-\widehat L_{idle}^{send}-\widehat L_{late}^{send}.
$$

비용/차량시간 순위는 기존 알고리즘과 다른 대안이므로 별도 팔에서 시험한다. CP와 경제적 가중치 결합 튜닝은 사전 훈련 시드에서만 하고 검증 시드에서는 봉인한다.

### 3.4 LAS, Aalo 및 Parrot의 실제 의미

[보고/확립] Aalo는 이미 제공된 통신량으로 코플로를 분류하는 D-CLAS를 제안했다. 낮은 누적 서비스 큐를 우선하고 큐 내부 FIFO를 사용한다. 저자의 네트워크 모델에서 기아 방지 성질과 성능을 보고한다. 출처: Mosharaf Chowdhury, Ion Stoica (2015), ACM SIGCOMM, https://amplab.cs.berkeley.edu/publication/efficient-coflow-scheduling-without-prior-knowledge/ ; https://doi.org/10.1145/2785956.2787480 .

[확립] Parrot의 PAS(논문 §5.1, Definition 5)는 작업 m의 지금까지 전송한 S_m[byte]를 완료한 코플로 수 Z_m[개]로 나눈 값이다.

$$
A_m=S_m/Z_m,\quad m^*=\arg\min_m A_m.
$$

이는 남은 처리량의 직접 측정이 아니라 분포에 의존하는 추론이다. 작업 전체 크기/반복 횟수는 미지, 활성 코플로의 크기는 활성 시점에 알려질 수 있으며, 원래 모형은 작업마다 한 번에 하나의 활성 코플로를 가진 순차적 DML에 맞추었다. 이후 동적으로 우대할 작업의 비중을 정하고 다른 작업의 양의 대역폭을 유지하는 방식이다. 저자: Wenxin Li, Sheng Chen, Keqiu Li, Heng Qi, Renhai Xu, Song Zhang (2022, online 2020), IEEE Transactions on Cloud Computing 10(4), 2564–2579, https://doi.org/10.1109/TCC.2020.3040312 ; 원문 https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf ; 기관 https://repository.hkust.edu.hk/ir/Record/1783.1-109354 .

[제안] 물류 PAS-유사 규칙은 S_j를 배송 수량이 아니라 작업 j에 배분된 실제 차량 점유시간 A_j[truck-tick], Z_j를 실제 종료한 물질 코플로 수 z_j로 변경한다.

$$
PAS_j^{truck}=\frac{A_j}{\max(1,z_j)}.
$$

z=0일 때의 max(1,z) 처리는 본 연구의 명시적 안정화 규약이지 원 논문의 정의와 같지 않다. 전혀 서비스받지 않은 작업을 0으로 두되 동률은 공개 순서·ID 등 고정 규칙. 혼적 투어 h_b를 여러 작업에 배분하는 α_bj≥0, Σ_jα_bj≤1을 둔다. α는 예를 들어 배분된 팔레트 슬롯×운송 구간 길이의 비중으로 정하며, 차량 점유시간의 전체 합이 원시 기록을 넘지 않아야 한다. 빈 구간의 비용은 공동 또는 비례 배분 규칙으로 명시한다. 이미 사용한 서비스는 새 시드의 정보가 아니라 과거 실적이다.

Aalo-유사 LAS는 작은 A_j를 먼저; LPCAS-유사 팔은 작은 PAS_j를 먼저. 둘의 점수는 독립적으로 시험한다. 2단계 짧은 작업의 알려진 잔량에서는 PAS보다 직접 W가 유용할 수 있다. 초기 0 동률, 작은 첫 단계 뒤 매우 긴 후속 단계, 이미 큰 시간을 썼지만 마지막 부품 하나만 남은 작업은 LAS/PAS의 오판 사례다. 예: A는 20 truck-tick 제공받고 잔량 1, B는 0을 제공받고 잔량 10이면 LAS는 B를 고르지만 단일 독립 작업에서 잔량 최단은 A다. 이는 정의로부터 만든 반례다.

Parrot의 연속 비율 할당과 같은 기아 방지 보장은 트럭으로 자동 이전되지 않는다. aging/대기 상한/상류 보호는 본 연구의 별도 guard다. 한 투어를 중도 선점하지 않으므로 장기 대기 작업에 우선권을 줄 수 있는 시점은 다음 합법적인 배차 가능 이벤트뿐이다. 자원 부족·진입 불가 때 모든 작업에 제한된 대기 상한을 보장한다는 주장은 not found.

### 3.5 기존 점수와 다른 것은 무엇인가?

| 팔/규칙 | 순위 입력 | 결정 단위 | 실패 가능성 |
|---|---|---|---|
| B0 기존 FIFO/거리 | 공개 시각·거리 | 기존 후보 투어 | 세트의 마지막 부품과 상류의 후속 가치를 무시 |
| B1 기존 mode 1 kit | 목적지 다음 배치의 send/hold 정지·지각 차 | 후보 투어 | 상류 점수 0; 현재 키트 외의 효과 누락 |
| B2 기존 mode 2 upstream | 기존 후속 생산/배송 평가와 기존 폴백 | 후보 투어 | 후속 트럭/도크 불명으로 평가 실패 |
| C1 WSPT-like | 잔여 truck-tick/작업 가중치 | 작업 우선, 동일 후보 투어 | 조립·도크 임계경로를 간과 |
| C2 CP-like | 잔여 downstream tail, slack | 작업·노드 우선, 동일 투어 | 길고 비효율적인 작업 우대 |
| C3 LAS/PAS-like | 실적 점유시간, 완료 코플로 수 | 다음 자유 차량의 투어 | 아직 잔량을 직접 알지 못하는 지표 |
| C4 DAG send/hold | 두 투어 이하 조건부 배정의 최종 작업·장부 대리 차 | 투어 | 후속 배정 추정 오류 및 실행 비용 |
| C5 C4+상류 guard | C4, 상류 최소 서비스 보호 | 투어 | 과잉보호에 따른 조립 손실 |

B0–B2는 변경 없이 실제 코드 사용; C1–C5는 새로 제안한 서로 다른 시험 팔이다. B1/B2 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md . 다른 팔의 이론적 발상: https://doi.org/10.1002/nav.3800030106 ; https://doi.org/10.1109/TNET.2021.3116133 ; https://doi.org/10.1109/TCC.2020.3040312 .

## 4. 운송 가능성은 순위보다 우선한다

[실무/제안] 후보가 현재 투어 생성기의 적재·노선·법규를 통과해야 한다. DAG 점수가 높아도 불법 투어를 만들지 않는다. 아래 모델은 검증을 명시화하기 위한 것이다. 실제 엔진 제약을 느슨하게 하거나 기존에 없는 적재 모델을 있다고 주장하지 않는다.

정차 k에서 하차 U_{ik}, 상차 P_{ik} [개]를 각각 처리하면

$$
L_{i,k}^{after}=L_{i,k}^{before}-U_{ik}+P_{ik},\quad U_{ik}\le L_{i,k}^{before},\quad L_{i,k}^{after}\ge0.
$$

정차 안에서도 실제 작업 순서대로 검사한다. 같은 정차에서 먼저 내리면 공간이 생기지만 반대로 상차부터 하면 한도를 초과할 수 있다. 시간 전이:

$$
t_{k+1}\ge t_k+s_k+\tau_{k,k+1}+b_{k,k+1},\qquad e_k\le t_k\le l_k
$$

s_k 상하차·서비스, τ 주행, b 추가 법정 휴게/대기 [틱]; e_k,l_k 허용 시각. pickup precedes delivery, 동일 화물의 출발지 재고와 도착지 수용량, 선행 생산 완료, 차량·트레일러 호환성, 도크 용량을 검사한다. 도구 실무 예시: Google OR-Tools, Vehicle Routing with Pickups and Deliveries, https://developers.google.com/optimization/routing/pickup_delivery ; Männel & Bortfeldt (2016), EJOR 254(3), 840–858, https://doi.org/10.1016/j.ejor.2016.04.016 ; 2018 reloading-ban 연구 https://doi.org/10.1016/j.ejor.2017.05.034 .

질량 검사는 트랙터 공차 m_T, 트레일러 공차 m_R, 개별 화물 m_l[kg], 기존 탑재 한계 M_max[kg]로 분리:

$$
m_{gross,k}=m_T+m_R+\sum_{l\in load(k)}m_l\le M_{max}.
$$

총중량만으로 축하중·중심 위치·하역 접근성은 보장되지 않는다. 단순 2지지 트레일러의 정적 모델: kingpin 기준 거리 x_l[m], 축군 위치 L[m], 공차 트레일러 질량 m_R과 중심 x_R이면 중력가속도 g[m/s²]를 사용하여

$$
F_{axle,k}=\frac{g(m_R x_R+\sum_l m_lx_l)}{L},\qquad
F_{pin,k}=g(m_R+\sum_lm_l)-F_{axle,k}.
$$

단위 N. 실제 트랙터 전후축 반력은 트랙터 자체 질량분포와 kingpin 위치를 추가해 별도로 계산한다. 이는 강체 정역학의 직접 힘·모멘트 평형 유도이지 실제 트레일러 인증 모형은 아니다. 모든 상·하차 뒤 반력, 적재 형상, 화물 고정, 축군 한도 및 허용 최소 하중을 재검사한다. 합법 한계는 차량 형식·국가·경로별 기존 검증기를 따른다. 공식 EU 96/53/EC: https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX%3A31996L0053 ; 3D 및 축하중을 고려한 통합 사례, https://www.mdpi.com/2071-1050/15/11/9132 . 구체적인 Leipzig 차량 축거리·공차 중심·팔레트 고정 물성: not found.

[내부] 판의 운전/휴식 설정은 연속운전 540틱, 일일 운전 1080틱, 휴식 90틱, 일일 휴식 1320틱으로 보고된다. 각각 4.5h, 9h, 45min, 11h에 해당하는 단순 변환이다. 실도로의 주간·격주, 예외·분할 휴게까지 완전히 같다고 간주하지 않는다. 원 EU 규정 561/2006 Articles 6–8: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 프로젝트 설정: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 이 연구는 판 규칙을 바꾸지 않고 기존 법 위반을 동일 감사기로 비교한다.

최소 검증 사례(본 보고서의 제안): (a) 적재 한계 바로 아래의 총중량이 중간 하역 뒤 축군 최소 하중을 위반, (b) 상·하차 순서에 따른 공간 위반, (c) 도크 예약 실패, (d) 상류 생산 지연으로 후속 pickup 미준비, (e) 이미 확정한 입고가 취소되어 배리어 재계산, (f) 한 화물을 두 작지에 중복 배분하려는 경우, (g) 휴게 시점의 투어 무효, (h) 트레일러 대기와 트랙터 가용을 구별하는 경우. 실제 재현용 물성·시나리오 파일 not found; 이 목록은 테스트 설계다.

## 5. 원문 연구 결과: 완료시간, 실행시간, 반례

### 5.1 시작 자료 3건 검증

| URL | 확인한 논문 | 증거와 접근 범위 |
|---|---|---|
| https://repository.hkust.edu.hk/ir/Record/1783.1-109354 | Li et al., 2022, IEEE TCC, Parrot | 기관 기록과 저자 PDF에서 모델·PAS·실험 수치 확인. 직접 기관 URL 열기 타임아웃이 있었으나 검색 색인 및 HKUST 대체 기관 페이지 확인: https://researchportal.hkust.edu.hk/en/publications/efficient-online-scheduling-for-coflow-aware-machine-learning-clu/ ; 원문 https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf |
| https://www.sciencedirect.com/science/article/abs/pii/S0167739X23001541 | Xin Wang, Hong Shen, 2023, Future Generation Computer Systems 146, 195–206 | 출판사 직접 열기 403, 검색 색인 및 저자 소속 대학 기록의 초록·서지 확인. 전체 논문·상세 실행시간 수치 not found. https://doi.org/10.1016/j.future.2023.04.020 ; https://research.mpu.edu.mo/en/publications/online-scheduling-of-coflows-by-attention-empowered-scalable-deep/ |
| https://ieeexplore.ieee.org/abstract/document/9826834 | Shouxi Luo, Pingzhi Fan, Huanlai Xing, Hongfang Yu, 2023, IEEE/ACM ToN 31(1), 178–191, POCO(online 2022) | IEEE 직접 열기 418, 저자 공개 PDF로 논지 확인. https://doi.org/10.1109/TNET.2022.3187821 ; https://shouxi.name/publications/ton22-poco.pdf |

두 번째 논문은 Pipelined-DAGNN과 attention 기반 DRL을 제안하여 정책망 크기를 O(dn)에서 O(d)로 줄인다고 보고한다(d: 특징 차원, n: 코플로 개수). 이는 전체 계산시간의 O(d) 보장이 아니며, 입력 노드 처리와 attention의 비용은 별도다. 평균 가중 JCT 최대 33.88% 감소 보고는 저자 기관 초록에서 확인했다. 정확한 개별 비교 대상별 수치, 학습 비용, 추론 ms와 재현 코드: not found. 출처: https://research.mpu.edu.mo/en/publications/online-scheduling-of-coflows-by-attention-empowered-scalable-deep/ .

세 번째 POCO는 손실을 허용하는 작업에서 완전성과 납기 사이를 선택하는 연구다. 부품 4/5만 공급하고 조립 완료로 인정하는 것은 현재 TAKT의 물리적 계약과 모순이다. 다섯 필수 입력의 성공 기준은 100%로 둔다. 예외로 대체 BOM, 공식 허용된 생산 대체품, 부분 출하 계약을 검토한다면 완전히 별도의 수요/제품 실험이며 이번 비교에서 제외한다. https://shouxi.name/publications/ton22-poco.pdf .

### 5.2 연구별 정량 근거

수치의 정의: 개선율(%)=100×(기준 지표-새 지표)/기준 지표, speedup=기준 완료시간/새 완료시간. 논문의 최대 개선값은 같은 데이터의 평균 개선이나 TAKT의 예측값이 아니다. 알고리즘 실행시간 wall-clock과 시뮬레이션 내부 작업 완료시간을 분리한다.

| 연구 (저자·연도·학술지/학회) | 실험·비교 | 저자 보고 성과 | 제한 및 원문 URL |
|---|---|---|---|
| Chowdhury, Zhong, Stoica 2014, ACM SIGCOMM, Varys | EC2 및 Facebook 기반 trace replay, 개별 플로 공유 대비 | 통신 중심 작업에서 평균 CCT 최대 3.16배 빨라짐, JCT 최대 2.5배; 전체 작업에서는 평균 JCT 1.25배. 비선점 coflow 스케줄러 대비 5배 이상 성능 보고 | 네트워크의 선점·rate allocation 이점. 트럭에 직접 적용 불가. https://people.csail.mit.edu/alizadeh/courses/6.888/papers/varys.pdf ; https://amplab.cs.berkeley.edu/publication/efficient-coflow-scheduling-with-varys/ |
| Chowdhury, Stoica 2015, ACM SIGCOMM, Aalo | EC2 및 trace simulation, 개별 플로 정책 대비 | 통신 단계 평균 1.93배, P95 3.59배 빨라짐 | 사전 크기 없이도 동작하는 D-CLAS. 29대 법정 비선점 투어에 대한 보장 아님. https://amplab.cs.berkeley.edu/publication/efficient-coflow-scheduling-without-prior-knowledge/ |
| Bingchuan Tian, Chen Tian, Haipeng Dai, Bingquan Wang 2018, IEEE INFOCOM, MCS | 이벤트 기반 Facebook coflow 데이터에 합성 job DAG·release·weight를 추가; Aalo 및 LP-OV-LS 비교 | Aalo 대비 평균 JCT 최대 33.48% 감소; LP-OV-LS 대비 가중 JCT 최대 83.31% 감소 및 실행시간 20배 이상 빠름. 하지만 Aalo는 약 0.08s에 집중, MCS 평균 약 2s로 더 느림 | 전체 크기·DAG 등을 필요로 하는 LP 기반 방법. LP 전처리가 실행시간 대부분. 비교 상대에 따라 시간 이점 역전. https://dawww.nju.edu.cn/__local/A/CE/CE/2C1F221E0869EA9B788E85C2BBE_96336194_571FA.pdf?e=.pdf |
| Tian et al. 2019, Computer Networks, 193–205 | 후속 저널 논문 | 독립 추가 수치: not found(출판사 초록 확인) | https://doi.org/10.1016/j.comnet.2019.05.010 ; https://www.sciencedirect.com/science/article/abs/pii/S1389128619302580 |
| Shafiee, Ghaderi 2022, IEEE/ACM ToN, G-DM/G-DM-RT | 기존 O(m) 알고리즘과 비교, Facebook trace의 DAG 구성 | 일반 DAG 최대 36%, rooted tree 최대 53% 목적 개선. 일반 DAG 근사비 O(μ log(m)/log(log(m))) | μ 최대 작업당 코플로 수, m 서버 수. 기존 방식과 다른 조합적 알고리즘. 정확한 wall-clock ms: not found. https://par.nsf.gov/servlets/purl/10299242 ; https://doi.org/10.1109/TNET.2021.3116133 |
| Li, Chen, Li, Qi, Xu, Zhang 2022, IEEE TCC, Parrot | Microsoft workload 기반 DML 통신 시뮬레이션; Aalo 및 LCCF | 총 JCT Aalo 대비 최대 58.4%, LCCF 대비 최대 91.3% 감소. 10G 사례에서 JCT 10초 미만 비율 78.3%/48.3%/8.3%(Parrot/Aalo/LCCF). 40G에서 개선 공간이 작았음 | 반복·순차 코플로, 유체 대역폭, heavy-tail 추론. 정확한 wall-clock 실행시간 비교 not found. https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf ; https://doi.org/10.1109/TCC.2020.3040312 |
| Penghao Sun, Zehua Guo, Junchao Wang, Junfei Li, Julong Lan, Yuxiang Hu 2020, IJCAI, DeepWeave | GNN+DRL, real/generated trace, TPC-DS query DAG | 비교 기법 대비 JCT 최소 1.7배 speedup 보고 | 해당 데이터·훈련 조건에서의 저자 결과; 물류 독립 검증 not found. https://www.ijcai.org/Proceedings/2020/0458.pdf ; https://doi.org/10.24963/ijcai.2020/458 |
| Wang, Shen 2023, FGCS | Facebook trace, attention 기반 DRL | 평균 가중 JCT 최대 33.88% 감소; 정책망 규모 O(dn)→O(d) | 전체 본문 미확보, 학습·추론 wall-clock 및 기준별 표 not found. https://research.mpu.edu.mo/en/publications/online-scheduling-of-coflows-by-attention-empowered-scalable-deep/ |
| Luo, Fan, Xing, Yu 2023, IEEE/ACM ToN, POCO | 선택적 코플로 완료, deadline 및 허용 누락 정책 | 정책 제약에 맞춘 할당 최적성 보고; 완전 5종 제조 수치 not found | 필수 부품 누락 불가. https://shouxi.name/publications/ton22-poco.pdf |

### 5.3 반례와 경계 조건

1. Tian et al. (2018) Fig.1에는 C1→C2인 J1, 독립 C3인 J2 사례가 있다. 논문 그림에서 CCT 우선 C1,C3,C2 순이면 J2 완료 6, J1 완료 12; 작업 중심 C3,C1,C2 순이면 J2 4, J1 12다. 같은 두 작업의 완료시각 합이 18과 16으로 달라진다. 논문이 실제로 다단계 목적의 차이를 보이는 반례이며, 이 수치는 물류 합성 사례와는 별개다. https://dawww.nju.edu.cn/__local/A/CE/CE/2C1F221E0869EA9B788E85C2BBE_96336194_571FA.pdf?e=.pdf .
2. 일반 DAG의 자연 하한(최장 경로와 집계 부하)을 동시에 만족하는 이상적 스케줄이 실제 가능한 것은 아니다. Shafiee & Ghaderi (2022)는 일반 DAG 한 작업의 최적 makespan조차 두 하한보다 Ω(√μ)배 클 수 있는 구성 사례를 제시한다. https://par.nsf.gov/servlets/purl/10299242 . 따라서 CP/W 하한이 작다고 실제 완료를 보장하지 않는다.
3. Parrot에서 LCCF(완료 코플로 개수만 적은 작업 우선)는 Aalo보다 좋지 않았고, 네트워크 혼잡이 덜한 40G에서 상대 이득이 감소했다. work-conserving을 제거했을 때 결과가 악화됐다. https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf . LAS/PAS를 항상 우선할 수 없고 이미 확보된 잔량 정보가 있다면 그 정보도 비교해야 한다.
4. MCS의 완료시간 이득은 계산시간이 더 빠르다는 뜻이 아니다. 위 표의 Aalo vs MCS는 오히려 실행시간 열세다. 약 0.08s와 2s를 단순 비율로 보면 25배 정도 느린 방향이나, 전자는 분포 집중값 후자는 평균이므로 정밀 speedup 추정으로 쓰면 안 된다. https://dawww.nju.edu.cn/__local/A/CE/CE/2C1F221E0869EA9B788E85C2BBE_96336194_571FA.pdf?e=.pdf .
5. 분할 용량의 이점은 정수 투어에서 사라질 수 있다. 한 트럭으로 각각 1틱이 필요한 두 배송을 동시에 반씩 할당하면 물리적으로 둘 다 출발하지 못한다. 순서대로 수행해야 하며 이미 출발한 투어는 다음 트럭이 자유로워질 때까지 선택을 바꿀 수 없다. 이는 정의상의 반례이고, Varys의 비선점 비교 보고를 그대로 트럭 개선율로 쓰지 않는 이유다. https://amplab.cs.berkeley.edu/publication/efficient-coflow-scheduling-with-varys/ .
6. 직접 관련 제조 현장(5입력 자동차 조립, 29대 차량)의 독립 실증, 무효 결과를 포함한 RCT 또는 공개 실차 데이터: not found. 검토한 논문들은 네트워크 및 계산 작업 스케줄링이다. 여기서 운송 성능을 주장하지 않는다.

## 6. 공개 trace, 생성기, 구현의 실제 재사용 가능성

| 자료 | 종류·확인 사항 | 재사용 범위와 한계 |
|---|---|---|
| https://github.com/coflow/coflow-benchmark | Facebook FB2010-1Hr-150-0.txt, 단일 웨이브·단일 단계. 원래 3000대 서버/150랙, 공개 합성 trace는 1시간 526 coflow/150포트 | arrival·폭·수량 편차 분포의 시험에 적합. DAG 또는 자동차 운송 trace는 아니다. |
| https://github.com/coflow/coflowsim | Java 흐름 수준 simulator. CustomTraceProducer와 CoflowBenchmarkTraceProducer, FIFO/SCF/NCF/LCF/SEBF/DARK/FAIR/PFP | 비학습 기법의 비교용. 네트워크 모형을 물류 엔진으로 사용하지 않는다. |
| https://github.com/coflow/varys | Scala 공개 Varys 코드, coflow API 및 예제 | size-aware SEBF 등의 로직 참고; 현 저장소의 실행 여부 검증 안 함. |
| https://github.com/coflow/aalo | Scala 공개 Aalo 코드 | non-clairvoyant queue/FIFO baseline 로직 참고; 실제 빌드·실행 미검증. |
| https://github.com/msr-fiddle/philly-traces | Microsoft 공개 DNN GPU workload 일부, README와 파싱 notebook | 반복작업의 도착·기간·자원 편차를 참고. 전송별 실제 coflow matrix나 Parrot가 사용한 정확한 변환 코드로 취급하지 않는다. |
| https://www.usenix.org/conference/atc19/presentation/jeon | Jeon, Venkataraman, Phanishayee, Qian, Xiao, Yang (2019), USENIX ATC, pp.947–960, Philly workload 연구 | DML의 작업 단위 trace 출처 및 링크. 물류 데이터가 아니다. |
| https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf | Parrot Algorithm 1, PAS·대역폭 할당 수식 | 공식 공개 원 구현 저장소·동일 시뮬레이션 trace 파일·라이선스: not found. 본 보고서 PAS 팔은 독자 구현해야 한다. |
| https://dawww.nju.edu.cn/__local/A/CE/CE/2C1F221E0869EA9B788E85C2BBE_96336194_571FA.pdf?e=.pdf | MCS 논문에서 Facebook 코플로를 작업으로 무작위 그룹화하고 DAG를 생성 | 정확한 코드·seed·공개 재현 bundle: not found. 합성 DAG라는 점을 기록한다. |
| https://par.nsf.gov/servlets/purl/10299242 | G-DM/G-DM-RT 조합 알고리즘과 workload 생성 조건 | 공식 실행 구현·완전 실험 파일: not found. |
| https://www.ijcai.org/Proceedings/2020/0458.pdf | DeepWeave 모델, trace 실험 | 저자 공식 학습 코드·가중치·원 실험 DAG bundle: not found. |
| https://doi.org/10.1016/j.future.2023.04.020 | attention DRL 확장 논문 | 공개 구현 및 학습 데이터 원본: not found. |

공개 소프트웨어를 조사했으나 실행 환경 및 라이선스 조항 전체를 감사하지 않았다. 파일 복사/재배포 전 각 리포지터리의 실제 LICENSE와 trace 권리를 확인해야 한다. Varys에는 LICENSE-2.0.txt가 표시된다. https://github.com/coflow/varys . ParrotServe라는 동명의 LLM 프로젝트는 이 논문의 Parrot가 아니며 후보에서 제외한다. https://github.com/microsoft/ParrotServe . GitHub 이름/설명 검색에서도 해당 Parrot 및 DeepWeave 공식 repo를 확인하지 못했다.

Facebook trace 형식은 첫 줄 포트 수·코플로 수, 각 줄 coflow ID, arrival(ms), mapper 수·위치, reducer 수·위치와 shuffle MB이다. README는 원시 전체 랙 간 흐름이 아니라 랙 수준 집계 및 합성임을 명시한다. https://github.com/coflow/coflow-benchmark . 이 데이터에 물류 DAG를 임의로 덧붙이는 경우 합성이라고 명시한다.

추천 generator(본 연구 제안): 같은 seed로 release, 5품목 BOM, source/destination, 가용/미가용 재고, 공개 상류 생산 작업, 실제 법규 제약, 도크·트럭 상태를 생성한다. 각 시드에서 외생 수요·시간 분포·물리 자원은 한 번 생성해 정책 전부에 공급한다. 독립적으로 (i) 대칭 공급, (ii) 한 품목 긴 tail, (iii) 3개 upstream chain+2 direct, (iv) 동일 upstream을 공유하는 A/B, (v) 독립 상류 외부 납기, (vi) 도크 병목, (vii) 운전시간 경계, (viii) 짧은/긴 투어 혼합을 생성한다. 합성 DAG의 깊이·폭·공개율·품목 부족 분포를 parameter sweep하되, 외생 수요를 기존 판과 비교할 때는 바꾸지 않는다.

## 7. 2단계·5입력 합성 사례의 실제 재생

### 7.1 목적과 가정

아래는 본 채팅에서 Python으로 3개 투어의 가능한 위상 순서를 실제 열거 실행한 결과다. TAKT 엔진이나 원 Leipzig 로그의 실행이 아니다. 단위는 틱, 모든 값은 합성 가정이며 외부 논문의 실측 범위가 아니다. 목표는 좋은 예와 반례를 모두 만드는 것이다.

- A, B 두 조립 작지, r_A=r_B=0, due_A=due_B=11, 수량 각 1, 가중치 각 1, 지평 H=11(30초 틱으로 해석 가능하지만 축소 모형).
- 각각 BOM 5종 a,b,c,d,e를 1개씩 사용. 시작 재고 a–d 각각 1, e=0. 두 공장은 독립 재고. 다른 소비 및 미래 주문 없음.
- A의 e는 상류 U가 생산. U의 공개 원료 작업이 있고 재고 0, 원료 1개를 공급하는 투어 u(2틱), 그 뒤 생산 3틱, 완성된 e를 A로 배송하는 투어 a(2틱). 상류 생산과 트럭 운송은 병행 가능.
- B의 e는 공급사에서 바로 상차 가능. 직접 투어 b(기본 6틱, 반례 1틱). A/B 조립은 모든 입력 도착 후 1틱.
- 트럭 1대·운전자 1·트랙터 1·트레일러 1, 한 화물 1단위, 투어는 비선점·분할 불가. h는 이미 정해 둔 투어 점유시간이고 하차와 차량의 다음 가용이 같은 끝 틱이라고 단순화한다. 실제 거리·축하중·도크·복귀는 이 축소 모형에서 일정하고 생략된 부분으로 Leipzig에 그대로 적용할 수 없다.
- 시작 t=0에는 u와 b만 가능, a는 U 생산 완료까지 blocked. 동률은 고정 ID. 처리 이벤트는 끝 틱에서 관측한다.
- 합성 K는 현재 조립 목적지에서 5번째 재료를 직접 제공하는 b를 먼저 선택하고 상류 u는 후순위로 둔다(기존 mode 1의 특성을 축소 재현). 합성 U는 후속 운송 확정이 없어 upstream 평가가 폴백하고, b가 기존 release/거리 동률 해소에서 앞선다고 가정한다. 실제 mode 1/2 소스 코드를 실행하지 못했으므로 K/U를 실제 정책과 동일하다고 주장하지 않는다.
- 합성 D는 가능한 상류 u의 downstream tail(2+3+2+1=8)을 보고 먼저 시작, 다른 ready 투어 b를 backfill, a가 ready이고 차량 가용하면 a를 실행. 이는 고정 CP 휴리스틱이며 모든 DAG 최적화의 대표가 아니다.

### 7.2 완전한 열거 코드(재현용)

~~~python
from itertools import permutations

def replay(order, bdur, H=11):
    assert order.index("u") < order.index("a")
    t = 0
    ready = 0
    timeline = []
    closes = {}
    for name in order:
        if name == "a":
            t = max(t, ready)  # 실제 생산 완료 전 pickup 불가
        start = t
        t += {"u": 2, "a": 2, "b": bdur}[name]
        timeline.append((name, start, t))
        if name == "u":
            ready = t + 3
        else:
            closes[name] = t + 1  # 5종 배리어 뒤 조립 1틱
    material = {k: v-1 for k,v in closes.items()}
    upstream_starve = next(end for n,_,end in timeline if n=="u")
    assembly_starve = sum(min(H,x) for x in material.values())
    return timeline, closes, sum(closes.values()), \
        sum(c <= H for c in closes.values()), \
        upstream_starve, assembly_starve

for bdur in (6,1):
    for order in permutations(("u","a","b")):
        if order.index("u") > order.index("a"):
            continue
        print(bdur, order, replay(order,bdur))
~~~

실행한 Python 열거는 timeline, 종료, 합, 지평 내 완료 수, 상류 대기까지 확인했으며 위 코드는 같은 실행식에 조립 정지 집계를 추가한 재현용이다. 모든 작지가 공개된 시점에 입력과 공정 지속시간을 알고 있되, 미래의 트럭 배정을 실제 확정 입고로 간주하지 않고 각 순서의 결과를 재생한다. 전 조합 중 u 이전 a를 배제한 3개를 두 조건씩, 총 6개 합법 위상 순서를 열거했다.

### 7.3 기본 사례: b=6틱

| 순서 | 투어 타임라인 [시작,끝) | C_A / C_B | 끝까지 재생 ΣJCT | H 내 완료 | H 내 상류 재료 대기 | H 내 조립 재료 대기 |
|---|---|---:|---:|---:|---:|---:|
| K/U: b,u,a | b0–6,u6–8,U생산8–11,a11–13 | 14 / 7 | 21 | 1 | 8 | 17 |
| D: u,b,a | u0–2,U생산2–5,b2–8,a8–10 | 11 / 9 | 20 | 2 | 2 | 18 |
| u,a,b | u0–2,U생산2–5,차량대기2–5,a5–7,b7–13 | 8 / 14 | 22 | 1 | 2 | 18 |

H=11에서 K/U의 A 투어는 경계에 시작하지만 실제 하차하지 못했다. 위 표의 지평 이후 완료시각은 별도의 끝까지 재생 관찰이며 원 장부의 지평 이후 비용을 부과하지 않는다. 조립 대기는 A, B 각각의 material-ready 시각을 H에서 절단해 더했다. D의 전체 지평 내 재료 정지는 상류 2 + 조립 18 = 20, K/U는 8 + 17 = 25. 실제 공장 정지율이 아니라 합성 단위 가정의 단순 합이다. D는 조립 정지 총량 자체는 1틱 증가시키면서 최종 완료를 1→2건으로 개선하고 상류 대기를 6틱 줄였다. 이처럼 최종 완료와 조립 정지 각각을 따로 계측해야 한다.

두 작지의 전체 완료시간 합 개선은 (21-20)/21=4.7619%; H 내 완료율 50%→100%; 납기가 모두 11이므로 이 가정에서는 OTIF도 50%→100%. 동일 트럭 작업량 u+a+b=10틱(끝까지 실행); 실제 점유는 H로 절단하면 K/U 8틱, D 10틱이다. 이는 비용 절감률이 아니라 시간·완료율 비교다. 기존 엔진의 차량 단가/재고비를 모르는 상태에서 총 장부 금액을 만들지 않는다.

### 7.4 반례: b=1틱

같은 입력과 가중치, H=11에서 직접 투어 시간만 대안 조건으로 바꾼다. 두 정책에는 동일한 1틱 b를 공급한다.

| 순서 | 투어 타임라인 | C_A / C_B | ΣJCT | H 내 완료 | 상류 대기 | 조립 대기 |
|---|---|---:|---:|---:|---:|---:|
| K/U: b,u,a | b0–1,u1–3,U생산3–6,a6–8 | 9 / 2 | 11 | 2 | 3 | 9 |
| D: u,b,a | u0–2,U생산2–5,b2–3,a5–7 | 8 / 4 | 12 | 2 | 2 | 10 |
| u,a,b | u0–2,a5–7,b7–8 | 8 / 9 | 17 | 2 | 2 | 15 |

D는 완료작지를 늘리지 못하고 ΣJCT는 (12-11)/11=9.09% 악화된다. 상류 대기 1틱 감소가 조립 대기 1틱 증가와 상쇄된다. 따라서 '가장 긴 downstream tail을 먼저'라는 고정 규칙의 일반 최적성은 반증된다. D를 채택해야 한다는 결론이 아니라 가능한 순서 둘을 비교해야 한다는 결론이다.

추가 분석적 반례(실행 열거와 구분): 같은 기본 사례에 독립 상류 외부 작지 X의 원료 배송 x(1틱, 공개 0, 납기 3)를 추가한다고 하자. X가 조립 A/B의 DAG에 연결되지 않아서 순위에서 빠지면 u0–2,b2–8,a8–10 뒤 x10–11이 될 수 있다. X를 먼저 처리하는 정책에서는 x0–1이다. 조립 완료만 개선하는 최적화는 X의 재료 준비를 10틱 미룰 수 있다. 이 조건은 새 합성 실험 팔이며 실제 Leipzig 외부 수요를 제거하거나 새로 넣으라는 뜻이 아니다. 상류 외생 작업을 별도 root로 포함하는 이유다.

## 8. Leipzig 29대 paired replay — 무엇이 확인됐고 무엇이 실행되지 않았는가

### 8.1 실행 환경 조사 결과 및 한계

GitHub 플러그인으로 대상 저장소 master의 트리(1033 항목, 응답에서 truncated=false), 연구 대기열과 프로젝트 문서를 읽었다. 실제 엔진이 언급된 platform_all은 일반 폴더가 아니라 gitlink/submodule이다. API에서 SHA 575435617666f31971ed5068d7a68c403b0191ef, submodule_git_url=null로 반환되었고 .gitmodules에는 platform_all 주소가 등록되어 있지 않았다. 확인 URL: https://api.github.com/repos/moobaek/Testing_AI_agents_for_public_use/contents/platform_all?ref=master ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/.gitmodules ; https://api.github.com/repos/moobaek/Testing_AI_agents_for_public_use/git/trees/master?recursive=1 . 저장소의 master는 접근 가능했고, 대상 X001 결과 폴더는 조회 시 404였다.

실제 프로젝트 실행 원시 데이터는 이전 내부 문서가 SSD에 있다고 명시했다. 기존 코드의 mode 1/2 및 Leipzig 실행기, 고정 설정·원시 seed별 로그, 새 DAG 코드와 실행 환경을 이 채팅에서 확보하지 못했다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

**따라서 실제 29대 paired replay는 not found / 미실행이다.** 이전 결과를 새 DAG 결과로 복사하지 않는다. 이 연구 보고서는 엔진 소스·설정·시드 결과의 신규 파일을 작성하거나 수정하지 않는다. 사용자 요청의 한 Markdown 파일만 커밋 대상으로 한다.

### 8.2 사전등록 비교안

첫 회 15개 기존 시드(9256…9270)는 이전 복귀 실험에 실제 사용된 집합이다. Q108의 원시 seed 목록과 동일하다는 직접 확인은 not found이므로, 실행 전 기존 모드1/2 봉인 시드 목록과 대조해 일치하는 경우에만 '동일 시드'라고 한다. 다르면 실제 기존 15개를 사용하고 아래 번호는 후보 집합으로 표시한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

| 요소 | 고정/변경 규약 |
|---|---|
| 판·기간 | EU-LEIPZIG, 24,780틱, 30초/틱 |
| 자원 | 트럭 29대, 동일 트랙터/트레일러, 운전자, 도크, 창고, 설비 |
| 외생 입력 | 작지 공개·BOM·수량·납기·수요·고장/교통 난수·초기 재고, 전부 동일 |
| 운송 | 기본 강제 복귀 설정 유지, 같은 적재·운전·휴식·도크 검사 |
| 장부 | 기존 닫힐 때만 지각 부과 포함 전 항목·단가 동일 |
| B0/B1/B2 | 기존 세 정책 코드 그대로, 후보 집합·폴백·동률 규칙 보존 |
| C1/C2/C3 | 동일 후보에 각각 W, CP, LAS/PAS 순위만 적용 |
| C4 | 조건부 DAG send/hold, 제한된 2투어 lookahead; 정책 인자는 검증 전 봉인 |
| C5 | C4와 동일 + 미리 정의한 상류 서비스 guard; 독립 팔 |
| 난수 관리 | 시드 내 각 팔 공통 외생 랜덤 스트림, 정책 호출 횟수 차이가 외생 사건을 바꾸지 않게 key 기반 또는 stream 분리 검증 |
| 판정 | 기존 판정 계약의 비용·정시율·법 위반·새로 막힌 작업 조항 그대로 읽어 사용. 수치 임계값 미확보 부분 not found. |

[제안] 1차는 B0,B1,B2,C2,C4,C5의 6팔×15=90판, 필요 시 C1/C3을 추가해 어떤 구성요소가 효과를 냈는지 ablation한다. 동일 시드마다 모든 팔을 실행. 이전 프로젝트 기록의 한 판 약 54초는 당시 측정이며 새 정책 실행시간은 다를 수 있다. 90×54초=4860초=81분은 단순 직렬 기초 계산량이지 이 채팅에서 실행한 시간이 아니다. 출처(기초 54초): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

재생 절차: (i) 원본 커밋/정책/설정/시드/장부 단가/법규 검사기 해시를 봉인, (ii) 로그를 별도 파일로 기록하여 행동 해시가 바뀌지 않도록 검증, (iii) 기존 B0,B1,B2를 재생해 기존 결과와 허용된 오차/해시 일치 확인, (iv) 모든 팔에 동일 외생 입력 공급, (v) C2/C4/C5의 순위·후보 상태·예상값·실제 결과를 연결, (vi) 전 지평 실행 후 seed별 짝 차이를 저장, (vii) 튜닝에 사용하지 않은 새 seed에서 재확인. 프로젝트 상태 저장/복원 및 copy-on-write 분기 틀을 이용할 수 있으나 전역 배차 변화는 일찍 분기하므로, 부분 재생이 전체 지평을 대체한다고 가정하지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 8.3 지표와 분모

| 지표 | 수식/분모 | 판정 의미 |
|---|---|---|
| 닫힌 작지 수 | N_close(H)=Σ_j1[C_j≤H] (기존 작지 범위 고정); 조립/상류/외부용 분해 | 주 효과, H 이후 종료 불포함 |
| 완료수량 | Σ_j Q_j1[C_j≤H], 실제 부분 완료 수량은 별도 | 주문 쪼개기로 지표 조작 방지 |
| OTIF | §3.1, 지평 내 due 작지 수 | 미완료는 실패 |
| 재료 부족 정지 | S_p=Σ_t1[기존 재료 부족 이벤트] [plant-tick] | 조립 A/B와 상류 C/D/E/F 별도 |
| 정지 비율 | S_p / demand-eligible plant-tick; 전체 실행틱 분모의 비율도 명시 | 서로 다른 수요 시간을 비교할 때 분모 차이 방지 |
| 최대 부족 품목 share | 기존 결손 분류의 품목 i 부족틱/분류 가능한 부족틱. 복수 원인 중복 허용이면 별도 보고 | 한 품목 쏠림과 총 부족을 구분 |
| 상류 이행 | 상류 실제 생산·하차·닫힌 작지·대기, 외부 수요 미충족 | starvation 이전 탐지 |
| 미결 나이·지각 | Σ_j min(C_j,H)-r_j 및 진단 지각 단위틱; 공개된 cohort 고정 | 선택 편향·닫힘 전용 비용 문제 확인 |
| 트럭 점유 | Σ_b h_b / (29H) 등 차량별 상호 배타 상태 합; 29×24,780=718,620 truck-tick | 처리량, 공차·도크 대기, 휴게 별도 |
| kit per truck-hour | 조립 완성 배치 수 / (실제 점유 truck-tick/120) | 1h=120틱. 전체비용과 별도 진단 |
| 법/적재 | 기존 감사기 유형별 위반·불가능 투어·정차 재검사 실패 | 신규 위반 0을 요구 |
| 정책 시간 | 후보 전체 점수 계산 wall-clock P50/P95/P99/max, fallback 수/실제 점수 시도 수 | 계산비용과 완료시간의 혼동 방지 |
| 새 막힘 | seed별 기준 대비 새로 막힌 작지 ID 집합 및 수 | 기존 판정 계약을 직접 검사 |

비율 분모가 0이면 not applicable. 최종 비용의 항별 비교는 기존 장부에 의존하고 새 진단 지표를 비용으로 합산하지 않는다. 프로젝트 자료: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

짝 차이: Y_{s,C}-Y_{s,B}를 동일 seed s에서 계산한다. n=15라면 평균 Δ_bar=(1/n)Σ_sΔ_s, 표준오차 SE=sd(Δ)/√n. 비교 방향에 따라 비용·정지는 낮을수록, 완료수·정시율은 높을수록 좋은 것으로 부호를 고정한다. 기존 연구와 같은 paired bootstrap에서는 seed index를 복원추출하여 짝 차이 평균의 2.5/97.5 분위수를 제시한다. 반복 횟수는 제안 10,000, 난수 seed 별도 봉인. 짝 표본 자체가 작으므로 점 추정과 seed별 승/무/패, 구간을 함께 표시한다. 여러 팔과 여러 지표를 탐색한 결과는 확인 검증과 구분하고, 선택에 쓰지 않은 seed로 최종 계약 판정을 한다. 기존 paired 설계 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md .

### 8.4 상류 guard, 반증 및 판정

[제안] DAG가 직접 연결된 조립 작업만 보호하면 외부 상류 수요를 희생할 수 있다. 모든 공개 상류 작지를 별도 root 또는 최종 수요로 포함한다. 각 p의 대기시간 W_wait,p를 기록하고, 예를 들어 현재 공개된 소요 대비 재고 커버가 위험한 작업과 일정 대기 한도를 넘은 ready 배송을 우선 보호한다. 커버는 이미 공개된 BOM 수요만으로 계산하고 미공개 미래 작업에 대한 가상 수요를 생성하지 않는다. 한도는 기존 계약과 훈련 seed로 정한 후 봉인한다. 정량 한도 실측 근거: not found. aging의 효과 자체도 별도 C5 팔로 평가한다. 원 아이디어(양의 서비스/기아 방지의 필요): https://amplab.cs.berkeley.edu/publication/efficient-coflow-scheduling-without-prior-knowledge/ ; https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf .

사전 판정의 최소 원칙:

- 완료작지의 기준은 B1과 B2 둘 다이며 B0도 함께 보고한다. 가장 약한 기준만 골라 승리라고 부르지 않는다. 조립 완료 개선이 없거나, 그 신뢰구간이 개선을 지지하지 못하면 각각 효과 없음/증거 부족으로 분리한다. 개선이 없다는 귀무를 기각하지 못했다고 효과가 절대 없다고 단정하지 않는다.
- 조립은 좋아졌는데 상류 정지, 상류 미결 나이 또는 외부 수요 미충족이 늘고 전체 정지·완료의 이득이 상쇄되는 경우는 starvation migration으로 판단하고 채택 보류/기각한다. 기존 '새 막힘 없음' 조항을 어기면 비용이 내려가도 채택하지 않는다.
- 장부 비용 상한, OTIF 허용 여유, 법 위반, 새로 막힌 작업은 기존 판정 계약을 그대로 적용한다. 모드 1과 같은 비용/정시율 괴리를 숨기지 않는다. 비용의 방향이 모호하면 추가 seed를 확보하는 판단은 별도다.
- C4가 계산 예산 내에서 실제 순위를 거의 바꾸지 못하고 B2처럼 대부분 폴백하면 실용성 가설을 반증한다. 호출 횟수·실제 비교 수·선택 변경 수를 각각 분모와 함께 보고한다.
- 어떤 seed에 대해서도 사후 선택적인 제외나 수요 삭제를 허용하지 않는다. 실패 로그도 포함한다.

### 8.5 현재 실제 결과 표 — 신규 측정 미확보

| 측정 (29대, 기존 동일 외생 조건) | B0 | B1 kit | B2 upstream | C2 CP | C4 DAG | C5 guard |
|---|---|---|---|---|---|---|
| 15개 동일 seed 신규 replay | not found | not found | not found | not found | not found | not found |
| seed별 기존 장부 총비용 | not found | not found | not found | not found | not found | not found |
| seed별 완료수·OTIF | not found | not found | not found | not found | not found | not found |
| 조립/상류 재료 정지 | not found | not found | not found | not found | not found | not found |
| 실제 DAG 계산 wall-clock | 해당 없음 | not found | not found | not found | not found | not found |
| 새 막힘·법규/적재 위반 | not found | not found | not found | not found | not found | not found |

§1.1에 이전 B1-B0 집계만 별도 제공했다. 그것을 여기 신규 replay로 채워 넣지 않았다. 이 미확보 항목이 현재 도입 판정의 주요 blocker다.

## 9. 구현과 계측 지침

### 9.1 최소 자료 구조

제안하는 읽기 전용 의존 노드의 필드: orderId, batchId, stageId, nodeId, inputItem, qty, src, dst, predecessorIds, state(RELEASED_READY/COMMITTED/BLOCKED/DONE), releaseTick, dueTick, observedAt, committedArrivalTick, productionRemainingTicks, stockAllocationId, estimatedLowerBoundTicks, uncertaintyFlag. 차량·화물·정차 데이터와 별도 객체로 두고 ID로 연결한다. 출발·하차·트럭 종료는 서로 다른 이벤트를 허용한다.

투어 후보에는 tourId, truckId, tractorId, trailerId, driverId, stopList, pickup/drop qty, feasible flag 및 이유, duration components, resource occupancy, actual/estimated 구분을 둔다. 혼적 노드 연결에서 같은 화물을 두 번 계산하지 않는다.

~~~text
onDispatchOpportunity(state at t):
    snapshot = releasedOrders + current stocks + committed arrivals + public resources
    candidates = unchanged_existing_feasible_tours(snapshot)
    update DAG quantities; check conservation and cycle
    for candidate in candidates:
        check per-stop load, pickup readiness, existing legal feasibility
        estimate remaining truck/dock work and downstream tails
        rank by selected experimental policy using snapshot only
        if unresolved: existing fallback + reason
    apply only one existing feasible action per free resource
    commit allocation in engine; log score separately
    recompute at completion, release, cancellation, observed delay
~~~

모델의 조건부 prediction을 엔진의 실재고·작지 종료로 쓰지 않는다. DAG 업데이트는 sidecar 계측부터 시작하여 기준판의 상태와 행동 해시가 동일함을 검증한다. 최종 실행 후보가 원 엔진에서 무효이면 점수와 관계없이 기존 폴백 처리한다. 근거: 프로젝트 계측·이어 돌리기 제약 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 9.2 계산량과 실험 예산

[유도] DAG 위상 순회 CP는 |V|개 노드와 |E|개 간선을 한 번 방문하면 O(|V|+|E|), 공간도 adjacency와 label로 O(|V|+|E|)이다. 후보 B개를 각 단순 점수로 계산해 정렬하면 O(B log B) + feature 생성 비용. 후보별 DAG 전체 재계산이면 O(B(|V|+|E|)); 두 투어의 모든 조합을 평가하면 최악 O(B²·evalCost). 이 식은 본 보고서가 제안한 알고리즘의 연산 수 유도이며 실제 런타임 수치가 아니다.

[제안] 먼저 한 투어별 CP/W 점수와 실제 폴백율을 측정한다. 두 투어 lookahead는 물리적으로 가능한 후보끼리, 사전 고정한 예산 내에서만 검사한다. 예산을 초과하면 현재 정책 또는 CP fallback을 사용하고 시도·완료·타임아웃을 따로 기록한다. 다른 팔에만 더 많은 실행시간을 허용해 놓고 순수 순위의 효과라고 결론짓지 않는다. 고정 top-K를 무조건 적용하기보다 실제 feasible 후보 및 남은 계산 예산에 따라 제한하되 평가된/누락된 후보를 계측한다. 비용 상한과 적정 p95 계산시간 수치: not found.

신경망·DRL은 현재 우선순위가 아니다. 공개 원문에서 학습의 가능성은 보고됐지만, 실제 TAKT의 이질적 정수 자원·법규·불확실 입력 및 29대 비교에서 검증된 데이터·코드가 없다. 비학습 C1/C2/C3와 단순 C4를 먼저 사용해야 학습 모델의 기여를 판별할 수 있다. https://doi.org/10.24963/ijcai.2020/458 ; https://doi.org/10.1016/j.future.2023.04.020 .

## 10. 출처 기록, 미확인 및 추천–근거 대응

### 10.1 출처 검색과 독립성

일반 웹에서 seed URL, 논문 제목·DOI, dependent coflow scheduling, DAG, weighted JCT, least attained service, public trace, Parrot/LPCAS GitHub, Varys/Aalo, 3D pickup-delivery, EU driving/weights를 교차 검색했다. 학술기관 기록·출판사 초록·저자 원문을 우선 사용했다. Parrot, MCS, Shafiee/Ghaderi, DeepWeave, POCO는 공개 PDF 텍스트를 열었으며 MCS 첫 페이지 스크린샷도 확인했다. 일부 PDF 페이지 이미지 요청은 cache miss라서 텍스트 추출로 확인한 범위에 한정했다. FGCS 전체 본문과 실행시간은 확인하지 못했다. 링크와 저자 수치는 논문 주장이지 본 연구가 원 데이터센터 실험을 독립 재실행한 결과가 아니다.

핵심 참고문헌(원문 및 서지 URL; 앞 절에서는 해당 주장에 바로 연결했다):

- Chowdhury, M.; Stoica, I. (2012). Coflow: A Networking Abstraction for Cluster Applications. ACM HotNets XI, 31–36. https://doi.org/10.1145/2390231.2390237 ; https://amplab.cs.berkeley.edu/publication/coflow-a-networking-abstraction-for-cluster-applications/ .
- Chowdhury, M.; Zhong, Y.; Stoica, I. (2014). Efficient Coflow Scheduling with Varys. ACM SIGCOMM. https://dl.acm.org/doi/10.1145/2619239.2626315 ; https://people.csail.mit.edu/alizadeh/courses/6.888/papers/varys.pdf .
- Chowdhury, M.; Stoica, I. (2015). Efficient Coflow Scheduling Without Prior Knowledge. ACM SIGCOMM, 393–406. https://doi.org/10.1145/2785956.2787480 ; https://amplab.cs.berkeley.edu/publication/efficient-coflow-scheduling-without-prior-knowledge/ .
- Tian, B.; Tian, C.; Dai, H.; Wang, B. (2018). Scheduling Coflows of Multi-stage Jobs to Minimize the Total Weighted Job Completion Time. IEEE INFOCOM. https://dawww.nju.edu.cn/__local/A/CE/CE/2C1F221E0869EA9B788E85C2BBE_96336194_571FA.pdf?e=.pdf .
- Tian, B.; Tian, C.; Wang, B.; Li, B.; He, Z.; Dai, H.; Liu, K.; Dou, W.; Chen, G. (2019). Scheduling dependent coflows to minimize the total weighted job completion time in datacenters. Computer Networks, 193–205. https://doi.org/10.1016/j.comnet.2019.05.010 .
- Shafiee, M.; Ghaderi, J. (2022). Scheduling Coflows With Dependency Graph. IEEE/ACM ToN, 30(1), 450–463. https://doi.org/10.1109/TNET.2021.3116133 ; https://par.nsf.gov/servlets/purl/10299242 .
- Li, W.; Chen, S.; Li, K.; Qi, H.; Xu, R.; Zhang, S. (2022). Efficient Online Scheduling for Coflow-Aware Machine Learning Clusters. IEEE TCC 10(4), 2564–2579. https://doi.org/10.1109/TCC.2020.3040312 ; https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf .
- Sun, P.; Guo, Z.; Wang, J.; Li, J.; Lan, J.; Hu, Y. (2020). DeepWeave: Accelerating Job Completion Time with Deep Reinforcement Learning-based Coflow Scheduling. IJCAI, 3314–3320. https://doi.org/10.24963/ijcai.2020/458 .
- Wang, X.; Shen, H. (2023). Online scheduling of coflows by attention-empowered scalable deep reinforcement learning. FGCS 146, 195–206. https://doi.org/10.1016/j.future.2023.04.020 .
- Luo, S.; Fan, P.; Xing, H.; Yu, H. (2023). Meeting Coflow Deadlines in Data Center Networks With Policy-Based Selective Completion. IEEE/ACM ToN 31(1), 178–191. https://doi.org/10.1109/TNET.2022.3187821 ; https://shouxi.name/publications/ton22-poco.pdf .
- Liu, Y.; Li, W.; Li, K.; Qi, H.; Tao, X.; Chen, S. (2016). Scheduling Dependent Coflows with Guaranteed Job Completion Time. IEEE TrustCom-BigDataSE-ISPA. https://doi.org/10.1109/TrustCom.2016.322 ; https://cic.tju.edu.cn/faculty/liwenxin/pdf/scheduling_dependent_coflows_tbi16.pdf . 이 논문은 납기와 의존관계의 함께 고려하는 2단계 휴리스틱을 제안하며, 실제 자동차 납기를 보장한다는 근거가 아니다. 정량 비교 재현: not found.
- Smith, W.E. (1956). Various optimizers for single-stage production. Naval Research Logistics Quarterly 3(1–2), 59–66. https://doi.org/10.1002/nav.3800030106 .
- Jeon, M.; Venkataraman, S.; Phanishayee, A.; Qian, J.; Xiao, W.; Yang, F. (2019). Analysis of Large-Scale Multi-Tenant GPU Clusters for DNN Training Workloads. USENIX ATC, 947–960. https://www.usenix.org/conference/atc19/presentation/jeon .
- Männel, D.; Bortfeldt, A. (2016). A hybrid algorithm for the vehicle routing problem with pickup and delivery and three-dimensional loading constraints. EJOR 254(3), 840–858. https://doi.org/10.1016/j.ejor.2016.04.016 .
- Männel, D.; Bortfeldt, A. (2018). Solving the pickup and delivery problem with three-dimensional loading constraints and reloading ban. EJOR 264(1), 119–137. https://doi.org/10.1016/j.ejor.2017.05.034 .
- Reil, S.; Bortfeldt, A.; Mönch, L. (2018). Heuristics for vehicle routing problems with backhauls, time windows, and 3D loading constraints. EJOR 266(3), 877–894. https://www.sciencedirect.com/science/article/pii/S0377221717309426 . 납품과 회수 및 시간창·적재 조건을 같이 다룬 관련 문제다.

### 10.2 결정하지 않은 것 / not found

- Leipzig 29대 실제 신규 DAG 실행 결과와 기존 정책별 원시 per-seed 결과: not found. 가장 큰 blocker.
- 기존 엔진 실행 명령, 정확한 모드 1/2 소스 해시 및 전체 판정 계약 수치: not found.
- 원 Parrot 구현, 정확한 실험 재현 trace와 공식 코드 라이선스: not found.
- Wang & Shen 전체 원문, 실제 계산시간 ms·훈련 비용·코드: not found.
- 실제 5종 자동차 조립과 의존 코플로를 결합한 독립 차량 운영 현장 재현 연구: not found.
- 실제 트랙터/트레일러 차종별 축거리·적재 물성·도크/휴게 포함 세부 제약을 이 연구에서 새로 검증한 결과: not found.
- 정확한 CP/잔량/aging/guard 임계값, 최적 점수 결합 계수: not found. 본 보고서는 고정하지 않았다.
- 합성 사례의 수치(2/3/6/1틱, 1대, 11틱, 각 품목 1개)는 독자적으로 결정한 설명용 가정이다. 실제 Leipzig의 정책과 운송시간을 추정한 값이 아니다.

### 10.3 추천과 근거 URL 대응표(마지막 판정표)

| ID | 추천 | 근거 URL (원문/공식/내부) | 적용 판정 |
|---|---|---|---|
| R1 | 다섯 필수 재료의 AND 배리어와 수량 배분 DAG를 구현 | https://doi.org/10.1145/2390231.2390237 ; https://doi.org/10.1109/TNET.2021.3116133 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md | 채택 후보(계측), 실제 개선 보류 |
| R2 | 현재 공개 작지·재고·확정 입고만 사용, 미래 후속 운송은 조건부 | https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md | 정보 누출 금지, 평가 |
| R3 | 가중 잔량(WSPT-like)과 CP를 각각 시험, 전체 JCT 및 장부의 구분 | https://doi.org/10.1002/nav.3800030106 ; https://dawww.nju.edu.cn/__local/A/CE/CE/2C1F221E0869EA9B788E85C2BBE_96336194_571FA.pdf?e=.pdf ; https://par.nsf.gov/servlets/purl/10299242 | 휴리스틱, 보장 없음 |
| R4 | LAS/PAS를 비학습 대조군으로 두고 상류/외부 기아 guard 별도 시험 | https://amplab.cs.berkeley.edu/publication/efficient-coflow-scheduling-without-prior-knowledge/ ; https://doi.org/10.1109/TCC.2020.3040312 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md | 새 가설, 독립 팔 |
| R5 | 두 투어의 send/hold 조건부 비교로 생산 중첩과 잘못된 우선순위 검증 | https://dawww.nju.edu.cn/__local/A/CE/CE/2C1F221E0869EA9B788E85C2BBE_96336194_571FA.pdf?e=.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; 본 보고서 §7 합성 실행 | 합성 성공 및 반례 확인, 실판 보류 |
| R6 | 기존 투어 생성기·정차 적재·운전 법규를 순위보다 우선 | https://doi.org/10.1016/j.ejor.2017.05.034 ; https://developers.google.com/optimization/routing/pickup_delivery ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX%3A31996L0053 | 필수 제약, 변경 금지 |
| R7 | POCO식 부분 완료를 5종 필수 조립에 사용하지 않음 | https://doi.org/10.1109/TNET.2022.3187821 ; https://shouxi.name/publications/ton22-poco.pdf | 제외 |
| R8 | 공개 benchmark와 Varys/Aalo를 논리 baseline/생성기 참고에 이용 | https://github.com/coflow/coflow-benchmark ; https://github.com/coflow/coflowsim ; https://github.com/coflow/varys ; https://github.com/coflow/aalo ; https://github.com/msr-fiddle/philly-traces | 다운로드·빌드·라이선스 검토 필요, 자동차 trace 아님 |
| R9 | DRL 이전에 결정론적 정책 및 비용·wall-clock 검증 | https://doi.org/10.24963/ijcai.2020/458 ; https://doi.org/10.1016/j.future.2023.04.020 ; https://dawww.nju.edu.cn/__local/A/CE/CE/2C1F221E0869EA9B788E85C2BBE_96336194_571FA.pdf?e=.pdf | 우선순위: 비학습부터 |
| R10 | 29대·동일 시드·장부·수요·법규를 봉인하고 B1/B2와 신규 비교 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md | **미실행 / not found. 채택 보류** |
| R11 | 조립 완료 증가만으로 채택하지 말고 상류 정지·외부 수요·새 막힘·기존 장부를 함께 판정 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 본 보고서 §7 반례 | 반증 기준으로 사용 |
