# 지식베이스 시험용 내보내기 (2026-11-29 15:24 KST)

`python3 tools/loop.py kb` 가 만든다. 원문은 `results/` 에 그대로 있고 이 폴더는 사본이다.

- `docs/` — 원문마다 머리말(id · question_id · domain · source · title)을 붙인 문서 1274개. domain 은 logistics · factory-sim · common-engine.
- `questions.jsonl` — 질문 278개. `expected_docs` 가 그 질문으로 찾아져야 할 문서다(같은 질문에 그록 · 웹 GPT 두 개가 있을 수 있다).

쓰는 법: domain 마다 지식베이스를 나눠 싣고, `questions.jsonl` 의 질문으로 검색해 `expected_docs` 가 상위에 오는지 본다. 질문은 영문, 문서는 영문 · 한국어가 섞여 있다.
