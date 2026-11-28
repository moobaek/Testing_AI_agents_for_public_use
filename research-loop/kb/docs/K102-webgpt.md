---
id: K102-webgpt
question_id: K102
domain: knowledge-retrieval
source: webgpt
title: 관측 누락을 지식 그래프에 기록하는 방법
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-ontology-mapping-20261128.md — 빠진 간선이 문서에만 존재
---
# K102 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# K102 연구 보고서 — 누락 의심 관계를 개정 가능한 주장(revisable claim)으로 기록할 근거와 검증 방법

작성일: 2026-11-28. 조사 방식: 일반 채팅 웹 검색, 학술 원문·저자 제공 전문·표준·공식 데이터 문서 대조. 언어: 한국어(원문 영문 용어 병기).

## 0. 결론 및 판정 범위

**조건부 채택 권고.** 누락이 의심되는 관계를 바로 확정 간선으로 삽입하거나 거짓으로 선언하는 대신, 독립 식별자와 시점, 조건, 출처, 경쟁 가설, 상태 및 개정 기록을 가진 주장으로 저장하는 것이 합리적이다. 근거는 세 갈래다. 첫째, 개방세계 지식 표현에서는 미기록과 부정을 구분한다. 둘째, 추론의 근거와 가정을 기록하여 새 정보에 따라 결론을 갱신하는 형식적 연구 및 실제 출판 인프라가 존재한다. 셋째, 시간 분리된 공개 데이터에서는 과거 정보로 미래 관계를 예측하는 문제가 무작위로 숨긴 관계를 복원하는 문제와 다르며, 기존 그래프의 삽입과 폐기뿐 아니라 후속 증거에 대한 검증도 평가 대상으로 삼을 수 있다. 근거: W3C OWL 2(https://www.w3.org/TR/owl2-syntax/), Doyle(1979, Artificial Intelligence, https://doi.org/10.1016/0004-3702(79)90008-0), Galárraga 등(2017, WSDM, https://arxiv.org/abs/1612.05786), Mayers 등(2019, BMC Bioinformatics, https://doi.org/10.1186/s12859-019-3297-0), Zaporojets 등(EMERGE, https://arxiv.org/abs/2507.03617).

단, 다음 세 명제는 분리하여 판정한다.

| 명제 | 판정 | 근거 |
|---|---|---|
| 미기록은 곧 거짓이 아니다. 명시적 부정, 미관측, 가설은 의미가 다르다. | 확립된 표현·추론 원리 | https://www.w3.org/TR/owl2-syntax/ ; https://arxiv.org/abs/1612.05786 |
| 출처·수정·철회 기록을 유지하는 것은 실현 가능한 설계다. | 확립된 표준/구현 관행. 특정 시스템의 성능 효과와 별개 | https://www.w3.org/TR/prov-o/ ; https://nanopub.net/docs/guidelines/ ; https://nanopub.net/docs/handbook/nanopublication-versions-and-retractions/ |
| 그 설계가 이중언어 제조 시뮬레이션 연구 도서관의 실제 질의 오류를 낮춘다. | 검증할 가설. 직접 비교한 독립 실증 및 효과 크기: not found | https://papers.neurips.cc/paper_files/paper/2022/hash/378226e5df7eded3e401de5c9493143c-Abstract-Conference.html ; https://arxiv.org/abs/2507.03617 (인접 연구이지 직접 입증은 아님) |

### 0.1 조사 가정과 한계

- 주어진 상황은 한국어·영어 질의, 동일 질문에 대한 다수의 출처 연결 보고서, 버전 있는 의사결정 그래프가 함께 저장되는 연구 도서관으로 해석했다. 특정 DB 제품, 기존 내부 스키마, 실제 공장 데이터는 가정하지 않았다.
- 관계란 개체 간 링크뿐 아니라 결정→근거, 결정→조치, 조치→결과, 조건부 규칙, 측정량, 용어 매핑을 포함한다고 가정한다. 단, 관계 유형에 따라 필요한 검증 단위는 달라진다.
- 이하 [확립]은 표준/수학적 정의/해당 연구에서 직접 확인된 사실, [관행]은 공개 구현이나 평가 프로토콜의 실제 사용 사례, [논쟁·한계]는 전제 의존적이거나 일반화가 아직 입증되지 않은 부분, [제안]은 K102 설계이며 외부 실증을 주장하지 않는다.
- 공개 원문과 공식 문서를 검색하고 확인했으나 전수 문헌조사나 체계적 메타분석은 아니다. 일부 출판사 전문에 직접 접근할 때 로봇 제한이나 캐시 오류가 있어 저자 공개판 및 PubMed 초록·검색에 노출된 원문을 활용했다. 대용량 데이터 세트 전체 다운로드, 원 연구 학습 재실행, 실제 연구 도서관의 독립 심사자 모집은 수행하지 않았다.
- 질문에 정확히 부합하는, 즉 한국어·영어 질의 판정과 시뮬레이션 의사결정 그래프 원본 스냅숏, 사전에 기록된 가설, 후속 독립 실험, 승격·철회 이력, 두 종류의 독립 정답을 모두 포함하는 공개 단일 자료: **not found**. 아래에서는 근접 자료의 어떤 부분을 쓸 수 있는지와 어떤 부분을 새로 구축해야 하는지를 구별한다.

## 1. (a) 운영 정의: 무엇을 관찰하고 무엇을 결정하는가

### 1.1 관계 주장과 누락의 정의

[제안] 시간 t에 채택된 그래프를 G_t, 승인된 추론 규칙을 R_t, 적용 범위를 C, 질의의 유효 시점을 v라 하자. 주장 h를 다음과 같이 정의한다.

$$
h=(s,p,o,\pi,C,V,\theta)
$$

| 기호 | 의미 | 단위·형식 |
|---|---|---|
| s,p,o | 주체, 관계 유형, 객체 또는 값 | 안정적인 ID, 또는 단위 있는 수치 |
| π | 명시적으로 주장하는 긍정 또는 부정의 극성 | +/−, 무차원 |
| C | 적용 조건: 공정, 모델 버전, 레시피, 운영 상태, 시나리오 등 | 구조화된 조건식 |
| V | 해당 주장이 적용되는 유효 시간 구간 | UTC 일시 또는 명시된 시뮬레이션 시간축의 틱/초 |
| θ | 측정량 정의·단위·판정 경계·허용 오차·판정 계약 | 비용/시간, 초, %, 또는 무차원 등 관계별 지정 |
| G_t,R_t | 기록 시점 t에 접근 가능한 채택 사실과 규칙 | 버전·해시가 붙은 집합 |

다음은 [확립] 개방세계 논리의 구분이며, 아래의 운영 적용은 [제안]이다. G_t와 R_t의 논리적 폐포를 Cl(G_t,R_t)라 한다.

$$
\mathrm{Cl}(G_t,R_t)\not\models h
\quad\not\Rightarrow\quad
\mathrm{Cl}(G_t,R_t)\models \neg h.
$$

즉 질의에 답이 없다는 것과 해당 관계가 성립하지 않는다는 것은 다르다. OWL 2의 명시적 부정 속성 단언과 SPARQL의 그래프 패턴 미일치도 구별해야 한다. 출처: Motik, Patel-Schneider, Parsia 편집(2012, W3C Recommendation), https://www.w3.org/TR/owl2-syntax/#Negative_Object_Property_Assertions ; Harris, Seaborne 편집(2013, W3C Recommendation), https://www.w3.org/TR/sparql11-query/#neg-notexists .

**누락 의심 관계**의 조작적 정의는 (i) 해당 관계가 현재 채택 그래프에서 도출되지 않고, (ii) 질의 실패, 스키마 기대, 기존 관측과 규칙의 불일치, 외부 출처, 독립 실험 또는 경로 예측 중 최소 하나의 후보 생성 근거가 기록되어 있으며, (iii) 범위와 검증 방법이 명시되어 있고, (iv) 아직 증거에 따른 채택 판정을 받지 않은 관계이다. 이는 K102의 설계 정의이지, 논리적 참값이나 기존 데이터베이스의 실제 누락률을 뜻하지 않는다. 후보 발굴의 인접 근거: Galárraga, Razniewski, Amarilli, Suchanek(2017, WSDM), https://doi.org/10.1145/3018661.3018739 .

### 1.2 서로 다른 관찰 단위

| 평가 대상 | 관찰 단위 | 분모·주의점 |
|---|---|---|
| 문서 관련성 | (질의 ID, 질의 언어, 의미 ID, 문서 ID@버전, 정보 마감 시점) | 판단 완료된 쌍의 수; 검색 결과 상위 K만 판단한 경우 전체 재현율이라고 부르지 않음 |
| 주장–근거 타당성 | (주장 ID@버전, 근거 ID@버전, 적용 조건, 시점) | 판단한 쌍의 수; 문서 전체가 아니라 근거 위치까지 기록 |
| 관계 추론 | (s,p,o,극성,조건,유효 구간,판정 시점) | 후보 집합 전체, 명시적 판정 완료 부분집합, 미결 부분집합을 각각 공개 |
| 상태 전이 | (주장 ID, 이전 상태 버전, 새로운 증거/판정 이벤트) | 승격·철회 기회 수; 하나의 주장에 여러 개정 이벤트 가능 |
| 시뮬레이션 의사결정 | (판/시나리오, 모델·정책 버전, 결정 시점, 선택지, 시드 또는 실험 짝) | 시드·결정 시점·시나리오별 중복과 군집을 고려; 동일 실행 내 센서 관측 수를 독립 실행 수로 계산하지 않음 |
| 측정량 | (실행 ID, 시점/구간, 관측 변수, 장비·조건, 단위, 계측법) | 관측 건수 또는 노출시간; 사건 빈도와 실행당 비율을 혼용하지 않음 |

이 표는 설계 제안이다. 분리된 질의–문서 관련성 판정의 선례는 NIST TREC(https://trec.nist.gov/data/reljudge_eng.html), 주장–근거 판정의 선례는 Wadden 등(2020, EMNLP, https://aclanthology.org/2020.emnlp-main.609/) 및 Thorne 등(2018, NAACL-HLT, https://aclanthology.org/N18-1074/)이다.

### 1.3 의사결정 당시 정보 집합과 이중 시점

[제안] 의사결정의 정보 집합을 다음처럼 동결한다.

$$
\mathcal I_t=\{G_t,R_t,D_t,L_t,X_t,A_t,\mathcal M_t\}
$$

- D_t: 그 시점까지 실제로 입수 가능했던 문서·실험·로그 버전.
- L_t: 그 시점에 적용된 용어 사전/매핑 버전.
- X_t: 당시 관측 가능한 센서·상태·조건.
- A_t: 당시 허용된 선택지 집합.
- M_t: 모델, 측정기, 판정 계약 및 소프트웨어 버전.
- t는 자료를 이용할 수 있었던 기록 시점(transaction/knowledge time)이고 v는 대상 사건이 실제로 적용되는 유효 시점(valid time)이다. 단위는 명시한 UTC 일시 또는 시뮬레이션 시간이며 서로 혼합하지 않는다.

각 증거에 event_time/valid_from/valid_to, observed_at, published_at, ingested_at, available_at, adjudicated_at을 구분해 기록한다. 후속 논문이 과거 사건을 설명하더라도 당시 의사결정에 사용 가능했던 것은 아니다. 실제 운영에서는 available_at이 불명확한 자료를 당시 사용 가능으로 간주하지 않는다. 과거 재현(as-known-at)과 최신 증거에 의한 과거 재해석(as-corrected-for)을 별도 질의 모드로 둔다. 이러한 설계의 근거는 W3C PROV-O의 생성·무효화·파생 관계(https://www.w3.org/TR/prov-o/)와 시간 분리 검증 사례(Mayers 등, 2019, https://doi.org/10.1186/s12859-019-3297-0)이다. K102 스키마 자체가 표준이라는 뜻은 아니다.

### 1.4 이중언어 및 조건 처리

[확립] SKOS는 다국어 개념 표제 및 대체 표제, 노트, 개념 관계를 표현할 수 있다. 출처: Miles, Bechhofer 편집(2009, W3C Recommendation), https://www.w3.org/TR/skos-reference/ .

[제안] 한국어·영어를 동일 개념 URI에 연결하되, 오래된 용어를 새 개념과 무조건 동치화하지 않는다. 예컨대 개정 전후 측정 분모가 달라진 지표는 문자열이 같아도 두 정의 버전으로 구별한다. 실제 동의어는 prefLabel/altLabel과 언어 태그, 변경 내역은 changeNote와 별도 버전 관계를 이용한다. 구버전 질의는 원래의 개념과 당시 정의를 찾고, 최신 정의도 별도로 표시한다. 관계의 조건이 사라지면 자동으로 범위를 확대하지 않는다. 사용자가 '그 관계가 없다'고 검색하더라도, 부정 단언, 조건 불일치, 데이터 미기록, 검색 실패를 다른 답으로 돌려준다. 설계 근거: https://www.w3.org/TR/skos-reference/ ; https://www.w3.org/TR/sparql11-query/ ; https://aclanthology.org/2022.findings-emnlp.347/ .

## 2. (b) 방법론: 음성 주장, 결측, 경쟁 설명, 가설 갱신

### 2.1 개방세계·폐쇄세계·국소 완전성의 구별

[확립] 개방세계 가정(OWA)은 논리적 부정을 그래프 미기록과 동일시하지 않는다. 폐쇄세계 가정(CWA)은 정해진 관계 및 범위에서 미기록을 거짓으로 처리한다. 부분 완전성 가정(PCA, 여기서는 principal component analysis가 아님)은 주체에 대해 관계 값이 하나라도 기록되어 있으면 그 주체–관계의 나머지 값을 완전하다고 보는 휴리스틱이다. 주체–관계–객체 방향에 따라 성립 조건을 바꿔야 한다. 출처: Galárraga, Teflioudi, Hose, Suchanek(2013, WWW), AMIE, https://suchanek.name/work/publications/www2013.pdf ; Hogan 등, Knowledge Graphs(2021, ACM Computing Surveys, https://kgbook.org/).

[제안] OWA를 기본으로 하고, 아래의 명시적 완전성 인증이 있는 범위만 CWA를 허용한다. 정의상 O*는 해당 범위에서 현실에 성립하는 객체 집합, O_G는 승인된 그래프가 도출하는 객체 집합이다.

$$
\mathrm{Complete}(s,p,C,V;G_t)\iff O^*(s,p,C,V)\subseteq O_G(s,p,C,V).
$$

완전성은 필요한 양의 사실을 모두 갖췄다는 조건이며, O_G가 정확하다는 별도 조건이 있어야 두 집합이 동일해진다. 예를 들어 장비에서 제공한 특정 실행의 로그가 누락 없이 수집되었다는 완전성 계약은 해당 실행·로그 종류에만 적용한다. 다른 센서, 다른 실행, 원인 관계에 자동 전파하지 않는다. 완전성 추정 연구: Galárraga 등(2017, WSDM), https://arxiv.org/abs/1612.05786 .

[확립] SPARQL FILTER NOT EXISTS는 주어진 패턴과 일치하는 바인딩이 있는지를 시험한다. OWL NegativeObjectPropertyAssertion은 명시적인 부정 관계를 표현한다. 두 문장은 같은 의미가 아니다. 출처: https://www.w3.org/TR/sparql11-query/#neg-notexists ; https://www.w3.org/TR/owl2-syntax/#Negative_Object_Property_Assertions .

[관행] Wikidata는 값 없음(no value)과 값 미상(unknown value), 일반·선호·폐기 순위(rank)를 구별하며, 폐기할 가치가 있는 과거 오류를 곧바로 삭제하기보다 출처를 갖춘 상태로 남기는 지침을 제공한다. 출처: https://www.wikidata.org/wiki/Wikidata:Data_model ; https://www.wikidata.org/wiki/Help:Deprecation/en . 단, Wikidata의 deprecated는 K102의 refuted와 동치가 아니다. 오래된 값이 그 시대에는 정확했을 수 있기 때문이다.

### 2.2 4방향 증거 상태와 생명주기 분리

[제안] 주장의 긍정 근거 유무 u와 부정 근거 유무 v를 별도 기록한다. 여기서 v는 이 절에서만 부정 근거 지시자로 사용하며 1절의 유효 시점 v와 다른 변수이다.

$$
u(h,t)=\mathbf 1\{\exists e:\mathrm{admissible}(e,h,\mathcal I_t)\land\mathrm{supports}(e,h)\},
$$
$$
v(h,t)=\mathbf 1\{\exists e:\mathrm{admissible}(e,h,\mathcal I_t)\land\mathrm{refutes}(e,h)\}.
$$

| (u,v) | 상태 | 허용 출력 |
|---|---|---|
| (0,0) | UNKNOWN / 미결 | 확인 근거 없음; 참·거짓으로 단정 금지 |
| (1,0) | SUPPORTED / 지지 | 조건과 직접 근거를 포함한 지지 판정 |
| (0,1) | REFUTED / 반박 | 동일한 조건·정의에서 반박됨 |
| (1,1) | CONFLICT / 상충 | 양쪽 증거와 차이를 표시; 자동 실행에 투입 금지 |

이것은 진리값을 물리적으로 측정하는 공식이 아니라 증거 장부의 운영 규칙이다. 각 e는 근거 위치와 버전이 있는 독립 단위이고 indicator 함수는 조건이 충족되면 1, 아니면 0이다. 증거 적격성의 기준은 주장 범위·측정 방법·단위·이용 가능 시점·출처 계보 및 심사 결과이다. 지원과 반박을 독립 저장한다는 설계 근거는 FEVER(Thorne 등, 2018, https://aclanthology.org/N18-1074/), SciFact(Wadden 등, 2020, https://aclanthology.org/2020.emnlp-main.609/), 그리고 동시의 서로 다른 가정 집합을 표현한 de Kleer(1986, Artificial Intelligence, https://doi.org/10.1016/0004-3702(86)90080-9)이다. 이들 연구가 K102의 4상태 스키마를 검증한 것은 아니다.

업무 생명주기는 별도 축으로 관리한다: conjectured(등록) → under_review(검토) → accepted(승격) 또는 rejected(기각); accepted → superseded(대체) 또는 retracted(철회); 재검토는 새로운 버전을 만든다. 승인 권한, 증거의 지지 방향, 데이터의 유효기간, 워크플로 상태는 동일 필드에 넣지 않는다. 기각은 주장 객체에 대한 판정이지 관계의 논리적 부정이 아닐 수 있다. 철회 또한 그 자체로 반대 명제가 참임을 의미하지 않는다. 근거: https://nanopub.net/docs/handbook/nanopublication-versions-and-retractions/ ; https://www.wikidata.org/wiki/Help:Deprecation/en .

### 2.3 결측 발생 모형: 미관측을 부정으로 세지 않기

[확립] Rubin(1976, Biometrika 63(3), 581–592, https://doi.org/10.1093/biomet/63.3.581)은 결측을 무시할 수 있는 조건을 정식화했다. 아래는 그 구분을 후보 관계 관찰에 적용한 표현이다.

Y_i는 후보 i의 실제 참 여부(참 1, 거짓 0), M_i는 해당 후보의 참값이 관측·판정되었는지(관측 1, 미관측 0), X_i는 당시 이용할 수 있는 설명 변수이다. MCAR: P(M|Y,X)=P(M); MAR: P(M|Y_obs,Y_mis,X)=P(M|Y_obs,X); MNAR: 관측되지 않은 Y에도 의존하여 위 MAR 등식이 성립하지 않는 경우. 모두 무차원 확률이며 i의 관찰 단위는 위 1절에서 정의한 후보 관계 또는 검증 기회이다. MAR와 결측 모형/관측 모형의 모수 구분 등 필요한 조건 없이 결측을 무시하지 않는다. 출처: Rubin 원문 초록 및 서지, https://academic.oup.com/biomet/article-abstract/63/3/581/270932 .

[제안] 센서 기록 실패, 모델링하지 않은 물리 상태, 측정 비용 때문에 미시험인 조치, 이미 폐기된 규칙, 문서 추출 실패, 다른 버전으로의 이동, 실제로 존재하지 않는 관계를 결측 원인 코드로 분리한다. 관측 가능성 자체가 결과에 의존하는 경우(실패 사례만 기록됨 등)에는 단순 보정이나 무작위 음성 표본이 오도할 수 있다. 실제 결측률의 사전분포, MNAR 파라미터, 시뮬레이션 관계의 관측 확률: not found.

[확립] Elkan, Noto(2008, KDD, https://doi.org/10.1145/1401890.1401920 ; 저자 공개 원문 https://cseweb.ucsd.edu/~elkan/posonly.pdf)의 positive-unlabeled(PU) 방법에서 L=1은 양성으로 표시됨, Y=1은 실제 양성이다. 거짓 양성 표기가 없고 양성에서 표시 여부가 무작위라는 전제 아래,

$$
P(L=1\mid X=x)=cP(Y=1\mid X=x),\quad c=P(L=1\mid Y=1)>0.
$$

따라서 P(Y=1|x)=P(L=1|x)/c. 확률과 c는 무차원이다. 관계 유형·시간·장비에 따라 표시 가능성이 달라질 때 상수 c는 가정일 뿐이다. [제안] 독립 검토 표본에서 c 또는 유형별 관측률을 추정하고, 조건이 맞지 않으면 단지 후보 점수로 사용한다. K102용 c의 실측 범위: not found.

[제안] 독립 표본에서 실제 판정 가능성 M_i=1의 확률 e_i=P(M_i=1|X_i)>0를 추정할 수 있고 MAR 및 해당 표본 가중의 전제가 성립하면, 전체 후보 집합 N개에서 정규화 역확률 가중 오류 추정량을 민감도 분석에 사용한다.

$$
\widehat E_{\mathrm{IPW}}=
\frac{\sum_{i=1}^{N} M_i\,\ell_i/e_i}{\sum_{i=1}^{N} M_i/e_i}.
$$

ℓ_i는 해당 후보의 질의 오류(0/1), e_i는 평가 표본에 포함되어 판정될 확률, N은 사전에 정한 후보 수이다. 결과는 무차원 비율이다. e_i=0인 층은 식으로 복구할 수 없으며, 근거 부족을 임의의 오답으로 만들지 않는다. 이 식은 K102의 제안된 정규화 가중 추정량이다. 관련 일반적 결측/가중 방법: Rubin(1976, https://doi.org/10.1093/biomet/63.3.581), Hernán, Robins(2020, Causal Inference: What If, Chapman & Hall/CRC, https://miguelhernan.org/whatifbook).

### 2.4 경쟁 설명과 관계 후보 생성

[관행] AMIE의 규칙 채굴은 관측된 양성 관계와 부분 완전성 가정을 이용하여 후보를 생성한다. B(x,y)는 규칙 본문이 참인 주체–객체 바인딩, r(x,y)는 머리 관계이다. 간단한 이진 관계에서 중복 제거한 바인딩을 사용하면 다음과 같다.

$$
\mathrm{supp}=\left|\{(x,y):B(x,y)\land r(x,y)\}\right|,
$$
$$
\mathrm{conf}_{std}=\frac{\mathrm{supp}}{|\{(x,y):B(x,y)\}|},
$$
$$
\mathrm{conf}_{PCA}=\frac{\mathrm{supp}}{|\{(x,y):B(x,y)\land\exists y'\, r(x,y')\}|}.
$$

분자는 본문과 머리가 모두 관측된 고유 쌍 수, 분모는 표준 방식의 전체 본문 쌍 수 또는 PCA가 검사 가능하다고 가정하는 본문 쌍 수이다. 0인 분모는 정의 불가로 처리한다. confidence는 단위 없는 비율이지 자동으로 보정된 참일 확률이 아니다. 원 출처: Galárraga 등(2013, WWW), https://suchanek.name/work/publications/www2013.pdf .

[관행] 동료 개체 집단의 양성 속성 빈도에서 눈에 띄는 부정을 제안하는 연구도 있다. Arnaout, Razniewski, Weikum(2020, AKBC, https://openreview.net/forum?id=pSLmyZKaS)은 후보 부정과 그 중요도를 다루었다. K102용 단순 점수 예:

$$
\mathrm{peerFreq}(s,p,o)=\frac{\sum_{a\in P(s)} \mathbf 1[(a,p,o)\in G_t]}{|P(s)|}
$$

P(s)는 사전에 정의한 비교 가능한 동료 집합, a는 동료 개체, 분모는 고유 동료 수다. 빈도는 무차원이며 미기록 때문에 거짓이라고 결론 내리지 않는다. 위 식은 후보 우선순위 예시이며 원 연구의 전체 앙상블을 재현한 것이 아니다.

[제안] 질의 실패 하나에 최소한 아래 경쟁 설명을 검토한다.

| 가설 | 예측 가능한 관측 | 구별에 필요한 증거 |
|---|---|---|
| H1 실제 관계가 존재하지만 누락 | 당시의 실험/로그 또는 독립 재실험에서 양성 관계 관측 | 원본 기록, 독립 측정·코드 추적 |
| H2 실제 관계는 성립하지 않음 | 정의된 범위의 음성 검증 | 충분한 관측 범위의 부정 결과 |
| H3 조건에 따라서만 성립 | 조건층별 상이한 결과 | 조건을 바꾼 통제 실험, 각각의 단위·표본 |
| H4 옛 용어·개체 매핑 오류 | 별칭/버전 교정만으로 질의 복원 | 원문 개념 정의와 ID 일치 검토 |
| H5 관측되지 않았거나 기록이 유실 | 관계의 진위를 결정할 측정이 없음 | 결측 감사, 재계측 |
| H6 잘못된 인과 해석 | 연관은 있으나 개입 시 효과 없음/다른 원인 | 대조군·교란 통제·개입 검증 |
| H7 과거에는 성립했으나 현재 무효 | 개정 이전과 이후의 조건이 다름 | 유효 기간 및 정책 변경 원장 |

상호 배타적이지 않은 설명도 있으므로 정량 확률 합을 강제하지 않는다. 상호 배타적이며 전체를 포괄하도록 정의한 H_j에 한해서는 다음 Bayesian 갱신을 사용할 수 있다.

$$
P(H_j\mid E,\mathcal I_t)=\frac{P(E\mid H_j,\mathcal I_t)P(H_j\mid\mathcal I_t)}{\sum_{k=1}^{m} P(E\mid H_k,\mathcal I_t)P(H_k\mid\mathcal I_t)}.
$$

E는 신규 증거 묶음, H_k는 m개의 배타적 가설, 분모는 전체 증거의 주변확률이며 값은 무차원이다. 두 보고서가 같은 실험을 인용했다면 독립 likelihood 두 개로 곱하지 않는다. 관련 원리: Rubin(1976, https://doi.org/10.1093/biomet/63.3.581), de Kleer(1986, https://doi.org/10.1016/0004-3702(86)90080-9). 경쟁 설명의 K102별 사전확률·likelihood·비용 추정값: not found. 숫자가 없으면 임의 posterior를 만들지 말고 검증 순위와 정성적 설명을 제공한다.

### 2.5 시뮬레이션 원인 관계는 관측 연관과 별도로 검증

[확립] 인과 효과는 대조할 개입, 결과, 대상 집단과 식별 전제에 의존한다. Hernán, Robins(2020, Causal Inference: What If, https://miguelhernan.org/whatifbook). 아래는 시뮬레이터 적용을 위한 [제안]이다.

동일 초기 상태, 동일 외생 난수 조건에서 레버 a와 비교 레버 a0의 결과 Y를 계산할 수 있으면, N개 독립 시드 짝에서,

$$
\widehat\tau=\frac{1}{N}\sum_{i=1}^N[Y_i(a)-Y_i(a_0)].
$$

Y_i는 시드 짝 i의 사전 정의된 결과, a/a0는 조치 선택지, τ의 단위는 Y와 같음(예: 비용 단위/실행, 초/실행, 비율이면 무차원 또는 %p). 그래프에 기록할 근거는 τ, N, 분산/구간, 실행 범위, 모델 해시, 계측법이다. 실제 공장의 인과 효과를 뜻하려면 시뮬레이터와 현실 간 타당성 검증이 별도로 필요하다. 동일 시드여도 외생 난수 스트림의 의미가 정책에 따라 어긋나는 경우를 점검하고, 이미 후속 자료로 조정된 모델을 과거 시점 평가에 넣지 않는다. 특정 제조 공정 관계에 적용할 보편 효과 크기: not found.

### 2.6 개정 가능 주장 원장, 출처, 파생 관계

[확립] Doyle(1979, Artificial Intelligence, 12(3), 231–272, https://doi.org/10.1016/0004-3702(79)90008-0)은 결론을 유지하는 이유와 가정 변경을 추론 시스템에서 관리하는 방법을 제안했고, de Kleer(1986, Artificial Intelligence, 28(2), 127–162, https://doi.org/10.1016/0004-3702(86)90080-9)은 복수 가정 집합을 관리하는 ATMS를 제안했다. W3C PROV-O는 출처를 entity/activity/agent 및 파생·귀속 등으로 표현한다(https://www.w3.org/TR/prov-o/). Nanopublication은 주장을 표현하는 그래프, 출처 그래프, 발행 정보 그래프와 이들을 연결하는 그래프를 구분하며 개정/철회 메시지의 구현을 제공한다(https://nanopub.net/docs/guidelines/ ; https://nanopub.net/docs/handbook/nanopublication-versions-and-retractions/). 이들은 기록 방법의 선례이지 주장 자체의 진실을 보장하지 않는다.

[제안] 최소 모델은 다음과 같다.

| 객체 | 필수 필드 |
|---|---|
| Claim | claim_id, subject_id, predicate_id, object/value, polarity, context_id, valid_interval, definition_version, test_spec, created_at, proposed_by |
| ClaimRevision | revision_id, claim_id, previous_revision, lifecycle, evidence_state, reason, decided_by, decision_time, content_hash |
| Evidence | evidence_id, URL, doc_version/hash, page/table/section/line, method, observation_unit, observed_at, available_at, source_family, license |
| ClaimEvidenceJudgment | judgment_id, claim_revision, evidence_id, supports/refutes/insufficient/conflict, directness, scope_match, judge_id, rubric_version, judged_at |
| Decision | decision_id, graph_version, info_cutoff, candidates, model_version, action, decision_contract |
| Justification | derived_edge_id, rule_version, supporting_claim_revision_ids, alternative_support_sets, condition |
| Completeness | scope, predicate, entity_set, interval, observation_coverage, audit_method, certified_by, expiry |
| TermVersion | stable_concept_id, preferred/alternative label@ko/@en, definition, units, replaced_by, valid_interval |
| QueryJudgment | qid, semantic_group, language, doc_id@version, relevance grade, claim/evidence gold separately, as_of, judge_id, adjudication_version |

候補 관계는 메타데이터 그래프에 관계의 내용으로 기록하고, 채택된 사실 그래프에 바로 단언하지 않는다. 예시 아래 ex 네임스페이스와 데이터는 가상의 K102 설계이며 W3C 표준 자체는 아니다.

~~~trig
@prefix ex: <https://example.invalid/k102/> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:claims_v1 {
  ex:h1 a ex:Claim ;
    ex:subject ex:LeverA ;
    ex:predicate ex:reducesFailure ;
    ex:object ex:OutcomeB ;
    ex:polarity ex:Positive ;
    ex:context ex:C1 ;
    ex:status ex:Conjectured ;
    ex:evidenceState ex:Unknown ;
    ex:revision ex:h1v1 ;
    ex:informationCutoff "2025-01-01T00:00:00Z"^^xsd:dateTime .
  ex:h1v1 prov:wasDerivedFrom ex:searchGap1 .
}
ex:accepted_v1 {
  ex:LeverA a ex:Lever .
}
ex:terms_v1 {
  ex:LeverA skos:prefLabel "레버 A"@ko, "lever A"@en .
}
~~~

핵심은 accepted_v1에 LeverA reducesFailure OutcomeB가 아직 존재하지 않는다는 것이다. 이 상태에서는 실험 후보 검색에는 h1을 이용할 수 있으나 운영 제어의 확정 규칙으로 사용하지 않는다. Graph hash는 변경 검출 수단이고 참값 인증 수단이 아니다. TriG 표준: https://www.w3.org/TR/trig/ ; 출처 및 다국어 표준: https://www.w3.org/TR/prov-o/ ; https://www.w3.org/TR/skos-reference/ .

[제안] 파생 결론 z의 채택 여부는 참으로 채택된 가정들의 집합을 A_t, z를 뒷받침하는 대안 근거 집합들의 모음을 J(z)라 할 때,

$$
\mathrm{active}(z,t)=\mathbf 1\{\exists S\in J(z): S\subseteq A_t,\ \mathrm{scopeOK}(S,z,t)\}.
$$

S는 여러 필수 근거들의 AND, 대안 근거 집합들 사이는 OR이다. scopeOK에는 유효 범위와 규칙 버전 검사가 들어간다. 하나의 주장이 철회되면 그 주장에 의존한 모든 근거 집합을 비활성화하되, 다른 유효한 근거 집합이 남아 있으면 결론을 유지한다. 모든 근거 집합이 사라진 결론은 미결로 되돌리며 곧바로 부정으로 바꾸지 않는다. 식은 ATMS의 가정 집합 개념을 바탕으로 한 K102 운영 단순화이며 원 알고리즘 전체와 동일하지 않다. 출처: https://doi.org/10.1016/0004-3702(86)90080-9 .

[제안] 버전 변경은 append-only 이벤트로 기록하고 특정 시점의 채택 그래프를 재생성하는 방식으로 구현한다. 오류를 발견한 후 과거의 기록 자체를 수정하지 않고 이후 상태를 변경한다. 단, 동일 시점의 모순 양·음 단언을 표준 OWL 추론기에 무조건 함께 투입하는 대신, 서로 다른 가설 그래프에 격리하고 일관성 검사를 거친 채택 뷰만 사용한다. 상태와 이력에 대한 구현 선례: https://nanopub.net/docs/handbook/nanopublication-versions-and-retractions/ ; https://www.w3.org/TR/prov-o/ . 명명 그래프 사용만으로 모든 추론기의 격리가 자동 보장되지는 않으므로 구현별 테스트가 필요하다.

## 3. (c) 문헌 수치, 측정 조건과 이전 가능성

다음 수치는 출처 연구의 표본·지표에 대한 값이다. 서로 다른 지표와 분모를 하나의 정확도 범위로 결합하지 않는다. 제조 연구 도서관에 그대로 적용할 계수 또는 성능 보증값은 아니다.

| 연구/발표 | 보고 수치와 단위·분모 | 측정 조건 및 이전 제한 | 원문 URL |
|---|---|---|---|
| Galárraga, Razniewski, Amarilli, Suchanek, 2017, WSDM, Predicting Completeness in Knowledge Bases | Wikidata 완전성 예측 AMIE F1: spouse 55%, child 73%, alma mater 87%, director/place of birth 100% (Table 5); 완전성 분류의 관계별 F1. 훈련 후보 support 10–100개체, confidence 0.3–1.0 | 골드 표본 80% 훈련(4-fold), 20% 검사. spouse 등 별표 표본 편향; 관계별 선택, 전체 KB 정확도가 아님. 제조 관계의 새 라벨 필요 | https://arxiv.org/abs/1612.05786 ; https://doi.org/10.1145/3018661.3018739 |
| Arnaout, Razniewski, Weikum, Pan, 2020 저자 공개판, Negative Statements Considered Useful | Table 5 상위 5개 평균 nDCG 무작위 0.41, 동료빈도 0.57, 앙상블 0.61; 100개체 평균, 후보 부정의 중요도 순위 평가. 별도의 AKBC 2020 논문 데이터는 13만 유명 Wikidata 개체에 약 140만 부정 후보 | 인기 개체와 후보 중요도 중심; 모든 부정이 참이라는 검증값이 아님. 순위 점수를 신뢰 확률로 전용 금지 | https://arxiv.org/abs/2001.04425 ; https://openreview.net/forum?id=pSLmyZKaS |
| Karagiannis, Trummer, Jo, Khandelwal, Wang, Yu, 2019, VLDB, Anti-Knowledge Base | 11만 개 이상 오류 후보, 순위 상위 1% precision 85%, 상위 25% precision 60% 초과 | Wikipedia 수정과 웹 문장 빈도로 오류 후보를 채굴. 높은 순위 집합의 정확성으로 전체 오류율이나 실제 부정률을 추정할 수 없음 | https://research.google/pubs/mining-an-anti-knowledge-base-from-wikipedia-updates-with-applications-to-fact-checking-and-beyond/ |
| Thorne, Vlachos, Christodoulopoulos, Mittal, 2018, NAACL-HLT, FEVER | 185,445 주장, Fleiss κ=0.6841. 원 논문 baseline 정확도: 올바른 증거를 동반 31.87%, 증거 무시 50.91% | Wikipedia 문장을 변형해 생성한 주장, 독립 확인자가 원문 생성 문장 정보를 모르는 평가. 자연 제조 인과 주장과 다름 | https://aclanthology.org/N18-1074/ |
| Wadden, Lin, Lo, Wang, van Zuylen, Cohan, Hajishirzi, 2020, EMNLP, SciFact | 약 1,400개의 전문가 작성 주장, 지지·반박 증거 및 근거 위치 | 논문 초록 기반. 정확히 같은 주장의 후속 그래프 개정 평가와 다름 | https://aclanthology.org/2020.emnlp-main.609/ |
| Wadden, Lo, Kuehl, Cohan, Beltagy, Wang, Hajishirzi, 2022, Findings of EMNLP, SciFact-Open | 약 500,000 초록의 검색 대상; 소규모 말뭉치 모델에서 적어도 15 F1 포인트 성능 하락 보고 | 4개 모델 출력 풀링 평가; 증거가 특수 조건에만 맞는 사례 포함. 풀 밖 근거의 전체 판정 불가 | https://aclanthology.org/2022.findings-emnlp.347/ |
| Zhang, Thakur, Ogundepo, Kamalloo, Alfonso-Hermelo, Li, Liu, Rezagholizadeh, Lin, 2023, TACL, MIRACL | 18개 언어, 약 78,000 질의, 726,000 이상 질의–문서 관련성 판단 | 원어민 평가; 언어별 단일 언어 검색으로 설계. 한국어↔영어의 교차언어 이전·제조 특화 질의 성능은 별도 평가 | https://aclanthology.org/2023.tacl-1.63/ ; https://github.com/project-miracl/miracl |
| Mayers, Li, Queralt-Rosinach, Su, 2019, BMC Bioinformatics 20:653 | 기존 그래프 5-fold test AUROC 평균 0.95. 초록의 미래 적응증 성능 예 0.797(1985 그래프); 본문 §Results는 AUROC 0.822(1985로 표기), AP 0.492(1987로 표기) | 무작위 음성 및 후속 승인 적응증 사용. 초록/본문 숫자·연도 서술이 일관되지 않으므로 동일 최대치로 합치지 않음. AUROC/AP의 정확한 동일 실험 재현은 미실시 | https://link.springer.com/article/10.1186/s12859-019-3297-0 |
| Zaporojets, Daza, Barba, Assent, Navigli, Groth, EMERGE, 2025 arXiv 공개판 / 2026 NeurIPS 수락 표기(저자 저장소) | 공개판 Appendix D: 166 passage에서 500개 트리플(5개 유형별 100개), 두 전문가 인간–인간 Cohen κ 전체 0.792, 유형별 0.680–0.880 | 독립 전문가가 텍스트와 변경 조작의 정합성을 판정한 부분표본. 현실 사건의 모든 사실을 독립 계측한 것은 아님. arXiv 공개판과 데이터 릴리스의 규모 차이 주의 | https://arxiv.org/abs/2507.03617 ; https://github.com/klimzaporojets/emerge |
| Strong, Vlachos, 2025, EMNLP, TSVer | 실제 주장 304개, 41개 팩트체크 기관, 시계열 400개, 판정 κ=0.77 | 정량·시계열 근거의 기간과 판정 정당화에 적합. 시뮬레이션 그래프의 버전 자료는 아님 | https://aclanthology.org/2025.emnlp-main.1519/ |
| Allein, Saelens, Cartuyvels, Moens, 2023, Findings of EACL | MultiFC에서 논문 보고 최대 개선 Micro-F1 9%, Macro-F1 15%, 도달값 각각 64.17%, 47.43% | 논문 자체의 상대 개선 표현을 보존. 출판 시점과 시간 표현을 이용한 시간 모델. K102의 버전 재생이나 %p 개선을 보장하지 않음 | https://aclanthology.org/2023.findings-eacl.13/ |

[논쟁·한계] Yang, Lin, Zhang(2022, NeurIPS 35, https://papers.neurips.cc/paper_files/paper/2022/hash/378226e5df7eded3e401de5c9493143c-Abstract-Conference.html)은 개방세계에서 미확인 트리플을 음성 취급하는 MRR/Hits@K가 실제 모델 우열을 왜곡할 수 있음을 분석했다. Pezeshkpour, Tian, Singh(2020, AKBC, https://openreview.net/forum?id=1uufzxsxfL)은 반완전(semi-complete) 그래프의 트리플 분류용 YAGO3-TC를 제시했다. 따라서 완전성 수준과 독립 판정 표본을 명시하지 않은 순위 지표만으로 승격 기준을 정하지 않는다.

### 3.1 직접 이식 가능한 수치의 경계

| 요구량 | 결과 |
|---|---|
| 제조 시뮬레이션 결정 관계 중 실제 누락 비율과 유형별 관측률 | not found |
| 동일 후보군을 대상으로 한 가설 등록 대 확정 간선 자동 삽입의 질의 오류 개선 크기 | not found |
| 이중언어의 구용어·조건부 규칙·측정 근거·미결 주장별 승격 precision 및 철회 recall | not found |
| 모든 관계에 공통인 승격 신뢰 임계값 또는 최소 근거 문서 수 | not found |
| 가설의 적정 보관 기간, 검토 비용, 독립 심사자 수의 보편 최적값 | not found |

[제안] 위 문헌 수치는 실험 설계 참고값일 뿐이다. 적용 가능성은 관계 카디널리티, 조건·시점 표현, 데이터 출처, 라벨 생성 과정, 질의 유형 분포, 목표 손실 및 분모가 일치할 때만 평가한다. 제조 분야의 계측 기준·시뮬레이션 판정 계약으로 새로 보정한다.

## 4. (d) 공개 검증 자료: 시간 스냅숏, 후속 독립 증거, 접근 조건

자료를 세 등급으로 나눈다. A: 후속 외부 결과를 그래프 예측과 비교 가능. B: 실제 그래프 스냅숏과 이후 텍스트/편집을 대응시키고 일부 독립 판정 가능. C: 검색, 의미 판정, 변경 기록의 개별 검증만 가능. 등급은 K102에서의 용도 분류이지 데이터 품질의 절대 순위가 아니다.

### 4.1 A: Mayers 등(2019) 시간 분리 의약 그래프

- 논문: Michael Mayers, Tong Shu Li, Núria Queralt-Rosinach, Andrew I. Su, 2019, BMC Bioinformatics 20:653, Time-resolved evaluation of compound repositioning predictions on a text-mined knowledge network. https://link.springer.com/article/10.1186/s12859-019-3297-0
- 입력 그래프는 SemMedDB의 문헌에서 추출된 관계와 PMID를 이용하여 컷오프 이전 출판 자료로 재구축하고, 이후 승인된 적응증을 DrugCentral 기반 정답으로 이용한다. 따라서 그래프 변화 자체를 정답으로 삼는 것과 달리 외부 결과에 연결할 수 있다. 논문의 무작위 음성 후보는 독립적으로 모두 반증된 관계가 아니다. 연구의 그래프는 당시 실제 보존되었던 운영 시스템의 스냅숏이 아니라 과거 문헌 시점으로 재구성한 그래프이다.
- 저자 재현 코드: https://github.com/mmayers12/semmed
- 추가 파일, 가공된 DrugCentral 및 contemporary network 상위 5,000개 예측: https://zenodo.org/record/3387731 (CC BY-SA 4.0으로 논문 명시).
- SemMedDB 접근: https://skr3.nlm.nih.gov/SemMedDB/index.html ; UMLS 자료 접근: https://www.nlm.nih.gov/research/umls/licensedcontent/umlsknowledgesources.html ; 라이선스 절차: https://www.nlm.nih.gov/databases/umls.html#license_request . DrugCentral: https://drugcentral.org/ (논문은 사용 자료를 CC BY-SA 4.0으로 명시). 재사용할 때 실제 받은 릴리스별 조건을 보관한다. 전체 과거 그래프 바이너리 스냅숏이 별도의 무제한 라이선스로 배포되는지: not found.
- 한계: 문헌 출판 시간과 실제 지식 취득 시간의 차이, 후대 추출 모델·용어 사전 사용에 따른 누출 가능성, 미래 승인과 기존 문헌의 정보 중복, 승인되지 않은 관계의 참값 미확정, 시대별 가능한 후보 수 변화. 논문은 마이그레이션된 식별자/나중에 등장한 개체에 대한 적용 범위의 변화를 보여준다(원문 https://link.springer.com/article/10.1186/s12859-019-3297-0).
- K102 적용: 문헌 기반 그래프가 t0에 제안한 관계를 t1 이후의 허가/원 실험으로 독립 심사하는 검증. 실제 산업 실험 관계의 이전 성능은 not found.

### 4.2 B: EMERGE — 그래프 갱신과 후속 텍스트 근거

- Zaporojets, Daza, Barba, Assent, Navigli, Groth, EMERGE: A Benchmark for Updating Knowledge Graphs with Emerging Textual Knowledge, 2025 arXiv:2507.03617, https://arxiv.org/abs/2507.03617 ; 저자 저장소의 2026 NeurIPS 수락 표기 및 코드: https://github.com/klimzaporojets/emerge . 별도의 최종 학회 프로시딩 서지 직접 대조: not found.
- 공개판은 2019–2025 사이의 10 스냅숏, 약 376,000 Wikipedia passage와 125만 그래프 편집 대응을 보고한다. 조회한 배포 README는 정제 후 119만 TKGU 조작(약 608K Exists, 207K Add, 149K Mint+Add, 220K Infer, 9.5K Deprecate) 및 7개 연도별 스냅숏의 3,500 평가 인스턴스를 별도로 명시한다. 스냅숏/조작 수는 공개판과 배포 버전이 다른 만큼 동일 분모로 합산하지 않는다. 원문과 배포 문서: https://arxiv.org/abs/2507.03617 ; https://github.com/klimzaporojets/emerge .
- 평가 데이터: https://huggingface.co/datasets/klimzaporojets/emerge-benchmark ; 저자 저장소 지침상 코드 Apache-2.0, 데이터 CC BY-SA 4.0, 원천 Wikidata CC0, Wikipedia 귀속·동일조건 라이선스 유의. 공개 내려받기 스크립트와 KG 스냅숏 옵션 제공. 원문에서 보고한 인간 판정은 텍스트-트리플 일치의 부분표본이며 모든 후속 텍스트가 독립 과학실험인 것은 아니다.
- 활용: Add는 후보 관계 추가/승격 검증에, Deprecate는 기존 관계의 폐기 검증에, Exists는 중복 삽입 방지에, Mint+Add는 신규 용어·개체 생성에, Infer는 추론 후보 평가에 대응시킬 수 있다. 특히 텍스트로 직접 입증되지 않는 Infer를 확정 근거로 다루지 말아야 한다. 원문 Appendix D와 README: https://arxiv.org/abs/2507.03617 ; https://github.com/klimzaporojets/emerge .
- K102에서 실제 쓰려면 스냅숏 날짜, 이후 passage 버전, operation, 인간 판단 ID를 잠근 뒤, 표본을 다시 사람에게 블라인드 판정한다. 그래프 편집은 발생했다는 관측이지 진리 보증이 아니며, 일부 자동 라벨과 동시 출처의 오류는 보류한다. 이중언어 산업 버전의 정답: not found.

### 4.3 B/C: OGB, Wikidata 변경 자료

| 자료 | 공개 구성/접근 조건 | 한계와 적용 | URL |
|---|---|---|---|
| ogbl-wikikg2, Hu 등 Open Graph Benchmark(2020, NeurIPS; 공식 데이터 문서) | 2015년 5월/8월/11월 Wikidata 시점 그래프. 2,500,604 개체, 535 관계 유형, 17,137,181 edge(표의 값), CC0. ogb>=1.2.4에서 현재 명칭 사용 | 최초 그래프에 있는 개체·관계만 포함; 후속 추가를 양성으로 보고 샘플링한 음성과 비교하는 MRR. 참·거짓의 독립 실험 자료 아님. 신규 개체·철회·조건 평가 보완 필요 | https://ogb.stanford.edu/docs/linkprop/#ogbl-wikikg2 ; https://ogb.stanford.edu/docs/linkprop/ |
| WikidataEvolve, 저자 공개 저장소 | Wikidata9M 기반 4개 기간, 스냅숏·update·increment와 삭제 후 분류 평가 제공 | 삭제가 부정을 뜻하지 않음. 저장소의 별도 재사용 라이선스 및 모든 후보의 독립 심사 근거: not found. 배포 조건 확인 후 사용 | https://github.com/rlafraie/WikidataEvolve |
| Wikidata 원시 자료 | 공식 데이터 접근과 structured data CC0. 개별 리비전/덤프를 내려받아 추적 | History Query Service 공개 엔드포인트는 종료되었다는 공식 문서 경고. 대량 질의에 이를 의존하지 않음. 편집자는 사실의 독립 측정자가 아닐 수 있음 | https://www.wikidata.org/wiki/Wikidata:Data_access/en ; https://www.wikidata.org/wiki/Wikidata:Licensing ; https://www.wikidata.org/wiki/Wikidata:History_Query_Service |
| Anti-Knowledge Base (Karagiannis 등, 2019, VLDB) | Wikipedia 변경에서 오류 후보를 발굴하는 연구 및 출판사/저자 연구 페이지 | 수정이 의미 변경인지 사실 오류인지 심사 필요. 실제 재배포 파일의 독립 라이선스/다운로드 무결성 직접 확인: not found. 연구의 수치만 인용 | https://research.google/pubs/mining-an-anti-knowledge-base-from-wikipedia-updates-with-applications-to-fact-checking-and-beyond/ |

### 4.4 C: 독립 쌍 판정과 측정 증거에 사용할 자료

| 자료 | 접근 및 사용 조건 | 한계 | URL |
|---|---|---|---|
| FEVER(2018) | 공식 JSONL, Wikipedia 고정 덤프, 공개 train/dev와 blind test, Zenodo 레코드에서 다운로드; 원 문서의 라이선스·귀속을 확인 | 문장 변형 생성 중심, NotEnoughInfo는 실제 거짓 아님. 후속 그래프 변화 없음 | https://fever.ai/dataset/fever.html ; https://zenodo.org/records/4925954 ; https://fever.ai/2018/task.html |
| SciFact(2020), SciFact-Open(2022) | 저자 코드/데이터 공개. 데이터와 포함된 초록 원저작물의 조건을 개별 확인. 여기서 모든 초록의 일괄 재배포 권한 확인: not found | 전문의 물리 측정치·조건을 초록이 모두 보유하지 않으며 풀 밖의 미판정 근거 존재 | https://github.com/allenai/scifact ; https://github.com/dwadden/scifact-open ; https://aclanthology.org/2022.findings-emnlp.347/ |
| MIRACL(2023) | 저자 코드 저장소 Apache-2.0, 공식 corpus 데이터 카드 Apache-2.0 표기; 원천 Wikipedia의 재사용·귀속 조건을 별도 확인. 한국어/영어 corpus 포함 | 단일 언어 내 평가이며 번역 동치성/조건/시점 정답은 추가 필요 | https://github.com/project-miracl/miracl ; https://huggingface.co/datasets/miracl/miracl-corpus ; https://aclanthology.org/2023.tacl-1.63/ |
| TSVer(2025) | ACL 논문과 연결된 공개 자료에 따른 실제 정량 주장·시계열 범위·판정 확인. 전체 자료의 세부 라이선스 직접 확인: not found | 특정 제조 결정 간선, 저장 그래프 버전과 직접 연계된 자료 아님 | https://aclanthology.org/2025.emnlp-main.1519/ |
| TREC qrels | NIST 영어 판단 파일 공개; 문서 컬렉션에 별도 지식재산권/구매 조건 가능 | 풀링된 판단을 전체 진리로 해석 금지. 질의–문서 관련성이지 주장 사실성 아님 | https://trec.nist.gov/data/reljudge_eng.html ; https://www.nist.gov/publications/bias-and-limits-pooling-large-collections |

[제안] 우선순위: EMERGE로 버전 갱신·철회 처리 검증, Mayers 자료로 외부 미래 결과 검증, MIRACL/TREC 및 SciFact로 독립 쌍 판정의 형식과 검색/근거 평가를 각각 시험한다. 세 결과를 억지로 합산해 한 개 성능 수치로 만들지 않는다. 후속 실제 증거가 있는 제조 관계의 완전한 골드 정답은 자체 구축한다.

## 5. (e) 재현 가능한 비교 설계

### 5.1 독립 정답 작성과 데이터 잠금

[제안] 두 종류의 골드를 분리한다.

1. **Qrels**: 질의–문서 버전의 관련성. 0 무관, 1 배경, 2 직접적으로 유용한 근거/정의/반례, U 미판정이라는 자체 루브릭을 사용한다. 반박 문서도 질문에 직접 답하면 2이다. 문서의 조회수나 인용 수를 자동 골드로 쓰지 않는다.
2. **Erels**: 주장–근거 구간의 의미·범위 판정. 지원(S), 반박(R), 불충분(U), 상충(C: 여러 적격 증거의 집합)을 관리한다. 한 출처가 조건에 따라 서로 다른 결론을 담으면 조건별 판정으로 쪼갠다. 근거 집합 단위 상충을 개별 문서의 자동 부정으로 만들지 않는다.
3. 별도의 관계 골드 및 질의 답 골드: 원 주장 작성자, 후보 생성 모델, 그래프 편집자와 독립된 심사자가 원 자료를 검토한다. 최소 두 사람의 독립 판단과 불일치 조정은 K102의 권고 절차이지 보편 최소 표본의 입증 결과가 아니다. 평가 전 정답을 잠그고, 예측 방식/승격 결과를 심사자에게 가린다. 관련성 정답과 사실 판정의 역할을 구분하고, 시점에 따른 미결의 변화도 판정한다.
4. 같은 질문의 한영 번역, 동일 DOI·실험·인용 계보, 동일 주장과 파생 규칙, 같은 시뮬레이션 실행에서 나온 로그를 동일 그룹으로 분할한다. 한 그룹이 훈련·조정·시험에 걸쳐 새지 않도록 한다. 실제 미래 검증용으로 정보 컷오프 날짜를 고정한다. 새로운 관계 유형/장비나 새로운 용어는 별도 held-out 그룹으로 둔다.
5. 모든 실험 팔에 동일 문서 버전, 초기 그래프, 후보 생성 결과, 후속 근거 공개 일정, 연산 예산과 심사 예산을 공급한다. 변동 요소를 주장 기록·승격·철회 정책으로 제한하는 비교와 전체 시스템 비교를 별도로 한다.

독립 판단의 선례: NIST TREC(https://trec.nist.gov/data/reljudge_eng.html), FEVER(https://aclanthology.org/N18-1074/), MIRACL(https://aclanthology.org/2023.tacl-1.63/), SciFact-Open(https://aclanthology.org/2022.findings-emnlp.347/). Buckley, Dimmick, Soboroff, Voorhees(2007, Information Retrieval, https://www.nist.gov/publications/bias-and-limits-pooling-large-collections)는 작은 풀에서 발생하는 관련성 판정 편향을 연구했다. 이에 따라 K102에서는 모든 방식의 상위 결과 합집합, 무작위 표본, 상충·낮은 점수·미결 후보를 추가로 판정하며 U와 평가에서 제외된 후보를 별도로 보고한다.

### 5.2 평가 지표와 단위

**질의 오류가 주평가 지표**이다. N_q개 사전 확정된 독립 의미 질의에 대해 시점 t에서 정답 y_i와 답변 ŷ_i의 상태·조건·객체 값이 일치하는지 평가한다.

$$
\ell_i(t)=\mathbf{1}[\hat y_i(t)\ne y_i(t)],\quad
E_Q(t)=\frac{\sum_{i=1}^{N_q}\ell_i(t)}{N_q}.
$$

N_q는 독립적으로 판정된 전체 질의 수. U(정답상 미결)와 판단하지 않은 항목(UNJUDGED)을 구별한다. U도 의미 상태로서 정답이 될 수 있다. 수치 질의는 동일 단위로 변환한 값이 사전 허용 오차 ε_i 안에 들고 근거·조건이 맞아야 정답이다. |ŷ_i−y_i|>ε_i이면 오류로 처리한다. ε_i의 단위는 해당 값과 동일하며 보편 허용 오차는 not found. 다중 객체 질의는 누락/오류 객체를 별도로 기록하고 질의 단위 exact match를 주지표로 유지한다. E_Q는 무차원 비율(100을 곱해 %)이다. 이는 K102 정의이며 FEVER의 근거 포함 판정에서 착안했다(https://fever.ai/2018/task.html).

같은 의미의 두 언어를 두 번 독립 샘플로 부풀리지 않기 위해 질의군 g의 손실을 L_g=(Σ_{i∈g} ℓ_i)/n_g, 전체를 (Σ_g L_g)/G로 집계한다. n_g는 군 안의 표현 수, G는 고유 의미군 수이다. 언어별 값, 최악 언어와 조건부/미결 층도 병기한다.

| 보조 지표 | 정의·분모 | 해석 및 출처 |
|---|---|---|
| Precision / Recall | P=TP/(TP+FP), R=TP/(TP+FN) | 분모는 예측 양성 수/골드 양성 수, 독립 심사로 음성과 양성을 알 수 있는 범위에서 계산. https://arxiv.org/abs/1612.05786 |
| F1 | 2PR/(P+R) = 2TP/(2TP+FP+FN); 0분모는 NA로 공개 | 클래스별 F1과 macro-F1(사전 고정 클래스의 평균). https://aclanthology.org/2020.emnlp-main.609/ |
| MRR / Hits@K | (1/N)Σ1/r_i, (1/N)Σ1[r_i≤K]; r_i는 첫 골드 양성 순위, N은 평가 질의 수; 실패는 역순위 0 | 개방세계 샘플 음성의 해석 제한. https://ogb.stanford.edu/docs/linkprop/ ; https://papers.neurips.cc/paper_files/paper/2022/hash/378226e5df7eded3e401de5c9493143c-Abstract-Conference.html |
| nDCG@K | DCG=Σ_{j=1}^{K}(2^{g_j}−1)/log2(j+1); nDCG=DCG/IDCG | g_j는 순위 j의 독립 관련성 등급, IDCG는 같은 평가 집합의 이상 순위 DCG, 0분모 NA. 지수 gain 버전을 명시한 K102 채택 정의; 누적이득의 출처 Järvelin, Kekäläinen(2002, ACM TOIS), https://doi.org/10.1145/582415.582418 |
| 엄격 근거 포함 답변 성공률 | Σ 1[판정 일치 AND 적격한 완전 근거 집합 반환]/N_q | 미결 정답은 해당 시점에 충분한 근거가 없다는 판정 및 검색 범위 기록을 요구. FEVER의 결합평가에서 착안: https://fever.ai/2018/task.html |
| Brier(이진) | BS=(1/N_b)Σ(p_i−Y_i)^2 | p_i는 양성 확률, Y_i는 독립 판정된 0/1, N_b는 양·음성 확정된 후보 수. 범위 0~1, 낮을수록 좋음. 다중 클래스 합 방식과 정규화가 다름. Brier(1950, Monthly Weather Review), https://journals.ametsoc.org/view/journals/mwre/78/1/1520-0493_1950_078_0001_vofeit_2_0_co_2.xml |
| Cohen κ | (p_o−p_e)/(1−p_e), p_o=일치 수/N_j, p_e=Σ_c p_{1c}p_{2c} | N_j는 두 사람이 모두 판정한 쌍 수; p_{rc}는 심사자 r의 클래스 c 비율. p_e=1이면 정의 불가. Cohen(1960, Educational and Psychological Measurement), https://doi.org/10.1177/001316446002000104 |
| Coverage | N_answered/N_q; 미결 출력과 미판정은 별도 기록 | 확정 답변을 내는 비율과 확정 답변의 오류를 함께 표시. K102 자체 정의; 불확실성을 보류하는 시스템의 공정 비교 목적. https://aclanthology.org/N18-1074/ |
| 승격 오류율 | 독립 심사에서 승격 부적격인 건수/전체 승격 심사 완료 건수 | 긍정 오류와 미결 상태의 무단 승격을 구분. K102 자체 정의 |
| 철회 재현율 | 근거에 의해 철회해야 한다고 독립 판정된 건 중 기한 내 비활성화된 건/독립 판정된 철회 대상 수 | 대상은 활성 상태 및 파생 간선 포함 여부를 명시; 대체는 별도. K102 자체 정의 |
| 철회 지연 | t_disable−t_available, 초/시간/일(일관된 시간축) | 후속 근거 이용 가능부터 파생 결론 비활성화까지, 분모는 철회 대상 수. 처리되지 않은 건은 별도 검열 기록. K102 자체 정의 |

판정 안 된 쌍을 단순 FP 처리하지 않는다. 미판정 때문에 지표가 낙관적인지 확인하기 위해 전체 후보에서 최소 오류 E_min=오류 확정 수/N_all, 최대 오류 E_max=(오류 확정 수+미판정 수)/N_all의 범위를 추가로 제공한다. N_all은 사전에 정의한 유한 평가 후보 수이다. 이는 K102의 단순 최악/최선 경계이며 통계적 신뢰구간은 아니다.

### 5.3 실험 팔(베이스라인과 제거 실험)

| 팔 | 동작 | 무엇을 비교하는가 |
|---|---|---|
| B0 정적 폐쇄세계 | 채택 그래프에 없는 후보를 부정 취급하고 후속 반영 없음 | 가장 단순한 실패 모드 |
| B1 무조건 확정 | 모든 동일 후보를 즉시 확정 양성으로 삽입, 개정 없음 | 후보와 사실의 혼합 위험 |
| B2 근거 반영·최신값 저장 | C와 동일 증거, 임계/규칙과 사람 판정으로 최신 상태를 덮어씀. 과거 이력 보관 없음 | 강한 기준 방식; 현재 시점 성능의 동일성 가능 |
| B3 근거 반영·버전 저장·가설 객체 없음 | 일반 사실/부정/미결을 버전별로 관리하되 검증 전 후보의 독립 ID·근거 경로 미보존 | claim 객체의 추가 가치와 단순 버전 관리 효과 분리 |
| C 개정 가능한 주장 | 후보→근거→검토→승격/철회, 조건·출처·시점·의존 관계 보존 | 목표 방식 |
| C-minus | C에서 조건, 독립 출처군, 철회 파생 전파, 별칭 버전, 시점 필터를 하나씩 제거 | 어떤 구성요소가 오류 변화에 기여하는지 확인 |

문서 검색은 별도 대조군으로 동일한 BM25 또는 기존 lexical retriever, 동일 dense/hybrid retriever 설정을 사용하고 그래프 증강 여부를 하나씩 바꾼다. 모든 팔에서 동일 qrels/erels와 같은 후보 목록을 쓴다. 테스트 데이터 근거를 훈련에 혼입하지 않는다. 일반 검색 성능 비교와 주장의 기록 정책 비교를 섞지 않는다. 위 팔은 제안이며, B3와 C-minus의 정량 실측은 not found.

### 5.4 공개 후속 측정을 이용한 소형 재현 사례 — 실제 자료, 연구용 재구성 그래프

목표는 제안 구조가 실제 사실을 더 잘 발견한다고 입증하는 것이 아니라, 같은 자료를 받았을 때 질문의 조건과 개정 시점을 구별할 수 있는지 확인하는 것이다. 산업 분야 공개 독립 후속 자료가 부족하므로 검증 가능한 의약 문헌을 **데이터 처리 시험**에만 이용한다. 치료 권고가 아니다.

**공개 증거 원본**

- 초기 E0: Yao, Ye, Zhang, Cui, Huang, Niu, Liu, Zhao, Dong, Song, Zhan, Lu, Li, Tan, Liu(2020, Clinical Infectious Diseases 71(15), 732–739), 2020-03-09 온라인 공개, Vero 세포 실험에서 hydroxychloroquine의 EC50=0.72 μM, chloroquine 5.47 μM 및 PBPK 용량 모형. 시험관 내 농도와 환자 사망률은 다른 관찰 단위이다. https://pubmed.ncbi.nlm.nih.gov/32150618/ ; https://doi.org/10.1093/cid/ciaa237
- 후속 E1: RECOVERY Collaborative Group(2021, New England Journal of Medicine 384, 693–704; 초기 결과 발표 2020-06-16), Dexamethasone in Hospitalized Patients with Covid-19. 전체 2,104명 대 4,321명 무작위 배정, 28일 사망률; 호흡 보조에 따라 결과 다름. https://pubmed.ncbi.nlm.nih.gov/32678530/ ; https://doi.org/10.1056/NEJMoa2021436 ; 초기 발표 https://www.recoverytrial.net/news/low-cost-dexamethasone-reduces-death-by-up-to-one-third-in-hospitalised-patients-with-severe-respiratory-complications-of-covid-19
- 후속 E2: RECOVERY Collaborative Group(2020, NEJM 383, 2030–2040), Effect of Hydroxychloroquine in Hospitalized Patients with Covid-19, 온라인 2020-10-08. 1,561명 대 3,155명; 28일 사망 421명(27.0%) 대 790명(25.0%), rate ratio 1.09 (95% CI 0.97–1.23). https://pubmed.ncbi.nlm.nih.gov/33031652/ ; https://doi.org/10.1056/NEJMoa2022926 . 초기 연구 E0와 독립적인 환자 무작위시험이며 동일한 실험을 재인용한 보고가 아니다. 단, 검증 대상의 약물 투여 조건을 엄밀히 일치시켜야 하며 E0의 세포 실험 자체를 반박하는 결과가 아니다.

**관계 정의와 시간 조건**

주장 h: 특정 조건에서 해당 RECOVERY 시험 치료가 통상 치료 대비 28일 사망의 보고된 rate ratio θ≤0.90(최소 10% rate 상대 감소)라는 가설. θ는 무차원 rate ratio이다. 위험비와 사망률 비율을 혼용하지 않고 논문이 보고한 rate ratio와 CI를 그대로 사용한다. 0.90은 K102 시연을 위해 정한 임계값이며 임상적으로 확립된 치료 판정 계약이 아니다. θ의 범위는 배정 당시 호흡 보조 층 또는 시험 전체 대상 집단과 해당 투여 조건이다. 후속 연구의 95% CI [L,U]에서 U≤0.90이면 S, L>0.90이면 R, 나머지는 U(미결)로 표시한다. 이는 간단한 증거 분류 규칙이며 정확한 베이지안 확률이나 다중 비교의 통제 결과가 아니다.

스냅숏 G0의 정보 컷오프는 2020-03-31, G1은 2021-03-01로 설정한다. G0에는 E0 및 아직 결과를 갖지 않은 가상 후보가 존재한다. G1에는 E1, E2의 최종 보고 수치를 공급한다. G0는 당시 공개 원본의 모든 문헌을 대표하는 실제 아카이브가 아니라 이 시연에서 선택한 입력 집합이다. 결과가 더 일찍 중간 발표된 사실은 따로 보존하며 G1을 최초 공개일이라고 주장하지 않는다. 보고서는 두 시점 사이 중간 발표의 전체 그래프를 재현하지 않는다.

| 의미 질의 ID | 구분 | 주장 h의 조건 및 한국어/영어 질의 의미 | G0 적격 임상 증거 | G1 보고 θ [95% CI] | G1 골드 |
|---|---|---|---|---|---|
| q1 | 개발 예제 | dexamethasone, 침습적 기계환기 환자 / invasive mechanical ventilation: rate ratio≤0.90? | 없음 | 0.64 [0.51,0.81] | S |
| q2 | 개발 예제 | dexamethasone, 기계환기 없이 산소 공급 / oxygen without invasive ventilation: rate ratio≤0.90? | 없음 | 0.82 [0.72,0.94] | U |
| q3 | 개발 예제 | dexamethasone, 호흡 보조 없음 / no respiratory support: rate ratio≤0.90? | 없음 | 1.19 [0.92,1.55] | R |
| q4 | held-out 예제 | hydroxychloroquine, 해당 시험 입원 환자 / hospitalized trial population: rate ratio≤0.90? | E0는 시험관 내 근거로 직접 부적격 | 1.09 [0.97,1.23] | R |

q1~q3 수치 출처: https://pubmed.ncbi.nlm.nih.gov/32678530/ ; https://doi.org/10.1056/NEJMoa2021436 . q4 수치: https://pubmed.ncbi.nlm.nih.gov/33031652/ . q2는 유의한 감소 가능성이 있어도 이 시연의 10% 이상 감소 임계값에 대한 CI가 경계를 지나므로 미결이다. q3 및 q4의 R은 **최소 10% rate 감소라는 명제의 반박**이지 모든 효과가 없거나 해롭다는 보편 단언이 아니다. q4는 q1~q3와 다른 약물·시험 팔로 분리했다. 다만 동일 RECOVERY 플랫폼의 일부이고 결과가 이미 알려진 사후 시연이므로 실제 사전등록 블라인드 held-out 실험이라고 주장하지 않는다.

**상태 전이**

- G0: h1~h4는 conjectured, 증거 적격 상태 U. 채택된 양성 간선 없음.
- G1: h1 승격(조건부 양성 간선); h2 검토 유지(U); h3, h4는 긍정 가설 기각 또는 활성 후보 뷰에서 철회, 명시된 기준에 대한 부정 관계 및 근거 기록. h4의 오래된 주장 ID는 조회 가능하되 확정 양성의 활성 뷰에 포함하지 않음.
- 강제로 활성화된 B1의 h4를 철회하는 제거 시험에서는 기존 파생 질의도 재평가한다. C에서는 승인 전의 후보였기 때문에 실제 운영 양성 간선을 제거해야 했던 사례와 동일하다고 하지 않는다. 별도 fixture로 가정 그래프에서 파생 결론을 만든 후 철회를 검사한다.

### 5.5 실행 코드와 관측 결과

Python 표준 라이브러리만으로 아래 계산을 재현할 수 있다. 이번 채팅의 계산 환경에서 동일한 배열과 판정 규칙으로 집계 실행했다. q1~q4의 골드 배열은 위 수치에 대한 연구 작성자의 수동 판정이며, 후속 수치는 독립 공개 임상시험에서 나온 것이지만 평가 골드 자체를 두 명의 독립 심사자가 블라인드로 확정한 것은 아니다. 실제 독립 심사자 검증 결과: not found.

~~~python
# K102 miniature deterministic query-error test
# Sources:
# https://pubmed.ncbi.nlm.nih.gov/32678530/
# https://pubmed.ncbi.nlm.nih.gov/33031652/
threshold = 0.90
rows = [
    ("dev-vent",   0.51, 0.81, "S"),
    ("dev-oxygen", 0.72, 0.94, "U"),
    ("dev-none",   0.92, 1.55, "R"),
    ("hold-hcq",   0.97, 1.23, "R"),
]
def evidence_label(lo, hi):
    if hi <= threshold:
        return "S"
    if lo > threshold:
        return "R"
    return "U"

def errors(pred, gold):
    assert len(pred) == len(gold)
    return sum(a != b for a, b in zip(pred, gold))

g0 = ["U"] * len(rows)
g1 = [r[3] for r in rows]
pred1 = [evidence_label(lo, hi) for _, lo, hi, _ in rows]
arms = {
    "B0": (["R"]*4, ["R"]*4, ["R"]*4),
    "B1": (["S"]*4, ["S"]*4, ["S"]*4),
    "B2": (g0, pred1, pred1),  # current-only data on old query
    "C":  (g0, pred1, g0),     # immutable knowledge-time view
}
for name, (p0, p1, replay0) in arms.items():
    all_errors = [errors(p, g) for p, g in
                  [(p0,g0),(p1,g1),(replay0,g0)]]
    heldout_errors = [
        int(p0[-1] != g0[-1]),
        int(p1[-1] != g1[-1]),
        int(replay0[-1] != g0[-1]),
    ]
    print(name, all_errors, heldout_errors)

# Separate regression for alternative justification sets.
def active(justifications, accepted):
    return any(set(s) <= set(accepted) for s in justifications)
J = [{"h", "rule1"}, {"h_alt", "rule2"}]
assert active(J, {"h", "rule1"})
assert not active(J, {"rule1"})  # h retracted
assert active(J, {"rule1", "h_alt", "rule2"})  # alternative retained
~~~

| 팔 | G0 오류(4 의미군) | G1 오류(4 의미군) | G1 생성 이후 G0 재조회 오류(4 의미군) | held-out q4 오류 G0/G1/replay (각 1) |
|---|---:|---:|---:|---|
| B0 | 4/4=100% | 2/4=50% | 4/4=100% | 1/0/1 |
| B1 | 4/4=100% | 3/4=75% | 4/4=100% | 1/1/1 |
| B2 | 0/4=0% | 0/4=0% | 3/4=75% | 0/0/1 |
| C | 0/4=0% | 0/4=0% | 0/4=0% | 0/0/0 |

출처는 위 표의 공개 임상시험 수치 및 코드에 의한 자체 계산이다. 외부 문헌에서 이 비교 결과를 보고한 것이 아니다. 이는 실제 RDF 데이터베이스 실행이나 검색기 비교가 아니라 상태/판정 연산의 결정론적 작은 단위 시험이다. 코드의 마지막 대안 근거 검사는 제안된 파생 전파 로직의 별도 재현 예시이다.

**해석:** 미결을 음성으로 처리하는 B0가 q4 최종 시점에서 우연히 옳은 결과를 내더라도 과거 시점의 근거 부재와 실제 반박을 구별하지 못한다. 최신값 덮어쓰기 B2는 C와 현재 시점 성능이 같다. 과거 재조회 차이는 버전 보존을 의도적으로 제거한 기준 방식에 대한 구조적 차이이며, 그 자체로 독립 claim 객체가 버전 관리만 하는 B3보다 우수하다는 입증은 아니다. 제안 C가 정답을 만드는 데 사용된 것과 같은 CI 분류 규칙을 사용하므로 0건 오류는 산술·정책 재생 일관성이지 일반화 성능의 증거가 아니다. 네 의미군과 held-out 한 건으로 신뢰구간이나 제조 분야 개선을 주장하지 않는다.

### 5.6 산업 연구 도서관에서의 본 실험

[제안] 위 작은 실험의 역할은 구현 전 회귀시험이다. 실제 우위는 다음 확장 실험으로 검증한다.

- 자료 고정: 초기 스냅숏 G_t0와 그 당시에 이용할 수 있던 문서 버전, 용어 버전, 후보 발생 사유, 판정 계약을 보존한다. 이후 근거의 이용 가능 시점과 실제 판정 시점을 기록한다.
- 독립 판정: query–document 및 claim–evidence를 서로 다른 테이블에 고정한다. 조건·유효기간·근거 구간의 적절성을 심사한다. 표본은 전체 관계에서 선택하며 승격 성공 사례만 수집하지 않는다.
- 층화: (i) 옛 용어/별칭, (ii) 조건부 규칙, (iii) 수치 및 단위 근거, (iv) 미결/부정/상충, (v) 후속 증거로 뒤집힌 결론, (vi) 영향을 받지 않아야 하는 대조 질의. 한글/영어 방향은 각 층에 포함한다.
- held-out: 시점 t1 이후에 공개된 별도 실험 또는 다른 시뮬레이션 모형/관계 유형. 기존 검증의 인용 파생물은 독립 외부 증거로 중복 집계하지 않는다.
- 근거 변화에 영향을 받은 질의뿐 아니라 모든 고정 대조 질의를 평가한다. C가 적극적으로 미결만 출력하여 손실을 회피하는지 coverage 및 클래스별 오류로 확인한다.
- 단계: t0 후보 발생 후(승격 전), t1 긍정/부정 증거 검토 후, t2 반증/범위 정정/출처 철회 후, t2에서 t0 재조회. 각 시점에 동일 후보와 정답 평가표를 재사용하되 정답의 유효 시점과 as-of mode는 명확히 고정한다. 실제로 새로운 증거로 판정이 바뀌는 질의를 사전 확보한다.
- 재현 정보: split manifest, qrels/erels hash, corpus/graph hash, rule hash, 코드 커밋, random seed 목록, 시간 컷오프, 비용 단위, 평가 도구 버전 및 질의별 응답·근거를 저장한다. 고정 비교에서는 검색기와 후보 추출기의 설정을 동일하게 한다.

**짝 비교**: 의미군 g의 손실을 L_{g,A}, L_{g,B}라 두고 baseline B와 주장 방식 C의 차이를 d_g=L_{g,C}−L_{g,B}로 정의한다.

$$
\widehat\Delta=\frac{1}{G}\sum_{g=1}^G d_g
$$

G는 독립 의미군 또는 군집 수, 값은 무차원 오류율 차이(100을 곱하면 %p), 음수는 C의 오류 감소다. 표본 독립성의 단위를 실험 원천/시드/주장 군으로 묶고 그 수준에서 짝 bootstrap 또는 사전 정의된 짝 검정을 수행한다. 양·음 결과가 충분한지, 각 층의 분모를 함께 보고한다. 두 이진 분류기에서 독립 질의 단위이고 불일치 쌍이 충분하면 McNemar의 짝 오류 비교를 사용할 수 있다: b=baseline만 맞힌 수, c=C만 맞힌 수, 총 불일치 b+c, 귀무가설에서 b~Binomial(b+c,0.5). 관련 일반 참고: McNemar(1947, Psychometrika, https://doi.org/10.1007/BF02295996). 군집 및 반복 질의에는 그대로 독립성을 가정하지 않는다. 이 설계에서는 허용 효과크기 δ, 거짓 승격의 허용 한계 α, 표본 수를 사용자 계약과 사전 파일럿으로 정한다. K102에 적합한 값의 공개 실측: not found.

### 5.7 반증 조건과 채택 판정

다음은 K102에서 사전등록할 반증/중단 조건의 제안이다. 수치 임계값은 임의로 표준으로 승격하지 않는다.

| 시험 | 제안 방식이 무효 또는 보완 필요하다고 볼 조건 |
|---|---|
| 주효과 | 실제 held-out에서 가장 강한 B2/B3 대비 E_Q 개선이 없거나, 사전 정의한 실질 개선 폭 δ를 입증하지 못함. Δ의 구간이 −δ를 배제하지 못한다고 해서 우위가 증명된 것은 아님 |
| 거짓 승격 | 근거 없는 조건 확대/미결의 양성 승격이 baseline보다 증가하거나 계약의 α를 초과 |
| 철회 전파 | 철회한 주장에만 의존하는 파생 결론이 계속 활성화됨; 반대로 독립 대체 근거가 있는 결론까지 무조건 사라짐 |
| 역사 재생 | 미래 증거를 주입한 뒤 동일 as-of 질의의 과거 결과/근거 버전이 달라짐(명시한 보존 정책 위반) |
| 문서 검색 | 독립 qrels에서 관련성, 근거 검색 재현율이 악화하거나 구용어·영어 질의에서 편향적 손실 발생 |
| 상충/음성 | 충돌 근거가 시스템에서 소실되거나 부정·미결·폐기를 동일 상태로 취급함 |
| 자원 | 동일한 예산 계약에서 사람 심사와 지연이 크게 증가하여 오류 감소 이익을 상쇄함 |
| 독립성 | 후보 생성 모델과 골드 생성이 사실상 동일하거나 후속 정보가 입력 그래프/용어사전/심사자에게 유출됨. 이 경우 실험 자체 무효 |
| 평가 공정성 | 강한 B3에 대한 개선 없이 B0/B1만 이기는 경우, 개별 claim 객체의 추가 가치는 미입증으로 보류 |

효과가 없으면 별도의 가설 객체 구조를 전면 적용하지 말고, 이미 성능을 충족하는 버전 관리형 사실 장부를 유지하거나 가설 객체를 영향도가 높은 미결 관계에만 적용하는 선택지를 비교한다. 단, 기록 비용 대비 감사 가능성을 독립 목적 함수로 평가하고 질의 정확도와 혼동하지 않는다.

## 6. 도입 설계의 우선순위와 품질 게이트

[제안] 순서: 첫 단계에서는 후보를 확정 사실과 분리하고 상태/조건/출처/과거 시점 조회를 구현한다. 다음 단계에서는 독립 qrels/erels를 구축하고 공개 벤치마크의 추가·폐기·조건부 자료를 재생한다. 마지막 단계에서는 시뮬레이션의 외부 검증과 후속 실험에 연결하여 강한 baseline 대비 효과를 검증한다.

- 읽기 게이트: 확정 질의에 accepted 및 유효 범위가 맞는 사실만 사용; 불충분·상충 후보는 구분 표시.
- 승격 게이트: 관계 의미와 단위 일치, 근거 독립성·직접성·시간 적격성, 사전 판정 계약, 승인 권한, 영향 질의 평가. 동일 출처의 보고서 여러 개는 하나의 원 실험 계보로 묶는다.
- 철회 게이트: 오류와 시대 변화와 단순 자료 소실을 구별한다. 증거가 철회됐다는 것만으로 반대 주장을 자동 확정하지 않는다. 파생 근거 집합의 재평가가 완료되어야 한다.
- 검증 게이트: qrels/erels를 별도 버전으로 잠그고, B3 대비 실험을 통과하기 전에는 설계 효과 크기를 성과로 기록하지 않는다.
- 설명 화면: 원 주장, 적용 범위, 이전 상태, 현재 상태, 출처 위치, 반대 증거, 후보에서 사실로 전환된 근거, 과거 질의 재현 링크를 표시한다.

관련 표준·선례: https://www.w3.org/TR/prov-o/ ; https://nanopub.net/docs/guidelines/ ; https://nanopub.net/docs/handbook/nanopublication-versions-and-retractions/ ; https://www.w3.org/TR/skos-reference/ ; https://aclanthology.org/2022.findings-emnlp.347/ . 구체 게이트의 제조 분야 수치 검증은 not found.

## 7. 조사에서 확인하지 못한 증거와 보고서의 한계

- 직접적인 제조 시뮬레이션 연구 도서관용 복합 벤치마크(버전별 그래프, 개정 가능 후보, 별칭과 양언어 질의, 독립 심사, 후속 실험의 전 조합): not found.
- 모든 대상의 참값을 제공하는 완전한 공개 그래프 및 부정 관계 골드: not found. 일부 완전성 예측·편집 후속 자료와 실제 외부 승인 자료만 확인했다.
- EMERGE 최종 프로시딩 판본과 현재 배포 데이터의 전체 인스턴스별 인간 심사 범위, MIRACL과 SciFact의 모든 원천 텍스트 재배포 조건, WikidataEvolve 데이터 별도 라이선스의 직접 확인: not found. 관련 자료는 접근 조건 확인 후 사용한다.
- Mayers 논문 초록/본문의 미래 검증 수치 표기 차이는 확인했으나 원 실행 재현으로 해소하지 못했다. 해당 자료의 절대 성능을 K102 승격 임계값으로 사용하지 않는다.
- 현재 채팅에서 독립적인 두 심사자가 원 자료를 판정한 K102 고유 qrels/erels, 제조 로그 기반 오류율, B3 및 구성요소 제거 실험, 실제 추론기/검색기의 대규모 비교: not found.
- 5.4–5.5의 임계값, 컷오프 날짜, 비교 팔, 후보와 예제 그래프는 본 보고서가 선택한 연구용 가정이며 사용자의 확정 계약이나 외부 표준이 아니다. 네 사례의 계산은 실행했으나 실제 블라인드 독립 검증이나 prospective 검증을 실시하지 않았다.
- 검색 결과와 공개 접근 가능한 원문 중심의 서술이며, 임의의 새로운 수치 범위나 추정 확률은 외부 실측처럼 쓰지 않았다.

## 8. 권고–출처 매핑(최종 표)

| 권고 ID 및 조치 | 판정·검증 조건 | 지지하는 1차 출처 또는 공식 표준 URL |
|---|---|---|
| K102-R01. 미기록·명시 부정·미결 가설을 분리 | 확립된 의미론에 근거한 설계; SPARQL 미일치로 부정 추론 금지 | https://www.w3.org/TR/owl2-syntax/#Negative_Object_Property_Assertions ; https://www.w3.org/TR/sparql11-query/#neg-notexists ; https://www.wikidata.org/wiki/Wikidata:Data_model |
| K102-R02. 누락 후보는 독립 주장 ID 및 범위·버전을 가진 메타데이터로 저장 | 표현/이력 구현 선례; 실제 성능은 별도 검증 | https://nanopub.net/docs/guidelines/ ; https://www.w3.org/TR/prov-o/ ; https://doi.org/10.1016/0004-3702(79)90008-0 |
| K102-R03. 양·음 근거와 충돌을 분리, 생명주기는 별도 | 주장–근거의 독립 판정; unknown과 refuted 구별 | https://aclanthology.org/N18-1074/ ; https://aclanthology.org/2020.emnlp-main.609/ ; https://doi.org/10.1016/0004-3702(86)90080-9 |
| K102-R04. OWA 기본, 국소 완전성 검증 후 제한 CWA/PCA | 관계 유형별 precision/recall 평가 후 적용 | https://arxiv.org/abs/1612.05786 ; https://suchanek.name/work/publications/www2013.pdf |
| K102-R05. 결측 발생·PU 표기 가능성 모델 및 민감도 분석 | 독립 관측 표본 없으면 확률 자동 승격 금지 | https://doi.org/10.1093/biomet/63.3.581 ; https://doi.org/10.1145/1401890.1401920 |
| K102-R06. 동료/경로/규칙 추론은 후보 생성으로 한정 | 부정 후보 중요도와 사실성을 별도 평가 | https://openreview.net/forum?id=pSLmyZKaS ; https://arxiv.org/abs/2001.04425 ; https://papers.neurips.cc/paper_files/paper/2022/hash/378226e5df7eded3e401de5c9493143c-Abstract-Conference.html |
| K102-R07. 경쟁 설명 및 개입 효과를 검토 | 대안 조건·독립 재실험; 물리 모델 검증과 분리 | https://doi.org/10.1016/0004-3702(86)90080-9 ; https://miguelhernan.org/whatifbook |
| K102-R08. 유효 시점·정보 컷오프·근거 가용 시점 분리 | 과거 재조회에서 미래 정보 누출 금지 | https://www.w3.org/TR/prov-o/ ; https://link.springer.com/article/10.1186/s12859-019-3297-0 ; https://arxiv.org/abs/2507.03617 |
| K102-R09. 철회 및 대체 이력과 독립 대체 근거 유지 | 의존 결론 회귀시험; 철회를 부정으로 간주하지 않음 | https://nanopub.net/docs/handbook/nanopublication-versions-and-retractions/ ; https://www.wikidata.org/wiki/Help:Deprecation/en ; https://doi.org/10.1016/0004-3702(86)90080-9 |
| K102-R10. 옛 용어 및 한영 개념 URI·정의 버전 관리 | 동일 문자열/번역을 무조건 동치화하지 않음 | https://www.w3.org/TR/skos-reference/ ; https://aclanthology.org/2023.tacl-1.63/ |
| K102-R11. 질의–문서 Qrels와 주장–근거 Erels 독립 작성 | 심사자 블라인드, 풀 밖 미판정 표본, κ 및 층별 분모 공개 | https://trec.nist.gov/data/reljudge_eng.html ; https://www.nist.gov/publications/bias-and-limits-pooling-large-collections ; https://aclanthology.org/2020.emnlp-main.609/ ; https://doi.org/10.1177/001316446002000104 |
| K102-R12. EMERGE와 OGB에서 시간 갱신·폐기 동작 검증 | 편집 사실을 독립 진실 판정으로 오인 금지 | https://arxiv.org/abs/2507.03617 ; https://github.com/klimzaporojets/emerge ; https://huggingface.co/datasets/klimzaporojets/emerge-benchmark ; https://ogb.stanford.edu/docs/linkprop/ |
| K102-R13. 이후 독립 외부 관측이 있는 자료 사용 | 과거 문헌 그래프와 미래 승인/원 실험의 독립성·시간 확인 | https://link.springer.com/article/10.1186/s12859-019-3297-0 ; https://zenodo.org/record/3387731 ; https://pubmed.ncbi.nlm.nih.gov/32150618/ ; https://pubmed.ncbi.nlm.nih.gov/33031652/ |
| K102-R14. 질의 오류·근거 포함 성공률을 주평가, nDCG 및 순위 지표는 진단용 | 미판정과 부정을 구분; 표본·분모·버전 고정 | https://fever.ai/2018/task.html ; https://doi.org/10.1145/582415.582418 ; https://papers.neurips.cc/paper_files/paper/2022/hash/378226e5df7eded3e401de5c9493143c-Abstract-Conference.html |
| K102-R15. 동일 자료·판정 계약의 B2/B3와 held-out 짝 비교, 오류 증가·비용·누출을 반증 조건으로 사용 | 직접 제조 분야 효과는 미입증; 4개 사례는 단위 시험에만 사용 | https://arxiv.org/abs/2507.03617 ; https://aclanthology.org/2022.findings-emnlp.347/ ; https://link.springer.com/article/10.1186/s12859-019-3297-0 ; https://doi.org/10.1007/BF02295996 |
| K102-R16. 공개 자료 및 근거의 개별 라이선스/해시 보존 | 공개 열람과 무제한 재배포를 구별; 불명확하면 not found 및 사용 전 확인 | https://www.wikidata.org/wiki/Wikidata:Licensing ; https://www.nlm.nih.gov/databases/umls.html#license_request ; https://github.com/klimzaporojets/emerge ; https://zenodo.org/record/3387731 |
