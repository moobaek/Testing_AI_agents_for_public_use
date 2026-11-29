---
id: R027-astra
question_id: R027
domain: requirements-engineering
source: astra
title: 요구사항 결함 분류와 원인
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #27 — 요구사항 결함의 유형·원인·심각도를 구분하여 반복되는 오류를 같은 기준으로 계측한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R027 · 요구사항 결함 분류와 원인
- 조사: gpt-6.2-astra(high) · 2026-11-29 15:14:53 KST
- 질문 문서: queue/R027-scout-requirements-classic-27.md

## 요약

확립 — Bosch 자동차 프로젝트에서 보고한 요구 결함 588건 중 61%가 부정확 또는 불완전이었다. NaPiRE의 48%는 불완전·숨은 요구를 주요 문제로 꼽은 응답자 비율이다. 두 비율의 분모가 다르다.[1][2]
관행(제안) — 증거로 확인한 명세 결함, 발생 원인 가설, 하류 증상, 심각도를 각각 기록한다. 한 결함이 시험 여러 개를 실패시켜도 결함 수에는 한 번만 넣는다.[1][2][3]
논쟁 — 이 분포가 에이전트 작성 요구에도 그대로 나타난다는 직접 근거는 찾지 못함.[1][2][5]

## (a) 유형과 계량 단위

확립 — Porter 등의 검사 분류는 빠뜨린 정보(omission)와 적었으나 잘못된 정보(commission)를 구분한다. Bosch 연구는 결함이 드러난 품질 속성과 매개변수·문구·타이밍처럼 문제가 있는 대상을 교차 분류한다. 후자의 ‘대상’만으로 조직적 원인을 확정할 수 없다.[1][3]

| 유형 · 지역 판정 규칙(관행 제안) | 양성 판정에 필요한 증거 |
|---|---|
| 누락(omission) · 이미 요구된 조건·행위·인터페이스가 범위 내 명세 집합에 없다. | 합의된 사실 ID와 그 사실이 들어갈 위치를 남긴다. 새로 생긴 선호는 변경 요청으로 보낸다.[3][4] |
| 모호성(ambiguity) · 같은 문장과 조건에서 서로 다른 결과를 정당화하는 해석이 여럿이다. | 두 해석과 결과가 갈리는 입력을 적는다. 단순히 문장이 길다는 이유로 코딩하지 않는다.[3][5] |
| 불일치(inconsistency) · 동시에 적용되는 두 진술을 함께 만족시킬 수 없다. | 두 판본, 겹치는 조건, 충돌하는 결과를 하나의 결함에 묶는다.[1][3][4] |
| 사실 오류(incorrect fact) · 조건과 뜻은 명확하나 권위 있는 도메인 사실과 맞지 않는다. | 검증된 원본 값과 명세 값을 단위까지 대조한다.[1][3][4] |
| 실현 불가능(infeasibility) · 명시된 자원·기술·운영 제약 안에서 요구를 달성할 수 없다. | 예산, 장비 한계 등 위반되는 제약을 붙인다. 조사 전이면 미결로 둔다.[4] |
| 중복(redundancy) · 동일 적용 범위와 의무를 독립 규범 두 개가 반복한다. | 두 ID와 같은 의무를 적는다. 해설용 인용·역링크는 제외한다.[3][4] |
| 검증 불가능(lack of verifiability) · 합의된 조건에서 성공 여부를 판별할 방법이나 기준이 없다. | 시험·시연·검사·분석 중 가능한 방법과 판정 기준을 찾는다. 자동 시험 부재만으로는 양성이 아니다.[4] |

관행(지역 계수 규약) — 기준선 B의 검토 범위를 고정한다. N은 검사한 고유 요구 판본 수, D는 그 범위에서 확인·중복 제거한 결함 수다. 결함 밀도(defect density) = 100D/N [건/검사 요구 판본 100개]다. 관계 결함은 대표 판본에 한 번 귀속하고 완전히 빠진 요구는 상위 범위 노드에 귀속한다. 분모 정의와 누락 수를 나란히 공개한다.[1][3][4]

관행(지역 계수 규약) — 유출률(escape rate) = 100L/(E+L) [%]로 둔다. E는 관문 종료까지 처음 발견한 고유 결함, L은 그때 이미 존재했고 같은 집단의 추적 마감일까지 하류 단계에서 처음 발견한 고유 결함이다. 예컨대 E=8, L=2이면 관측 유출률은 20%다. 미발견 건수는 알 수 없고 분모 0은 미정이다.[1][3]

## (b) 설문·결함 자료·검사 실험이 각각 보여 주는 것

| 근거 | 표본과 결과 | 불확실성 |
|---|---|---|
| 확립 · NaPiRE 2014/15 조사 | 10개국 228개 조직 응답자가 21개 문제 중 상위 5개를 골랐다. 109명(48%)이 불완전·숨은 요구, 93명(41%)이 고객과의 의사소통 문제, 44명(19%)이 요구 불일치를 꼽았다.[2][7] | 복수 선택이고, 실패 원인이라는 응답도 응답자의 귀속이다. 136개 조직은 규모와 개발 방식으로 교차 분석한 일부다.[2] |
| 확립 · Bosch 사후 분석(2016) | 한 프로젝트의 4.5년간 보고 588건. 8개 품질 속성 및 9개 결함 대상 분류를 사용했고, 불완전과 불일치는 수정 비용이 큰 유형이었다.[1] | 신고·검토된 결함의 구성이다. 전체 명세 문장 수, 미발견 결함, 여러 조직의 모집단 분포를 대신할 수 없다.[1] |
| 확립 · Porter 등 검사 실험 | 대학원생 48명이 3명씩 16팀으로 2종 명세를 조사했다. 시나리오 검사가 해당 유형 발견에 유리했고 합의 회의에서 새로 찾는 건과 잃는 건이 있었다.[3] | 검출법이 바뀌면 관측 빈도도 달라진다. 학생 실험의 발견률은 산업 결함의 발생 확률과 다르다.[3] |
| 확립 · Montgomery 등(2022) | 연구진이 문헌 검색 결과를 선별해 실증 연구 105편의 속성·방법·대상 등을 코딩했다.[5] | 연구 단위와 기준 정답의 구성 방식이 달라 같은 이름의 품질 속성도 비교 전에 조작 정의를 맞춰야 한다.[5] |

논쟁 — 위 자료에서 이 프로젝트의 일곱 유형별 발생률에 적용할 모집단 신뢰구간은 찾지 못함. 표본 오차를 계산하더라도 단일 프로젝트 선택, 자기보고, 미발견의 불확실성은 따로 남는다.[1][2][5]

## (c) 독립 코딩과 일치도

관행 — 먼저 두 검토자가 같은 버전의 원 요구·결정·제약·명세를 받는다. 규칙표를 보며 독립적으로 증거 위치, 결함 유무, 주유형, 보조 유형, 심각도(severity)를 매긴다. 하나의 수정으로 같은 의무의 문제가 해소되면 대표 결함 하나와 여러 영향 링크로 묶는다.[1][3][5]
관행 — 심각도는 수정 난이도와 별도다. 필수 수용 조건 또는 필수 제약을 위반하면 ‘차단’, 사용자에게 잘못된 동작이 생기지만 한정된 대안이 있으면 ‘주요’, 의무·시험 결과에 영향이 없는 국소 중복이면 ‘경미’로 둔다. 영향 근거가 없으면 ‘미정’으로 남긴다. 이는 지역 운영 정의다.[1][4]
확립 — 동일 단위에 두 평가자가 단일 명목 라벨을 붙인 경우 Cohen의 카파(Cohen’s kappa) κ=(pₒ−pₑ)/(1−pₑ)다. pₒ는 대각선 일치 건수/전체 단위 수, pₑ=Σₖp₁ₖp₂ₖ이고 pⱼₖ는 평가자 j가 범주 k를 선택한 비율이다. pₑ=1에서는 이 식으로 값을 정의할 수 없다.[6]
관행 — 먼저 무결함을 포함한 사전 고정 판정 단위에서 검출 유무를 비교하고, 공통으로 검출한 단위에서는 주유형 일치도를 별도로 낸다. 각 단계의 분모, 혼동행렬과 원시 일치율을 함께 보인다. 희소 유형은 양쪽 모두 ‘없음’이 많으므로 양성 교차표를 함께 읽는다.[3][5][6]
관행 — 조정자가 상충 라벨을 판정하되 합의 전 라벨을 보관한다. 코드북 개정 시 영향을 받는 기존 라벨도 재검토하고 버전을 기록한다. 합의 후 일치율을 독립 일치율로 보고하지 않는다.[3][5][6]

## (d) 측정이 흔들리는 경우

| 위험 | 관행 · 기록 규칙 |
|---|---|
| 누락과 모호성의 경계 | 이미 합의한 시간 한도가 빠졌으면 누락, 표기된 시간의 시작점이 둘로 해석되면 모호성이다. 기준 자체를 정한 적이 없으면 미결 질문으로 남긴다.[3][4] |
| 하류 실패를 중복 집계 | 동일한 요구 오류에 달린 설계 오류와 실패 시험은 영향 간선으로 남긴다. 원인 가설에는 제보자·증거·확인 상태를 부여한다.[1][2] |
| 분모 변동과 신고 편향 | 승인본 분할·병합 전후의 판본 집단과 관측 기간을 명시한다. 봇이 신고한 건수와 사람이 확정한 건수를 각각 보관한다.[1][3][5] |
| 인과 과잉 해석 | 고객 접근이 어려웠다는 응답을 특정 결함의 발생 원인으로 단정하지 않는다. 당시 결정 기록, 다른 설명, 확인한 사람을 함께 적는다.[2] |

## (e) 에이전트 명세 표본과 라벨 예시

관행(설계 가정) — 모집단을 특정 릴리스의 검토 가능 요구 판본으로 고정한다. 신규/수정 및 기능/품질 요구별로 무작위 추출하고, 같은 요구의 파생 판본은 같은 묶음으로 유지한다. 별도로 누락·충돌 사례를 의도적으로 모아 규칙을 시험하되 이 표본은 발생률 계산에서 제외한다.[1][3][5]
관행 — 기록 형태는 `case_id, scope_version, fact_ids, evidence_span, primary_type, secondary_types, cause_hypothesis, cause_evidence, symptom_ids, severity, first_detection_stage, reviewer, codebook_version, adjudication`이다. 근거가 없으면 원인은 unknown, 결함이 없으면 primary_type은 none으로 기록한다.[1][2][5]

| 합성 검토 표본 | 독립 코딩을 위한 기준 답안 예시(관행) |
|---|---|
| 합의 F1은 “거부 시 원본 보존”, 명세에는 거부만 적혔다. | 누락. F1을 앵커로 지정하고 저장 전후 상태를 비교할 수 있는 시험을 연결한다.[3][4] |
| “저장 뒤 즉시 복원”에 저장 요청·완료 중 어느 시점인지 정하지 않았다. | 모호성. 두 시작점이 다른 관찰 결과를 낳는 사례를 첨부한다.[3][4] |
| 승인된 두 문서가 같은 조건에 각각 ‘덮어쓰기’와 ‘거부’를 정한다. | 불일치 한 건, 증거 두 개. 재작업 티켓은 증상으로 연결한다.[1][3] |
| 값과 단위·기준이 합의되어 분석으로 확인 가능하나 자동 시험이 없다. | 이 사실만으로 검증 불가능 판정을 내리지 않는다. 검증 방법과 실행 여부를 별도로 기록한다.[4] |

## 출처


[1] V. Langenfeld, A. Post, A. Podelski · Requirements Defects over a Project Lifetime · 2016 · https://www.researchgate.net/publication/299338065_Requirements_Defects_over_a_Project_Lifetime_An_Empirical_Analysis_of_Defect_Data_from_a_5-Year_Automotive_Project_at_Bosch

[2] D. Méndez Fernández 외 · Naming the Pain in Requirements Engineering: Contemporary Problems, Causes, and Effects in Practice · 2016 온라인, 저자 원고 · https://pureadmin.qub.ac.uk/ws/files/90711478/EMSE_D_15_00239_preprint.pdf

[3] A. Porter, L. Votta, V. Basili · Comparing Detection Methods for Software Requirements Inspections: A Replicated Experiment · 1995 · https://www.cs.umd.edu/~basili/publications/technical/T92.pdf

[4] NASA · SWE-051 Software Requirements Analysis, Handbook Ver D · 발행 연도 확인 못 함 · https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695426/SWE-051%2B-%2BSoftware%2BRequirements%2BAnalysis?desktop=true&macroName=set-data

[5] L. Montgomery 외 · Empirical research on requirements quality: a systematic mapping study · 2022 · https://link.springer.com/article/10.1007/s00766-021-00367-z

[6] scikit-learn 개발진 · cohen_kappa_score · 발행 연도 확인 못 함 · https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html

[7] NaPiRE 연구진 · Naming the Pain in Requirements Engineering · 발행 연도 확인 못 함 · https://napire.github.io/

## 우리 경우의 권고

| 권고(관행 제안) | 근거 출처 |
|---|---|
| 품질 유형·근거 위치·원인 가설·관측 영향을 서로 다른 필드로 두고 대표 결함 단위로 센다. | [1](https://www.researchgate.net/publication/299338065_Requirements_Defects_over_a_Project_Lifetime_An_Empirical_Analysis_of_Defect_Data_from_a_5-Year_Automotive_Project_at_Bosch) · [2](https://pureadmin.qub.ac.uk/ws/files/90711478/EMSE_D_15_00239_preprint.pdf) |
| 자동 검출기는 후보와 증거를 낸다. 독립 검토자가 출처, 실현 가능성, 판정 방법을 확인한다. | [3](https://www.cs.umd.edu/~basili/publications/technical/T92.pdf) · [4](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695426/SWE-051%2B-%2BSoftware%2BRequirements%2BAnalysis?desktop=true&macroName=set-data) |
| 버전별 무작위 표본에서 밀도와 유출률의 분자·분모를 공개하고 합의 전 카파·혼동행렬을 보관한다. | [1](https://www.researchgate.net/publication/299338065_Requirements_Defects_over_a_Project_Lifetime_An_Empirical_Analysis_of_Defect_Data_from_a_5-Year_Automotive_Project_at_Bosch) · [5](https://link.springer.com/article/10.1007/s00766-021-00367-z) · [6](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html) |
