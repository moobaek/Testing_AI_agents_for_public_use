id: R044
title: 요구사항 시험의 결함 검출력
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #14 — 시험 실행 여부가 아니라 요구사항을 어기는 구현을 실제로 잡아내는지 측정한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 06:24
---
Question: How can we establish that requirement-derived tests actually distinguish compliant from noncompliant implementations rather than merely execute successfully? Cover (1) requirement-specific fault models, mutation score, equivalent mutants, false pass and false fail definitions; (2) measured evidence from specification-grounded test-generation and coding-evaluation studies including weak or invalid oracles; (3) mutation operators for missing constraints, wrong boundaries, exceptions and state transitions plus independent oracle review; (4) unrealistic mutants, overconstrained tests, hidden acceptance assumptions and gaming; and (5) propose a requirement-level test-strength gate with explicit uncertainty and counterexamples. Seed sources to start from (verify them): https://arxiv.org/abs/2610.13065 ; https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; https://arxiv.org/abs/2608.17177
