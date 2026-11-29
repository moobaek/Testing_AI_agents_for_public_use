id: R042
title: 저장소 지시와 작업 명세의 경계
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #12 — 공통 개발 규칙과 개별 요청을 분리해 에이전트가 필요한 문맥만 받도록 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 06:24
---
Question: How should AGENTS.md-style instructions be separated from task-specific requirements and agent context? Cover (1) repository policy, scoped instruction, task requirement, precedence and context-cost definitions; (2) empirical studies of agent instruction/context files with task success, tokens, runtime and uncertainty; (3) path-scoped rules, minimal task packets, explicit precedence and conflict resolution; (4) stale instructions, irrelevant context, contradictory guidance and undocumented assumptions; and (5) design a graph-derived instruction compiler that delivers only relevant approved rules and requirements to each worker agent. Seed sources to start from (verify them): https://arxiv.org/abs/2602.11988 ; https://aclanthology.org/2026.realm-1.5/ ; https://arxiv.org/abs/2611.02383
