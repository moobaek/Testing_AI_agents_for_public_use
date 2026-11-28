---
id: P02-webgpt
question_id: P02
domain: common-engine
source: webgpt
title: 배관망 — 가까이 붙은 엘보의 상호작용 · 임의 3차원 배관 · 변하는 유체 물성
origin: 공통 엔진 남은 작업 — 미지의 3차원 배관망 · 근접 엘보 상호작용 · 가변 유체 물성
---
# P02 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c6d-b2f0-83ee-a4a9-27cba900891f](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c6d-b2f0-83ee-a4a9-27cba900891f)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Requirements for an Arbitrary 3-D Pipe Network in a One-Dimensional Factory-Physics Engine

## Executive conclusion and evidence status

The present abstraction—fixed total flow, with each fitting assigned an independent loss coefficient—is not sufficient for an arbitrary three-dimensional branched network. A defensible system-level model needs two distinct layers. The **geometry/topology layer** must reduce CAD/STEP geometry to a directed-but-reversible hydraulic graph while retaining diameter, length, elevation, roughness, bend radius and angle, fitting order, spacing, tee area ratios, and the relative planes of successive elbows. The **hydraulic closure layer** must then solve all branch flows and node pressures simultaneously, because fitting coefficients, Reynolds numbers, fluid properties, and even the appropriate tee flow regime depend on the unknown solution itself. Hardy Cross's original network formulation already identified continuity at every junction and consistent head loss around paths as the governing network constraints; EPA's modern EPANET implementation solves the analogous nonlinear problem with the Global Gradient Algorithm rather than prescribing individual branch flows. [1, 2]

For your engine, the minimum credible architecture is therefore

\[
\sum_{e\in n}\dot m_e=0
\]

at every internal node, together with one constitutive pressure relation for every edge or multiport component,

\[
p_i-p_j-\rho g(z_j-z_i)
 = \Delta p_e(\dot m,T,W,\mathrm{Re},\epsilon/D,\text{geometry},\text{neighboring fittings}),
\]

and corresponding energy/species equations for temperature and humidity. The network solver, not the CAD layer, determines the branch flows. For a passive straight pipe or isolated two-port fitting, a useful convention is

\[
\Delta p_{t}=K\,\frac{\rho V_{\rm ref}^{2}}{2},
\qquad
K=\frac{\Delta p_t}{\rho V_{\rm ref}^2/2},
\]

where \(\Delta p_t\) is **total-pressure loss**. NIST Technical Note 2206 uses this definition for fitting loss coefficient \(K_L\). [3]

That convention needs to be explicit in the model schema. A static-pressure difference is not interchangeable with total-pressure loss when areas or velocity profiles differ. Likewise, a coefficient referenced to branch velocity cannot be inserted into an equation based on run velocity without conversion:

\[
K_2=K_1\left(\frac{V_{\rm ref,1}}{V_{\rm ref,2}}\right)^2
\]

for the same \(\rho\) and physical \(\Delta p_t\). Tee databases are especially sensitive to this choice. Crane-derived tee functions, for example, reference dividing-flow coefficients to the **combined inlet** velocity head and combining-flow coefficients to the **combined outlet** velocity head. [4, 5, 6, 7]

The friction-factor convention must also be tagged. The Darcy–Weisbach form is

\[
\Delta p_f=f_D\frac{L}{D}\frac{\rho V^2}{2},
\]

and \(f_D=4f_F\), where \(f_F\) is the Fanning factor. The Miller implementation discussed below explicitly identifies its \(f\) as the **Darcy friction factor**. [8] Mixing these conventions gives a factor-of-four error before any fitting uncertainty is considered.

The strongest established evidence in this review is: global network conservation is required; fitting interactions can be substantial; tee coefficients depend strongly on flow split and can be negative on an individual branch; and bend-generated secondary flow can persist for tens of diameters. What is **not established** is a universal spacing threshold, a universal “constant-property” tolerance, or a universal scalar criterion saying when CFD is mandatory. Those must be geometry- and accuracy-dependent engineering decisions. [9, 3]

A source-access limitation matters. Idelchik, Miller, Rennels & Hudson, Crane TP-410, and the ASHRAE Duct Fitting Database contain proprietary material. Exact tables not visible in authoritative public sources are identified below as **not found** rather than reconstructed.

## Geometry, coefficient conventions, and closely spaced fittings

### What the CAD-to-network reduction must preserve

A pipe centerline alone is not enough. Each bend should retain at least \((D,R_c,\theta,\epsilon)\); each neighboring pair should retain a signed or unambiguous spacer length \(L_s\), the plane normal of each elbow, and the relative rotation between bend planes. Each tee/wye needs all port diameters or areas, branch angle, port identities, and a flow-pattern-independent local coordinate system so that “branch,” “upstream run,” and “downstream run” can be reassigned when flow reverses. This is required because experimental fitting losses depend on geometry, flow direction, and flow ratio; NIST specifically notes that branching fittings must be characterized over different flow directions and flow ratios. [3]

For sequential bends, do not collapse “3-D” into merely “total turning angle.” ASHRAE Fundamentals explains that elbow-generated secondary motion forms a double-helical vortex system; a following elbow may reinforce or partially cancel that motion depending on its orientation and spacing. ASHRAE notes that the combined loss of adjacent bends may be either above or below the isolated-bend result in the general case. [9]

### Rahmeyer close-coupled elbow data

W.J. Rahmeyer, “Pressure Loss Coefficients for Close-Coupled Pipe Ells,” *ASHRAE Transactions*, Vol. 108, Part 1, 2002, tested short-radius \(R/D\simeq1\) 51 mm threaded malleable-iron and 102 mm forged-steel weld elbows in four arrangements: two-elbow U, two-elbow Z, two-elbow torsional/out-of-plane, and a three-elbow swing arrangement. [10] ASHRAE's 2021 *Fundamentals*, Chapter 22 “Pipe Design,” reports that in those tests the interaction reduced loss and that the effect differed between the 50 mm and 100 mm fittings; therefore simple addition was conservative **for that tested family**, not as a universal law. [11]

CIBSE *Guide C: Reference Data* (2007), Table 4.22, reproduces Rahmeyer's correction factor

\[
C_{cp}=
\frac{K_{\rm coupled}}
     {\sum K_{\rm isolated}},
\qquad
K_{\rm coupled}=C_{cp}\sum K_{\rm isolated}.
\]

Selected values are shown below; the complete proprietary/reproduced table should be licensed rather than copied into a production database. [12]

| Rahmeyer configuration | Diameter | \(L/D=0\) | \(L/D=5\) | \(L/D=10\) | \(L/D=20\) |
|---|---:|---:|---:|---:|---:|
| two elbows, in plane | 51 mm | 0.90 | 0.88 | 1.00 | 1.01 |
| two elbows, out of plane | 51 mm | 0.87 | 0.88 | 0.97 | 1.00 |
| two elbows, in-plane U | 51 mm | 0.60 | 0.83 | 1.00 | 1.00 |
| two elbows, in plane | 102 mm | 0.95 | 0.94 | 0.98 | 1.00 |
| two elbows, out of plane | 102 mm | 0.73 | 0.90 | 0.97 | 0.99 |
| two elbows, in-plane U | 102 mm | 0.82 | 0.93 | 0.97 | 0.99 |

These figures make the error denominator important. If an implementation ignores interaction and predicts

\[
K_{\rm ind}=\sum K_{\rm isolated},
\]

then the discrepancy relative to the independent-sum prediction is

\[
E_{\rm sum}=\frac{K_{\rm ind}-K_{\rm coupled}}{K_{\rm ind}}
           =1-C_{cp},
\]

whereas the overprediction relative to the interacting value is

\[
E_{\rm actual}=
\frac{K_{\rm ind}-K_{\rm coupled}}{K_{\rm coupled}}
=\frac{1}{C_{cp}}-1.
\]

Thus \(C_{cp}=0.60\) means a 40% reduction relative to the isolated sum, but the isolated-sum model is **66.7% high relative to the actual coupled value**. \(C_{cp}=0.73\) corresponds to 27% and 37.0%, respectively. Those are arithmetic consequences of Rahmeyer's tabulated factors, not additional experiments. [12]

The evidence should not be overgeneralized. ASHRAE's broader fluid-flow chapter says adjacent bends can either increase or decrease combined loss because secondary-flow structures may reinforce or cancel; Rahmeyer's particular short-radius test configurations gave reductions. The former is the more general physical statement; the latter is a bounded empirical dataset. [9, 11]

For Rahmeyer's table, values are available from \(L/D=0\) through 20 in the CIBSE reproduction. The original accessible abstract identifies the geometries but does not expose a Reynolds-number validity interval. The exact Reynolds-number bounds are therefore **not found** in the authoritative material accessible here. The exact geometric datum used for “separation”—for example tangent-to-tangent versus another centerline datum—is also **not found in accessible text**. The engine should therefore store the dataset's own spacing definition explicitly and must not silently equate it to an arbitrary CAD nearest-face distance. [12, 10]

### Miller and Idelchik

D.S. Miller, *Internal Flow Systems*, 2nd ed. (BHRA, 1990), treats interaction with a bend-to-bend correction \(C_{b-b}\). NIST identifies Miller 1990 as a major handbook containing bend, expansion, contraction and tee tables plus corrections for Reynolds number and roughness. [3] A public HydrauCalc implementation that cites Miller's eq. 10.1 and fig. 10.4 defines \(L_s\) as the straight length between bends, \(K_{b-b}\) as the pressure-loss coefficient of the two bends, and \(K\) on the mean bend velocity. Its published validity restrictions are \(Re\ge10^4\), stabilized upstream flow, \(0.5\le r/d\le10\), and bend angles \(10^\circ\)–\(180^\circ\); however, the interaction factor itself is stated to be applicable only for bend angles \(70^\circ\)–\(90^\circ\), with extrapolative treatment outside that angular range. For \(r/d>3\), its implementation uses the \(r/d=3\) interaction factor. [8]

The numerical Miller fig. 10.4 correction map itself was **not found in an openly accessible primary source**. Secondary reproductions exist, but I would not encode them as production truth without checking the licensed book, because the plane-angle and spacing conventions are easy to misread.

I.E. Idelchik, *Handbook of Hydraulic Resistance*, 3rd ed., provides a somewhat different range. A public implementation explicitly referencing the 3rd edition gives, for an S-shaped in-plane double bend, stabilized upstream flow, at least \(10D\) downstream straight length, \(R/D\ge1\), bend angle \(0^\circ\)–\(180^\circ\), \(Re\ge3\times10^3\) for \(R/D<3\), and \(Re\ge400\) for \(R/D\ge3\); the implementation clamps interaction-angle corrections below \(15^\circ\) and above \(120^\circ\). [13] For its U-shaped in-plane configuration, the same \(R/D\) and Reynolds bounds are reported, with the interaction correction clamped to the \(60^\circ\) value below \(60^\circ\) and to the \(90^\circ\) value above \(90^\circ\). [14]

Those HydrauCalc pages are **secondary implementations**, not the Idelchik primary tables. Exact numerical 3rd-edition interaction diagrams for all in-plane and out-of-plane cases were **not found in a freely accessible primary source**. Production use should therefore require a licensed extraction or a separately validated correlation.

### Crane and ASHRAE database accessibility

The current official Crane TP-410 site identifies the current publication as *Flow of Fluids Through Valves, Pipes, Pumps and Fittings*, TP-410; detailed tables are commercial material. [15] NIST's 2022 review identifies Crane 2013 as one of the principal fitting-loss handbooks and notes that source provenance and geometry matter when applying handbook \(K\) values. [3] A public authoritative close-coupled two-elbow correction table from the current Crane edition was **not found**. Do not invent one.

ASHRAE's Duct Fitting Database is likewise subscription-based. ASHRAE states that it contains loss-coefficient tables for more than 200 round, rectangular and flat-oval fittings and that Standard 120 establishes the associated laboratory test methodology. [16] The full current tables, including any fitting-specific interaction limits, were **not accessible publicly in this research**. They should be treated as a licensed coefficient source, not reverse-engineered from screenshots or secondary websites.

## Bends, tees, manifolds, and flow-dependent closure

### Isolated bends: angle and curvature ratio

An isolated-bend model should not use one universal “90-degree elbow \(K\)” and scale it linearly with angle. ASHRAE Fundamentals, Chapter 3, citing Ito, reports that smooth-elbow \(K\) decreases slowly with increasing Reynolds number, reaches a minimum near curvature ratio \(R/D=2.5\), and is nonlinear in bend angle because of secondary flow. At that optimum curvature, a 45° turn has about 63% of the loss of a 90° turn, while a 180° bend is about 120% of the 90° loss. [9] H. Ito's underlying experimental work is “Pressure Losses in Smooth Pipe Bends,” *Journal of Basic Engineering*, 82(1), 1960, pp. 131–140, DOI 10.1115/1.3662501. [17]

Rennels and Hudson's *Pipe Flow: A Practical and Comprehensive Guide* (Wiley, 2012) devotes Chapter 15, pp. 163–175, to bends and Chapter 16, pp. 177–200, to tees. [18] A commonly implemented Rennels–Hudson bend correlation is

\[
K_b =
f_D\,\theta \frac{R}{D}
+
(0.10+2.4f_D)\sin\frac{\theta}{2}
+
\frac{6.6 f_D\left[\sqrt{\sin(\theta/2)}+\sin(\theta/2)\right]}
{(R/D)^{\,4\theta/\pi}},
\]

with \(\theta\) in radians. This equation is available in open implementations tracing it to Rennels & Hudson, but the licensed primary chapter was not exposed in full during this research; accordingly, the equation should be verified against the book before becoming a frozen production correlation. The Wiley metadata establishes the primary chapter location. [18]

A robust component API should consequently take at least

\[
K_b=K_b\!\left(
Re,\;\frac{\epsilon}{D},\;\frac{R}{D},\;\theta,
\;\frac{L_{\rm up}}D,\;\frac{L_{\rm down}}D
\right)
\]

rather than \(K_b=K(90^\circ)\). If a chosen empirical source does not model one of those dependencies, the omission should be metadata, not silently assumed validity.

### Dividing and combining tees

Tees are inherently multiport. A single scalar \(K\) attached to a CAD tee is incorrect because the coefficient depends on whether flow divides or combines and on the flow ratio. NIST's review states that branch losses must be measured for different directions and distributions and notes that Miller contains negative tee coefficients for some distributions. [3]

An open Modelica TRANSFORM implementation of Crane TP-410's dividing-flow branch equation uses

\[
K_{b,\rm div}
=
G\left[
1+
H\left(\frac{Q_r}{\beta^2}\right)^2
-
J\left(\frac{Q_r}{\beta^2}\right)\cos\theta
\right],
\]

where

\[
Q_r=\frac{Q_{\rm branch}}{Q_{\rm combined}},
\qquad
\beta=\frac{D_{\rm branch}}{D_{\rm run}},
\]

and the coefficient is referenced to the combined upstream run velocity head. [4] The corresponding dividing-flow run coefficient is implemented as

\[
K_{r,\rm div}=M Q_r^2,
\]

with \(M\) piecewise in diameter and flow ratios; this coefficient can be slightly negative. [5]

For combining flow, the same Crane-derived implementation references coefficients to the **combined outlet** velocity head. For wyes below about \(75^\circ\), the run equation is

\[
K_{r,\rm comb}
=
1-(1-Q_r)^2-\frac{F}{\beta^2}Q_r^2,
\]

with \(F=1.74,\;1.41,\;1.0\) at 30°, 45°, and 60°, respectively, with interpolation between those values; the implementation uses

\[
K_{r,\rm comb}=1.55Q_r-Q_r^2
\]

for approximately 90° tees. [6] Its combining branch coefficient can also become negative. [7]

These formulas are useful implementation evidence, but they are a public Modelica transcription of **Crane TP-410 2009**, not a substitute for checking the licensed current TP-410 dataset. The piecewise \(G,H,J,M\) tables and their exact geometric validity should therefore come from the licensed edition; complete current values were **not found publicly**. [4, 5]

Negative branch \(K\) is not automatically nonphysical. It can represent total-pressure redistribution or pressure recovery along one path of a multiport junction while the junction as a whole remains dissipative. Miller explicitly recognized negative coefficients in tees, and Crane-derived formulas reproduce such regimes. [3, 5, 7] The correct validation is therefore not “every branch \(K\ge0\)” but “the complete junction does not create net mechanical energy in a passive component,” using consistent reference velocities and total-pressure definitions.

### Manifolds and arbitrary branches

A manifold cannot be solved by splitting flow according to area and then applying fixed losses. Every branch flow changes the header flow downstream; that changes Reynolds number, friction loss, tee flow ratio, and local \(K\), which feeds back into the split. The result is a coupled nonlinear problem. Hardy Cross's 1936 method iteratively balances head losses around loops while satisfying continuity; the original paper explicitly identifies continuity and equal path head loss as the network constraints. [1]

For software, a nodal Newton method such as Todini and Pilati's Global Gradient Algorithm is generally a better baseline than literal Hardy Cross loop balancing. EPA EPANET 2.2 states that its GGA linearizes conservation equations in a Newton–Raphson iteration, solves an \(N\times N\) sparse system for nodal heads, then updates each link flow. [2] That architecture maps well to an engine in which pressure nodes are unknowns and components supply differentiable residuals and Jacobians.

## Numerical treatment, Modelica composition, and reversing flow

Modelica's `stream` connectors are directly relevant to a common engine because mass, energy, humidity ratio/species, and hydraulic equations must remain meaningful when flow reverses. The Modelica Language Specification defines positive `m_flow` as flow into a component and uses `inStream()` to obtain the upstream transported property without explicitly introducing Boolean flow-direction states. [19] The language designers explicitly note that naïve across/through formulations produce Boolean unknowns and singularities near zero flow and “cannot be solved reliably in general”; stream semantics were introduced to avoid that formulation. [19]

Zero flow still requires regularization. The specification requires `inStream` values to remain unique and continuously dependent on flow variables and describes special handling when connection-set flows approach small values. [19] Therefore, pressure-loss components should not be written as brittle sign-switching expressions such as separate equations selected by `if m_flow > 0`. A differentiable odd pressure-flow relation is preferable, for example a regularized approximation to

\[
\Delta p \propto \dot m |\dot m|,
\]

with a small transition region chosen from nominal component flow and solver scale rather than an arbitrary global SI constant.

There is a second low-flow numerical problem in pressure-based hydraulic solvers. If a turbulent law is represented as

\[
h_L=r\,Q|Q|,
\]

its derivative tends to zero as \(Q\to0\); Newton formulations that require inverse link gradients can therefore become poorly conditioned. EPA's GGA is a sparse Newton method and consequently relies on carefully formulated link derivatives and convergence logic. [2] For your solver, this argues for explicit laminar/transitional closure and smooth regularization rather than extrapolating a pure turbulent \(Q|Q|\) law to zero.

Tee equations create an additional discontinuity risk: the semantic roles “dividing” and “combining” change when one port reverses. The multiport component should therefore determine its active flow regime from the current iterate, but use either smooth blending, continuation, or hysteresis around the regime boundary so the Newton iteration does not alternate indefinitely between two coefficient maps. This is an implementation recommendation rather than a published universal algorithm; its acceptance should be tested by flow-reversal continuation cases.

For FMI composition, the hydraulic state restoration should include enough state to reproduce not just temperatures and moistures but also any dynamic pipe states, filter/pump states, valve states, and solver-relevant discrete regime states. A steady algebraic branch-flow solution itself need not be serialized as an independent physical state if it can be uniquely reconstructed from restored thermodynamic/component states; retaining it as a warm-start guess is nevertheless numerically useful. This is an architectural recommendation, not a handbook requirement.

The minimum network-level verification residuals should be dimensionless and reported independently: maximum node mass imbalance, maximum normalized edge constitutive residual, maximum loop/head inconsistency, energy/species imbalance, and junction passivity. A proposed numerical gate—not a literature standard—is to require nonlinear residuals at least one to two orders of magnitude tighter than the smallest physical accuracy target so solver error cannot dominate model error.

## Moist-air properties and coupled pressure, heat, and mass transfer

The current fixed-property approximation becomes progressively less defensible once temperature and inlet humidity vary appreciably. ASHRAE *Fundamentals* 2025, Chapter 1 “Psychrometrics,” explicitly treats density, viscosity, thermal conductivity, water/air diffusion coefficient, kinematic viscosity, and Prandtl number as temperature- and moisture-dependent transport properties. Its Table 4 gives \(D_{wa}\), and Table 5 gives density, dynamic/kinematic viscosity, conductivity and Prandtl number for dry and saturated moist air at 101.325 kPa over a broad temperature range. [20]

For ideal-gas psychrometric calculations, the humidity ratio is conventionally

\[
W=0.621945\frac{p_w}{p-p_w},
\]

with \(W\) in kg water/kg dry air. The corresponding mixture specific volume per kg dry air may be expressed as

\[
v_{da}\simeq
\frac{R_{da}T}{p}\left(1+1.6079W\right),
\]

and the density of the humid-air mixture is then

\[
\rho_{\rm moist}=\frac{1+W}{v_{da}}.
\]

For higher pressures or wider thermodynamic envelopes, an EOS-based humid-air formulation should replace the ideal mixture approximation; IAPWS provides a thermodynamic formulation for humid air over stated pressure, temperature, and humidity ranges. [20]

Property variation enters hydraulic loss differently depending on the controlled flow variable. For

\[
\Delta p=
K\,\frac{\rho V^2}{2},
\]

at fixed volumetric flow \(Q=AV\),

\[
\Delta p\propto \rho K,
\]

whereas at fixed mass flow,

\[
V=\frac{\dot m}{\rho A}
\]

and therefore

\[
\Delta p
=
K\,\frac{\dot m^2}{2\rho A^2}.
\]

Thus, all else equal, lowering density lowers pressure loss at fixed volumetric flow but **raises** it at fixed mass flow. This distinction is directly relevant to your present “fixed total flow” model: the engine must know whether that is mass flow or volume flow before comparing variable-property and constant-property results. The base loss definition is the NIST \(K\) formulation. [3]

Reynolds number is

\[
Re=\frac{\rho VD}{\mu}.
\]

At fixed mass flow in a fixed area,

\[
Re=\frac{\dot mD}{A\mu},
\]

so density cancels but viscosity does not. Consequently, even where density change has a simple direct effect on dynamic pressure, temperature/humidity-induced changes in \(\mu\) can move the friction factor or bend correction through Reynolds dependence. ASHRAE explicitly documents the variation of both density and viscosity with moist-air state. [20]

Heat- and mass-transfer closures also inherit this state dependence. In the usual dimensionless notation,

\[
h=\frac{Nu\,k}{D},
\qquad
k_m=\frac{Sh\,D_{wa}}{D},
\]

with \(Nu=f(Re,Pr,\ldots)\) and \(Sh=f(Re,Sc,\ldots)\). ASHRAE gives \(k\), \(Pr\), viscosity and \(D_{wa}\) as state-dependent properties; for example its water/air diffusivity table rises from 22.2 mm²/s at 0°C to 29.5 mm²/s at 50°C at 101.325 kPa, a change large enough that a single room-temperature diffusivity should not be assumed across a heated drying loop without a sensitivity check. [20]

There is no authoritative universal rule found saying, for example, “constant moist-air properties are valid below X kelvin temperature difference” or “below Y% relative-humidity variation.” **Not found.** The appropriate criterion is output sensitivity over the actual envelope.

For your engine I recommend a **provisional engineering acceptance test**, clearly marked as project policy rather than literature: compute representative worst-case sections once with state-dependent \(\rho,\mu,k,c_p,D_{wa}\) and once with a chosen reference state. Permit constant properties only if every decision-relevant output—network \(\Delta p\), branch flow, heat-transfer coefficient, mass-transfer coefficient, target temperature, and residual moisture—changes by less than a provisional tolerance tied to the eventual measurement uncertainty budget. Until an accepted experimental uncertainty budget exists, a 2% sensitivity gate for hydraulic/transfer coefficients is a reasonable *software-development screening value*, but it is not evidence-backed and should not be represented as a physical validity limit.

## When a one-dimensional network ceases to be enough

A 1-D network remains appropriate when the required outputs are integral quantities—branch flow, total pressure loss, bulk temperature, bulk humidity—and every component operates inside the validated envelope of its lumped closure. It is not sufficient merely because the pipe is geometrically slender. The decisive question is whether unresolved three-dimensional structure materially affects the requested outputs.

ASHRAE reports that a bend creates double-helical secondary motion; after a bend, secondary flow can require up to about \(100D\) to die out, while the pressure gradient may require roughly \(50D\) to settle. [9] It also notes that fittings placed before complete recovery violate the assumption behind simply adding isolated \(K\) values. [9] Those observations provide physical support for an interaction-aware 1-D model, but they do **not** imply that every layout shorter than 50D needs CFD. Rahmeyer's experiments show that at least some short-spacing effects can be represented economically by a corrected lumped coefficient. [12, 11]

CFD becomes warranted when the quantity of interest depends on information that a scalar pressure-loss map cannot retain: local swirl angle; circumferential velocity distribution; recirculation-zone size; local wall heat or mass transfer; hot spots; deposition/erosion; reaction distribution; nonuniform mixing at a tee; or the inlet profile seen by a downstream component. It is also warranted when geometry lies materially outside the validated \(Re\), \(R/D\), angle, area-ratio, spacing, roughness, or flow-ratio domain of available correlations. This is an engineering inference from the documented persistence and geometry sensitivity of secondary flow, not a universal handbook threshold. [9, 3]

An evidence-backed numerical spacing criterion that says “CFD if \(L/D<X\)” for all elbow systems was **not found**. Rahmeyer gives empirical corrections through \(20D\) for specific \(R/D=1\), 51 and 102 mm fittings; ASHRAE's more general discussion shows that bend disturbance may persist much farther. Therefore \(20D\) should not become a universal CFD cutoff. [12, 9]

The most practical hybrid is to retain the global 1-D solver and replace weak analytic components with multidimensional response maps:

\[
K_{\rm cluster}
=
K\!\left(
Re,\epsilon/D,R/D,\theta_1,\theta_2,
L_s/D,\phi_{\rm planes},Q_r,\beta,\ldots
\right).
\]

Those maps can come from experiments, validated CFD, or both. The network still solves mass and energy conservation globally; CFD is used offline to close a local component or fitting cluster. This keeps optimization and setpoint search inexpensive while capturing interactions that isolated fitting coefficients miss. ASHRAE-sponsored work and the broader literature use CFD specifically to examine close-coupled fitting behavior, while NIST emphasizes the need to respect the original test geometry and applicability of empirical fitting data. [3]

For genuinely field-sensitive components, a reduced-order model can be embedded instead of a scalar \(K\) map. Clarence W. Rowley and Scott T.M. Dawson, “Model Reduction for Flow Analysis and Control,” *Annual Review of Fluid Mechanics* 49 (2017), 387–417, reviews POD/Galerkin, balanced truncation, DMD and Koopman approaches for extracting lower-dimensional dynamics from high-fidelity flow data. [21] A directly relevant pipe example is the 2020 *Computers & Fluids* work on hybrid POD-based reduced-order modeling of turbulent non-isothermal mixing in a 3-D T-junction, derived from a \(k\)-\(\omega\) SST full-order model. [22] Such a ROM makes sense when local mixing or temperature fields affect the factory process but full CFD at every setpoint-search iteration is impractical.

For your engine, the escalation sequence should therefore be: validated single-fitting closure → validated interacting-fitting cluster map → CFD-derived surrogate/loss map → dynamic ROM when field memory matters → full CFD for unresolved design points. That is an engineering architecture recommendation, not a standardized hierarchy.

The following validity checks are the ones I would implement before accepting an arbitrary network solution. Every component should record its coefficient source/version and whether the evaluated point lies inside its source envelope; paired bends should check \(L_s/D\), orientation class, \(R/D\), angle and Reynolds number; tees should check flow direction, \(Q_r\), area ratio, angle and velocity-reference convention; the network should verify mass, energy/species and pressure residuals; reversing-flow tests should traverse zero without solver discontinuity; a passive tee must pass a whole-junction mechanical-energy check even if one path has negative \(K\); and any component outside its empirical envelope should raise a model-validity flag rather than extrapolate silently. Those checks follow directly from the documented dependence of fitting data on geometry, flow split, Reynolds number and neighboring disturbances. [3, 8, 13]

The main research blockers are also material design inputs. Exact primary numerical interaction tables from Miller 2nd ed. were **not found publicly**; exact primary Idelchik 3rd-edition multi-bend diagrams were **not found publicly**; a current Crane TP-410 close-elbow interaction table was **not found publicly**; current ASHRAE Duct Fitting Database raw tables are subscription-only; exact Rahmeyer spacing datum and accessible Reynolds bounds were **not found**. These gaps should be filled by licensed references or by your own validation campaign, not by undocumented interpolation from secondary web tables. [16, 15, 10]

| Recommendation for the common engine | Supporting source |
|---|---|
| Replace fixed branch flows with a global nonlinear pressure/flow solve enforcing node continuity and component energy equations. | Hardy Cross (1936), University of Illinois Bulletin 286; EPA EPANET 2.2 GGA. [1, 2] |
| Preserve 3-D bend planes, spacing, \(R/D\), angle and fitting sequence in the CAD-derived graph; cluster close fittings rather than summing isolated \(K\). | ASHRAE *Fundamentals* Ch. 3 and Ch. 22; Rahmeyer (2002). [9, 11, 10] |
| Implement source-specific close-bend correction maps with explicit validity metadata; do not generalize Rahmeyer's reductions to all elbow arrangements. | Rahmeyer/CIBSE Table 4.22; Miller and Idelchik applicability ranges. [12, 8, 13] |
| Use bend \(K(Re,R/D,\theta,\epsilon/D)\), not linear angle scaling. | Ito; ASHRAE *Fundamentals* Ch. 3; Rennels & Hudson Ch. 15. [9, 18] |
| Treat tees as reversible three-port components with flow-ratio- and area-ratio-dependent coefficients; permit negative path \(K\) but enforce whole-junction passivity. | NIST TN 2206; Crane-derived TRANSFORM tee functions. [3, 4, 5, 6, 7] |
| Use Modelica `stream` semantics for transported enthalpy/species and smooth pressure-flow regularization around zero/reversal. | Modelica Language Specification, Stream Connectors. [19] |
| Evaluate moist-air \(\rho,\mu,k,c_p,D_{wa}\) from local \(T,p,W\); allow constant properties only after a documented output-sensitivity test. | ASHRAE *Fundamentals* 2025 Ch. 1. [20] |
| Keep the global model 1-D where bulk quantities are sufficient; use CFD-derived cluster maps or ROMs when swirl, separation, mixing, or local transfer fields control the process. | ASHRAE *Fundamentals* Ch. 3; Rowley & Dawson (2017); 3-D T-junction ROM work. [9, 21, 22] |

## Sources

1. Analysis of flow in networks of conduits or conductors / — <https://www.ideals.illinois.edu/items/4876/bitstreams/19082/data.pdf>
2. 12. Analysis Algorithms — EPANET 2.2 documentation — <https://usepa.github.io/EPANET2.2/12_analysis_algorithms.html>
3. State-of-the-art Review on Measurement of Pressure Losses of Fluid Flow through Pipe Fittings — <https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2206.pdf>
4. TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_branchDiverging_Crane — <https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_branchDiverging_Crane.html>
5. TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_runDiverging_Crane — <https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_runDiverging_Crane.html>
6. TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_runConverging_Crane — <https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_runConverging_Crane.html>
7. TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_branchConverging_Crane — <https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_branchConverging_Crane.html>
8. MILLER — U-shaped Bends (with flow in one plane), Circular Cross-Section — <https://www.hydraucalc.com/HydrauCalc_Help/topics/Sources%20doc/Composants/Coude/Coudes%20en%20U%20(1%20plan)%20-%20Section%20circulaire/MILLER%20-%20EN.htm>
9. ASHRAE Handbook — CHAPTER 3 FLUID FLOW — <https://handbook.ashrae.org/handbooks/F21/IP/F21_Ch03/F21_Ch03_ip.aspx>
10. Pressure loss coefficients for close-coupled pipe ells. — <https://iifiir.org/en/fridoc/pressure-loss-coefficients-for-close-coupled-pipe-ells-20111>
11. ASHRAE Handbook — CHAPTER 22 PIPE DESIGN — <https://handbook.ashrae.org/Handbooks/F21/SI/F21_Ch22/F21_Ch22_si.aspx>
12. CIBSE Guide C: Reference Data (2007), Table 4.22 (prelims v1) — <https://s3.amazonaws.com/fonteva-customer-media/00D8E0000008w4FUAQ/Guide%20C%202007%20b.pdf>
13. IDELCHIK — S-shaped Bends (with flow in one plane), Circular Cross-Section — <https://www.hydraucalc.com/HydrauCalc_Help/topics/Sources%20doc/Composants/Coude/Coudes%20en%20S%20(1%20plan)%20-%20Section%20circulaire/IDELCHIK%20-%20EN.htm>
14. IDELCHIK — U-shaped Bends (with flow in one plane), Circular Cross-Section — <https://www.hydraucalc.com/HydrauCalc_Help/topics/Sources%20doc/Composants/Coude/Coudes%20en%20U%20(1%20plan)%20-%20Section%20circulaire/IDELCHIK%20-%20EN.htm>
15. Flow of Fluids Through Valves, Pipes, Pumps and Fittings Book TP410 — <https://tp410.com/>
16. Duct Fitting Database — <https://www.ashrae.org/technical-resources/bookstore/duct-fitting-database>
17. Pressure Losses in Smooth Pipe Bends — CiNii Research — <https://cir.nii.ac.jp/crid/1362544419062251392>
18. Pipe Flow | Wiley Online Books — <https://onlinelibrary.wiley.com/doi/book/10.1002/9781118275276>
19. Chapter 15 Stream Connectors › Modelica® Language Specification version 3.8-dev — <https://specification.modelica.org/master/stream-connectors.html>
20. ASHRAE Handbook — CHAPTER 1. PSYCHROMETRICS — <https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx>
21. Model Reduction for Flow Analysis and Control | Annual Reviews — <https://www.annualreviews.org/content/journals/10.1146/annurev-fluid-010816-060042>
22. A hybrid reduced order method for modelling turbulent heat transfer problems — <https://www.sciencedirect.com/science/article/pii/S0045793020301870?utm_source=chatgpt.com> (canonical URL: <https://www.sciencedirect.com/science/article/pii/S0045793020301870>)
