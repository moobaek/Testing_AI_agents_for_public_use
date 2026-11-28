---
id: L102-webgpt
question_id: L102
domain: dispatch-loading
source: webgpt
title: 출발을 미루는 혼적 정책의 채움·납기 절충
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 모아 싣기와 채워 출발 기준
---
# L102 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a5697-bb6c-83ec-9d18-8d4efd5a37f8](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a5697-bb6c-83ec-9d18-8d4efd5a37f8)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Evidence for release thresholds when consolidating small loads before departure

## Scope, assumptions, and bottom line

I treat a **release threshold** as a rule evaluated at a dispatch decision epoch that decides whether a currently feasible set of waiting freight should leave now or remain available for further consolidation. The project-specific facts in the prompt—30-second simulation ticks, separate freight/tractor/trailer/stop objects, downstream production coupling, OTIF and legal guardrails, paired random seeds, and the concern about open work orders at the horizon—are treated here as **assumptions supplied by the project, not published evidence**.

The literature strongly supports using **time thresholds, quantity thresholds, or a hybrid of the two** as the canonical policy classes. It does **not** support a universal percentage-full rule for regional automotive inbound logistics. The oldest standard references describe time, quantity, and time-and-quantity policies; later renewal-theory and stochastic-control work derives optimal parameters under restrictive assumptions such as Poisson arrivals, one consolidation lane, fixed or structured transport cost, and separable waiting cost. (<https://www.sciencedirect.com/science/article/pii/S0191261502000607>; <https://pubsonline.informs.org/doi/10.1287/trsc.29.3.242>; <https://www.tandfonline.com/doi/abs/10.1080/07408170903462368>)

The most defensible recommendation for TAKT is therefore **not** “dispatch at 80%” or “wait two hours.” It is to expose a tunable pair \((L,H)\), where \(L\) is a trailer-utilization trigger and \(H\) is a maximum freight waiting time, optionally replaced by a state-dependent recurrent rule when the expected value of waiting can be estimated. Historical and simulated studies supply useful sensitivity ranges, but no published empirical threshold specific to modern automotive inbound consolidation was located: **not found**. (<https://www.govinfo.gov/content/pkg/GOVPUB-C13-5700b0cb5221ccee7f69a5ba133561d0/pdf/GOVPUB-C13-5700b0cb5221ccee7f69a5ba133561d0.pdf>; <https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>)

## Operational definition and decision-time information

The observation unit should be **one potential departure of one tractor–trailer combination from the current stop**, not “one truck” in the aggregate. This matters because the trailer contributes cargo capacity, the tractor contributes motive availability and legal/driver feasibility, and the freight contributes the occupied volume/weight and timing obligations. The shipment-consolidation literature defines the basic decision as holding accumulated orders until a time criterion, a quantity/weight criterion, or the earlier of the two is met. (<https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>; <https://www.mdpi.com/2071-1050/9/9/1675>)

For a candidate trailer \(\tau\), let \(V_\tau\) be usable trailer cargo volume in m³ and \(W_\tau\) its admissible payload mass in kg. For freight item \(i\), let \(v_i\) be occupied volume in m³, \(w_i\) mass in kg, \(r_i\) the time it becomes physically ready for loading, and \(B_s\) the set actually on board immediately after stop \(s\). Define departure-volume utilization as

\[
U_s=\frac{\sum_{i\in B_s}v_i}{V_\tau},
\]

a dimensionless fraction whose numerator is **freight volume physically on the trailer** and whose denominator is **usable trailer volume**. The tractor contributes no volume to this denominator. For heterogeneous trailers, system-level utilization should be

\[
U_{\text{sys}}
=\frac{\sum_d\sum_{i\in B_d}v_i}
       {\sum_d V_{\tau(d)}},
\]

where \(d\) indexes departures; this avoids giving a small trailer and a large trailer equal denominator weight merely because both are “one trip.”

Physical feasibility should be recomputed after every pickup or delivery:

\[
\sum_{i\in B_s} v_i \le V_\tau,\qquad
\sum_{i\in B_s} w_i \le W_\tau,
\]

plus any project-specific pallet-position, compatibility, dimensional, axle, dock, route-time, tractor-availability, or driver-rule constraints. This stop-by-stop recheck is a proposed simulation definition, not a claim that the cited consolidation papers model all of those constraints; most of the classical papers use much simpler single-lane capacity models. Higginson’s recurrent model does explicitly reduce the benefit of waiting by the probability that the next order will fit within remaining vehicle capacity, showing that physical capacity belongs inside the release decision rather than being checked only afterward. (<https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>)

At decision time \(t\), a no-lookahead implementation should use only freight with \(r_i\le t\), current onboard freight, current tractor/trailer state, already-known due dates or contractual time windows, and information that the simulator would actually expose at \(t\). Future random arrivals must not be used except through a forecast model trained before the held-out run. The recurrent-decision literature similarly frames the decision around currently accumulated orders, known current weights, remaining capacity, estimated arrival distributions, and remaining permitted holding time. (<https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>)

**Project baseline threshold currently enabled:** **not found** in the supplied public research evidence. It should therefore be recorded explicitly from the simulator configuration before preregistration rather than inferred from these papers.

## Standard policy families, equations, and evidence status

**Time policy — established model class; also described as common practice.** A pure time policy releases all waiting freight at predetermined epochs or after a maximum consolidation interval \(T\). Çetinkaya and Bookbinder describe a time policy as shipping every \(T_0\) periods and derive an optimal consolidation-cycle length under stochastic arrivals; Kang et al. likewise define time-based dispatch as releasing accumulated orders on prespecified dates. (<https://www.sciencedirect.com/science/article/pii/S0191261502000607>; <https://www.mdpi.com/2071-1050/9/9/1675>)

Under the simplest private-carriage approximation with Poisson order arrivals of rate \(\lambda\) orders/time, fixed dispatch cost \(K\) currency/departure, and waiting penalty \(h\) currency/(order·time), an analytically transparent cost-rate approximation is

\[
C_T(T)=\frac{K}{T}+\frac{h\lambda T}{2}.
\]

The first term is dispatch cost per unit time; the second follows from mean waiting time \(T/2\) under a regular cycle. The continuous optimum is

\[
T^*=\sqrt{\frac{2K}{h\lambda}}.
\]

This square-root result is a simplified renewal/EOQ-style derivation consistent with the classical consolidation framework, not a universal empirical threshold. The underlying literature explicitly warns that release timing depends on arrival rates, service restrictions, and the carrier cost structure. (<https://www.sciencedirect.com/science/article/pii/S0191261502000607>; <https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>)

**Quantity policy — established model class; also described as common practice.** Let

\[
Q(t)=\sum_{i:r_i\le t,\;i\text{ waiting}} q_i,
\]

where \(q_i\) must be declared as one specific unit—kg, m³, pallet positions, or order count. Dispatch when \(Q(t)\ge Q^*\). The literature uses weight, volume, or order count; Kang et al. define an integer dispatch quantity \(q\), and their Poisson model has expected dispatch-cycle length \(q/\lambda\). (<https://www.mdpi.com/2071-1050/9/9/1675>; <https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>)

In the simplest fixed-cost private-carriage form,

\[
C_Q(q)\approx \frac{K\lambda}{q}+\frac{h(q-1)}{2},
\]

so the continuous approximation is

\[
q^*\approx \sqrt{\frac{2K\lambda}{h}}.
\]

Again, \(q^*\) has the units used for the quantity state; if the model is based on orders, it is orders, and if an analogous weight-flow formulation is used it becomes weight. Higginson and Bookbinder describe this family as an economic shipment quantity/weight model and emphasize that vehicle capacity caps the realizable target. (<https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>)

**Hybrid time-and-quantity policy — established model class; common operational form.** Define \(L\in(0,1]\) as a utilization target and \(H>0\) as maximum age of the oldest waiting eligible shipment. A practical release rule is

\[
\text{release at }t
\quad\Longleftrightarrow\quad
U(t)\ge L
\;\;\lor\;\;
t-\min_{i\in W(t)}r_i\ge H,
\]

subject to complete trip feasibility. Here \(W(t)\) is the waiting eligible freight set. The standard literature defines the hybrid policy as dispatching when either the quantity threshold or time threshold is reached first. (<https://www.mdpi.com/2071-1050/9/9/1675>; <https://www.tandfonline.com/doi/abs/10.1080/07408170903462368>)

Mutlu, Çetinkaya and Bookbinder derive an exact long-run cost model for stochastic time-and-quantity consolidation. Under their assumptions, the optimal quantity policy has lower cost than the optimal time or hybrid policies, while hybrid policies can materially improve maximum waiting-time performance relative to quantity-only policies at a small cost increase. That ranking is an **established mathematical result only for their stated model**, not evidence that quantity-only release is generally best in a multi-stop production network. (<https://www.tandfonline.com/doi/abs/10.1080/07408170903462368>; <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2695550>)

**Recurrent/state-dependent dispatch — established stochastic-control approach, but less simple operationally.** Higginson and Bookbinder’s Markov-decision formulation treats release as a repeated dispatch-versus-hold choice; for private carriage the optimal policy has control-limit structure under their model. Their later recurrent heuristic compares the expected holding penalty from waiting for another order with expected transport savings, adjusted for the probability that the extra order will fit. (<https://pubsonline.informs.org/doi/10.1287/trsc.29.3.242>; <https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>)

A compact form of that logic is

\[
\text{hold if}\quad
E[\Delta C_{\text{wait}}\mid S_t]
<
E[\Delta C_{\text{transport saving}}\mid S_t],
\]

where \(S_t\) is the information state at time \(t\). This is particularly relevant to TAKT because a single fixed fill percentage cannot encode imminent downstream shortage, a near-due work order, tractor scarcity, or route feasibility. The literature itself notes that a recurrent rule should still be bounded by a maximum-time or minimum-quantity guideline because waiting only for another stochastic arrival can otherwise create long delays. (<https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>)

## Numerical evidence, transferability, and claims that should not be generalized

The clearest historical numerical \((L,H)\) study I found is a U.S. National Bureau of Standards/NIST analysis of inland marine-container consolidation. It defined \(L\) as target load factor and \(H\) as maximum holding time. Its nominal case used \(L=0.90\) and \(H=4\) days; its sensitivity study varied \(L\) from **0.85 to 0.95** and \(H\) from **3 to 5 days**. Across seven tested policies, the reported performance index changed by roughly **1.5%–2.5%**, and the model was more sensitive to load factor than to holding time. (<https://www.govinfo.gov/content/pkg/GOVPUB-C13-5700b0cb5221ccee7f69a5ba133561d0/pdf/GOVPUB-C13-5700b0cb5221ccee7f69a5ba133561d0.pdf>)

Those values are **not transferable as automotive thresholds**. The study concerned historical marine-container flows and location/consolidation-center economics, and its own text calls the sensitivity analyses illustrative; its nominal 90%/4-day settings reflected the information and impressions available to that study. (<https://www.govinfo.gov/content/pkg/GOVPUB-C13-5700b0cb5221ccee7f69a5ba133561d0/pdf/GOVPUB-C13-5700b0cb5221ccee7f69a5ba133561d0.pdf>)

A recurrent freight-consolidation simulation used order-arrival rates from **3 to 8 orders/day**, with economic shipment weights from **24,495 to 40,000 lb** under the tested common-carrier cases; an example used a **3-day** maximum holding time. The authors found that their more sophisticated recurrent policy reduced cost relative to simply shipping the economic shipment weight but increased mean order delay, and often did not significantly outperform the simpler minimum-cost-weight rule. (<https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>)

That result is important because it is evidence against overengineering: a state-dependent rule may add little when load build-up is either obviously fast enough to reach capacity or obviously too slow before the maximum wait expires. (<https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>)

A frequently repeated “dispatch within 24 hours if at least 50% full” type rule appears in the recurrent-decision article only as an **illustrative example of a predetermined criterion**, not as an empirically validated industry standard. It therefore should not be imported into TAKT as evidence for a 50% threshold. (<https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>)

Kang et al.’s computational study used **1,024 synthetic factorial instances**, with fixed dispatch cost \(F_D\) in **5, 10, 20, 40 cost units**, holding cost \(h\) in **1, 2, 4, 8 cost units per unit-time**, and cancellation costs in **2, 4, 8, 16 cost units**. Their results show parameter sensitivity and demonstrate that higher fixed dispatch cost tends to increase optimal shipment quantity, but these are **synthetic cost parameters, not empirical release percentages**. (<https://www.mdpi.com/2071-1050/9/9/1675>)

Accordingly, the evidence status is:

| Claim | Status | Interpretation |
|---|---|---|
| Time-, quantity-, and hybrid release policies are standard consolidation policy families | **Established / common practice** | Repeated across the classic and modern literature. (<https://www.sciencedirect.com/science/article/pii/S0191261502000607>; <https://www.mdpi.com/2071-1050/9/9/1675>) |
| Quantity-only can minimize cost relative to time/hybrid under Poisson/private-carriage-type assumptions | **Established but conditional** | Mathematical result under specified stochastic/cost assumptions, not universal. (<https://www.tandfonline.com/doi/abs/10.1080/07408170903462368>) |
| Hybrid release improves waiting-time control versus pure quantity release | **Established but conditional** | Supported analytically/numerically in the cited models. (<https://www.tandfonline.com/doi/abs/10.1080/07408170903462368>) |
| 85–95% fill and 3–5 days are defensible general thresholds | **Not established / should be disputed as a general claim** | These are historical sensitivity values from one marine-container model. (<https://www.govinfo.gov/content/pkg/GOVPUB-C13-5700b0cb5221ccee7f69a5ba133561d0/pdf/GOVPUB-C13-5700b0cb5221ccee7f69a5ba133561d0.pdf>) |
| A universal empirical automotive-inbound fill threshold exists | **not found** | No suitable published threshold was located in the searched literature. |
| A universal “50% full / 24 h” rule is established practice | **not established** | Located only as an example, not validated benchmark. (<https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>) |

## Public validation material and its limitations

A public real-world dataset that simultaneously contains **shipment arrival/ready timestamps at a consolidation point, shipment-level physical quantities, a manifest linking those shipments to the outbound trip, and actual outbound departure times** would be ideal. I did not locate a dataset satisfying all four requirements: **not found**.

The **Cargo 2000 Freight Tracking and Tracing** dataset at UCI is the closest event-history source located. It contains **3,942 process instances**, transport-leg identifiers, planned and effective freight-check-in events, and planned and effective departure/arrival events in minutes; airport identifiers are masked. It is distributed under **CC BY 4.0**, which permits sharing and adaptation with attribution. (<https://archive.ics.uci.edu/dataset/382/cargo%2B2000%2Bfreight%2Btracking%2Band%2Btracing>)

Its limitation for this question is decisive: the published schema provides event timing and leg linkage but does not expose a trailer-like usable-volume denominator or a manifest of individual freight volumes that can be summed to reconstruct a truck fill threshold. It can validate timing/process logic but not the proposed volume-utilization release rule directly. (<https://archive.ics.uci.edu/dataset/382/cargo%2B2000%2Bfreight%2Btracking%2Band%2Btracing>)

The **Amazon Last Mile Routing Research Challenge** dataset contains **9,184 historical routes from 2018**, with route departure time, vehicle volumetric capacity in cm³, package dimensions in cm, stop assignments, and observed stop sequences. The training/evaluation split is **6,112 / 3,072 routes**. (<https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173>)

It is particularly useful as a **volume-denominator and route-manifest proxy** because packages are linked to stops/routes, vehicle capacity is provided, and the route departure time is actual historical departure time. Its AWS distribution is licensed under **Creative Commons Attribution-NonCommercial 4.0**. (<https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173>; <https://registry.opendata.aws/amazon-last-mile-challenges/>)

However, every package is acquired at the station and the public fields do **not** provide package arrival/ready timestamps before that departure. Consequently, one cannot infer how long each package waited for consolidation or reconstruct the counterfactual decision “could we have left earlier?” from this dataset. It is therefore not valid evidence for calibrating \(H\), although it can test capacity accounting and route-level volume utilization. (<https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173>)

Public material with both actual shipment-ready arrivals and actual trip departures **plus linkable trailer/vehicle capacity and shipment volumes:** **not found**. Public real-world automotive-inbound manifests with those fields and a reproducibility-compatible license: **not found**.

## Reproducible comparison for TAKT

Because no suitable paired public real-world dataset was found, the comparison below is explicitly a **synthetic worked example**, designed to be executable in the simulator and to prevent denominator or lookahead mistakes.

Assume one trailer with \(V_\tau=10\) m³ and sufficient weight capacity. The tractor is available and legal in every synthetic departure, so tractor constraints do not drive these particular results. All shipment volumes and ready times are known only when their ready time occurs. Baseline = **depart immediately whenever at least one waiting shipment is feasible**. Candidate = hybrid \((L,H)=(0.60,2\text{ h})\): depart when current feasible waiting volume reaches 6 m³ or the oldest waiting shipment reaches 2 h, whichever occurs first.

For the calibration case, the freight stream is:

| Shipment | Ready time h | Volume m³ |
|---|---:|---:|
| A | 0.0 | 2 |
| B | 0.5 | 2 |
| C | 1.0 | 2 |
| D | 1.3 | 3 |
| E | 2.6 | 1 |
| F | 4.0 | 4 |
| G | 4.5 | 2 |

The baseline makes seven departures and uses \(16/(7\times10)=0.2286\), or **22.86% system volume utilization**. The hybrid rule departs A–C at 1.0 h with 6 m³, D–E at 3.3 h because D reaches the 2 h wait cap, and F–G at 4.5 h with 6 m³. Its system utilization is \(16/(3\times10)=0.5333\), or **53.33%**.

Shipment delay is

\[
D_i=t_i^{\text{depart}}-r_i,
\]

in hours per shipment. Use the **nearest-rank empirical quantile**

\[
Q_p=D_{(\lceil pN\rceil)},
\]

where \(D_{(k)}\) is the \(k\)-th smallest of the \(N\) shipment delays; the denominator is shipments, not cubic metres. For the calibration hybrid, the seven delays are \(1,0.5,0,2,0.7,0.5,0\) h, giving \(Q_{0.50}=0.5\) h and \(Q_{0.90}=2.0\) h. Baseline delay quantiles are zero because every shipment leaves immediately in this synthetic baseline.

Now freeze the policy and test a held-out stream without retuning:

| Shipment | Ready time h | Volume m³ |
|---|---:|---:|
| H | 0.0 | 3 |
| I | 1.0 | 3 |
| J | 4.0 | 2 |
| K | 5.0 | 2 |
| L | 6.0 | 2 |

The baseline makes five departures, so utilization is \(12/(5\times10)=24.0\%\). The frozen hybrid makes two departures, at 1 h and 6 h, so utilization is \(12/(2\times10)=60.0\%\). Shipment delays are \(1,0,2,1,0\) h, so nearest-rank \(Q_{0.50}=1\) h and \(Q_{0.90}=2\) h.

For the actual simulator, the comparison should be paired on identical random seeds as assumed by the project and should rerun the **same trip-feasibility test after every stop** under both arms. Neither arm may be allowed a different trailer-volume denominator or a more permissive tractor/legal test.

Horizon censoring should not be handled by silently assigning zero tardiness or zero delay to freight still open at the horizon. A reproducible primary rule is: admit shipments whose ready time is \(\le H_{\text{eval}}\), stop admitting new freight at \(H_{\text{eval}}\), then **drain the system until all admitted shipments have departed/delivered** and compute their full delays. Separately report how many were still open at \(H_{\text{eval}}\). If drain-down is impossible, treat those observations as right-censored and do not include them as zero-delay observations.

The proposed release method is falsified on the held-out cases if the preregistered utilization gain disappears or reverses, if its high delay quantiles exceed the preregistered service bound, if OTIF deteriorates beyond the allowed margin, or if it introduces any new physical/legal infeasibility or blocked work order. A particularly diagnostic failure is a sparse-arrival regime in which the hybrid policy reaches \(H\) on nearly every departure: then it adds waiting without consolidating freight. That is exactly the regime the recurrent literature identifies as one where sophisticated threshold logic can offer little advantage. (<https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1>)

## Recommendations and source mapping

| Recommendation | Evidence status | Supporting source URLs |
|---|---|---|
| Implement release as a tunable time, quantity, or hybrid policy rather than one hard-coded “fullness” number. | Established policy classes / common practice | https://www.sciencedirect.com/science/article/pii/S0191261502000607 ; https://www.mdpi.com/2071-1050/9/9/1675 ; https://www.tandfonline.com/doi/abs/10.1080/07408170903462368 |
| Prefer a hybrid \((L,H)\) as the initial TAKT test because it combines utilization incentive with an explicit maximum-wait guardrail. | Established method; transfer to TAKT is a recommendation | https://www.mdpi.com/2071-1050/9/9/1675 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2695550 |
| Keep \(L\) and \(H\) adjustable and tune them on calibration seeds rather than importing 85–95% or 3–5 day values. | Strong recommendation; historical values are context-specific | https://www.govinfo.gov/content/pkg/GOVPUB-C13-5700b0cb5221ccee7f69a5ba133561d0/pdf/GOVPUB-C13-5700b0cb5221ccee7f69a5ba133561d0.pdf |
| Do not treat “50% full / 24 h” as an empirical industry standard. | Claim not established; located only as illustrative policy | https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1 |
| Add a state-dependent recurrent rule later if downstream urgency and expected next-arrival value can be estimated reliably. | Established stochastic-control approach; application to TAKT is a recommendation | https://pubsonline.informs.org/doi/10.1287/trsc.29.3.242 ; https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1 |
| Recompute capacity/feasibility after every pickup and delivery and distinguish trailer capacity, tractor/legal state, and freight state. | Project-method recommendation; classical literature supports explicit vehicle-capacity conditioning but not the full TAKT state model | https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1 |
| Define utilization as loaded freight volume divided by usable trailer volume, and never use tractor count as the volume denominator. | Metric-definition recommendation; Amazon data demonstrate separate package dimensions and vehicle volumetric capacity fields | https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 |
| Use Amazon Last Mile only as a route/volume/departure proxy, not to calibrate waiting thresholds, because package-ready arrival times are absent. | Established limitation from published schema | https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 ; https://registry.opendata.aws/amazon-last-mile-challenges/ |
| Use Cargo 2000 for event-timing/process validation, not direct volume-threshold calibration. | Established limitation from published schema | https://archive.ics.uci.edu/dataset/382/cargo%2B2000%2Bfreight%2Btracking%2Band%2Btracing |
| Treat a public real-world dataset linking arrival/ready manifests, shipment volumes, vehicle capacity, and actual departures as **not found** until one is located and license-checked. | Evidence gap | Searches identified the UCI Cargo 2000 and Amazon datasets above, neither of which contains all required fields. |
| Evaluate with a frozen held-out policy, identical feasibility rules, system volume utilization, shipment-level delay quantiles, explicit censoring/drain-down, OTIF and legality guardrails. | Reproducibility recommendation grounded in the service/cost trade-off literature; exact protocol is project-specific | https://www.sciencedirect.com/science/article/pii/S0191261502000607 ; https://go.gale.com/ps/i.do?asid=2bd500a9&id=GALE%7CA18253917&it=r&p=AONE&u=googlescholar&v=2.1 ; https://www.sciencedirect.com/science/article/abs/pii/S0167637713001545 |
