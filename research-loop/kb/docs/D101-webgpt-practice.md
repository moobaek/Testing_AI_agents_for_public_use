---
id: D101-webgpt-practice
question_id: D101
domain: development-management
source: webgpt-practice
title: 유지보수 변경에서 다시 검토할 개발 단계 고르기
origin: platform_all/factory_automation_mvp_web/claude/vcca-two-modes-design-20261127.md — 기존 제품에 초기 개발 흐름을 반복 실행
---
# D101 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D101 보완 연구보고서 — 변경 후 선택적 재검증: 현장 변경관리, 링크 유효성, CI 선별 및 결정 감사

- 조사일: 2026-11-29
- 조사 방법: 일반 웹 검색, 표준기관과 규제기관의 공개 원문·공식 카탈로그, ALM/CI 벤더의 사용자 및 기술 문서, 현업 기술 블로그, 공개 프로젝트의 이슈·PR·패치·CI 실행 메타데이터 확인. Deep Research 미사용.
- 비교 대상: 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D101/webgpt.md (읽은 blob SHA 735cf73abac45b0afc6be9327f96ad02619cd8b4). 기존 보고서의 NASA, PROV, SLSA, Bazel, RTS 원 논문, SEOSS, Defects4J, SWE-bench, TravisTorrent, Django 사례는 재조사하지 않고 보완한다.
- 판정: **조건부 채택. 링크 유효성 검토와 변경 승인 절차를 먼저 제도화하고, 검증 실행 절감은 대상별로 검증된 입력 동등성과 전수 재검사 장치를 갖춘 뒤 허용한다.**
- 구분: [표준/규제]는 해당 표준·가이드의 범위에서 확인된 요구 또는 권고, [실무 구현]은 제품 문서에 명시된 실제 기능, [현장 관측]은 운영자가 공개한 결과, [논쟁/한계]는 해결되지 않은 일반화 또는 상충 사례, [D101 제안]은 우리 프로젝트의 설계·실험 계약이다. 제품 설명은 기능 존재의 근거이지 독립 성능 보증이 아니다. 모든 D101 수식은 운영 지표 또는 알고리즘의 정의이며 표준이 동일 수식을 강제한다는 뜻이 아니다.

## 0. 결론: 현장에서 선택적 재검증은 어떻게 통제되는가

첫째, 자동차 소프트웨어 프로세스 평가 모델 Automotive SPICE 4.1은 회귀 검증 선정 기준, 릴리스 범위에 따른 충분한 커버리지, 결과와 요구사항의 추적, 영향받는 작업산출물의 식별을 다룬다. 검증의 선택 자체가 허용되는 실무적 근거이지만, 검증을 생략할 권한을 AI에게 부여하는 규정이나 일률적인 시험량 감축 목표는 아니다. VDA Working Group 13(2026), Automotive SPICE Process Assessment/Reference Model 4.1, VDA QMC, SUP.10 및 SWE.4~6, VAL.1.
출처: https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf ; https://vda-qmc.de/en/automotive-spice/automotive-spice-veroeffentlichungen/

둘째, IBM DOORS Next/Engineering Lifecycle Management와 Jama Connect는 기존 추적 링크를 지우지 않고 변경 때문에 관계의 정합성이 의심되는 상태를 표시한다. IBM은 유효성을 관계의 의미가 양쪽 산출물에서 만족되는지로 정의하며 관계의 존재 여부, 관계 타입의 적절성, 형상 간 차이 자체와 구별한다. 이 구별이 우리 설계도 판의 산출물 상태와 근거의 현재성을 분리해야 하는 직접적인 제품 근거다.
출처: https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity ; https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html

셋째, 선택 실행을 이미 제공하는 CI 제품도 모두 완전한 안전성을 전제하지 않는다. Azure TIA는 미지원 변경에서 전체 테스트를 실행하고, Datadog은 코드 커버리지로 포착할 수 없는 입력 변경을 별도 설정으로 다루며, Develocity는 빠른 피드백을 위해 선별하더라도 후속 단계에서 잔여 테스트를 실행하라고 안내한다.
출처: https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops ; https://docs.datadoghq.com/tests/test_impact_analysis/ ; https://docs.gradle.com/develocity/predictive-test-selection

넷째, 실제 CPython 변경 이력에서는 다수 CI 작업이 성공하고도 이후 동작 변경 및 문서 설명 필요성에 관한 논의가 발생했다. 문서 변경의 필요성에는 이견이 있다. 따라서 테스트 성공률, 요구·검증 관계 유효성, 배포 버전의 문서 정합성, 결정의 출처 복원은 다른 관측량이다.
출처: https://github.com/python/cpython/issues/150750 ; https://github.com/python/cpython/pull/150779 ; https://github.com/python/cpython/pull/150921 ; https://github.com/python/cpython/actions/runs/26954984638 ; https://github.com/python/cpython/issues/156743 ; https://github.com/python/cpython/pull/157784

현장 관점의 최우선 순서는 **검토를 필요한 곳으로 보내는 일 → 검토를 닫을 권한과 조건을 정하는 일 → 확인된 동등성 아래 실행을 생략하는 일**이다. 실제 우리 프로젝트에서 얻을 누락률·사람 검토시간 절감률은 not found(미측정). 아래 숫자는 그 성능의 추정치로 전용하지 않는다.

## 1. (a) 실무에서의 관측 단위와 결정 시점

### 1.1 변경의 단위: change request와 배포 기준선

[표준/규제] Automotive SPICE 4.1 SUP.10은 변경요청의 식별, 영향 평가, 구현 승인, 영향받는 작업산출물과의 추적, 구현 확인, 종료 관리를 연결한다. 여기서 한 변경요청은 반드시 한 파일 또는 한 커밋과 동일하지 않다. 아래 D101에서는 변경요청과 해당 변경을 평가하는 기준선의 쌍을 관측 단위로 택한다. 출처: https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf

| 기호 | D101 관측 단위 | 예시/단위 |
|---|---|---|
| c | 변경요청 × 대상 구성 × 후보 기준선 | CR-42 / release-A / 후보 SHA |
| B0, B1 | 승인된 이전 기준선 및 평가 대상 후보 | immutable manifest digest, Git SHA |
| t0 | 후보를 확정하고 검증 범위를 선정하는 시각 | UTC |
| U_c | 해당 릴리스 목적에 필요한 평가 적격 작업산출물 | 논리 ID 집합; 문단, 함수, 테스트 명세, 결과, 결정, 배포 항목 등 |
| r | 하나의 관계 | (source ID, relation type, target ID) |
| v(a,B) | 기준선 B에서 산출물 a의 정확한 버전 | digest 또는 revision |
| K_c | 위험·계약상 무조건 확인해야 할 산출물 | U_c의 부분집합 |
| D_c | 검토에서 다룰 기록된 결정 | decision ID × revision |
| x(c,a) | 산출물 a에 대해 선택한 후속 작업 | 재실행, 내용 검토, 재승인, 재생성, 동등성 확인, 보류 중 하나 이상 |

[제안] 같은 변경의 main과 백포트 브랜치는 별개 관측 단위로 평가한다. 전자는 통과했어도 후자는 다른 의존성·실행환경·사용 목적을 가질 수 있기 때문이다. 출처 원리: https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=requirements-analyzing-impact-change ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity

### 1.2 선정 전에 알 수 있는 것과 뒤늦게 알게 되는 것

| 단계 | 입력으로 허용 | 이때 알아서는 안 되는 것 |
|---|---|---|
| CR 접수·영향 분석 | 접수된 요구·고장 보고, 이전 기준선, 예상 변경 구성요소, 영향분석 규칙 | 승인 이후 작성한 패치, 미래 시험 결과 |
| 후보 재검증 선정(t0) | 동결된 B0/B1 diff, 그 시점의 요구 및 의존성, 과거 테스트 결과와 실행환경, 현재 릴리스 범위 | 후보의 전수 정답 결과, 사후 이슈, 뒤늦은 문서 수정 |
| 수행·재승인 | 실제 선택·실행 결과, 검토자의 판단 근거, 잔여 위험 | 이후 발생한 고장을 현재 검토의 사전 근거처럼 소급 기록하는 행위 |
| 사후 감사 | 지정 감사시각 이전의 원문·해시·검토 이벤트·후속 정정 | 당시 없었던 근거를 당시 존재했던 것으로 표시 |

이 시간 구분은 D101 제안이다. 변경 분석과 승인, 완료 확인을 별개 활동으로 두는 근거: https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf ; https://docs.gitlab.com/user/project/merge_requests/approvals/settings/

### 1.3 재검증의 의미: 네 가지 상태축

[실무 구현] IBM ELM의 링크 상태는 두 산출물 내용이 관계의 의미를 만족하는지를 나타낸다. Jama에서는 상류 변경을 받은 하류 검증 항목이 의심 상태가 되고 검토 이후 표시를 해제할 수 있다. 링크가 정상이라고 해당 테스트의 최근 실행까지 통과한 것은 아니다. 출처: https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity ; https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html

[D101 제안] 한 칸의 완료 색을 복합 판정에 사용하지 않고 다음을 각각 관리한다.

| 상태축 | 상태 예 | 담당/의미 |
|---|---|---|
| 변경요청 | 접수, 분석, 승인, 구현, 종료 | 변경 책임자; 종료에는 필요한 검증의 완료 근거가 필요 |
| 추적 관계 | 미검토(suspect), 유효, 무효, 접근불가 | 관계의 의미를 검토하는 담당자 |
| 실행 증거 | current-pass, current-fail, stale, unknown, not-applicable | 기준선과 검증 환경에서의 실제 관측 |
| 결정/게시 | 재판정 대기, 승인, 기각, 대체됨, 게시 보류 | 정해진 권한자; 승인 당시 대상 버전 고정 |

특히 현재 테스트 실패와 과거 테스트 기록 소실을 같은 빨간 상태로 통합하지 않는다. 미검토와 실패도 다르다. 변경의 영향을 받았지만 검토 결과 동등함을 확인한 산출물은 수정하지 않아도 검토 완료가 가능하다. 반대로 링크 해제만으로 테스트 재실행을 증명할 수 없다.

## 2. (b) 표준·규제 지침이 요구하는 절차와 범위

### 2.1 관련 원문 목록

| 문서 / 발행기관·연도·발행처 | 이번 문제에 직접 관련되는 확인 사항 | 적용 한계 / 출처 URL |
|---|---|---|
| Automotive SPICE PAM 4.1, VDA Working Group 13, 2026-08-24, VDA QMC | SUP.10 변경 영향 분석·승인, SWE.4/5/6 회귀 검증 선정, VAL.1 재타당성확인 선정, SUP.8 형상관리 | 자동차 개발 프로세스 평가 모델; 보편적 RTS 수학적 안전성 또는 생략률을 규정하지 않음. https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf |
| ISO 10007:2017, ISO/TC 176/SC 3, ISO, 3판 | 제품·서비스의 수명주기 전반에 걸친 형상관리 지침 | 공개 초록 확인; 전문 세부조항 not found. 개정 WD는 정식 대체판 아님. https://www.iso.org/standard/10007 ; https://www.iso.org/standard/92170.html |
| ISO 26262-8:2018, ISO/TC 22/SC 32, ISO, 2판 | 자동차 기능안전 지원 프로세스에 형상관리, 변경관리, 검증, 문서, 소프트웨어 도구 신뢰 포함 | 양산차 E/E 안전 관련 범위; 게임이나 공장 시뮬레이터 전반에 인증을 주장할 수 없음. 전문 세부 요구 not found. https://www.iso.org/standard/68390.html?browse=tc |
| IEC 62304:2006 및 AMD1:2015, IEC, Medical device software — Software life cycle processes | 의료기기 소프트웨어의 개발·유지보수 수명주기 | 기기 자체의 최종 validation/release를 다루는 표준은 아님; 전문 변경관리 세부조항 직접 확인 not found. https://webstore.iec.ch/en/publication/6792 |
| FDA, Computer Software Assurance for Production and Quality Management System Software, 2026-02-03, CDRH/CBER guidance | 제조·품질시스템 소프트웨어의 의도한 용도와 위험에 비례한 재검증, 객관적 기록 | 미국 의료기기 생산/QMS 범위의 비구속 지침; 의료기기 자체 소프트웨어 규격과 다름. https://www.fda.gov/media/188844/download ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/computer-software-assurance-production-and-quality-management-system-software |
| ISO/IEC 33020:2019 평가척도, Automotive SPICE PAM 4.1 §3.2.2.1에 명시 | 프로세스 속성 달성 정도 등급화 | 시험 재현율이나 허용 누락률이 아님. https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf |

판본 주의: VDA 공식 목록 검색 결과에는 2026년 8월의 4.1이 등록되어 있고, VDA China의 공개 영문 원문 표지에서 발행일을 확인했다. VDA 공식 목록을 열었을 때 제공된 캐시에는 과거 4.0이 표시되는 차이가 있어 4.1 영문 PDF를 직접 읽었다. 4.0(2023-11-29)은 별도 과거판이다. ISO 26262-8은 2018판이 발행되어 있고 2026 DIS는 개정 과정이므로 혼용하지 않는다.
출처: https://vda-qmc.de/en/automotive-spice/automotive-spice-veroeffentlichungen/ ; https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf ; https://www.iso.org/standard/90027.html?browse=ics

SEMI, VDI, ASTM, SAE 및 IATF 제품 변경관리 분야도 고려했으나, 이번 조사에서 요구사항·코드·검토결정·게시 근거의 선택적 재검증과 직접 일치하는 공개 규범 조항, 산출물 누락률 또는 검토시간 비교 원자료는 not found. 공정/제품 변경 승인 표준을 단지 비슷하다는 이유로 소프트웨어 재검증 알고리즘의 증명으로 인용하지 않는다. 해당 표준의 전반적인 존재 또는 유용성을 부정하는 뜻은 아니다.

### 2.2 Automotive SPICE 4.1에서 실제로 옮길 사항

VDA Working Group 13(2026), 위 PAM의 SUP.10 BP1~6은 요청의 식별·상태화, 영향 및 다른 변경과의 관계 분석, 실행 전 승인, 영향을 받는 작업산출물과 양방향 연결, 완료 전 구현 확인, 종료까지 추적을 다룬다. SWE.4 BP2, SWE.5 BP3, SWE.6 BP2는 릴리스에 적절한 회귀 검증 선정 기록을 다루며 VAL.1 BP2~3은 제품 용도와 관련된 재타당성확인 및 결과 평가를 다룬다. 출처: https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf

| 실무 질문 | 우리 프로젝트가 남길 기록 [D101 제안] |
|---|---|
| 변경을 요청했는가? | change_id, initiator, reason, intended_use, scope |
| 무엇이 영향을 받을까? | 후보 목록, 영향의 이유, 의존 변경, 확인 불가 부분, 담당자 |
| 변경해도 되는가? | 해당 범위를 승인한 사람 또는 역할, 승인 대상 manifest, 판정 계약 |
| 무엇을 시험하는가? | release_scope, selection_rule, mandatory set, 검증 방법 및 pass/fail 조건 |
| 왜 나머지를 실행하지 않는가? | 검증된 동등성의 대상·버전·한계 또는 후속 전수 실행 일정 |
| 실행하고 확인했는가? | 테스트 실행 결과와 원자료, 관계 재확인, 새로운 발견 및 조치 |
| 종료·배포해도 되는가? | 잔여 실패·unknown·예외, 승인권자, 배포 manifest |

여기서 시험 대상 선정 기준을 문서화했다는 사실이 시험을 올바르게 선택했다는 보증이 되지 않는다. 충분한 범위를 검증했다는 논거가 별도로 필요하다. D101에서는 선정 알고리즘의 성능 감사가 그 역할을 담당하도록 한다.

### 2.3 FDA CSA: 위험에 맞는 증거 강도와 최소 기록

[규제 지침] FDA 2026 CSA §IV.A는 제조/QMS 소프트웨어를 개별 feature/function/operation의 의도한 용도로 나누고 위험에 맞는 assurance를 권고한다. 높은 공정 위험은 더 엄격한 활동을 고려하되 스크립트 시험을 모든 경우 강제하지는 않는다. 낮은 위험도 자동으로 무검증이라는 뜻이 아니다. §IV.A(6)은 용도, 위험분석, 시험 내용, 발견된 문제, 용도에 대한 적합성 결론과 필요한 책임·날짜 등 객관적 기록을 중시한다. 출처: https://www.fda.gov/media/188844/download (2026-02-03, 비구속 가이드, §IV.A)

[D101 제안] 이에 대응해 위험 레이블을 세 종류로 둔다. H: 중요한 비용 장부/법규/물리 검증/보안/배포 계약을 바꾸는 산출물; M: 일반 기능 및 인터페이스; L: 표시·레이아웃 등 위험이 제한적이라는 증거가 있는 변경. 이는 FDA의 법적 분류를 그대로 가져온 것이 아닌 프로젝트 내부 예시다. 실제 위험 분류는 사용 목적 및 실패 영향으로 결정하며 저위험이라는 가정에 근거가 없으면 U(unknown)로 남긴다. 숫자 risk score의 강제 임계치: not found.

실무적으로 중요한 질문은 “문서량이 얼마나 많은가?”가 아니라 “그 변경의 용도와 위험에 대해 결론을 재현하는 데 필요한 객관적 증거가 남았는가?”다. 위험 기반 선정의 근거: https://www.fda.gov/media/188844/download

## 3. (b) 실제 벤더의 구현을 분해해 가져오기

### 3.1 ALM: 링크 자체를 버전별로 재검토한다

IBM DOORS classic 9.7.2의 suspect links는 연결된 객체가 변경되면 검토 표시를 제공한다. 변경 날짜에 영향을 주도록 설정한 속성이 대상이라는 조건이 있다. 변경 이력 화면은 해당 객체 ID, 변경 횟수, 속성, 시각을 보여준다. 기준선에 포함된 이력의 일부를 현재 화면에서 표시하지 못할 수 있다. 출처: https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors/9.7.2?topic=data-suspect-links-changed-objects ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors/9.7.2?topic=objects-displaying-information-about-suspect-links

IBM ELM 7.1.0은 link validity와 artifact validity summary를 구분한다. 7.0.0 이후 DOORS Next의 기존 suspicion profiles가 지원되지 않는다는 판본 차이, 7.0.3부터 지정 속성에 의한 유효성 변경이라는 규칙도 문서에 명시된다. 컨테이너(예: 모듈 자체) 사이의 관계는 이 기능의 지원 대상이 아닌 경우가 있다. 출처: https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=requirements-analyzing-impact-change

Jama Connect도 관리자가 설정한 필드의 상류 변경을 감지하고, 영향을 확인하거나 수정한 뒤 의심 관계를 수동으로 해제할 수 있다. 사용자 가이드에는 개별 및 일괄 해제가 있다. 출처: https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html

[D101 제안] 다음처럼 관계의 의미를 버전별 검토 대상에 저장한다.

$$
k_r(B)=H(id_u,id_v,\tau_r,h_\tau(m_u(B)),h_\tau(m_v(B)),p_r)
$$

- r=(u,v,τ_r): 관계, u/v는 논리 산출물 ID, τ_r는 관계 종류.
- m_a(B): B에서 관계에 중요한 속성의 canonical representation. h_τ는 해당 관계 유형의 명시적인 내용 정규화 및 해시. H는 전체 튜플의 결정적 해시.
- p_r: 관계 검토 규칙·적용 구성의 식별자. k_r는 단위 없는 식별자.
- V_r(k)∈{valid, invalid, suspect, inaccessible}: 그 관계 버전의 검토 상태. k가 바뀌어 동일한 적용 범위를 입증하지 못하면 suspect로 올린다.

이 방식은 IBM의 두 버전 내용과 관계 타입을 검토하는 구조에서 착안했다. 단, 원래 IBM 제품의 내부 해시 알고리즘이라고 주장하지 않는다. 사람이 무관하다고 판정한 속성만 정규화에서 제외한다. 미확인 속성을 잘못 제외하면 잘못된 재사용이 생긴다. 출처: https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity

새 링크가 없다는 사실, 잘못된 타입의 링크, 서로 잘못 연결된 테스트를 유효성 점검만으로 검출한다고 가정하지 않는다. IBM 문서도 이를 관계의 유효성 범위에서 제외한다. 따라서 관계 감사에는 (i) 필요한 관계가 존재하는가, (ii) 정확한 타입인가, (iii) 연결 양쪽의 내용이 정합하는가, (iv) 실제 실행 근거가 있는가를 따로 체크한다. 동일 출처: https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity

### 3.2 전이 영향: 경계와 두 종류의 그래프

[실무 구현] Nx v21 문서는 Git 변경과 프로젝트 의존 그래프에서 영향 프로젝트를 선택하며 lock file 변경을 기본적으로 전체 프로젝트 영향으로 간주한다. 최신 Nx 문서는 프로젝트 기반 모드와 더 작은 태스크 기반 모드를 설명한다. Gradle은 태스크의 선언된 입력·출력과 fingerprint를 비교하고 태스크 실행을 생략한다. 누락된 입력은 틀린 up-to-date 판정을 만들 수 있고 비결정적 작업은 별도 취급해야 한다.
출처: https://21.nx.dev/docs/features/ci-features/affected ; https://nx.dev/docs/features/ci-features/affected ; https://nx.dev/docs/reference/nx-json ; https://docs.gradle.org/current/userguide/incremental_builds.html

[D101 제안] 계산 그래프 G_exec(태스크·파일·도구·실행 결과)와 의미 그래프 G_sem(요구·설계·계약·결정·문서)를 별도 구축하고 논리 ID로 연결한다. 변경 영향 방향은 의존 대상에서 의존하는 산출물 방향으로 통일한다. 기존 보고서의 전이 폐쇄를 적용하되, 현장 구현에서 실제로 존재하는 과잉 선정과 생략 조건을 명시한다.

$$
G_c=(V,E_{exec}\cup E_{sem}\cup E_{cross}),\quad
A_c=\operatorname{Reach}_{G_c}(C_c)\cup C_c
$$

C_c는 변경된 노드 집합, A_c는 길이 0 이상 경로로 도달할 수 있는 영향 후보, E_cross는 두 그래프의 연결(예: 테스트 명세→실행 결과→검토 판단). 모두 ID 집합이다. 이전/후보 구성에서 삭제 또는 추가되는 간선을 보존하여 누락을 막고, 관계 타입·근거·출처를 path와 함께 보여준다.

$$
S_c=(A_c\cap U_c)\cup K_c\cup F_c
$$

F_c는 미지원 변경·그래프 불완전·의존성 미식별에 의한 확대 범위다. 전역 공통 설정이나 외부 실행 입력의 영향을 구분할 수 없으면 F_c=U_c로 둔다. 변경과 새 의존의 발견으로 G가 갱신되면 선택을 다시 계산한다. 관계가 단지 문서 유사도에 기반할 때에는 자동 생략 근거로 쓰지 않는다. D101 설계 근거: https://nx.dev/docs/features/ci-features/affected ; https://docs.gradle.org/current/userguide/incremental_builds.html ; https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops

### 3.3 실행 생략: 실제 제품의 검증 대상과 경계

| 제품/공식 문서(발행처) | 실무 기능 | 명시된 제약 및 운영 대책 |
|---|---|---|
| Microsoft Azure Pipelines, TIA/VSTest | 영향받는 기존 테스트, 새 테스트, 이전 실패 테스트를 포함; 주기적 전수 실행 | 해당 TIA 설명의 적용 대상은 단일 머신 managed .NET Framework 환경; multi-machine, data-driven, .NET Core 등은 미지원이라고 명시. 미지원 변경은 전수로 fallback. https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops |
| Datadog Test Impact Analysis | 과거 성공 테스트가 실행한 파일과 추적하도록 지정한 파일을 비교하여 생략 | 라이브러리 의존성·컴파일러 옵션·외부 서비스·데이터 파일을 자동 감지하지 못하는 경우가 있음; 전체 실행 브랜치, 추적 파일 및 unskippable 지정. https://docs.datadoghq.com/tests/test_impact_analysis/ ; https://docs.datadoghq.com/tests/test_impact_analysis/how_it_works/ ; https://docs.datadoghq.com/getting_started/test_impact_analysis/ |
| Gradle Develocity 2026.2, Predictive Test Selection | 과거 변화와 시험 결과를 이용하는 예측 방식; Conservative/Standard/Fast 프로파일, 후속 잔여 테스트 실행 | 모델 예측이 누락할 가능성 인정; 자료 부족이나 서버 문제 때 확대 실행; 일부만 실행한 성공 결과를 완전한 전체 테스트 캐시에 넣지 않음. https://docs.gradle.com/develocity/predictive-test-selection |
| Nx | Git diff→프로젝트/태스크 의존성→선택 실행, lockfile 기본 전체 영향 | 선언 또는 관측된 입력의 범위, 도구 버전, 제외 규칙 의존. https://21.nx.dev/docs/features/ci-features/affected ; https://nx.dev/docs/reference/nx-json |
| Gradle incremental build | 입력/출력 fingerprint와 작업 정의로 증분 생략 | 중요한 입력이 미등록되면 틀릴 수 있고 실행이 비결정적이면 up-to-date가 부적절. https://docs.gradle.org/current/userguide/incremental_builds.html |

[D101 제안] 시험 t의 이전 성공 기록 p를 현재 후보 B에 재사용하려면 다음 조건을 모두 요구한다.

$$
Reuse(t,p,B)=
[Result(p)=pass]\land [M_p(t)=M_B(t)]\land
[Complete(t,B)]\land[Scope_p(t)\supseteq Scope_B(t)]
\land[\neg Force(t,B)]
$$

M은 선언·관측된 시험 입력, 시험 오라클/설정, 도구, 의존 데이터, 실행환경, 필요한 외부 상태를 묶은 정규화 manifest다. Complete는 해당 용도에서 입력 포착이 충분한지에 대한 근거가 있는 불리언, Force는 새로운 시험·이전 실패·필수 위험·전수 재검사·알 수 없는 환경 등의 강제 플래그. Scope는 시험이 보장하는 주장 집합. 어느 항목이 unknown이면 Reuse=false 또는 pending으로 처리한다. 완전성 여부는 해시 일치만으로 결정하지 않는다.

재사용 사실과 재실행 사실을 구분한다. 동일한 시험에 이전 성공 결과를 적용할 때 결과 원장의 observed_at은 과거 실행 시각 그대로 두고 applicability_checked_at을 새로 기록한다. 새 pass 로그를 합성하면 안 된다. 이 규칙은 Datadog의 과거 성공 근거 재사용과 Gradle 입력 비교에서 유추한 D101 제안이다. 출처: https://docs.datadoghq.com/tests/test_impact_analysis/how_it_works/ ; https://docs.gradle.org/current/userguide/incremental_builds.html

### 3.4 승인·결정도 검사 대상이다

[실무 구현] GitLab의 MR 승인 설정은 승인 뒤 변경을 받으면 기본적으로 승인을 제거하며, git patch-id를 사용해 일부 rebase나 merge에서 더 정밀하게 재승인 여부를 처리한다. 자동 승인에서 커밋 처리와 승인 사이 시점 경쟁도 고려하도록 문서화한다. 출처: https://docs.gitlab.com/user/project/merge_requests/approvals/settings/

[실무 구현] GitLab의 감사 이벤트는 역할 기반 접근과 이벤트 기록을 제공한다. 보존 정책을 별도 수립하고 독립적 변경 불가 저장소로 내보내는 방안도 보안 운영 문서에서 다룬다. 감사 이벤트의 존재는 당시 판단의 실질적인 이유까지 완전히 기록했다는 보증이 아니다. 출처: https://docs.gitlab.com/user/compliance/audit_events/ ; https://docs.gitlab.com/security/detecting_security_incidents/

[D101 제안] 두 단계의 결정을 서로 대체하지 않는다.

- 승인 키 a=(decision ID, B, diff scope, required evidence set, policy revision, reviewer role).
- 동일한 patch-id나 코드 해시는 보조 증거일 뿐, 다른 의존환경, 요구사항 변경, 배포 범위 변화가 있으면 기존 승인을 자동 승계하지 않는다.
- 자동 생성 에이전트가 승인 문장을 작성했더라도 실제 권한자의 승인 이벤트와 구별한다.
- 승인 취소·대체·새 승인·보류는 각각 독립 사건이며 과거 승인 기록은 덮어쓰지 않는다.

감사 시 d의 핵심 필드 집합 Q_d={선택, 대안(기록된 경우), 판단 이유, 적용 범위, 결론, 승인 주체, 원출처와 버전}을 고정한다. 각 필드 q에 대해 원래 기록 또는 당시 자료로 뒷받침되는지 검토한다.

$$
Recovery(d)=\frac{\sum_{q\in Q_d}1[\text{원출처로 확인된 }q]}{|Q_d|}
$$

단위는 필드 비율(0~1), 분모는 사전에 요구된 필드 수. 필드가 확인되지 않으면 not found, 자료에서 나중에 추론한 것은 inferred로 별도 표기한다. 동시에 잘못 복원한 필드 수를 기록한다. 과거 결정 당시 올바른 이유와 현재 적용 가능성은 별도 판정이다. 벤더 근거: https://docs.gitlab.com/user/project/merge_requests/approvals/settings/ ; https://docs.gitlab.com/user/compliance/audit_events/ ; https://www.fda.gov/media/188844/download

### 3.5 운영 정책: 선별한 것과 아직 하지 않은 것을 구분

[D101 제안] 사전 검토(pre-merge)는 우선순위가 높은 재검증을 먼저 실행한다. 릴리스 이전에는 미검증 잔여 집합 R_c=U_c−V_c(여기서 V_c는 현재 기준선에 실제 실행 또는 정당화된 승계로 검증된 적격 산출물 집합)을 확인한다. 단순히 선정에서 제외된 S_c의 여집합과 검증 완료된 V_c의 여집합은 다르다.

배포를 차단하는 조건의 예:
$$
Block_c=1[(K_c\setminus V_c)\ne\varnothing
\ \lor\ \exists a\in U_c:\operatorname{unresolvedCritical}(a)]
$$

Block은 0/1 정책 상태이며 unresolvedCritical은 필수 위험에 대한 미해결 불합격 또는 확인되지 않은 적용성이다. 위험 정책은 프로젝트 책임자가 별도로 정한다. 후속 전체 시험 또는 동등성 확인이 완료되지 않았다면 “검증 완료”가 아니라 “선별 단계 통과”라고 표시한다. Develocity의 relevant/remaining 구분과 VDA 릴리스 범위 원칙을 근거로 한 제안: https://docs.gradle.com/develocity/predictive-test-selection ; https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf

## 4. (c) 실무 수치: 무엇의 숫자인지부터 분리

### 4.1 실제 문서의 설정·관측값

| 출처, 연도, 발행처 | 수치 | 정확한 단위/분모 및 성격 | 우리 적용 조건 |
|---|---|---|---|
| Microsoft, VSTest@2/@3 사용자 문서(수시 갱신) | 기본 50 | 영향 테스트 모드에서 모든 테스트를 다시 수행하도록 하는 빌드 수의 설정 기본값; 추천 재검증 기간이 아님. https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/vstest-v2?view=azure-pipelines ; https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/vstest-v3?view=azure-pipelines | 50은 기본 설정 비교점으로만 사용; 변경 위험과 배포 빈도에 따라 별도 정함 |
| Datadog, TIA troubleshooting/limits | 과거 1개월, 커밋 후 1주, 최근 최대 100 커밋 | 테스트 커버리지와 이력의 고려 범위, 커버리지 수집 시점 및 분석 규모 제한; 전체 증거 TTL이 아님. https://docs.datadoghq.com/tests/test_impact_analysis/troubleshooting/?lang_pref=en | 오래된/얕은 이력에서는 재실행이 늘 수 있음; D101에 동일 기간을 강제하지 않음 |
| Datadog, TIA scale/accuracy limits | 5,000 파일 초과 변경 커밋; 16,000 파일 초과 커버 테스트/스위트; 약 0.04% | 전자는 파일/커밋, 다음은 파일/테스트 또는 스위트, 마지막은 Bloom filter의 문서상 위양성률; 불필요한 실행 쪽이지 영향 테스트 누락률이 아님. https://docs.datadoghq.com/tests/test_impact_analysis/ | 자료구조 성능과 검증 누락 안전성을 혼동하지 않음 |
| Andrey Marchenko, Gillian McGarvey(2024-11-01), Datadog Engineering, How we built a Ruby library that saves 50% in testing time | 초기 측정 방식 약 200% 오버헤드(최악 사례 최대 400%), 개선 중 약 60~80%, 최종 중앙값 25%(최악 사례 최대 70%); 시도한 방법 대비 약 5~10배 개선이라고 보고 | Ruby 계측 성능 오버헤드; 제목의 50%는 테스트 시간 절감 주장이나 공개 글에는 공통 표본수·독립 평가 분포·개별 시간 원자료가 명확히 제시되지 않음. https://www.datadoghq.com/blog/engineering/ruby-test-impact-analysis/ | Ruby 단일 프로세스 계측·특정 구현에 한함; 사람 검토시간 수치 아님 |
| Gradle Develocity, 2026.2 매뉴얼 | 14일 미만 | 코드 및 의존성 변경 이력이 충분하지 않으면 예측 미수행하는 제품 기준. https://docs.gradle.com/develocity/predictive-test-selection | 초기 도입 시 이력 부족을 unknown 또는 전수 실행으로 처리 |
| Mozilla Firefox Source Docs, Understanding Treeherder Results(수시 갱신) | 작업 실패 3~10% 정도, 실패 경로 10회 반복 확인, 전체 재실행 15~90분 | 실패 작업/실행 작업 비율(운영 지침의 통상 범위, 표본기간·N not found); confirm failure 반복 횟수; retrigger 작업당 경과시간. https://firefox-source-docs.mozilla.org/testing/treeherder-try/index.html | 간헐·인프라 실패 확인에 참고; D101 영향 누락률·사람 시간과는 다름 |
| VDA Working Group 13(2026), Automotive SPICE 4.1 Table 6 | N 0~15%, P >15~50%, L >50~85%, F >85~100% | 평가 프로세스 속성 달성 정도를 표현하는 서열 등급; 단순한 테스트 통과수/테스트 수가 아님. https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf | F 등급의 경계 85%를 안전한 영향 재현율 기준으로 사용할 수 없음 |

표의 숫자 유형은 서로 달라 통합 평균·메타분석의 대상으로 삼지 않는다. 특히 제품의 설정값을 업계 평균 또는 법적 요구라고 부르지 않는다. 벤더 기술 사례의 독립적인 고객 전체 원자료와 실제 사람·분/변경 비교, 영향받는 전체 개발 산출물의 ground truth 및 누락률: not found. 이 프로젝트에 직접 전이할 수 있는 보편적 수치 범위도 not found.

### 4.2 계측 원가를 포함한 시간 모델

[D101 제안] Datadog의 Ruby 계측 사례가 보여 주는 실무 문제는 의존성을 수집하는 데도 비용이 든다는 것이다. 출처: https://www.datadoghq.com/blog/engineering/ruby-test-impact-analysis/

전수 실행 총 CPU 시간 C_all[CPU·분/변경]을 기준으로, 선택 실행 시간을 C_sel, 계측 상대 오버헤드를 g, 선택/조회·추가 준비의 CPU 비용 a, 잔여 재실행 비용 r로 둘 때:

$$
C_{practice}=(1+g)C_{sel}+a+r,\qquad
Gain_{CPU}=1-\frac{C_{practice}}{C_{all}}.
$$

g는 실행 중인 선택 시험에 적용되는 오버헤드 비율, a/r은 CPU·분/변경. 단일 프로세스 실행과 다중 머신 병렬의 wall-clock은 별도 계측한다. 예시로 g=0.25, a=r=0을 가정하면 손익분기는 C_sel/C_all<0.8이다. 즉 실행량이 약 20% 이상 감소해야 CPU 절감이 생긴다는 단순화된 계산이다. 25%는 Ruby 사례의 중앙값을 예시 입력으로 쓴 것이고 D101 계측값이나 실제 CPU 절감률이 아니다. 실제 r, a 및 가중 평균 오버헤드 측정은 not found.

서로 다른 시간의 비교:
$$
Gain_H=1-\frac{\sum_c H_{practice,c}}{\sum_c H_{baseline,c}},\quad
Gain_L=1-\frac{\sum_c L_{practice,c}}{\sum_c L_{baseline,c}}
$$

H는 사람 능동 검토·정리·수정·감사 시간(사람·분/변경), L은 변경 고정부터 판정까지의 경과분/변경이다. 분모 0은 NA. 병렬화가 L을 줄여도 H나 CPU가 줄었다고 말하지 않는다. Develocity는 실패 테스트/실패 태스크 예측 및 선택 시간 절감 지표를 따로 표시하는 시뮬레이터를 제공한다. 출처: https://docs.gradle.com/develocity/predictive-test-selection

### 4.3 현장과 학계 방법의 간극

| 쟁점 | 현장 문서에서 확인된 현상 | D101 적용 |
|---|---|---|
| 의존성의 완전성 | Gradle의 미선언 입력, Datadog의 외부 서비스·데이터 등 자동 포착 한계 | graph closure의 수학적 완전성과 실제 그래프의 완전성을 구별 |
| 최적 선택 | Develocity 선택 프로파일은 효율·포괄성 상충을 명시하고 남은 테스트를 뒤에서 수행 | 우선순위 선정과 영구 생략은 다른 기능 |
| 관계 의미 | IBM의 상태는 이미 존재하는 관계의 내용 정합성; 누락 링크 탐색과 다름 | 그래프 링크 자체에 대한 샘플 감사를 실시 |
| 실패 정답 | Mozilla CI에서 간헐 실패와 실제 회귀의 구분을 위해 반복 확인 | 단순 CI 실패를 영향 정답 전체로 놓지 않음 |
| 사람 판단 | GitLab은 승인 재설정·감사 이벤트를 제공하지만 논증의 내용은 별도 기록해야 함 | 승인 이벤트, 근거 출처, 현재 적용 범위를 분리 |

출처: https://docs.gradle.org/current/userguide/incremental_builds.html ; https://docs.datadoghq.com/tests/test_impact_analysis/ ; https://docs.gradle.com/develocity/predictive-test-selection ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity ; https://firefox-source-docs.mozilla.org/testing/treeherder-try/index.html ; https://docs.gitlab.com/user/project/merge_requests/approvals/settings/

[논쟁/한계] 코드 커버리지 기반 결정론적 방법이라는 벤더의 표현은 관측된 입력 범위 안에서 이해해야 한다. Datadog 엔지니어링 글 자체가 Ruby의 코드 없는 상속 클래스 및 외부 파일과 프로세스에서 발생한 한계와 보완책을 설명한다. 일반 산출물에 대한 무누락 증명은 not found. 출처: https://www.datadoghq.com/blog/engineering/ruby-test-impact-analysis/

## 5. (d) 공개 검증 자료와 실제 보류 사례

### 5.1 기존 보고서에 없던 현장 자료

| 자료 | 공개로 확인 가능한 내용과 사용 방식 | 접근 조건/제약 |
|---|---|---|
| CPython의 이슈·PR·commit·Actions | 버그/요구 변경, 실제 코드 및 테스트 patch, NEWS, 검토 토론, CI workflow 결과. https://github.com/python/cpython/issues/150750 ; https://github.com/python/cpython/pull/150779 ; https://github.com/python/cpython/actions/ | Python 코드·문서는 PSF License v2 등 적용; 포함된 다른 소프트웨어 별도 조건. https://docs.python.org/3/license.html ; 이슈·댓글·로그는 공개 접근 가능성과 재배포 라이선스를 구분. https://docs.github.com/en/site-policy/github-terms/github-terms-of-service |
| CPython 3.14 백포트 및 후속 문서 이슈 | 동일 변경의 다른 릴리스 기준선, 과거 패치와 이후의 외부 관찰 비교 가능. https://github.com/python/cpython/pull/150921 ; https://github.com/python/cpython/issues/156743 ; https://github.com/python/cpython/pull/157784 | 후속 주장은 최종 확정 판정이 아님; CI 로그의 보존/재접근 및 개별 테스트 결과 전부는 not found. |
| Mozilla Firefox의 Try / Treeherder / Phabricator | 패치 검토의 Diff Detail에서 Try CI 작업 링크를 따라가며 결과·실패 및 재실행 작업을 구분할 수 있는 현장 운영 방식. https://firefox-source-docs.mozilla.org/tools/try/index.html ; https://firefox-source-docs.mozilla.org/testing/treeherder-try/index.html ; 공개 진입점 https://treeherder.mozilla.org/ ; https://bugzilla.mozilla.org/ ; https://phabricator.services.mozilla.com/ | 공개로 접근되는 이슈만 사용; 보안·제한 이슈, 만료 로그, 인프라 실패 제외/별도 처리. 코드에는 파일별 MPL 등 조건 적용. https://www.mozilla.org/en-US/MPL/ ; https://www.mozilla.org/en-US/MPL/license-policy/ ; 대규모 다운로드·원본 로그 재배포에 관한 단일 통합 데이터 라이선스 not found. 이번에는 개별 Mozilla 변경을 추가 추출하지 않았다. |
| Develocity PTS Simulator | 기존 전체 Build Scan을 기반으로 선별 결과를 비교할 수 있는 벤더 운영 도구. https://docs.gradle.com/develocity/predictive-test-selection | 제품 확장과 권한 필요, 내부 고객 이력은 공개 데이터가 아님. 원시 학습 자료 및 공개 D101 정답 집합 not found. |

CPython과 Mozilla는 정제된 영향 정답 벤치마크가 아니라 실제 공개 업무 기록을 제공한다. 비공개 저장소의 승인 기록이나 실제 작업자 스톱워치 자료를 대신하지 않는다. GitHub 공개 저장소 접근과 포괄적인 재배포 권한은 구분해야 한다. 출처: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository ; https://docs.github.com/en/site-policy/github-terms/github-terms-of-service

### 5.2 독립 보류 후보 H1 — CPython deque.index의 레이스 수정과 문서 영향

이 사례는 본 조사에서 기존 Django 예제를 피하기 위해 선택했다. 이미 후속 문제를 검색해서 선정한 사례이므로 진정한 무작위 블라인드 평가 결과라고 주장하지 않는다. 향후 실험에서 모든 그래프/규칙의 튜닝을 다른 사례로 끝내고 이 사례의 사후 정보를 격리한 뒤 재현한다. 추가로 아직 관측하지 않은 시간순 변경을 보류해야 일반화 주장에 더 적합하다.

| 시점/식별자 | 관측된 사실 | 원출처 URL |
|---|---|---|
| 2026-06-02, issue 150750 | free-threading 상황에서 deque.index의 길이 읽기와 동시 변경 사이 자료 경쟁이 보고됨 | https://github.com/python/cpython/issues/150750 |
| 2026-06-04, PR 150779 | 수정이 main에 병합; merge SHA d83d50b5b735cb58e175280d1c27d40c43d535b5. PR 작성자는 posixmodule.c의 오타 수정은 별개라고 설명 | https://github.com/python/cpython/pull/150779 ; https://github.com/python/cpython/commit/d83d50b5b735cb58e175280d1c27d40c43d535b5 |
| 2026-06-04, PR 150921 | 3.14 백포트가 병합. 반환된 base SHA 35ec25553e7ab13c7a3ad90a3ecd2bc27a8fcd5e; head d2756d4505c0125c795488814c1eab636cd2283e; merge 2d3d11c14d0eca6da0addb9aed5a327682f582a8 | https://github.com/python/cpython/pull/150921 ; https://github.com/python/cpython/commit/2d3d11c14d0eca6da0addb9aed5a327682f582a8 |
| PR head의 CI | GitHub connector 조회에서 PR 관련 실행 5개 모두 completed/success로 반환: Check labels 3, Lint 1, Tests 1. Tests 실행 26954984638의 반환 작업 30개 모두 success; 생성 파일 체크, sanitizer, free-threading, ABI 체크 등 포함. 이는 반환된 메타데이터 기준 | https://github.com/python/cpython/actions/runs/26954984638 ; https://api.github.com/repos/python/cpython/actions/runs/26954984638/jobs ; https://github.com/python/cpython/pull/150921 |
| 2026-08-31, issue 156743 | 경계 인수의 __index__가 deque를 변경하는 경우 동작이 달라지며 NEWS 및 테스트가 이를 설명하지 않는다는 사용자의 재현 보고. 작성자가 AI 도움을 명시함. | https://github.com/python/cpython/issues/156743 |
| 2026-09-19, PR 157784 | 문서 보완 제안; 최초 변경판을 3.14.7이 아니라 3.14.6으로 정정하는 근거를 제시. 조사에서 open 상태로 반환됨. 리뷰에는 문서화 여부 이견이 존재 | https://github.com/python/cpython/pull/157784 ; https://github.com/python/cpython/pull/157784#issuecomment-5743891897 ; https://github.com/python/cpython/pull/157784#issuecomment-5748444078 |

정확히 어떤 내부 리뷰가 승인 근거를 형성했는지, 각 실행에서 모든 관련 테스트가 실제로 실행됐는지, 소요된 능동 사람 시간은 not found. CI 작업 성공은 workflow/job conclusion의 관측이며 개별 assertion의 전부 또는 문서 적합성 증명이 아니다.

백포트의 실제 변경 파일 6개(커넥터에서 patch 확인):
| 파일 | 변경 내용의 해석 |
|---|---|
| Modules/_collectionsmodule.c | stop 기본값 및 구현 내 길이 스냅샷 위치 조정 |
| Modules/clinic/_collectionsmodule.c.h | 생성된 Argument Clinic wrapper의 기본값 동기화 |
| Lib/test/test_deque.py | stop 인수 관련 검증 사례 추가 |
| Lib/test/test_free_threading/test_collections.py | 동시 변경/검색 회귀 테스트 추가 |
| Misc/NEWS.d/next/Library/2026-06-02-14-21-46.gh-issue-150750.SVS2o0.rst | 레이스 수정 릴리스 뉴스 기록 |
| Modules/posixmodule.c | PR 설명상 별도 오타 수정 및 관련 생성 표식 변화 |

출처: https://github.com/python/cpython/pull/150921/files ; https://github.com/python/cpython/pull/150779

후속 이슈에서 중요한 점은 “모든 변경 파일의 검증을 했다”와 “공개 API 의미 및 릴리스 설명의 모든 영향을 검사했다”가 다르다는 것이다. 문서 내용이 실제로 틀렸다는 최종 합의는 없다. 문서의 영향 검토 필요성은 정답 후보로 분류하되, 문서 수정 의무를 gold로 강제하지 않는다. 후속 PR 작성자는 3.14.6에서도 재현된다고 설명하며 최초 문제 제기의 버전 구분을 정정했다. 조사자가 해당 바이너리에서 별도로 확인한 것은 아니다. 출처: https://github.com/python/cpython/issues/156743 ; https://github.com/python/cpython/pull/157784

### 5.3 재현 자료 저장 명세

아래는 검증자에게 제공할 manifest의 제안 형식이다. 소스 URL 및 SHA를 그대로 기록하되, PR의 base_sha가 사후 조회로 달라질 수 있으므로 실제 merge parent와 원 CI 기준선 일치도 확인한다.

~~~yaml
case_id: H1-cpython-deque-314
repository: https://github.com/python/cpython
issue: https://github.com/python/cpython/issues/150750
candidate_pr: https://github.com/python/cpython/pull/150921
observed_pr_base: 35ec25553e7ab13c7a3ad90a3ecd2bc27a8fcd5e
candidate_head: d2756d4505c0125c795488814c1eab636cd2283e
merge: 2d3d11c14d0eca6da0addb9aed5a327682f582a8
candidate_diff: https://github.com/python/cpython/pull/150921/files
test_workflow: https://github.com/python/cpython/actions/runs/26954984638
source_license: https://docs.python.org/3/license.html
holdout_labels_only:
  - https://github.com/python/cpython/issues/156743
  - https://github.com/python/cpython/pull/157784
review_clock: not found
~~~

[D101 제안] 두 사후 URL은 gold 작성자에게만 제공하고 선정 에이전트의 검색 범위에서 차단한다. PR 본문이 사후에 편집된 경우 당시 시점 재구성이 가능한지 확인한다. 불가능하면 누출 없는 비교의 대상에서 제외하거나 별도 불확실 표본으로 보고한다. 한 에이전트가 조사 과정에서 이미 본 사례는 다른 실행 환경 및 독립 검토자로 다시 평가한다.

## 6. (e) 재현 가능한 비교 — 링크 유효성만 쓰는 기준군과 전이+실행+감사를 쓰는 방법

### 6.1 비교군과 정답

기존 보고서가 전수·직접·전이 그래프를 이미 비교하므로 이번에는 실제 현장 운영의 차이를 추가한다. 다음 비교군은 벤더 제품을 그대로 실행한 것이 아니라 각각 공개 문서의 핵심 동작을 모방하는 D101 실험 정의다.

| 팔 | 적용 방법 | 자동 생략 범위 |
|---|---|---|
| B0 (전수 기준군) | U 전체의 검증 및 관계·결정·게시 검토 | 없음 |
| B1 (현행 실무 기준군) | 실제 팀의 변경요청 처리와 직접/수동 의심 관계 점검 | 기존 운영과 동일, 별도 규칙 명세 |
| B2 (CI 한정) | 선언 입력/커버리지에 따른 실행 영향 선정만; 문서·결정은 기존 방식 | 코드·시험 범위 |
| P1 (제안) | typed transitive closure + 링크 유효성 + 필수 범위 + fallback + 결정·게시 검사 | 증거 확인으로 안전성이 입증된 범위 |
| P2 (선택적 실험) | P1에 검증된 동등성 생략 및 잔여 검사 도입 | 조기 피드백 단계의 생략; 최종 승인과 구분 |

B1의 실무 설계 근거: https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html ; B2: https://docs.datadoghq.com/tests/test_impact_analysis/ ; P1/P2: https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf ; https://nx.dev/docs/features/ci-features/affected ; https://docs.gradle.com/develocity/predictive-test-selection

정답 I*_c는 전수 검토 및 독립 판정으로 “새 기준선에서 기존 적합성 승계를 확인하려면 추가 검사 또는 조치가 필요했던 산출물”로 정의한다. 파일이 수정되었는지 여부, 실제 기능 결함, 검토 필요성은 서로 다르다. 선택 대상 S_c는 검토/실행/재승인 등이 계획된 산출물의 중복 제거 ID 집합이다. 실제 후속 발견은 양성 단서지만 전체 gold가 아니다. 우선 두 독립 평가자가 관련 규칙에 따라 판단하고 이견을 합의/중재하되 미해결은 unknown으로 남긴다(두 명은 제안, 규격 요구 수 아님).

H1에서 독립 검토 후보는 (a) 동시성 요구, (b) 구현, (c) 생성 wrapper, (d) 일반 인수 테스트, (e) free-threading 테스트, (f) 기존 결과의 적용 범위, (g) NEWS/공개 API 설명, (h) 3.14 릴리스 판단이다. 사후 이슈가 주장하는 동작은 재현 가능성이 확인되는 별도 양성 단서다. posixmodule.c의 오타는 별개의 변경으로 표기하고 생성 결과 및 해당 부분의 영향만 확인한다. 변경 목록이 포함한다는 이유만으로 모든 의미상 영향이 동일하지 않다.

### 6.2 정답과 측정의 수식

$$
FN_{m,c}=|I_c^*\setminus S_{m,c}|,\quad
FP_{m,c}=|S_{m,c}\setminus I_c^*|,\quad
Recall_{m,c}=\frac{|I_c^*\cap S_{m,c}|}{|I_c^*|}.
$$

m은 비교군, c는 변경; FN/FP는 개/변경, Recall은 영향 산출물 비율. 적격 gold 분모가 0이면 NA. 중요한 영향 누락은 FN_critical=|(I*∩K)−S|로 별도 측정한다. 선정과 실제 수행을 구분하기 위해 S를 V(현재 검증 완료 집합)로 교체한 누락도 보고한다. 미검토 unknown을 음성으로 두지 않는다.

$$
H_{m,c}=\sum_{j\in reviewers}\left(h^{triage}_{j,c}+h^{verify}_{j,c}+h^{repair}_{j,c}+h^{audit}_{j,c}\right)+h^{amort}_{m,c}.
$$

시간은 사람·분/변경, j는 실제 참여자. 선택 이유 확인, 의존성 보완, 재판정, 누락 수습, 감사 및 그래프 유지의 변경별 배부 시간 포함. 중첩되는 작업은 중복 집계하지 않으며 CI 대기는 별도 L로 표시한다. 에이전트 실행시간·토큰·비용도 별도 열에 기록한다. 과거 PR의 생성→병합 소요를 사람 검토시간이라고 바꾸지 않는다.

$$
\Delta FN_c=FN_{P1,c}-FN_{B1,c},\qquad
\Delta H_c=H_{P1,c}-H_{B1,c}.
$$

N개의 동일 변경을 짝 비교하여 평균 FN 차이[개/변경]와 H 차이[사람·분/변경], 중앙값·분위수·구간을 제시한다. 위험 집합 K는 선정 전에 고정한다. 관측 변경들 사이 관련성이 높으면 제품/릴리스 군집 단위로 재표집한다. 이는 D101 통계 제안으로 벤더가 이런 사람 시간 실험을 수행했다는 뜻이 아니다.

추가 감사 지표:

$$
FalseCurrent=\frac{|\{e\in E_{gold,invalid}:label(e)=current\}|}{|E_{gold,invalid}|}
$$

$$
UnknownRate=\frac{|\{a\in U_c:gold(a)=unknown\}|}{|U_c|},\qquad
UnsupportedDecision=\frac{\#\{\text{원출처 없는 확정 필드}\}}{\#\{\text{확정 출력 필드}\}}.
$$

모두 무차원, 분모 0은 NA. E_gold,invalid는 독립 확인된 현재 무효 증거 집합. UnknownRate는 정답의 불확실 정도이며 모르는 것을 제외해 높은 recall을 보이는 문제를 감시한다. UnsupportedDecision은 결정 복원에서 출처 없는 확정을 잡기 위한 지표이며, 복원률과 함께 보고한다.

### 6.3 보류 사례의 재현 절차

1. H1 이전의 다른 변경들로 관계 타입·fallback·시간 측정법을 동결한다. 예: CPython의 다른 모듈 및 Firefox 공개 자료를 훈련 후보로 삼되 실제 표본 선정 후 ID와 cutoff를 등록한다. H1과 같은 수정의 main/백포트는 동일 군집으로 분리하여 훈련/시험 양쪽에 넣지 않는다.
2. 고정한 공개 commit과 환경에서 B0/B1/B2/P1/P2를 각각 실행한다. 사후 정보·후속 PR의 문서 patch는 숨긴다. 각 방법이 선택한 산출물과 선택 이유를 먼저 저장한다.
3. gold 담당자가 전수 결과, API 계약, 원문의 변경 맥락, 사후 재현을 독립 점검한다. 관계/결정/게시 각각의 gold를 분리한다.
4. 이전과 후보의 CPython 실행 환경을 동일하게 만들고 일반·free-threaded 빌드를 각각 보존한다. 먼저 관련 기존/새 시험을 실행하고 전수 비교를 수행한다. 새 테스트가 이전 tree에 없으면 추가된 테스트 명세만 별도 평가용으로 적용하여 도입 전후를 비교한다. 새 테스트를 원래 과거 CI 결과로 취급하지 않는다.
5. 모든 팔의 실행 시간이 같은 환경에 기반하도록 캐시 정책·병렬도·재시도·실행 순서를 사전에 고정한다. 리뷰어는 각 팔의 순서를 균형화하거나 독립 배정해 이미 배운 정답을 다른 팔에 유출하지 않게 한다.
6. 문서 필요성의 논쟁은 복수 레이블로 남긴다. “동작 변경을 검사해야 하는가?”와 “문서를 실제로 개정해야 하는가?”를 별개 질문으로 두고, 결론 미합의는 not found 또는 disputed로 처리한다.

소스: https://github.com/python/cpython/pull/150921/files ; https://github.com/python/cpython/issues/156743 ; https://github.com/python/cpython/pull/157784 ; https://firefox-source-docs.mozilla.org/testing/treeherder-try/index.html

재현 명령 예시(실행하지 않은 계획; checkout에서 빌드 전제조건·CI 플랫폼을 확인할 것):

~~~bash
git clone https://github.com/python/cpython.git cpython-d101
cd cpython-d101
git show --no-patch --format='%H %P' 2d3d11c14d0eca6da0addb9aed5a327682f582a8
git diff --name-status 35ec25553e7ab13c7a3ad90a3ecd2bc27a8fcd5e d2756d4505c0125c795488814c1eab636cd2283e
git diff 2d3d11c14d0eca6da0addb9aed5a327682f582a8^ 2d3d11c14d0eca6da0addb9aed5a327682f582a8 -- Modules/_collectionsmodule.c Modules/clinic/_collectionsmodule.c.h Lib/test/test_deque.py Lib/test/test_free_threading/test_collections.py
git worktree add --detach ../d101-before 2d3d11c14d0eca6da0addb9aed5a327682f582a8^
git worktree add --detach ../d101-after 2d3d11c14d0eca6da0addb9aed5a327682f582a8
# 각 tree에서 별도 일반 빌드와 free-threaded 빌드, 실행환경 manifest 저장.
# 빌드한 인터프리터로 각각 실행(해당 tree에서 테스트 이름/설정 확인):
# ./python -m test test_deque test_free_threading
# ./python -m test
~~~

추가 관찰용으로 후속 이슈의 핵심을 재현하는 작은 스크립트(원 재현 아이디어는 issue 156743, 아래는 별도 작성한 관측 코드):

~~~python
from collections import deque
import sys

d = deque([1, 2, 3])

class Bound:
    def __index__(self):
        d.extend([2, 2, 2])
        return -1

print(sys.version)
try:
    print("result:", d.index(2, Bound()))
except ValueError:
    print("result: ValueError")
print("after:", list(d))
~~~

PR 157784의 보고에 따르면 v3.14.5 이전과 v3.14.6 이후에 다른 결과가 관측된다. 실제 H1 merge-parent와 merge 비교 및 free-threaded 빌드의 결과는 직접 재실행해야 하며 본 조사 실행 결과: not found. 위 코드가 이전 동작을 규범상 요구한다는 뜻은 아니다. 출처: https://github.com/python/cpython/issues/156743 ; https://github.com/python/cpython/pull/157784

### 6.4 현장형 비교의 최소 산술 예시(가상, 실측 아님)

다음은 보고 양식 및 판정 오류를 보여 주는 예시이며 CPython 자료에서 도출한 측정 결과가 아니다. U=10개, gold=6개, 그 중 중요 2개, 전수 검토 시간이 30 사람·분이라고 가정한다. B1이 직접 링크 4개를 검토하여 gold 중 4개를 찾았고 15 사람·분, P1은 7개를 검토하여 gold 6개를 찾았고 22 사람·분이라고 가정한다.

| 가상 방법 | 선정 개수 | FN 개/변경 | FP 개/변경 | recall | H 사람·분/변경 |
|---|---:|---:|---:|---:|---:|
| B0 | 10 | 0 | 4 | 100% | 30 |
| B1 | 4 | 2 | 0 | 66.7% | 15 |
| P1 | 7 | 0 | 1 | 100% | 22 |

P1은 전수 대비 8분(26.7%) 줄었지만 B1 대비 7분 더 걸리고 누락 2개를 줄인다. 따라서 “전수 대비 효율 개선”을 “현행 대비 검토시간 절감”으로 바꾸면 오류다. 만약 B1이 빼먹은 산출물이 중요 범위라면 시간만 비교해서 B1을 채택해서는 안 된다. 이 수치는 오직 위 가정의 산술 결과다.

### 6.5 실패하면 기각할 조건

| 반증 대상 | 관측 결과와 판정 |
|---|---|
| P1의 중요 영향 무누락 주장 | 독립 gold에서 중요 산출물 하나라도 잘못 생략 또는 current 선언하면 해당 자동 생략 규칙 기각 |
| 일반 영향 재검증 개선 주장 | 짝 비교에서 FN이 현행 B1보다 줄지 않거나 미해결 unknown을 제외해야만 개선되는 경우 미입증 |
| 시간 절감 주장 | 그래프 유지, 사람 재검토, 재시도 비용까지 포함해 현행 B1보다 H가 감소하지 않거나 불확실 구간이 개선을 입증하지 못하면 절감 주장 기각/보류 |
| 릴리스 게이트 | 아직 필요한 검사 또는 unresolvedCritical이 있는데도 최종 검증 완료로 선언하면 즉시 차단 |
| 동등성 생략 | 동일 manifest로 처리한 두 실행에서 의도한 범위의 적합성 결과가 달라지면 그 입력 모델의 재사용 규칙 기각 |
| 결정 복원 | 기록 없는 추론을 원래 승인자의 이유로 확정하거나, 원문에 반대되는 결정을 복원하면 자동 확정 기각 |
| 이력·CI 한계 | 원자료/시점/환경 재현 실패는 unknown 및 제외 사유 공개; 성공으로 집계하지 않음 |

[D101 제안] 위험 허용치 및 효율 목표는 승인자가 사전 판정 계약으로 결정한다. 자동 생략의 중요 누락 0건은 보수적 운영 제안이며 전체 산업 표준의 숫자 요구라는 주장이 아니다. H1은 이미 알려진 사례로 골랐으므로 추가적인 시간순 신규 보류 사례에서 성능이 재현되어야 한다. 실제 실험 팔별 수치·사람 검토시간과 통계 구간: not found.

## 7. 우리 프로젝트에서 우선 구현할 현장 기능

### 7.1 관리판 표시와 검토함

[D101 제안] 기존 설계도 판/개발 지식 원장에서 증거 현재성 전용 열을 만들고 변경된 칸과 연결된 모든 관계에 다음 질문을 보여준다.

- 왜 이 칸이 재판정 대기인가? (변경요청/영향 경로/간선 유형/대상 버전)
- 직전 승인 또는 결과의 내용은 무엇이었나? (과거 결론 및 출처 고정)
- 어떤 증거가 바뀌었거나 접근 불가능한가?
- 재실행, 동등성 확인, 재승인, 문서 검토 중 어떤 작업이 필요한가?
- 누가 어떤 근거로 표시를 해제했나? 어느 배포 범위에 효력이 있는가?

링크 유효성 및 변경 승인 근거: https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity ; https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html ; https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf

### 7.2 작업 종류별 운영 규칙

| 변경 예(프로젝트 적용 가정) | 자동 선별 | 반드시 사람 또는 독립 검사로 확인 |
|---|---|---|
| 물류 비용 장부 수식 변경 | 비용 계산, 기준 테스트, 실험 결과, 결정, 보고서의 영향 경로 탐색 | 판정 계약, 단위, 경계조건, 과거 실험의 재사용 범위 |
| 공통 물리 엔진의 물성치 변경 | 재료/모델/실험/보고서 연결; 공통 의존성이 불명확하면 범위 확대 | 물리 적합성, 외부 데이터 출처, 허용 오차, 적용 가능한 공정 |
| AMS 분석기 설정 변경 | 설정에 의존하는 데이터·대표 센서·순위·레버 관련 결과 | 동일 데이터와 환경인지, 결과와 결정 유효성 |
| UI 설명 수정 | 실제 관련 문구·스크린샷·게시물 중심 선택 | 원 기능·계약을 바꾼 것인지 여부 |
| 모델·도구·외부 데이터 변경 | 코드 diff가 없더라도 manifest 및 관련 경로 확인 | 동등성 근거가 없으면 기존 실행 증거·승인 승계 금지 |
| 검토 이후 diff 변경 | 이전 승인 범위와 현재 변경 범위 대조 | 필수 변경이나 불확실성의 재승인 |

이 예들은 실제 저장소의 내부 스키마나 운영 상태를 검증한 결과가 아닌 적용 제안이다. 근거 원리: https://docs.gradle.org/current/userguide/incremental_builds.html ; https://docs.gitlab.com/user/project/merge_requests/approvals/settings/ ; https://www.fda.gov/media/188844/download

### 7.3 도입 순서

1. 변경요청, 구성, 관계 유효성, 증거 현재성, 승인 이벤트를 구분해 기록한다. 운영 현행 B1의 시간 계측부터 시작한다.
2. 연결 누락 감사와 보수적 전이 선택을 shadow mode로 운용한다. 모든 실제 검증은 기존 정책대로 실행한다.
3. 변경 입력을 선언하고 선택 이유, 미포착 환경, fallback 및 중요 산출물의 적격 근거를 보여준다.
4. 동일 입력을 객관적으로 확인할 수 있는 실행 증거부터 선택적으로 재사용한다. 사람 판단의 자동 승계는 따로 검증한다.
5. 독립 보류 평가에서 누락·시간·출처 복원 계약을 만족하면 제한된 범위만 승격한다. 릴리스 전 잔여 검사를 보존한다.

이 순서는 IBM 관계 관리, Azure fallback, Develocity 후속 시험, VDA 승인·검증 범위에 근거한 프로젝트 제안이다. 출처: https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity ; https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops ; https://docs.gradle.com/develocity/predictive-test-selection ; https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf

## 8. 조사 범위와 미확인 사항

- 일반 조사 원문을 GitHub 플러그인으로 읽고 제목·URL 목록과 비교하여 중복을 피했다. 이번에는 Automotive SPICE 4.1, ISO/IEC의 공개 카탈로그, FDA CSA, IBM/Jama, Nx/Gradle, Azure, Datadog, Develocity, GitLab, Mozilla, CPython을 새 근거로 삼았다.
- Automotive SPICE 4.1 및 FDA 2026 원문의 웹 PDF 텍스트를 읽었고 해당 페이지의 이미지 확인을 시도했으나 캐시 오류로 페이지 스크린샷 확인이 실패했다. 전문의 텍스트에서 확인 가능한 부분만 사용했다. ISO/IEC 유료 전문의 세부 조항 및 직접적인 SEMI/VDI/ASTM/SAE 실증값은 not found.
- CPython의 이슈, PR metadata, 실제 파일 patch, PR workflow 및 작업 결과는 GitHub 커넥터로 확인했다. 전체 테스트 원 로그, 과거 사람 검토시간, 당시 결정 근거의 완전한 복원, 특정 CPython 버전의 독립 재현 실행은 하지 않았다/not found. 이후 문서 PR은 조사 당시 미결이며 문서 수정 의무에 관해 이견이 있다는 사실을 보존했다.
- 벤더의 수치는 각각 해당 구현의 설정, 관측, 성능 설명이다. 전 산업 평균이나 D101에서의 예상 효과로 합산하지 않았다. 평가자 수·위험 분류·보류 사례 및 판정 기준은 명시적 사용자 지시가 없는 부분의 제안이며 확정 규칙이 아니다.
- 실제 요구·코드·테스트·결정·게시물 전체를 아우르는 공개 gold와 사람·분/변경을 동시에 제공하는 자료: not found. 따라서 이 보고서는 검증 가능한 실무 근거와 실험 계약을 제공하지만 실제 D101의 효과 측정을 완료했다는 보고는 아니다.

## 9. 최종 권고–원출처 대응표: 이 시각이 바꾸는 것

| 권고 | 우리 프로젝트에서 바뀌는 것 | 출처 URL |
|---|---|---|
| P-R01 변경요청 단위·승인·종료 | 변경마다 영향 작업산출물·선정 이유·승인 범위와 릴리스 충분성 기록 | https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf ; https://www.iso.org/standard/10007 |
| P-R02 관계 유효성 별도 관리 | 변경된 칸, 관계 suspect, 실행 pass/fail, 결정 상태를 서로 분리 | https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity ; https://help.jamasoftware.com/en/manage-content/coverage-and-traceability/relationships/clear-suspect-links.html |
| P-R03 관계 누락·전이 의존성·공통 입력 감사 | 직접 링크 외 의존 산출물을 따라가고 lockfile/외부 데이터/미확인 환경에서 확대 | https://nx.dev/docs/features/ci-features/affected ; https://docs.gradle.org/current/userguide/incremental_builds.html ; https://docs.datadoghq.com/tests/test_impact_analysis/ |
| P-R04 fallback과 주기 재검사 | 선택 불가·이력 부족·필수 변경은 전수 또는 상위 범위 확인, 기본값을 규칙으로 오용하지 않음 | https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops ; https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/vstest-v3?view=azure-pipelines ; https://docs.gradle.com/develocity/predictive-test-selection |
| P-R05 위험·의도한 용도와 증거 강도 | 낮은 위험의 검토량은 줄일 수 있지만 중요 비용/물리/법규 검증은 계약과 근거로 별도 판단 | https://www.fda.gov/media/188844/download ; https://www.iso.org/standard/68390.html?browse=tc |
| P-R06 승인/결정 원장 | diff·환경·계약이 바뀌면 승인 재검토; 당시 승인 및 원문 보존 | https://docs.gitlab.com/user/project/merge_requests/approvals/settings/ ; https://docs.gitlab.com/user/compliance/audit_events/ ; https://docs.gitlab.com/security/detecting_security_incidents/ |
| P-R07 실제 계측비 포함 | 테스트 시간과 사람 검토시간 분리, 유지 비용 및 실패 재실행을 포함 | https://www.datadoghq.com/blog/engineering/ruby-test-impact-analysis/ ; https://firefox-source-docs.mozilla.org/testing/treeherder-try/index.html ; https://docs.gradle.com/develocity/predictive-test-selection |
| P-R08 잔여 검증 게이트 | 선별 단계 성공을 최종 릴리스 검증 완료로 표시하지 않음 | https://docs.gradle.com/develocity/predictive-test-selection ; https://www.vdachina.com.cn/upload/20260907/Automotive-SPICE-PAM-v41.pdf |
| P-R09 공개 반증 사례 추가 | CI 성공 뒤 API 의미 및 문서 검토가 다시 필요해질 수 있는 H1을 보류 검증에 추가하고 논쟁 라벨을 유지 | https://github.com/python/cpython/pull/150921 ; https://github.com/python/cpython/actions/runs/26954984638 ; https://github.com/python/cpython/issues/156743 ; https://github.com/python/cpython/pull/157784 |
| P-R10 별도 검토시간 실험 및 정답 감사 | 현행·전수·실행 한정·제안군의 짝 비교, 누락과 시간에 대한 기각 계약, 공개 자료의 접근 조건 준수 | https://docs.gradle.com/develocity/predictive-test-selection ; https://firefox-source-docs.mozilla.org/tools/try/index.html ; https://docs.python.org/3/license.html ; https://docs.github.com/en/site-policy/github-terms/github-terms-of-service |
