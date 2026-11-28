id: Q02
title: 판 전체를 다시 돌리지 않고 확인하기 — 체크포인트 · 분기 · 갈라지는 지점 찾기
status: collected
common: logistics-sim
targets: webgpt, grok
origin: 가상 A박스 확인 경로(O3 · O3a) — 이미 있는 상태 저장/복원 · 결정 차이 갈래 틀을 물류 레버에 어디까지 쓸 수 있나
submitted_at: 2026-11-28 09:14
webgpt_url: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1bac-66a8-83e8-b9b2-b3dcdc9fd59f
grok_id: 20261128004836-m1l4
collected_at: 2026-11-28 10:13
---
Question: We want to evaluate a change to one policy parameter without re-running a whole simulation run from time zero. We already have: full state save/restore at a tick boundary, a copy-on-write branch from a checkpoint, and a "decision-diff" mechanism that replays the baseline and finds the first tick at which the changed policy would decide differently. Our experience so far: local changes whose decisions never differ can be certified without re-simulation, but globally coupled changes diverge early and give little speed-up. What is the state of the art? Cover at least: (a) simulation cloning, incremental / differential simulation, and "what-if" branching in discrete-event simulation (e.g. Hybinette & Fujimoto simulation cloning, updateable simulations, exact-differential simulation) — conditions under which reuse is exact; (b) checkpointing and rollback from optimistic parallel DES (Time Warp) as a source of state-saving techniques, including incremental and copy-on-write state saving; (c) methods to bound or detect divergence between baseline and variant trajectories (perturbation analysis, infinitesimal perturbation analysis, common random numbers with coupling, trajectory splitting); (d) surrogate / metamodel and off-policy evaluation approaches that estimate the effect of a policy change from logged runs (importance sampling, doubly robust estimators, counterfactual evaluation in logistics or queueing simulators) and their known failure conditions; (e) how digital-twin practice in manufacturing/logistics decides which parameters can be screened by partial re-simulation. For each give the standard reference, the exactness conditions, and reported speed-ups. End with a classification rule we could apply to about 55 policy levers.
