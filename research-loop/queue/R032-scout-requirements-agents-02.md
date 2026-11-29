id: R032
title: 다중 대화의 의도 변경과 확정
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #2 — 사용자의 마지막 확정 의도와 에이전트가 임의로 해석한 중간 제안을 구별할 수 있게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 15:24
note: astra 조사 수집 11-29 06:24
---
Question: How should requirements be reconstructed from a conversation in which the user revises, rejects or narrows earlier requests? Cover (1) dialogue-state, intent revision, supersession, commitment and turn-level accuracy definitions; (2) measured results and corpus statistics from real coding-agent conversations and multi-turn requirements benchmarks; (3) an event-sourced representation of proposed, corrected, withdrawn and confirmed intent with source-turn identifiers; (4) recency bias, contradictory turns, context truncation and mistaken assent; and (5) propose a deterministic procedure that derives the current approved requirement set while preserving earlier versions in our graph. Seed sources to start from (verify them): https://huggingface.co/datasets/SALT-NLP/SWE-chat/blob/main/README.md ; https://arxiv.org/abs/2606.13995 ; https://arxiv.org/abs/2610.13022
