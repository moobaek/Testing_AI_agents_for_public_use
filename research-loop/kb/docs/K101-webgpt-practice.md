---
id: K101-webgpt-practice
question_id: K101
domain: knowledge-retrieval
source: webgpt-practice
title: 규칙이 읽을 수 있는 값과 실행에서 실제 읽은 값
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-ontology-mapping-20261128.md — 선언과 판에서 활성화된 조건의 불일치
---
# K101 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K101 실무 연구 보고서 — 조건부 의존성과 실행 사실을 어떻게 기록하고 감사하는가

- 조사일: 2026-11-29 (한국 시간).
- 방법: 일반 채팅에서 직접 웹 검색, 표준 제정기관의 공개 사양·카탈로그, 벤더 API 문서, 공개 적합성 시험 결과 및 사례 연구 열람; 자체 RDFLib 회귀시험. Deep Research 미사용.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K101/webgpt.md (master에서 읽음). 이미 조사한 RDF/OWL/PROV의 형식 의미론, CWL, Wikibase, 논문 중심 완전성 연구, FEVER/SciFact/TREC, 기존 9쌍 합성 실험은 반복 설명하지 않는다. 이번에는 OPC UA/ISA-95, SEMI, FMI, GS1 EPCIS, DMN TCK, Camunda, OPA, Argo, dbt, OpenTelemetry, 그래프 DB 실제 설정 및 상용 평가 API라는 새로운 실무 증거에 집중한다. 기존 보고서의 RDF/SPARQL 어휘는 호환성을 위해 필요한 곳에서만 재사용한다.
- 판정 범례: **확립(규격)** = 공개 사양에서 확인한 규정 또는 명시적 구현 계약; **실무 패턴** = 실제 도구가 제공하는 기능 또는 실제 적용 사례(산업 전체의 보급률을 의미하지 않음); **제안** = K101 적용을 위한 자체 설계; **미확립/쟁점** = 효과 또는 의미의 전이가 확인되지 않음; **not found** = 이번 조사에서 직접 증거를 확인하지 못함. 서로 다른 유형의 증거를 하나의 성능 점수로 합치지 않는다.

## 0. 결론: 규칙을 저장하는 것보다, 규칙의 평가 기록을 저장하는 것이 우선이다

제조·물류·자동화 현장의 사양은 선언된 계획, 현재 입력, 평가 결과, 실제 작업 응답을 서로 다른 대상으로 취급한다. 예를 들어 OPC UA for ISA-95에는 JobOrder와 JobResponse라는 연결 가능한 객체가 있고, Camunda의 결정 평가 응답에는 결정 정의의 버전과 실제 평가한 입력·일치한 규칙이 있다. FMI의 모델 구조에는 의존성 목록을 제공하지 않은 것과 빈 목록을 제공한 것의 명시적인 의미 차이가 있다. Argo의 워크플로에서는 조건에 의한 Skip과 의존성 조건에 의한 Omit을 구분한다. 이들은 조건부 의존성과 관측 실행의 분리가 현장에서 구현 가능한 계약임을 보여 준다. 출처: https://reference.opcfoundation.org/specs/OPC-10031-4/6.3.5 ; https://docs.camunda.io/docs/8.9/apis-tools/typescript/api-reference/index/type-aliases/EvaluatedDecisionResult/ ; https://fmi-standard.org/docs/3.0/ ; https://argo-workflows.readthedocs.io/en/latest/enhanced-depends-logic/

그러나 이 증거는 RDF/지식 그래프가 원시 로그·관계형 테이블·결정 엔진에 비해 더 정확하거나 저렴하다는 증거가 아니다. 오히려 실제 도구 대부분의 관련 기능은 고유 ID, 구조화 레코드, 상태 열거형, 정책 정의·실행의 연결로 구현할 수 있다. 예를 들어 dbt는 manifest와 run results를 별도 JSON으로 제공하며 OPA는 정책 질의와 결과를 decision log로 기록한다. 출처: https://docs.getdbt.com/reference/artifacts/manifest-json ; https://docs.getdbt.com/reference/artifacts/run-results-json ; https://www.openpolicyagent.org/docs/management-decision-logs

**권고(제안):** 기존 시뮬레이터는 실행의 권위 원천으로 유지하고, 결정 및 계측의 구조화 원장과 버전별 지식 그래프를 연결한다. 질의 결과는 다음 다섯 가지를 구분한다.

1. 선언된 의존성(potential): 정책 또는 FMU의 버전에 선언된 관계.
2. 확인 활성(active): 결정 당시 사용할 수 있었던 증거로 조건이 참임을 확인한 관계.
3. 확인 비활성(inactive): 같은 범위에서 조건이 거짓임을 확인한 관계.
4. 미확정(unknown): 조건 평가 누락, 미래 시점, 불량 품질, 마스킹, 상충 등으로 결정할 수 없는 관계.
5. 관측된 실제 사용(observed execution/use): 실제 호출·입력 읽기·선택·명령 발행·완료 등의 기록으로 확인된 관계. 활성과는 별도의 축이다.

별도 축으로 연구 주장에 대한 독립 심사 결과와 물리적·경제적 효과 검증을 관리한다. 위 분류는 K101 제안이며, 모든 표준이 동일한 의미의 active와 unknown을 규정한다는 주장이 아니다.

이번 조사에서 얻은 가장 강한 수치 증거는 DMN TCK의 공개 엔진별 적합성 시험 결과이다. 조사 시 확인된 표에는 전체 3,391 테스트 중 3,391개 통과와 3,388개 통과 등의 결과가 있다. 이 값은 엔진/시험 버전에 종속된 적합성 결과이며 제조 지식 검색의 precision/recall이 아니다. 출처: https://dmn-tck.github.io/tck/

자체 회귀시험에서는 버전·시점·품질·상충을 통제한 7결정×4간선에서 정적 조회 precision 14/28=50%, 한정 그래프 조회 14/14=100%, 동등한 의미의 원시 로그 비교군 14/14=100%, 세 방법 recall 14/14=100%였다. 상세 입력, 코드, 결과는 §7에 제시한다. **이 시험에서 입증된 것은 구조 및 질의 계약의 작동이지 그래프 고유의 개선 효과가 아니다.** 한·영 제조 연구 라이브러리 및 실제 시뮬레이션 결정 그래프를 대상으로 한 독립 판정 precision/recall과 운영 성능의 공개 실측은 not found.

## 1. 조사 범위 및 실무 가정

여기서 dependency는 정보·제어·계획·실행·물리 변수 사이의 관계를 포함할 수 있지만, 유형을 분리한다. 특히 장비가 사용됐다는 기록, 변수의 수학적 의존성, 특정 정책에 의해 허용된 조치, 원인 개입의 효과를 서로 대체하지 않는다. FMI의 dependencies는 수학적 모델 구조에 관한 사양인 반면 ISA-95 JobResponse는 실제 작업 보고라는 차이가 있다. 출처: https://fmi-standard.org/docs/3.0/ ; https://reference.opcfoundation.org/specs/OPC-10031-4/6.3.5

가정 및 조사 한계(본 보고서의 선택):

- 대상 프로젝트의 실제 정책 엔진·원시 실행 이벤트·독립 심사자 자료를 검토하거나 변경하지 않았다. 실무 표준과 설계 제안의 접점을 정리한다. 이전 K101 보고서는 읽었으나 이 보고서에서 기존 합성 결과를 새로운 실험으로 재사용하지 않는다.
- 결정은 1회 평가 단위로 식별 가능하다고 가정한다. 동일 run 내 반복 결정, 재시도 및 같은 tick의 순서까지 구분한다.
- 물류판의 tick과 공장판·FMU의 연속시간·벽시계는 다른 시간축일 수 있다. 시간 비교에는 clock ID와 단위, 변환 규칙이 필요하다. 본 합성 데이터의 정수 tick 값은 예시이며 실제 물리 측정값이 아니다.
- 증거 접근 불가와 권위가 없는 증거를 구분한다. 공개 제품 문서에는 기능을 보증하는 계약은 있지만 현장별 완전성·비용 실측이 없을 수 있다. ISO/VDI 유료 본문은 구매하지 않았고 공개 개요까지만 인용한다.
- 제조 분야 적용 사례를 확인하더라도 업무 기록의 교환 가능성과 검색 정확도의 개선은 별개의 주장이다. 실제 제조 분야 독립 3상태 active-dependency gold 데이터는 확인되지 않았다.
- 문서 버전은 명시된 버전을 우선 사용한다. rolling/latest 문서는 조사 시 확인한 내용을 의미하며, 운영에서는 태그와 원문 해시를 동결한다. DMN TCK 공개 목록과 집계는 확인했으나 raw XML 일부와 라이선스 원문 직접 열기는 실패했다. 외부 TCK/Argo/OPA/FMI 엔진의 전체 시험은 실행하지 않았다. 본 보고서에서 실행한 것은 §7의 자체 Python/RDFLib 시험뿐이다.

검색 범위: ISO/IEC 제조 디지털트윈과 데이터 품질, VDI 물류·생산 V&V, SEMI GEM300, ISA-95 OPC UA Job Control, OPC UA DataValue, FMI ModelStructure, EPCIS 이벤트, DMN TCK/FEEL, OPA decision logs, workflow skip/omit, dbt artifacts, Jena/GraphDB default dataset, OpenTelemetry sampling, Microsoft Foundry 및 AWS Bedrock 평가 문서. 법정 인증이나 특정 산업 표준 준수 인증을 부여하는 조사가 아니다.

## 2. (a) 조작적 정의 및 현장의 관측 단위

### 2.1 제조 표준이 실제로 분리하는 대상

| 근거(기관·판본·발행처) | 확인한 범위 | K101에 가져올 단위/계약(제안) | 근거 URL |
|---|---|---|---|
| ISO 23247-1:2021, ISO/TC 184/SC 4, 제조 디지털트윈 프레임워크 | 제조 디지털트윈의 공통 용어와 요구사항의 범위 | 모델, 물리 대상, 관측 결과를 구분하여 어떤 버전·대상을 설명하는지 식별 | https://www.iso.org/standard/75066.html |
| Guodong Shao (2021), NIST Advanced Manufacturing Series 400-2, Use Case Scenarios for Digital Twin Implementation Based on ISO 23247 | 3개 제조 디지털트윈 구현 시나리오 설계. NIST 테스트베드 또는 작업장에 적용 가능한 설계라는 저자의 설명 | 참조 설계와 실제 실험 데이터를 구분하고, 용도별 검증을 요구 | https://www.nist.gov/publications/use-case-scenarios-digital-twin-implementation-based-iso-23247 ; https://doi.org/10.6028/NIST.AMS.400-2 |
| VDI 3633 Blatt 13 (2023-02), VDI, 물류·자재 흐름·생산 시스템 시뮬레이션의 검증·타당성 검토 | 공개 개요는 데이터 수집·준비부터 모델과 실험 및 결과 분석까지의 V&V를 포괄 | 그래프 검색의 구현 검증과 실제 사용 목적의 타당성 검증을 별도 판정 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| ISO 8000-61:2016, ISO, 데이터 품질 관리 프로세스 참조 모델 | 데이터 품질 관리에 필요한 프로세스의 참조 | 계측 누락·정정·품질 감사에 담당자와 절차 할당 | https://www.iso.org/standard/63086.html |
| ISO/IEC 25012:2008, ISO/IEC, SQuaRE 데이터 품질 모델 | 구조화 데이터의 품질 요구 및 측정·평가 계획에 사용할 일반 모델 | 로그와 판정셋의 품질 검사를 검색 정확도와 별도 관리 | https://committee.iso.org/standard/35736.html |
| NASA-STD-7009B (2024), NASA, Standard for Models and Simulations | 모델·시뮬레이션 개발과 사용의 요구 및 프로젝트별 승인된 수용 기준 | 판정 계약을 용도별 사전 등록하고 증거 출처에 연결 | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
| OPC UA for ISA-95 Part 4 Job Control v2.00.0, OPC Foundation, §6.3.5 | JobResponseID, JobOrderID, JobState, 선택적 실제 시작/종료 시각, 실행 결과 구조 | 정책의 명령 발행과 실제 작업 응답을 다른 ID로 연결 | https://reference.opcfoundation.org/specs/OPC-10031-4/6.3.5 ; https://reference.opcfoundation.org/specs/OPC-10031-4/6.2.7 |
| SEMI E40/E87/E90/E94, SEMI의 2022년 공개 GEM300 설명 | E40 처리 조건·레시피와 실행 관리, E87 캐리어 관리, E90 기판 정보 추적, E94 control job | 장비 작업, 기판/운반물, 정책 결정, 레시피 버전을 혼합하지 않는 사건 기록 | https://www.semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards |

확립된 사실은 각 공개 문서가 표에서 요약한 범위를 갖는다는 것이다. ISO 23247, VDI 3633, SEMI E40 등이 RDF named graph 또는 구체적인 3상태 평가 알고리즘을 강제한다는 근거는 **not found**. SEMI 각 표준의 전체 조항과 가격/세부 개정 버전은 이번에 확인하지 못했으므로 적합성 시험을 한다고 주장하지 않는다. SAE·ASTM·VDA에서 K101의 active-dependency query 정답 포맷·precision/recall을 직접 지정하는 공개 규정: **not found**.

### 2.2 작업을 실행한 사실의 관측 단위

OPC UA for ISA-95의 JobResponse에는 주문 ID와 응답 ID가 별도이며, EndTime은 아직 완료되지 않은 경우 비어 있을 수 있다. 작업 응답을 조회하는 메서드는 실제 소비·생산 자재와 장비 등의 실행 정보를 다룬다. 따라서 계획된 사용량과 실제 사용량, 작업 완료 여부와 미완료 여부를 하나의 관계 속성으로 덮어쓰지 말아야 한다. 단, 특정 프로파일의 실제 장비가 어떤 선택적 필드를 지원하는지는 별도 확인 사항이다. 출처: https://reference.opcfoundation.org/specs/OPC-10031-4/6.3.5 ; https://reference.opcfoundation.org/specs/OPC-10031-4/6.2.7

제안하는 원장 단위는 다음과 같다. 물류·공장·공통 물리에 같은 레코드 구조를 적용하되 현장 속성은 별도 프로파일로 확장한다.

| 레코드 | 기본 키 및 범위 | 측정/상태 | 연결 대상 |
|---|---|---|---|
| PolicyRelease | policy_id, version, content_hash | 버전·해시·발효 범위 | 규칙·조건 정의 |
| DecisionInstance | run_id, decision_id, attempt_id | clock, cutoff, 상태 스냅숏, 후보 집합, 결정 결과 | PolicyRelease |
| GateRecord | decision_instance_id, gate_id, event_id | 조건 원시값, 평가 상태, 품질, 단위, event/available 시간 | 입력 스냅숏, 평가기 |
| WorkCommand | command_id, decision_instance_id | 발행/취소 시각, 명령 종류 | 선택된 조치 |
| WorkResponse | response_id, command_id, attempt_id | start/end, 실행 상태, 실제 자재·장비·수량 | 명령 및 물리 결과 |
| Observation | observation_id, sensor/variable_id | value, unit, quality, source/server/ingest/available 시간 | 원시 로그 또는 FMU |
| EvidenceJudgment | judgment_id, claim_version, evidence_version, reviewer_id | support/refute/insufficient/unjudged, 원문 위치, 적용 조건 | 보고서·측정·실행 자료 |

표는 자체 스키마이며 ISA-95 표준의 mandatory 필드 목록이 아니다. JobResponse 구조와 원자 관측의 DataValue 구조를 참고한 설계이다. 출처: https://reference.opcfoundation.org/specs/OPC-10031-4/6.3.5 ; https://reference.opcfoundation.org/specs/OPC-10000-4/7.11

### 2.3 결정 시점에 무엇을 알았는가: OPC UA DataValue와 EPCIS 시각

**확립(규격):** OPC UA Part 4 §7.11은 value, StatusCode, sourceTimestamp, serverTimestamp 및 선택적 시간 해상도 관련 필드를 정의한다. 소스 타임스탬프는 데이터 출처에서 부여된 값의 시각이며 서버 타임스탬프는 서버가 값을 받거나 정확함을 알게 된 시각이다. Bad는 사용할 수 없는 품질, Uncertain은 불확실한 품질, Good은 좋은 품질을 표시한다. 상태 정보 자체를 지원하지 않는 서버가 Good을 반환할 수 있다는 예외도 규정되어 있다. 그러므로 Good만으로 계측 완전성·교정 정확도·결정 시점 가용성을 보증할 수 없다. 출처: https://reference.opcfoundation.org/specs/OPC-10000-4/7.11

**실무 패턴(공급망):** GS1 EPCIS 2.0의 ObjectEvent는 eventTime과 저장소의 recordTime을 구분한다. recordTime은 물리 사건 자체의 발생 시각이 아니라 저장·조회에 관련된 시각이다. errorDeclaration을 통해 과거 사건의 오류를 표시하는 구조가 있다. 출처: https://ref.gs1.org/epcis/ObjectEvent ; https://ref.gs1.org/standards/epcis/

**제안:** 관측 o에 대해 source t_s(o), server t_b(o), library ingest t_i(o), decision-available t_a(o), 결정 컷오프 c_d를 별도로 저장한다. 같은 시간축으로 변환 가능할 때 다음 식을 적용한다.

$$
I(d)=\{o:\mathrm{scope}(o)=(r,d,v),\ t_a(o)\le c_d,\ Q(o)=1,\ H(o)=1\}
$$

$$
\ell_a(o)=t_a(o)-t_s(o),\qquad
a_d(o)=c_d-t_s(o)
$$

- r: run ID, d: 결정 발생 ID, v: 정책/모델 릴리스 ID. scope는 직접 연결하거나 결정 스냅숏의 참조를 통해 확인한다.
- t_s, t_b, t_i, t_a, c_d: 동일한 기준 시각으로 환산한 초(s) 또는 tick(개). 원본 시간과 clock ID도 보관한다.
- Q(o): 승인된 관측 품질·자료형·단위 검사 통과(1) 여부. Good을 기본 예시로 허용하되 실제 공정의 허용 상태 코드를 계약에 명시한다.
- H(o): 유효한 증거 버전·해시·센서 상태·접근 권한·정정 범위 확인 여부(0/1).
- ell_a: 관측이 결정에 가용해질 때까지의 지연(s 또는 tick); a_d: 결정 시점의 데이터 나이(동일 단위). 시간축이 다르거나 동기 오차가 확인되지 않으면 직접 빼지 않는다.
- 최대 허용 나이 L(g,state)는 gate별 설정으로 저장하고 a_d > L이면 보류한다. 해당 프로젝트의 일반 L 수치는 **not found**. 예시의 tick 간격으로 실제 장비 지연을 추정하지 않는다.

시계 역전·동시 기록·late arrival을 자동으로 오류 또는 미래의 확정 사실로 해석하지 않는다. 컷오프와 시퀀스·clock 보정 정보가 있어야 결정 당시의 정보집합을 재구성할 수 있다. 수정된 관측은 새로운 증거 버전을 붙여 사후 감사에서는 보이게 하되 과거의 결정 당시 입력을 덮어쓰지 않는 것을 권고한다. 개념적 근거: https://reference.opcfoundation.org/specs/OPC-10000-4/7.11.3 ; https://ref.gs1.org/epcis/ObjectEvent

## 3. (b) 현장 방법: 조건, 의존성, 관측된 실행, 개방세계의 접점

### 3.1 FMI — 누락된 의존성 목록과 빈 목록은 반대 의미다

Modelica Association Project FMI, Functional Mock-up Interface 3.0 (2022-05-10), §2.4.8 Model Structure, 표 23·24 및 runtime dependency API는 다음 사례를 명시한다. 원문: https://fmi-standard.org/docs/3.0/

| FMU 명세 | FMI 규격의 의미 | K101 변환 제안 |
|---|---|---|
| dependencies 속성 없음 | 모든 known 변수에 의존한다고 가정해야 함 | 구조 불명/보수적 후보 전부. 확인 활성 아님 |
| dependencies="" | known 변수에 대한 의존성이 없음 | 그 범위에서 명시된 구조적 비의존 |
| dependencies="1 5" | 값 참조 1, 5의 변수에 의존 | 해당 참조들의 잠재 간선, FMU 식별과 모드 포함 |
| dependenciesKind 있음 | 리스트의 의존 유형을 추가 명시 | 관계 자원의 kind와 모드에 보존 |
| providesPerElementDependencies=true | 실행 시 요소별 상세 의존성 API 지원 가능 | 반환된 구조 정보와 그 호출 상황을 기록. 실제 값 읽기와 분리 |

FMI의 실수형 변수에 관한 구조적 정의에서, known 변수 x_j가 선언된 의존성 목록에 포함되지 않으면 해당 unknown y_i의 편미분은 항등적으로 0이다. 목록 자체가 제공되지 않은 경우는 그 결론을 내릴 수 없다. 근거: https://fmi-standard.org/docs/3.0/

$$
j\notin D_i,\quad D_i\ \mathrm{explicitly\ declared}
\quad\Rightarrow\quad
\frac{\partial y_i}{\partial x_j}\equiv0
$$

$$
J_{ij}(x^\ast)=\left.\frac{\partial y_i}{\partial x_j}\right|_{x=x^\ast}.
$$

D_i는 규격에서 정하는 변수 참조 집합, J는 국소 민감도이고 단위는 [y_i]/[x_j]이다(예: K/(kg/s)). 모드, 이산 사건, 배열 요소 단위, 상수 계수 여부는 해당 FMU 규격에 따라 다룬다. 어떤 한 운전점에서 J_ij=0이라는 사실은 전체 모델 구조에서 의존성 없음이 증명됐다는 뜻이 아니다. 역으로 구조적 의존성이 있다고 해서 특정 실행에서 정책이 그 입력을 실제로 읽거나 효과가 유의미하다는 뜻도 아니다. FMI의 optional runtime 의존성 API는 의존성의 구조 정보를 제공하며 실행의 모든 읽기 추적을 보증하는 계측 API가 아니다. 출처: https://fmi-standard.org/docs/3.0/

이것은 공통 물리 엔진에 특히 직접적인 선례이다. FMU import 시 미제공 dependencies를 빈 배열로 초기화하는 변환을 금지하고, 모드·valueReference·FMU content hash를 관계 ID에 붙이는 것을 권고한다. 오류 감지와 물리 결과 정확도는 FMI validation과 별개로 시험한다. FMI 프로젝트는 정적 FMU 검사기와 importer 검증용 Reference FMUs를 구분한다. 출처: https://fmi-standard.org/validation/

### 3.2 조건 평가기: Camunda DMN/FEEL 및 OPA

**확립(제품 계약):** Camunda 8.9의 EvaluatedDecisionResult 타입은 정의 ID/key, 버전, 평가 인스턴스 key, evaluatedInputs, matchedRules, output 등을 제공한다. Evaluate decision API에서 ID로 평가하면 최신 배포 정의를 사용하며 고유 key를 사용해 특정 정의를 지정할 수 있다. 과거 결정의 재현에 최신 ID만 사용하지 않도록 하는 직접적 근거다. 출처: https://docs.camunda.io/docs/8.9/apis-tools/typescript/api-reference/index/type-aliases/EvaluatedDecisionResult/ ; https://docs.camunda.io/docs/8.7/apis-tools/camunda-api-rest/specifications/evaluate-decision/

Camunda의 FEEL 문서는 true/false 외에 null을 포함한 and/or 연산을 설명한다. AND에서 false 하나가 있으면 false, OR에서 true 하나가 있으면 true, 결과를 결정할 수 없는 다른 경우에는 null이다. null과 존재하지 않는 컨텍스트 항목이 비교에서 같은 결과를 낼 수 있다. **null은 '미관측'이라는 감사 원장 상태와 동일하지 않다.** 출처: https://docs.camunda.io/docs/components/modeler/feel/language-guide/feel-boolean-expressions/

**확립(제품 계약):** Open Policy Agent의 Rego에는 undefined와 default가 존재한다. 기본값 false를 명시할 수 있고 default가 없는 경우 같은 입력에서 결과가 정의되지 않을 수 있다. OPA decision logs는 정책 경로, 입력, 결과, decision_id, timestamp, bundle revision을 포함할 수 있다. 민감한 값을 삭제·마스킹하는 경로 역시 로그에 표현한다. 비결정적 builtin의 입력/출력을 재생에 이용할 수 있는 필드가 문서에 있다. 출처: https://www.openpolicyagent.org/docs/policy-language ; https://www.openpolicyagent.org/docs/management-decision-logs

중요한 차이: 운영 정책의 fail-closed(자료 부족으로 실행하지 않음)는 사실 판단이 false라는 뜻이 아니다. K101에서는 실행 안전 결정과 근거 인식 상태를 별도로 보존한다. 예를 들어 gate 미관측이면 action_allowed=false로 안전하게 조치를 금지할 수 있지만 audit_gate_state=Unknown을 유지한다. 이는 OPA default/undefined의 실무적 차이를 가져온 자체 계약이다. 출처: https://www.openpolicyagent.org/docs/policy-language

**제안(정의식):** 유효한 gate 평가 기록의 집합을 V_g(d)라 한다. 기록에 원시 truth value, observation status, 결정 scope, cutoff가 있다는 전제에서 다음 함수를 쓴다.

$$
V_g(d)=\{o.value:o\in I(d),\ o.gate=g\}
$$

$$
s_g(d)=
\begin{cases}
T & V_g(d)=\{T\}\\
F & V_g(d)=\{F\}\\
U & \text{그 외}
\end{cases}
$$

T/F/U는 무차원 범주이며 확률이 아니다. Always는 명시적인 조건 종류로만 허용한다. V에 모순된 값이나 명시적 U가 들어오면 보류한다. 서로 다른 시각에 조건이 변화하는 실제 로그라면 이 식을 그대로 시간 범위 전체에 적용하지 말고, 동일 평가 ID 또는 권위 있는 스냅숏으로 제한한다. 정정 기록은 별도 유효성 정책으로 처리한다.

| A | B | A AND B | A OR B | NOT A |
|---|---|---|---|---|
| T | T | T | T | F |
| T | F | F | T | F |
| T | U | U | T | F |
| F | T | F | T | T |
| F | F | F | F | T |
| F | U | F | U | T |
| U | T | U | T | U |
| U | F | F | U | U |
| U | U | U | U | U |

표는 K101의 보수적 3상태 계산이며 Camunda FEEL and/or 및 DMN TCK의 ternary logic 시험을 참고했다. 이는 논리식의 단순 평가일 뿐, 모든 실제 정책 언어와 일치한다는 주장이 아니다. 상관 조건, 동일 변수를 여러 번 참조하는 복합식, 부작용, 단락 평가, 엔진 자체 기본값과 오류, hit policy, 동점 규칙이 있으면 실행기의 정식 의미를 별도 시험한다. 예를 들어 U OR NOT U는 이 표에서는 U이지만 동일 변수에 대한 가능한 세계의 항진식 해석에서는 T일 수 있다. 둘 중 하나를 무단 채택하지 않는다. 출처: https://docs.camunda.io/docs/components/modeler/feel/language-guide/feel-boolean-expressions/ ; https://dmn-tck.github.io/tck/tests.html

실제 사용을 추가로 확정하려면 matchedRules와 함께 원천 엔진의 평가/호출 이벤트를 저장한다. 일치한 규칙이 아닌 모든 평가된 후보의 명세와 실제 선택의 차이를 보존한다. matched rule 자체는 장비 동작 완료가 아니므로 후속 명령/응답을 별도 연결한다. 근거: https://docs.camunda.io/docs/8.9/apis-tools/typescript/api-reference/index/type-aliases/EvaluatedDecisionResult/ ; https://reference.opcfoundation.org/specs/OPC-10031-4/6.3.5

### 3.3 워크플로에서 일어나는 일 — skip, omit, failure, retry

Argo Workflows Enhanced Depends Logic은 v2.9 이후 작업 결과에 대한 의존식 표현을 제공한다. .Skipped는 when이 거짓, .Omitted는 depends가 거짓일 때의 상태이다. 무수식 task 이름은 호환성 규칙상 성공·skip·daemoned의 OR로 해석되므로, 무조건 '실행 성공'으로 매핑하면 틀린다. 문서가 정의한 동작을 추상화한 표는 다음과 같다. 출처: https://argo-workflows.readthedocs.io/en/latest/enhanced-depends-logic/ ; https://github.com/argoproj/argo-workflows/blob/main/docs/enhanced-depends-logic.md

| 기록된 상태 | 조건/실행 해석 | K101 매핑(제안) |
|---|---|---|
| Succeeded | 정상 종료 | 실행 완료 확인 |
| Failed, Errored | 비정상 종료 또는 기타 오류 | 시도 및 실패 구분; gate 자체의 False가 아님 |
| Skipped | 자체 when이 False | 해당 조건에 의해 건너뜀 |
| Omitted | depends가 False | 의존성 조건에 의해 생략 |
| Daemoned | 특수 수명주기 | 일반 완료로 강제 변환 금지 |
| 상태 기록 없음 | 해당 기록만으로 판단 불가 | Unknown 또는 진행 중(별도 증거 필요) |

실무 버전 차이도 존재한다. Argo의 공개 이슈 #9370(2022-08-16)은 Skipped와 Omitted의 편의 표현 차이를 설명했고 #10321(2023-01-06)은 v3.4.3에서 생략된 DAG 작업의 후속 조건을 재현 예제로 제기했다. 이슈는 사용자 보고이므로 해당 버전에서 독립적으로 재현됐다고 주장하지 않는다. 또한 upgrade 문서는 v4.0.7/v3.7.16에서 skipped/omitted 출력 참조 해결이 바뀌었다고 설명한다. 2026-09 공개 이슈 #15949의 유지보수자 설명은 기본값 없는 참조의 명시적 오류와 수정 버전을 제시한다. 따라서 rolling 문서의 '빈 문자열' 설명을 모든 Argo 버전의 영구적인 규칙으로 가져오지 않는다. 출처: https://github.com/argoproj/argo-workflows/issues/9370 ; https://github.com/argoproj/argo-workflows/issues/10321 ; https://github.com/argoproj/argo-workflows/blob/main/docs/upgrading.md ; https://github.com/argoproj/argo-workflows/issues/15949

GitHub Actions의 jobs.needs는 기본적으로 선행 작업 성공을 요구하며 실패/skip은 후속 skip으로 이어지지만 if/always() 등으로 동작을 다르게 설정할 수 있다. Apache Airflow의 Dag 문서도 작업의 순서와 실행 조건을 그래프 속성으로 설명한다. 단순한 DAG 간선만으로 해당 실행에서의 상태를 재구성할 수 없다는 제품 수준의 선례다. 출처: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax ; https://docs.github.com/en/actions/reference/workflows-and-actions/expressions ; https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html

**제안:** 실행 원장에는 gate evaluation, command issued, started, completed, failed, explicit skipped, omitted, canceled, attempt retry 등을 서로 다른 사건 종류로 둔다. 어떤 gate가 활성인 경우에도 해당 작업이 선택되지 않거나 실패할 수 있다. 반대로 조건이 거짓 또는 미확정인데 실행 기록이 있으면 실제 기록을 버리지 않고 규칙 위반/계측 불일치로 별도 심사한다. 실행의 관측 커버리지 없이 관측 없음에서 not executed를 자동 파생하지 않는다.

### 3.4 실제 실행 원장과 선언 매니페스트 — dbt 및 OpenTelemetry

dbt의 manifest.json은 프로젝트의 리소스 정의, 설정, 의존 관계 등을 기록하며 일부만 실행해도 대부분의 리소스가 포함된다(비활성 리소스 처리 등은 문서의 스키마에 따름). run_results.json은 해당 호출 결과의 상태·시간·unique_id 등을 기록하며 문서 설명상 실행된 노드가 대상이다. 두 산출물은 unique_id로 연결된다. 이 방식은 K101의 버전별 잠재 그래프와 실제 실행 사실을 서로 다른 산출물로 기록하는 데 적합한 선례이다. 출처: https://docs.getdbt.com/reference/artifacts/manifest-json ; https://docs.getdbt.com/reference/artifacts/run-results-json

특히 run_results에 누락된 노드가 반드시 실패한 것은 아니고 해당 실행에서 선택되지 않았을 수도 있다. 상태·selection arguments·호출 ID를 함께 해석해야 한다. 실행 통계의 rows_affected에서 -1은 계산 불가/비적용일 수 있으며 실제 음의 행 개수가 아니다. 출처: https://docs.getdbt.com/reference/artifacts/run-results-json

OpenTelemetry는 추적 데이터가 표본추출, 필터, 전송 실패·지연, 한도, 일부 조회, 진행 중 등의 이유로 불완전할 수 있음을 기술한다. 부모 span이 누락된 경우 불완전하다는 증거가 될 수 있지만 부모가 모두 있다고 완전한 것은 아니다. SDK의 DROP은 속성과 이벤트가 기록되지 않는 선택이다. 출처: https://opentelemetry.io/docs/specs/otel/trace/data-model/ ; https://opentelemetry.io/docs/specs/otel/trace/sdk/

**제안:** 비용이 큰 디버깅 trace는 sampling을 허용하되 판정·감사에 필요한 gate/결정/결과 원장은 손실 없는 별도 채널로 설계한다. 채널별 순번·기대 사건수·마감/적재 watermark·누락·샘플링 설정·마스킹 경로를 저장한다. OpenTelemetry 추적은 디버깅 증거이고 필수 실행 원장의 대체재가 아니다. 무작위 샘플링을 끈 상태에서도 전송 실패가 발생할 수 있다는 이유로 completeness를 별도로 검사해야 한다. 근거: https://opentelemetry.io/docs/specs/otel/trace/data-model/ ; https://www.openpolicyagent.org/docs/management-decision-logs

### 3.5 Named graph와 qualified relation: 실제 그래프 DB 설정이 의미를 바꾼다

일반 보고서의 W3C RDF/PROV 설명을 반복하지 않는다. 여기서는 구현의 차이를 다룬다.

| 구현·판본 | 실제 동작/설정 | 주의 | 출처 |
|---|---|---|---|
| Apache Jena Fuseki/TDB2 | tdb2:unionDefaultGraph true 설정으로 named graph의 합집합을 default graph로 사용 가능 | 버전·run·출처를 섞는 질문에서는 명시적 GRAPH 범위 지정. 테스트/운영의 옵션 동일성 확인 | https://jena.apache.org/documentation/fuseki2/fuseki-configuration.html |
| Jena TDB dynamic datasets | FROM과 FROM NAMED로 조회 데이터셋을 제한하고 union 설정이 default graph에 영향을 줌 | 데이터셋 기술 없는 질의를 독립 기준으로 쓰지 않음 | https://jena.apache.org/documentation/tdb/dynamic_datasets.html |
| Ontotext GraphDB 11.0 | FROM/FROM NAMED를 명시하지 않을 때 기본 그래프가 저장소 기본 및 named graph의 병합이며 named graph도 포함 | 기본 조회로 승인·미승인, 과거·현재를 실수로 합치지 않음. inferred/explicit 조회 설정도 고정 | https://graphdb.ontotext.com/documentation/11.0/query-behavior.html |
| Jena TDB2 | 트랜잭션을 전제로 하는 RDF 저장소이며 Fuseki와 연동 가능 | 규칙·관측·레지스트리의 일관된 읽기 스냅숏을 지정 | https://jena.apache.org/documentation/tdb2/ |

RDF dataset의 구조는 기존 보고서와 같이 사용한다. named graph는 조회 및 버전 범위이지 그 자체의 진리·승인·접근통제·완전성을 보증하지 않는다. W3C 일반 의미론 근거: https://www.w3.org/TR/rdf-concepts/#section-dataset ; https://www.w3.org/TR/rdf11-datasets/ . 실제 설정 차이는 위 제품 문서로 확인됐다.

권고하는 명시적 관계 자원은 다음과 같다(자체 업무 어휘, W3C PROV와 연결 가능). 같은 두 노드에 서로 다른 조건·의존 종류·버전이 걸리면 간선 ID를 별도로 둔다. 관계 속성을 관리하는 근거 패턴은 W3C qualified relation과 벤더의 구조화된 의존성 레코드이다. 출처: https://www.w3.org/TR/prov-o/#qualified-terms ; https://fmi-standard.org/docs/3.0/ ; https://docs.camunda.io/docs/8.9/apis-tools/typescript/api-reference/index/type-aliases/EvaluatedDecisionResult/

~~~trig
@prefix : <urn:k101:practice:> .
@prefix prov: <http://www.w3.org/ns/prov#> .

:policy-v7 {
  :edge-7 a :DependencySpec ;
    :from :sensor-value ; :to :control-decision ;
    :kind :InformationDependency ; :gate :sensor-good ;
    :ruleVersion :policy-v7 .
}
:run-R42 {
  :decision-R42-17 a prov:Activity ;
    :ruleVersion :policy-v7 ; :cutoffTick 120 ;
    prov:qualifiedUsage :use-17 .
  :obs-17 a :GateRecord ;
    :decision :decision-R42-17 ; :ruleVersion :policy-v7 ;
    :gate :sensor-good ; :value :True ; :quality :Good ;
    :availableTick 119 ; :sourceRecord :raw-17 .
  :use-17 a prov:Usage ; prov:entity :input-snapshot-17 ;
    :observedEdge :edge-7 ; :sourceRecord :trace-17 .
  :cmd-17 :selectedBy :decision-R42-17 ; :issuedTick 120 .
  :response-17 :respondsTo :cmd-17 ; :state :Completed .
}
~~~

예시는 데이터가 실제 관측됐을 때만 use/command/response가 존재하는 자체 fixture이다. 규칙이 True라고 use-17을 자동 생성하지 않는다. 실제 실행이 확인된 관계를 대상으로 하는 질의의 최소 형태(제안, 이 예시는 실행하지 않음):

~~~sparql
PREFIX : <urn:k101:practice:>
PREFIX prov: <http://www.w3.org/ns/prov#>
SELECT DISTINCT ?decision ?edge ?trace WHERE {
  GRAPH :run-R42 {
    ?decision :ruleVersion :policy-v7 ;
              prov:qualifiedUsage ?usage .
    ?usage :observedEdge ?edge ; :sourceRecord ?trace .
  }
  GRAPH :policy-v7 { ?edge a :DependencySpec . }
}
~~~

운영에서는 run, policy version, cutoff, logger version, 해시를 query parameters로 검증한다. 원시 사건은 선언 밖 관계나 모순까지 보존하므로, 선언 간선으로 제한하는 위 질의와 별도로 불일치 검사 질의를 둔다.

## 4. 실제 제조·물류 사례와 연구 문헌 관리

### 4.1 산업 사례의 증거 수준

**현장 사례 연구:** Dirk Werthmann, Dennis Brandwein, Carmen Ruthenbeck, Bernd Scholz-Reiter, Michael Freitag (2017), Towards a standardised information exchange within finished vehicle logistics based on RFID and EPCIS, International Journal of Production Research 55(14), 4136–4152. 저자 초록에 의하면 EPCIS 기반 InfoBroker와 RFID 차량 자동 식별을 완성차 물류의 두 사례에 적용하여 의사결정 지원을 위한 정보 교환을 검토하였다. 출처: https://doi.org/10.1080/00207543.2016.1254354 ; https://ideas.repec.org/a/taf/tprsxx/v55y2017i14p4136-4152.html . 전문은 구독 제한으로 이번에는 초록·서지까지만 확인했다. 처리량, 비용 개선율 및 비교 집단·불확실성: not found. 두 사례의 존재는 활성 의존성 조회 정확도 향상이나 본 자동차 inbound 판의 효과 크기를 보증하지 않는다.

**산업 매체 사례(2차 보고):** RFID Journal, RFID-based Automotive Network Project Achieves Its Goals(2012년경 기사, 공개 페이지), RAN 프로젝트에서 Daimler의 운반기 위치 정보 교환 및 Bosch–Opel의 RFID kanban/InfoBroker 적용을 설명한다. 해당 기사에 따르면 Bosch의 연료 분사기 공급용 kanban 태그 사건이 EPCIS 기반 Automotive Business Vocabulary 형태로 저장소에 전달되어 보충을 알리는 방식이다. 출처: https://www.rfidjournal.com/news/rfid-based-automotive-network-project-achieves-its-goals/83754/ . 기사에 근거한 산업 사례이지 독립 원자료·대조실험은 아니다. 정확한 전체 시스템 관측 커버리지와 K101 지표: not found.

이 사례에서 가져올 것은 운송물·명령·관측 사건을 ID로 연결하여 정보 교환하는 계약이다. 시뮬레이터에 없는 물리 lot ID를 임의로 소급해 부여하는 것이 아니다. 집계 수량만 관측되는 경우 quantity attribution과 실제 lot provenance의 차이를 명시한다. EPCIS 사양의 사건 시간과 저장 시각 구분을 적용한다. 출처: https://ref.gs1.org/epcis/ObjectEvent

### 4.2 이중언어와 출처, 구 용어를 다루는 상용 평가 관행

Microsoft Foundry의 Document Retrieval evaluator는 문헌별 인간 관련성 라벨과 검색 시스템의 반환 결과를 비교할 수 있도록 설계됐다. fidelity, NDCG, XDCG, Max Relevance, Holes 등의 지표를 제공하며 Holes는 관련성 판정 누락을 다룬다. 문서 검색과 생성 응답의 평가를 분리한다. 출처: https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/evaluation-metrics-built-in

AWS Bedrock RAG 평가 문서는 retrieval-only의 context relevance/coverage와 retrieve-and-generate의 faithfulness, citation precision/coverage 등을 별도로 제공한다. context coverage에 ground truth가 필요하다고 명시한다. 이는 검색 품질과 인용/주장 품질이 다른 평가 단위라는 구현상 근거이다. 단, LLM evaluator의 citation score는 독립된 제조 전문가의 claim–evidence 심사와 동일하다고 보증할 수 없다. 출처: https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html ; https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-eval-llm-results.html

**K101 제안(원장 열):**

| 평가 데이터 | 고유 키 | 필수 열 | 평가 금지사항 |
|---|---|---|---|
| query–document qrels | qid, query_version, document_version | language, old/current term scope, relevance grade, reviewer, reason, judged_at | 유사도 점수를 정답으로 쓰지 않음 |
| claim–evidence pairs | claim_version, evidence_span_or_set_version | source URL, page/table/section, 조건, 수량, 단위, 분모, support/refute/insufficient/not_relevant, reviewer | 출처 있음=입증됨으로 간주 금지 |
| active dependency | query_id, run/decision/version/edge | T/F/U, reason, 원시 gate 기록 참조 | 같은 엔진 출력으로 gold 자동 생성 금지 |
| actual execution | run/decision/attempt/event | 관측 사용/명시 미사용/미관측, coverage scope | 활성=True로 실제 사용 생성 금지 |

원장에는 기존 용어/현재 용어의 stable concept ID와 유효기간을 함께 제공한다. 한·영 표제어를 매핑하는 것은 검색 후보 생성을 위한 것이고, 의미가 변경된 옛 용어를 최신 개념의 무조건 동의어로 바꾸지 않는다. 질의가 과거 버전이면 그 시점 유효한 용어·규칙·보고서로 제한한다. 이는 K101 설계 제안이며 기존 조사에서 확인한 SKOS 어휘를 유지한다. 출처: https://www.w3.org/TR/skos-reference/ ; 평가 입력 구조의 실무 근거 https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators

독립 판정 절차: 심사자가 원문·정책 코드·원시 로그를 직접 보고 시스템 반환 결과와 별개로 라벨을 작성한다. 한·영 동등 질의라도 같은 정보 범위인지 별도로 검토한다. 상반된 주장이 있으면 지지/반박 양쪽 근거와 적용 조건을 유지한다. 심사자가 판정하지 않은 문서(Holes)와 심사 결과 불충분(insufficient)을 분리한다. 적합한 독립 심사자 수·한영 질의 분포·평가 신뢰도에 대한 K101 분야 실측: **not found**. 사전등록을 통해 위험·비용에 맞춰 결정한다.

## 5. (c) 실무 수치, 단위, 분모와 전이 가능성

### 5.1 직접 확인한 수치와 수치가 뜻하지 않는 것

| 출처/조건 | 공개 숫자 또는 계약 | 단위·분모 | 전이 조건 및 한계 |
|---|---|---|---|
| OPC UA DataValue §7.11.2 | 10 ps의 추가 시간 표현 해상도; 문서 예시 기본 UtcTime 해상도 100 ns이면 0~9,999에 해당하는 세부 위치를 표현하려면 10,000개 단계 | ps=10^-12 s, ns=10^-9 s. 100 ns/10 ps=10,000 | 표현의 분해능이지 센서 정확도, 샘플 간격, 네트워크 지연, 시계 동기 오차가 아님. K101의 tick 정확도 근거로 사용 불가. https://reference.opcfoundation.org/specs/OPC-10000-4/7.11 |
| ISO/IEC 25012:2008 공개 개요 | 15가지 데이터 품질 특성, 2가지 관점 | 특성 수·관점 수 | 품질 모델의 분류 개수이지 합격 비율이 아님. https://committee.iso.org/standard/35736.html |
| NIST AMS 400-2, Shao 2021 | 3개 구현 시나리오 | 시나리오 설계 수 | 현장 실행 횟수 또는 실측 정확도 아님. https://www.nist.gov/publications/use-case-scenarios-digital-twin-implementation-based-iso-23247 |
| Werthmann et al. 2017, IJPR | 완성차 물류 2개 적용 사례 | 사례 수 | 동일 inbound 비용 효과가 아님. 전문 접근 제한. https://doi.org/10.1080/00207543.2016.1254354 ; https://ideas.repec.org/a/taf/tprsxx/v55y2017i14p4136-4152.html |
| OpenTelemetry SDK env spec | traceidratio 및 parentbased_traceidratio의 sampling argument p in [0,1], 미설정 기본 1.0 | trace sampling 확률(무차원) | 해당 sampler가 선택됐을 때의 설정값. p=1이어도 전체 사건의 손실 없는 수집을 보증하지 않음. https://opentelemetry.io/docs/specs/otel/configuration/sdk-environment-variables/ |
| OpenTelemetry sampling 가이드 | 고용량 시스템에서 1% 이하가 대표적일 수 있다는 실무 설명 | 표본 trace/대상 trace의 비율 | 일반 사례 설명이지 모든 gate나 희귀 실패를 대표한다는 실측 보증 아님. 감사 원장에 그대로 적용 금지. https://opentelemetry.io/docs/concepts/sampling/ |
| dbt Run results JSON | elapsed_time 초; rows_affected가 구해지지 않거나 해당 없으면 -1 sentinel | s/invocation; 행 수 또는 sentinel | wall time과 시뮬레이션 시간을 구분, -1을 수량으로 합산 금지. https://docs.getdbt.com/reference/artifacts/run-results-json |
| Microsoft Foundry evaluator example | 관련성 grade 예시 1~5, 문서의 SDK 기본 0~4 | 관련성 라벨의 순서형 범위 | 등급 규약 예시일 뿐 정확도·합격 기준 아님. 번역 및 구 용어 질의에 적합한 라벨 정의를 따로 합의. https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators?view=foundry |

### 5.2 DMN TCK: 공개 적합성 결과를 올바로 읽기

DMN Technology Compatibility Kit 공개 페이지는 벤더별 결과와 테스트 목록, 재실행 방법 링크를 제공한다. 이번 조사에서 읽은 표의 동일 분모 3,391개에 대한 선택된 결과를 아래에 제시한다(전체 시장 제품 목록이 아니며, 제출 시점도 동일하지 않다). 출처: https://dmn-tck.github.io/tck/

| 엔진·버전 | 제출일 | 성공 | 실패 | 미지원 | 누락 | 성공/전체(자체 계산, 반올림) |
|---|---|---:|---:|---:|---:|---:|
| Goldman Sachs jDMN 10.0.0 | 2026-04-27 | 3391 | 0 | 0 | 0 | 100.00% |
| IBM BAMOE 9.5.0-ibm-0005 | 2026-06-30 | 3388 | 3 | 0 | 0 | 99.91% |
| Apache KIE Drools 10.2.0 | 2026-04-27 | 3388 | 3 | 0 | 0 | 99.91% |
| Engos DecisionToolkit 0.3.0 | 2026-04-29 | 3374 | 0 | 16 | 1 | 99.50% |
| QuantumDMN Engine 1.0.0 | 2026-02-20 | 3367 | 23 | 0 | 1 | 99.29% |
| Camunda DMN-Scala 1.9.0 | 2024-07-02 | 2850 | 0 | 385 | 156 | 84.05% |

$$
p_\mathrm{all}=\frac{N_\mathrm{pass}}{N_\mathrm{pass}+N_\mathrm{fail}+N_\mathrm{unsupported}+N_\mathrm{missing}},\qquad
p_\mathrm{executed}=\frac{N_\mathrm{pass}}{N_\mathrm{pass}+N_\mathrm{fail}} .
$$

N은 각각 테스트 사례 개수, p는 무차원 비율, %는 100배이다. 두 분모는 의미가 다르다. 예를 들어 Camunda의 이 오래된 제출은 실행된 것으로 분류된 2,850건에 대한 성공/실패 비율만 보면 100%이나 전체 대비로는 약 84.05%이다. 누락·미지원은 실패와 같지 않으며 제거하고 무조건 합격으로 계산해서도 안 된다. 위 계산은 해당 공개 표에 관한 산술이다. 최신 Camunda 8.9의 전체 성능이나 현재 시장 순위로 해석하지 않는다. 제출된 결과가 독립된 시험기관 인증 또는 동시점의 무작위 실험이라는 증거는 not found. 원문: https://dmn-tck.github.io/tck/

K101에는 위 방식처럼 pass/fail/unsupported/missing을 분모에서 숨기지 않는 판정표를 가져오는 것이 중요하다. TCK 통과율을 활성 의존성 precision으로 환산하는 공식은 **not found**.

### 5.3 기록 완전성·측정 품질·성능을 별도 계량

아래는 K101에 제안하는 계측 지표이다. 출처의 수치가 아니라 OpenTelemetry의 불완전 trace 문제, OPC UA의 품질·시간, OPA decision log, dbt 실행 결과의 개념을 적용한 정의이다. 출처: https://opentelemetry.io/docs/specs/otel/trace/data-model/ ; https://reference.opcfoundation.org/specs/OPC-10000-4/7.11 ; https://www.openpolicyagent.org/docs/management-decision-logs ; https://docs.getdbt.com/reference/artifacts/run-results-json

$$
C_{\mathrm{audit}}=\frac{|\mathrm{distinct\ expected\ events\ observed}|}{|\mathrm{expected\ event\ IDs}|},\quad
C_{\mathrm{gate}}=\frac{N_T+N_F}{N_T+N_F+N_U}
$$

$$
M_{\mathrm{late}}=\frac{N(t_a>c_d)}{N_{\mathrm{time\ auditable}}},\qquad
M_{\mathrm{bad}}=\frac{N_{\mathrm{unusable}}}{N_{\mathrm{quality\ checked}}}.
$$

모두 0~1 무차원, N은 범위 내 사건 또는 결정-간선 쌍의 개수이다. C_audit의 분모는 독립 원장·실행기 계약에서 기대 ID를 얻었을 때만 정의한다. C_gate는 후보 관계별 증거가 확인 가능한 비율이지 물리 세계의 참 비율이 아니다. 품질 미확인과 품질 불량, 중복과 누락, 시점 초과와 시계 불명을 별도 집계한다. 분모를 알 수 없거나 0이면 NA로 기록한다.

독립 Bernoulli trace sampling을 가정한 단순 설명(제안된 이론적 계산): N개의 적격 trace를 확률 p로 각각 선택한다면 E[n]=pN, P(모두 미선택)=(1-p)^N이다. N은 trace 수, n은 선택 수, p는 설정된 선택 확률이며 단위 없는 확률이다. 이 관계는 independent sampling이라는 가정에 의존하며 tail sampling·부모 기반 연동·필터·실패를 그대로 묘사하지 않는다. 희귀 gate 오류 한 건에서 p=0.01이라면 그 한 trace의 관측 가능성을 1%로 가정하는 예시일 뿐이고 실제 계측 손실까지 고려한 결과는 아니다. 출처(설정 의미): https://opentelemetry.io/docs/specs/otel/configuration/sdk-environment-variables/ ; https://opentelemetry.io/docs/specs/otel/trace/data-model/

비용은 p50/p95/p99 query latency(ms/query), ingest latency(ms/event), 저장량(byte/decision), 실행기 추가 지연(ms/decision), 이벤트 누락률(건수/기대 사건수), replay 일치율(일치 결과/검증 대상 결과)을 같은 조건에서 측정할 것을 권고한다. 실제 K101의 적정 지연 범위·로그 용량·허용 손실률 및 산업 채택률: **not found**. Fuseki 설정 문서의 queryTimeout=1000 ms는 설정 예이지 measured latency가 아니다(https://jena.apache.org/documentation/fuseki2/fuseki-configuration.html). 생산 규모와 시간 예산을 고정하지 않고 임계값을 제시하지 않는다.

## 6. (d) 공개 검증 자료: 조건 참/거짓과 미관측을 구별하는 fixture

### 6.1 외부 자료의 직접 적합성 및 이용 조건

| 공개 자료 | 확인한 시험/예제 | 접근 조건 및 재현 방법 | 한계 |
|---|---|---|---|
| DMN TCK, TestCases 및 공개 목록 | 0106-feel-ternary-logic-test-01의 001~009는 true/false/null의 9가지 이항 조합; 0107의 001~003은 NOT 3가지; 0057 context test의 009는 없는 멤버 접근; 1150 boxed conditional의 001~003은 true/false/non-boolean | 공개 GitHub https://github.com/dmn-tck/tck 및 https://dmn-tck.github.io/tck/tests.html . 저장소 README는 사례를 자유롭게 접근 가능한 attribution/share-alike 방식으로 제공하겠다는 목표를 밝히며 LICENSE-ASL-2.0.txt도 목록에 있다. 정확한 테스트 파일별 라이선스 범위는 원문 열기 제한으로 not found. 재배포 전 해당 파일 고지 확인, 본 보고서는 ID와 자체 파생 입력만 인용 | null 논리 테스트는 실제 미관측 실행 로그와 다름. raw XML 일부 fetch 실패. 공식 runner를 이번 조사에서 실행하지 않음 |
| Argo Workflows, dag-enhanced-depends.yaml | B/C 선행 작업의 결과에 따라 should-execute와 should-not-execute를 정의한 공개 예제; .Skipped와 .Omitted 규격 | https://github.com/argoproj/argo-workflows/blob/main/examples/dag-enhanced-depends.yaml ; https://argo-workflows.readthedocs.io/en/latest/enhanced-depends-logic/ ; 공개 소스의 LICENSE https://github.com/argoproj/argo-workflows/blob/main/LICENSE (Apache-2.0). 실제 실행에는 해당 Kubernetes/Argo와 컨테이너 환경 필요 | 결과 없음과 실행되지 않음이 같지 않음. 예제가 로그 누락의 독립 gold를 제공하지 않음. 버전과 참조 이미지 고정 필요. |
| Argo 공개 이슈 #10321 및 #15949 | v3.4.3의 omitted 의존 재현 예제, 후속 버전 skipped/omitted 출력 문제 보고·수정 설명 | https://github.com/argoproj/argo-workflows/issues/10321 ; https://github.com/argoproj/argo-workflows/issues/15949 . 공개 열람. 이슈에 붙은 코드의 독립적인 재배포 허가는 not found이므로 복사 대신 링크 | 이슈는 자체 신고 또는 유지보수자 설명이며, 이번에 실행하지 않음 |
| OPA Policy Testing, Rego default/undefined | policy test의 PASS/FAIL/ERROR/SKIPPED, --fail-on-empty, default에 의해 undefined 결과가 달라지는 공개 문서 예제 | https://www.openpolicyagent.org/docs/policy-testing ; https://www.openpolicyagent.org/docs/policy-language ; https://www.openpolicyagent.org/docs/rest-api . 공개 열람 및 자체 테스트 입력 작성 가능. 문서 코드의 별도 재배포 조건 not found. 원문을 링크하고 예제는 자체 작성 | 테스트 rule undefined가 FAIL인 것은 제품 시험 의미이며 K101 관측 상태 U를 F로 바꾸는 근거가 아님 |
| OPA decision logs | 정책 질의/입력/결과/번들 revision 예제와 erased/masked 기록 예제 | https://www.openpolicyagent.org/docs/management-decision-logs . 공개 문서의 예제 JSON을 참조. 서비스 및 접근권한 설정 필요 | 운영 로그에는 민감 입력의 마스킹이 필요할 수 있음. 마스킹된 정보로 재실행을 완전히 복원할 수 있는지는 별도 검증 |
| FMI Reference FMUs 및 validation 도구 | importer 검증용 참조 모델, static checker와 시뮬레이션 구별 | https://fmi-standard.org/validation/ ; https://fmi-standard.org/downloads/ . 공식 다운로드와 프로젝트 링크. 개별 배포물의 라이선스 고지 확인. 본 보고서에서는 FMU 바이너리/측정 데이터 재배포 안 함 | 해당 모델에서 runtime gate on/off/unobserved의 독립 qrels 제공 여부: not found. 이번에 FMU 실행 안 함 |
| Jena/Fuseki 설정 및 GraphDB 예제 질의 | named graph와 default graph 차이, union 옵션 | https://jena.apache.org/documentation/fuseki2/fuseki-configuration.html ; https://graphdb.ontotext.com/documentation/11.0/query-behavior.html . Jena 공개 문서·Apache 프로젝트; GraphDB 문서는 공개 열람, 제품 실행/라이선스는 해당 에디션 조건 확인 | 그래프 범위 테스트이며 gate의 업무 진리나 독립 gold가 아님 |
| Microsoft Foundry/AWS Bedrock 평가 예제 | qrels에 해당하는 관련성 라벨 및 검색 결과 입력, context/citation 지표 | https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html . 공개 문서; 제품 실행에는 계정/서비스 권한 및 비용 가능 | 실제 이중언어 제조 평가 데이터가 공개된 것은 아님. 상용 평가 모델의 독립성도 보장하지 않음 |

**직접 요구한 공개 데이터(실제 제조 run, gate enabled/disabled/unobserved, 버전별 의존성 query 및 독립 판정 답안, 이용조건을 한 세트로 제공): not found.** 위 자료는 부분 시험의 외부 근거이다. 공개 명세를 기초로 시험을 파생하는 경우 반드시 자체 파생 및 심사 여부를 명시한다.

### 6.2 외부 의미를 고정한 파생 시험: 활성/비활성/미관측

Camunda FEEL/TCK의 세 입력값과 OPA의 undefined/default에 기반한 자체 gate fixture:

| 파생 테스트 | 관측 입력 (A,B) | A AND B 결과 | A를 직접 gate로 쓰는 관계 | 근거/제약 |
|---|---|---|---|---|
| Enabled | T,T | T | active | TCK 0106 case 001; https://dmn-tck.github.io/tck/tests.html |
| Disabled | F,T | F | inactive | TCK 0106 case 002 |
| Unobserved | A 기록 없음, B=T | U | unknown | TCK 0106 case 003의 null 연산 의미를 참조하되 기록 결측은 K101 자체 파생 |
| Partial decision | A 기록 없음, B=F | F | unknown | FEEL false and null; https://docs.camunda.io/docs/components/modeler/feel/language-guide/feel-boolean-expressions/ |
| Explicit safe default | A 기록 없음, 실제 실행 정책은 allow=false | audit U | unknown, 조치는 차단 | OPA default/undefined 사례를 참조한 자체 정책; https://www.openpolicyagent.org/docs/policy-language |
| Conflict | 동일 평가 범위 A=T와 A=F, B=T | U | unknown | K101 자체 충돌 처리; 실제 결정 로그 보존 근거 https://www.openpolicyagent.org/docs/management-decision-logs |
| Late/cross-version | A=T가 cutoff 이후 또는 이전 정책 버전에만 존재 | B=T일 때 U | unknown | OPC UA 시각 구분과 Camunda 정의 버전; https://reference.opcfoundation.org/specs/OPC-10000-4/7.11 ; https://docs.camunda.io/docs/8.9/apis-tools/typescript/api-reference/index/type-aliases/EvaluatedDecisionResult/ |

OPA 구현을 채택한다면 아래는 문서의 원리를 참고한 자체 테스트 입력이다(이번에 OPA 자체는 실행하지 않음). Rego v1 문법 기준이며 운영 allow와 감사 gate 결과를 분리한다.

~~~rego
package k101
import rego.v1

gate := input.a if is_boolean(input.a)
default allow := false
allow if gate == true

test_enabled if gate with input as {"a": true}
test_disabled if gate == false with input as {"a": false}
test_unobserved if {
    not gate == true with input as {}
    not gate == false with input as {}
    allow == false with input as {}
}
~~~

gate 결과가 없는 것과 allow의 false를 서로 다른 필드로 기록해야 한다. 원문 참고: https://www.openpolicyagent.org/docs/policy-language ; https://www.openpolicyagent.org/docs/policy-testing . opa test --fail-on-empty로 실행하는 별도 환경에서 이 테스트 및 결과 형식을 실제 검증하도록 제안한다. 다음 §7은 실제 실행한 RDFLib 시험이며 이 OPA 예제의 결과를 포함하지 않는다.

### 6.3 현장 회귀시험에서 추가할 강한 음성 대조

다음은 채택 시험용 설계이며 이 보고서의 실험 범위 밖이다.

- FMI modelDescription에서 dependencies 속성 누락/빈 문자열/명시 목록을 각각 import하고 후보 집합을 비교한다. unknown 구조가 no dependency로 변환되면 실패. 규격: https://fmi-standard.org/docs/3.0/
- Argo 예제의 skip/omit/실패를 분리하고, 버전별 upgrade 동작을 재현한다. 실제 로그를 저장하고 관측 경로를 일부 의도적으로 가린 버전을 별도 생성한다. 규격/사례: https://argo-workflows.readthedocs.io/en/latest/enhanced-depends-logic/ ; https://github.com/argoproj/argo-workflows/blob/main/docs/upgrading.md
- dbt manifest에는 있지만 run results에는 없는 리소스, 다른 invocation의 결과, status와 compiled code의 차이를 검사한다. 출처: https://docs.getdbt.com/reference/artifacts/manifest-json ; https://docs.getdbt.com/reference/artifacts/run-results-json
- OPC UA Good/Uncertain/Bad/null과 값이 맞더라도 available 시점이 늦은 입력을 조합한다. 품질 지원 없는 서버의 Good도 대조한다. 출처: https://reference.opcfoundation.org/specs/OPC-10000-4/7.11
- graph union default true/false, named graph 범위, 두 정책 버전의 동명 edge, inference regime, transaction snapshot을 교차 시험한다. 출처: https://jena.apache.org/documentation/fuseki2/fuseki-configuration.html ; https://graphdb.ontotext.com/documentation/11.0/query-behavior.html
- gate true + 명령 미선택, gate false + 실제 사용 로그, 재시도 중단, 선택 완료와 물리 결과 실패, 실행 완료와 경제성 실패, 마스킹된 증거를 각각 시험한다. 실제 명령/응답 구조 근거: https://reference.opcfoundation.org/specs/OPC-10031-4/6.3.5 ; 마스킹: https://www.openpolicyagent.org/docs/management-decision-logs

## 7. (e) 실제 재현 시험: 정적 그래프 대 한정 그래프 대 원시 로그

### 7.1 가설·기준군·분모

기존 K101의 단일 gate 9쌍 시험을 복제하지 않는다. 이번에는 두 개 gate와 버전별 복합 조건을 둔다. 실무 자료에서 드러난 Bad 품질, 미래/이전 버전, 충돌, 값 결측을 추가한다. 외부의 TCK가 논리 연산에 관한 근거를 주더라도 아래 원시 실행 기록과 정답은 본 보고서가 만든 합성 데이터이며 독립 심사자에 의해 판단되지 않았다.

- B0(static): 정확한 버전의 선언 간선을 모두 확인 활성이라고 반환하는 단순 기준군.
- B1(graph): named graph에서 명시적 버전·cutoff·품질을 적용해 gate 증거를 조회하고 3상태를 계산하는 한정 관계 방식.
- B2(raw): 동일 원시 이벤트 리스트와 동일 버전/정보를 직접 조회하고 가능한 Boolean 조합을 평가하는 강한 비교군. RDF가 없이 같은 의미를 재현할 수 있는지 확인한다. B1은 3상태 min 연산, B2는 가능한 Boolean 값 열거로 이 사례의 독립 입력을 평가한다.
- 모든 방법은 같은 결정-간선 28쌍을 대상으로 한다. B0는 정적 구조 질문에는 적합하지만 확인 활성 질문에서 비교하는 음성 대조군이다. B2는 그래프의 고유 장점에 대한 검증이다.
- 개발 v1 세 결정(on/off/missing), 보류 v2 네 결정(late/bad/conflict/holdoff). v2에서는 같은 edge ID에 다른 규칙을 연결한다. 보류는 구조상 분할이며 데이터를 보고서 저자가 모두 설계했기 때문에 독립적 블라인드 holdout은 아니다.

규칙 표:

| 간선 | v1 | v2 |
|---|---|---|
| base | Always | Always |
| fast | A | A AND B |
| guarded | A AND B | B |
| recovery | NOT A | NOT A |

합성 입력의 cutoff=10 ticks. 정상 입력의 available=9, 늦은 입력=11. Bad 또는 버전 불일치는 허용 증거가 아니다. 이 fixture에서는 관측 품질 Good만 허용하고 동일한 평가 ID의 상충을 미확정 처리한다.

| 사례 | 실제 합성 원시 이벤트 | 수동 명시 기대(base, fast, guarded, recovery) |
|---|---|---|
| on | v1 A=T B=T Good | T T T F |
| off | v1 A=F B=T Good | T F F T |
| missing | v1 B=F만 Good | T U F U |
| late | v2 A=T at 11; v1 A=T at 9; v2 B=T at 9 | T U T U |
| bad | v2 A=F Bad; B=F Good | T F F U |
| conflict | v2 A=T와 A=F 모두 Good; B=T Good | T U T U |
| holdoff | v2 A=F B=T Good | T F T T |

### 7.2 코드 전체 및 실행 방법

실행 환경: Python 3.13.5, RDFLib 7.5.0(실행 출력으로 확인). 아래 스크립트를 저장하여 python k101_practice_test.py로 실행한다. 라이브러리 설치 예: python -m pip install rdflib==7.5.0. 네트워크나 다른 데이터 파일 없이 자체 데이터를 생성한다. 조회의 근거 표준: https://www.w3.org/TR/sparql11-query/ ; 라이브러리 https://rdflib.readthedocs.io/ . 아래 코드가 이번에 실제 실행한 코드이다.

~~~python
from rdflib import Dataset, Namespace, Literal
from collections import defaultdict
import rdflib, sys
N=Namespace('urn:k101p:'); ds=Dataset(default_union=False)
rules={1:{'base':'1','fast':'A','guarded':'AB','recovery':'!A'},
       2:{'base':'1','fast':'AB','guarded':'B','recovery':'!A'}}
# record: (rule version, gate, value, available tick, quality)
# all decisions cutoff=10, T/F are observed booleans, Good is allowed
cases={
 'on': (1,[(1,'A','T',9,'Good'),(1,'B','T',9,'Good')]),
 'off': (1,[(1,'A','F',9,'Good'),(1,'B','T',9,'Good')]),
 'missing':(1,[(1,'B','F',9,'Good')]),
 'late':(2,[(2,'A','T',11,'Good'),(1,'A','T',9,'Good'),(2,'B','T',9,'Good')]),
 'bad':(2,[(2,'A','F',9,'Bad'),(2,'B','F',9,'Good')]),
 'conflict':(2,[(2,'A','T',9,'Good'),(2,'A','F',9,'Good'),(2,'B','T',9,'Good')]),
 'holdoff':(2,[(2,'A','F',9,'Good'),(2,'B','T',9,'Good')]),
}
# manually specified reference, not independently adjudicated
# columns: base, fast, guarded, recovery
ref=dict(zip(cases,['TTTF','TFFT','TUFU','TUTU','TFFU','TUTU','TFTT']))
keys=['base','fast','guarded','recovery']
for v,edges in rules.items():
 for edge,expr in edges.items(): ds.graph(N[f'rule{v}']).add((N[edge],N.expr,Literal(expr)))
for d,(v,rows) in cases.items():
 g=ds.graph(N[d])
 for i,(w,k,x,t,q) in enumerate(rows):
  for p,o in [('version',w),('gate',k),('value',x),('available',t),('quality',q)]:
   g.add((N[f'{d}-{i}'],N[p],Literal(o)))

def combine(expr,a,b):
 if expr=='1': return 'T'
 if expr=='A': return a
 if expr=='B': return b
 if expr=='!A': return {'T':'F','F':'T','U':'U'}[a]
 return min(a,b,key='FUT'.index)

def graph(d,v):
 obs=defaultdict(set)
 for k,x in ds.query(f'''PREFIX : <urn:k101p:>
 SELECT ?k ?x WHERE {{ GRAPH <{N[d]}> {{ ?ev :version {v};
 :gate ?k; :value ?x; :available ?t; :quality "Good" .
 FILTER(?t <= 10) }} }}'''):
  obs[str(k)].add(str(x))
 state=lambda k: next(iter(obs[k])) if len(obs[k])==1 else 'U'
 return {str(e).split(':')[-1]:combine(str(expr),state('A'),state('B'))
         for e,expr in ds.query(f'''PREFIX : <urn:k101p:>
 SELECT ?e ?expr WHERE {{ GRAPH <{N[f'rule{v}']}> {{ ?e :expr ?expr }} }}''')}

def raw(v,rows):
 # possible values of a gate under missing/conflicting accepted evidence
 def poss(k):
  s={x for w,g,x,t,q in rows if w==v and g==k and t<=10 and q=='Good'}
  return [next(iter(s))=='T'] if len(s)==1 else [False,True]
 ans={k:set() for k in keys}
 for a in poss('A'):
  for b in poss('B'):
   vals=[True,a if v==1 else a and b,a and b if v==1 else b,not a]
   for k,x in zip(keys,vals): ans[k].add(x)
 return {k:'U' if len(s)>1 else 'T' if True in s else 'F' for k,s in ans.items()}

pred={d:graph(d,v) for d,(v,rows) in cases.items()}
rawpred={d:raw(v,rows) for d,(v,rows) in cases.items()}
truth={d:dict(zip(keys,s)) for d,s in ref.items()}
assert pred==truth==rawpred
print(sys.version.split()[0],rdflib.__version__)
for d in cases: print(d,''.join(pred[d][k] for k in keys))
for label,ids in [('dev',list(cases)[:3]),('hold',list(cases)[3:]),('all',list(cases))]:
 pairs=[(d,k) for d in ids for k in keys]
 for name,p in [('static',{d:dict.fromkeys(keys,'T') for d in ids}),('graph',pred),('raw',rawpred)]:
  tp=sum(truth[d][k]=='T' and p[d][k]=='T' for d,k in pairs)
  fp=sum(truth[d][k]!='T' and p[d][k]=='T' for d,k in pairs)
  fn=sum(truth[d][k]=='T' and p[d][k]!='T' for d,k in pairs)
  u=sum(truth[d][k]=='U' and p[d][k]=='T' for d,k in pairs)
  print(label,name,tp,fp,fn,u,round(tp/(tp+fp),4),round(tp/(tp+fn),4))
~~~

주의: 이 최소 시험은 관측 그래프의 이름이 해당 결정 ID인 것을 신뢰한다. 실제로는 graph ID와 decision/run의 관계를 검증하고, 복수 그래프·명시적 오류·마스킹·eventTick 및 명시 U를 지원해야 한다. T/F만 입력되는 제한된 fixture이므로 combine의 fallback이 AB 연산인 것은 정상 입력 전제이다. 운영에서는 허용되지 않은 expr을 reject하고 자료형/범위를 검사한다. 또한 B2의 가능한 세계 열거는 두 gate 독립 가능 조합으로 제한되며 임의 상관 논리에 대한 보편적 동등성 증명이 아니다. edge의 문자열 끝만 비교하는 코드도 동일 namespace를 전제로 하므로 운영에서 전체 IRI와 버전을 비교한다.

### 7.3 실행 결과 및 지표

관측된 출력:

~~~text
3.13.5 7.5.0
on TTTF
off TFFT
missing TUFU
late TUTU
bad TFFU
conflict TUTU
holdoff TFTT
dev static 6 6 0 2 0.5 1.0
dev graph 6 0 0 0 1.0 1.0
dev raw 6 0 0 0 1.0 1.0
hold static 8 8 0 5 0.5 1.0
hold graph 8 0 0 0 1.0 1.0
hold raw 8 0 0 0 1.0 1.0
all static 14 14 0 7 0.5 1.0
all graph 14 0 0 0 1.0 1.0
all raw 14 0 0 0 1.0 1.0
~~~

출력의 열은 분할, 방법, TP, FP, FN, gold U인데 T로 반환한 수, precision, recall이다. 정답 집합 G는 '확인된 활성'으로 수동 정의된 결정-간선 쌍이고 반환 P 역시 확인 활성 집합이다. 지표 정의는 기존 보고서의 표준 IR 식과 동일하다. 출처: https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html

$$
TP=|P\cap G|,\quad FP=|P\setminus G|,\quad FN=|G\setminus P|
$$
$$
\mathrm{Precision}=\frac{TP}{TP+FP},\quad
\mathrm{Recall}=\frac{TP}{TP+FN},\quad
F_1=\frac{2TP}{2TP+FP+FN}.
$$

TP, FP, FN은 쌍의 개수이며 지표는 무차원이다. 분모가 0인 경우 NA로 보고하고 빈 정답/빈 반환을 별도 집계한다. 전체 micro 집계는 각 결정의 개수를 합산한 비율이다. U가 확인 활성이라고 반환되면 이 계약에서 FP가 되지만 실제 세계에서 F임을 입증하는 것은 아니다.

| 분할 | 방법 | TP | FP | FN | P | R | F1 | gold U 과잉 활성 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| dev 12쌍 | B0 | 6 | 6 | 0 | 50% | 100% | 66.67% | 2/2 |
| dev | B1 | 6 | 0 | 0 | 100% | 100% | 100% | 0/2 |
| dev | B2 | 6 | 0 | 0 | 100% | 100% | 100% | 0/2 |
| hold 16쌍 | B0 | 8 | 8 | 0 | 50% | 100% | 66.67% | 5/5 |
| hold | B1 | 8 | 0 | 0 | 100% | 100% | 100% | 0/5 |
| hold | B2 | 8 | 0 | 0 | 100% | 100% | 100% | 0/5 |
| 전체 micro 28쌍 | B0 | 14 | 14 | 0 | 50% | 100% | 66.67% | 7/7 |
| 전체 | B1 | 14 | 0 | 0 | 100% | 100% | 100% | 0/7 |
| 전체 | B2 | 14 | 0 | 0 | 100% | 100% | 100% | 0/7 |

검산: 전체 28쌍 중 T=14, F=7, U=7이다. B1/B2의 상태별 수동 정답 일치 28/28은 assert로 검사했다. B0는 F 7쌍과 U 7쌍을 활성으로 잘못 반환한다. 전체 확인율 C_gate=(14+7)/28=75%. 미확정 비율 7/28=25%. 이 값들은 합성 fixture의 비율이며 생산 중의 누락률이 아니다.

B1 대 B0의 precision 개선은 +50 percentage points지만 B1 대 B2의 개선은 0 percentage points이다. 정적 기준군을 이겼다는 결과만으로는 RDF로 전환할 이유가 충분하지 않다. B2와 동일한 결과는 이 제한된 모델에서 원시 로그 접근으로도 정확한 답을 만들 수 있음을 보여 준다. U 중 실제 참인 수를 m이라 하고 다른 21쌍의 진리를 안다고 가정하면 0<=m<=7; B1의 실제 활성 recall은 14/(14+m), 즉 66.67~100%가 가능하다. B0의 실제 활성 precision은 (14+m)/28, 즉 50~75%이다. 이는 미관측 실제 진리를 바꿔 본 산술 민감도이지 통계적 신뢰구간이나 제조 현장의 범위가 아니다.

이 시험은 활성 간선 조회만 실제 실행했다. execution usage, 문헌 retrieval, claim evidence, 엔진 간 성능 비교, 실제 장비 계측 정확도는 실행하지 않았다. 이 네 가지의 독립 결과: not found.

## 8. 독립 평가 및 채택·기각 판정 계약

### 8.1 강한 기준군과 독립 판정

실제 운영 도입의 최소 조건(제안):

1. 현재 제품의 실제 조회(B_prod), 원시 로그/직접 코드(B_raw), 명시적 named graph/조건 조회(B_graph)를 같은 자료·정보·시간으로 비교한다. 정적 B0만 이겨서는 안 된다.
2. 기준군과 실험군에 같은 정책 릴리스, 원시 관측 및 보고서 버전, 쿼리 언어 범위, 계측 커버리지, 후보 목록과 top K를 제공한다. 변경된 계측 자체의 효과와 그래프 표현 효과를 분리하기 위해 같은 로그를 양쪽에 제공하는 arm을 추가한다.
3. 외부 표준 시험은 적합성 gate로 먼저 수행한다. 다음으로 다른 정책 버전·다른 시나리오·다른 용어의 실제 holdout을 별도 팀이 고정한다. 합성 개발자 정답을 그대로 사용하지 않는다.
4. 복제·번역·개정본 및 동일 run의 연쇄 결정을 서로 다른 분할에 흩어 놓지 않는다. 동일 정책·시나리오·seed의 관련 사례를 그룹화하여 평가한다. 심사자가 시스템 생성 간선을 정답으로 복사하지 않도록 블라인드 원시 근거를 제공한다.
5. independent qrels는 실제 질문과 문헌 판본의 관계, claim–evidence는 주장과 원문 근거 판본의 관계, active-dependency는 결정-간선-정책 버전, observed-use는 원시 event와 연결한 관계로 각각 보존한다. 심사자 최초 답과 합의 후 답을 보존하고 미심사·충돌을 분모에서 은폐하지 않는다.
6. 운영 기준은 수용 목적, 위험, 측정 비용에 따라 미리 승인한다. exact threshold(최저 precision/recall, 허용 시간/저장량, 허용 오류 건수)는 기존 제품 데이터로 결정한다. 이 프로젝트의 정당한 숫자는 not found.

표준/제품 근거: VDI 시뮬레이션 V&V 범위 https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; NASA 프로젝트별 수용 기준 https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; Microsoft의 독립 관련성 라벨 입력 https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; AWS의 retrieval/citation 지표 분리 https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html . 위 상세 절차 자체는 보고서의 제안이며 각 표준의 직접 요구가 아니다.

### 8.2 평가량의 명확한 단위

| 지표 | 정의/분모 | 해석 |
|---|---|---|
| P_active, R_active | §7.3 식, (run, decision, version, edge) 쌍 | 확인 활성 검색 정확도 |
| U_over | 활성이라고 반환한 gold U 쌍 수 / 심사된 gold U 전체 쌍 수 | 미확정 과잉 단정 |
| F_over | 활성이라고 반환한 gold F 쌍 수 / 심사된 gold F 전체 쌍 수 | 확인 비활성 과잉 단정 |
| U_recall | U라고 올바르게 반환한 gold U / gold U | 불확실성 보존 |
| P_use, R_use | 실제 사용이라고 반환한 사건-간선 쌍과 독립 관측 사용 gold의 P/R | 실제 실행 관측 검색 |
| P_doc@K, R_doc@K | 상위 K개 검색 결과의 관련 문헌 판본 쌍/반환수, 관련 문헌 전체 중 적중수 | 독립 qrels 범위의 검색 품질 |
| P_evidence, R_evidence | 독립 심사한 claim×evidence set 판본 쌍의 TP/반환수 및 TP/정답수 | 근거 검색; support/refute 방향 오류를 별도 분류 |
| Holes ratio (자체 정의) | 반환됐으나 미심사인 문헌 판본 쌍 수 / 반환 문헌 판본 쌍 수 | 미심사와 비관련 분리 |
| C_audit, C_gate | §5.3 | 계측 완전성 및 상태 확인율 |
| Cost | byte/decision, ms/query, ms/decision, ingest events/s | 실제 운영의 부하와 제약 |

모두 개수로 나눈 무차원 비율 또는 표시된 물리/계산 단위이다. micro와 macro를 함께 제시하고, 무정답 질의의 처리와 미심사 후보에 대한 정책을 사전 고정한다. 문헌의 graded relevance를 적용할 경우 DCG의 한 가지 자체 평가 규약을 명시할 수 있다.

$$
DCG@K=\sum_{j=1}^{K}\frac{2^{rel_j}-1}{\log_2(j+1)},\qquad
nDCG@K=\frac{DCG@K}{IDCG@K}.
$$

j는 순위(개), rel_j는 심사한 순서형 관련성 등급, IDCG는 같은 판정셋을 이상적으로 정렬했을 때 동일 규약으로 산출한 값이다. 무차원 지표이며 IDCG=0인 경우 NA. 이는 일반 IR의 계산 규약을 자체로 고정한 것이고 Microsoft 제품의 정확한 내부 구현과 동일하다고 주장하지 않는다. 문서가 nDCG와 fidelity 등을 별도 제공하는 근거: https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators . 이 지표만으로 evidence support가 입증되지는 않는다.

paired 비교는 같은 독립 결정/실행 그룹에서
$$
\Delta P=P_\mathrm{graph}-P_\mathrm{raw},\qquad
\Delta R=R_\mathrm{graph}-R_\mathrm{raw}
$$
로 계산한다. 무차원 차이, 100배가 percentage points. 같은 run의 수천 간선을 독립 표본처럼 처리하지 말고 시나리오/정책/실행의 독립 단위로 재표집할 통계 계획을 고정한다. 본 프로젝트의 실제 variance, 신뢰구간, 표본 수 추정은 not found.

### 8.3 무엇이 제안을 반증하는가

**의미 계약 반증(필수 실패):** 명시적인 False가 다른 버전의 True 때문에 활성으로 바뀌거나, U를 비활성으로 단정하거나, 이후 수집한 정보를 과거 컷오프에 주입하거나, 실제 실행 기록을 rule 상태에 맞춰 지워 버리거나, FMU의 미제공 의존성 목록을 빈 목록으로 해석하는 경우. 데이터·계측·엔진·질의·버전 변환 중 오류 원인을 조사한다. 근거: https://fmi-standard.org/docs/3.0/ ; https://reference.opcfoundation.org/specs/OPC-10000-4/7.11 ; https://docs.camunda.io/docs/8.7/apis-tools/camunda-api-rest/specifications/evaluate-decision/ ; https://argo-workflows.readthedocs.io/en/latest/enhanced-depends-logic/

**검색 개선 가설 반증:** 동등한 의미의 B_raw/B_prod에 비해 독립 holdout에서 precision 또는 recall의 실질 개선이 없고 설명/교차 문헌 검색의 이점도 없거나, 과잉 보류로 recall이 사전 승인한 기준보다 나빠지면 그래프 중심 실행 검색의 우위를 기각한다. 이번 자체 시험은 B_raw와 이미 동일하므로 '그래프라서 정확도 향상' 가설을 입증하지 못했다.

**운영 가설 반증:** 정확도가 같아도 조회 지연, 적재량, 버전 동기화 비용, 계측 overhead가 승인 예산을 초과한다면 실행 판정은 원시 원장/결정 엔진에 두고 그래프는 문헌 연결 및 설명·감사 인덱스 역할로 한정한다. 반대로 원시 접근의 규칙 버전 재현 또는 보고서-주장-실행 교차 조회에 문제가 있다면 동일 비용에서 추가 이점이 있는지를 측정한다. 이는 수용 계약 제안이다. 운영 성능에서 그래프 방식의 실측 우위: not found.

**독립 근거 가설 반증:** 관련 문헌은 많이 찾지만 지원/반박 방향을 틀리거나, 판본을 바꾸어도 값·단위·분모·조건이 보존되지 않거나, 독립 심사자의 정답과 비교할 때 인용은 맞지만 주장 지지가 성립하지 않는 경우. 관련성과 인용 평가는 별도라는 근거: https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html

## 9. 적용 순서 및 미해결 증거

권고 단계(제안):

- 첫째, 정책/레시피/FMU/문헌의 고유 버전 및 결정 인스턴스 키를 확정하고 변경 이력을 보존한다. 실행 원장은 실제 평가기에서 생성하고 상태·시각·품질·출처를 기록한다.
- 둘째, T/F/U와 Unknown reason(미계측, 지연, 불량, 충돌, 마스킹, 미지원)을 도입한다. 업무 실행 기본값 및 안전 차단은 진리 상태와 분리한다.
- 셋째, named graph와 qualified relation은 원시 원장의 파생 표현으로 생성한다. 그래프 ID/해시/권위 범위가 명시된 query를 사용한다. 저장 엔진 union/inference 옵션과 transaction 일관성을 고정한다.
- 넷째, 공개 표준/벤더 적합성 시험과 §7 합성 회귀시험으로 구현 오류를 먼저 잡는다. 실제 결정/측정/문헌 원문을 독립 심사한 사례를 별도로 고정한다.
- 다섯째, 정적 비교군뿐 아니라 동등 의미의 원시 로그 비교군 및 기존 검색을 포함해 실제 비용·질의 결과·불확실성 보존을 평가한다. 그래프 중심화 채택은 이 결과에 따른다.

실무와 학술의 간극: 학술 표현의 타당성은 논리·관계·귀결 정의에 중심을 두지만, 조사한 현장 제품 계약에서는 버전 지정, missing/null/skip, 자료형/품질, 실행 응답, logging/sampling, engine 설정과 같은 경계 조건이 핵심이다. 표준 사양과 TCK는 동작의 적합성 검증에는 유용하지만, 독립 제조 데이터에서 실제 검색 개선 또는 물리 타당성을 자동으로 검증하지 않는다. 실무적 비교 대상으로 삼은 제품 근거: https://docs.camunda.io/docs/8.9/apis-tools/typescript/api-reference/index/type-aliases/EvaluatedDecisionResult/ ; https://www.openpolicyagent.org/docs/management-decision-logs ; https://dmn-tck.github.io/tck/ ; https://opentelemetry.io/docs/specs/otel/trace/data-model/ ; https://jena.apache.org/documentation/fuseki2/fuseki-configuration.html

미확인 항목:

| 요구 증거 | 결론 |
|---|---|
| 제조 시뮬레이션의 조건 on/off/unobserved를 모두 갖는 공개 독립 실행 query gold | not found |
| 해당 프로젝트의 실제 운영 precision/recall, latency, 메모리, 저장량, 누락률 | not found |
| 같은 의미를 제공하는 원시 로그보다 RDF/qualified graph가 우수하다는 독립 현장 비교 | not found; 자체 시험은 동률 |
| 한·영 제조 연구 라이브러리의 구 용어·미결 주장·실측 조건을 함께 심사한 공개 gold | not found |
| 실제 물리적·경제적 개선을 나타내는 active dependency의 인과효과 | not found; 관측과 효과 구분 |
| SEMI/ISO/VDI 전체 유료 본문의 구체적인 K101 그래프 스키마 의무 조항 | not found; 공개 개요만 확인 |
| DMN TCK 각 raw fixture의 정확한 재배포 조건 및 본 조사에서의 전체 엔진 재실행 | not found / 미실행 |
| 제안된 OPA 예제, Argo/Kubernetes, Reference FMUs, Fuseki/GraphDB의 실제 교차 적합성 실행 | 미실행; 후속 회귀시험 과제 |

판정: **채택 가능성이 높은 것은 데이터 계약과 관측 사실을 분리하는 설계이며, 그래프가 더 높은 검색 성능을 낸다는 주장과 제조 타당성은 미확립이다.** 이 차이를 기록하는 것 자체가 현장 실무·표준·벤더 관점의 핵심 결론이다.

## 10. 최종 권고 — 이번 관점이 우리 사례에서 바꾸는 것과 근거 URL

| ID | 우리 사례에서 바꿀 것(제안) | 근거 URL(전체) |
|---|---|---|
| K101-P01 | 정책/명령 정의와 실제 작업 응답을 별도 ID 및 start/end/상태로 기록 | https://reference.opcfoundation.org/specs/OPC-10031-4/6.3.5 ; https://reference.opcfoundation.org/specs/OPC-10031-4/6.2.7 ; https://www.semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards |
| K101-P02 | 센서 원시값에 품질·발생/서버/가용 시각과 clock ID를 보존; cutoff 이후 값 차단 | https://reference.opcfoundation.org/specs/OPC-10000-4/7.11 ; https://ref.gs1.org/epcis/ObjectEvent |
| K101-P03 | FMI dependencies 미제공과 명시 빈 목록을 구분; 모드별 구조와 실제 사용 분리 | https://fmi-standard.org/docs/3.0/ ; https://fmi-standard.org/validation/ |
| K101-P04 | 평가기 버전, 입력, matched rule, 결과를 저장하고 최신 ID만으로 과거 결정 재현하지 않음 | https://docs.camunda.io/docs/8.7/apis-tools/camunda-api-rest/specifications/evaluate-decision/ ; https://docs.camunda.io/docs/8.9/apis-tools/typescript/api-reference/index/type-aliases/EvaluatedDecisionResult/ |
| K101-P05 | 운영 default/안전 차단과 감사 T/F/U를 분리하며 null·누락·충돌 원인 보존 | https://docs.camunda.io/docs/components/modeler/feel/language-guide/feel-boolean-expressions/ ; https://www.openpolicyagent.org/docs/policy-language ; https://dmn-tck.github.io/tck/tests.html |
| K101-P06 | 실제 skip/omit/실패/재시도와 무관측을 분리하고 workflow 엔진 버전 고정 | https://argo-workflows.readthedocs.io/en/latest/enhanced-depends-logic/ ; https://github.com/argoproj/argo-workflows/blob/main/docs/upgrading.md ; https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax |
| K101-P07 | manifest와 run 결과처럼 계획/실행을 분리, decision log 및 실제 입력 해시 연결 | https://docs.getdbt.com/reference/artifacts/manifest-json ; https://docs.getdbt.com/reference/artifacts/run-results-json ; https://www.openpolicyagent.org/docs/management-decision-logs |
| K101-P08 | 판정 원장은 손실 없는 채널, 디버깅 trace는 별도 표본 설정; redaction과 completeness 기록 | https://opentelemetry.io/docs/specs/otel/trace/data-model/ ; https://opentelemetry.io/docs/specs/otel/configuration/sdk-environment-variables/ ; https://www.openpolicyagent.org/docs/management-decision-logs |
| K101-P09 | Fuseki/TDB2 default union과 GraphDB의 기본 데이터셋 차이를 회귀시험하고 GRAPH 범위/트랜잭션 명시 | https://jena.apache.org/documentation/fuseki2/fuseki-configuration.html ; https://jena.apache.org/documentation/tdb2/ ; https://graphdb.ontotext.com/documentation/11.0/query-behavior.html |
| K101-P10 | 물류/생산 사건과 연구 근거를 식별자로 연결하되 정정 및 기록 시각 보존, 관측되지 않은 물리 lot 생성 금지 | https://ref.gs1.org/epcis/ObjectEvent ; https://doi.org/10.1080/00207543.2016.1254354 ; https://www.rfidjournal.com/news/rfid-based-automotive-network-project-achieves-its-goals/83754/ |
| K101-P11 | 문헌 qrels, claim–evidence, active dependency 및 actual-use를 따로 독립 판정; 미심사 표시 | https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators ; https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-evaluation-metrics.html ; https://www.w3.org/TR/skos-reference/ |
| K101-P12 | DMN TCK/Argo/OPA/FMI 자료에서 참·거짓·null/미관측 파생 시험; 원본과 파생 gold를 구분, pass/fail/unsupported/missing 분모 공개 | https://dmn-tck.github.io/tck/ ; https://dmn-tck.github.io/tck/tests.html ; https://github.com/argoproj/argo-workflows/blob/main/examples/dag-enhanced-depends.yaml ; https://www.openpolicyagent.org/docs/policy-testing ; https://fmi-standard.org/validation/ |
| K101-P13 | B0/B1/B2 회귀시험과 별도의 독립 보류 사례; precision/recall/Unknown 및 실제 실행 비용을 분리 평가. 그래프 고유 우위 입증 전 채택 제한 | 본 보고서 §7 자체 실행; https://www.w3.org/TR/sparql11-query/ ; https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| K101-P14 | 데이터 관리·V&V 계약을 용도별 사전 승인; 검색 적합성과 제조 타당성의 판정 분리 | https://www.iso.org/standard/63086.html ; https://committee.iso.org/standard/35736.html ; https://www.iso.org/standard/75066.html ; https://www.nist.gov/publications/use-case-scenarios-digital-twin-implementation-based-iso-23247 ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
