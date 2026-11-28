id: X023
title: 부족 작지 건너뛰기와 재삽입
status: collected
common: logistics-sim
domain: logistics
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #23 — 배차가 모든 부족을 해결할 수 없을 때 생산 순서 자체를 제한적으로 바꾸는 것이 유효한지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Would a limited ability to resequence or reinsert blocked assembly work orders reduce starvation without shifting shortages to other plants or violating original customer commitments? Cover (1) define released work orders, distinct BOM or batch requirements, feasible sequence changes, production setups, communicated JIS commitments and which material readiness is known; distinguish production resequencing from adding a line-side buffer; (2) derive stochastic mixed-model resequencing or reinsertion constraints with overload, due-date, displacement and replenishment effects; (3) extract reported automotive case-study improvements and reinsertion failures, including the homogeneous-BOM condition in which resequencing cannot help; (4) locate public car-sequencing or assembly benchmark instances, models and code; and (5) compare a frozen sequence with bounded lookahead/reinsertion at 29 trucks on heterogeneous orders plus a homogeneous negative control, preserving all due dates and demand; falsify if gains depend on skipping overdue orders indefinitely or are absent at the same total cost. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/pii/S0377221720308638 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2024.2343819 ; https://www.sciencedirect.com/science/article/pii/S0377221724004673
