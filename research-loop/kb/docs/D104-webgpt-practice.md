---
id: D104-webgpt-practice
question_id: D104
domain: development-management
source: webgpt-practice
title: 호출 경로가 누락된 개발 도구의 사용률 추정
origin: platform_all/factory_automation_mvp_web/claude/vcca-root-diagnosis-discovery-apply-2-20261110.md — 직접 파일을 읽는 경로가 중계 기록에 집계되지 않음
---
# D104 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D104 보완 연구 보고서 — 관측되지 않은 도구 사용을 어떻게 판단하고, 퇴역 결정을 어떻게 감사할 것인가

**조사일: 2026-11-29. 시각: 현장 실무 · 표준 · 벤더.**

## 0. 요약과 이번 편의 범위

기존 일반 조사 원문(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D104/webgpt.md, 읽은 blob SHA deba1c5161c70bcdc4a5d44ffa7d2e9d00908939)은 이미 역확률 가중, 결측 기제, 포획-재포획, 부분 식별, ABB의 IDE 기록 예시, METR 및 에이전트 데이터, PROV와 선택 회귀시험을 조사했다. 이번 편은 그 통계 문헌을 다시 설명하지 않고, 실제 제품이 어떤 분모를 제공하며 무엇을 수집하지 않는지, 운영자가 어떻게 회수 후보를 만들고 변경 전후의 효과를 검증하는지, 감사 표준이 어떤 증거를 요구하는지에 집중한다. 기존 편에서 사용하지 않은 공식 벤더 문서와 표준·산업 자료를 우선했다. 아래 수식은 명시적으로 표준 또는 벤더 정의라고 표시한 부분 외에는 본 보고서의 구현 제안/직접 유도이며, 예시 수치와 합성 실험은 외부 실측치가 아니다.

**결론: 실제 현장 제품에서 보이는 일관된 설계 패턴은 '미사용 후보 생성 → 관측 범위 확인 → 의존성과 영향 검토 → 승인·가역 변경 → 사후 재확인'이다.** 모든 현장이 이 절차를 쓰거나 정확도가 입증되었다는 뜻은 아니다. AWS IAM은 추적 대상에서 빠진 액션의 부재만으로 권한을 제거하지 말라고 안내한다. Google Cloud는 권한 사용 분석과 변경 전 재생 시뮬레이터를 별도로 제공한다. ServiceNow는 회수 후보를 만드는 규칙을 제공하며, LaunchDarkly는 평가 기록과 코드 참조, 아카이브 및 삭제를 구분한다. 이들 사례를 결합하면 도구의 퇴역은 클릭 수 예측보다 먼저 **관측 가능성 계약(observability contract)과 변경 승인 계약**의 문제라는 결론에 도달한다. 근거: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed-view-data.html ; https://docs.cloud.google.com/policy-intelligence/docs/role-recommendations-overview ; https://docs.cloud.google.com/policy-intelligence/docs/iam-simulator-overview ; https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/t_AddAReclamationRule.html ; https://launchdarkly.com/docs/home/flags/delete

| 구분 | 근거로 인정하는 내용 | 인정하지 않는 주장 |
|---|---|---|
| 확립: 표준/공식 통제 정의 | 감사 대상, 수집 실패, 보존, 변경 영향, 검증 기록을 명시하고 관리 | ISO/NIST가 에이전트 도구 퇴역의 최적 임계값이나 특정 통계 추정법을 규정한다는 주장. not found. https://www.iso.org/standard/68531.html ; https://csrc.nist.gov/pubs/sp/800/53/r5/final |
| 실무 구현 | 업무량 집계와 표본 추적 분리, 플랫폼별 계측 범위, 회수 후보, replay, 코드 참조 확인 | 특정 벤더의 수집률 또는 일수 기준이 다른 프로젝트에도 최적이라는 주장. https://learn.microsoft.com/en-us/azure/azure-monitor/app/metrics-overview ; https://docs.github.com/en/copilot/reference/copilot-usage-metrics/usage-metrics-coverage ; https://docs.cloud.google.com/policy-intelligence/docs/iam-simulator-overview |
| 현장 사례 보고 | 실제 고객의 소프트웨어 정리와 비용 회피, 정책 자동화 경험 | 정확한 거짓 퇴역률·인과 효과·대표성. 사례 공개 범위에서는 not found. https://zylo.com/case-studies/adobe-drives-innovation-and-massive-savings-with-zylo ; https://launchdarkly.com/blog/fitness-functions-and-flagging-conventions/ |
| 조건부/쟁점 | 로그에 근거한 희귀 기능 추정, 소유자 무응답 처리, 추정치의 타 기간 이전, 비사용과 필요성의 연결 | 표본과 무관한 미관측 채널을 가중치로 복원하거나 단순 재생 결과를 미래 안전성 보증으로 해석하지 않음. https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html ; https://docs.cloud.google.com/policy-intelligence/docs/simulate-iam-policies |
| 자체 실험 | 두 합성 작업 집단에 동일한 누락 마스크와 판정 규칙을 적용한 결정 비교 | 실제 프로젝트의 검출률 및 퇴역 효과 실측: not found. |

가정: 관리 대상은 사람이 호출하는 CLI·IDE, 서버·MCP 도구, 브라우저 UI, 에이전트 내장 기능, 배치 및 CI, 자료 조회와 생성기이다. 라이선스 회수와 IAM 권한 회수, 기능 플래그 아카이브는 비교 가능한 **유사 업무**이지 동일한 도구 퇴역 문제가 아니다. 실제 프로젝트 작업 목록, 사용자 동의 범위, 현행 로그 정책 및 독립 참값은 제공되지 않았다. 따라서 실제 기능의 삭제나 권한 변경은 수행하지 않고, 제안과 실험을 분리했다.

## 1. (a) 운영 정의 — 현장에서 쓰는 분모와 결정 시점

### 1.1 실제 제품이 서로 다른 '사용'을 정의한다

| 운영 대상 | 실제 지표 또는 판정 기준 | 우리 도구에서 대응할 단위 | 출처와 제약 |
|---|---|---|---|
| SaaS/ITAM | 구매 entitlement, 배정된 좌석, 활성 사용, 회수 후보 | 등록 도구/사용 가능한 작업/실제 사용/회수 대상 | FinOps Foundation, FinOps Framework, Licensing & SaaS, 웹 실무 지침(문서 연도 not found). https://www.finops.org/framework/capabilities/licensing-saas/ |
| GitHub Copilot | 하루/7일/28일 고유 활성 사용자; agent adoption은 해당 월의 라이선스 보유 활성 사용자 중 에이전트를 시도한 비율 | 하루 고유 작업 또는 사용자, 기능별 적격 작업 분모 | GitHub Docs, Usage Metrics, 웹 문서. IDE 상세 분해와 전체 활성 집계는 계측 범위가 다름. https://docs.github.com/en/copilot/reference/copilot-usage-metrics/copilot-usage-metrics |
| Microsoft 365 | 앱 안에서 의도적인 활동을 한 고유 사용자를 집계 | 기능별 실제 사용 작업의 중복 제거 | Microsoft Learn, Microsoft 365 Apps Usage Report. 앱별 정의는 서로 다를 수 있음. https://learn.microsoft.com/en-gb/microsoft-365/admin/activity-reports/microsoft365-apps-usage-ww?view=o365-worldwide |
| ServiceNow SAM | 총 사용 시간, 마지막 사용일, 엔지니어링 앱의 최고 동시 사용 등 목적별 회수 규칙 | 실제 수행시간, 마지막 성공 및 시도, 동시 부하 | ServiceNow Australia, Add a software reclamation rule (2026 공개 문서). https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/t_AddAReclamationRule.html |
| AWS IAM | 특정 IAM 리소스에 대한 서비스·액션 마지막 접근, 성공뿐 아니라 접근 시도도 포함 | 기능별 마지막 시도 및 성공을 별도 기록 | AWS IAM User Guide. 모든 액션의 완전한 트래킹이라고 보면 안 됨. https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html |
| Google Cloud IAM | principal에 부여된 권한과 관측 기간에 행사된 권한 비교, 콘솔 간접 접근도 고려 | 호출 API와 실질 capability의 매핑; 사용 가능한 기능 목록과 관측된 기능 목록 | Google Cloud Policy Intelligence. IAM 이외 ACL/RBAC는 별도 검토. https://docs.cloud.google.com/policy-intelligence/docs/role-recommendations-overview |
| LaunchDarkly | 기능 플래그 평가 상태, 코드 참조, 제거 준비 상태, 아카이브 | 도구 접근 이벤트, 정적 참조, 퇴역 준비 상태, 가역적 중단 | LaunchDarkly Docs 및 Lifecycle Settings 제품 발표(2025-12-08, Tony Knopp). https://launchdarkly.com/docs/home/flags/code-references ; https://launchdarkly.com/changelog/lifecycle-settings/ |

FinOps Foundation의 좌석 이용률은 구매 좌석을 기준으로 한다. 이를 도구 실행 횟수에 그대로 적용할 수 없다. 우리에게 중요한 분모는 각각 구매/배정/노출/실제 수행/성과에 대응한다. 아래는 출처의 지표를 D104에 맞게 엄격히 분해한 **운영 정의**이다.

$$
U_{\mathrm{seat}}=\frac{L_{\mathrm{assigned}}}{L_{\mathrm{purchased}}},\qquad
A_{\mathrm{seat}}=\frac{L_{\mathrm{active}}}{L_{\mathrm{assigned}}},\qquad
U_{\mathrm{task},j}=\frac{X_j}{N_j}.
$$

$L_{\mathrm{purchased}}$: 구매한 좌석 수, $L_{\mathrm{assigned}}$: 배정 좌석 수, $L_{\mathrm{active}}$: 명시한 기간에 의도된 활동이 확인된 배정 좌석 수(모두 좌석 단위). $N_j$: 기간 중 기능 $j$에 노출된 고유 적격 작업 수, $X_j$: 그중 실제로 한 번 이상 기능을 사용한 작업 수(작업 건). 비율은 무차원, 백분율이면 100을 곱한다. FinOps의 이용률은 구매 대비 사용 중인/할당된 라이선스를 비교하는 KPI이고, 여기서는 배정과 활동을 별도 수식으로 표현했다. 세 분모가 모두 다르므로 좌석 활성률, 기능 사용률, 활동 사용자 수를 서로 바꿔 쓰지 않는다. 근거: https://www.finops.org/framework/capabilities/licensing-saas/ ; https://docs.github.com/en/enterprise-cloud%40latest/copilot/concepts/billing-and-usage/copilot-usage-metrics/copilot-metrics?apiVersion=2022-11-28

### 1.2 관측 단위와 실제 의사결정 단위

권고하는 관측 키는 (workflow_id, logical_capability_id, tool_version, environment_id)이다. 한 요구사항 변경 작업에서 에이전트가 도구를 여러 번 호출한 경우 작업 사용률의 분자는 최대 1이다. 호출 건수는 별도 지표다. 읽기 성공과 호출 시도, 권한 거절, 캐시 적중, 사용자가 결과를 실제 판단 근거로 채택한 경우도 나눈다. 개발자가 브라우저와 CLI로 같은 기능을 사용할 경우 두 접근을 같은 기능에 매핑하되 호출 ID가 다르면 호출 수에는 각각 포함할 수 있다. 실제 운영의 유사 근거는 AWS의 콘솔·API 접근 범위 및 시도 집계, GitHub의 클라이언트·서버 telemetry 결합이다. https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html ; https://docs.github.com/en/copilot/reference/copilot-usage-metrics/usage-metrics-coverage

| 필드 | 정보가 확정되는 시점 | 판정 용도 |
|---|---|---|
| tool_id, capability, version, installed_at, owner, replacement | 기능 등록/배포/권한 변경 시 | 전수 대상 및 신규 기능의 노출기간 |
| workflow_id, eligibility, eligible_channels, actor_kind, environment | 작업 배정/시작 시(사후 실제 사용으로 적격 여부 수정 금지) | 분모 및 접근 경로 |
| event_time, received_at, event_id, logical_call_id, action, outcome | 요청/완료/수집 시 | 실제 시도와 성공, 재시도·중복 |
| capture_state, collector_heartbeat, retention_mode, rate, quota, policy_version | 수집기 실행 중 변경 시각별 | 관측 공백과 표본 포함률 |
| source_watermark, retention_expiry, last_backfill, query_version | 통계 추출 시 | 결정 당시 가시 범위 |
| dependency, mandatory_reason, owner_response, alternative_check | 결정 이전에 확인된 버전 | 퇴역 제외 및 변경 영향 |
| decision_id, cutoff, window, source_manifest, review, action, rollback | 결정을 내리는 시점 | 승인 기록 및 복구 |

이 표는 자체 설계이며 실제 프로젝트가 이 스키마를 갖고 있다는 주장이 아니다. AWS Well-Architected OPS04-BP03(2023-04-10 판본)은 사용자 활동을 앞단과 뒷단에서 계측하고 합성 사용자 활동을 검증에 활용하는 실무 지침이다. NIST SP 800-53의 AU 계열은 이벤트 종류·감사 기록·수집 장애·보존을, CM 계열은 변경 결정을 통제하는 기반을 제공한다. https://docs.aws.amazon.com/wellarchitected/2023-04-10/framework/ops_telemetry_customer_telemetry.html ; https://csrc.nist.gov/pubs/sp/800/53/r5/final

결정 시점 $t_0$의 정보는 그때까지 유입된 기록만 사용한다. 예를 들어 최근 이틀에 수집 지연이 있다면 최근 이틀을 무사용으로 간주하지 않고 잠정 구간으로 표시한다. 검토를 시작하는 기준은 과거 사용률이나 최근성일 수 있지만, 실제 퇴역 승인 단위는 기능/버전/배포환경 조합이다. 새로운 버전 출시, 수집 경로 변경, 권한 신규 부여 등으로 관측기간이 부족하면 신규 상태로 분리한다. 이런 정책은 신규 IAM 엔티티를 지정 추적기간 전체에 존재한 경우에만 평가하는 AWS unused access analyzer와 유사하다. https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-create-unused.html?icmpid=docs_iam_help_panel

### 1.3 평균 사용률보다 먼저 운영 상태를 구분한다

제안 상태는 다음과 같다.

- UNAVAILABLE: 아직 설치하지 않았거나 권한이 없는 기능; 적격 노출이 없으며 0% 이용률이 아니다.
- NO_EXPOSURE: 사용 가능한 기능이나 업무 기회가 없는 기간. 분모가 0이면 not found.
- OBSERVED_ACTIVE: 신뢰할 수 있는 직접 증거가 확인됨.
- VERIFIED_LOW: 적격 작업과 관측 경로를 확인했고 보수적인 상한이 승인된 기준 미만.
- UNKNOWN: 채널이 없거나 보존이 잘렸거나 적격성/증거/도구 ID 매핑이 불완전.
- PROTECTED: 필수 테스트·보안·릴리스·롤백·과거 결정 복구가 해당 기능에 의존함.
- RETIRE_CANDIDATE / DISABLED_REVERSIBLE / ARCHIVED: 검토 후보, 가역 비활성화, 보존된 퇴역 상태. 최종 삭제는 별도 승인.

이 상태 이름은 D104 제안이다. 근거 사례로 AWS는 추적 제외와 미사용을 구별하고, LaunchDarkly는 아카이브와 영구 삭제를 별개로 운영한다. https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed-view-data.html ; https://launchdarkly.com/docs/home/flags/delete

## 2. (b) 표준·실무 지침과 누락을 고려한 계산 방법

### 2.1 표준의 실제 범위: 로그를 관리하라는 요구와 추정 알고리즘을 구분

| 문서 / 발행기관·연도 | 확인된 범위 | D104 적용 | 한계 및 URL |
|---|---|---|---|
| ISO/IEC 19770-1:2017, ISO/IEC JTC 1/SC 7, 제3판(2024 확인 및 개정 1) | IT 자산관리 시스템 요구사항. 위원회 설명의 구현 순서는 신뢰할 수 있는 데이터, 생애주기 통합, 최적화 | 도구 자산 등록·수집 신뢰도·퇴역 관리의 순서를 확립 | 공개 초록 및 위원회 설명 확인; 구체 도구 사용 추정 공식 not found. https://www.iso.org/standard/68531.html ; https://committee.iso.org/sites/jtc1sc7/home/projects/flagship-standards/isoiec-19770-12017.html |
| ISO/IEC 25012:2008, ISO/IEC, SQuaRE 데이터 품질 모델(2025 확인) | 구조화 데이터의 품질 요구, 평가, 측정 모델 | 사용량 데이터와 근거 데이터 품질 평가를 별도 관리 | 공개 초록 범위; 정량 조항 원문 미확보. https://www.iso.org/standard/35736.html |
| ISO 19011:2026, ISO/TMBG, 제4판 | 경영시스템 감사 지침; 감사 원칙·프로그램·실행·감사자 역량 | 수집 담당자와 결정 감사자의 역할 분리, 감사 프로그램 | 2026년 판 공개 개요 확인. 직접 D104 표본 크기 또는 임계값을 제시하는 조항 not found. https://www.iso.org/standard/19011 |
| NIST Joint Task Force, SP 800-53 Rev.5 (2020), OSCAL derived Rev.5.1 | AU, CM 통제; 감사 데이터 및 변경 영향 분석 | 관측 계약 및 변경 계약 | 범용 통제 카탈로그, 개별 시스템의 위험에 맞춰 적용. https://csrc.nist.gov/pubs/sp/800/53/r5/final ; https://csrc.nist.gov/CSRC/media/Projects/risk-management/800-53%20Downloads/800-53r5/SP_800-53_v5_1-derived-OSCAL.pdf |
| FDA CDRH·CBER, Computer Software Assurance for Production and Quality Management System Software, 2026-02-03, Guidance for Industry and FDA Staff | 의료기기 생산/품질 시스템 소프트웨어의 의도된 용도 기반 위험평가와 assurance 활동, 기록 | 변경 위험에 비례하는 선택 재검증, SaaS 공급자 증거 평가 | 비구속 지침이고 대상 업종이 한정됨; 우리 시스템의 법적 요구라고 주장하지 않음. https://www.fda.gov/media/188844/download |
| FinOps Foundation, Licensing & SaaS Framework Capability, 현행 웹판(연도 not found) | 구매·사용·비용 최적화와 라이선스 회수 KPI | 재사용 가능성 및 좌석·노출 분모 분리 | 규격 준수 인증이나 자동 퇴역의 통계 보장은 아님. https://www.finops.org/framework/capabilities/licensing-saas/ |
| SEMI / VDA / VDI / ASTM / SAE | 질문의 직접 대상인 에이전트 도구의 부분 관측 사용률 추정 및 퇴역 검증 기준 | not found | ITAM·감사·소프트웨어 assurance와 직접 관련된 공개 근거에 우선순위를 둠. 이번 검색에서 해당 산업별 표준의 직접 관련 원문 not found; 해당 기관에 기준이 절대 없다는 뜻 아님. |

NIST 통제의 운영 해석은 아래와 같다. 특히 조직 정의 항목을 특정 일수로 일률 해석하지 않는다.

| 통제 ID | 현장 구현 제안 |
|---|---|
| AU-2/AU-3/AU-12 | 감사 이벤트 목록과 내용을 등록; 서비스별 실제로 수집 가능한 목록과 선택하여 수집하는 목록을 분리 |
| AU-4/AU-5(1)/(5) | 용량 경고, 장애·드롭 알림, 대체 기록 경로; 결측 구간 자동 표시 |
| AU-8/AU-9 | 시각 기준 및 로그 보호, 변경/삭제에 대한 추적 |
| AU-11/AU-11(1) | 조직의 감사 목적에 맞는 보존기간 및 장기적으로 읽을 수 있는 형식/해석 정보 |
| AU-14/AU-16 | 세션 감사의 사생활 위험을 고려하고 조직·서비스 경계를 가로지르는 감사의 공통 의미/ID를 조정 |
| CM-3/CM-3(2)/CM-4 | 변경 결정을 문서화하고 승인된 변경을 실행; 변경 전 시험·검증·영향 분석 |

출처: NIST Joint Task Force, SP 800-53 Rev.5, 2020; 공개 OSCAL 파생 통제 Rev.5.1의 AU 및 CM 절(특히 pp.54, 64, 84–87). 원문 텍스트와 AU-5/CM-3 페이지 이미지 확인. https://csrc.nist.gov/CSRC/media/Projects/risk-management/800-53%20Downloads/800-53r5/SP_800-53_v5_1-derived-OSCAL.pdf ; https://csrc.nist.gov/pubs/sp/800/53/r5/final

실무상 중요한 결론은 원본 이벤트와 **어떤 이벤트를 원래 수집하도록 설계했는지에 관한 정책 기록**을 함께 감사해야 한다는 것이다. 이벤트가 비어 있더라도 정책상 해당 이벤트를 기록하지 않았다면 계측 실패도 아니며 미사용도 아니다. 반대로 수집하기로 한 경로가 장애로 기록을 잃으면 AU-5형 장애 기록이 필요하다. 위 통제의 D104 구현 해석이지 NIST가 이 용어로 통계 추정을 규정한 것은 아니다.

### 2.2 분모와 수집 범위: 실제 서비스에서 생기는 구조적 결측

| 실무 채널 | 관측되지 않는 이유 | 우리 프로젝트의 대응 |
|---|---|---|
| GitHub Copilot IDE 세부 기록 | 클라이언트 telemetry 비활성화·미지원/구버전. 서버 데이터에는 사용자가 나타날 수 있어도 기능별 세부 내용은 없을 수 있음 | 서버로 사용자/작업 총수만 확인하고 기능별 호출 수를 보간하지 않음; unknown detail. https://docs.github.com/en/copilot/reference/copilot-usage-metrics/usage-metrics-coverage ; https://docs.github.com/en/enterprise-cloud%40latest/copilot/reference/copilot-usage-metrics/reconciling-usage-metrics |
| AWS CloudTrail | 기본 trail은 관리 이벤트 중심이고 data event는 기본 기록 대상 아님. 콘솔 Event history에는 관리 이벤트만 보이며 별도 저장 설정 필요 | 읽기/조회 경로와 설정 변경/배포 경로를 분리; 관리 로그 정상이라도 문서 읽기까지 관측된다고 가정하지 않음. https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-events.html ; https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events-console.html |
| Google Cloud Audit Logs | 대부분 서비스의 Data Access audit logs는 기본 비활성화; 인증 없이 접근하는 공개 리소스 등 로그 생성 제외도 있음 | 브라우저 공개 문서, 직접 파일 읽기, 캐시, 프록시 우회는 별도 채널; 계측하지 않은 경로의 검출률을 0 또는 미확인으로 기록. https://docs.cloud.google.com/logging/docs/audit?hl=en ; https://docs.cloud.google.com/logging/docs/audit/configure-data-access |
| Azure Monitor | 일일 수집 cap을 넘으면 다음 리셋 전까지 telemetry 수집 공백 | cap 발생 시 시간대별 unknown; 단순 표본율로 나누어 복원 금지. https://learn.microsoft.com/azure/azure-monitor/app/sampling |
| Microsoft Power Automate task mining | 민감 데이터의 기록 중지·재개, 입력/단계 삭제, 스크린샷 삭제 허용 | 삭제·마스킹 사실과 허용 목적을 기록; 개인 정보 보호를 위한 편집을 사용하지 않은 것으로 해석하지 않음. https://learn.microsoft.com/en-us/power-automate/process-advisor-security ; https://learn.microsoft.com/en-us/power-automate/process-advisor-protect |
| AWS IAM last accessed | 기록된 접근은 시도를 포함하며 일부 서비스/액션/기간이 추적되지 않음 | attempt와 success를 분리하고 계측 범위표를 증거에 첨부. https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html |

채널 자체가 비어 있는 경우와 특정 기능이 실제로 사용되지 않은 경우를 구분하는 실무적인 검사량을 다음처럼 정의한다. $N_{jc}$는 도구 $j$에 노출되었고 채널 $c$가 가능한 작업 수, $V_{jc}$는 그중 해당 채널이 의도된 전체 시간에 정상 계측·보존되었고 결정 시점에 조회 가능한 작업 수다(작업 건).

$$
Q_{jc}=V_{jc}/N_{jc}.
$$

$Q_{jc}$는 작업-채널 기회에 대한 관측 준비율(0~1)이지 실제 양성 이벤트 검출 확률이 아니다. 수집기 heartbeat는 기록 경로가 동작한다는 증거일 뿐 기능 호출 자체가 반드시 기록된다는 보증은 아니다. 또한 한 작업의 가능한 여러 채널이 상호배타적인지, 동시에 쓰이는지 확인해야 하며 채널별 분모를 더해서 전체 고유 작업 분모를 만들지 않는다. 실무 근거는 위 채널 제약과 NIST AU-5; 수식은 본 보고서 정의. https://docs.github.com/en/copilot/reference/copilot-usage-metrics/usage-metrics-coverage ; https://csrc.nist.gov/pubs/sp/800/53/r5/final

### 2.3 확률 표본과 보존 정책의 구현: Azure와 Datadog

Azure Application Insights의 공식 로그 기반 집계는 단순 저장 행 개수 대신 itemCount 합을 사용한다. 예를 들어 25% 표본에서 보존된 행 하나가 원래 계측 이벤트 네 건을 대표하도록 itemCount가 4로 기록된다. 관측률 점검용 쿼리는 시간 구간과 telemetry 종류별로 100/avg(itemCount)를 계산한다. 출처: Microsoft Learn, Metrics in Application Insights 및 Sampling in Azure Application Insights with OpenTelemetry, 웹판. https://learn.microsoft.com/en-us/azure/azure-monitor/app/metrics-overview ; https://learn.microsoft.com/azure/azure-monitor/app/sampling

$$
\widehat C=\sum_{r=1}^{m} w_r,\qquad
\widehat s_{\%}=100\frac{m}{\sum_{r=1}^{m}w_r}.
$$

$m$: 저장된 행 수(행), $w_r$: 해당 행의 itemCount(계측 이벤트/저장 행), $\widehat C$: 표본화 이전 계측 이벤트의 추정 수(이벤트), $\widehat s_{\%}$: 집계된 보존 비율(%). $m=0$ 또는 유효한 가중치가 없으면 not found. 이 공식은 **이미 계측된 모집단**의 표본 보정이다. 플러그인 경로에서 아예 수집되지 않은 사용, 운영자가 의도적으로 숨긴 이벤트, cap 이후 구간까지 복원하는 방법이 아니다. 호출 이벤트 가중치를 고유 작업의 활성 비율로 그대로 사용해서도 안 된다. 동일 작업에 여러 호출이 있기 때문이다. 실무 구현과 한계의 출처는 위 Azure 문서 및 GitHub Copilot의 고유 사용자 지표 정의 https://docs.github.com/en/copilot/reference/copilot-usage-metrics/copilot-usage-metrics .

다음은 우리 로그 스키마에 맞춘 예시 SQL이다(벤더 쿼리의 의미를 구현한 제안; 테이블/열 이름은 가상이다).

~~~sql
SELECT capability_id, day, sampling_policy_hash,
       COUNT(*) AS stored_rows,
       SUM(item_count) AS estimated_instrumented_events,
       100.0 * COUNT(*) / NULLIF(SUM(item_count),0)
         AS retained_percent
FROM instrumented_access_events
WHERE sampling_mode = 'known_probability'
  AND received_at <= :cutoff
  AND item_count > 0
GROUP BY capability_id, day, sampling_policy_hash;
~~~

별도 무결성 점검에서 item_count 결측 행, 알 수 없는 정책 행, drop 및 cap 구간, 분모 누락을 보고한다. 이 SQL의 WHERE 절에서 제외되었다고 해당 사용량을 0으로 간주하지 않는다. 이미 여러 단계의 표본화가 있다면 실제 포함확률이 적힌 행에만 가중치를 사용한다.

Datadog APM 문서의 중요한 사례는 같은 제품에서도 데이터 목적에 따라 보존이 다르다는 것이다. Intelligent Retention의 flat sampling은 trace_id 또는 RUM session_id 기반의 1% 규칙을 포함하지만 diversity sampling은 환경·서비스·작업·리소스 조합과 지연 분포·오류에 대해 다양한 진단 예시를 남긴다. 후자는 전체 트래픽의 비례표본이 아님을 벤더가 명시한다. 현재 문서에는 flat/diversity 보존 30일과 사용자 지정 retention filter 보존 15일이 구분된다. 따라서 1%라는 숫자는 이미 ingested 된 해당 추적/세션 기준이며 전체 업무의 검출률이 아니다. https://docs.datadoghq.com/tracing/trace_pipeline/trace_retention/ ; https://docs.datadoghq.com/tracing/guide/trace_queries_dataset/

| 자료 종류 | 현장에서 적합한 목적 | 적합하지 않은 계산 |
|---|---|---|
| 앞단 집계 카운터 | 전체 계측 이벤트 수, 수집 품질 모니터링 | 미계측 CLI 또는 숨은 작업의 추정 |
| 확률 표본 trace | 가중 집계 및 표본 불확실성 평가 | 수집 이전 공백의 보정 |
| 오류/고지연/다양성 중심 trace | 장애 분석, 예시 회수, 희귀 오류 조사 | 단순 건수 비례 사용률 추정 |
| 저장소 변경·빌드·리뷰 증거 | 실제 산출물/승인/변경 재구성 | 독립적인 읽기·실패 작업까지 전부 관측했다고 주장 |
| 영상·작업 단위 독립 검증 | 경로별 양/음성 라벨 및 파서 검증 | 전체 모집단의 전수 기록으로 간주 |

구현 제안 및 공식 자료의 목적 비교: https://learn.microsoft.com/en-us/azure/azure-monitor/app/metrics-overview ; https://docs.datadoghq.com/tracing/trace_pipeline/trace_retention/ ; https://docs.github.com/en/copilot/reference/copilot-usage-metrics/copilot-usage-metrics ; https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations

### 2.4 보존 임계값이 편향을 만드는 이유와 최소 보정

일반 통계 이론은 기존 편에 있으므로 여기서는 운영에서 실제로 필요한 분해만 한다. 어떤 기능의 실제 실행 이벤트가 성공/오류 그룹 $g$에 속하고 각 그룹의 실제 수가 $C_g$, 저장된 수가 $m_g$, 조건부 보존률이 $s_g$라면, 표본 추출이 그룹 내부에서 알려진 확률로 이루어졌을 때의 이벤트 총수 계산은 다음과 같다.

$$
\widehat C=\sum_{g:s_g>0}\frac{m_g}{s_g}.
$$

$C_g,m_g$의 단위는 이벤트, $s_g$는 0~1. 이 수식은 알려진 표본 포함 확률에 대한 단순 가중을 실무 집계로 표현한 것이며 Azure itemCount 문서가 그 구현 사례다. 모든 그룹의 $s_g>0$와 계측 완전성이 필요하다. 오류만 100% 저장하고 성공은 0% 저장한다면 오류 행만으로 성공 이벤트 수를 알 수 없다. $s_g=0$인 그룹은 값이 0인 것이 아니라 **추정 불가능**하다. https://learn.microsoft.com/en-us/azure/azure-monitor/app/metrics-overview ; https://docs.datadoghq.com/tracing/trace_pipeline/trace_retention/

예시(자체 계산, 외부 실측 아님): 성공 900건과 오류 100건의 계측 이벤트에서 성공 10%, 오류 100%를 저장하여 각각 90건·100건을 얻었다고 하자. 저장된 행에서 오류 비율은 100/190=52.63%이지만 실제 오류율은 100/1,000=10%. 조건부 보존 확률을 안다면 $90/0.1+100/1=1,000$건으로 복원하는 예시가 된다. 성공 보존률이 0이면 이 복원은 불가능하다. 보존 기준이 결과에 의존하는 경우의 실제 벤더 근거는 Datadog 오류·지연 중심 필터 문서다. https://docs.datadoghq.com/tracing/trace_pipeline/trace_retention/

정책 변경 전후를 비교할 때에는 동일한 이벤트 정의 및 추출 창을 확인하고, ingest sampling과 index retention을 분리한다. 오래된 보존기간보다 더 긴 기간을 요청해 과거 부분이 잘린 경우도 0건으로 채우지 않는다. 표본 정책 ID, 버전, 유효시각, sample weight, 선택 이유, drop·cap 발생 시각, 마지막 정상 유입 시각을 기록한다. 이 구현은 NIST AU-5/AU-11 및 Azure/Datadog의 현장 제약을 반영한 제안이다. https://csrc.nist.gov/pubs/sp/800/53/r5/final ; https://learn.microsoft.com/azure/azure-monitor/app/sampling ; https://docs.datadoghq.com/tracing/trace_pipeline/trace_retention/

### 2.5 작업별 3값 관측과 확률에 의존하지 않는 안전 경계

도구별 노출 원장을 기준으로, 신뢰할 수 있는 사용 증거가 있는 작업을 $y_j$, 실제 미사용이 독립 관측 또는 검증된 전체 경로 기록으로 확인된 작업을 $z_j$, 양쪽 어느 것도 확인하지 못한 작업을 $u_j$라 한다.

$$
N_j=y_j+z_j+u_j,\qquad
\theta_j\in \left[\frac{y_j}{N_j},\frac{y_j+u_j}{N_j}\right].
$$

$y,z,u,N$ 단위는 고유 적격 작업 건, $\theta$는 해당 고정 작업 모집단의 실제 사용 비율. 모든 확정 라벨이 맞고 해당 모집단이 전수 등록되었다면 이 구간은 관측되지 않은 작업을 모두 미사용/사용으로 배정한 정확한 최악 조건의 범위이다. 확률적 신뢰구간은 아니고, 미래의 사용률 구간도 아니다. 확정 음성의 검증 수준이 낮으면 $z$를 $u$로 옮겨야 한다. 전수 적격 분모 자체를 모를 때에는 not found. 이 구현은 AWS의 '추적되지 않는 액션 부재를 단독 결정 근거로 삼지 말라'는 운영 지침 및 NIST 감사 실패 관리에 대응하는 자체 유도이다. https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed-view-data.html ; https://csrc.nist.gov/pubs/sp/800/53/r5/final

예컨대 적격 작업 100건 중 확정 사용 2건, 확정 미사용 88건, 미확인 10건이면 사용률은 2~12%. 임계 5%라면 2%만 보고 회수하지 않고 보류한다(예시 수치는 연구자 설정). $u$가 0이 된 경우에도 필수성은 여전히 별도 판단한다. 사용자에게 제공되는 서버 측 총수만으로 기능별 실제 미사용을 인증할 수 없다는 사례: https://docs.github.com/en/copilot/reference/copilot-usage-metrics/usage-metrics-coverage

### 2.6 퇴역은 임계값만으로 결정하지 않는다: 실무상의 반사실적 평가

Google Cloud IAM role recommendations는 주어진 역할의 사용 권한을 관측하여 축소안을 제안한다. 별도 Policy Simulator는 과거 접근에 현재 정책과 제안 정책을 각각 적용하고 차이를 보고한다. 현재 정책을 기준으로 재평가하므로 과거 이미 발생한 다른 정책 변경의 효과와 제안 변경의 효과를 혼동하지 않도록 설계되어 있다. 지원하지 않는 리소스나 실패한 replay는 결과의 제한이다. https://docs.cloud.google.com/policy-intelligence/docs/role-recommendations-overview ; https://docs.cloud.google.com/policy-intelligence/docs/iam-simulator-overview ; https://docs.cloud.google.com/policy-intelligence/docs/simulate-iam-policies

이를 D104의 작업 단위 회귀 검증으로 옮긴다. $K$는 저장된 적격 작업의 동일한 재생 사례 수, $b_i$와 $a_i$는 현재/도구 제외 정책에서 해당 작업의 승인 기준 통과 여부(0/1), $e_i$는 replay의 완전성 여부(1이면 충분한 입력/환경/근거가 있고 양쪽 결과 모두 확인). 제안 지표는 다음과 같다.

$$
K_{\mathrm{ok}}=\sum_{i=1}^{K} e_i,\qquad
r_{\mathrm{replay}}=K_{\mathrm{ok}}/K,
$$
$$
L_{\mathrm{replay}}=\frac{\sum_i e_i\,\mathbf1(b_i=1,a_i=0)}{\sum_i e_i\,\mathbf1(b_i=1)},\qquad
\Delta_{\mathrm{pass}}=\frac{\sum_i e_i(a_i-b_i)}{K_{\mathrm{ok}}}.
$$

$K,K_{\mathrm{ok}}$는 작업 건. $r_{\mathrm{replay}}$는 유효 재생 비율, $L_{\mathrm{replay}}$는 기준선 통과 사례 중 변경으로 깨진 비율, $\Delta_{\mathrm{pass}}$는 확인된 쌍의 통과율 차이(퍼센트포인트로 보고 시 100 곱). 분모 0은 not found. 검증이 중요한데 재생이 불가능한 작업이 있다면 퇴역을 승인하지 않는다. 기존 로그에 한 번도 나타나지 않은 새 업무를 보증하지 않으므로 별도 독립 시나리오를 넣는다. Policy Simulator의 replay 실패·제약에 대응하는 자체 설계다. https://docs.cloud.google.com/policy-intelligence/docs/simulate-iam-policies

**추천 결정:** 사용률 상한이 낮아도 필수 도구가 아니고, 대체 경로가 실제 검증되었으며, 소유자가 변경과 복구 절차를 승인하고, 증거 복구까지 성공해야 비활성화 후보가 된다. 영구 삭제는 별도의 보존 기간/계약을 적용한다. LaunchDarkly는 코드 참조 데이터와 평가 기록을 함께 활용할 수 있으며, 연결 저장소가 없는 경우에도 직접 코드 확인을 권고한다. 평가가 없다는 사실만으로 코드 참조가 사라졌다고 볼 수 없다는 점이 핵심이다. https://launchdarkly.com/docs/home/flags/code-references ; https://launchdarkly.com/docs/home/flags/delete

## 3. (c) 현장에서 쓰는 수치, 분모와 이전 가능 범위

다음 표의 숫자는 실제 문서에 있는 **설정값·관측기간·보존기간·리포트 정의**이다. 통계적 최적값이나 타 프로젝트의 보장값이 아니다. 현행 웹 문서는 별도의 개인 저자/발행연도가 표시되지 않은 경우 기관명을 저자로 하고 연도는 not found로 처리했다.

| 제품/기관 | 문서에 명시된 수치 | 단위·분모·조건 | 이전 가능성 / 출처 |
|---|---|---|---|
| AWS IAM Access Analyzer | 1–365일 설정; 예시 90일 | 지정 추적기간 전체 존재한 엔티티의 권한 분석, 일부 예외 태그·서비스 연결 역할 제외 | 신규 도구의 관측 창을 따로 두는 방식 이전 가능. 일수의 타당성은 별도. https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-create-unused.html?icmpid=docs_iam_help_panel ; https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-concepts.html |
| AWS IAM last accessed | 서비스 최대 최근 400일 기준(서비스·지역 지원에 따라 다름); 콘솔 반영 최대 약 4시간 지연 안내 | IAM 리소스와 추적 지원 서비스/액션, 시도 포함 | 최근성 기록의 한계 예. 기능별 독립 검출률 수치 not found. https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html ; https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed-view-data.html |
| AWS CloudTrail Event history | 90일; 단일 내보내기 최대 200,000개 이벤트 | 한 계정·한 리전의 관리 이벤트, 데이터 이벤트 제외; 기본 화면 필터도 확인 | UI 조회 기간을 보존 범위로 오인 금지; pagination/export 계약. https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html?trk=article-ssr-frontend-pulse_little-text-block ; https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events-console.html |
| Google Cloud IAM Recommender | 최대 관측 90일, 최소 기본 90일, 일부 프로젝트 수준 30/60일 조정 | 권한이 부여된 시점, principal별 역할 사용 기록 | 짧게 하면 권고가 빨라지나 정확도가 달라질 수 있음. 적격 기간을 저장하되 90일을 그대로 도구 기준으로 복제하지 않음. https://docs.cloud.google.com/policy-intelligence/docs/role-recommendations-overview |
| Google Cloud Policy Simulator (allow) | 최대 5,000개 access log replay; 최근 90일 대상 | 지원되는 리소스와 관련 접근; 초과 시 실패 | 재생 성공 분모와 실패를 별도 표시; REST RECENT_ACCESSES는 최근 7일이 빠질 수 있다고 명시. https://docs.cloud.google.com/policy-intelligence/docs/iam-simulator-overview ; https://docs.cloud.google.com/policy-intelligence/docs/reference/policysimulator/rest/v1/folders.locations.replays |
| Google Cloud PAB/deny simulator | 90일 replay; eventual consistency로 종료 시점이 며칠~최대 15일 이전일 수 있음 | 해당 정책 유형의 실제 replay 창 | decision cutoff와 coverage cutoff를 분리. allow와 PAB/deny 수치를 혼용 금지. https://docs.cloud.google.com/policy-intelligence/docs/pab-simulator-overview ; https://docs.cloud.google.com/policy-intelligence/docs/deny-simulator-overview |
| GitHub Copilot usage metrics | DAU 1일, WAU 7일, MAU 28일; 특정 일의 상세 집계는 UTC 종료 이후 최대 두 온전한 UTC일 안에 제공 | 사용자 고유 수, 지원되는 surface; seat 배정과 별도 | 기능별 합계가 전체와 맞지 않을 수 있음. https://docs.github.com/en/copilot/reference/copilot-usage-metrics/copilot-usage-metrics ; https://docs.github.com/en/enterprise-cloud%40latest/copilot/concepts/billing-and-usage/copilot-usage-metrics/copilot-metrics?apiVersion=2022-11-28 |
| GitHub Copilot activity report | 90일 rolling 보존, 30분마다 자동 refresh | 사용자별 최근 인증/활동, 구버전 IDE 및 일부 비GA 기능 제한 | 활동 보고서와 상세 usage metrics를 혼동하지 않음. https://docs.github.com/en/copilot/reference/metrics-data |
| Microsoft 365 admin usage reports | 7/30/90/180일 보기; 보통 24–72시간 후 사용 가능(더 걸릴 수 있음) | 제품별 사용 리포트; 영구 라이선스 모델 미포함 | 지연 및 보고서 기간 명시, 제품별 분모 확인. https://learn.microsoft.com/en-US/microsoft-365/admin/activity-reports/activity-reports?WT.mc_id=365AdminCSH_inproduct&view=o365-worldwide |
| ServiceNow SAM | 마지막 사용일 기준 1/2/3/6/9개월/1년 선택 가능 | 해당 회수 규칙의 소프트웨어 대상, 라이선스 종류에 따라 다른 사용 기준 | 운영 후보 기준의 선택지이지 최적 퇴역 기간 아님. https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/t_AddAReclamationRule.html |
| Azure Application Insights | 25% sampling 예시 → 보존 행의 itemCount 4 | 해당 계측 telemetry 이벤트 | 계측 이전의 누락에는 적용 불가; 실제 전체 도구 사용 검출률 not found. https://learn.microsoft.com/en-us/azure/azure-monitor/app/metrics-overview |
| Datadog | flat 1%, diversity는 조합별 최대 15분 간격의 대표 예시 및 p75/p90/p95 지연 예시; intelligent 30일, custom 15일 | ingested trace/span/session 및 보존 규칙에 따라 다름 | 비용/진단 목적의 표본값. 소규모 개발 업무에 1% 그대로 적용 불가. https://docs.datadoghq.com/tracing/trace_pipeline/trace_retention/ ; https://docs.datadoghq.com/tracing/guide/trace_queries_dataset/ |
| LaunchDarkly | 평가를 최근 7일 확인; 한 variation이 최소 1주일 제공되면 출시 완료를 나타낼 수 있다는 가이드 | 임시 release flag 및 환경별 평가, 코드 확인 | 기능 플래그 정리와 실제 도구 사용 추정은 다름; 최근성 기간 이전 금지. https://launchdarkly.com/docs/guides/infrastructure/deployment-strategies |

관측 창의 유효 부분을 표시하는 자체 계산을 제안한다.

$$
W^{\mathrm{usable}}_c=W^{\mathrm{review}}\cap W^{\mathrm{retained}}_c\cap W^{\mathrm{available}}_c\cap W^{\mathrm{healthy}}_c
$$

여기서 각 $W$는 UTC 시각 구간의 집합이다. review는 정책상 평가 창, retained는 현재 기록 보존 범위, available은 cutoff에 데이터가 도착한 구간, healthy는 수집·접근이 확인된 정상 구간. 길이를 일/시간 단위로 보고할 수 있지만 시간 길이 비율을 작업 검출률로 간주하지 않는다. 장애가 발생한 날짜에 작업이 집중되었을 수 있으므로 분모는 해당 구간에 실제 노출된 작업으로 계산한다. 근거: Google Cloud replay의 명시된 시각창, Microsoft 보고서 지연, NIST AU-5. https://docs.cloud.google.com/policy-intelligence/docs/pab-simulator-overview ; https://learn.microsoft.com/en-US/microsoft-365/admin/activity-reports/activity-reports?WT.mc_id=365AdminCSH_inproduct&view=o365-worldwide ; https://csrc.nist.gov/pubs/sp/800/53/r5/final

### 3.1 현장 고객 사례와 실무 경제성

| 사례 | 보고된 결과 | 무엇을 보여주는가 / 무엇이 빠졌는가 |
|---|---|---|
| Adobe–Zylo, 벤더 고객 사례(발표 연도 not found, Ash Rai 인용) | $60M 절감 및 비용 회피, 2,600개 앱 식별, 연간 10,000시간 이상 라이선스 재회수 자동화 시간 절약, 20,000개 초과 좌석 회수 보고 | 자산 목록·중복 정리·사용 기록·회수 자동화의 실제 운영 사례. 절감과 회피가 합쳐진 지표; 평가 기간, 전체 구매좌석 분모, 대조군, 거짓 회수율은 not found. https://zylo.com/case-studies/adobe-drives-innovation-and-massive-savings-with-zylo |
| LaunchDarkly Galaxy Talk, Fitness Functions and Flagging Conventions, 현장 발표/벤더 블로그(2021년경, 정확 발표일 not found) | 운영 환경의 마지막 평가와 master 참조를 함께 검토하고, 2주간 미평가 및 참조 제거 후 아카이브 알림을 올리는 사례 설명 | 사용량만이 아닌 코드와 운영 상태의 결합을 보여줌. 실제 오삭제율·고객 전체 규모 not found. https://launchdarkly.com/blog/fitness-functions-and-flagging-conventions/ |
| Zylo Usage Connect, 벤더 제품 블로그(2024년경), ModMed 담당자 Mohamed Safiedine 인용 | 기존 연결이 없던 애플리케이션의 사용 데이터를 연결한 뒤 회수 워크플로를 실행했다고 보고 | 연동 자체가 누락되면 사용 평가가 어렵다는 사례. 구체 회수 좌석 수·검출률·오회수율 not found. https://zylo.com/blog/usage-connect |

운영 비용 산식 제안:

$$
B_{\mathrm{net}}=S_{\mathrm{avoid}}+S_{\mathrm{realized}}-C_{\mathrm{migration}}-C_{\mathrm{audit}}-C_{\mathrm{restore}}-C_{\mathrm{incident}}.
$$

모든 항의 단위는 동일 화폐/동일 보고기간(예: 원/분기). $S_{\mathrm{avoid}}$는 지출 예정이었던 비용 회피, $S_{\mathrm{realized}}$는 이미 계약/비용에 반영된 실현 절감, 두 범주는 서로 배타적으로 계산한다. 나머지는 대체 전환·감사·복구·장애 비용이다. 현장 고객 사례의 발표 수치를 우리 프로젝트의 기대 이익으로 환산하지 않는다. 단순히 사용이 없다고 미래 장애 비용이 0인 것은 아니다. 비용 분류 제안의 출발점은 FinOps Framework와 Adobe 고객 사례이며 이 수식의 모든 계수는 프로젝트 추정 필요, not found. https://www.finops.org/framework/capabilities/licensing-saas/ ; https://zylo.com/case-studies/adobe-drives-innovation-and-massive-savings-with-zylo

## 4. (d) 독립 정답과 접근 추적을 함께 검증할 공개 자료

기존 원문은 ABB와 METR 등을 이미 조사했으므로 이 편에서는 ITAM 업무 및 산업 연구기관·벤더가 공개한 검증 자산을 추가로 확인했다. 독립 관찰과 원시 trace가 함께 존재하는 경우와, 동일 로그에서 추출한 정답, 시나리오를 사전에 생성한 합성 정답은 엄격히 구별한다.

### 4.1 가장 직접적인 추가 자료 — Fraunhofer FIT Solve4X (2024)

- 데이터: Tobias Fehrer, Andreas Egger, Diana Chvirova, Jakob Wittmann, Niklas Wördehoff, Wolfgang Kratsch, Maximilian Röglinger, 2024, Business Processes in IT Asset Management Multimedia Event Log, figshare, DOI 10.6084/m9.figshare.25246291. https://doi.org/10.6084/m9.figshare.25246291
- 동반 데이터 문서: Diana Chvirova, Andreas Egger, Tobias Fehrer, Wolfgang Kratsch, Maximilian Röglinger, Jakob Wittmann, Niklas Wördehoff, 2024, A multimedia dataset for object-centric business process mining in IT asset management, Data in Brief 55, 110716. https://doi.org/10.1016/j.dib.2024.110716 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11305206/
- 제공 기관 원문: https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/
- 관측 자료: 36개 시나리오 장면에 대해 두 카메라 각도의 영상, 영상 활동 구간 수동 라벨, 브라우저 task mining 로그, ITAM 시스템 이벤트, 환경 센서 및 동작 기록. 제공 기관은 6개 프로세스 유형, 41개 이벤트 유형, 18개 객체 유형, 1,464개 이벤트, 86개 객체, 121개 프로세스 인스턴스를 명시한다. 위 수치는 제공 기관 통계이며 해당 수가 모두 독립 작업 표본이라는 뜻이 아니다.
- 데이터 구조: scene 단위 영상과 *_vid.json 수동 라벨에 프로세스 ID·variant·시각 구간·활동·객체·행위자가 있다. global/itam_ocel.json은 ITAM 시스템 기록, 병합 global OCEL도 제공된다. 영상 라벨과 ITAM/브라우저 이벤트를 분리해서 사용해야 독립적인 관찰 평가가 가능하다.
- 접근 조건: 제공기관 명시 CC BY-NC 4.0 데이터/라벨, 코드 MIT. 상업적 사용은 별도 허가 문의. 실제 업무용 제품 검증에 사용하기 전 NC 허용 범위를 확인. 라이선스 전문 https://creativecommons.org/licenses/by-nc/4.0/ ; 출처 https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/
- 제한: 통제된 실험실에서 사전 구성된 IT 자산관리 업무를 실행한 것이며, 에이전트의 도구 접근 로그가 아니다. 장면 사이 연속성이 보장되지 않고, 동작 추적은 Scene 01–15에만 존재한다고 데이터 문서가 설명한다. 비디오·라벨은 독립 모달리티지만 숨은 API 호출까지 확인할 수는 없다. 자연 발생 표본 보존 확률, 실제 도구 회수의 성공 여부, 에이전트 자동 퇴역 정답은 not found. 이번 조사에서는 공개 기관 소개·데이터 구조·논문 검색 원문을 확인했지만 figshare 파일 직접 내려받기/영상 재판독은 403 또는 접근 제한으로 수행하지 못했다. https://figshare.com/articles/dataset/Business_Processes_in_IT_Asset_Management_Multimedia_Event_Log/25246291 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11305206/

활용 계획: 브라우저 및 시스템 로그는 관측 대상, 카메라 영상 라벨은 보이는 업무 행위의 독립 참값으로 사용한다. 예컨대 자산을 실제 반납한 업무와 시스템상 반납 기록의 일치/불일치를 확인할 수 있다. 프로세스 상태와 기능 사용은 구별하고, 화면·물리 영상으로 확인하기 어려운 호출은 라벨을 UNKNOWN으로 둔다. 실제 영상 대조 결과는 이번 편에서 산출하지 않았다. 이 계획은 데이터가 제공하는 다중 기록 구조를 활용한 제안이다.

### 4.2 다른 벤더/산업 실무 검증 자료

| 자료, 저자/연도/발행처 | 독립 참값의 성격과 접근 기록 | 접근/라이선스와 한계 |
|---|---|---|
| ServiceNow Research, VideoCUA, Xiangru Jian 외, CUA-Suite, 2026, ICLR Workshop on Lifelong Agents: Learning, Aligning, Evolving (데이터 카드의 서지) | 약 10K 작업, 55시간, 30fps 연속 화면 녹화, 87개 전문 앱; task_id별 action_log.json 및 video.mp4, timestamp와 groundcua_id로 연결. 화면을 별도 사람이 판독하면 가시적 조작의 독립 확인 가능 | 공개 Hugging Face, MIT로 표시. 화면과 action log의 계측 독립성 및 자연 발생 누락률은 not found. 에이전트의 서버/캐시 접근, 도구 퇴역 결과도 없음. https://huggingface.co/datasets/ServiceNow/VideoCUA/blob/main/README.md ; https://openreview.net/forum?id=IgTUGrZfMr |
| Microsoft, 50BusinessAssignmentsLog, GitHub 공개 데이터(개인 저자/연도 not found) | 저장소 설명은 50개 업무와 165개 기록, 포맷 문서는 프로세스당 3개 기록이라고 설명. ProcessId, RecordingId, StepId, timestamp, label_EventName/Id, application 필드 | MIT로 표시. 원시 CSV 제공. 문서의 50×3=150과 저장소 설명 165의 불일치는 실제 행으로 확인 필요; 이번에는 파일 전체 수 집계 not found. 별도 영상이나 독립적인 정답 라벨 작성 절차는 not found. 마스킹 파서의 smoke test 자료. https://github.com/microsoft/50BusinessAssignmentsLog ; https://github.com/microsoft/50BusinessAssignmentsLog/blob/main/data/data_format.md ; https://github.com/microsoft/50BusinessAssignmentsLog/blob/main/data/Recorded_Business_Tasks.csv |
| DARPA/Boston Fusion/Five Directions, Operationally Transparent Cyber (OpTC) Data Release, 2019 평가/공개 저장소 | 공격/정상 워크로드의 계측 시험, red team이 구성한 별도 ground-truth PDF, 호스트/네트워크 로그; 1,000호스트 규모 중 저장공간 제한으로 500호스트 데이터 수집, 약 1TB 압축 JSON 자료라고 제공자 설명 | 공개 도메인·as-is. 사전에 계획된 보안 평가의 정답이지 개발 작업 사용/퇴역 정답 아님. 어느 500호스트인지의 확률 포함 설계 not found. 실제 다운로드·PDF 참값 행 대조 미수행. https://github.com/FiveDirections/OpTC-data/blob/master/README.md?plain=1 |
| Alexander D. Kent, 2015, Comprehensive, Multi-Source Cyber-Security Events, Los Alamos National Laboratory, DOI 10.17021/1179829 | 기업망 58일, 5개 데이터 요소, 1,648,275,307개 이벤트, 12,425 사용자, 17,684 컴퓨터, 62,974 프로세스. redteam.txt의 참값은 인증 데이터에서 선별된 알려진 침해 행이므로 독립 로그 관측으로 세면 안 됨 | 제공 기관은 저작권 등 권리를 가능한 범위에서 포기; 다운로드 양식에 이메일 및 사용 목적 요구. 약 12GB 압축; 호스트별 누락 및 개발 workflow 정답 not found. https://csr.lanl.gov/data/cyber1/ ; https://doi.org/10.17021/1179829 |
| CMU Software Engineering Institute/CERT 및 ExactData, 2016 공개 자료, Insider Threat Test Dataset; Joshua Glasser, Brian Lindauer, 2013, IEEE Security and Privacy Workshops, Bridging the Gap | 합성 정상/이상 사용자 기록 및 시나리오 answer key. 기록과 별도 정답 파일은 있으나 동일 생성 환경의 합성 자료 | 공개 다운로드 DOI; 실제 압축파일의 세부 재배포 조건은 확인 필요(이번 직접 검사 not found). 자연 발생 작업 패턴이나 도구 퇴역에 대한 외적 타당성 없음. https://www.sei.cmu.edu/library/insider-threat-test-dataset/ ; https://doi.org/10.1184/R1/12841247.v1 ; https://www.sei.cmu.edu/library/bridging-the-gap-a-pragmatic-approach-to-generating-insider-threat-data/ |
| Microsoft AIOpsLab, GitHub 공개 벤치마크(문서의 개인 저자/연도 not found) | workload 생성, fault injection, agent session trace, evaluator가 별도로 구성되는 재현 가능한 운영 에이전트 시험 환경 | 공개 구현; 이번에 실험 환경을 실행하지 않았으며 원시 workflow/독립 도구 사용 참값 전체 세트와 실제 누락률 not found. 검증 harness의 선례이지 통계 추정의 실증 결과 아님. https://github.com/microsoft/AIOpsLab/ |

가장 적합한 외부 비교 조합은 Solve4X로 다중 모달리티 경계와 보이지 않는 업무를, VideoCUA로 화면-입력 동작의 대응을, AIOpsLab으로 독립 시나리오와 자동 평가의 구조를 확인하는 것이다. OpTC는 저장 용량으로 일부 호스트만 관측되었을 때의 범위 검증에 참고할 수 있지만 보안 이벤트를 업무 사용량으로 바꾸어 집계할 수는 없다. 각 자료의 출처는 표에 명시했다.

**엄격한 요청에 대한 답:** 실제 에이전트 보조 소프트웨어 개발 프로젝트에서 적격 작업의 독립 전수 참값, 자연 발생하는 채널별 표본화/누락 로그, 기능/버전별 퇴역 여부 및 이후 업무 성과까지 동시에 제공하는 공개 데이터는 not found. 공개 자료들은 원래 문제의 일부 구성요소를 검증할 수 있는 자료이지 전체 문제를 직접 해결한 검증 자료가 아니다. 인위적인 trace 마스킹은 가능하지만 제공 자료가 자연적으로 어떤 확률표본인지 확인하지 않고 실제 검출률을 추정하지 않는다.

## 5. (e) 재현 가능한 실무 정책 비교 — 누락을 숨기면 어떻게 퇴역 판단이 틀리는가

### 5.1 비교 질문과 기준선

이 편에서 실제로 실행한 계산은 위 벤더 사례를 단순화한 **고정 합성 모집단의 결정론적 스트레스 시험**이다. Azure/Datadog의 추적 표본, Google/AWS의 특정 채널 미수집, 보고서 지연과 수집 정상 표시 오류를 모사한다. 수치 자체는 가정이며 해당 제품의 실제 표본율 또는 실패율을 추정한 것이 아니다. 관련 실무 근거: https://learn.microsoft.com/en-us/azure/azure-monitor/app/metrics-overview ; https://docs.datadoghq.com/tracing/trace_pipeline/trace_retention/ ; https://docs.cloud.google.com/logging/docs/audit/configure-data-access ; https://docs.github.com/en/enterprise-cloud%40latest/copilot/reference/copilot-usage-metrics/reconciling-usage-metrics

비교 정책의 공통 보호 규칙: 필수 의존성 P는 로그와 무관하게 유지. 비보호 기능은 관측 창의 작업 사용률 $\tau=0.05$를 경계로 분류한다. 5%는 이번 합성 시험을 위한 임의의 수치이며 실제 정책 임계값 근거는 not found.

- B0(로그 건수 기준선): 확정 양성 관측 $y/N\ge\tau$면 유지 K, 작으면 퇴역 후보 R. 관측되지 않은 작업을 사실상 모두 미사용으로 처리한다.
- B1(관측 범위 게이트): 양성 $y/N\ge\tau$면 유지 K. 최악 조건 상한 $(y+u)/N<\tau$인 경우에만 퇴역 후보 R. 나머지는 보류 D. 이 정책은 실제 미사용이 인증되지 않은 작업을 $u$에 포함한다.
- 두 정책의 R은 사용량 관점의 후보일 뿐 실제 삭제 승인 아님. 보호 규칙을 두 정책 모두에 동일하게 적용하여 관측 결측의 영향만 비교한다.

B1은 기존 편의 통계 보정 방식을 반복하는 것이 아니라, 실무상 **관측 계약이 정상인지 먼저 검증하는 최소 승인 게이트**를 시험한다. 알려진 포함 확률이 있을 때는 Azure식 가중 추정으로 보류 비용을 줄일 수 있지만, 그 방식의 추가 성능은 이번 비교에서 측정하지 않았다.

### 5.2 입력 모집단 및 홀드아웃

각 case에는 기능 5개(U/L/M/H/P), 기능당 적격 작업 100건(i=0…99)이 있다. i<80은 서버/MCP 경로, i>=80은 직접 CLI 경로를 대표한다고 가정했다. 기능마다 적격성은 모두 1, 호출은 작업당 0 또는 1이며 실제 사용 ID를 아래처럼 고정했다. 실제 독립 양성 정답은 합성 배열이며, 추정 알고리즘에 전체 배열을 제공하는 것이 아니라 마스크로 남겨진 양성 ID 및 외부에서 확인할 수 있는 관측 상태만 전달한다. 코드에서는 계산의 투명성을 위해 배열에서 마스킹하여 y, u를 만든다.

| 기능 | 기준 개발 case A 실제 사용 ID | 홀드아웃 B 실제 사용 ID | 완전 사용률 | 운영 참값(합성 정의) |
|---|---|---|---|---|
| U | 없음 | 없음 | 0/100 | R 가능 |
| L | 1,40,85 | 86,93,97 | 3/100 | R 가능 |
| M | 1,12,22,30,48,53,72,95 | 80–87(8건) | 8/100 | K |
| H | 0,4,8,…,96(25건) | 70–94(25건) | 25/100 | K |
| P | 91 | 96 | 1/100 | K: 필수 보호 |

A와 B는 집계 참값이 동일하나 B의 중간 사용량 M은 전부 CLI에 몰려 있다. 관측률 보정 방식이 전혀 다른 사용 경로에서도 이전되는지를 확인하기 위해 그렇게 설계했다. 이것은 실제 통계적 외부 홀드아웃이 아니라 구조가 달라진 별도 합성 사례임을 명시한다. A를 보고 규칙의 수식 또는 기준값을 B에서 다시 맞추지 않는다.

| 마스크 | 실제 양성 trace가 보이는 조건 | 인증 가능한 전체 작업 관측 범위 | 의미 |
|---|---|---|---|
| full | 모든 작업 | 모든 작업 | 완전 기준선 |
| flat25 | i mod 4=0 | 같은 25개 작업 | 결정론적 25% 작업 표본 스트레스, 실제 무작위 표본 아님 |
| tail20 | i mod 5=0인 양성만 남김 | 없음 | 결과 중심 로그만 남겨 음성을 인증할 수 없는 경우의 모사; 실제 오류 분포 아님 |
| cli_down | i<80 | i<80 | 직접 CLI 경로 장애/비계측 |
| delay15 | i<85 | i<85 | 최근 15개 작업의 로그 수신 지연 |
| false_green | i<80 | 시스템이 모든 작업을 정상이라 잘못 표시 | 관측 계약 자체가 잘못된 반증 사례 |

tail20에서 보이는 trace는 직접 양성으로만 확정하고 나머지를 unknown으로 둔다. 해당 보존 필터를 실제 성공·오류 플래그에 매핑하는 작업은 별도 현장 검증 필요. false_green은 게이트가 정상이라 믿는 범위와 실제 기록 범위가 다른 경우를 모사한다. 이 경우 B1의 정확한 범위라는 가정이 깨지므로 수학적으로 보호되지 않는다.

### 5.3 실제 실행 결과

아래 결과는 이번 대화 중 JavaScript로 실행해 산출했다. 정책 판정열은 U,L,M,H,P 순서로 표시했다. R=퇴역 후보, K=유지, D=보류. 거짓 퇴역 수의 분모는 운영 참값 K인 기능 3개(M,H,P), 올바른 퇴역 수의 분모는 R 가능한 기능 2개(U,L), 보류율 분모는 전체 5개이다.

| case | 마스크 | B0 판정 | B1 판정 | 거짓 퇴역 건수 B0/B1 (/3) | 올바른 퇴역 건수 B0/B1 (/2) | B1 보류 (/5) |
|---|---|---|---|---:|---:|---:|
| A | full | RRKKK | RRKKK | 0/0 | 2/2 | 0 |
| A | flat25 | RRRKK | DDDKK | 1/0 | 2/0 | 3 |
| A | tail20 | RRRKK | DDDKK | 1/0 | 2/0 | 3 |
| A | cli_down | RRKKK | DDKKK | 0/0 | 2/0 | 2 |
| A | delay15 | RRKKK | DDKKK | 0/0 | 2/0 | 2 |
| A | false_green | RRKKK | RRKKK | 0/0 | 2/2 | 0 |
| B | full | RRKKK | RRKKK | 0/0 | 2/2 | 0 |
| B | flat25 | RRRKK | DDDKK | 1/0 | 2/0 | 3 |
| B | tail20 | RRRKK | DDDKK | 1/0 | 2/0 | 3 |
| B | cli_down | RRRKK | DDDKK | 1/0 | 2/0 | 3 |
| B | delay15 | RRKKK | DDKKK | 0/0 | 2/0 | 2 |
| B | false_green | RRRKK | RRRKK | 1/1 | 2/2 | 0 |

대표적인 홀드아웃 CLI 장애에서 M은 실제 8건 모두 CLI 경로에 있으므로 B0의 관측값은 0/100=0%. B1은 CLI에 노출된 20개 작업의 미관측을 확인하므로 범위 [0%,20%], 따라서 보류다. 관측 계약이 잘못된 false_green에서는 u=0으로 오판하여 두 정책 모두 M을 퇴역 후보로 잘못 판단한다. 또한 B1은 결측이 클 때 실제 U/L의 퇴역 가능성을 증명하지 못해 보류가 늘어난다.

B의 정상적으로 감지된 결측 4종(flat25, tail20, cli_down, delay15)을 합쳐 비교하면 거짓 퇴역 판정은 B0 3/12(25%), B1 0/12(0%); B1 보류는 11/20(55%). 올바른 퇴역은 B0 8/8, B1 0/8이다. 여기서 분모 12=3 기능×4 마스크, 20=5 기능×4 마스크, 8=2 기능×4 마스크. 동일한 기능이 여러 마스크에 반복되므로 독립 표본 12건이라는 해석은 금지한다. 이는 고정 스트레스 사례의 설명 지표이지 모집단 통계나 신뢰구간이 아니다. false_green은 따로 보고하며 여기서는 B1도 실패한다.

정책 평가 지표의 정의:

$$
F_R=\frac{\#\{j:T_j=K,d_j=R\}}{\#\{j:T_j=K\}},\qquad
C_R=\frac{\#\{j:T_j=R,d_j=R\}}{\#\{j:T_j=R\}},
$$
$$
D_R=\frac{\#\{j:d_j=D\}}{J},\qquad
F_{\mathrm{flip}}(s)=\frac{\#\{j:d_j(s)\ne d_j(full)\}}{J}.
$$

$T_j$는 실험 참값, $d_j$는 판정, $J$는 비교하는 기능/버전 수, $s$는 동일하게 적용한 마스크. 단위는 기능 개수 비율; 분모가 0이면 not found. 홀드아웃 CLI 장애에서 flip은 B0 1/5, B1 3/5이다. B1의 flip이 더 큰 것은 더 불안정하게 틀렸다는 뜻이 아니라 R→D와 K→D로 안전하게 결정을 변경했음을 나타낸다. 따라서 flip만 최소화하는 목표는 부적절하다.

### 5.4 재현 코드 (Node.js, 외부 의존성 없음)

아래 코드는 위에서 실행한 계산과 동일하다. 순수 열거라 난수나 외부 API를 사용하지 않으며, 결과를 재현하기 위해 따로 다운로드할 자료가 필요하지 않다. 코드에 포함된 숫자는 실험 가정이다.

~~~javascript
const N = 100, tau = 0.05;
const range = (a,b,step=1) =>
  Array.from({length:Math.ceil((b-a)/step)},(_,k)=>a+k*step);

const data = {
  A: {U:[], L:[1,40,85], M:[1,12,22,30,48,53,72,95],
      H:range(0,100,4), P:[91]},
  B: {U:[], L:[86,93,97], M:range(80,88),
      H:range(70,95), P:[96]}
};
// First function: visible positive. Second: certified scope.
const masks = {
  full:        [i=>true,    i=>true],
  flat25:      [i=>i%4===0, i=>i%4===0],
  tail20:      [i=>i%5===0, i=>false],
  cli_down:    [i=>i<80,    i=>i<80],
  delay15:     [i=>i<85,    i=>i<85],
  false_green: [i=>i<80,    i=>true]
};
const rows=[];
for(const [split,tools] of Object.entries(data)){
  for(const [mask,[visible,cert]] of Object.entries(masks)){
    let b=[],g=[],fn0=0,fn1=0,hold=0,cr0=0,cr1=0;
    for(const [j,ids] of Object.entries(tools)){
      // Test harness masks the complete truth to generate observed inputs.
      const observed=new Set(ids.filter(visible));
      const y=observed.size;
      const u=range(0,N).filter(i=>!cert(i)&&!observed.has(i)).length;
      const truth=j==="P"||ids.length/N>=tau;
      const base=j==="P"||y/N>=tau?"K":"R";
      const gate=j==="P"||y/N>=tau?"K":(y+u)/N<tau?"R":"D";
      b.push(base); g.push(gate);
      fn0+=truth&&base==="R"; fn1+=truth&&gate==="R";
      hold+=gate==="D";
      cr0+=!truth&&base==="R"; cr1+=!truth&&gate==="R";
    }
    rows.push({split,mask,b:b.join(""),g:g.join(""),
      falseRetire:[fn0,fn1],correctRetire:[cr0,cr1],defer:hold});
  }
}
console.table(rows);
~~~

위 실험에서 B1의 장점은 인증된 음성 및 분모의 정확성을 가정할 때 이론적으로 자명한 보수성이다. 따라서 false_green 반증이 중요하고, 실제 현장 검출률이나 통계적 우월성을 이 합성 실험에서 입증했다는 주장은 하지 않는다. B1이 U/L 퇴역을 구분하지 못하는 경우도 대가로 정직하게 보고했다.

### 5.5 외부 자료 검증과 현장 판정 실험 계획 (아직 실행하지 않음)

1. Solve4X의 원본 scene 및 참값 라벨을 원래 라이선스 허용 범위에서 확보하고 파일 해시를 기록한다. 논문과 공식 문서상 모달리티는 36장면, 121개 프로세스 인스턴스이며 장면을 섞어 동일 업무를 훈련·검증에 중복 사용하지 않는다. 예시 split: 사전에 scene 01–15 개발, scene 16–36 홀드아웃으로 고정(본 보고서의 제안; 실제 분포는 먼저 데이터 접근 후 확인). 동작 추적 채널은 후반 장면에 없으므로 바로 구조적 미관측 시험이 된다. https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11305206/
2. 영상 라벨을 먼저 판독하고 행위자·객체·프로세스 인스턴스·활동 및 시각구간을 확정한다. 화면/영상에서 검증할 수 없는 API의 미사용은 단정하지 않는다. 기능 후보 매핑을 미리 결정하고 holdout의 실제 라벨을 보며 바꾸지 않는다.
3. 시스템 로그 및 브라우저 task-mining 로그에 (a) 채널 단위 마스크, (b) 알려진 표본 확률로 작업 단위 마스크, (c) 오류/고빈도 위주 보존, (d) 시간 절단을 적용한다. 원본 파일은 수정하지 않고 변환 코드와 시드를 보존한다. 모든 정책은 같은 마스크로 평가한다. VideoCUA에서는 앱별 또는 작업 유형별 홀드아웃을 구성해 영상과 action log를 비교한다. https://huggingface.co/datasets/ServiceNow/VideoCUA/blob/main/README.md
4. 실제 개발 환경에서는 등록된 작업 목록으로부터 로그와 독립적으로 뽑은 감사 표본에서 양성 및 음성 라벨을 확인한다. 표본에 포함될 수 없는 경로는 구조적 미관측으로 분리. 수집기 상태뿐 아니라 로컬/캐시/직접 하위 실행을 포함한 실제 canary를 주입하여 측정한다. AWS Well-Architected의 사용자 활동 계측 및 합성 활동 검증을 참조한다. https://docs.aws.amazon.com/wellarchitected/2023-04-10/framework/ops_telemetry_customer_telemetry.html
5. 유지/비활성화/대체 정책을 선택된 작업에 가역적으로 적용하여 기준선과 동일 스냅샷의 쌍을 만든다. 실제 필요한 회귀 시험, 결과 유효성, 승인 근거 복원, 실패 및 복구 비용을 별도 측정한다. P는 어떠한 누락 마스크에서도 임의 제거하지 않는다. 운영 업무를 건드리는 위험 있는 실험은 shadow/격리 환경에서 먼저 수행한다. https://docs.cloud.google.com/policy-intelligence/docs/iam-simulator-overview ; https://launchdarkly.com/docs/home/flags/delete
6. B0, B1 및 알려진 확률에 대한 가중 추정 추가 정책을 비교하여 거짓 퇴역과 보류율의 trade-off를 제시한다. 작업 적격 분모, 실제/가시성 상태, 감사자 불일치, 적용 도구 버전 및 마스크 사양을 공개 가능한 수준으로 동결한다. 합격 수치는 현장 위험 계약으로 사전 승인하고 동일 지표로 홀드아웃을 평가한다. 표준이 제시한 보편적인 임계값은 not found.

반증 기준(제안): (i) 독립 검증이 관측 정상으로 표시한 채널에서 실제 양성이 누락되는 경우, 해당 coverage 인증을 철회하고 B1을 재시험한다. (ii) 보호 규칙을 통과해도 필수 작업/시험/승인 재구성의 실제 파손이 하나라도 나타나면 해당 퇴역 변경 중단 및 복구. (iii) unknown이 너무 넓어 저사용 기능을 구별하지 못하고 감사 비용이 회수 이익을 넘으면 B1을 사용량 추정의 최종 방법으로 채택하지 않는다. (iv) 새 환경·새 버전에서 가중 추정치의 오차/구간 포함률이 사전 계약 수준을 벗어나면 이전 모형을 기각한다. (v) 화면 라벨의 참값 범위를 넘는 하위 호출을 참값으로 처리했다면 해당 외부 검증은 무효. 위 기준은 D104 연구 설계이며 FDA 및 NIST의 위험에 맞춘 검증·변경 관리 근거를 참조한다. https://www.fda.gov/media/188844/download ; https://csrc.nist.gov/pubs/sp/800/53/r5/final

## 6. 기존 제품의 선택적 재검증과 지식 기반 감사

### 6.1 FDA CSA의 직접 관련 예시: 변경 이후에도 증거가 유효한가

FDA CDRH/CBER의 2026-02-03 Computer Software Assurance 지침은 의료기기 생산/품질 소프트웨어의 위험과 의도된 용도를 기준으로 보증 활동의 강도를 정하는 비구속 권고이다. 특히 부록 A의 SaaS PLM 예시는 프로젝트 요구사항, 역할, 의존성, 산출물, 변경 모니터링 등 D104와 구조적으로 유사한 기능을 다룬다. p.34–35의 예에서는 SaaS 업데이트의 변경 및 시험 결과를 공급자로부터 받고, 제조사가 의도된 용도에 대한 변경 영향 및 위험에 맞는 assurance를 수행하고 기록한다. 위험 수준에 따른 증거의 적절성을 평가하는 것이지 이용률이 낮으면 시험을 생략하라는 지침은 아니다. 원문 텍스트 및 pp.12, 35 이미지 확인. https://www.fda.gov/media/188844/download

이 지침에서 본 프로젝트로 가져올 수 있는 원리는 다음 세 가지다. 실제 법적 의무나 의료기기 규제 준수 판정은 이 보고서의 범위 밖이다.

- 기능의 의도된 용도를 등록하고, 시험이 실제로 그 용도를 검증하도록 연결한다.
- 공급자/에이전트 버전 변경 통지를 받으면 영향 및 위험을 새로 평가하고 기존 시험의 유효성을 확인한다.
- 의도된 용도, 위험 분석, 시행한 시험/결과, 문제 및 해결·정당화, 판단자와 시각을 기록한다.

출처: FDA, 2026, V.A와 Appendix A, Table 5, pp.12, 34–35, https://www.fda.gov/media/188844/download

### 6.2 증거의 세 가지 서로 다른 상태

D104 구현 제안은 아래 세 질문을 별개로 계산하는 것이다. 증거가 최근 생성되었다고 현재 소스에 맞는 것은 아니며, 해시가 일치한다고 시험이 충분하다는 뜻은 아니다. 이 구분의 표준적 근거는 NIST AU-11/CM-3/CM-4와 FDA CSA의 변경 평가·기록 권고다. https://csrc.nist.gov/pubs/sp/800/53/r5/final ; https://www.fda.gov/media/188844/download

| 판정 | 필요한 자료 | 실패 상태 |
|---|---|---|
| Historical recoverability | 당시 원본 commit SHA·파일 digest·정책 버전·관측 창·로그 snapshot manifest·질의 코드·판정·승인 | 원본 만료, 근거 미확보, 정책 버전 유실, 재현 실패 |
| Current validity | 현재 요구/코드/테스트/도구/수집 정책의 해시 및 변경 영향, 실제 유효성 검증 | 이전 버전의 근거, 채널 변경, 시험 환경 변화, 적용 범위 이탈 |
| Decision fitness | 위험/의존성/선택 재검증 결과/대체 경로 및 승인 | 희귀 필수 도구 누락, 시험이 의도된 용도를 다루지 못함, 검토 보류 |

실무용 증거 원장을 제안한다. 사용 이벤트 원장과 별도로 decision_evidence_manifest 객체를 유지한다.

| 그룹 | 필수 요소 |
|---|---|
| 입력 식별 | decision_id, cutoff_utc, window_start/end, actual_data_watermark, population_manifest_hash |
| 근거 식별 | URI, source_blob_sha/digest, schema_version, parser/query hash, capture_policy_hash, channel_coverage, dropped_ranges, retention_expiry |
| 계산 결과 | observed_yes, verified_no, unknown, numerator, denominator, estimate, bound, units, threshold, assumptions |
| 변경 맥락 | requirements, change_sha, tool version, dependency edge, tests/run IDs, environment digest, review decision, artifact digest |
| 재현 및 승인 | executable version, parameters, random seed if used, outcome, reviewer, approved_at, limitations, restore/test procedure |
| 권한/보존 | access classification, authorized reader, lawful retention, redaction status, deletion record, minimum reproducible evidence |

표의 필드 자체는 프로젝트 제안이다. 원본을 무조건 장기 보존하라는 뜻이 아니다. NIST AU-11의 기간은 조직 정책에 따라 정의되고, AU-14 세션 감사에는 개인정보 위험 고려가 포함된다. Power Automate의 개인정보 제거 사례처럼 내용은 허용 범위에서 최소화하고, 삭제 사실 및 데이터 가시성의 한계를 기록한다. https://csrc.nist.gov/CSRC/media/Projects/risk-management/800-53%20Downloads/800-53r5/SP_800-53_v5_1-derived-OSCAL.pdf ; https://learn.microsoft.com/en-us/power-automate/process-advisor-security

GitHub의 artifact attestations는 빌드 출처를 생성·확인하는 실제 도구이며, 바이너리 및 컨테이너의 검증에 활용할 수 있다. 별도의 offline verification 경로도 제공한다. 빌드 출처 증명은 의사결정의 의미적 정당성이나 테스트 충족 여부까지 증명하지 않는다. 따라서 artifact digest와 attestation을 요구·시험·리뷰 증거 원장의 연결점으로 활용하고, 근거 자체의 정확성은 별도 검토한다. https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations ; https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/verify-attestations-offline

### 6.3 선택적 재검증 지표와 원칙

다음은 실무 감사용 정의이며 표준의 명칭/공식을 그대로 인용한 것이 아니다. $A_\Delta$는 변경 $\Delta$에 대해 독립 영향 검토에서 필요하다고 정한 증거 집합, $V_\Delta$는 현 버전에서 타당성이 확인된 증거 집합이다. $D$는 감사하기로 선정한 과거 결정 집합이다.

$$
F_\Delta=|A_\Delta\cap V_\Delta|/|A_\Delta|,\qquad
R_{\mathrm{decision}}=\frac{\sum_{d\in D}\mathbf1(\mathrm{reconstructed}(d)=\mathrm{true})}{|D|}.
$$

$F_\Delta$의 분모는 요구되는 증거 항목 개수(누락 항목 포함), $R_{\mathrm{decision}}$의 분모는 감사된 결정 수. reconstructed=true는 원본 식별·조회·무결성·시각 범위·정책 버전·분모와 계산·최종 판단을 복원하고 사전 정의한 허용 기준으로 비교했다는 뜻이다. 단지 최종 라벨이 같거나 hash만 존재하는 것으로 성공이라 하지 않는다. 분모가 0이면 not found.

다음 선택 재검증 산식도 제안한다. $T_\Delta$는 선택된 시험 집합, $T^*_\Delta$는 홀드아웃의 독립 전체 검토/실험에서 확인된 필요 시험 집합, $T_{\mathrm{full}}$은 전체 시험 수가 아니라 전체 시험의 고유 ID 집합이다.

$$
R_{\mathrm{impact}}=\frac{|T_\Delta\cap T^*_\Delta|}{|T^*_\Delta|},\qquad
S_{\mathrm{test}}=1-\frac{|T_\Delta|}{|T_{\mathrm{full}}|}.
$$

두 비율은 시험 ID 개수 기준, 분모 0은 not found. 시험 시간 절감은 별도로 전체 시험과 선택 시험의 실제 wall-clock 또는 계산시간을 같은 환경에서 측정한다. 위험한 기능에서는 $R_{\mathrm{impact}}$의 확인 없이 $S_{\mathrm{test}}$만 높이는 것을 목표로 삼지 않는다. 필요한 시험 집합의 참값을 정의할 수 없으면 recall not found로 표시한다. 선택 재검증의 실무 근거는 NIST CM-3(2)/CM-4 및 FDA CSA의 위험에 비례한 assurance 활동이다. https://csrc.nist.gov/CSRC/media/Projects/risk-management/800-53%20Downloads/800-53r5/SP_800-53_v5_1-derived-OSCAL.pdf ; https://www.fda.gov/media/188844/download

예시(가상): 50개의 요구 증거 중 변경의 영향으로 5개가 재검증 대상이고 4개만 유효성 확인되면 변경 관련 증거 충족률 4/5=80%. 원래 시험 100개 중 10개를 선택했다면 시험 수 절감은 90%이나 독립 영향 검토가 필요 시험 12개를 찾아 그중 9개가 선택되었으면 영향 recall은 9/12=75%이다. 수가 적게 실행됐다는 성과만으로 안전한 선택이라고 할 수 없다.

### 6.4 변경 유형별 현장 조치

| 변경 | 선택 재검증 범위(제안) | 추가로 확인할 근거 |
|---|---|---|
| 수집기/로그 parser 업데이트 | 동일 입력 replay, 전체 건수 대비 가중치 집계, drop·중복·ID mapping, 정답 fixture | 이전/새 parser 결과, policy hash, 원본 접근 |
| 에이전트 도구 버전 업데이트 | 호출 의미·권한·성공/실패·직접 접근 및 우회 경로, 해당 기능의 요구/시험 | 신규 버전의 canary, 이전 검출률 이전 가능성 |
| 데이터 보존 필터 변경 | 영향을 받는 창의 사용률 및 unknown 구간 재계산 | 원본 sample unit, 확률·선택 이유, 기간 및 만료 |
| 도구 퇴역 또는 대체 | 정적 의존성, 동적 사용, 드문 필수 업무 및 rollback, 기존 결정 재구성 | 소유자 승인, 변경 전후 paired replay, 복구 절차 |
| 증거 원본 삭제/권한 변화 | 영향받은 결정의 recovery와 현재 freshness 검토 | 법적 보존 조건, 최소 증거 보존, 미확보 사유 |
| 요구사항/시험/산출물 변경 | 영향 그래프를 기준으로 선택 검증; 연결이 확인되지 않으면 범위를 넓힘 | 새로운 요구 버전, test run, 승인 및 artifact digest |

출처와 적용의 근거: https://csrc.nist.gov/pubs/sp/800/53/r5/final ; https://www.fda.gov/media/188844/download ; https://launchdarkly.com/docs/home/flags/code-references ; https://docs.cloud.google.com/policy-intelligence/docs/iam-simulator-overview ; https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations

## 7. 현장과 학술 방법 사이의 차이, 확립된 것과 미해결된 것

| 쟁점 | 현장 제품에서 실제 확인한 동작 | 연구 수준에서 추가해야 하는 부분 |
|---|---|---|
| 분모 | 좌석, 고유 사용자, principal, 호출 trace, 권한 등을 제품 목적에 맞게 따로 집계 | 우리 적격 작업 단위의 전수 원장과 의미적 도구 매핑. https://www.finops.org/framework/capabilities/licensing-saas/ ; https://docs.github.com/en/copilot/reference/copilot-usage-metrics/copilot-usage-metrics |
| 결측 | 추적 미지원, telemetry 설정, 보존 필터, cap, 가시성 차이 | 독립 양·음성 감사로 실제 검출·오탐을 추정하고 새 경로의 양의 지원을 확인. https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html ; https://learn.microsoft.com/azure/azure-monitor/app/sampling |
| 표본 | 알려진 가중치/flat sample 및 진단 목적의 비균등 보존 | 확률 표본과 진단 표본의 목적 분리, 분모에 맞는 가중 및 구간 검증. https://docs.datadoghq.com/tracing/trace_pipeline/trace_retention/ ; https://learn.microsoft.com/en-us/azure/azure-monitor/app/metrics-overview |
| 퇴역 | 기간 규칙·후보 생성·코드 참조·정책 replay·소유자/관리자 검토 | 미래 필요성의 독립 라벨, 드문 필수 작업, 회수 후 실제 결과 및 손실 기준. https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/t_AddAReclamationRule.html ; https://launchdarkly.com/docs/home/flags/code-references ; https://docs.cloud.google.com/policy-intelligence/docs/iam-simulator-overview |
| 표준 감사 | 이벤트·장애·보존·변경 통제를 설정하고 위험에 비례하여 검증 | 실제 근거 재구성 시험의 표본 설계와 측정 결과, 자동 도구의 검증 허용오차. https://csrc.nist.gov/pubs/sp/800/53/r5/final ; https://www.fda.gov/media/188844/download |
| 독립 데이터 | 멀티모달 업무 라벨, 화면+입력 로그, 독립 fault 시나리오가 공개되기도 함 | 자연 누락률, 모든 경로, 개발 작업 대표성, 실제 퇴역 반사실 정답을 한 데이터에 결합. https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ ; https://huggingface.co/datasets/ServiceNow/VideoCUA/blob/main/README.md |

실무에서 회수 후보가 자주 사용되는지, 모든 현장이 동일한 방식을 채택하는지에 대한 산업 전체 보급률은 not found. 위는 여러 공급자가 공개한 실제 제품 구현과 개별 사례의 공통 구조를 비교한 것이며, 표준과 공개 문서가 특정 자동화 정책의 정확도를 보장하는 것은 아니다. 특히 라이선스 회수는 재할당으로 복구하기 쉬울 수 있지만 코드/도구 삭제나 과거 결정을 재현할 환경의 소실은 별도의 위험 평가가 필요하다는 것이 본 보고서의 설계 판단이다.

### 7.1 실행 가능한 우선순위

P0: 도구/기능/버전과 적격 작업 전수 원장, 직접 접근/서버/CI/브라우저/캐시/하위 프로세스 경로 사전을 만든다. 수집 계약에 장애, 보존, 지연, 제외 경로 및 책임자를 등록한다. 원본 행이 없다면 먼저 미관측인지 확인한다.

P1: 앞단 집계와 확률 표본 trace, 오류 중심 진단 trace, 변경/승인 증거를 분리한다. 독립 canary 및 소량의 동의된 작업 감사에서 실제 사용의 확정 양성·음성, 파서 오류, 전체 경로의 검출 가능성을 검증한다. 필수 기능과 신규 기능을 별도 보호 상태로 둔다.

P2: shadow 모드에서 B0/B1 및 가중 추정 후보를 동일 마스크·작업으로 비교한다. 최소화할 대상은 거짓 퇴역, 실제 필요한 업무의 파손 및 과도한 보류 비용이다. 운영 임계값을 결정하기 전에 홀드아웃과 독립 감사 결과를 기록한다.

P3: 퇴역 후보를 소유자에게 제시하되 코드/요구/테스트/리뷰/산출물 영향, 변경 전후 replay, 복구 경로를 함께 검토한다. 선택 재검증이 실패하거나 source recovery가 불가능하면 보류하고 가역 비활성화 이상으로 진행하지 않는다.

P4: 사후 정상성, 업무 완료, 복구 요청 및 증거 회수 결과를 측정하고 잘못된 관측 계약이 발견되면 과거 결정도 새로 표시한다. 과거 판정 기록은 수정해서 덮지 않고 정정 버전을 추가한다.

우선순위는 연구자의 제안이다. 근거: AWS Well-Architected telemetry 지침, ISO/IEC 19770 신뢰 데이터 우선 원칙, NIST 변경·감사 통제, Google replay, LaunchDarkly archive. https://docs.aws.amazon.com/wellarchitected/2023-04-10/framework/ops_telemetry_customer_telemetry.html ; https://committee.iso.org/sites/jtc1sc7/home/projects/flagship-standards/isoiec-19770-12017.html ; https://csrc.nist.gov/pubs/sp/800/53/r5/final ; https://docs.cloud.google.com/policy-intelligence/docs/iam-simulator-overview ; https://launchdarkly.com/docs/home/flags/delete

### 7.2 조사 한계 및 not found 원장

| 요청 | 조사 결과 |
|---|---|
| 우리와 같은 에이전트 프로젝트의 실제 채널별 검출확률/오탐률, 누락 분포, 적격 작업 분모 | not found |
| ISO/IEC/SEMI/VDA/VDI/ASTM/SAE가 직접 규정한 도구 퇴역용 사용률·보존 임계값 | not found; ISO의 공개 초록/위원회 자료에 근거했으며 유료 전체 조항을 확인한 것은 아님 |
| 특정 30/60/90일이 최적이라는 외부 대조 실험 | not found. 벤더 설정값과 관측 정책만 확보 |
| 실제 현장 고객의 거짓 회수율·장애율·대조군 및 비용 회피 산식 전체 | not found; 벤더 자체 사례의 발표치만 확보 |
| 독립 관찰과 로그가 동시에 있는 추가 공개 데이터 | Solve4X, VideoCUA 등 후보 확인. 전자는 실험실 ITAM, 후자는 화면 업무 조작. 자연 발생 표본 포함확률과 실제 퇴역 정답은 not found |
| 원시 데이터 독립 영상 판독 및 외부 결과 재현 | not found; Solve4X figshare DOI/직접 파일 페이지와 논문 페이지 일부가 403/reCAPTCHA 등으로 제한됨. 기관 공식 설명, 색인된 원문 및 데이터 카드로 서지·구조·라이선스 확인. 다른 대용량 자료의 내려받기/실행 미수행 |
| 현장 변화/반사실 효과의 실측 검증 | not found; 이번 비교는 명시된 합성 배열에 대한 실행된 스트레스 시험으로 한정 |
| 이번 조사의 자료 범위 | 일반 웹 검색과 공식 문서 원문 열람. 일부 최신 벤더 문서(예: Datadog markdown, GitHub 일부 문서)는 직접 open 실패로 검색 도구가 반환한 공식 본문에 의존. FDA 초기 PDF URL의 screenshot 요청은 실패했으나 정규 URL로 p.12, p.35 이미지 확인. NIST AU-5와 CM-3의 관련 PDF 페이지 이미지 확인. PRISMA식 전수 고찰 아님 |

검색 범위: ISO/IEC ITAM, data quality, ISO 19011, NIST AU/CM, FDA CSA, SaaS license reclamation, AWS IAM last accessed/CloudTrail, Google IAM recommender/policy simulator, Copilot usage coverage, Azure itemCount, Datadog retention, LaunchDarkly lifecycle, Power Automate task mining privacy, public independent workflow video access traces, IT asset management multimodal logs, OpTC 및 산업 데이터. 원문과 중복되는 통계 학술 문헌 및 ABB 사례는 의도적으로 본문 재조사 대상에서 제외했다. 적용하는 운영 임계값, 합성 데이터 및 결정 규칙은 사용자가 직접 승인한 값이 아니며 연구자 제안이다.

## 8. 이 시각에서 우리 경우 달라지는 점 → 최종 권고·출처

| 우선순위 | 우리 경우의 변경 권고 | 근거의 종류 | 출처 URL |
|---|---|---|---|
| P0 | 사용 로그가 아니라 적격 작업/기능/버전 원장을 먼저 만들고 좌석·사용자·작업·호출 분모를 분리 | ITAM/FinOps/Copilot 제품 정의 | https://committee.iso.org/sites/jtc1sc7/home/projects/flagship-standards/isoiec-19770-12017.html ; https://www.finops.org/framework/capabilities/licensing-saas/ ; https://docs.github.com/en/copilot/reference/copilot-usage-metrics/copilot-usage-metrics |
| P0 | 채널별 실제 계측 범위와 지연·누락·보존·신규 버전 상태를 증거에 포함 | 실제 벤더 추적 제약·감사 통제 | https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-events.html ; https://docs.cloud.google.com/logging/docs/audit/configure-data-access ; https://csrc.nist.gov/pubs/sp/800/53/r5/final |
| P0 | 미수집과 미사용을 구분; 관측 불명인 기능은 상한과 보류 상태 사용 | AWS 명시적 주의사항, 자체 수식·실험 | https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed-view-data.html ; https://docs.github.com/en/copilot/reference/copilot-usage-metrics/usage-metrics-coverage |
| P1 | 기본 집계·확률 표본·진단 보존을 분리; itemCount 등 알려진 가중치만 적용 | Azure 및 Datadog 실제 구현 | https://learn.microsoft.com/en-us/azure/azure-monitor/app/metrics-overview ; https://docs.datadoghq.com/tracing/trace_pipeline/trace_retention/ |
| P1 | 독립 영상/업무 관찰과 다중 채널 canary 검증; 개인정보 편집은 명시적 결측으로 기록 | 산업기관 데이터·벤더 계측 지침 | https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ ; https://huggingface.co/datasets/ServiceNow/VideoCUA/blob/main/README.md ; https://docs.aws.amazon.com/wellarchitected/2023-04-10/framework/ops_telemetry_customer_telemetry.html ; https://learn.microsoft.com/en-us/power-automate/process-advisor-security |
| P2 | 새 기능의 노출기간을 별도 계산하고 90일 등 벤더 기간을 자동 복제하지 않음 | AWS·Google 운영 설정 | https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-create-unused.html?icmpid=docs_iam_help_panel ; https://docs.cloud.google.com/policy-intelligence/docs/role-recommendations-overview |
| P2 | 동일 마스크 비교에서 false-retire뿐 아니라 보류율·관측 정상 표시 오류를 반증 지표로 사용 | 실제 replay 오류 처리와 자체 실험 | https://docs.cloud.google.com/policy-intelligence/docs/simulate-iam-policies ; https://csrc.nist.gov/pubs/sp/800/53/r5/final |
| P3 | 퇴역 후보는 코드 참조·필수 의존성·소유자 승인·가역 비활성화를 통과해야 함 | SAM, 기능 플래그 lifecycle의 실제 관행 | https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/t_AddAReclamationRule.html ; https://launchdarkly.com/docs/home/flags/code-references ; https://launchdarkly.com/docs/home/flags/delete |
| P3 | 변경 전후 동일 사례 replay, 위험별 선택 재검증, 실패 사례 및 재생 불가 분모 공개 | 실제 Policy Simulator 및 위험기반 CSA/CM | https://docs.cloud.google.com/policy-intelligence/docs/iam-simulator-overview ; https://www.fda.gov/media/188844/download ; https://csrc.nist.gov/pubs/sp/800/53/r5/final |
| P3 | 결정 당시 cutoff·원본 해시·정책 버전·판정 기록·artifact provenance를 보존; 현재 유효성·과거 복구를 분리 | 감사 보존 및 실제 provenance 검증 | https://csrc.nist.gov/pubs/sp/800/53/r5/final ; https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations ; https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/verify-attestations-offline |
| P4 | 절감/회피 및 복구비를 분리하고 보류와 실제 업무 파손을 평가 | 산업 고객 사례 및 FinOps, 비용 산식은 자체 제안 | https://zylo.com/case-studies/adobe-drives-innovation-and-massive-savings-with-zylo ; https://www.finops.org/framework/capabilities/licensing-saas/ |

