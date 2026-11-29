id: X110
title: 설계도와 코드 의존성의 구조 이탈
status: collected
common: development-management
domain: development-management
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #47 — 설계도 판이 표시하는 구조와 실제 코드 구조의 불일치를 자동 검출하고 신규 구조 위반을 차단한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 16:17
note: astra 조사 수집 11-29 07:17
---
Question: How can an executable architecture contract detect forbidden imports, cyclic dependencies and layer erosion in the simulator codebase? Cover (1) intended versus extracted dependency graph, strongly connected components and allowed edges; (2) violation counts, reachability, instability and precision/recall equations; (3) dependency-cruiser rules and recent longitudinal architecture-smell studies with numerical evidence; (4) dynamic imports, aliases, generated code and misleading exceptions; and (5) compare versioned VCCA architecture rules with actual TypeScript/Python dependencies and inject known violations before CI adoption. Seed sources to start from (verify them): https://github.com/sverweij/dependency-cruiser/blob/main/doc/rules-reference.md ; https://www.sciencedirect.com/science/article/pii/S0164121224002152 ; https://onlinelibrary.wiley.com/doi/10.1002/spe.3431
