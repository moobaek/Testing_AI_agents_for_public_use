id: P02
title: 배관망 — 가까이 붙은 엘보의 상호작용 · 임의 3차원 배관 · 변하는 유체 물성
status: collected
common: common-engine
targets: webgpt, grok
origin: 공통 엔진 남은 작업 — 미지의 3차원 배관망 · 근접 엘보 상호작용 · 가변 유체 물성
submitted_at: 2026-11-28 09:14
webgpt_url: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c6d-b2f0-83ee-a4a9-27cba900891f
collected_at: 2026-11-28 10:37
note: astra 조사 수집 11-28 01:37
---
Question: Our loop model treats each fitting independently with a loss coefficient at a fixed total flow. What is needed to handle arbitrary 3-D pipe networks correctly in a one-dimensional (system-level) model? Cover at least: (a) interaction of closely spaced fittings: correction factors for two elbows in and out of plane versus spacing (Idelchik, Miller "Internal Flow Systems", Rennels & Hudson, Crane TP-410, ASHRAE Duct Fitting Database), validity ranges in Reynolds number and spacing-to-diameter ratio, and the size of the error if interaction is ignored; (b) loss coefficients for bends as a function of angle and curvature ratio, and for dividing / combining tees as a function of flow ratio, including negative-coefficient regimes; (c) flow distribution in manifolds and branched networks: solution methods (Hardy Cross, global gradient algorithm, Modelica stream connectors) and known numerical pitfalls at low or reversing flow; (d) temperature- and humidity-dependent properties of moist air and their effect on pressure loss and heat/mass transfer coefficients; when constant properties are acceptable; (e) criteria for when a 1-D network is not enough and 3-D CFD is required (swirl, secondary flows, short development lengths), and hybrid approaches (CFD-derived loss maps, reduced-order models). Give formulas, coefficient tables or their sources, and recommended validity checks to implement.
