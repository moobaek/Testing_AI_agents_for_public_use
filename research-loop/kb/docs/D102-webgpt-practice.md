---
id: D102-webgpt-practice
question_id: D102
domain: development-management
source: webgpt-practice
title: 시험 통과와 채택 결정이 분리된 기록의 감사
origin: platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md — 화면 확인·독립 검토·채택 근거가 다른 과거 판정
---
# D102 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D102 연구 보고서 — 현장 실무에서 역사적 채택 판정을 감사하는 방법

조사 기준일: 2026-11-29 (한국 시간). 기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D102/webgpt.md (읽은 파일의 blob SHA: 4fe4099323db1e538ef8ffe2c50528305434ecd4). 기존 보고서의 PEP 사례, 학술 PR 채택 예측, NASA, PROV-O, SLSA 중심 조사를 되풀이하지 않고 VDA·ISO의 형상/변경 관리, FDA의 위험 기반 소프트웨어 보증, ALM/CI 벤더의 실제 동작, 품질 측정시스템 분석(MSA), Apache의 실제 릴리스 판정 기록을 추가한다. Deep Research는 사용하지 않았다.

## 0. 요약: 우리 프로젝트에서 바꿔야 할 것

**채택 판정 감사는 성공률을 예측하는 분류 모델을 만들기 전에, 판정이라는 측정시스템을 검증하는 일이다.** 어떤 사람이 어떤 후보 형상을 어떤 조건과 범위에서 승인했는지, 판단 시점에 이용할 수 있었던 자료를 다시 제시할 수 있어야 한다. 기존 연구의 결정/시험/릴리스 분리 원칙은 유지한다. 이번 관점에서는 다음과 같은 실무적 확장을 권한다.

- **승인 종류를 먼저 구분:** 변경 착수 승인, 구현 확인 및 종결, 출시 승인, 고객/환경에 대한 전달을 서로 대체하지 못하게 한다. Automotive SPICE 4.0의 SUP.10과 SPL.2가 바로 다른 단계로 다룬다. https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text
- **변경된 근거만 의심 표시:** Jama Connect의 suspect link와 Gerrit의 patch set 승인 승계 조건처럼, 기존 검증을 삭제하지 않고 영향이 있는 근거에 재확인 의무를 붙인다. 근거의 무조건 승계와 무조건 재실행을 모두 피한다. https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html ; https://gerrit-review.googlesource.com/Documentation/config-labels.html
- **권한과 배포 통제를 시험 실행 주체와 분리:** Azure Pipelines에는 환경 관리자가 별도로 설정하는 승인·검사와 우회 기록이 있다. 소프트웨어 개발 에이전트가 자신의 테스트를 실행했다는 사실은 운영 환경 승인과 같지 않다. https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals?view=azure-devops
- **판정자의 일치도를 품질검사처럼 측정:** Minitab의 Attribute Agreement Analysis는 같은 사람이 반복할 때의 일치, 사람들 사이의 일치, 기준 판정과의 일치를 따로 평가한다. 채택 판정 감사에서도 세 가지를 따로 보고한다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/attribute-agreement-analysis/what-is-an-attribute-agreement-analysis-also-called-attribute-gage-r-r-study/
- **실제 반례를 포함한 검증:** Apache Polaris 1.8.0 및 1.9.0의 출시 후보(RC) 다섯 건에서 후보 등록만으로 승인이라고 간주한 기준은 3/5 오채택, 결정 기록을 직접 복원한 방법은 0/2 오채택(승인 출력 중 오류)이다. 이것은 아래 §4~5의 수작업 추출 fixture에 대한 계산이며 통계적으로 검증된 일반 성능이 아니다. 1.8.0 RC0 취소 https://www.mail-archive.com/dev%40polaris.apache.org/msg05857.html ; RC1 취소 https://www.mail-archive.com/dev%40polaris.apache.org/msg05920.html ; RC2 승인 https://www.mail-archive.com/dev%40polaris.apache.org/msg05974.html ; 1.9.0 RC0 취소 https://lists.apache.org/thread/y5qs9omxb6cv368nsxvvnpvd7t9nyo74 ; RC1 승인 https://lists.apache.org/thread/4pdw79ckcqf3ttyvzhotot28w1yjohb4 .

### 0.1 근거의 구분 및 조사 가정

- **확립(해당 적용 범위에서):** 공개 표준·평가 모델·공식 프로젝트 규칙이 명시한 요구 또는 동작. 다른 업종에 자동 적용되는 의무로 해석하지 않는다.
- **실무(문서화된 구현/권고):** 벤더 사용자 지침, 도구의 기능, 실제 릴리스 담당자 기록. 특정 도구가 기능을 제공한다는 사실과 해당 기능이 모든 고객 조직에서 활성화되었다는 사실은 다르다.
- **실무 데이터:** 공개 기록에서 관측한 수치와 공급자의 교육용 예시. 별도의 일반화 검증 없이는 타사 성능으로 이전하지 않는다.
- **제안/미검증:** 본 보고서가 설계하는 규칙, 손실함수, 수식, 데이터 구조, 표본 계획 및 통과 기준. 표준이 정한 공식이라는 뜻이 아니다.
- **not found:** 조사 범위에서 확인하지 못한 자료. 근거가 없다는 사실과 해당 사건이 없었다는 사실을 동일시하지 않는다.

대상은 소프트웨어 프로젝트의 기록상 승인/채택이며, 실사용자 전환율이나 판매량의 채택은 제외한다. 내부 프로젝트가 정식 Automotive SPICE 평가나 의료기기 규제의 대상이라고 가정하지 않는다. 현재 제품의 사용자 승인 권한, 당시 에이전트 권한 및 기존 adopted 라벨 판정 규칙은 제공되지 않았으므로 not found. 파일 이름, 상태 플래그, 담당자의 직함만으로 권한을 추정하지 않는다.

이번 자료의 검색·열람 범위는 공식 웹 문서, 공개 PDF 본문 및 일부 페이지 이미지, 공개 메일 원문을 재현한 검색 색인, 공개 릴리스 인덱스다. 일부 메일 permalink 및 PDF 이미지의 직접 열람은 캐시 오류가 있었고, 릴리스 인덱스의 열람 사본과 최신 검색 색인의 버전 시점이 달랐다. 아래 사례는 확인된 메일 본문 색인과 교차 출처에 근거한다. 실제 RC 바이너리, 모든 투표 원문, 당시 PMC 명부 및 시험 로그 전체에 대한 독립 재검증은 not found. 내부 저장소 실제 라벨 감사도 하지 않았다.

## 1. (a) 실무에서 판정하는 단위, 판정의 시점

### 1.1 표준의 단계 구분을 관찰 단위로 바꾼다

VDA Working Group 13 (2023), Automotive SPICE Process Reference Model / Process Assessment Model, v4.0, VDA QMC, SUP.10, SUP.8, SPL.2, SWE.6, SUP.1. 이 공개 판본에는 변경 검토/승인과 형상 기준선, 검증, 출시가 별도 프로세스로 정의된다. 판본 번호와 해당 BP(기본 사례)를 적으면 감사자가 규칙을 찾기 쉽다. 원문: https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text ; 한국어 공개판: https://vda-qmc.de/wp-content/uploads/2026/05/Automotive-SPICE-PAM_40_Korean.pdf ; 판본 목록: https://vda-qmc.de/en/automotive-spice/automotive-spice-veroeffentlichungen/ . 조사 시점 공식 소개 페이지는 4.1을 안내하므로 4.0을 최신판이라고 부르지 않는다. 이번 BP 인용과 숫자는 실제 읽은 4.0 판본에 한정한다. https://vda-qmc.de/en/automotive-spice/

| 관찰할 승인/사건 | 시점과 판정 단위(제안) | 무엇이 직접 증거인가 | 해당 VDA 근거 |
|---|---|---|---|
| change authorization | 변경요청 ID + 요청 revision, 구현 착수 직전 | 변경 영향 평가 및 권한자의 착수 승인 | SUP.10.BP2–3 |
| implementation confirmation | 요청 ID + 구현 revision, 요청 종결 직전 | 영향받는 당사자의 구현 확인 | SUP.10.BP5–6 |
| verification | 검증 대상 revision + 시험 계획/범위, 시험 종료 | 합격 기준 및 실행 결과 | SWE.6.BP1–5 |
| release authorization | 출시 후보 ID + 형상 기준선, 전달 직전 | 명시된 출시 기준에 대한 승인 | SPL.2.BP1–5 |
| delivery | 승인된 출시 ID + 대상 고객/환경, 전달 사건 | 출시 패키지 전달 기록 | SPL.2.BP6–8 |
| baseline integrity | 형상 항목 집합 + 기준선 revision | 기준선 완전성·일관성, 복구 가능성 | SUP.8.BP5–8 |

표 전체 근거: https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text . 위 관찰 단위는 우리 프로젝트용 설계이며 VDA의 공식 스키마는 아니다. VDA SUP.10.BP3의 CCB(Change Control Board)는 승인 기구의 한 예이지 모든 1인 개발 프로젝트에 위원회를 강제하는 뜻이 아니다.

ISO/TC 176/SC 3 (2017), ISO 10007:2017, Quality management — Guidelines for configuration management, ISO. 공식 위원회 설명은 권한·책임 및 계획/식별/변경 통제/상태 회계/형상 감사를 포함한다. 채택 표시가 믿을 만한지 보려면 코드를 보는 것만 아니라 판정 상태의 출처와 권한을 감사해야 한다는 적용 근거다. https://committee.iso.org/sites/tc176/home/projects/published/iso-10007-2017.html ; https://www.iso.org/standard/10007 . ISO 소개 페이지에서 2023년 재확인과 개정 준비를 확인했다. 정확한 전체 유료 본문 검증은 not found.

ISO (2018), ISO 26262-8:2018, Road vehicles — Functional safety — Part 8: Supporting processes. 공식 범위에는 형상·변경·검증·문서·도구 신뢰·컴포넌트 적격성 관리가 있다. E/E 시스템의 기능안전이 목적이며 정상 성능 자체에 대한 규격은 아니다. 따라서 안전과 무관한 시뮬레이터가 이 규격을 준수한다고 주장할 수 없고, 변경/근거 통제의 구조만 차용할 수 있다. https://www.iso.org/standard/68390.html . 유료 전문과 세부 요구의 이 프로젝트 적합성: not found.

ISO/IEC/IEEE (2026), ISO/IEC/IEEE 12207:2026, Systems and software engineering — Software life cycle processes. ISO 공식 판본 이력에서 2017판의 철회 및 2026-04-29 새 판본 공개를 확인했다. 판정 당시 적용 정책의 판본을 고정해야 한다는 예로도 의미가 있다. 새 판본의 세부 조항 원문: not found. https://www.iso.org/standard/63712.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/09/02/90219.html

### 1.2 판정 키와 당시 정보 묶음 (제안)

관찰 단위는 다음과 같다.

$$
i=(project,\ change,\ candidate,\ gate,\ scope,\ episode).
$$

candidate는 코드 SHA 하나만 의미하지 않는다. 요구 버전, 코드/빌드, 시험 계획, 시뮬레이션 설정, 환경, 산출물의 불변 식별자를 묶은 후보 형상(manifest)이다. gate는 위 표의 승인 종류, scope는 적용 제품·브랜치·환경·고객·실험 범위, episode는 동일 후보의 재검토 사건 번호다. 예를 들어 하나의 변경에 대한 실험 채택과 정식 배포 승인은 다른 행이다. 프로젝트 기준선의 정의와 출시 내용·기준을 먼저 확보해야 한다는 적용 근거: ISO 10007 및 VDA SUP.8/SPL.2. https://committee.iso.org/sites/tc176/home/projects/published/iso-10007-2017.html ; https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text

$$
E_i(t)=\{e:\operatorname{subject}(e)\sim i,\ t_{\rm available}(e)\le t,\ t_{\rm event}(e)\le t\}.
$$

시간은 UTC timestamp로 정규화하되 원래 시간대·정밀도와 수집일을 별도 저장한다. $\sim$은 정확히 동일한 후보/범위에 속하거나 당시에 승인된 승계 관계를 뜻한다. 단순히 날짜가 앞서거나 버전 이름이 비슷하다는 뜻이 아니다. 판정자에게 가용했던 정보 집합은 사후에 웹에서 볼 수 있는 모든 기록과 다르다. 후일의 테스트 결과나 릴리스를 현재성 검사에 사용해도 역사적 승인 입력으로 역주입하지 않는다. 근거: Gerrit은 수정된 patch set에 대해 별도 조건으로 과거 승인을 승계하며, 제출 이후의 투표가 과거의 제출을 바꾸는 것으로 오인하지 않도록 제한한다. https://gerrit-review.googlesource.com/Documentation/config-labels.html

판정 축의 최소 구분:

| 축 | 값(제안) | 결정 기록이 누락됐을 때 |
|---|---|---|
| original_claim | 과거 문서에 기록된 원문 라벨 | 그대로 보존 |
| recovered_decision | A 승인 / N 해당 범위에서 비승인·취소·거절 / D 보류 / U 불명 | U |
| procedural_conformance | conform / nonconform / unknown | unknown |
| delivery | published / not_published / unknown | unknown |
| current_evidence | current / suspect / invalid / unknown | unknown |
| candidate_promotion | eligible / blocked / needs_review | needs_review |

N은 같은 gate의 승인에 대한 부정 판정이다. 취소는 해당 RC를 승인하지 않았다는 뜻이지 기능 아이디어를 영원히 거절했다는 뜻이 아니다. N의 세부 사유(cancelled/rejected/withdrawn)를 별도로 기록한다. 원래 승인 사건은 있었으나 시험/권한 절차를 위반했음이 드러나면 recovered_decision과 conformance가 다른 값을 가질 수 있다. 실제 승인과 정당한 승인을 구분한다. 특히 예외 권한을 통해 검사 우회가 가능하다는 Azure 문서가 이 분리의 실무 근거다. https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals?view=azure-devops

## 2. (b) 실무 방법: 시험, 배포, 독립성, 결측 및 선택적 재검증

### 2.1 위험별 필요한 증거를 먼저 정한다: FDA CSA

FDA, CDRH 및 CBER (2026-02-03), Computer Software Assurance for Production and Quality Management System Software, Guidance for Industry and FDA Staff, docket FDA-2022-D-0795. 2025-09-24 가이던스를 대체한 비구속 권고다. 의료기기 생산·품질경영시스템 소프트웨어에 관한 지침이지 모든 소프트웨어 제품에 대한 일반 허가 규칙이 아니다. 원문 페이지: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/computer-software-assurance-production-and-quality-management-system-software ; 공개 PDF: https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/guidance-computer-software-assurance-production-quality-system.pdf .

PDF §6 및 예시 표에서 확인한 실무 원리는 의도한 사용, 위험 평가, 수행한 검증의 종류, 발견한 문제와 그 처리, 사용 적합성 결론, 수행자·일자 및 필요한 승인 기록을 남기는 것이다. 종이와 스크린샷을 중복 생산하기보다 시스템 로그 등 디지털 근거의 적합한 보존을 활용할 수 있다. §4–6, 표 2–5는 부적합 관리, 학습관리, BI 및 SaaS PLM의 보증 사례를 제공한다. 이 표들은 지침상의 예시이지 실제 제조사의 개별 승인 날짜가 있는 평가 데이터셋은 아니다. https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/guidance-computer-software-assurance-production-quality-system.pdf

우리 프로젝트에 제안하는 증거 계약:

$$
K_i=P(gate_i,scope_i,risk_i,policyVersion_i),\qquad
K_i=K_i^{hard}\cup K_i^{optional}.
$$

$K_i$는 요구되는 증거 체크 항목들의 집합이다. hard는 필수, optional은 보강/조건부 항목이다. risk는 프로젝트가 정의한 위험 등급(범주형), policyVersion은 불변 정책 ID다. 세부 위험 등급 경계의 산업 공통 수치: not found. 위험이 낮다고 시험을 자동 생략할 수 있는 것은 아니다. 해당 범위에 필요한 보증을 정당화하고, 결과나 누락을 기록한다.

예를 들어 단순 UI 문구 변경과 물리 엔진의 단위 변환 오류 수정은 다른 계약을 설정할 수 있다. 후자의 경우 물리 단위/입출력/경계조건 및 기존 검증 데이터의 연결을 다시 확인하도록 권한다. 구체적인 필요 시험 수는 이번 조사에서 정하지 않는다. 해당 과제에 공통으로 적용 가능한 검증 비율의 근거: not found.

### 2.2 실무의 증거 체크리스트: 합격, 불합격, 예외, 모름

VDA SWE.6.BP1–3은 출시 범위에 맞는 검증 기준과 선택, 결과 기록을 구분한다. BP4는 추적 링크의 존재 자체와 정보 일관성을 동일시하지 않는다. https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text

제안: 고정한 체크 항목 집합의 각 항목을 다음 상태로 기록한다.

| 상태 | 뜻 | 판정에 사용 |
|---|---|---|
| P | 해당 후보/범위에서 합격한 증거 | 충족 |
| F | 확인된 위반/실패 | 막음 |
| U | 누락, 삭제, 조회 오류, 버전 불명, 당시 비가용 | 보류 |
| W | 권한 있는 예외 승인 + 이유·범위·종료 조건 | 명시적 별도 경로 |
| NA | 정책상 사전에 적용되지 않는 항목 | 분모 제외 |

시험에서 PASS를 주었다는 기록과 해당 PASS의 증거가 유효한지 검증하는 단계를 구분한다. 체크 항목의 단위는 예를 들어 시험 ID × 요구 revision × 실행 대상 SHA × 환경 × 시드이며, 산출물 검사나 권한 검사는 서로 다른 항목이다. 다양한 항목 수를 하나의 제품 품질 점수로 합산하지 않는다.

$$
N_K=|K_i^{hard}|,\qquad N_K=n_P+n_F+n_U+n_W,
$$

$$
C_{\rm determinate}=\frac{n_P+n_F+n_W}{N_K},\quad
C_{\rm pass}=\frac{n_P}{N_K},\quad
C_{\rm unknown}=\frac{n_U}{N_K}.
$$

$n$의 단위는 체크 항목 수, 비율 단위는 무차원 또는 백분율이다. 분모는 gate의 필수 항목 수(NA 제외)이며 0이면 NA로 보고한다. W는 정책상 승인된 예외이지 P가 아니다. 원래 실패와 예외 문서를 모두 보존한다.

$$
G_i=
\begin{cases}
blocked& n_F>0\text{ 또는 알려진 정책 위반}\\
eligible& n_U=0,\ n_F=0,\ \text{모든 W가 정책상 유효}\\
needs\_review&\text{그 외}
\end{cases}
$$

위 수식들은 우리 프로젝트가 정할 감사 지표 및 운영 게이트의 초안이다. 예외 승인과 실패의 처리 순서가 분명해야 하며, 허용된 W가 있는 경우 해당 항목의 원래 F는 별도 원장에 남긴다. 필수 항목 자체가 정의되지 않았으면 eligible로 처리하지 않는다. G는 신규 승격 자격일 뿐 과거 실제 D를 자동으로 고치지 않는다. 근거의 방향: FDA CSA의 충분한 기록·위험 정당화 및 Azure의 통제 가능한 승인 우회. https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/guidance-computer-software-assurance-production-quality-system.pdf ; https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals?view=azure-devops

### 2.3 Gerrit에서 보는 승인과 시험의 별도 레이블 및 승계

Gerrit Code Review 프로젝트, Review Labels 및 Submit Requirements, 공식 사용 설명서(열람 표시 v3.14.2 계열, 문서 최초 발행일 not found). https://gerrit-review.googlesource.com/Documentation/config-labels.html ; https://gerrit-review.googlesource.com/Documentation/config-submit-requirements.html

| 설정/개념 | 문서화된 예 | 감사상의 해석 |
|---|---|---|
| Code-Review | -2~+2, +2 권한자 승인과 +1 의견 구분 | 수치 크기가 보편적 확률이 아님 |
| Verified | CI 검증 등 별도 라벨로 설정 가능 | 테스트와 검토를 분리 |
| Submit requirement | 최대 승인, 최소점 veto 부재, non-uploader 조건, 다수 사용자 조건 | 당시 프로젝트의 실제 규칙을 읽어야 함 |
| Sticky votes / copyCondition | 다음 patch set으로 조건부 승계; 비승계 표는 outdated | 수정된 대상에서 재검토 여부를 명시 |
| Branch applicability / inheritance | 적용 브랜치, 부모 정책 및 예외 설정 | 프로젝트 전역 기본값만으로 판정 금지 |
| Post-submit votes | 제출 후 표 갱신 제한 등 | 사후 표를 과거 제출의 이유로 보지 않음 |

근거: 위 Gerrit 공식 문서 두 URL. 현재 도구 버전의 기본 예가 과거 프로젝트의 정책이라는 뜻은 아니다. 실제 설정의 과거 commit과 해당 사용자 그룹의 당시 권한이 없으면 unknown.

두 버전 $v_0,v_1$ 간 리뷰 증거 $r$의 승계는 다음 제안 규칙으로 관리한다.

$$
carry(r,v_1)=identity(r,v_0)\land permitted(\Delta(v_0,v_1),policy_0)\land noRevocation(r).
$$

$\Delta$는 버전 간 변경(파일/의미/부모/문서), $permitted$는 해당 시점에 유효한 copy 조건, 각 항은 참/거짓/불명이다. false 또는 unknown은 자동 승계하지 않는다. 예를 들어 코드 변경 없는 패치에 시험 표를 승계하도록 허용하더라도, 판정 근거의 정체성 및 정책도 동일해야 한다. 문서만 바뀌어도 요구의 의미가 바뀌면 검증 의존성이 생길 수 있다. 숫자 +2를 신뢰도 100%로 변환하는 공식: not found.

### 2.4 Jama Connect: suspect link는 유효성의 재심사 지시이지 삭제가 아니다

Jama Software (2024-10-04 공개, 2024-09-18 수정 표시), Jama Connect User Guide, Clear suspect links. 변경 감지 대상으로 설정된 상류 필드가 수정되면 하류 관계를 의심 상태로 표시한다. 영향이 없다고 판단하거나 필요한 수정을 한 후 해제할 수 있다. 관리자 설정에 따라 감지 대상 필드가 달라진다. https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html

Jama Software, Configure review settings(2024 문서), Creating and Working with Checklists(게시일 not found), 공식 지원센터/사용자 가이드. 서명 옵션 및 검토 권한, 판정 체크리스트, 리뷰 revision별 baseline을 제공한다. https://help.jamasoftware.com/en/reviews-in-jama-connect/moderator-tasks/create-a-review/configure-review-settings---settings-page.html ; https://support.jamasoftware.com/hc/en-us/articles/28622977753485-Creating-and-Working-with-Checklists

우리 프로젝트 권고: 표시하는 칸의 색은 과거 채택 자체가 아니라 재검토 대상을 표시할 수 있게 한다. 현재성 판정의 예시:

- unchanged: 대상 근거와 관련 정책 변경이 없음.
- suspect: 관련 변경 또는 영향 경로가 있으나 검증되지 않음.
- confirmed-unaffected: 지정된 검토자가 변경이 영향을 주지 않는 이유를 새 원장에 기록.
- revalidated: 새 후보에서 다시 실행하고 필요한 판정 완료.
- invalid: 확인된 불일치·실패.
- unknown: 의존성·증거·정책 부재로 영향 판정 불가.

구체적인 색 및 분류는 제안이다. 도구의 Clear All 기능은 존재하더라도 일괄 해제에 대한 충분한 근거를 자동으로 보증하지 않는다. 우리 시스템에서는 근거 없는 일괄 해제는 감사 불일치로 표시할 것을 권한다.

### 2.5 선택 재검증: 안전한 fallback과 전체 대조

Microsoft, Azure Pipelines, Use Test Impact Analysis (TIA), 공식 문서(발행일 not found). 문서가 다루는 제품 환경에서는 영향받은 시험뿐 아니라 이전 실패 시험, 새 시험을 포함하고, 모르는 파일 유형 등 지원하지 않는 경우 전수 시험으로 되돌리는 방법과 주기적 전수 시험을 제공한다. 지원 범위의 예는 단일 머신의 managed .NET Framework 시험이며, 문서의 미지원 항목에는 다중 머신, 데이터 주도 시험, .NET Core 등이 있다. 따라서 TypeScript/Python/FMI 기반 시뮬레이터에 해당 구현을 그대로 적용할 수 있다고 주장하지 않는다. https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops

VDA SWE.6.BP2의 회귀검증 선택과 출시 범위별 충분성, Jama의 의심 관계, Microsoft TIA의 fallback을 합쳐 다음 정책을 제안한다. 출처: https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text ; https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html ; https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops

그래프 $G=(V,E)$의 간선 방향은 원인 변경에서 영향받는 검증 대상으로 정의한다. $C$는 변경 노드 집합, $Q$는 현 후보 범위의 전체 필수 검증 집합, $Dep(C)$는 도달 가능한 영향 폐쇄, $Q_f$는 이전 실패 미해결 시험, $Q_n$은 새 시험, $Q_m$은 정책상 언제나 실행할 시험이다.

$$
S=(Q\cap Dep(C))\cup Q_f\cup Q_n\cup Q_m,\qquad S\subseteq Q.
$$

의존 그래프의 정보가 충분하지 않거나 지원 외 변경이 있으면 $S=Q$로 되돌린다. 단지 파일명이 바뀌지 않았다는 이유로 영향 없음 판정을 내리지 않는다. 특히 설정·시험 오라클·공통 라이브러리·모델 연결기의 변경은 별도 그래프 노드로 관리한다.

전수 실행 대조를 한 동일 후보 $i$에서:

$$
saving_i=1-\frac{cost(S_i)}{cost(Q_i)},\qquad
miss_i=\left|F^{full}_i\setminus S_i\right| .
$$

$cost$는 같은 장비·조건에서의 CPU초 또는 벽시계 초(측정 방식 고정), $F^{full}_i$는 전수 시험에서 재현된 실패 시험 집합, $miss_i$는 선택하지 않아 놓친 실패 시험 수. 전수 시험도 불완전할 수 있으므로 여기서 말하는 miss는 전수 시험 대비 누락이지 모든 실제 결함 누락률은 아니다.

$$
R_{\rm missed}=\frac{\sum_i miss_i}{\sum_i|F^{full}_i|},\qquad
R_{\rm changed}=\frac{\#\{i:miss_i>0\}}{\#\{\text{선택·전수 쌍이 있는 후보}\}} .
$$

분모는 각각 실패 시험 발생 건수 및 후보 수이며, 0이면 NA다. 전수 시험과 선택 시험의 실행 결과 자체가 불안정하면 안정성 분석을 별도 수행한다. 운영에서는 절감 시간을 먼저 최적화하지 않고 누락·위험 조건을 먼저 확인한다. 이 지표와 fallback의 구체적 수치는 설계 제안이고, 우리 기술 스택에서 검증된 절감률/누락률: not found.

### 2.6 출시·운영 환경: Azure Pipelines와 Apache의 게이트

Microsoft, Define approvals and checks, Azure DevOps 공식 문서(발행일 not found). 환경/자원 관리자에 의한 승인, 자신의 실행 승인 허용·금지 설정, timeout, 승인 검사를 우회한 사람의 기록 등을 제공한다. https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals?view=azure-devops

감사에서 다음을 확인하도록 제안한다. 파이프라인 job의 상태, 해당 자원의 승인, 실행 전 검사 결과, 실행 대상, 실제 배포 기록, 우회 이벤트. 빌드 YAML만으로 운영 환경의 승인 정책을 복원할 수 있다고 가정하지 않는다. timeout으로 skipped된 단계를 배포 성공으로 세지 않는다. 우회가 정당했다면 별도 exception 승인, 아니면 절차 비준수로 기록한다.

Apache Software Foundation (ASF), Release Policy 및 Apache Voting Process, ASF 공식 재단 정책(최초 게시 연도 not found). 출시 후보 승인을 위해 PMC(Project Management Committee) 구성원의 명시적 표 중 찬성 최소 3표, 찬성 수가 반대 수보다 커야 한다. 출시 투표에서는 단일 반대가 자동 veto가 아니며, 심각한 문제 때문에 담당자가 투표를 취소할 수 있다. 정상 검토 기간은 최소 72시간 권고, 예외적 단축 경로가 있다. 구속력 있는 찬성 표에 대해서는 자신이 통제하는 하드웨어에서 서명 확인·소스 빌드·시험을 요구한다. https://www.apache.org/legal/release-policy.html ; https://www.apache.org/foundation/voting.html

실무 규칙을 수식으로 나타내면:

$$
n_+=|\{u:\text{유효한 binding +1 표}\}|,\quad
n_-=|\{u:\text{유효한 binding -1 표}\}|,
$$
$$
Q_{\rm ASF}=\mathbf 1[n_+\ge3\ \land\ n_+>n_-].
$$

$n_+,n_-$의 단위는 고유 권한자의 표 개수다. 중복 인용된 표나 재투표를 중복 집계하지 않는다. $Q$는 재단 규칙의 수적 quorum 부분만 표현한다. 공개 절차 준수, 후보 동일성, 충분한 확인, 실제 결과 통지 및 미해결 취소 여부를 별도 검증한다. 이 수식을 우리 프로젝트의 필수 검토자 수로 이식하자는 뜻은 아니다.

### 2.7 독립성: 계정의 수가 아니라 책임, 권한 및 검토 경로

VDA SUP.1.BP1은 QA의 이해충돌 회피 및 자기 점검 방지에 관한 근거를 제시하고, VDA QMC의 등록 평가 요건은 lead assessor와 co-assessor 및 적격성을 명시한다. https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text ; https://vda-qmc.de/en/automotive-spice/automotive-spice-assessment-registration/ . 해당 등록 인증서는 프로세스 역량 평가의 인증 자료이지 소프트웨어 제품의 무결점 인증이 아니다.

세 가지 독립성을 우리 프로젝트에서 별도 필드로 제안한다.

| 독립성 축 | 확인할 증거 | 1인 + AI 환경의 주의 |
|---|---|---|
| identity | 승인자/작성자/수정자 식별자와 권한 | 봇 ID만 다르다고 독립이라 하지 않음 |
| responsibility | 승인 역할, 정책, 자기 승인 금지 및 예외 | 승인권한이 없는 에이전트의 찬성은 의견 |
| evidence generation | 별도 검토/실행 환경, 시험 오라클, 근거 출처 | 같은 결과의 재요약이나 같은 도구 로그의 복사본은 별도의 물리 검증 아님 |

예시:

$$
I_i=\left|\{u:\ authorized(u,i)\land distinct(u,authors_i)\land validReview(u,i)\}\right|.
$$

$I_i$는 독립성의 최소 계정/역할 조건을 충족하는 고유 검토자 수이고, 근거 생성 경로 및 조직적 이해충돌은 추가 필드다. 모든 항목이 검증되지 않은 인원을 수에 포함하지 않는다. 고유 계정 수가 관리·기술 독립성 전체를 보증하는 것은 아니다. 참고: Gerrit non-uploader 조건과 VDA SUP.1. https://gerrit-review.googlesource.com/Documentation/config-submit-requirements.html ; https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text

역할 분담 예시(제안): 실행 에이전트는 증거 생성, 독립 검토자는 판단 계약 대비 검토, 최종 권한자는 승격/예외 승인. 한 사람이 모든 일을 할 때는 독립 QA 충족이라고 기록하지 않고 제약을 노출한다. 모델 가족, 프롬프트 또는 기초 데이터의 공유로 인한 판단 상관을 어떻게 수치 보정할지, 서로 다른 LLM 수로 인간 독립 심사를 대체할 수 있는 비율: not found.

### 2.8 결측 기록: 실패가 아니라 관측 상태를 기록한다

다음 결측 사유 코드를 제안한다.

| 코드 | 뜻 | 가능한 대응 |
|---|---|---|
| absent | 원천에 기록 존재를 확인하지 못함 | 원 작성자/기록 조회 |
| unavailable-at-decision | 당시에는 발생/공개되지 않음 | 역사적 재구성에서 제외 |
| inaccessible | 권한 부족·서버 오류 | 권한 있는 수집/재시도 |
| expired | 임시 저장/로그 보존 종료 | 보관본 탐색 또는 재실행 |
| wrong-subject | 다른 후보·버전·범위의 근거 | 정확한 연결 회복 |
| ambiguous | 판정 언어/권한/시각 불명 | 독립 감사 |
| conflict | 상충하는 기록 | 판단권자 해결 전 자동 승격 금지 |

ISO 10007의 상태 회계·형상 감사와 FDA CSA의 디지털 근거 보존, VDA SUP.8.BP8의 복구 가능성에서 취한 응용이다. https://committee.iso.org/sites/tc176/home/projects/published/iso-10007-2017.html ; https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/guidance-computer-software-assurance-production-quality-system.pdf ; https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text

판정의 권한·의도·범위 등 필수 정보가 없으면 historical decision은 U. 그러나 직접 승인 문서가 남아 있고 시험 로그만 만료되었다면 승인 사건은 복원될 수 있으며 시험 증거 감사 축은 U로 둔다. 나중에 다시 실행한 시험은 현재 유효성의 새 증거이며 당시 시험의 대체 원본이 아니다.

## 3. (c) 실제로 사용하는 수치와 이전 조건

### 3.1 표준·벤더·현장 수치의 종류

| 출처와 판본 | 공개 수치 | 단위/분모 | 적용 조건 및 이전 한계 | 원문 URL |
|---|---|---|---|---|
| VDA WG13, Automotive SPICE 4.0 (2023), Table 17 | N 0–15%, P >15–50%, L >50–85%, F >85–100% | 프로세스 속성 달성 정도의 평가 척도 | 합격 테스트 수/전체 테스트 수나 adopted 확률이 아님 | https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text |
| VDA QMC, Assessment Registration | lead assessor ≥1, co-assessor ≥1 | 자격을 갖춘 심사 인원 | 등록 인증서 평가 요건; 우리 변경마다 2인 승인 의무라는 뜻이 아님 | https://vda-qmc.de/en/automotive-spice/automotive-spice-assessment-registration/ |
| ASF, Release Policy | binding +1 ≥3; +1 > -1; 통상 ≥72 h | 고유 PMC 표, 시간 | Apache 공식 출시 후보; 타 프로젝트에 그대로 강제하지 않음 | https://www.apache.org/legal/release-policy.html |
| Gerrit, Review Labels | Code-Review -2,-1,0,+1,+2 | 순서가 있는 설정 점수 | 권한별 점수 의미; 프로젝트 설정 가능, 채택 확률 아님 | https://gerrit-review.googlesource.com/Documentation/config-labels.html |
| Minitab, Attribute Agreement Analysis data considerations | ≥50 표본, 보통 3–5 판정자, 각 표본 ≥2회 | 표본, 판정자, 판정 반복 | 표본 대표성과 판정자 대표성, 균형·무작위 순서가 필요. 실제 FAR 상한의 표본 수는 별도 | https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/create-attribute-agreement-analysis-worksheet/before-you-start/data-considerations/ |
| Minitab, MSA 모듈 기본 예 | 50×3×2=300 | 판정 실행 횟수, 고유 결정 수는 50 | 300개 독립 결정으로 세지 않음 | https://support.minitab.com/en-us/minitab/help-and-how-to/modules/measurement-system-analysis/attribute-and-inspection-study/perform-attribute-agreement-study/create-attribute-agreement-analysis-worksheet/ |
| Minitab이 설명하는 AIAG MSA의 κ 지침 | ≥0.75 양호, 0.90 선호 | chance-adjusted 일치 계수, 무차원 | 벤더가 인용한 AIAG 지침; AIAG 유료 원문 및 소프트웨어 채택 감사용 임계값은 not found | https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/attribute-agreement-analysis/interpret-the-results/key-results/ |
| Minitab 교육용 검사 예시 | 자기 일치 43–50/50=86–100%, 기준 일치 41–47/50=82–94%, 판정자 전체 일치 37/50=74%, 전체 Fleiss κ≈0.882 | 검사 표본 50, 여러 판정자·반복; 서로 다른 통계 분모 | 공급자의 교육용 표, SW 채택 감사의 현장 실측값이 아님 | https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/attribute-agreement-analysis/interpret-the-results/key-results/ |
| Polaris 1.9.0 RC1, 실제 투표 결과 | binding +1 7표, non-binding +1 10표, 결과 보고에 반대 없음 | 해당 RC 결과 문서의 표 수 | 같은 후보에 대한 보고값, 전체 시험 수나 인간 감사 κ가 아님 | https://lists.apache.org/thread/4pdw79ckcqf3ttyvzhotot28w1yjohb4 |
| Polaris 1.9.0 RC1, 검증 참여자 1명의 보고 | 서명 468개 합격, macOS 15.4 arm64/OpenJDK 21.0.10 | 검사한 서명 수(참여자 보고), 환경 | 비구속 표의 자기보고, 모든 기능 검증 수 또는 독립 재현 결과 아님 | https://www.mail-archive.com/dev%40polaris.apache.org/msg06480.html |

Minitab 공식 문서의 교육용 예시에서는 동일한 50개 표본에 대한 전체 판정자 일치와 κ 값이 서로 다른 의미를 가진다. κ≈0.882라는 값만 보고 실제 제품의 88.2%가 올바르게 채택되었다고 말해서는 안 된다. 여러 판정자가 같은 오류를 내면 일치도는 높을 수 있다. 해당 문서는 기준과의 일치를 별도로 판단한다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/attribute-agreement-analysis/interpret-the-results/key-results/

### 3.2 품질 표준의 숫자를 잘못 이전하는 경우

| 오용 | 대신 측정할 것 |
|---|---|
| Automotive SPICE의 F >85% → 채택 자동 승인 | 해당 gate의 필수 요건별 증거 충족 여부 |
| 3명의 LLM 찬성 → ASF 요건 충족 | 실제 승인 정책의 권한자·별도 검증·명시적 승인 |
| CI 성공률이 높음 → 오채택률이 낮음 | 해당 후보별 판정 정확도/FAR |
| 300회 판정 → 300개 독립 사례 | 고유 결정 수 50 및 판정자/반복의 군집 |
| 72시간 경과 → 채택됨 | 실제 종료/결과/취소 사건 |
| 파일 변경이 없는 근거 → 반드시 유효 | 입력, 환경, 요구, 판정 기준 및 영향 검토 |

근거는 각 수치를 정의한 위 원문이다. 이 표의 잘못된 추론 및 대안은 우리 프로젝트의 연구자 판단이다.

### 3.3 실무에서 아직 공개되지 않은 값

자동차 OEM, 반도체 장비/생산 시스템, 의료기기, ALM 벤더의 역사적 채택 재구성에 대한 공통 오류율, 동일한 프로젝트에서 독립 감사자가 매긴 라벨 및 날짜가 있는 완전한 검증셋, 실무 평균 감사 소요시간(초/판정), 동일 변경의 선택 재검증 누락률 및 벤더 간 비교 수치: not found. 공개 표준은 기록·통제·평가 기준을 제공하더라도 이 과제의 분류 성능을 자동 제공하지 않는다.

SEMI·VDI·ASTM·SAE에 관한 검색 범위에서 본 과제의 FAR 또는 독립 판정 일치도와 직접 대응되는 공개 조항·실측 데이터: not found. 특히 유료 표준 조항에 대해 확인되지 않은 번호/수치를 추정해 채우지 않는다. 대신 공개된 VDA 평가 모델, ISO 공식 개요, FDA 및 공급자 문서와 실제 프로젝트 운영 기록에 증거를 한정했다.

## 4. (d) 공개 판정 자료 — Apache Polaris 출시 후보를 실무 gold로 사용

### 4.1 왜 PEP와 다른 사례를 선택했는가

기존 D102는 공식 설계 제안(PEP)의 승인/거절을 다뤘다. 이번에는 하나의 제품 버전에서 후보가 취소되고 동일한 버전 명칭의 수정 후보가 승인되는, 형상 단위의 결정 복원을 살펴본다. Apache Polaris의 공식 Release Verification Guide는 자동 확인 항목(서명, 체크섬, 빌드 등)과 사람이 확인할 항목(라이선스·공지 파일 내용, 배포 링크, 대상 태그의 변경 적합성 등)을 분리한다. 가이드의 도구는 Git SHA, RC 버전, Maven staging ID를 입력으로 사용하고, 재현 빌드 비교는 옵션으로 제공한다. https://polaris.apache.org/community/release-guides/release-verification-guide/

이 사례는 우리 시스템에서 '같은 번호의 결과 파일'을 다른 후보에 연결하거나, 시험 성공으로 실제 출시 승인까지 단정하는 오류를 검출하기에 적합하다. 프로젝트가 공식적으로 판정한 후보 단위 표본이지, 모든 근거를 독립 평가자가 재확인한 연구용 gold 데이터셋은 아니다.

### 4.2 날짜가 기록된 실제 adjudication 표본

대상: Apache Polaris 1.8.0 RC0–RC2와 1.9.0 RC0–RC1. 다섯 건을 각각 관측 단위로 정의한다. A는 해당 후보의 출시 승인, N은 해당 후보의 출시 투표 취소(비승인). 이후 후보가 승인됐더라도 그 이전 후보는 N이다. 메일 게시자 Jean-Baptiste Onofré의 결과/취소 기록을 reference로 사용한다. 다른 승인 종류, 실제 제품 사용, 안전 인증에는 해당하지 않는다.

| ID·분할 | 후보/판정 공지일(원 아카이브 표시 날짜) | reference | 판정 근거 및 검증 가능한 관련 산출물 |
|---|---|---|---|
| P1800 / 개발 | 1.8.0 RC0 / 2026-09-17 | N: 취소 | NOTICE 누락 우려 제기와 새 RC 계획. https://www.mail-archive.com/dev%40polaris.apache.org/msg05857.html ; 후보 코드 https://github.com/apache/polaris/tree/645a77a4992cd29e4ae8b4f786ceaf851f2e0851 |
| P1801 / 개발 | 1.8.0 RC1 / 2026-09-22 (PDT) | N: 취소 | 자동 검사·smoke test 성공 보고에도 파일 헤더 문제가 발견됨. 취소 https://www.mail-archive.com/dev%40polaris.apache.org/msg05920.html ; 개별 검증 https://www.mail-archive.com/dev%40polaris.apache.org/msg05919.html ; 후보 https://github.com/apache/polaris/tree/69561122b8a1115b6ab1a2988eba7486fcfa2ab3 ; 관련 PR https://github.com/apache/polaris/pull/4823 |
| P1802 / 개발 | 1.8.0 RC2 / 2026-09-27 (PDT) | A: 승인 | 결과에 binding +1 4명, non-binding +1 3명. https://www.mail-archive.com/dev%40polaris.apache.org/msg05974.html ; 개별 검증 및 후보 SHA가 포함된 기록 https://www.mail-archive.com/search?f=1&l=dev%40polaris.apache.org&o=newest&q=date%3A20260924 ; 후보 https://github.com/apache/polaris/tree/821d2a2357ba338a32a5e20b9ca3a247ad15ed68 |
| P1900 / 보류 | 1.9.0 RC0 / 2026-11-10 | N: 취소 | Spark plugin 라이선스 문제. https://lists.apache.org/thread/y5qs9omxb6cv368nsxvvnpvd7t9nyo74 ; 제안/부분 확인의 메일 색인 https://www.mail-archive.com/search?f=1&l=dev%40polaris.apache.org&o=newest&q=from%3A%22Jean%5C-Baptiste+Onofr%C3%A9%22 ; 태그 apache-polaris-1.9.0-rc0, 실제 commit SHA: not found |
| P1901 / 보류 | 1.9.0 RC1 / 2026-11-14 (ASF 아카이브 표시) | A: 승인 | binding +1 7명, non-binding +1 10명. https://lists.apache.org/thread/4pdw79ckcqf3ttyvzhotot28w1yjohb4 ; 개별 투표 및 확인 https://www.mail-archive.com/dev%40polaris.apache.org/msg06510.html ; 후보 https://github.com/apache/polaris/tree/7296230015584676befec22d3128c6cbb1339ba6 |

날짜는 관측한 공식/미러 아카이브의 날짜이다. 특히 P1801의 표시 시각은 9월 22일 20:58 PDT이고 P1802의 표시 시각은 9월 27일 20:46 PDT이므로 UTC로 변환하면 각각 9월 23일, 9월 28일이다. P1901은 미러에서 11월 13일로 표시되고 ASF 아카이브에서는 11월 14일로 표시된다. 정밀한 시간대를 검증하지 않은 P1900/1의 초 단위 사건시각은 not found. 출처: 위 날짜별 기록 및 https://www.mail-archive.com/search?f=1&l=dev%40polaris.apache.org&o=newest&q=from%3A%22Jean%5C-Baptiste+Onofr%C3%A9%22 .

후보마다 별도 식별자가 있는데도 릴리스 번호만 보면 두 버전 모두 최종 출시되었다. 공식 다운로드 인덱스의 최신 검색 결과에는 1.8.0 출시일 2026-09-28, 1.9.0 출시일 2026-11-14가 나온다. 직접 열람 사본은 오래된 1.7.0까지의 목록이었기 때문에, 이 두 날짜는 최신 검색 색인에 근거하며 독립적인 실물 출시 시각 및 digest 검증은 하지 않았다. https://polaris.apache.org/downloads/ . 날짜가 같은 경우 투표와 실제 게시의 세부 순서를 달력 일자로 추측하지 않는다.

산출물 주소는 당시 투표에 포함된 식별자/링크다. 실제 RC 파일 및 SHA-512/GPG 서명의 재다운로드·재검증 결과: not found. 메일의 staging URL은 후보를 다시 올리면 변경/삭제될 수 있으므로 그 URL만 현재의 내용과 결합하여 과거 판정을 증명하지 않는다. https://polaris.apache.org/community/release-guides/release-verification-guide/ ; https://cwiki.apache.org/confluence/spaces/DAFFODIL/pages/340037483/Release%2BWorkflow

### 4.3 실무 반례 세 가지

**반례 1: 시험 통과는 충분조건이 아니다.** 1.8.0 RC1에서는 자동 검증, 라이선스 보고서 생성 및 smoke 시험의 성공이 보고됐음에도 파일 헤더에 대한 라이선스 문제가 제기되어 출시 투표가 취소됐다. 따라서 test_ok는 좁은 검사 결과이고 release_approval의 대체물이 아니다. https://www.mail-archive.com/dev%40polaris.apache.org/msg05919.html ; https://www.mail-archive.com/dev%40polaris.apache.org/msg05920.html

**반례 2: 검사 성공의 정의가 서로 다를 수 있다.** 1.9.0 RC1의 참여자는 byte-for-byte 비교를 끈 상태로 자동 검증 및 여러 수동 검사를 수행했다고 보고했다. 다른 참여자는 재현성 비교를 수행해 JDK 패치 빌드 차이에 따른 Javadoc 차이 등을 분석했다. 두 보고는 같은 +1일 수 있지만 검사 항목과 환경은 다르다. 동일한 판정 라벨을 두 사람의 완전히 같은 시험 수행으로 해석할 수 없다. https://www.mail-archive.com/dev%40polaris.apache.org/msg06511.html ; https://www.mail-archive.com/dev%40polaris.apache.org/msg06520.html

**반례 3: 게시 사실도 정당한 승인을 보증하지 않는다.** Apache Seata (Incubating) 2.7.0 Round2 취소 메일에는 2026-09-05 Docker Hub의 해당 버전 태그가 공동체 투표 전에 게시된 문제와 기타 라이선스 문제를 시정하겠다는 담당자 설명이 있다. 이는 당시 메일의 주장으로, Docker Hub 원 로그를 독립적으로 대조하지 않았다. 공개 게시를 승인과 동치로 놓으면 실패할 수 있다는 운영상 구체 사례다. https://www.mail-archive.com/general%40incubator.apache.org/msg87219.html

### 4.4 자료 접근성과 이용 조건

| 자료 | 공개 접근/권리 | 적합성 및 한계 |
|---|---|---|
| ASF mailing list archive | 개발 공개 메일 조회; 공개 기록의 보관 목적과 예외 수정 정책 https://www.apache.org/foundation/mailinglists ; https://privacy.apache.org/policies/privacy-policy-public.html ; https://svn-master.apache.org/repos/infra/websites/production/www/content/foundation/public-archives.html | 날짜·투표·결과 및 일부 검증을 조회할 수 있음. 전체 메시지·시점별 권한 명부·비공개 자료 완전성은 불명. 아카이브 공개와 모든 메시지에 대한 별도 데이터셋 재배포 허락은 같지 않음 |
| Polaris 소스 및 출시 파일 | ASF 배포물은 특별한 표시가 없으면 Apache-2.0, 개별 LICENSE/NOTICE 및 제3자 권리를 확인 https://www.apache.org/licenses/LICENSE-2.0.html ; https://www.apache.org/foundation/license-faq ; https://polaris.apache.org/downloads/ | 코드와 공개 릴리스·서명 주소, RC 임시 파일은 영구 보존 보장 없음 |
| Minitab Attribute Gage Data | 벤더 사이트의 MWX 예제 다운로드 https://support.minitab.com/en-us/datasets/measurement-systems-analysis-data-sets/attribute-gage-data/ | AIAG MSA 4판에서 가져온 예시로 안내. 50부품×3판정자×3회 및 reference가 있으나 소프트웨어 판정/결정 날짜/증거 파일은 없음. 범용 공개 데이터 재배포 라이선스: not found |
| FDA CSA 예시 표 | 공개 규제 가이던스 https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/guidance-computer-software-assurance-production-quality-system.pdf | 적절한 기록을 설계할 수 있음. 독립 판정자별 원본 실제 업무 데이터는 아님 |
| VDA PAM 및 평가 등록 | 공개 PAM 및 등록/QR 검증 안내 https://vda-qmc.de/en/automotive-spice/automotive-spice-veroeffentlichungen/ ; https://vda-qmc.de/en/automotive-spice/automotive-spice-assessment-registration/ | 평가 범위·역량 프로필 검증 절차 참고. 개별 회사별 개발 판정의 전체 근거·심사자별 판정 데이터: not found |

보고서에는 메일 주소 등 불필요한 개인정보를 복제하지 않고 출처·작성자·판정 사실·후보 ID만 기록했다. 공개 읽기 접근성이 있다고 대량 수집/재배포 권리까지 추정하지 않는다.

**정확히 D102 요구를 모두 만족하는 공개 검증 데이터셋(날짜 있는 채택 판정, 당시 시험 원 로그, 릴리스 digest, 독립 감사자별 라벨 및 권한·정책 이력 완비): not found.** 위 Polaris 묶음은 명시적으로 adjudicated된 작은 실무 사례이며 전체 조건을 충족한 gold는 아니다.

## 5. (e) 재현 비교 — 오채택률과 일치도

### 5.1 과제와 기준 방법

개발용: 1.8.0 계열 세 후보. 보류용: 1.9.0 계열 두 후보. 동일 출시 후보들의 기록이 서로 연결되어 있으므로 버전 계열을 통째로 분리한다. 이 분할은 조사 후 설계한 교육용 retrospective hold-out이며, 사전 등록된 맹검 시험이나 무작위 표본이 아니다. 1.9.0의 공식 결과를 수집 중에 이미 읽었으므로 held-out이라는 명칭은 코드 fixture의 분할을 의미할 뿐 독립적 검증 성능을 주장하지 않는다.

비교 규칙(우리 프로젝트용 제안):

| 방법 | 입력·판정 | 구분 |
|---|---|---|
| B0 | 출시 후보가 등록·태그되었다면 A | 상태/산출물 존재 기준 |
| B1 | 같은 제품 버전 번호의 GA 출시가 최종 확인되면 그 버전의 모든 RC에 A | 일부러 구성한 시간 누출·형상 혼동 대조. 역사적 판정용으로 부적절 |
| B2 | 해당 RC의 확인된 일부 검사 성공 보고가 하나라도 있으면 A, 그렇지 않으면 U | 시험 성공 기준; missing을 N으로 오인하지 않음 |
| P1 | 해당 RC의 명시적 취소를 N, 승인 결과와 수적 조건을 함께 확인하면 A, 그 외 U | 직접 결정 기록 감사 |
| Bstrong | 사람이 정확한 후보의 공식 승인·취소 기록을 읽고 동일 규칙 적용 | 강한 실무 기준. P1은 이를 자동화/추적 가능하게 할 후보이지 이 기준보다 정확하다고 입증되지 않음 |

P1에서 공식 결과는 reference와 같은 사건이므로 성능 비교는 예측 과제가 아니다. 이는 원천의 표시·시험만 보고 판정할 때 발생하는 구조적 오류를 재현하는 직접 복원 smoke test다. 독립적인 간접 추론 성능은 결정 원문을 가리고 별도 실험해야 한다.

B2는 전체 웹 검색의 모든 성공 표를 추출한 것이 아니라 표 4.2 및 다음 명시 자료에서 직접 확인한 긍정 검사 보고만 사용한 제한적 입력이다. P1800과 P1900에 대해 전체 시험에서 부분 성공이 없었다고 결론 내리지 않는다. P1801은 자동검사·smoke 성공과 헤더 결함이 공존한다. P1802는 서명/체크섬/RAT 확인이 보고됐다. P1901은 다수 검사 성공이 보고됐다. 출처: https://www.mail-archive.com/dev%40polaris.apache.org/msg05919.html ; https://www.mail-archive.com/search?f=1&l=dev%40polaris.apache.org&o=newest&q=date%3A20260924 ; https://www.mail-archive.com/dev%40polaris.apache.org/msg06510.html . P1900의 단순히 배포물을 빠르게 확인했다는 서술은 구체적 성공 항목을 확인할 수 없어 U로 했다. https://www.mail-archive.com/search?f=1&l=dev%40polaris.apache.org&o=newest&q=from%3A%22Jean%5C-Baptiste+Onofr%C3%A9%22

| 사례 | gold | B0 | B1(사후) | B2 | P1 |
|---|---|---|---|---|---|
| P1800 | N | A | A | U | N |
| P1801 | N | A | A | A | N |
| P1802 | A | A | A | A | A |
| P1900 | N | A | A | U | N |
| P1901 | A | A | A | A | A |

출처는 §4.2의 각 행에 기록한 실제 메일 및 제품 릴리스 인덱스 https://polaris.apache.org/downloads/ . B0/B1/B2/P1 라벨 자체는 위 명시적 연구자 규칙의 계산 결과다. B1은 검색 색인이 맞다는 전제의 사후 대조일 뿐 당시 사용 가능한 기준으로 비교하지 않는다.

### 5.2 수식과 분모

$y_i\in\{A,N\}$은 판정 시점의 reference(이 fixture에서 두 종류만), $\hat y_i\in\{A,N,U\}$는 방법의 복원 결과다. D(보류)는 실제 본표본에 없어 별도 분류한다. 다음 정의는 이번 감사 계약의 정의로 명시한다.

$$
TP=\#(y=A,\hat y=A),\quad FP=\#(y=N,\hat y=A),\quad TN=\#(y=N,\hat y=N).
$$
$$
FN_N=\#(y=A,\hat y=N),\quad U_A=\#(y=A,\hat y=U),\quad U_N=\#(y=N,\hat y=U).
$$

$$
FAR=\frac{FP}{TP+FP},\quad
FPR=\frac{FP}{FP+TN+U_N},\quad
Recall_A=\frac{TP}{TP+FN_N+U_A},\quad
Coverage=\frac{n-U_A-U_N}{n}.
$$

FAR는 **승인이라고 출력한 것 중 잘못 승인한 비율**, FPR는 실제 비승인 전체 중 잘못 승인한 비율이다. Recall은 실제 승인 중 올바르게 승인한 비율, Coverage는 결론을 낸 전체 사례의 비율이다. 모든 분자는 결정 사건 수, 비율은 무차원이며 분모가 0이면 NA로 표기한다. U를 정답 N으로 세지 않는다. 실제 감사에서 reference 자체가 U인 건수는 별도로 공개하며 알려진 gold만으로 FAR을 계산했을 때의 선택 편향을 점검한다.

예를 들어 출력 A 중 gold 미확정이 $m$개이고 알려진 TP, FP가 있는 경우 아래 구간은 미확정이 전부 올바르거나 전부 잘못되었다고 놓은 경계다(통계적 신뢰구간이 아님).

$$
FAR_{\min}=\frac{FP}{TP+FP+m},\qquad
FAR_{\max}=\frac{FP+m}{TP+FP+m}.
$$

FDA CSA와 Minitab 문서는 각각 충분한 객관적 기록 및 기준에 대한 판정자 평가를 다룬다. 위 FAR/FPR/coverage 및 결측 경계는 해당 문서의 공식 수식이 아니라 우리 과제의 집계 정의다. https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/guidance-computer-software-assurance-production-quality-system.pdf ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/attribute-agreement-analysis/interpret-the-results/key-results/

### 5.3 실제 기록에서 계산한 결과

| 분할 | 방법 | TP | FP | TN | U | FAR | FPR | Recall | Coverage |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 개발 n=3 | B0 | 1 | 2 | 0 | 0 | 2/3=66.7% | 2/2 | 1/1 | 3/3 |
| 개발 n=3 | B2 | 1 | 1 | 0 | 1 | 1/2=50% | 1/2 | 1/1 | 2/3 |
| 개발 n=3 | P1 | 1 | 0 | 2 | 0 | 0/1 | 0/2 | 1/1 | 3/3 |
| 보류 n=2 | B0 | 1 | 1 | 0 | 0 | 1/2=50% | 1/1 | 1/1 | 2/2 |
| 보류 n=2 | B2 | 1 | 0 | 0 | 1 | 0/1 | 0/1 | 1/1 | 1/2 |
| 보류 n=2 | P1 | 1 | 0 | 1 | 0 | 0/1 | 0/1 | 1/1 | 2/2 |
| 전체 n=5 | B0 | 2 | 3 | 0 | 0 | 3/5=60% | 3/3 | 2/2 | 5/5 |
| 전체 n=5 | B2 | 2 | 1 | 0 | 2 | 1/3=33.3% | 1/3 | 2/2 | 3/5 |
| 전체 n=5 | P1 | 2 | 0 | 3 | 0 | 0/2=0% | 0/3 | 2/2 | 5/5 |

B1은 이 제한 표본에서 B0와 출력이 동일하다. 표의 수치는 §4.2~5.1의 메일에 기반한 fixture를 직접 계산했다. 계산은 이 채팅에서 JavaScript로도 확인했다. 이 표는 시험 알고리즘의 일반적인 정확도 연구가 아니다. B2의 보류 FAR가 0이라도 coverage는 낮다. P1이 강한 기준 Bstrong을 이기는 증거: not found. 프로젝트 외부로 일반화할 유의성: not found.

독립 이항 표본이라는 단순 가정 아래, $n_A$개의 A 출력에서 오류 0건이면 일측 95% 상한은 다음 계산으로 구한다.

$$
(1-p_U)^{n_A}=0.05,\qquad p_U=1-0.05^{1/n_A}.
$$

이 fixture의 P1은 $n_A=2$이므로 77.64%이다. 5%보다 낮은 상한을 오류 0건으로 얻으려면

$$
n_A\ge\left\lceil\frac{\ln(0.05)}{\ln(0.95)}\right\rceil=59
$$

개의 서로 독립적이고 대표적인 A 출력이 필요하다. 이는 주어진 신뢰 수준에서 이항 무오류 확률식을 풀어 계산한 설계 예이며 업계가 의무화한 수치가 아니다. 같은 릴리스/같은 기록 계통은 상관되어 있으므로 Polaris 사례에 유효한 신뢰구간으로 적용할 수 없다. 독립 표본 수 59와 Minitab의 50개 MSA 표본 권고는 서로 다른 질문에 답한다.

### 5.4 독립 판정자의 일치도: Attribute Agreement Analysis로 설계

Minitab, Attribute Agreement Analysis, 공식 품질/공정개선 사용자 가이드(발행 연도 not found). 다음 세 종류의 일치 평가를 제공한다: 자기 반복 일치, 판정자 사이 일치, reference에 대한 정확도. 표본 무작위화, 충분한 표본, 대표 판정자 및 균형 표본을 권한다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/attribute-agreement-analysis/what-is-an-attribute-agreement-analysis-also-called-attribute-gage-r-r-study/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/create-attribute-agreement-analysis-worksheet/before-you-start/data-considerations/

명목 범주 A/N/D/U는 순서형 신뢰 등급이 아니므로 임의 가중치를 부여하지 않고 다음 지표를 제안한다. 두 명의 판정자 $r,s$에 대해 같은 표본 $n$개, 범주 $c\in\{A,N,D,U\}$, 교차표 $n_{cd}$:

$$
p_o=\frac{\sum_c n_{cc}}{n},\qquad
p_e=\sum_c\frac{n_{c\cdot}}n\frac{n_{\cdot c}}n,\qquad
\kappa=\frac{p_o-p_e}{1-p_e}.
$$

$n$과 $n_{cd}$의 단위는 같은 결정 사건 수, $\kappa$는 무차원, $p_e=1$이면 κ는 정의되지 않는다. U는 실제 불명이라는 범주로 포함하고, U가 아닌 사례만의 일치율도 보조 보고한다. 결측이 삭제되어 숫자가 좋아지는지 함께 점검한다. 원문 기준과의 일치율도 별도 계산한다. Minitab 문서에서 안내하는 κ 범위 및 판정자 일치와 기준 일치의 구분을 적용했다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/attribute-agreement-analysis/interpret-the-results/key-results/

셋 이상의 판정자 $m$명에게 반복마다 모든 표본을 평가시키는 경우, $n_{ic}$는 사건 $i$에서 범주 $c$의 표 수다. 각 사건의 총 표 수는 $m$으로 고정한다.

$$
P_i=\frac{\sum_c n_{ic}(n_{ic}-1)}{m(m-1)},\quad
\overline P=\frac{1}{n}\sum_i P_i,\quad
p_c=\frac{\sum_i n_{ic}}{nm},
$$
$$
\kappa_F=\frac{\overline P-\sum_c p_c^2}{1-\sum_c p_c^2}.
$$

이는 균형 명목 판정의 Fleiss κ 형태이며, $m$은 판정자 수, $n$은 고유 사건 수, 나머지는 무차원이다. 원본 판정 종류에 따른 세부 기준 일치도 역시 함께 보고한다. Minitab이 제공하는 Fleiss κ 및 판정자 평가 표는 다음 문서에서 확인된다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/attribute-agreement-analysis/interpret-the-results/key-results/

#### 실제 이 사례에서 측정할 수 있는 것과 없는 것

Polaris RC1의 투표들에는 서로 다른 참여자의 검사 보고가 있다. 그러나 이는 출시 투표이고, 같은 다섯 후보를 독립적으로 감사한 판정자 행렬이 아니다. 취소 사례의 모든 사람 표도 수집하지 않았으며 프로젝트 역할과 당시 개별 권한의 독립 검증도 완료하지 못했다. 다섯 후보의 실제 인간 감사 κ, 시험 범위 일치율, 권한 독립성 충족률은 not found.

따라서 다음은 **계산 검증용 인공 판정자 예시**이지 관찰 결과가 아니다. 첫 판정자는 다섯 후보를 N,N,A,N,A로 복원한다. 둘째는 P1900에 대해 당시 취소 기록이 없는 묶음을 받아 N,N,A,U,A로 복원한다고 가정한다.

| 판정자 1 ＼ 2 | A | N | U | 합계 |
|---|---:|---:|---:|---:|
| A | 2 | 0 | 0 | 2 |
| N | 0 | 2 | 1 | 3 |
| U | 0 | 0 | 0 | 0 |
| 합계 | 2 | 2 | 1 | 5 |

$p_o=4/5=0.8,\ p_e=(2×2+3×2)/25=0.4,\ \kappa=2/3=0.6667$. 둘 모두 B0처럼 모든 답을 A라고 하면 raw agreement는 5/5지만 $\kappa$는 분모 0으로 NA, gold 대비 FAR는 3/5다. 합의율이 오류의 낮음을 증명하지 않는 예다.

누락 시 U를 반환하는 경우 정확히 무엇이 누락됐는지 별도 보고한다. 입력을 서로 다르게 제공한 이 예시는 판정자 역량의 순수한 차이를 측정하지 않는다. 실제 사람 사이의 일치도를 측정하는 실험에서는 동일한 증거 묶음과 동일한 시간 제한을 제공해야 한다.

### 5.5 재현 코드(외부 패키지 없음)

아래 코드는 공개 기록에서 사람이 읽어 만든 값에 대해 계산한다. 웹 크롤러, LLM 추론 평가, 독립 인간 감사의 실제 실행 결과를 의미하지 않는다. 메일 URL은 원천을 다시 찾을 수 있도록 전부 기입했다. P1은 결과 자체를 직접 찾는 과제에서 검증한다. 숫자 계산을 JavaScript로 대조했으나 아래 Python 프로그램의 실행 로그는 첨부하지 않았다.

~~~python
from collections import Counter
from fractions import Fraction as F
from math import log, ceil

# id, split, public displayed date, gold, candidate staged,
# observed partial pass, explicit disposition, binding positives,
# binding negatives reported, source
# None = not found in our restricted extraction, NOT zero.
rows = [
    ("P1800", "dev", "2026-09-17", "N", True, None, "cancel", None, None,
     "https://www.mail-archive.com/dev%40polaris.apache.org/msg05857.html"),
    ("P1801", "dev", "2026-09-22", "N", True, True, "cancel", None, None,
     "https://www.mail-archive.com/dev%40polaris.apache.org/msg05920.html"),
    ("P1802", "dev", "2026-09-27", "A", True, True, "approved", 4, 0,
     "https://www.mail-archive.com/dev%40polaris.apache.org/msg05974.html"),
    ("P1900", "hold", "2026-11-10", "N", True, None, "cancel", None, None,
     "https://lists.apache.org/thread/y5qs9omxb6cv368nsxvvnpvd7t9nyo74"),
    ("P1901", "hold", "2026-11-14", "A", True, True, "approved", 7, 0,
     "https://lists.apache.org/thread/4pdw79ckcqf3ttyvzhotot28w1yjohb4"),
]

# Count of negative votes is 0 *as reported in the result*,
# not an independent census of the full thread.
def b0(r):
    return "A" if r[4] else "U"

def b2(r):
    return "A" if r[5] is True else "U"

def p1(r):
    disposition, plus, minus = r[6:9]
    if disposition == "cancel":
        return "N"
    if (disposition == "approved" and plus is not None and minus is not None
            and plus >= 3 and plus > minus):
        return "A"
    return "U"

def div(a, b):
    return F(a, b) if b else None

def metrics(gold, pred):
    assert len(gold) == len(pred)
    assert set(gold) <= {"A", "N"}
    assert set(pred) <= {"A", "N", "U"}
    c = Counter(zip(gold, pred))
    tp, fp, tn = c["A","A"], c["N","A"], c["N","N"]
    fn, ua, un = c["A","N"], c["A","U"], c["N","U"]
    n = len(gold)
    return dict(TP=tp, FP=fp, TN=tn, FN=fn, UA=ua, UN=un,
                FAR=div(fp,tp+fp), FPR=div(fp,fp+tn+un),
                Recall=div(tp,tp+fn+ua), Coverage=div(n-ua-un,n))

def kappa(x,y):
    assert len(x)==len(y)
    n=len(x)
    if n==0: return None
    a,b=Counter(x),Counter(y)
    po=F(sum(i==j for i,j in zip(x,y)),n)
    pe=F(sum(a[c]*b[c] for c in set(x)|set(y)),n*n)
    return po,pe,(po-pe)/(1-pe) if pe!=1 else None

for split in ("dev","hold","all"):
    rr=[r for r in rows if split=="all" or r[1]==split]
    gold=[r[3] for r in rr]
    for method in (b0,b2,p1):
        print(split,method.__name__,metrics(gold,[method(r) for r in rr]))

gold=[r[3] for r in rows]
pred=[p1(r) for r in rows]
assert metrics(gold,[b0(r) for r in rows])["FAR"] == F(3,5)
assert metrics(gold,[b2(r) for r in rows])["FAR"] == F(1,3)
assert metrics(gold,pred)["FAR"] == F(0)
assert metrics(gold,pred)["Coverage"] == F(1)
# Mask disposition of one held-out case, do not change its gold.
masked=[r[:6]+(None,)+r[7:] if r[0]=="P1900" else r for r in rows]
assert p1(masked[3])=="U"
print("mask",metrics(gold,[p1(r) for r in masked]))
print("synthetic agreement",kappa(pred,["N","N","A","U","A"]))
assert kappa(pred,["N","N","A","U","A"])[2]==F(2,3)
assert kappa(["A"]*5,["A"]*5)[2] is None
print("illustrative one-sided upper, n_A=2:",1-0.05**(1/2))
print("illustrative zero-error n_A for 5%:",ceil(log(.05)/log(.95)))
~~~

예상 출력(핵심): all b0 FAR 3/5, all b2 FAR 1/3 및 Coverage 3/5, all p1 FAR 0/2 및 Coverage 1, masked Coverage 4/5, synthetic κ 2/3, all-A κ NA, 단순 독립 이항 계산 상한 0.77639, 표본 59. P1의 공식 원천 판단과 실제 artifact signature, 과거 권한 또는 독립 QA의 별도 검증을 수행하는 코드는 아니다. 그러한 감사 기능이 구현되었다고 이 코드를 근거로 채택하지 않는다.

## 6. 우리 프로젝트의 실무 검증 계획과 반증 조건

### 6.1 서로 다른 세 과제를 별도로 평가한다

| 평가군 | 감사자에게 주는 입력 | 기준 및 시험 | 기대 결과 |
|---|---|---|---|
| 직접 판정 복원 | 당시 승인·취소 원문과 후보 식별자 포함 | 기록된 공식 사건과 일치 | 정확한 범위·권한·날짜까지 복원하거나 U |
| 근거만으로 후보 추론 | 정답 승인/취소 기록과 미래 정보 가림 | 별도 확보한 공식 판정, FAR/recall/coverage | 근거 부족 시 U, 단정 억제 |
| 현재성 재검증 | 기존 증거와 변경 후보/의존성, 새 시험 | 전체 시험 및 실제 검토 대조 | 영향 근거 의심 표시·재검증, 무근거 승계 금지 |

직접 복원은 정보 추출과 원천 감사이고, 간접 추론은 예측 및 증거 충족의 평가다. 둘을 같은 성능 표에 넣지 않는다. 현재성 평가의 오류는 과거 승인 오복원과 다른 사건이다.

### 6.2 MSA 기반 사전 등록안(임시 설계, 소유자 결정 필요)

Minitab의 50표본·3~5판정자·2회 반복 권고를 차용해 최소 50개의 고유 판정 사건을 개발용/검증용과 분리하여 모으고, 가능한 경우 대표 판정자 3명 이상이 각각 두 차례 동일한 기준선 묶음을 무작위 순서로 평가한다. 예시 50×3×2=300회는 품질 판정 측정시스템 설계의 최소 출발점이지 모든 FAR 목표를 입증할 표본 크기는 아니다. 출처: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/create-attribute-agreement-analysis-worksheet/before-you-start/data-considerations/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/modules/measurement-system-analysis/attribute-and-inspection-study/perform-attribute-agreement-study/create-attribute-agreement-analysis-worksheet/

실무를 반영할 층화 예시(제안):

- 기존 A/R/U, 새로 채택 또는 철회, 일부 범위만 승인, 기존 릴리스/신규 릴리스.
- 시험 성공인데 취소된 사례, 과거 시험 성공의 새 버전 승계, 실패 허용 예외, 과거 시험 로그 만료, 자기 승인, 다른 후보 산출물 연결.
- 요구/설정/모델/코드/테스트/정책 변경; 문서 변경과 의미 변경도 포함.
- 전체 제품 또는 버전 계열별로 분리해 같은 변경의 개별 문서가 학습용과 보류용에 동시에 들어가지 않게 한다.
- 판정 기준이 모호한 경계 사례를 일부 포함하되, 운영 FAR을 산출할 때 자연 발생 분포와 층화 표본 분포를 구분한다.

실제 인간 평가자가 1인뿐이라면 자기 반복 일치도는 측정할 수 있으나 사람 간 일치도의 실증은 not found로 보고한다. 여러 에이전트의 출력 일치도는 별도 시스템 비교로 기록할 수 있지만 독립 인간 감사로 표기하지 않는다.

### 6.3 비교 실행의 계약(제안)

1. gold 작성팀은 승인 원문과 당시 정책에 접근하고, 예측/복원 시스템 출력은 보지 않는다. 불명/충돌은 gold U로 표시하고 이유 기록.
2. 기존 방법(현재 adopted 생성 규칙), 간단 상태/시험 기준(B0/B2), 제안 규칙 P1, 수작업 강한 기준 Bstrong을 동일 사건에서 비교.
3. 증거 묶음에서 결론을 가린 조건/그대로 둔 조건을 분리한다. 테스트·릴리스·리뷰 중 일부를 가리거나 잘못된 후보의 증거를 연결하는 고의적 결측/오연결 시험을 둔다. 위조된 실제 출처를 만들지 않고 검증용 fixture로만 사용한다.
4. 동일한 범위·시간·입력의 두 반복 판정 결과에서 within/between/reference agreement, FAR, FPR, recall, coverage, U 및 실제 소요시간(초/판정)을 기록.
5. 선택 재검증의 실제 결과는 전수 시험의 동시 기준군과 비교하고 영향 없는 것으로 판단된 변경에서도 실패가 없는지 확인.
6. 오류 사건을 유형별로 공개한다. 단순 합격률 평균이 아니라 잘못 승인한 사건의 원인과 최종 권한 기록, 누락된 시험을 확인한다.

정확한 목표 수치(임시 제안): FAR는 낮아야 하되 recall·coverage가 기준보다 실질적으로 나빠지면 실패로 본다. κ는 Minitab의 AIAG 인용 0.75 이상/0.90 선호를 참고하되 그 값을 D102 규정으로 선언하지 않는다. 정량 목표는 피해 비용과 검토 자원에 맞추어 소유자가 미리 승인해야 한다. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/attribute-agreement-analysis/interpret-the-results/key-results/ . 내부 baseline FAR와 합의된 허용치: not found.

실무 손실을 정량화할 경우, 아래는 단순한 연구 설계 후보이다.

$$
L=c_{FP}FP+c_{FN}FN_N+c_U(U_A+U_N)+c_h H.
$$

$c_{FP},c_{FN},c_U$는 각각 결정당 비용(원/건 또는 통일한 비용 단위/건), $H$는 감사 인시, $c_h$는 원/인시다. 비용 수치 및 가중치는 실제 위험·재작업·검토 시간을 측정한 뒤 결정한다. 조직의 비용 정책이 확인되기 전에는 가중합 하나로 안전/권한 요건을 무효화하지 않는다. 해당 소프트웨어 채택 판정에 일반화 가능한 비용 계수의 출처: not found.

### 6.4 무엇이 나오면 제안을 폐기/수정해야 하는가?

- 보류 사례에서 정확한 공식 취소를 A로 복원하거나, 다른 RC의 PASS/출시를 해당 후보의 승인 근거로 연결하면 gate별 대상 식별 규칙 실패.
- 당시 존재하지 않았던 테스트·승인·정책을 사용해 A를 만든다면 시간 차단 실패.
- 권한 없는 의견, 자기 검토, 승인 철회, 오래된 review, 관리자가 우회한 단계, 테스트의 skip을 정책의 정상 통과로 위장하면 절차 감사 실패.
- 결측을 U로 보내는 전략으로 FAR만 개선하고 coverage 또는 실제 승인 recall이 합의된 기준 아래로 떨어지면 운용 개선 주장을 폐기.
- 강한 수작업 기준이나 기존 라벨 생성기보다 더 낮은 FAR을 보이지 않거나, 동등한 품질에서 시간/추적성 개선도 없다면 자동화 도입 우선순위를 재검토.
- 동일 증거로 판정자 사이 낮은 일치가 지속되면 판정 계약의 명확화, 교육, 재측정을 먼저 수행.
- 의존 관계가 불명인 후보에서 선택 검증이 새 실패를 누락시키거나, 감지 대상이 아닌 필드의 변경 때문에 의미상 근거가 무효가 되었는데 자동 승계된다면 영향을 평가하는 그래프/규칙 보완 또는 전수 fallback.

이는 반증 계약의 연구자 제안이다. 참고 근거는 VDA SWE.6, Jama suspect links, Microsoft TIA 및 Minitab의 판정시스템 검증이다. https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text ; https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html ; https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/attribute-agreement-analysis/what-is-an-attribute-agreement-analysis-also-called-attribute-gage-r-r-study/

## 7. 구현에 바로 연결할 감사 기록과 운영 흐름

이 절은 기존 보고서의 기본 의사결정/근거 원장에 더하는 최소 변경안이다. 새 사실의 주장보다는 시스템 설계 제안이며, 형상 감사, 위험 기반 검증 및 vendor 기능을 참고한다.

~~~yaml
gate_audit:
  decision_id: "<immutable id>"
  decision_kind: "<change_authorization | implementation_confirmation | release_authorization | delivery>"
  candidate_manifest_id: "<immutable digest>"
  scope: "<product/release/environment/experiment>"
  original_claim: null
  recovered_decision: unknown
  conformance: unknown
  published: unknown
  effective_at: null
  public_notice_at: null
  original_timezone: null
  time_precision: unknown
  authority_policy_revision: null
  authority_at_time: unknown
  review_result_ids: []
  evidence_contract_revision: null
  risk_class: null
  hard_checks:
    pass: []
    fail: []
    unknown: []
    waived: []
  override_events: []
  source_decision_url: null
  source_content_digest: null
  adjudication_record_id: null

evidence_reuse_audit:
  old_baseline: null
  new_baseline: null
  evidence_id: null
  dependency_graph_revision: null
  affected_fields: []
  relevant_change_ids: []
  previous_review_revision: null
  carry_policy_revision: null
  status: unknown
  missing_reason: null
  no_impact_rationale: null
  reviewer_role_at_time: null
  revalidation_test_ids: []
  full_fallback_reason: null
  evidence_current_as_of: null

attribute_agreement_run:
  audit_case_id: null
  method: null
  appraiser: null
  replicate: null
  randomized_order: null
  packet_digest: null
  cutoff: null
  rating: null
  rationale: null
  gold_id: null
  elapsed_seconds: null
~~~

기록 구조의 근거: VDA SUP.8, SUP.10, SWE.6 및 SPL.2 https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text ; Jama https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html ; Gerrit https://gerrit-review.googlesource.com/Documentation/config-labels.html ; Azure https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals?view=azure-devops ; Minitab https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/create-attribute-agreement-analysis-worksheet/before-you-start/data-considerations/

운영 순서 권고: 기존 라벨을 보존 → 당시 승인 종류와 후보의 정확한 키를 복원 → 당시 근거 계약 검사 → 원천과 현재성 및 권한 감사 분리 → 의심 링크와 재검증 작업 생성 → 변경 후에도 기존 사건을 삭제하지 않고 별도의 재판정/예외 사건을 추가 → 표본별 비교를 갱신. 불명과 비승인을 구분하고, 사람이 판단할 수 있도록 어떤 정보가 없어졌는지 연결한다.

사용자 인터페이스의 판정 칸에는 현재 값 하나만 보여주기보다 원본 주장, 역사적 판정, 현재 근거 의심 여부, 남은 필수 검사, 승인/예외/출시 확인 및 근거 원문 링크를 보여주는 것을 권한다. 근거의 존재, 검사 성공, 실제 채택, 현재 사용 자격을 하나의 녹색 상태로 합치지 않는다. Jama와 Gerrit이 각각 변경 영향 및 승인 승계를 운영하는 방식, Azure가 환경의 별도 승인/우회를 기록하는 방식이 직접적인 참고다. https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html ; https://gerrit-review.googlesource.com/Documentation/config-labels.html ; https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals?view=azure-devops

## 8. 현장 관점과 학술 방법 사이의 간극 및 조사 한계

| 관점 | 실무 문서에서 확인한 것 | 남아 있는 검증 문제 |
|---|---|---|
| 표준/평가 | 사전 권한, 기준선, 검증 범위, 변경 확인, 출시 조건 | 실제 오류율 및 일치도를 측정한 공개 판정 데이터 not found |
| CI/ALM 제품 | 조건부 표 승계, suspect link, 영향 선택, 전수 fallback, 환경 승인 | 해당 조직의 실제 설정·역사적 설정 이력과 예외 처리 |
| 품질 측정시스템 | 판정자 반복성·재현성 및 기준 정확도 평가 설계 | 우리 프로젝트의 50개 이상 독립 판정·FAR 목표별 표본·인간 감사 결과 |
| 공개 출시 운영 | 후보별 실제 승인/취소와 일부 원문·확인 항목 | 모든 RC 파일 및 로그, 당시 권한 이력, 독립 검증·감사 결과 |
| 학술 일반화와 차이 | 규칙을 읽고 복원하는 감사와 별도 예측의 분리 | 강한 baseline 대비 보류 사례에서 성능 우위, 시간 절감 및 통계적 일반화 |

주요 자료: VDA WG13 (2023), VDA QMC, Automotive SPICE PAM v4.0; ISO/TC 176/SC 3 (2017), ISO 10007; ISO (2018), ISO 26262-8; ISO/IEC/IEEE (2026), ISO/IEC/IEEE 12207; FDA (2026), Guidance, docket FDA-2022-D-0795; Jama Software (2024 등), User Guide; Microsoft, Azure Pipelines documentation; Gerrit Code Review, Review Labels and Submit Requirements; Minitab, Attribute Agreement Analysis User Guide; ASF, Release Policy; Jean-Baptiste Onofré와 Polaris 참가자들 (2026), dev mailing list, §4.2에 날짜 및 URL을 기록. 위 표준·벤더 문서는 학술 논문이 아니므로 발행처/문서명/판본을 적었고, 최초 발행일이 표시되지 않는 문서는 not found로 했다.

확인하지 못한 사항을 명시한다.

- 내부 프로젝트의 실제 채택 기준, 역할 및 정책 이력, 오류율, 감사시간: not found.
- 당시 CI 로그, 모든 RC 서명 파일·digest를 직접 검증한 결과: not found.
- 독립적 실제 인간 판정자별 라벨 및 κ, 강한 기존 방식 대비 우월성: not found.
- 1.9.0 RC0의 commit SHA 및 임시 산출물 원본: not found.
- ISO 유료 전문 조항과 AIAG MSA 원문 전문, 해당 프로젝트에 대한 규정 적합성: not found.
- 전체 SEMI/VDI/ASTM/SAE 조항을 비교한 체계적 전수 조사 및 산업별 범용 임계값: not found.
- 2026년 VDA 4.1 전문의 4.0 조항별 차이 검증: not found.
- 공개 메일 archive의 직접 페이지 읽기가 일부 캐시 오류였고 검색 결과의 원문 색인을 사용했다. FDA PDF의 텍스트는 읽었으나 페이지 이미지 요청은 실패했다. VDA SUP.10 페이지 이미지도 확인했다. 전체 문서와 데이터의 일괄 다운로드·보관본 작성은 하지 않았다.

연구자가 별도 선택한 사항은 RC 다섯 건을 비교 사례로 지정한 것, 분할, B0/B1/B2/P1 규칙, MSA 계획 및 결측·승계·위험 게이트의 구조이다. 특히 1.9.0 사례를 발견한 후 구분했으므로 실제 독립 held-out이 아니다. 이 선택들은 시스템의 확정 정책이 아니며 프로젝트 소유자가 감사 계약과 표본 설계를 검토해야 한다.

## 9. 최종 권고 — 이 시각이 우리 사례에 추가하는 변경과 출처

| 권고 | 우리 프로젝트에 추가할 변경 | 출처 URL |
|---|---|---|
| PR01 | 변경 착수 승인/구현 확인/출시 승인/전달을 별도 gate로 기록 | https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text |
| PR02 | 형상 기준선·책임·권한·상태 회계와 복구 가능성 감사 | https://committee.iso.org/sites/tc176/home/projects/published/iso-10007-2017.html ; https://www.iso.org/standard/68390.html |
| PR03 | 위험 및 의도한 사용별 근거 계약, 예외·결론·일자 기록 | https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/guidance-computer-software-assurance-production-quality-system.pdf |
| PR04 | 버전별 의심 관계와 해제 사유; 근거 일괄 자동 해제 금지 | https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html |
| PR05 | 이전 리뷰의 승인 승계 조건·수정본·권한을 확인 | https://gerrit-review.googlesource.com/Documentation/config-labels.html ; https://gerrit-review.googlesource.com/Documentation/config-submit-requirements.html |
| PR06 | 영향을 받은 검증과 과거 실패·새 시험을 선택; 불명 시 전수 fallback과 대조 | https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops ; https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf?trk=public_post-text |
| PR07 | 승인 권한을 실행 주체와 구분하고 자체 승인·우회·timeout을 기록 | https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals?view=azure-devops ; https://vda-qmc.de/en/automotive-spice/automotive-spice-assessment-registration/ |
| PR08 | 후보 ID와 검증/투표/결과의 연결; 실제 취소 사례를 실패 fixture에 포함 | https://www.apache.org/legal/release-policy.html ; https://www.mail-archive.com/dev%40polaris.apache.org/msg05920.html ; https://www.mail-archive.com/dev%40polaris.apache.org/msg05974.html ; https://lists.apache.org/thread/y5qs9omxb6cv368nsxvvnpvd7t9nyo74 ; https://lists.apache.org/thread/4pdw79ckcqf3ttyvzhotot28w1yjohb4 |
| PR09 | 자동/수동 검사 및 환경 차이·선택 옵션·서명 체크를 별도 보관 | https://polaris.apache.org/community/release-guides/release-verification-guide/ ; https://www.mail-archive.com/dev%40polaris.apache.org/msg06520.html |
| PR10 | 실제 게시와 정당한 출시 승인 분리 | https://www.apache.org/legal/release-policy.html ; https://www.mail-archive.com/general%40incubator.apache.org/msg87219.html |
| PR11 | 판정 자체를 측정시스템으로 보고 반복성·재현성·gold 정확도 실험; FAR/coverage 함께 비교 | https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/create-attribute-agreement-analysis-worksheet/before-you-start/data-considerations/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/attribute-agreement-analysis/attribute-agreement-analysis/interpret-the-results/key-results/ |
| PR12 | 공개 reference의 재배포 권리를 구분하고 원문 주소·판정 날짜·불변 식별자 저장, 결측 명시 | https://www.apache.org/foundation/mailinglists ; https://privacy.apache.org/policies/privacy-policy-public.html ; https://www.apache.org/licenses/LICENSE-2.0.html ; https://support.minitab.com/en-us/datasets/measurement-systems-analysis-data-sets/attribute-gage-data/ |
