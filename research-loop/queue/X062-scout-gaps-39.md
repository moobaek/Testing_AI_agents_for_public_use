id: X062
title: 독립 재빌드와 산출물 출처 검증
status: collected
common: development-management
domain: development-management
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #39 — 검토한 소스와 실제 실행한 산출물이 동일한 계보를 갖는지 독립적으로 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How can a development record prove that a deployed simulator artifact actually corresponds to the reviewed source and build inputs? Cover (1) source digest, artifact digest, dependency, builder identity and attestations visible before deployment; (2) cryptographic digest equality, provenance verification predicates and reproducibility-rate equations; (3) reported rebuild mismatch causes and SLSA assurance requirements, distinguishing reproducibility from trust; (4) public reproducible-builds documentation, SLSA provenance schema and independent rebuild tooling; and (5) build the same pinned revision in two isolated environments and vary timestamps, dependency versions and paths; reject provenance claims that cannot detect a changed input or unexplained artifact mismatch. Seed sources to start from (verify them): https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/faq
