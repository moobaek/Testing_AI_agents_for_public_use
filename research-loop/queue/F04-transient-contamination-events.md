id: F04
title: 짧게 끝나는 사건(사람 · 사고 · 차량 오염) — 무엇으로 줄이고 어떻게 재나
status: collected
common: factory-sim
targets: webgpt, grok
origin: AMS 정조준 시험 — 사람 4 · 사고 3 · 차량 2 건은 지금 레버로 활성 시간이 안 줄어듦
submitted_at: 2026-11-28 09:14
webgpt_url: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c24-1d3c-83ee-93b8-b55121c8a9ad
collected_at: 2026-11-28 10:45
note: astra 조사 수집 11-28 01:45
---
Question: Some faults in our cleanroom line are short, self-ending events: a person walking through, a spill or incident, a transport cart passing. No current lever shortens them. How are such transient contamination events controlled and measured in real fabs, and how should a simulation score interventions on them? Cover at least: (a) measured particle generation by personnel activity, garments and motion, and by carts / AMHS vehicles, with numbers and units (ISO 14644 series, IEST recommended practices, published cleanroom studies); (b) the real control levers and their measured effect: gowning protocol, movement speed limits, traffic routing and restricted zones, airflow recovery time, mini-environments / FOUP isolation, spill containment and response time; (c) recovery-time models (ISO 14644-3 recovery test, exponential decay with air-change rate) that turn an event into exposure dose to wafers; (d) metrics for interventions on rare, short events — event rate, exposure integral, defects-per-wafer-pass, prevention versus mitigation — and why "time until cleared" is a poor metric; (e) linking contamination exposure to yield (defect density models, kill ratio by particle size). Give formulas, numbers with sources and a recommended lever set and metric for a simulator.
