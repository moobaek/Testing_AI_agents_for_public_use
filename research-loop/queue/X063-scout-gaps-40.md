id: X063
title: 코딩 에이전트의 신선한 회귀 벤치마크
status: collected
common: development-management
domain: development-management
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #40 — 모델이나 에이전트를 교체할 때 공개 점수보다 우리 저장소에서의 실제 수정 품질과 비용을 비교할 수 있어야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should a solo developer benchmark agent-assisted repository changes without contamination or tests that reward a known patch rather than correctness? Cover (1) task creation date, allowed context, hidden tests, scaffold, human effort and information available before execution; (2) pass-at-k, cost per accepted change, regression escape rate and uncertainty equations; (3) reported 2025-2026 benchmark contamination and scaffold effects, with transfer limits from public Python issues to mixed TypeScript and physics work; (4) public SWE-rebench tasks, benchmark reviews and mutation methodology with license checks; and (5) construct sealed post-cutoff tasks and independently adjudicate alternative valid fixes; reject rankings that depend on leaked patches or overly narrow tests. Seed sources to start from (verify them): https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html ; https://epoch.ai/benchmarks/swe-bench-verified/review ; https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca
