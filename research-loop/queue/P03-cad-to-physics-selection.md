id: P03
title: CAD 형상에서 물리 모델 고르기 · 복합물리 자동 구성 — 지금 어디까지 가능한가
status: collected
common: common-engine
targets: webgpt, grok
origin: 공통 엔진 평가표 — CAD·위상 의미 6 · 모델 선택 6 · 자동 복합물리 구성 6
submitted_at: 2026-11-28 09:14
webgpt_url: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c7c-0f68-83ee-b6e4-9518df01f491
collected_at: 2026-11-28 10:37
note: astra 조사 수집 11-28 01:37
---
Question: What is the state of the art in going automatically from CAD geometry (B-rep / STEP with regions and face roles) to a selected and composed set of physics models at system level? Cover at least: (a) capturing "simulation intent" on CAD: feature recognition, defeaturing, fluid-volume extraction, face / region semantics, attribute persistence across geometry edits (persistent naming), relevant standards (STEP AP242, AP209, SysML v2, FMI / SSP); (b) automatic generation of lumped or 1-D models from 3-D geometry (thermal networks, pipe networks, vacuum conductance networks) and its documented accuracy; (c) rule-based, ontology-based and learning-based physics-model selection (e.g. OntoCAPE, physics ontologies, knowledge-based engineering, recent LLM or agent approaches to simulation setup) with evaluation results and known failure modes; (d) automatic multi-physics composition: causality and index issues in equation-based languages, co-simulation stability, how tools decide coupling strength and time stepping; (e) how to evaluate such a pipeline — public benchmarks or challenge problems for CAD-to-simulation automation, and metrics beyond "it ran". Give references and a staged roadmap from fixed geometry families to arbitrary topology, stating what is realistic.
