id: X022
title: 동일 틱 사건 순서의 편향
status: collected
common: simulation-evaluation
domain: simulation-evaluation
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #22 — 30초 틱에서 같은 시각의 하역과 생산 착수 순서가 배차 성능 차이로 잘못 계측되는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Do simultaneous truck-release, unloading, inventory-consumption and dispatch events at 30-second resolution introduce order-dependent policy advantages or artificial starvation? Cover (1) define same-tick event semantics, causally mandated versus incomparable events, decision snapshot and independent tie-break randomness, distinct from matching random streams across policies; (2) derive event partial orders, deterministic tie-break and atomic phase-update schemes, measuring sensitivity over admissible permutations and finer time resolutions; (3) extract numerical or qualitative results from DES simultaneity studies, including reproducibility versus unbiased ordering and performance cost; (4) locate open ROSS or DEVS implementations and benchmark simultaneous-event cases; and (5) hold exogenous events and decisions fixed while swapping only incomparable event order, then rerun paired policies with randomized tie-break and a finer tick; falsify a claimed policy advantage if it changes sign or creates blocks solely under arbitrary order. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://ieeexplore.ieee.org/abstract/document/9715459 ; https://ieeexplore.ieee.org/abstract/document/10305602 ; https://scholar.afit.edu/etd/2249/
