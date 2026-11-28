---
id: M101-webgpt
question_id: M101
domain: manufacturing-processes
source: webgpt
title: 차체 패널 점용접의 너깃 크기와 접합 품질
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_BODY_JOIN 행의 공정 모델·실측 연결 한계
---
# M101 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M101 연구 보고서 — 자동차 차체 패널 저항 점용접(RSW)의 용융 너깃 성장 축약 모델

조사일: 2026-11-28. 일반 웹 검색 및 공개 원문 열람. Deep Research 미사용.

## 0. 요약 및 채택 판정

**조건부 채택 권고: 전류 제어형 환형 저항–엔탈피 열망에 유효 접촉면적의 시간 변화를 결합한 축대칭 저차 모델(M101-R1).** 한 점의 용접을 공장 사건 시계와 별개의 물리 시간으로 적분하여 최종 융합 직경, 침투 깊이, 용융 이력, 전기에너지 및 적용 범위 이탈 상태를 반환한다. Kim/Eagar(1988)의 집중 열수지, Babu 등(2001)의 실측 기반 접촉저항, Zhao 등(2019)과 Zhou 등(2022)의 전기·열·기계 결합 모델을 결합한 본 보고서의 설계안이다. 이미 독립 검증된 단일 논문 모델이라는 뜻은 아니다. 근거: https://eagar.mit.edu/publications/Eagar069.pdf ; https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.3390/ma12071108 ; https://doi.org/10.2355/isijinternational.ISIJINT-2022-100

| 항목 | 판정 |
|---|---|
| 전류·전압 적분, 에너지 보존 | 채택 |
| 접촉면 성장과 온도 의존 저항 | 조건부 채택, 독립 계측 필요 |
| 엔탈피 기반 융합 직경 및 깊이 | 조건부 채택, 단면 검증 필요 |
| 단일 집중정수 모델 R0 | 제한된 공정 내 보간용 |
| 전류·시간만의 범용 직경식 | 보류 |
| 직경만으로 모든 강도 및 충돌 성능 보증 | 보류 |
| 모든 계수의 독립 계측과 블라인드 검증을 완료한 축약 모델 | not found |

판정은 본 보고서의 권고이며 근거는 위 문헌 및 https://doi.org/10.2355/isijinternational.ISIJINT-2015-151 이다.

근거 구분: [확립] 보존 법칙 및 측정 정의; [관행] 표준 시험이나 특정 공정에서 사용하는 경험식; [실험] 실제 시편 또는 독립 시험의 관측; [설정] FE 입력 및 피팅 계수(실측과 분리); [논쟁/제한] 서로 다른 관찰 및 모델 실패 조건; [제안] 본 보고서의 구현·검증 설계. not found는 이번 조사에서 확인하지 못했다는 뜻이며 자료 부재의 증명이 아니다.

가정: 구리계 수냉 전극, 평탄한 두 장의 알려진 강판과 코팅, 단일 점, 축대칭 근사, 전류 제어, 비배출 조건을 1차 대상으로 결정했다. DP590/DP600은 문헌의 연구 사례이지 특정 차종 양산 레시피가 아니다. 3장, 접착제 병용, Al/강 혼재, 알루미늄, 배터리 탭에는 자동 전용하지 않는다. 이 제한은 보고서의 설계 선택이다.

## 1. (a) 공정 경계와 측정 계약

### 1.1 공정의 시작·끝

[관행] 압착(squeeze), 통전(weld), 전류가 꺼진 뒤 힘 유지(hold), 전극 분리(release)를 구별한다. 압착으로 접촉 상태가 형성되고 전류 및 냉각 이력이 이어진다. 근거: Zhao 등(2019) https://doi.org/10.3390/ma12071108 ; ISO 18278-2:2016 https://www.iso.org/standard/52317.html

[제안] 부품 상태는 압착 전에 취득하고 완료 후 두 판재 사이의 weld joint 레코드로 기록한다. 전기 경계는 전압 탭 사이, 열 경계는 전극의 냉각수 및 주변 판재로 설정한다. 냉각 중 현재 액상량은 감소하더라도 최종 응고된 융합 영역의 이력은 지우지 않는다. 배출 후 최종 건전한 융합 영역은 별도 확인해야 한다. 근거: https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 ; https://doi.org/10.2355/isijinternational.ISIJINT-2015-151

### 1.2 입력 및 출력

다음은 권고하는 계측 계약이다. 센서 위치, 교정 성적서, 시간 동기화, 정확도·분해능, 원시 파일 ID를 함께 저장한다. 미확인 값을 0으로 바꾸지 않는다.

| 변수 | 기호·단위 | 측정 및 기록 방식 | 근거 URL |
|---|---|---|---|
| 판재 스택 | N_s [장], t_i [m], t_stack=Σt_i | 모재 강종, 두께, 코팅 양면, 적층 순서, 겹침, 간극, 가장자리 및 기존 용접점 거리. 교정 마이크로미터로 각 판재를 측정하고 코팅 포함 여부 명시 | https://www.iso.org/standard/83934.html ; https://www.iso.org/standard/52317.html |
| 전극 | d_e, R_tip [m] | 재질, 면 직경, 곡률, 마모, 드레싱 이력; 팁 직경을 실제 접촉 직경과 동일시하지 않음 | https://doi.org/10.1016/j.jmatprotec.2007.04.127 |
| 전류 | I(t) [A] | 2차 회로 센싱 코일과 교정 전류계. AC/DC, RMS/peak, 펄스별 on/off 구분 | https://www.iso.org/standard/39997.html |
| 전압 | U(t) [V] | 전극 전압 탭 차동 계측, 동기화, 유도 성분 보정 | https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 |
| 전극력 | F(t) [N] | 축 방향 가압력을 로드셀로 측정. 공압 공급 압력 Pa와 다름 | https://www.iso.org/standard/44795.html |
| 통전 및 압착 시간 | t_sq,t_w,t_hold [s] | 전류 파형과 힘 이력으로 실제 시점 기록. AC cycle은 주파수와 함께 저장 | https://www.iso.org/standard/39997.html ; https://doi.org/10.3390/ma12071108 |
| 접촉 면적 | A_app,j,A_real,j [m²] | 양쪽 전극–판재(ES) 및 판재–판재(SS) 계면 분리; 겉보기 접촉 영역과 미세 실접촉 면적 구분 | https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.1016/j.jmatprotec.2007.04.127 |
| 냉각 | T_c [K], q_v [m³/s], ṁ [kg/s] | 입출구 온도, 유량, 냉각 유로, 공유 순환수와 보충수 구분 | https://eagar.mit.edu/publications/Eagar069.pdf ; https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 |
| 단면 너깃 | d_FZ,h_FZ [mm] | 중심 절단, 연마, 에칭, 교정 현미경으로 응고 융합 경계 측정. 비대칭이면 절단 방향과 판재별 깊이 | https://www.iso.org/standard/81124.html ; https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 |
| 인장전단 | P_max [N 또는 kN], E_fail [J], mode | 겹침 인장전단의 최대 하중, 하중–변위 곡선, 계면파괴/인발/혼합 | https://www.iso.org/standard/61273.html ; https://doi.org/10.3390/ma12071108 |
| 결함 | expulsion, δ_i [mm] | 배출 관측, 압흔 깊이 및 각 판재 두께 대비 압흔율 | https://doi.org/10.2355/isijinternational.ISIJINT-2015-151 |

[확립/정의] 전류 RMS, 에너지 및 동적 저항:

$$
I_{\rm rms}=\sqrt{\frac{1}{t_b-t_a}\int_{t_a}^{t_b}I(t)^2\,dt},
\quad W_{\rm elec}=\int U_{\rm res}(t)I(t)\,dt,
\quad R_{\rm dyn}=U_{\rm res}/I.
$$

RMS의 분모는 지정한 측정구간(s), 휴지 포함 여부를 명시한다. U_res는 유도 성분을 제거한 저항성 전압(V), W_elec는 전압 탭 사이 에너지(J), R_dyn은 Ω이다. I가 0 또는 측정 불확도 수준이면 나눗셈하지 않는다. AC 등에서는 구간 에너지 등가 저항을 R_eq=∫UI dt/∫I² dt로 정의할 수 있다. 전원 1차 측 전체 소비 kWh는 별도 계측하며 전극단 에너지와 구분한다. 근거: https://www.iso.org/standard/39997.html ; https://eagar.mit.edu/publications/Eagar069.pdf

[제안] 냉각수 순환량 V_w=∫q_v dt [m³/spot], 제거열 Q_w=∫ṁ c_pw(T_out−T_in)dt [J/spot]으로 계산한다. c_pw는 물의 비열 J/(kg·K), T는 K. 용접점별 할당과 공장 공유 냉각계의 실제 보충수 소비는 구분한다. 열 지연이 있으므로 냉각 측정 시간창 및 해당 용접점 수를 기록하고 총량을 그 수로 나눈다. 열수지 근거: https://eagar.mit.edu/publications/Eagar069.pdf

### 1.3 표준

공개 초록 및 미리보기에서 확인한 적용 범위다. 유료 전문의 모든 세부 판정 조항을 검토한 것은 아니다. 표준의 적용 범위는 본 축약 모델의 검증된 범위와 다르다.

| 표준 | 역할 | 공식 URL |
|---|---|---|
| ISO 14373:2024 | 저탄소 무도금/코팅 강판 2~3장, 최대 단판 두께 0.4~3.0 mm, 두께비 ≤3:1 | https://www.iso.org/standard/83934.html |
| ISO 18278-2:2016 | 무도금/코팅 판재 단판 0.4~6 mm의 용접성, 전류 허용 범위 및 전극 수명 | https://www.iso.org/standard/52317.html |
| ISO 669:2016 | 저항용접 설비의 기계·전기 특성 측정 | https://www.iso.org/standard/44795.html |
| ISO 17657-2:2005 | 센싱 코일 전류계, 50/60 Hz AC 및 DC 전류 RMS와 시간 | https://www.iso.org/standard/39997.html |
| ISO 17639:2022 | 용접부 거시·미시 단면 시험 | https://www.iso.org/standard/81124.html |
| ISO 14273:2016 | 겹침 인장전단 시험, 판재 0.5~10 mm, 최대 용접 직경 7√t (t는 mm 수치) | https://www.iso.org/standard/61273.html |
| ISO 10447:2022 | 박리·치즐 시험, 판재 두께 0.5~3 mm | https://www.iso.org/standard/82253.html |
| AWS D8.1M:2021 | 자동차 강판 저항 점용접 품질 기준 | https://pubs.aws.org/p/2067/d81m2021-specification-for-automotive-weld-quality-resistance-spot-welding-of-steel |
| AWS D8.9M:2022 | 자동차 강판 용접성 및 전극 내구성 시험 | https://pubs.aws.org/p/2095 |

특정 OEM의 제품별 허용 직경 및 하중, 장비별 교정 허용차, 모델 오차 허용차: not found. 적용 규격 및 제품 도면을 별도 확보해야 한다.

## 2. (b) 물리 모델

### 2.1 핵심 원전

| 저자·연도·학술지/학회 | 근거와 URL |
|---|---|
| E. W. Kim, T. W. Eagar, 1988, SAE Technical Paper 880278, Parametric Analysis of Resistance Spot Welding Lobe Curve | 집중정수 열수지와 축/반경방향 손실, lobe, Fig.1 및 식 (1)~(3), (8)~(9), (16). https://eagar.mit.edu/publications/Eagar069.pdf |
| S. S. Babu, M. L. Santella, Z. Feng, B. W. Riemer, J. W. Cohron, 2001, Science and Technology of Welding and Joining 6(3), 126–132 | 압력·온도·항복응력과 접촉저항, 실측 및 고압 한계. https://doi.org/10.1179/136217101101538631 ; https://impact.ornl.gov/en/publications/empirical-model-of-effects-of-pressure-and-temperature-on-electri/ |
| S. C. Wang, P. S. Wei, 2001, Journal of Heat Transfer 123(3), 576–585 | 동적 저항 단계 해석, 공개 초록. https://doi.org/10.1115/1.1370502 |
| P. Rogeon, P. Carre, J. Costa, G. Sibilia, G. Saindrenan, 2008, Journal of Materials Processing Technology 195, 117–124 | 별도 장치에서 접촉저항 측정, 전극 마모, 거시·미시 접촉. https://doi.org/10.1016/j.jmatprotec.2007.04.127 |
| Dawei Zhao, Yuanxun Wang, Peng Zhang, Dongjie Liang, 2019, Materials 12(7), 1108 | DP600 다조건 FE와 실제 단면 및 기계시험. https://doi.org/10.3390/ma12071108 ; https://pdfs.semanticscholar.org/40c1/e7715a7a946bd77ab085623dc9da2277f215.pdf |
| Kang Zhou, Gang Wang, Wenxiao Yu, Huan Li, Mikhail Ivanov, 2022, ISIJ International 62(9), 1896–1907 | DP590 MFDC 동적 신호와 최종 단면, 계측 장비. https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 ; https://www.jstage.jst.go.jp/article/isijinternational/62/9/62_ISIJINT-2022-100/_html/-char/ja |

### 2.2 확립된 전기–열 기준식

[확립] 준정적 전기전도 및 열전도(대류성 금속 유동 및 유도 효과는 이 기준식에서 생략):

$$
\nabla\cdot\mathbf J=0,\quad
\mathbf J=-\sigma_e(T)\nabla\phi,\quad
q'''_J=\rho_e(T)|\mathbf J|^2,
$$
$$
\frac{\partial H_v}{\partial t}=\nabla\cdot(k(T)\nabla T)+q'''_J,\quad
H_v=\rho_m\left[\int_{T_0}^{T}c_p(\theta)d\theta+L_f f_l(T)\right].
$$

J: 전류밀도 A/m², φ: 전위 V, σ_e: 전기전도도 S/m, ρ_e=1/σ_e: 전기비저항 Ω·m, q'''_J: 체적 발열 W/m³, k: 열전도도 W/(m·K), ρ_m: 질량밀도 kg/m³, c_p: 비열 J/(kg·K), T: 온도 K, L_f: 융해잠열 J/kg, f_l: 액상분율 0~1, H_v: 기준온도 T_0 대비 체적 엔탈피 J/m³, t: s. 밀도 일정은 축약안의 가정이다. 잠열을 이미 포함한 엔탈피/겉보기 비열을 이용하면 다시 잠열을 더하지 않는다. 근거: Zhao 식 (1)~(4) https://doi.org/10.3390/ma12071108 ; Kim/Eagar https://eagar.mit.edu/publications/Eagar069.pdf

경계 접촉면 j의 면적비저항 r''_j [Ω·m²]를 쓰면 전압 점프와 계면 발열은 Δφ_j=r''_j J_perp,j [V], q''_j=r''_j J_perp,j² [W/m²]. J_perp는 법선 전류밀도 A/m². 접촉저항의 근거: https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.1016/j.jmatprotec.2007.04.127

분기 없는 집중 회로에서는

$$
R_{\rm total}=R_{e1}+R_{s1}+R_{es1}+R_{ss}+R_{s2}+R_{es2}+R_{e2},
\qquad P=I^2 R_{\rm total}.
$$

e는 전극, s는 판재, es는 전극–판재, ss는 판재–판재 계면, 모든 R은 Ω, P는 W. 전압 탭에 포함된 경계만 모델링한다. 일정 전류에서 R 감소는 총발열 감소 방향이지만 일정 전압에서는 P=U²/R이므로 반대다. 동일 전류에서 면적 증가로 전류밀도가 낮아지며, 온도에 따른 모재 저항 증가 및 열 전도와 경쟁한다. 근거: https://eagar.mit.edu/publications/Eagar069.pdf ; https://doi.org/10.1115/1.1370502

### 2.3 접촉저항 및 면적

[확립/이상화] 반무한 균질 도체 한 쌍, 한 개의 원형 미세 접촉점에 대해 Holm 수축 저항 및 얇은 막 저항을 합하면

$$
R_c=\frac{\rho_{e1}+\rho_{e2}}{4a_\mu}+
\frac{r''_{\rm film}}{\pi a_\mu^2}.
$$

a_μ [m]는 미세접촉의 유효 반경, r''_film [Ω·m²]는 막의 면적비저항. 단일점 수축 저항과 막 저항의 반경 의존성이 다르다. 미세 다중접촉, 거시 전류 경로, 판재 벌크와 혼용하지 않는다. Babu의 깨끗한 다중 접촉 표현과 그 가정은 식 (1), (6)을 참고한다. https://doi.org/10.1179/136217101101538631 ; https://www.researchgate.net/publication/233566470_Empirical_model_of_effects_of_pressure_and_temperature_on_electrical_contact_resistance_of_metals

[제안] 구면 탄성 접촉의 Hertz 반경 a_H=(3FR*/4E*)^(1/3), 1/E*=(1−ν₁²)/E₁+(1−ν₂²)/E₂는 초기 추정에 한정한다. F [N], R* [m], E* [Pa], ν [무차원]. 미세돌기의 완전 소성 근사 A_real≈F/H_hard, H_hard [Pa]는 별도 이상화이며 HV 수치를 Pa로 직접 입력하지 않는다. 가열된 얇은 판재의 거시 접촉이나 융합 반경은 이 이상식으로 고정하지 않는다. 접촉 면적/압력 효과 및 가공경화 근거: https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.1016/j.jmatprotec.2007.04.127

[설정/관행] Zhao 식 (5)~(7)의 단위 명시형:

$$
R_{c,0}=r_c(F/F_{\rm ref})^{-m},\quad F_{\rm ref}=1\,{\rm N},
\quad R_c(T)=R_{c,0}\max\left(0,\frac{T_m-T}{T_m-T_0}\right).
$$

r_c [Ω]는 1 N 기준 경험계수, m은 무차원, T_m,T_0는 용융 기준 및 상온(K, 온도차에 °C도 가능). max는 본 보고서의 음저항 방지 구현. 선형 관계는 상온~용융점 근사로 한정한다. 원문의 접촉 인공층 비저항 변환은 ρ_c=R_c A_app/ℓ_c (Ω·m); A_app [m²], ℓ_c [m]. https://doi.org/10.3390/ma12071108

Zhou 식 (4)~(5), (10)의 대안은 R_c=r_c(F/F_ref)^−0.7 × ρ̄_e(T)/ρ̄_e(T_0) × σ_y,min(T)/σ_y,min(T_0). ρ̄_e [Ω·m]는 두 소재 평균 비저항, σ_y,min [Pa]는 접촉 소재 중 작은 항복응력. 원문은 FE 접촉 요소의 힘을 취급하므로 동일 계수를 전체 힘에 무조건 적용하지 않는다. https://doi.org/10.2355/isijinternational.ISIJINT-2022-100

[실험/논쟁] Babu 등은 고압에서 접촉저항을 과소평가하고 미세돌기 가공경화를 원인으로 제시한다. 온도에 따른 벌크 비저항 증가와 연화가 경쟁하여 접촉저항의 최대점이 나타날 수 있다고 예측했다. 모든 조건에서 선형 감소한다고 가정할 근거는 없다. https://impact.ornl.gov/en/publications/empirical-model-of-effects-of-pressure-and-temperature-on-electri/

### 2.4 권고 모델 R1 — 축대칭 환형 저항–엔탈피 열망

[제안] 집중 열수지를 소수의 환형 셀과 두께 방향 셀로 확장한다. 초기 구현의 후보는 반경 방향 16~32셀, 판재당 두께 방향 2~4셀이다(검증된 분해능이 아닌 설계 예시). 전극 및 인접 판재의 열용량과 냉각을 포함한다. 근거 물리: https://eagar.mit.edu/publications/Eagar069.pdf ; https://doi.org/10.3390/ma12071108

환형 셀 면적 A_i=π(r_(i+1)²−r_i²) [m²], 체적 V_i=A_i ℓ_z [m³]. 전극 및 판재 접촉 계면 j의 겉보기 반경을 a_j로 둔다. 접촉 성장의 제안 상태식:

$$
p_j=F/A_{{\rm app},j},\quad
a_{j,eq}=\operatorname{clip}\left(a_{j,0}(F/F_0)^{n_j}(H_{j,0}/H_j(T))^{b_j},
a_{j,min},a_{j,max}\right),
$$
$$
a_{j,k+1}=a_{j,k}+(1-e^{-\Delta t/\tau_j})(a_{j,eq}-a_{j,k}),
\quad A_{{\rm app},j}=\pi a_j^2.
$$

p_j [Pa], F,F_0 [N], a와 그 한계 [m], H_j [Pa]는 온도 의존 경도 또는 사전에 정의한 유동응력, n_j,b_j 무차원, τ_j [s], Δt [s]. clip은 설정한 상하한으로 제한. 실제 접촉 확인 후 초기화하고 힘이 0인 상태는 별도 분리한다. 액상에 H→0인 공식을 적용하지 않고 융합면 상태로 전환한다. 힘 감소 시 이력 의존성 및 이 식의 독립 실측 n_j,b_j,τ_j: not found. 이는 문헌의 물리적 효과를 반영한 신규 상태식이며 문헌의 원식이 아니다. https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.1016/j.jmatprotec.2007.04.127

계면의 환형 셀과 접촉 원의 교집합 면적 A^c_i,j를 계산한다. 압력 분포를 풀지 못하는 기본 모델에서는 균일 평균 압력을 가정한다. 저항 계산은 두 방식 중 하나로 한다.

1. 직접 측정한 면적비저항 r''_j(p,T,s) [Ω·m²]로 R_i,j=r''_j/A^c_i,j. s는 코팅·표면·융합 상태. 비접촉 부분은 전기 경로 없음.
2. 위 경험식으로 계면 전체 R_c를 구할 경우 r''=R_c A_app으로 환산하고 각 접촉 환형 면적에 비례하는 병렬 컨덕턴스를 부여한다. 힘으로 반영한 미세접촉 효과를 추가 면적 계수로 이중 적용하지 않는다.

판재 축 방향 R_z=ρ_e ℓ_z/A_i, 반경 방향 R_r=ρ_e,eff Δr/(2πr_bℓ_z), r_b는 셀 경계 반경(m). 모든 R은 Ω. 반경 링크는 전류 펼쳐짐을 표현한다. 키르히호프 법칙으로 전기망 풀이:

$$
\sum_v g_{uv}(\phi_u-\phi_v)=I_{u,ext},\quad
g_{uv}=1/R_{uv},\quad I_{uv}=g_{uv}(\phi_u-\phi_v),
\quad P_{uv}=I_{uv}^2R_{uv}.
$$

g [S], φ [V], I [A], P [W]. 한 전극 전위를 기준으로 다른 전극에 총 전류를 공급한다. 열망은 G_uv=k_eff A_uv/ℓ_uv [W/K], 계면 G_c=h_c A^c, 냉각수 G_w=h_w A_w. h_c,h_w [W/(m²·K)]는 접촉 및 물측 대류계수, A [m²], ℓ [m]. 서로 다른 셀은 직렬 열저항을 이용하여 등가화한다.

$$
E_u^{k+1}=E_u^k+\Delta t\left[
\sum_e w_{ue}P_e+\sum_v G_{uv}(T_v-T_u)
+G_{u,c}(T_c-T_u)+G_{u,a}(T_a-T_u)\right].
$$

E_u=H_v V_u [J], w_ue [무차원]은 전기 링크 e 발열의 노드별 배분율(합=1), T_c,T_a [K]는 냉각수와 외부 경계. 내부 전도 항은 상대 노드에서 반대 부호. 계면 발열을 두 노드에 분배하되 합계는 한 번만 반영한다. 독립 열 배분 계수 실측 전에는 대칭 배분 등 가정을 기록한다.

엔탈피에서 온도를 역산하고 f_l(T)=clip((T−T_s)/(T_l−T_s),0,1)을 사용할 수 있다. 고상선 T_s 및 액상선 T_l [K]. 이는 선형 분율 제안이며 합금의 측정 엔탈피 표가 있으면 우선한다. 등온 상변화는 별도 처리한다. 근거: https://doi.org/10.3390/ma12071108 ; https://doi.org/10.2355/isijinternational.ISIJINT-2022-100

완전 용융 이력 M_u^(k+1)=M_u^k OR (T_u^(k+1)≥T_l,u). 고상선 도달 이력도 별도로 저장하여 부분용융 포함 여부를 측정 정의에 맞춘다. 판재 양쪽에 걸쳐 중심과 연결된 계면 융합 셀 집합에서 A_FZ=Σ A_i [m²]로 구하고 d_eq=2√(A_FZ/π) [m]. 단면 중심 절단에서 두 경계 사이 직경 d_FZ와 축대칭의 면적 등가 직경은 일치하지만 비대칭이면 구별한다. 침투 깊이 h_FZ는 중심에서 위아래 융합 경계 사이 거리, 침투율 h_FZ/t_stack(전체 스택 분모), 판재별 h_i/t_i. 논문 분모와 다르면 변환한다. 단면 관측 근거: https://doi.org/10.2355/isijinternational.ISIJINT-2022-100

### 2.5 대안 R0 — 집중 열수지와 용융 체적

[제안] 공장 규모에서 R1이 지나치게 비싸면 Kim/Eagar의 모델 구조를 축약한다. 용융 전 C_eff dT/dt=η I²R_total−G(T−T_c). 용융 구간은 T≈T_m이라 두고

$$
H_m\,\dot V_n=\eta I^2R_{\rm total}-Q_{\rm loss},\quad
V_n=\pi a_n^2 h_n,\quad
Q_{\rm loss}=G_a(T_m-T_c)+G_r(T_m-T_{\rm outer}).
$$

C_eff [J/K], η [0~1]은 hot zone으로 분배되는 비율, H_m [J/m³]은 정의한 체적당 용융 비용, a_n,h_n [m]는 반경 및 두께, G_a,G_r [W/K]는 축/반경 손실, T_outer [K]는 인접 고체. 이미 가열된 물질은 잠열만, 새로 편입되는 찬 물질은 현열도 고려하여 중복 방지. 현재 액상체적과 최대 용융 이력을 별도 보존한다. 고정 h_n이면 d_n=2√(V_n/(πh_n)), h_n=κa_n이면 d_n=2(V_n/(πκ))^(1/3). κ는 무차원. 기하 가정에 따라 에너지 지수가 다르므로 d∝(I²t)^(1/3)은 보편법칙이 아니다. Kim/Eagar의 원판형, 최대 침투 80% 및 팁 직경에 대한 가정은 그 모델의 선택이다. https://eagar.mit.edu/publications/Eagar069.pdf

R0의 C_eff, η, G_a,G_r,κ를 동일 차체 스택에서 각각 독립 측정한 범위: not found. 최종 직경만으로 여러 계수를 동시에 피팅하면 식별성이 부족하다. R0는 제한적 보간 및 에너지/시간 추정에만 사용한다.

### 2.6 강도는 별도 출력

[정의] P_max=max P(x) [N], E_fail=∫_0^x_f P(x)dx [J], x [m]는 시험 변위, 종료점 x_f를 명시한다. 최대 하중과 명목응력을 구별한다. [제안] 계면 전단 파괴의 P_IF=s_IF πd²/4, 인발 파괴의 P_PF=s_PF πdt_eff, P_model=min(P_IF,P_PF)를 제한적으로 피팅할 수 있다. s_IF,s_PF [Pa]는 유효 강도이며 순수 재료의 인장강도로 대체하지 않는다. d,t_eff [m]. 편심, HAZ 연화, 공극, 파괴모드별 검증이 필요하다. 범용 독립 강도계수: not found. 관련 기계시험 근거: https://doi.org/10.2355/isijinternational.ISIJINT-2015-151 ; https://doi.org/10.3390/ma12071108 ; https://www.iso.org/standard/61273.html

## 3. (c) 문헌 수치·독립 계측·실패 범위

### 3.1 계수 및 물성

| 항목 | 수치/조건 | 근거 등급과 한계 | URL |
|---|---|---|---|
| 힘 지수 m | 0.5~1, 선택값 0.7 | 문헌 경험식 설정, 같은 스택 독립 신뢰구간 not found | https://doi.org/10.3390/ma12071108 |
| r_c 상온 1 N 기준 | SS 2.75×10⁻² Ω, ES 1.375×10⁻² Ω | Zhao/Zhou가 재사용한 설정. 독립 계측 두 건이 아님. 원시 데이터·불확도 not found | https://doi.org/10.3390/ma12071108 ; https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 |
| DP600 용융 기준과 초기온도 | 1500 °C, 20 °C | FE 설정; 고상선/액상선 독립 측정 not found | https://doi.org/10.3390/ma12071108 |
| DP600 및 전극 밀도 | 7800, 8900 kg/m³ | Zhao Table 3 모델 물성 | https://doi.org/10.3390/ma12071108 |
| 탄성계수·포아송비 | 213/115 GPa, 0.30/0.35 | DP600/전극 Table 3 상온 설정 | https://doi.org/10.3390/ma12071108 |
| 항복응력 | DP600/전극 FE 입력 360/230 MPa. Table 1의 DP600 Rp0.2는 407 MPa | 서로 다른 표의 값이며 동일 실측값으로 합치지 않음 | https://doi.org/10.3390/ma12071108 |
| DP590 소재 특성 | 항복 355 MPa, 인장 590 MPa, 연신 20% | Zhou Table 1, 무도금 1.50 mm | https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 |
| 냉각수측 h_w | Zhou: 공동 100 °C 미만 3800, 이상 20000 W/(m²·K). Zhao: 41870 W/(m²·K), 물 10 °C 가정 | 각각 FE 경계 조건. 유량·유로를 통제한 공통 독립 계측 범위가 아님 | https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 ; https://doi.org/10.3390/ma12071108 |
| 마찰계수 | 0.05 | Zhou 시행착오/경험 설정, 측정 불확도 not found | https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 |
| 거시 접촉 반경 | Zhao Fig.10, F=3.5 kN, 팁 3 mm 반경, SS 약 4.6 mm | 초기 압착 FE 결과, 실측 미세접촉/너깃이 아님 | https://doi.org/10.3390/ma12071108 |
| 열물성 H(T),k(T),ρ_e(T),c_p(T),열팽창 | Zhao Fig.3~7; 접촉 물성 Fig.8 | 모델 입력 그래프, 원시 수치표와 계측 불확도 not found | https://pdfs.semanticscholar.org/40c1/e7715a7a946bd77ab085623dc9da2277f215.pdf |
| 접촉 열전달 h_c, 면적 성장 n,b,τ, 융합면 전이 | not found | 같은 강종·코팅·전극 조건에서 독립 계측 필요 | https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.1016/j.jmatprotec.2007.04.127 |
| 강종별 잠열·고상선/액상선 독립 측정 범위 | not found | Zhou §2.1의 잠열 인쇄값 2.72×10⁻⁵ J/kg은 단위/지수 이상 가능성이 있어 원출처 확인 전 사용하지 않음 | https://www.jstage.jst.go.jp/article/isijinternational/62/9/62_ISIJINT-2022-100/_html/-char/ja |

서로 다른 h_w 수치를 모아 보편적 난수 범위로 삼거나 DP600 곡선을 DP590에 몰래 대입하지 않는다.

### 3.2 실제 독립 접촉저항 연구

Babu 등(2001), Science and Technology of Welding and Joining 6(3), 126–132. DQSK/DF140 무도금 강 및 Cu–1Cr 전극 시편의 압력별 접촉저항을 상온에서 측정. 원래 표면 거칠기를 유지하고 아세톤 세정한 원판형 시편을 사용. 상온 항복응력 DQSK 180 MPa, DF140 793 MPa, 전극 공칭 450 MPa. ORNL 측정 전류 2~4 mA, EWI 1~10 A. 힘, 전압, 전류를 기록했다. 온도 관계는 상온 접촉 실험과 온도 의존 물성의 결합으로서 모든 온도의 독립 실측은 아니다. 고압 과소예측을 보고했다. 식 (6), Tables 2–4, Figs.7–10을 확인한다. 압력별 원시 수치 파일, 완전한 계측 불확도, 대상 DP강 적용 계수: not found. https://doi.org/10.1179/136217101101538631 ; https://www.researchgate.net/publication/233566470_Empirical_model_of_effects_of_pressure_and_temperature_on_electrical_contact_resistance_of_metals

Rogeon 등(2008), Journal of Materials Processing Technology 195, 117–124: 독립 장치에서 온도/압력, 전극–판재와 판재–판재 접촉, 전극 마모를 연구. 공개 초록 및 방법 일부 확인, 전체 계수표와 기기 불확도는 not found. https://doi.org/10.1016/j.jmatprotec.2007.04.127

Q. Song, W. Zhang, N. Bay(2005), Welding Journal 84, 73s–76s, An Experimental Study of the Electrical Contact Resistance in Resistance Welding: Gleeble에서 연강·스테인리스·알루미늄 접촉의 온도와 압력을 조사. 기관 기록 확인, 이번 조사에서 상세 원자료 및 불확도 not found. https://orbit.dtu.dk/en/publications/an-experimental-study-of-the-electrical-contact-resistance-in-res/

[제안] 계수 확보 순서: (1) 동일 표면 조합의 소전류 압력별 저항 시험에서 모재/리드 저항 제거, (2) 실제 겉보기 접촉 면적 독립 측정, (3) 온도별 접촉저항·항복응력·접촉 열전달 측정, (4) 전극·냉각수 열경계 계측, (5) 여러 통전 시간의 중단 단면으로 면적 성장과 융합 경계 보정. ln(R_c/r_c)=−m ln(F/F_ref) 회귀에는 잔차, 힘 정의, 추정 범위 및 신뢰구간을 저장하고 고압 외삽을 차단한다. 근거: 위 Babu/Rogeon/Song 연구 방법.

### 3.3 운전 창

| 스택 | 출판된 조건 | 제한 및 근거 |
|---|---|---|
| DP600 1.7+1.7 mm, 6 mm 팁 | 50 Hz AC, 6/8/10/12 kA 표기, 2/2.5/3.5/4 kN, 8/11/14/17 cycle=160/220/280/340 ms | Zhao Table 2/4, 실제 표의 조합만 지지. 6 kA 일부 조건 미용융, 12 kA 배출 논의. https://doi.org/10.3390/ma12071108 |
| DP590 무도금 1.50+1.50 mm | 8.5 kA MFDC, 4.5 kN, 0.30 s | Zhou Table 2. 별도 4 kN, 0.40 s에서 약 0.26 s에 배출. 그 별도 시험의 정확한 전류 이력 not found. https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 |
| DP780 1.2 mm+DP600 1.5 mm | 18 cycle, 4 kN, 6~12 kA | Liang Table 5, 네 반복: 6/7/8 kA 무배출, 9 kA ES 배출, 10 kA 혼재, 11/12 kA SS 배출. 이 조합에 국한. https://doi.org/10.2355/isijinternational.ISIJINT-2015-151 |
| 아연도금 DP600 1.50+1.50 mm | 7 kA, 3 kN, 200 ms, hold-back 140 ms, 6 mm 팁 | Ramazani 한 조건; 전체 운전 창이 아님. https://doi.org/10.3390/met5031704 |

R1의 독립 검증된 운전 창: not found. 각 조건의 전체 직사각형이나 서로 다른 재료 범위의 합집합을 인증 범위로 삼지 않는다. 같은 스택, 코팅, 팁, 전원에서 최소 허용 크기 및 배출 경계의 용접성 lobe를 별도 측정하고 내부 검증된 보간 범위만 활성화한다. https://www.iso.org/standard/52317.html ; https://pubs.aws.org/p/2095

### 3.4 실패 및 논쟁

- 배출: Zhao Table 4의 12 kA에서 실측 6.90 mm, FE 7.60 mm(+0.70 mm, 논문 오차 10.14%). 용융금속 배출의 미반영을 이유로 든다. R1은 배출 이후 정상 예측을 중단해야 한다. https://doi.org/10.3390/ma12071108
- 배출과 강도: Liang의 특정 DP 조합은 판재 계면 배출이 피크 하중을 감소시키지 않는 경우와 압흔 증가를 보고했다. 모든 배출이 강도 0 또는 강도 저하라는 법칙은 부적절하며, 반대로 안전하다는 뜻도 아니다. https://doi.org/10.2355/isijinternational.ISIJINT-2015-151
- 동적저항 최대점 및 용융 시작: Wang/Wei는 네 단계 중 제4단계의 최초 용융을 주장하며 기존 제2/3단계 해석과 구별한다. Zhou는 세 단계 설명을 제시한다. 특정 최대점을 모든 강종의 최초 용융 시점으로 강제하지 않는다. https://doi.org/10.1115/1.1370502 ; https://doi.org/10.2355/isijinternational.ISIJINT-2022-100
- 팁 직경: Kim/Eagar의 팁과 너깃 크기 관계는 모델 가정이다. Zhao Table 4에는 팁 6 mm보다 큰 측정 너깃이 있다. d≤d_e를 보편적 상한으로 적용하지 않는다. https://eagar.mit.edu/publications/Eagar069.pdf ; https://doi.org/10.3390/ma12071108
- 표면·마모·고압: 거칠기, 코팅, 전극 마모, 압력과 온도에 따라 접촉저항이 달라져 기존 계수를 전용할 수 없다. https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.1016/j.jmatprotec.2007.04.127
- 인접 용접점 shunting, 가장자리, 판 사이 간극: 독립 축대칭 용접점 근사의 실패 요인. ISO 14373 공개 미리보기 참조. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14373%3Aed-3%3Av1%3Aen
- 최소 직경: Liang은 이두께 DP780/DP600에 5.5√t (t는 두 판재 평균 두께의 mm 수치)를 제안했으며 예시 6.390 mm 및 이론 6.48 mm와 비교했다. Ramazani의 다른 스택은 약 4.5 mm에서 인발을 관찰했다. 하나의 임계직경을 모든 강종의 품질 보증에 쓰지 않는다. https://doi.org/10.2355/isijinternational.ISIJINT-2015-151 ; https://doi.org/10.3390/met5031704
- 3장·이종재·접착제·유동은 별도 모델 필요. 3장 실험 참고 Huda, Nam, Park(2019), Journal of Welding and Joining 37(6), 564–571, https://doi.org/10.5781/JWJ.2019.37.6.5 ; R1의 3장 독립 검증: not found.

## 4. (d) 공개 단면 및 겹침 인장전단 데이터

논문의 측정 요약표, 그래프, 원시 센서 배열, 개별 시편 원자료를 구분한다. 파괴 단면과 인장전단은 동일 조건의 별도 시편일 수 있으며 한 시편에서 두 파괴시험 결과를 동시에 취득했다고 가정하지 않는다. 그림 좌표를 이번에 디지털화하지 않았다.

### D1. Zhao 등(2019), DP600 — 다조건 단면과 인장전단

Dawei Zhao, Yuanxun Wang, Peng Zhang, Dongjie Liang, Materials 12(7), 1108. https://doi.org/10.3390/ma12071108 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6480362/ ; PDF https://pdfs.semanticscholar.org/40c1/e7715a7a946bd77ab085623dc9da2277f215.pdf

DP600 1.7 mm 두 장, 120×40 mm, 겹침 40 mm, 아세톤 세정, 공압 설비와 6 mm 구리합금 절두형 전극, 50 Hz AC, squeeze/hold 각 10 cycle(0.2 s), 인장전단 시험 속도 10 mm/s. 원문 방법은 two-pulse AC를 언급하고 식 (8)은 사인파를 이용하며 전류를 peak로 설명하는 부분이 있다. 실제 RMS/peak 및 펄스 휴지 구간을 확인하지 않고 표의 kA를 일정 DC로 대체하지 말 것. 원시 파형 not found. 출처: 위 PDF §2.

Table 4(PDF 11/16쪽) 실측값과 논문 FE 값의 발췌:

| cycle | kA(표기) | kN | 실측 직경 mm | 논문 FE mm |
|---:|---:|---:|---:|---:|
| 11 | 10 | 2.0 | 4.71 | 5.10 |
| 11 | 10 | 2.5 | 5.69 | 5.80 |
| 11 | 10 | 3.5 | 6.42 | 6.20 |
| 11 | 10 | 4.0 | 6.21 | 6.40 |
| 14 | 6 | 3.5 | — | — |
| 14 | 8 | 3.5 | 4.25 | 4.40 |
| 14 | 10 | 3.5 | 6.88 | 6.94 |
| 14 | 12 | 3.5 | 6.90 | 7.60 |
| 8 | 10 | 3.5 | 6.05 | 5.50 |
| 17 | 10 | 3.5 | 6.57 | 6.80 |

출처: https://pdfs.semanticscholar.org/40c1/e7715a7a946bd77ab085623dc9da2277f215.pdf (Table 4). 마지막 두 행은 시간 변화 조건의 병합 열을 읽은 것이다. 미기록 직경을 0으로 변환하지 않는다. 14 cycle의 6.88 mm와 17 cycle의 6.57 mm는 측정점 간 직경을 무조건 단조 증가하도록 사후 조정하면 안 된다는 예다. 반복 원자료로 원인을 분리하는 것은 not found. 논문의 FE 값은 R1의 예측이 아니다.

| 위치 | 관측 종류 |
|---|---|
| Tables 1–3, §2 | 재료, 공정 조건, 모델 물성 |
| Figs.3–8 | 물성 및 접촉 입력 곡선 |
| Figs.9–10 | 모델 전류 파형 및 접촉압 분포 |
| Figs.11,13 | 계산 과도 온도, 실제 중단 단면이 아님 |
| Figs.14(c),15 | 금속조직 단면 |
| Figs.16–17, Table 5 | 직경–침투–파괴에너지 및 피크하중/변위, Pearson 상관 |
| 현미경/시험기 | Carl Zeiss Axiovert 200 및 전자식 만능시험기 |

Table 5의 직경–피크하중 Pearson 계수 0.90은 해당 논문의 상관이며 외부예측 정확도가 아니다. 원시 하중–변위 배열, 반복별 직경, 현미경 교정 불확도, 로드셀 및 전류/힘 교정 정확도: not found. 위 표 근거 https://doi.org/10.3390/ma12071108

### D2. Zhou 등(2022), DP590 — 동적 신호 및 최종 단면

Kang Zhou, Gang Wang, Wenxiao Yu, Huan Li, Mikhail Ivanov, ISIJ International 62(9), 1896–1907. https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 ; 전체 원문 https://www.jstage.jst.go.jp/article/isijinternational/62/9/62_ISIJINT-2022-100/_html/-char/ja

| 항목 | 실험 및 위치 |
|---|---|
| 강판/전극 | 무도금 DP590 1.50+1.50 mm, 200×25 mm. CuCrZr 팁 6 mm, 원뿔각 120°, 몸통 13 mm, 높이 32 mm, 물 유로 6 mm (§2.1,3.1) |
| 표면 | 미세 연마지 및 98% 알코올 (§3.2) |
| 용접 조건 | 8.5 kA, 4500 N, 0.30 s, MFDC 제어 1000 Hz (Table 2) |
| 전류계 | MEATROL Rogowski, 논문 명시 정확도 0.5% |
| 전극 변위 | MILONT G25-5 LVDT, 범위 5 mm, 분해능 6 µm |
| 취득 | NI PCI-6251M, 16 bit, 4 kHz(0.25 ms 간격), LabVIEW 2018 |
| 동적 신호 | Fig.6 장치, Fig.7 전류, Fig.8 저항, Fig.13 배출 사례 |
| 단면 | Fig.15, Table 3: 실측 직경 5.70 mm, 침투 2.00 mm; FE 5.78 mm 및 2.12 mm |
| 미확인 | 전압/힘 정확도, 실제 수온·유량, 단면 교정 불확도, 원시 시계열, 반복 표, 인장전단: not found |

위 표 원문 §2.1, §3.1~3.4 및 해당 표/그림: https://www.jstage.jst.go.jp/article/isijinternational/62/9/62_ISIJINT-2022-100/_html/-char/ja

전류 정확도 0.5%를 전체 확장 불확도로 해석하지 않고 LVDT 분해능과 정확도를 구분한다. 보고된 FE 차이는 직경 +0.08 mm(1.40%), 침투 +0.12 mm(6%). 이는 문헌 비교값이지 R1의 검증 결과가 아니다.

### D3. Ramazani 등(2015), 아연도금 DP600 — 단면 및 인장전단

Ali Ramazani, Krishnendu Mukherjee, Aydemir Abdurakhmanov, Mahmoud Abbasi, Ulrich Prahl, Metals 5(3), 1704–1716. https://doi.org/10.3390/met5031704 ; PDF https://publications.rwth-aachen.de/record/540951/files/met5031704.pdf?subformat=pdfa

아연도금 DP600 1.5 mm 두 장, 83×45 mm, MFDC 로봇, G16 수냉 전극 6 mm. Table 2(1707쪽) 3 kN, 7 kA, 200 ms, hold-back 140 ms. Type K 열전대의 중심 거리 2.9/3.5/4.3 mm(Fig.2). 인장전단과 교차인장 각각 3회, 상온, 속도 5 mm/min. Fig.3 시편, Fig.4 단면, Fig.10 파괴 시편, Fig.12(1713쪽) 하중–변위.

| 관측량 | 원문 실측 보고 |
|---|---:|
| 용융 너깃 직경 | 약 4.5 mm |
| 인장전단 평균 파괴하중 | 7.9 kN |
| 인장전단 평균 변위 | 2.5 mm |
| 교차인장 평균 파괴하중 | 6.8 kN |
| 교차인장 평균 변위 | 11.5 mm |

위 표 및 조건 출처: https://publications.rwth-aachen.de/record/540951/files/met5031704.pdf?subformat=pdfa (§2.2~2.4, §3.1~3.2). 기기 종류는 광학/전자현미경, 서보 유압 시험기, Type K 열전대. 기기별 정확도, 센서 교정, 개별 3회 원수치, 표준편차: not found. D3은 아연도금 프로파일의 한 점 검증 후보이며 무도금 계수 전용 근거는 아니다.

### D4. Liang 등(2015), 이두께 DP780/DP600 및 배출

Jingwei Liang, Hongqiang Zhang, Xiaoming Qiu, Yanan Shi, ISIJ International 55(9), 2002–2007. https://doi.org/10.2355/isijinternational.ISIJINT-2015-151 ; 전체 원문 https://www.jstage.jst.go.jp/article/isijinternational/55/9/55_ISIJINT-2015-151/_html/-char/en

DP780 1.2 mm+DP600 1.5 mm, 110×30 mm 시편, 겹침 30 mm, 200 kVA 단상 공압 설비, Cu–Cr class II 팁 6 mm. 4% nital 에칭과 ZEISS 광학현미경, 인장전단 MIS8/0.22M, 상온 크로스헤드 속도 0.017 mm/s. Fig.2 단면 조건 8 kA, 18 cycle, 4 kN. Fig.7 직경–파괴모드, Fig.9 단면, Fig.10 피크하중, Fig.11 직경·배출 질량, Fig.12 압흔율, Table 5 네 번 반복의 배출 분류. 8 kA, 18 cycle에서 3.5 kN 조건의 3/4 ES 배출과 4~6 kN 무배출 표기는 그 시험에만 해당한다. 전원 주파수 및 전체 파형, 현미경·로드셀 정확도, 원시 반복 하중: not found. 출처 위 원문 §§2–3.

### D5. Domínguez 등(2025), 공개 CSV 후보

Domínguez 등(2025), Data in Brief 59, 111373, Resistance spot welding insights: A dataset integrating process parameters, infrared, and surface imaging. https://doi.org/10.1016/j.dib.2025.111373 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11893339/

Mendeley Data v3, 2025-01-20, CC BY 4.0 표시, https://doi.org/10.17632/rwh8kjzdch.3 ; https://data.mendeley.com/datasets/rwh8kjzdch/3. 495개 ID, 표면 이미지 990개, IR 이미지 495개, 압력·시간·전극 각도·힘·전류·두께·재료·pull test force·nugget diameter 및 품질 분류. 논문 Tables 1–2와 저장소 페이지에서 확인. CSV의 개별 행을 다운로드하여 검증하지 않았다. 정확한 파일명, 전체 전류 파형, 단면 직경인지 버튼 직경인지, ISO 14273 인장전단 해당 여부, 계측 불확도: not found. 확인 전 D1/D2 단면 및 인장전단 자료와 병합하지 않는다.

### 4.1 자료 등급 비교

| 자료 | 단면 | 동적 신호 | 인장전단 | 원자료·불확도 |
|---|---|---|---|---|
| D1 | 수치표와 사진 | 모델 파형 | 그림 | not found |
| D2 | 수치표와 사진 | 실제 및 FE 그래프 | not found | 전류 정확도와 변위 분해능만 확인 |
| D3 | 사진과 대략 직경 | 열전대 이력 | 평균 및 곡선 | 각 3회; 개별값 not found |
| D4 | 사진과 그래프 | 일부 설정 | 그래프 | 배출 네 반복 표; 기기 불확도 not found |
| D5 | 직경 열, 정의 미확인 | 요약 입력 | pull test 열, 정의 미확인 | 파일 자체 미열람 |

근거: https://doi.org/10.3390/ma12071108 ; https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 ; https://doi.org/10.3390/met5031704 ; https://doi.org/10.2355/isijinternational.ISIJINT-2015-151 ; https://data.mendeley.com/datasets/rwh8kjzdch/3

## 5. (e) 독립 검증 계약

[제안] 데이터 버전/hash, 보정/검증 분할, 코드 및 계수 버전, 파형 처리법, 관측량, 오차 단위, 표본 수, 적용 범위, 사전 허용차, 수치오차 예산을 먼저 고정한다. 검증 결과를 볼 수 없는 담당자가 예측을 봉인하도록 한다. 이번 보고서 작성자는 문헌의 목표값을 이미 보았으므로 아래 H1/H2는 별도의 실행팀에서 분리 가능한 재현 후보이고, 실제 블라인드 검증을 완료한 것은 아니다. 불확도 측정의 권위 있는 근거: JCGM 100:2008(GUM) https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; NIST https://www.itl.nist.gov/div898/handbook/mpc/section5/mpc52.htm

### H1. 동일 스택의 조건 홀드아웃 D1

보정: D1의 11 cycle 힘 변화 행, 14 cycle 전류 변화 행 중 정상 용융/비배출 확인 행. 8 및 17 cycle의 시간 변화 두 행은 통째로 홀드아웃한다. 동일 시험의 반복본을 양쪽에 나누지 않는다.

입력: DP600 1.7+1.7 mm, 전극 6 mm, 50 Hz AC, squeeze/hold 각 0.2 s, 10 kA 표기, 3.5 kN, 0.16/0.34 s 통전. Table 4, 식 (8), Fig.9의 peak/RMS 및 펄스 정의를 확인한다. 원시 전류 파형·휴지 구간 not found이므로 그 상태에서는 명목 사인파 재현 비교에 한정한다. 목표는 최종 중심 단면 직경 mm. 기준값은 §4 D1의 공개 표에 있으므로 실행팀이 피팅 및 허용차 변경에 쓰지 않아야 한다. 출처 https://doi.org/10.3390/ma12071108

### H2. 외부 연구 DP590 D2

DP590 물성·접촉·냉각은 별도의 비검증 실험으로 확보하고 D2 결과로 피팅하지 않는다. 목표 치수로 보정하면 H2는 검증이 아닌 보정으로 재분류한다.

| 입력 또는 출력 | 계약 |
|---|---|
| 스택 | 무도금 DP590 1.50+1.50 mm, 200×25 mm |
| 전극 | CuCrZr 면 6 mm, 각 120°, 몸통 13 mm, 높이 32 mm, 물 유로 6 mm |
| 초기 온도 | FE 설정 25 °C; 실측값 not found |
| 압착 | 용접 시작 전에 4500 N에 도달했다고 가정. 실제 squeeze 이력/시간 not found |
| 통전 | t=0~0.300 s, 명목 MFDC I(t)=8500 A, F(t)=4500 N. 가능하면 Fig.7의 실제 계측 이력 확보 |
| 유지 | I=0, 실제 F(t) 및 hold 길이 not found. 이 경우 최종 융합 이력 비교만 수행, 냉각 이력 판정 보류 |
| 냉각 | FE 경계계수는 §3에 기록. 실제 물 유량/수온/접촉 열전달은 not found |
| 1차 관측 | 최종 중심 단면 직경 [mm] |
| 2차 | 총 침투 [mm], 동적저항 [µΩ], 변위 [µm]는 기계모델이 있는 경우 |

입력 및 결과 위치: Zhou Table 1–3, Figs.6–8,15, https://www.jstage.jst.go.jp/article/isijinternational/62/9/62_ISIJINT-2022-100/_html/-char/ja . 실제 경계 전체와 불확도가 부족하므로 엄밀한 모델 수락은 보류한다.

### H3. 신규 블라인드 계측

[제안] 실제 차체 스택에 대해 ISO 18278-2/AWS D8.9M으로 용접성 lobe를 별도 평가하고 그 안에서 시험 설계를 독립 담당자가 선택한다. D2의 무도금 DP590 스택을 출발점으로 한 신규 예시(이 시퀀스의 품질·안전이 출판으로 입증된 것은 아니며 현장 승인 필요):

| 시각 s | 명목 I [A] | 명목 F [N] | 의미 |
|---|---:|---:|---|
| −0.200~0 | 0 | 4500으로 상승·정착 | squeeze |
| 0~0.100 | 7500 | 4500 | 펄스 1 |
| 0.100~0.130 | 0 | 4500 | 휴지 |
| 0.130~0.300 | 8500 | 4500 | 펄스 2 |
| 0.300~0.450 | 0 | 4500 | hold |
| 0.450 이후 | 0 | 해제 | 완료 |

위 숫자는 설계 예시이며 실제 D2가 시험한 조건은 8.5 kA, 4.5 kN, 0.30 s이다. 근거: https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 ; https://www.iso.org/standard/52317.html ; https://pubs.aws.org/p/2095

실제 I,U,F,냉각수 이력 및 전극 상태를 입력으로 사용. 여러 독립 시편에 t=0.10,0.13,0.20,0.30 s 등 사전에 선택한 시점에서 통전을 중단하고 동일한 hold와 냉각을 수행한다. 중단 시점의 액상과 이후 응고 경계의 시간 차를 기록한다. 최종 인장전단은 별도 시편으로 시행한다. 파일럿에서 독립 반복 산포를 구한 뒤 필요한 반복 수를 사전에 정한다. 예측 봉인 뒤 단면, 하중, 배출 및 기기 불확도를 개봉한다. H3 실험 데이터 및 실행 결과: not found/미취득.

### 5.4 오차 정의 및 수락 허용차

각 유효한 독립 시편 쌍 i에서 e_i=ŷ_i−y_i, MAE=Σ|e_i|/n, RMSE=√(Σe_i²/n), bias=Σe_i/n. n은 비교 가능한 쌍의 수이며 신호 시계열 표본 수와 혼동하지 않는다. 직경·침투는 mm, 하중 kN, 저항 µΩ, 용융 시작 시간 ms. 상대오차=100e_i/y_i [%], 0 또는 미기록에는 정의하지 않는다. 배출 분류는 TP/(TP+FN) 및 TN/(TN+FP)를 별도 집계하고 제외된 시편과 분모를 기록한다. 반복 시편 평균의 A형 표준불확도는 s/√n_rep, s는 표본 표준편차, n_rep은 독립 반복수. 개별 시편 예측이면 공정 산포 자체도 고려한다.

독립 성분의 예:

$$
u_{\rm exp}^2=u_{\rm cal}^2+u_{\rm section}^2+u_{\rm repeat}^2+u_{\rm digitize}^2,
\quad u_{\rm val}^2=u_{\rm exp}^2+u_{\rm input}^2+u_{\rm num}^2,\quad U=k_{\rm cov}u_{\rm val}.
$$

각 u는 관측량 단위의 표준불확도. cal: 기기 교정, section: 절단 위치/경계 판독, repeat: 반복, digitize: 그래프 추출, input: 입력 전파, num: 시간/공간 이산화. 상관이 있으면 공분산 포함. k_cov는 명시한 포함인자. 근거 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.itl.nist.gov/div898/handbook/mpc/section5/mpc52.htm

허용차는 결과를 보기 전에 **사용 목적과 의사결정 여유**에서 정한다. 예컨대 최소 품질 직경과 정상 레시피 사이의 여유, 구별해야 하는 직경·하중 차이에서 측정·입력·모델·수치 오차의 예산을 할당한다. 공인 모델 허용차는 not found. 제품 합격 기준을 모델 정확도 허용차로 바꾸지 않는다. 연구용 예시 δ_d=0.5 mm, δ_h=0.3 mm, δ_P=1 kN은 외부 표준값도 본 보고서에서 이미 검증된 값도 아니다. 실제 사전 등록에서 의사결정에 충분한지 독립 승인하고, 개봉 뒤 수정하지 않는다.

보수적 사전 판정 예(본 보고서 제안):
- PASS: 모든 중요 조건에서 |e_i|+U_i≤δ, 적용 범위와 불확도 예산 충족.
- FAIL: 하나 이상의 중요 조건에서 |e_i|−U_i>δ.
- INCONCLUSIVE: 그 사이 또는 측정·입력 이력·불확도 누락.
- OUT_OF_DOMAIN: 스택/코팅/마모/배출/우회 등 범위 이탈. 오차가 우연히 작아도 PASS 아님.

GUM은 이 제품별 합격 규칙이나 허용차를 정한 출처가 아니다. R1을 실행한 독립 오차, RMSE, 수락 완료: not found.

## 6. 공통 물리 엔진 구현 권고

[제안] 공장 사건 시계와 별도로 용접 물리 시간 적분. AC 주기, 파형 이벤트, 접촉 및 열망 시간상수에 따라 내부 dt를 선택한다. 상수 양의 열용량의 명시 열망에 대한 보수적 안정 조건 Δt Σ_v G_uv/C_u≤1, C_u=V_u dH_v/dT [J/K]. 비선형 물성/상변화는 반복 또는 적응 적분 사용. 0.25 ms 또는 1 ms는 초기 구현 시험 후보일 뿐 정해진 표준이 아니다. D2의 4 kHz 취득은 0.25 ms 간격이라는 계산이며 시뮬레이터 dt를 자동 결정하지 않는다. https://doi.org/10.2355/isijinternational.ISIJINT-2022-100

반경 및 두께 셀을 늘리고 dt를 절반으로 하여 결과 직경/침투의 수렴을 mm로 확인한다. 예시 수치 오차 예산은 사전 허용차의 10% 이하(제안). 정밀도가 입증되지 않으면 정확도 판정을 보류한다.

저장할 상태: 노드별 엔탈피·온도, 계면별 접촉 면적/표면 상태/융합 이력, phase, 시간·전류 파형 위치, 누적 에너지, 배출·범위 이탈, 모델 및 물성 버전. 처리 순서는 입력 범위 확인 → squeeze → 접촉 업데이트 → 전기망 풀이 → 열망 갱신 → 융합 이력 및 결함 판정 → hold 및 냉각 → joint와 원장 출력.

매 스텝 열수지 잔차 ε_E=Σ_u(E_u^(k+1)−E_u^k)−Δt(P_in−P_boundary,out) [J]. P는 W, 열망의 선택한 경계와 일치시킨다. 내부 전도는 상쇄, 모든 저항 발열 배분의 합은 원래 발열과 같아야 한다. 동일 입력 및 상태 복원으로 계산이 재현되도록 버전, 물리 시간, 단위, 정밀도 및 업데이트 순서를 고정한다. 물리 근거: https://eagar.mit.edu/publications/Eagar069.pdf ; https://doi.org/10.3390/ma12071108

| 입력 결측·이상 | 제안 대응 |
|---|---|
| 계면 저항을 분리할 수 없고 실측 R_dyn만 있음 | 파형 재현 모드. 반사실 설정 예측의 정확도는 미검증 |
| 소재 물성 미확인 | unsupported, 다른 강종 자동 대체 금지 |
| 접촉 성장 계수 없음 | 고정 접촉면/lookup degraded mode, 정확도 제한 표시 |
| 마모/가압 이상 | 독립 보정 프로파일 없으면 out-of-domain |
| 배출·공극·전류 우회 | 정상 성장 모델의 합격 출력 차단 |
| 기계적 파괴계수 없음 | 하중 미지원, 직경/열 출력만 반환 |
| 계측 불확도 없음 | 문헌 비교 가능, 수락 INCONCLUSIVE |

근거: https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.1016/j.jmatprotec.2007.04.127 ; https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 ; https://doi.org/10.2355/isijinternational.ISIJINT-2015-151 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

## 7. 조사 한계 및 결론

ISO/AWS 공식 카탈로그, MIT 원문 PDF, ORNL 및 DTU 기관 기록, J-STAGE 전체 HTML, 공개 출판논문 PDF 및 Mendeley 저장소를 검색·열람했다. 일부 출판사 직접 열람은 제한되어 대체 공개본을 확인했다. MIT Fig.1은 PDF 이미지로도 확인했다. Zhao 및 RWTH PDF의 일부 페이지 이미지 렌더링은 실패하여 추출 텍스트와 표·그림 설명을 사용했다. 그래프 수치를 디지털화하지 않았고 CSV 행을 다운로드하여 검증하지 않았다. 유료 표준 전문, 실제 대상 장비 교정자료, 전체 접촉 성장 계수의 독립 실측, 실제 squeeze/hold/AC 파형 전부, 반복 단면·강도 원자료와 불확도, 신규 블라인드 결과는 확보하지 못했다. R1을 실제 구현·실행하거나 저장소 코드를 수정하지 않았다. 누락은 해당 절에 not found로 표기했다.

결론: **물리 모델 구조는 조건부 채택, 계수 및 독립 정확도 미확정, 생산 품질 보증 모델로의 승격은 보류.** 문헌의 FE 정확도를 새 축약 모델의 정확도로 인용하지 않는다. 다음 단계는 독립 접촉저항 및 열경계 계측, D1/D2 제한 비교, 신규 H3 블라인드 단면·강도 시험이다.

## 8. 권고–근거 URL 최종 매핑

| ID | 권고 | 근거 URL(전체) |
|---|---|---|
| M101-R01 | 판재·전극·전류·전압·힘·시간의 계측 경계 및 SI 단위 | https://www.iso.org/standard/39997.html ; https://www.iso.org/standard/44795.html ; https://www.iso.org/standard/52317.html |
| M101-R02 | 전류 제어 I²R, 탭 에너지 UI 적분, 설비 전체 전력과 구분 | https://eagar.mit.edu/publications/Eagar069.pdf ; https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 |
| M101-R03 | 벌크·ES·SS 저항, 겉보기 면적·실접촉·너깃 구분 | https://doi.org/10.1115/1.1370502 ; https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.1016/j.jmatprotec.2007.04.127 |
| M101-R04 | 접촉저항·면적 성장·열경계 계수 독립 계측 | https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.1016/j.jmatprotec.2007.04.127 ; https://orbit.dtu.dk/en/publications/an-experimental-study-of-the-electrical-contact-resistance-in-res/ |
| M101-R05 | R1 환형 전기–엔탈피 열망 및 융합 이력 | https://doi.org/10.3390/ma12071108 ; https://eagar.mit.edu/publications/Eagar069.pdf |
| M101-R06 | R0 제한적 집중정수 열수지, 기하 가정 명시 | https://eagar.mit.edu/publications/Eagar069.pdf |
| M101-R07 | 스택별 용접성 lobe 및 배출·마모·shunting 차단 | https://www.iso.org/standard/52317.html ; https://pubs.aws.org/p/2095 ; https://doi.org/10.2355/isijinternational.ISIJINT-2015-151 ; https://www.iso.org/standard/83934.html |
| M101-R08 | DP600 조건별 내부 holdout | https://doi.org/10.3390/ma12071108 ; https://pdfs.semanticscholar.org/40c1/e7715a7a946bd77ab085623dc9da2277f215.pdf |
| M101-R09 | DP590 MFDC 외부 단면 및 동적신호 비교 | https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 ; https://www.jstage.jst.go.jp/article/isijinternational/62/9/62_ISIJINT-2022-100/_html/-char/ja |
| M101-R10 | 아연도금·이두께 DP강 별도 프로파일 | https://doi.org/10.3390/met5031704 ; https://doi.org/10.2355/isijinternational.ISIJINT-2015-151 |
| M101-R11 | 공개 495건 CSV의 시험 정의 및 원자료 확인 후 외부 비교 | https://doi.org/10.1016/j.dib.2025.111373 ; https://data.mendeley.com/datasets/rwh8kjzdch/3 |
| M101-R12 | 단면 직경·침투·하중·파괴모드의 분리 | https://www.iso.org/standard/81124.html ; https://www.iso.org/standard/61273.html ; https://www.iso.org/standard/82253.html ; https://doi.org/10.3390/ma12071108 |
| M101-R13 | 허용차·측정/입력/수치 불확도·분할 사전 등록 및 신규 블라인드 시험 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.itl.nist.gov/div898/handbook/mpc/section5/mpc52.htm ; https://www.iso.org/standard/52317.html |
| M101-R14 | 제품 품질 합격과 물리 모델 검증을 별개로 관리 | https://pubs.aws.org/p/2067/d81m2021-specification-for-automotive-weld-quality-resistance-spot-welding-of-steel ; https://www.iso.org/standard/83934.html |
