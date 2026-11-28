id: X069
title: 적재량·경사별 연료 소모
status: ready
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #6 — 빈 차와 만차의 주행 비용을 거리만으로 같게 평가하는 장부를 실제 운행 조건으로 보정한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: What compact truck fuel model should replace a constant fuel-per-distance rate when payload and road grade change? Cover (1) curb mass, payload, speed, grade, rolling resistance and aerodynamic drag; (2) traction power, efficiency-map and fuel integral equations with units; (3) FASTSim and measured heavy-duty duty-cycle benchmarks, parameter ranges and actual versus simulated fuel use; (4) idling, regenerative braking, transient engines and route data errors; and (5) replay loaded and empty legs against independent cycles to test whether the cost ledger changes dispatch rankings. Seed sources to start from (verify them): https://www.nlr.gov/transportation/fastsim ; https://www.nlr.gov/transportation/drive-cycle-tool
