---
id: X040-webgpt-adjacent
question_id: X040
domain: common-engine
source: webgpt-adjacent
title: 물성치 외삽과 상변화 경계
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #17 — 물성치 표가 적용 범위를 벗어났는데도 그럴듯한 온도와 압력 결과를 내는 문제를 막기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X040 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X040 — 상경계를 넘는 물성 외삽을 언제 거부할 것인가: 인접 산업의 해법과 2021–2026년 진전

조사일: 2026-11-28. Deep Research 미사용. 일반 웹 검색, 원저자 논문·공식 기술문서·공개 코드 조사 및 별도 수치 반례 실험.

## 0. 요약: 거부는 물성 함수의 실패가 아니라 모델 선택의 결과다

기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X040/webgpt.md , 읽은 blob SHA 93b8100c6b332375b17c5a0633402fab13873832)는 이미 물·질소·CO₂·공기 등의 기준 EOS, 물성 계약, Helmholtz 미분, flash, 상별 유효성, 86점 물 수치 실험을 상세하게 다루었다. 본 문서는 이를 재작성하지 않고, 다른 분야에서 동일한 난제를 어떻게 해결하는지와 최근 추가된 기술을 조사한다. 특히 냉동공조/화학공정의 식 기반 최적화, 압축성 유동의 수치 안정성, 과학 머신러닝, 최적화의 신뢰영역, 제어의 안전 필터, 항공우주·의료의 검증 계약, 데이터 계측을 연결한다.

**결론:** 공통 엔진의 물성 제공자는 숫자를 반환하는 함수가 아니라, 해당 값이 어떤 안정한 상태와 어떤 근거로 계산되었는지에 대해 책임지는 계층이어야 한다. 새로 강조할 점은 (i) 계산 가능성과 물리적 가능성 및 검증 가능성의 분리, (ii) 상이 바뀌면 식 자체를 전환하는 최적화, (iii) 수치 근사 오차와 원 EOS의 불확실성을 분리, (iv) 고위험 상태에 한해서 참조 계산 또는 명시적 거부, (v) 버전 변경에 따라 재현성·실패 의미까지 회귀 검사하는 것이다.

| 관점 | 새로운 핵심 근거 | 우리 엔진에 대한 변화 |
|---|---|---|
| 화학공정 최적화 | Dabadghao et al. (2023), AIChE Journal, 69, e18029, https://doi.org/10.1002/aic.18029 | 상을 선험적으로 고정한 최적화 대신 phase-aware 후보 탐색 |
| 수치 열역학 | Bell et al. (2022), IECR, https://doi.org/10.1021/acs.iecr.2c00237 ; Bell (2024), JPCRD, https://doi.org/10.1063/5.0191228 | 미분 자동생성, 구간별 고속 포화 계산, 모델 해시 기반 검증 |
| ML | Rosenberger et al. (2022), PRE, https://doi.org/10.1103/PhysRevE.105.045301 ; Chaparro & Müller (2023), JCP, https://doi.org/10.1063/5.0146634 | 물성을 독립 회귀하지 않고 공통 자유에너지에서 유도 |
| OR/제어 | Pyomo TRF https://pyomo.readthedocs.io/en/stable/explanation/solvers/trustregion.html ; Wabersich & Zeilinger (2023), IEEE TAC, https://doi.org/10.1109/TAC.2022.3175628 | 후보 검색의 신뢰영역·경계 도달 시 안전 필터 |
| 불확실성 | Angelopoulos et al. (2024), ICLR, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html | 독립 교정 데이터가 있을 때만 통계적 허용영역 추가 |
| 항공우주·의료 | NASA-STD-7009B (2024), https://standards.nasa.gov/node/263 ; FDA (2023), https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions | 용도별 검증 강도와 거부 후 처리 계약 |
| 최신 구현 | CoolProp 8.0/8.1 변경 기록 https://coolprop.org/coolprop/changelog.html ; https://sourceforge.net/projects/coolprop/files/CoolProp/ | 오류의 의미까지 버전별로 고정, 실패 시 이전 값/0 사용 금지 |

### 0.1 연구 범위와 판정 기준

프로젝트 내부 상황은 사용자 제공 설명과 02-COMMON-ENGINE-BRIEF.md 기준: 자체 성숙도 65/100, 불확실성·실측 피드백 4/10, 승인된 독립 실험 정확도 없음. 공통 계층은 CAD/STEP 영역·면 역할, Modelica/FMI 및 자체 축약식, 후보 제약, 상태 저장·복원을 관리한다. 10 g/s 고정 총유량 순환 가열·건조에서 변수 물성으로 확장하는 단계이다. 이 수치는 내부 진술이지 외부 검증 결과가 아니며 공개 URL은 not found. 실제 유체 목록, 센서 오차 및 사전 허용 오차: not found.

가정: SI, 절대압력, 열역학적 평형의 유체가 기본. 두 상이 실제 공정에 허용되는지는 설비별 별도 정책. 새 냉매 및 수소계는 타 산업 비교 사례일 뿐 프로젝트 사용 유체라고 가정하지 않는다. 본문에서 [확립]은 수학 항등식 또는 원문이 검증한 범위, [구현]은 해당 제품 또는 논문 구현, [조건부]는 가정 하에서만 성립하는 결과, [제안]은 우리 엔진의 설계 선택을 뜻한다. 논문 성능은 저자 발표 수치이고 이번에 독립 재현한 경우만 별도 표시한다.

## 1. 인접 산업: 상이 바뀔 수 있는 최적화는 어떻게 푸는가

### 1.1 화학공정 식 기반 최적화: flash를 계산 그래프 안에 둔다

[확립/구현] V. Dabadghao, J. Ghouse, J. Eslick, A. Lee, A. Burgard, D. Miller, L. Biegler (2023), A Complementarity-based Vapor-Liquid Equilibrium Formulation for Equation-Oriented Simulation and Optimization, AIChE Journal 69(4), e18029. https://doi.org/10.1002/aic.18029 ; https://aiche.onlinelibrary.wiley.com/doi/full/10.1002/aic.18029

논문은 증류 최적화 및 비이상 flash에서 상이 사라지거나 초임계 쪽으로 바뀌는 상황을 다룬다. 물성 조회를 단순 if/else로 흩뿌리는 대신 상보성 제약을 이용해 equation-oriented 흐름도 내부에 포함하는 접근이다. IDAES의 공식 구현은 일반 SmoothVLE와 cubic EOS 전용 CubicComplementarityVLE를 구분한다. https://idaes-pse.readthedocs.io/en/stable/explanations/components/property_package/general/pe/smooth_flash.html ; https://idaes-pse.readthedocs.io/en/stable/explanations/components/property_package/general/pe/smooth_vle2.html

핵심은 실제 상태의 온도 T와 평형식 평가를 위한 보조 온도 T_eq를 분리하는 것이다. 예를 들어 일정 p 및 전체 조성 z에서 bubble/dew 온도가 정의되는 일반적인 기액 포락선에 대해

$$
T_{eq}=\min(\max(T,T_b),T_d).
$$

T,T_b,T_d,T_eq [K]. T<T_b인 상태에서 VLE 보조식을 bubble점에서 평가하되 물리 상태 T 자체를 bubble점으로 강제로 바꾸지는 않는다. T>T_d도 대칭적으로 처리한다. 실제 2상에서는 T_eq=T. 이는 IDAES의 SmoothVLE 설명을 단순화한 식이며 복잡한 다상 포락선, 역행응축, 임계점 너머에 무조건 적용할 수 없다.

매끄럽게 한 최대/최소의 형태:

$$
\operatorname{smax}_{\epsilon}(a,b)=
\frac{a+b+\sqrt{(a-b)^2+\epsilon^2}}{2},\qquad
\operatorname{smin}_{\epsilon}(a,b)=
\frac{a+b-\sqrt{(a-b)^2+\epsilon^2}}{2}.
$$

a,b,ε의 단위는 같아야 한다. 온도 최대/최소에 쓰면 모두 K. ε가 0이 아닌 경우 정확한 max/min에서 벗어나는 절대오차가 각 연산에서 최대 ε/2라는 것은 위 식에서 직접 유도된다. IDAES SmoothVLE의 기본 ε₁=0.01 K, ε₂=0.0005 K는 문서의 구현값이며 물리 불확실성이나 실제 공정 허용오차가 아니다. 위 두 연산만으로 생기는 보조온도의 절대 편차 상한은 (ε₁+ε₂)/2=0.00525 K로 계산된다. 이 값이 상분율 또는 에너지 오차의 상한을 뜻하지는 않는다. 출처: https://idaes-pse.readthedocs.io/en/stable/explanations/components/property_package/general/pe/smooth_flash.html

상보성의 일반 표현은 적절히 무차원화한 존재량 F≥0 및 보조 slack S≥0에 대해

$$
0\le F\perp S\ge0\quad\Longleftrightarrow\quad FS=0,\qquad
\min(F,S)=0.
$$

이 문서에서 F=상별 몰 유량/기준 몰 유량, S=상보 조건에 해당하는 보조량/그 기준값으로 정의했다(둘 다 무차원). 실제 구현에서는 논문과 IDAES의 정확한 상보 제약 및 EOS별 근 선택식을 따른다. 문서가 제안하는 smoothing 크기의 경험적 규모는 해당 연산의 큰 수보다 2–4 자릿수 작게 하는 것이고, 처음 크게 하여 해를 찾고 두 번째 작게 하여 정밀화할 수 있다. 유량과 온도를 물리적 차원 없이 비교하는 방식은 채택하지 않고 스케일을 명시한다. https://idaes-pse.readthedocs.io/en/stable/explanations/components/property_package/general/pe/smooth_vle2.html

[제안] 설정값 탐색에서 실제로 필요한 것은 다음 세 가지를 구별하는 일이다.

| 최적화 후보 | 처리 |
|---|---|
| 안정한 단상 및 모든 용도 범위 내 | 정상 물성 계산 |
| 상변화가 허용된 장비에서 단상 → 기액 | 상보 모델 또는 평형 flash와 보존식으로 넘어감. 부품 자체가 미지원이면 거부 |
| 상변화가 허용되지 않는 펌프, 기체 전용 배관 등 | 해당 경계가 제약이다. 임의 상 선택으로 최적화 비용을 낮출 수 없음 |
| smoothing으로 계산 가능해진 비물리 상태 | 탐색용으로만 표시하며 최종 후보 승인에는 exact flash, 상별 제약 및 잔차를 다시 검사 |

이전 보고서의 fail-closed를 폐기하지 않는다. **탐색의 부드러운 수치 모델과 최종 승인용 모델을 구분하는 것**이 이 관점의 추가점이다. IDAES의 cubic 전용 식을 HEOS/Modelica 물성에 그대로 이식하거나, SmoothVLE가 가능한 이유로 액체 점도를 2상에 외삽하는 것은 이식 불가. 근거: 위 두 IDAES 구현 및 논문.

### 1.2 압축성 유동·다상 열수력: 근사가 있더라도 상별 모델을 선언

미국 INL MOOSE의 2022-06-10 공개 문서에 있는 StiffenedGasTwoPhaseFluidProperties는 액상과 기상을 각각 stiffened gas EOS로 표현하고, 두 상의 Gibbs 자유에너지 일치로 포화곡선을 만든 뒤 표 보간한다. https://mooseframework.inl.gov/releases/moose/2022-06-10/source/userobjects/StiffenedGasTwoPhaseFluidProperties.html

이는 별도의 압축성 유동 분야도 빠른 근사가 필요할 때 상을 뭉개는 방식 대신 상별 모델·포화곡선·경계 조건을 둔다는 구현 사례이다. MOOSE의 파라미터가 모든 물/증기 운전 조건에 유효하다는 뜻이 아니다. 해당 근사의 독립 실험 오차·공통 엔진과 동일한 운전 구간의 계수 검증: not found. MOOSE 최신 가이드: https://mooseframework.inl.gov/source/fluidproperties/StiffenedGasTwoPhaseFluidProperties.html

압축성 유동과 충격파 계산에서 필요한 미분의 일관성을 다룬 선행 연구 G. A. Dilts (2006), Physical Review E 73, 066704, https://doi.org/10.1103/PhysRevE.73.066704 는 국소 제약 최소제곱을 사용해 열역학 표의 일관성과 안정성 조건을 강제했다. 기간 밖의 근본 선행 사례로만 포함. 후속 ML과 자동미분 연구가 동일한 문제를 다룬다. 우리 저속 건조/순환배관에는 충격파 Riemann solver를 도입할 필요는 없고, 필요한 것은 표의 기울기 및 압축성, 에너지 수지의 일관성이라는 설계 원리이다. 충격파/플라스마의 EOS 및 허용 오차 수치는 이식하지 않는다.

## 2. 2021–2026 수치 열역학: 상경계가 곧 느린 계산이라는 전제의 변화

### 2.1 공통 EOS 평가·자동미분·상곡선 추적

I. H. Bell, U. K. Deiters, A. M. M. Leal (2022), Implementing an Equation of State without Derivatives: teqp, Industrial & Engineering Chemistry Research 61(17), 6010–6027. https://doi.org/10.1021/acs.iecr.2c00237 ; https://www.nist.gov/publications/implementing-equation-state-without-derivatives-teqp ; https://github.com/usnistgov/teqp

[구현] 이 C++ 라이브러리는 모델을 표현하고 자동미분·복소 미분 등을 통해 도함수를 얻어 EOS 구현마다 손으로 미분식을 쓰는 부담을 줄인다. cubic, SAFT 계열, multifluid EOS 및 상평형/임계곡선 추적을 대상으로 시험했다. teqp 문서는 순수 유체 VLE를 양 상의 압력과 Gibbs 에너지 차이의 두 방정식으로 보고, 혼합물의 등온·등압 상곡선 추적과 임계곡선 추적도 별도 제공한다. https://pages.nist.gov/teqp-docs/en/latest/algorithms/index.html ; https://pages.nist.gov/teqp-docs/en/main/algorithms/VLE.html

우리 엔진은 이미 Modelica 등 외부 솔버를 재사용하고 있으므로, 공통 물성 서비스가 특정 EOS를 재작성하는 것보다 모델·도함수·상평형 계약을 표준화하는 것이 우선이다. teqp는 EOS 연구/검증 알고리즘 후보이지 REFPROP 전체(수송 물성까지 포함)를 대체하는 완성 물성 라이브러리가 아니라는 점을 자체 README에서도 설명한다. https://github.com/usnistgov/teqp

다른 분야의 공개 구현: P. J. Walker, H.-W. Yew, A. Riedemann (2022), Clapeyron.jl: An Extensible, Open-Source Fluid Thermodynamics Toolkit, Industrial & Engineering Chemistry Research 61(20), 7130–7153, https://doi.org/10.1021/acs.iecr.2c00326 ; https://authors.library.caltech.edu/records/zjq0b-n2n03 ; https://clapeyronthermo.github.io/Clapeyron.jl/ . MIT 라이선스, cubic/SAFT/활동도 모델 등 다양한 모델을 제공하는 Julia 생태계이다. 전해질·고분자·생물/의약 시스템에서도 모델 선택 문제가 존재한다는 연구 배경은 이 논문과 문서에 있다. 해당 유체 모델이 우리 공장에 직접 검증되었다는 근거는 not found. 연구용 교차검증 후보로만 고려한다.

### 2.2 포화값을 고속으로 계산하되 외삽은 하지 않는 기술

I. H. Bell (2024), Superancillary Equations for the Multiparameter Equations of State in REFPROP 10.0, Journal of Physical and Chemical Reference Data 53, 013102. https://doi.org/10.1063/5.0191228 ; 원문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956905 (§§2–4).

저자는 REFPROP 10.0의 147 순수 유체에 대한 포화압과 양쪽 포화밀도를 Chebyshev 구간 전개로 표현해, 반복적으로 Maxwell 평형조건을 푸는 계산에 비해 수백~수천 배 속도 향상을 보고했다. 이는 원래 EOS에 대한 수치 재현 성능이지 실험 정확도 자체의 개선은 아니다. 일반 표현은 구간 [T_a,T_b]에 대해

$$
\xi(T)=2\frac{T-T_a}{T_b-T_a}-1,\qquad
\widehat f(T)=\sum_{j=0}^{n}c_j C_j(\xi),\quad
C_0=1,\ C_1=\xi,\ C_{j+1}=2\xi C_j-C_{j-1}.
$$

T [K], ξ 무차원. 직접 물리량을 근사하면 c_j는 f와 같은 단위(포화압 Pa, 질량밀도 kg/m³ 또는 몰밀도 mol/m³), 로그/정규화된 양을 근사하면 그 정의에 맞춘다. 실제 논문의 정규화·구간 데이터 형식은 §2.4 참조. 구간 밖 |ξ|>1에서는 다항식이 급격히 커질 수 있다. 원문 §4.4는 외삽이 위험하며 수치 임계온도 이상 평가를 허용하지 않는다고 명시한다. §4.2는 EOS와 표 동기화, §4.3은 임계 부근의 특별 취급 문제를 논의한다. 예를 들어 원문이 논의한 0<Θ≤10⁻⁶의 near-critical scaling patch는 실제 EOS 임계 거동을 가릴 수도 있다는 caveat를 갖는다. Θ=임계점에서의 환산 온도차(논문의 정의 사용), 무차원. 전 구간에 적용할 하나의 c_j 범위나 오차 보증치는 not found; 구간별 계수를 사용해야 한다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956905

CoolProp Superancillary 공식 문서는 고정 온도에서 두 포화밀도를 구하기 위한 고정밀 계산·적응 구간 분할과 수치 임계점 정의 차이를 설명한다. https://coolprop.org/coolprop/SuperAncillary.html

[제안] 상경계 판정을 값싼 추정 때문에 생략할 이유가 약해졌다. 먼저 각 유체에 정확한 포화곡선/포락선을 캐싱하고, 동일 EOS 해시에서 만든 유효 구간 내부에서만 사용한다. 근사 결과가 경계에 너무 가까우면 reference flash를 호출한다. 빠른 표를 사용할 때는 실제 출판 불확실성과 표 보간 잔차가 둘 다 별개로 승인되어야 한다. 혼합물 포락선 또는 고체의 승화/융해 경계에 순수 유체 1차원 전개를 그대로 적용하지 않는다.

### 2.3 2026 CoolProp의 구간 atlas + SVD 압축: 고속 경로와 참조 경로를 분리

CoolProp 8.0.0의 SVDSBTL 공식 문서(2026): https://coolprop.org/coolprop/SVDSBTL.html ; 변경 기록 https://coolprop.org/coolprop/changelog.html ; 공개 코드 https://coolprop.org/_static/doxygen/html/_s_v_d_s_b_t_l_backend_8cpp_source.html ; 공개 회귀시험 https://coolprop.org/_static/doxygen/html/_cool_prop-_tests-_s_v_d_s_b_t_l_critical_patch_8cpp_source.html

[구현] 영역별 물성표를 저랭크 SVD로 압축하고, 임계 부근은 더 정확한 원 백엔드에 보내는 구조를 채택한다. 정규 격자에서 같은 상 내부에 있는 무차원화된 물성행렬 M의 단순화한 근사:

$$
M\simeq U_r\Sigma_r V_r^\mathsf T,\qquad
\|M-U_r\Sigma_r V_r^\mathsf T\|_F^2=\sum_{j>r}\sigma_j^2.
$$

r=보존 랭크, σ_j=특이값, F는 Frobenius norm. 이는 행렬에 대한 항등식이며 연속 공간 최대오차나 도함수 오차의 보증이 아니다. M을 원 단위의 물성으로 정의했다면 σ_j도 그 단위를 가진다. 실제 구현은 축 변환·구간 분리·보간 및 임계 패치 등을 추가한다.

공식 8.0 문서의 구현별 보고 수치:

| 조건 | 문서 수치 | 의미와 사용 제한 |
|---|---|---|
| Apple Silicon의 배치 fast_evaluate (4개 출력) | 약 300–400 ns/점; 임계 패치 안에서는 수 µs/점 | 저자/프로젝트의 특정 벤치마크, 공장 FMU 전체 시간 아님 |
| 파일 저장 | 약 7–14 MB/(유체, 상태쌍, 원 백엔드) | 동일 버전·설정에만 재사용 |
| 임계패치 보정 | ρ,h,s 상대오차 1%, 음속 w 5%를 기준으로 경계 탐색 | 물리적 표준 불확실성이 아닌 근사 구현 보정 예산 |
| Water HEOS의 전형적 패치 | T/Tc=[0.986,1.025], p/pc=[0.996,1.150] | 문서에 든 전형적 재생성 결과, 옵션/랭크 따라 변함 |
| CO₂ HEOS | [0.994,1.050] × [0.996,1.150] | 동일 |
| R134a HEOS | [0.999,1.001] × [0.996,1.014] | 동일 |

출처: https://coolprop.org/coolprop/SVDSBTL.html (Critical-patch bbox, Accuracy envelope). 모든 유체·물성의 연속 공간 오차 상한은 not found. 문서는 특히 얇은 영역의 산발적 실패가 패치 경계 교정으로 모두 커버되지 않는다고 설명하며, 수송 물성이 물 IAPWS G13-15의 엄격한 일부 예산을 초과한 사례도 보고한다. 따라서 임계 사각형만 차단하면 충분하다는 결론은 성립하지 않는다.

공개 C++ 구현은 상태 분류에 SinglePhase/DomeBlend/Patched/OutOfRange/TwoPhaseDisallowed 등의 경로를 둔다. 회귀시험에는 패치 내부 결과가 원 HEOS와 일치해야 한다는 검사와 패치 외부 표 계산 시험이 있다. https://coolprop.org/_static/doxygen/html/_s_v_d_s_b_t_l_backend_8cpp_source.html ; https://coolprop.org/_static/doxygen/html/_cool_prop-_tests-_s_v_d_s_b_t_l_critical_patch_8cpp_source.html

[제안] 이것을 우리 시스템의 저위험·고위험 계산 분기로 이식하되, 라이브러리의 기본 tolerance를 자동 채택하지 않는다. 표에 저장되지 않은 상태를 가장 가까운 셀로 자르거나, 출판 범위 밖을 원 모델 fallback으로 무단 허용하지 않는다. 임계 패치에서 source backend가 바뀔 경우 원 모델과 참조 기준 및 불확실성 호환 검사가 필요하다. 캐시 키=(fluid identity, 조성, EOS/수송식 해시, 상, 좌표, 기준, 옵션, 표 해시, 버전). 상태 저장/복원 시에도 이 키와 경계 판정, 선택된 제공자를 저장한다.

### 2.4 2025–2026 버전 변화 자체가 연구 근거

CoolProp 공식 소스/릴리스: https://github.com/CoolProp/CoolProp/releases ; https://coolprop.org/coolprop/changelog.html ; 배포일 확인 https://sourceforge.net/projects/coolprop/files/CoolProp/ ; https://pypi.org/project/CoolProp/7.2.0/ (release history).

| 판본 | 변경 기록에 나타난 관련 변화 | 엔진 계약 |
|---|---|---|
| 7.0.0 (2025-08) | multiparameter 순수 유체 superancillary | 포화/임계 판정 경로 및 모델 버전 고정 |
| 8.0.0 (2026-06) | SVDSBTL, 몰 건도 Q에 추가한 질량 건도 Qmass, 일부 2상 미분 인터페이스 보강 | 건도 basis 필수, 해당 미분이 어떤 경로인지 명시 |
| 8.1.0 (2026-11-23 배포 기록) | 0<Q<1에서 HEOS, TTSE, BICUBIC의 점도·열전도도 평가 오류 처리로 전환(#3446/#3447) | 양 상 끝값과 실제 2상 유효수송계수 구분, 이전 버전 숫자 반환을 성공으로 취급하지 않음 |
| 8.1.0 | EES wrapper 오류 전달 변경(#3382), 지원하지 않는 reference-state 변경을 오류로 처리(#3412) | FMU·CLI 어댑터에서도 오류를 0이나 이전 값으로 가리지 않음 |
| 8.1.0 | 혼합 PT flash의 잘못된 근/incipient phase 관련 수정(#3284, #3271/#3272); 내부 품질 PQ/QT에서 물질수지 관련 수정(#3372/#3376) | 상 라벨과 질량수지 회귀시험 |
| 8.1.0 | 비압축 물성의 unfitted placeholder 제거(#3294); Chebyshev 열량/밀도 적합 변경 | 양수/유한값만으로 승인하지 않으며 이전 저장본의 model hash를 대조 |

위 8.1.0 세부사항은 조사일 웹 검색에서 반환된 **공식 8.1.0 changelog 텍스트**에 근거한다. 같은 URL을 다시 열 때 캐시된 8.0.0 문서가 반환되는 불일치가 있었고 8.1.0 개별 tag/PR 열기는 cache miss였다. 배포 이력은 SourceForge와 PyPI release history에서 교차 확인했다. TabularBackends의 공개 소스 검색에서도 2상 수송 거부 분기를 확인했다: https://github.com/CoolProp/CoolProp/blob/master/src/Backends/Tabular/TabularBackends.cpp . 따라서 8.1 세부사항의 실제 설치 바이너리 재현은 not found이며 최신 문서라는 이유만으로 제품 엔진이 이 동작을 하는 것으로 간주하지 않는다.

이 사례는 이전의 2상 점도 값이 근사적으로라도 쓸 만하다고 믿는 접근을 반박한다. 정확한 유효수송계수는 선택한 2상 흐름 구조·기하·공극률/슬립 등과 함께 정의해야 한다. 해당 부품의 별도 2상 상관식이 없다면 단상 점도 반환을 거부하는 것이 설계상 타당하다. 근거: https://coolprop.org/coolprop/changelog.html ; https://pages.nist.gov/REFPROP-docs/

## 3. 냉동공조·에너지 산업: 새로운 물질과 상에 맞추어 참조 EOS를 다시 평가한다

일반 조사에서 정리한 물, 질소, CO₂, 공기의 기존 범위는 반복하지 않는다. 아래는 다른 산업의 실제 최신 EOS 사례로, 동일한 정확도 숫자를 다른 상/유체에 복사할 수 없음을 보여준다. 기준 EOS는 참조 데이터 적합 및 물리 제약을 거친 식, ancillary는 그 EOS의 특정 경계를 빠르게 근사한 식, 압축표는 또 다른 계산 근사로 구분한다.

### 3.1 R1234yf (자동차 공조 및 냉동)

E. W. Lemmon & R. Akasaka (2022), International Journal of Thermophysics 43, An International Standard Formulation for 2,3,3,3-Tetrafluoroprop-1-ene (R1234yf) Covering Temperatures from the Triple-point Temperature to 410 K and Pressures up to 100 MPa. https://doi.org/10.1007/s10765-022-03015-y ; https://www.nist.gov/publications/international-standard-formulation-2333-tetra-uoroprop-1-ene-r1234yf-covering ; 공개 원고 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933743 (초록, §3, Tables 1–2).

### 3.2 R-1132(E) (신규 냉매 후보)

R. Akasaka & E. W. Lemmon (2024), International Journal of Thermophysics 45, A Helmholtz Energy Equation of State for Calculations of Thermodynamic Properties of trans-1,2-Difluoroethene [R-1132(E)]. https://doi.org/10.1007/s10765-024-03447-8 ; https://www.nist.gov/publications/helmholtz-energy-equation-state-calculations-thermodynamic-properties-trans-12 ; 공개 원고 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958728 (초록, §3.1–3.2 및 Table 3).

| 항목 | R1234yf (2022), 대표 확대 불확실성 k=2 | R-1132(E) (2024), 상대 불확실성 k=2 |
|---|---|---|
| EOS 온도 [K] | 121.6–410 | 240–400 |
| 압력 상한 [MPa] | 100 | 6.5 |
| 포화압 | T>270 K 0.1%; 낮은 T 0.3%, 약 200 K에서 0.5% 초과 가능 | T>275 K 0.15%; 더 낮으면 더 큼(정확한 수치 not found) |
| 액상 밀도 | p<40 MPa에서 0.1%, 더 높은 p에서 0.25% | 0.1% |
| 기상 밀도 | 0.2% | 0.4% |
| 기상/액상 음속 | 0.02% / 0.05% | 기상 0.1%, 액상 not found |
| 기상/액상 정압비열 | 1% / 2% | 정량 불확실성 not found |
| 액상 정적비열 | 2% | not found |
| 포화 및 임계 예외 | 저온 포화압 등 예외 위 참조, 임계점 도함수에 공통값을 할당하지 않음 | 밀도 편차 최대 2% 가능(초록 명시) |
| 점도·열전도도 불확실성 | 이 EOS 논문 범위 밖, 별도 상관식 필요 | 이 EOS 논문에서 not found |

수치 출처: 두 논문의 공개 원고 초록 및 위 NIST 문서. R1234yf의 40 MPa 기준은 원문 초록의 상세 값이다. 절대 불확실성은 해당 상태 물성값에 상대 비율을 곱한다. 예를 들어 밀도 ρ [kg/m³]에 U_rel=0.1%를 적용하면 U_ρ=0.001ρ [kg/m³]; k=2라는 정보와 분포/신뢰수준의 출판 정의를 별도 필드로 보존한다. EOS 적용 최대압력은 실제 모든 조합에서 실험했다는 뜻이 아니며, 상·융해·화학안정성 및 물성별 예외를 따로 둔다.

### 3.3 계수의 단위·범위가 명시된 간편식과 반례

R1234yf 원문 §3 Eq.(1), Table 2에는 순수 유체 포화압 ancillary가 다음과 같이 제공된다.

$$
\ln(p_s/p_c)=\frac{T_c}{T}
(N_1\theta+N_2\theta^{1.5}+N_3\theta^2+N_4\theta^4+N_5\theta^9),\qquad
\theta=1-T/T_c.
$$

| 항 | 값 | 단위 |
|---|---:|---|
| T_c | 367.85 | K |
| p_c | 3.3844 | MPa |
| N₁ | −7.4507 | 무차원 |
| N₂ | 2.164 | 무차원 |
| N₃ | −1.674 | 무차원 |
| N₄ | −3.318 | 무차원 |
| N₅ | −1.617 | 무차원 |

계수 범위(단순 min/max) −7.4507~2.164 무차원, 계수별 정밀도는 원식 그대로 사용하고 자유롭게 튜닝하지 않는다. p_s와 p_c는 같은 압력 단위. 적용범위는 121.6 K~367.85 K, rigorous Maxwell solution과의 평균 상대 편차 0.014%. 같은 논문 Eq.(2),(3)의 포화 액/기상 밀도 간편식 평균 상대 편차는 각각 0.022%, 0.040%, 기상은 T>0.98Tc에서 0.2%까지 가능하다. 이 수치는 실험과의 오차가 아니라 EOS 계산과의 차이이다. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933743 §3. T>Tc에서는 θ<0 및 분수 승항으로 실수 식이 불가능할 뿐 아니라 액-기 포화경계가 존재하지 않는다. T<T_triple도 안정한 VLE 용도로 거부한다. θ=0에서 나오는 p_c 수치를 두 상 분리 가능성의 근거로 사용하지 않는다.

R-1132(E) 원문 §3.1 Eq.(6), Table 3의 이상기체 열용량 함수:

$$
c_p^0/R=n_0+\sum_{i=1}^{2}n_i
\frac{(m_i/T)^2\exp(m_i/T)}{(\exp(m_i/T)-1)^2}.
$$

n₀=4.0, n₁=4.896, n₂=7.111(모두 무차원), m₁=730.0 K, m₂=2259.0 K. 계수의 단순 수치 범위 n=[4.0,7.111], m=[730.0,2259.0] K. R은 몰 기체상수 [J/(mol K)], c_p^0도 [J/(mol K)], 질량기준으로 반환할 때 몰질량 [kg/mol]으로 나눈다. 논문은 이상기체 열용량 실험치와 Eq.(6)의 평균 차이 약 1%를 보고한다. 독립적인 이상기체 함수의 전 범위 운전 허용 온도는 여기서 not found; 이 값은 실제 고밀도/액상/2상 cp의 허용 범위가 아니다. full EOS의 240–400 K, ≤6.5 MPa 안에서도 실제 cp는 잔여항·상에 의존한다. 같은 논문 Eq.(7)은 냉동 분야 관례인 0°C 포화액 h=200 kJ/kg 및 s=1 kJ/(kg K)를 맞춘 상수를 별도로 포함한다. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958728

[확립/조건부] 참조 EOS 저자가 합리적인 외삽 경향을 제시하는 것과 외삽 영역에서 실험 기반 허용오차를 주장하는 것은 다르다. 위 R1234yf 논문은 정성적 외삽 거동도 보고하나 그 밖의 독립적 정확도 계약을 부여하지 않는다. 반대로 2024 superancillary 논문은 근사식의 외삽을 명시적으로 경고한다. https://doi.org/10.1007/s10765-022-03015-y ; https://doi.org/10.1063/5.0191228 . 외삽 구간을 연구자가 별도로 분석하는 것 자체를 금지할 필요는 없지만, 승인된 공정 운전 결과로 조용히 통과시키지 않는다.

### 3.4 에너지·수소 혼합물: 조성 범위와 버전이 새로운 독립 변수

R. Beckmüller, M. Thol, I. H. Bell, E. W. Lemmon, R. Span, New Equations of State for Binary Hydrogen Mixtures Containing Methane, Nitrogen, Carbon Monoxide, and Carbon Dioxide (2021), Journal of Physical and Chemical Reference Data 50, https://doi.org/10.1063/5.0040533 ; https://www.nist.gov/publications/new-equations-state-binary-hydrogen-mixtures-containing-methane-nitrogen-carbon . NIST 색인에는 저자 나열 순서가 달라 DOI를 식별자로 사용한다.

이 연구는 수소가 풍부한 시스템을 다루기 위해 H₂+CH₄, H₂+N₂, H₂+CO₂, H₂+CO의 Helmholtz 혼합 모델을 갱신했다. GERG-2008 normal/extended validity에 대응한다는 NIST 초록은 확인했다. 개별 binary pair·조성·상·물성별 수치 불확실성 및 정확한 데이터 지원의 다각형을 이 조사에서 추출하지 못했으므로 not found. 이러한 계수는 미확인 혼합물을 자동 승인하는 보편 상수로 사용하지 않는다.

REFPROP 공식 문서도 2023 신규 냉매쌍 모델이 2024년 제공 파일로 추가·수정된 내역을 공개한다. https://pages.nist.gov/REFPROP-docs/ . 사용자가 동일한 REFPROP 10.0을 설치했더라도 별도 갱신한 .FLD 및 혼합 계수 파일이 다를 수 있다는 것이 우리 설계에 대한 함의다. CoolProp 8.1 changelog의 수소계 혼합 pair 변경 역시 이 사례와 연결되지만 실제 설치 검증은 미실행. https://coolprop.org/coolprop/changelog.html

## 4. 머신러닝·수치해석: 값이 그럴듯하다는 것은 물리적 일관성이 아니다

### 4.1 자유에너지를 하나만 배우는 대리모델

D. Rosenberger, K. Barros, T. C. Germann, N. Lubbers (2022), Machine learning of consistent thermodynamic models using automatic differentiation, Physical Review E 105, 045301. https://doi.org/10.1103/PhysRevE.105.045301 ; https://arxiv.org/abs/2108.04904 . van der Waals와 Lennard-Jones 사례로 자유에너지 ANN 및 자동미분의 Maxwell 관계 보존을 실증했다.

G. Chaparro & E. A. Müller (2023), Development of thermodynamically consistent machine-learning equations of state: Application to the Mie fluid, Journal of Chemical Physics 158, 184505. https://doi.org/10.1063/5.0146634 ; https://pubmed.ncbi.nlm.nih.gov/37161943 . 분자동역학 Mie 유체 데이터로 1차/2차 물성 미분을 함께 학습하고 이상 한계 등 물리 제약을 추가했다. 학습에서 제외한 상평형 및 Brown 특성곡선으로 시험했다. 같은 저자들의 2024년 유체·고체 통합 자유에너지 ANN 연구(Communications Physics 7, 406, https://doi.org/10.1038/s42005-024-01892-3 ; https://www.nature.com/articles/s42005-024-01892-3 )도 유사 방향이다. Mie 등 모델 물질의 결과를 실제 물/공기/플라스마/반응물의 실험 정확도라고 간주하지 않는다.

[확립] 질량 기준 비 Helmholtz 자유에너지 a(T,v) [J/kg], T[K], v[m³/kg]를 사용하면

$$
da=-s\,dT-p\,dv,\quad
p=-a_v,\quad s=-a_T,\quad
u=a-Ta_T,\quad c_v=-Ta_{TT}.
$$

같은 C² 자유에너지에서

$$
r_M=\left(\frac{\partial p}{\partial T}\right)_v
-\left(\frac{\partial s}{\partial v}\right)_T
=-a_{vT}+a_{Tv}=0.
$$

r_M 단위 Pa/K. 단상 안정성은 해당 열역학 조건에서

$$
\kappa_T=-\frac{1}{v}\left(\frac{\partial v}{\partial p}\right)_T
=\frac{1}{v a_{vv}}>0,\quad
c_v>0,\quad
c_p-c_v=-T\frac{p_T^2}{p_v}\ge0.
$$

κ_T [Pa⁻¹], a_vv [Pa/(m³/kg)], c_p,c_v [J/(kg K)]. 단상 C² 및 p_v≠0를 가정. 압축성/열용량의 양수성과 Maxwell 일치만으로 전역 상 안정성까지 보증되지 않으며, 2상 또는 임계점에서 단상 도함수 조건을 기계적으로 적용하지 않는다. 자유에너지 기반 학습의 출처: https://doi.org/10.1103/PhysRevE.105.045301 ; https://doi.org/10.1063/5.0146634 . 위 식은 기본 미분에서 직접 유도했다.

[제안] 축약 물성모델을 학습해야 한다면 다음과 같이 단위가 정규화된 목적함수를 고려할 수 있다.

$$
\mathcal L(\theta)=
\sum_{q\in\mathcal Q}\frac{1}{n_q}\sum_{i=1}^{n_q}
\left(\frac{\hat q_\theta(X_i)-q_i}{s_q}\right)^2
+\lambda_s\sum_{i\in D_s}
\big[\max(0,-c_{v,\theta}/s_{cv})^2+
\max(0,-a_{vv,\theta}/s_{avv})^2\big].
$$

q는 p,u,c_v 등 자유에너지에서 유도된 요청량, X=(T,v,z), n_q는 해당 물성의 독립 데이터 수, s_q는 해당 q 단위로 정한 양의 오차 척도, D_s는 독립적으로 안정한 단상이라고 확인된 훈련점, λ_s는 무차원 가중치. 실제 수치 λ_s와 학습 네트워크 구조, 물/공기별 충분 표본 수: not found. 이것은 논문의 정확한 학습 손실을 인용한 것이 아닌 프로젝트용 설계 예시이다. 스핀오달이나 두 상 공존부에 양수 페널티를 전역 적용하면 필요한 상전이 자체를 없앨 수 있으므로 금지한다. soft penalty는 제약 위반을 줄이려는 훈련 수단이지 hard runtime 보증이 아니다.

### 4.2 일관성 잔차의 종류를 늘리되 서로 독립임을 확인

| 검사 | 정의/단위 | 의미 및 제한 |
|---|---|---|
| EOS 상태 잔차 | r_p=p_EOS−p_input [Pa] | p를 그대로 돌려주기만 한 API 검사는 무의미; 복원된 T,ρ,조성에서 계산 |
| Maxwell 교차미분 | r_M=p_T−s_v [Pa/K] | 한 상 내 stencil; 동일 자동미분만 쓰면 구현 오류 검출이 약함 |
| 에너지 | r_h=h−u−pv [J/kg] | 각 참조 기준 일치 필요 |
| 상평형 | r_g=g_l−g_v [J/kg]; 혼합은 r_i=ln(f_i^l/f_i^v) 무차원 | 두 상 존재 시 해당 두 상의 조성으로 계산 |
| 품질 | r_z=z−(1−β)x−βy [몰분율, 무차원] | β 몰 기준; mass Q와 분리 |
| 안정성 | min(g 후보) 및 혼합물 TPD | 국소 양수만으로 승인 금지 |
| 표 편차 | e_q=abs(q_table−q_ref)/max(abs(q_ref),s_q) | s_q>0는 q와 같은 단위, 독립 참조 및 상 라벨 확인 |

출처 및 유도 기반: teqp https://pages.nist.gov/teqp-docs/en/main/algorithms/VLE.html ; IDAES https://idaes-pse.readthedocs.io/en/stable/explanations/components/property_package/general/pe/smooth_flash.html ; 자유에너지 기반 ML https://doi.org/10.1103/PhysRevE.105.045301 ; REFPROP https://pages.nist.gov/REFPROP-docs/ ; 기존 X040 일반 조사. 표의 실제 허용치는 사용 목적에 의존하며 not found.

[제안] 보간표나 ANN이 원 EOS와 일치하는지를 검사한 뒤, 원 EOS의 독립 실험 정확도를 따로 확인한다. 원 EOS와 같은 데이터로 훈련한 모델을 비교하여 두 모델이 일치한다고 해도 실측에 대한 독립 정확도가 생기지 않는다. 현재 엔진의 4/10 불확실성 점수에 특히 중요한 부분이다.

## 5. OR·제어·통계: 조회 거부를 후보 탐색과 피드백에 연결

### 5.1 신뢰영역: 검증하지 않은 후보를 최적이라고 선택하지 않음

Pyomo Trust Region Framework 공식 문서 https://pyomo.readthedocs.io/en/6.10.1/explanation/solvers/trustregion.html ; https://pyomo.readthedocs.io/en/stable/explanation/solvers/trustregion.html 는 Yoshio & Biegler(2021)의 방법 및 Eason & Biegler(2018) 구현 계보를 설명한다. Pyomo가 인용하는 2021 논문의 독립 본문/정확한 DOI는 이 조사에서 not found이며, 아래 식은 공식 구현 문서에 근거한다.

고정밀 모델 d(w), 저비용 basis b(w), 현재 점 w_k에 대해 1차 보정:

$$
r_k(w)=b(w)+[d(w_k)-b(w_k)]
+[\nabla d(w_k)-\nabla b(w_k)]^\mathsf T(w-w_k).
$$

w는 온도 K, 유량 kg/s, 압력 Pa 등의 독립 조작변수 벡터이며 목적에 맞게 스케일한다. d,b,r_k는 같은 출력 차원, 미분은 출력/입력 단위. 이 방법을 상경계에서 그대로 1차 Taylor 전개하는 것이 아니라, 다음과 같이 상별 승인 영역 내에서만 사용한다는 것이 본 제안이다.

$$
\|D^{-1}(w-w_k)\|_\infty\le\Delta_k,\qquad
X(w,t)\in\mathcal D_{\mathrm{cert}}\quad\forall t\in[0,t_f].
$$

D=각 조작 변수의 양의 척도(원래 단위), Δ_k 무차원, X는 실제 해의 상태. 연속 시간 제약은 개념적 요구이며 시간 스텝 끝점만으로 보증하지 않는다. 최적화가 요청한 중간 평가점이 상경계를 침범하면 trust region을 줄이거나 상전이 모델로 전환한 별도 후보를 생성한다. 부적합 점에 단순 큰 penalty를 반환하고 그 결과를 유효 값으로 다시 저장하지 않는다. 유효성 계약 위반 시 원인 코드를 목적함수와 분리한다. 현재 실제 제조 공정의 최적 Δ 및 제약 허용치 not found.

### 5.2 제어: 상경계에 대한 안전 필터

K. P. Wabersich & M. N. Zeilinger (2023), Predictive control barrier functions: Enhanced safety mechanisms for learning-based control, IEEE Transactions on Automatic Control 68(5), 2638–2651. https://doi.org/10.1109/TAC.2022.3175628 ; https://www.research-collection.ethz.ch/entities/publication/777c5871-fd43-4b6f-9b3e-35deb0aa1678 . 연구는 predictive safety filter의 모델 가정이 틀리면 안전 보증도 실패할 수 있음을 지적하며 회복 메커니즘을 제안한다.

이식 가능한 것은 후보와 실행을 분리하는 안전 필터 개념이다. 다음은 우리 공통 엔진용 단순화한 정책이지 논문의 정확한 알고리즘은 아니다.

$$
u^\star=\arg\min_{u\in U}\|W(u-u_{\rm proposed})\|_2^2,\qquad
b_j(X_{k+1})\ge(1-\gamma_j)b_j(X_k).
$$

u는 조작량, W는 각 조작량의 역 단위 또는 정규화 행렬, U는 부품 허용 조작영역, b_j≥0은 안전 영역까지의 signed margin(물리량별 정규화), 0<γ_j≤1은 무차원 조절 변수. X_{k+1}=F(X_k,u,ξ_k), ξ는 불확실한 교란. b_j의 부호·단위와 신뢰구간을 명시한다. 단상 모델의 안전함을 위한 예로 액상 전용 루프라면 포화온도와 실제 온도 사이의 여유 및 펌프 모델 제약을 사용할 수 있다. 실제 margin 값, γ, 미래 예측 정확도: not found. 이미 안전집합 밖이거나 제약식이 미지원 다상 모델로 이어지면 승인된 입력으로 제한하거나 후보를 거부한다. 시뮬레이터가 실제 공장을 제어하는 안전 시스템이라는 주장과 실제 제어 안전 보증은 하지 않는다.

### 5.3 경계 거리와 측정 불확실성을 함께 사용

[제안] 순수 유체의 포화선 근방에서 상 구분에 쓰는 signed distance의 한 정의는

$$
d(T,p)=p-p_{\rm sat}(T),\qquad
u_d^2=\sigma_p^2+
(p'_{\rm sat})^2\sigma_T^2
-2p'_{\rm sat}\operatorname{Cov}(p,T)+u_{\rm curve}^2 .
$$

d,u_d,σ_p,u_curve [Pa], p'_sat [Pa/K], σ_T[K], Cov(p,T)[Pa K]. curve error가 독립적이라는 가정의 선형 근사이다. 혼합물에는 해당 bubble/dew 및 조성 도함수로 일반화한다. 동일 근사로 계산한 saturation 및 측정값 사이 오차 상관이 있으면 교차 항을 더 포함한다. 임계 부근, 강한 비선형, 분포가 여러 상을 덮는 경우 선형 근사가 부적합할 수 있으므로 분포/구간 전파 및 명시적 상평형 평가로 전환한다. 기본 불확실성 전파 근거 JCGM 100:2008 및 101:2008, https://www.bipm.org/en/committees/jc/jcgm/publications ; 2022/2024 새 냉매의 상별 불확실성 사례 https://doi.org/10.1007/s10765-022-03015-y ; https://doi.org/10.1007/s10765-024-03447-8 .

결정 규칙의 한 예:

$$
|d|>k_d u_d+b_{\rm num}
$$

이면 다른 범위 및 안정성 검사를 진행하고, 그렇지 않으면 NEED_STATE / PHASE_AMBIGUOUS로 분류한다. b_num [Pa]는 근찾기/보간 오차 예산, k_d 무차원은 승인된 의사결정 계약 값이다. k_d를 무조건 2라고 정하거나 출판 상대오차와 솔버 tolerance를 섞지 않는다. 프로젝트 σ_T,σ_p, covariance, k_d, b_num 실측/승인값: not found. 센서 갱신 시 경계가 이동할 수 있으므로 저장/복원에도 같은 계측 분포/교정 ID를 사용한다.

### 5.4 통계적 거부: conformal risk control은 물리 hard guard를 대신할 수 없음

A. N. Angelopoulos, S. Bates, A. Fisch, L. Lei, T. Schuster (2024), Conformal Risk Control, International Conference on Learning Representations (ICLR). https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html . 단조 손실에 대한 기대 위험 제어의 일반화를 제시했다. 우리에게 유용한 것은 오류가 큰 예측을 통과시키지 않는 calibration 정책이며, 전체 평균 위험이 작다고 상경계의 최악 위험을 보증하는 것은 아니다.

예시로 독립 calibration의 상태 X_i, 참조 물성 q_i와 예측 \hat q_i를 두고 단상·유효 구간 안에서 비적합 점수 e_i=abs(\hat q_i−q_i)/s(X_i) (무차원), s>0은 q와 같은 단위로 고정한 척도라 하자. 표본 수 n, 목표 miscoverage α∈(0,1)에서 split-conformal의 표준 rank는

$$
k=\lceil(n+1)(1-\alpha)\rceil,\qquad
I(X)=[\hat q(X)-e_{(k)}s(X),\hat q(X)+e_{(k)}s(X)].
$$

k>n이면 무한한 구간으로 처리(또는 유용한 유한 구간을 승인할 수 없어 거부)한다. 교환가능성 등의 가정 아래 marginal coverage를 다루는 방식이지 고정된 (T,p)마다 보장하는 조건부 최대오차가 아니다. 예를 들어 α=0.05에서 19점이면 k=19라 유한 상한을 만들 수 있는 최소 표본 조건만 만족한다. 이 숫자는 19점으로 제조 물성 검증이 충분하다는 뜻이 전혀 아니다. 산술 유도 및 근거: conformal risk control 위 논문; I. Gibbs, J. J. Cherian, E. J. Candès (2023 preprint), Conformal Prediction With Conditional Guarantees, https://arxiv.org/abs/2305.12616 (조건부 보증의 한계 및 조건 제한).

시간 변화가 있는 입력에 대해 A. N. Angelopoulos, R. Barber, S. Bates (2024), Online conformal prediction with decaying step sizes, ICML, PMLR 235:1616–1630, https://proceedings.mlr.press/v235/angelopoulos24a.html 은 온라인 교정의 retrospective coverage 및 안정 분포에서의 시점별 성질을 다룬다. 건조 공정 센서의 분포 이동 모니터링으로 응용할 수 있지만, 과포화/상경계 외삽을 사후 평균 coverage로 합법화하지 않는다. 임계, 액체, 기체, 공정별 교정 세트를 구별하고 부족한 strata는 not found로 둔다. 공통 엔진의 독립 calibration 데이터는 현 시점 not found.

### 5.5 의사결정의 비용: 거부율만으로 모델 선택하지 말 것

[제안] 경제학적 의사결정의 기본적인 손실 비교를 이용한 설계로, 두 종류의 잘못을 별도로 둔다. admissible=실제로 용도 및 물리적으로 적합, accepted=엔진 승인이라 정의.

$$
R_{\rm unsafe}=\frac{N(\neg admissible\land accepted)}{N(\neg admissible)},\quad
R_{\rm false-reject}=\frac{N(admissible\land\neg accepted)}{N(admissible)}.
$$

분모가 0이면 not found/NA, 비율 0이라고 기록하지 않는다. 비용 기반 비교(단위: 프로젝트 비용 단위):

$$
L=C_{ua}N_{ua}+C_{fr}N_{fr}+C_{\rm ref}N_{\rm ref}.
$$

C_ua, C_fr, C_ref는 각각 잘못 승인, 잘못 거부, 참조 재평가의 건당 비용. 임의 추정은 하지 않는다. 공장 경제 비용과 실제 물리 안전은 별개이므로 R_unsafe=0을 사전 고정된 hard guard 회귀시험의 합격 조건으로 두고, 그 안에서 false reject와 계산 비용을 줄이는 것을 권고한다. 이는 이 보고서의 제안이며 의료 모델 위험·NASA 신뢰도와의 연결은 §7의 공식 근거를 참조. 회귀시험의 0건은 모든 연속 상태에 대한 안전 보증이 아니다.

## 6. 새 수치 실험: 최소 잔차/양수 조건과 안정한 상 선택의 차이

### 6.1 목적과 사전 고정 격자

기존 X040은 물 86점의 IAPWS-95/IF97 계산을 이미 수행했다. 이번에는 모델 개발 및 수치해석의 이웃 분야가 중요하게 여기는 'all-roots + global Gibbs selection'을 검증하는 **독립적인 무차원 van der Waals 반례**를 직접 Python NumPy/SciPy로 실행했다. 실제 물/냉매의 정확도를 검증하는 실험이 아니고, 특정 라이브러리 버그 재현도 아니다. 모델 선택 이유: cubic EOS는 복수근 및 준안정 가지를 간명하게 보여준다(예: Rosenberger et al. 2022, https://doi.org/10.1103/PhysRevE.105.045301 ; teqp https://github.com/usnistgov/teqp ; IDAES cubic formulation https://idaes-pse.readthedocs.io/en/stable/explanations/components/property_package/general/pe/smooth_vle2.html ).

실행 전 코드에 고정한 격자: T_r∈{0.85,0.9,0.99,0.999,1.0,1.001,1.01,1.1}, p_r∈{0.1,0.3,0.5,0.7,0.9,0.97,0.99,1.0,1.01,1.1,1.5} 총 88개. T_r<1인 4개 온도 각각의 p/p_sat∈{0.99,0.999,1,1.001,1.01} 20개를 추가하여 108점(합산한 요청 수). 연구자가 정한 숫자이고 산업의 공식 운전허용치가 아니다. 좌표의 임계 guard |T_r−1|≤0.002 AND |p_r−1|≤0.02를 먼저 적용, 포화 guard |p/p_sat−1|≤10⁻⁶를 다음 적용한다. 모든 실험 파라미터는 예시이며 독립 승인값 not found.

### 6.2 지배식과 계산법

몰 기준 van der Waals EOS:

$$
p=RT/(v-b)-a/v^2,\quad
v_c=3b,\quad T_c=8a/(27Rb),\quad p_c=a/(27b^2).
$$

v [m³/mol], a [Pa m⁶/mol²], b [m³/mol], R [J/(mol K)], T [K], p [Pa]. 실제 유체 계수는 선택하지 않았으므로 a,b의 실측 범위 및 단위 수치 not found. 임계점 무차원화 p_r=p/p_c, t=T/T_c, v_r=v/v_c를 사용. 위 EOS를 직접 무차원화하고 자유에너지 적분으로 유도하면

$$
P(t,V)=\frac{8t}{3V-1}-\frac3{V^2},\quad
P_V=-\frac{24t}{(3V-1)^2}+\frac6{V^3},
$$

$$
G(t,p_r,V)=-\frac{8t}{3}\ln(3V-1)-\frac3V+p_rV.
$$

여기서 V=v_r, G=g/(p_cv_c)+온도만의 상수. 같은 t,p_r에서 G 비교에는 상수가 소거된다. V>1/3만 사용하고, P_V<0인 근이 국소 기계적으로 안정한 후보이다. 1개 이상이면 모든 근의 G를 비교해 가장 작은 근을 평형 상태로 분류한다. P_V=0인 두 극값 사이에서 양끝 근의 G가 같아지는 p_sat를 Brent 방법으로 찾았다. 다항식:

$$
3p_rV^3-(p_r+8t)V^2+9V-3=0.
$$

추가로 이상적 단원자 기체 수준의 일정 몰 c_v=3R/2를 갖는 교재형 caloric 가정을 두었다. 따라서 C_v=c_v/(p_cv_c/T_c)=4이고

$$
C_p=4-\frac{t[8/(3V-1)]^2}{P_V}.
$$

C_p 무차원, 실제 c_p는 p_cv_c/T_c [J/(mol K)]를 곱한다. 이 식은 §4의 c_p−c_v 항등식으로 유도된다. 실제 화학종의 cv라고 가정하지 않는다.

재현 코드(이번에 실행한 수치 핵심. 집계·표 출력만 간략화):

~~~python
import numpy as np
from scipy.optimize import brentq
from collections import Counter

Ts=[.85,.9,.99,.999,1.,1.001,1.01,1.1]
Ps=[.1,.3,.5,.7,.9,.97,.99,1.,1.01,1.1,1.5]
rel=[.99,.999,1.,1.001,1.01]

def P(t,v): return 8*t/(3*v-1)-3/v**2
def PV(t,v): return -24*t/(3*v-1)**2+6/v**3
def G(t,p,v): return -(8*t/3)*np.log(3*v-1)-3/v+p*v
def roots(t,p):
    return sorted(float(z.real)
        for z in np.roots([3*p,-(p+8*t),9,-3])
        if abs(z.imag)<1e-8 and z.real>1/3)

def psat(t):
    # PV = 0 -> 4*t*v^3 - 9*v^2 + 6*v - 1 = 0
    vs=sorted(float(z.real)
        for z in np.roots([4*t,-9,6,-1])
        if abs(z.imag)<1e-8 and z.real>1/3)
    a,b=sorted(P(t,v) for v in vs)
    a=max(a,1e-9)
    lo=a+(b-a)*1e-6
    hi=b-(b-a)*1e-6
    def dg(p):
        rr=roots(t,p)
        assert len(rr)==3
        return G(t,p,rr[0])-G(t,p,rr[-1])
    return brentq(dg,lo,hi,xtol=1e-14)

sat={t:psat(t) for t in Ts if t<1}
counts=Counter()
wrong=Counter()
max_p_residual=0
max_cp=0

def classify(t,p):
    global max_p_residual,max_cp
    if abs(t-1)<=.002 and abs(p-1)<=.02:
        counts["C"]+=1; return "C"
    if t<1 and abs(p/sat[t]-1)<=1e-6:
        counts["A"]+=1; return "A"
    rr=roots(t,p)
    ss=[v for v in rr if PV(t,v)<0]
    if not ss:
        counts["F"]+=1; return "F"
    wrong["unstable_roots"]+=sum(PV(t,v)>=0 for v in rr)
    v=min(ss,key=lambda x:G(t,p,x))
    cp=4-t*(8/(3*v-1))**2/PV(t,v)
    max_p_residual=max(max_p_residual,abs(P(t,v)-p))
    max_cp=max(max_cp,cp)
    if not np.isfinite(cp) or cp<=0:
        counts["F"]+=1; return "F"
    if len(ss)>1:
        wrong["two_locally_stable"]+=1
        wrong["smallest_wrong"]+=int(v!=min(ss))
        wrong["largest_wrong"]+=int(v!=max(ss))
    k=("L" if p>sat[t] else "V") if t<1 else "S"
    counts[k]+=1
    return k

for t in Ts: print(t,[classify(t,p) for p in Ps])
for t,p0 in sat.items():
    print(t,p0,[classify(t,p0*f) for f in rel])
print(counts,wrong,max_p_residual,max_cp)
~~~

### 6.3 실제 108점 실행 결과

L=평형 액상, V=평형 기상, S=T_r≥1의 단상(모두 p_r>1인 초임계 상태라는 뜻 아님), C=임계 guard, A=순수 유체 포화 T,p 모호 거부, F=안정한 근 없음/물리 부호 실패. 각 행의 열 순서는 앞서 정의한 11개 압력.

| T_r | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 | 0.97 | 0.99 | 1.0 | 1.01 | 1.1 | 1.5 |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| .85 | V | V | V | L | L | L | L | L | L | L | L |
| .9 | V | V | V | L | L | L | L | L | L | L | L |
| .99 | V | V | V | V | V | L | L | L | L | L | L |
| .999 | V | V | V | V | V | V | C | C | C | L | L |
| 1.0 | S | S | S | S | S | S | C | C | C | S | S |
| 1.001 | S | S | S | S | S | S | C | C | C | S | S |
| 1.01 | S | S | S | S | S | S | S | S | S | S | S |
| 1.1 | S | S | S | S | S | S | S | S | S | S | S |

| T_r | p_sat/p_c (계산값) | .99 | .999 | 1 | 1.001 | 1.01 |
|---:|---:|:---:|:---:|:---:|:---:|:---:|
| .85 | .504491649787 | V | V | A | L | L |
| .9 | .646998351872 | V | V | A | L | L |
| .99 | .960479060894 | V | V | A | L | L |
| .999 | .996004799067 | C | C | C | C | C |

| 판정 | 고정 격자 88점 | 추가 20점 | 전체 108점 |
|---|---:|---:|---:|
| L | 24 | 6 | 30 |
| V | 17 | 6 | 23 |
| S | 38 | 0 | 38 |
| C | 9 | 5 | 14 |
| A | 0 | 3 | 3 |
| F | 0 | 0 | 0 |
| 허용/거부 | 79/9 | 12/8 | 91/17 |

직접 수치 계산의 출처는 바로 위 실행 코드(이 문서 자체, 독립 공개 URL not found). 허용 91점에서 압력 절대 무차원 잔차 최대 7.77×10⁻¹⁵, C_p 최대 131.2078. 허용점 중 국소 안정근이 2개인 상태는 15개(88점 중 5개, 추가 격자 중 10개). 같은 15개 상태에는 각각 P_V≥0인 중간근 1개가 있어서 총 15개 국소 불안정근이 존재했다. 가장 작은 체적근을 무조건 채택하면 9/15, 가장 큰 체적근을 무조건 채택하면 6/15에서 전역 평형상 선택이 틀린다. 이 비율은 구성한 격자에서의 결과이지 실제 설비에서의 발생 확률이 아니다.

**중요 반례**(t=0.9, p_r=0.646351353520≈0.999 p_sat):

| V | P_V | G | C_p | 판정 |
|---:|---:|---:|---:|---|
| 0.603517681 | −5.582016437 | −4.076679994 | 19.706105 | 양수이며 국소 안정, 그러나 더 높은 G로 준안정 |
| 1.089061613 | 0.442856775 | −4.015242003 | −21.303776 | 불안정, 음의 C_p |
| 2.353904769 | −0.127816656 | −4.077810891 | 16.264338 | 전역 평형 기상 |

전역 G 차이는 약 0.001130897 (무차원)이다. 첫 근의 압력 잔차도 근찾기상 작고 C_v=4, C_p>0, v>0이다. 따라서 positivity와 동일 EOS 항등식이 맞더라도 상을 강제하면 잘못된 안정 상태를 반환할 수 있다.

t=0.99에서 p_r=0.959518581833(0.999 p_sat)의 액상 가지 C_p≈159.262, 평형 기상 C_p≈116.676; p_r=0.961439539955(1.001 p_sat)의 평형 액상 C_p≈131.208, 준안정 기상 C_p≈156.187이다. 상을 잘못 고르면 같은 T,p에서 달라진 미분값이 반환된다. 단순 양수 검사에 추가해 전역 안정성 및 미분의 경로·상 태그를 검사해야 한다. 수치 근거: 본문 재현 코드; 물리 근거 https://pages.nist.gov/teqp-docs/en/main/algorithms/VLE.html 및 https://doi.org/10.1103/PhysRevE.105.045301 .

### 6.4 공통 엔진 실제 제공자 회귀시험: 이 실험 이후 해야 할 것

CoolProp과 teqp 및 iapws 모듈은 본 채팅의 로컬 환경에 설치되지 않았고 CoolProp==7.2.0의 패키지 설치 시도는 배포본을 찾지 못했다. REFPROP 라이선스와 DLL도 확보하지 않았다. 아래 **실제 제공자 격자는 설계만 했고 실행 결과 not found**. 이전 일반 조사의 물 86점과 이번 toy 108점을 재사용하되 최신 버전별 실제 상태/예외 기록을 추가한다.

| 시험군 | 추가 사전 지정 시험 | 기대 |
|---|---|---|
| 참조 EOS | 기존 X040의 물, N₂, CO₂ 등의 실제 T,p 격자 + R1234yf T[K]={120,121.6,200,270,350,367.8,367.85,367.9,410,411}, p[MPa]={.001,.1,1,3.3844,4,40,100,101} | 공인 범위 및 상별 차단, 정확히 경계에서는 추가 상태/별도 모델 |
| 신규 냉매 | R-1132(E) T[K]={239,240,275,340,348.81,348.82,348.83,400,401}, p[MPa]={.01,.1,1,3,6.5,6.6}; 실제 EOS 수치 임계압은 별도 확인 | 정확한 실험 범위/critical exception, 독립 검증 없는 범위 거부 |
| 포화/임계 | 각 순수 유체의 지원 포화 T에서 p/p_sat={.99,.999,1,1.001,1.01}; T/Tc={.99,.999,1,1.001,1.01}, p/pc 동일 다섯 값 | 수치 및 물리 임계점 ID를 구별; 두 상 품질의 정보 부족 거부 |
| 2상 수송 | p 또는 T+Q={0,.001,.5,.999,1}, 동일 mixture의 molar Q 및 mass Q 양식 | 8.1 transport 오류 변경, endpoint 허용 여부, 물질수지 |
| 잘못된 조성 | 성분 순서 permutation, 조성 0인 성분 제거 전/후, 몰/질량 혼용, 합계 불일치 | 같아야 할 상태는 일치; 정의가 다른 것은 거부 |
| 미분 | 같은 상 FD stencil, 스텝 h→h/2→h/4; 독립 EOS 미분 비교, 경계를 가로지르는 stencil 강제 주입 | 불안정·비일관 derivative reject; 단상에서만 검사 |
| 범위·오류 주입 | NaN/Inf, p≤0, 단상 임의 강제, μ≤0, cp 변조, stale state after failed update, unsupported property | false success 0, NaN/0/이전 값 fallback 금지 |
| 가속 표 | HEOS, IF97, TTSE/BICUBIC, SVDSBTL 등 동일 테스트; 패치 경계와 얇은 영역 내/외; 고정 해시와 변경 해시 | 원 EOS/표의 차이를 별도 기록; 표 경계 넘어 보간 금지 |
| 혼합 flash | z 조성 ID와 phase envelope별 bubble/dew 앞뒤, near-azeotrope, CO₂/물의 미소 응축량 | 상 라벨, fugacity, 물질수지, 근 전역 안정성; BIP 없으면 거부 |
| FMU | 단계의 가운데 경계 통과, 공급 변동, 복원 전후 동일 후보 시퀀스, 실패 후 재호출 | 에러가 상위 솔버·탐색기로 전파; 저장/복원시 동일 decision trail |

R1234yf 및 R-1132(E) 범위와 기준점 출처: §3 원논문(https://doi.org/10.1007/s10765-022-03015-y ; https://doi.org/10.1007/s10765-024-03447-8 ); R-1132(E)의 348.82 K는 원고 §1. 격자값 중 경계 이외 점은 연구자가 고른 테스트 설정이지 안전 운전 한계가 아니다. 나머지 근거: CoolProp 공식 문서/변경 기록 https://coolprop.org/coolprop/changelog.html ; https://coolprop.org/coolprop/SVDSBTL.html ; REFPROP https://pages.nist.gov/REFPROP-docs/ ; FMI https://fmi-standard.org/docs/3.0.2/ . 미분 불일치 주입에 대한 이번 실험의 별도 FD 결과는 not found; 일반 조사에 AD/FD 및 cp 변조 실험이 있다. 이번 실험은 전역 상 선택 반례를 추가하는 데 범위를 제한하였다.

## 7. 항공우주·의료·계측: 검증 영역과 운전 영역을 분리

### 7.1 용도 기반 근거 수준

NASA-STD-7009B, Standard for Models and Simulations, version B (2024-03-05), 공식 scope: https://standards.nasa.gov/node/263 . NASA-HDBK-7009B, Implementation Guide, version B (2026-02-03), 공식 scope: https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 . 이 표준/핸드북은 모델 개발 및 사용의 신뢰도와 프로젝트가 정의하는 합격 기준을 다룬다. 핸드북은 구현 지침과 예시를 제공하는 별도 자료이다. 실제 프로젝트 승인 기준을 대체하지 않는다. 본 조사에서는 두 공식 소개 페이지를 확인했고 전체 조항별 감사는 수행하지 않았다.

FDA, Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions, 최종 guidance (2023-11), https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . ASME V&V 40-2018의 공식 설명 https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices ; https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/detail.cfm?standard__identification_no=38534 . 의료 분야에서는 모델에 의존하는 의사결정의 영향도와 잘못된 의사결정의 결과에 맞추어 검증 근거 강도를 조정한다. FDA의 guidance는 독립적인 ML 모델에는 직접 적용되지 않는다는 공식 안내도 있다. https://www.fda.gov/medical-devices/medical-device-regulatory-science-research-programs-conducted-osel/credibility-computational-models-program-research-computational-models-and-simulation-associated . 공장 엔진에 의료 규제의 준수를 주장하지 않고 위험 기반 검증 원칙만 이식한다.

[제안] 동일한 물성모델이 다음과 같이 다른 용도에 적합할 수 있다.

| 사용 목적 | 판정 조건 예시(우리 설계) |
|---|---|
| 교육/게임 시각화 | 물리 영역 내 검증된 간편식 허용, 근사와 오차 표시 |
| 공정 비교·운영 설정값 제안 | 해당 상에서 온도/수분/에너지의 사전 허용차와 독립 비교 필요 |
| 실제 설비의 경계 가까운 운전 의사결정 | 정확한 EOS·불확실성 및 독립 실험 근거가 없으면 추천하지 않음 |
| 미지원 다상/화학반응/플라스마 | 별도 모델·검증이 없는 한 승인 불가 |

검증 영역 D_val(q), 의도한 운전 영역 D_use, 출판 유효 영역 D_pub, 실제 구현 지원 D_impl를 구별하여 q별로

$$
D_{\rm certified}(q)=D_{\rm pub}(q)\cap D_{\rm impl}(q)
\cap D_{\rm val}(q)\cap D_{\rm use}.
$$

이것은 고위험 용도용 설계식이다. 실측이 아직 없는 교육용 모델에서는 D_val을 참조 EOS 교차검사 영역으로만 별도 표시하며 실험 검증을 의미하는 태그를 부여하지 않는다. NASA와 FDA의 근거 수준에 따른 검증 접근을 참고한 제안이다. 실제 TAKT 용도별 허용 범위 및 승인권자 판정 not found.

### 7.2 실험 자료: REFPROP 계산값과 ThermoML 계측값의 차이

D. Riccardi, Z. Trautt, A. Bazyleva, E. Paulechka, V. Diky, J. W. Magee, A. F. Kazakov, S. A. Townsend, C. D. Muzny (2022), Towards improved FAIRness of the ThermoML Archive, Journal of Computational Chemistry 43(12), 879–887. https://doi.org/10.1002/jcc.26842 ; https://onlinelibrary.wiley.com/doi/full/10.1002/jcc.26842 ; https://trc.nist.gov/ThermoML/ ; https://data.nist.gov/od/id/mds2-2422 .

ThermoML archive의 2021 데이터 릴리스와 2022 업데이트는 XML 및 JSON, REST 기반 검색과 공개 다운로드를 제공한다. 해당 논문의 보유 자료 기간은 협력 시작부터 2019년 말까지다. 개별 실험점의 방법, 조건, 출처, 확대 불확실성 등이 메타데이터와 함께 나타난다. NIST는 값의 표기 정확성/완전성을 확인했지만 archive 자체가 전 자료의 비판적 타당성을 보증하지는 않는다고 명시한다. https://www.nist.gov/mml/acmd/trc/thermoml ; https://trc.nist.gov/ThermoML/ . 현재 해당 사이트의 직접 열기는 JS 필요 화면이었지만 공식 설명 검색과 논문 본문은 확인했다.

REFPROP FAQ는 REFPROP가 실험 자료 자체를 담은 데이터베이스가 아니라 EOS 및 수송 상관식을 평가하는 프로그램임을 설명한다. https://pages.nist.gov/REFPROP-docs/ . 따라서 CoolProp과 REFPROP 비교, EOS 원문에 포함된 적합 데이터, 독립 실험 holdout을 서로 다른 증거 유형으로 보존한다. ThermoML에 유체가 존재하더라도 원 EOS 적합 데이터와 중복되지 않는 독립 자료인지 확인해야 한다. 이번에 실제 유체별 ThermoML 독립 검증 레코드 다운로드·중복 제거·오차 계산은 not found.

[제안] 물성 검증 레코드 필수 추가 필드: source DOI, data set record ID, method, sample purity, composition basis, measured T,p 및 공분산, phase, q_i 및 확대 불확실성/coverage factor, EOS fitting 포함 여부, 교정/검증 split, 수치 참조와 독립 실험 구별, 라이선스·재배포 권리. 독립 검증 기준점이 적다면 용도 승인 영역을 좁히고 시험을 계획한다.

## 8. 공개 코드와 참조 데이터의 접근 및 권리

두 seed URL 확인: https://coolprop.org/contents 는 직접 열기 실패(cache miss), https://coolprop.org/contents.html 로 공식 내용을 확인했다. https://www.nist.gov/programs-projects/reference-fluid-thermodynamic-and-transport-properties-database-refprop 는 직접 열람했으며 이 소개 페이지의 버전 역사 일부는 오래되어 최신 버전 판단에는 사용하지 않았다.

| 자료/구현 | 접근/라이선스 구별 | 사용 정책 |
|---|---|---|
| CoolProp | 공개 코드, MIT LICENSE https://github.com/CoolProp/CoolProp/blob/master/LICENSE ; https://coolprop.org/contents.html | 배포 시 LICENSE 준수, 정확한 tag/hash 및 참조 EOS 버전 |
| REFPROP | NIST SRD 제공 프로그램, FORTRAN/DLL/GUI 등. 구매 및 라이선스 안내 https://www.nist.gov/srd/refprop ; https://www.nist.gov/programs-projects/reference-fluid-thermodynamic-and-transport-properties-database-refprop | 별도 적법 라이선스 확보. 코드 제공과 자유 재배포 권리를 혼동하지 않음 |
| REFPROP wrapper | 공개 wrapper https://github.com/usnistgov/REFPROP-wrappers | 래퍼 공개 여부와 DLL·계수 데이터 사용 권한 분리 |
| teqp / Clapeyron | 공개 EOS 알고리즘 구현 https://github.com/usnistgov/teqp ; Clapeyron MIT https://clapeyronthermo.github.io/Clapeyron.jl/ | 교차검사·상곡선 연구 후보. 개별 EOS 데이터 및 하위 의존성 권리는 별도 확인 |
| Bell 2024 superancillary | 논문 및 보조 C++ 공개 자료 https://doi.org/10.1063/5.0191228 ; https://coolprop.org/coolprop/SuperAncillary.html | 원 EOS 해시 일치 및 적용 구간 검사. 원 REFPROP 파일을 무단 재배포하지 않음 |
| ThermoML | 논문 기반 공개 데이터 접근 https://data.nist.gov/od/id/mds2-2422 ; https://doi.org/10.1002/jcc.26842 | 원문·개별 자료의 재이용 및 귀속 조건 확인, 실험 자료 검증 |
| NIST WebBook | 공개 웹 열람 https://webbook.nist.gov/chemistry/fluid/ | 계산 테이블의 원 모델을 확인, 자동 대량 사용/재배포 권리는 not found |

권리 주의: 모든 개별 라이선스의 전문, REFPROP의 특정 계약/사내 네트워크 배포 권한, REFPROP 기반 생성표의 상업적 대량 재배포권은 확인하지 못했다(not found). 구매/이용 전에 NIST 계약 확인이 필요하다. 공개 코드나 공개 논문을 읽을 수 있다는 사실만으로 관련 독점 데이터를 재배포하지 않는다.

## 9. 공통 엔진에 이식할 설계 및 거부 의사결정

### 9.1 조회 전 메타데이터와 조회 후 증명서

일반 조사에 기재된 필수 계약 위에 아래를 추가한다. 공통 입력 단계에서 CAD의 region/face role은 물질 ID를 추측할 수 있는 보조 정보일 뿐 식별/조성의 승인 근거가 아니다.

| 필드 | 신규 의미 |
|---|---|
| material identity / composition / basis | CAS 또는 불변 ID, 순수/혼합/습공기/용액, 질량·몰·dry basis, 조성 및 출처 |
| phase intent / admissible phases | 안정 단상, 자동 flash, 명시 2상, 별도 준안정 모형, 허용하지 않는 상 |
| state pair / thermodynamic reference | 독립 상태쌍, SI 변환, 절대압력, h/u/s 기준, 미분 종류·경로 |
| model lineage / range | EOS ID, 계수·BIP hash, 물성별 구간, transport ID, 근사 표 ID와 원 EOS, 라이선스 |
| validation scope / uncertainty | 모델 용도, q별 검증 구간, 실험/참조 비교 구분, coverage 및 오차 |
| result certificate | actual phase, chosen root, stability test status, solver residual, q-unit/basis, fallback reason, measured/derived/approx evidence |
| replay / errors | version, options, phase decision, numerical boundary guard, cache hash, warning, 실패 후 객체 상태 유효 여부 |

근거: IDAES modular property packages/phase equilibrium https://idaes-pse.readthedocs.io/en/stable/explanations/components/property_package/general/pe/smooth_vle2.html ; CoolProp API https://coolprop.org/coolprop/HighLevelAPI.html ; NASA 2024/2026 공식 표준 소개 https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 ; 공개 자료의 버전 변화 https://coolprop.org/coolprop/changelog.html . 표 자체는 우리 설계.

### 9.2 상태 코드 및 실패 후 처리

~~~text
REQUEST
  -> validate identity/composition/unit/reference/capability
  -> determine actual phase (stable flash/phase envelope; no forced guess)
  -> if missing independent state or phase ambiguous: NEED_STATE
  -> if unsupported phase or regime: NEED_MODEL or REJECT
  -> if outside published property domain: REJECT_RANGE
  -> if supported but approximation fails error budget: REFERENCE_RETRY
  -> evaluate exact requested property only for defined phase/path
  -> verify signs, finite, state, global stability, derivative and balances
  -> if failed: REJECT_PHYSICAL / REJECT_DERIVATIVE / REJECT_SOLVER
  -> if usage-specific uncertainty/evidence insufficient: UNQUALIFIED
  -> otherwise ACCEPT_CERTIFIED or ACCEPT_APPROX (explicit allowed use)
~~~

UNQUALIFIED는 탐색 또는 교육 화면에서 제한적 표시가 가능하다는 뜻이지 승인된 설비 설정값으로 반환한다는 뜻이 아니다. REFERENCE_RETRY는 원 모델도 같은 용도·상·출판 범위를 만족한다는 전제에서만 허용한다. 예외를 잡고 임의 온도·밀도를 clamp, 이전 물성값 사용, 0 반환, phase override로 반복 호출하는 것을 금지한다. 실제 물리상은 런 중에 변하므로 후보 적분 중간 단계에서 검사하고 상변화 이벤트를 찾는다. 알 수 없는 유체/상에 대해 정답처럼 보이는 임의 결과를 제공하지 않는다.

근거: CoolProp 8.1 오류 의미 변경 https://coolprop.org/coolprop/changelog.html ; REFPROP의 metastable/mixture error FAQ https://pages.nist.gov/REFPROP-docs/ ; 2023 VLE optimization https://doi.org/10.1002/aic.18029 ; NASA validation scope https://standards.nasa.gov/node/263 . 처리 코드명과 정책은 이 문서의 제안.

### 9.3 적용 순서(제안)

| 우선 | 변경 | 완료 증거 |
|---|---|---|
| P0 | 공통 facade에 입력 계약, phase-aware 안정성, 상별 물성 capability; 거부와 계산 오류 구분 | 기존 86점 및 toy 108점, 실제 CoolProp 버전별 회귀, 오류 주입 검사 |
| P0 | 상태 저장/복원에 model/table hash와 오류·상·참조 상태 추가 | 동일 입력 재생에서 허용/거부 및 물성값 비교; 변경 모델로 복원 시 명시 실패/마이그레이션 |
| P1 | 신뢰영역 및 부품 상변화 능력을 설정값 탐색에 연결 | 경계를 넘는 후보가 조용히 최적 선정되지 않음; 승인 후보의 최종 exact 검사 |
| P1 | 빠른 포화 테이블 + 표/참조 분기 및 자동미분 검증 | 속도·참조 오차·경계별 fallback 비율 기록 |
| P2 | 실제 계측 자료 확보/불확실성 기반 경계 여유 | 유체/상별 독립 holdout, 사전 tolerance 및 사용 목적 승인 |
| P2 | 필요시 자유에너지 기반 대리모델·통계적 교정 | 단상·상경계별 독립성, 미지원 영역 abstention |

자체 성숙도 65/100에 대한 점수 상승은 이 조사나 toy 검증만으로 부여하지 않는다. 실제 엔진 제품 코드 및 FMU 변경은 하지 않았다.

## 10. 조사 한계 및 불확실한 사항

- 기존 일반 보고서는 GitHub에서 읽고 비교했다. 새 보고서는 추가 시각에 국한하였다. 기존 기본 공식/기준 물성표를 중복하지 않고 실제 냉동공조·수소·공정 최적화·ML·제어·검증 분야 출처를 우선했다.
- 직접 계산한 것은 무차원 cubic EOS 108점이며 실제 CoolProp/REFPROP 및 프로젝트 엔진 설치 스윕, 독립 실험 정확도, 새로운 실험 FD 전체 시험: not found(미실행). CoolProp 패키지 설치 시도 실패. 본문 코드의 guard 및 격자는 연구자 선택이고 물리 공식 허용치가 아니다.
- 2026 CoolProp 8.1 changelog 검색 결과와 다시 열린 페이지 버전이 달랐다. 공개 코드 검색 및 배포 이력을 교차 확인했지만 tag별 소스 전수 감사/실행: not found. 실제 개발에서는 pinned tag를 설치하여 재확인 필요.
- R1234yf 원문 초록의 상세 불확실성, 양 냉매 원고의 계수표·superancillary 원고의 외삽 부분은 PDF 텍스트로 확인했다. R1234yf 초록 PDF 페이지 화면도 확인했으나 R-1132(E) 및 Bell 논문의 페이지 화면 요청은 cache miss였다. 다른 논문은 원문 페이지 또는 공식 초록 및 구현 문서로 확인했으며 유료 원문 전체를 읽었다고 주장하지 않는다.
- 사용 목적별 경계 거리, 측정 분포·공분산, 수송계수의 신종 유체 상별 전체 범위, 저랭크/ANN의 제조 공정 독립 최대오차, 법률·라이선스 계약 상세: not found. 숫자를 임의 추정하지 않았다.
- 전해질, 고체 상전이, 플라스마/화학반응, 희박기체 비평형, 실제 다상 유동 수송의 상세 EOS까지 보편 모델로 포함한다는 주장은 하지 않는다. 경제/제어 분야 수식은 설계 영감이고 실제 설비 안전 보증이나 규제 준수는 아니다.

## 11. 최종: 이웃 분야 시각이 우리 공통 물리 엔진에서 바꾸는 것 → 뒷받침하는 출처

| 변경 권고 | 근거 URL |
|---|---|
| 단상 상관식의 연결이 아니라 phase-aware flash/상보 최적화로 후보를 전환; 최종 정확한 제약 재검사 | https://doi.org/10.1002/aic.18029 ; https://idaes-pse.readthedocs.io/en/stable/explanations/components/property_package/general/pe/smooth_flash.html |
| 양수·수렴·작은 잔차 외에 전역 상 안정성을 검사하고 준안정 강제 근 기본 거부 | https://pages.nist.gov/teqp-docs/en/main/algorithms/VLE.html ; https://doi.org/10.1021/acs.iecr.2c00237 |
| EOS의 물성별 불확실성과 간편식·표 오차를 따로 기록; 유체/상의 오차를 전용 | https://doi.org/10.1007/s10765-022-03015-y ; https://doi.org/10.1007/s10765-024-03447-8 |
| 상경계 계산을 고속화하되 구간 밖 외삽 금지; 임계 패치에서 참조 EOS 경로 | https://doi.org/10.1063/5.0191228 ; https://coolprop.org/coolprop/SVDSBTL.html |
| 라이브러리 업그레이드 때 2상 수송, 실패 전달, 기준 상태, 품질·물질수지, BIP를 회귀시험 | https://coolprop.org/coolprop/changelog.html ; https://sourceforge.net/projects/coolprop/files/CoolProp/ |
| 축약 모델은 자유에너지 기반 자동미분을 우선 검토하되 안정성·상·범위 별도 강제 | https://doi.org/10.1103/PhysRevE.105.045301 ; https://doi.org/10.1063/5.0146634 |
| 후보 탐색의 신뢰영역/안전 필터 및 측정 불확실성에 따른 상 모호성 거부 | https://pyomo.readthedocs.io/en/stable/explanation/solvers/trustregion.html ; https://doi.org/10.1109/TAC.2022.3175628 ; https://www.bipm.org/en/committees/jc/jcgm/publications |
| 통계적 교정은 검증된 물리 도메인 내부에만 적용하고 marginal coverage를 경계 안전 보증으로 오용 금지 | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://proceedings.mlr.press/v235/angelopoulos24a.html |
| 물성 검증 영역을 용도별로 관리, 모델 위험에 비례하는 독립 검증 근거 | https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| 참조 계산 비교와 독립 계측 데이터 검증 분리; 공개 코드와 참조 DB의 권리 분리 | https://doi.org/10.1002/jcc.26842 ; https://pages.nist.gov/REFPROP-docs/ ; https://www.nist.gov/srd/refprop ; https://github.com/CoolProp/CoolProp/blob/master/LICENSE |
