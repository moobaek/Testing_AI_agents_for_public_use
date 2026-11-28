---
id: S102-webgpt-critic
question_id: S102
domain: semiconductor-processes
source: webgpt-critic
title: 회전 도포의 최종 막 두께와 감광액 손실
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — RESIST_COAT 행의 공정 모델·실측 연결 한계
---
# S102 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S102 비판적 연구보고서 — 스핀코팅 건조막 두께: 표준 축약 모델이 틀리는 조건과 반증 계약

조사일: 2026-11-29. Deep Research 미사용. GitHub master의 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S102/webgpt.md 를 먼저 열어 읽었다(blob SHA 81ef760a76b7604066975eb454a031479cf33eec). 기존 조사의 Emslie/Meyerhofer, Flack, Bornside 1989, Danglad-Flores, ma-P 1205, SU-8, AZ 1500 계열의 일반 설명은 재작성하지 않는다. 이번 문서는 그 모델들이 실패할 수 있는 물리·계측·판정 조건을 추가한다. 문헌 검색은 spin coating acceleration effect, early solvent evaporation, radial thickness profile, gas-phase convection, edge bead, striation, dispense volume, rheology, solvent-rich environment 등을 중심으로 수행했다.

## 0. 판정 — 모델은 채택하되 정확도 승인은 보류

**두 상태(Meyerhofer 계열) 모델을 버릴 이유는 없다. 그러나 이를 포토레지스트 전 공정에 대한 보편적 건조막 두께 예측기로 승인할 증거는 없다.** 초기 액막이 완전히 젖어 있고, 점성 유출과 증발의 폐쇄식이 해당 장비와 재료에서 검증되었을 때의 평균 두께 모델로 제한한다. 회전 이력, 배기, 젖음 실패, 막 내 농도 구배, 에지 형상, 잔류 용매와 측정 시점 중 하나라도 바뀌면 기존 보정의 전이가 실패할 수 있다. 특히 다음 논문들은 단순한 RPM 스핀 곡선의 외삽, 일정 증발계수, 균일막 추정에 대한 직접적 반례 또는 제한을 제공한다. https://doi.org/10.1002/pen.760300309 ; https://doi.org/10.1016/j.ces.2005.12.018 ; https://doi.org/10.1038/s41428-026-01157-6 ; https://doi.org/10.1063/1.353368

증거 분류: [확립] 정의, 보존식 또는 명시 조건에서 관측된 사실; [관행] 공급사·실험시설 방법; [제한] 실험적 실패 또는 적용 조건; [논쟁] 경쟁 메커니즘의 구분이 충분하지 않은 경우; [제안] 본 보고서의 설계·유도·검증 계약; [not found] 조사 범위 내 요청 근거를 찾지 못했다는 뜻이다. 논문 초록에서 확인한 결과는 초록 확인이라고 표시한다. 다른 폴리머에서의 반례는 메커니즘에 대한 증거이지 실제 양산 DUV 레지스트 계수의 증거가 아니다.

| 비판 대상 | 새 반대 증거의 요지 | 증거 종류와 출처 |
|---|---|---|
| 모든 레시피에서 속도를 높이면 같은 비율로 얇아진다 | 가속이 느린 조건에서 최종 속도를 바꿔도 두께가 비슷해진다 | 실험, https://doi.org/10.1038/s41428-026-01157-6 |
| 속도 지수는 항상 1/2 | 같은 폴리머라도 용매에 따라 다르다 | 실험 초록, https://doi.org/10.1002/pen.760300309 |
| 점도만 알면 용매 종류와 배기를 생략해도 된다 | 빠른 증발에서는 초기 점도와 최종 두께의 관계가 약해진 사례 | 실험, https://doi.org/10.1016/j.ces.2005.12.018 |
| 균일한 기상 전달 계산이 균일막을 보장 | 실제 막의 반경 불균일이 계산과 불일치 | 실험 비교 초록, https://doi.org/10.1063/1.353368 |
| 평탄 웨이퍼 축약 모델을 패턴 기판에도 적용 | 작은 형상 위에서 건조 프로파일 예측 실패 | 실험 비교 초록, https://doi.org/10.1149/1.2085935 |
| 반경 평균이 맞으면 에지도 맞는다 | 다중 속도의 에지 비드가 평균과 크게 다름 | 공급사 실측 그래프, https://www.microchemicals.com/dokumente/datenblaetter/tds/merck/en/tds_az_15nxt_450cps_photoresist.pdf |

## 1. (a) 공정 경계의 숨은 가정 — 측정한 값과 모델에 필요한 값이 다르다

### 1.1 계측에 실패하면 모델이 틀려도 알아낼 수 없다

[제안] 하나의 코팅 공정은 dispense → wetting/spread → acceleration → main spin → deceleration → dwell로 분해한다. soft bake는 독립 공정 또는 독립 서브모델로 둔다. '건조막'은 최소한 (i) 스핀 종료 시 실제 두께, (ii) 완전 무용매 등가 고형분 두께, (iii) 지정 베이크와 냉각 후 실측 두께 중 무엇인지 명시해야 한다. Iino와 Ougizawa의 2026년 연구는 측정 전 상온 진공 건조를 24시간 이상 시행했으므로, 그 결과를 스핀 종료 직후 두께라고 인용하면 다른 관측량을 검증하게 된다. https://www.nature.com/articles/s41428-026-01157-6

| 입력 | 측정 계약 (제안) | 흔히 빠지는 실패 조건 및 근거 |
|---|---|---|
| 회전수 N(t) [rpm], 각속도 ω(t)=2πN/60 [rad/s] | 엔코더 시간 로그, dispense 시점과 동기화, 가속·감속 포함. rpm/s와 rad/s²를 구분한다. | 같은 최종 RPM이라도 정적 분사와 동적 분사, 가속 이력이 다르면 다른 결과. https://doi.org/10.1038/s41428-026-01157-6 |
| 동적 점도 η(w,T,γ̇) [Pa·s], 밀도 ρ [kg/m³] | 농도별 aliquot에 대해 온도 제어 회전형 레오미터, 전단률 sweep과 반복 측정. η/ρ=ν [m²/s]. rpm은 레오미터 형상 없이는 전단률이 아니다. | 고형분 농도와 점도를 동시에 바꾸면 원인 분리 실패. 동일 농도·상이 분자량을 비교한 실험: https://doi.org/10.1016/j.ces.2005.12.018 |
| 용매 질량분율 w_v=m_v/(m_v+m_s) [kg/kg] | 원액 질량과 독립적으로 측정한 비휘발 잔류 질량; 단일 용매가 아니면 성분별 분석. 공급 직후와 종료 시 시료를 구분한다. | 고형분 질량분율·체적분율·w/v 농도는 같지 않다. 농도 단위가 w/v인 실험: https://doi.org/10.1016/j.ces.2005.12.018 |
| 분사 체적 V_d [m³/wafer 또는 mL/wafer] | 노즐 실제 토출을 중량법 V_d=Δm/ρ로 교정. 노즐 위치와 유량·시간 이력 기록. | 적은 양은 미도포 영역, 과량은 불균일을 만들 수 있다. 시설의 교육 관행: https://www.cnfusers.cornell.edu/sites/default/files/Area-Resources/PhotolithTechniquesManual20.pdf |
| 초기 액막 h_0(r,θ) [m] 및 젖음 면적 A_w [m²] | 스프레드 종료 시 광학 측정/잔류질량과 영상. h_0=V_d/A는 손실 없고 전체 균일 도포인 특수 경우뿐이다. | 초기막을 별도 형성하는 extrusion-spin 연구는 바로 이 초기조건 불확실성을 줄이려는 실험이다. https://hdl.handle.net/1721.1/8694 |
| 증발 구동력·환경 | 웨이퍼/액체/공기 온도, 배기 유량 [m³/s], 용매 증기 농도 [kg/m³ 또는 명시된 포화도], RH, 컵 구성, 압력을 따로 기록 | 기상 환경이 동일하지 않으면 동일 회전수의 증발계수를 이식할 수 없다. https://doi.org/10.1063/1.353368 ; https://doi.org/10.1038/s41428-026-01157-6 |
| 두께 측정 | 원시 광학 스펙트럼/단차, 광학상수 모델, 기판 적층, 교정, 공간 좌표, 측정 시점, 반복과 불확도를 저장 | 단일 층 Cauchy 모델의 적합성도 재료·기판별 조건이다. 실제 계측 설정 사례: https://www.nature.com/articles/s41428-026-01157-6 |

단위 감사 예시(본 보고서 정의): 1 cP=10^-3 Pa·s, 1 cSt=10^-6 m²/s, 1 Å=0.1 nm. 3% w/v는 100 mL 용액당 고형분 3 g이며, 3 wt%는 용액 질량 100 g당 3 g이다. 밀도 측정 없이 두 값을 같게 처리하지 않는다. 두께 차이를 wt%로 바로 바꾸는 것도 금지한다.

### 1.2 공급량 감소의 양면성: 물성 모델과 생산 비용 모델의 연결

[제안] 건조 고형분의 전 웨이퍼 질량 상한은 물질수지로 확인할 수 있다.

$$
M_{s,\mathrm{film}}=\int_{A_w}\rho_s h_{s}(r,\theta)\,dA
\le \rho_0 V_d w_{s,0}.
$$

여기서 ρ_s는 건조 고형분 밀도 [kg/m³], ρ_0는 공급 용액 밀도, w_s,0는 비휘발분 질량분율, h_s는 무용매 등가 두께 [m]이다. 별도 재료 공급·반응이 없다는 가정이다. 질량 수율 Y_s=M_s,film/(ρ_0 V_d w_s,0)는 무차원이다. 젖음률 f_w=A_w/A_wafer를 함께 기록한다. f_w가 미달인데 전체 면적을 균일막으로 강제하는 것은 생산량·재료비·결함의 동시 오판이다.

[관행] Cornell NanoScale Facility에서 공개한 Photolithography Techniques 매뉴얼(저자 및 해당 판의 정확한 발행연도 not found)은 투입량의 최적화에 실제 코팅 시험이 필요하다고 설명한다. https://www.cnfusers.cornell.edu/sites/default/files/Area-Resources/PhotolithTechniquesManual20.pdf

[확립/제한] Sangjun Han(2001), MIT 기계공학 박사학위논문, Modeling and analysis of extrusion-spin coating: an efficient and deterministic photoresist coating method in microlithography. 기존 방식의 과량 공급·불확정 초기막을 해결하기 위해 초기층을 형성한 뒤 회전시키는 실험이다. 해당 연구에서도 증발 관리가 중요했다. https://hdl.handle.net/1721.1/8694 ; https://dspace.mit.edu/entities/publication/433422cb-f173-4c4f-8664-7f7a7760b31f

[제안] 모델에 분사량이 더 이상 두께에 영향을 주지 않는 영역과 공급 부족 영역을 모두 넣어야 한다. 전자는 현장 실험에서 기울기 ∂h_d/∂V_d≈0인지 확인한다. 후자는 젖음률/결함으로 판정한다. 예를 들어 분사량을 줄여도 평균 두께가 같은 경우, 소비량을 낮추는 레버의 효과는 두께가 아니라 수율과 폐액량에서 나타나야 한다. 제품별 최소 공급량의 독립 공개 실측과 DUV 제품별 접촉각·젖음률의 결합 데이터는 not found.

## 2. (b) 경쟁 지배식 — 왜 같은 두께 지수가 같은 물리를 뜻하지 않는가

### 2.1 기존 모델을 반증 가능한 가설로 변환

기존 일반 조사 모델의 출처: A. G. Emslie, F. T. Bonner, L. G. Peck (1958), Journal of Applied Physics 29, 858–862, https://doi.org/10.1063/1.1723300 ; D. Meyerhofer (1978), Journal of Applied Physics 49, 3993–3997, https://doi.org/10.1063/1.325357 .

[확립/조건부] 축대칭 평탄막, 완전혼합, 비압축성, Newtonian, no-slip, 자유표면 전단 무시, 준정상 유동 가정에서 h=S+L, c=S/h라 두면 다음의 두 상태 모델이 성립한다.

$$
F=\frac{2\omega(t)^2h^3}{3\nu(c,T)},\quad
\dot S=-cF,\quad
\dot L=-(1-c)F-E,\quad E\ge0.
$$

S,L: 각각 고형분과 용매의 등가 두께 [m], c: 체적분율 [1], ν: 동점도 [m²/s], F,E: 각각 유출 및 증발에 의한 두께 감소율 [m/s], t: 물리시간 [s]. 증발은 용매만 제거한다. 이성분·체적 가산 가정이다. 현 모델이 틀리는 것은 질량수지 자체가 아니라 F와 E를 닫는 가정이다.

[제안/유도] 다음 무차원 비율로 전이 사건을 정의한다.

$$
\Lambda(t)=F/E=\frac{2\omega^2h^3}{3\nu E}.
$$

E>0일 때만 정의한다. Λ≫1이면 유출 지배, Λ≪1이면 증발 지배. Λ=1이라고 이후 고형분 유출이 정확히 0은 아니다. 종료 시각 t_f와 최초 전이 시각 t_x 사이의 추가 고형분 손실은

$$
\Delta S_\mathrm{post}=\int_{t_x}^{t_f} c(t)F(t)\,dt,\qquad
\epsilon_\mathrm{stop}=\Delta S_\mathrm{post}/S(t_x).
$$

이는 두 상태 보존식의 적분으로서 본 보고서의 유도이다. 물리적 유동이 이후 되살아나는 재가속, 재분사, 온도 변화가 있으면 최초 교차점에서의 종료는 더 위험하다. 빠른 계산기의 조기 종료는 이 잔여 손실 상한이 사용 목적의 허용오차 이하라는 증거가 있어야 한다. 범용 기준값은 not found. 근거 모델과 전이 근사: https://doi.org/10.1063/1.325357 ; https://doi.org/10.1016/j.ces.2018.01.012 ; 가속을 포함한 교차점 계산의 최근 사례: https://doi.org/10.1038/s41428-026-01157-6

### 2.2 1/2 지수의 비식별성

[제안/유도] 전이 두께 근사에서 E=aω^p, ν_0 및 c_0가 속도에 무관하면

$$
h_d\simeq c_0\left(\frac{3\nu_0a}{2}\right)^{1/3}\omega^{-(2-p)/3},\qquad
b=-\frac{d\log h_d}{d\log\omega}=\frac{2-p}{3}.
$$

p는 증발률의 속도 지수, a의 단위는 m·s^(p-1) (rad 무차원), b는 막 두께의 유효 속도 지수 [1]. p=1/2일 때 b=1/2. p=0이면 b=2/3이다. 이러한 대수 관계는 해당 전이 가정의 결과이지 모든 실험의 b를 p로 역추정할 수 있다는 뜻이 아니다. 근거 식: https://doi.org/10.1063/1.325357 ; https://doi.org/10.1016/j.ces.2018.01.012

[논쟁/경쟁 이론] C. J. Lawrence (1988), The mechanics of spin coating of polymer films, The Physics of Fluids 31(10), 2786–2795. 공개 초록의 확산 경계층 근사는

$$
h_d\sim K C_0(\nu_0D_0)^{1/4}\omega^{-1/2}.
$$

C_0 초기 폴리머 농도(이 관계에서는 무차원으로 해석), D_0 초기 용질 확산계수 [m²/s], ν_0 [m²/s], K 무차원 계수(원문 초록에서 order unity). 이 이론도 속도 지수는 1/2이지만 확산계수에 의존하고, 초록에서 증발률이 ω에 비례한다는 결과를 제시한다. 제한된 실험과 일치한다고 보고했을 뿐 보편적 검증은 아니다. https://doi.org/10.1063/1.866986 ; https://cir.nii.ac.jp/crid/1361137043788829312

따라서 b≈0.5만으로 E∝√ω나 완전 혼합을 확인했다는 결론은 성립하지 않는다. 두 모델을 구분하려면 액막 두께 이력, 잔류 용매, 독립 확산 및 증발률을 측정해야 한다. 단순 전이식에서 관측값 h_d와 c_0 및 ω만 알면 ν_0a의 곱이 정해질 뿐 ν_0와 a가 각각 식별되지 않는다. 로그 민감도는 ∂ln h_d/∂ln ν_0=∂ln h_d/∂ln a=1/3이라 동일 열을 갖는다. 초기 물성 또는 증발률을 독립 측정하지 않고 두 계수를 동시에 역산하는 피팅은 여러 해를 허용한다. 이는 위 식에서 직접 유도한 식별성 분석이다.

### 2.3 가속: 최종 속도만 쓰는 식이 틀릴 때

[확립/조건부, 본 보고서 유도] E=0, ν 일정인 완전 혼합 기준 문제에서 시간 가변 속도를 적분하면

$$
h(t)^{-2}=h_0^{-2}+\frac{4}{3\nu}\int_0^t\omega(s)^2ds.
$$

선형 램프 ω=αt, α [rad/s²], t_r=ω_f/α이면 램프의 적분값은 ω_f²t_r/3이다. 램프 전체를 처음부터 ω_f로 계산하면 ω_f²t_r로 3배 과대평가한다. 이는 증발과 농도 변화를 제외해도 생기는 구현 오류다. 실제 휘발막에서는 추가로 램프 중 농도 상승이 생긴다. 기초식 https://doi.org/10.1063/1.1723300 ; 가속 실험 https://doi.org/10.1038/s41428-026-01157-6

[제안] A=t_r/t_x를 상태 분류 지표로 쓴다. t_x>0이고 전이가 존재하는 경우에 한한다. A≥1이면 본 회전 진입 전 전이가 일어났다는 의미이므로 최종 RPM 기반 대수식을 자동 사용하지 않는다. A<1만으로 유효성이 증명되는 것은 아니며 충분히 작은 값의 범위는 실험으로 정한다. 이 지표는 Iino/Ougizawa의 교차점 설명에서 착안한 본 보고서의 계약이지 그 논문의 보편 임계값이 아니다. https://doi.org/10.1038/s41428-026-01157-6

### 2.4 공간 및 깊이 방향의 실패를 드러내는 식

[제안/윤활 근사에서 유도] 반경별 축대칭 모델의 기본 유량 q에 압력과 표면 전단을 추가하는 방법:

$$
q=\frac{h^3}{3\eta}(\rho\omega^2 r-\partial_r p)
+\frac{h^2}{2\eta}\tau_s,\qquad
\partial_t h=-\frac1r\partial_r(rq)-E(r,t).
$$

r: 반경 [m], q: 단위 원주 길이당 유량 [m²/s], p: 압력 [Pa], η: 동적 점도 [Pa·s], τ_s: 기체 전단과 표면장력 기울기에 의한 접선응력 [Pa], E [m/s]. 예를 들어 마랑고니 응력은 τ_M=∂σ/∂r이며 σ [N/m]. 곡률과 젖음 경계는 별도 폐쇄식이다. 비축대칭 줄무늬는 r만 있는 고리 모델로도 표현 불가하다. 기본 유출식 출처 https://doi.org/10.1063/1.1723300 ; 마랑고니·표면 불안정의 근거 https://doi.org/10.1021/la401106z ; 기상 공간 불균일 반례 https://doi.org/10.1063/1.353368

[제안/차원 분석] 두께 방향 완전 혼합 실패의 경보는 액상 확산시간과 증발시간을 비교한다.

$$
t_D=h^2/D_l,\quad t_E=h/E,\quad Pe_e=t_D/t_E=Eh/D_l.
$$

D_l은 액막 내 조성 확산계수 [m²/s]로 기체 중 증기 확산계수와 다르다. Pe_e≪1이면 확산이 빠른 편이고, Pe_e가 커지면 표면과 벌크의 농도를 하나로 놓는 가정을 재검토한다. 숫자 1은 시간척도 동등점이지 제품의 승인 경계가 아니다. D_l(c,T) 측정 없이 이 경보의 신뢰도를 주장할 수 없다. Bornside, Macosko, Scriven (1989), Journal of Applied Physics 66, 5185–5193의 깊이 방향 skin 모델(기존 조사) https://doi.org/10.1063/1.343754 ; 경쟁 이론 https://doi.org/10.1063/1.866986

## 3. (c) 실패 사례와 수치 범위 — 적용 영역을 좁혀야 하는 이유

### 3.1 동일 폴리머라도 속도 지수가 달라진다

[확립/실험 초록] K. J. Skrobis, D. D. Denton, A. V. Skrobis (1990), Effect of early solvent evaporation on the mechanism of the spin-coating of polymeric solutions, Polymer Engineering & Science 30(3), 193–196. Thermid IP-600 isoimide 전구체, 다섯 단일 용매, 600–7000 rpm, 회전 15 s. NMP에서 b=0.97, 2-methoxyethyl ether에서 b=0.57이었다. 같은 폴리머에 단일 지수를 부여하는 가정의 반례다. https://doi.org/10.1002/pen.760300309 ; https://4spepublications.onlinelibrary.wiley.com/doi/abs/10.1002/pen.760300309

[제안/계산] 속도를 두 배로 바꿀 때 0.5 지수 모델은 두께비 0.7071을 예측한다. b=0.97이라면 0.5105, b=0.57이라면 0.6736이다. 첫 번째 경우 동일 기준점에서 예측/실측의 비는 2^0.47≈1.385(약 +38.5%)가 된다. 원 실험의 새 측정값이 아니라 보고된 지수로부터 계산한 반사실적 오차이다. 회전수를 두 배 바꾸는 실제 TAKT 레버의 효과가 크게 틀릴 수 있음을 의미한다. 정확한 원 논문의 물성 표·기기 불확도는 공개 초록에서 not found; 전체 PDF 열람 시도는 접근 제한.

### 3.2 빠른 증발에서 RPM 효과와 점도 효과가 약해진 경우

[확립/실험] P. Yimsiri, M. R. Mackley (2006), Spin and dip coating of light-emitting polymer solutions: Matching experiment with modelling, Chemical Engineering Science 61, 3496–3505. xylene 기반 LEP 용액에서 GYRSET 덮개 유무로 증발 조건을 바꾸었다. 초기 가속 500 rpm/s, 회전 60 s. 빠른 증발에서 solution 2의 1500–3000 rpm 구간은 평탄화되고, Fig. 6에서 초기 점도가 다른 세 용액의 두께 차이가 작은 경향이 보인다. 느린 증발에서는 초기 점도의 영향이 더 뚜렷했다. https://doi.org/10.1016/j.ces.2005.12.018 ; 원문 https://www.malcolmmackley.com/wp-content/uploads/2012/11/Yimsiri-Spin-and-dip-2006.pdf

**문헌 내부 수치 감사:** 같은 논문의 본문 §4는 b=0.4–0.9, 빠른 증발 solution 2에 b=0.41이라고 서술한다. 그러나 원문 p.3499 Fig. 5의 캡션을 화면으로 확인하면 fast solution 1/2는 0.75/0.33, slow solution 1/2는 0.58/0.94라고 인쇄되어 있다. 원 데이터와 회귀 구간이 없어 어느 수치가 올바른지 not found. 반올림이나 다른 피팅 구간인지 추정하지 않는다. 수치 일관성 문제 자체를 기록하며, 이 계수는 양산 기본값으로 쓰지 않는다. 출처 동일 원문의 §4 및 Fig. 5.

[제안] viscosity lever를 고형분 농도 변경으로 모의하면 두 요인의 효과를 혼동한다. 동일 농도에서 다른 분자량 또는 별도 검증된 물성 변화를 이용한 실험 팔을 만든다. '유의한 효과 없음'과 '효과가 작아 보임'을 구분한다. 위 Fig. 6은 후자이다. 점도가 독립 변수일 때의 공식 동등성 검정이나 사전 설정된 검출력은 not found.

### 3.3 최근 가속 효과 실험: 높은 속도가 무의미해지는 반례

[확립/실험] Emika Iino, Toshiaki Ougizawa (2026), Unraveling the influence of polymer spin-casting parameters on polymer thin films via experiments and numerical simulations, Polymer Journal 58, 817–826. PS/toluene, 20×20 mm Si 조각, 정적 공급 후 1 s 대기, 최종 1000–5000 rpm, 본 회전 120 s. Fig. 1–2에서 낮은 가속의 두께 증가(동적 공급 대비 거의 두 배) 및 최종 속도에 대한 평탄화가 보고된다. 논문은 가속 효과가 고속, 낮은 초기 농도·분자량, 빠른 증발에서 더 두드러짐을 보였다. https://www.nature.com/articles/s41428-026-01157-6

[제한] 연구의 동적 공급은 이미 목표 속도인 기판에 분사하는 실험이며, 단순히 정적 공급의 α→∞ 수학적 극한과 모든 경계조건이 같다고 단정하지 않는다. 이 연구에서 사용한 PS/toluene의 임계 가속 수치를 실제 DUV 레지스트로 복사하지 않는다. 논문 Fig. 2C의 기상 조건 비교에서는 환기 여부를 바꾼다. 따라서 회전 레시피와 배기를 함께 고정하지 않은 재현 실험은 원인 분리가 어렵다. 출처 동일.

[제안] 기존 S102 일반 보고서의 미사용 최종 RPM 하나를 검증하는 계획에 **동일 최종 RPM, 다른 가속 이력**을 반드시 추가한다. 단순 보간과 실패 경계 시험을 따로 판정한다.

### 3.4 잘 맞는 평균값에도 부호가 있는 실패가 남는다

[확립/실험 초록] D. B. Hall, P. Underhill, J. M. Torkelson (1998; 온라인 표기는 2004), Spin coating of thin and ultrathin polymer films, Polymer Engineering & Science 38(12), 2039–2045. Bornside–Macosko–Scriven의 단순 두께식은 시험 두께 10 nm–33 µm 범위에서 10% 이내라고 보고했다. 다만 매우 휘발성인 용매 또는 높은 초기 폴리머 농도에서는 과소 예측, 저휘발 용매 또는 매우 낮은 초기 농도에서는 과대 예측이었다. 저자들은 유출과 증발 분리의 한계로 설명했다. https://doi.org/10.1002/pen.10373 ; https://4spepublications.onlinelibrary.wiley.com/doi/10.1002/pen.10373

이는 완전한 부정 증거가 아니라 **유효한 평균 정확도 안에서도 방향성 편향이 남을 수 있다는 반증**이다. 공정 레버 선택에서는 평균 RMSE보다 방향성 편향이 더 치명적일 수 있다. 공개 초록 이외의 개별 실측과 10% 분모/오차 집계의 상세 정의, 계측 불확도는 not found. 따라서 10%를 우리의 합격 기준으로 사용하지 않는다.

[확립/실험 초록] C.-C. Chang, C.-L. Pai, W.-C. Chen, S. A. Jenekhe (2005), Spin coating of conjugated polymers for electronic and optoelectronic applications, Thin Solid Films 479, 254–260. chloroform에서 네 폴리머의 희석 용액(0.3–2.0 wt%, 0.7–27.9 cP)은 Newtonian이었다. 한 폴리머는 b=0.5, 세 종류는 b=0.4였다. 가속 구간의 영향으로 설명되었다. https://doi.org/10.1016/j.tsf.2004.12.013

같은 Newtonian 범주라도 b가 다르므로 전단률 의존성이 없다는 측정만으로 스핀 곡선을 고정할 수 없다. 다만 이들은 전자·광학 폴리머로 실제 포토레지스트가 아니며, 지수의 제품 전이 여부는 not found.

### 3.5 방사상 균일성: CFD도 실패했다

[확립/실험 비교 초록] D. E. Bornside, R. A. Brown, P. W. Ackmann, J. R. Frank, A. A. Tryba, F. T. Geyling (1993), The effects of gas phase convection on mass transfer in spin coating, Journal of Applied Physics 73(2), 585–600. 6인치 웨이퍼, 2000 rpm, 배기 100 L/min의 정상 축대칭 층류 계산은 반경에 무관한 물질전달계수를 예측했으나 실제 막 등고선에는 반경 불균일이 나타났다. 저자들은 기체 유동 불안정성의 중요성을 제안했다. https://doi.org/10.1063/1.353368 ; https://cir.nii.ac.jp/crid/1361699995940975744

[논쟁] 실제 불균일의 모든 원인이 기상 난류임을 이 초록만으로 확정할 수 없다. 계산-실험 불일치는 확인되지만 난류 인과관계의 독립 측정, 전체 막 지도 및 기기 불확도는 이번 조사에서 not found. CFD라는 이유만으로 축약 모델보다 신뢰도가 높다고 표시하지 않는다.

[확립/실험 비교 초록] Qiuyu Liu, Ying Yan, Lei Meng, Zhengyu Zhang, Ping Zhou (2022), Influence of Airflow Disturbance on the Uniformity of Spin Coating Film Thickness on Large Area Rectangular Substrates, Coatings 12, 1253. 증발 억제 및 유동 교란 실험은 기체 전단이 주된 두께 불균일 원인이라는 가설을 지지하지 않았으며, 이 연구에서는 증발의 영향이 주로 지목되었다. https://doi.org/10.3390/coatings12091253

이는 기체 유동 영향이 없다는 결과가 아니다. 기체 유동→증발 변화와 기체 유동→직접 전단은 경쟁 인과 경로다. 사각 기판 조건을 원형 Si 웨이퍼에 곧바로 전이하지 않는다. 전체 원문 접근 제한으로 구체 실험 수치 및 통계적 검정은 not found.

### 3.6 기판 단차·줄무늬: 평균 막 두께 모델의 범위 바깥

[확립/실험 비교 초록] L. M. Peurrung, D. B. Graves (1991), Film thickness profiles over topography in spin coating, Journal of the Electrochemical Society 138(7), 2115–2124. 상용 레지스트를 폭 10, 50, 100, 500 µm 형상 위에 도포하고 in situ 간섭계 및 건조 후 스타일러스와 모델을 비교했다. 가장 작은 형상에서 건조 프로파일 예측이 잘 맞지 않았다. https://doi.org/10.1149/1.2085935 ; https://collaborate.princeton.edu/en/publications/film-thickness-profiles-over-topography-in-spin-coating/

[제한] CAD 기판이 있다는 것만으로 평탄 원판 모델이 적합하다는 의미가 아니다. 단차·트렌치가 중요한 공정에서 층 위상 및 국부 막 두께를 별도 상태로 다루거나 적용 불가 처리한다. 구체 형상별 정량 오차 및 원시 프로파일은 not found.

[논쟁/이론] D. P. Birnie III (2013), A model for drying control cosolvent selection for spin-coating uniformity: the thin film limit, Langmuir 29(29), 9072–9078. 증발에 따른 조성 변화와 표면장력 기울기로 줄무늬가 증폭되는 조건을 분석했으며 박막·후막의 용매 선택 전략이 달라질 수 있다고 제안했다. https://doi.org/10.1021/la401106z ; https://scholarship.libraries.rutgers.edu/esploro/outputs/acceptedManuscript/A-Model-for-Drying-Control-Co-Solvent/991031549994704646

[제안] 회전축 대칭 모델의 낮은 RMSE가 방위각 줄무늬의 부재를 보장하지 않는다. 실제 웨이퍼에는 방위각을 달리한 원시 측정을 요구한다. 실제 양산 DUV 레지스트의 표면장력-조성 곡선과 줄무늬 증폭률의 공개 독립 계수는 not found.

### 3.7 published coefficient audit: 수치의 등급과 전이 금지

아래는 새 반례 문헌에서 확인한 범위이다. 제조사의 배합 전용 물성 또는 저자 모델 설정을 실제 공장에 독립적으로 측정된 계수라고 바꾸어 부르지 않는다.

| 수치 | 측정/설정 조건 | 성격 및 한계 | URL |
|---|---|---|---|
| b=0.57–0.97 | Thermid IP-600, 서로 다른 순수 용매, 600–7000 rpm, 15 s | 실험 피팅 범위. 용매별 회귀 불확도 not found | https://doi.org/10.1002/pen.760300309 |
| b=0.4–0.9(본문), Fig.5에는 0.33/0.58/0.75/0.94 | LEP, GYRSET 여부, 초기 가속 500 rpm/s, 60 s | 경험 피팅. 본문·캡션 불일치로 승인 보류 | https://www.malcolmmackley.com/wp-content/uploads/2012/11/Yimsiri-Spin-and-dip-2006.pdf |
| η=0.0025, 0.0085 Pa·s (solution 1, 2), 농도 1.6, 3.0% w/v | xylene, LEP F8BT/Host 1; RDS II, 20°C; Table 1 및 §2, 전체 레올로지 실험 0.5–10% w/v | 초기 독립 점도 계측 사례. 실제 DUV 레지스트·건조 직전 농도까지 외삽 불가 | https://doi.org/10.1016/j.ces.2005.12.018 |
| η=0.7–27.9 cP, b=0.4 또는 0.5 | 네 종류 conjugated polymer, chloroform, 0.3–2.0 wt% | 초록의 실측 및 피팅; 상세 기기·불확도 not found | https://doi.org/10.1016/j.tsf.2004.12.013 |
| 증발 계수 C=85, 민감도 계산 40 (원문 그림 표기 nm(rad/s)^(-1/2)) | PS/toluene, Fig.4–6; Fig.3의 Δt=0.01 s, 가상 초기막 1 mm | **모델 입력 및 민감도값**이지 동일 장비에서 독립 측정한 범위가 아니다. 식에서 E는 nm/s이므로 차원 일치 단위는 (nm/s)/(rad/s)^(1/2)여야 한다. 원문 표기 생략 여부 확인 필요 | https://www.nature.com/articles/s41428-026-01157-6 |
| 회전 점도 측정: 27°C, 50 rpm, 시료 22 mL | Iino/Ougizawa의 TVB-10 L-type rotor, PS/toluene, Supplementary Fig. S2 | 실제 계측 방법. 단일 rotor RPM은 전단률 범위 검증이 아니다. 고농도까지 완전한 원시 점도 표 및 장비 교정 불확도 not found | https://www.nature.com/articles/s41428-026-01157-6 |

위 표의 피팅 지수는 물질전달계수의 독립 측정을 대신하지 않는다. 독립적인 실제 사용 DUV 레지스트의 ν(c,T,γ̇), 액상 D_l(c,T), 다성분 증발률 E_j(c,T,ω,배기), 표면장력 σ(c,T), 유동 정지 농도, 접촉각의 공통 생산 범위는 **not found**. 강한 비Newtonian 효과 및 고농도 확산 제한의 전환점도 제품별 확인이 필요하다. 연구 대상 재료가 다르므로 이 수치들을 한 범위로 합쳐 일괄 prior를 만들지 않는다.

## 4. (d) 공개 반경 프로파일 — 에지 반례와 역추정의 함정

### 4.1 신규 자료 D-C1: AZ 15nXT (450 CPS), 200 mm wafer

AZ Electronic Materials (2009년 1월), AZ 15nXT (450 CPS) Photoresist: 제조사 발표 자료. 원문 https://www.microchemicals.com/dokumente/datenblaetter/tds/merck/en/tds_az_15nxt_450cps_photoresist.pdf

- PDF 인쇄 p.14, Coating Uniformity: 1000, 1500, 2000, 2500, 3000 rpm의 웨이퍼 지도 및 평균/상대 산포가 제시된다. 3 mm 에지 제외 조건.
- PDF 인쇄 p.15, Edge-Bead Coating Study: 동일 다섯 속도에서 x축은 에지에서 안쪽으로의 거리 [mm], y축은 막 두께 [µm]이다. 200 mm wafer이므로 x=100 mm-r이다. 전체 중심부터 에지까지의 연속 프로파일이 아니라 외곽 0–15 mm의 부분 프로파일이다.
- 그래프의 상대 산포는 계측기 불확도가 아니다. 실제 장비 교정자료, 원시 좌표·두께 표, 웨이퍼 반복수와 전체 이력, 정확한 계측 시점은 not found. 이 자료는 두꺼운 음성 레지스트의 에지 반례이지 DUV 얇은 막의 양산 기준이 아니다.

원문 p.14 표기:

| RPM | 보고 평균 [µm] | 보고 %RSD |
|---:|---:|---:|
| 1000 | 17.8 | 4.49 |
| 1500 | 13.5 | 1.36 |
| 2000 | 10.8 | 1.49 |
| 2500 | 9.0 | 0.78 |
| 3000 | 7.8 | 0.70 |

출처: 위 제조사 PDF p.14. RSD의 통상 정의는 100s_h/mean(h)이며 s_h는 해당 공간 표본의 표준편차 [µm]이다. 원문이 표본/모집단 표준편차 중 무엇을 사용했는지 not found. p.15에서는 예를 들어 1000 rpm 및 3000 rpm 모두 안쪽 평탄 영역과 다른 에지 두께가 나타난다. PDF 그림의 공개 텍스트 추출 결과에서 다섯 시리즈와 위치를 확인했지만 화면 렌더링은 cache miss였다. 수치를 원시값처럼 옮겨 쓰지 않았다. 따라서 이 자료의 상태는 **그림 위치 확보 / 원시 데이터 및 계측 불확도 not found / 디지타이징 미수행**이다.

[제안/정량적 설계] 평균 영역의 0.70% RSD를 전체 웨이퍼의 에지 모델 정확도라고 표시하면 안 된다. 에지 포함 성능과 에지 제외 성능을 둘 다 보고하고, 그 제외폭은 결과를 보기 전에 결정한다. 얇은 막과 두꺼운 막에 같은 절대 오차 한도를 적용할 이유는 없다.

### 4.2 신규 자료 D-C2: MIT extrusion-spin, 에지가 두꺼워지는 방향이 바뀌는 사례

Sangjun Han (2001), MIT Ph.D. thesis, 같은 논문. 원문 사본 https://citeseerx.ist.psu.edu/document?doi=c68f1bb24e57941ac4ec2b83e7c43f05a8572a44&repid=rep1&type=pdf ; 저장소 https://hdl.handle.net/1721.1/8694

§6.10, 인쇄 p.153–154의 Fig. 6-9 (2500 rpm) 및 Fig. 6-10 (1500 rpm)은 각각 에지-두꺼움과 중심-두꺼움 조건을 비교한다. 그림 캡션에는 약 90%의 solvent-concentrated environment로 표기되어 있으나 목차의 그림 설명에는 100%가 기재된다. 본문과 캡션의 조건을 우선하되 원시 기상 로그가 없으므로 정확한 포화도는 확정하지 않는다. Fig. 6-11에는 반경 위치별 역추정 mass transfer coefficient, Fig. 6-12에는 균일도 비교가 있다. 그림의 실제 픽셀 렌더링은 cache miss로 실패했으며 본문과 캡션을 확인한 수준이다.

[제한] 이 논문의 물질전달계수 추정은 최종 막 두께에 Bornside 관계를 적용한 역산이다. 그 계수와 같은 자료를 재사용한 두께 일치만으로 독립 검증을 주장할 수 없다. p.154–156의 절차 참조. 이 실험은 extrusion 초기층이 있는 별도 공정이다. 통상 정적 dispense 레시피의 계수로 이식하지 않는다. 실제 계측기 표준불확도, 해당 두 그림의 원시 수치, 정확한 환경 이력은 not found.

### 4.3 다른 자료와 자료 등급

| 자료 | 공개 위치 | 필요한 검증 정보 | 판정 |
|---|---|---|---|
| D-C1 AZ 15nXT | https://www.microchemicals.com/dokumente/datenblaetter/tds/merck/en/tds_az_15nxt_450cps_photoresist.pdf p.14–15 | 다섯 속도 지도와 외곽 프로파일; 원시 표 및 계측 불확도 not found | 에지 반례, 그림 추출 후보 |
| D-C2 Han MIT | https://hdl.handle.net/1721.1/8694 ; https://citeseerx.ist.psu.edu/document?doi=c68f1bb24e57941ac4ec2b83e7c43f05a8572a44&repid=rep1&type=pdf Fig.6-9/10 | 두 속도, 다른 에지 경향, 초기층/기상 조건; 원시 표 및 교정 불확도 not found | 조건 전이 실패 후보 |
| D-C3 Bornside 1993 | https://doi.org/10.1063/1.353368 | 2000 rpm, 100 L/min, 실제 막 contour; 전체 그림 위치와 다중 속도 원시값 not found | 기상 모델 반례, 다중 속도 검증 자료로 세지 않음 |
| D-C4 Peurrung/Graves | https://doi.org/10.1149/1.2085935 | 단차 위 국부 프로파일, 전체 원시값·다중 속도·교정 불확도 not found | 평탄막 외삽 반례 |
| 기존 D1 ma-P, D2 SU-8 | https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf ; https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf | 기존 보고서가 확인한 다중 RPM 반경 그림 | 신규 근거로 중복 집계하지 않음 |

**완전 요건(d): not found.** 공개 다중 회전수 그림은 있으나, 신규 자료에서 기계 판독 가능한 원시 반경 표 + 실제 계측 불확도 + 모든 입력 이력 + 독립 물성이 함께 공개된 자료를 확인하지 못했다. 그래프를 추출하더라도 그림 읽기 불확도 u_digitize와 실험 기기 불확도 u_instr는 별개이다. 전자는 축·선폭·픽셀 해상도에서 평가할 수 있지만 후자는 논문의 기기 교정과 원시 반복에서 와야 한다. 둘을 동일한 수로 대체하지 않는다.

## 5. (e) held-out 반증 시험 — 평균 하나 대신 서로 다른 실패 경로를 가린다

### 5.1 비교 모델 및 검증 목적

[제안] 기존 일반 조사의 held-out 3500 rpm 평균 두께 시험에 추가하는 비판적 검증 계획이다. 재료는 실제 TAKT 코팅 레시피에서 선택한 동일 로트 상용 레지스트와 평탄 Si로 한다. 특정 제품·노광 공정의 실제 허용오차나 가속 한계가 제공되지 않았으므로 아래 값은 **합성 설계값**이지 제조사 권장 recipe가 아니다. 장비의 승인 범위 및 물질 안전 조건을 충족하는 경우에만 수행한다. 값이 부적절하면 관측값을 가리기 전 변경하고 변경 이력을 기록한다.

- M0: h_d=h_ref(N/N_ref)^(-b) 경험식. 기준군에서만 h_ref,b를 추정.
- M1: Meyerhofer 2-state, 실제 ω(t), 독립 측정된 ν(c,T), E(c,T,ω,배기), h_0 사용. 평균만 예측 가능.
- M2: 필요 시 깊이 방향 확산 또는 유한체적 고리 모델. M1의 실패 원인을 추가 독립 계측으로 입증한 후 도입. 무조건 복잡한 모델을 승자로 만들지 않는다.

근거: https://doi.org/10.1063/1.325357 ; https://doi.org/10.1063/1.343754 ; https://doi.org/10.1038/s41428-026-01157-6 ; https://doi.org/10.1063/1.353368

### 5.2 실험 팔과 시간 이력 (사전 등록안, 미수행)

기판 지름, 장비 ID, 노즐 위치, 레지스트 로트, 온도, 기상 용매 농도, 습도, 배기, 초기 점도 및 용매 조성은 실측값을 별도 등록한다. 제품별 유효 범위는 not found이므로 먼저 저위험 사전 적격시험을 하고 그 자료는 검증에 사용하지 않는다.

| 팔 | 데이터 용도 | 본 회전 [rpm] | 목표 선형 가속 [rpm/s] | 명목 램프 시간 [s] | 시험 의도 |
|---|---|---:|---:|---:|---|
| C1 | 보정 | 1500 | 3000 | 0.5 | 평균 두께 모델 |
| C2 | 보정 | 3000 | 3000 | 1 | 평균 두께 모델 |
| C3 | 보정 | 4500 | 3000 | 1.5 | 평균 두께 모델 |
| H1 | holdout | 3000 | 3000 | 1 | 동일 조건의 새 웨이퍼·반복성 |
| H2 | holdout | 3000 | 300 | 10 | 동일 최종 속도, 느린 가속 반례 |
| H3 | holdout | 4500 | 300 | 15 | 고속·느린 가속에서 효과 평탄화 확인 |
| H4 | holdout | 3500 | 3000 | 1.1667 | 미사용 최종 속도 보간 |
| H5 | holdout | 3000 | 3000 | 1 | 장비 승인된 다른 배기 설정 Q_B, 독립 측정된 E_B 사용 |
| H6 | 별도 도메인 시험 | 3000 | 3000 | 1 | 공급량 감소·젖음률 실패 경계 (사전 적격 범위 내) |

시간 계약(제안): t=-2~-1 s 정지 공급(적격 확인된 V_A 또는 H6의 V_B), -1~0 s 정지 대기; t=0 회전 시작; 0~t_r 선형 램프; t_r~t_r+60 s 목표 RPM 유지; 이후 1 s 감속; 정지 후 5 s를 첫 관측 시점으로 한다. 실제 엔코더 이력과 환경 로그로 목표값을 대체하되 레시피 실패 여부를 따로 기록한다. 정확한 감속·정지 증발의 폐쇄식이 없으면 해당 시점의 실제 두께는 예측불가로 기록한다. M1 적용 시작의 젖은 초기막은 독립 계측으로 결정한다. 정적 공급에서 완전 젖음 전에는 균일 ODE를 시작하지 않는다. 베이크 및 진공 건조는 별도 평가 팔이며, 건조 조건과 관측 시간을 재료 적격시험에서 고정한다.

독립 물성 계측 팔: (P1) 희석 및 농후 농도별 점도/밀도와 전단률 sweep, (P2) 동일 코터에서 순수 용매 및 조성별 증발량 이력, (P3) 공급량/초기 젖음률/잔류 액막 계측, (P4) 가능하면 농도별 확산 및 잔류 용매 측정. 제품과 설비에 대해 P2나 P4가 불가능하면 not found로 남기고 해당 예측 항목을 승인하지 않는다. H5의 배기 변화는 안전·적격 범위 내에서만 허용하며 단지 모델 반증을 위해 임의 용매 증기를 축적하거나 환기를 차단하지 않는다. 근거 사례: https://doi.org/10.1038/s41428-026-01157-6 ; https://doi.org/10.1016/j.ces.2005.12.018 ; https://doi.org/10.1063/1.353368

각 팔은 예를 들어 독립 웨이퍼 5장을 계획하되, 이는 검출력 산정 이전의 예비 설계값이다. 샘플 수는 사전 적격시험의 웨이퍼 간 변동과 검출하려는 최소 효과로 확정한다. H의 측정 결과는 데이터 관리자가 가리고 C와 독립 물성만 전달한다. 모델 코드, 단위, 시간 간격, 물성 보간 범위, 입력 이력, 예측 결과 및 판정 계약을 저장·해시한 다음 H를 공개한다. 논문 그래프를 이미 열어본 경우에는 해당 자료를 진짜 블라인드라고 부르지 않는다.

### 5.3 평균, 공간, 레버 효과에 대한 반증 지표

[제안/정의] 웨이퍼 i의 좌표 j에서 측정 두께 y_ij, 예측 ŷ_ij [nm], 면적 가중치 A_j [m²]로 정의한다.

$$
\bar y_{A,i}=\frac{\sum_j A_jy_{ij}}{\sum_j A_j},
\quad e_{ij}=\hat y_{ij}-y_{ij}.
$$

$$
B=\frac1{n_w}\sum_i(\hat{\bar y}_{A,i}-\bar y_{A,i}),\quad
RMSE_{rad}=\sqrt{\frac{\sum_{ij}A_je_{ij}^2}{\sum_{ij}A_j}}.
$$

B와 RMSE 단위는 nm, n_w는 독립 웨이퍼 수. 반경 좌표를 등간격으로 샘플링해도 각 고리 면적이 같지 않다. 전체 원형 기판에서 고리 가중치는 π(r_outer²-r_inner²)이며 방위각 구역이 여러 개인 경우 각 각도 비율을 곱한다. 에지 평가 영역은 미리 고정한다. 공간 예측 능력이 없는 M1의 경우 균일 예측을 명시하고, 그 공간 RMSE가 합격해도 세부 형상 예측이 검증된 것으로 과대해석하지 않는다.

$$
e_\mathrm{edge}=\max_{j\in edge}|\hat y_{ij}-y_{ij}|\ [nm],\quad
G_\mathrm{edge}=\bar y_\mathrm{edge}-\bar y_\mathrm{interior}\ [nm].
$$

G의 부호는 중심/에지 중 어느 쪽이 두꺼운지 판단한다. 영역 내 면적 평균을 사용한다. 잔류 용매 오차는 100(ŵ_v-w_v) [percentage points], w_v의 분모는 해당 시점 막의 전체 질량이다. 평균, 잔류 용매, 젖음률, 에지 최대 오차는 각각 보고한다.

같은 최종 RPM의 가속 효과를 직접 확인하는 paired/blocked contrast(동일 로트·날짜 블록의 서로 다른 웨이퍼):

$$
\Delta_\alpha=\bar h_{H2}-\bar h_{H1},\quad
e_\alpha=(\hat{\bar h}_{H2}-\hat{\bar h}_{H1})-\Delta_\alpha.
$$

$$
\Delta_N=\bar h_{H3}-\bar h_{H2},\quad
e_N=(\hat{\bar h}_{H3}-\hat{\bar h}_{H2})-\Delta_N.
$$

단위 nm. 이때 Δ_N은 동일 가속률에서 서로 다른 목표 속도를 비교하므로 램프 시간도 달라지는 레시피 효과이다. 직접적인 속도 편미분이 아니다. 실험 배치는 순서·로트 편향을 막도록 무작위화 또는 블록화하며, 반복 측정 지점을 독립 웨이퍼 수로 부풀리지 않는다. 가속 반례의 물리 근거 https://doi.org/10.1038/s41428-026-01157-6

특히 Δ_N의 신뢰구간이 0을 포함한다고 즉시 'RPM 효과 없음'이라고 쓰지 않는다. 사전에 정한 실무적으로 무시할 수 있는 효과 δ_N [nm]에 대해 구간 전체가 [-δ_N,+δ_N] 안에 있는 경우에만 실용적 동등성을 판정하는 규칙을 제안한다. 그렇지 않으면 효과 불확실 또는 반대 효과 가능성을 표시한다. 실제 δ_N은 현장 승인 전 not found.

### 5.4 허용오차와 불확도: 결과를 보고 합격선을 늘리지 않는다

[권위] JCGM 106:2012, Evaluation of measurement data — The role of measurement uncertainty in conformity assessment. 적합성 판정과 측정 불확도에 따른 오판 위험 및 guard band를 다룬다. https://doi.org/10.59161/JCGM106-2012 ; https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf

[제안] 공정 목표 두께와 downstream 노광·현상의 허용오차에서 두께 모델의 오차 예산 T_mean, T_rad, T_edge, T_lever [nm] 및 T_solvent [percentage points]를 따로 승인한다. 사전 측정된 계측/입력 전파/수치 불확도도 등록한다. 실제 생산에 맞는 허용오차 수치와 비용 함수는 not found.

예시로 모델 오차 예산을 20 nm, 확장 비교 불확도 U=8 nm로 **가정**하면 절대 오차가 12 nm 이하일 때만 보수적 단일 비교 합격; 28 nm 초과면 불합격; 사이는 유보이다. 이는 예시 숫자이며 양산 공정의 실측 또는 규격이 아니다. 일반화:

$$
|e|+U_e\le T\ \Rightarrow pass;\qquad
|e|-U_e>T\ \Rightarrow fail;\qquad
\mathrm{otherwise}\ \Rightarrow indeterminate.
$$

U_e는 비교량에 대한 확장불확도 [nm]. u_c²=JΣJ^T로 입력 민감도 J와 공분산 Σ를 사용하고 U=k u_c로 포함계수를 정한다. 측정 오차와 공간적 막 산포를 혼용하지 않는다. 특히 RMSE·최대값·대조량의 불확도는 그 집계량에 맞춰 산정한다. 위 합격 규칙은 JCGM의 적합성 원리에 착안한 프로젝트 제안이며, 해당 문서가 이 특정 모델 판정을 강제한다는 뜻이 아니다. 근거 https://doi.org/10.59161/JCGM106-2012 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty

오류 은폐 방지: 결과를 보고 나서 에지 제외폭 변경, 불량 웨이퍼 제거, 광학 피팅 모델 변경, 농도 보정, p 선택, b 재피팅, 기준 두께 시점 변경을 금지한다. 그러한 수정이 필요하면 해당 H는 개발 자료로 바뀌며 다음 보류 웨이퍼가 필요하다. 실패 건수/전체 시도 건수를 모두 보고하고, 입력 범위 밖으로 판정한 사례를 별도로 센다. 'not found'를 통과로 집계하지 않는다.

## 6. 공통 물리 엔진에 대한 구현 판정: 틀린 값보다 유효 범위 밖을 정직하게 출력

### 6.1 한 틱 내부의 수치 실패

[제안/유도] 외부 공정 틱과 물리 적분 스텝을 분리한다. 가속 단계 등 짧은 이력이 존재하므로 평균 RPM을 넣어 한 번만 전진 Euler하면 안 된다. FΔt가 h를 초과하거나 EΔt가 L을 초과하면 음수 두께가 생길 수 있다. 다음은 상수 ν 및 각 substep의 정확 유출을 이용한 예시:

$$
I=\int_{t_k}^{t_{k+1}}\omega(t)^2dt,\quad
h^*=(h_k^{-2}+4I/(3\nu_k))^{-1/2},
\quad S^*=c_kh^*,\quad L^*=(1-c_k)h^*.
$$

증발은 E가 해당 작은 단계에서 유효한 경우 δL=min(L*,EΔt), L_{k+1}=L*-δL, S_{k+1}=S*로 반영한다. 유출 감소량과 증발 감소량을 장부로 기록한다. h=0에서 농도 분모를 평가하지 않는다. operator splitting의 순서와 간격에 따른 차이는 Δt, Δt/2, Δt/4 비교로 수치 오차 예산 안에 있는지 확인한다. 이 공식은 상수 물성 유출에 대해서만 정확하며 전체 결합 모델의 정확해가 아니다. 보존식 기반: https://doi.org/10.1063/1.1723300 ; https://doi.org/10.1063/1.325357

최소 반증 테스트: E=0에서 농도 유지, ω=0 및 E>0에서 고형분 유지, 고형분과 용매의 유출/증발 보존, 공급 부족에서 전체 균일막 생성 금지, 가속 로그 사용, step refinement, 상태 저장/복원 후 동일 물리 이력 재생. 물성 곡선 외삽 금지. ω=0이면 E=0으로 자동 강제하지 않으며 별도의 정지 증발 모델이 없으면 미검증으로 분류한다.

### 6.2 단계별 모델 승격/거절

| 상태/진단 | 제안 행동 | 실패 시 엔진 출력 |
|---|---|---|
| 전체 젖음과 빠른 가속, 독립 물성 및 동일 환경 확인 | M1 평균 모델 사용 가능 후보 | 조건별 검증 전 provisional |
| 저가속 또는 전이가 램프 중 발생 | 시간 이력 M1 실행, 대수 경험식과 분리 | 평균 예측 검증 필요 |
| 점도/농도 계수 범위 밖 또는 확산 제한 경보 | 깊이 방향 확산 모델 후보; 물성 추가 요구 | out_of_domain, 무용매 결과와 실제 잔류 용매 구별 |
| 배기 변경 및 반경별 유동 차이 | 고리 모델 E(r,t), 별도 배기 실험 | 평균만 가능, 공간 검증 불가 |
| 줄무늬, 패턴·단차, 젖음 실패, 에지 비드 | 국부 형상/표면 물리 모델 또는 결함 모델 | 단순 평균 모델로 공간 품질 합격 금지 |
| 불확도에 비해 지나치게 좁은 목표 | 측정 개선 및 판정 유보 | indeterminate |

근거: https://doi.org/10.1038/s41428-026-01157-6 ; https://doi.org/10.1063/1.353368 ; https://doi.org/10.1149/1.2085935 ; https://doi.org/10.1021/la401106z ; https://doi.org/10.59161/JCGM106-2012

이 모델의 상태 저장에는 시각, S,L, 적용 범위 플래그, 실제 회전 이력 포인터, 물성 버전, 액막 초기조건, 기상 경계조건, 수치 적분 설정, 유출·증발 누적량, 예측 관측량 식별자를 포함한다. 이는 공통 엔진의 재현·재시작 요구에 맞춘 설계 제안이다. 아직 코드 작성, 시뮬레이션 실행, 실험 검증은 수행하지 않았다.

## 7. 확인하지 못한 것, 한계 및 오해 방지

| 요청 | 조사 결과 |
|---|---|
| 독립 연구자가 같은 상용 DUV 레지스트·같은 입력 이력·같은 기기로 표준 모델을 직접 재현했으나 실패한 공개 보고서 | not found. 확인한 것은 다른 조건·재료에서의 실패 및 동일 논문 내 계산-실험 불일치다. 재현성 위기라고 일반화하지 않는다. |
| 속도·점도·분사량 효과가 통계적 동등성 검정으로 완전히 0임을 입증한 양산 논문 | not found. 평탄화나 약한 경향과 검정된 무효과를 구별했다. |
| 표준 모델의 알려진 의도적 오용·조작에 대한 공식 기록 | not found. 본 보고서의 오용 목록은 가정과 단위의 기술적 오류 가능성이며 부정행위 고발이 아니다. |
| 상용 실제 DUV 레지스트 전체 농도 범위의 독립 계수와 검증된 임계 가속·젖음·확산 범위 | not found. 대체 폴리머의 수치를 적용하지 않는다. |
| 다중 RPM 원시 반경 두께 표와 추적 가능한 계측 불확도가 모두 있는 신규 공개 데이터 | not found. 제조사 그림 및 MIT 자료 위치만 확인했다. |
| 엄밀한 신규 블라인드 예측 실행과 정량 합격 결과 | 미수행. 위 내용은 반증 실험의 사전 등록 초안이다. |
| 범용 두께 모델 승인 표준 및 합격 절대 오차 | not found. JCGM 적합성 판정은 일반 방법론이다. |

접근 수준: Iino/Ougizawa 공개 HTML 원문, Yimsiri/Mackley 공개 PDF(특히 p.3499 실제 화면), AZ 공개 제조사 PDF 및 Han 학위논문 사본의 추출 텍스트를 검토했다. AZ·Han PDF의 화면 확인 시도는 cache miss로 실패했다. Hall, Skrobis, Lawrence, Bornside 1993, Chang, Peurrung/Graves, Liu, Birnie의 해당 결론은 공개 출판사 초록 또는 대학·서지기관의 논문 초록 수준에서 확인한 부분이 있으며, 원시 실험 데이터 전체를 열람한 것이 아니다. 수치 표에서 그 접근 수준을 명시했다. 실제 구현·재계산 또는 독립 실험을 수행한 것처럼 주장하지 않는다.

최종 판정: 기존 일반 보고서의 2-state 평균 모델 선정은 조건부 유지한다. 단, **현상별 정확도 판정은 평균 두께, 시간 이력, 반경 분포, 잔류 용매, 젖음률 및 레버 대조량으로 분리**한다. 특히 b≈0.5, 작은 평균 오차, 문헌의 피팅 성공 중 어느 하나만으로 물리 폐쇄식이 옳다고 판정하지 않는다. 가속 효과, 독립 물성, 에지 효과를 다음 반증 실험의 우선순위로 삼는다.

## 8. 이 관점이 우리 사례에 바꾸는 것 → 근거 URL

| 변경할 설계·판정 | 근거 URL |
|---|---|
| 최종 RPM만 받는 계산기 대신 실제 가속·감속 이력과 분사 시점 사용 | https://doi.org/10.1038/s41428-026-01157-6 ; https://doi.org/10.1016/j.tsf.2004.12.013 |
| 1/2 고정 지수는 보정 기준선으로 제한; 용매별 지수와 편향을 시험 | https://doi.org/10.1002/pen.760300309 ; https://doi.org/10.1002/pen.10373 ; https://doi.org/10.1016/j.ces.2005.12.018 |
| 두께 적합으로 증발계수·점도·확산계수를 동시에 승인하지 않음 | https://doi.org/10.1063/1.866986 ; https://doi.org/10.1063/1.325357 ; https://hdl.handle.net/1721.1/8694 |
| 분사량은 재료 장부와 젖음률에도 연결; 충분 공급과 미도포 구분 | https://www.cnfusers.cornell.edu/sites/default/files/Area-Resources/PhotolithTechniquesManual20.pdf ; https://hdl.handle.net/1721.1/8694 |
| 배기·기상 농도를 물리 경계조건으로, 직접 전단과 증발 경로를 분리 | https://doi.org/10.1063/1.353368 ; https://doi.org/10.3390/coatings12091253 |
| 에지 및 반경 공간 정확도 별도; 원시 지도와 계측 불확도 확보 전 승인 보류 | https://www.microchemicals.com/dokumente/datenblaetter/tds/merck/en/tds_az_15nxt_450cps_photoresist.pdf ; https://hdl.handle.net/1721.1/8694 |
| 단차·줄무늬·깊이 방향 구배는 평균 모델 적용 범위에서 제외하거나 승격 | https://doi.org/10.1149/1.2085935 ; https://doi.org/10.1021/la401106z ; https://doi.org/10.1063/1.343754 |
| 외부 공정 틱과 적분 간격 분리; 보존·교차점 이후 손실·복원 시험 | https://doi.org/10.1063/1.1723300 ; https://doi.org/10.1063/1.325357 ; https://doi.org/10.1038/s41428-026-01157-6 |
| 평균뿐 아니라 동일 RPM의 다른 가속, 고속 plateau, 배기 교체, 공급 부족 holdout과 레버 효과 오차를 사전 등록 | https://doi.org/10.1038/s41428-026-01157-6 ; https://doi.org/10.1016/j.ces.2005.12.018 ; https://doi.org/10.1063/1.353368 |
| 합격·불합격·판정 유보를 분리하고 결과 전에 허용오차 확정 | https://doi.org/10.59161/JCGM106-2012 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
