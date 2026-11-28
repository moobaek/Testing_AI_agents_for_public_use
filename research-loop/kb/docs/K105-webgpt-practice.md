---
id: K105-webgpt-practice
question_id: K105
domain: knowledge-retrieval
source: webgpt-practice
title: 옛 용어의 단방향 검색 확장이 정밀도에 미치는 영향
origin: platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md — 한쪽 방향 동의어 표의 허용 표기 제외 결정
---
# K105 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K105 — 기술 문헌의 비대칭 동의어 확장: 표준, 제품 구현, 운영 사례 및 현장 판정 계약

- 조사 기준일: 2026-11-29
- 관점: 현장 실무 · 표준 · 벤더. 검색 알고리즘 일반론이나 기존 학술 문헌의 재조사가 목적이 아니다.
- 선행 조사: master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K105/webgpt.md (확인한 blob SHA f36b86ebd7b1365cc44d442a0dd183aa7c8b2a70). 기존 보고서의 SKOS, SNOMED CT, MeSH, HGNC, Elasticsearch, TREC Genomics, UQV100, SciFact 및 통계 번역 모델 설명은 되풀이하지 않는다. 이 보고서에서는 ISO/NISO 용어 관리, ISO/IEC 실제 표준 작성 규칙, SEMI/ISA, NASA/USPTO, Microsoft 제품 명칭 변경, Coveo/Azure/Algolia/OpenSearch, 기업 EDMS 실증, TREC-COVID와 기술 특허 자료를 우선한다.
- 방법: 일반 웹 검색, 표준기관의 공개 서지·목차, 벤더 문서, 실제 용어 전환 지침, 기업 사례 원문 표, 공개 평가자료 안내 및 일부 정답 파일 확인. Deep Research 미사용. 유료 표준 조문 전체를 열람한 것은 아니다. PDF 일부는 텍스트를 확인했으나 화면 캡처가 실패하여 도표의 시각적 재대조에는 한계가 있다.
- 판정 기호: **[확립]** 공개 표준에 명시되거나 확인 가능한 규칙·정의·수학적 결과. **[관행]** 기관 또는 제품에서 시행하는 방식. **[사례]** 특정 현장·자료의 결과로 일반화 제한. **[미검증]** 주장이나 전이 효과가 검증되지 않음. **[제안]** 본 도서관을 위한 설계·실험·판정 규칙; 외부 표준 요구사항이 아님. **not found** 이번 조사에서 요구된 형태의 근거를 확보하지 못함(부존재 증명 아님).
- 가정: 내부 문헌은 한영 병기, 원문 버전, 결정 그래프, 계측/추정 구분을 유지할 수 있으며, 현재 검색기와 동일한 문헌·권한·색인 조건을 비교할 수 있다. 실제 내부 검색 로그, 정답지, 코퍼스 전체를 제공받지 않았으므로 내부 성능은 미측정이다. 아래의 소형 사례는 재현용 가상 문서로 독립 인적 판정이 아니다.

## 0. 실무 결론

**현장에서는 동의어라는 하나의 관계에 모든 표기를 넣기보다, 권장 용어·허용 용어·특정 의미에서 폐기된 용어·이름 변경·복수 의미·검색 시 치환과 확장을 구별한다.** ISO/IEC의 NISO STS 코딩 지침은 용어의 권장/허용/폐기 상태를 표시하며, Microsoft는 Azure AD 명칭 변경 시 예외와 이전 자료의 처리 방법을 따로 지정한다. Coveo는 양방향 동의어, 단방향 확장, 원질의를 제거하는 치환을 별개 동작으로 제공한다. 이들은 비대칭 제어의 실무 근거이지만 방향별 정밀도·재현율 개선의 보편적 실증은 아니다.

출처: ISO/IEC, Guidelines for coding ISO and IEC standards in NISO STS, ed. 2.1, 2025, https://www.iso.org/files/live/sites/isoorg/files/developing_standards/docs/en/Guidelines%20for%20coding%20ed.2.1.pdf ; Microsoft, How to rename Azure AD, https://learn.microsoft.com/en-us/entra/fundamentals/how-to-rename-azure-ad ; Coveo, Query pipeline thesaurus, https://docs.coveo.com/en/1442/ ; https://docs.coveo.com/en/3405 .

| 실무 질문 | 이번 관점에서의 결론 |
|---|---|
| 표준 용어로 통일하면 검색 문제도 끝나는가? | 아니다. 문서 원문, 개념의 적용 범위, 이전 문서, 질의 확장 동작이 다른 관리 대상이다. |
| 구용어→정식 용어 | 원질의 보존형 단방향 확장을 우선 검증하되, 다의적 원용어 자체의 오탐도 막아야 한다. |
| 정식→구용어 | 과거 근거가 검색 대상이면 필요하다. 특정 의미·제품·문서 버전으로 제한하는 편이 합리적인 후보이다. |
| 폐기 용어 | 모든 사용 맥락에서 폐기된 것인지 특정 의미에서만 폐기된 것인지 구별한다. |
| 벤더 문서의 수치 | 엔진 제한·검색 업무의 관측 결과·회수 품질을 분리한다. 용량 제한을 성능 보장으로 바꾸어 읽지 않는다. |
| 검증 | 양방향 단순 동의어, 단방향, 치환, 양방향 문맥 제한을 모두 비교한다. 문헌 관련성 정답지와 주장–근거 정답지를 분리한다. |
| 이 도서관의 실제 개선량 | not found. 실제 독립 보류 평가가 필요하다. |

위 표의 정책은 제안이다. 근거: https://www.niso.org/standards-committees/iso-25964 ; https://docs.coveo.com/en/1442/ ; https://learn.microsoft.com/en-us/azure/search/search-synonyms ; https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators .

## 1. (a) 현장에서 결정하는 것과 관측 단위

### 1.1 용어 등록, 기술 문서 표현, 검색 실행은 서로 다른 계약

[확립] ISO 704:2022의 범위는 용어 작업의 기본 원리와 방법이며, 대상·개념·정의·명칭의 연결을 다룬다. ISO 10241-1:2011은 표준에 포함되는 용어 항목의 일반 요구사항과 표현 예시를 다룬다. ISO 30042:2019(TBX)는 용어 데이터 교환의 메타모델과 데이터 범주를 다룬다. 이 표준들의 범위를 검색 엔진의 순위 함수나 정밀도 보증으로 해석할 수 없다. 공개 서지·초록에 기초한 판단이며 유료 본문 조항의 세부 강제성을 추정하지 않는다.

출처: ISO, ISO 704:2022, https://www.iso.org/standard/79077.html ; ISO 10241-1:2011, https://www.iso.org/standard/40362.html?browse=ics ; ISO 30042:2019, https://www.iso.org/standard/62510.html .

[제안] 용어 관리 화면에는 아래 세 층을 별도로 둔다.

1. **용어 사실:** 어떤 용어가 어느 개념의 권장 표기인지, 어느 시점/의미에서 허용·폐기됐는지, 언어와 근거가 무엇인지.
2. **색인 사실:** 어떤 문서 버전의 어느 구간에 실제 표기가 있었는지, 개념 태그는 누가 어느 근거로 추가했는지.
3. **검색 정책:** 사용자가 특정 표현을 썼을 때 원표기를 보존할지, 어느 후보를 추가할지, 언제 치환할지, 후보를 별도 표시할지.

세 층을 분리하는 실무 선례: ISO 704 및 ISO/IEC 코딩 지침과 Coveo 검색 규칙. https://www.iso.org/standard/79077.html ; https://www.iso.org/files/live/sites/isoorg/files/developing_standards/docs/en/Guidelines%20for%20coding%20ed.2.1.pdf ; https://docs.coveo.com/en/1442/ .

### 1.2 관측 단위와 결정 시점

| 관측 단위 | 실제 기록할 값(제안) | 분모/단위 | 그 시점에 사용 가능한 정보 |
|---|---|---|---|
| 용어 항목 | concept_id, 표기, 언어, preferred/admitted/deprecated, definition, sense, 출처, 유효 기간 | 항목 수(건); 개념별/언어별 | 승인된 사전 버전, 표준/벤더 가이드 원문 |
| 방향별 검색 규칙 | from, to, mode, guard, intent, approval, rule_id | 방향 규칙 수(건) | 해당 검색 시각까지 승인된 규칙 |
| 문서 구간 | doc_id, version, span_id, observed_label, concept_tag, tag_origin | 문서 및 구간 수(건) | 원문, 문서 날짜, 권한, 사전 버전 |
| 정보 요구와 질의 | need_id, qid, old/canonical, ko/en, as_of, intent | 질의 수(건), 정보 요구 수(건) 별도 | 질의에 실제 나타난 문맥, 사용자가 지정한 범위 |
| 질의–문서 | qid, doc_id@version, relevant/irrelevant/unjudged | 판단한 쌍 수(건) | 평가자가 원문과 정보 요구를 보고 판정; 검색 점수 미사용 |
| 주장–근거 | claim@version, source@version, span, stance, conditions | 판단한 쌍 수(건) | 주장과 원문 계측/규칙/반례; 검색 점수 미사용 |
| 운영 로그 | 원질의, 확장 결과, 규칙 버전, 결과수, 지연, 클릭, 재검색 | 검색 요청 수(건), 지연(ms) | 동작 당시 입력과 정책만 기록 |

관측 단위는 이 보고서의 제안이다. 검색의 질의 집합·구성·판정 자료를 분리하는 벤더 구현: OpenSearch Search Relevance Workbench, https://docs.opensearch.org/latest/search-plugins/search-relevance/using-search-relevance-workbench/ ; 문서 검색과 답변 평가의 분리: Microsoft Foundry RAG evaluators, https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators .

질의 실행 시각 T와 질문이 참조하는 기준일 τ를 분리한다. T에 조회할 권한이 있는 문서·사전만 쓴다. τ 당시의 결정을 재현하는 질문이라면 유효기간을 τ에 맞춘다. 과거의 기술 근거를 오늘 찾는 회고 검색이라면 현재의 용어 사전을 쓰되 원문과 당시 조건을 보존한다. 이 두 모드는 다른 정보 요구다. 평가 정답지, 미래 결정, 사람이 나중에 확인한 정식 명칭을 실행 시점에 미리 제공하지 않는다.

### 1.3 확장과 치환의 운영 정의

[제안] 질의의 핵심 표기를 t, 후보 표기를 u, 문맥을 x, 정책 버전을 v, 검색 의도를 m으로 놓는다.

$$
a(t,u,x,v,m)\in\{0,1\},\quad g(u,d,x,v,m)\in\{0,1\}.
$$

a는 후보 확장을 허용하는지, g는 해당 후보가 문서 d의 적용 범위/구간에 맞는지 여부다. 둘 다 무차원 이진값이다. 검색에서 t와 u의 문자열·구문 일치 여부를 각각 M_t(d), M_u(d)로 정의하면 원질의 보존형 확장은

$$
H_{\mathrm{expand}}(q,d)=M_t(d)\lor[a(t,u,x,v,m)\land M_u(d)\land g(u,d,x,v,m)].
$$

원질의를 제거하는 치환은

$$
H_{\mathrm{replace}}(q,d)=M_u(d)\land g(u,d,x,v,m).
$$

여기에 공통의 질의 의도 제약 B(q,d)와 ACL 및 시간 범위 제약 F(q,d)를 논리곱으로 적용한다. 순위 점수는 이 집합 정의와 별도다. 원문 보존이 기본이어도 M_t 자체가 다의적이면 B 또는 별도의 원표기 문맥 검사로 오탐을 줄여야 한다. 위 정의는 Coveo가 구분하는 확장과 치환을 제품 중립적으로 명세한 것이다. Coveo 문서: https://docs.coveo.com/en/1442/ ; https://docs.coveo.com/en/3405 .

비대칭 여부는 동일 정보 요구와 범위에서 a(t,u,...)와 a(u,t,...)가 다르거나, 적용하는 g 및 가중치가 방향별로 다를 때 성립한다. 의미의 동일성과 검색 동작의 대칭성은 별개다.

## 2. (b) 표준의 실제 범위와 적용 방식

### 2.1 용어 표준과 실무 산출물

| 기관·판 | 공개적으로 확인한 범위 | 본 도서관에 적용 | 출처 URL |
|---|---|---|---|
| ISO 25964-1:2011 | 정보 검색을 위한 시소러스, 용어/개념 및 관계, 개발·유지 | 용어 담당자가 개념 단위로 검토하고 시소러스 구조를 내보냄 | https://www.iso.org/standard/53657.html |
| ISO 25964-2:2013 | 시소러스와 다른 어휘의 상호운용성 | 공장별/언어별 사전 사이의 정확·부정확·부분 대응을 구분 | https://www.iso.org/standard/53658.html |
| NISO ISO 25964 지원 페이지 | Part 1 목차에 동등 관계, Part 2에 정확/부정확/부분 매핑 및 검색에 활용하는 장이 있음; 교환 스키마 공개 | 직접적인 검색 규칙과 외부 어휘 매핑을 별도 관리 | https://www.niso.org/standards-committees/iso-25964 ; https://www.niso.org/schemas/iso25964 |
| ISO 704:2022 | 개념·정의·명칭을 포함하는 용어 작업 | 한국어/영어 명칭과 정의를 분리 | https://www.iso.org/standard/79077.html |
| ISO 10241-1:2011 | 표준의 용어 항목 작성 | 정의 출처, 대상 표준의 판, 언어 기록 | https://www.iso.org/standard/40362.html?browse=ics |
| ISO 30042:2019 | TBX 용어 데이터 교환 | 번역 용어집 가져오기/내보내기 시 데이터 범주와 개념 키를 보존 | https://www.iso.org/standard/62510.html |
| ANSI/NISO Z39.19-2005 (R2010) | 단일 언어 통제 어휘의 구축, 형식, 시험, 유지·관리 | 사전 편집과 품질 검사 업무의 기준 참고 | https://www.niso.org/publications/ansiniso-z3919-2005-r2010 |
| SEMI 표준 개발 자료 | 약어·두문자어·정의·기호의 취합 자료 및 스타일 매뉴얼 제공 | 반도체 분야 약어 승인 시 SEMI 정의와 판을 확인 | https://www.semi.org/en/products-services/standards/developing-technical-standards |
| ISA-95 / IEC 62264 계열 | 기업 시스템과 제조 제어의 통합 용어와 모델 | 공장 계층·공정·업무 명칭의 개념 범위 검토 | https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard |
| TTA 정보통신용어사전 | 한영 용어 검색 및 검색 방식 선택 제공 | IT/데이터 관리 용어 후보 탐색; 실제 산업 공정 의미와 대조 | https://terms.tta.or.kr/main.do |

2026-11-29 확인 시 ISO 25964-1의 차기 판은 공개 서지상 출판 진행 상태로 표시된 자료가 있으므로, 이 보고서는 2011년 판과 공개 NISO 안내에 근거한다. 출판 예정인 판을 이미 효력이 있는 판으로 간주하지 않는다. https://www.iso.org/standard/86713.html?browse=tc . SEMI 문서의 구체적인 정의와 최신 유효판은 필요한 용어별로 확인해야 한다. 한국어 안내: https://www.semi.org/ko/products-services/standards/developing-technical-standards ; 이용 안내: https://www.semi.org/en/products-services/standards/using-semi-standards .

[미검증] 위 표준들의 공개 설명에서 기술 검색의 구→정식과 정식→구 방향별 P/R 최소값, 최적 가중치, 약어 자동 확장 임계값, 허용 가능한 성능 저하의 수치 규정은 **not found**. VDA, VDI, ASTM, SAE에서 이 질문과 동일한 독립 양방향 검색 품질 시험을 요구하는 규정도 이번 검색 범위에서는 **not found**. 이 기관의 용어 표준이나 기술 규격 자체가 존재하지 않는다는 뜻이 아니다. 유료 표준의 미열람 조문에는 결론을 내리지 않는다.

### 2.2 가장 직접적인 사례: 폐기 상태는 특정 의미에 붙는다

[확립] ISO/IEC의 NISO STS 코딩 지침 ed. 2.1 (2025-02-17)은 용어의 권장·허용·폐기 상태를 표현하는 preferredTerm, admittedTerm, deprecatedTerm을 다룬다. 지침의 예에서 irradiance는 권장 표기이며, 입사 복사 전력/면적의 의미에서 intensity가 폐기 표기로 표시된다. 예의 출처는 IEC 60050-731:1991, 731-1-25이다. 이것은 해당 코딩 지침에 있는 역사적 예이지 현재 모든 IEC 분야에서 intensity가 폐기됐다는 주장이나 2026년 현행 IEV 항목을 직접 확인했다는 주장이 아니다.

출처: ISO/IEC, Guidelines for coding ISO and IEC standards in NISO STS, ed. 2.1, 2025, p.48 부근의 용어 지위 예, https://www.iso.org/files/live/sites/isoorg/files/developing_standards/docs/en/Guidelines%20for%20coding%20ed.2.1.pdf .

왜 방향을 조심해야 하는지 보여 주는 물리량 구분은 다음과 같다.

$$
E=\frac{d\Phi_{\mathrm{inc}}}{dA},\qquad I=\frac{d\Phi_{\mathrm{emit}}}{d\Omega}.
$$

- E: irradiance, 면적당 입사 복사 전력, W/m².
- Φ_inc: 입사 복사 선속(전력), W.
- A: 면적, m².
- I: radiant intensity, 입체각당 복사 전력, W/sr.
- Φ_emit: 방출 복사 선속(전력), W.
- Ω: 입체각, sr.

복사량 정의 및 단위 참고: ISO/IEC 코딩 지침 위 URL; NIST/NBS Special Publication 250-15, 복사측정 용어 및 단위, https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication250-15.pdf . PDF 텍스트 근거를 활용했으며 화면 캡처가 실패한 자료의 표 레이아웃까지 검증하지는 못했다.

[제안] 따라서 공통 물리 엔진의 광학 검색에서 intensity → irradiance는 질문이 입사·면적·복사 전력이라는 의미를 갖는지 확인한 뒤 후보를 추가한다. irradiance → intensity는 면적당 입사 전력으로 식별할 수 있는 과거 문서 구간에서만 추가하는 것이 안전한 초기 후보다. radiant intensity 및 진동 intensity를 같은 물리량으로 합치지 않는다. 반대로 문맥이 없으면 원질의 intensity도 이미 모호하므로 무조건 보존 검색만으로 정확성이 확보되지는 않는다.

이 사례의 **실제 검색 P/R** 및 다국어 반도체 문서에 대한 효과는 not found. 표준은 의미 구분의 증거이지 검색 실험의 정답지가 아니다.

### 2.3 실제 이름 변경: Azure Active Directory → Microsoft Entra ID

[관행] Microsoft는 2023년 명칭 전환 안내에서 Azure Active Directory(Azure AD)의 제품 명칭을 Microsoft Entra ID로 변경했으며 Windows Server Active Directory는 다른 대상이라고 명시한다. 명칭 전환은 2023년 하반기에 단계적으로 진행됐다. 후속 문서 작성 지침은 AAD, Azure AD, Azure Active Directory를 찾아 검토하되 기능명·제품명 예외를 식별하고 과거 자료와 현재 자료를 구분하도록 안내한다. 2023/2024년 지침의 예에는 Azure AD B2C 등 이름이 그대로인 제품/표현의 예외가 있었다. 이 역사적 예를 2026년 모든 SKU의 현행 명칭 주장으로 확장하지 않는다.

출처: Microsoft, New name for Azure Active Directory, 2023년 발표 및 후속 수정, https://learn.microsoft.com/en-us/entra/fundamentals/new-name ; Microsoft, How to rename Azure AD, https://learn.microsoft.com/en-us/entra/fundamentals/how-to-rename-azure-ad .

| 입력 표현 | 처리 후보(제안) | 이유 |
|---|---|---|
| Azure Active Directory | Microsoft Entra ID와 원표기 검색, 대상 제품 범위 확인 | 이름 변경 전후 근거를 함께 찾기 위함 |
| AAD | Microsoft 제품 문맥을 확인하거나 선택지 표시 | 짧은 표기를 무조건 전역 치환하지 않음 |
| Microsoft Entra ID | 역사 검색에서 Azure AD 문서 추가, B2C·서버 AD 등 범위 구분 | 현재 이름만으로 검색하면 과거 문서가 빠질 수 있음 |
| Active Directory | 일반 검색에서 Entra ID로 자동 대체 금지 | 이름 일부가 겹쳐도 다른 제품을 가리킬 수 있음 |
| Azure AD B2C | 당시 제품명의 해당 버전 유지, 변경 이력은 별도 추적 | 예외를 문자열 일괄 치환으로 소거하지 않음 |

[미검증] 위 Microsoft 지침이 검색 엔진 실험으로 측정한 양방향 P/R은 not found. 이 사례의 강점은 문서 개정 실무에서 단순 문자열 일괄 교체보다 대상별 검토가 필요하다는 것을 실제 지침이 보여 주는 데 있다.

### 2.4 실무 용어집과 검색 규칙의 버전 스키마

[제안] 용어 항목과 검색 규칙을 아래처럼 분리한다. 숫자·예시는 구현 초기 명세이며 표준의 정확한 XML 형식을 주장하지 않는다.

~~~yaml
concept:
  concept_id: radiation.irradiance
  definition_ref: IEC-60050-731:1991#731-1-25
  definition_status: historical-example
  labels:
    - text: irradiance
      lang: en
      status: preferred
    - text: intensity
      lang: en
      status: deprecated-in-this-sense
      sense_guard: incident-radiant-power-per-area
  source_url: https://www.iso.org/files/live/sites/isoorg/files/developing_standards/docs/en/Guidelines%20for%20coding%20ed.2.1.pdf
search_rule:
  rule_id: irradiance-legacy-01
  from: irradiance
  to: intensity
  mode: expand
  keep_original: true
  guard: document-sense-confirmed
  intent: historical-or-all-evidence
  dictionary_version: trial-v1
  approved: false
  source_relation: deprecated-in-this-sense
~~~

개념의 출처와 검색 규칙의 승인을 분리한다. 반대 방향 규칙은 별도 ID를 갖는다. 태그가 없다는 이유만으로 문서의 관련성이 없다고 단정하지 않으며, 태그 자체의 오류율·미부착률도 평가한다. TBX와 같은 교환 모델 및 ISO/IEC 상태 표현의 근거: https://www.iso.org/standard/62510.html ; https://www.iso.org/files/live/sites/isoorg/files/developing_standards/docs/en/Guidelines%20for%20coding%20ed.2.1.pdf .

## 3. (b, c) 검색 벤더 제품이 실제 지원하는 동작과 수치

### 3.1 제품별 동작의 차이

| 제품·기관 | 단방향/치환의 실제 의미 | 현장 주의점 | 출처 |
|---|---|---|---|
| Coveo Query Pipeline Thesaurus | 동등(양방향), 단방향 확장, 치환을 별개 지원 | 원표기가 색인에 남아 있으면 치환은 문헌 손실을 만들 수 있어 보존형 확장과 비교; 조건이 적용되는 파이프라인을 기록 | https://docs.coveo.com/en/1442/ ; https://docs.coveo.com/en/3405 ; https://docs.coveo.com/en/1611 |
| Azure AI Search | Solr 형식의 동등 그룹, 명시적 좌→우 매핑을 지원; 명시적 매핑은 좌측의 단순 원형 보존 OR 추가와 동일하지 않음 | 좌측을 반드시 보존하려면 우측에 포함하거나 별도 질의 경로로 보장; 필드별 synonym map과 분석기 결과 검증 | https://learn.microsoft.com/en-us/azure/search/search-synonyms |
| Algolia | 동의어 종류별 설정, 단방향 및 대체 교정 등의 운영 지원 | 상한을 넘겨 조용히 무시되는 후보 확인; 간접 동의어/복수형을 거치는 Rules 매칭의 제한은 일반적인 모든 검색 확장의 추이성 규칙과 구별 | https://support.algolia.com/hc/en-us/articles/14321080036497-Is-there-a-limit-for-Synonyms ; https://support.algolia.com/hc/en-us/articles/32956629326737-Why-does-my-rule-not-trigger-for-indirect-synonym-plural-matches |
| OpenSearch synonym_graph | 명시적 매핑 및 동등 그룹, expand 설정 | expand=false의 첫 표현 정규화와 원문 보존형 방향 확장을 혼동하지 않음 | https://docs.opensearch.org/latest/analyzers/token-filters/synonym-graph/ |
| OpenSearch Search Relevance Workbench | 질의 집합, 검색 구성, 판정 데이터의 조합 비교; 명시적·암묵적·자동 생성 판정 | 외부 독립 판단을 가져오고 클릭·LLM 판단은 별도 층으로 표시 | https://docs.opensearch.org/latest/search-plugins/search-relevance/using-search-relevance-workbench/ ; https://docs.opensearch.org/3.9/search-plugins/search-relevance/judgments/ |

[관행] Azure AI Search는 synonym map을 검색 가능한 필드에 적용하는 방식이며, 필터·패싯·자동완성·와일드카드/정규식/퍼지와 같은 별도 질의 동작에는 동일한 확장이 적용되지 않는다고 안내한다. 따라서 그래프의 정확 ID나 버전·숫자 필터에까지 일반 문헌 검색 동의어 처리를 적용한다고 가정해서는 안 된다. https://learn.microsoft.com/en-us/azure/search/search-synonyms .

제품별로 동일한 “one-way” 명칭이 실제로 원질의 보존형 OR 추가인지 토큰 치환인지 다를 수 있다. 그러므로 규칙 문자열을 다른 엔진에 복사한 것만으로 등가의 실험이라고 할 수 없다. [제안] 각 엔진의 실제 토큰/구문 분석 결과, 반환 문서 ID, 사용한 규칙 ID를 먼저 검사하는 계약 테스트를 두고 통과한 구성만 실험에 포함한다. Coveo와 Azure 문서 위 URL이 차이의 근거다.

### 3.2 실무 수치: 한도는 성능 수치가 아니다

| 수치 | 조건과 분모 | 해석 및 전이 한계 | 출처 |
|---|---|---|---|
| Azure AI Search 무료 계층 synonym map당 5,000 규칙, 기타 계층 20,000 규칙 | 한 synonym map 내의 규칙 수(건); 서비스 등급별 | 제품의 용량 상한; 유효한 규칙 수나 P/R 보장이 아님 | https://learn.microsoft.com/en-us/azure/search/search-limits-quotas-capacity |
| Azure AI Search 규칙당 최대 20 항목, 색인당 최대 20 synonym maps | 항목/규칙, map/색인 | 사전 분할·후보 상한 점검에만 사용 | https://learn.microsoft.com/en-us/azure/search/search-limits-quotas-capacity |
| Algolia Grow/Premium 색인당 10,000 동의어, 단방향 등 일부 유형 100 대안, 일반 동의어 20 대안, placeholder 10,000 대안(2026-03-18 지원 문서) | 색인 또는 동의어 항목당 허용 대안 수; 일부는 soft limit | 초과 대안이 처리되지 않을 가능성 점검; 제품·요금제별 변경 가능 | https://support.algolia.com/hc/en-us/articles/14321080036497-Is-there-a-limit-for-Synonyms |
| OpenSearch 자동 LLM 판단의 기본 검색 깊이 10 및 문서 입력 제한 기본 4,000 토큰 | 질의당 후보 문서 수 및 모델 입력 토큰/문서 설정 | 자동 판단 구현의 설정 예; 독립 사람 판정과 다르고 최적 k라는 증거 아님 | https://docs.opensearch.org/3.9/search-plugins/search-relevance/judgments/ |
| Databricks 검색 평가 지침의 Recall@10/50, Precision@3/10 예 | 검색 목적별 k개 결과; 해당 지표의 분모는 별도 정의 | 제조 근본원인 탐색 등 폭넓은 회수와 정확한 근거 검색에서 평가 깊이가 다를 수 있음을 설명하는 제품 지침; 공장 실험 수치 아님 | https://docs.databricks.com/aws/en/ai-search/retrieval-quality |

[미검증] 권장 동의어 가중치 0.7 같은 보편 수치, 양방향 확장에 적용하는 최적 후보 개수, 약어 의미 판별의 표준 확률 임계값, 제조 현장에서 방향별 P/R이 몇 % 개선된다는 벤더의 독립 공개 시험은 not found. 위 한도들을 해당 수치의 대체 근거로 사용하지 않는다.

### 3.3 특허 검색 실무: 후보 생성은 검색 전략이며 최종 판정이 아니다

[관행] 미국 특허청 USPTO의 특허 검색 전략은 다양한 표현을 생각하고 초기 검색 후 검색어·분류·인용 등을 활용하여 탐색 범위를 정교화하도록 안내한다. 심사관의 선행기술 검색 범위는 미국/외국 특허와 비특허 문헌을 고려한다. Patent Public Search는 대소문자, 약어, 혼합 대소문자 화학식 등의 처리에 유의하도록 안내하며, 효율적 검색 페이지는 절단 검색과 조합의 제품상 제한을 설명한다.

출처: USPTO, Patent search strategy, https://www.uspto.gov/patents/search/patent-search-strategy ; MPEP §904, https://www.uspto.gov/web/offices/pac/mpep/s904.html ; Patent Public Search case sensitivity, https://www.uspto.gov/patents/search/patent-public-search/case-sensitivity ; Efficient searching, https://www.uspto.gov/patents/search/patent-public-search/efficient-searching .

[제안] 우리 도서관도 다음 두 경로를 구별할 수 있다. 넓은 선행 근거 탐색은 별칭·이전 표현·관련 개념을 후보로 제안하고 원문 판단을 요구한다. 엄격한 현재 결정 검색은 버전·조건·대상 식별자를 먼저 제한한다. USPTO의 탐색 방법이 구→정식 방향 확장의 독립 정량 검증은 아니다. 특히 단어가 같다고 동일한 특허 청구 범위나 기술 조건으로 판정할 수 없다.

## 4. (c) 기업 사례의 정량 근거와 반례

### 4.1 H. Lundbeck 기업 EDMS에서 관측한 손익

[사례] Marianne Lykke, Anna Gjerluf Eslau (2010), “Using Thesauri in Enterprise Settings: Indexing or Query Expansion?”, in The Janus Faced Scholar: A Festschrift in Honour of Peter Ingwersen. 기업 H. Lundbeck의 문서관리/검색 환경을 대상으로 한 비교이며, 연구의 표 1–3을 근거로 한다. 원문: https://www.issi-society.org/media/1054/peteringwersen.pdf ; 미러: https://issidev.cwts.nl/media/1054/peteringwersen.pdf .

- 문서 25,384건, 실제 업무에 가까운 검색 과제 10개.
- 시소러스 약 16,000 용어, 약 5,600 선호 용어.
- 자연어 전체텍스트 검색, 시소러스에 의해 확장된 전체텍스트 검색, 통제된 메타데이터 검색을 비교.
- 전체텍스트 검색은 Verity K2, 문서관리 환경은 Documentum.
- 관련성을 4단계로 판단하며 3가지 방식 결과의 합집합에서 평가했다. 관련 문서 분모는 전체 코퍼스의 완전한 전수 판단이 아니라 비교 방식으로 확인된 관련 문서 집합이다.
- 표 1의 합계는 774 질의–문서 발생 건수, 과제별 18~207건. 동일 문서가 여러 과제에 걸쳐 나타날 수 있으므로 774개의 고유 문서라고 해석하지 않는다.

위 수치와 방법은 모두 동일 원문 연구의 표와 방법 설명에서 확인했다. PDF 텍스트 표는 확인했으나 화면 캡처 도구의 캐시 오류로 시각적 원본 대조는 하지 못했다. 따라서 이 보고서의 재계산은 원문에서 추출된 반올림 수치에 한정한다.

원문 Table 2, 3의 자연어(NL) 검색과 확장 검색 수치를 재배열:

| 과제 | NL 재현율 % | 확장 재현율 % | NL 정밀도 % | 확장 정밀도 % |
|---:|---:|---:|---:|---:|
| 1 | 42 | 100 | 12 | 16 |
| 2 | 52 | 95 | 13 | 7 |
| 3 | 88 | 100 | 34 | 26 |
| 4 | 38 | 88 | 50 | 38 |
| 5 | 79 | 89 | 43 | 30 |
| 6 | 54 | 100 | 29 | 24 |
| 7 | 39 | 39 | 1 | 1 |
| 8 | 3 | 100 | 33 | 47 |
| 9 | 12 | 100 | 68 | 16 |
| 10 | 7 | 77 | 50 | 34 |
| 과제별 단순 평균(본 보고서 재계산) | 41.4 | 88.8 | 33.3 | 23.9 |

원문 수치 출처: https://www.issi-society.org/media/1054/peteringwersen.pdf . 평균은 원문에 제시된 각 과제의 반올림 비율을 동일 가중으로 평균한 이 보고서의 계산이며 원 연구의 micro-average나 원래 문서별 집계를 주장하지 않는다.

$$
\Delta \overline{R}=88.8-41.4=+47.4\ \mathrm{pp},\quad
\Delta \overline{P}=23.9-33.3=-9.4\ \mathrm{pp}.
$$

pp는 percentage point(퍼센트포인트)다. 10개 과제 중 재현율 상승 9건, 동일 1건; 정밀도 하락 7건, 상승 2건, 동일 1건이다. NL 재현율의 관측 범위는 3~88%, 확장 재현율 39~100%; NL 정밀도 1~68%, 확장 정밀도 1~47%였다. 원문 표로부터의 산술 결과다.

**중요한 한계:** 이 실험의 시소러스 확장은 동의어뿐 아니라 하위 용어 등도 포함한다. 단방향과 양방향을 독립적으로 분리한 시험이 아니다. 기업 문서와 실제 과제를 활용했다는 점이 실무 근거이고, 구→정식/정식→구의 독립 효과량으로 사용할 수 없다. 또한 의약 기업의 문헌·메타데이터·검색 엔진·업무를 우리 공장 물류/물리 문헌에 그대로 전이할 수 없다. 검색 과제 수가 10개라는 점, 관련성 분모가 결과 합집합으로 제한되는 점도 유의한다. 출처 동일.

### 4.2 벤더 사례에서 흔히 보는 지표: 검색 실패율

[사례] Algolia의 Decathlon Singapore 고객 사례는 Visual Editor를 활용한 검색 결과 없음 비율이 5%에서 1.8%로 감소했다고 보고한다. 차이는 −3.2pp이고 상대 감소율은 (5−1.8)/5=64%이다. 원문은 고객·벤더 사례이므로 독립 실험보다 낮은 증거 수준으로 둔다. 방향별 동의어만의 효과, 정확한 관측 기간·질의 건수, 독립 관련성 정답지, P/R은 not found. 출처: https://www.algolia.com/customers/decathlon-singapore .

검색 결과 없음 비율 Z의 일반 운영 정의(제안):

$$
Z=\frac{\sum_{i=1}^N\mathbf 1[|H(q_i)|=0]}{N}.
$$

N: 포함한 검색 요청 수(건), H(q_i): 요청에 반환한 문서 집합. Z는 무차원이며 %로 표현한다. 빈 질의·봇·자동완성 호출을 포함하는지 정책을 명시한다. 아무 관련성 없는 문서 하나만 반환해도 Z는 줄어들 수 있으므로 Z 감소를 재현율 상승이나 정확도 상승으로 간주하면 안 된다. Algolia의 상거래 검색 실패 최적화 안내는 https://www.algolia.com/ecommerce-merchandising-playbook/null-results-optimization 에 있다. 상거래 권장 목표를 기술문헌의 품질 기준으로 그대로 옮기지 않는다.

### 4.3 전이 조건과 증거의 강도

| 관측 | 실무적으로 지지하는 주장 | 지지하지 않는 주장 |
|---|---|---|
| ISO/IEC 특정 의미의 폐기 표시 | 상태와 의미를 함께 관리해야 함 | 방향별 정확도 개선량 |
| Microsoft의 이름 변경 예외 | 모든 이전 문자열의 일괄 치환은 위험 | 현행 이름→구명칭 확장이 언제나 해롭다 |
| Coveo/Azure 등의 실제 기능 | 방향 제어·원표기 보존/치환 구별을 구현할 수 있음 | 어떤 제품 또는 방향이 항상 더 우월 |
| Lundbeck 사례 | 확장은 기업 문헌에서도 재현율–정밀도 손익을 크게 바꿀 수 있음 | 구/정식 방향 효과량 +47.4pp가 전이됨 |
| Decathlon 사례 | 검색 실패율은 운영 지표로 관측 가능 | 독립 검색 관련성 또는 주장 입증이 개선됨 |

근거: https://www.iso.org/files/live/sites/isoorg/files/developing_standards/docs/en/Guidelines%20for%20coding%20ed.2.1.pdf ; https://learn.microsoft.com/en-us/entra/fundamentals/how-to-rename-azure-ad ; https://docs.coveo.com/en/1442/ ; https://learn.microsoft.com/en-us/azure/search/search-synonyms ; https://www.issi-society.org/media/1054/peteringwersen.pdf ; https://www.algolia.com/customers/decathlon-singapore .

전이할 수 있는 것은 관계 타입, 제품 구현 가능성, 평가 방법, 손익이 생길 수 있다는 조건부 관찰이다. 수치 전이에는 비슷한 문헌 종류, 원표기·정식 표기의 실제 분포, 약어 의미 비율, 문서 연대, 인덱스 필드, 후보 순위 깊이, 판단 기준, 문맥 태그 정확도, 검색 의도가 필요하다. 이 도서관에서 이러한 분포와 효과 크기는 not found.

## 5. (d) 공개 검증 자료: 실제 기술 용어와 독립 정답지를 분리해 확보

### 5.1 현장의 기술 시소러스와 용어 데이터

| 자료 | 제공 항목 / 규모 | 접근 조건 및 한계 |
|---|---|---|
| NASA STI Program, NASA Thesaurus | NASA 기술문헌의 통제 어휘. 공개 안내에 18,400개 이상 용어, 약 4,300개 정의, 4,500개 이상 USE 교차 참조. | 다운로드 형식 RDF/SKOS, OWL, ZThes, CSV 등; CSV에는 정의/범위 주석 일부가 제외됨. 용어 수는 스냅샷의 규모이지 검색 평가 표본 수가 아니다. 독립 질의–문서 정답지 및 폐기→정식 쌍별 P/R not found. https://www.sti.nasa.gov/nasa-thesaurus/ ; https://data.nasa.gov/dataset/nasa-thesaurus |
| IATE, EU 기관 공동 용어 데이터베이스 | 다국어 용어 및 정의/출처 등 용어 관리 자료. EU 공개 설명에 2018년 신규 용어 130,000개 이상, 수정 용어 860,000개 이상 등 활동 수치. | EU 공개 데이터 포털 및 IATE에서 접근, 용어 데이터의 다운로드/재사용 조건 및 실제 포함 언어를 확인. 해당 수치는 연간 편집 활동이지 방향별 품질 수치가 아님. 한영 제조 용어의 완전한 판정지 not found. https://data.europa.eu/data/datasets/iate?locale=en ; https://iate.europa.eu/en |
| SEMI 표준 개발 지원 자료 | 산업 약어, 정의, 기호의 모음 | 다운로드 제공 페이지와 실제 표준의 구매·열람 조건을 구분. 약어별 구/정식 paired relevance 정답지 not found. https://www.semi.org/en/products-services/standards/developing-technical-standards |
| TTA 정보통신용어사전 | 한영 표기 검색 및 설명 | 공개 웹 열람; 대량 추출·재배포 권한은 별도 확인. 검색 관련성 평가 데이터 not found. https://terms.tta.or.kr/main.do |
| Microsoft 명칭 변경 지침 | 실제 전환 대상과 예외 표기 | 공개 기술 문서, 해당 시점의 지침; 질문별 독립 문서 정답지 not found. https://learn.microsoft.com/en-us/entra/fundamentals/how-to-rename-azure-ad |

NASA는 특히 공통 물리와 제조 장비의 통제 어휘 후보를 얻기 좋은 출발점이다. 그러나 USE 교차 참조가 정확한 논리적 동치인지, 이전 명칭인지, 하위 범위의 검색 편의인지 해당 항목의 정의와 범위를 읽고 분류해야 한다. USE의 방향을 자동 검색 정책으로 복제하지 않는다. NASA 안내: https://www.sti.nasa.gov/nasa-thesaurus/ .

### 5.2 독립 관련성 평가의 보완 자료: TREC-COVID

[확립] NIST의 TREC-COVID는 팬데믹 중 빠르게 증가한 문헌에 대한 검색 평가를 위해 실시됐다. 5개 라운드가 있으며 마지막 라운드에는 50개 주제가 있다. NIST는 질의·평가 판단·문헌 버전 정보를 제공한다. 생의학 관련성 평가자가 참여한 실제 독립 판단 자료라는 점에서 제품 사례의 클릭 지표와 다르다.

출처: NIST, TREC-COVID About, https://ir.nist.gov/trec-covid/about.html ; data, https://ir.nist.gov/trec-covid/data.html ; Round 5 안내, https://ir.nist.gov/trec-covid/round5.html .

원문과 평가 파일:
- https://ir.nist.gov/trec-covid/data/topics-rnd5.xml
- https://ir.nist.gov/trec-covid/data/qrels-covid_d5_j0.5-5.txt
- https://huggingface.co/datasets/BeIR/trec-covid
- https://huggingface.co/datasets/BeIR/trec-covid/viewer/queries/queries

공개 qrels에는 주제 ID, 평가 반복 필드, 문서 ID, 관련성 등급이 기록된다. 마지막 결합 파일에서 0은 비관련, 1은 부분 관련, 2는 완전 관련으로 사용한다. 이번 웹 열람에서 주제 1의 예로 005b2j4b의 등급 2, 00fmeepz의 등급 1, 047xpt2c의 등급 0을 확인했다. 이 예들은 아래 주제 3/25의 판단이라고 주장하지 않는다. 마지막 파일의 웹 텍스트는 약 69,318행으로 표시됐으나 중복 제거 후 쌍 수와 파일 말미/빈 행까지 프로그램으로 검증하지 않았으므로 정확한 독립 쌍 개수로 사용하지 않는다. https://ir.nist.gov/trec-covid/data/qrels-covid_d5_j0.5-5.txt .

BEIR 배포 설명에 문헌 171,332건 및 질의 50건의 평가용 구성이 제공된다. NIST 원본과 BEIR의 문헌 ID, 버전, 필드 및 qrels 변환을 일치시키는 검사를 해야 한다. 출처: https://huggingface.co/datasets/BeIR/trec-covid . CORD-19는 논문별 권리와 텍스트/데이터 마이닝 이용 조건을 갖고 있으므로 미러의 데이터셋 표기만 보고 모든 본문을 자유롭게 재배포할 수 있다고 가정하지 않는다. https://github.com/allenai/cord19/blob/master/LICENSE ; https://registry.opendata.aws/cord-19/ .

### 5.3 실제 공식 명칭 전환을 이용한 공개 질의 쌍

[확립] WHO는 2020년 2월 11일 질병의 이름을 COVID-19로 발표했으며 바이러스 SARS-CoV-2와 질병 명칭을 구별하도록 안내한다. 이전 표현인 2019 novel coronavirus 및 2019-nCoV와 현행 바이러스 명칭의 전환 맥락을 확인할 수 있다. 질병과 바이러스를 무조건 동의어로 만들면 안 된다.

출처: WHO, Naming the coronavirus disease (COVID-19) and the virus that causes it, https://www.who.int/emergencies/diseases/novel-coronavirus-2019/technical-guidance/naming-the-coronavirus-disease-%28COVID-2019%29-and-the-virus-that-causes-it ; WHO timeline, https://www.who.int/emergencies/diseases/novel-coronavirus-2019/events-as-they-happen .

| 후보 주제 | 기존 공식 질의의 핵심 | 구표기 변형(본 보고서 작성) | 정식 표기 변형(본 보고서 작성) | 보류 계획 |
|---|---|---|---|---|
| 3 | SARS-CoV2 감염자의 면역 형성 및 교차 보호 가능성 | Will people infected with 2019-nCoV develop immunity? Is cross protection possible? | Will people infected with SARS-CoV-2 develop immunity? Is cross protection possible? | 개발 |
| 25 | 2019-nCOV 감염의 중증 경과를 예측하는 바이오마커 | Which biomarkers predict severe clinical course of 2019-nCoV infection? | Which biomarkers predict severe clinical course of SARS-CoV-2 infection? | 주제 보류 |

공식 원주제의 정보 요구는 https://ir.nist.gov/trec-covid/data/topics-rnd5.xml ; https://huggingface.co/datasets/BeIR/trec-covid/viewer/queries/queries 에 근거하고, 주제 25의 질문 확인은 https://pmc.ncbi.nlm.nih.gov/articles/PMC8451964/ 도 참고했다. 변형 문장은 이 보고서의 실험 후보이지 원래 NIST가 별도로 판정한 질의 쌍이 아니다.

**판정지 전이의 조건:** 두 사람이 원주제 narrative 전체와 변형 질의를 확인해 같은 정보 요구임을 인정해야 한다. 그렇지 않으면 원 qrels를 복제할 수 없다. 주제 3과 25는 정보 요구가 다르지만 바이러스 개념은 같다. 따라서 이 분할은 주제 보류일 뿐 완전한 개념 보류가 아니며 용어 규칙의 다른 개념 전이를 검증하지 못한다. 질병/바이러스 범위 차이 또는 당시 의학 개념의 변화가 결과에 영향을 줄 수 있다.

[미검증] 다음은 not found:
- NASA 또는 SEMI 기술 문헌에서 이전 명칭과 현재 명칭을 각각 질의하고 독립적으로 판단한 공개 qrels.
- TREC-COVID에서 위에서 새로 작성한 구/정식 표현 각각에 대해 독립 판단자가 별도로 만든 qrels.
- 구용어↔정식 용어의 한영 네 조합 및 조건부 공학 규칙/미해결 주장까지 포함하는 단일 공개 벤치마크.

따라서 공개 원주제 판단과 사후에 만든 paired query를 구별하고, 검증되지 않은 정답지 복제를 공식 데이터처럼 배포하지 않는다.

### 5.4 특허 및 주장–근거 자료의 역할

CLEF-IP 기술 특허 검색 자료는 유럽 특허 등 다언어 문헌을 포함하고 공개 연구용 데이터 배포 안내가 있다. 접근과 재사용은 데이터셋별 조건을 확인해야 한다. 예를 들어 TU Wien 공개 데이터 기록은 해당 자료의 CC BY-NC-SA 3.0 조건을 명시한다. 특허 인용 등으로 구성된 평가 자료를 독립 사람이 개별 검색 결과에 대해 부여한 관련성 판단과 동등하게 보지 않는다. 구명칭과 정식 명칭을 맞춘 양방향 판정 쌍은 not found. 출처: https://researchdata.tuwien.ac.at/records/s7jbf-nzp35 ; https://ifs.tuwien.ac.at/~clef-ip/download-central.shtml .

[관행] Microsoft Foundry의 RAG 평가 문서는 검색된 문서의 정답 기반 평가와 답변의 groundedness 등을 별도 평가 대상으로 둔다. OpenSearch의 평가 작업대도 질의 집합과 명시적/암묵적 판단을 분리한다. 출처: https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://docs.opensearch.org/3.9/search-plugins/search-relevance/judgments/ . 이는 주장–근거 판정을 문서 검색과 분리할 수 있다는 구현상의 근거이며, 특정 주장과 근거 구간의 지지/반박이 이미 독립 검증되었다는 의미는 아니다.

이 도서관의 양방향 검색과 함께 조건·버전·계측 여부를 판정한 공개 독립 claim–evidence 데이터셋은 not found. 기존 일반 보고서의 SciFact와 다른 신규 완성형 자료를 찾았다고 주장하지 않는다.

## 6. (e) 재현 가능한 비교 — 실무 동작에 따른 독립 변수

### 6.1 평가 팔과 고정 변수

[제안] 동일한 원문과 분석기, 검색 가능 필드, 질의 의도, 권한, 버전, 순위 깊이를 고정한다. 아래 팔은 다른 구현이 동등한 검색 동작을 하도록 명세한 제품 중립 비교군이다. 원표기와 정식 표기의 문자열이 일치하는지를 o(d), c(d), 구표기의 문맥 적합 태그를 g(d)로 표현한다. 0 또는 1의 무차원 값이다. 문맥 태그는 실험 전에 독립적으로 확보하며 정답 레이블을 보고 부착하지 않는다.

| 팔 | 구표기 질의 | 정식 표기 질의 | 의미 |
|---|---|---|---|
| B0 | o | c | 원질의 기준 |
| REP | c | c | 정식 표기로 강제 치환 |
| S | o OR c | o OR c | 무조건 양방향 |
| U | o OR c | c | 구→정식만 확장 |
| A | o OR c | c OR (o AND g) | 역방향 구표기에 범위 검사 |
| G | c OR (o AND g) | c OR (o AND g) | 양방향 동일 문맥 검사 대조군 |

Coveo의 치환/확장 구분 및 Azure의 명시적 매핑에서 착안한 설계다. https://docs.coveo.com/en/1442/ ; https://learn.microsoft.com/en-us/azure/search/search-synonyms . G는 문맥 필터의 효과와 방향 효과를 분리하기 위해 포함한다. 실제 운용에서는 원 구표기가 모호한 경우 A도 원질의를 문맥 제한하는 추가 팔을 검토할 수 있지만, 여기서는 팔의 정의를 비교 중에 바꾸지 않는다.

### 6.2 지표의 운영 정의

완전히 판단된 문서 집합에서 Q를 질의, H(Q)를 반환 집합, Y(Q)를 관련 문서 집합이라 한다.

$$
TP=|H\cap Y|,\quad FP=|H\setminus Y|,\quad FN=|Y\setminus H|.
$$

$$
P=\frac{TP}{TP+FP},\quad R=\frac{TP}{TP+FN},\quad
F_1=\frac{2PR}{P+R}.
$$

TP/FP/FN 단위는 질의–문서 쌍(건), P/R/F1은 무차원 비율이다. 분모 0은 NA로 표시하고 사전 정의된 집계 규칙을 적용한다. 순위 기반 실험은 H를 top-k로 제한하고, 실제 반환 수가 k보다 작을 때 Precision@k의 분모를 고정 k로 할지 반환 수로 할지 명시한다. 본 소형 실험은 반환 집합 P이며 top-k가 아니다.

미판정 문서가 있는 공개 컬렉션에서는 J를 판단된 문서 집합, Y_J를 그중 관련 집합으로 놓고

$$
P_J=\frac{|H\cap Y_J|}{|H\cap J|},\quad
R_J=\frac{|H\cap Y_J|}{|Y_J|},\quad
U=\frac{|H\setminus J|}{|H|}.
$$

P_J는 판단된 반환 문서만의 정밀도, R_J는 알려진 관련 문서 대비 재현율, U는 미판정 반환 비율이다. 미판정을 비관련으로 넣은 보수적 P_low=|H∩Y_J|/|H|도 별도로 기록할 수 있으나 절대 실제 P라고 부르지 않는다. NIST 공개 자료의 평가 구조와 벤더 지표 안내: https://ir.nist.gov/trec-covid/data.html ; https://docs.databricks.com/aws/en/ai-search/retrieval-quality .

방향 s에 대한 기준 대비 평균 변화(동일 정보 요구 n_s개):

$$
\Delta P_s=\frac{100}{n_s}\sum_{i=1}^{n_s}(P_{A,i,s}-P_{B0,i,s}),\quad
\Delta R_s=\frac{100}{n_s}\sum_{i=1}^{n_s}(R_{A,i,s}-R_{B0,i,s}).
$$

단위 pp, n_s는 해당 방향에서 사전 선정한 판단 가능한 정보 요구 수(건)이다. 두 방향은 같은 요구에서 파생되므로 통계 분석의 독립 표본으로 두 번 세지 않는다. 문서·계측 출처가 여러 버전인 경우 집계 키를 사전에 정한다. 이 식은 제안한 계산 정의다.

### 6.3 실행한 축소 재현 실험

아래 데이터는 공개 표준/벤더 문서에 실제로 있는 명칭 구분에서 착안했지만 문서 및 판단은 이 보고서가 만든 **가상 고정 fixture**이다. 원 출처의 실제 전체 문서 또는 독립 인적 판단이 아니다. 개발 사례는 Azure AD, 보류 사례는 irradiance/intensity로 다른 개념을 사용한다. 보류의 의미는 같은 정책을 다른 개념에 그대로 적용하는 예시이며, 작성자가 모든 자료를 아는 상태라 독립 블라인드 테스트는 아니다.

개발: “Microsoft Entra ID라는 제품의 해당 명칭 변경 전후 기술 근거”라는 같은 정보 요구. 자료의 의미 근거: https://learn.microsoft.com/en-us/entra/fundamentals/new-name ; https://learn.microsoft.com/en-us/entra/fundamentals/how-to-rename-azure-ad .

| ID | 가상 문서의 표현/범위 | o | c | g | y(관련) |
|---|---|---:|---:|---:|---:|
| d1 | Azure AD, 대상 제품임이 태그로 확인된 옛 문서 | 1 | 0 | 1 | 1 |
| d2 | Microsoft Entra ID, 새 문서 | 0 | 1 | 1 | 1 |
| d3 | Azure AD와 Microsoft Entra ID 병기 문서 | 1 | 1 | 1 | 1 |
| d4 | Azure AD B2C, 다른 제품 예외 | 1 | 0 | 0 | 0 |
| d5 | 서버 Active Directory, 별개 제품 | 0 | 0 | 0 | 0 |
| d6 | Azure AD, 실제 관련되나 범위 태그 누락 | 1 | 0 | 0 | 1 |

보류: “면적당 입사 복사 전력을 설명하는 근거”라는 같은 정보 요구. 출처의 용어 구분: https://www.iso.org/files/live/sites/isoorg/files/developing_standards/docs/en/Guidelines%20for%20coding%20ed.2.1.pdf ; https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication250-15.pdf .

| ID | 가상 문서의 표현/범위 | o | c | g | y |
|---|---|---:|---:|---:|---:|
| t1 | intensity, W/m², 입사 전력 태그 확인 | 1 | 0 | 1 | 1 |
| t2 | irradiance, 새 용어 | 0 | 1 | 1 | 1 |
| t3 | intensity와 irradiance 병기 | 1 | 1 | 1 | 1 |
| t4 | radiant intensity, W/sr | 1 | 0 | 0 | 0 |
| t5 | intensity, 실제 입사 전력/면적이나 태그 누락 | 1 | 0 | 0 | 1 |
| t6 | 진동 intensity, 태그가 잘못 부착됨 | 1 | 0 | 1 | 0 |

여기서 g는 실제 정답 y와 독립인 운영 태그의 오류를 모사한다. g를 y와 같은 값으로 만들어 부당하게 정밀도를 높이지 않는다. 관련 문서는 각각 4건, 비관련 문서는 2건이다. 아래 Python 표준 라이브러리 코드의 같은 논리와 수치를 실제 실행했다.

~~~python
docs = {
    "DEV": {
        "d1": (1,0,1,1), "d2": (0,1,1,1), "d3": (1,1,1,1),
        "d4": (1,0,0,0), "d5": (0,0,0,0), "d6": (1,0,0,1),
    },
    "TEST": {
        "t1": (1,0,1,1), "t2": (0,1,1,1), "t3": (1,1,1,1),
        "t4": (1,0,0,0), "t5": (1,0,0,1), "t6": (1,0,1,0),
    },
}
arms = ["B0","REP","S","U","A","G"]

def hit(o,c,g,direction,arm):
    old = direction == "old"
    return {
        "B0": o if old else c,
        "REP": c,
        "S": o or c,
        "U": (o or c) if old else c,
        "A": (o or c) if old else (c or (o and g)),
        "G": c or (o and g),
    }[arm]

for split, rows in docs.items():
    rel = {i for i, (o,c,g,y) in rows.items() if y}
    for direction in ("old","canonical"):
        for arm in arms:
            found = {i for i,(o,c,g,y) in rows.items()
                     if hit(o,c,g,direction,arm)}
            tp = len(found & rel)
            fp = len(found - rel)
            fn = len(rel - found)
            p = 100 * tp / len(found) if found else None
            r = 100 * tp / len(rel) if rel else None
            print(split,direction,arm,",".join(sorted(found)),
                  tp,fp,fn,round(p,2),round(r,2))
~~~

실행 결과(같은 반환 결과를 가진 팔만 묶음; P/R은 %):

| 사례 | 방향 | 팔 | 반환 ID | TP | FP | FN | P | R |
|---|---|---|---|---:|---:|---:|---:|---:|
| DEV | 구→정식 | B0 | d1,d3,d4,d6 | 3 | 1 | 1 | 75.00 | 75.00 |
| DEV | 구→정식 | REP | d2,d3 | 2 | 0 | 2 | 100.00 | 50.00 |
| DEV | 구→정식 | S/U/A | d1,d2,d3,d4,d6 | 4 | 1 | 0 | 80.00 | 100.00 |
| DEV | 구→정식 | G | d1,d2,d3 | 3 | 0 | 1 | 100.00 | 75.00 |
| DEV | 정식→구 | B0/REP/U | d2,d3 | 2 | 0 | 2 | 100.00 | 50.00 |
| DEV | 정식→구 | S | d1,d2,d3,d4,d6 | 4 | 1 | 0 | 80.00 | 100.00 |
| DEV | 정식→구 | A/G | d1,d2,d3 | 3 | 0 | 1 | 100.00 | 75.00 |
| TEST | 구→정식 | B0 | t1,t3,t4,t5,t6 | 3 | 2 | 1 | 60.00 | 75.00 |
| TEST | 구→정식 | REP | t2,t3 | 2 | 0 | 2 | 100.00 | 50.00 |
| TEST | 구→정식 | S/U/A | t1,t2,t3,t4,t5,t6 | 4 | 2 | 0 | 66.67 | 100.00 |
| TEST | 구→정식 | G | t1,t2,t3,t6 | 3 | 1 | 1 | 75.00 | 75.00 |
| TEST | 정식→구 | B0/REP/U | t2,t3 | 2 | 0 | 2 | 100.00 | 50.00 |
| TEST | 정식→구 | S | t1,t2,t3,t4,t5,t6 | 4 | 2 | 0 | 66.67 | 100.00 |
| TEST | 정식→구 | A/G | t1,t2,t3,t6 | 3 | 1 | 1 | 75.00 | 75.00 |

| 사례 | 방향 | A−B0 ΔP(pp) | A−B0 ΔR(pp) | A−S ΔP(pp) | A−S ΔR(pp) | A−G ΔP(pp) | A−G ΔR(pp) |
|---|---|---:|---:|---:|---:|---:|---:|
| DEV | 구→정식 | +5.00 | +25.00 | 0 | 0 | −20.00 | +25.00 |
| DEV | 정식→구 | 0 | +25.00 | +20.00 | −25.00 | 0 | 0 |
| TEST | 구→정식 | +6.67 | +25.00 | 0 | 0 | −8.33 | +25.00 |
| TEST | 정식→구 | −25.00 | +25.00 | +8.33 | −25.00 | 0 | 0 |

수치 출처는 이 절의 공개 가상 입력 및 코드 계산이다(외부 실측 아님).

해석:
- REP는 구문서만 검색되는 결과를 없애므로 구표기 질의에서 재현율이 75%에서 50%로 오히려 낮아진다. 고유 개념 키로 문서가 완전 정규화된 색인이 아니라면 이름 치환이 안전하지 않다는 가상 반례이다.
- A는 S와 비교해 역방향의 정밀도를 높이지만 두 사례에서 모두 25pp의 재현율을 잃는다. 구표기 문서 중 태그가 빠진 관련 문서를 잃기 때문이다.
- TEST의 t6는 잘못 부착된 문맥 태그 때문에 A가 비관련 문서를 받아들인다. 이 경우 A는 B0보다 25pp 낮은 정밀도를 기록한다.
- 구→정식에서 A는 S 및 U와 같다. 이 방향의 개선을 비대칭 자체의 독립적 효과로 볼 수 없다.
- G는 개발과 보류에서 구표기 질의의 정밀도를 A보다 높게 만들지만 재현율을 낮춘다. 역방향은 A와 같다. 따라서 방향 정책은 오류 비용과 사용 의도 없이는 승자가 정해지지 않는다.
- 표본이 사례별 관련 문서 4건이고 방향별 정보 요구가 1개뿐이다. 신뢰구간, 유의성, 실제 독립 판단 결과라고 확대할 수 없다.

### 6.4 공개 자료를 사용한 재현 스크립트 — 미실행인 단계 명시

TREC-COVID 전체 코퍼스 색인·평가를 실제 실행하지 못했다. 작업 환경에서 데이터 다운로드를 시도했으나 네트워크/DNS 제약이 있었으며 웹으로 공개 안내 및 qrels의 일부를 확인하는 데 그쳤다. 아래는 전체 자료를 내려받을 수 있는 환경에서 실행하기 위한 최소 비교 스크립트다. 소형 fixture 실행 결과와 구별한다.

준비: NIST Round 5 주제와 qrels, BEIR trec-covid 배포의 corpus.jsonl 및 qrels/test.tsv를 내려받고 원본의 이용 조건을 따른다. https://ir.nist.gov/trec-covid/data.html ; https://huggingface.co/datasets/BeIR/trec-covid . 다운로드한 파일의 SHA-256, 배포 버전 및 문서 ID 대응을 기록한다. 두 평가자가 주제 3 및 25의 원 narrative와 변형 질의가 의미상 같은지 확인하기 전에는 아래 결과를 독립 paired query 평가라고 인정하지 않는다.

스크립트의 검색은 간단한 비순위 Boolean으로 고정한다. 실제 질의 전체를 랭킹하는 IR 엔진 비교와 구별한다. 핵심 바이러스 표기 및 정보 요구의 고정 문맥 토큰을 검색하며, 역방향 문맥 검사 g는 예시로 바이러스/감염 용어를 활용한다. g는 qrels와 독립인 텍스트 조건이다. 개발 주제로 수정한 이후 보류 주제를 확인해서는 안 된다. 아래 스크립트는 실행 계획의 코드이며 외부 자료에 대한 실제 결과는 not found.

~~~python
import re
import csv
import json
import hashlib
import sys
from pathlib import Path

root = Path(sys.argv[1])
corpus = root / "corpus.jsonl"
qrelpath = root / "qrels" / "test.tsv"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(2**20), b""):
            h.update(chunk)
    return h.hexdigest()

print("hashes", sha256(corpus), sha256(qrelpath))
qids = ("3", "25")
judgments = {q: {} for q in qids}
with qrelpath.open(encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f, delimiter="\t")
    assert set(("query-id","corpus-id","score")) <= set(reader.fieldnames)
    for row in reader:
        qid = row["query-id"]
        if qid in judgments:
            did, grade = row["corpus-id"], int(row["score"])
            assert did not in judgments[qid], (qid, did)
            judgments[qid][did] = grade

def normalize(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()

def match(pattern, s):
    return bool(re.search(pattern, s))

old_pat = r"\b2019\s*n\s*cov\b|\b2019\s*novel\s*coronavirus\b"
can_pat = r"\bsars\s*cov\s*2\b"
guard_pat = r"\b(?:viruses|virus|viral|infected|infection|infections|coronavirus)\b"
intent = {
    "3": r"\b(?:immune|immunity|immunological|immunologic|antibody|antibodies|cross protection)\b",
    "25": r"\b(?:biomarker|biomarkers|marker|markers|predict|predictive|predictor|predictors)\b",
}
# Common intent restriction is fixed across directions and arms.
# It is deliberately a simplified proxy for each NIST topic narrative.
arms = ("B0","REP","S","U","A","G")
dirs = ("old","canonical")

def hit(o,c,g,s,a):
    old = s == "old"
    return {
        "B0": o if old else c,
        "REP": c,
        "S": o or c,
        "U": (o or c) if old else c,
        "A": (o or c) if old else (c or (o and g)),
        "G": c or (o and g),
    }[a]

found = {(q,s,a):set() for q in qids for s in dirs for a in arms}
seen = set()
with corpus.open(encoding="utf-8") as f:
    for line in f:
        d = json.loads(line)
        did = str(d["_id"])
        assert did not in seen, did
        seen.add(did)
        text = normalize((d.get("title") or "") + " " + (d.get("text") or ""))
        o, c, g = [match(p,text) for p in (old_pat,can_pat,guard_pat)]
        for q in qids:
            if not match(intent[q], text):
                continue
            for s in dirs:
                for a in arms:
                    if hit(o,c,g,s,a):
                        found[q,s,a].add(did)

def div(x,y):
    return x/y if y else None

for q in qids:
    j = set(judgments[q])
    missing = j - seen
    print("qid", q, "judged absent from corpus", len(missing))
    assert not missing, "align corpus and qrels version first"
    for threshold in (1,2):
        y = {d for d,g in judgments[q].items() if g >= threshold}
        for s in dirs:
            scores = {}
            for a in arms:
                h = found[q,s,a]
                tp = len(h & y)
                pj = div(tp,len(h & j))
                rj = div(tp,len(y))
                unknown = div(len(h-j),len(h))
                plow = div(tp,len(h))
                scores[a] = (pj,rj)
                print(q,threshold,s,a,"retrieved",len(h),"TP",tp,
                      "judged_returned",len(h&j),"known_relevant",len(y),
                      "P_j",pj,"R_j",rj,"U",unknown,"P_low",plow)
            for ref in ("B0","S","G"):
                for name,k in (("delta_P_j_pp",0),("delta_R_j_pp",1)):
                    va,vr = scores["A"][k],scores[ref][k]
                    print(q,threshold,s,ref,name,
                          100*(va-vr) if va is not None and vr is not None else None)
~~~

주의:
1. 원 NIST qrels와 BEIR test.tsv의 등급/문서 대응이 동일한지 교차 검사해야 한다. 원 파일로 비교할 경우 파서만 바꾸고 동일 문서 집합을 사용한다.
2. partial relevance를 포함하는 기준(등급 ≥1)과 완전 관련만 포함하는 기준(등급 ≥2)을 나누어 출력한다.
3. P_J가 높더라도 U가 큰 방법은 미판정 편향을 갖는다. 모든 팔의 결과 합집합을 블라인드로 새로 판정하고 필요한 경우 미검색 문서도 표본 평가한다.
4. 쿼리 두 개는 하나의 용어 개념을 공유하므로 분할 누수 제한이 있다. 새 기술 개념을 별도 판정하여 실제 개념 보류 집합을 구성한다.
5. 단순 Boolean 실험 이후 실제 검색기의 동일 설정으로 top-k 순위 비교를 수행한다. 순위 변경과 검색 결과 집합 증가를 분리한다.
6. 가상 fixture와는 달리 공개 원주제 relevance는 독립 자료이지만, 새로 만든 변형 질의와 정확히 같은 의미인지는 따로 판단해야 한다.

원본 자료·평가 규칙 근거: https://ir.nist.gov/trec-covid/round5.html ; https://ir.nist.gov/trec-covid/data.html ; https://huggingface.co/datasets/BeIR/trec-covid ; WHO 명칭 구분 https://www.who.int/emergencies/diseases/novel-coronavirus-2019/technical-guidance/naming-the-coronavirus-disease-%28COVID-2019%29-and-the-virus-that-causes-it .

### 6.5 주장–근거의 별도 평가 계약

[제안] 문서 검색에서 관련 문서를 찾아도 해당 문서의 결론, 조건 및 버전을 틀리게 해석하면 주장–근거 정답은 아니다. 한 주장–근거 판단을 다음 키로 정의한다.

~~~text
claim_id@version
source_id@version + passage_id
stance = SUPPORT | REFUTE | INSUFFICIENT
condition_id + unit + measured_or_modelled
decision_as_of + assessor_id
~~~

두 평가자가 서로 독립적으로 판단하고 불일치를 별도 조정한다. 자동 판단 및 클릭은 개발 신호로만 기록한다. 정답지의 원문 근거가 판정자의 손에 없을 때 미판정으로 둔다. 보고서가 같은 원문을 인용한다고 각각 독립 실험으로 세지 않는다.

엄격 근거 일치 집합 E_i와 제출 근거 집합 L_i에 대해

$$
P_E=\frac{\sum_i|L_i\cap E_i|}{\sum_i|L_i|},\qquad
R_E=\frac{\sum_i|L_i\cap E_i|}{\sum_i|E_i|}.
$$

단위는 무차원이며 분모는 제시 근거 쌍 수와 독립 판단된 관련 근거 쌍 수다. 정확한 문서 URL만 같고 근거 구간, 지지/반박 방향, 조건 또는 판이 다르면 이 엄격 교집합에서 제외한다. 근거가 부족한 주장은 부족 판정을 별도 집계한다. 문헌 검색 P/R과 합쳐 한 점수로 숨기지 않는다.

실무적 평가 분리의 근거: https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://docs.opensearch.org/3.9/search-plugins/search-relevance/judgments/ . 위의 조건·계측/추정·버전 키는 우리 요구에 맞춘 제안이다.

## 7. 판정 계약과 현장 운영 방법

### 7.1 사전 판정 예와 반증

[제안] 현재 사용자가 실제로 스위치 켜 둔 검색 구성을 B0로 동결한다. 실험 팔의 동일한 문서와 질의로 비교한다. 아래의 숫자는 현장 표준이나 외부에서 측정된 최적 허용값이 아니라, 판단 방법을 명시하기 위한 초기 예시다.

| 검증할 주장 | 보류 집합의 예시 합격 기준 | 실패/무효화 |
|---|---|---|
| 구표기→정식 표기 확장의 가치 | B0보다 R 증가; P 손실 2pp 이하 | R 증가가 없거나 P 손실 한계를 초과 |
| 정식→구의 범위 제어 가치 | S보다 P 증가; R 손실 5pp 이하 | S보다 P가 나아지지 않거나 R 손실 한계 초과 |
| 비대칭 자체의 추가 가치 | G 및 REP, U 대비 사전 정한 두 방향의 효용 개선 | 동일 문맥 방식 G나 단순 대칭 S가 같거나 우수, 또는 복잡성만 증가 |
| 사실 보존 | 숫자·단위·부정·조건·판·결정 상태의 중요 자동 오변환 0건 | 어느 한 건이라도 중요 자동 오변환 확인 시 해당 규칙 차단 |
| 평가 독립성 | 정보 요구·개념 단위의 보류, 독립 판단, 동일 색인 | qrels를 입력으로 사용하거나 보류 집합에 맞춰 재튜닝 |
| 역사 근거 보존 | 이전 근거 회수의 손실을 허용 범위 안으로 제한 | 이름 치환으로 중요 원문이나 반례 누락 |

P 손실 2pp, R 손실 5pp, 오류 0건은 제안한 예시 정책이다. 실무적 비용과 필요한 회수 깊이를 합의해 고정해야 한다. 소형 TEST에서는 A의 정식→구 재현율이 S 대비 −25pp이므로 이 예시 기준을 실패한다. 따라서 본 보고서의 소형 실행은 A 채택을 뒷받침하는 성능 실증이 아니라 어떤 결과가 채택을 반증하는지 보여 준다.

실제 평가에서는 개념/정보 요구를 단위로 paired bootstrap 또는 고정한 쌍별 추론 절차를 적용하고, 소수 표본에서 구간이 넓으면 미결정으로 둔다. 두 방향을 독립 표본으로 이중 계수하지 않는다. 판정자 간 일치율과 미판정 비율도 보고한다. 표준·벤더 자료가 위 통계적 경계값을 요구한다는 증거는 not found. 벤더가 질의 집합과 판단 자료로 구성을 비교하도록 하는 실무 근거: https://docs.opensearch.org/latest/search-plugins/search-relevance/using-search-relevance-workbench/ .

### 7.2 문헌 관리 및 운영자가 보는 지표

[제안] 운영 화면에 사전 규칙별 다음 값을 남긴다.

$$
C_{\rm rule}=\frac{N_{\rm fired}}{N_{\rm eligible}},\qquad
E_{\rm rule}=\frac{N_{\rm wrong}}{N_{\rm audited}},\qquad
M_{\rm tag}=\frac{N_{\rm missing\ tag}}{N_{\rm eligible\ docs}}.
$$

N_fired: 규칙이 실제 발동한 요청 수, N_eligible: 해당 입력 표기를 가진 적용 후보 요청 수, N_wrong: 독립 감사에서 의미/범위가 잘못된 발동 수, N_audited: 감사한 발동 수, N_missing tag: 태그가 없어 평가에 누락된 대상 문서 수, N_eligible docs: 독립적으로 해당 문맥 대상이라고 판단한 문서 수. 단위는 각각 요청 또는 문서(건), 지표는 0~1 비율이다. 분모가 0이면 NA. 감사를 표본으로 했다면 표본 선정 방법을 같이 기록한다.

한 번의 검색에 여러 규칙이 발동하면 규칙별 요청 수의 합은 전체 요청 수와 다를 수 있다. 적용 방향·언어·과거/현행 검색 의도별로 층화한다. 검색 지연(ms), 결과 없음 비율, 재검색 비율, 사용자 선택/보류도 함께 관측하되 독립 정확도 지표와 혼동하지 않는다.

운영 및 판단 도구의 선례: https://docs.opensearch.org/latest/search-plugins/search-relevance/using-search-relevance-workbench/ ; https://docs.opensearch.org/3.9/search-plugins/search-relevance/judgments/ ; https://docs.coveo.com/en/1611 .

### 7.3 TAKT 연구 도서관에 특화한 적용

프로젝트가 제시한 물류·공장·공통 물리 개요(00-PROJECT-BRIEF.md, 01-FACTORY-SIM-BRIEF.md, 02-COMMON-ENGINE-BRIEF.md)는 내부 잠정 자료다. 다음은 그 개요의 어휘를 적용 예시로 사용한 것이며 외부 검증 결과가 아니다. 국제 표준과 내부의 의미가 동일하다고 가정하지 않는다.

| 검색 대상 예 | 관리 방식 |
|---|---|
| 작지 ↔ work order | 번역/약칭이 실제 동일한 내부 작업 지시 개념인지 확인 후 양방향 후보 허용. 수량·due tick 등 조건은 원문 보존. |
| 정시율 ↔ OTIF | 내부 정의의 분모와 완료 조건을 먼저 읽는다. 이름만 보고 다른 기관의 OTIF 정의를 자동 적용하지 않는다. |
| 빈 복귀 ↔ empty return to hub | 목적지가 hub인지와 강제 복귀 여부를 명시. 단순 empty travel과 같은 개념이라고 확정하지 않는다. |
| 머무름 ↔ no forced return | 정책 레버의 버전 및 당시 적용된 조건을 함께 기록. 단순 정지·대기와 검색 동치로 만들지 않는다. |
| DUV 노광 ↔ DUV exposure | 산업 표준/문서의 용어 정의와 문맥을 확인. 약어가 등장한 모든 문서를 현재 공정과 동치라고 판정하지 않는다. |
| intensity ↔ irradiance | 물리량, 단위, 구간, 유효 시점을 보존. 구표기 자동 확장은 특정 의미에 제한하고 다른 광학량과 섞지 않는다. |
| 잠정/채택/기각/미해결 | 결정 상태이며 동의어 확장 대상이 아니다. 정확한 상태와 버전으로 조회. |
| 계측 ↔ measured evidence | 측정치와 시뮬레이터 계산, 설명, 추정치의 출처를 구별; 같은 숫자나 표기가 등장해도 증거의 종류를 바꾸지 않는다. |

이 표는 프로젝트 자료에 대한 설계 제안이다. 용어와 개념을 분리하는 표준 및 예외 있는 실제 명칭 변경에서 얻은 일반 근거: https://www.iso.org/standard/79077.html ; https://www.iso.org/files/live/sites/isoorg/files/developing_standards/docs/en/Guidelines%20for%20coding%20ed.2.1.pdf ; https://learn.microsoft.com/en-us/entra/fundamentals/how-to-rename-azure-ad .

권장 순서:
1. 원문을 보존하며 표준/벤더/사내 정의의 버전이 있는 개념 카탈로그를 만든다.
2. 정확한 이름 변경, 특정 의미에서 폐기, 약어 다의, 부분 대응, 단순 관련의 관계 타입을 승인한다.
3. 하나의 기존 검색 설정과 비교 팔을 만들어 실제 분석 결과 및 규칙 발동 로그를 저장한다.
4. 내부 문서 및 공개 자료의 독립 판단을 별개로 구축한다. 내부에서 과거/현행, 한영, 계측/주장 상태에 대한 보류 집합을 만든다.
5. 문서 회수와 주장–근거 성공을 별개로 판정하고, 기준을 통과하지 못하면 자동 확장하지 않고 후보 안내만 제공한다.
6. 배포 후 규칙별 오류를 감시하고 롤백 가능한 사전 버전을 유지한다.

순서는 내부 설계 제안이다. ISO/NISO 용어 관리, OpenSearch의 평가 구성 및 Microsoft 평가 지침이 구현 선례다. https://www.niso.org/standards-committees/iso-25964 ; https://docs.opensearch.org/latest/search-plugins/search-relevance/using-search-relevance-workbench/ ; https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators .

## 8. 조사 한계 및 최종 판정

- [확립] 표준기관이 용어의 지위와 의미를 구별하고, 제품이 방향·확장·치환을 구현한다는 근거는 있다.
- [관행] 실제 명칭 변경 지침에는 예외와 이전 문서의 처리가 있으며, 기업 검색에서 통제 어휘 확장을 적용하는 관행과 그 손익을 관측한 사례가 있다.
- [사례] Lundbeck의 10개 과제에서 과제별 평균 재현율 +47.4pp, 정밀도 −9.4pp는 원문 표의 재계산이다. 방향성 자체의 효과량은 아니다.
- [미검증] 제조·물류 한영 문헌에서 구/정식 양방향 독립 qrels, 방향별 최적 가중치와 허용 한계, 정식 명칭으로의 일괄 치환과 원질의 보존 비교의 실제 독립 수치: not found.
- [미검증] 공개 원주제 qrels를 새 구/정식 변형에 전이하는 것은 독립적인 의미 동등성 판단 및 풀 추가 판단 전에는 확정할 수 없다. 실제 전체 코퍼스 평가와 새 인적 판단은 수행하지 못했다. 공개 다운로드 시도는 실행 환경의 DNS 제약으로 실패했다.
- [한계] 유료 표준 전문 및 일부 PDF 시각 캡처를 확인하지 못했으며, 공개 초록·텍스트를 넘어 강제 규정을 추정하지 않았다. 제품의 한도는 조회 시점의 문서 내용이며 향후 변경될 수 있다.
- [제안] 채택 판단은 독립 보류 집합에서 B0, S, REP, U, A, G의 양방향 성능과 엄격한 주장–근거 보존을 비교한 이후 내린다. 가상 보류 사례의 역방향 A는 예시 계약을 실패했다.

최종 결론: 비대칭 확장은 기술적인 실행 능력과 의미 관리 차원에서 충분한 실무 선례가 있다. 그러나 이를 보편적 검색 품질 우위로 확정할 수 없다. 현장에서 실제로 필요한 것은 **개념별/의미별 용어 관리 + 방향별 명시적인 검색 동작 + 독립적인 두 단계 평가**이다. 이번 관점에서는 특히 폐기 상태의 범위, 치환과 확장의 차이, 문맥 태그 오류, 기업 실무에서의 정밀도 손실을 판정 계약에 추가해야 한다.

## 9. 이 관점이 우리 사례에 바꾸는 것 → 근거 URL

| 변경 권고 | 근거와 한계 | 직접 출처 URL |
|---|---|---|
| 개념·정의·표기·권장/허용/폐기 상태를 별도 저장하고 용어 교환 포맷 검토 | ISO 용어 관리; IR 성능 보장 아님 | https://www.iso.org/standard/79077.html ; https://www.iso.org/standard/62510.html ; https://www.niso.org/standards-committees/iso-25964 |
| 특정 의미의 deprecatedTerm을 전역 동의어로 처리하지 않음 | 실제 ISO/IEC 표준 코딩 예 | https://www.iso.org/files/live/sites/isoorg/files/developing_standards/docs/en/Guidelines%20for%20coding%20ed.2.1.pdf |
| 반도체/제조/IT의 각 용어 정의와 판을 확인하고 사내 정의를 별도로 유지 | 산업 표준 개발 및 용어 관리 관행 | https://www.semi.org/en/products-services/standards/developing-technical-standards ; https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard ; https://terms.tta.or.kr/main.do |
| 이름 변경은 예외 및 원문 이력을 보존 | Microsoft 실제 전환 지침 | https://learn.microsoft.com/en-us/entra/fundamentals/new-name ; https://learn.microsoft.com/en-us/entra/fundamentals/how-to-rename-azure-ad |
| 원표기 보존형 확장과 치환을 반드시 분리 시험 | 벤더의 실제 동작 차이 | https://docs.coveo.com/en/1442/ ; https://docs.coveo.com/en/3405 ; https://learn.microsoft.com/en-us/azure/search/search-synonyms |
| 사전 상한·분석기·필드별 적용·간접 매칭을 계약 테스트 | 제품 제약; P/R 목표값이 아님 | https://learn.microsoft.com/en-us/azure/search/search-limits-quotas-capacity ; https://support.algolia.com/hc/en-us/articles/14321080036497-Is-there-a-limit-for-Synonyms ; https://support.algolia.com/hc/en-us/articles/32956629326737-Why-does-my-rule-not-trigger-for-indirect-synonym-plural-matches ; https://docs.opensearch.org/latest/analyzers/token-filters/synonym-graph/ |
| 회수율 개선만으로 승인하지 않고 방향별 정밀도 및 문맥 누락을 함께 평가 | 기업 EDMS 사례의 회수/정밀도 손익; 방향성 독립 효과는 미확인 | https://www.issi-society.org/media/1054/peteringwersen.pdf |
| NASA/SEMI/IATE를 후보 용어집으로 쓰되 검색 qrels로 사용하지 않음 | 기술·다국어 용어 데이터; 독립 판단 없음 | https://www.sti.nasa.gov/nasa-thesaurus/ ; https://data.nasa.gov/dataset/nasa-thesaurus ; https://data.europa.eu/data/datasets/iate?locale=en ; https://www.semi.org/en/products-services/standards/developing-technical-standards |
| 실제 명칭 변경을 포함한 공개 원주제 평가와 별도의 쌍 판단 구축 | TREC-COVID 원주제 qrels와 WHO 이름 구분; 새 변형은 미판정 | https://ir.nist.gov/trec-covid/data.html ; https://ir.nist.gov/trec-covid/data/qrels-covid_d5_j0.5-5.txt ; https://huggingface.co/datasets/BeIR/trec-covid ; https://www.who.int/emergencies/diseases/novel-coronavirus-2019/technical-guidance/naming-the-coronavirus-disease-%28COVID-2019%29-and-the-virus-that-causes-it |
| 특허 탐색·과거 근거 탐색은 넓은 후보와 엄격한 판단을 분리 | USPTO 검색 전략 및 기술 특허 자료; 인용은 독립 관련성 판단과 다름 | https://www.uspto.gov/patents/search/patent-search-strategy ; https://www.uspto.gov/web/offices/pac/mpep/s904.html ; https://researchdata.tuwien.ac.at/records/s7jbf-nzp35 |
| B0/S/REP/U/A/G 비교, 독립 보류 및 규칙 롤백 도입 | 검색 평가 작업대의 실제 구성과 본 보고서의 가상 반례 | https://docs.opensearch.org/latest/search-plugins/search-relevance/using-search-relevance-workbench/ ; https://docs.opensearch.org/3.9/search-plugins/search-relevance/judgments/ ; https://docs.coveo.com/en/1611 |
| 질의–문서와 주장–근거의 독립 평가 및 조건/판 보존 | RAG 검색/답변 평가 분리 선례; 내부 독립 성능 not found | https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://docs.databricks.com/aws/en/ai-search/retrieval-quality |
