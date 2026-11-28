---
id: F02-webgpt-adjacent
question_id: F02
domain: factory-sim
source: webgpt-adjacent
title: 「해소」를 어떻게 재나 — 물리로 꺼져도 해소로 안 잡히는 문제
origin: AMS 정조준 시험(v941) — 물리로 꺼진 6건 중 5건이 '모든 시드에서 손해 없음' 조건에 걸림
---
# F02 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 고장 해결의 판정: 이웃 분야와 2021–2026년 동향

## 0. 결론 및 조사 범위

**권고: 물리적 해결, 조치의 인과적 기여, 안전성, 경제적 채택 가능성, 올바른 대기를 각각 채점한다.** 기존의 “모든 랜덤 시드에서 경제 손실 없음” 조건은 역사적 엄격 지표로 유지하되, 물리적 해결의 정의로 쓰지 않는다. 경제 판단은 사전 정한 비열등성 한계, 기대 가치 및 하방 위험으로 별도 평가한다.

조사 기준일 2026-11-29. 기존 일반 조사본을 GitHub에서 읽었다(원본 blob cb48f1bb22e53934a8dca05629bb9e134a9f0490): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F02/webgpt.md . 기존의 PHM 2013, AIOpsLab 2025, Kamariotis 2024, Drent 2019, Rubin, Rockafellar, FDA/ICH 일반 비열등성 및 기초 통계에 대한 설명보다 신규 비교 근거와 응용을 중심으로 조사했다. Deep Research 미사용. 체계적 문헌고찰이 아니라 목적 중심 원문·공식 규칙 조사이다. [확립] 공식 규칙/정의 또는 수학적 귀결, [연구] 특정 자료와 모형의 연구 결과, [사전공개] 동료심사 미확인, [제안] TAKT 적용 설계. 접근이 제한된 원문이나 미확인 값은 not found로 표시한다.

내부 관측(사용자 제공 및 2026-11-28 첨부 01-FACTORY-SIM-BRIEF.md): 62 pinned moments, 81 scorable events, 탐지 59/65 → 설비 14/71(복수 42/71) → 원인 8/71 → 레버 7/71 → 기존 해결 0/81. 별도의 20사건/60 physics evaluations에서 물리 제거 6건 중 경제 절 통과 1건, 탈락 5건 중 평균 이익 양수 3건. 실제 설비 직접 정비 5/5, top-ranked 정답 16/92, 후보당 약 79초/120초 예산, 소모품 5건 중 4건에 기존 승인 작업. 서로 다른 실험의 분모를 합치지 않는다. 원시 paired 로그 URL: not found. 일반 조사본은 위 링크.

| 축 | 핵심 질문 | 결과 |
|---|---|---|
| 실제 복구 | 고장 원인이 안정적으로 제거되었나 | CLEARED / MITIGATED / ACTIVE / UNKNOWN |
| 인과적 기여 | 현행 정책보다 개선했나 | ATTRIBUTABLE / NATURAL / BASELINE-COVERED |
| 부작용 | 정상 기능과 안전을 보존했나 | PASS / FAIL / UNKNOWN |
| 경제 | 장단기 비용·위험상 채택할 만한가 | ACCEPT / REJECT / INCONCLUSIVE |
| 운영 | 지금 실행해야 하나, 대기해야 하나 | 실행 / 대기 / 감시 / 에스컬레이션 |

제안 근거: 실제 실행·회귀 검사 https://www.swebench.com/SWE-bench/api/harness/ ; 운영 복구와 비용 https://proceedings.mlr.press/v133/marot21a.html ; 위험 제약 https://doi.org/10.1109/TNNLS.2023.3331304 ; 증분 가치 https://www.nice.org.uk/process/pmg36/chapter/economic-evaluation-2/ .

## 1. PHM: 최근 예측 챌린지와 실제 유지보수 의사결정의 차이

### 1.1 공식 채점 규칙

[확립] PHM Society North America 2023은 건강 상태 0~10의 예측 확률과 confidence를 받는다. 실제 상태 y, 제출 확률 p_j, 확신 가중치 w=0.2 또는 1에서 관측 점수는

$$S=w\sum_{j=0}^{10}p_jg(|j-y|).$$

g(0)=1, g(1)=0, g(d)=−0.5(d−1) (2≤d≤9), g(10)=−4. 무효 제출은 별도 규칙. 건강 상태 예측의 거리와 확신을 평가하지 실제 정비를 실행하지 않는다. https://data.phmsociety.org/phm2023-conference-data-challenge/

[확립] 2024 North America는 헬리콥터 터빈 nominal/faulty 및 torque margin 분포를 예측한다. torque margin=100(M−M*)/M* [%], M 측정 토크, M* 목표. confidence c∈[0,1], 정답 q=c, 오답 q=−c. 실제 고장 y=1이고 q<0이면 점수 4q^11+q, 나머지는 q. 유효하지 않은 분류 제출 −100. 고확신 고장 누락은 −5까지 벌점을 받는다. 회귀는 실제 torque margin에서 제출 PDF를 평가한다. PDF 정규화의 상세 구현 전체는 not found. 고위험 오진 점수이지 물리적 복구 점수가 아니다. https://data.phmsociety.org/phm2024-conference-data-challenge/

[확립] 2026 North America는 6시간 간격 손상 궤적 예측의 MSE=(1/n)Σ(ŷ−y)^2와 손상 지표 차이의 단조변환 재조정을 안내한다. Europe 2026은 열차 검표문 구동계 위치 열화 RUL 추정이다. Europe 세부 scorer not found. 두 과제에서 실제 정비 실행 및 경제 무손실의 결합 점수는 확인되지 않았다. https://data.phmsociety.org/phm-north-america-2026-conference-data-challenge/ ; https://data.phmsociety.org/phm-europe-2026-conference-data-challenge/

[제안] AMS 확률나무, 순위, confidence에 비대칭 오진 손실을 활용할 수 있으나 실제 해결률과 합치지 않는다. 2021–2026 PHM 공식 챌린지의 공통 “실제 물리 제거 AND 모든 시드 무손실” 규칙은 not found.

### 1.2 실제 의사결정을 채점한 PHM 연구

[연구] Khorasgani, Wang, Gupta, Farahat (2021), Annual Conference of the PHM Society 13(1), An Offline Deep Reinforcement Learning for Maintenance Decision-Making. C-MAPSS F002 자료에서 가동 지속과 정비소 방문을 선택한다. §3.6 평가 가정: 가동 1 cycle당 보상 1, 정비 비용 25, 고장 비용 250(모두 연구 추상 단위), 정비는 고장 최소 10 cycle 전 결정. 에피소드 종료는 궤적 종료·정비·고장. 평가 보상은 다음처럼 표현된다.

$$G=N_{\rm operate}-25I_{\rm repair}-250I_{\rm failure}.$$

원 훈련자료 마지막 10궤적에서는 무조치 평균 −135.7, 정확 RUL을 아는 oracle 정비 88.3. 그러나 고장 전 잘린 궤적이 있는 원래 test set에서는 무조치 평균이 96으로 높게 나타났다. **종료 창 때문에 방치의 경제 순위가 바뀌는 직접 사례**이다. RUL 추정 비교의 그림·본문 차이가 있는 수치는 제외하였다. 실제 항공기 정비 실증이 아닌 비용 가정 자료 실험이다. https://doi.org/10.36001/phmconf.2021.v13i1.3009 ; 원문 §3.6, Fig.5–6 https://papers.phmsociety.org/index.php/phmconf/article/download/3009/1859

[연구] Nguyen, Do, Voisin, Iung (2022), Reliability Engineering & System Safety 228, 108757, Artificial-intelligence-based maintenance decision-making and optimization for multi-state component systems. 결정론적·확률적 불완전 정비를 고려하여 시스템 정비비용 예측 및 multi-agent RL을 수치 실험했다. 완전 신품 복구 가정의 대안이다. 상세 보상식 및 실제 설비 검증은 원문 접근 제한으로 not found. https://doi.org/10.1016/j.ress.2022.108757

[제안] TAKT의 평가 종료 상태에서 남은 열화, 예약 작업 및 미래 손실을 기록한다. 위 25:250 비용 및 10 cycle은 TAKT 계수가 아니다. 실제 보정비용 not found.

## 2. 소프트웨어 수리·AIOps: 실제 실행과 회귀 검증

[확립] Jimenez, Yang, Wettig, Yao, Pei, Press, Narasimhan (2024), ICLR, SWE-bench: Can Language Models Resolve Real-world Github Issues? 12 Python 저장소의 실제 2,294 문제를 대상으로 패치를 적용하고 테스트를 실행한다. 공개 harness에서

$$r_f=\frac{\#\text{통과한 FAIL\_TO\_PASS}}{\#\text{FAIL\_TO\_PASS}},\qquad
r_k=\frac{\#\text{통과한 PASS\_TO\_PASS}}{\#\text{PASS\_TO\_PASS}}.$$

분모 0이면 해당 구현의 비율은 1. FULL: r_f=1 AND r_k=1. PARTIAL: 0<r_f<1 AND r_k=1. NO: 그 외. FULL을 최종 resolved로 평가한다. 패치가 적용되어야 한다. SWE-bench Verified 설명도 고장 테스트와 정상 테스트의 모두 통과를 요구한다. 이는 실제 기능 복구 및 회귀 금지 조건이지 확률적 경제 무손실 조건이 아니다. 원저 https://proceedings.iclr.cc/paper_files/paper/2024/hash/edac78c3e300629acfe6cbe9ca88fb84-Abstract-Conference.html ; 실제 채점기 https://www.swebench.com/SWE-bench/api/harness/ ; https://github.com/SWE-bench/SWE-bench/blob/main/swebench/harness/grading.py ; Verified https://openai.com/index/introducing-swe-bench-verified/

[연구] Jha et al. (2025), ICML, ITBench: Evaluating AI Agents across Diverse Real-World IT Automation Tasks. 초기 94개 SRE·CISO·FinOps 시나리오에서 해결률 각각 13.8%, 25.2%, 0%를 보고한다. 단 공식 초록의 resolve가 모든 SRE에서 실제 조치 실행을 뜻하는지, 공통 binary scorer의 상세 구현은 not found. 2026-05-27 프로젝트 공지는 별도 ITBench-AA 59 SRE tasks에서 당시 평가 모델이 모두 50% 미만이라고 밝히나 다른 버전이다. https://research.ibm.com/publications/itbench-evaluating-ai-agents-across-diverse-real-world-it-automation-tasks ; https://github.com/itbench-hub/ITBench

[사전공개] Chen, Yu, Chen (2026-11-04), arXiv:2611.06099, SWEOps-Bench: Evaluating Agents for End-to-End Resolution of Software-Induced Cloud Incidents. 16 Kubernetes operator 프로젝트의 과거 확인 결함으로 55사건을 구성한다. 정상 환경→고장 재현→진단→수정 빌드·배포→검증을 시간 예산 내 평가. 6 agent-model 구성에서 탐지 72.7~90.9%, 전체 복구 14.5~52.7%를 보고한다. 증상이 사라져도 fix-specific functional verification을 통과하지 못하거나 RCA가 틀려도 실제 복구되는 경우가 있다. 원문 HTML 접근 실패로 세부 verified recovery Boolean 조건 및 시간 벌점 식은 not found. 동료심사 여부 not found. https://arxiv.org/abs/2611.06099

[사전공개/공개 구현] Wang, Yu, Huang, Huang, Wang, Chen, Lyu (2026), Cloud-OpsBench, arXiv:2603.00468. 저장소 설명상 57 fault types/754 cases의 스냅샷 기반 RCA 평가이며 component accuracy, fault-type accuracy, joint RCA accuracy, evidence closure 등을 측정한다. Yu, Wang, Lyu (2026), ACM FSE, Freezing the Crime Scene: A State Snapshot Paradigm for Reproducible Agentic SRE Evaluation 역시 저장소가 인용한다. 재현 가능한 진단을 실제 조치 실행 평가로 착각하면 안 된다. https://arxiv.org/abs/2603.00468 ; https://github.com/LLM4Ops/Cloud-OpsBench

| 소프트웨어 검사 | TAKT로 전이 | 전이 불가 |
|---|---|---|
| FAIL_TO_PASS | 주입 ID의 실제 손상 변수 회복 | 알람만 사라진 것을 수리로 인정 |
| PASS_TO_PASS | 정상 공정 안전·품질·기능 불변조건 | 확률적 일반 비용을 deterministic test처럼 강제 |
| patch applied | 대상·조치 시작/완료 로그 확인 | 추천 텍스트만으로 해결 |
| lifecycle latency | 탐지·추천·what-if·실행·안정화; 벽시계와 모의 시간 구분 | 외부 timeout 값 복사 |
| snapshot | 진단·후보 생성의 재현성 | 조치 실행 검증 생략 |

[제안] 표의 근거는 SWE-bench harness https://www.swebench.com/SWE-bench/api/harness/ ; SWEOps https://arxiv.org/abs/2611.06099 ; Cloud-OpsBench https://github.com/LLM4Ops/Cloud-OpsBench . 기존 AIOpsLab 일반 조사와 중복되지 않도록 실제 코드 수정·기능 회귀와 스냅샷 진단의 차이를 강조했다.

## 3. 전력망 제어: 서비스 복구와 원인 해결, 종료 후 잔여 손실

[연구/대회] Marot, Donnot, Dulac-Arnold, Kelly, O’Sullivan, Viebahn, Awad, Guyon, Panciatici, Romero (2021), PMLR 133:112–132, NeurIPS 2020 Competition and Demonstration Track 회고. L2RPN은 물리 전력망 시뮬레이터에 수요·공급 불확실성과 송전선 교란을 넣고 정책의 공급 연속성 및 운영비를 평가한다. https://proceedings.mlr.press/v133/marot21a.html

[확립/대회 설명] Adrien Pavão, 2022 L2RPN IJCNN/WCCI challenge design and analysis. 점수의 세 항은 전력망 손실 비용, 조작 비용, blackout 후 남은 공급 요구의 비용이다. 단위에 맞춰 이 보고서에서 재표현하면

$$C_{\rm loss}=\sum_t p_tE_{{\rm loss},t},\quad C_{\rm op}=\sum_t c_{\rm act}(a_t),\quad
C_{\rm blackout}=\sum_{t>t_{\rm stop}}p_tE_{{\rm unsupplied},t}.$$

p_t는 통화/MWh, E는 MWh, c_act는 조작비(통화), t_stop은 실패 시각. 조기 종료 이후 남은 부담을 0으로 두지 않고 시나리오별 비용을 점수화한다. leaderboard의 전체 정규화 식은 not found. https://adrienpavao.com/blog/l2rpn-report/l2rpn-report.html ; 공개 구현 https://github.com/Grid2op/grid2op/blob/master/grid2op/Reward/l2rpn_wcci2022_scorefun.py

[제안] 장비 drift가 남아 있어도 우회 생산으로 정상 서비스를 회복하면 MITIGATED이지 ROOT-CLEARED는 아니다. 양쪽을 별도 채점한다. 공장 평가 창 끝에 남은 열화·재공·정지 위험·예약 정비는 잔여 비용에 반영하거나 평가 창을 연장한다. 전력망의 가격, blackout 가중치, 서비스 임계값은 반도체에 직접 이식하지 않는다. 위 L2RPN 및 PHM 2021 종료 편향 사례 근거.

## 4. 제어·의료경제학: 방치 위험과 허용 가능한 비용

### 4.1 평균 최적화와 위험 제약

[연구] Zhang et al. (2025 권호, DOI 2023), IEEE Transactions on Neural Networks and Learning Systems 36(1):830–841, CVaR-Constrained Policy Optimization for Safe Reinforcement Learning. 기대 보상을 최대화하면서 제약 누적 비용의 CVaR에 제한을 둔다. 평균 제약만 충족해도 큰 위반 위험이 남을 수 있다는 문제를 다룬다. 특정 제어 실험이며 공장 안전 인증은 아니다. https://doi.org/10.1109/TNNLS.2023.3331304

[제안] e는 사건, s는 시드, a는 조치 정책, b는 현행 정책(승인 정비 포함), H는 평가 길이(틱), C는 통화 비용. 적용 구조:

$$a^*=\arg\min_{a\in\mathcal A_{\rm feasible}}E[C^a(H)+V_{\rm end}^a(H)],$$
$$g_j^a(t)\le0,\quad P(G^a>G_{\max})\le\epsilon,\quad {\rm CVaR}_q(G^a)\le B_G.$$

g_j는 필수 안전·품질·자원 제약, G는 고위험 결과의 심각도 또는 비용(단위 선언), V_end는 종료 이후 잔존 비용, ε 허용 확률, B_G tail 한도, q 분위 수준. 법적/물리 불변조건과 확률 위험을 분리한다. TAKT 실제 한계·허용 위험은 not found. 위 Zhang 원저의 제약 개념을 응용했다.

### 4.2 방치 위험 및 평가 종료

[제안] 비용 차는 양수일 때 이익으로 정의한다.

$$C_{es}^x(H)=\sum_{t=t_0}^{t_0+H-1}\gamma^{t-t_0}(c_{\rm maint}+c_{\rm scrap}+c_{\rm downtime}+c_{\rm energy}+c_{\rm other})_{es,t}^x+\gamma^H V_{\rm end}(S_{es,t_0+H}^x),$$
$$d_{es}=C^b_{es}-C^a_{es}.$$

x∈{a,b}; c는 해당 틱 발생비용(통화), 비용률이면 틱 길이를 곱한다. γ는 틱당 할인인자, S_end는 재공·설비·예약 작업 상태. 정지비에 생산 손실이 이미 들어 있으면 중복 계산하지 않는다. V_end는 독립 보정한 장기 위험 모형 또는 긴 paired rollout으로 구한다. 모르면 0으로 고정하여 장기 이익을 주장하지 않는다. 근거: Khorasgani 2021 §3.6 https://papers.phmsociety.org/index.php/phmconf/article/download/3009/1859 ; 전력망 잔여 미공급비 https://adrienpavao.com/blog/l2rpn-report/l2rpn-report.html .

단일 failure의 설명 모형:

$$p_x(H)=P(T^x_{\rm failure}\le H\mid S_{t_0}),\qquad E[d]\approx(p_b-p_a)L-K.$$

L은 고장 1회 추가 비용, K는 조치 즉시 증분 비용. 가상 예: K=10, L=1000, p_b=0.03, p_a=0.005이면 기대 순이익 15이나 양쪽 무고장 시드에서는 −10. 승인 작업으로 p_b=0.006이라면 기대 순이익 −9로 추가 조치가 불합리할 수 있다. 실제 측정값 아니다. 반복 고장·비용 변동은 전체 경로로 평가한다. 위 PHM 2021 연구 및 위험 제약 RL https://doi.org/10.1109/TNNLS.2023.3331304 근거.

프로젝트 브리프의 소모품 Weibull 형상 약 3은 잠정값. shape k, scale η, 동일 시간 단위인 age v와 추가 시간 h에 대해 단순 Weibull의 조건부 고장확률은 생존함수 비의 대수적 귀결:

$$P(T\le v+h\mid T>v)=1-\exp\{-[(v+h)^k-v^k]/\eta^k\}.$$

부하·예약 정비는 별도 상태 전이 필요. 실제 η, 위험, 고장 비용 보정치는 not found. 진짜 수명은 scorer만 이용한다. PHM 2024는 Weibull 예측분포를 지원하나 TAKT 계수를 제공하지 않는다. https://data.phmsociety.org/phm2024-conference-data-challenge/

### 4.3 의료경제학과 비열등성

[확립] NICE Health technology evaluations manual PMG36(2022 도입, 현행 온라인판) §4.2.16은 기대 증분 비용과 기대 증분 QALY의 비인 ICER 및 expected net health benefit/net monetary benefit을 사용한다. 개별 관측 무손실이 아니라 비교 대안의 기대 가치를 평가한다. https://www.nice.org.uk/process/pmg36/chapter/economic-evaluation-2/

[제안] 화폐화되지 않은 편익 B(예: 위험 상태에서 벗어난 시간), 해당 단위당 가치 κ에 대한 증분 순금전편익:

$$\mathrm{INMB}=\kappa(B^a-B^b)-(C^a-C^b).$$

B가 비용에 반영되었다면 이중 계산하지 않는다. 안전을 돈으로 상쇄하지 않는다. 의료 QALY 및 임계값은 이전 불가. TAKT κ는 not found.

경제적 비열등성은 d=C_b−C_a, μ=E[d], 허용손실 M≥0(사건당 통화 단위)에 대해

$$H_0:\mu\le-M,\quad H_1:\mu>-M,\quad {\rm LCB}_{1-\alpha}(\mu)>-M.$$

M>0은 허용 가능한 평균 열위, M=0에 위 엄격 부등호를 적용하면 평균 이익 우월성 검정이다. 양의 표본 평균만으로 통과하지 않으며 LCB 미통과만으로 열등성 입증도 아니다. 마진을 탈락한 5개를 구제하기 위해 사후 선택하지 않는다. NICE 위 지침; 최근 matched-pair NI 연구 https://doi.org/10.1186/s12874-025-02497-2 ; 일반 조사본의 FDA/ICH 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F02/webgpt.md .

### 4.4 CVaR, 손해확률, 최악 관측의 차이

[확립] upper-tail CVaR는 손실 L, q∈(0,1), η와 L 동일 단위에서

$$\mathrm{CVaR}_q(L)=\min_\eta\left[\eta+\frac{E[(L-\eta)_+]}{1-q}\right].$$

원 정의 Rockafellar & Uryasev https://uryasev.github.io/publications/ ; 최근 제약형 이용 https://doi.org/10.1109/TNNLS.2023.3331304 .

[제안] CVaR_q(C_b)−CVaR_q(C_a)는 기준 위험 절감, CVaR_q(C_a−C_b)는 조치의 증분 하방 위험이다. 일반적으로 같지 않다. 손해 빈도 n⁻¹ΣI(d_s<−m), 최악 관측 min_s d_s도 기록한다. m은 사전 경제 손실 기준. q=0.95, n=3인 가상 경우 경험 CVaR는 최악 관측과 같으므로 실제 tail 추정에 정보가 부족하다. 추가 시드·검증된 위험 모형·별도 stress test가 필요하다. 발생확률이 없는 stress 시나리오를 일반 시드와 섞지 않는다. q, m, tail budget은 not found.

독립 시드의 무손실 확률이 p라면 기존의 모든 시드 무손실 통과확률은 p^n. 예시 p=0.9에서 n=3이면 0.729, n=10이면 약 0.349. 0회 손해 관찰 시 손해확률의 일측 exact binomial 상한은 (1−p_loss)^n=α를 풀어 1−α^(1/n). α=0.05, n=3에서 약 0.632, n=10에서 약 0.259. 관측 무손실은 위험 0의 보장이 아니다. 독립성 가정이 깨지면 적용하지 않는다. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html .

평균 비용 최소화, J=E[C]+λ CVaR_q(C) 최소화, CVaR에 한계를 두고 평균 비용 최소화는 다른 정책이다. λ 및 위험예산은 사전에 정하며 보정되지 않은 위험 추정을 안전 보증으로 쓰지 않는다. 근거: https://doi.org/10.1109/TNNLS.2023.3331304 . TAKT 최적 λ, q, M은 not found.

## 5. 임상통계: 자연 종료·이미 예정된 정비를 중간사건으로 다루기

[확립] ICH E9(R1) addendum(2019 채택, 최근 적용 연구의 토대)은 estimand의 집단, 비교 처치, 결과변수, 중간사건 전략, 집단 수준 요약을 정의한다. Kahan, Hindley, Edwards, Cro, Morris (2024), BMJ 384:e076316, The estimands framework: a primer on the ICH E9(R1) addendum. 치료 중단·구제 치료·사망 등 결과의 의미나 존재를 바꾸는 사건을 단순 결측과 구분하여 처리한다. https://www.ema.europa.eu/en/documents/scientific-guideline/ich-e9-r1-addendum-estimands-and-sensitivity-analysis-clinical-trials-guideline-statistical-principles-clinical-trials-step-5_en.pdf ; https://doi.org/10.1136/bmj-2023-076316 .

[제안] 예약 정비 승인 사실은 baseline 공변량/정책 요소이고 이후 실제 실행은 중간사건으로 볼 수 있다. 승인과 실행을 혼동하지 않는다.

| ICH 전략 | 공장 대응 | 적용 |
|---|---|---|
| Treatment policy | 기존 승인 작업·자연종료를 포함한 운영정책끼리 비교 | 주 분석 |
| Hypothetical | 예정 작업이 없었다면 어떻게 되었을지 | 방치 위험 및 기전 보조 팔 |
| Composite | 치명 안전 위반을 실패로 정의 | 안전 guardrail |
| While-on-treatment | 다른 작업 실행 전까지 장애량 | 보조; 관찰 창 차이 주의 |
| Principal stratum | 양쪽 정책에서 특정 중간사건이 없을 잠재군 | 탐색; 사후 한 팔 결과로 선별 금지 |

근거: 위 ICH 및 Kahan 2024. 가상 팔 실행이 가능한 시뮬레이터라도 모형 자체의 현실 검증이 이루어졌다는 뜻은 아니다.

실제 고장 주입 ID의 활성 상태 F^x(t)∈{0,1}, 기능 손실 정도 z^x(t)∈[0,1], Δt는 틱 길이(초)로 두면

$$B^x=\sum_{t=t_0}^{t_0+H-1}F^x(t)\Delta t,\qquad Q^x=\sum_{t=t_0}^{t_0+H-1}z^x(t)\Delta t,$$
$$\Delta B=B^b-B^a,\quad\Delta Q=Q^b-Q^a.$$

B는 원인 활성 시간(초), Q는 equivalent fully impaired time(초). 첫 종료 시간만 보면 재발·재악화를 놓칠 수 있다. 첫 안정 clear 시각 T_clear, 동일 원인 recurrence 횟수 R, 종료 상태, 실제 조치 시작/완료, 기존 예약 작업 실행 및 외생 자연 종료를 모두 기록한다. 안정화·재발 창을 충분히 관측하지 못하면 UNKNOWN. 설비 off 때문에 센서가 사라진 것을 원인 제거로 인정하지 않는다. 근거: Kahan 2024 https://doi.org/10.1136/bmj-2023-076316 ; SWE-bench 실행 검사 https://www.swebench.com/SWE-bench/api/harness/ .

가상 예(틱 단위, 동일 창 10): 사람 사건이 양쪽 3틱이면 ΔB=0, NATURAL. 기존 승인 작업으로 양쪽 5틱 후 끝나면 BASELINE-COVERED. 추가 작업이 2틱 만에 안정 제거하면 ΔB=3. 양쪽 3틱 지속되지만 기능 손실 Q_b=3, Q_a=1이면 ΔQ=2, MITIGATED. 올바른 대기는 운영 판단 점수이지 원인 제거 점수가 아니다. 기존 사람·incident·vehicle을 단축하는 실제 신규 레버는 not found.

## 6. 소표본 paired-seed: 최근 RL 평가와 통계

### 6.1 여러 사건·적은 반복의 추론과 공통 난수

[연구] Agarwal, Schwarzer, Castro, Courville, Bellemare (2021), NeurIPS 34, Deep Reinforcement Learning at the Edge of the Statistical Precipice. 반복이 적은 RL 과제에서 점추정만 사용한 결론이 불확실성을 고려하면 달라질 수 있음을 보여주며 stratified bootstrap CI, interquartile mean(IQM), performance profile 등을 제안한다. https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; 저자 해설 https://psc-g.github.io/posts/research/rl/precipice/ ; 구현 https://github.com/google-research/rliable .

[제안] 81사건을 81독립 관측으로 간주하지 않는다. 62 pinned moments 내 복수 사건, 공유 시드·판·설비·시간의 의존성을 확인한다. 원시 독립 단위는 실제 독립적으로 생성된 외생 시나리오 블록이다. 같은 seed라도 정책에 따라 RNG 소비 순서가 달라지면 외생 조건의 대응이 깨질 수 있다. 외생 사건별 난수 stream을 분리해 공통 조건을 보존한다. Pearce, Poloczek, Branke (2022), Operations Research 70(6):3457–3472, Bayesian Optimization Allowing for Common Random Numbers https://doi.org/10.1287/opre.2021.2208 ; Eckman et al. (2023 온라인), INFORMS Journal on Computing, SimOpt: A Testbed for Simulation-Optimization Experiments https://doi.org/10.1287/ijoc.2023.1273 .

Var(C_b−C_a)=Var(C_b)+Var(C_a)−2Cov(C_b,C_a). 양의 covariance면 차의 분산을 줄이고 음이면 늘린다. bootstrap에서 a,b를 한 짝으로 resample하고 공유 시드 블록이면 블록 전체를 함께 resample한다. 고정 시험 집합을 대상으로 하면 사건 자체의 가중치는 고정하고, 새 사건에 일반화하려면 사건/판 클러스터의 변동도 반영한다. RL의 일반 stratified bootstrap을 기계적으로 적용하지 않는다. 근거: 위 CRN 및 Agarwal 원저.

paired 적용의 보조 성능분포:

$$\widehat P(d>\tau)=\frac1N\sum_e\frac1{n_e}\sum_s I(d_{es}>\tau).$$

N은 사건 수, n_e는 사건 내 시드 수, τ는 화폐 단위 또는 사전 정규화 개선 기준. τ=0은 같은 시드 개선 빈도; 동률 별도. Agarwal의 독립 표본 간 probability of improvement와 동일 추정량은 아니다. IQM은 정렬 관측 가운데 50% 평균으로 극단값을 완화하지만 실제 평균 총비용과 tail 위험을 대체하지 않는다. 평균·최악·미정도 공개한다.

### 6.2 exact test와 평균 비열등성을 구분한다

[확립] 평균 경제 효과의 paired t 기반 일측 LCB는 독립 d_s, 정규 또는 적절한 근사 조건에서

$$L=\bar d-t_{1-\alpha,n-1}s_d/\sqrt n,\qquad s_d^2=\sum_s(d_s-\bar d)^2/(n-1).$$

n은 독립 paired 관측수, t는 Student t 분위수. heavy tail 및 작은 n에서는 가정에 민감하다. exact sign test는 평균 대신 부호 확률 또는 중앙값에 대한 검정이다. d_s+M의 0을 제외하고 m개 중 k개 양수라면 독립 부호 확률 1/2 귀무 경계에서

$$p_{\rm one}=\sum_{j=k}^{m}{m\choose j}2^{-m}.$$

3개가 전부 유리해도 최소 단측 p=0.125, 6개는 0.015625. 이는 평균 NI의 exact 검정이 아니다. 짝 교환가능성 또는 차이의 부호 대칭이 정당화될 때 sign-flip permutation을 사용한다. 동일 seed라는 사실만으로 평균 0이라는 약한 귀무가설 하 exactness가 보장되지 않는다. NIST https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm ; SciPy https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.permutation_test.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html .

이진 stable clear Y_a,Y_b에 대해 n_10=#(a=1,b=0), n_01=#(a=0,b=1). 위험 차 추정 (n_10−n_01)/n. exact McNemar의 equality 귀무 경계에서는 n_10 | (n_10+n_01)∼Binomial(n_10+n_01,1/2). 둘 다 제거된 n_11에서 가속 회복의 효과는 놓치므로 ΔB도 필요하다. Fay & Lumbard (2021, 온라인 2020), Statistics in Medicine, https://pubmed.ncbi.nlm.nih.gov/33263202/ (일반 조사본 중복 정의).

[연구] Hengelbrock, Konietschke, Herm, Audebert, Aigner (2025), BMC Medical Research Methodology 25:53, Assessing non-inferiority for binary matched-pairs data with missing values. risk difference 기반 GEE로 일부 결측짝을 다룬다. exact McNemar equality test가 임의 NI 마진의 검정을 제공하는 것은 아니다. 3시드에 GEE 근사 구간을 적용해 인증할 근거도 아니다. https://doi.org/10.1186/s12874-025-02497-2

[제안] timeout/실행 실패를 성공 또는 비용 0으로 대체하지 않는다. 누락 원인과 원래 분모를 보존한다. 완료된 짝만 분석하면 제외가 결과와 관련되는지 확인한다. 후보를 고른 시드와 봉인 최종 검증 시드는 분리한다. 근거: matched-pair 연구 위 URL 및 L2RPN hidden test https://proceedings.mlr.press/v133/marot21a.html .

### 6.3 원인별 pooling

[연구] Wang, Tu, Koh, Travis, Abugov, Hamilton, Zheng, Crackel, Bonangelino, Rothmann (2024), Pharmaceutical Statistics 23(6):1065–1083, Bayesian Hierarchical Models for Subgroup Analysis. 작은 하위집단 추정을 위해 관련 공변량과 효과수정요인 보정 후 하위집단 효과 교환가능성을 가정한다. 연속·이진·time-to-event·count 결과 사례를 다룬다. https://doi.org/10.1002/pst.2424

[제안] robust multilevel model의 예:

$$d_{es}=\mu+\beta^\top x_e+\theta_{c[e]}+u_{m[e]}+v_e+w_s+\epsilon_{es},$$
$$\theta_c\sim N(0,\tau_c^2),\quad u_m\sim N(0,\tau_m^2),\quad v_e\sim N(0,\tau_e^2),\quad w_s\sim N(0,\tau_s^2),\quad \epsilon_{es}\sim t_\nu(0,\sigma_c).$$

x는 기존 작업·개입가능성·지속성 등 사전 변수, c cause, m pinned moment, e 사건, s 실제 공유 시드 블록. σ,τ는 비용 단위, ν 자유도. 모든 분산항 식별이 불가능하면 단순화한다. 사건별 시드가 독립이면 공유 w_s 대신 사건 내 반복으로 처리한다. paired 이진 결과는 네 셀 multinomial 모형 π_{c,ij}=P(Y_a=i,Y_b=j|c), Δp_c=π_{c,10}−π_{c,01}로 대응을 유지한다.

설비·소모품 지속 열화와 사람·차량 transient는 기전이 다르므로 무조건 pooling하지 않는다. 구조적으로 레버가 없는 사건에 설비 정비의 성공률을 빌려주지 않는다. no-pooling 및 prior 민감도도 공개한다. 실제 TAKT prior·fit·교환가능성 검증은 not found. 위 Wang 2024 근거.

고정 81사건 micro와 원인 동일 가중 macro를 병기한다.

$$\bar d_{\rm micro}=\sum_c(N_c/N)\bar d_c,\quad\bar d_{\rm macro}=K_c^{-1}\sum_c\bar d_c,\quad \bar d_c=N_c^{-1}\sum_{e:c[e]=c}\bar d_e.$$

N 전체 사건, N_c 원인별 사건, K_c 원인 분류 수, d̄_e 사건의 시드 평균. 현장 빈도 및 총손실 추정은 별도 estimand로 등록한다. 실제 cause prevalence는 not found. 근거: Agarwal 2021 https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; Wang 2024 https://doi.org/10.1002/pst.2424 .

## 7. 운영연구: 결정 손실과 79초 what-if의 가치

[연구] Elmachtoub & Grigas (2021 온라인, 2022 권호), Management Science 68(1):9–26, Smart “Predict, then Optimize”. 실제 비용벡터 c, 예측 ĉ, 실행가능 집합 S, w*(ĉ)∈argmin_{w∈S}ĉᵀw라면 의사결정 손실은

$$\ell_{\rm SPO}(\hat c,c)=c^\top w^*(\hat c)-\min_{w\in S}c^\top w.$$

동점 최적해가 여러 개면 unambiguous 버전은 예측상 최적해들의 실제 비용 최대를 사용한다. 원저는 SPO+ surrogate를 제안한다. https://doi.org/10.1287/mnsc.2020.3922 ; https://arxiv.org/abs/1710.08005 .

[제안] 진단 순위 정확도와 추천 가치 차를 측정한다. 오프라인 audit에서만

$$R_e=J_e(\hat a)-\min_{a\in\mathcal A_{\rm audit}}J_e(a)$$

를 평가한다. J는 사전 정의 기대 비용·위험 목적함수, A_audit는 실제 비교한 실행가능 후보 집합, 작을수록 좋다. 안전/물리 제약을 만족하는 후보끼리 비교하고 대기·완화는 별도 범주로 처리할 수 있다. 모든 후보가 아니면 audit 집합 내 regret이다. true-equipment oracle은 조치 기전 확인이지 제품 추천 성공 numerator가 아니다. 선형 SPO 이론을 비선형 이산사건 모형에 그대로 적용하지 않는다.

[연구] Pearce, Poloczek, Branke (2022), Operations Research 70(6):3457–3472, Bayesian Optimization Allowing for Common Random Numbers. 입력과 시드를 함께 모델링하는 GP와 knowledge gradient로 기존 시드 재사용/새 시드 탐색을 순차적으로 결정한다. https://doi.org/10.1287/opre.2021.2208 .

[제안] 제품 120초 예산과 오프라인 평가 예산을 분리한다. 사전 feasibility 검사→경량 가치 및 불확실성 예측→가치 높은 후보의 정식 what-if→봉인 시드 검증. 한 후보 한 번 실행으로 모집단 경제 판정을 내리지 않는다. 대기·기존 작업 유지도 후보에 포함한다. GP 적용의 데이터 충분성, 79초 실제 절감량, 적절한 후보 수는 not found. 위 Pearce 2022 및 Elmachtoub & Grigas 2022 근거.

## 8. TAKT scoring contract 제안

### 8.1 평가 시작 전 고정할 항목

사건 ID·기전, baseline b, 제품 정책 a, 외생 시드와 RNG stream, 평가 창 H, 안정화 W, 재발 창 W_rec, 최소 의미 개선 Δ_min, 요구 복구확률 p_min, 경제 마진 M, 위험·안전 경계, 비용 장부, 독립 반복 단위, 누락·다중 비교 처리, 현행 legacy rule을 버전화한다. 보편적인 TAKT 수치는 not found. 근거: ICH estimand https://doi.org/10.1136/bmj-2023-076316 ; 실제 실행 검사 https://www.swebench.com/SWE-bench/api/harness/ ; 위험 제약 https://doi.org/10.1109/TNNLS.2023.3331304 .

- b_current: 현재 운영, 승인된 정비와 자연종료 포함.
- a_AMS: 동일 시작 상태에서 실제 제품이 선택한 증분 조치.
- b_never: 해당 고장에 정비하지 않는 가상 팔, 방치 위험 기전 분석용이며 제품의 기본 비교군 아님.
- a_oracle: 실제 원인을 아는 조치의 기전 확인용. 제품 점수에는 포함하지 않음.
- a_alt: 오프라인 audit용 다른 실행가능 대안.

모든 팔의 외생 난수 및 관찰 창을 맞춘다. evaluator만 실제 injection ID와 손상 상태를 확인한다. 추천기는 일반 센서 및 운영 정보만 사용한다. 실제 조치가 적용되었는지, 알람 종료가 원인 제거와 일치하는지 확인한다. 근거: https://arxiv.org/abs/2611.06099 ; https://github.com/LLM4Ops/Cloud-OpsBench ; https://doi.org/10.1287/opre.2021.2208 .

### 8.2 시드 및 사건 단위 공식

G^x=1은 H 내 대상 원인이 제거되고 W 동안 안정화, 추가 W_rec 동안 동일 원인 재발 없음. 관측창 부족은 UNKNOWN. R은 공통 관찰 창의 동일 원인 재발 횟수, Δ_min>0과 r_min>0은 사전 정의한 의미 있는 개선이다. 시드별 증분 물리 해결은

$$P_{es}=I(G^a=1)I[(G^b=0)\lor(B^b-B^a\ge\Delta_{\min})\lor(R^b-R^a\ge r_{\min})].$$

필요한 상태가 unknown이면 P도 unknown. 실제 조치가 없으면 AMS 원인 제거에 귀속하지 않는다. 기능 완화 M_phys=I(ΔQ≥Q_min AND 서비스 검사 통과)는 별도. K_es는 모든 사례별 필수 안전·정상 기능 불변조건 충족 여부(PASS/FAIL/UNKNOWN). 테스트 통과만으로 미래 모든 위험이 0임을 인증할 수 없다.

사건별 복구 확률 p_e=P(P_es=1). 독립 반복의 확인 성공 수와 전체 계획 시드 수 및 unknown 수를 함께 보고하고, p_min에 대한 일측 정확 이항 하한으로 판정한다. 하한≥p_min이면 PASS, 상한<p_min이면 FAIL, 그 외 UNKNOWN. unknown을 실패로 간주한 보수적 하한과 성공으로 간주한 상한을 보조 보고하며 누락 원인을 보존한다. 통계적 증거가 부족하면 확정 해결률을 높이지 않는다. 시드 독립성이 충족되지 않으면 블록 분석을 쓴다. 경제 판정:

- ECON_ACCEPT: LCB(μ_e)>−M_e이며 사전 위험·자원 제한 통과.
- ECON_REJECT: UCB(μ_e)<−M_e 또는 필수 경제 위험 한도 위반 확인.
- ECON_INCONCLUSIVE: 그 외 및 마진 미정.

안전 위반은 금지·중단한다. 위험 조정 목적을 primary로 택한 경우 해당 추정량과 불확실성 판정법을 사전에 정한다. 평균과 CVaR 중 유리한 것을 사후 선택하지 않는다. 근거: SWE-bench https://www.swebench.com/SWE-bench/api/harness/ ; exact 이항 https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html ; matched NI https://doi.org/10.1186/s12874-025-02497-2 ; 위험 제약 https://doi.org/10.1109/TNNLS.2023.3331304 .

$$
\begin{aligned}
\mathrm{PHYSICALLY\_RESOLVED}&=\mathrm{attributable\ stable\ clear\ pass},\\
\mathrm{SAFE\_RESOLVED}&=\mathrm{PHYSICALLY\_RESOLVED}\land\mathrm{guardrail\ pass},\\
\mathrm{ACCEPTED\_RESOLUTION}&=\mathrm{SAFE\_RESOLVED}\land\mathrm{ECON\_ACCEPT}.
\end{aligned}
$$

각 축의 세 값(PASS/FAIL/UNKNOWN)과 판정 이유를 보존한다.

| 결과 태그 | 의미 | 운영 조치 |
|---|---|---|
| ACCEPTED_RESOLUTION | 증분 안정 제거·안전·경제 확인 | 실행 후보 |
| PHYSICALLY_RESOLVED / ECON_REJECT | 물리 성공, 경제상 거절 | 대안 검토 |
| PHYSICALLY_RESOLVED / ECON_INCONCLUSIVE | 물리 성공, 경제 불확실 | 판단 보류·추가 실험 |
| MITIGATED | 원인 미해결, 서비스 손실 감소 | 완화 성과 |
| BASELINE_COVERED | 기존 승인 작업 효과, 증분 없음 | 기존 계획 유지 |
| NATURAL_RECOVERY | 외생 자연종료, 증분 없음 | 감시·불필요 정비 억제 |
| NO_FEASIBLE_LEVER | 현재 조치 공간에서 개선 불가 | 레버 개발·상향 보고 |
| MISDIRECTED / NO_PHYSICAL_EFFECT | 타깃 또는 효능 오류 | 진단·조치 개선 |
| GUARDRAIL_FAIL | 필수 기능·안전 위반 | 금지·중단 |
| INCONCLUSIVE / EVAL_ERROR | 관찰 부족, censoring, timeout | 재검증 |

태그는 다중 저장하고 배타적 최종 집계 우선순위는 사전 고정한다. RIGHT_WAIT는 현행 정책이 안전하고 사전 지정한 audit 대안에서 추가 조치의 의미 있는 편익이 없다는 근거를 확보하고 감시·재평가 조건을 충족한 경우만 인정한다. 전체 대안을 평가하지 못했다면 audit 집합 내 적절한 대기로 한정. 증거 부족을 자동으로 올바른 대기라고 선언하지 않는다. 근거: PHM 2021 https://doi.org/10.36001/phmconf.2021.v13i1.3009 ; ICH estimand https://doi.org/10.1136/bmj-2023-076316 ; SPO https://doi.org/10.1287/mnsc.2020.3922 .

### 8.3 분모와 로그

동일 평가 집합에서는 N=81을 고정한다. R_phys=ΣI(PHYSICALLY_RESOLVED)/N, R_accept=ΣI(ACCEPTED_RESOLUTION)/N, R_wait=ΣI(RIGHT_WAIT)/N, R_legacy=ΣI(기존 조건 성공)/N. 조치 가능한 사건의 조건부 성능도 함께 표시하되 headline의 81분모를 바꾸지 않는다. 확인 성공 S 및 unknown U를 보고하고 가능한 산술 범위 [S/N,(S+U)/N]를 표시할 수 있다. 이는 통계적 CI가 아니다. 여러 사건이 같은 run 비용을 공유하면 사건별 비용을 합산하여 공장 총액이라고 주장하지 않는다. 공장 전체 정책 비용을 별도 분석한다. 근거: Agarwal 2021 https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; Kahan 2024 https://doi.org/10.1136/bmj-2023-076316 .

| 그룹 | 필요한 로그(필드명 제안) |
|---|---|
| 재현 | event_id, pinned_moment_id, cause_type, board_id, seed_block, rng_stream_version, snapshot_hash, policy_version |
| 실행 | action_id, target, feasible, approved_order_id, action_start, action_finish, timeout, compute_wall_seconds, decision_sim_tick |
| 물리 | injected_fault_id, active_trace, severity_trace, first_stable_clear, observed_until, recurrence_count, actual_recovery_mechanism, quality/service trace |
| 경제 | paired costs by component, horizon, terminal_state, terminal_value, paired_delta, duplicate_cost_check |
| 검증 | invariant_checks, missing_reason, arm_status, evaluator_version |
| 판정 | physical_status, attribution_status, economic_status, risk_status, final_status, legacy_status, wait_status, reason |

기존 구현 필드명은 아니며 제안이다. 근거: https://www.swebench.com/SWE-bench/api/harness/ ; https://github.com/LLM4Ops/Cloud-OpsBench ; https://doi.org/10.1287/ijoc.2023.1273 .

## 9. 현재 6건의 해석, 적용 순서, 전이 불가 항목

[내부 관측/제안] 별도 표적 실험에서 6건 물리 제거 중 1건 경제 절 통과, 탈락 5건 중 3건 평균 이익 양수다. 기존 규칙이 양의 표본 평균을 가진 조치도 거부했음을 뜻한다. 그러나 새 NI 통과 여부, 증분 물리 회복, 재발 및 tail은 raw pair가 없어 not found. 특히 사람 1건은 자연 종료와 비교하지 않으면 조치 귀속이 불가능하다. 5/5 직접 정비 oracle을 81사건의 제품 추천 성공으로 환산하지 않는다. 60 physics evaluations가 정확히 몇 독립 paired seeds인지도 추정하지 않는다. 내부 자료: 질문 및 프로젝트 브리프, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F02/webgpt.md .

1. legacy 결과를 보존하고 물리/귀속/안전/경제/legacy 열을 추가한다.
2. 표적 20건의 원시 matched baseline/action, 실제 실행, clear, recurrence, 비용 장부, 종료 상태를 복구한다.
3. 자연종료와 기존 승인 작업을 별도 분류하고 레버 부재 및 추천 실패를 구분한다.
4. 사업적으로 정당화한 마진·위험 한도·평가 창을 사전 등록하고 긴 paired 실험을 시행한다.
5. 제품 추천과 oracle을 분리하고 16/92 순위 및 79초/120초 제약을 독립 개선 과제로 둔다.
6. 개발 및 봉인 시드를 분리해 새 판정과 기존 판정, 미정률, 원인별 분포 및 신뢰구간을 함께 공개한다.

근거: PHM 2021 평가창 https://doi.org/10.36001/phmconf.2021.v13i1.3009 ; SWE-bench https://www.swebench.com/SWE-bench/api/harness/ ; ICH estimand https://doi.org/10.1136/bmj-2023-076316 ; CRN https://doi.org/10.1287/opre.2021.2208 ; RL 통계 https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html .

| 조사 항목 | 상태/한계 |
|---|---|
| 2021–2026 PHM의 공통 실제 정비 실행+모든 시드 경제 무손실 규칙 | not found |
| 반도체 12공정 공통 안정화·재발 관찰 창 및 최소 의미 효과 | not found |
| TAKT의 M, q, ε, κ, 경제 위험 경계·보정치 | not found |
| 6개 clear의 원시 paired cost·clear time·recurrence | not found |
| SWEOps-Bench 2026 세부 Boolean 및 시간 벌점 | not found; 초록 확인, HTML 접근 실패 |
| ITBench SRE 공통 실제 remediation scorer | not found; 공식 초록 확인 |
| 실제 원인별 현장 발생률 및 신규 레버의 효능 | not found |
| GP/RL/CVaR 적용의 실제 TAKT 속도·경제 개선 및 현실 안전 검증 | not found |

임상 QALY 가격, C-MAPSS 연구의 비용 비율, 전력망 blackout 가중치, SWE-bench deterministic all-tests-pass 및 RL의 구체 선택값을 그대로 복사하지 않는다. 2026 SWEOps-Bench는 사전공개, Cloud-OpsBench는 진단 평가, PHM 2021은 가정 비용의 시뮬레이션 사례이다. 새 점수 계약은 외부 표준으로 확정된 것이 아니라 운영 목표와 물리 모델에 근거해 검증할 제안이다.

## 10. 최종 권고: 이웃 분야의 관점이 우리 사례에서 바꾸는 것

| 우리 사례 권고 | 지원 출처 |
|---|---|
| 원인 제거와 정상 기능 회귀 검사 분리, 경제는 별도 | Jimenez et al., 2024, ICLR https://proceedings.iclr.cc/paper_files/paper/2024/hash/edac78c3e300629acfe6cbe9ca88fb84-Abstract-Conference.html ; https://www.swebench.com/SWE-bench/api/harness/ |
| 증상 제거·실제 복구·진단 정확도·시간 독립 평가 | Chen, Yu, Chen, 2026, arXiv 사전공개 https://arxiv.org/abs/2611.06099 ; PHM Society 2026 https://data.phmsociety.org/phm-north-america-2026-conference-data-challenge/ |
| 종료 이후 방치 위험·잔존 비용 및 대기/정비를 함께 평가 | Khorasgani et al., 2021, PHM https://doi.org/10.36001/phmconf.2021.v13i1.3009 ; L2RPN WCCI 2022 https://adrienpavao.com/blog/l2rpn-report/l2rpn-report.html |
| 모든 시드 무손실 대신 사전 경제 NI·위험 한도, 치명적 안전은 별도 제약 | NICE PMG36 https://www.nice.org.uk/process/pmg36/chapter/economic-evaluation-2/ ; Zhang et al., 2025, IEEE TNNLS https://doi.org/10.1109/TNNLS.2023.3331304 ; Hengelbrock et al., 2025, BMC MRM https://doi.org/10.1186/s12874-025-02497-2 |
| 기존 승인 작업은 baseline, 자연종료·완화·대기 별도 채점 | Kahan et al., 2024, BMJ https://doi.org/10.1136/bmj-2023-076316 ; ICH E9(R1) https://www.ema.europa.eu/en/documents/scientific-guideline/ich-e9-r1-addendum-estimands-and-sensitivity-analysis-clinical-trials-guideline-statistical-principles-clinical-trials-step-5_en.pdf |
| paired 난수 블록 보존, CI·성능분포·미정률 및 조건부 partial pooling | Agarwal et al., 2021, NeurIPS https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; Wang et al., 2024, Pharmaceutical Statistics https://doi.org/10.1002/pst.2424 ; Pearce et al., 2022, Operations Research https://doi.org/10.1287/opre.2021.2208 |
| 추천의 결정 regret 및 제품 시간 예산 분리 평가 | Elmachtoub & Grigas, 2022, Management Science https://doi.org/10.1287/mnsc.2020.3922 ; Pearce et al., 2022, Operations Research https://doi.org/10.1287/opre.2021.2208 |
