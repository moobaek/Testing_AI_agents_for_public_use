id: X018
title: 최악 지연 보장과 서비스 곡선
status: collected
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #18 — 경험적으로 정한 최대대기 규칙이 아니라 보장 가능한 최소 운송 서비스와 불가능한 조건을 구분해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Can deterministic network calculus provide an auditable lower bound on upstream transport service and an upper bound on delay instead of a purely heuristic maximum-wait guard? Cover (1) define cumulative demand and delivered workload curves, burst envelopes, guaranteed truck service and nonpreemptive/legal interruptions known at planning and dispatch time; (2) derive rate-latency service curves, min-plus convolution and horizontal/vertical backlog and delay bounds for shared serial resources, stating when no valid service guarantee exists; (3) extract practical computation costs, conservative bounds and recent negative results under non-FIFO interleaving, distinguishing deterministic envelopes from stochastic fleet-sizing forecasts; (4) locate open network-calculus calculators, examples and code; and (5) derive candidate bounds for a small deterministic two-stage board and stress-test them against feasible bursts and truck disruptions; falsify if any valid-envelope trace violates the bound or if every safe bound is operationally useless. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://leboudec.github.io/netcal/ ; https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html ; https://arxiv.org/abs/2305.18036
