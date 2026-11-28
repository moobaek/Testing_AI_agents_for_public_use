---
id: Q03-webgpt
question_id: Q03
domain: logistics
source: webgpt
title: 섞이는 재고에서 흐름 잇기 — 어느 입고가 어느 완성으로 갔는지 배분하는 방법
origin: 계측(v1306) T1 — 공장 재고가 품목별 숫자 하나라 로트를 ID 로 못 잇고, 실제 증감 순서에 따른 수량 배분으로 잇기로 함
---
# Q03 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1bbb-537c-83ec-b33c-30bea7fdd892](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1bbb-537c-83ec-b33c-30bea7fdd892)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Attributing pooled plant stock to inbound deliveries: standard conventions, auditability, and causal limits

## Bottom line

For a simulator in which inventory is only a scalar balance for each `(plant, item)`, there is **no uniquely recoverable physical genealogy after the fact**. Once two deliveries have entered the same undifferentiated stock state, the simulator has discarded the information needed to know which physical units were consumed by a later batch. Any retrospective link from delivery \(d\) to consumption event \(c\) must therefore be either a **planning/bookkeeping convention**—FIFO, LIFO, proportional mixing, pegging, etc.—or the result of an explicit **counterfactual causal experiment**. These are different questions and should not be reported interchangeably. GS1 EPCIS makes exactly this distinction visible at the data-model level: a `TransformationEvent` may establish that any input could have contributed to any output, but EPCIS does not prescribe a fractional input-to-output allocation matrix. (<https://ref.gs1.org/standards/epcis/2.0.1/>) GS1 EPCIS 2.0.1, §7.4.5: https://ref.gs1.org/standards/epcis/2.0.1/

For your simulator, the strongest design is therefore to keep **two separate products**. The first is an auditable *quantity genealogy* reconstructed under named conventions such as FIFO or proportional allocation. The second is a *causal-value analysis* based on interventions such as “remove delivery \(d\), hold everything else including exogenous randomness fixed,” with Shapley values used only when you want an additive allocation of interaction effects among complementary deliveries. Shapley’s method is a cooperative-game allocation rule over coalition values; it is not itself evidence that a delivery physically supplied a particular batch. Shapley’s original definition is Lloyd S. Shapley, 1953, “A Value for n-Person Games,” *Contributions to the Theory of Games, Vol. II*, pp. 307–318. (<https://www.degruyterbrill.com/document/doi/10.1515/9781400881970-018/html>) https://doi.org/10.1515/9781400881970-018

A useful terminology for your reports is therefore: **“bookkeeping-attributed quantity”** for FIFO/LIFO/proportional/pegging links; **“recorded transformation relationship”** for EPCIS/ISA-95-style genealogy; and **“counterfactual marginal value”** for a re-simulation result. A bookkeeping attribution can answer “under convention X, which inbound quantities are assigned to this batch?” It cannot answer “would the batch have been late without this delivery?” without an intervention. Conversely, a causal experiment can show that removing a delivery changes stoppage or tardiness, but it need not tell you which physical units of that delivery were consumed.

## Pegging and industrial lot genealogy

**Established: MRP/APS pegging is a supply-to-requirement planning relationship, not necessarily physical consumption genealogy.** SAP defines pegging in APO/PP-DS as assigning suitable receipts and stock to requirements and using those links across BOM levels. Dynamic pegging is recalculated as the planning situation changes; fixed pegging preserves an assignment. SAP explicitly says that dynamic pegging can link one requirement to several receipts and one receipt to several requirements, and that dynamic pegging is not batch-specific. (<https://help.sap.com/docs/PRODUCT_ID/c95f1f0dcd9549628efa8d7d653da63e/02e4ab50135e0c0be10000000a423f68.html?locale=en-US&state=PRODUCTION&version=7.0.4>; <https://help.sap.com/saphelp_snc70/helpdata/en/de/d70f3a57b38c0fe10000000a11402f/content.htm?no_cache=true>) SAP, “Pegging” and “Dynamic Pegging”: https://help.sap.com/docs/PRODUCT_ID/c95f1f0dcd9549628efa8d7d653da63e/02e4ab50135e0c0be10000000a423f68.html and https://help.sap.com/saphelp_snc70/helpdata/en/de/d70f3a57b38c0fe10000000a11402f/content.htm

SAP’s distinction is particularly relevant to your reconstruction. With **dynamic pegging**, a receipt-to-demand link is a current planning assignment and may change after a planning action. With **fixed pegging**, the link is retained through planning changes. SAP nevertheless warns that fixed pegging is not automatically identical to the execution-system batch assignment: for example, an R/3 batch determination does not automatically become fixed pegging in APO, and an APO fixed pegging relationship to batch stock does not automatically create an R/3 batch assignment. That is strong evidence against treating “pegged to” as synonymous with “physically consumed by.” (<https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175143205/a262af505f369e04e10000000a441470.html>) SAP, “Fixed Pegging”: https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175143205/a262af505f369e04e10000000a441470.html

Other APS systems reinforce the point that pegging is an allocation mechanism. Oracle Supply Chain Planning defines pegging as linking supply with demand, and its current documentation includes **FIFO pegging**, in which demands and supplies are sorted according to planning rules and linked day by day; reservations override normal FIFO ordering. Oracle also exposes a `peggedQuantity`, explicitly the amount of supply allocated to a demand. (<https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/how-fifo-pegging-is-used-in-supply-chain-planning.html>; <https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/fabsm/bo_oraScmCorePlanningCommon_Pegging.html>) Oracle, “How FIFO Pegging Is Used in Supply Chain Planning”: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/how-fifo-pegging-is-used-in-supply-chain-planning.html

Thus, for your post-processing, **a FIFO allocation is reasonably analogous to an APS pegging policy**, but it is still a planning/bookkeeping statement. It does not retroactively manufacture lot identity that the simulator did not model.

**Established: GS1 EPCIS supports transformation genealogy without requiring a one-to-one physical mapping.** EPCIS 2.0.1 §7.4.5 defines a `TransformationEvent` with `inputEPCList`, `inputQuantityList`, `outputEPCList`, and `outputQuantityList`. Its retrospective semantics say that any listed input may have contributed to each listed output; a common `transformationID` can connect inputs and outputs spread across multiple events. (<https://ref.gs1.org/standards/epcis/2.0.1/>) GS1 EPCIS 2.0.1, §7.4.5: https://ref.gs1.org/standards/epcis/2.0.1/

That semantics is highly suitable for mixed or bulk material because it can honestly represent **many-to-many possible contribution**. It does **not**, however, say that input A contributed 37% and input B 63% to output C. Such fractions would have to come from physical measurement, a process model, or your chosen allocation convention. EPCIS’s own field definitions are unordered input/output lists, not a matrix \(a_{ij}\) of input-output contributions. (<https://ref.gs1.org/standards/epcis/2.0.1/>)

GS1’s broader Global Traceability Standard treats receiving, transforming, packing, shipping, and transporting as Critical Tracking Events and the associated “who, what, where, when, why” information as Key Data Elements. It also requires organizations to maintain traceability links through internal transformations, but it does not prescribe FIFO, LIFO, or proportional assignment as a universal transformation rule. (<https://ref.gs1.org/standards/global-traceability/2.0.0/>; <https://ref.gs1.org/standards/global-traceability-compliance/>) GS1 Global Traceability Standard 2.0: https://ref.gs1.org/standards/global-traceability/2.0.0/

**Established, but current exact clauses are partly paywalled: ISA-95 models material definitions, lots, sublots, requirements, and actuals.** ISA’s official description says ANSI/ISA-95 Part 4 defines object models and attributes for manufacturing-operations-management integration. An OPC Foundation companion specification derived from ISA-95 Part 4 shows that both a `Material Requirement` and a `Material Actual` may reference a material class, material definition, material lot, or material sublot. (<https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard>; <https://reference.opcfoundation.org/specs/OPC-10031-4/4>) ISA: https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard ; OPC UA ISA-95 Part 4 companion specification: https://reference.opcfoundation.org/specs/OPC-10031-4/4

For the current ANSI/ISA-95.00.02-2018 and ANSI/ISA-95.00.04-2018 normative text, a freely accessible official clause defining the full lot/sublot object structure was **not found**. An older public draft hosted by NIST contains a “Material sublot” clause stating that a separately identifiable quantity can have a sublot with location and quantity and that sublots may be nested, but that draft is not the current normative standard and should not be cited as a current requirement. (<https://xml.coverpages.org/ISA95Part1-Draft14-NIST.pdf>) For current-standard scope, use the ISA page above; current exact normative lot/sublot clause text: **not found publicly**.

The practical implication is that ISA-95 gives you a natural vocabulary if you decide to add explicit synthetic lots or sublots to your instrumentation, while EPCIS gives you a natural event vocabulary for transformations. Neither standard can reconstruct physical identity that your current state representation never retained.

## FIFO, LIFO, proportional mixing, and mass balance

There are three useful retrospective quantity-allocation families for your state model. They should be treated as **alternative hypotheses about how pooled stock is attributed**, not as competing discoveries of a hidden ground truth.

Let \(q_d\) be the amount introduced by delivery \(d\), \(x_c\) the quantity removed by a consumption event \(c\), and \(a_{dc}\ge 0\) the quantity of delivery \(d\) allocated to consumption \(c\). Ignoring transformations for the moment, an auditable allocation should satisfy

\[
\sum_d a_{dc}=x_c \quad\text{for every consumption }c,
\]

and

\[
\sum_c a_{dc}+r_d=q_d
\]

for each delivery \(d\), where \(r_d\) is its attributed closing residual.

**FIFO** consumes the oldest remaining positive layer first. If deliveries are sorted by the simulator’s total event order, each decrement is allocated against the earliest layers with residual quantity. This is a standard inventory/planning convention: Oracle explicitly implements FIFO pegging; IAS 2 also permits FIFO as an inventory *cost-flow* formula. (<https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/how-fifo-pegging-is-used-in-supply-chain-planning.html>; <https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/>) Oracle URL above; IFRS Foundation, IAS 2: https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/

The IAS 2 reference needs a sharp caveat. IAS 2 concerns **cost assignment**, not material genealogy. The IFRS Foundation states that interchangeable inventories use FIFO or weighted-average cost formulas, while specific identification applies to non-interchangeable inventory. Therefore IAS 2 is evidence that FIFO is an established *accounting cost-flow convention*, not evidence that an automotive traceability standard requires FIFO physical attribution. (<https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/>) The corresponding claim “traceability standards generally mandate FIFO for pooled stock” is **not found**.

**LIFO** allocates the most recent remaining layer first. LIFO can be useful as a sensitivity or worst-case alternative when the physical store could behave in a last-in-first-out manner, but it is not an IFRS inventory-cost formula: the IASB eliminated LIFO from IAS 2. (<https://www.ifrs.org/content/dam/ifrs/news/updates/iasb/2003/feb03.pdf>) IFRS Foundation, IASB February 2003 meeting summary: https://www.ifrs.org/content/dam/ifrs/news/updates/iasb/2003/feb03.pdf

LIFO is nevertheless physically meaningful in some bulk-storage geometries. Comba, Belforte, Dabbene and Gay’s peer-reviewed bulk-traceability work models different storage/processing compartments according to their physical flow behaviour, including uniform mixing and FIFO; subsequent granular-flow work also observes that storage geometry can produce approximately FIFO-like or LIFO-like regimes. The important principle is that the rule should follow a physical model when one exists, rather than being inferred from the word “traceability.” Lorenzo Comba, Gustavo Belforte, Fabrizio Dabbene and Paolo Gay, 2013, “Methods for traceability in food production processes involving bulk products,” *Biosystems Engineering* 116(1), 51–63, DOI 10.1016/j.biosystemseng.2013.06.006. (<https://www.sciencedirect.com/science/article/pii/S1537511013000949>; <https://iris.polito.it/retrieve/handle/11583/2515884/e384c42e-ac12-d4b2-e053-9f05fe0a1d67/122-J45_pre-print.pdf>) https://doi.org/10.1016/j.biosystemseng.2013.06.006

**Proportional mixing** assumes that the current pool is perfectly homogeneous. If immediately before an issue the attributed residual stock consists of \(s_d\) units from each provenance \(d\), with \(S=\sum_d s_d\), then for a withdrawal \(x_c\),

\[
a_{dc}=x_c\,\frac{s_d}{S}.
\]

Residual provenance is then updated to \(s_d-a_{dc}\). This is a coherent mathematical model of *uniform mixing*. Comba et al. explicitly distinguish uniform-mixing compartments from FIFO compartments and model the propagation of source-lot composition through bulk processes. (<https://www.sciencedirect.com/science/article/pii/S1537511013000949>; <https://iris.polito.it/bitstream/11583/2515884/2/122-J45_pre-print.pdf>)

That proportional rule must **not** be conflated with the standardized “mass balance” chain-of-custody model. ISO 22095:2020 establishes generic chain-of-custody terminology and models, while ISO 22095-2:2026 specifically covers mass-balance systems, including system boundaries, conversion factors, rolling-average percentage methods, credit methods, attribution rules, and claims. ISO describes mass balance as a system in which specified characteristics can be attributed while physical materials may be mixed. (<https://www.iso.org/standard/84427.html>; <https://www.iso.org/standard/72532.html>; <https://www.iso.org/cms/live/live/en/sites/isoorg/contents/news/2026/03/new-iso-standards-bring-clarity.html>) ISO 22095-2:2026: https://www.iso.org/standard/84427.html ; ISO 22095:2020: https://www.iso.org/standard/72532.html

Thus an ISO-style **mass-balance chain of custody is accounting for specified characteristics within defined boundaries**, not necessarily a physical assertion that every output contains the same source proportions as the instantaneous tank or warehouse inventory. ISO 22095-2 explicitly supports methods such as rolling averages and credits, which proves that “mass balance” is broader than perfect-mixing physics. (<https://www.iso.org/standard/84427.html>; <https://www.iso.org/cms/live/live/en/sites/isoorg/contents/news/2026/03/new-iso-standards-bring-clarity.html>) Calling your formula \(a_{dc}=x_c s_d/S\) “proportional mixing” or “uniform-mixing allocation” is therefore more precise than calling it “the ISO mass-balance rule.”

### Illustrative example: same observed run, different genealogy

Suppose a plant begins with 5 units of opening stock, then receives delivery D1 = 10 units and D2 = 10 units. After D2 arrives, batch B1 consumes 12 units. The simulated batch start, completion time, work-order completion, and lateness are already fixed by the original run; a post-hoc allocation does not change any of those observations.

Under FIFO, B1 receives 5 units from opening stock and 7 from D1. Under LIFO, B1 receives 10 from D2 and 2 from D1. Under perfect proportional mixing, the pre-withdrawal pool is 25 units, so B1 receives \(12\times5/25=2.4\) opening units, \(4.8\) from D1, and \(4.8\) from D2.

These three genealogies create very different statements such as “D2 fed B1,” but **all three are compatible with the identical scalar-stock trajectory**. That is precisely why allocation convention must be stored with the result and why links from a delivery to an observed late work order must not be described as causal merely because the delivery was allocated to a batch.

Opening stock should be represented as a synthetic provenance node such as `OPENING_STOCK(plant,item)` rather than silently attached to the first delivery. Otherwise the conservation equations will either fail or falsely credit later arrivals for material already present.

## Object-centric event logs and merge/split structure

Object-centric process mining is a good representation layer for your problem because traditional one-case event logs suffer from **convergence** and **divergence** when one event belongs to multiple business objects or multiple instances of an activity coexist under one case. Wil van der Aalst’s 2019 paper develops object-centric process mining specifically to avoid distortions caused by flattening many-to-many event data into a single case notion. Wil M. P. van der Aalst, 2019, “Object-Centric Process Mining: Dealing With Divergence and Convergence in Event Data,” *17th International Conference on Software Engineering and Formal Methods (SEFM 2019)*, LNCS 11724, pp. 3–25. (<https://publications.rwth-aachen.de/record/780663>) https://doi.org/10.1007/978-3-030-30446-1_1

OCEL 2.0 formalizes events, objects, event attributes, time-varying object attributes, qualified event-to-object relations \(E2O\), and qualified object-to-object relations \(O2O\). Its formal definition represents \(E2O\) as triples of event, qualifier, and object and \(O2O\) similarly as source object, qualifier, and target object. (<https://www.ocel-standard.org/2.0/ocel20_specification.pdf>) Berti et al., *OCEL 2.0 Specification*, 2023/2024: https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; preprint metadata: (<https://arxiv.org/abs/2403.01975>)

For your simulator, an OCEL representation could therefore make a batch-start event simultaneously related to a `production_batch`, a `work_order`, the relevant `plant`, and multiple `material_item` or synthetic `delivery_provenance` objects. A transfer event can link source and destination stock objects; a transformation can involve several inputs and outputs without duplicating the event into separate “cases.” This is exactly the structural advantage object-centric logging was designed to provide. (<https://www.ocel-standard.org/2.0/ocel20_specification.pdf>; <https://vdaalst.com/publications/p1056.pdf>)

But **OCEL does not solve the allocation problem by itself**. In the OCEL 2.0 base model, the relationship is an event/object relation plus a qualifier; there is no normative material-conservation field or fractional contribution field attached to \(E2O\). Quantities can be represented as event or object attributes, but the rule saying “delivery D contributed 4.8 units to batch B” is your application semantics, not an OCEL theorem. (<https://www.ocel-standard.org/2.0/ocel20_specification.pdf>)

Accordingly, OCEL should be viewed as your **event/object graph substrate**, while FIFO, proportional allocation, or counterfactual results are additional analysis layers. This separation is useful because it prevents “related in the log” from being interpreted as “caused.”

## Bookkeeping attribution versus causal value

A bookkeeping convention holds the observed run fixed and assigns quantities within it. A causal question asks what the outcome would have been under a specified intervention. The structural-model tradition defines causality through comparisons across counterfactual worlds under explicit interventions, not through observational association alone. Joseph Y. Halpern and Judea Pearl, 2005, “Causes and Explanations: A Structural-Model Approach. Part I: Causes,” *British Journal for the Philosophy of Science* 56(4), 843–887. (<https://www.journals.uchicago.edu/doi/pdf/10.1093/bjps/axi147?download=true>; <https://ftp.cs.ucla.edu/pub/stat_ser/r266-part1.pdf>) https://doi.org/10.1093/bjps/axi147

For your run, let \(C(\pi,U)\) denote the evaluation ledger under policy \(\pi\) and exogenous randomness \(U\). A clean **fixed-policy remove-delivery value** for delivery \(d\) is

\[
V_d^{\text{remove}}
=
C\!\left(\operatorname{do}(D_d=0),\pi,U\right)
-
C\!\left(\text{base},\pi,U\right).
\]

With this sign convention, positive \(V_d\) means that having the delivery reduces cost. Because your policies are already evaluated with paired seeds, holding the exogenous randomness \(U\) matched across the factual and counterfactual run is a natural design choice. The important causal requirement is not the word “remove” but that the intervention be precisely specified.

“Remove the delivery,” “delay it by 60 ticks,” and “hold the truck at its origin” are **different estimands**. Removing the receipt changes quantity and perhaps future vehicle state; delaying it changes arrival time; holding a dispatch may change downstream truck availability and subsequent routing. Those interventions can produce different marginal values even for the same nominal delivery.

Policy adaptation also changes the causal question. If the baseline policy is kept fixed,

\[
V_d^{\text{fixed-policy}}
=
C_{-d}(\pi)-C(\pi),
\]

measures the impact of losing \(d\) under the current controller. If the controller is allowed to re-optimize,

\[
V_d^{\text{reopt}}
=
C_{-d}(\pi^*_{-d})-C(\pi^*),
\]

measures something closer to the system’s value of the delivery **after optimal or permitted adaptation**. The two should not be mixed in one table.

Complementary components make one-at-a-time removal values non-additive. This is intrinsic to an assembly system in which a batch starts only if all required items are simultaneously available. A Shapley allocation is one principled way to divide that interaction value. Given a set \(N\) of candidate deliveries and a coalition-value function \(v(S)\), the Shapley value for delivery \(i\) is

\[
\phi_i(v)=
\sum_{S\subseteq N\setminus\{i\}}
\frac{|S|!(|N|-|S|-1)!}{|N|!}
\left[v(S\cup\{i\})-v(S)\right].
\]

It averages \(i\)'s incremental contribution over all orders in which deliveries could join a coalition and satisfies the efficiency property that the Shapley allocations sum to the grand-coalition value under the standard cooperative-game setup. This is Shapley’s 1953 result. (<https://www.degruyterbrill.com/document/doi/10.1515/9781400881970-018/html>)

### Illustrative complementarity example

Suppose one production batch requires exactly one unit of A and one unit of B and avoiding its stoppage is worth 10 cost units. Delivery A alone has value 0 because B is missing; B alone also has value 0; together they have value 10:

\[
v(\varnothing)=0,\qquad
v(\{A\})=0,\qquad
v(\{B\})=0,\qquad
v(\{A,B\})=10.
\]

The Shapley values are \(\phi_A=\phi_B=5\). By contrast, a leave-one-out calculation from the full system says removing A loses 10 and removing B loses 10; summing those marginal losses gives 20 even though the joint benefit is only 10. This is not an error: it is an interaction. Shapley values deliberately divide the interaction so that attribution sums to the joint value.

This distinction is especially important for your proposed reduced stoppage+tardiness ledger. A FIFO genealogy may say A-delivery-17 fed batch 42. A counterfactual may nevertheless find that removing A-delivery-17 changes nothing because an alternative A delivery was available. Conversely, a delivery may have zero allocated quantity under FIFO but substantial causal value if its presence changed stock availability, dispatch behaviour, or a later bottleneck. Bookkeeping and causality answer different questions.

A Shapley decomposition can also yield **negative delivery values** if a delivery increases the chosen cost measure—for example through inventory holding, congestion, or policy-induced downstream effects—and interaction terms need not be positive. Supply-chain research has applied Shapley allocation to shared inventory benefits, illustrating its use as a cooperative allocation rule rather than physical tracing: Eda Kemahlıoğlu-Ziya and John J. Bartholdi III, 2011, “Centralizing Inventory in Supply Chains by Using Shapley Value to Allocate the Profits,” *Manufacturing & Service Operations Management* 13(2), 146–162. (<https://pubsonline.informs.org/doi/10.1287/msom.1100.0310>) https://doi.org/10.1287/msom.1100.0310

For finite-horizon runs, your project’s current rule that open work orders incur no tardiness charge creates an additional estimand problem: a counterfactual that keeps an order open past the horizon can have *lower recorded tardiness* than one that closes it late. Therefore a delivery’s “marginal tardiness value” under the existing ledger is specifically a value for the **finite-horizon recorded ledger**, not necessarily its value for eventual lateness. That conclusion follows from the project ledger definition you supplied; it does not require an external source. I would report open-at-horizon status explicitly alongside any causal delivery value.

## Minimum auditable logging and conservation checks

For your current scalar-stock architecture, the minimum defensible instrumentation is an **append-only stock event journal**. GS1’s traceability framework supports the underlying principle that traceability should record critical events and the data needed to identify what, where, when, why, and who; EPCIS additionally provides explicit input/output quantity fields for transformations. (<https://ref.gs1.org/standards/global-traceability/2.0.0/>; <https://ref.gs1.org/standards/epcis/2.0.1/>)

Each stock mutation should have a stable event ID, plant, item, signed quantity, unit of measure, simulation tick, and a deterministic **within-tick sequence number**. The last field is essential in your model because 30-second ticks can contain multiple logically ordered receipt/issue events. A timestamp alone is therefore insufficient for deterministic FIFO/LIFO reconstruction. OCEL assumes an ordered time domain, but its standard timestamp field does not magically resolve multiple simulator events that share the same tick; your simulator should expose its actual execution order explicitly. (<https://www.ocel-standard.org/2.0/ocel20_specification.pdf>)

Each increment or decrement should also carry an event type and reference object: delivery ID for inbound receipt, batch ID for production consumption/output, transfer ID with both endpoints, adjustment ID and reason for corrections/scrap/cycle-count-like changes, and transformation ID for production. Batch records should carry planned and actual input quantities by item, actual output quantity, and yield/scrap where those concepts exist. Work-order records should include the quantity of each batch assigned to each order, because one batch can satisfy several orders and one order can span several batches.

Opening stock must appear explicitly as a synthetic source. Closing stock must remain as residual provenance. Transfers should preserve provenance rather than create new material unless you intentionally model a provenance reset. Adjustments require a named provenance sink/source such as `SCRAP`, `LOSS`, `CORRECTION_PLUS`, or `CORRECTION_MINUS`; otherwise the allocation graph can “balance” only by silently creating or destroying quantities.

The primary inventory audit identity for each `(plant,item)` over a run should be

\[
S_{\text{close}}
=
S_{\text{open}}
+\sum R
+\sum P_{\text{out}}
+\sum T_{\text{in}}
+\sum A^+
-\sum C
-\sum T_{\text{out}}
-\sum A^-,
\]

where \(R\) are receipts, \(P_{\text{out}}\) production outputs of that item, \(T\) transfers, \(A\) adjustments, and \(C\) consumptions. This check should be run from the journal independently of the simulator’s final stock variable.

You should **not** apply a single-unit conservation equation across a BOM transformation when different item codes or yields are involved. Ten units of component A becoming five assemblies is not a conservation violation. Conservation is checked separately by input item, while the transformation relationship records the BOM/yield equation. For a batch \(b\), a general form is

\[
q^{\text{out}}_{b,k}
=
f_{b,k}\!\left(
q^{\text{in}}_{b,1},\dots,q^{\text{in}}_{b,m},
\text{yield}_b,\text{scrap}_b
\right),
\]

with the actual simulator rule \(f\) logged or versioned. EPCIS’s TransformationEvent deliberately supports distinct input and output quantities rather than requiring equality across them. (<https://ref.gs1.org/standards/epcis/2.0.1/>)

At the provenance-allocation layer, separately verify

\[
\sum_d a_{d,c}=x_c
\]

for every stock decrement and

\[
\sum_c a_{d,c}+r_d=q_d
\]

for every opening-stock or delivery provenance source, after legitimate transfers and adjustments are represented. Any non-zero residual discrepancy should be an audit failure, not automatically pushed into an “unknown” source unless the original log genuinely contains unclassified adjustments.

For multi-stage production, avoid **double-counting causal or bookkeeping credit**. If delivery D is allocated to component batch X, and X is later allocated to final assembly Y, you may propagate provenance fractions to Y, but D’s 10 units should not become 10 “credited units” at X plus another 10 at Y when computing a total inbound contribution. Intermediate links are graph edges, not additional material. Likewise, if a final batch uses three complementary components, do not sum “100% of final-batch value” once for each component unless you intentionally want overlapping responsibility rather than additive attribution.

Partial batch-to-work-order assignment requires another quantity matrix. If \(z_{bo}\) is final output from batch \(b\) assigned to work order \(o\), require

\[
\sum_o z_{bo}\le q_b^{\text{good output}},
\qquad
\sum_b z_{bo}=q_o^{\text{completed}}
\]

subject to your actual order-closure semantics. Only after this second mapping exists can a delivery-to-batch quantity allocation be propagated to a delivery-to-work-order bookkeeping attribution.

The audit record should also store the **allocation algorithm name and version**—for example `FIFO_v1`, `PROPORTIONAL_WELL_MIXED_v1`, `LIFO_v1`—plus its treatment of opening stock, equal-tick ordering, adjustments, and transformations. This is crucial because the numerical genealogy is convention-dependent even when the raw event journal is immutable.

| Recommendation for your case | Supporting source |
|---|---|
| Keep the original simulation behaviour unchanged; add an append-only quantity-event journal, then reconstruct provenance offline. Treat reconstructed links as bookkeeping, not physical fact. | GS1 Global Traceability Standard 2.0, CTE/KDE framework: (<https://ref.gs1.org/standards/global-traceability/2.0.0/>) https://ref.gs1.org/standards/global-traceability/2.0.0/ |
| Use **FIFO as a primary interpretable convention**, but publish proportional-well-mixed and LIFO sensitivity results where conclusions depend on allocation. Do not claim that a traceability standard mandates any of them. | Oracle FIFO pegging: (<https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/how-fifo-pegging-is-used-in-supply-chain-planning.html>) https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/how-fifo-pegging-is-used-in-supply-chain-planning.html ; Comba et al. 2013: (<https://iris.polito.it/retrieve/handle/11583/2515884/e384c42e-ac12-d4b2-e053-9f05fe0a1d67/122-J45_pre-print.pdf>) https://doi.org/10.1016/j.biosystemseng.2013.06.006 |
| Do not equate ISO “mass balance” with instantaneous proportional physical mixing; call your mathematical rule **proportional/uniform-mixing allocation**. | ISO 22095-2:2026: (<https://www.iso.org/standard/84427.html>) https://www.iso.org/standard/84427.html |
| Represent merge/split relationships in an object-centric event graph, but keep quantity-allocation semantics as a separate application layer. | OCEL 2.0 formal model: (<https://www.ocel-standard.org/2.0/ocel20_specification.pdf>) https://www.ocel-standard.org/2.0/ocel20_specification.pdf |
| For “value of delivery D,” run an explicitly defined counterfactual—remove, delay, or hold—with matched exogenous randomness; state whether dispatch policy is frozen or reoptimized. Do not infer causal value from FIFO/pegging links. | Halpern & Pearl 2005: (<https://www.journals.uchicago.edu/doi/pdf/10.1093/bjps/axi147?download=true>) https://doi.org/10.1093/bjps/axi147 |
| For complementary deliveries, use Shapley values when you need an additive division of interaction value; retain raw remove-one effects separately because they answer a different question. | Shapley 1953: (<https://www.degruyterbrill.com/document/doi/10.1515/9781400881970-018/html>) https://doi.org/10.1515/9781400881970-018 |
| Log opening stock, within-tick order, units, transfers, adjustments, transformation inputs/outputs and yields, closing residuals, and partial batch-to-order assignments; enforce quantity conservation independently of the simulator state. | GS1 EPCIS 2.0.1 §7.4.5 TransformationEvent: (<https://ref.gs1.org/standards/epcis/2.0.1/>) https://ref.gs1.org/standards/epcis/2.0.1/ |
