---
id: X047-webgpt-critic
question_id: X047
domain: manufacturing-processes
source: webgpt-critic
title: 전지 초기 활성화와 후속 수명
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #24 — 전극 제조 이후 활성화 공정의 생산능력과 제품 수명이 서로 연결되도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X047 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 배터리 화성 축약 모델의 반증 조건: 초기 지표가 좋아도 수명·수율·안전이 좋아지지 않는 경우

- 조사 기준일: 2026-11-28
- 관점: 반대 증거, 실패 사례, 효과의 부재, 숨은 가정, 잘못된 검증 및 일반화 실패만을 중점적으로 조사.
- 비교 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X047/webgpt.md (master에서 GitHub 플러그인으로 직접 읽음; 당시 blob 98c0b40de71db439fd6b386ff9e17beba08ba751).
- 방법: 일반 채팅에서 웹 검색, 출판사 색인 본문, 연구기관 저장소, 저자 공개 PDF와 원자료 랜딩을 교차 확인. Deep Research 미사용. 기존 보고서에서 사용하지 않은 연구를 우선하고, 필수 seed 및 직접 반증에 필요한 기존 연구만 재사용.
- 가정: 액체 전해질 리튬이온 셀 단위 제조 어댑터. NMC/흑연 계열의 자료를 기본으로 하되 Si/흑연, 전극 로딩, 전해액의 반례를 별도로 검토한다. 공장 전체의 전력계, 제품 규격, 허용 위험, 실제 레시피, 제조 lot 분포는 제공되지 않았다. 실험 논문의 전류·온도를 실제 생산 운전 지시로 쓰지 않는다.
- 증거 표시: **확립(정의/관측)** = 수학적 정의 또는 명시된 실험에서 관찰된 결과; **관행** = 조건부로 사용되는 모델·시험; **논쟁/가설** = 기전 해석 또는 미검증 일반화; **제안** = TAKT의 반증 실험·구현·판정 계약, 실제 검증 결과가 아님; **not found** = 조사에서 확인되지 않음, 부재를 증명하지 않음.

## 0. 결론: 화성 시간을 줄이는 모델은 만들 수 있지만 수명을 보장하는 모델은 아직 아니다

기존 종합 보고서의 조건부 채택을 더 좁혀야 한다. 시간·단자 전하·에너지는 계측값의 적분으로 검증할 수 있다. 그러나 초기 비가역 손실이나 저항이 수명과 연관된다는 사실은 그 지표만을 조작해 수명과 안전을 개선할 수 있다는 인과 증거가 아니다. 특히 서로 다른 화성법에서 비슷한 수명이 나오고, 서로 다른 열화 메커니즘이 같은 용량·저항을 만들고, 초기 품질 검사에서는 차이를 검출하지 못했는데 후속 수명이 감소하는 직접 사례가 있다.

| 새로 확보한 핵심 반증 | 무엇을 부정하는가 | 근거 |
|---|---|---|
| Si/흑연–NMC532의 186 h와 13.2 h 화성: 용량 감소율 차이를 관찰하지 못함 | 느린 화성이 반드시 오래 가거나, 빠른 화성이 반드시 수명을 증가시킨다는 양쪽의 단조 가정 | Rago et al., 2019, Journal of Power Sources, 126548. https://doi.org/10.1016/j.jpowsour.2019.04.076 |
| NMC622/흑연 4 Ah: 53.3→5.3 h 전략의 평균 수명은 감소하고, 2.4 h 전략은 소폭 증가 | 시간만으로 레시피를 정렬하는 최적화, 초기 검사 통과만으로 수명 확보 주장 | Stock et al., 2024, Journal of Power Sources 613, 234858. https://doi.org/10.1016/j.jpowsour.2024.234858 |
| NMC811/흑연: 얇은 전극에서 허용되는 고속 화성이 높은 로딩에서 석출·Li 손실을 유발, 전해액 변경으로 완화 | 보편 C-rate 허용창, 실험실에서 양산으로 직접 전이 | Ober & Manthiram, 2025, EES Batteries 1, 891–901. https://doi.org/10.1039/D5EB00037H |
| 탄소흑 모델의 특정 초기 환원 생성물은 후속 패시베이션에 기여하지 않음 | 모든 초기 비가역 전하를 보호성 SEI로 변환하는 모델 | Attia, Harris & Chueh, 2021, JES 168, 050543. https://doi.org/10.1149/1945-7111/abff35 |
| 다른 세 가지 열화 모델 모두 용량·저항을 적합하지만 열화 모드는 서로 다름; 상세 모델도 10°C 검증 실패 | 용량·저항 적합만으로 물리적 계수 식별 및 외삽 검증을 인정 | Li et al., 2025, Nature Communications 16, 2776. https://doi.org/10.1038/s41467-025-57968-3 |
| 초기 예측의 성능 중 상당 부분은 시험 프로토콜 자체에서 얻을 수 있음 | 프로토콜 차이를 구별하는 정확도를 셀 개별 등급 능력으로 오인 | Geslin et al., 2023, Joule 7, 1956–1965. https://doi.org/10.1016/j.joule.2023.07.021 |

**권고 판정:** 물리적으로 검증된 범위를 넘어서는 수명·안전 자동 추천은 보류. 화성 레시피 후보의 수명 분포는 시험 조건부 확률로만 표현하고, 동일 품질·안전의 독립 검증을 통과하지 않은 후보는 비용 우위가 있어도 생산 채택 대상으로 표시하지 않는다. 아래 수식은 이 판단을 반증 가능하게 만드는 구현 계약이다.

## 1. 어떤 조건에서 기존 성공 결과와 반대가 되는가

### 1.1 추가 직접 실험: 무효과, 수명 손실 및 조건부 역전

| 저자/연도/학술지 | 셀과 비교 경계 | 화성 시간 및 결과 | 반증의 범위/한계 |
|---|---|---|---|
| Nancy Dietz Rago, John K. Basco, Anh Vu, Jianlin Li, Kevin Hays, Yangping Sheng, David L. Wood III, Ira Bloom (2019), Journal of Power Sources, 126548 | 750 mAh 파우치, Si/흑연–NMC532, 저율과 빠른 화성 비교 | 186 h 대 13.2 h. 용량 감소율 차이 관찰되지 않음. 느린 화성에서 음극 표면 F가 더 많았으나 SEI 조성과 전기화학 성능의 차이가 일대일로 연결되지 않음 | DOE 연구팀 발표는 후속 30°C, 3.0–4.1 V, 1C, 100회 사이클을 명시. 장기 EOL의 통계적 동등성 및 안전 동등성은 not found. https://doi.org/10.1016/j.jpowsour.2019.04.076 ; https://www.ornl.gov/publication/effect-formation-protocol-cells-containing-si-graphite-composite-electrodes-12 ; https://www.energy.gov/sites/default/files/2019/06/f64/bat166_bloom_2019_p_4.15_9.58am.pdf |
| Sandro Stock, Jonas Böhm, Manuel Ank, Philipp Rath, Markus Lienkamp, Rüdiger Daub (2024), Journal of Power Sources 613, 234858 | 4 Ah NMC622/흑연 파우치, 가스 발생 기반 전류/전압 구간 변경 전략 | 기준 53.3 h, 전류 변경 5.3 h, 전압 변경 2.4 h. 80% EOL 기준 평균 수명 각각 574, 508, 약 612회(마지막 값은 보고된 +6.6%를 곱한 근사). 전류 변경군 -11.5%, 전압 변경군 +6.6% | 전류 변경군의 수명 저하는 기준군 표준편차 범위 내였다는 저자 주의가 있음. 전압 변경군 또한 유의한 수명 차이로 확정하지 않음. 72 h 조건화 및 용량/EIS/DCIR 시험은 별도. 시험 온도 및 모든 반복 셀 원자료·독립 안전시험은 이번 조사에서 not found. https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://portal.fis.tum.de/en/publications/data-driven-approaches-for-the-fast-formation-of-lithium-ion-pouc/ |
| Seamus Ober, Arumugam Manthiram (2025), EES Batteries 1, 891–901 | NMC811/흑연, 일반 전해액과 LiFSI 기반 국소 고농도 전해액(LHCE), 전극 면적 용량 변경 | 약 2.2 mAh/cm² 로딩에서는 약 1C까지 견디나 약 5.0 mAh/cm²에서는 Li 석출로 가용 Li와 비용량 크게 감소. LHCE에서는 높은 로딩에서도 첫 사이클 2–3 h 및 작은 초기 용량 손실 보고 | 시간은 첫 사이클의 시간이며 모든 공장 단계가 아님. 전해액·설계 변경의 영향과 순수 레시피 변경을 분리. 해당 수치의 산업 안전 승인·보편 온도창은 not found. https://doi.org/10.1039/D5EB00037H ; https://pubs.rsc.org/en/content/articlehtml/2025/eb/d5eb00037h |
| Sebastian Klick, Philipp Finster, Karl Martin Graff, Carlos Ziebert, Gereon Stahl, Felix Weber, Egbert Figgemeier, Dirk Uwe Sauer (2026), EES Batteries 2, 1023–1039 | NMC622/흑연, 화성 온도 45/60/80°C, 이후 1.5C 사이클 시험 25/45°C | 80°C 화성은 초기 용량·활성물질·Li 재고 측면에서 불리하지만 이후 용량 감소가 완만함. 낮은 화성온도군에서는 RPT/저율 사이클에 따른 용량 회복이 나타남. 초기 분석 49셀, 각 열화온도에서 화성온도별 4셀 | 실험은 압력을 외부에서 가하지 않은 조건. 기전 설명과 절대 용량·안전 합격을 분리. 세 온도의 동일 등급 합격률 및 공장 총 화성시간·전력 수치는 not found. https://doi.org/10.1039/D5EB00218D ; https://publikationen.bibliothek.kit.edu/1000192712 |
| Jantakan Nedsaengtip, Niloofar Karami, Qijin Huang, Natalya Chernova, Shalabh Gupta, Vibha Kalra (2026), Energy Storage Materials, 105613, journal pre-proof | 독점 혼합금속 인산염(BMLMP)/흑연 풀셀, operando SHINERS/EIS-DRT | 저율 C/10과 달리 C/2에서 확산 제한·불균일 계면 가능성. 느린 충전 유지 또는 형성 완료 시점의 사이클 단축 방식으로 최대 60% 시간 감소 및 비교 가능한 성능 보고 | 2026-10-28 온라인 pre-proof의 출판사 초록 기준; 절대 시간·장기 수명 분포·온도창은 not found. 다른 화학계에 수치 전용 금지. https://doi.org/10.1016/j.ensm.2026.105613 ; https://www.sciencedirect.com/science/article/abs/pii/S2405829726007452 |

Rago 연구에서 화성 시간은 약 92.9% 줄었다(본 보고서 계산: 1−13.2/186). 그럼에도 초기 100회 시험에서 용량 감소 속도 개선을 관찰하지 못했다. 그러므로 무효과를 학습 데이터에서 제외하면 안 된다. 반대로 비슷한 감소율은 빠른 화성이 실패했다는 뜻도 아니다. 공정 시간 개선만으로 경제성이 성립하는지, 수명 비열등성·초기 품질·안전 게이트까지 충족하는지를 각각 평가해야 한다. 출처: https://doi.org/10.1016/j.jpowsour.2019.04.076 ; https://www.energy.gov/sites/default/files/2019/06/f64/bat166_bloom_2019_p_4.15_9.58am.pdf

Stock 논문은 특히 강한 반증 구조다. 동일 논문 내 기준의 평균 수명 574회에 대해 5.3 h 프로토콜은 508회이며, 기준군 한 셀은 388회에 EOL을 맞았다. 전류 변경군의 표준편차는 25회였고 초기 용량 유지 양상은 좋았지만 약 300회 이후 감소가 빨라졌다. 초기 단일 시점이나 평균만으로 판단하면 장기 역전을 놓친다. 출판사 초록의 −11.5%와 결론의 약 −12.5% 표기가 서로 다르므로 여기서는 508/574−1≈−11.5%와 초록을 채택하고 결론의 차이를 숨기지 않는다. 통계적 비열등성은 본 조사로 입증되지 않았다. 근거: https://doi.org/10.1016/j.jpowsour.2024.234858

또한 해당 연구의 수명 예측 7.4% 성능은 등급 전 검사 데이터와 수명 시험의 첫 50사이클 특징을 함께 사용한 결과다. 화성 직후의 예측에 이 수치를 붙이는 것은 관측 경계 위반이다. 데이터 제공 방식은 출판사 Data availability에서 요청 시 제공이라고 명시하며 즉시 내려받는 공개 원자료 링크는 not found. https://www.sciencedirect.com/science/article/pii/S0378775324008103

### 1.2 기존 seed 성공 사례와 직접 반례의 관계

기존 보고서에서 이미 소개한 세 논문은 새 독립 증거로 다시 세지 않는다. 다음은 반대 방향으로 해석하는 데 필요한 최소 교차검증이다.

- Cui et al. (2024), Joule 8, 3072–3087: 62개 화성 프로토콜, 186셀, 하나의 후속 열화 조건. 빠른 첫 충전의 평균 수명 +50%라는 결과는 해당 SC-NMC532/인조흑연 셀의 결과이지, 모든 화학계의 효과 계수가 아니다. https://www.sciencedirect.com/science/article/pii/S2542435124003532 ; https://doi.org/10.1016/j.joule.2024.07.024
- Mao et al. (2018), Journal of Power Sources 402, 107–115: NMC811/흑연의 다섯 프로토콜 10–86 h 비교에서 너무 짧은 화성은 Li 석출과 불량한 성능을, 너무 긴 화성은 장기 성능 개선을 보장하지 못했다. https://www.ornl.gov/publication/balancing-formation-time-and-electrochemical-performance-high-energy-lithium-ion ; https://doi.org/10.1016/j.jpowsour.2018.09.019
- Weng et al. (2021), Joule 5, 2971–2992: NMC111/흑연 파우치의 56→14 h 사례에서 수명 증가는 관찰되었으나 고온 열화 후 팽창이 발견되었다. 70% 상대 용량 수명과 팽창 없는 수명은 다른 지표다. https://doi.org/10.1016/j.joule.2021.09.015 ; https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf

이들은 모순된 논문이 아니라 **조건과 관측값이 서로 다른 연구**다. 동일한 설계·레시피·사용조건을 독립 실험실에서 그대로 반복했는데 Cui의 +50%를 재현하지 못했다는 직접 재현 실패 연구: **not found**. 이종 화학계에서 얻은 반례를 엄밀한 동일 조건 재현 실패라고 부르지 않는다. 그렇지만 화학계·전해액·로딩을 무시한 범용 효과계수를 도입하기에는 직접적인 반증으로 충분하다.

## 2. 화성 전후 관측 계약: 측정이 곧 물리 상태라는 착각

### 2.1 등급 결정 시점과 정보 누출

시각 $t_g$를 실제 공장의 등급 결정에 필요한 마지막 검사 완료 시각으로 정한다. 레시피 변경 결정을 내리는 시각 $t_d$는 그보다 앞설 수 있다. 모델을 둘로 구별해야 한다.

$$
\widehat F_{\rm plan}(n)=P(N\le n\mid u,m_{\rm pre},\pi),\qquad
\widehat F_{\rm grade}(n)=P(N\le n\mid u,m_{\le t_g},\pi)
$$

- $u$: 실행할 화성 입력(설정 전류 A, 전압 V, 온도 K, 종료조건, 휴지시간 s 등).
- $m_{\rm pre}$: 설계, 소재, 전극 로딩, 제조 이력 등 화성 전 실제로 알려진 자료.
- $m_{\le t_g}$: 등급 결정 전 확보된 전압·전류·용량·저항·온도 등의 관측.
- $\pi$: 미래 수명 시험의 명시된 사용조건. 미래의 실제 계측 결과와 구별한다.
- $N$: 수명 사이클 또는 EFC, $n$: 동일 단위의 시간축. CDF는 무차원.

**제안:** 화성 계획 모델이 새 프로토콜의 마지막 방전 특징을 아직 관측하지 않았으면 그 특징을 실측치처럼 입력하지 않는다. 별도 물리/통계 전이모형으로 예측하고 그 오차까지 수명 분포에 전파할 수는 있다. 등급용 모델에서는 미래 첫 50회 열화, 미래 최대 용량, EOL까지의 데이터 길이, EOL 정규화 계수, 사후 이상셀 삭제 여부 등을 입력으로 금지한다. 이러한 구분의 근거는 Geslin의 예측 과업별 특징 분석, Stock의 50사이클 입력, Rhyu의 화성 전용 입력이다. https://doi.org/10.1016/j.joule.2023.07.021 ; https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://doi.org/10.1016/j.joule.2025.101884

| 정보 | 실제 계측/추정 구별 및 실패 조건 | 반증 방법 |
|---|---|---|
| 초기 용량 $Q_0$ [Ah] | 첫 방전, 화성 말기 방전, 표준 저율 기준 용량을 혼용하면 전극 이용 범위·분극·종료 전압이 달라짐 | 동일 온도, 전압창, 전류, 휴지 후 다시 측정. 절대 용량 차이를 보존. https://doi.org/10.1039/D5EB00218D |
| 초기 손실 $Q_{\rm irr}$ [Ah] | 충방전의 차이이지 SEI의 질·조성·피복률을 직접 나타내는 센서는 아님 | 다른 전압 구간 손실을 분리, 후속 CE, 전극별 용량 및 필요시 직접 표면/석출 분석. https://doi.org/10.1149/1945-7111/abff35 ; https://doi.org/10.1038/s41467-025-57968-3 |
| 저SOC 저항 $R_{\rm LS}$ [Ω] | SOC와 측정온도 및 펄스 정의가 달라지면 레시피 효과를 덮을 수 있음 | 같은 SOC/온도 재측정, SOC 추정오차를 의도적으로 주입하고 수명 예측 순위 변화 검정. https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf |
| $T_{\rm set}, T_{\rm surface}, T_{\rm core}$ [K] | 설정값과 표면값과 내부 추정값을 동일하게 취급하지 않음 | 보정 센서, 열저항·열용량의 독립 시험. 고온의 성능/초기 손실 역전 별도. https://doi.org/10.1149/1.2113792 ; https://doi.org/10.1039/D5EB00218D |
| 가스량·팽창·외관 [mL, mm 또는 무차원 비율] | 가스 발생 종료와 모든 계면의 안정화/안전 승인을 동일시할 수 없음 | 동일 시점과 압력에서 계측, 장기 후속 검사·독립 안전 시험. https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://doi.org/10.1016/j.joule.2021.09.015 |
| LLI, LAM, SEI 두께, 전극 이용률 | 내부 물리 상태를 단자 신호로부터 역추정한 경우 추정 모델과 불확실성을 보존 | 서로 다른 메커니즘으로 같은 용량/저항을 만들 수 있는지 탐색. https://doi.org/10.1038/s41467-025-57968-3 |

### 2.2 작은 SOC 오차가 저항 대리지표의 효과를 압도하는 구체적 계산

Rhyu et al. (2025), Joule 9, 101884, Methods 앞의 문제 정의에서 Weng 데이터의 두 화성군 저SOC 저항 차이는 약 10 mΩ, 낮은 SOC에서 4 percentage points 변화에 따른 저항 변화는 약 75 mΩ로 인용된다. 저자들은 SOC 0.5 percentage points 오차만으로도 상관관계가 흐려질 수 있고, 서로 다른 화성 온도에서는 저SOC 저항 하나가 충분하지 않다고 지적한다. 정확한 SOC 계산에 하루에 가까운 추가 저율 사이클이 필요할 수 있다. 출처: https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf (논문 p.2); https://doi.org/10.1016/j.joule.2025.101884

이 구간에서만 1차 근사를 적용하면(본 보고서 유도):

$$
R_{\rm pulse}={|\Delta V|\over |\Delta I|},\qquad
|\Delta R_{\rm SOC}|\simeq \left|{\partial R\over\partial z}\right| |\Delta z|
$$

$$
|\Delta R_{\rm SOC}|\simeq {75\ {\rm m}\Omega\over 0.04}\times 0.005=9.375\ {\rm m}\Omega.
$$

$R_{\rm pulse}$는 정해진 펄스 시간에서의 Ω, $\Delta V$는 V, $\Delta I$는 A, $z$는 0–1 SOC. 9.375 mΩ는 위 실험의 국소 민감도 추정값이지 모든 셀의 기울기가 아니다. 약 10 mΩ 군 차이에 거의 맞먹는 오차이므로 모델이 센서 오차를 무시하면 저항 기준 등급의 순서를 뒤집을 수 있다.

**제안 반증 시험:** SOC 오차, 센서 오프셋, 온도 오차, 펄스 길이 차이를 독립 측정 범위에서 주입해 순위 및 합격판정 안정성을 검증한다. 오차 범위 안에서 후보 우열이 뒤집히면 robust winner로 판정하지 않는다. 해당 공장의 SOC 계측 정확도·온도계 교정 성적서: not found.

### 2.3 초기 품질의 부재와 비열등성은 다르다

Stock의 초기 EOL(end-of-line, 출하 전) 검사는 72 h 달력 유지 후 C/3 용량, 80/50/20% SOC의 EIS 및 DCIR을 포함했다. 큰 품질 악화가 검출되지 않았지만 장기 평균 수명은 한 전략에서 감소했다. 여기서 제조 EOL(end-of-line)과 수명 EOL(end-of-life, 80% 용량)을 다른 필드로 명명해야 한다. https://doi.org/10.1016/j.jpowsour.2024.234858

검정에서 차이의 유의성이 나오지 않은 것은 동등하다는 증명이 아니다. 이를 본 프로젝트에서는 다음 사전 지정 판정으로 구분한다(수학적 정의 및 제안).

$$
\Delta_Q=E[Q_{0,B}]-E[Q_{0,A}],\qquad
\Delta_N=E[N_B]-E[N_A]
$$

동등성은 사전 지정한 마진 $m_Q>0,m_N>0$에 대해 각각 신뢰구간 전체가 $[-m_Q,m_Q]$, $[-m_N,m_N]$에 포함되는 경우로 정의한다. 비열등성만 요구할 경우에는 하한이 $-m$ 이상인지를 별도로 본다. $Q$는 Ah, $N$은 동일 시험의 cycle, 신뢰구간의 단위도 동일. 마진은 제품 및 측정 불확실성에서 정하며 연구의 평균 차이로 사후 설정하지 않는다. 해당 제품의 합격 마진, Rago 및 Stock 논문을 넘어선 제조사 독립 동등성 실증: not found. 근거가 되는 직접 사례: https://doi.org/10.1016/j.jpowsour.2019.04.076 ; https://doi.org/10.1016/j.jpowsour.2024.234858

## 3. 전하·에너지와 SEI/열화 축약식의 실패 지점

### 3.1 보존 장부는 보존하되 숨은 SOC 및 전극별 전하를 복원했다고 주장하지 않는다

충전 양의 전류 $I(t)$ [A], 단자전압 $V(t)$ [V], 시간 $t$ [s]에 대해(정의):

$$
Q_c={1\over3600}\int[I]_+dt,\quad Q_d={1\over3600}\int[-I]_+dt,\quad
E_c={1\over3600}\int V[I]_+dt,\quad E_d={1\over3600}\int V[-I]_+dt.
$$

$[x]_+=\max(0,x)$, $Q_c,Q_d$ 단위 Ah/셀, $E_c,E_d$ 단위 Wh/셀. 측정 구간별로 부호를 분리하고 실제 timestamp로 적분한다.

$$
{\rm ICE}=100{Q_{d,1}\over Q_{c,1}},\quad
Q_{\rm irr,obs}=Q_{c,1}-Q_{d,1},\quad
{\rm EE}=100{E_d\over E_c}.
$$

ICE와 EE는 %, 분모는 각각 대응 첫 충전량과 충전 에너지; $Q_{c,1}>0$, $E_c>0$에서만 정의. 비교 구간의 시작·끝 가역 상태가 다르면 충·방전 차이를 전부 비가역 손실이나 열이라고 부를 수 없다. 관측식과 열화 연구 근거: https://doi.org/10.1016/j.joule.2021.09.015 ; https://doi.org/10.1149/1.2113792 ; https://doi.org/10.1149/1945-7111/abff35

**반증용 전하수지(제안):**

$$
Q_c-Q_d=\Delta Q_{\rm rev}+Q_{\rm SEI}+Q_{\rm deadLi}+Q_{\rm other}+e_Q.
$$

모든 항은 Ah 당량/셀. $\Delta Q_{\rm rev}$는 측정 시작과 끝의 순 가역 저장 전하 변화(부호 있음), $Q_{\rm SEI}$는 SEI 반응 순소비, $Q_{\rm deadLi}$는 회복 불가능한 석출 Li의 순전하 당량, $Q_{\rm other}$는 기타 순 부반응 및 접근 불가능한 전하의 경계 의존 유효 잔차, $e_Q$는 계측/정의 오차. 이 식은 개별 항의 독립 측정값이 아닌 전하수지 제약이다. 일관된 화학량론과 계통 경계를 적용하고 중복 계상을 피해야 한다. 이 한 식만으로 모든 항을 유일하게 역산할 수 없다. 반증 근거: https://doi.org/10.1149/1945-7111/abff35 ; https://doi.org/10.1038/s41467-025-57968-3 ; https://doi.org/10.1039/D5EB00037H

공장 전력계가 없는데 단자 순에너지로 전기료를 추정하는 오류도 별개다. 제안:

$$
E_{\rm AC}={1\over3600}\int P_{\rm AC}(t)dt,\quad
e_{\rm good}={E_{\rm AC,all}+E_{\rm HVAC,allocated}\over N_{\rm accepted}}
$$

$P_{\rm AC}$는 순수입을 양수로 한 실제 설비 전력 W, $E_{\rm AC}$는 Wh, HVAC 항은 AC 계량 범위에 이미 포함되지 않은 할당분 Wh, $N_{\rm accepted}$는 합격 셀 수. 수입·수출 별도 장부를 유지하고 $N_{\rm accepted}=0$이면 지표는 undefined. 에너지수지의 물리 근거: Bernardi, Pawlikowski & Newman (1985), JES 132, 5–12, https://doi.org/10.1149/1.2113792 . 지정 데이터에서 공장 교류 계량 및 회생/HVAC 배분 원자료: not found. 이 항목을 경험적 상수로 숨겨서는 안 된다.

### 3.2 모든 SEI 전하가 동일한 보호막을 만든다는 가정의 반증

Peter M. Attia, Stephen J. Harris, William C. Chueh (2021), JES 168, 050543은 탄소흑 전극의 모델계에서 초기 EC 환원 전위 구간 약 0.5–1.2 V(전극의 Li 기준 전위, 풀셀 단자전압 아님)의 반응 생성물이 패시베이션에 기여하지 않는다고 보고했다. 더 낮은 전위 구간의 SEI 생성이 두 번째 사이클 CE에 영향을 주었으며, 특정 빠른 구간에서는 초기 손실 감소가 후속 손실 증가로 이어지지 않았다. 이 연구에서 후속 CE는 수명의 대리지표이며 상용 풀셀의 장기 EOL 실측과 같지 않다. https://doi.org/10.1149/1945-7111/abff35 ; https://escholarship.org/uc/item/4g59q1sw

따라서 다음 단일 상태식은 보편 모델로 채택하지 않는다.

$$
\delta={\bar V\over n_e F A}3600Q_{\rm irr,obs},\qquad N=g(\delta),\quad g'(\delta)>0.
$$

$\delta$ [m]를 보호성 막 두께, $\bar V$ [m³/mol]를 생성물 몰부피, $F$ [C/mol]를 패러데이 상수, $n_e$를 mol 전자/mol 생성물, $A$ [m²]를 실제 반응 면적으로 두면 첫 등식의 차원 자체는 맞는다. 하지만 모든 관측 손실을 같은 생성물에 할당하고 동일 피복률과 전도성을 가정하며, $g'$의 고정 양의 부호까지 가정한다. 이 전제들이 Attia의 모델계 및 Rago의 상이한 SEI 조성과 비슷한 성능에 의해 제한된다. https://doi.org/10.1149/1945-7111/abff35 ; https://doi.org/10.1016/j.jpowsour.2019.04.076

**최소 대안 후보(제안):** 보호성 계면 상태 $s\in[0,1]$과 손실 당량 $L$ [Ah]를 구분한다.

$$
\dot s=k_f(u,T)(1-s)-k_{\rm damage}(u,T)s,\quad
\dot L={A(j_{\rm pass}+j_{\rm nonpass}+j_{\rm dead})\over3600}.
$$

$k_f,k_{\rm damage}$ [s⁻¹], $j_{\rm pass},j_{\rm nonpass},j_{\rm dead}$ [A/m²]는 각각 보호성 생성, 비보호성 부반응, 비가역 석출 전류의 비음수 유효 크기. 이는 계면 물리의 새로운 확립 방정식이 아니라 단일 손실 상태 모델을 반증할 수 있는 최소 구조다. $s$를 직접 센서값이라 하지 않고 독립 표면 진단 또는 적합으로만 사용한다. 개별 계수 및 화학계별 수치 범위: not found. 관측 부족이면 이 모형의 계수를 자유롭게 늘리지 않고 경험적 불확실성으로 남긴다.

### 3.3 sqrt(t) 적합은 수송 메커니즘 식별이 아니다

표준 확산 제한 축약 모형의 예(관행, 일정 경계와 온도의 이상화):

$$
j=K_j/\delta,\qquad \dot\delta=Bj,\qquad
\delta(t)^2=\delta_0^2+2BK_jt.
$$

$j$ [A/m²], $\delta,\delta_0$ [m], $K_j$ [A/m], $B=\bar V/(n_eF)$ [m³/C]. $BK_j$ [m²/s]. 반응 면적 일정, 고정 농도 및 온도, 동일 층 구조 등을 가정한다.

이 형태에서 $K_j$가 용매 확산에 비례할 수도, 전자/중성 Li 전달과 관련된 유효 농도에 비례할 수도 있다. 시간 곡선 하나로 수송 종을 식별할 수 없다는 것이 핵심이다.

- Fabian Single, Arnulf Latz, Birger Horstmann (2018), ChemSusChem 11, 1950–1955: 전극전위 의존성을 실험 용량 감소와 대조했을 때 용매 확산·전자 전도·전자 터널링 모형은 정성적 불일치, 중성 Li interstitial 확산은 합치했다고 보고. 이 결론은 장기 성장과 해당 자료에 대한 기전 판별이지 모든 초기 화성 조건의 확정 법칙이 아니다. https://doi.org/10.1002/cssc.201800077 ; https://pubmed.ncbi.nlm.nih.gov/29528554/
- Lukas Köbbing, Arnulf Latz, Birger Horstmann (2023), Journal of Power Sources 561, 232651: 비교한 연속체 모델에서 용매 확산은 시간·SOC 의존성 중 하나를 맞출 수 있으나 동시에 맞추지 못했고 전자 확산은 두 의존성을 재현했다. SOC와 자가방전에 따라 시간 지수도 전형적인 제곱근에서 벗어날 수 있다. SOC와 무관한 열화 부분에는 추가 실험이 필요하다고 명시한다. https://doi.org/10.1016/j.jpowsour.2023.232651 ; https://www.sciencedirect.com/science/article/pii/S0378775323000265
- Manmi et al. (2024), JES 171, 100530(기존 보고서의 직접 반증 재사용): 첫 사이클 CE 저하 규모와 이후 안정화를 여러 표준 0D 모델이 과소 설명했다. 장기 식을 화성 최초 순간에 그대로 적용하는 것은 검증된 모델이 아니다. https://doi.org/10.1149/1945-7111/ad8548

**제안 시험:** 동일 경과 시간에서 SOC/음극전위와 온도를 달리하고, 동일 SOC에서 시간만 달리한 직교 설계를 사용한다. 적어도 하나의 독립 관측 축을 사용하지 않은 sqrt(t) 회귀식은 메커니즘이 아닌 경험식으로 등록한다.

Arrhenius 보정의 함정도 동일하다. 예를 들어

$$
k(T)=k_{\rm ref}\exp\left[-{E_a\over R_g}(1/T-1/T_{\rm ref})\right]
$$

$k,k_{\rm ref}$ [s⁻¹ 또는 선택한 동일 단위], $E_a$ [J/mol], $R_g$ [J/(mol·K)], $T,T_{\rm ref}$ [K]. 한 온도에서 $E_a$와 $k_{\rm ref}$를 식별할 수 없고, 기전이 바뀌면 동일 $E_a$의 외삽도 보장되지 않는다. Li et al.의 저온 검증 실패, Klick et al.의 초기 손실과 장기 열화의 반대 변화가 온도 단일계수 모형의 제한 근거다. https://doi.org/10.1038/s41467-025-57968-3 ; https://doi.org/10.1039/D5EB00218D . 지정 화성 데이터에 독립적으로 측정된 기전별 활성화 에너지: not found.

### 3.4 C-rate가 동일해도 전극 내부 부하는 같지 않다

Ober & Manthiram (2025)의 전극 로딩별 실험은 작은 셀에서 빠른 화성이 된다는 근거를 양산 두꺼운 전극으로 전용하는 문제를 직접 다룬다. 면적 용량을 $q_A$ [mAh/cm²], C-rate 숫자를 $r$ [h⁻¹], 평균 기하 전류밀도를 $j_A$ [mA/cm²]라 하면(정의):

$$
j_A=rq_A.
$$

동일 $r=1\ {\rm h}^{-1}$에서도 $q_A=2.2$와 $5.0$이면 각각 $j_A=2.2$와 $5.0$ mA/cm², 약 2.27배 차이다. 이는 논문의 로딩을 이용한 산술적 유도이며, 실제 전극 내부의 국소 반응전류밀도나 안전한 설정치를 의미하지 않는다. 전해액이 바뀌면 같은 면적 부하에서 결과도 바뀐다. https://doi.org/10.1039/D5EB00037H

석출 위험 조건의 축약 표현(제안):

$$
\eta_{\rm pl}(x,t)=\phi_s(x,t)-\phi_e(x,t)-U_{\rm Li},\quad
m_{\rm pl}=\min_{x,t}\eta_{\rm pl}(x,t).
$$

$\phi_s,\phi_e,U_{\rm Li},\eta_{\rm pl}$ [V]는 같은 기준의 음극 고체/전해질/금속 Li 평형 전위 및 석출 과전압; $x$는 전극 내부 위치 [m], $t$ [s]. 환원이 유리해지는 음의 과전압 구간은 위험 신호로 쓸 수 있으나 실제 석출 발생, 양, 가역성, 단락을 이 부호 하나로 판정하지 않는다. 평균 단자전압만으로 내부 최솟값을 보증할 수 없다. 근거: https://pubs.rsc.org/en/content/articlehtml/2025/eb/d5eb00037h ; https://doi.org/10.1016/j.jpowsour.2018.09.019

**TAKT 적용:** 면적 용량, 전극 두께/공극·유효 수송, 전해액 ID가 없으면 빠른 화성에 대한 안전창 검증 상태를 unknown으로 둔다. 단자 전류 기준으로만 만들어진 범용 허용 영역은 인정하지 않는다. 지정 데이터의 공간별 음극 과전압 독립 측정과 실제 공장 전극 계수: not found.

### 3.5 용량과 저항을 맞추는 모델이 열화 물리까지 맞추는 것은 아니다

Li, Kirkaldy, Oehler, Marinescu, Offer & O’Kane (2025), Nature Communications 16, 2776은 SEI만, SEI+전해액 고갈, 다섯 기전 결합 모델을 비교했다. 용량과 저항은 세 모델에서 적합할 수 있었으나 Li 재고 손실과 양·음극 활성물질 감소를 여러 온도에서 함께 적합하는 데에는 결합 모델이 필요했다. 별도의 검증 실험(Experiment 3)에서 상세 모형도 10°C에서 실패했고 25°C의 적합도는 40°C보다 나빴다. 저자들은 자료의 용량 회복·표본 간 차이와 미포함 열화 기전 가능성을 제시한다. https://www.nature.com/articles/s41467-025-57968-3 (Model validation, Fig. 6); https://doi.org/10.1038/s41467-025-57968-3

단순한 식별 반례를 구성하면(본 보고서의 가상 모형, 실제 셀 보정식 아님):

$$
y_Q=aL+bM,\qquad y_R=cL+dM+eZ.
$$

$L,M$은 LLI 및 LAM의 Ah 당량, $Z$는 저항 관련 무차원 잠재 상태, $y_Q$는 Ah 감소, $y_R$은 Ω 증가, $a,b$ 무차원, $c,d$ [Ω/Ah], $e$ [Ω]. 관측 2개에 상태 3개이므로 다른 조합이 같은 결과를 낼 수 있다. 비음수 등의 제약이 일부 범위를 줄일 수 있어도 일반적으로 유일성을 보장하지 않는다. 용량 적합 RMSE만으로 SEI 두께 또는 특정 원인을 확정하지 않는다.

추가 제안 진단은 측정 불확실성으로 정규화한 민감도 행렬의 랭크 및 특이값이다.

$$
J_{ki}={1\over\sigma_k}{\partial \hat y_k\over\partial\vartheta_i}s_i,\qquad H=J^T J.
$$

$\hat y_k$는 각 측정량(전압, 용량, 저항, 열화 모드)의 예측값, $\sigma_k$는 동일 단위의 독립 계측 표준편차, $\vartheta_i$는 모델 계수, $s_i$는 해당 계수의 물리 단위 기준척도. $J,H$는 무차원. 작은 특이값/평평한 프로파일이 존재하면 여러 계수 조합이 구분되지 않는다는 수치 경고로 쓴다. 단위가 다른 관측과 계수를 그대로 섞지 않는다. 랭크 임계값의 범용 수치: not found. 독립 진단 자료를 더 얻거나 차원을 줄이는 판단 근거: https://doi.org/10.1038/s41467-025-57968-3 ; https://doi.org/10.1039/D2CP00417H

### 3.6 달력 열화와 사이클 열화의 단순 합산은 경로 효과를 잃는다

Alexander Karger, Simon E. J. O’Kane, Marcel Rogge, Cedric Kirst, Jan P. Singer, Monica Marinescu, Gregory J. Offer, Andreas Jossen (2024), JES 171, 090512는 상용 셀 자료에 대해 세 가지 SEI-균열 상호작용 이론을 비교했다. 달력·사이클 열화를 따로 측정하여 단순 합한 값은 실제 결합 열화를 과소평가했다. 주기 중 입자 및 SEI 균열로 노출된 면에 이후 저장 중에도 SEI가 자라는 모델이 설명력을 보였고, 해당 데이터에서 입자 균열율은 사이클 수에 따라 감소하는 경향이 있었다. 특정 데이터의 결과를 균열의 보편 법칙으로 해석하지 않는다. https://doi.org/10.1149/1945-7111/ad76da

반증 가능한 잔차를 정의한다(제안).

$$
D_{\rm int}=D_{\rm mixed}-D_{\rm calendar}-D_{\rm cycle}
$$

$D$는 공통 초기 상태·시험 종료 조건과 측정 조건에서 계산한 용량 감소 Ah 또는 LLI Ah. 순수 달력/사이클 팔은 혼합 팔에서 해당 자극과 그 시간·처리량을 맞춰야 하며 동일 초기 손실은 한 번만 빼야 한다. $D_{\rm int}$가 계측 불확실성을 넘으면 독립 가산 모형은 거절. 단일 정속 사이클 자료만으로 $D_{\rm calendar}$ 및 $D_{\rm cycle}$ 분리를 완료했다고 표시하지 않는다.

비가산성을 표현하는 최소 축약 후보:

$$
\dot a_c=k_c(u,T)(1-a_c)-k_h(T)a_c,\quad
\dot L_{\rm SEI}=k_o(u,T,t)+a_ck_{\rm new}(u,T,t).
$$

$a_c$는 새로 노출된 반응면을 나타내는 정규화된 무차원 상태, $k_c,k_h$ [s⁻¹], $k_o,k_{\rm new}$ [Ah/s]. $k_h$는 물리적으로 균열이 치유된다고 단정하는 값이 아니라 유효 활성면 상태의 소멸/패시베이션 항이다. 동일 화성 상태에서 나중에 어떤 순서로 저장·사이클링하는가에 따라 다른 결과를 내는지 검증할 수 있는 후보일 뿐이다. 실제 계수는 not found. 근거: https://doi.org/10.1149/1945-7111/ad76da ; O’Kane et al. (2022), Physical Chemistry Chemical Physics 24, 7909, 결합 열화 모델과 경로의존성 https://doi.org/10.1039/D2CP00417H

### 3.7 숨은 knee 및 용량 회복

Attia et al. (2022), JES 169, 060517의 knee 리뷰는 급격한 수명 저하를 야기할 수 있는 여러 내부 경로 중에는 전기화학 신호에서 잘 드러나지 않는 것도 있다고 정리한다. 따라서 동일 SOH와 초기 저항을 가진 두 셀도 이후 서로 다른 수명을 가질 수 있는 구조를 남겨야 한다. https://doi.org/10.1149/1945-7111/ac6d13 ; https://www.sandia.gov/research/publications/details/review-knees-in-lithium-ion-battery-aging-trajectories-2022-06-10/

Klick et al.의 실험에서 RPT/저율 사이클 후 용량 회복이 관측되었고 Li et al.의 검증 자료에도 회복 문제가 등장한다. 모든 실측 방전 용량을 시간에 따라 감소하는 상태변수 하나로 강제할 수 없다. https://doi.org/10.1039/D5EB00218D ; https://doi.org/10.1038/s41467-025-57968-3

제안:

$$
Q_{\rm meas}(n)=Q_{\rm irrev}(n)-Q_{\rm inaccessible}(n;\pi_{\rm measure})+\epsilon_Q.
$$

$Q_{\rm irrev}$는 비가역 열화 후 저율 기준에서의 가용 용량 [Ah], $Q_{\rm inaccessible}$는 특정 부하·온도·휴지·분극 조건에서 일시적으로 접근하지 못한 유효 용량 [Ah], $\epsilon_Q$는 계측 잔차 Ah. 이 분해는 진단 모델이며 물리 상태의 유일성을 의미하지 않는다. 단조 제약은 비가역 잠재 상태에 검증 하에 적용하고 측정값에 무조건 강제하지 않는다.

임계선 첫 교차, 연속 관측 교차, 보간 교차의 EOL 정의는 사전 고정한다. 실제 사용조건에서 초기 지표만으로 knee 시점과 단락을 함께 정확히 예측하는 범용 모델: not found.

## 4. 수명 지표의 분모와 실험 조건이 결론을 뒤집는 경우

### 4.1 상대 용량 수명에서 초기 용량을 희생하는 오류

정의:

$$
N_\rho=\inf\{n:Q(n)/Q_0\le\rho\},\quad N_{\rm abs}=\inf\{n:Q(n)\le Q_{\rm spec}\}.
$$

$Q(n)$, $Q_0$, $Q_{\rm spec}$는 동일 기준시험에서 Ah, $\rho$는 무차원 임계율, $n$은 cycle. 제품 사양으로 사용되는 절대 용량 $Q_{\rm spec}$는 모든 레시피에 동일해야 한다.

**가상 반례(문헌 실측값 아님)**: 선형 감소 $Q(n)=Q_0-bn$, $b$ [Ah/cycle]. A의 $Q_0=1.00$ Ah, $b=0.00020$ Ah/cycle; B의 $Q_0=0.90$ Ah, $b=0.00015$ Ah/cycle. $\rho=0.80$, $Q_{\rm spec}=0.80$ Ah를 두면:

| 지표 | A | B | 우승 |
|---|---:|---:|---|
| 초기 기준 용량 [Ah] | 1.00 | 0.90 | A |
| 상대 80% 도달 [cycle] | 1,000 | 1,200 | B |
| 공통 절대 0.80 Ah 도달 [cycle, 연속 근사] | 1,000 | 약 667 | A |

즉 상대 EOL의 20% 우위가 공통 절대 용량 사양에서는 약 33% 열위로 역전될 수 있다. 초기 손실이 더 큰 화성에서 이후 감소율이 완만했던 실제 사례는 Klick 2026, Cui 2024에 있으나 위 숫자 자체는 그 논문에서 추출한 것이 아니다. https://doi.org/10.1039/D5EB00218D ; https://doi.org/10.1016/j.joule.2024.07.024

동일한 초기 용량·출력 사양을 통과한 모집단의 절대 EOL 및 총 방전 에너지까지 비교한다.

$$
E_{\rm life}=\sum_{n=1}^{N}E_{d,n}\quad[{\rm Wh/cell}],\qquad
N_{\rm EFC}={\sum_n Q_{d,n}\over Q_{\rm common}}\quad[\text{무차원}]
$$

$Q_{\rm common}$은 비교 팔 공통 기준용량 Ah. 일관된 분모가 없는 경우 EFC 비교를 보류. 다른 연구의 70% 및 80% EOL을 직접 비교하지 않는다. 성능 및 수명 시험의 표준 범위: IEC 62660-1 https://webstore.iec.ch/en/publication/28965 .

### 4.2 화성 단축이 전체 공정 리드타임 단축이라는 가정

Stock의 기준 53.3 h와 2.4 h는 그 연구의 화성시간 비교다. 72 h의 조건화만 추가로 동일하게 포함하는 가상 직렬 계산에서 시간비는 53.3/2.4≈22.2배에서 (53.3+72)/(2.4+72)≈1.68배로 떨어진다. 용량·EIS 등 기타 검사 시간은 이 계산에 넣지 않았다. 실제 사이클러 채널이 72 h 동안 점유되는지, 조건화가 병렬인지, 가스 제거 및 물류가 병목인지도 알려져 있지 않다. 이 계산은 연구값을 사용한 장부 경계의 반례이지 실제 공장 처리량 측정이 아니다. https://doi.org/10.1016/j.jpowsour.2024.234858

제안:

$$
h_{\rm good}={\sum_i(t_{{\rm channel},i}+t_{{\rm rework\ channel},i})\over N_{\rm accepted}},\qquad
TH_{\rm good}=N_{\rm accepted}/H_{\rm horizon}.
$$

첫째는 channel-hour/합격 셀, 둘째는 셀/h. 중복 집계되는 재작업 시간은 제거한다. $H_{\rm horizon}$은 공장 비교 시간 h. 휴지·조건화의 설비 점유는 실제 자원별로 별도 장부. 미결 셀과 재작업을 누락하여 빠른 레시피가 유리해지는 경계는 거절한다.

### 4.3 하나의 후속 사용조건에서 얻은 결과를 임의 사용조건으로 옮기지 않는다

Cui 데이터는 화성 조건을 다양화하되 후속 열화 프로토콜을 하나로 유지했다. Weng은 다른 화학계에 화성 두 조건과 열화온도 두 조건을 사용했다. Klick은 25°C 및 45°C 사용 시험에서 화성 온도 차이와 회복을 비교했다. 이로부터 형성 효과의 사용온도·SOC·부하 상호작용을 무시하는 모델을 정당화할 수 없다. https://doi.org/10.1016/j.joule.2024.07.024 ; https://batterycontrolgroup.engin.umich.edu/software-data ; https://doi.org/10.1039/D5EB00218D

관련 외부 수명 예측 연구(화성 데이터는 아님): 2024년 Cell Reports Physical Science, 101891, “Predicting battery lifetime under varying usage conditions from early aging data”는 225개 NMC 셀의 사용 조건 차이를 다루고, 그룹 단위 분리 및 저 DoD 외삽 시험을 실시했다. 15%까지의 초기 수명 데이터로 보고한 in-distribution MAPE 15.1%, OOD 계층 베이지안 결과 MAPE 21.8%는 해당 과업의 수치이며 서로 다른 모델과 시험 집합을 단순 비교해서 보편 오차라고 해석하지 않는다. 또한 수명의 일정 비율을 입력으로 정의하는 실험을 실제 화성 전 예측 시각과 동일하게 취급하지 않는다. https://doi.org/10.1016/j.xcrp.2024.101891 . 이번 조사에서 해당 논문의 전체 저자명은 독립 확인 not found로 두며, 이 논문은 보조 근거로만 사용한다.

## 5. 공개 자료의 실패 표본 및 권리 감사

### 5.1 사용자 seed 직접 확인 결과

| 항목 | 확인 내용 | 반대 관점의 문제와 보류 사항 | URL |
|---|---|---|---|
| Cui et al. 논문 seed | 출판사 검색 색인에서 186셀, 62 레시피, 평균 +50% 확인. DOI·TRI 원본과 일치 | 출판사 직접 열기 403. 한 셀 설계와 한 후속 열화 시험. 완전한 독립 복제 아님 | https://www.sciencedirect.com/science/article/pii/S2542435124003532 ; https://doi.org/10.1016/j.joule.2024.07.024 |
| Battery Data Commons 성능 목록 | 일반 목록 검색 색인에서 bdc_000026, 186 NMC 파우치의 raw formation, interpolated aging, per-cycle summaries 확인 | 필터 페이지 직접 열기 cache miss. BDC의 카탈로그에 있다고 원본 권리가 바뀌지 않음 | https://batterydatacommons.org/find-data/?category=performance ; https://batterydatacommons.org/find-data/ |
| TRI 원본 | 랜딩 직접 읽음. 원시 화성, BEEP 보간 열화 자료 및 사이클 요약. 현행 2025-03-03, 이전 2024-07-31. **CC BY-NC 4.0** 명시 | 보간 행을 원시 센서 샘플로 간주하지 않음. 데이터 상업적 사용 허가 자동 부여 아님. 모든 셀 원시 파일, 헤더, 전력계, 센서 온도 및 안전 분모 전수 검증 not found | https://data.matr.io/8/ ; https://creativecommons.org/licenses/by-nc/4.0/ |
| Sandia RAIICE seed | 검색 색인: Michigan 제공, 2026-09-29 게시, 원자료 2021-09-24 갱신, README 포함 | 페이지 직접 열기 cache miss; 독립된 Sandia 2026년 신규 실험으로 세지 않음. 파일 원문·라이선스 not found | https://www.sandia.gov/raiice/2026/09/29/battery-test-data-fast-formation-study/ |
| Michigan 연구실/원본 | 공식 연구실 페이지 직접 확인: 40셀, 2.36 Ah, NMC111/흑연, 두 화성, 실온/45°C 열화, Maccor 수집 및 Voltaiq CSV 내보내기, 50% 아래까지 시험 설명. DOI와 저자 코드 안내 | 원본 Deep Blue 직접 열기 403, DataCite API 접근 불가. 라이선스 문구·원시 헤더·온도 실제 센서·누락 분모·공장 유틸리티·독립 안전시험 전수 확인 not found. 논문의 70% EOL과 원자료 수집 종료 50%는 별개 | https://batterycontrolgroup.engin.umich.edu/software-data ; https://doi.org/10.7302/pa3f-4w30 ; https://deepblue.lib.umich.edu/data/concern/data_sets/b2773w109 ; https://github.com/wengandrew/fast-formation |

표에 기록된 라이선스는 원자료 배포 페이지의 명시 조건을 기준으로 했다. 논문의 CC 라이선스, 카탈로그의 링크, 코드의 권리, 원자료의 권리를 합쳐 판단하지 않는다. Michigan 원본에 관한 기존 보고서의 not found는 이번 조사에서도 해결하지 못했다. 따라서 TAKT 상용 모델 학습·파생 배포에 사용할 권리를 단정하지 않는다. 자료 재배포 전 원본 저장소의 라이선스/권리자 확인이 필요하다.

### 5.2 186셀 설계가 곧 186셀의 무편향 수명 레이블은 아니다

Rhyu, Schaeffer, Li, Cui, Chueh, Bazant & Braatz (2025), Joule 9, 101884, Methods p.2에서 186셀 중 정상적으로 수명 80%에 도달하고 단락·탭 파손 등의 실험 실패가 없었던 178셀을 분석했다고 명시한다. https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf ; https://doi.org/10.1016/j.joule.2025.101884

제외 규모는 $(186-178)/186=4.30\%$이다(본 보고서 산술). 이 수치를 곧바로 화성 불량률 4.30%로 해석하지 않는다. 제외 원인이 전부 제조/화성 결함인지, 시험 중 고장인지, 검열인지, 특정 조건으로 집중되었는지의 원자료: not found.

전체 투입 모집단과 정상 EOL 표본의 추정 대상은 다음과 같이 다르다.

$$
P(N>n\mid u,S=1)\quad\ne\quad P(N>n,\ S=1\mid u).
$$

$S=1$은 분석 모집단 포함 또는 규정상 정상 평가 가능한 상태, $u$는 화성 레시피, $N$은 수명 cycle. 앞은 정상 평가 표본의 조건부 수명, 뒤는 모든 투입 셀에서 정상이고 해당 수명까지 생존할 결합 확률. 실패 원인이 레시피와 연관되면 제외 편향이 발생할 수 있다. 자료가 불충분하면 동일하다고 놓지 않는다.

예를 들어 성공 사건 $Y=1$을 “정의한 사용 수명을 초과하고 품질·안전 조건 통과”로 정의한다. 예정 모집단 $M$, 관측 성공 $s$, 결과 불명 $m$이면, 모든 불명 표본을 실패/성공으로 각각 놓은 산술적 식별 범위는(제안):

$$
p_{\rm all}\in[s/M,(s+m)/M].
$$

분모는 전체 예정/투입 셀이고 $s,m,M$은 셀 수. 이것은 신뢰구간이 아니라 결측에 따른 최악/최선 경계다. $M$ 자체를 확인하지 못하면 계산하지 않는다. 안전 원자료가 없는데 수명 합격을 안전 합격으로 채워 넣지 않는다. 위 자료의 모집단 선택 및 실패 배제 근거: https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf

### 5.3 독립 검증과 데이터 버전의 함정

- Cui 데이터의 이전/현재 버전을 각각 독립 검증 자료로 세면 중복이다. 원본 TRI가 두 버전을 명시한다. https://data.matr.io/8/
- Rhyu 연구는 Cui의 동일 셀 자료를 재분석한 것이라고 Methods에 명시한다. 새로운 제조사·전극 조성·배치에서 검증된 것이 아니다. https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf
- Sandia 항목은 Michigan의 원자료를 소개하는 카탈로그다. Michigan 공식 페이지와 함께 독립 데이터 2세트로 세지 않는다. https://www.sandia.gov/raiice/2026/09/29/battery-test-data-fast-formation-study/ ; https://batterycontrolgroup.engin.umich.edu/software-data

제안 manifest의 감사 키: origin_doi, dataset_version, file_sha256, cell_id, protocol_id, lot_id, original_or_interpolated, step_time, physical_unit, recorded_at, prediction_cutoff, inclusion_reason, cause_of_failure, EOL_definition, license_url, permission_status. ID 충돌과 데이터 처리 전후 모집단 차이를 검증 결과에 표시한다.

다운로드 파일 및 헤더를 전수 검증하지 않은 상태로 확인된 변수 범위를 넘어선 학습을 완료했다고 기록하지 않는다. 특히 독립 공장 AC계량, 셀 내부 온도, 공간적 Li 석출, lot별 안전 시험, 전체 실패 원인 등은 **not found**.

## 6. 수명 예측의 알려진 실패 및 맹검 설계

### 6.1 독립 신규 근거: 시험 프로토콜 학습과 개별 셀의 수명 예측은 다르다

Alexis Geslin, Bruis van Vlijmen, Xiao Cui, Arjun Bhargava, Patrick A. Asinger, Richard D. Braatz, William C. Chueh (2023), Joule 7, 1956–1965, “Selecting the appropriate features in battery lifetime predictions”는 Severson 데이터 재분석으로 프로토콜 조건을 암호화한 특징과 공통 진단에서 추출한 특징을 비교했다. 이는 화성 연구의 직접 재현은 아니나, 제조 품질 관리용 모델의 평가가 잘못되는 메커니즘을 실증한다. 논문 Table 1의 수치를 아래와 같이 재구성한다. https://doi.org/10.1016/j.joule.2023.07.021 ; https://web.mit.edu/braatzgroup/Geslin_Joule_2023.pdf

| 기준 모델 | 학습 MAPE (%) | 시험 MAPE (%) | 시험 SD (%p) |
|---|---:|---:|---:|
| 평균만 예측하는 dummy | 40.4 | 41.2 | 7.4 |
| 사용 조건만 사용하는 elastic net | 29.6 | 29.7 | 4.4 |
| 사용 조건만 사용하는 random forest | 16.9 | 26.4 | 4.3 |

출처: 위 논문 Table 1, 열 번 train/test 분할의 평균 및 SD. 사용 조건만으로도 열화 측정 없이 dummy보다 낮은 오차를 얻었다. 논문의 Fig. 3에서 충전 데이터의 특징은 초기 한 사이클만으로도 여러 사이클을 사용하는 결과와 유사했다. 반면 동일 프로토콜 반복 셀 평가에서는 일부 조건에서 공통 방전 특징의 모델이 충전 특징 모델과 유사하거나 더 나은 결과를 보였다. 평균 수명 예측이 곧 동일 프로토콜 내 불량 셀을 고르는 능력이 아니다. 이 분석 자체도 모든 제조사에 대한 재현 실패가 아닌, 명시된 자료와 평가 과업에서 관찰된 역전이다.

**해석:** 사용조건을 알고 새 레시피의 평균 수명을 예측하는 과업에는 레시피 정보를 쓰는 것이 적법하다. 그러나 동일 프로토콜 셀 등급 분류 과업에서 레시피 간 변동을 맞춘 성능을 셀 간 변동을 맞춘 성능이라고 말하면 안 된다. 레시피를 일률적으로 입력 금지하는 것도 잘못이다. 두 과업의 점수 및 입력 계약을 분리한다.

그룹 간/그룹 내 분산 분해(확립된 분산 항등식, 여기서는 제안 평가에 적용):

$$
{\rm Var}(N)={\rm Var}(E[N\mid G])+E[{\rm Var}(N\mid G)].
$$

$G$는 프로토콜/lot 그룹, $N$은 cycle. 각 분산 [cycle²]. 동일 레시피에서는 첫 항이 없어지므로 그룹 평균을 맞추는 모델이 개별 차이를 분류하지 못할 수 있다. 원리와 실증 근거: https://doi.org/10.1016/j.joule.2023.07.021

### 6.2 성공 논문 안에 이미 드러난 실패: 평균 9.87%가 숨기는 꼬리

Rhyu et al. (2025), Joule 9, 101884는 프로토콜 단위 외부 5-fold, 내부 검증을 사용하는 유용한 선행 사례다. 그러나 논문 p.7 Fig. 4 및 관련 본문은 아래 제한을 직접 보여 준다. https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf

| 모형 | 실패 또는 제한 |
|---|---|
| 레시피만 쓰는 agnostic 모델 | 셀 간 변동을 분리할 수 없고 일부 긴 수명 조건(빠른/고온 화성)에서 큰 편차 |
| AutoML 모델 | 빠른 화성 두 조건에서 250 cycle 초과 오차; 최장 수명 조건에서 약 350 cycle 오차 |
| 최선의 설계 특징 모델 | 평균 9.87% 오차지만 프로토콜 34에서 약 250 cycle 오차(평균 수명 약 1,000 cycle). 저자들은 Q(V)만 사용한 한계를 가능한 설명으로 제시 |
| 모든 모형 | 자료가 단일 셀 계열/사용시험에 한정되고 정상 EOL 178셀을 사용. 독립 제조 lot·희귀 안전위험의 분포 예측 검증 not found |

약 250/1,000=25%의 프로토콜 수준 오차는 평균 9.87%보다 크다(본 보고서 계산). 실패 조건을 평균으로 지워서는 안 된다. 논문의 불확실성에 관한 설명도 임의로 95% 예측구간 calibration을 검증했다는 주장으로 바꾸지 않는다. 같은 논문이 제시한 약 6%의 셀 간 변동에 기초한 오차 기준도 해당 자료의 결과이지 범용 하한이 아니다.

### 6.3 맹검 실험: 평균, 분포 및 실패율을 분리해 서로를 반증

**제안 실험 계획(미실행)**

A. 먼저 연구자가 모델을 조정하기 전 원자료와 모집단을 동결한다. 파생 데이터 및 단위 오류 감사 후 표본 제외 규칙과 EOL/검열 판정을 봉인한다. 같은 셀의 여러 step/cycle이 학습과 시험에 동시에 나타나지 않게 한다.

B. BDC/TRI의 62 프로토콜을 단위로 개발/최종 test를 분리한다. 최종 hold-out 그룹의 수명, 전체 특징 선정, 스케일링, 결측 대치, hyperparameter, OOD 경계는 개발 쪽에서만 정한다. Rhyu의 nested group split을 참조하되, 이미 발표된 전 데이터 분석의 특징을 그대로 채택해 동일 자료로 완전히 새로운 맹검을 주장하지 않는다. 논문의 성능을 재현하는 실험과 독립 평가를 별도로 기록한다. https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf

C. 프로토콜 hold-out만이 아니라 가능한 경우 제조 lot hold-out, 온도 영역 hold-out, 전류/전환전압 조합의 외곽 hold-out을 둔다. 각 범주의 성공과 실패를 독립 표시한다. lot ID가 없으면 lot 외부 검증은 not found.

D. Sandia/Michigan은 다른 화학계의 외부 stress test로 취급한다. 2종 레시피만으로 다변량 반응면을 학습·검증했다고 말하지 않는다. TRI에서 학습한 모델을 재보정 없이 먼저 시험하고, 별도 재보정 실험은 전이 적합으로 표시한다. 공통 EOL과 표준 진단을 만들 수 없는 경우 결과를 강제로 통합하지 않는다. https://batterycontrolgroup.engin.umich.edu/software-data ; https://data.matr.io/8/

E. 최종 실제 독립 검증은 새로운 제조 lot에서 무작위로 셀을 배정한 기준/후보 화성 레시피와 사전 지정한 동일 사용조건 및 안전 평가를 수행한다. 해당 신규 전향 실험 결과: not found.

| 비교 모델 | 입력 | 기각할 주장 |
|---|---|---|
| B0 | 개발 자료의 전체 평균/중앙값, 또는 개발 자료에서 추정한 공통 분포 | 이것보다 못하면 복잡한 수명 모델의 유용성 부족 |
| B1 | 레시피·화학계·알려진 미래 시험조건만 | B2/B3이 이기지 못하면 초기 진단의 추가 가치 미입증 |
| B2 | 공통 검사에서 얻은 등급 전 관측 | 동일 레시피 내 셀 차이를 구별하는지 |
| B3 | 레시피 + 전기·열·계면 축약 상태 + 관측 | 복잡한 물리 상태가 실제로 새로운 프로토콜 예측을 개선하는지 |
| B4 | 후속 열화 사이클을 사용하는 oracle/비교군 | 성능 상한 비교용; 화성 직후 모델이 아님 |
| B5 | 위험 flag + 독립 안전 시험 결과 | B3의 수명 점수로 안전 시험을 대체하지 않음 |

근거: Geslin의 사용조건-only 기준 모델 https://doi.org/10.1016/j.joule.2023.07.021 ; Rhyu의 프로토콜 hold-out 및 실패 https://doi.org/10.1016/j.joule.2025.101884 ; Stock의 첫 50사이클 모델 https://doi.org/10.1016/j.jpowsour.2024.234858 .

### 6.4 점예측 오차, 분포 점수, 미관측 원인의 분리

제안 정의:

$$
{\rm MAE}={1\over M}\sum_i|\hat N_i-N_i|,\quad
{\rm MAPE}={100\over M}\sum_{i:N_i>0}{|\hat N_i-N_i|\over N_i}.
$$

$M$은 정상 사건이 확인되고 분모가 유효한 평가 셀 수, MAE [cycle], MAPE [%]. 검열 셀을 완료된 EOL로 바꾸거나 임의 삭제한 점수는 전체 평가로 표시하지 않는다. 프로토콜마다 셀 수가 다르면 그룹별 MAE와 그룹 간 macro-average를 보고하며, worst-group MAE와 최대 절대 오차를 함께 보고한다.

셀 차이 설명 능력은 그룹 평균을 제거한 별도 진단으로 검증한다.

$$
r_i=N_i-\bar N_{g(i)},\qquad \hat r_i=\hat N_i-\overline{\hat N}_{g(i)}.
$$

여기서 막대는 시험 그룹 내 평균, $r,\hat r$ [cycle]. 시험 평균은 점수 계산용으로만 사용하며 모델 입력에 전달하지 않는다. residual MAE, 순위 상관, 하위 수명군 식별 성능을 평가한다. 그룹 크기 1에서는 이 평가가 무의미하다. 근거: https://doi.org/10.1016/j.joule.2023.07.021

완전 관측 사건의 예측 누적분포 $F_i(n)$ [무차원]에 대한 CRPS 정의:

$$
{\rm CRPS}_i=\int_0^\infty(F_i(n)-{\bf1}_{n\ge N_i})^2\,dn.
$$

단위 cycle, 작을수록 좋다. 90% 등의 사전 지정 구간의 empirical coverage와 평균 width를 같이 평가한다. 넓은 구간을 무조건 제시해 coverage만 높이는 모델도 거절할 수 있다. 90%는 본 보고서의 설계 예시이며 데이터로 확립된 보편 품질 허용치가 아니다.

검열 및 경쟁위험의 제안:

$$
S(n)=P(N>n),\qquad \ell=\sum_i[d_i\log f(n_i)+(1-d_i)\log S(n_i)].
$$

$f$는 사건 밀도 [cycle⁻¹], $S$ 생존 확률, $d_i$는 용량 EOL 사건이면 1, 종료까지 사건 없음으로 관측된 우측 검열이면 0. 로그 밀도는 사전에 고정한 cycle 단위에서 계산한다. 위 likelihood는 조건부 비정보성 검열 가정 하의 후보이며, 단락·팽창·위험으로 중지된 셀을 독립 검열로 섞지 않는다. 원인 $k$별 위험률 $h_k$ [cycle⁻¹]이 있으면:

$$
S_{\rm all}(n)=\exp[-\int_0^n\sum_k h_k(v)\,dv],\quad
F_k(n)=\int_0^n S_{\rm all}(v)h_k(v)\,dv.
$$

$F_k$는 원인별 누적 사건 확률, $v$는 cycle. 이것은 경쟁위험의 정의이며 지정 데이터의 위험률을 추정했다는 뜻이 아니다. 탭 손상처럼 시험 장비와 연관된 원인과 제품의 실제 결함을 구분한다. 원인 및 분모 미확인 시 위험 예측은 보류. 직접 근거: https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf ; https://doi.org/10.1016/j.joule.2021.09.015

### 6.5 반복 셀 세 개로 극단 분위수와 안전을 인증할 수 없다

TRI 설계는 프로토콜당 세 셀이다. https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf

가상의 독립 동일 확률 이항 사건에서 $m$개의 실제 시험이 모두 무실패이고 $p$가 사건 확률일 때,

$$
P(X=0\mid p)=(1-p)^m,\quad
p_U=1-\alpha^{1/m}.
$$

$p_U$는 단측 $1-\alpha$ 정확 상한(무실패일 때의 이항식 직접 유도). $\alpha=0.05$로 정한 설계 예시에서 $m=3$이면 $p_U\approx63.2\%$, $m=40$이면 약 7.22%. 관측 무실패가 위험 0을 의미하지 않는다. 이 수치들은 실제 데이터의 무실패 또는 위험률을 주장하는 것이 아니다. 특히 안전 시험이 수행되지 않았거나 서로 다른 프로토콜을 합산했거나 lot 상관이 있으면 이 계산을 그대로 적용할 수 없다.

하위 수명 분위수에서도 동일하게 반복 셀의 수와 유효 독립 lot의 수를 구별한다. 프로토콜 수준 bootstrap, lot 블로킹, 계층 모형을 사용하되 실제 데이터가 없는 극단 꼬리는 분포 가정 의존이라는 표시를 붙인다. 해당 공개 데이터에서 모든 프로토콜의 극단 하위 분위수와 희귀 위해 사건이 독립 검증되었다는 근거: not found.

## 7. 동일 품질·안전에서 이점이 사라지면 거절하는 판정 계약

### 7.1 평가 대상은 처음 투입된 셀 전체

**제안**: 기준 A와 후보 B의 제조 시작 모집단 $M_A,M_B$를 각각 고정한다. 합격, 실패, 재작업, 시험중 중지, 결과 불명을 서로 배타적으로 장부에 기록한다. 재작업 후 합격한 셀은 한 번만 합격 분모에 포함한다. 조건부 분석과 전체 투입 분석을 모두 제공한다.

$$
Y_j={A_j\over M_j},\quad p_{{\rm unsafe},j}={U_j\over M_j}
$$

$Y_j$는 합격률, $A_j$ 합격 셀 수, $U_j$는 사전 정의한 위해 사건 관측 셀 수, $M_j$ 투입 셀 수, $j\in\{A,B\}$. 실제 검사 대상 및 결과 불명의 분모가 다른 경우 별도 비율 및 결측 경계를 병기하며 $U_j/M_j$를 모든 셀의 위험 추정으로 오해하지 않는다. 모든 셀이 EOL/안전 결과를 가지고 있지 않다면 안전 합격을 임의 보간하지 않는다.

품질 기준은 제조사의 공통 절대 $Q_{\min}$ [Ah], $E_{\min}$ [Wh], 공통 SOC와 온도에서 $R_{\max}$ [Ω], 가스·팽창 및 누설 기준, 독립 안전 시험 요구조건을 사전에 고정한다. IEC 62660-1/-2/-3은 각각 해당 구동용 셀 성능/신뢰성 및 abuse/안전 범위의 공식 출처이며 유료 전문·제품별 합격 한계값은 not found. 이 보고서의 모델로 표준 적합 인증을 하지 않는다. https://webstore.iec.ch/en/publication/28965 ; https://webstore.iec.ch/en/publication/27387 ; https://webstore.iec.ch/en/publication/65084

### 7.2 비열등성·위험·비용을 계층적으로 판정

동일 안전 필수 조건을 모두 통과해야 비용 비교가 열리는 구조를 제안한다.

$$
{\rm LCB}(\mu_{N,B}-\mu_{N,A})\ge-\delta_N,\quad
{\rm LCB}(q_{p,B}-q_{p,A})\ge-\delta_q,
$$

$$
{\rm LCB}(Y_B-Y_A)\ge-\delta_Y,\qquad
{\rm UCB}(p_{{\rm unsafe},B}-p_{{\rm unsafe},A})\le\delta_U.
$$

$\mu_N$ 평균 수명 [cycle], $q_p$ 하위 $p$ 분위수 [cycle], $\delta_N,\delta_q$ [cycle], $\delta_Y,\delta_U$는 무차원 확률차 마진, LCB/UCB 사전 지정 단측 신뢰한계. $p$ 및 마진, 다중 비교에 대한 판정, 표본 수는 제품과 규격을 기준으로 사전 결정. 실제 수치는 not found.

통과한 후보에만 다음을 비교한다.

$$
C_{\rm good}={C_{\rm grid}+C_{\rm equipment}+C_{\rm labour}+C_{\rm material}+C_{\rm rework}+C_{\rm disposal}+C_{\rm test}\over A_j}.
$$

모든 $C$는 같은 화폐 단위, $A_j$는 합격 셀 수; 결과는 화폐/합격 셀. 실패 셀과 재작업에 쓴 자원, 추가 진단 비용을 제외하지 않는다. 상용 고농도 전해액 같은 설계 변경의 재료비가 바뀌는 경우 이를 순수 레시피 변경과 분리한다. Ober & Manthiram의 전해액 변경, Stock의 추가 시험, Rago의 수명 차이 미관측을 근거로 한 제안이다. https://doi.org/10.1039/D5EB00037H ; https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://doi.org/10.1016/j.jpowsour.2019.04.076

| 반증 사례 | 판정 |
|---|---|
| 상대 80% EOL만 개선, 공통 절대 용량에서 역전 | reject |
| 가스/팽창/단락 관련 독립 안전 기준 미충족 | reject, 수명 보너스로 상쇄 금지 |
| 빠른 화성의 평균 수명 증가, 하위 분위수 비열등성 미입증 | hold, 자료 추가 |
| EOL 미도달 셀 제외 후에만 수명 개선 | reject 또는 censor-aware 재평가 |
| 진단/휴지/재작업 제외 후에만 총 비용 개선 | reject, 동일 경계 재계산 |
| 동일 레시피 내 개별 셀 판별이 레시피-only보다 낫지 않음 | 생산 등급 기능 reject; 레시피 평균 예측만 별도 평가 |
| 새로운 화학·로딩·전해액 또는 온도 외곽 조합 | OOD, 안전 승인과 자동 최적화 금지 |

반증의 경험적 근거: https://doi.org/10.1039/D5EB00218D ; https://doi.org/10.1016/j.joule.2021.09.015 ; https://doi.org/10.1039/D5EB00037H ; https://doi.org/10.1016/j.joule.2023.07.021 ; https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf . 위 판정문은 본 보고서의 설계안이다.

## 8. TAKT 공통 엔진의 도입 범위를 반증 우선으로 재설정

기존 프로젝트에는 공정별 어댑터와 물리 시간, 상태 저장/복구 및 결과 검증을 분리하는 공통 엔진이 있다(프로젝트 내부 brief, 외부 검증된 배터리 성과로 인용하지 않음). 추가할 것은 레시피별 성공률을 보기 좋게 그리는 기능이 아니라 모형이 틀릴 때 자동으로 사용범위를 줄이는 계약이다.

| 단계 | 승격할 수 있는 기능 | 실패 시 축소 범위 |
|---|---|---|
| F0 보존 장부 | 실제 I,V,t에서 Ah, Wh 및 종료 이벤트를 일관되게 재현 | 부호·단위·timestamp·계측 경계 해결 전 미채택 |
| F1 초기 상태 | 동일 조건에서 Q0, ICE, 저항, 온도 등을 검증 범위 내 재현 | 계면/전극 상태를 추정치로 표시하고 원인 단정 금지 |
| F2 내부 물리 | 초기 및 후속 손실·전위/SOC·독립 열화 모드 동시에 설명 | sqrt(t) 등의 곡선식만 경험 모형으로 제한 |
| F3 수명 예측 | 동결된 프로토콜 외부 시험에서 baseline보다 개선, worst group과 분포 검정 | 신규 레시피 자동 추천 중단, 내부 탐색에만 사용 |
| F4 외부 전이 | 독립 제조 lot/설계에서 blind 검증 및 동일 품질 | 새 화학계 별도 calibration, 외삽 금지 |
| F5 안전 및 경제 | 공통 품질/안전 통과와 합격 셀당 자원·비용 절감 | 연구 후보 유지 또는 거절, 게임 결과와 실공장 승인 구분 |

구체적 반증 시험을 등록한다(제안). 레시피의 시간만 줄이는 수치 실험, 동일 시간에 전류·전압 구간만 변경하는 실험, 면적 로딩 변경, 전해액 변경, 초기 Q0 통일, 동일 저SOC 진단의 SOC 오차 주입, 고온/저온 외부 시험, 중도 실패 삭제 전후의 점수 차이, 화성 말기 진단을 빼고도 같은 모델 성능이 나오는지의 ablation, 동일 초기 품질에 한정한 수명 비교. 이들의 실패가 나타나면 자동으로 허용창과 신뢰 표기를 낮춘다. 근거: https://doi.org/10.1016/j.jpowsour.2019.04.076 ; https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://doi.org/10.1039/D5EB00037H ; https://doi.org/10.1038/s41467-025-57968-3 ; https://doi.org/10.1016/j.joule.2025.101884

유효한 물리 시간에 대한 결정론적 적분 검증 및 checkpoint 복구와 수명 예측의 실험 검증은 서로 독립이다. RNG seed와 잠재 상태, 모델 버전, 검사 완료/미완료 상태까지 저장하도록 권고하되, 재생 동일성이 외부 물리 정확도를 보장한다는 주장에는 근거가 없다.

## 9. 남은 증거 공백과 조사 한계

| 요청 근거 | 이번 조사 결과 |
|---|---|
| Cui 연구의 같은 화학계·전해액·레시피·후속 시험을 다른 연구실에서 그대로 반복하여 효과가 사라졌다는 직접 재현 논문 | not found. 다른 셀/전해액에서의 반대 효과와 엄격한 재현 실패를 구분함 |
| 여러 화학계·두께·전해액에 공통인 안전 C-rate 및 최대 화성 온도 | not found |
| 화성의 모든 불가역 손실을 SEI와 dead Li, 기타 반응으로 독립 분해한 지정 공개 자료 | not found |
| 단일 초기 지표가 모든 화학계·사용 조건에서 수명 및 안전을 함께 보장한다는 검증 | not found |
| BDC의 외부 원본 파일 전체·헤더·센서 측정 온도·실패 로그 및 checksum 전수 확인 | not found; 다운로드 및 파일 분석 미실행 |
| Sandia 원본 파일의 라이선스와 실제 측정 컬럼의 전수 확인 | not found; 카탈로그 직접 열기 실패, Michigan 원본 403, DataCite 접근 불가 |
| Stock 등의 공개 논문 결과를 넘는 전체 원자료 공개·장기 안전 비열등성 | not found |
| 새 프로토콜/lot에 대해 동일 품질·안전 조건에서 분포 및 생산 경제성을 동시에 검증한 TAKT 실행 | not found; 이번 연구는 실험 설계와 문헌 감사만 수행 |

조사 범위는 비체계적 웹 문헌 조사로 정식 메타분석, 원자료 다운로드/학습, 실험실 재현, 전향 임상적 의미의 맹검 시험 또는 실제 안전 시험을 수행하지 않았다. 출판사 직접 열기 제한(ScienceDirect 403, 일부 RSC/IOP 접근 제한) 시 검색 색인 본문·기관 원문을 이용했고, 이를 전체 전문을 모두 읽었다고 표시하지 않았다. Nature Communications의 Li 연구 본문과 TRI·Michigan 기관 자료는 직접 열었다. Geslin 및 Rhyu의 저자 PDF의 관련 페이지·표를 시각 확인했으며 DOE Rago 발표 자료는 텍스트 확인 및 페이지 이미지 요청을 했으나 이미지 cache miss였다. Rago와 Stock의 상세 원시 데이터 및 모든 온도/표본 조건, 2026 pre-proof의 상세 조건은 확보하지 못했다. 새 수식 및 예시 수치는 문헌 추정 계수가 아니라 반증 계약 또는 명시한 가상 계산이다.

## 10. 최종 권고: 반대 증거가 우리 사례에서 바꾸는 것 ↔ 근거 URL

| 권고 ID | 우리 사례에 바뀌는 결정 | 근거 URL |
|---|---|---|
| X047-C01 | 빠르거나 느릴수록 좋다는 단조 수명함수 삭제; 무효과·열위·역전 프로토콜을 시험에 포함 | https://doi.org/10.1016/j.jpowsour.2019.04.076 ; https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://doi.org/10.1016/j.jpowsour.2018.09.019 |
| X047-C02 | 전극 로딩·전해액·화학계 없는 범용 C-rate 운전창 거절 | https://doi.org/10.1039/D5EB00037H |
| X047-C03 | 관측 ICE/비가역 전하와 보호성 SEI·Li 석출·활성물질 상태 분리 | https://doi.org/10.1149/1945-7111/abff35 ; https://doi.org/10.1038/s41467-025-57968-3 |
| X047-C04 | sqrt(t) 모형의 독립 SOC/전위·온도 반증 요구; 최초 화성에 장기 SEI 모델 그대로 적용 금지 | https://doi.org/10.1002/cssc.201800077 ; https://doi.org/10.1016/j.jpowsour.2023.232651 ; https://doi.org/10.1149/1945-7111/ad8548 |
| X047-C05 | 용량/저항 적합만으로 물리 식별 승인 금지; 저온과 결합 열화·회복 시험 추가 | https://doi.org/10.1038/s41467-025-57968-3 ; https://doi.org/10.1149/1945-7111/ad76da ; https://doi.org/10.1039/D5EB00218D |
| X047-C06 | 상대 수명과 절대 초기 용량·절대 EOL·총 방전량을 공통 분모에서 비교 | https://doi.org/10.1039/D5EB00218D ; https://doi.org/10.1016/j.joule.2024.07.024 ; https://webstore.iec.ch/en/publication/28965 |
| X047-C07 | 저SOC 저항 오차·추가 진단 비용을 반증; 계획 단계와 등급 단계 모델 분리 | https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf ; https://doi.org/10.1016/j.jpowsour.2024.234858 |
| X047-C08 | 자료 버전·라이선스·동일 원본 중복·실패 제외 기록을 선행; 178 정상 EOL만으로 전체 수율/안전 주장 금지 | https://data.matr.io/8/ ; https://creativecommons.org/licenses/by-nc/4.0/ ; https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf ; https://www.sandia.gov/raiice/2026/09/29/battery-test-data-fast-formation-study/ ; https://batterycontrolgroup.engin.umich.edu/software-data |
| X047-C09 | 레시피-only baseline, 그룹 내 residual, 신규 프로토콜 맹검 및 worst-group 오차를 독립 통과해야 함 | https://doi.org/10.1016/j.joule.2023.07.021 ; https://doi.org/10.1016/j.joule.2025.101884 |
| X047-C10 | 희귀 위험·knee·우측 검열·경쟁 실패를 평균 수명에서 분리; 미검사 안전을 unknown으로 | https://doi.org/10.1149/1945-7111/ac6d13 ; https://doi.org/10.1016/j.joule.2021.09.015 ; https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf |
| X047-C11 | 동일 품질·독립 안전 기준을 먼저 통과한 경우에만 합격 셀당 에너지·시간·비용 채택 | https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://doi.org/10.1039/D5EB00037H ; https://webstore.iec.ch/en/publication/28965 ; https://webstore.iec.ch/en/publication/27387 ; https://webstore.iec.ch/en/publication/65084 |
