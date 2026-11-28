id: X092
title: 외관검사 조명 변화의 도메인 이동
status: ready
common: quality-metrology-maintenance
domain: quality-metrology-maintenance
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #29 — 외관검사의 결함 크기별 검출률과 별도로 촬영 환경 변화에 따른 검출 성능 붕괴를 검증한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How can automated visual anomaly inspection be validated against lighting, background and acquisition changes rather than only known defect sizes? Cover (1) domain shift, pixel/image labels and fixed operating thresholds; (2) AUROC, region-overlap metrics and false-reject/escape rates at fixed thresholds; (3) MVTec AD 2 and recent benchmark results, public split and license limitations; (4) threshold leakage, unseen lighting and visually ambiguous anomalies; and (5) a frozen-threshold cross-lighting TAKT test with independent defect labels and explicit abstention conditions. Seed sources to start from (verify them): https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; https://link.springer.com/article/10.1007/s11263-026-02743-0
