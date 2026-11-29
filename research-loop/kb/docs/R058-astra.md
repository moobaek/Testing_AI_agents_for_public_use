---
id: R058-astra
question_id: R058
domain: requirements-engineering
source: astra
title: 규제 산업의 추적 규율 경량 적용
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-agents.json #28 — 규제 산업의 검증 가능한 요구사항 관리 원칙만 선별해 작은 팀에 과도한 절차를 도입하지 않도록 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R058 · 규제 산업의 추적 규율 경량 적용

- 조사: gpt-6.2-astra(high) · 2026-11-29 15:18 KST
- 질문 문서: queue/R058-scout-requirements-agents-28.md

## 요약

우리 팀이 빌릴 만한 규율은 파생 요구의 이유를 남기고, 요구와 실행 증거를 양방향으로 탐색하며, 위험이 큰 변경은 독립 판단자가 검토하는 것이다.[1][2][4][5]
항공의 소프트웨어 보증, 자동차의 기능 안전, 의료기기의 생명주기·제출 문서는 적용 대상과 등급의 뜻이 다르다. 자체 등급에는 변경 영향과 복구 가능성을 적는다.[1][3][4][5]
아래 실무 프로필은 비규제 소프트웨어 팀을 가정한다. 제시한 증거로 어느 산업의 인증이나 표준 적합성도 판정하지 않는다.[1][3][4][5]

### (a) 개념과 원문 확인 수준

| 개념 | 확인한 근거와 적용 범위 |
|---|---|
| 파생 요구(derived requirement) | 설계에서 생긴 제약이 상위 요구에 직접 대응하지 않거나 상위 명세 밖의 동작을 더하는 경우다. NASA 연구자의 DO-178C 해설은 이 요구를 시스템 안전 검토로 되돌리는 이유를 설명한다. 이는 공개된 연구자 해설이다.[2] |
| 양방향 추적성(bidirectional traceability) | 여기서는 요구에서 할당 설계·검증 결과를 찾고, 반대로 특정 변경·시험에서 그 존재 이유인 요구 또는 승인된 파생 근거를 찾을 수 있다는 뜻으로 쓴다. FDA 원문은 위험통제·소프트웨어 요구·검증 정보 간 추적을 보여줄 수 있는 방식을 제시한다.[2][5] |
| 검증 목표(verification objective) | 특정 산출물이 만족해야 할 성질과 판정 가능한 증거를 짝짓는다. 예를 들어 “각 위험통제 요구에 검증 결과가 있다”와 그 대응표다. FAA가 인정하는 항공 보증 수단과 FDA가 권고하는 문서의 목적을 구분한다.[1][2][5] |
| 독립성(independence) | 로컬 최소 의미는 작성자가 동일 리비전의 검증·채택을 스스로 종결할 수 없고 검토자가 실패를 보고할 권한을 갖는 것이다. 자동차의 상이한 무결성 수준 요소 간 간섭 배제(freedom from interference)는 소프트웨어 구성의 속성이므로 사람의 역할 분리와 따로 기록한다.[2][3] |
| 안전 분류(safety classification) | 항공 연구 사례의 Level A, 자동차 안전 무결성 수준(Automotive Safety Integrity Level, ASIL), 의료 소프트웨어 안전 등급은 각 분야 위험 평가에 결부된다. FDA의 기본·강화 문서 수준은 시판 전 제출 자료의 깊이를 정한다.[3][4][5][6][7] |

### (b) 기관 지침과 산업에서 측정한 노력

**확립·기관의 공개 원문.** 미국 연방항공청(FAA)의 AC 20-115D(2017)는 감항 규정 충족을 보여줄 수 있는 한 수단으로 DO-178 계열을 인정하며, 회람 자체의 비의무적 지위를 명시한다. 국제전기기술위원회(IEC)의 62304 소개는 의료기기 소프트웨어 개발·유지보수 생명주기를 대상으로 하고 완성 의료기기의 최종 출시·타당성 확인을 범위 밖으로 둔다.[1][4]

**확립·한 프로젝트의 측정.** 2019년 항공 Level A 산업 사례의 표 8에서 개발 규모는 17만 코드 줄, 실적은 1,780인월, 경과기간은 54개월이다. 검증 단계 최고 투입은 55명이었다. 이는 프로젝트 전체의 실적이며 요구 추적 도구 하나의 비용이나 감사를 위해 추가한 시간으로 읽을 수 없다.[6]

**관행·분야별 사례.** 독일 전기·전자산업협회 ZVEI는 서로 다른 ASIL 요소가 공존하는 설계와 높은 수준을 전체에 적용하는 설계의 격리 비용·개발 부담을 비교한다. 영국 왕립소아청소년과학회(RCPCH)는 성장도표 소프트웨어를 Class B로 판단한 이유, 고려한 독립 보호수단, 재검토 조건을 공개한다. 두 자료에서 추적·감사만의 비교 가능한 인시 실측치는 찾지 못함.[3][7]

### (c) 세 분야의 사고방식을 실제 기록으로 옮기기

| 분야와 근거 수준 | 할당 → 이상 처리 → 남길 증거(팀 적용안) |
|---|---|
| 항공 · FAA 회람과 NASA 해설 | 상위 요구를 설계 단위에 할당한다. 예를 들어 재처리 시 중복 채택을 막는 새 제약이 설계에서 나왔으면 파생 표시·발견 경위·영향 요구를 기록하고 판단권자에게 돌려보낸다. 미해결 제약을 빈 부모 링크로 숨기지 말고 검토 결과와 검증 목표를 새 버전에 묶는다.[1][2] |
| 자동차 · 산업협회의 적용 경험 | 위험이 다른 구성요소가 공유 저장소를 쓴다면 상위 목표에서 격리 책임을 맡은 인터페이스로 할당한다. 경계가 바뀌면 간섭 가정과 예외를 다시 검토하고, 설계 분할·보호 조치·간섭 시험 결과를 연결한다. 이는 협회 예시에서 빌린 설계 절차다.[3] |
| 의료기기 · FDA 공개 권고와 운영기관 사례 | 위험통제 → 요구 → 설계 → 검증 결과에 식별자를 부여한다. 남은 이상(anomaly)에는 식별·증상·영향·평가 결과·고치지 않은 위험 근거를 남긴다. 기존 증거가 어느 릴리스에 적용되는지 명시한다.[4][5][7] |

**관행을 응용한 레코드.** 추적 간선은 원천 ID·리비전, 관계 유형, 대상 ID·리비전, 근거, 작성자를 가진다. 예를 들어 “중복 방지”의 부모가 명시되지 않았다면 파생 근거와 승인 상태가 달린 별도 항목을 생성한다. 이상을 수용하면 해당 요구·실행·판단자·재개 조건에 연결해 나중에 변경 영향과 미해결 상태를 역조회한다.[2][3][5]

### (d) 문서 접근과 부적절한 이식의 경계

| 확인 수준 | 이번 조사에서 쓸 수 있는 범위 |
|---|---|
| DO-178C | 공개 FAA 회람과 NASA 연구 해설은 확인했다. DO-178C 유료 원문에서 목표별 독립성 요구를 전 등급에 걸쳐 대조할 수 있는 규범 표는 찾지 못함. 공개 사례의 수치를 의무 목표 수로 일반화하지 않는다.[1][2][6] |
| ISO 26262 | ANSI가 제공하는 ISO 원문 미리보기의 목차에서 제6장 소프트웨어 안전 요구 명세, 제7장 아키텍처 설계, 제9장 단위 검증, 제10장 통합·검증, 제11장 내장 소프트웨어 시험을 확인했다. ASIL별 기법의 의무 여부를 판정할 전체 규범 표는 찾지 못함. ZVEI 자료는 업계의 적용 해설이다.[3][8] |
| IEC 62304 | 공개 제품 소개와 2015년 개정판을 적용한 운영기관의 판단은 확인했다. 구매 대상 본문의 등급별 작업·면제 전체 조항은 찾지 못함. 운영기관의 Class B 근거는 그 기관 시스템에 한정한다.[4][7] |

**논쟁·효과 범위.** 중복 문서나 서명 수를 늘리는 것만으로 위험이 얼마나 줄어드는지는 이 사례에서 분리 측정되지 않았다. 양식을 복제하기 전에 각 필드가 어떤 결정이나 역추적에 쓰일지 지정하고 그 비용을 측정한다.[2][3][6]

### (e) 소규모 팀의 등급별 최소 증거 프로필

| 자체 등급 | 전이 조건과 검토 책임 |
|---|---|
| 낮음 · 가역적인 표기·서식 | 원 요청 → 변경 ID → 확인 결과를 연결한다. 동일 의미임을 보여 주는 전후 비교를 묶어 검토하고 작성자와 채택자를 분리한다.[1][5] |
| 중간 · 사용자 동작 또는 인터페이스 변경 | 승인 요구 → 결정 → 할당 설계 → 구현 리비전 → 수용 사례 → 해당 빌드의 실행 결과를 연결한다. 정상·예외 분기의 기대값, 남은 이상, 독립 검토자를 기록한다.[2][3][5] |
| 높음·미상 · 권한·판정 무결성 또는 복구 곤란 | 위 증거에 파생 요구 역검토, 영향 범위, 실패 시 복구 및 반례 시험을 더한다. 권한 있는 사람이 잔여 위험·기한·재개 조건을 기록한 뒤 결정한다. 등급 미상은 영향이 정해질 때까지 보류한다.[2][3][5][7] |

자체 운영 지표로 요구당 추적 작성·검토 시간(분), 독립 검토에서 되돌린 건수, 버전 불일치 증거 수, 미해결 이상 대기시간을 남긴다. 분모는 같은 기간·같은 자체 등급의 변경 건이고 완료와 미결을 구분한다. 산업 사례의 인월을 팀 목표로 환산하지 않는다.[3][5][6]

## 출처

[1] FAA · AC 20-115D: Airborne Software Development Assurance Using EUROCAE ED-12( ) and RTCA DO-178( ) · 2017 · <https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1032046>

[2] Patrick J. Graydon·C. Michael Holloway, NASA · Planning the Unplanned Experiment: Assessing the Efficacy of Standards for Safety Critical Software · 2015 · <https://ntrs.nasa.gov/api/citations/20150018918/downloads/20150018918.pdf>

[3] ZVEI · Best Practice Guideline: Software for Safety-Related Automotive Systems · 2024 문서 일자 · <https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2025/Januar/Best_Practice_Guideline_Software_for_Safety-Related_Automotive_Systems/Best-Practice-Guideline-Software-for-Safety-Related-Automotive-Systems_final.pdf>

[4] IEC · IEC 62304:2006, Medical device software — Software life cycle processes · 2006, 개정판 2015 안내 포함 · <https://webstore.iec.ch/en/publication/6792>

[5] FDA · Content of Premarket Submissions for Device Software Functions · 2023 · <https://www.fda.gov/media/153781/download>

[6] Lucas Pereira dos Santos·Maurício Ferreira · Applying COCOMO II for a DO-178C Safety-Critical Software Effort Estimation · 2019 · <https://www.scielo.br/j/jatm/a/JP3r769hwzBy8qKHR9BzCwh/?format=html>

[7] Royal College of Paediatrics and Child Health · Software Lifecycle (IEC 62304), Digital Growth Charts · 게시연도 확인 못 함 · <https://growth.rcpch.ac.uk/safety/csmf/software-lifecycle/>

[8] ISO · ISO 26262-6:2018, Road vehicles — Functional safety — Part 6: Product development at the software level · 2018, ANSI 공개 미리보기 · <https://webstore.ansi.org/preview-pages/ISO/preview_ISO%2B26262-6-2018.pdf>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 파생 요구는 출처·영향·판단자와 묶어 상위 결정으로 되돌린다. | [1](https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1032046) · [2](https://ntrs.nasa.gov/api/citations/20150018918/downloads/20150018918.pdf) |
| 자체 변경 영향에 맞춰 할당·격리·독립 검토의 깊이를 정한다. | [2](https://ntrs.nasa.gov/api/citations/20150018918/downloads/20150018918.pdf) · [3](https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2025/Januar/Best_Practice_Guideline_Software_for_Safety-Related_Automotive_Systems/Best-Practice-Guideline-Software-for-Safety-Related-Automotive-Systems_final.pdf) · [7](https://growth.rcpch.ac.uk/safety/csmf/software-lifecycle/) |
| 미해결 이상과 수용 이유를 해당 버전의 실행 결과에 연결한다. | [4](https://webstore.iec.ch/en/publication/6792) · [5](https://www.fda.gov/media/153781/download) |
| 규범·기관 권고·공급자 사례를 구분하고 실제 검토 시간을 자체 측정한다. | [1](https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1032046) · [3](https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2025/Januar/Best_Practice_Guideline_Software_for_Safety-Related_Automotive_Systems/Best-Practice-Guideline-Software-for-Safety-Related-Automotive-Systems_final.pdf) · [5](https://www.fda.gov/media/153781/download) · [6](https://www.scielo.br/j/jatm/a/JP3r769hwzBy8qKHR9BzCwh/?format=html) |
