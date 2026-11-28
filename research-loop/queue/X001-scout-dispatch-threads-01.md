id: X001
title: 다단계 코플로 배차
status: collected
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #1 — 다음 키트 하나가 아니라 선행 생산과 후속 배송 전체의 완료 장벽을 배차 우선순위로 삼을 가치가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Can dependent-coflow scheduling from data centers improve transport of a complete five-input assembly batch across upstream production and delivery stages? Cover (1) define a coflow as a set of required deliveries, its DAG precedence, remaining truck-time and completion barrier, using only currently released orders, observed stocks and committed arrivals; (2) derive weighted coflow completion-time and critical-path/least-attained-service rules for nonpreemptible truck tours, contrasting coflow order with individual next-kit scoring; (3) extract reported completion-time and runtime improvements, counterexamples and assumptions about divisible network bandwidth versus indivisible trucks; (4) locate public coflow traces, generators and implementations, including Parrot and non-learning baselines; and (5) replay a two-stage five-input synthetic case and paired Leipzig seeds at 29 trucks against unchanged kit and upstream-value scores; falsify if DAG ordering does not improve completed orders or merely moves starvation upstream. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://repository.hkust.edu.hk/ir/Record/1783.1-109354 ; https://www.sciencedirect.com/science/article/abs/pii/S0167739X23001541 ; https://ieeexplore.ieee.org/abstract/document/9826834
