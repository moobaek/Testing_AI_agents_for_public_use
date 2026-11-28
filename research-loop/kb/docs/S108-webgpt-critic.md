---
id: S108-webgpt-critic
question_id: S108
domain: semiconductor-processes
source: webgpt-critic
title: 원자층 증착의 사이클별 전구체·퍼지 가스 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ALD 행의 공정 모델·실측 연결 한계
---
# S108 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# ALD 사이클당 공장 물질 사용량 모델 — 반대 증거, 무효 결과와 검증 실패 조건

조사일: 2026-11-29. Deep Research 미사용. 기존 일반 조사 research-loop/results/S108/webgpt.md (master, blob 71cf31f87066e6bfaa0010cfea7f16a16bd50ce7)를 GitHub로 읽었다. 기존 보고서의 보존 장부, 공급 적분 및 표면 포화 기본론을 다시 전개하기보다 그 모델이 틀리는 관측과 식별 불가능성을 조사했다. 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S108/webgpt.md .

## 0. 결론 — 무엇을 반증해야 하는가

**ALD의 자기제한성은 공장에서 원료를 일정하게 소비한다는 정리가 아니다.** 공급원의 회복 이력, 기체/벽의 저장량, 기판의 초기 상태, 측정기의 전달함수가 달라지면 동일 명령과 동일 평균 막 성장률에서도 소비량 및 배출량이 달라질 수 있다. 특히 정해진 pulse time에 고정 소비량을 곱하는 모델, 포화 GPC 하나로 원료 이용률과 배기를 결정하는 모델은 검증 후보에서 탈락시켜야 한다. 아래 공급 실험과 성장 실험은 서로 다른 장비·물질이며, 그 계수를 합쳐 하나의 가상 양산 장비에 적용해서는 안 된다.

| 도전할 가설 | 실제 반대 증거 | 판정 |
|---|---|---|
| 동일 밸브 시간·캐리어 유량이면 동일 도즈 | 고체 PDMAT 공급원에서 첫 주입 이후 도즈가 감소 | 관측 반례: https://doi.org/10.1116/6.0000676 |
| 퍼지를 줄여도 포화 성장량은 일정하거나 감소 | 저온 TMA/H₂O에서 짧은 퍼지로 오히려 QCM 증가량 상승 | 관측 반례: https://doi.org/10.1021/cm0304546 |
| 누적 TMA pulse time만으로 성장 결정 | 같은 누적 시간의 분할 주입으로 저온 성장 증가; 250°C 및 다른 산화제에서는 효과 없음 | 관측 및 무효 결과: https://doi.org/10.1016/j.apsusc.2021.151282 |
| 포화 GPC 및 정상 조성이면 이상 반응 없음 | Ga₂O₃에서 겉보기 포화에도 QMS로 잔류 및 탈착 확인 | 조건부 실측, 공개 초록/본문 일부: https://doi.org/10.1016/j.apsusc.2025.165604 |
| QCM 순간 질량은 곧 표면 반응량 | 비반응성 가스에서도 양·음의 겉보기 질량 및 드리프트 | 계측 반례: https://doi.org/10.1021/ac030141u |
| 독립 측정한 sticking coefficient를 어느 모델에도 이식 가능 | 동일 가상 데이터의 역추정 방법에 체계적 편차 | 수치 비교: https://doi.org/10.1039/D1CP04758B |

**권고:** 구매·재고 장부는 직접 측정값 기반의 회계 모델로 우선 사용하되, 레시피 변경의 예측기는 공급 상태 + 기체/흡착 재고 + 기판별 반응 상태를 별도 보존한다. 이들 상태의 계수를 식별할 독립 실험이 없으면 성장/배기 예측에 검증완료 도장을 찍지 않는다.

범위 가정: 시간 분리형 열 ALD의 평탄 웨이퍼, 대표 화학 TMA–H₂O, 공장 원료 관리가 일차 목적. 단, 모델의 보편성에 대한 반례로 고체 PDMAT, DEZ, Ga₂O₃, 배터리 전극 LMO 등도 의도적으로 포함한다. 실제 TAKT 장비의 유량, 배치 장수, 면적, 소재, 레시피와 허용오차는 제공되지 않았다. 해당 가정과 아래 시험 계약은 연구자 제안이며 사용자 승인된 장비 사양이 아니다.

근거 등급: **확립** = 보존과 단위의 정의; **관행** = 계측·실험 절차; **조건부 실측** = 해당 실험에서 관찰된 결과; **무효 결과** = 해당 비교에서 효과가 관찰되지 않은 것(모든 조건의 부재를 증명하지 않음); **미확정** = 기구 해석·전이 가능성 또는 계수 부족; **제안/유도** = 이 보고서의 모델/검증 계약; **not found** = 이번 공개 검색에서 확인하지 못함. 정식 다기관 재현성 연구에서 동일 ALD 공장 측 절대 질량 수지 모델을 반복 검증한 사례: not found. 아래의 반례를 정식 재현 실패 연구로 과장하지 않는다.

## 1. 새 문헌과 반증의 범위

기존 보고서에서 사용하지 않은 연구를 우선했다. 수식 표준과 기존 데이터의 한계 설명에 필요한 경우에만 기존 문헌을 재사용한다.

| 저자, 연도, 학술지 | 성격 및 접근 | URL |
|---|---|---|
| J. E. Maslar, W. A. Kimes, B. A. Sperling, R. K. Kanjolia (2020 online/2021 vol. 39), JVST A | 공급원 독립 실험; 공개 NIST 저자 원고 | https://doi.org/10.1116/6.0000676 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930820 |
| M. D. Groner, F. H. Fabreguette, J. W. Elam, S. M. George (2004), Chemistry of Materials 16, 639–645 | 저온 퍼지 및 질량/두께/밀도 실측; 공개 PDF | https://doi.org/10.1021/cm0304546 ; https://www.forgenano.com/wp-content/uploads/2012/02/2004-Groner-Low-temp-Al2O3-ALD.pdf |
| S.-Y. Ham, Z. Jin, S. Shin, M. Kim, M. Seo, Y.-S. Min (2022), Applied Surface Science 571, 151282 | 분할 펄스와 무효 대조군, QMS; 대학 원문 | https://doi.org/10.1016/j.apsusc.2021.151282 ; https://home.konkuk.ac.kr/~ysmin/papers/Ham_Appl%20Surf%20Sci_2022.pdf |
| V. Vandalon, W. M. M. Kessels (2019), Langmuir 35, 10374–10382 | 시작 표면에 따른 독립 SFG 반응단면, SE | https://doi.org/10.1021/acs.langmuir.9b01600 ; https://research.tue.nl/files/133918546/acs.langmuir.9b01600.pdf |
| M. N. Rocklein, S. M. George (2003), Analytical Chemistry 75, 4975–4982 | QCM 비반응성 가스 대조; 공개 초록, 본문 접근 제한 | https://doi.org/10.1021/ac030141u |
| J. Yim, E. Verkama, J. A. Velasco, K. Arts, R. L. Puurunen (2022), PCCP 24, 8645 | 두 모델 비교/재구현; 공개 HTML 검색 본문, 직접 열기 제한 | https://doi.org/10.1039/D1CP04758B ; https://pubs.rsc.org/en/content/articlehtml/2022/cp/d1cp04758b |
| L. Chen, R. E. Warburton, K.-S. Chen 외 (2018), Chem 4, 2418–2435 | LMO의 초기 반응과 기판 원소 변화; 공개 본문 색인 | https://doi.org/10.1016/j.chempr.2018.08.006 ; https://www.sciencedirect.com/science/article/pii/S2451929418303589 |
| A. R. Choi, J.-H. Lee, D.-H. Lim, K.-W. Park, I.-K. Oh (2026), Applied Surface Science 724, 165604 | 포화 GPC의 거짓 안심; 공개 초록 및 본문 일부, 사전 원고 안내 | https://doi.org/10.1016/j.apsusc.2025.165604 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5583375 |
| A. Rahtu, T. Alaranta, M. Ritala (2001), Langmuir 17, 6506–6509 | 온도별 QCM/QMS; 공개 초록 | https://doi.org/10.1021/la010103a |
| J. D. Wright, S.-I. Nakao, A. N. Johnson, M. R. Moldover (2022 online/2023), Metrologia 60, 015002 | 국가 표준 유량 교정 검토, 권위 자료 | https://doi.org/10.1088/1681-7575/ac8c99 ; https://www.nist.gov/publications/gas-flow-standards-and-their-uncertainty |

## 2. (a) 경계·계측에서 발생하는 실패

### 2.1 공급 명령이 실제 공급량을 나타내지 않는 경우

Maslar 등(2020/2021)은 고체 PDMAT의 공급선에서 NDIR로 부분압을 계측했다. Fig. 3(a,b)와 Fig. 4는 대기 후 동일 조건을 반복했을 때도 절대 공급량과 시간 파형이 변한다는 직접 반례다. 75°C, TV-2(V1), 캐리어 Ar 1.20 standard L/min, 주입 1.2 s, 대기 1.8 s, 첫 주입 전 1 h 대기 조건. 반복 주입의 안정 도즈는 첫 도즈의 34–35%에 도달했다(5–15회). 72–78°C에서 공급원 효율은 처음 0.91–0.92에서 약 0.31로, 68°C에서는 0.79에서 0.28로 변했다. 저자는 68°C 차이의 유의성은 확정하지 않았다. Fig. 4에는 공급선 계측점으로의 추정 전달 지연 약 0.17 s도 나타난다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930820 (§III, Fig. 3–4, Table I); https://doi.org/10.1116/6.0000676 .

여기서 공급원 효율은 웨이퍼 편입률이 아니다. 문헌의 정의를 다음처럼 표현할 수 있다.

$$\eta_{src,j}=\frac{m_{j,\mathrm{meas}}}{m_{j,\mathrm{sat}}},\qquad \eta_{head}(t)=\frac{p_{i,head}(t)}{p_{i,sat}(T)}.$$

$m_{j,\mathrm{meas}},m_{j,\mathrm{sat}}$는 측정 및 포화 공급원 가정하의 주입당 질량 [kg/injection], $p$는 동일 위치 기준 부분압 [Pa]. 두 효율 모두 무차원이나 전자는 펄스 적분, 후자는 시간 순간값. 제품 이용률의 분모와는 다르다. 출처: 같은 NIST 원고 §I/III, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930820 .

**반례 계산(새 유도):** 첫 도즈를 모든 주입에 적용하면 안정 구간에서 실제값 대비 예측 배수는 $1/0.35$~$1/0.34$ = 약 2.86–2.94. 첫 주입을 학습하고 반복 생산을 예측한 경우의 상대 과대오차는 약 186–194%. 이는 해당 PDMAT 조건에서의 계산이지 다른 ALD의 보편적 오차 범위가 아니다.

반대 결과가 성립할 수 있는 경우: 충분히 회복된 단발 펄스, 증기압 및 배관 압력강하가 적절히 모델링된 공급계에서는 포화 공급원 근사가 쓸 만하다. 예를 들어 같은 연구진의 액체 CCTBA bubbler 연구(Maslar 등, 2019, JVST A 37)는 주어진 온도의 일정 headspace 부분압과 압력강하를 고려한 모델이 실측과 잘 맞는 조건을 보고했다. https://doi.org/10.1116/1.5099264 ; https://www.nist.gov/publications/characterization-bubbler-performance-low-volatility-liquid-precursor-delivery . 그러나 이는 PDMAT의 반복 고갈을 부정하거나 TMA로 전이된 검증이 아니다.

### 2.2 측정 계약 — 각 센서가 실제로 어느 경계를 보는가

아래는 계측 실패를 막기 위한 제안이다. 실제 장비의 센서 오차는 측정해야 하며 표준 번호를 기재하는 것만으로 정확해지지 않는다.

| 경계/입력 | 독립 측정 및 필수 기록 | 잘못된 대체값 | 근거 URL |
|---|---|---|---|
| 공장 재고 | 순수 원료병 전후 질량, 보충·교체·반출, 대기 및 배관 저장 | 공급선 명령 합 = 구매량 | https://doi.org/10.1116/6.0000676 ; https://doi.org/10.6028/jres.124.005 |
| 실제 챔버 유입 | 종별 유량/부분압 또는 교정된 PVT 도즈, 위치·기준 상태·시계 | 캐리어 MFC 설정값 = precursor sccm | https://doi.org/10.6028/jres.124.005 ; https://doi.org/10.1116/6.0000676 |
| 퍼지/운반 | 각 가스 채널 실제 적산 유량; 우회·공회전·QCM 후면 퍼지 포함 여부 기록 | purge phase만 계산하고 연속 캐리어·준비 제외 | https://doi.org/10.1021/cm0304546 ; https://doi.org/10.1116/6.0000676 |
| 시간 | 밸브 명령과 실제 개폐, 센서 응답·도달·tail, 공통 타임스탬프 | 명령 종료 시 모든 기체가 즉시 사라짐 | https://doi.org/10.1116/6.0000676 ; https://doi.org/10.1016/j.apsusc.2021.151282 |
| 표면 | 실제 배치 앞/뒷면, edge, 패턴, 벽, 지그, 시작 표면, 두께 map | 모든 반응 면적 = 원형 웨이퍼 투영면적 | https://doi.org/10.1039/D1CP04758B ; https://doi.org/10.1021/acs.langmuir.9b01600 |
| 성장 | QCM blank + 독립 SE/AFM/XRR/원소 분석 | QCM의 순간 변화 = 제품 질량 | https://doi.org/10.1021/ac030141u ; https://doi.org/10.1021/cm0304546 |
| 챔버 배기 | 종별 교정 농도, 총 몰유량, 배관·샘플링 위치, 지연과 교차 감도 | QMS m/z 하나의 면적 = 해당 종 배기 질량 | https://doi.org/10.1016/j.apsusc.2021.151282 ; https://doi.org/10.1016/j.chempr.2018.08.006 |

실제 구매량, 챔버 유입, 제품 편입, 트랩/저감 이후 방출은 다른 제어체적이다. 장비에서 어떤 유로가 bypass인지 확인하지 못하면 알 수 없는 흐름으로 분류한다. QCM 후면 퍼지는 센서 자체 증착 방지 용도일 수도 있다(Groner §2, https://doi.org/10.1021/cm0304546). 제품당 사용량은 양품 장수 기준과 총 투입 장수 기준을 따로 기록한다. 배치 하나의 공용 퍼지를 웨이퍼 장수만큼 중복 곱하지 않는다.

공정 로그의 sccm은 기준 온도/압력 및 화학종 정의가 필요하다. NIST 유량 교정 검토: Wright 등(2022/2023), https://doi.org/10.1088/1681-7575/ac8c99 ; https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards . 정적 정확도 시험 SEMI E56, 동특성 시험 SEMI E17은 기존 조사와 동일한 계측 기준으로 사용하되 ALD 펄스 전체의 정확도를 자동 보증하지 않는다. https://store-us.semi.org/products/e05600-semi-e56-test-method-for-determining-accuracy-linearity-repeatability-short-term-reproducibility-hysteresis-and-deadband-of-thermal-mass-flow-controllers ; https://store-us.semi.org/products/e01700-semi-e17-guide-for-mass-flow-controller-transient-characteristics-tests . 공개 전문: not found. 실제 장비 펄스 동특성 교정표: not found.

## 3. (b) 축약식의 식별 불가능성 및 수정 조건

아래 수식은 원소 보존/기체 상태식의 유도와 반례를 표현하는 본 보고서의 축약 제안이다. 문헌의 고유한 검증 모델과 동일하지 않다.

### 3.1 공급 적분: 명령을 적분하는 것과 실측을 적분하는 것은 다르다

$$n_{i,c}^{in}=\frac{P_s}{Z_sRT_s}\frac{10^{-6}}{60}\int_{t_c}^{t_{c+1}}q_{i,s}(t)\,dt,\quad m_{i,c}^{in}=M_i n_{i,c}^{in}.$$

$i$ 화학종, $c$ 사이클, $q_{i,s}$ 실제 종별 표준 cm³/min, $P_s$ Pa, $T_s$ K, $Z_s$ 압축성 계수, $R$ J/(mol·K), $M_i$ kg/mol, $t$ s. 결과 $n$ mol/batch-cycle, $m$ kg/batch-cycle. 근거: 기체 유량 교정 및 상태식 https://doi.org/10.1088/1681-7575/ac8c99 ; https://doi.org/10.6028/jres.124.005 .

혼합 총유량을 측정했다면 $q_i=y_i q_{tot}$, $y_i$ 몰분율(무차원). 캐리어와 여러 기화 성분이 있는 정상 혼합 유동에서는 $q_i=q_{carrier}p_i/(P-\sum_j p_j)$ ($j$는 비캐리어 종). 단일 precursor만 가정하면 분해 산물 등의 존재를 누락할 수 있다. 시간 지연 및 저장량이 유의하면 각 계량점에 대해 순간 정상 혼합 근사 자체를 시험해야 한다. NIST의 PDMAT/DMA 동시 계측 근거: https://doi.org/10.1116/6.0000676 . TMA 회합이 존재할 때 분자 몰과 Al 단량체 등가 몰을 구별한다. https://doi.org/10.1016/j.apsusc.2021.151282 .

**공급원 상태의 최소 후보(제안):** $z\in[0,1]$를 유효 headspace 포화도, $v(t)\in\{0,1\}$를 공급원 통과 명령으로 놓는다.

$$\dot z=k_{rec}(1-z)-v(t)k_{draw}z,\qquad \dot n_i^{in}=\dot n_{i,sat}(T,P,q_{carrier})v(t)z.$$

$k_{rec},k_{draw}$ [s⁻¹], $\dot n$ [mol/s], $z$ 무차원. 일정 구간 $\Delta t$에는 $z_{k+1}=z_*+(z_k-z_*)\exp[-(k_{rec}+vk_{draw})\Delta t]$, $z_*=k_{rec}/(k_{rec}+vk_{draw})$. 계수 합 0이면 $z$ 그대로. 펄스의 $\int z\,dt$를 적분해 도즈를 계산한다. 이 상태식은 PDMAT의 회복/고갈 실험에서 동기를 얻은 현상론이며 독립 식별되지 않은 $k$를 문헌 효율에 맞춰 고정하지 않는다. 포화도는 질량 그 자체가 아니므로 실제 병/기상 저장량 및 분해 반응의 물질 수지는 별도로 유지한다. 근거 https://doi.org/10.1116/6.0000676 . 범용 $k_{rec},k_{draw}$: not found.

### 3.2 편입률과 성장률의 비식별성

$$m_{prod,c}=\int_{A_{prod}}\rho(\mathbf x,c)g(\mathbf x,c)\,dA,\qquad E_{e,prod}=\int_{A_{prod}}\frac{w_e(\mathbf x,c)\rho(\mathbf x,c)g(\mathbf x,c)}{M_e}dA.$$

$\rho$ kg/m³, $g$ m/cycle, $A$ m², $w_e$ 원소 질량분율, $M_e$ kg/mol-atoms. $m$ kg/batch-cycle, $E$ mol-atoms/batch-cycle. 평탄 원형의 앞면만 고려하면 $A_{prod}=\sum_w\pi(D_w/2-e_w)^2$ ($D,e$ m). patterned area는 별도 공간 구획이다. 밀도/두께의 별도 측정 필요성: https://doi.org/10.1021/cm0304546 ; 공간적 반응 차이: https://doi.org/10.1039/D1CP04758B .

**수학적 반례(유도):** $g$를 알고 있어도 $\rho$와 조성을 모르며, 설령 $E_{Al,prod}=1$ mol-atoms (설명용 가상 단위)까지 측정했다 해도 $E_{Al,in}=2$ 또는 $10$인 두 경우 모두 나머지 원소 재고를 각각 1 또는 9로 배정하면 동일 성장량이 가능하다. 이용률은 각각 0.5와 0.1. 따라서 GPC만으로 도즈를 추정하는 역문제에 고유해가 없다. 포화 구간에서 $g=f(D)$, $D$ [mol/m²]이면 $f'(D)\simeq0$이므로 도즈에 관한 정보가 약해진다. 가우스 오차 $\sigma_g^2$ 및 국소 선형화에서 단일 관측의 Fisher 정보 $I_D=[f'(D)]^2/\sigma_g^2$; $\sigma_g$는 GPC의 표준편차, $I_D$ 단위는 $(mol/m²)^{-2}$. 이는 식별성의 수학적 설명이지 문헌에서 얻은 ALD 계수는 아니다. 포화 관측 및 그 한계의 실험 동기: https://doi.org/10.1016/j.apsusc.2025.165604 .

반대로 직접 실측 도즈와 실측 막 질량으로 정의한 회계적 이용률 $\eta_{Al}=E_{Al,prod}/E_{Al,in}$은 해당 경계/런의 성능 지표로 유효하다. 이를 미래의 도즈나 성장 예측 계수로 간주할 수 있는지는 별도 holdout에서 시험한다. 공급원 효율과 제품 이용률은 서로 다른 지표다.

### 3.3 배기량 역산과 배기 종 판별의 실패

원소별 유입 $E_e^{in}=\sum_i a_{ei}n_i^{in}$, 출구 $E_e^{out}=\sum_i a_{ei}n_i^{out}$ ($a_{ei}$ 화학종 분자당 해당 원자 수). 원소 e의 장부:

$$E_e^{in}-E_e^{out}-\Delta E_e^{film}-\Delta E_e^{substrate}-\Delta E_e^{wall}-\Delta E_e^{stored}-E_e^{other}=r_e.$$

모든 항 [mol-atoms/cycle]. 이상적으로 $r_e=0$. stored는 기체/가역 흡착/응축 재고; wall과 film에는 이미 포함된 양을 중복하지 않는다. substrate는 초기 기판 내 편입/방출 및 산화·환원 변화에 따른 별도 재고다. LMO의 경우 초기 반응에서 Al 도핑 및 Mn 환원, 별도 탄화수소 부산물이 나타난 실험: https://doi.org/10.1016/j.chempr.2018.08.006 . 이는 Si에서도 동일 기구가 발생한다는 주장이 아니라 모든 소재를 제품막 하나로 표현하는 모델의 반례다.

$$n_{i,c}^{out}=\int_{t_c}^{t_{c+1}} y_i^{out}(t)\dot n_{tot}^{out}(t)\,dt,\qquad m_{i,c}^{out}=M_i n_{i,c}^{out}.$$

$y_i$ 몰분율, $\dot n_{tot}$ mol/s; 적분 결과 mol/cycle 또는 kg/cycle. 산소·수소 공급 및 부산물까지 포함하지 않은 '전구체 공급−전체 막 질량'은 전구체 배기량이 아니다. 원소 차원에서만 손실을 한정할 수 있다.

예를 들어 $E^{in}-\Delta E^{prod}=L$이고 벽과 배기를 따로 측정하지 않았다면, 잔류·기판·기타가 0이고 순축적·배기가 비음수라는 강한 가정하에서도 $E^{out}\in[0,L]$. 잔류가 방출되는 경우 이 상한도 해당 사이클에서 깨진다. 완전한 절대 원소 수지 자료가 없으면 unknown 또는 가정이 명시된 구간으로 출력한다. 단순 잔차를 실측 배기로 표시한 후 동일 수지로 정확도를 검증하는 것은 순환 논증이다.

QMS 측정 모델(제안):

$$I_\ell(t)=b_\ell(t)+\sum_i K_{\ell i}[h_{\ell i}*p_i](t)+\epsilon_\ell(t).$$

$I_\ell$ 질량 대 전하 채널 $\ell$의 전류 [A] 또는 기기 표시 단위, $b$ background, $p_i$ 부분압 [Pa], $K$ 감도/fragmentation 행렬 [A/Pa], $h$ 정규화 응답 커널 [s⁻¹], $*$ 시간 convolution, $\epsilon$ 잡음. 채널이 겹치거나 감도 행렬 열이 선형 종속이면 농도 역추정이 비고유적이다. QMS 부분압만으로 공장 전체 배기 몰유량도 구할 수 없다. Ham 등의 N₂/fragment 간섭 회피 및 Table 1은 이 관측식의 실험적 동기다. https://doi.org/10.1016/j.apsusc.2021.151282 .

### 3.4 단일 체류시간·단일 Langmuir 가설을 반증하는 조건

기체 퍼지 $n_g(t)=n_g(0)e^{-t/\tau_g}$는 완전혼합·무유입·무반응·상수 유효 펌핑이라는 가정의 해다. 벽 저장과 재방출이 있으면 잔류 tail이 한 지수로 설명되지 않을 수 있다. 저온 잔류 물/분할 도즈 반례: https://doi.org/10.1021/cm0304546 ; https://doi.org/10.1016/j.apsusc.2021.151282 .

제안: 각 추적 원소 또는 비반응 species에 대해 다음 최소 2재고 계를 독립 blank 실험으로 평가한다.

$$\dot n_g=u-\lambda n_g-k_a n_g+k_d n_w-r_{prod}+b_{rxn},\qquad \dot n_w=k_a n_g-k_d n_w.$$

$n_g,n_w$ [mol 또는 mol-atoms, 같은 기준], $u,r_{prod},b_{rxn}$ [mol/s 또는 mol-atoms/s], $\lambda,k_a,k_d$ [s⁻¹]. $\lambda n_g$ 출구. 원소 기준에서는 $b_{rxn}$은 다른 추적 구획과의 보존적 교환이어야 한다. wall의 비가역 편입은 별도 구획을 더한다. 비반응 blank에서 $\dot n_g+\dot n_w=u-\lambda n_g$, 수지 자체가 맞는지 먼저 검사한다. 동등한 잔류 tail을 얻는 여러 $k$가 존재하면 독립 wall/line 계측 없이는 고유 계수로 채택하지 않는다. 문헌에서 우리 장비에 이식할 $k_a,k_d$의 수치 범위: not found.

표면 반응의 기본 후보 $\dot\theta=k_\theta p(1-\theta)$에서 $\theta$는 무차원 피복률, $p$ Pa, $k_\theta$ Pa⁻¹s⁻¹. 이 단일 상태는 잔류 메틸, 기판별 초기 반응, 응축/가역 흡착, 가스 간 중첩 등의 현상을 보장하지 않는다. 고정 온도에서 공급 이력과 표면 초기 상태가 동일하고 각 반응이 독립적인 포화 접근을 보이는 경우에만 시험적으로 사용한다. 관측 기반 반례: https://doi.org/10.1021/acs.langmuir.9b01600 ; https://doi.org/10.1016/j.apsusc.2021.151282 . 기판 상태와 벽 컨디셔닝, 공급원 이력은 save/restore에 포함할 후보 상태다.

## 4. (c) 실패를 확인한 측정 조건과 수치

### 4.1 저온 퍼지: 짧을수록 효율적이라는 결론이 뒤집힌다

Groner 등(2004) Fig. 5에서는 58°C에서 짧은 퍼지에 따른 추가 성장 성분을 CVD 혼입으로 해석한다. Table 1의 장비별 조건 중 대표점은 다음과 같다(표 전체 재현 대신 반증에 필요한 점만 선정).

| 온도 °C | TMA/퍼지/H₂O/퍼지 s | QCM 순질량 ng/cm²/cycle |
|---:|---|---:|
| 177 | 1/5/1/5 | 38 |
| 125 | 1/5/2/10 | 39 |
| 58 | 1/10/2/30 | 30 |
| 33 | 1/20/2/180 | 28 |

출처: https://doi.org/10.1021/cm0304546 ; 공개 PDF p.642 Table 1 및 Fig. 5 https://www.forgenano.com/wp-content/uploads/2012/02/2004-Groner-Low-temp-Al2O3-ALD.pdf . 표의 33°C 수치는 28이며 같은 페이지 본문은 30이라고 서술하는 불일치가 있다. 표와 스크린샷을 확인했으며 임의 평균·보정하지 않았다. 원시 QCM 로그로 해소: not found.

유도: 동일한 실제 N₂ 유량이 퍼지 두 구간에서 유지된다고 가정하면 33°C/177°C의 퍼지 소비량 비는 $(20+180)/(5+5)=20$. 전체 사이클 시간비는 203/12 ≈16.9. 이는 위 시간에서 얻은 조건부 산술이지 실제 순수 N₂ 소비량 실측이 아니다. 저온 가능성을 인정하면서도 짧은 사이클·원료 경제성까지 동등하다고 결론 내리면 안 된다.

### 4.2 동일 누적 펄스 시간은 충분통계량이 아니다 — 실제 무효 대조 포함

Ham 등(2022) Fig. 1–4는 TMA 펄스 누적 시간을 1.2 s로 유지하고 주입을 분할한다. 일반 레시피는 TMA 1.2 s, 퍼지 10 s, 물 1.2 s, 퍼지 10 s. 분할 1회이면 TMA 0.6 s + 퍼지 10 s를 두 번 수행한 후 동일 물 펄스를 수행한다. 80°C 정상 100회 막 두께 112 Å (±3.3, 웨이퍼 내 공간 표준편차)에서 분할 시 증가한다. 분할 효과는 150°C에서도 관찰되나 250°C에서는 나타나지 않았다. 150°C DEZ/H₂O 및 TMA/O₃ 비교도 분할 효과가 없었다. 물 펄스까지 분할하여 누적 물 퍼지를 늘려도 추가 두께 증가가 나타나지 않았다. https://home.konkuk.ac.kr/~ysmin/papers/Ham_Appl%20Surf%20Sci_2022.pdf (§2–3, Fig. 1–4); https://doi.org/10.1016/j.apsusc.2021.151282 .

이는 단순 '물 퍼지 부족' 하나로 모든 반례를 설명하기 어렵다는 대조군 근거다. 저자는 잔류 물과 TMA 회합의 공동 기구를 제안했지만 정확한 기구는 미해결이라고 명시한다. QMS fragment 관측은 가설을 지지하며 기구 전체가 유일하게 증명된 것은 아니다. 누적 명령 시간이 같아도 절대 도즈가 같다고 측정된 것은 아니다. 따라서 이 실험은 명령 기반 축약 모델을 반증하지만 절대 도즈가 동일한 모든 성장 모델을 반증한다고 확대 해석하지 않는다.

조건부 반대 결론: 해당 250°C 및 대조 화학에서는 펄스 분할에 민감하지 않은 단순 모델이 후보로 남는다. 다른 온도·배관·surface에서의 재현 범위, 분할별 절대 공급량, 반복 런 confidence interval: not found.

### 4.3 기판 시작 상태와 반응 계수 이식의 실패

Vandalon & Kessels(2019), Langmuir, BB-SFG/SE. 초기 TMA 반응단면은 SiO₂에서 $(2.0\pm0.2)\times10^{-18}$ cm², 정상 성장에서는 $(6.5\pm0.6)\times10^{-18}$ cm²; H/Si(111) 최초 반응에서 $(3.1\pm0.3)\times10^{-18}$ cm². 물 반응단면은 $(4.0\pm0.4)\times10^{-20}$ cm². H/Si(111) BB-SFG는 80°C, 다른 실험은 100°C; Fig. 2의 SE 초기 성장 비교는 100°C. https://doi.org/10.1021/acs.langmuir.9b01600 ; https://research.tue.nl/files/133918546/acs.langmuir.9b01600.pdf .

기체 충돌 fluence $\Phi$ [molecules/cm²]에 대해 단일 사이트 근사에서는 미반응 비율 $\exp(-\sigma\Phi)$ ($\sigma$ cm²/molecule의 반응단면, $\sigma\Phi$ 무차원으로 해석). 초기 SiO₂의 반응단면은 작지만 첫 cycle uptake가 오히려 높을 수 있다. 가용 사이트와 잔류 메틸의 초기값 차이가 존재하기 때문이다. 따라서 $\sigma$ 감소율을 막 GPC 감소율로 직접 대체하지 않는다. H/Si에서는 초기 약 20회 GPC가 낮았다. SiO₂의 주된 초기 차이는 첫 TMA 반 사이클에 국한되었다. 이 실험은 초기 상태 모델의 근거이지 공장 배기 효율 측정이 아니다.

또 다른 반례: Yim 등(2022)은 미세채널 diffusion-reaction 모델을 재구현하고 입력 sticking coefficient를 다른 slope method로 역추정했을 때 체계적으로 다소 높은 값을 얻었다. 자유분자 영역의 기울기 관계를 적용하더라도 근사 부분압의 adsorption front 형상이 달라지는 것이 가능한 원인이다. Fig. 7의 비교는 계산 실험이며 독립 실측의 재현 실패로 과장하지 않는다. https://doi.org/10.1039/D1CP04758B ; https://pubs.rsc.org/en/content/articlehtml/2022/cp/d1cp04758b . 범용 보정 배수: not found. 실제 구조에서는 압력·확산 영역·형상·역추정 모델 버전을 coefficient 메타데이터에 함께 고정한다.

### 4.4 다른 재료에서는 정상 GPC도 실패 신호를 가린다

Choi 등(2026), Applied Surface Science 724, 165604. Ga₂O₃의 TMGa/O₃ 공정에서 210°C, Fig. 1a의 TMGa pulse 3 s부터 GPC 1.6 Å/cycle 수준의 포화가 나타났음에도, QMS 관측에서 잔류 산화제와 Ga 계열 탈착이 확인되었다고 보고한다. 겉보기 조성과 GPC가 정상인 조건만으로 자기제한 반응을 확증하기 어렵다는 반례다. QMS 기반 레시피 수정 후 막 밀도와 표면 상태 개선을 보고했지만 TMA 공정에 해당 계수를 전이하지 않는다. 공개 초록/본문 일부만 확인했고 전체 데이터의 수치 및 배기 교정은 not found. https://doi.org/10.1016/j.apsusc.2025.165604 ; https://www.sciencedirect.com/science/article/abs/pii/S0169433225033215 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5583375 .

Chen 등(2018), Chem 4는 TMA–물이라는 동일 대표 화학을 LMO 전극에 적용할 때도 초기 표면 반응이 달라진다는 사례다. 초기 QMS에서 메탄 외 에탄 신호가 관찰됐고 성장 초기 QCM도 억제 양상을 보였다. 제품에 Al이 들어갔다고 모두 별개의 Al₂O₃ 막이 생긴 것은 아니다. Fig. 1 및 Fig. 3, Experimental Procedures. https://doi.org/10.1016/j.chempr.2018.08.006 . 이는 비반도체 프로파일에 관한 반례이며 평탄 Si 웨이퍼의 수치 근거가 아니다.

### 4.5 밀도·조성의 차이 및 계측 artifact

Groner 등은 XRR로 177°C에서 3.06 g/cm³, 33°C에서 2.46 g/cm³를 얻었고, 별도로 이전 연구의 3.5 g/cm³ 추정이 결정질 광학상수 가정에 민감하다고 논의했다(Fig. 8–9, Discussion). https://doi.org/10.1021/cm0304546 ; https://www.forgenano.com/wp-content/uploads/2012/02/2004-Groner-Low-temp-Al2O3-ALD.pdf . 같은 두께에서 3.06을 2.46 대신 쓰면 질량 추정이 $(3.06/2.46-1)\times100\%\approx24.4\%$ 높아진다(유도). 실제 원소 질량은 H 함량 등을 포함해 따로 측정해야 한다.

같은 논문에서 SE가 Al₂O₃/SiO₂ 층을 구별하기 어려워 계면 산화막 보정을 시행했다. 프로필로미터/AFM 두께는 SE와 ±10% 이내 일치했으나, 이는 인증된 각 기기 확장불확도와 같지 않다. RBS/FReS 원소분석 오차 추정 <5%도 QCM 정확도나 공급량 정확도에 전이할 수 없다. https://doi.org/10.1021/cm0304546 .

Rocklein & George(2003), Analytical Chemistry, 비반응 가스 pulse 실험 170°C: 센서 및 가스 온도 차로 QCM의 즉각적인 양/음 겉보기 변화와 후속 drift가 관찰되었다. 실제 반응 없이도 신호가 생긴다는 null control이다. https://doi.org/10.1021/ac030141u . 관측식을 제안한다.

$$\Delta m_A^{obs}(t)=\Delta m_A^{true}(t)+b_T(t)+b_P(t)+b_{stress}(t)+\epsilon(t).$$

모든 항 kg/m² 또는 ng/cm²의 동일 단위. $b_T,b_P,b_{stress}$는 온도/압력/응력의 겉보기 질량 항. 빈 반응기 및 비반응성 펄스를 이용하여 배경을 분리하고 실제 제품막과 교차 확인한다. 해당 장비의 artifact 크기 분포 및 raw figure: not found(공개 초록에 한정). QCM 단독 표면반응량 합격 금지.

### 4.6 온도 창과 계수의 비전이성 요약

| 값 및 관측 조건 | 직접 측정/계산/한계 | 출처 URL |
|---|---|---|
| PDMAT 연구 창: 공급원 68–78°C, headspace 2–7.5 kPa(목표 조건), carrier 0.7–1.4 std L/min, 주입 ≤4 s | 공급선 시험, 반복 공급효율 변화. Table I의 개별 압력 계량점과 headspace를 구별. 다른 물질/챔버 아님 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930820 |
| PDMAT idle/purge 4–16 s 비교에서 약한~중간 영향; 68→78°C에서 동일 idle의 DMA량 2배 초과 | 해당 공급원 분해 산물 관측. 보편 분해율 아님 | https://doi.org/10.1116/6.0000676 |
| Groner 저온 33–177°C, 28–39 ng/cm²/cycle (Table 1) | QCM, 온도마다 recipe 변경. 같은 고정 레시피의 온도 스윕이 아님 | https://doi.org/10.1021/cm0304546 |
| 초기 TMA 단면 SiO₂와 정상 상태에서 약 3배 차이 | SFG 모델로 추출; 장비/표면/온도 조건 필수 | https://doi.org/10.1021/acs.langmuir.9b01600 |
| Rahtu, Alaranta, Ritala(2001), QCM 150–350°C, QMS 150–400°C, 최대 성장 250°C | 공개 초록. Groner 등의 최대점과 다르지만 레시피/장비/온도 범위가 다르므로 직접 모순으로 단정 못 함 | https://doi.org/10.1021/la010103a |
| 실제 웨이퍼 장비의 범용 $\tau,k_{rec},k_{draw},k_a,k_d$, 벽 면적 용량, 배기 감도 행렬 | not found | — |
| 포화성 보증 기준: 모든 ALD의 단일 온도 상하한 및 최소 퍼지 시간 | not found | — |

**제안:** process profile의 operating window는 단순 온도 범위가 아닌 (화학종/시작 표면, T/P, valve history, 공급원 상태, 유량, 기체 체류, wafer loading, wall history, geometry)의 조합으로 정의한다. 실측 범위를 벗어나면 extrapolated 또는 OOD. 다른 논문의 성장값 평균으로 창을 넓히지 않는다.

## 5. (d) 공개 입력/출구 trace와 성장량의 검증 가능성 감사

같은 논문에 자료가 함께 실려 있다는 사실, 동일 실험 조건이라는 사실, 동일 배치의 동시 시계열이라는 사실은 서로 다른 증거 수준이다. 이 차이를 표의 핵심으로 둔다.

| 신규 후보 | 원 자료 위치 및 독립 관측 | 계측 불확도/누락 | 판정 |
|---|---|---|---|
| Maslar 등(2020/2021), PDMAT | Table I p.10, Fig. 3 p.35 주입당 mg와 효율, Fig. 4 p.36 부분압 Pa 대 시간 s (공개 원고 페이지); NDIR | thermocouple 추정 ±2.2°C at 250°C, k=2, 제조사 사양; 운전점 75°C에서 동일 정확도라고 간주 금지. 개별 도즈의 완전한 교정 공분산 및 CSV not found | 공급 모듈 반증에는 적합. 성장 자료 없음 |
| Groner 등(2004) | p.641 Fig. 2–3 QCM 성장 및 밸브 구간, Fig. 4 노출, p.642 Fig. 5/Table 1 퍼지/MPC, Fig. 6 SE, Fig. 8–9 밀도 | RBS/FReS 오차 추정 <5%, AFM/profilometry–SE 비교 ±10%; QCM 절대 표준불확도, N₂/TMA/물 절대 유량·배기 trace와 CSV not found | timing-성장 비교, 실제 유량 검증은 불가 |
| Ham 등(2022) | Fig. 1–4 두께/분할, Fig. 5 m/z snapshot 1 s 및 purge 시작 후 1/80/200/360 s, Table 1 상대 fragment abundance | SE error bar 6-inch wafer 내 표준편차. QMS dwell 30 ms, 70 eV, 150 µm orifice; dwell은 농도 정확도가 아님. 절대 감도·총 출구유량·불확도 not found | 성장과 QMS가 다른 레시피. 절대 수지용 동시 쌍 아님 |
| Vandalon & Kessels(2019) | Fig. 2 SE 초기 성장, 이후 표면 SFG 및 반응단면, 공개 저자 원문 | 보고된 반응단면 ±값은 해당 추출값, 원소 유량의 오차 아님. 절대 입출구 trace/CSV not found | 기판 반응 모듈만 |
| Chen 등(2018) | Fig. 1(A) 첫 10 cycle QMS, Fig. 3(A–C) QCM/MPC 초기 성장; SI Fig. S7 다른 센서 반복 결과 | QMS는 분말, QCM은 sputtered LMO 센서. 독립 질량/유량 calibration과 공분산, 동일 샘플 동시 절대 수지 not found | 표면별 기구 반증; 다른 물리 표본을 한 쌍으로 결합 금지 |
| Choi 등(2026) | 공개 본문 일부 Fig. 1a 성장 포화, 초록/결론 QMS 불안정 | QMS raw figure 번호 및 full calibration, CSV not found (본문 접근 제한) | 겉보기 포화 실패 근거, 정량 benchmark 불가 |
| Rocklein & George(2003) | 공개 초록의 비반응성 pulse control 및 실제 ALD 사례 | 수치 raw 표/figure 접근 not found | 센서 모델의 null test 동기 |

각 행의 직접 URL:
- PDMAT: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930820 ; https://doi.org/10.1116/6.0000676 .
- Groner: https://www.forgenano.com/wp-content/uploads/2012/02/2004-Groner-Low-temp-Al2O3-ALD.pdf ; https://doi.org/10.1021/cm0304546 .
- Ham: https://home.konkuk.ac.kr/~ysmin/papers/Ham_Appl%20Surf%20Sci_2022.pdf ; https://doi.org/10.1016/j.apsusc.2021.151282 .
- Vandalon: https://research.tue.nl/files/133918546/acs.langmuir.9b01600.pdf ; https://doi.org/10.1021/acs.langmuir.9b01600 .
- Chen: https://doi.org/10.1016/j.chempr.2018.08.006 .
- Choi: https://doi.org/10.1016/j.apsusc.2025.165604 .
- Rocklein: https://doi.org/10.1021/ac030141u .

### 5.1 Ham 자료의 중요한 함정: 일반 제조와 분석 레시피가 다르다

성장 비교는 1.2 s pulse 및 10 s purge를 기준으로 한다. 반면 QMS 분석은 TMA 40 s – Ar 400 s – H₂O 40 s – Ar 560 s로 구성한다. N₂ 대신 Ar을 사용한 것은 m/z 28 신호 겹침을 피하기 위해서다. 따라서 Fig. 5의 분압 신호를 Fig. 1–4의 100회 일반 생산 pulse에 그대로 적분하여 원료 소비량/웨이퍼를 추산해서는 안 된다. Table 1은 상대 fragment abundance이지 질량분율이 아니다. https://home.konkuk.ac.kr/~ysmin/papers/Ham_Appl%20Surf%20Sci_2022.pdf (§2, Fig. 5, Table 1).

### 5.2 Chen 자료의 함정: 벽 background와 센서 표본이 다르다

LMO QMS 실험은 면적 약 1 m²의 반응기 내벽과 분말 신호의 합을 구별하기 위해 빈 반응기 background를 빼고, 분말의 BET 면적을 키워 측정했다. QCM은 별도로 LMO가 코팅된 센서로 측정했다. 같은 논문의 QMS 및 QCM 그림이 있다고 실제 웨이퍼의 종별 절대 배기를 알 수 없다. https://doi.org/10.1016/j.chempr.2018.08.006 (Experimental Procedures). 배경 subtraction 역시 분말 도입에 따른 유동/벽 반응 변화가 없다는 가정을 검토해야 한다(이 마지막 문장은 제안).

### 5.3 기존 일반 조사와 합쳐도 남는 핵심 공백

기존 조사에서 확보한 Larrabee 등(2013) Fig. 8(b)의 상대 QMS+QCM trace는 보완 후보이지만 절대 배출 몰유량과 원소별 닫힘을 입증하지 않는다. https://doi.org/10.1063/1.4774042 . 기존 Kangas-Riikonen(2025) 병 소비/GPC 집계도 개별 절대 펄스와 동일 배치 배기 원시 자료를 제공한 것으로 확인되지 않았다. https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content . 기존 원문과 이번 추가 자료를 함께 고려해도 다음은 **not found**:

- 동일 생산 배치의 시간별 실제 순수 전구체 및 퍼지 입구 유량과 교정 배기 종별 mol/s, 제품막 질량/조성, 벽·트랩 축적, 공통 시계, 센서별 불확도 및 상관을 모두 가진 공개 기계판독 dataset.
- 독립 실험실에서 동일 축약 ALD 장부를 그대로 재현하여 공급/배기 정확도의 사전 허용오차 통과/실패를 발표한 연구.
- 실제 제조 장비에 이식할 수 있는 공통 합격 오차 및 calibration 파일.

이는 공개 조사 범위의 결과이며 자료가 존재하지 않는다는 단정이 아니다. 그림 판독은 raw CSV가 아니므로 숫자를 만들어 채우지 않는다.

## 6. (e) 결과를 보기 전에 반증 기준을 봉인하는 holdout

이번 보고서에서 읽은 공개 그림은 이미 결과를 보았으므로 진정한 blind holdout이 아니다. 아래 R0는 공개 반례 재현, H1–H3는 앞으로 확보할 독립 미실행 검증이다. 사용자에게 장비 안전 범위가 제공되지 않았으므로 모든 레시피는 연구 설계 후보이고 실제 장비 운전 지시가 아니다.

### 6.1 R0 — 공개 자료에서 구조적 실패 재현(정량 합격 검증은 아님)

- R0-a: PDMAT Fig. 3–4, 75°C, TV-2(V1), Ar 1.20 standard L/min, 1.2 s injection/1.8 s idle, 첫 injection 전 1 h idle. 고정 도즈 모델은 모든 펄스가 같다고 예측한다. 관측된 반복 감소는 그 가설과 불일치. 독립 공급 모델 후보는 첫/안정 도즈 비 및 Pa 파형을 추정. 원문에 전체 독립 불확도 없음, 정확도 PASS 미판정. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930820 .
- R0-b: Groner Table 1과 Fig. 5, 58°C의 퍼지 변화에 따른 MPC; 온도 변화와 레시피 변화 구분. 33°C 표/본문 불일치 플래그. https://doi.org/10.1021/cm0304546 .
- R0-c: Ham Fig. 2의 80/150/250°C 동일 누적 TMA pulse 비교; 분할 수만 아니라 퍼지 횟수/총 시간도 기록. 250°C의 무효 결과를 반증 계약에 포함한다. https://doi.org/10.1016/j.apsusc.2021.151282 .

정량 원본을 아직 다운로드/디지털화하여 실제 모델을 실행한 것은 아니다. 위 R0의 예측은 단순 모델의 수학적 귀결이며 실험 fitting 결과가 아니다.

### 6.2 H1 — 공급 이력 holdout, 원료 사용량만 먼저 시험

가정: 별도의 승인된 PDMAT 공급선 실험이 가능할 때 NIST 연구 창 내에서 새 런을 실시. 동일 선로의 다른 펄스 열/압력/대기 조건에서 $k_{rec},k_{draw}$ 등을 식별하고, H1에서는 TV-2 유사 조건 75°C, Ar 1.20 standard L/min, 1.2 s injection/1.8 s idle, 첫 펄스 전 1 h idle, 20회 반복을 신규로 기록한다. 해당 조건은 공개 Fig. 3 참고이지 새 장비에서의 안전·성공 보증이 아니다. 결과가 이미 공개된 원 실험은 H1이 아님. https://doi.org/10.1116/6.0000676 .

입력: command history, 실제 T/P, 공급 병 상태, 초기 idle history, 측정된 carrier 유량, 유로 및 sampling delay. 출력/봉인: 실제 종별 dose $m_j$ [mg/injection], $\int\dot n\,dt$ [µmol/injection], 부분압 trace [Pa], 첫/안정 비 [무차원], 누적 순소비 [mg/20 injections]. 계수와 source saturation reference를 훈련 런에서만 고정. 평가: pulse MAE mg, 누적 bias mg, Pa RMSE, 지연 s. 공급선 모델에서 실제 precursor 도즈 trace를 입력으로 사용해 같은 값을 예측했다고 하는 것을 금지한다. 실제 신규 H1 자료 및 예측 결과: not found.

### 6.3 H2 — 성장 모델의 의도적 실패 유도 및 무효 대조

가정: 승인된 동일한 TMA/H₂O 웨이퍼 장비, 같은 시작 표면, 실제 wafer loading 및 유량 측정. 신규 split-pulse 대조를 80°C, 150°C, 250°C의 장비 승인 가능 범위에서 검토한다. Ham의 두 기준 이력은 100 cycles, A: 1.2/10/1.2/10 s; B: (0.6/10 s TMA/퍼지)×2 후 (1.2/10 s H₂O/퍼지). 실제 유량과 T/P를 모든 pulse에서 계측. 장비에서 해당 조건이 허용되지 않으면 이 시험은 수행하지 않는다. 공개 연구 참고 https://doi.org/10.1016/j.apsusc.2021.151282 .

성장 예측은 실제 유입 도즈 history를 외생 입력으로 허용하되 GPC/막질량/조성/배기 출력은 봉인한다. 두 시작 표면에 대한 별도 저주기 평가도 동일 체계로 설계한다(동기 https://doi.org/10.1021/acs.langmuir.9b01600). 각 온도에서 레시피 차이 $\Delta g=g_B-g_A$ [Å/cycle] 및 $\Delta m_i$ [mg/batch]를 비교한다. OOD 탐지 모델은 수용 창 밖의 런을 정상 예측으로 통과시키지 않아야 한다. 250°C에서 실제 효과가 작을 경우에는 단순히 모델에 효과를 강제 부여하지 않는다. 효과가 통계적으로 검출되지 않는다는 사실을 동등성 증명으로 쓰지 말고 사전 설정한 동등성 폭 $\delta_{eq}$로 구간 판정한다.

공정 모델은 실측 성장과 공급량 모두를 맞춰야 하고, 공급량만 입력한 후 GPC를 재현하는 모델을 원료 구매량 예측 완료로 승격하지 않는다. 신규 절대 입력 이력, blind GPC와 배기 결과: not found.

### 6.4 H3 — 빈 반응기·QCM null 및 제품/배기 수지

동일 장비에서 반응 없는 tracer/blank 기록으로 실제 펄스 응답, 시간 지연, tail, QCM 겉보기 변화를 별도 계측하고 학습/검증의 blank도 분리한다. 제품 ALD 런의 입력은 timestamped 유량/조성, 온도/압력, 초기 기판과 벽 상태, wafer area, cycle phase 및 병/line 재고. 출력은 $n_i^{out}$ [µmol/cycle], 총/원소별 배기량, product/wall/substrate/storage 변화량 및 수지 잔차. QMS와 총 유량을 별도 교정하고 제품·벽 witness를 별도로 측정한다. blank 보정의 동기: https://doi.org/10.1021/ac030141u ; https://doi.org/10.1016/j.chempr.2018.08.006 . H3 절대 raw data: not found.

### 6.5 오차 단위·분모·합격 폭

각 독립 런을 실험 단위로 삼고, 한 런의 수천 시계열 point를 독립 반복으로 간주하지 않는다. 다음은 본 보고서에서 정의하는 판정 통계량이다.

$$e_j=\hat y_j-y_j,\quad MAE=\frac1N\sum_j |e_j|,\quad RMSE=\sqrt{\frac1N\sum_j e_j^2},\quad bias=\frac1N\sum_j e_j.$$
$$B_{rel}=100\,\frac{\sum_j(\hat y_j-y_j)}{\sum_j y_j}\%,\qquad r_{e,rel}=100\,r_e/E_e^{in}\%.$$

$j$ 관측 인덱스, $N$ 관측 수, 단위는 원 관측량과 동일. 상대 분모가 0이면 NA로 남기고 절대 오차를 쓴다. 시간 축의 RMSE는 샘플링과 동기화 규약을 고정한다. $r_e$는 독립 외부 계량값으로 계산할 때만 물리 수지 검증이다.

| 관측량 | 평가 | 허용 폭의 사전 선정 |
|---|---|---|
| 원료 순소비 kg/batch | 배치 bias 및 종별 MAE | 구매 비용 오차 예산 $B_i$ [원/batch] / 단가 $c_i$ [원/kg] |
| 펄스 dose µmol/pulse | MAE, 첫/안정 비 오차 | 요구 recipe-dose 분해능과 독립 교정 불확도 |
| 제품 GPC Å/cycle | MAE, 분할 대조 효과 구간 | 두께 품질 요구 $\delta_h$ [Å] / cycle 수 $N_c$ |
| QCM blank ng/cm² | blank bias와 최대 drift | 보려는 최소 MPC 변화에서 센서 오차 예산 배정 |
| purge std L/batch | 누적 bias | 퍼지 구매 비용과 배치 처리량 요구 |
| 종별 배기 µmol/cycle | MAE, 시계열 Pa 또는 mol/s RMSE | 실제 배기 관리/원료 손실 요구와 교정 한계 |
| 원소 수지 mol-atoms | 독립 잔차, % input | 보존 위반 허용이 아니라 계측 불확도와 손실 판단 목적의 허용폭 |
| 창 외 탐지 | false accept / 전체 OOD 런 | 잘못된 정상 판정의 비용 기반 사전 선정 |

JCGM 100:2008 및 JCGM 106:2012 측정불확도/적합성 가이드: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 . 불확도 전파는 $u_c^2=\nabla f^\mathsf T\Sigma\nabla f$ (선형 근사, 입력 공분산 $\Sigma$). 예측-실측 차이의 불확도 $u_e^2=u_{\hat y}^2+u_y^2-2\,\mathrm{cov}(\hat y,y)$. 공통 센서의 systematic 오차는 반복 횟수 증가만으로 제거되지 않는다. 사전 선택한 coverage factor $k$로 $U_e=k u_e$를 구성하되 분포와 자유도 근거를 기록한다.

사전 판정 규칙(제안): $|e|+U_e\le\delta_{req}$ PASS, $|e|-U_e>\delta_{req}$ FAIL, 그 사이 INCONCLUSIVE. 모델과 측정기 모두가 유효한 창에 있을 때만 적용한다. 동등성 시험은 대조 효과의 사전 신뢰구간이 $[-\delta_{eq},\delta_{eq}]$ 내부에 있는지 확인한다. 통계적 유의성의 부재만으로 PASS 금지. 오차 폭을 결과 확인 후 넓히지 않는다.

실제 공장 단가, 구매 허용오차, 막 두께 허용오차, 최소 검출 가능한 배기 변화, 신규 반복 실험 분산: not found. 그러므로 임의의 보편적 5%를 채택하지 않았으며 현재 상태는 합격 폭 수치 미확정이다. H1–H3 사전 계획은 있으나 실행과 결과는 not found.

## 7. 시뮬레이터에 필요한 실패 처리와 회귀 시험

공장 공통 물리 엔진의 상태 저장/복원 및 시간 이산화에 관한 구현 제안이다. 실제 코드 작성이나 공정 검증은 이번 작업 범위가 아니다.

- 모델 레벨을 '직접 계량 장부'와 '미계량 조건 예측'으로 분리한다. 전자는 확인한 실제 flow integral, 후자는 별도 식별된 공급/반응/배기 모델을 쓴다. 실측과 추정 및 결측을 출력에 표시.
- 전역 tick 사이에 여러 valve edge가 발생하면 event time에 구간을 잘라 적분하거나 정확한 부분구간 도즈를 사용한다. 예를 들어 폭 0.6 s 펄스를 더 긴 고정 step에서 시작점 샘플만으로 적분하면 완전히 놓칠 수도 있다(수학적 예, Ham의 분할 시간 참고 https://doi.org/10.1016/j.apsusc.2021.151282). 공장 simulator의 실제 tick 크기는 주어지지 않았다. 물류 tick을 ALD 반응 적분 간격으로 자동 차용하지 않는다.
- save/restore 대상은 cycle number, phase 및 event clock, 공급원 회복 상태, 기체/벽/line/병 재고, product 및 substrate 상태, 누적 계량값이다. 중간 재시작이 원료 소비를 두 번 청구하거나 purge tail을 삭제하는지 검사.
- pulse-splitting 테스트: 실제 입력 history가 달라졌는데 출력이 무조건 같다면 의심. 반대로 공개 null control의 영역에서 근거 없는 변화가 나타나는지도 확인. https://doi.org/10.1016/j.apsusc.2021.151282 .
- zero dose/blank에서 실제 성장 재고가 증가하면 FAIL; 관측 모델의 QCM 겉보기 변화는 true mass와 구별. https://doi.org/10.1021/ac030141u .
- 질량 보존의 코드 검증: 각 tick에서 음수 재고가 없고, 반응/유출의 제한이 물질을 생성·소실시키지 않는지 확인. 실측을 residual로 정의하여 수지가 닫힌 것과는 별개.
- 비용 최적화: purge 감소로 N₂비용이 줄어도 GPC 증가, 비정상 반응 및 막 특성 변화가 가능하므로 경제 장부와 품질/물리 창을 분리 판정. https://doi.org/10.1021/cm0304546 ; https://doi.org/10.1016/j.apsusc.2025.165604 .
- 화학 프로파일별 status: accounting only / calibrated supply / validated growth / validated absolute exhaust를 독립적으로 기록하고 모든 출력이 함께 검증되었다고 표시하지 않는다.

## 8. 조사 한계·최종 판정

이 보고서는 기존 원문과의 중복을 줄여 공급원 비정상, 퍼지 이상, 분할 펄스 null, QCM artifact, 모델별 계수 차이와 표면 상태를 집중 조사했다. NIST 및 Groner의 공개 PDF 본문과 관련 도표 스크린샷을 확인했다. Ham 및 Vandalon의 공개 저자 PDF는 본문을 열었으나 관련 스크린샷 요청은 실패하여 본문/캡션의 수치만 사용했다. Rocklein, Choi 및 일부 출판사/RSC/PMC 직접 열람은 제한되어 공개 초록 또는 검색에 노출된 저자 본문 범위로 제한했다. 그림 전체의 디지털화, raw trace 다운로드, 정식 체계적 리뷰/메타분석, 신규 모델 실행 및 실제 공장 검증은 수행하지 않았다. 전이 불가능성과 관측 무효는 조건부 근거이고, 모든 ALD가 실패한다거나 다른 저자의 실험이 정식 재현 실패했다는 주장은 아니다.

최종 판정: **원료 계량 모델은 우선 구현 가능; 고정 효율/고정 펄스 도즈 기반의 일반화된 예측은 불채택; 상태를 가진 compact model은 실험 후보; 절대 종별 배출·원소별 사용량의 독립 검증은 보류.** 대표 화학, 모델 구조, 신규 시험 레시피와 적합 판정 절차는 연구자 선택이다. 실제 장비 계수와 합격 폭의 수치, 동시 절대 raw dataset은 not found.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경할 결정 | 근거 URL |
|---|---|
| pulse time × 상수 도즈 대신 공급원 회복 및 실제 종별 적분, 구매량/챔버량 분리 | https://doi.org/10.1116/6.0000676 ; https://doi.org/10.1116/1.5099264 ; https://doi.org/10.1088/1681-7575/ac8c99 |
| purge 시간 단축을 비용 절약으로만 최적화하지 않고 잔류/비이상 성장 flag 및 최소 두 재고 후보 검증 | https://doi.org/10.1021/cm0304546 ; https://doi.org/10.1016/j.apsusc.2021.151282 |
| 누적 도즈/시간만으로 성장 단정 금지; pulse history 및 온도별 null 대조 포함 | https://doi.org/10.1016/j.apsusc.2021.151282 |
| 시작 표면별 계수/조성/밀도 및 기판 내부 편입 상태를 독립 관리 | https://doi.org/10.1021/acs.langmuir.9b01600 ; https://doi.org/10.1021/cm0304546 ; https://doi.org/10.1016/j.chempr.2018.08.006 |
| sticking coefficient에 추출 방법·유동 영역·형상 메타데이터 부착 | https://doi.org/10.1039/D1CP04758B |
| 정상 GPC만으로 자기제한 반응 및 물질 사용 정확도 검증 금지 | https://doi.org/10.1016/j.apsusc.2025.165604 ; https://doi.org/10.1116/6.0000676 |
| QCM 비반응 blank/독립 두께, QMS 감도·총배기 계량; 미측정 배기를 residual 실측으로 둔갑 금지 | https://doi.org/10.1021/ac030141u ; https://doi.org/10.1016/j.apsusc.2021.151282 ; https://doi.org/10.1063/1.4774042 |
| 공개 자료는 구조적 반증용; 같은 논문의 서로 다른 레시피와 표본을 합쳐 절대 수지 검증 금지 | https://home.konkuk.ac.kr/~ysmin/papers/Ham_Appl%20Surf%20Sci_2022.pdf ; https://doi.org/10.1016/j.chempr.2018.08.006 |
| 신규 H1–H3 입력/출력 분리, 결과 확인 전 허용 폭·불확도·동등성 판정 고정; 없으면 not found | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |
