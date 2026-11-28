id: X031
title: 전기트럭 충전 대기와 잔량 제약
status: collected
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #7 — 전기트럭을 도입했을 때 운송 능력과 전력 설비 병목을 함께 계산할 수 있어야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should electric-truck dispatch couple route feasibility to a shared depot charger without assuming a constant charging rate? Cover (1) usable state of charge, payload, duty cycle, charger occupancy and arrival-time information; (2) energy-per-segment balance, SOC-dependent charging power and charger queue constraints; (3) observed duty-cycle energy and dwell distributions, with vehicle class, climate and battery transfer limits; (4) public Fleet DNA, drive-cycle tools and depot vehicle datasets; and (5) replay held-out duty cycles with charger outages and falsify schedules that violate reserve SOC or overpredict available truck-hours. Seed sources to start from (verify them): https://www.nlr.gov/transportation/fleettest-fleet-dna ; https://www.nlr.gov/transportation/drive-cycle-tool ; https://data.nlr.gov/submissions/231
