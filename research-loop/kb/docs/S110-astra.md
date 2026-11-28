---
id: S110-astra
question_id: S110
domain: semiconductor-processes
source: astra
title: 열처리 이력에 따른 불순물 확산 깊이
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIFFUSION 행의 공정 모델·실측 연결 한계
---
# S110 · 열처리 이력에 따른 불순물 확산 깊이
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:45 KST
- 질문 문서: queue/S110-thermal-diffusion.md

## 요약

- **확립** — 깊이 방향 확산계수가 온도만의 함수이면 실측 온도 이력을 열예산 Θ=∫D(T)dt로 바꿔 확산을 계산할 수 있다. 표면 농도를 유지하는 경우와 총 선량을 보존하는 경우의 해가 다르다. [1]
- **확립** — 단결정 Si에서 같은 B도 1000 °C의 산화 열처리와 질화 열처리에서 불활성 분위기 대비 각각 4.70배와 0.341배의 확산계수를 보였다. [2]
- **관행·제안** — 화학 농도의 기준값 교차 깊이와 전기적으로 활성인 도너·억셉터가 같아지는 접합 깊이를 별도 출력으로 둔다. [1,3]

## (a) 초기 상태·표면·열이력 계측

**관행·제안** — 시작은 열처리 직전, 종료는 냉각 중 추가 확산을 무시할 수 있는 시점으로 정한다. 같은 웨이퍼의 인접 쿠폰에서 열처리 전 C₀(x)를 이차이온질량분석(secondary ion mass spectrometry, SIMS)으로 측정하고, 배경 농도 Nᴮ와 표면 기준 위치를 별도 기록한다. 열처리 후에는 동일 분석 조건과 깊이 교정을 사용한다. [1–3]

**관행·제안** — 가스원·고체원으로 공급 중이면 표면 농도 Cₛ가 일정한지 시간별 증착·확산 시편으로 확인한다. 공급을 끊은 뒤에는 전후 적분 선량으로 표면 손실이 없는지 확인한다. 표면이 산화되거나 불순물이 계면으로 이동하면 무유속 경계를 재검토한다. [1,2]

**확립·계측 사례** — Seidel 등의 급속열처리(rapid thermal annealing, RTA)에서는 명령 10 s에 대해 실제 고온 유지가 약 5–8 s, 시편 온도 추정 정확도가 약 ±50 °C였다. 시뮬레이터에는 노 설정값과 실제 웨이퍼 온도를 구분하고, 교정한 온도계에서 얻은 승온·유지·냉각 이력과 동기화된 시간(s)을 입력한다. [3]

## (b) 두 경계조건의 방정식과 접합 정의

**확립** — 픽(Fick) 확산식은 J=−D∂C/∂x, ∂C/∂t=−∂J/∂x다. x(cm)는 깊이, t(s)는 시간, C(atoms/cm³)는 도펀트 농도, J(atoms cm⁻² s⁻¹)는 플럭스, D(cm²/s)는 확산계수다. D=D₀exp[−Eₐ/(kᴮT)]에서 D₀는 cm²/s, T는 K, Eₐ와 kᴮT의 에너지 단위를 맞춘다. 공간과 농도에 무관한 D라면 연쇄법칙으로 ∂C/∂Θ=∂²C/∂x²이며, Θₖ₊₁=Θₖ+∫ₖD(T)dt(cm²)로 갱신한다. [1,2]

| 확립·가정 | 농도 및 선량 | 일정한 반대형 활성 배경 Nᴮ에서의 교차 깊이 |
|---|---|---|
| 일정 표면 공급(constant source). 반무한 기판, 해당 종 초기 농도 0, C(0,t)=Cₛ | C=Cₛ erfc[x/(2√Θ)], Q=2Cₛ√(Θ/π). erfc는 여오차함수, Q는 atoms/cm²다. [1] | xⱼ=2√Θ erfc⁻¹(Nᴮ/Cₛ). 0<Nᴮ<Cₛ에서 양의 교차가 있다. [1] |
| 유한 공급(limited source). 표면의 얇은 최초 면선량 Q, 이후 표면 무유속 | C=Q exp[−x²/(4Θ)]/√(πΘ). 깊이 전체 적분은 Q로 일정하고 표면 농도는 감소한다. [1] | xⱼ=2√{Θ ln[Q/(Nᴮ√(πΘ))]}. 로그 인자가 1 이하면 양의 접합을 보고하지 않는다. [1] |

**관행·일반화** — 주입 직후 농도 봉우리가 이미 내부에 있으면 표면 델타 함수로 바꾸는 과정에서 초기 폭·깊이가 사라진다. 실측 초기 분포를 유지하고 무유속 표면에서는 G(x−ξ)+G(x+ξ)를 C₀(ξ)에 곱해 ξ≥0에서 적분한다. 여기서 G(u)=exp[−u²/(4Θ)]/√(4πΘ)다. 수치 결과는 Θ→0에서 초기 분포를 회복하고 총 선량을 보존해야 한다. [1,2]

**관행·판독 규칙** — 활성 도너와 활성 억셉터 농도가 같아지는 위치를 전기적 접합으로 둔다. SIMS만 있는 경우에는 사전에 정한 농도 C*를 지나 하강하는 쪽의 깊이 x(C*)를 보고한다. 다중 교차에서는 어느 층의 깊은 쪽 교차인지 명시하고 측정 범위 안에서 교차가 없으면 미검출로 둔다. [1,3]

## (c) 문헌 계수·측정 조건·실패 범위

| 확립·프로파일 적합값 | 1000 °C의 D(cm²/s) | 1100 °C의 D(cm²/s) | 측정 범위 |
|---|---:|---:|---|
| B, 불활성 열처리 | 1.28×10⁻¹⁴ | 1.46×10⁻¹³ | Ural 등 표 I. 1000 °C는 5 h, 1100 °C는 1 h. [2] |
| P, 같은 연구 | 1.32×10⁻¹⁴ | 1.38×10⁻¹³ | 동일한 온도 두 점의 별도 도펀트 결과. [2] |
| As, 같은 연구 | 1.45×10⁻¹⁵ | 2.33×10⁻¹⁴ | B·P의 계수를 As로 옮기면 안 된다. [2] |

**관행·제안** — 두 점 사이에서는 ln D를 1/T에 선형 보간한다고 표시한다. 이 값들은 표 I 시편의 깊이 프로파일로부터 얻은 값이므로 같은 시편에 다시 맞춰 독립 검증을 주장할 수 없다. 고농도에서 D가 농도에 의존하거나 산화·질화로 점결함 농도가 달라지면 단일 Θ 해를 적용할 수 없다. [1,2]

**관행·범위 예시** — 표 I의 B를 1000 °C에서 등온 5 h로 계산하면 Θ=2.304×10⁻¹⁰ cm², √(2Θ)=215 nm(반올림)다. 후자는 무한 매질에서 초기 분포에 더해지는 분산의 제곱근이다. 접합 위치에는 여전히 최초 분포와 배경 농도가 필요하다. [1,2]

## (d) 열처리 전후 프로파일과 오차

**확립** — Ural 등의 그림 1은 성장 직후 및 열처리 후의 종별 농도–깊이 곡선을 한 그림에 제시한다. 실선은 SIMS, 기호는 적합 결과다. 표 II 비율 해석에서는 저자가 ±10% 오차를 허용했고 주요 원인은 단차계에 의한 SIMS 분화구 깊이 측정이었다. 이는 각 깊이점에 대한 ±10% 교정성적이 아니다. [2]

**확립** — Seidel 등의 그림 2는 비정질화 Si에 BF₂⁺를 주입한 직후와 여러 RTA 후의 B 농도를 직접 비교한다. 그림 1에는 시트저항(sheet resistance)이 있어 원자 재분포와 전기적 활성 변화가 다른 관측임을 점검할 수 있다. 각 SIMS 깊이점의 교정 불확도·원시 전자표와 시편 실측 온도 시계열은 **찾지 못함**. [3]

## (e) 보류 검증 설계

**관행·제안** — 표 I로 계수를 고정한 후 독립 단결정 Si 쿠폰의 B 초기 분포와 반대형 배경을 측정한다. 공급이 없는 불활성 분위기에서 실측 1000 °C 유지 5 h와 실제 승온·냉각 이력을 입력하고 같은 로트의 별도 보류 쿠폰을 예측한다. 표의 온도 범위 밖에 있는 승온·냉각 구간은 해당 구간을 포괄하는 독립 계수를 확보하거나, 기여 상한을 산출해 불확도에 포함한다. [1–3]

**관행·제안** — 공개 전 C*를 측정 정량범위 안에서 고정하고 x(C*) 오차(nm), 적분 면선량 변화(atoms/cm²), 별도 활성 프로파일이 있는 경우 xⱼ 오차(nm)를 지정한다. 국소 농도 표준불확도 u꜀를 깊이로 바꾸는 1차 항은 u꜀/|∂C/∂x|다. 깊이축 교정·온도·시간 불확도와 결합해 확장불확도 Uₓ를 얻고, 제품이 미리 정한 깊이 한도 δₓ에 대해 |x예측−x측정|+Uₓ≤δₓ로 판정한다. 기울기가 작아 교차가 분해되지 않으면 구간만 보고한다. [1–4]

## 출처

[1] City University of Hong Kong · Diffusion, Chapter 8 · 연도 확인 못 함 · <https://www.cityu.edu.hk/phy/appkchu/AP6120/8.PDF>
[2] A. Ural·P. B. Griffin·J. D. Plummer · Fractional contributions of microscopic diffusion mechanisms for common dopants and self-diffusion in silicon · 1999 · <https://faculty.eng.ufl.edu/ant-ural/wp-content/uploads/sites/38/2016/06/03_Ural_JAP_1999.pdf>
[3] T. E. Seidel 외 · Rapid thermal annealing of dopants implanted into preamorphized silicon · 1985 · <https://www.cityu.edu.hk/phy/appkchu/Publications/1982%20to%201995/B4.pdf>
[4] NIST · Expanded uncertainty and coverage factor · 연도 확인 못 함 · <https://physics.nist.gov/cuu/Uncertainty/coverage.html>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 표면 공급 유무와 초기 깊이 분포에 따라 해를 선택한다. | [1](https://www.cityu.edu.hk/phy/appkchu/AP6120/8.PDF), [2](https://faculty.eng.ufl.edu/ant-ural/wp-content/uploads/sites/38/2016/06/03_Ural_JAP_1999.pdf) |
| 웨이퍼 온도 이력을 적분하고 불활성·산화·질화 계수를 구분한다. | [2](https://faculty.eng.ufl.edu/ant-ural/wp-content/uploads/sites/38/2016/06/03_Ural_JAP_1999.pdf), [3](https://www.cityu.edu.hk/phy/appkchu/Publications/1982%20to%201995/B4.pdf) |
| 화학 농도 교차와 전기적 접합을 각각의 깊이 불확도로 검증한다. | [1](https://www.cityu.edu.hk/phy/appkchu/AP6120/8.PDF), [3](https://www.cityu.edu.hk/phy/appkchu/Publications/1982%20to%201995/B4.pdf), [4](https://physics.nist.gov/cuu/Uncertainty/coverage.html) |
