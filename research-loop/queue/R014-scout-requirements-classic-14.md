id: R014
title: 요구사항 간 변경 영향 분석
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #14 — 개발 단계 재검토와 별개로 요구사항 변경이 다른 요구사항의 의미·조건·수치에 미치는 영향을 추적한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 09:56
note: 일반 조사만 올라옴(11-29 08:43–09:03). 시각 4장은 아직 — ChatGPT 자동 활동 감지로 루프 멈춤
---
Question: How can a proposed requirement revision be evaluated for its semantic effects on other requirements, rather than for which development stages or regression tests to rerun? Address (1) dependency semantics such as requires, refines, constrains, conflicts and allocates, direct versus indirect impact, and precision/recall for affected requirements; (2) empirical studies of requirements-level change propagation and dependency analysis with ground-truth impact sizes and comparative results; (3) practical version differencing, condition-aware graph traversal, dependency typing and analyst confirmation; (4) false propagation through weak links, cycles, alternative variants, missing dependencies and non-monotonic constraints; and (5) a requirement-only impact report that identifies which requirement statements, assumptions and thresholds must be reconsidered with the reason for each. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/abs/pii/S0950584914000615 ; https://www.sciencedirect.com/science/article/abs/pii/S095058491300147X ; https://www.sciencedirect.com/science/article/pii/S0164121219301724
