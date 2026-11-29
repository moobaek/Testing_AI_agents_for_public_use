---
id: R040-astra
question_id: R040
domain: requirements-engineering
source: astra
title: 명세 주도 개발 도구의 산출물 비교
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #10 — 도구별 명세·설계·작업 파일을 공통 그래프 산출물과 상태 전이로 연결할 기준을 얻는다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R040 · 명세 주도 개발 도구의 산출물 비교

- 조사: gpt-6.2-astra(high) · 2026-11-29 14:51:04 KST
- 질문 문서: queue/R040-scout-requirements-agents-10.md

## 요약

[확립·문서 동작] Spec Kit는 명세·계획·작업 간 불일치를 검사한다. Kiro는 같은 세 파일을 단계별 검토 또는 일괄 초안 생성으로 만들 수 있고, OpenSpec은 현재 동작과 제안된 변경분을 다른 경로에 둔다.[1][2][3][4][5]
[관행·권고] 상호운용의 기준을 파일 이름보다 ‘요구 버전→설계 조각→작업→검증’ 경로에 둔다. 구현 완료, 시험 통과, 사람의 채택은 각각 다른 사건으로 남긴다.[1][3][4][6]

## (a) 공통 산출물의 경계

| 개념 | 팀 교환 형식에서의 정의와 경계 |
|---|---|
| 명세(specification) | 사용자에게 보이는 의무·제약과 적용 범위의 집합이다. 구현을 교체해도 외부 동작이 같다면 대개 그 선택은 설계에 둔다.[1][5] |
| 계획·설계(plan/design) | 요구를 실현하기 위한 구성요소, 인터페이스, 선택 이유 및 실행 전략이다. 새 외부 의무가 필요하면 요구 변경으로 되돌린다.[1][3][5] |
| 작업(task) | 특정 설계 조각을 구현하거나 검증하기 위해 한 담당자가 완료 표시할 수 있는 단위다. 작업의 체크 표시는 결과물이 인수 조건을 만족했다는 증거와 별개다.[1][4] |
| 인수 시나리오(acceptance scenario) | 정해진 시작 상태에서 사건을 일으켰을 때 관측할 결과를 기술한 예다. Gherkin에서는 Given이 전제, When이 사건, Then이 기대 결과다. 실행하려면 단계와 테스트 코드가 연결돼야 한다.[6] |
| 변경 제안(change proposal) | 현재 기준선(baseline)을 어떻게, 왜 바꿀지 검토하기 위한 객체다. 대상과 변경분(delta)이 있어야 현재 동작과 새 의도를 비교할 수 있다.[4][5] |

## (b) 절차, 채택 신호와 성과 증거

| 도구 | 문서에 명시된 절차 | 검증된 범위 |
|---|---|---|
| GitHub Spec Kit | 요구 기술→기술 계획→작업 분해→구현. 모호성 해소, 체크리스트, 산출물 분석을 선택할 수 있고 구현 뒤 누락을 점검한다.[1] | 공식 소개는 조회 당시 GitHub 별 147,000개 이상을 표시했다. 별은 공개 관심 지표이며 활성 팀 수나 결함률 측정은 아니다.[7] |
| Kiro Specs | Feature Spec은 요구 우선과 설계 우선 두 진입점을 제공한다. Quick Spec은 초기에 질문하고 세 파일을 연속 생성한다.[2][3] | 발행사가 설명한 제품 동작이다. 두 모드의 사용자별 채택률과 동일 과제에서의 결함 감소량은 찾지 못함.[2][3] |
| OpenSpec | 변경 폴더에서 제안·동작 변경분·설계·작업을 편집하고 구현 후 보관 단계에서 현재 명세에 반영한다.[4][5] | 공개 저장소에서 문서 형식과 명령을 확인할 수 있다. 세 제품을 같은 팀·작업으로 배정한 독립 성과 비교는 찾지 못함.[4][5][8] |
| Cucumber/Gherkin | 기능·규칙 아래 구체적인 시나리오를 두고 단계 정의를 통해 실행한다.[6] | 실행 가능한 인수 예시의 교환 대상이다. [6]에서 변경 제안이나 독립 승인 절차는 찾지 못함.[6] |

[확립·관찰] Hill(2026)은 공개 저장소 119개, 풀 리퀘스트 88,052건에서 주로 이슈·티켓 참조를 조사했다. 위험 특성을 맞춘 뒤 결함 유입 차이는 −0.6%p(p=0.133)였다. 표본 저장소에 SDD 도구 산출물을 커밋한 사례가 없어 이 수치로 세 제품의 효과를 추정할 수 없다.[8]

## (c) 파일·명령·승인점

| 도구 | 입력→출력과 결정점 |
|---|---|
| Spec Kit | 에이전트 안에서 문서 표기 기준 `/speckit.specify`→`spec.md`, `/speckit.plan`→`plan.md`, `/speckit.tasks`→`tasks.md`로 진행한다. `/speckit.analyze`는 세 파일을 읽고 불일치를 보고한다. `/speckit.implement`는 미체크 항목이 있으면 진행 여부를 묻는다. 사용자 정의 체크리스트의 체크는 요구 품질 검토를 뜻한다. 호출 표기는 에이전트별로 다르다.[1] |
| Kiro | 세션에서 모드를 고른다. `.kiro/specs/` 아래 `requirements.md`는 사용자 스토리와 EARS(Easy Approach to Requirements Syntax) 인수 기준, `design.md`는 아키텍처, `tasks.md`는 구현 단위다. Quick Spec에서는 중간 승인 없이 초안을 만든 뒤 작업 목록에서 검토한다. 요구 수정 뒤 Sync Files로 작업을 재생성할 수 있다. 질문의 Quick Plan 주소는 Quick Spec으로 연결된다.[2][3] |
| OpenSpec | 현행 2.x 안내의 일반 호출은 `/openspec-propose`→`/openspec-apply-change`→`/openspec-archive-change`이다. 변경 폴더의 `proposal.md`, `design.md`, `tasks.md`, `specs/<기능>/spec.md`가 현재 `openspec/specs/<기능>/spec.md`와 구별된다. 추가·수정·제거 변경분을 검토한 뒤 보관한다. README는 코드 작성 전 계획 검토를 안내하며 산출물 편집은 유연하게 허용한다.[4][5] |
| Gherkin | `.feature`의 Scenario와 Given/When/Then을 단계 정의에 연결한다. 문장을 Markdown으로 옮길 수 있어도 원래 실행 코드·환경과의 연결은 별도 보존해야 한다.[6] |

## (d) 충돌과 유지 비용

[관행·설계안] 두 변경이 같은 요구 버전을 수정하면 보관 직전에 부모 버전을 대조한다. 부모가 바뀌었으면 두 변경분을 다시 검토한다. 한쪽 보관 성공을 다른 쪽 변경의 의미상 승인으로 해석하지 않는다.[4][5]
[관행·설계안] 요구 변경 시 그 버전을 입력으로 쓴 설계·작업·시나리오에 ‘재검토 필요’를 붙인다. 시험 실행은 실행 당시 코드·명세 버전에 귀속하고 예전 통과 기록을 새 기준선으로 옮기지 않는다.[1][2][6]
[논쟁] 문서를 더 많이 만들면 결함이 줄어든다는 인과 효과는 확정하기 어렵다. 짧은 변경은 행위·범위·인수 예시만으로 시작하고, 여러 인터페이스나 대안 선택이 있으면 설계 조각을 더한다. 복잡한 변경에 명세가 더 자주 붙는 선택 효과를 감안한다.[5][8]
[관행] Markdown·EARS·Gherkin·도구 명령은 이식 단위가 다르다. 파일 이름을 같게 만드는 변환은 편집 가능 여부, 시나리오의 실행 가능 여부, 승인 주체를 보장하지 않는다. 교환 중 잃는 속성을 기록한다.[1][2][4][6]

## (e) 최소 그래프 매핑

| 입력 객체 | 팀 그래프에서 보존할 간선·전이(설계안) |
|---|---|
| 발화·변경 제안 | 발화→제안→대상 기준 버전. 제안은 초안·검토·승인/반려 상태를 갖는다. 원도구 경로와 절 식별자를 둔다.[1][4][5] |
| 요구·인수 시나리오 | 요구 버전→적용 결정, 시나리오→검증 대상 요구 버전. 시나리오에는 전제·사건·기대 관측, 가능하면 실행 단계 정의 ID를 둔다.[2][3][6] |
| 계획·설계 | 조각→실현 대상 요구, 조각→선택한 결정. 같은 도구 파일 안에 여러 조각이 있어도 각 조각에 안정된 ID를 준다.[1][3][5] |
| 작업·실행·판정 | 작업→설계 조각, 코드 변경→작업, 시험 실행→시나리오·코드 버전, 판정→근거 실행·독립 검토자. 수입 시 상태를 모르면 미정으로 둔다.[1][4][6] |

[관행·왕복 예시] ‘일시정지 후 재개’ 변경의 시나리오가 재개 후 대기열 순서 보존을 요구한다면 그 순서가 요구의 관측값이다. 큐 저장 방식은 설계 조각, 저장 로직 수정은 작업, 재개 전후 순서 비교는 시험이다. 이 네 ID가 연결돼야 설계 교체 뒤에도 같은 요구가 검증됐는지 추적할 수 있다.[1][5][6]

## 출처

[1] GitHub · Agentic SDD 명령 참조 · 2026 조회판 · <https://github.github.com/spec-kit/reference/agentic-sdd.html>

[2] Kiro · Quick Spec · 2026 조회판 · <https://kiro.dev/docs/specs/quick-spec/>

[3] Kiro · Feature Specs · 2026 조회판 · <https://kiro.dev/docs/specs/feature-specs/>

[4] Fission-AI · OpenSpec README · 2026 조회판 · <https://github.com/Fission-AI/OpenSpec>

[5] Fission-AI · OpenSpec concepts · 2026 조회판 · <https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/docs/concepts.md>

[6] Cucumber · Gherkin Reference · 2026 조회판 · <https://cucumber.io/docs/gherkin/reference/>

[7] GitHub · GitHub Spec Kit · 2026 조회판 · <https://github.github.com/spec-kit/>

[8] B. Hill · Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects · 2026 · <https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 산출물 수 대신 요구·설계·작업·실행 간 버전 경로를 교환한다. | [[1]](https://github.github.com/spec-kit/reference/agentic-sdd.html) · [[3]](https://kiro.dev/docs/specs/feature-specs/) · [[6]](https://cucumber.io/docs/gherkin/reference/) |
| 변경 제안과 현재 기준선을 분리하고 보관 전에 충돌을 확인한다. | [[4]](https://github.com/Fission-AI/OpenSpec) · [[5]](https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/docs/concepts.md) |
| 단계별 사람 승인과 일괄 초안 생성을 구별하고 팀 성과를 따로 계측한다. | [[2]](https://kiro.dev/docs/specs/quick-spec/) · [[7]](https://github.github.com/spec-kit/) · [[8]](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84) |
