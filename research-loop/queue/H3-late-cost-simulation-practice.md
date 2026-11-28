id: H3
title: 지각 비용 가설 · 시뮬레이션 — 판 끝 미완료 처리 · 강화학습 보상 설계 · 고칠 방법 다섯 가지 비교
status: collected
common: late-cost-hypothesis
targets: webgpt, grok
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
submitted_at: 2026-11-28 08:46
grok_id: 20261127234314-bwme
webgpt_url: https://chatgpt.com/c/6b0a160a-4594-83e8-8969-67c08d37fc24
collected_at: 2026-11-28 16:40
checked_at: 2026-11-28 09:49
---
Question: In simulation, optimisation benchmarks and reinforcement-learning environments for production, dispatching and logistics, how are jobs or orders that are still unfinished when the run ends treated in the objective, and which designs avoid rewarding a policy for leaving late orders unfinished? Cover at least: (a) discrete-event simulation tools and textbooks (Arena, Simio, AnyLogic, Plant Simulation, FlexSim; Law, Banks et al.) — statistics for entities still in the system at the end, run length, warm-up, run-until-empty; (b) dynamic job-shop and dispatching-rule studies — the usual protocol (e.g. measure only jobs numbered within a window, keep the shop running until those jobs finish) and its justification; (c) reinforcement-learning dispatching / scheduling / vehicle-routing environments — reward designs with per-step accrual of lateness for open orders, terminal penalties for unfinished jobs, estimated remaining tardiness; known failure cases where an agent learned to leave orders unserved; (d) dynamic vehicle routing, dial-a-ride and same-day delivery simulations — penalties for unserved or rejected requests at the end of the day; (e) supply-chain simulators and RL environments (e.g. OR-Gym, beer-game style models, inventory simulators) — backlog cost per period and terminal inventory/backlog valuation; (f) digital-twin practice in automotive logistics. Then compare these candidate fixes for our ledger and say what evidence supports each and what each breaks: (1) accrue tardiness cost per time step on every open order that is past due, (2) add a terminal penalty for open orders using an estimate of remaining completion time, (3) add a run-out period with no new releases until all released orders close, (4) evaluate only a fixed cohort of orders released before a cutoff, (5) report censoring-aware statistics alongside the ledger. Also address how to keep results comparable with baselines measured under the old ledger.
