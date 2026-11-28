---
id: K102-webgpt-practice
question_id: K102
domain: knowledge-retrieval
source: webgpt-practice
title: 관측 누락을 지식 그래프에 기록하는 방법
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-ontology-mapping-20261128.md — 빠진 간선이 문서에만 존재
---
# K102 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K102 연구 보고서 — 누락 의심 관계의 등록·검토·승격·철회: 현장 실무, 표준과 벤더 관점

조사 기준일: 2026-11-29. 일반 채팅에서 웹 검색 및 공개 원문 확인. Deep Research 미사용.

## 0. 결론: 누락은 작업 대상으로 등록하고, 확정 관계는 검토를 통과한 경우에만 생성한다

**조건부 채택 권고.** 가장 직접적인 산업 근거는 새로운 관계를 자동으로 사실화하는 링크 예측의 정확도가 아니라, 이미 기록한 관계를 다시 검토해야 하는지를 추적하는 요구사항 관리 제품의 suspect/validity 기능, 형상관리 및 위험분석 표준, 그리고 후속 증거를 받아 명시적으로 판단을 변경하는 규제·큐레이션 운영이다.

| 근거의 수준 | 실제 관행과 이번 질문에 주는 함의 | 원문 URL |
|---|---|---|
| 확립: 표준의 목적 | 형상관리·요구사항 관리·FMEA는 변화하는 형상, 요구사항, 위험과 조치를 관리하는 틀을 제공한다. K102용 가설 객체 스키마나 효과 크기를 규정하지는 않는다. | https://www.iso.org/standard/10007 ; https://www.iso.org/standard/72089.html ; https://webstore.iec.ch/en/publication/26359 |
| 관행: 요구사항 관리 벤더 | IBM DOORS Next의 링크 타당성, PTC RV&S의 suspect trace는 변경된 요구사항과 링크를 검토 대상으로 표시한다. 이미 존재하는 링크의 유효성 검토이며 누락 링크의 존재 증명과 다르다. | https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity ; https://support.ptc.com/help/windchillrvs/r13.1.0.0/en/IntegrityHelp/client_docs_managing_suspect_trace_relationships.html |
| 관행: 위험 신호 관리 | EMA·FDA는 안전성 신호를 조사 대상으로 공개하고 이후 조치, 추가 검토, 조치 불필요 등의 판단을 기록한다. 신호만으로 인과관계를 확정하지 않는다. | https://www.ema.europa.eu/en/human-regulatory-overview/post-authorisation/pharmacovigilance-post-authorisation/signal-management ; https://www.fda.gov/drugs/fda-adverse-event-monitoring-system-aems/new-safety-information-or-potential-signals-serious-risks-identified-fda-adverse-event-monitoring |
| 관행과 실증: 임상 변이 큐레이션 | ClinVar에는 개별 제출자의 판단, 집계 판단, 검토 수준, 상충 및 정정 이력이 존재한다. 실제 실험실 간 재분류 및 상충 해결 사례도 보고된다. | https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/ ; https://www.ncbi.nlm.nih.gov/clinvar/docs/review_status/ ; https://doi.org/10.1038/gim.2017.14 |
| 논쟁·미확립 | 동일한 데이터·버전·근거·질의 조건을 보존한 강한 기준 시스템보다, 별도의 주장 객체가 제조 시뮬레이션 연구 도서관의 질의 오류를 더 줄이는지: not found. | 비교 설계는 본 보고서 6절. 인접 구현: https://learn.microsoft.com/azure/azure-sql/temporal-tables |

핵심은 **의심(suspect), 검토 중(pending), 증거 지지/반대, 승인된 관계(accepted), 철회(retracted), 대체(superseded)를 하나의 Boolean 값으로 합치지 않는 것**이다. 이는 위 운영 선례에서 도출한 K102 제안이며, 특정 표준의 필수 필드 목록이라고 주장하지 않는다. 특히 기존 링크의 유효성 검토와 아직 존재하지 않는 링크의 후보 생성은 별도 업무여야 한다. IBM 문서 자체도 링크 타당성 기능이 링크가 반드시 존재해야 하는지 또는 링크 유형 자체가 올바른지를 평가하는 것이 아니라고 구별한다. https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity

### 0.1 범위·전제·중복 회피

- GitHub master의 기존 일반 조사 원문을 먼저 읽었다. 원문 blob SHA: 45587077067e2f49b9f547e2d2a735a60158248b. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K102/webgpt.md
- 기존 조사에서 이미 다룬 OWL/SPARQL의 부정 표현, PROV, SKOS, AMIE, 결측·PU 학습, truth maintenance, Wikidata, EMERGE, OGB, SciFact, FEVER, MIRACL, 의약 그래프 예측 및 RECOVERY 사례를 재서술하기보다, 새로운 공식 운영 문서와 공개 운영 이력을 중심으로 조사했다. 평가의 공통 분모와 정의는 연결을 위해 필요한 부분만 사용한다.
- [확립] = 공개 표준 범위 또는 공식 제품/기관 문서에서 확인한 사실, [관행] = 특정 운영 주체에서 실제 사용한다고 문서화한 절차, [실측] = 출판된 연구/공식 집계의 해당 표본 수치, [한계] = 외삽 불가·상충·직접 효과 미확인, [제안] = 이번 연구 도서관에 적용할 설계. 출처가 제안을 직접 검증했다는 의미는 아니다.
- 시스템은 이중언어 문서, 의사결정 그래프, 조건식, 측정 결과, 과거 정의 버전을 가지며, 담당자가 후보 승인 권한을 가진다고 가정했다. 특정 DB·벤더 제품의 도입이나 특정 라이선스 구매를 전제하지 않는다.
- 유료 표준은 공식 공개 설명의 범위를 벗어난 조항·의무·수치를 단정하지 않는다. ISO/IEC/SEMI/AIAG-VDA의 유료 전문 대조: not found(이번 조사에서 확보하지 못함). EMA의 일부 PDF는 텍스트 검색 결과와 원문 텍스트를 확인했으나 페이지 이미지 요청이 HTTP 429로 실패했다. 표의 시각적 원본 대조는 완료하지 못했다. 임상·보안 사례는 운영 자료 관리의 비유이지 해당 분야 조언이나 제조 물리 모델에 대한 직접 검증이 아니다.
- 공개 자료의 전체 덤프 다운로드, 해시 계산 및 독립 심사자 고용은 수행하지 않았다. 실제 K102 독립 심사 정답 자료와 실제 제조 도서관 오류 감소율: not found. 6절의 소형 비교는 공개 운영 사례를 표로 재구성한 결정론적 재현 계산이다.

## 1. (a) 운영 정의: 어떤 누락 의심을 기록하며 언제 무엇을 알고 있었는가

### 1.1 표준과 제품에서 관리하는 단위의 비교

| 표준·공식 문서, 발행자 및 연도 | 확인된 대상 | K102 적용 및 경계 | 원문 URL |
|---|---|---|---|
| ISO 10007:2017, ISO, Quality management — Guidelines for configuration management | 개념에서 폐기에 이르는 수명주기의 형상관리 지침 | 변경의 단위가 버전 있는 관계/결정이라는 설계 근거. 후보의 통계적 참 확률을 정의하지 않는다. | https://www.iso.org/standard/10007 |
| ISO/IEC/IEEE 29148:2018, Systems and software engineering — Life cycle processes — Requirements engineering | 요구사항 공학 프로세스와 정보 항목 | 요구사항→결정→검증 결과 추적에서 버전 및 정보 항목을 보존할 근거. 구체 조항은 not found. | https://www.iso.org/standard/72089.html |
| IEC 60812:2018, IEC, FMEA/FMECA | 고장 모드·원인·영향 및 분석의 계획, 수행, 문서화, 유지; 위험 우선순위; 데이터베이스 등 여러 형식 | 가능한 원인·영향과 관측된 실제 원인·영향을 구분. FMEA 항목은 실제 고장 발생 사실과 다르다. | https://webstore.iec.ch/en/publication/26359 |
| ISO 8000-61:2016, ISO, Data quality management: process reference model | 데이터 품질 관리의 프로세스 참조 모델 | 의심 관계 검토를 일회성 정리 작업이 아니라 반복 프로세스로 관리. | https://www.iso.org/standard/63086.html |
| ISO/IEC 25012:2008, Data quality model | 구조화 데이터의 내재적/시스템 의존적 품질 특성 15개 | 데이터 자체 품질과 검색·운영 시스템 품질을 별도로 평가. | https://committee.iso.org/standard/35736.html |
| NASA-STD-7009B, 2024, NASA, Standard for Models and Simulations | 모델·시뮬레이션에 대한 통일적 실무와 프로젝트별 수용 기준, 승인 권한 | 측정·검증 결과와 수용 계약의 독립 기록. NASA 기준을 모든 산업의 법적 의무나 정확도 보증으로 이식하지 않는다. | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
| ISO 14224:2016, ISO | 석유·석유화학·천연가스 산업 장비의 신뢰성·정비 데이터 수집 및 교환, 장비·고장·정비 데이터 | 장비의 상태·고장·정비를 별개 기록하는 선례. 반도체·물류용 관계 스키마 표준은 아니다. 실험실·제조 시험 및 직접 비용 등 범위 밖 항목 유의. | https://www.iso.org/standard/64076.html |
| SEMI E10, SEMI, RAM and Utilization | 제조장비 신뢰성·가용성·정비성 및 활용 지표의 정의와 측정 | 장비 시간 상태와 가동/고장 지표의 분모를 고정하는 분야 선례. 공개 판매 페이지에서 규격판의 상세 수식은 not found. | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |

**[제안]** 누락 의심 관계를 승인 그래프의 빈 칸이 아니라 별도의 검토 단위로 정의한다. 관계 후보 자체와 검토 작업을 구별한다. 예를 들어 '배송 정책 D가 정지 비용을 줄인다'는 후보 h이고, 해당 후보에 대한 독립 실행 재현은 검토 작업 w이다. 한 후보를 여러 번 검토할 수 있다.

$$
h=(id,s,p,o,\pi,c,v_0,v_1,\theta)
$$

| 필드 | 운영 의미 | 형식·단위 |
|---|---|---|
| id | 변경되지 않는 주장 식별자, 개정은 별도 revision | 문자열 |
| s,p,o | 주체·술어·객체; 객체는 다른 주장 또는 측정 값도 가능 | ID 또는 수치 |
| \pi | 명제의 극성 | +/−, 무차원 |
| c | 적용 조건과 범위 | 모델/정책/판/장비/레시피/시나리오/상태의 조건식 |
| v0,v1 | 대상 관계의 적용 유효 기간, 반개구간 | UTC 일시 또는 명시한 시뮬레이션 시간(초, 틱) |
| \theta | 측정 정의, 분모, 단위, 비교 기준, 수용 조건 | 해당 물리량/비용 단위 또는 무차원 |
| revision | 새로운 증거 또는 정정으로 생성한 개정 | 버전 ID·해시 |
| suspect_reason | 누락을 의심하게 된 관측 | 실패 질의, 변경 영향, 상충 자료, 요구 추적 공백, 계측 결과 등 |
| decision/evidence state | 검토 업무 상태와 증거 판정 별도 | 코드 |
| provenance | 원본 자료, 생성 주체, 독립 출처 그룹 | URL·페이지·해시·실행 ID 등 |

구체 필드는 ISO 형상관리, IEC 위험 분석, IBM 링크 관리와 NASA 시뮬레이션 수용 기준에서 착안한 설계다. 위 수학적 튜플 자체는 표준 규정이 아니다. https://www.iso.org/standard/10007 ; https://webstore.iec.ch/en/publication/26359 ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009

### 1.2 관찰 단위와 정보 가용 시점

[제안] 질의, 주장, 증거 및 조치의 평가 단위를 따로 지정한다.

| 업무 | 관찰 단위 | 분모·기록 |
|---|---|---|
| 문서 탐색 | (질의 의미 ID, 언어, 문서@버전, as-of 시점) | 독립 판정한 query–document 쌍; 한영 번역을 별도 사용자 시험으로 기록하되 통계적 의미군은 동일 |
| 증거 탐색 | (주장@개정, 증거@버전, 범위, as-of 시점) | 독립 판정한 claim–evidence 쌍; 동일 원 보고서의 번역과 요약은 원천 군집 하나 |
| 관계 검토 | (주장 ID, 개정, 검토 이벤트 ID) | 검토 대상 후보 수, 최초 후보와 재검토 횟수 따로 집계 |
| 측정 증거 | (장비/모델, 실행 ID, 상태, 구간, 측정 변수, 계측법) | 실행 수, 기계시간, 기회 수 등 명시. 표본·센서점 수를 독립 실험 수와 혼동하지 않음 |
| 시뮬레이션 결정 | (판, 모델/정책 버전, 결정 시간, 선택지, 시드 또는 실행 쌍) | 독립 실행/실행 쌍 및 관계 범위, 비용 단위 |
| 변경 영향 | (변경 ID, 종속 관계, 영향 질의 의미군) | 영향을 받아야 하는 관계와 영향을 받지 않아야 하는 대조 관계 |

정보 가용 시점은 원 사건 발생 시점과 다르다. SQL Server의 system-versioned temporal table은 현재 행과 이력 행을 유지하며, AS OF 조건으로 그 시스템 시점의 행을 조회한다. Microsoft 공식 문서의 조건은 다음과 같다. https://learn.microsoft.com/azure/azure-sql/temporal-tables

$$
\mathrm{SysStart}\le t <\mathrm{SysEnd}
$$

단위는 해당 데이터베이스의 UTC 시스템 시각이다. 같은 트랜잭션 내 변경에서 유효기간 길이가 0인 이력 행은 일반 temporal query에서 필터링될 수 있다는 운영상 제한도 문서에 있다. 시스템 이력 자체가 원 자료의 관측 시각, 공개 시각, 근거 가용 시각을 보장하지는 않는다. https://learn.microsoft.com/azure/azure-sql/temporal-tables

따라서 K102에서는 다음 필드를 따로 관리한다.

$$
I(t)=\{x:\operatorname{availableAt}(x)\le t,\quad
\operatorname{authorized}(x,t)=1\}
$$

x는 문서, 그래프, 계측 로그, 당시 용어집, 허용 조치, 모델 또는 수용 계약이며 t는 판단 기준 UTC 시각이다. authorized는 그 시점의 접근 및 사용 권한을 충족하면 1인 지시변수다. 데이터 소급 수집은 해당 과거에 실제로 사용 가능했는지 확인하기 전에는 I(t)에 넣지 않는다. 변경 기록에는 event_time, observed_at, published_at, available_at, recorded_at, adjudicated_at, valid_from/to를 나눈다. 이것은 SQL 이력 관리 및 NASA 수용 절차와 호환되도록 설계한 제안이다. https://learn.microsoft.com/azure/azure-sql/temporal-tables ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009

### 1.3 한영 용어·조건의 실제 관리

[확립] ISO 704:2022 Terminology work — Principles and methods는 개념과 명칭을 다루며, ISO 30042:2019 TBX는 용어 자원 교환을 위한 메타모델이다. 두 문서의 공식 설명이 확인되며 제조 현장용 특정 번역 사전은 제공하지 않는다. https://www.iso.org/standard/79077.html ; https://www.iso.org/standard/62510.html

[제안] 문서 색인에 ko/en 용어, 개념 ID, 정의 버전, 유효기간, 대체 관계, 번역 검토 상태를 둔다. 구용어와 신용어가 동일 개념인지, 명칭 변경인지, 분모·공정 범위가 달라졌는지 독립 검토한다. 예를 들어 지표 이름이 같아도 종료 시점에 열린 작업의 처리 조건이 달라지면 서로 다른 지표 정의 버전으로 취급한다. 이는 공급된 내부 상황을 참고한 예시이며 실제 구현 결함의 확정 판정이나 공개 검증 수치가 아니다. 공개 근거: not found.

## 2. (b) 방법론 — 실무에서 결측·부정·경쟁 설명을 처리하는 방식

### 2.1 벤더의 suspect link: 추적 링크가 있다고 신뢰할 수 있는 것은 아니다

IBM Engineering Lifecycle Management 7.1.0 공식 문서에서 link validity는 연결 양 끝의 리소스 내용이 링크 관계를 만족하는지를 판단하는 기능이다. 기존 링크의 타입이나 링크의 존재 필요성 자체를 판정하지 않는다. 링크의 타당성 상태에는 valid, invalid, suspect가 있으며 서비스 또는 리소스 접근이 불가능한 상황에서는 unknown이 나타날 수 있다. 의심 상태는 변경 영향의 검토를 요구하는 신호이며 관계의 거짓 단언이 아니다. https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity

DOORS Next 7.1.0은 선택한 속성과 그 값을 사용한 validity profile을 비교하여 형상 사이에서 상태를 재사용할 수 있다. 프로파일이 달라지면 검토 대상이 된다. 모든 변경이 의미적 변경인 것은 아니며 제품 업그레이드 후 첫 저장에서 상태가 달라질 수 있는 경우도 문서화돼 있다. https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=projects-link-validity

PTC Windchill RV&S 13.1.0.0의 suspect trace는 관리자 설정에 따라 상류 항목 변경이 하류 추적에 영향을 주었다고 표시한다. 담당자는 조사 후 의심 표시를 해제한다. 관리 기능은 제품 클라이언트·설정에 의존한다. Windchill 13.1.2.0 문서도 allocate/satisfy/implement 등 추적 관계와 suspect 표시를 보여준다. https://support.ptc.com/help/windchillrvs/r13.1.0.0/en/IntegrityHelp/client_docs_managing_suspect_trace_relationships.html ; https://support.ptc.com/help/windchill/r13.1.2.0/en/Windchill_Help_Center/parts/PMRequirementsTable.html

[제안] 이 관행을 다음과 같이 이식한다. e는 기존에 판정된 관계, R은 기존 버전, S는 새 버전이다. P는 의미를 좌우한다고 미리 정한 속성 집합이다.

$$
F_e(R)=\bigl(p,\operatorname{profile}_P(s,R),
\operatorname{profile}_P(o,R),c,\theta,\operatorname{ruleHash}(R)\bigr)
$$

$$
\operatorname{reviewNeeded}(e,R,S)=\mathbf1[F_e(R)\ne F_e(S)].
$$

프로파일은 정규화한 값 또는 그 해시이고, 결과는 무차원 0/1이다. 실제 비교 필드는 관계 종류에 따라 사전 지정한다. 변경이 없는 경우라도 새로운 반대 증거, 사용 목적 변경, 출처 철회는 재검토를 유발해야 하므로 이 식은 변경 탐지의 일부다. 동일 해시가 타당성을 증명하지 않으며, 프로파일 밖 변경을 놓칠 수도 있다. 해시와 정규화 규칙은 K102 제안이며 IBM의 내부 알고리즘과 동일하다고 주장하지 않는다.

누락 후보는 별도 식으로 관리한다.

$$
\operatorname{candidate}(h,t)=\mathbf1[\operatorname{trigger}(h,I(t))=1
\land \operatorname{accepted}(h,I(t))=0].
$$

trigger는 관측 가능한 발생 사유가 있을 때 1, accepted는 그 범위와 시점의 승인 뷰에서 관계가 성립할 때 1이다. 후보 생성기에 규칙·LLM·그래프 탐색을 사용할 수 있으나 그 점수로 자동 승인하지 않는다. 누락 후보 생성의 정확도와 생산 환경 개선 수치는 위 벤더 문서에서 not found.

### 2.2 부정과 결측: OPC UA의 품질·시각 정보에서 배우는 것

[확립] OPC Foundation의 OPC UA Part 4, §7.11 DataValue에는 값과 StatusCode, sourceTimestamp, serverTimestamp가 포함된다. StatusCode의 품질은 Good, Uncertain, Bad로 구별한다. 오류 상태에서는 값 사용에 제한이 있고, sourceTimestamp와 serverTimestamp는 다른 의미를 가진다. 서버가 상태 정보를 제공하지 못하는 경우의 기본 처리 등 세부 규칙이 있다. 따라서 Good도 독립적인 물리적 진실 판정을 뜻하지 않는다. https://reference.opcfoundation.org/specs/OPC-10000-4/7.11

Part 8 데이터 접근 문서는 장치·통신 상태 등에 따른 품질 코드를 구체화한다. https://reference.opcfoundation.org/specs/OPC-10000-8/7.3 ; https://reference.opcfoundation.org/specs/OPC-10000-8/a-3-2

[제안] 관계에 대해 다음을 별개 코드로 보존한다.

| 상황 | 표기 | 승인 그래프 처리 |
|---|---|---|
| 해당 범위에서 시험 또는 조회하지 않음 | not_observed | 사실·부정 간선 모두 만들지 않음 |
| 센서/검색/서비스 접근 실패 | unavailable | 원인 및 실패 시점 보존, 결측을 음성 증거로 사용하지 않음 |
| 이전 값만 존재하고 현재 상태 미검증 | stale | 과거에는 참일 수 있으나 현재 자동 적용 금지 |
| 설계상 측정 기회가 없음 | not_applicable | 해당 조건에서 정의되지 않음, 분모에서 제외한 수 기록 |
| 범위를 고정한 적절한 시험에서 관계가 부정됨 | negative_evidence | 시험 범위 및 검출 한계와 함께 반대 근거로 저장 |
| 승인 전의 누락 의심 | conjecture | 후보 뷰에서만 표시 |
| 증거가 상충 | conflict | 양쪽 원천과 방법 차이 표시 |
| 확정 관계의 유효성 재검토 필요 | suspect | 업무 상태이며 참/거짓의 판정과 분리 |

실제 제조 현장 표준의 상태 코드를 그대로 복사한 것이 아니라 데이터 품질과 주장의 진실 판정을 분리하려는 설계다. 출처: https://reference.opcfoundation.org/specs/OPC-10000-4/7.11 ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity

관측 기회 N개를 먼저 정의하고 다음을 보고한다.

$$
C_{\mathrm{obs}}=\frac{n_{\mathrm{usable}}}{N},\qquad
\hat q=\frac{n_{+}}{n_{\mathrm{usable}}}.
$$

N은 해당 판/장비/관계에 대해 시험 가능한 기회 수, n_usable은 적절한 조건·품질·시점으로 실제 판정 가능한 관측 수, n_+는 그중 양성 관측 수이다. 두 값 모두 무차원이며 n_usable=0이면 두 번째 값은 정의되지 않는다. 미관측의 참·거짓을 전혀 알 수 없다고 할 때, 전체 N개에 대한 양성 비율의 단순 최악 경계는 다음과 같다.

$$
\frac{n_+}{N}\le q_{\mathrm{all}}\le
\frac{n_++(N-n_{\mathrm{usable}})}{N}.
$$

이는 표본의 산술적 부분식별 경계이며 확률 신뢰구간이나 실제 발생률의 추정치가 아니다. 표본 선정이 편향됐으면 외부 모집단으로 일반화할 수 없다. K102 제안으로서, 실제 기록률·누락률: not found. 품질코드·상태/분모 분리의 운영 근거는 위 OPC UA 문서 및 SEMI E10이다. https://reference.opcfoundation.org/specs/OPC-10000-4/7.11 ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization

### 2.3 경쟁 원인: FMEA가 기록하는 것은 가능한 고장 모드이지 이미 증명된 원인이 아니다

[확립] IEC 60812:2018은 가능한 고장 모드의 영향 및 원인, 위험의 우선순위와 유지되는 분석을 다룬다. AIAG와 VDA의 공동 2019 FMEA Handbook 공식 소개는 준비·구조·기능·고장·위험·최적화·결과 문서화의 7단계 접근과 Action Priority(AP)를 제시한다. https://webstore.iec.ch/en/publication/26359 ; https://blog.aiag.org/its-here...claim-your-copy-of-the-new-aiag-vda-fmea-handbook-today ; https://blog.aiag.org/new-aiag-vda-fmea-handbook-and-trainings-available

전통적인 Risk Priority Number의 산술 구조는 다음과 같다.

$$
RPN=S\times O\times D.
$$

S=severity(심각도), O=occurrence(발생 등급), D=detection(검출 등급)인 순위형 점수다. 모두 무차원이며 이 곱은 고장 확률 또는 금전 손실의 물리적 기대값이 아니다. IEC 공식 설명은 RPN 대안 및 criticality matrix도 다룬다. AIAG/VDA는 AP라는 우선순위 체계를 사용한다. 해당 라이선스 표의 상세 점수 구간, 산업별 기본값: not found(유료 전문 미확보). https://webstore.iec.ch/en/publication/26359 ; https://blog.aiag.org/new-aiag-vda-fmea-handbook-and-trainings-available

[제안] 후보의 우선순위와 사실성을 별도 저장한다. 한 증상에 대해 장비 마모, 레시피, 환경, 계측 실패, 물류 지연 등 복수의 가능한 설명을 둔다. 같은 원천 실행의 동시 발생은 인과 확정이 아니다. 대안 설명을 비교할 때는 수용 조건이 고정된 조치 실행 쌍으로 직접 비교한다.

$$
d_i=Y_{i,\mathrm{intervention}}-Y_{i,\mathrm{control}},\quad
\bar d=\frac{1}{n}\sum_{i=1}^n d_i.
$$

i는 사전 지정한 독립 시드 쌍/실험 쌍, n은 적격 쌍 수, Y는 합의된 결과 지표이며 d와 Y는 동일한 단위(예: 정지 비용 단위, 초, 개수, %p)다. n은 센서 샘플 수가 아니다. 비용과 품질 지표를 동시에 보고하되 범위나 조건이 다른 쌍을 합치지 않는다. NASA의 모델·시뮬레이션 수용 및 사용 목적 관리, IEC의 위험 관리에서 도출한 K102 검증 방법이다. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://webstore.iec.ch/en/publication/26359

장비 고장 관계의 빈도를 주장하려면 노출 분모를 별도 보존한다. 단순 시험용 발생률은 \lambda=n_f/T_{\mathrm{risk}} (고장 건/기계시간), 기회당 관측 빈도는 n_f/N_c (고장 건/사이클)로 정의한다. n_f는 동일 고장 정의로 중복 제거한 관측 수, T_risk는 고장 위험에 노출된 시간(h), N_c는 노출 기회 수이다. 이를 규격의 정확한 MTBF 정의로 주장하지 않는다. SEMI E10 및 ISO 14224의 분야별 상태·고장·정비·활용 측정이 분모 관리의 근거이고, 제조 라인에 맞는 상태 매핑은 별도 작업이다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.iso.org/standard/64076.html

### 2.4 규제기관 안전성 신호: 의심에서 판단까지, 그리고 다시 변경

[관행] 유럽 의약품청(EMA)은 signal management로 안전성 신호를 검증·평가하고 PRAC의 권고를 공개한다. 새로운 신호는 기존 자료에 대한 추가 요청, 추가 조치, 조치 불필요 등의 결과가 가능하다. 2013년 9월 이후 PRAC 권고 개요가 공개되고, 2015년 1월 이후 해당 신호에 따른 제품정보 변경 문안의 다국어 공개도 안내된다. 이것은 후보 기록, 검토, 승인 조치와 언어별 표현을 분리한 실제 운영 선례다. https://www.ema.europa.eu/en/human-regulatory-overview/post-authorisation/pharmacovigilance-post-authorisation/signal-management ; https://www.ema.europa.eu/en/human-regulatory-overview/post-authorisation/pharmacovigilance-post-authorisation/signal-management/prac-recommendations-safety-signals

영국 MHRA의 pharmacovigilance procedures는 검증된 신호가 후속 분석을 필요로 하며, 확증/반박이 이루어진 신호의 안전성 보고도 다루는 절차를 공개한다. 미국 FDA 역시 과거 FAERS 분기별 신호와 조치 이력 및 AEMS의 잠재적 신호·새 안전정보를 공개한다. 신호 존재가 인과관계 또는 실제 위해의 최종 확정을 의미하지 않는다. https://www.gov.uk/government/publications/guidance-on-pharmacovigilance-procedures/guidance-on-pharmacovigilance-procedures ; https://www.fda.gov/drugs/fdas-adverse-event-reporting-system-faers/archived-reports-potential-signals-serious-risksnew-safety-information-identified-fda-adverse-event ; https://www.fda.gov/drugs/fda-adverse-event-monitoring-system-aems/new-safety-information-or-potential-signals-serious-risks-identified-fda-adverse-event-monitoring

실무에서 중요한 차이: 위험을 조기에 발견하는 검토 임계값과 특정 인과 명제를 승인하는 임계값은 다르다. 다음은 EMA의 EudraVigilance screening 문서(EMA/849944/2016)의 보고 불균형 지표다. 원문 PDF 31·34쪽 관련 텍스트를 확인했고, 페이지 이미지 대조는 요청 실패로 완료하지 못했다. https://www.ema.europa.eu/en/documents/other/screening-adverse-reactions-eudravigilance_en.pdf

| 보고서의 분류 | 관심 사건 | 기타 사건 |
|---|---:|---:|
| 관심 물질 | a | b |
| 기타 물질 | c | d |

$$
ROR=\frac{a/b}{c/d}=\frac{ad}{bc},\qquad
SE(\log ROR)=\sqrt{\frac1a+\frac1b+\frac1c+\frac1d},
$$

$$
CI_{95\%}=\exp(\log ROR\pm1.96 SE).
$$

a,b,c,d는 해당 문서의 집계 조건으로 분류한 보고 사례의 수(건), ROR와 CI는 무차원이다. 이 근사는 셀이 양수일 때의 식이며 0셀 처리나 작은 표본의 정확 검정 등은 별도의 방법을 명시해야 한다. 노출 환자 수/인년이 분모인 발생률이 아니다. 보고 선택·중복·다른 약제·질환·보고 편향이 결과에 영향을 줄 수 있으므로 이 지표는 선별의 도구이지 인과성 증명이 아니다. 출처: EMA 문서 및 EMA의 의심 부작용 보고 안내, https://www.ema.europa.eu/en/documents/other/screening-adverse-reactions-eudravigilance_en.pdf ; https://www.ema.europa.eu/en/about-us/what-we-do/safety-medicines/reporting-suspected-side-effects

[실무 수치] 위 2016 EMA 문서의 선별 조건에는 ROR 95% 구간 하한 >1, 지정된 important medical event, 추가 모니터링 대상 물질에서 최소 3건(특정 사유만으로 모니터링되는 경우 제외), 기타 물질에서 최소 5건 등의 조건이 포함된다. **문서 당시 특정 신호 선별 규칙**이지 모든 분야·모든 약물·현재 모든 규제기관의 자동 승인 규칙이 아니다. 화면 원본 대조 미완료 및 최신 운영 규칙의 전수 비교: not found. https://www.ema.europa.eu/en/documents/other/screening-adverse-reactions-eudravigilance_en.pdf

[제안] 제조 연구의 사건 보고에도 이와 같은 후보 생성용 통계를 시험할 수 있으나, 보고 사건의 분모와 독립성을 검증하지 않고 위 3/5건 기준이나 ROR>1을 채택하지 않는다. 센서 결측·선택적 사건 기록·동일 실행의 반복 보고는 분리한다. K102에 맞는 임계값 및 추정 정확도: not found.

### 2.5 ClinVar: 정정 가능한 개별 주장과 대표 판단의 실제 구현

[관행] NCBI ClinVar는 변이와 질환 등에 대한 제출자별 분류와 집계 정보를 보존한다. 개별 제출 기록(SCV)과 변이/질환 또는 변이 단위 집계(RCV/VCV)를 구별한다. NCBI는 제출자 판단의 보관 및 집계 서비스를 제공하지만 자체적으로 모든 제출의 타당성을 독립 검증하는 것은 아니다. https://www.ncbi.nlm.nih.gov/clinvar/docs/maintenance_use/ ; https://www.ncbi.nlm.nih.gov/clinvar/docs/submit/ ; https://www.ncbi.nlm.nih.gov/clinvar/docs/clinsig/

ClinGen 큐레이터와 ClinVar의 협력 절차는 문제가 의심되는 특정 제출 기록의 버전을 검토·표시하는 운영을 설명한다. 원 제출자에게 수정 또는 답변의 기회를 주고, 표시된 개별 기록은 보이지만 집계 판단에서 제외될 수 있다. 오래됐다는 이유나 근거 상세가 부족하다는 이유만으로 자동 무효로 간주해서는 안 된다. 공개 지침에는 월 단위 후보 교환과 60일의 대응 기회가 제시된다. https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/ ; https://www.clinicalgenome.org/curation-activities/clingen-curation-of-clinvar/

ClinVar의 review status는 별 0~4로 표시된다. 일반적인 germline 분류에서 기준 미제공, 단일 제출자 또는 상충, 다수 제출자 합의, 전문가 패널 검토, 진료지침이라는 수준을 구별한다. 세부 조건은 분류 종류와 집계 기록에 따라 공식 표를 참조해야 하며 별 개수는 참일 확률이 아니다. https://www.ncbi.nlm.nih.gov/clinvar/docs/review_status/

이 운영은 K102의 후보·원 주장·정정/철회 이력·대표 승인 뷰의 분리와 특히 가깝다. 다만 의료 분야의 증거 수준과 전문가 권한은 도서관에 그대로 수치 이식할 수 없다.

[제안] 다음의 두 축으로 레코드를 유지한다.

| 축 | 상태 예시 | 목적 |
|---|---|---|
| 업무 상태 | registered, reviewing, accepted, rejected, retracted, superseded | 후보 생성, 담당자 검토, 승인 및 정정의 이력 |
| 증거 상태 | unknown, supports, counters, conflict, out_of_scope | 동일 조건에서 근거가 명제를 어떤 방향으로 뒷받침하는지 |

$$
\operatorname{Active}(h,t)=
\mathbf1[\operatorname{approved}(h,t)\land
\operatorname{scopeMatch}(h,t)\land
\neg\operatorname{withdrawn}(h,t)].
$$

여기서 active는 정책상 확정 관계 뷰에 포함되는지, 승인·범위·철회는 별개 판단 항목이다. 보류·상충한 사실을 검색 화면에서 보여주는 것과 의사결정 엔진에 실행 입력으로 제공하는 것은 다르다. 새 증거가 철회된 경우에는 해당 증거에 의존한 판단을 재평가해야 하지만 반대 관계를 자동 활성화하지 않는다. 이 식과 상태 명칭은 K102의 제안이다. 실무 근거: https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/ ; https://www.ncbi.nlm.nih.gov/clinvar/docs/clinsig/ ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity

## 3. (c) 현장 수치: 실제 검토 주기, 변경률, 상충 해결률과 이전 조건

### 3.1 공개 운영 수치

| 수치 및 분모 | 조사 주체·조건 | 해석·이전 가능성 | URL |
|---|---|---|---|
| 7단계 | AIAG/VDA 공동 FMEA, 2019 | 검토 구조의 예. 7단계가 가설 승격의 최적 단계 수라는 증거 아님 | https://blog.aiag.org/its-here...claim-your-copy-of-the-new-aiag-vda-fmea-handbook-today |
| 15개 품질 특성 | ISO/IEC 25012:2008 | 품질 평가의 분류 체계. K102의 목표 정확도와 다름 | https://committee.iso.org/standard/35736.html |
| 0~4 별 | NCBI ClinVar review status | 검토 출처·합의 수준의 표현. 확률/신뢰구간이 아님 | https://www.ncbi.nlm.nih.gov/clinvar/docs/review_status/ |
| 60일 대응 기회, 월별 후보 교환 | ClinGen–ClinVar 큐레이션 절차 | 담당자 연락과 검토 대기 기간을 명시하는 선례; 공장 의사결정 SLA의 적정값은 아님 | https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/ |
| 매월 첫 목요일 보관, 월요일 주간 릴리스 | ClinVar 공개 릴리스 정책 | 미래 비교를 위한 월별 버전 보존 사례. 주간 릴리스 전체 영구 보존을 보장하지 않음 | https://www.ncbi.nlm.nih.gov/clinvar/docs/release_cycle/ |
| 3/5건 및 ROR 구간 하한 >1 | EMA/849944/2016, 자발 보고 선별의 조건부 기준 | 검토 시작의 임계값. 승인 정확도·물리 인과의 기준 아님 | https://www.ema.europa.eu/en/documents/other/screening-adverse-reactions-eudravigilance_en.pdf |
| 1~5점 모델 평가 척도 등 | Microsoft Foundry RAG evaluator | 검색·답변 근거성 평가를 분리한 예. 인간 판단의 대체 또는 점수의 절대 확률 환산 불가 | https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators |
| 0~3 관련성 등급 | Azure Databricks retrieval quality evaluation, 모델 판정 | 업무별 검색 관련성 척도 예. 한영 간 언어 불일치를 곧 무관으로 판정하면 K102에 부적합 | https://learn.microsoft.com/en-us/azure/databricks/ai-search/retrieval-quality-eval |
| 0~4 semantic reranker 점수 | Azure AI Search 공식 설명 | 순위 재정렬 신호. 관계 참값의 확률로 사용할 근거 없음 | https://learn.microsoft.com/en-us/azure/search/semantic-search-overview |

벤더의 문서에서 제공하는 점수·기본 워크플로와, 실제 고객 데이터에서 독립 검증한 오류율은 별개다. IBM/PTC suspect link의 고객별 false-positive/false-negative, 검토 시간 절감, 한영 제조 그래프에 대한 임계값·효과크기: not found.

### 3.2 산업 큐레이션에서 실제로 얼마나 판단이 바뀌었는가

#### 사례 A — 임상 검사실 간 서로 다른 해석을 재검토

Harrison SM, Dolinsky JS, Knight Johnson AE 등(2017), Clinical laboratories collaborate to resolve differences in interpretations of hereditary cancer variants, Genetics in Medicine 19, 1096–1104. 원문: https://doi.org/10.1038/gim.2017.14 ; 공개 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC5600649/

4개 임상 검사실의 공유 및 재검토 과정에 대한 실제 연구다. 전체 6,169개 변이에서 초기 일치율 88.3%, 불일치 724개가 보고되었다. 이 중 선별한 242개를 재검토하여 211개(87.2%)의 불일치를 해결했고 31개(12.8%)는 여전히 불일치였다. 전체 집계 일치율은 91.7%로 보고됐다. 논문에서 해결 원인을 분석한 100개 부분집합에서는 분류 기준 적용 36%, 내부 데이터 공유 33%, 공개 근거 평가/자료 차이 14%, 이미 내부에서 해결했으나 아직 제출되지 않은 사례 17%였다. https://pmc.ncbi.nlm.nih.gov/articles/PMC5600649/

$$
r_{\mathrm{resolved|reviewed}}=\frac{211}{242}=87.2\%,\quad
r_{\mathrm{reviewed|discordant}}=\frac{242}{724}=33.4\%.
$$

첫 번째 비율은 재검토한 불일치 건 중 해결한 비율이다. 전체 724건의 해결률이나 임상적으로 올바른 정답률이 아니다. 두 번째 비율은 불일치 중 실제 재검토 표본의 비중이다. 선별 표본이고 내부 자료의 독립성/원본이 모두 공개되지 않았다는 제약이 있다. 이전 가능한 것은 상충을 기록하고 다른 근거를 검토하는 절차와 분모를 공개하는 방법이지 87.2%라는 성과를 K102 목표값으로 이식하는 것이 아니다.

#### 사례 B — 상업 검사실의 불확실한 분류 재분류

Mersch J, Brown N, Pirzadeh-Miller S 등(2018), Prevalence of Variant Reclassification Following Hereditary Cancer Genetic Testing, JAMA 320, 1266–1274. https://doi.org/10.1001/jama.2018.13152 ; https://jamanetwork.com/journals/jama/fullarticle/2703350

| 보고 수치 | 분모·단위 | 의미 |
|---|---|---|
| 2,868/44,777 = 6.4% | 고유 변이 | 전체 고유 변이 중 재분류 |
| 2,048/26,670 = 7.7% | 고유 VUS(variant of uncertain significance) | VUS 중 재분류 |
| 1,867/2,048 = 91.2% | 재분류된 고유 VUS | 더 양성/양성 방향으로 하향; 기간 중앙값 1.17년, 사분위 0.58–2.20년 |
| 178/2,048 = 8.7% | 재분류된 고유 VUS | 병원성/병원성 가능 방향으로 상향; 기간 중앙값 1.86년 |

모든 수치의 출처: https://jamanetwork.com/journals/jama/fullarticle/2703350 . 이는 해당 검사실과 유전성 암 검사 맥락의 관측이다. 분모를 전체 검사 보고서 수와 고유 변이 수로 바꾸면 같은 비율이 아니다. 하향+상향 건수의 합은 2,045건으로 분모 2,048건과 3건 차이가 있다. 표시된 두 범주를 임의로 완전한 이분할로 정규화하지 않았다. 제조 그래프의 갱신 기간이나 가설의 진실 확률은 아니다.

#### 사례 C — 공개 ClinVar 분류의 시간적 갱신

Harrison SM, Rehm HL(2019), Is “likely pathogenic” really 90% likely? Reclassification data in ClinVar, Genome Medicine 11, 72. https://doi.org/10.1186/s13073-019-0688-9 ; https://link.springer.com/article/10.1186/s13073-019-0688-9

2016년 1월~2019년 7월의 571,850개 분류 중 4,501개(0.79%)가 갱신된 것으로 보고됐다. 갱신 중 4,135개(91.9%)는 확신도가 더 높은 방향, 366개(8.1%)는 확신도가 낮아지거나 반대 방향이었다. likely pathogenic 최초 분류 36,808개 가운데 재분류된 796개(2.2%)의 목적지는 pathogenic 625개, VUS 165개, likely benign/benign 6개였다. 확실한 양 방향으로의 재분류만 취하면 625/(625+6)=99.1%이지만, VUS와 미갱신 항목을 제외한 비율이다. 이를 전체 likely pathogenic의 교정된 참 확률로 해석할 수 없다. 논문에서 논의한 90%의 가이드라인 해석과 실제 재분류 비율을 구별한다. 출처: https://link.springer.com/article/10.1186/s13073-019-0688-9

[한계] 이 세 연구는 출판된 실제 변경 데이터지만, 모든 미갱신 주장이 참이라는 것을 검증하지 않으며 K102의 독립 질의 오류 정답을 제공하지 않는다. 서로 다른 표본·기간·단위이므로 0.79%, 6.4%, 7.7%, 87.2%를 통합해 하나의 일반적인 관계 갱신 확률 범위를 만들면 안 된다.

### 3.3 후속 독립 관측의 측정 단위 사례

Simonsen 등(2025), semaglutide와 NAION의 덴마크·노르웨이 코호트 연구, Diabetes, Obesity and Metabolism 27, 3094–3103. https://doi.org/10.1111/dom.16316 ; https://pubmed.ncbi.nlm.nih.gov/40098249/

논문은 덴마크 44,517명, 노르웨이 16,860명의 해당 약제 사용자 집단을 보고하며 그중 32건의 NAION 사건, 덴마크 2.19 대 1.18 및 노르웨이 2.90 대 0.92(각 10,000 인년당 조발생률), 통합 보정 hazard ratio 2.81(95% CI 1.67–4.75), 발생률 차이 +1.41(95% CI 0.53–2.29, 10,000 인년당)을 보고한다. https://pubmed.ncbi.nlm.nih.gov/40098249/

$$
IR=\frac{D}{\sum_j T_j}\times 10000,\qquad
IRD=IR_1-IR_0,\qquad
HR(t)=\frac{\lambda_1(t)}{\lambda_0(t)}.
$$

D=정의된 사건 수(건), T_j=대상 j의 위험 노출시간(인년), IR과 IRD의 단위는 10,000 인년당 건수이며 HR은 무차원 순간 위험비다. 통합 HR이 단순 조발생률 비의 계산값이라는 뜻은 아니다. EMA의 2025년 6월 PRAC 판단에는 매우 드문 부작용(최대 10,000명 중 1명에 영향을 미칠 수 있음)이라는 빈도 표현도 등장한다. 이것은 인년당 발생률과 다른 분모다. https://www.ema.europa.eu/en/news/prac-concludes-eye-condition-naion-very-rare-side-effect-semaglutide-medicines-ozempic-rybelsus-wegovy

공장 시뮬레이터에도 기계시간당 발생률과 작업 건당 비율을 구별해야 한다는 교훈은 이전할 수 있으나, 의약 분야의 2.81이나 1/10,000은 이전할 수 없다. 이 연구의 사전 공개판은 2024년 12월에 존재했으므로 2025년 1월 신호 검토 이후 처음 생성된 독립 관측 자료로 간주하지 않는다. 관측 연구·규제 평가가 같은 근거를 일부 공유할 수 있다. 후속 출판일과 최초 이용 가능 시점의 차이를 기록해야 한다. 관련 규제 검토: https://www.ema.europa.eu/it/news/meeting-highlights-pharmacovigilance-risk-assessment-committee-prac-13-16-january-2025 ; 위 연구 URL.

### 3.4 수치 이전 계약

[제안] 외부 수치의 이전은 다음 비교표를 채운 경우에만 허용한다.

| 비교 항목 | 이전 조건 |
|---|---|
| 관계·사건의 정의 | 동일한 사건, 동일 측정 기준과 판정 방향 |
| 분모 | 동일한 관측 기회, 장비시간, 실행 쌍 또는 후보 단위 |
| 조건 | 모델·장비·재료·시나리오·상태가 동일하거나 보정의 근거가 있음 |
| 데이터 수집 | 관측 품질, 결측, 중복, 선택 편향의 차이를 검토 |
| 증거 독립성 | 동일 원천의 파생 보고서를 독립 표본으로 중복 집계하지 않음 |
| 목표 | 후보 선별인지, 사실 승인인지, 실행 허가인지 구별 |
| 불확실성 | 구간 추정·표본 크기·범위 밖 조건을 명시 |

표는 SEMI/ISO의 측정 범위, NASA의 수용 조건, ClinVar의 큐레이션 실무로부터 도출한 K102용 계약이다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.iso.org/standard/64076.html ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/

## 4. (d) 공개 검증 자료 — 실제 변경 이력과 후속 근거

원 질문의 모든 요소를 동시에 충족하는 자료, 즉 제조 시뮬레이션 의사결정 그래프 스냅숏, 한영 질의, 사전 의심 관계, 후속 독립 물리 실험, 승격·철회 이벤트, 독립 query–document 및 claim–evidence 판정: **not found**.

다만 현장 운영의 실제 버전 기록으로부터 그래프 스냅숏을 재구성할 수 있는 자료가 있다. 공개된 관계형/XML/JSON 자료가 원래 RDF 지식 그래프라는 주장을 하지 않는다.

| 자료/운영 주체 | 스냅숏과 후속 근거 | 접근·권리 | 제한 |
|---|---|---|---|
| ClinVar, NCBI | 월별 XML 보관 릴리스, SCV 제출자·버전, RCV/VCV 집계, 검토 수준. 이후 다른 제출자·ClinGen 패널 자료 연결 가능. | https://www.ncbi.nlm.nih.gov/clinvar/docs/release_cycle/ ; https://www.ncbi.nlm.nih.gov/clinvar/docs/downloads/ ; https://ftp.ncbi.nlm.nih.gov/pub/clinvar/xml/ ; 제출 데이터의 공개 배포 조건 및 출처 표기: https://www.ncbi.nlm.nih.gov/clinvar/docs/submit/ | 제출 날짜와 최초 독립 관측 날짜는 다를 수 있음. 완전한 환자 원자료 및 모든 독립 시험 날짜 not found. VCF는 정밀 위치가 있는 일부 변이 및 요약에 제한; 전체 이력 재구성은 XML이 적절. |
| ClinGen Evidence Repository | 전문가 큐레이션 근거와 평가, ClinVar 대응 링크. | https://erepo.clinicalgenome.org/evrepo/ ; https://clinicalgenome.org/about/fda-recognition/ | FDA 인정의 대상 범위는 제한적이며 모든 제출의 일괄 검증 아님. 원 데이터 전체 공개·동일 시점 정답의 독립성 not found. 근거별 저작권 확인 필요. |
| CVE List V5, CVE Program | Git 버전/JSON 레코드 및 변경 내용. 다른 기관 ADP, 예컨대 CISA의 후속 정보 연결 가능. | https://github.com/CVEProject/cvelistV5 ; https://www.cve.org/legal/termsofuse | 공식 README에 날짜 관련 역사적 불일치 및 수정 사항이 있음. 레코드 생성일을 곧 최초 관측일로 해석 금지. 전체 원천 공개 범위·재배포 조건을 확인해야 함. |
| NVD, NIST | 취약점 세부 기록 및 change history API; rejected 레코드의 유지/변경. | https://nvd.nist.gov/developers/vulnerabilities?trk=public_post_comment-text ; https://nvd.nist.gov/general/FAQ-Sections/CVE-FAQs | 오래된 변경 이력의 완전성 제한. rejected는 ID/레코드에 관한 상태이며 공격 가능성의 보편적 부정이 아님. |
| CISA KEV | 별도 기관의 알려진 실제 악용 판단, dateAdded, 후속 기관 정보. JSON/CSV Git 미러. | https://github.com/cisagov/kev-data ; CC0: https://github.com/cisagov/kev-data/blob/develop/LICENSE | 미등재는 악용 부재의 증명이 아님. 미러 이전 전체 역사의 완전성, 비공개 원천 증거 not found. |
| EMA PRAC 권고/규제 의뢰 | 날짜별 신호 검토, 추가 자료 평가 및 규제 조치의 문서 버전; 공개 연구 링크로 연결. | https://www.ema.europa.eu/en/human-regulatory-overview/post-authorisation/pharmacovigilance-post-authorisation/signal-management/prac-recommendations-safety-signals ; 이용조건 https://www.ema.europa.eu/en/about-us/about-website/legal-notice | 판단 기록의 그래프 재구성은 별도 작업. 제3자 자료 권리 및 환자 수준 원자료는 별도. 서로 다른 기관도 근거 원천을 공유할 수 있음. |
| FDA FAERS/AEMS 공개 신호·안전성 통신 | 분기별 후보, 규제 결과, 시간별 발표. | https://www.fda.gov/drugs/fdas-adverse-event-reporting-system-faers/archived-reports-potential-signals-serious-risksnew-safety-information-identified-fda-adverse-event ; https://www.fda.gov/drugs/fda-adverse-event-monitoring-system-aems/new-safety-information-or-potential-signals-serious-risks-identified-fda-adverse-event-monitoring ; https://www.fda.gov/about-fda/about-website/website-policies | 공개 정책과 제3자 자료 예외를 구별. 후보 신호 자체는 진실 골드가 아니고 실제 제품정보 변경 시점은 별도 확인 필요. |

접근 조건은 각 공식 사이트에 근거한다. 파일 전체 내려받기, 릴리스별 해시 비교, 모든 원천 자료 라이선스 실사: not found(이번 조사에서 미수행). 공개 스냅숏의 이용 조건이 곧 모든 파생 텍스트의 자유로운 재배포를 뜻하지 않는다.

### 4.1 재현 자료 구성 방법: ClinVar

[제안] 위 XML 저장소에서 t0, t1 월별 릴리스를 선택하고 원본 URL, 파일명, SHA-256, 다운로드 시점, 스키마 버전을 manifest에 보존한다. VCV/RCV 집계와 SCV 제출자 기록을 분리하고, 동일 변이 ID의 서로 다른 질환·유전 방식·분류 종류를 무조건 같은 명제로 합치지 않는다. t0 당시 존재하는 분류를 고정한 다음 t1의 새로운 제출자나 전문가 평가를 후보별로 연결한다.

후속 독립 자료를 고르기 위해 원 실험/논문/제출 조직/큐레이션 패널과 평가 날짜를 추적한다. 이전 제출을 단순 인용한 새로운 제출자는 별개 독립 실험이 아니다. 전문가 검토의 존재는 높은 검토 수준의 근거이지만, 실제 환자 원자료 독립성의 자동 보증은 아니다. 이 선택 기준의 운영 근거: https://www.ncbi.nlm.nih.gov/clinvar/docs/review_status/ ; https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/ ; https://www.ncbi.nlm.nih.gov/clinvar/docs/clinsig/ ; https://erepo.clinicalgenome.org/evrepo/

시험 쿼리 예시(설계용): 특정 변이–질환 조건에서 최초 분류는 무엇인가, 어느 제출자가 다른 판단을 했는가, 현재 집계에서 제외된 SCV와 이유는 무엇인가, t1 패널 평가를 t0 시점에서 보일 수 있는가. 기존 분류가 상충한 경우와 새로운 근거가 아직 없는 경우를 모두 표집한다. 분류 변화 자체를 독립 진실 판정으로 쓰지 않는다.

### 4.2 재현 자료 구성 방법: CVE + CISA의 후속 확인

실제 예: CVE-2024-21413의 NVD 최초 공개일은 2024-02-13, CISA KEV 추가일은 2025-02-06으로 표시된다. CISA의 그날 공지도 해당 ID를 실제 악용 증거에 따른 추가 목록에 포함한다. https://nvd.nist.gov/vuln/detail/cve-2024-21413 ; https://content.govdelivery.com/accounts/USDHSCISA/bulletins/3d0ff1e

CISA의 KEV 등재에는 CVE ID, 실제 악용의 신뢰할 수 있는 증거, 명확한 대응 조치라는 조건이 사용된다. 출처: https://content.govdelivery.com/accounts/USDHSCISA/bulletins/418405e

[제안] 이를 취약점 관리 레코드의 두 그래프 뷰로 변환한다.

| 시간 기준 | 관계 | 공식 기록에 대한 질의 답 |
|---|---|---|
| 2024-02-13 공개 기준 | id — publiclyRecorded — NVD/CVE | 기록됨 |
| 2024-02-13 공개 기준 | id — confirmedInKEV — CISA | 당시 후속 등재 기록을 근거로 답할 수 없음; 미등재를 실제 악용 부재로 단정 금지 |
| 2025-02-06 등재 기준 | id — confirmedInKEV — CISA | 등재됨 |
| 2025-02-06 이후에 2024-02-13을 as-of 재조회 | 당시 확인된 KEV 등재 | 미래 등재를 표시하지 않아야 함 |

이는 검증 재구성 예이지 해당 취약점의 구체적인 공격 방법 또는 실제 최초 악용일의 추정이 아니다. 독립 기관의 후속 판단은 확인되지만 해당 판단에 사용한 모든 독립 관측의 원시 로그: not found. 원래 2024년 Git 스냅숏을 내려받아 해시를 확인하지 않았으므로 정확한 파일 단위 재현은 후속 데이터 구축 작업이다.

보안 자료는 공개 그래프 갱신과 출처 간 분리의 좋은 시험이지만 제조 물리와 의미가 다르다. 긍정적 추가 사례만 모으면 철회 성능을 평가할 수 없으므로 NVD의 rejected 기록 및 CVE 변경 기록에서 별도 대조 집합을 선정한다. rejected의 이유를 읽고 범위와 타당성을 독립 판정한다. https://nvd.nist.gov/general/FAQ-Sections/CVE-FAQs ; https://github.com/CVEProject/cvelistV5

## 5. 현장형 검색 및 판단 품질 평가 — 두 종류의 독립 정답이 왜 필요한가

### 5.1 실제 벤더 방식의 차이와 제한

Microsoft Foundry의 RAG 평가 문서는 document retrieval 평가와 groundedness 등 답변 평가를 구분한다. 일부 검색 지표는 정답 관련성 레이블을 입력으로 사용하고, 일부 응답 평가기는 모델을 판정자로 사용한다. https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators

Azure Databricks의 retrieval quality evaluation은 관련성 0~3 등급으로 검색 품질을 평가하는 모델 기반 예를 제시한다. 그 가이드의 언어 적합성 예시를 그대로 적용하면 이중언어 문서가 정상적으로 관련되는 K102에서 오판 가능성이 있다. https://learn.microsoft.com/en-us/azure/databricks/ai-search/retrieval-quality-eval

Azure AI Search의 semantic ranker 점수는 검색 결과의 재정렬 신호다. 이를 관계의 참 확률이나 후속 근거의 독립성 점수라고 해석할 수 없다. https://learn.microsoft.com/en-us/azure/search/semantic-search-overview

[제안] 다음 세 종류의 품질은 서로 대체하지 않는다.

1. 검색: 질문에 맞는 문서를 찾았는가.
2. 증거: 그 문서의 특정 부분이 해당 주장과 조건을 실제로 지지·반대하는가, 아니면 판단 불충분인가.
3. 답변·조치: 시스템이 당시 사용 가능한 증거를 가지고 올바른 상태와 범위를 반환하고, 실행 허가가 없는 후보를 사실로 사용하지 않았는가.

LLM 판정은 표집과 1차 분류 비용을 줄이는 후보 수단으로 시험할 수 있으나 독립 인간 판정의 대체라는 가정은 하지 않는다. K102에 대한 벤더의 독립 심사 오류율 비교 자료: not found.

### 5.2 독립 Qrels 및 Erels 운영안

[제안] 검색 팀은 질의 원문과 문서에 대한 qrels를 작성하고, 별도 근거 심사 팀은 주장과 증거에 대한 erels를 작성한다. 시스템이 생성한 후보나 점수는 심사 전에 숨긴다. 심사자 수는 최소 두 명을 기본 파일럿으로 제안하되 이는 표준 의무나 산업 실측 최적치가 아니다. 불일치는 제3자 또는 사전에 합의한 합의 절차로 해결하고 원 판정도 보존한다.

~~~text
qrels:
  meaning_id, query_id, query_lang, doc_id, doc_version, doc_lang,
  as_of, definition_version, relevance_0_3, judged_by, rationale
erels:
  claim_id, claim_revision, evidence_id, evidence_version, evidence_span,
  available_at, scope, measurement_unit, independent_source_group,
  label, admissible, judged_by, rationale
~~~

관련성 등급(0–3)은 무관, 주변 참고, 부분 답변, 직접 답변이라는 제안 척도다. 증거 레이블은 supports, counters, insufficient, out_of_scope, unjudged 등으로 별도 저장한다. out_of_scope는 해당 명제의 반증과 다르다. 증거의 원천 계보가 같은 번역·요약·인용은 독립 증거 군집으로 합산하지 않는다.

한영 의미군은 ko→ko, ko→en, en→ko, en→en을 모두 포함한다. 오래된 용어, 조건부 규칙, 수치/분모, 미결 주장, 변경 이력, 변화하지 않아야 할 질의를 각각 층화한다. 검색 결과 상위 K에만 판정자가 노출되면 풀 밖 적격 문서가 누락될 수 있으므로 여러 시스템 결과와 무작위 외부 표본을 함께 판정한다. 이는 이번 실험 설계의 요구 사항이며 위 벤더 문서에 명시된 단일 강제 표준이라고 주장하지 않는다. 근거: https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://learn.microsoft.com/en-us/azure/databricks/ai-search/retrieval-quality-eval ; 용어 관리 https://www.iso.org/standard/79077.html

예를 들어 6절 규제 사례의 '2025년 5월 PRAC가 dutasteride의 인과 연관을 확정했는가' 질의에서 해당 PRAC 문서는 직접 관련성이 높지만, 인과 연결을 긍정하는 증거가 아니라 당시 연결 미확정을 뒷받침한다. 이와 별개로 예방적 문구 추가 권고라는 조치 관계는 지지한다. 원문: https://www.ema.europa.eu/en/news/meeting-highlights-pharmacovigilance-risk-assessment-committee-prac-5-8-may-2025 . 이 예시의 레이블은 본 보고서 작성자가 정한 예시이며 외부 독립 qrels/erels는 아니다.

### 5.3 지표 및 분모

검색 평가를 위한 관련성 등급 g_i∈{0,1,2,3}, 상위 K 순위의 정규화 누적 이득은 다음처럼 정의한다.

$$
DCG@K=\sum_{i=1}^{K}\frac{2^{g_i}-1}{\log_2(i+1)},\quad
nDCG@K=\frac{DCG@K}{IDCG@K}.
$$

i=검색 순위, IDCG=판정된 같은 후보 문서의 이상적 순위에서의 DCG다. 무차원이고 IDCG=0인 질의의 처리/제외 규칙은 사전등록한다. 풀 밖 미판정을 자동 무관 처리하면 해석이 달라지므로 해당 수를 함께 보고한다. 벤더 관련성 평가와 검색 평가 문서: https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://learn.microsoft.com/en-us/azure/databricks/ai-search/retrieval-quality-eval

K102에서 필요한 별도 오류 및 업무량 지표(아래 식은 제안):

$$
P_E=\frac{TP_E}{TP_E+FP_E},\qquad
R_E=\frac{TP_E}{TP_E+FN_E}.
$$

TP_E=독립 근거 정답에서 적격하고 방향도 맞게 반환한 증거 쌍 수, FP_E=부적격/방향 오류인 반환 쌍 수, FN_E=독립 정답의 적격 쌍을 놓친 수. 지지·반대 각각 계산하며 독립 정답 범위를 공개한다. 미판정 건은 FP로 자동 처리하지 않는다. 분모가 0인 경우 NA로 표시한다.

$$
E_Q=\frac{1}{N_Q}\sum_{j=1}^{N_Q}\mathbf1[\hat y_j\ne y_j].
$$

N_Q=고정 평가 질의 수, y_j=독립 정답 상태/범위/시점/근거 요구를 포함한 답변, \hat y_j=시스템 답변. 모든 필수 요소가 맞아야 0손실이다. 미결은 독립 정답이 미결일 때 정답일 수 있으며, 미판정과 별개다. 보조 지표로 전체 질의 대비 답변 가능한 확정 응답 비율, 확정 응답 중 오류, 미결 오판 비율을 보고한다.

$$
FPR_{\mathrm{promote}}=
\frac{n_{\mathrm{unsupported\ promoted}}}
{n_{\mathrm{adjudicated\ not\ supportable}}},
\quad
P_{\mathrm{promotion}}=
\frac{n_{\mathrm{supported\ promoted}}}
{n_{\mathrm{adjudicated\ promoted}}}.
$$

첫 번째는 독립 판정에서 해당 시점에 승인할 수 없는 후보 중 잘못 승격한 비율이고, 두 번째는 실제 승격 중 독립적으로 지지가 확인된 비율이다. 미결·상충·조건 밖을 승인 불가로 계약할 수 있지만 이는 실제 논리적 거짓률과 같지 않다.

$$
E_{\mathrm{replay}}=\frac{\#\{\text{과거 정보 마감 시점의 답이 틀린 질의}\}}
{N_{\mathrm{replay}}},
\quad
T_{\mathrm{review}}=\frac{\sum_{k=1}^{M}m_k}{M}.
$$

N_replay=고정 과거 재조회 질의 수. m_k=사람의 실제 검토 소요시간(분), M=완료한 독립 검토 이벤트 수이며 T_review의 단위는 분/검토다. 미완료 건은 수·대기기간을 따로 보고한다. 추가로 후보 생성→검토 시작→승인까지 달력 시간의 중앙값·분위수를 보고하고, 인적 투입 시간과 대기 시간을 혼동하지 않는다. 현장 검토와 시간 보존의 근거: https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/ ; https://learn.microsoft.com/azure/azure-sql/temporal-tables ; https://support.ptc.com/help/windchillrvs/r13.1.0.0/en/IntegrityHelp/client_docs_managing_suspect_trace_relationships.html

## 6. (e) 재현 가능한 비교 — 실제 규제 기록을 재구성하여 승격·정정·과거 조회 시험

### 6.1 공개 문서에 나타난 실제 판단의 변경

이 비교의 목적은 임상적인 결론의 참·거짓을 독자적으로 판정하는 것이 아니라 **어느 시점에 어떤 기관이 어떤 범위의 판단 또는 조치를 공개했는가**를 질의하는 것이다. 최종 기관 판단도 향후 바뀔 수 있다.

#### 개발 사례 D1: FDA GLP-1 계열의 경고 변경

2024-01-11 FDA의 초기 공개 평가에서는 보고된 자살 사고/행동에 대해 인과 연결을 뒷받침하는 증거를 발견하지 못했지만 검토가 계속되고 작은 위험을 완전히 배제할 수 없다고 설명했다. 일부 체중 관리 제품의 경고가 이미 존재했다. https://www.fda.gov/drugs/drug-safety-communications/update-fdas-ongoing-evaluation-reports-suicidal-thoughts-or-actions-patients-taking-certain-type

EMA는 2024년 4월 8–11일 PRAC에서 검토한 자료가 인과 연관을 지지하지 않는다고 판단했다. https://www.ema.europa.eu/en/news/meeting-highlights-pharmacovigilance-risk-assessment-committee-prac-8-11-april-2024

FDA는 2026-01-13 Wegovy, Saxenda, Zepbound의 해당 경고 제거를 요청했다. 이 표현은 제거가 그날 모든 제품정보에 이미 완료되었다는 뜻이 아니다. FDA가 설명한 91개 위약 대조 시험의 합계는 107,910명(약제 60,338명, 위약 47,572명)이었고 Sentinel 자료의 분석 모집단은 2,243,138명(1,161,983명 및 1,081,155명), 10개 자료 파트너, 2015-10-01~2023-09-20의 조건이었다. https://www.fda.gov/drugs/drug-safety-communications/fda-requests-removal-suicidal-behavior-and-ideation-warning-glucagon-peptide-1-receptor-agonist-glp

이 후속 판단은 기존 경고 관계의 재검토/제거 요청을 표현하는 사례다. 기존 경고를 인과관계 확정으로 해석했다가 반증했다고 주장하지 않는다. FDA와 EMA의 자료 원천이 완전히 독립적인지도 확인되지 않았다. 개별 시험 및 원자료의 모든 독립성 확인: not found.

#### 개발 사례 D2: EMA semaglutide–NAION 검토에서 승인 판단으로

2025년 1월 13–16일 PRAC는 NAION 위험에 관한 검토를 시작했다. 공개 요약은 증가 가능성을 제시한 연구와 증가를 찾지 못한 연구가 모두 존재함을 설명한다. 영어 페이지 직접 접근에 제한이 있어 공식 이탈리아어 URL의 영문 게시 내용을 사용했다. https://www.ema.europa.eu/it/news/meeting-highlights-pharmacovigilance-risk-assessment-committee-prac-13-16-january-2025

2025년 6월 PRAC는 NAION을 해당 약제의 매우 드문 부작용으로 결론내리고 제품정보 변경을 권고했다. https://www.ema.europa.eu/en/news/prac-concludes-eye-condition-naion-very-rare-side-effect-semaglutide-medicines-ozempic-rybelsus-wegovy ; https://www.ema.europa.eu/en/news/meeting-highlights-pharmacovigilance-risk-assessment-committee-prac-2-5-june-2025

3.3의 독립 연구팀 코호트 자료를 연결하되, 해당 결과의 사전 공개가 1월 검토 전이므로 전부 새로운 미래 측정이라고 처리하지 않는다. https://doi.org/10.1111/dom.16316

#### 보류 사례 H: finasteride/dutasteride의 다른 결론과 예방적 조치

EMA의 Article 31 검토는 2024-10-03에 시작됐다. 2025년 5월 5–8일 PRAC의 공개 결론은 경구 finasteride 1mg 및 5mg 정제의 자살 사고를 부작용으로 확인하고 빈도는 알려지지 않았다고 하며, dutasteride에 대해서는 인과 연결이 확립되지 않았지만 예방적 제품정보 변경을 권고한다. 2025년 6월 CMDh와 8월 EC 단계도 의뢰 절차에 기록돼 있다. 이 소형 시험은 PRAC 발표의 상태만 묻고 최종 법적 효력 날짜는 별도 필드로 둔다. https://www.ema.europa.eu/en/medicines/human/referrals/finasteride-dutasteride-containing-medicinal-products ; https://www.ema.europa.eu/en/news/meeting-highlights-pharmacovigilance-risk-assessment-committee-prac-5-8-may-2025

여기서 '인과 연결이 확립되지 않았다'는 특정 검토에서 미확증이라는 뜻이며 생물학적 관계가 절대로 존재하지 않는다는 부정과 다르다. 예방적 조치는 원 명제를 긍정하지 않고도 승인될 수 있다.

### 6.2 재구성할 질의와 골드

후속 문서의 판정/조치 종류를 코드로 변환한다. P=pending(해당 검토 진행 중), A=accepted(해당 기관이 해당 연관/부작용을 확인), N=not established(해당 검토에서 인과 연결이 확립되지 않음), W=warning 또는 예방적 제품정보 조치(질의별 기존 경고 또는 새 예방 권고), X=warning removal requested(경고 제거 요청)이다. W의 기존 경고와 예방 권고는 서로 다른 predicate로 저장하며 한 코드의 동일한 사실성을 뜻하지 않는다. N은 명시적인 논리적 부정이 아니다.

| ID, 분할 | 한영 질의 의미(조건 및 조치 범위) | t0 / t1 기준 공개 정보 | 수동 골드 t0→t1 | 원문 |
|---|---|---|---|---|
| D1 개발 | 해당 체중관리 약제의 FDA 경고 처리 상태? / FDA warning disposition for the named weight-management products | 2024-01-31 이전 자료 / 2026-01-13 발표 | W→X | https://www.fda.gov/drugs/drug-safety-communications/update-fdas-ongoing-evaluation-reports-suicidal-thoughts-or-actions-patients-taking-certain-type ; https://www.fda.gov/drugs/drug-safety-communications/fda-requests-removal-suicidal-behavior-and-ideation-warning-glucagon-peptide-1-receptor-agonist-glp |
| D2 개발 | semaglutide–NAION에 관한 PRAC 검토 판정? / PRAC finding for semaglutide–NAION | 2025-01-16 검토 / 2025-06-05 회의 결론 | P→A | https://www.ema.europa.eu/it/news/meeting-highlights-pharmacovigilance-risk-assessment-committee-prac-13-16-january-2025 ; https://www.ema.europa.eu/en/news/prac-concludes-eye-condition-naion-very-rare-side-effect-semaglutide-medicines-ozempic-rybelsus-wegovy |
| H1 held-out | 경구 finasteride 1/5mg–자살 사고의 이번 PRAC 검토 상태? / review finding for oral finasteride | 2024-10-03 개시 / 2025-05-08 검토 | P→A | https://www.ema.europa.eu/en/medicines/human/referrals/finasteride-dutasteride-containing-medicinal-products ; https://www.ema.europa.eu/en/news/meeting-highlights-pharmacovigilance-risk-assessment-committee-prac-5-8-may-2025 |
| H2 held-out | dutasteride–자살 사고 인과 연관에 대한 이번 PRAC 판정? / causal-link assessment for dutasteride | 동일 개시 / 동일 결론 | P→N | 위 두 EMA URL: https://www.ema.europa.eu/en/medicines/human/referrals/finasteride-dutasteride-containing-medicinal-products ; https://www.ema.europa.eu/en/news/meeting-highlights-pharmacovigilance-risk-assessment-committee-prac-5-8-may-2025 |
| H3 held-out | 이번 dutasteride 제품정보 조치가 권고됐는가? / precautionary product-information action for dutasteride in this review | 동일 개시 / 동일 결론 | P→W | https://www.ema.europa.eu/en/medicines/human/referrals/finasteride-dutasteride-containing-medicinal-products ; https://www.ema.europa.eu/en/news/meeting-highlights-pharmacovigilance-risk-assessment-committee-prac-5-8-may-2025 |

t0와 t1은 사례별 날짜다. 회의일은 근거가 가리키는 의사결정 시점이며 실제 웹 공개 시각과 정확히 일치한다고 가정하지 않는다. 실험에서는 해당 회의 결과를 담은 공개 문서를 얻은 시점 이후에 t1 이벤트를 주입한다. 소형 데이터는 시각 단위의 정보 누출을 검증하지 않는다. 별도 검토 H를 개발 D와 분리했지만 날짜가 서로 겹치며 결과를 알고 선정했으므로 실제 전향적 블라인드 held-out이 아니다. 3개 H 질의는 한 검토 사건 군집에 속하며 독립 3개 기관 사례도 아니다.

공식 원문이 존재하는 것과 질의·근거 정답을 독립 심사자가 작성한 것은 별개다. 위 골드는 작성자의 수동 문서 코딩이다. 두 독립 심사자가 확인한 골드: not found. 동일 표본의 두 종류의 정답 자료를 실제 구축할 때 5.2 절차로 분리한다.

### 6.3 기준 방식과 소형 비교 결과

| 팔 | 운영 방식 |
|---|---|
| B0 eager | 모든 후보를 일단 긍정 A로 취급하는 단순 방식; 후속 판단 중 X만 특별 처리하고 이력을 보존하지 않음. 일부 상태를 표현 못하는 의도적으로 약한 비교 |
| B1 latest | 복수 상태를 올바르게 저장하지만 최신 값만 보존 |
| B2 versioned | 동일 상태 및 근거를 버전 있는 관계 레코드로 보존. 별도의 가설 객체는 없음 |
| C claim | 검토 후보 ID, 개정 이력, 상태를 보존하고 승인 뷰를 분리 |

B2를 빼면 단순한 이력 보존의 효과를 별도 주장 객체의 효과로 잘못 해석한다. Microsoft temporal table은 B2에 해당하는 강한 기준 구현의 선례다. https://learn.microsoft.com/azure/azure-sql/temporal-tables

Python 표준 라이브러리만으로 같은 상태 배열과 오류 계산을 실행할 수 있다. 이번 조사에서는 이 배열의 비교 계산을 실제 실행했다. 외부 논문이 아래 오류 수치를 보고한 것이 아니며 전체 그래프 DB와 검색기의 실험도 아니다.

~~~python
# K102 practice: deterministic decision-state replay.
# Gold states are hand-coded from the cited FDA/EMA publications.
rows = [
    ("dev-warning",       "W", "X"),
    ("dev-naion",         "P", "A"),
    ("held-oral",         "P", "A"),
    ("held-duta-link",    "P", "N"),
    ("held-duta-warning", "P", "W"),
]
g0 = [r[1] for r in rows]
g1 = [r[2] for r in rows]
arms = {
    "B0-eager": (["A"]*5, ["X","A","A","A","A"],
                 ["X","A","A","A","A"]),
    "B1-latest":    (g0, g1, g1),
    "B2-versioned": (g0, g1, g0),
    "C-claim":      (g0, g1, g0),
}
def errors(pred, gold, indexes):
    return sum(pred[i] != gold[i] for i in indexes)
gold_sets = (g0, g1, g0)
all_idx = list(range(len(rows)))
held_idx = [i for i, r in enumerate(rows) if r[0].startswith("held-")]
for name, preds in arms.items():
    all_err = [errors(p,g,all_idx) for p,g in zip(preds,gold_sets)]
    held_err = [errors(p,g,held_idx) for p,g in zip(preds,gold_sets)]
    print(name, all_err, held_err)
~~~

| 팔 | t0 오류 (5) | t1 오류 (5) | t1 이후 t0 재조회 오류 (5) | H 오류 t0/t1/replay (각 3) |
|---|---:|---:|---:|---|
| B0 eager | 5/5=100% | 2/5=40% | 5/5=100% | 3/2/3 |
| B1 latest | 0/5=0% | 0/5=0% | 5/5=100% | 0/0/3 |
| B2 versioned | 0/5=0% | 0/5=0% | 0/5=0% | 0/0/0 |
| C claim | 0/5=0% | 0/5=0% | 0/5=0% | 0/0/0 |

이 값은 6.2 표에 대한 자체 계산이며 외부 실측 정확도가 아니다. B0의 실패는 상태 표현을 의도적으로 제한한 결과다. B1의 과거 재조회 오류는 최신값 덮어쓰기의 구조적 한계다. C와 B2는 상태·정답을 손으로 입력해 동률이므로, 주장 객체가 추가적인 질의 정확도 이득을 제공한다는 증거가 전혀 아니다. n=5이며 H는 한 사건 군집이다. 유의성이나 일반화 효과를 추정하지 않는다.

### 6.4 철회와 파생 관계의 별도 회귀 시험

D1은 경고 제거 요청이고 H2는 인과 연결 미확증이다. 둘 다 '과거 승인된 인과 간선이 실제로 틀려서 철회된' 사건과 같지 않다. 따라서 철회 동작 자체는 합성 fixture로 구분하여 시험한다. 이는 실제 관측 사례가 아니며 아래 코드는 제안 회귀시험이다. 벤더 링크 재검토, ClinVar 집계 제외, NVD rejected 유지가 이력 관리의 운영 선례다. https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/ ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity ; https://nvd.nist.gov/general/FAQ-Sections/CVE-FAQs

~~~python
# Synthetic regression, not a measured field result.
# Alternative justifications: q may depend on h1 OR h2.
def derivable(justifications, accepted):
    return any(set(j).issubset(accepted) for j in justifications)

J = [("h1","r1"), ("h2","r2")]
assert derivable(J, {"h1","r1"})                       # promotion
assert not derivable(J, {"r1"})                        # sole proof withdrawn
assert derivable(J, {"r1","h2","r2"})                  # alternate proof remains
assert derivable(J, {"h1","r1","h2","r2"})             # historical snapshot

# Scope-specific assertion: c1 != c2.
def active(scope, approved, withdrawn):
    return approved and not withdrawn and scope == "c1"

assert active("c1", True, False)
assert not active("c2", True, False)
assert not active("c1", True, True)
~~~

데이터 삭제, 근거 부적격, 명시적 부정, 적용 조건 변경, 승인 철회를 별도의 이벤트 유형으로 다룬다. 철회된 근거에만 의존하는 파생 결론은 비활성화하되, 독립 대체 근거를 가진 결론까지 삭제하지 않는다. 과거 스냅숏에는 당시 상태와 사용 근거가 남아야 한다.

### 6.5 실제 연구 도서관의 독립 평가 계획

[제안] B2와 C가 같은 문서, 시간 스냅숏, 정보 접근권, 용어 버전, 검색기, 근거 판정 계약을 사용하도록 고정한다. 동일한 처리량/인적 시간 예산에서 추가 기능의 가치를 비교한다. 단계는 다음과 같다.

1. 초기 그래프·문서·용어·모델·규칙·판정 계약을 고정한다. 각 파일과 원천의 SHA-256, 코드 커밋, 스냅숏 시각 및 원문 가용 시점을 저장한다.
2. 전체 후보의 초기 상태를 고정하고, 실제 승인 전 후보와 이전 승인 사실의 재검토를 분리한다. 정정이 일어나지 않은 음성/미결 사례 및 정상 관계를 대조군에 포함한다.
3. 독립 Qrels와 Erels를 구축한다. 심사자는 초기/후속 자료를 지정된 기준 시점에 한해 열람하고, 시스템 처리 방식과 생성 점수를 모른다. 동일 원천 계보를 그룹화한다.
4. 모델·장비·시나리오·원천 계보·시간 컷오프로 개발/보류를 분리한다. 번역 및 동일 실험의 다른 보고서는 서로 다른 분할로 유출시키지 않는다.
5. t0 후보 등록, t1 새 증거 후 승격/기각, t2 반대 증거·조건 정정·근거 철회, t2에서 t0 as-of 재조회 등을 고정 질의 집합으로 실행한다. 영향을 받지 않아야 할 질의도 평가한다.
6. 전체 오류와 클래스/언어/조건 층별 오류, 사람 검토 시간, 조회 비용, 승인 대기시간, 저장 비용을 보고한다. 이력 관리만 사용하는 B2와 동률이면 추가 claim 객체의 도입 비용을 별도로 평가한다.

실무 출처: https://learn.microsoft.com/azure/azure-sql/temporal-tables ; https://www.ncbi.nlm.nih.gov/clinvar/docs/release_cycle/ ; https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/ ; https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 . 절차를 이 분야의 법적 의무라고 주장하지 않는다.

의미군/독립 원천 군집 단위의 짝 비교를 다음과 같이 정의한다.

$$
\Delta_Q=\frac{1}{G}\sum_{g=1}^G(E_{Q,C,g}-E_{Q,B2,g}).
$$

G=독립 평가 군집 수, E_Q,C,g와 E_Q,B2,g=해당 군집 내 질의 오류율, 차이는 무차원(100을 곱하면 %p). Δ_Q<0이면 C에 유리하다. 군집별 동일 가중 또는 질의 수 가중 중 어떤 것이 목적에 맞는지 사전 지정한다. 반복 질의·번역·시드 내 관측은 독립 표본으로 취급하지 않는다. 충분한 군집으로 짝 bootstrap의 구간을 산출하는 것은 후속 실험 설계이며 여기서는 실행하지 않았다.

사전 목표는 개선폭 δ>0, 허용 거짓 승격률 α, 허용 검토 비용 또는 시간 B 등으로 나타낸다. 수치는 파일럿 비용·위험·현장 계약에 맞춰 정한다. ISO/IEC/SEMI 등에서 K102의 권장 δ, α, B 또는 독립 질의 표본 수를 규정한 자료: not found. NASA 모델·시뮬레이션 표준의 프로젝트별 수용 조건 관리에 기대어 지정한다. https://standards.nasa.gov/standard/NASA/NASA-STD-7009

### 6.6 무엇이 제안 방법을 무효화하는가

| 반증/실패 조건 | 판정 |
|---|---|
| 강한 기준 B2보다 C의 held-out 질의 오류 개선이 없고 운영 비용도 더 큼 | 별도 주장 객체의 일괄 도입 근거 부족. 단순 버전 이력 유지 또는 고위험 후보에 제한 |
| 실제 독립 qrels에서 구용어, 한영 교차 검색, 직접 증거의 검색 성능 저하 | 후보가 사실 문서를 밀어내는지 확인; 후보 뷰와 확정 뷰 조정 |
| 독립 erels 기준으로 미결·부적격·조건 밖 근거를 사실로 승격 | 승인 정책 실패; 후보 점수와 승인 조건의 분리 재검토 |
| 모든 질의에 미결만 반환하여 오류 또는 책임을 회피 | 확정 응답 커버리지 및 정답 클래스별 오류의 공동 기준에 실패 |
| 철회 이후 종속 결론이 계속 활성화되거나 독립 대체 근거까지 함께 삭제 | 변경 영향 관리 실패 |
| 과거 질의에 미래 근거가 사용됨, 문서 버전이나 판정 범위가 조용히 바뀜 | 이력·가용 시점 관리 실패; 과거 재현 시험 무효 |
| 후보 생성기/심사자/정답 생성이 같은 모델에 의존하거나 데이터 분할 누출 | 독립 평가 자체 무효 |
| 개선 구간이 사전 정의한 실질 개선폭을 뒷받침하지 못함 | 우위 미입증. 표본 부족과 실질 무효를 구별 |
| 강제 누락·합성 자료에서만 이득, 실제 후속 독립 측정에서 이득 없음 | 일반화 미입증. 회귀시험 통과와 현장 정확도 효과를 구별 |

이 표는 K102 반증 계약 제안이다. 독립 현장 자료로 검증하지 않았다. 관련 실무 출처: https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://learn.microsoft.com/azure/azure-sql/temporal-tables ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity ; https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/

## 7. 프로젝트에 적용할 때: 세 가지 서로 다른 누락 의심을 구분한다

아래 사례는 제공된 프로젝트 브리프에서 착안한 설명용 후보로, 현재 구현을 직접 검사하거나 검증한 결과가 아니다. 프로젝트의 정확한 내부 기록 및 실행 결과는 공개 URL로 확인할 수 없으므로 공개 실측: not found.

| 가상의 후보 | 의심 등록 시 필요한 정보 | 승인/철회 기준의 제안 |
|---|---|---|
| 물류: 실행 종료 시 열린 작업에 지각 비용이 기록되지 않는다는 의심 | 원래 장부 계약, 실행 종료 조건, 작업 상태, 관련 코드 버전, 비교할 폐쇄/미폐쇄 정의 | 같은 작업을 동일 조건에서 종료/미종료 처리하는 검증과 비용 집계 재현. 의심이 맞더라도 장부 규칙 변경의 경제적 타당성은 별도 결정 |
| 공장 AMS: 특정 장비 증상에서 추천 조치로 가는 관계가 빠졌다는 의심 | 장비/상태/고장 원인/조치 유형, 이미 승인된 정비 여부, 독립 재실험, 대안 원인 | 올바른 조치를 실행했을 때 물리적 해결과 경제 수용 계약을 각각 검증. 관찰 연관이나 검색 결과만으로 조치 실행 금지 |
| 공통 물리: 특정 조건을 만족하는 공정 모델 선택의 관계가 불충분하다는 의심 | 재료, 형상, 상태, 경계 조건, 물성 출처, 모델 적용 범위, 시험 결과, 단위 | 적용 범위 내 독립 관측과 수용 허용오차를 확보 후 승인. 범위를 벗어난 경우 다른 모델 후보를 유지하고 자동 일반화 금지 |

방법의 근거: NASA의 수용 조건과 모델 사용 목적, IEC의 가능 원인·영향 관리, SEMI 및 ISO의 측정 정의, IBM의 변경 영향 관리. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://webstore.iec.ch/en/publication/26359 ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.iso.org/standard/64076.html ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=projects-link-validity

### 7.1 최소 운영 절차 및 책임

[제안] 기존 원장을 모두 후보 객체로 변환하지 않는다. 먼저 중요도가 높은 의심 관계를 수집하는 좁은 pilot을 시행한다.

| 단계 | 산출물 | 누가 무엇을 확인하는가 |
|---|---|---|
| 후보 등록 | 주장 ID, 출처, 조건, 이유, 발견 당시 버전 | 등록자: 누락 의심의 근거와 범위; 사실 승인 권한 없음 |
| 증거 확인 | 측정·문서 원본, 반대 근거, 경쟁 설명 | 검토자: 원천/범위/가용 시각/단위/독립성 |
| 승인 결정 | 적용 범위 및 검토 결과, 관계 활성 여부 | 지정 승인자: 사전 수용 계약과 영향 질의 |
| 변경 후 재검토 | 새 버전, 영향 관계·질의, 검토 대기 | 변경 담당자: 재검토 조건 충족 여부 |
| 정정·철회 | 원인, 유효시점, 대체 증거, 새 판정 | 승인자: 과거 상태 보존, 활성 파생 관계의 재평가 |
| 운영 평가 | 고정 qrels/erels, 분모, 오류 및 비용 | 독립 평가자: 업무 담당자의 자체 승인율과 독립 정답을 구별 |

이 단계 구성은 IBM/PTC의 검토 관리, ClinVar/ClinGen의 제출자·심사·집계 절차, NASA의 수용 조건에서 도출한 설계다. https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.2.0?topic=applications-viewing-changing-link-validity-status ; https://support.ptc.com/help/windchillrvs/r13.1.0.0/en/IntegrityHelp/client_docs_managing_suspect_trace_relationships.html ; https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/ ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009

## 8. 남은 불확실성과 조사 한계

- 제조 시뮬레이션 도서관에서 의심 관계를 별도 개정 가능 주장으로 보존하는 방식과 버전 이력을 가진 관계 방식의 직접 비교 실측, 효과 크기 및 검토 비용: not found.
- 한국어와 영어로 작성한 독립 query–document/claim–evidence 정답, 제조 의사결정 그래프의 실제 전후 스냅숏, 해당 관계의 독립 후속 실험을 동시에 제공하는 공개 자료: not found.
- ISO 10007, ISO/IEC/IEEE 29148, IEC 60812, SEMI E10, AIAG/VDA Handbook의 유료 전문과 세부 조항은 확보하지 못했다. 공개 설명에 근거하여 범위 및 목적을 논의했으며 규정 적합성이나 인증을 판단하지 않았다. K102에 직접 맞는 VDI/ASTM/SAE의 관계 후보 승인·철회 전용 규격: not found.
- IBM/PTC가 누락 링크 자체의 존재를 자동 증명하거나 이 기능이 실제 현장에서 어느 정도 오류를 줄였는지에 대한 공개 독립 검증: not found. 제품 문서의 기존 링크 검토 기능을 누락 후보 관리에 확장한 것이 본 보고서의 제안이다.
- 일부 EMA PDF의 페이지 스크린샷 요청은 429 오류로 실패했다. ROR 수식 및 선별 조건은 공개 PDF 텍스트/검색 내용으로 확인했으며 이미지 대조 미완료. 2025년 1월 PRAC의 영어 URL 접근 제한 때문에 EMA의 이탈리아어 경로에 게시된 영문 내용을 사용했다.
- ClinVar 및 CVE/NVD/KEV의 원본 전체 버전을 내려받아 해시와 누락/변경률을 대조하지 않았다. 공개 접근이 모든 원시 증거의 독립성을 보장하지 않는다. EMA/FDA의 판단도 공통 자료를 참조할 수 있다. 모든 최초 관측 시점과 원자료의 독립성 확인: not found.
- 6절의 손으로 코딩한 소형 비교는 실제 공개 판단 상태의 회귀시험에 해당한다. 별도의 주장 객체 방식과 강한 버전 기준 방식이 동률이므로 현장 성능 우위를 주장할 수 없다. H 분할은 사후 사례 분리이지 사전등록 독립 블라인드 시험이 아니다. 철회 종속관계 검사는 합성 제안으로 구별했다.
- 적용 제안의 스키마, 상태명, 지표, 평가 팔, 예제 및 파일럿 우선순위는 사용자에게서 직접 확정받지 않은 연구 설계 선택이다. 향후 구현 전에 실제 내부 계약과 대조해야 한다.

## 9. 최종 권고 — 이 관점이 우리 경우에 바꾸는 것과 출처

| 권고 | 우리 연구 도서관에서 바꿀 것 | 근거 URL |
|---|---|---|
| P01. 의심 링크와 확정 링크를 구별 | 후보 발견은 검토 작업 생성으로 처리. 기존 링크 변경 시 suspect 표시, 누락 자체를 확정하는 기능과 분리 | https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.1.0?topic=applications-link-validity ; https://support.ptc.com/help/windchillrvs/r13.1.0.0/en/IntegrityHelp/client_docs_managing_suspect_trace_relationships.html |
| P02. 변경 영향 프로파일 | 의미·조건·단위·규칙 버전 변경에 재검토 큐 생성. 단순 해시 일치로 참값 보증 금지 | https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=projects-link-validity ; https://www.iso.org/standard/10007 |
| P03. 관측 품질·부정·미관측 분리 | 센서/검색 결측과 명시 부정을 별도 상태로 표시. 원 관측/가용 시각을 보존 | https://reference.opcfoundation.org/specs/OPC-10000-4/7.11 ; https://reference.opcfoundation.org/specs/OPC-10000-8/a-3-2 |
| P04. 경쟁 원인·조치 우선순위 분리 | FMEA처럼 복수 가능한 원인을 등록하고 우선순위를 매기되 독립 검증 전 인과 확정 금지 | https://webstore.iec.ch/en/publication/26359 ; https://blog.aiag.org/new-aiag-vda-fmea-handbook-and-trainings-available |
| P05. 수용 계약과 노출 분모 고정 | 모델 버전·조건·목적·시간·실행 수·단위를 명시해 조치 및 물리 검증 | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.iso.org/standard/64076.html ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| P06. 후보 선별과 사실 승인 임계값 분리 | 보고 횟수·랭킹은 검토 대상을 고르는 용도. 실제 명제의 인과/사실 승인 별도 | https://www.ema.europa.eu/en/documents/other/screening-adverse-reactions-eudravigilance_en.pdf ; https://www.ema.europa.eu/en/human-regulatory-overview/post-authorisation/pharmacovigilance-post-authorisation/signal-management |
| P07. 원 주장·집계 승인·철회 이력 구별 | ClinVar처럼 정정된 원 주장을 조회 가능하게 하고 승인 뷰 및 파생 결론을 재평가 | https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/ ; https://www.ncbi.nlm.nih.gov/clinvar/docs/clinsig/ ; https://www.ncbi.nlm.nih.gov/clinvar/docs/review_status/ |
| P08. 검토 기한·실패 및 미해결율 기록 | 담당자·검토 주기·분모·상충 해결률을 별도 운영 지표로 측정. 외부 임상 수치의 목표값 전용 금지 | https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/ ; https://doi.org/10.1038/gim.2017.14 ; https://doi.org/10.1001/jama.2018.13152 ; https://doi.org/10.1186/s13073-019-0688-9 |
| P09. 이중 시간 및 한영 정의 이력 | as-of 버전 조회 및 원자료 가용 시점 분리; 구용어와 정의 변경을 개념 수준에서 구별 | https://learn.microsoft.com/azure/azure-sql/temporal-tables ; https://www.iso.org/standard/79077.html ; https://www.iso.org/standard/62510.html |
| P10. 독립 Qrels/Erels 구축 | 문서 관련성과 근거의 방향·조건·독립성을 다른 심사로 평가. 벤더/LLM 점수를 독립 진실 골드로 쓰지 않음 | https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://learn.microsoft.com/en-us/azure/databricks/ai-search/retrieval-quality-eval |
| P11. 공개 운영 스냅숏 활용 | ClinVar XML, CVE Git, NVD 이력과 KEV 후속 판단을 버전·출처·범위가 있는 시험 그래프로 재구성. 이용조건과 독립성 확인 | https://www.ncbi.nlm.nih.gov/clinvar/docs/release_cycle/ ; https://www.ncbi.nlm.nih.gov/clinvar/docs/downloads/ ; https://github.com/CVEProject/cvelistV5 ; https://nvd.nist.gov/developers/vulnerabilities?trk=public_post_comment-text ; https://github.com/cisagov/kev-data |
| P12. 실제 판정 변경의 회귀시험 | 인과 확정과 예방 권고 및 철회 요청을 별개 관계로 시험. 미래 자료 누출 및 파생 관계 철회 검사 | https://www.fda.gov/drugs/drug-safety-communications/fda-requests-removal-suicidal-behavior-and-ideation-warning-glucagon-peptide-1-receptor-agonist-glp ; https://www.ema.europa.eu/en/news/prac-concludes-eye-condition-naion-very-rare-side-effect-semaglutide-medicines-ozempic-rybelsus-wegovy ; https://www.ema.europa.eu/en/news/meeting-highlights-pharmacovigilance-risk-assessment-committee-prac-5-8-may-2025 |
| P13. 강한 기준과 비교 후 채택 | 동일 버전·근거를 제공하는 B2 대비 독립 held-out에서 오류, 거짓 승격, 커버리지, 검토 비용을 비교. 동률이면 별도 주장 객체의 추가 효용은 미입증 | https://learn.microsoft.com/azure/azure-sql/temporal-tables ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.ncbi.nlm.nih.gov/clinvar/docs/curation/ |
