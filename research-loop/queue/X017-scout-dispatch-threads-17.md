id: X017
title: 운행 중 경로 전환의 손익
status: collected
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #17 — 가용 차가 거의 없는 상황에서 운행 중 차량도 안전하게 재할당할 수 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: When should a truck already driving or carrying material be diverted to a newly urgent plant, as opposed to waiting until its current tour ends? Cover (1) define eligible diversion points, cargo ownership and physical loading order, acknowledged next stops, new urgency, legal hours and real-time position/ETA; (2) derive feasible dynamic pickup-delivery insertion with diversion cost, saved starvation cost, hysteresis and a no-diversion fallback that honors committed cargo; (3) extract numerical results and driver-workload or service failures from dynamic vehicle routing, distinguishing reassignment of loaded vehicles from empty repositioning; (4) locate open dynamic VRP instances, diversion algorithms and simulation code; and (5) allow diversion only at legal decision points and compare no-diversion, free diversion and penalized diversion at fixed fleet/loads; falsify if mileage, previously promised service or new blocks worsen enough to offset urgency gains. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/pii/S0305054824000030 ; https://doi.org/10.1051/ro/2017030 ; https://www.sciencedirect.com/science/article/pii/S0191261515000466
