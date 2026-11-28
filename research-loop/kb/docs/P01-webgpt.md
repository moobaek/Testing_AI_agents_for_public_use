---
id: P01-webgpt
question_id: P01
domain: common-engine
source: webgpt
title: 독립 실측 검증 — 쓸 수 있는 공개 측정 자료와 허용오차를 미리 정하는 법
origin: 공통 엔진 현황(11-23) — 독립 실측 정확도 인정 0건 · 불확실성/실측 피드백 4/10
---
# P01 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c57-3efc-83ec-9c29-267d7c269764](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c57-3efc-83ec-9c29-267d7c269764)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Independent Experimental Validation Data and Pre-Registered Acceptance Rules for TAKT’s Common Physics Engine

## Findings and evidence hierarchy

The strongest near-term validation path for TAKT is **not** to treat all public benchmarks as equivalent. There are four distinct evidence classes that should remain separate in the validation record: measured experimental validation; analytical verification; code-to-code or consensus-solution benchmarking; and regression testing against the engine’s own previous output. ASME V&V 20 explicitly frames validation as comparison of simulation and experiment for specified response quantities at specified validation points while accounting for experimental, numerical, and input uncertainty; it does not itself turn that comparison into a universal pass/fail criterion. [1](#source-1), [2](#source-2)

For TAKT’s present scope, the best openly accessible experimental evidence I found is unusually good for five areas: modern single-phase elbow pressure loss from NIST; transient coupled heat/moisture transport in building materials; high-aspect-ratio adsorption/reaction through PillarHall ALD channels; contact-resistance measurements with downloadable temperature histories; and older NASA/CERN-family vacuum pump-down/outgassing measurements. Evidence is weaker for **single-phase tees and general manifolds with modern, raw, uncertainty-qualified data**, for **transient wafer/plate heating in which a known interface contact resistance is simultaneously independently measured**, and for **factory-scale porous alumina drying with complete raw temperature, mass, spatial-moisture, uncertainty, and explicit open-data licensing in one package**. Those gaps should be recorded as “not found,” rather than filled by handbook correlations or digitized curves. [3](#source-3), [4](#source-4), [5](#source-5)

A useful distinction for implementation is:

| Evidence label for TAKT | Meaning | Suitable claim |
|---|---|---|
| **EXP-RAW** | Raw/tabulated experimental measurements, independent of TAKT | Quantitative validation |
| **EXP-TABLE** | Published numerical measurement table, but no raw acquisition stream | Quantitative validation with narrower claim |
| **EXP-GRAPH** | Measurement only recoverable by graph digitization | Exploratory validation; digitization uncertainty must be added |
| **ANA** | Closed-form or manufactured analytical result | Verification, not experimental validation |
| **C2C** | Consensus or code-to-code benchmark | Verification / implementation benchmarking |
| **REG** | Frozen output from TAKT or a reused library | Regression protection, not independent accuracy |

That separation is consistent with ASME’s distinction between validation and numerical/solution accuracy and with the Modelica Buildings Library’s own practice: many of its “Validation” models are deliberately simple cases checked against analytical solutions or another simulator and then stored as continuous regression references; they are not all experiments. [1](#source-1), [6](#source-6), [7](#source-7)

## Experimental data sets by physics

### Pipe pressure loss, elbows, tees and manifolds

The first dataset I would use is **NIST TN 2342, Lin, Milesi-Ferretti, Glaeser & Kim (2025), _Measurement and Uncertainty Analysis of Pressure Losses in Push-to-Connect Elbow and Coupling_**. It is unusually well suited to TAKT because it gives the geometry, pressure-tap arrangement, flow measurement, reduction equations and an explicit uncertainty budget rather than just a fitted loss coefficient. The tests span water velocities of 0.6–4.6 m/s and approximately \(10^4\le Re\le10^5\); the tested ¾-inch fitting is therefore a turbulent-pipe benchmark, not a low-Re laminar benchmark. The reported elbow loss coefficient approaches about 1.0 above \(Re\approx 4\times10^4\). [8](#source-8), [9](#source-9)

The measured quantity is obtained from fitted upstream and downstream hydraulic grade lines:

\[
\Delta p_L=p_{t,1}-p_{t,2},
\]

and the fitting loss coefficient is

\[
K_L=\frac{2\Delta p_L}{\rho V^2},
\qquad
V=\frac{4\dot m}{\rho \pi D^2}.
\]

Straight-pipe friction is independently recoverable from

\[
f=\frac{2D}{\rho V^2}\frac{\Delta p}{\Delta z}.
\]

These are the exact reductions used in the NIST report. [8](#source-8)

NIST evaluates standard uncertainty as

\[
u_x=\sqrt{u_{x,A}^{\,2}+u_{x,B}^{\,2}}
\]

and reports expanded uncertainty for approximately 95% coverage with \(k=2\). Among its primary standard uncertainties are a mass-flow contribution based on the Coriolis meters, density \(u_\rho=0.707\ {\rm kg\,m^{-3}}\), temperature \(u_T=(0.15+0.002T)\ ^\circ{\rm C}\), and diameter \(u_D=0.0173\ {\rm mm}\); pressure-transducer uncertainties depend on the pressure range. NIST specifically shows that adding upstream taps can reduce expanded uncertainty in \(K_L\) by as much as 75%. [8](#source-8)

**Access:** NIST TN 2342, DOI `https://doi.org/10.6028/NIST.TN.2342`; the PDF contains Appendix A tables of measurements and uncertainty. NIST technical publications and federally produced data are generally public-domain U.S. government works, with NIST requesting acknowledgement. [9](#source-9), [10](#source-10), [11](#source-11)

For **tees**, I found several useful published experiments but no modern NIST-equivalent single-phase circular-tee raw-data package with an explicit machine-readable download and full uncertainty budget. A relevant single-phase experiment is the impacting rectangular tee study in _Experimental Thermal and Fluid Science_: single-phase air and water pressure distributions were measured at 22 taps for varying Reynolds number and mass-split ratio \(R=W_3/W_1\). This is experimental validation evidence, but the publisher page is an article rather than an openly licensed raw dataset, so the reuse licence for the numerical measurements is **not found** and raw machine-readable data are **not found**. [12](#source-12)

For a circular tee, older U.S. government measurements include plotted single-phase water pressure-drop results for tee and elbow test sections; because the accessible result is graphical rather than a raw table, TAKT should classify it EXP-GRAPH and add graph-digitization uncertainty if used. [13](#source-13)

For **manifolds**, NASA’s Ralph T. Dittrich experiment is valuable because it directly measured both flow distribution and pressure loss for circumferential inlet/outlet manifolds across six orifice areas and three manifold geometries. It demonstrates the physics TAKT ultimately needs to capture: local static-pressure variation drives outlet maldistribution, and mixing/jet-penetration losses matter. The report is publicly accessible as a U.S. government technical report; however, a modern machine-readable raw dataset and a published point-by-point measurement uncertainty budget are **not found**. [14](#source-14)

Tomor & Kristóf’s 2016 dividing-flow manifold study is another openly readable experimental comparison of branch-flow distributions against a discrete model and 3-D CFD. It is useful for shape-of-distribution validation, but I did not find a separately licensed raw measurement archive or a complete uncertainty table in the accessible record; those fields are therefore **not found**. [15](#source-15)

**Recommendation for TAKT piping:** use NIST TN 2342 first for straight-pipe/elbow loss, then NASA Dittrich for manifold flow split, and do not claim arbitrary-tee validation until TAKT has passed at least one tee dataset at multiple split ratios. ERCOFTAC is valuable for CFD flow-field validation, but it should not be substituted for fitting-specific pressure-loss validation merely because the data are experimental. ERCOFTAC states that its Classic Collection contains downloadable experimental/DNS/LES cases and is open to fluid dynamicists, but individual case rights and uncertainty documentation vary. [16](#source-16), [17](#source-17)

### Porous drying and building-material heat/moisture coupling

For ceramic green bodies, the strongest directly relevant literature I found is the sequence of work by Oummadi, Nait-Ali, Alzina and co-authors. Their experiments follow alumina and kaolin green-body mass loss and shrinkage, and later use MRI to resolve internal water distribution at better than 0.5 mm spatial resolution. The later modelling work compares measured drying rate, internal moisture distribution and surface temperature against a coupled heat-and-mass-transfer model. This is highly relevant physics, but a separately licensed raw time-series repository with full acquisition uncertainty was **not found** in the sources I could verify. [18](#source-18), [4](#source-4), [19](#source-19)

The open-access Oummadi et al. 2020 paper, _Open Ceramics_ 1, 100016, records simultaneous mass and two-direction shrinkage for kaolin and alumina bodies and is distributed under a Creative Commons licence through the journal. It is suitable as EXP-TABLE/EXP-GRAPH depending on which values are extracted, but measurement-uncertainty values sufficient to create a full ASME-style \(u_D\) for every response quantity were **not found** in the accessible metadata. DOI: `https://doi.org/10.1016/j.oceram.2020.100016`. [18](#source-18)

Usukawa, Tsuruta & Mimura (2026), _Journal of the Ceramic Society of Japan_ 134, 413–417, adds a useful newer alumina experiment: green bodies were dried at 20 °C under controlled RH of 35%, 50% and 75%, with weight change, macroscopic deformation and laser-microscopy particle motion observed. It is open access and directly tests TAKT’s dependence on external humidity. A raw machine-readable archive, explicit dataset licence and full propagated measurement uncertainty were **not found** from the publication record, so it should not outrank datasets with raw downloadable measurements. [20](#source-20)

For coupled building-material physics, the evidence is substantially stronger. A particularly useful raw experiment is the **dynamic spruce wood cyclic-humidity dataset**: mass/moisture content, sample temperature and boundary conditions were measured at 23 °C while ambient RH cycled between 72% and 95%; the associated workbook also provides adsorption/desorption functions and moisture permeability for material from the same origin. This is specifically intended for verification/validation of hygrothermal numerical tools and captures sorption heat through measured sample-temperature excursions. [21](#source-21), [22](#source-22)

**Access:** Mendeley Data, `https://data.mendeley.com/datasets/dbfdm6sy6x/1`. The explicit licence was **not found in the search result I could verify**, so TAKT should record “open-to-download; reuse licence not verified” until the repository metadata is manually captured into the evidence manifest. Measurement uncertainty is described in the associated experimental work, but a compact repository-level uncertainty statement was **not found** in the accessible metadata. [22](#source-22)

The **University of Saskatchewan transient moisture-transfer gypsum experiments** are historically important because the facility was designed expressly as a benchmark experiment. Talukdar et al., _International Journal of Heat and Mass Transfer_ (2007), describe the facility, measured material properties, repeatability and uncertainty; later work compares coated and uncoated gypsum measurements of temperature, RH at two depths and total moisture accumulation with eight numerical models, often finding the numerical results within experimental uncertainty. DOI for the later benchmark paper: `https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039`. A currently verified explicit open-data licence and raw-download URL independent of the publisher article were **not found**, so this should be classified EXP-TABLE unless TAKT obtains the original files from an institutional archive. [23](#source-23), [24](#source-24)

A much easier modern operational validation set is **Mikkonen & Vinha (2025), 56 timber-framed wall structures**. It contains machine-readable laboratory measurements of geometry, temperature, RH, initial/boundary conditions and RH-dependent material properties, with JSON, XLSX and material-property files intended for software validation. DOI/download: `https://doi.org/10.5281/zenodo.17778563`. The record is explicitly open; however, the licence string and per-channel measurement uncertainty were **not found in the retrieved metadata**, so these must be captured from the full Zenodo record before formal use. [25](#source-25)

RIBuild’s KU Leuven test-building data are another strong raw-data resource for coupled heat/moisture transport: 10-minute CSV measurements from hydrophobized, uninsulated and internally insulated masonry walls are downloadable from Zenodo at `https://doi.org/10.5281/zenodo.3889876`. This is excellent for coupled-engine validation after component models are stable, but it is a field/system experiment rather than a clean material-property identification experiment. Per-sensor uncertainty and the explicit record licence were **not found in the retrieved record excerpt**, and therefore must not be guessed. [26](#source-26)

A separate dataset on a date-palm-concrete wall provides experimental temperature and RH profiles at three depths under outdoor boundary conditions and was published as a CC-licensed open-access _Data in Brief_ dataset specifically for heat/moisture-model validation. DOI: `https://doi.org/10.1016/j.dib.2019.104590`. [27](#source-27)

For TAKT’s model equations, the relevant observable balance can be written generically as

\[
\frac{\partial w}{\partial t}
=\nabla\!\cdot\!\left(D_w(w,T)\nabla w\right)-\dot m_{\rm evap,V},
\]

coupled to an energy equation containing the latent term

\[
\dot q_{\rm latent}=-h_{fg}\dot m_{\rm evap}.
\]

The datasets above should therefore be scored against **mass/moisture and temperature simultaneously**; matching only final moisture while missing the thermal transient is insufficient evidence for the coupled model. This recommendation is an inference from the quantities those experiments intentionally measure, not a tolerance prescribed by the papers. [21](#source-21), [24](#source-24), [28](#source-28)

### Vacuum pump-down with outgassing

For a clean vessel with constant effective pumping speed and no source load,

\[
V\frac{dp}{dt}=-S_{\rm eff}p,
\qquad
p(t)=p_0e^{-S_{\rm eff}t/V}.
\]

Once outgassing/leak/permeation is material, the useful system equation becomes

\[
V\frac{dp}{dt}=Q(t)-S_{\rm eff}(p)\,p.
\]

CERN vacuum-training material explicitly contrasts the ideal exponential with real outgassing-dominated pump-down and gives the empirical form \(q(t)=q_1/t^n\), with typical \(n\) around 1 for unbaked metallic surfaces and around 0.5 for elastomers, while showing a broader illustrative range of roughly 0.5–1.2. These are empirical vacuum-engineering ranges, not universal material constants. [29](#source-29)

A good public experimental baseline is the NASA empty-chamber pump-down record for helium, nitrogen and argon. It plots pressure from approximately atmospheric pressure down to \(10^{-2}\) Torr over several minutes, reports an exponential fit \(P=760e^{-4.8t}\) for the particular facility, and states data scatter of about ±4% of the exponential time constant. This is public U.S.-government material, but the data are graphical rather than a machine-readable raw table, so TAKT should add digitization uncertainty and classify it EXP-GRAPH. [30](#source-30)

For genuine outgassing, the older Lockheed/NASA study is more useful: it measured empty-chamber and chamber-plus-sample pump-down histories and shows how to infer sample gas load from the difference of pressure-time slopes at constant pressure,

\[
Q_s=\frac{V}{P}
\left[
\left(\frac{dP}{dt}\right)_0-
\left(\frac{dP}{dt}\right)_s
\right].
\]

The study includes two-hour pump-down curves for large-area Mylar, aluminium foil and other specimens. It is publicly downloadable through NASA NTRS; an explicit pointwise uncertainty budget comparable to the modern NIST pipe work was **not found**. [31](#source-31)

For long-time material outgassing, the Einstein Telescope/Virgo **Outgassing Database** is particularly useful because records retain material state, treatment, surface area, pumping time, measurement method and species where available. For one natural-PEEK case, for example, the database reports a fitted pump-down-derived total specific outgassing rate \(Q=1.31\times10^{-6}t^{-0.655}\) with \(t\) in hours over measurements extending to roughly 280 h; individual records clearly identify cases where background is not subtracted or pumping time is missing. That transparency makes the database useful for testing TAKT’s source-load term, but it is heterogeneous historical evidence rather than a single controlled benchmark. Explicit per-record uncertainty and a uniform reuse licence are **not found**. [32](#source-32)

NASA’s spacecraft-material outgassing portal is authoritative for ASTM E595-style TML/CVCM material testing, but it is **not** a pump-down-curve validation dataset, and the current NASA Open Data entry explicitly says “This dataset has no data.” It should therefore not be used as evidence for TAKT’s pressure-versus-time solver. [33](#source-33)

### Transient heating and thermal contact resistance

The local constitutive quantity TAKT needs for a lumped contact is

\[
q''=h_c(T_1-T_2),
\qquad
R_c''=\frac{1}{h_c},
\]

with \(h_c\) in W·m\(^{-2}\)·K\(^{-1}\) and areal contact resistance \(R_c''\) in m²·K·W\(^{-1}\). Real values depend strongly on material, roughness, contact pressure, interstitial gas and interface material; a universal coefficient range should therefore **not** be baked into a validation tolerance. The experimental literature confirms strong dependence on pressure, temperature, gas and interface conditions. [5](#source-5), [34](#source-34)

The best open raw dataset I found is **Joshi et al. (2025), Dryad, modified ASTM D5470 thermal-resistance tester**. It supplies six thermocouple temperature histories sampled at 1000 Hz, repeated runs, tests with and without thermal-interface material, nine pyrolytic-graphite samples, four Ti Grade 2 samples, uncertainty-analysis notebooks and the CAD of the test apparatus. DOI/download: `https://doi.org/10.5061/dryad.mcvdnckck`. [35](#source-35)

This dataset is particularly attractive because the repository includes the actual analysis code for thermal resistance and uncertainty, rather than only processed results. Dryad publishes datasets under the CC0 public-domain dedication, so reuse status is explicit. [35](#source-35), [36](#source-36), [37](#source-37)

Its limitation is equally important: the final thermal-resistance extraction is based on **steady-state** temperature profiles even though full temperature histories are recorded. It can validate the thermal network, sensor dynamics and final resistance, but it is not a perfect experiment for a transient contact law in which \(h_c(t)\) itself is independently known. [35](#source-35)

For a true transient contact experiment, the 2008 _International Journal of Heat and Mass Transfer_ work “Determination of thermal contact resistance from transient temperature measurements” brings two bodies initially at different temperatures into contact and records high-speed infrared temperature histories; heat flux is reconstructed through an inverse heat-conduction calculation and \(h_c\) is obtained from heat flux and interface temperature jump. It covers high contact loads relevant to mechanical interfaces. However, an explicit reusable raw-data archive and licence were **not found**. [5](#source-5)

For wafer-scale heating, NIST’s Kreider et al. (2004) post-exposure-bake experiment directly compares surface thin-film thermocouple and embedded resistance sensor transients in instrumented wafers. Heating time constants were about 4.6–5.0 s, cooling about 5.6–6.4 s, and repeated-cycle time-constant repeatability was about 0.3 s. The paper specifically discusses associated measurement uncertainties. It is a useful independent transient wafer benchmark, but it is more directly a **sensor/wafer thermal-transient test than a calibrated contact-resistance experiment**. Raw acquisition data were **not found**. [38](#source-38)

### Adsorption and surface exposure in narrow channels

For TAKT’s blind-channel diffusion/adsorption model, the strongest openly licensed validation target I found is the **PillarHall LHAR Al₂O₃ saturation-profile dataset**, Puurunen, Ylivaara & Marles. It contains measured coating thickness versus position in a nominal 500 nm-high rectangular lateral high-aspect-ratio silicon channel after TMA/H₂O ALD at 300 °C for 500 cycles. Data are supplied as XLSX from Zenodo under **CC BY 4.0**, DOI `https://doi.org/10.5281/zenodo.3974438`. [39](#source-39)

The quantity is highly diagnostic of exactly the transport/reaction competition TAKT wants to model: the experiment exposes a reaction front along a narrow channel whose aspect ratio can exceed 10,000:1. The associated Yim et al. (2020), _Physical Chemistry Chemical Physics_ 22, 23107–23120, study varies channel height, pulse duration and other experimental conditions and reports penetration-depth and adsorption-front characteristics. [40](#source-40), [41](#source-41)

The raw dataset records measurement position, optically fitted film thickness and goodness of fit. The authors explicitly warn that poor membrane removal can contaminate points and that poor optical-model fits should be rejected. With ×50 magnification the reflectometer spot diameter is estimated at about 5–6 µm. A full SI-traceable expanded uncertainty on every thickness datum is **not found** in the Zenodo metadata; repeatability/reproducibility are instead studied in the associated paper. [39](#source-39), [41](#source-41)

This is not identical to a simple reversible adsorption model: ALD has irreversible surface chemistry and cyclic precursor exposure. Consequently, TAKT should first validate the **transport-plus-surface-sink structure and penetration profile**, not claim that a single fitted ALD sticking coefficient validates arbitrary factory adsorption chemistry. That limitation follows from the experimental process itself. [40](#source-40), [41](#source-41)

NIST’s adsorption database is complementary for equilibrium surface models: it contains tens of thousands of traceable adsorption isotherms from peer-reviewed articles, including reference interlaboratory isotherms and data derived either from source tables or digitized figures. It is excellent for equilibrium adsorption models, but it does not by itself validate axial diffusion in a blind channel. [42](#source-42)

## Benchmark suites and what they prove

The **HAMSTAD** suite consists of five 1-D heat-air-moisture benchmark problems developed in the EU HAMSTAD project. The cases include interstitial condensation between two materials, an isothermal diffusion problem with an analytical solution, heat/moisture transport with air convection, wetting/drying response, and redistribution in highly capillary-active material. The original project’s aim included a reference HAM formulation and benchmark performance criteria. These are primarily **verification/consensus benchmarks, not independent experiments**. [43](#source-43), [44](#source-44), [45](#source-45)

The published HAMSTAD comparison reports excellent agreement for the analytical case and good consensus agreement among multiple HAM codes for the others. That supports implementation correctness, but no single experimental “accuracy percentage” should be inferred from consensus agreement. [44](#source-44)

The **EN 15026 test case** is even clearer: it is a specified coupled hygrothermal calculation in which an initially equilibrated homogeneous material at 20 °C and 50% RH is stepped to 30 °C and 95% RH; the software calculates temperature and water-content profiles after 7, 30 and 365 days. The published benchmark description states that profiles should not deviate more than **2.5% from the standard’s reference solution**. This is a code-verification acceptance criterion, not an experimentally derived material-accuracy tolerance. [46](#source-46)

**ASHRAE Standard 140/BESTEST** is a software method-of-test suite. Current ASHRAE resources make the supporting files openly downloadable, and the 2020/2023 acceptance framework uses ranges derived from reference-program results and requires a minimum number of cases within those ranges for each test group. For example, Addendum b to Standard 140-2020 requires 18 of 21 low-mass thermal-fabric range cases and 17 of 19 high-mass cases to fall within acceptance ranges. That is again software benchmarking, not proof that the software is within a specified percent of physical truth. [47](#source-47), [48](#source-48), [49](#source-49)

The historical BESTEST program has materially narrowed inter-code spread over time. For example, the 2020 update reports that the low-mass Case 600 range across reference programs for annual heating narrowed from about 28% in the old reference set to about 12% in the new one, while other quantities show different spreads. Those spreads are **not** universal accuracy tolerances; they quantify the reference-code envelope for particular test cases. [50](#source-50)

**ERCOFTAC Classic Collection** provides downloadable flow experiments and, for some cases, DNS/LES and computational comparisons. It is excellent for turbulence and local-flow-field verification/validation and should be used when TAKT extends from scalar fitting losses toward geometry-resolved 3-D flow. It does not replace elbow/tee/manifold component experiments because its cases are selected for turbulence-model discrimination rather than piping-system coefficient validation. [17](#source-17), [51](#source-51)

For NIST, the strongest relevant asset is not one monolithic “benchmark suite” but metrology-grade datasets and technical reports with explicit uncertainty analysis. The modern fitting-loss work is therefore more useful to TAKT’s current network solver than a generic CFD benchmark. [52](#source-52), [8](#source-8)

The practical benchmark stack for TAKT should therefore be: **analytical/HAMSTAD/EN 15026 for solver verification; BESTEST for system-level software behaviour; NIST/experimental repositories for physical validation; ERCOFTAC for future 3-D flow-field validation**. These layers answer different questions and should never be collapsed into one “validated” badge. [44](#source-44), [46](#source-46), [47](#source-47), [16](#source-16)

## Pre-registering tolerances and validation uncertainty

ASME V&V 20 defines the comparison error for a scalar system response quantity as

\[
E=S-D,
\]

where \(S\) is the simulation result and \(D\) the experimental result. In commonly documented implementations of V&V 20, the standard validation uncertainty is

\[
u_{\rm val}
=
\sqrt{
u_{\rm num}^2+
u_{\rm input}^2+
u_D^2
},
\]

when the contributions can be treated as independent, where \(u_{\rm num}\) is numerical uncertainty, \(u_{\rm input}\) is propagated uncertainty from experimental/model inputs, and \(u_D\) is measurement uncertainty. The inferred model-error interval is centred on \(E\), with coverage obtained by applying the chosen coverage factor \(k\). [53](#source-53), [54](#source-54)

A crucial point for TAKT is that ASME V&V 20 assesses model error; it does **not** prescribe a universal acceptable error. The interpretation paper by Eça et al. explicitly notes that V&V 20 validation is not inherently a pass/fail exercise. Pass/fail must come from the intended use. [2](#source-2)

ASME V&V 40 adds the complementary risk perspective: credibility effort should be commensurate with how heavily the model is relied on for the decision and with the consequence of a wrong decision. Although V&V 40 was developed for medical devices, ASME states that its framework is general enough to apply in other disciplines. This is the right conceptual structure for deciding whether a factory-model tolerance needs to be tight or loose. [55](#source-55)

For stochastic outputs, the **area validation metric** is useful because it compares full distributions rather than only mean error. A common form is

\[
d_A=\int_{-\infty}^{\infty}
\left|F_S(y)-F_D(y)\right|\,dy,
\]

where \(F_S\) and \(F_D\) are simulated and experimental CDFs. Its units are the units of \(y\), which is attractive for engineering interpretation. Ferson & Oberkampf developed area-type metrics for uncertain distributions and p-boxes; later NASA material illustrates the metric geometrically as the area between experimental and simulation CDFs. There is no universal accepted numerical cutoff for this metric. [56](#source-56), [57](#source-57), [58](#source-58)

For TAKT, the project-specific acceptance rule should therefore be fixed **before the prediction is exposed to the validation observations**:

\[
T_{\rm use,j}
=
\text{maximum model error in SRQ }j
\text{ that does not invalidate the intended engineering decision}.
\]

This is a proposed TAKT governance rule, not an ASME-prescribed formula. The key blocker today is that the context provides examples of target temperature and residual-moisture constraints but no numeric decision margins. Therefore numeric values of \(T_{\rm use}\) are **not found / not yet definable** without inventing them.

Once \(T_{\rm use,j}\) is defined, an uncertainty-aware rule can be pre-registered without inventing a percent threshold:

\[
\boxed{
|E_j|+k\,u_{{\rm val},j}\le T_{{\rm use},j}
\quad\Rightarrow\quad \text{PASS}
}
\]

\[
\boxed{
|E_j|-k\,u_{{\rm val},j}>T_{{\rm use},j}
\quad\Rightarrow\quad \text{FAIL}
}
\]

and otherwise

\[
\boxed{\text{INCONCLUSIVE}}.
\]

This is a proposed TAKT decision rule constructed from the V&V 20 uncertainty interval; it is deliberately stricter than checking whether \(|E|<T\), because measurement/input/numerical uncertainty can otherwise turn an apparent pass into false confidence. V&V 20 supplies the error/uncertainty framework; TAKT supplies the intended-use limit. [1](#source-1), [2](#source-2)

For time histories, the pre-registration should name the response and metric in physical units before unblinding: for example pressure \(p(t)\) in Pa or Torr, pump-down time-to-threshold in s, temperature in K, moisture content in kg/kg dry solid, mass loss in kg, branch mass flow in kg/s, pressure loss in Pa, contact resistance in m²·K/W, or adsorption penetration distance in µm. RMSE alone should not be the only criterion when a safety or process constraint depends on an extremum or threshold-crossing time. That recommendation follows the V&V 20 emphasis on a specified validation variable at a specified validation point and from the engineering difference between integrated and local errors. [1](#source-1)

A pre-registration record for each benchmark should freeze: model version and commit; model form; geometry interpretation; material-property source and uncertainty; initial/boundary conditions; solver tolerances; spatial/time discretisation; calibration parameters; calibration datasets; validation holdout IDs; response quantities; preprocessing; missing-data treatment; uncertainty propagation method; acceptance metric; \(T_{\rm use}\); and the PASS/FAIL/INCONCLUSIVE rule. This is a project governance recommendation derived from the need to separate calibration and validation; tuning coefficients after looking at a validation residual converts that case into calibration evidence and it must be removed from the holdout set. Oberkampf & Barone explicitly distinguish calibration, validation metrics and adequacy for intended use. [59](#source-59)

For repeated experimental conditions, TAKT should retain the raw repetitions rather than average them away before uncertainty analysis. Experimental repeatability is one contributor to \(u_D\), while boundary-condition and property uncertainty belongs in \(u_{\rm input}\); numerical discretisation belongs in \(u_{\rm num}\). The NIST fitting study is a good template because it separates Type A and Type B contributions and reports a coverage convention. [8](#source-8)

Component and coupled-engine criteria should also remain distinct. Passing an elbow \(K_L(Re)\) experiment establishes evidence for the fitting model within that geometry/Re domain; it does not validate a recirculating drying loop. Conversely, a coupled-loop success can conceal compensating errors in pressure loss, heat transfer and drying. BESTEST was explicitly designed to expose algorithmic differences through multiple targeted cases rather than allow compensating errors to hide them, which supports this layered strategy. [47](#source-47)

## How system-simulation libraries document validation

The **Modelica Buildings Library** provides one of the clearest open-source models for TAKT to emulate. Its contributor guide requires at least one example or validation model for each new model/block/function, expects realistic operating modes and code branches to be exercised, permits analytical validation for simple models, and recommends comparison against another independently implemented simulator for complex thermofluid devices. Reference outputs are stored and rerun in continuous integration. [7](#source-7), [6](#source-6)

That practice is strong for reproducibility and regression control, but the library itself explicitly notes that many validation models use simple, sometimes unrealistic inputs for which an analytical answer is available. TAKT should therefore copy its **documentation and CI discipline**, but label analytical checks as VERIFICATION rather than EXPERIMENTAL VALIDATION. [6](#source-6), [60](#source-60)

The Buildings Library also ships explicit BESTEST implementations whose scripts compare output with the min/mean/max values in ASHRAE Standard 140 supporting files. The library is BSD-3-Clause open source and, as of its current 14.0.0 release, reports testing under OpenModelica, Dymola, OPTIMICA and Impact. [61](#source-61), [62](#source-62)

The **Modelica Standard Library** ecosystem uses a separate ModelicaTest library whose test models can be automatically discovered and simulated by tool vendors. This is again regression/conformance infrastructure, not independent physical validation. [63](#source-63)

On the commercial side, **TRNSYS** publishes unusually transparent Standard 140 validation records: its current validation site states that TRNSYS 18.06.0002 meets the ASHRAE 140-2023 Annex A3 acceptance criteria for all test groups and publishes acceptance reports, result comparisons, modeler reports and input files by section. TRNSYS also explicitly says physical validation resides primarily in individual component engineering models rather than in the numerical equation solver itself, and its manuals provide references for standard components. [64](#source-64), [65](#source-65)

**MathWorks Simscape Fluids** documents analytical comparison examples—for example, deriving pipe friction loss from Reynolds-number-dependent relations and comparing the result with a Simscape model—and provides workflow documentation for validating simulated flow response against data. That is good documentation practice, though individual examples must still be classified according to whether the comparator is analytical or experimental. [66](#source-66), [67](#source-67)

**Modelon** documents proprietary libraries at both user-guide and component level; some libraries provide predefined experiments intended for calibration and comparison with experimental data. Its public material supports the existence of these workflows, but a comprehensive public, component-by-component independent experimental accuracy report comparable to TRNSYS’s public Standard 140 result archive was **not found**. [68](#source-68), [69](#source-69)

For TAKT, the best practice is therefore to publish a validation manifest per component with the same kinds of traceability seen in Modelica Buildings/TRNSYS but to go one step further: explicitly tag each test as ANA, C2C, EXP-TABLE, EXP-GRAPH or EXP-RAW and separately record whether parameters were calibrated on that dataset. That avoids the common ambiguity in simulation-library documentation where “validation” can mean anything from unit testing against an equation to comparison with a physical experiment. [6](#source-6), [64](#source-64)

## Ranked first-use shortlist and pre-registered tolerance rules

| Rank | Dataset / suite | TAKT physics and domain | Evidence quality | Pre-registered tolerance rule for TAKT |
|---|---|---|---|---|
| **1** | **NIST TN 2342 elbow/coupling** — Lin et al., 2025, NIST TN 2342; `https://doi.org/10.6028/NIST.TN.2342` | Straight-pipe friction + single circular elbow; water, \(V=0.6\)–4.6 m/s, \(Re\sim10^4\)–\(10^5\) | EXP-TABLE with unusually complete uncertainty | Define allowable \(\Delta p\) or \(K_L\) error from the piping decision margin before revealing residuals; compute \(E\) and \(u_{\rm val}\); PASS only if \(\|E\|+k u_{\rm val}\le T_{\rm use}\), FAIL if lower bound exceeds it, else INCONCLUSIVE. Do **not** transfer the result to closely spaced elbows or arbitrary 3-D networks. [8](#source-8), [9](#source-9) |
| **2** | **PillarHall LHAR Al₂O₃ raw profile**, Zenodo 3974438, CC BY 4.0 | Diffusion + surface sink/reaction in long constant-cross-section narrow channels | EXP-RAW | Pre-register penetration-depth error in µm plus a profile metric such as RMSE in nm; add measurement-position/thickness uncertainty where available. Until complete pointwise uncertainty is recovered, any boundary case crossing \(T_{\rm use}\) is INCONCLUSIVE rather than PASS. Do not generalize ALD chemistry to arbitrary adsorption kinetics. [39](#source-39), [41](#source-41) |
| **3** | **Spruce cyclic-humidity heat/moisture experiment**, Mendeley `dbfdm6sy6x` | Sorption/desorption, internal moisture, sorption heat, cyclic RH | EXP-RAW | Freeze separate limits for moisture content (kg/kg) and temperature (K), and require both to pass. Do not fit sorption/permeability parameters on the same cycles designated as validation holdout. Licence verification remains a release blocker. [21](#source-21), [22](#source-22) |
| **4** | **Joshi et al. ASTM D5470 raw thermocouple histories**, Dryad, CC0; `https://doi.org/10.5061/dryad.mcvdnckck` | Thermal resistance/contact network, temperature histories, TIM/no-TIM | EXP-RAW | Pre-register temperature-history and steady-state resistance limits separately; propagate the supplied resistance uncertainty. A pass validates the network/contact behaviour only over tested materials/load/interface conditions, not a universal \(h_c\). [35](#source-35), [36](#source-36) |
| **5** | **NASA empty-chamber + sample pump-down studies** | Vessel pump-down; ideal depletion; outgassing source load | EXP-GRAPH / public report | Pre-register error in \(\log_{10}p(t)\) or pressure by decade plus time-to-pressure threshold in s. Add graph-digitization uncertainty. Separate early viscous/transition pump-down from molecular/outgassing regime. Do not use NASA E595 TML/CVCM as a pressure-time substitute. [30](#source-30), [31](#source-31), [33](#source-33) |
| **6** | **Mikkonen & Vinha 56-wall dataset**, Zenodo 17778563 | Coupled heat/moisture engine at assembly scale | EXP-RAW | Use only after material-level tests pass. Pre-register interior \(T\) in K and RH in percentage points at specified sensors/times; include boundary and sensor uncertainty. Licence and detailed sensor-uncertainty metadata must be captured before formal acceptance. [25](#source-25) |
| **7** | **NASA Dittrich manifold experiment** | Branch-flow distribution + manifold pressure loss | EXP-TABLE/GRAPH | Define branch-flow error in kg/s or normalized fraction and manifold \(\Delta p\) error separately. Treat missing published pointwise uncertainty as a blocker to a strong quantitative claim; do not invent an uncertainty. [14](#source-14) |
| **8** | **HAMSTAD + EN 15026** | Coupled heat/moisture solver correctness | ANA/C2C | Use the benchmark’s own criterion where one exists: EN 15026 profile deviation ≤2.5% from the reference solution. Record the result as verification, never as experimental accuracy. [46](#source-46), [44](#source-44) |
| **9** | **ASHRAE Standard 140/BESTEST** | System-integration and building-physics implementation | C2C/reference-range benchmark | Apply the Standard 140 case-specific acceptance ranges and required case counts exactly; do not reinterpret their inter-program ranges as physical-measurement uncertainty. [49](#source-49), [47](#source-47) |
| **10** | **ERCOFTAC Classic Collection** | Future geometry-resolved 3-D flow and turbulence | EXP-RAW/C2C depending case | Pre-register velocity/pressure-field metrics per selected case and use the original experiment’s uncertainty when supplied. A pass supports only the selected geometry/Re regime. [17](#source-17) |

For the current TAKT engine, the most defensible immediate acceptance policy is therefore: **first pass analytical and consensus verification; then freeze all model forms and calibration parameters; then expose the frozen model to independent EXP-RAW/EXP-TABLE holdouts; report V&V 20 error and validation uncertainty; and determine PASS/FAIL/INCONCLUSIVE against a numeric intended-use tolerance that was written before unblinding.** Until TAKT defines numeric process margins—such as how many kelvin of temperature error or how many kg/kg of residual-moisture error can change a setpoint decision—the absolute acceptance tolerances are **not found / not legitimately definable**. ASME V&V 20 supplies the uncertainty accounting, while V&V 40 supplies the principle that required credibility must be tied to decision risk rather than to an arbitrary generic “5%” or “10%” rule. [1](#source-1), [2](#source-2), [55](#source-55)

| Recommendation for TAKT | Supporting source |
|---|---|
| Make NIST TN 2342 the first independent piping acceptance case and retain its uncertainty treatment rather than comparing only handbook \(K\) values. | Lin et al. 2025, NIST TN 2342. [8](#source-8) |
| Use PillarHall as the first narrow-channel diffusion/reaction holdout because it is raw, explicitly CC BY 4.0 and spatially resolved. | Puurunen & Ylivaara dataset; Yim et al. 2020, _PCCP_. [39](#source-39), [41](#source-41) |
| Validate drying/hygrothermal models against both moisture and temperature, not only final moisture. | Dynamic spruce dataset; Saskatchewan gypsum benchmark. [21](#source-21), [24](#source-24) |
| Use Dryad ASTM D5470 histories for contact-network validation, while keeping the claim limited to tested interface conditions. | Joshi et al. 2025 dataset. [35](#source-35) |
| Treat HAMSTAD, EN 15026 and BESTEST as verification/code-benchmark evidence rather than independent experimental accuracy. | HAMSTAD; EN 15026; ASHRAE Standard 140. [44](#source-44), [46](#source-46), [47](#source-47) |
| Pre-register intended-use tolerances and use \(E\), \(u_{\rm val}\), and PASS/FAIL/INCONCLUSIVE bounds; never tune on a validation holdout. | ASME V&V 20; Eça et al.; Oberkampf & Barone. [1](#source-1), [2](#source-2), [59](#source-59) |
| Keep analytical, code-to-code, experimental, calibration and regression evidence as separate labels in the engine’s validation manifest. | Modelica Buildings validation practice; TRNSYS validation documentation. [7](#source-7), [64](#source-64) |

## Sources

1. <a id="source-1"></a>Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer - ASME — <https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer>
2. <a id="source-2"></a>On the Interpretation and Scope of the V&V 20 Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer | MARIN — <https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer>
3. <a id="source-3"></a>State-of-the-art Review on Measurement of Pressure Losses of Fluid Flow through Pipe Fittings — <https://www.nist.gov/publications/state-art-review-measurement-pressure-losses-fluid-flow-through-pipe-fittings>
4. <a id="source-4"></a>Distribution of water in ceramic green bodies during drying — <https://www.sciencedirect.com/science/article/pii/S0955221919302298>
5. <a id="source-5"></a>Determination of thermal contact resistance from transient temperature measurements — <https://www.sciencedirect.com/science/article/pii/S0017931007003535>
6. <a id="source-6"></a>Buildings.ThermalZones.Detailed.Validation — <https://build.openmodelica.org/Documentation/Buildings%40master.ThermalZones.Detailed.Validation.html>
7. <a id="source-7"></a>5. Development — Buildings Library User Guide — <https://simulationresearch.lbl.gov/modelica/userGuide/development.html>
8. <a id="source-8"></a>Measurement and Uncertainty Analysis of Pressure Losses in a Push-to-Connect Elbows and Couplings (PDF) — <https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959529>
9. <a id="source-9"></a>Measurement and Uncertainty Analysis of Pressure Losses in a Push-to-Connect Elbows and Couplings | NIST — <https://www.nist.gov/publications/measurement-and-uncertainty-analysis-pressure-losses-push-connect-elbows-and-couplings>
10. <a id="source-10"></a>Copyright, Fair Use, and Licensing Statements for SRD, Data, Software, and Technical Series Publications | NIST — <https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications>
11. <a id="source-11"></a>Library FAQs | NIST — <https://www.nist.gov/nist-research-library/library-faqs>
12. <a id="source-12"></a>Single- and two-phase pressure losses in a horizontal mini-size impacting tee junction with a rectangular cross-section — <https://www.sciencedirect.com/science/article/abs/pii/S0894177712000799>
13. <a id="source-13"></a>Single-Phase (water) Pressure Drop for Tee and Elbow Test Sections at 20°C — UNT Digital Library, p. 22 — <https://digital.library.unt.edu/ark%3A/67531/metadc1027424/m2/1/high_res_d/4625912.pdf>
14. <a id="source-14"></a>Experimental Study of Flow Distribution and Pressure Loss — Ralph T. Dittrich, NASA — <https://ntrs.nasa.gov/api/citations/19720011305/downloads/19720011305.pdf>
15. <a id="source-15"></a>Validation of a Discrete Model for Flow Distribution in Dividing-Flow Manifolds: Numerical and Experimental Studies — <https://www.pp.bme.hu/me/article/view/8518>
16. <a id="source-16"></a>ERCOFTAC - Classic Collection database — <https://www.ercoftac.com/products_and_services/classic_collection_database/>
17. <a id="source-17"></a>ERCOFTAC Classic Collection - start — <https://cfd.mace.manchester.ac.uk/ercoftac/doku.php>
18. <a id="source-18"></a>Optical method for evaluation of shrinkage in two dimensions during drying of ceramic green bodies — <https://www.sciencedirect.com/science/article/pii/S266653952030016X>
19. <a id="source-19"></a>Computer model of drying behaviour of ceramic green bodies with particular reference to moisture content dependent properties — <https://www.sciencedirect.com/science/article/pii/S0955221921005124>
20. <a id="source-20"></a>A novel operando observation technique for slurry drying behavior using laser microscopy — <https://www.jstage.jst.go.jp/article/jcersj2/134/6/134_26014/_article/-char/en>
21. <a id="source-21"></a>Data from the experiment of dynamic moisture transport in spruce wood under cyclic step-changes in relative humidity 72–95 % — <https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/>
22. <a id="source-22"></a>Experimental data_2021_Dynamic moisture transport in wood — <https://data.mendeley.com/datasets/dbfdm6sy6x/1>
23. <a id="source-23"></a>An experimental data set for benchmarking 1-D, transient heat and moisture transfer models of hygroscopic building materials. Part I: Experimental facility and material property data — <https://www.sciencedirect.com/science/article/pii/S0017931007002499>
24. <a id="source-24"></a>Numerical and experimental data set for benchmarking hygroscopic buffering models — <https://www.sciencedirect.com/science/article/pii/S0017931010001808>
25. <a id="source-25"></a>Dataset of hygrothermal measurements of 56 timber-framed wall structures and material properties — <https://zenodo.org/records/17778563>
26. <a id="source-26"></a>RIBuild: Hygrothermal performance of hydrophobized masonry walls (KUL Vliet test building) — <https://zenodo.org/records/3889876>
27. <a id="source-27"></a>Dataset on the hygrothermal performance of a date palm concrete wall — <https://www.sciencedirect.com/science/article/pii/S235234091930945X>
28. <a id="source-28"></a>Dataset for validating 1-D heat and mass transfer models within building walls with hygroscopic materials — <https://www.sciencedirect.com/science/article/pii/S0360132315001158>
29. <a id="source-29"></a>Vacuum-training material (mesure_degazage.pdf) — Réseau des technologies du vide — <https://rtvide.cnrs.fr/wp-content/uploads/2021/06/mesure_degazage.pdf>
30. <a id="source-30"></a>Fig. 5-12 — Empty Vacuum Chamber Pressure History During Pumpdown — <https://ntrs.nasa.gov/api/citations/19740014451/downloads/19740014451.pdf>
31. <a id="source-31"></a>LMSC-A852904 — NASA/Lockheed pump-down report — <https://ntrs.nasa.gov/api/citations/19680006288/downloads/19680006288.pdf>
32. <a id="source-32"></a>Outgassing Database — <https://apps.et-gw.eu/outgassing/>
33. <a id="source-33"></a>Spacecraft Material Outgassing Data - Dataset - NASA Open Data Portal — <https://data.nasa.gov/dataset/spacecraft-material-outgassing-data>
34. <a id="source-34"></a>Experimental study of influence factors on thermal contact resistance with theoretical model correlation — <https://www.sciencedirect.com/science/article/pii/S0735193326002551>
35. <a id="source-35"></a>Dryad | Data: Quantification and mitigation of uncertainties in thermal conductivity measurements using a modified ASTM D5470 thermal resistance tester — <https://datadryad.org/dataset/doi:10.5061/dryad.mcvdnckck>
36. <a id="source-36"></a>Dryad | End User Terms of Service — <https://datadryad.org/terms>
37. <a id="source-37"></a>Dryad | How to reuse Dryad data — <https://dev.datadryad.org/help/guides/reuse>
38. <a id="source-38"></a>Comparing the Transient Response of a Resistive-Type Sensor With a Thin Film Thermocouple During the Post-Exposure Bake Process — <https://www.nist.gov/publications/comparing-transient-response-resistive-type-sensor-thin-film-thermocouple-during-post>
39. <a id="source-39"></a>ALD Al2O3 thickness profile in microscopic rectangular channel, TMA-water 300 degC 500 cycles, PillarHall(TM) LHAR3-1b, V0001 | Zenodo — <https://zenodo.org/records/3974438>
40. <a id="source-40"></a>Saturation profile based conformality analysis for atomic layer deposition: aluminum oxide in lateral high-aspect-ratio channels — PubMed — <https://pubmed.ncbi.nlm.nih.gov/33025987/>
41. <a id="source-41"></a>Saturation profile based conformality analysis for atomic layer deposition: aluminum oxide in lateral high-aspect-ratio channels — Physical Chemistry Chemical Physics — <https://pubs.rsc.org/en/content/articlehtml/2020/cp/d0cp03358h>
42. <a id="source-42"></a>NIST Data Resources for Adsorption | NIST — <https://www.nist.gov/programs-projects/nist-data-resources-adsorption>
43. <a id="source-43"></a>Determination of liquid water transfer properties of porous building materials and development of numerical assessment methods (HAMSTAD) | CORDIS — <https://cordis.europa.eu/project/id/G6RD-CT-2000-00260>
44. <a id="source-44"></a>Assessment method of numerical prediction models for combined heat, air and moisture transfer in building components: Benchmarks for one-dimensional cases — <https://repository.tno.nl/SingleDoc?find=UID+039cd736-b295-4f3b-b877-02daf79c0779>
45. <a id="source-45"></a>Thesis for the Degree of Doctor of Philosophy — HAMSTAD benchmarks, Chalmers Publication Library — <https://publications.lib.chalmers.se/records/fulltext/485/485.pdf>
46. <a id="source-46"></a>EN15026_en — WUFI benchmark — <https://wufi.de/download/EN15026_en.pdf>
47. <a id="source-47"></a>ASHRAE Standard 140 Resource Files — <https://data.ashrae.org/standard140/>
48. <a id="source-48"></a>ASHRAE Standard 140 Resource Files — Accompanying Files — <https://data.ashrae.org/standard140/accompany.html>
49. <a id="source-49"></a>ANSI/ASHRAE Addendum b to ANSI/ASHRAE Standard 140-2020 — <https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/140_2020_b_20230131.pdf>
50. <a id="source-50"></a>Update of ASHRAE Standard 140 Section 5.2 and Related Sections (BESTEST Building Thermal Fabric Test Cases) — <https://publications.anl.gov/anlpubs/2020/05/158451.pdf>
51. <a id="source-51"></a>European Research Community on Flow, Turbulence and Combustion Database - Classic Collection | re3data.org — <https://www.re3data.org/repository/r3d100011060>
52. <a id="source-52"></a>Test Facility for Pressure Losses in Plumbing Pipes and Fittings — <https://www.nist.gov/publications/test-facility-pressure-losses-plumbing-pipes-and-fittings>
53. <a id="source-53"></a>R. Barzanooni, M. Pabst, C. Boegle and F. Duddeck — UNCECOMP 2023 — <https://files.eccomasproceedia.org/papers/uncecomp-2023/U23_19902.pdf?mtime=20231027200407>
54. <a id="source-54"></a>ASME V&V 20 Standard Validation Uncertainty — VTechWorks — <https://vtechworks.lib.vt.edu/server/api/core/bitstreams/5a3e3210-1fef-44ea-a127-485f92ccf191/content>
55. <a id="source-55"></a>Assessing Credibility of Computational Modeling through Verification and Validation Application to Medical Devices - ASME — <https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices?trk=article-ssr-frontend-pulse_little-text-block>
56. <a id="source-56"></a>Validation of imprecise probability models — Ferson & Oberkampf, International Journal of Reliability and Safety (2009) — <https://www.inderscience.com/info/e_inarticle.php?artid=26832>
57. <a id="source-57"></a>Model Discrepancy Details — NASA DATAWorks UQ mini-tutorial 2023 — <https://ntrs.nasa.gov/api/citations/20230005909/downloads/DATAWorks_UQ_mini-tutorial_2023%20v2.pdf?attachment=true>
58. <a id="source-58"></a>Toward a Better Understanding of Model Validation Metrics — <https://doi.org/10.1115%2F1.4004223>
59. <a id="source-59"></a>Measures of agreement between computation and experiment: Validation metrics — <https://www.sciencedirect.com/science/article/pii/S0021999106001860>
60. <a id="source-60"></a>Buildings.Fluid.MixingVolumes.Validation — <https://build.openmodelica.org/Documentation/Buildings.Fluid.MixingVolumes.Validation.html>
61. <a id="source-61"></a>Buildings.ThermalZones.ISO13790.Validation.BESTEST.UsersGuide — <https://build.openmodelica.org/Documentation/Buildings%40master.ThermalZones.ISO13790.Validation.BESTEST.UsersGuide.html>
62. <a id="source-62"></a>Modelica Buildings Library — <https://simulationresearch.lbl.gov/modelica/>
63. <a id="source-63"></a>ModelicaTest — <https://build.openmodelica.org/Documentation/ModelicaTest.html>
64. <a id="source-64"></a>Validation | TRNSYS — <https://trnsys.org/validation/>
65. <a id="source-65"></a>TRNSYS primary — Papers and Validation — <https://sel.me.wisc.edu/trnsys/validation/index.html>
66. <a id="source-66"></a>Modeling Fundamentals and Processes - MATLAB & Simulink — <https://www.mathworks.com/help/hydro/fluid-network-modeling-fundamentals.html>
67. <a id="source-67"></a>Simscape Fluids User's Guide — <https://www.mathworks.com/help/pdf_doc/hydro/hydro_ug.pdf>
68. <a id="source-68"></a>Libraries - Help Center — <https://help.modelon.com/latest/reference/library_documentation/>
69. <a id="source-69"></a>Air Conditioning Library - Modelon (JA) — <https://www.modelon.com/ja/support/air-conditioning-library/>
