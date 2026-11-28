---
id: X056-webgpt-adjacent
question_id: X056
domain: knowledge-retrieval
source: webgpt-adjacent
title: 온톨로지 정렬의 논리 충돌과 버전
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #33 — 서로 다른 산업의 용어를 연결할 때 비슷한 뜻을 완전한 동치로 바꾸어 잘못된 추론을 만들지 않도록 해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X056 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X056 심화 연구 — 의료 용어 변환, 경제통계 개정, 선택적 위험 통제 및 제약 최적화에서 배우는 제조 온톨로지 정렬

조사 기준일: 2026-11-29 (KST). 질문은 독립적으로 큐레이션된 제조 온톨로지 사이에 근사 대응이나 폐기된 매핑을 거짓 논리 동치로 만들지 않으면서, 한영 연구 자료집과 시뮬레이션 결정 그래프를 연결하는 방법이다.

선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X056/webgpt.md (GitHub에서 읽은 blob SHA 657c69350778a59704932ea3a3b30a3935655250). 선행 보고서에는 OWL/SKOS, SSSOM, OAEI 2025 상세 비교, 검색·근거 정답지와 충돌 검증이 이미 있다. 이 보고서는 이를 다시 전개하는 일반 조사가 아니라, 다른 산업의 실제 통합 운영 방식과 2021~2026년 연구에서 **기존 설계를 무엇으로 변경할 것인지**에 집중한다. 다만 질문이 명시한 두 seed URL과 비교에 필수인 OAEI 결과 일부는 재확인했다. Deep Research 도구는 사용하지 않았다.

가정: A/B의 원본 온톨로지와 버전은 독립적으로 관리된다. 제조 데이터는 일부 OWL 2 DL, 일부 검색·측정·조건부 규칙 그래프라고 가정한다. 실제 숨겨둔 두 제조 온톨로지, 실무자 독립 정답지, 측정 근거는 이번 요청에서 제공되지 않았다. 따라서 아래 실제 실행값은 별도로 만든 합성 보류 버전의 제한된 클래스 논리 시험이며, 제품이나 전체 OWL 2 DL의 실증 성능이 아니다. 'not found'는 이번 조사에서 접근 가능한 확인 근거를 찾지 못했음을 의미한다. 설계 추천과 수학적 예시는 외부에서 보고된 실측치가 아니다.

## 0. 결론: 동치 매핑 시스템을 '번역 서비스 + 릴리스 심사 + 안전 모니터'로 바꾼다

새롭게 추가할 핵심은 세 가지다. 첫째, 의료 시스템처럼 매핑을 특정 업무 용도의 방향 있는 변환으로 계약화한다. 둘째, 경제통계처럼 분류 변경 전후를 병행 보존하고 과거 자료 재분류를 원본의 수정과 분리한다. 셋째, 머신러닝의 신뢰도 점수와 승인 위험을 구별하고, 개별 점수순 승격 대신 전체 후보 집합의 충돌을 제약으로 제거한다.

| 이웃 분야 | 확인한 접근 | 제조 연구 자료집에 추가할 것 | 전이할 수 없는 주장 |
|---|---|---|---|
| 의료 정보 교환, 2023 HL7 FHIR R5 | 문맥에 따른 방향 있는 코드 변환, 추가 조건, 명시적 미대응 | scope가 명시된 translate API; conditional/NIL/unknown 구별 | 의료 코드 변환의 equivalent를 OWL 전역 동치로 복사 |
| 관찰 의료 데이터, 2024 OHDSI | 공통 분석 용어와 원본 코드, 독립적인 용어·관계 생애주기 | 원본 결정 당시 버전 및 표준화 결과 동시 보존 | 중앙 표준이 모든 원본 이론을 대체 |
| 경제통계, 2023~25 Eurostat | 분류 개정 대응표, 과거 재분류, 일정 기간 이중 분류 | 구판 조회와 현행 기준 재해석을 분리 | 분류 대응표를 동일 클래스의 증명으로 사용 |
| 데이터 통합, 2021 Valentine·2025 Magneto | 후보 랭킹과 재순위화, 도메인 정답지 | 검색 후보 recall과 논리 매핑 precision을 독립 측정 | 스키마 열 대응이나 MRR을 OWL 안전성으로 해석 |
| 통계·ML, 2024 CRC·2025 LTT | 유한 표본 위험 관리 | 승인 집합의 위험 상한, 보류 및 drift 재검정 | 미래의 모든 매핑이 무오류라는 보장 |
| 안전 제어, 2024 NASA RTA | 복잡한 제안부와 신뢰되는 감독·대체 기능 분리 | 후보 생성기와 독립된 fail-closed 승인부 | 항공 안전 인증을 온톨로지 인증으로 전용 |
| 최적화 | 충돌집합을 제약으로 하여 안전한 부분집합 탐색 | 최소 충돌 이유와 탈락 후보 원장, 비공허한 승인 | 목적함수가 높으면 의미가 참이라는 주장 |
| 보안·시설 온톨로지, OAEI 2026 DISO | 불완전 참조, 원본/수리 참조 분리, NIL 포함 평가 | 정답 미확인과 실제 오답을 분리, 교차 타입 hard negative | 고정 후보 순위 성적이 제조 전체 정렬 성적 |
| 정보검색·팩트체크, 2023 MIRACL·AVeriTeC·ALCE | 언어별 사람 판정, 증거 시점 및 인용 지원 검사 | query–document와 claim–evidence 분리, 시간 누수 금지 | 관련 문서나 출처 URL 존재가 동치 근거임 |

위 표의 외부 근거: https://www.hl7.org/fhir/R5/conceptmap.html ; https://doi.org/10.1093/jamia/ocad247 ; https://ec.europa.eu/eurostat/web/nace/backcasting ; https://doi.org/10.1109/ICDE51399.2021.00047 ; https://doi.org/10.14778/3742728.3742757 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://www.gsb.stanford.edu/faculty-research/publications/learn-then-test-calibrating-predictive-algorithms-achieve-risk ; https://ntrs.nasa.gov/citations/20240007986 ; https://developers.google.com/optimization/cp/cp_solver ; https://diso.oaei-ml.org/evaluation/ ; https://aclanthology.org/2023.tacl-1.63/ ; https://papers.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html ; https://aclanthology.org/2023.emnlp-main.398/

## 1. 의료 분야: 용어 매핑은 원본 이론의 동일성이 아니라 사용 목적이 붙은 계약이다

### 1.1 HL7 FHIR Release 5 ConceptMap (2023)

HL7 International, FHIR R5 v5.0.0, 2023, Terminology Infrastructure. R5의 ConceptMap은 코드 체계나 클래스 모델의 개념 사이에 방향 있는 대응을 표현한다. 역방향을 항상 유효하다고 가정하지 않으며, 동일한 코드 쌍도 통계분석과 청구라는 서로 다른 업무에 적합한 대응이 다를 수 있다는 예를 명세에서 제시한다. R5는 R4의 equivalence 필드를 relationship으로 개편하고 sourceScope/targetScope, noMap, 추가 관계 속성 등의 표현을 제공한다. 출처: https://www.hl7.org/fhir/R5/conceptmap.html ; https://www.hl7.org/fhir/R5/conceptmap-definitions.html

| FHIR R5 개념 | 제조용 로컬 인터페이스에 적용할 의미 | 논리 병합 규칙 |
|---|---|---|
| sourceScope / targetScope | 질의 목적·허용 원본 영역·대상 영역 | scope 없는 전역 변환 금지 |
| relationship | equivalent, source-is-narrower-than-target, source-is-broader-than-target, related-to, not-related-to | 매핑 술어와 방향 보존; 그대로 OWL 공리 변환하지 않음 |
| dependsOn | 다른 속성의 값이 맞을 때에만 사용 가능한 대응 | 전제가 unknown이면 보류 |
| product | 변환과 함께 필요한 결과 값 | 추가 결과와 논리 동치 분리 |
| noMap | 해당 소스의 명시적인 미대응 기록 | 검색 실패·미평가·미대응을 구별 |
| conceptMapVersion | 특정 매핑 릴리스 지정 | 과거 결정의 replay에 버전 고정 |
| $translate | 해당 map 및 context에서 번역을 질의 | 출력의 relationship과 조건 검사 |

출처: https://www.hl7.org/fhir/R5/conceptmap.html ; https://hl7.org/fhir/R5/conceptmap-operation-translate.html ; https://www.hl7.org/fhir/R5/conceptmap-definitions.html . R5 $translate는 허용된 대응 여부와 후보를 돌려주며 제외된 관계도 결과에 들어갈 수 있으므로 각 결과의 관계를 해석해야 한다. 범위를 지정하지 않는 변환은 위험할 수 있다는 설명도 있다. 제조 시스템에서는 FHIR 자체를 설치할 필요가 없고, 이 API 계약을 모방하는 것이 목적이다.

**권장 계약 (본 보고서의 설계 제안)**: 클래스 또는 관계의 매핑을 다음의 레코드로 호출한다.

$$
m=(s,t,r,k_s,k_t,v_s,v_t,v_m,\phi,u,J,p,z)
$$

- s,t: 원본 식별자 IRI; k_s,k_t: 클래스·개체·객체속성·데이터속성·규칙·용어집 노드의 타입.
- r: 주어에서 목적어 방향의 매핑 술어; v_s,v_t,v_m: 양 끝 및 매핑 세트 버전.
- φ: 적용 전제(논리식), u: 목적(scope: retrieval, replay, reporting, inference 등), J: 근거·검토·출처 계보의 식별자 집합.
- p: 해당 관계가 정확할 보정된 확률(무차원 0~1, 없으면 unknown), z: 승인/보류/거절/폐기 등 판정 상태.
- 실제 artifact hash와 ontology IRI, 양 끝 정의·domain/range·단위·인자 역할은 m이 참조하는 불변 manifest에 함께 보관한다.

세 값 논리의 적용 가능성 함수는 아래처럼 정의한다. True/False/Unknown은 확률이 아니며, 전제가 확인되지 않는 경우를 False와 구별한다.

$$
a_m(c,v)=\begin{cases}
1 & v\text{ 일치, 범위 적합, }\phi(c)=\mathrm{True}\\
0 & v\text{ 불일치 또는 범위 밖 또는 }\phi(c)=\mathrm{False}\\
? & \phi(c)\text{ 판단에 필요한 자료가 없음}
\end{cases}
$$

c는 질의의 단위, 재료, 가동 상태, 장치 범위, 시점 등 맥락이다. a=1이라도 r이 검색용 근사이면 검색에만 허용한다. 전역 동치 공리는 모든 허용 해석에 대해 관계가 성립해야 하므로, 조건부 대응에서 a=1이라는 이유로 OWL 공리를 생성하지 않는다. OWL 의미 근거: https://www.w3.org/TR/owl2-direct-semantics/ . 설계 근거: https://www.hl7.org/fhir/R5/conceptmap.html

### 1.2 SNOMED CT → ICD-10: 하나의 개념이 여러 조건부 코드를 요구할 수 있다

SNOMED International 공식 map specification은 소스 개념과 최대 하나의 ICD-10 목표 코드에 대한 각 기록에 mapGroup, mapPriority, mapCategoryId, mapRule, mapAdvice, mapTarget을 둔다. 전체 map은 SNOMED CT에서 통계적 분류 코드로 향하는 대응이다. 출처: https://docs.snomed.org/snomed-ct-specifications/snomed-ct-to-icd-10-map-specification/map-structure/4-map-data-sets ; https://www.snomed.org/maps

전이할 구조는 그룹과 우선순위다. 하나의 조건부 제조 표현이 여러 보고 코드 또는 측정 정의를 필요로 할 때, 그룹별 후보 조건을 검사한 후 해당 그룹의 결과를 조합한다. 우선순위는 이미 검토된 변환 규칙의 순서이지, 개념 유사도 점수나 논리 증명 순서가 아니다. 그룹을 하나의 전역 equivalence로 압축하지 않는다.

합성 예시: '냉각 후 검사 완료'를 단일 상태로 보관하는 A 공정 온톨로지와, B의 '냉각 완료' 이벤트 및 '검사 판정 완료' 이벤트 사이에는 두 상태를 함께 요구하는 조건이 있을 수 있다. 물류판의 '도착'을 항만 진입·도크 접안·하역 완료 중 어떤 이벤트로 변환할지도 평가 목적에 따라 달라진다. A가 B의 특정 코드와 어느 상황에서 일치하는지는 실제 운영 정의가 제공되어야 판정할 수 있다. 이 예시는 의료 규격을 제조에 적용한 설계 사고 실험이지, 위 표준이 제조 정의를 규정한 것이 아니다. 근거: https://www.snomed.org/maps ; https://www.hl7.org/fhir/R5/conceptmap.html

SNOMED 데이터의 실제 다운로드·재배포에는 라이선스 조건이 있으며 공식 문서와 공개 map 안내가 있다고 해서 모든 릴리스 파일을 자유 재배포할 수 있는 것은 아니다. 제조 프로젝트가 해당 용어 자체를 들여올 이유는 없다. 한영 제조 조건부 매핑에서 이 방식의 실제 오류 감소율: not found.

### 1.3 OHDSI/OMOP: 원본 데이터와 공통 분석 표준을 함께 유지

Reich, Ostropolets, Ryan, Rijnbeek, Schuemie, Davydov, Dymshyts, Hripcsak (2024), OHDSI Standardized Vocabularies—a large-scale centralized reference ontology for international data harmonization, Journal of the American Medical Informatics Association, 31(3), 583–590. 저자들은 논문 시점에 34개국의 331개 이상 데이터 소스, 21억 환자 기록을 언급하며 공통 데이터 모델을 위한 중앙 참조 온톨로지를 기술했다. 이 수치는 당시 네트워크의 규모이고 매핑 정밀도가 아니다. 출처: https://doi.org/10.1093/jamia/ocad247 ; https://pubmed.ncbi.nlm.nih.gov/38175665/

OHDSI의 관계 표에는 방향 있는 Maps to와 Mapped from 등의 관계, 유효 시작/종료일, 무효 사유가 있다. 개념과 관계의 생애주기를 별도로 관리한다. 공식 문서에서 비활성 관계가 배포본에 포함되지 않는 경우가 있음도 확인했다. 따라서 프로젝트에서는 활성 매핑만 다운로드하는 운영과 별개로 과거 판정의 자체 archive를 보존해야 한다. 출처: https://ohdsi.org/web/wiki/documentation%3Acdm%3Asingle-page ; https://ohdsi.github.io/TheBookOfOhdsi/StandardizedVocabularies.html ; https://ohdsi.github.io/BookOfOhdsi-2ndEdition/representation/vocabularies.html (2판 온라인 초안이라는 표시가 있으므로 보조 근거이며 1판·논문·CDM 문서를 우선한다).

특히 SSSOM 자체의 1.0 공식 문서에 OMOP 매핑을 SSSOM으로 점진적으로 풍부하게 만드는 튜토리얼이 있다. 이것은 두 기술이 경쟁 방식이 아니라 기존 운영 대응표에 메타데이터를 추가하는 방식으로 함께 쓰일 수 있다는 직접적인 연결점이다. 출처: https://mapping-commons.github.io/sssom/1.0/tutorials/omop-mappings/ ; https://doi.org/10.1093/database/baac035

**전이할 데이터 계약**: 원본 소스 값, 표준 보고용 값, 양쪽 버전, 사용한 매핑 버전, 적용 일자, 검토자 및 원문 근거를 한 레코드로 연결한다. 단, Maps to는 정규화 작업의 방향이지 두 개체/클래스의 외연 동일성이 아니다. 원본 소유 부서의 TBox/RBox/ABox를 중앙 표준으로 덮어쓰지 않는다.

## 2. 경제통계: 버전 차이를 제거하지 말고 두 버전을 연결한다

### 2.1 Eurostat NACE Rev. 2 → Rev. 2.1

Eurostat, 2023-02-10 공식 발표 및 2025년 적용 일정: NACE Rev. 2.1은 경제 활동의 새 분류 항목과 기존 항목의 변경을 포함하고, 과거 통계와 비교하기 위해 개정 전후 대응표를 제공한다. 실제 통계 전환 일정은 Commission Delegated Regulation 2023/137 및 부문별 시행 규정에 따른다. 출처: https://ec.europa.eu/eurostat/web/products-eurostat-news/w/wdn-20230210-1 ; https://ec.europa.eu/eurostat/web/nace/transition ; https://ec.europa.eu/eurostat/web/nace/correspondence-tables

Eurostat의 Backcasting 안내 및 2025년 7월 24일 매뉴얼은 옛 분류로 이미 발표된 시계열과 새 분류로 재구성된 시계열의 일관성을 중시한다. 재분류 기법을 위해 적어도 한 기준 연도에 구분류와 신분류로 사업체 등록부를 이중 코딩할 필요를 설명한다. 출처: https://ec.europa.eu/eurostat/web/nace/backcasting

미국 노동통계국도 2022 NAICS로의 CES 산업계열 전환을 별도로 설명하고 미국 Census Bureau의 2022↔2017 대응표를 안내한다. 출처: https://www.bls.gov/ces/naics/naics-2022.htm ; https://www.census.gov/topics/employment/industry-occupation/guidance/code-lists.html ; https://www.bls.gov/ces/naics/

**전이할 아이디어**: 구판 결정 그래프의 as-was와 현행 기준으로 변환한 as-now를 같은 질의 결과로 합치지 말고 두 보기로 제공한다. 구판 class와 현행 class가 이름을 공유해도 의미가 분리·통합·변경되었으면 별도의 migration crosswalk를 사용한다. 변경한 매핑은 valid time과 기록 time을 따로 갖게 한다. 이는 위 경제통계 운영에서 유도한 프로젝트 제안이다.

### 2.2 정량 교차표와 논리 술어를 분리

이중 코딩한 동일 관측 단위 h의 이전 분류를 i(h), 새로운 분류를 j(h)라 하자. 아래는 경제통계 교차분류 개념을 제조 지표 변환에 옮긴 수학적 예시다. Eurostat이 모든 부문에서 반드시 이 단순 비율을 사용하는 것으로 해석하지 않는다.

$$
N_{ij}=\sum_{h=1}^{H}\mathbf{1}[i(h)=i, j(h)=j],\qquad
W_{ij}=\frac{N_{ij}}{\sum_j N_{ij}}
$$

H: 두 기준으로 코딩된 관측 단위 수(개), N_ij: 두 분류가 동시에 지정된 수(개), W_ij: 이전 분류 i에 속한 관측 단위가 새 분류 j로 이동한 조건부 경험 비율(무차원). 분모 0이면 unknown. 이전 분류가 서로 배타적이고 새 분류가 완전한 배타 분할인 경우에만 행의 합이 1이다.

$$
\hat y'_j=\sum_i y_i W_{ij},\qquad \sum_j \hat y'_j=\sum_i y_i
$$

y_i: 이전 분류의 가산 가능한 양(예: 작업 건수, kg, 동일 정의의 비용 단위). y'_j: 추정된 새 분류 양, 동일 단위. 질량 보존식은 행합이 1일 때의 대수적 결과다. 건수로 산정한 W를 질량/원가에 곧바로 적용하려면 추가 가정이 필요하다. 시점·표본·지역이 달라 이동 비율이 변하면 W를 재추정해야 한다. **W_ij=1을 관측했다고 해서 클래스가 논리적으로 동치라는 것은 아니다.**

예를 들어 합성 관측 100건이 옛 설비 대기 코드에 있고 60건은 새 무부하 대기, 40건은 새 정비 대기로 이중 분류되었다면, 비율은 0.6/0.4다. 전체 100건의 집계는 재분배할 수 있지만 두 신규 클래스와 옛 클래스를 전역 동치로 하면 서로 다른 상태가 동일해진다. 이 100/60/40은 설명을 위해 만든 숫자이며 현장 데이터가 아니다. 근거: https://ec.europa.eu/eurostat/web/nace/correspondence-tables ; https://ec.europa.eu/eurostat/web/nace/backcasting ; https://www.w3.org/TR/owl2-direct-semantics/

공장·물류·물리 엔진에서 정의가 달라진 KPI 및 상태의 실제 이중 코딩 표본 및 W의 추정 정확도: not found. 제조 현장에서는 측정 단위, 생산량 가중치, 이벤트 중복, 시점 등도 함께 판정해야 한다.

## 3. 데이터 통합·머신러닝: 후보 생성과 관계 판정을 별도 최적화

### 3.1 통계적 엔티티 연결과 분류 체계 정렬의 차이

Binette & Steorts (2022), (Almost) all of entity resolution, Science Advances 8(12), eabi8021. 여러 출처에서 동일 대상을 연결하는 확률적·베이지안 방법을 통계, 컴퓨터과학, 경제학, 공식 통계 등 여러 분야에 걸쳐 검토했다. 출처: https://doi.org/10.1126/sciadv.abi8021 ; https://pubmed.ncbi.nlm.nih.gov/35333582/

기본적인 확률적 연결 관점에서 비교특징 g(예: 명칭, 생산단위, 설비 번호, 시간, 공정 역할)의 증거 강도를 likelihood ratio로 표현할 수 있다. 아래는 Bayes 정리로 쓴 설계식이지 해당 리뷰의 신규 정량 결과가 아니다.

$$
\ell(g)=\log\frac{P(g\mid M)}{P(g\mid\neg M)},\qquad
\operatorname{logit}P(M\mid g)=\log\frac{\pi}{1-\pi}+\ell(g)
$$

M은 지정한 관계가 맞는 사건, π는 후보 집합 안의 사전확률, g는 관측 특징, 모든 확률과 로그비는 무차원. 만약 특징이 조건부 독립이라면 로그비를 특징별 합으로 분해할 수 있으나 실제 라벨·번역·임베딩은 같은 텍스트에 의존하기 쉬우므로 독립 가정을 검증하지 않고 곱하지 않는다.

ABox의 동일 설비 인스턴스 연결에는 해당 관점이 직접 유용하다. 하지만 TBox/RBox는 동일한 개체를 찾는 것보다 일반적인 외연과 관계 조건을 판단해야 한다. 클래스 병합에 엔티티 중복제거의 추이적 클러스터를 무비판적으로 적용하면, 부분적으로 비슷한 클래스들을 모두 동치로 묶을 수 있다. 분류 모델의 확률은 후보 우선순위에만 사용하고, 공리의 해석은 OWL의 결정적인 의미를 유지한다. 근거: https://doi.org/10.1126/sciadv.abi8021 ; https://www.w3.org/TR/owl2-direct-semantics/

### 3.2 Valentine (2021)과 Magneto (2025): 검색 후보 생성과 검토 단계를 나눈다

Koutras, Siachamis, Ionescu, Psarakis, Brons, Fragkoulis, Lofi, Bonifati, Katsifodimos (2021), Valentine: Evaluating Matching Techniques for Dataset Discovery, IEEE ICDE 2021, 468–479. 표 데이터의 스키마 매칭을 데이터 발견을 위한 랭킹 문제로 평가하고 공개 실험 도구 및 시나리오를 제안했다. 출처: https://doi.org/10.1109/ICDE51399.2021.00047 ; https://arxiv.org/abs/2010.07386

Liu, Pena, Santos, Wu, Freire (2025), Magneto: Combining Small and Large Language Models for Schema Matching, PVLDB 18(8), 2681–2694. 작은 모델의 후보 검색 후 큰 모델의 재순위화라는 구조를 제시하고 전문가와 구성한 생의학 스키마 벤치마크를 포함했다. 논문에서 환자 나이 열이 진단 시점 나이 등 여러 그럴듯한 의미를 가질 수 있음을 예시한다. 출처: https://doi.org/10.14778/3742728.3742757 ; https://www.vldb.org/pvldb/vol18/p2681-freire.pdf (1쪽 본문 및 표 참조). 공개 구현: https://github.com/VIDA-NYU/magneto-matcher

논문 Table 4의 동일 방법(Magneto-zs-bp, S_repeat, Priority sampling)에서 보고된 서로 다른 데이터셋 MRR은 GDC 0.591±0.094, ChEMBL 0.900±0.103, OpenData 0.847±0.200, TPC-DI 0.948±0.082다. ± 수치는 원표에 보고된 변동 표기를 그대로 사용했으며 본 보고서가 신뢰구간으로 환산하지 않았다. 비교 대상은 스키마 후보 랭킹이지 클래스/속성 논리 정렬이 아니다. 출처: https://www.vldb.org/pvldb/vol18/p2681-freire.pdf (Table 4, p.2690).

Hertling & Paulheim (2023), OLaLa: Ontology Matching with Large Language Models, K-CAP 2023. 공개 LLM 기반 zero/few-shot 후보 판단과 프롬프트 실험을 OAEI에 적용했다. 제한된 예시를 이용해 일부 설정에서 감독학습 매처에 견줄 성능을 보였다는 연구이지만, 불충족 클래스 0 또는 조건·버전 안전성이 보장된다는 의미가 아니다. 출처: https://doi.org/10.1145/3587259.3627571 ; https://arxiv.org/abs/2311.03837

이들 연구에서 가져올 단계별 계약은 아래와 같다.

| 단계 | 평가 단위 | 모델 출력 | 오류 처리 |
|---|---|---|---|
| 1. 후보 검색 | source × relation × target version | 후보 Top-k, 원시 similarity | 후보 없는 것과 확정 NIL 구분 |
| 2. 재순위화 | 클래스/속성/개체별 후보 | 정의·예시·domain/range·한영 설명을 비교한 score | 근거 없는 설명은 보류 |
| 3. 술어 분류 | 양방향 정의와 조건 | EQ/SUB/SUP/OVERLAP/DISJOINT/INVERSE/OTHER/NIL/UNKNOWN 등 타입에 맞는 집합 | inverse와 EQ 등 혼동 추적 |
| 4. 검토 | 버전과 scope를 포함한 대응 | 근거 조각과 검토자 판정 | 추후 판정과 기존 판정 이력 분리 |
| 5. 제약 검사 | 전체 승인 후보 부분집합 | 신규 불충족·의도 밖 함의·출처 누락 | hard gate 실패, 현행 유지 |
| 6. 발행 | 불변 승인 매핑 세트 | 승인 브리지 및 검색용 대응의 별도 export | 변환 후 역추적 검사 |

근거: https://doi.org/10.1109/ICDE51399.2021.00047 ; https://doi.org/10.14778/3742728.3742757 ; https://arxiv.org/abs/2311.03837 ; https://mapping-commons.github.io/sssom/1.0/ ; https://www.w3.org/TR/owl2-direct-semantics/

정답 대응이 후보 생성에서 누락되면 후단이 해당 정답을 새로 생성하지 않는 한 회복할 수 없다. 평가 쌍의 정답 집합 G, 후보 생성기 출력 C_k, 최종 승인 집합 A⊆C_k라고 놓으면,

$$
R_{\mathrm{candidate}}@k=\frac{|G\cap C_k|}{|G|},\qquad
R_{\mathrm{final}}=\frac{|G\cap A|}{|G|}\le R_{\mathrm{candidate}}@k .
$$

각 집합 원소는 관계와 방향, 버전을 포함한 대응 하나(개)이며 분모는 평가된 실제 정답 수다. 이는 집합 포함관계에서 유도한 식이다. C_k는 반환된 관계 후보 전체로 정의해야 하며, 술어를 분류하기 전의 후보는 모든 허용 술어를 펼쳐 별도 후보 recall로 보고할 수 있다. 기존 정답지에 없는 조합은 무조건 오답으로 처리하지 않는다. 제조 데이터에 필요한 실제 k, 비용, 개선폭: not found.

## 4. 통계의 최근 진전: 확신도 calibration을 '자동 승인 위험'과 연결하되 안전성은 별도 판정

### 4.1 관계별 확률 보정: 점수의 대상부터 명시한다

p_i는 매핑 후보 i에서 선택한 관계 r_i가 정확하고 양쪽 버전 및 문맥에서 유효할 보정 확률로 정의한다. 독립 큐레이터 판정 y_i=1은 해당 사건이 참, y_i=0은 거절이다. unresolved는 별도 상태이고 보정 학습의 정답 0/1로 강제하지 않는다. 통계 확률 보정과 OWL 논리 강도를 분리한다. 근거: https://proceedings.mlr.press/v70/guo17a.html ; https://www.w3.org/TR/owl2-direct-semantics/

관계별 다중 분류에서는 후보 i의 참 술어 y_i∈K_i 및 모델 확률 p_ir로 아래를 보고한다. K_i는 해당 타입과 범위에서 허용된 상호 배타적 판정 레이블 집합으로 정의하며, 복수 관계가 동시에 참인 별도 문제에서는 multi-label로 평가한다.

$$
BS_{\mathrm{multi}}=\frac1n\sum_{i=1}^n\sum_{r\in K_i}(p_{ir}-\mathbf1[y_i=r])^2,\quad
NLL=-\frac1n\sum_{i=1}^n\log p_{i,y_i}
$$

n은 독립 판정이 끝난 후보 수, p_ir은 무차원 확률이며 각 i에서 합 1. 이 정규화에서 BS_multi는 0~2, NLL은 자연로그를 쓰면 nats/후보(무차원 로그 정보량)이고 0 확률의 정답은 무한대 손실이다. 예측된 confidence의 정확도는 구간 B_b에 대해 아래처럼 확인한다.

$$
ECE=\sum_b\frac{|B_b|}{n}\left|\frac{\sum_{i\in B_b}y_i}{|B_b|}-\frac{\sum_{i\in B_b}p_i}{|B_b|}\right|.
$$

여기 y_i는 선택 술어의 맞고 틀림에 관한 이진 indicator로 다시 표기한다. B_b는 확률 구간, 빈 구간 제외. ECE는 binning에 의존하므로 Brier/NLL과 함께 보고하고 eq/sub/inverse, 제조 도메인, 언어, 버전 변화 그룹별로 분해한다. calibration 기반: Guo, Pleiss, Sun, Weinberger (2017), ICML, https://proceedings.mlr.press/v70/guo17a.html ; 최근 위험 통제 접근: https://arxiv.org/abs/2110.01052

### 4.2 2024~2025 위험 통제: 잘못된 승격 비율의 상한

Angelopoulos, Bates, Fisch, Lei, Schuster (2024), Conformal Risk Control, ICLR 2024. 단조 손실의 기대값 통제로 split conformal의 개념을 일반화했다. 출처: https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html

Angelopoulos, Bates, Candès, Jordan, Lei (2021 preprint, 2025 출판), Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control, Annals of Applied Statistics, 2025년 6월. 위험 통제 문제를 다중 가설검정 형태로 만들어 기존 모델을 재훈련하지 않고 유한 표본 보장을 설계하는 연구다. 출처: https://arxiv.org/abs/2110.01052 ; https://www.gsb.stanford.edu/faculty-research/publications/learn-then-test-calibrating-predictive-algorithms-achieve-risk

일반 CRC의 단조 손실 L_i(λ)∈[0,B]가 λ에 대해 감소하고 교환가능한 calibration/test 사례이며 적절한 해가 존재하는 설정에서,

$$
\hat R_n(\lambda)=\frac1n\sum_{i=1}^n L_i(\lambda),\qquad
\hat\lambda=\inf\{\lambda:\frac{n}{n+1}\hat R_n(\lambda)+\frac{B}{n+1}\le\alpha\}.
$$

λ는 예측 정책의 조절 변수, n은 calibration 사례 수, B는 손실의 상한, α는 허용 기대 손실이며 손실 단위와 같다(여기 오류 indicator면 무차원). 조건을 만족하는 이론적 절차는 다음 사례에 대한 기대 위험을 제어한다. **관계별 자동 승인 오류율은 승인 집합의 분모 자체가 λ에 따라 바뀌므로 단조 손실로 무조건 간주할 수 없다.** 따라서 본 프로젝트에서는 CRC를 단순 threshold 정당화로 쓰지 않고, 고정 정책의 오류율 검정 또는 LTT 스타일의 복수 정책 검정을 우선한다. 원 논문과 전이 한계: https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://arxiv.org/abs/2110.01052

승인 정책을 T, 관계·버전·도메인 그룹을 g라 하자. 검토 대상으로부터 자동 승인된 집합을 A_T라 할 때 경험 위험과 coverage는 아래와 같다.

$$
\hat R_g(T)=\frac{\sum_{i\in g}\mathbf1[i\in A_T](1-y_i)}
{\sum_{i\in g}\mathbf1[i\in A_T]},\quad
\widehat{\mathrm{Cov}}_g(T)=\frac{|A_T\cap g|}{|g|}.
$$

y_i는 독립 사람이 판정한 승인 후보의 관계/범위/버전 정답 여부. 분자 오류 수(개), 분모 승인 수(개), 두 비율 무차원. 승인 0개는 위험 0이 아니라 undefined로 표기한다. 보류 판정이나 검토되지 않은 사례는 별도 보고한다. Coverage는 모든 평가 대상 후보 기준임을 명기한다.

고정된 한 정책 T의 독립 승인 표본 m개에서 잘못된 승인 k개를 관측한 단순 이항 모형이라면, 한쪽 신뢰 상한 U는 다음 등식으로 정의할 수 있다.

$$
\sum_{j=0}^{k}{m\choose j}U^j(1-U)^{m-j}=\delta,\quad k<m.
$$

m과 k는 건수, δ는 상측 검정의 유의확률(무차원). k=m이면 U=1. 특히 k=0에서 U=1−δ^(1/m). 아래는 이항식에서 직접 유도한 **가정적 표본 설계**이며 논문의 제조 현장 수치가 아니다.

| 독립 승인 표본에서 오류 0건 | δ=0.05일 때의 일측 95% 상한 | 해석 |
|---:|---:|---|
| 30 | 9.50% | 오류를 못 봤다고 1% 이하라고 할 수 없다 |
| 59 | 4.95% | 5% 기준을 겨우 만족하는 단순 사례 |
| 100 | 2.95% | 여전히 1%는 검증되지 않음 |
| 299 | 1.00% 미만 | 1% 이하의 상한을 얻는 최소 정수 표본 수 |

표 계산은 k=0 등식의 해를 사용했다. 일반화된 n, δ 관계는 m ≥ ln(δ)/ln(1−α)이다. 동일한 원본 분류 트리의 매핑들이 상관되어 있거나, 같은 표본으로 정책을 고르고 상한까지 평가하면 이 계산의 전제가 깨진다. 실제로는 전체 release/pair/connected component를 표본 단위로 분할하고, T 선택용 데이터와 최종 검정용 데이터를 분리한다. 여러 T에 대해 동시에 고른다면 예컨대 Bonferroni δ/K를 사용하거나 사전 지정한 LTT 검정 절차를 따른다. K는 검사하는 정책 수다. 출처(위험 검정 프레임워크): https://arxiv.org/abs/2110.01052

제조 온톨로지에서 허용 위험 α=1%가 적절하다는 실증 근거: not found. 위 숫자는 위험을 정하기 위한 예시일 뿐이다. 시스템 hard gate인 신규 불충족 0 및 출처 손실 0은 확률 상한과 무관하게 유지한다. 2024~2025 위험 보장 연구를 이식한 제조 논리 승격의 공개 독립 성적: not found.

### 4.3 손실 비대칭과 검토 경제성

안전한 선택 행동 a∈{승인, 검토, 보류}에 대해 다음 단순 손실 모형을 설계할 수 있다.

$$
L_{\mathrm{accept}}=(1-p)C_{\mathrm{FP}},\quad
L_{\mathrm{hold}}=pC_{\mathrm{FN}},\quad
L_{\mathrm{review}}=C_{\mathrm{review}}+E[L_{\mathrm{after}}].
$$

p는 정확한 관계일 보정 확률, C_FP는 잘못 승인할 때의 손실, C_FN은 정답을 보류할 때의 손실, C_review는 검토 비용, 모두 같은 내부 비용 단위/건. 둘만 비교하면 승인 경계 p≥C_FP/(C_FP+C_FN)이다. 하지만 금지된 논리 함의 및 근거 손실은 유한 경제비용과 교환할 수 없도록 hard gate로 둔다. 단순 예시: 비용 100 대 1이면 경계는 100/101≈0.9901이다. 이 숫자는 비용 비대칭을 설명하는 예시이며 프로젝트의 확정 비용이 아니다. 통계 위험 연구: https://arxiv.org/abs/2110.01052 ; 형식적 의미 근거: https://www.w3.org/TR/owl2-direct-semantics/

## 5. 제어·운영연구: 후보 모델을 신뢰하지 않아도 안전한 승인 구조

### 5.1 NASA Runtime Assurance의 전이

Slagel, White, Dutle, Muñoz, Crespo (2024), A Verification Framework for Runtime Assurance of Autonomous UAS, 43rd Digital Avionics Systems Conference, NASA NTRS 문서 20240007986. 논문은 untrusted advanced controller를 감독하고 조건 위반 시 신뢰되는 대체 제어기로 전환하는 Simplex RTA의 검증 프레임워크를 다룬다. 출처: https://ntrs.nasa.gov/citations/20240007986 ; https://ntrs.nasa.gov/api/citations/20240007986/downloads/DASC_submit_slagel_v01.pdf

이 보고서의 설계 전이:

~~~mermaid
flowchart LR
    A[현행 승인 bridge] --> D[안전 발행기]
    B[LLM/통계/lexical 후보 생성] --> C[격리된 제안 집합]
    C --> E[버전/근거/조건/타입 검사]
    E --> F[제약 선택 + 독립 논리 검사]
    F -->|모든 검사 성공| D
    E -->|실패/모름| G[원장에 이유 보존]
    F -->|실패/시간초과| G
    G --> H[현행 bridge 계속 사용]
    D --> I[새 버전 발행 + replay]
~~~

이 analog에서 advanced controller는 매처와 최적화기, monitor는 독립 OWL reasoner 및 provenance/금지 함의 검사, 안전 대체 동작은 이전에 승인된 bridge를 그대로 사용하는 것이다. 매처가 새로운 동치를 제안했더라도 모니터 이전에는 활성화되지 않는다.

안전 집합 S를 아래처럼 정한다(프로젝트의 검사 가능한 정의).

$$
S=\{B:\mathrm{Cons}(O_A\cup O_B\cup B)=1,\ |\Delta U|=0,\
|V_{\mathrm{forbidden}}|=0,\ C_{\mathrm{prov}}=1,\ C_{\mathrm{scope}}=1\}.
$$

B는 활성 브리지 공리 집합, Cons는 지원 논리에서 모델 존재 여부, ΔU는 baseline 대비 새 불충족 named class 집합, V_forbidden은 사전 등록한 금지 함의 집합. C_prov와 C_scope는 승인 매핑 전체에 대해 출처 완전성과 적용 범위가 확인되었는지 나타내는 0/1 검사다. 검사 unknown은 1로 간주하지 않는다. 이전 bridge 역시 새 원본 릴리스와 함께 사용할 때 재검사해야 한다. 안전 판정은 검사한 형식적 계약의 범위에 국한되며, 세계 전체 의미 진실이나 항공 안전 인증과 동일시하지 않는다. 근거: https://www.w3.org/TR/owl2-direct-semantics/ ; https://ntrs.nasa.gov/citations/20240007986

### 5.2 전체 매핑 충돌을 제약 최적화로 푼다

단일 후보의 확률이 높아도 다른 후보들과 결합하여 충돌할 수 있다. 따라서 매핑 우선순위를 정하고 한 번씩 탐욕적으로 삽입하는 것과 전역적으로 가장 유용한 안전 부분집합을 구하는 것은 다른 문제다.

제안 수리식: M={m_1,…,m_N}을 후보 집합, x_i∈{0,1}을 활성 브리지에 후보 i를 넣을지 여부, w_i를 승인했을 때의 효용(동일 점수 단위)이라 한다. e_i=0은 stale, 조건부, 미확인 provenance, 불일치 타입 등 전역 공리의 선행 계약이 실패한 경우다. E는 각 conflict explanation에 등장하는 매핑 인덱스 집합들의 모음이다.

$$
\max_{x}\sum_{i=1}^Nw_ix_i,\qquad
x_i\le e_i,\qquad
\sum_{i\in C}x_i\le |C|-1\quad(\forall C\in E).
$$

w_i는 보정 확률 그 자체가 아니라 운영 목적과 검토 비용을 반영하여 정한다. 예제에서는 단순 정수 점수만 쓴다. x_i와 e_i는 무차원 indicator. 충돌 집합 C의 모든 공리가 같이 선택되면 새로운 불충족 또는 금지 함의가 나타나므로 한 개 이상을 제외하도록 강제한다. 이미 승인된 예외는 임의 삭제하지 않고 사전 승인 계약에 따른다. 후보의 전역 의미 정답을 이 최적화로 증명하지는 못한다.

실제 구현은 ① metadata gate로 후보 축소 ② 최적화기에서 현재 제약을 만족하는 부분집합 도출 ③ 별도 reasoner에서 union 검사 ④ 위반 설명을 새 C로 추가 ⑤ 반복 ⑥ 검증된 부분집합에 대해서만 발행이다. 일관성과 금지 함의는 추가 공리에 의해 생긴 위반에 대한 단조성을 이용할 수 있으나, 누락된 필수 함의나 문맥 의존 운영 규칙에는 이 단순 cut만으로 충분하지 않으므로 별도 조건을 둔다.

OR-Tools CP-SAT 공개 문서는 정수 제약, 최적·실행가능·불가능·invalid·unknown 등의 구별을 제공한다. 본 사례의 제약은 이 문제 형식으로 표현 가능하다. 최대 목적값 보장이 필요하면 OPTIMAL을 요구하고, FEASIBLE은 안전 검사 후 잠정 선택만 허용한다. UNKNOWN은 성공이나 안전을 뜻하지 않는다. 출처: https://developers.google.com/optimization/cp/cp_solver . OWL 충돌 및 보수성 연구(선행 보고서와 공통 근거): https://ora.ox.ac.uk/objects/uuid%3A79bc47a9-05e3-4801-bbce-18abacd3e574 ; https://www.cs.ox.ac.uk/isg/tools/LogMap/

전이 한계: 이진 최적화는 모든 의도된 의미를 알 수 없고 충돌 설명 완전성에도 의존한다. 여러 매핑이 서로 일관되지만 모두 틀릴 수 있다. 이 경우 독립 정답·금지 질의·원본 정의와 근거 판정이 필요하다. 프로젝트의 실제 ontology 규모에서 CP-SAT/MaxSAT와 LogMap 수리의 시간·품질 비교 성적: not found.

## 6. OAEI: 2025 결과의 전이 한계와 2026년 인접 보안/시설 분야의 새로운 평가 설계

### 6.1 2025 기준선 재확인 — 전반적 표는 선행 보고서에 있음

공식 2025 캠페인 결과 목록은 Anatomy, Conference, Multifarm, Complex, Biodiversity and Ecology, Interactive, Bio-ML, Digital Humanities, Archaeology multiling, Circular Economy, Knowledge Graph, Beyond Equivalence, Pharmacogenomics, SemTab을 열거한다. 대부분 MELT를 이용하며 일부 예외를 명시한다. 목록의 모든 항목이 결과·정답 파일까지 공개되어 있다는 뜻은 아니다. 출처: https://oaei.ontologymatching.org/2025/results/

아래는 다른 분야에서 배운 방법이 왜 필요한지 보여주는 일부 공식 표만 재확인했다. 기존 상세 순위표를 다시 복제하지 않았다.

| 도메인/평가 종류 | 2025 사례 (P/R/F1 또는 표의 공식 지표) | 이웃 분야 관점에서의 해석 | 원자료 |
|---|---|---|---|
| Anatomy, 의료 클래스 동치 | Matcha P=.951 R=.931 F1=.941, coherent 아님; LogMap P=.917 R=.848 F1=.881, coherent | 위험 통제의 목표를 F1과 분리; 최적화의 hard constraint | https://oaei.ontologymatching.org/2025/results/anatomy/index.html |
| Conference, 일반 개념 | LogMap P=.76 R=.56 F1=.64; ALIN P=.62 R=.68 F1=.65 (rar2-M3) | 분야에 따라 precision 우선 또는 recall 우선이 다름; 사용자 합의 기준 필요 | https://oaei.ontologymatching.org/2025/results/conference/ |
| Beyond Equivalence, 산업 분류 5쌍 | MDMapper macro P=29.74%, R=5.87%, F1=9.13%, F1*=12.66% | 분류 관점이 다른 문제에는 의료 코드 변환과 NACE 대응표처럼 비동치가 중요 | https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html |
| Beyond Equivalence, STROMA/TaSeR 5쌍 | LogMap-bio macro F1=30.73%; LogMap macro F1*=30.61% | 다른 묶음·다른 지표의 최고값을 산업 5쌍 값과 합치지 않음 | https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html |
| Bio-ML, 의료 동치 | 선행 보고서가 확인한 종합 표 15의 BERTMap NCIT–DOID unsupervised global F1=.883, local MRR=.959; OMIM–ORDO F1=.646, MRR=.880 | 랭킹이 우수해도 전역 매핑 정확도는 다름; 후보와 승인 단계 별도 | https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf ; https://bio-ml.oaei-ml.org/2025/index.html |
| Bio-ML, subsumption | 2025 별도 global P/R/F1: not found; 2022 원 연구의 NCIT–DOID BERTSubs(IC) 70% test local MRR=.618, Hits@1=.496 (2025 성적 아님) | 동치와 포함 관계를 섞지 않음 | https://www.cs.ox.ac.uk/files/14099/BioML_ISWC_2022.pdf ; https://bio-ml.oaei-ml.org/2025/index.html |

마지막 두 행의 수치는 이미 읽은 선행 보고서의 원표 확인 내용을 인용했으며, 이 보고서에서는 Bio-ML 2025 공식 페이지의 접근 가능한 정적 본문을 확인했다(동적 수치표 전체 재추출은 못했다). 모든 수치의 연도, 도메인, 집계 방식을 분리했다. F1*는 산업 분류 하위 집합을 이용한 부분점수이고 exact relation 정답률이나 논리 안전 점수가 아니다. Anatomy 주최자의 coherence 검사는 Pellet을 이용했고 동치 외 관계를 비교에서 제외했다. 출처: https://oaei.ontologymatching.org/2025/results/anatomy/index.html ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html

정확한 OWL inverseOf, subPropertyOf, 조건부 매핑, stale 매핑, 각 overlap/disjoint에 대한 2025 개별 P/R/F1 분리 표: not found. Beyond Equivalence는 다섯 관계(동치·상위·하위·중첩·배타)를 명시하지만, 공식 총괄 점수를 이 다섯 개별 술어의 점수라고 바꾸지 않는다. 출처: https://oaei.ontologymatching.org/2025/beyondequivalence/index.html ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html

### 6.2 2026 DISO: 우리 문제에 가까운 새 트랙 — NIL과 부분 정답, 수리 전후 비교

DISO-OAEI 2026은 사이버보안, 지휘·통제, 건물/시설 등 인접 도메인에 대한 공개 벤치마크다. 공식 트랙 개요의 자료는 10 온톨로지, 8 평가 쌍, 전역 평가 6쌍과 로컬 순위 평가 2쌍, 488 silver-standard mappings, 290 순위 질의를 설명한다. Task 1은 수리한 부분 참조를 주 기준으로, 수리 전 참조를 부 기준으로 둔다. Task 2는 50개 후보에 NIL을 넣고 순위를 매긴다. 데이터는 v2026 tag 및 해시와 함께 배포한다. 출처: https://diso.oaei-ml.org/ ; https://diso.oaei-ml.org/evaluation/ ; https://huggingface.co/datasets/OAEI-ML/diso-oaei

이는 2025 일반 보고서에 없던 중요 진전이다. 이전 benchmark를 완전한 정답으로 오해하지 않는 규칙, 부정 후보, 논리 수리 전후 정답의 차이를 동시에 드러내는 평가 구조를 가져온다. 2026-10-04 최종 결과 공개는 주최 측 changelog의 검색 색인에서 확인했다. 다만 직접 열린 트랙 홈페이지는 평가 진행 중으로 표시되는 이전 캐시였고 최종 결과 URL의 본문 재열기는 실패했다. 따라서 최신 최종 참가자 전체 순위와 수치: not found (직접 검증 실패). 자료를 혼합하여 임의 최신값을 만들지 않는다. 출처: https://diso.oaei-ml.org/changelog/ ; https://diso.oaei-ml.org/results/ ; https://oaei.ontologymatching.org/2026/results/

Task 2 공식 페이지에서 직접 확인한 세부 사항은 다음과 같다. UCO→STIX 217질의, STIX→D3FEND 73질의, 두 쌍의 평균을 동일 가중치로 계산한다. 후보는 클래스, 객체 속성, 데이터 속성을 섞으며 정답과 동일 타입의 어려운 음성 예시 및 이름 충돌이 있는 교차 타입 음성 예시를 둔다. NIL 표본은 잘못된 유일 제안 매핑의 사람 검토에서 유래했기 때문에 발견되지 않은 진짜 매핑이 있을 수 있다고 주최 측 스스로 한계를 적었다. 출처: https://diso.oaei-ml.org/tasks/ranking/

| DISO 2026 Task 2 주최자 baseline (2쌍 macro, 고정 후보) | Hits@1 | Hits@3 | Hits@5 | Hits@10 | MRR |
|---|---:|---:|---:|---:|---:|
| char-3-gram Jaccard | .835 | .968 | .970 | .986 | .899 |
| all-MiniLM-L6-v2 | .665 | .881 | .943 | .970 | .786 |

출처: https://diso.oaei-ml.org/tasks/ranking/ . 최종 대회 결과가 아닌 공개 기준선 표이며, 주최자는 같은 라벨 동치가 우세한 silver의 어휘적 특성을 지적한다. 따라서 이 수치는 문자열 매칭이 일반적으로 신경망보다 강하다는 증명이 아니다. 제조에도 단순 lexical baseline을 항상 포함해야 하며, 실제 성능은 독립 데이터에서 판정해야 한다. 2026 한영 제조 원본, inverse/conditional/versioned relation에 관한 DISO 직접 성적: not found.

### 6.3 부분 참조 평가: 모르는 것을 오답·정답으로 둔갑시키지 않는다

DISO의 부분 참조 방식에서 A는 시스템의 예측 매핑 집합, R은 부분 참조 정답, Â는 참조에 의해 평가 가능한 엔티티와 접하는 예측 집합이다. 주최 측 평가 정의:

$$
P_{\mathrm{partial}}=\frac{|A\cap R|}{|\hat A|},\quad
R_{\mathrm{partial}}=\frac{|A\cap R|}{|R|},\quad
F1=\frac{2P_{\mathrm{partial}}R_{\mathrm{partial}}}{P_{\mathrm{partial}}+R_{\mathrm{partial}}}.
$$

각 크기는 대응 cell 개수, 지표 무차원. 0 분모는 정의되지 않은 것으로 보고한다. 주최 측의 상세 coverage 규칙을 따르되, 우리 프로젝트의 독립 판정 방식에서는 참조가 덮지 않는 예측을 심사 대기 대상으로 표시한다. 부분 정답의 F1을 전체 의미 안전성 또는 전체 미확인 부분의 정확도라고 부르지 않는다. 수리된 silver와 수리 전 silver에 대해 별도 결과를 계산하는 것은 유용하지만 양쪽 모두 독립 제조 사람 정답지를 대체하지 못한다. 출처: https://diso.oaei-ml.org/evaluation/

로컬 평가에서 각 q의 정답(또는 NIL)이 처음 나오는 순위를 rank(q), 평가 질의 수를 Q라 하면:

$$
MRR=Q^{-1}\sum_q1/\mathrm{rank}(q),\quad Hits@k=Q^{-1}\sum_q\mathbf1[\mathrm{rank}(q)\le k].
$$

순위가 없으면 역수 0. Q는 질의 개수, k는 순위 제한(개), 결과 무차원. NIL-only, matched-only, 타입별 성적을 각각 제시한다. 제조 프로젝트는 확정 NIL과 판단할 자료가 없는 UNKNOWN을 따로 둔다. 한 개 후보가 틀렸다고 모든 미발견 대상이 없는 것으로 판정하지 않는다. 출처: https://diso.oaei-ml.org/tasks/ranking/ ; https://diso.oaei-ml.org/evaluation/

## 7. SSSOM 1.0에 운영 프로파일을 붙인다: 확률, 방향, 검토 및 버전이 병합 전 화면에서 보이게

Matentzoglu, Balhoff, Bello 등 (2022), A Simple Standard for Sharing Ontological Mappings (SSSOM), Database, baac035. 핵심 seed DOI와 공식 1.0 명세를 직접 열어 확인했다. SSSOM은 주어·술어·목적어에 대한 대응 주장에 메타데이터를 붙이고 대응 세트를 교환한다. 출처: https://doi.org/10.1093/database/baac035 ; https://mapping-commons.github.io/sssom/1.0/

기존 일반 보고서에서 필드 목록은 이미 정리했다. 이웃 분야에서 새로 강조할 것은 다음의 **병합 전 운영 카드**다.

| 카드에 표시해야 할 것 | SSSOM 또는 로컬 프로파일 | 합치기 전 판단 |
|---|---|---|
| 양 끝 식별자와 종류, ko/en 이름, 정의·관계 인자 | subject_id, object_id, subject_type, object_type, label; 정의 diff는 로컬 | 같은 이름과 실제 정체성을 구분 |
| 방향과 종류 | predicate_id, predicate_modifier, mapping_justification | equivalentClass, equivalentProperty, inverseOf, subclass, closeMatch 등 명시; 부정 매핑≠배타 공리 |
| 대상 릴리스와 해당 매핑 릴리스 | subject_source_version, object_source_version, mapping_set_version 및 artifact hash | 과거/현재 차이, 교체/분리/통합 표시 |
| 출처 및 별도의 독립 검토 | author_id, reviewer_id, mapping_justification, mapping_source, see_also; 로컬 evidence IDs | URL 원문, locator, hash 및 검토자 판정 표시 |
| 모델 confidence와 calibration | confidence, mapping_tool/version; 로컬 raw score, calibration_id, risk bound, sample size | 원시 유사도를 확률처럼 표시 금지 |
| 목적·조건·일자 | 로컬 usage_scope, context_expression, valid interval, recorded_at | 미충족/미확정 전제, 역변환 불가 표시 |
| 결론과 충돌 설명 | 로컬 state, rejected_reason, conflict_set_ids, bridge_axiom_id | 거절 이력·미결 출처 유지, 승인 시에만 공리 생성 |

출처: https://mapping-commons.github.io/sssom/1.0/Mapping/ ; https://mapping-commons.github.io/sssom/1.0/tutorials/omop-mappings/ ; https://www.hl7.org/fhir/R5/conceptmap.html ; https://www.w3.org/TR/owl2-direct-semantics/ . 표는 제조 프로젝트 프로파일이며 모든 항목을 SSSOM 표준 의무라고 주장하지 않는다.

매핑 종류: 클래스 A,B 외연 A^I,B^I에 대해 EQ는 A^I=B^I, SUB는 A^I⊆B^I, DISJOINT는 A^I∩B^I=∅. 객체 속성 p,q는 순서 있는 쌍의 집합이며 inverse는 p^I={(a,b):(b,a)∈q^I}. 데이터 속성의 값 표현, 단위, 측정법을 비교한다. 서로 다른 인스턴스가 같은 설비 타입이라는 사실로 sameAs를 만들지 않는다. skos:closeMatch는 검색용 대응이고 추이적 논리 동치가 아니다. 근거: https://www.w3.org/TR/owl2-direct-semantics/ ; https://www.w3.org/TR/skos-reference/

합성 제조 예: '운전 온도'와 '온도 설정값'이 동일 온도 단위여도 동일 속성이 아니고, A의 목표값이 B의 센서값과 일시적으로 일치한다고 두 속성을 동치화할 수 없다. 공통 물리 엔진에서 동일한 물질·경계조건 하에서 가능한 환산이면 환산 함수를 별도 규칙으로 기록한다. 시뮬레이션 판의 현재 결과로 옛 결정 당시 근거를 덮어쓰지 않는다. 위 예는 제조 설계 제안이고 현장 통계가 아니다.

## 8. 정보검색/팩트체크: 이중언어와 버전의 독립 판정은 매핑 accuracy의 부수 지표가 아니다

### 8.1 2023 MIRACL — 언어별 사람이 독립적으로 관련성 판정

Zhang, Thakur, Ogundepo, Kamalloo, Alfonso-Hermelo, Li, Liu, Rezagholizadeh, Lin (2023), MIRACL: A Multilingual Retrieval Dataset Covering 18 Diverse Languages, Transactions of the Association for Computational Linguistics. 18개 언어의 Wikipedia 검색을 대상으로 약 78,000 질의, 726,000 이상 관련성 판단을 원어민 평가자가 작성했다고 보고한다. 주된 설정은 질의와 문서가 같은 언어인 단일언어 검색이며, 이 데이터에서 한영 교차언어 제조 검색의 성적을 직접 주장할 수 없다. 출처: https://aclanthology.org/2023.tacl-1.63/

제조의 독립 평가에서는 다음 네 질의 유형을 언어 조합과 교차한다: 구버전 용어, 조건부 공정 규칙, 측정 근거, 미결 주장. 한국어→한국어, 영어→영어, 한국어→영어, 영어→한국어, 두 언어 혼합을 구분한다. 같은 텍스트의 기계번역 복제는 서로 독립된 실무자가 만든 온톨로지 차이를 대표하지 않는다. 평가자는 자신의 전문 분야·언어에서 원본 정의를 보고 판정하고 번역 오류와 의미 불일치를 구분한다.

### 8.2 AVeriTeC·ALCE — 증거 자체의 판정과 시간 누수 검사

Schlichtkrull, Guo, Vlachos (2023), AVeriTeC: A Dataset for Real-world Claim Verification with Evidence from the Web, NeurIPS 2023 Datasets and Benchmarks. 50개 조직의 팩트체크에서 얻은 실제 주장 4,568개에 질문-답변 형태 근거 및 판정 설명을 붙였고, verdict 평가자 합의 κ=.619를 보고했다. 주장의 문맥, 근거 충분성, 시점 누수를 다룬다. 출처: https://papers.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html ; https://arxiv.org/abs/2305.13117

Gao, Yen, Yu, Chen (2023), Enabling Large Language Models to Generate Text with Citations, EMNLP 2023, 6465–6488. ALCE는 답변의 정확성, 유창성, 인용 품질을 구분하며 ELI5 실험의 가장 좋은 모델들조차 완전한 인용 지원이 부족한 경우가 50%라고 보고했다. 이 수치는 특정 당시 질문응답 실험이고 현재 제조 RAG의 성능이 아니다. 출처: https://aclanthology.org/2023.emnlp-main.398/

프로젝트에 필요한 세 독립 정답지는 아래와 같다. 정답지를 생성한 모델로 동일 모델의 답을 검증하지 않는다. 복수 판정자에게 매처 이름과 confidence를 가리고, 불일치 조정과 unresolved를 따로 보존한다.

| gold 파일/단위 | 독립 판정 | 정답의 범위 |
|---|---|---|
| alignment-gold: (source, relation, target, v_s, v_t, scope) | 참/거짓/NIL/미결, 근거·정의 차이 | 관계 정확도, 의미·방향·버전 |
| retrieval-qrels: (query, document revision, as_of) | 예: 0 무관, 1 관련, 2 핵심 정보, 3 직접 필요한 문서 | 관련성; 문서가 주장에 반대해도 관련이면 높은 점수 가능 |
| claim-evidence: (claim revision, evidence fragment/hash, as_of) | supports/refutes/insufficient/context-mismatch/미결 | 주장과 증거가 실제로 맞는지, 단위·대상·시점 |

근거: https://aclanthology.org/2023.tacl-1.63/ ; https://papers.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html ; https://aclanthology.org/2023.emnlp-main.398/ . 판정 등급과 스키마는 프로젝트 설계 제안이다.

### 8.3 수식: 관련성·증거 완전성·독립 합의

관련문서 검색과 주장-근거 판정을 아래처럼 서로 독립적으로 측정한다. q별 관련 정답 D_q, 반환 top-k L_q^k, 문서 순위 j의 사람 판정 등급 rel_j라 한다.

$$
Recall@k(q)=\frac{|D_q\cap L_q^k|}{|D_q|},\quad
DCG@k(q)=\sum_{j=1}^k\frac{2^{rel_j}-1}{\log_2(j+1)},\quad
nDCG@k(q)=\frac{DCG@k(q)}{IDCG@k(q)}.
$$

IDCG는 같은 평가 대상에서 최적 정렬한 DCG, k는 반환 문서 수, 관련 정답이 없는 경우 Recall과 IDCG=0인 경우 nDCG는 undefined로 표기하고 처리 규칙을 사전 고정한다. 지표는 무차원. 출처: Järvelin & Kekäläinen (2002), ACM TOIS, https://doi.org/10.1145/582415.582418 ; 다언어 평가 근거 https://aclanthology.org/2023.tacl-1.63/

인용 연결의 평가: E는 시스템이 지지/반박 근거라고 반환한 (claim, evidence, verdict, version) 연결 집합, J는 독립적으로 해당 종류와 문맥까지 맞다고 확인된 연결 집합이다. 평가하지 않은 연결은 별도 unknown 수를 표시한다.

$$
P_{\mathrm{evidence}}=\frac{|E\cap J|}{|E|},\quad
R_{\mathrm{evidence}}=\frac{|E\cap J|}{|J|}.
$$

완전한 J를 구축하기 어렵다면 전체 recall이라고 주장하지 않고 판단된 pool 내 recall이라고 명기한다. 주장별 필수 전제 집합 F_c, 연결된 증거가 독립 판정으로 덮는 전제 집합 S_c에 대해,

$$
\mathrm{Complete}=\frac1{|C|}\sum_{c\in C}\mathbf1[F_c\subseteq S_c],\quad
\mathrm{TemporalLeak}=\frac{\#\{(c,e):t_{\rm available}(e)>t_{\rm as\_of}(c)\}}{\#\text{역사 질의에서 사용한 근거 연결}}.
$$

C는 평가 가능한 주장 집합, t는 시점(UTC 또는 고정 시간대 명시). Complete는 모든 필수 전제를 충족한 주장 비율, TemporalLeak는 역사 질의에서 이용 가능 시점이 늦은 근거의 비율. 모두 무차원이며 분모가 0이면 not applicable. 복수 출처가 결론을 지지하는 경우 증거 집합 전체와 모순된 조건을 함께 검토한다. 이 식들은 ALCE/AVeriTeC의 평가 문제를 참고한 제조용 정의이며 원 논문의 공식 수치 산식을 그대로 복사한 것이 아니다. 출처: https://aclanthology.org/2023.emnlp-main.398/ ; https://arxiv.org/abs/2305.13117

독립 이중 판정의 합의에는 단순 관측 일치율 p_o와 주변 빈도로 계산한 우연 일치 p_e를 이용한 Cohen's κ=(p_o−p_e)/(1−p_e)를 함께 기록한다. 1−p_e=0이면 정의되지 않는다. κ는 무차원, 정답의 진실과 동일한 의미가 아니다. AVeriTeC의 κ=.619는 연구의 판정 결과이며 우리의 승인 threshold로 쓸 근거는 아니다. 실제 한영 제조 쌍의 독립 합의 및 정답 수: not found.

## 9. 합성 보류 버전의 실제 제한 논리 실험: 탐욕 선택과 전역 선택

### 9.1 시험 목적 및 독립성 한계

기존 보고서의 일반 충돌 예시와 달리, 이번에는 충돌집합 최적화가 국소적으로 최고 점수인 오매핑을 우선하는 greedy 방식에 비해 무엇을 바꿀 수 있는지 확인했다. 이번 채팅의 로컬 Python에서 2026-11-29 직접 실행했다. 개념은 모두 합성이며 실제 원본 제조 릴리스나 독립 전문가 정답으로 주장하지 않는다. 공리는 named class 사이의 subclass, equivalence, pairwise disjointness로 한정했다. 이 제한 표현의 도달 가능성 기반 불충족 검사는 OWL의 해당 클래스 집합 의미를 사용하지만 전체 OWL 2 DL reasoner가 아니다. 속성 사슬, 존재/전칭 제한, cardinality, datatype, ABox identity 등은 이 실행에서 검증하지 않았다. 출처(형식 의미): https://www.w3.org/TR/owl2-direct-semantics/ . 이 실험 수치는 아래 코드의 자체 실행 결과이므로 외부 URL의 수치가 아니다.

두 독립 스키마 A와 B를 다음과 같이 구성했다. A에는 X와 Y, X와 Z가 배타라는 공리가 있다. B의 이전 버전 v1에는 XY⊑X, XZ⊑X가 있다. v2에는 추가로 XY⊑Y, XZ⊑Z, Planned⊑Executed가 추가된다. v1에선 함께 일관적이던 세 동치 제안이 v2에서 의도하지 않은 불충족을 일으키는 시험이다. A의 Planned⊑Executed는 금지 질의로 사전 선언했다. 클래스 X,Y,Z는 서로 다른 분류 관점을 모사하기 위해 일부러 추상 이름을 사용했다.

| 후보 | 제안된 동치 | 정수 점수 | 선행 적격성 | 합성 gold (현재 전역 EQ) |
|---|---|---:|---|---|
| m1 | A:X≡B:X | 99 | 적격처럼 보임 | 거짓 |
| m2 | A:Y≡B:Y | 90 | 적격 | 참 |
| m3 | A:Z≡B:Z | 89 | 적격 | 참 |
| m4 | A:Executed≡B:Executed | 85 | 적격 | 참 |
| m5 | A:Mass≡B:MassAmount | 98 | 구판만 유효, stale | 현재 거짓 |
| m6 | A:TargetTemp≡B:MeasuredTemp | 96 | 조건부 관계 | 전역 동치 거짓 |
| m7 | A:SensorLog≡B:SensorHistory | 97 | 필수 근거 누락 | 승격 금지(의미 정답 미확인) |
| m8 | A:Planned≡B:Planned | 75 | 적격처럼 보임 | 거짓 |
| m9 | A:ThermalLog≡B:ThermalHistory | 60 | 적격 | 참 |

점수는 의도적으로 구성한 가중치이지 보정된 확률이 아니다. m7은 metadata gate 시험에 해당하며 의미 자체가 반증되었다는 뜻이 아니다. 아래의 precision/recall은 이 실험에서 정의한 '현재 전역 EQ로 안전하게 승인 가능한 후보' 집합 G={m2,m3,m4,m9}에 대한 operational acceptance 지표다. 미확인 m7을 의미적 false라고 채점하는 것과 구분한다.

### 9.2 재현 코드 (Python 표준 라이브러리)

아래는 실행한 로직을 동일 결과가 나오도록 정리한 독립 스크립트다. 원본 버전은 수정하지 않는다. 각 후보의 버전/출처/조건 적격성을 별도 입력으로 가정했고, 실제 증거 파일의 원문 검증을 대체하지 않는다.

~~~python
from itertools import combinations

A = [
    ('A:HeatCycle','A:Process'),
    ('A:ThermalLog','A:Record'),
    ('A:SensorLog','A:Record'),
    ('A:TargetTemp','A:Quantity'),
    ('A:Mass','A:Quantity'),
    ('A:Planned','A:Record'),
    ('A:Executed','A:Record'),
]
B1 = [
    ('B:XY','B:X'), ('B:XZ','B:X'),
    ('B:MassAmount','B:Quantity')
]
B2 = B1 + [
    ('B:XY','B:Y'), ('B:XZ','B:Z'),
    ('B:Planned','B:Executed')
]
disj = [
    ('A:X','A:Y'), ('A:X','A:Z'),
    ('A:Process','A:Record')
]
# id, subject, object, weight, version_ok, provenance_ok, unconditional
M = [
    ('m1','A:X','B:X',99,1,1,1),
    ('m2','A:Y','B:Y',90,1,1,1),
    ('m3','A:Z','B:Z',89,1,1,1),
    ('m4','A:Executed','B:Executed',85,1,1,1),
    ('m5','A:Mass','B:MassAmount',98,0,1,1),
    ('m6','A:TargetTemp','B:MeasuredTemp',96,1,1,0),
    ('m7','A:SensorLog','B:SensorHistory',97,1,0,1),
    ('m8','A:Planned','B:Planned',75,1,1,1),
    ('m9','A:ThermalLog','B:ThermalHistory',60,1,1,1),
]
G = {'m2','m3','m4','m9'}
forbid = [('A:Planned','A:Executed')]
classes = ({x for pair in A+B2+disj+forbid for x in pair}
           | {x for m in M for x in m[1:3]})

def check(S, B=B2):
    reach = {a: {a} for a in classes}
    for a, b in A+B:
        reach[a].add(b)
    for _, a, b, *_ in S:
        reach[a].add(b)
        reach[b].add(a)
    while True:
        old = sum(map(len, reach.values()))
        for a in classes:
            reach[a].update(set().union(*(reach[b] for b in list(reach[a]))))
        if sum(map(len, reach.values())) == old:
            break
    unsat = sorted(a for a in classes
                   if any(x in reach[a] and y in reach[a] for x,y in disj))
    violation = [(a,b) for a,b in forbid if b in reach[a]]
    return unsat, violation

def eligible(m):
    return all(m[4:])

def safe(S):
    return all(eligible(m) for m in S) and not any(check(S))

E = [m for m in M if eligible(m)]
def subsets(ms):
    return (c for k in range(len(ms)+1) for c in combinations(ms,k))

cores = [
    [m[0] for m in c] for c in subsets(E)
    if any(check(c)) and all(not any(check(c[:i]+c[i+1:]))
                             for i in range(len(c)))
]
greedy = []
for m in sorted(E, key=lambda m: -m[3]):
    if safe(greedy+[m]):
        greedy.append(m)
opt = max((c for c in subsets(E) if safe(c)),
          key=lambda c: sum(m[3] for m in c))

print('baseline', check([]))
print('v1', check(M[:3], B1), 'v2', check(M[:3]))
print('minimal conflicts', cores)
for name,S in [('all',M), ('threshold >= 90',[m for m in M if m[3]>=90]),
               ('greedy',greedy), ('max weight',opt), ('none',[])]:
    ids = {m[0] for m in S}
    tp = len(ids & G)
    P = tp/len(S) if S else None
    R = tp/len(G)
    F1 = 2*tp/(len(S)+len(G))
    print(name, sorted(ids), sum(m[3] for m in S),
          P,R,F1,check(S),[m[0] for m in S if not eligible(m)])
print('feasible',sum(safe(c) for c in subsets(E)), 'total', 2**len(E))
~~~

### 9.3 직접 실행 결과

- baseline A∪B2: 불충족 클래스 0, 금지 함의 0.
- v1의 m1,m2,m3 동시 적용: 불충족 클래스 0. v2의 같은 조합: B:XY 및 B:XZ 2개 불충족.
- 최소 충돌집합: {m1,m2}, {m1,m3}, {m4,m8}. 세 번째는 불충족이 아닌 금지 함의(Planned⊑Executed)로 검출했다.
- 선행 적격 후보는 6개, 전체 2^6=64 부분집합을 열거하여 안전 계약을 통과한 부분집합 30개 확인. 이 시험에서는 정확한 최적해를 전수 열거로 구했다. CP-SAT를 직접 실행했다고 주장하지 않는다.

| 팔 | 활성화하려는 후보 | 합계 점수 | Operational P | R | F1 | 새 불충족 수 | 금지 함의 수 | metadata 실패 승인 수 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 모두 동치 | m1~m9 | 789 | .4444 | 1.0000 | .6154 | 2 | 1 | 3 |
| 점수 ≥90 | m1,m2,m5,m6,m7 | 480 | .2000 | .2500 | .2222 | 1 | 0 | 3 |
| 적격+greedy 검사 | m1,m4,m9 | 244 | .6667 | .5000 | .5714 | 0 | 0 | 0 |
| 적격+전체 max-weight 검사 | m2,m3,m4,m9 | 324 | 1.0000 | 1.0000 | 1.0000 | 0 | 0 | 0 |
| 모두 보류 | 없음 | 0 | undefined | 0 | 0 | 0 | 0 | 0 |

분모: G의 현재 안전 승인 대상은 4개. Precision은 적격 정답 승인 수/선택된 승인 수, Recall은 해당 정답 승인 수/4. F1=2TP/(선택 수+4). metadata 실패 승인 수는 이 실험의 버전·근거·조건 플래그 실패를 포함한 건수다. 합계 점수는 설계용 정수 효용의 합이다. 외부 성능이 아니라 자체 실행값. 제약 방식의 이론적 바탕: https://developers.google.com/optimization/cp/cp_solver ; https://www.w3.org/TR/owl2-direct-semantics/

**판정:** 모두 승격 및 점수 threshold 방식은 논리·metadata hard gate를 위반하므로 기각한다. greedy는 hard gate 통과지만 m1이 의미상 오답이라는 합성 독립 레이블을 놓치고, 안전 정답 recall이 50%에 불과하다. 모두 보류 역시 안전 테스트만 통과할 뿐 정답을 하나도 살리지 못하므로 실용적 개선으로 채택하지 않는다. 전체 max-weight 방법은 이 fixture에서 설계한 정답과 우연히 정확히 일치했으나, 가중치와 정답을 합성 설계자가 정했으므로 독립 벤치마크에서 최적 방식이 항상 우월하다는 근거는 아니다. 별도 실제 온톨로지에서 m1과 같은 일관된 거짓 동치를 독립 평가자가 판정해야 한다.

### 9.4 실제 보류한 제조 버전으로 확대하기 위한 판정 계약

| 보류 시험 | 외부 전이 아이디어 | 반드시 독립 검사할 결과 |
|---|---|---|
| 타입 충돌 클래스/개체, 객체속성/데이터속성 | DISO 혼합 타입 hard negatives | 잘못된 타입 EQ 0 |
| 원본 범위가 변했지만 동일 label/IRI 유지 | OMOP lifecycle, NACE 이중 분류 | 구판의 매핑은 현재에서 stale; 역사 replay 가능 |
| 유효 당시에는 독립적으로 안전해 보였던 다수 동치 | OR 제약 및 RTA | 조합 불충족 0, 최소 충돌 공리·근거 ID 표시 |
| 무충돌이지만 잘못된 상하위·역방향·추이적 함의 | 형식 논리 및 관계별 판정 | 금지 질의 결과 0 |
| 조건 누락 및 단위 변환 | FHIR dependsOn, SNOMED group/rule | 조건 외 적용 0; UNKNOWN 허용 |
| 출처 삭제/변환 과정 누락, URL만 남음 | SSSOM, ALCE·AVeriTeC | 필수 provenance 100% 복원 |
| 검색만 옳고 증거가 틀린 답 | MIRACL·AVeriTeC | 독립 qrel 및 evidence 평가의 차이 유지 |
| 무매핑, 미판정, 정답이 여러 개 | DISO NIL/partial reference | NIL과 UNKNOWN 구분 및 정답 후보 recall |
| 시간초과·추론기 미지원·imports 누락 | RTA·CP-SAT status | fail closed, no-op으로 기록; 안전 성공으로 계산하지 않음 |

출처: https://diso.oaei-ml.org/tasks/ranking/ ; https://doi.org/10.1093/jamia/ocad247 ; https://ec.europa.eu/eurostat/web/nace/backcasting ; https://www.hl7.org/fhir/R5/conceptmap.html ; https://www.snomed.org/maps ; https://www.w3.org/TR/owl2-direct-semantics/ ; https://mapping-commons.github.io/sssom/1.0/ ; https://aclanthology.org/2023.emnlp-main.398/ ; https://arxiv.org/abs/2305.13117 ; https://developers.google.com/optimization/cp/cp_solver ; https://ntrs.nasa.gov/citations/20240007986

실제 병합의 기준은 O_0=A_v∪B_w (고정 imports 포함), O_M=O_0∪Bridge. Consistency는 O_M의 모델 존재 여부, U(O)={C: O⊨C⊑⊥, C는 named class이며 owl:Nothing 자체 제외}. ΔU=U(O_M)∖U(O_0). O_0 자체가 일관적·정합적인지 먼저 확인한다. 부정 질의 집합 F는 기존 정의와 별도 사전 판정한 금지 함의다. 예컨대 어떤 관계 p의 방향이 의도와 다르게 생겨나거나, 다른 자산이 동일해지는 함의가 있으면 제약 위반이다.

$$
\mathrm{ConflictRecall}=\frac{\#\text{발견 또는 격리한 고의 삽입 유해 조합}}
{\#\text{정답 유해 조합}},\quad
\mathrm{ProvenanceCompleteness}=\frac{\#\text{출처 및 판정 이력을 모두 재현 가능한 승인 매핑}}
{\#\text{승인 매핑}}.
$$

단위는 건수/건수, 결과 무차원. 충돌 원인 조합은 고유 ID로 중복 제거한다. provenance의 분모가 0이면 undefined; 무승인 팔이 완전성을 100%로 얻지 않도록 한다. 정답 유해 조합은 별도 실무자·형식 검증자가 고정해야 한다. 모든 고의 유해 조합 격리, ΔU=0, F 위반 0, 출처 손실 0은 프로젝트 제안 hard gate다. 비공허성으로 안전 대조군의 recall과 유용성을 기존 baseline에 비해 별도 비교한다. 형식적 근거: https://www.w3.org/TR/owl2-direct-semantics/ ; https://oaei.ontologymatching.org/2025/results/anatomy/index.html ; https://mapping-commons.github.io/sssom/1.0/

실제 전체 OWL reasoner를 이용한 보류 제조 버전 시험의 결과, 독립 전문가 gold 및 실제 provenance round-trip 검사 결과: not found (자료 미제공, 이 보고서의 제한 실행 범위 밖).

## 10. 평가표 및 도구: 무엇을 새로 실행할 것인가

### 10.1 관계별 평가와 안전 검사를 분리

다음 평가지표는 독립 판정이 완료된 pair/claim 단위에 대한 정의다. G_r는 관계 r의 양끝 IRI, 방향, 타입, 버전, scope까지 정확한 정답 집합, A_r는 예측 집합. 관계 종류에 따라 단위는 cell 수 또는 승인 건수다.

$$
TP_r=|A_r\cap G_r|,\quad FP_r=|A_r\setminus G_r|,\quad FN_r=|G_r\setminus A_r|,
$$

$$
P_r=\frac{TP_r}{TP_r+FP_r},\quad R_r=\frac{TP_r}{TP_r+FN_r},\quad F1_r=\frac{2TP_r}{2TP_r+FP_r+FN_r}.
$$

분모가 0이면 not applicable/undefined. FP 식은 평가 대상에 완전한 판정이 있다는 조건으로 쓰고 불완전 참조에는 §6.3의 부분 평가 및 미판정 수를 함께 둔다. Micro는 TP/FP/FN을 합산하여 계산하고 macro는 사전 정의된 관계별/쌍별 지표의 산술평균이다. 지원이 없거나 오류로 출력이 없는 관계는 별도 보고한다. EQ를 제안한 실제 SUB는 EQ의 FP이고 SUB의 FN이라는 술어 혼동이다. 방향을 무시한 느슨한 점수는 보조 진단용으로만 둔다. 관련 근거: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://diso.oaei-ml.org/evaluation/

| 평가지표 | 비교 단위 | 필수 분해 |
|---|---|---|
| 후보 Recall@k/MRR | source, 후보 풀 | 타입, 언어, ontology release |
| 엄격 P/R/F1 및 F0.5 | 관계 및 방향까지 일치하는 cell | EQ/SUB/SUP/OVERLAP/DISJOINT/INVERSE, 타입 |
| NIL/unknown | source에 대한 전체 판단 | 명시적 NIL, 미발견, 보류, 미판정 |
| Risk/Coverage/Brier/NLL/ECE | 독립 검토 사례 | 버전 drift, 관계 종류, 비용 등급 |
| Cons, ΔU, forbidden, timeout | 전체 브리지 | 원본 버전 pair, 충돌 조합 |
| ProvenanceCompleteness | 승인·보류·거절의 계보 | 원문 locator, hash, reviewer, 변환 과정 |
| Recall/nDCG | query–document revision | ko/en, 시간, 질의 종류 |
| P/R/Complete/TemporalLeak | claim–evidence revision | 지지·반박·조건 불일치, 시간 |

근거: https://diso.oaei-ml.org/evaluation/ ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://arxiv.org/abs/2110.01052 ; https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2023.emnlp-main.398/ ; https://arxiv.org/abs/2305.13117 ; https://www.w3.org/TR/owl2-direct-semantics/

### 10.2 공개 자료 및 도구의 단계별 용도

| 자료/도구 | 접근 URL | 추천 용도·한계 |
|---|---|---|
| OAEI 2025 공식 결과·트랙 | https://oaei.ontologymatching.org/2025/results/ | 이미 조사된 재현 기준; 원자료 제공 여부는 트랙별 |
| Anatomy 결과 | https://oaei.ontologymatching.org/2025/results/anatomy/index.html | 의료 동치 precision/recall/coherence |
| Beyond Equivalence 데이터 및 결과 | https://oaei.ontologymatching.org/2025/beyondequivalence/index.html ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html | 산업 비동치, 부분 점수 |
| Bio-ML 2025 | https://bio-ml.oaei-ml.org/2025/index.html | 데이터와 평가 방식, 일부 제출 trust 기반 |
| DISO 2026 | https://diso.oaei-ml.org/ ; https://diso.oaei-ml.org/tasks/ranking/ | 부분 silver, NIL, hard negatives, 타입별 랭킹 |
| SSSOM 및 OMOP 가이드 | https://mapping-commons.github.io/sssom/1.0/ ; https://mapping-commons.github.io/sssom/1.0/tutorials/omop-mappings/ | 매핑 원장, 기존 대응표 확장 |
| sssom-py | https://github.com/mapping-commons/sssom-py | 매핑 교환 및 validation; 전체 논리 증명 아님 |
| FHIR R5 ConceptMap | https://www.hl7.org/fhir/R5/conceptmap.html | scope/dependsOn/noMap 인터페이스의 설계 참고 |
| OHDSI CDM vocabularies | https://ohdsi.github.io/TheBookOfOhdsi/StandardizedVocabularies.html ; https://github.com/OHDSI/Vocabulary-v5.0 | 관계 생애주기 설계 |
| Eurostat NACE correspondence/backcasting | https://ec.europa.eu/eurostat/web/nace/correspondence-tables ; https://ec.europa.eu/eurostat/web/nace/backcasting | 구판/신판 이중 코딩, 재분류 |
| Magneto | https://github.com/VIDA-NYU/magneto-matcher | 후보 검색 및 재순위화 참고, SQL schema 분야 |
| OLaLa 연구 | https://arxiv.org/abs/2311.03837 | LLM 후보 판정 방식 참고 |
| MELT | https://dwslab.github.io/melt/ ; https://dwslab.github.io/melt/matcher-evaluation | OAEI 실행 및 평가 |
| LogMap | https://www.cs.ox.ac.uk/isg/tools/LogMap/ ; https://github.com/ernestojimenezruiz/logmap-matcher | 논리 기반 후보/수리 비교군 |
| ROBOT 및 OWL reasoner | https://robot.obolibrary.org/reason ; https://robot.obolibrary.org/explain ; https://github.com/phillord/hermit-reasoner | 독립 전체 논리 검사, 설명 |
| OR-Tools CP-SAT | https://developers.google.com/optimization/cp/cp_solver | 충돌집합 제약 최적화; reasoner 아님 |
| MIRACL/ALCE/AVeriTeC | https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2023.emnlp-main.398/ ; https://arxiv.org/abs/2305.13117 | 독립 검색/증거 평가 설계 |

공개 페이지·문헌·구현 참조 URL은 조사 과정에서 확인된 자료 또는 해당 논문/명세가 안내하는 링크다. 모든 코드를 설치하고 같은 환경에서 실제 실행하거나 각 라이선스 파일의 최신 버전을 확인한 것은 아니다. 실제 실행은 §9의 표준 Python fixture뿐이다. 접근성·환경별 세부 제약, 사내 폐쇄망에서의 실행 비용과 상용 재사용 조건: 각각 도입 전에 확인해야 하며, 본 조사에서 전체 검증은 not found.

## 11. 실행 순서, 확립/관행/논쟁 구분 및 미확인 항목

먼저 기존 후보 원장에 version + context contract를 추가하고 (A) 현행 검색, (B) 역사 replay, (C) 새 기준 재해석, (D) 전역 논리 inference를 별도 서비스 모드로 구분한다. 다음으로 후보 생성기는 그대로 두되, 독립 risk calibration과 conflict-cut 선택기를 실험 팔에 추가한다. 모든 팔은 동일한 원본 쌍·시점·정답·후보 예산으로 비교한다. 신규 버전은 이전 버전과 함께 판정하고, 최종 운영 모드로는 승인된 브리지와 manifest만 배포한다.

| 순서 | 작업 | 기대 산출물 | 합격 또는 차단 조건 |
|---|---|---|---|
| P0 | 범위 있는 매핑 번역 API | 방향·버전·조건·NIL/UNKNOWN 응답 | 전역 동치와 검색 변환 분리 |
| P0 | 이중 릴리스 replay | 원래 그래프 및 재해석 그래프 | 두 결과의 출처/버전 명시 |
| P0 | 독립 안전 모니터 | reasoner + metadata + 금지 질의 | ΔU=0, 출처 손실 0, unknown 발행 금지 |
| P1 | 충돌 제약 최적화 실험 | greedy/LogMap/전역 선택 비교, 탈락 이유 | hard gate에 실패한 팔 기각; 안전 정답 비공허 |
| P1 | 독립 사람 평가 | alignment, query–document, claim–evidence gold | 버전·조건·관계·언어 그룹별 판정 |
| P2 | 위험 상한 검정 | 고정 정책별 coverage/risk, 확률 보정 | 표본 부족 시 자동 승인 금지 |
| P2 | 외부 benchmark 회귀 | OAEI 2025 및 DISO 2026 | 자체 제조 검정과 점수 분리 |

이 표는 외부 연구에서 유도한 설계 순서이지 실제 도입 완료 상태가 아니다. 근거: https://www.hl7.org/fhir/R5/conceptmap.html ; https://ec.europa.eu/eurostat/web/nace/backcasting ; https://ntrs.nasa.gov/citations/20240007986 ; https://developers.google.com/optimization/cp/cp_solver ; https://arxiv.org/abs/2110.01052 ; https://diso.oaei-ml.org/tasks/ranking/ ; https://arxiv.org/abs/2305.13117

| 근거 수준 | 판정 |
|---|---|
| 확립된 형식 사실 | OWL 동치는 외연 동일성을 강제하며 confidence가 이를 약화하지 않는다. https://www.w3.org/TR/owl2-direct-semantics/ |
| 확립된 산업 명세·운영 자료 | 의료 코드 변환은 방향·문맥을 구별하고 경제 분류는 버전간 대응표와 재분류를 운영한다. https://www.hl7.org/fhir/R5/conceptmap.html ; https://ec.europa.eu/eurostat/web/nace/backcasting |
| 확립된 공개 연구 결과(각 실험 범위) | Magneto의 도메인별 랭킹 차이; OAEI 2025 동치와 비동치 성적 차이; DISO 2026 NIL 기준선. https://www.vldb.org/pvldb/vol18/p2681-freire.pdf ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://diso.oaei-ml.org/tasks/ranking/ |
| 확립된 조건부 통계 이론 | CRC/LTT는 명시된 표본 가정과 위험 정의에서 보장을 준다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://arxiv.org/abs/2110.01052 |
| 일반 관행에서 가져온 설계 | 독립 검토·원본 유지·안전 대체·단계별 승인·후보 ranking. 이 구조의 제조 성능은 새 검증 대상. https://doi.org/10.1093/jamia/ocad247 ; https://ntrs.nasa.gov/citations/20240007986 ; https://doi.org/10.1109/ICDE51399.2021.00047 |
| 논쟁/한계 | partial silver의 NIL이 실제 전수 미대응인지, 논리상 일관된 매핑이 실제로 정확한지, 동일 점수 calibration이 미래 버전에도 유효한지. https://diso.oaei-ml.org/tasks/ranking/ ; https://www.w3.org/TR/owl2-direct-semantics/ ; https://arxiv.org/abs/2110.01052 |
| not found | 한영 제조의 독립 정답지·실제 withheld 버전·공정별 술어 confidence 허용값·실제 전체 reasoner 결과·2026 DISO 최종 수치 재확인. 이들은 별도 실험 자료가 필요하다. |

## 12. 주요 신규 문헌 (선행 보고서에 없던 자료 중심)

- HL7 International (2023), FHIR R5 ConceptMap, STU 사양. https://www.hl7.org/fhir/R5/conceptmap.html ; https://hl7.org/fhir/R5/conceptmap-operation-translate.html
- SNOMED International, SNOMED CT to ICD-10 Map Specification, Map Data Sets (공식 운영 문서, 게시연도 not found). https://docs.snomed.org/snomed-ct-specifications/snomed-ct-to-icd-10-map-specification/map-structure/4-map-data-sets
- Reich et al. (2024), JAMIA 31(3), 583–590. https://doi.org/10.1093/jamia/ocad247
- Eurostat (2023), NACE Rev. 2.1 announcement; (2025) Backcasting guidance. https://ec.europa.eu/eurostat/web/products-eurostat-news/w/wdn-20230210-1 ; https://ec.europa.eu/eurostat/web/nace/backcasting
- U.S. Bureau of Labor Statistics, NAICS 2022 CES conversion. https://www.bls.gov/ces/naics/naics-2022.htm
- Binette, Steorts (2022), (Almost) all of entity resolution, Science Advances 8(12). https://doi.org/10.1126/sciadv.abi8021
- Koutras et al. (2021), Valentine, ICDE 2021. https://doi.org/10.1109/ICDE51399.2021.00047
- Hertling, Paulheim (2023), OLaLa, K-CAP 2023. https://doi.org/10.1145/3587259.3627571
- Liu et al. (2025), Magneto, PVLDB 18(8), 2681–2694. https://doi.org/10.14778/3742728.3742757
- Angelopoulos et al. (2024), Conformal Risk Control, ICLR 2024. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html
- Angelopoulos et al. (2025), Learn then Test, Annals of Applied Statistics. https://arxiv.org/abs/2110.01052 ; https://www.gsb.stanford.edu/faculty-research/publications/learn-then-test-calibrating-predictive-algorithms-achieve-risk
- Slagel et al. (2024), A Verification Framework for Runtime Assurance of Autonomous UAS, 43rd DASC. https://ntrs.nasa.gov/citations/20240007986
- DISO-OAEI organizers (2026), official track and evaluation documentation. https://diso.oaei-ml.org/ ; https://diso.oaei-ml.org/evaluation/ ; https://diso.oaei-ml.org/tasks/ranking/
- Zhang et al. (2023), MIRACL, TACL. https://aclanthology.org/2023.tacl-1.63/
- Schlichtkrull, Guo, Vlachos (2023), AVeriTeC, NeurIPS 36 Datasets and Benchmarks. https://papers.neurips.cc/paper_files/paper/2023/hash/cd86a30526cd1aff61d6f89f107634e4-Abstract-Datasets_and_Benchmarks.html
- Gao, Yen, Yu, Chen (2023), ALCE, EMNLP 2023. https://aclanthology.org/2023.emnlp-main.398/
- Google OR-Tools, CP-SAT Solver (운영 문서, 조사일 열람). https://developers.google.com/optimization/cp/cp_solver

## 13. 최종 요약표 — 이 시각이 우리 사례의 설계를 바꾸는 점 → 출처

| 바뀌는 점 | 근거 URL (전체) |
|---|---|
| 동치 그래프 이전에 목적·방향·전제·NIL을 갖는 translate 계약 도입 | https://www.hl7.org/fhir/R5/conceptmap.html ; https://hl7.org/fhir/R5/conceptmap-operation-translate.html ; https://www.snomed.org/maps |
| 원본 용어와 매핑 생애주기를 각각 관리, 과거 결정을 당시 버전으로 재현 | https://doi.org/10.1093/jamia/ocad247 ; https://ohdsi.github.io/TheBookOfOhdsi/StandardizedVocabularies.html |
| 분류 변경 시 이중 코딩과 crosswalk, 현행 기준 재해석은 별도 결과 | https://ec.europa.eu/eurostat/web/nace/correspondence-tables ; https://ec.europa.eu/eurostat/web/nace/backcasting |
| SSSOM 원장에 scope·valid time·근거·판정·raw/calibrated score 프로파일 추가 | https://doi.org/10.1093/database/baac035 ; https://mapping-commons.github.io/sssom/1.0/ ; https://mapping-commons.github.io/sssom/1.0/tutorials/omop-mappings/ |
| 후보 검색과 관계 판정/논리 승격의 분모를 분리, lexical 대조군 유지 | https://doi.org/10.1109/ICDE51399.2021.00047 ; https://doi.org/10.14778/3742728.3742757 ; https://arxiv.org/abs/2311.03837 |
| 원시 confidence로 자동 승인하지 말고 독립 평가자의 위험 상한과 coverage 검정 | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://arxiv.org/abs/2110.01052 |
| 후보 조합을 충돌 제약으로 최적화하고 탈락 이유 보존, 독립 reasoner 검사와 이전 브리지 fallback | https://developers.google.com/optimization/cp/cp_solver ; https://ntrs.nasa.gov/citations/20240007986 ; https://www.w3.org/TR/owl2-direct-semantics/ |
| 2025 의료와 산업 비동치 성적 차이를 전이 한계로 사용, 실제 제조 임계치는 직접 검정 | https://oaei.ontologymatching.org/2025/results/anatomy/index.html ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://bio-ml.oaei-ml.org/2025/index.html |
| 2026 DISO처럼 NIL과 hard negative, 수리 전후 silver 및 부분 참조를 독립 평가 | https://diso.oaei-ml.org/evaluation/ ; https://diso.oaei-ml.org/tasks/ranking/ |
| query–document와 claim–evidence를 다른 전문가 판정으로 구성, 시점 누수 및 근거 완전성 검사 | https://aclanthology.org/2023.tacl-1.63/ ; https://arxiv.org/abs/2305.13117 ; https://aclanthology.org/2023.emnlp-main.398/ |
| 보류 제조 버전에서 새 불충족·금지 함의·근거 손실 0을 hard gate로, 비공허한 안전 정답 recall도 검정 | https://www.w3.org/TR/owl2-direct-semantics/ ; https://mapping-commons.github.io/sssom/1.0/ ; https://diso.oaei-ml.org/evaluation/ ; §9 자체 합성 실행 (실제 제조 버전 실측 not found) |
