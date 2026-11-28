---
id: X055-webgpt-practice
question_id: X055
domain: knowledge-retrieval
source: webgpt-practice
title: 온톨로지 제약 위반의 적재 전 차단
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #32 — 그래프에 자료가 들어갔다는 사실과 자료가 의미·구조 제약을 충족한다는 사실을 구별해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X055 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X055 실무 연구 보고서 — 지식 그래프 출판 게이트를 제품의 적합성 계약으로 만드는 방법

**조사일:** 2026-11-29 KST. **대상:** 한·영 연구 도서관, 하나의 질문에 연결된 여러 출처 보고서, 버전별 시뮬레이션 결정 그래프, query–document 및 claim–evidence 독립 판정 자료. **방법:** 일반 채팅에서 웹 검색·공식 웹 문서 확인, GitHub 플러그인으로 기존 보고서 확인, 제한된 로컬 RDF fixture 실행. Deep Research 미사용.

**기존 보고서와의 관계:** master의 research-loop/results/X055/webgpt.md를 읽었다(원본 blob SHA 8e27544d2aec89c57a27b59a7f0bb1a7b88a3374; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X055/webgpt.md ). 일반 보고서는 열린 세계 의미론, SHACL Core 상세 정의, 학술 벤치마크, TREC/FEVER, 기본 변이 설계와 판정식을 이미 다룬다. 본 보고서는 이를 반복하기보다 ISO/IEC의 데이터 교환 적합성, 실제 산업 모델 교환의 인증 범위, 공공 데이터 서비스의 운영 규칙, 벤더별 배포·트랜잭션·리소스 설정의 차이를 집중 조사한다. 지정된 W3C 및 pySHACL 원문은 중복되더라도 검증한다.

**분류:** [표준] 공개 규격의 명시적 요구 또는 정의; [운영] 기관 또는 제품 운영 문서에 확인된 방식; [공개 실측] 보고자가 공개한 조건부 결과(독립 시험이라고 단정하지 않음); [미확립] 합의 또는 비교 근거 부족; [제안] 우리 서비스에 적용할 계약. 숫자가 운영 설정 기본값인지, 실제 측정값인지, 본 보고서의 시험 정책인지 구분한다. ISO/IEC 유료 규격은 공식 공개 초록의 범위까지만 확인했으며, 유료 본문 조항과 인증 요구를 추정하지 않는다.

## 0. 핵심 결론: 제약의 목적은 '세계가 완전하다'가 아니라 '이 판의 교환 계약이 충족되었다'는 것

[제안] 출판 전에 막을 것은 ① 사용자가 실제로 찾을 수 없는 필수 원문/버전/근거 참조, ② 기계적으로 판정 가능한 타입·카디널리티·단위·조건 위반, ③ 스키마 버전과 검사 대상의 불일치, ④ 독립 판정 자료의 식별자·계보·승격 상태 불일치다. 열린 세계에 맡길 것은 상위 개념과 동의어 후보, 파생 관계, 아직 판정하지 않은 주장, 알려지지 않은 선택 정보다. 상태가 미해결인 주장도 구조가 정상이라면 공개할 수 있다. 반대로 실제 측정값이라는 상태로 승격하는 데 필요한 값·단위·원문이 없으면 막는다. 근거 및 선례: W3C SHACL https://www.w3.org/TR/shacl/ ; ISO 8000-110:2021 https://www.iso.org/standard/78501.html ; IEC 61970-600-1:2021 https://webstore.iec.ch/en/publication/63866 ; DCAT-AP 3.0.1 https://semiceu.github.io/DCAT-AP/releases/3.0.1/ .

가장 중요한 실무 변화는 엔진 하나의 conformance=true를 출판 허가와 동일시하지 않는 것이다. 검사기는 보고서를 만들 뿐이고, 데이터 저장소가 쓰기를 거부하는지, 검사한 스냅샷이 실제 배포된 것과 같은지, 필수 검사 대상이 빠지지 않았는지는 별도 운영 문제다. Stardog의 명시적 guard mode 및 Fuseki의 별도 SHACL endpoint가 이런 차이를 잘 보여준다. https://docs.stardog.com/data-quality-constraints ; https://jena.apache.org/documentation/shacl/index.html .

| 현장의 의사결정 | 이 프로젝트의 권고 |
|---|---|
| 모델 교환 계약 | 공통 온톨로지보다 더 구체적인 버전별 application profile을 정의 |
| 시험 적합성과 업무 적합성 | 지원하는 기능별 시험 결과와 실제 연구·검색 업무 합격을 따로 기록 |
| 필수와 권고·선택 | 명확히 구분하고, 선택 속성의 부재는 차단하지 않음 |
| 검사 경계 | 검증할 명명 그래프, 승인 의존 그래프, 추론 모드를 ingest에서 고정 |
| 검사 실패 | 원본은 보존하되 출판 포인터는 이동하지 않음 |
| 성능 | 전체 재검사와 증분 검사, 추론 포함/제외, 보고서 생성 비용을 별도 계측 |

표 전체는 아래의 표준과 운영 문서를 적용한 제안이다. https://www.entsoe.eu/data/cim/cim-conformity-and-interoperability/ ; https://semiceu.github.io/DCAT-AP/releases/3.0.1/ ; https://rdf4j.org/documentation/programming/shacl/ ; https://www.itb.ec.europa.eu/docs/guides/latest/validatingRDF/ .

**가정:** 현재 repository의 실제 TBox/RBox/ABox, namespace, 운영 그래프 크기, 기존 SHACL shapes, 배포 시점의 스키마 ID, 추론 저장소 버전과 실제 SLA는 이 조사에서 확인하지 않았다: not found. 아래 예제 속성과 URI, 100% 합격 계약은 새 설계이며 기존 구현의 관측 결과가 아니다. RDF 1.1 및 SHACL 2017을 최소 상호운용 기준으로 사용한다. 도메인별 필수 항목은 소유자의 승인 사항이다.

## 1. 산업 표준이 실제로 요구하는 것과 요구하지 않는 것

### 1.1 ISO/IEC의 품질 모델, 데이터 사전 및 교환 명세

| 표준 / 발행자·연도·발행처 | 공개 원문에서 확인한 범위 | X055 적용 및 경계 | URL |
|---|---|---|---|
| ISO/TC 184/SC 4, ISO 8000-110:2021, ISO International Standard | 시스템/조직 간 특성 데이터 교환 메시지의 형식 구문, 의미 부호화, 데이터 명세 적합성 및 데이터 사전 접근에 대한 컴퓨터 검사 가능한 요구 | 구조, 용어 코드 및 참조 사전을 검증한다. 원문의 정확성과 출처는 해당 규격만으로 보증하지 않는다. 연구 도서관은 내부 시스템이고 마스터 데이터 교환과 완전히 동일하지 않으므로 유사한 계약 원리만 채택 | https://www.iso.org/standard/78501.html |
| ISO 8000-114:2024, ISO International Standard | 이식 가능한 데이터의 의미 부호화, 구조화 형식, 메타데이터 및 참조 데이터 | 보고서/결정 그래프를 다른 도구로 옮겨도 같은 검증을 재현할 수 있는 profile manifest | https://www.iso.org/standard/83104.html |
| ISO 8000-115:2024, ISO International Standard | 마스터 데이터 교환의 품질 식별자 구문·의미 및 식별자가 나타내는 데이터 집합에 대한 해석/해결 원리 | IRI가 모양만 정상인 것과 승인된 버전의 실제 레코드를 해석할 수 있는 것을 구별. 외부 URL이 있다는 사실과 내용의 실재·정확성도 구별 | https://www.iso.org/standard/88847.html |
| ISO/IEC 25012:2008, ISO/IEC International Standard (SQuaRE) | 컴퓨터 시스템에 구조화해 보관하는 데이터의 일반 품질 모델 | 형식 적합성·완전성·정확성 평가를 하나의 통과 플래그로 합치지 않는 품질 요구 정의 | https://www.iso.org/standard/35736.html |
| ISO/IEC JTC 1/SC 7, ISO/IEC 25024:2015, International Standard (SQuaRE) | 25012 품질 특성의 정량 측정, 적용 대상, 생애주기에서 측정치 사용과 자체 측정치 정의 지침 | 분모·표본·측정 시점을 고정한 위반 검출률, 자료 완전성, 운영 실행 시간. 아래 P/R 수식은 본 보고서의 계약이며 25024 본문 인용 아님 | https://www.iso.org/standard/35749.html |
| IEC 61360-2:2012 (2025-03 corrected version), IEC International Standard | 전기 부품 특성의 EXPRESS 데이터 사전 형식 모델, 클래스·속성의 값 제약 및 측정 단위 표현 개선 | 값, quantity kind, 단위 식별자 및 사전 버전을 한 계약으로 관리. 이 규격이 SHACL을 강제하는 것은 아님 | https://webstore.iec.ch/en/publication/5381 |
| IEC TC 57, IEC 61970-600-1:2021, IEC International Standard | CGMES 전력망 교환 모델의 구조·규칙, 결합 모델 및 기존 profile에 대한 추가 제약. 필요할 경우 선택 속성/연관을 필수로 만드는 방식 | 일반 의미 모델에서 특정 업무 목적을 위한 더 강한 교환 profile을 분리. 배포 대상 데이터에만 필수 조건 적용 | https://webstore.iec.ch/en/publication/63866 |

[표준/한계] ISO 8000-110의 공식 초록은 위의 형식 적합 요구를 데이터 품질의 필요조건이지만 충분조건은 아니라고 명시한다. 정확성과 provenance는 별도 문제다. 즉 SHACL을 통과한 논문 요약이 사실이라고 인증할 수 없고, 유효한 측정 단위 역시 숫자의 물리적 정확성을 보증하지 않는다. https://www.iso.org/standard/78501.html . ISO/IEC 25024가 SHACL, 특정 cardinality 또는 위반 recall 수치를 의무화한다는 근거: not found. SEMI, VDA, VDI, ASTM, SAE의 공개 자료에서 이 연구 도서관에 직접 적용 가능한 SHACL 출판 게이트 조항과 공통 합격 수치: not found. 조사 범위에서 찾지 못했다는 뜻이며 해당 기관에 그런 규격이 절대 없다는 주장은 아니다.

### 1.2 IEC 전력망 모델 교환: 스키마와 적합성 시험을 함께 버전 관리하는 산업 사례

[운영] ENTSO-E, CIM Working Group, CGMES Conformity Assessment Scheme (CAS) v3.0.2, 2024-08-25 승인, ENTSO-E 공식 페이지는 적합성 문서 v3.0.2, RDFS와 SHACL을 포함한 application profile v3.0.2, test configuration v3.0.3을 구분해 공개한다. 규격 버전과 시험 구성 버전이 서로 다를 수 있음을 보여주는 구체 사례다. https://www.entsoe.eu/data/cim/cim-conformity-and-interoperability/ .

특히 이 기관의 Conformity Registry는 공급업체, 애플리케이션 이름·버전, CGMES 버전, 적합성 평가 scheme 버전, 공급자 선언 및 평가기관 확인 자료를 나눠 기록한다. 예로 레지스트리에는 Neplan 5.54C, PSIcontrol 4.3.2 등 과거 특정 버전과 적합성 문서가 실려 있다. 특정 제품이 오늘날 모든 업무에서 적합하다는 의미가 아니다. 기관은 지원되는 일부 CGMES 기능에 대한 적합성을 실제 특정 업무 전반의 완전한 충족으로 읽지 말라고 명시한다. 출처: https://www.entsoe.eu/data/cim/cim-conformity-and-interoperability/ .

[제안] 우리도 엔진 이름 하나에 '합격' 표시를 붙이지 않는다. 다음과 같은 적합성 레지스트리를 두는 편이 더 적합하다.

| 관리 필드 | 예시(제안) |
|---|---|
| applicationVersion | 연구 도서관/validator wrapper의 Git SHA |
| ontologyVersion | TBox/RBox 버전 IRI와 고정 imports hash |
| profileVersion | publish-v1 / query-eval-v1 / measured-claim-v1 |
| suiteVersion | W3C manifest hash, local fixture hash, independent gold 버전 |
| validationMode | asserted, approved RDFS, approved OWL-RL 또는 고정 materialized view |
| functionality | cardinality, datatype, sequence path, qualified count, SPARQL constraints 등 |
| assessment | 개발자 자기시험, 독립 검토자 확인, 미시험, 실패 |
| applicability | 시험한 snapshot/데이터 분포/엔진 설정과 제외한 기능 |

이 설계의 산업 선례는 위 CGMES registry이며 실제 전력망 기능과 연구 도서관 기능을 동일시하지 않는다. test suite의 version이 schema version과 독립적으로 바뀔 수 있도록 한다. https://www.entsoe.eu/data/cim/cim-conformity-and-interoperability/ . 실제 CGMES 운영 그래프에서 추론별 SHACL 위반 precision/recall과 시간·메모리의 공개 원시 로그: not found. CGMES 인증 수 자체로 SHACL 엔진의 검출률을 계산하지 않는다.

## 2. EU 데이터 카탈로그의 운영: 필수, 권고, 선택 및 분리된 점수

### 2.1 출판 profile의 제약 수준과 코드 목록

[운영] SEMIC, Interoperable Europe, DCAT-AP 3.0.1, SEMIC Recommendation, 2025-10-27. DCAT-AP은 W3C DCAT에 교환용 카디널리티·통제 어휘·구체적 usage 규칙을 더하며, 데이터 제공자와 수신자의 적합성을 나눈다. 내부 저장 기술 자체를 지정하는 것이 아니라 내보내고 가져오는 RDF에 대한 profile이다. https://semiceu.github.io/DCAT-AP/releases/3.0.1/ ; https://interoperable-europe.ec.europa.eu/collection/semic-support-centre/solution/dcat-application-profile-data-portals-europe/release/301 .

카탈로그 레코드 자체의 설명은 선택이지만, 제공한다면 레코드의 필수 속성이 필요하다는 조건이 실무적으로 특히 중요하다. optional object가 없다는 이유로 차단하지 않되, 존재하는 optional object는 자신의 계약을 만족해야 한다. DCAT-AP 3.0.1은 코드 목록을 엄격히 제한하는 해석과 적어도 하나의 승인 코드를 요구하면서 다른 코드의 공존을 허용하는 해석도 구분한다. 이는 서로 다른 profile 확장과 충돌할 수 있어 모든 코드 목록에 무조건 sh:in을 적용하는 것이 적절하지 않다는 실제 표준 운영 사례다. https://semiceu.github.io/DCAT-AP/releases/3.0.1/ .

[제안] 필수성 등급을 데이터 종류별로 선언한다.

| 사례 | 검사 수준 | 적용 제약 | 근거 |
|---|---|---|---|
| DecisionVersion의 버전 ID | 필수, BLOCK | minCount=1, maxCount=1, nodeKind/type 및 registry 조회 | https://www.w3.org/TR/shacl/ ; https://www.iso.org/standard/88847.html |
| 확정/채택된 주장에 대응하는 검토 근거 | 상태부 필수, BLOCK | 상태별 sh:or / sh:node, 적어도 한 개의 적격 링크 | https://www.w3.org/TR/shacl/#logical-components ; https://semiceu.github.io/DCAT-AP/releases/3.0.1/ |
| 미해결 주장에 근거 후보 없음 | 정상 허용 | Unresolved 상태와 missing evidence를 정당하게 표현, 값 생성 금지 | https://semiceu.github.io/DCAT-AP/releases/3.0.1/ |
| 한국어만 먼저 등록된 용어 | 선택 또는 권고 | 영어 이름이 있으면 언어 태그·형식 검사, 부재는 차단하지 않음 | https://www.w3.org/TR/skos-reference/ ; https://semiceu.github.io/DCAT-AP/releases/3.0.1/ |
| 상태 코드 | 폐쇄형 코드 집합 | 승인 상태만 sh:in, 상태 전이 별도 검사 | https://www.w3.org/TR/shacl/#InConstraintComponent |
| 분야별 키워드 | 확장 가능 | 승인 어휘의 최소 적격 수만 확인, 다른 정상 키워드 허용 | https://semiceu.github.io/DCAT-AP/releases/3.0.1/ |
| 여러 연구 관점의 보고서 | 복수 허용 | Question -> ReportVersion 경로에 전역 maxCount 1 금지; '하나의 현재 버전 포인터'에만 1 | https://www.w3.org/TR/shacl/#MaxCountConstraintComponent |
| 원문에 추가 주석 | 선택 | 타입·언어를 검사하되 profile 확장 허용 | https://semiceu.github.io/DCAT-AP/releases/3.0.1/ |

권고 규칙에 sh:Warning을 사용하더라도 해당 결과를 통과로 볼지는 서비스 정책으로 명시해야 한다. W3C 2017 기본 report의 sh:conforms와 제품의 warning 허용 설정은 구분한다. pySHACL에는 allow_warnings/allow_infos 옵션이 있다. 권고 결과를 모두 숨겨서 필수 오류까지 누락시키지 않는다. https://www.w3.org/TR/shacl/#validation-report ; https://github.com/RDFLib/pySHACL .

### 2.2 공공 서비스에서 실제로 쓰는 숫자

[공개 실측/운영] Faruk Karabulut, 2026-02-19 (02-24 갱신), Interoperable Europe Portal 뉴스, The new unified SEMIC validator: community usage insights. 공식 검색 결과 본문에서 2025년 통합 전 SEMIC validators의 검증 시도 7,945건, 스페인 1,500건 조금 초과, 이탈리아 약 1,000건, 벨기에 700건 초과를 확인했다. 최초 검사에서 통과하지 못하는 시도가 많고 경고도 흔하다고 기관이 설명한다. 여기서 분모는 제출 시도 횟수이지 유일한 문서·사용자 수나 독립 골드 위반 수가 아니다. 원문 웹페이지 직접 열기는 429였으므로 공식 페이지의 검색 인덱스에 확인된 텍스트만 사용했다. 정확한 최초 통과율·경고율·그래프별 처리 시간·추론 설정: not found. https://interoperable-europe.ec.europa.eu/collection/semic-support-centre/news/new-unified-semic-validator-community-usage-insights .

[운영] data.europa.eu의 Metadata Quality Assessment(MQA) 공식 방법론은 현재 DCAT-AP 메타데이터 특성에 따른 중요도 가중치 L1 mandatory=1.0, L2 recommended=0.5, L3 optional=0.25를 사용하며 Dataset, Distribution, Data Service 각각의 최고 점수를 7.5로 둔다. SHACL 적합성 자체는 검사하되 현재 점수 합산에는 넣지 않는다. 이전 방식과 현재 방식의 점수 체계는 다르다. 동적 페이지이므로 열람일의 공식 검색 결과에 노출된 방법론을 근거로 한다. https://data.europa.eu/mqa/methodology?locale=en .

$$s_i=w_i b_i,\qquad S_e=\sum_{i\in I_e}s_i.$$

여기서 $b_i=1$은 i번째 메타데이터 metric 조건을 충족, 0은 미충족, $w_i$는 해당 중요도 점수 가중치, $I_e$는 자원 종류 e에 적용되는 metric 집합, $S_e$는 그 자원의 가중 합계(단위: 점수)다. 상위 자원으로의 실제 집계는 포털의 별도 계층 구조에 의존하므로 이 식은 기초 metric/자원 합계만 나타낸다. MQA는 자료 그 자체의 사실 정확성, 법적 재사용 가능성, 의미 정확성을 평가하는 것으로 해석할 수 없다고 명시한다. https://data.europa.eu/mqa/methodology?locale=en .

[제안] 이 사례처럼 우리도 BLOCK 게이트와 품질 대시보드 점수를 분리한다. 출판 필수 위반은 점수 합산으로 상쇄 불가. 번역 완성도·추천 메타데이터·원문 접근성 등은 별도 운영 점수로 표시하되 MQA의 1/0.5/0.25 또는 7.5를 우리 서비스의 근거 없는 합격점으로 이식하지 않는다.

### 2.3 Test Bed에서의 서비스 구성

[운영] European Commission DG DIGIT Interoperability Test Bed, Guide: Setting up an RDF validator, 상시 유지 문서, 열람일 2026-11-29. 독립 RDF 문서를 검사하는 stateless validator와 계정 기반으로 시험 시나리오·suite·사양별 결과를 관리하는 full Test Bed를 구별한다. version별 validation type, 로컬/원격 shapes, 입력 imports 선택 및 API/CLI를 제공한다. 기계 보고서와 함께 사람이 읽을 수 있는 severity, 위치, 규칙, 검사값을 표시하고 입력 및 규칙을 보고서에 첨부하는 옵션이 있다. https://www.itb.ec.europa.eu/docs/guides/latest/validatingRDF/ ; 공개 임의 SHACL 검사 UI https://www.itb.ec.europa.eu/shacl/any/upload .

[제안] 사내 연구 도서관에는 공개 웹 validator로 내부 그래프를 전송하지 말고 로컬 또는 사내 서비스로 동일 구조를 채택한다. Test Bed의 형식처럼 재현용 validation type과 시험 run 이력, 사람용 메시지와 기계용 RDF 보고서, schema와 fixture 버전을 분리한다. 독립 평가자는 결과를 생성한 엔진과 별도 권한으로 고정한다. 실제 사용자 그래프에서 Test Bed를 실행한 결과: not found.

## 3. TBox/RBox/ABox: 실무 배포 경계와 검사 프로파일

[표준] TBox는 클래스 및 개념 공리, RBox는 역할/관계 공리, ABox는 개체와 관계에 대한 주장으로 이 보고서에서 구분한다. 이 구분이 RDF 명명 그래프의 물리적인 배치를 강제하는 것은 아니다. OWL 2 구조, ontology IRI/version IRI 및 imports: Boris Motik, Peter F. Patel-Schneider, Bijan Parsia(eds.), 2012, W3C Recommendation, https://www.w3.org/TR/owl2-syntax/ . 별도 shapes graph와 data graph는 SHACL의 검증 입력이다. Holger Knublauch, Dimitris Kontokostas(eds.), 2017-07-20, W3C Recommendation, https://www.w3.org/TR/shacl/ .

[제안] 실제 ingest pipeline에서 승인된 profile을 고르는 주체는 문서를 가져온 에이전트가 아니라 배포 설정이다. 그래프 안에 들어 있는 ontology version이나 sh:shapesGraph 링크는 검토 대상 주장이지 그 자체가 정책을 정하는 권한이 아니다. RDF4J는 허용된 shapes graph 밖의 sh:shapesGraph 문장을 무시하는 동작을 문서화하고, GraphDB도 신뢰할 수 없는 데이터에서 shapes를 분리하는 설정을 제공한다. https://rdf4j.org/documentation/programming/shacl/ ; https://graphdb.ontotext.com/documentation/11.0/shacl-validation.html .

| 레이어 | 출판 전 필수 검사 | 추론과의 분리 |
|---|---|---|
| TBox | 파싱, ontology/version IRI, imports 고정, 사용 OWL 프로파일에 적합한지, 필요한 클래스 일관성·만족가능성 검사 | 클래스 계층 추론은 허용하지만 원본 record의 식별자·필수 내용 대체 금지 |
| RBox | 승인 property 선언, domain/range 및 chain 변경 회귀, 직전 버전 관계의 업무상 순환 금지 여부 | inverse/subProperty/chain의 의미적 사용은 승인된 inference view에서만 |
| ABox | 식별자·원문 링크·버전·조건부 필수 속성·측정 타입·단위·평가 자료 참조 | 데이터 부재를 열린 세계로 보완할 수 있어도 필수 증빙은 실제로 제공되어야 함 |
| Shapes | schema/shape 버전 hash, meta-SHACL, 각 필수 제약의 정상 witness, 모순 및 공허한 target 검사, 권한 분리 | 추론 규칙으로 shapes 자체가 변경되는 운영은 기본 금지 |
| Application profile | 검토 상태와 배포 승인, 의존 파일/원문의 해석 가능성, 버전 전이, 독립 판정 관리 | 사실의 진위 및 독립 평가를 자동으로 인정하지 않음 |

표의 논리 근거: https://www.w3.org/TR/owl2-syntax/ ; https://www.w3.org/TR/shacl/ ; https://www.iso.org/standard/78501.html ; https://www.entsoe.eu/data/cim/cim-conformity-and-interoperability/ . 위 내용은 특정 산업 규격이 모두 의무화한 항목이 아닌 X055 적용 제안이다.

### 3.1 검증하는 그래프와 스키마 버전 고정

$$G_{\mathrm{raw},v}=A_v\cup D_v,\qquad G_{\mathrm{sem},v,e}=\mathrm{Cl}_e(G_{\mathrm{raw},v}\cup T_v\cup R_v).$$

$A_v$ = 후보 스냅샷의 명시 주장 집합, $D_v$ = 승인된 해당 버전의 출처 레지스트리·단위 사전·기존 참조 레코드 집합, $T_v,R_v$ = v의 개념/역할 공리, $e$ = 지정 entailment regime, $\mathrm{Cl}_e$ = 해당 구현이 계약한 추론 확장, $G$ = 검사할 트리플 집합이다. 집합의 크기 단위는 RDF 트리플 수. $v$는 식별자이며 물리적 단위는 없다. 식은 운영용 정의이며 완전 OWL DL 유한 물질화를 보장하는 정리가 아니다. 근거: https://www.w3.org/TR/shacl/#shacl-rdfs ; https://www.w3.org/TR/owl2-syntax/ ; https://www.w3.org/TR/rdf11-concepts/ .

$$\mathrm{Publish}(v)=M_v\land S_v\land R_v^{ok}\land E_v^{ok}\land B_v\land I_v.$$

$M_v$는 manifest 및 schema availability, $S_v$는 schema/shapes 검사, $R_v^{ok}$는 명시적 입력 제약, $E_v^{ok}$는 승인 의미 검사, $B_v$는 업무 참조·상태 전이·독립 판정 승격 제약, $I_v$는 검사한 것과 실제 배포될 스냅샷의 동일성/원자적 승격을 뜻하는 Boolean이다. 위 식의 $R_v^{ok}$는 RBox 자체를 가리키는 $R_v$와 다르다. 모든 항이 참이어야 한다. 미실행/오류/timeout은 합격 아님. 파일/그래프 hash·manifest·검사 보고서의 연결과 atomic publication은 운영 제안이다. 선례: https://docs.stardog.com/data-quality-constraints ; https://rdf4j.org/documentation/programming/shacl/ ; https://www.itb.ec.europa.eu/docs/guides/latest/validatingRDF/ .

### 3.2 named graph와 버전 혼합은 현장 엔진별로 다르다

예: decision:v1의 증거 레코드는 v1에만 있고 decision:v2는 링크가 끊겼다. 전체 named graph의 union으로 검증하면 v1의 증거로 v2 오류를 가릴 수 있다. 반대로 한 버전의 데이터가 여러 승인 그래프로 나누어져 있다면 무조건 그래프 각각을 검증하면 정당한 링크를 거부할 수 있다. 그래서 (후보 ABox + 허용 dependency) 검증 뷰의 정확한 경계를 manifest에 넣는다. GraphDB 11.0 문서에서 named graph별 검사와 실험적인 union 지원의 차이를 확인했다. Jena Fuseki는 graph 인자로 named, default, union 중 선택할 수 있다. https://graphdb.ontotext.com/documentation/11.0/shacl-validation.html ; https://jena.apache.org/documentation/shacl/index.html .

| ingest 계약 필드(제안) | 구체적인 고정 내용 |
|---|---|
| candidateSnapshot | 버전별 named graph ID, 원본 bytes hash, data snapshot ID |
| schemaBundle | ontology IRI/version IRI, TBox/RBox와 imports 목록 및 hash |
| profileBundle | shapes graph IRI, 버전, hash, 필수/권고/선택 rule ID |
| dependencies | 참조 가능한 graph/version, term map, unit registry의 allowlist |
| entailment | none/RDFS/RL/both 중 시험된 모드 또는 승인 pre-materialized view, 엔진·설정 버전 |
| assessmentBundle | 시험 manifest, gold 버전, 엔진/래퍼 버전과 실행 자원 한도 |
| result | 결과 그래프, 전체/절단 여부, focus node coverage, 검증 스냅샷 ID, 출판 정책 결과 |

정확한 manifest 항목은 제안이며 근거는 CGMES의 적합성 registry, SHACL graph 구분 및 Test Bed의 profile 구성이다. https://www.entsoe.eu/data/cim/cim-conformity-and-interoperability/ ; https://www.w3.org/TR/shacl/ ; https://www.itb.ec.europa.eu/docs/guides/latest/validatingRDF/ .

## 4. SHACL Core를 현장 검사 계약으로 표현

[표준] $F_s(G)$는 shape s의 focus node 집합, $V_p(f,G)=\{x\mid f\xrightarrow{p}_G x\}$는 경로 p에 의해 얻는 서로 다른 RDF 값 노드의 집합이다. $n_p=|V_p|$는 노드 개수(개). 중복 입력 triple을 여러 RDF 값으로 보지 않는다. 아래 표는 규격의 조건을 운영 계약으로 간략화한 것이다. https://www.w3.org/TR/shacl/#property-paths ; https://www.w3.org/TR/shacl/#core-components ; https://www.w3.org/TR/rdf11-concepts/ .

| 검사 | 제약/식 | 출판 현장 적용 | URL |
|---|---|---|---|
| 최소/최대 cardinality | $m\le n_p\le M$ | exact one version ID에는 m=M=1. 선택 속성은 최소 없음 | https://www.w3.org/TR/shacl/#MinCountConstraintComponent ; https://www.w3.org/TR/shacl/#MaxCountConstraintComponent |
| 타입 | $\forall x\in V_p:\mathrm{Literal}(x)\land\mathrm{datatype}(x)=d$ 및 지원 데이터형의 lexical 유효성 | decimal 값과 문자열을 구별. 단위는 값과 별도 | https://www.w3.org/TR/shacl/#DatatypeConstraintComponent |
| 허용 목록 | $V_p\subseteq U$ | status 또는 해당 quantity kind에서 승인한 단위 | https://www.w3.org/TR/shacl/#InConstraintComponent |
| 관계 대상 | 모든 값 노드가 nodeKind/class/node shape를 만족 | 고아 IRI, 대상 출처 속성 누락을 걸러냄. class만으로 실제 레코드 보장하지 않음 | https://www.w3.org/TR/shacl/#ClassConstraintComponent ; https://www.w3.org/TR/shacl/#NodeConstraintComponent |
| 경로 | predicate, inverse, sequence, alternative 등 | 직접 주장→근거→원문, 역방향 참조 검사 | https://www.w3.org/TR/shacl/#property-paths |
| qualified count | $|\{x\in V_p:x\models q\}|\ge m_q$ | 전체 evidence 수가 아니라 상태상 승인된 evidence의 최소 수 검사 | https://www.w3.org/TR/shacl/#QualifiedValueShapeConstraintComponent |
| 조건부 | sh:or, sh:and, sh:not, sh:xone | unresolved 또는 measured/accepted 각 상태별 요구 | https://www.w3.org/TR/shacl/#logical-components |
| 닫힌 속성 목록 | sh:closed와 ignoredProperties | 고정 형식 manifest에 제한 사용; 연구 문서의 확장 영역은 열어 둠 | https://www.w3.org/TR/shacl/#ClosedConstraintComponent |
| 평가 대상 | sh:targetNode, sh:targetClass, sh:targetSubjectsOf | 타입 삭제로 target에서 사라진 개체를 찾도록 ingest manifest와 검사 대상을 비교 | https://www.w3.org/TR/shacl/#targets |

[제안] sh:closed는 허용되지 않은 predicate 사용을 점검하는 기능이지 전체 세계가 완전하다는 선언이 아니다. 일반 보고서/용어에는 extension을 허용하고 공개 레코드의 특정 필수 부분만 닫는다. 중복 조건 충돌(m=2, M=1)은 둘 다 문법적으로 올바른 숫자일 수 있으므로 meta-SHACL만으로 모든 업무상 만족가능성 충돌을 검출한다고 가정하지 않는다. 각 승인 profile에 정상 fixture witness를 두고 동일 path의 단순 min/max 충돌을 배포 전에 lint한다. https://www.w3.org/TR/shacl/#shapes-graph ; https://www.w3.org/TR/shacl/#core-components .

### 4.1 측정 값의 단위가 잘못된 경우: 실제 단위 사전과 환산

[표준/운영] UCUM, Unified Code for Units of Measure 명세는 단위 표현의 문법, 대소문자 구분과 변환 의미를 정의한다. s, min, kg처럼 구문상 올바른 코드라도 물리량 종류가 다르면 서로 교환할 수 없다. Celsius/Kelvin 등 특수 변환은 배율만으로 처리할 수 없다. https://ucum.org/ucum . IEC 61360-2는 단위 표현 및 속성 값 제약 개선을 명시한다. https://webstore.iec.ch/en/publication/5381 . Ralph Hodgson(ed.), Daniel Mekonnen 등(contributors), 2026-01-15, QUDT SHACL Schema v3.1.10, QUDT 문서, 물리량·단위·차원·값을 표현하는 schema를 제공한다. https://www.qudt.org/doc/2026/01/DOC_SCHEMA-SHACL-QUDT.html . 이 버전은 확인한 특정 공개 버전이며 최신이라는 보장은 하지 않는다.

[제안] 실제 측정 자료마다 quantityKind ID, unit ID, numericValue, 조건, source evidence ID, 측정 스냅샷을 고정한다. UCUM 코드 사용 또는 QUDT IRI 사용 중 하나를 표준 저장 표현으로 선정하고 매핑은 사전 버전에 귀속한다. 허용 단위 판정은 단위 표기법의 lexical validity, 물리량 종류에 대한 적합성, 응용 policy의 세 층으로 분리한다.

$$\mathrm{UnitOK}(q,u)=\mathrm{SyntaxOK}(u)\land[u\in U(q)]\land\mathrm{PolicyOK}(q,u).$$

$q$는 물리량 종류 식별자, $u$는 단위 식별자, $U(q)$는 해당 종류와 호환되는 승인 단위 집합. 각 술어는 Boolean. 일반 affine 변환의 경우 $x_c=a_u x_u+b_u$, $x_u$는 원래 단위의 값, $x_c$는 선택한 표준 단위의 값, $a_u$는 환산 계수(표준 단위/원래 단위), $b_u$는 오프셋(표준 단위)이다. 예를 들어 시간 단위 min에서 s로는 $a_u=60$ s/min, $b_u=0$ s이다. 온도에서는 UCUM의 특수 변환을 참고해야 하며 모든 단위가 affine이라고 전제하지 않는다. https://ucum.org/ucum . 차원이 같은 것만으로 업무상 quantity kind가 동일하다고 단정하지 않는다. 물리적 측정 오차 및 calibration 적합성은 별도 판정이다. 구체적으로 우리 서비스의 quantity kind별 허용 단위 사전: not found.

## 5. 실제 제품은 어디에서 검증하는가

### 5.1 도구별 검증 시점과 추론 차이 (공식 문서, 열람 2026-11-29)

| 제품/운영 문서 | 검증·배포 시점 | 추론/기능상 주의 | 출처 |
|---|---|---|---|
| RDFLib pySHACL, 공개 구현 문서 | Python API/CLI, 독립 data+shape 파일 검증, 원격 SPARQL 읽기 모드 | 로컬 inference none(default), rdfs, owlrl, both. 원격 모드에서는 자체 추론 확장과 ontology mix-in, Rules, JS가 비활성. 원격의 사전 추론 여부는 별도 계약 | https://github.com/RDFLib/pySHACL |
| Apache Jena, Jena SHACL 및 Fuseki 문서 | CLI, Java API, 별도 fuseki:shacl endpoint; endpoint는 기본 자동 설치가 아님 | Core·SPARQL constraints; graph=default/named/union 및 target 지정. endpoint 호출을 모든 쓰기의 자동 commit guard로 간주 금지 | https://jena.apache.org/documentation/shacl/index.html |
| Eclipse RDF4J ShaclSail | commit() 때 변경 분석 및 검증; 증분/대량 전체 검사 설정 | 기본 단순 subclass reasoning, sh:entailment 지원 없음으로 문서화. 요구 추론이 없으면 사전 closure 또는 다른 검증 계약 필요 | https://rdf4j.org/documentation/programming/shacl/ |
| Ontotext GraphDB 11.0 | 저장소 생성 때 SHACL 지원 설정, RDF4J 기반 검증 및 named graph별 shapes | 기본 별도 graph 검증; union 기능은 실험적이며 성능 저하 가능성 표시. 동일 제품이라도 설정에 따라 뷰가 달라짐 | https://graphdb.ontotext.com/documentation/11.0/shacl-validation.html |
| Stardog Union, Integrity Constraint Validation | on-demand 검사 또는 명시적으로 icv.enabled=true를 설정한 guard mode | 기본 ICV 추론 꺼짐; reasoning 활성화 가능. SPARQL pre-binding 일부, property validators, AF/JS 미지원 문서 확인 | https://docs.stardog.com/data-quality-constraints |
| TopQuadrant TopBraid EDG 9.4, SHACL Validation | asset collection ontology에 있는 제약 검증, 위반 및 수정 제안 | 제품 문서의 incomplete data(SHACL 1.2) 기능은 2017 Core 호환 범위로 간주하지 않음 | https://docs.topquadrant.com/classic/latest/reference/SHACLValidation.html |
| EC DG DIGIT ITB | version/type별 RDF 검증 서비스 또는 suite 기반 적합성 시험 | shapes/imports 및 input을 구성 가능. 사내 profile의 실행과 외부 anonymous 검사 서비스 분리 | https://www.itb.ec.europa.eu/docs/guides/latest/validatingRDF/ |

[미확립] 동일 entailment 옵션 이름을 사용한다는 이유만으로 엔진 전체의 추론 폐쇄·보고서 일치가 보장되지 않는다. SHACL 2017에서 요구된 entailment가 미지원인 경우의 failure 정책과 각 제품 실제 구현 문서가 달라지는 지점을 고정 fixture로 확인해야 한다. RDF4J에서 지원하지 않는다고 문서화한 sh:entailment를 자동 무시하도록 두지 말고 우리 wrapper가 profile을 검증한다. https://www.w3.org/TR/shacl/#shacl-rdfs ; https://rdf4j.org/documentation/programming/shacl/ ; https://docs.stardog.com/data-quality-constraints .

### 5.2 운영 수치: 성능 관련 기본값과 보고서 잘림

[운영] Eclipse RDF4J 공식 문서의 설정값을 확인했다. 다음 숫자는 모두 설정값이지 벤더의 최대 처리 성능 또는 산업 공통값이 아니다. https://rdf4j.org/documentation/programming/shacl/ .

| 설정 | 문서 수치 | 실무 의미 |
|---|---:|---|
| transactionalValidationLimit | 기본 500,000 statements | RDF4J 4.0.0부터 설정 한도 초과 대형 transaction을 bulk로 자동 전환 가능; serializable validation과 자동 bulk가 호환되지 않는다고 명시 |
| validationResultsLimitTotal | 기본 1,000,000 results | 보고서 전체 위반 결과 상한 |
| validationResultsLimitPerConstraint | 기본 1,000 results | constraint component별 상한 |
| 결과 상한 -1 | 상한 제거 | 시험용 전체 결과 수집 시 사용 |
| 결과 상한 0 | 검사하되 빈 보고서 결과 | 위반 단위 정확도 평가에는 사용하지 말 것 |

RDF4J는 잘린 보고서에 rdf4j:truncated를 표시한다. [제안] 보고서가 잘린 경우 BLOCK 여부만 쓰고 정확한 위반 precision/recall을 계산하지 않는다. 골드 적합성 시험에서는 제한 제거, abort 비활성, 모든 필요 검사 결과 수집을 요구한다. 실제 대량 생산에서는 제한 보고서로 우선 차단하되 독립 품질 분석용으로 전체 또는 명확한 층화 표본 시험을 별도 수행한다. https://rdf4j.org/documentation/programming/shacl/ .

[공개 실측/낮은 증거 강도] Håvard Ottestad, 2019-04-16, Eclipse rdf4j-dev mailing list, Shacl performance. RDF4J 3.0.0-SNAPSHOT에서 DCAT 데이터 500,000 triples를 작성자의 노트북으로 약 6초에 단발 검사했다고 보고한다. MemoryStore 및 RDFS reasoning이 필요하지 않은 조건의 최적화에 관해 설명한다. CPU/RAM, 정확한 shape 수, 위반 분포, 분산, 추론 활성화 결과는 not found. 이 수치의 단순 나눗셈은 약 83,000 triples/s이지만(근사), 그 값은 해당 조건의 규모/시간일 뿐 선형 확장이나 성능 SLA가 아니다. https://www.eclipse.org/lists/rdf4j-dev/msg01066.html .

[운영] GraphDB는 대량 검증에서 SELECT 결과 캐시의 메모리 비용을 지적하고, RDF4J는 Bulk가 캐시와 병렬 검증을 끄고 끝에 전체 검증을 수행하도록 설명한다. 그러므로 캐시·병렬·증분은 항상 더 빠르다는 가정이 성립하지 않는다. https://graphdb.ontotext.com/documentation/11.0/shacl-validation.html ; https://rdf4j.org/documentation/programming/shacl/ . 같은 엔진/그래프/shape에서 추론 none·RDFS·RL별 벤더 생산 실측의 통제된 공개 비교: not found. 기존 일반 보고서의 학술 성능 비교는 별도이며 이 관점에서는 같은 수치를 재인용해 벤더 운영 결과인 것처럼 제시하지 않는다.

### 5.3 우리 운영에서 실제로 비교해야 할 계측식

[제안] $N_0=|G_{\mathrm{raw}}|$, $N_e=|G_{\mathrm{sem},e}|$, $D=|\Delta^+\cup\Delta^-|$ (각각 트리플 수), $F=|\bigcup_s F_s|$ (서로 다른 focus node 수), $S$=실행 shape 수, $H$=보고서 위반 결과 수. 엔진별 통계 단위가 statements/quads/triples 중 무엇인지 별도 표기한다.

$$A_e=\frac{N_e}{N_0}\quad(N_0>0),\qquad
t_{\mathrm{total}}=t_{\mathrm{read}}+t_{\mathrm{closure}}+t_{\mathrm{validate}}+t_{\mathrm{report}}+t_{\mathrm{publish}}.$$

$A_e$는 추론 증폭률(무차원 배수), 각 $t$는 경과 시간(s)이며 직렬 단계 정의다. 단계가 중첩되면 총 wall-clock 시간은 별도 측정하고 단순 합을 강제하지 않는다.

$$L_{95}=\mathrm{quantile}_{0.95}(t_1,\ldots,t_n),\qquad
r_{\mathrm{timeout}}=\frac{n_{\mathrm{timeout}}}{n_{\mathrm{attempt}}},\qquad
r_{\mathrm{commit}}=\frac{n_{\mathrm{accepted}}}{n_{\mathrm{attempt}}}.$$

$n$=동일 조건 완료 측정 반복 수, $L_{95}$ 단위 s, $r$은 비율. timeout 및 exception을 완료 시간 표본에서 빼면 그 건수를 별도 반드시 보고한다. 메모리 peak는 MiB, cache warm/cold, thread count, version, concurrent writes, inference materialization 시점을 기록한다. 이 지표들은 본 프로젝트의 제안 정의이며 산업 평균 수치가 아니다. 근거가 되는 설정 차이와 검사 범위: https://rdf4j.org/documentation/programming/shacl/ ; https://graphdb.ontotext.com/documentation/11.0/shacl-validation.html ; https://docs.stardog.com/data-quality-constraints .

시험 축은 raw/closure, 전체/작은 변경/큰 변경/삭제, 단순 predicate/sequence/inverse/qualified count/SPARQL, 그래프 간 참조, 정상/오류 집중, full/truncated report, 동시성, schema 변경으로 나눈다. 예로 $10^3,10^4,10^5,10^6$ triples의 시험점을 둘 수 있지만 이는 크기 측정 계획이며 운영 분포에서 도출한 수치가 아니다. 실제 우리 그래프 크기·SLA 및 각 조건의 P95: not found. 작은 합성 그래프에서 빠르다는 이유로 증분 검사나 materialized view에 대한 production 승인 금지.

## 6. 규범 적합성 시험과 공개 자료를 실제 운영에 연결

[표준/공개 적합성] W3C RDF Data Shapes Working Group, SHACL Test Suite and Implementation Report, https://w3c.github.io/data-shapes/data-shapes-test-suite/ . 테스트 manifest와 EARL 결과를 이용하는 공개 구현 보고서에서 다음 값을 확인했다. 표는 제출 당시 결과이며 오늘의 버전이나 도메인 성능 보증이 아니다.

| 구현 | 보고서 갱신일 | 승인 시험 중 통과 | W3C 표의 표시 |
|---|---|---:|---:|
| pySHACL | 2018-09-24 | 119 / 121 | 99% |
| TopBraid SHACL API | 2017-10-24 | 121 / 121 | 100% |
| dotNetRDF | 2019-07-01 | 121 / 121 | 100% |
| Corese SHACL | 2017-05-04 | 98 / 121 | 81% |

출처: https://w3c.github.io/data-shapes/data-shapes-test-suite/ . 이 수치는 구현자가 제출한 공개 시험 결과이며 분모는 표에 있는 121개 시험이지 생산 노드 수, 규칙 종류 전체 또는 독립 위반 수가 아니다. 같은 시험 항목 수라도 현재 엔진 버전의 수정·회귀·기능 추가를 추적해야 한다. 현재 배포하려는 정확한 버전들의 전체 기능 및 추론별 최신 독립 conformance 표: not found.

$$C_{\mathrm{suite}}=\frac{n_{\mathrm{pass}}}{n_{\mathrm{required}}},\qquad
C_{\mathrm{exec}}=\frac{n_{\mathrm{executed}}}{n_{\mathrm{required}}}.$$

$n_{\mathrm{required}}$ = 고정 manifest에서 우리 사용 기능에 해당하는 필수 시험 수, $n_{\mathrm{executed}}$ = 결과가 실제 생성된 시험 수(예외 포함 여부는 기록하되 별도 열), $n_{\mathrm{pass}}$ = 기대 결과와 일치한 시험 수. 모두 개수, C는 무차원 비율. partial, no data, unsupported, timeout은 pass에 포함하지 않는다. 두 식은 구현 보고서 형식에서 도출한 프로젝트 지표이며 표준의 인증 공식이라고 주장하지 않는다. https://w3c.github.io/data-shapes/data-shapes-test-suite/ .

### 6.1 확보할 공개 fixture 목록

| 원문 | 확보·실행 범위 | URL |
|---|---|---|
| W3C 공개 test tree 및 manifest | Core cardinality, datatype, path, closed, logical, SPARQL를 사용 범위에 맞게 pin | https://github.com/w3c/data-shapes/tree/gh-pages/data-shapes-test-suite/tests |
| W3C minCount 및 inverse path 예제 | 필수값 부재 및 경로 검사를 분리 | https://github.com/w3c/data-shapes/blob/gh-pages/data-shapes-test-suite/tests/core/property/minCount-001.ttl ; https://github.com/w3c/data-shapes/blob/gh-pages/data-shapes-test-suite/tests/core/path/path-inverse-001.ttl |
| pySHACL 테스트 및 기능 문서 | 사용 패키지 tag/commit과 test tree를 함께 저장, 옵션별 재검사 | https://github.com/RDFLib/pySHACL/tree/master/test ; https://github.com/RDFLib/pySHACL/blob/master/FEATURES.md |
| SEMIC DCAT-AP 3.0.1 | 필수/권고/선택 및 선택 객체가 존재할 때 조건 검사 선례 | https://semiceu.github.io/DCAT-AP/releases/3.0.1/ |
| ENTSO-E CGMES CAS | 문서·profile·test configurations 버전 분리; 도메인 fixture 선정 절차 선례 | https://www.entsoe.eu/data/cim/cim-conformity-and-interoperability/ |
| EC Interoperability Test Bed | local container 기반 profile validation, API 및 구조화 결과 | https://www.itb.ec.europa.eu/docs/guides/latest/validatingRDF/ |

W3C 시험 명세 및 공개 목록을 확인했지만 각 test file을 모두 내려받아 실행하지 않았다. 운영 그래프의 성능과 mutation 적합성은 별도다.

## 7. 독립 판정, 위반 precision/recall, 검색·근거 평가

### 7.1 위반 검출 및 게이트 판정

[제안] 같은 입력·shape·mode에서 기대 위반을 사람이 고정한 정답 집합 $V^*$, 후보 엔진의 정규화 보고 결과를 $\hat V$로 둔다. 위반 key는 (fixtureID, graphVersion, mode, focusNodeID, ruleID, path, value 또는 missing sentinel)로 고정하고, 하나의 위반 규칙마다 결과를 여러 개 보고하는 엔진 간 중복 처리를 합의한다. 예를 들어 minCount의 missing value에 강제로 실제 값 IRI를 요구하지 않는다. blank node와 path 표현을 안정된 rule ID/정규화 표현으로 정리한다. 보고서의 근거 필드는 W3C Validation Report 규격에 정의되어 있다. https://www.w3.org/TR/shacl/#validation-report ; 비교 시험 운영 근거 https://www.itb.ec.europa.eu/docs/guides/latest/validatingRDF/ .

$$TP=|\hat V\cap V^*|,\quad FP=|\hat V\setminus V^*|,\quad FN=|V^*\setminus\hat V|.$$
$$P=\frac{TP}{TP+FP},\qquad R=\frac{TP}{TP+FN},\qquad F_1=\frac{2PR}{P+R}=\frac{2TP}{2TP+FP+FN}.$$

TP/FP/FN 단위는 정규화된 위반 key 수(개), P/R/F1은 무차원. 분모 0은 N/A로 처리한다. 전체 violation report가 필요하며 잘린 보고서 또는 미실행 결과는 평가 실패/불완전으로 구분한다. 이 식은 위반을 양성 집합으로 간주한 일반 precision/recall의 적용이지 ISO가 지정한 합격 임계값이 아니다. 수식의 평가 개념 참고: https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; 데이터 품질 측정 요구의 표준적 맥락 https://www.iso.org/standard/35749.html .

$$\mathrm{FAR}_{graph}=\frac{\#\{i:y_i=\mathrm{BLOCK},\hat y_i=\mathrm{PASS}\}}{\#\{i:y_i=\mathrm{BLOCK}\}},\qquad
\mathrm{FBR}_{graph}=\frac{\#\{i:y_i=\mathrm{PASS},\hat y_i=\mathrm{BLOCK}\}}{\#\{i:y_i=\mathrm{PASS}\}}.$$

$y_i$는 독립 정답, $\hat y_i$는 실제 publication wrapper의 허용/차단, 분모는 정상/불량 fixture 그래프 수(개). 오류나 timeout은 별도 집계하고 채택 계약에서는 실패로 둔다. 엔진 결과가 틀려도 외부 wrapper가 차단할 수 있으므로 엔진 rule-level 점수와 최종 게이트 점수 둘 다 기록한다.

$$C_{\mathrm{target}}=\frac{|F_{\mathrm{expected}}\cap F_{\mathrm{checked}}|}{|F_{\mathrm{expected}}|}.$$

기대 대상 노드 수 대비 실제 검사 대상으로 확인된 노드 수. 예상 대상 집합은 ingest manifest와 독립 fixture에서 얻고 검증기가 스스로 선택한 대상만 분모로 삼지 않는다. 그래프에 타입을 지워 공허한 통과가 생기는 경우를 별도 시험한다. https://www.w3.org/TR/shacl/#targets ; https://jena.apache.org/documentation/shacl/index.html .

### 7.2 검색 품질과 claim–evidence는 검증 적합성 점수에 합치지 않는다

[운영] Microsoft Foundry, Microsoft Learn, Retrieval-Augmented Generation (RAG) evaluators, 열람일 2026-11-29, 공식 제품 문서는 human-labeled query relevance를 갖는 Document Retrieval 평가와 LLM judge를 사용하는 Retrieval, Groundedness 평가를 구분한다. retrieval_ground_truth에는 document_id, query_relevance_label이 들어가며, retrieved_documents에는 문서 ID와 검색 점수가 들어간다. 예시 평가 지표는 fidelity/NDCG/holes 등이다. 이 제품이 특정 연구 도서관의 독립 판정 일치도를 보증하는 것은 아니다. https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators .

[제안] 독립 qrels 레코드와 claim–evidence 레코드 두 종류를 별도 배포한다.

| 판정 레코드 | 필수 참조·조건 | 독립성 계약 |
|---|---|---|
| query–document | query ID/version, original query text, doc ID/version, 판정 ID/label, 기준일/판정자 role | 동일 검색기가 만든 순위만으로 gold를 만들지 않음; 한영 과거 용어, 조건, 측정값, 미해결 질문을 층화 |
| claim–evidence | claim ID/version, evidence ID/version, source locator, 판정 상태, 평가 범위/조건, 판정 ID | 원문을 별도 검토; supports/refutes/insufficient/not-judged를 구별; 상충 판정의 해소 이력 보존 |
| 평가 manifest | 질의·문서·근거 snapshot, 판정 rubric/version, 평가에 사용할 gold 범위 | 훈련·개발·최종 평가 분리; 동일 문서/결정의 유사 버전 누출 여부 점검 |

검색 평가에서 $L_q$를 query q의 독립적으로 관련 있다고 판정한 문서 버전 집합, $K_q$를 검색기가 돌려준 상위 k개의 서로 다른 문서 버전 집합으로 둔다.

$$P@k(q)=\frac{|L_q\cap K_q|}{k},\qquad R@k(q)=\frac{|L_q\cap K_q|}{|L_q|}.$$

k는 요청한 결과 슬롯 수(개), 미반환 슬롯은 관련 없음으로 취급하는 제안 계약, $|L_q|$는 해당 고정 골드의 관련 문서 수(개). 미판정 문서와 무관 문서를 혼동하지 않도록 qrels coverage 및 미판정 수를 별도 공개한다. recall은 전체 세계의 관련 문서가 아닌 알려진 골드에 대한 값이다. claim–evidence에 대해서도 별도 label별 집합으로 P/R을 계산하되 검색 관련성과 증거 지지를 서로 같은 label로 보지 않는다. https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://trec.nist.gov/data/reljudge_eng.html . 독립 claim–evidence 평가를 대체할 수 있는 산업 공통 SHACL 표준, 합격 임계값, 우리 자료의 판정자 간 agreement: not found.

## 8. 실제 변이 fixture와 기각 계약

### 8.1 정상 입력과 지역 profile 예시

아래 데이터는 X055용 합성 예시이며 실제 물리 실험의 측정 결과가 아니다. 문서에서 요구한 wrong unit, orphan link, conflicting cardinality 및 정상 optional data를 확인하기 위해 다른 정상 단위와 확장 속성도 포함한다. 구조 근거: https://www.w3.org/TR/shacl/ ; 단위 코드 근거 https://ucum.org/ucum ; 정상 선택 속성 선례 https://semiceu.github.io/DCAT-AP/releases/3.0.1/ .

~~~turtle
@prefix ex: <https://example.org/x055-practice/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
ex:m a ex:Duration ;
  ex:value "30"^^xsd:decimal ;
  ex:unit "s" ;
  ex:evidence ex:e ;
  ex:schema ex:v1 .
ex:e a ex:Evidence ;
  ex:source <https://example.org/source> .
~~~

다음 shapes는 해당 fixture 전용으로 명시한 운영 최소 예시이다. 운영에서는 manifest의 모든 대상에 일반화해야 한다. 이 예제는 source IRI의 형태와 해당 Evidence의 필수 속성을 검사하지만, 외부 웹 접근 및 내용의 진실까지 보증하지 않는다. 정상 선택 note와 extension에는 closed shape를 사용하지 않는다.

~~~turtle
@prefix ex: <https://example.org/x055-practice/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:DurationShape a sh:NodeShape ;
  sh:targetNode ex:m ;
  sh:property ex:T, ex:C, ex:D, ex:U, ex:E, ex:V .
ex:T a sh:PropertyShape ;
  sh:path rdf:type ; sh:hasValue ex:Duration .
ex:C a sh:PropertyShape ;
  sh:path ex:value ; sh:minCount 1 ; sh:maxCount 1 .
ex:D a sh:PropertyShape ;
  sh:path ex:value ; sh:datatype xsd:decimal .
ex:U a sh:PropertyShape ;
  sh:path ex:unit ; sh:minCount 1 ; sh:maxCount 1 ;
  sh:in ( "s" "min" ) .
ex:E a sh:PropertyShape ;
  sh:path ex:evidence ; sh:minCount 1 ;
  sh:nodeKind sh:IRI ; sh:class ex:Evidence .
ex:V a sh:PropertyShape ;
  sh:path ex:schema ; sh:minCount 1 ; sh:maxCount 1 ;
  sh:hasValue ex:v1 .
ex:EvidenceShape a sh:NodeShape ;
  sh:targetClass ex:Evidence ; sh:property ex:S .
ex:S a sh:PropertyShape ;
  sh:path ex:source ; sh:minCount 1 ; sh:nodeKind sh:IRI .
~~~

원문 누락을 다른 graph의 원문으로 충족시키지 않도록 fixture는 해당 검사 뷰를 고정한다. 원문 레코드 자체의 외부 해결 여부는 별도 application gate다. 이 예제에서 source shape ex:U의 여러 constraint component를 하나의 업무 rule로 묶어 정규화하고 정답 key를 비교할 수 있다. 정확한 component-level 정답도 실제 엔진 자격 시험에서는 별도 구성해야 한다.

### 8.2 변이 실행 결과: 독립 gold 대조 단계만 실제 수행

**실행 사실:** 현재 로컬 환경의 RDFLib 7.5.0으로 정상 Turtle을 파싱하고, 아래 13개 fixture를 각각 정상 그래프의 독립 복사본에서 실제 수정했다. 각 예상 rule 집합을 미리 지정한 뒤 직접 RDF 트리플을 확인하는 좁은 oracle을 실행하여 13/13 일치했다. 정상 5개, 불량 8개, 기대 업무 위반 key 총 10개다. 이 수치는 이 보고서를 작성하며 얻은 자체 fixture 결과이고 외부 공표 수치가 아니다. 재현 가능한 합성 데이터·변이·oracle을 아래에 남긴다. 독립적인 엔진 conformance 시험 결과와 동일하지 않다.

| ID | 정상 그래프 대비 변이 | 기대 rule 집합 | oracle 실제 결과 | triples |
|---|---|---|---|---:|
| P00 | 원본 | ∅ PASS | PASS | 7 |
| P01 | ko note 추가 | ∅ PASS | PASS | 8 |
| P02 | s를 min으로 교체(값은 그대로; 단위 호환성만 시험) | ∅ PASS | PASS | 7 |
| P03 | s를 kg으로 교체 | U | U | 7 |
| P04 | evidence를 레코드 없는 ex:external로 교체 | E | E | 7 |
| P05 | decimal 값 31 추가 | C | C | 8 |
| P06 | decimal 30을 문자열 30으로 교체 | D | D | 7 |
| P07 | e의 source 삭제 | S | S | 6 |
| P08 | ex:v1을 ex:v2로 교체 | V | V | 7 |
| P09 | m의 Duration 타입 삭제 | T | T | 6 |
| P10 | kg, 고아 링크, 값 31 동시 추가/교체 | C,E,U | C,E,U | 8 |
| P11 | 기존과 동일한 값 triple 재삽입 | ∅ PASS | PASS | 7 |
| P12 | 허용된 extension 추가 | ∅ PASS | PASS | 8 |

P02는 같은 물리적 시간값이 보존되었음을 시험한 것이 아니라 호환되는 단위를 허용하는지 시험한다. 물리값 보존 환산은 별도 fixture로 요구한다. P11은 RDF의 집합 semantics를 시험한다. P09는 class target만 사용하면 사라질 수 있는 record를 manifest에서 고정해 검사한다. 출처: https://www.w3.org/TR/rdf11-concepts/ ; https://www.w3.org/TR/shacl/#targets ; https://ucum.org/ucum .

~~~python
from rdflib import Graph, Namespace, Literal, RDF, XSD, URIRef
E = Namespace("https://example.org/x055-practice/")
m, ev, ext = E.m, E.e, E.external
base = """@prefix ex: <https://example.org/x055-practice/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
ex:m a ex:Duration ; ex:value "30"^^xsd:decimal ;
     ex:unit "s" ; ex:evidence ex:e ; ex:schema ex:v1 .
ex:e a ex:Evidence ; ex:source <https://example.org/source> ."""
val = (m, E.value, Literal("30", datatype=XSD.decimal))
u = (m, E.unit, Literal("s"))
l = (m, E.evidence, ev)
typ = (m, RDF.type, E.Duration)
schema = (m, E.schema, E.v1)
src = (ev, E.source, URIRef("https://example.org/source"))
cases = {
 "P00": ([], [], set()),
 "P01": ([], [(m,E.note,Literal("참고",lang="ko"))], set()),
 "P02": ([u], [(m,E.unit,Literal("min"))], set()),
 "P03": ([u], [(m,E.unit,Literal("kg"))], {"U"}),
 "P04": ([l], [(m,E.evidence,ext)], {"E"}),
 "P05": ([], [(m,E.value,Literal("31",datatype=XSD.decimal))], {"C"}),
 "P06": ([val], [(m,E.value,Literal("30"))], {"D"}),
 "P07": ([src], [], {"S"}),
 "P08": ([schema], [(m,E.schema,E.v2)], {"V"}),
 "P09": ([typ], [], {"T"}),
 "P10": ([u,l], [(m,E.unit,Literal("kg")),(m,E.evidence,ext),
                (m,E.value,Literal("31",datatype=XSD.decimal))], {"U","E","C"}),
 "P11": ([], [val], set()),
 "P12": ([], [(m,E.extension,Literal("extra"))], set()),
}

def oracle(g):
    out=set()
    get=lambda s,p:set(g.objects(s,p))
    if (m,RDF.type,E.Duration) not in g: out.add("T")
    v=get(m,E.value)
    if len(v)!=1: out.add("C")
    if any(not isinstance(x,Literal) or x.datatype!=XSD.decimal
           or x.ill_typed for x in v): out.add("D")
    units=get(m,E.unit)
    if len(units)!=1 or not units <= {Literal("s"),Literal("min")}:
        out.add("U")
    es=get(m,E.evidence)
    if not es or any((x,RDF.type,E.Evidence) not in g for x in es):
        out.add("E")
    if any(not get(x,E.source) for x in g.subjects(RDF.type,E.Evidence)):
        out.add("S")
    if get(m,E.schema)!={E.v1}: out.add("V")
    return out

def mutated(rm,add):
    g=Graph().parse(data=base,format="turtle")
    for triple in rm:
        assert triple in g
        g.remove(triple)
    for triple in add: g.add(triple)
    return g

for cid,(rm,add,expected) in cases.items():
    g=mutated(rm,add)
    assert oracle(g)==expected
    print(cid,len(g),sorted(expected))
~~~

이 oracle은 사전 지정한 fixture에 특화된 검사이며 SHACL 전체 구현이 아니다. 특히 arbitrary class inheritance, datatype lexical edge case 전체, 외부 파일 존재, 주석 타입, 모든 shape component를 구현하지 않는다. 독립 전문가의 실제 운영 데이터 판정도 아직 아니다. RDFLib는 로컬에 있었지만 pySHACL/OWL-RL은 없었다. pip로 pySHACL 설치를 시도했으나 현재 환경에서는 No matching distribution found로 실패했다. 따라서 pySHACL, Jena, Stardog, RDF4J 등 후보 검증기의 실제 위반 precision/recall, graph verdict, 실행 시간: not found (미실행/미측정). 구현을 합격 처리하지 않는다.

### 8.3 실제 엔진에 적용할 자격 시험 harness (실행 예정이 아닌 재현 절차 명세)

위 shapes를 shapes.ttl에 저장하고 해당 suite의 각 정상/변이 데이터를 동일한 방식으로 공급한다. pySHACL README의 validate API와 inference 설정을 따른다. https://github.com/RDFLib/pySHACL . 아래 코드는 같은 환경에서 패키지를 확보한 후 실행하기 위한 명세이며 이번 작성 환경에서 엔진 실행하지 않았다.

~~~python
from pyshacl import validate
from rdflib import Graph, Namespace, RDF
SH = Namespace("http://www.w3.org/ns/shacl#")
shapes = Graph().parse("shapes.ttl", format="turtle")
for cid,(rm,add,gold) in cases.items():
    g=mutated(rm,add)
    conforms,report,txt=validate(
        g,shacl_graph=shapes,inference="none",
        meta_shacl=True,abort_on_first=False,
        allow_warnings=False,allow_infos=False,
        advanced=False,js=False,do_owl_imports=False,
        inplace=False)
    assert isinstance(report, Graph), (cid,"validator failure")
    report_nodes=list(report.subjects(RDF.type,SH.ValidationReport))
    assert len(report_nodes)==1, (cid,"missing/ambiguous report")
    findings=set()
    for result in report.objects(report_nodes[0],SH.result):
        shape=report.value(result,SH.sourceShape)
        focus=report.value(result,SH.focusNode)
        assert shape is not None and focus is not None
        assert str(shape).startswith(str(E)), (cid, shape)
        rid=str(shape)[len(str(E)):]
        assert rid in {"T","C","D","U","E","V","S"}, (cid,rid)
        # In this small fixture only m and e are valid focus nodes.
        assert focus == (ev if rid=="S" else m), (cid,focus)
        findings.add(rid)
    assert conforms == (not gold), (cid,txt)
    assert findings == gold, (cid,findings,gold)
    report.serialize(destination=cid+".report.ttl",format="turtle")
~~~

이 harness는 고정 fixture의 업무 rule 단위 key를 비교한다. 일반화 단계에서 resultPath/value/component까지 별도 비교, full report 및 timeout/exception 확인, semantic mode별 독립 gold 비교가 필요하다. 대상 노드 누락을 확인하려면 shape 대상과 manifest의 기대 대상을 별도로 확인한다.

### 8.4 정상 자료 차단 또는 위반 누락의 기각 조건

[제안] 알려진 고정 suite에서 FN=0, FP=0(분모 있는 경우 P=R=1), 정상 fixture 차단 0, 불량 fixture 허용 0, required test 미실행/오류 0을 요구한다. 이는 사용자 요구의 엄격한 표현이며 ISO/IEC 또는 벤더가 제공하는 산업 공통 한계값이 아니다. 유한 fixture에서 FN=0이 모든 생산 데이터 FN=0을 보증하지 않는다. 출처 및 선례: https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://www.entsoe.eu/data/cim/cim-conformity-and-interoperability/ ; https://www.iso.org/standard/35749.html .

예를 들어 P03을 놓치는 datatype-only 검사기, P01/P12를 막는 잘못된 closed shape, P10에서 첫 번째 위반만 보고하고 전체 검출이라고 주장하는 설정, P09를 검사 대상으로 넣지 않는 설정은 **해당 profile에서 기각**한다. 이는 기대 정답에 대한 논리적 기각 규칙이지 실제 상용 엔진이 이런 결함을 가진다는 주장이 아니다.

| 추가 시험 | 정상 대조 및 오류 | 판정 |
|---|---|---|
| schema cardinality 충돌 | 같은 conjunctive target/path에서 minCount 2, maxCount 1 vs 정상 min=0/max=1 witness | 충돌 profile 배포 거부; meta-SHACL만 신뢰 금지 |
| 경계 혼합 | 승인 dependency의 실제 evidence vs 다른 version에만 존재하는 evidence | 전자는 PASS, 후자는 BLOCK |
| 추론이 가린 원본 누락 | RDFS domain/range로 타입이 보완된 경우 | raw gate에는 기존 누락 결과 유지 |
| 관계 파생 | 승인 subProperty 관계로 semantic path 생성 | mode별 독립 gold를 고정; raw와 semantic이 동일해야 한다고 강제하지 않음 |
| 선택적 객체 | en 번역 없음 vs 번역이 있지만 잘못된 언어 태그 | 부재 PASS, 제공된 값의 계약 위반만 정해진 severity |
| 조건부 주장 | 미해결이고 증거 없음 vs 확정 측정 주장인데 필수 증거 없음 | 전자는 PASS, 후자는 BLOCK |
| 금지된 단위/정상 환산 | kg으로 Duration 입력 vs 0.5 min과 30 s의 환산 결과 | 오류 차단, 정상 호환 값 허용; 별도 환산 oracle |
| 삭제와 동시 수정 | evidence 삭제 후 연결 남음 vs 연결 및 관련 삭제가 함께 일어난 정상 상태 | transaction 후 전체 불변식 검사 |
| 독립 판정 승격 | 미판정 두 후보 vs 검토된 gold에 없는 판정자/버전 | 미판정 공개 정책에 맞춰 허용, gold 승격 차단 |
| 검사 실패 | timeout, unsupported entailment, 잘린 보고서 | 적합성 평가 기각; 출판은 명시된 fail-closed 정책 |

추가 시험은 이번 실행하지 않았다: not found. 출처: https://www.w3.org/TR/shacl/ ; https://rdf4j.org/documentation/programming/shacl/ ; https://docs.stardog.com/data-quality-constraints ; https://semiceu.github.io/DCAT-AP/releases/3.0.1/ ; https://ucum.org/ucum .

## 9. 도입 절차와 실무–학술의 차이

[제안] 현시점에는 새 상용 엔진을 고르는 것보다 승인 profile과 atomic promotion contract를 먼저 정의하는 편이 우선이다. 후보로 파일 기반 pySHACL, 기존 Jena/Fuseki에 붙이는 검증 서비스, 대량 트랜잭션 검증용 RDF4J 및 상용 guard를 비교한다. 실제 현재 프로젝트에 어느 엔진과 버전이 설치되어 있는지는 이번에 확인하지 않았으므로 선정하지 않는다. 다음은 운영 선례에서 도출한 절차다. https://jena.apache.org/documentation/shacl/index.html ; https://rdf4j.org/documentation/programming/shacl/ ; https://docs.stardog.com/data-quality-constraints ; https://www.itb.ec.europa.eu/docs/guides/latest/validatingRDF/ .

~~~text
신뢰되지 않은 ingest -> 원본 보존 / 후보 snapshot
  -> 승인된 TBox/RBox / shapes / dependency bundle 조회
  -> schema 문법 / 버전 / fixture witness 검사
  -> asserted gate + manifest 대상 검사
  -> 지정된 inference view 생성 및 기록
  -> semantic gate
  -> application gate (단위, 참조, 이력, 독립 판정 승격)
  -> 전체 결과 및 실패/경고/절단 여부 보관
  -> 동일 snapshot을 원자적으로 승격 (실패는 격리)
  -> 검색과 근거 독립 평가 (별도 점수)
~~~

실무에서 특히 검사해야 할 것은 배포 동시성이다. 검증 직후 다른 작성자가 그래프를 바꾸면 검사된 것과 공개된 것이 달라질 수 있다. 따라서 후보 불변 스냅샷에 검증 결과를 귀속하고 현재 공개 포인터를 해당 버전으로 원자적 변경한다. 그래프 저장소의 commit validation을 사용하더라도 shape 버전·dependency snapshot·출판 상태 승격 등 외부 계약을 별도 확인한다. https://rdf4j.org/documentation/programming/shacl/ ; https://docs.stardog.com/data-quality-constraints .

| 실무에서 흔히 확인되는 요구(공식 구현/기관 선례) | 일반 이론/학술 결과만으로 부족한 이유 | 채택 정책 |
|---|---|---|
| profile/시험 버전과 지원 기능 표시 | 작은 테스트의 완전 통과는 모든 업무/버전에 대한 보증 아님 | CGMES식 버전별 적합성 registry |
| named graph 경계 | 추론 의미가 같아도 실제 dataset view가 다를 수 있음 | raw/semantic 각각 graph manifest |
| 보고서 제한 | 빠른 rejection과 모든 위반 검출은 다른 목표 | 완전 보고서 회귀 시험; 생산 요약과 분리 |
| 추론의 설정 차이 | 이론상의 entailment regime가 실제 제품에서 모두 지원되지 않음 | 모드별 capability 및 gold 고정 |
| 정상 optional 데이터 허용 | 필수 제약을 강하게 하면 무조건 품질이 높아지는 것이 아님 | mandatory/recommended/optional 조건 계약 |
| 독립 근거 판정 | 링크가 있고 타입이 맞다고 주장 내용이 옳지는 않음 | 별도 판정자·원문 범위·평가 레코드 |

근거: https://www.entsoe.eu/data/cim/cim-conformity-and-interoperability/ ; https://graphdb.ontotext.com/documentation/11.0/shacl-validation.html ; https://rdf4j.org/documentation/programming/shacl/ ; https://semiceu.github.io/DCAT-AP/releases/3.0.1/ ; https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators .

## 10. 확립·운영·미확립 및 조사 한계

| 사항 | 판정 | 근거 |
|---|---|---|
| 컴퓨터로 검사 가능한 교환 형식과 사실 정확성의 차이 | 표준의 범위로 확립 | https://www.iso.org/standard/78501.html |
| SHACL Core 경로·카디널리티·datatype | W3C 규범으로 확립 | https://www.w3.org/TR/shacl/ |
| 산업 모델의 application profile, 버전·시험 구성·적합성 registry | 실제 운영 선례 | https://www.entsoe.eu/data/cim/cim-conformity-and-interoperability/ |
| 선택 정보 허용, 권고 및 코드 목록 해석 | 실제 교환 profile 선례 | https://semiceu.github.io/DCAT-AP/releases/3.0.1/ |
| 모든 검증기에서 동일 추론 결과/속도 | 미확립; 서로 다른 모드와 지원 문서 | https://rdf4j.org/documentation/programming/shacl/ ; https://github.com/RDFLib/pySHACL ; https://docs.stardog.com/data-quality-constraints |
| 범용 표준 적합성 및 도메인 위반 precision/recall 동일성 | not found; W3C 역사적 표는 제한된 기능 시험 | https://w3c.github.io/data-shapes/data-shapes-test-suite/ |
| 생산 추론 활성화별 벤더 독립 처리 시간·메모리·위반별 P/R | not found; 2019 단일 개발자 보고는 비교 근거로 제한적 | https://www.eclipse.org/lists/rdf4j-dev/msg01066.html |
| 반도체/자동차 제조용 SEMI/VDA/VDI/ASTM/SAE의 직접 SHACL 출판 의무 및 수치 | not found (공개 자료 기준) | ISO/IEC/W3C 사례를 대신 채택 |
| 이번 엔진 실제 시험 결과 | not found (pySHACL 설치 실패) | 실제 수행한 것은 RDFLib fixture 13개와 자체 oracle의 일치 확인 |
| 프로젝트 운영 스키마, 그래프 규모, 엔진 버전, SLA, 독립 gold 실제 수치 | not found | 내부 운영 자료 및 검토 필요 |

유료 표준 본문과 원시 운영 로그에 접근하지 못한 점, SEMIC 뉴스 페이지 직접 열기에서 429가 발생한 점, 현재 환경에서 pySHACL 실행 불가한 점을 조사 한계로 남긴다. W3C와 pySHACL seed, 기존 일반 보고서는 확인했다. 자료 구조와 시험 게이트를 제안했지만 실제 저장소의 ontology/shapes를 바꾸거나 제품의 production 적합성을 인증하지 않았다.

## 11. 이 관점이 우리 사례에서 바꾸는 것 → 출처 대응표

| 권고 | 이 사례에 추가하는 변경 | 원문 출처 URL |
|---|---|---|
| P-R01. 교환 적합성과 사실 정확성 구분 | OWL 의미 모델·SHACL 출판 profile·근거 판정·물리 실험을 별도 계층으로 분리 | https://www.iso.org/standard/78501.html ; https://www.w3.org/TR/shacl/ |
| P-R02. 산업식 적합성 registry | application/schema/profile/suite/engine 버전과 지원 기능·검토자를 기록 | https://webstore.iec.ch/en/publication/63866 ; https://www.entsoe.eu/data/cim/cim-conformity-and-interoperability/ |
| P-R03. 필수/권고/선택 | 미해결 주장과 정상 선택 번역·추가 보고서를 허용, 존재할 때 조건 검사 | https://semiceu.github.io/DCAT-AP/releases/3.0.1/ |
| P-R04. 스냅샷/그래프 경계 | 허용 dependency만 포함, 전체 union의 무조건 사용 금지, shapes 권한 분리 | https://graphdb.ontotext.com/documentation/11.0/shacl-validation.html ; https://jena.apache.org/documentation/shacl/index.html ; https://rdf4j.org/documentation/programming/shacl/ |
| P-R05. 명시적 추론 모드 | raw와 semantic 검증 분리, remote/unsupported 모드를 허용된 것으로 오인 금지 | https://github.com/RDFLib/pySHACL ; https://docs.stardog.com/data-quality-constraints ; https://www.w3.org/TR/shacl/#shacl-rdfs |
| P-R06. 단위·카디널리티·경로 | unit dictionary version 및 quantity kind, 실제 근거 레코드 경로, exact cardinality 강제 | https://ucum.org/ucum ; https://webstore.iec.ch/en/publication/5381 ; https://www.w3.org/TR/shacl/#core-components |
| P-R07. 검사/승격 원자성 | 별도 on-demand 검사와 저장소 commit guard를 구별, 검증 스냅샷만 승격 | https://docs.stardog.com/data-quality-constraints ; https://rdf4j.org/documentation/programming/shacl/ ; https://jena.apache.org/documentation/shacl/index.html |
| P-R08. 위반 성능 지표 | 보고서 잘림과 조기 중단을 골드 검증에서 금지, 분모·오류·target coverage 명시 | https://rdf4j.org/documentation/programming/shacl/ ; https://www.iso.org/standard/35749.html ; https://www.w3.org/TR/shacl/#validation-report |
| P-R09. 실제 운영 계측 | 크기·추론·증분/대량·report 비용·동시성별 P95를 측정; 500,000 기본값이나 6초 개발자 보고를 SLA로 이식 금지 | https://rdf4j.org/documentation/programming/shacl/ ; https://www.eclipse.org/lists/rdf4j-dev/msg01066.html |
| P-R10. 공개 적합성/변이 시험 | W3C manifest와 local gold pin, unit/orphan/cardinality/optional 시험에서 FN·FP 0 계약, 엔진 미실행 합격 금지 | https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://github.com/RDFLib/pySHACL ; https://www.itb.ec.europa.eu/docs/guides/latest/validatingRDF/ |
| P-R11. 독립 검색/증거 평가 | query–document와 claim–evidence 골드의 버전·판정자·원문을 별도 관리, LLM judge나 shape 검사만으로 대체 금지 | https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://www.iso.org/standard/78501.html |
| P-R12. 운영 점수와 차단 분리 | 경고/선택 완성도 점수와 필수 출판 게이트를 분리, 다른 점수로 BLOCK 상쇄 금지 | https://data.europa.eu/mqa/methodology?locale=en ; https://semiceu.github.io/DCAT-AP/releases/3.0.1/ |
