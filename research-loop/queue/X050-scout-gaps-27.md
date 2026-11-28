id: X050
title: 예방정비로 절단된 고장 데이터의 평가
status: collected
common: quality-metrology-maintenance
domain: quality-metrology-maintenance
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #27 — 정비 때문에 고장이 관측되지 않는 설비를 정상 표본으로 간주해 예지 모델을 과대평가하지 않도록 해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should prognostic algorithms be evaluated when preventive intervention removes high-risk assets before observed failure? Cover (1) failure, intervention, informative censoring, prediction time and maintenance information then available; (2) survival likelihood, inverse-probability-of-censoring weights and time-dependent calibration or Brier-score equations; (3) reported prediction and censoring sensitivity, separating synthetic run-to-failure benchmarks from operational fleets; (4) public NASA or PHM prognostic datasets, including N-CMAPSS and known limitations of censoring labels; and (5) impose logged intervention policies on complete benchmark trajectories and compare corrected estimates to hidden full-data truth; reject complete-case scoring if rankings reverse. Seed sources to start from (verify them): https://www.mdpi.com/2306-5729/6/1/5 ; https://data.phmsociety.org/nasa/
