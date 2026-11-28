id: X038
title: 단위는 맞지만 물리량이 틀린 연결
status: collected
common: common-engine
domain: common-engine
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #15 — 단위 차원만 검사하면 절대온도나 압력 기준처럼 뜻이 다른 물리량을 연결하는 오류를 놓칠 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should the engine reject semantically incorrect unit connections even when their dimensions agree? Cover (1) quantity kind, absolute versus differential temperature, gauge versus absolute pressure, and metadata known before connection; (2) affine conversions, dimensional vectors, reference-state transformations and typed compatibility predicates; (3) reported interoperability failures or conformance coverage and conditions under which conversion tables transfer; (4) public QUDT ontology, NIST SI conversion guidance and FMI cross-check cases; and (5) build positive and negative fixtures for offsets, pressure reference and torque versus energy and reject any silent invalid conversion. Seed sources to start from (verify them): https://qudt.org/doc/2026/02/DOC_SCHEMA-QUDT.html ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://github.com/modelica/fmi-cross-check
