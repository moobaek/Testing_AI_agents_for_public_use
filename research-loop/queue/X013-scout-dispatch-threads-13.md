id: X013
title: 공유 부품 재고의 분리 역설
status: collected
common: logistics-sim
domain: logistics
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #13 — 동일 부품을 두 조립 공장이 공유하는 경우에도 무조건 합쳐 쓰는 편이 유리한지 검증할 필요가 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Could virtual ownership or physical earmarking of truly common BOM components between the two assembly plants outperform unrestricted sharing under a constrained replenishment budget? Cover (1) define common versus plant-specific components, reservation rights, fungibility, inventory budget and what orders and stocks are known at allocation time, distinguishing allocation rights from fictitious lot traceability; (2) derive separate-versus-pooled inventory allocation models and service/reward trade-offs with a borrowing rule, including counterexamples in periodic-review ATO systems; (3) extract reported budget regions, service improvements and negative results, and state when a real common component and feasible transfer are required; (4) locate original ATO instances or code and reconstruct two-product examples if public instances are absent; and (5) compare shared stock, earmarked stock and bounded borrowing at the same physical stock and fleet, including a negative control with no shared component; falsify if separation cannot improve order completion without stranded inventory or merely relabels shortage. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/pii/S0166218X19302082 ; https://ideas.repec.org/a/spr/annopr/v265y2018i1d10.1007_s10479-017-2507-2.html
