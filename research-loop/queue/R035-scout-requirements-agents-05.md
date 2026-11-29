id: R035
title: 요구사항 유형 자동 분류
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #5 — 요구사항의 종류에 따라 후속 설계 조각과 검증 항목을 기계적으로 배정할 수 있게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 06:24
---
Question: How reliably can LLMs classify requirements into functional, quality, constraint, interface and domain-specific subtypes? Cover (1) taxonomy definitions, multi-label confusion matrices, macro/micro F1 and inter-annotator agreement; (2) comparative 2022–2026 studies on established and domain-specific datasets with model, prompt, split and per-class results; (3) controlled labels, few-shot examples, confidence thresholds and human fallback; (4) class imbalance, annotation ambiguity, leakage and cross-domain degradation; and (5) propose a typed requirement classifier mapped to our ontology with an explicit unknown class. Seed sources to start from (verify them): https://doi.org/10.1007/s00766-025-00451-8 ; https://arxiv.org/abs/2510.23055 ; https://www.sciencedirect.com/science/article/pii/S1877050925031631
