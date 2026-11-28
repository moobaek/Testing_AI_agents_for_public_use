id: X027
title: 장부 재고와 실물 재고의 불일치
status: collected
common: logistics-sim
domain: logistics
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #3 — 실물 재고와 화면에 보이는 재고를 분리하면 데이터 오류가 실제 결품으로 이어지는 과정을 검증할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should replenishment behave when inventory records are inaccurate even though physical quantities are conserved? Cover (1) physical stock, book stock, event time, record time and observations before dispatch; (2) latent-state inventory balances, Bayesian count updates and expected shortage cost equations; (3) published discrepancy and audit rates with transfer caveats from retail to component logistics; (4) public EPCIS event schema, empirical studies and any downloadable inventory audit records; and (5) inject delayed, duplicated and missing receipts into a sealed trace and reject a policy that improves reported coverage while physical shortages worsen. Seed sources to start from (verify them): https://ideas.repec.org/a/inm/ormnsc/v54y2008i4p627-641.html ; https://pubsonline.informs.org/doi/10.1287/msom.1070.0203 ; https://ref.gs1.org/standards/epcis/2.0.0/
