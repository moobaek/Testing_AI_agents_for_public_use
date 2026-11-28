id: X012
title: 운송 부하를 반영한 작지 투입 제어
status: collected
common: logistics-sim
domain: logistics
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #12 — 트럭을 두고 경쟁하는 내부 작업을 언제 실행 가능 상태로 내보낼지 별도 제어할 필요가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Can semiconductor workload control be adapted to regulate the release of internal transport and production tasks rather than just ranking already released shipments? Cover (1) define external demand release (immutable), internal execution authorization, pre-shop pool, remaining transport workload and observable downstream work-in-process; (2) derive CONLOAD, starvation-avoidance and corrected aggregate load or LUMS-COR rules with separate workload limits for transport and production, clarifying conservation of demand and backlogs; (3) extract fab simulation results, cases where release throttling starves equipment, reported tuning ranges and assumptions that differ from a shared mobile fleet; (4) locate public wafer-fab models, order-release algorithms and benchmark input files; and (5) compare fixed demand with immediate internal release versus workload-gated authorization across 29-truck stress levels; falsify if apparent gains disappear when pre-release queues and unchanged due dates are counted or the guard reduces output. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://www.tandfonline.com/doi/full/10.1080/00207543.2020.1797208 ; https://informs-sim.org/wsc20papers/189.pdf
