id: P05
title: 불확실성을 넣은 조정값 제안 — 예상 범위와 검증 수준을 어떻게 보여 주나
status: collected
common: common-engine
targets: webgpt, grok
origin: 공통 엔진 급기 수분 시나리오(v1212) — 재료 · 경계조건 · 측정 오차의 불확실성을 조정값 제안에 반영
submitted_at: 2026-11-28 09:14
webgpt_url: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c9e-b7f0-83ee-bb89-ac3676cda273
collected_at: 2026-11-28 10:45
note: astra 조사 수집 11-28 01:45
---
Question: Our engine proposes setpoints (for example heater power and time) that meet targets such as temperature and residual moisture, and must state the expected result range and how far the underlying model has been verified. What are the established ways to do this? Cover at least: (a) propagating parameter, boundary-condition and measurement uncertainty through system-level models: sampling, polynomial chaos, interval and probability-box methods, and their cost for stiff DAE models; (b) robust and chance-constrained setpoint search, including withholding a proposal when no candidate is robust; (c) representing model-form uncertainty and limited validation (model discrepancy, Kennedy-O'Hagan calibration, Bayesian model averaging) without over-claiming; (d) credibility and maturity scales used in practice to label results — NASA-STD-7009 credibility assessment, Sandia PCMM, ASME V&V 40 risk-informed credibility — and how they map to a small number of user-facing levels; (e) presentation: what engineers actually need to see (range, dominant uncertainty source, validation distance from tested conditions) and documented misinterpretations. Give formulas, references and a recommended minimal scheme.
