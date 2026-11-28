id: F01
title: 설비 겨냥 — 진짜 문제 설비를 상위 몇 위 안에 넣기 · 후보를 빨리 거르기
status: collected
common: factory-sim
targets: webgpt, grok
origin: AMS 깔때기 근본 원인(11-10) — 위치 14/71 · 후보 평가 1개에 79초
submitted_at: 2026-11-28 09:14
webgpt_url: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1bf8-cf84-83ee-8cc7-61f4c1e82a78
collected_at: 2026-11-28 10:33
note: astra 조사 수집 11-28 01:33
---
Question: How do we raise the chance that the truly faulty equipment is among the top few suspects in a serial multi-stage production line, and evaluate more than one corrective candidate within a fixed time budget? Cover at least: (a) fault localization in multistage manufacturing — stream-of-variation models, multistage process monitoring, contribution plots and reconstruction-based contribution, causal root-cause analysis (Granger / transfer entropy / causal discovery) and reported top-k localization accuracy on public benchmarks (Tennessee Eastman, SECOM, multistage datasets, microservice RCA benchmarks as a methodological analogue); (b) why "largest deviation first" ranking works or fails when defects propagate downstream, and how to correct for propagation and time lag; (c) combining several rankers (rank aggregation, learning-to-rank) without overfitting a small benchmark; (d) cheap pre-screening of candidate actions before expensive simulation: surrogate / metamodel lever-effect models, successive halving and racing, multi-fidelity simulation, simulation budget allocation (OCBA) — with reported savings; (e) sequential diagnosis that mixes tests and repairs (decision-theoretic troubleshooting, value of information) when one repair attempt is cheap relative to a wrong diagnosis. Give formulas, standard references, and a concrete procedure for our numbers.
