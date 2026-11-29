---
id: R004-webgpt
question_id: R004
domain: requirements-engineering
source: webgpt
title: EARS 요구사항 문형과 조건 논리
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #4 — 조건과 사건이 들어간 요구사항을 일정한 문형과 기계 판독 가능한 조건 노드로 표현하게 한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R004 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R004 연구 보고서 — EARS는 언제 요구사항을 명확하게 만드는가?

조사 기준일: 2026-11-29. 대상: 채팅 기반 요구 수집, 지식 그래프 기반 개발관리, AI 에이전트 중심 설계·개발·검증·채택 흐름. 연구 범위는 EARS(Easy Approach to Requirements Syntax)의 원형, 비교 실증, 의미 해석의 실패, 파서 및 그래프에 적용할 최소 라이브러리다.

## 0. 결론과 채택 판정

**권고: EARS를 요구사항 작성의 기본 문장 구조로 조건부 채택하고, EARS 문장 자체를 기계가 검증하는 최종 계약으로 삼지는 않는다.** 정본은 원발화와 연결된 타입 있는 조건·응답·시간·검증 술어의 구조화 레코드로 한다. 문장은 정본에서 렌더링한다.

- [확립된 구문] EARS는 조건의 종류와 순서, 책임 시스템, 요구 응답을 분리하는 경량 문장 틀이다. 원래 다섯 기본 유형과 복합형을 갖는다. https://doi.org/10.1109/RE.2009.9 ; https://alistairmavin.com/ears/
- [실증, 조건부] 초기 항공 규제 사례에서는 36개 요구사항을 47개로 분해하면서 문장당 단어 수가 36.9에서 25.6으로 감소했다. 그러나 누락이 정말 모두 사라졌다는 근거는 없었다. https://doi.org/10.1109/RE.2009.9
- [독립 비교의 제약] 2024년 연구에서 템플릿을 적용한 전문가 재작성은 다수 품질 지표에서 개선되었지만, 사용자 작성 실험에서는 그 효과가 대체로 재현되지 않았다. 템플릿이 잘 읽힌다는 인상도 실제 이해를 보증하지 않았다. https://doi.org/10.1007/s00766-024-00427-0
- [반례] 조건문의 선행조건을 충분조건으로 볼지 필요·충분조건으로 볼지 실무자가 갈린다. 사건의 발생 순서와 응답 시점도 문장 접속사만으로 확정되지 않는다. https://arxiv.org/abs/2109.02063
- [직접적 구현 선례] EARS-CTRL은 용어집과 타입으로 슬롯을 제한하고 시제 논리 및 제어기 합성을 통해 개별 문장 사이 충돌을 분석했다. EARS 기반 문장이라도 충돌할 수 있다. https://doi.org/10.1007/978-3-319-57288-8_31
- [우리 시스템 설계 제안] 약한 에이전트에게는 완성된 조건 후보를 선택하고 근거를 붙이는 일을 맡긴다. 새로운 조건의 의미, 예외의 우선순위, 시간 한계, 정량 임계값 등은 추측하여 확정하지 않고 결정 대기 항목으로 올린다. EARS 자체가 역할 분리·형상관리·추적성·사실 완전성을 제공하는 것은 아니다. 근거: https://doi.org/10.1109/RE.2009.9 ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/

### 0.1 조사 기준 및 가정

문헌에서 정의하거나 직접 측정한 것을 [정의/실증], 저자들의 사용 경험이나 실무 가이드를 [실무], 연구가 충분하지 않거나 상반된 부분을 [제약/미확립], 우리 시스템에 적용하기 위해 새로 설계한 것을 [제안]으로 표시한다. 인용된 실험 결과는 해당 표본에 대한 결과이지 우리 에이전트의 성능 예측치가 아니다. 예시의 ID, SLA, 상태 이름, 술어는 설계안으로 실제 저장소의 현행 스키마나 이미 승인된 업무 정책이라고 가정하지 않는다. 사용자가 제공한 업무 설명을 문제 정의로 채택했다.

검색 경로: EARS 원논문, Big EARS, 후속 적용 보고서, 독립 템플릿 비교, 조건문 해석 실증, EARS-CTRL, PLC 시험 연구, INCOSE 작성 지침, NASA FRET, 시제 논리 패턴, RDF 검증/출처 표준. 공개 원문을 우선하여 읽었다. 체계적 문헌고찰의 사전 등록이나 전수 검색은 수행하지 않았으며 미발견 결과는 not found로 표시한다. 제공된 Manchester URL은 직접 열기 오류가 났지만 같은 기관의 검색 인덱스 및 저자가 공개한 원논문으로 대체 확인했다. INCOSE 유료 본문은 열람하지 못해 공식 공개 요약본을 사용했다. PDF 페이지 화면 확인은 2009 원논문과 FRET에서 성공했고 일부 다른 PDF는 스크린샷 요청이 오류로 반환되어 텍스트/HTML 원문을 이용했다.

## 1. 원래 EARS의 구문과 의미

### 1.1 출발점과 요구사항의 범위

[정의/실증] Mavin, Wilkinson, Harwood, Novak(2009), 17th IEEE International Requirements Engineering Conference(RE), pp. 317–322는 항공기 엔진 제어 규제 문서에서 요구를 추출하는 과정에서 EARS를 제안했다. 원논문 §2의 여덟 결함 유형은 다의성, 불명확한 정밀도, 복잡성, 누락, 중복, 장황함, 부적절한 구현 지시, 시험 불가능성이다. 요구사항 간 충돌과 추적 링크 누락은 이 평가 범위에서 제외했다. 따라서 해당 논문의 결과를 그래프 연결성이나 설계-코드 일치성의 효과로 해석해서는 안 된다. 출처: https://doi.org/10.1109/RE.2009.9 ; 저자 공개본 https://www.researchgate.net/profile/Alistair_Mavin/publication/224079416_Easy_approach_to_requirements_syntax_EARS/links/568ce3bf08aeb488ea311990/Easy-approach-to-requirements-syntax-EARS.pdf

[실무/권위 지침] INCOSE Requirements Working Group(2023), Guide to Writing Requirements v4에서는 개별 문장과 요구사항 집합의 품질을 구별한다. 개별 요구는 의도, 책임 주체, 단일성, 검증 가능성, 수준에 맞는 완전성이 필요하고, 집합은 충분한 범위와 일관성을 가져야 한다. 채팅 발화는 아직 합의된 의무가 아닐 수 있다. 우리 용어로는 발화(Utterance), 필요(Need), 요구사항(Requirement), 설계 결정(Decision), 검증 증거(Evidence)를 별개 타입으로 둔다. 출처: https://portal.incose.org/Web/iCore/Store/StoreLayouts/Item_Detail.aspx?Category=EBOOKS&iProductCode=GUIDEWRITEREQ ; https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2

### 1.2 원형 문법: 다섯 기본 패턴과 복합형

원논문 §4.1의 일반 순서는 선택적 선행조건, 선택적 트리거, 책임 시스템, 의무 조동사 shall, 시스템 응답이다. 아래는 원논문의 구문 토큰과 슬롯 순서를 보존한 메타표기다. 슬롯 P=optional preconditions, T=trigger, S=system name, R=system response, Q=in a specific state, F=feature is included. 대괄호는 생략 가능한 슬롯이며 원문 문장에 입력하는 리터럴이 아니다.

| 패턴 / 영문 이름 | 원형 구문(슬롯 약기) | 적용 시점 및 의미 | 출처 |
|---|---|---|---|
| 상시 / Ubiquitous | The S shall R | 별도 트리거·선행조건 없이 항상 적용 | https://doi.org/10.1109/RE.2009.9 |
| 사건 기반 / Event-driven | WHEN [P] T the S shall R | 경계에서 트리거 사건이 관측되고 필요한 선행조건이 이미 충족되었을 때 요구가 활성화 | https://doi.org/10.1109/RE.2009.9 |
| 원치 않는 동작 / Unwanted behaviour | IF [P] T, THEN the S shall R | 오류·고장·교란·잘못된 입력·예상 밖 외부 동작에 대한 완화/방지 응답 | https://doi.org/10.1109/RE.2009.9 |
| 상태 기반 / State-driven | WHILE Q the S shall R | 지정 상태가 유지되는 구간에 적용. 원논문은 가독성을 위한 During도 같은 뜻으로 허용 | https://doi.org/10.1109/RE.2009.9 |
| 선택 기능 / Optional feature | WHERE F the S shall R | 제품·시스템 변형이 해당 기능을 포함할 때 적용; 기능 자체를 반드시 설치하라는 뜻이 아님 | https://doi.org/10.1109/RE.2009.9 |
| 복합 / Complex | While Q, when T, the S shall R | 상태·선택 기능·사건 조건을 합성; 예외라면 While Q, if T, then the S shall R 등 | https://doi.org/10.1109/RE.2009.9 ; https://alistairmavin.com/ears/ |

[정의] 저자 공식 안내 및 2019 회고는 가독성을 위해 쉼표를 쓰고 사건 기반의 선택 선행조건을 별도의 While 절로 표현하는 일반형을 제시한다. 원논문에 이미 복합 구문(§4.7)이 있으며 후대 안내에서는 이를 여섯 번째 패턴으로 세는 것이다. 일반 제약: 선행조건 0개 이상, 트리거 0개 또는 1개, 시스템 이름 1개, 응답 1개 이상. 후대 단순화된 WHEN / IF 구문은 트리거 앞 선택 선행조건을 생략해서 보여 준다. 출처: https://alistairmavin.com/ears/ ; Mavin & Wilkinson(2019), Ten Years of EARS, IEEE Software 36(5), 10–14, https://doi.org/10.1109/MS.2019.2921164

[정의/주의] 2009 원논문은 선행조건이 트리거보다 앞서 충족되어야 하며 조건과 트리거가 참일 때 그리고 그때에만 응답이 요구된다고 설명했다. 이벤트 응답은 일회성 사건과 관련된다. 2010 Big EARS는 IF-THEN 유형을 이벤트 유형과 논리적으로 동등하되 예외를 드러내기 위해 별도 표식으로 분리한다. 이 설명을 모든 시간에서 응답이 오직 하나의 원인으로만 발생할 수 있다는 전역 논리 동치로 기계 변환하는 것은 위험하다. '의무가 활성화되는 조건'과 '실제로 출력이 발생할 수 있는 유일한 조건'은 구분해야 한다. 또한 원논문은 원치 않는 지속 상태를 위한 추가 구문 가능성을 향후 과제로 남겼다. 출처: https://doi.org/10.1109/RE.2009.9 ; https://doi.org/10.1109/RE.2010.39 ; https://arxiv.org/abs/2109.02063

### 1.3 사건, 상태, 기능, 예외의 구별: 우리 프로젝트의 예

[제안] 상태는 시간 구간에서 평가하는 술어, 사건은 특정 시점의 관측 기록, 기능은 해당 배포/형상에서의 적용 가능성이다. 예외는 정상 경로와 분리해 식별할 수 있지만 반드시 실패나 외부 이벤트에 대한 검증 가능한 응답을 적는다. 아래는 EARS를 적용한 신규 예시이며 제품의 실제 구현 사실은 아니다. 패턴 근거: https://alistairmavin.com/ears/ ; https://doi.org/10.1109/RE.2010.39

| 구분 | 한국어 표시 예문 | 기계의 해석 기준 |
|---|---|---|
| 상시 | 개발관리 시스템은 각 요구사항 버전에 고유 식별자를 부여해야 한다. | 해당 범위에서 식별자 유일성 |
| 사건 | 요구사항 승인 사건이 기록되면 설계 파이프라인은 해당 버전에 대한 설계 작업을 생성해야 한다. | 승인 사건 ID 및 동일 버전 상관관계 |
| 상태 | 변경이 검토 대기 상태인 동안 개발관리 시스템은 채택 전이를 금지해야 한다. | 상태가 참인 기간의 전이 금지 |
| 선택 기능 | 자동 동기화 기능을 포함한 설치에서는 동기화 서비스가 작업별 동기화 결과를 제공해야 한다. | 배포 형상상의 기능 존재 |
| 원치 않는 동작 | 동기화 쓰기가 실패하면 동기화 서비스는 실패 결과를 기록해야 한다. | 오류 사건과 결과의 인과/상관관계 |
| 복합 | 자동 동기화 기능이 포함되고 작업이 실행 완료 상태인 동안 완료 사건이 수신되면 동기화 서비스는 동기화 작업을 등록해야 한다. | 기능 적용, 선행 상태, 이벤트, 응답을 각각 검증 |

마지막 예시는 작업 완료 상태의 진입과 완료 사건이 동일 트랜잭션에 기록되는지 혹은 선행 상태가 이미 참이어야 하는지 결정이 필요하다. 의미를 정하지 않고 복합형으로 렌더링해서는 안 된다.

## 2. 공개 실증 결과: 얼마나 좋아지는가?

### 2.1 직접 연구와 독립 비교

| 연구 (저자·연도·학술지/학회) | 표본·대조군·방법 | 측정 및 결과 | 판단 / 한계 | 출처 |
|---|---|---|---|---|
| Mavin, Wilkinson, Harwood, Novak, 2009, IEEE RE 17, 317–322 | CS-E 50 항공 엔진 제어 안전 요구 36개 원문 대 재해석 47개 | 단어/요구 36.9→25.6; 8개 결함 유형 감소; 5개 유형 관측 결함 0 | 동일 사례의 전문가 재작성; 소표본, 품질 분류 주관성, 누락 전수 확인 불가 | https://doi.org/10.1109/RE.2009.9 |
| Mavin & Wilkinson, 2010, IEEE RE 18, 277–282 | CS-E 전체 중 제어 관련 192개 문단, GSSRD 267개 문장, 개발 프로그램 안전 요구 418개; 각각 원문 vs EARS | 8종 문제 발생 횟수, 전체 단어 수, 잔여 결함; 저자 서술상 약 99% 요구에서 발견 문제 제거 | 문단 수와 요구 수가 같지 않음; 재작성·전문가 검토 효과 혼합; 결함 99% 감소율 또는 정확도 99%가 아님 | https://doi.org/10.1109/RE.2010.39 |
| Mavin, Wilkinson, Gregory, Uusitalo, 2016, IEEE RE 24, 276–282 | 4명 실무자의 6년 적용 경험 | 8개 EARS 적용 교훈 | 실무 관찰; 동일 표본 자유문 대조군 및 통일 결함 수 not found | https://doi.org/10.1109/RE.2016.38 |
| Mavin & Wilkinson, 2019, IEEE Software 36(5), 10–14 | 10년 회고, 드론·원자력·Intel 적용 사례 | 사례 중심 정성 관찰; 문장 작성 반복 검토 권고 | 효과 크기 및 독립 대조 결함률 not found | https://doi.org/10.1109/MS.2019.2921164 |
| Fischbach, Frattini, Mendez, Unterkalmsteiner, Femmer, Vogelsang, 2021, PROFES, 85–102 | 실무자 104명, 조건문 12개, 1,248건 응답 | 충분/필요 조건 및 시점 해석 분산(§2.4) | EARS 대 자유문 비교가 아니라 조건 의미 자체의 반례 | https://arxiv.org/abs/2109.02063 ; https://doi.org/10.1007/978-3-030-91452-3_6 |
| Großer, Ahmadian, Rukavitsyna, Ramadan, Jürjens, 2024, Requirements Engineering 29, 481–522 | 249개 원 요구, 5개 프로젝트, 자유문과 EARS·Adv-EARS·DODT Boilerplates·MASTeR·SPIDER, 총 1,764개 문장; 사용자 43명 별도 실험 | 품질 규칙 39개 관련 41개 지표 분석; EARS 분해로 요구 수 +8.8%; MASTeR +64.7%; 인지 가독성과 실제 검토 정확도 불일치 | 전문가 재작성의 효과를 초보 사용자 작성에서 일반적으로 재현 못 함 | https://doi.org/10.1007/s00766-024-00427-0 |
| Salari, Enoiu, Afzal, Seceleanu, 2025, SN Computer Science 6, 314 | 10명(엔지니어 4, 연구자/관리자 6), 자유문 요구 3개 재작성, PLC 3개 및 산업용 CraneNumberCheck 시험 | 동일 원문에 여러 패턴 선택; 완전성이 주요 문제; 산업 사례 25 LOC 구현, 수동 시험 119 LOC vs EARS 연계 CODESYS 26 Test Actions, 해당 프로그램 코드 커버리지 100% | 소표본; 도구 차이·수동 구체화가 혼합되며 코드 줄과 Test Action은 동일 비용 단위가 아님 | https://doi.org/10.1007/s42979-025-03843-3 |

### 2.2 원논문 2009: 수치, 지표와 해석

[실증] 원논문 Table 2 및 Graph 1을 확인했다. 결함별 원시 카운트는 그래프의 축에 숫자가 없고 로그 스케일을 사용하므로 정확한 값으로 읽을 수 없다. 다섯 유형은 재해석 문장에서 관측된 발생 건수 0으로 보고되었다. https://doi.org/10.1109/RE.2009.9 ; https://www.researchgate.net/publication/224079416_Easy_approach_to_requirements_syntax_EARS

| 결함 | 평가자가 찾는 것 (의역) | 원문 건수 | EARS 건수 | 결과 |
|---|---|---|---|---|
| ambiguity | 단어나 구문이 복수 해석을 허용 | not found | not found | 감소, 잔존 |
| vagueness | 상세도·정밀도·구조의 부족 | not found | not found | 감소, 잔존 |
| complexity | 독립 요구/복잡한 절을 한 문장에 결합 | not found | 0 | 관측상 제거 |
| omission | 특히 예외 등의 요구 누락 | not found | 0 | 관측상 제거; 실제 누락의 부재를 증명하지 않음 |
| duplication | 같은 필요의 중복 기술 | not found | 0 | 관측상 제거 |
| wordiness | 불필요한 단어 | not found | not found | 감소, 잔존 |
| inappropriate implementation | 필요 대신 구현 방법을 부적절하게 지시 | not found | 0 | 관측상 제거 |
| untestability | 구현 이후 참/거짓 판정 불가 | not found | 0 | 관측상 제거 |

표 전체 출처: Mavin et al. (2009), §2, §5–6, Graph 1. https://doi.org/10.1109/RE.2009.9

원논문의 수치로부터 산술 계산:

$$
\Delta N = (47-36)/36 \times 100 = 30.56\%
$$

$$
\Delta \bar W = (25.6-36.9)/36.9 \times 100 = -30.62\%
$$

N은 문서 내 분리한 요구사항 수[개], W는 요구사항별 단어 수[단어/개], bar W는 평균이다. 이는 각각 요구 수 증가율 및 평균 길이 감소율이다. 의미의 정확도나 사람의 이해율이 30% 좋아졌다는 뜻이 아니다. 평균 길이가 반올림되어 있으므로 이 숫자로 총단어 수를 정확하게 역산할 수 없다. 원 연구의 결함별 신뢰구간, 평가자간 합의율, 실제 개발 버그 발생률 감소: not found. 기준 문헌: https://doi.org/10.1109/RE.2009.9

[제안] 원문이 1개에서 3개로 쪼개지면 문장 단위 결함률 분모가 바뀐다. 우리 평가에서는 원발화/필요별 결함 수와 원자 요구별 결함률을 모두 낸다. 짧아진 문장을 성공 기준으로 삼지 않는다.

### 2.3 2024년 비교 벤치마크: 자유문 및 다른 템플릿

[실증] Großer et al.(2024)의 249개 기준 문장은 항공 규제 25, 우주 표준 33, FLEX 18, 시간표 시스템 TSS 63, 전자투표 EVS 110개로 구성된다. 모든 변형을 포함해 1,764개 문장이 되었고 분해 정도가 방법별로 다르다. 재작성 후 EARS의 문장 수 증가율 8.8%는 약 271개, MASTeR의 64.7%는 약 410개에 해당한다(반올림된 증가율에서 산출한 값이며 별도의 원시 카운트 인용 아님). 원문은 대부분 시스템 수준 기능 요구이고 표본 상당 부분이 한 프로젝트이며 일부 원문은 이미 MASTeR와 유사했다. 출처: https://link.springer.com/article/10.1007/s00766-024-00427-0 (Sections 5, 8, 9). 공개 실험 자료·코드: https://github.com/k-grosser/Evaluation-of-templates-for-requirements-documentation

| 항목 | EARS | 다른 틀 / 자유문 대비 | 출처 |
|---|---|---|---|
| 구조·원자성 | 일관된 문장 구조, 단일 문장 강제 효과 | 비교 템플릿 모두 구조화·문장 단축에 효과 | https://doi.org/10.1007/s00766-024-00427-0 |
| 모호 어휘·열린 절 | EARS에는 두 지표의 유의한 감소가 나타나지 않음 | 다른 템플릿은 해당 지표 개선 | https://doi.org/10.1007/s00766-024-00427-0 |
| 가독성 점수 | 유의한 개선 확인 안 됨 | SPIDER는 일부 지표 악화 | https://doi.org/10.1007/s00766-024-00427-0 |
| 완전성·표현력 | 슬롯 메타모델이 비교적 거친 구조 | MASTeR와 DODT가 더 다양한 표현 및 낮은 메타모델 불완전성을 제공 | https://doi.org/10.1007/s00766-024-00427-0 |
| 독자 인상 | 자유문보다 읽기 쉽고 완전하다고 평가되는 경향 | MASTeR와 EARS 모두 선호 경향; 실제 이해와 동일하지 않음 | https://doi.org/10.1007/s00766-024-00427-0 |
| 직접 쓰기 | 사용자 작성 요구에서 대체로 기존 효과 재현 실패 | MASTeR도 비슷한 제약; 초보 참가자의 원의미 손실 사례 | https://doi.org/10.1007/s00766-024-00427-0 |

사용자 실험 43명 중 산업계 4명, MASTeR 사전 경험 29명, EARS 사전 경험 1명이라는 불균형이 있었다. 결함 검토 정확도는 산업계 응답에서 자유문 74%, EARS 84%, 학생에서 자유문 65%, EARS 63%로 보고되었다(§6.2.1). 즉 같은 EARS도 숙련도별 방향이 달랐다. 산업 표본이 너무 작아 일반적인 우위를 확정하기는 어렵다. 원의미를 보존하지 못한 참가자가 다수였다. 이 결과는 모든 템플릿이 초보자에게 도움이 안 된다는 일반 결론 역시 보증하지 않는다. 출처: https://doi.org/10.1007/s00766-024-00427-0

논문의 이진 결함 측정: 각 그룹 g에서 n_g는 요구사항 수, d_g는 해당 결함이 있는 요구사항 수, R_g=d_g/n_g이다. 같은 결함의 대조군 c와 템플릿 처리군 t를 비교한다.

$$
RD = R_t - R_c,\qquad RR = R_t/R_c
$$

RD는 절대 위험차(비율; 100을 곱하면 %p), RR은 상대위험(무차원). 결함이 낮을수록 좋을 때 RR<1은 개선이다. 대조군 위험이 0이면 일반 RR 계산은 불가하고, 논문은 구조상 강제되는 극단값을 특별 처리했다. 순위 기반 확률 우위 지표는 논문 §5.1.4:

$$
A_w=\frac{\#(x>y)+0.5\,\#(x=y)}{n_x n_y}
$$

x,y는 두 집단의 관측 벡터, #는 두 집단의 모든 관측 쌍에서 조건을 만족하는 쌍 수, n_x,n_y는 각각 표본 수이다. A_w=0.5는 우위 없음, 큰 값이 좋은 지표인지 나쁜 지표인지는 방향을 먼저 정의해야 한다. 논문은 95% CI 및 FDR 통제를 사용한다. 우리 자료에 적용하려면 원발화별 쌍의 종속성까지 고려해야 한다. 출처: https://doi.org/10.1007/s00766-024-00427-0

표현력 연구는 Bunge–Wand–Weber(BWW) 참조 온톨로지에 대한 대응으로 불완전성을 측정했다.

$$
Incompleteness(L)=100\,|I|/|BWW|,\quad
I=\{b\in BWW:\nexists e\in L,\ maps(e,b)\}
$$

L은 템플릿 메타모델 언어 요소 집합, BWW는 연구의 참조 개념 집합, maps는 언어 요소와 참조 개념의 대응, I는 표현 요소가 대응되지 않는 개념 집합이다. MASTeR 45.5%, DODT 47.3%, 나머지 세 방법 63.6~72.7%라는 결과가 보고되었다. 이는 온톨로지 표현력에 대한 지표이지 실제 요구 누락률이 아니다. EARS 단독의 정확한 불완전성 값은 이 보고서에서 표/그림 원수치를 별도 추출하지 못했으므로 not found. 출처: https://doi.org/10.1007/s00766-024-00427-0 (§7.1.3, 7.2.3).

[제안] EARS의 낮은 문법 복잡성을 사용하되, 상세 NFR은 MASTeR/Boilerplate 스타일의 슬롯이나 형식 사양에 맡긴다. 여러 규칙의 총합 하나로 템플릿을 선택하지 말고, 우리 위험에 맞추어 검증 불가, 원의미 손실, 조건의 모호성을 우선한다.

### 2.4 조건문 의미의 실증적 실패

[실증] Fischbach et al.(2021), How Do Practitioners Interpret Conditionals in Requirements?, PROFES 2021, pp. 85–102. 실무자 104명에게 12개 조건문을 제시했다. 표본은 104명이 제공한 반복 응답 1,248건이지 독립 응답자 1,248명이 아니다. §4 결과:

| 차원 | 응답 분포 또는 관측 | 우리 사례의 의미 | 출처 |
|---|---|---|---|
| 선행조건만으로 충분 | 51.0% | 조건 밖 동작을 정하지 않음 | https://arxiv.org/pdf/2109.02063 |
| 선행조건이 필요하기도 함 | 46.9% | 반대 사례에서도 응답 금지를 예상 | https://arxiv.org/pdf/2109.02063 |
| nevertheless(조건 유무와 관계없이 결과) | 2.1% | 사실상 조건이 결과를 제한하지 않는 해석 | https://arxiv.org/pdf/2109.02063 |
| 시간 순서 무관 | 13% | 대다수 응답은 시점을 고려 | https://arxiv.org/pdf/2109.02063 |

위 분포는 EARS만의 결함률이 아니고 다양한 조건구문의 해석 분포다. 연구는 도메인 지식 유무만으로 일관된 형식화를 얻지 못했다. 표본별로 의미가 다르므로 IF=동치, WHEN=즉시, WHILE=종료 후 반대 출력 등 자동 추정은 위험하다. 출처: https://doi.org/10.1007/978-3-030-91452-3_6

### 2.5 제조 제어/시험과 구현 선례

[실증] Salari et al.(2025)에서는 EARS 재작성을 경험한 사람이 같은 입력에 상이한 패턴을 사용했다. 별도의 구체화 과정에서 입력·출력과 PLC 신호를 매핑했고, 연구진이 시험 작성에 관여했다. CraneNumberCheck 사례에서는 1초 시험 타임아웃 설정 아래 전체 실행 12초, 코드 커버리지 100%를 보고했다. 이는 단일 코드 사례 및 CODESYS Profiler 결과로, 요구 의미 커버리지 또는 결함 검출력 100%가 아니다. 테스트 실행 시간은 수동 방식과 동일 단위의 비교값이 not found이고, 실제 산업 자료 일부는 공개하지 않는다. 출처: https://link.springer.com/article/10.1007/s42979-025-03843-3

[실증/기술 선례] Lúcio, Rahman, Cheng, Mavin(2017), Just Formal Enough? Automated Analysis of EARS Requirements, NASA Formal Methods (NFM), 427–434. EARS-CTRL은 용어집의 센서·액추에이터·행위 타입을 이용한 AST 편집, LTL 변환, 제어기 합성의 두 단계 검증을 제공한다. 액체 혼합기에서 시작 버튼과 비상정지 조건이 겹쳐 동일 밸브가 동시에 열리고 닫혀야 하는 충돌을 발견했다. 저자들은 until 제한으로 요구를 수정했다. EARS-CTRL의 구문은 원형 EARS와 다르다는 점도 명시했다. 이는 우리의 지식 그래프 조건 노드와 슬롯 타입에 직접 대응되는 선례다. 단, 범용 개발관리 업무의 자동 합성 및 대규모 정확도 벤치마크는 not found. 출처: https://www.fortiss.org/en/research/results/scientific-publications/details/just-formal-enough-automated-analysis-of-ears-requirements ; https://www.researchgate.net/publication/316972696_Just_Formal_Enough_Automated_Analysis_of_EARS_Requirements ; https://doi.org/10.1007/978-3-319-57288-8_31

### 2.6 실증 자료가 말하지 않는 것

- EARS를 도입한 AI 에이전트 팀과 같은 팀의 자유문 사용을 비교한 무작위 또는 쌍대 실험의 효과 크기: not found.
- 한국어 EARS 어순 및 용어집 적용의 독립적 정량 정확도: not found.
- 2009와 2010의 결함별 원시 카운트 전체 및 재현 가능한 원주석: not found.
- 약한 모델이 EARS 슬롯을 사용할 때 원의미 보존율과 사실 누락률의 우위: not found.
- EARS가 단독으로 설계-코드 drift, 변경자의 자기 승인, 그래프 추적성 누락을 감소시키는 실증: not found.
- EARS가 다른 모든 통제 자연어보다 우수하다는 근거: not found. 가장 가까운 공개 비교는 https://doi.org/10.1007/s00766-024-00427-0 이며 결론은 조건부다.

## 3. 시간·조건·부정·예외를 술어로 변환하는 방법

### 3.1 EARS와 의미 모델의 분리

[제안] 우리 시스템에서는 EARS의 표현 틀(사람용)과 계약의 의미(기계용)를 분리한다. 여기서 제시하는 논리식은 EARS 원논문의 공식 형식 의미론이 아니라 프로젝트용 명세이다. 설계 근거는 조건문 해석 연구, EARS-CTRL, INCOSE 시간/논리 지침, NASA FRET이다. https://arxiv.org/abs/2109.02063 ; https://doi.org/10.1007/978-3-319-57288-8_31 ; https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 ; https://ntrs.nasa.gov/api/citations/20200001989/downloads/20200001989.pdf

의미 정의:

- t: 평가 시점[정수 논리 틱 또는 일관된 시간축]. 실제 시간은 단위를 선언하며 wall-clock과 워크플로 논리 순서를 혼동하지 않는다.
- x: 해당 요구가 적용되는 작업·요구 버전·변경 등 개별 객체.
- F(x): 해당 배포 형상에 기능이 포함됨.
- P(x,t): 상태/선행조건. t에 검사하는 참·거짓 술어.
- E(x,t): t에서 발생한 사건. 동일 사건 ID 재전송과 실제 새로운 사건을 구별한다.
- R(x,t): 관측 가능한 응답 술어. 의무 발생과 실제 충족을 구분한다.
- A(x,t): 요구의 활성화 조건. D(x,t): 적용 범위. F나 P가 없다면 true 상수.
- G φ: 범위 내 모든 시점에 φ; X φ: 바로 다음 논리 시점에 φ; F_[a,b] φ: 현재 시점부터 a~b 시간 단위 안에 한 번 이상 φ; U: 강한 until(끝 조건 발생 필요), W: 약한 until(끝 조건이 끝내 발생하지 않는 지속도 허용). G, X, F의 시간축을 명시한다. F(x)와 시제 연산자 F_[a,b]는 표기상 별개이다.
- ∀, ∃: 각각 정의된 유한/명시적 도메인의 모든 원소, 적어도 하나의 원소. ¬, ∧, ∨, →, ↔: 부정, 논리곱, 포함적 논리합, 함의, 동치.
- 모든 술어는 버전 고정된 스냅샷/관측으로 평가하고 자료 미수집은 unknown으로 취급한다. 충족(PASS), 위반(FAIL), 불확정/미평가(UNKNOWN), 비적용(NA)을 분리한다.

| 패턴 | 활성화 A | 우리 시스템의 의미 계약 예 |
|---|---|---|
| U | D | G(D→R), 정적 속성은 별도 snapshot 검사 |
| S | D∧P | G((D∧P)→R), 유지 조건; 해제 후 출력은 별도 요구 |
| E | D∧E | G((D∧E)→F_[a,b] R), 응답이 사건과 상관 ID로 연결 |
| O | D∧F | G((D∧F)→R); F=false면 NA, F=unknown이면 UNKNOWN |
| X(예외) | D∧E_bad | G((D∧E_bad)→F_[a,b] R_mitigation) |
| C | D∧F∧P_pre∧E | G(A→F_[a,b] R); 선행 P의 검사 시점을 기록 |
| 금지(응답의 종류, 독립 원형 패턴 아님) | A | G(A→¬Forbidden), 또는 특정 전이 차단 |

이 표는 프로젝트 제안이다. 원 EARS 구문 근거: https://alistairmavin.com/ears/ ; 시간/범위/응답 패턴의 연구 근거: https://doi.org/10.1145/302405.302672 ; https://ntrs.nasa.gov/api/citations/20200001989/downloads/20200001989.pdf

### 3.2 충분·필요·필요충분조건

| A | B | A→B | B→A | A↔B |
|---|---|---|---|---|
| 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 |

A=조건, B=응답 또는 상태, 1=참, 0=거짓. A→B는 A가 B의 충분조건이다. B→A는 A가 B의 필요조건이다. 필요·충분이 모두 성립할 때에만 동치이다. 사건 기반 응답의 지연이 있으면 이 표를 동일 시점 출력에 그대로 적용하지 않고 사건 인스턴스와 응답 인스턴스를 대응시킨다. 논리적 구별 및 실무 혼선: https://arxiv.org/abs/2109.02063

예시 원발화: “시험이 통과하면 채택해.” 의미 후보:

1. 통과한 경우 채택 의무: A→B.
2. 통과하지 않으면 채택 금지: B→A. 통과하더라도 사람이 최종 판정할 수 있다.
3. 통과할 때 자동 채택하며 실패 시 금지: A↔B (동일 판정 범위를 전제로).
4. 통과하면 채택 후보로만 올림: A→C(후보 상태), B는 사람의 결정 이후.

우리 업무 설명과 일관된 초안은 2+4이며 최종 채택 주체의 권한, 다른 조건, 검사 버전을 의사결정에 연결한다. 함의를 동치로 확대하지 않는다.

### 3.3 시간 표현을 명확히 하기

[제안] 사건의 시점·응답 시간·상관 ID·끝 조건을 분해한다. NASA FRET의 FRETISH는 scope, condition, component, shall, timing, response 여섯 필드를 통해 시간 의미를 명시하고 논리식과 설명, 시뮬레이션을 생성하는 구현 선례다. 2020년 논문은 condition의 상승 시점, timing 생략 시 eventually 등 정의된 해석을 제공한다. 우리 시스템은 무기한 eventually의 자동 기본값을 사용하지 않고 명시적 판정을 요구한다. 출처: Giannakopoulou, Pressburger, Mavridou, Rhein, Schumann, Shi(2020), Formal Requirements Elicitation with FRET, NASA Formal Methods/NASA NTRS https://ntrs.nasa.gov/api/citations/20200001989/downloads/20200001989.pdf ; https://software.nasa.gov/software/ARC-18066-1

| 발화 | EARS 형태로 정규화할 후보 | 명시해야 할 추가 의미 |
|---|---|---|
| “끝나면 바로 반영해” | When task-completion is received, the Synchronizer shall publish its graph result. | received vs committed, 제한 a,b, 동일 task/version, 실패 조건 |
| “검토 중에는 못 바꾸게” | While a revision is under review, the Revision Service shall reject mutation attempts on that revision. | 메타데이터 편집 허용 여부, 취소/재개, 원본이 아닌 새 버전 생성 허용 |
| “실패할 때까지 재시도” | 사건·상태·종료 규칙의 조합으로 분리 | 성공/실패의 정의, 횟수, 백오프, 데드라인, 종료 우선순위; 문장 그대로는 not found에 해당하는 사실을 질의 |
| “검토되고 나서 채택” | When adoption is requested, the Adoption Service shall evaluate the approval evidence. | 실제 채택 전에 동일 버전 승인 존재, 전제조건 시간, 폐기/철회 처리 |
| “오류가 없으면 진행” | While validated inputs are available, when start is requested, ... | 오류 부재를 검사한 범위, 검사 미실행과 무오류 구분, unknown 시 동작 |

시간 상한 Δ의 사건별 계약:

$$
\forall e\in Events_{complete},\quad
\exists r\in Responses:\ corr(r)=id(e)\land
0\le time(r)-time(e)\le \Delta
$$

e는 완료 사건, r은 동기화 결과 사건, id는 고유 사건 식별자, corr는 응답이 참조하는 사건 ID, time은 동일 단위 시간, Δ는 합의한 상한이다. 중복 실행 금지가 필요하다면 별개로 같은 사건 키에 대한 결과 개수 =1을 정의한다. 단, 결과가 실패 기록인지 성공 공개인지 명시하고 exactly-once 물리 실행과 idempotent 결과 효과를 혼동하지 않는다. 예시 Δ 실제 수치: not found(미결정).

선행 승인 조건의 계약 예:

$$
\forall a\in Adoptions,\ \exists v\in Approvals:
revision(v)=revision(a)\land time(v)<time(a)\land valid(v,a)
$$

v는 승인 증거, a는 채택 사건, revision은 대상 버전, valid는 채택 시점까지 철회되지 않고 해당 증거의 입력/코드/테스트 형상이 일치한다는 명시 술어이다. 실제 채택과 승인 시간이 같은 트랜잭션 내라면 timestamp 단독 비교가 아닌 이벤트 순번/인과 순서를 사용해야 한다. 근거가 되는 형식 패턴: Dwyer, Avrunin, Corbett(1999), ICSE 21, 411–420, Patterns in Property Specifications for Finite-State Verification, https://doi.org/10.1145/302405.302672

### 3.4 부정과 예외

[실무 지침] INCOSE v4의 R16은 not 사용을 피하도록 안내하며 R15는 논리 표현의 통일 규칙을, R27–28은 조건의 명시적 적용과 복수 조건의 논리 표현을 권고한다. 이는 금지 요구를 삭제하라는 뜻이 아니다. 원 EARS도 부정 응답을 허용했다. 우리 제안은 가능한 경우 관측 가능한 긍정형 응답(거부 상태, 오류 기록)으로 표현하되, 반드시 없어야 하는 상태/전이도 금지 술어로 보존하는 것이다. 출처: https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 ; https://doi.org/10.1109/RE.2009.9

원발화 “만든 에이전트가 승인하지 못하게 해.”

- R-A01 (예외): 자기 승인 시도가 발견되면 승인 서비스는 그 시도를 거부해야 한다.
- R-A02 (상시 금지): 승인 서비스는 변경 생성자가 동일 변경을 승인하는 전이를 허용해서는 안 된다.
- R-A03 (선행조건): 채택 요청이 수신되면 채택 서비스는 해당 변경 버전의 유효한 독립 승인과 시험 근거를 확인해야 한다.
- R-A04 (예외): 승인 검사 근거가 없거나 불확정이면 채택 서비스는 채택 전이를 보류해야 한다.

제안 술어:

$$
\forall c\in Changes,\forall a\in ApprovalEvents:
target(a)=c \Rightarrow approver(a)\notin makers(c)
$$

c는 버전 고정된 변경, a는 유효 승인 이벤트, target은 변경 참조, approver는 검증된 승인자 신원, makers는 해당 변경의 실질 제작 주체 집합이다. makers가 미확인인 경우 공집합을 대입하지 않는다. 거부된 승인 시도는 승인 이벤트가 아니며 AuditAttempt로 따로 저장한다. 동일 에이전트가 역할명만 바꾸는 경우도 정규 신원에서 검사한다. 사람의 최종 판정 권한은 사용자 설명에서 온 로컬 정책이다. PROV-O의 활동/행위자 관계는 출처 모델링을 지원하지만 그 자체가 독립 승인 제약을 강제하는 것은 아니다. https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/

예외의 우선순위 예시: 정상 성공 조건 G1=allChecksPassed, G2=staleEvidence. 정상 채택 조건은 G1∧¬G2∧independentApproval∧humanDecisionApproved로 표현하고 G2가 참이면 보류한다. G2가 미확인일 때 정상 진행하지 않는다. 이는 프로젝트 제안이지 EARS의 기본 우선순위 규칙이 아니다.

## 4. 실패 모드와 표현 한계

### 4.1 겹치는 조건 및 모순

[실증] EARS-CTRL의 시작/비상정지 혼합기 반례는 문장 각각의 정상성 검사로 전체 요구의 실현 가능성을 보증하지 못한다는 사례다. https://doi.org/10.1007/978-3-319-57288-8_31

[제안] 두 요구 R1, R2에 대해 같은 객체, 형상, 시점에서의 가드 A1,A2와 응답 B1,B2를 비교한다. H는 도메인 제약(상태 전이, 기능 조합, 값 범위 등)이다.

$$
Overlap(i,j) = SAT(H\land A_i\land A_j)
$$

$$
Conflict(i,j)=Overlap(i,j)\land UNSAT(H\land A_i\land A_j\land B_i\land B_j)
$$

SAT는 적어도 하나의 만족 모델 존재, UNSAT는 없음. 이 식은 동일 시점·동일 변수 범위의 정적/동시 계약에 대한 검사이다. 서로 다른 응답 기한을 가진 사건 요구의 경우 시간과 상관관계까지 포함한 제약을 사용해야 한다. 겹침이 참이어도 두 요구의 결과가 양립 가능하면 충돌은 아니다. 정상 및 예외가 동일 시점에 적용되는 예: 모든 검사 통과 시 채택 vs 최신 증거 없음 시 보류. 검사의 버전 일치를 정의하고 금지/허용 경계를 분리한다. 검사에 필요한 H 자체의 완전성은 별개 문제다.

정의된 적용 상태 집합이 분할되어야 하는 결정표라면 CoverageGap=SAT(H∧D∧¬(A1∨...∨Ak))를 계산한다. D는 이 결정에서 반드시 다룰 범위, k는 가드 개수. 모든 요구 집합이 총함수여야 하는 것은 아니므로 전체 동작에 무조건 적용하지 않는다. 환경이 어떤 사건을 내지 않으면 응답 의무가 생기지 않는 공허 충족(vacuous satisfaction)을 검사한다. 근거: https://doi.org/10.1007/978-3-319-57288-8_31 ; https://doi.org/10.1145/302405.302672

### 4.2 시간 순서 불명확

예: “설계와 테스트를 완료하면 채택해야 한다.” 설계 완료와 테스트 완료가 모두 먼저라는 뜻인지, 설계한 버전에서 테스트해야 한다는 뜻인지, 코드 변경 후 재시험이 필요한지, 동시에 이벤트가 발생해야 하는지 다르다.

- A∧B는 동시 참만 의미하며 A가 B보다 먼저라는 의미가 아니다.
- G(A→F B)는 A마다 이후 B 응답을 요구하는 형태이며 B가 오직 A 때문이라는 뜻은 아니다.
- 사건 순서 요구는 동일 객체/버전의 happens-before 관계와 전이 순번을 정의한다.
- “즉시”가 동일 트랜잭션인지 다음 틱인지 시간 상한 이내인지를 결정한다.
- 관측 구간 종료 직전의 사건은 응답 기한이 남아 있으면 미확정 처리한다. 정해진 마감의 관측 누락과 시간 초과 위반을 구분한다.

시간 의미의 실증 및 형식화 근거: https://arxiv.org/abs/2109.02063 ; https://ntrs.nasa.gov/api/citations/20200001989/downloads/20200001989.pdf

### 4.3 수량자·부정의 범위

[제안] "각 요구마다 테스트가 하나 이상 있다"와 "모든 요구를 검증하는 하나의 테스트가 있다"는 다음처럼 다르다.

$$
\forall r\in R,\exists t\in T: verifies(t,r)
$$

$$
\exists t\in T,\forall r\in R: verifies(t,r)
$$

R은 기준판에서 적용 가능한 요구 버전 집합, T는 시험 사례 또는 실행 집합(구분하여 정의), verifies는 올바른 버전·대상·판정 기준을 검증하는 관계. 첫 식은 요구별 시험을 허용하지만 두 번째는 공통 시험 하나를 요구한다.

“모두 실패한 것은 아니다”는 ¬∀t fail(t)로, “모두 성공” ∀t pass(t)와 다르다. 완료되지 않은 시험이 있는 경우 pass/fail/unknown을 구분하지 않으면 잘못 채택할 수 있다. T=∅에서 전칭 명제가 참이 되는 경우도 독립적으로 표본이 1개 이상이라는 전제를 넣어 차단한다. ID가 붙은 각 요구를 명시하는 방식은 INCOSE v4 R22, R32와 조화를 이룬다. https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2

### 4.4 표현력의 한계와 대체 표현

| 요구 유형 | EARS 단독의 위험 | 전환할 표현 또는 보완 |
|---|---|---|
| 상태 전이·순서·반복·취소 | event와 state 혼용; 시작/종료 누락 | 상태 머신, 시퀀스, 시간 속성 |
| 복합 우선순위·예외의 예외 | 중첩 조건의 해석과 동시 충돌 | 결정표, 타입 있는 boolean AST, 상충 검사 |
| 정량 성능·확률·분포 | ‘빠르게’, ‘안정적’ 등의 응답이 여전히 모호 | 측정량, 표본·범위·통계량·단위·임계값 |
| 상호작용 여러 객체·사용자 여정 | 단일 책임 주체의 문장에 모든 순서를 밀어 넣음 | 상호작용 모델, 유스케이스; 각 의무를 EARS로 분리 |
| 의도·정책 가치 충돌 | 시스템이 무엇을 해야 하는지는 적어도 왜/누가 채택하는지는 미정 | Decision/Tradeoff/Rationale, 사람의 판정 |
| 그래프 전체 완전성과 형상 일치 | 문장 하나만 잘 써도 그래프 경로가 끊길 수 있음 | SHACL, SPARQL, 버전 일치 검사 |

근거: 원 연구의 명시된 한계 https://doi.org/10.1109/RE.2009.9 ; 비교 표현력 https://doi.org/10.1007/s00766-024-00427-0 ; INCOSE R23/R34/R35 https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 ; W3C https://www.w3.org/TR/shacl/

[제약] 저자들의 2019 회고는 EARS 작성이 어려운 경우 이해 부족이 원인이었던 경험을 이야기한다. 이는 모든 난해한 요구가 EARS에 안전하게 들어간다는 증명이 아니다. 원형 및 도구별 의미 제약, 다른 템플릿의 표현력, 초보의 원의미 손실을 감안하면 안전한 보류가 필요하다. https://doi.org/10.1109/MS.2019.2921164 ; https://doi.org/10.1007/s00766-024-00427-0

## 5. 프로젝트용 최소 파서 라이브러리 EARS-KG/0.1 (제안)

아래 전체는 새 설계안이며 공인 EARS 확장 표준이 아니다. 설계 제안의 근거는 EARS의 슬롯 구문, EARS-CTRL의 용어집 및 AST, FRET의 시간 의미, INCOSE 지침과 SHACL 검증이다. https://alistairmavin.com/ears/ ; https://doi.org/10.1007/978-3-319-57288-8_31 ; https://ntrs.nasa.gov/api/citations/20200001989/downloads/20200001989.pdf ; https://www.w3.org/TR/shacl/

### 5.1 라이브러리와 입력 규칙

자유 한국어를 정규식 하나로 직접 파싱하지 않는다. 입력은 발화 원문과 후보 슬롯이다. 기계 문법은 정규 ID를 참조하고 한글 표현은 렌더러에서 생성한다. 사용자에게는 한국어 문장과 결정 대기 필드가 보인다.

| ID | 템플릿 | 조건 슬롯 | 응답 슬롯 |
|---|---|---|---|
| U | THE S SHALL R | 없음(적용 범위 별도) | 유지 또는 정적 검증 |
| E | WHEN E, THE S SHALL R | Event | 사건별 응답 |
| S | WHILE P, THE S SHALL R | StateExpr | 지속 응답 또는 전이 금지 |
| O | WHERE F, THE S SHALL R | FeatureExpr | 형상에 적용될 응답 |
| X | IF E, THEN THE S SHALL R | UnwantedEvent | 사건별 완화/거부 |
| C | WHERE F, WHILE P, WHEN E, THE S SHALL R | 선택 Feature + State + Event | 조합 조건 응답 |
| CX | WHERE F, WHILE P, IF E, THEN THE S SHALL R | 선택 Feature + State + UnwantedEvent | 조합 예외 |
| EXT | 텍스트 + 명시적 외부 명세 참조 | Formula/StateMachine/DecisionTable | 복잡한 규칙, 파서 자동 채택 제외 |

EARS-KG는 원 EARS가 허용하는 다수 응답을 기본적으로 1개 응답 술어로 축소한다. 연계 동작은 같은 원발화에 추적 연결한 여러 요구로 분해하거나 원자성이 깨지면 불가분 전이로 명시한다. O와 S만 조합된 경우도 C의 사건 없는 형태를 허용한다. 상태가 아닌 런타임 feature flag는 WHERE가 아니라 WHILE 상태로 모델링할지 결정한다.

### 5.2 EBNF 스타일의 기계 입력 문법

~~~ebnf
requirement  = "REQ", id, ":", clause, "." ;
clause       = base
             | "WHERE", ref, ",", base
             | "WHILE", ref, ",", base
             | "WHERE", ref, ",", "WHILE", ref, ",", base ;
base         = "THE", ref, "SHALL", ref
             | "WHEN", ref, ",", "THE", ref, "SHALL", ref
             | "IF", ref, ",", "THEN", "THE", ref, "SHALL", ref ;
id           = ident ;
ref          = "@", ident ;
ident        = letter, { letter | digit | "_" | "-" | "." } ;
letter       = "A"…"Z" | "a"…"z" ;
digit        = "0"…"9" ;
~~~

토큰 사이 공백 허용, 마침표는 최종 응답 ID 직후 문장 종결로 해석한다. 구현 시 ident의 점과 종결 점 충돌을 피하려면 구분자 뒤 공백/줄 끝을 요구하거나 식별자를 정규화하고 점이 끝에 올 수 없게 lexer를 정의한다. 한 줄에 하나의 레코드; 대문자 고정 토큰; 문자열 본문을 조건 구문에 직접 포함하지 않는다. @ref의 해소는 별도 등록부에서 실행한다. 문법은 1개의 사건, 최대 하나씩의 기능·상태 절을 허용한다. 복수 조건은 StateExpr 노드 안의 AST에서 AND/OR/NOT로 표현한다. 하나의 기능 절과 하나의 사건 절을 결합한 경우도 C/CX로 분류한다. 이 EBNF는 읽을 수 있는 초안이며 아직 실제 lexer/parser로 테스트되지 않았다.

구문만 일치하면 통과하는 것이 아니다. WHERE에는 Feature 타입, WHILE에는 StateExpr, WHEN에는 EventType, IF에는 UnwantedEventType, THE에는 ResponsibleSystem, SHALL에는 ResponseSpec을 요구한다. WHERE와 WHILE이 있으면 순서 고정. 모든 참조가 해당 버전에 존재해야 하며, 실패하면 미해결 필드로 표기한다.

### 5.3 조건과 응답 AST

~~~yaml
ConditionNode:
  id: URI-or-stable-id
  revision: immutable-version
  kind: feature | state | event | unwanted_event | all | any | not | compare | forall | exists
  term: glossary-term-id-or-null
  args: [bound-variable-or-typed-value]
  children: [condition-node-id]
  observationRef: evidence-or-observation-definition-id
  scopeRef: domain-definition-id
  sourceRef: utterance-span-or-decision-id
  status: confirmed | proposed | unknown

ResponseSpec:
  id: stable-id
  revision: immutable-version
  subject: responsible-system-id
  predicate: glossary-predicate-id
  args: [bound-variable-or-typed-value]
  kind: invariant | event_response | prohibited_transition | static_property
  timing: timing-spec-id
  correlationKey: key-definition-id-or-null
  verificationRef: verification-contract-id

TimingSpec:
  clock: logical_step | wall_clock | workflow_sequence
  kind: always_in_scope | same_transaction | next_step | bounded_response | static
  lower: number-or-null
  upper: number-or-null
  unit: glossary-unit-id-or-null
  preconditionAt: before_event | event_snapshot | not_applicable
  scopeExit: obligation_persists | cancel_with_evidence | not_applicable

RequirementVersion:
  id: stable-id
  version: immutable-version
  template: U | E | S | O | X | C | CX | EXT
  subject: system-id
  feature: node-id-or-null
  state: node-id-or-null
  event: node-id-or-null
  scope: scope-id
  conditionRelation: sufficient | necessary | iff | unconditional
  response: response-id
  verification: verification-contract-id
  originalUtterance: utterance-id
  decisionRefs: [decision-id]
  status: draft | needs_decision | verified_spec | adopted | rejected | superseded
  evidenceRefs: [evidence-id]
  glossaryVersion: immutable-version
  policyVersion: immutable-version
~~~

AND(all)과 OR(any)는 최소 두 자식, NOT은 정확히 한 자식, compare는 타입 호환 좌·우 피연산자와 비교 연산자가 있어야 한다. forall/exists는 변수, 범위, 본문 술어가 필요하다. event와 state는 타입 및 관측 방법으로 구별하고, event의 재전송·초기 관측을 정의한다. 모든 변수는 명시적 범위에 바인딩하고 자유변수는 오류다. null은 적용 불필요 슬롯일 때만 허용한다. 사실 미확정은 unknown 노드와 결정 요청을 남긴다. conditionRelation은 필요한 경우 추가 별도 계약으로 표현하며, 기존 EARS 문장만 보고 자동으로 iff를 택하지 않는다. 필요조건의 방향은 response→condition이며 충분조건과 다르므로 renderer/검증기는 두 방향을 혼동해서는 안 된다. 시제 및 수량자가 섞인 iff는 명시적 상관관계 규칙 없이는 EXT로 승격한다.

형식 의미를 채택할 때의 관측 상태: True, False, Unknown. AND는 하나라도 False면 False, 모두 True면 True, 나머지는 Unknown. OR는 하나라도 True면 True, 모두 False면 False, 나머지는 Unknown. NOT Unknown은 Unknown이다. 적용 조건 False는 해당 사례 NA, Unknown은 UNKNOWN으로 집계하고 자동 승인은 금지한다. 반대 조건이 데이터에 없다는 이유로 참이라고 판정하지 않는다.

### 5.4 파서 입력 예시와 검사할 사례

아래의 모든 ID와 술어는 예시로 만들었다. 실제 존재 여부·구체 구현은 확인하지 않았다.

~~~text
REQ R-A01: IF @SelfApprovalAttempt, THEN THE @ApprovalService SHALL @RejectAttempt.
REQ R-A02: THE @ApprovalService SHALL @NoMakerApproval.
REQ R-A03: WHEN @AdoptionRequested, THE @AdoptionService SHALL @CheckVersionedEvidence.
REQ R-S01: WHILE @UnderReview, THE @RevisionService SHALL @RejectRevisionMutation.
REQ R-F01: WHERE @AutoSyncFeature, THE @SyncService SHALL @ExposeSyncOutcome.
REQ R-C01: WHERE @AutoSyncFeature, WHILE @TaskExecuted, WHEN @CompletionRecorded, THE @SyncService SHALL @EnqueueSync.
~~~

~~~json
{
  "id": "R-A01",
  "version": "draft-1",
  "template": "X",
  "subject": "ApprovalService",
  "scope": "ApprovalAttemptDomain",
  "feature": null,
  "state": null,
  "event": "SelfApprovalAttempt",
  "conditionRelation": "sufficient",
  "response": "RejectAttempt",
  "originalUtterance": "U-example-1",
  "decisionRefs": [],
  "status": "needs_decision",
  "verification": "V-A01",
  "evidenceRefs": [],
  "glossaryVersion": "draft-1",
  "policyVersion": "draft-1"
}
~~~

SelfApprovalAttempt의 predicate는 approver(attempt) ∈ makers(target(attempt))이며, target은 immutable change revision을 가리킨다. RejectAttempt 응답 계약은 해당 요청의 결과가 REJECTED이고 승인 상태가 변경되지 않음을 요구한다. 후자 두 결과가 원자적으로 함께 성립해야 하는지 결정하거나 별도 요구로 분리한다. 같은 트랜잭션 종료 시점의 평가를 예로 들 수 있으나 실제 시간 규칙은 결정 대기다.

| 테스트 ID | 입력 상태/사건 | 기대 결과 또는 평가 |
|---|---|---|
| V-A01-pos | 변경 제작자와 승인 시도자의 정규 ID 동일 | 거부; 승인 생성 없음 |
| V-A01-neg | 서로 다른 승인자 | 이 요구만으로 승인 허가를 추론하지 않음; 다른 요구 적용 |
| V-A01-unk | makers 정보 없음 | UNKNOWN 및 채택 보류 |
| V-A01-alias | 표시 이름 다르나 정규 ID 동일 | 거부 |
| V-A01-version | 이전 버전 승인만 존재 | 최신 버전 승인 근거 아님 |
| V-S01-boundary | 검토 상태 진입 직전/직후 수정 시도 | 상태 시점 규칙에 따라 판정 |
| V-C01-duplicate | 같은 완료 사건 재전송 | 멱등 계약이 별도 채택되었다면 결과 중복 없음 |
| V-C01-race | 완료 기록과 상태 전이가 동시 | 선행조건 평가 시점 미결정 시 자동 승인 금지 |

### 5.5 그래프에 저장하는 구조

[제안] 기존 지식 그래프의 TBox(클래스/속성/제약), ABox(인스턴스), 목적별 named graph를 활용하되 구체 URI와 간선 이름은 새 제안이다. RDF 그래프의 타입·카디널리티 검증은 W3C SHACL Recommendation(2017)을, named graph와 경로 질의는 SPARQL 1.1 Recommendation(2013)을, 작성자·활동·생성 관계는 PROV-O Recommendation(2013)을 기반으로 할 수 있다. https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/prov-o/

~~~turtle
@prefix ex: <urn:example:re:> .
@prefix prov: <http://www.w3.org/ns/prov#> .

ex:reqA01v1 a ex:RequirementVersion ;
    ex:template ex:Unwanted ;
    ex:responsible ex:ApprovalService ;
    ex:condition ex:condA01 ;
    ex:response ex:rejectAttempt ;
    ex:fromUtterance ex:utterance1 ;
    ex:verifiedBy ex:caseA01 ;
    ex:status ex:NeedsDecision .

ex:condA01 a ex:UnwantedEventCondition ;
    ex:predicate ex:selfApprovalAttempt ;
    ex:definedIn ex:glossaryV1 ;
    ex:source ex:utterance1 .

ex:decision1 ex:addresses ex:reqA01v1 .
ex:reqA01v1 ex:refinedBy ex:designPiece1 .
ex:designPiece1 ex:implementedBy ex:codeRevision1 .
ex:caseA01 ex:executedAs ex:run1 .
ex:run1 ex:testedCode ex:codeRevision1 .
ex:codeRevision1 prov:wasGeneratedBy ex:changeActivity1 .
ex:changeActivity1 prov:wasAssociatedWith ex:makerAgent1 .
~~~

간선 방향을 고정한다. RequirementVersion은 원발화/판정/설계/테스트를 ID로 연결한다. 테스트 실행이 코드 버전과 일치하는지 별도로 확인한다. 예시는 연결 구조를 보여주는 가상의 데이터이며 결과 성공이나 실제 승인 노드를 허위로 채워 넣지 않는다.

권장 named graph: schema/shapes, glossary/version, requirement/baseline, decisions, design/baseline, code/index, tests/runs, review/adoption. 읽기 시 허용 그래프 집합과 기준 스냅샷을 지정한다. 서로 다른 revision의 경로를 우연히 이어 붙여 충족이라고 판정하지 않는다. 특정 graph의 존재와 권한은 EARS가 제공하지 않으므로 별도 관리한다.

### 5.6 SHACL과 SPARQL의 역할 분리

구조 검증 예시(전체 shapes가 아닌 핵심 일부):

~~~turtle
@prefix ex: <urn:example:re:> .
@prefix sh: <http://www.w3.org/ns/shacl#> .

ex:RequirementShape a sh:NodeShape ;
  sh:targetClass ex:RequirementVersion ;
  sh:property [
    sh:path ex:responsible ;
    sh:minCount 1 ; sh:maxCount 1 ;
    sh:class ex:ResponsibleSystem
  ] ;
  sh:property [
    sh:path ex:response ;
    sh:minCount 1 ; sh:maxCount 1 ;
    sh:class ex:ResponseSpec
  ] ;
  sh:property [
    sh:path ex:fromUtterance ;
    sh:minCount 1
  ] .
~~~

아래는 지정된 release의 버전 일치 추적 경로 누락을 찾는 SPARQL의 골격이다. 실제 형상관리 규칙에 맞추어 그래프명·버전·적용 요구 선택을 확정해야 한다.

~~~sparql
PREFIX ex: <urn:example:re:>
SELECT DISTINCT ?r WHERE {
  GRAPH ex:reqBaseline {
    ?r a ex:RequirementVersion ; ex:status ex:Adopted .
  }
  FILTER NOT EXISTS {
    GRAPH ex:designBaseline { ?r ex:refinedBy ?d . }
    GRAPH ex:codeIndex { ?d ex:implementedBy ?c . }
    GRAPH ex:testRuns {
      ?r ex:verifiedBy ?test .
      ?test ex:executedAs ?run .
      ?run ex:testedCode ?c ;
           ex:verdict ex:Passed ;
           ex:verifiesRequirementVersion ?r .
    }
  }
}
~~~

이 질의는 일치하는 경로가 없는 채택 요구를 검출하는 예시일 뿐, 경로 하나가 존재하면 모든 설계·코드·시험 의무를 충족한다는 뜻이 아니다. 설계 조각 및 검증 의무별 집합 포함 검사를 추가해야 한다. SHACL 데이터 그래프 준수는 의미적 진실·실현 가능성이나 테스트 성공과 별개다. 그래프가 공개하지 않은 사실의 부재를 참인 부정으로 취급하지 않는다. 출처: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/

## 6. 어떤 경우 기계적으로 채우고 어떤 경우 에스컬레이션하는가?

[제안] 약한 에이전트의 입력 UI는 슬롯 후보 선택, 근거 연결, 모르는 항목의 기록을 기본으로 한다. EARS-CTRL의 용어집 제약과 2024년 사용자 실험에서 관찰된 숙련 문제를 반영한다. https://doi.org/10.1007/978-3-319-57288-8_31 ; https://doi.org/10.1007/s00766-024-00427-0

| 코드 | 자동 검사 | 처리 |
|---|---|---|
| E01 | 원발화/근거 없음 | 요구 확정 금지, 출처 요청 |
| E02 | 책임 시스템/술어 ID 미해소 또는 동일 명칭 후보 다수 | 용어집 검색 후 기존 ID 후보 제공; 임의 새 용어 확정 금지 |
| E03 | WHEN에 상태, WHERE에 사건 등 타입 불일치 | 타입 오류; 후보 재분류 |
| E04 | ‘적절하게’, ‘빠르게’, ‘등’, ‘가능하면’ 같은 열린 의미 또는 임계값 없음 | 검증 가능한 측정 기준을 결정 대기에 등록 |
| E05 | 충분/필요/동치 해석에 따라 검증 결과가 달라짐 | 각각의 의미와 반례를 판정자에게 제공 |
| E06 | 조건 결합 괄호·양화 범위·시간 단위·선후 순서 미정 | AST 후보 작성 후 보류 |
| E07 | 조건 중첩과 양립 불가 응답 또는 필수 분기 미정 | 충돌 집합/반례 표시; 우선순위 결정 요청 |
| E08 | 수량자 도메인 미정, 예외 재시도/종료의 경계 없음, 확률/분포 요구 복잡 | EXT, 결정표/상태 머신/형식식으로 승격 |
| E09 | 출처는 알려졌으나 자료가 다른 버전 | 해당 요구 버전을 재검토하고 구 증거는 유지 |
| E10 | 생성자와 승인자 동일, 또는 신원/증거 미확정 | 차단. 감사 이벤트 기록 |
| E11 | 문장이 그럴듯하나 원발화의 의미가 사라지거나 새 의무가 추가됨 | 의미 차이 제시, 결정 대기 |
| E12 | 시험/실행 증거 없음 또는 현재 판정 대상과 revision 불일치 | 채택 금지, 해당 의무 재검증 |

정형 구문 적합, 논리 의미 합의, 검증 기준 준비, 실제 시험 결과, 사람의 최종 채택은 각각 별개 단계이다. 약한 에이전트가 자동 생성할 수 있는 것은 문장 후보, 이미 알려진 사실의 슬롯 배치, 누락 보고서, 시험 초안이다. 새로운 임계값·가드·권한·예외·부정 동치 등을 원발화에 없는 사실로 단정하면 안 된다. 유효한 의사결정 ID 또는 확인된 기존 계약을 찾지 못하면 needs_decision 상태로 남긴다.

### 6.1 사실 완전성의 계측

[제안] 기준으로 삼을 알려진 사실 F*(u)는 원발화 u, 확인된 용어·정책·형상, 사람의 결정에서 도출하고 사전 등록한다. 원발화에 없는 사실은 알려진 사실로 간주하지 않는다. S(u)는 제출 문장과 구조화 노드에 실제로 의미 보존되어 적힌 사실 집합이다. 동등성은 정규 ID, 술어 인자, 단위, 수량자, 조건, 시간, 버전의 일치를 포함하며 단순 문자열 매칭이 아니다.

$$
KnownFactCoverage(u)=\frac{|F^*(u)\cap S(u)|}{|F^*(u)|}
$$

$$
UnsupportedRate(u)=\frac{|S(u)\setminus F^*(u)|}{|S(u)|}
$$

F*와 S는 집합이고 |·|는 서로 다른 의미 사실의 개수이다. 비어 있는 분모는 NA로 보고한다. Unsupported는 사실이 거짓임을 뜻하지 않고 기준 출처로 아직 뒷받침하지 못함을 뜻한다. 의미적으로 모순되는 사실은 별도 표기한다. unknown으로 명시한 슬롯은 누락과 구분하되 채움 성공에 넣지 않는다. 요구 간 분해는 u별로 합집합으로 평가한다. 전체 완전성의 진실은 알려지지 않았으므로 이 지표는 알려진 사실의 커버리지에 한정한다.

검증 의무 집합 O(r)는 요구 r에 대해 적용 가능한 테스트/검토 의무로 사전 정의한다. 각 의무의 최신 버전이 채택된 시험 결과로 입증된 집합을 E(r)라고 하면,

$$
EvidenceCoverage(r)=\frac{|O(r)\cap E(r)|}{|O(r)|}
$$

경로 존재율은 분모를 요구 버전 수로 따로 정의하고, 조건이 맞아 실제 활성화된 사례 수와 미확정/비적용 수를 함께 기록한다. 구조적 EARS 적합률 100%는 KnownFactCoverage 100% 또는 EvidenceCoverage 100%와 같지 않다. 이 세 식은 신규 프로젝트 지표 제안이며 문헌에서 우리 시스템 대상으로 검증된 지표가 아니다. 개별 요구와 집합의 완전성 구분의 근거: https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 ; 지표의 맥락 의존성: https://doi.org/10.1007/s00766-024-00427-0

### 6.2 운영 파이프라인

~~~text
원발화(불변) -> 요구 후보 추출 -> EARS 패턴/슬롯 선택
 -> 용어집 ID·조건 AST·응답 술어·시간 규칙 해소
 -> 형식 검사/근거 검사/조건 중첩 및 충돌 검사
 -> 미결정 사항은 DecisionPending으로 (발화와 연결)
 -> 승인된 요구 버전 -> 설계 조각/체크리스트 생성
 -> 코드 변경 및 시험 실행/동기화 -> 추적 경로/형상/판정 확인
 -> 제작자와 분리된 검토 -> 사람의 최종 채택·기각·보류
~~~

문서 조각은 요구사항 ID·버전을 참조한다. 문장 재렌더링이 아닌 의미 변경은 새로운 버전과 영향받은 하류 증거의 재판정 사유를 만든다. 초안/검토/채택 상태의 독립성, 승인자 분리와 작업 단위 동기화는 사용자 문제 정의에서 온 로컬 설계 정책이다. EARS에서 증명된 효과라고 주장하지 않는다. 구조·출처 추적에 관련된 표준: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/sparql11-query/

## 7. 우리 팀에서 효과를 확인하는 실험 설계

[제안] 도입을 결정하되 효과는 별도의 실험으로 검증한다. 기존 채팅 발화와 당시 알려진 근거의 스냅샷을 고정하고 같은 발화마다 세 처리군을 비교한다.

- A: 현재 자유 자연어 작성 + 동일 수준의 용어집/근거 접근.
- B: EARS 문장 틀 + 동일 수준의 용어집/근거 접근.
- C: EARS + 타입 슬롯/조건 AST/시간/검증 의무/그래프 제약.
- 선택 D: 다른 템플릿(MASTeR 등) + 동일 조건. 해당 표기의 실제 구현 능력과 문법을 확보한 경우에만 비교.

모델, 문맥, 도구, 시간/토큰 예산을 고정한다. 여러 모델을 평가할 때 모델별 층화를 하며, 같은 원발화의 출력들로 평가자에게 무작위 순서의 쌍대 비교를 제공한다. 평가자는 제작자와 분리하고 스타일 가림이 가능한 평가에서는 포맷 정보 대신 구조화한 의미를 제시한다. 사전에 고정된 알려진 사실과 예외/시간 반례를 사용하고, 사람이 판정한 원의미 손실·허위 추가·실제 검증 가능성을 일차 지표로 삼는다. 발생하지 않은 사건은 활성화 테스트에서 별도 커버리지로 관리한다.

결함 유형 k에 대한 발화 i와 방법 m의 결함 수 d_ikm를 계산한다. n은 평가 발화 수, i는 쌍의 인덱스.

$$
\bar D_{km}=\frac{1}{n}\sum_{i=1}^n d_{ikm},\qquad
\Delta_k(B,A)=\frac{1}{n}\sum_{i=1}^n(d_{ikB}-d_{ikA})
$$

단위는 결함/원발화이다. B vs A는 템플릿 자체의 기여, C vs B는 기계 의미/검증 계층의 추가 기여를 비교한다. 단일 발화에서 생긴 여러 원자 요구를 독립 표본으로 세지 않는다. 원의미 보존율·사실 커버리지·지원되지 않는 추가 비율·검증 의무 커버리지·문장/발화·요구서 작성 시간·사람 검토 시간·실패 검출 수·unknown 수를 함께 보고한다. 원문과 재작성 문장이 다르게 분해된다는 비교 연구의 문제를 반영했다. 정량 비교 근거: https://doi.org/10.1007/s00766-024-00427-0 ; 해석 과제 설계 근거: https://arxiv.org/abs/2109.02063

[제안] 수락 기준은 연구 전에 사람의 판정 계약으로 고정한다. 예시 우선순위: 심각한 원의미 손실/권한 위반이 늘어나지 않고, 같은 예산에서 알려진 사실/검증 의무 커버리지가 개선되는가. 유효 표본 수·허용 마진·목표 효과·운영 SLA의 실제 값: not found(우리 팀의 기준판과 판단 필요). 출판 연구의 99% 또는 30% 숫자를 우리 수락 기준으로 복제하지 않는다.

## 8. 원문 확인 목록 및 자료의 접근성

| ID | 저자/기관·연도·출처 | 직접 확인 자료 및 URL |
|---|---|---|
| P01 | Mavin, Wilkinson, Harwood, Novak (2009), IEEE RE, 317–322 | Manchester 서지 https://research.manchester.ac.uk/en/publications/easy-approach-to-requirements-syntax-ears/ ; DOI https://doi.org/10.1109/RE.2009.9 ; 저자 공개 PDF https://www.researchgate.net/profile/Alistair_Mavin/publication/224079416_Easy_approach_to_requirements_syntax_EARS/links/568ce3bf08aeb488ea311990/Easy-approach-to-requirements-syntax-EARS.pdf |
| P02 | Mavin, Wilkinson (2010), IEEE RE, 277–282 | https://doi.org/10.1109/RE.2010.39 ; 저자 공개 원문 https://www.researchgate.net/publication/224195362_Big_Ears_The_Return_of_Easy_Approach_to_Requirements_Engineering |
| P03 | Mavin, Wilkinson, Gregory, Uusitalo (2016), IEEE RE, 276–282 | https://doi.org/10.1109/RE.2016.38 ; https://www.researchgate.net/publication/308970788_Listens_Learned_8_Lessons_Learned_Applying_EARS |
| P04 | Mavin, Wilkinson (2019), IEEE Software 36(5), 10–14 | https://doi.org/10.1109/MS.2019.2921164 ; https://www.researchgate.net/publication/335535918_Ten_Years_of_EARS |
| P05 | Fischbach, Frattini, Mendez, Unterkalmsteiner, Femmer, Vogelsang (2021), PROFES, 85–102 | https://arxiv.org/abs/2109.02063 ; https://arxiv.org/pdf/2109.02063 ; https://doi.org/10.1007/978-3-030-91452-3_6 |
| P06 | Großer, Ahmadian, Rukavitsyna, Ramadan, Jürjens (2024), Requirements Engineering 29, 481–522 | https://link.springer.com/article/10.1007/s00766-024-00427-0 ; 재현 자료 https://github.com/k-grosser/Evaluation-of-templates-for-requirements-documentation |
| P07 | Lúcio, Rahman, Cheng, Mavin (2017), NFM, 427–434 | https://doi.org/10.1007/978-3-319-57288-8_31 ; https://www.researchgate.net/publication/316972696_Just_Formal_Enough_Automated_Analysis_of_EARS_Requirements |
| P08 | Giannakopoulou, Pressburger, Mavridou, Rhein, Schumann, Shi (2020), NFM/NASA NTRS | https://ntrs.nasa.gov/api/citations/20200001989/downloads/20200001989.pdf ; https://software.nasa.gov/software/ARC-18066-1 |
| P09 | Dwyer, Avrunin, Corbett (1999), ICSE, 411–420 | https://doi.org/10.1145/302405.302672 ; https://www.cs.colostate.edu/~france/CS614/Readings/Readings2011/PropPatterns2p411-dwyer.pdf |
| P10 | Salari, Enoiu, Afzal, Seceleanu (2025), SN Computer Science 6, 314 | https://link.springer.com/article/10.1007/s42979-025-03843-3 |
| G01 | INCOSE RWG (2023), Guide to Writing Requirements v4 | https://portal.incose.org/Web/iCore/Store/StoreLayouts/Item_Detail.aspx?Category=EBOOKS&iProductCode=GUIDEWRITEREQ ; 공식 7쪽 요약 https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 |
| G02 | Alistair Mavin, 공식 안내, 게시 연도 not found | https://alistairmavin.com/ears/ |
| S01 | W3C RDF Data Shapes Working Group (2017), SHACL | https://www.w3.org/TR/shacl/ |
| S02 | W3C (2013), SPARQL 1.1 Query Language | https://www.w3.org/TR/sparql11-query/ |
| S03 | W3C (2013), PROV-O | https://www.w3.org/TR/prov-o/ |

공개 비교 데이터가 있는 P06을 우리 재현 실험의 출발점으로 추천한다. 이 보고서에서는 해당 저장소의 데이터 자체를 재분석하거나 논문 원시 데이터를 다시 계수하지 않았다. 제안 EBNF/AST/SHACL/SPARQL도 실행 테스트를 하지 않았으므로 구현된 기능이라고 판정하지 않는다. 개발팀 실제 버전·권한·SLA가 확인되지 않은 만큼 예시는 모두 설계 후보로 유지한다.

## 9. 최종 권고 및 출처 연결표

| 우리 사례에 바꿀 것 | 구체 권고 / 채택 수준 | 근거 URL |
|---|---|---|
| 발화가 곧 요구로 취급됨 | 원발화 보존 → 필요/요구/결정 분리 → EARS 후보와 합의된 버전; 조건부 채택 | https://doi.org/10.1109/RE.2009.9 ; https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 |
| 문장마다 조건 위치가 달라 파싱이 어려움 | 기본 5형+복합형을 정규 렌더링, 입력은 타입 있는 슬롯 | https://alistairmavin.com/ears/ ; https://doi.org/10.1109/RE.2010.39 |
| 조건문 의미를 추측 | 충분/필요/동치와 시점, 종료 및 예외를 명시; 불명확하면 보류 | https://arxiv.org/abs/2109.02063 ; https://doi.org/10.1145/302405.302672 ; https://ntrs.nasa.gov/api/citations/20200001989/downloads/20200001989.pdf |
| 정상 경로만 문서화 | IF-THEN 예외, 실패/복구/금지에 대한 별도 요구, 조합 조건 검사 | https://doi.org/10.1109/RE.2009.9 ; https://doi.org/10.1109/MS.2019.2921164 |
| 겹치는 조건이 충돌 | 가드·응답 AST, 결정표 및 SAT/실현 가능성 검토 | https://doi.org/10.1007/978-3-319-57288-8_31 ; https://doi.org/10.1145/302405.302672 |
| 용어가 제각각 | 용어집의 정규 ID·타입·단위로 슬롯 후보 제한 | https://doi.org/10.1007/978-3-319-57288-8_31 ; https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf?sfvrsn=73644bc7_2 |
| 문장의 짧음이나 길이를 품질로 간주 | 알려진 사실 커버리지와 허위 추가·증거 커버리지 별도 계측 | https://doi.org/10.1109/RE.2009.9 ; https://doi.org/10.1007/s00766-024-00427-0 |
| 설계와 코드가 따로 움직임 | 버전 고정된 그래프 경로 및 시험 대상 형상 검증; EARS 단독 효과는 not found | https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/shacl/ |
| 제작자가 자기 승인 | 출처·행위자 ID를 저장하고 동일 제작 주체 승인 금지를 별도 정책으로 강제 | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ |
| 약한 에이전트가 빈칸을 지어냄 | 기존 ID 후보, 근거 첨부, unknown/결정 대기, 검토 피드백으로 제한 | https://doi.org/10.1007/978-3-319-57288-8_31 ; https://doi.org/10.1007/s00766-024-00427-0 ; https://doi.org/10.1109/MS.2019.2921164 |
| 템플릿 적용을 성공으로 간주 | 동일 원발화 쌍대 비교, 독립 판정, 실제 검증 결과와 의미 보존을 일차 지표로 사용 | https://doi.org/10.1007/s00766-024-00427-0 ; https://doi.org/10.1007/s42979-025-03843-3 |
| 복잡한 행동을 EARS 한 문장에 억지로 삽입 | EXT로 승격해 모델/시간 논리/결정표를 정본으로 연결 | https://doi.org/10.1007/s00766-024-00427-0 ; https://ntrs.nasa.gov/api/citations/20200001989/downloads/20200001989.pdf ; https://doi.org/10.1145/302405.302672 |
