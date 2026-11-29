id: R012
title: 요구사항 추적 링크 복원 평가
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #12 — 기존 기록에서 빠진 추적 링크를 후보로 복원하되 실제 그래프 경로의 근거를 확인한 뒤에만 확정한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 09:56
note: 일반 조사만 올라옴(11-29 08:43–09:03). 시각 4장은 아직 — ChatGPT 자동 활동 감지로 루프 멈춤
---
Question: How well do classical information-retrieval and supervised trace-link recovery methods recover missing requirements-to-design, requirements-to-code and requirements-to-test links, and how should their candidates be validated? Address (1) candidate versus confirmed links, TF-IDF, vector space or latent semantic methods, precision, recall, F1, MAP and top-k measures; (2) results on public CoEST or comparable datasets and modern replication studies, with artifact pairs, true-link counts and baseline scores; (3) practical preprocessing, ranking, analyst feedback and link adjudication; (4) class imbalance, incomplete gold links, cross-project transfer, leakage and limits of text similarity as evidence; and (5) an offline recovery benchmark and candidate-edge queue in our graph that never promotes a suggested link without corroboration. Seed sources to start from (verify them): https://digitalcommons.calpoly.edu/csse_fac/97/ ; https://zenodo.org/records/7867846 ; https://github.com/ardoco/Replication-Package-REFSQ25_Requirements-TLR-via-RAG
