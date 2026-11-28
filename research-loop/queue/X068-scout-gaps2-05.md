id: X068
title: 차량 제원별 도로 통행 가능성
status: ready
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #5 — 적재가 합법이어도 특정 차량이 교량이나 제한 도로를 통과할 수 없는 제약을 배차에 추가한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How should a routing engine enforce vehicle-dependent road access instead of treating every road edge as available to every truck? Cover (1) height, width, length, gross and axle weight restrictions and access tags; (2) edge feasibility and constrained shortest-path equations; (3) truck-profile routing in GraphHopper and OpenStreetMap, published coverage or route comparison numbers; (4) missing or contradictory tags, conditional rules and unsafe default assumptions; and (5) vehicle-specific reachability fixtures and dispatch rejection rules for the European and other TAKT boards. Seed sources to start from (verify them): https://github.com/graphhopper/graphhopper ; https://wiki.openstreetmap.org/wiki/Restrictions
