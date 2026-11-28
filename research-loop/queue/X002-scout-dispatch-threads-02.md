id: X002
title: 초그래프 매칭의 안정성 한계
status: collected
common: logistics-sim
domain: logistics
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #2 — 부족 품목이 균등해졌는데도 생산 기아가 남는 현상이 매칭 구조 자체의 제약인지 구분해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Which stochastic hypergraph matching stability results explain whether balancing five complementary inputs can actually stabilize inventories rather than merely shift the missing component? Cover (1) define item classes, feasible batch hyperedges, incidence matrix, observed arrivals and inventory, and distinguish exogenous matching from controllable truck replenishment; (2) derive flow conservation Aμ=λ, stabilizable regions and virtual-queue matching policies, including counterexamples to always matching feasible kits immediately; (3) extract theoretical limits and numerical counterexamples from recent matching work, explaining why steady-state claims cannot directly establish finite-horizon results; (4) locate open proofs, simulation code or minimal hypergraph instances and specify how to generate them when unavailable; and (5) sweep matched and imbalanced arrival vectors and controlled delivery capacity in a five-input toy network and at 29 trucks; falsify applicability if predicted unstable imbalance is absent or stabilization requires impossible decisions or worsens the fixed ledger. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/stochastic-matching-model-on-hypergraphs/4224343660486E48DE9489C729134439 ; https://ideas.repec.org/a/spr/queues/v91y2019i1d10.1007_s11134-018-9593-y.html ; https://arxiv.org/abs/2607.18935
