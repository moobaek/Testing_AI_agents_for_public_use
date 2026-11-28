id: X101
title: 표·수식 추출의 구조 보존 검증
status: ready
common: knowledge-retrieval
domain: knowledge-retrieval
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #38 — 문장 인용의 정확성과 별도로 논문 표의 숫자·단위·조건이 파싱 단계에서 잘못 연결되는 문제를 검출한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How can research ingestion preserve units, table headers, merged cells, formulas and page coordinates before evidence retrieval? Cover (1) document element types and source-location provenance; (2) table structure similarity, formula matching, reading-order error and exact numeric/unit accuracy; (3) OmniDocBench results and Docling or other open-source parsing workflows with quantitative speed/quality evidence; (4) multi-page tables, merged headers, OCR digit substitution and multilingual layout failures; and (5) a manually checked engineering-document fixture that blocks incorrect numerical evidence before graph ingestion. Seed sources to start from (verify them): https://github.com/opendatalab/OmniDocBench ; https://arxiv.org/abs/2501.17887
