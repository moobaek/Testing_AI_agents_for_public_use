id: X039
title: 수치 해의 격자·시간 수렴 검증
status: collected
common: common-engine
domain: common-engine
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #16 — 실측값에 우연히 맞춘 모델과 수치 오차가 통제된 모델을 구별해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should a compact or spatial solver demonstrate numerical convergence separately from agreement with physical measurements? Cover (1) code verification, solution verification, discretization scale and information available before calibration; (2) manufactured solutions, Richardson extrapolation, observed order and grid convergence index equations; (3) reported convergence orders and failures at discontinuities or boundaries with applicability to lumped and spatial models; (4) public NASA verification tutorials and canonical reproducible test equations or solver code; and (5) freeze coefficients, refine mesh and time independently and reject claimed numerical accuracy if error stagnates or observed order contradicts the scheme. Seed sources to start from (verify them): https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html
