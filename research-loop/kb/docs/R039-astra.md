---
id: R039-astra
question_id: R039
domain: requirements-engineering
source: astra
title: 환각 요구사항과 근거 검증
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #9 — 근거가 없는 요구사항은 확정 집합에 들어가지 못하고 별도 제안으로 남도록 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R039 · 환각 요구사항과 근거 검증

- 조사: gpt-6.2-astra(high) · 2026-11-29 14:49:30 KST
- 질문 문서: queue/R039-scout-requirements-agents-09.md

## 요약

[확립·사례] 축구 앱 요구사항 35건을 정답으로 삼은 실험에서 GPT의 첫 프롬프트 조건은 26건을 추출했다. 올바르게 식별한 것은 15건, 잘못 추가한 것은 11건, 빠뜨린 것은 20건이었다.[1]
[관행·권고] 생성된 의무를 행위·조건·수치별로 나눠 승인된 원문 또는 명시한 전제로 검증한다. 새 아이디어에는 제안 경로를 주고, 근거 없는 확정문은 격리한다.[2][3][4][5]

## (a) 의무의 지위와 측정 단위

[관행·팀 정의] 원자 주장(atomic claim)은 나머지가 참이어도 독립적으로 틀릴 수 있는 최소 의무다. ‘재시작하고 10초 내에 알린다’에서는 재시작, 알림, 알림 기한을 구분하되 각각의 주체와 적용 조건을 보존한다. 사실을 원자로 분해하는 [3]의 방식을 규범 문장에 적용한 정의다.[2][3]

| 분류 | 입증 기준과 처리 |
|---|---|
| 명시(explicit) | 권한 있는 원문 구간이 같은 주체·의무 강도·조건·행위를 직접 지지한다. 승인 버전과 위치를 저장한다.[2][4] |
| 도출(derived) | 승인된 전제 집합과 적용 규칙에서 해당 의무가 따라 나온다. 필요한 설계 선택이 있으면 그 선택의 승인도 전제로 기록한다.[2][4] |
| 제안(proposed) | 원문을 넘어서는 선택임을 생성자가 표시했다. 목적·비용·대안과 결정권자를 부여하고, 승인 전에는 합격 조건에 넣지 않는다.[2][5] |
| 근거 없음(unsupported) | 확정 의무라고 제시했으나 인용 부재, 구간 불일치, 약한 전제 등으로 지지되지 않는다. 원문이 반대하는 경우에는 별도 상태 ‘모순’으로 기록한다.[1][3] |

[관행·정의] 함의(entailment)는 승인 전제 P를 모두 만족하면서 결론 q는 위반하는 허용 사례가 없다는 뜻(P ⊨ q)으로 쓴다. 출처가 같은 주제를 언급한다는 것은 약한 연결이다. 명령문에서는 ‘할 수 있다’, ‘해야 한다’, ‘항상 해야 한다’의 차이까지 검사한다.[2][3]
[관행·계측안] 한 평가 묶음의 확정 주장 N개를 지지 S, 모순 C, 자료는 있으나 미지지 U, 자료 접근 불가 M으로 상호 배타적으로 센다(N=S+C+U+M). 검토 가능 주장 미지지율=(U+C)/(S+U+C), 전체 중 입증 실패율=(U+C+M)/N이다. 원자료 미접근률 M/N과 원출처 의무 누락률=미반영 원출처 의무 수/전체 원출처 의무 수도 병기한다. 제안은 별도 집계하고 분모가 0이면 미정이다.[1][3][5]

## (b) 오류 건수와 주석 방법

| 자료 | 무엇을 어떻게 판정했나 | 적용 한계 |
|---|---|---|
| [확립] Stein 등, 2026, 표 3 | 저자들은 기준 요구사항 35건과 출력을 대조해 식별과 정확한 문장화를 나눴다. 첫 GPT 조건에서 식별 TP/FP/FN=15/11/20건, 정확한 문장화는 7/19/28건이다. 세 번째 프롬프트 조건의 식별 결과는 18/3/17건이다.[1] | 첫 조건의 19건 전부를 새로 꾸민 의무로 세면 문장화 오류까지 환각에 섞인다. 단일 사례의 수치를 우리 팀 빈도로 옮길 근거는 찾지 못함.[1] |
| [확립] Min 등, 2023 | FActScore는 생성문을 원자 사실로 나눠 신뢰할 자료가 각 사실을 지지하는지 평가한다. 인물 전기에 대한 사람 평가에서 ChatGPT의 사실 정밀도는 58%였다. 이후 13개 모델의 생성문 6,500개를 자동 평가했다.[3] | 전기의 사실성은 ‘누가 제품 의무를 승인했는가’를 답하지 않는다. 6,500개는 자동 평가 생성문 수이며 요구사항 환각 오류 건수가 아니다.[3] |
| [확립] Curto 등, 2026 | 학생 그룹 등은 독립적으로 요구사항을 도출한 후 모델 목록과 대조했다. 사람이 먼저 적지 않은 모델 제안 중 평균 67.55건을 타당하고 품질이 좋다고 분류했다.[5] | 사람이 먼저 열거하지 않았다는 이유로 거짓 판정을 내리면 유용한 제안도 잃는다. 반대로 평가자가 타당하다고 느낀 시점과 사업상 채택 시점도 구별해야 한다.[5] |

## (c) 검증 순서와 새 의무 승인

1. [관행] 원문 버전과 안정된 구간 식별자를 고정한다. 검토기는 그 버전에서 구간을 다시 읽고 부정어·단위·예외를 포함한 앞뒤 문맥까지 표시한다. 출처의 존재와 의미 지지를 두 단계로 판정한다.[2][3][4]
2. [관행] 도출 의무는 전제를 하나씩 나열하고 결론을 위반해도 전제를 만족하는 반례를 찾는다. 반례가 남으면 설계 선택 후보로 바꾸고 누가 채택해야 하는지 연결한다.[2][5]
3. [관행] 같은 설비·모드·기간에 적용되는 승인 결정을 조회한다. 의무 강도나 수치가 충돌하면 두 버전을 결정자에게 제시한다. 새 승인이 생기면 신규 결정에서 유래한 버전을 만들고 과거 원문에 소급해 귀속하지 않는다.[2][4]

## (d) 출처가 있어도 실패하는 경우

| 반례(팀 설계용) | 실패 판정과 해소 조건 |
|---|---|
| 설계서가 생성 요약을 인용하고 요약은 그 설계서를 인용한다. | 인용 사슬의 두 문서가 한 활동에서 유래했다. 독립된 원문·결정에 닿는 경로가 없으면 순환으로 기록하고 보류한다.[4] |
| ‘이벤트를 기록할 수 있다’에서 ‘모든 이벤트를 영구 저장해야 한다’를 도출한다. | 가능→의무, 일부→전체, 보존기간 무제한을 각각 검사한다. 같은 명사를 인용해도 세 가지 강화의 전제가 없다.[2][3] |
| 담당자 발화 중 운전 모드가 누락됐다. | ‘해당 모드 미확인’과 ‘해당 모드에서는 금지’를 구별한다. 승인 자료를 찾을 때까지 결정을 열어 둔다.[2][5] |
| ‘바로 알린다’에 임의의 2초 합격선을 추가한다. | 알림 의무와 수치 임계값을 분리한다. 승인된 상한·단위·기산점·종료 사건을 채울 때까지 해당 시험으로 구현을 탈락시키지 않는다.[2][3] |

## (e) 그래프 증거 계약과 격리 해제

[확립] W3C PROV-DM은 개체(entity), 활동(activity), 행위자(agent), 파생 및 책임을 표현한다. NASA SWE-051은 상위 요구·분석·하드웨어 설계에서 내려오거나 도출된 소프트웨어 요구사항을 분석하도록 한다. 아래 계약은 두 자료를 팀 절차로 구체화한 것이다.[2][4]

| 객체 | 필수 증거와 상태 전이(팀 설계안) |
|---|---|
| 요구 버전·원자 주장 | 요구 ID, 버전, 각 주장 ID, 행위자·동사·양태·조건·예외, 값·단위, 원문 구간을 보관한다. 복수 주장 중 일부만 입증되면 미입증 부분을 따로 남긴다.[2][3][4] |
| 검증 활동 | 출처 ID·버전·구간, 전제 IDs, 도출 규칙, 반례/충돌, 검토자와 판정 시각을 남긴다. 같은 글의 복제본은 같은 최초 출처로 묶는다.[2][4] |
| 격리 그래프 | 초안→검증→근거 확인 또는 격리/제안으로 전이한다. 근거 부족·모순·순환은 사유별로 보존한다. 확정 요구를 읽는 질의는 승인 그래프와 유효 버전만 따라간다.[2][4][5] |
| 해제와 재검토 | 독립 검토자가 새 증거를 확인하거나 결정권자가 새 의무를 승인해야 승격한다. 전제 철회 시 파생 간선을 역추적해 영향받는 의무와 시험을 재검토한다.[2][4] |

## 출처

[1] A. Stein 등 · Integrating the capabilities offered by large language models into the requirements engineering process · 2026, 저자 공개 본문 · <https://www.researchgate.net/publication/403108626_Integrating_the_capabilities_offered_by_large_language_models_into_the_requirements_engineering_process>

[2] NASA · SWE-051 – Software Requirements Analysis · Handbook Ver D, 웹판 발행연도 확인 못 함 · <https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695426/SWE-051%2B-%2BSoftware%2BRequirements%2BAnalysis?desktop=true&macroName=content-reporter>

[3] S. Min 등 · FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation · 2023 · <https://aclanthology.org/2023.emnlp-main.741/>

[4] W3C Provenance Working Group · PROV-DM: The PROV Data Model · 2013 · <https://www.w3.org/TR/prov-dm/>

[5] H. Curto, L. Semini, H. T. Marques-Neto · Evaluating multi-LLM pipelines for early-stage software requirements elicitation · 2026 · <https://link.springer.com/article/10.1007/s10664-026-10981-6>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 원자 의무별 근거 실패와 원문 의무 누락을 따로 센다. | [[1]](https://www.researchgate.net/publication/403108626_Integrating_the_capabilities_offered_by_large_language_models_into_the_requirements_engineering_process) · [[3]](https://aclanthology.org/2023.emnlp-main.741/) |
| 도출 전제와 최초 출처까지의 경로를 저장한다. | [[2]](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695426/SWE-051%2B-%2BSoftware%2BRequirements%2BAnalysis?desktop=true&macroName=content-reporter) · [[4]](https://www.w3.org/TR/prov-dm/) |
| 근거 없는 확정문은 격리하고 유용한 새 의무는 독립 승인으로 받는다. | [[2]](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695426/SWE-051%2B-%2BSoftware%2BRequirements%2BAnalysis?desktop=true&macroName=content-reporter) · [[4]](https://www.w3.org/TR/prov-dm/) · [[5]](https://link.springer.com/article/10.1007/s10664-026-10981-6) |
