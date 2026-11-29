id: R034
title: 질문할지 가정할지 결정하는 기준
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #4 — 사람에게 묻는 횟수를 줄이면서 중요한 미확정 조건은 실행 전에 드러내는 판정 규칙을 얻는다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 06:24
---
Question: When should a coding agent ask for clarification instead of choosing a default or acting on an underspecified task? Cover (1) ambiguity, answerability, abstention, expected value of information and cost-sensitive error definitions; (2) underspecified coding and interactive-agent benchmarks with success rates, question counts and comparisons against no-question policies; (3) uncertainty estimation, question selection and explicit assumption logging; (4) unnecessary interruptions, overconfident defaults, artificial user simulators and distribution shifts; and (5) design a risk-based ask/assume/defer rule and evaluation set for our approval queue. Seed sources to start from (verify them): https://aclanthology.org/2026.findings-emnlp.15/ ; https://arxiv.org/abs/2610.13022 ; https://yanyiwei.github.io/projects/underspecified-coding-tasks/index.html
