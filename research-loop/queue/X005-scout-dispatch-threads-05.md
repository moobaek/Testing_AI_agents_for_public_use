id: X005
title: 배차 일괄 매칭 간격
status: collected
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #5 — 혼적을 위해 출발을 미루는 문제와 달리 동시에 여러 후보를 보고 차와 배송을 짝짓는 의사결정 간격 자체의 가치를 알아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Should the dispatcher jointly assign trucks to waiting requests at adaptive matching epochs instead of choosing each assignment immediately, without changing load-consolidation rules? Cover (1) define a decision epoch, eligible known trucks and released requests, waiting penalty, assignment compatibility and information that arrives during deliberate matching delays; (2) derive maximum-weight bipartite matching or set-packing with a matching-interval stopping rule, including the zero-delay and fixed-interval baselines; (3) extract ride-hailing evidence on near-balance versus severe undersupply, numerical pickup/wait trade-offs and the failure cases of delaying matches; (4) locate public taxi trip records, matching simulators and reference implementations; and (5) hold tour bundles constant and compare event-driven dispatch with 1-, 5- and 15-minute assignment windows and an adaptive trigger at 29 trucks; falsify if joint assignment gains are smaller than waiting losses or upstream service/blocked orders worsen. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/pii/S0191261518311731 ; https://www.sciencedirect.com/science/article/pii/S0968090X21002527 ; https://www.sciencedirect.com/science/article/pii/S0968090X26001324
