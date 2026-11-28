id: X098
title: 냉각탑 농축배수와 보충수
status: ready
common: environment-energy
domain: environment-energy
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #35 — 순환 냉각기의 전력 모델에 없는 냉각탑의 증발·농축배수·보충수 비용을 반영한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How can a cooling-tower model represent water consumption, cycles of concentration and chemistry constraints separately from chiller electricity? Cover (1) evaporation, drift, blowdown, make-up and conductivity; (2) transient water/solute balances and heat rejection equations; (3) DOE and water-utility guidance, quantitative concentration-cycle examples and metering practice; (4) scale, corrosion, uncontrolled leaks and conductivity-proxy limitations; and (5) a water/energy conservation test of a cooling loop across heat-load and feedwater changes in TAKT. Seed sources to start from (verify them): https://www.energy.gov/cmei/femp/best-management-practice-10-cooling-tower-management ; https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Public/Singapore-Water-Loop/Water-Conversation/Resources-on-Water-Efficiency-Measures/TechnicalReference_WaterConservation_CoolingTowers.pdf
