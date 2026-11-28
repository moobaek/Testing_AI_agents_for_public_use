---
id: X055-webgpt-adjacent
question_id: X055
domain: knowledge-retrieval
source: webgpt-adjacent
title: 온톨로지 제약 위반의 적재 전 차단
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #32 — 그래프에 자료가 들어갔다는 사실과 자료가 의미·구조 제약을 충족한다는 사실을 구별해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X055 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 연구 보고서 — 출판 제약을 데이터 계약·공학적 검증·독립 판정으로 재설계하기

조사일: 2026-11-29 (KST). 조사 방식: 일반 채팅에서 직접 웹 검색 및 원문 확인, Deep Research 미사용. 범위: 2021–2026년의 인접 산업과 방법론에서 연구 지식 그래프에 전이할 수 있는 검증 계약을 추출한다. 기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X055/webgpt.md , blob 8e27544d2aec89c57a27b59a7f0bb1a7b88a3374)를 GitHub에서 읽었다. 기존 보고서의 SHACL 구성요소 총람, DL 기초, Trav-SHACL, Re-SHACL, OWL-aware SHACL, FEVER 및 W3C 적합성 표를 재조사 보고서처럼 반복하지 않는다. W3C와 pySHACL은 필수 기준선으로만 재확인하고, 신규 근거를 중심으로 논의를 전개한다.

표기: **[확립]** 규범 또는 명시된 가정 아래의 수학적 결과; **[실측]** 문헌의 특정 실험; **[실무]** 공식 도구·산업 표준의 설계 관행; **[미확립/논쟁]** 일반화·의미론·운영 성능이 아직 확정되지 않은 문제; **[제안]** 프로젝트용 계약, 예시 및 산출물. 정책 숫자를 논문 실측으로 오인하지 않는다. 실제 운영 온톨로지, 현재 데이터량, 기존 판정자/판정 기준, 실제 SLA, 사내 단위 사전은 제공되지 않았다: **not found**. 제안하는 이름, 속성, 임계값, fixture는 기존 구현을 묘사한 것이 아니다.

## 1. 인접 분야를 통해 바뀌는 결론

기존 조사에서 제안한 원본 검증과 추론 후 검증의 분리는 유지한다. 다만 이제는 단순히 "SHACL을 적용한다"보다 더 구체적인 계약이 필요하다. **출판은 지식의 완결성을 증명하는 것이 아니라, 사용 목적과 데이터 교환 계약을 만족한 버전을 승격하는 트랜잭션**으로 다룬다. 데이터 자체의 형식 적합성, 증거와 연결의 무결성, 해당 맥락에서의 과학적 신뢰성, 검색 및 증거 판단의 성능을 독립된 축으로 기록한다. 이 결론은 아래 분야의 접근을 조합한 프로젝트 설계 제안이다.

| 이웃 분야·대표 최근 근거 | 해결하는 유사 문제 | 우리에게 전이할 결정 | 전이하면 안 되는 것 |
|---|---|---|---|
| 의료 정보 교환: HL7 FHIR R5 (2023) | 공통 자원과 사용 목적별 프로파일, 누락 이유, 참조 검사 | 지원해야 하는 선택 필드와 실제 존재해야 하는 필드 분리 | 의료 데이터의 모든 필드와 규제 요건을 연구 그래프에 복제 |
| 건설 BIM/ICDD: Hagedorn 등 (2023); IDS 1.0 (2024) | 이질 문서 연결 및 인수 요구사항, 추론된 직접 링크 검증 | 원문 링크의 별도 검증, 검증용 파생 관계, 성능의 비용 포함 비교 | 특정 링크 구조와 Java 측정 시간을 RDF 전체 일반값으로 사용 |
| 데이터 엔지니어링: Bitol ODCS, TFDV | 버전별 생산자-소비자 계약, 환경별 schema | ingest manifest, 변경 호환성, 목적별 shape profile | 통계적 이상 탐지를 확정 구조 오류와 동일 취급 |
| 실험 계량·규제 시뮬레이션: Eurachem (2021), FDA (2023), NASA (2024/2026) | 측정 불확실성, 의도된 용도에 비례하는 검증 | 수치 적합성과 물리적 신뢰성을 분리; 조건·단위·판정 계약 보존 | 의료기기 규제 통과나 우주항공의 검증 등급을 공장 연구에 그대로 이식 |
| OR·소프트웨어 검증: Gurobi, Google 변이 시험 (2021/2022), Ahmetaj 등 (2025) | 제약 위반, 변경 후 불변식 보존, test adequacy | 필수 제약과 품질 선호 분리; 변경 차분 검사 및 독립 mutation oracle | 비용을 최적화해서 필수 오류를 상쇄하거나 변이 통과를 무결점 증명으로 간주 |
| ML·정보검색: SciFact-Open (2022), MIRACL (2023), SemEval/EMNLP (2025), Conformal Risk Control (2024) | 불완전한 gold, 언어·도메인 전이, 위험 보정 | 쌍별 독립 판정, 언어·조건별 성능, 판단 보류 | 검색 점수나 모델의 confidence를 출판 제약의 truth 판정으로 사용 |

근거 URL: https://www.hl7.org/fhir/R5/validation.html ; https://www.hl7.org/fhir/R5/profiling.html ; https://doi.org/10.1016/j.autcon.2023.105106 ; https://www.buildingsmart.org/standards/bsi-standards/information-delivery-specification-ids/ ; https://bitol.io/odcs/ ; https://www.tensorflow.org/tfx/data_validation/get_started ; https://eurachem.org/index.php/publications/guides/uncertcompliance ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 ; https://docs.gurobi.com/projects/optimizer/en/current/concepts/modeling/constraints.html ; https://doi.org/10.1109/TSE.2021.3107634 ; https://doi.org/10.1007/978-3-032-09527-5_8 ; https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2025.semeval-1.323/ ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

## 2. 의료·데이터 계약: 닫는 범위는 전체 세계가 아니라 교환 프로파일이다

### 2.1 FHIR의 세 가지 구별: 필수 존재, 지원 의무, 내용의 정확성

[실무/규범 참고] HL7 International, FHIR R5 (v5.0.0, 2023), Infrastructure Work Group의 validation 안내는 구조, cardinality, 데이터형/허용 값, 용어 바인딩, invariant, profile, 설문 응답, 업무 규칙을 구별한다. 특히 참조가 실제로 해결되는지와 같은 검사에는 별도 업무 규칙이 필요할 수 있고, 기계화 가능한 검사만으로 임상 내용의 타당성이 입증되지는 않는다고 설명한다. R5 profiling에서 mustSupport는 최소 카디널리티와 다르다. 0..1인 항목도 저장·조회·표시 등의 지원 의무를 가질 수 있다. 따라서 값의 누락 자체를 모두 불합격으로 처리할 필요는 없다. 출처: https://www.hl7.org/fhir/R5/validation.html ; https://www.hl7.org/fhir/R5/profiling.html .

FHIR Observation의 obs-6 불변식은 결과 값이 있는 경우 dataAbsentReason을 동시에 넣지 못하게 한다. FHIRPath 표현은 dataAbsentReason.empty() or value.empty()이다. 이는 둘 다 없는 것을 기본 FHIR에서 전부 금지하는 XOR과 다르다. 특정 사용 프로파일은 더 강한 요구를 정할 수 있다. 출처: https://www.hl7.org/fhir/R5/observation-definitions.html .

[제안] 우리 도서관에서는 FHIR 구조를 복제하지 않고 아래의 출판 프로파일을 구분한다. b는 해당 맥락에서 값 존재를 표시하는 0/1, a는 누락 이유 존재를 표시하는 0/1이다. 다음 식은 연구 도서관용이며 FHIR 규범을 그대로 옮긴 것이 아니다.

$$ b+a\le 1,\qquad \mathrm{Measured}(x)\Rightarrow b=1,\qquad \mathrm{UnresolvedMeasurement}(x)\Rightarrow b=0\land a=1.$$

| 프로파일 | 필수 존재/연결 | 선택적으로 지원 | 실패하지 않아야 하는 정상 사례 |
|---|---|---|---|
| ReportRegistered | 보고서 ID·버전, 질문 ID, 원문 출처 | 번역, 부록, 별칭, 보충 링크 | 영어 보고서만 있음 |
| ClaimRecorded | 주장 ID·원문 위치·상태·문맥 | 추가 증거, 번역 | Unresolved, 증거 아직 없음 |
| MeasuredResult | 값, 단위 종류, 조건/방법, 측정 대상, 근거 | 비필수 설명, 동일 물리량의 다른 단위 표현 | 선택 설명 없음 |
| UnresolvedMeasurement | 측정 미실시/실패/자료 없음 등 명시적 이유, 대상과 원문 | 미래 실험 계획 | 값이나 단위가 아직 없음 |
| DecisionAdopted | 결정 버전 ID, 판정 계약 버전, 근거·결과 버전 연결 | 이후 검토, 다른 후보 기록 | 아직 후속 버전 없음 |
| EvaluationFinal | 평가쌍 ID, 두 대상의 정확한 버전, 판정자·판정 상태·정책 | 보충 의견, 다른 판정자의 기록 | 초기에 합의되지 않은 평가는 pending 별도 프로파일 |

두 언어의 표현을 지원하는 것과 모든 레코드에 두 언어 값이 이미 존재해야 하는 것을 구분한다. 한국어/영어 label이 없는 경우 기본 레코드에는 valid optional, 양언어 출판물 프로파일에서는 결측으로 기록한다. 언어 의무, 상태별 필수값, 실제 참조 확인은 서로 다른 정책으로 기록한다. 기반: https://www.hl7.org/fhir/R5/profiling.html ; https://www.hl7.org/fhir/R5/observation-definitions.html ; https://www.w3.org/TR/shacl/#logical-components .

### 2.2 데이터 엔지니어링의 contract version과 환경별 schema

[실무] Linux Foundation AI & Data의 Bitol Open Data Contract Standard(ODCS) 프로젝트는 구조·품질 규칙·서비스 수준 및 소유권 등을 표현할 수 있는 버전 관리형 계약을 제공한다. 조사일 공개 페이지에는 v3.2.0이 표시된다. 해당 릴리스 설명은 locale/provenance를 붙일 수 있는 synonyms, AI context, 데이터형 확장 및 deprecation을 소개한다. 이 기능이 우리 그래프의 추론·판정 정확도를 개선한다는 실측은 **not found**. 출처: https://bitol.io/odcs/ ; https://bitol-io.github.io/open-data-contract-standard/latest/home/ ; https://github.com/bitol-io/open-data-contract-standard/releases .

TensorFlow Data Validation 공식 안내는 학습용 데이터와 서빙용 데이터가 일부 필드를 서로 다르게 요구할 수 있도록 schema environment를 제공한다. 예를 들어 학습 label이 서비스 입력에 없다고 해서 결측 오류로 처리하지 않도록 환경을 지정한다. 우리에게는 초안·검색용·최종 평가용 스냅샷의 분리가 대응된다. 출처: https://www.tensorflow.org/tfx/data_validation/get_started .

[제안] TBox(개념 공리), RBox(관계 공리), ABox(개별 주장)는 그대로 유지하되 네 번째 계약 레이어인 shapes/profile registry를 별도로 관리한다. 표준에 없는 네 번째 논리 공리 층을 새로 주장하는 것이 아니라, 출판용 검사 명세를 별도 버전으로 관리하는 것이다. ingest에서 반드시 사용할 수 있어야 할 것은 현재 인터넷 최신 스키마가 아니라 **해당 후보를 해석하는 데 승인된 고정 스키마 버전과 의존성**이다. OWL 버전 IRI와 imports, RDF 데이터셋, SHACL 검증 규범을 참고한다. 출처: https://www.w3.org/TR/owl2-syntax/#Ontology_IRI_and_Version_IRI ; https://www.w3.org/TR/rdf11-concepts/#section-dataset ; https://www.w3.org/TR/shacl/ .

| 계약 층 | 출판 전 강제할 내용 | 추론/연구에 남길 내용 |
|---|---|---|
| TBox | 클래스 식별자·승인 버전, syntax/profile, 필요한 클래스의 만족가능성, 변경 호환성 | 클래스 계층과 분류 |
| RBox | 관계 IRI·승인 버전, 방향, 허용 의미, 버전 선행관계의 비순환 등 업무 불변식 | 승인된 역관계·상위 속성·관계 체인 파생 |
| ABox | 원본/주장/결정/평가 ID, 상태, 데이터형, 단위 및 실제 대상 버전의 참조 | 연관 개념·파생 분류·추가 증거 탐색 |
| Shapes/Profile | rule ID, profile ID, entailment regime, target coverage, validator version, 필수/선택 정책 | 새로운 제약 제안, shape 변경 분석 |

ingest manifest 제안 필드: candidate graph와 byte hash, immutable snapshot ID, ontology IRI 및 version IRI, TBox/RBox 및 imports hash, shape/profile 버전, dependency snapshot과 허용 named graph, 단위 사전·용어 사전 버전, inference regime와 엔진·옵션, 판정 계약 버전, 대상 목록 및 검증 보고서. 입력이 불완전하면 원본은 staging에 보존하고 published 승격은 중지한다. 향후 데이터가 더해질 수 있다는 사실은 현재의 명시적 업무 계약 위반을 해소하지 않는다. 근거: https://bitol.io/odcs/ ; https://www.w3.org/TR/owl2-syntax/ ; https://www.w3.org/TR/shacl/#validation ; https://www.w3.org/TR/prov-o/ .

[제안] 버전 간 호환성의 최소 정의:

$$ A(P_v)=\{g: g\text{ satisfies profile }P_v\},\qquad A(P_v)\subseteq A(P_{v+1})$$

이 포함 관계는 기존에 허용된 입력을 새 계약에서도 허용하는 한 가지 하위 호환성 정의다. 단, 같은 도메인과 동일한 외부 의존성·의미 맥락에서만 비교한다. 데이터 생산자의 신규 출력이 구버전 소비자에 대해서도 유효해야 한다면 반대 방향의 포함도 별도로 평가해야 한다. 모든 실제 RDF 그래프에서 포함 여부를 자동 완전 결정할 수 있다고 가정하지 않는다. 최초 구현에서는 이전 정상/오류 witness를 회귀시키고 의도된 breaking change에 migration 기록을 남긴다. 근거: https://www.hl7.org/fhir/R5/profiling.html ; https://arxiv.org/abs/2508.00137 ; https://bitol.io/odcs/ .

## 3. 건설 BIM·ICDD: 직접적인 타 산업 실측 사례

### 3.1 문서 패키지 간 연결을 별도 검증하는 이유

[실측] Philipp Hagedorn, Pieter Pauwels, Markus König (2023), Semantic rule checking of cross-domain building data in information containers for linked document delivery using the shapes constraint language, Automation in Construction 156, 105106. ICDD의 IFC 건축모델과 일정표 및 링크 구조를 대상으로 직접 관계를 파생하는 방식과 원래 링크를 경유하는 방식을 비교한다. 사용 원문: https://doi.org/10.1016/j.autcon.2023.105106 ; https://research.tue.nl/files/317339893/1-s2.0-S0926580523003667-main.pdf . 원본/추론 Turtle, container, rule, 소스 코드 공개: https://philhag.github.io/icdd-shacl-validation/ .

원문 Table 2의 링크셋 규모(전체 payload graph의 총 트리플 수가 아님):

| 데이터 | 건축 요소 수 | 작업 수 | binary 링크 수 / 링크셋 triples | directed 1-to-n 링크 수 / 링크셋 triples |
|---|---:|---:|---:|---:|
| Garage | 9 | 8 | 9 / 266 | 5 / 202 |
| Apartment | 93 | 15 | 93 / 2702 | 10 / 1374 |
| Duplex | 147 | 115 | 219 / 6356 | 77 / 4084 |
| Office | 832 | 55 | 959 / 27816 | 39 / 13096 |

[실측] 세 규칙은 R1 요소마다 작업 링크 존재, R2 동일 요소에 연결된 작업의 시간 중첩 금지, R3 벽체의 작업시간/부피 비율 제한이다. 공개 예제 R3는 2.5 h/m³라는 조건을 사용한다. 이 값은 연구 데이터의 규칙이지 보편적 공사 생산성 기준이 아니다. R1–R3별 검출 수(Table 4)는 Garage (0,0,0), Apartment (30,0,0), Duplex (39,0,7), Office (1,0,0). 이 수는 검증 보고서의 위반 건수로, 독립 gold 대비 precision/recall과 동일하지 않다. 독립 오라클 대비 P/R: **not found**. 출처: https://research.tue.nl/files/317339893/1-s2.0-S0926580523003667-main.pdf ; https://philhag.github.io/icdd-shacl-validation/ .

우리 사례의 대응식은 아래와 같다(제안). 연결 존재 규칙은 그래프의 명시적 구조와 승인된 참조 범위를 검사한다. 일정 중첩·생산성 예제를 그대로 이식하지 않고, 같은 판/같은 실험팔/같은 단위와 시간 범위에서만 실제 결정을 비교하도록 만든다.

$$ \operatorname{LinkOK}(r)= [|\{e:(r,\mathrm{evidence},e)\in G_0\land e\in D_v\}| \ge 1]. $$

여기서 r은 증거가 요구되는 레코드, e는 실제 존재하는 버전 지정 증거, G0는 주장 및 승인된 dependency snapshot의 검사 뷰, Dv는 해당 버전의 유효 증거 레지스트리 집합이다. 개수 단위는 RDF 값 노드 수이며 Dv에는 단순 IRI 출현이 아니라 증거 레코드의 실재와 필수 식별자 확인을 포함한다. 파생 연결에는 원본 중간 경로의 provenance를 남긴다.

### 3.2 추론 비용을 합치지 않으면 결과를 거꾸로 판단한다

[실측] Hagedorn 등 §3.2, §4.2–4.3: Windows 11, Intel i7-10750H 2.60 GHz, OpenJDK 18.0.1.1, JVM 24 GB, JMH로 측정. TopBraid SHACL API 1.4.0으로 SHACL AF 규칙 파생, Apache Jena SHACL로 검사. 파일 읽기를 미리 수행한 isolated function benchmark, warm-up 5회, 측정 20회, 단위 ms. 일부 규칙은 파생 직접 관계를 대상으로 Core 또는 SPARQL, 원본은 기존 link 구조를 경유하는 SPARQL을 사용하였다. 즉 단순히 OWL-RL 스위치를 on/off 한 시험이 아니다. 원문: https://research.tue.nl/files/317339893/1-s2.0-S0926580523003667-main.pdf .

| 원문 사례 | 수치(ms, 산술 평균) | 해석 |
|---|---:|---|
| Garage R1 binary, V1 파생 / V2 원본 | 0.142 / 1.088 | 검사 호출만 빠름 |
| Garage R2 binary, V1 / V2 | 1.01 / 1.54 | 절약 0.53 ms |
| Garage R2 비교 시 원문 §4.3의 파생 비용 | 17.87 | 17.87 + 1.01 > 1.54, 단회 총비용 불리 |
| Duplex R1, V1 / V2 | 12.56 / 132.56 | 절약 120.00 ms |
| Duplex 비교 시 파생 비용 | 104.88 | 104.88 + 12.56 = 117.44 < 132.56 |
| 네 데이터셋의 R1, Core vs SPARQL | 원문 보고 61.3% runtime savings | Jena 및 해당 규칙/데이터의 비교, 일반 속도 보장 아님 |

표는 §4.2.1, §4.3의 비교 수치를 인용한 것이다. 원문의 다른 inference benchmark 단락과 §4.3 예시 수치가 동일하지 않을 수 있으므로 한 실험 비교의 수치를 섞어 새 결론을 만들지 않았다. PDF 텍스트의 표·실험 조건을 읽었으나 페이지 screenshot 요청은 cache miss로 실패했다. 그림에서만 확인 가능한 정확한 분포 수치는 **not found**. 출처: https://research.tue.nl/files/317339893/1-s2.0-S0926580523003667-main.pdf .

[제안] 프로젝트의 의사결정 수식. 동일 의미와 동일 위반 집합이 보장된 두 검사 구현에 대해,

$$ T_{\rm raw}(k)=k t_0,\qquad T_{\rm cached}(k)=t_i+k t_1,\qquad k>\frac{t_i}{t_0-t_1}\quad(t_0>t_1). $$

t0는 원본 경로 검증 1회 시간(ms), ti는 해당 고정 스냅샷의 직접 링크/추론 생성 시간(ms), t1은 파생 뷰 검증 1회(ms), k는 동일 폐쇄의 재사용 횟수(무차원 정수). 캐시 검증·무효화·I/O·증거 보고서 직렬화 비용이 없다는 단순화 조건이다. 위 Garage R2 비교를 대입하면 17.87/0.53≈33.72이므로 이 단순 모델에서 34회 이상 재사용 시 역전한다. Duplex 예에서는 104.88/120≈0.874이므로 단회도 유리하다. 이는 문헌 수치를 이용한 산술 예시이지 우리 프로젝트 예측치가 아니다. 변경마다 캐시를 무효화하거나 inference semantics가 달라지면 식의 전제가 깨진다. 근거: 위 실험 및 비용 분리 https://doi.org/10.1016/j.autcon.2023.105106 .

검증 성능 시험의 제안 분모:

- 원본·의존·추론 트리플 수 각각, target 수, 최대/중위 링크 fan-out, path 깊이, 위반 보고서 행 수, 규칙 ID별 실행 횟수.
- cold와 warm을 분리하며 parse + dependency load + materialization + validation + report + commit까지 합한 wall-clock ms와 peak RSS(MiB)를 따로 측정.
- 직접 링크와 원본 경로 검증의 의미적 등가성: 동일한 계약상의 기대 위반 키에 대해 결과가 같아야 한다. 런타임 최적화로 검사 범위가 축소된 경우 기각.
- 데이터 크기·경로 형태·오염 비율·정상 optional 비율·실제 변경 규모별 p50/p95/max. 수치 SLA는 프로젝트 현황 미제공으로 **not found**.

최근 산업 표준의 대응: buildingSMART Information Delivery Specification(IDS) 1.0은 2024-06-01 승인되었고 IFC 교환에 필요한 객체·분류·재료·속성·값 요구를 기계화한다. 이 표준을 그대로 RDF 추론 표준으로 볼 수는 없지만, 목적별 데이터 인수 계약이라는 원칙은 전이된다. 출처: https://www.buildingsmart.org/standards/bsi-standards/information-delivery-specification-ids/ . 추가 건설 연구 Wang, Zhang, Yan (2024), Automation in Construction 160, 105293, IFC의 WHERE 규칙을 SPARQL 기반 SHACL로 변환하여 ifcOWL 검증에 적용했다. 공개 초록에서 확인한 결과이며 원문의 독립 conformance 점수 및 상세 타이밍은 **not found**. 출처: https://doi.org/10.1016/j.autcon.2024.105293 ; https://www.sciencedirect.com/science/article/pii/S0926580524000293 .

## 4. OR·제어·계량: 강제 제약과 물리적 판정은 다른 수학이다

### 4.1 필수 제약은 최적화 점수로 상쇄하지 않는다

[실무] Gurobi Optimizer의 공식 constraint 설명은 indicator constraint와 수치 허용오차를 구별한다. 연속 수치의 feasibility는 제한된 정밀도에서 tolerance를 필요로 하지만, 이는 업무 식별자와 문자열의 정확한 일치에 수치 오차를 허용하라는 뜻이 아니다. https://docs.gurobi.com/projects/optimizer/en/current/concepts/modeling/constraints.html ; https://docs.gurobi.com/projects/optimizer/en/current/concepts/numericguide/tolerances_scaling.html .

[제안] 출판 gate는 다음의 feasibility problem으로 생각한다.

$$ H(g)=\prod_{j\in J_h}1[c_j(g)=\mathrm{true}],\quad g\in\mathcal F\iff H(g)=1. $$
$$ q(g)=\sum_{j\in J_s}w_j s_j(g),\quad \text{품질 순위는 }g\in\mathcal F\text{에서만 사용}. $$

g는 후보 스냅샷; Jh는 필수 제약 집합, Js는 선택 품질 지표 집합; cj는 Boolean 계약 판정, sj는 무차원으로 정규화한 품질 지표, wj는 사전 정의 가중치. timeout/error/unknown은 최종 gate에서는 허용하지 않되 별도 오류 코드로 기록한다. 필수 위반이 있는데 가중합 품질 점수가 높다고 공개하는 방식은 기각한다. OR의 조건부 제약을 활용해 "adopted라면 승인된 판정 링크가 있다", "unresolved라면 실제 해소 결과를 필수로 하지 않는다"를 구분한다. 단, 수치적 최적화 솔버를 RDF 검증기로 대체할 필요는 없다. 근거: https://docs.gurobi.com/projects/optimizer/en/current/concepts/modeling/constraints.html ; https://www.w3.org/TR/shacl/#logical-components .

### 4.2 단위가 옳은 것과 측정이 옳은 것은 별도 검증

[실무] Eurachem/CITAC, Use of uncertainty information in compliance assessment, 2nd ed. (2021)는 측정 불확실성과 decision rule, guard band를 함께 사용하도록 설명한다. Ana Cop (2023), Acta IMEKO 12(2), Statements of conformity provided by laboratories는 ISO/IEC 17025·ILAC G8 맥락의 규격 및 판정 규칙 합의와 오판 위험을 설명한다. JCGM 106:2012는 선행 공식 근거다. https://eurachem.org/index.php/publications/guides/uncertcompliance ; https://doi.org/10.21014/actaimeko.v12i2.1468 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

[제안] 단위 체크는 데이터 계약으로 확정한다. 같은 quantity kind에 속한 단위를 사용하고 승인 변환이 존재해야 한다. 초를 kg로 입력하면 block; 초와 분처럼 변환 가능한 단위는 허용 정책이 있는 경우 정상. 원본 값과 단위를 덮어쓰지 말고 canonical 값은 별도 생성한다. 물리량 x에 대한 변환을 $x_c=a_u x+b_u$로 표시할 수 있는 affine 단위에서, $a_u$는 단위 환산 배율, $b_u$는 canonical 단위의 오프셋, $x_c$는 표준 단위 값, $u$는 원본 단위다. 모든 비선형·맥락 의존 단위에 이 식을 적용하지 않는다.

예: 30 s와 0.5 min은 동일 물리 시간이다. 30 tick의 초 변환에는 해당 시뮬레이션 버전의 tickDuration이 필요하다. 30 s/tick인 판에 한하여 $t=30\ {\rm tick}\times30\ {\rm s/tick}=900\ {\rm s}$이다(사용자의 내부 판 조건을 적용한 산술 예시, 외부 산업 평균 아님). 출처: 단위 어휘 https://qudt.org/ ; FHIR의 단위 바인딩 사례 https://hl7.org/fhir/R5/headcircum-definitions.html ; 계량 판정 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

[제안] 측정 기반 상한 L을 판정할 때 선택할 수 있는 한 가지 보수적 decision rule:

$$ x+g\le L \Rightarrow \mathrm{Accept};\qquad x-g>L \Rightarrow \mathrm{Reject};\qquad \text{그 외}\Rightarrow \mathrm{Indeterminate}. $$

x는 측정 추정값, L은 허용 상한, g≥0은 사전 합의 guard band(모두 동일 단위). 예를 들어 확장불확실도 U를 g로 선택할 수 있으나 U와 g를 항상 동일시하거나 일정 신뢰수준을 보장한다고 단정하지 않는다. 이 세 상태 판정은 문헌에서 영감을 얻은 프로젝트 예시이며 실제 acceptance rule·coverage factor·분포·측정 모델은 별도 승인 사항이다. 그래프는 x, unit, uncertainty, method, condition, limit, decisionRuleVersion의 존재 및 양립성은 검사할 수 있지만 x의 실험적 정확도를 추론으로 만들어 내지 못한다. 근거: https://eurachem.org/index.php/publications/guides/uncertcompliance ; https://doi.org/10.21014/actaimeko.v12i2.1468 .

### 4.3 시뮬레이션 신뢰성은 의도된 사용 범위에서만 주장한다

[실무] FDA CDRH, Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions (최종 지침, 2023-11)은 물리 기반/기계적 모델 등의 신뢰성 평가에 위험 기반 프레임워크를 권고한다. 독립 ML 모델을 해당 지침의 직접 적용 범위로 확대하지 않는다. NASA-STD-7009B (2024-03-05)는 모델링·시뮬레이션의 개발과 사용에 대해 프로젝트가 합격 기준을 정의하는 공통 관행을 제시하며, NASA-HDBK-7009B (2026-02-03)는 구현 지침을 제공한다. 출처: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/medical-device-regulatory-science-research-programs-conducted-osel/credibility-computational-models-program-research-computational-models-and-simulation-associated ; https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 .

[제안] 연구 도서관에 DecisionClaim, IntendedUse, VerificationArtifact, ValidationExperiment, Uncertainty, ApplicabilityDomain, Judgment를 연결할 때 다음을 구분한다.

| 표현 | 검증할 구조 | 사람이 판단할 실질 |
|---|---|---|
| 시뮬레이션 코드 검증 | 코드 버전·테스트 ID·결과 링크 | 모델 방정식을 제대로 구현했는가 |
| 실제 공정 비교 | 데이터셋·계측 방법·단위·운전 조건·모델 버전 | 실제 공정을 목적에 맞게 설명하는가 |
| 레버 채택 | 의도된 용도·판·시드/실험 설정·판정 계약·결과 링크 | 경제성, 재현성, 다른 판으로의 전이 |
| 불확실성 | 추정 방법, 분모, 단위, 범위, 판정 정책 연결 | 불확실성 추정의 적절성 |

예를 들어 paired simulation에서 한 결과의 평균 개선을 보고했더라도 그 링크만으로 모든 판에서 효과가 보장된다고 파생시키지 않는다. 원문이 조건부이면 조건 식별자를 주장에 부착하고 그 조건을 벗어난 판은 unresolved로 남긴다. 규제 산업의 신뢰성 방법론을 근거로 구조와 과학 판단을 구분한 것이지 우리 연구가 FDA·NASA의 인증을 받았다는 의미는 아니다. 실제 프로젝트의 공식 risk acceptance 및 의도된 사용 분류: **not found**. 위 FDA/NASA 원문 URL 참조.

## 5. 소프트웨어 테스트·변경 검증: 스냅샷 검사와 업데이트 증명을 구별한다

[실측] Goran Petrović, Marko Ivanković, Gordon Fraser, René Just, Practical Mutation Testing at Scale: A View from Google (온라인 2021, IEEE Transactions on Software Engineering 48(10), 2022, 3900–3912). 변경 코드만 변이하고, 중복·비생산적 변이를 걸러내고, 과거 변이 성능을 사용해 선택하는 방법을 소개한다. 실증 환경은 24,000명 이상 개발자 및 1,000개 이상 프로젝트였으며 생성 변이 수를 대폭 줄였다고 보고한다. 전체 RDF 검증기에 대한 실험이 아니다. 출처: https://research.google/pubs/practical-mutation-testing-at-scale-a-view-from-google/ ; https://doi.org/10.1109/TSE.2021.3107634 .

Maik Betka, Stefan Wagner (2022), Journal of Software: Evolution and Process 34(11), e2450, 반도체 산업 Java 소프트웨어(11,000개 이상 unit tests)에서 일반 변이와 메서드 단위 extreme mutation의 정확성·실행/분석 비용을 비교했다. 빠른 변이가 놓치는 세밀한 오류가 있을 수 있으므로 큰 그래프를 몇 개의 coarse mutation으로만 시험하는 것은 적절하지 않다. 출처: https://doi.org/10.1002/smr.2450 ; https://elib.uni-stuttgart.de/bitstreams/ca5fa38f-c8ef-4fee-87e6-4ee748548995/download .

Davide Basile, Maurice H. ter Beek, Sami Lazreg, Maxime Cordy, Axel Legay (2022), Empirical Software Engineering 27, 160. timed automata를 사용하는 모델 기반 변이 테스트에서 동등 변이/포함 변이의 정적 판별과 자동차 산업 사례를 포함하는 실험을 연구했다. 같은 그래프의 직렬화 순서 변경 또는 동일 트리플 반복 등 의미가 바뀌지 않는 변이는 known violation 분모에서 제거하고 정상 불변성 대조로 옮기는 데 전이할 수 있다. 출처: https://doi.org/10.1007/s10664-022-10149-y .

[확립/연구] Shqiponja Ahmetaj, George Konstantinidis, Magdalena Ortiz, Paolo Pareti, Mantas Šimkus (2025), SHACL Validation Under Graph Updates, ISWC 2025, pp.140–157. 연구는 SHACL 기반 갱신이 유효한 그래프를 계속 유효하게 유지하는지 정적으로 검사하는 문제를 정식화하고, 갱신을 제약에 역으로 반영하여 만족가능성 문제로 환원한다. 특정 fragment의 복잡도 및 prototype의 예비 실험을 보고한다. 우리 전체 SHACL+임의 추론·삭제 조합에 대한 운영 보증은 아니다. https://doi.org/10.1007/978-3-032-09527-5_8 ; https://arxiv.org/abs/2508.00137 .

[제안] 스키마와 업데이트가 고정된 상태에서 아래의 두 종류 테스트를 분리한다.

$$ G'=(G\setminus \Delta^-)\cup \Delta^+,\quad \mathrm{Valid}_P(G)\land\mathrm{Valid}_P(G') $$
$$ \forall G:\mathrm{Valid}_P(G)\Rightarrow\mathrm{Valid}_{P'}(U(G)). $$

G,G'는 RDF 그래프, Δ−/Δ+는 제거/추가 트리플 집합, U는 업데이트 함수, P/P'는 이전/이후 계약. 첫 식은 특정 관찰 그래프에 대한 전후 상태 검사, 둘째 식은 모든 유효 입력의 보존을 주장하는 훨씬 강한 조건이다. 특정 테스트 통과를 둘째 식의 증명으로 기록하지 않는다.

차분 검증은 변경된 focus node만 검사하는 것으로 끝내면 안 된다. 증거 레코드 삭제가 역참조 주장들에 미치는 영향, 단위 사전 수정, 상위 클래스/관계 공리 수정, 전체 unique key·version DAG·역경로 조건의 영향을 dependency index로 추적한다. 다음 기준을 비교할 때 full run의 결과를 독립 gold라고 부르지 않는다(같은 shape 오류를 공유할 수 있음). 독립 fixture oracle과 full run을 함께 대조한다. schema/import/entailment 변경 시에는 영향 분석이 입증되지 않았다면 전체 재검증을 택한다. 근거: https://arxiv.org/abs/2508.00137 ; https://www.w3.org/TR/shacl/#targets ; https://research.google/pubs/practical-mutation-testing-at-scale-a-view-from-google/ .

## 6. W3C 기준선 및 생산 성능/적합성의 한계

[확립] W3C SHACL (Knublauch, Kontokostas 편집, Recommendation 2017-07-20)은 data graph의 값 노드·경로·타입·카디널리티 및 validation report의 규범 기준이다. 별도 전체 RDFS/OWL 추론은 필수가 아니며 요청한 entailment를 지원하지 않으면 실패로 처리한다. SHACL 자체가 정의하는 subclass 경로 동작은 추론 옵션 none에서도 고려해야 한다. SHACL 1.2 Core의 2026-11-26 공개 문서는 Working Draft이며 2026년 신규 inference rules 등도 아직 초안으로 분리한다. 초안 기능을 생산 규범으로 자동 승격하지 않는다. 출처: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/shacl/#shacl-rdfs ; https://www.w3.org/standards/history/shacl12-core/ ; https://www.w3.org/TR/2026/WD-shacl12-inference-rules-20260917/ .

필수 수식의 최소 재확인(기존 총람과 중복을 제한): focus node f, path p, graph G에 대하여 $V_p(f,G)=\{z:f\xrightarrow p z\}$, $n=|V_p|$. 서로 다른 RDF 값 노드 수(단위 개수)이며 경로 수나 serialization의 행 수가 아니다.

| 요구 | 표현 | 사용 조건 |
|---|---|---|
| 최소/최대 카디널리티 | $m\le n\le M$; sh:minCount, sh:maxCount | 정확히 하나는 m=M=1, 선택 최대 하나는 m=0,M=1 |
| datatype | 모든 z가 지정 datatype의 적합한 literal | 수치에 문자열을 대입하면 block |
| path | sequence, alternative, inverse 등으로 도달 값 집합 지정 | 원본 증거→문서 버전 또는 결정→결과 참조; path 종류를 gold에 기록 |
| 단위·참조 | sh:in, sh:class, sh:node 및 필요 시 별도 참조 레지스트리 검사 | 실제 대상이 존재하는지, 승인 사전에 있는지 확인 |
| 상태별 조건 | sh:or, sh:and, sh:xone 등 | 정상 optional 및 명시적 보류 상태 허용 |

출처: https://www.w3.org/TR/shacl/#MinCountConstraintComponent ; https://www.w3.org/TR/shacl/#MaxCountConstraintComponent ; https://www.w3.org/TR/shacl/#DatatypeConstraintComponent ; https://www.w3.org/TR/shacl/#property-paths ; https://www.w3.org/TR/shacl/#logical-components .

[실무] pySHACL 공식 저장소 https://github.com/rdflib/pyshacl 는 none/rdfs/owlrl/both 옵션 및 사전 ontology graph, meta_shacl, severity, abort_on_first 관련 옵션을 문서화한다. remote graph mode에서는 로컬 graph expansion에 필요한 RDFS/OWL inference 등의 기능이 제한된다. 원격 검사와 로컬 검사에서 같은 옵션이 지원된다고 가정하지 않는다. Raw와 semantic 검사에는 별도의 shapes/profile 및 target 계약을 사용한다. OWL-RL 전체가 OWL DL reasoner는 아니다. https://www.w3.org/TR/owl2-profiles/#OWL_2_RL ; https://github.com/rdflib/pyshacl .

[과거 적합성] W3C SHACL Test Suite and Implementation Report의 2018-09-24 갱신 pySHACL 결과 119/121(표의 반올림 99%). 두 가지 중요한 점은 이 결과가 과거 제출 보고서라는 것과, 분모가 승인된 시험 항목이라는 것이다. 동일 표 dotNetRDF 및 TopBraid의 당시 121/121도 실제 도메인 운영 데이터의 위반 recall 100%를 뜻하지 않는다. 표준 시험과 manifest: https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://github.com/w3c/data-shapes/tree/gh-pages/data-shapes-test-suite/tests . 2026 현재 설치하려는 정확한 pySHACL 버전에서 같은 테스트를 새로 수행한 독립 결과: **not found**.

[제안] 네 종류의 커버리지를 분리한다.

$$ C_{\rm exec}=N_{\rm executed}/N_{\rm required},\quad C_{\rm pass}=N_{\rm passed}/N_{\rm required},\quad C_{\rm target}=|F_{\rm seen}\cap F_{\rm required}|/|F_{\rm required}|,\quad C_{\rm rule}=|J_{\rm exercised}\cap J_{\rm required}|/|J_{\rm required}|. $$

Nrequired는 고정한 필수 시험 ID 수, Nexecuted는 실제 실행한 ID 수, Npassed는 보고서까지 정답과 일치한 ID 수; F는 manifest의 검증 대상, J는 제약 규칙 ID 집합. 모두 무차원 비율. 실행 실패·미지원은 pass로 계산하지 않는다. 분모 0이면 N/A로 둔다. 일반 조사에서 검토한 추론 성능 연구 외에 이번 조사에서 찾은 ICDD 공개 데이터는 링크 모양·규칙 표현·추론 생성 비용에 따라 결과가 달라지는 산업 증거다. 이들만으로 대규모 생산 그래프의 P/R, memory, p95 end-to-end latency를 예측하는 모델은 **not found**. 근거: https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://philhag.github.io/icdd-shacl-validation/ ; https://doi.org/10.1016/j.autcon.2023.105106 .

## 7. ML·통계: 구조 적합성에서 검색 성능으로 뛰어넘지 않는다

### 7.1 과학 문헌에서 조건부 근거와 열린 평가 집합

[실측] David Wadden, Kyle Lo, Bailey Kuehl, Arman Cohan, Iz Beltagy, Lucy Lu Wang, Hannaneh Hajishirzi (2022), SciFact-Open: Towards open-domain scientific claim verification, Findings of EMNLP 2022, 4719–4734. 약 50만 연구 초록에서 네 모델의 상위 결과를 pooling해 증거를 판정했다. 작은 문헌 집합에서 개발된 시스템이 open-domain 시험에서 최소 15 F1의 성능 하락을 보였다고 보고하며, 근거가 주장의 특수 조건에서만 성립하는 경우를 지적한다. 절대 F1/감소 폭은 그 논문의 corpus와 모델 조건에 한정된다. 출처: https://aclanthology.org/2022.findings-emnlp.347/ ; 데이터 https://github.com/dwadden/scifact-open .

[실측] Xinyu Zhang, Nandan Thakur, Odunayo Ogundepo, Ehsan Kamalloo, David Alfonso-Hermelo, Xiaoguang Li, Qun Liu, Mehdi Rezagholizadeh, Jimmy Lin (2023), MIRACL, Transactions of the Association for Computational Linguistics 11, 1114–1131. 18개 언어, 약 78k query, 726k 이상의 relevance judgment를 구축하고 해당 언어 원어민이 판정했다. MIRACL의 기본 과업은 동일 언어 질의-문서 검색이며 이를 곧바로 한→영 crosslingual 평가라고 부를 수 없다. https://aclanthology.org/2023.tacl-1.63/ .

Qiwei Peng, Robert Moro 등 (2025), SemEval-2025 Task 7, Proceedings of the 19th International Workshop on Semantic Evaluation, 2498–2511에서는 동일 언어와 교차 언어 claim retrieval을 별도 트랙으로 평가했다(52 test submissions). Alan Ramponi, Marco Rovera, Robert Moro, Sara Tonelli (2025), EMNLP 2025, 29057–29076에서는 47개 언어, 283개 언어 조합의 claim retrieval에 대한 negative sampling 및 reranking 접근을 비교했다. 교차 언어가 동일 언어 여러 개를 합친 것과 다른 과업이라는 결과가 중요한 전이 포인트다. 그 연구들의 과업은 주로 fact-checked claim 검색으로, 공장 공학의 과학적 증거 정확도는 별도 검증해야 한다. 출처: https://aclanthology.org/2025.semeval-1.323/ ; https://aclanthology.org/2025.emnlp-main.1480/ .

[제안] 독립 평가 데이터 계약은 두 개의 table/graph를 유지한다.

| 쌍 | 식별키 | 독립 gold의 값 | 누출 방지 |
|---|---|---|---|
| query–document | query ID/version, document ID/version, 언어 방향 | relevant, partially relevant, irrelevant, unjudged | 시스템 답변·랭킹 생성자가 자기 정답을 확정하지 않도록 blind 판정 |
| claim–evidence | claim ID/version, evidence ID/version, 원문 위치, 조건 ID | supports, refutes, partial/conditional, insufficient, unjudged | 모델의 근거 링크나 inference 결과를 그대로 gold로 복사하지 않음 |

같은 원문을 번역한 두 문서, 구 용어와 신 용어, 같은 결정의 여러 버전은 동일 분할 그룹으로 유지한다. 무작위 행 분할로 유사 자료가 train/test 양쪽에 중복되는 경우 별도 위험으로 다룬다. 질의 묶음은 ko→ko, en→en, ko→en, en→ko와 구 용어, 조건부 규칙, 측정 근거, 미해결 주장 유형별로 분리한다. 이것은 위 문헌으로부터 도출한 실험 설계 제안이지 MIRACL 자체가 이 모든 슬라이스를 제공한다는 뜻이 아니다.

구조상 존재하는 평가쌍이라도 평가자의 실질 판단은 다른 문제다. 판정이 없으면 unjudged로 유지한다. pooling으로 누락될 수 있는 관련 자료를 irrelevant로 고정하지 않는다. 후보 시스템의 pooled 결과 이외에 독립 검색자/표본도 포함하는 것을 제안한다. 근거: https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2025.semeval-1.323/ .

### 7.2 검증기 위반 P/R, 검색 평가, 오류율 신뢰 한계

[정의/제안] 독립 판정자가 사전에 고정한 위반 key 집합 V와 validator의 정규화된 보고서 집합 D에 대해,

$$ TP=|D\cap V|,\ FP=|D\setminus V|,\ FN=|V\setminus D|,$$
$$ P_v=\frac{TP}{TP+FP},\quad R_v=\frac{TP}{TP+FN},\quad F_1=\frac{2TP}{2TP+FP+FN}.$$

key는 (fixture ID, focus node, 정책 rule ID, 정규화 경로, 필요한 경우 value)로 정한다. 동일 규칙의 report 중복을 사전에 정한 방식으로 정규화하고 누락은 그대로 계산한다. 모든 TP/FP/FN의 단위는 위반 key 개수. 분모가 0이면 N/A; 정상 fixture 통과율은 별도로 계산한다. 식의 일반적 검색 지표 정의: Manning, Raghavan, Schütze (2008), Introduction to Information Retrieval, Cambridge University Press §8.3, https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; report 규범 https://www.w3.org/TR/shacl/#validation-report .

$$ \mathrm{FalseAcceptRate}=\frac{\#\text{known invalid graphs accepted}}{\#\text{known invalid graphs}},\qquad \mathrm{FalseBlockRate}=\frac{\#\text{known valid graphs blocked}}{\#\text{known valid graphs}}.$$

예를 들어 invalid graph 하나에 세 가지 위반을 넣고 한 위반만 보고해도 graph-level block은 성공하지만 violation recall은 1/3이다. 각 지표를 병렬로 보아야 한다.

검색 평가에서는 $R@k=|L_k(q)\cap J_q^+|/|J_q^+|$를 판정된 관련 문서 집합에 대한 recall로 기록한다. Lk는 상위 k개의 서로 다른 문서 버전 집합, Jq+는 독립적으로 확인된 관련 문서 집합, k와 집합 크기는 문서 수. pooling의 미판정 결과가 있으면 이 값은 전체 인터넷의 true recall이 아니라 known-gold recall이다. 상위 k의 미판정 비율 $|L_k\setminus J_q|/|L_k|$를 함께 기록한다. claim–evidence 판정의 conditional/insufficient/refutes별 confusion matrix를 별도로 만들며 구조 위반 P/R과 합산하지 않는다. 출처: https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2023.tacl-1.63/ .

[수학적 결과, 가정 명시] 독립·동일 분포 Bernoulli 오류 시험 N회에서 실패 0회의 확률은 $(1-p)^N$이다. 이를 α와 같게 두면 오류 확률 p의 단측 exact binomial 1−α 신뢰상한은

$$ p_U=1-\alpha^{1/N}. $$

α=0.05의 산술 예: N=30일 때 약 9.50%, N=100일 때 2.95%, N=300일 때 0.994%. N은 독립 오류 시험 단위 수이고 p는 무차원 오류 확률. 1% 미만 상한을 얻으려면 $N>\ln(0.05)/\ln(0.99)$, 즉 최소 299개의 독립 시험에서 실패 0회라는 계산이 나온다. 이는 W3C 시험에 대한 오류율 추정이 아니다. 의도적으로 고른 mutation fixture, 동일 원본의 여러 변이, 연속 시드 자료는 일반적으로 그 독립 동일분포 조건을 만족한다고 가정할 수 없다. 따라서 유한 계약 표본의 무오류 결과는 그 표본에만 정확하며 모집단 신뢰한계는 별도 무작위 시험에서만 계산한다. 수학적 유도와 참고: https://harvard-edge.github.io/cs249r_book_dev/vol4/backmatter/appendix_ml.html .

[연구] Angelopoulos, Bates, Fisch, Lei, Schuster (2024), Conformal Risk Control, ICLR 2024, 단조 손실의 기대 위험을 통제하는 방법을 제시하고 false negative rate 등의 예시를 보인다. 이를 적용할 경우 독립 calibration/test와 손실 정의 및 교환가능성 등 해당 정리의 조건을 검증해야 한다. 검색 보류/사람 검토의 threshold 설정에만 후보로 고려하며, 필수 cardinality 위반을 허용하는 위험 보정 도구로 쓰지 않는다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html . 우리 한영 공장 연구 코퍼스에 대한 CRC의 실측 유효성: **not found**.

## 8. 변이 시험: 결측 사유, 정상 환산, 링크 고아 및 target 도피

아래는 인접 분야에서 가져온 Must Support, FHIR absent reason, 동등 변이 제외, 변경 의존성 검사 관행을 반영한 추가 fixture다. 일반 보고서의 변이를 그대로 복사하지 않는다. 예시 namespace와 단위 IRI는 실제 QUDT 식별자가 아닌 로컬 fixture 값이다.

~~~turtle
@prefix ex: <https://example.org/x055a/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:m a ex:Measurement ;
  ex:status ex:Measured ;
  ex:value "30"^^xsd:decimal ;
  ex:unit ex:Second ;
  ex:evidence ex:e ;
  ex:schema ex:v1 .
ex:e a ex:Evidence ;
  ex:source <https://example.org/source> .
~~~

프로파일: ex:m은 manifest에 존재한다. status는 정확히 하나. Measured이면 decimal value 정확히 하나, time-unit 정확히 하나(Second/Minute), Evidence 링크 최소 하나 및 Evidence/source 실재. Unresolved로 기록하면 value·unit을 비우고 absentReason을 정확히 하나 요구하는 예시 정책. note는 0..1 등 선택 정책을 정할 수 있지만 이 fixture는 추가 ko note의 허용만 검사한다. schema v1 및 source의 실제 URL 검증 등은 전체 응용 계약에서 추가한다. Core 예시 제약(아래는 Measured 전용 property shapes의 부분 명세이며 전체 validator가 아님):

~~~turtle
@prefix ex: <https://example.org/x055a/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:MeasuredShape a sh:NodeShape ;
  sh:property ex:ValueRule, ex:UnitRule, ex:EvidenceRule .
ex:ValueRule a sh:PropertyShape ;
  sh:path ex:value ; sh:minCount 1 ; sh:maxCount 1 ;
  sh:datatype xsd:decimal .
ex:UnitRule a sh:PropertyShape ;
  sh:path ex:unit ; sh:minCount 1 ; sh:maxCount 1 ;
  sh:in (ex:Second ex:Minute) .
ex:EvidenceRule a sh:PropertyShape ;
  sh:path ex:evidence ; sh:minCount 1 ;
  sh:nodeKind sh:IRI ; sh:class ex:Evidence ;
  sh:node ex:EvidenceRecordShape .
ex:EvidenceRecordShape a sh:NodeShape ;
  sh:property [ sh:path ex:source ; sh:minCount 1 ; sh:nodeKind sh:IRI ] .
~~~

상태별 target 및 manifest ID coverage는 외부 harness 또는 상위 shape의 조건으로 보완한다. ex:MeasuredShape 자체에 target이 없으므로 위 예시만 실행하면 아무 노드를 검증하지 않을 수 있다. 이것을 의도적으로 완전한 shape graph로 제시하지 않는다. 실제 완전한 구현은 기존 X055 기본 fixture와 결합하여 실행해야 한다. 출처: https://www.w3.org/TR/shacl/#targets ; https://www.w3.org/TR/shacl/#core-components ; https://www.hl7.org/fhir/R5/observation-definitions.html .

| ID | 원본 대비 변화 | 기대 위반 key | 기대 출판 |
|---|---|---|---|
| B0 | 변경 없음, 영어/한국어 메모 없어도 됨 | ∅ | PASS |
| U1 | Second→Kilogram | unit | BLOCK |
| U2 | 30 Second→0.5 Minute | ∅ | PASS (동등 물리량) |
| O1 | evidence→ex:ghost (대상 없음) | evidence | BLOCK |
| O2 | 증거 레코드의 source 삭제 | source | BLOCK |
| C1 | 값 31 decimal 추가 | value_count | BLOCK |
| C2 | status Unresolved 추가 | status | BLOCK |
| D1 | decimal 대신 문자열 "30" | value_type | BLOCK |
| N1 | ko note 추가 | ∅ | PASS |
| N2 | status Unresolved로 전환, value/unit/link 제거, NotMeasured 사유 추가 | ∅ | PASS |
| N3 | N2와 동일하되 사유 없음 | absent_reason | BLOCK |
| T1 | Measurement rdf:type 삭제, manifest에는 여전히 m | target | BLOCK |

실행 결과(이번 조사): 컨테이너에서 RDFLib Graph를 사용하여 기본 트리플 집합을 만들고 위 12개 delta를 실제로 적용했다. SHACL과 독립인 간단한 Python set/cardinality/type/참조 oracle에서 고정 기대 key와 12/12 일치, 정상 4/4 빈 위반 집합, 불량 8/8의 예정 위반 key 검출을 확인했다. 이는 oracle의 fixture self-check이며 pySHACL을 시험한 결과가 아니다. oracle은 이 고정 fixture의 좁은 규칙만 확인하고 전체 SHACL 의미나 모든 optional·absence 오류를 보장하지 않는다. 아래 핵심 재현 코드는 위 시험의 논리와 동일하다.

~~~python
from rdflib import Graph, Namespace, RDF, XSD, Literal, URIRef
from decimal import Decimal

E = Namespace("https://example.org/x055a/")
m, e = E.m, E.e
val = (m, E.value, Literal(Decimal("30")))
unit = (m, E.unit, E.Second)
src = (e, E.source, URIRef("https://example.org/source"))
stat = (m, E.status, E.Measured)
link = (m, E.evidence, e)
base = {(m, RDF.type, E.Measurement), stat, val, unit, link,
        (e, RDF.type, E.Evidence), src, (m, E.schema, E.v1)}
cases = [
 ("B0", set(), set(), set()),
 ("U1", {unit}, {(m,E.unit,E.Kilogram)}, {"unit"}),
 ("U2", {unit,val}, {(m,E.unit,E.Minute),
   (m,E.value,Literal(Decimal("0.5")))}, set()),
 ("O1", {link}, {(m,E.evidence,E.ghost)}, {"evidence"}),
 ("O2", {src}, set(), {"source"}),
 ("C1", set(), {(m,E.value,Literal(Decimal("31")))}, {"value_count"}),
 ("C2", set(), {(m,E.status,E.Unresolved)}, {"status"}),
 ("D1", {val}, {(m,E.value,Literal("30"))}, {"value_type"}),
 ("N1", set(), {(m,E.note,Literal("메모",lang="ko"))}, set()),
 ("N2", {stat,val,unit,link}, {(m,E.status,E.Unresolved),
   (m,E.absentReason,E.NotMeasured)}, set()),
 ("N3", {stat,val,unit,link}, {(m,E.status,E.Unresolved)}, {"absent_reason"}),
 ("T1", {(m,RDF.type,E.Measurement)}, set(), {"target"}),
]
def oracle(g):
    bad = set()
    v = lambda s,p: set(g.objects(s,p))
    status = v(m,E.status)
    if (m,RDF.type,E.Measurement) not in g: bad.add("target")
    if len(status)!=1 or not status <= {E.Measured,E.Unresolved}:
        bad.add("status")
    if E.Measured in status:
        if len(v(m,E.value))!=1: bad.add("value_count")
        if any(not isinstance(x,Literal) or x.datatype!=XSD.decimal
               or x.ill_typed for x in v(m,E.value)):
            bad.add("value_type")
        if len(v(m,E.unit))!=1 or not v(m,E.unit)<={E.Second,E.Minute}:
            bad.add("unit")
        links = v(m,E.evidence)
        if not links or any((x,RDF.type,E.Evidence) not in g for x in links):
            bad.add("evidence")
        if any((x,RDF.type,E.Evidence) in g and not v(x,E.source)
               for x in links): bad.add("source")
    elif status=={E.Unresolved} and len(v(m,E.absentReason))!=1:
        bad.add("absent_reason")
    return bad

for cid, rm, add, gold in cases:
    assert rm <= base
    g = Graph()
    for t in (base-rm)|add: g.add(t)
    assert oracle(g)==gold, cid
    # Separate candidate phase: validate same g with COMPLETE pinned profiles;
    # normalize its report into independent gold keys and compare.
    # Never treat oracle output as a candidate validator result.
~~~

로컬 환경에는 pyshacl 및 owlrl 모듈이 없었다. pySHACL 설치를 별도 /tmp target에 시도했으나 설치 인덱스에서 distribution을 찾지 못했다. 실제 pySHACL mutation 시험 및 추론 모드별 latency/P/R은 **not found (미실행)**. 따라서 현재 pySHACL을 합격으로 판정하지 않는다. 재현 API: https://github.com/rdflib/pyshacl ; 표준 fixture: https://w3c.github.io/data-shapes/data-shapes-test-suite/ .

추가 필수 시험(계획이며 이번 미실행): (i) minCount 2와 maxCount 1을 같은 target/path의 conjunctive shape로 생성하여 schema gate에서 검출, (ii) RDFS range로 잘못된 참조가 유형을 얻는 경우 raw에서 block, (iii) owl:sameAs의 두 출판 버전 동일화는 원본 identity 계약으로 block, (iv) 원본에 없는 증거가 승인된 dependency에만 존재하면 합법적 cross-graph 링크로 pass, (v) 잘못된 unit·orphan·두 value를 한 번에 주입하여 세 위반 key 모두 발견, (vi) 시간 제한·unsupported entailment가 성공으로 잘못 처리되지 않는지 확인, (vii) 이전 버전 term alias 변경과 평가쌍의 조건부 근거 변경 시 독립 판정 버전과 참조를 보존. 출처: https://www.w3.org/TR/shacl/ ; https://arxiv.org/abs/2508.00137 ; https://www.hl7.org/fhir/R5/validation.html ; https://aclanthology.org/2022.findings-emnlp.347/ .

## 9. 도입 순서 및 기각 규칙

[제안] 실질적인 정책을 다음처럼 구분한다.

| 단계 | 반드시 통과해야 할 항목 | 별도 기록/보류 |
|---|---|---|
| G0 계약 확보 | 고정 스키마와 의존성, manifest, validator profile | 불명 버전이면 quarantine |
| G1 원본 검사 | 명시적 ID·값·단위·상태·버전·실제 원본 링크 | 증거 미확인 상태를 사실 오류로 확정하지 않음 |
| G2 의미 검사 | 승인 entailment 및 파생 관계 규칙, 원본/파생 결과 구분 | 전체 OWL 세계의 완전성은 주장하지 않음 |
| G3 변경·업무 검사 | 참조 무결성, 변경 영향, 버전 DAG, 판정 조건, 완전한 대상 coverage | 차분이 입증되지 않은 경우 full revalidation |
| G4 실험/골드 | 독립적으로 정의한 invalid+valid fixture, 규칙별 위반 P/R, 두 평가쌍의 판정 provenance | 모델 제안은 gold 승격 전 보류 |
| G5 publication | 모든 hard gate 통과, 원자적 snapshot 승격 및 보고서 저장 | soft quality 점수와 불확실한 주장 자체는 별도 |

validator 합격 조건(프로젝트 계약, 산업 평균 아님): 필수 W3C/도메인 fixture 실행률 및 합격률 1, known invalid 위반 key FN=0, 정상 및 invalid의 불필요한 위반 key FP=0, known valid false block=0, known invalid false accept=0, 대상 누락=0, error/timeout/unsupported=0. P/R의 정의 가능한 필수 집합에 대해 각각 1. 단일 block verdict로 전체 위반 검출을 대체하지 않는다. 동등 변이 및 정상 optional을 별도 대조로 포함한다. 작은 정적 시험 통과를 생산 SLA나 모든 future graph의 무결점 보장으로 바꾸지 않는다.

차분 검증 및 추론 캐시는 semantic equivalence와 독립 gold 대조를 통과한 뒤에만 성능 비교 대상이 된다. 운영 performance SLA, 실제 품질 위험과 임계값은 사용자 결정이 필요하다. 본 보고서는 임의의 SLA 초 단위 값을 고정하지 않았다. 출처: https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://research.google/pubs/practical-mutation-testing-at-scale-a-view-from-google/ ; https://arxiv.org/abs/2508.00137 ; https://doi.org/10.1016/j.autcon.2023.105106 ; https://standards.nasa.gov/node/263 .

## 10. 최근 동향의 확립·실무·논쟁 정리와 조사 한계

| 사항 | 판정 | 출처 |
|---|---|---|
| FHIR R5 mustSupport≠minCount, 상태별 누락 표현 | 규범/실무 | https://www.hl7.org/fhir/R5/profiling.html ; https://www.hl7.org/fhir/R5/observation-definitions.html |
| ICDD 직접 관계 파생·검사 비용 비교 | 제한된 산업 실측 | https://doi.org/10.1016/j.autcon.2023.105106 |
| 2024 IDS 인수 계약·2026 ODCS 공개 기능 | 산업 표준/실무 | https://www.buildingsmart.org/standards/bsi-standards/information-delivery-specification-ids/ ; https://bitol.io/odcs/ |
| 2021–2022 변경 중심 변이 시험 및 동등 변이 처리 | 산업 실측/연구 | https://doi.org/10.1109/TSE.2021.3107634 ; https://doi.org/10.1007/s10664-022-10149-y |
| 2025 graph update의 정적 검증 | 이론+prototype, 일반 운영 성능 미확립 | https://arxiv.org/abs/2508.00137 |
| 2025–2026 SHACL 1.2 | Working Draft, 생산 호환성 미확립 | https://www.w3.org/standards/history/shacl12-core/ |
| 2022–2025 큰 corpus/교차 언어의 독립 평가 | 제한된 실측, 공학 도메인 전이 미확립 | https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2025.emnlp-main.1480/ |
| 이 프로젝트 운영 그래프에서 동일한 정확성·속도 개선 | not found | 운영 데이터·고정 validator benchmark 필요 |
| 모든 추론 모드의 독립 production violation P/R 및 최신 pySHACL conformance | not found | W3C는 역사적 시험 결과, 로컬 실행 미완료 |
| 정적 검사로 과학적 진실·물리 신뢰성·조건부 주장 모두 확정 | not found | FDA/NASA의 의도된 사용과 독립 실험을 별도로 검토 |
| 구체적 경제 손실 함수, 승인 guard band, 운영 목표 오류율 | not found | 사용자 계약·측정 자료 필요 |

방법상 한계: 건설 원문은 TU/e 저장소의 출판 PDF 텍스트와 공개 재현 패키지 목록을 확인했으며 web screenshot은 cache miss로 실패했다. Elsevier 직접 열람 403, 일부 공식 페이지(ODCS/buildingSMART/Eurachem/Gurobi) 열기에서 cache miss 또는 429가 있어 해당 공식 검색 결과·동일 프로젝트 문서 및 공개 논문으로 확인한 범위까지만 사용했다. 논문 초록/공식 설명에 없는 세부 수치와 벤치마크는 not found 처리했다. 이번 조사는 운영 저장소의 실제 ontology·shape 구현이나 사용자 평가 데이터에 대한 전수 감사가 아니다. 12개 예제 변이만 독립 fixture oracle로 실제 시험했고 pySHACL을 실행하지 못했다. 직접 커밋 대상 외 코드 변경을 하지 않는다.

## 11. 이 시각으로 우리 사례에서 바뀌는 것 → 근거 URL

| 변경 권고 | 핵심 이유 및 전이 한계 | 근거 원문 URL |
|---|---|---|
| A01. 필수 존재 / 지원 의무 / 미해결 상태를 구분한 프로파일 | 전체 세계를 닫지 말고 교환 계약만 닫기 | https://www.hl7.org/fhir/R5/validation.html ; https://www.hl7.org/fhir/R5/profiling.html ; https://www.hl7.org/fhir/R5/observation-definitions.html |
| A02. ingest 당시 TBox/RBox/ABox/shape/의존·단위·용어 계약 고정 | 버전 변화의 호환성, 생산자-소비자 계약 | https://bitol.io/odcs/ ; https://www.tensorflow.org/tfx/data_validation/get_started ; https://www.w3.org/TR/owl2-syntax/ |
| A03. 원본 링크와 파생 직접 관계를 분리, 고아 링크의 명시적 검사 | 건설 문서 패키지와 유사, 자동 보충으로 오류 은폐 금지 | https://doi.org/10.1016/j.autcon.2023.105106 ; https://philhag.github.io/icdd-shacl-validation/ |
| A04. 추론 시간 포함 end-to-end 비용 및 동등 위반 집합으로 최적화 판정 | 검증 호출만 빠른 결과는 채택 근거 아님 | https://research.tue.nl/files/317339893/1-s2.0-S0926580523003667-main.pdf |
| A05. 필수 제약과 soft 점수 분리, 상태 조건 및 수치 tolerance 명시 | 최적화가 계약 위반을 상쇄하지 않게 함 | https://docs.gurobi.com/projects/optimizer/en/current/concepts/modeling/constraints.html ; https://www.w3.org/TR/shacl/ |
| A06. 단위 차원/변환을 검사하고 불확실성·사용 목적·판정 계약을 별도 기록 | 구조 적합성≠측정 정확도≠모델 신뢰성 | https://eurachem.org/index.php/publications/guides/uncertcompliance ; https://doi.org/10.21014/actaimeko.v12i2.1468 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 |
| A07. 변경 후 역의존성까지 검사, 정적 보존 증명과 회귀 분리 | 일반적인 차분 검사 완전성 보증 없음 | https://doi.org/10.1007/978-3-032-09527-5_8 ; https://arxiv.org/abs/2508.00137 |
| A08. query–document와 claim–evidence 독립 gold, 한영 방향/조건/버전 슬라이스 | 작은 corpus·단일 언어의 과대 일반화 방지 | https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2025.semeval-1.323/ ; https://aclanthology.org/2025.emnlp-main.1480/ |
| A09. 위반 key별 P/R, target coverage, 정상 대조, W3C 시험 고정 | 규범 적합성과 생산 오류율 분리; 1.2 초안은 별도 | https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://github.com/rdflib/pyshacl ; https://www.w3.org/standards/history/shacl12-core/ |
| A10. 필수 단위·고아·카디널리티 변이 누락 또는 정상 optional 차단 시 기각 | 동등 변이는 정상 대조, 실제 validator 실행 전 합격 불가 | https://doi.org/10.1109/TSE.2021.3107634 ; https://doi.org/10.1002/smr.2450 ; https://doi.org/10.1007/s10664-022-10149-y ; https://www.hl7.org/fhir/R5/observation-definitions.html |
| A11. ML confidence/위험 보정은 검색 보류에만 활용 | 필수 무결성을 확률적 허용으로 약화시키지 않음 | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://www.w3.org/TR/shacl/ |
