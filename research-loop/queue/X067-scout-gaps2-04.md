id: X067
title: 납입 메시지와 수령 확인 불일치
status: ready
common: logistics-sim
domain: logistics-sim
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #4 — 출하 예고를 실물 입고로 오인하는 배차 오류와 수령 확인 지연의 영향을 분리해 검증한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How should an inbound simulator distinguish advance shipping notices, actual shipment, receiving advice and usable receipt when messages arrive late or twice? Cover (1) Odette delivery message semantics and EPCIS event time versus record time; (2) idempotent reconciliation, quantity balance and discrepancy-rate equations; (3) industry message workflows, worked examples and available timing/error statistics; (4) partial receipt, correction, duplicate and out-of-order message failure modes; and (5) a timestamped message emulator that compares dispatch using announced and confirmed supply without granting future information. Seed sources to start from (verify them): https://www.odette.org/process/delivery ; https://ref.gs1.org/epcis/ObjectEvent
