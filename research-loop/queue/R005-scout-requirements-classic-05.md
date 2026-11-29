id: R005
title: 요구사항 모호성·스멜 탐지
status: collected
common: requirements-engineering
domain: requirements-engineering
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #5 — 문장 스멜을 확정 결함과 구분하고 근거가 있는 수정 후보만 개발 에이전트에 전달한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
collected_at: 2026-11-29 09:56
note: 일반 조사만 올라옴(11-29 08:43–09:03). 시각 4장은 아직 — ChatGPT 자동 활동 감지로 루프 멈춤
---
Question: How reliable are classical natural-language requirements smells and ambiguity detectors at identifying defects that materially change interpretation? Address (1) definitions and taxonomies of lexical, syntactic, semantic and pragmatic ambiguity and requirement smells, with precision, recall and false-positive formulas; (2) empirical performance, datasets, annotation agreement and error analysis for rule-based or statistical detectors; (3) practical use of vague-word lists, pronoun/coreference checks, comparatives and domain dictionaries; (4) false alarms, domain dependence, harmless versus nocuous ambiguity and defects not detectable from text alone; and (5) a severity-ranked linting and clarification workflow with annotated evidence and human override rather than automatic rewriting of approved requirements. Seed sources to start from (verify them): https://arxiv.org/abs/1611.08847 ; https://eprints.whiterose.ac.uk/108938/8/2011_Yang.pdf ; https://link.springer.com/article/10.1007/s00766-021-00367-z
