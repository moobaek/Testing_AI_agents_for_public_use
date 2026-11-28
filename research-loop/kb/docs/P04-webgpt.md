---
id: P04-webgpt
question_id: P04
domain: common-engine
source: webgpt
title: 좁은 통로의 표면 반응 · 흡착 — 노출 시간 모델과 독립 물성
origin: 공통 엔진 남은 작업 — 임의 표면 위상 · 반응열 · 반응기 공급 결합 · 독립 물성 검증
---
# P04 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c8a-3c70-83e8-9c86-57ac5a2ff6e3](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c8a-3c70-83e8-9c86-57ac5a2ff6e3)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Extending and Validating Diffusion–Adsorption / Surface-Reaction Models in Blind and High-Aspect-Ratio Features

## Executive assessment

For a process-independent common physics engine, the strongest established core is a **transient diffusion–reaction model with explicit surface occupancy**, supplemented by asymptotic ALD formulas for screening and by a Thiele-modulus classification for regime selection. The core transport should switch among molecular, Knudsen, and transition regimes rather than treating “diffusion coefficient” as one universal property. The surface model should keep **adsorption probability, site capacity, reversibility/desorption, and reaction stoichiometry separate**; published ALD “sticking coefficients” often combine several of these effects and can differ by more than an order of magnitude solely because they were inferred with different transport models. Gordon’s analytical exposure law, Elam’s ultrahigh-aspect-ratio nanopore results, and the Ylilammi–Ylivaara–Puurunen continuum model form a useful hierarchy from screening equation to transient profile simulation. (<https://pubs.acs.org/doi/abs/10.1021/cm0303080>; <https://www.mindat.org/reference.php?id=4298488>)

For validation, the best semiconductor benchmark currently available for your use case is the **PillarHall lateral high-aspect-ratio (LHAR) TMA/H₂O Al₂O₃ system**, because its geometry is close to a blind constant-height channel, published profile measurements exist over aspect ratios into the thousands, and at least one raw thickness-profile spreadsheet is publicly downloadable. It should be complemented by Gordon’s HfO₂ hole experiment and Elam’s 65 nm anodic-alumina pores to cover circular geometry and much higher Knudsen character. The key methodological restriction is that parameters fitted to those conformality profiles are **calibration parameters, not independent material-property measurements**. A held-out profile must not be used to infer the sticking coefficient later claimed to predict it. (<https://pubs.acs.org/doi/abs/10.1021/cm0303080>; <https://pubs.acs.org/doi/10.1021/acsaenm.5c00519>)

Two extensions deserve priority beyond your current blind constant-cross-section scope. First, replace fixed inlet partial pressure by a **reactor-supply state or boundary model** whenever surface uptake can materially deplete the available precursor or when pulse rise/fall time is comparable with feature filling. Second, add reaction heat only where the product of reacted amount and molar reaction enthalpy gives a temperature excursion comparable with the process temperature tolerance; direct calorimetry shows that TMA/H₂O ALD is strongly exothermic, but wafer-scale heat excursions are usually far less important than in high-area powders or porous substrates. Direct calorimetry measured −342 ± 39 kJ mol⁻¹ for the TMA half-reaction and −252 ± 11 kJ mol⁻¹ for the water half-reaction at about 400 K. (<https://pubs.acs.org/doi/10.1021/acs.chemmater.7b01491>; <https://hero.epa.gov/reference/4264864/>)

The largest blocker to a genuinely predictive “common” engine is not the PDE machinery. It is **property identifiability and transferability**: absolute sticking probabilities, active-site densities, desorption constants, and surface-state-dependent reaction probabilities are sparsely measured independently. Most values used in high-aspect-ratio ALD modeling are inferred from the same profiles that the models seek to reproduce. That limitation should be exposed explicitly in your asset/property provenance rather than hidden in a generic “reaction coefficient.”

## Established transport and exposure models

### Gordon exposure model

Gordon, Hausmann, Kim, and Shepard, *Chemical Vapor Deposition* 9 (2003) 73–78, developed a kinetic model for ALD coverage in narrow circular holes and trenches. The essential result is that conformal coating requires both enough total precursor molecules to supply the internal surface and enough entrance pressure–time exposure for molecules to penetrate before being consumed. Their HfO₂ experiment used tetrakis(dimethylamido)hafnium/water and holes with aspect ratio about 43. DOI: `https://doi.org/10.1002/cvde.200390005`. (<https://pubs.acs.org/doi/abs/10.1021/cm0303080>; <https://www.mindat.org/reference.php?id=4298488>)

For a circular hole of length \(L\), diameter \(d\), and aspect ratio

\[
a=\frac{L}{d},
\]

the Gordon result can be written

\[
(Pt)_{\rm HAR}
=
(Pt)_{\rm flat}
\left[
1+\frac{19}{4}a+\frac{3}{2}a^2
\right].
\]

For \(a\gg1\),

\[
(Pt)_{\rm HAR}\approx
\frac{3}{2}(Pt)_{\rm flat}a^2.
\]

For a flat surface with unit reaction probability, the characteristic saturation exposure is proportional to the surface site density \(N_s\) and molecular thermal momentum,

\[
(Pt)_{\rm flat}
=
N_s\sqrt{2\pi m k_B T}.
\]

If only a fraction \(s\) of wall collisions react, the simplest extension divides the collision requirement by \(s\),

\[
(Pt)_{\rm flat}
\propto
\frac{N_s\sqrt{2\pi m k_BT}}{s}.
\]

The square-aspect-ratio dependence is the important invariant: in the high-AR, molecular-transport limit, penetration time/exposure rises approximately as \(L^2/d^2\), as expected for a diffusive random walk. Gordon reported that an exposure adequate on a planar surface was insufficient in the AR≈43 holes and that an exposure on the order of \(9\times10^3\) Langmuir was required for conformal HfO₂. The exact uncertainty on that exposure was **not found** in the primary-source material retrieved here. (<https://pubs.acs.org/doi/abs/10.1021/cm0303080>; <https://www.mindat.org/reference.php?id=4298488>)

**Validity.** Gordon’s closed-form expression is a screening model, not a general transient reactor model. It assumes a simple high-aspect-ratio feature, molecular/Knudsen wall-collision transport, effectively irreversible consumption during the reactive half-cycle, and a prescribed pressure at the feature entrance. It does not resolve arbitrary cross-section changes, time-dependent reactor depletion, multicomponent gas diffusion, reversible adsorption, or local temperature rise. Those omissions are exactly where your general engine should transition to the PDE/network model rather than stretching the closed form beyond its derivation. (<https://pubs.acs.org/doi/abs/10.1021/cm0303080>)

### Transient diffusion with surface occupancy

A more implementation-ready formulation is the Ylilammi–Ylivaara–Puurunen model: M. Ylilammi, O.M.E. Ylivaara, and R.L. Puurunen, “Modeling growth kinetics of thin films made by atomic layer deposition in lateral high-aspect-ratio structures,” *Journal of Applied Physics* 123 (2018) 205301, DOI `https://doi.org/10.1063/1.5028178`. It explicitly couples gas transport to adsorption and desorption, and was compared with measured Al₂O₃ and TiO₂ LHAR profiles. The authors emphasize that their lumped sticking coefficient should not automatically be interpreted as one elementary-reaction probability. (<https://library.iitd.ac.in/research/authors/A5078263527/publications/>)

The gas balance in one spatial dimension has the general form

\[
\frac{\partial C_A}{\partial t}
=
\frac{\partial}{\partial x}
\left(
D_{\rm eff}\frac{\partial C_A}{\partial x}
\right)
-
\frac{S}{V}\,r_s,
\]

where \(C_A\) is gas concentration, \(S/V\) is internal surface area per pore volume, and \(r_s\) is net surface uptake in mol m⁻² s⁻¹ or molecules m⁻² s⁻¹. For a slit of gap \(H\) and width much greater than \(H\),

\[
\frac{S}{V}\simeq \frac{2}{H};
\]

for a circular pore of diameter \(d\),

\[
\frac{S}{V}= \frac{4}{d}.
\]

The mean thermal speed is

\[
\bar v_A=
\sqrt{\frac{8RT}{\pi M_A}}.
\]

A collision-controlled adsorption flux is then

\[
r_{\rm ads}
=
s(1-\theta)
\frac{p_A}{\sqrt{2\pi M_A RT}},
\]

when expressed per unit area in molar form with consistent units. Here \(\theta\) is fractional site occupancy and \(s\) is a lumped reactive sticking probability. Ylilammi et al. used an adsorption/desorption form equivalent to

\[
f_{\rm ads}
=
(1-\theta)cN_A
\frac{p_A}{\sqrt{2\pi M_A RT}},
\]

\[
f_{\rm des}=q\theta P_d,
\]

\[
\frac{d\theta}{dt}
=
\frac{f_{\rm ads}-f_{\rm des}}{q},
\]

with equilibrium constant

\[
K=
\frac{\theta_{\rm eq}}
{p_A(1-\theta_{\rm eq})}.
\]

This is a Langmuir-type closure. It is established as a useful reduced model; it is **not established that one Langmuir site and one constant \(s\) represent the actual multistep TMA/H₂O or TiCl₄/H₂O chemistry over all coverage and temperature conditions**. (<https://library.iitd.ac.in/research/authors/A5078263527/publications/>)

Site capacity can be tied to measurable film quantities rather than left arbitrary. In the Ylilammi formulation,

\[
q \sim
\frac{b_{\rm film}}{b_A}
\frac{\rho_{\rm film}\,{\rm GPC}_{\rm sat}}{M_{\rm film}}N_A,
\]

where the \(b\)'s account for stoichiometric incorporation. This is useful for your engine because it separates a **capacity parameter** from a **kinetic probability**.

### Molecular, Knudsen, and transition diffusion

For dilute binary molecular diffusion, a kinetic-theory diffusivity \(D_m\) is appropriate when intermolecular collisions dominate; for Knudsen transport, wall collisions dominate. Ylilammi et al. use a Knudsen diffusivity for a wide rectangular channel based on the hydraulic dimension:

\[
D_K
=
\frac{H}{3}
\sqrt{\frac{8RT}{\pi M_A}},
\]

up to the geometry convention used for the effective diameter; equivalent pore formulas are often written

\[
D_K=\frac{d_p}{3}
\sqrt{\frac{8RT}{\pi M_A}}
\]

for a cylindrical pore of diameter \(d_p\). (<https://library.iitd.ac.in/research/authors/A5078263527/publications/>)

A standard engineering interpolation between molecular and Knudsen limits is the Bosanquet relation,

\[
\frac{1}{D_{\rm eff}}
=
\frac{1}{D_m}
+
\frac{1}{D_K}.
\]

It has the correct limiting behavior as either collision mechanism dominates, but it is still a reduced approximation; in multicomponent mixtures, pressure-driven porous flow, or strong composition gradients, the **Dusty Gas Model or Boltzmann transport** is more defensible. (<https://library.iitd.ac.in/research/authors/A5078263527/publications/>)

The usual Knudsen number is

\[
Kn=\frac{\lambda}{L_c},
\]

with mean free path \(\lambda\) and characteristic feature dimension \(L_c\). Common engineering regime labels are approximately continuum \(Kn<0.01\), slip \(0.01<Kn<0.1\), transition \(0.1<Kn<10\), and free-molecular \(Kn>10\). Those numerical boundaries are **conventions rather than phase transitions**; your model selector should therefore blend or choose physics according to error requirements, not switch discontinuously at exactly \(Kn=0.1\) or 10.

For your architecture, the implementation decision should therefore be:

\[
D_{\rm transport}=
\begin{cases}
D_m, & Kn\ll1,\\[3pt]
(D_m^{-1}+D_K^{-1})^{-1}, & \text{reduced transition model},\\[3pt]
D_K, & Kn\gg1,
\end{cases}
\]

with a higher-fidelity Dusty-Gas/Boltzmann branch when concentration, multicomponent, or rarefaction effects make the scalar diffusivity approximation inadequate.

### Diffusion-limited versus reaction-limited behavior

A useful unifying quantity is the **Thiele modulus**. For a first-order volumetric sink,

\[
D_{\rm eff}\nabla^2 C-k_v C=0,
\]

the characteristic modulus is

\[
\Phi=L\sqrt{\frac{k_v}{D_{\rm eff}}}.
\]

For collision-controlled uptake in a slit,

\[
k_v
=
\frac{S}{V}
\frac{s\bar v}{4}
\simeq
\frac{s\bar v}{2H},
\]

and therefore

\[
\boxed{
\Phi_{\rm slit}
=
L\sqrt{\frac{s\bar v}{2H D_{\rm eff}}}
}.
\]

For a cylindrical pore,

\[
k_v
=
\frac{4}{d}
\frac{s\bar v}{4}
=
\frac{s\bar v}{d},
\]

so

\[
\boxed{
\Phi_{\rm cyl}
=
L\sqrt{\frac{s\bar v}{dD_{\rm eff}}}
}.
\]

These expressions are valid for a linear, unsaturated sink. During ALD saturation, replace \(s\) by \(s(1-\theta)\) or solve the nonlinear occupancy equation; otherwise a constant-\(\Phi\) model exaggerates late-time consumption.

For a blind, constant-section one-dimensional pore with entrance \(C(0)=C_0\) and no-flux distal end \(C'(L)=0\), the first-order steady solution is

\[
\frac{C(x)}{C_0}
=
\frac{\cosh[\Phi(1-x/L)]}{\cosh \Phi}.
\]

Thus \(\Phi\ll1\) gives nearly uniform concentration and reaction-limited behavior, whereas \(\Phi\gg1\) gives a sharp entrance-weighted depletion profile and diffusion limitation. The familiar catalyst-engineering statements such as “\(\Phi<0.4\) is negligible diffusion resistance” and “\(\Phi>4\) is strongly diffusion limited” are useful heuristics, not exact universal boundaries; acceptance should be based on the actual effectiveness-factor error your application tolerates.

Elam, Routkevitch, Mardilovich, and George supplied experimental evidence for the two regimes in anodic alumina pores: *Chemistry of Materials* 15 (2003) 3507–3517, DOI `https://doi.org/10.1021/cm0303080`. Their pores were about 65 nm in diameter and 50 μm long, reaching aspect ratios of order \(10^3\)–\(10^4\) depending on the relevant definition. They observed behavior consistent with \(t^{1/2}\)-type penetration when diffusion controlled and approximately linear-in-time penetration when surface reaction was sufficiently slow. Their inferred reaction probabilities were on the order of \(10^{-3}\) for an Al₂O₃ process and as low as \(10^{-8}\) for the slow SiO₂ case; these are **model-inferred effective probabilities**, not direct beam-scattering measurements. (<https://pubs.acs.org/doi/abs/10.1021/cm0303080>; <https://www.mindat.org/reference.php?id=4298488>)

### Purge-time model

There is no universally valid ALD “purge time = \(nL^2/D\)” constant independent of endpoint, reactor dynamics, desorption, and geometry. The clean derivation for your present blind-channel geometry is the diffusion eigenproblem after the entrance concentration is switched to zero:

\[
\frac{\partial C}{\partial t}
=
D_{\rm eff}\frac{\partial^2C}{\partial x^2},
\quad
C(0,t)=0,
\quad
\left.\frac{\partial C}{\partial x}\right|_{x=L}=0.
\]

The eigenvalues are

\[
\lambda_n=
D_{\rm eff}
\left[
\frac{(n+1/2)\pi}{L}
\right]^2,
\]

so the slowest diffusion time constant is

\[
\boxed{
\tau_{\rm purge}
=
\frac{4L^2}{\pi^2D_{\rm eff}}
}.
\]

For any explicitly chosen residual criterion \(\epsilon\), the long-time purge estimate is

\[
t_{\rm purge}
\sim
\tau_{\rm purge}
\ln\!\left(\frac{A}{\epsilon}\right),
\]

where \(A\) depends on whether the endpoint is distal concentration, mean concentration, total inventory, or another functional of \(C(x,t)\). **Do not hard-code \(A=1\)** unless that endpoint and initial condition have been derived accordingly. For a production engine, define purge completion operationally, for example:

\[
\frac{\int_V C_A\,dV}{\int_V C_A(t_0)\,dV}<\epsilon,
\]

or

\[
p_{A,\rm distal}<p_{\rm cross-reaction,max}.
\]

If reversible adsorption matters, purge must also clear the adsorbed inventory,

\[
\frac{d\theta}{dt}=-k_{\rm des}\theta+\cdots,
\]

and the purge can become desorption-limited rather than diffusion-limited. Ylilammi’s explicit desorption term provides the appropriate reduced-state structure; a diffusion-only purge calculation is then unsafe. (<https://library.iitd.ac.in/research/authors/A5078263527/publications/>)

## Independent properties and high-aspect-ratio datasets

The property situation is uneven. There are good **profile datasets** and good **direct mass/heat measurements**, but comparatively few measurements of an absolute, transferable sticking probability on a defined coverage state. For model provenance, the database should therefore tag each value as `direct_surface_measurement`, `dose_response_measurement`, `profile_inferred`, or `model_assumed`.

| Pair / quantity | Conditions and value | Evidence class | Uncertainty / limitations |
|---|---|---|---|
| TMA on hydroxylated Al₂O₃, reactive sticking | Arts et al. obtained approximately \(0.5\times10^{-3}\) to \(2\times10^{-3}\) near a nominal reactor setpoint 275 °C; estimated substrate temperature about 220 °C | **Conformality-profile inferred** | Range reported from profile analysis; not a direct molecular-beam probability |
| H₂O on methylated Al₂O₃, reactive sticking | approximately \(0.8\times10^{-4}\) to \(2\times10^{-4}\) under the same ALD process family | **Conformality-profile inferred** | Water exhibited “soft saturation”; transfer outside conditions is risky |
| TMA initial uptake on SiO₂ / H–Si | spectroscopic SFG study gives a TMA reaction probability on the order of \(2\times10^{-3}\)–\(5\times10^{-3}\) over roughly 100–300 °C in the associated analysis | **Direct in-situ spectroscopy plus flux/site-density inference** | Depends on assumed OH density and Hertz–Knudsen flux; formal confidence interval **not found** |
| TDMAT / TiO₂ growth chemistry | \(s \approx 0.020\pm0.005\) at 180 °C in HAR-hole analysis | **Profile-fitted** | Geometry/model dependent; not an independent collision experiment |
| TMA/H₂O Al₂O₃ saturation kinetics at 125 °C | QCM measured mass-gain versus TMA and H₂O exposure; modified Langmuir dose-response needed because low-T reactions were not perfectly self-limiting | **Direct gravimetric dose-response** | Exact single “saturation dose” with transferable uncertainty **not found** in the accessible primary text |
| CVI MTS/H₂ SiC apparent sticking | \(10^{-7}\)–\(10^{-6}\) for MTS on Cl-rich surface; about \(10^{-4}\) on Cl-lean surface; about \(10^{-2}\) for CH₂SiCl₃; 900–1000 °C, 2.7 kPa, ~1 s residence, AR 1000:1 | **Profile-fitted + gas-reaction modeling** | Surface-state dependent by orders of magnitude; activation energies 54–196 kJ mol⁻¹ |

The TMA/H₂O direct spectroscopy source is V. Vandalon and co-workers, “Initial Growth Study of Atomic-Layer Deposition of Al₂O₃ by Vibrational Sum-Frequency Generation,” *Langmuir* 35 (2019), DOI `https://doi.org/10.1021/acs.langmuir.9b01600`. The experiment directly observes surface vibrational chemistry on SiO₂ and H-terminated Si(111), which is materially stronger evidence about initial reaction state than a fitted HAR profile, although conversion from uptake to a numerical sticking probability still requires a molecular flux and site-density assumption. (<https://pubs.acs.org/doi/10.1021/acs.langmuir.9b01600>; <https://pmc.ncbi.nlm.nih.gov/articles/PMC6694409/>)

The low-temperature direct QCM dose-response source is J.W. Elam and co-workers, “Quartz Crystal Microbalance Studies of Al₂O₃ Atomic Layer Deposition Using Trimethylaluminum and Water at 125 °C,” *Journal of Physical Chemistry C* (2009), DOI `https://doi.org/10.1021/jp9049268`. QCM is valuable for your property layer because it measures total mass uptake independently of HAR transport. It should be used to constrain capacity and dose-response before a conformality profile is used to constrain transport/reaction probability. (<https://pubmed.ncbi.nlm.nih.gov/19757806/>; <https://pubs.acs.org/doi/10.1021/jp9049268>)

A central caution is that “the TMA sticking coefficient” is not a single universal material constant. Values in the ALD literature span roughly \(10^{-3}\) to \(10^{-1}\) depending on temperature, surface state, definition, and inference model; therefore your asset schema should store at least **precursor, surface termination, coverage state, temperature, inference method, model used, and original uncertainty** alongside \(s\). Collapsing those data to one lookup table indexed only by precursor/material would create false precision.

### Lateral high-aspect-ratio structures

The PillarHall family is particularly suitable for validation because the gas travels laterally beneath a removable membrane, producing a measurable coating-thickness profile as a function of distance. Typical published structures use a nominal gap around 500 nm and lengths from micrometres to millimetres, permitting structural aspect ratios well above 1000 and in some versions above 10,000.

In the 2018 Ylilammi–Ylivaara–Puurunen experiment, Al₂O₃ was grown from TMA/H₂O at 300 °C in a Picosun R-150 reactor with 0.1 s TMA pulse / 4.0 s purge and 0.1 s H₂O pulse / 4.0 s purge, for 500 cycles. Nitrogen flow was 150 sccm through each reactant line and chamber pressure was approximately 300 Pa. The nominal LHAR channel was 0.5 μm high and 1 mm long, corresponding to AR≈2000. Reflectometry was performed in approximately 2 μm increments using a spot of order 5 μm; the authors estimated thickness precision around 3 nm because of roughness and optical-fit limitations. Their TiO₂/TiCl₄/H₂O comparison at 110 °C used the same 0.1/4.0 s timing and 1000 cycles. These details make the experiment reproducible enough to be useful as an engineering validation case.

The parameters reported by the model fit illustrate why calibration and validation must be separated:

\[
\begin{array}{l|cc}
 & \mathrm{Al_2O_3} & \mathrm{TiO_2}\\
\hline
H &500\ {\rm nm}&500\ {\rm nm}\\
p_{A,0}&147\ {\rm Pa}&25.7\ {\rm Pa}\\
s_{\rm fitted}&0.00572&0.10\\
K&219\ {\rm Pa^{-1}}&0.252\ {\rm Pa^{-1}}\\
{\rm GPC}_{sat}&105.6\ {\rm pm}&54.4\ {\rm pm}\\
{\rm fit\ RMS}&0.974\ {\rm nm}&1.525\ {\rm nm}
\end{array}
\]

Those RMS values are **fit residuals on calibration profiles**, not independent prediction errors. In particular, an RMS smaller than the stated few-nanometre measurement precision does not establish sub-nanometre physical accuracy.

A later open PillarHall benchmark by J. Yim and co-workers, “Saturation profile based conformality analysis for atomic layer deposition: aluminum oxide in lateral high-aspect-ratio channels,” *Physical Chemistry Chemical Physics* 22 (2020) 23107–23120, DOI `https://doi.org/10.1039/D0CP03358H`, provides a particularly valuable TMA/H₂O Al₂O₃ data series. A raw spreadsheet is deposited at Zenodo DOI `https://doi.org/10.5281/zenodo.3974438`. The deposited sample is a 300 °C, 500-cycle Al₂O₃ profile in a PillarHall LHAR3 structure with nominal 500 nm gap and includes measurement position, fitted thickness and fit-quality information. This should be considered **raw downloadable experimental data**, unlike many older ALD papers where only plots are available. The authors also discuss membrane-remnant rejection and horizontal-coordinate alignment, so those preprocessing steps must be frozen before a blind validation run rather than adjusted after comparing with simulation.

For older canonical datasets:

**Gordon HfO₂ holes:** experimental profile/exposure information is published, but raw machine-readable data were **not found** in this research pass; use the paper as a digitizable plot / integral exposure benchmark.

**Elam anodic-alumina pores:** profiles and microscopy/EPMA data are published for ∼65 nm-diameter, ∼50 μm-long pores; machine-readable raw profile data were **not found**. DOI `https://doi.org/10.1021/cm0303080`. (<https://pubs.acs.org/doi/abs/10.1021/cm0303080>; <https://www.mindat.org/reference.php?id=4298488>)

**CVI SiC ultradeep channels:** Shima, Otaka, Sato, Funato and co-workers, *ACS Applied Engineering Materials* 3 (2025) 3065–3082, DOI `https://doi.org/10.1021/acsaenm.5c00519`, used AR=1000:1 microchannels at 900–1000 °C and 2.7 kPa. Supporting information contains relative-thickness profiles, curve fits, molecular-diffusion information, XPS, and inferred available-site effects. The apparent sticking probability spans \(10^{-7}\) to \(10^{-2}\) depending on gas species and chlorine termination. This is an excellent independent **non-ALD reaction–transport benchmark**, but its \(\eta\) values are still inferred from profiles and gas-phase modeling rather than direct surface-beam experiments. (<https://pubs.acs.org/doi/10.1021/acsaenm.5c00519>)

## Arbitrary geometry and varying cross-section

For arbitrary surface topology, a single one-dimensional “effective channel length” becomes unreliable as soon as there are junctions, variable hydraulic diameter, shadowed cavities, or ballistic line-of-sight effects. Three model classes are established.

A **finite-volume/finite-element diffusion–reaction model** is the simplest extension when \(Kn\) is low to moderate and a scalar or multicomponent diffusion law remains defensible:

\[
\frac{\partial (\epsilon C_i)}{\partial t}
+
\nabla\cdot(C_i\mathbf u)
=
\nabla\cdot
\left(
\epsilon \mathbf D_i\nabla C_i
\right)
-
a_s r_i.
\]

Surface states live on CAD faces,

\[
\frac{d\boldsymbol{\theta}}{dt}
=
\mathbf R_s
(\mathbf p,T,\boldsymbol{\theta}),
\]

while the gas lives in cells/regions. This maps naturally onto your existing central-state / face-role architecture: CAD surfaces own surface chemistry, volume regions own transport, and coupling is through boundary molar flux.

A **pore-network model** replaces each throat by a conductance and each node by a gas inventory. For a throat \(e\),

\[
\dot n_{i,e}
=
G_{i,e}(p_{i,a}-p_{i,b}),
\]

with \(G_{i,e}\) computed from molecular, Knudsen, or transition transport. Surface area and adsorption capacity are assigned to throat walls or node control volumes. This is the recommended reduced model for branched channels when full 3-D discretization is unnecessarily expensive. The key loss relative to full geometry is that local angular incidence and shadowing are collapsed into scalar conductances.

A **ballistic/Boltzmann transport model** is appropriate in the free-molecular limit. Cale and co-workers developed feature-scale methods in which surface elements exchange particles according to geometry-dependent transmission/view factors, while kinetic Monte Carlo or Boltzmann transport handles wall collisions and chemistry. Gobbert, Prasad and Cale, “Predictive modeling of atomic layer deposition on the feature scale,” *Thin Solid Films* 410 (2002) 129–141, DOI `https://doi.org/10.1016/S0040-6090(02)00236-5`, coupled feature-scale gas transport with adsorption/desorption and purge chemistry. Cale, Bloomfield and Gobbert later described free-molecular ballistic transport reaction models and transient kinetic transport formulations capable of three-dimensional feature calculations. These are established numerical formulations; many early publications demonstrate physics and compare with canonical ALD cases, but they do **not** supply broad held-out experimental validation over arbitrary CAD geometry.

The practical hierarchy for your engine should be:

\[
\text{1-D channel}
\rightarrow
\text{network}
\rightarrow
\text{3-D continuum}
\rightarrow
\text{ballistic/Boltzmann},
\]

chosen by geometry topology and \(Kn\), not by process name. ALD, CVI, adsorption, catalyst pores and sterilant penetration can then share the transport substrate while supplying different surface adapters.

For varying cross-section \(A(x)\), the minimal conservative 1-D extension is

\[
\frac{\partial (A C)}{\partial t}
=
\frac{\partial}{\partial x}
\left[
A D_{\rm eff}
\frac{\partial C}{\partial x}
\right]
-
P_w(x)r_s,
\]

where \(P_w\) is reactive perimeter. The local surface-to-volume factor is

\[
\frac{S}{V}
=
\frac{P_w(x)}{A(x)}.
\]

This is substantially better than replacing the entire geometry by one average hydraulic diameter. Its validity requires that cross-sectional mixing be fast enough that \(C(x)\) can be treated as cross-sectionally uniform. Sharp expansions, line-of-sight molecular transport, or competing side branches violate that assumption and should trigger a network or higher-dimensional model.

For moving CVI boundaries, the deposited film also changes \(A(x,t)\), \(P_w(x,t)\), and therefore \(D_K\) and \(\Phi\). A fully coupled infiltration model should update geometry or porosity:

\[
\frac{\partial h_f}{\partial t}
=
\frac{M_{\rm solid}}{\rho_{\rm solid}}
\,\nu r_s,
\]

and recompute transport conductance. Fixed-geometry ALD is justified only while coating thickness remains small relative to the feature gap.

## Reactor supply, purge, and reaction heat coupling

### Time-varying precursor supply

A constant entrance pressure \(p_A(0,t)=p_0\) is reasonable only if the reactor behaves as a large reservoir relative to feature uptake. A useful minimum supply model is the isothermal well-mixed chamber balance

\[
\frac{V_g}{RT}
\frac{dp_A}{dt}
=
\dot n_{A,\rm in}(t)
-
\frac{S_{\rm eff}}{RT}p_A
-
\dot n_{A,\rm surfaces}.
\]

The feature boundary becomes

\[
p_A(x=0,t)=p_{A,\rm chamber}(t)
\]

rather than a rectangular pulse. This captures source rise time, valve close, pump-down, and depletion by the internal surface without requiring CFD.

Supply coupling matters when the maximum surface demand

\[
N_{\rm demand}
=
A_{\rm internal}q
\]

is not small compared with the available gas inventory

\[
N_{\rm gas}
=
\frac{p_AV_g}{RT},
\]

or when the chamber time constant and feature transport/reaction time are comparable. A useful dimensionless screening ratio is therefore

\[
\Pi_{\rm depletion}
=
\frac{A_{\rm internal}q}
{p_AV_g/(RT)}.
\]

This ratio is an engineering construct rather than a standardized ALD literature parameter. If \(\Pi_{\rm depletion}\ll1\), prescribed pressure is plausible; if it is not small, solve the coupled supply balance and determine the threshold by sensitivity analysis rather than imposing an unsupported universal cut-off.

Recent static-ALD work explicitly models finite chamber inventory and progressive precursor depletion during infiltration, confirming that the constant-boundary approximation can fail for large internal surface area. This is especially relevant to porous beds and CVI preforms, where the reactive body can be a major sink relative to the chamber gas inventory.

For a flowing reactor, spatially uniform chamber pressure can also fail. The next fidelity level is an inlet transfer function or reactor CFD model,

\[
\partial_t C_A+
\nabla\cdot(\mathbf u C_A)
=
\nabla\cdot(D\nabla C_A)-R_A,
\]

whose local outlet supplies the feature-scale model. Do not jump to CFD merely because supply is time dependent; a measured \(p_A(t)\) trace at the part location is a better boundary condition than a complex unvalidated flow model.

### Reaction heat

Reaction heat can be coupled through

\[
\rho c_p\frac{\partial T}{\partial t}
=
\nabla\cdot(k\nabla T)
+
(-\Delta H_r)R_v,
\]

or as a boundary heat flux

\[
q_s''=
(-\Delta H_r)r_s.
\]

For a lumped solid, a first screening estimate is

\[
\Delta T_{\rm ad}
=
\frac{n_{\rm reacted}|\Delta H_r|}
{m c_p}.
\]

Lownsbury, Gladden, Campbell, Kim and Martinson, *Chemistry of Materials* 29 (2017) 8566–8577, DOI `https://doi.org/10.1021/acs.chemmater.7b01491`, directly measured TMA/H₂O Al₂O₃ half-cycle heats at 400 K. The saturated TMA half-cycle released \(163\pm5\ \mu{\rm J}\) on a 0.59 cm² detector and the H₂O half-cycle \(119.5\pm1.5\ \mu{\rm J}\). From independently measured deposited mass, they obtained

\[
\Delta H_{\rm TMA}
=
-342\pm39\ {\rm kJ\,mol^{-1}}
\]

and

\[
\Delta H_{\rm H_2O}
=
-252\pm11\ {\rm kJ\,mol^{-1}}
\]

with the paper’s reaction-stoichiometry convention. This is **direct calorimetry**, not a fitted conformality parameter. (<https://pubs.acs.org/doi/10.1021/acs.chemmater.7b01491>; <https://hero.epa.gov/reference/4264864/>)

Bielinski, Kamphaus, Cheng and Martinson, *Journal of the American Chemical Society* 144 (2022) 15203–15210, DOI `https://doi.org/10.1021/jacs.2c05460`, later obtained 3.46 eV per Al for the TMA half-reaction and 2.76 eV per Al for the water half-reaction with sub-millisecond pyroelectric calorimetry. They also found average TMA half-reaction kinetics at least two orders of magnitude faster than the water half-reaction. (<https://pubmed.ncbi.nlm.nih.gov/35943821/>)

Thus reaction heat should be enabled when either

\[
\Delta T_{\rm ad}
\]

is appreciable relative to your temperature-control tolerance or when the thermal relaxation time

\[
\tau_T\sim\frac{\rho c_pL_T^2}{k}
\]

is comparable with or longer than the reactive pulse. It is especially important for powders, fibrous preforms and other high-internal-area bodies; it is often a second-order correction for a thermally well-clamped planar wafer. The cutoff should be an application tolerance, not a fixed universal temperature rise.

## Independent analogues outside semiconductor ALD

### Catalyst pores

Classical heterogeneous catalyst theory is the cleanest independent validation source for the **reaction–diffusion equations themselves** because its Thiele-modulus and effectiveness-factor results are analytically known and experimentally tested.

For a first-order planar slab,

\[
\eta=
\frac{\tanh\Phi}{\Phi}.
\]

For a first-order sphere,

\[
\eta
=
\frac{3}{\Phi^2}
\left(
\Phi\coth\Phi-1
\right).
\]

These provide exact numerical-verification cases for your solver under their assumptions: constant diffusivity, isothermal first-order reaction, homogeneous porous medium, and fixed external concentration.

T. Pan and B. Zhu, *Chemical Engineering Science* 53 (1998) 933–946, DOI `https://doi.org/10.1016/S0009-2509(97)00385-0`, experimentally investigated effective diffusion under reacting and nonreacting conditions in catalyst pellets and used Thiele-modulus/effectiveness-factor formulations. This is valuable because transport and reaction limitation are tested in a non-ALD domain with different materials and measurement methodology. It is therefore a stronger test of the **generality of your transport–reaction engine** than another TMA/H₂O profile.

The caution is that catalyst “effective diffusivity” usually already folds tortuosity and pore-network statistics into a continuum parameter. It validates the homogenized model, not a CAD-resolved ballistic feature model.

### Porous moisture transport

The building-material literature supplies excellent independent cases for **diffusion plus reversible adsorption/sorption with time-varying boundary humidity**.

The benchmark “Numerical and experimental data set for benchmarking hygroscopic buffering models,” *International Journal of Heat and Mass Transfer* 53 (2010) 3638–3654, DOI `https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039`, reports controlled transient experiments on beds of gypsum board. Relative humidity and temperature were measured at two depths, total moisture accumulation was measured for the complete bed, and both uncoated and acrylic/latex-coated cases were tested. Eight independent numerical models were compared with the measurements, often within experimental uncertainty bounds. The paper explicitly studies sensitivity to sorption isotherm, vapour permeability, and transfer coefficients. (<https://www.sciencedirect.com/science/article/pii/S0017931010001808>)

This case is highly relevant to your common engine because the equation structure,

\[
\frac{\partial w}{\partial t}
=
\nabla\cdot(D_w\nabla w)
+
\text{sorption storage},
\]

is mathematically analogous to gas diffusion coupled to reversible surface occupancy, but its properties and boundary forcing are independently measured. It should not be used to validate ALD chemistry; it should be used to test the generic **state ownership, nonlinear storage, transient boundary, and coupled heat/moisture solver architecture**.

The paper reports experimental uncertainty bounds, so acceptance tolerances can be constructed from those bounds rather than invented. A raw modern repository containing all original measurement channels was **not found in this search**; the publication itself is therefore best treated as a documented benchmark with tables/plots unless the Annex 41 archive is separately obtained.

### Sterilant penetration and lumens

Ethylene-oxide sterilization provides another independent diffusion/desorption domain. Gibson, Matthews and Samuel, *Biomaterials* 10 (1989) 343–348, DOI `https://doi.org/10.1016/0142-9612(89)90076-8`, modeled EO absorption/desorption in polymeric medical-device materials using Fickian diffusion with concentration-dependent diffusivity and compared the calculations with measurements. This is useful for validating diffusion plus storage/desorption, particularly long purge tails, although it is material diffusion rather than free-gas lumen transport.

Mendes, Brandão and Silva, *Journal of AOAC International* 96 (2013) 33–36, DOI `https://doi.org/10.5740/jaoacint.11-506`, measured EO desorption from textile and polymeric medical-device materials over 1.5–59 °C and fitted Fickian diffusivities. Again, it is relevant to purge and residual-inventory prediction, not to ALD sticking probability.

Long, narrow sterilization lumens are experimentally known to be much harder challenges than open surfaces because the distal end combines restricted transport with consumption/decomposition at surfaces and packaging. The sterilization literature therefore supplies useful **endpoint validation cases**—for example distal biological-indicator survival versus lumen length/diameter—but many such studies report pass/fail biological outcomes rather than spatial gas concentration. They are suitable as system-level validation only after a sterilant kill-kinetics adapter is added; using biological failure alone to calibrate a gas diffusivity would make transport and microbial kinetics non-identifiable.

A clean sterilization benchmark for which the full transient gas concentration, lumen geometry, wall reaction, carrier composition, and uncertainty are all openly downloadable was **not found** in this research pass. That is a blocker if you require the same parameter-identifiability standard as the PillarHall benchmark.

### Chemical vapor infiltration

CVI is the closest process analogue beyond ALD because it combines pore transport with a non-self-limiting surface reaction and evolving geometry. Shima and co-workers’ 2025 SiC study is particularly useful: MTS/H₂ was infiltrated into AR=1000:1 microchannels at 900–1000 °C and 2.7 kPa; the analysis identifies first-order behavior over part of the operating range and apparent surface reaction probabilities from \(10^{-7}\) to \(10^{-2}\), strongly dependent on chlorine coverage and reacting species. DOI `https://doi.org/10.1021/acsaenm.5c00519`. (<https://pubs.acs.org/doi/10.1021/acsaenm.5c00519>)

For a first-order CVI wall reaction, the same blind-channel equation applies,

\[
D_{\rm eff}\frac{d^2C}{dx^2}-k_vC=0,
\]

with the same Thiele-modulus solution. What changes relative to ALD is that the sink does not turn off simply because one monolayer has saturated, and the growing solid changes the pore cross-section. This makes CVI an excellent stress test for whether your “common physics” layer truly separates generic transport from process-specific surface state.

The 2025 study’s inferred reaction probabilities should be used to **reproduce** its own profiles, but not counted as independent property validation of those same profiles. A stronger split would use one temperature/H₂:MTS condition for parameter inference and reserve another condition as held-out prediction, preserving the reported gas-phase chemistry model rather than refitting \(\eta\) separately at every condition. (<https://pubs.acs.org/doi/10.1021/acsaenm.5c00519>)

## Validation protocol, assumptions, and blockers

A defensible validation program should explicitly separate four evidentiary levels.

**Numerical verification** asks whether the equations were solved correctly. Use analytic diffusion eigenmodes, Thiele/effectiveness-factor solutions, Gordon’s high-AR scaling, and cross-code comparison with an open simulator such as DReaM-ALD. These are not experimental accuracy claims.

**Property calibration** determines uncertain \(s\), \(q\), \(K\), \(k_{\rm des}\), or reaction constants. Direct QCM/spectroscopy/calorimetry should constrain those first. A conformality profile may be used when direct property data are absent, but it must be labelled “profile-fitted.”

**Held-out experimental validation** predicts a profile or time trace that was not used in calibration. A separate pulse time, temperature, aspect ratio, or chemistry is preferable. The comparison should freeze geometry correction, coordinate alignment, nuisance parameters and preprocessing before revealing the held-out result.

**System validation** tests exposure or purge endpoints—for example target film thickness at the distal feature, residual precursor inventory, moisture endpoint, or sterilization endpoint—with all relevant supply and thermal coupling active.

For the PillarHall/Ylilammi dataset, the published ∼3 nm optical-thickness precision can be used as part of an observational error model for that specific setup. Do **not** generalize 3 nm to another instrument or paper. For a data set reporting repeated profiles, obtain the empirical repeatability and geometry variation; combine them with sensor uncertainty through propagation or Monte Carlo. When no uncertainty is published, label it **not found** and report residuals without declaring a statistically justified pass/fail threshold.

A suitable pre-registration rule is therefore not “RMS < 5%.” Instead, define before validation:

\[
r_i=
\frac{y_i^{\rm sim}-y_i^{\rm obs}}
{\sigma_{i,\rm combined}},
\]

where

\[
\sigma_{i,\rm combined}^2
=
\sigma_{\rm measurement}^2+
\sigma_{\rm geometry}^2+
\sigma_{\rm boundary}^2+
\sigma_{\rm independent\ property}^2
\]

after propagation through the model. Pre-register the test statistic—weighted RMS, likelihood, coverage of prediction intervals, front-location error—and its significance rule. If one of the \(\sigma\)'s is unavailable, do not manufacture it; perform sensitivity bands and call the result “comparison without quantified acceptance tolerance.”

For numerical verification, tolerances should instead be derived from mesh/time-step refinement. Compute a grid-converged reference or use an exact solution, estimate discretization error by Richardson extrapolation or an equivalent convergence study, and set solver tolerance comfortably below the discretization uncertainty. This keeps numerical error separate from experimental precision.

For your common engine, the minimum surface-state record should be

\[
\{
\text{species},
\text{surface composition/termination},
T,
p,
\theta,
s,
q,
k_{\rm des},
\Delta H,
\text{provenance},
\text{uncertainty},
\text{fit/measurement flag}
\}.
\]

The geometry/transport state should store local cross-section, reactive perimeter, hydraulic/Knudsen length, \(Kn\), \(D_m\), \(D_K\), \(D_{\rm eff}\), and the model-selection provenance. That separation is important for state save/restore because \(\theta(\mathbf x)\), gas inventory, and temperature are true continuation states, whereas a fitted sticking coefficient is a model parameter.

The principal blockers found are:

- Independent, absolute sticking probabilities with formal uncertainty are **not found for many common ALD precursor/surface states**; most numbers are profile-derived.
- Transfer of a sticking coefficient between different surface terminations or coverages is not justified by current evidence; the SiC-CVI result demonstrates variations of several orders of magnitude with surface chemistry alone. (<https://pubs.acs.org/doi/10.1021/acsaenm.5c00519>)
- A universal purge-time coefficient is **not found**; purge must be tied to a stated residual endpoint and boundary history.
- A broad open raw-data library of HAR profiles across multiple chemistries, temperatures and pulse conditions is **not found**; the PillarHall Zenodo material is an unusually useful exception.
- Independent experimental validation of arbitrary 3-D ALD topology remains much weaker than numerical feature-scale capability.
- A fully specified open sterilization-lumen data set containing transient distal concentration, temperature, gas composition, geometry and uncertainty was **not found**.
- Surface reaction heat is well measured for some ALD chemistries, but simultaneous HAR-profile-plus-local-temperature data suitable for validating coupled reaction–thermal penetration were **not found**.

## Recommended validation set

| Recommendation for your case | Supporting source |
|---|---|
| Use Gordon’s \(a^2\) exposure law as an analytic screening and regression test, not as the final arbitrary-geometry solver | Gordon, Hausmann, Kim & Shepard (2003), *Chem. Vapor Deposition* 9, 73–78, `https://doi.org/10.1002/cvde.200390005` |
| Make transient diffusion + explicit surface occupancy the default 1-D blind-channel model; use Bosanquet \(D_{\rm eff}\) through the molecular/Knudsen transition | Ylilammi, Ylivaara & Puurunen (2018), *J. Appl. Phys.* 123, 205301, `https://doi.org/10.1063/1.5028178` |
| Validate Knudsen/high-AR scaling independently with 65 nm × 50 μm anodic-alumina pores | Elam, Routkevitch, Mardilovich & George (2003), *Chem. Mater.* 15, 3507–3517, `https://doi.org/10.1021/cm0303080` (<https://pubs.acs.org/doi/abs/10.1021/cm0303080>; <https://www.mindat.org/reference.php?id=4298488>) |
| Use PillarHall TMA/H₂O profiles as the main semiconductor held-out experimental benchmark; preserve one profile/condition strictly for validation | Yim et al. (2020), *PCCP* 22, 23107–23120, `https://doi.org/10.1039/D0CP03358H`; raw record `https://doi.org/10.5281/zenodo.3974438` |
| Treat published HAR-derived sticking coefficients as calibration parameters unless independently measured | Arts et al. (2019), *JVST A* 37, 030908, `https://doi.org/10.1116/1.5093620`; Vandalon et al. (2019), *Langmuir*, `https://doi.org/10.1021/acs.langmuir.9b01600` (<https://pubs.acs.org/doi/10.1021/acs.langmuir.9b01600>; <https://pmc.ncbi.nlm.nih.gov/articles/PMC6694409/>) |
| Constrain adsorption capacity/dose response with direct QCM before fitting conformality | Elam et al. (2009), *J. Phys. Chem. C*, `https://doi.org/10.1021/jp9049268` (<https://pubmed.ncbi.nlm.nih.gov/19757806/>; <https://pubs.acs.org/doi/10.1021/jp9049268>) |
| Add a pore-network model for branched/varying-section CAD and a ballistic/Boltzmann option for free-molecular arbitrary topology | Gobbert, Prasad & Cale (2002), *Thin Solid Films* 410, 129–141, `https://doi.org/10.1016/S0040-6090(02)00236-5` |
| Couple reactor supply whenever surface demand is non-negligible relative to chamber inventory; use measured \(p_A(t)\) when available | finite-inventory/static-ALD literature; constant-pressure Gordon/Ylilammi assumptions should then be replaced by a chamber mass balance |
| Couple reaction heat only after an adiabatic-rise / thermal-timescale screening; use measured heats, not guessed reaction enthalpies | Lownsbury et al. (2017), *Chem. Mater.* 29, 8566–8577, `https://doi.org/10.1021/acs.chemmater.7b01491`; Bielinski et al. (2022), *JACS* 144, 15203–15210, `https://doi.org/10.1021/jacs.2c05460` (<https://pubs.acs.org/doi/10.1021/acs.chemmater.7b01491>; <https://pubmed.ncbi.nlm.nih.gov/35943821/>) |
| Add SiC CVI ultradeep-channel profiles as a non-self-limiting, high-temperature cross-domain validation | Shima et al. (2025), *ACS Appl. Eng. Mater.* 3, 3065–3082, `https://doi.org/10.1021/acsaenm.5c00519` (<https://pubs.acs.org/doi/10.1021/acsaenm.5c00519>) |
| Add catalyst Thiele/effectiveness-factor cases for analytic verification independent of semiconductor ALD | Pan & Zhu (1998), *Chem. Eng. Sci.* 53, 933–946, `https://doi.org/10.1016/S0009-2509(97)00385-0` |
| Add transient gypsum buffering as an independent diffusion + reversible-storage validation with reported experimental uncertainty | *Int. J. Heat Mass Transfer* 53 (2010) 3638–3654, `https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039` (<https://www.sciencedirect.com/science/article/pii/S0017931010001808>) |
| Use EO polymer/lumen cases mainly for long purge-tail and distal-endpoint validation, not for calibrating ALD transport properties | Gibson, Matthews & Samuel (1989), *Biomaterials* 10, 343–348, `https://doi.org/10.1016/0142-9612(89)90076-8`; Mendes, Brandão & Silva (2013), *J. AOAC Int.* 96, 33–36, `https://doi.org/10.5740/jaoacint.11-506` |

## Sources

- Conformal Coating on Ultrahigh-Aspect-Ratio Nanopores of Anodic Alumina by Atomic Layer Deposition — <https://pubs.acs.org/doi/abs/10.1021/cm0303080>
- Publications by Carey J. Simonson | IIT Delhi — <https://library.iitd.ac.in/research/authors/A5078263527/publications/>
- Quartz crystal microbalance studies of Al2O3 atomic layer deposition using trimethylaluminum and water at 125 degrees C — <https://pubmed.ncbi.nlm.nih.gov/19757806/>
- Numerical and experimental data set for benchmarking hygroscopic buffering models — <https://www.sciencedirect.com/science/article/pii/S0017931010001808>
