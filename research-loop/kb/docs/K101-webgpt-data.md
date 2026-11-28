---
id: K101-webgpt-data
question_id: K101
domain: knowledge-retrieval
source: webgpt-data
title: 규칙이 읽을 수 있는 값과 실행에서 실제 읽은 값
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-ontology-mapping-20261128.md — 선언과 판에서 활성화된 조건의 불일치
---
# K101 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K101 — 조건부 의존성과 관측 실행 사실을 검증할 공개 자료 및 재현 패키지

조사일: 2026-11-29. 기존 종합 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/K101/webgpt.md 를 GitHub 플러그인으로 읽었다. 이 글은 표준의 일반론을 반복하기보다 재사용 가능한 원본 자료, 그 자료의 실제 평가 단위, 라이선스와 접근 방식, 결함, 다른 도메인으로의 전이 한계 및 실행 가능한 작은 비교를 중심으로 보완한다. Deep Research를 사용하지 않았다.

판정 기호: **확립** = 표준의 규정, 공개 데이터의 명시적 정답 또는 해당 실험의 결과; **실무 사례** = 공개 구현·로그·재현 패키지에서 실제 채택한 방법(보편적 관행이라는 뜻은 아님); **미확립/쟁점** = 외부 자료만으로는 대상 환경의 정확도나 우월성을 확정할 수 없음; **제안** = K101을 위한 자체 계약 또는 가공 방법. **not found** = 조사한 공개 자료에서 해당 직접 증거를 확보하지 못했다는 의미이며 부존재의 증명은 아니다.

## 0. 결론

**단일 벤치마크를 찾으려 하지 말고, 조건 논리 적합성, 실행 출처 추적, 버전 보존, 한정 관계 검색, 한영 문헌 검색, 주장-근거 판정의 여섯 종류를 각각 독립 검증한 뒤 대상 프로젝트의 판정 자료로 합쳐야 한다.**

- **조건 참/거짓/null:** DMN TCK의 공개 테스트 목록에는 AND/OR의 9개 입력 조합, NOT의 3개 조합, 조건 분기의 true/false/null 사례가 명시되어 있다. 원시 실행 로그의 미관측과 FEEL null은 동일하지 않다. https://dmn-tck.github.io/tck/tests.html ; https://docs.camunda.io/docs/8.8/components/modeler/feel/language-guide/feel-boolean-expressions/
- **관측된 실행:** Workflow Run RO-Crate의 실제 실행 패키지 및 WfInstances의 동결된 실행 인스턴스는 계획과 결과의 분리, 산출물 연결, 실행 기록 재구성에 적합하다. OPA의 결정 로그는 정책 버전, 입력, 결과, 삭제·마스킹된 필드에 대한 운영 선례다. https://doi.org/10.1371/journal.pone.0309210 ; https://zenodo.org/records/12510982 ; https://www.openpolicyagent.org/docs/management-decision-logs
- **버전 및 한정 관계:** BEAR는 데이터 이력의 materialization, diff, version 질의와 답을 제공한다. WD50K는 qualifier를 포함하거나 제거한 쌍을 제공한다. 그러나 BEAR-A는 원본 문서 context를 제거하며, WD50K는 리터럴 qualifier를 제외한다. https://aic.ai.wu.ac.at/qadlod/bear.html ; https://github.com/migalkin/StarE/blob/master/data/clean/README.md
- **독립 문헌·주장 판정:** MIRACL은 한국어와 영어 각각의 사람 판정 검색 자료, XOR-TyDi는 한국어 질의에서 영어 근거를 찾는 공개 자료, SciFact-Open은 과학 주장에 대한 대규모 검색과 조건이 좁은 근거의 위험을 검증하는 자료, AVeriTeC는 근거 부족·상충까지 구별하는 대회 자료다. https://aclanthology.org/2023.tacl-1.63/ ; https://aclanthology.org/2021.naacl-main.46/ ; https://aclanthology.org/2022.findings-emnlp.347/ ; https://fever.ai/dataset/averitec.html
- **실제 K101 도메인 gold:** 제조/물류 시뮬레이터에서 정책 버전, 실행 당시의 관측 범위, 활성·비활성·미관측 gate와 실제 사용을 모두 갖추고 독립 판정된 query–document 및 claim–evidence까지 함께 포함한 공개 자료는 **not found**.
- **이번 자체 재현:** DMN TCK에 열거된 입력 조합과 공개 FEEL 의미론을 바탕으로 자체 RDF 어댑터를 작성했다. 개발 18쌍, 보류 4쌍, 합계 22개 결정–후보 간선 쌍에서 버전별 정적 조회의 활성 정밀도는 7/22, 조건을 평가한 RDF 조회는 7/7, 동일 조건을 직접 평가하는 일반 코드도 7/7이었다. 재현율은 각각 7/7이다. 외부 심사자가 만든 제조 간선 gold에서 얻은 수치가 아니고, 그래프 표현 자체의 효과가 일반 코드보다 우월하다는 증거도 아니다. 전체 입력, 질의, 코드 및 결과를 7절에 제공한다.

## 1. 조사 범위와 재사용 계약

기존 보고서의 RDF 1.1, PROV-O, SKOS, CWL, FEVER, SciFact 원본, W3C SPARQL 적합성 테스트는 이미 검토된 자료다. 이번에는 같은 표준을 새로운 데이터에 연결하거나 재현 실행에 꼭 필요한 경우만 인용했다. 신규 자료는 DMN TCK, OPA, Workflow Run RO-Crate 2024 패키지, WfInstances v1.5, BEAR, WD50K/StarE, MIRACL, XOR-TyDi, SciFact-Open, AVeriTeC다.

**가정 및 조사 한계:** 질문의 active dependency는 확률 그래프의 조건부 독립이나 반사실적 인과효과가 아니라, 특정 결정 시점·정책 버전에서 적용 가능한 것으로 확인된 후보 정보/제어/데이터 의존성을 의미한다고 정했다. 도메인 실제 규칙·계측 로그·독립 심사 결과는 제공받지 않았으므로 본 보고서의 스키마와 채택 계약은 제안이다. 검색에는 웹 원문, 출판 페이지, GitHub README, 데이터 저장소, 실제 시험 목록을 이용했다. DMN TCK 개별 원시 DMN/XML 파일 직접 접근은 웹 캐시 미스와 GitHub 플러그인 404로 실패했다. 로컬 실행 환경의 외부 DNS 접근도 불가했다. 따라서 TCK 전체 또는 원래 DMN 엔진을 실행했다는 주장은 하지 않는다. 별도로 공개 목록과 Camunda FEEL 설명을 읽고 작은 어댑터를 실제 실행했다. 대부분의 대규모 데이터는 배포 문서·파일 목록·논문만 확인했으며 전체 다운로드, 전수 검증 및 체크섬 검증은 하지 않았다. 알려진 개별 버그를 찾지 못한 경우도 명시한다.

재사용 우선순위는 (1) 동결 가능한 정답 파일, (2) 입력과 출력의 쌍, (3) 실제 실행 산출물/출처 그래프, (4) 명시된 라이선스, (5) 접근 가능한 버전, (6) 원래 연구가 평가한 것과 우리 목적의 차이 순으로 결정한다. 단순히 GitHub에 공개되어 있다고 수정·재배포·상용 이용이 허용되었다고 보지 않는다. 데이터와 코드, 원문과 그 파생 주석의 이용 조건이 다를 수 있으므로 다운로드 시각, 해시, 원본 판본, 이용 조건을 각자 기록하는 것을 제안한다.

## 2. (a) 조작적 정의와 공개 자료의 관측 단위

실제로 적용하기 위해 다음과 같이 데이터 단위를 고정한다. 이 표의 키와 가용 시각 계약은 자체 제안이며 표준이 강제하는 형식은 아니다. 표준상의 실행 Activity/Usage 구분, 관측 phenomenonTime/resultTime 및 결정 요구사항의 근거는 https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/vocab-ssn/ ; https://www.omg.org/spec/DMN/1.4 이다.

| 검증 층 | 관측 단위(분모) | 결정 당시에 주어진 정보 | 공개 자료에서 대응하는 것 |
|---|---|---|---|
| 조건 평가 | 결정 발생 d × 정책 버전 v × 의존 간선 e | 규칙, 입력 및 관측의 가용 시각 | DMN TCK의 모델과 입력/기대 결과, OPA policy query |
| 실제 사용 | 결정 발생 d × 사용 이벤트 x 또는 간선 e | 해당 시점까지 계측된 읽기·호출, 실제 산출 | PROV qualifiedUsage, RO-Crate 실행 action 및 입력/출력, WfFormat task |
| 과거 상태 | graph ID × version × 질의 | 해당 판본만의 내용 | BEAR의 version materialization/diff |
| 한정 관계 | statement ID × qualifier × value | 해당 statement의 유효 범위·출처 | WD50K의 statement와 qualifier |
| 문헌 관련성 | query ID × document/passage ID@version | 지정 언어, 구 용어/정규 용어, 색인 컷오프 | MIRACL qrels, XOR GoldParagraph |
| 주장 검증 | claim ID@version × evidence span/set ID@version | 주장 조건, 단위·분모·측정법, 판정 당시 문헌 | SciFact-Open claim/abstract pair, AVeriTeC question/answer/evidence |

결정 d의 run ID를 r, 정책 버전을 v, 시간 컷오프를 t_d, 사건 o의 가용 시각을 a(o), 발생 시각을 s(o), 증거가 권위 있는지 여부를 valid(o)로 표시한다. 시간 단위는 하나의 시뮬레이션 tick 또는 공통 초(s)이고 같은 tick의 순서는 별도 정수로 비교한다. 자체 계약:

$$
I_d=\{o : scope(o)=(r,d,v),\ s(o)\le a(o)\le t_d,\ valid(o)=1\}\cup \{R_v,S_d\}.
$$

R_v는 고정 정책, S_d는 결정 시점 상태 스냅숏이다. 실제 구현에서 복수의 결정에 공통인 사전 관측은 d에 정확히 매핑하는 근거가 있어야 한다. t_d보다 뒤늦게 기록된 측정을 원래의 I_d에 삽입하지 않는다. 현재 감사 시점까지 알고 있는 집합과 당시 정책이 알 수 있었던 집합을 분리한다. OPA의 정책 질의 입력, bundle revision, decision_id 및 시각 기록을 구현 선례로 볼 수 있다: https://www.openpolicyagent.org/docs/management-decision-logs . 다만 그 타임스탬프를 시뮬레이션의 event/available time과 같은 의미로 쓰지는 않는다.

잠재 후보 집합 E_v, 조건 평가 g_e(I_d), 확인 활성 A_d, 확인 비활성 F_d, 미확정 U_d, 관측 실제 사용 X_d를 정의한다.

$$
g_e(I_d)\in\{\mathsf T,\mathsf F,\mathsf U\},\qquad
A_d=\{e:g_e(I_d)=\mathsf T\},\quad
F_d=\{e:g_e(I_d)=\mathsf F\},\quad
U_d=E_v\setminus(A_d\cup F_d).
$$

$$
X_d=\{e:\exists x,\ x\text{ is a validated use event for }(d,e,v)\}.
$$

수식은 무차원 집합·논리값으로 이루어진 K101 제안이다. 후보 조건이 참인 것이 실제 실행을 증명하지 않는다. X_d에 존재하나 A_d에 속하지 않는 간선은 계측 부족, 규칙 불일치 또는 버전 오류의 감사 대상으로 보존한다. 모든 사용 로그를 수집했다는 별도의 완전성 계약 없이는 X_d의 여집합을 미사용 확정으로 삼지 않는다. 표준 근거: https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/owl2-primer/ . 실행 로그로 검증하는 패키지의 원본 예시는 https://zenodo.org/records/7785861 이다.

## 3. (b), (d) 조건 논리 및 관측 사실: 바로 사용할 자료

### 3.1 DMN Technology Compatibility Kit — 조건 평가 정답의 최우선 후보

**확립:** DMN TCK working group은 모델·입력·기대 출력과 실행 도구를 통해 구현 적합성을 확인하려는 공개 커뮤니티이다. 공개 시험 목록을 조사할 당시 3,391 tests, 79 labels로 표시되었다(변할 수 있는 웹 목록 수치). TestCases, TestResults, runners가 공개 저장소에 있다. https://dmn-tck.github.io/tck/tests.html ; https://github.com/dmn-tck/tck

| 항목 | 재사용 방법 | 확인 범위와 제한 |
|---|---|---|
| 0106-feel-ternary-logic-test-01, 001–009 | true/false/null의 2입력 조합을 가져와 conjunction/disjunction의 기대값과 비교 | 공개 목록의 아홉 ID 및 입력 조합 직접 확인; 개별 원시 DMN/XML은 직접 열기 실패 |
| 0107-feel-ternary-logic-not-test-01, 001–003 | true/false/null 입력의 NOT을 별도 보류 계열로 사용 | 공개 목록의 세 ID 및 입력 직접 확인; 기대값은 공개 FEEL 의미론으로 별도 도출 |
| 0032-conditionals-test-01, 001–006 | if 조건과 함수 호출의 true/false/null; 분기 처리와 gate 감사 분리 검증 | 목록 확인. 원시 XML 및 실행 결과 직접 검증 not found |
| 0034-drg-scopes-test-01 | 결정의 정보 요구, 지식 모델의 지식 요구 범위 | 구조 적합성, 실제 runtime read 이벤트 정답이 아님 |

표의 출처: https://dmn-tck.github.io/tck/tests.html . 취득: git clone https://github.com/dmn-tck/tck.git 후 원하는 버전의 TestCases 및 기대 출력 파일을 확인하고 해당 버전을 SHA로 동결한다. TCK 페이지의 판정 예는 엔진 평가 단위이지 제조 시뮬레이션의 관측된 간선이 아니다. 대규모 인덱스 전체의 정확한 디스크 용량 및 표본별 독립 심사자 수: **not found**.

**라이선스 주의:** 저장소에 LICENSE-ASL-2.0.txt가 존재하는 한편 README의 테스트 공개 설명에는 Creative Commons Attribution-ShareAlike 조건을 명시한다. 해당 시험 파일의 정확한 CC 버전·파일별 우선 조건은 이번 원문 접근 실패로 **not found**. 따라서 코드의 Apache-2.0 표기와 테스트 데이터의 별도 이용 조건을 구분하고 실제 파일의 헤더와 저장소 정책을 확인할 때까지 원시 파일을 상용 제품에 재배포하지 않는다. https://github.com/dmn-tck/tck

**조건의 수학적 의미(확립된 FEEL 논리와 자체 감사 매핑):** 입력 a,b는 무차원 값 F, U, T를 가지며, 계산을 위해 F=0, U=1, T=2 순서를 부여한다. 여기서 U는 수치 1의 확률이나 중간 정도의 참이 아니라, 확인할 수 없는 상태를 표현하는 기호다.

$$
a\land b=\min(a,b),\qquad
a\lor b=\max(a,b),\qquad
\neg a=2-a .
$$

위 식은 세 값의 진리표를 압축한 자체 구현식이다. FEEL의 AND/OR는 false 하나만으로 AND의 false를, true 하나만으로 OR의 true를 결정할 수 있다. 근거: OMG DMN v1.4 (2023) §10.3.2.15 https://www.omg.org/spec/DMN/1.4/PDF ; Camunda FEEL 공개 구현 가이드 https://docs.camunda.io/docs/8.8/components/modeler/feel/language-guide/feel-boolean-expressions/ ; Drools FEEL handbook https://kiegroup.github.io/dmn-feel-handbook/ . NOT 사례 목록 https://dmn-tck.github.io/tck/tests.html . OMG PDF의 텍스트 관련 절은 확인했지만 화면 캡처 요청은 실패했으며, 실제 재현의 AND/OR 진리표는 Camunda와 Drools HTML 설명으로 교차 확인했다.

중요한 반례: DMN의 if a then b else c의 실행 의미는 a가 참일 때 b이고 그 외에는 c이다(위 OMG 문서). 즉 어떤 엔진에서 null이 else를 실행시킬 수 있어도 그것을 감사 그래프에서 “실제 입력이 거짓으로 관측됐다”고 해석하면 안 된다. CWL의 when은 Boolean만 허용하고 false면 skip이며 기타 값은 오류다. https://www.commonwl.org/v1.2/Workflow.html . 따라서 공개 시험의 null, 원본 입력에 키가 없음, 로그의 마스킹·미관측, 평가 오류, 명시 false를 서로 다른 원인 코드로 저장한다. TCK의 결과가 곧 자체 gate 정책의 의미라는 주장은 **미확립**이다.

### 3.2 Open Policy Agent (OPA) — 결정 로그와 원시 코드 비교군

**실무 사례:** OPA는 Rego 정책 엔진이며 Apache-2.0 오픈소스이다. https://github.com/open-policy-agent/opa . 공식 Data API 예시는 input.example.flag가 true일 때 허용 규칙을 만족시키는 입력과 result:true 응답을 보여준다. 정의되지 않은 질의의 HTTP 200 응답에는 result 필드가 없을 수 있다. 정책이 없어서 undefined인 경우와 정책이 있으나 입력에 대한 값이 없는 경우를 HTTP 상태만으로 식별할 수 없다. https://www.openpolicyagent.org/docs/rest-api ; https://www.openpolicyagent.org/docs/operations

이 사례의 rule은 false를 명시적으로 출력하는 default rule 없이 작성되어 있으므로 flag=false와 flag 누락이 둘 다 undefined가 될 수 있다. 이는 문서의 규칙에서 도출한 설명이며 원래 엔진을 이 조사에서 실행하지는 않았다. false 출력의 명시성과 gate 원인 보존이 필요한 이유다.

공식 decision logs에는 policy path, decision ID, input, result, bundle 정보, timestamp, erased/masked JSON Pointer 목록 등의 필드가 있다. 문서에는 민감 입력 삭제 후에도 result가 true로 남는 예시가 있다. https://www.openpolicyagent.org/docs/management-decision-logs . 그러므로 로그에 입력 값이 보이지 않는다는 사실과 정책이 그것을 읽지 않았다는 사실은 분리해야 한다.

| 접근·재현 | 라이선스/크기 | 검증 가능 | 검증 불가 또는 알려진 한계 |
|---|---|---|---|
| https://github.com/open-policy-agent/opa 를 고정 버전으로 취득; opa test와 공식 예제 사용 | Apache-2.0 코드; 전체 정책 테스트 수·압축 크기는 not found | 입력-규칙-결과, undefined와 false, 정책 버전, 테스트 실패와 평가 오류 | 제조 실제 간선 gold는 not found; 공개 문서는 실제 사내 결정 로그가 아님 |
| https://www.openpolicyagent.org/docs/policy-testing 의 실행 계약 | 문서 예제, 별도 주석 데이터 크기 not found | 테스트 실패, 오류, skip을 구별 | 정의되지 않은 테스트와 false가 모두 FAIL이 되는 경우, 실행에서 실제 읽은 모든 데이터가 자동으로 복원되지는 않음 |
| https://www.openpolicyagent.org/docs/management-decision-logs 의 로그 계약 | 공개 명세 예시; 생산 데이터는 각 조직의 별도 권리 | run/decision ID, 입력과 결과, 정책 revision, 삭제·마스킹 메타데이터 | 마스킹된 원래 입력을 알 수 없음; 전달 실패·로그 비활성화·결측을 따로 검사해야 함 |

**K101 적용:** OPA를 실제 제조 의사결정 엔진으로 교체하라는 권고가 아니다. 정적/그래프 조회와 같은 원시 입력을 주고 조건을 직접 평가하는 B_code를 만들 때 참고한다. 원래 실행 당시의 정책 평가 결과와 사후 연구 그래프의 판단이 다르면 두 기록을 유지한다.

### 3.3 Workflow Run RO-Crate — 작은 실제 실행 출처 패키지

Simone Leo, Michael R. Crusoe, Laura Rodríguez-Navas, Rosa Sirvent, Alexander Kanitz, Paul De Geest et al. (2024), Recording provenance of workflow runs with RO-Crate, PLOS ONE 19(9):e0309210. 논문은 실행 provenance를 서로 다른 상세 수준으로 담고 PROV와 매핑하는 프로파일 및 여러 실행 시스템의 예를 제시한다. https://doi.org/10.1371/journal.pone.0309210 . 논문의 데이터 제공 절에 실제 재현 패키지와 코드·매핑·메타데이터 평가 자료 DOI가 열거되어 있다. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0309210

| 공개 원본(저자/연도) | 접근·크기 | 권리·검증 목적·제한 |
|---|---|---|
| Paul De Geest (2023), Run of an example Galaxy collection workflow | https://zenodo.org/records/7785861 ; Galaxy-Invocation-of-collectionworkflow.crate.zip, 13.2 kB, v1, 원본 레코드 md5 5767655fc8ad0a59c6e44955d7599834 | CC BY 4.0. Galaxy 23.0 실행을 export한 작은 자료. 계획/실행/산출 연결 검증의 첫 대상으로 권고. gate 3상태 qrels 및 전체 내부 읽기 추적은 not found |
| Leo et al. 2024 논문의 0.5 프로파일 | https://doi.org/10.5281/zenodo.12158562 ; https://doi.org/10.5281/zenodo.12159311 ; https://doi.org/10.5281/zenodo.12160782 | Process/Workflow/Provenance Run Crate 프로파일을 고정할 수 있음. 프로파일 문서 Apache-2.0, 개별 crate 권리·크기는 해당 DOI에서 추가 확인(이번 조사에서 전수 확인 not found) |
| 실제 Runcrate 및 StreamFlow 디지털 병리 실행 | https://doi.org/10.5281/zenodo.7774351 ; https://doi.org/10.5281/zenodo.7911906 | 논문에 공개 예로 연결됨. 개별 파일 용량과 라이선스는 이번 조사에서 not found; 제조 제어 정책은 아님 |
| 원 논문의 메타데이터 coverage 평가 및 PROV mapping | https://doi.org/10.5281/zenodo.12689424 ; https://doi.org/10.5281/zenodo.10368990 | 논문에 재현 자료로 열거. 첫 레코드 접근 캐시 미스; 패키지별 권리 및 결과 직접 검증 not found |

프로파일 페이지는 예시와 JSON-LD 메타데이터를 제공한다. https://w3id.org/ro/wfrun/provenance/0.5 ; https://www.researchobject.org/workflow-run-crate/profiles/provenance_run_crate/index.html . 후자는 개정될 수 있으므로 논문의 0.5 DOI와 프로파일 판본을 고정하여 사용한다. 실행 환경과 실제 사용을 보존하는 schema.org Action/PROV 매핑을 가져오되 gate 조건의 활성 여부를 그 관계로 자동 유추하지 않는다.

추천 재현 절차(제안, 외부 ZIP을 로컬에서 열어 실행한 것은 아님):

1. Galaxy 13.2 kB ZIP을 내려받아 레코드의 md5와 자체 SHA-256을 검사한다. ro-crate-metadata.json 및 관련 파일을 추출하고 원본 파일은 불변으로 둔다.
2. JSON-LD를 RDF로 읽되 컨텍스트 원격 조회가 제한되는 폐쇄망이라면 컨텍스트 버전과 사본을 함께 동결한다. 그래프 ID는 원본 crate/실행/해시를 반영한다.
3. 논문 PROV 매핑을 바탕으로 plan, action, actual inputs, outputs를 각각 매핑한다. 매핑 결과가 원본 ID 및 원본 파일 경로로 역추적되는지 비교한다. 실제 쓰기/읽기 이벤트를 제공하지 않는 항목은 “실행 전체 입력”과 “개별 조건의 관측 사용”을 구분한다.
4. 두 심사자가 원본 메타데이터와 실행 기록을 독립 판정하여 사용 간선 정답지를 만든다. 매핑에 존재하는 간선을 그대로 gold로 쓰지 않는다. 같은 데이터로 B_code(원본 JSON 직접 조회)와 B_graph를 비교한다.
5. 확인된 입력 하나의 상세 관측을 별도 사본에서 가리고 원래 실행 결과를 보존한다. 삭제가 해당 간선의 모든 관련 증거를 제거했는지 점검한다. X_d의 조회가 Unknown으로 바뀌어야 하지만 원본 산출물과 원본 실행 사실은 바뀌지 않는다. 이는 새로운 파생 시험이지 Galaxy 원본 공개 gold가 아니다.

### 3.4 WfCommons / WfInstances — 실제 실행 수와 규모 변화, 그리고 관측의 한계

Taina Coleman, Henri Casanova, Loic Pottier, Manav Kaushik, Ewa Deelman, Rafael Ferreira da Silva (2022), WfCommons: A Framework for Enabling Scientific Workflow Research and Development, Future Generation Computer Systems 128, 16–27. https://doi.org/10.1016/j.future.2021.09.043 . 데이터의 원본은 https://github.com/wfcommons/WfInstances 이며 인스턴스는 실제 작업 그래프, 입력/출력 파일과 실행 성능 기록을 WfFormat JSON에 담는다. https://docs.wfcommons.org/en/latest/analyzing_instances.html

| 배포 판본 | 크기 및 관측 단위 | 접근·권리 | 용도 |
|---|---|---|---|
| v1.5 (2024-06-23) | Makeflow 30 + Nextflow 15 + Pegasus 135 = 180 실행 인스턴스; ZIP 13.2 MB | https://zenodo.org/records/12510982 ; md5 3e5ecb62ad36790a41f6c76a14c9eebe ; Zenodo 권리 CC BY 4.0 표기 | 동결된 실험과 교차 구현의 일관성 |
| 갱신되는 인스턴스 목록 | 조사 당시 총 318개(사이트 집계) | https://wfcommons.org/instances ; GitHub README는 저장소 LGPL-3.0 https://github.com/wfcommons/WfInstances | 여러 규모·시스템에서 그래프 가져오기와 쿼리 성능 시험 |
| WfChef/WfGen/WfBench | 실행 profile, 합성 생성, runnable benchmark | https://docs.wfcommons.org/en/stable/ ; 코드/하위 저장소별 라이선스 및 배포 크기는 별도 확인, 전수 조건 not found | 독립 workload 규모 조절, 실제/합성 분리 |

v1.5의 Zenodo 표기와 갱신 저장소의 LGPL-3.0 표기가 다르므로, 어느 패키지에서 취득했는지를 고정하고 포함된 파일별 권리를 확인한다. 두 표기를 단일 라이선스로 합치지 않는다. 각 작업의 실행 시간은 WfFormat schema가 정의하는 단위 및 실제 수집기의 버전을 확인한 뒤 사용한다. 공장 tick과 동일하지 않다. https://wfcommons.org/format

**검증 가능:** 한 인스턴스에서 제공하는 task/file 관계를 qualified execution relation으로 변환하고 id/입력/출력/실행 성능이 보존됐는지 원본 JSON과 대조한다. v1.5의 실행별 원본을 독립 그룹으로 사용한다. **검증 불가:** 이러한 실행의 DAG에는 발생하지 않은 후보 간선이나 조건식이 전부 들어 있다는 보장이 없다. 활성/비활성/Unknown gate 정답이 모두 존재하는 인스턴스, 제조 물류 의존성의 정확도 수치, 개별 원본 수집 결함의 비율은 **not found**. 실제 실행 인스턴스와 WfGen 합성 인스턴스를 동일한 독립 현장 실측으로 집계하지 않는다. 공개 패키지의 전체 파일 자체는 이번 조사에서 다운로드·실행하지 않았다.

## 4. (b), (c) 그래프의 이름, 버전, 한정 관계, 공개 세계의 독립 시험

### 4.1 BEAR — RDF 버전 질의의 재현 자료

Javier D. Fernández, Jürgen Umbrich, Axel Polleres, Magnus Knuth (2016), Evaluating Query and Storage Strategies for RDF Archives, SEMANTICS '16; 확장 논문 Semantic Web, DOI https://doi.org/10.3233/SW-180309 . 재현 사이트 https://aic.ai.wu.ac.at/qadlod/bear.html ; 코드·scripts·plots https://github.com/webdata/BEAR .

| 자료 | 버전 수와 크기(원 논문/공개 페이지 단위) | 목적과 제한 |
|---|---|---|
| BEAR-A Dynamic Linked Data | 58 주간 스냅숏; 시작 약 30M, 끝 약 66M triples; raw gzip 23 GB | 과거 snapshot과 diff; context 제거, 중복 제거, blank node Skolem화. 원본 quad의 이름 보존 여부를 평가할 수 없음 |
| BEAR-B-day | 89 버전; 시작 33,502, 끝 43,907 triples; raw gzip 37 MB | 작은 먼저 실행할 버전 workload, 2015년 DBpedia Live의 변동 큰 100개 자원에 편향 |
| BEAR-B-hour | 1,299 버전; 같은 시작·끝 triples; raw gzip 475 MB | 업데이트 주기 민감도 |
| BEAR-B-instant | 21,046 버전; raw gzip 12 GB | 변경이 많은 이력; 작업량과 자원 요구가 큼 |
| BEAR-C | 공개 사이트의 32개 버전 자료; raw gzip 243 MB | 다른 규모·복잡도 비교, 제조 gate 의미 및 실행 사실 검증 아님 |

수치 출처: https://aic.ai.wu.ac.at/qadlod/bear.html ; https://journals.sagepub.com/doi/10.3233/SW-180309 . BEAR-B 세 데이터는 동일한 변경을 다른 시점 집계로 표현한 것이므로 독립적인 세 도메인 자료가 아니다. 코드 저장소는 LGPL-3.0이다. 각 외부 원천의 crawl 및 DBpedia 자료/파생 benchmark 전체 데이터 재배포 조건은 이번 조사에서 별도의 단일 라이선스로 확인하지 못했다(**not found**); 코드 라이선스를 데이터에 자동 적용하지 않는다.

다운로드는 공식 데이터 페이지에서 Data/Queries/Mat Results/Diff Results/Ver Results 링크를 선택한다. 예로 BEAR-A는 패턴 S??, ?P?, ??O 등의 정답을 버전별로 제공한다. 자료의 크기와 결과 범위는 패턴과 버전 선택에 의존한다. 특히 BEAR-A 원 논문에서 named graph context를 제거한 설계라는 점이 우리에게 중요하다. **버전 조회에는 강하지만 named graph provenance 보존 검증은 별도의 시험이 필요하다.** Olivier Pelgrin, Luis Galárraga, Katja Hose (2021 online), Towards fully-fledged archiving for RDF datasets, Semantic Web, https://doi.org/10.3233/SW-210434 는 단일 그래프 위주의 BEAR와 제한된 질의 종류 등의 한계를 논의한다. 해당 논문의 평가 범위에 관한 비판이지 2026년 모든 아카이브 구현에 그대로 적용된다는 뜻이 아니다.

버전 v의 그래프를 G_v, 질의 q의 집합 결과를 Q(q,G_v)로 정의한다. 자체 검증 식(결과는 triple 또는 solution binding의 집합, 개수 단위):

$$
\operatorname{Mat}(q,v)=Q(q,G_v),
\quad
\Delta^+(q,v,w)=Q(q,G_w)\setminus Q(q,G_v),
\quad
\Delta^-(q,v,w)=Q(q,G_v)\setminus Q(q,G_w).
$$

$$
J(v,w)=\frac{|G_v\cap G_w|}{|G_v\cup G_w|}.
$$

J는 무차원 그래프 set 유사도이며 분모가 0이면 별도 NA. q의 version result가 버전별 triple 또는 binding을 잘못 연결하면 실패로 판정한다. 원 benchmark의 archive 연산과 결과 파일 선례: https://aic.ai.wu.ac.at/qadlod/bear.html . 우리 시스템에는 데이터셋 전체 quad를 비교하는 별도 검증을 추가한다. graph name n까지 포함한 (n,s,p,o) 집합에 위 연산을 적용하고 n을 삭제하는 변환을 음성 대조로 만든다. 이는 자체 확장이지 BEAR 공식 정답에 포함된 시험이라고 주장하지 않는다.

기존 보고서에서 이미 W3C SPARQL 1.1 테스트를 조사했으므로 그 엔진 적합성 검사는 재사용한다. https://w3c.github.io/rdf-tests/sparql/sparql11/ . 새로 SHACL Test Suite는 RDF 데이터 그래프와 shapes graph 및 기대 validation report를 manifest로 지정한다. https://w3c.github.io/data-shapes/data-shapes-test-suite/ . 이는 필수 식별자/값/버전 제약 위반 검출의 독립 기준에 적합하나, 존재하지 않는 사실에 대한 OWL 부정 판단이 아니다. SHACL suite 전체 원시 파일 수·개별 테스트 라이선스 명세는 이번에 확인하지 못했다(not found); 사용 전 W3C 해당 배포 조건 확인. 규범적 의미: https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/owl2-primer/ .

### 4.2 WD50K / StarE — qualifier를 없앴을 때 무엇이 깨지는가

Mikhail Galkin, Priyansh Trivedi, Gaurav Maheshwari, Ricardo Usbeck, Jens Lehmann (2020), Message Passing for Hyper-Relational Knowledge Graphs, EMNLP, pp.7346–7359. https://aclanthology.org/2020.emnlp-main.596/ . 데이터 README https://github.com/migalkin/StarE/blob/master/data/clean/README.md ; 구현 https://github.com/migalkin/StarE .

| 자료 | statements 수(개) | qualifier 있는 statement | train/valid/test(개) |
|---|---:|---:|---|
| WD50K | 236,507 | 32,167 (13.6%) | 166,435 / 23,913 / 46,159 |
| WD50K_33 | 102,107 | 31,866 (31.2%) | 73,406 / 10,668 / 18,133 |
| WD50K_66 | 49,167 | 31,696 (64.5%) | 35,968 / 5,154 / 8,045 |
| WD50K_100 | 31,314 | 31,314 (100%) | 22,738 / 3,279 / 5,297 |

위 표의 분모는 각 파생 집합의 전체 statement 수이며 원 README의 표를 근거로 했다. https://github.com/migalkin/StarE/blob/master/data/clean/README.md . 원 데이터는 2019-08 Wikidata RDF dump에서 구성했다. main triple이 테스트와 같은 train/valid statement를 제거하고, qualifier 값 중 리터럴은 배제했다. 희귀 엔터티도 제외하는 설계다. 각 파생 집합은 서로 독립 표본이 아니다. 원 저자들은 기존 hyper-relational link prediction 벤치마크에 결함이 있다고 지적했으며 qualifier 사용으로 최고 25 MRR points 향상을 보고했다(논문 초록의 특정 모델 비교; 우리 gate 쿼리 precision 개선 폭이 아니다). https://aclanthology.org/2020.emnlp-main.596/ .

취득: git clone https://github.com/migalkin/StarE.git ; data/clean/wd50k 와 각 파생 경로의 statements 및 triples를 내려받는다. README는 Python/PyTorch 및 실행 스크립트를 제공한다. 코드 MIT, 원천 Wikidata 구조화 데이터 CC0(https://www.wikidata.org/wiki/Wikidata:Licensing). 별도 가공 WD50K 데이터에 MIT가 적용되는지 명시한 파일별 권리 고지는 이번에 별도로 확인하지 못했다(not found); 원천 CC0와 코드 MIT를 구분한다. 정확한 다운로드 바이트 및 현재 의존 패키지의 설치 재현 성공 여부는 not found.

표현 자체의 적합성 시험(제안)은 모델 학습을 필요로 하지 않는다. 한정 사실을

$$
h=(s,p,o,Q),\qquad Q=\{(q_i,v_i)\}_{i=1}^{m}
$$

로 두고, s/p/o는 주 triple의 주어·술어·목적어, q_i/v_i는 한정 관계의 속성·값, m은 qualifier pair 개수이다. 한정 관계의 자체 ID를 보존하고, Q가 있는 statements 원본과 Q를 제거한 triples 원본을 각각 질의한다. 한정 관계를 포함한 답이 단순 triple 검색에서 구별 불가능한 경우를 확인할 수 있다. 이 패턴의 표준 근거: https://www.w3.org/TR/swbp-n-aryRelations/ ; https://www.w3.org/TR/prov-o/#qualified-terms . 원 데이터에 실제 gate on/off/unknown이나 실제 공장 수치의 리터럴(예: 압력, 가용 tick)이 전부 포함된 것이 아니므로 숫자 조건, 단위, 출처 정확성 검증은 별도 필요하다.

원 논문의 link prediction MRR:

$$
MRR=\frac{1}{N}\sum_{i=1}^{N}\frac{1}{r_i}.
$$

N은 평가 링크 질의 수(개), r_i는 정답 후보의 순위(1 이상의 무차원 순번). MRR은 무차원이며 active dependency의 확인 활성 집합에 대한 precision/recall과 다른 지표다. 출처 https://aclanthology.org/2020.emnlp-main.596/ . 누락된 링크를 모두 거짓으로 간주해 학습한 결과를 OWL open-world 사실성으로 승격하지 않는다.

### 4.3 이름 붙은 그래프와 공개 세계를 실제로 시험하는 방법

W3C RDF 데이터셋의 개념은 기본 그래프 G_0와 이름 n_i를 가진 그래프 G_i의 집합을 정의하지만 이름이 해당 그래프를 참으로 승인하는 의미는 보장하지 않는다. https://www.w3.org/TR/rdf-concepts/#section-dataset ; https://www.w3.org/TR/rdf11-datasets/ . 최소 시험은 같은 triple 또는 같은 gate URI가 서로 다른 graph ID/정책 버전에서 다른 값으로 존재하는 상황이다.

자체 레지스트리 D=(G_0,{(n_i,G_i)})에는 결정 d의 rule graph, observed graph, cutoff를 하나씩 등록한다. 정보 누락을 공개 세계의 미확정으로 두고, 완전하다고 확인된 범위에서만 부정을 허용한다. SPARQL의 NOT EXISTS는 지정된 데이터에서 매칭 패턴 부재를 확인하는 것이지 OWL 부정을 증명하는 연산이 아니다. https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/owl2-primer/ . 조회는 데이터셋 scope와 entailment regime에 의존한다.

| 시험 원본/파생 | 실패시키려는 오류 | 확인 수준 |
|---|---|---|
| W3C SPARQL GRAPH/OPTIONAL 및 negation suite | 다른 graph의 값이 유입, 미바인딩을 false로 변환 | 공개 적합성 목록. 기존 보고서와 중복되므로 새 전체 실행하지 않음 |
| BEAR의 version answer files | 구 판본의 결과에 최신 버전 삽입 | 원 benchmark 범위에서 자동 비교 가능 |
| WD50K statement/triple 쌍 | 한정 정보가 제거되어 조건 구분 소실 | 공개 자료의 구조 비교, 사업 의미 정답 아님 |
| DMN/OPA 기반 파생 fixture | 명시 false와 null/미관측 혼동 | 7절 자체 실행 |
| RO-Crate/WfInstances 파생 fixture | 실행된 관계와 설계에 선언된 관계를 혼동 | 3절 제안, 실행 not found |

자료 출처: https://w3c.github.io/rdf-tests/sparql/sparql11/ ; https://aic.ai.wu.ac.at/qadlod/bear.html ; https://github.com/migalkin/StarE/blob/master/data/clean/README.md ; https://dmn-tck.github.io/tck/tests.html ; https://www.openpolicyagent.org/docs/management-decision-logs ; https://zenodo.org/records/7785861 ; https://zenodo.org/records/12510982 .

## 5. (c), (d) 한·영 질의–문헌과 주장–근거의 독립 판정 자료

### 5.1 MIRACL — 한국어와 영어 각각의 관련성 qrels

Xinyu Zhang, Nandan Thakur, Odunayo Ogundepo, Ehsan Kamalloo, David Alfonso-Hermelo, Xiaoguang Li, Qun Liu, Mehdi Rezagholizadeh, Jimmy Lin (2023), MIRACL: A Multilingual Retrieval Dataset Covering 18 Diverse Languages, TACL 11:1114–1131. https://aclanthology.org/2023.tacl-1.63/ . 논문은 18개 언어의 Wikipedia를 대상으로 약 78K 질의와 726K 이상의 사람 관련성 판정을 보고한다. 중요한 것은 언어마다 원어민 심사자의 독립적인 관련성 판정이다.

| 언어 | train 질의/판정 수 | dev 질의/판정 수 | Test-A 질의/판정 수 | Test-B 질의/판정 수 | passages / articles |
|---|---:|---:|---:|---:|---:|
| ko | 868 / 12,767 | 213 / 3,057 | 263 / 3,855 | 1,417 / 14,161 | 1,486,752 / 437,373 |
| en | 2,863 / 29,416 | 799 / 8,350 | 734 / 5,617 | 1,790 / 18,241 | 32,893,221 / 5,758,285 |

수치는 공식 프로젝트의 통계 표 https://project-miracl.github.io/ 에서 확인한 것으로 판정 수는 긍정과 부정 label을 함께 센 수다. 공개 테스트 질의와 test qrels의 제공 범위는 배포판 및 대회 공개 상태에 따라 다를 수 있으며, 위 수치가 모든 정답 파일이 공개되어 있다는 뜻은 아니다.

취득: https://github.com/project-miracl/miracl ; https://huggingface.co/datasets/miracl/miracl . topics TSV, qrels의 qid Q0 docid relevance와 corpus passage ID를 결합한다. 개발/훈련 공개 자료와 leaderboard baseline 안내가 README에 있다. 원 배포 Hugging Face dataset card와 GitHub 저장소에는 Apache-2.0 표기가 있다. Wikipedia 원문에 적용되는 CC BY-SA 등의 원천 조건을 별도로 확인해야 한다(https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use). 원본 dataset card는 원격 Python loading script 때문에 viewer가 비활성이라고 표시한다. https://huggingface.co/datasets/miracl/miracl . 폐쇄망에서는 스크립트를 검토한 뒤 승인된 TSV/JSON 파일을 별도 공급하는 것이 안전하다. 데이터 전체 압축 크기 및 판본별 실제 qrels 누락 비율은 **not found**.

**검증 가능:** 문헌 검색 단계에서 한국어/영어 각각의 BM25, 밀집 검색, 혼합 검색 및 용어 확장을 동일 qrels로 비교한다. **검증 불가:** MIRACL은 기본적으로 같은 언어의 질의와 문헌을 평가한다. 한→영 교차언어 검색, 과거 용어의 버전 의미, 과학 주장에 대한 지원/반박의 정확성을 직접 검증하지 않는다. 미판정 문헌은 명시적인 비관련 문헌과 구분한다. K101의 한영 쌍에는 다음 자료를 추가한다.

### 5.2 XOR-TyDi QA — 한국어 질의, 영어 근거의 교차언어 검색

Akari Asai, Jungo Kasai, Jonathan H. Clark, Kenton Lee, Eunsol Choi, Hannaneh Hajishirzi (2021), XOR QA: Cross-lingual Open-Retrieval Question Answering, NAACL-HLT, pp.547–564. https://aclanthology.org/2021.naacl-main.46/ . 논문은 7개 비영어 언어를 포함하는 약 40K 정보 탐색 질문을 구축했다. 원어 화자의 질의에 다른 언어의 문서가 근거가 되는 사례를 평가한다.

취득: https://nlp.cs.washington.edu/xorqa/ ; https://github.com/AkariAsai/XORQA . XOR-Retrieve/EnglishSpan/Full 데이터, GoldParagraph 및 질문 번역 자료(ko-en.zip 포함), 평가 스크립트와 baseline이 공개 안내에 있다. 데이터 CC BY-SA 4.0, 코드 MIT, 권고 corpus Wikipedia 2019-02-01 dump. 원문 기준의 train v1, dev/test v1.1 등 배포판 구분을 지킨다. 시험은 질문만 공개되는 파일이 있어 숨겨진 전체 판정과의 동일성을 주장할 수 없다. 한국어 질의의 정확한 split별 문서 qrels 수와 파일 바이트는 **not found**. https://nlp.cs.washington.edu/xorqa/ ; https://github.com/AkariAsai/XORQA

**알려진 수정:** 2021년 4월 v1.1은 일부 부정확할 수 있는 yes/no 정답을 제외하고 후처리에서 빠진 정답 번역을 추가했다. https://github.com/AkariAsai/XORQA . 따라서 서로 다른 평가판본을 혼용하면 안 된다. GoldParagraph는 답이 담긴 passage이지 모든 관련 문헌의 전수 qrels가 아니다. 사람 번역은 train에 한하여 배포되며 평가 시 oracle 번역을 그대로 입력으로 사용하는 방식은 실제 자동 질의와 구분한다.

K101에는 구 용어와 새 용어를 단순히 같은 한국어/영어 표현으로 합치는 대신, (concept ID, lexical variant, language, valid-from, valid-to, report version)으로 추적하고 번역·변경 계열을 같은 분할에 넣는 것을 제안한다. SKOS 어휘의 근거 https://www.w3.org/TR/skos-reference/ ; 평가 데이터의 원어/영어 passage 선례 https://nlp.cs.washington.edu/xorqa/ . 제조 분야 구 용어·개정 개념·조건부 근거까지 독립 판정한 교차언어 dataset은 not found.

### 5.3 SciFact-Open — 과학 근거의 양보다 조건을 확인하라

David Wadden, Kyle Lo, Bailey Kuehl, Arman Cohan, Iz Beltagy, Lucy Lu Wang, Hannaneh Hajishirzi (2022), SciFact-Open: Towards open-domain scientific claim verification, Findings of EMNLP 2022, pp.4719–4734. https://aclanthology.org/2022.findings-emnlp.347/ . 기존 보고서의 SciFact 원본과 달리 새로운 연구의 핵심은 많은 문헌에 대한 pooling과 근거 범위가 주장보다 좁은 경우의 검증이다. 논문 PDF p.4722 Table 2를 확인했다: https://aclanthology.org/2022.findings-emnlp.347.pdf .

| 측정 | 값 | 분모·의미 |
|---|---:|---|
| claims | 279 | 주장 개수 |
| corpus | 500K | 논문 초록 개수 |
| 기존 증거쌍 | 209 | 원 SciFact의 evidentiary claim/abstract pairs(ECAP) |
| 새로 발견한 증거쌍 | 251 | pooling을 통해 추가 확인 |
| 알려진 전체 증거쌍 | 460 | 209+251 |
| pooling 판정 | 732 | 후보 claim/abstract pairs(CAP) |
| pooling에서 증거 확인 | 251/732 = 34.3% | 실제 사람이 판정한 후보쌍 중 근거 포함 비율 |
| 기존 소규모 대비 open-domain 효과 | 적어도 15 F1 points 감소 | 원 논문의 모델 및 평가 조건, K101 예측 정확도 아님 |

출처는 같은 논문 Table 2 및 초록 https://aclanthology.org/2022.findings-emnlp.347.pdf ; https://aclanthology.org/2022.findings-emnlp.347/ . 기존 ECAP 209개 중 187개(89%)가 pooling의 retrieval 단계에서 검색되고 171개(82%)가 실제 annotation pool에 들어갔다고 보고한다. 따라서 pooling이 모든 근거를 찾았다는 보장은 없다. Table 2는 해당 자료에 한정된 측정이다.

취득: https://github.com/dwadden/scifact-open 에서 script/get_data.sh를 실행하면 data와 prediction이 생성된다. claim/evidence 및 corpus 포맷: https://github.com/dwadden/scifact-open/blob/main/doc/data.md . 원 프로젝트는 Python 3.8.5 환경 설치, requirements와 script/run_eval.py를 통해 원 논문 Table 5의 지표 재현 방법을 명시하며 bootstrap 평균과 직접 실행의 차이가 약 0.1 F1 정도 날 수 있다고 설명한다. 이 수치는 프로젝트 README의 재현 안내다. 전체 ZIP 크기 및 이 저장소/파생 corpus에 적용되는 명확한 라이선스 파일은 공개 README에서 찾지 못했다(**not found**). 원 SciFact의 라이선스를 자동 상속한다고 가정하지 않으며, S2ORC 원천 및 원 SciFact와 가공 데이터 권리를 별도 확인한 뒤 재배포한다.

**우리의 활용:** claim–evidence를 검색하는 시스템의 평가에서 문서 전체 관련성보다 엄격한 지지/반박 라벨과 그 조건을 채점한다. 예컨대 특정 seed, 정책, 시간 구간, 부품군에서만 성립한 수치가 다른 도메인/기간에도 성립한다는 주장으로 인용되면 과잉 일반화다. SciFact-Open의 논문은 근거가 주장의 특수 경우만 지지하거나 근거가 상충하는 현상을 보고한다. https://aclanthology.org/2022.findings-emnlp.347/ . 다만 논문 초록과 의료·생물 분야 중심 benchmark이므로 제조 시뮬레이터의 실행 로그, 원문 표의 단위, 분모의 독립 검증을 대체하지 못한다.

### 5.4 AVeriTeC 및 FEVER 워크숍 대회 — 근거 부족/상충을 별도 정답으로

Michael Sejr Schlichtkrull, Zhijiang Guo, Andreas Vlachos (2023), AVeriTeC: A Dataset for Real-world Claim Verification with Evidence from the Web, NeurIPS 2023 Datasets and Benchmarks Track, https://openreview.net/forum?id=fKzSz0oyaI . 공식 데이터 페이지는 50개 fact-check 조직에 걸친 실제 주장 4,568개, 근거에 연결된 질문–답변과 판정 설명을 제공한다고 명시한다. https://fever.ai/dataset/averitec.html . 네 가지 label은 Supported, Refuted, Not Enough Evidence, Conflicting Evidence/Cherry-picking이다.

취득: 위 페이지에서 train/dev, 2024/2025 shared task의 제공 evidence collection, blind test, evaluation script를 선택한다. 2024 대회 안내 https://fever.ai/2024/task.html 은 시스템이 근거를 먼저 찾아 판정하도록 설계되어 있으며, 대회판에는 원 논문 이후 추가 주석도 존재하므로 원 논문의 4,568 주장 수와 최신 대회 파일의 실제 주장 수를 혼용하지 않는다. 데이터 페이지의 License 링크는 CC BY-NC 4.0 https://creativecommons.org/licenses/by-nc/4.0/ 로 연결된다. 상업적 제품의 데이터 사용은 해당 조건과 별도 허가를 검토해야 한다. 외부 원문 웹 페이지의 권리 및 코드/대회 패키지별 라이선스와 압축 크기는 **not found**(각 원본별 별도 검토).

**검증 가능:** 근거 부족과 상충을 별도 label로 둔 판단 절차, evidence retrieval와 판정의 공동 평가, blind test의 운용 선례. **검증 불가:** 인터넷 fact-check 사실을 제조 정책의 gate truth 또는 인과효과로 전이, 출처 URL이 있는 주장이라면 자동으로 사실이라는 평가. 웹 페이지 변화·삭제 가능성이 있으므로 대회가 제공한 증거 컬렉션 버전을 동결하는 것을 권고한다. 원본 웹 전체에 대한 전수 관련성 판정 및 K101 직접 점수: not found.

### 5.5 평가 지표: 한 가지 F1로 합치지 말 것

아래 정의는 K101의 자체 평가 계약에 적용한다. 집합 검색 P/R의 표준적 설명 https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; 과학 claim/abstract의 label 평가 정의 https://aclanthology.org/2022.findings-emnlp.347.pdf ; 문헌 qrels 형식 및 긍정/부정 분모 https://github.com/project-miracl/miracl .

q 질의에 대한 예측 집합 S_q와 확정 정답 집합 G_q에 대해:

$$
TP=\sum_q|S_q\cap G_q|,\quad FP=\sum_q|S_q\setminus G_q|,\quad FN=\sum_q|G_q\setminus S_q|.
$$

$$
P_\mathrm{micro}=\frac{TP}{TP+FP},\quad
R_\mathrm{micro}=\frac{TP}{TP+FN},\quad
F_1=\frac{2TP}{2TP+FP+FN}.
$$

TP/FP/FN의 단위는 해당 평가의 query–document 쌍, claim–evidence-label 쌍 또는 decision–edge 쌍(개)이며 서로 섞지 않는다. 값은 무차원이고 ×100하면 %다. denominator가 0인 경우 NA 및 케이스 수를 표시하는 것을 제안한다. macro는 유효한 질의별 점수를 평균한 값이고, 각 유효 분모의 수와 전체 질의 수를 함께 기록한다.

순위가 필요한 문헌 검색에서는 고정 K를 사용한 nDCG를 추가할 수 있다. Kalervo Järvelin, Jaana Kekäläinen (2002), Cumulated gain-based evaluation of IR techniques, ACM Transactions on Information Systems 20(4), 422–446, https://doi.org/10.1145/582415.582418 . 이 보고서의 제안 구현:

$$
DCG@K=\sum_{i=1}^K\frac{2^{rel_i}-1}{\log_2(i+1)},\quad nDCG@K=DCG@K/IDCG@K.
$$

rel_i는 i번째의 관련성 등급(무차원), IDCG는 같은 판정 집합의 이상적 순위 DCG이다. 0인 IDCG는 NA로 처리한다. MIRACL처럼 이진 qrels를 사용하는 경우 binary grade를 그대로 쓰되 미판정을 명시적인 0 label과 별도 보관한다. 기존 qrels의 판정 범위 밖을 평가할 경우 반드시 별도 추정과 판정 커버리지를 명시한다.

$$
coverage_\mathrm{judged}@K =
\frac{\#\text{판정된 반환 쌍}}{\#\text{반환 쌍}},\quad
r_{\mathsf U\to \mathsf T}=
\frac{\#\text{미확정인데 활성 반환한 쌍}}{\#\text{gold 미확정 쌍}} .
$$

첫 식은 pooling 자료의 불완전성을 함께 보려는 자체 지표이고 두 번째는 K101의 미확정 과잉 활성화 위험 지표다. 미확정은 확인 활성과 별개 label이며, 확인 활성 조회의 FP 계산에서는 과잉 반환으로 세지만 현실의 실제 gate가 거짓이라고 판정하는 것은 아니다. claim–evidence는 검색 정답 P/R 외에 support/refute/insufficient/conflicting 라벨별 confusion matrix, 근거 span의 범위와 수량·단위 일치율을 분리한다. 적정 수용 한계, 필요 표본수, 제조 도메인 기대 정확도: **not found**, 사전등록에서 정해야 한다.

## 6. (d) 게이트가 켜짐, 꺼짐, 관측되지 않음: 공개 원본과 파생 fixture의 구분

| 사례 | 공개 원본/기대 | 우리 파생 시험과 기대 | 한계 |
|---|---|---|---|
| enabled | DMN TCK 0106 #001 true,true; FEEL AND/OR true | v1 AND와 OR 후보 간선 모두 T | 외부 테스트의 논리 값에서 만든 간선, 실제 사용은 별도 |
| disabled | 0106 #005 false,false; AND/OR false | 두 간선 모두 F | false 출력과 원시 값 누락 구별 |
| 명시 null | 0106 #009 null,null; AND/OR null | 두 간선 U(reason=ExplicitNull) | null 자체는 관측된 입력/평가일 수 있음 |
| 부분 관측 | 0106 #003 null,true 및 #006 null,false | OR는 T 또는 AND는 F처럼 확정 가능한 것과 U를 구별 | 조건 연산에 의존하며 모든 결측을 U로 일괄 처리하면 안 됨 |
| 로그 미관측 | OPA 로그 erased/masked 예; https://www.openpolicyagent.org/docs/management-decision-logs | 보류 v2 NOT 입력의 적격 관측을 제거: U(reason=Unobserved). 뒤늦은 F 및 다른 버전/graph의 F를 삽입해도 U 유지 | 공개 제조 로그에서 직접 세 상태를 판정한 gold는 not found; 우리가 만든 가림 시험 |
| 실제 사용/미사용 | Galaxy RO-Crate, WfInstances | 활성인데 해당 사용 기록 없음, 또는 비활성인데 사용 기록 있음의 별도 감사 fixture | 원본에 미사용 후보 전체가 존재하지 않으면 부정 사실 gold 구성 불가 |
| 실행 skip | CWL v1.2 when=false일 때 skip; if null 처리와 다른 실행 규칙 | 실제 skip 사건을 F의 근거로 사용할 때 엔진 계약·버전 확인 | skip이라는 결과가 모든 다른 입력/후속 행동의 비활성을 증명하지 않음 |

DMN 사례 출처 https://dmn-tck.github.io/tck/tests.html ; https://docs.camunda.io/docs/8.8/components/modeler/feel/language-guide/feel-boolean-expressions/ ; OPA https://www.openpolicyagent.org/docs/rest-api ; 실행 자료 https://zenodo.org/records/7785861 ; https://zenodo.org/records/12510982 ; CWL https://www.commonwl.org/v1.2/Workflow.html . 직접 다운로드 가능한 공개 시험 목록 및 표준값과 보고서가 만든 RDF/SPARQL 정답은 서로 다르다. 모든 자료를 통합한 독립 활성 의존성 질의 benchmark(입력, GRAPH scope, 활성 gold, 관측 미관측 gold 및 actual use gold의 완전한 쌍): **not found**.

## 7. (e) 실제 실행한 작은 비교 실험 — 공개 입력 조합 + 독립적으로 읽은 의미론의 RDF 어댑터

### 7.1 시험의 역할, 기준선과 보류

이 시험은 기존 종합 보고서의 단일 Boolean gate 실험과 달리, 공개 TCK가 열거한 9가지 2입력 논리를 이용해 AND/OR의 부분 관측 처리와, 다른 정책 버전의 NOT을 보류 계열로 검증한다. 두 자료의 역할은 다르다. TCK 목록은 입력 조합 및 test ID, Camunda/Drools/DMN 설명은 기대 truth table이다. 공개 원시 XML 정답 파일은 이번에 열지 못했으므로 이것은 **원 TCK 직접 실행이 아닌, 공개 근거 기반의 자체 변환 시험**이다.

출처: https://dmn-tck.github.io/tck/tests.html ; https://docs.camunda.io/docs/8.8/components/modeler/feel/language-guide/feel-boolean-expressions/ ; https://kiegroup.github.io/dmn-feel-handbook/ ; https://www.omg.org/spec/DMN/1.4/PDF .

- B0 Static: 동일한 버전의 잠재 후보를 전부 활성으로 반환하는 기준선.
- B_code: 동일한 raw observations, version, graph scope 및 cutoff를 제공하고 Python min/max/negation으로 직접 조건을 평가. RDF를 쓰지 않는 강한 의미 동등 비교군.
- B_graph: 명시적 named graph, 독립된 관측 자원, version, cutoff를 join하는 RDFLib SPARQL 질의. 조건 연산은 명시적인 분기식이다.
- 개발: TCK 0106의 001–009 입력, 9 결정 × 2 후보 = 18쌍.
- 보류: TCK 0107의 001–003 입력에 자체 결측·범위 오류 사례 hmask 하나를 추가, 4 결정 × 1 후보 = 4쌍. v2는 NOT을 사용하므로 v1과 다른 관계 종류와 이름을 가진다. 동일 공장 보류, 통계적 일반화 검증은 아니다.
- 정답 표는 질의 엔진의 반환값에서 만든 것이 아니라 TCK의 입력 목록과 공개 FEEL 진리표로 따로 적었다. 다만 같은 사람이 adapter와 정답을 작성했으며 독립 심사자는 없다. 본 시험에서 고정한 숫자 cutoff=10, 관측 시각=9, 늦은 관측=11은 자체 합성 tick으로 물리 시간의 단위 환산은 하지 않는다.
- 편의상 모든 정상 관측은 decision 및 version별 단일 값을 가지며 입력 도메인은 T/F/U 세 가지다. 실제 적용 전 다중 상충 값, 타입 오류, 동일 tick 내부 순번, event time, 명시 null의 이유, 취소/수정 이벤트와 권한을 추가 검증해야 한다.

### 7.2 전체 입력과 기대값

| TCK 0106 ID | a | b | AND gold | OR gold |
|---|---|---|---|---|
| 001 | T | T | T | T |
| 002 | F | T | F | T |
| 003 | U | T | U | T |
| 004 | T | F | F | T |
| 005 | F | F | F | F |
| 006 | U | F | F | U |
| 007 | T | U | U | T |
| 008 | F | U | F | U |
| 009 | U | U | U | U |

| 보류 ID | a | NOT gold | 참고 |
|---|---|---|---|
| 0107/001 | T | F | TCK 입력 |
| 0107/002 | F | T | TCK 입력 |
| 0107/003 | U | U | 명시 null |
| hmask | 적격 관측 없음 | U | 자체 결측. cutoff 뒤 F, 다른 버전 F, 다른 관측 그래프 F가 모두 무시되어야 함 |

U는 앞의 12개 공개 입력 조합에서는 명시 null로 기록하며 hmask에서만 적격 관측이 존재하지 않는다. 이 시험의 결과 분류는 U 이유를 한 값으로 축약하지만 실제 제품은 이유를 따로 반환해야 한다. 원 자료: https://dmn-tck.github.io/tck/tests.html ; https://docs.camunda.io/docs/8.8/components/modeler/feel/language-guide/feel-boolean-expressions/ .

### 7.3 전체 재현 코드

아래는 이번 실행에 사용한 Python 코드 전체이다. 실제 환경 Python 3.13.5, RDFLib 7.5.0. 라이브러리 배포 https://github.com/RDFLib/rdflib ; https://pypi.org/project/rdflib/7.5.0/ . 라이브러리 코드 BSD 계열 라이선스(배포본의 LICENSE를 별도 보존). 설치는 격리 venv에서 python -m pip install rdflib==7.5.0 후 아래 코드를 k101_fixture.py로 저장하여 python k101_fixture.py로 실행한다. 원시 TCK 파일의 설치나 인터넷 접근은 필요 없다. 실제 수행은 이미 설치된 RDFLib 환경이었다.

```python
from rdflib import Dataset, Namespace, Literal
import rdflib
N=Namespace('urn:k101d:'); D=Dataset()
# 0106 case order from TCK index, truth table separately transcribed.
rows=[('001','T','T','T','T'),('002','F','T','F','T'),
      ('003','U','T','U','T'),('004','T','F','F','T'),
      ('005','F','F','F','F'),('006','U','F','F','U'),
      ('007','T','U','U','T'),('008','F','U','F','U'),
      ('009','U','U','U','U')]
# U in source rows is explicit null, not a deleted observation.
# version names and timestamps are synthetic adapter metadata.
rules={'v1':['and','or'],'v2':['not']}
meta={}; raw=[]; gold={}
for v,ops in rules.items():
    for op in ops: D.graph(N[v]).add((N[v+'_'+op],N.op,N[op]))
def decision(d,v,vals,expected):
    og='obs_'+d; meta[d]=(v,og,10)
    for p,o in [(N.version,N[v]),(N.obs,N[og]),(N.cut,Literal(10))]:
        D.default_graph.add((N[d],p,o))
    for inp,val in vals.items(): record(d,v,og,inp,val,9)
    for op,val in zip(rules[v],expected): gold[(d,v+'_'+op)]=val

def record(d,v,og,inp,val,t):
    raw.append((d,v,og,inp,val,t)); ev=N['ev'+str(len(raw))]
    for p,o in [(N.decision,N[d]),(N.version,N[v]),(N.input,N[inp]),(N.value,N[val]),(N.available,Literal(t))]:
        D.graph(N[og]).add((ev,p,o))
for i,a,b,x,y in rows: decision('d'+i,'v1',{'a':a,'b':b},[x,y])
for i,a,x in [('001','T','F'),('002','F','T'),('003','U','U')]: decision('h'+i,'v2',{'a':a},[x])
decision('hmask','v2',{},['U'])
record('hmask','v2','obs_hmask','a','F',11) # late
record('hmask','v1','obs_hmask','a','F',9) # wrong version
record('hmask','v2','obs_d001','a','F',9) # wrong graph
q='''PREFIX : <urn:k101d:>
SELECT DISTINCT ?d ?e ?state WHERE {
 ?d :version ?v; :obs ?og; :cut ?cut .
 GRAPH ?v { ?e :op ?op . }
 OPTIONAL { GRAPH ?og { ?ea :decision ?d; :version ?v; :input :a;
                         :value ?av; :available ?at . } FILTER(?at <= ?cut) }
 OPTIONAL { GRAPH ?og { ?eb :decision ?d; :version ?v; :input :b;
                         :value ?bv; :available ?bt . } FILTER(?bt <= ?cut) }
 BIND(COALESCE(?av,:U) AS ?a)
 BIND(COALESCE(?bv,:U) AS ?b)
 BIND(IF(?op=:and,IF(?a=:F || ?b=:F,:F,IF(?a=:T && ?b=:T,:T,:U)),
         IF(?op=:or,IF(?a=:T || ?b=:T,:T,IF(?a=:F && ?b=:F,:F,:U)),
         IF(?op=:not,IF(?a=:T,:F,IF(?a=:F,:T,:U)),:U))) AS ?state)
}'''
short=lambda u:str(u).removeprefix(str(N))
graph={ (short(d),short(e)):short(s) for d,e,s in D.query(q)}
assert graph==gold, (graph,gold)
# Equal-information non-graph comparator, independent implementation.
order={'F':0,'U':1,'T':2}; inv={v:k for k,v in order.items()}
code={}
for d,(v,og,cut) in meta.items():
    vals={i:val for dd,vv,gg,i,val,t in raw if (dd,vv,gg)==(d,v,og) and t<=cut}
    a,b=[order[vals.get(i,'U')] for i in ['a','b']]
    for op in rules[v]: code[d,v+'_'+op]=inv[{'and':min(a,b),'or':max(a,b),'not':2-a}[op]]
assert code==gold
static={k:'T' for k in gold}
for name,subset in [('dev','d'),('held','h'),('all','')]:
    ids={k for k in gold if k[0].startswith(subset)}
    G={k for k in ids if gold[k]=='T'}
    for method,pred in [('static',static),('code',code),('graph',graph)]:
        A={k for k in ids if pred[k]=='T'}
        tp,fp,fn=len(A&G),len(A-G),len(G-A)
        print(name,method,tp,fp,fn,round(tp/(tp+fp),6),
              round(tp/(tp+fn),6),round(2*tp/(2*tp+fp+fn),6),
              'U->T',sum(gold[k]=='U' for k in A),
              'U',sum(gold[k]=='U' for k in ids))
print('rdflib',rdflib.__version__,'states',
      {v:list(gold.values()).count(v) for v in 'TFU'})
```

코드 설명: 원래 TCK의 식별자와 순서를 이용하지만 urn:k101d: IRI와 모든 RDF 구조는 자체 작성이다. :version, :obs, :cut, :available은 K101 자체 관계이며 W3C 표준 어휘가 아니다. :op는 관계의 gate operator를 한정한 속성이다. named graph 및 OPTIONAL/BIND/COALESCE 문법 근거: https://www.w3.org/TR/sparql11-query/ . 이 작은 시험은 이미 알려진 후보 ID 집합으로 static 기준을 정의한다. 운영에서는 gold의 key를 참조하지 않고 rule graph에서 독립적으로 후보 목록을 얻어야 한다. 동일한 고정 후보가 개발/보류의 gold에서 모두 판정된 시험이라는 가정에서 static={k:'T' for k in gold}를 간단히 사용했다. 마찬가지로 gold 상태 수와 평가 분모는 fixture의 알려진 유한 범위에만 해당한다. 실제 상충 관측이 있을 때 dict 변환으로 마지막 값을 임의 선택하면 안 된다. 실제 적용에서는 동일 (d,e) 값의 집합이 복수이면 오류 또는 Unknown으로 표기한다. 이번에는 상충 값을 동일 범위 안에 넣지 않았으므로 이 기능을 검증하지 않았다.

### 7.4 실제 실행 결과 및 해석

실행 출력(이 보고서 자체 실험, 문헌의 실측 아님):

```text
dev static 6 12 0 0.333333 1.0 0.5 U->T 6 U 6
dev code 6 0 0 1.0 1.0 1.0 U->T 0 U 6
dev graph 6 0 0 1.0 1.0 1.0 U->T 0 U 6
held static 1 3 0 0.25 1.0 0.4 U->T 2 U 2
held code 1 0 0 1.0 1.0 1.0 U->T 0 U 2
held graph 1 0 0 1.0 1.0 1.0 U->T 0 U 2
all static 7 15 0 0.318182 1.0 0.482759 U->T 8 U 8
all code 7 0 0 1.0 1.0 1.0 U->T 0 U 8
all graph 7 0 0 1.0 1.0 1.0 U->T 0 U 8
rdflib 7.5.0 states {'T': 7, 'F': 7, 'U': 8}
```

| 분할 | 방법 | TP / FP / FN (쌍) | Precision | Recall | F1 | U→T |
|---|---|---:|---:|---:|---:|---:|
| 개발 18쌍 | B0 static | 6 / 12 / 0 | 6/18=33.33% | 6/6=100% | 50% | 6/6 |
| 개발 | B_code | 6 / 0 / 0 | 6/6=100% | 6/6=100% | 100% | 0/6 |
| 개발 | B_graph | 6 / 0 / 0 | 6/6=100% | 6/6=100% | 100% | 0/6 |
| 보류 4쌍 | B0 static | 1 / 3 / 0 | 1/4=25% | 1/1=100% | 40% | 2/2 |
| 보류 | B_code | 1 / 0 / 0 | 1/1=100% | 1/1=100% | 100% | 0/2 |
| 보류 | B_graph | 1 / 0 / 0 | 1/1=100% | 1/1=100% | 100% | 0/2 |
| 전체 micro 22쌍 | B0 static | 7 / 15 / 0 | 7/22=31.82% | 7/7=100% | 48.28% | 8/8 |
| 전체 micro | B_code | 7 / 0 / 0 | 7/7=100% | 7/7=100% | 100% | 0/8 |
| 전체 micro | B_graph | 7 / 0 / 0 | 7/7=100% | 7/7=100% | 100% | 0/8 |

총 정답 22쌍 = T 7 + F 7 + U 8. B0의 FP 15 중 확인 비활성은 7, 미확정은 8이다. 조건 조회로 정적 대비 precision +68.18 percentage points, B_code 대비 +0 pp다. 이 차이는 동일 fixture의 산술 결과로서, 제조 현장의 외부 정확도, 대규모 쿼리 지연 또는 인과효과 추정치가 아니다. 두 조건 평가 방식 모두 22개 상태 전체를 gold와 동일하게 반환했다는 assert가 통과했다. 본 합성 자료의 성능을 신뢰구간으로 일반화하지 않았다. 보류는 입력 family와 정책 버전은 다르지만 독립 연구기관이 생성한 blind test는 아니다. 실제 Jena/Fuseki, OPA, DMN runner와의 교차 실행, 실제 사용 조회의 독립 qrels, 원본 XML 자동 가져오기, 메모리/시간 성능: **not found / 미실행**.

### 7.5 실패 기준 및 반증

1. **구조 실패:** 관측하지 못한 hmask가 F/T로 단정되거나, cutoff 후 관측·다른 버전·다른 graph 값이 활성 조회에 영향을 주면 이 어댑터의 계약을 기각한다. 원본 TCK를 재취득한 후 AND/OR/NOT 진리표가 원시 expected output과 불일치해도 변환을 기각한다. 이 기준의 의미론 근거 https://www.w3.org/TR/sparql11-query/ ; https://dmn-tck.github.io/tck/tests.html .
2. **강한 기준선 대비 성능 실패:** B_graph와 B_code에 동일한 조건·데이터를 제공했을 때 현재 fixture에서는 동률이다. 그래프 자체가 정확도를 올린다는 주장에는 이미 양의 개선 증거가 없다. 제조 실제 보류에서도 동률이며 추가 설명/감사 가치가 없다면 실행 판단은 원시 코드에 맡기고 RDF는 출처·설명·검색 용도로 제한할 수 있다. 이는 자체 채택 계약.
3. **의미론적 실패:** active gate를 PROV actual use로 자동 승격하면 실패. disabled라고 해도 실제 사용 이벤트가 있다면 위반 후보를 출력해야 한다. 누락을 미사용으로 판정하지 않는다. 근거 https://www.w3.org/TR/prov-o/ ; https://www.openpolicyagent.org/docs/management-decision-logs .
4. **검색 정답의 실패:** 미판정 문헌을 전부 비관련으로 놓거나 좁은 조건의 논문을 전역 주장 지지로 처리해 높은 점수가 나오면 채택하지 않는다. SciFact-Open pooling 및 특수 사례 근거 https://aclanthology.org/2022.findings-emnlp.347/ .
5. **비용 실패:** 그래프에서 지연(ms/query), 저장량(bytes/decision 또는 event), 계측 오버헤드(ms/decision)가 사전 결정한 한계를 넘고 단순 코드가 같은 답과 필요한 설명을 낸다면 그래프의 운영 중 조건 평가 기능을 보류한다. BEAR의 연구 결과는 특정 데이터, 저장 전략과 하드웨어의 수치다. 이 수치를 대상 시뮬레이터의 목표치로 복사하지 않는다. https://journals.sagepub.com/doi/10.3233/SW-180309 .

## 8. 실제 독립 gold의 구성과 재현 패키지 납품안

**제안:** 이 보고서의 공개 benchmark는 채택 전에 검증해야 할 하위 계약을 제공할 뿐, 최종 gold를 대체하지 않는다. 다음은 독립 주석·재현 및 실패 검출을 위한 납품안이다. 기존 연구의 출처는 각 항목에 붙였다.

| 파일/자료(예시) | 내용 및 최소 키 | 독립 판정·출처 |
|---|---|---|
| sources.tsv | source URL, original version/DOI, checksum, retrieval time, license, local path, source type | Galaxy ZIP과 WfInstances Zenodo 원본이 선례 https://zenodo.org/records/7785861 ; https://zenodo.org/records/12510982 |
| rules.trig | graph_id, version, edge_id, source/target, gate operator & inputs, role, validity | named graph 및 qualifier 표현 https://www.w3.org/TR/rdf-concepts/ ; https://github.com/migalkin/StarE/blob/master/data/clean/README.md |
| decisions.jsonl | run_id, decision_id, seq, rule version, cutoff, snapshot hash, raw outcome | OPA 로그 선례 https://www.openpolicyagent.org/docs/management-decision-logs |
| observations.jsonl | event_id, decision_id, input_id, value or state, unit, event time, available time, source locator, missing reason | 관측 시간 표준 https://www.w3.org/TR/vocab-ssn/ |
| execution.jsonl | actual use ID, activity, action, input/output references, start/end/skip/error, observed coverage | https://doi.org/10.1371/journal.pone.0309210 ; https://docs.wfcommons.org/en/latest/analyzing_instances.html |
| active-gold.tsv | decision ID, edge@version, T/F/U, independent judge, judgment evidence and scope | TCK 입력·기대값 선례 https://dmn-tck.github.io/tck/tests.html ; 실제 제조 gold not found |
| actual-use-gold.tsv | decision ID, edge@version, observed used/not used/unknown, evidence event ID | https://www.w3.org/TR/prov-o/ ; https://zenodo.org/records/7785861 |
| query-doc.qrels | query, doc@version, language pair, relevance, judged flag, split group | MIRACL/XOR https://github.com/project-miracl/miracl ; https://github.com/AkariAsai/XORQA |
| claim-evidence.jsonl | claim@version, evidence span/set, label, applicable condition, unit, denominator, provenance, judge | SciFact-Open/AVeriTeC https://github.com/dwadden/scifact-open/blob/main/doc/data.md ; https://fever.ai/dataset/averitec.html |
| tests/ (질의와 기대 결과) | 독립 gold, 입력 fixture, expected result, engine version, run instructions | W3C/DMN TCK/BEAR 재현 선례 https://w3c.github.io/rdf-tests/sparql/sparql11/ ; https://dmn-tck.github.io/tck/tests.html ; https://aic.ai.wu.ac.at/qadlod/bear.html |
| results.tsv | method, case, split, TP/FP/FN, coverage, F/U confusion, latency, peak memory | P/R 정의와 pooling 한계 https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html ; https://aclanthology.org/2022.findings-emnlp.347/ |

위 파일명은 실제 프로젝트의 기존 파일 경로를 조사한 결과가 아니라 산출물 제안이다. 이 커밋은 보고서 한 파일만 만든다.

실제 독립 판정에서는 적어도 두 명의 평가자가 후보 시스템 답을 보지 않고 원 정책 코드, 관측 기록, 원 문헌의 표/페이지 및 원본 메타데이터로 처음 판정한다. 이후 충돌을 조정하고 최초 라벨도 보존한다. 평가자 수는 자체 제안이다. 두 평가자의 명목척도 일치도를 비교하려면 Jacob Cohen (1960), A Coefficient of Agreement for Nominal Scales, Educational and Psychological Measurement, https://doi.org/10.1177/001316446002000104 의 kappa를 사용할 수 있다.

$$
\kappa=\frac{p_o-p_e}{1-p_e},\quad
p_o=\frac{\sum_j n_{jj}}{N},\quad
p_e=\sum_j\frac{n_{j\cdot}}N\frac{n_{\cdot j}}N .
$$

n_ij는 두 평가자가 i/j 상태로 판정한 동일 항목 수(개), N은 양 평가자가 모두 판정한 쌍 수, p_o는 실제 일치율, p_e는 주변분포에서 계산한 우연 일치 기대값. 단위는 무차원, p_e=1인 경우 정의 불가. κ 및 라벨별 분포·분모를 함께 공개한다. K101의 실제 κ는 not found.

개발/보류는 번역쌍, 보고서 개정판, 같은 실험의 반복 및 같은 규칙 family가 서로 누출되지 않도록 그룹 단위로 나눈다. 예를 들어 한 규칙 버전 전체와 다른 시뮬레이션 판을 보류한다. MIRACL은 언어별 질의·qrels의 제공 선례이고 XOR는 번역 데이터 분리 및 버전 수정의 선례이다. https://project-miracl.github.io/ ; https://github.com/AkariAsai/XORQA . 우리 gold의 판정 수, 신뢰구간 및 허용 오차는 데이터 규모와 오류 비용을 본 뒤 실험 전에 등록한다. 임의의 90%/95% 목표를 공개 연구에서 보장된 수치라고 주장하지 않는다.

활성 검색에는 B0(정적), B_prod(현재 구현), B_code(동일 raw facts의 조건 계산), B_graph(한정 graph) 모두 비교한다. 실제 실행 조회는 활성 조회와 별도 정답으로 계산한다. 관련성 검색은 동일 문서·번역·버전의 후보 집합에서 키워드, 밀집, 혼합, 용어집/그래프 보강을 각각 비교하고, claim-evidence는 독립 정답 근거와 적용 범위를 따로 평가한다. 공개 대회는 이러한 분리와 재현 규율을 연습할 자료이지 대상 정책의 타당성을 입증하는 대회가 아니다.

## 9. 공개 자료의 재사용 우선순위와 남은 공백

| 우선 | 바로 가져올 자료 | 최소 단위 및 이유 | 검증 상태 |
|---|---|---|---|
| P0 | DMN TCK 0106/0107/0032 + OPA 로그 예 | 9+3 입력, 별도 조건 분기 및 마스킹 예 | 웹 목록/문서 확인, 자체 RDF 시험 실행, 원 DMN/XML runner 미실행 |
| P0 | Galaxy crate v1 13.2 kB | 작고 출처·권리가 명시된 실제 실행 패키지 | 원본 레코드·해시 확인, ZIP 미다운로드 |
| P0 | MIRACL ko/en dev + XOR GoldParagraph | 관련성 및 교차언어를 각각 분리 | 제공 문서·판본·라이선스 확인, 시스템 실제 평가 미실행 |
| P1 | BEAR-B-day 89 버전 37 MB | 작은 버전 archive/정답 질의 | 공개 다운로드 및 정답 목록, 전체 데이터 미실행 |
| P1 | WD50K statement/triple | 한정 관계 유무가 만드는 정보 손실 검증 | 원 README/논문 확인, 전체 데이터 및 LP 모델 미실행 |
| P1 | WfInstances v1.5 180 executions, 13.2 MB | 실제 로그 포맷과 실행 그래프 변환 | 원본 레코드·권리 확인, 전체 미다운로드 |
| P1 | SciFact-Open + AVeriTeC | 근거 과잉 일반화, 불충분 및 상충의 별도 평가 | 논문/데이터 페이지/재현 코드 확인, 라이선스 제약 및 전체 미실행 |
| P2 | 제조 시뮬레이션 자체 독립 gold | 조건·버전·관측·실행·문헌을 결합하는 유일한 직접 판단 | not found, 직접 구축 필요 |

수치와 접근 URL은 앞 절의 원본: https://dmn-tck.github.io/tck/tests.html ; https://www.openpolicyagent.org/docs/management-decision-logs ; https://zenodo.org/records/7785861 ; https://project-miracl.github.io/ ; https://nlp.cs.washington.edu/xorqa/ ; https://aic.ai.wu.ac.at/qadlod/bear.html ; https://github.com/migalkin/StarE/blob/master/data/clean/README.md ; https://zenodo.org/records/12510982 ; https://aclanthology.org/2022.findings-emnlp.347/ ; https://fever.ai/dataset/averitec.html .

**확립된 것:** 조건부 논리, 버전별 그래프 조회, qualifier, 실제 실행 package, 사람의 관련성/근거 판정은 각각 공개 표준과 데이터·코드로 시험할 수 있다. **미확립:** 이들을 결합한 우리의 데이터셋에서 실제 활성 의존성 검색의 정밀도·재현율 및 인과 효과 판정이 개선된다는 주장, 합리적인 비용 한계, 한영 개정 용어 질의의 정답률. **not found:** 요구한 전체 직접 gold와 생산 배포 성능, 원본 DMN/XML의 직접 재현 결과, 별도 명시한 불확실 라이선스·누락 비율. 자체 실험에서 B_graph는 정적 기준보다 정확했지만 의미가 동등한 B_code와 동률이라는 결과를 그대로 보존한다.

## 10. 최종 권고 — 이번 시각이 K101에 바꾸는 것

| 권고 | 기존의 일반 원칙에서 달라지는 실행 조치 | 직접 근거 URL |
|---|---|---|
| K101-D01 | 첫 회귀 시험을 자체 단일 Boolean 예제에서 공개 DMN 다중 입력 진리표/별도 NOT 계열로 확장. null, 미관측, false, 실행 skip을 분리 | https://dmn-tck.github.io/tck/tests.html ; https://docs.camunda.io/docs/8.8/components/modeler/feel/language-guide/feel-boolean-expressions/ ; https://www.commonwl.org/v1.2/Workflow.html |
| K101-D02 | 원 로그에 decision ID·정책 revision·입력 삭제/마스킹·원시 결과를 기록하고 사후 그래프에서 원 기록을 덮어쓰지 않음 | https://www.openpolicyagent.org/docs/management-decision-logs ; https://www.openpolicyagent.org/docs/rest-api |
| K101-D03 | 실제 실행 매핑의 첫 외부 샘플로 13.2 kB Galaxy crate를 사용하고 원본 해시/권리를 동결. 사용과 활성은 따로 판정 | https://zenodo.org/records/7785861 ; https://doi.org/10.1371/journal.pone.0309210 |
| K101-D04 | WfInstances 동결 릴리스로 실행 그래프 파서·재현을 검증하되 합성 workload와 실측을 분리 | https://zenodo.org/records/12510982 ; https://docs.wfcommons.org/en/latest/analyzing_instances.html |
| K101-D05 | BEAR-B-day에서 버전 materialization/diff 정답을 검증하고 named graph 원문 보존은 별도 quad 시험 추가 | https://aic.ai.wu.ac.at/qadlod/bear.html ; https://doi.org/10.3233/SW-180309 ; https://doi.org/10.3233/SW-210434 |
| K101-D06 | WD50K의 statements 대 triples로 qualifier 손실 시험; 실제 숫자·단위·시각 qualifier 및 gate는 자체 fixture 추가 | https://github.com/migalkin/StarE/blob/master/data/clean/README.md ; https://aclanthology.org/2020.emnlp-main.596/ |
| K101-D07 | MIRACL의 언어별 qrels와 XOR의 한국어→영어 근거 retrieval를 서로 다른 시험으로 관리; 구 용어·개정판은 자체 gold | https://aclanthology.org/2023.tacl-1.63/ ; https://project-miracl.github.io/ ; https://aclanthology.org/2021.naacl-main.46/ ; https://github.com/AkariAsai/XORQA |
| K101-D08 | 과학 주장에 좁은 조건을 누락한 근거 인용을 오류 처리하고 pooling 밖 미심사 증거를 기록 | https://aclanthology.org/2022.findings-emnlp.347/ ; https://aclanthology.org/2022.findings-emnlp.347.pdf ; https://github.com/dwadden/scifact-open/blob/main/doc/data.md |
| K101-D09 | 주장 판정에 근거 부족·상충 label을 별도로 도입. 대회 자료는 NC 조건 검토 뒤 사용 | https://fever.ai/dataset/averitec.html ; https://fever.ai/2024/task.html ; https://creativecommons.org/licenses/by-nc/4.0/ |
| K101-D10 | SPARQL named graph 회귀와 SHACL 구조 검사 통과를 구분, Unknown을 명시적 False로 추론 금지 | https://w3c.github.io/rdf-tests/sparql/sparql11/ ; https://w3c.github.io/data-shapes/data-shapes-test-suite/ ; https://www.w3.org/TR/owl2-primer/ |
| K101-D11 | active-dependency 평가에서 정적 B0뿐 아니라 동등 정보의 B_code 및 기존 B_prod를 기준으로 비교. 이번 실험 7/22 vs 7/7 vs 7/7; 그래프의 독자적 효과 미입증 | 본 보고서 7절 자체 실행; 입력 근거 https://dmn-tck.github.io/tck/tests.html ; 질의 근거 https://www.w3.org/TR/sparql11-query/ ; 평가 정의 https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html |
| K101-D12 | 직접 제조 gold를 독립 판정으로 만들고 데이터·판정·라이선스·판본·실행 해시를 모두 고정; 보류에서 반증될 수 있는 채택 계약을 적용 | https://aclanthology.org/2022.findings-emnlp.347/ ; https://doi.org/10.1177/001316446002000104 ; https://doi.org/10.1371/journal.pone.0309210 |
