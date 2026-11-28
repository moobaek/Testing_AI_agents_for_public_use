---
id: X040-webgpt
question_id: X040
domain: common-engine
source: webgpt
title: 물성치 외삽과 상변화 경계
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #17 — 물성치 표가 적용 범위를 벗어났는데도 그럴듯한 온도와 압력 결과를 내는 문제를 막기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X040 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X040 연구 보고서 — 공통 물리 엔진의 유체 물성 조회 유효성 계약: 상경계, 임계점, 외삽과 열역학 일관성

조사일: 2026-11-28. 일반 채팅의 웹 검색으로 공식 릴리스, 원논문, 공개 코드 및 API 문서를 조사하고, 별도의 로컬 수치 실험을 수행하였다. Deep Research 미사용.

## 0. 요약 및 판정

**권고 결론: 물성 조회의 성공 조건은 “숫자가 반환되었다”가 아니라 “그 숫자가 식별된 물질·조성·안정한 상·상태·물성별 유효 범위·불확실성·참조 기준을 만족한다”여야 한다.** 어느 한 조건이라도 입증되지 않으면 기본 동작은 거부이다. 상경계를 넘어가야 한다면 동일 단상 상관식의 연장이 아니라 평형 flash 또는 명시적 비평형 다상 모델로 교체한다. 이 설계는 IAPWS-95의 유효 범위 및 임계점 주의사항, CoolProp의 포화점/강제 상/미분 제약, REFPROP의 단상 함수 경고에 근거한다. https://mail.iapws.org/relguide/IAPWS95-2018.pdf (§§4–7); https://coolprop.org/coolprop/HighLevelAPI.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html

### 0.1 프로젝트 적용 범위와 조사상 가정

프로젝트 내부 설명(사용자 제공 및 공통 물리 엔진 brief, 2026-11-28, 11-23 감사 기준): 구조화 입력 또는 CAD/STEP → 영역/면 역할 → 모델 선택 → 결합 → 제약 충족 설정값 탐색 → 저장/복원. 검증된 범위는 진공 배기, 고체 열처리, 다공질 건조, 고정 총유량 순환 가열/건조, 입구 습도, 표면 반응/흡착 및 일정 단면 막힌 채널. 외부 데이터 비교는 온도 제어 키트 1,202점과 석고 흡착표 37점이고, 자체 성숙도 65/100, 불확실성·실측 피드백 4/10, 승인된 독립 실험 정확도 없음이다. 이는 프로젝트 진술이며 외부 출판 사실이 아니다. 공개 URL: not found.

우선 유체는 물/수증기, 질소, 표준 건조 공기, 습공기, CO₂ 및 물-글리콜계 냉각액으로 제한하여 조사했다. 특정 실제 장비의 유체 목록·공정 허용 오차·공급 조성은 not found. 범용 CFD, 고체상 반응, 플라스마, 전해질, 해리·화학반응까지 이 보고서의 단순 유체 EOS를 적용한다는 뜻이 아니다. 가정은 국소 열역학 평형, SI 질량 기준의 물성 인터페이스, 절대압력, 안정한 유체 상태가 기본이다. 예외는 별도 등록한다.

### 0.2 근거의 구분

| 구분 | 판단 |
|---|---|
| 확립 | 안정 단상의 열역학 항등식, 순수 유체 포화점에서 T,p만으로 증기분율을 결정할 수 없음, 혼합물 평형의 성분별 화학 퍼텐셜 일치, 공식 EOS 적용 범위. 근거: https://mail.iapws.org/relguide/IAPWS95-2018.pdf ; https://doi.org/10.1016/0378-3812(82)85001-2 |
| 공통 구현 방식 | Helmholtz EOS, flash, 표/보간, 비압축 근사, 열역학 EOS와 수송계수 모델을 분리. 근거: Bell et al. (2014), https://doi.org/10.1021/ie4033999 ; Huber et al. (2022), https://doi.org/10.1021/acs.iecr.2c01427 |
| 조건부/불확실 | 외삽이 합리적일 수 있다는 원저자 설명과 해당 상태에서 정확도 보증은 다르다. 임계 부근 고차 미분, 준안정 유체, 데이터 없는 혼합물 상호작용 계수는 별도 검증 필요. https://mail.iapws.org/relguide/IAPWS95-2018.pdf §§5–6 ; https://coolprop.org/fluid_properties/Mixtures.html |
| 프로젝트 설계 권고 | 기본 fail-closed, 사전 등록된 포화/임계 guard, 단계적 허용 범위, 오차 장부 및 결정 코드. 이것은 문헌의 직접 규정이 아니라 위 물리 및 구현 근거에서 도출한 설계 선택이다. |
| 이번 수치 증거 | 물 IAPWS-95 + IF97 포화식으로 총 86개 T,p 점을 계산/판정. 47 허용, 39 거부; 독립 계측 정확도나 실제 CoolProp/FMUs의 검증으로 인정하지 않는다. 아래 §6 참조. |

## 1. 계산 전에 알아야 할 것: 물성 계약(Material/Property Contract)

### 1.1 정체성, 상태, 기준 및 모델 정보

CAD가 구별하는 것은 영역과 경계이지, 해당 유체가 순수 물인지 습공기인지 또는 농도가 다른 냉각수인지까지 자동으로 확정하는 것은 아니다(프로젝트 설계 판단). 다음 자료를 물성 공급자 및 공정 프로필이 함께 제출하도록 한다.

| 필드 | 필수 정보 / 단위 / 거부 이유 |
|---|---|
| fluid_id | 표준명, CAS 또는 내부 불변 ID, 화학종, 순수/의사순수/혼합물/용액/습공기, 상별 조성 의미. 예: H₂O CAS 7732-18-5, N₂ 7727-37-9, CO₂ 124-38-9. https://coolprop.org/fluid_properties/fluids/Water.html ; https://coolprop.org/fluid_properties/fluids/Nitrogen.html ; https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html |
| composition | 성분 ID 및 분율 벡터, mass/mole/volume/dry-air basis, 불순물·수분·농도·불확실성. 혼합물 BIP 출처와 적용 범위. https://coolprop.org/fluid_properties/Mixtures.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html |
| state_input | 독립 상태쌍(T,p), (T,ρ), (p,h), (p,s), (p,Q) 등 + 조성; 절대 K, Pa, kg/m³, J/kg, J/(kg K); 입력 상호종속이면 거부. 유량·총질량·체적은 별도의 상태 변수/경계. https://coolprop.org/coolprop/HighLevelAPI.html |
| phase_mode | equilibrium-auto, declared-single-liquid, declared-single-gas, equilibrium-two-phase, explicitly-metastable, solid/reacting/unknown. 미리 아는 것은 허용 상과 가정이며 실제 상은 계산된 상태에 따라 판정한다. https://coolprop.org/coolprop/HighLevelAPI.html ; https://doi.org/10.1016/0378-3812(82)85001-2 |
| references | h,u,s 기준과 기체상수/몰질량, 압력 기준, 물성 단위, 온도 척도. 혼합물의 각 성분 기준 및 생성 엔탈피 사용 여부. https://coolprop.org/coolprop/HighLevelAPI.html#reference-states ; https://mail.iapws.org/relguide/IAPWS95-2018.pdf §3 |
| property_id | rho, h, u, s, cp, cv, mu, k, w, surface tension 등. 상별/전체/경로 미분 여부 및 필요한 미분 차수. https://coolprop.org/coolprop/LowLevelAPI.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html |
| provider/model | 예: CoolProp HEOS + 유체 EOS 인용, IF97, REFPROP 10.0, TTSE, 비압축 근사. 버전·커밋·계수 파일 해시·수송식 ID·설정·출처 URL. https://coolprop.org/contents.html ; https://www.nist.gov/srd/refprop |
| domain | T,p,ρ,조성, 상, 녹는선·승화선·포화/기액상 포락선, 임계점·화학적 안정성, 물성별 유효 조건, 포락선 데이터 및 기준 불확실성. 단순 직사각형 min/max는 충분하지 않다. https://mail.iapws.org/relguide/IAPWS95-2018.pdf §5 ; https://coolprop.org/fluid_properties/Mixtures.html |
| accuracy | 물성별 출판 불확실성/적용 구간/coverage factor 또는 not found; 모델 차이, 보간 및 솔버 잔차, 입력 계측 불확실성, 사용 목적별 허용 오차. https://mail.iapws.org/relguide/IAPWS95-2018.pdf §6 ; https://doi.org/10.1021/acs.iecr.2c01427 |
| provenance | 원논문/공식 릴리스/라이선스 URL, 검증 데이터, backend 오류/경고, 실제 평가 상 및 상태, 단위 변환 기록, policy version. https://coolprop.org/citation.html ; https://www.nist.gov/srd/refprop |

조성 변환: 질량분율 w_i와 몰분율 z_i에 대하여, 성분 몰질량 M_i [kg/mol],

$$
z_i=\frac{w_i/M_i}{\sum_j w_j/M_j},\qquad
w_i=\frac{z_iM_i}{\sum_j z_jM_j},\qquad \sum_i w_i=\sum_i z_i=1.
$$

이는 질량/몰수 정의에서 유도된다. 분율은 무차원이다. 단위가 다른 분율의 무단 혼용이나 알 수 없는 조성의 자동 정규화는 거부한다. 미소 합 오차만 계약에 정한 반올림 규칙에 따라 정규화하고 기록한다. REFPROP의 조성 기준 플래그는 물성의 질량/몰 단위 플래그와 별도로 설정된다. https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html

### 1.2 참조 기준의 함정

엔탈피 및 엔트로피는 기준에 따른다. CoolProp의 초기화 옵션은 IIR(0°C 포화액에서 h=200 kJ/kg, s=1 kJ/(kg K)), ASHRAE(-40°C 포화액에서 둘 다 0), NBP(1 atm 포화액에서 둘 다 0), DEF(유체 기본값)이다. 해당 기준이 유체에 대해 정의 가능한지 먼저 확인하고 런 도중 전역 기준을 변경하지 않는다. https://coolprop.org/coolprop/HighLevelAPI.html#reference-states ; https://coolprop.org/coolprop/LowLevelAPI.html

IAPWS-95 R6-95(2018), §3은 삼중점 273.16 K 포화액 u=s=0의 관례를 사용하며 h는 pv 항 때문에 0.611782 J/kg이다. https://mail.iapws.org/relguide/IAPWS95-2018.pdf

같은 조성·기준의 단순 열교환에서는 h 차이가 중요하지만, 서로 다른 참조 기준의 유동을 그대로 결합하거나 질량이 바뀌는 반응에 물리적 생성 엔탈피를 생략하면 기준 불일치가 에너지 원천처럼 나타날 수 있다. 아래처럼 한 기준으로 환산할 경우에만 결합을 허용한다.

$$
h_B=h_A+\Delta h_{\rm ref},\quad
s_B=s_A+\Delta s_{\rm ref}.
$$

상태·조성에 따라 기준 오프셋을 관리하고, 반응에서는 종별 열화학 기준을 따로 선언한다. 반응용 물성표와 생성 엔탈피는 NIST Chemistry WebBook의 별도 데이터 범주이다. https://webbook.nist.gov/chemistry/ ; https://coolprop.org/coolprop/HighLevelAPI.html#reference-states

### 1.3 유효 범위는 교집합이다

권고 수학 표현:

$$
\mathcal D_{\rm allow}(Y)=
\mathcal D_{\rm phase}\cap\mathcal D_{\rm EOS}\cap
\mathcal D_Y\cap\mathcal D_{\rm composition}\cap
\mathcal D_{\rm algorithm}\cap\mathcal D_{\rm process}
\cap\mathcal D_{\rm uncertainty}.
$$

Y는 요청 물성 또는 미분값. 예를 들어 물의 EOS 유효 상한이 온도 1273 K라 해도 점도/열전도 공식이 다른 상한을 가지면 그것을 따라야 한다. 실제 EOS 1273 K, 1000 MPa와 수송 물성의 최대 1173 K, 1000 MPa는 별개이며 모든 T,p 조합에서 동시 보증되는 직사각형을 뜻하지 않는다. https://iapws.org/technical-guidance/release/IAPWS-95 ; https://www.nist.gov/publications/new-international-formulation-viscosity-h2o ; https://www.nist.gov/publications/new-international-formulation-thermal-conductivity-h2o

사전 검사(입력), flash 후 검사(복원된 실제 T,p,ρ,상,조성), 시간 적분 중 검사(스텝 및 경계 이벤트)를 각각 한다. 입력쌍이 p,h일 때는 계산 전 T가 없어도 모델 ID/가정/허용 범위를 먼저 확정하고, flash 결과를 재검사한다. 이것은 엔진 정책이다.

## 2. 물리 기반: 상태방정식, 평형, 품질과 일관성

### 2.1 단상 Helmholtz 에너지 EOS

Bell, Wronski, Quoilin, Lemort (2014), Industrial & Engineering Chemistry Research 53(6), 2498–2508은 공개 물성 라이브러리 CoolProp과 고정밀 다항 Helmholtz 형태를 설명한다. https://doi.org/10.1021/ie4033999 ; https://pubmed.ncbi.nlm.nih.gov/24623957/

Wagner & Pruß (2002), Journal of Physical and Chemical Reference Data 31, 387–535 및 IAPWS R6-95(2018), Eq. (4)–(6), Tables 1–5의 질량 기준 관계를 사용한다. https://iapws.org/technical-guidance/newform ; https://doi.org/10.1063/1.1461829 ; https://mail.iapws.org/relguide/IAPWS95-2018.pdf

$$
a=RT\alpha(\delta,\tau),\qquad
\alpha=\alpha^0+\alpha^r,\quad
\delta=\rho/\rho_c,\quad \tau=T_c/T.
$$

a [J/kg]은 비 Helmholtz 에너지, R [J/(kg K)]은 유체별 비기체상수, T [K], ρ [kg/m³], 아래 첨자 c는 임계점, α는 무차원. 일반 혼합 모델은 조성별 reducing functions를 사용할 수 있어 순수 유체의 Tc,ρc를 그대로 적용하지 않는다. https://coolprop.org/fluid_properties/Mixtures.html

아래 첨자는 해당 변수 편미분이다.

$$
p=\rho RT(1+\delta\alpha^r_\delta),\qquad
u=RT\tau\alpha_\tau,
$$

$$
s=R(\tau\alpha_\tau-\alpha),\qquad
h=RT(1+\tau\alpha_\tau+\delta\alpha^r_\delta).
$$

$$
A=1+2\delta\alpha^r_\delta+\delta^2\alpha^r_{\delta\delta},\qquad
B=1+\delta\alpha^r_\delta-\delta\tau\alpha^r_{\delta\tau},
$$

$$
c_v=-R\tau^2\alpha_{\tau\tau},\quad
c_p=c_v+R\frac{B^2}{A},\quad
w^2=RT\left(A+\frac{RB^2}{c_v}\right),
$$

$$
(\partial p/\partial\rho)_T=RTA,\quad
(\partial p/\partial T)_\rho=\rho RB.
$$

단위: p Pa; u,h J/kg; s,cp,cv J/(kg K); w m/s; p_ρ Pa/(kg/m³); p_T Pa/K. 이 항등식들은 IAPWS-95 Table 3의 표현과 동치이다. https://mail.iapws.org/relguide/IAPWS95-2018.pdf

IAPWS-95 물의 상수: Tc=647.096 K, ρc=322 kg/m³, pc=22.064 MPa, R=461.51805 J/(kg K). 계수는 무차원인 Tables 1–2에 완전하게 공개되어 있다. 잔여항은 단순 멱급수 7항, 지수 감쇠 44항, Gaussian 3항, 비해석 임계항 2항의 총 56항이다. 여기서 계수 자체는 조정용 자유 변수가 아니라 원식 고정값이다. 공식의 식별자 및 계수표 전체를 모델 해시로 묶을 것을 권고한다. https://mail.iapws.org/relguide/IAPWS95-2018.pdf Eqs. (1)–(6), Tables 1–2

이상기체 근사 p=ρRT, h(T), 또는 단상 비압축액 근사는 특정 상태영역에서 경제적이지만 밀도·잠열·압축성·상전이의 전역 대체식이 아니다. 간단한 cubic EOS도 근사로 별도 승인해야 한다. 예: Peng & Robinson (1976), Industrial & Engineering Chemistry Fundamentals 15(1), 59–64, https://doi.org/10.1021/i160057a011 ; CoolProp cubic 구현 https://coolprop.org/coolprop/Cubics.html . 적용 유체/영역의 검증된 오차가 not found인 경우 cubic을 참조 EOS 대신 자동 승격하지 않는다.

### 2.2 순수 유체의 기액 평형과 포화점

평형에서는 T_l=T_v, p_l=p_v 및 g_l=g_v(동일 물질의 화학 퍼텐셜 평형)가 필요하다. g=h-Ts [J/kg]. 등온 p-v EOS를 사용하면 Maxwell 조건은

$$
\int_{v_l}^{v_v}[p(T,v)-p_{\rm sat}(T)]\,dv=0,
$$

v=1/ρ [m³/kg], p_sat [Pa], l=액상, v 첨자=기상. Clapeyron 관계:

$$
\frac{dp_{\rm sat}}{dT}
=\frac{s_v-s_l}{v_v-v_l}
=\frac{h_v-h_l}{T(v_v-v_l)}\quad[\mathrm{Pa/K}].
$$

이는 IAPWS-95 Table 3의 포화조건과 Gibbs 관계에서 유도한다. 원 EOS 평형과 간편 ancillary 식의 값은 완전히 동일하지 않을 수 있다는 점도 공식 §4에 명시되어 있다. https://mail.iapws.org/relguide/IAPWS95-2018.pdf ; Span & Wagner (1996), JPCRD 25, 1509–1596, https://doi.org/10.1063/1.555991

순수 물질에서 T<Tc이고 녹는선 밖 안정 유체라는 가정이 성립하면 p<p_sat는 기상, p>p_sat는 액상이다. p=p_sat일 때는 T,p가 독립적이지 않아 두 상의 양을 결정할 수 없다. 두 상 끝값은 (T,Q=0) 또는 (T,Q=1)로 요청할 수 있지만, 중간 품질에는 별도의 h, u, 총밀도 또는 질량 보존식 등이 필요하다. https://coolprop.org/coolprop/HighLevelAPI.html#vapor-liquid-and-saturation-states

질량 기준 건도 x=m_v/(m_l+m_v), 0≤x≤1. 국소 평형이며 계면 에너지를 무시한 상태에서

$$
h=(1-x)h_l+xh_v,\quad
u=(1-x)u_l+xu_v,\quad s=(1-x)s_l+xs_v,
$$

$$
v=(1-x)/\rho_l+x/\rho_v,\qquad
\rho=1/v,\qquad
x=(h-h_l)/(h_v-h_l)
$$

이며 마지막 식은 h가 포화액/포화증기 사이일 때만 해당한다. 기상 체적분율 ε_v는

$$
\varepsilon_v=\frac{x/\rho_v}{(1-x)/\rho_l+x/\rho_v}.
$$

건도와 체적분율을 동일시하지 않는다. 임계점에 접근해 h_v-h_l→0이면 건도 역산이 ill-conditioned이며 임계점 이상에서는 기액 건도 자체를 정의하지 않는다. 원리와 포화 끝값의 출처: https://mail.iapws.org/relguide/IAPWS95-2018.pdf ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html

밀도는 질량분율로 산술평균하지 않는다. 두 상 혼합물의 μ, k, cp, cv, 음속을 단상 상관식이나 단순 품질 평균으로 대신하지 않는다. 2상 유동/열전달에 필요한 공극률·slip·평형/동결 음속 등은 사용 모델과 시간척도를 별도 선언한다. REFPROP ALLPROPS 단상 함수는 2상 내부에서 준안정 또는 무의미한 값을 반환할 수 있다고 경고한다. https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html ; https://coolprop.org/coolprop/LowLevelAPI.html

### 2.3 실제 혼합물: bubble/dew, 성분별 평형 및 품질

몰 기준 전체 조성 z_i, 액상 x_i, 기상 y_i, 증기 몰분율 β=n_v/(n_l+n_v). 동일 T,p에서 성분 물질수지와 fugacity 평형:

$$
z_i=(1-\beta)x_i+\beta y_i,\qquad
\sum_i x_i=\sum_i y_i=1,\qquad
f_i^l(T,p,\mathbf x)=f_i^v(T,p,\mathbf y).
$$

$$
K_i=y_i/x_i,\quad
x_i=\frac{z_i}{1+\beta(K_i-1)},\quad
\sum_i \frac{z_i(K_i-1)}{1+\beta(K_i-1)}=0 .
$$

이는 물질수지로부터 유도한 Rachford–Rice 관계이며 K_i는 EOS fugacity와 반복적으로 일치시켜야 한다. Rachford & Rice (1952), Journal of Petroleum Technology 4(10), https://doi.org/10.2118/952327-G ; Michelsen (1982), Fluid Phase Equilibria 9, 1–19 및 21–40, https://doi.org/10.1016/0378-3812(82)85001-2 ; https://doi.org/10.1016/0378-3812(82)85002-4 ; 구현 설명 https://coolprop.org/fluid_properties/Mixtures.html

f_i [Pa] 또는 일관된 fugacity 단위, K_i, z_i, x_i, y_i, β 무차원. Gibbs tangent-plane distance(TPD) 검사, z가 양인 조성 부분공간에서 한 형태는

$$
{\rm TPD}(\mathbf w)=\sum_i w_i[\ln w_i+\ln\phi_i(\mathbf w)-\ln z_i-\ln\phi_i(\mathbf z)] .
$$

φ_i=f_i/(z_i p) 등 해당 상/시험 조성의 fugacity coefficient. 비음이 아닌 모든 시험 조성의 TPD가 음이 아니어야 안정한 단상 후보이며 음의 최소값은 상분리 가능성을 뜻한다. 실제 계산은 국소 최적화 하나가 전역 안정성 보증이 아님에 유의한다. Michelsen (1982) Part I; https://doi.org/10.1016/0378-3812(82)85001-2 ; https://coolprop.org/fluid_properties/Mixtures.html

기상 몰분율 β를 질량 건도로 변환하려면 상별 평균 몰질량 M_v=Σy_i M_i, M_l=Σx_i M_i를 사용한다.

$$
x_{\rm mass}=\frac{\beta M_v}{(1-\beta)M_l+\beta M_v}.
$$

일반 혼합물은 한 압력에서 bubble과 dew 온도가 다를 수 있으므로 순수 유체의 한 줄짜리 p_sat(T) 판정을 재사용하지 않는다. 상 포락선, 조성, 안정성 분석 및 flash 결과를 함께 사용하고, 미지원 다액상(LLE/VLLE), 반응 또는 미확인 혼합 계수는 거부한다. https://coolprop.org/fluid_properties/Mixtures.html ; https://trc.nist.gov/refprop/Documents/Air.pdf (Lemmon et al., 2000)

CoolProp의 고수준 API Q는 표에서 몰 기준 증기 품질로 표시된다. 순수 유체는 질량/몰 기준이 같으나 일반 혼합물은 다르다. REFPROP에는 품질 및 조성 기준을 제어하는 플래그와 단상/임계 표시용 q 값이 있으므로 숫자 하나만 읽어 건도로 사용하지 않는다. https://coolprop.org/coolprop/HighLevelAPI.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html (ABFLSHdll)

### 2.4 습공기 및 건조 공정의 특수성

습공기는 건조 공기+수증기 혼합 기체이다. 상대습도 φ, 수증기 몰분율 ψ_w, enhancement factor f를 사용하여

$$
\psi_w=\phi\,f(T,p)p_{ws}(T)/p,\qquad
W=\frac{M_w}{M_{da}}\frac{\psi_w}{1-\psi_w}.
$$

W [kg_water/kg_dry_air]는 습도비, M [kg/mol], p_ws는 순수 물 또는 얼음 기준 포화압, f와 φ는 무차원. 비리얼 혼합 EOS 및 enhancement 식의 출처: Herrmann, Kretzschmar & Gatley (2009), HVAC&R Research 15(5), 961–986, ASHRAE RP-1485, https://doi.org/10.1080/10789669.2009.10390874 ; https://coolprop.org/fluid_properties/HumidAir.html

건조 제품의 함수율 [kg_water/kg_dry_solid]과 공기의 W는 분모가 다르다. 설계상 0≤φ≤1의 평형 기체만 기본 허용, 포화 접근은 응축/착상 이벤트로 처리한다. φ>1을 1로 조용히 잘라 물과 잠열을 삭제하지 않는다. 과포화·핵생성은 별도 비평형 물리 모델의 대상이다. 정확한 상경계는 물/얼음 및 혼합 기체 모델에 따라 정한다. 위 출처 및 https://iapws.org/technical-guidance/release

### 2.5 일관성 잔차와 물리적 부호 검사

다음 식은 안정하고 매끄러운 단상, 일정 조성의 단순 압축성 유체에 적용한다. IAPWS-95 Table 3 및 기본 열역학 관계에서 유도한 식이다. https://mail.iapws.org/relguide/IAPWS95-2018.pdf

$$
r_h=h-u-p/\rho,\quad
r_{g}=g-h+Ts,\quad
r_{\rm Maxwell}=(\partial s/\partial v)_T-(\partial p/\partial T)_v .
$$

$$
\kappa_T=\frac1{\rho p_\rho},\quad
\alpha_p=\frac{p_T}{\rho p_\rho},
$$

$$
r_c=c_p-c_v-\frac{T\alpha_p^2}{\rho\kappa_T}
=c_p-c_v-\frac{Tp_T^2}{\rho^2p_\rho},
$$

$$
r_w=w^2-\frac{c_p}{c_v}p_\rho,\quad
r_J=\left(\frac{\partial h}{\partial p}\right)_T-\frac{1-T\alpha_p}{\rho}.
$$

여기서 κ_T [Pa⁻¹], α_p [K⁻¹], p_ρ=(∂p/∂ρ)_T, p_T=(∂p/∂T)_ρ. r_h,r_g [J/kg]; r_Maxwell [Pa/K]; r_c [J/(kg K)]; r_w [m²/s²]; r_J [m³/kg]. EOS의 미분 항등식과 물성의 독립적 계산을 비교한다.

추가 평형 잔차: r_p=p_l-p_v [Pa], r_g^sat=g_l-g_v [J/kg], r_CC=(dp_sat/dT)-(h_v-h_l)/(T(v_v-v_l)) [Pa/K], 혼합 성분별 r_fi=ln(f_i^l/f_i^v), r_zi=z_i-(1-β)x_i-βy_i [무차원]. 조성이 0인 종은 logarithm 평가에서 별도 처리한다.

미분 교차 검사는 예를 들어

$$
c_{p,FD}\simeq\frac{h(T+\Delta T,p)-h(T-\Delta T,p)}{2\Delta T},
$$

$$
p_{\rho,FD}\simeq\frac{p(T,\rho+\Delta\rho)-p(T,\rho-\Delta\rho)}{2\Delta\rho}.
$$

중앙차분 두 점과 원점이 같은 안정 상, 같은 근, 같은 기준에 있을 때만 유효하다. 상경계·임계 특이점에서는 무작정 차분하지 말고 같은 상의 one-sided derivative 또는 명시적 포화 경로 미분을 사용한다. CoolProp 일반 고수준 미분은 균질 단상에 한정되며 포화 미분은 끝점과 별도로 제공된다. https://coolprop.org/coolprop/HighLevelAPI.html ; https://coolprop.org/coolprop/LowLevelAPI.html

| 값 | 안정 단상 기본 검사 | 예외/주의 |
|---|---|---|
| T,ρ,p | T>0, ρ>0, p>0(절대압 공정 범위) | 음압 인장 준안정액 등은 별도 모델에서만; 완전 진공 극한은 별도 상태 처리 |
| cp,cv,κ_T,p_ρ,w² | 유한, 각각 양수, cp≥cv(허용 수치오차 고려) | 임계점/2상/비압축 근사에서는 일반 단상 검사의 적용 조건부터 확인; 이상적 비압축은 κ_T=0 한계 |
| 동점도/동적점도, 열전도율 | ν=μ/ρ>0, μ>0, k>0 | 수송 상관식의 독자 범위; 혼합 효과 별도 |
| h,u,s, g, Joule–Thomson 계수, α_p | 부호 단독으로 거부하지 않음 | 참조 기준 또는 물리 현상에 따라 음수 가능 |
| 표면장력 σ [N/m] | 기액 공존곡선에 정의되는 경우 비음이 아닌 유한 값 | 임계점 극한 0; 단상/초임계 값은 일반적으로 요청 대상이 아님 |

근거: IAPWS-95 Table 3 및 §5; https://mail.iapws.org/relguide/IAPWS95-2018.pdf ; https://iapws.org/technical-guidance/release/viscosity ; https://webbook.nist.gov/chemistry/fluid/ ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html . 위 부호 검사표는 물리 원칙에 따른 프로젝트 계약 제안이며 준안정 특수영역을 일반 허용하는 규정이 아니다.

수치 잔차는 공통 정규화 함수로 관리한다.

$$
e(a,b)=\frac{|a-b|}{\max(|a|,|b|,S_{\min})}.
$$

S_min은 물성별 단위와 크기를 가진 절대오차 바닥값이다. 일반 합격 조건은 |a-b|≤ε_abs+ε_rel max(|a|,|b|); 잔차의 수치 허용치와 실제 모델 정확도를 분리한다. 아래 §6의 10⁻⁷, 10⁻³ 등은 실험용 제안값이지 문헌 보증치가 아니다. 일관성 항등식만 통과한 잘못된 EOS도 존재할 수 있으므로 독립 측정과 함께 평가한다.

## 3. 출판된 물성 정확도와 유효 범위

### 3.1 대표 기준점(라이브러리 문서 확인)

| 유체 | 삼중점/고화 기준 T [K] | p [MPa] 근삿값 | Tc [K] | pc [MPa] | ρc [kg/m³] | 출처 |
|---|---:|---:|---:|---:|---:|---:|---|
| 물 | 273.16 | 0.000611655 | 647.096 | 22.064 | 322 | https://coolprop.org/fluid_properties/fluids/Water.html ; https://mail.iapws.org/relguide/IAPWS95-2018.pdf |
| 질소 | 63.151 | 0.0125198 | 126.192 | 3.3958 | 313.30 | https://coolprop.org/fluid_properties/fluids/Nitrogen.html ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=907386 |
| CO₂ | 216.592 | 0.517964 | 304.1282 | 7.377298 | 467.60 | https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html ; https://doi.org/10.1063/1.555991 |
| 표준 건조 공기(의사순수 모델) | 59.75(기포곡선 고화 기준) | 0.005264(라이브러리 표시) | 132.5306 | 3.786 | 342.685 | https://coolprop.org/fluid_properties/fluids/Air.html ; https://trc.nist.gov/refprop/Documents/Air.pdf |

표의 p 및 ρ는 표시 정밀도를 반올림하였다. 공기의 임계점과 reducing point는 다른 값으로 제공되므로 순수 물질과 동일시하지 않는다. 실제 조성에 따른 임계점은 flash/포락선으로 계산한다. https://coolprop.org/fluid_properties/fluids/Air.html

### 3.2 EOS/열역학 물성의 출판 불확실성

| 유체 및 공식(연도, 문헌) | 적용 범위 및 상 | 출판 불확실성·제한 | 출처 |
|---|---|---|---|
| 물 IAPWS-95; Wagner & Pruß (2002), JPCRD 31:387–535, IAPWS R6-95(2018) §§5–6, Figs.1–4 | 안정 유체의 녹는선부터 1273 K, p≤1000 MPa, 기액 포화 포함. 녹는선 최저 T=251.165 K, p=208.566 MPa | Fig.1의 영역별 ρ 상대 오차 수치는 0.0001%~0.5% 등의 서로 다른 구역(임계 삼각형은 ρ가 아니라 p 불확실성으로 표시). 저압 증기 cp의 이상기체 극한 <0.1%; 임계점 접근 시 cp,w 불확실성 급증, 확정값 없음. 이것은 IAPWS 전문가의 tolerance, 정규분포 95% 보증이 아님. 포화 별도 Fig.4. | https://mail.iapws.org/relguide/IAPWS95-2018.pdf ; https://iapws.org/technical-guidance/newform |
| 물 IAPWS-IF97, IAPWS R7-97(2012) §§3–12 | 273.15–1073.15 K, p≤100 MPa; 고온 영역 최대 2273.15 K, p≤50 MPa; 준안정 증기 별도 p≤10 MPa | 산업용 구역별 공식, Region 4 포화. 정확도는 물성/구역별 공식 §12 참조; 본 조사에서 전체 구역 수치의 기계판독 완료: not found. IAPWS-95와 동일 수치/오차를 가정하지 말 것. | https://iapws.org/technical-guidance/release/IF97-Rev ; https://mail.iapws.org/relguide/IF97-Rev.pdf |
| 물 0.1 MPa 간편식, IAPWS SR6-08(2011) §2.3 | 액체 253.15–383.15 K, p=0.1 MPa; 안정 액체의 범위는 대략 273.15–372.76 K | 안정액체에서 ρ(또는 v) 0.0001%, w 0.005%, cp 0.1%, k=2로 볼 수 있는 추정. 준안정액에서는 불확실성 추정 없음; 과냉각 데이터 일치 정도 각각 약 0.01%,1%,1%는 보증치가 아니다. | https://iapws.org/relguide/LiquidWater.pdf ; https://iapws.org/technical-guidance/release/LiquidWater |
| 질소; Span, Lemmon, Jacobsen, Wagner, Yokozeki (2000), JPCRD 29(6):1361–1433 | 삼중점 63.151 K부터 1000 K, p≤2200 MPa. 액상·증기·초임계·포화. 1000–1800 K는 정확도 제한된 데이터로 검토 | ρ: p<30 MPa에서 0.02% 수준, 매우 높은 압력에서 0.6%까지; 270–350 K, p<12 MPa에서 0.01%. 임계 인접/포화 등 세부 영역은 원논문 그림을 따라야 하며 일반화 금지. 250–350 K, p≤30 MPa의 별도 교정용 단순식도 보고. | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=907386 ; https://doi.org/10.1063/1.1349047 |
| CO₂; Span & Wagner (1996), JPCRD 25(6):1509–1596 | 삼중점 216.592 K부터 1100 K, p≤800 MPa의 유체; 안정 영역 및 VLE | 산업상 중요 구간 T≤523 K,p≤30 MPa에서 ρ 0.03–0.05%, w 0.03–1%, cp 0.15–1.5%라는 추정. 임계·상경계 근처 또는 전 영역 균일 오차로 사용 금지. | https://doi.org/10.1063/1.555991 ; 원논문 사본 https://habrastorage.org/getpro/freelansim/allfiles/12/129/129311/Standart_NIST_CO2_1996.pdf ; 밀도 구간 교차 확인 https://pmc.ncbi.nlm.nih.gov/articles/PMC4824315/ |
| 표준 건조 공기; Lemmon, Jacobsen, Penoncello, Friend (2000), JPCRD 29(3):331–385 | 고화점 59.75 K부터 2000 K, p≤2000 MPa, 액/기/초임계 | ≤873 K 및 ≤70 MPa 구간에서 ρ 0.1%, w 0.2%, 열용량 1%. 873 K 및 70 MPa 이상 데이터 부족으로 N₂ 기반 예측, ρ 0.5%에서 2000 K, 2000 MPa의 1%까지. 임계 영역 세부 제한은 원논문. | https://trc.nist.gov/refprop/Documents/Air.pdf ; https://doi.org/10.1063/1.1285884 |
| N₂/Ar/O₂ 조성 혼합물; 같은 Lemmon et al. (2000), Table 17 | 조성 전역 모델의 기본 범위 고화점~1000 K, p≤100 MPa. 명시 불확실성 구역: N₂–Ar 70–420 K, 800 MPa; N₂–O₂ 및 air 60–870 K, 100 MPa; Ar–O₂ 70–90 K, 0.2 MPa | 대표 ρ 0.1%, w 0.2%, 열용량 1%, bubble/dew 압력 대체로 1%. Ar–O₂ 70–400 K/100 MPa의 넓은 예측 영역은 검증 데이터가 없고 ρ 불확실성 적어도 0.5%로 기술; 기본 모델 범위 및 특정 이성분 평가범위를 구분. | https://trc.nist.gov/refprop/Documents/Air.pdf §8, Table 17 |
| 습공기; Herrmann, Kretzschmar, Gatley (2009), HVAC&R Research 15:961–986 | p=0.01 kPa–10 MPa, T=−143.15~350°C(130–623.15 K), W=0–10 kg_water/kg_dry_air; 기체 습공기 적용 | 상호 모델 차이가 상온·대기압에서 작고 고온·고압에서 증가한다고 보고. 전체 범위 물성별 단일 불확실성 및 응축액/안개 적용 정확도: not found. 실제 응축 상에 이 범위를 직사각형으로 적용 금지. | https://doi.org/10.1080/10789669.2009.10390874 ; https://coolprop.org/fluid_properties/HumidAir.html |

중요한 차이: CoolProp의 공개 유체 페이지에서 Water와 CarbonDioxide, Nitrogen은 Tmax=2000 K를 표시한다(조회 시점의 문서). 그러나 위 원래 IAPWS-95, Span–Wagner CO₂, Span et al. N₂의 기준 적용 범위는 각각 1273, 1100, 1000 K이다. 실제 특정 CoolProp 버전의 계산 성공 여부와 출판 기준 모델의 검증 여부는 다른 속성이다. 그러므로 라이브러리 Tmax만으로 자동 허용하지 않는다. https://coolprop.org/fluid_properties/fluids/Water.html ; https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html ; https://coolprop.org/fluid_properties/fluids/Nitrogen.html ; https://mail.iapws.org/relguide/IAPWS95-2018.pdf ; https://doi.org/10.1063/1.555991 ; https://doi.org/10.1063/1.1349047

IAPWS-95 §5는 임계점 바로 근처의 비정상 미분 특성까지 공개한다. Tc~Tc+5 K와 ρc±0.5%에 해당하는 일부 상태에서 κ_T와 cp가 비물리적인 거동을 보일 수 있으며, Tc−20 mK~Tc에서 cv 최대와 w 최소가 해당 등밀도선의 포화온도에서 최대 2.5 mK 벗어난 단상 쪽에 나타날 수 있다. 또한 §6에서 임계점 인접 cp,w의 확정적인 불확실성을 주기 어렵다고 설명한다. 즉 양수 검사와 수치 수렴만으로는 충분하지 않다. https://mail.iapws.org/relguide/IAPWS95-2018.pdf §§5–6

### 3.3 수송 물성의 개별 범위

| 물성 | 출판 모델·상·범위 | 출판 불확실성 | 출처 |
|---|---|---|---|
| 물 μ [Pa s] | IAPWS 2008, Huber, Perkins, Laesecke, Friend, Sengers, Assael, Metaxa, Vogel, Mares, Miyagawa (2009), JPCRD 38(2). 유체 상태 최대 1173 K/1000 MPa, 상태별 제한 | 상태에 따라 <1%~7% | https://www.nist.gov/publications/new-international-formulation-viscosity-h2o ; https://iapws.org/technical-guidance/release/viscosity |
| 물 k [W/(m K)] | IAPWS 2011; Huber, Perkins, Friend, Sengers, Assael, Metaxa, Miyagawa, Hellmann, Vogel (2012), JPCRD 41(3), 유체 최대 1173 K/1000 MPa, 상태별 제한 | <1%~6% | https://www.nist.gov/publications/new-international-formulation-thermal-conductivity-h2o ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=911090 |
| N₂/Ar/O₂/건조 공기 μ,k | Lemmon & Jacobsen (2004), International Journal of Thermophysics 25:21–69, 액상·기상; 공기는 의사순수, 임계 열전도 증대 모델 포함 | N₂·Ar 대체로 2% 이내, O₂·공기 대체로 5% 이내, 임계 근처는 더 큼. 상세 상태별 조건은 원논문; 무제한 외삽 보증 아님. | https://www.nist.gov/publications/viscosity-and-thermal-conductivity-equations-nitrogen-oxygen-argon-and-air ; https://doi.org/10.1023/B:IJOT.0000022327.04529.f3 |
| CO₂ μ | Laesecke & Muzny (2017), JPCRD 46:013107; 기상 100–2000 K, 압축·초임계 액체형 상태 220–700 K, 녹는선을 경계로 최대 8000 MPa로 제시 | 전체 상별 숫자 불확실성 맵의 확인: not found; 이 넓은 수송식 범위가 1996 열역학 EOS를 자동 확장하지 않는다. | https://doi.org/10.1063/1.4977429 ; https://www.nist.gov/publications/reference-correlation-viscosity-carbon-dioxide |
| CO₂ k | Huber et al. (2016), JPCRD 45:013102, 삼중점부터 1100 K, p≤200 MPa | 전체 상별 수치 맵의 확인: not found. 임계 증대와 상태별 식 적용. | https://pmc.ncbi.nlm.nih.gov/articles/PMC4824315/ |
| 물-글리콜 비압축 근사 | CoolProp INCOMP 문서의 AEG(ASHRAE ethylene glycol, 체적기준) 예: −35~100°C, 체적분율 0.10–0.60. 해당 농도의 동결/기화 경계도 검사 | 보간/fit 자료와 범위는 개별 유체 보고서 참조. AEG에 대한 독립 실험 불확실성 통합 수치: not found. | https://coolprop.org/fluid_properties/Incompressibles.html |
| 건조기 실제 혼합 수증기·배기가스 또는 미확인 용액 | 공정별 조성/오염·압력·상에 따른 수송식 필요 | 프로젝트 유체의 독립 실측 오차, 수송 상호작용 계수: not found | https://coolprop.org/fluid_properties/Mixtures.html ; https://www.nist.gov/srd/refprop |

각 오차 수치는 동일 신뢰수준의 통계적 표준불확실성을 의미한다고 가정하지 않는다. 해당 문헌의 용어(estimated uncertainty, tolerance 등)와 coverage factor를 데이터로 보존한다. 단일 공통 허용치로 0.1%나 1%를 모든 물성에 적용해서는 안 된다(프로젝트 권고).

### 3.4 간편식의 실제 계수와 적용 조건: 반례로 사용할 액체 물 점도

IAPWS SR6-08(2011) §3.2 Eq.(7), Table 5:

$$
\mu(T)=10^{-6}\,\mathrm{Pa\,s}\sum_{i=1}^{4}a_i(T/(300\,\mathrm K))^{b_i}.
$$

| i | a_i (무차원) | b_i (무차원) |
|---|---:|---:|
| 1 | 280.68 | -1.9 |
| 2 | 511.45 | -7.7 |
| 3 | 61.131 | -19.6 |
| 4 | 0.45903 | -40.0 |

원식은 p=0.1 MPa, 253.15–383.15 K 액상용이다. 안정 액상에서 μ 불확실성 1%(k=2로 간주 가능한 추정), 준안정 영역 불확실성 not found(과냉각 측정 일치 약 5%). 대략 273.15 K 미만 안정상은 고체, 372.76 K 초과는 증기이므로 그 안에서도 준안정 액체식을 평형 물성으로 반환하면 안 된다. 공식은 온도범위 밖 외삽을 금한다. https://iapws.org/relguide/LiquidWater.pdf §3.3

이 식이 유효성을 검사하지 않아도 양수를 내놓는 반례를 §6에서 직접 수치 계산했다. (계수 범위와 단위는 위의 고정값 그대로이며 추가 보정 계수의 신뢰 구간은 not found.)

### 3.5 근사 표와 기준 EOS의 등급

| 등급 | 예시 | 채택 조건 |
|---|---|---|
| A: 기준 공식 | IAPWS-95, N₂/CO₂ 고정밀 Helmholtz, 명시된 조성의 혼합 EOS | 해당 공식의 영역별 정확도, 상, 미분 등급 확인 |
| B: 산업 공식/제한된 공식 | IF97, IAPWS 0.1 MPa 액체수 간편식 | 물성 및 상 별도 범위 검증; A와의 차이 기록 |
| C: 파생 계산표/보간 | REFPROP 또는 HEOS에서 생성한 p,h/p,T 표, TTSE/bicubic | 참조 EOS·버전·격자·경계 마스크·보간 오차 사전 확인 |
| D: 경험적 상관·상수 근사 | 일정 ρ/μ/cp, 이상기체, 미확인 공급사 표 | 공정 한정 범위·독립 비교·상/미분 제한; 기본 상전이 모델로 승격 금지 |

분류는 프로젝트 제안이다. 근거: CoolProp의 공식, 표보간 및 비압축 구현 설명 https://coolprop.org/coolprop/Tabular.html ; https://coolprop.org/fluid_properties/Incompressibles.html ; IAPWS 산업/과학 공식 차이 https://iapws.org/technical-guidance/newform ; https://iapws.org/technical-guidance/release/IF97-Rev

표의 사각 셀 네 모서리가 서로 다른 상이거나 포화선/상 포락선이 셀 내부를 지나면 단상 보간을 금한다. 꼭짓점만으로 부족한 경우 셀 전체에 대한 경계 교차 판정을 추가한다. 임계 구역은 별도 격자 또는 참조 EOS로 넘기며, 보간 외삽을 기본 허용하지 않는다. 값뿐 아니라 필요한 도함수/잔차를 동일 상에서 테스트한다. 이것은 근거를 바탕으로 한 엔진 구현 규칙이며, 특정 CoolProp 표보간 버그를 확인했다는 뜻은 아니다.

## 4. 공개 소스, 참조 데이터베이스, 접근 및 라이선스

### 4.1 CoolProp

시드 URL https://coolprop.org/contents 는 직접 열기에서 cache miss였으나 실제 목차 https://coolprop.org/contents.html 를 열어 확인했다. API 상세 https://coolprop.org/coolprop/HighLevelAPI.html 와 https://coolprop.org/coolprop/LowLevelAPI.html , 공개 코드 및 공식 인용을 함께 대조했다.

Bell, Wronski, Quoilin, Lemort (2014), Industrial & Engineering Chemistry Research 53(6), 2498–2508, DOI 10.1021/ie4033999. https://doi.org/10.1021/ie4033999 ; https://coolprop.org/citation.html . 핵심은 C++ 및 다양한 언어 wrapper를 갖춘 공개 유체 물성 라이브러리이다. https://coolprop.org/coolprop/wrappers/

| 공개 리소스 | 활용 및 제한 |
|---|---|
| https://github.com/CoolProp/CoolProp | 소스 저장소, 배포 버전을 특정 커밋/태그로 고정 |
| https://github.com/CoolProp/CoolProp/blob/master/LICENSE | MIT 라이선스, 고지 보존 조건, 무보증. 해당 코드와 별도 제3자 데이터/라이선스 구분 |
| https://github.com/CoolProp/CoolProp/blob/master/dev/fluids/Water.json | 유체별 정의 파일 확인; 원논문 인용 및 상수/계수 출처 확인 |
| https://github.com/CoolProp/CoolProp/blob/master/src/Backends/Helmholtz/FlashRoutines.cpp | flash 구현 검토 대상으로 등록, 오류 처리 및 강제 상 경로 확인 |
| https://coolprop.org/_static/doxygen/html/_flash_routines_8cpp_source.html | Doxygen 소스에서 PQ flash 범위 검사와 DONT_CHECK_PROPERTY_LIMITS 설정 확인 |
| https://coolprop.org/coolprop/Configuration.html | 제한 검사 비활성화 설정을 운영에서 금지하고 설정 스냅샷 기록 |
| https://coolprop.org/fluid_properties/fluids/Water.html ; https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html ; https://coolprop.org/fluid_properties/fluids/Nitrogen.html | 유체별 원논문, 물성 비교, consistency plots. REFPROP 비교도 동일 원식일 수 있어 독립 측정은 아님 |
| https://coolprop.org/fluid_properties/Mixtures.html | 혼합물 조성, BIP, 포락선, flash. 단순 mixing rule을 모든 혼합물로 확대 금지 |
| https://coolprop.org/coolprop/REFPROP.html | HEOS 대신 REFPROP backend를 연결할 수 있으나 별도 라이브러리 및 라이선스 필요 |

CoolProp 고수준 문서는 포화압에 1E-4% (상대분율 10⁻⁶) 이내인 T,p 상태에서 기액 두 해 때문에 오류가 발생할 수 있다고 설명한다. 이 수치는 API의 동작 주의사항이지 센서 및 공정 불확실성에 대한 일반 guard 폭이 아니다. 상을 강제할 때 실제 해당 상에 있지 않으면 잘못된 결과 또는 오류가 가능하므로 처음에는 phase 자동판정으로 사용한다. https://coolprop.org/coolprop/HighLevelAPI.html

권장 인터페이스: SI PropsSI 또는 AbstractState; phase, EOS 참조 및 버전, 실제 상, 단위, 입출력 쌍을 함께 기록한다. 저수준 미분은 정의역에 따라 호출하고 reference state는 초기화 시 결정한다. DONT_CHECK_PROPERTY_LIMITS=false를 검사하되, 라이브러리 내부 검사가 모든 상관식의 문헌 한계를 보장한다고 가정하지 않는다. https://coolprop.org/coolprop/Configuration.html ; https://coolprop.org/coolprop/LowLevelAPI.html

### 4.2 NIST REFPROP 및 WebBook

사용자 시드 URL https://www.nist.gov/programs-projects/reference-fluid-thermodynamic-and-transport-properties-database-refprop 는 정상 열람했다. 그 프로젝트 설명에는 과거 버전 9.1 및 당시 계획을 나타내는 역사적 서술이 남아 있어 실제 참조 버전은 별도 공식 제품 문서와 대조하였다. 버전 10.0은 Lemmon, Bell, Huber, McLinden (2018), NIST SRD 23, DOI https://doi.org/10.18434/T4/1502528 이며 공식 제품 페이지는 https://www.nist.gov/srd/refprop 이다. 이 문서는 특정 조사 기준 버전이며 이후 릴리스에 대한 단정은 하지 않는다.

Huber, Lemmon, Bell, McLinden (2022), Industrial & Engineering Chemistry Research 61(42), 15449–15472, https://doi.org/10.1021/acs.iecr.2c01427 은 REFPROP 구현 모델을 설명하는 NIST 저자 논문이다.

| 리소스 | 접근/라이선스 구분 |
|---|---|
| NIST REFPROP 제품 https://www.nist.gov/srd/refprop | 구매형 표준 참조 프로그램; FORTRAN 소스, 유체 파일, DLL 접근을 제공하나 무료 재배포 허가와 동의어가 아니다. |
| 사이트/배포 계약 https://www.nist.gov/srd/refprop | 사이트 라이선스 및 제품 통합 배포 계약 별도 안내. 사내 서버 및 게임에 바이너리/데이터를 포함하려면 계약 확인. |
| 공개 REFPROP 문서 https://pages.nist.gov/REFPROP-docs/ ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html | 사용 방법 및 오류/단위/flash 문서 공개. 공개 문서 이용 가능성과 엔진 소스 재배포 권리 별개. |
| 공개 wrapper https://github.com/usnistgov/REFPROP-wrappers | Python 등 호출 코드 공개; 실제 REFPROP 라이브러리 및 유체 파일은 별도 확보. wrapper의 개별 라이선스 및 본체 계약을 검토. 본체와 동일 라이선스라고 단정하지 않음. |
| NIST WebBook SRD 69 https://webbook.nist.gov/chemistry/fluid/ | 여러 순수 유체에 대한 온라인 물성 계산/표, 단위·기준·isothermal/isobaric/saturation 선택. 오프라인 REFPROP 라이선스를 대신하지 않는다. |
| 원실험 자료/문헌 https://pages.nist.gov/REFPROP-docs/ ; https://doi.org/10.1021/acs.iecr.2c01427 | REFPROP 자체는 평가된 수학 모델의 계산 프로그램이지 모든 원실험 데이터를 제공하는 데이터베이스가 아니다. 원데이터는 논문/계측 저장소로 별도 접근한다. |

계약별 대량 표 배포, SaaS, 공개 게임 포함, 사용자 수 및 가격의 세부 허용 범위: not found(이 조사에서 계약 전문에 대한 법적 판정을 하지 않음). 유료 엔진의 결과 데이터 배포 조건도 제품 계약에 따라 확인할 것.

REFPROP ABFLSHdll는 T,p,밀도,h,u,s,q 등을 통한 flash와 상별 밀도/조성을 제공하고, ALLPROPSdll는 단상 평가용이다. 후자를 2상에 쓰지 말라는 경고가 공식 문서에 존재한다. 오류 ierr/herr 및 비정상 sentinel(예: ALLPROPS1dll -9999970)을 숫자 물성으로 수용하지 않는다. 단위 iUnits와 조성/품질 기준 iMass 또는 해당 flash flag를 구분한다. https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html

### 4.3 독립 검증과 자료 접근의 구분

1) 공식 수치검증표(IAPWS-95 Tables 6–8; IF97 Tables)는 코드가 같은 공식을 제대로 계산하는지 확인하는 verification이다. https://mail.iapws.org/relguide/IAPWS95-2018.pdf ; https://mail.iapws.org/relguide/IF97-Rev.pdf

2) CoolProp-REFPROP-WebBook 비교는 계산 교차검증이다. 같은 EOS를 사용하면 결과가 같아도 물리적 독립성이 없는 경우가 있다. 유체별 EOS 인용을 비교해서 동일 원식인 경우 shared-model로 표시한다. https://coolprop.org/fluid_properties/fluids/Water.html ; https://www.nist.gov/srd/refprop

3) 별도의 원실험(측정 방법, 온도압력 기준, 계측 불확실성, 상 확인, calibration/holdout 구분)이 validation이다. 이 프로젝트의 실제 공정 물성 원측정 및 사용 목적별 허용치: not found. 원논문들에 실험 출처와 비교가 있으나 모델 fitting에 쓰인 데이터를 독립 holdout으로 재분류하지 않는다. 예: N₂ 원논문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=907386 ; air 원논문 https://trc.nist.gov/refprop/Documents/Air.pdf ; water Wagner & Pruß https://doi.org/10.1063/1.1461829

## 5. 공통 엔진의 거부 규칙과 실제 실행 경로(권고)

### 5.1 판정 순서

| 단계 | 필수 검사 | 거부 코드 예 |
|---|---|---|
| 1. 입력 | 유체 ID/조성/단위/참조 상태/독립 입력쌍/수치 유한성 | UNKNOWN_FLUID, COMPOSITION_INVALID, BAD_UNITS, REFERENCE_MISMATCH |
| 2. 도메인 | 알려진 T,p,농도 등과 요청 물성 유효 영역 교집합, 고체/승화선/화학상 | OUTSIDE_VALIDITY, SOLID_OR_REACTING_UNSUPPORTED |
| 3. 상 판정 | 자동 flash, 순수 포화/혼합 포락선·안정성, 강제 상 일치, 경계 불확실성 | AMBIGUOUS_SATURATION, PHASE_MISMATCH, FLASH_UNSUPPORTED |
| 4. 요청 지원 | 단상/2상/포화 끝점/미분 종류와 요청 물성 지원 여부 | PROPERTY_UNDEFINED_IN_PHASE, DERIVATIVE_UNDEFINED |
| 5. flash 후 | 해의 T,p,ρ,조성,상과 범위 재검사, 유한성·오류·sentinel | FLASH_NONCONVERGENCE, BACKEND_ERROR, OUTSIDE_VALIDITY |
| 6. 물리/정확도 | 부호·잔차·도함수·임계 위험·불확실성 예산 | PHYSICAL_INCONSISTENCY, DERIVATIVE_INCONSISTENCY, CRITICAL_UNCERTAINTY, UNCERTAINTY_NOT_FOUND |
| 7. 반환 | 품질 정보, 근거·검증 등급, 해시 포함. 성공 시만 모델/시간 적분에 전달 | OK, OK_WITHIN_DECLARED_APPROXIMATION |

근거: https://coolprop.org/coolprop/HighLevelAPI.html ; https://coolprop.org/coolprop/LowLevelAPI.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html ; https://mail.iapws.org/relguide/IAPWS95-2018.pdf . 코드명과 순서는 본 연구 제안이다.

거부 결과에 사용자가 수정해야 할 정보(예: 온도 기준, 습도, 품질, 농도 또는 대체 모델), 경계와의 거리, 실제 오류, 어떤 물성이 불능인지 표시한다. 실패 시 마지막 성공값, 0, clamp, 이전 seed의 값, 조용한 이상기체 fallback을 정상값으로 반환하지 않는다.

준안정/외삽의 예외 허용 조건: 특정 목적, 모델 저자가 명시한 해당 물성/영역, 상 및 안정성 가정, 별도 불확실성, 사전 승인, 그리고 결과를 평형 결과와 구별하는 플래그가 있어야 한다. IAPWS-95 §5의 “합리적 외삽” 설명은 제한된 물성 및 조건에서의 관찰이고 프로젝트 자동 승인 근거가 아니다. https://mail.iapws.org/relguide/IAPWS95-2018.pdf

### 5.2 상경계 및 임계 guard의 설계

순수 유체에서 F(T,p)=p−p_sat(T) [Pa]. 입력 측정 오차가 작고 선형 근사가 적절하면,

$$
u_F^2 \simeq u_p^2 + (p'_{\rm sat}u_T)^2-2p'_{\rm sat}\operatorname{Cov}(p,T)+u_{\rm sat}^2 .
$$

u_p [Pa], u_T [K], u_sat [Pa]는 독립 포화모델 불확실성 성분이라는 가정; 공유 자료나 상관성이 있으면 전체 공분산을 사용한다. 권고 guard:

$$
|F|\le k_{\rm guard}u_F+\epsilon_{\rm numeric}
$$

이면 상 불명확으로 취급하거나 추가 상태변수/상변화 모델을 요구한다. k_guard 및 ε_numeric [Pa]는 사용 목적과 불확실성 정의에 맞춰 사전 정한다. 수치 오차 10⁻⁶ 같은 API 내부 경계와 실제 계측 margin을 구별한다. 이 식은 1차 오차 전파와 포화곡선 미분에서 유도한 정책 제안이다. 관련 근거 https://coolprop.org/coolprop/HighLevelAPI.html ; https://mail.iapws.org/relguide/IAPWS95-2018.pdf ; 일반 불확실성 전파 JCGM 100:2008 §5, https://www.bipm.org/en/committees/jc/jcgm/publications

혼합물에서는 F 대신 bubble/dew 경계 및 TPD/flash를 이용하며 조성 공분산도 포함한다. 임계점은 단순 T,p 거리뿐 아니라 밀도 및 도함수 condition number, 공식이 보고한 위험 구역을 적용한다. IAPWS-95의 임계 이상 거동 구역에 필요한 cp,κ_T 등의 계산을 무조건 승인하지 않는다. https://coolprop.org/fluid_properties/Mixtures.html ; https://mail.iapws.org/relguide/IAPWS95-2018.pdf §5

### 5.3 FMI/Modelica 결합 및 시간 적분

Modelica Standard Library 4.0.0 문서의 Modelica.Media.Water에는 ConstantPropertyLiquidWater(단순 단상), StandardWater(일반 p,h IF97), StandardWaterOnePhase(p,T 단상) 및 영역 고정 모델이 있다. https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Media.Water.html . 공통 엔진에서 phase capability를 medium과 component 모두에 선언한다.

- 물 순환계는 허용 T,p에서 단상 p,T를 사용할 수 있으나 기포 발생, 비등, 응축이 가능한 회로는 p,h 또는 적절한 보존 상태와 2상 대응 구성요소로 전환한다. IF97 자체가 2상을 계산한다고 해서 모든 연결 부품의 2상 압력강하 모델이 보장되는 것은 아니다.
- 건조 루프는 moist air의 건조공기/물 질량 보존 및 에너지 보존을 함께 추적하고, 이슬점 통과 시 응축물 및 잠열 계산을 도입한다.
- 진공 배기는 압력 감소뿐 아니라 응축·승화와 혼합 기체 조성을 검사하며 희박 기체 수송에서 연속체 압력강하 모델 적용성은 별도 레짐 검증으로 관리한다.
- 반응/흡착은 생성·소멸 화학종, 열화학 기준, 공급 조성의 변화를 등록한다. 미확인 재료나 비정상 상을 CAD 면 역할만으로 보정하지 않는다.

위는 프로젝트 권고이며 기반 모델 출처: https://coolprop.org/fluid_properties/HumidAir.html ; https://iapws.org/technical-guidance/release/IF97-Rev ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Media.Water.html ; https://webbook.nist.gov/chemistry/

상경계가 예상되는 시간스텝은 event localization/step rejection 및 rollback을 허용하고, 상변화 모델이 없으면 해당 설정값 후보를 infeasible로 판정한다. 이전 정상값으로 적분을 계속하지 않는다. 기존 공통 엔진의 저장/복원에 유체 ID, 조성, 에너지 기준, backend/버전/계수 해시, 상 포락선 캐시 식별자, 적분 상태, policy version과 경고/거부 이력을 묶는다. FMI 3.0.2의 §2.2.7 등은 canGetAndSetFMUState, canSerializeFMUState라는 선택적 능력을 제공한다. 미지원 FMU에 대해 상태 복원을 자동 보장한다고 가정하지 않는다. https://fmi-standard.org/docs/3.0.2/

가변 물성이 배관 압력강하에 미치는 영향을 예시하면 Darcy–Weisbach Δp=f_D(L/D)ρU²/2, Reynolds Re=ρUD/μ로, ρ,μ가 바뀌면 Re 및 손실 계산에 동시에 반영되어야 한다. U [m/s], D,L [m], f_D 무차원. 임계점·2상·공급 변동에서 이 단상 식을 그대로 쓸 수 있는지는 별도 모델의 적용성 문제다. Modelica.Fluid의 단상/2상 구성 구분과 medium 선택을 검토할 것: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.html . 공통 엔진의 arbitrary 3D 배관/인접 엘보 상호작용 검증을 이 물성 연구가 대체하지 않는다.

## 6. 실제 수치 실험 — 사전 정의된 T,p 격자와 거부 판정

### 6.1 실행환경, 범위 및 검증 계획

이번 채팅 실행 환경에서 Python CoolProp, iapws 패키지를 확인했으나 설치되어 있지 않았으며 CoolProp pip 설치도 실패했다. 공개 코드 파일 다운로드도 실패했다. 따라서 **CoolProp/REFPROP 라이브러리 실측 호출 스윕은 not found(미실행)**. 대신 공식 IAPWS-95의 56개 잔여항 및 이상기체항 계수를 Tables 1–2에서 직접 옮겨 Python/JAX 64비트 자동미분으로 p,u,h,s,cv,cp,w²,p_ρ,p_T를 계산하고, SciPy Brent 밀도 근찾기를 수행했다. 포화 경계는 공식 IF97 Region 4 Eq.(30)로 계산했다. 수송 물성은 별도 0.1 MPa 간편 점도식만 계산했다. 이 연구 실험은 실제 프로젝트 저장소의 물성 구현과 연결하지 않았다.

사용한 1차 출처: https://mail.iapws.org/relguide/IAPWS95-2018.pdf (§3, Tables 1–3, 7); https://mail.iapws.org/relguide/IF97-Rev.pdf (§8.1, Eq.30, Tables 34–35); https://iapws.org/relguide/LiquidWater.pdf (§3, Table 5).

실험용 격자 및 판정값은 계산 전 코드에 고정했다. 외부 사전 등록이나 프로젝트 승인 기준은 아니며 일반 산업 안전 범위로 확대하지 않는다. 실험 수치는 자체 계산값이며 별도 URL의 외부 실험치가 아니다.

### 6.2 포화압 계산 및 공식 검증표 비교

IF97 Region 4, p*=1 MPa, T*=1 K. θ=T/T*+n₉/(T/T*−n₁₀) (무차원).

$$
A=\theta^2+n_1\theta+n_2,\quad B=n_3\theta^2+n_4\theta+n_5,\quad
C=n_6\theta^2+n_7\theta+n_8,
$$

$$
p_{\rm sat}=p^*\left[\frac{2C}{-B+\sqrt{B^2-4AC}}\right]^4.
$$

| i | n_i (무차원) |
|---|---:|
| 1 | 1167.0521452767 |
| 2 | -724213.16703206 |
| 3 | -17.073846940092 |
| 4 | 12020.824702470 |
| 5 | -3232555.0322333 |
| 6 | 14.915108613530 |
| 7 | -4823.2657361591 |
| 8 | 405113.40542057 |
| 9 | -0.23855557567849 |
| 10 | 650.17534844798 |

공식 적용 범위 273.15–647.096 K(273.15 K까지의 소폭 연장을 공식이 허용). 수치 검증: https://mail.iapws.org/relguide/IF97-Rev.pdf §8.1, Tables 34–35.

| T K | Table 35 p MPa | 직접 계산 p MPa | 상대 차이 |
|---:|---:|---:|---:|
| 300 | 0.00353658941 | 0.003536589413013 | 8.52×10⁻¹⁰ |
| 500 | 2.63889776 | 2.638897756273 | 1.41×10⁻⁹ |
| 600 | 12.3443146 | 12.344314578377 | 1.75×10⁻⁹ |

IAPWS-95 Eq.(5–6) 잔여 에너지 구조(정확한 계수 출처 Table 2):

$$
\alpha^r=\sum_{i=1}^{7} n_i\delta^{d_i}\tau^{t_i}
+\sum_{i=8}^{51} n_i\delta^{d_i}\tau^{t_i}e^{-\delta^{c_i}}
+\sum_{i=52}^{54} n_i\delta^{d_i}\tau^{t_i}
e^{-a_i(\delta-e_i)^2-b_i(\tau-g_i)^2}
+\sum_{i=55}^{56}n_i \Delta_i^{b_i}\delta\Psi_i,
$$

$$
\theta_i=1-\tau+A_i[(\delta-1)^2]^{1/(2\beta_i)},\quad
\Delta_i=\theta_i^2+B_i[(\delta-1)^2]^{a_i},\quad
\Psi_i=e^{-C_i(\delta-1)^2-D_i(\tau-1)^2}.
$$

기호는 앞 식과 구별되는 각 항의 무차원 계수/지수이다(공식 표에서는 Gaussian의 a,b,g,e를 α,β,γ,ε로 표기). 이상 기체항도 공식 Table 1 그대로 사용했다. 공식 검증표의 일부 네 상태에서 p,cv,w,s 각각 계산 후 출판된 반올림 수치와 비교했다. 출처 https://mail.iapws.org/relguide/IAPWS95-2018.pdf Table 7.

| T K | ρ kg/m³ | p MPa(계산) | cv kJ/(kg K) | w m/s | s kJ/(kg K) | 네 물성 최대 상대차 |
|---:|---:|---:|---:|---:|---:|---:|
| 300 | 996.556 | 0.0992418352 | 4.13018112 | 1501.51914 | 0.393062643 | 1.28×10⁻⁹ |
| 500 | 0.435 | 0.0999679423 | 1.50817541 | 548.314253 | 7.94488271 | 2.59×10⁻⁹ |
| 647 | 358 | 22.03847557 | 6.18315728 | 252.14507827 | 4.32092307 | 1.33×10⁻⁹ |
| 900 | 52.615 | 20.00006904 | 1.93510526 | 698.44567384 | 6.59070225 | 2.52×10⁻⁹ |

표의 수치는 계산을 표시 정밀도로 반올림한 값. 이는 코드의 일부 공식 재현 verification이며 모델 오차 10⁻⁹ 또는 실험 정확도 10⁻⁹라는 주장이 아니다. 원공식 및 테스트표의 다른 점은 전체 회귀 테스트에서 추가할 것.

### 6.3 격자, guard 및 근찾기 재현 절차

고정 절대 격자 11×6=66점:

- T [K] = [260, 300, 373.15, 600, 646, 647.076, 647.096, 647.2, 650, 653, 1300].
- p [MPa] = [0.1, 1, 10, 22.064, 25, 1100].

추가 포화 상대압 격자 4×5=20점:

- T [K]=[300, 373.15, 600, 646].
- p = p_sat,IF97(T) × [0.99, 0.9999999, 1, 1.0000001, 1.01].

총 86개의 상태점, 이외 공식 검증점 및 오류 주입은 별도 분모이다.

실험에서 정한 조건은 다음 순서이다.

1. 273.16≤T≤1273 K 및 0<p≤1000 MPa만 통과. 이번 압력 격자는 안정 액체의 고압 동결선 부근을 다루지 않는다. 실제 IAPWS-95 안정영역은 녹는선까지이며 이 보수적 하한은 그 전체 범위와 동일하지 않다. 실험 격자 최대 내부 압력은 25 MPa이다.
2. |T−647.096|≤5 K 및 |p/22.064 MPa−1|≤0.02이면 CRITICAL 거부. 이는 사전 선택한 보수적 T,p 구역이며 IAPWS의 실제 밀도 기반 위험 구역을 완전히 포함한다는 보장이 없다. 실제 운영은 밀도 기준 및 민감도도 적용해야 한다.
3. T<Tc이고 |p/p_sat,IF97−1|≤0.001이면 SAT_AMBIGUOUS 거부. IF97 포화식과 IAPWS-95 EOS를 혼용한 실험 guard이므로 실제 엔진에서는 동일 EOS의 VLE로 일치시킨다. 이 상대 0.001은 문헌 보증 오차가 아니며 정밀하게 보증된 포화 경계 대체값도 아니다.
4. 압력 방정식 p(T,ρ)=p_target을 ρ에서 근찾기. ρ 스캔은 geomspace(10⁻⁵,1300,3500)와 linspace(250,400,2401), 321.99999 및 322.00001 kg/m³의 합집합 정렬 후 부호가 바뀌는 구간 탐색. Brent xtol=10⁻¹⁰ kg/m³. T<Tc에서는 포화 아래 최저밀도 근, 위에서는 최고밀도 근을 선택한다. T≥Tc는 부호교차 근이 유일한 경우만 허용. 유체 안정성의 전역 최소 Gibbs 판정이나 모든 근의 존재 보증은 아니다.
5. 양수·유한 확인: ρ,cv,cp,w²,p_ρ>0, 나머지 계산한 EOS 값 유한. 단상 수치 항등식 및 FD 검사.
6. 잔차 p, h, cp 항등식 상대오차 10⁻⁷ 이하 및 FD 두 항 10⁻³ 이하. FD ΔT=0.001 K, Δρ=10⁻⁵ρ. 이 실험에서는 포화에서 1% 떨어진 점 및 광역 격자에 대하여 FD를 사용했고, 임계/포화 거부점은 미분하지 않았다. 운영 시에는 stencil 각각의 정식 domain 검사와 Δ의 단계적 축소를 별도 추가한다.

계산 코드의 핵심 구조를 다음과 같이 재현할 수 있다(공식 계수 배열은 위 Tables 1–2의 전체 수치 사용). 아래는 실험 알고리즘을 기록한 의사코드이며 프로젝트에 커밋한 실행 스크립트가 아니다.

~~~python
# all SI; jax_enable_x64=True
R, Tc, pc, rhoc = 461.51805, 647.096, 22.064e6, 322.0
# alpha0, alphar = IAPWS95 Eq(5), Eq(6), all coefficients from Tables 1,2
# grad/hessian of alpha0, alphar with respect to [delta,tau]
# state(T,rho) -> p,u,h,s,cv,cp,w2,p_rho,p_T using §2.1
for T, p in fixed_grid + saturation_relative_grid:
    if not (273.16 <= T <= 1273 and 0 < p <= 1e9):
        record("RANGE"); continue
    if abs(T-Tc) <= 5 and abs(p/pc-1) <= .02:
        record("CRITICAL"); continue
    if T < Tc and abs(p/psat_IF97(T)-1) <= .001:
        record("SAT_AMBIGUOUS"); continue
    rho = brent_selected_branch(T,p)
    pp,u,h,s,cv,cp,w2,pr,pt = state(T,rho)
    if not finite_all(pp,u,h,s,cv,cp,w2,pr,pt) or min(rho,cv,cp,w2,pr)<=0:
        record("PHYSICAL"); continue
    dr, dt = 1e-5*rho, 1e-3
    prfd = (P(T,rho+dr)-P(T,rho-dr))/(2*dr)
    cpfd = (H(T+dt,rho_at(T+dt,p))-H(T-dt,rho_at(T-dt,p)))/(2*dt)
    residuals = [
        abs(pp-p)/max(p,1),
        abs(h-u-p/rho)/max(abs(h-u),1),
        abs(cp-cv-T*pt**2/(rho*rho*pr))/max(abs(cp),1),
        abs(pr-prfd)/max(abs(pr),1),
        abs(cp-cpfd)/max(abs(cp),1),
    ]
    if max(residuals[:3])>1e-7 or max(residuals[3:])>1e-3:
        record("DERIVATIVE"); continue
    record(phase_label, rho, cp, residuals)
~~~

위 max의 1은 해당 물성의 SI 단위에서 정한 수치 바닥값, 즉 1 Pa, 1 J/kg, 1 J/(kg K), 또는 1 Pa/(kg/m³) 등이다. 이 실험은 동일 EOS를 두 형태로 계산해 내부 일관성을 확인한 것이므로 독립 물성모델 비교는 아니다.

### 6.4 실행 결과: 절대 격자 66점

L=안정 액상으로 분류해 허용; V=기상으로 분류해 허용; S=T≥Tc에서 허용된 단상(모든 S가 p>pc인 초임계 유체는 아님); C=임계 guard 거부; R=범위 거부; A=포화 모호 거부. C는 A보다 우선한다.

| T [K] | 0.1 MPa | 1 MPa | 10 MPa | 22.064 MPa | 25 MPa | 1100 MPa |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 260 | R | R | R | R | R | R |
| 300 | L | L | L | L | L | R |
| 373.15 | V | L | L | L | L | R |
| 600 | V | V | V | L | L | R |
| 646 | V | V | V | C | L | R |
| 647.076 | V | V | V | C | L | R |
| 647.096 | S | S | S | C | S | R |
| 647.2 | S | S | S | C | S | R |
| 650 | S | S | S | C | S | R |
| 653 | S | S | S | S | S | R |
| 1300 | R | R | R | R | R | R |

### 6.5 실행 결과: 포화 상대압 격자 20점

| T K | p_sat,IF97 MPa | 0.99 | 0.9999999 | 1.0 | 1.0000001 | 1.01 |
|---:|---:|:---:|:---:|:---:|:---:|:---:|
| 300 | 0.003536589413 | V | A | A | A | L |
| 373.15 | 0.101417977921 | V | A | A | A | L |
| 600 | 12.344314578377 | V | A | A | A | L |
| 646 | 21.773833727631 | V | C | C | C | C |

상경계 ±1% 일부 수치:

| T K | p/p_sat | ρ kg/m³ | cp J/(kg K) | 판정 |
|---:|---:|---:|---:|---|
| 300 | 0.99 | 0.02533175 | 1913.231 | V |
| 300 | 1.01 | 996.51304 | 4180.912 | L |
| 373.15 | 0.99 | 0.59208966 | 2077.587 | V |
| 373.15 | 1.01 | 958.34953 | 4215.671 | L |
| 600 | 0.99 | 71.24223 | 8763.903 | V |
| 600 | 1.01 | 649.90872 | 6933.090 | L |
| 646 | 0.99 | 199.18999 | 60089.980 | V |
| 646 | 1.01 | — | — | C |

646 K, 0.99 p_sat에서 cp가 크지만 양수 및 해당 실험의 잔차를 통과했다. 이는 그 물성의 독립적 임계 정확도를 보증하지 않는다. 실제 응용에서 해당 상태의 미분 불확실성 및 강건성을 따로 심사해야 한다.

### 6.6 전체 집계와 불량 데이터 주입

| 판정 | 상태점 수 | 전체 86개 중 |
|---|---:|---:|
| 허용 액상 | 16 | 16/86 |
| 허용 기상 | 14 | 14/86 |
| 허용 T≥Tc 단상 | 17 | 17/86 |
| 범위 거부 | 21 | 21/86 |
| 임계 guard 거부 | 9 | 9/86 |
| 포화 모호 거부 | 9 | 9/86 |
| 자연 발생 물리/수치 잔차 거부 | 0 | 0/86 |
| 합계 허용/거부 | 47 / 39 | 47/86 및 39/86 |

허용 47점의 최대 정규화 잔차:

| 검사 | 최대값 | 실험 허용치 |
|---|---:|---:|
| EOS 압력 재현 | 9.62×10⁻¹⁰ | 1×10⁻⁷ |
| h−u−p/ρ | 9.63×10⁻¹⁰ | 1×10⁻⁷ |
| cp−cv 항등식 | 4.15×10⁻¹⁶ | 1×10⁻⁷ |
| p_ρ AD vs FD | 1.16×10⁻⁹ | 1×10⁻³ |
| cp AD vs FD | 1.81×10⁻⁷ | 1×10⁻³ |

오류 주입 2건(86점에 미포함), 기준 상태 T=300 K, p=0.1 MPa에서 실행:

| 주입 | 실제 판정 | 증거 |
|---|---|---|
| cp를 −abs(cp)로 변조 | PHYSICAL 거부 | 양수 검사에서 실패 |
| cp를 원래 값의 1.2배로 변조 | DERIVATIVE 거부 | cp 항등식 상대잔차 0.1666666667, FD 상대잔차 0.1666666667 |

이 시험은 판정기의 의도적 결함 검출을 보인 것이지 CoolProp에 동일 결함이 실제 존재한다는 결과가 아니다. 원래 단상 적분을 실행했거나 실제 센서로 물성을 검증했다는 결과도 아니다. h 계산이 정의상 u+p/ρ를 사용하므로 그 항등식 검사는 서로 독립적인 구현 검증이 아니라 bookkeeping 검사에 가깝다.

### 6.7 양수지만 거부해야 하는 액체 점도 반례

§3.4의 IAPWS SR6-08(2011) 계수로 0.1 MPa에서 계산했다. 무조건 수치 평가한 값을 보여주는 의도적 실험이다. 출처 https://iapws.org/relguide/LiquidWater.pdf §3.

| T K | 무조건 계산한 μ Pa s | 안정 평형 액체로의 조회 판정 |
|---:|---:|---|
| 253.15 | 0.004391755894 | 거부: 과냉각 액체용 수치; 안정 고체 범위 |
| 260 | 0.003058360751 | 거부: 동일 이유 |
| 273.16 | 0.001791158327 | 허용 |
| 300 | 0.000853720030 | 허용 |
| 372.76 | 0.000282737936 | 포화 guard로 거부/추가 정보 요구 |
| 373.15 | 0.000281581063 | 거부: 실제 평형상은 증기, 식은 액체 |
| 383.15 | 0.000254591030 | 거부: 식의 T 상한 안이라도 평형상 불일치 |
| 400 | 0.000218526048 | 거부: 온도 외삽 및 상 불일치 |
| 647.096 | 0.000066522653 | 거부: 온도 외삽 및 상 불일치 |

마지막 여러 값이 모두 양수이고 유한한 것이 핵심이다. 따라서 positivity 검사가 유효 범위/상 검사를 대체할 수 없다는 직접 계산 사례이다. 0.1 MPa 물의 포화 경계는 공식이 약 372.76 K로 설명한다. 프로젝트의 단상 순환 펌프/건조 루프에서 상경계를 무시하면 이런 액체 수치를 기체에 넘길 수 있다.

### 6.8 실제 CoolProp/REFPROP/공통 엔진에서 남은 시험

이번에 실행하지 못한 유체와 백엔드에 대해 다음을 **사전 계약 후보**로 제시한다(값은 문헌이 추천한 운전 설정이 아니라 검증을 위한 제안 격자).

| 대상 | 사전 고정 시험점 | 기대 판정 |
|---|---|---|
| 물 CoolProp HEOS, IF97, REFPROP | §6.3의 86점 및 포화 Q=0,0.5,1, p,h 역산, 음수/비정상 입력 | 참조 영역/정책에 맞는 reject/accept; IF97과 HEOS의 고온 범위가 다름을 확인; 일반 단상 cp 등의 Q=0.5 요청 거부 |
| N₂ | T K=[60,80,120,126.182,126.192,126.202,130,300,1000,1100]; p MPa=[0.01,0.1,1,3.3958,4,30,2200,2300]; T=[80,120,126.182]의 포화 상대압 추가 | 녹는/승화선·상·고온/고압·임계 불확실성 검사; 1000 K 초과 원식 기준 기본 거부, 라이브러리 성공 여부와 무관 |
| CO₂ | T K=[200,216.592,250,300,304.1182,304.1282,304.1382,310,523,1100,1200]; p MPa=[0.1,0.518,1,7.377298,8,30,800,900]; T=[250,300,304.1182] 포화 상대압 추가 | 삼중점 이하 고체/승화·상경계·임계·압력범위 검사; 수송식 범위도 개별 검사 |
| N₂/O₂/Ar 혼합 | 몰분율 [0.78,0.21,0.01]은 실제 공기 정밀 정의가 아닌 시험 조성; T K=[65,80,100,120,132,140,300]; p MPa=[0.1,0.5,1,3.8,10,100]; bubble/dew 앞뒤 별도 | 조성 기준, 실제 phase envelope, TPD, 품질·성분수지 검사 |
| 습공기 | T K=[273.15,293.15,333.15,373.15]; p MPa=[0.05,0.1,0.2]; φ=[0,0.5,0.999,1,1.001,1.1] | 이슬점/포화/착상, 실제 물분압≤총압, 과포화 거부 또는 명시적 응축 모델 |
| 글리콜 INCOMP | T,농도의 해당 모델 Tmin/Tmax 및 xmin/xmax 안/밖, 각 농도의 동결선 근처 | 미지원 범위/상 거부, 질량과 체적 분율 혼동 탐지 |
| FMU/실제 엔진 | 두 상관식·기준이 다른 부품 연결, 상경계 통과의 저장/복원, 동적 공급·응축·재시도 | 오류가 경계 이벤트/후보 거부로 전달, 재생 결과 동일, 이전 값 무단 fallback 없음 |

격자 기준점 출처: https://coolprop.org/fluid_properties/fluids/Nitrogen.html ; https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html ; https://coolprop.org/fluid_properties/Mixtures.html ; https://coolprop.org/fluid_properties/HumidAir.html ; https://coolprop.org/fluid_properties/Incompressibles.html ; https://fmi-standard.org/docs/3.0.2/ . 정확한 라이브러리 버전의 raw 결과/예외·실패점 수: not found(미실행). 실제 배포판·REFPROP 라이선스를 확보한 뒤 동일 격자를 고정하여 전체 실행해야 한다.

실행용 백엔드 연결 예(미실행, 실험 설계):

~~~python
import CoolProp.CoolProp as CP
import CoolProp
from CoolProp import AbstractState
CP.set_config_bool(CP.DONT_CHECK_PROPERTY_LIMITS, False)
print(CoolProp.__version__, CP.get_global_param_string("gitrevision"))
st = AbstractState("HEOS", "Water")
st.update(CP.PT_INPUTS, p_pa, t_k)
phase = st.phase()
rho, cp, cv = st.rhomass(), st.cpmass(), st.cvmass()
pr = st.first_partial_deriv(CP.iP, CP.iDmass, CP.iT)
# Only evaluate single-phase derivatives after the guard.
# Run the same pre-/post-domain checks for IF97 and REFPROP.
# Pure-fluid saturation endpoints:
h_l = CP.PropsSI("H", "T", t_sat, "Q", 0, "Water")
h_v = CP.PropsSI("H", "T", t_sat, "Q", 1, "Water")
~~~

실제 구현에서는 주석의 검사 지점을 단상 물성 호출보다 앞에 두고, 예외/경고/버전별 지원 여부를 기록한다. 출처 https://coolprop.org/coolprop/HighLevelAPI.html ; https://coolprop.org/coolprop/LowLevelAPI.html ; https://coolprop.org/coolprop/Configuration.html . 임계점에서 정확히 Q=0 또는 1을 일반적인 두 상 상태로 간주하지 않는다.

## 7. 검증 계약, 불확실성 및 개발 적용

### 7.1 합격 기준은 사용 목적에 종속되어야 함

제안 지표:

$$
\mathrm{UnsafeAcceptRate}=
\frac{\#(\mathrm{expected\ reject}\land\mathrm{accepted})}{\#\mathrm{expected\ reject}},\quad
\mathrm{FalseRejectRate}=
\frac{\#(\mathrm{expected\ accept}\land\mathrm{rejected})}{\#\mathrm{expected\ accept}} .
$$

거부가 예상된 상태에 대해 UnsafeAcceptRate=0을 회귀 테스트 합격 조건으로 권고한다. 단, 기대 라벨은 독립 검증된 상경계/물성 계약에서 가져와야 한다. §6의 39점은 동일 설계 guard에 따라 분류했으므로 모델의 보편적 false reject/unsafe accept 통계로 사용하지 않는다.

실험 물성치 y_i와 예측 ŷ_i가 있을 때 절대오차, bias, RMSE 및 상대오차를 함께 보고:

$$
{\rm bias}=\frac1n\sum_{i=1}^n(\hat y_i-y_i),\quad
{\rm RMSE}=\sqrt{\frac1n\sum_{i=1}^n(\hat y_i-y_i)^2}.
$$

각 분모 n은 해당 상/유체/물성의 유효한 독립 비교점 개수이고, 누락/거부점을 제외할 때 수를 공개한다. zero denominator/near-zero 물성에 대해 절대오차 우선. 단상 물성 도함수와 상전이량은 별도 채점. 이러한 지표는 프로젝트 판정 제안이다.

일반 선형 오차전파는 상태 벡터 X=(T,p,z,…)와 모델 Y(X)에서

$$
u_Y^2\simeq J_Y\Sigma_X J_Y^T+u_{\rm model}^2+
u_{\rm interp}^2+u_{\rm numeric}^2
$$

J_Y=∂Y/∂X, Σ_X 입력 공분산, u는 해당 Y 단위. 독립 성분이라는 가정이 있을 때만 뒤 항들을 단순 합산하고, 출판 tolerance를 무단으로 표준편차로 대체하지 않는다. 임계/상경계와 비선형 문제는 분포 전파/Monte Carlo 또는 구간 계산을 고려한다. JCGM 100:2008, §5 및 JCGM 101:2008, https://www.bipm.org/en/committees/jc/jcgm/publications ; IAPWS-95 §6 https://mail.iapws.org/relguide/IAPWS95-2018.pdf

설정값 후보의 온도/잔류 수분 제약에 대해 단일 최적 수치뿐 아니라 불확실성 상·하한, 제약 통과 여부 및 후보의 거부 이유를 출력한다. 아직 독립 검증이 없는 모델은 “검증 완료”로 승격하지 않는다. 프로젝트 실측 기반 tolerance: not found.

### 7.2 구현 단계

| 우선순위 | 도입 작업 | 완료 증거 |
|---|---|---|
| P0 | property-contract 레지스트리 및 fail-closed facade. 모델별 domain, 상, 기준·단위, 버전 해시, 출처 필수 | 미확인 유체/단위/조성/상경계의 테스트가 모두 명시 거부 |
| P0 | IAPWS-95/IF97 경계 및 별도 습공기 서비스, 초기 상태 및 시간변화마다 검사 | 공식 benchmark 재현 + 상별 독립 참조 검증 + 실제 FMU 연결 결과 |
| P0 | backend 오류/경고/NaN/Inf/sentinel/부호/잔차, phase mismatch 및 out-of-range 검사 | 의도적 결함과 실제 경계 테스트, silent extrapolation 건수 0 |
| P1 | 단상/2상/임계 영역별 미분 가능성, 포화 끝점/품질/혼합 포락선 | (T,p)→(p,h)→원상태 round-trip 및 성분·에너지 잔차 |
| P1 | 성능 최적화: 동일 상 내부만 table/caching, 공식 EOS와 holdout 비교 | 보간 오차·미분 잔차·경계 교차 검사, fallback 사유 기록 |
| P1 | 물성 선택/허용범위/불확실성 기준과 저장 복원 연동 | restore 후 동일 상태 및 동일 거부 이력; 버전 변경 시 불일치 검출 |
| P2 | 독립 물성 측정 및 공정 검증 | 사전 허용치와 계측 방법, 교정/검증 분리, holdout 결과 및 실패점 |

이 작업 우선순위는 사용자 승인 전 제안이다. P0는 상변화 수치의 무단 외삽을 제거하는 최소 기반이다. P1/P2의 별도 검증 없이 자체 성숙도 점수에 가점을 산정하지 않는다.

## 8. 한계, 미확인 사항 및 출처 상태

- 실제 CoolProp/REFPROP/Modelica 엔진 설치 및 호출 스윕: not found(미실행). 물에 대한 IAPWS 원식 수치 재현만 직접 실행했다.
- 실제 공정 유체·농도·온도/압력 계측 불확실성 및 공통 엔진의 사용 목적별 사전 허용 오차: not found.
- 물 IAPWS 공식의 전체 불확실성 그림을 기계 판독 가능한 영역 데이터로 전환한 결과: not found. 공식 PDF 텍스트로 §5–7 및 Table 1–3, 7 등을 열람했으나 해당 PDF의 페이지 이미지 요청 일부는 cache miss로 실패했다. 질소·공기 원논문의 첫 페이지 PDF 이미지는 확인했다. 따라서 불확실성 그림의 정확한 다각형 좌표를 추정하지 않았다.
- CoolProp 2014 및 REFPROP 2022 원논문의 PMC 페이지 직접 열기는 브라우저 확인 화면에 걸렸다. 공식 인용/DOI·출판 초록·API와 NIST 문서로 교차 확인했다. CO₂ 1996 원논문 출판사 페이지도 직접 열기 일부 실패하여 출판 초록, 공개 원논문 사본 검색 내용, NIST 공저 열전도 논문으로 범위 확인. 모든 논문의 전체 본문 열람을 완료했다는 주장은 하지 않는다.
- 물성별, 상별, 온도압력 전 영역에 대해 동일한 불확실성 숫자: not found; 본문에 명시한 수치와 적용 구간만 사용. 유료 자료, REFPROP의 계약 전문·대량 재배포 권한, 특정 실제 혼합물 interaction parameter 보증: not found.
- 물의 스윕에는 고압 동결선, 전 범위 준안정, 임계점을 포함하는 정확한 full-EOS VLE, Q 기반 2상 물성 검사, mixture TPD·다상 수송·반응·희박 기체 실험을 넣지 않았다. IAPWS-95 + IF97 포화식 조합은 실험용이며 최종 동일 EOS 기준으로 변경해야 한다.
- 이번 실행의 10⁻⁷/10⁻³ 잔차, 포화 상대 guard 0.001, 임계 온도/압력 guard는 연구자가 임시 결정한 테스트 조건이다. 공식 권장 허용 오차 또는 프로젝트 승인 조건이 아니며 물성 자체의 물리 정확도와 독립이다.
- 기존 공통 물리 엔진의 소스 파일은 수정하지 않았고 별도 제품 구현·독립 정확도 합격을 주장하지 않는다.

## 9. 핵심 권고 → 근거 URL

| 우리 공통 엔진의 권고 | 뒷받침하는 1차/공식 출처 |
|---|---|
| 유체·조성·독립 상태쌍·상·단위·기준·유효 범위 및 버전 해시를 계산 전 고정 | https://coolprop.org/coolprop/HighLevelAPI.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html |
| EOS와 각 수송계수의 유효 영역 교집합을 적용하고 조용한 외삽 금지 | https://mail.iapws.org/relguide/IAPWS95-2018.pdf ; https://iapws.org/relguide/LiquidWater.pdf ; https://www.nist.gov/publications/new-international-formulation-viscosity-h2o |
| 순수 포화 T,p만으로 혼합 품질 결정 금지, p,h 또는 명시 품질 및 별도 2상 모델 | https://coolprop.org/coolprop/HighLevelAPI.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html ; https://mail.iapws.org/relguide/IF97-Rev.pdf |
| 혼합물은 bubble/dew 및 TPD/성분 fugacity flash, 미확인 BIP 자동 사용 금지 | https://doi.org/10.1016/0378-3812(82)85001-2 ; https://doi.org/10.1016/0378-3812(82)85002-4 ; https://coolprop.org/fluid_properties/Mixtures.html |
| cp,cv,음속,압축성,수송물성 부호와 미분 일관성을 같은 상에서 검사하고 임계 위험은 별도 차단 | https://mail.iapws.org/relguide/IAPWS95-2018.pdf ; https://coolprop.org/coolprop/LowLevelAPI.html |
| 물/질소/CO₂/공기 등의 출판 유효 범위 및 불확실성 맵을 Tmax와 구별 | https://mail.iapws.org/relguide/IAPWS95-2018.pdf ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=907386 ; https://doi.org/10.1063/1.555991 ; https://trc.nist.gov/refprop/Documents/Air.pdf |
| 습공기와 액체 물을 별개로 모델링하고 응축/잠열·습도비 기준 관리 | https://doi.org/10.1080/10789669.2009.10390874 ; https://coolprop.org/fluid_properties/HumidAir.html |
| CoolProp MIT 기반을 우선, REFPROP은 적법한 별도 라이선스의 참조 및 비교 백엔드 | https://github.com/CoolProp/CoolProp/blob/master/LICENSE ; https://www.nist.gov/srd/refprop ; https://github.com/usnistgov/REFPROP-wrappers ; https://webbook.nist.gov/chemistry/fluid/ |
| 상태 저장/복원에 기준·조성·상·백엔드 능력과 오류 이력을 포함, 재현 시험 | https://fmi-standard.org/docs/3.0.2/ ; https://coolprop.org/coolprop/LowLevelAPI.html |
| 물성 검증과 독립 실험 검증, 수치 잔차와 불확실성을 별도 통과 관문으로 운영 | https://mail.iapws.org/relguide/IAPWS95-2018.pdf §§6–7 ; https://doi.org/10.1021/acs.iecr.2c01427 ; https://www.bipm.org/en/committees/jc/jcgm/publications |
