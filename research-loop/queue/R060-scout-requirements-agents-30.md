id: R060
title: 설계 문서의 알려진 사실 충족률
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #30 — 이미 확정된 사실이 설계 문서에 얼마나 충실히 반영됐는지 측정하고 빠진 사실만 보충하게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 07:17
---
Question: How can the completeness of an assembled design document be measured against known applicable facts rather than word count or generic headings? Cover (1) atomic expected fact, source-grounded fact recall, factual precision, contradiction, duplication and unknown/not-applicable denominators; (2) studies of atomic factuality, information coverage and architecture-description completeness with quantitative results and annotation agreement where available; (3) derive a versioned expected-fact inventory from approved requirements, decisions, glossary and selected viewpoint, then align document claims to it; (4) incomplete gold facts, verbose repetition, incorrect entailment, scope changes and invented filler; and (5) propose a fact-coverage checker that issues bounded missing-fact repair tasks for weaker agents without inventing values. Seed sources to start from (verify them): https://aclanthology.org/2024.naacl-short.25/ ; https://aclanthology.org/2023.emnlp-main.741/ ; https://www.iso.org/standard/74393.html
