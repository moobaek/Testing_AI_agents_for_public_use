---
id: R026-astra
question_id: R026
domain: requirements-engineering
source: astra
title: 문서형 요구관리 도구 비교
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #26 — 오픈소스 요구관리 도구의 실제 파일 구조와 검사 기능을 비교해 자체 그래프 기반 관리에 재사용할 부분을 찾는다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R026 · 문서형 요구관리 도구 비교
- 조사: gpt-6.2-astra(high) · 2026-11-29 15:12:57 KST
- 질문 문서: queue/R026-scout-requirements-classic-26.md

## 요약

확립 — 세 도구 모두 요구와 시험을 텍스트로 표현하지만, Doorstop은 문서 트리와 부모 지문, Sphinx-Needs는 형식 있는 링크와 빌드 규칙, StrictDoc은 문법과 관계 역할을 명시한다.[1][2][4][7]
관행(제안) — 온톨로지(ontology)가 식별자·관계·버전을 정하고, 한 방향으로 내보낸 사본을 도구에 검사시킨다. 검사 결과는 해당 버전의 관찰로 기록한다.[2][4][7]
논쟁 — 공개 사례만으로는 동일한 프로젝트의 관리 공수 순위를 결정하기 어렵다.[3][5][6][8]

## (a) 무엇을 식별하고 무엇을 검사하는가

| 항목 | Doorstop | Sphinx-Needs | StrictDoc |
|---|---|---|---|
| 확립 · 저장 단위와 계층 | YAML 파일 하나가 항목 하나다. 디렉터리는 문서, 문서 사이의 부모 관계는 트리다.[1] | reStructuredText 문서 안 지시문(directive)이 항목이다. 문서의 배치와 항목 사이의 관계는 별개다.[4][5] | SDoc 파일의 문서·절·노드로 본문을 구성한다. 절에 포함되는 것과 다른 요구의 부모가 되는 것은 서로 다른 구조다.[7] |
| 확립 · 식별 | 문서 접두어와 번호가 항목의 고유 식별자(UID)를 이룬다. 표시 순서인 level과 구분한다.[2][3] | req, spec, test 등에 명시적 id를 부여하고 그 값으로 연결할 수 있다.[5] | UID는 사람이 참조하는 키다. 별도 기계 식별자(MID)를 유지하면 이름 변경 전후의 노드를 추적하는 데 쓸 수 있다.[7] |
| 확립 · 관계와 속성 | 자식의 links에 부모 UID와 검토 당시의 지문(fingerprint)을 담는다. active, normative, reviewed와 확장 속성이 있다.[2] | 항목 유형, 필드, 링크 유형을 설정할 수 있고 역링크도 제공한다. 스키마에서 허용 대상과 필수 필드를 규정한다.[4] | 문법에 필드 형식과 필수 여부, 관계 유형과 역할을 선언한다. 예컨대 Parent에 Refines 역할만 허용한 문법은 다른 관계를 오류로 처리한다.[7] |
| 확립 · 검사의 범위 | v2.1의 비활성 항목은 검증에서 제외된다. 임의 확장 속성은 설정해야 지문에 들어가며, 등록된 속성이 항목에서 빠져도 경고가 없을 수 있다.[2] | 스키마 위반의 심각도와 빌드 옵션이 관문 동작을 결정한다. 경고를 실패로 만들려면 -W를 쓴다.[4] | 문법과 관계를 검증하면서 정적 HTML을 만들 수 있다. 파일이나 함수로의 연결도 표시할 수 있다.[7][9] |

관행(해석) — 같은 UID가 다음 커밋에도 있다는 사실은 두 본문의 의미가 같다는 증거로 쓰기 어렵다. 영구 키와 판본 키를 분리하고, 표시 이름은 어느 키로도 사용하지 않는 편이 변경 검토에 알맞다.[2][4][7]

## (b) 공개 사례와 수치의 해석

| 관찰한 자료 | 확인한 범위 |
|---|---|
| 확립 · Doorstop 자체 사용 | 개발자는 자체 시험의 추적에 사용했다고 보고했다. 공개 표에서 REQ007과 TUT009, HLT002가 같은 행에 나타난다. 논문의 4개 문서 디렉터리 예시는 구조 설명용이며 조직의 실측 규모가 아니다.[3][10] |
| 확립 · Sphinx-Needs | 자동차 설계 튜토리얼은 요구를 정의하고 연결해 보고서를 만드는 예다. 프로젝트의 tests에는 doc_test, fixtures, schema, benchmarks가 있다. 시험 입력의 존재로 제품 개발 공수를 계산할 수는 없다.[5][6] |
| 확립 · StrictDoc | 사용자 설명서 자체가 UID와 문법을 갖는 SDoc 원본이다. 개발 지침에는 통합 시험 및 웹 종단 간 시험이 따로 있고, HTML 검사에는 추가 의존성이 있다.[7][8] |

논쟁 — 공개 자료에서 동일 인력·동일 링크 수·동일 변경 시나리오로 측정한 세 도구의 작업 시간, 오검출률 및 대규모 빌드 지연 분포는 찾지 못함. 따라서 기능표에는 속도 순위를 부여하지 않는다.[3][5][6][8]

## (c) 같은 작은 프로젝트를 변경하고 다시 검사하기

관행(실험 가정) — 빈 이름 저장을 다룬다. REQ001은 “빈 이름은 거부한다”, DES001은 “저장 전에 길이를 검사한다”, TST001은 “빈 문자열 입력 시 거부를 확인한다”이다. 정답 간선은 DES001 → refines → REQ001과 TST001 → verifies → DES001이다. 아래는 문서 예제를 이 모델에 맞춘 재현 절차다.[1][4][7]

| 도구 | 입력과 실행 절차 | 비교할 출력 |
|---|---|---|
| Doorstop | 빈 Git 작업 사본에서 `doorstop create REQ req`, `doorstop create DES design --parent REQ`, `doorstop create TST test --parent DES`를 실행한다. 각 접두어에 `doorstop add`로 하나씩 추가해 본문을 채우고, 실제 발급된 ID로 `doorstop link DES001 REQ001`, `doorstop link TST001 DES001`을 실행한다.[1] | `doorstop` 검증 후 `doorstop publish all ./public`로 표를 확인한다. 최초 연결을 검토한 뒤 부모 본문을 바꾸고, 의심 링크가 어느 자식에 생기는지 기록한다.[1][2][11] |
| Sphinx-Needs | Sphinx 원본의 conf.py에서 extensions에 sphinx_needs를 넣고 index.rst에 req/spec/test 지시문과 각 :id:를 둔다. 기본 :links:로 각각 부모 ID를 지정한다. 유형을 보존할 실험에서는 refines와 verifies를 링크로 선언하고 허용 대상 유형도 설정한다.[4][5] | `sphinx-build -W -b html src out/html` 및 `sphinx-build -W -b needs src out/needs`로 출력을 나누고 needs.json에서 ID와 방향을 대조한다. 문서 빌드와 시험 결과 가져오기는 별도 단계다.[4][5] |
| StrictDoc | 하나의 .sdoc에 [DOCUMENT]와 TITLE을 쓰고 [REQUIREMENT] 노드 세 개에 UID와 STATEMENT를 둔다. 자식 노드에는 RELATIONS 아래 `- TYPE: Parent`와 들여쓴 `VALUE: REQ001` 또는 `VALUE: DES001`을 둔다. 역할을 구분할 때는 문법에도 역할을 선언한다.[7] | `strictdoc export .` 실행 후 정적 HTML의 정방향·역방향을 읽는다. 문법이 허용하지 않는 역할로 바꾼 시험과 본문만 바꾼 시험의 결과를 따로 기록한다.[7][9] |

관행(이번 실행 기록) — 실행 경로와 기본 Python에서 세 제품을 확인했으나 실행 파일·모듈을 발견하지 못했다. 설치 없이 표준 Python 메모리에서 위 세 노드와 두 간선을 만들어 아래 어댑터 규칙만 직접 실행했다. 제품 고유 명령의 종료 코드·경고·내보내기 결과는 미측정이다.[1][4][9]

| 입력 조작 | 어댑터 실측 결과 |
|---|---|
| 목표 판본이 모두 1인 최초 그래프 | 오류 목록이 비었다. JSON 직렬화 결과는 `[["DES001","refines","REQ001",1],["TST001","verifies","DES001",1]]`였다.[2][4][7] |
| REQ001만 판본 2로 변경 | DES001의 refines에 stale 1건이 나왔다. 목표 판본과 현재 판본이 달랐다.[2][7] |
| 시험의 목표를 존재하지 않는 DES999로 교체 | TST001의 verifies에 missing 1건이 나왔다. 목표 노드가 없었다.[4][7] |

관행(재현 코드) — 아래 코드는 위 실측의 핵심인 목표 존재·판본 비교와 최초 간선 내보내기를 재현한다. 관계 유형 규칙이나 제품 자체 진단은 앞 표의 별도 시험 대상으로 둔다.[2][4][7]

```python
import json

versions = {"REQ001": 1, "DES001": 1, "TST001": 1}
edges = [("DES001", "refines", "REQ001", 1),
         ("TST001", "verifies", "DES001", 1)]

def check(versions, edges):
    findings = []
    for source, relation, target, expected_version in edges:
        if target not in versions:
            findings.append((source, relation, target, "missing"))
        elif versions[target] != expected_version:
            findings.append((source, relation, target, "stale"))
    return findings

print(json.dumps(edges))
assert check(versions, edges) == []
versions["REQ001"] = 2
assert check(versions, edges) == [("DES001", "refines", "REQ001", "stale")]
broken = [("TST001", "verifies", "DES999", 1)]
assert check(versions, broken) == [("TST001", "verifies", "DES999", "missing")]
```

## (d) 정적 빌드에서 빠지는 판단

관행 — 설계·시험이 같은 부모 키를 사용하더라도 두 간선의 뜻은 다르다. Doorstop 문서 쌍이나 Sphinx 기본 links만 받으면 관계를 복구할 매핑표가 필요하다. 매핑 후보가 여럿이면 원문·그래프 양쪽의 ID를 남기고 보류한다.[1][4][7]
관행 — 상위 요구를 “공백만 있는 이름도 거부”로 고치면 기존 시험은 계속 같은 UID를 가리킨다. 정적 링크 검사는 해당 입력을 실행했는지 알 수 없으므로 시험 정의와 시험 실행(run)을 별도 노드로 연결한다.[2][4][7]
관행 — 검토 지문을 일괄 갱신하거나 경고를 무시한 성공 빌드는 독립 승인 근거로 쓰기 어렵다. 지문 해제, JUnit 결과 수집, HTML 생성 각각의 실행자·입력 판본·종료 상태를 별도로 남긴다.[2][4][11]

## (e) 비교 행렬과 최소 어댑터

| 동일 입력에 대한 판정 기준 | Doorstop | Sphinx-Needs | StrictDoc |
|---|---|---|---|
| 서로 다른 두 관계를 복원 | 문서 쌍 매핑 필요 [1][3] | 별도 링크 유형 선언 [4] | 문법과 역할 선언 [7] |
| 상위 항목 수정 뒤 재검토 | 부모 지문 비교 [2] | 버전별 JSON 비교 또는 외부 영향 분석 [4] | Git 차이 보기와 MID, 재검토 정책은 별도 [7] |
| 시험 실행 증빙 | 항목과 실행 로그 결합 필요 [1][3] | 별도 확장으로 JUnit 수집 [4] | 파일 추적과 실행 결과의 판본 결합 필요 [7] |

관행(측정 규약) — 입력 원본·도구 버전·설정·Git 판본을 고정하고 정상, 누락 ID, 잘못된 관계 유형, 변경된 부모, 시험 미실행의 다섯 입력을 각각 새 출력 디렉터리에서 처리한다. 각 칸에 종료 코드, 경고 위치, 내보낸 노드·간선 수, 실행 초, 사람의 수정 분을 기록한다. 누락률은 예상 진단 중 발생하지 않은 수 / 예상 진단 수로 정의하며 분모가 0이면 해당 없음이다.[2][4][6][7]

## 출처


[1] Doorstop 프로젝트 · Doorstop · 발행 연도 확인 못 함 · https://doorstop.readthedocs.io/en/latest/index.html

[2] Doorstop 프로젝트 · Item, v2.1 · 발행 연도 확인 못 함 · https://doorstop.readthedocs.io/en/v2.1/reference/item/

[3] J. Browning · R. Adams · Doorstop: Text-Based Requirements Management Using Version Control · 2014 · https://file.scirp.org/pdf/JSEA_2014032713545074.pdf

[4] useblocks · Sphinx-Needs across the V-model, 9.3.0 · 발행 연도 확인 못 함 · https://sphinx-needs.readthedocs.io/en/stable/v_model.html

[5] useblocks · Tutorial, 9.3.0 · 발행 연도 확인 못 함 · https://sphinx-needs.readthedocs.io/en/stable/tutorial.html

[6] useblocks · sphinx-needs/tests · 발행 연도 확인 못 함 · https://github.com/useblocks/sphinx-needs/tree/master/tests

[7] StrictDoc 프로젝트 · User Guide, SDoc 원본 · 발행 연도 확인 못 함 · https://raw.githubusercontent.com/strictdoc-project/strictdoc/main/docs/strictdoc_01_user_guide.sdoc

[8] StrictDoc 프로젝트 · Developer Guide · 발행 연도 확인 못 함 · https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_11_developer_guide.html

[9] StrictDoc 프로젝트 · StrictDoc README · 발행 연도 확인 못 함 · https://github.com/strictdoc-project/strictdoc

[10] Doorstop 프로젝트 · Published Documents · 발행 연도 확인 못 함 · https://doorstop-dev.github.io/doorstop/

[11] Doorstop 프로젝트 · Quickstart · 발행 연도 확인 못 함 · https://doorstop.readthedocs.io/en/latest/getting-started/quickstart.html

## 우리 경우의 권고

| 권고(관행 제안) | 근거 출처 |
|---|---|
| 온톨로지에서 (출발 ID, 관계, 도착 ID, 도착 판본)를 추출하고, 유형별 허용 관계표로 도구 입력을 생성한다. 표현할 수 없는 관계는 진단으로 반환한다. | [도구별 관계 정의 1](https://doorstop.readthedocs.io/en/latest/index.html) · [4](https://sphinx-needs.readthedocs.io/en/stable/v_model.html) · [7](https://raw.githubusercontent.com/strictdoc-project/strictdoc/main/docs/strictdoc_01_user_guide.sdoc) |
| 검사 결과는 검사자·판본·위치가 있는 진단 노드로만 수집한다. 지문 갱신과 최종 승인은 각각 별도 권한으로 실행한다. | [2](https://doorstop.readthedocs.io/en/v2.1/reference/item/) · [11](https://doorstop.readthedocs.io/en/latest/getting-started/quickstart.html) |
| 공개 예제에서 정상/오류 입력을 선정하고 추적 결과와 실제 시험 실행을 각각 대조한 뒤 도구를 고른다. | [4](https://sphinx-needs.readthedocs.io/en/stable/v_model.html) · [6](https://github.com/useblocks/sphinx-needs/tree/master/tests) · [8](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_11_developer_guide.html) |
