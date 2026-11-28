id: X037
title: 연성 해석의 에너지 누설 검출
status: collected
common: common-engine
domain: common-engine
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #14 — 각 해석기가 정상 종료해도 연결 경계에서 비물리적인 에너지가 생길 수 있으므로 검증이 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How can FMI co-simulation detect artificial energy creation at coupled solver boundaries during normal uninterrupted integration? Cover (1) power bonds, effort and flow variables, communication step and exchanged data available before the next step; (2) energy residual integration, normalized conservation error and adaptive communication-step equations; (3) published ECCO and related coupling accuracy/stability results and conditions on stiffness and feedback; (4) public FMI specification, reference cases and ECCO implementations or test examples; and (5) couple known thermal and mechanical conservation systems, refine communication steps and reject if residuals or state errors fail to converge. Seed sources to start from (verify them): https://fmi-standard.org/docs/3.0.2/ ; https://www.sintef.no/en/publications/publication/2365962/ ; https://arxiv.org/abs/1602.06434
