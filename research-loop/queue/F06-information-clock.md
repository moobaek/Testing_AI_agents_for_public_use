id: F06
title: 정보량으로 샘플링 간격 · 계산 시계 정하기 · 다시 학습할 때
status: collected
common: factory-sim
targets: webgpt, grok
origin: 무백의 원래 방법 — 정보량이 샘플링/패턴 간격을 정하고, 3D 다각형 안 비율이 떨어지면 재학습
submitted_at: 2026-11-28 09:14
webgpt_url: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c48-a6c8-83ee-ad11-1621f6a950d4
collected_at: 2026-11-28 10:45
note: astra 조사 수집 11-28 01:45
---
Question: Our pipeline sets, for each signal, a sampling interval and a pattern window from the signal's information content, uses one quarter of that interval as a jitter band, and re-trains when the share of recent data falling inside a polygon fitted in a reduced 3-D space drops. We also want this "information clock" to schedule when each decision engine recomputes, to save compute. What does the literature offer, and what are the pitfalls? Cover at least: (a) choosing sampling intervals and embedding windows from data: autocorrelation and first minimum of mutual information, entropy rate, spectral content / Nyquist with noise, multiscale entropy; fast estimators such as Gaussian-copula mutual information; (b) event-triggered and information-based scheduling of estimation or optimisation (event-triggered control, send-on-delta, value-of-information scheduling, age of information) with guarantees; (c) drift and novelty detection as a re-training trigger: convex-hull or support-estimation tests in reduced space, one-class methods, population stability index, ADWIN / Page-Hinkley, and the false-alarm behaviour of an "inside ratio" statistic; (d) effect of non-stationary regimes (state changes) on all of the above; (e) evidence on compute saved versus decision quality lost when engines are run on an information clock instead of a fixed clock. Give formulas, references and a recommended design with its failure modes.
