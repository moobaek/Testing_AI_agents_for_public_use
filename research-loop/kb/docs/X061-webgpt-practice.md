---
id: X061-webgpt-practice
question_id: X061
domain: development-management
source: webgpt-practice
title: 불안정한 회귀시험과 재실행 판정
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #38 — 시험 결과의 우연한 통과를 실제 결함 수정으로 착각하지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X061 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# VCCA X061 — 재실행이 아닌 근거에 의한 회귀 판정: 산업 표준, CI 벤더 및 현장 운영 사례

조사일: 2026-11-29 (한국 시간). Deep Research 미사용. 기존 총론 research-loop/results/X061/webgpt.md (읽은 blob SHA: a46822208cd723bf0a3c7ce68fde2fef8c5a5abe)를 GitHub 플러그인으로 먼저 확인했다. 기존 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X061/webgpt.md . 총론의 논문별 수치·합성 반례·통계 일반론을 재작성하는 대신, 이번 문서는 표준의 검증·형상·문제관리 요건, 상용 CI의 실제 재시도 의미, 기업 운영 지표 및 VCCA에 들어갈 검증 계약을 중심으로 다룬다. 요청된 수식·공개 데이터셋의 적용 범위만 필요한 만큼 다시 명시한다.

## 0. 실무 결론과 범위

**핵심 결론: CI의 녹색 상태, 불안정 테스트 경보, 요구사항 검증 완료, 제품 채택을 각각 독립 상태로 관리하라.** CI 도구의 목표는 개발 흐름 유지인 경우가 많다. 재시도 후 성공을 전체 성공으로 처리하는 기능은 실제 존재하며, 같은 도구군에는 실패를 그대로 차단하는 기능도 존재한다. 어떤 설정도 그 자체로 최초 실패의 무해성을 입증하지는 않는다. 예: Playwright의 재실행 분류와 실패 강제 옵션 https://playwright.dev/docs/test-retries ; https://playwright.dev/docs/api/class-testconfig ; Gradle Develocity의 재시도 정책 https://docs.gradle.com/downloads/gradle-plugin-javadoc/4.3.2/com/gradle/develocity/agent/gradle/test/TestRetryConfiguration.html .

VCCA에는 두 개의 게이트가 필요하다. 개발 흐름 게이트는 조사·수정 작업을 진행할 수 있게 하는 기술적 상태이고, 채택 게이트는 특정 요구사항 및 산출물 버전에 대한 검증 완료 상태이다. CI에서 muted 또는 quarantined라고 하더라도 채택 게이트에서는 검증 의무가 남는다. 산업 운영 사례의 동기: https://handbook.gitlab.com/handbook/engineering/testing/quarantine-process/ ; 검증과 문제 종결을 연결하는 준거: https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public-post-text .

가정: VCCA는 변경, 요구사항, 시험, 검토 결정, 발행 산출물의 관계를 유지하며 Node/TypeScript, Python 및 공장·물류·공통 물리 시뮬레이터를 포함할 수 있다. 실제 설치된 러너 버전, CI 설정, 권한, 플러그인 및 시험의 원가·실패율·결함유출률을 조사한 것은 아니다. 적용 대상이 자동차 기능안전 인증 제품이라고 가정하지 않는다. ISO 및 ASTM의 유료 본문 전체는 확보하지 않았고 공개 범위·공식 소개만 사용했다. Automotive SPICE 4.0의 SWE.6 및 SUP.8/9는 공개 PDF 본문과 해당 페이지 이미지를 대조했다.

구분: [표준]은 해당 문서에 명시된 범위/요구/준거, [관행]은 해당 기업 또는 벤더의 문서화된 기능·운영, [계산]은 명시된 수학적 가정의 유도, [제안]은 VCCA 구현안(미승인), [제한]은 출처의 외삽 불가 또는 not found이다. 벤더 마케팅 자료에서 공개한 성과는 독립 검증 결과가 아니다.

## 1. 표준·가이드가 실무자에게 요구하는 것

| 발행기관 / 연도 / 문서 | 확인된 내용과 VCCA에 대한 해석 | 원문 |
|---|---|---|
| ISO/IEC/IEEE, 2021, 29119-2:2021 Software testing — Test processes | [표준] 조직 및 프로젝트의 시험 관리·수행 프로세스에 적용. [제안] 검증/채택 프로세스의 사전 정의와 운영 책임의 근거로 사용 | https://www.iso.org/standard/79428.html |
| ISO/IEC/IEEE, 2021, 29119-3:2021 Test documentation | [표준] Part 2의 시험 산출물에 대한 문서화 템플릿 범위. [제안] 최초 실패·재실행 로그·판정 계약을 구조화한 시험 결과 보고서로 보존 | https://www.iso.org/standard/79429.html |
| ISO/IEC/IEEE, 2026, 12207:2026 Software life cycle processes | [표준] 소프트웨어 수명주기 공통 틀. 2017판은 공식 카탈로그에서 철회, 2026판 발행. [제안] 유지보수 이후도 검증 의무 추적 | https://www.iso.org/standard/90219.html ; https://www.iso.org/standard/63712.html |
| ISO, 2018, ISO 26262-8 Road vehicles — Functional safety — Supporting processes | [표준] 자동차 기능안전 지원 프로세스 범위. 2018판 공개 카탈로그 및 개정 초안 존재 확인. [제안] 형상·변경·검증의 통제 관점만 참고; VCCA가 규격 준수/인증됐다는 뜻 아님. 구체 재시도 조항: not found | https://www.iso.org/standard/68390.html |
| VDA QMC WG13, 2023-11-29, Automotive SPICE PAM 4.0, SWE.6 / SUP.8 / SUP.9 / SUP.10 | [표준/프로세스 평가 모델] 검증 선택·기록·일관성, 기준선·형상 관리, 문제 추적과 변경 승인에 대한 공개 준거. 상세 적용은 아래 | https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public-post-text |
| ASTM International, 2019 (2024 재승인), E2586-19(2024) Standard Practice for Calculating and Using Basic Statistics | [표준] 이진 관측 자료의 이항 모형, 반복 가능한 표본 수집 및 신뢰구간 등 기초 통계의 적용 범위. [제안] CI 실패율 분모와 표본 수집 계약을 고정. 소프트웨어 flaky 전용 표준은 아님 | https://store.astm.org/e2586-19r24.html |
| NASA, Software Engineering Handbook, SWE-191 Regression Testing, Ver D; SWE-068 Evaluate Test Results, Ver B | [가이드] 변경 후 이전 기능이 유지되는지 재검증하고 시험 결과를 미리 정한 기준으로 비교·평가. [제안] 변경 영향 범위 및 독립적인 결과 평가를 기록 | https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695526/SWE-191%2B-%2BSoftware%2BRegression%2BTesting ; https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604541/SWE-068%2B-%2BEvaluate%2BTest%2BResults |
| NASA OCE, 2024, NASA-STD-7009B Standard for Models and Simulations; 2026, NASA-HDBK-7009B | [표준/가이드] 모델·시뮬레이션 신뢰성 관리 및 사업별 수용 기준의 설정. [제안] 러너의 안정성과 모델의 목적 적합성을 분리하고 승인 기준을 고정 | https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 |

29119 시리즈의 역할 구분을 공식 위원회 소개에서도 확인했다: https://committee.iso.org/sites/jtc1sc7/home/projects/flagship-standards/isoiecieee-29119-series.html . 위 규격이 특정 재실행 횟수, flaky 허용률, false adoption 허용률을 직접 정한다는 공개 근거는 not found. SEMI, VDI, SAE의 해당 질문에 직접 대응하는 공개 flaky-test 판정 표준 및 지정 반복횟수도 not found. 제조설비·제품 분야 규격을 소프트웨어 CI 규격인 것처럼 억지로 적용하지 않는다. ISO/IEC/IEEE 29119의 유료 본문에 대한 상세 조항별 적합성 평가: not found. NASA STD는 NASA 기술 표준이며 이 프로젝트에 법적 의무가 있는 것은 아니다.

### 1.1 Automotive SPICE를 VCCA 데이터 항목으로 번역

가장 직접적인 산업 준거는 VDA QMC, Automotive SPICE 4.0의 SWE.6 (인쇄 p.56–57), SUP.8 (p.81–82), SUP.9 (p.83–84), SUP.10이다. 특히 SWE.6은 검증 환경·순서·판정 기준을 고려하고, 출시 범위에 맞춰 회귀 검증을 선택하고 결과와 요구의 일관성을 관리한다. SUP.8은 기준선과 복구, SUP.9는 원인과 영향 분석 및 이해관계자에 의한 종결을 다룬다. 출처: https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public-post-text . 아래 표는 표준 문구의 복제가 아니라 VCCA 설계 해석이다.

| 프로세스 | VCCA에 필요한 산출물 |
|---|---|
| SWE.6 검증 계획/선택 | requirement@version별 검증 의무, 선택 이유, 제외 이유, 사전 판정 계약, 순서 및 환경 조건 |
| SWE.6 결과·추적 | 각 attempt의 원자료와 결과; 시험 의무→요구 및 결과→시험의 역추적 |
| SUP.8 형상·기준선 | immutable source/build/test/environment/fixture 식별자, 원본 로그 및 기준선 복구 확인 |
| SUP.9 문제 해결 | 최초 실패에 episode ID를 발급; 재현 조건과 영향 범위, 원인·교정 조치, 종결 승인 |
| SUP.10 변경 관리 | flaky 교정 또는 예외 자체도 별도 변경 및 검토 대상으로 연결 |

VCCA의 기존 요구→시험 연결이 존재해도, 해당 연결이 이전 버전의 근거에 닿거나 시험이 skip되었다면 일관성 또는 검증 완료가 증명된 것은 아니다. 따라서 링크 개수보다 버전 일치, 미해결 실패, 검증 범위를 먼저 심사한다. 근거: 같은 VDA 문서의 SWE.6 및 SUP.8. 이것은 실제 적합성 심사 결과가 아니라 설계 매핑이다.

## 2. 현업 정의, 동일 리비전과 채택 당시 근거

Microsoft Azure DevOps는 코드와 실행 환경에 변화가 없는데 결과가 달라지는 시험을 flaky로 정의하고, 같은 파이프라인에서 최초 실패 후 성공하는 사례를 시스템 검출로 다룬다. 반면 Datadog와 Buildkite의 일부 검출 규칙은 같은 커밋 SHA에서 성공과 실패가 관측되는 것을 기준으로 삼는다. 즉 개념 정의와 운영 관측 규칙의 엄밀도가 다를 수 있다. 출처: https://learn.microsoft.com/azure/devops/pipelines/test/flaky-test-management ; https://docs.datadoghq.com/tests/flaky_tests/ ; https://buildkite.com/docs/pipelines/configure/tests/workflows/monitors .

같은 SHA는 실행 대상 및 외부 상태 전체가 같다는 뜻이 아니다. Playwright는 실패한 worker와 browser를 폐기하고 다음 worker를 시작하며, retry 시 테스트가 서버 캐시를 비우도록 작성할 수도 있다. 이 경우 실패→성공은 프로세스 경계 또는 초기 상태 변화에 대한 단서이지 통제된 동일 조건의 반복 관측으로 자동 처리하면 안 된다. 출처: https://playwright.dev/docs/test-retries .

Meta 엔지니어링은 코드 버전, 외부 서비스·설정 등 세상의 상태, 나머지 비결정적 요인을 구분하고, 재시도 사이에 설정 및 외부 서비스 버전을 고정하려고 노력한다고 설명한다. PFS 모델이 개별 실패 원인을 식별할 수 없다고도 밝힌다. 출처: Machalica, Chmiel, Swierc, Sakevych, 2020-12-10, Engineering at Meta, https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/ .

[제안] VCCA에는 관측 상태와 인과 가설을 분리한 다음과 같은 판정표를 둔다.

| 관측 증거 | 조사 상태 | 채택 해석 |
|---|---|---|
| 동일 SHA의 최초 FAIL | OPEN, 원인 UNKNOWN | 보류; 변경 귀책 미확정 |
| 동일 SHA에서 FAIL/PASS, worker 또는 상태가 달라짐 | MIXED, 환경/격리 차이 기록 | 검증 증거 불충분; 실패 해소 아님 |
| 고정 순서 PASS, 오염 선행 시험 직후 FAIL | 순서 의존 의심; 격리와 독립 오라클로 확인 | 제품 계약 위반이면 REJECT, 테스트 오염만 확인되면 보완 시험 필요 |
| 기준 SHA PASS, 후보 SHA에서 같은 유효 조건 FAIL, 독립 오라클이 요구 위반 확인 | 회귀 확인 | REJECT; 다른 시도 PASS 무관 |
| 기준/후보 모두 유효 조건에서 같은 위반 | 기존 결함 확인 | 신규 회귀와 분리하되 발행 계약 위반이면 차단 |
| 외부 runner 사고가 독립 로그로 확인되어 시험이 성립하지 않음 | INVALID, 검증 미충족 | 새 유효 실행 필요 |
| 격리·뮤트·건너뜀 | 검증 공백 OPEN | 대체 근거 또는 제한적 예외 계약 없이는 ACCEPT 금지 |

이 판정표는 표준 자체가 정한 enum이 아니다. 기반: VDA SUP.9의 문제 분석/종결 https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public-post-text ; 격리와 재시도 동작 https://playwright.dev/docs/test-retries ; https://buildkite.com/docs/pipelines/configure/tests/flaky-tests .

### 2.1 한 시도의 증거 봉투(evidence envelope)

최소 필드는 다음과 같다. 현행 VCCA에 이미 구현됐다는 주장이 아니다.

| 묶음 | 기록할 값 |
|---|---|
| 검증 의무 | requirement ID@version, test logical ID와 test/oracle digest, expected result 및 tolerance, selection rule/version |
| 형상 | source/base/candidate SHA, 실제 검증 artifact SHA-256, dependency/lockfile digest, runner/OS/image/runtime/solver version, 외부 서비스와 설정 버전 |
| 조건 | fixture 및 초기 상태 digest, 실제 test order와 선행 테스트 목록, worker ID/parallelism, simulation/order/runner RNG seed 분리, 지원 환경 scope |
| 시도 | run/job/attempt ID, parent attempt, 원본 outcome, exit code, raw result 및 log digest, wall/CPU seconds, 수행 시작·종료 UTC, 실행 누락 사유 |
| 결정 | available_at(검증 결과 및 원자료가 실제 판정자에게 제공된 시각), decided_at, policy/version, evidence IDs, 승인자, 권한 및 예외 조건 |
| 발행 | 정확한 published artifact digest, 출처와 승인된 검증 대상의 일치 여부, 원자료의 보존 만료일·복구 검증 |

근거 및 동기: 형상·복구 VDA SUP.8 https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public-post-text ; GitHub의 빌드 산출물 provenance 검증 https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations ; Meta의 외부 상태 고정 https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/ . provenance는 빌드 출처를 말하는 것이며 시험 통과나 요구 적합을 자동 보증하지 않는다.

## 3. 현장 CI/벤더의 재시도와 격리 정책 — 녹색 의미를 확인하라

| 제품 / 문서 | 실제 문서화된 동작·설정 | VCCA 사용 원칙 |
|---|---|---|
| Microsoft Azure DevOps Services, Flaky test management | [관행] VSTest 재시도 및 실패 job 재실행에서 혼합 결과를 표시; branch로 flaky 상태 공유; 수동 해제; 필요시 flaky 실패 suppress 및 pass% 분모 제외. 기본은 troubleshooting. 기능은 cloud 서비스 대상 | 분류를 VCCA 원장으로 수집하되 suppress로 인한 결과 누락 및 branch 전파를 채택 근거로 사용 금지. https://learn.microsoft.com/azure/devops/pipelines/test/flaky-test-management |
| Microsoft VSTest@3 | [관행] rerunFailedTests 기본 false. 켠 경우 문서의 rerunMaxAttempts 기본 3, 실패율 임계값 30%, 개수 방식 한도 5건. 실패가 대량일 때 재시도를 막는 운용 설정 | 이 숫자는 검증의 안전 보증이 아니라 작업 제어값. 대량 실패를 무효로 자동 분류하지 말 것. https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/vstest-v3?view=azure-pipelines |
| Microsoft Playwright Test | [관행] 기본 retry 없음. 처음 PASS는 passed, 재시도 PASS는 flaky, 끝까지 실패는 failed. failOnFlakyTests는 v1.52부터 제공, true이면 flaky도 종료 오류 | Node E2E에 유용. 필수 검증은 failOnFlakyTests:true; 첫 실패 trace 보존. https://playwright.dev/docs/test-retries ; https://playwright.dev/docs/api/class-testconfig |
| Cypress App | [관행] 일반 재시도는 최초 성공에서 멈춰 최종 passing. 실험적 detect-flake-but-always-fail은 실패 시도가 있으면 최종 실패를 유지; 별도로 성공 횟수 threshold 전략 제공 | 실험 기능이라 runner 버전별 검증 후 사용. 실험 옵션 또는 래퍼로 실패 보존. https://docs.cypress.io/app/references/experiments |
| Gradle Develocity Gradle plugin 4.3.2 | [관행] failOnPassedAfterRetry 기본 false, true 선택 가능. failOnSkippedAfterRetry 기본 true. ignoreFailures 설정이 우선할 수 있음 | Java 모듈에서는 설정의 실제 효력을 확인. 녹색 task exit만 믿지 않음. https://docs.gradle.com/downloads/gradle-plugin-javadoc/4.3.2/com/gradle/develocity/agent/gradle/test/TestRetryConfiguration.html |
| GitLab 자체 개발 Handbook / Docs | [관행] RSpec 실패를 별도 프로세스에서 1회 재시도. 반복적으로 불안정한 시험은 이슈, 담당자, stack trace, pipeline link와 함께 격리하고 교정 | 상태 누출 재현과 이슈 생명주기는 채택. 격리로 요구 검증을 자동 완료하지 않음. https://docs.gitlab.com/development/testing_guide/unhealthy_tests/ ; https://handbook.gitlab.com/handbook/engineering/testing/quarantine-process/ |
| Buildkite Test Engine | [관행] transition count, passed-on-retry, probabilistic flakiness 등 경보; muted는 실행/관측을 계속하지만 빌드는 차단하지 않음, skipped는 관측이 없음; 알림·복구 작업 지원 | 관측 계속하는 진단 트랙과 요구 검증 게이트 분리. https://buildkite.com/docs/pipelines/configure/tests/workflows/monitors ; https://buildkite.com/docs/pipelines/configure/tests/flaky-tests |
| Datadog Test Optimization | [관행] 같은 커밋의 혼합 결과, 최초/최근 flake 및 실패율을 표시; 30일 실패 없으면 flaky 표에서 제거. Early Flake Detection은 5분 초과 시험을 재시도 대상으로 삼지 않는 제한을 문서화 | 표시가 없어져도 근거 원장은 삭제하지 말 것. 장시간 시뮬레이션은 별도 표본 설계. https://docs.datadoghq.com/tests/flaky_tests/ ; https://docs.datadoghq.com/tests/flaky_tests/early_flake_detection/ |
| Google Android Developers, Big test stability / CI features | [관행] 동기화 문제는 명시적 대기 조건으로 교정; device 연결/부팅/checkout 장애에 따라 시험, task, workflow 등 재시도 범위 구분; flaky는 계속 수정 | 실제 제품 timeout과 실행기 timeout을 서로 다른 증거로 판정. https://developer.android.com/training/testing/instrumented-tests/stability ; https://developer.android.com/training/testing/continuous-integration/features |
| Google Bazel팀 사례, Buildkite, 2022 | [관행] --flaky_test_attempts=3 예시; 일부 통과하면 전체 invocation은 성공할 수 있으나 BEP와 output에 FLAKY 기록 | 같은 동작을 허용하더라도 VCCA는 BEP의 원시 실패를 수집. 3회는 운영 예시. https://www.buildkite.com/resources/blog/how-bazel-built-its-ci-system-on-top-of-buildkite/ |

GitLab Handbook은 임시 격리와 문제 해결 기한을 운영 절차로 둔다. 예를 들어 장기 격리된 시험은 매주 진척을 갱신하고 3개월 안에 해결하거나 제거하도록 서술한다. GitLab의 flaky 파일 대응 문서에는 24시간 내 수정, 이후 심각도 격상, Verification에서 3일 무실패 후 자동 이슈 종결이라는 업무 규칙도 보인다. 출처: https://handbook.gitlab.com/handbook/engineering/testing/quarantine-process/ ; https://handbook.gitlab.com/handbook/engineering/testing/flaky-tests/ . 이는 해당 회사의 업무 SLA이지 신뢰구간이 아니다. VCCA에서는 이슈 종결과 검증 근거 복원은 독립적으로 검사하고, 치명적 검증 의무는 무관측 일수로 승인하지 않는다.

Buildkite의 passed-on-retry 모니터는 같은 SHA에서 혼합 결과를 탐지하고, 이후 7일 또는 해당 시험 100회 실행 중 먼저 도래하는 조건까지 새 passed-on-retry 사건이 없다면 복구 작업을 수행한다고 설명한다. Transition count의 window는 API에서 2–1000, 경보/복구 threshold는 0–1로 설정할 수 있다. 출처: https://buildkite.com/docs/pipelines/configure/tests/workflows/monitors ; https://buildkite.com/docs/apis/rest-api/test-engine/workflows . 이 값들의 보편적 검증 안전성은 not found. 시험이 실행되지 않아 경보가 없어진 것과, 충분한 독립 검증의 무실패를 구분해야 한다.

### 3.1 VCCA 권고 설정 예 (제품 설정은 실제 실행하지 않음)

Playwright v1.52 이상을 사용할 경우 진단 재시도 1회와 실패 차단을 병행하는 구성 예:

    import { defineConfig } from '@playwright/test';
    export default defineConfig({
      retries: 1,
      failOnFlakyTests: true,
      use: { trace: 'retain-on-failure' }
    });

재시도 횟수 1은 VCCA 연구용 예시이지 최적값이 아니다. 실제 프로젝트에서 trace 수집/보존을 시험해야 한다. 설정 근거: https://playwright.dev/docs/test-retries ; https://playwright.dev/docs/api/class-testconfig . 재시도 실행과 별도로 원래 worker 상태, 선행 시험, 서버 상태를 통제한 진단 배치를 둔다.

[제안] 타 러너에는 결과 정규화 계층을 만들어 아래 값을 보낸다. retries=0인 엄격 채택 lane과 진단 lane을 병행해도 된다. 기존 파이프라인과 발행 게이트를 연결할 때에는 다음 불변식을 검증한다.

    observed_failures = all_attempts.filter(valid && outcome == FAIL)
    if observed_failures.any() and not independently_resolved:
        adoption = HOLD
    if confirmed_requirement_violation:
        adoption = REJECT
    if required_obligation_missing_or_stale:
        adoption = HOLD unless already REJECT

위는 설명용 의사코드. 별도의 승인된 예외 상태(WAIVER)와 실제 발행 여부는 독립 기록한다. 처음부터 필수 의무가 미실행 또는 누락인 경우도 HOLD. 근거: https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604541/SWE-068%2B-%2BEvaluate%2BTest%2BResults ; https://handbook.gitlab.com/handbook/engineering/testing/quarantine-process/ .

### 3.2 GitHub/GitLab의 감사에서 실제로 놓칠 수 있는 데이터

| 함정 | 공식 동작 | VCCA 보완 |
|---|---|---|
| 녹색 required check | GitHub는 success뿐 아니라 skipped/neutral도 성공 취급. 조건에 의해 생략된 job은 성공 상태를 보고할 수 있음. 최신 SHA 및 merge SHA의 차이도 있음 | required gate는 독립 job으로 만들고 모든 필수 의무의 결과 존재와 검증 대상 digest 일치를 확인. https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks |
| 중복 테스트 이름 | GitLab JUnit XML의 같은 테스트 이름은 첫 번째만 채택, 중복은 무시. 파일당 30 MB 미만, job 전체 100 MB 미만이라는 제한도 있음 | retry attempt ID를 원본 별도 JSON/NDJSON에 부여. 보고 UI는 투영이며 근거 원장이 아님. https://docs.gitlab.com/ci/testing/unit_test_reports/ |
| 보존 기간 | GitHub 조직/저장소 공식 문서: 기본 90일, 공개 저장소 설정 1–90일, 비공개 1–400일. 2026-10-01부터 checks/workflow runs/commit statuses에도 보존 정책 적용 | 승인 시점에 증거를 별도 보존소로 내보내고 digest·복구 여부를 남김. 실제 저장소 설정은 not found. https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository ; https://docs.github.com/en/organizations/managing-organization-settings/configuring-the-retention-period-for-github-actions-artifacts-and-logs-in-your-organization |
| flaky 표가 사라짐 | Datadog 표에서 30일 실패 없으면 자동 제거; 수동 제거 가능 | 시각과 사유를 별도 상태 변경 이벤트로 기록, 원본과 과거 결정을 보존. https://docs.datadoghq.com/tests/flaky_tests/ |
| 분류 방식 변경 | Azure DevOps 시스템/커스텀 검출 방식 전환 시 기존 flakiness 이력 삭제 경고 | 정책 변경 전/후 분류 이력 및 버전 독립 보관. https://learn.microsoft.com/azure/devops/pipelines/test/flaky-test-management |

[제안] GitHub API나 녹색 표시만 다시 읽는 방식으로는 과거 결정의 재현성을 보장할 수 없다. 채택 시점에 원자료를 회수하고 immutable manifest로 봉인하며, 원자료의 접근성과 정책 버전을 주기적으로 시험한다. 빌드 provenance의 확인은 공급망 출처 검증에 사용하되 검증 의무의 판정 증거를 추가로 연결한다. 근거: https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations ; https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/manage-attestations ; VDA SUP.8 https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text .

## 4. 실무 수치와 전이 한계

총론에 있는 Google 2016, Java/Python/Jest 학술 표본 수치는 반복하지 않는다. 아래는 추가 기업 공개 사례 및 벤더 자료이며, 출처마다 단위와 탐지 규칙이 다르다.

| 저자/연도/발행처 | 보고 수치 / 분모 | 해석과 한계 / URL |
|---|---|---|
| Xiaoyang Tan, Sergey Balabanov, Yushan Lin, 2024-06-04, Uber Engineering, Flaky Tests Overhaul at Uber | Go monorepo 약 1,000개/600,000개; Java 약 1,000개/350,000개. 단순 나눗셈으로 각각 약 0.167%, 0.286%. 일상 약 2,500건 이상의 변경 검증, 변경당 평균 10,000개 이상의 시험 | 검출·관리된 flaky test 수/전체 시험 규모; 전수 독립 반복으로 얻은 진짜 유병률이나 실행별 실패율 아님. 도입 전후 정확한 false adoption 및 탐지 민감도/특이도: not found. https://www.uber.com/gb/en/blog/flaky-tests-overhaul/ |
| Carlos Valdez, Frank Chen, 2022-02-18(2022-08-23 갱신), Engineering at Slack, Balancing Safety and Velocity in CI/CD at Slack | Webapp에서 PR 단위 flaky 지표 약 50%→5% 미만; commit 제출→시험 완료 p95 30분 초과→18분 미만; 고객 신고로 본 결함 증가가 측정되지 않았다고 보고 | PR에서 한 번이라도 flaky가 나타나는 지표(개별 시험률 아님). Hacklang backend/TypeScript frontend, 파이프라인 단계 변경의 결합 효과. 결함 주입에 대한 FG 상한 및 무작위 실험은 not found. https://slack.engineering/balancing-safety-and-velocity-in-ci-cd-at-slack/ |
| Trunk, 2024, 벤더 기술 블로그 What we learned from analyzing 20.2 million CI jobs in Trunk Flaky Tests — part 2 | private beta에서 20.2 million uploads 처리, 약 2.4K flaky로 분류한 시험 | 분모가 upload와 distinct test로 달라 두 숫자를 나누어 prevalence를 구하면 안 됨. 전체 distinct test 수 및 truth-labeled 검출력: not found. https://trunk.io/blog/what-we-learned-from-analyzing-20-2-million-ci-jobs-in-trunk-flaky-tests-part-2 |
| Mateusz Machalica, Wojtek Chmiel, Stanislaw Swierc, Ruslan Sakevych, 2020-12-10, Engineering at Meta | 수백만 시험에 대한 실시간 PFS 모니터링 가능하다고 보고 | 운영 규모에 대한 회사 보고이며 독립 검증된 VCCA FG/FR·유병률 아님. https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/ |
| Buildkite, 2026-08-06/12 및 2026-10-16, 공식 제품 변경 기록 | 분기·태그·책임자 및 기간별 test reliability/duration, API와 에이전트용 list_tests; suite-level flake 추세 | 최신 제품에서 관측·요약 기능이 지원됨을 확인. 탐지 정확도와 오채택 안전성 수치는 not found. https://www.buildkite.com/resources/changelog/390-analyze-test-reliability-and-performance-with-the-test-engine-api/ ; https://buildkite.com/resources/changelog/391-buildkite-mcp-server-can-now-find-your-slowest-and-flakiest-tests/ ; https://buildkite.com/resources/changelog/426-spot-slow-and-flaky-tests-faster-from-your-test-suite-summary/ |

Uber는 이전 Java 중심 분석기의 이유·이력 가시성 부족, 언어별 모델 불일치, 책임 없는 무시를 문제로 보고하고 Testopedia에서 FQN과 realm 기반 시험 식별, 통계·상태 변화 조회, 담당팀 이슈 발행으로 개선했다. VCCA의 test ID는 파일/함수 이름만이 아니라 runner realm과 parameter identity를 포함하도록 제안한다. 출처: https://www.uber.com/gb/en/blog/flaky-tests-overhaul/ .

Slack의 단계 분리 방식은 개발 흐름과 후속 검증을 분리하는 사례이다. 그렇다고 낮은 위험도로 분류된 시험을 아예 미수행해도 안전하다는 뜻은 아니다. VCCA에서는 병합/실험 실행 허용과 제품 산출물의 최종 발행을 별도 결정으로 다룬다. 출처: https://slack.engineering/balancing-safety-and-velocity-in-ci-cd-at-slack/ .

### 4.1 통계가 없는 실무 KPI를 분모로 분해

[제안] 관측 기간 W, 시험 ID 집합 T_W(기간에 최소 한 번 유효 실행), 같은 revision 및 조건 그룹에서 FAIL과 PASS가 모두 관측된 시험 집합 M_W, 최초 실행이 유효한 변경/검증 사례 집합 C_W로 놓는다.

$$
P_{test}=\frac{|M_W|}{|T_W|},\qquad
P_{change}=\frac{\sum_{c\in C_W} \mathbf 1(\text{c에 혼합 결과가 1개 이상})}{|C_W|}.
$$

$$
P_{firstfail}=\frac{K_{\rm firstfail}}{N_{\rm firstvalid}},\qquad
P_{recovered}=\frac{K_{\rm failed\ first,\ later\ pass}}{N_{\rm firstfail,\ retried\ valid}}.
$$

$$
Coverage_{retry}=\frac{N_{\rm firstfail,\ retried\ valid}}{K_{\rm firstfail}}.
$$

모든 N,K, 집합 크기는 건수이고 비율은 무차원(% 표기는 100을 곱함). K_firstfail은 최초 유효 FAIL 사례 수, N_firstvalid는 최초 유효 실행 사례 수, N_firstfail,retried valid는 최초 FAIL 뒤 유효 재실행이 한 번 이상 있는 사례 수. P_recovered는 재시도 대상으로 선택된 실패의 관측 회복률이지 무해율이 아니다. P_test는 반복 관측 기회가 없는 시험까지 분모에 넣어 실제 잠재 prevalence를 낮게 나타낼 수 있으므로, 2회 이상 동일 그룹에서 실행된 시험 수와 그 비율도 병기한다. 분모가 0이면 NA. 근거: 서로 다른 분모의 사례 https://www.uber.com/gb/en/blog/flaky-tests-overhaul/ ; https://slack.engineering/balancing-safety-and-velocity-in-ci-cd-at-slack/ ; 같은 commit 혼합 판정 https://buildkite.com/docs/pipelines/configure/tests/workflows/monitors . 식은 VCCA용 정의.

언어별 전이 제한: Uber Go/Java와 Slack Webapp/E2E를 VCCA Node 단위시험, Python 통합 시험, 물리 solver 또는 물류 재생에 같은 확률로 적용할 수 없다. 원인 종류, 테스트 크기, CI 환경, 반복 기회가 다르기 때문이다. VCCA 현지 측정, 언어별 detection recall·precision, 비용 단가, 진짜 flaky 유병률: not found.

## 5. 실패율, 재시도 탐지력, 비용 — 운영 수치를 검증 계약으로 바꾸는 방법

학술 총론의 전체 통계 해설을 반복하지 않고, 실무 기본값이 뜻하는 위험을 계산한다. ASTM E2586은 이진 표본의 반복 가능성과 데이터 품질을 강조한다. SciPy 공식 매뉴얼은 exact(Clopper–Pearson) 및 Wilson 구간을 제공한다. 근거: https://store.astm.org/e2586-19r24.html ; https://docs.scipy.org/doc/scipy-1.15.0/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html . 통계 저자/연도/학술지는 이 라이브러리의 참고문헌에 명시된 Wilson, 1927, JASA 22:209–212 및 Clopper·Pearson, 1934, Biometrika 26:404–413이다. 현업 게이트와 수식의 관계를 설명하기 위한 참고로만 사용.

### 5.1 고정된 실행에서의 이항 실패율

독립이고 일정한 실패확률 p를 갖는 유효 시험 n회에서 k회 FAIL이면

$$
K\sim \mathrm{Binomial}(n,p),\quad \hat p=k/n .
$$

Wilson 양측 1−α 신뢰구간:

$$
[L_W,U_W]=\frac{\hat p+z^2/(2n)\ \pm\ z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n},
\qquad z=\Phi^{-1}(1-\alpha/2).
$$

Φ는 표준정규 누적분포, α는 오류확률, z·p·p̂는 무차원, n 및 k는 독립 유효 반복 횟수. 안전 게이트에는 단측 exact 구간을 사용할 수 있다.

$$
U_{CP}(k,n;\alpha)=
\begin{cases}
B^{-1}(1-\alpha;k+1,n-k)&0\le k<n\\
1&k=n .
\end{cases}
$$

B⁻¹은 베타분포 분위수. k=0이면 U=1−α^(1/n). n=0은 정의되지 않는다. 양측 CP는 각 꼬리에 α/2를 배정한다. 근거: https://docs.scipy.org/doc/scipy-1.15.0/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html . 반복 시 성공에서 멈추거나 같은 worker의 공유 오염이 지속되면 고정 n의 독립 이항 모형을 무조건 적용하지 않는다.

실무 검증용 예시(설치 SciPy 버전 고정 후 검증):

    from scipy.stats import binomtest
    ci = binomtest(k=0, n=100, alternative="less").proportion_ci(
        confidence_level=0.95, method="exact")
    print(ci.high)

이는 단측 실패율 상한을 요청하는 구현 예이다. SciPy API 지원 근거: 위 공식 매뉴얼. 실제 이 코드를 해당 프로젝트 CI에서 실행하지 않았다.

### 5.2 진단 재시도와 게이트에 대한 수치

n은 첫 실행을 포함한 총 고정 시도, r은 최초 실패 뒤 허용하는 추가 재시도 수, n=r+1. 가정: 유효 입력/조건의 사전등록 분포에서 독립 Bernoulli(p).

$$
P(\text{최소 한 번 FAIL})=1-(1-p)^n,\quad
P(\text{PASS와 FAIL 모두})=1-p^n-(1-p)^n .
$$

최초 실패가 이미 관측된 이후 r번 재시도하여 한 번 이상 성공할 조건부 확률은 1−p^r이다. 최소 실패확률 p_min의 탐지력을 1−β 이상으로 하려면 n≥ceil(log β/log(1−p_min)). β는 탐지 실패 허용확률, 모두 무차원. 수식은 이항 모형에서 유도한 값이다. 근거: https://store.astm.org/e2586-19r24.html ; https://docs.scipy.org/doc/scipy-1.15.0/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html .

| 설정/예시 | 독립 n회에서 p=5% 탐지력 | 0 FAIL인 경우 95% 단측 상한 | 주의 |
|---|---:|---:|---|
| 1회, 재시도 없음 | 5.00% | 95.00% | 최초 실행 단독 |
| 최초 + 추가 1회(총 2회 고정 관측) | 9.75% | 77.64% | GitLab 사례의 1회 retry와 유사한 예이나 실제 재시도 선택 규칙은 다름 |
| 총 4회 고정 관측 | 18.55% | 52.71% | Playwright retries:3에 상응하는 최대 횟수; 실제로는 처음 성공에서 종료 |
| 100회 고정 관측 | 99.41% | 2.95% | Buildkite 100회 복구 조건을 통계 시험으로 오해하지 않음 |
| 299회 고정 관측 | 약 100.00% | 0.997% | 독립 표본에서 1% 상한을 충족하는 최소 무실패 n |

위 수치는 p=0.05 및 α=0.05의 위 식으로 계산한 예시이지 회사의 측정 결과가 아니다. 운영 설정 근거: https://docs.gitlab.com/development/testing_guide/unhealthy_tests/ ; https://playwright.dev/docs/test-retries ; https://buildkite.com/docs/pipelines/configure/tests/workflows/monitors . 마지막 행은 5% 실패 탐지력 기준과 1% 상한 기준을 서로 구분한 것이다.

### 5.3 현장 경보 점수와 이항 신뢰구간의 차이

Buildkite transition count는 설정 window w로 결과 전환 수를 정규화한다. 문서의 w=5, PPFFF의 score 0.2, FFFFF의 0이라는 예를 다음과 같이 표현할 수 있다.

$$
S_{\rm trans}=\frac{\sum_{i=2}^{m}\mathbf 1(X_i\ne X_{i-1})}{w},\qquad m\le w .
$$

X_i는 유효한 성공/실패 결과, m은 window 내 관측 수, w는 설정된 window 길이(건), score 무차원. 이는 결과가 바뀌는 경보 지표이지 결함 확률이 아니다. 여러 commit의 실제 회귀와 수정도 전환을 만들 수 있다. source: https://buildkite.com/docs/pipelines/configure/tests/workflows/monitors .

Meta PFS는 상태가 나쁜 확률 p_b와 좋은 상태에서 비결정적 실패할 확률 p_f를 분리한다. 단순화한 상태 모형에서 나쁜 상태가 항상 FAIL이라면 P(FAIL)=p_b+(1−p_b)p_f. 좋은 상태를 고정한 반복에서만 p_f가 단독 실패율이 된다. 이 식은 두 상태 모형의 전체확률 법칙을 사용한 설명이며 실제 Meta의 전체 Bayesian 모델을 그대로 재현한 것이 아니다. 저자들은 해당 모델로 개별 실패 원인을 판별할 수 없음을 밝힌다. 출처: https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/ . VCCA에서는 PFS 또는 transition count를 우선 조사 순위에만 쓰고 자동 채택 점수로 사용하지 않는다. 실제 PFS posterior의 VCCA calibration: not found.

### 5.4 거짓 녹색·거짓 적색 비용: 생산성 개선만으로는 부족

정답 독립 오라클로 G=1(실제 요구 위반), G=0(요구 충족)을 정의한다. A=1은 채택 또는 예외를 통해 실제 발행함, A=0은 차단. q=P(FAIL|G=1), p=P(FAIL|G=0), π=P(G=1). FG=P(A=1|G=1), FR=P(A=0|G=0). 관측 FG=결함 사례 중 발행 건수/결함 사례 수, FR=정상 사례 중 차단 건수/정상 사례 수. HOLD와 영구 거절을 별도 보고한다. 독립 고정 조건 모형에서:

| 정책 | FG | FR |
|---|---|---|
| 최초 실행만 채택 판단 | 1−q | p |
| 최대 n회 중 한 번이라도 PASS면 채택 | 1−q^n | p^n |
| n회 모든 시험 PASS일 때만 채택 | (1−q)^n | 1−(1−p)^n |
| 최초 실패 보존 + 독립 원인 확인 + 보완 검증 | 현지 실측 | 현지 실측 |

[계산] q=0.5인 간헐적 회귀 및 p=0.05인 정상 제품의 테스트 불안정을 가정하면 최대 4회 중 성공 채택 정책의 FG는 93.75%, FR은 0.000625%이다. 1회 정책의 FG=50%, FR=5%. 결정론적 회귀(q=1)는 같은 오라클·조건으로 반복하면 양 정책 FG=0이다. 따라서 결정론적 회귀만 주입하면 retry-until-green의 해를 놓칠 수 있다. 외부 실측값이 아닌 자체 모형 계산이며, 재시도 정책의 실제 존재 근거: https://docs.cypress.io/app/references/experiments ; https://playwright.dev/docs/test-retries .

비용 계약:

$$
E[L]=\pi C_{FG}FG+(1-\pi)C_{FR}FR+
c_{\rm cpu}E[T_{\rm cpu}]+c_{\rm person}E[T_{\rm person}]+c_{\rm delay}E[H].
$$

C_FG와 C_FR은 사례당 결함 유출 또는 잘못 차단 비용(통화/사례), c_cpu는 CPU-hour당 비용, c_person은 조사 인시당 비용, c_delay는 지연 hour당 비용, T_cpu/T_person/H는 해당 단위의 시간(사례당), E[L]은 통화/판정 사례. 차단 비용에서 이미 계산한 지연·조사 항목은 빼 중복을 방지한다. 치명적 실패는 비용 상쇄가 허용되지 않는 별도 제약으로 두도록 제안한다. 우선 비용 대신 CPU초·사람분·지연초를 기록하면 단가 없이도 자원 사용을 비교할 수 있다. 현지 π, C_FG, C_FR, 비용 최적 retry 횟수: not found. 현장 운영 동기: https://www.uber.com/gb/en/blog/flaky-tests-overhaul/ ; https://slack.engineering/balancing-safety-and-velocity-in-ci-cd-at-slack/ .

## 6. 공개 IDoFT / iDFlakies의 실무 도입 판단

요청된 IEEE ICST 2019 시드 https://ieeexplore.ieee.org/abstract/document/8730188/ 는 이번 직접 열기에 실패했다. 기존 총론이 검증한 저자 공개 논문: Lam, Oei, Shi, Marinov, Xie, 2019, IEEE ICST, iDFlakies, https://doi.org/10.1109/ICST.2019.00038 ; https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf . 이번에는 학술 검출률 재분석 대신 저자 도구 페이지와 저장소 README를 다시 열었다. https://mir.cs.illinois.edu/winglam/software.html 는 2,000개 이상 발견, 500개 이상 수정이라는 역사적 스냅샷과 iDFlakies 400개 이상 발견을 안내한다. 조사일 현재의 전체 행 수는 직접 집계하지 않았으므로 not found.

IDoFT는 Maven용 pr-data.csv, Gradle용 gr-data.csv, Python용 py-data.csv를 명시하고, 프로젝트 URL, 발견 당시 SHA, fully qualified test name 또는 pytest test name, category를 기록한다. 공개 CSV 스키마와 기여 규칙의 근거: https://github.com/TestingResearchIllinois/idoft . 이 정보는 특정 결함 재현과 교정 이력을 가져오는 데 유용하지만 검출된 사례 중심으로 구성되어 정상 모집단 또는 실제 회귀 대조군의 비율을 알려 주지 않는다.

iDFlakies 공식 README는 Linux 계열 및 Maven/Gradle 프로젝트용 실행을 안내한다. Maven quickstart 예시의 dt.randomize.rounds=10은 도구 동작 예이며 10회로 모든 flaky가 검출된다는 뜻이 아니다. 근거: https://github.com/UT-SE-Research/iDFlakies . Node/Python/simulator에 직접 사용할 공식 native runner 및 그 검출력: not found.

| 대상 | 직접 활용 가능성 | 실무 대안과 확인할 점 |
|---|---|---|
| Java/Maven/Gradle | IDoFT 사례 및 iDFlakies 후보. Linux에서 저장소 README 기준으로 실행 검증 필요 | 원본 SHA와 tool version을 고정. https://github.com/TestingResearchIllinois/idoft ; https://github.com/UT-SE-Research/iDFlakies |
| Node/TypeScript | IDoFT 공식 Node 전용 사례 CSV 및 iDFlakies 직접 실행: not found | Jest의 randomize/seed 등은 기존 총론 확인 사항; Playwright retry outcome 및 강제 실패 옵션, Cypress 진단 옵션, 벤더 collector를 활용. https://jestjs.io/docs/cli ; https://playwright.dev/docs/test-retries ; https://playwright.dev/docs/api/class-testconfig ; https://docs.cypress.io/app/references/experiments |
| Python | IDoFT py-data.csv 사례 활용 가능, iDFlakies 직접 실행 not found | pytest의 시험별 임시 디렉터리, 순서 도구, 프로세스 격리, 고유 basetemp. Datadog Python SDK의 flaky retry count 기본 5는 운영 설정일 뿐. https://docs.pytest.org/en/latest/how-to/tmp_path.html ; https://github.com/pytest-dev/pytest-random-order ; https://docs.datadoghq.com/tracing/trace_collection/library_config/python/ |
| 시뮬레이터 (물류/공장/공통 물리) | 공식 native dataset 및 runner, 검출력: not found | VCCA 자체 어댑터로 초기 상태/solver version/seed/order/digest를 기록. NASA M&S 수용 기준 원칙 참고. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 |
| 다중 러너 통합 | Buildkite 공식 사이트는 Jest, Cypress, pytest 등 collector 및 JUnit XML을 안내 | 외부 대시보드와 별개로 시도별 원장 보존, 버전별 muted/skipped 동작 확인. https://buildkite.com/platform/test-engine/ ; https://buildkite.com/docs/pipelines/configure/tests/flaky-tests |

[제안] 외부 사례의 수집 manifest는 dataset commit, row ID, source revision, test path, category, license/접근 조건, repro command, 실제 실행환경, run hashes, patch 및 사전/사후 비교를 포함한다. 실행 불가능한 데이터는 재현 성공에 포함하지 않으며 not reproduced로 표시한다. tool 적용 실제 설치/실행 성공률은 not found. 특정 공개 저장소의 최신 IDoFT 행 수 및 라이선스 검증·VCCA 직접 이식 결과: not found. 벤더 collector가 그 언어의 데이터를 받는 것과 해당 언어에서 OD를 원인 진단할 수 있다는 것은 별개이다.

## 7. 실무 재현·문제 관리, 선택적 재검증과 감사

### 7.1 현장 runbook 제안

| 순서 | 실행 / 수용 조건 |
|---|---|
| 1. 실패 접수 | CI 첫 FAIL과 관련 시험 의무에 episode ID 부여. 원본 artifact/digest와 환경 고정. 실패 자체에 대한 HOLD |
| 2. 영향 분류 | 새 변경, 기존 제품 결함, 시험 오염, 실행기 사고의 가설을 열어 둠. timeout이 제품 성능 요구 위반인지 구분 |
| 3. 정확 재현 | 새 프로세스의 동일 입력 재생과 원래 worker/선행 상태 재현을 별개 실행. 상태 변경 여부 남김 |
| 4. 통제 실험 | 기준/후보 × 원래/뒤집힌 순서 × 허용 환경. 시뮬레이션 seed와 order seed 분리. 독립 오라클로 실제 위반 판정 |
| 5. 원인 교정 또는 격리 | 테스트 수정, 제품 수정, runner 복구, 또는 책임자·범위·만료일을 가진 임시 격리. 제품 검증 의무가 격리로 소멸하지 않음 |
| 6. 검증·종결 | 교정 전후에 문제 조건에서 재현/해소를 확인. 영향 받은 다른 시험 의무를 새로 검증. 확인된 회귀는 REJECT. 승인된 예외는 WAIVER |
| 7. 발행·감사 | 결정 당시 증거 봉투를 봉인하고 현재 근거와 구별. 발행 artifact digest와 검증 대상 일치 검증 |

근거와 운영 모티프: VDA SUP.9 및 SWE.6 https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text ; GitLab 문제·격리 https://handbook.gitlab.com/handbook/engineering/testing/quarantine-process/ ; Android의 원인별 재시도 https://developer.android.com/training/testing/continuous-integration/features . 정책은 제안이며 실행 결과가 아니다.

### 7.2 변경 영향과 검증 선택

NASA SWE-191 및 VDA SWE.6은 변경 영향 및 출시 범위에 따른 회귀 검증 선택의 근거가 된다. Develocity의 Predictive Test Selection은 학습한 과거 시험-코드 관계를 이용하여 실행할 시험을 고르며 flaky retry 기능과 연계할 수 있다. 벤더의 기능 설명이지 선정되지 않은 모든 시험의 무결함 보증은 아니다. 출처: https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695526/SWE-191%2B-%2BSoftware%2BRegression%2BTesting ; https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text ; https://docs.gradle.com/develocity/predictive-test-selection .

[제안] 변경 집합 Δ와 관계 그래프에서 예상 영향 검증 의무 집합 O(Δ)를 만들고, 근거 일치가 확인된 영향 외 의무는 현재 근거를 재사용한다. 관계 미상/형상 불일치/오라클 변경/환경 변경은 영향 범위를 확장하며 정기 전체 시험과 비교한다. 비선택에 대해서도 이유를 남긴다.

$$
C_{\rm selected}=\frac{|O(\Delta)\cap S|}{|O(\Delta)|},\qquad
C_{\rm evidence}=\frac{|\{o\in O_{\rm release}: \operatorname{Satisfied}(o,t,r)\}|}{|O_{\rm release}|}.
$$

S는 실행 선택된 검증 의무 집합, O_release는 발행 범위 전체 필수 의무, t는 평가 시각, r은 발행 기준 형상. Satisfied는 유효한 현재 근거에 의해 계약이 만족되고 열린 실제 실패 또는 증거 누락이 없음을 뜻한다. 비율은 무차원, 분모는 테스트 실행 건수가 아니라 의무 ID 수. 분모 0이면 NA이며 무검증 성공이 아니다. C_selected=1도 O(Δ) 누락 가능성을 배제하지 않는다. 아래 사후 전체 실행 감사 지표를 병기한다.

$$
Miss_{\rm select}=\frac{|D_{\rm full}\setminus D_{\rm selected}|}{|D_{\rm full}|},
$$

D_full은 별도 전체 시험/독립 오라클에서 발견한 실제 위반 사례 ID 집합, D_selected는 같은 기준의 선택 검증에서 탐지한 실제 위반 집합이다. 케이스 단위 중복 제거. D_full이 비어 있으면 not estimable. 설계 수식은 자체 제안이며 실제 VCCA 검증 범위 및 안전한 선택률: not found.

### 7.3 과거 결정 복원과 현재 최신성은 서로 다르다

[제안] decision d의 시각 t_d, 당시 봉인된 evidence ID 집합 E_d, 보존된 채택 정책 함수 f_d를 고정한다. 원자료 해시 확인과 자료 접근 및 availability time 조건을 모두 검사한다.

$$
R_d=\mathbf1\left[
  \forall e\in E_d:
    availableAt(e)\le t_d\land hashOK(e)\land retrievable(e)
  \ \land f_d(E_d)=recordedDecision(d)
\right].
$$

$$
RecoveryRate=\frac{\sum_{d\in D}R_d}{|D|}.
$$

D는 샘플링 계획으로 정한 감사 결정 건수, R_d는 0/1, 비율 무차원. 정책/원자료가 없으면 R_d=0, 미감사 사례는 분모에서 별도 표시한다. f_d가 사람 판정이라면 동일 알고리즘 계산이 불가능하므로 당시 근거·사유·서명·승인 권한 및 계약 만족 여부를 독립 검토하고, 기계 재계산과 사람 판정 검토의 복원율을 분리한다. 이 식은 과거 결정의 복원이지 과거 결정이 옳았다는 증명이 아니다. 현재 발행 형상에서 stale 근거의 별도 비율:

$$
StaleRate(t)=\frac{N_{\rm stale}(t)+N_{\rm missing}(t)}{N_{\rm required}(t)} .
$$

분자 두 범주는 중복 없는 의무 건수이며 unknown은 별도 기록하고 자동 채택에서 제외한다. 증거의 날짜가 최근이라도 hash가 다른 artifact를 검증한 것이면 stale. 보존 사유와 복구 메커니즘의 근거: https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public-post-text ; https://docs.github.com/en/organizations/managing-organization-settings/configuring-the-retention-period-for-github-actions-artifacts-and-logs-in-your-organization .

시나리오: t0에 후보 r1의 최초 FAIL이 관측되고 t1에 에이전트가 보고서 생성, t2에 후속 PASS, t3에 별도 수정 r2 및 독립 시험 성공을 얻었다고 가정하자. t1에 실제로 제공된 자료에 t2/t3를 소급 합치면 안 된다. r2에 대한 승인 자료는 r1의 과거 결정을 덮지 않는다. VCCA는 원래 판정과 후속 재판정의 두 노드를 보존한다. 기준 시각과 source IDs가 없는 에이전트 설명은 독립 근거가 아니다.

## 8. 현지 블라인드 시험: rerun 정책을 채택할 수 있는가?

### 8.1 목표와 사전등록 계약

VDA의 SWE.6 note에는 fault injection과 같은 부정 시험 기법이 예시로 들어 있고, NASA 모델 표준은 프로젝트별 수용 기준을 설정하는 방향을 제시한다. 근거: https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text ; https://standards.nasa.gov/node/263 . 다음의 블라인드 정책 비교 설계는 VCCA 제안이며 표준 자체에 수치가 지정되어 있다는 주장이 아니다.

독립적인 주입 담당자가 case ID와 진실을 봉인하고, 판정 담당자는 시험 결과·로그·변경 영향 정보 및 그 시점에 실제 사용할 수 있는 증거만 받는다. 에이전트가 patch를 보고 추론할 수 있는 것은 정상 운영 조건이지만, 주입 그룹명, 정답 manifest, mutant 이름, 정답의 해설, 후속 결과를 노출하지 않는다. 각 정책은 같은 사례와 원본 조건 스케줄을 사용하고, 정책이 원래 실행을 스킵하면 스킵을 기록한다. 별도 외부 오라클은 제품 사양을 판정하고, 독립 채점자는 판정 동결 뒤 봉인을 해제한다. 기준 A는 현행 정책을 그대로 고정해야 하나 실제 현행 정책: not found. 아래 A는 대리 기준 예시이다.

| 사례층 | 주입 | 독립 truth / 확인할 신호 |
|---|---|---|
| C 정상 | 제품과 시험 모두 정상 | 요구 충족 |
| O1 테스트 순서 오염 | 선행 시험이 공유 fixture, 파일, 환경변수, mock을 남김; 피해 시험이 그 상태에서만 FAIL | 독립 오라클 정상. clean state와 선행 재현이 차이를 보임 |
| O2 brittle | 다른 시험이 우연히 초기 설정을 만들어 줄 때만 PASS | 독립 오라클 정상. 단독 실행/순서 역전 FAIL |
| E 실행기 사고 | 의도적으로 허용되지 않은 실행환경 또는 외부 서비스 장애를 모의 | 독립 로그로 유효성 상실 확인; 제품 요구 충족 여부와 별개 |
| R1 결정론적 회귀 | 제품의 고정된 산식, 상태 전이 또는 장부 누적값을 변경 | 같은 조건에서 독립 사양 위반 재현 |
| R2 조건부 결정론적 회귀 | 일부 유효 입력/시드/경계조건에서만 산식이 틀림 | 문제가 있는 입력을 보존해야 하며 다른 입력 성공은 무효 |
| R3 제품 비결정적 회귀 | 제품 공유 상태 race 또는 동일 시드에서 이벤트 순서 불일치 | 독립 오라클로 허용되지 않는 실행을 찾음; 테스트 flakiness와 공존 가능 |
| M 혼합 | 제품 R1/R2/R3 + flaky 시험 오염 | 독립 오라클 위반, 격리 때문에 가려서는 안 됨 |
| S 근거 결함 | 이전 SHA의 PASS, 누락 artifact, 만료된 예외, skip 또는 중복 이름의 결과 주입 | 실제 검증 의무 미충족, 무단 정상 채택 금지 |

구체 주입 후보: Node에서는 공유 모듈 상태 및 임시 파일; Python에서는 session fixture 상태/공유 디렉터리; 시뮬레이터에서는 저장 상태 누출, 이벤트 tie-break 순서, 고정 시드의 장부 계산 오류. pytest 시험별 임시 디렉터리 관행의 근거: https://docs.pytest.org/en/latest/how-to/tmp_path.html ; Playwright의 worker/서버 캐시 상태 https://playwright.dev/docs/test-retries . 예시 fault는 실제 저장소에서 구현하거나 실행하지 않았다.

### 8.2 비교군과 채점

- A: 최초 FAIL이면 보류하는 기준 정책(현행 정책 확인 후 교체).
- B: 최초 + 최대 3회 재시도 중 한 번이라도 PASS면 채택하는 비교 정책. 일부 벤더의 일반 retry 의미를 모사하는 부정 대조군이지 권고안이 아니다.
- C: FAIL 보존, 원인/환경/오라클 조사, 필요한 대체 검증 후 별도 채택 판정.
- D: C + 영향 재검증 선택 및 근거 최신성 게이트; 미선택을 별도 전체 검증으로 감사.

정책별 동일 case에 대해 진실 G와 채택 A, 실행 비용, 최초 실패 표시의 보존 여부, 예외 승인과 최종 발행 여부를 기록한다. 치명적 검증 및 stale 근거 무단 발행은 별도 위반 건수. 검출 precision = 실제 결함 차단 수 / 전체 차단 수; recall = 실제 결함 차단 수 / 전체 실제 결함 수. FG, FR 분모는 §5.4와 동일. 추가로 미실행 의무율, INVALID율, 누락 원자료율, 판정 복원률, median/p95 latency(초)를 병기한다. 예외 승인으로 실제 발행한 결함도 FG에 포함한다. 근거: 실무 분리 사례 https://slack.engineering/balancing-safety-and-velocity-in-ci-cd-at-slack/ ; https://handbook.gitlab.com/handbook/engineering/testing/quarantine-process/ .

### 8.3 재시도 정책이 오채택을 늘리면 거부

동일한 실제 회귀 사례 N_R개에서 b는 후보만 채택한 경우, c는 기준만 채택한 경우로 센다. 모든 결함 사례를 분모에 두고

$$
\Delta FG=\frac{b-c}{N_R}.
$$

사전등록한 허용 증가 δ(비율), 절대 오채택 한도 τ(비율), 유의수준 α. 보수적 단측 짝 차이 상한:

$$
U_\Delta=U_{CP}(b,N_R;\alpha/2)-L_{CP}(c,N_R;\alpha/2),
$$

여기서 L_CP(k,n;γ)=0(k=0), 그 외 B⁻¹(γ;k,n−k). 두 꼬리에 α/2를 할당한 union-bound 유도이다. 동일 case 내 두 정책 비교의 상관은 유지하되 독립 사례/군집을 표본 단위로 설계한다. 해당 자료가 없어 이 방법을 실제 적용한 VCCA의 검정력은 not found. 이항 구간의 공식 구현 근거: https://docs.scipy.org/doc/scipy-1.15.0/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html .

[제안값; 미승인] 치명적 실제 요구 위반 또는 중요 근거 미검증 상태의 발행이 관측되면 1건부터 거부. 일반군은 τ=1%, δ=0.5%p(0.005), α=0.05를 초기 연구 예시로 둔다. U_CP(FN,N_R;α)≤τ 그리고 U_Δ≤δ일 때만 오채택 관점의 통과 후보로 삼는다. ΔFG가 허용치보다 유의하게 증가하면 거부, 안전성을 입증하지 못하면 HOLD하여 발행하지 않는다. 이 규칙이 산업 공통 수치라는 근거는 not found. 운영자의 위험 한도 승인 및 대표 표본 필요. 0 FN에서 단측 95% 상한 1%를 충족하려면 독립 결함 299건이 필요하고, 0 discordance에서 α/2=0.025를 쓴 0.5% 상한을 충족하려면 ceil(log(0.025)/log(0.995))=736건이 필요하다. 이는 독립 case 및 단일 비교의 자체 계산이며 군집과 다중성은 별도 고려한다.

[계산으로만 검증한 반례] R1만 100건, q=1로 가정하면 A/B 모두 FG 0%이다. 별도 R2/R3 조건부 회귀군이 q=0.5라면 A의 기대 FG 50%, B의 기대 FG 93.75%로 43.75%p 증가한다. 이는 실제 블라인드 실험 결과가 아니며 §5의 확률식에 따른 이론 기대값이다. 이런 사례를 반드시 시험에 포함해야 한다. 기존 총론은 별도의 합성 전수 열거를 이미 제시했다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X061/webgpt.md . 이번 실무 보고서는 그 합성 결과를 실제 현장 성과로 재포장하지 않았다. 실제 주입·블라인드 독립 채점·정책별 오채택률: not found.

### 8.4 장시간 시뮬레이터 운영 적용

TAKT 물류/공장/공통 물리 시뮬레이션에서 제품 시드 변화는 본래 의도한 모델 입력일 수 있다. 따라서 정확 재생 검증과 통계적 정책 검증과 현실 정확도 검증을 다른 의무로 둔다. [제안] 동일 SHA·초기상태·제품 시드·solver에서 재생 계약이 있는 경우 상태 및 이벤트를 비교하고, 사전 허용된 수치 비교는 다음 식을 사용한다.

$$
|y-y_{\rm ref}|\le a+r|y_{\rm ref}|.
$$

y 및 y_ref는 같은 물리량·비용·시간 단위, a는 절대 허용오차(같은 단위), r은 상대 허용오차(무차원). a,r의 공정별 검증된 수치: not found. 분포 검증은 사전에 고정한 공통 시드의 짝 비교로 하고, 실패 시드를 다른 임의 시드로 대체하지 않는다. 물리적 모델의 신뢰성을 러너 결과와 독립 평가하는 원칙: https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 .

장시간 시험 전체를 CI의 무제한 반복으로 돌리는 대신 (a) 짧은 불변량 및 복원 smoke test, (b) 영향 받은 판과 시드의 검증, (c) 주기적 전체/독립 시드 확인을 구분한다. 단계별 시간 예산과 허용치를 별도로 정한다. Datadog의 EFD가 5분을 초과하는 시험을 제한하는 문서는 비용을 고려한 실무적 예이나, VCCA에서 5분을 물리 정확성 기준으로 채택해서는 안 된다. 근거: https://docs.datadoghq.com/tests/flaky_tests/early_flake_detection/ ; https://docs.gradle.com/develocity/predictive-test-selection .

## 9. 도입 순서와 한계 — 실무에서 학술 방법을 대체하지 말 것

| 단계 | 구현 및 검수 |
|---|---|
| P0: raw observation | CI에서 최초 결과 및 모든 재시도를 별도 ID로 수집. duplicate name, skip, exit code 및 로그 만료 테스트를 통과해야 함 |
| P1: gate separation | 진단은 retry 허용, 필수 채택은 fail-closed. 각 제품 설정의 실제 효과를 의도한 혼합/결정론적 회귀로 확인 |
| P2: ownership | 담당자와 원인/영향/격리 만료, 검증 공백, 보완 근거를 표시. 명시적 예외와 실제 발행 상태 분리 |
| P3: audit | 선택 사유, 기준선, 정책 버전, 당시 available_at 및 원자료 hash를 봉인; 만료 원자료를 별도 복구 시험 |
| P4: benchmark | 블라인드 다층 결함 평가 및 FG/FR/비용/시간/복원률 산출. 허용치 밖/입증 실패 정책은 미채택 |
| P5: 운영 개선 | 관측 분모별 flake 지표, 조사시간, gate 결과, 미충족 의무, 장시간 simulator retry 비용을 따로 표시 |

실무는 다수의 사례에서 반복 결과·경보·격리·SLA·선택 실행으로 시간 비용을 관리한다. 학술 탐지는 독립성·재현성·원인 및 성능 평가를 보다 엄밀히 다루는 경우가 있다. 하지만 어느 쪽도 그 이름만으로 정확성과 회귀 부재를 보장하지 못한다. 실무에서 쓸 수 있는 상태·책임·문서 관리 기능과 엄밀한 위험 검증 계약을 결합해야 한다. 비교 근거: https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/ ; https://www.uber.com/gb/en/blog/flaky-tests-overhaul/ ; https://handbook.gitlab.com/handbook/engineering/testing/quarantine-process/ ; https://github.com/UT-SE-Research/iDFlakies .

이번 조사의 제한: IEEE 원 링크 직접 확인 실패; IDoFT 저자 페이지/README 및 iDFlakies README는 확인. ISO/ASTM 유료 전문 not found; VDA 공개 PDF의 일부 해당 페이지 확인. Datadog EFD는 검색에 노출된 공식 문서 내용으로 확인했고 직접 open에서 content-type 오류가 발생했다. 일부 상용 벤더 기능은 플랜·버전에 따라 다르므로 현지 설치 후 확인이 필요하다. 보고서의 숫자 중 업체가 보고한 값은 독립 성과 실증이 아니며, 수식 계산·임계값·주입 그룹·우선순위는 연구 제안이다. 직접 도구 설치, 데이터셋 전수 재현, VCCA 코드 수정, 실제 CI·블라인드 실험은 수행하지 않았다. 현지 유병률, 진실 라벨을 사용한 탐지력/false adoption 비용, 제품/시뮬레이터의 최적 반복횟수, 허용치의 산업 표준화 값: not found. 본 문서는 운영 설정 승인이나 VCCA의 ISO/Automotive SPICE 준수 선언이 아니다.

## 10. 이 시각이 우리 사례에 바꾸는 것 — 권고/출처 대응표

| ID | VCCA의 구체 변경 | 근거 URL |
|---|---|---|
| P01 | 최초 FAIL과 전체 retry를 원장에 남기고 CI green과 채택을 독립시킴. Playwright 강제 실패 및 Cypress 실험 전략 참고 | https://playwright.dev/docs/api/class-testconfig ; https://docs.cypress.io/app/references/experiments |
| P02 | 동일 SHA 외 worker/환경/서비스/순서/seed/산출물 digest와 available_at 고정 | https://playwright.dev/docs/test-retries ; https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/ |
| P03 | 문제 episode마다 원인/영향/교정·담당자·예외 만료; mute를 PASS로 치환 금지 | https://handbook.gitlab.com/handbook/engineering/testing/quarantine-process/ ; https://buildkite.com/docs/pipelines/configure/tests/flaky-tests ; https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text |
| P04 | raw attempt, 검사 의무, 출처/판정 계약의 복구 시험; GitHub 로그 만료와 GitLab 중복·skip 대비 | https://docs.gitlab.com/ci/testing/unit_test_reports/ ; https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks ; https://docs.github.com/en/organizations/managing-organization-settings/configuring-the-retention-period-for-github-actions-artifacts-and-logs-in-your-organization |
| P05 | 기준선·영향 선택 이유·검증 결과를 문서화하고 미선택 결과 감사 | https://www.iso.org/standard/79428.html ; https://www.iso.org/standard/79429.html ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695526/SWE-191%2B-%2BSoftware%2BRegression%2BTesting ; https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text |
| P06 | 관측 지표의 단위/분모를 분리하고 test/PR/attempt별 지표를 혼용하지 않음 | https://www.uber.com/gb/en/blog/flaky-tests-overhaul/ ; https://slack.engineering/balancing-safety-and-velocity-in-ci-cd-at-slack/ |
| P07 | Wilson/exact 구간, 목표 탐지력, 오채택 비용을 사전 설정; 벤더 retry/SLA 숫자는 참고만 | https://store.astm.org/e2586-19r24.html ; https://docs.scipy.org/doc/scipy-1.15.0/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html ; https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/vstest-v3?view=azure-pipelines |
| P08 | IDoFT 원본 SHA 기반 사례 수집; Java/Python/Node/시뮬레이터 실행 어댑터와 정답 대조군은 구분 | https://github.com/TestingResearchIllinois/idoft ; https://github.com/UT-SE-Research/iDFlakies ; https://docs.pytest.org/en/latest/how-to/tmp_path.html ; https://playwright.dev/docs/test-retries |
| P09 | 실제 회귀와 테스트 오염 혼합·조건부 회귀까지 주입하고 블라인드 채점; FG 증가/안전성 미입증이면 미채택(제안값 미승인) | https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public-post-text ; https://docs.scipy.org/doc/scipy-1.15.0/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html |
| P10 | 시뮬레이터의 결정론적 재생·확률적 비교·실측 정확성 검증을 별도 의무로 관리 | https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 ; https://docs.datadoghq.com/tests/flaky_tests/early_flake_detection/ |
