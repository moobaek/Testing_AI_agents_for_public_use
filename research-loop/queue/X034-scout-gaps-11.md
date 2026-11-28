id: X034
title: 재진입 팹의 공정 대기시간 제한
status: collected
common: factory-sim
domain: factory-sim
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #11 — 단순 생산량 최적화가 공정 사이 허용 대기시간 위반으로 수율을 떨어뜨리는 상황을 모델링해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should a fab simulator represent maximum inter-operation queue times and the subsequent hold, rework or scrap decision? Cover (1) reentrant route, queue-time clock, engineering hold and remaining time known when releasing lots; (2) precedence and queue-time constraints, violation probability and throughput-loss equations; (3) reported queue-time limits and benchmark dispatch performance, distinguishing model parameters from actual process specifications; (4) public SMT2020 and PySCFabSim instances plus any documented industrial traces; and (5) compare ordinary FIFO with queue-time-aware release on withheld product mixes and reject if violation reductions disappear once rework and capacity are charged. Seed sources to start from (verify them): https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ ; https://github.com/prosysscience/PySCFabSim-release ; https://github.com/kwoo-lee/SMAT2022/blob/main/README.md
