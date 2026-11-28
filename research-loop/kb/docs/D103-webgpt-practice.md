---
id: D103-webgpt-practice
question_id: D103
domain: development-management
source: webgpt-practice
title: 지식 그래프 적재 영수증과 종단 질의의 검증력
origin: platform_all/factory_automation_mvp_web/claude/vcca-decisions-apply-v932-20261110.md — 저장 수는 확인했지만 직접 질의는 못 한 한계
---
# D103 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D103 현장 실무 연구 보고서 — 새로 발행한 지식 그래프를 내용 질의로 검증하는 근거

조사일: 2026-11-29. 대상: 에이전트 보조 소프트웨어 개발의 요구사항, 변경, 시험, 리뷰, 판정, 발행 산출물 및 이를 연결한 그래프의 변경 후 재검증과 감사.

## 0. 결론 — 그래프를 읽을 수 있다는 사실과 발행해도 된다는 판단은 다르다

**권고: 그래프 스냅숏을 형상 항목(configuration item)으로 취급하고, 발행 계약을 검증하는 독립적인 읽기 검사를 배포 관문(release gate)에 둔다.** 단순 데이터 적재 성공, 레코드 수 일치, 구조 검증 성공, 실제 업무 연결의 유효성, 근거의 최신성, 기록 복원 가능성을 각각 분리한다. 특히 '검토되었다'라는 과거 사실과 '지금 발행 대상에도 그 검토가 유효하다'라는 판단을 별도 상태로 관리한다.

이 관점에서 가장 직접적인 신규 근거는 다음 세 가지다.

- VDA QMC의 Automotive SPICE 4.0 SWE.6.BP4 Note 4는 추적 링크의 존재만으로 연결 정보의 일관성이 보장되지 않음을 명시한다. SUP.8은 기준 형상의 완전성과 일관성을, SUP.10은 영향 분석 및 변경 종료 확인을 다룬다. 즉 내용 검사를 추가해야 한다는 근거가 공정 심사 모형에도 있다. https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf (pp.57,82,86).
- IBM Engineering Lifecycle Management(ELM)는 링크에 Valid, Invalid, Suspect를 부여하고, 특정 속성의 변경과 구성 문맥에 따라 유효성 판정을 재사용하거나 재검토한다. 이것은 지식 그래프의 stale 링크를 단순 날짜 기준이 아니라 대상 버전과 의미 기준으로 판별하는 직접적인 제품 사례다. https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=projects-link-validity ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.2.0?topic=applications-viewing-changing-link-validity-status
- 금융 산업의 FIBO(Financial Industry Business Ontology)는 실제 온톨로지 발행 과정에 SPARQL 위생 검사와 CQ(competency question)를 사용한다. 소스와 발행 제품, Production과 Development를 구분한다. 분기별 릴리스와 변경 PR까지 공개되어 실제 구판을 고의로 신판으로 제출하는 검증 시험을 만들 수 있다. https://spec.edmcouncil.org/fibo/page/development-process ; https://github.com/edmcouncil/fibo/blob/master/ONTOLOGY_GUIDE.md ; https://github.com/edmcouncil/fibo/releases

이 결론은 규격의 요구와 실제 제품 기능에 근거한 설계 권고이지 이 프로젝트에서 이미 그 검출률이 입증되었다는 뜻은 아니다.

### 0.1 조사 범위, 기존 연구와의 관계

기존 보고서 research-loop/results/D103/webgpt.md (master에서 GitHub 플러그인으로 읽음, 확인한 blob SHA 143eb9bcc841195599c5bd139cf22f7c8676c01c): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D103/webgpt.md . 해당 보고서에는 W3C RDF/SPARQL/SHACL/PROV/DCAT 표준, 학술 RDFUnit·Trav-SHACL·BEAR·WikiFactDiff·회귀시험 선택 연구, ROBOT, SLSA와 합성 RDF 실험이 있다. 이 보고서에서는 그 상세 설명과 수치의 재인용을 최소화하고 **현장 표준, 형상·링크 관리 제품, 데이터 품질 제품, 실제 공개 산업 온톨로지**의 관점을 더한다.

일반 웹 검색으로 ISO/IEC SQuaRE, VDA Automotive SPICE, NASA Software Engineering Handbook, OASIS OSLC, IBM DOORS Next/ELM, GitHub/GitLab, dbt, Jena/Fuseki, RDF4J, GraphDB, Stardog, EDM Council FIBO와 buildingSMART IDS의 공식 문서 및 공개 릴리스를 조사했다. VDA PDF의 해당 조항과 수치 표 페이지 이미지를 직접 대조했다. ISO 유료 규격은 공개 초록까지만 확인했으며 세부 표의 원문 수식은 미확인이다. VDA 공식 목록의 검색 결과에 4.1(2026-08) 표기가 있었으나 열린 페이지의 캐시와 일치하지 않았다. 본문 조항은 원문 확인에 성공한 **4.0(2023)**으로 고정하고 4.1의 조항 동일성 및 변경 사항은 not found로 둔다. 이는 최신판 적합성 평가가 아니다. https://vda-qmc.de/en/automotive-spice/automotive-spice-veroeffentlichungen/

가정: 현재 개발 프로젝트의 정확한 그래프 스키마, 저장소 배포 방식, 기존 필수 시험 계약, 승인 권한 및 운영 SLA는 제공되지 않았다. RDF/SPARQL 기반 읽기 인터페이스를 가정하고 예시 어휘와 기준은 제안으로 표시한다. 별도 CI 원장과 원본 산출물 저장소에 접근할 수 있다고 가정하되, 접근 불가능한 근거는 성공으로 간주하지 않는다. not found는 검색 범위 안에서 근거를 확인하지 못했다는 뜻이다.

### 0.2 근거의 강도

| 분류 | 의미 | 이 보고서의 적용 |
|---|---|---|
| 확립 — 규격/공식 지침 | 정의된 표준의 요구 또는 절차, 적용 범위 내 | VDA SWE.6/SUP.8/SUP.10, ISO/IEC 25012/25024, OASIS OSLC, NASA SWE-052/053/191 |
| 확립 — 구현 문서 | 명시한 제품·버전에서 제공하는 기능 | IBM 링크 유효성, GitHub 최신 SHA 체크, Fuseki 명명 그래프 검증, RDF4J 트랜잭션 검증 |
| 실제 사용 사례 | 공개 프로젝트에 운영 지침·시험·릴리스 기록이 존재 | FIBO 위생 검사, CQ와 분기별 변경 기록 |
| 실무에 보이는 설정 예시 | 설정값이나 운영 한도이지 효과 추정치가 아님 | dbt freshness 예제, RDF4J 보고 한도, GitHub 보존 기간 |
| 제한적 보고 | 제품 개발자 측정, 불완전한 조건 | RDF4J 개발자 메일의 단일 성능 보고 |
| 논쟁적/미확립 | 범위·의존성·오라클 가정에 민감하거나 공개 증거 없음 | 범용 stale TTL, 전량 검사 대비 선택 검사 안전성의 일반화, 실제 프로젝트 검출률·p95, 인간 의사결정의 완전한 인과적 복원 |

공식 출처는 아래 각 절에 명시한다. 제품 기능이 존재한다는 사실과 업계 전체에서 얼마나 보편적으로 사용되는지는 구별한다. 보급률/실제 도입 기업의 검사별 검출률 조사: not found.

## 1. (a) 조작적 정의: 발행 승인, 재검증, 복원을 다른 검사 의무로 정의

### 1.1 산업 표준이 요구하는 산출물

| 출처(저자/기관, 연도, 문서) | 실제 요구·운영 관행 요지 | 우리 그래프에서 검사할 항목 |
|---|---|---|
| VDA Working Group 13, 2023-11-29, Automotive SPICE Process Assessment/Reference Model 4.0, SWE.6 pp.56–57 | 발행 범위에 맞는 검증 수단과 회귀 검증 선택 근거, 실제 결과, 양방향 추적과 내용 일관성 | 요구→시험정의→시험실행→결과, 시험 선택 사유 및 대상 revision |
| VDA WG13, 2023, 같은 문서 SUP.8 pp.81–83 | 형상 항목 식별·상태·기준선·복구와 그 완전성/일관성 | 구성품 목록, graph snapshot/manifest, 소스 버전, 백업에서 실제 복구 가능한지 |
| VDA WG13, 2023, 같은 문서 SUP.10 pp.85–87 | 변경 요청 분석, 영향받는 작업 산출물 및 종결 전 확인 | change→affected product, 승인 근거와 변경 완료 증거 |
| NASA, Software Engineering Handbook Ver D, SWE-052/SWE-053/SWE-191 (웹 문서, 판본 D, 게시연도 not found) | 요구사항 변경 시 설계·코드·시험·문서 영향 확인, 추적 행렬 유지, 중요도에 맞춘 회귀 시험 | 링크 없는 요구, 링크 없는 구현, 영향 범위 누락, 재실행 필요 시험 |
| ISO/IEC JTC 1/SC 7, 2008, ISO/IEC 25012:2008 SQuaRE Data quality model; 2015, ISO/IEC 25024:2015 Measurement of data quality | 구조화 데이터의 품질 특성 및 계측 대상 정의. 시스템 문맥과 사용자 요구에 맞춘 품질 기준 | 품질 의무를 개별 검사로 분해하고 분모 및 사용 맥락을 명시 |
| Nick Crossley(ed.), 2023-07-23, OASIS Standard OSLC Configuration Management 1.0 Parts 1–4 | 변경 집합, 구성 문맥, baseline, 개념 자원과 버전 자원 구분 | stable ID와 정확한 버전, 구성 문맥에 묶인 질의 및 원본 복구 |

표 출처:
- https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf
- https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability
- https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695435/SWE-053%2B-%2BManage%2BRequirements%2BChanges
- https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695526/SWE-191%2B-%2BSoftware%2BRegression%2BTesting
- https://www.iso.org/standard/35736.html ; https://www.iso.org/standard/35749.html
- https://www.oasis-open.org/standards/ ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/os/oslc-config-mgt.html ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/os/config-resources.html

ISO/IEC 25012는 15개 품질 특성을 두 관점으로 나눈다. ISO/IEC 25024의 공식 초록은 품질 수준을 평가하기 위한 공통 수치 구간을 규정하지 않는다고 설명한다. 따라서 이 표준을 근거로 무조건 95% 또는 특정 밀리초 기준을 가져오는 것은 잘못이다. 세부 특성별 원문 식과 조항 전문: not found(유료 원문 미확인). https://www.iso.org/standard/35736.html ; https://www.iso.org/standard/35749.html

자동차 프로세스 평가 모형도 그래프 DB의 SPARQL을 요구하는 것은 아니다. 그 요구를 그래프 읽기 계약으로 옮기는 것은 우리의 설계 선택이다. SEMI/IEC/SAE/ASTM/VDI가 개발 지식 그래프의 발행 직후 내용 질의 묶음이나 보편 탐지율을 구체적으로 정한 직접 대응 규격: not found. 서로 다른 산업의 규격 준수 인증을 주장하지 않는다.

### 1.2 관측 단위 및 판정 시 정보집합

| 관측 단위 | 고유 키(제안) | 발행 시 확인 가능한 근거 |
|---|---|---|
| 발행 1건 | (productID, targetRevision, snapshotID) | 독립 형상목록, 소스 Git SHA, 그래프 IRI, 읽기 결과 |
| 구성 항목 1건 | (conceptID, revision, configurationID) | 승인된 구성 문맥의 원천 항목 |
| 링크 검증 의무 1건 | (sourceID@revision, linkType, targetID@revision, validityProfileVersion) | 양 끝 원문과 관계의 의미 및 판정 규칙 |
| 시험 의무 1건 | (requirementRevision, verificationMeasureID, targetRevision, environmentID) | 선택 근거, 실행 상태 및 결과의 원천 |
| 승인 1건 | (reviewID, approvedDiff/commit, policyVersion) | 리뷰 기록, 대상 변경의 동일성 |
| 근거 복원 의무 1건 | (decisionID, evidenceRole, sourceRevision, digest) | 당시 사용한 원문, 시각, 보존 여부 |
| 재검증 작업 1건 | (changeID, affectedItemRevision, checkID) | 영향 경로, 선택 이유, 검사 결과 |
| 내용 질의 1회 | (checkID, queryVersion, snapshotID, expectedResultVersion) | 대상 graph와 독립 기대 결과, 결과 및 실행 시간 |

표는 D103의 제안 조작화이다. 산업 근거: OSLC 구성 문맥 https://docs.oasis-open-projects.org/oslc-op/config/v1.0/os/config-resources.html ; IBM 링크 유효성 https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.2.0?topic=applications-viewing-changing-link-validity-status ; VDA pp.57,82,86 https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf .

시간 변수(UTC, 시간차는 초 또는 ms): $t_d$ 당시 판정, $t_c$ 원천 기준선 동결, $t_p$ 발행, $t_q$ 조회, $t_o(e)$ 원천 e를 최초로 관측한 시각. $C_d$는 당시 구성 문맥, $C_p$는 현 발행의 구성 문맥. 과거 복원 정보집합 $I_d$는 당시 관측한 원천의 정확한 버전, 원래 판정 규칙·결과·관련 승인·환경 및 보존된 기록만 포함한다. 원천 생성시각이 $t_d$ 이전이라도 수집이 그 이후라면 자동으로 과거의 증거라고 인정하지 않는다. 이 시간 규칙은 D103 제안이다.

OSLC에서는 개념 자원 URL만으로 버전이 결정되지 않기 때문에 Configuration-Context 헤더 또는 oslc_config.context 매개변수로 구성 문맥을 지정한다. 버전 자원 URL을 직접 요청하는 경우와 개념 URL을 요청하는 경우를 구분하고, 연결된 자원을 따라갈 때도 적절한 문맥을 제공한다. 우리 그래프에서 current 별칭에 대해 여러 독립 호출을 하면 다른 구성 문맥으로 섞일 수 있으므로 하나의 불변 snapshot을 고정하고 마지막에 실제 사용자 읽기 경로를 별도 확인한다. https://docs.oasis-open-projects.org/oslc-op/config/v1.0/config-resources.html#configurationContext ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/config-resources.html

### 1.3 네 종류의 판정 상태

- VALID: 당시 결과를 확인했고 현재 구성에 그대로 적용하거나 새로 검증한 근거가 있다.
- SUSPECT: 의미에 영향을 미칠 수 있는 변경이 생겼거나 재사용 판단을 할 정보가 아직 부족하다.
- INVALID: 현재 요구와 근거의 의미 또는 대상 버전이 일치하지 않는다고 확인했다.
- UNKNOWN: 접근 제한, 삭제, 만료, 시간 초과, 검증기 오류 등의 이유로 내용을 판정할 수 없다.

위 이름은 IBM의 링크 유효성 제품 동작에 영감을 받은 D103의 상태 모델이다. IBM의 UI/내부 API의 세부 상태가 완전히 동일하다는 주장은 아니다. IBM ELM은 내용이 관계의 의미에 부합하는지 Valid/Invalid로 판정하며 사람이 검토해야 하는 Suspect, 접근 불능 등의 Unknown을 구분한다. https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.2.0?topic=applications-viewing-changing-link-validity-status

발행 정책(제안): 필수 의무 전체가 VALID이고 snapshot/target 일치가 확인되어야 승격 가능하다. 면제는 면제 승인자, 정책 버전, 범위, 기한이 명시된 별도 기록이어야 한다. 필수 근거의 UNKNOWN을 자동 통과시키지 않는다.

## 2. (b) 현장에서 하는 검증과 지표

### 2.1 C0 — 형상 기준선과 수량·레코드 대조

VDA SUP.8에 따라 기준 형상의 구성 목록 및 상태를 분명히 하는 방식, NASA의 요구사항 추적 행렬, dbt의 SQL 기반 데이터 테스트를 결합하면 독립 원천의 기대 항목을 그래프에서 읽은 항목과 비교할 수 있다. dbt는 null 금지, 고유성, 다른 모델의 참조 존재, 허용 값, 조직별 업무 SELECT 질의로 검증 규칙을 구성할 수 있다. https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability ; https://docs.getdbt.com/docs/build/data-tests

제안 지표(규격의 원문 공식이라고 주장하지 않음):

$$
N_k=|O_k|,\quad \Delta_k=|O_k|-|M_k|,
\quad C_k=100\frac{|O_k\cap M_k|}{|M_k|}.
$$

$k$는 요구/변경/시험/리뷰/판정/산출물 등의 종류, $M_k$는 독립 원천 manifest에서 기대하는 (ID, revision) 집합, $O_k$는 graph query에서 관측한 동일 단위 집합, $N_k$ 및 $\Delta_k$ 단위는 항목 [건], $C_k$ 단위는 %. 누락 $|M_k\setminus O_k|$과 예상 밖 항목 $|O_k\setminus M_k|$을 따로 보고한다. 분모 0은 NA 및 원시 건수 공개. triple 수는 항목 수와 별도 단위 [문장], 결과 행은 [행]으로 나눈다. 10건이 모두 존재한다는 결론은 기대 집합과 항목 동일성까지 일치할 때만 내릴 수 있다.

업무 질의 예시(예시 어휘, manifest의 항목 ID와 sourceRevision을 고정):

~~~sparql
PREFIX ex: <urn:d103:>
SELECT ?id ?rev WHERE {
  GRAPH <urn:d103:independent-manifest:release2> {
    ?id a ex:ExpectedRequirement ; ex:revision ?rev .
  }
  FILTER NOT EXISTS {
    GRAPH <urn:d103:published:release2> {
      ?id a ex:Requirement ; ex:revision ?rev .
    }
  }
}
~~~

반대 방향 질의로 과잉 항목도 구한다. 새로운 판에서 정상적으로 삭제된 산출물을 기존 총수보다 줄었다는 이유만으로 실패 처리하지 않는다. 기대 목록을 그래프 생성기의 출력에서 복사해 만드는 것은 독립 비교가 아니다. 근거: VDA baseline 완전성 및 dbt 관계 검증, 상기 URL. SPARQL 문법 자체는 기존 보고서에서도 다룬 W3C SPARQL 1.1 https://www.w3.org/TR/sparql11-query/ 를 재사용한다.

### 2.2 C1 — 구조(shape), 실제 그래프 및 트랜잭션 관문

| 도구·문서 | 실제 운영 기능 | 해석상 주의 |
|---|---|---|
| Apache Software Foundation, Apache Jena SHACL/Fuseki 공식 문서, rolling | SHACL Core 및 SPARQL constraints, 별도 SHACL endpoint, graph 또는 target 선택 | endpoint는 자동으로 설치되는 것이 아니며 명시 설정 필요. 기본 graph나 union을 잘못 검사하지 않아야 함 |
| Eclipse Foundation, RDF4J SHACL Programming Guide, rolling | 변경 트랜잭션 분석 및 commit 시 검증, 필요한 기존 데이터 조회, Auto/Bulk/Disabled | bulk 전량 검증 및 캐시/병렬 옵션이 성능에 영향. Disabled로 넣은 데이터는 유효하지 않을 수 있음 |
| Ontotext, GraphDB 10.4 SHACL Validation | 별도 shape graph, 캐시·병렬·shape별 실행 시간 로깅 등 | 해당 버전에서는 분리된 data graph를 기본적으로 별개 검증; 하나의 업무 항목을 그래프 여러 개로 쪼갠 경우 검증 범위를 재설계해야 함 |
| Stardog, Data Quality Constraints 및 ICV CLI, rolling | guard mode, VALIDATE GRAPH/대상 노드/shape 선택, 보고 제한 | VALIDATE는 제품 확장 문법. 결과 제한은 전체 결함 수가 아님 |

출처: https://jena.apache.org/documentation/shacl/index.html ; https://rdf4j.org/documentation/programming/shacl/ ; https://graphdb.ontotext.com/documentation/10.4/shacl-validation.html ; https://docs.stardog.com/data-quality-constraints ; https://cooper.stardog.com/docs/stardog-cli-reference/icv/icv-report .

Jena/Fuseki를 사용하는 경우 제안하는 발행 순서: candidate named graph에 적재 → 소비자가 사용하는 읽기 서비스에서 SPARQL 질의 → 별도 shapes graph를 POST해 candidate만 검증 → 검사 결과와 실제 graph IRI/target SHA 확인 → 승격 → current alias가 이 동일한 버전을 반환하는지 확인. Fuseki 공식 문서에 있는 서비스 예시를 D103용으로 바꾸면 다음과 같다. 설정과 인증 및 API base는 환경에 맞게 고정해야 한다.

~~~bash
# 관리자 설정으로 /ds/shacl endpoint가 활성화되었다고 가정.
curl --fail-with-body -sS -X POST \
  -H 'Content-Type: text/turtle' \
  --data-binary @release-shapes.ttl \
  'http://localhost:3030/ds/shacl?graph=urn%3Ad103%3Apublished%3Arelease2'
~~~

응답 HTTP 2xx 자체를 성공 판정으로 읽지 않고 응답 RDF의 conforms와 검증 오류 여부를 읽는다. 그래프가 전혀 없거나 target이 0인 경우는 C0의 독립 기대 목록에서 확인한다. 검증 scope는 data graph, shapes 버전, 추론 설정 및 대상 집합까지 기록한다. https://jena.apache.org/documentation/shacl/index.html ; https://www.w3.org/TR/shacl/

제안 지표: $U$는 기대한 (focus node, shape ID, rule ID) 검사 의무 집합, $X$는 정상 실행한 의무, $V$는 위반한 의무 집합. $Coverage=|X|/|U|$, $ViolationRate=|V\cap X|/|X|$ (무차원; % 변환은 ×100). 보고서에서 여러 행으로 같은 의무가 발생하면 row count와 distinct obligation count를 분리한다. 결과가 잘렸다면 관측 위반 수는 하한으로만 표시한다. RDF4J는 잘림 표시를 지원하며 제한 0은 빈 보고서가 가능하므로 빈 결과만으로 PASS라고 판단하는 구현은 위험하다. https://rdf4j.org/documentation/programming/shacl/#limiting-the-validation-report

### 2.3 C2 — CQ와 내용 일관성: 산업 온톨로지의 실제 운영

EDM Council FIBO 공개 지침은 온톨로지 요소와 변경을 실제 사용 사례의 CQ에 연결하는 방식을 권고한다. 소스는 GitHub에서 RDF/XML로 관리하고 발행 산출물은 RDF/XML·Turtle·JSON-LD 등으로 만들어진다. Production과 Development가 서로 다른 성숙도 범위를 가져 같은 총수를 요구할 이유가 없다. 자동 위생 검사에는 유형이 정의되지 않은 참조, label/definition 누락, 계층 순환, 잘못된 메타데이터 등이 포함된다. 작성자: EDM Council/FIBO Community, 공개 개발 지침(rolling), venue: 프로젝트 공식 개발 문서와 GitHub 저장소. https://spec.edmcouncil.org/fibo/page/development-process ; https://github.com/edmcouncil/fibo/blob/master/CONTRIBUTING.md ; https://github.com/edmcouncil/fibo/blob/master/ONTOLOGY_GUIDE.md

이 사례는 단지 '그래프가 논리적으로 일관됨'을 확인하는 것으로 끝나지 않는다. 어떤 사용 목적이 변경을 요구했는지 연결할 수 있어야 한다는 운영 방법의 근거다. 다만 FIBO의 자동화가 모든 CQ의 정확한 기대 행 집합을 검사하는지, 매 발행마다 실제 소비 endpoint의 조회를 별도로 검증하는지는 not found. 당사 운영 검사에서 추가할 부분이다.

예시 CQ 계약(우리 프로젝트용 제안):

| CQ | 질문 | 기대 결과 단위 |
|---|---|---|
| Q01 | 이 발행에 포함된 요구사항 중 유효 시험과 연결되지 않은 것은? | requirement@revision ID 집합 |
| Q02 | 최신 승인된 변경이 영향 주는 기존 제품과 재검증 의무는? | (changeID, productID@revision, checkID) 행 |
| Q03 | 선택된 시험은 해당 발행 대상에서 통과했는가? | (testID, targetSHA, runID, result) 행 |
| Q04 | 채택 판정의 리뷰·근거·산출물 연결 중 대상 SHA가 다른 것은? | (decisionID, evidenceRole, expectedSHA, actualSHA) 행 |
| Q05 | 지금 표시되는 승인된 제품을 어떤 당시 근거로 복원할 수 있는가? | (decisionID, sourceID, revision, digest, rationaleAnchor) 행 |
| Q06 | 정상 삭제/대체된 레코드의 변경 사유는 존재하는가? | (oldID@rev, changeID, disposition) 행 |

예를 들어 CQ03에서 PASS인 시험 결과가 있더라도 검사한 SHA가 release target과 달라서는 안 된다. 이 기준은 GitHub required check가 최신 commit SHA에서 성공해야 한다는 운영 기능과 VDA 검증 결과의 추적 요구를 결합한 제안이다. https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks ; https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf

~~~sparql
PREFIX ex: <urn:d103:>
SELECT ?measure ?expectedSHA ?run ?actualSHA WHERE {
  GRAPH <urn:d103:independent-manifest:release2> {
    ?measure a ex:RequiredVerification ; ex:targetSHA ?expectedSHA .
  }
  OPTIONAL {
    GRAPH <urn:d103:published:release2> {
      ?run ex:verifies ?measure ; ex:testedSHA ?actualSHA ;
           ex:result ex:Pass .
    }
  }
  FILTER NOT EXISTS {
    GRAPH <urn:d103:published:release2> {
      ?valid ex:verifies ?measure ;
             ex:testedSHA ?expectedSHA ; ex:result ex:Pass .
    }
  }
}
~~~

이 질의는 해당 요구 시험의 정확한 SHA에서 PASS가 하나도 없는 경우를 찾는 제한된 예제다. 필수 환경·검사 버전·시험 실행 허가·승인된 대체 시험 및 결과 만료 등의 실제 계약은 추가해야 한다.

$q$의 독립 기대 결과 집합을 $E_q$, 실제 결과 집합을 $A_q$로 놓고 $Exact(q)=1[A_q=E_q]$, $Coverage_{CQ}=\sum_q Exact(q)/|Q_{req}|$를 정의한다. $Q_{req}$는 사전에 정한 필수 CQ 실행 단위(질의 ID + 매개변수 조합) 집합. 단위는 비율 또는 %. 정상 빈 결과를 허용하는 음성 질의에는 의도적 위반 양성 fixture도 두어 질의가 언제나 0을 반환하는 버그를 잡는다. 업무 CQ와 위생 검사의 원천 근거: https://github.com/edmcouncil/fibo/blob/master/ONTOLOGY_GUIDE.md ; https://docs.getdbt.com/docs/build/data-tests .

### 2.4 C3 — stale은 오래됨 자체가 아니라 검토 대상과 의미의 불일치

가장 직접적으로 참고할 제품은 IBM DOORS Next 7.1.0/ELM이다. 링크 유효성에 영향을 주는 속성을 관리자 설정으로 지정한다. 공식 예시에서 Primary Text, Title, Identifier 등은 영향을 주고 Created On, Creator, Modified On 등은 영향이 없는 항목에 포함된다. 구성이 달라도 해당 프로필과 그 속성값이 동일하면 링크 유효성을 유지할 수 있는 조건을 문서화한다. ELM 7.0.3 이전 버전에서 속성 설정 해석이 달랐다는 주의도 있으므로 검증 규칙 버전이 바뀌는 경우 별도로 평가한다. https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=projects-link-validity

Classic DOORS 9.7.2에서는 연결된 항목이 바뀌면 suspect 표시를 하고, 어떤 속성이 언제 변경되어 의심 상태가 되었는지 표시할 수 있다. 단, 해당 속성의 Affect change dates 설정에 좌우된다. https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors/9.7.2?topic=data-suspect-links-changed-objects ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors/9.7.2?topic=objects-displaying-information-about-suspect-links

이를 판정 근거 링크 $l=(a,r,b)$에 일반화한 제안 식:

$$
Same_l(C_d,C_p)=1[\pi_d=\pi_p]\prod_{x\in\{a,b\}}\prod_{f\in F_\pi(x)}
1[value(x,f,C_d)=value(x,f,C_p)].
$$

$\pi$는 링크 타입과 양 끝 항목의 영향 속성 프로필 버전, $F_\pi(x)$는 해당 항목의 유효성 관련 필드 집합, $C_d,C_p$는 당시/발행 구성 문맥이다. 비교 실패 또는 미관측이면 UNKNOWN. 모든 값은 정규화한 자료형과 원문 의미를 보존하는 비교를 사용한다. 속성 집합이 비어도 자동 VALID로 두지 않고 계약의 유효성을 먼저 확인한다. 기존 VALID를 재사용하는 조건에는 이 식 외에 같은 link type·rule version·필요한 환경·의존 대상·승인 범위가 필요하다. 이것은 IBM 문서의 재사용 아이디어를 가져온 모델이며 제품의 내부 계산식이 아니다.

GitHub의 실제 승인 갱신 정책도 중요한 비교 사례다. protected branch에서 stale approval dismiss 기능을 켜면 리뷰한 diff가 달라질 때 기존 승인을 무효화할 수 있고, 최신 push에 다른 사람이 승인하는 방식도 있다. merge base 변경도 관련된다. required status check는 최신 SHA를 대상으로 해야 한다. 단 GitHub에서 skipped/neutral이 성공으로 인정되는 경우도 있으므로 안전상 필수 D103 검사에는 실제 수행과 성공을 별도로 요구해야 한다. https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches ; https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks ; https://docs.github.com/en/pull-requests/reference/status-checks

시간 신선도는 별도로 측정한다. dbt freshness는 가장 최근 적재 시각과 현재 시각 차를 warn_after/error_after 설정과 비교한다. https://docs.getdbt.com/reference/resource-configs/freshness ; https://docs.getdbt.com/reference/commands/source .

$$
Age(s)=t_q-\max_{e\in s}(loadedAt(e)),\quad
StaleRate=100\frac{|\{l:state(l)=SUSPECT\}|}{|L_{req}|}.
$$

$Age$는 소스 s의 적재 시간 지연 [초, 시간 또는 일로 통일], $L_{req}$는 현 발행에서 반드시 판정할 링크 의무, StaleRate [%]. 단, 최신 적재 항목 하나가 존재한다고 모든 기대 레코드가 최신이라는 뜻은 아니다. 시간 신선도와 항목별 revision/diff 일치 여부를 별도 기록한다. OLD-but-valid(오래되었으나 동일한 승인 범위), SUSPECT, 실제 확인한 INVALID 및 UNKNOWN을 각각 집계한다.

### 2.5 C4 — 판정 기록의 복원: 증거의 존재와 판정 재현은 다름

GitLab의 JUnit 보고서 문서는 시험 결과 파일이 job 성공/실패 자체를 결정하지 않으며, 두 브랜치 비교에서 새 실패/기존 실패/해결 등을 보여준다. 만료된 report artifact나 중복 시험 이름으로 실제 결과가 표시되지 않을 수 있다. https://docs.gitlab.com/ci/testing/unit_test_reports/

GitHub Actions 산출물과 로그는 보존 기간이 있으며, GitHub의 현재 Enterprise 문서는 2026-10-01 이후 체크·workflow run·commit status에도 해당 정책이 적용된다고 설명한다. 따라서 오래된 판단의 근거 URL만 보존하면 나중에 조회할 수 없게 되는 상황을 고려해야 한다. https://docs.github.com/en/enterprise-cloud%40latest/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository

GitHub artifact attestation은 바이너리 등의 빌드 출처를 확인하는 기능이며 오프라인 검증 절차도 제공한다. 현재 문서에서 private/internal repo의 가용성은 Enterprise Cloud 조건을 갖는다. https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations ; https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/verify-attestations-offline

제안 감사 구조:

| 필드 | 원천과 요구 |
|---|---|
| decisionID/revision, outcome | 당시 확정한 판정 원문 및 정책 버전 |
| sourceID, sourceRevision, exact URI | Git blob/commit, 요구사항 revision, 시험 run, 리뷰 객체 |
| sourceDigest, digestAlgorithm | 원본 바이트 및 정규화 방식 고정 |
| sourceObservedAt, decisionTime, targetRevision | 당시 알려진 정보인지 확인 |
| archivedURI, access policy, retention deadline | URL 소실·권한 변경을 견디는 승인된 보존 |
| rationaleAnchor, reviewerID, verificationMeasure | 결정의 원문 위치와 사용한 실제 근거 |
| validForTarget, revalidationReason | 현재 적용성과 과거 판정 상태 분리 |
| toolVersion, query/shape version, result digest | 동일 계약 재검증을 위한 환경 |

권고 지표:

$$
R_{source}=\frac{\sum_{d\in D}\sum_{e\in E_d}1[read(e)\land hashMatch(e)\land observedAt(e)\le t_d]}{\sum_{d\in D}|E_d|},
$$

$$
R_{decision}=\frac{|\{d\in D: allEvidenceOK(d)\land recordRecovered(d)\}|}{|D|}.
$$

$D$는 사전에 선정한 감사 판정 집합 [건], $E_d$는 결정당 필수 근거 역할/버전 의무 [건]; $R_{source}$는 근거 의무 단위, $R_{decision}$은 판정 단위의 비율. 분모 0은 NA. hashMatch는 기대 digest와 실제 읽은 원본의 digest 일치. recordRecovered는 판정 상태·이유 원문·당시 대상 및 규칙을 복구했다는 의미이며, 인간이 생각한 모든 이유를 알아냈다는 의미가 아니다. 결정적 규칙이라면 원천을 독립 읽어 다시 계산한 결과가 같아야 하는 별도 replay 지표를 둔다. LLM 설명을 다시 생성했다고 원래 인간 리뷰 의사결정을 복원했다고 하지 않는다. 이러한 식은 위 제품의 보존 및 출처 검증과 OSLC baseline에서 유도한 D103 설계다. 직접적인 인간 판정 재현의 실무 정량 근거: not found.

### 2.6 C5 — 변경 후 선택적 재검증

VDA SWE.6.BP2는 발행 범위에 맞는 검증 선택과 회귀 검증 선택 근거를 다룬다. NASA SWE-191도 변경 영향 분석과 시험 선택을 연결한다. IBM은 변경 의미를 기준으로 재검토 대상 링크를 설정한다. RDF4J는 트랜잭션 변경과 기존 영향을 받을 데이터를 기반으로 shape 검증 계획을 만든다. 각각 다른 층의 선택을 하는 것으로 동일한 알고리즘이 아니다. https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695526/SWE-191%2B-%2BSoftware%2BRegression%2BTesting ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=projects-link-validity ; https://rdf4j.org/documentation/programming/shacl/

제안: 변경 필드 집합 $\Delta$와 항목-검사 의존 관계 $Dep$를 두고 영향 폐쇄 $A=Reach_{Dep}(\Delta)$를 만든다. 후보 검사 집합 $K_{sel}=\{k: Dep(k)\cap A\ne\varnothing\}\cup K_{always}$에서 $K_{always}$는 발행 동일성, manifest 및 정책/shape 버전 등 항상 실행할 검사다. 새 타입, shape/질의 변경, 의존 링크 누락, 소스 cutoff 변경, 추론 설정 변경 및 집계 질의의 전역 의존성을 확인할 수 없으면 전체 검사를 한다. 선택 근거, 실행하지 않은 검사와 재사용 근거를 기록한다.

$$
Saving=1-\frac{T_{select}}{T_{full}},\quad
Miss_{select}=|F_{full}\setminus F_{select}|.
$$

$T$는 동일 스냅숏·동일 환경의 end-to-end 검증 시간 [ms 또는 s], $F$는 발견한 독립 결함 ID 집합 [건]. $T_{full}>0$에서 절감률 계산. 전체 검사가 잡지 못한 결함은 선택 검사 비교만으로 드러나지 않으므로 독립 오라클과 함께 평가한다. $Miss_{select}>0$이면 선택 검사 안전성 채택 조건을 충족하지 못한다. 실프로젝트의 안전한 절감 비율/적정 변경 영향 범위: not found.

## 3. (c) 현장에서 쓰이는 수치: 성능 수치, 설정값, 공정 평가 등급을 분리

| 수치(출처 기관/연도/문서) | 단위·분모 | 측정/설정 조건 및 해석 |
|---|---|---|
| VDA WG13 2023, Automotive SPICE 4.0 Table 17: N 0–15%, P >15–50%, L >50–85%, F >85–100% | 평가하는 프로세스 속성의 달성도, 서열 척도 | 개별 그래프 레코드 일치율이나 결함 recall의 기준 아님. https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf (p.20) |
| ISO/IEC 25012 2008: 품질 특성 15개 | 특성 [개] | 품질 모델의 구분. 측정의 합격값 아님. https://www.iso.org/standard/35736.html |
| ISO/IEC 25024 2015: 보편 품질 점수 구간 미규정 | not found | 사용자 요구와 시스템 문맥에 따라 정의. https://www.iso.org/standard/35749.html |
| dbt source freshness 예제: 기본 warn 12 h/error 24 h, orders warn 6 h/error 12 h | 가장 최근 적재 후 경과 [시간] | 제품 사용법의 설정 예시. 실제 기업의 성능/권고 SLA가 아님. https://docs.getdbt.com/reference/commands/source |
| RDF4J 보고 제한 기본값: 전체 1,000,000, 제약 component별 1,000; -1 무제한, 0 빈 보고 | report 결과 [건] | 정확한 검출 건수 측정 때 잘림 여부 확인. https://rdf4j.org/documentation/programming/shacl/ |
| Stardog VALIDATE 예제 LIMIT 100, LIMIT PER SHAPE 1 | 위반 결과 [건/보고, 건/shape] | 요약 제한 예시이지 측정값 또는 모든 shape의 검증 완료 보증이 아님. https://docs.stardog.com/data-quality-constraints |
| Håvard Ottestad, 2019-04-16, Eclipse rdf4j-dev 메일링리스트, RDF4J 3.0.0-SNAPSHOT: 약 500,000 DCAT triple 검증 약 6 s | triple [개], 경과 [s]; 개발자 단일 보고 | MemoryStore, IsolationLevels.NONE, RDFS 추론 불필요한 조건 및 당시 laptop. shape 정확한 수/CPU/반복/오차/실측 p95는 not found. 원격 서비스에 그대로 이전 불가. https://www.eclipse.org/lists/rdf4j-dev/msg01066.html |
| GitHub Actions 보존 기본 90일; public 1–90일, private/internal 1–400일 | 항목 보존 [일] | Enterprise 정책 및 실제 저장소 설정에 따라 제한. 기존 기록에 소급 적용되지 않을 수 있음. https://docs.github.com/en/enterprise-cloud%40latest/admin/enforcing-policies/enforcing-policies-for-your-enterprise ; https://docs.github.com/en/enterprise-cloud%40latest/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository |
| GitLab 단위시험 보고서: 개별 JUnit 30 MB 미만, job 내 합계 100 MB 미만; 기본 branch 최근 14일 실패 집계 표시 | 파일 크기 [MB], 시간 [일] | 중복 test 이름·만료·크기 제한으로 결과 누락 가능. https://docs.gitlab.com/ci/testing/unit_test_reports/ |
| FIBO 2025Q4 release note: CorporateBodies에 통합된 Corporations의 폐기 예정 요소를 적어도 3분기 보존한다고 명시 | 분기 [quarter] | 해당 릴리스의 변경 관리 정책 예. 범용 stale TTL 아님. https://github.com/edmcouncil/fibo/releases |
| FIBO 가이드: 각 ontology 요소 및 그 변경을 적어도 하나의 사용 사례 CQ에 연결하는 권고 | CQ [개/요소] | TBox 운영 규칙이지 ABox 실증 커버리지나 결함 검출률 아님. https://github.com/edmcouncil/fibo/blob/master/ONTOLOGY_GUIDE.md |

RDF4J의 옛 단일 측정은 해당 설정에서 대략 83,333 triples/s(500,000/6의 단순 몫)이라는 규모를 짐작하게 한다. 복잡한 JOIN/shape 수·위반 수·검증 보고 물질화·스토리지·캐시·추론 여부·CPU/메모리·동시성·네트워크가 달라지면 이 값을 적용하지 않는다. 이는 처리량의 단순 환산이며 공급자가 검증한 제품 SLA가 아니다. https://www.eclipse.org/lists/rdf4j-dev/msg01066.html

### 3.1 전이할 수 있는 것과 없는 것

확립된 사실은 해당 표준의 품질 요구 및 제품의 기능이다. 실무에서 가져올 수 있는 것은 (1) 변경 기준선과 영향 추적, (2) 내용과 링크 존재를 구별, (3) 최신 SHA와 승인·시험 일치, (4) source retention 설정, (5) 후보 graph의 명시적 검증과 보고이다. 직접 전이할 수 없는 것은 프로세스 성숙도 숫자를 그래프 합격률로 치환하는 것, 제품 튜토리얼 warn/error 값을 운영 SLA로 복사하는 것, 한 개발자의 laptop 시험을 운영 성능 보증으로 삼는 것이다. 근거는 위 수치표의 각 URL.

특히 실사용 D103과 같은 요구→변경→시험→리뷰→판정→발행 그래프에서 per-check 결함 검출률, 운영 p50/p95 지연, 실제 감사에서 원천 복원 성공률, 선택 검증과 전량 검증 간 누락 차이, 보편적인 허용 stale 기간: **not found**. 벤더 기능 문서에서는 이런 독립 비교를 확인하지 못했다.

## 4. (d) 공개 검증 자료: 실제 버전 그래프와 의도적으로 잘못 만든 발행

### 4.1 FIBO: 가장 직접적인 산업 공개 자료

EDM Council/FIBO는 공개 RDF 소스와 분기별 릴리스, PR 변경 이유와 리뷰, 테스트 가이드를 제공한다. 2026Q1 release note에 FND-398(계정 과목 체계 정의), PR #2198이 명시되어 있다. PR 공개 기록에는 Elisa Kendall의 변경 설명, 수정 후 재검토, 여러 리뷰가 보인다. 캐시된 PR 페이지 자체의 상태는 Open이었으므로 그 페이지를 최신 merge 상태의 증거로 해석하지 않고, 릴리스 태그의 실제 RDF 파일을 별도로 확인했다. https://github.com/edmcouncil/fibo/pull/2198 ; https://github.com/edmcouncil/fibo/releases

공개 파일 네 개를 GitHub 플러그인으로 직접 읽어 아래 blob SHA 및 owl:versionIRI를 확인했다. 소스 원문의 표준 링크와 버전 태그를 모두 기재한다. 데이터의 특정 영역만 투영한 실험은 §5에 설명한다.

| 역할 | 공개 원본 URL | 확인한 blob SHA | owl:versionIRI |
|---|---|---|---|
| 개발 구판 | https://github.com/edmcouncil/fibo/blob/master_2025Q4/FBC/ProductsAndServices/ClientsAndAccounts.rdf | 4cf788595d3614dca99c0dac7ec5458b21126370 | https://spec.edmcouncil.org/fibo/ontology/FBC/20251201/ProductsAndServices/ClientsAndAccounts/ |
| 개발 신판 | https://github.com/edmcouncil/fibo/blob/master_2026Q1/FBC/ProductsAndServices/ClientsAndAccounts.rdf | 4e3c174c2c827444130e351a33d04745bce6c6e7 | https://spec.edmcouncil.org/fibo/ontology/FBC/20260301/ProductsAndServices/ClientsAndAccounts/ |
| 보류 구판 | https://github.com/edmcouncil/fibo/blob/master_2025Q3/BE/LegalEntities/CorporateBodies.rdf | dac1ae86f13c6a023d3b0588751fc5d3a745b22f | https://spec.edmcouncil.org/fibo/ontology/BE/20251001/LegalEntities/CorporateBodies/ |
| 보류 신판 | https://github.com/edmcouncil/fibo/blob/master_2025Q4/BE/LegalEntities/CorporateBodies.rdf | d7a5cce3dff67a381273179ec219e34a28b5fd47 | https://spec.edmcouncil.org/fibo/ontology/BE/20251002/LegalEntities/CorporateBodies/ |

원본 다운로드(태그 고정): https://raw.githubusercontent.com/edmcouncil/fibo/master_2025Q4/FBC/ProductsAndServices/ClientsAndAccounts.rdf ; https://raw.githubusercontent.com/edmcouncil/fibo/master_2026Q1/FBC/ProductsAndServices/ClientsAndAccounts.rdf ; https://raw.githubusercontent.com/edmcouncil/fibo/master_2025Q3/BE/LegalEntities/CorporateBodies.rdf ; https://raw.githubusercontent.com/edmcouncil/fibo/master_2025Q4/BE/LegalEntities/CorporateBodies.rdf . 위 raw URL은 해당 태그 경로에서 구성한 재현용 접근 주소이며 이 환경의 curl은 DNS 실패했다. 파일 내용은 GitHub connector의 원본 텍스트로 열었다.

접근 조건: 공개 소스 저장소; FIBO 코드의 MIT License(2020 EDM Council)와 저작권 표시 조건은 https://github.com/edmcouncil/fibo/blob/master/LICENSE 에 명시. 개별 ontology 헤더/import된 외부 OMG 등의 라이선스는 재배포 전 별도 확인. FIBO의 공식 발행 제품과 GitHub 소스는 다른 산출물일 수 있고 source RDF/XML 파일 하나는 import closure를 포함하는 전체 생산 그래프가 아니다. 원본 파일을 이 보고서에 통째로 재배포하지 않고 링크 및 작은 데이터 항목만 기재했다.

실제 구판은 과거의 정상 자료다. 신판 기대 조건으로 의도적으로 제출한 경우에만 stale 결함으로 라벨링한다. 구판의 역사적 판정 유효성을 부정하지 않는다. 신판에서 versionIRI만 옮겨온 부분 적재, 동일 건수의 잘못된 상위 클래스 관계, label 삭제 후 무관 문장 삽입 등의 변형은 본 보고서가 설계한 결함이며 FIBO가 실제로 그런 오류를 발행했다고 주장하는 것이 아니다.

### 4.2 인접 산업 공개 검증 자료

| 자료 | 접근 및 조건 | 장점과 제한 |
|---|---|---|
| FIBO 가이드의 SPARQL 위생 테스트 | https://github.com/edmcouncil/fibo/blob/master/ONTOLOGY_GUIDE.md ; https://github.com/edmcouncil/fibo/tree/master/etc/testing/hygiene_parameterized ; MIT 저장소. 버전 고정 권장 | 산업 도메인의 실제 규칙을 재사용할 수 있다. 개발과 production 범위가 다르고 전체 D103 결정 그래프의 정답 자료는 아님. 공식 stale/incomplete mutant 모음은 not found. |
| buildingSMART IDS 공개 IFC/IDS 쌍 | https://github.com/buildingSMART/IDS/blob/development/Documentation/ImplementersDocumentation/developer-guide.md ; https://github.com/buildingSMART/IDS/tree/development/Documentation/ImplementersDocumentation/TestCases ; https://github.com/buildingSMART/IDS/releases . 공개 접근; 파일별 이용·재배포 조건은 추가 확인 필요 | 산업 정보 요구에 대해 모델 검사 제품이 맞춰야 하는 테스트 쌍. IFC/IDS는 RDF snapshot benchmark가 아니며 도메인 외부 데이터 및 CDE 최신 도면 일치 검사 등은 IDS 1차 범위 밖임. https://github.com/buildingSMART/IDS/blob/development/Documentation/UserManual/specifications.md |
| Brick Schema validation 문서 | https://brickschema.readthedocs.io/en/latest/validate.html . 문서 공개; 실제 그래프의 라이선스·버전별 결함 fixture는 이번 검색에서 not found | 빌딩 그래프에 기본 및 사용자 shape를 적용하는 구현 참고. 개발 판정 그래프나 공식 stale benchmark는 아님. |

건설 분야의 IDS는 기본 정보 요구를 계약과 검증 쌍으로 나눈다는 점에서 실무적으로 참고할 수 있다. 다만 모델 밖의 최신 도면, 물리적 시공 상태 등의 검사는 별도의 도구를 요구한다는 공식 한계가 있으며, 이것은 그래프 자체의 통과와 외부 원천 진실 검증을 분리할 이유다. https://github.com/buildingSMART/IDS/blob/development/Documentation/UserManual/specifications.md

결론: 공개 버전 그래프는 FIBO로 확보했다. 공개 산업 그래프와 그 버전별 원천 파일을 바탕으로 **의도적으로 stale/incomplete로 만든 발행**은 재현 가능하다. 다만 공급자가 정답 라벨을 붙여 배포한 개발 변경·시험·리뷰·판정 전체의 의도적 결함 그래프 세트, 완전한 생산 endpoint의 오류 주입과 검사별 실측 지연을 제공하는 공개 통합 자료는 not found. 기존 보고서의 학술 자료는 여기서 재열거하지 않는다.

## 5. (e) 재현 비교 — 실제 FIBO 릴리스에서 읽은 문장의 작은 투영으로 실행

### 5.1 비교 설계와 독립성 한계

기존 보고서의 합성 개발 의사결정 그래프 대신 공개 산업 온톨로지의 실제 구판/신판 파일에서 확인한 클래스, 직접 상위 클래스 첫 번째 명시 IRI, label, ontology versionIRI의 투영을 사용한다. 원본에 다른 상위 클래스, restriction, 주석 및 import가 존재하지만 여기서는 제외했다. 원본 전체 RDF/XML 파싱, 외부 imports, FIBO 공식 hygiene suite 또는 실제 SHACL 엔진은 실행하지 않았다. shape 검사는 한 가지 label minCount 제약에 해당하는 SPARQL 위반 질의이며 SHACL 전체 적합성 결과가 아니다. 컨테이너 네트워크 DNS 실패로 원본 다운로드·원문 파싱을 자동화하지 못해 GitHub에서 읽은 작은 투영을 코드에 명시했다.

- 개발 split: 2025Q4→2026Q1 ClientsAndAccounts. 구판에 LedgerAccount가 있고 신판에 ChartOfAccounts와 LedgerAccountClassifier가 있다.
- 보류 split: 2025Q3→2025Q4 CorporateBodies. 구판에 BenefitCorporation이 있고 신판에 BoardAgreement와 JointStockCompany가 추가되었다.
- 소스 oracle: §4의 네 개 원본에서 읽은 클래스 ID/label/직접 부모 및 versionIRI. 기대 행은 변형 생성 전 동결한다. 그래프와 oracle이 같은 소스의 추출값에 기반하고 동일 연구자가 설계·실행하므로 독립적인 blind holdout은 아니다. 다른 분야의 파일에 동일한 일반 질의를 적용한 모듈 보류 시험으로 해석한다. 실제 결함 분포 대표성 및 독립 사람 감사 결과는 not found.

FIBO 문서의 실제 위생 검사와 내용 CQ 관행이 방법의 참고이며, 이 미니 실험은 FIBO 공식 검증 도구의 성능 측정이 아니다. https://github.com/edmcouncil/fibo/blob/master/ONTOLOGY_GUIDE.md

### 5.2 검사 및 변형 정의

| 검사 | 내용 | 통과 |
|---|---|---|
| N (baseline) | 전체 triple 수 | 기대 11과 일치 |
| S (shape proxy) | 선언된 owl:Class에 label이 없는지 | 위반 행 0 |
| C (내용 CQ) | 클래스와 첫 직접 부모 IRI의 pair 집합 | 동결한 기대 pair와 정확 일치 |
| V (version) | ontology versionIRI | 기대 신판 값 1개와 정확 일치 |
| E (source) | class-label pair 집합 | 원천 투영 기대 집합과 정확 일치 |

N의 11은 본 실험 투영에서 class당 3문장(타입, label, 상위 관계)×3 class + ontology 2문장(타입, versionIRI)이다. FIBO 전체 자료의 총수라는 뜻이 아니다. E는 원문 파일에서 추출한 label 내용 대조이고 실운영 원문 fetch/digest/replay 비용은 포함하지 않는다.

각 split에 다음 7종을 생성한다. clean은 신판 투영, old는 구판 투영(신판 제출), partial-new-header는 구판의 클래스 내용에 신판 header만 대체, missing-label-balanced는 label 한 문장을 삭제하고 무관 주석 한 문장을 넣어 건수를 유지, wrong-parent는 두 번째 클래스의 부모를 첫 클래스의 부모로 교체, stale은 신판 내용에 구판 versionIRI, label-drift는 두 번째 클래스 label을 첫 번째 클래스 label로 교체한다. clean 2건, 결함 12건(각 split 6건). 여러 종류의 실제 결함을 무작위 추출한 통계 표본이 아니라 지정한 변형의 사례 단위이다.

### 5.3 실제 실행 결과

실행 환경 Python 3.13.5, RDFLib 7.5.0, x86_64 로컬 컨테이너. SPARQL prepareQuery 사용. 아래 1=결함 검출, 0=불일치 미검출. 측정 자료는 이번 채팅에서 실행한 코드와 §4의 공개 원천에 기반한다.

| split | case | triple 수 | N | S | C | V | E |
|---|---|---:|---:|---:|---:|---:|---:|
| dev | clean | 11 | 0 | 0 | 0 | 0 | 0 |
| dev | old | 5 | 1 | 0 | 1 | 1 | 1 |
| dev | partial-new-header | 5 | 1 | 0 | 1 | 0 | 1 |
| dev | missing-label-balanced | 11 | 0 | 1 | 0 | 0 | 1 |
| dev | wrong-parent | 11 | 0 | 0 | 1 | 0 | 0 |
| dev | stale | 11 | 0 | 0 | 0 | 1 | 0 |
| dev | label-drift | 11 | 0 | 0 | 0 | 0 | 1 |
| hold | clean | 11 | 0 | 0 | 0 | 0 | 0 |
| hold | old | 5 | 1 | 0 | 1 | 1 | 1 |
| hold | partial-new-header | 5 | 1 | 0 | 1 | 0 | 1 |
| hold | missing-label-balanced | 11 | 0 | 1 | 0 | 0 | 1 |
| hold | wrong-parent | 11 | 0 | 0 | 1 | 0 | 0 |
| hold | stale | 11 | 0 | 0 | 0 | 1 | 0 |
| hold | label-drift | 11 | 0 | 0 | 0 | 0 | 1 |

| 단독/누적 검사군 | 결함 중 검출 TP / 12 | 누락 FN / 12 | clean의 오탐 FP / 2 | recall |
|---|---:|---:|---:|---:|
| N baseline | 4 | 8 | 0 | 33.33% |
| S 단독 | 2 | 10 | 0 | 16.67% |
| C 단독 | 6 | 6 | 0 | 50.00% |
| V 단독 | 4 | 8 | 0 | 33.33% |
| E 단독 | 8 | 4 | 0 | 66.67% |
| N+S | 6 | 6 | 0 | 50.00% |
| N+S+C | 8 | 4 | 0 | 66.67% |
| N+S+C+V | 10 | 2 | 0 | 83.33% |
| N+S+C+V+E | 12 | 0 | 0 | 100.00% |

여기서 TP는 해당 검사가 한 개 이상 위반을 발견한 결함 케이스 수, FN은 결함인데 불일치 미검출인 케이스 수, FP는 정상 케이스를 결함으로 판정한 수이다. recall=TP/(TP+FN), clean false-positive rate=FP/2. UNKNOWN 없음. 개발 6/6, 별도 모듈 보류 6/6을 결합 검사로 검출했다. baseline 대비 결합 검사 차이는 8/12=66.67 percentage points. 이 표본의 100%는 검사 정의에 맞춰 만든 12개 변형에 국한된다. S의 targetClass가 누락된 클래스 자체를 찾지 못하고, versionIRI 검사 V만으로 부분 적재를 찾지 못하며, count를 보존하는 관계 치환이 C에서 발견된다는 실무적 반례를 확인했다.

### 5.4 검사별 지연

14개 그래프에 각 검사 5개를 각각 30회 실행, 검사마다 420회, 전체 2,100회. seed 103으로 순서를 섞었다. prepared query 평가, 결과 set 물질화 및 기대값 비교를 perf_counter_ns로 측정하고 1,000,000으로 나누어 ms로 변환했다. 그래프 생성, 원문 읽기, 질의 컴파일, 네트워크, 원격 저장소, 업로드, 로그 저장, 실제 SHACL 엔진, CI 재실행은 제외한다. warm in-memory 측정이고 하드웨어 부하를 독립 통제하지 않았다.

| 검사 | 실행 횟수 | p50 (ms) | p95 (ms, nearest rank) |
|---|---:|---:|---:|
| N | 420 | 0.121 | 0.149 |
| S | 420 | 0.158 | 0.207 |
| C | 420 | 0.094 | 0.119 |
| V | 420 | 0.051 | 0.069 |
| E | 420 | 0.099 | 0.125 |

p95는 오름차순 실행 시간 $T_{(\lceil0.95n\rceil)}$, $n=420$. 각 검사의 latency 반복 횟수를 독립 결함 표본 수로 해석해서는 안 된다. 개별 p95 합은 전체 pipeline p95가 아니다. 실제 production graph의 지연과 full/selected 비교는 미실행, not found. 실제 운영에서는 cold/warm 각각의 wall-clock과 전체 발행 관문 시간을 따로 측정한다. 직접 수치의 재현 근거는 다음 코드, 공개 원문 URL은 §4.1. RDFLib prepared SPARQL 문서: https://rdflib.readthedocs.io/en/stable/intro_to_sparql/#prepared-queries .

### 5.5 재현 코드 전문

아래 코드를 d103_practice.py로 저장하고 Python 3.13.5 및 rdflib==7.5.0 환경에서 실행. 원본의 네 개 파일 URL/blob SHA는 §4.1이며, 코드는 원문에서 직접 확인한 투영값만 담고 있어 네트워크 없이 실행할 수 있다. 재현할 때 원천 파일을 별도 내려받아 label, 명시적 직접 부모, versionIRI를 대조한다. 시간은 환경에 따라 달라진다. 데이터 출처: EDM Council, MIT License © 2020, https://github.com/edmcouncil/fibo/blob/master/LICENSE ; 원본 전체 파일은 §4.1 참조.

~~~python
from rdflib import Graph, URIRef as U, Literal as L, RDF, RDFS, OWL
from rdflib.plugins.sparql import prepareQuery
from time import perf_counter_ns
from statistics import median
from math import ceil
import random, platform, rdflib
B='https://spec.edmcouncil.org/fibo/ontology/'
F=B+'FBC/ProductsAndServices/ClientsAndAccounts/'
C=B+'BE/LegalEntities/CorporateBodies/'
D=[('LedgerAccount','ledger account',F+'Account'),
   ('ChartOfAccounts','chart of accounts',
    B+'FND/Arrangements/Documents/FinancialRecord'),
   ('LedgerAccountClassifier','ledger account classifier',
    'https://www.omg.org/spec/Commons/Classifiers/Classifier')]
H=[('BenefitCorporation','benefit corporation',
    C+'NotForProfitCorporation'),
   ('BoardAgreement','board agreement',
    B+'BE/LegalEntities/FormalBusinessOrganizations/OrganizationCoveringAgreement'),
   ('JointStockCompany','joint stock company',
    B+'BE/LegalEntities/LegalPersons/BusinessEntity')]
P=[('dev',F,F.replace('/FBC/','/FBC/20260301/'),
    F.replace('/FBC/','/FBC/20251201/'),D),
   ('hold',C,C.replace('/BE/','/BE/20251002/'),
    C.replace('/BE/','/BE/20251001/'),H)]
Q={k:prepareQuery(v) for k,v in {
'N':'SELECT (COUNT(*) AS ?n) WHERE {?s ?p ?o}',
'S':'SELECT ?s WHERE {?s a <http://www.w3.org/2002/07/owl#Class> . FILTER NOT EXISTS {?s <http://www.w3.org/2000/01/rdf-schema#label> ?l}}',
'C':'SELECT DISTINCT ?s ?p WHERE {?s a <http://www.w3.org/2002/07/owl#Class>; <http://www.w3.org/2000/01/rdf-schema#subClassOf> ?p}',
'V':'SELECT ?v WHERE {?s a <http://www.w3.org/2002/07/owl#Ontology>; <http://www.w3.org/2002/07/owl#versionIRI> ?v}',
'E':'SELECT DISTINCT ?s ?l WHERE {?s a <http://www.w3.org/2002/07/owl#Class>; <http://www.w3.org/2000/01/rdf-schema#label> ?l}'}.items()}

def graph(p, mode):
    _,base,new,old,rows=p; g=Graph(); o=U(base)
    g.add((o,RDF.type,OWL.Ontology))
    g.add((o,OWL.versionIRI,U(old if mode in ('old','stale') else new)))
    for n,l,parent in (rows[:1] if mode in ('old','partial-new-header') else rows):
        g.add((U(base+n),RDF.type,OWL.Class))
        g.add((U(base+n),RDFS.label,L(l)))
        g.add((U(base+n),RDFS.subClassOf,U(parent)))
    n,l,parent=rows[1];s=U(base+n)
    if mode=='missing-label-balanced':
        g.remove((s,RDFS.label,None))
        g.add((o,RDFS.comment,L('mutation filler')))
    if mode=='wrong-parent':
        g.set((s,RDFS.subClassOf,U(rows[0][2])))
    if mode=='label-drift':
        g.set((s,RDFS.label,L(rows[0][1])))
    return g

def check(p,g,k):
    _,base,new,old,rows=p; a=set(map(tuple,g.query(Q[k])))
    if k=='N':return a!={(L(2+3*len(rows)),)}
    if k=='S':return bool(a)
    if k=='C':return a!={(U(base+n),U(parent)) for n,l,parent in rows}
    if k=='V':return a!={(U(new),)}
    if k=='E':return a!={(U(base+n),L(l)) for n,l,parent in rows}

modes=['clean','old','partial-new-header','missing-label-balanced',
       'wrong-parent','stale','label-drift']
fixtures=[(p,m,graph(p,m)) for p in P for m in modes]
for p,m,g in fixtures:
    print(p[0],m,len(g),*[int(check(p,g,k)) for k in Q])

work=[(i,k) for _ in range(30)
      for i in range(len(fixtures)) for k in Q]
random.Random(103).shuffle(work)
times={k:[] for k in Q}
for i,k in work:
    p,m,g=fixtures[i]
    t=perf_counter_ns()
    check(p,g,k)
    times[k].append((perf_counter_ns()-t)/1e6)
print(platform.python_version(),rdflib.__version__,platform.machine())
for k,t in times.items():
    t=sorted(t)
    print(k,len(t),round(median(t),3),
          round(t[ceil(.95*len(t))-1],3))
~~~

### 5.6 실제 개발 저장소에서 재현해야 할 비교

다음은 사전 실험 계약 제안이지 실제 결과가 아니다. 실제 그래프와 독립 Git/CI/리뷰 원장에서 정답을 별도 생성한다. source_revision의 동일성, 요구→검증 의무의 목록, 판정의 원문 anchor와 실제 digest를 확보한다. 익명화 및 접근 조건을 정하고 변경 건 단위로 개발·보류 split을 분리한다. 초기 규칙 작성에 쓰지 않은 발행 버전을 독립 검토자가 보류한다.

| 실험군 | 검사 | 비교 목적 |
|---|---|---|
| B0 | 현재 운영 발행 방식과 건수/HTTP 상태 baseline | 현행 효과 |
| B1 | B0 + ID·version·shape | 누락과 구조 결함 |
| B2 | B1 + 업무 CQ 및 원천 내용 | 관계·근거 의미 검증의 추가 효과 |
| B3 | B2 + source archive/decision recovery 및 전량 영향 검사 | 완전한 정의된 검사 계약 |
| B4 | B3와 동일 계약을 선택적 실행, 재사용 근거 기록 | 선택 누락과 지연 절감 |

실제 정상 승인 삭제, 단순 문구 변경, 요구사항 본문 변경, 시험 대상 SHA 교체, 최신 표기만 바꾼 구판, 실제 graph 없음, 다른 graph alias, 검사 결과 잘림, 접근 권한 제거, artifact 만료, 무관 리뷰로 연결, 실패 시험을 통과로 변조, 원천과 manifest 동시 오염을 각각 넣는다. 원천과 manifest 동시 오염은 같은 신뢰 경계에 있으면 탐지가 불가능할 수 있는 별도 반례다. 비교하는 결함의 단위는 원천상 정의된 defectID로 고정하고 같은 결함이 여러 검사에서 보고되면 중복 합산하지 않는다.

각 군은 같은 입력 snapshot으로 paired 실행한다. 매 검사별 시작/종료 시간, timeout, 검사 범위, raw 결과 건수, distinct 결함, 잘림, UNKNOWN, 운영 오류를 저장한다. query execution 시간뿐 아니라 소스 읽기·보고 저장·승격까지 포함한 end-to-end wall-clock을 구분한다. dev에서 threshold 및 CQ를 결정한 후 held-out case에 고정 적용한다.

사전 무효화 조건(우리 사례에 제안; 사용자 확정 기준은 아님):

1. 필수로 지정한 결함 유형이 독립 보류 케이스에서 하나라도 PASS라면 해당 검사 계약의 충분성 주장은 기각.
2. 원천을 읽지 못했거나 shape report가 잘렸는데 실제 위반 전체를 검증했다고 주장한다면 구현 무효.
3. B4가 B3의 확인된 결함을 놓치면 선택 검증 안전성은 기각. 절감률이 양수여도 안전성에 우선하지 못한다.
4. 합법적인 정상 삭제 또는 기존 근거 재사용을 계속 오류 처리하면 발행 정책 및 영향 프로필을 수정.
5. 누락 근거를 LLM 설명이나 추정으로 채워 R_decision을 올리면 감사 지표 무효.
6. 실운영의 사전 정의 latency/SLA를 만족하지 못하거나 선택 검사로 검증 시간이 줄지 않으면 성능 목표 채택 보류. 실제 허용 시간 수치는 not found/사용자 계약 미정.
7. 보류 자료를 보고 규칙을 수정한 이후에는 새 독립 보류 자료로 다시 평가. 미니 실험의 12/12 수치를 실제 제품 성능이라고 홍보하지 않는다.

## 6. 현장 관점에서 기존 연구에 추가되는 결정 사항과 남은 한계

일반 연구는 내용 질의의 표현·검증 방법에 근거를 둔다. 현장 관점은 거기에 **누구의 승인과 어떤 기준 형상을 대상으로, 어떤 근거를 얼마나 오래 보존하고, 어떠한 변경에서 어떤 기존 결정을 무효화할지**라는 실제 운용 규칙을 더한다.

권고하는 배포 관문은 아래와 같다.

~~~text
독립 원천의 기준선 + 검증 선택 집합 확정
  → 후보 snapshot 적재
  → 실제 읽기 경로에서 ID/버전/건수 확인
  → 구조 검사 (shape, target coverage, truncation)
  → 업무 CQ와 독립 expected rows 대조
  → 원천의 링크 유효성·승인 diff·시험 SHA 확인
  → 원천 보존본/판정 복원 가능성 확인
  → 필수 검사 결과를 별도 감사 원장에 기록
  → 승인 및 current 승격
  → current 읽기 경로에서 동일 graph를 다시 확인
~~~

검사 레코드 제안 필드: snapshotID, sourceBaselineID, graphIRI, graphDigest, targetSHA, checkID/version, expectedManifestDigest, oracleVersion, configurationContext, shapeVersion, queryVersion, scope, expected/observed/missing/extra counts, defectID, severity, status, truncation, sourceURI/revision/digest, observedAt, startedAt/endedAt/elapsedMs, affectedItem, selectedReason, reusedEvidenceReason, reviewer, archiveURI, retentionUntil.

공식 ISO 유료 규격 세부, VDA 4.1 조항 대조, 독립 blind heldout, 전체 공개 RDF와 SHACL 엔진 실행, 실제 원격 발행·복원 실험, 통합 산업 결함 벤치마크 및 실제 프로젝트 SLA는 미확인 또는 미실행이다. 이번 연구에서 실행한 것은 공개 원문에서 읽은 소규모 RDF 투영의 비교이며 공식 FIBO 생산 검증에 대한 주장이나 실제 프로젝트에서의 인증 증거가 아니다.

## 7. 최종 대응표 — 이 관점이 우리 사례에서 무엇을 바꾸는가

| ID | 우리 사례에 추가/변경할 실무 결정 | 뒷받침 출처 URL |
|---|---|---|
| P01 | 스냅숏을 형상 항목으로 등록하고 independent baseline과 발행 범위의 완전성·일관성 관문 설정 | https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf ; https://docs.oasis-open-projects.org/oslc-op/config/v1.0/os/oslc-config-mgt.html |
| P02 | 품질 수치의 분모를 ID·revision·검사 의무로 명시하고 표준 달성도나 튜토리얼 숫자를 무단 합격 기준으로 사용하지 않음 | https://www.iso.org/standard/35736.html ; https://www.iso.org/standard/35749.html ; https://docs.getdbt.com/docs/build/data-tests |
| P03 | 읽기 endpoint에서 named graph를 지정해 검사하고 shape target 누락/보고 잘림을 실패 또는 UNKNOWN 처리 | https://jena.apache.org/documentation/shacl/index.html ; https://rdf4j.org/documentation/programming/shacl/ ; https://graphdb.ontotext.com/documentation/10.4/shacl-validation.html ; https://docs.stardog.com/data-quality-constraints |
| P04 | 요구와 시험·변경의 양방향 링크 존재뿐 아니라 실제 연결 내용의 일관성을 CQ로 확인 | https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability ; https://github.com/edmcouncil/fibo/blob/master/ONTOLOGY_GUIDE.md |
| P05 | 링크에 Valid/Invalid/Suspect/Unknown 상태와 영향 속성 프로필을 두어 판정 재사용 가능 여부 결정 | https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=projects-link-validity ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/lifecycle-management/7.2.0?topic=applications-viewing-changing-link-validity-status |
| P06 | 개념 ID만으로 버전을 고르지 말고 구성 문맥·승인 diff·검사 SHA를 고정 | https://docs.oasis-open-projects.org/oslc-op/config/v1.0/os/config-resources.html ; https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks ; https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches |
| P07 | 적재 지연 SLA와 내용 버전 유효성을 별도로 측정 | https://docs.getdbt.com/reference/resource-configs/freshness ; https://www.ibm.com/docs/en/engineering-lifecycle-management-suite/doors-next/7.1.0?topic=projects-link-validity |
| P08 | 시험·리뷰·판정 근거의 원문과 보존 기한, digest 및 복원 절차 관리. 만료/접근 불가를 성공으로 간주하지 않음 | https://docs.gitlab.com/ci/testing/unit_test_reports/ ; https://docs.github.com/en/enterprise-cloud%40latest/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository ; https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations |
| P09 | 변경 영향 기반 선택 검사 도입 전에 전체 검사 대비 누락을 관측, 미확정 영향은 full로 fallback | https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695435/SWE-053%2B-%2BManage%2BRequirements%2BChanges ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695526/SWE-191%2B-%2BSoftware%2BRegression%2BTesting ; https://rdf4j.org/documentation/programming/shacl/ |
| P10 | 실제 버전 산업 그래프 FIBO에서 구판·부분 적재·같은 건수 오연결을 시험하고 다른 모듈을 보류 케이스로 사용 | https://github.com/edmcouncil/fibo/releases ; https://github.com/edmcouncil/fibo/pull/2198 ; https://github.com/edmcouncil/fibo/blob/master_2026Q1/FBC/ProductsAndServices/ClientsAndAccounts.rdf ; https://github.com/edmcouncil/fibo/blob/master_2025Q4/BE/LegalEntities/CorporateBodies.rdf |
| P11 | 업무 계약 검증과 외부 원천 진실/복원을 분리하고 실무의 적합성 사례를 참고 | https://github.com/buildingSMART/IDS/blob/development/Documentation/ImplementersDocumentation/developer-guide.md ; https://github.com/buildingSMART/IDS/blob/development/Documentation/UserManual/specifications.md ; https://spec.edmcouncil.org/fibo/page/development-process |
| P12 | 검사별 p50/p95와 전체 발행 wall-clock, 결함별 recall 및 UNKNOWN을 측정; 제품 예시·옛 단일 측정값을 SLA로 사용하지 않음 | https://graphdb.ontotext.com/documentation/10.4/shacl-validation.html ; https://www.eclipse.org/lists/rdf4j-dev/msg01066.html ; https://rdf4j.org/documentation/programming/shacl/ ; https://www.iso.org/standard/35749.html |
