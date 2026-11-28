id: X004
title: 트럭 가용시간의 파편화 비용
status: collected
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #4 — 가용 트럭이 적다는 진단과 별개로 남은 운행시간·위치·적재능력이 잘게 쪼개져 실제 투어를 만들지 못하는 문제를 찾아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Can a fragmentation-gradient measure imported from heterogeneous GPU packing identify wasted usable truck capacity that utilization alone misses? Cover (1) define feasible windows of truck location, remaining legal driving time, payload and compatible stops, and distinguish idle time from unusable fragments given currently known candidate tours; (2) derive a demand-weighted fragmentation functional F(s) and score the marginal change F(s_after)-F(s_before), comparing it with distance, occupied truck-time and pure packing scores; (3) extract the reported Alibaba GPU fragmentation reductions and limitations, and test which assumptions fail for mobile indivisible resources; (4) locate the public GPU-sharing traces and scheduler artifact and design a truck-window equivalent; and (5) compare fragmentation-aware tie-breaking with the same dispatch score without it using paired seeds and controlled equal-capacity fragmentation cases; falsify if fragmentation fails to predict feasible service or if preserving windows cannot improve realized service at fixed fleet size. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://www.usenix.org/conference/atc23/presentation/weng ; https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md
