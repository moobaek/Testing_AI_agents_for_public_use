id: R038
title: LLM 요구사항 품질 심사의 신뢰도
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #8 — 품질 점수와 실제 사용자 의도 일치 여부를 분리하고 자동 심사의 한계를 계측한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 06:24
---
Question: Can an LLM judge whether another agent's requirements are good enough, and how should the judge be calibrated? Cover (1) intrinsic writing quality versus stakeholder correctness, rubric scales, agreement, sensitivity, specificity and calibration error; (2) controlled studies of LLM requirement assessment and judge bias with sample sizes, human baselines and negative results; (3) blinded rubric-based evaluation, independent gold labels and uncertainty-aware escalation; (4) verbosity preference, self-preference, correlated errors and inability to establish domain truth from wording; and (5) propose a calibrated multi-criterion checker that returns evidence and abstains when facts are unavailable. Seed sources to start from (verify them): https://link.springer.com/article/10.1007/s00766-026-00462-z ; https://arxiv.org/abs/2406.07791 ; https://arxiv.org/abs/2608.21298
