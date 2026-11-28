id: X020
title: 동시 부족의 인과 기여 배분
status: collected
common: simulation-evaluation
domain: simulation-evaluation
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #20 — 동시에 모자란 부품 때문에 발생한 정지 비용을 특정 품목이나 배송에 자의적으로 몰아주는 오류를 줄여야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Can intervention-based Shapley or causal-mechanism attribution quantify the contribution of simultaneously missing parts and upstream delivery displacement to actual lost assembly output without assigning every stopped tick to one arbitrary component? Cover (1) define the causal unit, physically feasible interventions, coupled resource constraints, event history and which variables are observed at decisions versus inferred retrospectively; (2) derive a counterfactual value function, Shapley marginal contributions and interaction effects with an explicit conservation rule, distinguishing causal attribution from correlation and physical material tracing; (3) extract simulation and empirical evidence, computational costs, causal assumptions and negative examples for infeasible or misspecified interventions; (4) locate public causal-attribution implementations and benchmark data, including DoWhy, and specify a small exact coalition oracle; and (5) construct two jointly necessary missing-part cases with known causes and replay feasible interventions on paired saved states; falsify if attribution is order-dependent, double-counts total loss, or does not identify the true injected mechanism. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://proceedings.mlr.press/v162/budhathoki22a.html ; https://www.amazon.science/publications/why-did-the-distribution-change ; https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/distribution_change.html
