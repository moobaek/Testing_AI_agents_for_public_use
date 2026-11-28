id: X055
title: 온톨로지 제약 위반의 적재 전 차단
status: collected
common: knowledge-retrieval
domain: knowledge-retrieval
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #32 — 그래프에 자료가 들어갔다는 사실과 자료가 의미·구조 제약을 충족한다는 사실을 구별해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Which ontology constraints should be enforced before graph publication rather than left to open-world inference? Cover (1) TBox, RBox, ABox, closed-world validation scope, entailment regime and schema version available at ingest; (2) SHACL cardinality, datatype and path predicates, plus violation precision and recall equations; (3) published conformance coverage and performance under inference, with limits on transferring small test suites to production graphs; (4) W3C SHACL specification, pySHACL and publicly available test cases; and (5) mutate valid graph fixtures with wrong units, orphan links and conflicting cardinalities and reject validators that miss known violations or block valid optional data. Seed sources to start from (verify them): https://www.w3.org/TR/shacl/ ; https://github.com/rdflib/pyshacl
