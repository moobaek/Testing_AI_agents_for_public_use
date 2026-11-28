id: X053
title: 전력 피크요금과 생산 스케줄
status: collected
common: environment-energy
domain: environment-energy
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #30 — 전력 사용량이 같아도 순간 부하 집중으로 요금이 달라지는 실제 원가 구조를 반영해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should a short factory simulation account for demand charges that depend on monthly metered peak power? Cover (1) energy rate, demand window, billing-period maximum, ratchet and past peak known when scheduling; (2) interval-average power, incremental peak charge and tariff bill equations including carry-in state; (3) reported industrial tariff structures and demand-window examples with geographical and contract transfer limits; (4) public OpenEI utility rates and SAM billing implementation or worked examples; and (5) reproduce a full billing cycle with a known tariff then compare short-window incremental costs; reject any accounting that rewards shifting the same peak outside the run. Seed sources to start from (verify them): https://samrepo.nlr.gov/help/electricity_rates.html ; https://apps.openei.org/services/doc/rest/util_rates/ ; https://www.eia.gov/tools/faqs/faq.php?id=20&t%3B=3
