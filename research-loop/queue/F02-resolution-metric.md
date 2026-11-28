id: F02
title: 「해소」를 어떻게 재나 — 물리로 꺼져도 해소로 안 잡히는 문제
status: collected
common: factory-sim
targets: webgpt, grok
origin: AMS 정조준 시험(v941) — 물리로 꺼진 6건 중 5건이 '모든 시드에서 손해 없음' 조건에 걸림
submitted_at: 2026-11-28 09:14
webgpt_url: 커밋됨(웹 GPT 가 GitHub 플러그인으로 직접)
collected_at: 2026-11-28 12:56
note: 11-28 12:4x 웹 GPT 원문이 깃에 직접 올라옴
---
Question: Our benchmark counts an injected fault as "resolved" only if the corrective action removes the fault AND causes no economic loss on every random seed; 5 of 6 physically cleared faults failed that economic clause (3 of them had a positive mean gain). How should "resolution" of a fault by a recommended action be defined and scored? Cover at least: (a) evaluation protocols in fault detection/diagnosis/prognosis and prescriptive-maintenance literature that score the corrective action, not only detection (e.g. PHM challenge scoring, maintenance decision benchmarks, AIOps remediation benchmarks) and their exact success criteria; (b) separating physical outcome (fault cleared, time to clear, recurrence) from economic outcome, and non-inferiority margins versus "no loss on every seed"; (c) accounting for the latent risk of leaving a fault untreated (expected cost of inaction, risk-adjusted value, CVaR) so that an action with a short-term cost is not rejected; (d) paired-seed statistics for a small number of events per cause (exact tests, hierarchical models, how to pool across fault types); (e) handling faults that end by themselves and faults already covered by a scheduled maintenance order. Give definitions, formulas and a recommended scoring rule with its justification.
