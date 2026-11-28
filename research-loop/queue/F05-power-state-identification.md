id: F05
title: 전력으로 운전 상태 가르기 · 상태별 사전학습(데이터가 얇을 때)
status: collected
common: factory-sim
targets: webgpt, grok
origin: 무백의 AMS 방향 — 상태 먼저(완전 꺼짐 · 대기 · 풀가동 · 초기 생산), 상태별 패턴 · 룰 · 순위, 공통 + 상태별 사전학습
submitted_at: 2026-11-28 09:14
webgpt_url: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c3a-62c8-83e8-90ef-b40e2016372b
collected_at: 2026-11-28 10:45
note: astra 조사 수집 11-28 01:45
---
Question: We want the analysis pipeline to identify the operating state of each machine and of the plant first (off, idle, full power, ramp-up) mainly from electrical power signals, and then build patterns, limits and rankings separately per state, pre-training shared parameters across states and only state-specific parameters individually. What is established? Cover at least: (a) operating-state identification from power or energy signals in manufacturing: clustering, hidden Markov / semi-Markov models, change-point detection, non-intrusive load monitoring applied to machine tools and semiconductor equipment (SEMI E167 / E175 energy states), with reported accuracy; (b) avoiding misclassification at transitions and spikes: hysteresis, dwell-time constraints, rate-of-change limits, and how to derive the margins from the signal's own time scale; (c) per-regime modelling with thin data: multi-mode process monitoring, mixture and hierarchical (partial pooling) models, multi-task and transfer learning with shared plus regime-specific parameters, and pre-training on offline simulation batches; (d) when regime-specific models are worse than a pooled model (bias-variance evidence) and how to decide; (e) triggers for retraining when signals are added or the regime mix shifts. Give formulas, references and a recommended design.
