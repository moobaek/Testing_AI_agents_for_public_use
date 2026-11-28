id: X011
title: 생산 소로트와 이송 배치 분리
status: collected
common: logistics-sim
domain: logistics
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #11 — 상류 부품을 더 빨리 공급하려면 배차 점수만 바꾸지 말고 생산 완료분의 출고 단위도 검토해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Can splitting an upstream production lot into transferable sublots reduce assembly starvation when transportation itself is capacity-constrained? Cover (1) define process lots, transfer lots, setups, completion/release timestamps, truck payload and the partially finished quantity observable to dispatch; (2) derive lot-streaming precedence and transfer-resource constraints with setup, inventory and truck-time costs, contrasting immediate sublot release with full-lot release without changing order quantities; (3) extract reported cases where finite transport resources erase makespan benefits, numerical break-even examples and limits for automotive batches; (4) locate public flexible assembly job-shop instances and solver or simulation code; and (5) sweep permissible sublot sizes and setup/transport times on a small upstream-to-assembly network and 29-truck board while preserving all demand and legal constraints; falsify if earlier availability does not offset extra truck trips or if upstream capacity falls. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/abs/pii/S0360835224009124 ; https://www.sciencedirect.com/science/article/pii/S0952197623019139 ; https://www.sciencedirect.com/science/article/pii/S0925527323001901
