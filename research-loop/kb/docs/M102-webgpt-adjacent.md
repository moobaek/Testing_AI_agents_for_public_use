---
id: M102-webgpt-adjacent
question_id: M102
domain: manufacturing-processes
source: webgpt-adjacent
title: 최종 조립의 체결 작업량과 재작업
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_FINAL_ASSEMBLY 행의 공정 모델·실측 연결 한계
---
# M102 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M102 — 불완전 체결 재작업 시간 축약 모델: 이웃 분야에서 가져올 것과 가져오지 말아야 할 것

조사 기준일: 2026-11-29. 범위: 최종 조립 중 나사·볼트·너트 등의 누락/불충분 체결과 이에 따른 복구 작업. 배터리, 금속 제품, 코팅 제품, 일반 조립·핸들링 라인을 갖는 공장 시뮬레이터를 대상으로 한다. Deep Research를 사용하지 않고 일반 채팅에서 웹 검색을 수행하였다.

## 0. 결론과 기존 보고서 대비 차이

기존 일반 조사 원문을 GitHub 플러그인으로 읽었다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M102/webgpt.md (읽은 blob SHA 32bfe043c417a80a540e148aa7a508b72320cf2b). 기존의 조인트별 조건부 성공확률, 유한 재작업 루프, 실측 시간분포, 토크-축력 관계, ISO 공구 시험, PyScrew/AURSAD 자료 조사는 재수록하지 않는다. 이 보고서는 그 구조를 부정하거나 대체하는 것이 아니라 다음의 추가 설계 결정을 위한 독립 시각이다.

**권고: 조인트 상태 모형의 상부에 실패 단계별 복구 정책과 공유자원 큐를 결합한 계층형 사건-보상 모델을 채택하고, 계측·보류 검증은 객체 중심 이벤트 로그로 통일한다.** 공구 이상 검출, 실제 결합 적합성, 복구 선택, 복구 성공, 작업시간, 대기시간을 독립 변수로 구분한다. 2026년 배터리 하우징 로봇 체결 연구에서 나사 누락 검출 AUROC가 0.52인 반면 일부 다른 이상에서는 0.96을 넘었다. 검출 신호를 완전 체결 보증이나 재작업 성공률로 바꿀 수 없다는 직접적인 새 근거다. 출처: Grambow et al. (2026), IEEE Robotics and Automation Letters 11(4), 4737–4744, https://doi.org/10.1109/LRA.2026.3664647 ; 저자 공개 전문 §V-B https://arxiv.org/html/2509.26308 .

| 관점 | 전이할 방법 | 전이하지 않을 것 |
|---|---|---|
| 로봇 제어/조립·분해 | 단계별 실패, 시작 전 조건/종료 후 효과, 복구 행동 단위 | 로봇 시험 성공률을 실제 양산 불량률 또는 축력으로 사용 |
| 운영연구/대기행렬 | 수리 작업의 자원 점유 및 수리셀 병목, 분포의 2차 모멘트 | 모든 재작업을 정상 작업시간에 평균 상수로 더하기 |
| 공정 마이닝 | 제품·조인트·공구·수리 이벤트를 객체 관계로 연결, 재방문 원인 구분 | 활동명 반복을 자동으로 재작업이라고 판정 |
| 의학 통계/신뢰성 | 경쟁 종료 사건 및 우측 절단, 상태 점유시간 | 폐기·격리를 단순 미관측으로 취급, 임상 계수 전용 |
| 기계학습/예측 | 가벼운 파형 특징, 진행 중 남은 시간, 예측구간과 범위 밖 기권 | AUROC를 실제 복구율로 사용, 미래 파형을 사전 예측 입력에 사용 |
| 경제학/인과 추론 | 비교 가능한 조치만 비교, 승인된 정책 내 비용·위험 최적화 | 관측 상관을 속도·토크 조정 효과로 단정 |

근거 및 전이 한계는 아래 각 절에 연결한다. 위 표의 설계 결정은 본 연구의 제안이다. 확립된 수학/표준화된 형식, 사례 관측, 연구 단계 및 미확인을 구분한다. not found는 이번 공개 웹 조사에서 확인하지 못했다는 의미이며 존재하지 않는다는 증명이 아니다.

### 0.1 조사 방법 및 가정

검색 범위는 2021~2026년 closed-loop production rework queue, object-centric event log, TV assembly process mining, robotic contact-rich assembly and recovery, screwing anomaly monitoring, competing risks, remaining time prediction, conformal prediction, causal policy learning, digital twin credibility 등이다. 기존 보고서에 없던 자료를 우선했다. 로봇 분야 공개 전문(arXiv HTML), 데이터 저장소 메타데이터 및 스키마, NIST 공식 페이지, 학술지 본문/초록, 표준 프로젝트 페이지를 교차 확인했다. Zhou & Zha 논문은 출판사 초록까지만, REBOOT는 저자 페이지와 프리프린트 초록까지, TV-ALP는 저자 README와 논문 색인/저자 공개 사본 일부까지 확인했다. 원자료 전체 다운로드·실험 실행·외부 공장 검증은 수행하지 않았다. 접근 제한을 수치로 메우지 않는다.

가정: 각 제품에 물리적 ID와 필수 조인트 목록이 있으며 승인된 수리 방법이 기록된다. 모델은 생산 계획 및 공정 시뮬레이션용이지 안전 중요 체결의 출하 인증이나 실시간 로봇 토크 제어기가 아니다. 최종 조립 시뮬레이터의 틱 크기는 미제공이므로 내부 물리 시간 단위는 초(s), 외부 틱은 설정값 Δt[s]로 둔다. 자료에 없는 허용치는 현장 의사결정자가 정한다.

## 1. (a) 공정 경계: 로봇 벤치마크와 객체 중심 공정 마이닝

### 1.1 제품이 아니라 행동과 상태도 계측한다

Kimble, Falco, Messina, Van Wyk, Sun, Shibata, Uemura, Yokokohji (2020), IEEE Robotics and Automation Letters 5(2), *Benchmarking Protocols for Evaluating Small Parts Robotic Assembly Systems*, https://doi.org/10.1109/LRA.2020.2965869 ; 공개 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC7537423/ 는 소형 부품 조립/분해의 완료시간과 성공을 별개로 계측한다. NIST의 시험판은 너트 나사 결합과 삽입/커넥터를 다룬다. 2022년 후속 연구 Kenny Kimble, Justin Albrecht, Megan Zimmerman, Joseph Falco, Frontiers in Robotics and AI, *Performance Measures to Benchmark the Grasping, Manipulation and Assembly of Deformable Objects Typical to Manufacturing Applications*, https://doi.org/10.3389/frobt.2022.999348 ; https://www.nist.gov/publications/performance-measures-benchmark-grasping-manipulation-and-assembly-deformable-objects 는 케이블·벨트 등 유연 부품까지 벤치마크하고 사람 작업과의 시간 비교법을 제시한다. 시험판 재현용 CAD 및 절차는 https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly 에서 제공된다. 이 벤치마크는 표준화된 시험 조건을 마련하는 참고이지, 체결 수리 시간이 얼마라는 계수 출처는 아니다.

2025년 Daniel Sliwowski, Shail Jadav, Sergej Stanovcic, Jędrzej Orbik, Johannes Heidersberger, Dongheui Lee, Robotics: Science and Systems (RSS 2025), *Demonstrating REASSEMBLE: A Multimodal Dataset for Contact-rich Robotic Assembly and Disassembly*, https://tuwien-asl.github.io/REASSEMBLE_page/ ; 확장 전문 https://arxiv.org/html/2502.05086 , §III–IV 및 Figs. 4–5는 조립·분해 행동의 구간과 성공/실패를 센서 이력에 연결한다. 2026년 Nana Yaw Owusu Ofori-Ampofo, Samira Ebrahimi Kahou, Joseph Thekinen, arXiv preprint *REBOOT: From Failure to Recovery – A Dataset and Benchmark for Precision Assembly*, https://arxiv.org/abs/2609.22591 ; https://nanayawoa.github.io/REBOOT/ 는 정상 행동과 실패에서 회복하는 별도 궤적을 단계 수준으로 연결한다. 후자는 동료심사 확정 논문으로 취급하지 않는다.

전이 제안: 단일 조인트 체결을 접근/공급, 위치 맞춤, 나사 물림, 구동, 정지, 독립 검사로 분해하되 실제 승인 공정과 대조하여 단계 수를 선택한다. 복구는 그 실패 단계와 원인에 맞춰 재정렬, 새 나사 공급, 해체 후 교체, 승인 재체결, 독립 검사, 격리/폐기로 분기한다. 나사 누락은 유효 토크 파형이 아예 없을 수 있으므로 위치별 작업 계획 및 독립 존재 확인이 필수다. 범위: 제품 입장부터 최종 출구/격리까지, 외부 수리셀에 보내더라도 같은 제품 ID를 유지한다. 장기 풀림·피로·용접·접착은 이 모형의 외부다. 플러그 삽입에서 검증된 단계 분해는 전이할 수 있으나 전기 커넥터의 삽입 간극이나 나사 결합 강도는 서로 전용할 수 없다.

### 1.2 OCEL 2.0 계측 모델

Berti, Koren, Adams, Park, Knopp, Graves, Rafiei, Liß, Tacke Genannt Unterberg, Zhang, Schwanen, Pegoraro, van der Aalst (2024), arXiv:2403.01975, *OCEL (Object-Centric Event Log) 2.0 Specification*, https://arxiv.org/abs/2403.01975 ; 공식 규격 https://www.ocel-standard.org/ ; https://ocel-standard.org/specification/overview/ . 객체별 변화 속성, 객체-객체/이벤트-객체 관계와 역할, JSON/XML/SQLite 교환 형식을 지원한다. 여기서 OCEL은 연구자 주도 로그 교환 규격이며 ISO 공구 교정 규격이 아니다. 기존 OPC UA 체결 정보 모델을 센서 입력 어댑터로 유지하고 OCEL을 분석/이력 교환 계층으로 적용하는 것이 본 보고서의 제안이다.

| 객체 | 식별자와 필수 데이터 | 관측 단위 |
|---|---|---|
| Unit | unit_id, BOM revision, 제품 변형, 입장/최종 출구, 처분 | 제품/개 |
| JointPosition | joint_id, unit_id, 필수 여부, 설계 허용범위, 위치 | 필수 위치/제품 |
| Attempt | attempt_id, joint_id, 이전 attempt, 최초/복구/계획 다단계 구분, 레시피, 시작/종료 | s/시도 |
| Tool / Fixture / Operator | 자원 ID, 이용 가능 시간, 마모/교정 상태, recipe_id | 자원별 s |
| Trace | trace_id, attempt_id, torque, angle, 시간, 전력·공압 등 | N·m, rad, s, W, Pa |
| Inspection | inspection_id, joint_id, 방법, 관측치와 불확도, 판정/미판정 | N, mm 또는 제품별 단위 |
| ReworkJob | job_id, 실패 원인, 복구 행동, 승인/큐 진입/시작/종료/검사, 소모품 | s/수리건, 개/수리건 |
| StationVisit | visit_id, station_id, unit_id, 도착/점유/방출/출구 | s/방문 |

동일 이벤트는 제품, 조인트, 시도, 공구 및 작업자 객체를 동시에 참조한다. 예: attempt_finish 이벤트에 unit=subject, joint=target, tool=instrument, attempt=result_of 역할을 붙인다. 필수 위치 목록 J_i는 BOM과 연결하고 n_i=|J_i| [조인트/제품]. 이 n_i는 관측된 공구 트리거 수가 아니다. 한 나사의 다단계 동작과 서로 다른 나사에 대한 시도를 구분해야 누락과 중복을 찾을 수 있다. 로그 무결성 테스트: 시도 종료에 대응 시작이 있는지, 자원 점유가 실제 병렬 정책과 맞는지, 출구에서 필수 위치가 승인되었는지, 누락/중복/시계 역행을 검출한다. 이 스키마는 제안이며 OCEL이 데이터 품질을 자동으로 보증하지 않는다.

### 1.3 시간 및 에너지의 공통 원장

다음은 조작적 정의 및 차원에서 유도한다. 기준: 위 NIST 완료시간 측정법, OCEL 규격. 정상 및 실패에 따라 구간 길이가 달라지므로 모든 활동에 시작·종료 및 구간 종류를 둔다.

$$
d_e=t_{e,end}-t_{e,start}\ [s],\quad C_i=t_{i,exit}-t_{i,entry}\ [s/제품].
$$

제품 i의 재작업 활동 집합을 R_i, 재작업 관련 대기 구간 집합을 W_i라 한다. 겹치지 않는 구간의 합은 경과시간, 중첩 가능하면 구간 합집합의 길이로 경과시간을 계산한다. 예를 들어 두 사람이 20 s 동시에 작업하면 20 s 경과시간과 40 인·s의 노동 부하는 다르다.

$$
B_{i,r}=\sum_{e\in R_i:r(e)=r} d_e,\quad
D_i^R=\left|\bigcup_{e\in R_i}[t_{e,start},t_{e,end}]\right|,\quad
W_i^R=\left|\bigcup_{e\in W_i}[t_{e,start},t_{e,end}]\right|.
$$

B_{i,r}는 자원 r 점유시간 [자원·s/제품], D_i^R과 W_i^R은 제품 재작업 능동 및 대기 경과시간 [s/제품]. 동일 활동의 다중 자원 관계는 각각의 자원 원장에 기록하되 제품 경과시간에 중복 계상하지 않는다. 처음 체결을 정상 경로 비용에 포함하고 실패 후 추가 작업만 재작업으로 분류한다. 일반적으로 C_i의 증가량과 D_i^R은 동일하지 않다(조기 실패로 정상 작업이 일부 생략될 수 있음).

$$
E_{i,r}=\sum_{e:r(e)=r}\int_{t_{e,start}}^{t_{e,end}}P_r(t)dt,\quad
W_{mech}=\int T(t)d\theta(t),\quad V_{air}=\int Q_{air}(t)dt.
$$

P_r 전기전력 [W], E 전기에너지 [J], T 체결축 토크 [N·m], θ [rad], Q_air [m³/s, 기준 압력·온도 명시], V_air [m³]. 위 식은 에너지/체적 정의이며 전력 자체를 축력이나 성공률로 바꾸는 물리 법칙은 아니다. 유틸리티 계측 경계의 객체 관계화에 대한 별도 사례는 Heinisch/Graves의 sOCEL 힌지 시뮬레이션, https://www.ocel-standard.org/event-logs/simulations/hinge/ ; https://zenodo.org/records/24331838 . 합성 사례라서 실제 전력·수리시간 계수로 전용 금지.

시간 계측 권고: 원시 timestamp와 공통 시계 변환, 오프셋·드리프트, 기록 지연, 누락 플래그, 분해능을 분리한다. 독립 교정 기록을 trace의 교정 ID에 연결한다. 가령 두 시간 계측의 오차가 독립이면 u_d²=u_end²+u_start², 공통 시계면 공분산 −2cov 항을 추가한다(단위 s², 차분의 분산 항등식). 실제 대상 체결 공구·MES 시간 불확도: not found. 참고 측정불확도 기본 규격은 기존 보고서에서 사용한 JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E .

## 2. (b) 축약 지배식: 로봇 제어, 의학 통계, 운영연구의 결합

### 2.1 조건부 단계 성공 및 실패 분류

로봇 분야의 행동 단계별 성공 관측을 제품별 필수 조인트와 연결한다. 조인트 j의 최초 시도에서 단계 l을 완료할 조건부 확률을 s_{jl}(x,H)=Pr(단계 l 통과 | 이전 단계 통과, 사전 설정 x, 이력 H)로 정의한다. 모든 확률은 무차원 [0,1]. 최초 평가 통과의 체인룰:

$$
p_{j,1}=\prod_{l=1}^{L_j}s_{jl},\qquad
f_{jl}=(1-s_{jl})\prod_{k<l}s_{jk}.
$$

f_{jl}은 첫 실패 단계가 l일 확률. 모든 단계가 필수이며 최초 실패에서 경로가 종료하는 경우에 한한다. 단계 실패 후 다음 단계도 진행하는 정책은 분기 그래프로 처리한다. 제품 FPY는 필수 위치 전체가 최초 승인 경로에서 합격할 확률이다. 조인트 간 독립 조건이 있으면 ∏p_{j,1}; 없으면 앞선 조인트 합격과 공통 상태를 조건으로 한 체인룰 또는 제품 직접 추정치를 쓴다. n_i=0인 비체결 제품은 체결 FPY 모집단에서 별도 제외한다.

관측 지표:

$$
FPY_{unit}=\frac{N_{\text{최초 평가에서 전 조인트 합격}}}{N_{\text{최초 평가 완료 제품}}},\quad
p_{g,a}=\frac{N_{\text{승인 복구 성공, 층 g, 시도 a}}}{N_{\text{결과 확인된 복구 시도, 층 g, 시도 a}}}.
$$

미평가/미완료 및 격리 건수를 함께 보고한다. 최초 승인과 최종 합격은 분리한다. g는 실패 원인/단계, 레시피, 공구 및 복구 종류를 의미한다. 수리 성공률은 도달한 승인 복구 시도가 분모이며 인위 주입한 이상 개수가 아니다. 독립적인 제품 합격 검사 없이는 controller OK에 대한 확률로 명명한다. 이 식의 출처는 조건부확률 항등식 및 본 연구의 전이 설계이며 단계 분해 근거는 https://arxiv.org/html/2502.05086 ; https://arxiv.org/abs/2609.22591 .

### 2.2 시간 진행과 경쟁 종료 사건: 의료 생존분석에서 전이

Therneau, Crowson, Atkinson (2024), R survivalVignettes 공식 튜토리얼 *Competing Risks and Multistate Models*, https://cran.r-project.org/web/packages/survivalVignettes/vignettes/tutorial.html 은 중간 상태 및 서로 다른 종료 사건을 분리하고 Aalen–Johansen 추정으로 시간별 상태확률을 계산하는 예를 제공한다. 치료/질병 계수는 제조로 전용하지 않는다. 이 접근은 기존 준마르코프 모형에 유한 관측창과 폐기/격리 경쟁 위험을 추가하는 통계적 추정 방법이다.

재작업 상태 s에 들어간 후 체류시간 kΔt일 때 가능한 다음 상태 v에 대한 이산 원인별 hazard를

$$
h_{sv}(k|x,H)=\Pr(\text{다음 틱 구간에 }s\to v\mid\text{구간 시작 시 }s\text{에 남음},x,H)
$$

로 정의한다. h는 구간당 확률, Σ_v h≤1. v는 성공 승인, 재시도, 교체, 격리/폐기 등 정책상 상호배타적인 다음 사건이다. k는 정수, Δt는 s/틱. 원인별 횟수 d_{sv,k} [건], 해당 상태·경과시간·조건 층에서 구간 시작 시 관측 위험집합 n_{s,k} [건]이면, 관측이 완전한 구간의 단순 추정치는 \hat h=d/n. 중간 구간 절단 및 정보성 절단이면 시간위험집합을 엄밀히 재구성하거나 보류한다. 동일 제품의 반복 시도는 군집으로 처리한다.

$$
S_s(k)=\prod_{l=0}^{k-1}\left(1-\sum_v h_{sv}(l)\right),\quad
F_{sv}(K)=\sum_{k=0}^{K-1}S_s(k)h_{sv}(k),\quad
E[\min(D_s,K\Delta t)]=\Delta t\sum_{k=0}^{K-1}S_s(k).
$$

S_s는 k번째 구간 시작까지 체류할 확률, F는 K틱 내 첫 이탈 사건 v의 누적발생확률, D_s는 상태 이탈까지의 시간[s]. 마지막 식은 비음수 이산 시간의 꼬리합 항등식이다. 구간 끝에서 이탈한다는 시간 규약을 쓴다. 실제 연속 시각을 저장할 수 있으면 구간 내 이벤트 시각을 보존한다. 다상태 전체에서는 상태 점유 확률 P(X(t)=s)의 적분이 제한 평균 점유시간이다. 모든 제품 처분을 추적할 수 없다면 H시점까지 실제 누적 재작업 시간과 아직 열린 작업량을 둘 다 보고한다. 폐기품을 성공과 무관한 검열로 처리해 1−KM을 복구 성공확률이라고 하면 경쟁 위험이 누락된다. 튜토리얼 §1.1 Figs.1.2–1.4가 이 문제를 보여준다(https://cran.r-project.org/web/packages/survivalVignettes/vignettes/tutorial.html).

실제 모형에서는 타이머를 사용하거나 이 hazard로 단계 시간을 샘플링한다. 확률을 임의로 매 틱 반복 적용하지 않는다. 연속시간 상수 hazard λ[s⁻¹]를 별도로 가정할 때만 p(Δt)=1−exp(−λΔt)가 성립한다. 시도 완료 시의 합격확률과 시간당 hazard는 서로 다른 파라미터이다. 동일 조인트의 재시도에 따라 손상/마모가 바뀌면 이력 a, 부품 교체 여부를 상태로 추가한다. 제조 대상의 실측 h(k), 원인별 hazard 범위 및 절단 메커니즘: not found.

### 2.3 실패 단계별 복구 정책 및 보상

복구 허용 행동 집합 A(s) 안에서 a를 선택한다. P(s'|s,a,x)는 상태전이확률, μ(s,a,x)는 행동 시간 평균 [s/회], ν(s,a,x)는 추가 자원시간 평균 [자원·s/회], e(s,a,x)는 에너지 [J/회]. a는 재정렬, 승인 재체결, 교체, 검사, 격리 등. 조치가 끝나도 성공하지 않을 수 있고 정상 경로의 어느 단계로 돌아가는지 명시한다.

$$
V^\pi(s)=\sum_{a\in A(s)}\pi(a|s)
\left[\mu(s,a,x)+\sum_{s'}P(s'|s,a,x)V^\pi(s')\right].
$$

V^\pi는 고정 정책 π 하의 기대 추가 시간 [s], 흡수 상태 V=0. 재작업 보상만 구할 때 μ는 재작업 활동 외에는 0으로 둔다. 유한 횟수/흡수 조건이 없으면 기대값이 무한할 수 있다. 복구 행동의 성공과 소요시간을 별도로 계측한다. 이 식은 기존 재작업 루프의 행동 조건부 확장으로, 복구 시연을 실패 단계에 대응시키는 REBOOT 연구를 참고한 본 보고서의 수학적 제안이다. https://nanayawoa.github.io/REBOOT/ ; https://arxiv.org/html/2502.05086 . 실제 π나 P를 외부 시험 성공률로 대입하지 않는다.

### 2.4 공유 수리셀: 운영연구 모델

Binghai Zhou, Wenfei Zha (온라인 2023, 권호 2024), Proceedings of the Institution of Mechanical Engineers, Part E: Journal of Process Mechanical Engineering 238(5), *Performance evaluation and optimization model for closed-loop production lines considering preventive maintenance and rework process*, https://doi.org/10.1177/09544089231160514 는 열화에 따른 품질 및 재작업과 예방정비를 닫힌 생산라인 모델에 결합했다. 출판사 초록에서 두 기계-한 버퍼 분해와 수치실험을 확인했으나 전문 접근 제한으로 계수 및 오차 검증은 not found. S. Karpagam, R. Lokesh (2025), *A two-stage bulk-service queueing model with rework, closedown and multiple vacations*, Mathematics in Applied Sciences and Engineering, https://doi.org/10.5206/mase/22276 는 직물 배치 서비스, 검사, 재작업, 서버 휴지의 확률적 모델을 제시한다. 배치 직물의 계수나 서비스 정책은 나사 체결 셀에 전용하지 않는다.

단일 수리자, 비선점 FIFO, 동일 시간축을 가정하는 가장 작은 사건 큐는 다음과 같이 직접 계산된다.

$$
b_i=\max(a_i,c_{i-1}),\quad c_i=b_i+S_i,\quad w_i=b_i-a_i.
$$

a_i는 i번째 수리 요청 도착, b_i는 실제 수리 시작, c_i는 수리 종료 [s 절대 시간], S_i는 능동 서비스 [s/건], w_i는 대기 [s/건]. 처음 서버가 비어 있으면 c_0≤a_1. 재시도는 별도의 요청인지 서버 점유를 유지하는지 정책에 따라 결정한다. 다중 수리자·전용 공구·우선순위·휴지·유한 버퍼이면 자원 가용시각과 제약을 별도 사건으로 구현한다.

안정 정상상태 M/G/1(포아송 도착, 독립 동일분포 서비스, 무한 버퍼, FIFO, 단일 서버)의 고전식:

$$
\rho=\lambda_R E[S],\qquad E[W_q]=\frac{\lambda_R E[S^2]}{2(1-\rho)},\quad \rho<1 .
$$

λ_R [건/s], E[S] [s/건], E[S²] [s²], ρ 무차원, W_q [s/건]. 출처: Stanford EE384X 강의자료 *The M/G/1 Queue and the Pollaczek-Khinchine Formula*, https://web.stanford.edu/class/ee384x/EE384X/handouts/H10.pdf ; 수리 적용은 본 보고서의 전이 제안이다. 고정 택트, 공통 고장 집중, 우선순위, 자원 차단, 교대 정지, 유한 지평에는 해당 정상상태 식을 진실값으로 쓰지 않는다. 시뮬레이터 회귀 테스트용 해석적 기준만 된다.

가상 민감도 예시(실측 아님): λ_R=0.01 건/s, E[S]=60 s이면 ρ=0.6. S가 고정 60 s이면 E[W_q]=45 s, 동일 평균의 지수분포이면 E[W_q]=90 s. 평균 수리시간이 같아도 서비스 분포의 2차 모멘트가 다르면 대기시간이 달라진다. 실제 수리 도착률과 서비스 분포: not found. 평균 R을 공정에 단순 합산하면 이 차이가 사라진다. 도착률 자체도 공구의 공통 고장이나 판정 정책 변화에 따라 달라질 수 있으므로 재작업 요청의 타임스탬프를 별도로 저장한다.

## 3. (c) 최근 실험의 수치, 조건, 전이 한계

### 3.1 2021~2026년 새 증거와 해석

| 발표/자료 | 공개 수치 및 분모·조건 | 이용 가능한 범위 / 전용 금지 | 출처 |
|---|---|---|---|
| Grambow et al. (2026), IEEE RA-L, Table II, §IV-A2 | 자동차 배터리 하우징 체결 로봇 시험; 정상 140 run, 인위 이상 40 run, 정상 평균 run 시간 17.2 s, 표의 duration variance 0.1 (분산 정의상 s², 원문 표기 [s]는 차원상 주의), 신호 500 Hz | run 시간은 픽업·위치·체결을 포함하는 시험 경계, 수리시간이나 전체 배터리 조립 사이클 아님 | https://arxiv.org/html/2509.26308 ; https://doi.org/10.1109/LRA.2026.3664647 |
| 같은 연구 §V-B, Table IV | 나사 구멍 막힘/드라이버 위치 오류 AUROC 각각 >0.96, 나사산 누락 0.84, 나사 누락 0.52 | 실험 이상 검출 성능, 실제 불량률·고정 threshold의 검출률·복구 성공률 아님 | https://arxiv.org/html/2509.26308 |
| 같은 연구 Table II 및 §V-B | 커넥터 삽입 정상 20 run/이상 50 run, 평균 43.1 s; 연마 정상 30 run/이상 50 run, 평균 39.0 s; 표면 거칠기 AUROC 최대 0.27로 보고 | 동일 계열 알고리즘도 접촉 방식·신호에 따라 실패. 체결용 계수로 전용 금지 | https://arxiv.org/html/2509.26308 |
| Sliwowski et al. (2025), RSS/확장 프리프린트 | 17 물체, 4 행동 종류, 총 4,551 시연 중 4,035 성공, 총 781분; §IV-A 행동-물체 조합당 55~86회 | 균형 설계 로봇 벤치마크. 4,035/4,551은 해당 시연 집계이지 양산 FPY 아님 | https://arxiv.org/html/2502.05086 ; https://tuwien-asl.github.io/REASSEMBLE_page/ |
| Ofori-Ampofo et al. (2026), arXiv preprint REBOOT | 18 설치/분해 작업, 2,160 시연 중 정상 전문가 1,080 및 복구 1,080; 30 Hz RGB-D 등. 저자 사이트의 M12 체결 대상 engagement clearance 0.70 mm, 다른 삽입 대상으로 0~2.73 mm | 의도적인 복구 데이터 구성, 50%는 실제 실패율 아님. 간극은 해당 벤치마크의 기계적 조건이며 나사산 공차/축력 허용치가 아님 | https://arxiv.org/abs/2609.22591 ; https://nanayawoa.github.io/REBOOT/ |
| Botelho et al. (2026), Journal of Intelligent Manufacturing | 생산지시 실로그 43 제품종, 31 활동, 4,543 이벤트, 상위 3종 2,586 이벤트. 혼합 예측 방법은 해당 3종에서 MAE 최대 12% 개선 보고 | 생산지시 남은 시간 예측의 사례. 제품별 체결 불량이나 복구 모델의 개선율 아님 | https://doi.org/10.1007/s10845-026-02792-9 |
| Trna/Hanzlik 학부 연구 동반 공개 자료 (2024), Czech Technical University/Zenodo | 소형 자동차 모형 휠 타이어-림 삽입 524개 힘/토크 시계열, 0.004 s 간격, 6일에 걸쳐 4개씩 배치 조립 | 동일 원리의 센서-성공 짝 자료, 실제 볼트 축력 또는 수리시간 아님 | https://zenodo.org/records/13641620 |

2026년 Grambow 논문 저자: Niklas Grambow, Lisa-Marie Fenner, Felipe Kempkes, Philip Hotz, Dingyuan Wan, Jörg Krüger, Kevin Haninger. 출판 DOI와 프리프린트는 같은 연구이므로 독립 복제로 세지 않는다. 논문 §III-D와 §V는 작업별 학습/threshold 설정, 검출 지연 및 유형별 성능 차이를 보여준다. 즉 공통 구조가 있다는 것은 **동일 학습 가중치·동일 임계값이 모든 공정에 통한다**는 의미가 아니다. 실제 나사축 토크 또는 독립 제품 적합성 표지와 이 검출 결과의 교차표는 not found. 이 연구에서 알고리즘 성능이 높은 이상 유형만 취합하여 재작업 수요를 예측하면 누락 유형의 위험을 놓칠 수 있다.

### 3.2 계수 범위에 대한 엄격한 결론

| 대상 파라미터 | 단위 | 이웃 분야 공개 근거 | 우리 모델에 사용할 수 있는 값 |
|---|---|---|---|
| 단계별 최초 통과 s_{jl} | 확률 | REASSEMBLE/REBOOT의 행동 성공 주석 | 대상 조인트/작업자의 실측 범위 not found |
| 복구 전이 P(s'|s,a,x) | 확률 | REBOOT의 실패-회복 사례 구성 | 승인 수리 정책하 모집단 전이확률 not found |
| 능동 수리 μ, 분산, 꼬리 | s/회, s² | 2026 배터리 연구의 정상 run 평균·분산은 공개 | 재작업 시작/종료와 대응되는 범위 not found |
| 독립 누락 검출 Se/Sp | 확률 | 2026 배터리 연구의 유형별 AUROC | 현장 임계값에서 참 결함 대비 Se/Sp not found |
| 마모, 토크, 속도, 전력·공압의 인과 효과 | 설정 단위당 확률/시간 변화 | 이웃 분야의 인과 정책학습 방법 | 전이 가능한 수치 계수 not found |
| 계측 불확도 U_T, U_d, U_F | N·m, s, N | REASSEMBLE §III-B의 센서 자세별 교정 절차 | 원시 체결 자료와 짝지어진 추적 가능한 수치 not found |
| 수리셀 λ_R와 S | 건/s, s/건 | 대기행렬 해석 모델 | 대상공장 범위 not found |

위 표의 출처: https://arxiv.org/html/2509.26308 ; https://arxiv.org/html/2502.05086 ; https://nanayawoa.github.io/REBOOT/ ; https://doi.org/10.1177/09544089231160514 ; https://doi.org/10.3982/ECTA15732 . 확률 [0,1]은 정의역일 뿐 경험적 범위가 아니다. 기존 보고서의 토크 물리/공구 시험 범위 및 재작업 시간 사례는 기존 보고서 참조. 이웃 분야에서 찾은 정상 run 17.2 s를 기존 보고서의 30/90 s 재작업 민감도 사례와 합쳐 범위로 주장하지 않는다.

### 3.3 적용 영역: 언제 더 복잡하게 해야 하는가

정량 적용 한계는 공구 종류, 조인트 형상, 재료·윤활·온도, 레시피, 교정 범위, 작업자/로봇 제어 방식, 자원 정책의 조합으로 명시한다. 공통 계수의 연속 유효 영역은 not found. 다음은 구현 시 적용하는 제안 판정 규칙이다.

| 조건 | 작은 모델의 처리 | 실패 시 확장 |
|---|---|---|
| 레시피·부품·검사 방법이 검증 영역 내부 | 단계/원인별 층별 확률과 시간분포 | 범위 밖이면 unknown, 새 층 교정 |
| 누락 등 파형이 없는 이상 | 필수 위치 목록과 독립 존재/완료 확인 | 파형 검출기 단독 모델 금지; 별도 센서 관측 모형 |
| 같은 작업자·공구가 여러 제품에 영향 | 공구 열화/교대 공통 상태 | 군집 확률/공통 고장 발생 모델 |
| 지그/공구 공유, 동시 수리, 버퍼 제한 | 실제 자원 사건 큐 | 해석적 M/G/1 근사 폐기 |
| 체결 순서에 따른 다른 조인트의 상태 변화 | 상호 영향이 작을 때 독립/조건부 모형 | 순서 및 기구 상태/강성 모델 필요; 보편 한계 not found |
| 파형 센서 고장, timestamp 손실 | unknown 및 계측품질 플래그 | 독립 검사/재계측, 임의 보간값으로 출하 승인 금지 |
| 복구 후 나사산/부품 물성 변화 | 승인된 수리 행동만 시뮬레이션 | 교체/격리/폐기; 임의 무한 재시도 금지 |

근거: 다중 작업 검출 성능/실패 유형 https://arxiv.org/html/2509.26308 ; 접촉 및 정밀 조립 단계 https://arxiv.org/html/2502.05086 ; https://nanayawoa.github.io/REBOOT/ ; 열화·재작업 라인 https://doi.org/10.1177/09544089231160514 . 마지막 물리 안전 범위는 원래 제품 설계/승인된 작업 지시가 결정한다.

## 4. (d) 공개 짝 자료 — 새로운 자료가 기존의 빈칸을 채우는가?

### 4.1 실제 이용 가능한 원시 자료의 위치와 검증 범위

| 원자료/저자·연도·발표처 | 실제로 확인한 위치 및 관계 | 빠진 것 |
|---|---|---|
| REASSEMBLE, Sliwowski et al. (2025), RSS 및 TU Wien Research Data v1.0.0 | https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 의 data.zip, poses.zip, splits.zip, README.txt. HDF5 파일의 robot_state/measured_torque, timestamps/measured_torque, segments_info/<구간>/start,end,success,text 및 Low_level; 저자 전문 Appendix B. 파일명 시간으로 poses JSON 연결 | 손목 6축 토크이지 실제 드라이버 회전축 torque-angle이 아님. 제품 MES 출구, 승인 수리 job 연결, 독립 축력 및 수치 확장불확도 not found |
| REBOOT, Ofori-Ampofo et al. (2026), arXiv preprint | https://nanayawoa.github.io/REBOOT/ 의 Dataset 링크 및 failure/recovery phase 설명, empirical phase failure 그림. https://arxiv.org/abs/2609.22591 | HDF5/원시 행 미검사, 조인트별 드라이버 토크 파형·계측 불확도·양산 출구 not found |
| Grambow et al. (2026), IEEE RA-L | https://arxiv.org/html/2509.26308 Fig.2, Table II–IV, Fig.4–5; 2026-10-16 공개 분석 소프트웨어 encoder_dynamics https://zenodo.org/records/23414734 | 코드 공개는 원시 run 공개와 다름. 연구의 토크/힘 raw run과 제품별 스테이션 완료/복구 로그 및 교정값 다운로드 not found |
| Delta robot wheel assembly (2024), CTU/Zenodo | https://zenodo.org/records/13641620 Description 및 두 학부 논문 첨부(Trna: anomaly detection, Hanzlik: data acquisition). 6축 F/T와 OK label | 직접 열기 429, 파일 행·센서 교정 수치 확인 불가. 체결이 아닌 끼움. 재작업 및 제품 출구 not found |
| TV-ALP, Minghao Zou, Qingtian Zeng, Hua Duan, Weijian Ni, Shuang Chen (2024), Applied Intelligence 54,3990–4011 | https://doi.org/10.1007/s10489-024-05347-8 ; 저자 공개 README https://github.com/ZMH-SDUST/TV-ALP-dataset/blob/main/README.md ; 조립 이벤트/이미지와 생산공정도 | 논문 DOI 열기 실패, 원시 파형/수리시간/교정불확도 짝 자료 다운로드와 행 not found |
| Botelho, Choueiri, Pécora Júnior, Santos (2026), Journal of Intelligent Manufacturing | https://link.springer.com/article/10.1007/s10845-026-02792-9 Table 1, Table 7, Fig.5; 논문이 가리키는 4TU v1 https://data.4tu.nl/datasets/67d71073-7ece-4455-9840-9d48ee480160/1 | 생산지시 단위 start/complete, 기계, 수량; 원자료 링크는 열기 실패. 개별 조인트 토크/수리/교정 not found |
| sOCEL 힌지, Heinisch/Graves, RWTH Aachen | https://www.ocel-standard.org/event-logs/simulations/hinge/ ; https://zenodo.org/records/24331838 의 hinge_production.json/.sqlite/.ocel.csv/.ocel.zip 등. 제조·코팅·조립·유틸리티/객체 관계 | 명시적 합성 데이터, 현장 검증 계수로 사용 금지 |

강한 조건(동일 양산 제품의 조인트별 체결 공구 torque-angle 파형 + 독립 검사 및 계측 불확도 + 스테이션 제품 완료 + 재작업 시작/종료와 복구 결과)은 이번 이웃 분야 조사에서도 **not found**. 기존 M102의 결론을 뒤집는 추가 공개 자료는 확인하지 못했다. 약한 조건인 행동별 F/T와 성공·완료 timestamp의 연결은 REASSEMBLE이 추가 후보이고, 수리 궤적의 단계 레이블은 REBOOT가 추가 후보이다. 이 둘을 서로 다른 제품이 아니라 같은 원시 관측인 것처럼 결합하지 않는다. 공개 저장소의 README/메타데이터 및 논문 표를 확인했으나 ZIP/HDF5를 내려받아 행 단위로 검증하지 않았다.

### 4.2 가장 유용한 새 공개 데이터의 불확도와 위치

REASSEMBLE 저자 전문 §III-B는 AIDIN ROBOTICS AFT200-D80-C 6축 센서, 여섯 자세에서 센서 편향·그리퍼 질량·질량중심을 추정하는 교정을 설명한다. https://arxiv.org/html/2502.05086 . TU Wien 저장소의 Description/Dataset structure는 원시 데이터와 센서별 timestamp 및 구간별 성공을 보존한다. https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 . 교정 절차가 공개되어도 측정별 표준불확도/확장불확도 및 추적 가능한 교정성적서까지 공개되어 있다는 뜻은 아니다. 해당 수치: not found.

동 저장소 File comments에 예를 들어 2025-01-11-14-45-48.h5, 2025-01-11-15-27-19.h5, 2025-01-11-15-35-08.h5의 마지막 행동 F/T가 유효하지 않다고 명시되어 있다. 이것은 결측/무효 데이터 처리 시험의 좋은 공개 근거다. 모든 기록 삭제가 아니라 해당 구간 제외/마스킹 및 제품 성공 분모와 센서 품질 평가 분모의 구분을 권고한다. 원문 제공 data.zip MD5 812103a652ca9201e87a3bcecfee4ef3; splits.zip MD5 641882928ef3a8b2c3db41ac7c60b994. MD5는 게시 메타데이터 값이며 본 조사에서 다운로드 후 재계산한 것이 아니다. 원시 값 자체의 오류 및 분포는 미확인.

### 4.3 공정 마이닝의 직접 제조 사례가 주는 교훈

Botelho et al. (2026) 논문 Table 7, Real Industrial log 절은 같은 생산지시 내 기계 활동의 반복과 병렬 실행을 지적한다. 반복은 생산 배치 분할이나 정지 등일 수 있으며 모두 결함 수리라는 해석은 잘못이다. https://link.springer.com/article/10.1007/s10845-026-02792-9 . 따라서 재작업 진입의 직접 근거는 원인 코드, 실패한 joint_id와 작업지시/승인 및 이전 시도 링크이다. 첫 스테이션 재방문만으로 재작업을 추정하면 계획된 다단계 체결, 정상 검사, 중간 대기까지 오분류한다. 공정 마이닝으로 발견한 경로는 모델 후보이며 품질 정책의 진실값이 아니다.

## 5. 기계학습/경제학: 예측과 조치의 효과를 구분

### 5.1 가벼운 온라인 관측 모듈과 검출의 경제적 효과

Grambow et al. (2026), https://arxiv.org/html/2509.26308 §III 및 §V는 오토인코더 기반 시계열 이상검출과 시간창/threshold 및 latency 평가를 수행했다. 모형이 작아야 하는 TAKT에서는 토크-각도 파형 전체를 매 틱 생성할 필요 없이 실제 데이터에서 추출한 특징 분포(최종 토크/각도, 접촉 시각, 구동 시간, 기울기, 중단, 독립 존재 확인)를 사용한다. 예로 예측 오차 점수 A(t)=Σ_m w_m (z_m(t)−\hat z_m(t))², z_m은 훈련 통계로 무차원화한 특징, w_m≥0 무차원 가중치. 임계값 c는 교정 세트에서 선택하고 고정한다. 이 점수식은 본 연구의 가벼운 후보 예시이지 Grambow의 정확한 신경망 수식이나 검증 결과가 아니다.

참 결함 지표 Y=1, 검출 양성 D=1이라 두면 Se=P(D=1|Y=1), Sp=P(D=0|Y=0). 실제 결함률 q=P(Y=1)일 때

$$
P(D=1)=qSe+(1-q)(1-Sp),\quad
PPV=\frac{qSe}{qSe+(1-q)(1-Sp)} .
$$

모두 무차원, PPV 분모는 검출 양성 전체이며 0일 때 미정. 재작업 입구에 모든 양성을 보낸다는 가정에서 이 값이 수리 수요에 영향을 준다. q=0.002, Se=0.9, Sp=0.99라는 **가상** 입력에서는 검출 양성 0.01178, PPV≈0.153. 실제 정상 양산품에서 발생률이 작으면 양성 수리 수요 대부분이 거짓양성일 수 있다는 조건부확률의 수학적 예시다. 가상 입력을 Grambow 실험 계수로 오인하지 않는다. AUROC=Pr(무작위 결함 점수>무작위 정상 점수)+동점확률/2로 정의되는 순위 성능이며 특정 운영점의 Se/Sp 또는 PPV가 아니다. Grambow Table I 및 §V-B: https://arxiv.org/html/2509.26308 .

검출 시간 τ_det=t_alarm−t_true_onset [s]는 조립 실패에서 경보까지의 지연이며 복구 시간은 아니다. 이미 실패가 발생했으나 경보가 너무 이르거나 늦은 경우의 라벨 정합, false alarm률을 함께 평가한다. §V-D의 지연 논의에서 주석 시점과 오경보 문제가 제기된다. 독립 결함 시작시각과 실제 수리 start/end의 쌍: not found.

### 5.2 운영 중 남은 시간 예측과 모델 기반 기준

Ceravolo, Comuzzi, De Weerdt, Di Francescomarino, Maggi (2024), *Predictive process monitoring: concepts, challenges, and future research directions*, Process Science 1, article 2, https://link.springer.com/article/10.1007/s44311-024-00002-4 는 진행 중인 사건의 미래 활동, 결과 및 잔여 시간 예측을 정리한다. Botelho et al. (2026), Journal of Intelligent Manufacturing, https://doi.org/10.1007/s10845-026-02792-9 는 주석 전이시스템과 ML의 결합을 실제·합성 생산지시 로그에서 비교했다.

본 연구 제안: 시작 전 예측과 공정 중 예측을 분리한다. \hat C_rem(t)=E[C_exit−t|H(t)] [s]는 현재까지 실제로 관측한 사건 prefix만 사용한다. 최소 기준은 상태/조건별 경험적 남은 시간의 평균(제곱오차 목적) 또는 중앙값(절대오차 목적). 잔차 학습이 유익하면 가벼운 회귀를 추가한다. 조인트 완료 직전의 실제 마지막 토크·최종 결과를 작업 시작 전 예측에 쓰지 않는다. 작업 완료시간을 그대로 입력하여 오차가 작다는 결과를 얻는 것은 검증이 아니다. 원인 파악과 변경 레시피 효과를 구하려면 아래 인과 조건이 필요하다.

### 5.3 경제학의 인과 정책학습: 운영 설정을 바꿀 때

Susan Athey, Stefan Wager (2021), *Policy Learning With Observational Data*, Econometrica 89(1),133–161, https://doi.org/10.3982/ECTA15732 는 인과 효과가 식별되는 조건에서 제한된 정책 집합과 비용/제약을 고려한 처치정책 학습을 제시한다. 우리에게 전이할 것은 식별 가정과 승인된 행동 집합이다. 실제 체결 정책에서의 인과 효과를 보장하는 논문이 아니다.

예: 속도 설정 또는 승인 검사 정책 a∈{0,1}의 결과 Y(a)=추가 능동 수리시간 [s/투입품]. 비교 가능한 사전 공변량 X로 조건화한다. 무작위 할당 또는 조건부 교환가능성 Y(a) ⟂ A|X, 양의 할당확률 0<e(X)=P(A=1|X)<1, 일관성 및 적절한 간섭 처리 조건이 성립할 때 평균 처치효과의 doubly robust 추정식은

$$
\widehat\tau=\frac{1}{N}\sum_i\left[\hat m_1(X_i)-\hat m_0(X_i)
+\frac{A_i(Y_i-\hat m_1(X_i))}{\hat e(X_i)}
-\frac{(1-A_i)(Y_i-\hat m_0(X_i))}{1-\hat e(X_i)}\right].
$$

m_a(X)=E[Y|A=a,X] [s/제품], e 무차원, τ [s/제품], N은 양쪽 할당 가능한 전체 투입품 수. 추정·평가 분할은 제품/교대 그룹 단위. 이 식은 경제학 방법의 단일 의사결정 전이 예이다. 어려운 불량품만 더 낮은 속도로 재체결한다면 단순 관측 평균 비교는 결함 상태에 의한 선택편향을 가진다. 공유 공구나 수리 큐가 두 정책 사이에 상호 간섭하면 단위 제품 독립 처치가 아닌 교대/셀 단위 무작위 비교 또는 별도 시스템 모형이 필요하다. 현장 overlap, 식별 가능한 τ, 독립 효과의 수치는 not found. 안전 규격 밖 설정을 시험할 이유는 없다.

목적함수 예시:

$$
J(\pi)=E_\pi[c_L B_{labor}+c_E E+c_M M+c_S I_{scrap}+c_W W],
\quad \Pr_\pi(\text{독립검사 불합격 출구})\le\epsilon .
$$

c_L [통화/인·s], B_labor [인·s/제품], c_E [통화/J], E [J/제품], c_M [통화/교체부품], M [개/제품], c_S [통화/폐기제품], I_scrap∈{0,1}, c_W [통화/s] 및 W [s/제품]. ε는 제품별 승인 위험 제한이며 미제공(not found). 경제적으로 이득이어도 물리 품질/안전 제약을 위반하는 조치는 제외한다. 수리 노동비와 대기 손실은 정의상 중복되지 않는 비용 항목만 계상한다. 비용 계수는 회사별 원장 실측으로 취득한다.

## 6. (e) 보류 검증: 공개 행동 계측에서 실제 제품 재작업까지

Shao, Hightower, Schindel (2022), Manufacturing Letters, *Credibility consideration for digital twins in manufacturing*, https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing 는 사용 목적에 맞는 검증·검정·불확도 평가(VVUQ)를 디지털 트윈 수명주기에 반영한다. 아래 계약은 그 원리와 NIST 로봇 벤치마크를 적용한 신규 제안이며 수행된 검증 결과가 아니다.

### 6.1 A — 공개 F/T–행동 완료 부분검증(held-out)

| 항목 | 사전 고정 계약 |
|---|---|
| 자료 | REASSEMBLE v1.0.0: https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 , data.zip 및 splits.zip 게시 MD5는 §4.2 |
| 대상 | 실제 파일 manifest를 읽어 NIST board의 너트 결합 또는 삽입/제거에 해당하는 행동을 사전 선택한다. 정확한 너트 분류 문자열과 평가 표본수는 원시 파일 미열람으로 not found. 분류 문자열은 README/원시 주석 정의 확인 후 결과를 보기 전에 고정한다. |
| 분할 | 전체 HDF5 시연 파일 단위로 train/calibration/test를 분리; 동일 시연의 여러 segment를 양쪽에 넣지 않는다. 저자 splits는 train/validation만 제공하므로 validation을 독립 test로 자동 호칭하지 않는다. 가능하면 날짜 블록을 유지한 최종 블록을 잠금 test로 지정, 이전 블록에서 학습·교정. 별도 실행자가 test 성공/종료값을 은닉한다. |
| 입력 이력 | 시도 시작까지 알려진 행동 유형, 물체/초기 위치, 이전 단계와 과거 작업의 관측. 온라인 모드는 현재 t까지의 힘·토크 및 위치 prefix. 종료 이후 데이터 및 success 값은 입력 금지. |
| 예측 | 시작 시 행동 성공확률 및 전체 행동 시간 [s/행동]; 진행 중 남은 시간 [s/행동]. 독립 상태별 성공/시간 기준과 잔차 학습 모델을 비교. |
| 관측 | segments_info의 success, end−start 및 센서 timestamp. 로봇 손목 토크 및 segment 완료이지 회전축 체결 품질이 아니다. |
| 측정계 | 무효 F/T 구간 마스킹, 누락 sensor 별도 집계. 독립 토크·시간 교정 불확도는 not found; 이 경우 검증 수준을 시간/레이블 대리지표로 제한. |
| 허용오차 | 실험 전에 동일 NIST 시험판을 활용한 작업자/로봇 일정 관리 목적에서 허용 시간오차 s/행동과 허용 성공확률 차이 pp를 등록. 값 미제공으로 not found. 수치 예시는 §6.4. |
| 결과 | 실제 보류 예측 및 오차 수치 not found. 공개 자료를 읽어 실행해야 한다. V0 원장 시험과 별개다. |

이 검증은 이웃 분야의 센서-상태 연결과 시간 계산을 독립적으로 시험한다. 실제 양산품의 체결 수리시간에 대한 직접 검증으로 간주하지 않는다.

### 6.2 B — 실제 대상 공장 보류 검증 계약(종단 간)

사전 지정 레시피·제품변형 및 공구군에서 교정 기간 이후의 독립 교대/배치를 보류한다. 승인된 경로가 아닌 고의 결함 조작은 하지 않고 필요시 통제된 시험판에서만 실패 주입을 실시한다. 자연 양산품 코호트는 결함품만 선택하지 않는다.

| 고정 요소 | 명세 |
|---|---|
| 입력 이력 | 입장 및 시작 WIP/수리큐, n_i/BOM, 레시피·자원 배정 및 가용 일정, 외생 설정/공급/정비 이벤트, 기존 단계별 학습 파라미터와 정책. 실제 재작업 시작/종료/완료/품질 레이블은 블라인드 |
| 예측 모드 | 초기 입력만으로 전체 경로 샘플링; 실시간 prefix 모드와 구분. 상태 복원시 진행 작업, 큐, 타이머, RNG, 공구 열화를 포함 |
| 관측 | 제품 최초 FPY, 수리 진입률, 시도 횟수, 능동 수리시간과 자원별 busy s, 대기시간, 출구 수/시각, 격리/폐기/열린 재작업 및 교대별 에너지 J |
| 시간 오류 | bias 및 MAE [s/전체 투입품], [s/실제 수리품]과 교대 총량 [자원·s/교대]. 조건부 수리품 MAE의 분모는 사전 지정된 실제 수리품 집합으로 고정 |
| 확률 오류 | 최초 FPY 및 수리 진입률의 관측 대비 차이 [pp], Brier [무차원], 원인별 recall/precision, 수리 성공·폐기 누적발생 확률 |
| 절단 | 고정 관측창 H 및 후속추적 여부 사전 고정; 미완료 수리의 누적시간과 잔여상태 기록. 관측창 밖의 완료시간을 임의 0 처리 금지 |
| 독립 검사 | 제품 적합성을 공구 OK와 별개로 취득, 측정기 교정 ID/불확도, 동기 편차의 실제 확인 |
| 실행 고정 | 코드 SHA, 데이터 manifest/hash, 학습/교정/보류 그룹, 시간단위, 결과판정 규칙 및 난수시드, 실험 목적과 허용치의 승인 기록 |

실제 해당 공장 로그와 계수, 통과 여부는 not found.

### 6.3 오차 및 예측구간 — 2021~2026년 통계 방법

관측 제품/행동 N개, 관측시간 y_i와 예측 \hat y_i [s], 실제 이진 결과 z_i, 예측 확률 \hat p_i에 대해

$$
\mathrm{bias}=\frac1N\sum_i(\hat y_i-y_i),\quad MAE=\frac1N\sum_i|\hat y_i-y_i|,\quad BS=\frac1N\sum_i(\hat p_i-z_i)^2 .
$$

bias와 MAE는 s/관측 단위, Brier score는 무차원. 실패 후 수리시간이 0인 다수 제품 때문에 전체 MAE가 낮아지는 경우를 피하려고 전체 및 수리품 조건부 오류를 함께 제시한다. 결과가 확률분포인 모형은 몬테카를로 평균의 오차와 실제 제품 예측구간을 구분한다.

Anastasios N. Angelopoulos, Stephen Bates (2023), Foundations and Trends in Machine Learning 16(4),494–591, *Conformal Prediction: A Gentle Introduction*, https://doi.org/10.1561/2200000101 ; Rina Foygel Barber, Emmanuel J. Candès, Aaditya Ramdas, Ryan J. Tibshirani (2023), Annals of Statistics 51(2),816–845, *Conformal prediction beyond exchangeability*, https://doi.org/10.1214/23-AOS2276 ; https://arxiv.org/abs/2202.13415 . 전자는 교환가능성에 근거한 유한 표본 예측구간, 후자는 분포 드리프트·비교환가능성에 대한 보정과 제한을 제시한다. 이는 허용오차 자체를 학습하는 방법이 아니라 예측의 불확실성을 평가하는 방법이다.

학습 세트와 별도 교정 세트 n_cal개에서 r_i=|y_i−\hat y_i| [s]를 계산하여 k=ceil((n_cal+1)(1−α)), q=r_(k) (k>n_cal이면 +∞)를 사용한다.

$$
I(x)=[\max(0,\hat y(x)-q),\ \hat y(x)+q],\quad
Coverage=\frac{\sum_{i=1}^{N_{test}}\mathbf1(y_i\in I_i)}{N_{test}},
\quad Width=\frac{\sum_i(U_i-L_i)}{N_{test}}.
$$

α는 사전 지정 목표 미포함률, I는 비음수 시간의 예측구간, U_i/L_i는 양 끝 [s], coverage는 무차원, width는 s. 교환가능 교정/신규 관측에 대한 주변적 coverage 보장이지 모든 레시피·희귀 결함에 대한 조건부 보장은 아니다. 동일 제품 시도 및 교대 드리프트 때문에 단순 행 무작위 분할로 보장을 주장하면 안 된다. 검증 영역별 coverage 및 폭을 별도로 보고하고, 필요하면 시간가중 교정 또는 범위 밖 기권을 실험한다. 시간가중 보정이 임의의 드리프트를 완전히 해결한다는 주장도 하지 않는다. 실제 제조 교정 잔차/coverage는 not found.

### 6.4 허용치 사전 결정: 용도별 오차 예산 및 판정

예측 정확도와 실제 의사결정의 허용범위를 먼저 연결한다. 교대당 수리 인력 부하 오류의 승인 예산 B_max[인·s/교대], 대상 제품수 N_shift[제품/교대]로 δ_B=B_max/N_shift[인·s/제품]을 정한다. 추가 수리 수량 허용오차 K_max[제품/교대]이면 δ_p=100 K_max/N_shift[pp]. 단일 수리품 시간 MAE의 허용한계 δ_R[s/수리품]는 수리 작업 배정/택트 영향으로부터 별도 합의한다. 허용 대기시간 오류도 생산 계획에서 따로 정한다. 수치 측정 불확도가 예산을 넘으면 측정 개선 또는 미판정이며 허용치를 사후로 넓히지 않는다.

가상 예시(현장 승인값 아님): 1교대 600개, 인력부하 오차 예산 300 인·s, 재작업 수량 허용 차이 3개이면 δ_B=0.5 인·s/제품, δ_p=0.5 pp. 단일 수리시간 MAE를 5 s/수리품, 시간 예측구간 목표 coverage 90%, 최대 평균 폭 30 s로 잠정 설계할 수 있으나 실제 채택 허용치 not found. 보류 결과를 보지 않은 담당자가 숫자를 승인해야 한다.

판정 예: 사전 정한 신뢰구간 전체가 ±δ_B와 ±δ_p 안에 들고, MAE의 사전 지정 일측 상한과 예측구간 coverage/폭의 판정 계약도 충족해야 통과. 평균 차이만으로 오류 상쇄를 허용하지 않는다. 여러 주요 지표의 동시 판정 및 교대/제품 군집 재표집, 필요 표본수, 관측 불확도 계산방식을 사전 고정한다. 허용치와 모델 예측구간, 추정 신뢰구간은 다른 개념이다. 근거 원리: https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing ; https://doi.org/10.1214/23-AOS2276 ; https://doi.org/10.1109/LRA.2020.2965869 .

### 6.5 V0 — 큐/절단의 새로운 합성 회귀 테스트

외부 실험치가 아닌 직접 손계산 가능한 합성 입력. 수리자 1명, FIFO, 최초 빈 서버, 재작업 요청 도착 a=[0,10,20] s, 능동 서비스 S=[30,20,10] s, 중단 없음. §2.4 재귀식으로 b=[0,30,50] s, c=[30,50,60] s, 대기 w=[0,20,30] s. 전체 3건의 평균 능동시간 20 s/수리건, 대기 50/3 s/수리건, 총 자원 점유 60 자원·s. H=40 s에서 완료 1건, 진행 중 1건(10 s 누적), 대기 1건, 누적 자원시간 40 자원·s, 남은 서비스 20 s(진행 10+대기 10). H 이후의 미완료를 0으로 버리지 않는다. H에서 상태 저장/복원 후 60 s까지 완료 이력 동일 여부, 틱 변경 시 실제 사건 시각 보존 여부를 검사한다. 해석상의 예상값이며 실제 코드 실행 결과 not found.

## 7. 확립/관행/논쟁 및 최근 연구의 의미

- 확립: 조건부확률과 꼬리합 항등식, 제한된 가정의 큐 공식, 경쟁 사건을 고려한 상태확률 및 교환가능성 아래의 conformal coverage. 적용 조건이 충족되는 수학적 결과이지 보편 공장 계수는 아니다. https://cran.r-project.org/web/packages/survivalVignettes/vignettes/tutorial.html ; https://web.stanford.edu/class/ee384x/EE384X/handouts/H10.pdf ; https://doi.org/10.1214/23-AOS2276 .
- 표준화된 방법/실무 후보: NIST 시험판과 완료/성공 측정, 객체 중심 이벤트 로그, 생산지시 공정마이닝. 산업계의 도입률은 not found. https://www.nist.gov/el/intelligent-systems-division-73500/robotic-grasping-and-manipulation-assembly/assembly ; https://arxiv.org/abs/2403.01975 ; https://doi.org/10.1007/s10845-026-02792-9 .
- 최근 연구 결과: 2025 REASSEMBLE의 센서와 구간 주석, 2026 REBOOT의 복구 시연, 2026 배터리 체결 이상의 유형별 검출 한계. 다른 생산품으로의 계수 전이는 미검증. https://arxiv.org/html/2502.05086 ; https://arxiv.org/abs/2609.22591 ; https://doi.org/10.1109/LRA.2026.3664647 .
- 조건부/논쟁: ML 검출의 일반화, 드리프트 대응, 관측 자료의 조치 효과, 실제 양산에서 복구 단계 학습의 효율. 특정 벤치마크 성과만으로 산업 범용성을 확정하지 않는다. https://arxiv.org/html/2509.26308 ; https://doi.org/10.1214/23-AOS2276 ; https://doi.org/10.3982/ECTA15732 .
- not found: 동일 양산품의 체결 원시 파형/완료/수리와 독립 교정 불확도를 모두 연결한 공개 자료, 공정 간 공통 복구 확률·시간 계수, 실제 TAKT 검증 결과 및 승인 허용치.

실행 순서 제안: (1) 객체/사건 원장 및 합성 V0를 구현, (2) 공개 REASSEMBLE로 로그/계측 대리지표 검증, (3) 기존 PyScrew 조인트 파형 검증 병행, (4) 대상 공장 독립 수리 이벤트와 품질 검사 취득, (5) 시간 블록 held-out 종단 검증, (6) 필요할 때만 인과 조치 비교 및 예측구간 보정. 물리적 체결 품질 검증과 생산계획 시간 검증의 상태 플래그를 따로 둔다. 공개 시험이나 합성 회귀 테스트를 통과해도 현장 검증 완료로 승격하지 않는다.

## 8. 최종 대응표 — 이 시각이 우리 사례에서 바꾸는 것

| 변경 ID | 이웃 분야로 인해 바꿀 우리 설계 | 직접 근거 URL 및 한계 |
|---|---|---|
| M102-A01 | 기존 조인트 상태 위에 실패 단계와 승인된 복구 행동을 추가; 정상·실패·회복을 따로 계측 | https://arxiv.org/html/2502.05086 ; https://arxiv.org/abs/2609.22591 ; https://www.nist.gov/publications/benchmarking-protocols-evaluating-small-parts-robotic-assembly-systems — 벤치마크 구조, 현장 계수 아님 |
| M102-A02 | 공구 파형 누락과 실제 나사 누락을 구분, 필수 위치 독립 확인 및 검출 성능의 유형별 검증 | https://arxiv.org/html/2509.26308 ; https://doi.org/10.1109/LRA.2026.3664647 — 일부 결함에 높은 AUROC, 나사 누락 0.52 |
| M102-A03 | Unit–Joint–Attempt–Tool–ReworkJob–StationVisit 객체 관계 및 계측/유틸리티 원장 도입 | https://arxiv.org/abs/2403.01975 ; https://www.ocel-standard.org/event-logs/simulations/hinge/ — 형식/합성 예시, 실제 데이터 연결 필요 |
| M102-A04 | 반복 활동만으로 재작업을 판정하지 않고 원인 및 이전 시도 연결 필수화 | https://doi.org/10.1007/s10845-026-02792-9 ; https://doi.org/10.1007/s10489-024-05347-8 — 생산지시/조립 로그 연구, 조인트 원자료 부족 |
| M102-A05 | 능동 수리와 수리셀 대기를 분리; 유한 큐, 예방정비 및 공통 열화 상태 반영 | https://doi.org/10.1177/09544089231160514 ; https://doi.org/10.5206/mase/22276 ; https://web.stanford.edu/class/ee384x/EE384X/handouts/H10.pdf — 큐 모델과 조건부 해석식 |
| M102-A06 | 성공·재시도·폐기·격리 경쟁 종료 사건, 절단 및 제한 평균 점유시간 기록 | https://cran.r-project.org/web/packages/survivalVignettes/vignettes/tutorial.html — 의료통계의 방법 전이, 계수 전용 금지 |
| M102-A07 | 공개 행동별 F/T–완료 자료로 부분 검증, 무효 센서 구간의 마스킹 시험 | https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 ; https://zenodo.org/records/13641620 — 원시 파일 및 메타데이터, 실제 체결 수리 전체는 not found |
| M102-A08 | 시작 전 예측과 진행 중 잔여시간 예측 분리, 단순 기준과 ML 비교 | https://link.springer.com/article/10.1007/s44311-024-00002-4 ; https://doi.org/10.1007/s10845-026-02792-9 — 생산지시 예측, 체결 전용 효과 not found |
| M102-A09 | 교대/제품 그룹 보류, 별도 교정구간, 예측 coverage와 폭 및 사용 목적 허용치 사전 고정 | https://doi.org/10.1561/2200000101 ; https://doi.org/10.1214/23-AOS2276 ; https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing — 교환가능성/드리프트/신뢰성 원리 |
| M102-A10 | 승인 설정의 조치 효과를 비교 가능한 실험으로 추정하고, 비용 개선과 품질 위험을 분리 | https://doi.org/10.3982/ECTA15732 — 인과 식별/정책 학습, 현장 효과 not found |
