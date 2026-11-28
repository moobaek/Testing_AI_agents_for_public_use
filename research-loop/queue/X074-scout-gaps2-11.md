id: X074
title: 레버 상호작용의 전역 민감도
status: ready
common: simulation-evaluation
domain: simulation-evaluation
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #11 — 단일 레버의 평균 효과뿐 아니라 도크·차량·재고 등 레버 조합의 비선형 상호작용을 찾는다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How can global sensitivity analysis expose interactions among logistics and factory levers that one-factor-at-a-time experiments miss? Cover (1) parameter distributions, first-order and total-order Sobol indices; (2) variance decomposition and sampling estimators with intrinsic simulation noise separated; (3) SALib workflows, sample budgets, convergence and published benchmark examples; (4) failure with correlated inputs, discontinuities, noisy estimates and invalid independence assumptions; and (5) a preregistered screening and interaction experiment with bootstrap uncertainty across boards. Seed sources to start from (verify them): https://github.com/salib/salib ; https://salib.readthedocs.io/en/latest/user_guide/basics.html
