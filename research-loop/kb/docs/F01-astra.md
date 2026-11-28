---
id: F01-astra
question_id: F01
domain: factory-sim
source: astra
title: 설비 겨냥 — 진짜 문제 설비를 상위 몇 위 안에 넣기 · 후보를 빨리 거르기
origin: AMS 깔때기 근본 원인(11-10) — 위치 14/71 · 후보 평가 1개에 79초
---
# F01 · 설비 겨냥 — 진짜 문제 설비를 상위 몇 위 안에 넣기 · 후보를 빨리 거르기
- 조사: gpt-6.2-astra(high) · 2026-11-28 10:29 KST
- 질문 문서: queue/F01-fault-localization-topk.md

## 요약
- [확립] 하류 편차에는 상류에서 물려받은 변동과 해당 설비가 새로 만든 변동이 섞인다. 동일 로트의 경로와 도착 시각으로 정렬한 뒤 단계별 예측잔차를 순위에 포함한다. [1,2]
- [관행·제안] 후보에 진짜 설비가 들었는지, 그 후보에 실제로 쓸 조치가 있는지, 정밀 모의에서 효과가 확인됐는지를 별도로 센다. [5,9,11]
- [설계 산술] 질문의 120초와 약 79초를 적용하면 정밀 모의 두 번은 약 158초다. 남는 약 41초는 사전 평가와 실행 준비를 합친 예산이다. [질문,9,10]

## (a) 무엇을 찾아내는지 먼저 정한다
[확립] 변동 전파 모형(stream of variation)의 직렬 특수형을 단계 s에서 x_s=A_s x_{s−1}+B_s u_s+w_s, y_s=C_s x_s+v_s로 쓴다. x는 제품의 잠재 편차, u는 해당 단계의 변동원, y는 계측값, w와 v는 공정·계측 오차다. x와 y는 각 품질 특성의 단위를 갖고 행렬은 그 단위 간 변환을 포함한다. 로트가 병렬 장비를 경유하면 실제 경로에 해당하는 행렬을 쓴다. 서로 다른 고장의 관측 서명이 같으면 하류 측정만으로 둘을 구별할 수 없다. [1]

[확립] 주성분분석(principal component analysis, PCA)의 제곱예측오차(SPE)는 표준화한 관측 벡터와 정상 부분공간 투영의 거리 제곱이다. 기여도 도표(contribution plot)는 지수를 크게 만든 측정 변수를 표시한다. 재구성 기여도(reconstruction-based contribution, RBC)는 후보 방향 d를 따라 이상을 제거할 때 지수 J(x)=xᵀMx가 얼마나 줄어드는지 잰다. 감소량은 J(x)−min_f J(x−fd)=(dᵀMx)²/(dᵀMd), dᵀMd>0이다. 논문의 정확 진단 보장은 식별 가능한 큰 단일 센서 고장 조건에 국한된다. 여러 센서가 정상적으로 반응한 설비 고장은 별도 문제다. [2]

| 자료와 정답 단위 | 확인한 결과와 해석 |
|---|---|
| 테네시 이스트먼(Tennessee Eastman), 교란 종류·변수 | [확립] Lou 등의 표 3은 냉각수 입구 온도 변동과 밸브 고착을 별개 교란으로 기술한다. 표 4의 백분율은 검출률이다. 이 연구에서 우리와 같은 사건별 설비 Hit@3은 찾지 못함. [3] |
| SECOM, 생산품 합격·불합격 | [확립] 2008년 공개본은 1,567건, 불합격 104건이며 정답은 검사 결과와 시각이다. 공개 레이블에서 개별 사건의 원인 설비 정답은 찾지 못함. 특징 선택의 분류오차로 설비 적중률을 계산할 수 없다. [4] |
| 다단계 제조, 공정 경로·측정 위치 | [확립] Huang·Shi는 경로와 측정 배치의 진단 가능성을 분석했다. 공개 사건별 설비 순위와 공통 시험 분할까지 갖춘 해당 연구의 Hit@k 수치는 찾지 못함. [1] |
| RCAEval, 장애를 주입한 서비스 | [확립] 2025년 논문 표 6, RE2 Train Ticket의 6종 장애 평균에서 측정값 기반 BARO는 AC@1 0.67, AC@3 0.82, Avg@5 0.80이었다. Avg@5는 k=1…5 점수의 평균이다. 이는 서비스 정답을 가린 순위 평가의 선례다. 반도체 설비의 기대 정확도는 별도 측정한다. [5] |

## (b) 전파와 시간차를 순위에 반영한다
[관행·제안] 기준선으로 운전 상태별 정상 평균·표준편차로 계산한 |z| 최대값을 보존한다. 고장 바로 옆에 민감한 센서가 있고 같은 상태의 잡음 크기를 아는 경우 유용하다. 반대로 y₂=A₂x₁이면 A₂의 이득이 클수록 2단계 편차가 커져도 새 교란 u₂는 0일 수 있다. 같은 로트가 후단에 도착하기 전의 관측은 그 로트에서 전파됐다는 증거에서 제외한다. [1,2]

[확립] 그레인저 인과성(Granger causality)은 X의 과거를 더했을 때 Y 예측의 잔차분산이 감소하는지 본다. 스칼라 Y의 점수는 ln(제한 모형 분산/전체 모형 분산)이다. 전달 엔트로피(transfer entropy)는 I(X과거;Y현재 | Y과거, 공변량 과거)로 쓸 수 있다. 공동 가우스 조건에서 자연로그 단위의 두 점수는 G=2T 관계다. PCMCI는 시차가 있는 조건부 독립성 검정을 결합한다. [6,7]

[논쟁·적용 한계] 시차 선후만으로 정비 효과가 식별되는지는 공통 원인, 피드백, 센서 누락에 달려 있다. 레시피와 운전 모드가 함께 변하는 구간을 분리하고 로트별 운송·대기 시간을 먼저 맞춘다. 그 뒤 정상 자료로 계산한 혁신잔차 y_s−E(y_s|상류 이력, 상태)의 순위와 최초 이상 시각을 함께 제시한다. 물리적으로 구별되지 않는 두 설비는 공동 후보로 표시한다. [1,6,7]

## (c) 작은 사건 집합에서 순위를 결합한다
[관행·제안] 먼저 원시 |z|, 단계별 잔차/RBC, 시차·경로 적합도의 세 설비 순위를 독립 산출한다. 역순위 융합(reciprocal rank fusion)은 S(j)=Σ_m 1/(c+r_m(j))이다. 원 논문은 정보검색 검증 전에 c=60을 고정했다. 설비 후보가 적으면 점수 차가 작아지므로 동점 규칙도 고정하고 단일 순위와 나란히 평가한다. [2,7,8]

[관행·제안] 학습 순위화(learning to rank)는 같은 사건 안에서 원인 설비가 다른 후보보다 높은 점수를 얻도록 가중치를 학습하는 비교군으로 둔다. 주입 시점·시드가 같은 사건을 한 묶음으로 나누고, 내부 묶음에서만 가중치와 시차를 선택한 뒤 바깥 묶음에서 단 한 번 채점한다. 단일 정답일 때 Hit@k=Σ_i 1[정답 순위_i≤k]/N이다. 후보 누락도 0점으로 두고 고장군별 분자·분모, 무작위 기준 min(k,M)/M(후보 M개)을 병기한다. [5,8,12]

## (d) 120초 안에서 후보를 평가한다
[확립] 순차 절반 탈락(successive halving)은 작은 자원을 여러 후보에 주고 상위 일부에 자원을 늘린다. Hyperband는 초기 후보 수와 후보당 자원량이 다른 여러 경주를 조합했다. 2018년 JMLR 논문에서 일부 심층학습·커널 최적화 문제의 경쟁 방법 대비 시간 단축은 10배를 넘었다. 이 수치는 공장 조치 평가의 절감률로 이전할 수 없다. [9]

[확립] 최적 계산예산 배분(optimal computing budget allocation, OCBA)은 고정 반복 수에서 최선의 후보를 고를 확률을 높인다. 동일 비용 반복, 현재 최선 b와 비교한 격차 δ_i, 결과 표준편차 σ_i에 대해 비최선 후보끼리 N_i/N_j≈(σ_i/δ_i)²/(σ_j/δ_j)²이다. 분산이 크거나 박빙인 후보에 반복을 더 준다. 반복 관측이 없는 온라인 한 건으로 분산을 추정할 수 없으므로 오프라인 실험에 우선 적용한다. [10]

[관행·제안] ① 12단계의 설비 상위 3개에서 현재 충족되는 조치 전제조건을 검사한다. ② 과거 동일 상태의 무조치·조치 쌍으로 대리모형(surrogate model)을 학습해 예상 손실 감소량을 산출한다. ③ 짧은 구간 모의로 후보를 경주시켜 상위 하나만 정밀 모의한다. 단기 모의 종료 후에야 효과가 나타나는 조치는 별도 층으로 보존한다. 사전에 전체 길이 정답으로 저충실도 순위의 상위 후보 보존율과 탈락 오류를 측정한다. [1,9,10]

[관행·제안] 약 79초가 대표 실행시간이라면 3개를 직렬 사전 평가할 때 후보당 허용시간은 (41초−공통 준비시간)/3 이하이다. 실제 배치는 정밀 실행시간의 상위 분위수와 마감 초과율로 결정한다. 탈락 후보에도 가끔 정밀 평가를 배정해 최선 조치를 놓친 빈도를 잰다. 정밀 모의 2건을 주장하려면 격리 병렬 실행 또는 실측한 단축 시간이 필요하다. [질문,9,10]

## (e) 검사와 수리를 한 의사결정에 넣는다
[확립] 의사결정론적 고장처리(decision-theoretic troubleshooting)는 관측, 수리, 구성 변경 뒤 관측을 허용하고 후속 비용을 비교한다. 상호배타적 단일 고장, 확실한 수리, 고정 비용 c_i에서 i를 먼저 할 조건은 c_i+(1−p_i)c_j ≤ c_j+(1−p_j)c_i, 곧 p_i/c_i≥p_j/c_j다. p_i는 현재 증거를 조건으로 한 원인 확률이다. [11]

[관행·제안] 검사값 Z의 순정보가치는 min_a E[L(a)]−E_Z[min_a E(L(a)|Z)]−검사비다. L에는 정지시간·폐기·잘못된 정비 비용을 같은 단위로 넣는다. 양수면 검사할 이유가 있다. 싸고 가역적인 수리가 곧 시험이면 수리 후 상태를 관측하고 실패 가능성을 반영해 순위를 갱신한다. 질문의 직접 정비 5/5는 정답을 제공한 조건의 실험이다. 운영 순위 16/92와 곱해 해소율을 예측할 근거는 없다. [질문,11]

## 우리 경우의 권고
| 권고 | 근거 |
|---|---|
| 같은 사건 집합에서 현재 기준과 새 순위의 Hit@1·3 및 상위 3개 안에 가용 조치가 있는 비율을 쌍으로 기록한다. 기존 14/71과 복수 허용 42/71은 허용 후보 수를 확인한 뒤 비교한다. | [질문,5,12] |
| 로트 경로와 지연 보정 잔차를 먼저 추가하고 RRF 가중치를 고정한다. 후보 추출 실패와 최종 선택 실패를 따로 기록한다. | [1,2,5,8] |
| 120초 재생마다 사전 평가 수, 정밀 평가 수, 초과시간, 무조치 대비 손실을 남긴다. 마지막 0/81에는 자연 종료와 조치 불가 사건의 수를 병기한다. | [질문,9–11] |

## 출처
[1] Q. Huang, J. Shi · Stream of Variation Modeling and Analysis of Serial-Parallel Multistage Manufacturing Systems · Journal of Manufacturing Science and Engineering, 2004 · https://citeseerx.ist.psu.edu/document?doi=65d706c9c8d7505a1652da940dca169f8ea37fae&repid=rep1&type=pdf
[2] C. F. Alcala, S. J. Qin · Reconstruction-based contribution for process monitoring · Automatica, 2009 · https://cal.unibg.it/wp-content/uploads/thesis/13-Alcala-Qin-Automatica-Reconstruction-based-contribution-for-process-monitoring.pdf
[3] Z. Lou 등 · Minimalist module analysis for fault detection and localization · Scientific Reports, 2021 · https://www.nature.com/articles/s41598-021-02676-3.pdf
[4] UCI Machine Learning Repository · SECOM · 2008 · https://archive.ics.uci.edu/dataset/179/secom
[5] L. Pham 등 · RCAEval: A Benchmark for Root Cause Analysis of Microservice Systems with Telemetry Data · WWW Companion, 2025 · https://arxiv.org/pdf/2412.17015
[6] L. Barnett, A. B. Barrett, A. K. Seth · Granger causality and transfer entropy are equivalent for Gaussian variables · Physical Review Letters, 2009 · https://arxiv.org/abs/0910.4514
[7] J. Runge 등 · Detecting and quantifying causal associations in large nonlinear time series datasets · Science Advances, 2019 · https://pubmed.ncbi.nlm.nih.gov/31807692/
[8] G. V. Cormack, C. L. A. Clarke, S. Büttcher · Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods · SIGIR, 2009 · https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf
[9] L. Li 등 · Hyperband: A Novel Bandit-Based Approach to Hyperparameter Optimization · JMLR, 2018 · https://jmlr.org/papers/v18/16-558.html
[10] C. H. Chen, J. Xu, E. Yücesan · Adaptive Intelligence: Combining Digital Twin Precision with AI Foresight for Real-Time Decision Making · Winter Simulation Conference, 2025 · https://www.informs-sim.org/wsc25papers/inv197.pdf
[11] J. S. Breese, D. Heckerman · Decision-Theoretic Troubleshooting: A Framework for Repair and Experiment · UAI, 1996 · https://www.microsoft.com/en-us/research/wp-content/uploads/1996/03/Decision-Theoretic-Troubleshooting-A-Framework-for-Repair-and-Experiment.pdf
[12] G. C. Cawley, N. L. C. Talbot · On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation · JMLR, 2010 · https://www.jmlr.org/beta/papers/v11/cawley10a.html
