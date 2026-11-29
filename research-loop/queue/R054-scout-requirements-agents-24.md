id: R054
title: 작성자와 심사자의 실질적 독립성
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #24 — 작성자와 심사자의 이름만 다르게 하는 것이 아니라 권한과 근거 및 오류의 독립성을 검증한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 07:17
---
Question: What maker-checker separation is needed to prevent agents from accepting their own incorrect requirements or design claims? Cover (1) independence of identity, context, authority and error, conditional false-acceptance rate and correlated-error measures; (2) empirical results on multi-agent failures, LLM evaluators and human oversight with sample sizes and comparisons; (3) role permissions, blinded checking against original intent, independent counterexample production and escalation; (4) shared-model blind spots, reviewer imitation, self-approval through delegated identity and ritualistic approvals; and (5) propose an enforceable requirement-review policy and injected-defect experiment for our maker and checker agents. Seed sources to start from (verify them): https://arxiv.org/abs/2503.13657 ; https://arxiv.org/abs/2608.21298 ; https://link.springer.com/article/10.1007/s43681-026-01147-7
