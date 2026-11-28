id: X016
title: 상관된 운행시간과 키트 도착 확률
status: collected
common: dispatch-loading
domain: dispatch-loading
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #16 — 개별 배송의 도착 확률이 높아도 다섯 부품의 동시 도착 위험이 다를 수 있어 결합분포를 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should the dispatch score account for joint rather than independent delays of the five required inputs when trucks share road segments, shifts and loading resources? Cover (1) define conditional arrival distributions, covariance by shared exposure, earliest batch start and the information available when evaluating a tour; (2) derive joint completion probability P(max_i A_i≤d), covariance-aware sampling or chance constraints and compare with independent marginals and point estimates; (3) extract reported stochastic-VRP feasibility errors, correlation-related savings and cases in which normal or extreme-value approximations fail; (4) locate public travel-time instances or code and specify correlated synthetic shocks with fixed marginal distributions; and (5) hold marginal ETA errors fixed while varying dependence and compare score rankings and calibrated kit completion probabilities on held-out seeds; falsify if covariance-aware estimates do not improve calibration or action outcomes. Cite primary or authoritative sources with authors, year, venue and URLs; report not found for unavailable evidence, distinguish assumptions from established findings, and preserve the existing ledger, legal constraints and external demand in any proposed comparison unless an explicitly identified alternative is being tested. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/pii/S2192437621000017 ; https://link.springer.com/article/10.1007/s10288-021-00476-z ; https://pubsonline.informs.org/doi/10.1287/opre.2020.2037
