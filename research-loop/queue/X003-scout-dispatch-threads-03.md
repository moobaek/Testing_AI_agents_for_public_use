id: X003
title: 예약 보장형 백필 배차
status: collected
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #3 — 상류 보충을 무조건 먼저 보내지 않고도 이미 약속한 운송 기회를 보존할 수 있는지 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: Can EASY or conservative backfilling from HPC prevent displacement of already promised upstream tours while allowing other trucks to be used productively? Cover (1) define protected start-time promises, a reservation calendar, current truck states, remaining-duty constraints and uncertain nonpreemptive tour durations; distinguish this from a generic minimum-stock guard or dock appointment; (2) derive earliest feasible start calculations, reservation invariants and robust quantile margins for safe backfill, including a policy for missed reservations; (3) extract quantitative backfill versus FIFO gains and documented failures under biased runtime estimates and restrictive reservations; (4) locate Slurm implementation and public scheduler workloads or simulation code; and (5) compare no reservation, one protected tour and conservative protected-tour calendars on identical 29-truck scenarios with duration-error stress tests; falsify if promised starts are not protected, or if fewer missed upstream tours are purchased with worse accepted cost/OTIF or new blocked orders. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://slurm.schedmd.com/sched_config.html ; https://www.sciencedirect.com/science/article/pii/S2590005626006971 ; https://slurm.schedmd.com/reservations.html
