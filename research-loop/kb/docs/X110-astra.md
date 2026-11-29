---
id: X110-astra
question_id: X110
domain: development-management
source: astra
title: 설계도와 코드 의존성의 구조 이탈
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #47 — 설계도 판이 표시하는 구조와 실제 코드 구조의 불일치를 자동 검출하고 신규 구조 위반을 차단한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# X110 · 설계도와 코드 의존성의 구조 이탈
- 조사: gpt-6.2-astra(high) · 2026-11-29 15:46:49 KST
- 질문 문서: queue/X110-scout-gaps2-47.md

## 요약

- **관행 · VCCA 권고** — 버전이 붙은 설계 규칙을 기준으로, 코드에서 해석한 직접 의존·금지된 도달 경로·순환 묶음을 각각 판정한다. 경고마다 규칙 ID와 재현 가능한 경로를 돌려주어야 수정할 위치를 알 수 있다.[1][2][3]
- **확립** — 공개 시스템 14개·릴리스 485개를 추적한 연구에서는 순환 묶음이 합쳐지거나 갈라졌다. 버전 간에는 경고 개수와 함께 영향받는 모듈과 묶음 크기를 추적할 근거가 있다.[4]
- **논쟁** — 구조적 냄새(architectural smell)와 설계상 금지는 다른 판단이다. VCCA 규칙에 대한 검출 성능은 직접 주입한 위반 및 허용 대조군으로 따로 교정해야 한다.[4][5][6]

## (a) 설계 그래프와 추출 그래프

**관행 · 측정 계약** — 분석 시점 t의 구현 그래프(dependency graph)를 Gₜ=(Vₜ,Eₜ)로 둔다. 노드 Vₜ는 정규화한 모듈 ID, 방향 간선 u→v는 u가 v를 가져온다는 뜻이다. 각 간선에는 언어, 소스 위치, 실행용·타입 전용 구분, 해석 근거를 붙인다. 같은 대상을 두 방식으로 가져오더라도 그래프에는 한 간선으로 두고 소스 위치는 모두 보존한다.[1][2][7]

**관행 · 설계 계약** — 같은 버전의 매핑 m은 모듈을 설계 계층으로 보낸다. 허용 계층 쌍 A, 금지 쌍 F, 반드시 있어야 할 관계 Q를 명시한다. 전부 열거한 허용 목록에서만 A 밖을 자동 금지할 수 있다. 일부 금지만 선언한 설계에서 언급이 없는 간선은 미정이며, 단지 허용된 간선이 구현에 없다는 이유로 누락 오류를 내지 않는다. 필수 관계의 부재만 Q로 검사한다.[1][2]

**확립** — 강연결요소(strongly connected component, SCC)는 내부의 모든 노드 쌍이 양방향으로 도달할 수 있는 최대 집합이다. 크기가 둘 이상인 SCC 또는 자기 간선이 있는 단일 노드에는 순환이 있다. 같은 SCC 안에 여러 순환 경로가 있을 수 있으므로 개별 경로와 순환 묶음의 건수는 달라진다.[3][4]

## (b) 보고할 지표와 분모

| 지표 | 산식·단위·해석 |
|---|---|
| 직접 위반 | **관행 · 제안** — 금지 쌍을 검사하는 경우 W={(u,v)∈Eₜ : (m(u),m(v))∈F}. 직접 위반 수는 서로 다른 간선의 수 ｜W｜건, 비율은 ｜W｜/분류·해석된 검사 대상 직접 간선 수다. 규칙별 경고 수도 따로 남기고 동일 간선을 전체에 중복 합산하지 않는다.[1][2] |
| 도달성(reachability) | **확립·응용** — R(u,v)=1은 길이 1 이상인 유향 경로 u→…→v가 있음을 뜻한다. 금지 종점 쌍의 위반 수는 검사 대상 (u,v)에 대한 ΣR(u,v)이며 단위는 ‘순서 있는 모듈 쌍’이다. 여러 우회 경로가 있어도 한 쌍으로 세고 설명용 경로 하나를 출력한다.[1][2] |
| 순환의 크기와 영향 | **관행 · 제안** — 순환 SCC 개수(묶음), 최대 SCC의 모듈 수(개), 순환 SCC에 속한 모듈 수/검사한 전체 모듈 수를 함께 쓴다. 예를 들어 서로 다른 두 묶음이 연결되어 하나로 합쳐지면 묶음 수가 줄어도 최대 크기는 커질 수 있다.[3][4] |
| 불안정성(instability) | **확립** — Martin의 원 정의는 I=Cₑ/(Cₐ+Cₑ)다. Cₐ는 해당 범주 안의 클래스에 의존하는 바깥 클래스 수, Cₑ는 바깥 클래스에 의존하는 안쪽 클래스 수다. 범위는 0~1, 단위는 없다. Cₐ+Cₑ=0이면 미정이다. VCCA가 클래스를 모듈로 바꾸어 세면 ‘모듈 단위 변형’이라고 명시한다. I는 수정 빈도나 결함 확률의 단위가 아니다.[8] |
| 경고의 정확도 | **확립·응용** — 검토된 동일 단위(규칙 ID, 시작·종점 또는 주입 사례)에 대해 정밀도(precision)=TP/(TP+FP), 재현율(recall)=TP/(TP+FN). TP는 올바르게 경고, FP는 허용 대상을 잘못 경고, FN은 실제 위반을 놓친 수다. 분모가 0이면 미정이며, 판정 불명·해석 실패를 정답 음성에 넣지 않는다.[6][7] |

## (c) 구현 가능한 규칙과 종단 연구의 관측값

**관행 · TypeScript 규칙 예** — 설계에서 ‘core는 ui를 참조할 수 없다’고 정한 가상 경로에 대한 dependency-cruiser 설정 조각이다. 첫 규칙은 직접 금지, 둘째는 중간 모듈을 경유하는 경우를 포함한 도달 금지, 셋째는 순환 경고다. 실제 적용 전에 계층명과 루트 매핑을 승인된 설계에 맞춘다.[1]

```json
{
  "forbidden": [
    {"name": "core-no-ui-import", "severity": "error",
     "from": {"path": "^src/core/"}, "to": {"path": "^src/ui/"}},
    {"name": "core-no-ui-path", "severity": "error",
     "from": {"path": "^src/core/"}, "to": {"path": "^src/ui/", "reachable": true}},
    {"name": "no-module-cycle", "severity": "warn",
     "from": {}, "to": {"circular": true}}
  ]
}
```

**관행 · Python 규칙 예** — Import Linter의 layers 계약에 상위부터 ui, service, core를 나열하면 하위에서 상위로 향하는 간접 import도 검사한다. forbidden 계약은 기본적으로 후손 모듈과 간접 import까지 포함하므로 TypeScript의 직접 간선 결과와 비교하려면 규칙의 의미를 먼저 맞춘다.[1][2][9]

| 자료 | 관측값과 적용 경계 |
|---|---|
| Gnoyke·Schulze·Krüger, 2024 | **확립** — 공개 시스템 14개의 릴리스 485개를 조사했다. 버전을 넘어 추적한 순환 계보에서 병합·분할을 한 번 이상 겪은 것은 클래스 수준 20/1,578개(1.3%), 패키지 수준 7/76개(9.2%)였다. 같은 구조도 집계 수준을 바꾸면 관측 결과가 달라진다.[4] |
| Sas·Avgeriou·Uyumaz, 2022 | **확립** — 산업용 C/C++ 프로젝트 9개에서 각각 30회가 넘는 릴리스와 2년 넘는 개발 이력을 분석하고 개발자·설계자 12명을 인터뷰했다. 연구에서는 냄새 유형별 생존 양상과 영향 범위가 달랐다. VCCA의 TypeScript·Python 경고율은 이 표본에서 측정하지 않았다.[10] |
| Baabad 외, 2025 | **확립** — 경력자 130명의 설문과 구조방정식 모형(structural equation modelling)을 사용했다. 대부분의 지표 분류와 구조 침식 사이에 관계가 있었지만 복잡성과 기술부채 분류에서는 유의미한 관계를 뒷받침하지 못했다. 이 표본의 단위는 응답자이며 코드 버전 추적이나 탐지기의 정답 비교가 아니다.[5] |

## (d) 도구가 놓치는 간선과 예외가 숨기는 경로

| 조건 | 오판을 줄이는 처리 |
|---|---|
| 동적 import(dynamic import) | **확립·응용** — dependency-cruiser는 문자열 리터럴을 해석할 수 있지만 변수·표현식으로 조합한 대상에는 한계가 있다. Python도 importlib.import_module의 대상 이름을 실행 중 정할 수 있다. 플러그인 등록 목록과 대표 실행의 실제 로드 기록을 비교하고 관찰하지 못한 동적 대상은 미해결로 남긴다.[7][11] |
| 별칭(alias)·타입 전용 의존 | **확립·응용** — TypeScript paths는 컴파일러 조회 규칙이며 출력 경로를 바꾸지 않는다. 검사기가 읽는 tsconfig와 번들러의 해석 결과가 가리키는 정규 모듈 ID를 대조한다. 타입 전용 간선은 사라질 수 있으므로 소스 설계 그래프와 실행 그래프에 각각 포함할 종류를 선언한다.[1][7][12][13] |
| 생성 코드·검사용 코드 | **관행** — 생성 전 입력, 생성 후 모듈, 검사 스크립트를 같은 계층으로 취급하면 경고의 의미가 달라진다. 노드에 출처를 표시하고 제품 실행 그래프와 도구 그래프를 따로 산출한다. 생성기가 연결을 만드는 경우 생성 결과나 등록 목록에서 대상 하나를 끝까지 확인한다.[1][7][11] |
| 넓은 예외·해석 실패 | **관행** — 특정 배럴(barrel, 재내보내기 모듈) 전체를 예외로 두면 이후에 생긴 다른 순환도 숨길 수 있다. 예외마다 규칙·간선·소유자·이유·만료 조건을 남기고 예외 적용 전후의 경고를 비교한다. Import Linter에는 일치하지 않는 예외를 알리는 옵션이 있다.[1][9] |

## (e) VCCA 규칙과 실제 의존성을 비교하는 채택 전 실험

**관행 · 비교 대상** — 설계 기록에서 계층별 허용·금지·필수 관계와 결정 버전을 먼저 뽑고, 설계에 없는 관계에는 ‘미정’을 준다. TypeScript 표본 후보로 서비스 모듈의 API 타입 참조와 네트워크 설정 값 참조를, Python 표본 후보로 오프라인 검사 도구의 표준 라이브러리 import와 JSON 파일 접근을 삼는다. 후자는 파일 읽기이므로 Python 모듈 import 그래프의 간선으로 세지 않는다. HTTP·파일 등 별도 경계가 필요하면 다른 관계 종류로 표시한다.[1][2][7][11][13]

| 단계 | 입력·기대값·판정 |
|---|---|
| 기준판 구성 | **관행** — 규칙 버전·코드 판·도구 버전·분석 루트·제외 및 별칭 설정을 고정한다. TypeScript와 Python에서 각 간선을 (소스, 대상, 종류, 근거 위치)로 정규화한다. 결과를 허용·위반·설계 미정·대상 미해결로 구분하고 언어별 분모를 보관한다.[1][2][7][9] |
| 알려진 위반 주입 | **관행** — 제품판과 분리한 시험용 복제본에서 한 번에 하나씩 하위→상위 직접 참조, 중간 어댑터를 통한 금지 경로, 끝 모듈에서 시작 모듈로 돌아가는 간선을 추가한다. 직접·도달 규칙이 겹치는 사례는 예상 규칙 ID를 모두 적고, 순환은 예상 SCC 멤버 집합과 맞춘다.[1][2][3] |
| 허용·미해결 대조 | **관행** — 정방향 import, 동일 대상의 별칭, 타입 전용 연결, 유효한 한정 예외, 변수로만 결정되는 대상을 각각 넣는다. 미해결로 반환해야 할 사례에서 ‘통과’가 나왔으면 관찰 범위 결함으로 기록한다. 같은 후보를 Python에서도 직접·간접·동적 사례로 대조한다.[1][7][9][11][12] |
| 채택 판단 | **관행** — 주입 위치를 숨겨 점수를 계산하고 실제 변경 표본도 독립 검토한다. 언어·규칙별 TP/FP/FN, 미해결 수, 검사 시간(초/판), 검토 시간(분/경고)을 남긴다. 주입 표본의 재현율은 자연 발생 위반의 발생률과 분리한다. VCCA의 관측 정밀도·재현율이나 적정 CI 차단 문턱은 **찾지 못함**.[4][5][6] |

## 출처

[1] dependency-cruiser 프로젝트, *Rules reference*, 온라인 문서, 발행연도 확인 못 함. https://github.com/sverweij/dependency-cruiser/blob/main/doc/rules-reference.md  
[2] Import Linter 프로젝트, *Layers*, 온라인 문서, 발행연도 확인 못 함. https://import-linter.readthedocs.io/en/stable/contract_types/layers/  
[3] NetworkX 개발진, *strongly_connected_components*, 온라인 문서, 발행연도 확인 못 함. https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.components.strongly_connected_components.html  
[4] Philipp Gnoyke·Sandro Schulze·Jacob Krüger, *Evolution patterns of software-architecture smells: An empirical study of intra- and inter-version smells*, 2024, 저자 공개 출판본. https://jacobkrueger.github.io/assets/papers/Gnoyke2024ArchitectureSmellEvolution.pdf  
[5] Ahmed Baabad 외, *An Empirical Analysis of Approach-Based Metrics Model for Architectural Erosion Detection*, 2025. https://onlinelibrary.wiley.com/doi/10.1002/spe.3431  
[6] scikit-learn 개발진, *precision_recall_fscore_support*, 온라인 문서, 발행연도 확인 못 함. https://sklearn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html  
[7] dependency-cruiser 프로젝트, *Frequently asked questions*, 온라인 문서, 발행연도 확인 못 함. https://raw.githubusercontent.com/sverweij/dependency-cruiser/main/doc/faq.md  
[8] Robert C. Martin, *OO Design Quality Metrics*, 1994. https://linux.ime.usp.br/~joaomm/mac499/arquivos/referencias/oodmetrics.pdf  
[9] Import Linter 프로젝트, *Forbidden*, 온라인 문서, 발행연도 확인 못 함. https://import-linter.readthedocs.io/en/stable/contract_types/forbidden/  
[10] Darius Sas·Paris Avgeriou·Umut Uyumaz, *On the evolution and impact of architectural smells—an industrial case study*, 2022. https://link.springer.com/article/10.1007/s10664-022-10132-7  
[11] Python Software Foundation, *importlib — The implementation of import*, 온라인 문서, 발행연도 확인 못 함. https://docs.python.org/3/library/importlib.html  
[12] Microsoft, *TSConfig Option: paths*, 온라인 문서, 발행연도 확인 못 함. https://www.typescriptlang.org/tsconfig/paths.html  
[13] dependency-cruiser 프로젝트, *Options reference*, 온라인 문서, 발행연도 확인 못 함. https://raw.githubusercontent.com/sverweij/dependency-cruiser/main/doc/options-reference.md

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 설계 버전별로 직접 금지·도달 금지·필수 관계를 구분하고, 각 위반에 경로를 첨부한다. | [TypeScript 규칙 [1]](https://github.com/sverweij/dependency-cruiser/blob/main/doc/rules-reference.md) · [Python 계층 [2]](https://import-linter.readthedocs.io/en/stable/contract_types/layers/) |
| 순환 개수와 함께 SCC 크기·구성원 변화를 추적하고 불안정성은 같은 집계 단위에서 비교한다. | [SCC [3]](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.components.strongly_connected_components.html) · [종단 연구 [4]](https://jacobkrueger.github.io/assets/papers/Gnoyke2024ArchitectureSmellEvolution.pdf) · [원 지표 [8]](https://linux.ime.usp.br/~joaomm/mac499/arquivos/referencias/oodmetrics.pdf) |
| 실제 변경과 주입 표본에 각각 허용·위반 대조군을 두고 언어별 검출 성능과 미해결 의존성을 확인한 뒤 CI 차단 여부를 결정한다. | [평가식 [6]](https://sklearn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html) · [정적 분석 한계 [7]](https://raw.githubusercontent.com/sverweij/dependency-cruiser/main/doc/faq.md) · [예외 처리 [9]](https://import-linter.readthedocs.io/en/stable/contract_types/forbidden/) |
