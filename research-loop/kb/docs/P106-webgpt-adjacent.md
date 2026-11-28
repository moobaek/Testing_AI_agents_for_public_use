---
id: P106-webgpt-adjacent
question_id: P106
domain: common-engine
source: webgpt-adjacent
title: 재순환 건조의 시간 가변 급기 조건 시험
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 급기 수분 두 경계에서만 후보를 판정
---
# P106 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P106 — 순환 건조의 시간변화 습도 전파: 이웃 산업의 동적 추적, 계측, 보존형 제어에서 무엇을 이전할 것인가

- 조사일: 2026-11-29 (KST).
- 조사 관점: 제약 연속 제조, 건물 HVAC·건축 재료, 상수도 수질 수송, 계측학, 시스템 식별·최적제어·물리 제약 학습의 2021–2026년 발전과 적용 한계. 구판의 중요한 선례는 연도 표시.
- 선행 보고서 확인: master의 research-loop/results/P106/webgpt.md (blob SHA 62807a00302b9e961e1cb9b6792858dc7b7a4af3), https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P106/webgpt.md . 보존식·ASHRAE·건조 실험·Modelica 연결·기본 혼합+FIFO 합성 시험은 이미 조사되어 있다. 여기서는 그 결론을 재조사하지 않고 검증의 확장과 인접 분야의 독립 근거를 다룬다.
- 증거 표기: **확립**(정의·보존식·명시적 수학적 유도), **실측**(출처 장치와 조건에 한정된 실험), **방법**(제안·소프트웨어·가이드의 방법론), **제한적**(초록만 확인, 또는 시뮬레이션 사례), **not found**(이 조사에서 해당 증거 미확보). 프로젝트 적용 제안 및 합성 시험 수치는 문헌 실측값과 별개이다.

## 0. 결론: 단순히 시변 RH를 전달하는 문제가 아니다

이웃 분야에서 얻은 추가 결론은 다음과 같다.

1. **혼합/운송 모델의 운전범위별 식별**: 제약 제조에서는 혼합기마다 체류시간 분포(RTD)를 측정하고 유량·교반 조건을 바꾸어 적합한 모델을 하류의 실제 품질 측정과 비교한다. FDA/ICH Q13은 과도 외란의 크기뿐 아니라 지속 및 반복에 따른 영향을 다룬다. 순환 건조에서도 CAD 길이로 얻은 지연만 고정하지 않고 공기 유량·재순환 분기별 응답을 확인해야 한다. 제약의 분체 계수 자체는 건조 기체에 이전할 수 없다. https://doi.org/10.3390/pharmaceutics14020355 ; https://www.ema.europa.eu/en/documents/scientific-guideline/ich-guideline-q13-continuous-manufacturing-drug-substances-and-drug-products-step-5_en.pdf
2. **느린 습도 응답을 무조건 큰 공기 체적으로 표현하지 않는다.** 건물 에너지 모델의 EMPD는 표면·심부에 저장되는 물을 공기와 구분한다. 벽면/단열재/덕트 내 흡·방습이 무시되지 않는 경우 이 구조를 선택 가능하게 만든다. 주기적 건물 사용 조건의 침투깊이·재료계수는 순수 건조 과도에 자동 적용하지 않는다. https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/effective-moisture-penetration-depth-empd.html
3. **모델의 복잡도는 결정이 틀리는 비용으로 정당화한다.** 2024년 주택 현장 MPC 비교에서 습도를 변화시키는 모델은 평균적인 비용 절감에서는 단순 모델과 비슷했으나 전력 제약 위반의 지속시간과 크기를 줄였다. 건조 종료 함수율 및 최대 제품 온도처럼 제약 위반이 중요한 경우에 시간변화 모델의 가치가 커질 수 있다는 가설이며, 건조 공정의 수치적 효과는 not found. https://doi.org/10.1016/j.buildenv.2024.112093 ; https://arxiv.org/html/2407.01707v2
4. **공기 네트워크 알고리즘은 물질 장부를 가진 전송으로 구현한다.** 상수도 EPANET의 parcel 방식은 유량이 바뀌어도 이동한 물질량으로 수송을 처리하는 참고 사례다. 공기의 압축성/온도/수분을 그대로 적용할 수 없으므로 건공기 질량 좌표로 제한적으로 전이한다. https://github.com/USEPA/EPANET2.2/blob/master/User_Manual/docs/3_network_model.rst
5. **공개 추가 검증 데이터 발견**: Richter 등(2024)의 가문비나무 반복 습도 계단 시험은 재료 계수 별도 측정과 질량, 공기 경계, 온도, 흡탈착 이력 자료가 있다(CC BY 4.0). 습도 제어 장치와 순환 풍동을 사용하지만 공개 경계 습도는 센서 평균이며 제품 질량도 연속 측정이 아니다. 완전한 재순환 건조 루프의 step+ramp, 제품 질량, 분리된 복귀·공급 센서, 유량, 배수의 동기 원자료는 이번 추가 검색에서도 **not found**. https://doi.org/10.1016/j.dib.2024.110729 ; https://data.mendeley.com/datasets/dbfdm6sy6x/1

추천 구조는 기존 P106의 혼합 체적·보존형 운송·제품 수분 교환을 유지하면서, **(i) 독립 센서 응답 모델, (ii) 선택적 벽면 수분 저장, (iii) 운전범위별 RTD/질량 parcel, (iv) 시간변화 외란의 사전등록 시험 및 제약 기반 판정**을 추가하는 것이다. 독립 실험 정확도 0건이라는 현 상태를 올리는 근거는 아직 없다.

## 1. 관측 단위 및 의사결정 (a)

내부 02-COMMON-ENGINE-BRIEF.md의 2026-11-23 감사 기준: CAD/STEP에서 역할 식별, Modelica/FMUs 및 compact model 결합, 조건 탐색, 상태 복원을 지원한다. 순환 건조의 확인된 배관 범위는 평면 직관/단일 엘보/평면 연속 및 총 10 g/s 고정 조건이다. 공급 습도는 두 경계 시나리오, 시변 공급은 열린 항목이다. 자체평가 65/100, 측정 피드백 4/10, 독립 실험 정확도 채택 없음. 이는 내부 자료이지 외부 입증값이 아니다(공개 URL: not found). 질문의 운전 제약과 선행 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P106/webgpt.md 에 근거한 출발점이다.

### 1.1 시간변화 공급의 인과적 정의

'입구'는 외기 보충 포트, 혼합 이후 공급 포트, 제품 접촉 공기 포트 중 어느 위치인지 명시한다. 본 보고서의 외란은 외부 경계에서 실제 측정되는 습도비 W_f(t) [kg_w/kg_da]이다. W=m_v/m_da, m_v 수증기 질량[kg_w], m_da 건공기 질량[kg_da]. T[K]와 p[Pa]를 같이 기록해 RH를 W로 변환한다. 기준은 기존 보고서의 ASHRAE 2025 Fundamentals Ch.1 §§5–6 https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx 이다. 본 조사는 변환식의 반복보다 과도 상태 식별에 집중한다.

| 계약 항목 | 관측 단위 / 입력·출력 | 결정 시점 |
|---|---|---|
| 외란과 실제 명령 | 포트별 W,T,p, 건공기 유량 F[kg_da/s], 밸브·팬·가습·제습 명령과 실제 위치 | 제어 시점 이전 실측; 명령과 달리 실제 미래 습도는 미지 |
| 수송과 혼합 상태 | 구획별 건공기·수분 질량[kg], 배관 내 parcel 순서·잔량, 흐름 방향, 수분 교환 | 저장 복원 가능한 물리 상태 |
| 저장·부하 | 제품 물 M_p[kg_w], 건조 고형분 M_d[kg_d], 벽 물 B[kg_w], 응축수 및 배수 | 배치/장치 상태, 별도 저울·수집량·blank 실험 |
| 계측 상태 | 센서 ID, 위치, 시각, 교정, 지연·응답 시상수[s], 데이터 품질 | 물리 상태와 분리; 센서 출력은 지연된 관측 |
| 의사결정 출력 | 종료 X=M_p/M_d[kg_w/kg_d], 최대 제품 T[K], 종료시간[s], 열·팬 에너지[J], 제약 초과 | 동일 초기 상태와 외란 시나리오에서 후보별 |
| 통계 단위 | 하나의 독립 실행 전체(재료 lot·설정·습도 프로파일·벽 초기화) | 동일 실행의 수천 시점을 독립 실험으로 계산하지 않음 |

위 표는 프로젝트 계약 제안이다. 실제 사용 목적에 따라 미래 외란 예보를 입력할 수 있지만 미래 실측의 복귀 W를 읽고 결과를 예측하는 것은 순수한 전진 예측이 아니다. ICH Q13 §3.1.2, §3.1.5, Annex II의 측정 위치 및 관측주기와 체류시간 연결, BOPTEST의 제어점 인터페이스가 이 설계를 뒷받침한다. https://www.ema.europa.eu/en/documents/scientific-guideline/ich-guideline-q13-continuous-manufacturing-drug-substances-and-drug-products-step-5_en.pdf ; https://doi.org/10.1080/19401493.2021.1986574

**비교할 질문:** 어느 제어후보가 더 좋은가뿐 아니라, 독립 실측에서 (1) 입구 변화가 복귀에 도달하는 시각·분산, (2) 제품의 수분 제거가 복귀에 더해지는 양, (3) 벽/응축 등 저장과 제거의 분배, (4) 시변 공급에서 종료 수분/온도 제약이 유지되는지를 맞히는가이다. 실제 공정 허용오차 및 사전등록 기준값은 not found.

## 2. 이웃 분야의 방법과 지배식 (b)

### 2.1 제약 연속 제조: RTD의 커널을 품질 추적에 연결

**실측/방법.** Hurley, Tantuccio, Escotet-Espinoza, Flamm, Metzger(2022), Pharmaceutics 14(2),355, Development and Use of a Residence Time Distribution (RTD) Model Control Strategy for a Continuous Manufacturing Drug Product Pharmaceutical Process. §2.3: 총 질량 유량 15–90 kg/h에서 충격 시험, 두 혼합기 회전속도 각각 180–450 및 150–300 rpm. 지연을 포함한 직렬 탱크형 RTD 모델을 조건별로 적합하여 평균 체류시간과 운전 변수의 관계를 구했다. 상류 조성 측정으로 하류 API 농도를 예측하고 정제 assay와 대조했으며 저자들은 이 전략이 규제기관에서 수용되었다고 보고한다. 제약 분말의 rpm·유량을 우리 송풍 유량에 옮기지 않는다. 원문 https://doi.org/10.3390/pharmaceutics14020355 ; PubMed https://pubmed.ncbi.nlm.nih.gov/35214087/ ; 공개 저자 논문 PDF 사본 https://www.pharmaexcipients.com/wp-content/uploads/2022/07/Development-and-Use-of-a-Residence-Time-Distribution-RTD-Model-Control-Strategy-for-a-Continuous-Manufacturing-Drug-Product-Pharmaceutical-Process.pdf

**수학적 전이(유도).** 보존성 tracer, 정상 유동, 고정된 운전점에서 비반응성 물질의 RTD E_i(t) [s⁻¹]를 다음으로 정의한다.

$$
\int_0^\infty E_i(a)\,da=1,\qquad
W_{i,out}(t)=\int_0^\infty E_i(a) W_{i,in}(t-a)\,da.
$$

a는 age(체류 경과시간)[s]. 이때 출력 W는 건공기 기준 희석 수분 또는 수분이 저장·반응하지 않는 가상의 tracer로 해석한다. 직렬의 상호 독립 단일 통과 블록은 E_total=E_1*E_2*… 의 convolution으로 결합한다. 정유량 선형 분기의 혼합에서는 건공기 유량 비중에 따라 커널이 가중된다. 최초 기준 논문 Danckwerts(1953), Chemical Engineering Science 2,1–13 https://doi.org/10.1016/0009-2509(53)80001-1 는 선행 보고서와 중복되므로 여기서는 정의 근거로만 사용한다.

루프 재순환율 r=F_r/F, 총 F[kg_da/s], 단일 통과 전달함수 H(s)라 두고 혼합점 순간 통과, 선형 정유량, 반응과 물 저장원이 없는 경우:

$$
H_{closed}(s)= (1-r)H(s)\sum_{n=0}^{\infty} [rH(s)]^n,\quad 0\le r<1.
$$

혼합 이후 출력을 한 바퀴의 끝에서 읽는 구조에 대한 식이며, 측정 위치에 따라 H 인자가 바뀐다. 반복 통과 횟수 n의 가중치가 기하급수로 감소한다. 단일 통과 평균 체류시간 μ[s], 분산 σ²[s²]이라면 해당 단순 구조에서 K=n+1이 기하분포이고, 독립 동일 통과를 가정하여 전체 평균 μ/(1-r), 분산 σ²/(1-r)+r μ²/(1-r)². 이는 기하분포와 독립 합의 분산에서 유도한 분석식이며 재순환 건조 장치의 실측 계수가 아니다. r=1, 물 축적, 응축, 동적 유량에는 이 안정적인 외기 입력 전달함수를 그대로 사용할 수 없다.

**규제기관 사례에서 전이할 외란 검증.** ICH Q13 Step 5(EMA 2023, §3.1.2 및 Annex V Examples/Figures 5–8)는 분체 공급의 외란을 진폭·지속시간·빈도로 나누어 시험하는 예를 제공한다. 예시에서 +20%·40 s의 단발 유량 변화는 혼합 후 조성 허용범위 90–110% 이내인 반면, +20%·300 s는 범위를 초과한다. 짧은 +20%·40 s가 반복되어도 위반이 생기는 사례를 제시한다. 이것들은 가이드의 예시이지 순환 건조의 임계 진폭·시간이 아니다. https://www.ema.europa.eu/en/documents/scientific-guideline/ich-guideline-q13-continuous-manufacturing-drug-substances-and-drug-products-step-5_en.pdf ; 미국 FDA 최종 가이드 2023년 3월 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products

따라서 입력 W_f의 양 끝점만 검증해서는 반복 변화, 수분 저장, 목표 도달시점의 문제를 확인할 수 없다. 여기서 제안하는 외란의 좌표는 진폭 ΔW[kg_w/kg_da], 지속시간 d[s], 주기 P[s] 또는 빈도 f[Hz], 상승률 ΔW/d[kg_w/(kg_da s)], 초기 제품 X, 재순환율 r, F이다. 각 축의 실제 공정 허용범위는 not found. 반응/저장이 있는 W 자체를 inert tracer로 대체하려면 표면 수분 교환이 무시됨을 검증해야 한다. 독립 tracer 시험과 실제 수증기 시험을 분리한다.

추가 사례: Sánchez-Paternina, Martínez-Cartagena, Li, Scicolone, Singh, Lugo, Romañach, Muzzio, Román-Ospino(2022), International Journal of Pharmaceutics 611,121313은 조성 step-change와 in-line NIR, PLS/PCA를 이용한 원료 lot 전환 구간 식별 사례이다(초록 확인). 측정 위치별 외란 도착 및 완료 시간 추적을 공통 엔진의 증거로 기록하는 방법을 가져올 수 있으나 NIR 성능은 습도센서 성능이 아니다. https://doi.org/10.1016/j.ijpharm.2021.121313 ; https://pubmed.ncbi.nlm.nih.gov/34822965/

### 2.2 상수도 수질 수송: 물질량 parcel, 다중 시간간격, 방향 반전

**선례/방법.** EPA EPANET 2.2 User Manual, §3 Water Quality Simulation Model, Basic Transport는 관내 물의 이동 segment와 node에서의 혼합, 탱크 저장을 추적한다. 수질 시간간격은 유동 계산 시간간격보다 작을 수 있다. 흐름 방향 반전 시 segment 순서를 반대로 한다. https://github.com/USEPA/EPANET2.2/blob/master/User_Manual/docs/3_network_model.rst

고정 건공기 재고 M_{da,e}[kg_da]를 가지는 edge e의 정방향 물질 좌표 적용(본 연구 유도):

$$
\Delta m_{da}=\int_{t_k}^{t_{k+1}}F_e(t)\,dt,\quad
\Delta m_w=\sum_{j\in \mathrm{outgoing}} a_j W_j,\quad
0\le a_j\le m_{da,j},\quad \sum_j a_j=\Delta m_{da}.
$$

각 parcel j는 m_{da,j}[kg_da], W_j[kg_w/kg_da], 수분 질량 m_{da,j} W_j[kg_w]를 소유한다. 출구에서 정확히 Δm_da만큼 앞쪽 segment를 소비하고 입구에서는 새 물질을 추가한다. 이동 수분은 실제 segment의 농도와 질량의 곱으로 계산한다. 노드의 완전 혼합 W_mix=ΣΔm_w/ΣΔm_da. 전체 수분 장부의 동일 edge 유출 및 유입은 동일 flux로 반영한다. 정지 상태에서는 Δm_da=0이고 강제 시간 경과 FIFO pop을 하지 않는다. Δm_da가 관 전체 재고보다 크거나 여러 edge를 통과하면 substep/event로 도착시각을 해소해야 한다. 역류는 단순히 양수 F를 대입하지 않고 방향 및 node 역할을 갱신한다. 가변 온도·압력으로 건공기 재고가 달라지거나 기체 압축성이 중요하면 별도의 저장 방정식이 필요하다. 상수도 물의 비압축성 가정을 기체에 직접 이전할 수 없다.

**실패 선례.** Davis, Janke, Taxon(2018), Drinking Water Engineering and Science 11,25–47, Mass imbalances in EPANET water-quality simulations. 구 알고리즘에서 장시간 step 및 빠른 농도 변화에 따라 질량비가 10보다 크거나 0.1보다 작은 경우를 보고했다. 정의는 초기 tracer 질량 0이고 반응 없는 시험에서 (관·탱크 내 물질량+누적 유출)/누적 주입이다. 오류 경고 없음은 보존의 증명이 아니다. 논문은 event-driven 대안을 탐구한다. 이는 2018년 구 구현의 결과로 2.2 또는 현재 엔진이 동일하게 실패한다는 주장이 아니다. https://doi.org/10.5194/dwes-11-25-2018 ; https://dwes.copernicus.org/articles/11/25/2018/

프로젝트의 압력손실 계산을 바꾸지 않고 물질 이동 계층만 분리하는 것이 적합하다. 10 g/s가 습공기 총유량이면 F=ṁ_ma/(1+W)로 변환한다. 변화하는 유량과 가변 물성, 3D 엘보 상호작용은 별도 검증 항목이다. 직렬 혼합 상태에 추가한 event-driven 이동 알고리즘이 실제 FMU와 정합되는지, 최적 substep, 성능 속도 향상은 not found.

### 2.3 HVAC·건축 물리: 공기와 고체의 수분 저장을 분리

**방법(검증된 소프트웨어 문서의 모델 구조).** EnergyPlus 24.2 Engineering Reference, Moisture Predictor-Corrector는 공기 습도비의 변화에 내부 잠열 수분원, 침기, 공급, 다중 구역 유동, 표면 교환을 포함한다. Effective Moisture Penetration Depth (EMPD) Model에서는 표면의 빠른 저장과 심부의 느린 저장을 별도 상태로 취급한다. https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/moisture-predictor-corrector.html ; https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/effective-moisture-penetration-depth-empd.html

EMPD에서 건조 재료의 등온선 u(φ)=aφ^b+cφ^d, u[kg_w/kg_d], φ[0–1]는 평형 RH, a,c[kg_w/kg_d], b,d 무차원 적합계수이다. 표면층의 대표 침투 깊이는 EnergyPlus 24.2 Input Output Reference, MaterialProperty:MoisturePenetrationDepth:Settings에서 다음 방식으로 추정한다.

$$
d_{surf}=\sqrt{\frac{\delta_{perm}p_{sat}P}{\rho_d(du/d\phi)\pi}}.
$$

δ_perm[kg_w/(m·s·Pa)]는 물 투과도, p_sat[Pa]는 포화압력, P[s]는 특성 주기, ρ_d[kg_d/m³]는 건조 밀도. 차원은 m. 문서에서 건물 일주기 기본 가정은 24 h=86400 s, 계산에 사용하는 주기는 안정성 목적상 time step의 4배보다 작지 않도록 한다. 이 수치는 건조기 물리 특성이 아니라 해당 건물 모델의 입력/수치 지침이다. https://bigladdersoftware.com/epx/docs/24-2/input-output-reference/group-surface-construction-elements.html

**순환 건조에 적용한 독자 축약식**: W_c는 접촉 공기 습도비, W_b는 벽과 평형인 가상의 습도비, B[kg_w]는 벽 저장량, C_b=dB_eq/dW[kg_da]는 작동점 주위의 등가 용량, k_b[kg_da/s]는 수분비 차에 대한 물질 전달 conductance이다.

$$
S_b=k_b(W_c-W_b),\quad B=B_*+C_b(W_b-W_*),
\qquad C_b\dot W_b=S_b.
$$

$$
M_c\dot W_c=F(W_s-W_c)+E_p-C-S_b,\qquad \dot M_p=-E_p.
$$

M_c[kg_da] 공기 저장, F[kg_da/s], E_p[kg_w/s] 제품 증발(흡습이면 음), C[kg_w/s] 별도 제거, S_b[kg_w/s] 공기에서 벽으로 가는 물. 벽 내부 2개 상태가 필요한 경우 S_12=k_12(W_{b1}-W_{b2})를 b1에서 빼고 b2에 넣는다. 양의 C_b,k_b의 국소 선형 모델이며 흡탈착 이력, 온도·수분에 따른 C_b, 표면 응축·액상 이동에서는 적절한 비선형 상태가 필요하다.

기준식의 주파수 해석(유도): 작은 섭동에서 W_b(s)=k_b W_c(s)/(C_b s+k_b). 공기에서 벽으로 가는 순 유속은 S_b(s)=s C_b W_c(s)/(1+s C_b/k_b). 따라서 벽을 단순한 추가 공기 질량 C_b로 취급하는 근사는 |s C_b/k_b|≪1에서만 성립하고, 고주파에서는 교환이 제한된다. 하나의 유효 체적으로 계단에 맞추어도 빠른 반복 외란에서는 위상과 진폭이 달라질 수 있다. 뒤의 §6에서 계산으로 보인다. EMPD 구조의 참고 근거는 위 문서, 식 자체는 본 연구 유도이며 장치 계수 범위는 not found.

**이전 불가 조건:** EMPD의 주기 동안 순수분 변화가 0이라는 기본 가정을 단조 건조 종료에 사용하지 않는다. 벽에서 순탈착 또는 흡착이 계속될 수 있고 실제 제품 함수율의 변화가 목표량이기 때문이다. 단순 용량 증대는 구획별 저장량 및 제품 제거량을 직접 검증하는 경우에는 부적합할 수 있다. 공기 저장+제품만으로 blank 및 부하 시험이 충족되면 벽 모델을 끈 상태를 유지한다. 근거: EnergyPlus 24.2 EMPD Overview/Description 및 Moisture Predictor-Corrector 마지막 모형 선택 절, 위 두 URL.

### 2.4 계측학: 센서 자체의 위상과 장치 지연의 식별

NIST Christopher W. Meyer 담당, Dynamic Humidity Measurements with the Hybrid Humidity Generator (2021-05-11 작성, 2024-03-28 갱신)는 40 L 시험 체적에 최대 150 L/min의 공기 공급을 사용하는 표준 습도 발생 장치를 설명한다. 목적 중 하나가 센서 시간응답 측정이다. https://www.nist.gov/laboratories/tools-instruments/dynamic-humidity-measurements-hybrid-humidity-generator

해당 체적/최대유량을 이상 완전혼합 체류시간으로 계산하면 40/150 min=16 s이다. 이는 발생기 실측 시상수나 센서 시상수가 아닌 단순 계산값으로, 장치 내부의 실제 RTD와 센서 응답이 필요하다. NIST의 최대 유량 및 체적을 우리 소형 덕트에 적용하지 않는다.

**관측기 제안**: 센서의 작은 변화에 1차 근사, 별도 시간 지연 d_s[s], 바이어스 b_s[kg_w/kg_da], τ_s>0[s], 잡음 ε의 다음 모델을 사용한다.

$$
\tau_s\dot y_s=W_{true}(t-d_s)-y_s,\qquad z_s=y_s+b_s+\epsilon_s.
$$

센서가 실제 RH를 측정하는 경우 그 센서의 원래 단위(RH 분율)와 T,p 시간응답을 먼저 적용한 후 W로 계산할 수 있으며, 선형 W 센서 근사는 온도/압력이 안정된 국소 조건에서만 사용한다. 모델 출력과 실제 센서값을 비교할 때 물리 모델에 계측기 모델을 직렬 연결한다. 분리 측정 없이 식별하면 관측 전달함수 G_obs=G_sensor G_process이므로 1차 pole 두 개의 순서를 바꾸어도 동일 G_obs이다. 센서의 느린 응답을 배관 지연 또는 제품 수분부하로 오인할 수 있는 수학적 이유다. 독립 표준 입력에서 τ_s,d_s,b_s를 구하고 장치 시험에서는 동결한다. 실제 우리 센서의 응답계수 및 온도별 범위는 not found. NIST 사례가 독립 실험의 근거이다.

2025년 KRISS의 Kim, Lee, Choi, Kim, Kim, Choi, Lee, Meteorological Applications 32(5), e70097, Evaluating Calibration Uncertainty and Response Time of RS41 Humidity Sensors Under a Ventilation Speed of 5 m s−1도 계측 조건을 특정한 사례이다(출판사 메타데이터 확인, 본문 403으로 상세 수치 not found). 라디오존데와 고온 건조 공기 센서의 성능은 같다고 가정할 수 없다. https://doi.org/10.1002/met.70097

### 2.5 시스템 식별·운용 최적화: 모델 선택을 제약 위반과 연결

**실측 근거.** Pergantis, Dhillon, Reyes Premer, Lee, Ziviani, Kircher(2024), Building and Environment 266,112093, Humidity-aware model predictive control for residential air conditioning: A field study, §5.4–5.5 Table 1, §6.1. 주택 한 곳의 현장 제어 시험에서 시간변화 잠열 부하를 포함한 latent MPC와 일정 sensible heat ratio를 가정한 sensible MPC를 비교했다. https://doi.org/10.1016/j.buildenv.2024.112093 ; 저자 공개 원고 https://arxiv.org/html/2407.01707v2

| 제어 목적 | 일정 습도 효과 모델 | 시변 습도 효과 모델 |
|---|---:|---:|
| 비용 절감용 MPC 시험기간 | 10일 | 14일 |
| 비용 절감용 날씨 정규화 에너지 [kWh/°C] | 2.32 | 2.34 |
| 피크 제한용 시험기간 | 7일 | 7일 |
| 피크 제한용 날씨 정규화 에너지 [kWh/°C] | 2.96 | 3.01 |
| 피크 제한 위반 평균 지속 [min/day] | 54 | 11 |
| 위반일 때 평균 초과전력 [kW] | 0.8 | 0.3 |

분모의 정의는 원고 Eq.(8): 시간 간격 Δt[h], P_{kn}[kW]는 n번째 날 k시간의 전력, ΔT_n[°C]는 논문에 정의된 일별 실내외 온도 차이다. E_norm=Δt Σ_nΣ_{k=1}^{24} P_{kn}/Σ_n ΔT_n. 피크 제한은 오후 4–8시 구간. 저자들은 가정한 SHR 0.86 대비 실측 평균 0.79도 보고했다. 주택 한 곳과 기후, 서로 다른 시험 기간의 결과라 인과적 일반화 및 건조기의 절감률 추정은 불가. 위 표의 분모와 결과는 해당 원고의 Table 1 및 Eq.(8)에서 확인했으며 숫자는 반올림된 원문 수치이다.

이 사례로부터 얻는 본 연구의 목표식(제안)은, 제어 후보 a에 대해 동일 정보 집합 I_k와 외란 시나리오 ξ에서 다음을 비교하는 것이다.

$$
\min_a\ \mathbb E_\xi[J_{energy}(a,\xi)+J_{time}(a,\xi)]
\quad \mathrm{s.t.}\quad
\Pr_\xi[X_{end}>X_{lim}\ \lor\ \max_t T_p(t)>T_{lim}]\le \alpha.
$$

J는 동일 화폐 또는 일관된 무차원 가중 비용, X_lim[kg_w/kg_d], T_lim[K], α[0–1] 허용 위반 확률. 확률 분포 근거가 없으면 이 chance constraint를 보장했다고 쓰지 말고 명시 시나리오에서의 위반 여부만 기록한다. 최악 시나리오 및 분위수 제한도 별도 실험으로 평가 가능하다. 실제 분포·α·가중치는 not found. 모델 정확도가 목표에 미치는 영향을 별도 측정할 이유는 위 현장 MPC 논문에서 얻는다.

**최근 식별 실험 설계:** Lundh, Munusamy, Isaksson, Hjalmarsson, Pinnamaraju(2024), IFAC-PapersOnLine 58(14),409–415, Optimal design of sequential excitation for identification of multi-variable systems. 다중 입력을 순차적으로 자극하고 출력 범위와 주파수별 모델 정확도 조건하에서 실험 시간을 줄이는 multi-square 설계를 제안한다. 논문 초록상 효능은 시뮬레이션 사례로 제시됨. https://doi.org/10.1016/j.ifacol.2024.08.371 . 이를 따라 실제 건조기의 F, r, W_f, 히터 입력을 모두 동시에 바꾸지 않고, 제약을 지킨 빈 루프에서 먼저 각각의 영향을 식별한다. 다음에는 결합된 미학습 프로파일로 비교한다. 구체적인 안전 진폭과 실험 길이는 not found.

**국소 식별성 검사(제안)**: 모델 θ=(유효 체적, RTD 지연, 센서 응답, 벽 용량, 표면 전달계수, 제품 계수)에서 표준화 민감도 S_{ij}=(∂y_i/∂θ_j) s_j/u_i를 계산한다. s_j는 θ_j 스케일, u_i는 관측의 표준불확실성과 동일 단위이다. R은 표준화된 관측 오차 공분산이면 정보행렬 I=SᵀR⁻¹S. rank 부족, 작은 singular value, 큰 parameter correlation은 국소 식별이 불충분할 가능성을 표시한다. 적합 RMSE만으로 계수가 독립 측정되었다고 판정하지 않는다. 비선형 전역 식별성의 증명은 아니며 고정 임계값은 not found. Lundh 등과 Zhu, Yan, Zhu(2021), Journal of Process Control 106,122–129(폐루프 MPC 식별에서 입력 가중 전환과 데이터 정보성 문제; 초록 확인) https://doi.org/10.1016/j.jprocont.2021.08.018 을 실험 설계 참고로 삼았다.

### 2.6 기계학습: conserved state와 잔차의 구분

Hoedt, Kratzert, Klotz, Halmich, Holzleitner, Nearing, Hochreiter, Klambauer(2021), ICML 38, PMLR 139:4275–4286, MC-LSTM: Mass-Conserving LSTM은 저장량의 재분배를 신경망 구조에 포함해 수문 유출량, 산술, traffic 등에 적용한다. https://proceedings.mlr.press/v139/hoedt21a.html . Bertels & Willems(2023), Journal of Hydrology 619,129354는 운하의 보존성 염분 수송에 물/오염물질 보존형 PT-LSTM을 제안한다(출판사 초록 확인). https://doi.org/10.1016/j.jhydrol.2023.129354 . 두 연구의 정확도나 계수 범위를 습공기 루프에 대입하는 것은 불가.

본 엔진에 전이하는 독자 제안은 학습 모듈이 전체 수분을 직접 생성하는 대신 물리 포트의 미지 교환 flux 또는 비음수 분배 비율만 제안하도록 제한하는 것이다. 열과 유량에 대해 기존 solver가 계산하고 수분 source를 한 번만 반영한다.

$$
\mathbf m_{k+1}=P_k\mathbf m_k+\mathbf b_k-\mathbf o_k,\quad
P_{ij}\ge0,\quad \sum_i P_{ij}=1,
$$

m은 내부 물 상태[kg_w], P는 내부 이동 비율(열 합 1, 무차원), b/o는 외부 유입/유출량[kg_w]. 모든 상태 비음수, o는 실제 저장·유입 가능량 이내라는 제약 하에 1ᵀm_{k+1}−1ᵀm_k=1ᵀ(b−o)이다. 이는 보존형 분배를 나타내기 위한 본 보고서의 일반화이지 MC-LSTM 원 논문 수식의 복제가 아니다. 전달 계수 보정 k_b=k_b0 exp(g_θ(유량,T,X)) 같은 구조는 양의 계수를 유지할 수 있지만 열역학·포화·역흡착·외삽 검증을 자동으로 만족하지 않는다. 센서 고장 보정이나 모델 불일치의 잔차를 학습할 경우도 물 장부와 실험 정확도를 별도로 확인한다. 현 장치의 모델 학습량 및 개선 효과: not found.

## 3. 2021–2026년 동향과 이전 가능성 (c)

수치 범위는 각 논문/장치의 운전조건 또는 관측치일 뿐 범용 상수나 권장 tolerances가 아니다.

| 연도/출처 | 확인된 방법·수치(단위·조건) | 무엇을 이전할지 / 무엇은 불가 |
|---|---|---|
| 2021 Hoedt 등, ICML 38 | 보존형 학습 구조, 수문 벤치마크; 건조 수치 not found | 물질 재분배를 보존 제약으로 제한 / hydrology 정확도 전이 금지. https://proceedings.mlr.press/v139/hoedt21a.html |
| 2021 Blum 등, Journal of Building Performance Simulation 14 | Modelica emulator, baseline controller, 제어점 API, 공통 KPI | 동일 실행 환경에서 후보 비교 및 reset / emulator는 독립 실험 아님. https://doi.org/10.1080/19401493.2021.1986574 |
| 2022 Hurley 등, Pharmaceutics 14(2),355 | 분체 15–90 kg/h, impeller 180–450/150–300 rpm, 충격 RTD 실험 | 설계범위별 RTD 및 하류 독립 assay / 기체 관로 시상수 not found. https://doi.org/10.3390/pharmaceutics14020355 |
| 2023 ICH Q13(EMA/FDA) | Annex V의 예시 +20% 유량 외란 40 s·300 s, 조성 90–110%; 반복 외란 | 진폭·기간·빈도별 외란 envelope / 건조 습도 허용 기준은 not found. https://www.ema.europa.eu/en/documents/scientific-guideline/ich-guideline-q13-continuous-manufacturing-drug-substances-and-drug-products-step-5_en.pdf |
| 2023 Granderson 등, Scientific Data 10,342 | 시뮬레이션·실험실·현장 HVAC time series, fault ground truth | 검증용 데이터 provenance/센서 이름/상태 기록 / 개별 파일 물질수지 조건 확인 전 합격 금지. https://doi.org/10.1038/s41597-023-02197-w |
| 2024 Richter 등, Data in Brief 55,110729 | 가문비나무, 23°C, 72↔95% RH, 기류 0.3·1.0 m/s, β=0.0070·0.0135 m/s (별도 물 증발 실험) | 벽/다공질 재료의 계단 및 히스테리시스 시험 / 산업 제품 D_eff 등 전이 불가. https://doi.org/10.1016/j.dib.2024.110729 |
| 2024 Pergantis 등, Building and Environment 266,112093 | 피크 위반 54→11 min/day, 조건부 초과 0.8→0.3 kW, 평균 에너지 차이는 작음(§2.5) | 평균 오차와 제약 위험을 분리 / 공정 절감률 not found. https://doi.org/10.1016/j.buildenv.2024.112093 |
| 2025 Xia, Pan, Wang, Zhu, Song, Journal of Building Engineering 112560 | DX 온습도 hybrid model MPC, 저자가 28.6–36.8% 절감 보고(초록/하이라이트 수준, 정확한 시험 분모·조건 전문 미확인) | 물리·경험 모델 분리 개념만 이전 / 수치 적용 보류. https://doi.org/10.1016/j.jobe.2025.112560 |
| 2025 Vengurlekar, Ramesh, Ganesh, Journal of Building Engineering 113152 | 시나리오 기반 확률 MPC를 multiparametric programming으로 사전 계산, 주택 적용 제시(초록) | 불확실 외란과 제한된 온라인 계산량의 분리 / 건조 루프 실측 성능 not found. https://doi.org/10.1016/j.jobe.2025.113152 |
| 2026 Xia, Feng, Yang, Wang, Shu, Building Simulation 19,983–1006, 2026-05-23 | 2차 건물 수분 모델 + DX 경험 모델을 결합한 nonlinear MPC; 초록에서 humidity-control weight α=0.5 조건 온도전용 MPC 대비 에너지 최대 12.3% 감소 및 PMV −0.2~+0.2 보고 | 2차 수분 저장 모델의 동향, 목적별 선택 / 실제 장치 성능 또는 보편 절감률로 승격하지 않음(초록 수준). https://doi.org/10.1007/s12273-026-1401-8 |
| 2026 Xu, Fiorentini, Kokogiannakis, Energy and Buildings 359,117333 | sensible/latent 부하를 따로 다루는 hybrid radiant-convective cooling MPC, baseline PI 비교(출판사 초록/하이라이트) | 열·물 제약의 동시 제어 개념 / 건조 제품 질량·복귀 지연 not found. https://doi.org/10.1016/j.enbuild.2026.117333 |

개별 문헌에서 실제 우리 장치에 적용할 다음 수치는 **not found**: 유효 혼합체적 [m³], d(F,r) [s], RTD 분산 [s²], 수분 벽 저장 용량 [kg_da], 벽 conductance [kg_da/s], 센서 τ_s [s], 온도별 D_eff [m²/s], 건조 제품 k_m [m/s], 실제 누설·응축 [kg_w/s]. CAD와 기존 재료 어댑터가 제공하는 값은 출처와 적용 범위를 따로 등록한다.

## 4. 공개 검증 자료의 추가 발견과 공백 (d)

### 4.1 목재 흡탈착 계단응답 — 부분 검증에 가장 유용

Jan Richter, Kamil Staněk, Pavel Kopecký(2024), Data in Brief 55,110729, Data from the experiment of dynamic moisture transport in spruce wood under cyclic step-changes in relative humidity 72–95 %. 논문 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/ ; DOI https://doi.org/10.1016/j.dib.2024.110729 ; 데이터 Richter & Staněk(2024-05-24), version 1, Mendeley Data https://data.mendeley.com/datasets/dbfdm6sy6x/1 , DOI https://doi.org/10.17632/dbfdm6sy6x.1 . 논문과 데이터 모두 CC BY 4.0 명시 https://creativecommons.org/licenses/by/4.0/ . 저자·연도·DOI·수정 사항을 표시하고 원본 hash 및 분석 버전을 기록하는 방식으로 재사용 가능하다.

실험 및 제한(논문 §§3,4.1–4.8, Limitations):
- 순환 장치 내부 풍동에서 23°C, RH 72%와 95%를 반복 전환. 45일 시험. 1 mm 수준의 정밀한 산업 공정 데이터라는 주장은 하지 않는다. 시편의 수분 이동은 한 면을 열어 둔 1차원 방사/접선 방향으로 제한된다.
- 1.0 m/s에서 0.3 m/s로 기류 변경, 시편 두께 5 mm. 표면 물질전달 β의 별도 증류수 증발 시험에서 β=0.0135 및 0.0070 m/s(각 유속에 대응), 위치별 편차 최대 15%. 물의 기상 농도차를 이용하는 Fick 법칙형 β이며 특정 풍동 형상, 72% RH에서의 수치이다.
- 경계 온도/RH 및 선택 시편 저면 온도를 1분 간격 기록; 수동 저울 측정은 외부에서 이루어져 각 30–40 s 실험실 공기에 노출된다. 논문 §4.8의 질량 표준불확실성 ±3.4 mg, 확장불확실성 약 ±7 mg(약 95%), 함수율 확장불확실성 ±0.008 kg/kg(보고된 값의 약 4%). 단위와 관측 방법의 차이를 반영한다.
- 처음 3회의 충분히 긴 주기, 4번째 주기 팬 고장에 따른 실제 습도 이탈, 마지막 3회는 95% 16 h/72% 8 h의 짧은 반복. 약 4–5일에 평형 도달을 보고. 1032 h 질량 자료 누락. 실제 관측 경계를 사용하고 setpoint를 실측으로 대체하지 않는다.
- 공개 XLSX 설명은 시편 건량/치수, 질량/함수율, 온도차, 경계 조건, 등온선/히스테리시스 및 투과도 함수의 4개 본 시트+2개 부록 시트를 포함한다. 투과도 함수는 RH>70% 또는 해당 수분 범위로 제한한다. 본 조사에서는 데이터 저장소와 논문 설명을 직접 확인했지만 XLSX 실제 셀 다운로드/계산은 하지 않았다.
- 풍동 입출구 및 두 풍동의 센서 총 4개의 평균으로 공개 경계 조건이 구성되어 있다. 분리한 공급/복귀 파형과 각 유량, 배수 및 전체 루프 장부, 실제 ramp의 원시 입력은 not found. 고체의 과도 흡탈착과 독립 표면 계수 검증용이며 닫힌 건조 루프 시스템 검증으로 승격하지 않는다.

**전이 프로토콜(제안)**: 기존 porous drying 또는 벽면 adapter에 데이터의 실제 재료 파라미터·표면 노출 면적·관측 초기 상태를 넣고 긴 주기를 개발용으로, 마지막 짧은 반복 주기를 hold-out으로 고정한다. 4번째 팬 고장 기간은 별도의 disturbance hold-out으로 남긴다. 조건별 β를 측정값으로 사용하며 센서 평균값을 제품 접촉 경계로 사용한다. 질량 관측시점에만 오차를 계산하고 1032 h는 제외한다. 표면 β 및 재료 함수가 같은 기원의 별도 시편에서 측정됐다는 점은 제품 운동식의 분리 검증에 유리하지만 동일 원재료라 독립 산업 재료 검증은 아니다. 실제 분석 결과: not found.

### 4.2 데이터/벤치마크 후보별 증거 등급

| 자료와 접근 | 확인된 정보 | 가능한 시험 / 불가능한 시험 |
|---|---|---|
| Richter & Staněk 2024, Mendeley v1, CC BY 4.0 https://data.mendeley.com/datasets/dbfdm6sy6x/1 | 위 상세 실험, 실제 XLSX 셀 미확인 | 제품·벽 수분 모델 부분검증 / 분리 복귀 위상과 전체 수지 불가 |
| Granderson 등 2022 OEDI DOI https://doi.org/10.25984/1881324 ; 2023 논문 https://www.nature.com/articles/s41597-023-02197-w ; https://faultdetection.lbl.gov/data/ | 공개 CSV/의미 모델 TTL, 실제 RTU 및 실험실 AHU 사례와 EnergyPlus/Modelica 합성 사례 혼재. OEDI 페이지 CC 라이선스 표시; 자료별 링크 및 조건 재확인 필요. | 운전모드·센서 provenance 및 실측/합성 구분, 실제 파일에 supply/return W와 유량이 있으면 부분 검증. 이 조사에서 개별 CSV 열/정확한 humidity step/ramp 및 제품 질량은 not found. |
| Pergantis 등 2024 현장 HVAC 논문 https://arxiv.org/html/2407.01707v2 | 복귀 공기 습구온도 계측, 온습도 영향 제어 비교, 표/그림 공개 | 제약 성과 비교 및 센서 위치 차이 참고 / 전 기간의 제품 질량·외부 램프·동기 원시 데이터 및 재사용 라이선스 not found. |
| BOPTEST Blum 등 2021 https://ibpsa.github.io/project1-boptest/ ; https://www.energy.gov/cmei/buildings/boptest-building-operations-testing-framework | Modelica/FMI 기반 emulated plant, 표준 API 및 KPI | 후보 실행 공정성/제어점/reset/재현 시험 / 실험 정확도 증거 아님. 건조기용 완성 testcase 및 그 라이선스 not found. |
| NIST HHG 2021/2024 https://www.nist.gov/laboratories/tools-instruments/dynamic-humidity-measurements-hybrid-humidity-generator | 습도 동특성 교정 장치 설명 공개 | 센서 독립 응답 시험 설계 / 해당 건조 센서 원시값과 제품 질량 not found. |
| 전체 순환 건조기에서 외기 step와 ramp, 공급/복귀 센서, 제품 질량, 유량 및 응축수 동기 raw data | not found | 새 실험 또는 원자료 제공 협력 필요; 공개 논문 그래프의 재구성값을 독립 raw data로 표시하지 말 것. |

검색 범위는 기존 P106의 관련 건조기 데이터셋을 제외하고, 동적 건축 재료, HVAC 현장 제어 및 FDD, 습도 교정, 제약 RTD, 최근 습도 램프 gravimetric 자료의 영어 검색 및 일부 한국 자료를 포함했다. 확인 실패는 부재의 증명이 아니다.

## 5. 평가를 어떻게 바꿀 것인가 (e): 프로파일 홀드아웃 및 독립 closure

### 5.1 다단계 검증 계약

BOPTEST(Blum, Arroyo, Huang, Drgoňa, Jorissen, Walnum, Chen, Benne, Vrabie, Wetter, Helsen, 2021, Journal of Building Performance Simulation 14, https://doi.org/10.1080/19401493.2021.1986574 )는 동일 emulator의 표준 API와 내장 기준 제어, 공통 KPI를 통한 비교를 지원한다. DOE https://www.energy.gov/cmei/buildings/boptest-building-operations-testing-framework 에서도 명시한다. 모델-모델 벤치마크를 현실 실험과 혼동하지 않는 방식으로 다음 시험을 설계한다.

| 단계 | 개발/교정용 | 동결 후 평가용 | 필요한 구분 |
|---|---|---|---|
| S0 계측 | 표준 습도발생 장치 step, 온도/유속별 | 미학습 ramp/반대 방향 step | 센서 dynamics vs 장치 dynamics |
| S1 빈 관/빈 루프 | 비흡착 tracer pulse, 유량별 단일 통과/순환 | flow change, 저속, 방향 반전(지원 시), multi-pulse | 수송 RTD vs 혼합 vs 압력손실 |
| S2 빈 장치 습도 | blank 벽의 humidification/desorption, 질량 또는 독립 수지 | 반대 초기 벽 상태, 반복 습도 | 표면/심부 저장 vs 유효 체적 |
| S3 제품 부하 | 재료 독립 계수와 일부 step | 미학습 ramp, 다른 주기, 다른 초기 X 및 재순환율 | 제품 제거량/복귀/공기·벽·액상 장부 |
| S4 결정 | 사전 정의한 모델별 동일 후보·시간·계측 가능 정보 | 홀드아웃 외란·동일 시작 snapshot | 목표 초과 확률 또는 명시 시나리오 위반, 에너지·시간 |

근거: NIST HHG 위 URL, ICH Q13 §3.1.2/Annex V https://www.ema.europa.eu/en/documents/scientific-guideline/ich-guideline-q13-continuous-manufacturing-drug-substances-and-drug-products-step-5_en.pdf , Richter 등 https://doi.org/10.1016/j.dib.2024.110729 및 BOPTEST. 위 구체적 단계는 본 연구 제안이다.

비교 팔은 기존 보고서의 B0(무저장), B1(혼합), B2(혼합+지연) 이후 추가 팔 C0(기존 B2), Ceff(B2의 공기 유효 용량 확대), Cwall(B2+명시 벽 저장), C2wall(표면/심부), Cobs(센서 전진 관측기), 필요할 때 Cvar(질량 parcel 기반 시변 F). 모든 팔의 기계/제품 어댑터와 초기조건, 관측 마스크는 공통으로 유지한다. 벽 모델을 추가한 팔은 빈 장치에서 측정한 계수만 고정하고 hold-out 이후 재적합하지 않는다. 실제 엔진 실행 성적: not found.

### 5.2 지표와 판정

주기 입력, 동일 관측 시각 t_i[s]에서 입력 u_i=W_f(t_i), 출력 y_i=W_r(t_i), ω=2πf[rad/s], 복소단위 j:

$$
G(\omega)=\frac{\sum_i (y_i-\bar y)e^{-j\omega t_i}}{\sum_i(u_i-\bar u)e^{-j\omega t_i}},\qquad
\ell=-\arg(G)/\omega.
$$

위상 [rad], lag ℓ[s], 진폭비 |G|[무차원]. 정상 주기 구간의 정수 주기와 비영 입력에서 비교하고 phase wrapping은 가능한 물리 이동시간 및 다중 주파수로 풀어야 한다. step에서는 입력/출력의 실제 안정치 사이 중간점 교차 시간 차와 상승시간, ramp에서는 알려진 입력에 대한 구간 추적 오차와 지연(다중 프로파일)을 별도 보고한다. 정착되지 않는 경우 t50은 not defined. 두 지표는 이전 P106의 수학적 정의를 그대로 사용한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P106/webgpt.md

**질량 장부(경계·저장 독립 계측 강조)**:

$$
R_{phys}(t)=\Delta[A_{air}+B_{wall}+M_p+L_{liquid}]
-\int_0^t(F_f W_f-F_eW_e+H_{external}-C_{drain})\,d\xi .
$$

A_air, B_wall, M_p, L_liquid, R_phys는 kg_w. 배기 유량 F_e[kg_da/s], 배기 습도비 W_e[kg_w/kg_da], 외부 가습 H_external, 외부 배수 C_drain[kg_w/s]. 필요시 누설을 독립 경계 항으로 추가한다. 내부 재순환 유량 및 제품 증발은 동일 체적 내부 교환이므로 중복계상하지 않는다. 장부를 수치 상태로만 구성한 R_num은 수치 보존 여부, 계측 저장/배기/제품 값으로 만든 R_data는 관측의 일관성, 독립 측정과 예측의 조합 R_cross는 숨은 저장 모델의 적합성을 검사한다. R_data=0만으로 모델 검증을 했다고 할 수 없고, R_num=0만으로 실제 모델 정확성을 주장할 수도 없다. 물질수지 정의 및 검증 근거: 구 EPANET의 mass imbalance 연구 https://doi.org/10.5194/dwes-11-25-2018 ; 독립 blank correction 방법 https://doi.org/10.1016/j.dib.2024.110729 .

보고할 값: max_t |R|[g] 및 종료 R[g], 독립 실측으로 얻은 제품 순수분 제거량이 충분히 양수일 때에만 100|R_end|/|ΔM_p,meas|[%]; 빈 장치에서는 사전 정의한 외부 tracer 총 주입량 기준 또는 g만 보고한다. phase lag 오차 |ℓ_model−ℓ_obs|[s], 복귀 W RMSE[g_w/kg_da], 제품 종료 질량 오차[g], 제약 위반 시간[s] 및 위반 초과량의 시간 적분[예: K·s]. 계측 불확실성의 전파 및 판정 기준은 선행 P106의 GUM/ASME 방식을 따르고 실제 허용치의 수치는 not found. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

**반증 조건(사전 지정할 제안)**:
- 공통 baseline보다 hold-out의 위상, 질량·온도 제약 예측에서 개선되지 않거나 개선량이 측정 불확실성 안이면 추가 복잡도를 채택하지 않는다.
- 독립 센서 전달함수를 적용한 이후에도 빈 루프의 지연 및 RTD가 틀리면 벽/제품 계수로 그 오류를 흡수하지 말고 수송 모형을 수정한다.
- 유효 용량 방식이 phase를 맞추더라도 실제 벽 및 공기 저장과 제품 질량을 일관되게 설명하지 못하면 저장 분리를 요구한다. 반대로 명시 벽 모델이 blank 측정에서 지지되지 않으면 해당 장치에 벽 모듈을 강제하지 않는다.
- 미학습 ramp와 짧은 반복 변화에서 전진 예측이 실패하거나 미래 센서값을 읽어야만 성공하면 동적 예측 채택을 보류한다.
- 같은 프로파일에서 허용치가 다수일 때 유리한 지표만 선택하지 않는다. 독립 반복 batch 단위에서 개선량·불확실성을 함께 제시한다. 불확실성이 허용오차를 넘으면 합격이 아닌 판정 불능으로 기록한다.

## 6. 신규 실행 합성 시험: 유효 혼합체적 대 명시 벽 저장

선행 P106은 혼합+운송과 무저장 기준을 비교했다. 이번에는 두 후보가 모두 운송 지연과 혼합을 가지고도 벽의 동적 저장을 구별할 필요가 있는지 계산하였다. 실제 재료의 계수 또는 현장의 센서 측정값은 아니다. EnergyPlus의 별도 저장 구조 https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/effective-moisture-penetration-depth-empd.html 에서 착안해 선택한 가상의 fixture. 두 상태로 만든 reference와 후보가 동일 구조인 것은 의도된 소프트웨어 verification이며 독립 실험 validation은 아니다.

### 6.1 모델과 입력

고정 F=0.010 kg_da/s, r=0.6, 공급 체적 M_s=0.020 kg_da, 건조실 M_c=0.040 kg_da, return FIFO 지연 d=3 s. 제품의 국소 증발 E_p=k_p(W_eq−W_c), k_p=0.002 kg_da/s, W_eq=0.025 kg_w/kg_da. 초기 제품 물 0.1 kg. 등온 및 수분이 남는 짧은 기간의 테스트용이며 실제 W_eq의 함수율/온도 결합을 생략했다.

명시 벽 모델의 C_b=0.080 kg_da, k_b=0.004 kg_da/s(시상수 20 s)이며 W_b 상태에 대한 벽 물은 B=C_b W_b이다. 모두 연구자가 지정한 fixture이지 측정 추정값이 아니다. 공급/제품/복귀/벽은 §2.2 및 §2.3의 보존식으로 연결한다. Ceff는 벽 없는 동일 루프에 M_eff를 적합한다(탐색 범위 [M_c,M_c+2C_b], kg_da). 계단 입력에서 복귀 습도비 RMSE 제곱을 최소화해 M_eff=0.1060645904 kg_da를 얻었다. Cwall은 fixture의 실제 설정값을 그대로 사용했다(합성 시험에서만 독립 계수를 안다는 가정). 초기 W_f0=0.008, W_c0=[F(1−r)W_f0+k_pW_eq]/[F(1−r)+k_p], W_s0=(1−r)W_f0+rW_c0. 벽 W_b0=W_c0, FIFO 초기값 전부 W_c0.

| 프로파일 | W_f [kg_w/kg_da] | 역할 |
|---|---|---|
| step | 0.008→0.012 at t=10 s | Ceff 교정 |
| ramp | t=10–30 s 선형 상승 0.008→0.012 | 미학습 |
| sine | 0.008+0.002 sin(2πt/40 s) | 미학습, 120≤t<240 s에서 3주기 lag |

시간 240 s, 후보 Δt=0.1 s, reference Δt=0.01 s, 정수 FIFO 길이. 후보와 reference의 같은 2401개 시점 비교. numpy/scipy를 사용한 실제 실행 결과이다.

### 6.2 직접 실행 결과

| 입력 | 모델 | 복귀 RMSE [g_w/kg_da] | 종료 제품 물 오차 [g] | max abs(R_num) [g] | max abs(R_cross) [g] | sine lag [s] |
|---|---|---:|---:|---:|---:|---:|
| step | Ceff | 0.097572 | +0.012031 | 5.07e−13 | 0.036037 | — |
| step | Cwall | 0.000988 | −0.0000023 | 1.60e−13 | 0.000160 | — |
| ramp | Ceff | 0.089600 | +0.011684 | 2.44e−13 | 0.035701 | — |
| ramp | Cwall | 0.000386 | −0.000242 | 1.73e−13 | 0.000365 | — |
| sine | Ceff | 0.147822 | +0.002598 | 2.27e−13 | 0.010432 | 12.649175 |
| sine | Cwall | 0.001479 | +0.000045 | 2.40e−13 | 0.000342 | 9.924528 |
| sine | reference | 0 | 0 | — | — | 9.904277 |

R_cross는 합성 reference에서 독립 저장 측정의 대용으로 공급·챔버·FIFO 공기 저장량과 벽 저장량을 읽어 후보 제품 물 질량과 후보 외부 flux를 함께 사용한 잔차이다. reference는 실제 센서가 아니므로 이 차이를 실측 성능으로 표현하지 않는다. Ceff는 교정 step에서 적합했는데도 사인 lag가 reference보다 약 2.745 s 길고, Cwall은 약 0.0203 s 차이다. 두 후보의 내부 장부는 모두 거의 0이므로 수치 장부만 보면 우열을 판정할 수 없다. Cwall과 reference의 오차는 동일 가정 하의 이산화 차이이다. 벽에 수분이 없거나 벽 시상수가 프로파일보다 매우 짧으면 Ceff/C0의 상대 평가가 달라질 수 있다. 실제 공정에서 차이가 어느 정도인지 not found.

### 6.3 재현 코드(이번 대화에서 Python 실행, 단독 파일을 추가하지 않음)

~~~python
import numpy as np
from scipy.optimize import minimize_scalar

# Synthetic fixture only, not experimental parameter estimates.
F,r,Ms,Mc,d,kp,weq,K,kb,w0=.01,.6,.02,.04,3.,.002,.025,.08,.004,.008
c0=(F*(1-r)*w0+kp*weq)/(F*(1-r)+kp)
s0=(1-r)*w0+r*c0

def inp(t,case):
    if case=='step': return w0+.004*(t>=10)
    if case=='ramp': return w0+.004*np.clip((t-10)/20,0,1)
    return w0+.002*np.sin(2*np.pi*t/40)

def run(dt,case,wall=True,eff=Mc):
    t=np.arange(round(240/dt)+1)*dt
    u=inp(t,case)
    s,c,b,m=s0,c0,c0,.1
    q=np.full(round(d/dt),c0)
    j=0
    flux=0.
    rows=[]
    for i,v in enumerate(u):
        ret=q[j]
        A=Ms*s+(Mc if wall else eff)*c+F*dt*q.sum()
        B=K*b if wall else 0.
        rows.append((ret,m,A,B,flux,c))
        if i==len(u)-1:
            break
        E=kp*(weq-c)
        S=kb*(c-b) if wall else 0.
        flux+=dt*F*(1-r)*(v-ret)
        m-=dt*E
        sn=s+dt*F/Ms*((1-r)*v+r*ret-s)
        cn=c+dt/(Mc if wall else eff)*(F*(s-c)+E-S)
        b+=dt*S/K
        q[j]=c
        j=(j+1)%len(q)
        s,c=sn,cn
    return t,u,np.array(rows)

refs={case:run(.01,case)[2][::10]
      for case in ['step','ramp','sine']}
fit=minimize_scalar(
    lambda eff:np.mean(
        (run(.1,'step',False,eff)[2][:,0]-refs['step'][:,0])**2),
    bounds=(Mc,Mc+2*K),method='bounded',
    options={'xatol':1e-12}).x

def lag(t,u,y):
    a=(t>=120)&(t<240)
    z=np.exp(-2j*np.pi*t[a]/40)
    return -np.angle(
        np.sum((y[a]-y[a].mean())*z)/
        np.sum((u[a]-u[a].mean())*z))*40/(2*np.pi)

print('effective kg_da',fit)
for case,ref in refs.items():
    for name,wall,eff in [('effective',False,fit),('wall',True,Mc)]:
        t,u,x=run(.1,case,wall,eff)
        total=x[:,1]+x[:,2]+x[:,3]
        cross=x[:,1]+ref[:,2]+ref[:,3]
        res=total-total[0]-x[:,4]
        cres=cross-cross[0]-x[:,4]
        print(case,name,
              'rmse g/kg',1000*np.sqrt(np.mean((x[:,0]-ref[:,0])**2)),
              'mass error g',1000*(x[-1,1]-ref[-1,1]),
              'max residual g',1000*max(abs(res)),
              'cross residual g',1000*max(abs(cres)),
              'lag s',lag(t,u,x[:,0]) if case=='sine' else None)
    print('ref lag s',lag(t,u,ref[:,0]) if case=='sine' else None)
~~~

제약: 고정 유량, 정수 지연, 선형 등온 교환, 고정 평형 W_eq, 이상 계측. 향후 측정 전진 모델, 질량좌표 parcel, variable flow, heat/condensation, 실측 재료 데이터를 따로 실행해야 한다. 본 코드는 기존 프로젝트 소스/FMUs를 실행한 것이 아니다. 실험적 hold-out 결과 및 실제 수치 허용 범위는 not found.

## 7. 구현 제안, 확인 한계와 보류 사항

우선순위(본 연구 제안): (1) 센서 관측기와 물리 상태의 소유권 분리, (2) 배관 edge별 건공기/수분의 동일 flux를 유지하고 snapshot에 parcel/잔량을 저장, (3) 빈 장치에서 RTD 및 벽면 blank 시험으로 파라미터 분리, (4) 목재 공개 데이터로 제품/벽 adapter만 부분 검증, (5) 실제 건조 장치에서 step/ramp/반복 입력과 제품 질량/공급·복귀/배기/유량/응축수를 동기 기록, (6) 동일 초기상태 및 외란으로 후보 제약 성과 평가, (7) 학습이나 MPC는 물리 상태와 검증 지표가 먼저 안정된 경우에만 확대. 기존 엔진의 고정유량 지원을 넘어서는 압축성/역류/3D 혼합의 자동 지원으로 표시하지 않는다. 이 순서는 ICH Q13, EPANET, NIST, EnergyPlus, BOPTEST에서 전이한 설계 제안이다(각 URL은 최종 표에 명시).

조사 제약을 명시한다. GitHub 원문을 읽어 중복을 확인했다. 웹에서 논문·기관 문서·공개 데이터 레코드를 탐색했고 2024 목재 전문, EnergyPlus HTML 매뉴얼, Pergantis 저자 원고, ICH EMA 가이드 PDF(8쪽 screenshot 성공), EPA 매뉴얼 HTML, Davis 논문 전문, BOPTEST 기관 자료 등을 확인했다. Hurley의 MDPI 429 및 PMC CAPTCHA를 공개 PDF 사본의 텍스트와 PubMed로 보완했다(PDF 화면은 cache miss); ICH Annex V의 42쪽 화면 조회 역시 cache miss라 해당 예시 숫자는 PDF 본문에서 확인했다. 일부 2025–26 출판사 본문 403/접근제한으로 초록 수준으로만 반영했다. 표의 최근 동향은 선택한 사례이지 체계적 문헌고찰의 완전한 목록이 아니다. 공개 XLSX/CSV의 원시 셀을 읽어 실험 검증을 실행하지 않았고, 완전한 루프 자료도 not found이다. 외부 실험 계수의 일반 범위·프로젝트 허용오차는 not found. §6은 연구자가 설정한 합성 모델만 실행한 결과이며 실제 장치·프로젝트 코드는 검증하지 않았다. 따라서 성숙도 65/100 및 독립 정확도 0건을 재판정하지 않는다.

## 8. 이 관점이 우리 경우에 바꾸는 것 → 근거

| 우리 경우에 바뀌는 권고 | 판정 | 근거 원문 URL |
|---|---|---|
| CAD 지연만 쓰지 말고 유량·분기별 inert tracer RTD와 하류 독립 관측으로 범위 등록 | 채택 후보 | https://doi.org/10.3390/pharmaceutics14020355 ; https://www.ema.europa.eu/en/documents/scientific-guideline/ich-guideline-q13-continuous-manufacturing-drug-substances-and-drug-products-step-5_en.pdf |
| 입력의 양 끝점뿐 아니라 진폭·지속·반복 빈도와 운전조건을 독립 hold-out으로 시험 | 채택 | https://www.ema.europa.eu/en/documents/scientific-guideline/ich-guideline-q13-continuous-manufacturing-drug-substances-and-drug-products-step-5_en.pdf ; https://doi.org/10.1016/j.ifacol.2024.08.371 |
| 유량 변화에 대비한 건공기 질량 parcel과 단일 flux·전역 보존 검사 | 조건부 채택, 가변 물성 검증 보류 | https://github.com/USEPA/EPANET2.2/blob/master/User_Manual/docs/3_network_model.rst ; https://doi.org/10.5194/dwes-11-25-2018 |
| 벽 저장과 유효 공기 체적의 구별, 빠른/느린 수분 저장 모듈을 선택 가능하게 | 조건부, blank로 판단 | https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/effective-moisture-penetration-depth-empd.html ; https://doi.org/10.1016/j.dib.2024.110729 |
| 습도센서 시간응답을 독립 교정하고 위치·시각·관측 상태를 분리 | 채택 후보 | https://www.nist.gov/laboratories/tools-instruments/dynamic-humidity-measurements-hybrid-humidity-generator ; https://doi.org/10.1002/met.70097 |
| 새로운 공개 목재 계단 데이터로 재료·표면 모델만 부분 검증하고 완전 루프 실험은 별도 확보 | 자료 확보, 완전 루프 not found | https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; https://doi.org/10.1016/j.dib.2024.110729 |
| 동일 snapshot, 제어점 API, 독립 실험과 emulator 구분, 센서 provenance | 채택 후보 | https://doi.org/10.1080/19401493.2021.1986574 ; https://doi.org/10.1038/s41597-023-02197-w |
| 평균 RMSE·에너지와 종료 함수율/최대 온도의 제약 위반을 구분하여 모델 복잡도 결정 | 채택(판정 설계) | https://doi.org/10.1016/j.buildenv.2024.112093 ; https://arxiv.org/html/2407.01707v2 ; https://doi.org/10.1007/s12273-026-1401-8 |
| 학습은 보존형 이동/교환량 또는 계수 보정에 한정하고 새 외란 성능을 검증 | 후순위, 건조 실측 성능 not found | https://proceedings.mlr.press/v139/hoedt21a.html ; https://doi.org/10.1016/j.jhydrol.2023.129354 |
