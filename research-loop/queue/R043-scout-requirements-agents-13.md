id: R043
title: 요구사항에서 실행 가능한 인수시험 생성
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #13 — 요구사항의 검증 조건을 코드 작성 전에 실행 가능한 시험으로 만들어 사후 합리화를 줄인다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 06:24
---
Question: How can an agent translate approved requirements into executable acceptance specifications and tests before implementation? Cover (1) acceptance criterion, Given-When-Then scenario, test oracle, positive/negative boundary case and semantic test correctness; (2) studies of LLM requirements-to-test or contract-grounded test generation with executable rates, accuracy and defect detection; (3) practical generation of Gherkin or structured cases, fixtures, expected outcomes and immutable requirement identifiers; (4) weak oracles, invented expected values, omitted exceptions and implementation-derived rather than requirement-derived tests; and (5) propose an independent pre-implementation acceptance-test generation workflow for our graph. Seed sources to start from (verify them): https://doi.org/10.1109/AST66626.2025.00007 ; https://arxiv.org/abs/2608.17177
