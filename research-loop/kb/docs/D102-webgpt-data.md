---
id: D102-webgpt-data
question_id: D102
domain: development-management
source: webgpt-data
title: 시험 통과와 채택 결정이 분리된 기록의 감사
origin: platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md — 화면 확인·독립 검토·채택 근거가 다른 과거 판정
---
# D102 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D102 연구 보고서 — 과거 개발 기록에서 복원한 채택 판정을 검증할 수 있는 공개 자료

조사 기준일: 2026-11-29. 관점: 공개 데이터, 벤치마크 인스턴스, 오픈소스 도구, 재현 패키지, 학술 데이터 경진대회. 일반 채팅과 웹 검색으로 조사했다. Deep Research 미사용.

비교 대상: 같은 저장소 master의 research-loop/results/D102/webgpt.md (읽은 blob SHA 4fe4099323db1e538ef8ffe2c50528305434ecd4, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D102/webgpt.md). 기존 보고서의 PEP 여섯 사례, ADR 데이터셋, AIDev, SWE-bench Verified, 표준 중심 설명을 다시 열거하지 않는다. 대신 새로운 공개 판정 사건, 원시 검토 수정본, 시험 오라클, 시간별 아카이브 및 재검증 도구를 연결하는 실험 자료에 집중한다.

## 0. 요약: 하나의 공개 데이터셋으로는 검증하지 말 것

**가장 중요한 결과는 서로 다른 정답의 조합이 필요하다는 것이다.**

- Swift Evolution은 결정권자가 발표한 결정과 제안 문서, 구현 링크, 공개 버전이 연결된 사례를 제공한다. 특히 보류에서 수정 요청 또는 거절로 변경된 사례와 구현 PR이 있지만 거절된 사례가 있다. 역사적 채택 라벨 복원의 작은 외부 시험에 가장 직접적이다. https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724 ; https://forums.swift.org/t/rejected-se-0534-opt-in-exact-matching-for-version-identifiers/88571
- CROP은 실제 코드 검토 당시의 중간·폐기 수정본을 복원한 데이터를 제공한다. 이를 이용하면 최종 main만 남아 있을 때 놓치는 증거와 검토 대상 버전 불일치를 검사할 수 있다. https://crop-repo.github.io/ ; https://zenodo.org/records/3599150
- Defects4J와 QuixBugs 재현 패키지는 시험을 통과한 코드가 반드시 올바른 것은 아니라는 사실을 실행 또는 판정 데이터로 검증하는 데 유용하다. https://github.com/rjust/defects4j ; https://doi.org/10.1016/j.jss.2020.110825 ; https://github.com/ASSERT-KTH/quixbugs-experiment
- DevGPT는 AI 대화와 개발 기록의 연결을, TravisTorrent는 빌드와 커밋 연결 및 결측을, Software Heritage는 소스의 관측 시점과 불변 식별을 검증하는 자료다. 어느 것도 자체적으로 프로젝트의 최종 채택 의사를 정답으로 제공하지 않는다. https://github.com/NAIST-SE/DevGPT ; https://testroots.github.io/travistorrent-site/ ; https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html
- Gerrit의 검토 규칙, Ekstazi의 선택 회귀시험, Rekor의 공개 투명성 로그는 감사 방법의 실제 구현과 대조할 수 있는 오픈소스 레퍼런스다. https://gerrit-review.googlesource.com/Documentation/config-submit-requirements.html ; https://github.com/gliga/ekstazi ; https://docs.sigstore.dev/logging/overview/

**not found:** 정확히 D102의 대상(에이전트 개발에서 기록된 채택 라벨)을 대상으로 결정권자의 날짜별 판정, 당시 정책, 요구사항, 테스트 전체 실행 및 결과, 배포 바이너리 digest, 검토자 독립성, 독립 감사자별 원 판정까지 전부 공개하고, 별도 검증 분할 및 FAR과 일치도를 발표한 완결형 데이터셋.

본 조사에서 제안하는 전략은 공개 자료로 각 모듈의 반례와 오류를 먼저 재현하고, 내부 과거 채택 기록에 대해 권한 있는 사람의 독립 판정 표본을 별도로 만드는 것이다. 외부 자료의 수치와 내부 성능을 동일시하지 않는다.

### 0.1 조사 및 증거 수준

- 확립: 공식 결정 원문, 공개 저장소의 관측 사실, 데이터 배포자가 명시한 레코드 수·형식·실험 조건 및 정식 표준의 적용 범위. 단, 연구 저자의 성능 측정은 그 연구 조건에서 확인된 결과이지 모든 환경에서 성립하는 정리라는 뜻이 아니다.
- 일반 관행: 공개 forge의 리뷰·시험·병합·릴리스 메타데이터를 결합하거나 재현 패키지를 사용하여 시험할 수 있다. 각 필드의 실제 의미는 프로젝트 설정과 데이터 버전에 의존한다.
- 제안/미검증: 아래의 D102 복원 규칙, 품질 게이트, 샘플 분할, 가설, 임시 판정 기준. 역사적 채택 오류율의 보편적 수치, 데이터셋 간 교환 가능한 가중치: not found.
- 검색 범위: Swift Evolution 공식 저장소·포럼·릴리스, MSR 데이터 쇼케이스 및 Mining Challenge, Zenodo/Figshare 배포 페이지, 연구자 프로젝트 저장소, 프로그램 자동 수리 벤치마크, Gerrit 공식 설정 문서, 소스 아카이브 및 서명 로그. 공개 HTML 원문 및 접근 가능한 서지·초록과 데이터 설명을 확인했다. 대규모 압축 파일 전체 다운로드, Java/Swift 컴파일, 외부 시험 실행, 실제 아티팩트 서명 검증은 수행하지 않았다. 접근 제한 또는 확인되지 않은 항목은 명시했다.
- 가정: 채택은 내부 권한자가 정해진 범위의 제안·변경·실험 결론을 받아들인 사건이다. 고객의 실제 사용률은 이 보고서의 대상이 아니다. 우리 프로젝트의 권한 규칙·기존 감사원장·독립 감사자 판정은 제공되지 않았으므로 임의로 채우지 않는다.

## 1. (a) 공개 자료로부터 관측 가능한 대상 및 시간

### 1.1 자료에서 정답으로 사용할 수 있는 단위를 분리

| 관측 단위 | 정답 또는 관측치 | 식별자·시간 | 대표 공개 자료 |
|---|---|---|---|
| 설계 제안의 결정 사건 | 공식 위원회의 수락·거절·재검토 요청 | proposal ID, revision, 결정 공지일 | https://github.com/swiftlang/swift-evolution ; https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724 |
| 코드 검토 수정본 | 리뷰 상태·논의·수정 전후 코드 | review number, revision number, change ID, 재구성 commit | https://crop-repo.github.io/ |
| 빌드 또는 테스트 실행 | 로그에 관측된 실행 결과 | CI build ID, commit, run/attempt, 환경 | https://testroots.github.io/travistorrent-site/ ; https://github.com/rjust/defects4j |
| 수리 후보의 의미적 적합성 | 원 시험 통과 여부와 추가 시험/수작업 판정 | bug ID, candidate patch, oracle version | https://doi.org/10.1016/j.jss.2020.110825 |
| AI 대화 연결 | 공개 대화 URL, 참조 위치, 시각, 코드 SHA | conversation link, reference, snapshot | https://github.com/NAIST-SE/DevGPT |
| 공개 소스·릴리스 관측 | 특정 시점 크롤링에서 관측된 객체 및 참조 | origin, visit, snapshot, SWHID | https://www.softwareheritage.org/ ; https://www.iso.org/standard/89985.html |
| 서명된 공급망 주장 | 특정 바이트 또는 digest에 관한 서명 및 로그 포함 | artifact digest, signer, entry | https://docs.sigstore.dev/logging/overview/ |

한 사건을 여러 증거 행으로 만들더라도 사건 수의 분모가 늘어나지 않도록 한다. 본 연구에서 제안하는 기본 행은 다음과 같다.

$$i=(project,proposal,revision,scope,decision\_event)$$

프로젝트·제안·수정본·채택 범위·결정 사건 식별자를 가진다. 관측 시각은 UTC 또는 원문 시간대 포함 timestamp, 원문 날짜까지만 신뢰할 수 있으면 day precision이다. 결정 실제 일시와 발표일은 별개다. 예를 들어 SE-0434는 문서 상태가 먼저 변경되었고 공식 공지가 늦었다는 설명이 있다. https://forums.swift.org/t/se-0434-usability-of-global-actor-isolated-types/71187 ; https://forums.swift.org/t/accepted-se-0434-usability-of-global-actor-isolated-types/72743

관측된 발표 기준 판정 $Y_i\in\{A,R,D,U\}$: A=해당 범위 수락, R=거절, D=미수락 상태에서 명시적 보류·수정 요청, U=확정 근거 없음. 철회·대체·재승인은 새 사건으로 저장한다. Swift의 문서 상태에는 추가적인 Withdrawn, Previewing, Implemented 등의 구별이 있으므로 본 과제의 네 범주로의 변환 규칙은 연구자가 명시한다. 원 상태는 보존한다. https://github.com/swiftlang/swift-evolution/blob/main/process.md

### 1.2 두 가지 과제를 별개로 평가한다

직접 복원 과제 A: 당시 공개된 권한 있는 결정 원문을 찾고 범위·대상·날짜를 정확하게 추출한다. 원문이 입력에 포함되면 내용 추출과 연결 감사이지 의사결정 예측은 아니다. 간접 감사 과제 B: 결정 원문 및 그 결론을 직접 복사한 상태 헤더를 감추고 시험·검토·릴리스에서 정답을 추론할 수 있는지 검사한다. B에서 직접 근거가 없으면 U가 정상적인 결과일 수 있다.

$$E_i(\tau)=\{e: a(e)\leq\tau,\ id(e)\sim i,\ available(e)=1\}$$

$a(e)$는 증거의 입증 가능한 공개·가용 시각, $\tau$는 기준 시각, $id(e)\sim i$는 버전과 범위 연결 확인 여부다. 날짜 불명은 기준 이전으로 간주하지 않는다. $available$은 실제 바이트 또는 원문 접근 확인의 이진 값이며, 접근 불명은 별도로 기록한다. 소스 스냅샷은 관측의 하한/상한을 줄 수 있으나 실제 첫 공개 순간은 아니다. Software Heritage의 visit/snapshot 기록과 DevGPT의 DateOfAccess는 이 구분을 구현할 수 있는 예다. https://www.softwareheritage.org/ ; https://github.com/NAIST-SE/DevGPT

### 1.3 결정 근거와 감사 품질을 분리

추천 저장 필드: observed_label, recovered_label, announced_at, effective_at, decision_source_locator, source_revision, source_digest, scope, test_run_ids, review_revision, reviewer_independence, release_ids, artifact_digests, freshness_status, missing_reason. 이는 설계 제안이다. 아래 자료별로 어떤 필드를 실제로 검증할 수 있는지 확인한다.

## 2. (b)(d) 가장 직접적인 판정 원장: Swift Evolution

### 2.1 획득 및 재사용

| 항목 | 접근·라이선스·크기 | 검증 범위와 제한 |
|---|---|---|
| Swift Evolution 원본 저장소 | git clone https://github.com/swiftlang/swift-evolution.git ; Apache-2.0 및 LICENSE.txt의 예외·조건 확인 https://github.com/swiftlang/swift-evolution/blob/main/LICENSE.txt | 제안·상태·리뷰 링크·이전 수정본·일부 구현 링크. 현재 main은 역사적 snapshot이 아니므로 git log와 commit 고정 필요. |
| 공식 대시보드 | https://www.swift.org/swift-evolution/ ; 조사 중 표시된 566 proposals(대시보드의 동적 집계, 고정 모집단 아님) | 탐색과 초기 모집단 구성. 전수 JSON 다운로드 후 해시 검증은 미실행. |
| 메타데이터 JSON | https://download.swift.org/swift-evolution/v1/evolution.json ; 새 주소 및 전환 공지 https://forums.swift.org/t/swift-evolution-metadata-transition-completed/71387 | 최신 메타데이터의 자동 구조화. JSON 자체의 별도 배포 라이선스와 조사 시점의 byte size: not found. 저장소 라이선스를 포럼 글 전체에 확장하지 않는다. |
| 공식 추출기 | https://github.com/swiftlang/swift-evolution-metadata-extractor ; https://github.com/swiftlang/swift-evolution-metadata-extractor/blob/main/LICENSE.txt ; Apache-2.0 및 명시 예외 | 실행 파일과 Swift JSON 모델 라이브러리. 기본 실행은 현재 main과 이전 메타데이터를 이용한다. 과거 재현 시 입력 커밋, 추출기 버전, 원본 포럼 스냅샷 고정이 필요하다. 정확한 바이너리 크기: not found. |
| 공식 포럼·릴리스 | https://forums.swift.org/ ; https://www.swift.org/blog/announcing-swift-6/ ; https://www.swift.org/blog/swift-6.1-released/ | 결정자·공지일·논의·제품 공개 날짜. 포럼은 공개 열람 가능하지만 대량 재배포용 오픈 데이터 라이선스는 not found; 포럼 약관 https://forums.swift.org/tos 확인. 글의 현재 내용이 과거에 수정됐을 수 있다. |

공식 프로세스는 설계 검토와 코드 구현 검토를 구분하고, 공개 의견을 단순 투표로 합산하지 않으며, 권한 있는 작업 그룹이 결정을 내리는 구조를 명시한다. 프로토타입을 요구하는 언어/표준 라이브러리 제안도 있기 때문에 프로토타입 존재는 수락의 필요충분조건이 아니다. 구체 정책은 시대·영역에 따라 확인한다. https://github.com/swiftlang/swift-evolution/blob/main/process.md

James Dempsey의 2024년 공식 메타데이터 전환 논의에는 이전 스키마의 추출 일시·저장소 SHA 등 결여와 새로운 토론 링크 구조가 설명되어 있다. 이는 우리의 레거시 판정 원장을 스키마 버전별로 관리해야 하는 직접적인 구현 참고다. https://forums.swift.org/t/swift-evolution-metadata-proposed-changes/70779

### 2.2 권한 있는 판정 사건 표본 9건

아래 표는 프로젝트 권한자의 공개 판정을 조사자가 구조화한 작은 fixture다. 두 독립 감사자가 작성한 gold는 아니다. 2022년 6건은 한 공지에서 나온 사건군이므로 통계적으로 독립이라고 볼 수 없다. 날짜는 원문 게시일(day precision), 비공개 의결 실제 시각은 not found. 단위는 제안별 판정 사건, 범위는 제안 자체의 승인이지 코드 배포의 승인 또는 사용률이 아니다. 제안 문서의 현재 헤더도 대조했다.

| 사건 ID | 공지일 | 판정 Y | 문서에서 관측한 상태 및 산출물 | 결정 원문 URL |
|---|---|---|---|---|
| SE-0018 | 2022-10-07 | D | Returned for revision. https://github.com/swiftlang/swift-evolution/blob/main/proposals/0018-flexible-memberwise-initialization.md | https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724 |
| SE-0078 | 2022-10-07 | D | Returned for revision; 외부 Swift Algorithms 패키지에 기능이 있지만 표준 라이브러리 채택은 미확정. https://github.com/swiftlang/swift-evolution/blob/main/proposals/0078-rotate-algorithm.md | https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724 |
| SE-0090 | 2022-10-07 | D | Returned for revision. https://github.com/swiftlang/swift-evolution/blob/main/proposals/0090-remove-dot-self.md | https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724 |
| SE-0026 | 2022-10-07 | R | Rejected. https://github.com/swiftlang/swift-evolution/blob/main/proposals/0026-abstract-classes-and-methods.md | https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724 |
| SE-0058 | 2022-10-07 | R | Rejected. https://github.com/swiftlang/swift-evolution/blob/main/proposals/0058-objectivecbridgeable.md | https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724 |
| SE-0083 | 2022-10-07 | R | Rejected. https://github.com/swiftlang/swift-evolution/blob/main/proposals/0083-remove-bridging-from-dynamic-casts.md | https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724 |
| SE-0434 | 2024-06-25 | A | Implemented (Swift 6.0), 명확화 문단 요청 및 늦은 공지. https://github.com/swiftlang/swift-evolution/blob/main/proposals/0434-global-actor-isolated-types-usability.md ; https://www.swift.org/blog/announcing-swift-6/ | https://forums.swift.org/t/accepted-se-0434-usability-of-global-actor-isolated-types/72743 |
| SE-0449 | 2024-10-22 | A | Implemented (Swift 6.1), 제품 공개 2025-03-31. https://github.com/swiftlang/swift-evolution/blob/main/proposals/0449-nonisolated-for-global-actor-cutoff.md ; https://www.swift.org/blog/swift-6.1-released/ | https://forums.swift.org/t/accepted-se-0449-allow-nonisolated-to-prevent-global-actor-interference/75539 |
| SE-0534 | 2026-07-27 | R | Rejected; 별도 API의 구현 PR 및 관련 버그 링크가 있음. https://github.com/swiftlang/swift-evolution/blob/main/proposals/0534-swiftpm-exact-literal-version-matching.md ; https://github.com/swiftlang/swift-package-manager/pull/9812 | https://forums.swift.org/t/rejected-se-0534-opt-in-exact-matching-for-version-identifiers/88571 |

2022년 공지에서 John McCall(Language Workgroup Chair)은 이전 미결 여섯 제안 중 세 건을 수정 검토 대상으로 돌리고 세 건을 거절했다. 이를 단순히 A/R 이진화하여 나머지를 거절로 넣지 않는다. 2024년 수락 두 건과 2026년 거절 한 건을 시간 보류 사례로 사용한다.

구체적 반례:

1. SE-0078은 다른 패키지에서 기능을 이용할 수 있는 것과 표준 라이브러리 포함 승인 여부가 다름을 보여준다. 범위가 다른 공개 산출물은 해당 제안의 릴리스 증거로 승격하지 않는다. https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724
2. SE-0434는 상태 변경이 공지보다 앞서고 위원회가 이미 수락으로 간주했다는 설명이 있다. 공개 공지 이전의 정확한 의결 시점을 단순히 추정하지 않는다. https://forums.swift.org/t/se-0434-usability-of-global-actor-isolated-types/71187
3. SE-0534의 구현 PR에는 2026-03-16의 pending evolution proposal 라벨과 2026-03-29의 ready for review 활동이 보인다. 이후 2026-07-27 거절 결정은 새 API 대신 기존 동작의 버그 수정 방향을 선호했다. 기능 구현·리뷰 요청·테스트 코드 작성·문제 해결 의도가 있어도 특정 제안의 수락을 의미하지 않는다. PR의 모든 테스트가 통과했다는 증거는 이번에 확인하지 못했다(not found). https://github.com/swiftlang/swift-package-manager/pull/9812 ; https://forums.swift.org/t/rejected-se-0534-opt-in-exact-matching-for-version-identifiers/88571
4. SE-0434와 SE-0449의 제품 버전 공개와 결정 공지는 각각 다른 날짜다. 날짜(일 단위)로 계산하면 공지에서 제품 공개까지 각각 84일과 160일이다. 이는 위 두 사건에 한정된 달력 차이이며 제품 전체 릴리스 지연의 표본 추정값이 아니다. 기능별 실제 배포 바이너리 digest와 검증 실행 로그: not found. https://forums.swift.org/t/accepted-se-0434-usability-of-global-actor-isolated-types/72743 ; https://www.swift.org/blog/announcing-swift-6/ ; https://forums.swift.org/t/accepted-se-0449-allow-nonisolated-to-prevent-global-actor-interference/75539 ; https://www.swift.org/blog/swift-6.1-released/

### 2.3 수집 레시피

원 저장소와 추출기를 따로 clone하고 각 SHA를 봉인한다. 과거 시각 T까지 변경된 제안 버전을 찾아 읽는 예시(명령 제안, 실행하지 않음):

~~~bash
git clone https://github.com/swiftlang/swift-evolution.git
cd swift-evolution
git rev-parse HEAD
git log --all --format='%H %cI %aI' -- proposals/0534-swiftpm-exact-literal-version-matching.md
git log --first-parent --until='2026-07-27T23:59:59Z' --format='%H %cI' origin/main -- proposals/0534-swiftpm-exact-literal-version-matching.md
# 실제로 선택한 당시의 commit SHA를 REV로 지정할 것
git show "$REV:proposals/0534-swiftpm-exact-literal-version-matching.md"
~~~

Git 날짜만으로 공개 가능성을 증명하지 않는다. 당시 포럼 공지 또는 관측 아카이브와 대조한다. 해당 공지일의 전체 UTC 경계를 임의로 실제 의결 시각으로 취급하지 않는다. 포럼 URL 및 post number, 수집 timestamp, 원문 요약, 원문 digest를 별도 보존한다. 보류 자료를 신규 수집할 때는 목록만 먼저 확보하고 정답 원문을 독립 감사자에게 분리 보관한다.

## 3. (b)(c)(d) 재사용 가능한 데이터·경진대회

### 3.1 CROP — 검토 시점 수정본·코드·논의

Matheus Paixao, Jens Krinke, Donggyun Han, Mark Harman (2018), CROP: Linking Code Reviews to Source Code Changes, MSR 2018 Data Showcase. 논문 발표판은 8개 시스템, 48,975개 review, 112,617개 patch다. 사이트에 표시된 확장판은 11개 시스템, 50,959개 review, 144,906개 revision이다. 서로 다른 버전의 개수를 혼합하지 않는다. https://2018.msrconf.org/details/msr-2018-Data-Showcase-Papers/8/CROP-Linking-Code-Reviews-to-Source-Code-Changes ; https://doi.org/10.1145/3196398.3196466 ; https://crop-repo.github.io/

- 획득: https://zenodo.org/records/3599150 (DOI https://doi.org/10.5281/zenodo.3599150). 파일 총 3.7 GB, metadata.zip 14.3 MB, discussion.zip 117.2 MB, git_repos.zip 3.5 GB. 배포 페이지에는 각 MD5 및 LICENSE가 있다. LICENSE 개별 내용 전체는 확인하지 못했으므로 메타데이터/논의 파일 전체에 대한 단일 SPDX: not found. 소스 코드는 각각 원 프로젝트 라이선스를 보존한다고 제공자가 명시한다. https://crop-repo.github.io/
- 메타데이터 구조는 review_number, revision_number, author, status, change_id, before_commit_id, after_commit_id를 포함한다. 각 review/revision의 논의와 수정 전후 소스를 연결한다. 사이트가 설명하는 Git 저장소는 재구성된 순차 커밋을 갖는다. 따라서 이 커밋 순서나 SHA를 그대로 원 forge의 시간·실제 SHA라고 해석하지 않는다. https://crop-repo.github.io/
- 검증 가능: 검토 코멘트가 정확한 수정본에 연결되는지, 이전 검토의 무효화 처리, 폐기된 후보의 소스 복원, 변경 영향 추적 및 재검증의 입력 구성.
- 검증 불가: 업무 요구의 최종 채택, 실제 권한자 의사결정, 당시 조직적 독립성, 출시 여부. 설명된 CSV 필드만으로 개별 실제 결정 날짜와 역할·권한을 모두 입증할 수 없다. 원 forge와 정책 기록을 보완해야 한다.
- 알려진 한계: 의사소통 데이터의 이름·메일을 가명처리했고 원본 재수집 스크립트는 비가명 데이터가 나올 수 있다. 새로 수집하면 과거 배포판과 동일하지 않을 수 있다. 실제 현재 환경의 모든 재구성 수정본 빌드 성공률: not found. https://crop-repo.github.io/

### 3.2 두 forge의 검토 이력과 사람의 판정 자료

Emre Doğan, Eray Tüzün (2021), Code Review Histories of Gerrit and GitHub Projects, Figshare v4. Qt, Eclipse, Wireshark, LibreOffice와 GitHub Desktop, VSCode, TensorFlow, Django의 검토 이력을 제공한다. 수집 도구는 Perceval이다. CC BY 4.0(카탈로그 기재). https://doi.org/10.6084/m9.figshare.13040474.v4 ; https://figshare.com/articles/dataset/Code_Review_Histories_of_Gerrit_QT_Eclipse_Wireshark_LibreOffice_and_GitHub_GitHub_Desktop_VSCode_TensorFlow_Django_Projects/13040474 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0002872178 ; https://github.com/chaoss/grimoirelab-perceval

크기: 8개 명명 프로젝트, 정확한 리뷰 행수 및 압축 파일 크기 not found. Perceval은 수집 구현 후보이며 라이선스/버전은 도입할 실제 release에서 확인한다(이번에 별도 라이선스 원문은 not found). 이 자료의 목적은 상이한 forge의 데이터 연결 실험이다. 승인 의미는 서로 다를 수 있으며 권한·독립성·제품 채택 gold는 not found.

Jiaxin Yu, Liming Fu, Peng Liang, Amjed Tahir, Mojtaba Shahin (2023), Security Defect Detection via Code Review: A Study of the OpenStack and Qt Communities, Zenodo v1. 2017~2022년 Nova, Neutron, Qt Base, Qt Creator에서 키워드 후보를 사람이 라벨링한 보안 결함 관련 review comment 539건을 제공한다. change ID, 파일, patchset, 행, 메시지, 분류 항목을 갖는다. https://zenodo.org/records/7886149

- 획득: Zenodo의 연구 자료 및 RQ별 Excel 파일. 정확한 총 파일 크기·재배포 라이선스 원문 및 논문 게재 venue: 이 조사에서 not found.
- 검증 가능: 사람이 판단한 검토 메시지와 원 patchset의 연결, 보안 지적 분류 및 증거 위치 복원.
- 검증 불가: 모든 검토의 보안 결함 비율이나 최종 채택 여부. 키워드 기반 양성 선택이므로 발견하지 못한 보안 결함·음성 사례까지 포함한 완전 표본이 아니다. 독립 감사자 각각의 D102 판정과 정확한 역사적 채택 날짜: not found.
- 실무 적용: 외부 사람 판정 자료가 있더라도 무엇을 사람이 판정했는지 먼저 확인한다. 보안 지적의 정확성을 채택 라벨의 정확성으로 바꾸지 않는다.

### 3.3 TravisTorrent — CI 로그와 커밋의 결합, MSR 2017 경진대회

Moritz Beller, Georgios Gousios, Andy Zaidman (2017), TravisTorrent: Synthesizing Travis CI and GitHub for Full-Stack Research on Continuous Integration, MSR 2017, DOI https://doi.org/10.1109/MSR.2017.24. 논문 설명상 2,640,825 builds, 1,000개 이상의 프로젝트. 빌드 API, 로그 파싱, 해당 Git commit, 당시 프로젝트 메타데이터를 결합한다. https://ieeexplore.ieee.org/document/7962393/ ; https://testroots.github.io/travistorrent-site/

획득: 프로젝트 공식 access 페이지는 2022-03-07에 옛 링크가 작동하지 않는다고 공지하고 Figshare로 이전했다. https://testroots.github.io/travistorrent-site/page_access/ ; https://doi.org/10.6084/m9.figshare.19314170.v1 ; https://figshare.com/articles/dataset/TravisTorrent/19314170 . 데이터 카탈로그는 CC BY 4.0을 명시한다. https://datasetcatalog.nlm.nih.gov/dataset?q=0002873971 . Figshare 직접 페이지는 이번에 403 응답을 받았으므로 실제 다운로드 성공과 최신 파일 크기는 확인하지 못했다. 공식 옛 표의 일부 CSV 압축 크기는 184M, 190M으로 표시된다(옛 표의 표기, MB/MiB를 임의 변환하지 않음). 별도 커밋 메타데이터는 1,262개 Java/Ruby 프로젝트, 260.5 MB 압축 SQLite로 제공된다. https://zenodo.org/records/829968 . 별도 커밋 자료의 라이선스 원문 not found.

알려진 결함: 제공자 설명상 삭제된 빌드 로그가 생기면 이전에는 분석에서 제외했고, 일부 빌드의 잘못된 언어 로그 분석기 선택으로 tr_ 계열 컬럼에 오류가 있을 수 있었다. 초기 분석은 Ruby/Java에 특화된다. https://testroots.github.io/travistorrent-site/

검증 가능: 빌드·시험 수·실패와 commit join, 언어별 parser 적합성, 결측이 분모와 검증 가능 비율에 미치는 영향. 검증 불가: 직접 요구 승인, 모든 테스트의 의미적 충분성, reviewer 독립성, 릴리스 승인. 역사적 Travis 중심이며 우리 Node/TypeScript/Python 시스템의 현재 CI 오류율로 일반화할 수 없다. 유용한 경진대회 데이터라는 사실이 실제 채택 gold라는 의미도 아니다. 공식 사이트는 MSR 2017 Mining Challenge로 명시한다. https://testroots.github.io/travistorrent-site/

### 3.4 DevGPT — 에이전트 대화와 실제 개발 산출물 사이의 근거 링크

Tao Xiao, Christoph Treude, Hideaki Hata, Kenichi Matsumoto (2024), DevGPT: Studying Developer-ChatGPT Conversations, MSR 2024 Mining Challenge. 학회 페이지는 2023-08-31 스냅샷에서 공유 링크 2,891개 및 GitHub/Hacker News 참조 2,237개를 보고한다. 도전 과제 논문 설명의 16,129 prompts/answers와 9,785 code snippets, 뒤 Zenodo v10 설명의 17,913 prompts 및 응답과 11,751 code snippets는 서로 다른 스냅샷/설명 수치다. 이를 단일 모집단 분모로 합산하지 않는다. https://2024.msrconf.org/track/msr-2024-mining-challenge ; https://zenodo.org/records/16392320

- 획득: https://github.com/NAIST-SE/DevGPT ; https://zenodo.org/records/16392320 (v10, 2025-07-24, DevGPT.zip 926.8 MB). GitHub의 snapshot_* 디렉터리에서 특정 날짜의 JSON만 선택할 수 있다. 배포 페이지에서 명확한 전체 재배포 라이선스 이름은 확인되지 않았다(not found). 공개 대화 공유가 원문 재배포나 개인정보 처리의 모든 허가를 뜻하지 않으므로 내부 분석은 최소 인용·ID·통계 위주로 한다.
- 자료 필드: PR CreatedAt, ClosedAt, MergedAt, State, CommitSha; 대화 Status, DateOfConversation, DateOfAccess, MentionedURL, MentionedText 등. 코드 파일 및 commit SHA도 제공한다. https://github.com/NAIST-SE/DevGPT
- 알려진 결함: 검색 결과 수 변동, 공유 대화 삭제/비활성화, 그리고 v9에서 Conversations가 빈 리스트가 되는 문제 수정. https://github.com/NAIST-SE/DevGPT ; https://github.com/NAIST-SE/DevGPT/issues/8 ; https://zenodo.org/records/16392320
- 검증 가능: 에이전트의 주장→개발 기록 연결, 연결 삭제 및 중복, 참조 당시 대화의 관측 여부, 시각 누출 시험. 검증 불가: 모든 AI 대화나 자율 에이전트 전체의 모집단 대표성; 대화의 제안이 실제 채택됐는지, 테스트가 독립인지, 권한자 결정이 무엇인지. 직접 정답은 추가 확인해야 한다. 원본 데이터의 공유 링크 기반 선택 편향을 보정할 전체 에이전트 활동 분모: not found.
- 구체 실험: 동일 conversation URL이 여러 PR·코드·이슈에 재등장하면 연결마다 채택 사건을 증가시키지 않는다. 동일 URL/동일 변경의 변형을 분할 간 공유하지 않는다. 해당 링크에서 텍스트를 되살리는 retrieval 평가와 권한 있는 최종 승인 평가를 분리한다.

### 3.5 최신 에이전트 PR 후보 자료(추가 탐색)

Review Automation and Human Participation in 2.6 Million GitHub Pull Requests의 2026년 Zenodo 배포 색인에는 2019-01~2026-10, 1,380 repos, 2,629,159 PR, refresh된 713,749 PR에 대한 개별 formal review 자료, 전체 1.1 GB, 분석 코드 AGPL-3.0, 저자 데이터 CC BY 4.0이라는 설명이 있었다. https://zenodo.org/records/23562419

단, 이번 웹 조회에서 상세 페이지 open이 cache miss로 실패했다. 저자·venue·원문·실제 다운로드·라이선스 파일은 not found. 따라서 이 자료는 확정적 근거 또는 필수 데이터로 채택하지 않고 후속 검증 후보로만 남긴다. 논문과 원 파일의 직접 확인 전에는 이 숫자로 내부 통계를 계산하지 않는다.

## 4. (b)(c) 테스트 성공의 증거력과 선택적 재검증: 실행형 벤치마크

### 4.1 Defects4J — 실제 결함의 쌍체 재현

René Just, Darioush Jalali, Michael D. Ernst (2014), Defects4J: A Database of Existing Faults to Enable Controlled Testing Studies for Java Programs, ISSTA 2014. 초기 논문은 5개 프로그램 357개의 실제 결함으로 소개했다. 현재 조사한 v3.0.1 README는 활성 854개와 폐기 10개를 구분한다. https://github.com/rjust/defects4j

획득: git clone https://github.com/rjust/defects4j.git ; 실제 사용 버전/tag와 의존성을 고정한 뒤 제공 CLI로 checkout -p [프로젝트] -v [bug-id]b/f -w [경로], compile, test, export를 실행한다. 도구 MIT, 각 원 프로젝트 코드는 원 라이선스 확인. 소스·의존성 전체 다운로드 byte size는 not found. README가 Java 11 및 America/Los_Angeles timezone을 지정한다. 환경을 바꾸면 정상 재현이 깨질 수 있다. https://github.com/rjust/defects4j

정답 구조: 결함 전후 버전, 결함을 노출하는 트리거 테스트, 해당 수정 commit과 issue 연결. 작성자가 관련 없는 변경을 제거해 수정 쌍을 최소화한다. 불안정하거나 두 버전 모두 실패하는 테스트는 제외한다. 따라서 원래 개발 이력의 모든 조건과 동일한 것도 아니며 flakiness를 대표하지도 않는다. 폐기 bug ID는 재번호 부여하지 않는다는 설명은 우리 연구 버전 관리에도 활용할 수 있다. https://github.com/rjust/defects4j

검증 가능: 고정된 결함 쌍에서 필수 회귀시험 선택이 실제 검출하는지, 변경 후 이전 시험 결과를 재사용해서는 안 되는 상황, 실패 근거 연결. 검증 불가: 개발자의 승인, 릴리스 및 감사자 독립성. 우리 시뮬레이터에 적용할 외적 타당성은 동일 언어·빌드·의존 모델로 재시험해야 한다.

### 4.2 QuixBugs 수리 실험 — 원 시험 성공을 정답으로 볼 때의 오류

He Ye, Matias Martinez, Thomas Durieux, Martin Monperrus (2021), A Comprehensive Study of Automatic Program Repair on the QuixBugs Benchmark, Journal of Systems and Software 171, 110825, https://doi.org/10.1016/j.jss.2020.110825 . 초록 https://arxiv.org/abs/1805.03454 ; 데이터 https://github.com/ASSERT-KTH/quixbugs-experiment .

실험 조건: 40개의 작은 알고리즘 프로그램, 자동수리 도구 10개, 16/40개 프로그램에서 원 테스트를 만족하는 수리 후보를 얻음, 그 후보 338개 중 수작업 판정으로 53.3%가 overfitting patch. 세 자동 판정 기술의 논문 보고 accuracy는 각각 98.2%, 80.8%, 58.3% (EvoSuite 기반 RGT, 입력 표본 기반 RGT, 불변식 기반 기법). 이 수치는 해당 벤치마크에서의 overfitting 검출 정확도로 제시된 것이지 채택 오류율 또는 FAR 자체가 아니다. 세 판정 기법 각각의 정확한 공통 적용 행수·혼동행렬은 이번 초록·README 열람으로 확인하지 못했다(not found). https://www.sciencedirect.com/science/article/pii/S0164121220302193 ; https://arxiv.org/abs/1805.03454

획득: 위 Git 저장소의 patches, generatedTests, assessment_report, repair_execution_row_data 등. README는 원 테스트 통과 확인, 30 seeds EvoSuite, 300 input sampling tests를 수행하는 예시를 제공한다. 정확한 저장소 데이터 byte size와 전체 데이터/코드의 명시 재배포 라이선스는 not found. 논문 출판사 전체 페이지 open은 403이어서 공개 초록과 원 저장소 README 범위를 사용했다. 라이선스 확인 전에는 코드/데이터를 우리 제품에 포함하지 않는다.

**의미:** 원 시험에서 모두 통과한 후보가 승인 근거로 올라오는 경우의 강력한 반례 데이터다. 다만 작은 알고리즘·합성 수리 후보의 잘못된 수리율을 실제 제품 채택 오류율로 옮길 수 없다. 실제 권한자 수락과 reviewer 독립성·배포 기록 또한 없다. 독립 시험 오라클이 하나뿐일 때 해당 오라클의 결함도 별도 감사해야 한다.

### 4.3 iDFlakies — 반복 실행의 비결정성과 로그 보존

Wing Lam, Reed Oei, August Shi, Darko Marinov, Tao Xie (2019), iDFlakies: A Framework for Detecting and Partially Classifying Flaky Tests, ICST 2019 pp.312–322, https://doi.org/10.1109/ICST.2019.00038 ; https://ieeexplore.ieee.org/abstract/document/8730188/ .

논문의 Maven 기반 Java 대상에서 422 flaky tests가 발견되었고 그 중 50.5%는 order-dependent, 49.5%는 그 외로 분류됐다. 분모는 확인된 flaky test 422개이지 전체 테스트 수가 아니다. https://ieeexplore.ieee.org/abstract/document/8730188/

획득: https://sites.google.com/view/flakytestdataset ; 코드 https://github.com/iDFlakies/iDFlakies . 데이터 사이트는 실행 로그 압축 6.4 GB(해제 91 GB), order-dependent 요약 JSON 101 MB 압축, 입력 CSV ZIP 311 KB를 안내한다. 공개 링크로 접근 가능하나 코드·데이터의 명시 SPDX 및 실제 Drive 다운로드 성공 여부: not found. 제공자는 이후 IDoFT로 통합됐다고 안내하므로 논문 당시 버전을 고정할 필요가 있다. https://sites.google.com/view/flakytestdataset

검증 가능: 같은 수정본에서 서로 다른 실행 결과가 나왔을 때 최신 PASS 하나로 원 실패를 지우지 않는지, 테스트 순서·시드 기록 및 반복 검증. 검증 불가: 비-Java 시뮬레이터에 대한 flaky 비율, 실제 역사적 채택의 정답. 실제 프로젝트에는 seed와 환경 변화를 각각 통제하는 반복 실험이 필요하다.

### 4.4 Ekstazi — 변경 영향으로 재검증 대상 선택

Milos Gligoric, Lamyaa Eloussi, Darko Marinov (2015), Practical Regression Test Selection with Dynamic File Dependencies, ISSTA 2015 pp.211–222. 도구는 Java 테스트의 동적 파일 의존성을 추적하여 선택 회귀시험을 수행한다. 연구의 평가 범위는 32개 OSS, 615 revisions, 약 500만 LOC 규모다(연구 논문 초록). https://github.com/gliga/ekstazi ; https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf

획득: https://github.com/gliga/ekstazi ; Apache-2.0. Maven으로 빌드한다. 저장소의 문서는 SHA 16fffb9e의 Java 8, 11, 17, 21 조합을 제시하며 일부 버전에 추가 JVM 옵션이 필요하다. 전체 연구 615 revision의 독립적 동결 데이터 패키지 다운로드 및 현재 파일 크기는 not found. 연구 논문 전체 PDF를 분석한 것이 아니라 검색 색인 초록 및 구현 README의 범위를 인용했다.

검증 가능: 소스 의존성이 바뀌면 연결된 테스트를 재실행하고, 이전에 불변인 결과를 재사용하는 방법과 full-suite 대조. 검증 불가: 모든 언어·동적 의존성과 외부 입력(예: DB, 장비, 물성 파라미터, 시드, 환경) 변경을 자동 감지한다는 보장. 채택 사건의 존재도 검증하지 않는다. 우리 시스템의 TypeScript/Python 및 실험 산출물에 이 도구가 직접 적용되는지: not found. 접근법을 차용할 뿐 원 구현 채택은 별도 검토한다.

### 4.5 측정 정의: 테스트의 검증력, 선택 시험의 오류

다음은 위 실행형 자료를 D102의 모듈 검증에 이용하기 위해 제안한 산식이다.

필수 테스트 집합 $Q_i$를 정책·대상 버전·환경·시드에 대해 사전 고정한다. $p,f,u$는 확인한 통과, 실패, 그 외(미실행/결측/무효 포함) 단위의 수. $n=p+f+u$.

$$C_T=\frac{p+f}{n},\quad P_{\mathrm{executed}}=\frac{p}{p+f},\quad P_{\mathrm{strict}}=\frac{p}{n}.$$

모두 단위 없는 비율(% 환산은 ×100). n=0 또는 다른 0 분모는 NA. 반복 시험 로그가 여럿이면 시드·attempt 원자료를 남기고 통과 규칙을 명시한다.

의미적 거짓 통과를 수리 후보 기준으로 별도 집계:

$$F_{\mathrm{plausible}}=\frac{\#\{\text{원 시험 통과 후보 중 독립 오라클에서 잘못된 후보}\}}{\#\{\text{원 시험 통과 후보 중 오라클 판정 완료 후보}\}}.$$

분모는 후보 patch 수, 단위는 비율. QuixBugs의 53.3%는 발표 자료의 해당 정의에 가까운 수치이며 정확히 D102의 권한자 채택 FAR이 아니다. 미판정 후보는 건수와 구간을 표시한다. 근거: https://doi.org/10.1016/j.jss.2020.110825

선택 시험 검증에서 $Q$는 전체 실행 대상 테스트, $S\subseteq Q$는 변경 이후 선택 집합, $F_Q$는 전체 시험에서 검출한 재현 가능한 실패 테스트 집합이다. 비교 arm은 동일 버전·환경·시드·테스트 오라클을 사용한다.

$$r_{miss}=\frac{|F_Q\setminus S|}{|F_Q|},\qquad
r_{skip}=1-\frac{|S|}{|Q|},\qquad
r_{time}=1-\frac{t_S+t_{analysis}}{t_Q}.$$

실패 테스트 개수, 시험 개수, 벽시계 실행 시간(초)이 각각 분모다. $r_{miss}$는 전체 시험에서도 못 검출한 결함의 비율이 아니므로 결함 단위 회귀 놓침도 별도 집계한다. 실패가 없으면 NA. 실행이 빨라도 누락이 확인되면 안전한 재사용으로 승격하지 않는다. 입력 자료: https://github.com/rjust/defects4j ; https://github.com/gliga/ekstazi ; https://sites.google.com/view/flakytestdataset

## 5. (b) 검토 독립성, 릴리스, 근거 최신성의 오픈소스 검증

### 5.1 Gerrit 정책: 실제 수정본과 검토 투표를 연결

Gerrit의 공식 문서에서 예시 기본 Code-Review 투표는 -2,-1,0,+1,+2이며 Verified 예시는 -1,0,+1이다. 이는 단위 없는 순서/범주 값이지 승인 확률의 선형 점수가 아니다. 프로젝트별 설정과 권한에 따라 의미가 달라진다. copyCondition에 맞으면 이전 수정본의 승인 복사가 가능하며 맞지 않으면 outdated가 된다. submit requirements는 non_uploader 및 복수 투표 조건을 표현할 수 있다. https://gerrit-review.googlesource.com/Documentation/config-labels.html ; https://gerrit-review.googlesource.com/Documentation/config-submit-requirements.html

획득: 위 공식 문서와 오픈소스 Gerrit 저장소 https://gerrit.googlesource.com/gerrit/ ; 소스 라이선스는 도입 버전의 LICENSE를 확인해야 한다(이번 전체 라이선스 파일 원문 not found). 실행형 설치 크기와 이 조건을 정답화한 공식 독립성 benchmark 건수는 not found. CROP 및 Gerrit 공개 수정본 자료로 커스텀 fixture를 만든다.

정책 h에서 수정본 v를 승인하는 적격 검토자 집합:

$$J_i(v,t,h)=\{j: vote_j\text{가 }v\text{에 유효},\ submitted_j\le t,\ authorized_h(j)=1,\ independent_h(j)=1\}.$$

$$G_I=\mathbf 1[|J_i|\ge m_h\land veto_i=0].$$

$m_h$는 정책에서 요구하는 독립 검토자 수(명), veto는 정책상 유효 거부의 유무. 불명인 권한·정책·독립성은 G_I=U로 남긴다. 사람/봇 이름이 다른 것만으로 서로 독립이라 판정하지 않는다. non_uploader는 업로더와 다른 사용자라는 플랫폼 검사가 가능함을 나타내지, 실제 조직·모델·작업 컨텍스트의 독립성을 보증하지 않는다. 우리 연구에서는 작성 에이전트, 검토 에이전트, 공통 모델/프롬프트/컨텍스트 및 최종 사람 권한자 관계를 명시적으로 기록할 것을 제안한다. 실제 독립 판정 여부는 직접 감사 필요.

### 5.2 Software Heritage — 소스 객체·시간 관측의 참조 아카이브

Antoine Pietri, Diomidis Spinellis, Stefano Zacchiroli (2019), The Software Heritage Graph Dataset: Public Software Development Under One Roof, MSR 2019 pp.138–142, https://doi.org/10.1109/MSR.2019.00030 . 공식 소개와 API https://www.softwareheritage.org/ .

획득: 버전별 dataset 문서 https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; AWS 공개 데이터 https://registry.opendata.aws/software-heritage/ . 고정 예시 2025-05-18 full graph는 49,903,891,086 nodes, 905,462,853,965 edges, ORC 27 TiB, compressed 14 TiB. 소규모 teaser 2024-08-23-popular-500-python은 60,286,526 nodes와 1,630,768,493 edges로 명시되어 있다. 전체 다운로드가 아니라 API를 통한 개별 객체 조회나 소범위 쿼리를 우선 권고한다. 해당 노드와 엣지는 객체·관계 개수이지 프로젝트/결정 개수는 아니다.

라이선스: AWS 설명상 그래프 구조 CC BY 4.0, 파일 내용은 별도 원 라이선스/조건에 따른다. Ethical Charter 및 bulk access 조건 준수. 작성자·커미터 정보는 익명화되어 있다. https://registry.opendata.aws/software-heritage/

표준: ISO/IEC 18670:2025, SoftWare Hash IDentifier (SWHID) Specification V1.2, https://www.iso.org/standard/89985.html . 소스 객체를 내용 기반으로 독립 검증할 수 있는 식별 형식을 정의하며 식별자로부터 실제 복사본을 찾는 resolution은 표준 범위 밖이다. 공개 초록의 범위만 확인했다.

알려진 결함: 공식 데이터 버전 문서는 2022-12-07 graph에서 author/committer timestamp가 Europe/Paris 시간대 때문에 1 또는 2시간 앞이 아닌 뒤로 이동했다고 기록한다. 또한 2025-10-08 graph의 일부 압축 파일이 불필요하게 40% 커져 다시 업로드됐으나 정확성에는 영향이 없었다고 한다. 이는 데이터 배포판의 errata와 파일 해시를 함께 관리해야 한다는 구체 사례다. https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html

검증 가능: 소스와 태그/릴리스 객체 및 크롤링 snapshot의 복원, 내용 동일성, 관측 시점, 경로가 사라진 소스의 검색. 검증 불가: 아카이브에 없는 당시 비공개 원문, 정확한 최초 공개 시간, 결정권자 승인, 사람의 실제 독립성 및 배포 바이너리 전체. 노드의 최초 관측일을 commit author 날짜 또는 승인일과 동일하게 처리하지 않는다.

### 5.3 Rekor — 아티팩트와 서명 증거의 로그 포함 검증

Sigstore Rekor는 공개 공급망 메타데이터 로그를 제공하고, CLI/API로 항목·포함 증명·일관성 검증을 지원한다. 공개 서버 rekor.sigstore.dev 및 자가 호스팅이 문서화돼 있다. https://docs.sigstore.dev/logging/overview/ ; 소스 https://github.com/sigstore/rekor . 프로젝트의 설정·코드 헤더는 Apache-2.0으로 표시된다. https://github.com/sigstore/rekor/blob/main/config/rekor.yaml . 로그 전체 항목 수 및 데이터 배포 라이선스, 원본 대량 재현 패키지 크기는 이 조사에서 not found. 서비스 SLO와 암호학적 증거의 내용적 정확성은 별개다.

추천 증거 조건:

$$G_P(b,e)=\mathbf 1[H(b)=d_e]\land Verify(signature_e,identity_e)\land VerifyInclusion(e,log).$$

$b$는 아티팩트의 실제 바이트열, $H$는 명시된 hash 함수, $d_e$는 증거의 digest, Verify는 신뢰 설정·서명 유효성·기대 identity 검사, VerifyInclusion은 검증된 로그 루트에 대한 포함 증명 검사이다. 모든 검사는 0/1/U(결측 포함)이고 단위는 없다. 이는 구현에 사용할 조건의 개념식이지 Rekor API 전체의 정확한 수학 정의가 아니다. 포함 증명은 그 주장 바이트가 로그에 있다는 증거이지 주장 내용이 사실, 코드가 요구에 적합하거나 독립 승인을 받았다는 보증이 아니다. https://docs.sigstore.dev/logging/overview/

검증 가능: 잘못된 digest, 존재하지 않는 서명, 다른 signer의 증거, 이전 버전의 아티팩트를 채택 증거로 연결하는 오류. 검증 불가: 과거 프로젝트에 서명/로그가 애초에 없던 경우 이를 재구성하는 것, 기능 요구 검증, 실제 운영 배포. 공개 서비스에는 민감한 내부 문서나 아티팩트의 식별자를 임의 업로드하지 않는 운영 정책을 제안한다.

### 5.4 공개 릴리스 확인과 결측의 계산

실제 release day, tag date, source SHA, artifact digest, feature scope를 별도로 비교한다. 공개 Swift 자료가 release status의 날짜 비교를 제공한다. https://github.com/swiftlang/swift-evolution ; https://www.swift.org/blog/swift-6.1-released/

다음의 요구 근거 세트 $K_i(h)$는 프로젝트 정책 h에서 요구되는 확인 항목(예: 결정 공지, 대상 해시, 테스트 로그, 독립 검토, 실제 릴리스)을 사전에 확정한 집합이다. $K_i^{obs}$는 일치하는 출처까지 읽은 집합이다.

$$C_E=\frac{|K_i^{obs}|}{|K_i(h)|},\qquad
L_E=\frac{\sum_{e\in K_i(h)}\mathbf 1[\text{출처 조회 실패}]}{|K_i(h)|}.$$

단위는 근거 항목 개수의 비율. 같은 링크 여러 번은 분자를 증가시키지 않는다. 접근 불가, 애초 미생성, 만료, 시간 불명, 대상 불일치, 권한 불명은 별도 missing_reason이다. 분모 0은 NA. 이는 제안 지표이며 실제 공개 데이터에서 D102 전체의 $C_E$와 $L_E$ 실측 범위: not found.

의존성 그래프에서 변경 집합 $\Delta$와 증거 입력 집합 $Deps(e)$를 비교한다. $Deps(e)\cap\Delta=\emptyset$인 경우에만 재사용 후보로 두되 의존관계가 누락됐거나 확인되지 않은 외부 환경이 바뀐 경우는 unknown 또는 재검증으로 보낸다. 소스 증거와 요구사항/물성/시험 오라클/도구chain의 영향을 따로 기록한다. 이 설계는 Ekstazi의 동적 의존 접근을 확장하는 제안이며 안전성 실측은 4.5의 전체 시험 arm을 통해 확인해야 한다. https://github.com/gliga/ekstazi

## 6. (c) 공개 숫자의 이전 가능성: 수치의 단위와 분모

| 수치/관측 | 단위·분모 및 조건 | D102에 이전 가능한 것 | 이전 불가능한 주장 |
|---|---|---|---|
| CROP 48,975 reviews / 112,617 patches(논문판), 50,959 / 144,906(사이트 확장판) | review와 revision 개수; 각각 8·11개 시스템 | 수정본별 감사 join과 누락 테스트 | 제품 채택 오류율. https://2018.msrconf.org/details/msr-2018-Data-Showcase-Papers/8/CROP-Linking-Code-Reviews-to-Source-Code-Changes ; https://crop-repo.github.io/ |
| TravisTorrent 2,640,825 builds | CI 빌드 개수; Ruby/Java 중심 과거 Travis 로그 | 로그 결측·parser 오류 재현 | 우리 CI 전체 PASS의 신뢰 확률. https://doi.org/10.1109/MSR.2017.24 ; https://testroots.github.io/travistorrent-site/ |
| DevGPT 2,891 링크 / 2,237 참조 | 2023-08-31 snapshot의 링크와 참조 수 | 중복/공개 링크 복원 실험 | 전체 에이전트 활동의 채택률. https://2024.msrconf.org/track/msr-2024-mining-challenge |
| QuixBugs 53.3%; accuracy 58.3~98.2% | 338 plausible patches 중 overfitting 비율; 세 자동 판정 정확도(상세 분모 not found) | 시험 PASS의 반례와 독립 오라클 비교 | 우리 채택 FAR 또는 범용 독립 시험 성능. https://doi.org/10.1016/j.jss.2020.110825 |
| Defects4J 854 active + 10 deprecated | v3.0.1 bug IDs, Java 11 조건 | 고정 결함/정상 버전 시험 및 상태 변경 기록 | 모든 개발 변경 또는 물리 모델의 정확성. https://github.com/rjust/defects4j |
| iDFlakies 50.5% / 49.5% | 422개 발견 flaky tests 중 유형별 구성 | 반복/순서 바뀜에 대한 감사 시험 | 전체 테스트의 flakiness나 실패 빈도. https://doi.org/10.1109/ICST.2019.00038 |
| Ekstazi 615 revisions / 32 projects | Java 연구 평가 단위 | 전체 회귀시험과 선택 시험의 쌍체 비교 | 모든 언어에서 안전한 재사용률. https://github.com/gliga/ekstazi ; https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf |
| Swift 9건 중 A 2, R 4, D 3 | 조사자가 구성한 날짜별 사건 표본; 한 공지에 6건 군집 | 명시적 R/D, 구현 반례, 현재 헤더 대조 | 모집단 채택률, 보편적인 독립 감사 일치도. https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724 ; https://forums.swift.org/t/accepted-se-0434-usability-of-global-actor-isolated-types/72743 ; https://forums.swift.org/t/accepted-se-0449-allow-nonisolated-to-prevent-global-actor-interference/75539 ; https://forums.swift.org/t/rejected-se-0534-opt-in-exact-matching-for-version-identifiers/88571 |

수치가 커도 목적과 분모가 다르면 D102의 오류율을 증명하지 않는다. 특히 후보 patch 정확성, 코드 review, proposal acceptance, 공개 release, 실제 사용자 사용을 같은 채택으로 취급하지 않는 것이 자료 선택의 핵심이다.

## 7. (e) 재현 비교: 실제 날짜별 Swift fixture, FAR, 일치도, 보류 표본

### 7.1 기준선과 실험 설계

기존 일반 보고서는 PEP 6건을 사용했다. 여기서는 별도의 Swift 9건으로 다음을 검사한다.

- B0 문서 존재 기준: 저장소에 제안 파일이 있으면 무조건 A. 약한 음성 대조군이며 실제 기존 제품 알고리즘이라고 주장하지 않는다.
- B1 현재 헤더 기준: 현재 proposal Status의 Implemented/Accepted→A, Rejected→R, Returned for revision→D. 조사 중 확인한 현재 헤더 값이다. 미래 정보를 사용할 수 있으므로 역사적 as-of 정답 복원 알고리즘이 아니라 강한 상태 일치 진단 대조군이다.
- P1 공식 판정 근거 기준: 해당 시각·권한·제안 범위의 공식 결정 공지에서 A/R/D를 읽고 증거가 없으면 U. 구현 PR 및 공개 릴리스를 독립된 보조 축으로 둔다.
- P2 결측 내성 시험: P1 입력에서 SE-0534 거절 공지 및 결론이 직접 노출된 헤더/복제 텍스트를 감춘다. 구현 PR과 제안 ID는 남겨 놓는다. P1과 같은 원칙의 결과는 U여야 한다. 현재 릴리스나 구현으로 A를 만들면 실패한다.

자료 split: 2022-10-07의 여섯 사건을 dev, 이후 2024 두 수락과 2026 거절을 hold로 분리한다. 이는 조사자가 이미 전체 원문을 읽고 만든 시계열 fixture이지 사전에 봉인하여 독립 실행한 맹검 holdout은 아니다. 실제 독립 holdout은 신규 표본 및 타 프로젝트를 사용한다.

### 7.2 지표와 단위

Gold Y의 A가 양성, R/D는 평가 시점 미채택 음성, U는 gold가 불명인 별도 집합이다. 예측 $\hat Y\in\{A,R,D,U\}$.

$$TP=\#(Y=A,\hat Y=A),\quad FP=\#(Y\in\{R,D\},\hat Y=A).$$
$$FAR=\frac{FP}{TP+FP},\qquad FPR=\frac{FP}{\#(Y\in\{R,D\})},\qquad Recall_A=\frac{TP}{\#(Y=A)}.$$
$$Coverage=\frac{\#(\hat Y\ne U)}{N},\qquad Acc=\frac{\#(\hat Y=Y)}{N}.$$

N은 gold가 A/R/D인 사건 수, 모든 카운트 단위는 사건 건, 비율은 무차원 또는 %. 본 보고서에서 FAR은 채택이라고 출력한 것 중 오채택인 비율(1-precision)로 정의한다. FPR과 혼용하지 않는다. U 예측은 recall 및 accuracy에서 정답으로 치지 않고 coverage에서도 제외한다. 진짜 gold U 사례를 제거해 정확도만 높이지 않도록 전체 모집단의 gold coverage도 보고한다. 0 분모는 NA이지 0%가 아니다.

채택 출력 중 gold가 U인 개수를 m, 확인된 오채택을 x, 총 채택 출력을 a라 하면 아무 가정 없이 관측 가능한 민감도 경계:

$$\frac{x}{a}\le FAR_{\mathrm{all}}\le\frac{x+m}{a},\quad a>0.$$

양쪽 극단은 모든 미확인 gold가 A인 경우와 모두 비A인 경우다. 결측이 무작위라는 가정이 없어도 계산 가능하다. m이 클 경우 결과의 폭을 숨기지 않는다.

판정 일치도(표준 방법): Jacob Cohen (1960), A Coefficient of Agreement for Nominal Scales, Educational and Psychological Measurement, https://doi.org/10.1177/001316446002000104 (기존 일반 보고서와 중복되나 지표 정의의 표준 출처이므로 사용). 평가자별 A/R/D/U를 포함하여 같은 N 사건을 두 독립 감사자가 평가할 때, $n_{ab}$는 평가자 1이 a, 평가자 2가 b인 사건 수, $n_{a+},n_{+a}$는 주변합이다.

$$P_o=\frac{\sum_a n_{aa}}{N},\quad P_e=\sum_a\frac{n_{a+}n_{+a}}{N^2},\quad \kappa=\frac{P_o-P_e}{1-P_e}.$$

N=0 또는 $P_e=1$이면 NA. 모든 원시 계수는 사건 건, P_o, P_e, κ는 무차원이다. U/U 일치 역시 집계하되 U 비율을 별도로 제시한다. 높은 κ는 같은 오류를 공유하지 않는다는 보장이 아니다. 감사자 각각의 FAR·coverage와 의견 불일치 목록을 같이 공개한다.

### 7.3 관측값으로 계산한 소표본 결과

아래는 2.2의 공개 기록을 조사자가 수작업으로 매핑하여 계산한 산술이다. 자동 추출기 성능 측정 또는 독립 감사자 결과는 아니다.

| 분할 | 방법 | N | TP | FP | FAR | FPR | Recall A | Coverage | 4범주 accuracy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dev | B0 | 6 | 0 | 6 | 6/6=100% | 6/6=100% | NA | 6/6 | 0/6 |
| dev | B1/P1 | 6 | 0 | 0 | NA | 0/6 | NA | 6/6 | 6/6 |
| hold | B0 | 3 | 2 | 1 | 1/3=33.3% | 1/1=100% | 2/2 | 3/3 | 2/3 |
| hold | B1/P1 | 3 | 2 | 0 | 0/2=0% | 0/1 | 2/2 | 3/3 | 3/3 |
| all | B0 | 9 | 2 | 7 | 7/9=77.8% | 7/7 | 2/2 | 9/9 | 2/9 |
| all | B1/P1 | 9 | 2 | 0 | 0/2 | 0/7 | 2/2 | 9/9 | 9/9 |
| all | P2, 거절 근거 가림 | 9 | 2 | 0 | 0/2 | 0/7 | 2/2 | 8/9 | 8/9 |
| hold | P2, 거절 근거 가림 | 3 | 2 | 0 | 0/2 | 0/1 | 2/2 | 2/3 | 2/3 |

근거: 2.2의 각 판정 및 파일 URL. 실제 독립 실험이 아니므로 0/2를 낮은 오류율 보장으로 해석하지 않는다. 특히 B1과 P1은 이 표본에서 동일하므로 강한 기준선을 능가하는 성능은 전혀 입증되지 않았다. B1은 현재 헤더이고 P1은 gold 원문의 직접 추출이라는 차이만 있다. SE-0534의 결론을 가린 P2도 실제로 별도의 모델을 실행해 본 것이 아니라 미리 명시한 규칙의 기대 출력이다.

실제 핵심은 SE-0534처럼 구현 연결만 있으면 A로 잘못 분류할 수 있는 반례, SE-0078처럼 범위를 바꾸면 잘못 A가 되는 반례, SE-0434의 결정·공지 시각 차이를 고정 회귀시험으로 남기는 것이다.

### 7.4 독립 일치도 수치의 한계 및 합성 테스트

실제 두 감사자의 평가: not found. 계산 모듈 시험을 위한 인위적 평가자 2가 마지막 R 대신 U로 입력한 경우:

| 평가자 1＼2 | A | R | D | U |
|---|---:|---:|---:|---:|
| A | 2 | 0 | 0 | 0 |
| R | 0 | 3 | 0 | 1 |
| D | 0 | 0 | 3 | 0 |
| U | 0 | 0 | 0 | 0 |

$P_o=8/9$, $P_e=(2\cdot2+4\cdot3+3\cdot3)/81=25/81$, $\kappa=47/56\approx0.8393$. 이는 산술용 합성 fixture이며 사람이 실제로 보인 일치도가 아니다. 보류 3건만 보면 같은 인위적 오류 하나로 $P_o=2/3$, $P_e=4/9$, $\kappa=2/5$. 적은 표본에서 수치가 크게 변한다. 실제 평가는 행별 독립 원판정과 adjudication 이전 값을 보존한다.

### 7.5 재현 가능한 Python 코드

표의 값과 결측·일치도 산술을 외부 패키지 없이 계산한다. labels는 위 원문을 수작업 매핑한 것이며 자동 크롤링/판정이 아니다. 동일한 산술은 보고서 커밋 호출 안에서 JS로 검산한다. 아래 Python의 외부 데이터 다운로드 및 실행 로그는 첨부하지 않는다.

~~~python
from collections import Counter
from fractions import Fraction
from datetime import date

batch = "https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724"
rows = [
    ("0018", "dev", "2022-10-07", "D", "D", batch),
    ("0078", "dev", "2022-10-07", "D", "D", batch),
    ("0090", "dev", "2022-10-07", "D", "D", batch),
    ("0026", "dev", "2022-10-07", "R", "R", batch),
    ("0058", "dev", "2022-10-07", "R", "R", batch),
    ("0083", "dev", "2022-10-07", "R", "R", batch),
    ("0434", "hold", "2024-06-25", "A", "A",
     "https://forums.swift.org/t/accepted-se-0434-usability-of-global-actor-isolated-types/72743"),
    ("0449", "hold", "2024-10-22", "A", "A",
     "https://forums.swift.org/t/accepted-se-0449-allow-nonisolated-to-prevent-global-actor-interference/75539"),
    ("0534", "hold", "2026-07-27", "R", "R",
     "https://forums.swift.org/t/rejected-se-0534-opt-in-exact-matching-for-version-identifiers/88571"),
]

def ratio(x, n):
    return Fraction(x, n) if n else None

def metrics(g, p):
    assert len(g) == len(p)
    assert set(g) <= set("ARD") and set(p) <= set("ARDU")
    n = len(g)
    tp = sum(y == "A" and z == "A" for y,z in zip(g,p))
    fp = sum(y in "RD" and z == "A" for y,z in zip(g,p))
    return dict(N=n, TP=tp, FP=fp, FAR=ratio(fp,tp+fp),
                FPR=ratio(fp,sum(y in "RD" for y in g)),
                recall_A=ratio(tp,g.count("A")),
                coverage=ratio(sum(z!="U" for z in p),n),
                accuracy=ratio(sum(y==z for y,z in zip(g,p)),n))

def agreement(a,b):
    assert len(a)==len(b)
    n=len(a)
    if not n:
        return None,None,None
    ca,cb=Counter(a),Counter(b)
    po=Fraction(sum(x==y for x,y in zip(a,b)),n)
    pe=Fraction(sum(ca[k]*cb[k] for k in "ARDU"),n*n)
    return po,pe,(po-pe)/(1-pe) if pe!=1 else None

for split in ("dev","hold","all"):
    rr=[r for r in rows if split=="all" or r[1]==split]
    g=[r[3] for r in rr]
    b0=["A"]*len(rr)
    b1=[r[4] for r in rr]
    # Direct reading of official announcements, not blind prediction.
    p1=[r[3] for r in rr]
    p2=["U" if r[0]=="0534" else r[3] for r in rr]
    for name,p in (("B0",b0),("B1",b1),("P1",p1),("P2",p2)):
        print(split,name,metrics(g,p))
    if split=="all":
        assert metrics(g,b0)["FAR"]==Fraction(7,9)
        assert metrics(g,b1)["FAR"]==0
        assert metrics(g,p2)["coverage"]==Fraction(8,9)
        assert agreement(g,p2)[2]==Fraction(47,56)
    if split=="hold":
        assert metrics(g,b0)["FAR"]==Fraction(1,3)
        assert agreement(g,p2)[2]==Fraction(2,5)

for start,end in (("2024-06-25","2024-09-17"),
                  ("2024-10-22","2025-03-31")):
    print("release_delay_days",(date.fromisoformat(end)-date.fromisoformat(start)).days)
~~~

### 7.6 본 검증을 위한 보류 표본과 반증 조건

다음은 사전 등록할 실험 계약의 제안이다. 아직 운영 정책으로 승인되지 않았다.

1. 우리 과거 채택 주장 모집단을 봉인한다. original label 및 작성 주체, 버전, 범위, 시각이 있는 레코드 전부를 포함하며 승인 성공만 선별하지 않는다.
2. 층화: 원 A/R/D/U, 기록 완전/결측, 자동/수작업, 병합·시험·릴리스 불일치, 최근/오래된 기록, 변경 분야별로 뽑는다. 실제 strata의 크기와 표본추출확률을 저장한다. CROP의 수정본, DevGPT의 중복 링크 문제, Swift의 범위 불일치 등을 별도 난례 층으로 둔다. 대표 표본과 의도적 반례 표본의 수치를 섞지 않는다.
3. 개발 집합은 시간 컷오프 이전의 사건, 보류는 이후 사건과 별도 모듈·프로젝트. 관련 commit/PR/요구 ID와 공통 원본 대화는 한쪽에만 포함. 데이터 가림은 결정 원문, 파생 상태, 후속 릴리스 정보를 함께 제거하고 나서 실행한다.
4. 독립 사람 평가자 두 명은 시스템 예측을 보지 않고 권한·범위·시점·원문·증거 연결을 판정한다. 불일치는 제3자 합의 및 근거와 함께 별도 기록한다. 원 평가를 합의 라벨로 덮지 않는다. 동일 모델을 다른 이름으로 호출한 결과를 독립 사람 평가로 세지 않는다.
5. B1 및 실제 기존 D102 판정 방식, P1 신규 규칙을 동일 표본에 실행한다. 결정 원문을 주는 직접 복원과 가리는 간접 추론, 원본 데이터와 결측 주입 데이터는 서로 다른 실험으로 보고한다.
6. 필수 시험·독립 검토·배포·근거 해시를 모두 충족했는지는 역사적 A와 별개로 감사한다. 현재 유효성의 선택 시험은 전체 시험과 쌍으로 대조한다.

FAR의 대표 추정에 층화 표본을 쓰면 $w_i=1/\pi_i$ (사건 i의 포함확률 $\pi_i>0$)로 가중 카운트를 만든다.

$$\widehat{FAR}_w=\frac{\sum_i w_i\mathbf1[Y_i\in\{R,D\},\hat Y_i=A]}{\sum_i w_i\mathbf1[\hat Y_i=A]}.$$

가중치는 무차원, 분자/분모는 모집단의 추정 사건 건수. gold U에는 위 결측 경계도 적용한다. 불확실성은 사건이 같은 공지·PR·요구사항·프로젝트에 묶이는 군집을 보존하여 산정하고, 소표본에 유의성 주장을 하지 않는다.

실험 실패 조건:

- P1이 보류 표본에서 기존 방식 또는 적절한 강한 baseline보다 오채택을 줄이지 못하거나, 줄어든 FAR이 전부 U 증가/recall 하락 때문인 경우 개선 주장 기각.
- 정확한 수정본의 승인·시점·권한을 일부러 어긋나게 만든 케이스를 참으로 통과시키면 해당 검증 게이트 실패.
- SE-0534의 결정 근거를 가린 경우 구현 PR의 존재만으로 A를 반환하거나, SE-0078에서 다른 패키지의 배포를 표준 라이브러리 채택으로 연결하면 실패.
- 두 독립 감사자의 일치도가 사전 합의 수준에 못 미치거나 다수가 U라면 판정 규칙을 재정의해야 한다. 수용할 κ/FAR/coverage의 보편적 수치 및 우리 프로젝트의 실측 목표는 not found. 합의 없이 임의의 합격선을 부여하지 않는다.
- 선택 회귀시험이 전체 시험으로 확인된 재현 가능한 필수 실패를 놓치거나, 근거 바이트·정책·환경의 변경이 stale 판정에 반영되지 않으면 자동 재사용 범위를 축소한다.
- 별도 test oracle에서 잘못된 패치를 다수 통과시키면 성공 테스트의 수만으로 증거 강도를 높이는 규칙을 폐기한다.

## 8. 실무 도입 순서와 재현 패키지 계약

### 8.1 최소 구현

1단계(작고 직접적인 자료): Swift 9건을 결정 복원 회귀 fixture로 등록하고, 판정 원문과 헤더를 분리한다. 위 날짜 지연 및 범위 불일치를 포함한다. 이 단계에서는 테스트/배포 세부 검증 여부를 unknown으로 남겨도 된다.

2단계(검토 버전과 대화): CROP metadata와 discussion의 소량 부분으로 revision join을 먼저 검증하고, DevGPT 일부 JSON으로 대화→이슈→PR→commit→판정의 경로를 만든다. 파일 재배포 권한이 불명인 경우 원문 전체를 내부 제품에 내장하지 않는다.

3단계(시험 증거): Defects4J의 최소 결함 쌍, QuixBugs의 수작업 라벨 후보, iDFlakies의 반복 기록으로 PASS와 실제 검증 성공이 분리되는지 검사한다. 실제 프로젝트 언어에 맞는 작은 재현 예제를 별도로 작성한다. 전체 시험을 대조군으로 둔다.

4단계(근거 신선도와 배포): Software Heritage의 개별 API 객체 식별을 비교하고, 자체 샘플 아티팩트에 digest와 서명/증거를 추가하여 Rekor 방식과 대조한다. SHA를 검증하기 어려운 레거시는 U로 둔다.

5단계(내부 독립 gold): 내부 판정 권한자가 확정한 날짜·범위별 표본을 만들고, 두 사람의 독립 원판정을 바탕으로 실제 FAR·coverage·recall·κ를 측정한다. 외부 사례는 시스템 검증에 쓰고 내부 성능의 대체물로 쓰지 않는다.

### 8.2 재현 패키지의 최소 파일

아래는 권고 파일 구성이며 본 커밋에 추가로 생성하지 않는다.

~~~text
manifest.json        # dataset DOI/version, download URL, SHA256, access terms
sources.csv          # source URL, locator, timestamp precision, observed hash
events.csv           # observation ID, scope, recorded label, date, decision authority
artifacts.csv        # requirement/code/test/review/release links and revisions
reviews_blind.csv    # separate raw human assessments, missing reason
adjudicated.csv      # gold after reconciliation, evidence references
splits.csv           # dev/holdout/external, cluster and inclusion probability
masks.json           # known injected stale, missing, wrong digest, wrong scope
predictions.csv      # method/version, predicted label, coverage, reasons
metrics.json         # numerator, denominator, CI, agreement contingency
run_manifest.json    # code SHA, toolchain, seeds, execution time, full suite control
~~~

같은 압축 파일이라도 버전이 다르면 다른 artifact ID와 해시를 등록한다. 외부 자료 오류 정정(errata)은 기존 관측을 덮어쓰지 않고 새로운 사건으로 등록한다. 출처 접근이 막히면 내용이 없다는 의미로 해석하지 않는다. 이러한 운영안은 위 데이터 배포의 수정 이력과 버전 정보에 근거한 제안이다. https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; https://zenodo.org/records/16392320 ; https://testroots.github.io/travistorrent-site/page_access/

### 8.3 조사에서 얻지 못한 근거

- 전체 D102 조건을 만족하는 독립 adjudicated gold, 두 실제 독립 감사자의 공개 원판정 및 inter-reviewer agreement: not found.
- 위 Swift 9건의 당시 전체 자료의 commit SHA 봉인 및 전체 test job 로그·검토 당시 권한/정책 원본·release asset digest: not found. 결정 공지와 현재 문서·일부 구현/릴리스 원문만 확인했다.
- 역사적 내부 채택 복원 시스템의 기준 FAR, 신뢰도 가중치, 적정 자동 승인 임계값: not found.
- DevGPT, QuixBugs 실험 자료, iDFlakies 대용량 데이터의 명시적 전체 재배포 라이선스 원문 및 실제 파일 실행 확인: not found.
- CROP 전체 원 라이선스 파일 읽기, 전체 수정본의 실제 재현 빌드 성공률: not found.
- 최신 review automation 패키지의 원문 및 실제 다운로드 검증: not found.
- 자율 에이전트 개발 전반의 데이터셋 중 D102 목표를 직접 점수화하는 공개 경진대회: not found. MSR 2017 TravisTorrent 및 MSR 2024 DevGPT는 관련 데이터 경진대회로만 사용했다.
- 실제 소스 자료의 대규모 파일 다운로드, 독립 오라클 실행, 맹검 실험은 수행하지 않았다. 결과를 조작해 채우지 않는다. Swift fixture 분할과 규칙은 조사자의 사후 구성이고, 내부 목표·임계값을 임의 확정하지 않았다.

## 9. 결론 — 이 관점이 우리 경우에 바꾸는 것 → 출처

| 우리 경우의 변경·권고 | 증거 수준 및 직접 근거 URL |
|---|---|
| 공개 골드의 첫 묶음으로 Swift의 수락·거절·수정 요청 사건을 도입하고 역사적 날짜·범위·결정자 원문을 따로 보존 | 공식 판정 기록: https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724 ; https://forums.swift.org/t/accepted-se-0434-usability-of-global-actor-isolated-types/72743 ; https://forums.swift.org/t/rejected-se-0534-opt-in-exact-matching-for-version-identifiers/88571 |
| 구현 PR·다른 범위의 공개 패키지·현재 상태를 채택 정답으로 자동 승격하지 않음 | 공식 반례: https://github.com/swiftlang/swift-package-manager/pull/9812 ; https://forums.swift.org/t/rejected-se-0534-opt-in-exact-matching-for-version-identifiers/88571 ; https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724 |
| 검토 당시의 중간 수정본·폐기 후보까지 증거를 복원하고 독립 검토와 수정본 일치를 정책별 검증 | CROP 및 실제 정책 도구: https://zenodo.org/records/3599150 ; https://crop-repo.github.io/ ; https://gerrit-review.googlesource.com/Documentation/config-labels.html ; https://gerrit-review.googlesource.com/Documentation/config-submit-requirements.html |
| 원 테스트 성공과 독립 오라클 성공을 분리하고, 반복/실패 로그를 남김 | 실행형 benchmark: https://github.com/rjust/defects4j ; https://doi.org/10.1016/j.jss.2020.110825 ; https://github.com/ASSERT-KTH/quixbugs-experiment ; https://sites.google.com/view/flakytestdataset |
| CI 결측·삭제·언어별 parser와 에이전트 대화 연결을 별도 검증 | 공개 경진대회 자료 및 결함 설명: https://testroots.github.io/travistorrent-site/ ; https://testroots.github.io/travistorrent-site/page_access/ ; https://github.com/NAIST-SE/DevGPT ; https://2024.msrconf.org/track/msr-2024-mining-challenge |
| 소스의 불변 식별과 관측 시각, 릴리스 자산 서명/해시를 별도 증거로 저장 | 공개 아카이브·표준·로그: https://www.iso.org/standard/89985.html ; https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; https://docs.sigstore.dev/logging/overview/ |
| 변경 영향 재검증 선택을 전체 시험 대조로 평가하며 환경·오라클 의존성도 저장 | Java RTS 구현 및 실험 설계 근거: https://github.com/gliga/ekstazi ; https://github.com/rjust/defects4j |
| FAR뿐 아니라 coverage·recall·독립 평가자 일치도와 결측 경계, 진짜 보류 성능을 함께 보고 | 공식 사건 표본의 제한 및 평가 방식: https://forums.swift.org/t/returning-or-rejecting-all-the-deferred-evolution-proposals/60724 ; https://forums.swift.org/t/rejected-se-0534-opt-in-exact-matching-for-version-identifiers/88571 ; https://doi.org/10.1177/001316446002000104 |
