id: R049
title: 요구사항 집합의 누락과 논리 충돌
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #19 — 그래프 적재 형식 검사와 별개로 요구사항끼리 양립하는지와 필수 조건이 빠졌는지를 판정한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 06:24
---
Question: How should a requirements set be checked for missing obligations and semantic contradictions using SHACL, OWL and complementary constraint solvers? Cover (1) open-world versus closed-world semantics, consistency, completeness relative to a declared scope, satisfiability and violation metrics; (2) published requirement inconsistency and semantic-checking evaluations with error counts and limitations; (3) examples for mutually exclusive actions, overlapping ranges, missing exception paths and conditional obligations using shapes and logical rules; (4) false confidence from syntactically valid data, unknown facts and expressive limitations; and (5) propose a requirement-set semantic gate that distinguishes inconsistent, incomplete, unknown and valid states. Seed sources to start from (verify them): https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/owl2-primer/ ; https://ietresearch.onlinelibrary.wiley.com/doi/full/10.1049/sfw2/6714956
