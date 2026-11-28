id: X080
title: 자동 조립 DAE의 구조적 특이성
status: ready
common: common-engine
domain: common-engine
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #17 — 단위와 연결이 맞더라도 방정식의 자유도나 초기조건이 맞지 않아 해석 자체가 실패하는 경우를 사전에 걸러낸다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How can automatically composed Modelica/FMI physics models detect structurally singular or inconsistent differential-algebraic equations before running setpoint searches? Cover (1) equation-variable incidence, DAE index, initial conditions and algebraic constraints; (2) structural matching, index reduction and consistent initialization residuals; (3) Modelica specification, solver diagnostics and quantitative reproducible failure cases; (4) redundant constraints, missing reference conditions and limitations of structural rather than numerical checks; and (5) a preflight validator with known-singular and well-posed CAD-derived network fixtures. Seed sources to start from (verify them): https://specification.modelica.org/maint/3.6/modelica-dae-representation.html ; https://github.com/OpenModelica/OpenModelica/issues/14731
