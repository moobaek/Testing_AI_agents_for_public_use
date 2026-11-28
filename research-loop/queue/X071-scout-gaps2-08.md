id: X071
title: 혼적 품목 격리와 구획 제약
status: ready
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #8 — 적층 강도나 하차 순서와 별도로 품목 간 혼적 금지 및 구획 용량을 적재 가능 조건에 넣는다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How can multi-compartment vehicle-routing models represent cargo that must be separated for contamination, handling or temperature reasons even when geometric loading is feasible? Cover (1) compartment volume, compatibility groups and segregation requirements; (2) assignment, compartment capacity and compatibility constraints; (3) published multi-compartment benchmarks, quantitative trade-offs and real loading practices; (4) failure of aggregate weight/volume feasibility and over-restrictive incompatibility matrices; and (5) a compatibility-aware load builder tested on controlled mixed-part manifests and OTIF/cost comparisons. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/pii/S0377221720309553 ; https://doi.org/10.1016/j.ejor.2023.11.032
