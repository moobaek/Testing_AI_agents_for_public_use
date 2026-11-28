id: X057
title: 검색 자료의 비신뢰 지시 격리
status: collected
common: knowledge-retrieval
domain: knowledge-retrieval
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #34 — 외부 연구 자료와 개발 기록을 읽는 비서가 문서 속 지시를 실행 권한으로 오인하지 않게 해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should a research knowledge base preserve useful retrieved evidence while preventing untrusted document instructions from controlling the research agent? Cover (1) trusted policy, document data, tool authorization and provenance available at query time; (2) capability boundaries, allow/deny predicates, benign task utility and unsafe-action rate equations; (3) reported AgentDojo and related defense performance with limitations for read-only versus tool-enabled agents; (4) public AgentDojo evaluation artifacts and OWASP risk guidance; and (5) run isolated synthetic adversarial document fixtures with harmless dummy tools and reject a defense if it permits unauthorized actions or destroys normal evidence retrieval utility. Seed sources to start from (verify them): https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html ; https://genai.owasp.org/llm2026/llm012026-prompt-injection/
