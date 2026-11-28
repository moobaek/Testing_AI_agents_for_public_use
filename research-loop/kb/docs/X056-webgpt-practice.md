---
id: X056-webgpt-practice
question_id: X056
domain: knowledge-retrieval
source: webgpt-practice
title: 온톨로지 정렬의 논리 충돌과 버전
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #33 — 서로 다른 산업의 용어를 연결할 때 비슷한 뜻을 완전한 동치로 바꾸어 잘못된 추론을 만들지 않도록 해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X056 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X056 현장 실무 보고서 — 제조 온톨로지 정렬을 릴리스 간 변경관리·데이터 교환·검증 계약으로 운영하는 방법

조사 기준일: 2026-11-29. 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X056/webgpt.md (master에서 읽음, blob 657c69350778a59704932ea3a3b30a3935655250). 기존 보고서의 OWL/SKOS 의미론, 학술 알고리즘 비교, SSSOM 전체 필드 및 OAEI 종합 순위를 되풀이하지 않고, 이번에는 산업 표준 및 협회가 실제로 정의한 변경·교환 절차, 벤더가 제공하는 작업 흐름과 평가 도구, 실제 산업 자산 사례를 우선한다. 두 지정 시작 자료(OAEI 2025 공식 결과와 SSSOM 원논문)도 재확인했다. Deep Research 미사용.

## 0. 결론: 동치 매칭보다 변경관리와 사용 목적별 승인부터

**우리에게 필요한 것은 독립 온톨로지들을 하나의 사전으로 덮어쓰는 기능이 아니라, 원본 릴리스와 독립된 매핑 계획(mapping plan)을 만들고 그것을 승인·배포·철회하는 기능이다.** 특히 한영 검색에서 발견할 수 있다는 것과 다른 온톨로지의 논리 제약을 대체해도 된다는 것을 분리한다. 산업 데이터 교환 실무의 직접적인 선례는 ECLASS Guide 30과 IDTA AAS의 matching strategies이다. 전자는 기존 릴리스 자체를 바꾸지 않고 매핑 계획을 고치는 절차를 규정하고, 후자는 식별자 매칭을 발견(discovery)을 위한 동작으로 명시한다. 출처: https://eclass.eu/fileadmin/Redaktion/pdf-Dateien/Wiki/ECLASS-Guide-30-Mapping_between_ECLASS_Releases.pdf ; https://industrialdigitaltwin.io/aas-specifications/IDTA-01001/v3.1/annex/general.html

| 이번 시각에서 추가할 것 | 현장 근거 | 판정 |
|---|---|---|
| 원본 릴리스 고정, 매핑 계획 독립 발행 | ECLASS Guide 30 | 산업 협회 문서에 직접 명시 |
| 같은 의미 ID와 같은 물리 자산 ID 구분 | IEC 63278/AAS 및 OPC UA | 표준·공개 메타모델 |
| 분할/통합/이동/폐기·방향별 변환 규칙 | ECLASS 릴리스 지원 | 산업 실무 절차 |
| 속성 경로·단위·조건·값 변환을 별도 관리 | ECLASS property mapping, OPC UA EUInformation | 산업 실무·표준 |
| 검토 전용 작업본, 원본/대상 열, 제안 관계·상태 표시 | TopBraid EDG, VocBench | 제품 문서로 확인된 기능; 시장 전체 관행의 보급률은 not found |
| 운영 데이터에서 추론을 실제 활성화하기 전 검증 | Stardog ICV guard, GraphDB sameAs 설정 | 제품 기능; 완전한 OWL DL 검증과는 구별 |
| 검색 정답과 인용 근거 정답을 따로 구성 | Elasticsearch rank evaluation, AWS Bedrock 평가 문서 | 실무 평가 기능; 독립 판정 계약은 우리 제안 |
| 제조 관계별 실제 자동 승격 합격률 | 공개된 산업 벤치마크가 대리 자료일 뿐 | not found |

위 표의 출처: https://eclass.eu/support/technical-specification/structure-and-elements/release-update-support ; https://webstore.iec.ch/en/publication/65628 ; https://reference.opcfoundation.org/specs/OPC-10000-100/12 ; https://reference.opcfoundation.org/specs/OPC-10000-8/5.6.4 ; https://docs.topquadrant.com/classic/latest/user_guide/guidance_specific_to_asset_collection_type/working_with_crosswalks/index.html ; https://vocbench.uniroma2.it/doc/user/alignment_validation.jsf ; https://docs.stardog.com/data-quality-constraints ; https://graphdb.ontotext.com/documentation/11.1/sameas-optimisation.html ; https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval ; https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html

범위와 가정: TAKT 공장·물류·공통 물리 분야, 한영 보고서와 버전별 의사결정 그래프의 관리 문제로 가정한다. ISO/IEC 유료 표준은 공개 초록·목차로 확인 가능한 범위만 사용하며, 전문을 열지 못한 조항의 상세 의무값은 not found로 표시한다. 산업 협회 가이드는 그 협회의 표준 운영 사례이지 법적 의무 또는 모든 공장의 관행이라는 의미가 아니다. 벤더 문서는 기능 설명이며 독립 성능검증으로 간주하지 않는다. 합격 기준의 수치는 별도 표시가 없는 한 제안값이다. 실제 비공개 보류 온톨로지와 독립 판정 정답지가 제공되지 않았으므로 제품 전체 실측은 not found. 합성 보류 버전 및 메타데이터 왕복 시험만 별도로 실제 실행했다.

## 1. 산업 표준에서 정체성·매핑·등록을 어떻게 구별하는가

### 1.1 표준을 적용할 위치

| 기관·문서(발행 연도/판) | 공개 근거로 확인되는 범위 | 우리 시스템에 채택할 원리 | 적용하지 말아야 할 주장 |
|---|---|---|---|
| ISO/IEC 11179-3:2023, 4판, Metadata registries | 등록 항목의 식별, 명칭/정의, 등록, 분류, 항목 간 매핑의 메타모델(7~11절 공개 목차) | 개념 레코드와 매핑 레코드를 별도 등록; 담당자/승인 상태 기록 | 11179 자체가 온톨로지 매칭 알고리즘이라는 주장. 2026 Amd 1(Enhancements to Item Mapping) 전문 상세: not found. https://www.iso.org/standard/78915.html |
| ISO 8000-115:2024, 2판, Master data quality identifiers | 식별자 소유자 및 사용 제한의 명확한 식별, 데이터셋으로의 해석 원리 | 외부 ID의 발급 기관 및 해석 가능한 원본 레코드 보존 | 유사도 임계값 또는 동일성 판정법은 표준 범위 밖. https://www.iso.org/standard/88847.html |
| ISO 25964-2:2013, 1판 | 정보검색 어휘 간 매핑의 수립·유지; NISO 공개 목차 8~11절은 동치·계층·연관·정확/부정확/부분 동치 구별 | 한영 검색용 개념 대응 분류, 부분 동치를 단순 동치로 올리지 않음 | 정보검색 어휘 동치를 OWL 외연 동일성으로 자동 변환하지 않음. https://www.iso.org/standard/53658.html ; https://www.niso.org/standards-committees/iso-25964 |
| IEC 61360-7:2024 | IEC CDD에서 여러 분야에 공통으로 쓸 개념(클래스, 속성)을 제공 | 공통 측정·제품 특성에 외부 의미 ID 후보를 부여 | 사내 용어가 반드시 해당 ID와 동치라는 주장 금지. https://webstore.iec.ch/en/publication/72956 ; https://cdd.iec.ch |
| IEC 63278-1:2023 | 제조 기업의 제품/설비 등 자산의 디지털 표현 AAS 구조, 정보 교환 | 자산 식별과 데이터 의미 식별을 별도 관리; AAS 연계 | AAS가 임의 OWL 온톨로지의 논리 정합성을 검증한다는 주장 금지. https://webstore.iec.ch/en/publication/65628 |
| ISO/TS 15926-4:2024, ISO 15926-6:2024 | 프로세스 플랜트 core reference data 및 그 식별·정의·검증에 필요한 기술적 구조 | 공정·설비 참조 데이터의 표준 ID와 로컬 확장 | 15926-6 공개 초록은 출처/변경 이력/현행 상태의 관리 정보, 유지관리 절차 등을 명시적으로 범위 밖에 둔다. 별도 계보 관리 필요. https://www.iso.org/standard/81270.html ; https://www.iso.org/standard/84301.html |
| SEMI E120, E125, E164, E172, E151, E160 | 공통 장비 모델, 장비 자기 기술, EDA 공통 메타데이터, SECS 장비 데이터 사전, 데이터 품질 지침·통신 규격 | 반도체 12공정에서 설비 모델·측정 태그·데이터 품질의 원천을 분리 | 공개 목록만으로 개별 매핑의 동치 의미 또는 허용 confidence를 도출할 수 없다. 전문별 조항은 not found. https://www.semi.org/en/products-services/standards/information_and_control |
| OPC UA Part 100 Devices 및 Part 8 Data Access | 이름 공간/노드 ID/탐색 이름의 차이, 단위 메타데이터 | NodeId+namespace 및 모델 릴리스, 단위 정의 기관/ID 고정 | BrowseName이나 단위 약어 일치만으로 동일 노드·동일 물리량 선언 금지. https://reference.opcfoundation.org/specs/OPC-10000-100/12 ; https://reference.opcfoundation.org/specs/OPC-10000-8/5.6.4 |

VDI/VDA/SAE/ASTM에 대하여: 각 산업에는 별도의 설계·분류·품질·교환 표준이 존재하더라도, 이번 질문과 직접 일치하는 **한영 제조 온톨로지의 술어별 정렬 정확도, confidence 보정, 버전 holdout 논리 병합 합격 수치까지 명시하는 공개 규격**은 이번 조사에서 not found. 위에서 확인한 직접 관련 문서로 대체한다. ISO/IEC 유료 원문과 SEMI 개별 규격의 모든 조항을 검토했다는 의미가 아니다.

### 1.2 산업 식별자에 버전과 문맥을 포함하는 이유 — OPC UA와 AAS

OPC Foundation의 Devices 정보 모델 문서 12절은 NodeId가 주소 공간에서 노드를 명확히 식별하는 데 쓰이고, 서로 다른 노드가 동일 BrowseName을 가질 수 있음을 설명한다. 공개 표의 실제 예: namespace URI http://opcfoundation.org/UA/DI/ , NamespaceVersion 1.05.0, NamespacePublicationDate 2025-11-15. 이것은 해당 DI 모델 문서의 값이지 공장 표준 전체의 최신 버전이라는 뜻이 아니다. 출처: https://reference.opcfoundation.org/specs/OPC-10000-100/12

IDTA AAS Part 1 v3.1 HasSemantics의 카디널리티는 semanticId 0..1, supplementalSemanticId 0..*이다. AASd-118은 supplemental ID가 정의될 경우 main ID도 존재하도록 요구한다. 즉 보조 식별자는 원래 의미를 삭제하는 방식이 아니다. 수치는 속성의 개수 제한이지 신뢰도나 매핑 정확도가 아니다. 출처: https://industrialdigitaltwin.io/aas-specifications/IDTA-01001/v3.1/spec-metamodel/common.html

IDTA Part 1 v3.1 Annex Matching Strategies의 중요한 구분:

| 매칭 방식 | 명세의 운영 의미를 요약 | 우리의 허용 범위 |
|---|---|---|
| Exact(default) | 참조의 속성까지 동일한 경우; ManufacturerName과 Herstellername 사례에 동일 IRDI 0173-1#02-AAO677#002 사용 | 동일 의미 참조 검색, 실제 자산은 따로 식별 |
| Value | 키 값이 동일할 때의 탐색; 참조 타입 등의 차이를 허용 | 검색 후보, 타입 오류 가능성 경고 |
| Intelligent, version | 버전 호환성을 알고 있을 때 호환 버전을 조회; 예시 #002와 #003 | 표준 발급자의 실제 호환 정책이 확인된 범위에서만 |
| Intelligent, syntax | IRDI 또는 URL처럼 표기 형식이 다른 동일 식별자를 해석 | 정규화 기록을 남기고 원본 문자열 보존 |
| Intelligent, supplemental, isCaseOf | 보조 ID 또는 개념 설명의 참조를 조회 | 검색 경로 표시 |
| Intelligent, semantic mappings | 다른 사전의 후보 대응 활용 | 증거 확인 후 승인, 후보는 후보 |
| Intelligent, domain | 요구 조건을 만족하는 상위/하위 의미 활용 | 포함 방향과 사용 조건 유지 |

출처: https://industrialdigitaltwin.io/aas-specifications/IDTA-01001/v3.1/annex/general.html . 특히 Annex의 IEC CDD 배터리 정격용량 0112/2///61360_4#AAE530와 ECLASS 0173-1#02-AAI048#004 대응은 명세 자체가 실제 존재하는 공식 매핑이 아닌 후보라고 명시한다. 검색 전략을 논리 제약 무효화에 쓰지 말라는 설명(Notes 3, 4)도 직접적인 근거다. ECLASS 버전 호환 정책 설명을 타 사전이나 사내 IRI에 그대로 일반화하지 않는다. IDTA의 Annex가 제안하는 지능형 매칭 전략을 모두 필수 구현으로 읽어서는 안 된다.

**우리의 식별 계약(설계 제안):**

- 의미 레코드 키 = (발급자, 스키마/ontology IRI, 릴리스, 엔티티 ID, 종류); 종류는 클래스/개체/객체속성/데이터속성/용어집 개념/조건 규칙 등.
- 물리 자산 키 = (자산 발급 체계, 공장/사업장 범위, 실제 자산 ID, 필요한 유효 기간). 두 자산이 동일 모델의 온도 센서라도 서로 다른 현물일 수 있다.
- 문서/측정 키 = (원본 식별자, 문서 릴리스 또는 측정 실행 ID, 페이지/표/시계열 구간, 내용 해시).
- 매핑 키 = (매핑 계획 ID, 매핑 규칙 ID, revision). 동일 라벨이나 동일 해시만으로 의미/자산의 동일성 승인하지 않는다.

근거: https://www.iso.org/standard/88847.html ; https://www.iso.org/standard/78915.html ; https://industrialdigitaltwin.io/aas-specifications/IDTA-01001/v3.1/annex/general.html ; https://reference.opcfoundation.org/specs/OPC-10000-100/12

### 1.3 단위·정의·인자 역할을 확인하는 현장 게이트

OPC UA Part 8 §5.6.4의 EUInformation에는 namespaceUri, unitId(Int32), displayName, description이 있다. unitId를 구할 수 없을 때의 표준 표기값은 -1이다. 기본 매핑은 UN/CEFACT 기준이며 다른 단위 체계도 namespaceUri로 식별할 수 있다. 따라서 표시 문자열 't', 'h', 'kg'만 저장하는 방식보다 정의 기관/코드와 양(quantity)을 같이 보존하는 것이 안전하다. 출처: https://reference.opcfoundation.org/specs/OPC-10000-8/5.6.4.3 ; https://reference.opcfoundation.org/specs/OPC-10000-8/5.6.4

프로젝트 예시(합성, 실제 표준 매핑이 아님): 공통 물리의 압력은 절대압과 게이지압, 함수율은 건량과 습량 기준을 구별한다. 정의가 다를 때는 동치 속성이 아니라 명시적인 변환 규칙이다.

$$
p_{abs}=p_{gauge}+p_{ref},\qquad w_d=m_w/m_d,\qquad w_w=m_w/(m_d+m_w)=w_d/(1+w_d)
$$

p_abs, p_gauge, p_ref는 각각 절대압, 기준 대비 압력, 기준 압력(Pa); m_w는 물 질량(kg), m_d는 건조 물질 질량(kg), m_d>0; w_d, w_w는 무차원 질량 비. 이 식은 변수의 정의에 따른 항등식이며 특정 장비의 측정 결과가 아니다. p_ref가 없거나 질량 기준/측정 시점이 다르면 변환 불가로 표시한다. 단위의 구조화 근거: https://reference.opcfoundation.org/specs/OPC-10000-8/5.6.4 ; 산업 property mapping의 unit/value/context 조건 근거: https://eclass.eu/fileadmin/Redaktion/pdf-Dateien/Wiki/ECLASS-Guide-30-Mapping_between_ECLASS_Releases.pdf (3.4).

우리 프로젝트의 정시율도 내부 작지의 분모·마감 시점이 타 업체 OTIF와 다르면 동일 속성으로 선언하지 않는다. 예를 들어 내부 지표를 N_ontime/N_due(해당 실행 안에 납기가 도래한 작지 수)라고 정의했다면 완납 조건을 포함한 외부 정의를 별도로 비교해야 한다. 이는 프로젝트의 측정 정의 비교 제안이며 외부 OTIF 표준 수치가 아니다. 조건부 변환을 별도 규칙으로 두는 근거는 위 ECLASS 3.4 및 IDTA Annex이다.

## 2. 핵심 산업 운영 사례: ECLASS의 버전 매핑 계획

### 2.1 실제 가이드에 드러난 변경의 비대칭성

Nikolaus Ondracek(Paradine), Josef Schmelter(Phoenix Contact), Oliver Drumm(Siemens), Frank Scherenschlich(Class.Ing), Fabian Schwanitz(ECLASS Head Office), 2024, ECLASS e.V., Guide 30: Mapping Plan between Releases, v1.0(2024-11-28 결정, 2024-12-16 웹 공개). 원문 PDF: https://eclass.eu/fileadmin/Redaktion/pdf-Dateien/Wiki/ECLASS-Guide-30-Mapping_between_ECLASS_Releases.pdf ; 웹 기술 지원: https://eclass.eu/support/technical-specification/structure-and-elements/release-update-support

가이드 3~5절로 확인한 운영 방식은 다음과 같다(요약/해석). 매핑의 종류는 릴리스 간, Basic–Advanced, 타 표준 간으로 나뉜다. 매핑 계획은 출발·도착 릴리스의 규칙을 담고, 수정은 매핑 계획에 한정된다. 원본 릴리스는 그대로 유지한다. 분류 클래스 변경의 MOVE/JOIN/SPLIT, 속성의 경로·값·단위·조건부 규칙, compatible/weak/incompatible 구별을 지원한다. 전문가 그룹이 수정 및 유지보수를 담당하고 본부가 배포한다. 수정 복사본에는 새 IRDI를 부여한다. XML은 연간 릴리스 시 배포하고 Webservice는 조정 중의 새 버전을 즉시 볼 수 있게 하되 released 상태를 기본 노출하도록 권고한다. 출처: 상기 Guide 30, §§3.2–5.4.

실제 문서 사례: 과거 feed-through terminal block 분류 코드 27-14-11-20가 처음 두 후속 코드 27-25-01-01과 27-25-01-02에 대응되었고, 추가로 27-25-01-18 및 27-25-01-19에서도 이전 분류가 기원임이 밝혀져 누락 매핑의 조정이 필요하다고 설명한다. 코드 수는 이 예시의 후속 항목 수이며 제품 전체 클래스의 분할 비율이 아니다. 출처: https://eclass.eu/support/technical-specification/structure-and-elements/release-update-support ; Guide 30 Introduction.

또한 Guide 30 §4.4.2의 ECLASS 13.0→14.0 JOIN 예제는 원본 IRDI 0173-1#01-AKG972#018, 0173-1#01-ADH942#012에서 목표 IRDI 0173-1#01-AHX121#001로 두 행을 제시한다. 역방향은 SPLIT이 되어 대상 분류를 결정하려면 사람이 추가 정보를 제공해야 한다. 원문 표에서 목표 분류 coded name과 본문 예시 번호 표기가 완전히 일치하는지 재검증하지 못했으므로 IRDI만 인용했다. 이 사례는 분류 마이그레이션의 방향성을 보여 주며 해당 클래스들의 OWL 동치나 상호 배타를 입증하지 않는다. 출처: https://eclass.eu/fileadmin/Redaktion/Bilder/Wiki-Inhalte/ECLASS-Guide-30-Mapping_between_ECLASS_Releases.pdf (§4.4.2).

### 2.2 우리 시스템의 이전 규칙

다음은 위 산업 절차에 맞춘 **제안**이며 표준이 OWL 술어를 강제한다는 뜻이 아니다.

| 이전 규칙 | 후보 변환 의미 | 논리 승격 |
|---|---|---|
| MOVE | 분류 트리 위치 변경 | 정의 및 상위 제약 검토 전 기존 동치 재사용 금지 |
| JOIN | 여러 분류가 새 분류로 통합 | 각 원본→대상 이동은 가능하더라도 각각의 동치로 발행 금지 |
| SPLIT | 하나가 여러 분류로 분리 | 인스턴스 조건으로 분기; 정보 부족이면 복수 후보/미결 |
| REPLACE | 명시적인 대체 항목 | 대체=동치가 아님; 조건, 정의 차이 검사 |
| WEAK | 부분적/제한적 호환 | 검색 또는 변환 제안 |
| INCOMPATIBLE | 사용 목적에 맞지 않는 대응 | 검색에 반례로 남길 수 있지만 활성화 불가 |
| UNIT/VALUE/CONTEXT | 조건/단위/값 변환 | 별도 함수 또는 규칙, 전역 동치 아님 |
| TERMINATED | 폐기된 분류 | 역사 조회는 가능, 현행 추천에 사용 금지 |

출처: Guide 30 §§3.4,4.2,4.4 및 ECLASS 릴리스 지원: https://eclass.eu/fileadmin/Redaktion/pdf-Dateien/Wiki/ECLASS-Guide-30-Mapping_between_ECLASS_Releases.pdf ; https://eclass.eu/support/technical-specification/structure-and-elements/release-update-support

이를 집합과 변환으로 나타내면, 원본 분류 a가 목표 분류 b1,...,bk로 분할되는 경우 후보 집합 M_v(a,x)={b_j: φ_j(x)=true, 1≤j≤k}이다. v는 대상 릴리스, x는 변환할 레코드와 문맥, φ_j는 승인된 분기 조건, k는 후속 클래스 수. 모두 무차원 식별자/논리값이며 조건에 물리량이 들어가면 해당 단위를 명시한다. 유일한 후보가 있고 필수 속성이 모두 있을 때만 이관; 후보 0개 또는 2개 이상이면 미결로 둔다. k=1이라도 의미 동치라는 결론은 별도 검증해야 한다. 예를 들어 2개의 원본 코드가 1개 목표 코드로 JOIN된 뒤 역방향으로 돌아갈 때, 원본 식별자가 보존되지 않고 분기 조건도 없다면 역함수 f⁻¹는 단일 값으로 결정되지 않는다. 이 식은 보고서의 설계 정의/수학적 성질이며 ECLASS API의 공식 함수 시그니처가 아니다. 근거: Guide 30 §4.4.2(역방향 수작업 필요), https://eclass.eu/fileadmin/Redaktion/pdf-Dateien/Wiki/ECLASS-Guide-30-Mapping_between_ECLASS_Releases.pdf

운영 지표도 따로 둔다. N은 새 릴리스로 이전해야 할 원본 레코드 수, N_unique는 검토된 유일 대상과 변환이 있는 수, N_ambig는 복수 후보로 미결인 수, N_missing은 후보 없는 수(서로 배타적으로 구분). Migration coverage=N_unique/N, ambiguity rate=N_ambig/N, missing rate=N_missing/N. N>0이면 세 비율 합 1. 조건부 이관 중 필수 데이터 부족은 missing 또는 ambiguity로 사전 분류한다. 임의의 첫 번째 결과를 고르지 않는다. 제조 현장에서의 보편적인 세 비율 합격 범위: not found.

ECLASS의 release date, export date, publication date가 별도로 존재한다는 기술 지원 문서도 참조할 가치가 있다. 예시로 release IRDI 0173-1#11-ECLASS14.0#001는 개념 IRDI와 별개다. 출처: https://eclass.eu/support/content-creation/release-process/release-numbers-and-versioning . 프로젝트에서 보고서 작성일·원본 버전 발행일·매핑 승인일·실험 실행일을 구별하도록 한다.

### 2.3 실제 검토 화면에 필요한 항목

ECLASS Content Development Platform의 분류 클래스 페이지는 일반 속성, 관리 정보(작성/버전 일자와 작성자), 변경 요청, 역사, 소속 릴리스, 제약을 탭으로 나눈다. Application Class 화면에는 타 application class와의 매핑 탭도 문서화돼 있다. 출처: https://eclass.eu/support/content-creation/content-development-platform/classification-class-create-change-request ; https://eclass.eu/support/content-creation/content-development-platform/application-class-create-change-request

이에 맞춰 매핑 검토 화면을 다음과 같이 설계한다(우리 요구사항).

| 화면 구역 | 병합 전 의무 표시 | 편집/승인 |
|---|---|---|
| 왼쪽 원본 / 오른쪽 대상 | 기관, IRI/IRDI, 엔티티 타입, 원본·대상 버전, 한영 라벨, 정의 및 대표 사례 | 원본 정의를 여기서 수정하지 않음 |
| 의미 차이 | class vs instance, 관계 방향, domain/range, 단위/정의, 기수/조건, 버전 diff | 변경 원인과 영향을 함께 확인 |
| 매핑 계획 | plan ID·release pair·revision·validity·변환 direction·MOVE/JOIN/SPLIT·상태 | plan owner가 작업본에서만 편집 |
| 매핑 주장 | predicate/polarity, 후보 vs 승인, raw confidence, calibration ID·확률(없으면 unknown), mapping justification | 담당 분야와 별도 승인자의 기록 |
| 근거 | 원문 URL/문서·문단/표, 버전, 측정 조건·단위, 반대 자료, unresolved claim 상태 | 지원/반박/조건부/불충분 분리 |
| 검증 | SHACL 리포트, reasoner profile·버전, 새 불충족 클래스 및 원인 공리, 금지된 함의, 예외 승인 | 실패하면 activate 불가 |
| 발행 | 승인된 bridge manifest·diff·rollback 대상, 현재/과거 검색 전환 | 독립 승인 후 릴리스, 이전 판은 복원 가능 |

근거: ECLASS 관리 화면 및 가이드 상기 URL; 검토 도구 사례: https://vocbench.uniroma2.it/doc/user/alignment_validation.jsf ; https://docs.topquadrant.com/classic/latest/user_guide/guidance_specific_to_asset_collection_type/working_with_crosswalks/index.html ; SSSOM: https://mapping-commons.github.io/sssom/1.0/Mapping/

## 3. 프로세스 플랜트·디지털 트윈에서 확인되는 실무 간격

### 3.1 CFIHOS: 운영용 데이터와 역사/계보 포함 데이터를 나누는 사례

IOGP가 관리하는 JIP36 CFIHOS(Capital Facilities Information Handover Specification)의 공식 표준 배포 페이지에 따르면 2025년 11월 2.0 주요 릴리스에서는 Core RDL과 Extended RDL을 구분한다. Extended에는 종료된 항목 및 항목의 provenance가 포함된다. Core에서는 종료 항목을 제외하며, 배포 문서는 계층 및 tag–equipment 관계 수정, 단위 표준 정렬, ISO 14224 관련 보강도 기록한다. 무료로 받을 수 있는 Core Excel/CSV, Extended Excel, 데이터 사전/모델, 구버전 1.5.1/1.5/1.4.1, 영중 이중언어 문서가 제공된다. 수치는 문서 릴리스 번호 및 발행일이다. 출처: https://www.jip36-cfihos.org/cfihos-standards/

우리 적용: 현재 엔진이 참조하는 작은 현행 뷰와 역사·폐기·거절 근거까지 가진 완전 원장을 같은 보존 정책 아래 운영한다. Core를 export했다고 해서 Extended에 해당하는 이력이 자동 복구된다고 가정하지 않는다. CFIHOS의 분류 마이그레이션 precision/recall, 논리 coherence, 한영 온톨로지 정렬 자동 처리율: not found. ISO 15926-6 자체가 행정 이력을 범위 밖에 둔다는 점과 함께 보면 기술 정의 검증과 변경관리의 분리는 특히 중요하다. 출처: https://www.iso.org/standard/84301.html ; https://www.jip36-cfihos.org/cfihos-standards/

CFIHOS의 무료 과거 릴리스는 실제 제조 인접 공개 holdout 자료 후보이지만, 릴리스가 여러 개 존재한다는 사실만으로 고의 충돌 동치가 준비된 정답지가 있다는 결론을 내리지 않는다. 별도의 정답/충돌 fixture가 필요하다.

### 3.2 실제 석유화학 자산의 AAS 구현 사례

Kaya, F.; Şanlı, E.; Albayrak, Ö.; Ünal, P.; Kirci, P. (2025), Asset Administration Shell Tool Comparison: A Case Study with Real Digital Twins Used in Petrochemical Industry, Sensors 25(7), 1978, DOI https://doi.org/10.3390/s25071978 ; 공개 초록/서지 https://pubmed.ncbi.nlm.nih.gov/40218491/ ; 원문 https://www.mdpi.com/1424-8220/25/7/1978 .

연구진은 4개 AAS 구현(AASX server, Eclipse BaSyx, FA³ST, NOVAAS)을 비교하고 실제 EO/EG 설비의 흡수 및 stripping 컬럼을 역사 측정 데이터로 표현했다. 측정량·단위 개념 설명을 IEC 61360에 맞추고 ECLASS 14.0의 mass flow rate와 t/h 예시를 사용했다. 같은 semanticId를 쓰더라도 서로 다른 submodel ID를 발급해 자산별 인스턴스를 유지했다. 배포 테스트의 예는 단일 AAS 파일의 설명에 대한 총 400회 GET 요청/20초, 산술 평균 20 요청/s(요청 수/초)이다. 이는 배포 부하이지 온톨로지 매핑 처리량이 아니다. 연구의 자체 비교 결과를 제조 ontology alignment F1, 비용 절감, 보정 성능으로 전용하지 않는다. 원문 표의 별도 정렬 정답 검증: not found. MDPI 본문 직접 재열람은 429, PMC는 브라우저 확인 페이지였으므로 검색에서 제공된 원문 구절과 PubMed 서지를 대조한 범위이며 모든 실험표를 검증했다는 뜻은 아니다. 출처: 위 DOI 및 원문, §2, §3, §4.

이 사례에서 중요한 실무 교훈은 자동 매칭 점수보다 다음이다. 공통 의미 ID를 사용하더라도 센서/컬럼의 인스턴스 ID는 달라야 한다. 현장 태그에 표준 개념이 없는 경우 새 로컬 ConceptDescription을 만들고 원본 태그의 계보와 단위를 연결한다. 표준을 채택했다는 이유로 모든 로컬 개념을 외부 클래스에 억지로 넣지 않는다.

### 3.3 반도체와 공통 물리의 사례별 적용(설계 예)

SEMI 공개 표준 목록은 장비 CEM(E120), 장비 자기 기술(E125), EDA common metadata(E164), 장비 데이터 사전(E172) 등의 역할을 구분한다. E30/GEM과 E5/SECS-II는 통신 모델과 메시지 표현을 구별한다. 출처: https://www.semi.org/en/products-services/standards/information_and_control ; https://www.semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards

우리의 12공정에서 동일한 '온도'라는 단어를 설비의 제어 설정값, 센서 관측값, 재료 온도 상태 및 모델 예측값에 공통 라벨로 둘 수 있다. 하지만 의미 ID·관계·단위·시간·관측/예측 출처는 분리한다. 예를 들어 actualTemperature(measured asset,time)와 targetTemperature(recipe,step)는 다른 인자 역할을 가진다. 공통 물리 엔진의 시뮬레이션 결과와 실제 센서 로그를 같은 자산 ID에 붙이더라도 출처/측정 조건 및 예측 여부를 지우지 않는다. 이는 위 SEMI·OPC UA·AAS 역할 구분에 기반한 설계 제안이지 SEMI E164의 개별 공리 요구사항이라고 주장하지 않는다. 출처: https://reference.opcfoundation.org/specs/OPC-10000-8/5.6.4 ; https://industrialdigitaltwin.io/aas-specifications/IDTA-01001/v3.1/annex/general.html

## 4. 벤더 및 공개 도구: 후보 생성·검토·배포의 실제 기능

### 4.1 매핑 관리 도구 비교

| 도구/문서 | 확인한 기능 | 위험 및 우리 적용 |
|---|---|---|
| TopBraid EDG 9.4 Crosswalk | 별도 From/To 컬렉션과 타입, 다대다 매핑, 기본 crosswalk:closeMatch, 사용자 술어 지정, fuzzy label 후보, CSV export 및 원본 변경에 따른 오류 보고 | 기본값을 OWL 동치로 바꾸지 않음. 한 crosswalk에 술어 하나라는 제약 때문에 관계 타입별 컬렉션 또는 별도 assertion 원장을 고려. 라이선스/구성에 따라 기능 사용 가능. https://docs.topquadrant.com/classic/latest/user_guide/guidance_specific_to_asset_collection_type/working_with_crosswalks/index.html |
| TopBraid EDG 9.4 workflow | 공식 production copy와 분리된 작업본, 역할별 검토·승인/반영 | 매핑 승인 권한을 원본 편집 권한과 분리. 벤더 용어집 기능은 독립 OWL 검증을 증명하지 않음. https://docs.topquadrant.com/classic/latest/introduction/index.html |
| VocBench Alignment Validation | INRIA Alignment 파일 또는 외부 매칭 시스템 결과 불러오기, 출발/도착·제안 관계·신뢰도·accept/reject/error, 관계와 OWL/SKOS 매핑 술어 재지정, 검토 snapshot export, plain triples 반영 | 관계와 상태의 화면 표현을 참고. 임계값 기반 일괄 수락·Apply to ontology는 우리 논리 배포 전에 비활성화. plain triples만 export하면 별도 원장의 근거 필드가 없어질 수 있으므로 왕복 검사. https://vocbench.uniroma2.it/doc/user/alignment_validation.jsf |
| SSSOM 1.0 + sssom-py | 공개 매핑 교환 모델 및 Python 도구 | 계약의 최소 교환 포맷; 전체 리뷰/버전 holdout/논리 검증은 별도. https://mapping-commons.github.io/sssom/1.0/ ; https://github.com/mapping-commons/sssom-py |
| OAEI MELT + LogMap | 공개 matcher 평가 인프라와 logic-based matcher | 후보 생성 및 대조 팔, 자동 repair 제거 근거도 저장. 사용 제품의 정확도 검증을 대신하지 않는다. https://dwslab.github.io/melt/matcher-evaluation ; https://github.com/ernestojimenezruiz/logmap-matcher |
| ROBOT/Protégé | 공개 OWL 편집·추론 검사 도구 | 원본 복사본과 승인된 bridge를 검사하는 독립 단계로 사용. https://robot.obolibrary.org/reason ; https://robot.obolibrary.org/explain ; https://protege.stanford.edu/ |

TopBraid와 VocBench의 상세 매핑 화면은 단순 논문 알고리즘과 달리 인간이 관계를 고치고 승인할 수 있는 산출물이 있다는 점에서 유용하다. 반대로 벤더의 자동 후보 생성·일괄 승인 기능이 존재한다는 사실을 안전성 실증으로 해석하면 안 된다. 특히 구버전 TopBraid EDG 7.1 문서에는 100% confidence 매핑 자동 수락 옵션도 소개되어 있었다. 이는 도구 옵션이지 실제 정답 확률 1을 보장하는 수치가 아니다. 출처: https://edg-documentation-version-7-1.github.io/user_guide/guidance_specific_to_asset_collection_type/working_with_crosswalks/index.html . 이번 도입안은 이 옵션을 논리 승격에 사용하지 않는다. 벤더별 공장 도입 수/리뷰 시간/충돌 회피율/SSSOM 완전 변환 테스트: not found.

### 4.2 저장소의 추론과 검증 설정이 안전성에 미치는 영향

Stardog ICV는 SHACL 기반 검증 리포트를 제공하고, 특정 named graph를 대상으로 검증할 수 있다. 기본 validation에서 reasoning은 비활성화되어 있으며 필요하면 활성화할 수 있고, guard mode를 명시적으로 설정하면 제약 위반 트랜잭션을 실패시킬 수 있다. DB 설정 icv.enabled 및 icv.consistency.automatic의 기본값은 문서상 false이며 후자는 reasoning 설정과 결합된다. 출처: https://docs.stardog.com/data-quality-constraints ; https://docs.stardog.com/operating-stardog/database-administration/database-configuration

GraphDB 11.1의 sameAs 최적화는 동치 그룹을 대표 노드로 관리한다. 질의에서 sameAs 확장을 숨기는 설정은 이전에 수행한 추론을 취소하는 것과 다르다. 따라서 화면에서 동일 개체 확장을 줄였다는 이유로 이미 발행한 잘못된 owl:sameAs를 안전하다고 판정해서는 안 된다. 출처: https://graphdb.ontotext.com/documentation/11.1/sameas-optimisation.html

우리 적용(제안):

- 원장 graph, 검색 graph, 임시 merge graph, 활성 bridge graph를 분리하고 접근 권한 및 imports closure도 분리한다. 단순히 named graph 이름만 다르다는 이유로 모든 저장소의 추론 격리가 보장된다고 가정하지 않는다.
- 사전 검증은 explicit 데이터(필수 필드/버전/출처) 검사와 추론 포함 검사를 별도로 기록한다. SHACL conformity는 OWL coherence와 동치가 아니다.
- 검증에 사용한 reasoner 및 profile, 데이터셋/설정/활성 graph를 manifest에 남긴다. 운영에서 같은 설정을 썼는지 확인한다.
- 시간 초과/메모리 오류/unsupported profile/누락 import는 통과가 아니라 unknown(배포 금지). 의도하지 않은 공리가 활성화됐다면 화면에서 숨기지 말고 원인을 제거한 새 bridge를 발행하고 이전 snapshot으로 복원한다.

출처: https://docs.stardog.com/data-quality-constraints ; https://graphdb.ontotext.com/documentation/11.1/sameas-optimisation.html ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/owl2-direct-semantics/

### 4.3 SSSOM과 산업 변경 계획의 연결

Matentzoglu, N.; Balhoff, J. P.; Bello, S. M.; et al. (2022), A Simple Standard for Sharing Ontological Mappings (SSSOM), Database, baac035, https://doi.org/10.1093/database/baac035 . 명세 고정: https://mapping-commons.github.io/sssom/1.0/ ; Mapping 클래스 https://mapping-commons.github.io/sssom/1.0/Mapping/ . SSSOM은 표준화된 매핑 교환을 지원한다. 다음 표는 ECLASS/AAS와 연결하기 위한 **프로젝트 프로파일**이며 모든 필드를 표준 필수라고 주장하지 않는다.

| 기존 산업 데이터 | SSSOM 1.0으로 연결 | 로컬 확장(명세 밖) |
|---|---|---|
| ECLASS source/target release, concept ID | subject_id, object_id, subject_source_version, object_source_version, subject_source, object_source | 원본 전체 release IRDI, artifact hash |
| AAS semanticId/reference 및 entity kind | subject_type, object_type, label 및 ID | 참조 타입·키 전체·model version, namespace |
| mapping plan | mapping_set_id, mapping_set_version, license | plan revision, status, owner, valid_from/to, rollback ID |
| 관계/정당화 | predicate_id, predicate_modifier, mapping_justification | transform kind(MOVE/SPLIT...), condition DSL, value/unit map |
| 검토자·근거·도구 | author_id, reviewer_id, mapping_source, mapping_tool, mapping_tool_version, see_also, confidence, similarity_score | 실제 독립 판정 레코드, 문서 페이지/해시, calibration ID |
| 산출된 활성 공리 | 해당 SSSOM 원장 레코드 참조 | bridge_axiom_id, approval log, reasoner report, decision revision |

설명: SSSOM의 confidence나 justification은 판단 메타데이터이며 OWL 논리 공리를 약하게 만들어주지 않는다. 동치 후보를 아직 검토 중이라면 predicate_id가 owl:equivalentClass여도 assertion 객체 속의 값으로 보존하고 실제 원본 사이의 동치 triple은 배포하지 않는다. 표준의 세부 필수 여부는 명세를 따른다; 로컬 프로파일은 추가 필수 조건을 적용한다. 출처: https://mapping-commons.github.io/sssom/1.0/Mapping/ ; https://doi.org/10.1093/database/baac035 ; https://www.w3.org/TR/owl2-direct-semantics/

형식 의미론 최소 규칙: 클래스 A≡B이면 해석 I에서 A^I=B^I; A⊑B이면 A^I⊆B^I; 속성 p≡q는 관계 외연 p^I=q^I; 개체 sameAs는 동일 개체를 지칭한다. 두 클래스나 관계 이름이 같아도 정의·인자·버전이 다를 수 있다. 검색 근사에는 SKOS closeMatch 등을 사용하며 이를 논리 equivalentClass 또는 sameAs로 자동 변경하지 않는다. IDTA/ECLASS 자료에서 검색/변환과 제약을 구분하는 방식과 일치하는 안전 정책이다. 출처: https://www.w3.org/TR/owl2-direct-semantics/ ; https://www.w3.org/TR/skos-reference/ ; https://industrialdigitaltwin.io/aas-specifications/IDTA-01001/v3.1/annex/general.html

## 5. 평가 지표: 운영 의사결정이 가능한 분모로 바꾸기

모든 비율은 무차원이고 기본 범위 [0,1]이다. 백분율은 100을 곱한다. 분모 0인 지표는 undefined(not found/NA)로 별도 표시하고, 무출력 팔을 성공으로 처리하지 않는다. 외부 제품의 기본값은 참고하되 우리 데이터의 목표값을 미리 보편적 표준이라고 정하지 않는다.

### 5.1 관계별 정렬과 리뷰 업무량

독립 심사로 확정한 정답 집합 G와 시스템이 실제 출력한 M을 정의한다. 각 원소는 (source ID, source release, predicate 및 방향, target ID, target release, condition scope)이다. 후보 한 쌍을 찾더라도 술어 방향 또는 적용 버전이 틀리면 관계 정답이 아니다.

$$
TP_r=|M_r\cap G_r|,\quad FP_r=|M_r\setminus G_r|,\quad FN_r=|G_r\setminus M_r|
$$

$$
P_r=\frac{TP_r}{TP_r+FP_r},\quad R_r=\frac{TP_r}{TP_r+FN_r},\quad
F_{\beta,r}=\frac{(1+\beta^2)P_rR_r}{\beta^2 P_r+R_r}.
$$

r은 equivalence/subclass 방향/superclass 방향/overlap/inverse/conditional 등 사전에 정의한 술어 타입, TP/FP/FN은 매핑 주장 건수, β는 recall의 상대 가중을 조절하는 무차원 매개변수. F1에서는 β=1, precision 중시 보조 지표 F0.5에서는 β=0.5. Micro는 각 타입의 건수를 먼저 합산한 뒤 같은 공식을 적용; macro는 사전에 포함한 유효 타입별 점수의 산술평균으로 보고한다. 관계별 지원 정답 수(support=TP+FN), 판정 대상 수, unknown/미심사 수를 함께 표시한다. 구현 근거: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html ; 비교 데이터: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html

후보 심사의 운영 비용(제안)도 측정한다. T_review = Σ_i t_i (분), H_review = T_review/N_decided (분/확정 매핑), throughput = N_decided/T_review (건/분), unresolved_rate = N_unresolved/N_reviewed. t_i는 각 후보 검토에 실제 소요된 분; N_decided는 수락 또는 거절로 판단 확정된 행 수, N_reviewed는 담당자 검토 행 수. 심사를 생략해 빠른 결과가 나오는 방법과 실제 작업 시간을 구분한다. ECLASS 및 VocBench가 보여 주는 수작업 검토 단계에서 측정하도록 제안한다. 제조 분야 실제 평균 검토 분/건 및 목표 건/일: not found. 출처: https://vocbench.uniroma2.it/doc/user/alignment_validation.jsf ; https://eclass.eu/fileadmin/Redaktion/pdf-Dateien/Wiki/ECLASS-Guide-30-Mapping_between_ECLASS_Releases.pdf

### 5.2 운영 release gate: 정합성과 보수성

O0는 고정된 원본과 필요한 공통 imports의 합집합, B는 승인 논리 브리지 공리 집합, O1=O0∪B. U(O)={C: C는 owl:Nothing 제외 검사 대상 named class, O ⊨ C⊑⊥}. 원본 및 병합 모두 consistency 검사를 통과한 경우에만 U와 다음 차이를 의미 있게 보고한다.

$$
\Delta U=U(O_1)\setminus U(O_0),\quad
R_{unsat}=|\Delta U|/N_{class},\quad
R_{conflict}=N_{detected}/N_{injected}
$$

N_class는 고정된 병합 전 검사 대상 named class 수, N_detected는 미리 주입한 유해 매핑 조합 중 격리되고 적절한 충돌/버전 사유가 기록된 수, N_injected는 독립 정답이 있는 유해 조합 수. 우리 제안 hard gate는 |ΔU|=0, 새 consistency 실패 0, 시험의 R_conflict=1, 그리고 기존 U도 별도 보고/격리하는 것이다. 0/1은 표준 업계의 경험적 임계값이 아니라 위험에 맞춘 배포 계약이다. 이유: https://www.w3.org/TR/owl2-direct-semantics/ ; OAEI Conference의 실제 위반 표 https://oaei.ontologymatching.org/2025/results/conference/ ; 운영 트랜잭션 검증 참고 https://docs.stardog.com/data-quality-constraints

보수성은 선택한 원본 서명 Σ에서 검사하는 함의 집합 E_Σ(O)로 정의한다. A는 독립 승인한 신규 함의 allowlist.

$$
V_{unexpected}=(E_{\Sigma}(O_1)\setminus E_{\Sigma}(O_0))\setminus A.
$$

검사한 함의의 수 및 종류(클래스 포함, 속성 역할, 개체 정체성, 핵심 업무 질의)를 표시하고 |V_unexpected|=0을 요구한다. 제한된 entailment suite의 0은 완전한 보수성 증명과 다르다. 옳은 새 함의까지 모두 금지하는 것이 아니라 미승인 함의가 생기지 않도록 한다. 출처: https://oaei.ontologymatching.org/2025/results/conference/ ; https://www.w3.org/TR/owl2-direct-semantics/

계보 점검은 mapping ID 단위로 한다. C_prov=N_restorable/N_approved (승인 매핑 중 모든 의무 필드 및 근거 locator·원본 release가 round-trip 뒤 원래 값으로 복원되고 실제 원본에 해석되는 건수/승인 매핑 수). C_prov=1 제안. 단지 URL 필드가 비어 있지 않은지뿐 아니라 문서·버전·내용의 연결 관계까지 검사한다. 벤더 plain mapping triples와 richer snapshot의 차이 및 SSSOM 교환 필드가 근거다. 출처: https://vocbench.uniroma2.it/doc/user/alignment_validation.jsf ; https://mapping-commons.github.io/sssom/1.0/Mapping/ ; https://www.jip36-cfihos.org/cfihos-standards/

### 5.3 confidence: 산업 화면의 점수와 관측 확률을 구분

p_i는 해당 relation/방향/버전/문맥 주장 전체가 옳을 보정된 확률, y_i는 독립 정답(옳으면 1, 틀리면 0), N은 확정 정답이 있는 독립 테스트 매핑 수. 원시 similarity score는 p_i로 간주하지 않는다.

$$
BS=\frac{1}{N}\sum_{i=1}^N(p_i-y_i)^2,\quad
ECE=\sum_{b=1}^B\frac{n_b}{N}|\bar p_b-\bar y_b|.
$$

B는 확신도 bin 수, n_b는 해당 bin의 평가 사례 수, p̄_b는 예측 평균, ȳ_b는 실제 양성 비율. 빈 bin은 제외하고 B·bin 경계 및 각 n_b를 보고한다. Brier와 ECE는 낮을수록 해당 정의상 작다. Brier는 calibration만이 아니라 분별력 및 데이터 불확실성에도 영향을 받으므로 reliability curve와 같이 해석한다. scikit-learn 공개 calibration_curve의 n_bins 기본값은 5이며 균일 구간이 기본이지만 표본·도메인에 맞춰 고정하고 실제 데이터에 조정해야 한다. 근거: https://scikit-learn.org/stable/modules/calibration.html ; https://scikit-learn.org/stable/modules/generated/sklearn.calibration.calibration_curve.html

점수 보정 예: logistic(sigmoid) 또는 isotonic calibration을 독립 calibration set에서 적합한다. 문서에 정의된 기능을 활용하되 실제 제조 relation별 좋은 방법이나 universally safe threshold는 not found. 세트 분리는 같은 원본/대상 family, 동일 정의에서 파생된 문서, 버전 인접쌍에 의한 누출을 방지하도록 그룹 단위로 고정한다.

$$
Coverage(\tau)=|\{i:p_i\ge\tau\}|/N,\quad
Risk(\tau)=\sum_{i:p_i\ge\tau}(1-y_i)/|\{i:p_i\ge\tau\}|.
$$

τ는 자동 심사 후보 분류용 확률 기준(무차원). 실제 승격은 별도 hard gate를 통과해야 한다. 관측된 0 오류도 미래 오류 확률 0의 증거가 아니다. 0 오류 n개에 대해 독립 동질 Bernoulli를 가정한 95% 단측 상한은 u=1−0.05^(1/n); 예컨대 n=100이면 약 2.95%, n=300이면 약 0.994%이다(수학적 도출, 산업 실측 아님: (1−u)^n=0.05). 관계·버전·공장별 오류가 상관되면 이 계산은 그대로 적용할 수 없다. 업계 공인 τ=0.90/0.95/1.0 합격 규칙: not found. 관련 운영 근거: https://scikit-learn.org/stable/modules/calibration.html ; https://vocbench.uniroma2.it/doc/user/alignment_validation.jsf

## 6. OAEI 2025 수치: 공장에서 쓸 수 있는 것과 없는 것

지정 출처를 확인했다. OAEI 2025 공식 결과 인덱스: https://oaei.ontologymatching.org/2025/results/ . 2025년 캠페인 자체의 결과를 고정하고 2026년과 혼용하지 않는다. Abd Nikooie Pour, M.; Blomqvist, E.; Giesteira Cotovio, P.; et al., 2025, Results of the Ontology Alignment Evaluation Initiative 2025, OM 2025, CEUR Workshop Proceedings 4144, pp.105–139, https://ceur-ws.org/Vol-4144/om2025-oaei-paper0.pdf (서지 및 기존 일반 보고서 교차 확인; 이번 보고서는 공식 HTML 수치를 중심으로 하고 종합 PDF 표 전체를 재검토하지 않았다).

### 6.1 제품 분류: 실제 표준 이름이 포함된 벤치마크도 성적 편차가 매우 크다

Beyond Equivalence 공식 웹 페이지는 산업 분류 5종(ECLASS–GPC, ECLASS–UNSPSC, ETIM–ECLASS, GPC–UNSPSC, GPC–UNSPSCplus)과 STROMA/TaSeR 5종을 평가한다. 전통 지표는 술어까지 정확한 정렬을, isAmong은 양쪽 클래스의 descendant covering set을 이용하여 포함/중첩에 대한 부분 점수를 허용한다. 주최 측은 대다수 참가자의 비동치 지원이 제한적이고 MDMapper가 superclass/subclass/overlap도 다룬다고 보고한다. 출처: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html

현장 선택에 필요한 대표 행만 다시 확인했다. 아래 단위는 %이며, 서로 다른 매핑 쌍을 합친 macro는 공식 보고값이다.

| 시스템/쌍 | P | R | F1 | F1* (isAmong) | 해석 |
|---|---:|---:|---:|---:|---|
| MDMapper, 산업 5종 macro | 29.74 | 5.87 | 9.13 | 12.66 | 2025 산업 분류의 전반적인 자동 정렬 한계 |
| LogMap-bio, 산업 5종 macro | 36.49 | 5.03 | 7.88 | 8.49 | 의료 특화 이름이 공장 적합성을 보장하지 않음 |
| MDMapper, ETIM–ECLASS | 96.77 | 28.55 | 44.09 | 39.50 | 높은 P와 낮은 R 동시 존재 |
| MDMapper, ECLASS–UNSPSC | 11.56 | 0.11 | 0.21 | 5.56 | 같은 ECLASS라도 상대 사전이 달라지면 크게 달라짐 |

모든 수치: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html . 실무 관점에서 96.77%를 전체 제조 공통 ontology precision으로 전이할 수 없다. 분류 표준 간 정렬이지 물리 공리·공정 조건·실행 레버·측정 근거까지 포함하는 정렬이 아니다. 관계별 각각의 P/R/F1 공식 분리표(≡, ⊑, ⊒, overlap, inverse, conditional): not found. Raw alignment 다운로드 링크는 결과 페이지에 있다. 이를 실제로 재실행하거나 reference별 술어 행을 전수 재계산한 결과: not found.

isAmong의 개념적 계산은 각 클래스 c에 대해 참조 집합 G_c, 예측 집합 M_c를 만들고 P_c*=|G_c∩M_c|/|M_c|, R_c*=|G_c∩M_c|/|G_c|, F1_c*를 산출하여 양쪽 방향을 평균하는 방식이다. c는 분류 클래스, 집합 원소는 대응 descendant 클래스 ID, 지표 무차원. 공식 구현의 covering 및 평균·결측 처리를 따라야 한다. 이 부분점수가 유사한 분류의 탐색에는 도움이 되어도 공리 의미의 오류를 상쇄하지 못하므로 논리 승격 합격에는 사용하지 않는다. 공식 설명: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html

### 6.2 의료/일반/지식 그래프 결과의 사용 조건

| 도메인/관계 범주 | 확인한 2025 보고값 | 현장 전이 제한 | 출처 |
|---|---|---|---|
| Anatomy 클래스 동치 | Matcha F1=0.941; 전체 11 시스템 중 coherent alignment 생성 시스템 4개 | 높은 F1과 논리 안전은 다른 평가; 제조 승인 기준 아님 | https://oaei.ontologymatching.org/2025/results/anatomy/ |
| Conference 클래스/속성 동치의 crisp 평가(표의 instance-to-any 및 owl:Thing-to-any 제외) | LogMap P=0.76,R=0.56,F1=0.64. LSMatch 및 LogMap 각각 21 alignment 중 incoherent 0; conservativity 위반 총수 각각 2와 21 | 불충족 0만으로 새로운 원치 않는 함의 0이 되지는 않음; reference 포함 범위 제한 | https://oaei.ontologymatching.org/2025/results/conference/ |
| KG track, memoryalpha-memorybeta, LogMap | property 출력 0, property F1 0.00; instance P=0.89,R=0.76,F1=0.82 | 관계와 개체를 통합 평균하면 관계 미지원이 숨겨짐; 제조 자산 ID 근거와 다름 | https://oaei.ontologymatching.org/2025/results/knowledgegraph/ |
| Bio-ML 의료 클래스 동치 | 공식 2025 페이지는 global matching 및 local ranking을 구분; 준지도는 30% train/70% test, 비지도는 전체 reference test. 일반 보고서의 2025 원표 NCIT–DOID BERTMap 비지도 F1=0.883, MRR=0.959; 이번 조사에서도 공식 분리 평가 설명 재확인 | MRR는 후보 순위이며 전체 관계 정확도가 아님. 직접 제출은 신뢰 기반; 의료 사전의 정교한 구조/데이터 분할을 제조로 일반화하지 못함 | https://liseda-lab.github.io/OAEI-Bio-ML/2025/index.html ; https://bio-ml.oaei-ml.org/2025/index.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X056/webgpt.md |
| Bio-ML subsumption | 2025 개별 관계 global P/R/F1 공식 분리표: not found. 기존 보고서에서 확인한 2022 원연구의 ranking NCIT–DOID BERTSubs(IC) 70% test MRR=0.618, Hits@1=0.496은 2025 수치가 아님 | ranking용 후보 선택 성능이지 논리 포함 승격 성능 아님 | He, Y.; Chen, J.; Dong, H.; Jiménez-Ruiz, E.; Hadian, A.; Horrocks, I. (2022), ISWC 2022, https://www.cs.ox.ac.uk/files/14099/BioML_ISWC_2022.pdf ; https://liseda-lab.github.io/OAEI-Bio-ML/2025/index.html |
| Circular Economy | 공식 결과 설명은 CEON–BiOnto 등의 문자열 매칭 오탐 및 의미 확인 필요를 지적. JS 표의 이번 직접 수치 검증: not found | 제조 인접 용어도 문자열만으로 정렬 불가 | https://oaei.ontologymatching.org/2025/results/ce/ |

MRR=(1/Q)Σ_j1/rank_j, Hits@k=(1/Q)Σ_j1[rank_j≤k]; Q는 정답이 있는 랭킹 질문 수, rank_j는 첫 정답 순위(1부터 시작, 미등장 역수 0), k는 평가 cutoff, 무차원. 원래 ranking 데이터셋의 복수 정답 규칙을 적용한다. 출처: https://liseda-lab.github.io/OAEI-Bio-ML/2025/index.html ; https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval

### 6.3 공개 자원을 어떤 순서로 받아 검증할지

| 우선도 | 공개 결과/자료 접근 | 우리 현장 사용 |
|---|---|---|
| 1 | Beyond Equivalence: https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html (raw results 링크) | ECLASS/ETIM 등 분류 후보, 술어별 재채점 |
| 1 | Conference: https://oaei.ontologymatching.org/2025/results/conference/ ; https://oaei.ontologymatching.org/2025/results/conference/eval.html | class/property, coherence 및 새 함의 비교 |
| 2 | Anatomy: https://oaei.ontologymatching.org/2025/anatomy/ ; https://oaei.ontologymatching.org/2025/results/anatomy/ ; Bio-ML: https://liseda-lab.github.io/OAEI-Bio-ML/2025/index.html | 기본 matching 회귀 및 rank/global 분리 |
| 2 | KG: https://oaei.ontologymatching.org/2025/results/knowledgegraph/ ; Circular Economy: https://oaei.ontologymatching.org/2025/results/ce/ | 인스턴스/속성 분리, 산업 인접 재료/자산 |
| 2 | MultiFarm: https://oaei.ontologymatching.org/2025/results/multifarm/ ; Complex: https://oaei.ontologymatching.org/2025/results/complex/ ; Interactive: https://oaei.ontologymatching.org/2025/results/interactive/ | 한영 전이 한계, 복합 규칙, 사람 심사 |
| 3 | Digital Humanities·Archaeology multilingual·Pharmacogenomics 및 기타 트랙: https://oaei.ontologymatching.org/2025/results/ | 전문어·다항 관계 참고; 인덱스에 직접 링크 없는 상세 결과는 not found |
| 1(별도 산업 데이터) | CFIHOS 2.0/과거 RDL: https://www.jip36-cfihos.org/cfihos-standards/ | 실제 릴리스 간 변경 비교·정답 주석 후보 |
| 1(교환) | SSSOM 1.0: https://mapping-commons.github.io/sssom/1.0/ ; https://github.com/mapping-commons/sssom-py | 매핑 원장 import/export의 검증 |

표는 실제 다운로드/재현 완료가 아닌 접근 경로와 시험 계획이다. ECLASS 정식 전체 데이터/교환 파일은 배포 경로와 라이선스 확인 필요. 공개 가이드 접근과 제품 데이터의 무료 재배포 권한을 혼동하지 않는다. 2025 benchmark의 전체 raw 실행 성적과 한영 제조 관계별 production 성적은 not found.

## 7. 검색과 근거 판정을 산업 평가 방식으로 분리

### 7.1 실제 평가 도구가 요구하는 입력

Elastic의 _rank_eval은 대표 검색 쿼리와 사람이 평가한 문서 목록으로 검색 순위 품질을 평가한다. 출처: https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval . AWS Bedrock RAG evaluation은 retrieve-only와 retrieve-and-generate를 구분하고 context relevance/coverage, faithfulness, citation precision/coverage를 별개 지표로 다룬다. 공개 prompt 데이터셋 문서는 .jsonl 형식, 작업당 최대 1,000 prompts, retrieve-and-generate 최대 5 turns, retrieve-only 한 turn을 설명한다. 이는 특정 서비스 입력 제한이지 권장 gold 표본 수가 아니다. 또한 referenceResponses는 기대 답변 텍스트이고, referenceContexts는 기대 회수 passage로 구분한다. 출처: https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html ; https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-prompt.html ; https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-prompt-retrieve.html

벤더의 LLM-as-judge 평가나 검색 엔진 점수를 독립 정답으로 사용하지 않는다. AWS는 human worker 모델 평가와 LLM 평가를 구별하고 기업 직원·분야 전문가를 human worker로 활용할 수 있음을 안내한다. 출처: https://docs.aws.amazon.com/us_en/bedrock/latest/userguide/evaluation.html . 우리 경우 평가자는 제안 알고리즘의 identity와 confidence를 보지 않고 원문 및 버전을 보고 판단하도록 한다. 두 평가자가 독립적으로 판정하고 불일치 시 제3 검토 또는 미결로 두는 것은 본 프로젝트의 제안이지 서비스 의무사항이 아니다.

### 7.2 우리 연구 자료집의 세 종류 정답 파일

| gold 파일 | 기본 행 | 판정 클래스/주의 |
|---|---|---|
| alignment_gold | source IRI+release, predicate, target IRI+release, condition, evidence, judge | equivalent/subsumption/inverse/overlap/conditional/none/unknown. 오답과 미심사를 분리 |
| query_document_gold | query ID, query text+언어+as_of, document ID+version, relevance grade, assessor | 0 무관, 1 관련 있으나 부족, 2 직접 관련(제안 등급); 과거 질의는 당시 문서가 정답일 수 있음 |
| claim_evidence_gold | claim ID+revision, evidence doc/span/table/version+locator, scope/units, judgment, judge | supports/refutes/conditional/insufficient/unresolved. 보고서 자체 관련성은 주장 지지와 다름 |

근거: https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval ; https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html ; https://mapping-commons.github.io/sssom/1.0/Mapping/ . 위 등급과 스키마는 제안이다. 실제 independently judged 한국어/영어 정답 수와 합의도: not found.

합성 평가 질문 예: 과거 연구 보고서가 '정지 비용'에 대해 맞는 자료를 찾았는가? 그 자료가 실제로 특정 버전의 정책 효과를 지지하는가? 측정 기간, 기준판, 시드/샘플 수, 비용 분모와 지표 정의가 다르면 문서가 관련되어도 증거는 conditional/insufficient가 된다. '미결' 주장에 관련된 여러 보고서가 있어도 임의의 동치나 확정 근거를 생성하지 않는다. 제안한 예시로서 제품 실측이 아니다.

### 7.3 운영 수식

q의 독립 정답 관련 문서 집합 D_q, 반환 상위 k 집합 R_qk (순위별 문서/버전 중복 제거, 원래 평가 정책 고정):

$$
P@k=|D_q\cap R_{qk}|/k,\quad R@k=|D_q\cap R_{qk}|/|D_q|,
$$
$$
DCG@k=\sum_{j=1}^k\frac{2^{rel_j}-1}{\log_2(j+1)},\qquad nDCG@k=DCG@k/IDCG@k.
$$

rel_j는 독립 심사 등급, IDCG는 같은 평가 후보에서 이상적 순위의 DCG, k는 실제 반환 요청 수(부족하면 빈 슬롯 0), q의 평균과 각 query type별 성적을 별도 보고. 미심사 문서를 오답으로 자동 확정하지 않고 judged coverage를 병기. Elastic rank evaluation에서 쓰는 IR 계열 지표를 우리 고정 등급에 맞춰 정의한 것이다. 출처: https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval

claim–evidence의 지원 precision은 (독립 정답이 supports인 제출 지원 쌍 수)/(시스템이 supports라 주장한 심사 완료 쌍 수), recall은 (동일 분자)/(독립 정답 지원 쌍 전체 수). refutes·conditional·insufficient도 같은 방식으로 별도 평가한다. Citation completeness = 유효한 독립 근거가 붙은 검증 가능 답변 주장 수/검증 가능 답변 주장 전체 수. Citation precision = 올바른 source span과 scope를 가진 인용 연결 수/판정한 인용 연결 수. 이 비율들은 자체 제안 정의이고 AWS의 LLM 채점식과 동일하다고 주장하지 않는다. 출처: https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html

평가자 간 일치(고정된 두 평가자, 배타적 범주) κ=(p_o−p_e)/(1−p_e); p_o는 합의 건수/함께 판정한 전체 건수, p_e=Σ_c p_1(c)p_2(c)로 각 판정자의 범주별 비율 곱의 합. 1−p_e=0이면 정의 불가. 낮은 κ일 경우 정의를 개선하되 holdout의 정답을 모델 성적에 유리하게 바꾸지 않는다. κ 또는 적정 표본 수에 대한 제조 현장 고유 목표: not found. 판정 계약의 독립성 및 불일치 기록을 위한 자체 통계 정의.

## 8. 보류 버전 병합 시험: 실제 실행한 합성 산업 릴리스 예제

### 8.1 시험 목표 및 범위

실제 ECLASS/CFIHOS 제품 분류 자체의 OWL 공리를 받아 충돌을 조작한 것이 아니다. ECLASS의 SPLIT/JOIN 비대칭성과 CFIHOS의 역사/계보 보존에 영감을 받은, 4개 named class의 별도 합성 버전 파일을 메모리 RDF graph로 만들었다. 자료 출처: https://eclass.eu/fileadmin/Redaktion/pdf-Dateien/Wiki/ECLASS-Guide-30-Mapping_between_ECLASS_Releases.pdf ; https://www.jip36-cfihos.org/cfihos-standards/ . 테스트 데이터와 수치는 자체 합성/실행값이다.

A v1: A.Special⊑A.Legacy.
B v1: B.Generic, B.Other 두 클래스, 별도 배타 공리 없음.
B v2(보류 버전): 동일 클래스 ID를 유지하되 Generic⊓Other⊑⊥를 추가. 실제 사전에서 같은 IRI 유지가 항상 허용된다는 뜻이 아니다. 이 테스트는 부정확한 재사용을 검출하려고 설계한 고의 변화다.

승인 이력 m1: A.Legacy≡B.Generic (A v1/B v1).
고의 오류 m2,m3: A.Legacy≡B.Generic 및 A.Legacy≡B.Other (A v1/B v2). 각각 version/근거 필드가 있어도 동시에 사용하면 충돌.
안전 후보 m4,m5: B.Generic⊑A.Legacy, B.Other⊑A.Legacy (A v1/B v2) — 합성 정답에 따라 이 방향만 승인.
별도 오류: v1→v2 구버전 재사용, 원장 round-trip에서 evidence 필드 삭제.

4개 클래스에 대해 Boolean membership 2^4=16개 가능한 singleton interpretation을 전수 검사했다. 여기서는 클래스 포함/동치/배타만 존재하므로 클래스 C가 적어도 하나의 허용 membership에서 참이면 비어 있지 않은 해석이 존재한다. 해당 제한된 fragment에서는 이 검사가 named class 충족 가능성을 정확히 결정한다. 일반 OWL DL, 객체/데이터 속성, existential, cardinality, ABox consistency에는 적용할 수 없다. 완전한 OWL reasoner 시험 결과는 not found(실행 환경에 OWLReady2/HermiT/ROBOT 없음). 근거(형식 의미): https://www.w3.org/TR/owl2-direct-semantics/

### 8.2 실제 실행 결과(2026-11-29, Python/RDFLib)

| 실험 팔 | 릴리스·매핑 | 버전/필수 provenance 사전검사 | 불충족 named classes | 결론 |
|---|---|---|---|---|
| baseline-v1 | B v1, 없음 | 통과(빈 세트) | 0 | 기초 정상 |
| baseline-v2 | B v2, 없음 | 통과(빈 세트) | 0 | 기초 정상 |
| historical-v1 | B v1, m1 | 통과 | 0 | 역사 조회 유효 |
| stale-v2 | B v2, m1 재사용 | 실패 | 0 | 논리상 정상이어도 버전 오류로 기각 |
| single-v2 | B v2, m2 단독 | 통과 | 0 | 이 제한 검사는 단독 의미 오류를 증명하지 못함 |
| conflict-v2 | B v2, m2+m3 | 통과 | 4 (Generic, Legacy, Other, Special) | 집합 논리 검사에서 기각 |
| directed-v2 | B v2, m4+m5 | 통과 | 0 | 이 합성 정답의 올바른 방향이 살아남음 |
| full round-trip | m4+m5 메타데이터 직렬화/재파싱 | 2/2 행 원본 필드 복원 | 해당 없음 | 통과 |
| stripped round-trip | 동일 행에서 evidence 제거 | 0/2 행 복원 | 해당 없음 | 기각 |

실행값 해석: ΔU=4(새로 불충족인 대상 4 클래스)인 오류 팔의 R_unsat=4/4=1. safe 팔에서는 0/4=0. 후보가 하나씩 통과한다고 집합이 안전한 것이 아니며 버전 오류는 coherence만으로 못 잡는다. C_prov는 정상 2/2=1, 손실 0/2=0. 여기서 provenance는 필드 값 복원까지이며 실제 외부 URL 해석 가능성은 별도로 시험해야 한다. 두 양성 후보가 남았으므로 이 작은 예제에서는 무조건 모두 거절하는 방법이 아닌지 확인했다. 오류 조합의 실제 전체 생산 분포 또는 견고한 precision/recall 추정은 not found. 외부 벤더를 설치하거나 상용 평가를 시행하지 않았다.

### 8.3 재현 가능한 핵심 코드

아래 코드는 실행한 시험을 축약해 재현하는 완전한 예시(내부 합성 ID만 사용). 핵심 알고리즘은 실제 실행과 동일하다. 외부 저장소를 수정하거나 실데이터를 사용하지 않는다.

~~~python
from itertools import product
from rdflib import Graph, Namespace, RDF, RDFS, OWL, URIRef, Literal

A, B, M = map(Namespace, ["urn:x056:source:", "urn:x056:target:",
                         "urn:x056:mapping:"])
C = [A.Legacy, A.Special, B.Generic, B.Other]

def ont(v):
    g = Graph()
    for c in C:
        g.add((c, RDF.type, OWL.Class))
    g.add((A.Special, RDFS.subClassOf, A.Legacy))
    if v == 2:
        g.add((B.Generic, OWL.disjointWith, B.Other))
    return g

def record(mid, s, p, o, v):
    return dict(id=mid, s=str(s), p=str(p), o=str(o), sv=1, tv=v,
                status="approved", evidence="urn:x056:doc:1",
                reviewer="independent-reviewer")

def gate(rows,v):
    return all(r["sv"]==1 and r["tv"]==v and
               r["status"]=="approved" and r["evidence"] and
               r["reviewer"] for r in rows)

def merge(v,rows):
    g=ont(v)
    for r in rows:
        g.add(tuple(URIRef(r[k]) for k in ("s","p","o")))
    return g

def unsat(g):
    S=list(g.subject_objects(RDFS.subClassOf))
    E=list(g.subject_objects(OWL.equivalentClass))
    D=list(g.subject_objects(OWL.disjointWith))
    models=[]
    for vals in product([False,True],repeat=len(C)):
        d=dict(zip(C,vals))
        if (all(not d[x] or d[y] for x,y in S) and
            all(d[x]==d[y] for x,y in E) and
            all(not(d[x] and d[y]) for x,y in D)):
            models.append(d)
    return sorted(str(c).split(":")[-1] for c in C
                  if not any(d[c] for d in models))

m1=record("m1",A.Legacy,OWL.equivalentClass,B.Generic,1)
bad=[record("m2",A.Legacy,OWL.equivalentClass,B.Generic,2),
     record("m3",A.Legacy,OWL.equivalentClass,B.Other,2)]
safe=[record("m4",B.Generic,RDFS.subClassOf,A.Legacy,2),
      record("m5",B.Other,RDFS.subClassOf,A.Legacy,2)]
# sv/tv are plan endpoints A/B, not triple subject/object versions.
for label,v,rows in [
    ("baseline-v1",1,[]),("baseline-v2",2,[]),
    ("historical-v1",1,[m1]),("stale-v2",2,[m1]),
    ("single-v2",2,bad[:1]),("conflict-v2",2,bad),
    ("directed-v2",2,safe)]:
    print(label,gate(rows,v),unsat(merge(v,rows)))

def roundtrip(rows,strip=False):
    g=Graph()
    for r in rows:
        for k,value in r.items():
            if strip and k=="evidence":
                continue
            g.add((M[r["id"]],M[k],Literal(value)))
    h=Graph().parse(data=g.serialize(format="turtle"),format="turtle")
    return (sum(all((M[r["id"]],M[k],Literal(value)) in h
                    for k,value in r.items()) for r in rows), len(rows))
print(roundtrip(safe),roundtrip(safe,True))
~~~

실제 실행은 gate 결과 및 unsat 배열을 출력했고 위 표와 일치했다. 위 코드는 산업 표준의 구현이 아니라 시험 fixture이다. Production에서는 각 source/target 레코드의 실제 엔티티 방향별 릴리스를 명시하고, 실제 RDF/SSSOM 변환·서명·reasoner를 검증해야 한다.

### 8.4 실제 보류 버전으로 확장할 판정 계약

기존 보고서의 학술적인 합성 충돌 목록을 다시 복사하지 않고 다음 산업 운영 오류를 추가 시험한다.

| Fixture | 독립 심사해야 할 실패 | 통과 기준(제안) |
|---|---|---|
| ECLASS JOIN 역이관 | 과거 두 원본 중 하나를 현재 ID만으로 자동 선택 | 필요한 원본 ID/변환 조건 없으면 미결; 보존된 역사로만 복원 |
| ECLASS SPLIT의 누락 후속 클래스 | 예전 매핑 계획의 일부만 현재에도 유효하다고 확정 | 새 release plan diff로 후보 재검토 |
| AAS main/supplemental semanticId | 보조 ID만 남겨 주 의미 삭제 또는 참조 타입 mismatch | 검증 실패 및 원본 ID 보존 |
| 동일 Node BrowseName | 서로 다른 namespace/NodeId의 현물 sameAs | 물리 자산 식별 증거 없이 기각 |
| OPC UA unitId=-1/기준량 변경 | 단위 알 수 없는데 자동 수치 환산 또는 속성 동치 | 변환 차단, 미결로 표시 |
| CFIHOS core/extended 왕복 | 폐기·provenance 필드 손실, 현행에 구버전 데이터 활성화 | 모든 승인 이력 복원 및 종료 표시 |
| 동일 문서 제목/다른 버전 | 낡은 측정치가 현행 claim에 사용 | as_of와 조건별 evidence 판정 |
| 벤더 UI 일괄 수락 | 100% 점수로 의미·조건·출처 확인 건너뜀 | 자동 승격 차단 |
| OWL 집합 충돌/원하지 않은 새 함의 | 개별 매핑 정상으로 전체 승인 | 전체 imports/bridge 재검증 및 설명 |
| 제품 도구 실패/제한 | reasoner 미지원·timeout을 성공으로 집계 | unknown, production 활성화 금지 |
| 안전한 정렬 대조 | 모두 거절하는 도구가 충돌 차단 성공만 주장 | 관계별 precision/recall 및 수용량 함께 보고 |

관련 현장 문서: https://eclass.eu/support/technical-specification/structure-and-elements/release-update-support ; https://industrialdigitaltwin.io/aas-specifications/IDTA-01001/v3.1/spec-metamodel/common.html ; https://reference.opcfoundation.org/specs/OPC-10000-100/12 ; https://reference.opcfoundation.org/specs/OPC-10000-8/5.6.4.3 ; https://www.jip36-cfihos.org/cfihos-standards/ ; https://vocbench.uniroma2.it/doc/user/alignment_validation.jsf ; https://docs.stardog.com/data-quality-constraints

실제 테스트는 원본 버전쌍 단위로 분리해 calibration과 final holdout을 봉인하고, 같은 입력과 시간 예산에서 (A) 라벨 기준 후보, (B) 도구 자동 정렬/repair, (C) 산업 매핑 계획/SSSOM+독립 검증, (D) C+보정된 순위와 검색용 확장을 비교한다. 안전 fixture 및 실제 릴리스 차이/변경 이력을 섞되 합성/실제 집계는 분리한다. 같은 gold를 두 알고리즘 모두 평가하므로 버전쌍별 paired 결과를 기록한다. 실제 독립 gold, 완전한 추론기, 외부 데이터 라이선스가 없어서 실제 실행 성적은 not found.

## 9. 현장 관행과 학술 점수 사이의 간격 및 남은 근거

| 분류 | 확인한 것 | not found 또는 유보 |
|---|---|---|
| 확립(표준) | 의미 식별·등록·분류·매핑이 구별됨; 검색용 어휘의 부분 대응과 논리 동치는 구별 필요 | ISO/IEC/SEMI가 보편 confidence 승격 임계값을 정했다는 근거 not found |
| 확립(공개 산업 가이드) | ECLASS mapping plan의 릴리스 독립 관리, 방향별 비대칭, 수정 배포; CFIHOS의 현행/계보 포함 배포 | 제조 회사 전체의 동일 운영 비율 및 생산 매핑 정답률 not found |
| 확인된 벤더 기능 | 작업본, 후보 관계/검토 상태/제안 점수, guard mode, 동일성 추론 제어, 검색 평가 API | 벤더 독립 holdout에서 한영 공정·설비·근거 전체를 대상으로 동일 조건 비교 not found |
| 공개 벤치마크 | 제품 분류의 관계-aware 성적이 낮고 쌍별 편차 큼; 일반/의료 도메인에서의 coherence 차이 | 동치·상하위·중첩·역관계·조건부를 모두 포함한 제조 속성별 실측 표 not found |
| 논쟁·주의 | 높은 fuzzy match나 benchmark F1이 자동 논리 승인으로 이어져도 되는가 — 안전 보장 근거 없음; 업무 목적별 부분 대응은 검색에 유용할 수 있음 | 사람 심사를 얼마나 대체할 수 있는지, 허용 위험/업무 비용의 균형점은 도메인별 검증 필요 |
| 이번 연구 실증 | 작은 제한 fragment의 보류 버전 및 고의 충돌, 원장 왕복 시험 | 실제 온톨로지 파일·완전 OWL reasoner·실제 실무자 판정의 생산 성적 not found |

근거: https://www.iso.org/standard/78915.html ; https://www.niso.org/standards-committees/iso-25964 ; https://eclass.eu/support/technical-specification/structure-and-elements/release-update-support ; https://www.jip36-cfihos.org/cfihos-standards/ ; https://vocbench.uniroma2.it/doc/user/alignment_validation.jsf ; https://docs.stardog.com/data-quality-constraints ; https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://oaei.ontologymatching.org/2025/results/anatomy/ ; https://www.w3.org/TR/owl2-direct-semantics/

한계: 산업 표준은 공개 목차/초록 및 접근 가능한 공식 HTML·가이드를 검토했다. ECLASS PDF 본문 텍스트는 읽었으나 페이지 스크린샷은 cache miss로 실패했다. ECLASS 제품 매핑 데이터 자체의 전체 확보, 유료 표준 전문, AAS 논문 전체 표 확인, 모든 OAEI 원시 alignment 재채점, 실제 공장 ontology holdout은 수행하지 못했다. 수치가 없는 항목은 not found로 남겼다. 벤더 기능은 문서 확인이며 직접 제품 설치 검증 아님. 조사에서 채택한 v3.1 AAS, SSSOM 1.0 및 GraphDB 11.1 문서는 고정 비교판이며 최신 버전 또는 실제 우리 시스템의 설치 버전이라고 단정하지 않았다.

## 10. 최종: 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경 사항 | 근거와 출처 URL |
|---|---|
| 1. 온톨로지 자체와 버전별 매핑 계획을 독립 발행하고 원본 보존 | ECLASS Guide 30 https://eclass.eu/fileadmin/Redaktion/pdf-Dateien/Wiki/ECLASS-Guide-30-Mapping_between_ECLASS_Releases.pdf ; ISO/IEC 11179-3 https://www.iso.org/standard/78915.html |
| 2. 클래스/관계/자산/측정 ID와 한영 별칭을 분리하고 식별자 발급자 및 정확한 참조·릴리스 표시 | ISO 8000-115 https://www.iso.org/standard/88847.html ; AAS matching https://industrialdigitaltwin.io/aas-specifications/IDTA-01001/v3.1/annex/general.html ; OPC UA https://reference.opcfoundation.org/specs/OPC-10000-100/12 |
| 3. JOIN/SPLIT/MOVE 및 역방향 이전을 별도 규칙으로, 조건과 unit/value 변환을 표기 | ECLASS https://eclass.eu/support/technical-specification/structure-and-elements/release-update-support ; OPC UA https://reference.opcfoundation.org/specs/OPC-10000-8/5.6.4 |
| 4. 승인 전에 관계·출처·confidence·판정 상태를 화면에 드러내고 후보와 논리 공리를 분리 | SSSOM https://mapping-commons.github.io/sssom/1.0/Mapping/ ; https://doi.org/10.1093/database/baac035 ; VocBench https://vocbench.uniroma2.it/doc/user/alignment_validation.jsf ; TopBraid https://docs.topquadrant.com/classic/latest/user_guide/guidance_specific_to_asset_collection_type/working_with_crosswalks/index.html |
| 5. 검색용 근사/보조 의미 ID를 OWL 동치로 자동 승격하지 않음 | ISO 25964-2 https://www.niso.org/standards-committees/iso-25964 ; IDTA AAS https://industrialdigitaltwin.io/aas-specifications/IDTA-01001/v3.1/annex/general.html ; OWL https://www.w3.org/TR/owl2-direct-semantics/ |
| 6. 현재/역사 뷰 및 원장 왕복 검증을 추가하고 출처 숨김은 기각 | CFIHOS https://www.jip36-cfihos.org/cfihos-standards/ ; SSSOM https://mapping-commons.github.io/sssom/1.0/ ; VocBench https://vocbench.uniroma2.it/doc/user/alignment_validation.jsf |
| 7. 독립 사전 검증·OWL 검사·운영 guard·롤백 및 불충족 0 계약 | Stardog https://docs.stardog.com/data-quality-constraints ; https://docs.stardog.com/operating-stardog/database-administration/database-configuration ; GraphDB https://graphdb.ontotext.com/documentation/11.1/sameas-optimisation.html ; OAEI https://oaei.ontologymatching.org/2025/results/conference/ |
| 8. 산업 분류/관계별 P/R/F1, calibration, coverage, 심사 업무량을 분리 평가; 범용 threshold not found | https://oaei.ontologymatching.org/2025/beyondequivalence/Results.html ; https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html ; https://scikit-learn.org/stable/modules/calibration.html |
| 9. 의료·일반 성적을 참고 대조군으로만, 실제 제조·한영·버전 보류 정답은 별도 | https://oaei.ontologymatching.org/2025/results/ ; https://oaei.ontologymatching.org/2025/results/anatomy/ ; https://liseda-lab.github.io/OAEI-Bio-ML/2025/index.html ; https://www.jip36-cfihos.org/cfihos-standards/ |
| 10. query–document와 claim–evidence 독립 gold, 인용 precision/coverage 및 버전·조건 검사 | Elastic https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval ; AWS https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html ; https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-prompt-retrieve.html |
| 11. 현장 적용은 실제 자산 태그·표준 의미·측정 단위부터, 로컬 확장을 허용 | SEMI https://www.semi.org/en/products-services/standards/information_and_control ; IEC CDD https://webstore.iec.ch/en/publication/72956 ; AAS 산업 사례 Kaya et al. 2025 https://doi.org/10.3390/s25071978 |
| 12. 실제 holdout 이전에 고의 충돌·stale·provenance 손실 회귀를 자동화; 실제 제품 성적은 독립 시험 전 not found | ECLASS https://eclass.eu/support/technical-specification/structure-and-elements/release-update-support ; OWL https://www.w3.org/TR/owl2-direct-semantics/ ; CFIHOS https://www.jip36-cfihos.org/cfihos-standards/ ; 본문 §8 자체 합성 실행 |
