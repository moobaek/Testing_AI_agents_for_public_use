id: X076
title: 레시피 전환 준비시간과 배치 호환
status: ready
common: factory-sim
domain: factory-sim
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #13 — 같은 설비라도 직전 레시피에 따라 준비시간과 함께 처리할 수 있는 로트가 달라지는 생산 제약을 추가한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How should a semiconductor factory simulator schedule sequence-dependent setups and compatible batch recipes? Cover (1) setup state, transition matrix, batch compatibility and minimum/maximum batch size; (2) machine assignment and sequence-dependent setup constraints; (3) SMT2020-style benchmarks and recent batch-scheduling studies with quantitative throughput and computation results; (4) starvation of rare recipes, unrealistic zero setups and oversize batches; and (5) an oracle for small tool groups and paired TAKT tests of setup-aware dispatch at fixed demand. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/pii/S0305054825003168 ; https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf
