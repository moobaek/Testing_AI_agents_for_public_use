id: X015
title: 의사결정 손실 중심 예측 교정
status: collected
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #15 — 도착시각 예측 오차를 줄이는 것과 실제 더 좋은 배차를 고르는 것이 같은 목표인지 따로 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Can decision-focused supervised prediction of transport duration or delivery value improve actual dispatch choices even if ordinary prediction accuracy does not improve? Cover (1) define decision-time features, outcome labels, action set and decision regret, with future realized events prohibited as inputs and no reinforcement-learning policy required; (2) derive Smart Predict-then-Optimize loss and SPO+ or interpretable SPO-tree variants, including handling of nonlinearity and shared-resource constraints; (3) extract numerical evidence on regret versus prediction error, model misspecification and settings where decision-focused training fails to transfer; (4) locate public shortest-path data, open implementations and fixed train/test protocols; and (5) train standard MAE or MSE and decision-focused predictors on disjoint training seeds and compare decisions on unseen 29-truck seeds with the same optimizer and compute budget; falsify if regret, fixed cost ledger or service constraints do not improve. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3922 ; https://proceedings.mlr.press/v119/elmachtoub20a.html
