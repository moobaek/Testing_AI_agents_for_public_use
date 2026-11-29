id: R046
title: 자연어에서 형식 명세로의 번역 검증
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #16 — 형식 문법을 통과했더라도 사용자 의도와 다른 논리식을 만드는 오류를 검출한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 06:24
---
Question: How reliable is LLM-assisted translation of natural-language requirements into LTL, temporal monitors, invariants or pre/postcondition contracts? Cover (1) syntax validity, semantic equivalence, satisfiability, realizability and exact-match versus behavioral metrics; (2) 2022–2026 datasets and translation studies with accuracy, counterexample rates and baselines; (3) constrained generation, bidirectional paraphrase, solver checking and human inspection of witness traces; (4) valid syntax with wrong semantics, ambiguous source text, vacuity and inconsistent assumptions; and (5) propose a translation-and-counterexample verification protocol with human escalation for high-impact requirements. Seed sources to start from (verify them): https://proceedings.mlr.press/v267/english25a.html ; https://doi.org/10.1016%2Fj.infsof.2025.107697 ; https://arxiv.org/abs/2608.17177
