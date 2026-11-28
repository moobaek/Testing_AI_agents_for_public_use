---
id: X040-webgpt-critic
question_id: X040
domain: common-engine
source: webgpt-critic
title: 물성치 외삽과 상변화 경계
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #17 — 물성치 표가 적용 범위를 벗어났는데도 그럴듯한 온도와 압력 결과를 내는 문제를 막기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X040 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X040 반대 증거 연구 — 물성 조회의 성공은 언제 거짓 성공인가?

조사일: 2026-11-28. Deep Research를 사용하지 않았다. 일반 웹 검색, 공식 자료 및 논문 열람, 공개 개발 이슈의 원문 확인, 별도 축약 EOS 수치 실험을 수행했다.

## 0. 결론 및 기존 조사와의 차이

**가장 위험한 실패는 예외가 발생하는 것이 아니라, 계산 가능한 숫자와 작은 잔차를 가지고 잘못된 상·조성·열역학 상태를 성공으로 게시하는 것이다.** 상경계를 건너 동일한 단상 물성식을 자동 외삽하는 동작은 거부해야 한다. 그러나 모든 상경계 근접점과 모든 외삽을 무조건 막는 것도 올바른 물리 정책은 아니다. 과냉각, 승인된 준안정 증기, 실험으로 검증된 상내 제한 외삽, 명시적 평형 flash는 다른 모델 계약을 사용해야 한다. 판단의 대상은 라이브러리 전체가 아니라 **유체 × 조성 × 상 × 입력쌍 × 요청 물성 × 모델 버전 × 사용 목적**이다.

기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X040/webgpt.md (master에서 읽음, blob SHA 93b8100c6b332375b17c5a0633402fab13873832). 기존 조사의 IAPWS-95/IF97 물 86점 계산(47 허용, 39 거부), 물 점도 외삽 반례, 물성 계약 및 혼합물 평형 정리는 반복하지 않는다. 특히 47점의 낮은 내부 잔차는 독립 실험 정확도를 뜻하지 않으며, 이미 경계 guard로 제거한 점에서의 자연 발생 오답을 검출한 것도 아니다. 본 보고서의 차별점은 다음과 같다.

| 새로 확인한 반대 근거 | 기존 설계에 대한 의미 |
|---|---|
| Bell, Lemmon & Harvey (2023), 실제 다항 EOS의 임계 위치 불일치와 스케일링 이상 | 메타데이터의 임계점과 EOS가 계산하는 임계점이 일치하는지 확인해야 함. https://doi.org/10.1007/s10765-023-03261-8 |
| Lemmon, Harvey & Hellmann (2026), CO₂ 기준 EOS의 임계 부근 미분 이상, 대체 EOS에도 남은 한계 | 기준 EOS 자체도 오답 가능. https://doi.org/10.6028/NIST.IR.8608 |
| Bell & Deiters (2020), GERG의 비물리적 혼합물 임계선 | 순수 성분의 높은 정확도가 혼합물의 안정성/상경계 정확도를 보장하지 않음. https://doi.org/10.1007/s10765-020-02743-3 |
| CoolProp 개발 이슈, 실제 재현 코드와 버전별 결과 | 입력쌍, 호출 순서, solver fallback, 수송물성까지 회귀 시험해야 함. https://github.com/CoolProp/CoolProp/issues/3394 ; https://github.com/CoolProp/CoolProp/issues/3585 ; https://github.com/CoolProp/CoolProp/issues/3468 |
| Marcilla 등 (2013), 실험 VLE의 일관성 테스트를 통과한 이상 자료 | 실험 데이터나 일관성 시험도 단독 정답지가 아님. https://doi.org/10.1021/ie401646j |
| 본 조사에서 실행한 68점 reduced van der Waals EOS 격자 | 14개 상태에서 국소 안정하고 압력 잔차도 작은 비평형 근이 존재한다. 실제 물/CO₂ 정밀 모델의 오류율은 아님. §6 |

### 0.1 범위와 증거 등급

사용자가 제공한 공통 엔진의 검증 범위 및 성숙도는 프로젝트 진술이다. 2026-11-23 감사 기준 자체 성숙도 65/100, 불확실성/실측 피드백 4/10, 승인된 독립 실험 정확도 없음. 구조화 입력·CAD에서 모델을 선택하여 FMI/Modelica 및 자체 축약 모델을 조합한다. 실제 사용 유체/조성/허용 오차의 공개 URL: not found. 일반 조사와 같은 후보 유체인 물/수증기, N₂, 건조 공기, 습공기, CO₂, 글리콜 용액을 기본으로 하고 냉매는 공개 반례용 시험종으로 추가한다. 반응성 혼합물, 고체, 플라스마, 나노공극 계면의 비평형, cavitation 및 희박기체 문제를 단일 평형 EOS로 설명한다고 가정하지 않는다.

- **확립:** 열역학의 국소 안정 조건, 평형 Gibbs 최소 원리, 질량·성분수지, 동일 단상 내부에서의 Maxwell 항등식.
- **보고된 실패:** 논문/공식 보고서의 저자들이 제시한 반례, 개발자/사용자가 공개 이슈에서 버전과 재현 코드를 명시한 소프트웨어 실패. 후자는 동료심사된 실험이나 본 조사에서 재현한 결과와 구별한다.
- **조건부·논쟁:** 임계 영역에서 모델의 이론적 극한과 실용 정확도, 비평형 과냉각 가능성, VLE 실험자료의 일관성 판정, 제한된 외삽의 인정 여부.
- **제안:** 프로젝트 판정 관문, 수치 허용치, 시험 범위. 사용자 승인 또는 독립 계측으로 확정되지 않았다.

## 1. 실패 유형 A — 식별 및 상태가 불완전한데 솔버가 수치를 돌려준다

### 1.1 입력 필드의 존재와 유효성은 다르다

| 잘못된 전제 | 실제 함정 | 거부/보완 조건 |
|---|---|---|
| 유체 이름 하나면 충분 | Air 의사순수 모델, N₂/O₂/Ar 조성이 지정된 혼합 모델, 습공기는 상경계·조성 해석이 다르다. | 물질 식별자와 모델 종류를 분리하고 조성을 명시. https://coolprop.org/fluid_properties/Mixtures.html ; https://coolprop.org/fluid_properties/HumidAir.html |
| 상태쌍이면 해가 유일 | 포화 H,Q 또는 밀도,Q의 역함수가 다가일 수 있다. | 근 후보 개수 및 허용 branch 명시. https://coolprop.org/coolprop/LowLevelAPI.html#disambiguating-multiple-saturation-roots |
| 사용자 상 지정은 정답 | 잘못 강제한 상은 잘못된 물성이나 예외를 만들 수 있다. | 상 선언을 검증된 전제와 구분. https://coolprop.org/coolprop/LowLevelAPI.html |
| 라이브러리 단위 플래그가 조성 기준도 결정 | REFPROP 입력 조성과 출력 질량/몰 단위는 별개 설정일 수 있다. | 질량/몰/건공기 기준 및 절대압력 검증. https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html |
| 기준 변경 API가 성공하면 실제 적용 | CoolProp #3555에서 REFPROP 참조 기준 오류와 유체 식별 처리의 누락이 보고되었다. | 실제 기준점의 h,s를 재평가하고 검증. https://github.com/CoolProp/CoolProp/issues/3555 |
| 단상 압력 손실 모델에 액체 물성만 넣으면 된다 | 비압축액 모델의 온도·농도 범위는 동결과 기화의 존재를 없애지 않는다. | 동결선, bubble/증기압, 용액 조성 및 유효 물성별 검사. https://coolprop.org/fluid_properties/Incompressibles.html |

특히 아래 상태쌍은 열역학적 자유도 숫자만 세어서 유일하다고 판정하면 안 된다. CoolProp의 공식 저수준 API 문서와 개발 이슈 #2834(2026)는 포화증기 엔탈피가 물의 경우 약 540 K에서 최대가 되므로 일정 h와 Q=1에서 둘 이상의 온도근이 나타날 수 있음을 명시한다. 포화액 밀도와 Q=0도 물(약 4°C), 중수(약 11°C)에서 다가이다. 기본 호출의 선택은 구현에 의존할 수 있고, 온도 힌트를 이용한 branch 선택 기능은 별도로 문서화되어 있다. https://coolprop.org/coolprop/LowLevelAPI.html#disambiguating-multiple-saturation-roots ; https://github.com/CoolProp/CoolProp/issues/2834

수학적으로 입력 맵을 $F:\mathcal S\to\mathbb R^2$라 하면, 요청값 y에서 허용 상태 집합은 다음이다.

$$
\mathcal R(y)=\{s\in\mathcal S_{\rm admissible}:F(s)=y\}.
$$

단일 숫자 반환은 $|\mathcal R|=1$을 증명하지 않는다. $|\mathcal R|=0$이면 상태 없음, $|\mathcal R|>1$이고 필요한 물성이나 제약 결과가 근에 따라 다르면 모호 상태로 거부한다. 단일 근을 추적하는 데 이전 시점의 물리적으로 연속된 경로가 이용될 수 있으나, solver 초기값만으로 이를 증명하지 않는다. 이 판정은 위 API 반례에서 도출한 설계 권고이다.

### 1.2 참조 기준과 오류 전파

CoolProp 이슈 #3555(2026-11-11, open, 개발자 보고): REFPROP 참조 상태 경로에서 SETREF의 오류 결과가 검사되지 않고, 추출한 유체 이름이 실제 호출 설정에 반영되지 않을 수 있다는 코드 리뷰 지적이다. 결함의 모든 버전별 재현: not found. https://github.com/CoolProp/CoolProp/issues/3555 ; 코드 지점 https://github.com/CoolProp/CoolProp/blob/22cee301/src/CoolProp.cpp#L1001-L1033

에너지 수지에 대해 같은 물리 상태에서 공급자별 엔탈피 차이가 기준 상수 $C_i$ [J/kg]만큼 있다고 하자. 경계를 지나는 질량유량 $\dot m_i$ [kg/s]가 서로 다른 기준을 갖는 경우, 부정합에 따른 수지 오차는 (정의에서 유도)

$$
\dot E_{\rm offset}=\sum_{\rm in}\dot m_i C_i-\sum_{\rm out}\dot m_i C_i\quad[\mathrm W].
$$

동일 조성·동일 기준의 정상 유량에서 상수는 상쇄될 수 있으므로 음의 엔탈피 자체를 일률적으로 거부해서는 안 된다. 하지만 서로 다른 기준, 증발/응축의 상별 독립 초기화, 반응열 기준의 혼합 또는 비정상 축적항을 누락하면 상쇄를 보장할 수 없다. 참조 기준 변경의 물리적 의미 및 지원 API: https://coolprop.org/coolprop/HighLevelAPI.html#reference-states ; https://refprop-docs.readthedocs.io/en/latest/DLL/legacy.html .

**권고:** 기준점에서 h,s 값을 실제로 읽어 확인하고, 유체·조성·참조 기준·라이브러리 버전·설정값을 불변 식별자로 저장한다. 런타임에 기준이 바뀌면 같은 캐시를 사용하지 않는다. 절대압력 Pa와 게이지압, K와 °C, J/kg와 J/mol, kg_water/kg_dry_air와 kg_water/kg_moist_air를 별도 타입으로 구현한다. 실제 프로젝트 허용 기준 오프셋 및 단위 혼용 검사 결과: not found.

## 2. 실패 유형 B — 수렴해도 물리적으로 틀린 근

### 2.1 국소 안정성은 필요조건일 뿐이다

질량 기준 Helmholtz 자유에너지 $a(T,v)$ [J/kg], 비체적 $v$ [m³/kg], 절대온도 $T$ [K], 압력 $p$ [Pa]에 대해

$$
p=-a_v,\quad s=-a_T,\quad c_v=-T a_{TT},
\quad g=a+pv.
$$

안정한 균질 단상의 기계적 안정성과 열적 안정성은

$$
p_v|_T<0,\quad c_v>0,\quad
\kappa_T=-\frac1v\left(\frac{\partial v}{\partial p}\right)_T>0,
\quad c_p-c_v=\frac{T v\alpha_p^2}{\kappa_T}\ge0
$$

를 요구한다. $\kappa_T$ [Pa⁻¹], $\alpha_p=(1/v)(\partial v/\partial T)_p$ [K⁻¹], $c_p,c_v$ [J/(kg K)]. 동일 조성, 비임계, 미분 가능한 안정한 단상이라는 가정이 필요하다. 원식의 근거: https://iapws.org/technical-guidance/release/IAPWS-95 ; https://doi.org/10.1007/s10765-023-03261-8 .

그러나 $p(T,v)=p_*$의 여러 근 중 $p_v<0$인 근이 둘이라도 Gibbs 에너지가 낮은 근만 전역 평형 후보이다. 단순 van der Waals 계에서 안정과 준안정 근이 공존하는 것은 Maxwell 구성의 직접 결과이다(수학적 예제 및 §6 실험). 출처: 인도 IIT Bombay 물리학 교육 자료 https://home.phy.iitb.ac.in/~mithun/ph543/vdW_maxwell.html .

혼합물에서는 동일 $T,p$에서 조성까지 최적화한다. 몰 기준 Gibbs 에너지 [J/mol]와 몰 기체상수 $R_u$ [J/(mol K)]를 사용하면, 후보 상 $\alpha$들의 목적함수는

$$
\min_{\beta_\alpha,\mathbf x^\alpha}\sum_\alpha \beta_\alpha g^\alpha(T,p,\mathbf x^\alpha)
\quad\text{s.t.}\quad
\sum_\alpha\beta_\alpha=1,\quad
\sum_\alpha\beta_\alpha x_i^\alpha=z_i .
$$

$\beta_\alpha$는 몰 상분율, $x_i^\alpha,z_i$는 몰분율. Michelsen (1982), Fluid Phase Equilibria 9, 1–19 및 21–40, https://doi.org/10.1016/0378-3812(82)85001-2 ; https://doi.org/10.1016/0378-3812(82)85002-4 . 이미 일반 조사에서 다룬 평형식은 여기서 재전개하지 않는다. 새로 필요한 것은 **근 선택을 반증할 수 있는 검사**이다.

TPD의 한 표현은 다음과 같다. $w$는 시험 조성, $\phi_i$는 fugacity coefficient(무차원).

$$
{\rm TPD}(\mathbf w)=\sum_{i:w_i>0}w_i
\ln\frac{w_i\phi_i(\mathbf w)}{z_i\phi_i(\mathbf z)} .
$$

성분이 없는 조성은 적합한 부분공간에서 처리한다. 음의 값이 존재하면 후보 균질 상태가 불안정하다는 증거이다. 그러나 일부 초기값으로 TPD 음수를 찾지 못했다고 전역 안정성이 증명되지는 않는다. 밀도 근이 잘못되면 fugacity와 TPD까지 틀릴 수 있다. 혼합물의 critical locus도 단순한 순수 유체 임계점 보간이 아니다. Bell & Deiters (2020), Industrial & Engineering Chemistry Research, https://doi.org/10.1021/acs.iecr.0c03667 ; https://www.nist.gov/publications/differential-equations-critical-curves-fluid-mixtures .

**거부 근거:** 불안정 판정 이후 2상 해가 수렴하지 않았는데 단상으로 fallback하면 안 된다. 단일상 또는 다상 후보가 불안정한 branch인지, 상별 조성과 전체 조성이 일치하는지, 다른 초기값이 더 낮은 Gibbs 에너지의 근을 찾는지 검사한다. 다액상 등 미지원 가능성이 있을 경우 VLE만으로 억지 확정하지 않는다.

### 2.2 실제 기준 EOS도 내부에서 비물리적 형태를 갖는다

Bell & Deiters (2020), International Journal of Thermophysics 41, 논문 *Unphysical Critical Curves of Binary Mixtures Predicted with GERG Models*, https://doi.org/10.1007/s10765-020-02743-3 ; https://www.nist.gov/publications/unphysical-critical-curves-binary-mixtures-predicted-gerg-models . 비대칭 이성분(메탄+펜탄 이상 알칸, 수소 포함 혼합물)에서 GERG가 무거운 성분의 임계온도를 넘는 비물리적인 임계선 최대값과 불가능한 기액평형을 예측할 수 있음을 보고했다. 저자는 순수 물질 임계 이상을 보정하기 위해 사용한 경험항이 혼합물에서 인공 구조를 만든다는 설명을 제시한다. 이 원인은 저자 설명이며 모든 혼합물에 일반화된 입증 결과는 아니다.

반대 방향의 근거도 있다. Bell & Deiters (2020), 위 critical-curve 논문은 대수식 근찾기의 수렴 문제를 피해 미분방정식을 적분하는 방법을 제안했다. 이로써 수렴 실패의 일부는 해석 방법 문제일 수 있다. 그러나 실제 모델의 비물리적 예측을 해법 개선만으로 제거할 수는 없다.

### 2.3 열역학적 일관성 잔차가 놓치는 오류

아래는 본 연구가 권고하는 잔차의 최소 집합이다. 수식은 위 평형/기본 관계에서 유도하였다. $f_i^\alpha$ [Pa], $z,x,y,\beta$ 무차원, $h,u$ [J/kg]. $p_{\rm req}$ [Pa].

| 검사 | 식 | 실패가 의미하는 것 / 주의점 |
|---|---|---|
| 상태 지정 재현 | $r_p=|p-p_{\rm req}|$ [Pa], $r_h=|h-h_{\rm req}|$ [J/kg] | 지정값 불일치. 잔차 0은 유일성/상 안정성 보증 아님 |
| 열역학 회계 | $r_E=|h-u-pv|$ [J/kg] | 단위/기준/내부 구현 오류; h를 이 식으로 계산한다면 독립 검사가 아님 |
| Maxwell | $r_M=|(\partial s/\partial v)_T-(\partial p/\partial T)_v|$ [Pa/K] | 서로 다른 표 보간 또는 도함수 오염. 같은 미분 가능한 단상에서만 |
| 열용량 일관성 | $r_C=|c_p-c_v-Tv\alpha_p^2/\kappa_T|$ [J/(kg K)] | 상이 바뀌거나 $\kappa_T$가 특이할 때는 이 검사 자체를 재정의 |
| 성분수지 | $r_z=\max_i|z_i-(1-\beta)x_i-\beta y_i|$ | 다른 조성의 VLE를 얻은 경우 검출 |
| fugacity | $r_f=\max_{i:f_i^l,f_i^v>0}|\ln(f_i^l/f_i^v)|$ | 국소 화학 평형 위반. 성분수지나 전역 안정성을 대체하지 못함 |
| 순수 포화 | $r_g=|g_l-g_v|$ [J/kg], $r_{\rm Cl}=|dp_s/dT-\Delta h/(T\Delta v)|$ [Pa/K] | 두 상의 서로 다른 근 확인도 필요. 임계 $\Delta v\to0$이면 일반 나눗셈 금지 |
| 전역 안정성 | $g_{\rm candidate}-\min g_{\rm other}$ [J/mol 또는 J/kg] | 비교 가능한 기준/조성에서 더 낮은 자유에너지 근 발견 시 거부 |
| round-trip | $r_T=|T_{\rm back}-T_{\rm start}|$ [K], $r_\rho=|\rho_{\rm back}-\rho_{\rm start}|$ [kg/m³] | 다가 입력쌍은 같은 branch일 때만 적용; 상태의 전체 벡터/상/조성도 확인 |

기본 관계: https://iapws.org/technical-guidance/release/IAPWS-95 ; 혼합물 안정성: https://doi.org/10.1016/0378-3812(82)85001-2 ; 표 보간 일관성: Swesty (1996), Journal of Computational Physics 127(1), 118–127, https://doi.org/10.1006/jcph.1996.0162 ; 실제 r_z 실패: https://github.com/CoolProp/CoolProp/issues/3585 ; 실제 round-trip 실패: https://github.com/CoolProp/CoolProp/issues/3342 .

물리 부호 검사는 요청 모델의 물리량 종류를 알아야 한다. 절대온도, 안정한 정상 유체의 밀도, 유효한 정상 단상 수송식의 점도/열전도율, 비임계 안정 단상의 $c_v,c_p,w^2,\kappa_T$에 대한 양수 조건을 두되, 음의 h,u,s(기준 의존), 열팽창계수 $\alpha_p$(물의 밀도 최대점 부근), 상대압, 또는 별도의 인장 준안정 액체를 같은 규칙으로 거부하지 않는다. $w$는 음속 [m/s]. 임계점에서 압축성은 발산할 수 있으므로 단순 finite 검사로 모든 임계 관련 물리 상태를 없애는 것은 잘못이다. 일반 단상 반환 계약에서 그 물성의 유한한 사용이 필요하다면 해당 요청을 거부하는 것이다. 근거: https://doi.org/10.1007/s10765-023-03261-8 ; https://iapws.org/technical-guidance/release/Supercooled ; https://coolprop.org/coolprop/HighLevelAPI.html .

### 2.4 임계점: 작은 압력 잔차는 큰 밀도 오차와 양립한다

Bell, Lemmon & Harvey (2023), International Journal of Thermophysics 44:158, *An Analysis of the Critical Region of Multiparameter Equations of State*, §§2–4, https://doi.org/10.1007/s10765-023-03261-8 ; 공개 원문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956233 . 연구는 REFPROP 10.0 EOS의 수치적 임계점 위치 및 포화/스피노달 스케일링을 조사하였다. 저자가 보고한 임계점이 이론적 미분 조건을 엄밀하게 만족하지 않는 경우, 일부 EOS의 비물리적 스케일링, 계수 반올림의 영향을 지적하였다. 전체 수치 임계점 및 스케일링 자료는 논문의 보충자료에 있다고 명시한다. 보충자료 전체 다운로드/우리 엔진 실행: not found.

순수 유체 임계점의 EOS 조건:

$$
p_\rho|_{T_c}=0,\qquad p_{\rho\rho}|_{T_c}=0 .
$$

$\rho$ [kg/m³], 첫 번째 미분 [Pa/(kg/m³)], 두 번째 [Pa/(kg/m³)²]. 무차원화한 두 잔차를 프로젝트에서는 다음처럼 저장할 수 있다.

$$
r_{c1}=|\rho_c p_\rho/p_c|,\qquad
r_{c2}=|\rho_c^2 p_{\rho\rho}/p_c|.
$$

단상에서 국소 역함수의 오차 증폭:

$$
\delta \rho \simeq
\frac{\delta p-p_T\delta T}{p_\rho},\qquad
K_\rho=\left|\frac{p}{\rho p_\rho}\right|=p\kappa_T .
$$

$K_\rho$는 무차원 조건수. 이 선형 근사는 $p_\rho\ne0$이고 변화가 충분히 작을 때만 유효하다. 임계점에서는 선형 근사가 붕괴한다. 따라서 고정 압력 상대잔차만 줄이는 것으로 밀도 정확도를 보증할 수 없고, 허용 오차가 물성 사용 목적과 함께 제시되어야 한다. 실제 CoolProp 소스도 임계점 압력-밀도 역산의 ill-conditioning을 이유로 별도 임계 상태 처리를 둔다(해당 구현의 허용값은 라이브러리 내부 판단이지 보편 허용 오차가 아니다). https://github.com/CoolProp/CoolProp/blob/master/src/Backends/Helmholtz/FlashRoutines.cpp .

스케일링의 반대 증거: $\Theta=(T_{c,\rm num}-T)/T_{c,\rm num}$, $\rho_l-\rho_v\propto\Theta^\beta$에서 위 2023 논문이 비교한 해석적 평균장 EOS의 극한 지수는 0.5, 실제 유체에 대한 Ising 보편성 예측은 약 0.3264이고, 중력하 실험의 유효 지수는 흔히 약 0.35이다. 해석적 EOS가 극히 좁은 임계 영역에서 0.5로 넘어가는 것이 실용적으로 무시 가능한 경우도 있다. 즉 임계 근방 모든 수치가 무조건 잘못이라는 결론도 틀리다. 온도 범위/계측 해상도/물성 요구가 중요하다. 출처: 위 논문 §4.

## 3. 실패 유형 C — 공개 소프트웨어의 구체적 반례

아래는 GitHub 플러그인으로 이슈 본문을 직접 읽어 수치와 재현 조건을 확인한 개발 기록이다. 링크의 상태(open/closed)는 조사 시 확인된 값이며 실제 설치 버전에서 결함이 남아 있는지 단정하지 않는다. 수치들은 이슈 제출자의 보고값이며 독립 계측값이 아니다. 소스 원문의 긴 코드/출력은 재배포하지 않고 최소 조건과 비교값만 정리한다.

| 사건, 버전, 근거 수준 | 재현 입력 / 보고 결과 | 공통 엔진의 검출 의무 |
|---|---|---|
| #3394, 2026-09-23, CoolProp 8.0.0, open | 물 HEOS, Tmin=273.16 K인데 Q,T 또는 p,Q는 250 K 포화액 수치(95.25 Pa)를 반환; 250 K, 몰밀도 55018.5 mol/m³의 DmolarT에서 -5.928 Pa. PT는 동결선 검사로 거부. | 입력쌍별 사후 범위/상 검사. API 성공을 무시하고 안정 액체 계약에서 거부. https://github.com/CoolProp/CoolProp/issues/3394 |
| #3448, 2026-10-02, 8.0.1dev 3f16d5fbb, open | CO₂/H₂O 몰분율 [10⁻⁶,0.999999], 298 K, 159640 Pa. 내부 global root는 상 강제 시 47848.93 mol/m³, dp/dρ=-281638 Pa/(mol/m³), g/(RT)=0.086857; 비교 액체 근은 55348.13 mol/m³, +39923.5 Pa/(mol/m³), -0.032454. 사용자 PT는 이 세 시험 상태에서 올바른 액체 근을 반환했다고 보고. | 내부 안정성 시험이 사용하는 밀도근을 검증; 일반 PT 단독 성공에 현혹되지 않음. https://github.com/CoolProp/CoolProp/issues/3448 |
| #3342, 2026-08-29, master 2acbbc824, open | N₂/메탄/에탄/부탄/펜탄의 5성분 몰분율 [0.3797,0.3225,0.278,0.0014,0.0184]. 압력/열역학량 round-trip 273회에서 12 예외, 12 조용한 온도 오답; 최대 보고 편차 -2.97 K. | 2상 실패 후 단상 fallback 금지; 지정량 잔차와 별개로 전체 상태 복원 검사. https://github.com/CoolProp/CoolProp/issues/3342 |
| #3585, 2026-11-23, 8.1.0 (4e19537788421c957d7dab7ba5d6bff34404a023), open | R436A.mix Q=0.4, 140.00109271678056 K: p=37.5142 Pa, r_z≈0.01. 140.00109271678062 K: p=36.5071 Pa, r_z≈5.6×10⁻¹⁷. fugacity는 일치해도 전체 조성이 틀릴 수 있음. | 조성수지 독립 재계산, 근의 연속성·온도 미소섭동·fresh/reuse 비교. https://github.com/CoolProp/CoolProp/issues/3585 |
| #3346, 2026-08-30, open | R513A.mix Q=0.5, 365–367 K에서 예외가 발생하고 367.433 K에서 액체/증기 몰밀도 2408.77/2408.76 mol/m³의 사실상 같은 근이 게시됨. | 임계점과 실제 2상 근을 분리하고 품질 숫자만으로 상분리 인정 금지. https://github.com/CoolProp/CoolProp/issues/3346 |
| #3467, 2026-10-07, 8.0.0, open | 의사순수 Air의 p,Q=(10528 Pa,0.1) 기준 T=63.610 K. T,ρ 역산 시 p=9033 Pa, h,s 역산 시 약 -1.497 MPa 액체가 반환된 사례. | 의사순수 2상에 입력쌍 지원 행렬 도입. pseudo-pure와 실제 조성 혼합물 분리. https://github.com/CoolProp/CoolProp/issues/3467 |
| #3468, 2026-10-07, 8.0.0, closed | 물 20 MPa,553.15 K: fresh 객체 h=1231504 J/kg 액체; DmassQ(0.59566364 kg/m³,0.1) 선행 후 같은 PT에서 h=-2218439 J/kg, 2상 표시. unspecify_phase 후 회복. | 동일 입력이라도 이전 상태에 오염되는지 검증. 재사용/복원 시 상 강제 상태와 설정 재초기화. https://github.com/CoolProp/CoolProp/issues/3468 |
| #3531, 8.0.0, closed | R454B.mix p=2816819.5331592928 Pa, h=229708.56126109516 J/kg HP 실패; 반올림 p,h에서 287.219868889 K 성공. 같은 T,p의 자동 h=-99222.58 J/kg, 강제 액체 h=229708.56 J/kg, bubble T=321.532 K. | 로그와 replay에 원래 정밀도 보존. 임의 반올림으로 성공시키지 말고 상 검증. https://github.com/CoolProp/CoolProp/issues/3531 |
| #3595, 2026-11-24, 8.1.0, open | R454B.mix 2 MPa,300 K 액체 점도 8.0.0에서 2.383×10⁻⁴ Pa·s, 7.2.0에서 2.441×10⁻⁴ Pa·s, 8.1.0 low-level NaN/high-level 빈 오류; 기체 점도 및 다른 물성은 작동한다고 보고. | EOS 성공과 수송물성 성공을 분리. NaN 및 빈 오류를 오류로 유지. https://github.com/CoolProp/CoolProp/issues/3595 |
| #2190, 2022, 6.4.1, closed/bugconfirmed, milestone 6.4.2 | 습공기 393.15 K,101325 Pa,RH=0.1에서 H≈534242.21 J/kg_dry_air, 역 RH 조회 예외. | 습공기도 양방향 상태 변환, 포화/얼음 분기 검증. https://github.com/CoolProp/CoolProp/issues/2190 |

### 3.1 실패율을 일반화할 수 없는 이유

이슈 #3585의 제출자는 predefined blends 중 phase envelope가 있는 113종에 대해 39개 온도와 Q=0.1,0.5,0.9를 대상으로 12,221개 상태를 검사했다고 명시한다. 299개(32종)가 몰분율 수지 오차 10⁻⁶ 초과였으며, R436A의 Q=0.4,100–200 K 400점에서는 8.0.0의 331개와 8.1.0의 156개가 같은 기준을 넘었다. **보고된 수를 그대로 이용할 때 주의:** 113×39×3=13,221로 이슈의 12,221과 1,000개 차이가 난다. 누락 또는 별도 제외의 상세 분모는 not found. 따라서 299/12,221은 제출자가 제시한 분모에 한정한 기술 통계이고 모든 격자 성공률이나 실제 공장 실패 확률로 사용할 수 없다. 본 조사에서 이슈 코드를 실행하지 않았다. https://github.com/CoolProp/CoolProp/issues/3585 .

#3342의 273회는 압력 7개 × 온도 13개 × 역변환 3개와 일치한다. 12회 예외와 12회 silent wrong는 그 조성/격자에서의 관찰 수이다. 특히 약 10⁻⁶ 상대 지정량 잔차를 통과한 잘못된 상이 문제의 핵심이다. 단순히 솔버 잔차 허용치를 좁히면 해결된다는 근거는 없다. https://github.com/CoolProp/CoolProp/issues/3342 .

#3468은 닫힌 이슈라 하더라도 현재 설치된 모든 배포 패키지/언어 래퍼에서 수정됐다는 뜻이 아니다. #3595에서 버전 간 차이가 오히려 새로운 회귀를 보여 준다. 따라서 고정된 버전과 실제 artifact hash에 대해 시험하지 않는 한, 버전 업그레이드를 안전성의 단조 증가로 간주하지 않는다. https://github.com/CoolProp/CoolProp/issues/3468 ; https://github.com/CoolProp/CoolProp/issues/3595 .

### 3.2 반대 방향: 예외가 발생해도 물리적으로 가능한 상태

NIST REFPROP FAQ의 공식 반례: 메탄/프로판 0.5/0.5 혼합물, 300 K,10 MPa에서 평형 solver가 비수렴할 수 있으나, 별도 p–ρ 판단을 이용해 상을 강제하면 10.826 mol/L의 상태를 계산할 수 있다고 설명한다. 같은 강제를 실제 2상 내부에 하면 준안정 상태를 얻을 수 있다는 경고가 따른다. https://pages.nist.gov/REFPROP-docs/ (Error Messages / Convergence Failures and Forcing Phase Calculations).

이는 **수렴 실패 → 물리 상태 불가능**의 역이 성립하지 않는다는 증거이다. 공통 엔진은 상태의 물리적 불가능, 알고리즘 미지원, 수렴 실패를 각각 표시한다. 안전한 대체 solver는 동일한 물리 모델·상·조성·기준을 다시 검증할 때에만 허용한다. 그 과정에서 상태쌍, 상의 근 또는 모델을 임의 변경하지 않는다.

### 3.3 REFPROP의 warning은 성공 코드와 다르다

REFPROP 10.0 공식 legacy API의 LIMITXdll 설명은 혼합물의 한계값을 단순 몰분율 가중 축약 변수로 정하며, T_max의 1.5배 미만, p_max의 2배 이하로 올라간 경우 경고만 반환할 수 있다고 명시한다. 저온/고밀도 외삽은 특히 신뢰하기 어렵다. 이는 유효 범위를 늘려 승인했다는 의미가 아니다. legacy API는 장기적으로 제거 예정이므로 실제 배포판의 권장 인터페이스와 확인 절차를 따로 확정한다. https://refprop-docs.readthedocs.io/en/latest/DLL/legacy.html (LIMITXdll).

공식 REFPROP 문서는 ierr=0 성공, 음수는 경고, 양수는 오류인 관례를 설명한다. 조성 상호작용 자료 부재 시 -117은 추정 혼합 파라미터 사용 경고, 117은 모델 범위 밖이라 계산하지 않는 오류이다. https://www.nist.gov/system/files/documents/srd/REFPROP8_manua3.htm ; https://pages.nist.gov/REFPROP-docs/ ; https://refprop-docs.readthedocs.io/en/latest/DLL/legacy.html (SETUPdll). 따라서 if (ierr > 0)만 검사하면 추정값 또는 외삽값을 조용히 채택할 수 있다. 실제 고수준 API가 반환하는 sentinel과 각 호출별 단위/품질 기준도 버전별 확인한다. 외삽 경고에 대한 모든 정량 불확실성: not found.

## 4. 실패 유형 D — 기준 물성식, 표, 근사식의 범위를 혼동한다

### 4.1 CO₂: 정밀 EOS의 새로운 반례와 null result

Lemmon, Harvey & Hellmann (2026), NIST IR 8608, *Alternative Fundamental Equation of State for Fluid Carbon Dioxide*, https://doi.org/10.6028/NIST.IR.8608 ; 공개 전문 https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8608.pdf . 기존 Span–Wagner (1996), Journal of Physical and Chemical Reference Data 25, 1509–1596, https://doi.org/10.1063/1.555991 에 대한 중요한 최신 비판이다.

- 새 식은 안정 유체에서 2000 K,1000 MPa까지를 대상으로 한다. 삼중점(216.5909 K,0.51795 MPa)에서 위·아래 압력에 따라 녹는선 또는 승화선으로 저온 경계를 정한다(§6). 800 K 초과와 150 MPa 초과의 실험 근거가 희소하다는 지적을 함께 읽어야 한다.
- §5/Fig. 25: 임계온도보다 0.1 K 높은 등온선에서 옛 식의 $c_p(\rho)$에 비물리적 함몰이 나타난다. Fig. 26: 304.3 K에서 $\kappa_T$의 비물리적 형태가 임계밀도 약 10% 이내에 나타난다. 이 두 미분 물성이 열전도율의 임계 증강 계산에도 영향을 준다. 이것은 유한하고 양수인 값을 내는 EOS도 틀릴 수 있다는 반례이다.
- 반면 §4의 대부분 상태/물성은 두 식의 실험 재현 성능이 유사하다. 특별 비해석항이 있는 옛 식은 Tc에서 약 0.01 K 안쪽의 단상 열용량 발산을 더 잘 묘사한다. 새 식이 모든 점에서 더 좋다는 증거는 없다. 임계 근접 압축성 실험도 약 55 mK 이내에서는 중력에 의한 교란이 보고되었다(§5).
- §11 결론: 220–260 K 증기압에 개선 여지가 있고, 1 GPa 초과 음속 데이터는 한 자료밖에 없어 판정이 어렵다. 혼합물에 대한 개선이 개발 동기였지만 실제 혼합물 검사를 하지 못했다고 저자들이 명시한다. 그러므로 새 순수 CO₂ EOS로 교체하면 혼합물까지 검증 완료라는 주장은 금지한다.

원문은 공식 PDF 텍스트와 장별 수치로 확인했다. 웹 페이지 이미지 요청은 cache miss여서 그림의 정확한 좌표를 추출하지 않았다. 실제 REFPROP의 배포 버전에 새 식이 어느 기본 설정으로 포함되는지, CoolProp의 기본 HEOS에 채택됐는지: not found. 새 식의 파일 제공과 실제 사용 허가/버전 확인은 별개의 절차이다.

### 4.2 물성별 정량 반대 증거: 불확실성의 상/상태 의존성

아래 수치는 해당 문헌의 추정 불확실성 또는 적용 범위이다. 비율은 해당 물성에 대한 상대량이며, 실험 불확실성/모델 추정 불확실성/회귀 표본의 오차 분포를 혼합하지 않는다. 권장 온도·압력 상한은 안정 상과 기타 제약을 모두 충족하는 영역의 상한이지 직사각형 전체의 보증이 아니다.

| 유체/물성, 출판 근거 | 확인 범위와 불확실성 | 왜 단일 보증률을 쓰면 실패하는가 |
|---|---|---|
| CO₂, 새 EOS 포화압/액체·증기 밀도, Lemmon 등 2026 NIST IR 8608 §8 | 포화압 0.01%(k=2); 포화액 밀도 295 K 미만 0.015%, 295–303 K 0.05%, 303 K–Tc 1%; 포화증기 밀도 같은 구간 0.025%,0.08%,1%. | 임계 가까이 밀도 보증이 악화한다. 옛 연구의 tolerance를 k=2로 읽은 것은 2026 저자의 해석. https://doi.org/10.6028/NIST.IR.8608 |
| CO₂, 음속, 같은 보고서 §8 | 증기 약 1–10 MPa,473 K 이하의 지정 B/C 영역 0.05%(k=2), 액체/조밀 초임계의 지정 D/E 영역 중 400 K,200 MPa 이하에서 0.5%. | 밀도 허용 오차를 음속에 적용할 수 없다. 기하학적 영역의 정확한 좌표는 원문 그림 참조. https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8608.pdf |
| N₂, 점도 μ [Pa·s], Huber, Perkins & Lemmon (2024), International Journal of Thermophysics 45 | 삼중점–1000 K, ≤2200 MPa; 실온 희박기체 0.2%, 액체 관련 최대 34 MPa 범위의 출판 추정 4%, 650 MPa 초과 최대 8% (95% 수준). | 기존 질소 EOS의 밀도 정확도를 점도의 정확도라고 할 수 없다. 액체 세부 경계는 원논문으로 확인해야 한다. https://doi.org/10.1007/s10765-024-03440-1 ; https://www.nist.gov/publications/reference-correlation-viscosity-nitrogen-triple-point-1000-k-and-2200-mpa |
| N₂, 열전도율 k [W/(m K)], Sotiriadou, Assael & Huber (2025), International Journal of Thermophysics 46 | 삼중점–1000 K, ≤2200 MPa; 기체 102–700 K, ≤1 MPa: 1%; 112<T<475 K, 1<p<1000 MPa 기체/초임계: 2.2%; 액체 81–122 K, ≤70 MPa: 3%; 500<T<744 K,1–40 MPa: 4% (95% 확장 불확실성). | 같은 유체, 같은 EOS라도 물성별 범위/오차가 달라짐. 삼중점 미만 외삽이 수학적으로 합리적이라는 저자 언급은 안정 유체 조회 허가와 다름. https://doi.org/10.1007/s10765-025-03516-6 ; https://www.nist.gov/publications/reference-correlation-thermal-conductivity-nitrogen-triple-point-high-temperatures-and |
| 건조 표준 공기 vs N₂/Ar/O₂ 혼합 EOS, Lemmon, Jacobsen, Penoncello & Friend (2000), JPCRD 29(3) | 표준 공기: 응고선–873 K, ≤70 MPa 밀도 0.1%, 음속 0.2%, 열용량 1%; 더 높은 T,p에서 밀도 추정 0.5–1.0% (2000 K,2000 MPa까지). 별도 혼합 모델은 bubble 응고선–1000 K,≤100 MPa; dew/bubble 압력 일반적으로 1% 이내. | 고정 표준 공기의 적용 상한을 임의 조성에 이전 금지; 포화압 오차를 밀도 오차로 대체 금지. https://doi.org/10.1063/1.1285884 ; https://www.nist.gov/publications/thermodynamic-properties-air-and-mixtures-nitrogen-argon-and-oxygen-60-2000-k-pressures |
| 과냉각 H₂O, IAPWS G12-15 (2015), §§4–5 | 0–400 MPa, 균일 핵생성 온도–녹는온도; 안정액은 300 K까지 별도 비교. 음속 불확실성이 제시되지 않는 하부 영역은 실험자료가 없다고 명시. | 해당 음속 불확실성 not found. 준안정 상태도 명시적 EOS에서 가능하나 실제 핵생성 이력은 필요. https://www.iapws.org/relguide/Supercooled.pdf |
| H₂O in CO₂, Meyer & Harvey (2015), AIChE Journal 61, 2913–2925 | 물 이슬점 10–80°C(283.15–353.15 K),0.5–5 MPa, 6개 등온선. 이슬점 수분 함량의 확장 불확실성 평균 0.3%,k=2. | 물/CO₂ 혼합물의 검증에 유용하나 모든 조성/수송물성의 보증은 아니다. https://doi.org/10.1002/aic.14818 ; https://www.nist.gov/publications/dew-point-measurements-water-compressed-carbon-dioxide |
| 냉매 혼합물 점도 근사, Bell, Yang, Xiao & May (2021), Journal of Chemical & Engineering Data | 27개 2성분/다성분 혼합물의 2890개 실험값 중 약 80%가 7.9% 이내; 일부 binary에 최적화된 ECS가 더 나은 경우 있음. | 80% 표본 비율은 95% 확장 불확실성이 아니다. 나머지 표본의 최대오차/우리 조성 보증 not found. https://doi.org/10.1021/acs.jced.0c01009 |
| MEG/물 글리콜 비압축 근사, CoolProp 8.1 문서 | MEG 명목 T 범위 -100–100°C, 질량분율 0–0.6; MEG2 -44–40°C,0–0.56. 농도별 동결선 제한이 별도로 작동해야 함. | 명목 범위가 모든 농도에서 안정 액체라는 뜻이 아니다. 실제 채택 농도 및 독립 불확실성 not found. https://coolprop.org/fluid_properties/Incompressibles.html |

질소 EOS의 출처 Span, Lemmon, Jacobsen, Wagner & Yokozeki (2000), JPCRD 29(6), https://doi.org/10.1063/1.1349047 ; https://www.nist.gov/publications/reference-equation-state-thermodynamic-properties-nitrogen-temperatures-63151-1000-k . 본 보고서는 기존 일반 조사가 인용하지 않은 질소 2024/2025 수송 상관식의 독립 범위에 중점을 둔다. 신규 질소 상관식이 실제 CoolProp/REFPROP 설치본에서 기본 사용되는지 not found.

### 4.3 계수의 단위·범위와 외삽 허가의 차이

계수의 부호/수치 범위는 모델 형태에 종속적이다. 물, 질소, CO₂, 글리콜에 공통인 수치적 계수 범위를 발견했다는 주장은 할 수 없다(not found). 예를 들어 기체의 몰 기준 virial 식

$$
Z=\frac{p}{cR_uT}=1+B(T)c+C(T)c^2+\cdots
$$

에서 $c$ [mol/m³], $B$ [m³/mol], $C$ [m⁶/mol²], $Z$ 무차원이다. NIST IR 8608 §4.2/App. A의 분자 계산에 따른 CO₂ 제2 virial 계수의 확장 불확실성은 다수 온도에서 0.5 cm³/mol(5×10⁻⁷ m³/mol)이며 극단 온도에서는 더 크다. 제3 virial 계수의 상대 확장 불확실성은 약 270–2000 K에서 10%로 추정하고 약 220 K의 영점 부근에서는 상대량 대신 절대량을 사용한다. 이 값들은 계수의 불확실성이지 실제 계수 값이나 EOS의 밀도 오차가 아니다. 정확한 온도별 계수값은 원문 표/App. A에서 가져오며, 기체 virial 계수를 액체/2상 전역으로 연장하지 않는다. https://doi.org/10.6028/NIST.IR.8608 .

축약 모델을 등록할 때 각 계수의 차원, 출판값, 산정/측정 범위, 조성, fitting 데이터와 검증 데이터 구분, 공분산/상관 및 온도 의존을 기록한다. 실측 계수 공분산 또는 범위 내 프로젝트 허용 오차가 없으면 not found로 기록하고 최적화의 강건성 보증에는 사용하지 않는다. 모델 파라미터 범위를 단순 수치 경계로 혼용하지 않는다.

### 4.4 IF97, 표 보간, 근사 테이블은 언제 오히려 합리적인가

IAPWS R7-97(2012), 산업용 IF97 공식 릴리스 https://iapws.org/technical-guidance/release/IF97-Rev ; 공식 FAQ https://iapws.org/faqs/faq2 는 IF97이 IAPWS-95에 맞춰 빠르게 평가되도록 설계되었으며, 서로 다른 region 경계에서 작은 불연속이 생기고 임계 매우 근접 및 과냉각액에서 상대적으로 열등하다고 설명한다.

따라서 IF97과 IAPWS-95의 불일치 자체를 항상 구현 결함으로 볼 수 없다. 영역별 차이 허용치를 사전 등록하고 각 region 경계의 좌·우 미분을 별도로 다룬다. 외삽이나 상의 전환과 수학적인 region 전환을 구별한다. IF97이 IAPWS-95에 맞춰졌으므로 두 결과가 일치한다고 독립 실험 검증이 되는 것도 아니다.

Swesty (1996), Journal of Computational Physics 127(1), 118–127, https://doi.org/10.1006/jcph.1996.0162 는 자유에너지 및 도함수 표에 bi-quintic 보간을 적용하여 열역학적 일관성과 미분 연속성을 유지하는 방법을 제안한다. 이는 저차 독립 물성표를 상경계 너머까지 보간하는 것과 다르다. 원문의 적용 대상은 수치 유동 계산이며, 특정 공장 유체 테이블의 물리 정확도를 검증한 자료는 아니다.

보간 셀의 네 꼭짓점이 모두 허용 상태더라도 내부 상경계가 없다는 증명은 아니다. 예컨대 굽은 상 포락선과 혼합물의 복수 영역이 문제를 만든다. 모든 셀에 대해 상/영역 ID가 동일하고 경계를 교차하지 않는 조건을 평가한다. 각 셀 내부 holdout 점 및 편미분을 원식과 비교한다. 자유에너지 기반 보간도 원 EOS 자체의 오류와 데이터 편향을 그대로 상속할 수 있다. https://doi.org/10.1006/jcph.1996.0162 ; https://doi.org/10.1007/s10765-020-02743-3 ; https://doi.org/10.6028/NIST.IR.8608 .

### 4.5 과냉각/준안정 상태: 상경계 거부의 의도적 예외

Holten, Sengers & Anisimov (2014), Journal of Physical and Chemical Reference Data, 논문 공개판 https://arxiv.org/abs/1403.6777 ; IAPWS G12-15(2015), §4, https://www.iapws.org/relguide/Supercooled.pdf . 과냉각 물을 위한 Gibbs 에너지 EOS는 핵생성 곡선부터 녹는 곡선까지 0–400 MPa의 준안정액 영역을 대상으로 한다. 저자는 1000 MPa까지의 합리적 외삽 거동을 설명하지만 이는 공식 유효 범위 확장과 동일하지 않다. 어떤 공장 제품에서 핵생성 시간이 얼마나 긴지, 어떤 표면과 불순물에서 준안정이 유지되는지: not found.

따라서 안정 상 조회 기본 계약에서 250 K 액체 요청을 거부하더라도, 별도 과냉각 모델 및 이력을 갖춘 시나리오까지 부정하지 않는다. 안정-준안정 전환을 시뮬레이션하려면 적어도 열역학적 준안정 branch뿐 아니라 핵생성/상전이의 시간과 기하 경계에 대한 별도 실험 근거를 등록한다. 출판된 핵생성 경계식과 계수는 G12-15 §4, Eqs. (18–19)에 있다. 실제 제품용 핵생성 계수는 not found.

습공기에서도 다른 반례가 있다. CoolProp 공식 문서의 wet-bulb 설명은 삼중점 273.16 K에서 젖은 표면의 물/얼음 기준이 바뀌어 역산 가능한 습구온도에 불연속적 공백이 생길 수 있다고 한다. 문서의 예시는 Twb=273.15 K, RH=0.01, p=89000 Pa에서 건구온도의 역산이 물리적으로 해가 없어 명시적으로 거부한다. https://coolprop.org/fluid_properties/HumidAir.html#wet-bulb-temperature-near-the-triple-point . 값 보간으로 공백을 메우는 행동은 금지한다. 반대로 포화 습공기 자체가 무조건 오류는 아니며, 응축량과 잠열을 해결하는 모델을 명시하면 다상으로 진행할 수 있다.

## 5. 실패 유형 E — 참조 데이터와 공개 코드가 곧 독립적이고 합법적인 정답지라는 가정

### 5.1 실험 데이터의 일관성에 대한 직접 논쟁

Kang, Diky, Chirico, Magee, Muzny, Abdulagatov, Kazakov & Frenkel (2010), Journal of Chemical & Engineering Data 55, https://doi.org/10.1021/je1002169 ; https://www.nist.gov/publications/quality-assessment-algorithm-vapor-liquid-equilibrium-data . Gibbs–Duhem 기반의 네 가지 검사와 순수 성분 증기압 일치 검사를 결합한 VLE 평가 방법을 제시하고 문헌의 이상 데이터를 찾는 사례를 보여 주었다. Diky 등 (2014), Journal of Chemical & Engineering Data 59(7), https://doi.org/10.1021/je500327k 는 VLE/LLE/SLE 등의 여러 실험 종류 간 일관성 검사를 확장했다.

반면 Marcilla, Olaya, Serrano & Garrido (2013), Industrial & Engineering Chemistry Research 52(36), 13198–13208, https://doi.org/10.1021/ie401646j 는 약 90개 VLE 실험 계열에 대한 재검토에서 분산이 크거나 혼합 Gibbs 에너지와 상의 혼화성에 모순이 있는 자료가 일관성 검사를 통과할 수 있음을 보고했다. NIST 제안의 다섯 검사 가운데 두 검사의 적용성에 의문을 제기했고 특정 상관 모델과의 차이로 데이터 품질을 단정하는 것을 비판했다. 해당 논문 전문 열기는 접근 제한이 있었으므로 출판 초록과 서지에 한정한 결론이다. 이 논쟁의 후속 확정 판정 또는 전체 재현 데이터: not found.

상평형의 Gibbs–Duhem 관계를 몰 기준 초과 Gibbs 에너지 $G^E$ [J/mol]로 나타내면

$$
\sum_i x_i\,d\ln\gamma_i
=\frac{V^E}{R_uT}\,dp-\frac{H^E}{R_uT^2}\,dT,
\quad G^E/(R_uT)=\sum_i x_i\ln\gamma_i.
$$

$\gamma_i$ 활동도계수(무차원), $V^E$ [m³/mol], $H^E$ [J/mol]. 등온 등압이면 우변 0이지만 등온 또는 등압 중 하나만 고정된 VLE 실험에서 무조건 0으로 두면 잘못이다. 출처: Kang 등 (2010) 및 공식 TDE 방법 설명 https://trc.nist.gov/TDE/Help/TDE103b/Plot_Features/Special_Displays/VLE_Data_Consistency_%28Binary%29/QualityFactor.htm .

**시사점:** 일관성 통과, 실험 repeatability, 독립 물리 정확도, 상평형 적합성은 네 가지 별도 판정이어야 한다. 모델이 데이터와 다르면 데이터가 틀렸을 가능성도 있고 모델이 틀렸을 가능성도 있다. 사전에 등록한 데이터 품질 기준과 두 종류 이상의 물성/상별 자료를 사용한다. 보정에 사용한 실험점 및 같은 자료로 fitted된 두 모델의 일치를 독립 검증이라 세지 않는다.

### 5.2 공식 아카이브도 오류가 남을 수 있다

NIST/TRC ThermoML은 출판된 실험 물성의 공개 교환 형식을 제공한다. 공식 페이지는 자료 표현의 정확성과 완전성을 확인했으나 해당 아카이브 값 전체를 비판적 평가한 것은 아니며, 수정되거나 결함이 확인된 출판 자료의 상태 정보가 아카이브에 포함되지 않을 수도 있음을 설명한다. https://trc.nist.gov/ThermoML/ ; https://www.nist.gov/mml/acmd/trc/thermoml/thermoml-archive .

우리 엔진의 참조 자료는 다음처럼 구분한다(권고).

| 자료 유형 | 인정 가능한 증거 | 인정하지 않을 증거 |
|---|---|---|
| 원저자 EOS 프로그램 검증표 | 식/계수/단위 구현 검증 | 독립 실험 정확도 |
| NIST WebBook 및 REFPROP 계산표 | 독립 구현 비교(원식/버전/기준이 다를 때 모델 차이도 측정) | 모든 행이 실측이라는 주장 |
| ThermoML 실험 데이터 | 원논문, 단위, 장치, 데이터 정제, uncertainty가 확인된 독립 자료 | 모든 포인트의 NIST 비판평가 완료 |
| 사내 공정의 실제 계측 | 장비 보정/시간 기준/실험 조건/holdout 분리가 명시된 사용 목적 검증 | 물성 오차와 장비/열전달 모델 오차를 분리하지 않은 단일 총 RMSE |

실험 자료의 우선 후보는 위 Meyer & Harvey CO₂ 수분 이슬점 원논문과 질소 점도/열전도 신형 상관식의 원자료, Bell 등 2023의 수치 임계점 보충자료이다. 마지막 것은 실험 데이터가 아니라 모델 검증 자료이다. 실제 공통 엔진에서 이 데이터셋들을 수집·측정·대조한 결과: not found.

### 5.3 코드·데이터·라이선스 및 버전

사용자 지정 seed:
- https://coolprop.org/contents — 직접 열기 cache miss. 공식 동등 목차 https://coolprop.org/contents.html 확인. 공개 문서에는 순수/의사순수/혼합물/습공기 및 별도 수송 기능이 구분되어 있다.
- https://www.nist.gov/programs-projects/reference-fluid-thermodynamic-and-transport-properties-database-refprop — 열람 완료. NIST의 프로그램 설명으로 공식 목적과 제공 형식을 확인했다. 역사적 버전 설명이 포함되어 있으므로 현재 릴리스 판정은 공식 SRD 페이지 및 설치본에서 별도로 확인한다.

| 항목 | 접근 가능성/라이선스 | 반대 증거 및 권고 |
|---|---|---|
| CoolProp 공개 소스 https://github.com/CoolProp/CoolProp ; https://github.com/CoolProp/CoolProp/blob/master/LICENSE | MIT, 저작권 및 라이선스 고지 유지. 무보증 조항 존재. | 소스 접근 가능성이 수치/물리 보증은 아님. 8.0.0,8.1.0,master의 이슈를 버전별로 보관한다. |
| CoolProp flash 구현 https://github.com/CoolProp/CoolProp/blob/master/src/Backends/Helmholtz/FlashRoutines.cpp | 공개 구현 | 현재 master는 가변 URL. 실제 배포 commit hash와 package hash를 고정한다. |
| REFPROP SRD 23 https://www.nist.gov/srd/refprop ; https://doi.org/10.18434/T4/1502528 | 프로그램, 소스 및 계수 접근은 라이선스 조건에 따름. 내부 사용 및 배포 계약이 별도 존재. | 라이선스가 있는 DLL을 사내 엔진에 연결하는 것과 게임 설치본에 재배포하는 것을 구분. 실제 사용자 라이선스/재배포 계약 not found. |
| REFPROP 래퍼 https://github.com/usnistgov/REFPROP-wrappers ; API 문서 https://refprop-docs.readthedocs.io/en/latest/ | 공개 래퍼 및 문서. | 래퍼의 공개성과 REFPROP 엔진/계수의 배포 권한은 별개. 설치본 없이 REFPROP 검증을 했다고 주장하지 않음. |
| NIST Chemistry WebBook https://webbook.nist.gov/chemistry/fluid/ ; ThermoML https://trc.nist.gov/ThermoML/ | 공개 조회/자료 접근. ThermoML은 출판사 협력으로 자료 제공. | 계산표와 실험자료 구분; 개별 파일의 사용/재배포 조건을 확인. 전체 데이터의 무제한 배포 권한 not found. |
| teqp, Bell, Deiters & Leal (2022), IECR 61(17), 6010, https://doi.org/10.1021/acs.iecr.2c00237 ; https://www.nist.gov/publications/implementing-equation-state-without-derivatives-teqp | 자동미분 등으로 EOS 구현을 지원하는 공개 코드. | 동일 EOS의 별도 미분 구현 검증에는 유용하나 물리 독립 데이터와는 다름. 실제 공통 엔진 연동 결과 not found. |

라이선스에 관한 법률 판정은 하지 않는다. 본 연구는 공개 이슈 및 공공 문서를 이용하며 REFPROP 비공개 바이너리·계수 파일을 커밋하지 않는다.

## 6. 직접 실행한 반증 실험: 국소 검사만으로는 틀린 상을 거르지 못한다

### 6.1 사전 격자와 모델 선택

현재 실행환경에서 CoolProp/REFPROP/iapws/teqp Python 패키지를 찾지 못했고 CoolProp 설치 시도는 사용할 수 있는 배포본을 찾지 못했다. 기존 일반 보고서는 이미 IAPWS 물 실험을 수행했다. 이번에는 일반적인 안정성 검사 자체의 한계를 분리하기 위해, 해석적 van der Waals reduced EOS를 사용하여 T,p 격자를 실제로 계산했다. 이는 실제 유체의 계수 추정이나 공장 물성 모델 추천이 아니다. 실측 물/CO₂/질소 정확도 시험: not found. 실행환경 Python 3.13, NumPy 2.3.5, SciPy 1.17.0.

고전 EOS:

$$
p=\frac{R_uT}{V_m-b}-\frac{a}{V_m^2},\quad
V_c=3b,\quad T_c=\frac{8a}{27R_ub},\quad p_c=\frac{a}{27b^2}.
$$

$V_m$ [m³/mol], $a$ [Pa·m⁶/mol²], $b$ [m³/mol]. 실제 유체의 피팅값 a,b는 사용하지 않았다(not found/해당 없음). 양의 계수에서 정의되는 축약 상태 $t=T/T_c,\ q=p/p_c,\ v=V_m/V_c$는 무차원이며,

$$
q(t,v)=\frac{8t}{3v-1}-\frac3{v^2},\quad v>1/3.
$$

고정 t,q에서 세제곱식 $3qv^3-(q+8t)v^2+9v-3=0$을 풀고,

$$
\frac{\partial q}{\partial v}=-\frac{24t}{(3v-1)^2}+\frac6{v^3},\qquad
\bar g(t,q,v)=-\frac{8t}{3}\ln(3v-1)-\frac3v+qv
$$

를 사용한다. $\bar g=g/(p_c V_c)$는 같은 t에서 비교할 때 무관한 온도 상수를 생략한 값이다. $\partial q/\partial v<0$이면 기계적 국소 안정 후보이고, 전역적으로는 $\bar g$가 가장 낮은 근이 평형이다. 동일 두 안정근의 Gibbs 교차에서 포화압 $q_s(t)$를 결정한다. 출처: https://home.phy.iitb.ac.in/~mithun/ph543/vdW_maxwell.html . 위 식의 적분/미분은 본 조사에서 유도했다.

격자(실행 전에 고정한 분석자 선택, 사용자 승인/문헌 표준 아님):
- t=[0.85,0.95,0.99,0.999,1,1.001,1.01,1.05], q=[0.5,0.8,0.95,1,1.05,1.2]: 48점.
- t<1인 4개 온도에서 q_s × [0.99,0.9999,1,1.0001,1.01]: 20점.
- 총 68개 상태, 임계 (1,1)와 포화점 4개를 일반 단상 값 반환의 허용 대상에서 제외. 단순 근의 압력 일치와 국소 안정 및 미분 비교가 비평형 근을 얼마나 잘 거르는지를 본다. 수치 근 구분 임계 10⁻⁸(허수부), 기계적 안정 경계 -10⁻¹², 미분 중앙 차분 간격 10⁻⁵v, 정규화 분모 max(|q_v|,1)은 분석자 선택이다.

### 6.2 실행 코드 (재현용 핵심, 외부 의존 NumPy/SciPy)

~~~python
import numpy as np
from scipy.optimize import brentq
from collections import Counter
TGRID = [.85, .95, .99, .999, 1., 1.001, 1.01, 1.05]
PGRID = [.5, .8, .95, 1., 1.05, 1.2]
OFF = [-.01, -.0001, 0., .0001, .01]

def P(t, v):
    return 8*t/(3*v-1)-3/v**2

def dP(t, v):
    return -24*t/(3*v-1)**2+6/v**3

def roots(t, q):
    if t == 1. and q == 1.:
        return [1.]
    return sorted(r.real for r in np.roots([3*q, -q-8*t, 9, -3])
                  if abs(r.imag)<1e-8 and r.real>1/3)

def g(t, q, v):
    return -(8*t/3)*np.log(3*v-1)-3/v+q*v

def psat(t):
    # Spinodals: 4*t*v**3 - 9*v**2 + 6*v - 1 = 0.
    ss = sorted(r.real for r in np.roots([4*t,-9,6,-1])
                if abs(r.imag)<1e-9 and r.real>1/3)
    lo, hi = sorted(P(t,v) for v in ss)
    lo=max(lo,1e-10)
    def dg(q):
        rr=roots(t,q)
        return g(t,q,rr[-1])-g(t,q,rr[0])
    return brentq(dg,lo+(hi-lo)*1e-6,hi-(hi-lo)*1e-6,xtol=1e-14)

sat={t:psat(t) for t in TGRID if t<1}
count=Counter(); max_p=max_fd=0.
for t in TGRID:
    grid=[(q,False) for q in PGRID]
    if t in sat:
        grid += [(sat[t]*(1+e),e==0) for e in OFF]
    for q, at_sat in grid:
        count["states"] += 1
        rr=roots(t,q)
        if len(rr)==3:
            count["three_roots"] += 1
        if t==1 and q==1:
            count["critical"] += 1
            continue
        if at_sat:
            count["ambiguous"] += 1
            continue
        local=[v for v in rr if dP(t,v)<-1e-12]
        best=min(local,key=lambda v:g(t,q,v))
        count["unique"] += 1
        for v in local:
            count["local_candidates"] += 1
            if v!=best:
                count["wrong_locally_stable"] += 1
                max_p=max(max_p,abs(P(t,v)-q)/q)
                h=1e-5*v
                fd=(P(t,v+h)-P(t,v-h))/(2*h)
                max_fd=max(max_fd,abs(dP(t,v)-fd)/max(abs(dP(t,v)),1))
print(sat, count, max_p, max_fd)
~~~

### 6.3 결과 (실행값)

L=전역 평형 액체 근, V=전역 평형 기체 근, S=임계점 이외의 t≥1 단상, C=임계 요청 거부, A=포화 T,p만으로 품질 불명. 별표 *는 같은 t,q에서 다른 국소 안정(준안정) 근이 존재한다는 표시다. 이들은 실제 물질의 정밀 상분류가 아니라 reduced EOS의 결과다.

| t | q=.5 | .8 | .95 | 1 | 1.05 | 1.2 |
|---:|---|---|---|---|---|---|
| .85 | V* | L | L | L | L | L |
| .95 | V | V* | L | L | L | L |
| .99 | V | V | V | L | L | L |
| .999 | V | V | V | L | L | L |
| 1 | S | S | S | C | S | S |
| 1.001 | S | S | S | S | S | S |
| 1.01 | S | S | S | S | S | S |
| 1.05 | S | S | S | S | S | S |

| t | 계산한 q_s | .99 q_s | .9999 q_s | q_s | 1.0001 q_s | 1.01 q_s |
|---:|---:|---|---|---|---|---|
| .85 | .5044916497874883 | V* | V* | A | L* | L* |
| .95 | .81187924336448 | V* | V* | A | L* | L* |
| .99 | .9604790608940299 | V | V* | A | L* | L |
| .999 | .9960047990667794 | V | V* | A | L* | L |

| 집계 | 결과 |
|---|---:|
| 전체 상태 | 68 |
| 포화 모호 / 임계 | 4 / 1 |
| 전역 평형 단상 근이 하나인 상태 | 63 |
| 세 개의 실근이 존재하는 상태(포화 포함) | 18 |
| 단상 평형은 유일하나 다른 국소 안정 근이 존재하는 상태 | 14 |
| 63개 비모호 상태에서 모든 국소 안정 근 후보 수 | 77 |
| 그 중 전역 평형이 아닌 국소 안정 근 | 14 |
| 14개 잘못된 근의 최대 상대 압력 잔차 | 1.88947×10⁻¹⁴ |
| 14개 잘못된 근의 해석/FD 미분 최대 정규화 차이 | 2.26785×10⁻⁹ |

위의 14/63은 테스트한 비모호 상태 중 대안적 잘못된 근이 있는 상태 수이며, solver가 실제로 잘못 선택한 횟수나 실제 플랜트의 확률이 아니다. 14/77은 모든 국소 안정 근 중 준안정 근 개수이다. 단상 보수적 판정기에서 global Gibbs 비교 없이 모든 국소 안정 근을 성공으로 인정하면 14개 잘못된 후보를 놓친다. 중간의 불안정 근은 미분 부호로 제외할 수 있다. 이 시험은 열용량·수송물성·실험 정확도를 평가하지 않았다.

예시: t=.85, q=.4994467332896134에서 국소 안정 액체근 v=.5538046080717441은 전역 평형 기체근 v=3.1815111604998756보다 높은 $\bar g$를 갖는다. 차이 .013121530602822062. 잘못된 액체근의 $\partial q/\partial v=-11.307005965080386$, FD 값 -11.307005987384995이고 압력 상대잔차 1.89×10⁻¹⁴이다. 즉 기계적으로 안정하며 미분도 올바르게 계산되지만 평형상으로는 틀렸다. 이 수치는 본 조사 실행값이고 출판 계측 자료가 아니다.

### 6.4 임계 역산 조건수의 별도 수치 반례

같은 EOS의 t=1 임계 등온선에서 v를 1보다 약간 높여 압력 차이와 축약 밀도 차이를 계산했다. $\rho/\rho_c=1/v$.

| v | q-1 | ρ/ρc-1 | dq/dv |
|---:|---:|---:|---:|
| 1.01 | -1.44871337×10⁻⁶ | -9.90099010×10⁻³ | -4.29604317×10⁻⁴ |
| 1.001 | -1.49476254×10⁻⁹ | -9.99000999×10⁻⁴ | -4.47906173×10⁻⁶ |
| 1.0001 | -1.50013335×10⁻¹² | -9.99900010×10⁻⁵ | -4.49790036×10⁻⁸ |

압력 잔차 약 10⁻⁹인 경우에도 축약 밀도 오차 약 10⁻³가 생긴다. q=1에 대한 밀도 근찾기의 오차 증폭을 보여 주며, 실제 CO₂ 수치 오차를 추정하는 실험은 아니다. 임계점 특이성이 상태 역산을 어렵게 한다는 문헌 근거: https://doi.org/10.1007/s10765-023-03261-8 .

## 7. 실제 엔진의 반증 시험 설계: 동일한 T,p라도 실행 경로에 따라 실패할 수 있다

기존 일반 조사에서 물/N₂/CO₂ 등의 광역 T,p 격자를 제안했다. 이번에는 이를 복제하지 않고 **미소 섭동, 포화 branch, 경로 의존, warning, 미분 실패**를 포함하는 추가 격자를 제안한다. 실행 상태: §6 축약 EOS만 직접 실행. 아래 CoolProp/REFPROP/FMU 격자와 실험 자료 비교는 미실행(not found).

### 7.1 사전에 동결할 물리 T,p 격자

다음 숫자들은 실험 설계용 입력이지 유체의 모든 점에 대한 허용 범위가 아니다. 순수 유체 임계/삼중점 근처 수치는 기존 조사와 공식 유체 문서의 기준점을 사용하되 실제 사용하는 EOS의 수치 임계점을 재평가한다. 물 https://coolprop.org/fluid_properties/fluids/Water.html ; N₂ https://coolprop.org/fluid_properties/fluids/Nitrogen.html ; CO₂ https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html ; CO₂ 새 EOS https://doi.org/10.6028/NIST.IR.8608 .

| 추가 시험군 | T [K], p [MPa] 또는 상대 격자 | 사전 기대 판정 |
|---|---|---|
| 물 삼중/포화 | T=[250,273.15,273.16,273.17,300,373.15], p=[0.0001,0.000611657,0.1,0.101325,1] | 안정상/동결·승화·포화 모호; Q,T, p,Q, T,ρ의 사후 검사도 반드시. #3394의 정확한 T,ρ 입력 추가. |
| 물 임계 | T=647.096+[-1,-0.1,-0.01,-0.001,0,0.001,0.01,0.1,1], p=22.064×[0.99,0.9999,1,1.0001,1.01] | 조건수, 수치 임계점, 미분·상 일치. 큰 양수 cp 자체를 결함으로 취급하지 않음. |
| CO₂ 임계 | T=304.1282+[-0.5,-0.1,-0.01,0,0.01,0.1,0.5], p=7.3773×[0.99,0.9999,1,1.0001,1.01] | 기존/대체 EOS를 나누고, T,ρ 등온선도 함께 측정(Fig.25–26 비교). 압력 경계는 사용 모델로 재계산. |
| N₂ 임계 | T=126.192+[-0.5,-0.01,0,0.01,0.5], p=3.3958×[0.99,0.9999,1,1.0001,1.01] | EOS/점도/열전도 독립 유효 영역과 조건수 검사. |
| 각 순수 유체의 포화 상대 격자 | 해당 EOS의 Tc 이하·동결선 위 T에 p=p_s(T)×[0.99,0.9999,0.999999,1,1.000001,1.0001,1.01]; 별도 Q=[0,0.1,0.5,0.9,1] | 두 상 경계의 양쪽을 서로 다른 상으로 분류, T,p 중복 자유도와 품질 모호 거부. Q=0,1의 포화 끝값은 별도 계약. |
| 혼합물 공개 반례 | §3의 #3448, #3342, #3585, #3346, #3531 입력을 full precision으로 재현 | 상, r_z,r_f, EOS 지정량, Gibbs/TPD, 냉간/열간 초기값. |
| 습공기 | T=[273.15,273.16,273.17,293.15,393.15], p=[0.089,0.101325,0.2], RH=[0.01,0.1,0.999,1,1.001]; 위 습구 공백 입력 추가 | 이슬점/서리점, 습구 역산의 무해, 응축모델 유무, 건공기 기준 및 RH round-trip. |
| 비압축 글리콜 | MEG/MEG2 각각 Tmin/Tmax 및 x_min/x_max 안팎, 농도별 동결선 ±0.1 K, bubble 측 | 농도 basis, 동결/기화 및 유효범위가 모두 맞아야 허용. |

실제 CO₂ 새 EOS와 옛 EOS 간 미분 이상 검사는 p,T만으로 누락될 수 있으므로 T,ρ 격자를 추가한다. 2026 NIST IR 8608 Fig.25의 T=Tc+0.1 K와 Fig.26의 T=304.3 K에서 ρ/ρc=[.88,.90,.95,.99,1,1.01,1.05,1.10,1.12]를 제안한다. 기존 공식의 비물리적인 형상이 나타난다는 보고와 실제 해당 점의 cp/압축성 숫자를 구분한다. 우리 설치본의 계산값: not found. https://doi.org/10.6028/NIST.IR.8608 .

### 7.2 매 점에서 추가할 경로 시험과 음성 대조군

- fresh 상태 객체 vs 같은 유체 객체 재사용 vs 다른 유체/조성을 직전에 사용한 객체, 명시적 상 reset 전후. #3468/#3555 근거.
- T,p → p,h / p,s / T,ρ → 원상태; 단상/2상/의사순수/실제 혼합물별 지원 입력 행렬. #3342/#3467 근거.
- 같은 정밀 입력을 전진/후진 sweep에서 warm start와 cold start로 각각 호출. R436A #3585 및 #3531 입력 원래 자릿수를 보존. 목표 상태와 실제 분기 선택을 비교한다.
- 잘못된 조성 정규화, phase flag 반전, 틀린 참조 기준, NaN, ±Inf, 오류/경고, 잘못된 센티널, 음의 점도 및 음의 절대압(일반 안정 상태), 상관식 표의 범위 밖, 캐시의 이전 성공값, 두 상이 같은 근, fugacity 일치하지만 r_z≠0 등 음성 사례를 주입한다.
- 의도적으로 비물리적 근을 반환하는 테스트 대역과 실제 라이브러리 보고를 분리. 정상적 해가 있어야 하나 solver 실패하는 NIST 메탄/프로판 사례를 false-reject 대조군으로 포함한다.

근거 URL: https://github.com/CoolProp/CoolProp/issues/3468 ; https://github.com/CoolProp/CoolProp/issues/3555 ; https://github.com/CoolProp/CoolProp/issues/3342 ; https://github.com/CoolProp/CoolProp/issues/3467 ; https://github.com/CoolProp/CoolProp/issues/3585 ; https://github.com/CoolProp/CoolProp/issues/3531 ; https://pages.nist.gov/REFPROP-docs/ .

### 7.3 미분 검사는 상경계에서 중앙 차분을 강제하지 않는다

단상 열역학 변수 $X$와 미분할 물성 $Y$에 대해

$$
D_hY=\frac{Y(X+h)-Y(X-h)}{2h},\qquad
r_D(h)=\frac{|D_{\rm API}-D_hY|}
{\max(|D_{\rm API}|,|D_hY|,s_D)}.
$$

$h$와 $X$는 같은 단위, $D$와 $s_D$는 $Y/X$ 단위, $r_D$ 무차원. $s_D>0$는 물성별 스케일이다. 한 개 h에서 일치하는 것으로 합격시키지 않는다. h,h/2,h/4의 차분을 비교하며 양 끝점 및 중간 상태가 모두 같은 유효 상에 있어야 한다. 단상 도함수가 필요하지만 stencil이 포화선/동결선/수학적 region 경계를 건너면 한쪽 미분 또는 모델의 해당 상 경계 도함수를 별도로 요청한다. 지원하지 않으면 거부한다. 두 상의 equilibrium derivative, frozen derivative, saturation derivative, 단상 partial derivative를 이름과 차원으로 구분한다. 근거: https://coolprop.org/coolprop/LowLevelAPI.html ; https://doi.org/10.1006/jcph.1996.0162 ; https://iapws.org/faqs/faq2 .

제안 수치 관문은 r_z=10⁻⁸, 정상 단상의 무차원 지정량 잔차 10⁻⁷, FD 비교 초기 10⁻³ 등을 시작 후보로 삼되, 이들은 본 연구가 정한 테스트 허용치이지 공개 표준이 아니다. 상분율이 극소이거나 조성이 0에 근접한 경우, 임계 조건수가 큰 경우, 수치 오차가 허용치와 비슷한 경우에는 재시도하거나 불확실로 분류한다. 프로젝트 승인 물성별 절대/상대 공차: not found. 출판 정확도와는 별개로 관리한다.

## 8. 공통 물리 엔진의 거부 계약 변경안

### 8.1 삼진 판단: 허용, 명시적 조건부, 거부

기본 반환은 다음의 구조체로 한다. 이것은 프로젝트 설계 제안이다.

~~~text
PropertyResult {
  status: ACCEPT | CONDITIONAL | REJECT
  reason_codes: [...]
  value, unit, basis, actual_state, actual_phase
  requested_state, input_pair, root_count, chosen_branch
  eos_id, transport_model_id, version, coefficient_hash
  reference_state_id, composition, input_domain, resolved_domain
  backend_warning, backend_error, physical_residuals
  uncertainty, uncertainty_definition, validation_dataset
  source_urls, cache_key, history_id
}
~~~

CONDITIONAL은 모델·물성·상·외삽 구간과 사용 목적에 대해 명시 승인된 경우에만 숫자를 사용할 수 있다. 원칙적으로 안전/제약 충족 최종 판정에는 포함하지 않는다. REJECT에서는 이전 성공값으로 대체하거나 오류를 0으로 치환하지 않는다.

| 코드 | 판정 이유 | 처리 |
|---|---|---|
| IDENTITY_UNKNOWN / BASIS_MISMATCH | 유체·조성·질량/몰 기준·단위·참조 기준 불명 | 모델 선택/입력 단계로 되돌림 |
| DOMAIN_UNKNOWN / EXTRAPOLATION | 문서의 물성별 유효 영역 외부, 자료 부재, -117 등 추정 경고 | 기본 거부, 별도 승인 시에만 조건부 표시 |
| PHASE_UNDERSPECIFIED / PHASE_MISMATCH / MULTIPLE_ROOTS | 상경계 정보 부족, 다가 역함수, 불안정한 강제상 | 품질/에너지/조성/branch 입력 추가 |
| FLASH_NO_CONVERGENCE | 물리 상태 유무와 별개로 해석기 실패 | 승인된 다른 알고리즘에서 동일 상태 검증; 임의 단상 fallback 금지 |
| WRONG_ROOT / TRIVIAL_SPLIT / MASS_BALANCE | Gibbs/TPD, 두 상 근 구분, 조성수지 실패 | 해당 값 폐기, 원인 로그 |
| CRITICAL_ILL_CONDITIONED / DERIVATIVE_UNDEFINED | 입력 불확실성의 증폭 또는 요구 미분이 정의되지 않음 | 다른 상태쌍/해석 모델/실측으로 보완 |
| NONFINITE / INVALID_SIGN / CONSISTENCY | 물성별 비정상 부호·비유한·항등식/지정값 불일치 | 요청 물성 및 의존 모델을 거부 |
| STATE_CONTAMINATION / REFERENCE_NOT_APPLIED | 동일 상태의 호출/복원 경로별 차이 | 상태 객체 격리, 캐시 무효화, replay 검증 |
| PROPERTY_UNCERTAINTY_UNKNOWN | 출판/실측 오차 또는 사용 목적 한계 미정 | 탐색용 결과와 검증된 결과를 구분 |

근거: https://refprop-docs.readthedocs.io/en/latest/DLL/legacy.html ; https://coolprop.org/coolprop/LowLevelAPI.html ; https://github.com/CoolProp/CoolProp/issues/3585 ; https://github.com/CoolProp/CoolProp/issues/3468 ; https://doi.org/10.1007/s10765-023-03261-8 . reason code 자체는 본 보고서의 제안이다.

### 8.2 상경계 guard는 계측 오차 및 사용 목적에서 유도해야 한다

순수 유체에서 안정한 기액 범위라 가정하면 $d=p-p_s(T)$ [Pa]. 입력 오차가 작고 국소 선형화가 타당할 때,

$$
u_d^2\simeq u_p^2+
(p_s')^2u_T^2-2p_s'\,\mathrm{Cov}(p,T)+u_{p_s,\rm model}^2.
$$

$p_s'$ [Pa/K], $u_p,u_{p_s,\rm model}$ [Pa], $u_T$ [K], 공분산 [Pa K]. 마지막 항은 입력과 모델 오차가 독립일 때의 표현이며, expanded uncertainty를 표준편차와 혼용하지 않는다. $|d|\le k u_d$ 또는 상태 구간이 경계를 포함할 때 일반 단상 보증을 거부한다. k는 위험 수준, 분포 및 프로젝트 승인에 따라 정한다. 임계/다상처럼 선형화가 깨지면 경계 구간/분포 전파 또는 다른 상태 표현을 사용한다. 출처: JCGM 100:2008 및 JCGM 101:2008, https://www.bipm.org/en/committees/jc/jcgm/publications ; IAPWS 포화 경계 https://iapws.org/technical-guidance/release/IAPWS-95 .

기존 조사의 고정 5 K/2% 임계 guard와 0.001 포화 상대 guard는 출발점으로는 쓸 수 있지만 모든 유체/물성에 대해 검증된 임계 거부 범위는 아니다. 예를 들어 2026 CO₂ 보고서의 문제 영역은 특정 미분량과 밀도 범위에 의존한다. 질소 열전도율/물의 음속과 같은 물성에는 각각 별도의 불확실성 지도가 필요하다. https://doi.org/10.6028/NIST.IR.8608 ; https://doi.org/10.1007/s10765-025-03516-6 . 실제 센서 및 공장 목적별 임계 guard 보증: not found.

### 8.3 공정에 미치는 영향

| 우리 엔진에서 적용할 위치 | 실패할 수 있는 가정 | 변경 |
|---|---|---|
| 진공 pump-down | 수증기/질소 조성을 고정한 이상기체, 극저압 외삽만으로 배기 가능; 응축/희박기체는 무시 | 조성/분압/응축 또는 승화 경계 확인. EOS 유효성 외에도 연속체 가정과 펌프 모델의 별도 적용성 검토. 실제 장비 Knudsen 범위 not found. |
| 순환 가열/건조 배관 | 고정 총유량에서 모든 구간 동일 액상 또는 기상, 밀도/점도 단순 lookup | 구간의 T,p 변화 및 상 경계 이벤트마다 유효성 검사. 수송물성 독립 검증. |
| 다공질 건조 및 입구 습도 | 건조공기 질량 기준과 습공기 기준 혼용, RH≥1을 1로 잘라서 유지 | 습도수지, 응축/잠열 및 표면 온도 이슬점 제약을 명시. 공극 비평형 모델의 적합성은 별도. |
| 열처리 및 반응/흡착 | 물성표 엔탈피 기준이 모듈 경계에서 같다는 가정 | 기준점 에너지 검증과 종별 기준/반응열, 데이터 범위 교집합. |
| 임의 3D 배관 및 변수 탐색 | 목적함수에서 거부된 상태를 높은/낮은 벌점 숫자로 자동 대체 | 불가능/미지원/비수렴/불확실을 분리한 제약 판정. 솔버의 시도점 오류를 실제 장비 불가능과 혼동하지 않음. |
| FMI 및 저장/복원 | FMU 상태 저장만 성공하면 외부 물성 backend의 숨은 상태까지 복원됨 | backend 버전/유체/조성/기준/phase mode/경고/캐시/branch를 포함한 replay. FMI 상태 저장 기능은 capability와 인스턴스 조건을 확인. |

이는 사용자 제공 엔진 범위에 대한 설계 판단이다. 근거: 습공기/포화 https://coolprop.org/fluid_properties/HumidAir.html ; REFPROP 수송/범위 https://refprop-docs.readthedocs.io/en/latest/DLL/legacy.html ; 상태 오염 https://github.com/CoolProp/CoolProp/issues/3468 ; FMI 3.0.2 https://fmi-standard.org/docs/3.0.2/ . 이 보고서로 실제 3D 배관, 건조, 표면 반응의 성능이나 정확도를 검증했다고 하지 않는다.

### 8.4 판정 계약과 부정적 결과의 보존

검증 표본을 (expected_accept, expected_reject, expected_conditional, oracle_unknown)으로 분리한다. 거부가 예상된 점 N_r 중 성공한 점의 수를 N_ra, 허용이 예상된 점 N_a 중 거부된 점을 N_ar라 하면

$$
{\rm unsafe\_accept\_rate} = N_{ra}/N_r,\qquad
{\rm false\_reject\_rate}=N_{ar}/N_a .
$$

독립 근거가 없는 oracle_unknown을 임의로 합격·실패 분모에 넣지 않는다. 거부/오류/미지원으로 빠진 상태 수, 대상 물성/상/버전, 모든 격자점을 보존한다. 기본 P0 회귀에서는 사전 정의한 명백한 거부 상태의 unsafe accept 0건을 권고한다. 이는 전체 연속 영역의 무오류 보장이 아니라 테스트 범위의 조건이다. 실제 안전률/실패율의 신뢰구간이나 프로젝트 사용 빈도에 대한 데이터 not found. 이 지표는 프로젝트 설계 제안이다.

검증을 네 관문으로 분리한다.

1. 수식·단위·계수 및 reference point의 구현 일치.
2. 상/조성/근/수송물성/도함수/범위 및 이력에 대한 반증 테스트.
3. 독립 실험 데이터의 물성별·상별 정량 정확도와 불확실성. 상관식에 사용된 데이터를 holdout으로 세지 않는다.
4. 실제 공정/장비의 제약 충족, 에너지 수지, 동적 상 전환 및 replay.

1,2만 통과하고 3,4를 실행하지 않은 경우 기존 자체 성숙도 또는 독립 정확도에 자동 가점하지 않는다. 기준 데이터의 품질 논쟁: https://doi.org/10.1021/ie401646j ; https://trc.nist.gov/ThermoML/ . 기준 EOS 자체의 미분 결함: https://doi.org/10.1007/s10765-023-03261-8 ; https://doi.org/10.6028/NIST.IR.8608 .

## 9. 한계 및 not found 장부

| 요청 또는 근거 | 상태 |
|---|---|
| 기존 webgpt.md 읽기 | 완료. 86점 물 실험과 일반 결론을 기준으로 중복을 최소화했다. |
| 공식 seed 자료 | REFPROP 직접 열람, CoolProp 원 seed cache miss 후 공식 contents.html로 확인. |
| 원논문 및 보고서 | NIST IR 8608 및 Bell 등 2023 공개 전문 텍스트, IAPWS G12-15 텍스트 열람. 일부 웹 PDF 페이지 이미지 요청이 cache miss로 실패. Marcilla 등 전문 접근 제한; 출판 초록/서지만 사용. 다른 논문의 NIST 공식 서지/초록 기반 항목은 본문에 구분. |
| 실제 CoolProp/REFPROP/Modelica/FMU 수치 실행 | not found. 실행환경에 라이브러리가 없어 CoolProp 설치 시도 실패. 68점 reduced EOS 테스트는 실행 완료했고 실제 라이브러리의 오류율은 아님. |
| 공개 이슈의 독립적 재현 및 수정 여부 검증 | not found. GitHub 원문, 버전, 코드와 보고값을 확인했으나 본 조사에서 재실행하지 않았다. closed는 모든 설치 버전 해결과 동일하지 않음. |
| CO₂ 새 EOS를 이용한 실제 혼합물 독립 검증 | not found. 2026 NIST 저자도 별도 혼합물 검사를 하지 못했다고 명시. |
| 모든 유체/상/물성에 공통적인 계수 범위, 임계 guard 및 표준 허용 오차 | not found. 무차원 축약 모델 계수와 일부 출판 불확실성만 제시. |
| 실제 공정 유체 조성·센서 공분산·운영 범위·실험 허용 오차 및 공정 독립 검증 | not found. 프로젝트 내부 진술을 외부 논문 사실로 승격하지 않음. |
| REFPROP 사용자의 실제 라이선스 및 게임 재배포 권한 | not found. 공식 접근 정책만 확인. |
| 구현 수정 또는 새로운 성숙도 점수 | 수행하지 않음. 본 보고서와 시험 제안 외의 저장소 파일은 수정 대상이 아님. |

이번 분석자의 독자적인 선택은 대표 유체를 유지하면서 냉매를 반례용으로 추가한 것, 축약 van der Waals 68점의 고정 격자 및 근 판정 임계값을 정한 것, 실사용 판정의 삼진 구조와 P0 회귀 목표를 제안한 것이다. 위 선택은 검증 목적의 제안이며 사용자 승인·표준·실측값으로 서술하지 않는다.

## 10. 반대 증거 관점이 우리 사례에 바꾸는 것 → 출처

| 변경 권고 | 뒷받침하는 근거 URL |
|---|---|
| 숫자 반환/작은 잔차 외에 물성별 유효범위, 상의 전역 안정성 및 조성수지 확인을 필수화 | https://github.com/CoolProp/CoolProp/issues/3394 ; https://github.com/CoolProp/CoolProp/issues/3448 ; https://github.com/CoolProp/CoolProp/issues/3585 |
| 다가 상태쌍은 근을 명시하고 단상 fallback/무단 반올림 금지 | https://github.com/CoolProp/CoolProp/issues/2834 ; https://github.com/CoolProp/CoolProp/issues/3342 ; https://github.com/CoolProp/CoolProp/issues/3531 |
| 임계점을 숫자 하나로 믿지 말고 EOS 미분·조건수·스케일링과 물성별 guard 적용 | https://doi.org/10.1007/s10765-023-03261-8 ; https://doi.org/10.6028/NIST.IR.8608 |
| 순수 유체 검증을 혼합물 검증으로 간주하지 않음 | https://doi.org/10.1007/s10765-020-02743-3 ; https://doi.org/10.6028/NIST.IR.8608 |
| 수송물성/버전별 회귀 및 불확실성 분리 | https://doi.org/10.1007/s10765-024-03440-1 ; https://doi.org/10.1007/s10765-025-03516-6 ; https://github.com/CoolProp/CoolProp/issues/3595 |
| REFPROP 경고/추정 계수를 명시적으로 검사; fallback은 독립적으로 검증 | https://pages.nist.gov/REFPROP-docs/ ; https://refprop-docs.readthedocs.io/en/latest/DLL/legacy.html |
| 물리적으로 타당한 준안정/응축은 별도 계약으로 허용하되 일반 외삽으로 만들지 않음 | https://www.iapws.org/relguide/Supercooled.pdf ; https://coolprop.org/fluid_properties/HumidAir.html |
| 호출 순서·참조 기준·저장 복원·캐시 독립성을 시험 | https://github.com/CoolProp/CoolProp/issues/3468 ; https://github.com/CoolProp/CoolProp/issues/3555 ; https://fmi-standard.org/docs/3.0.2/ |
| 계산표 일치/실험의 일관성 통과를 독립적 정확도와 혼동하지 않음 | https://doi.org/10.1006/jcph.1996.0162 ; https://doi.org/10.1021/ie401646j ; https://trc.nist.gov/ThermoML/ |
| 공개 코드의 무보증, 참조 DB의 별도 라이선스 및 재배포 범위 인식 | https://github.com/CoolProp/CoolProp/blob/master/LICENSE ; https://www.nist.gov/srd/refprop ; https://github.com/usnistgov/REFPROP-wrappers |
