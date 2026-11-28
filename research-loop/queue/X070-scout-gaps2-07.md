id: X070
title: 차종 혼합과 시설 적합 배차
status: ready
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #7 — 차량 대수만 바꾸는 실험에서 나아가 차종 구성과 공장별 사용 가능성을 독립 레버로 다룬다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How should a heterogeneous fleet be sized and assigned when trucks differ in capacity, fixed and variable cost, and dock or cargo compatibility rather than merely in ownership or dedication? Cover (1) vehicle types, compatibility matrix and fixed versus usage costs; (2) heterogeneous-fleet routing and assignment constraints; (3) published benchmark instances, solution gaps, runtimes and practical fleet assignment rules; (4) failure of homogeneous approximations and infeasible vehicle substitutions; and (5) an exact small-instance baseline followed by paired mixed-fleet TAKT experiments at equal capital cost. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/pii/S0377221715006530 ; https://www.sciencedirect.com/science/article/pii/S0305054821003506
