id: X010
title: 공통 운송 충격과 양방향 파급
status: collected
common: simulation-evaluation
domain: simulation-evaluation
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #10 — 평상시 배차 개선이 공용 트럭·공장에 동시에 충격이 올 때 새로운 취약성을 만드는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should we stress-test dispatch policies against coupled capacity disruptions that propagate both upstream and downstream through shared trucks? Cover (1) define common-cause outages, their duration, transport and production edges, forward/backward propagation and information visible before versus after an outage; (2) derive agent-based or dynamic Bayesian network propagation equations and time-integrated service-loss/recovery measures, separating ripple effects from order-variance bullwhip; (3) extract reported case-study patterns, recovery durations and network-structure effects, including simultaneous disruption findings and their limits at an 8.6-day horizon; (4) locate open network models, disruption data or reproducible synthetic shock generators; and (5) inject predeclared hub, route and component-plant shocks singly and jointly into the same 29-truck seeds; falsify if the proposed vulnerability ranking cannot predict out-of-sample loss or if its mitigation fails under joint shocks. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/pii/S0377221720308572 ; https://doi.org/10.1080/00207543.2019.1661538 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2021.1987547
