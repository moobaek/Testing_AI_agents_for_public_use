id: X040
title: 물성치 외삽과 상변화 경계
status: collected
common: common-engine
domain: common-engine
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #17 — 물성치 표가 적용 범위를 벗어났는데도 그럴듯한 온도와 압력 결과를 내는 문제를 막기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: When must the common engine refuse a property lookup rather than extrapolate a convenient correlation across a phase boundary? Cover (1) fluid identity, phase, thermodynamic state, reference conventions and validity metadata known before solving; (2) equations of state, phase equilibrium, mixture quality and thermodynamic consistency residuals; (3) published property uncertainties and operating ranges by fluid and phase, distinguishing reference formulations from approximate tables; (4) public CoolProp code and reference database documentation with access and licensing distinctions; and (5) sweep a predefined temperature-pressure grid across saturation and critical regions and reject silent extrapolation, inconsistent derivatives or negative physical properties outside allowed regimes. Seed sources to start from (verify them): https://coolprop.org/contents ; https://www.nist.gov/programs-projects/reference-fluid-thermodynamic-and-transport-properties-database-refprop
