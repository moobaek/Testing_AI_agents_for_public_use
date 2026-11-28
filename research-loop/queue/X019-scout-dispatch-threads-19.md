id: X019
title: 객체 중심 물류 사건 계측
status: collected
common: simulation-evaluation
domain: simulation-evaluation
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #19 — 작지·트럭·하역 사건을 한 사건표에서 연결해 상류 배송 감소가 어느 대기에서 비롯됐는지 중복 없이 계측해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Can object-centric process mining distinguish transport waiting, material readiness, vehicle contention and actual blocking without double-counting events shared by trucks, docks and orders? Cover (1) define observable object identities (truck, tour, stop, order and plant-item stock account), event timestamps, relations and decision-time versus retrospective fields; do not invent material lot identities; (2) derive object-centric synchronization, waiting, pooling and conformance metrics, with denominators and explicit convergence/divergence handling; (3) extract quantitative lessons from port and procurement cases and limitations of flattened single-case logs; (4) locate OCEL datasets, schemas and open process-mining tooling, including container logistics and dwelling-time logs; and (5) instrument a small board with known simultaneous events and compare flattened and object-centric analyses against ground-truth waits and blocked-order classifications; falsify if identities or durations cannot be conserved or diagnosis does not improve. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://www.mdpi.com/2227-7390/11/12/2691 ; https://zenodo.org/records/8289900 ; https://www.sciencedirect.com/science/article/pii/S2352340924008692
