---
id: F05-astra
question_id: F05
domain: factory-sim
source: astra
title: 전력으로 운전 상태 가르기 · 상태별 사전학습(데이터가 얇을 때)
origin: 무백의 AMS 방향 — 상태 먼저(완전 꺼짐 · 대기 · 풀가동 · 초기 생산), 상태별 패턴 · 룰 · 순위, 공통 + 상태별 사전학습
---
# F05 · 전력으로 운전 상태 가르기 · 상태별 사전학습(데이터가 얇을 때)
- 조사: gpt-6.2-astra(high) · 2026-11-28 10:39 KST
- 질문 문서: queue/F05-power-state-identification.md

## 요약
- [확립] 설비별 전력과 공장 총전력은 다른 관측이다. 실제 MEMS 팹에서는 생산량이 거의 두 배가 되는 동안 에너지 수요가 거의 일정했다. 설비 전력·상태 통신·로트 동작을 먼저 정렬한다. [1–4]
- [관행·제안] 운전 상태는 확률과 지속시간으로 전달한다. 전환과 판정 유보를 명시하고, 확신이 낮은 구간을 정상 패턴 학습에 섞지 않는다. [5–8]
- [관행·제안] 공통 모형부터 학습하고 상태별 평균·한계부터 분리한다. 새로운 운전 주기에서 상태별 오경보와 고장 설비 적중률이 함께 개선될 때만 분리를 확대한다. [9–13]

## (a) 설비 전력과 공장 전력에서 구별할 수 있는 상태
[확립] SEMI E167-1213은 호스트가 생산 설비의 절전모드를 시작·종료하기 위한 메시지와 상태 거동을, E175-1116은 생산 설비가 하위 시스템의 절전 수준을 관리하는 통신을 규정한다. 공개 초록에서 off/idle/full/ramp 네 상태를 분류할 kW 경계나 인식 정확도는 찾지 못함. 구현 시에는 명령 전송과 설비가 보고한 실제 상태 변경을 서로 다른 시각으로 저장한다. [1,2]

| 공개 연구 | 측정 대상·방법 | 확인한 성능과 적용 범위 |
|---|---|---|
| 중소 제조 장비 전류 | [확립] 가우스 혼합모형(Gaussian mixture model, GMM)으로 정지·유휴·작업 전류 군집을 구분했다. [4] | 상태의 독립 정답이 없어 훈련을 비지도 방식으로 했다. 군집 분리 정도를 실제 네 상태 정확도로 바꿀 근거는 찾지 못함. [4] |
| 브라질 사료 공장 IMDELD | [확립] 비침습 부하 분석(non-intrusive load monitoring, NILM)은 합산 계측에서 개별 기기의 부하를 역추정한다. 1 Hz, 최대 111일, 중장비 8종과 회로 계측을 포함했다. [5] | 2020년 학위논문에서 장비별 켜짐/꺼짐 평균 F1은 WaveNILM 0.93±0.07, 요인 은닉 마르코프 모형(FHMM) 0.79±0.12였다. F1은 2TP/(2TP+FP+FN)이며, 이 수치는 램프업을 포함한 다분류 정확도가 아니다. [5] |
| 반도체 팹 실측 | [확립] Branham·Gutowski의 MEMS 팹에서는 지원 설비가 총 에너지의 58%를 사용했고, 일부 공정 도구는 웨이퍼 가공 중과 사이에 전력이 비교적 일정했다. [3] | 전력 크기 하나로 유휴와 생산을 구분할 수 없는 구간이 있다. 이 팹에서 전력만으로 질문의 네 상태를 분류한 정확도는 찾지 못함. [3] |

[확립·모형] P(t)를 유효전력(kW)으로 쓰고 전력량계(kWh)를 사용할 때는 인접 누적값 차이를 실제 경과시간(h)으로 나눠 구간 평균 kW를 얻는다. GMM은 p(x)=Σ_sπ_s N(x;μ_s,Σ_s)로 상태 확률을 낸다. 은닉 마르코프 모형(hidden Markov model, HMM)은 여기에 전이행렬 A를 더해 p(s_t|x₁:ₜ)∝p(x_t|s_t)Σ_j A_js p(s_{t−1}=j|x₁:ₜ₋₁)로 온라인 판정한다. 변화점 검출은 마지막 변화 이후 경과한 길이의 분포를 추정하므로 전환 후보 시각을 주지만 상태의 이름은 별도 증거로 붙여야 한다. [4–7]

[관행·제안] 공장 상태는 총전력 한 값으로 정의하기보다 ‘가동 설비 수, 램프업 설비 수, 생산 중인 병목, 기저 유틸리티 전력’을 함께 기록한다. 합산 관측 P_plant=P_base+Σ_jP_j+ε에서 유사한 두 장비의 부하가 같으면 켠 장비를 바꿔도 총전력이 같다. 장비 계측이 없거나 정답 통신과 충돌하면 그 후보들을 모호 상태로 반환한다. [1–5]

## (b) 전환·스파이크에서 오분류를 줄이는 방법
[확립] 이력현상(hysteresis)은 상향·하향 경계를 다르게 두고, 지속 지연(on/off delay)은 기준 충족이 유지돼야 상태를 바꾸는 방식이다. 보통 HMM의 상태 체류 길이는 자기 전이확률 A_ss에 대해 P(D=d)=A_ss^(d−1)(1−A_ss)인 기하분포다. 은닉 준마르코프 모형(hidden semi-Markov model, HSMM)은 상태별 체류분포를 명시해 램프업 같은 짧은 구간과 긴 유휴 구간을 다르게 모델링한다. [6,8]

[관행·제안] ① 정상 작업주기와 정지·기동 기록을 나누고 안정 구간의 전력 중앙값, 잔차 분위수(kW), 차분 기울기(kW/s)를 계산한다. ② 유휴→가동 경계를 넘었다 되돌아오는 정상 스파이크 길이와 진짜 램프 길이(초)를 분리한다. ③ 높은 경계 h_on, 낮은 경계 h_off, 최소 지속시간 d를 후보로 삼아 검증 주기에서 시간당 거짓 전환과 실제 전환 지연을 비교한다. 샘플 간격 Δt에서 연속 필요 표본은 ceil(d/Δt)개다. 관측 주기가 바뀌면 초 단위 규칙을 다시 변환한다. [4,6–8]

[관행·제안] 실제 램프의 기울기·지속시간 범위를 레시피별로 측정한다. 한 샘플의 급등은 원자료에 남기고 ‘전환 후보’로만 표시한다. 지속 상승과 뒤따르는 안정 가동으로 기동을 확인하되, 미래 표본을 사용한 오프라인 라벨과 그 시점까지의 온라인 판정을 구분한다. 스파이크와 실제 램프 길이가 겹치면 지속시간만으로 가르지 말고 모터 기동·레시피 시작을 조회하거나 유보한다. 전환 억제용 필터가 고장 검출 신호를 지우지 않도록 두 신호 경로를 유지한다. [1,2,4,6–8]

## (c) 자료가 적은 상태의 사전학습
[확립] 확률적 주성분분석(probabilistic PCA)의 혼합모형은 상태별 x=μ_s+W_s z+ε에서 z~N(0,I), ε~N(0,σ_s²I)를 두고 여러 저차원 분포를 혼합한다. 정상 부하 패턴이 상태마다 다르면 같은 원자료에 한 개의 평균과 공분산을 적용하는 것과 다른 예측분포를 낸다. 혼합 성분이 실제 운전 상태와 대응하는지는 별도 검증이 필요하다. [4,9]

[관행·제안] 센서 단위 변환과 특징 계산, 같은 기종의 시간 특징 추출기는 공유한다. 정상 평균·분산·잔차 한계부터 상태별로 풀고, 더 복잡한 상태별 투영은 보류한다. 부분 결합(partial pooling)의 가장 단순한 예가 μ_s~N(μ₀,τ²), 관측분산 σ²의 정상모형이다. 독립 표본 n_s일 때 추정 평균은 w_s x̄_s+(1−w_s)μ₀, w_s=τ²/(τ²+σ²/n_s)다. 시간 상관이 강하면 겹치는 창 수를 독립 n_s로 넣지 않고 주기·시프트 수준 변동으로 불확실성을 추정한다. [9,10,13]

[관행·제안] 다중 과제 학습(multi-task learning)은 공통 표현 h_θ(x)와 상태별 소수 매개변수 φ_s를 두고 Σ_s w_s L_s(θ,φ_s)+λΣ_s‖φ_s−φ₀‖²를 최소화하는 방식으로 시험한다. 모의 사전학습은 운전 주기, 부하, 잡음, 센서 누락, 램프 길이를 무작위화한 정상 배치에서 진행한다. Tobin 등의 도메인 무작위화(domain randomization) 시연은 로봇 시각 과제였다. 제조 전력에 적용할 때는 실제 또는 독립 모의 배치로 전이 오차를 따로 평가한다. [11,12]

## (d) 언제 전체 모형이 더 나은가
[확립·산술] 한 상태의 정상 평균을 추정하는 단순 예에서 독립 분리 추정의 평균제곱오차는 σ²/n_s, 공통값 μ₀가 알려졌다면 이를 그대로 쓴 오차는 (μ₀−μ_s)²다. 군간 평균 차가 작고 n_s가 작으면 후자가 더 작다. μ₀도 추정했다면 그 추정분산을 더해야 한다. 반대로 상태별 정상 분포가 멀거나 과제가 충돌하면 공유 학습이 불리한 음의 전이(negative transfer)도 생긴다. [10,11,13]

[관행·제안] 같은 주기 묶음으로 전체 공유·완전 분리·부분 결합 세 모형을 비교한다. 레시피/시드 단위의 바깥 검증에서 상태별 F1, 전환 경계 오차(초), 정상 가동시간당 오경보, 고장 설비 Hit@3, 유보율을 산출한다. 긴 정상 유휴가 전체 정확도를 올리는 효과를 보기 위해 상태별·동일 가중 평균을 같이 낸다. 정답 상태를 준 실행과 추정 상태를 준 실행의 차이가 상태 판정 손실이다. 표본이 적어 개선 방향이 검증 묶음마다 뒤집히면 공통 모형을 유지한다. [5–7,10,13]

## (e) 센서 추가·상태비율 변화 때의 갱신
[확립] 레이블 이동(label shift)은 p(s)가 바뀌되 p(x|s)는 유지되는 경우다. Lipton 등은 혼동행렬이 가역적일 때 추정기의 예측 분포로 상태비 변화를 추정하는 방법을 제시했다. 유휴와 가동을 구별하지 못해 혼동행렬이 거의 특이면 보정도 불안정하다. [14]

[관행·제안] 상태 비율만 변한 경우 독립 상태 로그로 p(x|s)와 상태별 오경보를 확인하고 사전확률부터 조정한다. 특정 상태에서 같은 레시피의 잔차와 오경보가 지속 악화되면 그 상태의 기준선을 재적합한다. 단위·센서 교체·태그 재매핑·샘플링 변경은 스키마 변경으로 기록하고 기존 채널만으로 동작하는 경로와 신규 채널 포함 경로를 동일 배치에서 비교한다. 새 채널의 계측 보정·누락 패턴과 시간 정렬이 확인될 때까지 기존 기준을 사용한다. [4,9,13,14]

## 우리 경우의 권고
| 권고 | 근거 |
|---|---|
| 각 기계에서 상태·확률·판정 시각·보조 통신 태그를 출력한다. ‘전부하’의 정답은 설비별 생산 명령·레시피와 같이 정의하고 공장 총전력으로 강제하지 않는다. | [1–7] |
| 상태 확인 전의 램프·고장 스파이크는 별도 관측으로 보존한다. 검증 주기에서 이력 폭(kW), 기울기(kW/s), 체류시간(s)을 함께 선택한다. | [6–8,13] |
| 공통 표현 + 상태별 평균·한계를 첫 후보로 두고, 현재 62개 주입 시점은 그룹 단위 평가에 쓴다. 상태별 오경보와 후속 상위 설비 적중을 함께 통과한 모델만 승격한다. | [질문,9–14] |

## 출처
[1] SEMI · E167-1213, Specification for Equipment Energy Saving Mode Communications · 2013 · https://store-us.semi.org/products/e16700-semi-e167-specification-for-equipment-energy-saving-mode-communications-eesm
[2] SEMI · E175-1116, Specification for Subsystem Energy Saving Mode Communication · 2016 · https://store-us.semi.org/products/e17500-semi-e175-specification-for-subsystem-energy-saving-mode-communication-sesmc
[3] M. S. Branham, T. G. Gutowski · Deconstructing Energy Use in Microelectronics Manufacturing: An Experimental Case Study of a MEMS Fabrication Facility · Environmental Science & Technology, 2010 · https://web.mit.edu/ebm/www/Publications/Branham-Gutowski-est.pdf
[4] S. Seyedzadeh 등 · Optimising Manufacturing Efficiency: A Data Analytics Solution for Machine Utilisation and Production Insights · Journal of Manufacturing and Materials Processing, 2025 · https://www.mdpi.com/2504-4494/9/7/210
[5] P. B. de M. Martins · Non-intrusive industrial load monitoring on a factory in Brazil · UFRJ 학위논문, 2020 · https://pantheon.ufrj.br/items/f63ecea4-8118-43f6-a04d-5d3781afc728
[6] M. J. Johnson, A. S. Willsky · Bayesian Nonparametric Hidden Semi-Markov Models · JMLR, 2013 · https://jmlr.org/papers/v14/johnson13a.html
[7] R. P. Adams, D. J. C. MacKay · Bayesian Online Changepoint Detection · 연구 원고, 2007 · https://www.cs.princeton.edu/~rpa/pubs/adams2007changepoint.pdf
[8] Emerson · Alarm Rationalization · 제조사 백서, 발행연도 확인 못 함 · https://www.emerson.com/content/dam/emerson/en/systems-and-software-syss/deltav-distributed-control-system-dcs/white-papers/documents/alarm-rationalization.pdf
[9] M. E. Tipping, C. M. Bishop · Mixtures of Probabilistic Principal Component Analyzers · Neural Computation, 1999 · https://www.microsoft.com/en-us/research/publication/mixtures-of-probabilistic-principal-component-analyzers/
[10] B. Carpenter · Hierarchical Partial Pooling for Repeated Binary Trials · Stan case study, 2016 · https://mc-stan.org/learn-stan/case-studies/pool-binary-trials.html
[11] Stanford Hazy Research · When Multi-Task Learning Works — And When It Doesn’t · ICLR 연구진 해설, 2020 · https://hazyresearch.stanford.edu/blog/2020-03-01-multi_task_transfer_learning
[12] J. Tobin 등 · Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World · IROS, 2017 · https://arxiv.org/abs/1703.06907
[13] G. C. Cawley, N. L. C. Talbot · On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation · JMLR, 2010 · https://www.jmlr.org/beta/papers/v11/cawley10a.html
[14] Z. C. Lipton, Y.-X. Wang, A. Smola · Detecting and Correcting for Label Shift with Black Box Predictors · ICML, 2018 · https://proceedings.mlr.press/v80/lipton18a
