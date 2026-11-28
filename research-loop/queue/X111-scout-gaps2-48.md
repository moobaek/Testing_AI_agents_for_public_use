id: X111
title: 의존성 취약점의 실제 도달 가능성
status: ready
common: development-management
domain: development-management
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #48 — 빌드 산출물의 출처 검증과 별도로 취약 의존성이 실제 실행 경로에 있는지 근거를 남겨 수정 우선순위를 정한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How should VCCA prioritize dependency vulnerabilities using a versioned SBOM and evidence-backed exploitability status rather than package-presence alerts alone? Cover (1) transitive dependencies, affected versions, reachability, VEX status and artifact identity; (2) dependency/call-path predicates, false-negative and alert-triage metrics; (3) CycloneDX VEX and OSV-Scanner capabilities, quantitative evaluations or reproducible examples and language support; (4) dynamic loading, unsupported analyzers, stale VEX and unknown exposure; and (5) a defensive CI fixture with harmless reachable/unreachable mock vulnerable functions and mandatory review when evidence is incomplete. Seed sources to start from (verify them): https://www.cyclonedx.org/capabilities/vex/ ; https://github.com/google/osv-scanner/blob/main/docs/scan-source.md ; https://owasp.github.io/DevSecOpsGuideline/2-Process/2-3-Build/2-3-2-Software-Composition-Analysis/2-3-2-1-Software-Composition-Analysis/
