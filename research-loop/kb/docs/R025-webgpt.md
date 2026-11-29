---
id: R025-webgpt
question_id: R025
domain: requirements-engineering
source: webgpt
title: ReqIF·OSLC RM·SysML v2 데이터 모델
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #25 — 표준별 목적과 표현 한계를 분리해 자체 요구사항 온톨로지와 외부 도구 간 교환 규약을 설계한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R025 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R025 연구 보고서 — ReqIF, OSLC RM, SysML v2의 요구사항 데이터 모델과 상호운용성: 네이티브 요구사항 온톨로지 설계

조사 기준일: 2026-11-29. 조사 방법: 일반 웹 검색, 표준 원문·규범 부속물 목록·산업 벤치마크·도구 구현 문서·연구 논문 대조. Deep Research 미사용.

## 0. 요약과 결론

**세 표준을 하나의 요구사항 모델로 합치지 말고, 하나의 내부 그래프에 세 가지 서로 다른 경계 어댑터를 둔다.** ReqIF는 교환 문서의 구조, OSLC RM은 분산된 리소스의 주소 및 링크, SysML v2는 시스템에 대한 요구·제약·만족·검증의 모델링을 중심으로 한다. 어느 하나도 이 프로젝트의 발화→결정→설계 조각→체크리스트→코드→시험 실행→채택 판정 전체를 규범적으로 정의하지 않는다. 이 결론은 세 규격의 범위를 비교한 본 보고서의 판단이다. 근거: https://www.omg.org/spec/ReqIF/1.2/PDF ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html ; https://www.omg.org/spec/SysML/2.0/Language/PDF

| 표준 | 채택할 핵심 | 채택하지 않을 가정 | 근거 |
|---|---|---|---|
| ReqIF 1.2 | 불변 식별자, 타입과 값의 분리, 문서 내 배치와 객체의 분리, 속성 있는 관계, 명시적 교환 범위 | XML이 유효하면 내용·이력·링크가 전부 살아 돌아온다 | https://www.omg.org/spec/ReqIF/1.2/PDF ; https://www.prostep.org/fileadmin/prod-pay-download-8c1d/ReqIF_Benchmark_2024_Short_Report.pdf |
| OSLC RM 2.1 + 선택적인 Configuration Management | URI 기반 추적, 방향과 의미가 지정된 관계, 리소스 형태, 구성 문맥 | URL이 같으면 같은 버전이며, 링크가 있으면 업무가 완료되었다 | https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-vocab.html ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/os/config-resources.html |
| SysML v2 + KerML + Systems Modeling API | 요구사항 정의/사용, 주체·가정·요구 제약, 만족 주장과 검증 사례의 구별, 요소 ID와 커밋 | 문서 요구사항 하나가 언제나 하나의 SysML 정의와 등가이며 텍스트 파일로 완전한 모델 교환이 가능하다 | https://www.omg.org/spec/SysML/2.0/Language/PDF ; https://www.omg.org/spec/KerML/1.0/PDF ; https://www.omg.org/spec/SystemsModelingAPI/1.0/PDF |

권고안: OSLC와 유사한 RDF 관계 어휘를 내부 추적 모델의 출발점으로 삼되, ReqIF의 형식화된 속성 및 배치 모델을 받아들이고, SysML v2에서 가져온 검증 가능한 요구 구조는 선택적 의미 모델로 구성한다. 내부 URI와 리비전은 외부 도구의 ID에 종속되지 않는다. 세 포맷으로의 투영은 일대일 등가 변환이 아니라, 손실 가능성을 명시한 부분 함수로 취급한다.

실증 근거의 요점: prostep ivip/VDA 2024 벤치마크(2025년 공개)는 132개 방향성 있는 RM 시스템 조합에서 변경된 요구사항 본문은 127건 성공/5건 미시험이었지만 모듈 간 링크 삭제는 62건 성공/44건 실패/26건 미시험이었다. 같은 포맷 내에서도 기능별 성적이 다르다. Syside의 ReqIF–SysML v2 변환 문서는 별도 식별자 메타데이터와 여러 필드의 왕복 누락을 직접 명시한다. 출처: https://www.prostep.org/fileadmin/prod-pay-download-8c1d/ReqIF_Benchmark_2024_Short_Report.pdf (그림 50, 62); https://docs.sensmetry.com/automator/reqif/mapping/ ; https://docs.sensmetry.com/python-lib/reqif/limitations/

## 1. 조사 범위, 용어, 근거의 강도

### 1.1 조사 대상과 버전

| 자료 | 발행 주체·연도·문서 | 사용 범위 |
|---|---|---|
| ReqIF 1.2 | OMG, 2016-07, formal/2016-07-01, 정식 표준 | https://www.omg.org/spec/ReqIF/1.2/About-ReqIF ; https://www.omg.org/spec/ReqIF/1.2/PDF |
| ReqIF 규범 기계 판독 자료 | OMG, 1.2 페이지가 열거하는 CMOF 및 XSD | https://www.omg.org/spec/ReqIF/20101201/reqif.cmof ; https://www.omg.org/spec/ReqIF/20110401/reqif.xsd ; https://www.omg.org/spec/ReqIF/20110402/driver.xsd |
| OSLC RM 2.1 Part 1~3 | OASIS Standard, 2021-06-21, 편집 Mark Schulte, Jad El-khoury (Part 2 표지) | https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-vocab.html ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-shapes.html |
| OSLC CM 1.0 | OASIS Open Projects, Configuration Management, Part 3 | https://docs.oasis-open-projects.org/oslc-op/config/v1.0/os/config-resources.html |
| SysML 2.0 Language | OMG, 2025년 최종 채택 발표; 검색 시 제공된 PDF 텍스트 formal/2026-03-02, 2026-03 | https://www.omg.org/news/releases/pr2025/07-21-25.htm ; https://www.omg.org/spec/SysML/2.0/Language/PDF |
| KerML 1.0 | OMG, 요소의 추상 구문 및 프로젝트 교환 | https://www.omg.org/spec/KerML/1.0/PDF |
| Systems Modeling API and Services 1.0 | OMG, 채택 2025-09, formal/2026-03-04, 2026-03 | https://www.omg.org/spec/SystemsModelingAPI/1.0/ ; https://www.omg.org/spec/SystemsModelingAPI/1.0/PDF |

버전 주의: ReqIF 1.2 §1은 메타모델과 기계 자료가 1.0.1 이후 변경되지 않았다고 설명한다. ReqIF 1.3 관련 논의도 존재하지만 이 연구의 계약 버전은 사용자가 지정한 1.2이다. SysML v1에 관한 XMI 호환성 실적을 v2의 KPAR 실적으로 집계하지 않는다. KerML PDF 검색 텍스트에는 2026-03 개정 표지가, 일부 렌더링 캐시에는 2025-09 표지가 나타났으므로 실제 구현 시 PDF/XMI/라이브러리 버전과 해시를 고정해야 한다. 출처: https://www.omg.org/spec/ReqIF/1.2/PDF ; https://www.prostep.org/en/projects/reqif-project-groups ; https://www.omg.org/spec/SysML/2.0/Language/PDF ; https://www.omg.org/spec/KerML/1.0/PDF ; https://www.omgwiki.org/model-interchange/doku.php

### 1.2 용어와 평가 기준

- 규범(N): 표준이 명시한 클래스, 타입, 다중성, MUST/SHALL 조건. SHOULD는 권고, MAY는 선택 사항으로 구별한다.
- 구현 관행(P): 산업 포럼 합의, 도구별 매핑, 문서화된 작업 절차. 반드시 모든 구현에 적용된다고 주장하지 않는다.
- 실증(E): 특정 버전, 설정, 입력, 평가자와 조건이 있는 실험/데모. 도구 문서에 기재된 제한은 E와 구분하여 V(공급자 명시)로 표기한다.
- 불확실/논쟁(U): 공통 의미 또는 손실 없는 교환을 주장하기에 증거가 부족하거나 반례가 있는 경우.
- 제안(D): 본 프로젝트의 설계 선택, 검증 계약, 예제 및 수식. 표준이 요구한 규칙이 아니다.
- not found: 이번 검색과 열람 범위에서 요청된 증거를 찾거나 확인하지 못함. 존재하지 않는다는 단정이 아니다.

상호운용성의 층을 나눈다(D): L0 파싱 가능, L1 스키마 및 형식 규칙 적합, L2 ID·값·관계·배치의 의미 보존, L3 특정 버전에서 재현 가능한 변경 왕복, L4 외부 도구의 업무 규칙 및 승인 의미 보존. L0/L1 성공은 L2~L4에 대한 증거가 아니다. 이 분류는 본 보고서가 제안한 평가 방법이며 출발 근거는 ReqIF 적합성 조항과 실제 벤치마크, OSLC 범위, SysML 적합성 구분이다. https://www.omg.org/spec/ReqIF/1.2/PDF ; https://www.prostep.org/fileadmin/prod-pay-download-8c1d/ReqIF_Benchmark_2024_Short_Report.pdf ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html ; https://www.omg.org/spec/SysML/2.0/Language/PDF

가정(D): 사용자의 개발관리 그래프는 RDF 스타일 URI, TBox/RBox/ABox 및 목적별 named graph를 지원한다고 가정한다. 기존 클래스명과 저장소의 실제 구현은 감사하지 않았으므로 이하의 vcca: 이름은 새로 제안하는 계약의 예시다. 기존 용어집이나 데이터와 충돌 시 매핑 ADR을 통해 조정한다. 외부 상용 시스템에 실제 계정/설치본이 있다는 가정은 하지 않는다.

## 2. ReqIF 1.2: 요구사항 교환 문서의 모델

### 2.1 규범적 구조와 타입

OMG ReqIF 1.2 §1, §8~11(특히 §10.8)은 교환 문서의 메타모델과 XML 직렬화를 정의한다. 비동기 패키지 교환이며 운송 방식은 범위 밖이다. 교환 문서는 ReqIFHeader, ReqIFContent 및 도구 확장을 담는 구조로, 실제 요구사항 텍스트는 SpecObject의 고정 필드가 아니라 정의를 참조하는 AttributeValue에 담긴다. 출처: https://www.omg.org/spec/ReqIF/1.2/PDF

다음 표의 표기 [1]은 정확히 하나, [0..1]은 없거나 하나, [*] 또는 [0..*]는 0개 이상이다. 상위 클래스에서 상속되는 항목도 포함한다(핵심 서브셋이며 전체 메타모델 목록은 아님).

| 메타클래스 | 핵심 규범 모델 | 내부에서 배울 점 |
|---|---|---|
| Identifiable (§10.8.32) | identifier: string, lastChange: xsd:dateTime, longName·desc: string [0..1], alternativeID [0..1] | ID/표시 이름/설명/수정 시간을 구별 |
| SpecElementWithAttributes (§10.8.36) | values: AttributeValue [0..*], 합성 | 링크·문서에도 속성 부여 |
| SpecType 및 하위형 | SpecObjectType, SpecificationType, SpecRelationType, RelationGroupType; 속성 정의를 소유 | 스키마와 인스턴스 분리 |
| DatatypeDefinition | Boolean, Date, Enumeration, Integer, Real, String, XHTML 하위형 | 값 타입·단위·열거 항목을 명시 |
| AttributeDefinition / AttributeValue | 대응하는 타입 정의·실제 값, 정의 측 기본값 등; Enumeration에 EnumValue 및 다중 선택 여부 | 키 이름만이 아닌 정의 ID로 값 해석 |
| SpecObject (§10.8.40) | type: SpecObjectType [1]; 식별 가능한 최소 참조 객체 | 문서와 독립된 요구 객체 |
| Specification (§10.8.38) | type: SpecificationType [1]; children: SpecHierarchy [*], 순서 있음 | 문서 루트와 본문 객체를 구별 |
| SpecHierarchy (§10.8.37) | object: SpecObject [1]; parent/root [0..1]; children [*] ordered; isTableInternal [0..1], editableAtts [*] 및 상속 isEditable | 한 요구의 위치, 순서, 편집권과 객체 ID를 분리 |
| SpecRelation (§10.8.42) | source: SpecObject [1], target: SpecObject [1], type: SpecRelationType [1]; 자체 속성 및 ID | 방향 있는 1급 관계 |
| RelationGroup (§10.8.33) | sourceSpecification [1], targetSpecification [1], specRelations [*], type: RelationGroupType [1] | 특정 교환에서 관계 집합을 식별 |
| ReqIFContent | datatypes, specTypes, specObjects, specifications, specRelations, specRelationGroups 등 | 타입 및 참조 폐쇄를 검사 |

위 표의 근거: https://www.omg.org/spec/ReqIF/1.2/PDF (§10.8, §11); 규범 자료 위치 https://www.omg.org/spec/ReqIF/1.2/About-ReqIF

중요한 구분: SpecObjectType은 특정 데이터 필드 집합을 공유시키는 교환 스키마이지 요구가 기능 요구인지 안전 요구인지 자동 판정하는 분류학이 아니다. SpecHierarchy의 자식은 문서상의 자식이다. 이것이 곧 논리적 요구사항 분해라는 해석은 추가 약속 없이는 성립하지 않는다. SpecRelationType 이름을 'satisfies'라고 붙이는 것만으로 SysML의 만족 주장과 같은 형식 의미가 생기는 것도 아니다. 이는 메타모델의 구조에 따른 해석(D). 근거: https://www.omg.org/spec/ReqIF/1.2/PDF (§10.8.37~43); https://www.omg.org/spec/SysML/2.0/Language/PDF (§8.3.21)

### 2.2 식별과 변경, 권한

(N) §10.8.32: identifier는 수명 중 불변이고 전역 유일해야 하며 xsd:ID로 표현 가능해야 한다. lastChange는 해당 요소의 최종 변경(생성 포함) 시각이다. alternativeID는 보조 식별을 위한 선택 구조다. IDREF로 참조하는 표준 기본 식별자와 도구의 화면 ID는 다르다. 새 UUID를 XML ID로 사용할 경우 숫자로 시작하는 등의 xsd:ID 부적합을 피하기 위한 접두사는 우리 매핑 정책이다. 근거: https://www.omg.org/spec/ReqIF/1.2/PDF (§2, §10.8.32, §11)

(N) §10.8.37: SpecHierarchy의 isTableInternal 생략은 false; isEditable 생략 시 부모의 값을 상속하고 부모가 없다면 false; editableAtts가 빈 경우 부모의 집합을 상속하며 부모가 없다면 읽기 전용으로 본다. 편집 불가 배치는 객체 교체 및 직계 자식 추가/삭제에 제약이 있다. 이 규칙은 프로젝트의 리뷰 권한과 동일하지 않다. https://www.omg.org/spec/ReqIF/1.2/PDF

(N) ReqIF §8의 교환 상태와 §2의 적합성은 교환 프로토콜을 포함한다. 다만 lastChange만으로 불변 커밋, 부모 리비전, 원자적 다중 객체 변경, 분기 및 베이스라인 선택을 표현하는 보편적인 ReqIF 리포지터리 규약: not found. 따라서 내부의 리비전 식별자를 lastChange로 대체하지 않는다. 출처: https://www.omg.org/spec/ReqIF/1.2/PDF

### 2.3 본문 및 확장의 실무 매핑

(P) prostep ivip ReqIF Implementor Forum, ReqIF Implementation Guideline referring to OMG ReqIF 1.2, v1.10, 2024-01-26(표지 기준)은 OMG 규격 바깥의 구현 관행을 다룬다. ReqIF.Text는 XHTML 속성명 관행이며, ReqIF.ChapterName 등 문서 제목/본문의 구분, ReqIF.ForeignDeleted, ForeignID 등의 교환 관례를 제공한다. 표준 메타클래스의 고정 본문 필드와 혼동하지 않는다. 출처: https://www.prostep.org/fileadmin/prod-download/ProSTEP_iViP_ImplementationGuide_ReqIF_V1-10_aw.pdf

(D) 우리의 export profile reqif-v1:
- 요구사항마다 SpecObject 하나, 식별자와 타입 및 속성 정의 ID를 영속 매핑.
- ReqIF.Text의 XHTML로 안전하게 렌더한 원문, ReqIF.ChapterName 또는 Name 관행 및 합의한 제목 속성, 프로젝트의 ReqKind/ReqStatus 열거형, Rationale 텍스트 및 NativeURI/RevisionURI 문자열 속성을 교환한다. ReqKind 등은 우리 확장이다.
- 문서에 등장할 때마다 별도 SpecHierarchy; 배치 ID·순서 유지. 논리 분해는 별도의 SpecRelationType을 사용한다.
- 내부 URI와 타입 키는 별도 매핑 테이블에서 해석한다. 도구 확장이나 알 수 없는 XML 조각은 원본을 보관하고 지원 여부를 기록한다.
- 코드/시험 등은 필요할 때만 Proxy SpecObject라는 프로젝트 정의 타입으로 포함하고 명시적인 URI/리비전 링크를 넣는다. ReqIF에는 네이티브 Git commit/test run 클래스가 없다.
- 가져오기에서 AttributeDefinition ID 및 datatype, 값과 기본값의 구별, EnumValue ID, 관계의 ID/방향 및 배치 순서를 검증한다. 이름 일치만으로 동일 속성이나 요구로 합치지 않는다.

근거: https://www.omg.org/spec/ReqIF/1.2/PDF ; https://www.prostep.org/fileadmin/prod-download/ProSTEP_iViP_ImplementationGuide_ReqIF_V1-10_aw.pdf

### 2.4 ReqIF가 보장하는 것과 아닌 것

(N) §2는 §9~11 및 §8 교환 절차의 지원을 요구한다. 특정 서식 데이터를 해석하지 못하는 경우 축약 표현으로 대체할 수 있으나, 축약 표시, 원본 참조 보존, 추가 변경 금지라는 조건을 둔다. 단순히 XHTML을 일반 텍스트로 바꾸고 원본을 버리는 동작을 일반적 적합성 보장으로 해석할 수 없다. https://www.omg.org/spec/ReqIF/1.2/PDF

(U) XSD 유효성은 실제 RM 도구의 데이터 복원율에 대한 인증서가 아니다. XML 스키마 확인에 통과하더라도 계층·관계·도구 내부 업무 상태의 왕복 검증이 별도로 필요하다. 근거: https://www.prostep.org/fileadmin/prod-pay-download-8c1d/ReqIF_Benchmark_2024_Short_Report.pdf

## 3. OSLC RM 2.1: 요구사항 리소스와 연계

### 3.1 리소스, 속성, 형태

(N) OSLC RM은 Core 3.0 위에 RDF 기반 RM 리소스와 HTTP 인터페이스를 정의한다. 포괄적인 내부 요구관리 API를 목표로 하지 않는다. RM 어휘의 네임스페이스는 http://open-services.net/ns/rm# 이며 Part 2의 두 RDFS 클래스는 Requirement와 RequirementCollection이다. 후자는 요구사항을 모으기 위한 리소스다. 출처: https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-vocab.html

아래는 RequirementShape의 핵심 속성(N). dcterms: = http://purl.org/dc/terms/ ; oslc: = http://open-services.net/ns/core# ; rdf: = http://www.w3.org/1999/02/22-rdf-syntax-ns# ; rm: = 위 RM 네임스페이스. XMLLiteral은 RDF XML 리터럴 타입이다.

| 속성 | Occurs | 값 타입/의미 |
|---|---|---|
| dcterms:title | Exactly-one | XMLLiteral, XHTML span에 적절한 내용 권고 |
| dcterms:description | Zero-or-one | XMLLiteral, XHTML div에 적절한 내용 권고 |
| dcterms:identifier | Zero-or-one | string, 읽기 전용; 공급자 범위의 ID일 수 있음; 공급자가 생성 시 부여 |
| dcterms:created, dcterms:modified | 각각 Zero-or-one | dateTime, 읽기 전용 |
| dcterms:creator, dcterms:contributor | 각각 Zero-or-many | AnyResource |
| dcterms:subject | Zero-or-many | string, 태그/키워드이며 시스템의 요구 주체와 다름 |
| oslc:shortTitle | Zero-or-one | XMLLiteral, 표시용 약칭 |
| rdf:type | Zero-or-many (shape 항목) | Resource, 타입 URI; Requirement라고 주장한 리소스는 해당 shape의 제약 적용 |
| oslc:instanceShape | Zero-or-one | ResourceShape 참조 |
| oslc:serviceProvider | Zero-or-many (shape 항목) | ServiceProvider 참조; Part 1 §4.1의 필수 서비스 공급자 속성 규칙도 적용 |
| RM trace properties | Zero-or-many | Resource, Reference, oslc:AnyResource (아래 표) |

근거: https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-shapes.html ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html §4.1. 부분 GET/query 응답은 완전한 shape를 만족하지 않아도 허용되는 경우가 있으므로, 필수 필드 검사는 전체 리소스를 대상으로 한다.

RequirementCollectionShape의 uses는 컬렉션 구성에 사용된다. RequirementCollection 생성 factory는 선택 사항이며 Requirement 생성 factory는 필수다. 컬렉션 멤버십과 문서 내 순서 또는 논리적 분해를 같게 보지 않는다. 출처: https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-vocab.html ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-shapes.html

### 3.2 관계 어휘와 방향

(N) Part 2에 있는 RM 속성 15개 전체를 방향으로 정리한다. S는 RDF subject(주어 리소스), O는 object(대상 리소스), 화살표는 저장 방향 S→O다.

| rm: 속성 | 관계의 의미(한국어 해설) |
|---|---|
| affectedBy | O가 S에 영향을 줌 |
| constrainedBy / constrains | O가 S를 제약 / S가 O를 제약 |
| decomposedBy / decomposes | O가 S를 분해 / S가 O를 분해 |
| elaboratedBy / elaborates | O가 S를 상세화 / S가 O를 상세화 |
| implementedBy | O가 S의 구현에 해당 |
| satisfiedBy / satisfies | O가 S를 만족 / S가 O를 만족 |
| specifiedBy / specifies | O가 S를 명세 / S가 O를 명세 |
| trackedBy | O가 S를 추적 |
| uses | 컬렉션 S가 O를 사용 |
| validatedBy | O가 S를 검증/확인하는 리소스에 해당 |

정확한 어휘와 설명은 OASIS Part 2 §3.1.2 및 Part 3에서 확인: https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-vocab.html ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-shapes.html

(D) 내부적으로는 역관계 쌍 중 기준 방향 하나만 저장하고 질의 시 반대 방향을 계산한다. 표준 어휘에 반대 방향 이름이 있다는 사실과 원격 서버가 역방향 링크를 함께 저장/갱신한다는 보장은 별개다. implementedBy/validatedBy를 구현·검증 성공 이벤트와 동일시하지 않는다. 관계는 근거가 확인되지 않았다면 asserted 상태다. RM의 AnyResource 대상 제약은 느슨하므로 내부는 요구 리비전→설계/시험 사례 같은 허용 대상 클래스까지 검사한다.

### 3.3 HTTP 적합성 및 ID/구성

(N) Part 1 §2, §4, §5 CC 항목: Core 적합성(CC-1), 어휘 구현(CC-2), 서버는 알 수 없는 내용을 무시할 수 있고 클라이언트는 보존해야 함(CC-3), 표준 HTTP 작업(CC-4), 부분 속성 GET 지원 및 PUT은 선택(CC-6), 요구 생성 factory(CC-9), query(CC-10~11), 위임 UI(CC-12), RDF/XML 지원(CC-17) 등. JSON 표현은 선택 사항이며, HTTP GET/PUT/POST의 표현 규칙은 §2.4를 따른다. 질의는 oslc.where/select/properties/prefix를 고려한다. 출처: https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html

(N) RDF 리소스 식별은 URI에 기반한다. dcterms:identifier는 공급자 범위에 한정될 수 있고, oslc:shortTitle은 화면 표시에 쓰일 수 있다. 이 둘은 원격 리소스 URI나 내부 영속 ID로 대체할 수 없다. 링크의 별도 라벨을 위해 RDF reification을 지원할 수 있으나 모든 서버가 관계의 개별 ID/속성을 왕복 보존한다는 조건은 아니다. 출처: https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-shapes.html ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html §2.8의 링크 예시

(N) 구성 관리는 별도 OSLC Configuration Management 사양에 의존한다. concept resource URI는 그 자체로 특정 version을 지시하지 않는다. Configuration-Context 헤더나 oslc_config.context 질의 인자로 문맥을 전달한다. CM 서버는 양쪽 방식을 지원하며 동시에 존재할 때 query 값이 우선한다. baseline, stream, component, selection 등의 구성 모델을 갖는다. version resource URI와 concept URI를 구별한다. https://docs.oasis-open-projects.org/oslc-op/config/v1.0/os/config-resources.html ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/oslc-config-mgt.html

(D) 우리 매핑의 외부 리소스 키는 (provider, conceptURI, configurationURI, versionURI 또는 확보한 contentDigest)이다. CM 미지원이면 구성 지원 여부를 false로 표기하고 시점/응답 본문/해시를 보존하되 그것을 서버가 제공하는 immutable baseline이라고 부르지 않는다. 갱신 시 서버의 concurrency 제약과 ETag가 제공될 경우 조건부 요청을 적용한다. 충돌 시 재조회·명시적 병합을 수행한다. URI 이동/삭제/권한 상실/네트워크 단절은 모두 '링크 해결 실패'로 기록하며 논리적으로 요구가 부정되었다고 추론하지 않는다. 근거: https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/os/config-resources.html

### 3.4 업무 의미의 한계와 공급자 사례

(V) IBM DOORS 9.7의 OSLC RM V1/V2 구현표는 V2 Resource Shape와 모듈 수준 QUERY 지원, 내부/외부 링크 노출의 차이를 설명한다. 내부 링크가 도구 정의 URI를 사용할 수 있어 사전 매핑 없이는 표준 어휘로 해석할 수 없다. https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors/9.7.0?topic=services-doors-as-oslc-service-provider

(V) DOORS Next 7.2 문서는 프로젝트 링크 제약이 애플리케이션 간을 넘지 않으며 OSLC 기반 링크 유형에는 적용되지 않는다고 명시한다. 또 IBM의 rootservices는 도구 발견 경로이지만 OSLC 규격 자체는 아니다. API의 권한과 작업 제약을 별도로 검증해야 한다. https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.2.0?topic=projects-link-constraints ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=services-additional-oslc-integration-requirements

(U) 표준 RM 2.1 어휘만으로 의사결정의 대안·거절 근거·실행 코드의 리비전·실제 시험 결과·사람 승인 및 독립 검토 계약 전체를 표현하는 규범 모델: not found. 확장 클래스와 다른 도메인 연결은 가능하나 기존 RM 속성의 의미를 바꿀 수 없다. 서버가 알 수 없는 속성을 무시할 수 있다는 CC-3은 클라이언트 보존 의무와 비대칭이다. 따라서 우리가 보내고 되읽어 확장 필드의 보존 여부를 확인해야 한다. https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-vocab.html

## 4. SysML v2: 제약과 시스템 요구사항 모델링

### 4.1 요구사항의 의미 모델

(N) SysML 2.0 Language §8.3.21.8~10, §8.3.24 및 §8.4의 관련 의미 규칙에서 확인한 핵심은 다음과 같다. '/'는 파생 속성, 대괄호는 다중성이다. 파생 속성을 별도의 수동 입력값으로 취급하지 않는다. 출처: https://www.omg.org/spec/SysML/2.0/Language/PDF

| 클래스/기능 | 메타모델의 핵심 |
|---|---|
| RequirementDefinition | ConstraintDefinition의 하위형, 요구의 정의. reqId: String [0..1] (declaredShortName 재정의); /text: String [0..*] (documentation의 body에서 파생) |
| RequirementUsage | ConstraintUsage의 하위형, 정의의 사용. /requirementDefinition [0..1] 파생; reqId 및 /text와 subject·actor·stakeholder·assumption/requirement 관련 속성 |
| subjectParameter | 요구가 적용되는 주체. 정의와 사용에서 주체 입력을 지정하는 의미가 있음 |
| actorParameter, stakeholderParameter | PartUsage [0..*] 파생. 관여 행위자 및 이해관계자 |
| assumedConstraint, requiredConstraint | ConstraintUsage [0..*] 파생. RequirementConstraintMembership.kind가 각각 assumption 또는 requirement인 제약 |
| ConcernDefinition/Usage 및 framedConcern | 이해관계자 우려사항과 이를 다루는 요구의 관련 구조 |
| SatisfyRequirementUsage (§8.3.21.10) | AssertConstraintUsage와 RequirementUsage의 하위형; /satisfiedRequirement, /satisfyingFeature. subject binding과 필요 제약을 통해 만족 또는 부정된 만족을 주장 |
| VerificationCaseDefinition/Usage | 특정 주체를 검증하기 위한 사례 정의/사용 |
| RequirementVerificationMembership (§8.3.24.2) | 검증 사례의 objective에서 RequirementUsage를 참조, kind=requirement; /verifiedRequirement 등 |
| Rationale (§9.3.2.2.2) | 메타데이터 정의. text: String, explanation: Anything [0..1]; 설명을 제공하는 모델 Feature를 참조 가능 |

(N) RequirementDefinition은 일반적 정의이고 RequirementUsage는 문맥 내 사용이다. 문서의 요구사항 텍스트 한 줄을 언제나 RequirementDefinition으로 바꾸는 것은 잘못된 일괄 정책이다. 시스템 조건을 표현할 모델을 만들었다는 사실과 모델이 만족함을 실증했다는 사실도 다르다. SysML의 satisfy는 주체의 만족을 주장할 수 있는 모델 구조이므로 시험 결과나 채택 승인으로 자동 승격해서는 안 된다. https://www.omg.org/spec/SysML/2.0/Language/PDF (§8.3.21, §8.4.17, §8.3.24)

(D) 가정 A_i(s)와 요구 제약 R_j(s)를 논리적으로 설명하는 간단한 내부 게이트(전체 SysML 형식 의미의 대체가 아님):

$$
Applicable(s)=\bigwedge_{i=1}^{m} A_i(s),\qquad
Check(s)=\bigwedge_{j=1}^{n} R_j(s).
$$

s는 해당 요구가 적용되는 주체와 고정 입력의 모델 상태, A_i와 R_j는 참/거짓을 반환하는 형식 조건, m과 n은 각각 가정 및 요구 제약의 개수(단위 없음)다. 적용 조건 불충족이면 notApplicable, 관측이나 조건이 미정이면 unknown, 적용 가능하고 평가 가능한 모든 요구 제약이 참이면 pass, 하나라도 거짓이면 fail이라는 내부 판정 정책을 둔다. 비어 있는 요구 제약 집합(n=0)은 자연어-only 요구로 별도 표시하고 자동 pass 금지. 이 수식은 프로젝트 제안이며 SysML의 모든 시맨틱스(복합 제약·시간·정량화 등)를 복제한다고 주장하지 않는다. 기반: https://www.omg.org/spec/SysML/2.0/Language/PDF §8.4.17.

### 4.2 요소 ID, 문서 ID와 버전

(N) KerML 1.0 §8.3.2.1.2 Element에는 elementId: String(전역 유일, 수명 중 불변), aliasIds: String [0..*], declaredName/declaredShortName: String [0..1], 파생 name/shortName/qualifiedName이 존재한다. 관계도 모델의 요소로 표현된다. 이름과 짧은 이름을 영속 ID로 대신할 수 없다. https://www.omg.org/spec/KerML/1.0/PDF

(N) SysML reqId는 모델러가 부여하는 선택적 짧은 식별자이며 KerML elementId와 다른 항목이다. 텍스트 파일의 이름 바꾸기 및 이동이 elementId를 그대로 보존하는 보편 텍스트 라운드트립 규약은 확인하지 못했다. Syside는 원래 ReqIF 식별자를 별도 메타데이터로 유지하는 방식이 필요하다고 문서화했다. https://www.omg.org/spec/SysML/2.0/Language/PDF ; https://docs.sensmetry.com/automator/reqif/mapping/

(N) Systems Modeling API and Services 1.0은 Language와 별도의 표준으로 Project, Branch, Commit, DataIdentity, DataVersion 등 모델 저장 및 버전 접근을 표현한다. Branch.head는 이동할 수 있는 Commit 참조이고, Commit.previousCommit은 이력을 추적한다. 변경 항목의 DataVersion.identity는 DataIdentity를 가리키고 payload가 없는 삭제는 해당 커밋의 삭제를 표현한다. 이전 커밋에서의 삭제 이전 요소 접근은 별개다. 표준 페이지에는 OpenAPI JSON, 모델 JSON schema, KerML/SysML OSLC vocabulary/shape TTL이 규범 자료로 열거된다. https://www.omg.org/spec/SystemsModelingAPI/1.0/PDF ; https://www.omg.org/spec/SystemsModelingAPI/1.0/

(D) 내부 바인딩은 (repository URI, project ID, elementId/DataIdentity의 실제 매핑, commit ID, 필요한 라이브러리 버전)으로 표현한다. elementId와 DataIdentity의 표기 변환을 구현자가 검증한다. branch 이름 또는 .sysml 경로만 보관하지 않는다. SysML API의 OSLC 모델 바인딩이 존재하더라도 SysML의 RequirementUsage가 OSLC RM Requirement와 자동 동치라는 의미가 아니다.

### 4.3 적합성과 교환 형식

(N) SysML Language §2는 추상 구문, 구체 구문(텍스트/그래픽), 의미, 모델 교환, 도메인 라이브러리 지원을 구별한다. 적합한 모델링 도구는 최소 추상 구문 및 모델 교환 적합성을 보여야 한다. 모델 교환은 KerML §10의 프로젝트 교환 파일 및 .kpar 확장, SysML 모델 파일의 .sysml 텍스트 확장 등 조건을 갖는다. 의미 적합성은 별도이며 도구의 내부 표현은 반드시 표준 메타모델과 같은 저장 구조일 필요가 없다. 표준 문구의 import and/or export를 양방향 데이터 무손실 인증이라고 해석하지 않는다. https://www.omg.org/spec/SysML/2.0/Language/PDF §2 ; https://www.omg.org/spec/KerML/1.0/PDF §10

(V) SysON v2025.12.0의 공식 문서에서는 도구 자체 JSON 교환과 SysML v2 표준 JSON 교환을 구별하고 후자를 import/export에서 지원하지 않는다고 명시한다. v2024.11.0 텍스트 교환 안내는 의존 라이브러리를 재귀적으로 먼저 가져와야 하며 일부 개념은 개발 중이라고 설명했다. 이는 해당 버전의 문서화된 한계이지 현재 모든 SysML 구현의 제한은 아니다. https://doc.mbse-syson.org/syson/v2025.12.0/user-manual/integration/interoperability.html ; https://doc.mbse-syson.org/syson/v2024.11.0/user-manual/integration/interoperability.html

## 5. 실증 연구 및 왕복 손실 증거

### 5.1 ReqIF 산업 벤치마크: 정량 근거

(E) prostep ivip/VDA, ReqIF Benchmark No. 6 2024, Short Report v1.0, 2025-04-09, 산업협회 공개 보고서. 7개 소프트웨어 공급자가 제공한 12개 RM 시스템/커넥터, 132개 시스템 조합을 대상으로 고객이 요구를 보내고 고객 측 변경을 다시 보내는 Ping-Ping 시나리오를 평가했다. 12×11=132는 방향을 고려한 서로 다른 시스템 조합 수에 대응한다. 사전 테스트 및 공급자 설정 최적화가 있었다. 교환 절차와 기준은 해당 보고서에 의존한다. 출처: https://www.prostep.org/fileadmin/prod-pay-download-8c1d/ReqIF_Benchmark_2024_Short_Report.pdf

| 시험 항목(보고서 그림) | 성공 | 부분 성공 | 실패 | 미시험 | 전체 대비 완전 성공 |
|---|---:|---:|---:|---:|---:|
| 2차 export XSD 유효성, 그림 49 | 11 | 0 | 1 | 0 | 11/12=91.7% |
| 변경된 요구사항 텍스트, 그림 50 | 127 | 0 | 0 | 5 | 127/132=96.2% |
| 변경된 속성 값, 그림 51 | 112 | 14 | 1 | 5 | 112/132=84.8% |
| 값 비우기, 그림 52 | 124 | 2 | 1 | 5 | 124/132=93.9% |
| 열거형 값 삭제, 그림 54 | 102 | 0 | 3 | 27 | 102/132=77.3% |
| A-A 링크 추가, 그림 60 | 111 | 0 | 16 | 5 | 111/132=84.1% |
| A-B 링크 삭제, 그림 62 | 62 | 0 | 44 | 26 | 62/132=47.0% |
| B-C 링크 갱신, 그림 64 | 94 | 0 | 33 | 5 | 94/132=71.2% |
| C-B 링크 갱신, 그림 65 | 107 | 0 | 20 | 5 | 107/132=81.1% |

원자료: https://www.prostep.org/fileadmin/prod-pay-download-8c1d/ReqIF_Benchmark_2024_Short_Report.pdf (각 그림과 pp.45~55의 설명; 전체 대비 비율은 본 보고서 계산). XSD 행의 단위는 12개 export 도구, 나머지 행은 132개 교환 조합의 해당 평가 항목이다. 요구사항 객체 개수나 전 산업의 실패 확률이 아니다. 일부 항목의 미시험은 이전 전송에서 이미 실패했거나 도구에서 기능을 지원하지 않아 발생했다. 미시험을 성공으로 간주하지 않는다.

정량 산식(D, 위 표의 계산):

$$
N=S+P+F+U,\quad
p_{\mathrm{all}}=\frac{S}{N},\quad
p_{\mathrm{tested}}=\frac{S}{S+P+F},\quad
c=\frac{S+P+F}{N}.
$$

S 완전 성공 건수, P 부분 성공, F 실패, U 미시험, N 예정 시험수, c는 실제 시험 커버리지. 모두 무차원이며 백분율로 보고할 때 100을 곱한다. 시험 분모가 0이면 NA이다. 예: A-B 링크 삭제의 실제 시험 완전 성공률은 62/(62+44)=58.5%, 커버리지는 106/132=80.3%다. 전체 계획 대비 47.0%와 다르다. 문서의 각 결과는 상호 독립 표본이 아니므로 이 숫자로 일반화된 신뢰구간을 산출하지 않는다.

(E) 포럼의 2025 활동 기록은 제7차 벤치마크에서 12개 시스템 조합, 588개 평가 기준을 다루었다고 보고한다. 전체 조합별 상세 원자료 및 이번 검색에서 확인한 위 항목과 일대일 비교 가능한 공개 수치: not found. 공개 요약 및 회원 상세 보고서의 접근 범위가 다르다. 기준 파일 다운로드 안내는 공개되어 있으므로 검증용 추가 데이터셋 후보로 활용 가능하다. https://www.prostep.org/en/projects/reqif-project-groups ; https://www.prostep.org/fileadmin/prod-pay-download-8c1d/prostep_ivip_ReqIF_BM_Files_2024.zip

해석(D): 우리 팀에서 요구 텍스트 변환은 쉬운 축일 수 있지만 링크 삭제·열거형 진화·빈 값·서식·이중 배치는 별도의 적합성 시험으로 올려야 한다. 이 벤치마크는 통제된 산업 시험이지 모든 도구 버전의 인증 또는 무작위 현장 모집단 조사가 아니다.

### 5.2 ReqIF 도구의 문서화된 실패 유형

| 사례 | 분류 | 실제로 명시된 문제 | 적용 |
|---|---|---|---|
| IBM DOORS Next 7.2 | V | workflow 관련 속성/타입이 export에 포함돼도 import 시 무시될 수 있음 | status 값과 승인 workflow를 분리 |
| IBM Support, ForeignID | V | 외부 ID가 내부 포맷과 맞지 않으면 원본 ForeignID를 유지하지 않을 수 있고 export 시 자체 ID 부여 | 표준 identifier와 별도의 원본 ID 바인딩 |
| Jama Interchange round-trip | V | 기본 대화 기반 매칭은 대화 변경 시 중복 생성; 별도 Round Trip ID 매칭 옵션; baseline/filter export의 왕복 미지원 | 교환 세션 및 범위 고정 |
| Jama Data Exchange | V | import-only는 ReqIF 식별자를 보존하지 않으며 exchange 모드는 보존 | 모드가 테스트 매개변수 |
| 2024 벤치마크 | E | 단순 테이블 구조 소실, 열거형 갱신 및 링크 삭제 실패, XSD 부적합 export | 실패를 기록하고 조용한 복구 금지 |

행별 출처:
- https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.2.0?topic=files-importing-exporting-reqif
- https://www.ibm.com/support/pages/node/7238977
- https://help.jamainterchange.com/en/configuring-reqif-exchanges/configure-round-trip-settings-for-reqif-import-and-export.html
- https://support.jamasoftware.com/hc/en-us/articles/24585785107597-Data-Exchange-for-Jama-Connect-User-Guide
- https://www.prostep.org/fileadmin/prod-pay-download-8c1d/ReqIF_Benchmark_2024_Short_Report.pdf

### 5.3 OSLC: 데모, 적합성 및 부정적 연구

- Eclipse Lyo OSLC Test Suite: JUnit 기반 공개 테스트 도구로 Core 및 CM/QM/RM 제공자를 대상으로 한다고 문서화되어 있다. 테스트 도구의 존재와 특정 제품의 RM 2.1 완전 합격은 다르다. 실제 최신 RM 2.1 제품별 전체 시험 성적표, 다양한 서버 간 양방향 무손실 왕복률: not found. 출처: https://github.com/eclipse-lyo/lyo.testsuite
- Jad El-khoury, Andrii Berezovskyi, Mattias Nyberg (2019), 'An industrial evaluation of data access techniques for the interoperability of engineering software tools', Journal of Industrial Information Integration 15, 58–68, DOI 10.1016/j.jii.2019.04.004. Scania 사례에서 데이터 접근 계층만으로 추출·수정하려는 온톨로지 기반 기법이 도구의 업무 로직을 충분히 반영하지 못했다는 부정적 결과를 보고했다. 대안으로 별도의 추출 아키텍처를 제시했다. 접근 가능한 연구 초록/서지에서 확인한 결과이며 상세 실험별 정량 성적: not found(원문 제공처 403). 출처: https://doi.org/10.1016/j.jii.2019.04.004 ; https://www.sciencedirect.com/science/article/abs/pii/S2452414X18300359 ; https://kth.diva-portal.org/smash/person.jsf?pid=authority-person%3A72093
- 'Analysis of the Ability of the OSLC Standard to Improve Data Traceability in System Development' (2024), DOI 10.1002/iis2.13242, INCOSE 계열 출판 자료. MAHLE 도구체인에서 연계·추적에 유효하지만 도메인 분석 기능은 별도 변환이 필요하다는 초록의 결론을 확인했다. 저자 및 세부 평가표는 이번 열람에서 검증하지 못함: not found. 공개 원문 열기 실패로 초록 이상의 근거로 사용하지 않는다. https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/iis2.13242

해석(D): OSLC를 설계 관리 시스템의 native DB 동기화 명령 전체에 적용하는 대신 그래프 링크의 경계 API에 둔다. 외부 도구에 수정할 때에는 단순 RDF 변경보다 해당 도구의 생성, 승인, 버전 선택 업무 규칙을 준수하는 어댑터가 필요하다.

### 5.4 SysML v2: API 데모 및 부정적/제한 사례

(E) Marvin Manoury, Jesko Lamm, Tim Weilkiens, Till Tschiltschke, Theresa Riedelsheimer, 'Consistent information flow between stakeholders in an development environment using a central model in SysML v2', 원문에 2024-06 작성 표기, Fraunhofer 공개 저장소, DOI 10.24406/publica-4229. 학술 행사·최종 게재일은 이번 원문에서 확정하지 못함(not found). 중앙 모델 API에서 드론 사례의 요구·기능/물리 아키텍처·MCAD·LCA를 여러 작업 환경에 연계하기 위해 별도 도구와 확장을 개발했다. 동일 ID를 사용해 LCA 요소를 연결하는 예가 있다. 저자들은 반복 변경의 실제 구현과 시험을 후속 연구로 남기고 역할·권한은 범위에서 제외했다고 결론 부분에 명시한다. 즉 API 기반 연결 가능성의 데모이지만 승인까지 포함한 반복 무손실 검증은 아니다. 원문: https://publica-rest.fraunhofer.de/server/api/core/bitstreams/7d3dc761-3b75-497f-8c7e-0a506ce7b5b1/content ; https://doi.org/10.24406/publica-4229

(E, 초록) Joanna A. Zhang, Burak Bagdatli, Dimitri N. Mavris (2023), 'Leveraging SysML V2 for Integration of MBSE and Multidisciplinary System Development', AIAA SciTech Forum, AIAA 2023-1895. 수소 항공기 설계를 대상으로 모델과 다학제 분석을 연결하는 API 및 텍스트 언어 활용 프레임워크를 제안했다. 최종 2.0 정식 사양 채택 이전 연구로, 최종 표준 conformance 및 왕복률의 증거가 아니다. 논문 전체의 정량 결과는 접근 제한으로 not found. https://doi.org/10.2514/6.2023-1895

(V/구현) OMG 공개 도구 목록에는 SysML v2 Pilot Implementation 및 SysON 등이 존재한다. Pilot release notes는 구현의 수정이 이어지고 있음을 보여주지만 상호 인증서가 아니다. https://www.omg.org/sysml/sysmlv2/sysml-tool/ ; https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation/releases

(U) 최종 SysML v2 규범판을 대상으로 서로 다른 독립 제품들에서 RequirementDefinition/Usage, Rationale, satisfy/verify, 식별자, version까지 대상으로 한 공개 KPAR/API 다회 왕복 원자료 및 표준화된 합격률: not found. OMG MIWG의 기존 48개 테스트 사례는 UML/SysML 등의 XMI 교환 활동이며 v2 요구사항의 KPAR 합격률에 넣지 않는다. https://www.omgwiki.org/model-interchange/doku.php ; https://www.omg.org/spec/SysML/2.0/Language/PDF §2

### 5.5 직접적인 ReqIF↔SysML v2 변환 사례: Syside

(V) Sensmetry Syside ReqIF 모듈은 Labs 기능으로 ReqIF import/export, check, link, lock 등을 제시한다. 업체 문서가 제시하는 매핑은 별도 SysideReqIF.sysml 라이브러리와 메타데이터를 사용한다. 원 ReqIF IDENTIFIER와 LAST-CHANGE를 @reqif 계열 태그로 붙이고, 새 요소는 lock으로 영속 교환 ID를 부여하는 방식이다. 이는 일반적인 SysML v2 표준 본문만으로 달성되는 보장이 아니다. https://docs.sensmetry.com/1.1.0/python-lib/reqif/ ; https://docs.sensmetry.com/automator/reqif/mapping/ ; https://docs.sensmetry.com/automator/reqif/workflow/

| Syside 문서에 명시된 제한(해당 문서 기준) | 구분 | 우리 fixture의 대응 |
|---|---|---|
| ALTERNATIVE-ID, hierarchy의 IS-TABLE-INTERNAL 및 EDITABLE-ATTS 누락 | import 손실 | 원본 보관 및 복원/거부 |
| XHTML IS-SIMPLIFIED와 원본 측 표현 누락 | import 손실 | 원본 XML/첨부 보존 |
| SpecRelation/RelationGroup의 속성 누락 | import 손실 | TraceAssertion sidecar 보존 |
| default 문법과 binding 문법 차이 | export 의미 손실 | defaults 별도 비교 |
| 상대 첨부 링크를 파일 이동 후 해결하지 못할 수 있음 | 참조 손실 | 콘텐츠 해시 및 안정된 attachment ID |
| 신규 ReqIF authoring 메타데이터를 생성하지 않거나 기존 값이 변경 후 낡을 수 있음 | 출처 손실/오해 | 변경 이벤트 별도 저장 |
| 연속 공백, 목록 경계, HTML 색, 정밀 실수 표현의 차이 | 표현/정밀도 손실 | 정규화 허용 목록과 수치 정밀도 검사 |
| SpecRelation이 RelationGroup에 정확히 하나 소속, 객체가 여러 Specification에 속하지 않도록 요구 등 | 변환기 사전조건 | 범용 ReqIF 제약으로 오해 금지; 별도 fixture 거부 케이스 |
| 증분 import에서 원본에 없어진 ID를 orphan으로 남김 | 변경/삭제 의미 | 명시 tombstone 없이 삭제 금지 |

근거: https://docs.sensmetry.com/python-lib/reqif/limitations/ (0.11.0 기준이라고 명시된 목록); https://docs.sensmetry.com/python-lib/reqif/preconditions/ ; https://docs.sensmetry.com/automator/reqif/workflow/ . 해당 버전 문서의 제한이며 본 조사에서 직접 실행한 테스트는 아니다. 독립 검증된 손실률, 대상별 전체 합격률: not found. 일부 웹 본문은 검색 색인으로 확인되었으나 직접 열기가 실패했으므로 실제 도입 전 고정 버전의 문서와 실행 시험으로 재확인한다.

## 6. 표준 교차표: 무엇이 동등하고 무엇이 투영인가

기호(D): E=의미가 실질적으로 대응하는 필드(합의한 profile에서), C=제약/매핑 계약을 추가해야 대응, X=확장/sidecar 필요, L=해당 모델로만 내보내면 손실 가능. E도 실제 도구 왕복을 검증하기 전 보장 판정은 아니다.

| 네이티브 항목 | ReqIF 1.2 | OSLC RM 2.1 | SysML v2 | 판단 |
|---|---|---|---|---|
| 논리 요구 ID | Identifiable.identifier | 리소스 concept URI | elementId(모델 요소) | C: 서로 다른 ID 공간 |
| 요구 표시 번호 | ForeignID 관행/사용자 속성 | shortTitle/identifier 역할 구분 | reqId | C: 표시 번호만으로 join 금지 |
| 리비전 | lastChange+별도 RevisionURI | version URI+구성 문맥, CM 지원 시 | API commit+element identity | C/X: lastChange는 리비전 아님 |
| 제목 | longName, ChapterName 관행 | dcterms:title | declaredName/문서화 | C |
| 본문 | ReqIF.Text XHTML 관행 | dcterms:description 또는 합의한 공급자 속성 | documentation body, /text 파생 | C/L: 형식 및 다중 doc |
| 기능/품질/제약 종류 | SpecObjectType 또는 enum | rdf:type 확장 URI/shape | requirement def/usage + 분류 메타데이터 | C: 정의/사용과 업무 분류가 별개 |
| 상태 | 별도 enumeration | 사용자 정의 property/shape | 사용자 정의 metadata | X: 공통 상태 집합 없음 |
| 문서 계층·순서·재등장 | SpecHierarchy | Collection uses+배치 확장 | ownership/membership + 별도 배치 모델 | C/L |
| 논리 요구 분해 | SpecRelationType 정의 | decomposedBy/decomposes | 중첩 요구/제약 구조 등 의미 모델 | C: 문서 배치와 구별 |
| 이유/결정 | 사용자 속성 또는 별도 객체 및 관계 | 확장 리소스·속성 | Rationale metadata + 모델 참조 | C/X: 승인 이력 별도 |
| 상세화 | 관계 타입 | elaboratedBy/elaborates, specifiedBy/specifies | Dependency/문서/관계 등 선택 | C: 역할에 따라 구분 |
| 구현 | typed link, code proxy | implementedBy | 모델 요소 및 사용자 연결 | C: 소스 코드 리비전과 연결 필요 |
| 만족 주장 | typed link | satisfiedBy/satisfies | SatisfyRequirementUsage | C/L: 제약 바인딩·부정 의미가 추가 |
| 검증 계획 | test proxy 및 typed link | validatedBy(사례 등) | VerificationCase 및 RequirementVerificationMembership | C: 검증과 validation 구별 보존 |
| 실제 시험 실행/측정값 | 사용자 객체·속성 | 외부 QM/사용자 리소스 | 사례 실행 결과 모델 또는 외부 evidence | X: RM의 링크만으로 결과 알 수 없음 |
| 관계 ID, 근거·시각·상태 | SpecRelation 자체 ID/속성 | triple + 선택 reification/확장 | Relationship 등 요소 ID 및 metadata | C/L: 1급 관계 보존 별도 |
| 구성/베이스라인 | 교환 스냅샷, 별도 이력 | 별도 CM stream/baseline | API project/branch/commit | C: 각 모델 범위가 다름 |
| 사람 최종 채택 및 제작자 분리 | 확장 | 확장 | 확장 | X: 내부 승인 원장 필수 |

교차표는 본 보고서의 제안이며 다음 규범 문서에 근거한다: https://www.omg.org/spec/ReqIF/1.2/PDF ; https://www.prostep.org/fileadmin/prod-download/ProSTEP_iViP_ImplementationGuide_ReqIF_V1-10_aw.pdf ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-vocab.html ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-shapes.html ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/os/config-resources.html ; https://www.omg.org/spec/SysML/2.0/Language/PDF ; https://www.omg.org/spec/KerML/1.0/PDF ; https://www.omg.org/spec/SystemsModelingAPI/1.0/PDF

특히 validatedBy의 대상이 시험 사례라는 사실만으로 이해관계자 요구 validation과 기술 verification의 의미를 통일할 수 없다. 네이티브에 validationCase와 verificationCase를 별도로 두고 외부 어댑터의 선언된 의미에 따라 연결한다. 외부 동치 판정 전 owl:sameAs로 전체 객체/관계를 합치지 않는다(D).

## 7. 네이티브 최소 그래프 스키마

### 7.1 내부 기준 모델

이 절은 규범 표준 복제가 아니라 설계안(D)이다. ReqIF의 타입/값 및 관계/배치 분리, OSLC의 URI 및 의미 있는 관계, SysML의 주체/가정/제약/검증 및 API 구성에서 구조를 가져온다. provenance 기록은 W3C PROV-O(편집 Timothy Lebo, Satya Sahoo, Deborah McGuinness, 2013, W3C Recommendation), shape 검사에는 W3C SHACL(2017, W3C Recommendation)을 참고한다. https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/

| 클래스 | 최소 필드(제안) | 설명 |
|---|---|---|
| RequestUtterance | URI, exactText, sourceRef, capturedAt | 발화 원문 불변 |
| Requirement | URI, humanKey, kindTerm | 동일 요구의 영속 개념 |
| RequirementRevision | URI, ofRequirement, revision, title, body, contentDigest, previousRevision(선택), authoredBy, authoredAt, fieldState | 특정 내용 |
| RequirementCriterion | URI, criterionKind, subject, condition, measurablePredicate/verificationProcedure, unit(필요 시), expected | 측정/확인 기준 |
| Decision | URI, options, chosenOption, rationale, inputRefs, decisionBy, time | 무엇을 왜 결정했는가 |
| DesignPieceRevision | URI, pieceKey, bodyDigest, artifactRef | 설계 문서의 작은 조각 |
| ChecklistItem | URI, checkRule, expectedEvidence | 기계적으로 메울 조건 |
| CodeChange | URI, repo, commitSHA, path, symbolRef(선택), blobDigest | 실제 변경 식별 |
| VerificationCase | URI, procedure, expected, version | 검증 계획 |
| TestRun | URI, caseRevision, testedCommit, configuration, result, logDigest, runner | 실행 결과 |
| Review/AdoptionVerdict | URI, targetRevision, verdict, reviewer, evidenceRefs, time | 승인/반려 및 근거 |
| TraceAssertion | URI, sourceRevision, predicateTerm, targetRevision, evidenceRefs, assertedBy, assertionState | 검증 가능한 관계 주장 |
| DocumentPlacement | URI, documentRevision, objectRevision, parentPlacement(선택), position | 표시 배치 |
| Baseline | URI, selectedRevisionRefs, sourceCommit, schemaVersion, manifestDigest | 구성 스냅샷 |
| ExternalBinding | URI, nativeRef, format, provider, externalID, context, mappingVersion, lastSeen | 외부 ID 추적 |
| ExchangeRun/LossRecord | URI, source/target, version, payloadDigest, affectedField, lossClass, disposition | 교환 및 손실 감사 |
| GlossaryTerm | URI, preferredLabel, alternativeLabel, definition, kind, version | 타입과 관계의 통제 어휘 |

TBox: 클래스, 속성, 타입 및 관계 제약. RBox: 정방향/역방향·관계 허용 도메인·레인지·필요한 추론의 규칙. ABox: 요구·설계·실행 등 실제 리소스. 목적별 그래프(예시): schema, glossary, raw, requirements/revisions, decisions, design, implementation, evidence, review, exchange. named graph의 이름을 승인 상태로 오인하지 않는다. 읽기 시 어느 그래프와 어느 baseline을 사용했는지 기록한다.

(D) 정규 관계(화살표는 저장 방향): RequestUtterance→RequirementRevision(normalizedInto), RequirementRevision→Decision(decidedBy), →DesignPieceRevision(specifiedBy), →RequirementRevision(decomposedBy), →VerificationCase(verifiedByCase), DesignPieceRevision→ChecklistItem(checkedBy), →CodeChange(realizedBy), VerificationCase→TestRun(hasExecution), TestRun→CodeChange(testedChange), RequirementRevision→Review/AdoptionVerdict(hasVerdict). TraceAssertion은 이를 근거와 함께 재구성할 수 있어야 한다. 동일한 방향의 직접 edge는 인덱스/파생 뷰로 생성하고 서로 충돌하는 중복 원장을 두지 않는다.

### 7.2 요구사항 입력 템플릿과 결손 상태

(D) 아래 템플릿은 weaker agent가 표준을 모두 이해하지 못하더라도 채워야 하는 칸을 기계적으로 열거할 수 있도록 설계한 내부 양식이다. 공란을 자연어로 꾸며 채우지 않는다.

~~~yaml
id: "urn:vcca:req:..."
revisionId: "urn:vcca:req:...:rev:..."
fromUtterance: "urn:vcca:utterance:..."
title: "..."
kindTerm: "urn:vcca:term:Functional"
statusTerm: "urn:vcca:term:Draft"
subject: {state: known, ref: "...", evidence: ["..."]}
condition: {state: known, value: "...", evidence: ["..."]}
requiredBehavior: {state: known, value: "...", evidence: ["..."]}
acceptanceCriteria:
  - {id: "...", method: test, expected: "...", unit: null}
rationale: {state: unknown, reason: "근거 없음"}
constraints: []
glossaryTerms: ["..."]
previousRevision: null
authoredBy: "urn:vcca:agent:maker"
~~~

state는 known, unknown, notApplicable 중 하나이며 'unknown'은 사실이 미확인, notApplicable은 적용되지 않는 이유를 반드시 기록한 상태다. 상태 열거형은 예시로 Draft→ReadyForDesign→Implemented→Verified→Adopted 또는 Rejected/Superseded를 둔다. 사용자가 변경을 판정하는 조직 정책은 내부 결정 계약으로 고정한다. import가 이 상태를 자동 변경하지 않는다.

### 7.3 기계 검증, 코드 드리프트, 독립 승인

(D) SHACL의 최소 shape 예시(내부 예시, 실제 엔진 실행 미검증). prefix v:는 프로젝트 제안 네임스페이스 urn:vcca:ontology: 이다.

~~~turtle
@prefix v: <urn:vcca:ontology:> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

v:RequirementRevisionShape a sh:NodeShape ;
  sh:targetClass v:RequirementRevision ;
  sh:property [ sh:path v:ofRequirement ; sh:minCount 1 ;
                sh:maxCount 1 ; sh:class v:Requirement ] ;
  sh:property [ sh:path v:title ; sh:minCount 1 ; sh:maxCount 1 ;
                sh:datatype xsd:string ; sh:minLength 1 ] ;
  sh:property [ sh:path v:body ; sh:minCount 1 ; sh:maxCount 1 ;
                sh:datatype xsd:string ; sh:minLength 1 ] ;
  sh:property [ sh:path v:authoredBy ; sh:minCount 1 ;
                sh:nodeKind sh:IRI ] .

v:ReadyRevisionShape a sh:NodeShape ;
  sh:targetClass v:ReadyRevision ;
  sh:property [ sh:path v:hasCriterion ; sh:minCount 1 ;
                sh:class v:RequirementCriterion ] .
~~~

기본 shape 통과는 충분조건이 아니다. ReadyRevision 분류 및 채택은 전이 게이트를 통해서만 할 수 있어야 한다. class/target과 closed-world 검사, named graph 범위는 해당 엔진 설정에서 확인한다. SHACL은 shape를 통한 RDF 데이터 검증을 제공한다. https://www.w3.org/TR/shacl/

제작자와 승인자 분리: Maker(r)는 검토 대상 변경 세트 r의 실제 작성/변경 책임 주체 집합. Approver(r)는 현재 판정의 최종 승인 책임 주체 집합. 대상 리비전/코드 커밋의 제작자 집합과 승인자 집합 교집합이 공집합이어야 한다.

$$
Independent(r)=\mathbf{1}[Maker(r)\cap Approver(r)=\varnothing
\land |Maker(r)|>0 \land |Approver(r)|>0].
$$

동일한 책임 주체를 agent 세션 이름만 바꾸어 별개로 위장하면 안 된다. 본 시스템은 한 인간이 최종 판정한다고 가정하므로 사람의 승인과 실행 에이전트의 자체 평가를 분리한다. 사람이 변경 제작자로 기록된 경우 독립 리뷰 역할을 확보하기 전 adopted를 차단한다. PROV-O의 Agent, Activity, Entity 구조는 누가 무엇을 생성했는지 표현할 출발점이다. 이 독립성 수식과 인가 규칙은 내부 정책이지 세 표준의 적합성 조항이 아니다. https://www.w3.org/TR/prov-o/

설계/코드 drift 판정: 현재 baseline에서 요구 리비전, 설계 조각 리비전, code commit, 시험 실행의 연결을 조회하고 기대된 경로가 없거나 변경 이전 리비전에만 근거가 걸려 있으면 stale/uncovered. 코드의 파일명 문자열이 같다는 이유로 경로를 복원하지 않는다. Git SHA나 artifact hash를 참조하더라도 그것이 의미의 동일성을 증명하지는 않는다. 의미 변경은 리뷰 게이트로 보내고 변경되지 않았음을 별도로 판정한 경우에만 기존 근거를 재사용한다. 이는 내부 설계 정책이며 근거 구조: https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-vocab.html ; https://www.omg.org/spec/SystemsModelingAPI/1.0/PDF

~~~sparql
PREFIX v: <urn:vcca:ontology:>
SELECT DISTINCT ?r WHERE {
  ?r a v:ReadyRevision .
  FILTER NOT EXISTS {
    ?r v:specifiedBy ?design ;
       v:verifiedByCase ?case .
    ?design v:realizedBy ?change .
    ?case v:hasExecution ?run .
    ?run v:testedChange ?change ;
         v:result v:Pass .
  }
}
~~~

이 질의는 예시이며 현재 baseline에 속한 리비전만으로 입력 그래프를 구성하고 테스트 실행이 변경의 정확한 commit/config를 대상으로 하는지 검증한 뒤 사용한다. 경로 부재는 unknown/미검증이지 요구 불만족의 물리적 증명이 아니다. 이 밖에 방향·대상 클래스·순환 금지·순서 중복·승인 독립성·참조 해소를 별도 검사한다.

### 7.4 사실 기록 완전성 지표

(D) 분량 대신 사실을 기준으로 한다. F_K(r,b)는 기준선 b에서 요구 r에 대해 출처로 이미 확인된, 해당 단계에 기록되어야 하는 사실 ID 집합. F_W(r,b)는 적절한 슬롯에 기록되고 출처/타입/값/버전 일치 검사까지 통과한 사실 ID 집합이다. 확인되지 않은 추정을 사실로 세지 않는다.

$$
C_{\mathrm{known}}(r,b)=
\frac{|F_K(r,b)\cap F_W(r,b)|}{|F_K(r,b)|}.
$$

F_K가 비어 있으면 NA. 누락 사실은 F_K \ F_W이다. 분모는 현재 기록을 작성한 에이전트가 임의로 축소할 수 없도록 독립 fact inventory에서 고정한다. 사실이 있는지 확인하는 과정의 누락도 별도의 requiredSlot 결손으로 관리한다. 알려진 사실 중 8개가 필요한데 정확히 6개가 쓰였다면 6/8=75%; 글자 수와 무관하다(가상 예).

추적 경로 완전성: B는 baseline 내에서 채택 판정을 요청한 요구 리비전의 집합, P(r)는 필요한 설계·코드·시험·리뷰 경로 조건의 충족 여부(0 또는 1). C_path=Σ_{r∈B}P(r)/|B|. 분모 0은 NA. 경로는 구조의 완전성이지 품질의 충분조건이 아니므로 검증 결과와 사람의 의미 검토를 추가한다. 기반: https://www.w3.org/TR/shacl/ ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-vocab.html

## 8. 명시적 왕복 계약과 fixture

### 8.1 보존 의미와 손실 규칙

(D) 매핑 profile p에 대해 E_p는 export 함수, I_p는 import 함수, G는 원본 내부 그래프의 특정 baseline, N_p는 해당 profile에 정의된 정규화 함수, P_p는 왕복에서 보호해야 할 필드·관계·구성의 투영 함수다.

$$
G'=I_p(E_p(G)),\qquad
P_p(N_p(G'))=P_p(N_p(G)).
$$

이 등식은 RDF 바이트 순서, XML 들여쓰기, JSON 속성 순서의 일치가 아니라 계약으로 명시한 보호 집합의 구조/값 일치를 요구한다. G'에 데이터가 없지만 원본의 손실 목록을 정상적으로 기록했다면 '손실 보고된 부분 성공'일 수는 있어도 위 등식을 만족한 full pass는 아니다. sidecar 포함 profile과 표준 파일만 사용하는 profile은 별도 시험으로 정의한다. 근거: ReqIF §2와 벤치마크, OSLC CC-3, SysML §2 및 Syside 사례. https://www.omg.org/spec/ReqIF/1.2/PDF ; https://www.prostep.org/fileadmin/prod-pay-download-8c1d/ReqIF_Benchmark_2024_Short_Report.pdf ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html ; https://www.omg.org/spec/SysML/2.0/Language/PDF ; https://docs.sensmetry.com/python-lib/reqif/limitations/

| LossCode | 정의 | 조치 |
|---|---|---|
| ID_LOSS | 식별자 유실·새 ID에 대한 확정 바인딩 없음 | FATAL: merge 거부 |
| ID_COLLISION | 둘 이상의 다른 논리 객체가 하나의 ID에 매핑 | FATAL |
| VERSION_LOSS | 원본 리비전 또는 선택 구성을 재구성 불가 | FATAL(판정 입력) |
| EDGE_LOSS | 관계 대상·방향·종류·존재 손실 | 필수 관계 FATAL |
| EDGE_META_LOSS | 근거, 시각, 주장 상태 등 개별 관계 속성 유실 | 원본 sidecar로 복원 검증; 불가 시 FATAL(감사 관계) |
| FIELD_LOSS | 본문·상태·단위·열거 등 의미 필드 누락 | 필수 항목 FATAL, 선택 항목 명시 경고 |
| ORDER_LOSS | 문서 배치·순서 또는 재등장 정보 소실 | 보호 대상 문서라면 FATAL |
| FORMAT_LOSS | 시각 형식만 손실 또는 축약 | 원본 보관; 의미 변화 여부 검사, 허용 목록에서만 warning |
| SEMANTIC_LOSS | 제약, 부정 만족, 정의/사용, 테스트 의미 등의 약화 | 자동 동치 금지; 원본 보존 및 FATAL/수동 검토 |
| UNKNOWN_EXTENSION | 미인식 속성, 메타데이터, 도구 확장 | opaque 보관, 실행/해석 금지; read-back 후 판정 |
| DANGLING_REF | 대상이 확인되지 않는 URI/ID | unresolved 표시; 필수 관계 FATAL |
| AUTHORITY_CONFLICT | 원격 import가 내부 승인/제작 이력을 변경하려 함 | FATAL |
| DELETE_AMBIGUOUS | 전달 파일에 없는 객체가 삭제인지 범위 제외인지 알 수 없음 | tombstone 없이는 삭제 금지 |
| PRECISION_LOSS | 값의 정밀도 및 단위 변환이 계약 범위 밖 | FATAL(정량 기준) |

각 LossRecord에는 교환 실행 ID, native/external ID, 필드 또는 edge ID, 원본/반환 값의 해시(필요시 안전한 원문), 표준/도구/버전/설정, 원인, 영향 범위, 복원 가능성, 처분, 승인자를 기록한다. 허용된 정규화는 XHTML의 명시된 무의미 서식 변화, UTC로 동등한 시각 표현, RDF 그래프 순서 등의 계약 항목으로 제한한다. 빈 값·없음·기본값을 자동 통일하지 않는다. 원본 문서에 포함된 악성 XHTML/외부 엔티티/지시문은 데이터로만 취급하고 실행하지 않는다.

### 8.2 최소 데이터 fixture F0 (합성 데이터)

다음은 이번 보고서에서 정의한 재현 시험 입력이다. 실제 생산 데이터 또는 관측치가 아니다. 어댑터 구현 시 이 예제를 기준으로 생성한 완전한 ReqIF XSD 문서, OSLC server resource, SysML 프로젝트를 각각 생성한다. 아래는 정확한 의미 fixture와 매핑 예상치를 제시한 것이며 실제 교차 도구 실행 결과는 not found/미실행.

~~~yaml
baseline: B0
schemaVersion: v1
utterance: U1
utteranceText: "채택은 검사 결과 확인하고 나서만 되게 해줘."
requirements:
  - {key: R1, id: "urn:vcca:req:R1", rev: "urn:vcca:req:R1:v1",
     title: "채택 게이트", kind: Functional, status: ReadyForDesign,
     body: "채택 요청 시 유효한 검증 증거와 독립된 리뷰를 확인해야 한다.",
     rationale: "검사 없이 채택되는 것을 방지", maker: A1}
  - {key: R2, id: "urn:vcca:req:R2", rev: "urn:vcca:req:R2:v1",
     title: "채택 게이트", kind: Constraint, status: ReadyForDesign,
     body: "변경 제작자와 승인자의 동일 책임 주체 여부를 검사한다.",
     rationale: "자체 승인 차단", maker: A1}
  - {key: R3, id: "urn:vcca:req:R3", rev: "urn:vcca:req:R3:v1",
     title: "첨부 증거", kind: Functional, status: Draft,
     body: "검증 결과의 원문과 해시를 저장한다.",
     rationale: null, rationaleState: unknown, maker: A2}
placements:
  - {id: H1, document: D1, parent: null, pos: 0, object: "R1:v1"}
  - {id: H2, document: D1, parent: H1, pos: 0, object: "R2:v1"}
  - {id: H3, document: D1, parent: H1, pos: 1, object: "R3:v1"}
  - {id: H4, document: D2, parent: null, pos: 0, object: "R2:v1"}
edges:
  - {id: L1, s: "R1:v1", p: decomposedBy, o: "R2:v1", evidence: U1}
  - {id: L2, s: "R1:v1", p: specifiedBy, o: "DP1:v1", evidence: DEC1}
  - {id: L3, s: "DP1:v1", p: realizedBy, o: C1, evidence: DIFF1}
  - {id: L4, s: "R1:v1", p: verifiedByCase, o: T1, evidence: PLAN1}
  - {id: L5, s: T1, p: hasExecution, o: RUN1, evidence: LOG1}
  - {id: L6, s: RUN1, p: testedChange, o: C1, evidence: LOG1}
  - {id: L7, s: "R2:v1", p: constrainedBy, o: "R3:v1", evidence: DEC1}
otherNodes:
  - {id: DEC1, type: Decision, selected: blockWithoutEvidence}
  - {id: "DP1:v1", type: DesignPieceRevision}
  - {id: C1, type: CodeChange, commit: synthetic-C1}
  - {id: T1, type: VerificationCase, method: test}
  - {id: RUN1, type: TestRun, result: Pass, testedCommit: synthetic-C1}
  - {id: V1, type: AdoptionVerdict, target: "R1:v1", reviewer: A3,
     maker: A1, verdict: Pending}
~~~

U1/DEC1/DIFF1/PLAN1/LOG1의 증거 본문 및 digest는 테스트 하네스가 작은 고정 데이터를 생성하여 채운다. synthetic-C1은 실제 Git SHA가 아닌 fixture용 placeholder이다. 실제 테스트에서는 유효한 고정 해시를 넣는다. R1과 R2는 일부러 같은 제목을 갖고 R2는 두 문서에 등장한다. H3의 문서 상위 관계는 L1과 달리 논리 분해를 의미하지 않는다. 이 fixture는 URI/타입, 관계, 승인, unknown 상태를 동시에 테스트하기 위해 고안하였다.

### 8.3 각 포맷에서의 기대 표현

**ReqIF:** R1, R2, R3를 SpecObject 각각 하나로 내보낸다. ID는 예를 들어 _r1, _r2, _r3(고정된 매핑 테이블), lastChange는 fixture의 고정 시각, 별도 NativeURI/RevisionURI 값, 타입/열거 정의 ID를 사용한다. D1/D2 각각 Specification, H1~H4 각각 SpecHierarchy. H2/H4의 object는 동일 _r2. L1/L7은 명시 타입과 방향이 있는 SpecRelation이며 다른 객체(설계/코드/시험 등)는 합의한 proxy profile에서만 포함하거나 sidecar로 남긴다. 다음은 핵심 부분을 보여 주는 XML 구조 예시(완전한 XSD 문서는 아님):

~~~xml
<SPEC-OBJECT IDENTIFIER="_r1" LAST-CHANGE="2026-11-29T00:00:00Z">
  <TYPE><SPEC-OBJECT-TYPE-REF>_requirementType</SPEC-OBJECT-TYPE-REF></TYPE>
</SPEC-OBJECT>
<SPEC-RELATION IDENTIFIER="_l1" LAST-CHANGE="2026-11-29T00:00:00Z">
  <TYPE><SPEC-RELATION-TYPE-REF>_decomposedBy</SPEC-RELATION-TYPE-REF></TYPE>
  <SOURCE><SPEC-OBJECT-REF>_r1</SPEC-OBJECT-REF></SOURCE>
  <TARGET><SPEC-OBJECT-REF>_r2</SPEC-OBJECT-REF></TARGET>
</SPEC-RELATION>
~~~

실제 XML에는 표준 namespace, 헤더/콘텐츠, 모든 타입 정의·속성 값·계층, 필요한 참조를 채워 공식 XSD와 의미 검사를 적용한다. 이 조각의 배치나 XML 요소 순서를 전체 규범 XSD 검증 완료로 주장하지 않는다. 표준 소스: https://www.omg.org/spec/ReqIF/20110401/reqif.xsd ; https://www.omg.org/spec/ReqIF/1.2/PDF

**OSLC RM:** 합의한 서버의 실제 HTTP URI에 따라 R1~R3를 Resource로 만들며 내부 리비전은 v: 확장 속성 또는 바인딩으로 유지한다. 간략 RDF 의미 예시(실제 HTTP create/shape 응답은 server 설정에 맞춤):

~~~turtle
@prefix rm: <http://open-services.net/ns/rm#> .
@prefix dc: <http://purl.org/dc/terms/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix v: <urn:vcca:ontology:> .
<https://rm.example.invalid/r/1> a rm:Requirement ;
 dc:title "<span xmlns='http://www.w3.org/1999/xhtml'>채택 게이트</span>"^^rdf:XMLLiteral ;
 dc:description "<div xmlns='http://www.w3.org/1999/xhtml'>채택 요청 시 유효한 검증 증거와 독립된 리뷰를 확인해야 한다.</div>"^^rdf:XMLLiteral ;
 rm:decomposedBy <https://rm.example.invalid/r/2> ;
 rm:specifiedBy <https://rm.example.invalid/design/1> ;
 rm:validatedBy <https://rm.example.invalid/test/1> ;
 v:nativeRevision <urn:vcca:req:R1:v1> .
~~~

validatedBy는 해당 profile에서 기술 검증 사례를 뜻하는지 명시하고, native verifiedByCase와 되돌아오는 관계의 의미를 시험한다. v: 확장 및 링크 ID가 무시되면 LossRecord를 생성한다. 외부 HTTP 주소는 실제 서비스가 아닌 fixture 주소다. 전체 표현은 ServiceProvider, shape, 구성 문맥 등의 규범을 적용한다. 근거: https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-shapes.html ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html

**SysML v2:** 문서의 R1/R2는 문맥 내 requirement usage로 가져가고, 필요한 경우 RequirementDefinition을 별도로 연결한다. 아래는 단순 텍스트 모델 초안이며 특정 파서에서 실행 검증하지 않았다. R1/R2의 reqId는 short name, 각 elementId는 별도 API/교환 매핑으로 관리한다. 표시 제목이 같아도 모델 namespace 이름은 구별해야 한다.

~~~sysml
package AdoptionGate {
    requirement <'R1'> adoptionGate {
        doc /* 채택 요청 시 유효한 검증 증거와 독립된 리뷰를 확인해야 한다. */
    }
    requirement <'R2'> independentReview {
        doc /* 변경 제작자와 승인자의 동일 책임 주체 여부를 검사한다. */
    }
    requirement <'R3'> evidenceRetention {
        doc /* 검증 결과의 원문과 해시를 저장한다. */
    }
}
~~~

이 자연어 문서 모델에는 형식적 subject 및 constraint와 verification case의 완성된 구조가 없으므로 자동 만족/검증을 주장하지 않는다. 정식 모델 profile에서는 subject/requiredConstraint, verification case objective, Rationale 및 ID mapping metadata를 필요에 따라 추가하고 표준 라이브러리와 함께 .kpar 또는 API 교환 검증한다. 문서 H1~H4의 등장 순서를 모델 소유 구조에 강제로 합치지 않는다. 근거: https://www.omg.org/spec/SysML/2.0/Language/PDF ; https://www.omg.org/spec/KerML/1.0/PDF ; https://www.omg.org/spec/SystemsModelingAPI/1.0/PDF

### 8.4 왕복 테스트 시나리오 및 합격 기준

| 시험 | 입력/조작 | 기대 결과 |
|---|---|---|
| F0-A | 동일 profile export→import, 깨끗한 저장소 | 요구 개념 3개, 리비전 3개, 보호 배치 4개 및 필수 관계 7개 복원(합의 profile+sidecar 기준) |
| F0-B | 같은 제목의 R1/R2, R2의 H2/H4 반복 등장 | 2개의 distinct ID, 배치 2개; 중복 생성/병합 없음 |
| F0-C | R2 이름·위치 변경, 새 리비전 발급 | 논리 ID 동일, 리비전 변경; 이름 기반 join 금지 |
| F1 | enum에 Deferred 추가, 기존 값을 명시적으로 비움, unknown/absent 구별 | 정의 ID와 기존 값 보존; 해석 불가 enum을 임의 기본값으로 변경하지 않음 |
| F2 | L7 삭제 명시 tombstone, R3는 부분 전송에서 제외 | L7만 삭제 대상, R3는 보존 |
| F3 | L1 source/target 교환 및 L2 링크 근거 제거 | EDGE_LOSS/EDGE_META_LOSS 검출; 차단 |
| F4 | alternate ID, attachment, HTML table, 색, 연속 공백, 정밀 real, 링크 속성 포함 | 지원 부분은 보존, 손실은 코드로 기록; 필수 의미 훼손 차단 |
| F5 | R1 원격 수정과 내부 수정 동시 발생 | 공통 base를 사용한 3-way diff, 충돌 큐 생성, 자동 adopted 금지 |
| F6 | 동일 concept URI를 서로 다른 OSLC configuration으로 읽기 | 별도 revision binding 또는 unresolved, 하나로 합치지 않음 |
| F7 | SysML에서 두 usage가 같은 definition을 참조, 라이브러리 일부 누락 | 정의·사용 분리, 누락 참조 차단 |
| F8 | maker A1이 reviewer A1로 돌아오거나 이전 커밋의 PASS 시험 재사용 | AUTHORITY_CONFLICT 또는 stale evidence |
| F9 | 확장 필드가 server에서 무시됨, 무단 URI 변경 | read-back 비교, LossRecord 작성, 필수 필드 누락 차단 |
| F10 | A→B→A 및 A→B→C→A (세 표준을 모두 포함), 두 번째 변경 교환 | profile 교집합만 보장 대상. 보호 집합의 손실은 pass 금지 |
| F11 | 수신 XML/리소스에 이름은 같지만 미등록 type 또는 관계 URI | quarantine, glossary mapping 판정 대기 |

위는 설계한 시험 목록(D)이며 통과 건수는 측정하지 않았다. 실행 대상의 vendor/product version, adapter version, profile version, configuration, metamodel/library, encoding, source payload hash, normalized output hash를 시험 로그에 고정한다. 서로 다른 도구간 변경 왕복과 어댑터 내부 self-round-trip을 분리한다.

### 8.5 지표와 보고서 형식

(D) 보호 대상 집합 K는 시험 시작 전 계약서에 지정한 canonical fact key의 집합이다. 예: (nativeID, revision, propertyURI, typedValue), (edgeID, sourceRevision, predicateURI, targetRevision, evidence), (placementID, documentRevision, parentPlacementID, position, objectRevision). K'는 왕복 결과로 해석한 동일 형식의 키 집합. hash는 원문 증거를 보조하며 의미 비교의 대용이 아니다.

$$
Recall_{\mathrm{rt}}=\frac{|K\cap K'|}{|K|},\quad
Precision_{\mathrm{rt}}=\frac{|K\cap K'|}{|K'|},\quad
F1_{\mathrm{rt}}=\frac{2PR}{P+R}.
$$

P=Precision_rt, R=Recall_rt, 집합 크기는 사실 개수, 비율은 무차원, 0 분모는 NA(모든 비어 있는 fixture가 자동 통과하지 않음). 예상 ID 보존률 I=정확히 대응한 nativeID 수/예정 nativeID 수. 필수 관계 보존률 T=방향·타입·끝점·보호 메타데이터까지 보존한 edge 수/예정 필수 edge 수. 누락률 1-R, 추가 오염률 1-P는 각각 해당 분모를 사용한다. 중복은 별도의 count 검사를 추가한다.

예: 7개 보호 링크에서 1개 삭제 손실, 다른 링크 1개가 잘못 추가되었다고 가정하면 참일치 6, 반환 7, R=P=6/7=85.7%, F1=85.7%. 이는 가상 결과이며 실측이 아니다. 합격 게이트는 평균 F1만으로 판단하지 않고 I=T=1, 필수 사실 R=P=1, 치명 손실 건수=0, 독립 승인/구성 참조 검사 통과를 요구한다. 이는 우리 프로젝트의 엄격한 초기 계약으로 외부 표준의 보편 요구가 아니다.

시험 기록 예시:

~~~yaml
runId: RT-F0-001
profile: reqif-v1-plus-sidecar
source: {version: "...", config: "...", digest: "..."}
target: {version: "...", config: "..."}
plannedChecks: 0
executedChecks: 0
result: notRun
lossRecords: []
~~~

필드 예시는 미실행 표시이며 plannedChecks=0은 실제 시험 설계 시 보호집합에서 계산한다. 미실행을 Pass라고 기록하지 않는다.

## 9. 구현 순서 및 팀 적용

(D) 다음 순서는 사용자 상황에 대한 설계 선택이며 소요 시간이나 성공률을 실측한 것은 아니다.

1. 내부 요구 URI/리비전/TraceAssertion/Placement/GlossaryTerm/Baseline부터 도입하고 기존 데이터 매핑을 승인받는다. 세 표준의 URI는 가능한 한 대응표로 연결하고 네이티브 타입과 외부 타입의 동치 판정은 별도로 관리한다.
2. 발화 원문을 동결하고 요구 템플릿에서 known/unknown/notApplicable을 출력한다. 약한 에이전트는 허용된 타입과 슬롯 및 누락 원인을 생성할 수 있지만 final status, 외부 ID, 근거값을 상상해 채우지 못한다.
3. SHACL과 SPARQL 경로 체크로 구조 검증 및 결손 큐 생성. TBox/RBox 변경은 glossary version과 baseline 변경으로 기록한다.
4. ReqIF 최소 profile 어댑터와 공식 XSD·fixture를 우선 구현한다. 타입, enum, ID, hierarchy, typed relation, unknown extension의 원본 보존을 테스트한다. 파일 교환 수입 시 draft staging graph를 사용한다.
5. OSLC는 내부 URI의 조회/링크 API 및 외부 서비스 공급자와 연결할 때 적용한다. 실제 제품의 지원 기능과 shape, 구성 관리, 인증 및 concurrency를 capability matrix로 저장한다. 쓰기 기능은 그 뒤에 개방한다.
6. SysML v2는 모델링 가치가 있는 주체/정량 제약/검증 사례에 적용한다. 모든 코드 이력이나 작업 체크리스트를 RequirementDefinition으로 바꾸지 않는다. .sysml 파일과 elementId/commit 참조를 분리한다.
7. 세 포맷의 독립적 self-round-trip 및 교차 도구의 실제 왕복, 변경/삭제/충돌/미지원 extension을 포함한 fixture를 고정한다. 다른 도구가 없어 실제 시험하지 못한 경우 notRun으로 남긴다.
8. 최종 채택은 해당 baseline의 요구·설계·코드·시험·리뷰 경로, 원문 증거와 독립 승인 여부를 보고 사람이 판정한다. import는 채택이 아니다.

근거: https://www.omg.org/spec/ReqIF/1.2/PDF ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html ; https://www.omg.org/spec/SysML/2.0/Language/PDF ; https://www.omg.org/spec/SystemsModelingAPI/1.0/PDF ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/prov-o/

## 10. 불확실성, 반증 조건 및 조사 한계

| 질문 | 이번 조사 결과 |
|---|---|
| 모든 ReqIF 1.2 제품의 공식 독립 conformance certification 및 전체 대상별 점수 | not found. 산업 벤치마크는 있음. |
| ReqIF 2025 7차 세부 결과의 동일 항목별 원자료 | not found. 포럼 활동 기록과 일부 공개 안내만 확인. |
| OSLC RM 2.1 다중 제품 표준 시험의 전체 pass/fail 및 완전한 변경 왕복 비율 | not found. Lyo 테스트 도구, 산업 연구 및 공급자 문서는 있음. |
| SysML v2 최종 규범판의 요구·검증·버전까지 포함하는 다중 도구 왕복 성적 | not found. 데모 및 도구별 지원/제한은 확인. |
| 세 표준 전체의 완전하고 규범적인 동치 crosswalk, 인증된 무손실 왕복 | not found. 특정 구현의 부분 매핑은 있음. |
| AI 에이전트 개발관리 팀에 직접 적용한 비교 실험 | not found. 내부 온톨로지와 게이트는 설계 제안. |
| 우리 fixture 실행 및 상용 도구 대조 결과 | 미실행. 위 시험은 재현 명세이며 결과를 보고한 것이 아님. |

원문 확인 범위: OMG ReqIF PDF, SysML Language PDF, KerML PDF, Systems Modeling API PDF의 관련 절과 OASIS Part 1~3, Configuration 문서의 관련 절, 벤치마크 원문의 결과 텍스트 및 제조사 매뉴얼을 열람했다. 일부 PDF 페이지 렌더링 및 외부 논문 전문/변환기 사이트의 직접 열기, ReqIF XSD의 직접 파싱은 접근 오류로 완료하지 못했다. XSD는 표준 페이지의 공식 링크만 확인했다. Syside 일부 자료는 공개 색인 본문에서 확인했고 독립 실행을 하지 않았다. 이에 따라 예제 XML/SysML의 완전한 규범 적합성은 별도 실행 과제로 남긴다. 인용은 출처의 의미를 한국어로 요약하고 규범 필드 이름/다중성을 유지했으며, 공식 영문 원문을 대체하지 않는다.

반증 조건(D): 이후 특정 도구 조합과 고정 profile에서 정의한 K에 대한 완전 왕복, 구성 재현, 추가/삭제·확장 보존 및 독립 리뷰 조건을 실제로 검증한다면 해당 profile의 보장 범위를 넓힐 수 있다. 그러나 한 profile의 성공은 다른 도구나 profile에 대한 전칭 명제로 확대하지 않는다. 반대로 텍스트 변환만 성공해도 필수 ID나 링크 메타데이터가 손실되면 우리 프로젝트에서 '상호운용 성공' 판정을 내리지 않는다.

## 11. 최종 권고 ↔ 근거 매핑

| 우리 시스템에 적용할 권고 | 근거 URL |
|---|---|
| 네이티브 그래프를 기준 원장으로 두고 ReqIF/OSLC/SysML은 서로 다른 어댑터로 분리 | https://www.omg.org/spec/ReqIF/1.2/PDF ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html ; https://www.omg.org/spec/SysML/2.0/Language/PDF |
| 논리 URI, 표시 번호, 외부 ID, 리비전을 별도 관리; title/name 매칭 금지 | https://www.omg.org/spec/ReqIF/1.2/PDF ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-shapes.html ; https://www.omg.org/spec/KerML/1.0/PDF ; https://www.ibm.com/support/pages/node/7238977 |
| 요구 객체, 문서 배치, 논리 분해를 분리 | https://www.omg.org/spec/ReqIF/1.2/PDF ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-vocab.html ; https://docs.sensmetry.com/python-lib/reqif/preconditions/ |
| 타입·열거 값·기본값·속성 정의에 glossary URI와 version 부여 | https://www.omg.org/spec/ReqIF/1.2/PDF ; https://www.prostep.org/fileadmin/prod-pay-download-8c1d/ReqIF_Benchmark_2024_Short_Report.pdf ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-shapes.html |
| typed trace의 방향, 끝점, 관계 ID, 근거 보존 및 역관계 계산 | https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-vocab.html ; https://www.omg.org/spec/ReqIF/1.2/PDF ; https://www.omg.org/spec/KerML/1.0/PDF |
| concept URI와 config/version을 분리하고 코드·모델을 정확한 커밋으로 고정 | https://docs.oasis-open-projects.org/oslc-op/config/v1.0/os/config-resources.html ; https://www.omg.org/spec/SystemsModelingAPI/1.0/PDF |
| 발화에서 검증 가능한 요구로 갈 때 주체·조건·기준을 구조화, 미확인 슬롯은 unknown | https://www.omg.org/spec/SysML/2.0/Language/PDF ; https://www.w3.org/TR/shacl/ |
| 만족 주장, 검증 계획, 실제 실행, 채택 판정을 독립 리소스로 | https://www.omg.org/spec/SysML/2.0/Language/PDF ; https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/requirements-management-shapes.html ; https://www.w3.org/TR/prov-o/ |
| 제작/검토/채택의 책임 주체 분리와 알려진 사실 기반 완전성 게이트(내부 정책) | https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/shacl/ ; https://doi.org/10.1016/j.jii.2019.04.004 |
| XSD/shape/구문 적합성과 의미 왕복·업무 적합성을 별도 판정 | https://www.omg.org/spec/ReqIF/1.2/PDF ; https://www.prostep.org/fileadmin/prod-pay-download-8c1d/ReqIF_Benchmark_2024_Short_Report.pdf ; https://www.omg.org/spec/SysML/2.0/Language/PDF ; https://github.com/eclipse-lyo/lyo.testsuite |
| unknown extension, 링크 속성, 원본 XHTML, 삭제 및 정밀 수치의 손실 장부 운영 | https://docs.oasis-open-projects.org/oslc-op/rm/v2.1/os/requirements-management-spec.html ; https://docs.sensmetry.com/python-lib/reqif/limitations/ ; https://www.prostep.org/fileadmin/prod-download/ProSTEP_iViP_ImplementationGuide_ReqIF_V1-10_aw.pdf |
| 공급자·도구 버전·교환 세션별 fixture 실행, 3-way diff 및 재수입 중복 방지 | https://help.jamainterchange.com/en/configuring-reqif-exchanges/configure-round-trip-settings-for-reqif-import-and-export.html ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.2.0?topic=files-importing-exporting-reqif ; https://docs.sensmetry.com/automator/reqif/workflow/ |
| 실제 시험 없는 기능은 미검증으로 남기고 데모에서 전면적 무손실 보장을 추론하지 않음 | https://doi.org/10.24406/publica-4229 ; https://doi.org/10.2514/6.2023-1895 ; https://www.prostep.org/en/projects/reqif-project-groups ; https://doc.mbse-syson.org/syson/v2025.12.0/user-manual/integration/interoperability.html |
