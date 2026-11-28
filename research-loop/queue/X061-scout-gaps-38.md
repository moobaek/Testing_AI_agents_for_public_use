id: X061
title: 불안정한 회귀시험과 재실행 판정
status: collected
common: development-management
domain: development-management
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #38 — 시험 결과의 우연한 통과를 실제 결함 수정으로 착각하지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should VCCA distinguish nondeterministic test failures from genuine regressions without treating rerun-until-green as evidence of correctness? Cover (1) flaky test, unchanged revision, order/environment dependence and evidence available at adoption time; (2) binomial failure-rate intervals, rerun detection probability and false-green/false-red cost equations; (3) reported flaky-test prevalence and detection results with language and CI transfer limits; (4) public IDoFT dataset and iDFlakies tools with applicability to Node, Python and simulator tests checked; and (5) inject order dependence and real deterministic regressions, blind the adjudicator and reject a rerun policy that increases false adoption beyond tolerance. Seed sources to start from (verify them): https://ieeexplore.ieee.org/abstract/document/8730188/ ; https://mir.cs.illinois.edu/winglam/software.html
