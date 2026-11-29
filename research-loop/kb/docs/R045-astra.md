---
id: R045-astra
question_id: R045
domain: requirements-engineering
source: astra
title: FRET 기반 시간 요구사항 명세
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #15 — 시간 제한·선행 조건·지속 조건을 사람이 읽을 수 있으면서 기계가 검사할 수 있는 형태로 표현한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R045 · FRET 기반 시간 요구사항 명세

- 조사: gpt-6.2-astra(high) · 2026-11-29 15:05:19 KST
- 질문 문서: queue/R045-scout-requirements-agents-15.md

## 요약

[확립·도구] FRET은 통제 자연어(controlled natural language)인 FRETish의 구문을 분석하고, 사람이 시간 그림과 실행 궤적으로 의미를 확인하게 한다. [1][2]
[관행·제안] 우리 시스템에는 모든 관측 시점에 유지할 불변조건과 사건 직후의 응답 의무부터 적용한다. 동일 요청의 사건을 한 궤적으로 묶는 방법과 시계 단위도 요구 판본에 넣는다. [2][3][4][5]
[확립·제약] 공식 문법 도움말에서 시간 단위 표기는 허용하지만 FRET 자체는 단위를 변환하지 않는다. 내보낸 모니터와 입력 기록의 시계를 맞춰야 한다. [4]

## (a) 문장의 슬롯과 시간 의미

[확립] 고전 FRETish의 문장 틀은 `[scope] [condition] component shall [timing] response`이다. 필수 항목은 주체(component), 의무를 나타내는 shall, 불리언 응답(response)이다. 범위(scope)는 모드 전·중·후의 구간, 조건(condition)은 의무를 발동시키는 사건 또는 지속 조건, 시점(timing)은 응답이 참이어야 할 위치를 정한다. [3][5]

| 표현 | 표본열에서 확인할 질문 |
|---|---|
| upon / whenever | [확립] upon은 거짓에서 참으로 바뀐 시점 또는 범위 시작부터 참인 시점에 발동한다. whenever는 조건이 참인 각 시점을 본다. 참이 세 틱 지속될 때 의무가 몇 번 발생하는지 다르다. [5] |
| immediately / at the next timepoint | [확립] 발동 시점과 같은 표본 또는 다음 표본에서 응답을 관측한다. 다음 표본이 없는 진행 중 기록에서는 우리 모니터가 미결 상태를 보존하도록 한다. [4] |
| always / eventually | [확립] 해당 구간에서 모든 시점에 응답하거나 적어도 한 번 응답하는 의무다. 끝이 정해지지 않은 eventually에 임의 시간 초과를 붙이면 새 요구가 된다. [2][3][4] |
| within / for / before / until | [확립] 시간 한계 안 발생, 정해진 기간 유지, 종료 조건에 엄격히 앞선 한 번의 발생, 종료 조건 직전까지 유지가 서로 다른 표현이다. 범위가 중간에 끝나는 궤적도 도구 설명으로 검토한다. [3][4] |

[확립] FRET은 이산 시점의 궤적(trace)에 대한 미래·과거 시간 논리와 분석용 표현을 생성한다. 같은 정수 지속시간을 가진 `3 seconds`와 `3 ticks`는 도구 내부에서 같은 시점 수로 다뤄진다. [1][4][6]
[관행·제안] 고정 표본 주기 Δ초가 보장되고 물리 기한 D초가 Δ의 정수배일 때만 N=D/Δ틱으로 옮긴다. 예를 들어 가정값 Δ=0.1초, D=0.3초이면 N=3이다. 반올림·누락 허용 기준이 필요한 경우는 결정 노드로 보낸다. [2][4]

## (b) 사례의 수치와 검증 범위

| 연구 | 확인한 결과 |
|---|---|
| 항공 엔진 제어기, Farrell 등, 2021 공개본 | [확립·사례] 산업 파트너와 시험 예시·대화를 통해 모호한 표현을 구체화해 하위 요구 28개를 작성했다. FRET의 부모·자식 연결이 정의를 상속하거나 논리적 정제를 보증하지 않는다는 점도 기록했다. [7] |
| Lift-Plus-Cruise, NASA, 2023 | [확립·사례] 실현 가능성 검사로 일부 신호의 입출력 역할을 다시 정하고 모니터를 시뮬레이션에 연결했다. 위반 뒤 입력이 정상으로 복귀해도 과거 위반을 기억하는 모니터와 운영자가 원하는 현재 상태 표시 사이의 차이를 발견했다. [6] |
| 확률적 FRET, Mavridou 등, 2026 | [확립·도구 평가] 문헌·공개 저장소·산업 사례의 확률적 요구 300개 초과를 활용해 표현 가능성을 평가하고 구조화된 구문의 번역을 형식적으로 검토했다. 자연어 요구 한 건의 작성시간을 측정한 실험과는 평가 대상이 다르다. [8] |

[논쟁·한계] 위 사례에서 일반 에이전트의 요구당 작성 인시(person-hours) 또는 수작업 대비 시간 절약률로 전용할 대조 측정값은 찾지 못함. 우리 평가에서는 초안 작성, 의미 수정, 독립 검토 시간을 따로 잴 필요가 있다. [2][6][7][8]

## (c) 작성부터 모니터 생성까지

1. [관행] 승인 절을 모드, 발동 조건, 소유 컴포넌트, 시간, 관측 가능한 응답으로 채운다. 변수 사전에 불리언·정수·실수 타입과 입력·출력 소유자를 기록하고, FRET 파서와 생성된 영어 풀이를 확인한다. [2][3]
2. [관행] 시뮬레이터에 조건 미발생, 처음부터 참, 한 번 상승, 여러 틱 지속, 마지막 틱 발동을 넣는다. 그림에서 검토자가 예상한 의무의 시작·끝과 도구 표시가 다른 곳을 문장 수정 대상으로 삼는다. [1][2][5]
3. [확립] 실현 가능성(realizability)은 허용 환경 입력이 무엇이든 의무를 지킬 출력 전략이 존재하는지 묻는다. 단독 요구와 관련 요구 집합을 검사하고 실패 시 충돌 부분집합과 막히는 궤적을 검토한다. [2][6]
4. [확립·사례] NASA 사례의 경로는 FRET 명세와 변수 타입 → OGMA 변환 → Copilot 모니터 → C에서 위반 처리기 호출이었다. 우리 쪽에서는 사건 어댑터가 공급한 궤적과 위반 증인을 동일 판본에 연결하도록 제안한다. [1][6]

## (d) 통과를 오해하기 쉬운 경우

[관행] 공허한 만족(vacuity)은 발동할 수 없는 조건 덕분에 조건부 요구가 참이 되는 경우다. 각 의무에 발동 가능한 궤적을 추가하고, 환경 가정끼리 모순되어 유효 입력이 사라지지 않았는지 확인한다. 외부 검토자의 행동을 시스템 출력으로 잘못 선언하면 달성 가능성의 의미도 바뀐다. [2][5][6]

[관행·제안] 같은 틱에 동일 출력의 참과 거짓을 모두 요구하는 조합, 순서가 뒤바뀐 이벤트, 표본 사이에서 사라지는 펄스를 각각 따로 다룬다. 첫째는 의무 충돌, 둘째와 셋째는 사건·샘플링 모델을 검토할 문제다. [2][4][6]

[관행·제안] “모든 미래 요청 ID 각각에 대해”, “충분히 빨리”, 불규칙한 벽시계 지연은 아래 소형 프로필에서 보류한다. ID별 궤적 분리, 기한과 시계 정의, 가정 승인 후에만 변환한다. 확률 표현은 별도 확장에 주어진 의미와 모델이 있을 때 사용한다. [2][3][4][8]

## (e) 작은 프로필과 실행 예

[관행·제안] 범위를 한 작업 판본으로, 신호를 같은 틱에서 원자적으로 읽은 불리언으로 제한한다. 첫째 문장 `The ledger shall always satisfy if adopted then reviewed`는 모든 틱 i에서 adopted[i] ⇒ reviewed[i]를 뜻한다. 둘째 `Upon submitted the ledger shall at the next timepoint satisfy queued`는 submitted 상승 시점 i마다 queued[i+1]을 확인한다. 두 문장과 수치는 우리 설명용 가정이다. [3][4][5]

[관행·제안] 다음 Python은 두 예의 유한 관측 접두사 판독기다. 행은 순서대로 (제출, 대기열 등록, 채택, 독립 검토)이며 끝나지 않은 다음 틱 의무는 pending, 발동하지 않은 둘째 의무는 untriggered로 표시한다. FRET 내보내기 산출물과 구별해 경계 예시를 검토할 때 쓴다. [2][4][5][6]

~~~python
def inspect(rows):
    invariant = all(not adopted or reviewed for _, _, adopted, reviewed in rows)
    starts = [i for i, row in enumerate(rows)
              if row[0] and (i == 0 or not rows[i-1][0])]
    if any(not rows[i+1][1] for i in starts if i+1 < len(rows)):
        response = "violated"
    elif starts and starts[-1] == len(rows)-1:
        response = "pending"
    else:
        response = "observed" if starts else "untriggered"
    return invariant, response

submit = (True, False, False, False)
queued = (False, True, False, False)
idle = (False, False, False, False)
assert inspect([submit, queued]) == (True, "observed")
assert inspect([submit, idle]) == (True, "violated")
assert inspect([submit]) == (True, "pending")
assert inspect([(False, False, True, False)]) == (False, "untriggered")
~~~

[관행·제안] `observed`만으로 미래 행동을 승인하지 않는다. 사건 원본, 시계 정의, 요구 판본, 생성 모니터 판본, 위반 순간과 최초 발동 순간을 실행 기록에 남긴다. [2][4][6]

## 출처

[1] T. Pressburger·A. Mavridou · FRET Tutorial · NASA, 2022 · <https://ntrs.nasa.gov/citations/20220009659>

[2] A. Mavridou 외 · Requirements Elicitation, Formalization, and Analysis with FRET: A Tutorial · 2026 · <https://ntrs.nasa.gov/api/citations/20260003596/downloads/FRET_Tutorial_CR.pdf>

[3] NASA FRET · Writing Requirements in FRET · 연도 확인 못 함 · <https://raw.githubusercontent.com/NASA-SW-VnV/fret/master/fret-electron/docs/_media/user-interface/writingReqs.md>

[4] NASA FRET · Timing · 연도 확인 못 함 · <https://raw.githubusercontent.com/NASA-SW-VnV/fret/master/fret-electron/docs/_media/user-interface/examples/timing.md>

[5] NASA FRET · Condition · 연도 확인 못 함 · <https://raw.githubusercontent.com/NASA-SW-VnV/fret/master/fret-electron/docs/_media/user-interface/examples/condition.md>

[6] T. Pressburger 외 · Using FRET to Create, Analyze and Monitor Requirements for a Lift Plus Cruise Case Study · NASA, 2023 · <https://ntrs.nasa.gov/api/citations/20220017032/downloads/TechnicalReport_Lift_Plus_Cruise_FRET_case_study%20%284%29.pdf>

[7] M. Farrell 외 · FRETting about Requirements: Formalised Requirements for an Aircraft Engine Controller · 2021 공개본 · <https://arxiv.org/abs/2112.04251>

[8] A. Mavridou 외 · Automated Formalization of Probabilistic Requirements from Structured Natural Language · 2026, 저자 소속기관 서지와 초록 · <https://research.manchester.ac.uk/en/publications/automated-formalization-of-probabilistic-requirements-from-struct/>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 작성자는 슬롯을 채우고 검토자는 상승·유지·종료 궤적을 비교한다. | [1](https://ntrs.nasa.gov/citations/20220009659), [2](https://ntrs.nasa.gov/api/citations/20260003596/downloads/FRET_Tutorial_CR.pdf), [3](https://raw.githubusercontent.com/NASA-SW-VnV/fret/master/fret-electron/docs/_media/user-interface/writingReqs.md), [5](https://raw.githubusercontent.com/NASA-SW-VnV/fret/master/fret-electron/docs/_media/user-interface/examples/condition.md) |
| 시계와 변수 소유권을 고정한 후 의무 집합의 실현 가능성을 검사한다. | [2](https://ntrs.nasa.gov/api/citations/20260003596/downloads/FRET_Tutorial_CR.pdf), [4](https://raw.githubusercontent.com/NASA-SW-VnV/fret/master/fret-electron/docs/_media/user-interface/examples/timing.md), [6](https://ntrs.nasa.gov/api/citations/20220017032/downloads/TechnicalReport_Lift_Plus_Cruise_FRET_case_study%20%284%29.pdf) |
| 발동 없음·미결·관측 위반을 분리해 실행 기록에 보존한다. | [2](https://ntrs.nasa.gov/api/citations/20260003596/downloads/FRET_Tutorial_CR.pdf), [5](https://raw.githubusercontent.com/NASA-SW-VnV/fret/master/fret-electron/docs/_media/user-interface/examples/condition.md), [6](https://ntrs.nasa.gov/api/citations/20220017032/downloads/TechnicalReport_Lift_Plus_Cruise_FRET_case_study%20%284%29.pdf) |
