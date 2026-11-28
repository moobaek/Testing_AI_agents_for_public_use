id: X030
title: 도크 안전 인터록과 조기 출발 방지
status: collected
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #6 — 도크 체류시간을 줄이는 정책이 안전 확인 절차를 생략하지 못하게 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: What state-machine constraints keep simulated loading docks safe when dispatchers and loaders act asynchronously? Cover (1) vehicle restraint, dock plate, forklift presence, clearance signal, sensor failure and what each actor knows; (2) formal interlock transition guards, temporal safety invariants and delay-cost equations; (3) reported premature-departure risks and safety requirements, separating jurisdiction-specific rules from design assumptions; (4) public OSHA operating guidance, directives, incident records if accessible and reusable state-machine examples; and (5) model-check all short event sequences including missing acknowledgements and reject any reachable departure while loading remains unsafe. Seed sources to start from (verify them): https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling ; https://www.osha.gov/enforcement/directives/std-01-11-007
