---
id: D103-webgpt-adjacent
question_id: D103
domain: development-management
source: webgpt-adjacent
title: 지식 그래프 적재 영수증과 종단 질의의 검증력
origin: platform_all/factory_automation_mvp_web/claude/vcca-decisions-apply-v932-20261110.md — 저장 수는 확인했지만 직접 질의는 못 한 한계
---
# D103 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D103 연구 보고서 — 발행된 지식 그래프를 내용 질의로 검증하기: 이웃 분야 · 최근 동향

조사일: 2026-11-29. 범위: 에이전트 보조 개발에서 요구사항·변경·시험·리뷰·판정·산출물 그래프를 발행한 후 내용 질의로 검증하는 문제, 변경 이후 선택적 재검증, 근거의 최신성 및 과거 판정의 독립 복원. Deep Research는 사용하지 않았다.

## 0. 이 시각에서의 결론과 차별점

기존 D103 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D103/webgpt.md, 읽은 blob 143eb9bcc841195599c5bd139cf22f7c8676c01c)는 이미 RDF/SPARQL/SHACL/PROV, 건수·ID·CQ·버전·근거 검증, BEAR/WikiFactDiff, Trav-SHACL 및 작은 합성 실험을 다룬다. 그 내용은 전제로 삼고 재서술하지 않는다. 이번 보고서는 기존 문헌 목록과 중복되지 않는 다음 계열을 중심으로 조사했다.

**핵심 결론(전이 제안): 새 발행 그래프의 검증을 '그래프에 대한 검사'에서 '독립적인 변경 장부와 관측된 변경의 대사, 사용 시점의 정보 신선도, 제3자가 판정을 재구성할 수 있는지에 대한 감사'로 확장해야 한다.** 가장 중요한 신규 위험은 선택 범위를 발행된 그래프 자신의 변경분만으로 정하는 것이다. 발행기가 옛 데이터를 그대로 발행하면 관측 변화가 없으므로, 그 자체에서 뽑은 선택 범위는 빈 집합이 될 수 있다. 이 문제는 쿼리가 빠른지와 별개다.

| 이웃 분야 | 2021~2026년 근거 | D103에 새로 도입할 것 | 전이하지 말아야 할 것 |
|---|---|---|---|
| 회계감사 | PCAOB 2024 기술 활용 감사 개정, 2025 시행 지침 | 원천과 수집·가공 통제의 검증, 반대 근거 보존, 독립 재구성 | 회계 법적 의무, 보존 연한을 프로젝트에 그대로 강제 |
| 제어·통신 | Yates 등 2021 AoI, Chiariotti 등 2022 QAoI | 사용 시점 신선도, 출처별 watermark, 불확실성 표시 | 단순 시간 경과만으로 과거 근거를 폐기 |
| 데이터베이스 이론 | Budiu 등 2023 DBSP, 2025 확장 | 원천 기대 delta와 관측 delta의 양방향 대사, 증분 결과의 전체 재계산 등가성 | 특정 DBSP 연산의 복잡도를 임의 SPARQL·원격 API에 적용 |
| 소프트웨어 시험 | Zhuang 등 2023/2024 Gamera, Liu 등 2024 GraspDB, Yin 등 2025 GQS | 재발행/무관 변경의 변형 관계, 독립 정답을 먼저 만들고 질의 생성 | 엔진 버그 검출 건수를 데이터 결함 recall로 해석 |
| 제조 통계·ML | NIST 로트 수입검사, Angelopoulos 등 2024 conformal risk control | 미검출 위험의 분모와 가정, 확률 표본과 결정적 검사 구분 | 유한 표본의 0건 오류를 전체 무결성 증명으로 취급 |
| 생명과학·디지털 보존 | GO 2023/2026, Software Heritage의 2021~2026 공개 버전 및 정정 기록 | 정당한 삭제·축소판과 오류를 구별하는 공개 시험, 원천 관측 시점 | 공개 그래프를 현실 세계 완전 정답 또는 내부 리뷰의 증거로 취급 |
| 시계열 그래프 ML | Gastinger 등 2024 TGB 2.0 | 시간순 holdout, 관계 타입별 난이도, 단순 기준군 | 미래 링크 예측을 출처 검증으로 대체 |

표 근거: https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105 ; https://pcaobus.org/news-events/news-releases/news-release-detail/pcaob-posts-board-policy-statement-on-evaluating-the-reliability-of-external-electronic-information-provided-by-the-company ; https://doi.org/10.1109/JSAC.2021.3065072 ; https://doi.org/10.1109/TCOMM.2022.3141786 ; https://doi.org/10.14778/3587136.3587137 ; https://doi.org/10.1007/s00778-025-00922-y ; https://doi.org/10.14778/3636218.3636236 ; https://doi.org/10.1145/3650212.3680311 ; https://doi.org/10.1145/3749186 ; https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://doi.org/10.1093/genetics/iyad031 ; https://doi.org/10.1093/nar/gkaf1292 ; https://docs.softwareheritage.org/devel/swh-export/graph/dataset.html ; https://proceedings.neurips.cc/paper_files/paper/2024/hash/fda026cf2423a01fcbcf1e1e43ee9a50-Abstract-Datasets_and_Benchmarks_Track.html .

### 0.1 근거 수준 및 조사 방법

- **확립(정해진 범위):** 표준·감사 기준의 명문 규정, 수학 정리, 논문에서 정의된 실험 결과. 이들을 개발 그래프 전체에 대한 검증 성능으로 확대하지 않는다.
- **실무 사례:** 공개 발행 시스템이 버전과 축소판을 제공하거나 검증 절차를 운영하는 사실. 적용이 널리 보편화되었다고까지 단정하지 않는다.
- **조건부/논쟁적:** 변형 시험만으로 정답을 보증할 수 있는지, 시간이 오래된 근거가 실제로 부정확한지, ML로 검증 범위를 줄일 수 있는지. GQS 논문은 변형 관계를 두 잘못된 답이 함께 만족할 수 있다는 한계를 명시한다. https://people.inf.ethz.ch/basin/pubs/sigmod2026.pdf .
- **제안 및 자체 실험:** 아래의 구체적 장부·손실 함수·실패 기준·수치는 별도 표시한다.

검색어: audit evidence technology-assisted analysis, audit documentation independent reviewer, age of information query, incremental view maintenance, graph database metamorphic testing, graph query synthesis, conformal risk control, acceptance sampling, temporal graph benchmark, Gene Ontology version archive, Software Heritage graph dataset errata, LDBC deep deletes. 표준 발행 기관, 논문 원문/저자 사본, 공식 아카이브와 라이선스를 우선했다. DBSP, GQS, conformal risk control, TGB 원문 PDF의 관련 페이지를 열고 화면과 텍스트를 확인했다. PCAOB AS 1105/1215 본문을 확인했다. GO 2023/2026의 일부 출판사·PMC 페이지는 리디렉션/CAPTCHA, IEEE QAoI 직접 페이지는 JavaScript 차단, SWH 신규 경로는 빈 텍스트, DBSP 2025 DOI는 캐시 오류로 직접 열리지 않아 확인 가능한 공식 검색 추출문, 저자/기관 사본, 기존 SWH 문서 경로를 사용했다. 공개 대용량 자료는 다운로드·전체 검증하지 않았다. 체계적 문헌고찰의 완전성을 주장하지 않으며, not found는 이번 검색에서 확인하지 못했다는 뜻이다.

전제: 프로젝트의 실제 형상, 원천 장부, 검사 비용, 오류 빈도, 허용 위험은 제공되지 않았다. 기존 K0~K5와 독립 manifest는 유지하고, 여기서는 이들을 증강하는 방법에 집중한다. 시간은 UTC, 논리 버전은 해당 branch/제품 범위에서의 비교 가능한 순서로 가정한다. Git SHA 자체의 사전식 순서는 버전 순서가 아니다. 버전 DAG라면 ancestry나 대상 SHA 동등성으로 비교한다. 아래 숫자 기준은 프로젝트 승인 사양이 아니다.

## 1. (a) 조작적 정의: 회계감사와 제어에서 빌린 측정 대상

### 1.1 감사 주장 단위로 검사 의무를 설계

PCAOB AS 1105 .10/.10A/.11은 피감사자가 만든 전자 정보의 정확성·완전성 및 외부에서 받아 가공한 정보의 신뢰성을 평가하도록 한다. 2024-06-12 개정, 2024-08-20 SEC 승인, 2025-12-15 이후 시작하는 회계연도 재무제표 감사에 적용되는 개정이다. 2025-09-18에는 .10A의 시행 정책도 발표되었다. 출처: https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105 ; https://pcaobus.org/oversight/standards/standard-setting-research-rulemaking-related-activities/amendments-related-to-certain-aspects-of-designing-and-performing-audit-procedures-that-involve-technology-assisted-data-analysis ; https://pcaobus.org/news-events/news-releases/news-release-detail/pcaob-posts-board-policy-statement-on-evaluating-the-reliability-of-external-electronic-information-provided-by-the-company .

D103에 적용하는 단위는 graph 전체가 아니라 (발행 버전, 판정 ID, 주장 ID, 근거 역할, 원천 버전)의 튜플이다. 감사의 주장 분류에서 착안한 다음 표는 설계 제안이다.

| 주장 | 독립 관측 단위/분모 | 내용 질의 및 감사 |
|---|---|---|
| 존재 | 명시된 레코드 또는 관계 1건, 관측 레코드 수 | 실제 원천 ID·증거가 존재하는가(고아·유령 제거) |
| 완전성 | 원천에서 기대하는 레코드/관계 1건, 기대 목록 수 | 원천→그래프 반대 방향 탐색, 누락 확인 |
| 귀속 | (제품, 대상 revision, 시험/리뷰 ID) 1건 | 시험이 해당 제품과 정확한 변경을 대상으로 하는가 |
| 값과 분류 | (판정, 근거 역할, 값/형/상태) 1건 | 결과·근거 종류·판정 이유가 정확한가 |
| 시점 및 범위 | (원천, 대상 버전, cutoff) 1건 | 해당 버전에 유효한 근거인가, 범위 밖 사실인가 |
| 복원 | (판정, 규칙 revision, 동결 정보집합) 1건 | 다른 사람이 독립적으로 같은 근거와 결론을 확인할 수 있는가 |

근거: AS 1105의 원천 신뢰성과 감사 주장의 개념(재무 분야), https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105 . 개발 분야의 표 및 항목 정의는 자체 제안이다.

단일 발행 v에 대해 의무 집합 U_v를 원천과 규칙에서 독립 생성한다. 각 의무 u의 상태를 pass/fail/unknown/not-applicable로 기록한다. 제안 정량식:

$$
C_v=\frac{\#\{u\in U_v: u\text{ assessed}\}}{|U_v|},\qquad
F_v=\frac{\#\{u\in U_v: u\text{ failed}\}}{\#\{u\in U_v: u\text{ assessed}\}}.
$$

C_v는 평가 커버리지, F_v는 실제 평가한 의무 중 실패 비율(0~1). assessed에는 pass/fail만 포함, 계약상 적용 제외는 U_v에서 사전 제거하고 개수를 별도 기록. 분모 0은 NA. fail=0이고 coverage가 낮은 것은 성공이 아니다. 위험도가 높은 의무는 하나라도 unknown이면 발행을 보류하는 정책을 제안한다. 이는 품질 측정의 설계이지 PCAOB가 위 식을 요구하는 것이 아니다.

### 1.2 시간: 당시 알고 있던 것과 지금 확인한 것

원천 이벤트 e에 발생 시각 t_event, 실제 관측 시각 t_seen, 해당 버전의 적용 범위와 유효 구간을 붙인다. 판정 시각 t_d, 발행 절단점 t_c, 발행 시각 t_p, 읽는 시각 t_q를 분리한다. 모든 시각 단위는 UTC timestamp; 차이는 초 또는 ms.

$$
I(t_d)=\{e:t_{seen}(e)\le t_d,\; e\text{ is in decision scope}\}.
$$

과거 판정 복원은 I(t_d)와 당시의 판정 규칙만 사용한다. 현재 유효성은 t_c까지 관측된 변경과 적용 범위에 근거한다. 뒤늦게 알려진 증거는 현재 판정의 재검토 사유이지만 과거 정보집합을 수정하지 않는다.

디지털 보존 분야 Software Heritage는 원천 저장소 상태를 관측한 crawl 시각과 파일/커밋/스냅숏 관계를 보존하는 공개 사례다. https://registry.opendata.aws/software-heritage/ . 이를 우리 프로젝트에 옮길 때 git commit 작성 시각과 수집 시각, 발행 시각을 분리하자는 것이 제안이다. 이 자료 자체가 사람이 판정할 당시 무엇을 실제 읽었는지 보여 주는 것은 아니다.

### 1.3 독립 복원은 단순 링크 조회와 별도 점수

PCAOB AS 1215 .06A는 이전에 해당 감사에 참여하지 않은 경험 있는 감사자가 문서로부터 수행 절차, 증거, 결론, 작업자 및 검토자를 이해할 수 있어야 한다고 규정한다. .08은 최종 결론에 반하는 중요한 정보와 대응 기록도 포함하도록 한다. 2026-12-15 적용 예정 개정과 현행 본문을 혼동하지 않는다. 출처: https://pcaobus.org/oversight/standards/auditing-standards/details/AS1215 ; https://pcaobus.org/oversight/standards/auditing-standards/details/as-1215--audit-documentation-%28effective-on-12-15-2026%29 .

D103 전이: 제3자 또는 원판정의 결과/설명을 숨긴 별도 평가자에게 원천 bundle을 제시한다. 원천 URI·revision·내용, 당시 규칙, 채택/기각 근거, 반대 근거와 그 처리 이유를 답하게 한다. 기록 복원과 규칙의 정당성은 분리한다.

$$
R_{retrieve}=\frac{N_{retrieved}}{N_{expected\ anchors}},\quad
R_{replay}=\frac{N_{matched\ decisions}}{N_{eligible\ deterministic\ decisions}}.
$$

N은 각각 원천 anchor 또는 판정 수[건]. 접근 불가, 원천 유실, 권한 실패는 unknown으로 원시 분모에 남기며, replay eligible의 조건은 사전에 결정적 규칙·환경을 확보한 판정으로 제한한다. 별도로 N_eligible/N_all을 표시한다. 인간의 판단에는 재실행의 bit-exact 일치를 요구하지 않고 독립 리뷰의 근거 및 결론 일치를 측정한다. 예를 들어 2명의 평가자가 각각 독립 평가한 agreement=동일 범주 수/공통 평가 수; 동일 동의가 곧 진실은 아니다. 동일 에이전트가 만든 근거 요약을 그 에이전트가 재평가하는 것은 독립적 복원으로 세지 않는다. 수치: 이 프로젝트에서의 독립 복원률 및 평가자 간 일치율은 not found. 근거와 한계: 위 AS 1215, AS 1105.

## 2. (b) 인접 분야의 방법, 공식 및 이전 경계

### 2.1 통신·제어: Age of Information과 Query Age of Information

Yates, Sun, Brown, Kaul, Modiano, Ulukus (2021), IEEE Journal on Selected Areas in Communications 39(5), 1183–1210, Age of Information: An Introduction and Survey, https://doi.org/10.1109/JSAC.2021.3065072 ; 공개 저자 원고 https://arxiv.org/abs/2007.08564 . AoI는 수신자가 가진 최신 정보의 생성 시각과 현재 시각 차이를 측정하며, 단순 전송 지연과 구분한다.

$$
\Delta_i(t)=t-u_i(t),\qquad
\overline{\Delta}_i=\frac{1}{T}\int_0^T\Delta_i(t)\,dt.
$$

i는 정보원, u_i(t)는 t에서 사용할 수 있는 가장 최근에 생성된 정보의 생성 시각, T는 관측 시간, Delta와 평균의 단위는 초. D103에 맞춘 변형에서는 t_c까지 요구된 원천 revision의 적용 여부와 별도로, 원천 조회/검증이 커버한 watermark w_i(t)를 기록한다. 단순 조회 시각은 완전한 수집 범위를 보증하지 않으므로, 원천 이벤트 커버 범위를 증명할 수 있을 때만 w를 진행시킨다.

Chiariotti, Holm, Kalør, Soret, Jensen, Pedersen, Popovski (2022), IEEE Transactions on Communications 70(3), 1606–1622, Query Age of Information: Freshness in Pull-Based Communication, https://doi.org/10.1109/TCOMM.2022.3141786 ; 공개 원고 https://arxiv.org/abs/2105.06845 . 수신자가 데이터를 사용하는 특정 시점에 정보 신선도를 측정하는 모델이다. 원 연구는 packet erasure channel 및 제한된 전송 기회, 주기적·확률적 질의라는 조건의 최적화 결과이지 지식 그래프에 대한 실측이 아니다.

D103에서 결정을 사용하는 시각 집합 q_1,...,q_m에 대한 표본 평균을 제안한다.

$$
QAge_i=\frac{1}{m}\sum_{j=1}^{m}[q_j-w_i(q_j)],\quad
Gap_i(t_c)=\max(0,t_c-w_i(t_q)).
$$

m은 사용 사건[건], 각 항은 초. w가 불명확하면 값을 만들지 않고 unknown. 과거 버전의 불변 artifact는 생성 시각이 오래되어도 정확하다. 따라서 신선도와 버전 불일치를 서로 다른 변수로 관리한다.

$$
S_i=1\{r^{observed}_i\ne r^{required}_i(t_c,\text{scope})\}.
$$

S_i는 0/1; r은 정확한 revision ID. 정의된 scope와 해당 원천에 관해 비교 가능할 때만 평가한다. 원천 값이 변하지 않아도 확인을 오래 못했으면 높은 Gap과 S unknown이 동시에 가능하다. 반대로 오래된 당시 근거라도 판정 복원에 필요한 r과 정확히 일치하면 S=0이다. 최신 파일로 과거 원천을 덮어쓰지 않는다.

**전이 가능:** 재검증 빈도를 단순 cron 주기가 아니라 판정 사용 시점, 변경 통보, 원천 커버리지와 함께 결정. **불가:** 패킷 모델의 최적 전송 주기나 실제 지연 값을 우리 프로젝트 SLA로 복사. 적절한 watermark 상한, TTL, QAge 초/분 범위: not found.

### 2.2 데이터베이스 이론: 증분 계산이 전체 계산과 동일해야 함

Budiu, Chajed, McSherry, Ryzhyk, Tannen (2023), PVLDB 16(7), 1601–1614, DBSP: Automatic Incremental View Maintenance for Rich Query Languages, https://doi.org/10.14778/3587136.3587137 ; 원문 https://www.vldb.org/pvldb/vol16/p1601-budiu.pdf ; 구현 https://github.com/vmware/database-stream-processor . 2025년 Budiu, Ryzhyk, Zellweger 등, The VLDB Journal 34, article 39, 확장 논문 https://doi.org/10.1007/s00778-025-00922-y .

2023 논문은 데이터베이스 스냅숏의 시계열과 차분을 구분하고, SQL·Datalog 등 여러 질의의 증분 변환을 형식적으로 구성한다. 원 논문의 시간은 트랜잭션 순서이고 벽시계 시간이 아니다. 정수 multiplicity의 차분 모델을 다음처럼 요약할 수 있다.

$$
D_t=D_{t-1}+\delta D_t,\qquad V_t=Q(D_t),
$$
$$
\delta V_t=Q(D_t)-Q(D_{t-1}),\qquad
Q^\delta=\mathcal D\circ \uparrow Q\circ\mathcal I .
$$

D_t는 데이터베이스, Q는 뷰를 정의하는 결정적 질의, V_t는 질의 결과, delta는 삽입 +1·삭제 -1 등 부호 있는 행 multiplicity, I는 시간 순서 적분(누적), D는 차분, up-arrow는 시계열 각 원소에 Q 적용. 모든 행 수의 단위는 행[건]. 논문 pp.1601–1602는 일부 기본 연산의 증분형에 대한 크기 비례 복잡도 논의를 제공한다. 이를 모든 재귀·집계·원격 소스 검증의 지연 상한으로 해석하면 안 된다.

D103에서 가장 먼저 할 일은 증분 엔진 구매가 아니라 **서로 다른 두 변경 장부를 대사**하는 것이다. 독립 원천 예상 집합 E_v, 실제 발행 내용 G_v, 검증된 전 버전 E_{v-1}, G_{v-1}에 대해:

$$
\delta E_v=E_v-E_{v-1},\quad \delta G_v=G_v-G_{v-1},
$$
$$
R_v=\delta G_v-\delta E_v,\quad \|R_v\|_1=\sum_x|R_v(x)|.
$$

각 레코드/관계/값/revision을 식별하는 정규 키 x의 multiplicity 차분이다. 잔차 norm은 상쇄되지 않는 불일치 multiplicity 수[건]. 0은 정의된 투영과 검증된 전 버전 및 완전한 원천 변경 장부 조건에서만 의미가 있다. 전 버전이 잘못됐는데 변화가 없으면 차분은 이를 발견할 수 없으므로, 전체 독립 기준판이 선행하고 정기 전체 대사가 필요하다. 기대와 실제의 단순 건수 차는 +1과 -1이 상쇄될 수 있지만 L1은 그 차를 분리한다.

범위 선택 제안:

$$
A_{src}=\mathrm{keys}(\delta E_v),\quad
A_{obs}=\mathrm{keys}(\delta G_v),\quad
A=\mathrm{closure}_{dep}(A_{src}\cup A_{obs}).
$$

A는 변경 의무/제품 ID 집합[건]. 폐포는 역의존, 전이 경로, 삭제 전의 관계, 규칙/shape/CQ/인덱스/권한·수집기 변경, 시간 의존성까지 고려한다. 부재 조건 및 신규 대상 발견 질의는 기존 반환 행에 나타난 ID만으로 의존성을 구하면 안 된다. 전체에 적용되는 규칙 변경·누락된 원천 이벤트·불명확한 dependency·비결정적 외부 자료의 경우 전체 검사 또는 unknown. 동일 조건에서 다음을 검증해야 한다.

$$
Fail_{full}(v)\setminus Fail_{selected+reused}(v)=\varnothing .
$$

Fail은 실패한 고유 의무 집합. skipped 결과를 재사용할 때 원천 snapshot·규칙·쿼리·환경의 동등성을 별도로 입증한다. 이전 결과를 단지 날짜가 가깝다고 재사용하지 않는다. 위는 D103의 안전 판정 제안이며 DBSP가 불완전한 업무 의존 그래프를 자동 검증한다는 뜻이 아니다.

**회귀 비용 예:** 영향 범위 산정, 관측 변화 계산, source API fetch, 인덱스 유지 비용까지 포함한 전체 지연을 비교한다. 조회 한 건의 latency가 낮아도 증분 전체 비용이 줄지 않을 수 있다. 직접 프로젝트 수치: not found. DBSP 이론과 위 차분식은 수학적 기반이지 특정 도구의 성능을 입증하는 벤치마크가 아니다.

### 2.3 소프트웨어 시험: 변형 관계·독립 정답·발행 보존 오라클

Zhuang, Li, Meng, Ma, Wang (2023, PVLDB 17(4), 836–848; VLDB 2024), Testing Graph Database Systems via Graph-Aware Metamorphic Relations (Gamera), https://doi.org/10.14778/3636218.3636236 ; 기관 서지 https://researchportal.hkust.edu.hk/en/publications/testing-graph-database-systems-via-graph-aware-metamorphic-relati/ . 그래프의 구조를 활용한 변형 관계 기반 질의 시험이다. Liu, Lan, Du, Li, Lu, Jiang, Du (2024), ISSTA, Testing Graph Database Systems with Graph-State Persistence Oracle (GraspDB), https://doi.org/10.1145/3650212.3680311 ; 학회 원문 설명 https://2024.issta.org/details/issta-2024-papers/54/Testing-Graph-Database-Systems-with-Graph-State-Persistence-Oracle . 쓰기 연산을 포함하여 그래프 상태와 부분 상태의 보존 관계를 검사한다.

Yin, Liu, Basin (2025), Proceedings of the ACM on Management of Data 3(4), Testing Graph Databases with Synthesized Queries (GQS), https://doi.org/10.1145/3749186 ; 저자 공개 사본 https://people.inf.ethz.ch/basin/pubs/sigmod2026.pdf . 합성 그래프에서 기대 결과 값을 먼저 고르고 그 값을 반환할 질의를 만든다. 원문은 두 질의가 같은 방식으로 틀리거나 부분집합 관계를 만족해도 둘 다 틀릴 수 있음을 설명한다. D103에서 같은 그래프의 두 CQ 결과가 일치하는 것을 독립 원천과의 일치로 대체할 수 없는 직접적인 이유다.

D103 변형 관계 제안(특정 그래프 엔진 검증이 아닌 발행 파이프라인의 검사):

| 변형 T | 내용 질의의 예상 관계 | 대상 결함/주의 |
|---|---|---|
| 같은 원천/설정으로 재발행 | Q(G')=Q(G) | 비결정적 생성; 실행 ID·timestamp 등 변동 필드는 계약상 투영에서 제거 |
| 무관 제품 레코드 추가 | 제품 p에 고정한 Q_p(G')=Q_p(G) | 불필요한 영향 전파; 전역 집계에는 성립 안 함 |
| 승인된 결정 하나 추가 | 특정 ID와 타입의 결과 변화만 +1 또는 정해진 행 집합 | 추가 누락, 중복, 잘못된 귀속 |
| 승인된 삭제/대체 | 삭제 키는 제거, 새 키와 대체 이유 추가 | 정상 삭제를 항상 오류로 취급하지 않음 |
| 과거 버전을 현재로 잘못 표기 | 역사 CQ는 일치할 수 있으나 현재 CQ의 기대 delta와 revision은 불일치 | stale-all, 내용과 표제의 불일치 |
| 입력 관계 순서나 직렬화 순서만 바꿈 | 순서 무관 쿼리의 결과 집합 불변 | 생성기/엔진의 순서 의존; ORDER BY/LIMIT 등은 별도 조건 |

형식(제안):

$$
MR(T,Q,G)=1\{Q(T(G))=\phi_T(Q(G))\}
$$

T는 통제된 입력 변환, phi_T는 그에 대해 독립 계산한 결과 변환, MR은 충족 여부 0/1. 양쪽 결과의 RDF term/type/언어 태그, 중복의 의미, 정렬을 고정한다. 변형 결과는 예상 관계에 대한 검사이며 사실 정확성 검증이 아니므로, 절대 정답 오라클과 병행한다. 질의 생성에는 LLM을 보조로 사용할 수 있지만 기대 결과는 독립 원천에서 계산하고 버전 고정한다. 검사 엔진 자체의 오류를 의심할 때 다른 저장소 또는 독립 계산 경로를 비교하되 공통 라이브러리 오류도 가능하다고 기록한다. 근거: 위 Gamera/GraspDB/GQS 논문.

### 2.4 제조 통계: 표본 감사의 확률과 한계

NIST/SEMATECH e-Handbook of Statistical Methods, Lot Acceptance Sampling, https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc211.htm ; https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm . 로트 수입검사는 무작위 표본의 결함수로 수입 여부를 판단하는 방법으로 제조 공정 전체의 품질관리와 구별된다. 그래프에서 원천 파일을 사람 또는 별도 프로그램으로 재확인하는 비용이 큰 경우 보조 표본 감사에 적용 가능하다.

유한 모집단 N건, 실제 결함 D건, 비복원 단순무작위 표본 n건, 합격수 c건이라면 결함수 X는 hypergeometric이고:

$$
P(X\le c)=\sum_{k=0}^{c}\frac{\binom D k\binom{N-D}{n-k}}{\binom N n}.
$$

n,c,D,N의 단위는 고유 감사 의무[건], 확률은 무차원. 조합이 불가능한 항은 0. c=0에서 미검출 확률은 binom(N-D,n)/binom(N,n). 큰 N, n/N이 작으면 p=D/N에 대해 (1-p)^n으로 근사 가능. 예를 들어 p=0.01일 때 미검출 확률을 0.05 이하로 만들려면 n≥ceil(log(0.05)/log(0.99))=299건이라는 계산 결과를 얻는다. p=0.001이면 2995건. 이는 가정된 독립에 가까운 표본 설계 수치이지 D103 실제 오류율이 아니다. NIST의 예시 (n=52,c=3)는 p=1% 로트의 수입 확률 0.998, p=10%에서 0.223을 보고한다. https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm .

원천 manifest 자체가 빠져 있거나 표본을 관측 그래프에서만 추출하면 누락 레코드의 추출 확률이 0이므로 위 계산을 적용할 수 없다. 층화(제품, 원천 유형, 변경/비변경, 중요도)를 사전에 정하고 source frame에서 추출한다. 중대한 의무는 전수 검사, 표본은 저위험 원천 확인 또는 선택 검증 누락의 감시 용도. 군집 결함·공통 생성기 오류·권한 누락은 독립 무작위 샘플 모델과 다르다.

### 2.5 ML: 선택 정책의 미검출 위험을 따로 보정

Angelopoulos, Bates, Fisch, Lei, Schuster (2024), ICLR, Conformal Risk Control, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; 원문 https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf . 단조·유계이며 교환 가능한 loss의 표본에 대해 기대 손실을 제한하는 정리를 제공한다. 이를 검증 선택기의 통계적 보조 안전장치로 검토할 수 있다.

제안: 각 독립 발행 i에서 전체 검사와 독립 결함 정답으로 확인한 결함 의무 집합 F_i, 임계값 lambda에 의해 검사한 결과로 검출된 집합 H_i(lambda). 검사 범위가 lambda에 대해 중첩되어 증가한다고 정한다.

$$
L_i(\lambda)=
\frac{|F_i\setminus H_i(\lambda)|}{|F_i|},\quad
\widehat R_n(\lambda)=\frac1n\sum_{i=1}^n L_i(\lambda).
$$

F_i가 비면 FN 손실 0으로 별도 정의하고 실제 결함이 있는 발행에서의 비율도 별도 보고한다(빈 발행이 많아 평균을 희석하지 않게 하기 위함). 각 발행의 loss [0,1], n=보정 발행 수[건]; 한 발행 내부의 질의 횟수를 n으로 세지 않는다. CRC의 원 논문 식에서 B=1일 때:

$$
\hat\lambda=\inf\{\lambda:\frac{n}{n+1}\widehat R_n(\lambda)+\frac{1}{n+1}\le\alpha\},
\quad \mathbb E[L_{n+1}(\hat\lambda)]\le\alpha.
$$

이 결론은 교환 가능한 loss 함수, 단조 비증가, 우연속, 유계 B 및 최대 검사 범위에서 loss≤alpha인 조건에서 성립한다(원문 Theorem 1). 집합이 비면 최대 범위로 가는 정의를 따른다. 우리 사례에서 그 최대 범위는 전체 검사이며, 전체 검사 자체의 오라클이 틀리면 보장은 무효다. 데이터가 새 에이전트, 새 그래프 생성기, 새 schema로 바뀌면 교환가능성 가정이 위협받는다. 기대 손실 보장이 한 개의 새 발행마다 결함이 없음을 보장하지 않는다. 필수 의무의 결정적 판정은 유지하고, 비필수 확대 검사만 ML 선택 후보로 삼는다. 이 프로젝트에서 적용한 실측이나 보정 샘플 수는 not found.

### 2.6 운영연구: 검증 순서와 비용의 최적화(자체 제안)

비용이 큰 검사를 언제 실행할지는 검출의 완전성 문제와 별도다. 검사 j의 비용 c_j [ms] 또는 CPU-ms, 결함 유형 k의 예상 발생 확률 p_k, 놓쳤을 때 비용 h_k [프로젝트 비용 단위], 검사 j가 k를 검출할 수 있는지 a_jk ∈ {0,1}를 사전 측정한다. 비용 제한 B_ms, 필수 검사 집합 M에서 다음 커버리지 최적화는 D103의 제안이다.

$$
\max_{x,y}\sum_k p_k h_k y_k,\quad
\sum_j c_j x_j\le B_{ms},\quad
y_k\le\sum_j a_{jk} x_j,\quad x_j=1\;(j\in M),
\quad x_j,y_k\in\{0,1\}.
$$

x는 선택 여부, y는 해당 유형을 한 개 이상 검사할 수 있는지. 목적함수는 기대 회피 손실 단위. 실제 검출 확률이 1 미만이면 a를 단순 0/1로 대신하지 말고 관측 분포와 상관을 모형화한다. M 비용이 예산을 넘으면 제약 불능으로 보류한다. 가중치를 근거 없이 만들어 순서를 확정하지 않는다. 중복 검사를 단순 합산하지 않는 원리를 보여 주는 제안이며, D103에서 이미 최적화되었거나 다른 분야의 특정 실측 결과라는 뜻이 아니다. 관련 원리의 근거: 위험에 따라 감사 증거 양을 달리하는 AS 1105 .05 https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105 ; QAoI의 제한 자원 최적화 https://doi.org/10.1109/TCOMM.2022.3141786 ; 검증 손실 제한 https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

운영 시 빨리 실패를 알리는 순서와 합격을 위해 모두 완료해야 하는 필수 검사를 분리한다. 시간 부족을 PASS로 바꾸지 않는다. 실제 a_jk, p_k, h_k 및 비용 예산은 not found.

## 3. (c) 인접 분야의 보고 수치와 전이 조건

| 출처·연도·venue | 보고 수치·분모 | 의미와 한계 |
|---|---|---|
| Zhuang 등 2023 PVLDB 17(4), VLDB 2024 | 7개 GDB에서 logic bug 39건, 그중 15건 확인·3건 수정(보고 당시) | 발견한 고유 버그 수; 전체 존재 버그 수와 그래프 발행 recall은 not found. https://doi.org/10.14778/3636218.3636236 ; https://nus-test.github.io/event/240220/ |
| Liu 등 2024 ISSTA | 4개 엔진의 미보고 고유 버그 77건 중 58건 확인, 43건 수정, 31건 쓰기 관련 | 버그 수; 분모는 발견한 버그 또는 시험 엔진이지 D103 오류 모집단 아님. https://2024.issta.org/details/issta-2024-papers/54/Testing-Graph-Database-Systems-with-Graph-State-Persistence-Oracle |
| Yin 등 2025 Proc. ACM Manag. Data 3(4) | Neo4j, Memgraph, FalkorDB, Kùzu 4개 GDB에서 새 버그 36건, 그중 logic bug 26건; 일부 최대 5년 미검출 | 합성 질의 엔진 시험, 운영 snapshot 검출률·ms는 not found. https://people.inf.ethz.ch/basin/pubs/sigmod2026.pdf ; https://doi.org/10.1145/3749186 |
| NIST 로트 검사 예시(기초 방법) | n=52건, c=3건, p=1%~12%의 예시에서 수입 확률 0.998~0.115 | 큰 N 대비 작은 표본의 이항근사; 우리 graph 오류 분포가 아님. https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm |
| Gastinger 등 2024 NeurIPS Datasets and Benchmarks | 5개 분야, 8개 데이터셋, 최대 약 5,300만 temporal edges; 시간순 70/15/15% edge 분할 | 미래 링크 예측 실험; 새 snapshot의 출처 진실 검증 수치가 아님. https://proceedings.neurips.cc/paper_files/paper/2024/file/fda026cf2423a01fcbcf1e1e43ee9a50-Paper-Datasets_and_Benchmarks_Track.pdf |
| Gene Ontology Consortium 2023 Genetics 224(1) | GO molecular function term 추가 315·obsolete 65·merge 143, cellular component 34·19·162, biological process 217·782·254(논문 표의 최근 약 2년간 변화 항목별 건수) | 개념 개정에 따른 정상 변화; merge와 obsolete를 임의 합산하지 말 것. https://academic.oup.com/genetics/article/224/1/iyad031/7068118?searchresult=1 ; https://doi.org/10.1093/genetics/iyad031 |
| Gene Ontology Consortium 2026 Nucleic Acids Research 54(D1), D1779–D1792 | 2025년 7월 실험 근거 annotation 1,135,364건, 185,000편 넘는 논문(직접 protein binding GO:0005515 annotation 제외). histone 관련 용어 폐기 시 2,000건 넘는 annotation 수동 검토 | 정상 개정에도 광범위 영향이 발생함; 논문에 보고된 annotation 수와 재검토 수이지 오류 비율 아님. https://pmc.ncbi.nlm.nih.gov/articles/PMC12807639/ ; https://doi.org/10.1093/nar/gkaf1292 |
| Software Heritage 공식 dataset 문서 | 2025-10-08 전체 graph 약 535.3억 nodes, 1조35억여 edges; 2026-06-04 약 586.8억 nodes, 1조1,010억여 edges. 원본 문서의 정확값은 아래 §4 | 그래프 규모이지 품질/검출률 아님. https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html |
| Püroja 등 2024 TPCTC 2023 논문집 | LDBC SNB Interactive v2의 deep delete, 경로 질의, 큰 규모 지원; SF1=1 GiB 기준 직렬화 크기, 초기 90%와 업데이트 10%를 합한 크기로 규정 | SF는 질의 지연이나 노드 수가 아님. https://doi.org/10.1007/978-3-031-68031-1_8 ; https://github.com/ldbc/ldbc_snb_docs/blob/main/data.tex |

**해석 주의:** 발견 버그 수에 대한 단순 비율은 각 논문이 다룬 모집단과 조사 종료 시점의 결과로만 해석한다. 다른 논문끼리 더 높은 recall이라고 순위를 매기지 않는다. GO 2026 논문의 정정 기록은 이름 표기 수정이다. https://doi.org/10.1093/nar/gkag678 . 이 정정은 그래프의 내용 결함 자체가 발견되었다는 뜻이 아니다.

2021~2026의 흐름을 정리하면, (1) 2021~2022년은 정보 신선도와 실제 사용 시점 분리, (2) 2023~2024년은 일반화한 증분 계산과 그래프 쓰기/변형 오라클 및 시간 순서 평가, (3) 2025~2026년은 독립 정답 기반 그래프 엔진 시험, 전자 감사 근거 통제, 실제 대규모 그래프의 개정과 범위 축소판 관리가 본 사례에 관련된다. 위 연구의 시간 순 정리이며 이 분야 전체 연구량을 계량한 주장은 아니다.

우리 제품에서의 count-only vs shape vs CQ vs source-version별 결함 검출률, 원천 I/O를 포함한 latency 범위, 정책별 허용 미검출률, 최신성 시간 한계의 공개 직접 비교 연구: **not found**. 따라서 이 수치들은 목표나 보증치가 아니라 검증할 가설의 근거이다.

## 4. (d) 공개 버전 그래프, 의도적 축소판 및 실제 결함 사례

### 4.1 특히 적합한 신규 자료: Software Heritage

Software Heritage의 그래프는 파일 내용의 식별자, 디렉터리, 커밋/revision, release, origin에서 관측한 snapshot을 연결하는 Merkle DAG이다. 초기 데이터 공개: Pietri, Spinellis, Zacchiroli (2019), The Software Heritage Graph Dataset, 공개 자료 https://zenodo.org/records/2583978 . 2021~2026년 자료와 정정은 공식 문서 https://docs.softwareheritage.org/devel/swh-export/graph/dataset.html ; 최신 문서 경로 https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; 접근·라이선스 https://registry.opendata.aws/software-heritage/ .

| 배포 종류/버전 | 공개 문서에 있는 크기 또는 결함 | D103 검증 자료로서 의미 |
|---|---|---|
| 2025-10-08 전체 | 53,529,848,761 nodes, 1,003,518,287,197 edges, compressed 15 TiB | 전체 범위 기준 후보 |
| 2026-06-04 전체 | 58,675,740,295 nodes, 1,101,018,460,510 edges, compressed 16 TiB | 후속 실제 공개 버전, 시점 holdout 후보 |
| 2025-10-08-history-hosting | 1.7 TiB compressed, origin/snapshot/release/revision 및 root 위주; 대부분 directory/content 제외 | **의도적으로 범위를 좁힌 공개 그래프**. 전체판으로 오표기하면 누락 시험, 축소판 계약이면 정상 음성 대조군 |
| 2026-03-02-history-hosting | 2.0 TiB compressed, 같은 범위 제한 | 다른 시점의 축소판 |
| 2024-08-23-popular-500-python | compressed 23 GiB, 원천 선택 기준에 따라 추출한 subset; 443개 archived repos의 subset으로 문서 설명 | 작은 상대 규모지만 로컬에서도 큰 자료. 임의 전체 모집단 표본 아님 |
| 2020-05-20 전체 | 문서에서 snapshot edge 누락 문제로 deprecated 표시 | 오래된 실제 결함 자료. 일부러 만든 오류가 아니라 알려진 결함; 연구기간 전이지만 최신 공개 문서에서 확인 가능한 비교 대상 |
| 2022-12-07 전체 | 문서의 erratum: author/committer timestamp가 Europe/Paris 기준 1 또는 2시간 뒤로 이동 | 시간 정확성과 stale 판정 오류의 실제 후보, 정확한 수정 레코드 정답은 별도 마련 |
| 2025-10-08 재업로드 | 2025-12-08 당일 압축 문제 수정; 문서는 정확성에는 영향 없었다고 설명 | 내용 동일·물리 표현 변경의 음성 대조군. 당시 잘못 압축된 배포본 접근 가능 여부 not found |

출처(표 전체): https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; https://docs.softwareheritage.org/devel/swh-export/graph/dataset.html . 정확한 수는 각 배포의 문서 표에 따른 노드 및 간선 수이며 RDF triple 수로 해석하지 않는다. 2026-06-04 이후 해당 압축 형식에는 swh-graph v12 이상이 필요하다는 공식 변경 기록이 있다. 접근: AWS S3 공개, 로그인 없이 --no-sign-request 사용 가능. Graph Dataset의 그래프 구조는 CC BY 4.0이며 파일 내용에는 자동으로 동일 라이선스를 부여하지 않는다. 대량 접근 약관과 Ethical Charter 및 LLM 이용 원칙도 준수해야 한다. https://registry.opendata.aws/software-heritage/ . 일반 API로 대량 추출하지 않는다(https://www.softwareheritage.org/legal/api-terms-of-use/).

예시 확인 명령(다운로드 전체를 이번 조사에서 실행하지 않음):

~~~sh
aws s3 ls --no-sign-request s3://softwareheritage/graph/2025-10-08/
aws s3 ls --no-sign-request s3://softwareheritage/graph/2025-10-08-history-hosting/
aws s3 ls --no-sign-request s3://softwareheritage/graph/2026-03-02/
~~~

동일한 원천 origin과 버전, 고정된 revision의 도달 가능 관계를 전체판과 축소판에서 비교한다. 구체적 CQ: 지정 origin visit이 가리키는 snapshot, 지정 snapshot branch의 revision 또는 target, release의 대상 및 root, content 경로. 축소판에 있어야 할 history 관계와 없어도 되는 내용 관계를 사전 구별한다. 전체판에서만 기대하는 path가 전체판이라고 주장한 축소판에서 비어 있으면 누락 후보다. 축소판으로 올바르게 선언한 경우 그 부재는 NOT_APPLICABLE이다. archive의 관측 범위가 원본 세계 전체를 완전히 보장하지 않으므로, 새 버전의 모든 변화가 오류라고 간주하지 않는다. 실제 결함이 있는 deprecated 2020판과 시간 erratum의 정확한 누락 ID 또는 수정 정답 전체 목록: not found. 대규모 자료에서의 실제 검사 latency: not found.

### 4.2 생명과학: Gene Ontology (GO)

Gene Ontology Consortium (2023), Genetics, https://doi.org/10.1093/genetics/iyad031 ; Gene Ontology Consortium (2026), Nucleic Acids Research, https://doi.org/10.1093/nar/gkaf1292 . GO는 ontology, 근거 있는 annotation, 관계로 연결한 GO-CAM으로 이루어지며 계속 수정된다. 공개 아카이브는 2004년부터의 자료를 제공하며, 현대 배포는 ontology의 OWL/OBO, annotation과 통계를 포함한다. 이전 subset 중 유지되지 않는 것은 obsolete term을 포함할 수 있다. 원천과 필터 후 산출물도 구별하여 보존한다. https://geneontology.org/docs/go-archives/ . 이들은 정상적인 범위 및 날짜를 가진 자료로, 불완전하다는 이유만으로 잘못된 자료가 아니다.

실험용 고정 쌍 제안:

- 개발: https://release.geneontology.org/2024-01-17/ 및 https://release.geneontology.org/2024-11-03/ontology/index.html .
- 시간 holdout: https://release.geneontology.org/2025-07-22/ (DOI https://doi.org/10.5281/zenodo.16423886 ). 첫 번째 배포의 DOI https://doi.org/10.5281/zenodo.10536401 .
- 같은 release의 ontology/go.owl 또는 ontology/go-basic.owl을 선택하되 edition이 다른 파일을 동일 전체판으로 오인하지 않는다. GO 측 데이터 citation policy 및 dated PURL 예시는 https://geneontology.org/docs/go-citation-policy/ . CC BY 4.0으로 출처·release·라이선스·변경 표시를 명시한다. https://creativecommons.org/licenses/by/4.0/ . 공개 파일의 존재/형식을 배포 문서에서 확인했으며 모든 파일의 바이트/내용/정확한 두 버전 차이는 미검사.

GO 시험: (1) 같은 edition의 버전 A/B를 독립 파싱하여 term/annotation ID 및 관계를 정답으로 저장. (2) 정당한 obsolete/merge는 새 기준으로 승인. (3) B라고 표기한 A, B의 일부 새 관계 누락, B에 A의 폐기 전 annotation을 혼입, 범위가 다른 GO slim을 전체라고 표기한 mutant 생성. (4) 변형한 그래프에 대해서만 검사하고 gold를 동결. (5) 정상 B와 실제 범위를 선언한 slim에 대한 false positive 기록. 이는 공개 자료를 사용한 결함 주입 **프로토콜 제안**, 공식적으로 라벨된 오류 데이터셋이라는 뜻은 아니다. 실제 stale/누락 mutant 파일과 라벨이 완성된 공개 통합 벤치마크는 not found. 2026 GO 논문은 ontology 변경에 따른 annotation 재검토와 제거 사례를 보고하므로 정상 변경을 결함과 분리할 근거가 있다. https://pmc.ncbi.nlm.nih.gov/articles/PMC12807639/ .

### 4.3 시간순 데이터 및 그래프 쓰기 benchmark

Gastinger, Huang, Galkin, Loghmani, Parviz, Poursafaei, Danovitch, Rossi, Koutis, Stuckenschmidt, Rabbany, Rabusseau (2024), NeurIPS 37 Datasets and Benchmarks Track, TGB 2.0: A Benchmark for Learning on Temporal Knowledge Graphs and Heterogeneous Graphs, https://proceedings.neurips.cc/paper_files/paper/2024/hash/fda026cf2423a01fcbcf1e1e43ee9a50-Abstract-Datasets_and_Benchmarks_Track.html ; 전체 및 라이선스 appendix https://proceedings.neurips.cc/paper_files/paper/2024/file/fda026cf2423a01fcbcf1e1e43ee9a50-Paper-Datasets_and_Benchmarks_Track.pdf . 미래 edge 예측의 평가로 시간별 (s,r,o,t) 사건을 제공한다. 한 시점의 edge를 분할하지 않는 시간순 train/validation/test 방식은 우리 시험 설계에 유용하다. 특히 thgl-software, thgl-github는 논문의 appendix D에서 CC BY 4.0, node 정수 익명화로 기술된다. 다른 데이터에는 비상업 또는 커스텀 조건이 있으므로 일괄 상업 이용 금지/허용으로 묶지 않는다.

한계: 데이터에서 과거 edge가 나중에 안 보이는 것이 삭제라는 뜻은 아니다. 미래 예측용 negative는 결함 라벨이 아니며, 실제 증거로 채울 수 없는 링크를 모델이 예측했다는 이유만으로 참으로 쓰지 않는다. 기준 원천 로그의 cutoff 이전 prefix를 B로 고정하고 update batch를 의도적으로 건너뛴 prefix를 stale 후보로 만들 수 있다. 실제 발행 오류 라벨은 자체 생성해야 한다.

Püroja, Waudby, Boncz, Szárnyas (2024), TPCTC 2023 proceedings, The LDBC Social Network Benchmark Interactive Workload v2: A Transactional Graph Query Benchmark with Deep Delete Operations, https://doi.org/10.1007/978-3-031-68031-1_8 ; 저자 기관 설명 https://ir.cwi.nl/pub/34453 . 초기 데이터 및 업데이트 stream, 파라미터를 공개한다. https://ldbcouncil.org/benchmarks/snb/datasets/ ; v2 업데이트 목록 https://ldbcouncil.org/data-sets-surf-repository/surf/snb-interactive-v2-updates.html ; 교차 검증용 reference implementations https://github.com/ldbc/ldbc_snb_interactive_v2_impls . v2는 논문 시점에 draft였으며 공식 reference 저장소에는 audit 가능한 버전에 대한 제한 설명이 있다. 특정 현재 공식 감사 지위는 별도 확인 필요. 다운로드 페이지의 공개 접근은 확인했으나 해당 dataset 재배포 라이선스의 명문은 이번 검색에서 not found; 코드 라이선스나 논문 라이선스로 대체하지 않는다.

LDBC는 공개 update stream의 순서를 재생하는 통제 실험에 좋다. authorized deep-delete batch를 생략한 버전, 부분 적용, 추가/삭제 순서 오류를 만들고 독립 참조 구현과 비교한다. 노드 삭제가 연결된 관계의 유효성을 바꿀 수 있어 증분 폐포 검증에 적합하다. 단, 합성 소셜 그래프이므로 리뷰의 정당성 또는 source retrieval 성능의 증거는 아니다.

### 4.4 공개 자료의 증거 수준 총정리

| 자료 | 실제 버전 | 의도적으로 제한된 공개 자료 | 알려진 실제 결함 | 의도적 stale/incomplete D103 mutant |
|---|---|---|---|---|
| Software Heritage | 있음, 여러 날짜 | history-hosting, teaser | 누락 edge deprecated/시간 erratum | 직접 생성 필요 |
| GO | 있음, 날짜·DOI | ontology edition, GO slim, 원천/필터 제품 | obsolete term 포함 가능; 이를 곧 배포 오류로 보면 안 됨 | 직접 생성 필요 |
| TGB 2.0 | temporal snapshots/events | 시간순 분할, 일부 관계 예측 | package의 과거 데이터 오류 수정 기록(https://tgb.complexdatalab.com/docs/update/) | prefix drop 직접 생성 |
| LDBC SNB | 초기 graph+update stream | 규모 및 replay cutoffs | 공식 결함 라벨 자료 not found | batch skip 직접 생성 |

이들 중 프로젝트 질문과 가장 가까운 것은 SWH의 범위가 정해진 공개 축소 그래프와 known erratum이다. 그러나 요구→시험→리뷰→발행의 업무 의사결정과 결함의 독립 gold, 검증 latency까지 갖춘 공개 버전 그래프 통합 시험은 **not found**. 이 표의 D103 mutant는 배포할 때 변형 코드·base digest·source scope·seed·gold label·라이선스를 함께 공개해야 한다. 대규모 자료를 다운로드하지 않았으므로 개별 결함 ID/지연은 아직 확인하지 않았다.

## 5. (e) 비교 실험: 선택 검증의 blind spot과 지연

### 5.1 독립된 실험 계약

기존 D103의 K1~K5 미니 시험을 반복하지 않고 선택 범위 자체의 결함을 시험했다. 가설 H1: 실제 그래프에서 관측된 변경만 따라가는 방식은 정상적으로 발생해야 했지만 누락된 변화(전체 stale 포함)를 놓칠 수 있다. H2: 독립 원천 기대 변경과 관측 변경의 합집합에 기반한 범위는 여기서 더 많은 결함을 검출한다. H3: 적절한 조건에서는 선택 검증이 전체 검증보다 빠를 수 있다. 이는 일반적 성능 보증이 아니라 반증 가능한 실험 명제다. 근거: DBSP https://www.vldb.org/pvldb/vol16/p1601-budiu.pdf ; 독립 오라클 GQS https://people.inf.ethz.ch/basin/pubs/sigmod2026.pdf ; AS 1105 https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105 .

실제 시스템 실험 제안: 처음에 정확성 계약을 정해 원천에서 변경 이벤트와 기대 결과를 독립 기록하고 이전 전체 검사 기준판을 동결한다. 동일 공개 graph release와 동일 결함에 모든 비교군을 적용한다. 각 검사별 latency, 전체 end-to-end latency, 결함 ID별 검출 여부를 쌍으로 기록. 개발 세트의 날짜/프로젝트/결함 유형을 알고 검사 설계를 허용하고 holdout에서는 검사/가중치/threshold를 고정한다. TGB의 시간 분할은 참고 원칙일 뿐 70/15/15를 D103 고정 비율로 강제하지 않는다. https://proceedings.neurips.cc/paper_files/paper/2024/file/fda026cf2423a01fcbcf1e1e43ee9a50-Paper-Datasets_and_Benchmarks_Track.pdf .

비교군:

| 군 | 검사 |
|---|---|
| B0 | 타입/역할별 record count만 |
| B1 | C+S+Q+V+A 전체 검사(기준) |
| B2 | 관측 delta에서만 선택한 동일 검사 |
| B3 | 독립 원천 expected delta와 관측 delta의 union, 동일 검사 |
| D | 독립 expected vs observed signed delta 대사, 별도 검사 |
| 운영 확장 | union과 의존 폐포, 전체 fallback, 표본 감사, 독립 복원 |

C=건수, S=제한 shape, Q=기대 업무 연결 질의, V=revision 비교, A=원천값/판정 결과 비교, D=증분 대사. 아래 SQLite 모형은 각 판정의 test/review/artifact/decision 역할 행을 간선으로 표현하고 별도 ID를 가진 요구·변경 노드, 다중 hop, SHACL 엔진, 실제 원천 파일, 독립 리뷰/인과 판정 재실행을 구현하지 않는다. 실제 D103에서는 이들을 기존 K0~K5 계약으로 유지한다. SQLite query 사용 문서: https://docs.python.org/3/library/sqlite3.html ; https://www.sqlite.org/lang_select.html .

### 5.2 검출 및 시간 지표

결함 있는 스냅숏/정상 스냅숏을 별도 관측 단위로 먼저 측정한다. n_fault는 고유 오류 스냅숏 수, n_clean은 정상 수. 검사 j에 대해 TP_j=오류 스냅숏 중 하나 이상 검출, FN_j=하나도 검출하지 못함, FP_j=정상 스냅숏인데 오류 보고. 타임아웃/unknown은 별도 기록하며 통과로 보지 않는다.

$$
Recall_j=TP_j/n_{fault},\quad FPR_j=FP_j/n_{clean}.
$$

한 스냅숏에 여러 독립 결함을 넣었다면 개별 결함 검출률도 별도로 측정해야 한다.

$$
Recall^{defect}_j=\frac{|\{f\in F:\ f\text{ correctly localized by }j\}|}{|F|}.
$$

F는 결함 ID 집합, 분모는 고유 결함[건]이며 같은 defect의 여러 위반 행을 중복 계산하지 않는다. 아래 실험은 케이스 flag 수준만 계측하고 복수 결함의 정확한 localization recall은 미측정이다.

$$
L_j=t^{end}_j-t^{start}_j,\quad
p95_j=L_{j,(\lceil0.95m\rceil)},\quad
Speedup=\mathrm{median}(L_{full})/\mathrm{median}(L_{selected}).
$$

L 단위 ms, m은 해당 검사 반복 실행 수, p95는 정렬된 nearest-rank order statistic. 개별 median 합으로 전체 median을 대신하지 않는다. 실제 운영에서는 source fetch, network, query parsing, 저장, 큐 및 scope 계산을 포함한 end-to-end와 warm/cold를 별도로 계측한다. latency 측정의 시간 단위와 반복수는 다음 절의 자체 실험을 따른다.

### 5.3 이번 채팅에서 실행한 합성 증분 실험

환경: Python 3.13.5, sqlite 3.46.1, x86_64, 메모리 DB. dev는 각 1000판정, hold는 2000판정, 판정당 네 역할 행. 정상 업데이트는 시험 20개 revision 1→2 변경, 마지막 판정 삭제 및 새 판정 추가. 따라서 기본 행 수가 동일하다. 기대 데이터는 독립 원천 변경 이벤트를 흉내 낸 Python fixture에서 생성하며, 이를 복사해 별도 결함을 넣는다. 실제 독립된 수집 파이프라인은 아니고 통제 실험이다. 기존 기준판 p는 정확하다고 가정한다.

| 분할 | 사례 | 행 수 | C | S | Q | V | A | D | 관측만 | union | 전체 C~A |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| dev | clean | 4000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev | drop | 3999 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 |
| dev | swap | 4000 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 |
| dev | stale-one | 4000 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 |
| dev | bad-verdict | 4000 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 |
| dev | balanced | 4000 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 |
| hold | clean | 8000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| hold | stale-all | 8000 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 1 |
| hold | old-id | 8000 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 |
| hold | mixed | 8000 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |

1=불일치 검출, 0=검출하지 않음. drop은 필수 관계 삭제; swap은 동일 타입 다른 ID 연결; stale-one은 업데이트해야 했던 시험 revision 하나가 과거 상태로 남음; bad-verdict는 결정값 변경; balanced는 정상 4행을 예상 밖 새 판정 4행으로 교체. stale-all은 이전 graph 전체, old-id는 승인된 삭제/신규 추가를 적용하지 않음, mixed는 stale 시험과 별개의 잘못된 artifact 값을 동시에 넣음. S는 관측된 판정의 네 역할만 검사하는 shape proxy이고 SHACL 엔진 검증은 아니다. Q는 전체 업무 CQ가 아닌 ID/역할/연결의 정확 투영 비교. A는 실제 원천 fetch가 아니라 독립 기대값 비교이다. D는 전후 레코드 집합의 signed delta 일치 검사. 실제 표의 원천은 아래 §5.5의 실행 코드와 직접 결과이다.

| 검사 | 오류 스냅숏 TP/8 | FN | 정상 FP/2 |
|---|---:|---:|---:|
| C | 1/8 (12.5%) | 7 | 0 |
| S | 1/8 (12.5%) | 7 | 0 |
| Q | 5/8 (62.5%) | 3 | 0 |
| V | 3/8 (37.5%) | 5 | 0 |
| A | 2/8 (25%) | 6 | 0 |
| D | 8/8 (100%) | 0 | 0 |
| B2 관측만 | 5/8 (62.5%) | 3 | 0 |
| B3 union | 8/8 (100%) | 0 | 0 |
| B1 전체 C~A | 8/8 (100%) | 0 | 0 |

개발 오류 5개 중 관측만은 4개, hold 오류 3개 중 1개를 검출. union/전체는 각각 5/5 및 3/3. mixed에서 관측만이 스냅숏을 검출하더라도 두 결함 모두 검출했다는 뜻은 아니다. 테스트 설계자가 holdout도 만들었고 독립 blind test가 아니며 ID 영역도 완전히 분리되지 않았으므로, 실제 프로젝트 일반화는 할 수 없다. 단순 구체적 반례 H1은 재현 가능하다.

| 사례 | 관측만 선택 ID 수 | union 선택 ID 수 | 전체 scope ID 수 |
|---|---:|---:|---:|
| dev clean | 22 | 22 | 1000 |
| dev stale-one | 21 | 22 | 1000 |
| hold stale-all | 0 | 22 | 2001 |
| hold old-id | 20 | 22 | 2001 |
| hold mixed | 22 | 23 | 2000 |

전체 scope는 expected 또는 observed에 현재 등장하는 ID의 합집합. stale-all/old-id에서 2001인 이유는 삭제해야 할 과거 ID와 신규 ID가 모두 범위에 포함되기 때문이다. H1의 원인은 질의 품질이 아니라 검사 대상 선택이다. 관측 delta만 보아서는 발생했어야 할 변경을 알 수 없다.

### 5.4 직접 계측한 지연

각 10개 스냅숏에 검사별 20회, n=200회씩 실행하였다. per-check는 scope를 전체로 설치한 뒤 SQL 실행과 결과 물질화/비교, 선택군과 full은 scope 계산·테이블 설치·동일 C/S/Q/V/A 실행을 모두 포함. graph 준비, 원천 데이터 생성·외부 다운로드, 통신은 제외. D에는 집합 비교가 포함되며 일부 불일치에서 단락 평가가 있다. 반복은 정해진 순서로 실행, cold/cache/CPU 주파수/동시 실행의 영향을 통제하지 못했다. 전체 latency 비교의 분모는 각 모드의 200회이며, recall 분모 8과 다르다.

| 검사 | 실행 수 | median ms | p95 ms |
|---|---:|---:|---:|
| C | 200 | 1.194 | 2.456 |
| S | 200 | 1.398 | 2.867 |
| Q | 200 | 4.983 | 10.912 |
| V | 200 | 1.283 | 2.691 |
| A | 200 | 1.332 | 2.766 |
| D | 200 | 3.939 | 7.981 |
| B2 관측만 C~A (scope 포함) | 200 | 2.607 | 5.012 |
| B3 union C~A (scope 포함) | 200 | 2.665 | 5.252 |
| B1 전체 C~A (scope 포함) | 200 | 10.878 | 22.614 |

union과 전체를 비교하면 이 실행에서 median 비 10.878/2.665≈4.08배, p95 비 22.614/5.252≈4.31배. 이를 실제 원격 graph 서비스의 speedup이라고 주장하지 않는다. 구현은 기존/현재/기대 세 집합을 메모리에 보관하고 차분을 즉석 계산했으므로 대규모 graph에서 메모리 비용과 전체 읽기 비용을 별도 계측해야 한다. latency는 장치·데이터·질의·인덱스·캐시 종속. 이 수치의 출처는 다음 실행 코드이며 외부 논문 보고 수치가 아니다. 공개 SWH/GO/LDBC 실제 데이터 latency는 not found.

### 5.5 재현 코드(실제로 실행한 로직 전체)

아래 코드를 d103adj.py로 저장해 python d103adj.py 실행. 표준 라이브러리만 사용한다. flag와 scope count는 같아야 하고 시간은 환경에 따라 달라진다. 원천 기대 변화와 관측 변화를 따로 계산한다. 식별자를 한 판정에 묶은 단순 그래프이므로 다단계 영향 폐포, 외부 원천 진실성, 정규화된 RDF term, 멀티셋 RDF/SPARQL 검증과 동등하지 않다. SQLite SELECT/EXCEPT 문서 https://www.sqlite.org/lang_select.html ; Python sqlite3 https://docs.python.org/3/library/sqlite3.html .

~~~python
import sqlite3, random, statistics, time, platform
ROLES=('test','review','artifact','decision')

def old(n):
    return {(d,r,f'{r}-{d}',1,
             'pass' if r=='test' else 'approve' if r=='review'
             else 'accept' if r=='decision' else f'h{d}')
            for d in range(n) for r in ROLES}

def release(n):
    p=old(n); e=set(p)
    # independent authorized events: update twenty tests, delete one decision, add one
    for d in range(20):
        e.remove((d,'test',f'test-{d}',1,'pass'))
        e.add((d,'test',f'test-{d}',2,'pass'))
    e -= {x for x in e if x[0]==n-1}
    e |= {x for x in old(n+1) if x[0]==n}
    return p,e

def mutate(p,e,name,n):
    g=set(e)
    def replace(d,r,*,eid=None,rev=None,val=None):
        x=next(x for x in g if x[:2]==(d,r)); g.remove(x)
        g.add((d,r,eid if eid is not None else x[2],
               rev if rev is not None else x[3],
               val if val is not None else x[4]))
    if name=='drop': g.remove((50,'test','test-50',1,'pass'))
    if name=='swap': replace(50,'test',eid='test-51')
    if name=='stale-one': replace(0,'test',rev=1)
    if name=='bad-verdict': replace(50,'decision',val='reject')
    if name=='balanced':
        g -= {x for x in g if x[0]==50}
        g |= {(n+1,r,f'{r}-{n+1}',z,v) for d,r,i,z,v in e if d==50}
    if name=='stale-all': g=set(p)
    if name=='old-id':
        g -= {x for x in g if x[0]==n}
        g |= {x for x in p if x[0]==n-1}
    if name=='mixed':
        replace(0,'test',rev=1); replace(50,'artifact',val='wrong')
    return g

def setup(p,e,g):
    c=sqlite3.connect(':memory:')
    for t,rows in [('p',p),('e',e),('g',g)]:
        c.execute(f'CREATE TABLE {t}(d INTEGER,r TEXT,i TEXT,z INTEGER,v TEXT)')
        c.executemany(f'INSERT INTO {t} VALUES (?,?,?,?,?)',sorted(rows))
        c.execute(f'CREATE INDEX idx_{t} ON {t}(d,r,i)')
    c.execute('CREATE TABLE scope(d INTEGER PRIMARY KEY)')
    return c

def setscope(c,ids):
    c.execute('DELETE FROM scope')
    c.executemany('INSERT INTO scope VALUES (?)',[(i,) for i in sorted(ids)])

def check(c,k,p,e):
    def q(sql): return c.execute(sql).fetchall()
    def proj(t,cols):
        return set(q(f'SELECT {cols} FROM scope JOIN {t} USING(d)'))
    if k=='C':
        return q('SELECT r,count(*) FROM g GROUP BY r ORDER BY r')!=q(
            'SELECT r,count(*) FROM e GROUP BY r ORDER BY r')
    if k=='S':
        return bool(q('SELECT d FROM scope JOIN g USING(d) GROUP BY d '
                      'HAVING count(*)!=4 OR count(DISTINCT r)!=4')) or bool(
            q("SELECT d FROM scope JOIN g USING(d) WHERE r NOT IN "
              "('test','review','artifact','decision') LIMIT 1"))
    if k=='Q': return proj('g','d,r,i')!=proj('e','d,r,i')
    if k=='V':
        return bool(q('SELECT g.d FROM scope JOIN g USING(d) JOIN e '
                      'ON e.d=g.d AND e.r=g.r AND e.i=g.i '
                      'WHERE g.z!=e.z LIMIT 1'))
    if k=='A':
        return bool(q('SELECT g.d FROM scope JOIN g USING(d) JOIN e '
                      'ON e.d=g.d AND e.r=g.r AND e.i=g.i '
                      'WHERE g.v!=e.v LIMIT 1'))
    if k=='D':
        return set(q('SELECT * FROM g EXCEPT SELECT * FROM p'))!=e-p or \
               set(q('SELECT * FROM p EXCEPT SELECT * FROM g'))!=p-e

def ids(delta): return {x[0] for x in delta}
K='CSQVAD'
timings={k:[] for k in K}
select={k:[] for k in ('self','union','full')}
print(platform.python_version(), sqlite3.sqlite_version,platform.machine())
for split,n,names in [
    ('dev',1000,['clean','drop','swap','stale-one','bad-verdict','balanced']),
    ('hold',2000,['clean','stale-all','old-id','mixed'])
]:
    p,e=release(n)
    for name in names:
        g=mutate(p,e,name,n); c=setup(p,e,g)
        allids=ids(e|g); setscope(c,allids)
        flags=[int(check(c,k,p,e)) for k in K]
        for _ in range(20):
            for k in K:
                t=time.perf_counter_ns()
                check(c,k,p,e)
                timings[k].append((time.perf_counter_ns()-t)/1e6)
        selected=[]; ns=[]
        for mode in select:
            for _ in range(20):
                t=time.perf_counter_ns()
                s=ids(e|g) if mode=='full' else ids(g^p)
                if mode=='union': s|=ids(e^p)
                setscope(c,s)
                f=any([check(c,k,p,e) for k in 'CSQVA'])
                select[mode].append((time.perf_counter_ns()-t)/1e6)
            selected.append(int(f)); ns.append(len(s))
        print(split,name,len(g),''.join(map(str,flags)),*selected,*ns)
        c.close()
for k,x in (timings|select).items():
    x=sorted(x)
    print(k,len(x),round(statistics.median(x),3),
          round(x[(95*len(x)+99)//100-1],3))
~~~

코드의 공백·줄바꿈은 가독성을 위해 정리했으며 사용한 질의, fixture, 반복수, 시간 측정 순서는 실행한 것과 동일하다. random 모듈은 사용하지 않는다. SQL set comparison은 이 fixture에 맞춘 제한적 비교이며 실제 multiset, RDF blank node와 typed literal은 별도로 다뤄야 한다. 독립 source를 정확히 알고 있을 때 D가 매우 강한 oracle이 되는 것은 예상된 결과이고, 실제 원천에서 모든 기대 속성을 독립적으로 재구성할 수 있는지는 따로 검증해야 한다.

### 5.6 반증 조건과 운영 확장

다음은 실제 도입 전 사전 합의할 판정 계약의 제안이다.

1. 검증된 기준판과 완전한 원천 delta를 제공했는데도 선택 검증이 전체 검증의 필수 실패 의무를 하나라도 누락하면 안전 선택 가설을 기각한다. 위 합성 실험에서 관측만 선택은 이미 반례로 기각된다.
2. 전체 검사와 union 검사 양쪽이 같은 잘못된 oracle을 써서 통과하는 경우, 둘의 일치는 안전 증거가 아니다. 독립 공개 원천 및 인간 검토에서 잘못된 판정을 발견하면 oracle/검사 양쪽을 수정한다.
3. 정상 삭제, 정상 축소판, 내용이 동일한 재압축/재직렬화를 결함으로 오인하면 계약의 scope 또는 변형 관계를 수정한다. 반대로 범위를 전체라고 잘못 표기한 축소판을 통과시키면 실패.
4. timestamp가 오래됐다는 이유만으로 역사 판정을 잘못된 것으로 바꾸거나, 최신이라고 표기한 과거 그래프에서 revision 불일치를 검출하지 못하면 시간 모델을 기각한다.
5. 선택 검증이 source I/O·범위 산정·캐시 유지·재사용 증명까지 포함한 전체 지연에서 이점을 보이지 않으면 성능 목적의 채택을 유보한다. 절감률 및 SLA는 not found/미정; 실제 데이터에서 사전 합의.
6. CQ와 원천 값이 맞아도 독립 평가자가 근거·반대 근거·당시 판단 이유를 복원할 수 없다면 '결정 복원 완료' 표시는 금지한다.
7. holdout은 처음 평가한 이후 규칙을 고치는 데 사용되면 개발 세트가 된다. 새 시점/프로젝트/오류 유형으로 재시험한다. 상기 실험은 별도 blind holdout이 아니라 단순 분할 실험이다.

운영에 넣을 감사 이벤트 제안:

~~~text
publicationID, scopeID, parentVerifiedPublication, expectedSourceCutoff
sourceEventWatermarkBySource, observedGraphVersion, expectedGraphVersion
expectedDeltaDigest, observedDeltaDigest, missingKeys, extraKeys, residual
checkID, queryRevision, ruleRevision, oracleRevision, selectedReason
sourceDeltaTouched, observedDeltaTouched, reverseDependencyClosure
reusedEvidenceKey, equivalenceProof, fallbackReason, checkStatus
sourceURI, sourceRevision, tEvent, tSeen, tDecision, tQuery
negativeEvidenceIDs, reviewerID, reviewTime, reconstructedOutcome
durationMs, sourceFetchMs, scopeCalculationMs, queryMs, unknownReason
~~~

실행 순서 제안: 독립 원천 cutoff 및 기대 delta 동결 → 전체 identity/필수 기본 검사 → 실제 graph 변화 조회 → union 및 의존 폐포 선택 → 선택 의무 검사/재사용 증명 → 검증 결과 및 원천 복원 기록 → 필수 unknown/fail이 없는 경우에만 공개 승인. 처음에는 항상 전체 검증을 실행하고 shadow mode에서 선택군과 비교한다. 데이터가 달라지거나 변경 범위를 증명 못하면 전체 검사로 전환한다.

## 6. 판단: 무엇이 확립되고, 무엇이 아직 주장인가

**확립된 범위:** 독립 출처의 정확성·완전성과 전자 가공 통제를 감사하는 방법, 시간 차이 기반 AoI, 특정 조건에서의 증분 질의 정의, 독립 오라클 또는 변형 관계로 엔진 문제를 발견할 수 있음, 로트 표본의 미검출 확률, 단조 교환 가능 손실의 기대 위험 제한은 각 문헌 범위 내에서 근거가 있다. 관련 출처: https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105 ; https://doi.org/10.1109/JSAC.2021.3065072 ; https://doi.org/10.14778/3587136.3587137 ; https://doi.org/10.1145/3749186 ; https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm ; https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf .

**공개 실무 사례:** SWH의 전체/축소/오류 공지, GO의 버전별 배포·annotation 개정, LDBC의 update stream, TGB의 시간순 벤치마크. https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; https://geneontology.org/docs/go-archives/ ; https://ldbcouncil.org/benchmarks/snb/datasets/ ; https://proceedings.neurips.cc/paper_files/paper/2024/hash/fda026cf2423a01fcbcf1e1e43ee9a50-Abstract-Datasets_and_Benchmarks_Track.html .

**조건부 또는 논쟁적 전이:** 두 질의 결과의 일치로 실제 원천 정확성을 증명할 수 있다는 주장, old이면 무조건 stale이라는 주장, 표본의 오류 0으로 전체 승인하는 주장, ML link prediction 또는 LLM 설명이 독립 감사 증거를 대신한다는 주장, 선택 검증이 무조건 더 빠르다는 주장은 이 조사로 지지되지 않는다. 변형 오라클의 한계 https://people.inf.ethz.ch/basin/pubs/sigmod2026.pdf ; 사용 시점 freshness https://arxiv.org/abs/2105.06845 ; 표본의 확률적 성격 https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm ; 감사 근거 https://pcaobus.org/oversight/standards/auditing-standards/details/AS1215 .

한계: 실제 프로젝트의 그래프·원천 접근 및 판단 기록을 대상으로 시험하지 않았고, 공개 대형 graph 실험도 미실행이다. 공개 데이터로 변형 fixture를 만드는 방법은 제안이며, 자체 실험은 SQLite의 단순 row graph에 한정된다. 실제 SHACL/트리플 저장소 동등성, 독립 제3자 복원 점수, 진짜 결함의 빈도와 유형별 검출률, 전체 발행 SLA, 규모별 실제 비용, 미검출 위험의 일반화된 상한, 통합 공개 정답: not found. 숫자는 도입 판단의 증거가 아닌 추가 시험의 가설로 둔다.

## 7. 최종 대응표 — 이웃 분야 시각이 우리 사례에서 바꾸는 것

| 변경 권고 | 근거 수준·이번 시각의 변화 | 출처 URL |
|---|---|---|
| R-A1. 주장·근거 역할 단위의 독립 감사, 원천 수집·가공 통제와 반대 근거 저장 | 회계 감사 규정의 전이 제안; 단순 건수에서 완전성과 정확성의 대사로 | https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105 ; https://pcaobus.org/oversight/standards/auditing-standards/details/AS1215 |
| R-A2. 원판정의 결과를 숨긴 독립 복원, 현재 유효성과 분리 | audit documentation 원칙의 전이; 인간 판단과 결정적 replay 구별 | https://pcaobus.org/oversight/standards/auditing-standards/details/AS1215 |
| R-A3. source watermark 및 판정 사용 시점 QAge를 버전 불일치와 별도 기록 | 통신 분야의 확립된 개념, 자체 운용식 | https://doi.org/10.1109/JSAC.2021.3065072 ; https://doi.org/10.1109/TCOMM.2022.3141786 |
| R-A4. 독립 원천 expected delta와 실제 observed delta를 대사, 양쪽 union으로 범위 선택 | DBSP 수학 기반 및 자체 합성 반례; 관측만 선택 금지 | https://www.vldb.org/pvldb/vol16/p1601-budiu.pdf ; https://doi.org/10.1007/s00778-025-00922-y ; 본 보고서 §5.3~5.5 |
| R-A5. 전체 검사 등가성 검증과 전이 의존 폐포, 알 수 없으면 전체 fallback | 조건부 증분 계산 및 자체 안전 계약 | https://doi.org/10.14778/3587136.3587137 ; https://pcaobus.org/oversight/standards/auditing-standards/details/AS1105 |
| R-A6. 재발행·정상 삭제·무관 변경·과거 그래프 오표기의 변형 시험을 절대 오라클과 함께 사용 | 2023~2025 Gamera/GraspDB/GQS의 실증에서 전이 | https://doi.org/10.14778/3636218.3636236 ; https://doi.org/10.1145/3650212.3680311 ; https://doi.org/10.1145/3749186 |
| R-A7. 고위험은 전수, 나머지 독립 원천 표본 감사; ML은 비필수 검사에만 보조 사용 | 확률적 위험의 조건을 명시; 0 오류 표본을 전체 무결성 증명으로 보지 않음 | https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc232.htm ; https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf |
| R-A8. SWH의 whole/history-hosting 및 실제 erratum, GO 날짜별 자료로 범위·노후화·정상 삭제 시험 | 실제 공개 자료; mutant 생성 및 다운로드 실험은 미실행 | https://docs.softwareheritage.org/devel/swh-dataset/graph/dataset.html ; https://registry.opendata.aws/software-heritage/ ; https://geneontology.org/docs/go-archives/ ; https://geneontology.org/docs/go-citation-policy/ ; https://doi.org/10.1093/nar/gkaf1292 |
| R-A9. update batch 누락 및 시간 순서 holdout, 단순 baseline 유지 | LDBC/TGB 사례; 링크 예측은 검증으로 대체 불가 | https://doi.org/10.1007/978-3-031-68031-1_8 ; https://ldbcouncil.org/benchmarks/snb/datasets/ ; https://proceedings.neurips.cc/paper_files/paper/2024/file/fda026cf2423a01fcbcf1e1e43ee9a50-Paper-Datasets_and_Benchmarks_Track.pdf |
| R-A10. 검사별 검출과 총 지연, 실제 원천 I/O, scope 계산, holdout 실패를 구별해 기록 | 자체 실험은 8 오류 케이스·2 정상, 직접 일반화 불가 | https://people.inf.ethz.ch/basin/pubs/sigmod2026.pdf ; https://www.vldb.org/pvldb/vol16/p1601-budiu.pdf ; 본 보고서 §5.2~5.6 |
