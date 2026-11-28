id: X073
title: 초기 재고·대기열 상태의 불확실성
status: ready
common: simulation-evaluation
domain: simulation-evaluation
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #10 — 판 끝 효과와 별도로 시작 시 재고·차량·대기 상태 가정이 정책 효과를 뒤집는지 확인한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How should a finite-horizon simulation initialize from an incomplete operational snapshot rather than assume a fresh or steady-state system? Cover (1) initial WIP, truck state, queue ages and residual service time; (2) conditional residual-life and initial-state sampling equations; (3) initialization methods, reported bias and validation examples for transient simulation; (4) failures of empty starts, indiscriminate warm-up deletion and unobserved carry-in orders; and (5) a sealed snapshot ensemble for 8.6-day TAKT policy comparisons with early-window and full-window sensitivity reported separately. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/pii/S1569190X16302684 ; https://informs-sim.org/wsc23papers/124.pdf
