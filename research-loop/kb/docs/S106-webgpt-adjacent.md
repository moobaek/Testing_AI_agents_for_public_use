---
id: S106-webgpt-adjacent
question_id: S106
domain: semiconductor-processes
source: webgpt-adjacent
title: 기상 증착의 반응·수송 지배 영역과 전구체 수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CVD 행의 공정 모델·실측 연결 한계
---
# S106 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S106 보완 연구보고서 — CVD의 공급량 대비 박막 성장 모델을 어떻게 식별하고 검증할 것인가: 이웃 분야와 2021–2026년 동향

조사일: 2026-11-29. 일반 웹 검색, 학술지·기관 원문 및 공개 본문 색인 확인. Deep Research 미사용.

## 0. 결론: 성장률 식을 더 복잡하게 만들기 전에, 성장률만으로는 식별되지 않는 것을 분리하라

기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S106/webgpt.md, master, blob 0071ee31c828cb75995c36099b18d549a4a4660d)는 실란 열 CVD의 표면반응/기상전달 직렬 저항, 기상 재고·벽·배출·제품의 보존식, 1998년 UMD의 온도×유량 데이터 및 회고적 분리 검증을 이미 제공한다. 이번 보고서는 그 설명과 수치표를 반복하지 않는다. 동일 문제를 촉매 반응공학, 복합재 코팅, 제약 연속제조, 시스템 생물학의 식별성, 공정 최적화, 통계적 예측구간 및 의료기기 시뮬레이션 검증 관점에서 본다.

**가장 중요한 변경은 M1(기존 보고서의 직렬 저항+재고 모델)을 대체하는 것이 아니라, M1을 검증 가능한 모델로 만드는 독립 계측과 실험 설계 층을 추가하는 것이다.** 평균 성장률을 맞췄더라도 표면 반응계수와 전달계수, 가스 손실, 기판 온도 편향이 서로 보상하면 공급량 변화에 대한 예측은 검증되지 않는다. 이 명제의 구체적인 수학적 반례는 2절에 제시한다. 방법론 근거: https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1007/s11538-025-01415-3 ; https://doi.org/10.1039/D3RE00156C .

| 증거 수준 | 결론 | 새로운 출처 |
|---|---|---|
| 확립된 수학적 결과 | 동일한 전체 전달·반응 저항에서 개별 계수는 유일하지 않다. 식별성 검사를 먼저 해야 한다. | https://doi.org/10.1016/j.coisb.2021.03.005 |
| 조건부 실험 결과 | 2025년 세라믹 복합재 CVI 연구는 초심도 미세채널 두께 분포를 이용해 반응성의 여러 규모를 구분했다. | https://doi.org/10.1021/acsaenm.5c00519 |
| 조건부 실험 결과 | 2026년 MTS-H₂ SiC 코팅에서는 두 전구체 공급 조건에 대해 온도 증가에 따른 성장률 기울기가 양·약한 양·음으로 바뀐다. | https://doi.org/10.1021/acsomega.6c00614 |
| 최근 실험 방법 | 촉매·제약 반응공학의 다중 입력 변화, 정보량 최대화, 동적 데이터와 독립 검증이 유용하다. | https://doi.org/10.1039/D3RE00243H ; https://doi.org/10.1039/D3RE00156C |
| 통상 관행 및 권위 있는 권고 | 연속공정의 체류시간과 물질 추적, 계측 수지 조정, 사용 목적별 위험에 비례한 신뢰성 평가. | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products ; https://doi.org/10.1016/j.compchemeng.2021.107503 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| 조건부·연구 중 | 신경망으로 기구 판별·잔차 보정, 분포 변화하의 conformal 예측구간, 불확도 고려 최적화. 물리 계수 독립 측정이나 무조건적 외삽을 보장하지 않는다. | https://doi.org/10.1016/j.compchemeng.2024.108752 ; https://proceedings.mlr.press/v230/jonkers24a.html ; https://doi.org/10.1016/j.ces.2023.119667 |

가정: 본 공장은 이산시간의 물질 변환 엔진이며, 첫 적용은 기존 보고서의 실란-Si 열 CVD로 유지한다. 구체 화학계가 지정되지 않아 새로운 비교 자료로 MTS-SiC 보호 코팅 및 CVI를 선정했다. SiC 계수를 실란-Si 프로파일에 이식하지 않는다. 시뮬레이터 틱은 공정별 실제 물리 시간이며 물류판의 30초 틱을 전제하지 않는다. 실험 연구는 문헌 자료를 검증하는 방법에 대한 제안이지, 위험한 화학물질을 실제 운전하기 위한 레시피나 안전 승인 문서가 아니다. 정량적으로 필요한 독립 측정값이나 원시 데이터가 없으면 not found로 남긴다.

## 1. 이웃 분야의 문제 대응표: 모델의 모양이 아니라 증거 생산 방법을 이식한다

| 분야 | 대응되는 문제 | 이식할 것 | 이식하지 않을 것 |
|---|---|---|---|
| 불균일 촉매 반응공학 | 관측 전환율·반응률에서 기구와 고유 속도 분리 | 경쟁 모델, 순차 실험 설계, 별도 조건의 예측 검증 | 촉매의 흡착 상수나 반응 차수 자체. https://doi.org/10.1039/D3RE00156C |
| 세라믹 기지 복합재(CMC)의 CVI | 섬유 사이 내부 확산과 표면 고정 경쟁 | 공간 두께 구배를 이용한 반응계수 식별, 기하별 검증 | MTS의 sticking 확률을 실란에 사용, 깊은 다공체를 평판 경계층으로 치환. https://doi.org/10.1021/acsaenm.5c00519 |
| 흑연 보호 코팅·서셉터 제조 | 두께·밀도·균일성·내식성의 상충 | 두께 외 조성·밀도·거칠기 검증, 영역 전환 인지 | 장비별 최적 온도나 압력을 보편 상수로 사용. https://doi.org/10.1038/s41598-025-34258-y |
| 제약 연속제조·유동 합성 | 유입 변동이 언제 어떤 제품에 도달하는가 | RTD, 입력 시간 이력, 물질 추적 및 독립 동특성 확인 | 액상 혼합물의 분산계수 및 제품 규제 요건 자체. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products ; https://doi.org/10.1039/D3RE00243H |
| 시스템 생물학·제어 | 부분 관측된 내부 상태와 속도 상수 식별 | 구조적/실용적 식별성, 프로파일 우도, 센서·입력 설계 | 생물학적 파라미터의 수치. https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1007/s11538-025-01415-3 |
| 석탄 가스화·화학플랜트 | 서로 불일치하는 유량·수율 센서와 물질 수지 | 데이터 reconciliation, gross error 진단 및 원본 보존 | 수지를 맞춘 수치가 독립 관측이라는 해석. https://doi.org/10.1016/j.compchemeng.2021.107503 |
| 의료기기 모델 평가 | 어떤 용도로 쓸 만큼 모델이 믿을 만한가 | Context of use, 위험 기반 검증 강도, 증거 추적 | FDA 규제 준수나 의료 안전성 인정 자체. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| 통계·ML 및 경영과학 | 예측구간, 데이터 부족, 불확실한 자원 최적화 | 분리 교정, 영역별 불확도, Pareto/강건 제약 | 고정 95% 성공률 보장, 최적화 성공=물리 검증 성공. https://arxiv.org/abs/2107.07511 ; https://doi.org/10.1016/j.ces.2023.119667 |

## 2. 제어 및 시스템 생물학: 직렬 저항의 구조적 식별성 (b,c)

### 2.1 동일 성장률의 무한히 많은 계수 쌍

기존 M1에서 표면 유효 1차 속도계수 k_s와 기상 전달계수 k_g는 각각 m/s이고, 벌크 농도 C_b는 mol/m³이다. 아래는 기존 식을 재설명하는 것이 아니라 무엇을 측정해야 개별 계수가 식별되는지 보여주는 대수적 도출이다.

$$
J=K C_b,\quad K^{-1}=k_s^{-1}+k_g^{-1}.
$$

한 정상 조건에서 K가 측정되었더라도 임의의 $a>1$에 대해

$$
k_s=aK,\qquad k_g=\frac{a}{a-1}K
$$

이면 동일한 J가 얻어진다. K와 J는 각각 m/s와 mol/(m²·s), a는 무차원이다. 예를 들어 가상의 K=10⁻³ m/s이면 (k_s,k_g)=(0.002,0.002)와 (0.0011,0.011) m/s가 모두 같은 성장률을 낸다. 이는 문헌 계수나 측정 범위가 아니라 구조적 비유일성의 합성 반례이다. 그러나 유량을 바꿔 k_g만 두 배가 되는 반사실 실험을 가정하면 첫 쌍의 K는 0.001333… m/s, 둘째는 약 0.001048 m/s가 되어 서로 다른 예측을 한다. 표면 반응과 전달의 각 변화가 허용되는 영역에서만 성립하는 계산이다.

국소 로그 민감도:

$$
\frac{\partial\log K}{\partial\log k_s}=\frac{k_g}{k_s+k_g},\qquad
\frac{\partial\log K}{\partial\log k_g}=\frac{k_s}{k_s+k_g}.
$$

반응 지배에서 전달계수 민감도가 작고 전달 지배에서는 반대이다. 따라서 한 지배 영역에서 아무리 많은 성장률을 정밀 계측해도 반대편 저항을 정밀 추정할 수 있다는 보장은 없다. 위 식은 기존 모델에서 직접 유도한 결과이며, 구조/실용 식별성의 일반적 방법론은 Wieland, Hauber, Rosenblatt, Tönsing & Timmer (2021), Current Opinion in Systems Biology 25, 60–69, https://doi.org/10.1016/j.coisb.2021.03.005 ; Alejandro F. Villaverde (2025), Bulletin of Mathematical Biology 87, 39, https://doi.org/10.1007/s11538-025-01415-3 .

### 2.2 구조와 실용의 두 가지 판정

동적 시스템의 모델을 $\dot x=f(x,u,\theta),\ y=h(x,u,\theta)+\epsilon$로 나타낸다. x는 기상 몰수·흡착 피복·두께 등 상태(각 고유 단위), u는 온도 K·분압 Pa·유량 mol/s 등의 입력, θ는 계수, y는 실제 관측 벡터, ε는 측정 오차이다. 연속식을 이산 모델로 적분하더라도 관측 가능성을 별도로 점검한다.

구조적 검사(제안): 알 수 없는 k_s,k_g 등을 일정 파라미터 상태로 추가(시간 미분=0)한 다음 출력과 Lie derivative 또는 이산 시계열 민감도를 비교한다. 해당 모델 구조에서 구별될 수 없는 파라미터는 결합 파라미터 K로 축약하거나 독립 실험을 추가한다. Villaverde 2025의 일반화 관측성 rank 접근은 국소 구조적 식별성 분석의 근거이지, 모든 비선형 모델에 대한 전역 유일성 증명이나 데이터 품질 보증은 아니다. https://link.springer.com/article/10.1007/s11538-025-01415-3 .

실용적 검사(제안): 실제 데이터 및 측정 공분산에서 Fisher 정보행렬을 산출한다.

$$
S_{ij}=\frac{\partial \hat y_i}{\partial \vartheta_j},\quad
\mathcal I=S^T\Sigma^{-1}S,\quad
\vartheta_j=\ln(\theta_j/\theta_{j,\mathrm{ref}}).
$$

i는 관측 성분 또는 시간 관측, j는 양의 추정 파라미터, θ_ref는 동일 차원의 양의 스케일이다. S는 해당 y의 단위, Σ는 관측 단위의 곱으로 이루어진 공분산, 무차원 로그파라미터를 사용할 때 I는 무차원이다. 고유값·조건수를 기록하되 보편 합격 threshold는 not found. D-optimality인 log det I 최대화는 국소 정보량 기준, E-optimality인 최소 고유값 최대화는 가장 약한 방향의 정보 기준이다. 계수와 초기값의 불확실성에 따라 결과가 달라질 수 있다. Wang, Armaou & Rioux (2024), Computer Aided Chemical Engineering 53, 3481–3486, 동적 축분산 반응기에서 입력과 센서 배치의 설계 예(합성 자료): https://doi.org/10.1016/B978-0-443-28824-1.50581-0 .

Wieland 등은 비선형 문제의 Fisher 행렬만으로 실용 식별성을 판정하는 데 주의를 요구한다. 따라서 다음 프로파일 우도도 계산한다.

$$
\chi^2(\theta)=(y-\hat y_\theta)^T\Sigma^{-1}(y-\hat y_\theta),\quad
PL_j(z)=\min_{\theta:\theta_j=z}\chi^2(\theta).
$$

정규 오차와 정규성 조건 하의 우도비 근사로 단일 파라미터 95% 구간에는 $\chi^2_{1,0.95}\simeq3.84$를 사용할 수 있으나, 경계·소표본·비정규 문제에서는 부트스트랩 등으로 재검토한다. 수치 3.84는 자유도 1인 카이제곱 분포의 분위수이지 CVD 합격 오차가 아니다. 출처 및 방법론: https://doi.org/10.1016/j.coisb.2021.03.005 .

판정 권고: 양쪽 구간이 유한하고, 서로 다른 보정 초기값에서 같은 결과를 얻고, 별도 실험에 의해 구별될 때까지 개별 계수를 'independently validated'라고 표시하지 않는다. 별도 관측을 추가해 식별했다 하더라도 직접 측정과 모델 역산을 구분한다.

## 3. 촉매 반응공학·제약 합성의 동적 실험 설계: 측정 가능한 입력·출력을 어떻게 확보하는가 (a,b)

### 3.1 2021–2026년 구체적인 연구 성과

| 연도·저자·발표처 | 연구의 실제 범위 | 우리 사례에 새로 도입할 원칙 |
|---|---|---|
| Pankajakshan, Bawa, Gavriilidis & Galvanin (2023), Reaction Chemistry & Engineering 8, 3000–3017 | Pd/Al₂O₃의 메탄 완전 산화에서 후보 속도식 판별과 정밀 파라미터 추정을 순차 전환. 자동 실험 20회, 이틀에 수행한 특정 사례. | 모델 판별 실험과 계수 정밀화 실험의 목적함수를 구분. 20회가 CVD의 필요 반복 수라는 뜻 아님. https://doi.org/10.1039/D3RE00156C |
| Sagmeister, Schiller, Weiss, Silber, Knoll, Horn, Hone, Williams & Kappe (2023), Reaction Chemistry & Engineering 8, 2818–2825 | 제약 관련 촉매 유동반응에서 정상·체류시간 변화·다중 ramp 비교 및 별도의 최적화 실험 검증. | 동일 유량의 정상점 반복만으로는 동특성을 시험하지 못하므로 다양한 입력 이력과 교차 검증을 추가. https://pubs.rsc.org/en/content/articlehtml/2023/re/d3re00243h |
| Jiscoot, Uslamin & Pidko (2023), Digital Discovery 2, 994–1005 | 모의 촉매 반응 데이터를 사용해 데이터 수·품질·관측 종류와 기구 식별 관계 평가. | 두께 데이터 수만 늘리기보다 배출 조성·가스 재고·반응 표면 관측을 추가하는 비용 대비 정보량 비교. 실제 CVD 성공률은 not found. https://doi.org/10.1039/D3DD00016H |
| Sangoi, Quaglio, Bezzo & Galvanin (2024), Computers & Chemical Engineering 187, 108752 | 회분식 반응 기구를 분류하는 ANN과 실험 설계의 결합. | 후보 모델 및 노이즈 수준을 바꾼 사전 모의실험에만 ML 우선 활용. https://discovery.ucl.ac.uk/id/eprint/10194424/ |
| Yonge, Gusmão, Fushimi & Medford (2024), Industrial & Engineering Chemistry Research 63, 4756–4770 | 산화적 프로판 탈수소 TAP(pulse transient) 합성 데이터에 대한 precision/model divergence 설계. | 공급 단계 변화와 배출 신호의 시간차가 주는 정보 분석. 해당 연구는 simulated case이며 실란 현장 검증이 아니다. https://pmc.ncbi.nlm.nih.gov/articles/PMC10958505/ |
| Wagner 등 (2026), Angewandte Chemie International Edition 65(28), e6944441 | 전이금속 촉매 유동 반응 세 종류에서 동적 실험 자동 적합과 후보 기구 판별. | 다양한 반응군에서 동일 절차를 쓰는 프로파일 설계 참고. 실란과 유사한 계수라는 근거는 없음. https://doi.org/10.1002/anie.6944441 |

Sagmeister 등의 본문 Table 1은 종별 최고 관측 농도로 정규화한 RMSE를 평균한다. 별도 Fig. 8의 최적화 실험에서 주생성물의 상대 RMSE는 5.2%, 저농도 부생성물은 27.9%였다. 주생성물과 부생성물의 상대오차는 서로 다른 분모 때문에 단순 비교하기 어렵다. 해당 논문의 모델은 반응기 동특성을 충분히 반영하지 않아 측정/예측 시간 정렬이 어긋나는 문제도 보고한다. 이 결과를 CVD 두께 허용오차 5%로 이전하지 않는다. 원표와 오류 정의, 검증 조건: https://pubs.rsc.org/en/content/articlehtml/2023/re/d3re00243h .

### 3.2 실험을 직교화하고 계측 모델을 분리한다

다음 표는 실제 현장에서 안전하게 승인된 범위 내의 실험만 설계 대상으로 하는 프로젝트 제안이다. 상기 반응공학의 모델 판별 및 동적 실험 선례(https://doi.org/10.1039/D3RE00156C ; https://doi.org/10.1039/D3RE00243H)에서 도출했으며 구체 장비의 정확한 센서 성적서와 실험 수는 not found.

| 입력 또는 관측 | 독립 변화를 주는 방법 | 무엇이 식별되는가 | 주의 |
|---|---|---|---|
| 실제 기판 온도 T_s(t) [K] | 독립 교정된 기판 온도 센서·복사 계측; 온도 분포와 설정값 분리 | 반응 온도 민감도, 열 지연 | 유량 변경 자체가 T_s를 바꿀 수 있음; 동일 히터 설정을 동일 T_s로 간주 금지 |
| 전체 압력 P(t) [Pa], 전구체 입구 분율 y_in(t) [mol/mol] | 안전한 기체 조성·압력 조건에서 총유량을 고정한 분율 변화 | 농도 차수, 피복/포화, 조성 효과 | p_in=y_in P는 입구 추정; 국소 p_s와 같지 않음 |
| 총 기체 유량 F_tot(t) [mol/s] | 입구 분압·기판 온도·총압을 가능한 일정하게 유지하고 총유량 변화 | 전달·체류·고갈의 영향 | 총유량이 달라지면 전구체 공급량도 달라짐; 출구 조성 동시 측정 |
| 보존성 tracer의 출구 농도 [mol/m³] | 비반응성 보존 tracer의 별도 응답 실험(적합한 기체·장비 검토 필요) | 평균 체류시간·분산·dead volume·계측 지연 | RTD는 표면 물질전달계수 자체가 아님 |
| 성장 면적·형상 A [m²] | 별도 쿠폰 또는 witness test의 표면 형상과 위치를 기록 | 체적 대비 성장면적, 분포, 전달 및 표면 경쟁 | 표면 재질·피복이 변하면 동일 k_s 가정이 깨짐 |
| 두께 h(x,t) [nm], 막 질량 [kg], 조성·밀도 | 공정 전후 동일 기준점, 분리된 측정법의 교차 확인; 가능하면 시간별 in-situ 관측 | 실제 증착량 및 공간 불균일도 | 타원편광 역산 오차·SEM 단면 표본추출·시간 지연 분리 |
| 배출의 원소 몰수 F_out [mol/s], 벽·서셉터 증착 [mol] | 별도 가스 분석 및 표면 질량/두께 관측 | 전환율과 제품 수율의 분리, 원소 수지 | 측정 불능은 미관측 손실로 남김. 0으로 치환하지 않음 |

특정 CVD 장치의 실제 T_s 센서 교정 불확도, 국소 분압 시간 이력, 벽 손실, 각 계수의 독립 측정치: not found. 기존 보고서의 계측 근거에 이어 이번 연구는 추가 관측이 어떤 파라미터의 식별성을 개선하는지를 사전에 검토하도록 제안한다.

### 3.3 제약 연속제조의 RTD: 틱의 물리적 의미를 분리

ICH Q13 (2022-11-16 Step 4; FDA 최종 지침 2023년 3월)은 연속 제조에서 시작·정지·교란 시의 동특성, residence time distribution을 이용한 품질 영향 및 물질 추적을 다룬다. 제약 공정의 규제 문서를 CVD에 적용한다는 의미는 아니다. 공식 출처: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products ; https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf .

다음 RTD 관계는 보존 tracer, 일정 유량의 정상 유동계 및 완전한 응답 수집을 가정해 본 보고서에서 정리한 계량 정의이다. 출구 기준선 제거 tracer 몰유량 $q_{\rm tr}(t)$ [mol/s]에 대하여

$$
E(t)=\frac{q_{\rm tr}(t)}{\int_0^\infty q_{\rm tr}(s)ds},\qquad
\bar \tau=\int_0^\infty t E(t)dt,\qquad
\sigma_\tau^2=\int_0^\infty(t-\bar\tau)^2 E(t)dt .
$$

E [s⁻¹], 평균 체류시간 τ [s], 분산 [s²]. 회수된 tracer 몰수/주입 tracer 몰수도 별도 계산한다. 회수 불량이면 E의 적분을 1로 정규화한 것만으로 보존 검증을 통과했다고 볼 수 없다. 이 응답은 측정기·배관 지연을 포함할 수 있으므로 별도 분리한다. 선형 시불변 보존계에서 출구 농도는 $C_{\rm out}(t)=\int_0^\infty E(s)C_{\rm in}(t-s)ds$로 나타낼 수 있다(입출구 농도 mol/m³, 일정 부피유량 가정). 화학 반응이 존재하는 전구체에 이 convolution을 무조건 적용하지 않는다.

최소 구현은 가스상 1개 재고의 혼합 모델부터 시작하되, RTD의 길어진 꼬리나 분리된 피크가 허용오차를 초과하면 직렬 셀 또는 별도 bypass/dead-zone 상태를 추가하는 것이다. 연속공정 동특성 검증의 동기: 위 ICH Q13 및 Sagmeister 2023, https://doi.org/10.1039/D3RE00243H . 실제 기준 CVD에서 RTD의 원시 응답 데이터와 센서 지연: not found.

**공통 물리 엔진 제안:** 외부 공정 시간과 내부 적분시간을 분리하고 가스 유입 변화·온도 변화·레시피 종료를 사건 경계로 처리한다. 세분 적분 또는 해석적 재고 업데이트를 사용하고 save/restore에 가스 재고와 RTD 셀, 관측 필터 상태까지 포함한다. 준정상 조건의 단순 두께 적분으로는 ramp·purge 예측 능력을 입증하지 못한다.

## 4. 세라믹 복합재의 계수 식별 혁신: 깊이에 따른 막 두께를 추가 관측으로 사용 (b,c,d)

### 4.1 2025년 Shima 등의 CVI 연구

Kohei Shima 등 (2025), ACS Applied Engineering Materials 3(9), 3065–3082, Surface Reaction Kinetics of Chemical Vapor Infiltration of SiC from CH3SiCl3/H2 Revealed Using Ultradeep Microchannels. DOI https://doi.org/10.1021/acsaenm.5c00519 ; 본문 색인 https://pubs.acs.org/aaemdr/article/3/9/3065/3660512/Surface-Reaction-Kinetics-of-Chemical-Vapor .

CVI는 세라믹 복합재의 내부 표면을 형성하는 문제이다. 이 논문은 깊이/폭 1000:1의 미세채널을 사용하여 막 두께 구배를 얻고, 유입에서 내부로 진행되는 반응성 종의 감소를 통해 반응성의 차이를 역산했다. 이는 평균 성장률 한 개만을 이용한 역산과 구별되는 추가 관측이다. Fig. 6과 §4.2.1 및 SI S5가 원자료 위치이다. 논문에서 확인한 대표적인 조건은 1000°C, 총압 2666 Pa, MTS/H₂/He 공급 분압 213/533/1920 Pa, 총 유량 640 sccm, 80분 CVI, 15 μm 폭 채널이다. 더 넓은 관측 조건은 900–1000°C, 약 2.7 kPa, 약 1초 체류시간, H₂/MTS=2.5이다. 모두 해당 논문 조건이며 실란 범위가 아니다.

| 식별량 | 논문 보고 규모 | 뜻 및 제한 |
|---|---:|---|
| 낮은 반응성 γ_app | 10⁻⁷–10⁻⁶ | Cl-rich 표면에서의 MTS 관련 유효 sticking |
| 중간 반응성 γ_app | 약 10⁻⁴ | Cl-lean 표면에서의 MTS 관련 값 |
| 높은 반응성 γ_app | 약 10⁻² | CH₂SiCl₃ 중간체 관련 값 |
| Arrhenius 활성화 에너지 | 54–196 kJ/mol | 각 반응성 경로의 온도 의존성 범위. 전체 성장률 E_app와 구별 |
| Fig. 2 설명에 사용된 D_eff, 평균 분자속도 | 4×10⁻⁵ m²/s, 425 m/s | 1000°C에서 MTS의 예시 계산 입력. 독립 직접 실측 D의 신뢰구간으로 취급 금지 |

출처(모든 수치): https://doi.org/10.1021/acsaenm.5c00519 ; https://pubs.acs.org/aaemdr/article/3/9/3065/3660512/Surface-Reaction-Kinetics-of-Chemical-Vapor . Fig. 6의 특정 조건에서 각각 γ_app=7×10⁻⁷, 8×10⁻⁵, 2×10⁻²와 역산 농도 20, 2, 0.02 mmol/m³를 보고한다. γ_app와 농도는 막 구배와 모델로부터 식별한 값이지 별개의 독립 직접 계측값이 아니다. 저·중간·높은 기여의 화학종 해석에는 기상 반응 시뮬레이션이 보조되었다. 각 sticking의 점별 원시 관측, 추적 가능한 표준불확도 및 모든 계수 공분산: not found.

### 4.2 깊이 의존식: 공통 엔진의 기존 blind-channel 모델에 연결

위 논문의 Eq. 1과 Fig. 1–2를 바탕으로, 단일 반응성 종·고정 단면·정상 확산·1차 표면 소비라는 제한 아래 다음과 같이 우리 엔진용 형태를 유도한다.

$$
D_{\rm eff}\frac{d^2C}{dz^2}-a_s k_s C=0,\qquad
C(0)=C_{\rm in},\quad C'(L)=0,
$$

$$
\phi=L\sqrt{a_s k_s/D_{\rm eff}},\quad
\frac{C(z)}{C_{\rm in}}=\frac{\cosh[\phi(1-z/L)]}{\cosh\phi},
\quad SC=\frac{h(L)}{h(0)}=\frac{1}{\cosh\phi}.
$$

여기서 z는 입구부터의 깊이 [m], L은 막힌 채널 길이 [m], $a_s$는 내부 반응 표면적/기체 체적 [m⁻¹], D_eff [m²/s], k_s [m/s], C [mol/m³], φ(Thiele modulus)와 SC(step coverage, 이 보고서가 선택한 바닥/입구 정의)는 무차원이다. 바닥 자체의 소비를 무시한 무플럭스 경계와 시간 동안 일정한 표면 성질이라는 근사이다. 실제 바닥 증착 소비가 크거나 증착으로 채널 폭이 줄면 경계식 및 기하를 갱신해야 한다. 출처: https://doi.org/10.1021/acsaenm.5c00519 .

$\phi=\operatorname{arcosh}(1/SC)$로 역산할 수 있으므로, D_eff와 a_s 및 L이 별도 확인되었다면

$$
k_s=\frac{D_{\rm eff}}{a_s L^2}\left[\operatorname{arcosh}(1/SC)\right]^2.
$$

기체 분자 충돌에 대한 유효 sticking과 $k_s=\gamma_{\rm app}\bar v/4$라는 특정 1차 환산을 쓴다면 γ_app는 무차원이고 v는 m/s이다. 예로 위 논문의 MTS 예시 속도 425 m/s와 두 MTS 관련 γ_app=7×10⁻⁷ 및 8×10⁻⁵를 대입한 산술 환산은 각각 7.44×10⁻⁵ 및 8.50×10⁻³ m/s이다. 원문이 제시한 별개 직접 k_s 측정의 범위가 아니라 이 보고서의 환산 예이다. 높은 반응성 중간체에 MTS 분자속도를 사용하지 않는다.

핵심은 평판 성장률과 깊이 분포가 서로 다른 방향의 정보를 제공한다는 점이다. 그러나 D_eff도 같은 프로파일에서 미지수이면 여전히 k_s/D_eff 비율만 식별될 수 있다. SC가 거의 1인 경우 작은 측정오차가 k_s 역산에 큰 상대오차를 발생시킬 수 있다. 표면 반응과 기상 종의 농도를 함께 식별하려면 여러 기하·온도·독립 확산 정보가 필요하다. 위 식은 그 조건을 드러내는 해석적 유도이며, 다종·가변 형상의 원논문 전체 모델을 재현한 것이 아니다.

### 4.3 전달계수와 표면계수를 별개로 검증하는 이웃 분야의 교훈

전기화학의 흐름전지는 제한전류와 분리된 전해액 물성 및 유속 데이터를 이용하여 질량전달 계수를 추정하는 사례가 있다. 예를 들어 2018년 Journal of Power Sources의 Quantifying the impact of viscosity on mass-transfer coefficients in redox flow batteries는 흐름 기하별 서로 다른 무차원 상관을 제시한다(2021년 이전의 보조 선례): https://www.sciencedirect.com/science/article/pii/S0378775318307638 . 이 원리의 단순 도출에서 1 mol 반응물당 n_e mol 전자가 대응되고 완전 전달 지배 및 표면 농도≈0이면 $i_{\rm lim}=n_e\mathcal F k_m C_b$이다. i_lim [A/m²], 패러데이 상수 $\mathcal F$ [C/mol 전자], k_m [m/s], C_b [mol/m³]. 이는 액상 전기화학의 관측 변환이고 CVD의 두께·기체 전달 계수를 직접 주지 않는다.

우리에게 필요한 대응 시험은 (i) 비반응 tracer로 체류/혼합, (ii) 별도 기상 확산 물성과 형상별 전달 상관 또는 독립 전달 실험, (iii) 공간 막 분포 또는 독립 표면 시험으로 반응성, (iv) 제품·배출·벽의 별도 수지 검증이다. 각 실험의 파라미터를 나누어 기록하며 완전히 같은 성장 자료를 네 번 사용한 결과를 독립 계측이라 부르지 않는다. 현재 대상 실란 RTCVD의 독립 k_g와 k_s, 실제 밀도 및 공분산: not found.

## 5. 최근 산업 코팅 데이터: 두 온도 지배 영역만으로 부족한 경우 (c,d)

### 5.1 Dong 등, 2026년 MTS-H₂ SiC — 새 다중 온도·유량 곡선

Peng Dong, Fugang Qi, Tinghua Cao, Qingzhi Ma, Pan Gao, Yunzhou Xue & Shaolong He (2026), ACS Omega 11(20), 29858–29867, Thermodynamics, Kinetics, and Microstructure of SiC by Chemical Vapor Deposition from the MTS-H2 System, 2026-05-14 온라인 발표.
- DOI: https://doi.org/10.1021/acsomega.6c00614
- 공개 본문 색인 및 Fig. 7과 활성화 에너지 표: https://pmc.ncbi.nlm.nih.gov/articles/PMC13216975/
- Methods: https://pubs.acs.org/doi/10.1021/acsomega.6c00614

문헌 조건: 수평형 CVD, 흑연 기판, 고정 H₂ 14 slm 및 Ar 1 slm, MTS 0.93 또는 1.38 slm, 보고된 H₂/MTS 비 α=15 또는 10, 총압 16 kPa(계산 조건이 실험 조건과 일치한다고 Methods에서 명시), 기판 온도 수준 1503.15, 1523.15, 1543.15, 1603.15, 1633.15 K. 증착률을 두께 증가/증착 시간으로 평가했다. 공개 Fig. 7은 두 α에 대해 log 성장률–역온도 곡선을 제시하며, 바로 인접한 활성화 에너지 표에서 다음 값을 확인했다. 이는 다른 화학계의 조건부 비교 자료이다.

| 저자가 구분한 영역 | 온도 [K] | α=15, MTS 0.93 slm: E_app [kJ/mol] | α=10, MTS 1.38 slm: E_app [kJ/mol] |
|---|---|---:|---:|
| 화학반응 지배 | 1503.15–1543.15 | 111.41 | 172.02 |
| 물질전달 지배 | 1543.15–1603.15 | 40.99 | 12.64 |
| 열역학/역반응 영향 영역 | 1603.15–1633.15 | -146.74 | -123.55 |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC13216975/ ; https://doi.org/10.1021/acsomega.6c00614 . 이 표의 E_app는 온도별 성장률의 겉보기 기울기이며 표면 고유 활성화 에너지로서 직접 측정된 값이 아니다. 저자의 첫 영역 해석에는 기상 분해도 포함된다. 음수 기울기는 모델의 표면 고유 E_a를 음수로 바꾸라는 의미가 아니며, 반응식 전환/가역 반응/기상 조성 등의 누락 기구를 조사해야 한다.

**직접 가져올 수 있는 모델 확장 제안.** 기존 M1의 양의 1차 속도 모델에서 고정 농도 및 k_g 일정 또는 증가, k_s(T) 단조 증가를 전제하면 성장률은 고온에서 완만해질 수 있어도 역전되지 않는다(대수적 성질). 일반화의 후보는

$$
J_{\rm net}=k_g(C_b-C_s)
          =k_f C_s-k_r C_{B,s},
\quad \dot h=\frac{M_f\nu_f}{\rho_f}J_{\rm net}.
$$

단순 가역 1차 예에서 C_B,s는 역반응에 대응하는 유효 종 농도 [mol/m³], k_f,k_r는 m/s, ν_f는 전구체 소비에 대한 막 몰수 환산, M_f [kg/mol], ρ_f [kg/m³], h [m]. 실제 MTS 반응 네트워크의 정확한 화학양론 및 속도식은 이 1차 후보와 다를 수 있다. 막 제거량의 원소 장부도 기체/배출에 되돌려야 한다. 이 식은 해당 연구에서 실측한 MTS 속도식이 아니라 반응 역전이 관측된 경우의 모델 후보이다. 열역학의 평형 계산은 가능한 상태의 근거이지만 그 상태에 도달하는 속도의 근거는 아니다. 역반응의 독립 계수 및 고온 순성장식의 검증: not found. 근거가 없으면 고온 영역은 OUT_OF_DOMAIN으로 유지한다.

입력 분압의 예시 산술 계산(위 실험의 명목 유량이 동일 표준 상태를 가정할 때): $p_{\rm MTS,in}=P F_{\rm MTS}/F_{\rm tot}$. 두 유량의 경우 각각 16000×0.93/15.93≈934 Pa, 16000×1.38/16.38≈1348 Pa. 단위 Pa. 이는 원문에 보고된 국소 계측 분압이 아닌 입구 이상기체 추정치이다. 기준 표준 상태와 유량 보정, 기체 반응으로 인한 실제 농도 차이가 불명확하므로 검증 입력으로 바로 사용하지 않는다.

원본의 성장률 곡선은 두 온도·공급 조건에 대한 독립 도전 자료로 채택할 가치가 있다. 단, 본 조사에서 그림의 개별 데이터 좌표를 추출하지 않았다. 논문의 실제 수치율 raw CSV, 성장시간 원시 기록, 실제 기판 온도 시간 이력 및 교정, 유량계 불확도, 두께 측정 위치별 불확도·반복성, 국소 분압 및 배출 조성의 실측 수지: not found. SEM 장비 GeminiSEM 360 및 XRD D8 Advance의 사용은 확인했지만 SEM 형상 이미지가 곧바로 막 두께의 계측 불확도라는 뜻이 아니다. 공개 본문의 Supporting Information은 부식 후 표면 SEM 자료를 제공하며 성장률 원시 시계열의 공개를 확인하지 못했다. 원문 DOI의 직접 열람이 403으로 실패한 구간은 공개 학술지/PMC의 검색 본문 색인을 근거로 했다.

### 5.2 Huo 등, 2026년 서셉터 보호 코팅 — 품질 창의 별도 검증

Yanli Huo 등 (2026, 2025-12-30 온라인 공개), Scientific Reports 16, 4150, Study of the process-structure-property correlation in CVD-SiC coatings on graphite substrates. https://www.nature.com/articles/s41598-025-34258-y .

실험 조건의 조사 범위: 1100–1350°C, 40–150 mbar, H₂/MTS 몰비 6–12(Table 3). Fig. 3은 80 mbar, 몰비 8의 고정 조건에서 온도에 따른 두께 성장률을 표시하며 저자는 1180°C 부근 변화점을 기술한다. Fig. 6(a)는 압력에 따른 성장률과 표면 거칠기, Fig. 6(b)는 밀도 및 기공률이다. Fig. 2의 유량별 온도장은 CFD 계산이다. 해당 그림의 유량별 계산값을 독립 실험 성장률 곡선으로 분류하지 않는다. 논문의 결론에서는 1350°C에서 조대하고 다공성인 조직의 사례를 보고한다. 모두 해당 자료의 반응기와 코팅에 한정된 관측·해석이다. 출처: https://doi.org/10.1038/s41598-025-34258-y .

이 결과로부터 **막 두께가 목표를 만족하는 것과 실제 제품으로 인정되는 것은 별개**라는 설계를 제안한다. 막종·조성·밀도·미세조직·접착의 품질 제한을 별도 프로파일로 선언한다. 모든 SiC가 같은 밀도나 같은 품질이라고 놓지 않는다. 이 논문의 원시 데이터는 Data availability에서 논문·보충자료 포함 및 합리적 요청시 제공 가능하다고 밝힌다. 이번 조사에서 기계가독 성장률 원표·장비별 교정 불확도·독립 반복 웨이퍼의 수: not found.

보조 자료: Hu, Luo, Yang, Tan & Huang (2023), Transactions of Nonferrous Metals Society of China 33(12), 3797–3811, methylsilane 기반 SiC 내삭마 코팅. 1000°C에서 50–120 μm/h의 조건부 성장률 규모를 보고한다. 원문 초록 https://tnmsc.csu.edu.cn/EN/10.1016/S1003-6326%2823%2966371-X . MTS와 methylsilane은 서로 다른 전구체이므로 이 수치를 앞선 MTS 모델의 계수로 혼합하지 않는다. 세부 유량별 원표 및 불확도: not found.

### 5.3 데이터 입수·검증의 증거 계층

| 자료 ID(본 보고서) | 공개 관측 및 위치 | 실제 원시 표/기기 불확도 | 사용 목적 |
|---|---|---|---|
| AD-CVI-25 | Shima 2025 §4.2.1, Fig. 6(b,f), SI S2/S5; 내부 깊이별 성장 분포 및 역산 계수 | 원시 CSV·점별 교정 불확도 not found; SI 원본 별도 열람 실패 | 형상 의존성 및 표면 반응성의 독립 보조 관측 설계. https://doi.org/10.1021/acsaenm.5c00519 |
| AD-MTS-26 | Dong 2026 Fig. 7, Activation Energy Derived from the Arrhenius Plot 표, Methods; 두 공급 조건×다섯 온도 수준 | 그림의 실제 성장률 좌표 raw CSV·온도 및 유량계 불확도·두께 오차 not found; 표에 있는 E_app만 확인 | 복수 지배 영역/고온 실패 도전. https://pmc.ncbi.nlm.nih.gov/articles/PMC13216975/ |
| AD-COAT-26 | Huo 2026 Table 3, Fig. 3(온도–성장), Fig. 6(압력–성장 및 밀도), Fig. 2(유량 관련 CFD) | 실제 유량×온도 완전 교차 실험 성장률 원표 및 계측 불확도 not found | 품질 별도 확인 및 CFD vs 실험의 분리. https://www.nature.com/articles/s41598-025-34258-y |
| AD-CAT-23 | Sagmeister 2023 Fig. 8, Table 1, 부속 정보; 독립 검증의 오차·실험 조건 | CVD 데이터 아님, CVD 계측 불확도 not found | 동적 실험과 별도 실험 검증의 선례. https://pubs.rsc.org/en/content/articlehtml/2023/re/d3re00243h |

그림의 수치가 필요하면 원본을 디지타이즈하여 원본 DOI·그림 번호·축 단위·축 보정점·추출자·버전·좌표 추출 불확도를 함께 저장한다. 독립 측정 반복이 아닌 그림에서 복원한 점을 raw instrument data라 부르지 않는다. 공개 그림의 시각 판독이 이번 조사에서 완료되지 않았으므로 수치를 만들어 채우지 않는다. 기존 UMD 실란 데이터는 기존 보고서에 보존하며 이 표에서 중복하지 않는다.

## 6. 화학 플랜트·계량학의 데이터 reconciliation: 원소 수지와 단위 공급량 지표 (a,b)

Ting Zhang, Martin Gräbner & Shenqi Xu (2021), Computers & Chemical Engineering 155, 107503, Data reconciliation of an industrial coal gasification plant: https://doi.org/10.1016/j.compchemeng.2021.107503 . 공개 초록은 물질 수지와 중복 측정의 조정, 큰 계측 오류 검출의 산업 사례를 제공한다. 해당 논문의 전문은 접근 제한으로 읽지 못했으므로 정량 개선률은 인용하지 않는다.

우리의 계량 제안은 원소별 저장과 독립 관측에서 출발한다. 예를 들어 Si 원자의 총 몰수로

$$
r_{\rm Si}=N_{{\rm Si},in}-N_{{\rm Si},out}-\Delta N_{{\rm Si},gas}
-\Delta N_{{\rm Si},wafer}-\Delta N_{{\rm Si},wall}-\Delta N_{{\rm Si},other}.
$$

각 N은 Si 원자 mol, Δ는 시작/종료 상태의 차이이다. r_Si [mol]은 실제 물리 관측으로 계산한 불폐합량이다. 전구체의 몰수와 원소의 몰수를 화학양론으로 연결한다. 모델 내부 수치 보존 잔차와 실험 계측 불폐합량은 다르다.

계측 벡터 z_raw와 조정 변수 z의 각 원소는 유량·누적 몰수·질량 등 고유 단위, Σ_z는 측정 공분산이다. 알려진 정확한 보존 관계 g(z)=0을 대상으로 한 가중 최소제곱 조정의 제안:

$$
z^*=\arg\min_{z\ge0}(z-z_{\rm raw})^T\Sigma_z^{-1}(z-z_{\rm raw})
\quad\text{s.t.}\quad g(z)=0.
$$

비음수 제약은 비음수 물리량에 한정한다(부호 있는 Δ와 잔차에는 적용하지 않음). 최소값은 무차원이다. 계측 편향이나 누락 경로가 의심되면 무조건 조정하여 0으로 만드는 것이 아니라 g 자체 및 측정의 큰 오류를 조사한다. 관측 불확도 u(r)도 Σ_z로 전파한다. 원본 데이터, 조정 데이터, 보정 모델, 잔차를 모두 저장하고 검증용 원본과 적합용 조정값을 분리한다. 출처(산업적 원칙): https://doi.org/10.1016/j.compchemeng.2021.107503 .

비교 지표를 다음과 같이 별도 정의한다(설계 제안). 구간에 초기 재고가 남거나 외부 재료 유입이 있는 경우 공급 기여를 구분한다.

$$
Y_{h,N}=\frac{\bar h(t_1)-\bar h(t_0)}{\int_{t_0}^{t_1}F_P(t)dt}\quad[\mathrm{nm/mol}],
$$

$$
\eta_w=\frac{\Delta N_{{\rm Si},wafer}}{N_{{\rm Si},in}},\qquad
X_P=\frac{N_{P,in}-N_{P,out}-\Delta N_{P,gas}}{N_{P,in}}.
$$

h̄는 면적가중 제품 두께 [nm], F_P [mol/s]는 실제 전구체 유량, η_w는 Si 공급 대비 순 웨이퍼 고정 비(무차원, 100배 하면 %), X_P는 전구체의 순 소멸 비(무차원; 동일 화학종의 재생이 있으면 순 전환). X_P와 η_w는 분자종 기준 대 원소 기준이라는 차이가 있고, 전환이 높아도 제품 고정이 낮을 수 있다. 0 공급에는 비율을 정의하지 않으며 잔여 재고로 인한 구간 η_w>1도 있을 수 있으므로 완전 run 수지 또는 재고 보정 기준을 명시한다. 입구 외 Si 유입, 에칭된 초기 막, 벽 재방출도 별도 기록한다. 문헌의 계량적 비교 동기: https://doi.org/10.1016/j.compchemeng.2021.107503 ; https://doi.org/10.1021/acsomega.6c00614 .

새롭게 필요한 증거: 동일 CVD 장치·run에 대한 독립 feed/배기/제품/벽 원소 수지의 원시 값과 Σ_z: not found. 두께/공급량의 경험 상관만 존재한다면 소재 이용률의 검증 점수는 미검증으로 유지한다.

## 7. 머신러닝과 운영 최적화: 축약 물리 모델의 능력보다 의사결정의 요구를 먼저 정의 (2021–2026)

### 7.1 Physics + ML의 적절한 역할

2024년 Chemical Engineering Science 300, 120568, Hybrid modeling for improved extrapolation and transfer learning in the chemical processing industry, https://doi.org/10.1016/j.ces.2024.120568 는 화학공정에서 hybrid modeling으로 외삽과 전이 학습을 개선한 사례를 보고한다(공개 초록 범위; 전문 및 상세 비교 수치 not found). Sangoi 등 2024의 ANN 기반 기구 식별 연구는 모델 후보를 구별하는 실험을 설계하는 방법을 제공한다. https://doi.org/10.1016/j.compchemeng.2024.108752 .

우리에게 이식하는 방식은 아래와 같은 제한적 회색상자 후보이다.

$$
k_s^{\rm hyb}(x)=k_s^{\rm phys}(x)\exp[g_\psi(x)],\qquad
J^{\rm hyb}=K^{\rm hyb}C_b.
$$

x는 T_s, p, 표면 이력 등의 프로파일 입력, g_ψ는 무차원 보정 함수, k_s는 m/s. 지수 형태는 k_s>0을 보장하지만 그 자체로 올바른 기구·외삽·가역 반응을 보장하지 않는다. 모델 내부 물질수지의 같은 J에 사용해 성장과 가스 감소를 일치시키는 것은 구현 요구사항이다. 관측 두께에 임의의 잔차만 더하여 원소 재고를 바꾸지 않는 모델은 생산량 또는 공급 효율 예측에 채택하지 않는다. 저항이 독립 식별되지 않았다면 g_ψ를 k_s의 물리 보정이라고 해석하는 것도 금지하고 유효 K의 경험 보정으로 라벨링한다.

프로젝트의 현재 권고 순서는 (1) 식별 가능한 M1 및 측정, (2) 필요 시 적은 파라미터로 물리적 기구 추가, (3) 독립 데이터가 충분한 경우에만 제한적 ML. 이 분야의 최신 방법을 구현하는 것 자체가 우선 목표는 아니다.

### 7.2 통계적 예측구간을 분리 검증에 추가

Angelopoulos & Bates (2023), Foundations and Trends in Machine Learning 16(4), 494–591, Conformal Prediction: A Gentle Introduction, https://doi.org/10.1561/2200000101 ; 공개 원문 https://arxiv.org/abs/2107.07511 . 관측 단위의 교환가능성을 전제로 훈련과 별도 교정 표본으로 분포 자유 예측구간을 구성할 수 있다. 본 연구의 응용 정의는 다음과 같다.

$$
s_i=|h_i-\hat h_i|\ [\mathrm{nm}],\quad
k=\left\lceil(n_{\rm cal}+1)(1-\alpha)\right\rceil,\quad
q=s_{(k)},\quad
\mathcal C(x)=[\hat h(x)-q,\hat h(x)+q].
$$

h_i, 예측 ĥ_i [nm], n_cal은 독립 교정 웨이퍼 또는 독립 run의 수, α는 목표 비포함 확률, q [nm]는 오름차순 점수 분위수이다. k>n_cal이면 무한 구간을 포함하는 보수적 정의를 사용한다. 예를 들어 α=0.05, n_cal=19이면 k=19이고, 18이면 k=19로 유한 점수 분위수를 얻지 못한다(이 식의 대수적 결과이지 권장 CVD 실험 횟수가 아님). 예측구간의 교환가능성 기반 주변적 coverage와 공정 사용 목적상 허용오차는 전혀 다른 개념이다.

Jonkers, Van Wallendael, Duchateau & Van Hoecke (2024), Proceedings of the Thirteenth Symposium on Conformal and Probabilistic Prediction with Applications, PMLR 230, 406–423, https://proceedings.mlr.press/v230/jonkers24a.html 는 covariate shift에서 가중 predictive system을 다루지만 일부 이론 타당성은 conjecture를 포함한다. 새로운 챔버가 입력 분포뿐 아니라 조건부 성장기구까지 바꾸면 단순 재가중으로 해결되지 않는다. 따라서 기존 장치의 랜덤 웨이퍼 분할 외에 temperature level, flow regime, lot, chamber, 표면 상태를 단위로 하는 group hold-out을 사용한다. 실제 교환가능한 검증 단위 수와 별도 교정 표본: not found.

### 7.3 공급 최적화는 검증과 분리한 경영과학 문제

Sagmeister 등의 별도 최적화 실험은 conversion, space–time yield, E-factor를 비교하여 하나의 지표로 환원되지 않는 목적을 다룬다. https://doi.org/10.1039/D3RE00243H . Zhang, Cui, Lyu & Sun (2024), Chemical Engineering Science, 119667, Integrated process design and self-optimizing control: A probabilistic approach는 증류 공정에서 chance-constrained 최적화로 신뢰도와 비용을 연결한다. https://doi.org/10.1016/j.ces.2023.119667 . Pappas, Diangelakis & Pistikopoulos (2023), AIChE Journal 69(10), e18172는 강건 최적화를 통한 명시적 MPC를 연구한다. https://doi.org/10.1002/aic.18172 .

우리의 최적화 예(검증된 운전 영역 안에서만 실행하는 오프라인 시뮬레이션):

$$
\min_{u_{0:H-1}} C=c_P N_{P,in}+c_E E_{\rm use}+c_t t_{\rm process}+c_{\rm scrap}\,\mathbb E[N_{\rm reject}]
$$

$$
\Pr(h_{\min}\le \bar h(t_H)\le h_{\max},\
U_h\le U_{\max},\ \eta_w\ge\eta_{\min})\ge1-\alpha_{\rm risk}.
$$

u는 입력 이력, H는 제어구간 수, c_P [통화/mol], c_E [통화/J], c_t [통화/s], c_scrap [통화/불량 wafer], E_use [J], t_process [s], N_reject [wafer], C [통화], h의 한계 [nm], U_h는 사전에 정의한 막 불균일도(예: nm), η_w와 α_risk는 무차원이다. 합격품 1장당 전구체 몰수 = 총 투입 mol / 합격 웨이퍼 장수이며 0장에는 정의하지 않는다. 공급 효율을 최대화해도 막질·생산량이 감소하면 비용 최적이 아닐 수 있다(목적함수의 수학적 의미). α_risk와 원가·제품 사양의 실제 값: not found. 확률 가정이 미검증이면 확률 제약을 만족했다고 주장하지 않고, 범위 시나리오 비교 또는 명시적 불확실성 집합을 사용한다. 최적화 결과는 검증 데이터로 간주하지 않는다.

## 8. 독립 held-out 검증: 공개 곡선 도전과 실제 새 실험을 구분 (e)

### 8.1 의료기기 분야의 context of use와 사전 계약

FDA, Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions, 2023년 11월 최종 지침, docket FDA-2021-D-0980, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . 위험에 비례한 물리 기반 모델 신뢰성 평가의 지침이다. 이 방식은 모델이 어떤 결정에 사용되며 잘못된 결정의 결과가 얼마나 큰지를 명시하도록 하는 방법론적 선례이다. 우리 공장의 FDA 규제 적용을 뜻하지 않는다.

[프로젝트 제안] 용도별 증거 등급을 구분한다. 게임상 재료 소모의 근사 추정과 레시피 변경·실물 생산 품질 의사결정에 같은 합격 계약을 적용하지 않는다. 장치의 독립 검증되지 않은 모델은 UI에 '예시 모델/실측 미검증'으로 표시한다. 아래 검증은 평균 두께, 공급 수율, 동적 응답의 각각 독립된 계약을 요구한다.

### 8.2 V-AD1: 공개 2026년 MTS 곡선으로 모델 영역 도전

공개 자료의 새로운 분할 제안이며 실제 블라인드 시험이 아니다. Dong 등의 Fig. 7에서 좌표를 추출할 데이터 담당자와 모델 담당자를 나누고, 모델 담당자는 각 조건의 관측 성장률을 받지 않는다. 모델을 보정한 뒤 제3자가 미공개 좌표와 대조한다. 원문 https://doi.org/10.1021/acsomega.6c00614 . 본 연구에서 좌표를 추출하지 않았고, 논문의 전체 E_app 표는 이미 읽었으므로 이 보고서 자체에 대해서는 회고적 조건 설계일 뿐이다.

| 항목 | 제안 계약 |
|---|---|
| 별도 프로파일 | cvd.mts_sic.coating.challenge.v1. SiH₄-Si와 계수 공유 금지 |
| 보정 조건 | 저온 영역의 T=1503.15, 1543.15 K에서 두 명목 MTS 유량(0.93/1.38 slm); 보정 데이터 원점과 기구 모델을 동결. 실제 두께 데이터 좌표 not found |
| 분리 검증 조건 | 1523.15 K의 양 유량 전체를 보정에서 제외; 1603.15와 1633.15 K는 고온 영역 도전으로 별도 표시 |
| 입력 history | 공개 실험의 일정 명목 조건 T_s, P=16 kPa, H₂ 14 slm, Ar 1 slm, MTS 두 수준; 노출은 안정화 후 시작. 실제 노출 길이와 온도·유량 이력 not found. 시간당 성장률 비교까지만 허용 |
| 예측량 | Fig. 7 축에 맞춘 성장률 [원문 축 단위 기록 후 μm/h 등 물리 단위로 통일]; ln r을 비교할 경우 기준률 r₀로 나눈 ln(r/r₀), 무차원 |
| 비교 | e_r=r_pred-r_obs [μm/h], 절대오차와 영역별 부호, high-T 기울기 부호; 측정/추출 표준불확도 포함 |
| 판정 | 공개 좌표·축 단위·불확도 미확보 때문에 현재 INCONCLUSIVE; 고온은 반응 모형 승격 여부의 도전으로 별도 표시 |

이 분할은 보정 범위 내부의 새로운 온도 수준과 고온 외삽을 구분한다. 보정점 수가 너무 적어 개별 k_s와 k_g의 추정에 필요한 독립 정보가 확보되었다고 볼 수 없다. V-AD1은 단순 성장률 상관의 도전이며 원소 사용 효율 또는 동적 M1 검증이 아니다. 추가 독립 자료 필요.

### 8.3 V-AD2: 신규 실란 공정의 동적·동일 총 공급량 비교 — 사전 등록안

실제 목표는 시간 이력과 같은 총 공급량의 서로 다른 순서가 막 두께, 배출 및 잔류 재고에 미치는 영향을 예측하는 것이다. 이는 기존 보고서의 일정 조건 held-out과 다른 실험이다. 근거 방법: Sagmeister et al., 2023 https://doi.org/10.1039/D3RE00243H ; ICH Q13 2022/2023 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products ; FDA 2023 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

실험 조건은 실제 운전 지시가 아니라 **가상의 벤치마크 입력 정의**이다. 실제 시험의 레시피, 허가된 운전 범위, 실측 장비 및 화학물질 안전은 독립 운영자가 확정해야 한다. 가상의 기준 F₀>0 [mol/s]와 기준 기판 온도 T₀ [K], 전체 압력 P₀ [Pa]는 이미 별도 검증된 내부 영역에서 정한다고 가정한다. 실제 대상 장치의 독립 검증된 값은 not found이므로 임의 수치로 안전을 주장하지 않는다.

| 입력 시간 구간 [s] | A: 일정 공급 | B: 낮음→높음 | C: 높음→낮음 |
|---|---:|---:|---:|
| 0–150 | F₀ | 0.8 F₀ | 1.2 F₀ |
| 150–300 | F₀ | 1.2 F₀ | 0.8 F₀ |
| 300 이후 별도 관측 종료 t_end | F_P=0 | F_P=0 | F_P=0 |

세 입력 모두 300 F₀ mol의 동일 전구체 dose를 가지며 T_s=T₀, P=P₀ 명목값이다. 150/300초, ±20%와 동일 dose는 보고서가 선정한 테스트 정의이지 문헌의 권장 물리 공정값이 아니다. 필요 시 총유량과 입구 분압이 변동하지 않도록 하는 별도의 두 실험군으로 구분한다. 전구체를 변화시키면서 총유량과 분압을 동시에 고정한다고 가정할 수 없으므로, B/C 시험에서는 실제 F_tot(t), p_in(t), T_s(t), P(t)를 관측 입력으로 사용한다. F₀의 ±20% 범위가 검증된 창을 벗어나면 크기를 축소하거나 수행하지 않는다.

- 초기 상태: 동일한 검증된 표면 전처리 및 벽 상태, 기존 두께, 실제 가스 재고/관측 필터. 준비되지 않은 경우 비교 불가. 순서 효과 평가에는 wafer/lot 블록에서 A/B/C 무작위 배치, 독립 반복이 필요.
- 훈련: 별도 정상·tracer·전달 및 표면 식별 실험만. A/B/C 신규 웨이퍼 관측은 모델 버전/계수 선택에 사용하지 않는다.
- 봉인 입력: 명령 시계열과 계측 시계열, 시간 동기 정보, 유량의 기준 상태 및 조성, 기판 면적, 막 밀도, 장치 버전, 모델 상태 및 파라미터 hash. 계측 입력을 개봉해 예측 생성한 뒤 관측 출력은 봉인 유지.
- 출력: h̄(t_end) [nm], 별도 시점 h(t) [nm] 가능 시, 배출 원소 누적 mol, 가스 잔류 mol, 제품 원소 mol, η_w [%]. A/B/C 차이의 부호와 크기도 예측한다. 동일 dose는 동일 성장량을 보장하지 않는다. 다만 단순 선형 M1이 모든 공급을 처리한 뒤 같은 누적량을 예측하는 조건에서도 시간 응답, 유출 시계열 및 종료 시점 재고는 별도 비교할 수 있다.
- 사전 허용오차: 실제 두께 관리 공차와 모델 의사결정 요구에서 T_use [nm]를 도출하고 예측 결과를 보기 전 계약에 포함한다. η의 허용오차는 percentage point, 출구 시계열 허용은 mol/s 또는 농도 단위, 시간 지연 허용은 s로 정한다. 구체 공정 스펙과 장비 불확도는 not found이므로 합격률을 임의 설정하지 않는다.
- 반복 수: 파일럿 반복에서 얻은 변동 및 최소 검출 효과, 차이의 상관, 요구 검정력을 근거로 독립 wafer 수를 정한다. 위치별 다수 측정점을 독립 wafer 수로 세지 않는다. 반복 수 계산에 필요한 분산 및 최소 실용 효과는 not found.
- 실행 후 재적합을 했으면 독립 자료를 다시 수집하고 이전 V-AD2는 개발 자료로 이동한다.

오차 정의: $e_j=h_{{\rm pred},j}-h_{{\rm obs},j}$ [nm], MAE=Σ|e|/n, RMSE=√(Σe²/n), n은 독립 wafer 또는 독립 run 수이다. 순서 효과 대비는 $\Delta_{BC}=\bar h_B-\bar h_C$ [nm], 효과 오차는 $\Delta_{BC,\rm pred}-\Delta_{BC,\rm obs}$ [nm]. 상관된 A/B/C 블록의 차이 분산은 $\mathrm{Var}(B-C)=\mathrm{Var}(B)+\mathrm{Var}(C)-2\mathrm{Cov}(B,C)$이다(직접 대수적 정의). 모델 편향 및 시간 오차를 각자 보고한다.

합격 규칙의 제안: 주요 출력 j의 모델 비교 불확도 $U_j$ [각 출력과 동일 단위] 및 사용 목적 허용오차 $T_{{use},j}$를 사전에 배정한다. $|e_j|+U_j\le T_{{use},j}$면 해당 점 PASS, $|e_j|-U_j>T_{{use},j}$면 FAIL, 그 사이는 INCONCLUSIVE. 이 규칙은 프로젝트 설계 선택이지 FDA에서 CVD에 의무화한 규칙이 아니다. 불확도/필수 입력/허용오차 미확보 시 INCONCLUSIVE. 모든 주요 출력이 충족되어야 해당 용도와 선언 범위에 한해 합격. 실제 실험 관측 및 수치 결과: not found(실행하지 않음).

### 8.4 V-AD3: 이산시간 계산 검증의 해석적 합성 benchmark

이 사례는 외부 물리 실험 검증이 아니라 구현 코드 검증이다. 별도 재고 모델에 대해 고정 입력 $F$ [mol/s], 손실률 $\lambda>0$ [s⁻¹], 기상 재고 n [mol], $a_w$ [s⁻¹]인 표면 소비율 상수($a_w\le\lambda$)를 두면

$$
\dot n=F-\lambda n,\quad
n(t)=F/\lambda+(n_0-F/\lambda)e^{-\lambda t},
$$

$$
N_w(t)=a_w\left[\frac{F}{\lambda}t+\frac{n_0-F/\lambda}{\lambda}(1-e^{-\lambda t})\right].
$$

합성 값: n₀=0 mol, F=1×10⁻⁶ mol/s, λ=0.1 s⁻¹, a_w=0.02 s⁻¹, t=10 s. 계산상 n(10)=6.3212056×10⁻⁶ mol, N_w(10)=7.3575888×10⁻⁷ mol, 나머지 비제품 유출/손실 2.9430355×10⁻⁶ mol. 초기+유입 1×10⁻⁵ mol와 합계가 일치한다. 값은 테스트용 가정과 해석식의 산술 결과이지 CVD 실측 계수가 아니다. 기준값의 마지막 자리는 표시 반올림에 따라 달라진다.

이때 실제 이산 구현은 단일 10초 적분, 5초×2, 1초×10, 중간 상태 save/restore가 동일 입력 history에서 해석 기준에 대해 각각 수치 오차 예산 내인지 판정한다. 시간 변화 입력에서는 변화 사건마다 구간을 나누고 n, N_w 및 유출을 모두 전달한다. 수치 허용치는 실제 구현 정밀도와 전체 물리 오차 예산에서 사전 배정한다. 실제 엔진 코드 시험은 수행하지 않았다. 수치 성공과 실제 계수 타당성은 분리한다. 이 검증 구분은 FDA 위험 기반 신뢰성 접근의 방법론과 일치하는 설계 제안이다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

## 9. 연구 라이브러리에 추가할 것과 도입 순서

이전 보고서의 프로파일과 별도 표준 출처를 유지한 상태에서, 다음 필드와 게이트를 보완한다(제안).

| 새 구조 | 필수 필드 |
|---|---|
| parameter-evidence | 물리량 ID, SI 단위, 추정식, 고정된 표준상태/기하/재료, direct measurement / independently inferred / jointly fitted / assumed, 동일 자료 여부, 원문 URL·그림/표, uncertainty/covariance, 유효 조건 |
| experiment-design | 목적(model discrimination / parameter precision / validation), 입력 변화, 독립 관측, rank 및 profile likelihood 결과, 승인된 영역 |
| observation-model | 관측 위치, 센서 ID, 교정, 표본 빈도와 지연, 측정/모형/수치 불확도, 검열 처리, 원시 관측·조정값 분리 |
| regime-map | 화학계·챔버·표면·T/P/flow·조성의 범위, Da·혼합/체류 정보, 구조 선택, 미지원 영역, extrapolation flags |
| validation-contract | 사용 목적, 위험, 보정/교정/검증/도전 데이터 ID, 그룹 분할, hash, 예측 봉인, error units, tolerance 근거, 독립성, verdict |
| material-ledger | 원소별 공급, 배출, 잔류, 제품, 벽, 기타; 총량과 구간별량; 제품 밀도·품질 상태; 측정 불폐합과 계산 잔차 분리 |

우선순위(제안): P0은 구조적 식별성 검사·단위·원소 보존 및 계산 검증, P1은 독립 센서와 RTD 및 반응-전달 분리 실험, P2는 공개 MTS 곡선 및 CVI 구배 데이터의 별도 프로파일 등록·분리 검증, P3은 실제 용도별 검증을 통과한 모델의 비용·효율 최적화이다. 회색상자 ML 및 확률적 제어는 데이터와 모델의 신뢰성이 확보된 후 검토한다. 근거: https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1039/D3RE00156C ; https://doi.org/10.1021/acsaenm.5c00519 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

## 10. 조사 한계 및 근거 판정

- 기존 일반 보고서를 GitHub master에서 직접 읽고, 사용 출처 목록과 4–5절의 데이터·계수 출처를 대조했다. 일반 조사의 출처를 새 출처인 것처럼 재사용하지 않았다.
- 공개 HTML 원문을 열어 확인한 주요 자료는 Sagmeister 2023, Villaverde 2025, Huo 2026, FDA 2023, Angelopoulos & Bates 공개 원문이다. 일부 RSC 및 ACS와 PMC의 직접 열람은 403/캡차/캐시 오류였고, 그 경우 검색에서 제공된 학술지 또는 기관의 본문 색인·표·초록 범위만 사용했다. PDF 원문은 직접 열어 분석하지 않았으며 공개 그림 및 SI의 시각 대조/원시 좌표 추출은 미실시이다. 따라서 모든 원시 시계열과 계측 불확도를 확보했다고 주장하지 않는다.
- 이번 검색에서 실란-Si RTCVD의 동일 장치·기판에 대한 k_s(T,p), k_g(Q,T,P), 양자의 공분산, 독립 실시간 두께·분압·유량·제품/벽/배기 수지의 공개 완전 데이터는 not found. 신형 CVD 장치의 동일 조건 물리 계수 값으로 다른 재료의 계수를 대체하지 않는다.
- SiC의 최근 연구는 반응·전달·고온 열역학 영역의 구분과 CVI의 식별성 보완에 대한 조건부 증거이다. 수치 계수의 직접 전이, 역반응 속도와 표면 열조건에 대한 일반 결론은 not found. 실제 원시 성장률 좌표와 장비별 추적 불확도도 not found.
- 산업 연구의 최적화·머신러닝 결과는 사례별 결과이다. 해당 연구를 TAKT의 제어 정책 또는 제조 품질 예측의 우월성 증명으로 사용하지 않는다. 시험의 가상 시간, 공급 이력, 합격 판정 로직, 순서 및 프로파일 이름은 본 보고서의 설계 선택이다. 실물 시험과 엔진 실행은 하지 않았다.
- 참고 자료의 수치 외에 본 보고서의 계산 예와 수학적 반례는 독립 도출 또는 가상 값이다. 계측 불확도 없는 문헌 성장률을 실제 검증 합격으로 승격하지 않았다.

## 11. 최종 권고 매핑 — 이 관점에서 우리 사례의 무엇을 바꾸는가

| 변경 ID | 우리 시스템에 바꿀 점 | 출처 URL 및 증거 성격 |
|---|---|---|
| AD01 | 성장률 적합 전에 k_s/k_g의 구조적 식별성을 검사하고, 식별 안 되면 K만 저장 | Wieland et al. 2021 https://doi.org/10.1016/j.coisb.2021.03.005 ; Villaverde 2025 https://doi.org/10.1007/s11538-025-01415-3 |
| AD02 | 모델 판별·계수 정밀화 실험을 분리, 입력과 센서를 정보량/프로파일 우도로 설계 | Pankajakshan et al. 2023 https://doi.org/10.1039/D3RE00156C ; Wang et al. 2024 https://doi.org/10.1016/B978-0-443-28824-1.50581-0 |
| AD03 | 정상 성장률 외 동적 이력, RTD, 체류·배출의 분리 관측 | Sagmeister et al. 2023 https://doi.org/10.1039/D3RE00243H ; ICH Q13 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products |
| AD04 | 깊이별 막 두께를 추가하여 반응성을 구별, 재료별 coefficient profile 유지 | Shima et al. 2025 https://doi.org/10.1021/acsaenm.5c00519 |
| AD05 | 2026년 두 유량의 SiC 성장곡선을 별도 도전으로 등록, 고온 역전 영역에서는 단순 M1 외삽 금지 | Dong et al. 2026 https://doi.org/10.1021/acsomega.6c00614 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13216975/ |
| AD06 | 두께·성장률 외 막 밀도·조성·균일성·품질을 별도 지표로 검증 | Huo et al. 2026 https://doi.org/10.1038/s41598-025-34258-y |
| AD07 | 원소 수지의 gross error를 확인하고 raw/reconciled 데이터를 분리, 공급 효율 분모 기록 | Zhang et al. 2021 https://doi.org/10.1016/j.compchemeng.2021.107503 |
| AD08 | 모델/용도/그룹별 분리 검증 및 사전 허용오차 계약. 자료 부족은 INCONCLUSIVE | FDA 2023 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| AD09 | 충분한 독립 교정 표본이 있을 때만 통계적 예측구간, 챔버 이동 시 분포 변화 검토 | Angelopoulos & Bates 2023 https://arxiv.org/abs/2107.07511 ; Jonkers et al. 2024 https://proceedings.mlr.press/v230/jonkers24a.html |
| AD10 | 하이브리드 모델은 보존식을 유지하는 보조 역할, 검증된 영역에서만 비용·품질·효율의 강건 최적화 | Sangoi et al. 2024 https://doi.org/10.1016/j.compchemeng.2024.108752 ; Zhang et al. 2024 https://doi.org/10.1016/j.ces.2023.119667 |
