id: X077
title: 팹 내부 OHT·FOUP 이송 병목
status: ready
common: factory-sim
domain: factory-sim
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #14 — 광역 트럭망과 다른 팹 내부 웨이퍼 운반 및 로드포트 병목을 공장 시뮬레이션에 반영한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How should overhead hoist transport (OHT) and FOUP handling be modeled as a shared intra-fab transport network rather than instantaneous lot movement? Cover (1) vehicles, carriers, stockers, load ports and track-zone capacity; (2) travel, blocking and dispatch constraints and transport-delay metrics; (3) recent AMHS scheduling experiments, measured or simulated throughput and accessible layouts or datasets; (4) congestion, deadlocks, empty repositioning and transfer limits of simplified layouts; and (5) a tool-port and track event model for the 12-step factory with matched-seed production and transport tests. Seed sources to start from (verify them): https://www.tandfonline.com/doi/full/10.1080/00207543.2026.2656773 ; https://doi.org/10.26599/TST.2024.9010241
