id: X108
title: 동시 에이전트 수정의 의미 충돌
status: collected
common: development-management
domain: development-management
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #45 — 여러 코딩 에이전트의 수정이 Git에서 자동 병합되어도 의미상 충돌하는 경우를 별도 채택 차단 조건으로 다룬다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 16:17
note: astra 조사 수집 11-29 07:17
---
Question: How should VCCA integrate concurrent coding-agent changes that merge without textual conflicts but violate each other's intended behavior? Cover (1) textual, build, test and semantic conflicts, common ancestor and intended changes; (2) conflict rates, false-clean merge rate and preservation of branch-specific test oracles; (3) ConflictBench, SAM and recent empirical studies with measured detection and resolution costs; (4) incomplete tests, cross-file effects and nonconflicting textual edits; and (5) isolated agent branches and a pre-adoption merged-behavior experiment preserving both independent requirements. Seed sources to start from (verify them): https://www.sciencedirect.com/science/article/pii/S0164121224001298 ; https://www.sciencedirect.com/science/article/pii/S0164121224001158 ; https://ieeexplore.ieee.org/abstract/document/10992451
