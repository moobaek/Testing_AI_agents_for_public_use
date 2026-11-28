---
id: X051-webgpt-adjacent
question_id: X051
domain: quality-metrology-maintenance
source: webgpt-adjacent
title: 자기상관이 있는 공정의 관리도
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #28 — 센서가 연속적으로 비슷한 값을 내는 공정에서 허위 경보가 늘어나는 원인을 분리하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X051 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X051 — 자기상관 공장 신호를 순차 변화검출·제어공학·공중보건·기계학습·정비 최적화의 관점에서 다시 설계하기

조사일: 2026-11-28. 조사 범위: 2021–2026년의 인접 분야 원저 중심, 그 결과의 TAKT/AMS 이전 가능성. 일반 채팅의 웹 검색을 사용했으며 Deep Research는 사용하지 않았다.

## 0. 기존 보고서와의 관계, 요약, 판정

기존 X051 일반 조사 원문을 GitHub에서 읽었다(685줄, blob SHA 109287185f44189e7142ddbd8587b35eff31173f). 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X051/webgpt.md . 기존 보고서는 이미 I–MR 분산 과소추정, AR(1)·ARX·Kalman 혁신, EWMAST, ARL, NIST 비교, ISO, Tennessee Eastman 공개자료, 합성 AR(1) 실험, 참값과 검사/정비 분리를 폭넓게 다뤘다. 이번에는 그 일반론이나 기존 수치표를 재작성하지 않고, **정상 기준 자체의 불확실성, 동역학 변화, 다중 고장 가설, 순차적 오류 보장, 실제 계측과 제어의 피드백, 개입의 인과효과와 생산능력 의사결정**을 다른 분야에서 가져온다.

결론은 다음과 같다.

1. **확립된 조건부 결과:** 정상 조건부 분포를 제대로 지정할 수 있으면 시점별 likelihood ratio를 이용한 순차검출이 가능하다. 전력계통 교란과 같은 AR 잠재신호의 출현에서는 관측의 시간의존성을 활용한 재귀형 검출기가 주변분포만 사용한 검출보다 유리한 사례가 있다. 단, 정상도 상관된 우리 경우에 그 논문의 최적성 정리를 그대로 적용할 수는 없다. Sun & Zou (2024), IEEE Transactions on Information Theory: https://doi.org/10.1109/TIT.2024.3384510 ; 저자 공개 원고 https://arxiv.org/abs/2310.08789 .
2. **확립된 조건부 결과:** 정상 기준 추정마다 실제 오경보 위험이 다르므로 여러 기준판의 평균 ARL만으로 안전하다고 말할 수 없다. Phase I의 전체 이력 오경보 확률과 Phase II의 최초 경보까지의 기대 관측 수를 구분하고, 기준판별 위험의 상위 꼬리 또는 조건부 ARL 하한을 검증한다. Weiß, Steuer, Jentsch, Testik (2018), Computational Statistics & Data Analysis: https://doi.org/10.1016/j.csda.2018.07.013 ; Yao et al. (2023), Journal of Quality Technology: https://doi.org/10.1080/00224065.2022.2139783 .
3. **최근의 연구 방향:** 정규분포가 아닌 조건부 분위수, 비모수 e-detector, 알려지지 않은 고장 크기의 window-limited CUSUM, 검출과 진단을 분리한 물리·ML 결합 등이 후보가 된다. 각각의 유효성 조건과 보정 기준이 달라 보편적 대체재는 아니다. https://proceedings.mlr.press/v202/xu23r.html ; https://doi.org/10.51387/23-NEJSDS51 ; https://doi.org/10.1109/TIT.2023.3274646 ; https://doi.org/10.1016/j.measurement.2026.120416 .
4. **외부 실험에 근거한 이전 권고:** 건물 HVAC의 센서 오류 주입과 제어반응 자료처럼 '진짜 물리량, 계측기에 전달한 가짜 값, 제어기 명령, 실제 동작, 독립 고장 라벨'을 분리한다. 의료 감시에서는 기준 이력의 이상에 의해 검출기 순위가 바뀌는 실험이 보고됐다. https://doi.org/10.1038/s41597-023-02197-w ; https://doi.org/10.1002/sim.70075 .
5. **설계 권고(표준의 명령 아님):** 경보를 곧바로 정비로 바꾸지 말고 검사 정보가치 및 생산 기회비용과 비교한다. 정비 효과를 검사 빈도가 달라진 생산계측 결과만으로 추정하지 않는다. https://doi.org/10.1287/mnsc.2022.4547 ; https://doi.org/10.1016/j.cie.2023.109856 ; https://doi.org/10.1001/jama.2022.21383 .

근거 분류: [확립] 명시된 가정 아래 정리·수식·공식 표준 범위. [연구 결과] 특정 논문 조건의 실험/관측으로 외삽 금지. [실무 후보] 널리 쓰이거나 공개 도구에 있는 절차, 우리 시스템 적용은 미검증. [제안] 이번 보고서의 설계·유도·자체 계산. [not found] 이번 검색에서 검증 근거를 찾지 못함. 어떤 논문이 우수성을 주장했다는 사실과 우리 판에서 우수함은 다르다.

가정: 실제 프로젝트의 독립 기준계측 시계열, 센서별 분포, 샘플 간격, 정비시간·비용표는 제공되지 않았다. 내부 01-FACTORY-SIM-BRIEF.md의 운전상태별 AMS와 물리적 해소/경제성의 별도 판정 원칙을 배경으로만 사용한다(2026-11-28 내부 요약; 수치는 잠정). 공장센서 샘플 간격을 물류 시뮬레이터의 틱과 동일하다고 가정하지 않는다. 아래 자체 실험의 수치는 연구자가 정한 무차원 시험 조건이다.

## 1. 다른 산업의 문제를 동일한 형태로 번역하기

| 분야 | 원래 문제와 대응 관계 | 이전 가능 | 이전 금지 또는 제한 | 원저/기관 URL |
|---|---|---|---|---|
| 전력·통신 순차검출 | 백색 계측 잡음에 AR 교란이 생김; 고장의 발현 자체가 동적 | 정상/고장 각각의 조건부 우도, 숨은 상태 검출, 고장 크기 추정 | 정상 iid라는 논문 가정을 우리 정상 상관 신호에 이식 금지 | Sun & Zou 2024, IEEE TIT, https://doi.org/10.1109/TIT.2024.3384510 |
| 공중보건 | 이전 유행으로 오염된 기준, 계절·추세가 있는 환자 건수 | Phase I 오염 내성 시험, 동일 specificity 비교, 노출량 보정 | 환자 수의 분포나 월별 검출률을 웨이퍼 센서 ARL로 바꾸지 않음 | Gopaluni et al. 2025, Statistics in Medicine, https://doi.org/10.1002/sim.70075 |
| 처방약 유통 감시 | 추정모수와 상관이 있는 Phase I 개별관측 | 전체 이력 FAP의 보정, 이상 후보 재검증 | 소급 검사 결과를 온라인 감지 성능이라 부르지 않음 | Yao et al. 2023, JQT, https://doi.org/10.1080/00224065.2022.2139783 |
| 항공 제어 | 실제 비행상태와 센서 bias/gain, 정상 기동의 구별 | 물리 모델, 다른 센서로 교차 확인, 혁신과 bias/gain 동시 감시 | 항공기의 샘플 속도, 지연, 위험 한계의 직접 적용 | Mersha, Dai, Hirota 2026, Measurement, https://doi.org/10.1016/j.measurement.2026.120416 |
| 건물 HVAC | 센서 편향이 폐루프 제어에 전달되어 물리 상태까지 바꿈 | 참값·spoofed 센서값·제어명령·실제 밸브 위치와 주입 라벨 | 합성 참값을 현장 독립 교정의 증거로 간주 금지 | Granderson et al. 2023, Scientific Data, https://doi.org/10.1038/s41597-023-02197-w |
| 금융 리스크 | 변동성이 조건부로 달라지며 꼬리 위험 감시 필요 | 조건부 분산·분위수 모형; 평균의 3σ 대신 예측분포 보정 | 금융수익률의 손실함수나 VaR 한계를 제품 규격으로 사용 금지 | Lee 2024, Applied Stochastic Models in Business and Industry, https://doi.org/10.1002/asmb.2865 ; Lee, Kim, Oh 2024, Economics Letters, https://doi.org/10.1016/j.econlet.2024.111597 |
| 시계열 ML | 다양한 이상 라벨, 점수와 평가 지표의 편향 | 공정하게 튜닝·평가한 단순/복잡 모델 비교, 구간 라벨 | offline reconstruction·전체 시계열 정규화를 실시간 검출과 혼동 금지 | Liu & Paparrizos 2024, NeurIPS D&B, https://proceedings.neurips.cc/paper_files/paper/2024/hash/c3f3c690b7a99fba16d0efd35cb83b2c-Abstract-Datasets_and_Benchmarks_Track.html |
| 설비 운영 연구 | 보이지 않는 열화 상태에서 생산/검사/교체 선택 | belief state, 검사 정보가치, 유지비와 손실량의 비교 | 단일 설비 무한기간 최적 정책을 다설비 유한판에 그대로 적용 금지 | H. Zhang & W. Zhang 2022 online/2023 issue, Management Science, https://doi.org/10.1287/mnsc.2022.4547 |
| 임상 인과추론 | 건강악화가 치료 및 결과 측정 모두에 영향을 미침 | 개입 시작시점·적격집단·결과의 사전 계약과 비교 팔 | 사후 관측 차이를 자동으로 치료(정비) 효과로 해석 금지 | Hernán, Wang, Leaf 2022, JAMA, https://doi.org/10.1001/jama.2022.21383 |

위 표의 '이전' 열은 본 조사 제안이다. 공장이라는 이름만 공통인 근거와 수학적 구조가 같은 근거를 구분한다.

## 2. 샘플링 및 기준 이력: 의료 감시에서 배울 부분

### 2.1 정보시점과 샘플링을 검증 대상으로 삼기

[제안] 시간 t는 물리 시각(초), j는 실제 관측 순서(정수)다. 샘플의 획득 시각 t_j, 결과 가용 시각 a_j≥t_j, 판단 시각 t를 분리한다. 판단 시 정보는

$$
\mathcal F_t=\sigma\{(y_j,t_j,a_j):a_j\le t;\ \text{당시 알려진 recipe, mode, 제어 입력, 검사 결정}\}.
$$

실제 고장 시작, 미래 기준계측, 미래의 생산량 또는 smoothing 결과는 제외한다. 모델 예측은 새 관측 직전의 정보로 계산하고 해당 관측으로 갱신한다. 순차검출의 stopping time 정의 근거: Sun & Zou (2024) https://arxiv.org/abs/2310.08789 ; Shin, Ramdas, Rinaldo (2024) https://nejsds.nestat.org/journal/NEJSDS/article/59/text .

검사 간격이 달라질 때 AR 계수를 같은 물리 과정의 보정 없이 비교하지 않는다. 예를 들어 OU형 완화 동역학(선형 정상 가정)에서

$$
\phi(\Delta)=e^{-\Delta/\tau},\qquad
X_j=\mu+\phi(\Delta_j)(X_{j-1}-\mu)+\sigma_x\sqrt{1-\phi(\Delta_j)^2}\,\epsilon_j.
$$

여기서 Δ_j=t_j−t_{j−1} 및 τ는 초, μ·σ_x는 물리 단위, ε_j는 독립 표준정규 난수. 연속시간 완화 모형의 조건부 전이식을 사용한 본 연구의 제안이다. 일반 AR(1) 전이 구조 근거 https://arxiv.org/abs/2310.08789 ; ISO의 정상과정 관리도 범위 https://www.iso.org/standard/69641.html . 이 식은 모든 실제 설비가 OU라는 주장이 아니다.

단발 고장이 길이 w초 지속되며 샘플 간격 Δ초의 위상과 독립이고 균일하게 시작하고, 순간 샘플로만 관측하며 검출 자체는 완벽하다고 단순화하면, 적어도 한 번 고장을 볼 확률은 min(1,w/Δ)이다(구간 길이 비의 유도, 자체 가정). w=5초, Δ=30초이면 약 1/6; 이는 시간 샘플링 자체의 상한 예이지 공장 실측이 아니다. AMS에서 정보량이 낮다는 이유로 감시 간격을 늘렸을 때 단발 사건의 관측 기회를 따로 계산한다. 불규칙·경보 유도 검사에서는 이 균일위상 계산을 사용하지 않는다.

[실무 후보] 정상 레시피 전환, 냉각, 시동과 종료의 별도 기준, 제품 표본 간격/설비시간 간격의 구분, 검사계획 버전과 스케줄된 미실행 검사 기록. 의료 데이터에서 계절·추세 및 과거 이상을 명시적으로 모사한 근거 https://doi.org/10.1002/sim.70075 .

### 2.2 Phase I 전체 이력 오경보와 Phase II 최초 경보는 다른 문제

Yuhui Yao, Subha Chakraborti, Xin Yang, Jason Parton, Dwight Lewis Jr, Matthew Hudnall (2023), Journal of Quality Technology, pp. 302–317, “Phase I control chart for individual autocorrelated data: application to prescription opioid monitoring”. 출판사 공개 색인 및 ASQ 초록을 확인했다. https://doi.org/10.1080/00224065.2022.2139783 ; https://www.tandfonline.com/doi/full/10.1080/00224065.2022.2139783 ; https://asq.org/quality-resources/articles/phase-i-control-chart-for-individual-autocorrelated-data-application-to-prescription-opioid-monitoring?id=ef8c972787214c848879bf55fcd1e07b .

[연구 결과] 정상 Gaussian AR(1), 미지 모수 및 기준 이력에 대한 전체 FAP를 다룬다. 적당한 상관과 표본수, 일부 모형 오류에 대한 모의시험을 했으며 미국 처방약 유통 자료의 사례가 있다. 60개 기준 관측의 사례에 대해 출판사 색인에서 확인한 양측 보정 상수는 다음과 같다.

| 명목 전체 FAP | 제안 차트 표준화 한계 절댓값 | 비교 잔차 차트의 Bonferroni 상수 |
|---:|---:|---:|
| 0.05 | 3.1710 | 3.1440 |
| 0.10 | 2.9956 | 2.9352 |
| 0.20 | 2.8082 | 2.7131 |

출처: 위 원저 출판사 색인의 사례 단락. 서로 다른 표준화 대상이므로 한계 수치만으로 민감도를 비교하면 안 된다. 직접 전문 열기는 HTTP 403이었으며, 모든 상관·표본수별 상세 FAP 표와 해당 데이터 사례의 이상 원인 독립 판정은 **not found**. 논문은 보정 소프트웨어를 제공한다고 하나 설치·실행 확인은 하지 않았다.

[제안] 기준 이력 길이 m에 대해 FAP_I=P_0(기준 이력 중 적어도 하나의 통계적 신호); 분모는 독립적으로 생성/확보한 정상 기준 이력 수다. Phase II의 $T=\inf\{j\ge1:S_j>h\}$, ARL_0=E_0[T]와 구별한다. 독립 한 점 오류율 p인 경우 FAP_I=1−(1−p)^m; 의존성 있는 경우 이 곱셈식은 일반적으로 성립하지 않는다. 독립 정규 3σ의 p≈0.0027을 60개에 적용하면 전체 위험 약 0.150(자체 계산)이다. 기존 판의 기준 탐색 단계가 과거 데이터를 순회하며 여러 후보를 지웠다면 기준 승인과 신규 감지의 오경보가 서로 다른 사건임을 보여 준다.

### 2.3 과거 이상을 넣으면 검출기 순위가 바뀐다: 2025년 공중보건 실험

Anuraag Gopaluni, Nicholas B. Link, Emma Boley, Isabel Fulcher, Muhammed Semakula, Bethany Hedt-Gauthier (2025), Statistics in Medicine 44(8–9), e70075, “Evaluation of Rolling Surveillance Methods in Context of Prior Aberrations”. 저자 원고 전문: https://pmc.ncbi.nlm.nih.gov/articles/PMC12490868/ ; https://doi.org/10.1002/sim.70075 .

[연구 결과] 라이베리아 호흡기 감염 집계의 모형을 동기로 일곱 종류의 시간·계절 자료 발생기에서 다섯 검출기를 비교했다. 과거 이상은 기준 48개월 중 어느 때나 또는 마지막 1년에 넣었고, 예시에서는 4개월 지속, 크기 k_A=10이었다. 기준과 신규 발생을 분리하고 49번째 관측에서 판단하는 연구다. 음이항의 분산 μ+μ²/ϕ를 사용하며 유행 크기 k_O는 기대 건수 대비 표준편차 단위로 정의한 발생기 파라미터다(무차원; 공장 평균이동 d/σ와 분포가 다름).

동일 특이도 0.95, DGM 1(추세·연 3회 계절 구조), 작은 유행 k_O=5에 대한 원저 3.2절의 민감도 수치 일부를 비교한다.

| 과거 기준 오염 | EARS | Farrington | Holt–Winters | WF NB | WF QP |
|---|---:|---:|---:|---:|---:|
| 없음 | 0.87 | 0.40 | 0.81 | 0.93 | 0.84 |
| 기준 기간 어느 때나 | 0.77 | 0.37 | 0.50 | 0.70 | 0.74 |
| 마지막 1년 | 0.34 | 0.37 | 0.54 | 0.87 | 0.88 |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC12490868/ (3.2절 pseudo-ROC 결과). 민감도=P(신규 유행을 경보 | 신규 유행 있음); 특이도=P(경보 없음 | 신규 유행 없음); 분모는 해당 조건의 모의시험 수. 이는 월별 한 번의 판단 성능이지 시계열 ARL_1 또는 초 단위 지연이 아니다. 원저의 결과로, 우리 공장에 수치 이전 금지.

해석: 0.95의 특이도로 비교해도 가장 잘 잡는 검출기가 기준 오염의 시점에 따라 달라진다. TAKT의 직전 고장·수리 후 과도응답·센서 교정 구간을 Phase I에 섞는 실험은 추가할 가치가 있다. 오래된 정상판만 유효하다는 주장도, 최근 기준만 써야 한다는 주장도 보편적으로 채택하지 않는다. 이 방법들 사이의 실제 반도체 ARL 차이는 **not found**.

### 2.4 조건부 ARL: 평균이 정상이어도 일부 장비는 위험하다

Christian H. Weiß, Detlef Steuer, Carsten Jentsch, Murat Caner Testik (2018), Computational Statistics & Data Analysis, pp.367–379, “Guaranteed conditional ARL performance in the presence of autocorrelation”. 최근 연구의 직접적인 선행 논문으로만 포함한다. https://doi.org/10.1016/j.csda.2018.07.013 ; 출판사 색인 https://www.sciencedirect.com/science/article/pii/S0167947318301798 .

[확립된 문제 정의] 학습 기준 B를 확률변수로 보았을 때 ARL_0(B)=E_0[T|B]. 외부 기준판 모집단에서 평균 ARL=E_B ARL_0(B)가 목표와 같아도 실제 배포된 B의 위험이 높을 수 있다. 이 연구는 AR(1) 개인 관리도에서 자기상관을 고려한 bootstrap을 활용해 높은 확률로 조건부 ARL 최소값을 달성하도록 설계한다. 출판사 색인에 명시된 모의실험 조건은 ρ=−0.8,−0.6,…,0.8, 기준 크기 n=100,500,1000, Gaussian AR(1) 주변 분산 1, 각 조건 10,000 Monte Carlo 반복과 각 반복 1,000 bootstrap이다. 전체 성능표는 출판사 직접 열기 제한(429)으로 **not found**.

[제안] 실제 승인 계약을 다음 두 층으로 둔다.

$$
P_B\{E_0[T\mid B]\ge A_{\min}\}\ge 1-\beta,\qquad
P_B\{P_0(T\le H\mid B)\le f_{\max}\}\ge 1-\beta .
$$

A_min은 최소 기대 관측 수, H는 평가 관측 수 또는 별도의 물리시간 horizon, β와 f_max는 무차원 허용 확률. 두 조건은 일반적으로 동치가 아니며 목표에 따라 하나 이상을 사전 지정한다. 예로 ARL_0(B)가 두 유형에서 100과 640이라면 두 유형 비중 1/2에서 평균 370이지만 절반은 ARL 100이다(자체 반례). 한 기준에서 파라미터 bootstrap 1회만 하는 대신 독립 기준판 여러 개를 만들고, 각 봉인 기준마다 독립 정상 흐름을 반복한다. 기준별 위험의 90/95% 분위수를 보고하는 방식은 제안이며 공장 수치는 아니다.

관련 최근 확장: Weiß, Testik, Homburg (2021), Computers & Industrial Engineering, 107331, c/np chart의 이산성·자기상관·과산포·추정 오차를 비교하고 parametric bootstrap을 고려했다. https://doi.org/10.1016/j.cie.2021.107331 . 연속 막두께와 불량 개수를 동일 Gaussian 차트로 취급하지 않는 근거다. 논문 원문 상세 표는 직접 접근 제한으로 **not found**.

## 3. 제어와 정보이론: 평균에서 조건부 분포의 변화로

### 3.1 AR/상태공간 예측은 유지하되 가설을 명시한다

[제안, 기존 수식의 연결] 정상상태 모드별로 AR(p)

$$
y_j-\mu=\sum_{i=1}^p\phi_i(y_{j-i}-\mu)+\epsilon_j,\quad
r_j=y_j-\widehat y_{j|j-1},\quad u_j=r_j/\widehat\sigma_\epsilon
$$

또는 상태공간

$$
x_j=A_j x_{j-1}+B_j v_j+w_j,\quad
y_j=H_jx_j+b_j+\eta_j,\quad
\nu_j=y_j-H_j\widehat x_{j|j-1}-\widehat b_j,\quad
S_j=H_jP^-_jH_j^\top+R_j .
$$

여기서 y, μ, r, ε, ν, b의 단위는 해당 센서 물리단위, φ 및 u는 무차원; x는 물리상태, v는 제어 입력, w와 η는 과정·계측잡음, P^-는 예측상태 공분산, R은 계측 공분산, S는 혁신 공분산(관측 단위의 곱); A,B,H는 해당 단위 변환을 포함한다. 표준화 혁신 u_j=S_j^{-1/2}ν_j, 다변량 NIS=ν_j^TS_j^{-1}ν_j. 정확한 선형 Gaussian 모델에서 NIS는 관측 차원의 χ² 분포이며 실험적으로 정상 교정을 확인해야 한다. 상태와 모수를 구별한다: 예측 상태는 매번 인과적으로 업데이트하지만 정상 동역학·noise scale·한계의 학습을 평가 중 새로 하지 않는다. 기존 보고서의 상세 유도 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X051/webgpt.md ; 응용 원저 https://doi.org/10.1109/TIT.2024.3384510 ; https://doi.org/10.1016/j.measurement.2026.120416 .

잔차를 차트에 넣는 재귀식은 아래와 같다. 독립 단위분산 u와 Z_0=0을 가정할 때

$$
Z_j=(1-\lambda)Z_{j-1}+\lambda u_j,\qquad
\operatorname{Var}_0 Z_j=\frac{\lambda}{2-\lambda}[1-(1-\lambda)^{2j}].
$$

$$
C_j^+=\max(0,C_{j-1}^++u_j-k),\quad
C_j^-=\max(0,C_{j-1}^--u_j-k).
$$

Z, C, k, h는 무차원; λ는 0보다 크고 1 이하인 평활 계수. EWMA는 |Z|>L√Var(Z), CUSUM은 max(C^+,C^−)>h에서 경보. k=목표 표준화 잔차 이동/2는 정규 독립 가정의 출발값이지 일반적인 합격 기준이 아니다. 기존 근거 NIST https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm ; https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/cusum.htm . 본 관점의 추가점은 평균 변화에만 반응하도록 설계한 u의 누적보다 고장에 따라 조건부 분포 전체를 비교하는 것이다.

### 3.2 순차 조건부 likelihood: 상관계수·분산 변화 자체를 감시한다

정상 가설 H_0 및 고장 가설 H_1의 조건부 밀도를 p_0(y_j|F_{j−1}), p_1(y_j|F_{j−1})라 하고, 같은 지배측도에 대해 로그우도비를

$$
\ell_j=\log\frac{p_1(y_j\mid\mathcal F_{j-1})}{p_0(y_j\mid\mathcal F_{j-1})},\quad
G_j=\max(0,G_{j-1}+\ell_j),\quad T=\inf\{j:G_j>h\}
$$

로 둔다. Markov 전이 변화이며 고장 조건부 밀도가 변화 시점과 독립적인 형태인 경우 이 단순 재귀가 적합하다. 숨은 고장 상태의 시작 이후 경과에 따라 밀도가 달라지면 각 변화시점별 상태필터나 window-limited likelihood가 필요하다. 로그우도·h는 무차원(nat), T는 관측 수. 관련 순차검출 연구 https://doi.org/10.1109/TIT.2024.3384510 ; https://doi.org/10.1109/TIT.2023.3274646 .

[제안, 직접 유도] 정상 주변 분산 σ_x², AR 전이 m_i=μ_i+φ_i(y_{j−1}−μ_i), 혁신 분산 v_i에 대해

$$
\ell_j=\tfrac12\{\log(v_0/v_1)+(y_j-m_0)^2/v_0-(y_j-m_1)^2/v_1\}.
$$

v_i는 물리 단위 제곱. 동일한 주변분산을 유지하면서 φ가 바뀌면 v_i=σ_x²(1−φ_i²)이므로 원신호 평균·주변분산만 보면 고장을 놓칠 수 있다. 평균 검출과 별도로 교란의 상관 길이 변화, 진동, 과정·센서 잡음의 크기 변화도 후보 가설로 둔다. 이는 2024년 IEEE 논문의 숨은 AR 교란 검출 접근에서 얻은 설계 아이디어다. 아래 자체 검증은 이 식을 사용하며 해당 논문 결과와 동일한 모델이 아니다.

정상과 고장 조건부 분포가 알려진 경우 평균 정보량

$$
I_1=E_1[\ell_j],\qquad D\ \text{(대략)}\sim \log(\mathrm{ARL}_0)/I_1
$$

형태의 관계는 일부 정상 ergodic 모델 및 큰 ARL 극한에서 성립하는 순차검출의 정보량 관점이다. I_1은 nat/관측, D는 관측 수. 유한 horizon이나 미지 모수에서 등식 혹은 보장으로 쓰지 않는다. Sun & Zou (2024) 원고의 WADD 하한 및 asymptotic optimality: https://arxiv.org/abs/2310.08789 .

[연구 결과] Sun, Zou (2024), IEEE TIT 70(7), 5248–5268. 정상은 iid Gaussian 측정 잡음, 이상 이후 AR 잠재 교란+잡음인 연속상태 HMM. 저자 원고 VI절에서 A=[[.7,.4],[.2,.6]], 과정잡음 공분산 [[1,.5],[.5,1]]인 2변량 사례, 10차원 사례, 2차 AR 사례를 비교한다. 저자 보고로는 같은 ARL에서 Ergodic CuSum이 주변 정상분포만 이용하는 stationary CuSum보다 WADD가 낮았다. 미지 고장모수에 대해서는 OGA-CuSum을 시험하고 추정오차를 행렬 Frobenius norm으로 표시한다. 절대 지연 수치를 그림에서 읽어 표로 만드는 것은 하지 않았으므로 정확한 수치 **not found**. 정상 자기상관에도 동일한 정리라는 근거 **not found**. https://doi.org/10.1109/TIT.2024.3384510 ; https://arxiv.org/abs/2310.08789 .

[연구 결과] Kai Wang, Wanlin Xu, Jian Li (2024), Computers & Industrial Engineering, 110675, 행렬정규 표현을 이용해 다변량 평균, 교차상관 및 자기상관을 하나의 프레임에서 감시하는 연구. https://doi.org/10.1016/j.cie.2024.110675 . AMS의 대표센서 선정으로 상관관계 고장 신호가 제거될 수 있으므로, PCA 점수 변화뿐 아니라 센서쌍의 정상 동역학 관계를 검증 후보로 유지한다는 제안으로 연결한다. 실제 수치표는 **not found**; 초록·출판사 색인만 근거로 함.

### 3.3 알려지지 않은 고장 크기: 정상 추정과 고장 추정을 분리

Liyan Xie, George V. Moustakides, Yao Xie (2023), IEEE TIT 69(9), 5990–6005, Window-Limited CUSUM. https://doi.org/10.1109/TIT.2023.3274646 ; 공개 저자 원고 https://arxiv.org/abs/2206.06777 .

[연구 결과] 알려진 정상분포와 모수 형태는 알지만 값이 미지인 고장분포에 대해 이전 window에서 고장 모수를 추정하고 CUSUM을 재귀적으로 갱신한다. 저자는 적절한 window 선택에 대해 큰 ARL에서 1차 점근 최적성을 보이고 병렬형도 제안한다. 본 보고서의 이전 형태:

$$
\widehat\theta_{1,j}=\arg\max_{\theta\in\Theta_1}\sum_{i=j-W}^{j-1}\log p_\theta(y_i\mid \mathcal F_{i-1}),
\quad
G_j=\max(0,G_{j-1}+\log[p_{\widehat\theta_{1,j}}(y_j\mid\mathcal F_{j-1})/p_{\widehat\theta_0}(y_j\mid\mathcal F_{j-1})]).
$$

W는 이전 관측 수, θ_1은 고장모수 벡터(성분별 단위), θ_0은 봉인 정상모수. 현재 y_j를 이용해 θ_1을 맞춘 후 동일 점으로 우도를 계산하는 것이 아니라, 이전 데이터로 추정해 새 관측을 평가한다. 본 식은 조건부 모델로의 이전 제안이며 논문의 정리가 모든 상관 모델에 적용된다는 주장이 아니다. 창 길이별 실제 공장 지연·최적 W **not found**. 기존 AMS의 정보창은 후보 W를 정하는 근거가 될 수 있지만 보류 테스트 이전에 결정하고, 경보 직후 정상 기준을 고장에 맞추지 않는다.

### 3.4 언제 ARL이 명목한계와 달라지는가

$$
\mathrm{ARL}_0=E_0[T]=\sum_{j=0}^{\infty}P_0(T>j),\quad
F_0(H)=P_0(T\le H).
$$

고장 이전 마지막 정상 관측이 τ일 때 평균 조건부 지연은 E_τ[T−τ|T>τ]. worst-case 형태의 Lorden 기준은 sup_τ ess sup E_τ[(T−τ)_+|F_τ]. 근거 https://nejsds.nestat.org/journal/NEJSDS/article/59/text ; https://arxiv.org/abs/2310.08789 . 독립 같은 오류확률 p의 기하분포에 한해 ARL=1/p이고 F_0(H)=1−(1−p)^H다. 자기상관, warm-up, 경보 reset, 여러 센서 합성에서는 이 관계를 임의로 사용하지 않는다.

[제안] 3σ의 대표적인 독립 p≈0.0027을 관측 240회에 적용하면 적어도 하나의 경보 확률은 약 0.477이다(독립 가정의 자체 계산). 기기별 위험을 낮게 보이게 하기 위해 점 단위 FPR을 보고하지 말고 실제 의사결정 단위의 horizon 위험, 정상 노출시간당 경보 에피소드 및 조건부 ARL을 분리한다. 여러 채널 중 어느 하나가 울리면 조치한다면 F_any≤∑_i F_i는 union bound로 독립을 가정하지 않는다. 이는 보수적 상한이며 실제 합성 경보기를 시드로 보정하는 것이 권고다.

### 3.5 계측기 오류와 물리 고장: 항공·HVAC의 교훈

Bemnet Wondimagegnehu Mersha, Yaping Dai, Kaoru Hirota (2026-03-17), Measurement, 120416, “Physics-based fault detection for aircraft angle of attack sensors: Bias–gain tracking and covariance-regularized innovation monitoring evaluated against recurrent neural network-based fault detection methods”. https://doi.org/10.1016/j.measurement.2026.120416 ; 출판사 공개 초록 https://www.sciencedirect.com/science/article/pii/S0263224126001259 .

[연구 결과, 초록 확인] 축소 물리 모델과 EKF를 기반으로 MBGT(편향·이득 변화 추적) 및 IMCR(공분산 정규화 혁신 감시)를 ATTAS 연구 항공기 비행자료 등으로 평가했다. ramp 고장의 보고 지연은 IMCR 0.20초, MBGT 0.18초, 비교 ML 방법 0.40초였다. 정상 조건에서는 물리 기반 방법의 FPR이 거의 0이라고 서술하며, 잡음 조건에서는 LSTM 계열이 낮은 FPR을 보였다고 한다. 초록상의 보고 값이며 정확한 램프 기울기·샘플률·FPR 분모·신뢰구간·자기상관별 지연 표는 직접 원문 열기 403으로 **not found**. 이 숫자를 공장 성능 요구사항으로 사용하지 않는다.

[제안] 관측계는 다음과 같이 별도 상태로 둔다.

$$
y_j=g_j q_j+b_j+\eta_j,\qquad y_j^{ref}=q_j+\eta_j^{ref}.
$$

q,y,b,η는 물리 단위, g는 무차원 이득, ref는 독립 검사. 정상 상태에서도 q의 자기상관과 계측기 b의 자기상관은 다른 과정이다. 단일 y만으로 q와 b를 완전히 분리할 수 없으므로 별도의 센서·물리 잔차·reference가 필요하다. 두 관측의 오차가 독립이고 g=1이면 차이 y−y_ref의 평균은 b, 분산은 η와 η_ref 분산의 합이라는 직접 유도다. reference 자체의 불확도를 0으로 강제하지 않는다. 관련 응용 근거 https://doi.org/10.1016/j.measurement.2026.120416 ; https://doi.org/10.1038/s41597-023-02197-w .

Jessica Granderson, Guanjing Lin, Yimin Chen et al. (2023), Scientific Data 10, 342. 공개 HVAC 논문의 Figure 7은 FCU의 실내온도 센서 +2°C bias를 모사하고, spoofed 출력과 변경하지 않은 출력으로 주입을 확인했다. 제어기가 높은 측정온도에 대응해 냉각 밸브를 더 열었다. Figure 8에는 밸브 실제 위치를 20%에 고정하고 명령값과 비교하는 사례도 있다. https://www.nature.com/articles/s41597-023-02197-w ; https://doi.org/10.1038/s41597-023-02197-w .

중요한 차이: 계측 오류가 처음에는 측정계 문제였더라도 폐루프 제어를 통해 실제 품질을 변하게 할 수 있다. 따라서 '센서 고장'과 '제품 이상'을 상호배타 라벨로만 두지 않는다. 본 프로젝트용 라벨은 최초 원인, 전달경로, 이후 제품 결과를 각각 기록한다. sensor-only(open-loop), sensor-in-loop, actuator stuck, physical process shift 및 조합을 테스트한다. 실험적 독립 품질계측 없이 물리 모델의 unaltered 출력만으로 현장 정확도를 보장하는 것은 금지한다.

## 4. 2021–2026년 새로운 통계·ML 방향

### 4.1 분포가 바뀌는 금융과 비정규 예측 구간

Youngmi Lee, Sungdon Kim, Haejune Oh (2024), Economics Letters 236, 111597, “Sequential change-point detection in time series models with conditional heteroscedasticity”: 모수 변화에 대한 순차 감시의 두 절차를 비교하며 초록에서는 score 기반이 조금 우수했다고 보고한다. https://doi.org/10.1016/j.econlet.2024.111597 . Sangyeol Lee (2024), Applied Stochastic Models in Business and Industry, “Sequential monitoring for conditional quantiles of general conditional heteroscedastic time series models”는 조건부 분위수의 변화에 CUSUM 계열 감시를 적용한다. https://doi.org/10.1002/asmb.2865 . 상세 성능표·상관강도·지연은 접근 제한으로 **not found**.

[제안] 평균이 아니라 조건부 변동성 자체가 정상 운전 강도에 따라 달라질 때

$$
r_j=y_j-m_j,\quad r_j=\sigma_j z_j,\qquad
\sigma_j^2=\omega+\alpha r_{j-1}^2+\beta\sigma_{j-1}^2
$$

와 같은 GARCH(1,1) 후보를 비교한다(일반 조건부 분산 모형의 예; 해당 논문이 이 특정 식의 모든 성질을 검증했다는 뜻이 아님). σ_j, r_j는 물리 단위, ω는 물리 단위 제곱, α,β,z는 무차원; 표준 후보는 ω>0, α,β≥0, α+β<1. 분산 자체의 고장을 z 표준화가 흡수하지 않도록 정상 σ 예측과 실제 물리적 변동성을 이중 감시한다.

Chen Xu, Yao Xie (2021), ICML/PMLR 139, 11559–11569: EnbPI는 bootstrap ensemble을 이용하여 강한 mixing 등의 가정 아래 근사적 주변 coverage를 얻는 시계열 예측구간 방법. https://proceedings.mlr.press/v139/xu21h.html . 같은 저자 (2023), ICML/PMLR 202, 38707–38727: SPCI는 잔차의 시간의존성을 조건부 분위수 예측으로 반영하고 추가 가정에서 점근적 조건부 coverage를 보이며 실험에서 구간 폭 감소를 보고한다. https://proceedings.mlr.press/v202/xu23r.html .

[제안] 정상 예측 m_j와 잔차의 조건부 하·상 분위수 Q_{l,j}, Q_{u,j}를 사용하면 예측구간은

$$
\mathcal I_j=[m_j+Q_{l,j},\,m_j+Q_{u,j}],\quad
A_j=1\{y_j\notin\mathcal I_j\}.
$$

분위수와 m의 단위는 원 센서와 같고 l,u는 확률. 실제 보류 정상점의 coverage=Σ1{y_j∈I_j}/N_eligible, 분모는 관측 가능한 정상 평가점 수. 별도로 최초 경보, episode/hour, shift delay를 보정한다. 예측구간 coverage와 ARL은 동일 지표가 아니다. 시간의존성 있는 원신호에 독립 교환가능성 기반 conformal의 유한표본 exact guarantee를 자동 주장할 수 없다. EnbPI/SPCI의 논문상 보장 조건 및 예측구간 비교와 우리 경보 위험은 분리한다. 계속 갱신하는 분위수 모델은 별도 후보로 두되, 초기 기준과 갱신 규칙을 봉인하고 이상 기준 흡수 스트레스 시험을 반드시 통과해야 한다. 운영에선 승인된 정상 데이터로만 재교정하는 고정 기준 후보를 먼저 둔다.

### 4.2 e-detector: 비모수 순차 오경보의 조건부 보장

Jaehyeok Shin, Aaditya Ramdas, Alessandro Rinaldo (2024; online 2023-12-01), The New England Journal of Statistics in Data Science 2(2), 229–260, “E-detectors: A Nonparametric Framework for Sequential Change Detection”. 전문 https://nejsds.nestat.org/journal/NEJSDS/article/59/text ; https://doi.org/10.51387/23-NEJSDS51 .

[확립된 조건부 정리] 정상 가설 집합 P에서 비음수 순차통계 M_j가 모든 정지시각 T에 대해 E_P[M_T]≤E_P[T]인 e-detector라면, T_α=inf{j≥1:M_j≥1/α}의 정상 ARL은 inf_{P∈P}E_P[T_α]≥1/α. 일부 sub-Gaussian, sub-exponential 등의 경우 검출 지연 경계도 연구한다. 독립이 반드시 필요하지 않지만 정상 조건부 제약과 filtration은 필요하다. α는 무차원 역-ARL 목표, M은 무차원, ARL은 관측 수. 이것이 P(T_α≤H)≤α라는 보장을 뜻하지 않는다.

적용하기 쉬운 특수형을 제안한다. 정상에서 모든 시점 E_0[L_j|F_{j−1}]≤1인 비음수 e-increment L_j를 만들 수 있으면

$$
R_0=0,\qquad R_j=(1+R_{j-1})L_j,\qquad T=\inf\{j:R_j\ge1/\alpha\}.
$$

조건부 평균 0 및 알려진 sub-Gaussian scale s인 u에 대해 L_j=exp(θu_j−θ²s²/2)라는 후보가 있다(θ는 u의 역단위; u 표준화 시 무차원). 조건부 정상 모형을 충족해야 하며 추정된 잔차에 대한 평균0 가정을 무조건 인정하지 않는다. 정규 조건부 우도비는 잘 지정된 null에서 이 성질을 갖는다. 서로 다른 고장 크기·방향의 유효한 e-detector를 사전에 정한 비음수 가중 평균으로 합성 가능하다(가중합 1); 최대값은 자동으로 동일 보장이 아니다. 근거: 원저 Theorem 2.4, Proposition 2.3 및 Remark 3.1, https://nejsds.nestat.org/journal/NEJSDS/article/59/text .

[이전 제한] 고장 없는 환경에서도 \hatφ의 오차 때문에 조건부 잔차 평균이 0이 아니면 보장이 무너질 수 있다. 수식상 보장과 held-out 정상 교정 모두 통과해야 한다. 임의의 공장 자기상관·계측 드리프트·모드 혼합을 포함하는 e-detector의 실증 비교, 공장별 s나 θ 범위, 정상 오경보와 실제 정비 효과를 함께 검증한 2021–2026 원저: **not found**. 처음에는 검증된 AR/상태공간 CUSUM과 비교하는 연구 후보로만 사용한다.

### 4.3 ML 벤치마크: 순위보다 공정한 시간순 평가

Qinghua Liu, John Paparrizos (2024), Advances in Neural Information Processing Systems 37, Datasets and Benchmarks Track, “The Elephant in the Room: Towards A Reliable Time-Series Anomaly Detection Benchmark”. https://proceedings.neurips.cc/paper_files/paper/2024/hash/c3f3c690b7a99fba16d0efd35cb83b2c-Abstract-Datasets_and_Benchmarks_Track.html ; https://thedatumorg.github.io/TSB-AD/ ; https://github.com/TheDatumOrg/TSB-AD ; DOI https://doi.org/10.52202/079017-3437 .

[연구 결과] 40개 데이터셋의 1,070개 시계열과 40개 알고리즘을 비교하는 벤치마크를 제안했고 평가 지표 편향을 분석하며 VUS-PR을 권고했다. 원저에서는 복잡한 신경망이 단순한 통계기법보다 항상 우수하지 않다는 결과를 보고했다. 공식 저장소는 2025년 튜토리얼, 2026-04-01 커뮤니티 제출 지원을 명시한다. 2026 리더보드의 순위를 우리 설비에 적용하지 않는다. https://github.com/TheDatumOrg/TSB-AD .

Xiangfei Qiu et al. (2025), Proceedings of the VLDB Endowment 18(9), 2775–2789, “TAB: Unified Benchmarking of Time Series Anomaly Detection Methods”. 29개 공개 다변량 데이터셋 및 1,635개 단변량 시계열, 다양한 모델군을 같은 평가 파이프라인에서 비교. https://doi.org/10.14778/3746405.3746407 . 이 수치들은 벤치마크 규모로서 자기상관별 ARL 성능 수치가 아니다.

[제안] 점 지표는 precision=TP/(TP+FP), recall=TP/(TP+FN); 사건 지표는 감지된 참 고장 사건 수/전체 적격 참 고장 사건 수, 정상 시간당 false alarm episode 수/정상 감시 노출시간(시간). 동일 사건에서 반복 경보를 하나로 합치는 규칙을 사전 선언한다. VUS-PR은 라벨 구간의 허용 범위를 바꾸며 점수의 정밀도·재현율을 종합하는 평가 보조 지표로 사용 가능하나, 경보 한계·first-hit delay·정비 비용의 판정 지표는 아니다. 전체 시계열 z-normalization, centered convolution, 양방향 미래 문맥, test set 레이블을 사용하는 threshold tuning이 있는 방식은 온라인 검출기 부문에서 제외하고 오프라인 진단 부문으로만 둔다. 이 구분은 TSB-AD의 품질 문제 제기에 따른 프로젝트 제안이며 해당 벤치마크의 모든 구현이 미래 누출이라는 의미가 아니다.

## 5. 정량적 추가 실험 — 평균 변동 대신 상관구조 변동을 놓치는가?

이 절은 본 조사에서 Python/numpy로 직접 실행한 재현 실험이다. 외부 연구의 ARL 표를 꾸며낸 것이 아니다. 기존 X051은 평균이동과 명목/보정 한계 및 Phase I 크기별 실험을 이미 수행했으므로, 이번에는 **동일 주변 분산의 조건부 전이 변화**를 대상으로 고장별 likelihood의 가치와 정상 모형 불일치 위험을 검증했다. 접근의 원천: https://arxiv.org/abs/2310.08789 ; https://doi.org/10.1109/TIT.2023.3274646 ; 조건부 교정 근거 https://doi.org/10.1016/j.csda.2018.07.013 .

### 5.1 가정과 발생기

X_0~N(0,1), X_j=φX_{j−1}+(1−φ)μ+√(1−φ²)ε_j, ε_j iid N(0,1). 모든 X는 주변 정상 표준편차 단위, φ는 무차원, 기준 μ=0, φ_0=.5. 240관측 horizon; 변화가 있는 경우 정상 80개 이후 81번째 관측부터 전이법칙 변경. 자기상관 변화 때 평균0 및 주변 분산1 유지; 평균 이동 때는 전이가 새 평형 평균을 향해 수렴하며 즉시 관측에 고정 오프셋을 더하는 모형과 다르다.

비교:
- Raw-EWMA: 원신호, λ=.2, Z_0=0, |Z|.
- Resid-EWMA: 봉인 AR(.5) 잔차를 √.75로 표준화, λ=.2, |Z|.
- LLR-φ: φ=0 또는 .9, μ=0인 두 고장 전이의 G_j 중 최대.
- LLR-joint: 위 두 고장에 φ=.5, μ=±.5,±1인 네 평균 가설 추가; 6개 G_j의 최대.

정상 보정 스트림 8,000개(seed=1001)의 각 경보 통계의 horizon 내 최대값 95% 경험 분위수(method='higher')를 고정한다. 독립 시험 스트림은 조건당 8,000개, seed=1002–1009. h 초과 시 최초 신호. 모든 후보 같은 스트림 사용, 각각의 합성 statistic 자체를 보정. 보정된 한계는 [1.778559, 1.201407, 7.023640, 7.529768]. 목표는 ARL=370이 아니라 $F_0(240)=.05$라는 예제 계약. 모델 모수는 재추정하지 않았다. 이는 실제 공장 요구값이 아니다.

### 5.2 정상 기준에서 벗어난 상관 및 모형 추정오차의 대리 시험

| 실제 정상 φ (모델은 .5로 고정) | Raw-EWMA F_0(240) | Resid-EWMA | LLR-φ | LLR-joint |
|---:|---:|---:|---:|---:|
| .5 (정상 모형 일치) | 5.15% | 5.29% | 5.09% | 5.05% |
| .4 (실제−기준=−.1) | 1.79% | 2.59% | 17.45% | 13.46% |
| .6 (차이 +.1) | 13.64% | 10.60% | 16.80% | 17.49% |
| .8 (차이 +.3) | 49.29% | 33.94% | 99.75% | 99.54% |

분모: 각 조건의 8,000 독립 정상 스트림. 오차는 실제 정상 φ와 모델 φ_0 차이로서 추정표본분포를 재현한 것은 아니다. 주변 분산 1인 동일한 정상 Gaussian AR인데 참 혁신분산이 1−φ²로 달라진다는 것도 모형 오류의 일부다. 정상 기준 .5에서 신뢰구간의 대략적 표준오차 sqrt(.05*.95/8000)≈.00244(0.244 percentage point). 95% 근사 반폭 약 .48pp는 단일 비율의 샘플 오차일 뿐 여러 후보의 동시 신뢰구간이 아니다. 보정과 검증 난수가 독립이라는 설정에서의 자체 계산.

결과: 새 likelihood 검출기는 상관구조 변화에 민감한 만큼 정상 기준의 φ 오차에도 위험하다. φ=.4 또는 .6이 진짜 정상 운전이라면 해당 기준을 불합격 처리해야 한다. 반대로 φ=.8을 고장으로 사전에 정의했다면 정상으로 보정할 것이 아니라 고장 라벨로 평가한다. 정상 허용 영역을 물리 및 독립 기준으로 먼저 정해야 한다.

### 5.3 고장 유형과 검출 지연

정상구간 경보가 없었던 스트림만 조건부 지연을 계산한다. 비교를 위해 조기 오경보율도 반드시 표시한다. T는 최초 경보 관측 번호, 경보가 없으면 T=241, τ=80. 적기 검출률=P(80<T≤240 | T>80), 제한 평균 지연 E[min(T−80,160)|T>80]로 정의한다. 미검출은 160관측을 부여하여 탐지 성공 스트림만의 평균으로 결과가 과대평가되지 않게 한다. 제한 평균 지연은 비검열 ARL_1이 아니다.

| 고장 (81번째부터) | Raw-EWMA 적기율 / 제한지연 | Resid-EWMA | LLR-φ | LLR-joint |
|---|---:|---:|---:|---:|
| φ .5→0, μ=0 | 0.03% / 159.98 | 0.06% / 159.93 | 99.96% / 37.05 | 99.89% / 39.63 |
| φ .5→.9, μ=0 | 51.20% / 114.65 | 34.63% / 130.56 | 100% / 16.09 | 100% / 17.32 |
| μ 0→.5, φ=.5 | 30.41% / 135.41 | 25.35% / 139.56 | 8.48% / 153.48 | 67.49% / 113.67 |
| μ 0→1, φ=.5 | 92.58% / 61.40 | 87.49% / 70.97 | 33.34% / 133.30 | 100% / 39.77 |

| 같은 고장 스트림의 선행 경보율 P(T≤80) | Raw-EWMA | Resid-EWMA | LLR-φ | LLR-joint |
|---|---:|---:|---:|---:|
| φ→0 | 1.96% | 1.82% | 1.50% | 1.31% |
| φ→.9 | 1.74% | 1.81% | 1.51% | 1.27% |
| μ→.5 | 1.76% | 1.96% | 1.80% | 1.41% |
| μ→1 | 1.75% | 1.80% | 1.58% | 1.31% |

숫자의 단위: 비율은 %; 지연은 관측 수, 실제 샘플 간격이 고정되어 있으면 Δ_s초를 곱해 시각 지연으로 환산. 100%는 해당 유한 복제에서 모두 관측되었다는 뜻이지 검출의 이론적 완벽성이 아니다. 분모가 후보별 선행 경보 생존집단에 따라 달라지므로 동일 시드의 완전한 paired 효과를 단정하지 않는다. 표는 기술적 비교이며 조건부 집단, unconditional 적기율, paired 제한 손실과 신뢰구간을 실제 채택 실험에 추가한다.

[한계] 고장 가설 은행에 실제 주입값을 포함했기 때문에 유리한 oracle-like 설계다. 고장 모수를 미리 알 수 없는 경우, 미등록 φ·비정규 잡음·펄스·램프·미지 분산·기준 추정 오류 분포를 별도로 검증해야 한다. Raw 및 Resid에는 평균 검출용 EWMA만 두었다. 이 실험에서 LLR이 이겼다고 모든 보정 차트 또는 분산/상관 감시기보다 우수하다는 주장이 아니다. 새 실험의 장점은 기존 평균이동 시험이 놓친 상관 변화의 검증 예시를 추가했다는 점이다.

### 5.4 재현 코드 (실제로 실행한 코드, Python 3 + numpy)

~~~python
import numpy as np
N=8000; H=240; cp=80; ph0=.5; lam=.2
alts=[(0.,0.),(.9,0.),(.5,.5),(.5,-.5),(.5,1.),(.5,-1.)]

def generate(seed,phi=.5,postphi=None,mu=0.):
    r=np.random.default_rng(seed)
    x=np.empty((N,H+1))
    x[:,0]=r.normal(size=N)
    z=r.normal(size=(N,H))
    for j in range(H):
        p=phi if j<cp or postphi is None else postphi
        m=0 if j<cp else mu
        x[:,j+1]=p*x[:,j]+(1-p)*m+np.sqrt(1-p*p)*z[:,j]
    return x

def stats(x):
    out=np.empty((N,H,4))
    raw=np.zeros(N); ew=np.zeros(N)
    c=np.zeros((N,len(alts))); p=ph0; v=1-p*p
    for j in range(H):
        prev=x[:,j]; y=x[:,j+1]; e=y-p*prev
        raw=(1-lam)*raw+lam*y
        ew=(1-lam)*ew+lam*e/np.sqrt(v)
        for k,(q,m) in enumerate(alts):
            w=1-q*q; a=y-q*prev-(1-q)*m
            c[:,k]=np.maximum(0,c[:,k]+.5*(
                np.log(v/w)+e*e/v-a*a/w))
        out[:,j,0]=abs(raw); out[:,j,1]=abs(ew)
        out[:,j,2]=c[:,:2].max(1); out[:,j,3]=c.max(1)
    return out

S=stats(generate(1001))
limits=np.quantile(S.max(1),.95,axis=0,method='higher')
print('limits',limits)
cases=[
    ('null .5',1002,.5,None,0),
    ('null .4',1003,.4,None,0),
    ('null .6',1004,.6,None,0),
    ('null .8',1005,.8,None,0),
    ('phi .5->0',1006,.5,0,0),
    ('phi .5->.9',1007,.5,.9,0),
    ('mean .5',1008,.5,.5,.5),
    ('mean 1',1009,.5,.5,1)]
for label,seed,p,q,m in cases:
    a=stats(generate(seed,p,q,m))>limits
    first=np.where(a.any(1),a.argmax(1)+1,H+1)
    print(label,'F',np.round((first<=H).mean(0),4),
          'pre',np.round((first<=cp).mean(0),4))
    if q is not None:
        print('hit',np.round(((first>cp)&(first<=H)).sum(0)
                             /(first>cp).sum(0),4),
              'rdelay',np.round(np.where(first>cp,
                np.minimum(first-cp,H-cp),0).sum(0)
                /(first>cp).sum(0),2))
~~~

## 6. 운영연구와 인과추론: 경보가 아닌 검사의 가치·정비의 가치

### 6.1 경보의 유효성과 정책의 경제성을 따로 평가

Hao Zhang, Weihua Zhang (2022 온라인, Management Science 69(7), 3993–4015, 2023 issue), “Analytical Solution to a Partially Observable Machine Maintenance Problem with Obvious Failures”. https://pubsonline.informs.org/doi/10.1287/mnsc.2022.4547 ; https://doi.org/10.1287/mnsc.2022.4547 .

[연구 결과] Markov 열화 기계의 실패는 관측 가능하고 가동 중 두 상태는 숨겨져 있다. 생산 지속·완전 검사·예방교체 중 선택하며 실패 후 교체하는 무한기간 할인비용 문제에 대해 해석적 해법과 여러 최적 정책 구조를 보인다. 우리 문제에는 불완전 검사 및 다설비, 병목, 유한기간이 있어 그 해를 그대로 적용할 수 없다.

Yanjing Zhang, Linhan Ouyang, Xiaohua Meng, Xiaoya Zhu (2024), Computers & Industrial Engineering, 109856, “Condition-based maintenance considering imperfect inspection for a multi-state system subject to competing and hidden failures”. 두 종류의 검사 오류와 숨은/경합 고장을 고려하며 기대비용률을 최소화하는 검사간격을 수치 예로 다룬다. https://doi.org/10.1016/j.cie.2023.109856 . 실제 반도체 설비 비용계수는 **not found**.

[제안] 공정 열화 d와 계측 편향 b를 포함한 잠재 상태 s=(d,b,mode,...)와 행동 a∈{continue, independent inspect, calibrate gauge, repair equipment}를 둔다. 확률 신념 B_j(s)=P(s_j=s|F_j), 전이 P_a(s'|s), 관측밀도 O_a(y|s')를 사용한다.

$$
B_{j+1}(s')=
\frac{O_a(y_{j+1}|s')\sum_s P_a(s'|s)B_j(s)}
{\sum_{z}O_a(y_{j+1}|z)\sum_s P_a(z|s)B_j(s)}.
$$

B,P는 무차원 확률, O는 연속 관측인 경우 역단위를 갖는 밀도. 이산 상태에서는 합, 연속이면 적분. 생산능력의 손실을 포함하는 유한 horizon 기대비용 Bellman 후보는

$$
V_j(B,z)=\min_{a\in A(z)}
\{c_j(B,z,a)+E[V_{j+1}(B',z')\mid B,z,a]\},\quad V_{H+1}=c_{\mathrm{terminal}} .
$$

z는 가용 자원, 작업대기, 재고, 정비 진행을 포함한 판 상태; 비용은 통화 단위, A(z)는 실제 승인·인력·병목 조건에서 가능한 행동. 정비시간이 여러 샘플에 걸치면 상태에 잔여시간을 포함하거나 행동 지속시간을 직접 모델링한다. 고장확률만을 보고 바로 정비하라는 규칙보다 적은 가설에 대한 기대효과와 정보비용을 우선 계산하고 실제 물리 what-if로 확인한다. 위 원저의 POMDP를 우리 유한판에 맞게 전환한 설계 후보이며 최적성 보증을 주장하지 않는다.

검사 정보가치의 간단한 단일결정 유도:

$$
\mathrm{EVSI}=\min_a E[C(a,S)\mid B]
-E_Y[\min_a E[C(a,S)\mid B,Y]] .
$$

EVSI, C는 통화, Y는 신규 독립 검사 결과. 동일한 상태·행동집합 및 그 검사로 상태가 바뀌지 않는 가정에서 정보를 무시할 수 있으므로 EVSI≥0. 검사비 c_I, 검사 중 용량손실 c_{I,cap}, 결과 지연의 비용 c_{delay}까지 포함한 경우 EVSI가 합을 초과할 때 실시하는 것은 제한된 일회성 후보 정책이다. 실제 다단계 가치와 달라질 수 있다. 예를 들어 고장확률 .2, 미수리 고장손실 100, 수리비 15라고 가정하면 검사 없이 최소비용 min(20,15)=15. 완전 검사 후 고장일 때만 수리하면 기대비용 3, 완전정보가치 12이다(자체 산술 예시, 통화 임의단위). 검사비 및 용량손실이 12 이상이면 이 단순 조건에서 검사 가치가 없다. 이는 Management Science 원저의 비용 수치를 재현한 것이 아니다. 근거 https://doi.org/10.1287/mnsc.2022.4547 .

### 6.2 검사 계획이 달라지면 결과 측정 자체가 달라지는 문제

Miguel A. Hernán, Wei Wang, David E. Leaf (2022), JAMA 328(24):2446–2447, “Target Trial Emulation: A Framework for Causal Inference From Observational Data”. https://doi.org/10.1001/jama.2022.21383 ; https://jamanetwork.com/journals/jama/article-abstract/2799678 .

[이전 제안] 임상 개입 비교가 적격 조건·개입 시점·결과·추적기간을 먼저 정하는 것처럼 우리 실험도 아래 요소를 결정한다. 관측 경보가 많은 설비가 더 자주 정비되므로, 경보와 정비의 연관만으로 정비가 고장을 일으킨다고 보거나 실제 개선했다고 판정하지 않는다.

| 실험 계약 | TAKT 이전 |
|---|---|
| 적격 집단 | 고장 발생 직전 동일 운전모드의 설비/판, 정책의 입력은 당시 정보만 |
| time zero | 두 정책이 같은 저장 상태에서 시작하는 시각; 고장 시각은 평가용 별도 |
| 정책 | A 현행, B 새 검출기만(그림자 감시), C 새 검출+검사, D 새 검출+검사+정비 |
| 개입 분리 | 게이지 교정, 검사 주기 변경, 설비 수리, no-op의 명령 및 성공·실패·시작·완료 |
| 결과 | 두 팔에 공통의 독립 평가 계획, 실제 참 불량·good output·정비시간·정비 후 고장 해소 |
| 추적 기간 | 공통 물리 horizon, 끝에서 아직 미수리/미검사인 사건도 검열/미완료 상태 기록 |
| 분석 | 동일 외생 난수·시드; 병목 및 대기열 전파효과를 허용, 동일 센서 관측을 강제로 재현하지 않음 |

공통 독립 검사 없이 실제로 검사를 많이 해서 발견한 불량수가 증가하면, 제품이 나빠진 것과 더 잘 발견한 것을 구별할 수 없다. [제안] 모집단 N개의 제품에 대해 참 불량지시 D_i와 독립 평가 포함지시 I_i, 알려진 포함확률 π_i>0이 있으면 고정된 모집단 크기를 분모로

$$
\widehat p_{\rm bad}=\frac1N\sum_{i=1}^N I_iD_i/\pi_i .
$$

이는 평가 포함확률의 정의 E[I_i|D_i]=π_i가 성립하는 설계에서 기댓값이 참 불량률인 Horvitz–Thompson형 직접 유도이다. N은 모든 적격 생산품 수, D,I는 0/1, π 및 p는 무차원. 실제 참값 대신 독립검사에 오분류가 있으면 별도로 불확도를 다뤄야 한다. 검사 정책 때문에 π=0인 대상이 있거나 π를 알 수 없으면 이 보정으로 해결되지 않는다. 고정 독립 평가 계획을 먼저 만드는 이유다. 개입 비교의 설계 근거 https://doi.org/10.1001/jama.2022.21383 ; 교차계측의 원리 및 외부 고장 라벨 근거 https://doi.org/10.1038/s41597-023-02197-w .

순 생산가치 제안:

$$
J_\pi=C_{\rm test}+C_{\rm repair}+C_{\rm scrap}+C_{\rm rework}
+C_{\rm capacity}+C_{\rm missed}+C_{\rm false\ action}.
$$

각 항 통화; 용량 손실은 실제 병목 생산 손실 및 정비·검사 소요자원, 중복 계상 금지. 독립 기준 불량 손실을 이미 good output 손실로 평가했다면 장부 내 동일 손실을 두 번 넣지 않는다. 차트의 ARL 향상, 고장 원인 식별, 물리 해소, 경제성은 별도 판정. 그림자 감시만 한 B와 실제 개입한 D의 차이를 분리한다. 정비비, 오경보 대응 비용, 실제 공장 수리시간의 공개 통용 숫자는 **not found**. 근거 https://doi.org/10.1287/mnsc.2022.4547 ; https://doi.org/10.1016/j.cie.2023.109856 .

## 7. 공개 연구 자원과 표준: 기존 자료와 다른 검증판

### 7.1 NIST와 ISO seed 재확인

Nien F. Zhang (1999), NIST 출판 기록에는 Journal of the American Statistical Association으로 표기된 “Comparisons of Control Charts for Autocorrelated Data”가 있으며 EWMAST, 원 X 및 잔차 EWMA/CUSUM의 ARL 비교라는 초록을 직접 확인했다. https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data . 상세 ARL 표, 페이지 및 DOI는 이번 검색에서도 **not found**. 기존 보고서에 없는 수치를 추가로 만들지 않는다. 이 기록은 기준 문헌이고 인접 분야의 새로운 결과는 아니다.

ISO 7870-9:2020, Control charts — Part 9: Control charts for stationary processes. 공식 ISO 페이지에 2026-06-23 재확인 완료가 명시되어 2020판이 여전히 현행임을 확인했다. https://www.iso.org/standard/69641.html . 사용자가 제시한 iTeh 링크 https://www.iteh.us/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020 는 직접 열기 실패; 유료 전문과 Annex 수치표 이번 조사에서 **not found**. 기존 조사에서 확인한 표준 범위를 인접 분야의 e-detector·POMDP가 ISO 규정 사항이라는 식으로 확대하지 않는다.

### 7.2 추가 공개 데이터

| 자료·저자/연도 | 접근 가능한 데이터/조건 | 평가에 사용할 것 | 부족하거나 사용 금지할 것 |
|---|---|---|---|
| Granderson et al. (2022), DOE/LBNL, OEDI; 2023 Scientific Data | HVAC 정상/고장 라벨, 여러 강도, 시간대, 시뮬레이션·실험·현장 데이터; OEDI 2024-02-12 갱신. CC BY 4.0 표기. https://doi.org/10.25984/1881324 ; https://data.openei.org/submissions/5763 ; https://catalog.data.gov/dataset/lbnl-fault-detection-and-diagnostics-datasets | 센서 오류/실제 밸브·제어 반응 분리, 정상 노출 구간과 시간 단위, 제조업 밖의 독립 테스트 | 실제 반도체 제품 품질·게이지 교정·정비 기회비용 동시 자료 아님. 원시 자료 전체 다운로드/검사 **not found**(이번에 미실행) |
| LBNL FDD FCU | 기관 목록은 17가지 고장, 1년 HVACSIM+ 모의자료. Figure 7의 +2°C 센서 bias 사례. https://faultdetection.lbl.gov/data/ ; https://doi.org/10.1038/s41597-023-02197-w | 제품/측정과 제어 영향이 다른 라벨을 검증 | unaltered simulation output은 물리 실험의 독립 기준계측 아님 |
| LBNL FDD RTU | 5대 RTU, 10종 고장, 기간 1–183일, 시뮬레이션 및 실험실/현장. https://faultdetection.lbl.gov/data/ | 상이한 자료 생성 방법별 외부 검증 | 각각의 샘플 간격·정비 라벨은 파일별 문서 확인 필요; 일괄 수치 **not found** |
| TSB-AD-U/M, Liu & Paparrizos (2024) | 공개 benchmark 코드/데이터. https://github.com/TheDatumOrg/TSB-AD ; https://thedatumorg.github.io/TSB-AD/ | anomaly 라벨·모델 비교·지표 함정 테스트, causal preprocessing 별도 적용 | 공장 독립 참값·정비 인과 효과 불충분, online ARL 자료로 자동 인정하지 않음 |
| Gopaluni et al. (2025) | 원고와 실험 발생기/이상 주입 수식, 기준기간·계절·변동 조건. https://pmc.ncbi.nlm.nih.gov/articles/PMC12490868/ | 정상 이력 오염과 count 센서 검증 | 원 환자별 자료와 코드 전체 다운로드 확인 **not found**; 월별 건수는 물리 연속센서 대체 불가 |
| 처방약 Phase I 사례, Yao et al. (2023) | DEA ARCOS 기반 사례와 보정 방식. https://doi.org/10.1080/00224065.2022.2139783 | 추정오차 포함 Phase I FAP | 사례의 원시 추출 파일·실제 이상 원인 독립 검증 **not found** |
| 이번 보고서 5.4절 AR 전이 발생기 | 모든 seed·모수·코드 공개, 합성 라벨/정상/고장 시점 정의 | 상관구조 변화와 한계 미교정 실패를 unit-test | 실측 계수나 실제 장비 품질/정비 정확도 증거 아님 |

데이터셋을 실제 내려받아 차트를 비교했다는 주장은 하지 않는다. 5절의 자체 발생기만 실행했다. 기존 보고서에서 이미 소개한 Tennessee Eastman, NIST 기준표준물 및 ISO 예제를 중복 목록으로 늘리지 않았다.

## 8. 프로젝트에 추가할 검증 계약과 적용 순서

### 8.1 모델 및 데이터 접근 계약

이 절의 선택값과 판정은 연구 제안이다. 기존 X051의 권고(모델/한계/시드 봉인)는 유지한다. 새로운 검증 항목은 다음과 같다.

| 추가 시험 | 실험 계약 | 불합격 조건 |
|---|---|---|
| Phase I 오염 | 정상 외에 과거 고장, 교정 직후 과도응답, 레시피 전환을 섞는 스트레스 팔; 독립 라벨로 구분 | 과거 이상을 정상 학습한 뒤 신규 동일 고장을 정상으로 간주하거나 정상 FAP 초과 |
| 기준별 위험 | 기준판별 B, 별도 정상 검정, 기준판-시험판 교차 반복, 추정 오차 스트레스 | 평균만 합격하고 기준판별 위험 상위 꼬리 실패 |
| 상관구조 고장 | μ 일정·주변 분산 일정인 φ 변화, AR(2) 또는 센서쌍 lag 변화 | 평균 변화 감지만으로 전체 고장 검출 성능을 주장 |
| 샘플링 | Δ, 결과 가용시간, 짧은 pulse·ramp 및 고장 유도 추가 검사 | 중복 hold를 새로운 관측으로 사용, 미래 결과가 입력에 있음, 관측 기회 감소를 숨김 |
| 합성 경보 | 센서별, 모델별 가설 은행 포함 합성 로직을 하나로 보정 | 각 차트의 한계만 맞고 설비 전체 위험 미충족 |
| 계측/물리 분리 | sensor bias/gain, process shift, actuator stuck, sensor-in-loop | 원인 라벨·제어 경로·독립 결과를 혼합 |
| ML/e-detector | causal feature, 보류 normal + faults, 정상 조건부 가정 확인 | 근사 coverage나 이론 ARL을 실제 오경보 시험 대신 사용 |
| 경제성 | 독립 결과 동일화, 정책 분기, 검사/정비 capacity 기록 | 신호 감소 또는 검출률 상승만으로 유지보수 정책 채택 |

권고 근거: https://doi.org/10.1002/sim.70075 ; https://doi.org/10.1016/j.csda.2018.07.013 ; https://doi.org/10.1109/TIT.2024.3384510 ; https://doi.org/10.1038/s41597-023-02197-w ; https://doi.org/10.51387/23-NEJSDS51 ; https://doi.org/10.1287/mnsc.2022.4547 .

### 8.2 검증 순서와 결정 기준

1. **기준선 및 정보 계약:** 현행 관리도를 비교 대상으로 기록한다. 정상 운전모드별 ACF, 물리단위, 정상 적용 범위, 관측 및 가용시간, 검사비·시간, 독립 평가 규칙을 정한다. 데이터 수가 부족하면 thin-state / not found로 남기고 임의 보완하지 않는다.
2. **동일 오경보 계약:** 후보마다 동일 장비 단위 또는 판 단위의 정상 horizon 위험 목표와 허용오차, 정상 노출시간, 알림 에피소드, ARL 하한 및 기준판별 통과 확률을 사전에 정한다. 명목 한계가 보류 위험을 만족하지 못하면 탈락시킨다. 한계는 calibration에서만 조정, final test는 새 시드로 한다. 별도 예산이 있으면 검출 지연과 미검출을 보고한 뒤 경제성 비교.
3. **후보 검출기:** 현행 I–MR/Shewhart(비교군), AR/상태공간 혁신 EWMA/CUSUM, 원신호 상관 보정, 동역학 고장 LLR 은행을 1차로 비교. 조건부 분위수/e-detector/WLCUSUM 및 ML 후보는 동일 정보·오경보 조건으로 추가. 차트당 계산량, 메모리, 갱신 지연 및 불확실성 기록. 어떤 모델도 필수 합격으로 미리 선언하지 않는다.
4. **시드와 평가:** 평가 horizon, 예측 초기화, 변화 시점, 결측, mode switch, 계측 지연, 조치 잠금, 후보 선택을 고정한다. 보류 실험은 독립적인 기준판과 고장판을 통해 재현. 단순 점 분할은 시계열 누출을 만들 수 있으므로 run/seed 단위 분리. 명목 p를 유지했다고 ARL 통과로 인정하지 않는다.
5. **물리 증거→개입:** 그림자 모드에서 경보/진단 성능 확인 후 제한된 what-if와 독립 평가. 센서 교정·물리 수리·추가 검사·기존 정책의 행동효과를 분리. 비용과 고장 해소를 별도 장부에 기록. 안전/규격 위반은 통계적 정상 여부와 독립적으로 적용.
6. **기준 업데이트:** 실제 정상 변화임이 독립적으로 확인될 때만 새 버전을 승인한다. 검사 규칙, 정상 학습 및 한계의 provenance를 함께 version/hash. 과거 결과를 새 기준으로 조용히 재판정하지 않는다.

근거: https://doi.org/10.1080/00224065.2022.2139783 ; https://doi.org/10.1016/j.csda.2018.07.013 ; https://arxiv.org/abs/2310.08789 ; https://proceedings.mlr.press/v202/xu23r.html ; https://nejsds.nestat.org/journal/NEJSDS/article/59/text ; https://doi.org/10.1001/jama.2022.21383 ; https://doi.org/10.1287/mnsc.2022.4547 .

### 8.3 어떤 레버를 새로 만들 것인가

기존 AMS의 상태/정보 간격/패턴/PCA 단계를 변경하라고 단정하지 않는다. 후보 레버는 감시 cadence, 보정한계·reset, 정상모형 승인, 물리 기준 확인 및 독립 검사, 고장가설 은행, 검사 비용 및 정비 우선순위다. 상태별 정보량 기반 후보가 실제 정상 위험과 검출 지연에서 성능을 개선하는지 확인해야 한다. 고장 가설 수를 임의의 상위 N개로 고정하지 않고 물리 근거, 관측 가능성 및 계산예산을 함께 검토한다. 구체적인 생산 수치·실제 모수의 최적값은 **not found**.

## 9. 근거의 공백, 판단의 한계, 2021–2026 동향 정리

| 연도 | 이번 관점의 주요 추가 근거 | 근거 수준 |
|---|---|---|
| 2021 | EnbPI의 mixing 가정하 시계열 근사 coverage; 추정 오차 있는 count 차트 | 조건부 이론 및 실험: https://proceedings.mlr.press/v139/xu21h.html ; https://doi.org/10.1016/j.cie.2021.107331 |
| 2022–2023 | target trial; 부분관측 유지보수; Phase I 자기상관 FAP; WLCUSUM; HVAC 라벨; SPCI | 원저별 조건부 결과, 데이터 공개: https://doi.org/10.1001/jama.2022.21383 ; https://doi.org/10.1287/mnsc.2022.4547 ; https://doi.org/10.1080/00224065.2022.2139783 ; https://doi.org/10.1109/TIT.2023.3274646 ; https://doi.org/10.1038/s41597-023-02197-w ; https://proceedings.mlr.press/v202/xu23r.html |
| 2024 | AR 숨은 교란 sequential detection, e-detectors, 조건부 금융 분위수, 불완전 검사 정비, TSB-AD | 정리/조건부 연구 결과: https://doi.org/10.1109/TIT.2024.3384510 ; https://doi.org/10.51387/23-NEJSDS51 ; https://doi.org/10.1002/asmb.2865 ; https://doi.org/10.1016/j.cie.2023.109856 ; https://doi.org/10.52202/079017-3437 |
| 2025 | 이전 유행으로 오염된 기준에 대한 rolling surveillance 비교; TAB 벤치마크 | 재현 가능 실험의 구조/벤치마크: https://doi.org/10.1002/sim.70075 ; https://doi.org/10.14778/3746405.3746407 |
| 2026 | 항공 센서 물리/ML 비교; ISO 현행판 6월 재확인; 벤치마크 커뮤니티 제출 | 항공은 공개 초록 수준, ISO 공식 상태, 저장소 공지: https://doi.org/10.1016/j.measurement.2026.120416 ; https://www.iso.org/standard/69641.html ; https://github.com/TheDatumOrg/TSB-AD |

- 원저 전문을 직접 열 수 있었던 자료: e-detector 학술지 HTML, Sun & Zou 공개 원고 HTML, Gopaluni et al. PMC 저자 원고, HVAC Scientific Data 본문, POMDP 출판사 기록. ICML/NeurIPS 공식 논문 초록 및 원저 색인도 확인하였다. 출판사 403/429로 차단된 논문은 제목·저자·연도·출판사 공개 초록과 색인에서 확인 가능한 범위만 사용하였다. 외부 원저의 미확인 수치표는 **not found**.
- 특히 사용자 질문의 NIST 비교 원문 ARL 표, ISO 유료 전문, 2021–2026 인접 분야 전체를 관통하는 동일 φ×평균 이동×추정오차별 통합 ARL 수치표 **not found**. 일부 개별 연구의 비교 조건/표와 이번 자체 발생기 결과를 분리해 제공했다. 우리 실험의 제한 지연은 일반 ARL_1을 대신하지 않는다.
- 실제 생산 라인의 독립 제품계측·계측기 오차·정비 개입·검사 변경·정비 용량손실을 동시에 갖춘 외부 공개 검증자료 **not found**. HVAC는 유용한 인접 분야 자료이지만 실제 웨이퍼 제품 참값의 대체 증거는 아니다.
- 실측 센서의 정상 φ, 모델 파라미터 오차 분포, 실제 정비 기회비용과 손실률, 경보→정비 결정의 인과효과는 제공되지 않았고 측정하지 않았다. 제시된 5절 시험 설계(8,000개/조건, H=240, 변화 81번째, 정상 위험 .05, 고장 가설 값)는 조사자가 정한 연구용 조건이며 제품 도입 기준이 아니다.
- 최신 자료는 검색일(2026-11-28)까지 확인된 것을 사용했다. 출판연도가 2027로 표시되는 연구를 2026 성과인 것처럼 넣지 않았다. 체계적 문헌검색의 완전성 또는 전 세계 모든 분야에서 최신임을 보증하지 않는다.
- 코딩·프로젝트 파일 변경은 요청된 새 보고서 이외에 하지 않는다.

## 10. 이 관점이 우리 사례에서 바꾸는 것 — 권고와 출처 매핑

| 바꾸는 것 | 적용 판정 | 지원하는 원저/기관 URL |
|---|---|---|
| A01. Phase I 전체 이력 FAP와 Phase II ARL을 별도 봉인 | 기준 추정·오염의 위험 분리 | https://doi.org/10.1080/00224065.2022.2139783 ; https://doi.org/10.1002/sim.70075 |
| A02. 평균 ARL 대신 기준판별 정상 위험의 꼬리도 승인조건 | 추정 오차 스트레스, 실패 기준 탈락 | https://doi.org/10.1016/j.csda.2018.07.013 ; https://doi.org/10.1016/j.cie.2021.107331 |
| A03. 물리 샘플 간격, 가용시각, 정상 조건부 전이의 기록 | 시간순 검출·누출 차단, 상태별 보정 | https://arxiv.org/abs/2310.08789 ; https://www.iso.org/standard/69641.html |
| A04. 평균뿐 아니라 상관·분산·교차동역학의 LLR 은행 | 동일 정상 위험, 동역학 고장 적기율과 지연 비교 | https://doi.org/10.1109/TIT.2024.3384510 ; https://doi.org/10.1016/j.cie.2024.110675 |
| A05. 고장 모수의 인과적 창 추정; 정상 모수는 고정 | 미지 크기 적응과 기준 오염을 분리 | https://doi.org/10.1109/TIT.2023.3274646 |
| A06. 조건부 분위수/e-detector를 별도 경쟁 후보로 | 예측 coverage와 ARL을 혼동하지 않음; 가정 실패 시 탈락 | https://proceedings.mlr.press/v139/xu21h.html ; https://proceedings.mlr.press/v202/xu23r.html ; https://doi.org/10.51387/23-NEJSDS51 ; https://doi.org/10.1002/asmb.2865 |
| A07. 센서 bias/gain, 실제 물리량, 명령/실제 동작 및 독립 결과를 분리 | sensor-only vs sensor-in-loop, 실제 고장 원인·경로 확인 | https://doi.org/10.1016/j.measurement.2026.120416 ; https://doi.org/10.1038/s41597-023-02197-w |
| A08. TSB-AD/DOE FDD 및 이번 합성 발생기로 외부 평가 확장 | 합성·실험실·현장 자료 등급 구분, 온라인 지연·위험 교정 | https://doi.org/10.25984/1881324 ; https://github.com/TheDatumOrg/TSB-AD ; https://doi.org/10.14778/3746405.3746407 |
| A09. 검사 정보가치와 정비 용량손실 포함; 경보와 행동 분리 | 현행 정책 대비 독립 결과 및 비용 개선 확인 | https://doi.org/10.1287/mnsc.2022.4547 ; https://doi.org/10.1016/j.cie.2023.109856 |
| A10. 검사·정비 개입의 time zero, 적격집단, 독립 결과와 추적기간 사전 계약 | 관측 횟수 차이를 물리 개선으로 오인하지 않음 | https://doi.org/10.1001/jama.2022.21383 ; https://doi.org/10.1038/s41597-023-02197-w |
| A11. 명목 3σ 및 합성 관리도 보정 실패는 실제 보류 정상 스트림에서 탈락 | NIST/ISO 기준은 출발점, 프로젝트 위험·지연 계약이 판정 | https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data ; https://www.iso.org/standard/69641.html ; https://doi.org/10.1016/j.csda.2018.07.013 |
