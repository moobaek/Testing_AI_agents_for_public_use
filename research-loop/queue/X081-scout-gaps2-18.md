id: X081
title: 물리 축소모델의 안정성과 오차 한계
status: ready
common: common-engine
domain: common-engine
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #18 — 공통 물리 엔진에 고속 축소 모델을 등록할 때 계산 속도뿐 아니라 안정성과 정량 오차를 계약화한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: When can a reduced-order physics model replace a full deterministic field solver without destroying stability or input-output accuracy? Cover (1) state dimension, projection, controllability/observability and training trajectories; (2) balanced truncation, POD projection and applicable error-bound equations; (3) pyMOR algorithms, reproducible examples, measured speedups and errors; (4) nonlinear regimes, extrapolation, unstable modes and outputs outside the training domain; and (5) a held-out boundary-condition benchmark that attaches validity and error limits to common-engine reduced models. Seed sources to start from (verify them): https://docs.pymor.org/2025-2-1/tutorial_bt.html ; https://docs.pymor.org/2022.2.1/tutorial_basis_generation.html
