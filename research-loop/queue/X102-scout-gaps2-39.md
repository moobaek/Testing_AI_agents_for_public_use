id: X102
title: 복잡한 SQL 생성과 결과 의미 검증
status: ready
common: knowledge-retrieval
domain: knowledge-retrieval
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #39 — 검색한 테이블이 맞더라도 조인 중복이나 집계 단위 오류로 KPI가 틀리는 쿼리를 독립 검증한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How should a metadata-grounded factory assistant validate generated multi-table SQL beyond syntax and execution success? Cover (1) schema linking, grain, join cardinality, metric definitions and dialect; (2) execution accuracy, result equivalence across counterexample databases and join-duplication metrics; (3) Spider 2.0, BIRD and recent annotation-error findings with benchmark numbers and practical workflows; (4) coincidentally correct outputs, ambiguous questions, hidden joins and benchmark gold errors; and (5) a sealed manufacturing KPI test with deliberately duplicated keys and independent expected results. Seed sources to start from (verify them): https://arxiv.org/abs/2411.07763 ; https://www.vldb.org/cidrdb/papers/2026/p5-jin.pdf
