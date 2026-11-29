id: R051
title: 요구사항·설계·코드의 의미 불일치
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #21 — 설계도와 코드가 달라졌을 때 어느 요구사항의 어떤 의미가 깨졌는지 구체적으로 표시한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 06:24
---
Question: How can semantic drift between approved requirements, design pieces and actual implementation be detected independently of deciding which development stages to rerun? Cover (1) semantic divergence, stale claim, unsatisfied requirement, unauthorized behavior and drift precision/recall; (2) empirical studies of documentation/code or specification/implementation inconsistency, with labeled samples and detection rates; (3) extract behavioral assertions, compare versioned graph facts, inspect code paths and generate counterexample traces; (4) benign refactoring, undocumented semantics, conditional behavior and superficial textual similarity; and (5) propose a drift detector that localizes the conflicting claim and distinguishes stale documentation from an implementation violation. Seed sources to start from (verify them): https://arxiv.org/abs/2604.19400 ; https://ietresearch.onlinelibrary.wiley.com/doi/full/10.1049/sfw2/6714956 ; https://arxiv.org/abs/2501.04810
