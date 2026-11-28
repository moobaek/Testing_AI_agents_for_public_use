---
id: S109-webgpt-critic
question_id: S109
domain: semiconductor-processes
source: webgpt-critic
title: 이온 주입의 누적 선량과 깊이 분포
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ION_IMPLANT 행의 공정 모델·실측 연결 한계
---
# S109 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

## 0. 결론과 근거 수준

이 보고서는 일반적인 이온 주입 개론을 반복하지 않고, compact model의 **반대 증거·실패 조건·측정 불확실성**만 다룬다.

핵심 결론은 다음과 같다.

1. Gaussian/SRIM의 \(R_p,\Delta R_p\)를 species와 energy만으로 정해 모든 결정 방향·dose·온도에 재사용하면 안 된다. 단결정 channeling은 긴 비대칭 tail을 만들 수 있고, SRIM의 peak agreement가 tail agreement를 보장하지 않는다. Gries의 IUPAC 비판적 검토는 실제 as-implanted profile의 비대칭과 측정기 broadening을 지적한다. https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf
2. 7° tilt는 channeling-free의 보편 조건이 아니다. Si(100)의 P/As 실험에서 7° tilt만으로 channeling이 충분히 사라지지 않았고, P에서는 tilt와 twist를 함께 사용한 random-equivalent 방향이 보고됐다. https://doi.org/10.1016/0168-583X(90)90511-R ; https://www.sciencedirect.com/science/article/pii/0168583X9195615P
3. beam-current integral은 retained dose나 active dose가 아니다. received/implanted/non-implanted/retained dose를 분리해야 한다. https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf
4. 같은 누적 dose라도 dose rate와 wafer temperature가 damage evolution을 바꾼다. 따라서 누적 dose만으로 profile history를 복원할 수 없다. https://doi.org/10.1063/1.1396319 ; https://doi.org/10.1063/1.1622797
5. SIMS concentration-depth curve는 물리적 profile과 동일하지 않다. Matrix effect, sputter-rate 변화, native oxide의 초기 transient, ion-beam mixing, roughness 및 instrument response를 별도로 다뤄야 한다. https://doi.org/10.1016/j.sab.2004.04.014 ; https://doi.org/10.1039/D0JA00469F

| 근거 수준 | 판정 |
|---|---|
| 확립된 결과 | 전류 적분은 전하량이다. retained dose는 backscatter·sputtering 이후의 값이다. 단결정 정렬 방향에서는 channeling이 가능하다. |
| 일반적 실무 | SRIM/TRIM, Gaussian/Pearson profile, Faraday-cup dose integration, 7° tilt는 흔히 쓰이지만 적용 조건을 확인해야 한다. |
| 논쟁·제한 | “7°면 channeling이 없다”, “SRIM의 Rp가 맞으면 tail도 맞다”, “SIMS 적분 dose가 독립 dose다”는 보편 명제가 아니다. |
| not found | 여러 공개 profile의 raw numeric array, 일부 profile의 full instrument uncertainty, 보편적인 channeling fraction coefficient. |

## 1. 공정 경계와 측정 입력

### 1.1 네 가지 dose를 분리

- \(\Phi_{\mathrm{inc}}\): wafer 면에 도달한 incident fluence, ions/cm².
- \(\Phi_{\mathrm{impl}}\): 표면에 도달한 입자 중 target 내부에 정지한 implanted dose.
- \(\Phi_{\mathrm{ret}}\): implanted dose에서 주입 도중 sputtering으로 제거된 양을 뺀 retained dose.
- \(\Phi_{\mathrm{active}}\): 후속 anneal/activation 뒤 전기적으로 활성화된 dopant dose.

Gries는 received dose가 implanted와 non-implanted로 나뉘고, implanted dose도 sputtering으로 감소해 retained dose가 된다고 정의한다. 그러므로 current integrator가 기록한 전하량은 그 자체로 retained dose가 아니다. https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf

공정 경계는 implant 종료 직후, anneal 전 chemical dopant depth profile이다. Anneal 후 확산·활성화·carrier profile은 별도 공정 모델로 취급한다. SIMS는 chemical concentration을 측정하고 C–V/SRP 등은 활성 carrier와 관련된 값을 측정하므로 서로 바꿔 쓰지 않는다. https://doi.org/10.1016/j.sab.2004.04.014

### 1.2 최소 input history

| 입력 | 기호·단위 | 반드시 기록할 내용 |
|---|---|---|
| projectile/dopant | 원소·동위원소·분자종 | As+, P+, BF2+ 등 projectile과 실제 dopant atom 구분 |
| charge state | \(z\), 무차원 | accelerator에서의 charge state 및 mixture |
| kinetic energy | \(E_0\), keV/ion | nominal energy, energy spread, molecular-ion fragmentation |
| beam current | \(I(t)\), A | 시간 이력, target-equivalent current, interruption |
| scanned footprint | \(A_{\mathrm{eff}}\), cm² | wafer 면적이 아니라 실제 조사 면적·overlap·uniformity |
| incidence geometry | tilt \(\theta\), twist \(\psi\), degree | wafer normal, crystal axis/plane, miscut |
| beam divergence | degree 또는 mrad | 평균각뿐 아니라 각도 분포 |
| wafer crystal | (hkl), polytype, off-axis | Si(100), Si(110), 4H-SiC(0001) 등 |
| surface/target state | oxide nm, amorphous/damage state | native oxide, pre-amorphization, prior implant |
| thermal history | \(T(t)\), K 또는 °C | wafer 온도와 시간 이력 |
| dose rate | \(\dot\Phi\), cm⁻²s⁻¹ | 누적 dose와 flux를 별도 보관 |

Gries는 crystal orientation, incidence direction, native oxide, amorphization/re-crystallization, sputter roughening 및 recoil/diffusion을 profile에 영향을 주는 요인으로 다룬다. Ning et al.은 Si(100)에서 P의 crystal direction·tilt·rotation을 바꿔 profile을 비교했다. Posselt/Kuznetsov 연구는 dose rate와 temperature가 damage evolution에 영향을 주는 조건을 보였다. https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf ; https://www.sciencedirect.com/science/article/pii/0168583X9195615P ; https://doi.org/10.1063/1.1396319 ; https://doi.org/10.1063/1.1622797

### 1.3 전류 적분 선량

단일 charge state \(z\)의 단원자 이온 빔, target-equivalent ionic current, 알려진 scan area, 균일한 scan을 가정하면,

\[
Q=\int_{t_0}^{t_1}I_{\mathrm{ion}}(t)\,dt,\qquad
N_{\mathrm{ion}}=\frac{Q}{ze}
\]

\[
\bar{\Phi}_{\mathrm{inc}}=
\frac{1}{zeA_{\mathrm{eff}}}
\int_{t_0}^{t_1}I_{\mathrm{ion}}(t)\,dt
\]

이다. \(Q\)는 C, \(I\)는 A, \(e=1.602176634\times10^{-19}\) C, \(A_{\mathrm{eff}}\)는 cm², \(\Phi\)는 ions/cm²이다. projectile 하나당 dopant atom \(m_d\)개인 molecular ion이면 우변에 \(m_d\)를 곱한다. BF2+는 projectile 수와 B dopant atom 수가 같지만 B의 energy는 molecular projectile 전체 energy와 같지 않다. Bresolin et al.은 BF2+ 70keV 조건이 단원자 이온과 다른 channeling 민감도를 보임을 보고했다. https://doi.org/10.1016/0168-583X(90)90511-R

위치별 dose는 평균식이 아니라,

\[
\Phi(x,y)=\frac{m_d}{ze}\int_{t_0}^{t_1}J_{\mathrm{ion}}(x,y,t)\,dt
\]

로 계산해야 한다. \(J_{\mathrm{ion}}\)은 A/cm²이다. 평균값만 저장하면 scan overlap, wafer edge, local hot spot이 사라진다. Gries는 Faraday-cup aperture와 실제 implanted area를 같다고 취급하려면 빔이 평행하고 incidence angle 및 scan pattern이 면적 전체에서 일정해야 한다고 지적했다. https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf

beam axis에 수직인 단면 면적이 \(A_\perp\), wafer normal 기준 tilt가 \(\theta\)이면 기하학적으로 wafer에 투영된 footprint는 \(A_\perp/\cos\theta\)다. 실제 scan beam에서는 이 식만으로 \(A_{\mathrm{eff}}\)를 대신하지 말고 beam profile과 scan trajectory를 측정해야 한다. https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf

### 1.4 Faraday cup의 숨은 가정

Faraday cup은 전류를 측정하지 입자종·중성입자·retained dose를 자동 측정하지 않는다.

- secondary/drift electrons가 cup으로 들어오면 전류가 왜곡된다. Gries는 cup 입구의 negative barrier field로 전자를 배제하는 방식을 설명한다.
- neutral atoms, isobaric contaminants, cluster particles 및 charge-change products는 cup current만으로 모두 계수되지 않는다.
- Gries가 검토한 1992년 기술용 implanter 사례에서 mass resolution \(M/\Delta M=150\)의 인접 질량 cross-contamination은 특정 조건에서 peak intensity의 0.7%, 0.4%였고 다른 beam에서는 3%, 1% 사례도 있었다. 이는 당시 특정 장비 사례이지 현대 장비 전체의 성능값은 아니다.
- aperture 면적을 wafer 조사 면적으로 쓰려면 beam geometry와 scan uniformity를 검증해야 한다.

출처: W. H. Gries (1992), *Pure and Applied Chemistry* 64(4), 545–574, https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf

정량 계측이 불가능하다는 뜻은 아니다. Colaux et al.은 Faraday-cup 계측과 RBS를 결합한 특정 연구용 장비에서 combined standard uncertainty 1.2%의 fluence 측정을 보고했다. 이 결과는 해당 장비·교정·geometry의 사례이지 모든 implanter의 기본 정확도가 아니다. https://doi.org/10.1039/C4AN02316A

### 1.5 Energy와 charge state

가속 구간에서 charge state가 일정하면,

\[
E_{\mathrm{kin}}=z_{\mathrm{acc}}eV_{\mathrm{acc}}
\]

이다. \(z_{\mathrm{acc}}\)는 accelerator 구간의 charge state다. charge-state mixture가 있으면 각 성분별 \(\dot N_z=I_z/(ze)\)로 환산해야 한다. molecular ion이 분해되면 projectile 전체 energy를 각 dopant atom에 그대로 할당하면 안 된다. Bresolin et al.의 BF2+ 사례는 이를 보여준다. https://doi.org/10.1016/0168-583X(90)90511-R

공개 profile에서 accelerator voltage의 독립 calibration, energy spread, charge-state purity가 함께 제공되는 사례는 드물다. Kayser et al.의 fitted energy는 profile fit parameter이지 독립적인 accelerator energy calibration이 아니다. nominal keV만 있는 profile은 energy-model의 엄격한 검증 데이터로 쓰기 제한적이다. https://doi.org/10.1039/C4JA00461B

## 2. Range·straggle 식과 channeling에서의 붕괴

### 2.1 Path range와 projected range

Stopping power를

\[
S(E)=S_e(E)+S_n(E)=-\frac{dE}{ds}
\]

로 둔다. \(S_e,S_n\)은 electronic/nuclear stopping, \(s\)는 실제 ion path length이며 \(S\)의 단위는 eV/cm 또는 keV/µm이다. Continuous-slowing-down 근사에서

\[
R_{\mathrm{CSDA}}(E_0)=\int_0^{E_0}\frac{dE}{S_e(E)+S_n(E)}
\]

는 path range의 근사이지 wafer normal 방향 projected range \(R_p\)와 동일하지 않다. LSS 원전은 range와 projected range 및 관련 분포량을 별도로 다룬다. J. Lindhard, M. Scharff, H. E. Schiøtt (1963), *Mat. Fys. Medd. Dan. Vid. Selsk.* 33(14), https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-33-14.pdf

정규화 depth density \(p(z)\)에 대해,

\[
R_p=\int_0^\infty zp(z)\,dz,\qquad
\Delta R_p=\sqrt{\int_0^\infty(z-R_p)^2p(z)\,dz}
\]

이다. \(R_p,\Delta R_p\)의 단위는 nm 또는 cm이다. \(R_p\)는 centroid이고 peak depth \(z_{\mathrm{peak}}\)와 같다는 보장은 없다. 비대칭 profile은 centroid, variance, skewness, kurtosis 및 함수형태를 함께 기술해야 한다. https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf

\[
\Phi_{\mathrm{ret}}=\int_0^\infty C(z)\,dz
\]

이며 \(C(z)\)가 atoms/cm³, \(z\)가 cm이면 \(\Phi_{\mathrm{ret}}\)는 atoms/cm²다. 이 적분 보존은 물질수지 검사이지 Gaussian 가정이 아니다.

### 2.2 Gaussian과 asymmetric core

대칭 Gaussian 근사는,

\[
p_G(z)=\frac{1}{\sqrt{2\pi}\Delta R_p}
\exp\left[-\frac{(z-R_p)^2}{2(\Delta R_p)^2}\right],
\qquad C_G(z)=\Phi_{\mathrm{ret}}p_G(z)
\]

이다. 이 경우에만 mean과 peak가 같다. Gries는 실제 implanted profile이 대체로 asymmetric하고, 측정 profile은 as-implanted profile과 분석기 broadening/displacement의 convolution이라고 지적한다. 또한 많은 Monte Carlo 모델이 non-ordered host profile을 amorphous target과 동일시하는 가정을 사용한다고 설명한다. https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf

compact asymmetric core가 필요하면 좌우 폭이 다른 half-Gaussian을 쓸 수 있다.

\[
C(z)=A
\begin{cases}
\exp[-(z-z_m)^2/(2\sigma_-^2)],&z<z_m\\
\exp[-(z-z_m)^2/(2\sigma_+^2)],&z\ge z_m
\end{cases}
\]

\[
A=\frac{\Phi_{\mathrm{ret}}}{\sqrt{\pi/2}(\sigma_-+\sigma_+)},
\qquad
R_p=z_m+\sqrt{\frac{2}{\pi}}(\sigma_+-\sigma_-)
\]

\(z_m\)은 peak 위치, \(\sigma_-\)와 \(\sigma_+\)는 shallow/deep-side 폭이다. \(z_m\)을 centroid \(R_p\)라고 저장하면 안 된다. half-Gaussian은 비대칭 core 근사일 뿐 channeling tail의 물리 모델은 아니다. Kayser et al.은 GEXRF profile fitting에서 half-Gaussian 계열을 사용했지만 inverse problem이 ill-posed하고 선택한 profile shape에 결과가 제한됨을 논의했다. https://doi.org/10.1039/C4JA00461B

### 2.3 Channeling은 단순 폭 보정이 아니다

결정축/면과 입사 방향이 정렬되면 일부 이온이 낮은 핵충돌 경로를 따라 더 깊이 이동한다. 결과는 Gaussian 폭의 작은 변화가 아니라 random population과 channeled population의 혼합 및 긴 deep tail일 수 있다. 결정 격자 효과의 이론적 기초는 J. Lindhard (1965), *Mat. Fys. Medd. Dan. Vid. Selsk.* 34(14), https://indico.ictp.it/event/a02235/contribution/26/material/0/0.pdf

compact mixture 표기는,

\[
p(z)=(1-f_{\mathrm{ch}})p_{\mathrm{rand}}(z)+f_{\mathrm{ch}}p_{\mathrm{ch}}(z)
\]

이다. \(f_{\mathrm{ch}}\)는 무차원 channeling fraction, \(p_{\mathrm{rand}}\)와 \(p_{\mathrm{ch}}\)는 cm⁻¹의 normalized density다. \(f_{\mathrm{ch}}\)는 species, energy, tilt, twist, divergence, miscut, temperature, dose, flux, damage state에 의존한다. 범용 \(f_{\mathrm{ch}}\) coefficient range는 **not found**. https://indico.ictp.it/event/a02235/contribution/26/material/0/0.pdf ; https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf

### 2.4 SIMS 관측량은 별도 model

개념적으로,

\[
C_{\mathrm{SIMS}}(z)=
C_{\mathrm{true}}(z)*h_{\mathrm{mix}}(z)*h_{\mathrm{rough}}(z)*h_{\mathrm{inst}}(z)+b(z)
\]

이다. \(h_{\mathrm{mix}},h_{\mathrm{rough}},h_{\mathrm{inst}}\)는 ion-beam mixing, roughness, instrument response의 broadening kernel, \(b(z)\)는 background/matrix response다. Pepponi et al.은 ultrashallow As implant에서 native oxide, 초기 transient sputtering 및 ion mixing 문제를 논의했고, SIMS와 TXRF/LEXES/RBS-MEIS dose가 다른 사례를 보였다. https://doi.org/10.1016/j.sab.2004.04.014

검증은 (1) \(C_{\mathrm{true}}\)를 SIMS response로 convolution한 후 관측 profile과 비교하거나, (2) deconvolution uncertainty와 regularization dependence를 함께 보고해야 한다. Bare physical profile과 SIMS curve를 직접 비교하면 model error와 instrument broadening을 분리할 수 없다.

## 3. 반대 증거와 실패 조건

### 3.1 7° tilt가 channeling-free를 보장하지 않음

Bresolin et al.은 Si(100), p-type 약 16–24 Ω·cm, room temperature, parallel scanning beam, divergence 2° 미만, azimuth 22° 고정 조건에서 P+ 80/150keV, As+ 60/150keV, BF2+ 70keV를 0°와 7° tilt로 비교했다. Table 1 및 Figures 2–5의 SIMS profile은 P/As에서 7°만으로 channeling tail이 완전히 사라지지 않음을 보여준다. BF2+는 molecular fragmentation 이후 B의 energy가 달라 단원자 이온과 angle sensitivity가 다르다. https://doi.org/10.1016/0168-583X(90)90511-R

Ning et al.은 P in Si(100), 5–200keV에서 [001], (310) 7° tilt, 5.2° tilt+7° rotation의 random-equivalent direction, amorphous Si 및 thin SiO2 경유 조건을 비교했다. SIMS는 14.5keV Cs primary ion, damage는 2MeV He RBS/channeling으로 분석했다. 7° tilt 하나로 충분하지 않은 결정 방향이 있고, 10keV 조건에서는 random-equivalent 방향을 찾지 못한 사례가 보고됐다. https://www.sciencedirect.com/science/article/pii/0168583X9195615P

따라서 channeling gate를 \(\theta\ge7^\circ\)로 고정하면 안 된다. wafer orientation, miscut, tilt, twist, divergence, species, energy를 함께 확인해야 한다. 다른 재료/에너지의 universal angle threshold는 **not found**.

### 3.2 Channeling fraction은 dose에 선형 비례하지 않음

Schreutelkamp et al.은 Si의 B/P/As 100–200keV channeling/random implant를 \(5\times10^{13}\)–\(5\times10^{15}\,\mathrm{cm^{-2}}\) 범위에서 조사했다. Channeling implant의 projected range는 random implant보다 훨씬 깊었고, hyper-channeled ion의 상대 수는 dose에 강하게 의존했다. https://doi.org/10.1016/0921-5107(89)90088-3

이는 wafer 내 profile uniformity가 좋다는 사실이 profile physics가 단순하다는 뜻은 아니며, 한 dose에서 추정한 \(f_{\mathrm{ch}}\)를 다른 dose로 그대로 scaling하면 안 된다는 뜻이다.

### 3.3 Dose rate와 temperature

Posselt, Bischoff, Teichert는 Si의 ion-beam-induced defect evolution을 dose rate와 temperature를 바꾸어 channeling implantation으로 조사했다. 같은 누적 dose만으로 defect state를 결정할 수 없다는 점을 다룬다. https://doi.org/10.1063/1.1396319

Kuznetsov et al.은 4H-SiC에 100keV Si+를 \(5\times10^{14}\,\mathrm{cm^{-2}}\) 주입하면서 flux \(1.9\times10^{10}\)–\(4.9\times10^{13}\,\mathrm{cm^{-2}s^{-1}}\), RT–220°C를 조사했다. 80–160°C 구간 dynamic annealing 및 약 1.3eV activation energy를 보고했고, 100°C에서 flux를 \(4.9\times10^{13}\)에서 \(1.9\times10^{10}\,\mathrm{cm^{-2}s^{-1}}\)로 낮추면 damage가 약 4배 줄어드는 조건을 제시했다. 이는 SiC 결과이므로 Si 계수로 이전할 수는 없지만 누적 dose만으로 defect state를 정할 수 없다는 반례다. https://doi.org/10.1063/1.1622797

Posselt et al.의 Si/SiC dynamic-annealing 연구는 flux/temperature history가 channeling profile에 영향을 줄 수 있음을 다룬다. 시뮬레이터 time step이 수 초 또는 수십 초라면 tick 평균 dose만 처리할 때 flux history를 잃을 수 있으므로 tick 내부 kinetics 적분 또는 damage state가 필요하다. https://doi.org/10.1063/1.1533092

### 3.4 SiC에서 SRIM core agreement는 tail agreement가 아님

Sang et al.은 4H-SiC epilayer의 Al implantation을 90keV, 450keV, 1.1MeV에서 연구했다. SRIM이 main peak/range 주변을 재현해도 channeling tail을 재현하지 못하는 문제를 보이고 Sentaurus Monte Carlo parameter fitting을 수행했다. 다른 species/polytype/dose로 이전 가능한 six-parameter 범위는 **not found**. https://doi.org/10.1016/j.nimb.2020.08.007

### 3.5 SIMS의 matrix effect

Pepponi et al.은 1keV/3keV As ultrashallow Si implant에서 SIMS, TXRF, LEXES, RBS/MEIS dose가 다를 수 있음을 보였다. native oxide가 있는 첫 수 nm에서는 steady-state sputtering 전 transient가 생기고 primary-ion mixing이 junction depth를 더 깊게 보이게 할 수 있다. https://doi.org/10.1016/j.sab.2004.04.014

Tomita et al.의 As-implanted Si SIMS round-robin은 18개 SIMS laboratory를 비교했다. 특정 dose 범위에서 point-by-point normalization은 RSF 안정성을 보였지만, \(10^{16}\,\mathrm{cm^{-2}}\)를 넘는 높은 As dose에서 AsSi− secondary-ion yield suppression이 나타나 As−와 같은 방식으로 취급할 수 없었다. matrix normalization은 조건별 개선책이지 보편 보정은 아니다. https://doi.org/10.1016/S0169-4332(02)00702-X

Jurewicz et al.은 DLC matrix의 low-fluence implant SIMS quantification에서 초기 factor-of-two 수준의 차이와 matrix-specific correction 후 약 3.2% consistency를 보고했다. 이 수치는 Si wafer correction factor가 아니다. Si/SiO2/SiC로 이전 가능한 RSF correction은 **not found**. https://doi.org/10.1039/D0JA00469F

---

## 4. 공개 coefficient와 operating envelope

### 4.1 Kayser et al.의 half-Gaussian fitting 수치

Kayser et al.은 Si/Ge에 1–8keV implantation을 수행하고 GEXRF/GIXRF로 depth profiling했다. In/Sb nominal fluence는 \(5\times10^{14}\,\mathrm{cm^{-2}}\), P는 \(5\times10^{15}\,\mathrm{cm^{-2}}\)였다. Table 1의 일부 Si profile fit은 다음과 같다.

| species / target / energy | fitted center \(z_m\) | \(\sigma_-\) | \(\sigma_+\) | SRIM center / widths |
|---|---:|---:|---:|---:|
| In / Si / 1keV | 4.36nm (fit SD 0.01) | 0.74nm (0.10) | 1.16nm (0.15) | 3.56 / 0.69 / 1.15nm |
| Sb / Si / 1keV | 4.00nm (0.35) | 0.39nm (0.23) | 1.61nm (0.26) | 3.63 / 0.68 / 1.14nm |
| P / Si / 4keV | 5.48nm (0.42) | 2.76nm (0.38) | 5.96nm (0.40) | 7.36 / 3.46 / 5.39nm |

괄호는 Table 1의 fit SD이며 full instrument uncertainty가 아니다. 이 숫자는 특정 species·energy·host·measurement·fit ansatz의 결과이지 보편 계수가 아니다. https://doi.org/10.1039/C4JA00461B

같은 논문은 GEXRF polycapillary transmission을 In 약 \(0.37\pm0.02\), Sb 약 \(0.26\pm0.02\), angular scan을 약 0.4mrad step으로 보고했다. selected samples에는 radiometrically calibrated photodiodes/SDD를 사용한 reference-free GIXRF profiling을 적용했다. full concentration-depth uncertainty budget은 **not found**. Table 1과 Figures 4–7은 공개되어 있으나 raw numeric profile array는 **not found**. https://doi.org/10.1039/C4JA00461B

### 4.2 조건별 operating range

| 연구 | 조건 | 공개된 수치 | 반대 증거 |
|---|---|---|---|
| Bresolin et al. (1990) | P+ 80/150keV, As+ 60/150keV, BF2+ 70keV; Si(100), 0°/7° tilt | \(2\times10^{14}\)–\(2\times10^{15}\,\mathrm{cm^{-2}}\)의 여러 dose | 7° tilt가 P/As channeling을 항상 제거하지 않음 |
| Ning et al. (1991) | P in Si(100), 5–200keV | 5.2° tilt+7° rotation의 random-equivalent 방향 | tilt만으로 random condition을 보장할 수 없음 |
| Schreutelkamp et al. (1989) | B/P/As in Si, 100–200keV | \(5\times10^{13}\)–\(5\times10^{15}\,\mathrm{cm^{-2}}\) | hyper-channel fraction의 dose dependence |
| Kuznetsov et al. (2003) | 100keV Si+ in 4H-SiC | \(5\times10^{14}\,\mathrm{cm^{-2}}\), flux \(1.9\times10^{10}\)–\(4.9\times10^{13}\), RT–220°C | flux/temperature가 damage state를 바꿈 |
| Sang et al. (2020) | Al in 4H-SiC | 90keV/450keV/1.1MeV | SRIM core와 channeling tail의 적합도 다름 |

출처: https://doi.org/10.1016/0168-583X(90)90511-R ; https://www.sciencedirect.com/science/article/pii/0168583X9195615P ; https://doi.org/10.1016/0921-5107(89)90088-3 ; https://doi.org/10.1063/1.1622797 ; https://doi.org/10.1016/j.nimb.2020.08.007

보편적인 \(f_{\mathrm{ch}}\), dose-rate correction, critical-angle coefficient range는 **not found**. 위 수치는 각각의 species·host·orientation·dose·flux 조건에만 연결한다.

### 4.3 Jang et al. (2024)의 4H-SiC dose audit

Jang et al.은 4H-SiC에 Al/P를 150keV, RT, 약 4° off-axis 조건으로 주입했다. Table 1에는 nominal dose \(1\times10^{14}\,\mathrm{cm^{-2}}\), beam current 3.0µA, implant time 93s가 기재되어 있고 Table 3의 SIMS integrated dose는 Al \(8.31\times10^{13}\), P \(1.05\times10^{14}\,\mathrm{cm^{-2}}\)이다. Figure 6은 depth profile이다. https://doi.org/10.3390/ma17235734

SIMS integral은 independent fluence가 아니므로 어느 값이 정확한지 이 자료만으로 판정할 수 없다. current 3.0µA가 total current인지 current density인지, charge state와 implant scan area가 얼마인지도 명확히 확인되지 않는다.

조건부 audit: 4-inch wafer 전체 면적 \(A=\pi(5.08\,\mathrm{cm})^2\approx81.1\,\mathrm{cm^2}\), total singly charged current 3.0µA, time 93s라고 가정하면,

\[
Q=It=2.79\times10^{-4}\,\mathrm{C},\quad
N=Q/e\approx1.74\times10^{15}
\]

\[
\Phi_{\mathrm{calc}}=N/A\approx2.15\times10^{13}\,\mathrm{cm^{-2}}
\]

이다. nominal \(10^{14}\)와 일치하려면 이 가정 아래 effective area는 약 17.4cm²여야 한다. 다만 논문이 current semantics, charge state 및 implant scan area를 완전히 명시하지 않으므로 이는 논문 오류의 증명이 아니라 input 정의가 빠지면 dose를 재현할 수 없다는 audit 예시다. ToF-MEIS의 5mm×5mm raster 및 \(1.5\times10^{13}\,\mathrm{cm^{-2}}\)는 분석 probe 조건이지 implantation fluence와 혼동하면 안 된다. https://doi.org/10.3390/ma17235734

---

## 5. 공개 depth-concentration 자료와 uncertainty audit

### 5.1 Pepponi et al. (2004): As ultrashallow Si

*Spectrochimica Acta Part B* 59, 1585–1593. https://doi.org/10.1016/j.sab.2004.04.014

- 조건: Si의 1keV/3keV As, nominal \(2\times10^{15}\,\mathrm{cm^{-2}}\); annealed/unannealed samples.
- independent/non-SIMS dose methods: TXRF, LEXES, RBS/MEIS.
- Table 2 AI3(3keV As, unannealed): nominal 2.0, SIMS 1.8, TXRF 2.0, LEXES 1.4, RBS/MEIS 2.0, 단위 \(10^{15}\,\mathrm{cm^{-2}}\).
- Table 2 AI1(1keV As, unannealed): nominal 2.0, SIMS 1.6, TXRF 2.6, LEXES 0.95, RBS/MEIS 2.3, 같은 단위.
- Raw table/figure: Table 2 dose comparison, Figures 1–5 profile/measurement comparison.
- complete combined instrument uncertainty: **not found**.
- 의미: SIMS integral을 independent truth로 취급하면 안 되는 직접 반례다. AI3에서 TXRF와 RBS/MEIS는 2.0으로 일치하지만 LEXES는 1.4다. uncertainty가 없으므로 통계적 유의성까지 단정하지 않는다.

### 5.2 Kayser et al. (2015): 저에너지 In/Sb/P in Si/Ge

*Journal of Analytical Atomic Spectrometry* 30, 1087–1098. https://doi.org/10.1039/C4JA00461B

- 조건: In/Sb nominal \(5\times10^{14}\), P nominal \(5\times10^{15}\,\mathrm{cm^{-2}}\), 1–8keV, Si/Ge.
- 측정: GEXRF angular intensity profile 및 selected sample의 reference-free GIXRF depth profile.
- raw table/figure: Table 1 fitted profile parameters, Figure 4 angular scan, Figures 5/7 depth distribution.
- 계측 정보: angular step 약 0.4mrad, polycapillary transmission In \(0.37\pm0.02\), Sb \(0.26\pm0.02\).
- full GIXRF concentration/dose uncertainty: **not found**. Table 1 괄호는 fit SD이지 instrument uncertainty가 아니다.
- raw numeric depth array: **not found**.

### 5.3 NIST SRM 2133: independent retained-dose reference

Certificate: https://tsapps.nist.gov/srmext/certificates/2133.pdf

- nominal implant: \(^{31}\mathrm{P}\), 100keV, Si.
- certified retained dose: \(9.58\times10^{14}\,\mathrm{atoms\,cm^{-2}}\), expanded uncertainty 약 \(0.16\times10^{14}\,\mathrm{atoms\,cm^{-2}}\), certificate의 stated coverage factor 적용.
- certification: RNAA 기반 retained-dose certification.
- raw figure: certificate Figure 1, page 3의 SIMS depth profile.
- 제한: depth profile 자체는 certified value가 아니라 supplementary/non-certified information. Implant energy calibration 및 raw numeric profile table은 **not found**.
- 이 reference는 일반 조사에서도 사용되었으므로 여기서는 반복 설명하지 않고, dose certification과 profile certification이 서로 다른 수준이라는 제한만 사용한다.

### 5.4 Jang et al. (2024): nominal dose가 공개된 SiC profile

*Materials* 17(23), 5734. https://doi.org/10.3390/ma17235734

- 조건: 4H-SiC, Al/P, 150keV, nominal \(10^{14}\,\mathrm{cm^{-2}}\), RT, 약 4° off-axis.
- raw table/figure: Table 1 implantation conditions, Table 3 SIMS integrated dose, Figure 6 depth profile.
- SIMS integrated dose: Al \(8.31\times10^{13}\), P \(1.05\times10^{14}\,\mathrm{cm^{-2}}\).
- independent fluence: **not found**. SIMS integral은 독립 dose가 아니다.
- complete SIMS uncertainty 및 raw numeric array: **not found**.

### 5.5 DLC low-fluence SIMS metrology counterexample

Jurewicz et al. (2021), *Journal of Analytical Atomic Spectrometry* 36, 194–209, https://doi.org/10.1039/D0JA00469F. DLC matrix에서 초기 quantification의 factor-of-two 수준 차이와 matrix-specific correction 후 약 3.2% consistency를 보고했다. Si wafer에 이전 가능한 correction/uncertainty는 **not found**.

Rieck et al. (2023), *Rapid Communications in Mass Spectrometry* 37, e9454, https://doi.org/10.1002/rcm.9454. 공개 raw SIMS dataset: https://doi.org/10.26022/IEDA/112732. Genesis solar-wind collector의 Na low-fluence profile이며 \(2\times10^{11}\,\mathrm{ions\,cm^{-2}}\) 미만, peak depth 50nm 미만 범위를 보고한다. raw data 공개 예시지만 Si/SiC wafer dopant implant의 대체 validation dataset은 아니다.

### 5.6 공개 데이터 판정

| 요구 | 확인 결과 |
|---|---|
| Si에서 독립 dose와 depth profile이 함께 제시된 사례 | Pepponi et al. 2004; NIST SRM 2133 |
| reference-free GIXRF depth profile | Kayser et al. 2015 selected samples |
| SiC nominal dose와 SIMS profile | Jang et al. 2024 |
| raw numeric profile array가 공개된 Si/SiC dopant dataset | **not found** |
| dose·depth·concentration의 complete instrument uncertainty가 공개된 Si/SiC profile | **not found** |
| raw SIMS data 공개, 단 matrix는 DLC | Rieck et al. 2023 AstroRepo |

공개 Figure/Table는 존재한다. 그러나 independent fluence, raw concentration array, depth calibration, instrument uncertainty가 한 세트로 제공되는 Si/SiC validation package는 확인하지 못했다.

---

## 6. Held-out validation case: 3keV As in Si, unannealed

### 6.1 후보와 blind 조건

Pepponi et al. (2004)의 AI3 sample은 3keV As, nominal dose \(2\times10^{15}\,\mathrm{cm^{-2}}\), unannealed Si이며 SIMS profile과 TXRF/LEXES/RBS-MEIS total-dose 비교가 함께 공개되어 있다. https://doi.org/10.1016/j.sab.2004.04.014

논문은 공개되어 있고 이 보고서에서도 값을 확인했으므로 지금 시점에서 blind result라고 부르지 않는다. 실제 held-out test에서는 AI3 결과를 가린 상태에서 model parameter와 tolerance를 freeze하거나 동일 조건의 새 wafer를 독립 측정해야 한다.

### 6.2 고정 input history

| 입력 | AI3 조건 | 공개 여부 |
|---|---|---|
| dopant/projectile | As implant | 공개 |
| host | Si | 공개 |
| nominal energy | 3keV | 공개 |
| nominal fluence | \(2\times10^{15}\,\mathrm{cm^{-2}}\) | 공개 |
| anneal | unannealed/as-implanted | 공개 |
| beam current time history \(I(t)\) | — | **not found** |
| actual scanned area \(A_{\mathrm{eff}}\) | — | **not found** |
| accelerator charge state \(z_{\mathrm{acc}}\) | — | **not found** |
| energy spread / independent energy calibration | — | **not found** |
| tilt/twist/divergence | — | **not found** |
| wafer temperature history | — | **not found** |

누락된 current/area/charge/angle을 임의로 채워 재현했다고 말하지 않는다. 새 wafer 반복에서는 이 항목을 계측한다.

### 6.3 사전 예측 observable와 error units

모델 parameter를 AI3 결과를 보지 않고 lock한 뒤 다음을 예측한다.

1. retained dose \(\hat\Phi_{\mathrm{ret}}\), atoms/cm²
2. concentration profile \(\hat C(z)\), atoms/cm³
3. centroid \(R_p\), nm
4. straggle \(\Delta R_p\), nm
5. peak depth \(z_{\mathrm{peak}}\), nm
6. tail fraction \(f_{\mathrm{tail}}(z_c)\), %

\[
f_{\mathrm{tail}}(z_c)=
\frac{\int_{z_c}^{\infty}C(z)\,dz}
{\int_0^\infty C(z)\,dz}
\]

\(z_c\)는 측정 profile resolution 및 공정상 중요 깊이를 근거로 결과를 보기 전에 고정한다.

\[
e_{\Phi}=100\frac{\hat\Phi_{\mathrm{ret}}-\Phi_{\mathrm{ref}}}{\Phi_{\mathrm{ref}}}\ [\%]
\]

\[
e_{R_p}=\hat R_p-R_{p,\mathrm{meas}}\ [\mathrm{nm}],\quad
e_{\Delta R_p}=\widehat{\Delta R_p}-\Delta R_{p,\mathrm{meas}}\ [\mathrm{nm}]
\]

\[
\mathrm{RMSE}_{\log C}=
\sqrt{\frac{1}{N}\sum_i(\log_{10}\hat C_i-\log_{10}C_{i,\mathrm{meas}})^2}
\ [\mathrm{dex}]
\]

\[
e_{\mathrm{tail}}=\hat f_{\mathrm{tail}}-f_{\mathrm{tail,meas}}
\ [\mathrm{percentage\ points}]
\]

AI3 Table 2의 dose는 nominal 2.0, SIMS 1.8, TXRF 2.0, LEXES 1.4, RBS/MEIS 2.0 \((10^{15}\,\mathrm{cm^{-2}})\)이다. https://doi.org/10.1016/j.sab.2004.04.014

### 6.4 tolerance를 결과 확인 전에 정하는 방법

각 metric \(y\)의 combined standard uncertainty를 calibration, dose, energy, depth scale, profile fitting, instrument response 및 covariance로 계산한다.

\[
u_c^2(y)=\sum_i u_i^2(y)+2\sum_{i<j}\mathrm{cov}(y_i,y_j)
\]

그 다음,

\[
T_y=\max(k\,u_c(y),T_{\mathrm{engineering},y})
\]

로 acceptance tolerance를 정한다. \(T_{\mathrm{engineering},y}\)는 공정/제품 의사결정이 허용하는 최대 오차다. \(k\)는 요구 coverage와 uncertainty distribution에 따라 결과를 보기 전에 선택한다.

JCGM 100:2008은 coverage factor를 요구 confidence level과 probability distribution에 따라 선택하도록 한다. 정규분포 및 충분한 effective degrees of freedom이 성립하면 \(k=2\)는 대략 95% coverage지만, tail처럼 비정규 분포인 경우 자동 적용하면 안 된다. https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf

AI3의 TXRF/RBS/MEIS/SIMS full instrument uncertainty budget은 **not found**. 따라서 이 논문만으로 \(T_\Phi,T_{R_p},T_{\Delta R_p}\)의 숫자를 정당화할 수 없다. 숫자를 결과를 본 뒤 정하지 말고 calibration certificate, depth calibration, profile fitting covariance를 확보해 사전에 고정한다. 불확도를 확보하지 못한 metric은 pass/fail이 아니라 “unscored / insufficient metrology”로 둔다.

---

## 7. 시뮬레이터에 권고하는 보수적 compact model

### 7.1 하나의 함수가 아니라 네 계층

**A. Dose accountant**

\[
\Delta\Phi_k(x,y)=\frac{m_d}{ze}
\int_{t_k}^{t_{k+1}}J_{\mathrm{ion}}(x,y,t)\,dt
\]

- \(z,m_d,A_{\mathrm{eff}}\), scan map을 분리 입력한다.
- incident/implanted/retained/active dose를 서로 다른 field로 저장한다.
- Faraday-cup current만 있으면 “measured ionic fluence”라고 표기하고 retained dose라고 부르지 않는다.

**B. Random/amorphous core profile**

- channeling이 배제되거나 amorphous target임이 확인된 경우에만 Gaussian/asymmetric half-Gaussian을 사용한다.
- profile parameter는 species·host·energy·dose별 table에서 가져온다.
- interpolation/extrapolation 여부를 기록한다.
- \(z_m\)과 centroid \(R_p\)를 혼동하지 않는다.

**C. Channeling/damage gate**

다음 중 하나라도 true/unknown이면 Gaussian-only result를 quantitative result로 내지 않는다.

- single crystal인데 orientation/miscut이 없음
- tilt/twist 또는 beam divergence가 없음
- 저에너지 P/As에서 channeling을 배제하지 못함
- dose-dependent damage가 모델에 없음
- flux/temperature history가 없는데 dynamic annealing이 중요할 수 있음
- 4H-SiC 등 host/polytype가 calibration table 밖임

이 경우 crystal-aware BCA/trajectory model 또는 실측 profile kernel을 요구한다. 자료가 없으면 “channeling not resolved / out of validated domain”으로 반환한다.

**D. Metrology wrapper**

- physical \(C_{\mathrm{true}}(z)\)와 observed \(C_{\mathrm{SIMS}}(z)\)를 별도 객체로 둔다.
- SIMS mixing, roughness, depth calibration, matrix-specific RSF 및 detector response를 measurement model에 포함한다.
- independent fluence와 profile measurement의 source/uncertainty를 함께 저장한다.
- validation은 core, tail, total dose, \(R_p\), \(\Delta R_p\)로 분해한다.

### 7.2 최소 state vector

| 상태 | 단위 | 업데이트 원인 |
|---|---|---|
| cumulative incident fluence \(\Phi_{\mathrm{inc}}\) | ions/cm² | beam current × time / charge / area |
| retained dose \(\Phi_{\mathrm{ret}}\) | atoms/cm² | trapping, backscatter, sputtering |
| damage/amorphous state \(D\) | dimensionless 또는 dpa | dose, flux, temperature, species |
| surface recession \(r_s\) | nm | sputter yield × fluence |
| profile moments \(R_p,\Delta R_p,\gamma_1,\gamma_2\) | nm, nm, dimensionless, dimensionless | species/energy/host/damage |
| channeling fraction \(f_{\mathrm{ch}}\) | dimensionless | orientation, tilt/twist, divergence, dose, damage |
| measurement response ID | categorical | SIMS/GEXRF/GIXRF/RBS 등 |

\(D\)와 \(f_{\mathrm{ch}}\)의 universal kinetic equation/coefficient는 **not found**. 위 구조는 데이터가 들어오면 업데이트할 수 있도록 제안하는 software architecture이지 검증된 universal physical law가 아니다.

### 7.3 Out-of-domain 반환

species/isotope, charge state, energy calibration, effective scan area/current history, wafer orientation/tilt/twist/divergence, surface/oxide/damage state, temperature/dose rate, measurement technique/uncertainty가 누락되면 결과에 **validated=false**를 붙인다. “nominal dose + nominal energy + material name”만으로 \(R_p,\Delta R_p\)가 수치 검증됐다고 처리하지 않는다.

---

## 8. 최종 판정

- 가장 위험한 오용: \(R_p(E),\Delta R_p(E)\)를 species와 host만으로 정해 모든 crystal orientation/dose에 재사용.
- 두 번째 오용: Faraday-cup current integral을 retained dose 또는 active dose라고 부르는 것.
- 세 번째 오용: SIMS curve를 instrument response 보정 없이 물리적 as-implanted profile로 취급.
- 네 번째 오용: 7° tilt 또는 SRIM peak agreement를 channeling-free profile의 증거로 삼는 것.
- 권장 기본값: 조건별 profile table + asymmetric core + channeling gate + dose/damage state + measurement-response layer.
- 검증 범위 밖에서는 숫자를 억지로 출력하지 말고 out-of-domain/insufficient metrology를 반환한다.

---

## 9. 주요 출처

1. W. H. Gries (1992), “Preparation and certification of ion-implanted reference materials: A critical review,” *Pure and Applied Chemistry* 64(4), 545–574. https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf
2. J. Lindhard, M. Scharff, H. E. Schiøtt (1963), “Range Concepts and Heavy Ion Ranges,” *Mat. Fys. Medd. Dan. Vid. Selsk.* 33(14). https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-33-14.pdf
3. J. Lindhard (1965), “Influence of Crystal Lattice on Motion of Energetic Charged Particles,” *Mat. Fys. Medd. Dan. Vid. Selsk.* 34(14). https://indico.ictp.it/event/a02235/contribution/26/material/0/0.pdf
4. C. Bresolin, C. Zaccherini, M. Anderle, R. Canteri (1990), “A comparison between zero and seven degrees of tilt implantation,” *Nuclear Instruments and Methods in Physics Research B* 51, 122–124. https://doi.org/10.1016/0168-583X(90)90511-R
5. Y. Ning, W.-K. Chu, B. Patnaik, N. Parikh, S. Corcoran, C. Kirschbaum, K. Varahramyan (1991), “Channeling effect of P implantation in Si(100),” *Nuclear Instruments and Methods in Physics Research B* 59–60, 1061–1066. https://www.sciencedirect.com/science/article/pii/0168583X9195615P
6. R. Schreutelkamp et al. (1989), “Deep implants by channeling implantation,” *Materials Science and Engineering B* 2(1–3), 139–143. https://doi.org/10.1016/0921-5107(89)90088-3
7. M. Posselt, L. Bischoff, J. Teichert (2001), “Influence of dose rate and temperature on ion-beam-induced defect evolution in Si,” *Applied Physics Letters* 79(10), 1444–1446. https://doi.org/10.1063/1.1396319
8. A. Kuznetsov et al. (2003), dynamic annealing/defect evolution in 4H-SiC, *Journal of Applied Physics* 94, 7112–7115. https://doi.org/10.1063/1.1622797
9. M. Posselt et al. (2003), dynamic annealing/channeling profile study, *Journal of Applied Physics*. https://doi.org/10.1063/1.1533092
10. S. Kayser et al. (2015), GEXRF/GIXRF low-energy implantation depth profiling, *Journal of Analytical Atomic Spectrometry* 30, 1087–1098. https://doi.org/10.1039/C4JA00461B
11. M. Pepponi et al. (2004), As ultrashallow junction dose and depth-profile comparison, *Spectrochimica Acta Part B* 59, 1585–1593. https://doi.org/10.1016/j.sab.2004.04.014
12. M. Tomita et al. (2003), SIMS round-robin / As-implanted Si depth profiling, *Applied Surface Science* 203–204, 465–469. https://doi.org/10.1016/S0169-4332(02)00702-X
13. P. Sang et al. (2020), “Ion implantation of aluminum in 4H-SiC epilayers from 90 keV to above 1 MeV,” *Nuclear Instruments and Methods in Physics Research B* 480, 25–31. https://doi.org/10.1016/j.nimb.2020.08.007
14. D. Jang et al. (2024), “Investigating Structural and Surface Modifications in Ion-Implanted 4H-SiC for Enhanced Dopant Distribution Analysis in Power Semiconductors,” *Materials* 17(23), 5734. https://doi.org/10.3390/ma17235734
15. A. Jurewicz et al. (2021), low-fluence SIMS quantification in DLC, *Journal of Analytical Atomic Spectrometry* 36, 194–209. https://doi.org/10.1039/D0JA00469F
16. M. Rieck et al. (2023), “Depth profiling and standardization from the back side of a sample for accurate analyses,” *Rapid Communications in Mass Spectrometry* 37, e9454. https://doi.org/10.1002/rcm.9454
17. Rieck et al. raw dataset, AstroRepo. https://doi.org/10.26022/IEDA/112732
18. NIST SRM 2133 certificate, Phosphorus-Implanted Silicon. https://tsapps.nist.gov/srmext/certificates/2133.pdf
19. C. Colaux et al. (2015), Faraday-cup/RBS fluence metrology, *Analyst*. https://doi.org/10.1039/C4AN02316A
20. JCGM 100:2008, *Evaluation of measurement data — Guide to the expression of uncertainty in measurement*. https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf

---

## 10. 이 관점이 우리 시뮬레이터에서 바꾸는 것

| 권고 | 우리 모델에서 바뀌는 점 | 근거 URL |
|---|---|---|
| incident / implanted / retained / active dose 분리 | dose ledger와 anneal/activation stage 분리 | https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf |
| 전류·charge state·scan area를 별도 입력 | current integral의 denominator 및 neutral/cross-contamination 검증 | https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf |
| 7° tilt를 channeling-free 판정으로 쓰지 않음 | orientation·tilt·twist·beam divergence별 gate | https://doi.org/10.1016/0168-583X(90)90511-R ; https://www.sciencedirect.com/science/article/pii/0168583X9195615P |
| dose rate와 temperature를 상태 입력으로 저장 | 누적 dose뿐 아니라 damage/annealing state 업데이트 | https://doi.org/10.1063/1.1396319 ; https://doi.org/10.1063/1.1622797 |
| Gaussian은 random/amorphous core에 한정 | asymmetric core와 별도 channeling-tail population, 미검증 시 out-of-domain | https://publications.iupac.org/pac-2007/1992/pdf/6404x0545.pdf ; https://doi.org/10.1039/C4JA00461B |
| SiC에 Si parameter를 재사용하지 않음 | polytype·orientation·energy별 calibration table | https://doi.org/10.1016/j.nimb.2020.08.007 ; https://doi.org/10.3390/ma17235734 |
| SIMS profile과 physical profile 분리 | true profile과 measured profile을 별도 데이터 객체로 저장 | https://doi.org/10.1016/j.sab.2004.04.014 ; https://doi.org/10.1039/D0JA00469F |
| validation tolerance 사전 고정 | uncertainty budget과 engineering tolerance로 acceptance freeze, 불확도 미공개면 unscored | https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf |
