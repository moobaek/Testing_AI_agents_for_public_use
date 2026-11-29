id: R023
title: 유지보수 코드에서 요구사항 복원
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #23 — 현행 코드에 구현된 동작을 원래 의도나 승인된 요구사항으로 혼동하지 않고 근거와 상태를 구분해 복원한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 09:56
note: 일반 조사만 올라옴(11-29 08:43–09:03). 시각 4장은 아직 — ChatGPT 자동 활동 감지로 루프 멈춤
---
Question: How can requirements engineering recover missing or obsolete requirements from existing code, tests, manuals and observed legacy behavior during maintenance? Address (1) definitions of reverse engineering, requirement reconstruction, as-is behavior, intended behavior and evidence confidence; (2) empirical studies with recovered artifact counts, correctness, coverage and human effort; (3) practical extraction of observable behaviors, interfaces, invariants, business rules and their source locations using multiple artifact types; (4) mistaking bugs for requirements, unexecuted paths, missing stakeholder intent and implementation-specific choices; and (5) a graph workflow that records recovered claims as provisional as-is statements, preserves evidence and obtains authorization before they become normative requirements. Seed sources to start from (verify them): https://pure.kaist.ac.kr/en/publications/software-reverse-engineering-to-requirements/ ; https://incose.onlinelibrary.wiley.com/doi/10.1002/sys.21788 ; https://www.computer.org/education/bodies-of-knowledge/software-engineering/topics
