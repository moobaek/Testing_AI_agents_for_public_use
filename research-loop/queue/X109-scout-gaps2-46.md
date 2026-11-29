id: X109
title: 변이시험으로 회귀시험 검출력 측정
status: collected
common: development-management
domain: development-management
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #46 — 코딩 에이전트 벤치마크 순위와 별개로 기존 물류·물리 회귀시험이 실제 잘못된 계산을 검출할 수 있는지 측정한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 16:17
note: astra 조사 수집 11-29 07:17
---
Question: How can VCCA measure the ability of its existing regression suite to detect meaningful simulator defects rather than rely on line coverage or a green test count? Cover (1) mutation operators, killed/surviving/equivalent mutants and real faults; (2) mutation score with explicit denominator, detection rates and cost per useful test; (3) empirical correlations with real defects, recent equivalent-mutant studies and available TypeScript/Python tooling; (4) weak proxies, unrealistic mutants, equivalent mutations and excessive computation; and (5) compare domain-specific ledger, units and event mutations against archived real defects before establishing a test-strength gate. Seed sources to start from (verify them): https://ieeexplore.ieee.org/document/8453121/ ; https://arxiv.org/abs/2404.09241 ; https://onlinelibrary.wiley.com/doi/full/10.1002/stvr.1874
