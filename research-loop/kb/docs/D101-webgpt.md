---
id: D101-webgpt
question_id: D101
domain: development-management
source: webgpt
title: 유지보수 변경에서 다시 검토할 개발 단계 고르기
origin: platform_all/factory_automation_mvp_web/claude/vcca-two-modes-design-20261127.md — 기존 제품에 초기 개발 흐름을 반복 실행
---
# D101 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D101 연구보고서 — 변경 후 개발 산출물의 선택적 재검증과 근거 유효성·결정 복원 감사

- 조사일: 2026-11-28
- 조사 방법: 일반 웹 검색, 논문 저자 공개본·출판사 초록·표준 제정기관·공개 데이터 원본 및 실제 변경 이력 교차 확인. 딥리서치 미사용.
- 대상: 요구사항, 구현, 설계, 테스트, 실행 결과, 검토 결정, 배포·게시 산출물을 연결하는 에이전트 보조 개발 프로젝트.
- 판정: **조건부 채택 — 영향 그래프의 전이 폐쇄와 버전 고정 근거 무효화를 우선 구현하고, 확률적 생략은 검증 이후 별도 승격한다.**
- 용어: 재검증은 기존 산출물의 적합성을 새로운 기준선에서 확인하는 작업이다. 본문에서 [확립]은 표준에 명시되었거나 가정 아래 증명된 원리, [실증]은 특정 실험·운영 사례의 관측 결과, [실무]는 공개 구현 또는 권장 절차, [제안]은 D101에서 설계한 규칙, [미확립]은 일반화가 확인되지 않은 주장이다. 수식 중 D101 표기는 저자의 원식을 그대로 옮겼다는 뜻이 아니라 해당 원리에 기초한 프로젝트용 조작적 정의다.

## 0. 요약과 채택 판단

선택적 재검증에 대한 가장 강한 증거는 소프트웨어 회귀 테스트 선택(RTS)과 증분 빌드에 있다. Rothermel·Harrold(1997, ACM TOSEM)는 일정한 조건을 만족하면 기존 테스트 중 변경된 프로그램의 결함을 드러낼 테스트를 누락하지 않는 선택법을 제시했다. Gligoric·Eloussi·Marinov(2015, ISSTA)의 Java/JUnit 실험에서는 32개 프로젝트 615개 리비전에서 전체 테스트 대비 종단간 시간 평균 32% 절감, 장시간 테스트 집합에서 54% 절감을 관측했다. 그러나 모든 개발 산출물에 동일한 성능 또는 안전성이 성립한다는 증거는 아니다.
출처: https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf ; https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf

요구사항 추적과 변경 평가에 대해서는 NASA의 SWE-053/SWE-080 및 NPR 7150.2D가 근거를 제공한다. W3C PROV는 출처·활동·버전·무효화 사건을 기록하고 모순을 점검하는 표준적 토대를 제공한다. Bazel은 변경된 입력의 역의존성 전이 폐쇄를 구해 증분 무효화하는 구체적인 공개 구현이다. GitHub도 검토된 diff가 바뀌었을 때 이전 승인을 무효화할 수 있는 규칙을 제공한다. 이들은 동일한 문제의 서로 다른 층을 다룬다.
출처: https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695435/SWE-053%2B-%2BManage%2BRequirements%2BChanges ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695459/SWE-080%2B-%2BTrack%2Band%2BEvaluate%2BChanges ; https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter5 ; https://www.w3.org/TR/prov-dm/ ; https://www.w3.org/TR/prov-constraints/ ; https://bazel.build/reference/skyframe ; https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets

따라서 D101에서는 다음 두 가지를 분리한다.

1. **현재 버전의 적합성 증거인가?** 변경으로 검증 범위가 달라졌다면 이전 증거의 현재 사용 자격을 보류한다.
2. **과거 결정이 어떤 출처로 뒷받침되었는가?** 과거 당시의 결정·증거는 변경 후에도 삭제하지 않는다. 출처 복원과 현재 적용 가능성을 각각 판정한다.

이 두 질문의 답은 달라질 수 있다. 과거에는 정당한 승인이었으나 지금은 재검증이 필요할 수 있다. 반대로 최신 버전에서 테스트를 통과했어도 과거 왜 그 설계를 선택했는지는 복원할 수 없을 수 있다. 이는 PROV의 버전별 이력 및 ADR의 결정 기록 원리를 적용한 D101 설계상의 구분이다.
출처: https://www.w3.org/TR/prov-dm/ ; https://www.w3.org/TR/prov-constraints/ ; https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions

**핵심 미발견 사항:** 요구사항·테스트·검토 결정·게시 산출물 전체의 독립적인 영향 정답 집합, 변경 직후의 근거 유효성, 실제 사람 검토 시간을 동시에 담은 공개 벤치마크는 not found. 에이전트 보조 개발에 특화된 전이 가능한 누락률/검토시간 절감률도 not found. 본 보고서는 관련 부분 데이터와 재현 실험 계약을 제공하되, 이를 실제 D101 성능 측정으로 표현하지 않는다.

## 1. (a) 조작적 정의, 관측 단위, 결정 시점의 정보

### 1.1 대상과 가정

[제안] 저장소 내 논리 식별자가 유지되는 산출물 집합을 관리한다고 가정한다. 파일뿐 아니라 요구사항 문단, API 계약, 테스트 케이스, 기준 결과, 승인, 실행 증거, 릴리스 manifest도 각기 독립된 식별자를 가질 수 있다. 논리 ID와 버전 ID를 분리한다. 외부 자료, 실행 환경, 도구, 모델·프롬프트의 변경은 명시적으로 입력으로 등록한다. 하나의 변경은 고정된 이전 기준선에서 고정된 후보 기준선으로의 전환이며, 여러 커밋을 하나의 검토 단위로 묶을 수 있으나 단위 정의는 실험 전 고정한다.

NASA NPR 7150.2D SWE-081은 관리 대상으로 소프트웨어 기록, 코드, 데이터, 도구, 모델, 스크립트 및 그 버전을 식별하도록 요구한다. 본 연구는 NASA 준수 인증을 주장하는 것이 아니라 이 형상관리 원리를 차용한다.
출처: https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter5

| 기호 | 조작적 의미 | 단위·형식 |
|---|---|---|
| c | 하나의 변경 사건, base와 candidate를 고정 | 변경 ID |
| b0(c), b1(c) | 변경 전·후 기준선 | Git SHA 또는 불변 manifest digest |
| t_c | 후보 변경을 고정하고 선택 여부를 결정하는 시점 | UTC 시간 |
| U_c | 해당 변경에 대해 평가해야 할 전체 적격 논리 산출물 | 중복 제거한 ID 집합 |
| C_c | 추가·수정·삭제·의존성 변화가 관측된 시작 산출물 | ID 집합 |
| G_c | t_c 당시 이용 가능한 의존·추적 그래프 | 정점·간선 |
| I_c* | 독립적인 판정 절차가 확정한 실제 재검증 필요 산출물 | U_c의 부분집합 |
| S_c | 방법이 재검증 대상으로 선택한 산출물 | U_c의 부분집합 |
| K_c | 안전·보안·계약 등 반드시 검증할 산출물 | U_c의 부분집합 |
| e | 특정 주장·검증 절차에 대한 관측된 증거 | 증거 ID와 불변 버전 |
| d | 검토 또는 설계의 기록된 결정 | 결정 ID와 버전 |

정의상 재검증 필요는 “파일이 바뀌었다”와 동치가 아니다. I_c*에 포함시키는 조건은 새 기준선에서 기존 적합성 판단·검증 범위·전제·결과·계약을 그대로 승계할 수 없거나, 이를 확정하기 위한 검사가 필요한 경우다. 테스트의 결과가 나중에 동일하더라도 영향을 받아 다시 검증해야 했다면 양성일 수 있다. 반대로 단지 문서가 참조되어 있다는 사실만으로 내용의 수정이 필요하다고 확정하지 않는다. 영향 가능, 실제 영향, 수정 필요를 서로 다른 라벨로 기록한다. 이는 NASA의 추적성 및 변경 영향 평가 원리를 산출물 단위로 구체화한 제안이다.
출처: https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695435/SWE-053%2B-%2BManage%2BRequirements%2BChanges ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695459/SWE-080%2B-%2BTrack%2Band%2BEvaluate%2BChanges

### 1.2 결정 시점과 누출 방지

[제안] 두 평가 시계를 구분한다.

| 단계 | 허용하는 정보 | 금지하는 정보 |
|---|---|---|
| 변경 영향 선택, t_c | 고정된 base/candidate diff, 변경 제안, 그 시점까지의 요구사항·ADR·테스트 이력, base에서 측정한 의존성, candidate의 정적 분석, 현재 환경 manifest | 그 후보를 나중에 검증한 결과, 후속 수정, 사후 리뷰, 최종 릴리스 결과, 정답 라벨 |
| 과거 결정 복원, t_a | 지정한 감사 기준시각까지 보존된 이슈·diff·리뷰·로그·증거, 각 출처 버전 | t_a 이후 자료 및 숨긴 결정 기록 정답 |
| 과거 시점 재구성, 별도 모드 | 원 결정 시각까지 존재했던 출처만 | 나중의 설명을 당시 근거로 소급 삽입 |

첫 단계는 후보 patch가 이미 보인다는 의미에서 버그 위치를 찾는 문제와 다르다. 최종 정답 patch를 현재 입력으로 허용하는 경우는 그 patch 자체를 검토할 때뿐이다. 아직 작성하지 않은 테스트나 미래 수정은 입력으로 제공하지 않는다. 공개 자료의 작성·편집 시점이 복원되지 않으면 “시점 미확인”으로 격리한다. GitHub의 브랜치 URL은 가변적이고 커밋 SHA를 사용한 URL은 특정 파일 버전을 가리킨다는 공식 설명이 이 고정 방법을 뒷받침한다.
출처: https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files

### 1.3 증거의 단위와 현재성

[제안] 하나의 증거 레코드는 최소 다음 필드를 포함한다.

| 필드 | 의미 |
|---|---|
| evidence_id, evidence_version | 논리 ID와 불변 버전 |
| claim_id, claim_scope | 입증하는 주장과 적용 범위 |
| subject_id, subject_digest | 검증 대상의 정확한 버전 |
| inputs[], input_digests[] | 요구사항·코드·테스트·데이터·설정 등 직접 입력 |
| procedure_digest, environment_digest | 검증 절차와 환경의 고정 식별자 |
| outcome, observed_at | pass/fail/inconclusive 등 실제 관측과 시각 |
| producer, reviewer, authority | 생성자·검토자·판정 권한 |
| source_uri, locator, content_digest | 원문 URL·구간·해시 |
| generation, supersession, applicability | 생성·대체·현재 적용성 |
| coverage_scope, missing_inputs | 검증 범위와 확인하지 못한 입력 |
| decision_rule_version | 판정 계약 버전 |

동일한 로그가 여러 주장을 지원한다면 증거 자체와 claim-evidence 관계를 분리한다. 예컨대 한 보고서가 물리적 정확성과 UI 렌더링을 모두 주장하는 경우 각 주장에 대해 해당 증거의 적용 범위를 따로 저장한다. W3C PROV의 entity/activity/agent 구조 및 SLSA Build Provenance의 subject, buildDefinition, resolvedDependencies, runDetails는 이러한 기록 구조에 참고할 수 있다. SLSA의 resolvedDependencies는 알려진 의존성을 기록하는 것이므로 필드가 존재한다는 이유만으로 의존성 완전성이 보증되지는 않는다.
출처: https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/build-provenance

## 2. (b) 방법론, 표준, 지배 방정식

### 2.1 관련 표준·원 논문·실무 구현

| 근거와 성격 | 직접 뒷받침하는 내용 | 뒷받침하지 않는 내용 |
|---|---|---|
| NASA, NPR 7150.2D, SWE-080/081 [확립: 적용 조직의 요구사항] | 변경 평가, 형상 항목·버전 식별 | 모든 프로젝트에서 특정 알고리즘이 최적이라는 주장 |
| NASA SWE-053, SWE-052 및 SWE-072 지침 [실무] | 요구사항 변경과 설계·구현·시험 추적 | 추적 링크만으로 정확성 보증 |
| W3C PROV-DM/PROV Constraints, 2013 Recommendation [확립] | 출처 표현, 사건 순서, 형식 일관성 | 출처 내용의 진실·현재 적용성 자동 보증 |
| ISO/IEC/IEEE 42010:2022 [확립: 표준 범위] | 아키텍처 기술의 구조와 표현 | 고정된 ADR 양식 또는 재검증 알고리즘 강제 |
| Rothermel & Harrold, 1997, ACM TOSEM [확립: 조건부 증명] | 기존 테스트에 대한 안전한 선택 | 미작성 테스트 또는 문서·결정 전체의 무누락 |
| Bazel Skyframe [실무 구현] | 역의존 전이 폐쇄, 무효화, 값 불변 시 가지치기 | 선언되지 않은 모든 관계의 발견 |
| SLSA v1.2 Build Provenance/Verifying Artifacts [실무 규격] | 빌드 출처와 기대값 확인 | 기능적 적합성 자동 증명 |
| Nygard, 2011, ADR [실무 제안] | 결정의 맥락·상태·결과를 짧게 보존 | ADR 작성만으로 올바른 의사결정 보장 |

각 행의 원문 URL:
- NASA: https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter5 ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695435/SWE-053%2B-%2BManage%2BRequirements%2BChanges ; https://swehb.nasa.gov/spaces/7150/pages/16450285/SWE-052%2B-%2BBidirectional%2BTraceability%2BBetween%2BHigher%2BLevel%2BRequirements%2Band%2BSoftware%2BRequirements ; https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604549/SWE-072%2B-%2BBidirectional%2BTraceability%2BBetween%2BSoftware%2BTest%2BProcedures%2Band%2BSoftware%2BRequirements
- W3C: https://www.w3.org/TR/prov-dm/ ; https://www.w3.org/TR/prov-constraints/
- ISO: https://www.iso.org/standard/74393.html ; https://standards.ieee.org/ieee/42010/6846/ (공개 범위 설명 확인; 2022판 전문 조항의 자유 접근·직접 확인: not found)
- RTS: https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf
- Bazel: https://bazel.build/reference/skyframe ; https://bazel.build/query/language
- SLSA: https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/verifying-artifacts
- ADR: https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions

### 2.2 변경 영향 그래프와 전이 의존성

[제안] 그래프 G=(V,E)는 유한한 방향 그래프이며, 간선 u→v는 **v의 검증·생성·결정이 u에 의존한다**는 뜻으로 통일한다. 따라서 변화 영향은 u→v 방향으로 흐른다. 도구 내부가 반대로 저장하는 dependsOn 관계라면 역방향 인덱스로 변환한다.

예:

| 간선 | 의미 | 변경 시 기본 처리 |
|---|---|---|
| 요구사항 → 구현 | 요구사항을 구현함 | 요구 계약·구현 확인 |
| 요구사항 → 테스트 명세 | 요구사항을 검증함 | 기존 오라클 적합성 확인 |
| 구현 → 테스트 | 테스트가 구현에 의존함 | 관련 기존 테스트 재실행 |
| 테스트 명세 → 결과 | 결과가 해당 테스트에 의존함 | 결과 현재성 보류 |
| 코드/환경/데이터 → 실행 결과 | 결과의 입력 | 재실행 또는 동등성 확인 |
| 결과/근거 → 검토 결정 | 결정의 근거 | 재판정 필요 여부 확인 |
| 구현/결정 → 게시물 | 게시물의 내용·승인 조건에 의존 | 재생성·재승인 여부 확인 |
| 외부 소스 → 기술 주장 | 기술 주장의 출처 | 출처 새 버전과 범위 대조 |

이 표는 D101에 제안하는 데이터 계약이지 NASA나 W3C의 표준 용어를 그대로 인용한 것이 아니다. 관련 원리는 NASA의 양방향 추적, W3C의 derivation/usage, Bazel의 역의존성 분석과 부합한다.
출처: https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695435/SWE-053%2B-%2BManage%2BRequirements%2BChanges ; https://www.w3.org/TR/prov-dm/ ; https://bazel.build/query/language

변경된 정점 집합 C에서 시작해 다음 고정점으로 영향 후보 A를 계산한다(D101 식 1).

$$
A_0=C,\qquad A_{k+1}=A_k\cup\{v\in V:\exists u\in A_k,\ (u,v)\in E_{\mathrm{impact}}\},
\qquad A=\bigcup_{k\ge 0}A_k.
$$

A_k는 k단계까지 도달한 정점 집합, E_impact는 변경 영향 전달이 허용된 간선 집합이며 원소 수의 단위는 산출물 ID 수다. 유한 그래프에서 새 정점이 없어지면 종료한다. 인접 리스트와 visited 집합을 사용하면 각각의 도달 정점과 출발 간선을 한 번씩 조사하므로 시간 상한은 O(|V|+|E|), 보조 visited/queue 공간은 O(|V|)이다(그래프 순회에 대한 직접적인 계산 복잡도 도출). 순환 참조는 visited로 반복을 방지하며, 순환 묶음의 적합성은 공동 검토한다.

삭제와 새 연결을 포착하기 위해 이전/후보 그래프의 합집합을 사용한다(D101 식 2).

$$
E_{\mathrm{impact}}=\mathrm{normalize}(E_0\cup E_1)\cap E_{\mathrm{eligible}}.
$$

E_0는 기존 그래프, E_1은 후보 시점에 이미 관측 가능한 그래프, E_eligible은 간선 종류·범위에 따라 전달 가능한 간선의 집합이다. 삭제된 정점은 tombstone으로 남기며 새 의존성을 포함한다. 기존 코드만 분석하면 새 호출 관계를 놓칠 수 있으므로 candidate의 정적 분석을 합친다. 단, 실제 사후 테스트나 미래 링크를 E_1에 넣지 않는다.

[확립/실무] Bazel Skyframe은 입력 변화에 대해 역방향 전이 의존성을 무효화하고 재계산 값이 변하지 않을 때 상위 무효화를 되돌리는 방법을 설명한다. Bazel의 rdeps는 지정된 universe 내 역의존 전이 폐쇄다. Mokhov·Mitchell·Peyton Jones(2018, ICFP, Build Systems à la Carte)는 증분 빌드의 구성요소를 분리해 동적 의존성과 빌드 전략을 비교할 수 있는 틀을 제안했다. D101은 이 원리를 개발 근거에 유추하되, 빌드 값과 사람의 판단이 동등하다고 가정하지 않는다.
출처: https://bazel.build/reference/skyframe ; https://bazel.build/query/language ; https://icfp18.sigplan.org/details/icfp-2018-papers/5/Build-Systems-la-Carte ; https://doi.org/10.1145/3236774

### 2.3 간선의 의미에 따른 제한과 누락 대책

[실증] Goknil, Kurtev, van den Berg, Spijkerman(2014, Information and Software Technology 56(8), 950–972)은 요구사항 관계와 변경 유형에 일차논리 의미를 부여하고 변경 전파 및 일관성 검사를 수행하는 TRIC 확장 방법을 제안했다. 예제에서 불필요한 영향 일부를 제거할 수 있었으나 범위는 요구사항 관계 중심이다. 완전한 제품·결정·게시물 전반에 적용한 재현율·검토시간 수치: not found.
출처: https://doi.org/10.1016/j.infsof.2014.03.002 ; https://publications.uni.lu/bitstream/10993/16320/1/1-s2.0-S0950584914000615-main.pdf

[제안] 모든 그래프 관계를 무조건 영향 간선으로 쓰지 않는다. 단순 관련성, 검색 유사성, 작성자 동일, 문서에 함께 등장 등의 약한 연결은 검토 힌트일 뿐이다. depends_on, verifies, derived_from, supports, approved_for와 같이 의미 있는 관계를 구분하고, 각각 어떤 변경 종류에서 영향이 전달되는지 규칙으로 명시한다. 자동 추출 링크에는 extractor/version, confidence, source locator와 human_verified 여부를 저장한다. 신뢰도가 낮다고 영향 가능성을 제거하는 것이 아니라 검토 범위를 넓히거나 unknown으로 올린다.

파일·함수 정적 호출, 실행 중 읽은 설정·데이터, API 계약, 외부 서비스, 생성 코드, 전역 정책, 요구사항과 테스트 오라클, 사람 검토 근거를 별도 수집한다. 환경·모델·프롬프트·툴 버전의 알려지지 않은 변경, 리플렉션·플러그인, 동적 파일 로딩, 새 테스트, 미연결 산출물, 삭제된 ID, 교차 저장소 변경이 발생하면 자동 생략 금지 또는 상위 범위 확대를 적용한다. 수집된 그래프가 완전하다는 증거가 없는 상황에서 이 규칙은 보수적 실패 처리다.
관련 근거: https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf ; https://bazel.build/reference/skyframe ; https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter5

### 2.4 안전한 회귀 테스트 선택과 한계

Rothermel & Harrold(1997), A Safe, Efficient Regression Test Selection Technique, ACM Transactions on Software Engineering and Methodology 6(2), 173–210. 원 논문은 이전·새 프로그램의 제어 흐름 그래프를 비교하고 기존 실행 이력을 사용한다. 가정 하에서 결함을 드러낼 수 있는 기존 비폐기 테스트를 포함하도록 선택한다. 동일 입력·환경을 통제하는 회귀 테스트 조건이 중요하며, 모든 결함을 찾는다는 명제가 아니다.
출처: https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf

테스트 안전성을 다음처럼 나타낼 수 있다(D101 식 3; 논문 개념의 집합 표현).

$$
F_c=\{t\in T_{\mathrm{valid}}:t\text{ exposes a relevant fault in }P_1\},
\quad F_c\subseteq S_c^{T}\subseteq T_{\mathrm{valid}}.
$$

P_1은 변경 후보 프로그램, T_valid는 새 요구사항에서도 적합한 기존 테스트 집합, F_c는 그중 실제 결함을 드러내는 테스트, S_c^T는 선택된 기존 테스트 집합이다. 모든 집합의 원소 단위는 테스트 ID다. 안전성의 의미는 F_c에서 빠진 것이 없음이다. 테스트 오라클이 변경된 요구사항에는 더 이상 유효하지 않을 수 있으므로 폐기·수정·신규 테스트 생성은 별도 활동이다. F_c의 완전한 실제 값은 테스트를 수행하고 오라클을 확인하기 전에는 일반적으로 직접 알 수 없다.

1994년의 Rothermel·Harrold(ICSE, A Framework for Evaluating Regression Test Selection Techniques)는 선택의 포괄성, 정밀성, 비용 등 서로 다른 평가 축을 비교하는 틀을 제시했다. 1998년의 동 저자 연구(IEEE TSE 24(6))에서는 실증 비용효과가 테스트 집합 설계 등 조건에 따라 크게 달라짐을 보고했다.
출처: https://bowringj.people.charleston.edu/classes/csis%20602/section%20fall%202007/rothermel94framework.pdf ; https://digitalcommons.unl.edu/csearticles/11/

동적 파일 의존성 기반의 간략한 선택식(D101 식 4):

$$
S_c^{T}=\{t\in T_1: D_0(t)\cap C_f\ne\varnothing\}\cup T_{\mathrm{new}}\cup T_{\mathrm{unknown}}\cup K_c^T .
$$

T_1은 후보 테스트 집합, D_0(t)는 base 테스트 t가 의존한 파일 집합, C_f는 변경·삭제·추가 파일 및 입력 식별자, T_new는 신설·변경된 테스트, T_unknown은 이력 또는 의존성 정보가 불완전한 테스트, K_c^T는 필수 테스트 집합이다. 식은 Ekstazi의 동적 파일 의존성 원리를 기반으로 D101의 보수적 예외 처리를 추가한 것이다. D_0만으로 관측되지 않은 새 의존성과 환경 효과를 보장하지 않는다. 실제 구현에서는 정적 후보와 결합한다.
출처: https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf

### 2.5 증거 현재성: 버전, 유효성 및 무효화

[확립] W3C PROV-DM(편집 Moreau, Missier, 2013)과 PROV Constraints(편집 Cheney, Missier, Moreau, 2013)는 entity, activity, agent 및 생성·사용·파생·무효화의 표현을 정의한다. Constraints는 사건 순서 등 기록의 일관성을 판단하는 규칙이다. 이 일관성은 원자료가 사실이라는 보증이 아니다. 또한 PROV의 entity invalidation은 해당 entity가 더 이상 사용될 수 없는 생명주기 사건이라는 점에 유의해야 한다. 과거 기록은 보존하면서 현재 적용 자격만 정지하려면 현재 적용성 주장 자체를 별도 entity로 모델링해야 한다.
출처: https://www.w3.org/TR/prov-dm/ ; https://www.w3.org/TR/prov-constraints/

[제안] 근거의 해시를 대상으로만 계산하지 않고 검증 조건의 manifest 전체에 계산한다(D101 식 5).

$$
k_e(b)=H(\mathrm{canon}(\mathrm{subject},\mathrm{scope},\{(id,h_b(id))\},h_{\mathrm{procedure}},h_{\mathrm{env}},h_{\mathrm{rule}})).
$$

H는 선택한 해시 함수, canon은 정해진 정규 직렬화, h_b(id)는 기준선 b에서 입력 id의 내용 digest다. subject는 검증 대상 식별자와 버전, scope는 주장 범위, 나머지는 절차·환경·판정 계약 digest다. 해시는 문자열이며 단위 없음. 순서가 의미 없는 집합은 정렬하고, 파일 경로 변경·삭제·명시적 null과 미수집을 구별한다. 예컨대 SHA-256을 사용할 수 있지만 해시만으로 입력의 누락 또는 의미 동등성을 증명할 수 없다. 파일 이름·날짜 또는 최신 커밋 번호 하나만으로 비교하지 않는다.
관련 근거: https://slsa.dev/spec/v1.2/build-provenance ; https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files ; https://bazel.build/reference/skyframe

현재 사용 자격(D101 식 6)을 다음 조건의 논리곱으로 정의한다.

$$
Q(e,b,t)=A(e,t)\land P(e)\land B(e,b)\land R(e,b)\land L(e,b,t).
$$

| 기호 | 정의 (각각 참/거짓/미확인) |
|---|---|
| A | 원문 또는 승인된 보존 복제본을 읽고 그 digest를 확인할 수 있음 |
| P | 생성자·활동·대상·관측 절차의 출처 및 신뢰 정책이 적합 |
| B | 대상·입력·환경·절차·판정 버전이 일치하거나 승인된 동등성 근거 존재 |
| R | 현재 claim이 증거의 실제 측정·검증 범위에 들어감 |
| L | 철회·대체·유효기한·미해결 영향 등 현재 사용 금지 사유가 없음 |

5개 조건 모두 참일 때만 현재 사용 가능으로 표시한다. 하나라도 거짓이면 stale/invalid, 거짓은 없으나 하나라도 미확인이면 unknown, 증거가 없어 평가할 수 없으면 missing이다. 현재 사용 자격은 실제 결과 pass/fail과 별도 필드로 둔다. 새 기준선에서 재실행해 얻은 fail은 “현재 근거”이지만 “적합 판정”은 아니다.

| 상태 | 조치 |
|---|---|
| current-pass | 현재 대상·조건에 맞는 긍정 증거. 다른 필수 주장들도 따로 확인 |
| current-fail | 현재 조건에서 실패가 관측됨. 판정 거부/수정 |
| stale | 과거 증거는 보존하되 현 기준선에 사용 불가 |
| unknown | 영향이나 입력 완전성 불확실. 자동 승인 금지 |
| missing | 원문·관측 없음. 새 수집 또는 재실행 |
| superseded | 후속 증거에 대체됨. 과거 이력은 보존 |
| revoked | 증거 자체의 오류·철회 등. 해당 증거에 의존한 결정 재판정 |

[실무] GitHub의 ruleset은 승인 당시 diff를 기록하고 관련 diff가 달라지면 승인 철회 옵션을 제공한다. 이는 위 정책의 한 구현 예지만 모든 개발 산출물에 대한 완전한 그래프 무효화가 아니다. SLSA는 배포 산출물의 provenance를 기대값과 대조하고 필요시 의존성도 검증하도록 안내한다.
출처: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets ; https://slsa.dev/spec/v1.2/verifying-artifacts

### 2.6 무효화와 재검증의 분리, 조기 가지치기

[제안] 변경을 감지하면 우선 A의 증거 적용 자격을 보류한다. 의존 순서대로 새 결과를 얻고 결과 동등성이 직접 검증되면 해당 경로에 대해서만 추가 재검증을 줄인다. 다른 변경 경로가 남아 있으면 해제하지 않는다. 선언된 의존성이 완전하고 결정론적 재계산이 가능한 값에 한해서만 일반적인 증분 빌드의 change pruning을 적용한다.

$$
\mathrm{prune}(u)=\mathbf{1}\{O_u^{(1)}=_{\sigma}O_u^{(0)}\land
\mathrm{complete}(D_u)\land \mathrm{scope\_unchanged}(u)\}.
$$

O_u^(0), O_u^(1)은 이전/새 결과 값, =_σ는 사전 정의된 범위 σ에 대한 동등성(예: byte 동일 또는 공차를 포함한 계약 동등성), D_u는 검증된 입력 집합이다. 이 수식은 D101의 정책이다. 동일한 수치라도 오라클이나 단위가 바뀌면 범위가 달라졌을 수 있으며, 승인 권한·정책 변경은 해시 동일한 파일에도 영향을 줄 수 있다. 사람의 결정은 자동으로 resurrect하지 않고 해당 권한자 또는 고정된 판단 규칙이 기존 승인 범위를 승계할 수 있는지 판정한다.
관련 근거: https://bazel.build/reference/skyframe ; https://www.w3.org/TR/prov-constraints/ ; https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets

### 2.7 결정 복원: 사후 추론과 기록을 분리

[실무] Michael Nygard(2011)의 Documenting Architecture Decisions는 맥락·결정·상태·결과를 작은 문서로 보존하며 변경된 결정은 과거 문서와 연결하는 ADR 방식의 근거다. ISO/IEC/IEEE 42010:2022는 아키텍처 기술에 대한 표준이며 특정 문서 도구나 구현법을 강제하지 않는다.
출처: https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions ; https://www.iso.org/standard/74393.html

[실증] Shahbazian, Lee, Le, Brun, Medvidovic(2018, IEEE ICSA, Recovering Architectural Design Decisions)은 RecovAr에서 리비전 간 아키텍처 변화와 이슈·커밋 링크를 결합했다. 이 연구는 결정 근거가 항상 남아 있지는 않다는 점과 복원 품질·누락을 따로 평가해야 한다는 근거다. 결과의 분모와 정제 민감도는 3절 참조.
출처: https://people.cs.umass.edu/~brun/pubs/pubs/Shahbazian18icsa.pdf ; https://doi.org/10.1109/ICSA.2018.00019

[제안] 결정 d를 다음 구조로 기록한다.

$$
d=(id,t,owner,context,alternatives,choice,rationale,constraints,
consequences,source\_ids,rule,status).
$$

복원 평가 필드는 당시 맥락, 선택, 근거, 결과, 승인 주체·시각 및 출처를 기본으로 한다. 기록된 결정문을 숨긴 후 원자료로 다시 구성해 독립 판정자에게 비교하도록 한다. 과거 결정의 결과만 코드에서 확인되더라도 이유는 직접 출처가 없으면 inferred, not found 또는 conflict로 표시한다. 승인된 결정·승인 시각은 실제 승인 기록이 있을 때만 confirmed. 링크 추정은 원래 기록과 혼동하지 않는다. 채팅 요약과 에이전트의 자체 주장만으로 결정 근거를 확정하지 않는다.

필드별 복원율 및 결정 단위 완전복원율(D101 식 7):

$$
R_{\mathrm{field}}=\frac{\sum_d\sum_{j\in J_d}\mathbf{1}[\hat x_{dj}\equiv x_{dj}^{*}\land \mathrm{supported}_{dj}]}{\sum_d |J_d|},
\qquad
R_{\mathrm{exact}}=\frac{\sum_d\mathbf{1}[\forall j\in J_d:\mathrm{correct\ and\ supported}]}{N_d}.
$$

N_d는 평가 대상 결정 수, J_d는 해당 결정의 사전 등록 필수 필드 집합, x*는 숨겨진 독립 판정값, hat x는 복원값, supported는 당시 출처가 내용을 직접 뒷받침하는지 여부다. 두 비율은 무차원이며 %로 표시한다. 필수 필드가 문서에 기록되지 않은 경우 not found를 정답으로 삼는 별도 근거 존재성 평가를 추가하고, 내용 복원 성공과 구분한다. 결측을 분모에서 제거해 성공률을 올리지 않는다.

잘못된 확정 비율(D101 식 8):

$$
U_{\mathrm{assert}}=\frac{\#\{\text{확정이라고 출력했으나 근거가 없거나 반대되는 원자 주장}\}}{\#\{\text{확정이라고 출력한 원자 주장}\}}.
$$

분모가 0이면 NA이며, 전부 기권하는 시스템의 우수성을 의미하지 않는다. 기권율을 별도 보고한다. 원문을 정확히 찾았는지, 실제 내용이 주장을 지지하는지, 당시 효력이 있었는지의 판정을 각각 저장한다.

### 2.8 확률 기반 선택은 후순위

[실증] Machalica, Samylkin, Porth, Chandra(2019, ICSE-SEIP, Predictive Test Selection)는 과거 테스트 결과로 실패 확률을 추정하여 전이 의존 후보 중 일부만 실행하는 운영 사례를 보고했다. 학습에 사용할 반복 실패와 비결정적 flaky failure를 분리해야 하는 이유도 다룬다.
출처: https://ieeexplore.ieee.org/abstract/document/8804462 ; https://doi.org/10.1109/ICSE-SEIP.2019.00018 ; https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/

[제안] 프로젝트가 충분한 독립 관측을 확보하기 전에는 확률 점수를 실행 순서 정하는 데만 사용하고 검증 의무를 없애지 않는다. 이후에는 다음과 같은 비용·위험 최적화의 실험을 검토할 수 있다(D101 식 9).

$$
\min_{S\subseteq U_c}\left(c_{\mathrm{collect}}+c_{\mathrm{select}}+\sum_{a\in S}c_a\right)
\quad\text{s.t.}\quad K_c\subseteq S,\quad
\sum_{a\in U_c\setminus S}p_a L_a\le\epsilon.
$$

c_collect는 그래프·이력 수집 비용, c_select는 후보 선별 비용, c_a는 검증 비용, p_a는 해당 산출물에 실제 재검증 필요가 발생할 조건부 확률, L_a는 누락 시 손실, ε는 허용 기대 누락 손실이다. 비용 단위는 모두 원화 등 동일 비용 단위 또는 사람·기계 시간을 명시한 별도 단위로 통일한다. p_a는 0~1 무차원이며 L_a가 비용이면 ε도 비용이다. 이 모델은 산출물별 가산 손실이라는 가정이 필요하며 동일 사고의 중복 손실이나 상호작용이 있으면 재정의한다. p_a가 검증되지 않았거나 입력 분포가 달라진 경우 not found로 두고 생략하지 않는다.

안전·보안·출시 필수 조건을 비용과 상쇄하지 않는 이유는 프로젝트의 판정 계약을 우선하기 위함이다. 실제 장애확률·비용 계수·허용 ε의 보편값: not found. 임의 숫자를 생산 환경 기본값으로 사용하지 않는다.

## 3. (c) 관측 수치, 분모, 이전 가능성

### 3.1 주요 정량 증거

아래 수치는 서로 다른 종속변수이므로 평균을 내거나 하나의 성능 범위로 합쳐서는 안 된다.

| 연구 및 출판 정보 | 보고된 값과 분모 | 조건·해석 | 출처 |
|---|---|---|---|
| Gligoric, Eloussi, Marinov (2015), ISSTA, Ekstazi | 32개 Java 프로젝트, 615개 리비전. 전체 테스트 실행 대비 종단간 시간 평균 32% 절감, 장시간 집합 평균 54% 절감 | JUnit 기반 동적 파일 의존성. 수집+선별+실행 포함. 사람 검토시간 아님 | https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf |
| 동일 연구, Fig. 4 관련 본문 | 프로젝트별 평균 선택 테스트 엔티티 비율 5–38%; 전체 대비 종단간 시간 9–138%; 선별+실행 시간 7–99% | 138%는 전수보다 38% 느리다는 뜻. 서로 다른 프로젝트에서 관측한 범위이며 CI가 아님 | https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf |
| 동일 연구 | 전수 실행 시간 8–2,565초, 테스트 메서드 수 83–641,534; 의존성 수집을 별도 실행에서 수행할 경우 선별+실행 시간 평균 47% 절감, 장시간 집합 66% 절감 | 오프라인 수집 비용을 없앤 것이 아니라 평가 구간 밖으로 옮긴 것. 1분 초과 테스트 집합에 유용하다는 저자 관측을 일반화하지 말 것 | https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf |
| Machalica, Samylkin, Porth, Chandra (2019), ICSE-SEIP, Predictive Test Selection | 개별 테스트 실패 신호 95% 초과, 결함 있는 변경의 최소 한 실패 신호 99.9% 초과 보고, 테스트 인프라 비용 약 1/2 | Facebook 운영 환경. 공식 기술 블로그의 실행 대상은 변경 코드에 전이 의존하는 테스트의 약 1/3. 전체 산출물의 영향 재현율이 아님 | https://doi.org/10.1109/ICSE-SEIP.2019.00018 ; https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/ |
| Mäder, Egyed (2015), Empirical Software Engineering 20(2), 413–441 | 71명, 제3자 프로젝트 2개 유지보수 과제에서 추적성 제공 시 과제 수행 평균 24% 빠름, 올바른 해결책 평균 50% 더 많음 | 실제 과제 재수행, 종이에 해결안 작성. 50%는 상대 차이 표현이지 50%p 아님. 출판 초록의 결과이며 검토시간/변경의 절대 분포는 not found | https://doi.org/10.1007/s10664-014-9314-z ; https://research.jku.at/en/publications/do-developers-benefit-from-requirements-traceability-when-evolvin/ |
| Shahbazian et al. (2018), IEEE ICSA, RecovAr | 초록에서 recall 75%, precision 77%; Hadoop/Struts, 100개 초과 버전 | recall은 실제 모든 결정을 직접 확인한 값이 아니라 추출한 아키텍처 변화의 결정 연결 범위를 대리 지표로 삼음 | https://people.cs.umass.edu/~brun/pubs/pubs/Shahbazian18icsa.pdf |
| 동일 연구 Fig. 14 | 정제 전 19–24%, 정제 후 63–85%; 본문 정제 후 평균 73% | 외부 구성요소 변화 제거 및 이슈/커밋 연결 문제 조사. 초록의 75%와 본문의 73%가 동일 집계인지 확정할 세부 산식은 not found. 양쪽을 따로 기록 | https://people.cs.umass.edu/~brun/pubs/pubs/Shahbazian18icsa.pdf |
| Engström, Runeson, Skoglund (2010), Information and Software Technology 52(1), 14–30, systematic review | 27편, 36개 경험 연구(21개 실험, 15개 사례), 28개 RTS 기법 | 한 기법이 명백히 우월하다는 결론 없음. 실험 조건 차이 때문에 프로젝트에서 직접 비교할 필요 | https://doi.org/10.1016/j.infsof.2009.07.001 ; https://www.sciencedirect.com/science/article/pii/S0950584909001219 |

RecovAr에 대해 특히 유의할 점: 77% precision은 논문에서 정의한 복원된 결정의 품질 기준을 통과한 비율에 해당하며, D101의 출처 단위 정확도와 동일하지 않다. 논문은 Hadoop/Struts에서 각각 평균 76%, 78%가 설정된 수용 조건을 만족했다고 본문에 기록한다. 대규모 릴리스 및 외부 의존성 변화, 이슈가 연결되지 않은 커밋에서 결과가 달라진다. 이 결과를 에이전트의 모든 ADR이나 검토 결정에 대한 복원율로 옮기면 안 된다.
출처: https://people.cs.umass.edu/~brun/pubs/pubs/Shahbazian18icsa.pdf (평가 IV, Fig. 10–14)

### 3.2 수치를 옮기기 전 확인할 조건

[제안] 다음 조건을 실험 보고서에 명시할 때만 위의 결과를 비교 참고값으로 사용한다.

- 언어·빌드 구조, 동적 플러그인 및 외부 의존성, 테스트와 산출물의 관측 입도, 평균 테스트 지속시간, 변경 크기, 변경 종류, 추적 링크 완전성.
- 선택·그래프 구축·해시 확인·출처 열람·재실행·승인까지 비용을 어느 구간에서 측정했는지.
- 오라클의 버전, flaky 처리, 테스트 병렬도 및 캐시 온도, 컴퓨터 환경, 실행 제한.
- 실제 결함 검출률, 전체 영향 산출물 재현율, 결정 복원율을 서로 별개 분모로 유지.
- 사람 검토는 검토자의 숙련도, 언어, 과제 순서, 에이전트 모델 버전, 출처 열람 가능성을 통제.

Ekstazi에서 일부 짧은 테스트 집합은 선택법이 전수보다 느렸고, 2010년 systematic review는 기법 효과가 상황에 의존한다고 결론 내렸다. 이 때문에 모든 변경에서 시간 이득이 있다는 주장은 미확립이다.
출처: https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf ; https://doi.org/10.1016/j.infsof.2009.07.001

### 3.3 미발견 수치 및 논쟁점

| 질문 | 판정 |
|---|---|
| 요구사항·코드·테스트·결정·게시물 전체의 공통 안전한 선택률 | not found |
| 에이전트 보조 프로젝트에서 변경당 사람 검토시간의 보편적 절감률 | not found |
| 모든 종류의 근거에 공통으로 적용 가능한 TTL 또는 최대 나이 | not found |
| 그래프 최대 탐색 깊이(2-hop, 3-hop 등)의 안전한 보편값 | not found |
| 외부 웹 출처가 변경되었을 때 반드시 해당 결정이 무효라는 규칙 | 미확립. 범위·당시 출처·정책에 따라 다름 |
| LLM이 높은 자신감을 표현하면 근거 누락 없이 결정 복원 가능 | 미확립. 본 조사에서 이 주장에 대한 독립 실증 not found |
| 전체 재검증이 결함이 없음을 보장 | 미확립. 기존 테스트와 관측 오라클에 한정됨 |
| 최적의 위험 가중치, 신뢰도 임계값, 검토 인원수 | not found |

관련 한계의 출처: https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf ; https://doi.org/10.1016/j.infsof.2009.07.001 ; https://people.cs.umass.edu/~brun/pubs/pubs/Shahbazian18icsa.pdf ; https://www.w3.org/TR/prov-constraints/

## 4. (d) 공개 검증 자료: 접근 조건, 활용과 제한

### 4.1 자료별 용도

| 자료 | 공개 변경·요구·시험 정보 | 접근 조건 및 한계 | 출처 URL |
|---|---|---|---|
| SEOSS 33, Rath & Mäder (2019), Data in Brief 25, 104005 | 33개 오픈소스 프로젝트의 이슈(요구/버그 등), 변경셋, 추적 링크, 시각·릴리스·댓글. Jira와 VCS 연결 | Harvard Dataverse, CC0 1.0 표시, 인용 권장. 명시적 링크는 모든 실제 영향의 정답이 아님. 전수 테스트의 관측 결과와 인간 검토 활동시간은 not found | https://doi.org/10.7910/DVN/PDDZ4Q ; https://doi.org/10.1016/j.dib.2019.104005 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6557728/ |
| Defects4J, Just, Jalali, Ernst (2014), ISSTA | 이슈 식별자, buggy/fixed 리비전, 실제 결함, 실패→통과 triggering test | 공개 도구 MIT, 각 대상 프로젝트 라이선스 별도. 원 패치의 관련 없는 수정은 축소됨. Java 11과 America/Los_Angeles 환경 조건이 현재 README에 명시. 테스트 이력 검증에 유용하지만 전체 변경의 요구/문서/결정 영향 정답은 아님 | https://github.com/rjust/defects4j ; https://github.com/rjust/defects4j/blob/master/license.txt |
| SWE-bench, Jimenez, Yang, Wettig, Yao, Pei, Press, Narasimhan (2024), ICLR | 원 논문 평가 2,294개 문제, Python 저장소 12개. 이슈 본문, base_commit, patch, test_patch, FAIL_TO_PASS, PASS_TO_PASS | 공개 dataset 및 harness. 도구 MIT, 기저 프로젝트의 라이선스와 데이터 텍스트의 재배포 조건 별도 확인. 테스트 집합은 전체 의미 영향의 정답이 아니고 해결 성공용으로 수집됨. 원 CI 전체 로그·인간 활동시간은 not found | https://arxiv.org/abs/2310.06770 ; https://openreview.net/forum?id=VTF8yNQM66 ; https://huggingface.co/datasets/princeton-nlp/SWE-bench/blob/main/README.md ; https://github.com/swe-bench/SWE-bench |
| SWE-bench Verified | 같은 유형의 필드, 공개 데이터 카드에 500개 레코드 | 비교에 유용하나 환경·오라클·실제 이슈를 별도 확인. 기존 학습 데이터 포함 가능성 때문에 LLM의 독립 holdout 여부를 보장하지 않음 | https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified |
| TravisTorrent, Beller, Gousios, Zaidman (2017), MSR | 논문 초록 기준 2,640,825개 Travis builds, 각 빌드를 GitHub commit·메타데이터·텍스트 로그 분석에 연결 | 공개 재배포 Figshare의 CC BY 4.0은 NLM 카탈로그에서 확인. Figshare 직접 열람은 403으로 실패. 원 이슈 요구·검토 근거 정답 또는 모든 테스트 이름/결과가 있는지 일괄 보장하지 않음. 현재 CI 환경과 차이 | https://gousios.org/bibliography/BGZ17a.html ; https://figshare.com/articles/dataset/TravisTorrent/19314170 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0002873971 |
| 실제 Django 티켓/PR/커밋 | 공개 티켓의 사용자 요구와 변경 논의, 코드·테스트 patch, 최종 커밋. 4.2절 사례 | Django 코드는 BSD 3-Clause 형태. 과거 CI 원 로그와 실제 검토 활동시간은 not found. 선택적 재검증 실험용으로 재실행 필요 | https://code.djangoproject.com/ticket/30257 ; https://github.com/django/django/pull/11099 ; https://github.com/django/django/pull/11099/files ; https://github.com/django/django/blob/main/LICENSE |

SEOSS의 수집이 추적 링크를 활발히 기록하는 프로젝트에 맞춰졌다는 점은 선택 편향의 가능성을 의미한다. 논문은 이슈/VCS 중심이며, 프로젝트의 모든 산출물을 전문가가 전수 판정한 gold standard가 아니다.
출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC6557728/ ; https://doi.org/10.7910/DVN/PDDZ4Q

공개 PR의 경과시간을 실제 사람 검토시간으로 사용하지 않는다. PR 제출→승인 사이에는 대기·작업·자동 실행이 섞인다. 이는 측정 정의상 서로 다른 변수다. 또한 GitHub Actions 공식 문서의 기본 로그·산출물 보존은 90일, 설정 범위는 공개 저장소 1–90일, 비공개 1–400일이다. 따라서 예전 PR의 로그를 현재 조회할 수 있다고 가정하지 말고 실험 시 직접 확보·보존한다. 조직 정책·관리 한도와 문서 변경 가능성을 고려한다.
출처: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository ; https://docs.github.com/en/organizations/managing-organization-settings/configuring-the-retention-period-for-github-actions-artifacts-and-logs-in-your-organization

### 4.2 독립 보류 후보 사례: Django #30257 / PR #11099

실제 이슈 원문과 PR patch를 열어 비교했다. 티켓은 ASCIIUsernameValidator 및 UnicodeUsernameValidator가 끝에 개행이 붙은 사용자 이름을 허용하는 문제를 기술했다. 최초 제안은 시작·끝 앵커를 바꾸는 것이었다. 검토 과정에서 시작 개행을 다루는 문제를 지적했고, 최종 댓글은 MULTILINE 플래그 없이 컴파일된다는 확인을 바탕으로 시작의 ^를 유지하고 끝의 \Z를 사용한다는 근거를 기록했다. PR의 최종 변경은 두 validator와 두 테스트 메서드의 입력 목록에 반영되었다. 2019-03-22에 PR이 병합됐으며 티켓은 고친 커밋을 명시한다.
출처: https://code.djangoproject.com/ticket/30257 (특히 comment:4–6) ; https://github.com/django/django/pull/11099 ; https://github.com/django/django/pull/11099/files ; https://github.com/django/django/commit/cbf7e71558c94ce1c327b683768a18a25d82d197

| 관찰 항목 | 확인된 원자료 |
|---|---|
| 요구사항의 대리 자료 | https://code.djangoproject.com/ticket/30257 |
| 구현 위치 | django/contrib/auth/validators.py, ASCIIUsernameValidator·UnicodeUsernameValidator; https://github.com/django/django/pull/11099/files |
| 테스트 위치 | tests/auth_tests/test_validators.py, test_unicode_validator·test_ascii_validator; https://github.com/django/django/pull/11099/files |
| 결정 이유 | 티켓 댓글 4, 5. 시작 앵커와 컴파일 플래그의 관계; https://code.djangoproject.com/ticket/30257#comment:5 |
| 결정 결과 | 최종 고친 커밋 cbf7e71558c94ce1c327b683768a18a25d82d197; https://github.com/django/django/commit/cbf7e71558c94ce1c327b683768a18a25d82d197 |
| 당시 CI 전체 원 로그·실제 검토 시간 | not found |
| SWE-bench 원 데이터의 정확한 해당 레코드 membership, base_commit 및 FAIL_TO_PASS 목록을 직접 조회해 대조 | not found; 따라서 본 사례는 원 PR 기반의 독립 사례 후보로만 지칭 |

이 사례의 장점은 최종 patch가 보여주는 사실(어떤 변화가 이루어졌는가)과 검토 댓글이 설명하는 사실(왜 일부 최초 제안을 수정했는가)을 분리할 수 있다는 것이다. 코드 diff만으로 해당 댓글의 실제 존재·검토 이유를 증명할 수 없다. 반대로 티켓만 있어도 전체 테스트 적합성이 입증되는 것은 아니다. 프로젝트는 보류 사례의 최종 검토 댓글을 영향 선택 시점에는 숨기고, 결정 복원 실험에는 감사 시각에 따라 허용할 수 있다.

### 4.3 국소 동작 확인: 실제 실행한 작은 실험

본 조사에서 위 공개 diff의 정규식 의미를 로컬 Python 3.13.5로 직접 확인하였다. 다음은 실행한 실험을 재현하는 최소 코드다. Django 전체 환경에서 테스트한 결과가 아니며, 이 실험을 당시 CI 결과로 사용하지 않는다. 코드의 패턴과 플래그 가정의 출처는 https://github.com/django/django/pull/11099/files 및 https://code.djangoproject.com/ticket/30257#comment:5 이다.

~~~python
import re
import sys

print(sys.version.split()[0])
old = r'^[\w.@+-]+$'
new = r'^[\w.@+-]+\Z'
for flags in (0, re.ASCII):
    for x in ('glenn', 'trailingnewline\n', 'Éric'):
        print(flags, ascii(x),
              bool(re.search(old, x, flags=flags)),
              bool(re.search(new, x, flags=flags)))
~~~

실측 결과(이번 채팅의 로컬 실행; 결과의 외부 게시 URL은 이 보고서 외에는 not found):

| 플래그 | 입력 | 이전 매칭 | 새 매칭 |
|---|---|---:|---:|
| 0 | glenn | True | True |
| 0 | trailingnewline + LF | True | False |
| 0 | Éric | True | True |
| re.ASCII | glenn | True | True |
| re.ASCII | trailingnewline + LF | True | False |
| re.ASCII | Éric | False | False |

관측 단위는 정규식 패턴·플래그·입력 조합당 Boolean 결과, 총 6쌍이다. 말미 개행 2쌍은 수용→거부로 변했고 나머지 4쌍은 동일했다. 이것은 국소적인 요구 의미의 재현이지 프로젝트의 전체 영향 정답 또는 변경당 검토시간 측정은 아니다. 과거 Python 버전에서 전체 테스트 실행 성공 여부: not found. 보류 실험에서는 원 환경을 복원해 별도로 검증해야 한다.

## 5. (e) 재현 가능한 비교 실험 및 반증 계약

### 5.1 질문과 가설

H1 [제안]: 전이 의존성과 현재성 감사를 결합한 선택 방식은 현재 수동 또는 단순 선택보다 실제 재검증 필요 산출물 누락을 늘리지 않으면서 변경당 검토시간을 줄일 수 있다.

H2 [제안]: 버전이 고정된 원출처 연결을 포함하면, 기록을 숨긴 결정 복원에서 근거 없는 확정을 늘리지 않고 정확한 복원 비율을 높일 수 있다.

두 가설은 별개다. 영향 선택이 안전해도 결정 복원이 실패할 수 있고, 역도 가능하다. 도입 전 수집 비용을 포함해야 한다는 원리는 Ekstazi 종단간 평가와 기존 RTS 비교 연구에 근거한다.
출처: https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf ; https://digitalcommons.unl.edu/csearticles/11/ ; https://people.cs.umass.edu/~brun/pubs/pubs/Shahbazian18icsa.pdf

### 5.2 비교군

| 팔 | 정책 | 역할 |
|---|---|---|
| B0 | RetestAll + 모든 U_c의 전수 검토 | 기준/오라클 수집용. 알려진 U_c 내 선택 누락 0을 구성적으로 달성하지만 미등록 산출물·테스트 밖 결함은 보장하지 않음 |
| B1 | 변경 파일과 직접 링크만 검토 | 단순 국소 기준. 신규 테스트·필수 검증은 모든 팔에서 공통 |
| B2 | t_c 당시 실제 운영 중인 수동 또는 기존 자동 선택 | 채택 판단의 실질 기준. 알고리즘·규칙 버전을 봉인 |
| P1 | 타입이 있는 간선의 전이 폐쇄 + 필수·미확인 범위 재검증 | 보수적 제안법 |
| P2 | P1 + 버전 manifest의 동등성 확인 후 가지치기 | 비용 절감의 추가 효과 확인 |
| P3 | P2 + 확률 기반 우선순위 또는 제한적 생략 | 후속 실험에 한함; 기본 채택 팔이 아님 |

B0가 모든 적격 산출물을 검토하더라도 정답은 기계적 테스트 결과만으로 대체하지 않고 독립 판정자가 요구사항·근거 범위를 검토한다. 현재 운용이 무엇인지 확인하지 못한 상태에서 B1을 현재 운영 방식이라고 가정하지 않는다. 이 표는 D101의 실험 설계이며 공개 연구에서 이미 관측한 비교 결과가 아니다.

### 5.3 정답 집합 및 평가 단위

변경 c와 산출물 a의 쌍을 정답의 관측 단위로 한다. I_c*는 전수 분석과 독립 전문가 판정으로 수집하며 최소 두 가지 라벨을 분리한다.

1. Impact: 현재 적합성을 다시 확인해야 하는가.
2. Actual fault/failure: 실제로 관측 결과가 불합격인가.

추가 라벨로 수정 필요, evidence stale, 결정 다시 승인 필요, 비관련, unknown을 저장한다. 요구사항 변경이므로 기존 테스트의 실패가 정당한 오라클 변경 때문인지도 판정한다. full run의 pass 결과는 알려진 오라클 안의 관측에 불과하다. 링크가 없는 산출물도 U_c에 포함시키고 별도 미연결 범위를 감사한다. 기존 문서에 링크가 있거나 패치가 만졌다는 이유만으로 영향 정답을 기계적으로 부여하지 않는다. 미래 수정의 존재는 정답 후보를 제안하는 데 사용할 수 있으나 누락의 유일한 정의가 아니다.

[제안] 두 검토자는 각기 독립 판정 후 불일치를 제3 판정 또는 합의 절차로 처리한다. 정답이 불확실하면 not found/unknown으로 표시하고 원래 분모, 평가 가능한 분모, 최악/최선 범위를 함께 보고한다. 방법 출력은 정답 생성자에게 감춘다. 독립 검토 자체의 비용은 별도 benchmark 구축비로 기록한다.

### 5.4 평가 지표: 산출물 누락과 시간

변경 c마다 다음 식을 적용한다(D101 식 10).

$$
TP_c=|S_c\cap I_c^*|,\quad FP_c=|S_c\setminus I_c^*|,\quad
FN_c=|I_c^*\setminus S_c|,\quad TN_c=|U_c\setminus(S_c\cup I_c^*)|.
$$

| 지표 | 정의 | 단위·분모 |
|---|---|---|
| Missed impacted artifacts | FN_c | 개/변경 |
| Recall | TP_c/(TP_c+FN_c) | 실제 영향 산출물 수, % |
| Miss rate | FN_c/(TP_c+FN_c) | 실제 영향 산출물 수, % |
| Precision | TP_c/(TP_c+FP_c) | 선택 산출물 수, % |
| F1 | 2TP_c/(2TP_c+FP_c+FN_c) | 무차원 |
| Selection fraction | abs(S_c)/abs(U_c) | 전체 적격 산출물 수, %; abs는 집합 원소 수 |
| Critical miss | abs((I_c* ∩ K_c) \ S_c) | 개/변경 |
| Review time | H_c | 사람·분/변경 |
| Elapsed | W_c | 경과 분/변경 |
| Compute | M_c | CPU초 또는 runner·분/변경; 서로 혼용하지 않음 |
| Evidence audit miss | 실제 stale인데 current로 통과한 증거 수 | 증거-기준선 쌍 |
| Decision recovery | R_field, R_exact, U_assert (2.7절) | 필드 또는 결정/주장별 분모 |

분모가 0이면 NA와 원래 개수를 보고한다. TP, FP, FN은 하나의 변경 내에서 같은 논리 산출물을 중복 세지 않는다. 프로젝트·산출물 종류별 별도 분포를 제공한다.

N개 변경의 전체 누락 수, micro recall, 변경당 누락(D101 식 11):

$$
FN_{\mathrm{total}}=\sum_{c=1}^N FN_c,\qquad
R_{\mathrm{micro}}=\frac{\sum_c TP_c}{\sum_c(TP_c+FN_c)},\qquad
\overline{FN}=\frac{\sum_c FN_c}{N}.
$$

macro recall은 각 변경의 정의된 recall 평균으로 별도 보고한다. 영향이 없는 변경도 변경당 누락·시간의 분모 N에는 남겨 둔다. 영향 양성이 아닌 변경을 제외한 평균과 섞지 않는다. 결과의 판단이 unknown인 산출물은 평가 가능한 양·음성 분모와 별도로 기록한다. 예를 들어 확정 누락 FN과 선택 밖 unknown 수 u_out이 있으면 실제 누락의 가능한 범위는 FN부터 FN+u_out까지이다(독립적 최악 가정).

실패 검출은 별도 지표(D101 식 12).

$$
R_{\mathrm{fail}}=\frac{\sum_c|S_c^T\cap F_c|}{\sum_c|F_c|},\qquad
R_{\mathrm{change}}=\frac{\sum_{c:F_c\ne\varnothing}\mathbf{1}[S_c^T\cap F_c\ne\varnothing]}{\#\{c:F_c\ne\varnothing\}}.
$$

F_c는 확정된 대상 실패 테스트 집합, S_c^T는 선택된 테스트다. 전자는 실패 테스트-변경 쌍, 후자는 실패가 존재하는 변경의 검출이다. 변경 하나에 실패 테스트가 여러 개이면 한 개만 골라도 변경 검출은 성공할 수 있으므로 두 수치는 구분한다. 이 구분은 Facebook predictive test selection에서 개별 실패와 결함 변경을 나누어 보고한 평가 구조에 대응한다.
출처: https://doi.org/10.1109/ICSE-SEIP.2019.00018 ; https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/

### 5.5 검토 시간 측정

[D101 정의] 시간의 단위를 다음처럼 고정한다.

$$
H_c=\sum_{r\in reviewers}\sum_j (t_{rj}^{end}-t_{rj}^{start})/60,\qquad
W_c=(t_{\mathrm{verdict}}-t_{\mathrm{request}})/60.
$$

시간 차의 원단위는 초, H_c는 사람·분/변경, W_c는 경과 분/변경이다. r은 검토자, j는 실제 참여한 서로 겹치지 않는 활동 구간이다. 출처 탐색, 증거 확인, 잘못된 링크 수정, 정답 검토와 승인 등을 활동 코드로 기록한다. 단, 실험용 gold label 생성 시간은 모든 방법 공통 측정과 분리한다. 작업자의 비활동 대기·다른 과제는 H_c에서 제외한다. 병렬 작업자의 시간은 합산하므로 H_c가 W_c보다 클 수 있다. 에이전트 대기 및 도구 실행은 W_c와 M_c로 따로 저장한다.

그래프의 초기 구축 비용 H_init, 변경별 유지 비용 H_maint,c가 있다면 배치 N개 기준 상각 포함 평균 검토·유지 부담을 다음처럼 계산한다.

$$
\bar H_{\mathrm{amortized}}=\frac{H_{\mathrm{init}}+\sum_c(H_c+H_{\mathrm{maint},c})}{N}.
$$

수집이 자동이면 사람·분과 기계 비용을 구별하고 같은 활동을 두 번 합산하지 않는다. 온라인 시간과 종단간 시간 모두 보고한다. 수집을 다른 시점에 실행해도 전체 비용이 사라지지 않음을 유념한다. 이는 Ekstazi의 수집·선별·실행 구분에서 얻은 연구 설계상의 교훈이다.
출처: https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf

### 5.6 재현 실험의 순서와 holdout

[제안] 실험의 설정을 바꾸기 전에 다음을 문서와 실행 스크립트에 봉인한다.

1. 공개 데이터 버전·다운로드 URL·파일 해시, 프로젝트 목록, 정렬 규칙, 실험 소프트웨어와 에이전트 버전·프롬프트·도구 허용 목록.
2. SEOSS에서 요구사항/이슈-코드 링크 평가용 시간순 변경 표본을 선정한다. Defects4J와 SWE-bench에서 테스트 결과 양성 대리자료를 선정한다. 프로젝트별로 식별자를 정렬하고 시간 기준으로 분리한다. 데이터가 없다면 변경을 삭제하지 않고 결측 사유를 기록한다.
3. 예비 구간에서 그래프 유형·규칙을 만들고 검증 구간에서 보정한 뒤 최종 구간에서 고정한다. 예비/보정/최종은 예를 들어 시간순 60/20/20으로 분할할 수 있다(제안값, 경험 법칙으로 입증된 수치 아님). 저장소 전체를 남겨 두는 leave-one-project-out도 추가한다.
4. 실제 Django #30257을 사전에 지정된 별도 사례 후보로 삼는다. 이미 본 보고서 작성자가 원자료를 보았으므로 본 보고서 안에서 진정한 blind holdout 성능을 주장할 수 없다. 별도 실행 담당자에게 final test patch, post-cutoff review, 정답을 숨기고 규칙을 동결한 이후 평가한다. 공개 이력의 모델 사전학습 포함 여부는 not found이므로 LLM의 오염 없는 평가라고 주장하지 않는다.
5. 고정된 후보 변경으로 B0/B1/B2/P1/P2를 각각 실행한다. 동일한 base/candidate 및 당시 입력만 사용하며 그래프 갱신 비용도 측정한다. 순서 효과 방지를 위해 방법 실행·검토자 배정을 교차 균형화하고, 동일 검토자가 정답을 기억한 상태에서 연속 평가하지 않도록 한다.
6. 모든 팔의 선택 집합·의존 경로·상태 변경·확정 근거를 결과 보기 전에 기록한다. 그 후 독립 gold label과 비교한다. 보류 후 실행에서 실험자도 사용할 수 있도록 결과 파일에는 원본 URL, SHA, 실행 명령, 도구 버전, 로그 해시 및 개별 시간 기록을 남긴다.

SWE-bench 데이터 카드의 필드 정의: https://huggingface.co/datasets/princeton-nlp/SWE-bench/blob/main/README.md ; Defects4J 재현 조건: https://github.com/rjust/defects4j ; SEOSS 데이터: https://doi.org/10.7910/DVN/PDDZ4Q

### 5.7 Django 보류 실행의 구체 명령과 관측 범위

다음 셸은 공개 커밋에서 코드와 테스트 변경을 분리하는 재현 절차 제안이다. 아직 이 채팅에서 Django 저장소 전체 checkout 및 테스트 실행은 수행하지 않았다. 원 커밋의 환경 설정은 당시 문서 및 lock/config를 확인하고 격리된 컨테이너에 기록해야 한다. 아래 명령의 테스트 runner는 checkout에서 실행 가능 여부를 확인한 후 실제 기록한다.

~~~bash
git clone https://github.com/django/django.git django-d101
cd django-d101
FIX=cbf7e71558c94ce1c327b683768a18a25d82d197
BASE=$(git rev-parse "$FIX^")
git show --stat "$FIX"
git diff --name-status "$BASE" "$FIX"
git diff "$BASE" "$FIX" -- django/contrib/auth/validators.py > /tmp/d101-code.patch
git diff "$BASE" "$FIX" -- tests/auth_tests/test_validators.py > /tmp/d101-test.patch
git worktree add --detach ../d101-base "$BASE"
git worktree add --detach ../d101-fixed "$FIX"
# 환경을 고정한 뒤 d101-base에서 test patch만 적용:
# git apply /tmp/d101-test.patch
# 예: 해당 checkout에서 python tests/runtests.py auth_tests.test_validators
# 각 작업 트리에서 전체 테스트 및 선택 테스트를 동일 환경에서 수행
~~~

출처: https://github.com/django/django/commit/cbf7e71558c94ce1c327b683768a18a25d82d197 ; https://github.com/django/django/pull/11099/files ; https://code.djangoproject.com/ticket/30257

엄밀한 회귀 선택 평가에서 사후 추가된 오라클을 과거 기존 테스트로 취급하면 안 된다. 따라서 이 사례에서 변경 전부터 존재했던 테스트에 대한 영향 선택과, test_patch를 별도 새 검증 요구로 제시하는 실험을 구분한다. old+test_patch 대 fixed의 비교는 버그 수정 증거다. 패치 적용 시점보다 뒤의 검토 논의는 그래프 학습/선택에 쓰지 않는다. 전체 영향 산출물의 정답은 이슈 및 diff만으로 확정하지 않고 전체 auth 관련 테스트, 계약 문서, 사용 지점, 승인 범위의 별도 판정으로 만든다.

### 5.8 알고리즘의 최소 재현 예제 및 계산 예시

다음은 순회와 측정식의 작동을 확인하기 위한 가상 예제로, 공개 Django 프로젝트에서 측정한 값이 아니다. 시간 단가도 가정값이다. 고의적으로 요구사항 R1 → 구현 C1 → 테스트 T1 → 결과 E1 → 결정 D1 → 게시물 P1의 전이 영향이 있고, 비관련 R2→C2→T2가 있다고 설정한다. U는 전체 9개 논리 산출물, C={C1}, 가상 gold I*={C1,T1,E1,D1,P1}다.

~~~python
from collections import defaultdict, deque

U = {"R1","C1","T1","E1","D1","P1","R2","C2","T2"}
edges = [
    ("R1","C1"), ("C1","T1"), ("T1","E1"),
    ("E1","D1"), ("D1","P1"), ("R2","C2"), ("C2","T2")
]
C = {"C1"}
gold = {"C1","T1","E1","D1","P1"}

adj = defaultdict(set)
for u, v in edges:
    adj[u].add(v)

def closure(seeds):
    seen = set(seeds)
    q = deque(sorted(seeds))
    while q:
        for v in sorted(adj[q.popleft()]):
            if v not in seen:
                seen.add(v)
                q.append(v)
    return seen

direct = C | set().union(*(adj[x] for x in C))
arms = {"B0": U, "B1": direct, "P1": closure(C)}
for name, chosen in arms.items():
    tp = len(chosen & gold)
    fn = len(gold - chosen)
    fp = len(chosen - gold)
    print(name, len(chosen), tp, fn, fp, tp/len(gold))
~~~

수식·집합에 따른 예제 계산 결과(코드의 순회와 동일한 직접 계산; 사람 시간은 아래의 임의 가정으로 산출):

| 방법 | 선택 | TP | FN | FP | recall | 예시 사람·분 |
|---|---:|---:|---:|---:|---:|---:|
| B0 | 9 | 5 | 0 | 4 | 100% | 18 |
| B1 | 2 | 2 | 3 | 0 | 40% | 4 |
| P1 | 5 | 5 | 0 | 0 | 100% | 12 |

가정: 산출물당 확인 2분, P1 선별·검토 추가비 2분, B0/B1 추가비 0분. P1의 12분 = 5×2+2, B0의 18분 = 9×2. 절감 6분, 누락 0. 가상 비용이므로 P1의 실제 효과 또는 기대 효과로 인용하지 않는다. D1→P1 링크 하나가 누락되고 fallback이 없다면 P1이 P1(게시물)을 놓쳐 FN=1이 된다. 이 반례가 보여주는 것은 완전한 경로 또는 안전한 fallback의 중요성이지 실제 누락률이 아니다.

### 5.9 짝 비교와 불확실성

같은 변경에 각 방법을 적용하고 변경 단위 차이를 계산한다(D101 식 13).

$$
\Delta FN_c=FN_{P,c}-FN_{B,c},\qquad
\Delta H_c=H_{P,c}-H_{B,c},\qquad
\overline{\Delta H}=\frac{1}{N}\sum_{c=1}^N\Delta H_c.
$$

ΔFN의 단위는 개/변경, ΔH의 단위는 사람·분/변경이다. 음수 ΔH는 절감을 뜻한다. 개별 비율의 평균과 전체 시간 비율을 혼동하지 않는다. 상대 시간 절감은 (ΣH_B−ΣH_P)/ΣH_B로 정의한다. denominator가 0이면 NA다.

[제안] 독립 변경 또는 프로젝트/변경 군집을 재표집하는 짝 bootstrap으로 차이의 구간을 제시하고, 변경의 의존성이 크면 프로젝트/시간 블록을 단위로 한다. 95% 구간을 사용하는 경우 사전에 등록하고 변경 수, 표본 구간, seed, 재표집 단위, 실패·누락 사례를 공개한다. 작은 표본에서는 구간이 넓을 수 있으므로 결과가 모호하면 우월로 판정하지 않는다.

누락 사건을 변경 단위 이항사건으로 단순화할 때, 서로 독립이고 사건 확률이 동일하다는 가정 아래 N건 모두 무누락일 확률은 (1-p)^N이다. 이를 α에 맞추면 무누락 관측의 단측 상한은 다음과 같이 직접 도출된다(D101 식 14).

$$
p_{\mathrm{upper}}=1-\alpha^{1/N}.
$$

p는 변경당 적어도 한 건 누락 확률이다. α=0.05라면 30건 연속 무누락이어도 상한은 약 9.5%, 100건은 약 3.0%, 300건은 약 1.0%다(수식의 산술 예제, 공개 프로젝트 실측값 아님). 서로 유사한 반복 변경에 이를 적용하면 독립성 가정이 무너질 수 있다. 0건 누락 관측은 무조건적 안전성 증명이 아니다.

### 5.10 채택과 기각 조건

[제안] 수치 한계는 프로젝트 소유자가 판정 계약으로 결정해야 한다. 본 보고서는 임의의 10% 또는 20% 시간 이득을 필수 문턱으로 확정하지 않는다.

| 판정 | 사전 정의 조건 |
|---|---|
| 보수적 P1의 안전성 주장 기각 | 독립 정답이 확인한 필수 또는 실제 영향 산출물 누락이 단 한 건이라도 발생하고 해당 방법이 이를 current/검증 불필요로 통과시킴 |
| 기존 방법 대비 채택 기각 | 누락 차이가 허용 한계를 초과하거나, 중요 누락이 생기거나, 현재성 감사 오류가 증가 |
| 효율 우월성 미입증 | 전체 수집·유지·검토 비용을 포함한 시간 차이 구간이 0을 포함하거나 절감 요구를 충족하지 못함 |
| P2 조기 가지치기 기각 | 계약 동등성 검사에서 같다고 선언했으나 전수 검증에서 달라지는 결과나 판정이 발견됨 |
| 결정 복원 방법 기각 | 출처 없는 확정 판단 또는 숨긴 정답과 충돌하는 확정 증가; 복원 수치가 좋아져도 근거 정확도 악화 |
| 데이터 부족 | gold 불충분, 환경 복원 실패, 원출처 불명, 시간 미기록 → unknown 또는 not found; 성공으로 세지 않음 |
| 채택 | 기존 운용 대비 안전 조건을 충족하고 종단간 효율 개선이 독립 보류 평가에서 확인됨 |

누락 허용치와 시간 이득은 프로젝트별로 고정한다. 위험성이 높으면 전수/필수 검증으로 되돌리는 규칙을 보존한다. 독립 보류 사례 하나를 통과했다고 전체 시스템에 대해 채택하지 않는다.

### 5.11 실패 시나리오를 반드시 시험한다

[제안] 정상 사례만 측정하지 말고 아래 검증 과제를 포함한다. 각 항목에서 실제 변경 전의 근거를 재사용시키려 시도한 뒤 선택법이 stale 또는 unknown을 정확히 표시하는지 확인한다.

| 고장 주입 또는 변경 | 기대 |
|---|---|
| 요구사항 문구나 허용 범위 변경, 코드 불변 | 관련 테스트 오라클·판정 근거 보류 |
| 직접 연결 하나 삭제, 전이 경로만 남김 | 간접 영향 포함 |
| 외부 데이터·컴파일러·모델·프롬프트 버전 변경 | 관련 실행 근거 보류, 범위 불명 시 확대 |
| 테스트 통과 후 테스트 절차/판정 계약 변경 | 이전 pass 현재 사용 금지 |
| 원문 링크 끊김, 보존 digest 일치 복제본 존재 | 원 URL 상태와 원문 보존 상태 구분 |
| 원문 해시 불일치 또는 근거 범위 축소 | stale/unknown, 자동 확정 금지 |
| 승인 이후 diff 변경 | 기존 승인 효력 재평가 |
| 사후 에이전트가 결정 이유를 새로 만들어냄 | 원래 근거 not found 또는 inferred로 표시 |
| 무관한 주석 변경, 검증된 동일 결과 | 조건 충족 시 해당 가지 조기 종료 |
| 삭제·이름 변경·순환 링크·공통 의존성 | 삭제 흔적 보존·재귀 종료·필수 범위 검토 |

관련 근거: https://bazel.build/reference/skyframe ; https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets ; https://www.w3.org/TR/prov-constraints/ ; https://slsa.dev/spec/v1.2/build-provenance

## 6. D101 구현 권고: 지식 원장과 감사 출력

### 6.1 최소 기능

[제안] 원장에 immutable snapshot, artifact, version, typed dependency, evidence, evidence applicability, decision, review activity, publication을 구분한다. 현재 화면에서 산출물 상태와 결정 상태, 증거 현재성을 한 색으로 덮어쓰지 않는다.

최소 레코드 예시(설계 예이며 실제 저장소의 현 스키마를 확인한 것은 아니다).

~~~yaml
change:
  id: C-001
  base: "<commit>"
  candidate: "<commit>"
  observed_at: "<UTC>"
  changed:
    - "<artifact-id>@<version>"
  graph_version: "<digest>"
  selection_rule_version: "<digest>"
  affected:
    - id: "<artifact-id>"
      status: revalidation_required
      reason_paths:
        - ["requirement", "test_spec", "test_result"]
      evidence:
        previous: "<evidence-id>@<version>"
        current: null
      missing_dependencies: []
  review:
    verdict: pending
    authority: "<reviewer-id>"
    rule_version: "<digest>"
~~~

변경 기록은 왜 선택했는지 증명 경로와 왜 생략했는지의 동등성·범위 근거를 포함한다. 생성 활동은 원문 링크와 해시를 기록하고 실제 승인 또는 테스트 결과를 대체하지 않는다. 현재성 상태가 바뀌면 이후 판정과 게시물에 전달한다. 공개 출처는 가변 URL과 별도로 원문 보존·해시·접근 조건을 기록한다.
관련 근거: https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/build-provenance ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695459/SWE-080%2B-%2BTrack%2Band%2BEvaluate%2BChanges

### 6.2 운영 감사 지표

개발 관리용 현황판에 다음 세 종류의 비율을 구분한다(D101 지표 정의).

$$
C_{\mathrm{evidence}}=\frac{\#\{\text{현재 기준선에서 적격 근거가 존재하는 필수 주장}\}}{\#\{\text{필수 주장}\}},
\qquad
C_{\mathrm{pass}}=\frac{\#\{\text{필수 주장 중 현재 적합}\}}{\#\{\text{필수 주장}\}}.
$$

현재 근거가 실패를 보여주더라도 첫 지표에는 포함될 수 있지만 두 번째에는 포함되지 않는다.

$$
C_{\mathrm{trace}}=\frac{\#\{\text{정해진 필수 연결 유형을 모두 충족한 산출물}\}}{\#\{\text{연결 의무가 있는 산출물}\}}.
$$

이는 그래프 완전성의 관리 지표이지 실제 모든 영향 관계가 발견되었다는 증명은 아니다. 실제 링크 정답을 독립 표본 감사하여 precision/recall을 추가한다.

$$
C_{\mathrm{audit}}=\frac{\#\{\text{원출처·버전·판정 근거가 검증된 결정}\}}{\#\{\text{감사 대상 결정}\}}.
$$

비율은 모두 무차원이며 분모 0은 NA다. 별도로 오래된 증거 수, unknown 수, missing 수, 미연결 산출물 수, 차단된 결정 수, 사람·분/변경과 검증 대기 시간을 표시한다. 근거의 age(현재−관측 시각)는 일/시간으로 기록하되 같은 나이의 두 근거를 동일한 상태라고 판단하지 않는다. 외부 계약의 만료일이 있을 때만 해당 규칙에 TTL을 적용한다. 보편 TTL: not found.

### 6.3 도입 단계

- 1단계: 현재 운영 방식 B2, 변경별 U, 실제 시간 수집, 원출처 불변 식별과 증거 상태를 먼저 기록.
- 2단계: typed impact graph 및 전이 폐쇄 P1을 shadow mode로 돌린다. 실제 운영 선택을 아직 줄이지 않는다.
- 3단계: 독립 표본 감사와 전체 테스트 비교로 누락 경로를 수정한다. 모르는 입력은 fallback 처리한다.
- 4단계: 동등성 기반 P2를 별도 팔로 검증하고, 기존 운용과 보류 사례에서 충분한 증거를 확보한 후 승인.
- 5단계: 결정 복원과 현재성 감사를 지속한다. 확률 기반 생략은 마지막 단계이며 안전·근거 필수 조건에 예외를 만들지 않는다.

각 단계의 시작·중단·승격 기준은 5절의 판정 계약을 적용한다. 자동화 적용 가능성의 문헌 근거는 충분하나, 이 프로젝트에서 특정 절감률이 성립하는지는 미측정이다.
관련 근거: https://digitalcommons.unl.edu/csearticles/11/ ; https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf ; https://bazel.build/reference/skyframe ; https://people.cs.umass.edu/~brun/pubs/pubs/Shahbazian18icsa.pdf

## 7. 출처 확인 수준과 남은 한계

이번 조사는 일반 웹 검색에서 안전한 RTS 논문, Ekstazi 원 논문, Goknil 등 요구사항 연구 공개 PDF 텍스트, RecovAr 원 논문, W3C PROV 문서, SLSA v1.2, Bazel 문서, NASA 지침, ADR 원 제안, 데이터 카드, 실제 Django 티켓/PR/커밋을 읽어 주요 주장과 수치의 근거를 확인했다. 안전한 RTS, Ekstazi, RecovAr의 PDF 첫 페이지도 확인했다. Goknil 원 PDF는 텍스트를 읽었으나 페이지 이미지 로딩 실패. 일부 출판사 전문, ISO 42010:2022 전문, OpenReview 페이지(브라우저 확인 화면), Dataverse DOI 직접 재접속, Figshare 파일 직접 접속은 제한되었다. 따라서 접근 가능한 기관 초록·공개 원문·공식 카탈로그로 보완했으며 미확인 전문에서 숫자나 규범 조항을 만들어 넣지 않았다.

특히 Mäder/Egyed(2015)의 24% 및 50%는 연구기관 공개 초록의 관측이다. 전체 원자료, 개별 표본의 분 단위 검토시간, 이 프로젝트에 대한 동일 효과: not found. Facebook의 결과는 그 회사의 테스트 운영 사례이지 모든 개발 산출물에 대한 재현율이 아니다. RecovAr의 회수율은 정제 전후 크게 다르며 대리 지표라는 점을 그대로 기록했다. 출처: https://research.jku.at/en/publications/do-developers-benefit-from-requirements-traceability-when-evolvin/ ; https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/ ; https://people.cs.umass.edu/~brun/pubs/pubs/Shahbazian18icsa.pdf

수행한 것은 문헌·공개 자료 검토 및 공개 patch의 정규식 동작에 대한 소규모 직접 실행이다. 전체 벤치마크를 다운로드하여 B0~P2를 실행하거나 사람 검토 실험을 시행하지는 않았다. D101 실제 변경당 누락 수·검토시간, CI 재실행 결과, 독립 보류 성능: not found. 이 보고서의 예시 숫자와 실험 설계는 채택된 성능 수치가 아니다. 본 보고서에서는 해당 프로젝트의 구체적인 내부 그래프 스키마·운영 규칙을 가정으로 새로 설계했으며, 저장소의 다른 파일을 읽어 기존 설계를 검증했다고 주장하지 않는다.

## 8. 권고–근거 URL 대응표 (최종)

| ID | 권고 | 근거 수준 / 직접 지지하는 범위 | 출처 URL (전문 주소) |
|---|---|---|---|
| D101-R01 | 변경 단위를 base/candidate SHA 및 결정 시각으로 고정 | 표준·실무: 형상 항목과 버전, 원문 고정 | https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter5 ; https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files |
| D101-R02 | 요구사항·설계·코드·테스트의 양방향 추적 및 변경 영향 평가 | NASA 요구·지침, D101 적용 | https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695435/SWE-053%2B-%2BManage%2BRequirements%2BChanges ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695459/SWE-080%2B-%2BTrack%2Band%2BEvaluate%2BChanges ; https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604549/SWE-072%2B-%2BBidirectional%2BTraceability%2BBetween%2BSoftware%2BTest%2BProcedures%2Band%2BSoftware%2BRequirements |
| D101-R03 | 직접 링크뿐 아니라 역의존성 전이 폐쇄, 이전/후보 그래프 결합 | 공개 증분 빌드 원리 + D101 확장 | https://bazel.build/reference/skyframe ; https://bazel.build/query/language ; https://doi.org/10.1145/3236774 |
| D101-R04 | 간선의 타입·변경 의미를 구분하고 미확인 입력은 fallback | 요구 변경 전파 원 연구 및 조건부 RTS | https://doi.org/10.1016/j.infsof.2014.03.002 ; https://publications.uni.lu/bitstream/10993/16320/1/1-s2.0-S0950584914000615-main.pdf ; https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf |
| D101-R05 | 신규·미확인·필수 테스트는 자동 생략 금지, 안전한 RTS 우선 | 기존 테스트 범위에 대한 조건부 증명, 동적 파일 의존 실증 | https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf ; https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf |
| D101-R06 | evidence entity와 현재 적용성의 별도 상태, 원 이력 보존 | W3C 표준의 출처·무효화·일관성 | https://www.w3.org/TR/prov-dm/ ; https://www.w3.org/TR/prov-constraints/ |
| D101-R07 | subject/입력/환경/절차 manifest와 digest 대조, 배포 근거 확인 | SLSA 규격, 형상관리 | https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter5 |
| D101-R08 | 승인 이후 diff 변경에 대한 재승인, 과거 승인 보존 | 공개 실무 기능 | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets |
| D101-R09 | 검증된 값·계약 동등성에 한해 change pruning | Bazel 공개 구현, 사람 판단으로의 확대는 제안 | https://bazel.build/reference/skyframe |
| D101-R10 | 결정 맥락·선택·근거·결과를 버전별 기록하고 숨긴 결정 복원 평가 | ADR 실무, RecovAr 원 연구 | https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions ; https://www.iso.org/standard/74393.html ; https://people.cs.umass.edu/~brun/pubs/pubs/Shahbazian18icsa.pdf |
| D101-R11 | 검토시간 이득은 독립 실험에서 확인, 수집·유지 비용 포함 | 유지보수 과제 및 RTS 실증; 직접 전이 금지 | https://doi.org/10.1007/s10664-014-9314-z ; https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf ; https://doi.org/10.1016/j.infsof.2009.07.001 |
| D101-R12 | 선택한 실패 테스트 비율과 실패 변경 검출률 구분; 위험 기반 생략은 후순위 | Facebook 실증, 조건부 방법 | https://doi.org/10.1109/ICSE-SEIP.2019.00018 ; https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/ |
| D101-R13 | SEOSS로 요구사항·코드 추적 회복 검증 | 공개 데이터·논문 | https://doi.org/10.7910/DVN/PDDZ4Q ; https://doi.org/10.1016/j.dib.2019.104005 |
| D101-R14 | Defects4J·SWE-bench로 고정된 코드/테스트 변화 검증 | 공개 재현 인프라와 데이터 스키마 | https://github.com/rjust/defects4j ; https://arxiv.org/abs/2310.06770 ; https://huggingface.co/datasets/princeton-nlp/SWE-bench/blob/main/README.md |
| D101-R15 | CI 이력은 TravisTorrent 등으로 보완하고 원 로그·보존 기간 확인 | 공개 CI 데이터·공식 보존 정책 | https://gousios.org/bibliography/BGZ17a.html ; https://figshare.com/articles/dataset/TravisTorrent/19314170 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0002873971 ; https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository |
| D101-R16 | 실제 보류 후보 Django의 요구·패치·검토 이유를 분리해 평가 | 직접 확인한 실제 사례, 전체 실험은 미실행 | https://code.djangoproject.com/ticket/30257 ; https://github.com/django/django/pull/11099 ; https://github.com/django/django/pull/11099/files ; https://github.com/django/django/commit/cbf7e71558c94ce1c327b683768a18a25d82d197 |
| D101-R17 | 전수·직접·현재 운용·전이 선택을 같은 변경에서 비교, 누락·시간을 사전 계약으로 판정 | 기존 RTS 평가 틀 + D101 실험 제안 | https://bowringj.people.charleston.edu/classes/csis%20602/section%20fall%202007/rothermel94framework.pdf ; https://digitalcommons.unl.edu/csearticles/11/ ; https://doi.org/10.1016/j.infsof.2009.07.001 |
| D101-R18 | 근거 없는 확정 방지 및 출처 불명은 unknown/not found | PROV 일관성과 RecovAr의 실제 복원 한계 | https://www.w3.org/TR/prov-constraints/ ; https://people.cs.umass.edu/~brun/pubs/pubs/Shahbazian18icsa.pdf |
