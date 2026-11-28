id: X032
title: 희귀 연쇄 정지의 확률 추정
status: collected
common: simulation-evaluation
domain: simulation-evaluation
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #9 — 평균 비용이 좋아도 드물게 발생하는 대규모 정지 위험을 놓치지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How can a finite-horizon simulator estimate rare cascading stockouts without misrepresenting their probability? Cover (1) rare-event threshold, observation horizon, failure event and information used to guide sampling; (2) importance sampling likelihood ratios, splitting estimators and effective sample size equations; (3) published variance reductions, underestimation failures and assumptions about dependence and black-box models; (4) public rare-event examples, code and distributions with analytically known probabilities; and (5) compare ordinary Monte Carlo and accelerated estimators on exact small networks before held-out larger boards and reject biased or under-covering estimates. Seed sources to start from (verify them): https://www.jorsc.shu.edu.cn/EN/Y2025/V13/I3/750 ; https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf
