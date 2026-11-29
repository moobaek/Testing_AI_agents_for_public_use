id: X112
title: 전제가 사라진 유도 끊기
status: collected
common: knowledge-retrieval
domain: knowledge-retrieval
targets: astra
origin: 대공사 3차 참조 점검 구멍 ①(claude/vcca-overhaul3-reference-check-20261129.md — I3 · I4 · F3 전제가 사라진 연결 끊기) — 무백 2026-11-29 15:3x 「응, 7건 다」(구멍 셋 + 대기열 넷을 아스트라 일꾼으로)
ready_at: 2026-11-29 15:38
collected_at: 2026-11-29 16:17
note: astra 조사 수집 11-29 07:17
---
Question: In a rule-derived knowledge graph where every derived edge records its premises and rule id, how should derived edges be retracted when a premise disappears (file deleted, decision superseded, identifier renamed) without recomputing everything? Cover (1) incremental maintenance and retraction algorithms (delete-and-rederive, counting, truth-maintenance systems) with their conditions and costs; (2) how production RDF/Datalog engines implement it and measured update times; (3) keeping a retracted edge as a dated, reasoned tombstone instead of deleting it (valid time vs transaction time); (4) failure modes — over-deletion, cyclic support, stale claims that still cite a retracted edge; (5) what to apply to a development-management graph that is updated per batch of finished tasks.
