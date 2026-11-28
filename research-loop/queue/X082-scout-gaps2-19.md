id: X082
title: 모델 보정 전 일반 매개변수 식별성
status: ready
common: common-engine
domain: common-engine
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #19 — 특정 열저항 문제를 넘어 어떤 공정 모델에서도 독립적으로 추정할 수 없는 계수를 자동으로 식별한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How can a process-independent engine detect nonidentifiable parameters before fitting compact models, rather than infer unique coefficients from a small residual? Cover (1) structural versus practical identifiability and observable inputs/outputs; (2) sensitivity rank, profile likelihood and confidence-set equations; (3) recent identifiability algorithms, numerical examples and open implementations where available; (4) parameter symmetry, inadequate excitation, noise and transfer limits from nonindustrial examples; and (5) an automated pre-calibration check and experiment-design recommendation across multiple physics adapters beyond the existing contact-resistance case. Seed sources to start from (verify them): https://link.springer.com/article/10.1007/s11538-026-01779-0 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12341971/
