id: X024
title: 동시 배차의 군집 쏠림 억제
status: collected
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #24 — 개별 점수의 문제가 아니라 여러 차량이 같은 부족 신호에 동시에 반응하는 구조가 쏠림을 만드는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Could concurrent dispatchers or multiple truck assignments made from the same inventory snapshot cause herding toward a newly critical part even if the individual kit score is correct? Cover (1) define snapshot age, simultaneous candidate decisions, in-flight reservations, intended versus committed deliveries and the case where a single atomic dispatcher already prevents this mechanism; (2) derive provisional-load updates, coordinated water-filling or power-of-two randomized assignment and compare sequential atomic reservation with stale parallel scoring, including oscillation metrics; (3) extract cloud load-balancing results on incast, information paradoxes, stale estimates and conditions for stability versus poorer service; (4) locate open algorithms, queueing benchmarks and reproducible multi-dispatcher traces or generators; and (5) compare identical scores under atomic sequential assignment, deliberately stale batch scoring and coordinated batch assignment with controlled update delays; falsify if there is no duplicated destination pressure or oscillation under actual engine semantics or coordination does not reduce it. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://ieeexplore.ieee.org/abstract/document/9953976 ; https://ieeexplore.ieee.org/abstract/document/9051660 ; https://pubsonline.informs.org/doi/10.1287/stsy.2019.0045
