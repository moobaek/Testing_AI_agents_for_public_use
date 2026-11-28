id: X066
title: 재고 유효기간과 FEFO 출고
status: ready
common: logistics-sim
domain: logistics-sim
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #3 — 접착제·수지 등 유효기간이 있는 자재가 수량상 충분해도 사용 불가능한 상황을 재현한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How should a factory-network simulator account for shelf-life-limited materials rather than only scalar stock quantities? Cover (1) manufacture, expiry, minimum remaining shelf life and FEFO versus FIFO; (2) age-bucket inventory conservation and expiry/write-off cost equations; (3) SAP batch-selection and receipt practices, measured or worked shelf-life and stock-loss examples; (4) failures caused by missing lot dates, expired in-transit stock or FEFO starving urgent orders; and (5) the minimum batch state and deterministic expiry tests needed for TAKT. Seed sources to start from (verify them): https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/4eb099dbc8a6435c9b36a854a7e05522/1effb753128eb44ce10000000a174cb4.html ; https://learning.sap.com/courses/implementing-sap-s-4hana-cloud-public-edition-manufacturing-execution/material-safeguarding-atp-batch-determination_fc7ef09c-018d-4626-8d58-d8145c9ce40f
