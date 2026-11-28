id: X083
title: 비정합 격자 경계의 물리량 매핑
status: ready
common: common-engine
domain: common-engine
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #20 — 시간 적분 중 에너지 누설과 구분하여 서로 다른 격자 사이에서 공간 분포와 면적 적분량이 잘못 전달되는 문제를 검증한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How should coupled solvers transfer spatially distributed fields between nonmatching interface meshes while preserving the correct intensive or extensive quantity? Cover (1) source/target meshes, intensive fields, fluxes and coordinate conventions; (2) consistent and conservative interpolation, integral preservation and mapping-error equations; (3) preCICE mapping options and published spatial-coupling accuracy/cost benchmarks; (4) uncovered surfaces, sharp gradients, moving meshes and invalid nearest-neighbor extrapolation; and (5) interface patch tests for heat and mass flux across independently meshed CAD regions. Seed sources to start from (verify them): https://precice.org/docs/configuration/basics/mapping/ ; https://epubs.siam.org/doi/10.1137/24M1663843
