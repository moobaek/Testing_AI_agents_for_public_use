---
id: S104-webgpt-adjacent
question_id: S104
domain: semiconductor-processes
source: webgpt-adjacent
title: 현상 속도와 패턴 잔막 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — RESIST_DEVELOP 행의 공정 모델·실측 연결 한계
---
# S104 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S104 심화 연구 보고서 — 이웃 산업의 박막 용해·침식·가상계측에서 배우는 포토레지스트 현상 축약 모델

조사일: 2026-11-29. 조사 범위: 2021–2026년의 고분자 계측, 제약 박막, 반도체 CMP, 동적 모델 식별, 실험 최적화 및 모델 신뢰도 평가. 2018년 이전·이후의 기초 사례는 최근 연구를 해석하거나 공개 대리 시험을 정의하는 데 필요한 경우에만 포함하였다.

## 0. 결론: 속도식을 더 복잡하게 하기 전에 관측과 식별을 분리한다

기존 일반 조사(S104/webgpt.md, master, 확인 blob b4c3ce7b6029b699a7c4534db49c4f2254e41350: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S104/webgpt.md)는 Mack 이동 경계식, APEX-E 실험 계수, SEMI 체크리스트 및 과거 공개 그림을 상세히 검토했다. 이 보고서는 같은 문헌과 설명을 재작성하지 않고 다른 분야에서 무엇을 가져올지를 다룬다.

**채택 제안: 기존의 건조 고분자 등가 잔막 이동 경계 모델을 유지하되, (1) 계측 관측 방정식, (2) 선택적으로 활성화하는 용매 흡수 상태, (3) 계수 식별 실험 설계, (4) 사용 목적별 검증 증거, (5) 물리 모델과 구별된 wafer-to-wafer 가상계측을 추가한다.** 새로운 계수를 추정할 근거가 없으면 표면 억제·팽윤 상태를 동시에 자유 적합하지 않는다.

| 분야 | 새로 가져올 것 | 가져오지 말아야 할 것 | 근거 |
|---|---|---|---|
| 고분자 PMMA/ZEP, EUV/EB | 화학 상태 독립 측정과 용해/팽윤 레짐 분류 | 유기 현상액 계수를 DUV CAR/TMAH에 대입 | Konda et al. 2022, 2024: https://doi.org/10.2494/photopolymer.35.1 ; https://doi.org/10.2494/photopolymer.37.81 |
| 제약 필름 | 젖음·팽윤·침식의 별도 관측, 독립 배치 실험 | μm 규모 정제의 기공률과 수송 계수 이식 | Dong et al. 2023, https://doi.org/10.1016/j.ijpharm.2022.122456 ; Ma et al. 2024, https://doi.org/10.1016/j.jconrel.2024.07.037 |
| 고분자 QCM-D | 물리 상태와 센서 응답 분리, 질량·점탄성 교차 확인 | Hz를 무조건 nm로 환산 | Easley et al. 2022, https://doi.org/10.1002/pol.20210324 |
| CMP 가상계측 | 물리 잔차 보정, 시간 순서 검증, 불확도 기반 표본 추출 | CMP 재료 제거 계수, 성능 숫자 전용 | Rahman et al. 2024, https://doi.org/10.1109/ICPHM61352.2024.10627679 ; Han et al. 2025, https://doi.org/10.1109/TSM.2025.3531920 |
| 약동학·수리생물학 | profile likelihood와 최소 충분 실험, 모델 구별용 자극 | 생물 계수나 생리학적 시간 척도 전용 | Gevertz & Kareva 2024, https://doi.org/10.1038/s41540-023-00325-1 ; Liu et al. 2026, https://doi.org/10.1016/j.mbs.2026.109710 |
| 제약·의료기기 품질 | 측정법 적합성 및 용도·위험별 모델 신뢰도 | 의료 규정을 반도체 의무 표준으로 간주 | ICH Q2(R2)/Q14 2023–2024, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q14-analytical-procedure-development ; FDA 2023, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |

**현재 판정:** 축약 모델의 구조와 수치 구현은 제안할 수 있지만, 실제 TAKT의 레지스트 제품명·막 두께·노광/PEB 이력·현상액 조성·기능 허용 오차가 미제공이다. 목표 양성 DUV CAR의 동일 재료 노광/비노광 h(t) 원시 수치와 측정 불확도, 독립 표면 억제 및 팽윤 계수의 세트, 실제 held-out 합격 결과는 모두 not found. 최근 연구에서 발견한 PMMA의 노광/비노광 QCM 시간곡선은 추가 공개 증거이나 목표 DUV 실측 검증을 대체할 수 없다.

### 0.1 범위와 근거 구분

- [확립] 특정 실험에서 관찰된 결과, 질량보존 또는 정의.
- [관행] 해당 분야에서 권장·사용하는 방법, 가이드라인 또는 모델링 절차.
- [논쟁/조건부] 해석이 재료·장비·관측 모델에 의존하거나 다른 조건에 일반화되지 않는 결과.
- [제안] 여기서 유도하거나 설계한 식·시험·판정. 발표 논문의 원식 또는 실측 숫자와 구분한다.
- [not found] 이번 일반 웹 검색에서 발견·확인하지 못한 항목. 없다는 증명은 아니다.

TAKT의 12공정 흐름에서 노광과 현상은 분리된 공정이다. 공통 물리 엔진은 공정 어댑터에 물성, 초기·경계 조건, 실측 검증 자료를 두는 구조라는 프로젝트 설명을 전제로 했다. 양성 DUV CAR 수계 현상은 기존 조사에서의 설계 가정을 유지한다. PMMA, ZEP, 제약 코팅은 방법론 검증용 이웃 분야이며 새로운 생산용 레지스트 기본값이 아니다. 현상 시간은 물리 초(s)로 저장하며 제조 물류의 이벤트 틱과 동일할 필요가 없다. [제안]

## 1. 공정 경계와 계측: 제약의 다중 관측 및 고분자 QCM-D에서 얻은 교훈 (질문 a)

### 1.1 코팅을 녹이는 동안 관찰되는 것은 하나의 두께가 아니다

Dong, Nassar, Friend, Teckoe, Zeitler(2023), International Journal of Pharmaceutics 630, 122456은 용해성 제약 코팅의 수분 이동을 THz 펄스 영상으로 관찰하고 건조막 특성 및 종료 후 X선 마이크로 CT와 비교했다. 코팅 두께 약 30–250 μm, 코어 기공률 10/20/30%에서 젖음과 계면 변화가 구별되었다. 일부 얇은 코팅에서 코어로 액체가 침투한 뒤에도 폴리머 층이 남았다. 따라서 투과 또는 젖음의 완료가 물질 제거의 완료를 보장하지 않는다(해당 실험에 한정). 논문 §2.2–2.4, §3.1, §4.5.2, Fig. 4–6, 8, 15: https://doi.org/10.1016/j.ijpharm.2022.122456 ; https://www.sciencedirect.com/science/article/pii/S0378517322010110.

Ma, Powell, Nassar, Teckoe, Markl, Zeitler(2024), Journal of Controlled Release 373, 533–546은 같은 종류의 질문을 THz와 OCT로 연구했다. 연구용 코팅은 80–120 μm이고, 저자들은 녹는 고분자의 겔화가 정제 내부 모세관 액체 이동을 제약한다고 보고했다. 산업의 통상 두께에 가까운 30–40 μm 범위의 예측 가능성을 논의했지만, 반도체 나노미터 막을 검증한 것은 아니다. https://doi.org/10.1016/j.jconrel.2024.07.037 ; https://www.repository.cam.ac.uk/items/6d2867f8-f4a8-48a6-b685-c50ec049d8fc.

Barfoed, Pantazoglou, Untracht, Ezazi, Nielsen, Andersen(2025), International Journal of Pharmaceutics 685, 126201은 OCT로 약물 전달 박막의 굴절률·두께의 공간적 변화와 용해 동역학을 관찰하는 방법을 보고했다. 반도체에 필요한 nm 수준의 측정 불확도 및 DUV 현상액과 호환되는 장비 사양은 not found. 이식할 것은 상이한 물리량을 함께 관측하는 설계 원리다. https://doi.org/10.1016/j.ijpharm.2025.126201 ; https://pubmed.ncbi.nlm.nih.gov/41016587/.

[제안] S104에서 현상 직전 상태는 PAB/노광/PEB/대기 이력이 완료된 막, 현상 시작은 실제 액이 관측 지점에 접촉한 순간, 종료는 현상액이 효과적으로 제거되는 순간으로 정의한다. 린스 및 건조는 별도 이벤트이며 실제 현상 종료의 불확도를 기록한다. 출력은 dry polymer equivalent와 실제 측정 신호를 분리한다. 동일 웨이퍼의 대면적 노광 패치 e, 비노광 패치 u를 사용한다. 공간적으로 깊이 의존성이 큰 경우 화학 상태 z-프로파일을 사용하며 1D 중앙부 두께 모델이 CD·LER를 예측하지는 않는다.

| 변수 | 단위 및 조작적 정의 | 독립 확인·계측 제안 |
|---|---|---|
| E(x,y) | mJ/cm², wafer 면에서의 파장별 조사 에너지 적분 | 교정된 광량 측정; 설정값·실제값, 노광 패치 지도와 파장 기록 |
| m(z) 또는 x(z) | 무차원, 재료별 보호기 잔류율 또는 전환율 | CAR는 보호기 상태에 민감한 분광법을 재료별 교정; PMMA는 GPC의 분자량으로 대체 가능한 별도 family |
| c(t) | mol/L 또는 eq/L, 실제 현상액 농도와 시간 이력 | 조성·lot·희석·적정 및 온도 기록; 순수 TMAH 농도와 총 알칼리도 구분 |
| T(t) | K(계산), °C(기록) | bath/dispense 및 웨이퍼 접촉 온도 대리 측정의 교정 |
| t | s, 접액부터 종료; 린스 시간 별도 | 센서 타임스탬프와 공정 이벤트 동기화, 접촉 dead time 기록 |
| h0, h_dry | nm, 전·후 건조막 | 독립 타원계와 필요시 단차계, 같은 좌표 또는 matched coupon |
| h_wet | nm, 액중 물리 두께 | 액중 광학 모델이 검증된 계측; 굴절률 변화와 두께 분리 |
| Δf_n, ΔD_n | Hz, 무차원, QCM 고조파별 주파수·소산 변화 | 빈 센서 용액 기준, 온도 및 점도 변화, 기포와 drift 검사 |
| q_liq 또는 s | nm 등가 흡수 용매 두께 또는 무차원 체적비 | 독립 액중 광학 + 질량 관측으로만 추가 식별 |
| h_det | nm, 잔막 검출 한계 | 장비/기판별 detection limit와 정량한계; 영 두께와 구분 |

노광량 정의는 E=∫I_wafer(t)dt이며 I[mW/cm²], t[s]. 적정에 기반한 농도 예는 c_eq=N_acid(V_acid−V_blank)/V_sample [eq/L]로, V는 동일 부피 단위의 원액 환산값이다. 분광법의 실제 CAR 교정 자료와 목표 현상액 분석 불확도는 not found. 계측 계약은 기존 S104의 변수와 호환되도록 제안했으며, PMMA의 독립 GPC·광학 두께 실험 예는 Konda 2024 §2 https://www.jstage.jst.go.jp/article/photopolymer/37/1/37_81/_pdf ; 계측 관측 모델과 교정의 근거는 Easley 2022 https://doi.org/10.1002/pol.20210324 및 ICH Q2(R2) https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures.

### 1.2 QCM은 질량 센서이지 자동으로 잔막 두께 센서가 되는 것은 아니다

Easley, Ma, Eneh, Yun, Thakur, Lutkenhaus(온라인 2021, 권호 2022), Journal of Polymer Science 60(7), 1090–1107, §2.2 및 §3은 고분자 박막의 QCM-D 해석에서 강체 부하와 점탄성 부하를 구분하고 기포, 박리, 장비 drift 등을 별도 실험 문제로 다룬다. https://onlinelibrary.wiley.com/doi/full/10.1002/pol.20210324 ; https://doi.org/10.1002/pol.20210324.

[확립: 강체·얇은 균질 부하 가정에서의 Sauerbrey 관계] 단위 면적당 유효 질량 변화를 다음과 같이 표시한다.

$$ \Delta m_A=-C_q\,\Delta f_n/n. $$

Δm_A[kg/m²], C_q[kg/(m²·Hz)], Δf_n[Hz], n은 고조파 차수(무차원). 이 식은 빈 센서의 액 부하를 정정하고 작은 소산 변화 및 해당 가정이 적합할 때 사용하는 관측 방정식이다. 소산 변화가 커지면 Voigt 등 별도 모델을 비교한다. 서로 다른 고조파가 일관되지 않는 경우 단일 Hz→nm 변환을 중지한다. 실제 강체 막이고 밀도 ρ_p[kg/m³]가 알려져 있다면 Δh=Δm_A/ρ_p[m]를 얻는다. 그러나 액중 고분자에서는 물리적 막 두께 외 흡수 용매와 점탄성·액 부하가 영향을 줄 수 있다. 위 문헌 §2.2.1–2.2.2. QCM-D에서 관측 모델의 선택에 대한 보편 수치 기준 하나를 목표 CAR에 채택할 근거는 not found.

[제안] 간단한 관측 모형: h는 건조 고분자 등가 두께[nm], s는 잔류 고분자 건조 체적 대비 흡수 용매 체적비[무차원], q=h s[nm]는 용매 등가 두께. 면적 고정·체적 가산·균일 밀도라는 가정 아래

$$ h_{\rm wet}=h(1+s),\quad m_A=10^{-9} h(\rho_p+\rho_l s),\quad h_{\rm dry,obs}=h+b_{\rm dry}+\epsilon_{\rm dry}. $$

ρ_l은 용매 밀도[kg/m³], 10^-9는 nm→m, b와 ε는 관측 편향 및 오차[nm]. QCM의 Δm_A는 접액 기준 m_A(t)−m_A(0)에서 관측된다. 이 식은 점탄성 부하를 포함하지 않으므로 QCM-D에서 검토된 가정을 만족하는 구간에 한한다. 광학 두께는 굴절률 모델의 오차도 가진다. 두 관측에서 s가 식별되는 경우만 상태에 추가한다. 잔막 h가 0이 되면 q=0이고 s 자체는 더 이상 의미가 없다. 이 수식은 본 보고서에서 도출한 간략 관측 관계이며 특정 레지스트에서 실측 검증된 식은 아니다.

### 1.3 분석법의 적합성을 먼저 평가한다

제약 ICH Q2(R2)와 Q14는 2023년 ICH 합의 및 2024년 FDA 최종 가이던스로 분석법의 용도와 성능을 정하고 검증 계획 및 강건성을 평가하는 틀을 제공한다. Q14의 §5는 분석법 변수의 의도적 변동에 대한 강건성 및 여러 변수의 상호작용을 고려한 실험을 다룬다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q14-analytical-procedure-development ; https://www.ema.europa.eu/en/scientific-guidelines/ich-q14-analytical-procedure-development.

[제안] 분석법 목표(ATP)를 제조에 맞게 번안한다. 서로 다른 막 두께와 노광 수준에서 두께 범위, 정확도, 반복성, 장비 간 정밀도, 시간 해상도 및 검출한계가 미리 정의되어야 한다. 측정기가 h_dark의 미세한 손실을 정량화하지 못하면 관측값이 0인 것으로 입력하지 않는다. 분석법의 유효 범위와 공정 물리 모델의 유효 범위는 다른 필드로 저장한다. ICH를 반도체 규제 요구사항으로 채택하는 것이 아니라 실험 설계 원리만 이전한다.

## 2. 축약 물리 모델의 선택과 레짐 (질문 b)

### 2.1 기본 이동 경계와 표면 억제

기존 S104의 원식(C. A. Mack 1987, Journal of the Electrochemical Society 134, 148–152, Eq. 11–15)을 중복 검토하지 않고 인터페이스로 채택한다. https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf.

[제안] h=h0−z, z는 원래 표면으로부터 제거된 깊이[nm], h0는 현상 전 건조막[nm]. j∈{e,u} 별로

$$ R_B=R_{\rm dark}+(R_{\rm fast}-R_{\rm dark}) F(x),\qquad F(x)={(a+1)x^n\over a+x^n}, $$
$$ {dz\over dt}=R=R_B(x,c,T)\,f_s(z),\qquad f_s(z)=1-(1-r_s)\exp(-z/\lambda_s). $$

R_B, R_dark, R_fast, R[nm/s], x=1−m∈[0,1], a>0와 n>0은 무차원, r_s∈[0,1] 초기 표면/벌크 속도비, λ_s>0[nm] 표면 회복 길이. R_fast≥R_dark≥0. 이는 Mack 원식의 endpoint를 명시한 매개변수 규약이다. CAR에서 x는 독립 노광·PEB 모델 또는 재료별 보정 값이지 PMMA 분자량 그 자체가 아니다. 측정 근거 없이는 r_s=1인 벌크 모델로 축소하고, 표면 억제가 없다고 검증된 것으로 표시하지 않는다.

농도·온도에 대해 자료가 확보된 경우에만 국소 보정 예를 다음과 같이 제안한다.

$$ R_B(x,c,T)=R_{B,ref}(x)(c/c_{\rm ref})^\nu\exp\left[-{E_a\over R_g}\left({1\over T}-{1\over T_{\rm ref}}\right)\right]. $$

c와 c_ref는 같은 농도 단위, T 및 T_ref[K], ν 무차원, E_a[J/mol], R_g[J/(mol·K)]. 단일 반응 레짐, 양의 c 및 절대온도, 검증된 농도·온도 조합에서만 적용한다. 실제 E_a,ν가 노광 상태별로 달라질 수 있으므로 전 재료의 보편 계수로 등록하지 않는다. 기존 APEX-E 연구(1999 SPIE 3741, 148–160)는 조건별 속도 계수의 근거: https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf. 목표 재료의 독립 반응 활성화에너지와 농도지수는 not found.

### 2.2 제약의 이동 경계에서 얻은 두 상태 후보

Adrover, Varani, Paolicelli, Petralito, Di Muzio, Casadei, Tho(2018), Pharmaceutics 10(4), 222는 경구용 HPMC 필름에서 팽윤 경계와 침식 경계를 구분한 1D 이동 경계 모델과 여러 용출 장치를 비교했다. 최근의 THz/OCT 연구를 해석하는 기초 사례다. https://doi.org/10.3390/pharmaceutics10040222 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6320981/.

위 논문의 §3.1, Eq.3에는 용매 체적 분율 φ의 1D 방정식이 있다.

$$ \frac{\partial \phi}{\partial t}=\frac{\partial}{\partial y}\left[D_s(\phi)(1-\phi)\frac{\partial\phi}{\partial y}\right],\qquad b_g(t)<y<b_e(t). $$

y[m], t[s], φ 무차원, D_s[m²/s], b_g 및 b_e[m]는 각각 팽윤 및 침식 경계(원 논문의 R,S). 위 식만으로 경계의 운동 및 용해 flux가 완전히 정해지지 않는다. 원 논문에는 별도 경계 조건·침식 법칙이 있다. 이 구조를 반도체에 그대로 쓰기에는 별도의 φ, D_s, 계면 조건이 필요하다.

[제안] 대면적 박막의 이산 시간 엔진에서는 팽윤이 검출되고 독립 관측이 있을 때만 한 개의 추가 완화 상태 s를 활성화한다.

$$ \dot h=-R,\qquad \dot s=\frac{s_{\rm eq}(x,c,T)-s}{\tau_s(x,c,T)},\quad h>0. $$

s,s_eq≥0 무차원, τ_s>0[s]. s의 동역학을 균일 완화로 가정하며, 실제 용매 확산 PDE와의 동등성은 주장하지 않는다. R은 첫 버전에서 s와 독립이고 h에 대응하는 고분자 제거율이다. 팽윤이 용해율에 추가로 영향을 준다는 것을 검증할 수 있으면 R→R g(s,x)로 확장하되 g≥0이며 독립 자료 없이는 g를 적합하지 않는다. h=0에서는 제거율=0, 남은 용매 등가 체적=0으로 전환한다. 건조 중의 용매 방출은 공정 경계에서 별도 모델링하거나 dry endpoint 실측으로만 연결한다.

상수 입력 구간에서 s의 해석적 갱신은

$$ s_{k+1}=s_{{\rm eq},k}+(s_k-s_{{\rm eq},k})\exp(-\Delta t_k/\tau_{s,k}). $$

Δt[s]. h의 갱신은 비팽윤 M0의 경우 h_{k+1}=max(0,h_k−R_k Δt_k). 깊이 의존 R일 때는 실제 event 및 substep 또는 정확한 이동 경계 적분을 사용한다. 단순 Euler 절단은 clearance time을 정확히 잡아주지 않으므로 h가 h_det를 통과하는 시간을 별도로 구한다. [제안/수학적 유도]

$$ \dot h_{\rm wet}=-(1+s)R+h\,\dot s. $$

h_wet은 흡수에 의해 증가할 수 있지만 고분자 h는 증가하지 않는다. 처음 wet 두께가 증가했다고 음의 고분자 용해율을 기록하지 않는다. 이 분리는 Konda의 PMMA QCM 관찰과 제약의 다중 경계 연구가 동기이며, CAR의 실제 팽윤 상태 식별은 not found. https://doi.org/10.2494/photopolymer.37.81 ; https://doi.org/10.3390/pharmaceutics10040222.

### 2.3 반응 제한과 물질전달 제한의 구별

[제안] 표면에서 떨어져 나온 고분자의 단순 농도 구동 수송으로 표현할 수 있는 레짐에서만 두 직렬 저항의 대리 모델을 고려한다.

$$ J=k_s(C^*-C_i)=k_m(C_i-C_b),\qquad k_{\rm eff}=(1/k_s+1/k_m)^{-1}, $$
$$ J=k_{\rm eff}(C^*-C_b),\qquad R_{\rm tr}=10^9 J/\rho_p. $$

J[kg/(m²·s)], k_s,k_m[m/s], C*,C_i,C_b[kg/m³]는 각각 가정한 표면 평형·계면·벌크의 **용해 고분자** 농도, ρ_p[kg/m³], R_tr[nm/s]. 이때 농도는 현상액 OH⁻ 또는 TMAH 농도 c와 다른 물리량이다. C*≥C_b의 용해 조건에서만 사용하고, 표면 평형·직렬 선형 저항·준정상 경계 가정을 충족해야 한다. k_s/k_m이 작을 때 표면 제한, 클 때 외부 수송 제한에 가까워진다는 것은 위 식의 극한이다.

이웃 분야에서 흐름과 용매 침투가 박막 용해 과정에 영향을 준다는 근거: Adrover et al. 2018, https://doi.org/10.3390/pharmaceutics10040222 ; Dong et al. 2023, https://doi.org/10.1016/j.ijpharm.2022.122456 ; Konda et al. 2024 논문 §3, https://doi.org/10.2494/photopolymer.37.81. 위 직렬 저항식은 본 보고서의 가정 모형이며 해당 논문의 레지스트 원식이라는 뜻이 아니다. C* 또는 k_m을 측정하지 않은 채 M2에 추가하여 같은 h(t)로 모두 적합하는 것은 권장하지 않는다. 목표 CAR의 독립 k_s,k_m,C* 데이터는 not found.

[제안] 수송 확산 시간과 제거 시간의 비교 지표

$$ t_D=H^2/D,\quad t_R=H/R_{\rm SI},\quad \Pi=t_D/t_R=R_{\rm SI}H/D. $$

H[m], D[m²/s], R_SI[m/s], t_D,t_R[s], Π 무차원. H는 실제 침투 길이 척도이며 전막 두께로 놓는 것은 별도 가정이다. Π는 모델 선택의 탐색 지표이지 일반적인 개발 완료 기준이 아니다. D가 미지이면 계산 자체를 not found로 표시한다. 반응-수송·팽윤을 함께 고려하는 고분자 문헌에서 도출한 가설이며 보편 임계값은 not found.

### 2.4 레짐을 코드에 등록할 필요가 있다는 최근 반례

Konda, Yamamoto, Yoshitake, Kozawa(2022), Journal of Photopolymer Science and Technology 35(1), 1–7의 비교 연구는 분자량을 GPC로, 용해 거동을 QCM으로 조사했다. 2024년 같은 연구팀은 서로 다른 유기 현상액의 PMMA 거동을 용해만/팽윤+용해/팽윤만으로 분류했다. 초기 분자량보다 노광 후 분자량과 현상액 종류가 중요했다. 이 범위는 PMMA와 ZEP 계열에 한정된다. https://doi.org/10.2494/photopolymer.35.1 ; https://doi.org/10.2494/photopolymer.37.81.

또한 Kenane et al.(2024), Journal of Photopolymer Science and Technology 37(3), 257–262는 기상 현상으로 음성톤 금속산화물 EUV 레지스트의 비노광부를 제거하는 공정을 발표했다. https://doi.org/10.2494/photopolymer.37.257 ; https://www.jstage.jst.go.jp/article/photopolymer/37/3/37_257/_article/-char/en. [확립: 보고된 공정] 수계 액중 용해 모델을 이 종류에 사용하는 것은 모델 family 자체가 잘못되는 경우다. 최근 공정이 발전한다고 모든 경우를 하나의 식으로 통합할 수 있다는 증거는 아니다.

| family | 상태 및 출력 | 승인 조건 |
|---|---|---|
| A0 벌크 제거 | h, R_B lookup 또는 기존 Mack | 재료/레시피별 실측 속도 |
| A1 표면 억제 | A0 + z 의존 f_s | 초기 및 벌크 속도 독립 자료 |
| A2 흡수-침식 | A0/A1 + s, h_wet, 질량 관측 | 독립 wet/dry/질량 관측에서 추가 계수 식별 |
| A3 수송 제한 | 별도 물질전달 저항 또는 PDE | 농도·유동 영향과 독립 계수 |
| A4 건식/다른 화학 | 별도 모델 family | 대상 화학종·계측·속도 검증 |

[제안] 위 계층은 기존 M0–M3와 호환되는 선택 규약이다. 더 많은 상태가 더 정확하다고 미리 판정하지 않는다. s_eq=0, s0=0이면 A2가 A0/A1으로 환원되고, r_s=1이면 A1은 A0로 환원되는 구현 시험을 추가한다.

## 3. 공개 계수, 측정 조건 및 전용 한계 (질문 c)

### 3.1 최근 레지스트 계열의 새로운 정량 참고

Konda et al. (2024), JPST 37(1), 81–88, §2 및 Figs.1–7: https://www.jstage.jst.go.jp/article/photopolymer/37/1/37_81/_pdf. 이 표의 숫자는 목표 DUV CAR 계수가 아니라 인접 공정의 측정 사례다. Fig.7의 속도 범위는 그림의 점을 육안으로 대략 읽은 값이며 저자가 원시 표를 제공한 수치가 아니다.

| 항목 | 출판 값·조건 | 의미와 제한 |
|---|---|---|
| PMMA 초기 Mw | 50,000, 120,000, 350,000, 996,000 (분자량; g/mol 표기 관례) | 서로 다른 고분자 시료 |
| QCM 시료 | 약 100 nm, 공진 5 MHz, 130°C/90 s prebake, EUV 노광 5–90 mJ/cm² 및 비노광 비교 | QCM 기판, 약 1×1 cm² 노광 |
| 현상 조건 | 23°C, 60 s, MIBK:IPA 1:3 또는 1:7 및 o-xylene, IPA 린스 15 s | 유기 현상액, 수계 TMAH가 아님 |
| 분자 사슬 절단 G | 약 1–2 scissions/100 eV 흡수 에너지 | GPC를 통해 추정한 반응 지표, 현상 용해율과 별개 |
| Fig.7a MIBK:IPA 1:3 | 점들이 대략 0.3–3.1 nm/s | QCM 유래 속도; 해당 시험점의 대략적 범위, 기기 불확도 아님 |
| Fig.7b MIBK:IPA 1:7 | 대략 0.3–3.6 nm/s | 같은 주의 |
| Fig.7c o-xylene | 대략 0.4–2.3 nm/s | 같은 주의 |
| Fig.7의 색 영역 경계 | Mn 기준의 대략적 경계 위치가 용매마다 다름 | 그림의 시각적 레짐 분류, 보편 cut-off 아님 |
| 초기 팽윤 | 1:3에서 낮은 노광량(<10 mJ/cm²)의 초기 팽윤 및 저자가 약 10 nm의 팽윤을 서술 | QCM 해석상 등가값이며 액중 광학 원시 h(t) 아님 |

G 값은 가공한 실험량으로 다음처럼 정의한다(원 논문 Eq.1 및 Fig.3 설명).

$$ G={N_{\rm scission}\over E_{\rm absorbed}/(100\,{\rm eV})}. $$

N_scission은 사슬 절단 횟수, E_absorbed는 시료가 흡수한 에너지[eV]; 단위는 scissions/100 eV. 2022 비교 연구의 PMMA 약 1–2와 ZEP520A 약 2–5는 서로 다른 분해 거동을 보여준다. https://www.jstage.jst.go.jp/article/photopolymer/35/1/35_1/_pdf. [조건부] 입사 EUV dose[mJ/cm²]에서 G를 직접 적용하려면 흡수 에너지 또는 별도 변환 모델이 필요하다. 이 값은 보호기 탈보호 반응이 중심인 목표 CAR의 Mack 계수를 대체하지 않는다.

### 3.2 제약 코팅 계수의 장점과 이식 금지

Adrover et al. (2018), Pharmaceutics 10, 222, Table 1 및 Fig.6A: https://pmc.ncbi.nlm.nih.gov/articles/PMC6320981/. HPMC 경구용 필름에서 물성 일부와 초기 두께를 따로 측정하고 팽윤-침식 모델을 적합한 예다.

| 시험 필름 | L0 [μm] | φ0 / φg / φeq | D_G^s [m²/s] | C [μm/s] | R_dis [μm/s] |
|---|---:|---|---:|---:|---:|
| HP-β-CD 미첨가 | 87 ± 5 | 0.21 / 0.30 / 0.89 | 7.95×10^-9 | 67.72 | 1.87 |
| HP-β-CD 첨가 | 126 ± 5 | 0.12 / 0.18 / 0.85 | 7.95×10^-9 | 84.37 | 3.86 |

φ0는 초기 용매 체적분율, φg는 겔화 경계의 분율, φeq는 평형 분율, D_G^s는 모델의 용매 확산계수, C는 침식식 속도 매개변수, R_dis는 해당 논문의 용해 속도 항목. **D_G^s와 C는 팽윤-침식 자료로 적합한 값이지 별도의 목표 CAR 물성 측정이 아니다.** 87/126 μm의 ± 표기는 원 표의 보고값 그대로이며 기기 절대 교정 불확도로 해석하지 않는다. 같은 재료에서도 조성이 바뀌면 다른 파라미터 조합을 검토해야 한다는 사례로만 사용한다.

Dong et al. 2023의 코팅은 Opadry II 85F190000, 물 20°C, 코팅 노출 면적 약 38 mm², 선속도 5.6 mm/s의 특수 flow cell에서 연구되었다. 해당 조건은 표준 약물 용출 시험 조건과도 다르다는 저자 설명이 있다. §2.2–2.4: https://www.sciencedirect.com/science/article/pii/S0378517322010110. 이 조건으로부터 TMAH 농도나 웨이퍼 회전 속도 계수를 얻을 수 없다.

### 3.3 목표 DUV 계수 확보 상태

| 계수 | 독립 측정의 바람직한 방법(제안) | 이번 조사 판정 |
|---|---|---|
| R_dark, R_fast 및 R_B(x,c,T) | 별도 노광 레벨, 초기 지연이 끝난 유효 벌크 구간, 일정액 조건의 막 감소율 | 기존 APEX-E 적합계수 외 새 목표 CAR 독립 세트 not found |
| r_s, λ_s | 고분자 dry-equivalent 기준 초기 깊이별 속도; 벌크 속도는 별도 쿠폰에서 고정 | not found |
| s_eq, τ_s | 비제거 또는 느린 제거 조건에서 wet/dry/질량의 다중 관측; 실제 목표 레짐과 상태 차이 검토 | not found |
| D_s 및 k_m, k_s | 별도 sorption/transport 및 유동 변화 실험, 화학 상태 고정 | not found |
| ν, E_a | 직교 농도·온도 실험, 다른 용해 레짐으로 넘어가는지 검토 | 목표 재료의 독립값 not found |
| 밀도, 굴절률, 점탄성 관측 계수 | 독립 건조막 밀도 및 액중 광학/QCM-D 교정 | 목표 재료 not found |
| 생산 허용창 | 재료, PAB, 노광, PEB, 농도, 온도, flow, 시간 조합별 기능 결과 | not found |

근거는 일반 S104의 온도·농도 연구 및 인접 연구의 계측 방법: https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf ; https://doi.org/10.2494/photopolymer.37.81 ; https://doi.org/10.1002/pol.20210324 ; https://doi.org/10.3390/pharmaceutics10040222.

[제안] 운영창은 독립 변수 각각의 최솟값과 최댓값을 곱한 직육면체가 아니라 실제 실험 조합 및 범위로부터 관리한다. 재료 ID, tone, 용매 종류, 노광·PEB 상태 정의가 다르면 외삽으로 취급한다. 표면 팽윤, 분리·박리, 비균일 패턴, 다층 계면, 대기/린스 동안 추가 반응 등 기존 가정을 벗어난 상태에서는 별도 family 또는 INCONCLUSIVE를 반환한다. ICH Q14의 다변수 강건성 설계에서 얻은 원리: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q14-analytical-procedure-development.

## 4. 공개 자료의 실체와 데이터 등급 (질문 d)

공개 그래프의 존재, 원시 데이터 다운로드 가능 여부, 계측 절대 불확도 보고는 별개의 요건이다.

| ID·출처 | 공개 원시 위치/그림 | 관측 단위·노광 여부 | 불확도 및 적합성 |
|---|---|---|---|
| A-D01 Konda et al. 2024, JPST 37, 81–88, https://www.jstage.jst.go.jp/article/photopolymer/37/1/37_81/_pdf | Fig.4(p.85) MIBK:IPA 1:3, Fig.5(p.85) 1:7, Fig.6(p.86) o-xylene, Fig.7 속도; Fig.1과 Table 1은 EUV 감도/contrast | 0–60 s에 걸친 Δfrequency[Hz], 0 dose 및 여러 노광 dose, 각 Mw; Fig.1은 고정 현상시간에서의 상대 두께 계열이지 h(t)가 아님 | 장비 Litho Tech Japan RDA-Qz3, 건조 두께 Horiba UVISEL; pointwise Hz 불확도·광학 nm 불확도·원시 CSV not found; 주파수/레짐 대리 검증 가능, 절대 DUV 두께 검증 불가 |
| A-D02 Konda et al. 2022, JPST 35, 1–7, https://www.jstage.jst.go.jp/article/photopolymer/35/1/35_1/_pdf | Fig.5 ZEP520A/PMMA QCM 그래프; Fig.6 속도–Mn; Fig.3–4 GPC 관련 | 노광/비노광 Δfrequency[Hz] 및 현상시간[s]; 독립 GPC | 완전한 h(t) 및 기기 불확도 not found; 레짐 대리 |
| A-D03 Gu, Yang, Boamah, Chen, Zhu, Wang 2025, RSC Advances 15, 12304–12308, https://pubs.rsc.org/en/content/articlehtml/2025/ra/d4ra05762g | Fig.4 AZ1518의 405 nm 조사 시 공진·소산 및 점탄성 | **광반응** 시간 신호, 현상 중 두께가 아님 | Data availability: 저자 요청 시 제공; 공개 paired development h(t) not found |
| A-D04 Adrover et al. 2018, Pharmaceutics 10, 222, https://pmc.ncbi.nlm.nih.gov/articles/PMC6320981/ | Fig.6A 팽윤-침식 시간곡선, Table 1 파라미터 | W(t)/W0 무차원(분모 초기 건조 필름 질량); 두 HPMC 조성, 노광 없음 | 초기 두께 보고값 있음, 기기 절대 불확도 및 raw h(t) not found; 질량 모델 회귀 및 단위 테스트용 |
| A-D05 Dong et al. 2023, IJP 630, 122456, https://www.sciencedirect.com/science/article/pii/S0378517322010110 | Fig.4–5 수분 이동의 파형 및 추적, Fig.6 wetting depth vs coating thickness, Fig.8 시간–두께, Fig.15 XμCT; Appendix A 교정 | THz 반사 파형, 시간·수분 전선 깊이, 코팅 두께; 노광 없음 | Fig.6의 오차막대는 4개 위치 측정 평균의 표준오차; 기기 절대 오차 아님. 원자료는 요청 시 제공. 목표 레지스트 h(t) not found |
| A-D06 Ma et al. 2024, JCR 373, 533–546, https://doi.org/10.1016/j.jconrel.2024.07.037 ; https://www.repository.cam.ac.uk/items/6d2867f8-f4a8-48a6-b685-c50ec049d8fc | 공개 논문/accepted manuscript, THz+OCT | 정제 코팅 수화/팽윤/용해, 노광 없음 | 원자료 요청 조건; 정확한 시계열 그림 번호 및 개별 불확도 이번 조사 not found. 직접 S104 검증 아님 |
| A-D07 Han et al. 2025, IEEE TSM 38(2), 232–239, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958452 | Fig.6, 8–10, Tables V–VII, 기반 PHM 2016 dataset의 wafer별 공정 시계열 및 AVG_REMOVAL_RATE | CMP의 wafer별 평균 제거율, 표본 순서와 drift. 두께 시계열/노광 자료 아님 | PHM 원 데이터는 비공개 스케일 인자로 변환된 수치, 원 물리 단위로 환원 not found |
| A-D08 Barfoed et al. 2025, IJP 685, 126201, https://doi.org/10.1016/j.ijpharm.2025.126201 | 논문 서지·초록에서 OCT 박막 분석 확인 | 두께, 굴절률 및 용해 동역학, 노광 없음 | 정확한 공개 그림·원시 수치·계측 불확도 not found |

Fig.6 (A-D01) 실제 PDF p.86 이미지 확인: 네 개의 Mw 조건 모두 o-xylene에서 비노광과 다양한 EUV dose의 곡선이 같은 축에 나타난다. 예를 들어 0 dose 곡선의 초기 음의 주파수 변화와 노광 조건에서의 양의 증가를 비교할 수 있다. 이것을 고분자 h(t)의 음의/양의 속도라고 직접 기록하지 않는다. 동일 페이지 Fig.7은 QCM으로 추정한 속도와 GPC로 측정한 분자량의 대응을 제공한다. Fig.4의 PDF screenshot은 요청했으나 응답 timeout이어서 본문과 캡션으로 확인하였다. 2022 Fig.5 역시 PDF 본문/캡션은 확인했지만 screenshot은 cache miss였다. 모든 그림을 직접 디지털화했다고 주장하지 않는다.

### 4.1 디지털화와 계측 오차를 구별

[제안] A-D01을 추후 사용한다면 raw-observable 열을 그대로 저장한다: source DOI, figure/panel, dose, Mw, developer, T, t_s, delta_f_Hz, digitized_flag, digitization_uncertainty_Hz, instrument_uncertainty_Hz, blank_reference, replicate, preprocessing. 그래프 좌표로부터 얻는 Δf 오차와 기기 교정/반복 측정 오차는 다른 열이다. 불확도 미제공은 null + reason으로 표시한다. 독립 잔막 두께 h_dry 및 검증된 관측식 없이 nm 열을 새로 만들지 않는다. 근거는 QCM-D 관측 모델과 최근 레지스트 자료: https://doi.org/10.1002/pol.20210324 ; https://doi.org/10.2494/photopolymer.37.81.

[제안] 자료를 분류한다.

- A: 원시 물리 입력·출력·기기 불확도·독립 배치가 모두 공개되어 목표 모델 검증 가능.
- B: 목표 재료 및 관측이 같으나 원시값/불확도 일부 미공개; 후보 또는 부분 증거.
- C: 같은 현상의 대리 관측이나 다른 재료; 구조·레짐·관측 모델의 검토.
- D: 다른 공정의 공개 데이터; ML·실험 프로토콜 검토.
- X: 요청 시 자료, 초록만 확인, 또는 용도에 부적합.

이번에 새로 찾은 자료에는 A 등급이 없다. A-D01/D02는 C, D04/D05는 C, D07은 D, D03/D06/D08은 목적에 따라 C/X. DUV CAR의 노광/비노광 쌍의 절대 nm 시간계열과 기기 불확도는 not found. 이 판정은 자료 접근과 용도에 대한 것이다. 논문 자체의 질을 낮게 평가한다는 의미가 아니다.

## 5. 통계와 제어의 최근 진전: 적은 실험에서 식별 가능한 축약 모델을 만드는 법

Villaverde, Pathirana, Fröhlich, Hasenauer, Banga(온라인 2021, 권호 2022), Briefings in Bioinformatics의 A protocol for dynamic model calibration은 동적 ODE 모델 보정 절차에서 식별성·실험정보 부족·비선형 최적화 문제를 다뤘으며 재현 가능한 코드도 제시한다. https://pubmed.ncbi.nlm.nih.gov/34619769/ ; https://arxiv.org/abs/2105.12008.

Gevertz & Kareva(2024), npj Systems Biology and Applications 10, 2, Fig.3 및 Methods는 약동학/약력학 문제에서 profile likelihood로 정보를 제공하는 최소한의 표본 시점을 설계했다. https://doi.org/10.1038/s41540-023-00325-1 ; https://www.nature.com/articles/s41540-023-00325-1. Lam, Murray, Docherty(2024), Bulletin of Mathematical Biology 86, 70은 profile-likelihood 지표와 유전 알고리즘을 조합한 dose–response 표본 설계를 연구했다. https://doi.org/10.1007/s11538-024-01304-1. 이 연구들의 응용은 생물학이며 S104의 물리 상수를 주는 논문이 아니다.

2026년 Liu, Maini, Baker, Mathematical Biosciences 399, 109710은 계수의 실용적 식별성과 경쟁 모델의 구별이라는 두 실험 목적을 분리해 profile likelihood 및 최적 제어의 관점에서 연구했다. https://doi.org/10.1016/j.mbs.2026.109710 ; https://ora.ox.ac.uk/objects/uuid%3A1be2267b-8857-4e2b-bf16-5305ec9737b2. [전이 제안] 현상액 공급 이력은 값 최적화만을 위한 레버가 아니라 서로 다른 가설을 구별하는 실험 자극으로도 사용할 수 있다.

### 5.1 왜 끝점 하나로 표면 억제를 식별할 수 없는가

상수 벌크 R_B와 짧은 깊이 z≪λ_s에서 Taylor 전개하면 [기존 식에서 본 보고서가 유도]

$$ R(z)=R_B[r_s+(1-r_s)z/\lambda_s+O((z/\lambda_s)^2)]. $$

초기 속도만 보면 R_B r_s라는 곱을 주로 식별하고 r_s와 R_B를 분리하기 어렵다. 충분히 깊은 구간 z≫λ_s에서는 R≈R_B가 되어 초기 억제 계수에 대한 민감도가 감소한다. z~λ_s 부근 곡률이 표면 길이를 구별하는 데 중요할 수 있다. 단 하나의 endpoint는 일반적으로 세 미지수(R_B,r_s,λ_s)에게 스칼라 관측 하나만 제공한다. 적절한 파라미터 범위에서 서로 다른 조합이 유사한 endpoint를 내므로 독립된 실험이나 추가 관측이 필요하다. 이는 Mack 식에 대한 수학적 진단이며 그 물리적 기원을 단정하지 않는다. 원식 https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf ; 식별 방법론 https://doi.org/10.1038/s41540-023-00325-1.

또한 h_wet만 측정한다면 h(1+s)의 곱만 직접 관찰되므로 팽윤과 제거를 독립 계수로 분리하기 어렵다. 별도의 dry 잔막 또는 질량·굴절률 정보가 필요하다. 구조적 식별성은 이상적인 관측 조건에서의 유일성, 실용적 식별성은 유한·잡음 자료에서의 추정 가능성을 뜻한다. https://doi.org/10.1016/j.mbs.2026.109710 ; https://doi.org/10.1002/pol.20210324.

### 5.2 실험 정보행렬 및 profile likelihood

[제안] 파라미터 벡터 θ=(log R_B, logit r_s, log λ_s, ...)처럼 무차원 기준값으로 나눈 로그·logit 변환을 사용한다(경계 r_s=1은 별도 축소 모델). 샘플 관측 y_i는 h[nm] 또는 Δf[Hz]이며 g_i(θ,u)는 해당 관측 방정식에서 예측한다. 관측 공분산 Σ는 동일 데이터 단위의 제곱 또는 교차 곱 단위이다.

$$ S_{ij}={\partial g_i\over\partial\theta_j},\qquad F=S^T\Sigma^{-1}S. $$

F는 변환된 θ에 대한 국소 Fisher 정보 근사(무차원 좌표 사용시 무차원). D-optimal 예는 log det F를 최대화, E-optimal 예는 λ_min(F)를 최대화한다. 특이 F에서 log det는 정의되지 않으므로 먼저 구조적 문제를 검사한다. F는 한 파라미터 점의 민감도만 반영할 수 있으므로 강한 비선형 및 경계 조건에서는 profile likelihood와 비교한다. 실험 입력/표본시간 최적화의 문헌 근거: Lam, Docherty, Murray(2022), Mathematics and Computers in Simulation 199, 202–216, https://doi.org/10.1016/j.matcom.2022.03.020 ; Wang, Armaou, Rioux(2024), Computer Aided Chemical Engineering 53, 3481–3486, https://doi.org/10.1016/B978-0-443-28824-1.50581-0.

가우스 관측오차 및 고정 Σ를 가정한 음의 로그 우도의 상수 제외 표현:

$$ Q(\theta)=\tfrac12(y-g(\theta))^T\Sigma^{-1}(y-g(\theta)),\qquad Q_j(v)=\min_{\theta:\theta_j=v}Q(\theta). $$

가우스 가정과 정규성 조건에서 단일 매개변수에 대한 likelihood ratio는 2[Q_j(v)−Q_min]으로 나타낼 수 있다. 신뢰수준에 따른 임계값은 사전에 정하며 경계, 검열, 작은 표본, 비가우스 오차의 경우 시뮬레이션/부트스트랩 등 다른 보정이 필요할 수 있다. 모든 계수에 유한하고 충분히 좁은 프로파일 구간을 얻지 못하면 파라미터를 줄이거나 독립 계측을 추가한다. profile likelihood 방법의 출처: https://www.nature.com/articles/s41540-023-00325-1 ; https://doi.org/10.1016/j.mbs.2026.109710.

**독립 측정과 추정의 구분:** 식별성이 양호하더라도 h(t)로 적합한 계수를 독립 측정이라고 부르지 않는다. 라이브러리에는 measured_independent, inferred_from_independent_observable, fitted_from_training_h, prior_only, not_found를 구분해 기록한다.

### 5.3 최적 실험과 모델 구별을 분리한다

[제안] 현상 실험의 입력 u는 E/PEB/온도/농도/유동의 허용된 조합과 표본 시점이다. 비용은 장비시간·웨이퍼수·실험비로 별도 단위를 정의하고 하나의 목적에 맞게 정규화한다. 예를 들어 1단위 비용당 정보 개선량을 최대화하거나

$$ \max_{u\in\mathcal U_{\rm safe}}\{\log\det F(u)-\lambda C_{\rm exp}(u)\}. $$

C_exp[원 또는 실험시간 등 선택된 단위], λ[해당 단위의 역수]로 무차원 비용을 만든다. 안전·재료 공급·장비 제한을 만족하는 u만 후보로 둔다. 두 모델 M_A와 M_B를 구별하려면 별도 목적을 사용한다.

$$ \max_{u\in\mathcal U_{\rm safe}}\ \sum_{i=1}^N {[\hat y_{A,i}(u)-\hat y_{B,i}(u)]^2\over \sigma_i^2}. $$

σ_i는 각 관측과 동일 단위의 표준편차, N은 관측 개수. 공유된 오차가 있으면 Σ 역행렬을 사용한다. 이 식은 Liu et al. 2026의 문제 구분에서 영감을 받은 본 보고서의 간단한 대리 목적이며 원 논문의 최적제어 해법 자체는 아니다. https://doi.org/10.1016/j.mbs.2026.109710.

| 후보 실험 | 구별할 것 | 확인할 물리량 | 비고 |
|---|---|---|---|
| 서로 다른 초기 두께, 동일 노광·현상액 | 표면 회복 길이와 벌크 제거 속도 | 초기-중간-후기 잔막 기울기 | 단일 재료, 두께 변경이 bake 상태도 바꾸는지 검사 |
| 농도/온도 수준을 교차 변화 | 농도 보정과 온도 보정의 혼동 | 실제 c,T, 일정 노광의 R_B | 가능한 조합을 먼저 물성 및 장비 제한으로 거름 |
| 일정 c,T에서 흐름만 변화 | 외부 수송 제한 가설 | R, 공급 이력, 제거물 농도 | 패턴/접촉면 교란 주의 |
| 농도 단계 변경 또는 검증된 중간 세정/재접액 | 깊이 기반 억제와 시간/용매 이력 기반 억제 | z(t), wet 신호, 실제 접촉 시간 | 재접액으로 표면 상태가 재형성될 수 있으므로 독립 실험 |
| 비노광과 중간 및 충분 노광, 같은 현상액 | dark loss와 반응 상태별 속도 | dry h, 독립 화학 지표 | 현상 완료 이후 0 plateau를 벌크 기울기로 사용하지 않음 |
| 독립 배치의 반복 | 재료/장비/측정 변동 | 배치별 계수와 오차 | 모든 시간점을 독립 표본이라고 세지 않음 |

실험의 안전한 수준은 장비와 물질별 승인 레시피에서만 선정한다. 여기서 수치 설정 범위는 not found. 실제 최소 실험 횟수도 설계 후보의 F와 profile 결과 없이는 not found. 표의 구별 목적은 수리생물학의 정보 기반 실험 설계와 제약 강건성 방법에서 유도한 제안이다. https://doi.org/10.1038/s41540-023-00325-1 ; https://doi.org/10.1016/j.mbs.2026.109710 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q14-analytical-procedure-development.

## 6. 반도체 이웃 공정 CMP의 제어·ML — 무엇이 전용되는가

### 6.1 가상계측과 독립적인 물리 엔진은 다른 층이다

CMP의 공개 벤치마크 PHM Society 2016 Data Challenge는 웨이퍼 공정 중 센서 시계열과 wafer/stage별 평균 제거율을 분리하고 train/test/validation을 마련했다. 비밀 스케일로 변환된 열은 원 물리 단위를 모른다는 제한이 있다. 공식 데이터 설명 및 다운로드 경로: https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; 원 공지 https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf (공식 PDF 검색 노출 문구로 확인, 데이터 zip 다운로드·실행은 하지 않음). 이를 S104 두께 시계열 데이터라고 등록하지 않는다.

Cai, Feng, Zhu, Yang, Li, Lee(2021), Measurement 168, 108338은 CMP의 제거율 추적에 just-in-time reference와 particle filter를 사용하는 VM을 연구했다. https://doi.org/10.1016/j.measurement.2020.108338. Rahman, Vogl, Jia, Qu(2024), IEEE ICPHM은 CNN에서 물리 지식과 보조 과제를 함께 사용하는 방식을 평가했다. 연구의 검증에서 baseline CNN 대비 개선이 보고되었다. https://doi.org/10.1109/ICPHM61352.2024.10627679 ; https://www.nist.gov/publications/physics-informed-multi-task-learning-material-removal-rate-prediction-semiconductor. 이 개선이 포토레지스트에 동일하게 발생하는지 및 목표 재료 정확도는 not found.

Mousavi & Zhang(2026), Journal of Manufacturing Processes, 279–301은 SiC CMP에서 차원해석 기반 저차원 물리식에 ML 잔차를 붙이는 방식의 연구를 발표했다. 문헌 자료로 구성한 데이터에서 저자들이 별도로 정한 범위 밖 시험 사례에 대해 개선을 보고했다. https://doi.org/10.1016/j.jmapro.2026.06.063 ; https://www.sciencedirect.com/science/article/pii/S1526612526006225. 초록 및 검색에서 확인된 본문 범위에 한정하며, 원시 학습자료를 재실행하지 않았다. 합성 데이터나 범위 밖 일부 성능은 실제 DUV 외삽 보증이 아니다.

[제안] S104는 다음처럼 두 층으로 구분한다.

$$ R_{\rm phys}=R_B(x,c,T) f_s(z),\qquad R_{\rm VM}=R_{\rm phys}\exp(b_\ell+d(\mathbf w)). $$

b_ℓ은 lot 또는 장비 상태의 무차원 log-rate 보정, d(w)는 센서 특징 벡터 w에 따른 무차원 잔차 보정; R_phys와 R_VM[nm/s]. 비음수 제거율을 유지하는 구조이지만 R_phys=0이면 곱셈 보정으로 신규 제거 레짐을 만들지 못한다. 그 경우는 물리 모델 부적합으로 분리한다. 이 식은 전이 설계안으로 CMP 논문의 원식이 아니다. 센서 모델과 물리 모델을 버전 분리하여 보정 전후 성능을 비교한다. 초기에는 d=0, 충분한 wafer/lot 단위 자료가 확보된 후에만 검토한다. 장비 drift는 물리 계수라고 등록하지 않는다.

### 6.2 2025년 온라인 GP와 동적 표본추출의 실측 대리 증거

Han, Miller, Moyne, Vogl, Penkova, Jia(2025), IEEE Transactions on Semiconductor Manufacturing 38(2), 232–239, 공개 PDF https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958452 ; https://doi.org/10.1109/TSM.2025.3531920. 논문은 시간 순서대로 CMP 데이터를 나누고, 처음 100 wafer run을 학습에 쓰는 추적 사례와 표본 수/불확도 기반 평가를 보고한다. Table V(p.237) 및 Table VII(p.238)를 직접 PDF 이미지로 확인하였다.

| Table V 모델 | Total MSE (공개 데이터 MRR 단위의 제곱) | Total MAPE [%] |
|---|---:|---:|
| MLR | 640.43 | 25.62 |
| EWMA | 19.63 | 3.81 |
| ARX | 23.91 | 4.64 |
| BARX | 16.41 | 4.09 |
| OGP | 11.57 | 3.11 |

정의: MSE=N^-1 Σ(ŷ_i−y_i)^2, MAPE=100 N^-1 Σ |(ŷ_i−y_i)/y_i|. N은 평가된 관측 개수, y_i는 원 benchmark MRR 수치. PHM 데이터가 비밀 스케일을 적용했으므로 MSE를 목표 S104의 (nm/s)² 또는 nm²로 변환하지 않는다. MAPE는 분모가 0이거나 작으면 부적합하므로 S104 dark loss와 clearance 이후 h≈0의 평가에서는 절대 nm 오차를 사용한다.

Table VII의 저자 선택 threshold percentile t=0.8 및 초기 50 samples 조건에서는 OGP-SE가 data group 1/2의 MSE 19.40/30.27, 표본수 81/69를 보고하고, BARX는 MSE 49.32/111.11, 표본수 53/31이었다. OGP는 더 많은 표본을 사용한 이 비교에서 오차가 더 작았다. 고정 sampling의 해당 표본수는 88/92로 보고된다. 따라서 표본수를 줄이는 전략의 유리함은 정확도와 측정 비용을 함께 비교해야 하며, 단순히 모든 경우에 표본을 절약한다는 뜻이 아니다. 논문은 BARX의 과도한 분산 감소와 OGP 커널 행렬의 규모 확대 문제도 논의한다. source: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958452, pp.237–239.

### 6.3 제어 및 경제적 의사결정으로 전용

[제안] wafer별 독립 잔막 계측을 항상 수행하는 대신, 예측 불확도와 승인 경계까지의 여유를 기준으로 추가 계측의 가치를 비교한다. 실제 공정 도입 전에는 일부 무작위 audit 샘플을 유지하여 불확도에 의한 선택 편향을 감시한다.

$$ C(\pi)=c_m N_m(\pi)+c_f N_{\rm false-pass}(\pi)+c_r N_{\rm false-reject}(\pi)+c_d T_{\rm delay}(\pi). $$

π는 계측/보류 정책, c_m,c_f,c_r[원/건], c_d[원/s], N_m은 측정 횟수, N_false-pass는 실제 불합격 wafer의 오승인 수, N_false-reject는 실제 적합 wafer의 오거절 수, T_delay[s]. C[원]. 실제 비용 데이터는 not found. 이는 본 연구의 운영 의사결정 지표이며 특정 fab 경제 자료에서 얻은 금액이 아니다. 물리 모델의 목표 함수인 잔막 두께 오차와 혼합하지 않는다. Han et al. 2025의 계측-오차 절충이 근거: https://doi.org/10.1109/TSM.2025.3531920.

[제안] 허용 최소 잔막 H_min 및 노광부 최대 잔막 H_clear가 주어지면 보수적으로 \hat h_u−U_u≥H_min, \hat h_e+U_e≤H_clear인 경우만 자동 판단 후보로 둔다. h,U,H는 모두 nm. U의 coverage와 보정은 held-out 데이터에서 검토해야 한다. 모델 불확도가 작아 보인다는 이유로 재료 또는 레시피 유효 범위를 넘어 승인하지 않는다. 공정 승인 한계값과 실제 손실 비용은 not found.

## 7. 독립 held-out 검증 — 용도 기반 판정 계약 (질문 e)

### 7.1 의료기기 분야의 검증 구조를 차용

FDA(2023), Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions는 사용 목적과 모델을 이용한 의사결정의 위험에 비례하는 증거 요구의 틀을 제시한다. 이 가이드는 physics-based/mechanistic 모델에 대한 것이며 독립 ML 모델에 그대로 적용하는 문서가 아니다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/medical-device-regulatory-science-research-programs-conducted-osel/credibility-computational-models-program-research-computational-models-and-simulation-associated. ASME V&V 40-2018의 의료기기용 위험 기반 신뢰도 틀: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/detail.cfm?standard__identification_no=38534.

[제안] 공통 엔진의 증거를 5개 별도 상태로 관리한다: equation/reference, code verification, calibration, bench held-out validation, application/context acceptance. 수치 적분이 정확하거나 저장 복원이 동일해도 물성 검증이 완료된 것은 아니다. ICH Q2(R2)의 분석법 검증은 또 별도의 상태다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures.

### 7.2 H-A: 신규 DUV 실제 held-out 계획 (아직 미실행)

목표 양성 DUV CAR의 제품과 운영 범위가 미제공이므로 숫자로 정한 레시피를 생산 허용창이라고 부르지 않는다. 아래 H-A는 실험 계획이고 관측 결과 및 실제 입력 실측 숫자는 not found. 물리 가설 평가와 생산 적용을 분리한다.

| 항목 | 사전 동결할 계약(제안) |
|---|---|
| 재료/단위 | 동일 제품·막 공정; training과 다른 wafer/lot 블록의 대면적 e/u 패치. h0는 각각 실측 |
| 노광/PEB | E_u=0; E_e는 training에서 정한 충분 노광 또는 명시된 중간 dose E_test[mJ/cm²]; PAB/PEB 온도-시간-대기 이력의 고정된 전체 파일. 실제 E_test와 PEB 값 not found |
| 현상 입력 history | 승인 기준 농도 c0와 두 승인 수준 c1,c2, 실제 온도 T0(t), flow q0(t). 예시 시험 순서는 t∈[0,t1) c1, [t1,t2) c2, [t2,t_end] c1, 또는 실장비에서 변화가 허용되지 않으면 두 고정 레시피를 별도 wafer에서 시험. 정확한 값·전환시각·실측 곡선은 실험 전 봉인 |
| 시간 표본 | 시작/초기 회복/중간/벌크/종료, 파일에 초 단위로 고정. 후보 시점은 training 정보행렬로 결정 |
| 관측 | h_e,dry(t_i), h_u,dry(t_i) (독립 중단 coupon 또는 검증된 in situ 관측), 종료 후 dark loss, h_clear 통과 시간; h_wet와 Δf/ΔD는 별도 |
| 교정 | 독립 측정법의 정확도, 반복성, time sync, blank, LOD; 계측 책임자가 서명 |
| 모델 동결 | 모델 family, 계수 및 단위, applicability, solver tolerances, 입력 해석, 코드 hash, 예측 file hash |
| 비교 | A0/A1 및 식별된 경우 A2를 미리 지정해 blind scoring; 불명확한 계수의 후적합 금지 |
| 운영창 | 승인 레시피 안의 미학습 조건, 실제 시험점 정보. 외부 영역은 탐색용 별도 점수 |
| 결과 | not found (실험 및 독립 합격판정 미수행) |

설계 근거: Gevertz & Kareva https://doi.org/10.1038/s41540-023-00325-1 ; Liu et al. https://doi.org/10.1016/j.mbs.2026.109710 ; FDA https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions. 정확한 절대 입력 수치를 모른 채 실험 계약을 완성했다고 주장하지 않는다.

### 7.3 H-B: 공개 PMMA 대리 시험 — 구체적인 입력 이력

새로 발견한 Konda et al. 2024의 Fig.6(a), p.86을 공개 레짐 검증으로 사용한다. https://www.jstage.jst.go.jp/article/photopolymer/37/1/37_81/_pdf. [문헌 실험] PMMA Mw=50,000, 약 100 nm QCM 막, pre-bake 130°C 90 s, o-xylene 23°C, 현상 60 s, IPA 린스 15 s, 0 및 20 mJ/cm² EUV 조건을 선정한다. 실제 초기 두께 개별값, 액중 온도 이력 원시 수치, QCM 계측 절대 불확도는 not found. 이 시험은 DUV 양성 CAR/TMAH 검증이 아니라 유기 용매 PMMA의 QCM 응답이다.

[제안] 데이터 관리자가 Fig.6(a)의 선택된 두 곡선을 봉인하고 Fig.4–5 및 다른 사전 승인 패널로 관측 모형/계수를 훈련한다. o-xylene 관련 정보가 전혀 없으면 해당 용매를 학습에서 빼는 것은 외삽이며 모델이 지원하지 않는 것이 정상이다. 같은 그림의 다른 패널은 공통 실험·계측기를 공유할 수 있으므로 independent lot validation으로 부르지 않는다. 이미 보고서 작성자가 그림의 거동을 읽었으므로 이 보고서 자체에서 독립 blind 검증을 수행했다는 주장도 불가능하다. 향후 관측 파일을 보지 않는 별도 담당자가 적용할 사전등록 절차이다.

예측 관측량 Δf_n(t) [Hz]; 평가시점 예시 5,10,20,30,40,50,60 s (본 보고서의 사전 선택). 초기 주파수 기준은 논문처럼 접액 시 Δf=0. 오류 e_f=Δf_pred−Δf_obs[Hz], RMSE_f=√(Σ e_f²/N)[Hz]. N은 검열 없이 비교할 실제 시간 표본 수; 누락은 별도 표시. 관측모형의 가정 검증 없이는 Hz를 nm로 바꾸지 않는다. 계측 절대 불확도·모델 허용값 δ_f[Hz]는 not found이므로 결과는 현 단계에서 INCONCLUSIVE. 노광/비노광 곡선 부호·레짐을 구분하는 정성적 확인은 별도 항목이다.

### 7.4 H-C: 수치 코드 검증용 합성 시험(물성 검증 아님)

[제안] 단위 및 경계 이력 처리용 별도 예제. 아래 수치는 문헌값·공정 권고가 아닌 완전한 합성 입력이다.

- h0,e=h0,u=100 nm, s0=0, r_s=1, 상수 입력 구간.
- 노광 e: 0–10 s R=2 nm/s, 10–30 s R=3 nm/s, 30–45 s R=2 nm/s.
- 비노광 u: 0–45 s R=0.05 nm/s.
- h(t)=max(0,h0−∫R dt), 정확한 노광 clearance=40 s. 종료 시 e=0 nm, u=97.75 nm. 노광 t=10 s 잔막 80 nm, t=30 s 잔막 20 nm.
- 7 s, 3 s, 1 s 등의 solver step에도 10,30 s의 입력 경계와 40 s의 clearance 이벤트를 분할한다. 17 s에서 저장·복원 후 결과를 동일 입력으로 비교한다.
- 절대 두께 수치 허용 오차 예시 10^-6 nm, 시간 10^-6 s는 해석해를 갖는 이 합성 단위 시험의 임의 설계 기준일 뿐 생산 계측 허용값이 아니다.

이 예제는 본 보고서의 식을 단순 적분해 얻은 값이며 코드를 실행하여 확인한 결과는 not found. 코드 검증과 실제 관측 검증을 분리하는 근거: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions.

### 7.5 허용오차를 결과보다 먼저 결정한다

[제안] 실제 h(t)에 대해 각 패치 j=e,u, 시간 i, 독립 wafer/lot b에서

$$ e_{bij}=\hat h_{bij}-h_{bij}^{obs}\;[\mathrm{nm}],\qquad {\rm RMSE}_{j}=\sqrt{\frac1{N_j}\sum_{b,i}e_{bij}^{2}}, $$
$$ {\rm Bias}_{j}=\frac1{N_j}\sum_{b,i}e_{bij},\qquad {\rm MaxAE}_{j}=\max_{b,i}|e_{bij}|. $$

N_j는 사전에 정의한 포함 규칙을 만족하는 해당 그룹의 관측 수. 표본 횟수가 다른 wafer에 가중이 몰리지 않도록 wafer별 RMSE와 wafer-평균 요약을 추가한다. dark loss L_u=h0,u−h_u(t_end)[nm], clearance t_clear=inf{t:h_e≤h_det}[s], 시간 오차는 e_t=\hat t_clear−t_clear^obs[s]. 후자는 관측이 구간 검열된 경우 interval comparator를 사용한다. % 오차의 분모가 0 근처인 문제를 피하기 위해 생산 판정은 nm 및 s로 고정한다.

허용값 δ_h,e,δ_h,u[nm], δ_t[s]를 사전에 고를 순서:

1. 목적 정의: 교육용 공정 흐름, 공정 레버 순위, 식각 마스크 최소 잔막 승인 중 무엇에 사용하는지 지정.
2. downstream 공정 책임자가 허용 두께 편차와 clearance 시간 요구를 정의하고, 측정·모델·다른 공정 변동에 배분할 오차 예산을 정한다.
3. 계측 가능 여부를 확인: 계측 표준불확도 u_meas, 입력 전달 및 모델 예측 표준불확도 u_pred, 디지털화 및 시간 동기화 항을 산정한다. 이미 포함한 항목은 두 번 넣지 않는다.
4. 실제 합격 오차와 허용되는 false-pass 위험, 검열 처리, 예측구간 coverage 목표 및 중요 시점을 데이터 공개 전에 고정한다.
5. 실험 결과를 공개하고, 합격하지 못하면 공차를 늘려 맞추지 않고 원인/모델을 바꾼 다음 새 holdout을 만든다.

오차 차이의 공분산이 알려져 있다면

$$ u_e^2=u_{\rm pred}^2+u_{\rm meas}^2-2\,{\rm Cov}(\hat h,h^{obs})+u_{\rm dig}^2+\cdots,\quad U_e=k u_e. $$

각 u[nm], Cov[nm²], k 무차원. 점별 오차의 확장불확도 U_e[nm]는 독립된 모델 편향을 숨기기 위해 확대하지 않는다. 목표 신뢰수준에서의 coverage factor와 상관은 사전에 명시한다. 판정 규칙 예:

| 상태 | 중요 개별 오차의 판정 (제안) |
|---|---|
| PASS | |e|+U_e ≤ δ_use, 적용 범위와 전체 사전 평가 지표도 충족 |
| FAIL | |e|−U_e > δ_use 또는 확실한 기능 위반 |
| INCONCLUSIVE | 위 두 경우 사이, 계측한계/결측, 관측모델 미검증 또는 레시피 불확실 |
| OUT_OF_SCOPE | 모델 family나 승인 운영창 외부. 독립 정확도 승격 금지 |

위 식과 표는 공학적으로 제안한 판정 규칙이다. 불확도 합성의 기본 근거(일반 조사와 공유되는 표준): https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty. 사전 프로토콜 및 위험 기반 증거의 이웃 산업 근거: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions. 목표 제품의 생산 δ_use[nm], δ_t[s] 및 최소 기능 잔막 요구는 not found.

## 8. TAKT와 공통 물리 엔진에 대한 실행 제안

| 저장 항목 | 값 또는 규칙 |
|---|---|
| process | develop, tone, chemistry_family, material_id, lot |
| input_history | 노광/PEB 상태, t,c,T, 유동·dispense·rinse, 실제 관측 타임스탬프 |
| state | h0,h,z; 활성화 시 s; 현상액 접촉/종료 event; 단위 포함 |
| parameter registry | 수치, 단위, 적용 레짐, 측정 방법, uncertainty, 출처 URL, 독립측정/적합 구분 |
| observation registry | h_dry, h_wet, Δf_n, ΔD_n, dry/wet mass, 센서 교정과 검출한계 |
| applicability | 실제 시험 조합, 지원 chemistry, state history, 금지되는 외삽 |
| validation | code, calibration, proxy, independent bench, production-use 승인 각각 |
| VM | 물리 계수와 별도 모델 버전 및 상태, 시간 순서 데이터 분할, 예측 시점에서 이용 가능했던 센서만 사용 |

[제안] 우선 구현 순서: A0 → A1을 하나의 개발 family로 유지하고, 계측 원장을 추가한다. A2는 dry/wet/질량의 교차 관측으로 식별된 경우만 활성화한다. 새 연구 결과가 없으면 A3는 설계 후보 상태로 둔다. 위 모델의 save/restore에는 s가 활성일 때 s, 시간, h0, z, 화학 상태와 접촉·액 교체 경계를 모두 저장한다. AMS에서 보이는 조정 가능 레버와 독립 계수 식별용 실험 변수는 별개로 관리한다. 실제 조정이 허용된 변수 및 장비 레시피에 한해서만 레버 후보가 된다.

실험 순서는 (i) 측정법 및 blank 확인, (ii) 벌크 속도와 초기 억제 분리, (iii) 모델 구별용 제한 입력 시험, (iv) 배치 holdout, (v) 필요한 경우 VM 잔차 보정과 동적 계측으로 한다. 근거: https://doi.org/10.1002/pol.20210324 ; https://doi.org/10.1038/s41540-023-00325-1 ; https://doi.org/10.1016/j.mbs.2026.109710 ; https://doi.org/10.1109/TSM.2025.3531920 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions.

## 9. 조사 한계와 주요 참고문헌

일반 웹 검색만 사용했다. 검색어: polymer film dissolution swelling erosion optical thickness, pharmaceutical coating terahertz dissolution OCT, QCM-D polymer films Sauerbrey, photoresist dissolution PMMA ZEP 2022 2024, CMP virtual metrology online Gaussian process, physics-informed residual CMP 2024 2026, profile likelihood optimal experiment design 2024 2026, ICH Q14 Q2 R2, FDA model credibility 등. 기존 보고서의 URL 목록을 GitHub로 조회하고 신규 자료 중심으로 작성했다. Mack 원식·APEX-E·NIST 불확도는 기존 모델과의 연결에 필요한 범위만 인용했다.

직접 확인한 것은 J-STAGE 2024 PMMA 본문 및 Fig.6–7의 PDF 이미지, 2022 PMMA/ZEP 공개 PDF의 본문과 캡션, NIST 2025 CMP 본문 및 Table V/VII PDF 이미지, RSC 2025 HTML, npj 2024 본문, FDA 공식 가이던스 페이지 등이다. 일부 ScienceDirect, Wiley, 대학 저장소 원문 열기는 403/timeout/cache miss를 반환하여 검색에서 확인된 본문 발췌와 공식 서지로 제한하였다. 제약의 일부 최신 논문 및 2026 SiC CMP는 초록/검색 노출 본문 수준이며 원자료 확인과 재현 실험은 하지 않았다. 본 보고서는 exhaustive systematic review나 별도 수치 실험 결과가 아니다.

주요 신규 출처의 저자/연도/게재처:

1. Konda, Yamamoto, Yoshitake, Kozawa (2022). Dependence of Dissolution Kinetics of Main-Chain Scission Type Resists on Molecular Weight. Journal of Photopolymer Science and Technology 35(1), 1–7. https://doi.org/10.2494/photopolymer.35.1
2. Konda, Yamamoto, Yoshitake, Kozawa (2024). Transient Swelling During Development of Poly(methyl methacrylate) Resist. Journal of Photopolymer Science and Technology 37(1), 81–88. https://doi.org/10.2494/photopolymer.37.81
3. Easley, Ma, Eneh, Yun, Thakur, Lutkenhaus (2022; online 2021). A practical guide to quartz crystal microbalance with dissipation monitoring of thin polymer films. Journal of Polymer Science 60(7), 1090–1107. https://doi.org/10.1002/pol.20210324
4. Adrover, Varani, Paolicelli, Petralito, Di Muzio, Casadei, Tho (2018). Experimental and Modeling Study of Drug Release from HPMC-Based Erodible Oral Thin Films. Pharmaceutics 10(4), 222. https://doi.org/10.3390/pharmaceutics10040222
5. Dong, Nassar, Friend, Teckoe, Zeitler (2023). Studying the dissolution of immediate release film coating using terahertz pulsed imaging. International Journal of Pharmaceutics 630, 122456. https://doi.org/10.1016/j.ijpharm.2022.122456
6. Ma, Powell, Nassar, Teckoe, Markl, Zeitler (2024). Impact of immediate release film coating on the disintegration process of tablets. Journal of Controlled Release 373, 533–546. https://doi.org/10.1016/j.jconrel.2024.07.037
7. Barfoed, Pantazoglou, Untracht, Ezazi, Nielsen, Andersen (2025). Real-time monitoring and characterization of thin film drug delivery systems using optical coherence tomography. International Journal of Pharmaceutics 685, 126201. https://doi.org/10.1016/j.ijpharm.2025.126201
8. Gu, Yang, Boamah, Chen, Zhu, Wang (2025). Real-time monitoring of photodegradation in photoresists using a quartz crystal microbalance. RSC Advances 15, 12304–12308. https://doi.org/10.1039/D4RA05762G
9. Kenane et al. (2024). Dry Deposition and Dry Development of Metal Oxide Based Photoresist. Journal of Photopolymer Science and Technology 37(3), 257–262. https://doi.org/10.2494/photopolymer.37.257
10. Villaverde, Pathirana, Fröhlich, Hasenauer, Banga (2022; online 2021). A protocol for dynamic model calibration. Briefings in Bioinformatics. https://pubmed.ncbi.nlm.nih.gov/34619769/
11. Lam, Docherty, Murray (2022). Practical identifiability of parametrised models: A review of benefits and limitations of various approaches. Mathematics and Computers in Simulation 199, 202–216. https://doi.org/10.1016/j.matcom.2022.03.020
12. Gevertz & Kareva (2024). Minimally sufficient experimental design using identifiability analysis. npj Systems Biology and Applications 10, 2. https://doi.org/10.1038/s41540-023-00325-1
13. Lam, Murray, Docherty (2024). Evolving Improved Sampling Protocols for Dose–Response Modelling Using Genetic Algorithms with a Profile-Likelihood Metric. Bulletin of Mathematical Biology 86, 70. https://doi.org/10.1007/s11538-024-01304-1
14. Wang, Armaou, Rioux (2024). Design optimal experiments for parameter identification of a dynamic model with perturbed inputs. Computer Aided Chemical Engineering 53, 3481–3486. https://doi.org/10.1016/B978-0-443-28824-1.50581-0
15. Liu, Maini, Baker (2026). Optimal experiment design for practical parameter identifiability and model discrimination. Mathematical Biosciences 399, 109710. https://doi.org/10.1016/j.mbs.2026.109710
16. Cai, Feng, Zhu, Yang, Li, Lee (2021). Adaptive virtual metrology method based on Just-in-time reference and particle filter for semiconductor manufacturing. Measurement 168, 108338. https://doi.org/10.1016/j.measurement.2020.108338
17. Rahman, Vogl, Jia, Qu (2024). Physics-Informed Multi-Task Learning for Material Removal Rate Prediction in Semiconductor Chemical Mechanical Planarization. IEEE ICPHM. https://doi.org/10.1109/ICPHM61352.2024.10627679
18. Han, Miller, Moyne, Vogl, Penkova, Jia (2025). A Comparative Study of Semiconductor Virtual Metrology Methods and Novel Algorithmic Framework for Dynamic Sampling. IEEE Transactions on Semiconductor Manufacturing 38(2), 232–239. https://doi.org/10.1109/TSM.2025.3531920
19. Mousavi & Zhang (2026). A formulation-integrated hybrid machine learning framework for material removal rate prediction in SiC chemo-mechanical polishing. Journal of Manufacturing Processes, 279–301. https://doi.org/10.1016/j.jmapro.2026.06.063
20. PHM Society (2016). Data Challenge — wafer CMP. https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/
21. ICH/FDA (2023–2024). Q2(R2) Validation of Analytical Procedures. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures
22. ICH/FDA (2023–2024). Q14 Analytical Procedure Development. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q14-analytical-procedure-development
23. FDA (2023). Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions

최종 미발견 항목: 대상 CAR 실제 조성 및 공정 사양 not found; 독립 계수 세트 not found; 동일 조건 노광/비노광 dry h(t) raw table 및 기기 절대 불확도 not found; 팽윤/수송 계수의 목표 재료 운영창 not found; 생산용 허용오차 not found; 실제 blind held-out 결과 not found; 최근 ML 방법의 S104 직접 적용 실증 not found.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 권고 | 변경 사항 / 채택 여부 | 직접 근거 URL |
|---|---|---|
| A-R01 | dry 고분자 잔막과 wet/QCM 관측 상태 분리. 채택 제안 | https://doi.org/10.1002/pol.20210324 ; https://doi.org/10.2494/photopolymer.37.81 ; https://doi.org/10.1016/j.ijpharm.2022.122456 |
| A-R02 | 팽윤+침식 상태는 다중 관측과 독립 식별 후 활성화. 조건부 | https://doi.org/10.3390/pharmaceutics10040222 ; https://doi.org/10.1016/j.jconrel.2024.07.037 |
| A-R03 | 농도·온도·시간·노광/PEB 측정법 자체의 적합성·운영창 별도 등록. 채택 제안 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q14-analytical-procedure-development |
| A-R04 | Konda 2022/2024 그래프를 Hz 단위 레짐 증거로 등록하되 목표 DUV raw h(t)로 승인하지 않음. 후보 | https://doi.org/10.2494/photopolymer.35.1 ; https://www.jstage.jst.go.jp/article/photopolymer/37/1/37_81/_pdf |
| A-R05 | 건식/음성톤/사슬절단형을 별도 family로 관리. 채택 제안 | https://doi.org/10.2494/photopolymer.37.257 ; https://doi.org/10.2494/photopolymer.37.81 |
| A-R06 | 반응 제한과 외부 수송 제한을 별도 자극 및 계측으로 구별. 조건부, 계수 not found | https://doi.org/10.3390/pharmaceutics10040222 ; https://doi.org/10.1016/j.ijpharm.2022.122456 |
| A-R07 | FIM과 profile likelihood를 이용하여 추가 계수의 식별성을 먼저 검사. 채택 제안 | https://doi.org/10.1016/j.matcom.2022.03.020 ; https://doi.org/10.1038/s41540-023-00325-1 |
| A-R08 | 계수 식별용 실험과 경쟁 모델 구별용 실험 목적을 분리. 채택 제안 | https://doi.org/10.1016/j.mbs.2026.109710 ; https://doi.org/10.1007/s11538-024-01304-1 |
| A-R09 | 물리 기본 모델과 lot drift/ML 보정을 독립 버전으로 저장. 자료 확보 후 조건부 | https://doi.org/10.1109/ICPHM61352.2024.10627679 ; https://doi.org/10.1016/j.jmapro.2026.06.063 |
| A-R10 | wafer/lot 시간 순서 검증, 동적 표본추출 및 비용-오승인 절충. 조건부 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958452 ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ |
| A-R11 | 검증 입력·관측·허용오차를 관측 공개 전 동결, 실험·코드·생산 승인 분리. 채택 제안 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures |
| A-R12 | A0/A1 우선, 신규 상태는 독립 자료 확보 시 승격. 목표 DUV 실측 합격 전 validated 금지 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf ; https://doi.org/10.1038/s41540-023-00325-1 ; https://doi.org/10.2494/photopolymer.37.81 |
