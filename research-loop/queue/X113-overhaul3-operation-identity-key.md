id: X113
title: 한 이름 두 엔드포인트의 식별 열쇠
status: collected
common: development-management
domain: development-management
targets: astra
origin: 대공사 3차 참조 점검 구멍 ③(claude/vcca-overhaul3-reference-check-20261129.md — D4 api.grapes.by_grape_id_path 하나에 GET · POST) — 무백 2026-11-29 15:3x 「응, 7건 다」
ready_at: 2026-11-29 15:38
collected_at: 2026-11-29 16:17
note: astra 조사 수집 11-29 07:17
---
Question: When a design identifier names an API resource but the code has two operations on it (same path, different HTTP method), what identity key should link design, code and tests? Cover (1) how API description standards define operation identity (path + method, operation ids) and their uniqueness rules; (2) identifier collision and aliasing practices in traceability and ontology alignment; (3) evidence on errors caused by ambiguous identifiers in generated or reverse-engineered documentation; (4) migration rules when the key changes (aliases, redirects, tombstones); (5) a minimal keying rule and validator checks for our case.
