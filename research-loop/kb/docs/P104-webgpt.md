---
id: P104-webgpt
question_id: P104
domain: common-engine
source: webgpt
title: 석고 가습 뒤 탈착 시 수분 이력의 복원
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 첫 가습 종료점 이외 탈착·열결합 미검증
---
# P104 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P104 연구 보고서 — 습도 반전 이후 석고의 탈습 예측과 열·수분 연성 검증

조사 기준일: 2026-11-28. 일반 웹 검색, 표준 발행기관, 학술 출판사, 대학 기관 저장소 및 공개 학위논문을 이용하였다. Deep Research는 사용하지 않았다.

## 0. 결론 및 판정

**추천: 기존 다공질 건조 모델의 수분 저장식에 이력 상태를 추가하고, 수증기압 기반의 수분 전달과 열수지를 보존하는 1차원 유한체적 모델을 첫 후보로 사용한다. 단, 현재 자료로는 독립 실험 정확도를 합격 처리하지 않는다.**

석고판의 흡습곡선과 탈습곡선이 다르다는 사실, 부분 흡습 이후의 탈습이 주 탈습곡선을 그대로 따르지 않는다는 사실에는 실측 근거가 있다. James 등(2010)의 석고판 모델 비교와 Michael(2009)의 공개 학위논문이 직접적인 근거이다. 석고 재료의 다중 반복·중첩 이력에 대한 2025년 Xie 등의 연구도 방향을 뒷받침한다. 그러나 특정 스캐닝 곡선의 보편적 계수, 모든 석고 제품으로의 전이 가능성, 이력 모델만 추가하면 온도 극값의 시각까지 정확해진다는 주장은 확립되지 않았다.

- James, J. C., Simonson, C. J., Talukdar, P., Roels, S. (2010), International Journal of Heat and Mass Transfer 53, 3638–3654. https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039
- Michael, James Christopher (2009), University of Saskatchewan, MSc thesis, 본문 및 부록 A/B. https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c
- Xie, Yue; Xie, Jingchao; Bai, Lu; Wang, Jingwen; Liu, JiaPing (2025), Construction and Building Materials 495, 143221. https://doi.org/10.1016/j.conbuildmat.2025.143221

이 보고서에서 실시한 별도 수치 예제는 Michael의 공개 물성 및 Van Belleghem 등의 공개 모델 계수를 사용한 1차원 시험이다. 무도장 석고판 Case 1에서는 이력 모델이 종료 질량 오차를 줄였으나, 미조정 대조 사례인 아크릴 도장 Case 4에서는 오히려 오차가 커졌다. 양쪽 사례 모두 온도 극값 시각의 뚜렷한 개선이 없었다. 따라서 예제는 이력 도입의 필요성을 탐색하는 **실패 가능성이 입증된 후보 시험**이지, 공통 물리 엔진의 실험 정확도 인증이 아니다.

| 조사 항목 | 판정 |
|---|---|
| 석고의 흡·탈습 이력 존재 | 확립: 해당 석고판 및 연구 시료에 대한 직접 실측 |
| 스캐닝 곡선과 이전 반전 상태 보존 | 타당한 모델 구조; 어떤 모델이 최선인지는 조건 의존 |
| 온도에 따른 포화수증기압, 흡·탈습 잠열 효과 | 확립된 열·질량 전달 구조 |
| 석고 고유의 비등온 이력 등온선 계수 및 과잉 흡착열 | not found: 본 조사에서 독립적인 수치 범위 확보 못함 |
| 공개 단일 흡·탈습 주기 질량 및 내부 온도 표 | 확인: Michael (2009), 부록 B |
| 공개 반복 RH 실험의 질량과 챔버 온도 | 확인: 복수 연구, 주로 그래프 |
| 동일 석고 시편의 다중 RH 주기 전체에 대한 동기화된 질량·제품 내부 온도 수치 원자료 | not found |
| 엔진 채택·독립 검증 합격 | 보류; 현재 수치 예제의 대조 사례 결과도 불합격 방향 |

**범위 가정.** 경화된 다공질 이수석고(CaSO₄·2H₂O), 석고 플라스터 및 종이 피복 석고판의 상온 수증기 흡·탈습을 대상으로 한다. 제품별 물성은 분리한다. 소성·재수화·자유수 건조·응축·염 이동·화학 반응을 같은 모델로 처리하지 않는다. 공통 엔진은 기존 구조화 입력/CAD, 물리 모델 조합, 후보 설정값 탐색, 상태 저장·복원 기능을 갖추었다는 프로젝트 제공 설명을 따른다. 내부 37점 석고 흡습 비교의 최초 가습 종점 RMSE 0.832 g, 65/100 성숙도, 측정 피드백 4/10, 독립 실험 정확도 인정 0건은 내부 감사 수치(02-COMMON-ENGINE-BRIEF.md, 2026-11-28 작성, 11-23 감사)이며 외부 연구 결과가 아니다. 그 37점 데이터의 원 출처와 본 보고서의 Michael 표가 동일한지는 not found. 기존 엔진 코드도 이번에는 열람하거나 실행하지 않았다.

## 1. (a) 예측 대상, 관측 단위, 결정 시점의 정보

### 1.1 무엇을 예측하는가

운영적 정의: 외기 상대습도 또는 공급 수증기압이 반전된 시각 t_r 이후, 주어진 경계 조건과 초기 내부 상태에서 제품에 남아 있는 교환 가능한 수분, 질량 변화, 온도 및 목표 수분 도달 시각을 예측한다.

기준량은 ISO 12571:2021, Hygrothermal performance of building materials and products — Determination of hygroscopic sorption properties, 제3판 §3 및 시험/계산 절차의 건량 기준 질량 함수로 잡는다. https://www.iso.org/standard/79595.html ; 공개 미리보기 https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A12571%3Aed-3%3Av1%3Aen

$$
u(t)=\frac{m(t)-m_d}{m_d},\quad
w(\mathbf x,t)=\rho_d(\mathbf x)u(\mathbf x,t)
$$

$$
m(t)=m_d+\int_V w(\mathbf x,t)\,dV,\qquad
\Delta m(t)=m(t)-m(t_0)
$$

여기서 m은 총 시편 질량(kg), m_d는 화학적 결정수를 보존하는 합의된 건조 기준 질량(kg), u는 건량 기준 수분율(kg/kg), w는 단위 겉보기 체적당 교환 가능한 수분(kg/m³), ρ_d는 건조 겉보기 밀도(kg/m³), V는 시편 체적(m³)이다. 이는 본 보고서에서 사용하는 질량 정의이다. 측정기 영점 기준 변화량 Δm은 절대 함수율 u와 동일하지 않으며 m_d를 알 수 없으면 u의 절대값을 실험에서 복원할 수 없다.

습도는 φ=RH/100 (무차원, 0–1), 수증기 분압은 p_v=φ p_sat(T) (Pa)로 정의한다. T는 절대온도(K), 표에 표시하는 온도는 °C이다. 동일 RH라도 T가 다르면 수증기압이 다르므로 RH만으로 공급 수분 상태를 규정하지 않는다. 근거: ASHRAE Handbook—Fundamentals, 2017, SI, Chapter 1, Psychrometrics, 포화 수증기압 식. https://handbook.ashrae.org/handbooks/f17/si/F17_Ch01/f17_ch01_si.aspx

### 1.2 관측과 의사결정의 구분

| 구분 | 정의 및 단위 | 엔진 입력/출력 |
|---|---|---|
| 관측 단위 | 개별 시편·재료 로트·시험 1회·반복 주기 번호 | specimen_id, lot_id, run_id, cycle_id |
| 기하 | 두께 L(m), 노출 면적 A(m²), 체적 V(m³), 면별 경계 종류 | CAD에서 얻되 종이·도장층 물성은 별도 등록 |
| 경계 조건 | 공급 T∞(K), RH∞(%), p_v∞(Pa), 유속(m/s), 압력(Pa) | 실험 재현은 실제 계측값, 미래 예측은 계획값/예측분포 |
| 내부 상태 | w_i(kg/m³), T_i(K), φ_i, 이력 H_i, 시간 t(s) | 각 유한체적의 상태; 현재까지 관측과 사전 물성으로 초기화 |
| 질량 출력 | Δm(g), u(kg/kg), Δm/A(g/m²) | 저울과 대응 |
| 온도 출력 | 표면 및 지정 깊이 T(°C) | 열전대 위치/측정 시간과 대응 |
| 의사결정 | 다음 습도·온도·유량 설정, 반전 시점 또는 건조 종료 시점 | 제약 만족과 비용 비교 |

이 표는 구현 제안이며 ISO 12571의 관측 정의, ISO 24353의 습도 변동 시험, Michael의 시편 및 센서 배치를 기반으로 한다. https://www.iso.org/standard/79595.html ; https://www.iso.org/standard/42167.html ; https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c

설정값 결정은 예를 들어 다음처럼 정의한다(본 보고서 제안).

$$
t_{\rm hit}=\inf\{t\geq t_r:\bar u(t)\leq u_{\rm target},\ 
T_{\min}\leq T(\mathbf x,t)\leq T_{\max}\}
$$

$$
\bar u=\frac{\int_V w\,dV}{m_d}.
$$

t_hit의 단위는 s, u_target은 kg/kg이다. 온도 조건이 전 제품에 필요한 경우 모든 셀에서 적용하며, 내부 최대 수분이 중요한 공정은 평균 수분 제약을 최대 셀 수분 제약으로 바꾼다. 온도·수분 허용치를 어떤 값으로 정해야 하는지는 제품 사양과 측정 불확도가 없으므로 not found.

### 1.3 반전은 외기에서 한 번, 내부에서 여러 번 일어날 수 있다

외기 습도 반전 시각은 실험 이벤트이다. 그러나 내부의 수분 이동 방향과 이력 가지의 전환은 각 셀의 상태 및 국소 수분 퍼텐셜에 따른다. 외기 RH가 낮아진 순간 모든 셀이 탈습으로 바뀐다고 강제하지 않는다. 국소 반전 시점은 질량전달 방정식으로 계산한다. 이 구분은 Künzel의 공간 분포 열·수분 방정식과 Goossens의 국소 스캐닝 수분용량 모델로부터 도출한 구현 원칙이다. https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; https://doi.org/10.6100/IR571306

t_r의 의사결정에서는 t_r까지의 실측 질량·온도, 재료의 독립 물성, 공급 설정 이력, 향후의 예정 공급 프로파일만 사용한다. 이후 실측 질량·제품 온도로 초기값을 역추정하거나 계수를 다시 맞춘 뒤 같은 주기를 검증이라 부르지 않는다. 실측 미래 경계를 사용하는 시험은 전달 모델 검증용이고, 예보된 경계를 사용하는 시험은 의사결정 성능 검증용이다. 두 시험을 분리하는 것은 본 보고서의 사전 판정 계약 제안이다.

## 2. (b) 표준과 열·수분 전달 모델

### 2.1 시험·계측 표준

| 문헌 | 활용 | 무엇을 증명하지 않는가 |
|---|---|---|
| ISO 12571:2021, 3판, §3, §7–8. https://www.iso.org/standard/79595.html | 평형 흡습/탈습 물성, 질량 기반 수분율 | 비평형 시간상수·반전 스캐닝 계수·내부 온도 시계열 |
| ISO 24353:2008, 1판, Amd 1:2021. https://www.iso.org/standard/42167.html | 등온 습도 변화의 흡·탈습 성능, 단일 또는 다중 주기 시험 | 비등온 제품의 열·화학 반응 검증 |
| Rode (ed.), Peuhkuri et al. (2005), DTU BYG Report R-127, NORDTEST project 04023. https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/ | 실내 재료의 일간 습도 순환과 moisture buffer value(MBV) | 임의 습도 이력에 대한 모델 정답 |
| EN 15026:2023, §4 포함. https://www.sis.se/en/produkter/construction-materials-and-building/structures-of-buildings/general/ss-en-150262023/ ; 공개 미리보기 https://www.standards.iteh.ai/catalog/standards/cen/65e1b928-ca9c-4a7a-ac09-7f9776e3e27b/en-15026-2023 | 시간 의존 열·수분 수치 모델, 재료와 경계 조건의 명시, 검증 원칙 | 특정 석고 스캐닝 법칙의 성능 보증 |
| IEA EBC Annex 41, Whole Building Heat, Air and Moisture Response. https://www.iea-ebc.org/projects/project?AnnexID=41 | 관련 공개 연구와 공동시험 계보 | 모든 원시 기록의 공개 또는 자유 재배포 |

ISO 12571 공개 미리보기에는 30–95% RH 범위에 적어도 네 측정점, 탈습 시작 ≥95% RH, 질량 일정 판정에 24시간 간격 연속 세 측정 및 총 질량 대비 0.1% 미만의 변화 조건이 제시된다. 시험체와 절차는 해당 판본 전문을 확보하여 확정해야 한다. 제품별 시험에 이 조건을 그대로 채택하기 전에 건조 기준이 결정수 손실을 일으키지 않는지 확인한다. 출처: https://cdn.standards.iteh.ai/samples/79595/588b9e4182f942678962a913e54f6984/ISO-12571-2021.pdf

NORDTEST의 대표 조건은 23°C, 75% RH에서 8 h, 33% RH에서 16 h이다. 실용 MBV는 노출 면적과 RH의 퍼센트포인트 차로 나눈 질량이다.

$$
MBV_{a,k}=\frac{m_{H,k}-m_{L,k}}{A(75-33)},\qquad
MBV_{d,k}=\frac{m_{H,k}-m_{L,k+1}}{A(75-33)}
$$

여기서 m은 g, A는 m², k는 주기, H/L은 고습/저습 단계 끝 또는 다음 단계 시작을 뜻한다. 단위는 g/(m²·%RH), 분모는 42 퍼센트포인트이지 0.42가 아니다. 면적·주기·온도를 바꾸면 MBV 하나로 서로 다른 전달 조건을 동일시할 수 없다. 공식 보고서: https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/ ; 프로토콜의 표면 유속 및 반복 안정 조건을 재현한 공개 실험 §2.1.1: https://www.mdpi.com/1996-1944/16/8/3284

### 2.2 지배 방정식: 수분 보존

Künzel, H. M. (1995), Simultaneous Heat and Moisture Transport in Building Components, Fraunhofer IRB Verlag, §§2.2–2.5, 3.1(특히 식 51–52); Künzel, H. M. & Kiessl, K. (1997), International Journal of Heat and Mass Transfer 40(1), 159–167. https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; https://doi.org/10.1016/S0017-9310(96)00084-1

본 보고서는 해당 보존식을 다음 기호로 정리한다.

$$
\frac{\partial w}{\partial t}=-\nabla\cdot(\mathbf j_v+\mathbf j_l)
$$

$$
\mathbf j_v=-\delta_p(w,T)\nabla[\phi p_{\rm sat}(T)],\qquad
\mathbf j_l=-D_w(w,T)\nabla w
$$

| 기호 | 물리량 | SI 단위 |
|---|---|---|
| j_v, j_l | 수증기, 액상 수분 질량 플럭스 | kg/(m²·s) |
| δ_p | 재료의 수증기 투과계수 | kg/(m·s·Pa) |
| D_w | 수분함량 구배 기준 액상 수분 확산계수 | m²/s |
| w | 교환 가능한 수분 체적 밀도 | kg/m³ |
| φ | 상대습도 분율 | 1 |
| p_sat | 포화수증기압 | Pa |
| μ | 재료 수증기 확산 저항계수 | 1 |

수증기 투과계수는 δ_p=δ_air/μ로 표현할 수 있다. EnergyPlus 25.2 Engineering Reference, Combined Heat and Moisture Transfer(HAMT) 문서의 공기 수증기 투과 상관식:

$$
\delta_{\rm air}=\frac{2.0\times10^{-7}T_K^{0.81}}{p_{\rm amb}}
$$

T_K는 K, p_amb는 Pa이며 이 경험식의 결과는 kg/(m·s·Pa)이다. 출처: https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/combined-heat-and-moisture-transfer-hamt.html

유효 습도 확산계수를 일정 T 및 가지에서만 유도하면,

$$
D_{\phi,{\rm eff}}=\frac{\delta_p p_{\rm sat}}{\xi_\phi}+D_w,
\quad \xi_\phi=\left(\frac{\partial w}{\partial\phi}\right)_{T,H},
$$

D_φ,eff는 m²/s, ξ_φ는 RH 분율당 kg/m³이다. 따라서 w에 따른 저장용량과 투과계수 모두를 무시한 단일 일정 D는 일반적 이력 조건에 적용할 물성이 아니다. T 구배에서는 ∇p_v=p_sat∇φ+φ(dp_sat/dT)∇T 항을 보존한다. 위 유효 확산계수는 위 보존식의 등온 국소 선형화에서 유도했으며 Künzel 및 EnergyPlus와 일관된다. 석고 제품군 전체의 독립 측정 D_w(w,T) 범위: not found. 이 보고서의 상온 수증기 지배 시험에서는 j_l=0을 가정한다. 결로, 액상 접촉, 자유수가 있는 경우 그 가정을 중지한다.

### 2.3 열수지와 온도 의존성

수분 이동에 따른 잠열을 포함하는 Künzel 계열의 감열 근사:

$$
C_{\rm eff}\frac{\partial T}{\partial t}=
\nabla\cdot(\lambda\nabla T)-L_v\nabla\cdot\mathbf j_v,\quad
C_{\rm eff}\simeq\rho_dc_d+w c_w
$$

여기서 C_eff는 J/(m³·K), λ는 W/(m·K), c_d와 c_w는 각각 건조 재료와 물의 비열 J/(kg·K), L_v는 물의 증발잠열 J/kg이다. 수증기 유입이 국소 수분 증가를 일으키는 단순화에서는 가열, 유출에서는 냉각 방향이다. 고체와 수분의 완전 엔탈피 보존 형태로 구현할 수도 있지만 기체/액상 엔탈피 및 잠열을 중복 계상하면 안 된다. 출처: Künzel(1995) 식 51–52 https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; EnergyPlus 25.2 HAMT https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/combined-heat-and-moisture-transfer-hamt.html

공기 측 경계에서 내부 방향을 양으로 잡으면

$$
j_{\rm in}=\beta_p[p_{v,\infty}-p_{v,s}],\quad
q_{\rm conv,in}=h[T_\infty-T_s].
$$

β_p는 kg/(m²·s·Pa), h는 W/(m²·K), q_conv,in은 W/m²이다. 표면과 격자 중심 사이의 반셀 저항 및 피복층 저항을 직렬 처리한다. 도장 효과를 측정된 유효 β로 이미 대체했다면 동일 도장층의 저항을 다시 더하지 않는다. 근거: Michael(2009) §2 및 Van Belleghem et al.(2010) https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; https://doi.org/10.1016/j.buildenv.2010.05.011

비등온 모델에는 두 층의 온도 연성이 있다.

1. **우선 도입할 확립된 전달 연성:** p_sat(T), δ_air(T,p), 전도, 수증기 흡·탈습 잠열.
2. **별도 물성 검증이 필요한 평형 연성:** 동일 수분함량·동일 이력에서 평형 RH가 T에 따라 이동하는 효과, 흡착열과 자유수 증발잠열의 차이.

평형 상태의 국소 미분 관계는

$$
\dot w=\xi_\phi\dot\phi+\xi_T\dot T+
\left(\frac{\partial w}{\partial H}\right)_{\phi,T}\dot H
$$

이다. ξ_T는 kg/(m³·K)이다. 이력 갱신을 이미 포함한 유효 접선 용량을 쓰는 구현에서는 마지막 항을 다시 합산하지 않는다. 온도별로 같은 이력·함수율에서 평형 분압을 측정할 수 있다면 Clausius–Clapeyron 관계에서 유도한 등량 흡착열을 사용할 수 있다.

$$
q_{st}=-R_v\left(\frac{\partial\ln p_v}{\partial(1/T)}\right)_{w,H},
\quad q_{\rm excess}=q_{st}-L_v
$$

R_v는 물의 기체상수(J/(kg·K)), q_st와 q_excess는 J/kg이다. 이 식의 미분은 실제 평형 자료에서 평가해야 하고 비평형 시간 시계열의 단순 회귀와 동일하지 않다. 포화압 및 물의 기초 열역학 자료: ASHRAE Fundamentals 2017 Chapter 1 https://handbook.ashrae.org/handbooks/f17/si/F17_Ch01/f17_ch01_si.aspx ; Harvey (1998), NISTIR 5078, Thermodynamic Properties of Water https://www.nist.gov/system/files/documents/srd/NISTIR5078.htm

석고의 분리 측정 q_excess(w,H,T), ξ_T 및 온도별 스캐닝 계수의 신뢰 가능한 수치 범위는 not found. 따라서 수증기압·잠열 연성만 구현해도 '비등온 이력 등온선까지 검증'으로 부르지 않는다.

### 2.4 후보 B: 이력 없는 기준 모델

기준 B는 흡습 등온선 w=w_a(φ)만 사용하고 동일한 수분 이동/열수지/경계를 갖는다. 이 선택은 기존 엔진을 직접 확인한 것이 아니라 재현 실험의 명시적 비교 대상이다. 기존 엔진의 실사용 모델이 다르다면 후속 연구에서 동일 조건의 기준 B_prod를 추가한다.

단순 흡·탈습 가지 전환으로 w=w_a 또는 w_d를 즉시 재대입하는 방법은 반전 순간 보존 상태가 불연속으로 바뀔 수 있다. 이를 채택하지 않는다. 질량이 보존되는 역변환 w→φ와 국소 이력 접선 용량을 사용한다. 근거: James 등(2010) 비교 연구 https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 ; Goossens(2003) 스캐닝 용량 모델 https://doi.org/10.6100/IR571306

### 2.5 후보 H1: 부분 스캐닝 곡선, Pedersen 계열 수분용량 모델

Goossens, E. L. J. (2003), Eindhoven University of Technology 박사논문, Chapter 6, §6.6, 식 6.6.3–6.6.4. https://doi.org/10.6100/IR571306 ; https://research.tue.nl/files/2175216/200313579.pdf

주 흡습곡선 w_a와 주 탈습곡선 w_d 사이의 위치를 다음처럼 정한다.

$$
s=\frac{w-w_a(\phi)}{w_d(\phi)-w_a(\phi)},\quad
\xi_a=\frac{dw_a}{d\phi},\quad\xi_d=\frac{dw_d}{d\phi}
$$

$$
\xi_{\rm d,scan}=s^2\xi_d+\gamma_d(1-s)^2\xi_a,\qquad
\xi_{\rm a,scan}=\gamma_a s^2\xi_d+(1-s)^2\xi_a.
$$

s 및 γ는 무차원, ξ는 RH 분율당 kg/m³이다. 논문의 형태에서 γ∈[0,1]을 사용한다. 수분이 감소할 때 첫 식, 증가할 때 둘째 식을 사용한다. 등온 구간에서는 dw=ξ_scan dφ로 갱신할 수 있다. 반전 시 기존 w, φ, s를 유지하고 이후 접선만 변경한다.

Goossens의 소형 파라핀 피복 석고 시편에 대한 적합 사례에서는 γ_a=γ_d=0.43이 사용되었다. 이것은 해당 자료에 맞춘 값이지 독립적으로 측정한 보편적 석고 상수는 아니다. 도장 시편의 물성 적합에서는 유효 두께/투과계수의 문제도 나타난다. 출처: https://research.tue.nl/files/2175216/200313579.pdf, Chapter 6. γ의 제품군간 범위와 신뢰구간: not found.

한계:

- 주 가지 간격이 0이 되거나 교차하는 곳에서 s의 계산이 불안정하다. 외삽하여 분모가 0인 식을 그대로 평가하지 않는다.
- 스캐닝 상태가 연속이라는 사실만으로 반복 폐곡선의 정확한 닫힘이나 모든 중첩 반전의 기억이 보장되는 것은 아니다.
- 관측 드리프트와 모델 자체의 반복 드리프트를 분리해야 한다.
- 온도가 변할 때 가지 방향이 w 변화인지, 평형 수분 퍼텐셜 변화인지 선택해야 한다. 본 보고서의 수치 예제는 w 변화 부호를 쓰는 등온 등온선 근사이다. 비등온 가지 선택과 과잉 흡착열은 미검증이다.

이상의 한계는 식의 구조에서 도출한 분석이며, 2025년 Xie 등의 다중 주기 실험 연구가 보다 복잡한 이력 구조의 비교 필요성을 뒷받침한다. https://doi.org/10.1016/j.conbuildmat.2025.143221

### 2.6 후보 H2: 독립 영역(Preisach/Mualem 계열) 또는 열역학 이력

Mualem, Y. (1974), Water Resources Research 10, 514–520, https://doi.org/10.1029/WR010i003p00514 ; Mualem, Y. (1977), Water Resources Research, https://doi.org/10.1029/WR013i004p00773 . 이들은 다공질 매질의 이력에 관한 고전적 방법이며 석고 전용 독립 계수의 출처가 아니다.

공통 엔진에 이식할 수 있는 독립 영역의 이산 표현(본 보고서의 설명용 구조)은

$$
w(\phi,H)=w_{\rm rev}(\phi)+\sum_{j=1}^{N}a_j q_j,\qquad
q_j(t^+)=
\begin{cases}
1,&\phi\ge\alpha_j,\\
0,&\phi\le\beta_j,\\
q_j(t^-),&\beta_j<\phi<\alpha_j.
\end{cases}
$$

a_j≥0은 영역의 저장량(kg/m³), q_j는 0/1 이력 상태, 0≤β_j≤α_j≤1은 탈습/흡습 임계 습도, w_rev는 가역 성분(kg/m³)이다. 연속 분포에서는 합을 임계값 평면의 적분으로 바꾼다. 이런 구조의 귀환점 기억과 wiping-out 특성은 독립 영역 모델의 가정에서 나오는 것이지 실제 모든 석고가 반드시 따르는 법칙이 아니다. 온도 의존 임계값, 비가역 노화 등은 별도 모델이다.

Xie, Yue; Xie, Jingchao; Bai, Lu; Wang, Jingwen; Liu, JiaPing (2025), Construction and Building Materials 495, 143221. https://doi.org/10.1016/j.conbuildmat.2025.143221 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0950061825033720

출판사 초록/검색으로 확인되는 결과는 세 종류 석고계 광물의 반복 이력, 다중 순환의 안정화 경향, 중첩 루프 및 독립 영역 모델과 열역학 모델의 비교이다. 보고된 상대오차 범위는 독립 영역 모델 −5~43%, 열역학 모델 −10~8%이다. 이 값은 저자들이 보고한 해당 시험의 상대오차 범위로만 기록한다. 본문은 접근 제한으로 열지 못했으므로 오차의 정확한 분모, 시료 조성·시험 RH/T·개별 계수·원시자료·완전한 모델 식은 not found. 초록의 대략적인 안정화 주기(세 주기 이후 경향)를 보편적인 수렴 주기나 보증으로 채택하지 않는다. 위 수치는 RMSE가 아니다.

H2의 추천 순위는 H1보다 후순위이다. 이유는 H1이 기존 보존식에 작은 변경으로 붙일 수 있는 탐색 모델이고, H2는 반전 이력에 대한 별도 자료가 충분해야 식별할 수 있기 때문이다. H1의 반복 드리프트가 반복 실측과 불일치하면 H2를 반드시 비교한다. 이 순위는 연구 설계상의 선택이며 논문의 성능 순위 단정이 아니다.

## 3. (c) 계수와 실측 범위, 전이 가능 조건

### 3.1 동일 시험계의 물성 및 경계 계수

핵심 원자료: Michael(2009), 부록 A 및 Tables 2.1–2.3. https://harvest.usask.ca/server/api/core/bitstreams/ac5651b3-ab3f-4b84-b70a-f3e1ed2b8a34/content ; 캐나다 국립도서관 대체본 https://www.collectionscanada.ca/obj/thesescanada/vol1/SSU/TC-SSU-04302009122626.pdf

보완 모델: Van Belleghem, M., Steeman, H.-J., Steeman, M., Janssens, A., De Paepe, M. (2010), Building and Environment 45, 2485–2496, https://doi.org/10.1016/j.buildenv.2010.05.011 ; 공개 저자 원고 https://backoffice.biblio.ugent.be/download/1095336/6745251

| 물성 | 보고 값/범위 | 조건과 출처 | 전이 제한 |
|---|---:|---|---|
| 석고판 겉보기 밀도 ρ_d | 690 kg/m³ | Michael 부록 A, Van Belleghem Table 1 | 같은 시료 기준 |
| 건조 비열 c_d | 840 J/(kg·K) | Van Belleghem Table 1 | 다른 조성/피복에 보편값 아님 |
| 열전도도 λ | 0.198 W/(m·K) | 두 연구의 석고판 | 수분/온도별 λ 표 not found |
| 공극률 | 0.419 | Van Belleghem Table 1, 무차원 | 연결 공극 및 모세관 계수와 동일하지 않음 |
| 판 두께 | 12.5 mm/장, 3장 적층 37.5 mm | Michael §2 | 실제 계면 저항 분리 값 not found |
| 노출 면적 | 0.500×0.280=0.140 m² | Michael §2, 면적은 산술 계산 | 측면 테이프, 동일 형상 |
| h | 3.45–4.61 W/(m²·K) | Re 2,000–5,000, Michael Table 2.3 | 해당 유동 덕트/상관식 |
| β_p 무도장 | 2.41×10⁻⁸–3.22×10⁻⁸ kg/(m²·s·Pa) | 같은 Re 조건, Michael Table 2.3 | 임의 유속, 충돌 분사에 전이 금지 |
| 유효 β_p 아크릴 도장 | 1.18×10⁻⁹ kg/(m²·s·Pa) | Case 4, Re 2,000, Michael Table 2.3 | 도막/두께/표면 계수의 합성 |
| 유효 β_p 라텍스 도장 | 7.31×10⁻¹¹ kg/(m²·s·Pa) | Case 5, Re 2,000, Michael Table 2.3 | 같은 도장 조건만 |
| 증발잠열 L_v | 예제 채택 2.45×10⁶ J/kg | 상온 물의 근사; NISTIR 5078 https://www.nist.gov/system/files/documents/srd/NISTIR5078.htm | 석고 고유의 흡착열 측정값 아님 |

h, β는 보고된 유동 및 피복 조건의 계수이지 모든 석고판의 독립 재료 상수가 아니다. 서로 다른 논문에서 인용되어도 같은 공동시험 계통의 물성일 수 있으므로 독립 반복 측정으로 세지 않는다. Van Belleghem의 물성 민감도에 쓰인 ±5% 등은 저자가 정한 입력 변화로, 자동으로 실측 불확도 또는 신뢰구간이 되는 것은 아니다.

Michael 부록 A.1의 등가 공기층 두께 s_d(m)를 μ=s_d/L_board로 변환한 예:

| RH (%) | 보고 s_d (m) | 계산 μ (무차원, L_board=0.0125 m) |
|---:|---:|---:|
| 5 | 0.136 | 10.88 |
| 30 | 0.128 | 10.24 |
| 50 | 0.115 | 9.20 |
| 70 | 0.095 | 7.60 |
| 95 | 0.063 | 5.04 |

출처: Michael(2009), Appendix A.1, 위 원문 URL. μ의 감소는 해당 판의 습도별 측정치이다. 이를 석고 분말, 경화 플라스터, 다른 종이 피복에 복사할 수 없다. 재료 수증기 투과 시험은 제품에 맞는 별도 평형 측정으로 등록한다.

### 3.2 흡습·탈습·부분 탈습의 직접 수치

Michael(2009), Appendix A.2에서 다음 값을 선별하여 단위와 분모를 맞췄다. 원문 https://www.collectionscanada.ca/obj/thesescanada/vol1/SSU/TC-SSU-04302009122626.pdf

| RH (%) | 주 흡습 u (kg/kg) | 주 탈습 u (kg/kg) | 부분 탈습 u (kg/kg, 79.5%에서 반전한 가지) |
|---:|---:|---:|---:|
| 94 | 0.0150 | 0.0150 | 해당 없음 |
| 79.5 | 0.0066 | 0.0099 | 0.0066 |
| 53 | 0.0035 | 0.0068 | 0.0052 |
| 33 | 0.0025 | 0.0048 | 0.0032 |

53%에서 주 가지 차는 0.0033 kg/kg=3.3 g/kg이고, 부분 탈습과 주 흡습의 차는 0.0017 kg/kg=1.7 g/kg이다(표로부터 계산). 같은 RH에서 다른 수분 상태가 존재한다. 33%에서 부분 가지 값은 주 탈습 값을 그대로 적용한 것보다 낮다. 이 자료는 특정 온도·시편·전처리 및 반전 경로의 결과이다. 94%의 가지 일치 자체를 모든 상대습도나 모든 재료의 수학적 성질로 확대하지 않는다.

Michael 부록 A.3의 실험실간 분산 사례: RH 70%에서 평균 u=0.005007, 최소 0.004400, 최대 0.006250 kg/kg; RH 80%에서 평균 0.006719, 최소 0.0053, 최대 0.0080 kg/kg. 33% 기준점 고정 등을 포함하는 자료/민감도 구성의 범위이며 통계적 95% 구간은 아니다. 공동시험 근거: Roels et al. (2010), International Journal of Heat and Mass Transfer 53, 5355–5363, https://doi.org/10.1016/j.ijheatmasstransfer.2010.07.020 ; Michael Appendix A.3, https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c

### 3.3 재현 가능한 해석식 계수

Van Belleghem et al.(2010), 식 10–12 및 Tables 1–2, 공개 원고 https://backoffice.biblio.ugent.be/download/1095336/6745251

해당 연구의 평균 물성 맞춤식을 다음처럼 전사한다. w의 단위는 kg/m³이다.

$$
w_a=\frac{\phi}{a\phi^2+b\phi+c},\quad
a=-0.81655,\ b=0.85157,\ c=0.011176
$$

$$
w_d=A_d(1-\ln\phi/B_d)^{-1/C_d},\quad
A_d=13.91382,\ B_d=0.079139,\ C_d=1.944272
$$

$$
\mu(\phi)=\frac{10.68205}{1+1.229557\phi^{2.983921}}.
$$

φ는 무차원, 따라서 첫 식의 a,b,c는 m³/kg, A_d는 kg/m³, B_d,C_d 및 μ 식의 수치는 무차원이다. 피팅 계수이며 독립적 물리상수는 아니다. 논문의 투과계수 민감도용 μ 분자 매개변수의 범위는 8.24–13.2이나 다른 형상 매개변수도 함께 달라지므로 이를 독립적인 μ 불확도 분포로 해석하지 않는다.

미분은 위 식으로부터 계산한다.

$$
\xi_a=\frac{c-a\phi^2}{(a\phi^2+b\phi+c)^2},\quad
\xi_d=\frac{w_d}{C_d B_d\phi(1-\ln\phi/B_d)}.
$$

이 식을 전 영역에 사용하지 않는다. 흡습식과 탈습식의 교차 부근 및 φ→0, φ→1의 거동을 검토해야 한다. 특히 직접 부분 탈습 표는 33–79.5% RH 점을 포함하므로 그 아래의 H1 스캐닝은 이 보고서에서 외삽으로 표시한다. 수치 예제의 국소 φ가 일부 33% 아래로 내려간다는 점은 한계에 포함했다.

### 3.4 다른 석고 제품 및 반복 실험의 보고 범위

| 연구 | 조건 | 직접 보고 또는 확인된 수치 | 사용 한계 |
|---|---|---|---|
| Ramos, N. M. M. & de Freitas, V. P. (2004), Buildings IX, ASHRAE, Table 4. https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/028_Ramos.pdf | 20°C, RH 65↔85%, 일간 6주기 | 무도장 석고 플라스터 평균 일간 교환 27.0 g/m², 6주기 잔류 21.3 g/m²; 석고판 25.2, 3.0 g/m²; 도장 석고 플라스터 4.1, 2.5 g/m² | 재료/도장 의존, 내부 T 원자료 not found |
| Cascione, V., Hagentoft, C.-E., Maskell, D., Shea, A., Walker, P. (2020), Applied Sciences 10(21), 7665, Tables 1,3–4. https://doi.org/10.3390/app10217665 | 사인/삼각형 습도 변동, 서로 다른 주기 | 석고 플라스터 856±10 kg/m³, 공극률 61.91±1.5%, μ=8.84±2.1; 삼각 12/12h 질량 진폭 범위(peak-to-peak) 59.83 g/m², 72/72h 142.69; 사인 12/12h 72.25, 72/72h 181.07 g/m² | 석고판과 다른 재료, 보고된 ±값을 새 시편 신뢰구간으로 해석 금지; 질량 위상 지연을 제품 T 극값과 혼동 금지 |
| Ronzino, A., Corrado, V. (2015), Energy Procedia 78, 1501–1506. https://doi.org/10.1016/j.egypro.2015.11.177 | 10 mm 플라스터, 약 22°C, 30–50, 50–70, 70–90% RH 순환, 60 s 질량 측정 | 약 30일 시험, 습도 의존 투과성 추정 | 정확한 수치표의 독립 δ_p 범위 not found; 역적합 결과를 독립 물성으로 보지 않음 |
| Pungercar, V. (2023), TUM 박사논문, 부록 Fig.22–23. https://mediatum.ub.tum.de/doc/1688754/1688754.pdf | RH 30–80%, 21°C 및 27°C, 반복 흡·탈습 | 석고 질량 증가 및 잔류 질량의 반복 거동 | 시료·측정 형식 상이, 동기화 수치 원자료 not found |

수치의 단위를 통일해도 물성이 같다는 의미는 아니다. 690 및 856 kg/m³의 차이는 서로 다른 자료의 서로 다른 제품 값이라는 점에서 전이 위험을 보여준다. 범위 690–856 kg/m³를 석고 전체의 통계적 분포로 채택하지 않는다.

### 3.5 운영 영역 및 중단 조건

첫 도입은 상온 경화 석고의 비응축 수증기 전달에 한정한다. 연구에서 확보한 석고판 정량 검증 조건은 대략 실내 22–24°C, 30–72% RH, 일방향 면 노출, Re 2,000 또는 5,000인 Michael 사례이다. 다른 석고 플라스터에 대한 18–28°C 온도 순환 자료가 존재하지만, 같은 석고판 물성의 전이 증명은 아니다. 근거: Michael(2009) Tables 2.1–2.3 https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; Cascione et al.(2021), Journal of Building Engineering 34, 101890 https://doi.org/10.1016/j.jobe.2020.101890

다음은 중단 또는 새 물성 시험이 필요한 조건(공학적 권고)이다.

- 국소 φ 및 온도가 보정 범위를 벗어나거나 주 등온선의 순서가 역전되는 경우: extrapolation 플래그; 음의 용량/0 분모 금지.
- 포화/응축, 액상수 접촉, 초기 젖은 슬러리: 수증기 단일 이동 모델 중단, 액상 전달 및 필요 시 반응 모델 별도.
- 다공성 변화, 종이 피복·도장·계면 손상, 서로 다른 석고 조성: 별도 재료 카드와 실험.
- 고온 및 장시간 열 이력: 결정수 손실을 수분 탈착으로 해석하지 않는다. 석고 탈수/결정상 변화의 정확한 보편 온도 경계는 not found. 온도뿐 아니라 시간·수증기압 조건의 영향을 구분해야 한다. 관련 실험: https://doi.org/10.1617/s11527-024-02404-z ; Annex 41 건조 방법 보고서 https://bwk.kuleuven.be/bwf/projects/annex41/protected/data/ORNL%20Oct%202004%20Paper%20A41-T2-US-04-6.pdf

고온으로 건조한 질량을 무조건 m_d로 지정하지 않는 것이 중요하다. 기준 건조 절차, 결정수 보존 확인, 측정기 영점·부력 보정을 기록한다. 특정 제품에 적합한 건조 온도/시간 및 화학반응 계수는 not found.

## 4. (d) 공개 검증 자료 조사: 온도와 질량이 실제로 무엇을 측정했는가

### 4.1 우선 사용할 정량 자료 — Saskatchewan

Michael, James Christopher (2009), University of Saskatchewan MSc thesis. 기관 서지 https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; 본문 https://harvest.usask.ca/server/api/core/bitstreams/ac5651b3-ab3f-4b84-b70a-f3e1ed2b8a34/content ; 대체 공개 PDF https://www.collectionscanada.ca/obj/thesescanada/vol1/SSU/TC-SSU-04302009122626.pdf

관련 논문: James, J. C., Simonson, C. J., Talukdar, P., Roels, S. (2010), International Journal of Heat and Mass Transfer 53, 3638–3654, https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039

장점: Chapter 2에 장치와 경계, Appendix A에 별도의 재료 물성, Appendix B에 질량과 내부 온도/RH 실험값이 있다. 같은 실험의 다른 시계열을 대응할 수 있으나 질량과 센서의 기록 시각이 정확히 같지 않으므로 각각 원 시간축을 보존한다. 적층 판 내부 온도 관측점은 노출면으로부터 12.5, 25 mm이다. 온도 측정 불확도 약 ±0.1°C, 내부 RH 약 ±2 퍼센트포인트, 공급 RH 약 ±1 퍼센트포인트, 질량 변화 약 ±2 g, Re 약 ±8%로 보고되었다. 불확도 정의와 적용 지점은 원문 §2 확인이 필요하다.

| Case | 초기 T/RH | 고습 단계 T/RH | 저습 단계 T/RH | 기간 | Re / 피복 |
|---|---|---|---|---|---|
| 1 | 23.3°C/30% | 23.8°C/71.9% | 22.5°C/29.6% | 24h+24h | 2,000, 무도장 |
| 2 | 23.7°C/32.1% | 23.6°C/71.2% | 23.6°C/31.9% | 8h+8h | 2,000, 무도장 |
| 3 | 22.7°C/31.6% | 23.2°C/71.4% | 23.2°C/30.9% | 24h+24h | 5,000, 무도장 |
| 4 | 24.0°C/34.6% | 23.2°C/72.2% | 23.2°C/30.8% | 24h+24h | 2,000, 아크릴 |
| 5 | 24.1°C/31.4% | 23.4°C/70.9% | 23.4°C/31.2% | 24h+24h | 2,000, 라텍스 |

원문 Tables 2.1–2.3. 값은 구간 요약 경계로, 실제 공급 시간 시계열은 별도이다. Appendix B.3 (Case 1), B.4 (Case 4)에서 이 보고서 수치 비교에 필요한 질량 종료값, 온도 극값 및 그 관측 시각을 확인했다.

주의: Case 1의 마지막 질량 기록은 47.95 h에서 +8.5 g이다. 앞서 42.26 h에서 −1.1 g, 46.32 h에서 +2.0 g으로 기록되어 종료 직전 반등이 존재한다. 23.95 h에서 +8.5 g, 20.34 h에서 +10.7 g이다. 이는 공개 표의 기록을 그대로 사용한 것이며 기기 결함인지 실제 경계 변동인지 정확한 원인은 not found. 원문 §2의 경계 안정성 문제를 고려하되, 보고서가 임의로 불리한 점을 삭제하지 않는다. Case 4는 23.98 h +5.6 g, 47.89 h +1.3 g이다.

중요한 구분: 논문의 장기 반복(예: 100주기)은 모델 시뮬레이션이다. 같은 시편을 연속 100번 반복한 실측 수치 원자료가 아니다. 단일 흡습 후 탈습의 시험과 반복 재현성 시험도 동일한 다주기 연속 기록으로 세지 않는다.

접근 및 권리: 기관과 캐나다 국립도서관에서 무료 열람 가능한 PDF이다. 논문 첫머리 permission 문구는 학술적 복제를 허가받을 수 있는 절차와 상업적 이용의 제한을 안내한다. 공개 열람을 CC0/재배포 라이선스로 간주하지 않는다. 수치 원시 파일 CSV의 별도 다운로드와 그 라이선스는 not found. 이 보고서는 필요한 관측 요약과 자체 계산만 제시하며 원문 표 전체를 복제하지 않는다.

### 4.2 반복 습도 자료 — 후보별 활용

| 자료와 URL | 반복 습도 및 질량 | T 관측의 종류 | 공개 형식·접근권 | 판단 |
|---|---|---|---|---|
| Cascione, Maskell, Shea, Walker (2021), Journal of Building Engineering 34, 101890. https://doi.org/10.1016/j.jobe.2020.101890 ; https://researchportal.bath.ac.uk/en/publications/the-moisture-buffering-performance-of-plasters-when-exposed-to-si/ | 석고 등 플라스터의 사인형/변동 RH 및 질량 곡선 | 시편 근처 챔버 공기 T/RH, 제품 내부 T 시계열 not found | Bath 공개 저자 원고, CC BY-NC-ND 표시; 원자료 라이선스/동기화 CSV not found | 외기 T를 입력으로 하는 질량 예측 및 비등온 RH 시험 |
| Cascione et al. (2020), Applied Sciences 10, 7665. https://doi.org/10.3390/app10217665 ; https://research.chalmers.se/en/publication/520218 | 사인·삼각·서로 다른 주기, 질량 진폭 및 지연 | 제품 내부 T 극값 비교용 원자료 not found | 공개 논문; 별도 raw data not found | 주기 변화에 대한 질량 검증 |
| Cascione, V. (2021), University of Bath PhD thesis. https://researchportal.bath.ac.uk/en/studentTheses/understanding-moisture-buffering-effects-in-the-indoor-environmen/ ; https://researchportal.bath.ac.uk/files/218688237/PhD_Thesis_Cascione_compressed.pdf | RH/T 변화 및 질량 그래프 | 실험별 환경 T; 내부 T 동기화 원자료 not found | 기관 공개 PDF, 별도 재사용 라이선스 not found | 위 논문과 같은 연구계통, 독립 재현 횟수로 중복 계산 금지 |
| Ronzino & Corrado (2015), Energy Procedia. https://iris.polito.it/bitstream/11583/2638054/1/1-s2.0-S1876610215019098-main.pdf ; https://doi.org/10.1016/j.egypro.2015.11.177 | 반복 RH 시험, 연속 질량 측정 | 앞/뒤 경계 T/RH; 내부 온도 극값용 수치 not found | 공개 논문; 별도 60초 자료 파일 및 재사용 권리 not found | 습도별 투과 특성·질량 검증 후보 |
| Pungercar (2023), Technische Universität München, Salt in building construction, Appendix Fig.22–23. https://mediatum.ub.tum.de/doc/1688754/1688754.pdf | 실제 반복 RH에서 석고 질량 변화, 다른 흡습 길이 | 실험 환경 T가 함께 표시됨; 제품 내부 온도 측정 확인 not found | 공개 학위논문 PDF; raw data 및 라이선스 not found | 반복 순환 잔류 질량의 정성 검증, 그림 추출은 허가/오차 검토 후 |
| Ramos & de Freitas (2004), Buildings IX. https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/028_Ramos.pdf | 일간 6주기, 질량 곡선 및 잔류량 표 | 설정 T 15/20°C 비교; 내부 T 시계열 not found | ORNL 공개 회의논문, ©2004 ASHRAE, 공개 열람과 재배포는 다름 | 실제 다주기 질량 드리프트 검증 |
| Xie et al. (2025), Construction and Building Materials. https://doi.org/10.1016/j.conbuildmat.2025.143221 | 석고계 광물 반복·중첩 이력 실험 보고 | 동기화된 제품 T/질량 자료 not found | 초록 확인; 본문 접근 제한, 데이터 접근 조건 not found | H1 vs H2 방법 근거, 수치 검증 자료로 아직 불가 |

Bath 연구의 공개 원고: https://purehost.bath.ac.uk/ws/portalfiles/portal/212266296/The_response_of_clay_plaster_to_temperature_and_RH_sinusoidal_variations_ELSEVIER_withCorrections_Copy_.pdf . 석고 플라스터의 명목 치수는 150×150×20 mm, 질량 기록 1 min, 저울 판독 0.01 g 수준이다. 환경 센서의 측정 대상은 공기이고, 온도 변동은 약 18–28°C, 습도 변동은 33–75% RH이다. 그 공기 온도 신호를 제품 온도 신호로 채점하지 않는다. 해당 보고서의 저울 판독 자릿수는 총 측정 불확도와 구분한다.

### 4.3 자료의 등급 및 조사 한계

- A: 시편/물성/경계/관측 위치가 정의되고 수치로 확인 가능한 시간–질량–제품 T. Michael의 단일 흡·탈습 구간이 이에 가장 근접한다.
- B: 반복 RH와 질량, 공기 T 경계를 그림 또는 표에서 확인 가능. 다주기 질량 검증용, 제품 내부 T 검증용은 아님.
- C: 초록·정성 그림·집계 오차만 확인. 모델 후보 선정에는 활용하지만 독립 정확도 합격은 불가.
- 완전한 A 등급의 다중 주기 공개 기계판독 원자료: **not found**.

조사 경로는 ISO/EN 표준, IEA/NORDTEST, Künzel/Fraunhofer, University of Saskatchewan, Eindhoven, Ghent, DTU, Bath, Chalmers, TUM, ORNL, Politecnico di Torino 및 관련 DOI를 교차 검색한 것이다. 여러 PDF 페이지 이미지 요청은 캐시 오류로 실패했다. 수치 표는 가능한 경우 공개 텍스트 및 캐나다 대체본을 대조했고, 확인하지 못한 그래프의 정밀 수치나 원자료를 만들어 넣지 않았다. 출판사 접근 제한으로 Xie 등의 본문 수식과 부록을 확인하지 못했다. 검색에서 찾지 못했다는 것은 존재하지 않는다는 뜻이 아니다.

## 5. (e) 재현 비교 — 질량 드리프트 및 온도 극값 시각

### 5.1 판정 지표

본 보고서의 제안 지표는 다음과 같다. 반복 흡·탈습의 잔류량 측정 관행과 MBV 근거: Rode et al.(2005) https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/ ; Ramos & de Freitas(2004) Table 4 https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/028_Ramos.pdf

주기 k의 시작 저습 종료 시각을 a_k, 고습 종료를 b_k, 다음 저습 종료를 a_{k+1}로 한다. 질량 m은 g로 환산한다.

$$
U_k=m(b_k)-m(a_k),\quad
R_k=m(b_k)-m(a_{k+1}),\quad
D_k=m(a_{k+1})-m(a_k)=U_k-R_k.
$$

U_k는 흡습 질량, R_k는 탈습 질량, D_k는 주기 잔류/드리프트(g/cycle)이다. D_k/A는 g/(m²·cycle), 누적 드리프트는 ΣD_k=m(a_{K+1})−m(a_1)이다. 동일 단계 끝을 비교하며 시간 경계 변경 시 새 주기를 정의한다. D_k가 0이어야 한다고 선험적으로 강제하지 않는다. 초기 비평형과 실제 이력에 따라 잔류량이 존재할 수 있다.

$$
e_{D,k}=\widehat D_k-D_k,\qquad
RMSE_m=\sqrt{\frac{1}{n_m}\sum_{j=1}^{n_m}[\widehat m(t_j)-m(t_j)]^2}.
$$

n_m은 유효 질량 관측점 수이며 RMSE는 g이다. 기준이 변화량인 경우 관측과 예측에서 같은 초기 시각의 질량을 빼고 비교한다. 샘플링이 불규칙하면 별도의 시간 가중 점수도 보고한다.

온도 극값 시각은 흡습 및 탈습 단계에서 독립적으로 정의한다.

$$
t^+_{k,z}=\arg\max_{a_k\le t<b_k}T_z(t),\quad
t^-_{k,z}=\arg\min_{b_k\le t\le a_{k+1}}T_z(t)
$$

$$
e^\pm_{t,k,z}=\widehat t^\pm_{k,z}-t^\pm_{k,z},\quad
MAE_t=\frac{1}{n_e}\sum_{k,z,\pm}|e^\pm_{t,k,z}|.
$$

z는 센서 깊이(m), n_e는 식별 가능한 극값 수, 시각 오차는 s 또는 h(명시)이다. 온도 극값의 크기 오차와 T−T∞의 위상도 별도 보고한다. 동일 값이 여러 시각에 관측되면 최초 시각을 대표값으로 정하고, 계측 불확도 내의 동점 후보 시각 집합을 별도로 남긴다. 극값 신호가 센서 분해능/불확도보다 작으면 timing unresolved로 표시하고 확정적으로 채점하지 않는다. 예측을 실측 센서 시간축으로 보간하여 관측 시각 분해능의 이점을 없앤다.

### 5.2 실시한 제한적 수치 비교

실제 공통 엔진이 아닌 독립 Python 유한체적 예제이다. 공개 계수만 적용하고 시험 출력값으로 계수를 최적화하지 않았다. Case 1은 개발용 비교, Case 4는 다른 피복 조건의 미조정 대조 사례이다. 이 사례들은 문헌을 읽으면서 이미 결과를 확인했으므로 진정한 사전 봉인·맹검 holdout은 아니다. 따라서 'pseudo-holdout'이라고 표시한다. 같은 실험계의 재료이고 피복만 바뀌므로 독립 실험실 검증도 아니다.

- 공통 입력: 두께 0.0375 m, 면적 0.14 m², ρ=690 kg/m³, c=840 J/(kg·K), λ=0.198 W/(m·K), h=3.45 W/(m²·K), 상온 L_v=2.45×10⁶ J/kg, 대기압 101325 Pa(가정).
- Case 1과 Case 4의 T/RH 및 유효 β는 §4.1 표와 §3.1을 사용한다.
- B: 주 흡습곡선만 사용. H1: 같은 곡선·투과성에 Goossens의 γ_a=γ_d=0.43 스캐닝 접선을 적용한다. 계수의 다른 제품 전이는 시험 가정이다.
- 격자 N=12, dt=5 s, 출력 60 s, 48 h. 1D 동질 적층, 뒤/옆 면 무플럭스, 액상 이동 없음, 감열 용량 일정, 등온선 자체의 온도 변화 없음. 실제 뒤쪽 열 경계의 독립 상세 값은 not found. 초기 RH/T는 구간 표의 평균값을 균일 상태로 적용한다. 실제 경계의 시간별 요동과 시편 각 장의 열 접촉은 모사하지 않았다.

계수 출처: Michael Appendix A & §2 https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; Van Belleghem(2010) 식 10–12 https://backoffice.biblio.ugent.be/download/1095336/6745251 ; Goossens(2003) §6.6 https://doi.org/10.6100/IR571306 ; EnergyPlus 25.2 HAMT https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/combined-heat-and-moisture-transfer-hamt.html ; ASHRAE 2017 Fundamentals Chapter 1 https://handbook.ashrae.org/handbooks/f17/si/F17_Ch01/f17_ch01_si.aspx

내부 face 사이의 수증기 투과계수는 조화평균, 노출면은 대류 저항+반셀 저항, 뒤쪽 플럭스 0으로 구성한다. 수분 플럭스 차이를 통해 w를 먼저 보존 갱신하고, 등온선에 따라 φ를 갱신한다. H1은 주 가지 사이의 상태를 유지한다. 가지를 벗어나면 두 번의 Newton 보정을 하는 근사이며 일반 해석기의 견고한 제약 풀이를 대체하지 않는다.

### 5.3 계산 결과 1 — 단일 주기 잔류 질량

실측 출처: Michael (2009), Appendix B.3 및 B.4, https://www.collectionscanada.ca/obj/thesescanada/vol1/SSU/TC-SSU-04302009122626.pdf . 계산값은 아래 코드의 출력이며 논문이 보고한 모델 결과가 아니다. 종료 실측 시각에 맞추어 예측을 보간했다.

| 사례 | 관측 종료시각(h) | 관측 D(g) | B 예측(g) | H1 예측(g) | B 부호오차(g) | H1 부호오차(g) |
|---|---:|---:|---:|---:|---:|---:|
| Case 1, 무도장(개발) | 47.95 | 8.500 | 0.456 | 4.840 | −8.044 | −3.660 |
| Case 4, 아크릴(pseudo-holdout) | 47.89 | 1.300 | 0.793 | 3.010 | −0.507 | +1.710 |

Case 1에서는 절대오차 8.044→3.660 g으로 감소, Case 4에서는 0.507→1.710 g으로 증가하였다. 이 수치만으로 이력 모델의 우월성을 선언할 수 없다. 특히 Case 4의 차이는 실험의 질량 변화 불확도 약 ±2 g 규모에 들어가므로 통계적으로 유의하다고 하지 않는다. Case 1의 종료 기록 반등을 삭제하지 않았다. 그 때문에 이 시험의 수치는 상온 석고의 물성 전이와 경계 재현 문제에 대한 민감도 지표이다.

### 5.4 계산 결과 2 — 제품 내부 온도 극값 시각

실측 온도는 12.5 mm와 25 mm 깊이. 각 깊이의 실측 기록 시각에서 예측값을 비교했다. 단위 h. 동점의 최초 시각을 사용한다.

| 사례/깊이 | 관측 최고/최저 시각 | B 최고/최저 | H1 최고/최저 | B 시각오차(+/−) | H1 시각오차(+/−) |
|---|---|---|---|---|---|
| Case 1 / 12.5 mm | 4.01 / 30.27 | 2.68 / 28.04 | 2.68 / 28.04 | −1.33 / −2.23 | −1.33 / −2.23 |
| Case 1 / 25 mm | 4.01 / 30.27 | 2.68 / 28.04 | 2.68 / 28.04 | −1.33 / −2.23 | −1.33 / −2.23 |
| Case 4 / 12.5 mm | 2.33 / 34.14 | 0 / 28.28 | 0 / 28.28 | −2.33 / −5.86 | −2.33 / −5.86 |
| Case 4 / 25 mm | 2.33 / 34.14 | 0 / 30.06 | 0 / 28.28 | −2.33 / −4.08 | −2.33 / −5.86 |

온도 크기 역시 확인하였다(°C, 각 단계 최고/최저, 본 보고서 계산).

| 사례/깊이 | 실측 | B | H1 |
|---|---|---|---|
| Case 1 / 12.5 mm | 24.8 / 22.3 | 24.652 / 21.820 | 24.652 / 22.176 |
| Case 1 / 25 mm | 24.9 / 22.3 | 24.731 / 21.749 | 24.731 / 22.134 |
| Case 4 / 12.5 mm | 24.2 / 23.1 | 24.000 / 22.839 | 24.000 / 22.944 |
| Case 4 / 25 mm | 24.2 / 23.2 | 24.000 / 22.809 | 24.000 / 22.914 |

Case 1 실측 최소값은 12.5 mm에서 30.27/32.03 h, 25 mm에서 30.27/32.03/34.22 h에 동점이다. Case 4 실측 최저는 12.5 mm에서 34.14/35.94/46.20/47.98 h, 25 mm에서 34.14/35.94/47.98 h에 동점이다. 특히 Case 4의 24.2°C 최고는 초기 측정값에 가까워 약 0.1°C의 분해능과 구분하기 어렵다. 따라서 Case 4 최고 시각은 대표치만 제시하고 정밀한 timing 검증으로 합격시키지 않는다. 출처: Michael Appendix B.3/B.4, 위 URL.

H1은 Case 1 최저 온도의 크기를 개선했으나 시각 개선이 없고 Case 4의 25 mm 최소 시각은 더 이른 방향으로 이동하였다. 결론: H1 단독 변경의 독립 정확도 합격을 주장하지 않는다. 국소 φ의 시뮬레이션 범위도 Case1 B 약 0.300–0.7031, H1 약 0.2963–0.7031; Case4 B 약 0.346–0.6375, H1 약 0.3120–0.6375로, H1의 일부 셀은 공개 부분 탈습 데이터의 최저 33%보다 낮다.

### 5.5 재현 코드

다음 코드는 Python 3 및 NumPy만 사용한다. 이번 계산을 재현하는 최소 예제이다. 온도 관측 시각과 종료 질량 요약은 논문에서 가져온 값이고 코드/계산 로직은 이 보고서에서 작성하였다. 원문 전체 시간별 관측표를 재배포하지 않는다. 사용한 수식과 수치의 출처는 §5.2에 전부 적었다.

~~~python
import numpy as np

def curves(x):
    A, B, C = -.81655, .85157, .011176
    a = x / (A*x*x + B*x + C)
    ap = (C-A*x*x) / (A*x*x+B*x+C)**2
    q = 1-np.log(x)/.079139
    d = 13.91382*q**(-1/1.944272)
    dp = d/(1.944272*.079139*x*q)
    return a,d,ap,dp

def psat(T):  # T in deg C, saturation over liquid water, Pa
    K = T+273.15
    return np.exp(-5800.2206/K+1.3914993-.048640239*K
                  +4.1764768e-5*K*K-1.4452093e-8*K**3
                  +6.5459673*np.log(K))

def run(case,hys,N=12,dt=5):
    Ti,pi,T1,p1,T2,p2,beta = case
    L,A = .0375,.14
    dx = L/N
    h,lam,C,Hv = 3.45,.198,690*840,2.45e6
    x = (np.arange(N)+.5)*dx
    T = np.full(N,Ti)
    phi = np.full(N,pi)
    w = curves(phi)[0]
    w0 = w.copy()
    times,mass,ts = [],[],[]
    res,minphi,maxphi = 0.,1.,0.
    steps = round(48*3600/dt)
    for i in range(steps+1):
        if i%round(60/dt)==0:
            times.append(i*dt/3600)
            mass.append(1000*A*dx*np.sum(w-w0))
            ts.append(np.interp([.0125,.025],x,T))
        if i==steps:
            break
        Ta,pa = (T1,p1) if i*dt<24*3600 else (T2,p2)
        a,d,ap,dp = curves(phi)
        P = phi*psat(T)
        perm = (2e-7*(T+273.15)**.81/101325
                /(10.68205/(1+1.229557*phi**2.983921)))
        j = np.r_[
            (pa*psat(Ta)-P[0])/(1/beta+dx/(2*perm[0])),
            2*perm[1:]*perm[:-1]/(perm[1:]+perm[:-1])
            *(P[:-1]-P[1:])/dx, 0.]
        dw = (j[:-1]-j[1:])/dx
        q = np.r_[(Ta-T[0])/(1/h+dx/(2*lam)),
                  lam*(T[:-1]-T[1:])/dx, 0.]
        T = T+dt*((q[:-1]-q[1:])/dx+Hv*dw)/C
        w = w+dt*dw
        if hys:
            s = np.clip((w-dt*dw-a)/(d-a),0,1)
            cap = np.where(dw<0,
                           s*s*dp+.43*(1-s)**2*ap,
                           .43*s*s*dp+(1-s)**2*ap)
        else:
            cap = ap
        phi = phi+dt*dw/cap
        for _ in range(2):
            a,d,ap,dp = curves(phi)
            if hys:
                phi = phi+np.where(w<a,(w-a)/ap,
                                   np.where(w>d,(w-d)/dp,0))
            else:
                phi = phi+(w-a)/ap
        res += dt*A*j[0]
        minphi = min(minphi,phi.min())
        maxphi = max(maxphi,phi.max())
    return (np.array(times),np.array(mass),np.array(ts),
            1000*(A*dx*np.sum(w-w0)-res),(minphi,maxphi))

cases = {
    1:(23.3,.30,23.8,.719,22.5,.296,2.41e-8),
    4:(24.,.346,23.2,.722,23.2,.308,1.18e-9)
}
# Actual T observation clocks [h]; endpoint mass clock [h],
# observed mass change [g], Michael Appendix B.3/B.4.
obs = {
    1:([0,2.68,4.01,6.66,7.98,10.18,11.95,14.17,15.96,
        18.18,19.97,22.20,24.04,26.26,28.04,30.27,32.03,
        34.22,35.97,38.16,39.92,42.11,44.33,46.13,47.91],
       47.95,8.5),
    4:([0,2.33,4.11,6.34,8.12,9.95,12.21,13.99,16.22,
        18.01,20.24,22.02,24.25,26.04,28.28,30.06,32.30,
        34.14,35.94,38.17,39.96,42.18,43.97,46.20,47.98],
       47.89,1.3)
}

def summarize(r,k):
    t,m,ts,res,dom = r
    ot,tm,om = obs[k]
    ot = np.array(ot)
    z = np.interp(ot,t,ts[:,0])
    z2 = np.interp(ot,t,ts[:,1])
    times = [(ot[ot<24][np.argmax(zi[ot<24])],
              ot[ot>=24][np.argmin(zi[ot>=24])]) for zi in (z,z2)]
    values = [(round(zi[ot<24].max(),3),
               round(zi[ot>=24].min(),3)) for zi in (z,z2)]
    return [round(np.interp(tm,t,m),3),
            round(np.interp(tm,t,m)-om,3),times,values,res,dom]

for k,c in cases.items():
    for hy in (False,True):
        print(k,hy,summarize(run(c,hy),k))
~~~

출력 순서는 종료 질량 변화(g), 종료 질량 부호오차(g), 깊이별 최고/최저 온도 시각(h), 깊이별 최고/최저 온도(°C), 수분 보존 잔차(g), 내부 RH 분율 범위이다. 이 수치 실행에서 수분 보존 잔차는 부동소수점 오차 수준(약 10⁻¹⁴ g)이었다. 이는 질량 플럭스 이산화가 보존적인지에 관한 구현 확인일 뿐 실험 정확도가 아니다. 독립 에너지 보존 잔차, 공간/시간 격자 수렴성, 전체 질량 RMSE, 다중 주기 정량 비교, 실제 엔진과 코드 동등성은 이번에 검증하지 않았다. 해당 수치에 대한 합격 판단은 not found / 미실시이다.

### 5.6 실제 반복 검증을 위한 사전 판정 계약

다음은 새 실험 및 향후 분석을 위한 재현 설계이다. 수치 기준을 문헌의 확립된 성능 한계처럼 제시하지 않는다.

1. 재료 로트별 시편 ID, 노출/차단면, 피복층, 건량 기준, 초기 등온선 가지, 온도 센서 좌표, 저울 교정과 시간 동기를 등록한다. ISO 12571 및 ISO 24353을 시험 근거로 삼는다. https://www.iso.org/standard/79595.html ; https://www.iso.org/standard/42167.html
2. 물성 시험은 예측 시험과 분리한다. 주 흡습/탈습 등온선, 중간 반전 여러 개, 습도별 μ, c, λ, 경계 h/β를 별도 측정한다. 18°C, 23°C, 28°C 같은 온도 레벨에서 온도별 평형 측정을 추가하는 것은 제안이다. 이 세 온도를 모든 제품의 표준으로 지정하는 근거는 not found. 참고 실험: https://doi.org/10.1016/j.jobe.2020.101890
3. 개발 시험: NORDTEST 방식 23°C, 33↔75% RH, 고습 8 h, 저습 16 h. 최소 세 시편, 반복 안정화까지. 5주기 이상을 관찰하는 설계는 초기 과도와 안정화 분리 목적의 제안이고, NORDTEST가 무조건 5주기를 요구한다는 뜻이 아니다. https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/
4. 별도 봉인 holdout: 동일 제품의 새로운 시편/로트와 RH 30↔70% 등 새 진폭, 24h+24h와 중첩 반전, 이후 18–28°C 공급 T 변동의 순서를 사전에 고정한다. 각 프로파일은 서로 다른 평가 구간으로 분리한다. 위 값들은 기존 연구 범위를 참고한 시험 제안이다. https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; https://doi.org/10.1016/j.conbuildmat.2025.143221 ; https://doi.org/10.1016/j.jobe.2020.101890
5. 동기화된 원자료: timestamp_s, specimen_id, cycle_id, chamber_T_C, chamber_RH_pct, pressure_Pa, air_velocity_m_s, balance_mass_g, surface_T_C, T_depth1_C, T_depth2_C, quality_flag. 60 s 이하 주기 기록은 본 보고서의 계측 설계 제안으로, 실제 센서 응답시간과 원하는 허용 시각 오차에 맞춰 정한다. 제품 온도와 챔버 온도를 이름과 센서 좌표로 분리한다.
6. 파라미터 잠금: 물성표, 원자료 hash, B/H1/H2 구현 버전, solver 옵션, 초기 상태 복원 파일, 평가 스크립트를 먼저 고정한다. holdout 값으로 γ·β·λ를 수정하면 새 버전으로 취급하며 별도 holdout이 필요하다.
7. 두 종류의 재현: 관측 경계를 입력한 전달 검증과 계획 경계를 입력한 제어 예측을 분리한다. 같은 시편/주기에 대한 후보별 오차 차이를 짝지어 비교한다. 독립 표본 단위는 시편 또는 시험 로트이다. 분 단위 측정점이나 같은 시편 반복 주기를 서로 독립인 것처럼 세지 않는다.

### 5.7 불확도와 반증 조건

측정 불확도와 제품 허용치를 먼저 정한다. 사례 논문의 질량 변화 ±2 g가 기준이라면 두 독립 시점에서 각각 ±2 g 오차라고 보수적으로 해석할 때 차이의 최악 오차폭은 ±4 g이다. 다만 논문의 ±2 g가 이미 질량 변화의 합성 불확도일 수 있어 중복 합산하지 않아야 한다. 어느 해석인지 교정 문서를 확인한다. 상관된 영점 오차는 상쇄될 수도 있으므로 독립 정규오차를 가정한 제곱합 공식을 자동 적용하지 않는다. 온도 ±0.1°C와 약 2h 간격 표는 극값의 정확한 연속 시각을 정밀하게 추정할 수 없게 한다. 근거: Michael(2009) §2 및 Appendix B https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c

후속 검증의 합격 구조(제안):

$$
\Delta L_D=MAE_D(H1)-MAE_D(B),\quad
\Delta L_t=MAE_t(H1)-MAE_t(B).
$$

시편별 짝 차이의 불확도 구간을 산출한다. 질량 개선은 사전 정의한 최소 실용 개선 δ_D(g 또는 g/m²)보다 커야 하고, 온도 시각은 사전 정의한 비열등 허용폭 δ_t(s)를 넘게 악화되지 않아야 한다. 전체 질량 RMSE, 온도 크기 RMSE, 보존 잔차, 내부 최대 온도 제약도 별도 통과해야 한다. δ_D, δ_t, 허용 RMSE, 제품별 수분·온도 한계는 현재 사용자의 공정 사양/교정 정보가 없어 not found. 연구 뒤 유리한 값을 골라 정하지 않는다.

다음의 어느 경우라도 제안한 H1 모델을 반증하거나 적어도 채택을 보류한다.

- 봉인 반복 시험에서 질량 드리프트 MAE 또는 누적 드리프트가 기준 B보다 실용적으로 악화된다.
- 온도 극값 시각이 사전 비열등 한계를 넘거나 열 신호의 부호 및 진폭을 지속적으로 재현하지 못한다.
- 반복 경계와 동일 이력으로 시편이 안정화되는데 모델만 계속 증가/감소하거나 중첩 반전에서 명백히 다른 질량을 보인다. 이때 H2와 비교한다.
- 열/질량 보존 실패, 격자·시간 간격 변화에 대한 비수렴, 음수 수분, φ 범위 위반, 같은 상태 복원 뒤의 다른 궤적이 발견된다.
- 재현에 필요한 β나 γ가 holdout마다 재적합해야만 맞으며 독립 계측 결과와 양립하지 않는다.
- 저울이나 온도 기록에 극값이 구별되지 않는 경우는 모델 합격이 아니라 관측 불충분으로 처리한다.

현재 수치 예제의 판정은 보류이다. 무도장 Case 1의 개선과 도장 Case 4의 악화, timing 개선 부재, 단일 주기 표/구간 평균 경계 사용이라는 한계를 보고하였다. 다주기 질량 및 내부 온도 동시 holdout의 실제 점수는 not found. 따라서 기존 엔진의 정확도 항목을 올릴 근거가 아니다.

## 6. 공통 물리 엔진에 이식하는 방법

### 6.1 재료 카드와 상태 소유권

다음 스키마는 제안이다.

~~~yaml
material:
  id: gypsum_board_material_batch
  phase: cured_gypsum
  dry_mass_definition: measured_protocol
  rho_d_kg_m3: 690
  cp_d_J_kgK: 840
  lambda_W_mK: 0.198
  sorption:
    model: scanning_capacity
    adsorption_curve: material_specific
    desorption_curve: material_specific
    gamma_a: 0.43
    gamma_d: 0.43
    gamma_status: transferred_hypothesis_not_validated
    equilibrium_temperature_dependence: not_found
  transport:
    vapor_mu: measured_or_fit
    liquid_Dw: not_found
  thermal:
    latent_heat_J_kg: 2450000
    excess_sorption_heat: not_found
  provenance: source_URL_and_table_equation_id
  valid_domain: explicitly_registered
state_per_cell:
  w_kg_m3: required
  T_K: required
  phi: required
  hysteresis_branch: required
  reversal_memory: required_for_selected_model
~~~

수치 예시의 출처는 Van Belleghem Tables 1–2 https://backoffice.biblio.ugent.be/download/1095336/6745251 ; Goossens §6.6 https://doi.org/10.6100/IR571306 ; NISTIR5078 https://www.nist.gov/system/files/documents/srd/NISTIR5078.htm 이다. 이 YAML은 모든 석고 제품의 기본 물성 파일이 아니라 예제 시료용 구조이다.

CAD는 영역, 면적, 두께, 접촉면, 센서 좌표와 경계 역할을 제공한다. CAD만 보고 물성, 피복층 저항, 초기 수분 이력을 자동 추정했다고 인정하지 않는다. 근거는 시험별 피복 영향과 물성 분산: Michael 및 James et al. https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039

### 6.2 FMI 및 Modelica 연계

추천 구조: 공급 공기 시스템은 기존 Modelica/FMI 경로에서 계산하고, 재료의 w,T,H 및 스캐닝 상태는 하나의 재료 컴포넌트가 책임진다. 인터페이스의 주고받는 값은 T, p_v, m_dot, h, β, 열·수분 플럭스 등 물리 단위로 명시한다. FMI 3.0.2 표준 §2.2.7.4는 완전한 FMU 내부 상태의 저장·복원 함수 fmi3GetFMUState/fmi3SetFMUState와 직렬화 기능을 정의하며, 관련 capability flag가 true인 경우에 사용할 수 있다. https://fmi-standard.org/docs/3.0.2/

따라서 FMI를 사용한다는 사실만으로 이력 복원이 보장되지 않는다. 다음을 시험한다(구현 제안).

- 저장 시 물리 시간, w,T,φ, 반전 기억/가지, 내부 적분기 상태, FMU 상태 및 공급 측 경계를 함께 저장.
- 같은 시점의 상태를 두 번 복원하여 같은 입력으로 다음 주기까지 실행하면 수치 허용오차 내에서 동일 출력.
- 서로 다른 후속 RH 경계를 같은 저장점에서 분기시켜 실제 H가 다른지 검사.
- 통신 간격을 세분화하여 열/수분 플럭스 및 반전 이벤트의 시간 일관성을 확인.
- FMU capability를 지원하지 않으면 사용자가 관리하는 상태 재초기화 방식의 오차와 한계를 표시.

Modelica Buildings/OpenModelica를 사용 중이라는 것은 프로젝트 제공 사실이다. 기존 엔진이 특정 FMI 버전과 해당 capability를 지원하는지, 석고 스캐닝 컴포넌트가 이미 존재하는지 직접 확인한 결과는 not found. 본 보고서는 저장·복원 계약의 제안을 하고 기존 구현 완료를 주장하지 않는다.

### 6.3 모델 선택 및 품질 게이트

| 등급 | 사용 조건 | 허용 용도 |
|---|---|---|
| Q0 | 흡습표만 확보 | 기존 B로 제한된 가습 또는 가설 비교 |
| Q1 | 주 흡습/탈습 및 부분 반전 확보 | H1 연구 후보, 외삽 표시 |
| Q2 | 반복 질량 데이터와 독립 물성 확보 | 주기 질량 예측, 내부 T 합격 별도 |
| Q3 | 동기화된 제품 T/질량 다주기 holdout, 사전 허용오차 통과 | 등록된 적용 영역의 열·수분 예측 |
| Q4 | 실제 장비 경계, 새 로트, 설정값 의사결정 검증 | 제품 승인된 공정 최적화 |

이 등급은 본 보고서에서 제안하는 계약이며 외부 인증 표준이 아니다. P104는 모델 후보 Q1, 단일 주기 참고 검증 자료 확보, Q3 미달로 판단한다. 프로젝트의 현재 65/100 성숙도와 4/10 불확도 항목은 이번 연구만으로 변경하지 않는다.

## 7. 문헌 결과의 해석: 확립, 관행, 논쟁·미확인

**확립:** 특정 경화 석고 제품에서 이력이 관찰되며 부분 반전에서 다른 수분 저장 상태가 가능하다. 질량·열수지에 기초한 공간 전달 모델이 존재하며, 습도 의존 투과성 및 도장 경계의 차이는 직접 실험 자료에 나타난다. 근거: Michael(2009), James et al.(2010), Künzel(1995), Van Belleghem et al.(2010). https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 ; https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; https://doi.org/10.1016/j.buildenv.2010.05.011

**관행:** NORDTEST/ISO 방식의 단계형 RH 순환, 면적당 질량 교환량, 문헌 등온선 피팅, 물의 증발잠열 근사, 1D 판 모델은 재현 가능한 출발점이다. 적용 범위와 별도 실험 검증이 필요하다. https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/ ; https://www.iso.org/standard/42167.html ; https://doi.org/10.1016/j.buildenv.2010.05.011

**비교/논쟁:** 이력 모델의 복잡도를 높이면 언제나 더 정확한지는 확립되지 않았다. James et al.(2010)의 비교에서 탈습 재현에 이력 고려가 유용했지만 재료 등온선 및 투과성 차이가 중요했고, Xie et al.(2025)은 더 복잡한 모델 비교를 제시한다. 둘의 시료·평가 지표를 동일하게 취급하지 않는다. 이번 별도 계산도 질량 개선과 timing 개선이 동일하지 않음을 보여줬다. https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 ; https://doi.org/10.1016/j.conbuildmat.2025.143221

**not found / 미완료 목록:** 석고 제품 전체의 공통 γ 범위, 온도 의존 스캐닝 계수와 과잉 흡착열의 독립 실측값, 액상 D_w의 신뢰 가능한 제품별 함수, 실제 반복 주기의 동기화 질량+제품 내부 온도 기계판독 원자료와 명시적 재사용 라이선스, P104 엔진의 사전 제품 허용오차, 독립·봉인 다주기 성능 점수, 격자/에너지 수렴성 및 FMI 실물 구현 확인. 공개 원문 PDF 중 일부 페이지 이미지는 접근 오류로 확인되지 않았으며 Xie 등의 전문은 열람 제한이었다. 수치 예제는 비교 구조와 취약점을 보여주는 연구용 프로토타입이다.

## 8. 최종 권고 → 근거 출처

| 우리 공통 물리 엔진에 대한 권고 | 지지하는 원문 URL |
|---|---|
| 기존 흡습 기준 B를 보존하고 H1 스캐닝 수분용량을 별도 후보로 추가 | https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 ; https://doi.org/10.6100/IR571306 |
| 재료별 주 흡습·탈습과 중간 반전 측정, 독립 투과 물성 확보 | https://www.iso.org/standard/79595.html ; https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; https://doi.org/10.1016/j.ijheatmasstransfer.2010.07.020 |
| 수증기압 구배, 습도별 μ, 열전도 및 잠열 보존을 결합 | https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; https://doi.org/10.1016/j.buildenv.2010.05.011 ; https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/combined-heat-and-moisture-transfer-hamt.html |
| 단일 주기는 Saskatchewan Appendix B의 내부 T 및 질량 표로 시험하고 도장 조건을 별도 사례로 둠 | https://www.collectionscanada.ca/obj/thesescanada/vol1/SSU/TC-SSU-04302009122626.pdf |
| 반복 RH 질량 드리프트 시험과 비등온 경계 질량 시험을 분리하고 제품 내부 T를 새로 동기화 계측 | https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/ ; https://www.iso.org/standard/42167.html ; https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/028_Ramos.pdf ; https://doi.org/10.1016/j.jobe.2020.101890 |
| 중첩 반전·반복 드리프트가 H1에서 실패하면 독립 영역/열역학 이력 H2와 비교 | https://doi.org/10.1029/WR010i003p00514 ; https://doi.org/10.1016/j.conbuildmat.2025.143221 |
| 이력 상태와 열·수분 상태를 함께 저장·복원하고 capability와 재현성 검사 | https://fmi-standard.org/docs/3.0.2/ |
| 제품별 판정 계약을 사전 고정하고 독립 다주기 검증 전 정확도 합격을 보류 | https://www.sis.se/en/produkter/construction-materials-and-building/structures-of-buildings/general/ss-en-150262023/ ; https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; 본 보고서 §5의 실제 비교 결과 |
