id: X078
title: 재작업 루프의 부하 증폭
status: ready
common: factory-sim
domain: factory-sim
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #15 — 불량품 재작업이 장비 부하와 병목을 증폭하여 최종 수율만으로는 생산량을 설명할 수 없는 상황을 다룬다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How should a factory with inspection-triggered rework represent repeated visits to the same equipment and the resulting loss of effective capacity? Cover (1) first-pass yield, rework routing, scrap and final yield; (2) routing-matrix visit ratios and effective workload equations; (3) published manufacturing queueing and rework examples, throughput and cycle-time numbers; (4) non-independent repeat failures, finite rework limits and instability near saturation; and (5) a conservation-checked TAKT rework branch and AMS evaluation distinguishing new work from repeat load. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/pii/S0278612597830518 ; https://www.sciencedirect.com/science/article/abs/pii/S0166361501000811
