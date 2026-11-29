id: R059
title: 요구사항 커버리지 지표의 분모와 단계
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #29 — 어떤 단계에서 실제로 요구사항이 누락됐는지 분모와 경로가 명확한 커버리지로 표시한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 06:24
---
Question: How should requirement coverage be measured separately for design allocation, implementation, acceptance-test specification and demonstrated verification? Cover (1) exact denominators for applicable approved atomic requirements, partial and risk-weighted coverage, orphan artifacts and bidirectional trace completeness; (2) authoritative guidance and empirical studies with coverage measurements and examples of weak test coverage; (3) compute each coverage measure by typed graph paths and verified requirement IDs, including unknown and not-applicable cases; (4) duplicate requirements, trivial link inflation, untested exceptions and coverage mistaken for correctness; and (5) propose a per-stage coverage dashboard, query definitions and labeled fixtures for our design pipeline. Seed sources to start from (verify them): https://swehb.nasa.gov/pages/viewpage.action?pageId=16456171 ; https://swehb.nasa.gov/spaces/7150/pages/16449898/SWE-072%2B-%2BBidirectional%2BTraceability%2BBetween%2BSoftware%2BTest%2BProcedures%2Band%2BSoftware%2BRequirements ; https://arxiv.org/abs/2610.13065
