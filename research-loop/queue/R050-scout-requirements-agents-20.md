id: R050
title: 누락된 요구사항 추적 링크 복원
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #20 — 끊어진 추적 관계를 후보로 복원하되 근거와 검토 없이 확정하지 않게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 06:24
---
Question: How accurately can embeddings, LLMs and graph-aware methods recover missing requirement-to-design, code or test links? Cover (1) typed link relevance, precision, recall, F1, MRR and recall@k with denominators and candidate sets; (2) 2022–2026 trace recovery experiments with dataset sizes, gold links, baselines, cross-project results and cost; (3) candidate generation, graph-neighborhood constraints, reranking and evidence-backed review of proposed links; (4) transitive false links, semantic similarity without satisfaction, incomplete gold sets and data leakage; and (5) specify a link-suggestion pipeline that never silently promotes uncertain links to authoritative graph edges. Seed sources to start from (verify them): https://doi.org/10.1109/ICSE55347.2025.00186 ; https://arxiv.org/abs/2501.04810 ; https://arxiv.org/abs/2608.21531
