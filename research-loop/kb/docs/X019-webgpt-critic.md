---
id: X019-webgpt-critic
question_id: X019
domain: simulation-evaluation
source: webgpt-critic
title: 객체 중심 물류 사건 계측
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #19 — 작지·트럭·하역 사건을 한 사건표에서 연결해 상류 배송 감소가 어느 대기에서 비롯됐는지 중복 없이 계측해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X019 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X019 반대 증거 보고서 — 객체 중심 로그가 실제 차단을 설명하지 못하는 조건

- 조사일: 2026-11-28
- 시각: 반대 증거, 실패 사례, 식별 불가능성, 무효과, 재현성 위협. 일반 조사 결과의 반복이나 OCPM 소개를 목적으로 하지 않는다.
- 결론: **OCEL을 관계를 보존하는 교환 형식으로 채택하는 것과 OCPM이 차단의 원인을 더 정확하게 판별한다는 주장을 분리한다. 후자의 일반적 주장은 반례로 기각된다. 특정 TAKT 판에서의 실용적 증분 효과는 미검증이다.**
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X019/webgpt.md (master에서 읽은 blob SHA 9cc1ea13d4f74f5595ccc3e4f05ff28084a0c571). 해당 보고서가 이미 시드, OPerA 공식, 조달·항만 사례, 정규 원장, 보존 조건, 합성 정상판 및 paired 설계를 정리했으므로 여기서는 그 결론을 시험하는 데 필요한 부분만 재사용한다.
- 조사 방법: 딥리서치 미사용. 일반 웹 검색과 원문/저자·기관 저장소/공식 문서를 직접 열어 확인했다. 신규 주력 근거는 객체 중심 데이터 결함 연구, 연결성분과 대안적 케이스 정의의 실패, 계산 타임아웃, 실제 항만 정책 무효과, 조달 로그 결손이다. 문헌 검색은 전수 체계적 고찰이나 메타분석이 아니다. 접근에 실패한 원문은 확인 수준을 표시한다.
- 자체 계산: 이 채팅에서 Python으로 결정론적 14개 이벤트 반례를 생성하고 수량·ID·차단 tick 및 분류 지표를 계산했다. TAKT 코드의 실제 계측, 실제 엔진 실행, 외부 로그 파일의 전수 다운로드·재실행은 하지 않았다. 본 보고서의 합성 실험·유도식·가정은 외부 문헌의 실증값이 아니며 별도 표시한다.

## 0. 반대 측의 판정

| 주장 | 판정 | 이유 및 근거 |
|---|---|---|
| 하나의 물리 이벤트와 여러 객체 관계를 표현할 수 있다 | 확립된 표현 능력 | 스키마 정의. 실제 이벤트가 정확히 한 번 추출되었는지는 별도 검증. https://www.ocel-standard.org/specification/overview/ |
| OCEL이면 중복 집계가 사라진다 | 무조건적 주장은 기각 | ID 복제·충돌·잘못된 E2O/O2O는 형식 자체가 막지 못한다. Sadeghianasl 외, 2026, Information Systems 141, 102766. https://doi.org/10.1016/j.is.2026.102766 |
| 충분한 객체 연결은 실제 원인을 보장한다 | 기각 | 관찰이 동일한 두 가능한 세계가 서로 다른 상태/제약을 가질 수 있다. 본 보고서 §2, §6의 구성적 반례. 순서와 인과의 차이에 관한 보조 근거: van der Aalst & Santos, May I Take Your Order?, https://www.vdaalst.com/publications/p1259.pdf |
| 연결성분을 케이스로 하면 항상 분석하기 쉽다 | 실제 계산·시각화 반례 있음 | van Detten, Schumacher, Leemans, ICPM 2024 Workshops(2025 출판), 두 타임아웃과 하나의 8천 노드 초과 사례. https://doi.org/10.1007/978-3-031-82225-4_30 |
| 더 세분화한 객체 중심 발견 모델이 언제나 정확하다 | 기각 또는 미입증 | 동일 논문 SAP 합성 로그 2개 반례; Khayatbashi, Miri, Jalali, 2026, KAIS 68, 275, 적합성 계산 실패와 낮은 fitness. https://link.springer.com/article/10.1007/s10115-026-02904-0 |
| 대기 병목을 찾으면 정책으로 대기를 줄일 수 있다 | 일반화 불가 | 실제 항만 예약제 평가에서 감소 근거를 얻지 못함. Giuliano & O'Brien, 2007, Transportation Research Part D 12(7), 460–473. https://doi.org/10.1016/j.trd.2007.06.004 |
| TAKT에서 잘 계측된 관계형 기준보다 OCPM이 차단 분류를 개선한다 | not found / 자체 반례에서는 동률 | 동일 guard를 사용하는 두 분석의 결과가 같음. 독립 실제 TAKT 엔진 시험 및 배포 가중치는 not found. |

본 연구에서 사용하는 프로젝트 전제: 내부 00-PROJECT-BRIEF.md, 2026-11-28, 5–24행. 30초/tick, Leipzig 24,780 tick, 투어 묶음 배차, (plant,item)별 합산 재고, 기존 비용·법규·외부 수요·정시율 계약. 공개 URL은 not found(내부 문서). 내부 보고 수치는 잠정 측정치이며 이 연구에서 재현하지 않았다. 도크 개별 ID, 실제 작지 선정 순서, 재고 예약 구현, charge predicate, 저장 훅의 존재 여부는 코드 검증 전에는 확정하지 않는다.

근거의 등급은 **확립(명시적 가정에서의 수학/정의), 사례 관측(저자 데이터에서의 결과), 일반 실무 또는 본 연구 제안, 가설/논쟁적 해석, not found**로 표시한다. 부정 결과란 관측 조건에서 우위를 찾지 못했다는 뜻이지 모든 조건에서 효과가 없다는 뜻은 아니다.

## 1. 실패 사례 I — OCEL 정합성과 현실 정합성은 다르다

### 1.1 객체 중심 형식에서 실제 발생하는 결함

Sareh Sadeghianasl, Moe Thandar Wynn, Robert Andrews, Wil M. P. van der Aalst, Jonghyeon Ko, 2026, Information Systems 141, 102766, Object-centric event-data imperfection patterns. https://doi.org/10.1016/j.is.2026.102766 ; https://www.sciencedirect.com/science/article/pii/S0306437926000803 ; 저자 기관 저장소 https://publications.rwth-aachen.de/record/1038150/ .

출판사 검색에서 본문 §5, §6.4 및 Table 1, 2 설명을 확인했으나 DOI 직접 열기는 403이었다. 검색 본문과 기관 서지 확인 수준이며 원본 데이터 재실행은 아니다. 논문은 서로 다른 객체의 ID 충돌, 동일 객체의 여러 ID, 속성 오류와 불합리한 변경, O2O 및 E2O의 결손/오연결을 여덟 유형으로 나눈다. 열 개 비공개 로그에서 전문가가 확인한 결손 O2O는 5/10, 잘못된 속성 변화는 4/10, ID 충돌·잘못된 O2O·속성 불일치는 각각 3/10이었다. 나머지 세 유형은 각각 2/10이었다. 공개 로그에 대한 자동 탐지 결과와 전문가가 확인한 비공개 로그는 같은 정답 품질로 취급하지 않는다. 탐지 실험 일부는 기존 BPIC2017에 10% trace 교란을 주입했고, 유사도에 의한 ID 복제 탐지는 정상 객체 오판도 낳았다. 공개 자료에서는 외부 확인 정보가 부족하다는 저자 논의가 있다. 숫자는 해당 연구 로그의 분모이며 자동차 물류의 결함 발생률이 아니다. 출처: 위 DOI, §5–6.

| 결함 유형(논문 개념의 적용) | TAKT에서 예상되는 실패 | 반증·처리 |
|---|---|---|
| 동일 실체에 복수 ID / 복수 실체에 동일 ID | 투어 개정마다 차량 ID를 새로 만들거나 같은 tick의 두 차량 도착을 합침 | runId와 원천 ID 대조, 두 방향 단사성 검사 |
| 속성 불일치 / 비정상 변경 | 종료된 투어의 할당이 소급 변경, 재고 단위 혼합 | history의 유효시간, 단위, 변경 이벤트와 대조 |
| O2O 결손 / 잘못된 O2O | 동일 공장에 방문했다는 이유로 무관한 주문을 연결 | 각 관계의 엔진 근거·역할·유효 구간을 요구 |
| E2O 결손 / 잘못된 E2O | 실제로 무관한 작지에도 receipt와 금액을 연결하거나 차단된 작지 누락 | 원천 트랜잭션과 참여 관계의 집합 차이, known/unknown 구분 |

표는 논문 분류를 TAKT에 옮긴 시험 가설이지 현재 TAKT에서 이 결함들이 발견되었다는 보고가 아니다. 자동 교정이 물리 정답과 일치한다는 증거는 not found. 특히 원천에 lot 식별자가 없을 때 문자열 유사도나 시각 근접성으로 lot를 생성하는 것은 복구가 아니라 가설의 추가이다.

Martin Kabierski, Maike Basmer, Agnieszka Patecka, Kristina Sahling, Saimir Bala, 2026, Process Science 3, article 15, Data quality in object-centric event data: issues classification and evaluation, https://link.springer.com/article/10.1007/s44311-026-00043-x . 이 논문의 조달 사례에 대해서는 §4에서 별도로 다룬다. 객체·관계의 존재와 정확성에 관하여 기존 event-log 품질 검사만으로 충분하지 않다는 점을 독립적으로 뒷받침한다.

### 1.2 필요한 것은 이벤트 발생 원장과 관계의 근거이지, 관계를 최대한 많이 만드는 것이 아니다

다음은 기존 보고서의 객체 명세에 대한 반대 측의 최소 관측 계약(본 연구 제안, OCEL 형식 근거: https://www.ocel-standard.org/specification/overview/ ; 데이터 결함 근거: https://doi.org/10.1016/j.is.2026.102766).

| 객체 | 허용 identity와 검증 | 관측하지 못할 때 |
|---|---|---|
| Truck | runId:engineTruckId, 원천 차량과 일대일 | 차종·위치로 차량을 역추정하지 않는다 |
| Tour | 확정 실행 tourId, 개정은 별도 version | 계획안과 실제 수행을 병합하지 않는다 |
| Stop | tourId와 정차 occurrenceId, 재방문 별도 | 공장명만으로 정차를 구별할 수 없다 |
| Order | release된 원천 작지 ID, due·수량·BOM·선정 상태 | 납품지나 품목이 같다고 같은 작지로 합치지 않는다 |
| PlantItemStock | runId:plantId:itemId, 단위, 변동과 잔고 | 합산 수량을 보존하되 물리 lot 또는 임의 serial을 만들지 않는다 |
| Dock 또는 Pool | 실제 도크 또는 용량 풀 ID, 요청·할당·해제 | 개별 도크가 없으면 풀까지만 주장 |
| Transfer/operation | 엔진 상태 변경 또는 명시적 업무 참조 ID | 가상의 물질 객체가 아닌 회계상의 전이 참조만 가능 |

한 이벤트 e는 불변 eventId, activity, occurredTick, commit phase/seq(있다면), observed/availableAt, 원천 transactionId 및 참여 객체 역할을 가진다. 동일 시각이라도 독립 사건은 다른 ID다. 반대로 한 이벤트가 두 주문·트럭·도크·재고 계정에서 보이면 원본 ID는 하나다. 물량은 transferId와 품목에 붙이며, 다중 관계에는 소유권이 아닌 참여 의미를 붙인다. 예를 들어 receipt에 붙는 planned_recipient는 엔진에 실제 참조가 있을 때만 기록하며 consumption이 아니다. 식별자가 없으면 관계를 생략하고 unknown으로 남긴다.

결정시점에는 당시 관측 가능한 재고, 후보 차량, 현재 법적 운행시계, 현재 도크 가용, due·계획 ETA 및 정책 버전만 조회한다. 미래 실제 도착·완료·최종 원인·사후 oracle·나중에 추가된 관계는 사후 진단 전용이다. 기준은 t_avail(x) ≤ d (tick과 필요한 phase 순서), not t_occ(x) ≤ d 만이다. 과거에 일어난 사건이 그때 기록 시스템에 제공되지 않았다면 당시 알 수 없다. 시뮬레이터 전지적 상태와 실제 운영자의 관측 상태도 구분한다. 이 규칙은 TAKT 적용 제안이며 출처 개념: https://www.ocel-standard.org/specification/overview/ ; https://link.springer.com/article/10.1007/s44311-026-00043-x .

### 1.3 보존 조건: 고유 ID를 이용한 SQL DISTINCT조차 충분하지 않을 수 있다

E는 물리/업무 상태 변화의 원천 ID 집합, R은 자격화된 event-object 관계 집합, m_c(e)는 유형 c의 유일 참여 객체 수이다. 확립된 집합 항등식(본 보고서 유도; 기본 문제 문헌: Wil M. P. van der Aalst, 2023, Mathematics 11(12), 2691, https://doi.org/10.3390/math11122691):

$$|F_c|=\sum_{e\in E}m_c(e)=|E|-\#\{e:m_c(e)=0\}+\sum_{e\in E}(m_c(e)-1)_+.$$

관계 행을 세는 것과 사건을 세는 것은 다르다. 수렴은 공유 이벤트가 여러 케이스 행으로 늘어나는 것, 발산은 하나의 케이스에 여러 다른 생애주기의 반복이 섞이는 것, 결손은 해당 case를 갖지 못한 사건이 빠지는 것이다. 수렴률을 보고할 때 분모를 unique covered events로 두고, 결손률은 전체 원천 사건으로 나눈다. 빈 분모는 NA. qualifier가 두 개여도 같은 (e,o)는 한 참여로 센다.

- 원천의 고유 ID가 잘못되면 DISTINCT는 과대계상 또는 과소계상을 확정적으로 수행할 뿐이다. 원천 trace/transaction의 독립적인 대조 원장 필요.
- 발산은 DISTINCT로 해결되지 않는다. 차량이 이전 주문에 대한 서비스 종료 후 다음 투어를 출발한 것이 그 주문의 인과적 다음 활동이라고 할 수 없다. relation qualifier와 실제 lifecycle 경계를 지켜야 한다.
- 동시 시각의 정렬은 인과순서를 만들지 않는다. 순서가 없으면 가능한 순서 집합을 보존한다. 자료: van der Aalst & Luis Santos, May I Take Your Order? On the Interplay Between Time and Order in Process Mining, 저자 공개 원고 https://www.vdaalst.com/publications/p1259.pdf (검색 본문에서 초록·시간 정밀도와 partial order 설명 확인; 본 조사에서 정식 출판 venue 및 DOI는 not found).

원천 quantity 원장 보존(본 연구 제안):
$$I_{p,i}(k+1)=I_{p,i}(k)+Q^{in}_{p,i}(k)-Q^{out}_{p,i}(k)-Q^{consume}_{p,i}(k)+Q^{produce}_{p,i}(k)+Q^{adjust}_{p,i}(k).$$

I는 재고 수량, p는 공장, i는 품목, k는 tick, Q는 해당 tick의 실제 물량 변경이다. 정의된 엔진 업데이트 순서에서 측정하고 단위를 통일한다. 적재·하역을 각각 source/destination 계정의 상태 변경으로 기록할 수 있지만, 두 전이를 하나의 추가 배송 수량으로 합산하지 않는다. 시작/종료/입고의 로그들이 동일한 상태 변경을 설명한다면 물리 변동량은 원천 movement ID 하나에만 귀속한다.

비용도 원천 ledger entryId별로만 합산한다. 기존 정지 비용의 정확한 charge guard가 아래 진단 guard와 같다고 가정하지 않는다. 기존 지각 비용의 종료 시 청구 및 열린 작지 처리 문제를 OCEL 도입으로 은밀히 수정하지 않는다. 기존 ledger, OTIF, 법규, 외부 수요 유지 조건은 내부 프로젝트 전제(공개 URL not found). 형식의 관계 개념 출처: https://www.ocel-standard.org/specification/overview/ .

## 2. 실패 사례 II — 관측적으로 동일한 두 세계, 다른 실제 차단

### 2.1 식별 불가능성의 엄밀한 반례

다음은 문헌에서 보고된 TAKT 현상이 아니라 본 연구의 수학적 반증이다. 전체 상태 이력 X, 관측 매핑 M, sparse OCEL L=M(X), 실제 진단 결과 Y=f(X)를 정의한다. X에는 선택 여부, 라인 가용, 재고, 도크 및 차량 상태와 법적 제약이 들어갈 수 있지만 M은 일부만 기록한다.

$$M(X_A)=M(X_B),\qquad f(X_A)\ne f(X_B).$$

이 조건을 만족하는 두 상태 이력이 존재하면 모든 결정론적 로그 분석기 g(L)에 대해 두 세계 모두에서 정확할 수 없다. 두 세계를 1/2씩 놓은 가상 평가에서는 모호한 이진 레이블의 최소 오류율이 1/2이다. 대기시간 정답이 a,b이면 삼각부등식에 의해

$$|g(L)-a|+|g(L)-b|\ge |a-b|.$$

따라서 동일 가중 세계에서 MAE의 하한은 |a-b|/2 tick이다. 이는 알고리즘의 학습량이나 그래프 복잡성과 무관한 관측 문제다. 실제 배포 오류율이 1/2이라는 주장이 아니며, 예시의 세계 가중치는 명시적인 가정이다. 구체적인 정답 차이는 §6의 실행 검산에서 제시한다.

물류의 상태 충돌 예: 트럭이 도크 앞에 도착했지만 그 도크가 점유되어 있던 구간 동안 자재 준비도 동시에 미충족이었다면, 도크 점유·도착·서비스 시작시각만으로는 전 구간을 순수 차량/도크 경합으로 판정할 수 없다. 동일 입고와 생산 시작을 관찰하더라도 입고 이전 라인이 바빴는지, 주문이 실제 선정되었는지 모르면 부족 재고가 실제 생산 시작을 막았는지 알 수 없다. 순서와 원인 구별에 관한 외부 근거: van der Aalst & Santos, https://www.vdaalst.com/publications/p1259.pdf ; 객체 관계 결손의 실제 관측: https://doi.org/10.1016/j.is.2026.102766 .

### 2.2 차단의 정의 자체를 틀리게 잡는 경우

작지 o와 관측 tick k에서 pending(o,k), selected(o,k), lineFree(o,k), materialOK(o,k), otherGuardsOK(o,k)를 각각 참/거짓/미상으로 둔다. otherGuards는 현행 엔진의 법적·업무·용량 제약 중 배치 시작에 해당하는 것만 뜻한다.

$$B_o(k)=1\{pending \land selected \land lineFree \land otherGuardsOK \land \neg materialOK\}.$$

이는 **자재 때문에 실제로 시작하지 못한 작지의 진단용 제안 정의**다. 법적 휴식은 트럭의 제약이며, 생산 시작 guard인지 여부는 실제 엔진 계약에서 확인한다. BOM의 모든 필수 구성품에 대해 실제 사용 가능한 I_{p,i}(k)와 요구량 q_{o,i}(k)를 비교한다. 예약이 엔진에 있다면 예약 규칙을 적용하고, 없다면 발명하지 않는다.

$$materialOK(o,k)=\prod_{i\in BOM(o)}1\{I^{usable}_{p,i}(k)\ge q_{o,i}(k)\}.$$

I와 q는 품목별 동일 수량 단위. 아직 선택되지 않은 작지의 BOM 부족은 잠재 부족으로 별도 표시한다. 이 정의를 실제 공장 정지 비용 식으로 대체하지 않는다. 현행 차단 레이블의 의미가 다르면 두 값 및 차이를 각각 기록한다.

$$T_o^{block}=\Delta t\sum_{k=0}^{H-1}B_o(k),\quad \Delta t=30\ {\rm s/tick}.$$

공장 p의 하나의 생산 슬롯을 기준으로 여러 작지와 연결된 동일 물리 정지의 전체 시간은 해당 공장/라인 tick의 합집합으로 집계한다. 주문 노출시간의 합은 order-second이며 plant-second가 아니다. 다수 라인이 동시에 차단된 경우에는 line-second와 plant-second(하나 이상 차단의 합집합)를 별도로 보고한다. 엔진이 정확히 어느 단위로 charge하는지는 not found. 진단의 물리 시간, 주문 노출 시간, 기존 장부 금액을 서로 변환한다고 가정하지 않는다.

미상 guard가 있을 때 낙관적/비관적 경계:
$$B^-_o(k)=\min_{z\in \mathcal{Z}_{o,k}}B_o(k;z),\quad B^+_o(k)=\max_{z\in\mathcal{Z}_{o,k}}B_o(k;z).$$

Z는 관측과 양립하는 guard 할당 집합. 모순이면 데이터 오류. 상하한 합은 점별로 계산한 보수적 duration 경계이며, 전 시간의 가능 경로 제약을 고려하면 더 좁아질 수 있다. 두 경계가 다르면 단일 원인 대신 unknown과 범위를 출력한다. 자체 정의; 관계 결손 문헌 근거 https://link.springer.com/article/10.1007/s44311-026-00043-x .

### 2.3 재고 계정으로부터의 lot 계보 비식별

품목 A의 동일 계정에 서로 다른 두 입고가 2개씩 들어와 작지 O가 2개를 소비했다고 하자. 총 입고 4, 소비 2, 잔량 2라는 수량 보존은 두 입고 중 어느 물리 제품을 사용했는지 결정하지 않는다. 실제 lot ID가 없으므로 FIFO·비례 배분·최적 매칭은 가능한 회계 관례이지 추적된 물질 계보가 아니다. 반례: 배분행렬 a_{ro}에서 r1→O=2, r2→O=0인 경우와 r1→O=0, r2→O=2인 경우 모두 같은 관측 합을 만족한다.

$$a_{ro}\ge0,\quad \sum_o a_{ro}\le q_r,\quad \sum_r a_{ro}=q_o.$$

r은 receipt ID, o는 소비 작지, q는 수량. 초기 재고·기타 출고 등도 흐름에 포함해야 일반적으로 맞는다. 여러 해가 가능하면 어느 하나를 실제 계보라고 주장할 수 없다. 하나의 해만 나오더라도 물리 식별 증거와 동치가 아니다. 가상의 lot 생성 금지는 내부 전제. OCEL 표현의 근거: https://www.ocel-standard.org/specification/overview/ ; 실제 결손/오연결 위험: https://doi.org/10.1016/j.is.2026.102766 .

## 3. 실패 사례 III — synchronization, waiting, pooling, conformance의 숨은 가정

### 3.1 준비시각과 실제 동시 준비의 차이

Gyunam Park, Jan Niklas Adams, Wil M. P. van der Aalst, 2022, ER 2022, OPerA: Object-Centric Performance Analysis, https://doi.org/10.1007/978-3-031-17995-2_20 ; https://arxiv.org/abs/2204.10662 . 일반 보고서의 OPerA 형식을 다음처럼 반례에만 사용한다.

활동 발생 e, 실제 시작 s, 종료 c, 필요한 선행 조건 j의 준비시각 r_j, 타입 c'의 준비 집합 T_{c'}가 주어지고 모든 준비가 시작까지 지속된다면

$$S=\max_jr_j-\min_jr_j,\quad W=s-\max_jr_j,\quad V=c-s,\quad P_{c'}=\max T_{c'}-\min T_{c'}.$$

각 값은 tick이며 30을 곱하면 초. S는 synchronization, W는 모두 준비된 후의 waiting, V는 service, P는 같은 유형의 pooling spread. 모든 조건의 존재, 정확한 occurrence 대응, 지속성을 전제로 한다. 준비시각 중 하나가 미상이거나 집합이 비어 있으면 정의 불가. 한 객체만 있는 pool의 0은 여러 객체의 pool 성능에 합쳐 평균을 낮추지 않는다. 활동별 평균은 해당 지표가 정의된 unique occurrence 수로 나누고 전체 eligible occurrence 대비 coverage를 함께 기록한다.

반례(본 연구 산술): truck ready at 0, material first ready at 1, material not ready [2,4), ready again at 4, service starts at 5, ends at 6. 최초 ready로 S=1, W=4 tick을 보고하면 W 중 [2,4)의 2 tick은 실제로 모두 준비되지 않았다. 양쪽 동시 준비는 [1,2)와 [4,5), 총 2 tick이다. 최종 연속 준비 구간의 시작은 4이므로 마지막 연속 대기는 1 tick이다. 최초 r과 최종 r을 혼합한 synchronization과 W는 서로 다른 질문에 답한다.

$$G(k)=\prod_j g_j(k),\quad W^{all}=\sum_{k=a}^{s-1}G(k),\quad W^{not}=\sum_{k=a}^{s-1}(1-G(k)).$$

a는 최초로 해당 활동/정차가 대기 대상으로 활성화된 시각, g_j는 해당 tick의 실제 guard. 알려진 구간에서 W_all+W_not=s-a tick이다. 마지막 연속 ready onset r*은 [r*,s) 전체가 ready인 최장 접미 구간의 시작으로 정의하고 W_final=s-r*. 준비 철회와 순서/phase 미상 시 경계값을 보고한다. 이 보강식은 TAKT 제안이며 OPerA 논문의 원래 공식 자체가 잘못됐다는 뜻은 아니다. OPerA 모델 재생으로 누락된 준비 철회까지 맞힌다는 외부 검증은 not found.

Pooling을 트럭·부품·문서별로 각각 구해 더하면 중복 가능하다. 예시: A형 2개가 tick 0,4에 준비, B형 2개가 1,5에 준비이면 P_A=4, P_B=4, 합=8인 반면 전체 synchronization S=5. spread는 구간 길이이며 집합의 서로 다른 구간이 겹친다. 이를 비용 기여 8 tick으로 합산하면 오류다. 물량이 합산 계정으로만 관측되는 경우 부품 lot별 ready spread는 not found이며, BOM guard/품목 계정별 readiness로 낮춰야 한다.

### 3.2 겹치는 경합: raw, exclusive, 실제 효과를 분리

Lashkevich, Milani, Chapela-Campa, Suvorau, Dumas, 2024, Information Systems 126, 102434, Unveiling the causes of waiting time in business processes from event logs, https://doi.org/10.1016/j.is.2024.102434 ; https://www.sciencedirect.com/science/article/pii/S0306437924000929 . Kronos는 배치화, 자원 경합, 우선순위, 가용 불능, 기타 요인이라는 다섯 종류로 활동 전이의 대기를 분해한다. 검증에 합성 로그를 사용하고 실제 프로세스 적용 및 전문가 인터뷰를 수행했다. 출판사 본문 직접 접근은 403, 검색으로 저자·초록·구현 설명을 확인했다. 독립 실제 자동차 물류 정답 기준 정확도 및 동시 제약에 대한 보편적 인과 검증 수치: not found. 이 연구를 OCPM 우위 증거로 사용하지 않는다. 오히려 활동 인스턴스 로그에서 가능한 대기 분석이 존재한다는 대안 기준의 동기다.

정차 s의 대기 집합 W_s, 자원 요청/경합 C_s, 물량 미준비 M_s, 법적 휴식 L_s, 정책/기타 U_s를 tick 집합으로 둔다. 요청과 할당 사이에 실제 가용 자원 수가 0인지와 그 자원이 요청을 수행할 수 있는지도 별도 확인한다. 모든 차량이 busy라는 사실은 해당 요청을 수행할 적격 차량이 없었다는 것과 같지 않다. 반대도 가능하다(차량은 idle이지만 휴식·차종·경로 등으로 부적격).

$$T_c^{raw}=\sum_s|W_s\cap C_s|,\quad
T_c^{only}=\sum_s|W_s\cap C_s\setminus(M_s\cup L_s\cup U_s)|.$$

$$T^{union}=\sum_s|W_s\cap(C_s\cup M_s\cup L_s\cup U_s)|.$$

단위는 stop-tick. 원인 유형별 raw의 합은 union을 초과할 수 있다. 분모는 전체 eligible stop의 합계 대기 tick 또는 각 정차별 대기 tick으로 명시한다. raw는 동시에 존재하는 노출, only는 다른 지정 제약이 없는 구간이다. 우선순위로 exclusive 분류하면 시간 합은 보존되지만 순서 선택이 원인 배분량을 바꾼다. multi-label 원인 조합을 분류하면 겹침도 보존된다. 자원 점유 시간은 별도 dock-tick/truck-tick이다. 점유율은 자원별 실제 가용 capacity-tick 합을 분모로, 점유 수의 tick 합을 분자로 하며 capacity가 변하면 분모도 변한다.

인과 효과는 별도:
$$\Delta C= C_{\rm baseline}(D,U)-C_{\rm alternative}(D,U).$$

C는 기존 cost unit, D는 외부 수요, U는 외생 난수 실현/초기 상태의 계약. 특정 경합을 풀어도 다른 제약이 계속 활성화되어 비용 변화가 0일 수 있다. 반대로 현재 한 tick의 경합이 후속 투어의 기회를 잃게 할 수 있다. raw 대기 또는 OPerA lagging은 이 반사실 비용 차이와 동일하지 않다. 합성판 §6의 두 세계가 동일한 raw dock wait를 가지고 다른 차단을 갖는 것이 그 반례다. 일반 방법 출처: https://arxiv.org/abs/2204.10662 ; https://doi.org/10.1016/j.is.2024.102434 .

### 3.3 conformance의 함정: 재생 가능성은 물리 정답이 아니다

Jan Niklas Adams, Wil M. P. van der Aalst, 2021, ICPM, Precision and Fitness in Object-Centric Process Mining. 공식 학회 초록 https://icpmconference.org/2021/precision-and-fitness-in-object-centric-process-mining/ . 논문은 로그와 OCPN의 적합성을 측정하는 일반화된 fitness·precision 개념을 제시한다. 정확한 사용은 모델의 의미, 객체 바인딩, 관찰을 전제로 한다. 이 지표가 실제 재고 보존 또는 차단 원인 정확도와 같다는 근거는 not found.

본 연구는 별도의 물리 규칙 평가를 정의한다. 규칙 g(예: 도크 capacity, 시작 시 자재 충족)의 전체 적용 대상 Q_g, 평가 가능한 대상 A_g, 위반 집합 V_g ⊆ A_g이면

$$coverage_g=|A_g|/|Q_g|,\quad violationRate_g=|V_g|/|A_g|.$$

분모는 규칙에 따라 고유 plant-item-tick, dock-pool-tick, 실제 batch start 또는 고유 movement이다. 빈 분모 NA. 미상은 통과로 계산하지 않는다. 두 지표 모두 모델 fitness/precision과 별도다. §6의 sparse log 두 세계는 동일 trace 및 관계를 가지므로 동일 로그-모델 기반 conformance 점수를 얻는다. 하지만 실제 차단이 다르므로 conformance 점수만으로 진단 정확성을 증명할 수 없다. 동일 로그에서 모델을 발견하고 다시 평가하는 경우 홀드아웃 성능의 증거로 사용하지 않는다.

객체 중심 모델을 새 형식으로 변환하면서 qualifier/객체 속성 시간 변화를 잃으면 적합성 계산이 성공해도 바뀐 문제를 해결한 것이다. 정합성 검사 입력과 원천의 손실을 별도 측정한다. 형식: https://www.ocel-standard.org/specification/overview/ ; 도구 제한에 관한 실증: https://link.springer.com/article/10.1007/s10115-026-02904-0 .

## 4. 실패 사례 IV — 실제 문헌에서의 부정 결과 및 외부 타당성

### 4.1 객체 중심 케이스의 크기와 정확도의 충돌

Jan Niklas van Detten, Pol Schumacher, Sander J. J. Leemans, 2025, ICPM 2024 Workshops, pp.402–414, A Framework for Advanced Case Notions in Object-Centric Process Mining. https://doi.org/10.1007/978-3-031-82225-4_30 ; 원문 HTML https://link.springer.com/chapter/10.1007/978-3-031-82225-4_30 (§5.1–5.4 열람).

| 논문의 관측 | 정량적 교훈 |
|---|---|
| 케이스 정의와 평가 시간 | 1시간 제한에서 연결성분 접근만 두 번 timeout. 실험 노트북 i5-8265U, 16 GB 메모리 |
| 가장 긴 관측 시간 | 전통 케이스 6분, 제안 방식 37분. 전통 케이스가 모든 로그에서 제안 방식보다 빨랐다 |
| 전체 지표(정확성+단순성) | 제안 방식이 14개 로그 중 12개에서 최고. 두 SAP 합성 order-to-cash/ procure-to-pay 로그에서는 연결성분 방식이 더 좋았다 |
| HR 로그 사례 | 연결성분은 전체 로그를 8천 노드 초과인 단일 케이스로 묶어 해당 시각화가 곤란했다 |
| 가정의 한계 | 특정 사건이 비발산 유형 객체와 관계를 가져야 한다는 가정 및 상대적 단순성 지표의 편향을 저자들이 인정 |

표의 값은 저자 §5의 특정 구현/로그/하드웨어 평가이며 TAKT의 실행시간 예측값이 아니다. 특히 12/14는 해당 연구의 종합점수 승리 횟수이지 외부 진단 정확도 85.7%가 아니다.

TAKT 적용 반례: 매 정차가 같은 도크 풀, 매 주문이 같은 plant-item stock 계정을 공유하면 간접 연결이 길게 이어진다. 객체 그래프의 연결성분은 실행 하나 전체가 될 수 있다. 이것은 순서 또는 실제 인과적 영향의 증명이 아니다. 연결성분 G(V,E)에서 최대 성분의 비율

$$g_{\max}=\max_j|V_j|/|V|$$

을 객체 노드, 이벤트 노드 각각에 대해 보고한다. 케이스 분리 정책별로 원본 relation coverage 및 반복 노출률, 총 노드수·최대 크기, 시간과 메모리 측정. 업무 질문별 작은 국소 그래프를 쓰되 삭제한 링크 및 원본 eventId에 대한 back-reference를 남긴다. 트럭/도크와 stock account를 편의상 제거하고 경합과 부족을 진단하면 핵심 증거를 지운 셈이다. 연결성분 수를 독립 표본 수로 쓰지 않는다. 설계 근거: 위 논문의 결과와 §2의 집합 구조.

### 4.2 계산이 끝난 것만 평가하면 생기는 편향

Shahrzad Khayatbashi, Najmeh Miri, Amin Jalali, 2026-10-06, Knowledge and Information Systems 68, article 275, Advancing object-centric process mining with multi-dimensional data operations. https://link.springer.com/article/10.1007/s10115-026-02904-0 . 출판사 검색에서 §5.1.4 및 §5.3 본문 확인, 직접 open은 cache miss. 이 논문 연구 당시 환경에서는 OCPA로 fitness/precision을 계산할 때 OCEL 1.0 변환을 사용했고 91개 교육 프로젝트 그룹 중 20개가 timeout이었다. 71개 그룹에서만 해당 수치 비교가 가능했고, 다섯 그룹의 fitness는 0.5보다 낮았다. 로그 조작 자체는 모든 91개 그룹에서 수행되었다. 도구의 현재 모든 버전이 OCEL 2.0을 읽지 못한다는 뜻이 아니다. 오히려 OCPA 공식 문서는 OCEL 2.0 가져오기를 별도로 안내한다: https://ocpa.readthedocs.io/en/latest/ . 버전과 알고리즘별 동작은 구별해야 한다.

자체 산술: conformance 결과 coverage=71/91≈78.0%, 미측정률=20/91≈22.0%. metric m∈[0,1]의 성공 그룹 평균을 μ_success라 하고 실패 그룹에 대한 아무 가정도 없다면 전체 동일 그룹 가중 평균 범위는

$$\frac{71}{91}\mu_{success}\le\mu_{all}\le \frac{71}{91}\mu_{success}+\frac{20}{91}.$$

폭 약 0.220. 전후의 차이 Δ∈[-1,1]이면 실패 그룹의 기여 범위는 ±20/91이고 전체 변화 구간 폭은 40/91이다. 이는 원 연구의 보고된 개선 수치가 아니라 동일 분모에서 도출한 선택 누락 경계이다. 저자들도 결과가 계산 가능한 subset과 해당 교육 도메인에 제한됨을 명시한다. https://link.springer.com/article/10.1007/s10115-026-02904-0 .

따라서 TAKT의 난이도 높은 동시 경합 판만 timeout이라면 끝난 단순 판의 높은 정답률을 전체 운영 성능으로 보고하지 않는다. 타임아웃·메모리 초과·unknown을 별도 failure class로 세며 동일 시간/메모리 예산 안에서 관계형 직접 검사와 비교한다. 도구가 실패한 board를 임의 제거하면 복잡성에 따른 selection bias가 생길 수 있다.

### 4.3 조달 사례 — 데이터가 없어서 원인이 재현되지 않는 경우

Boudewijn F. van Dongen, 2019, 4TU.ResearchData, BPI Challenge 2019, https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; 공식 기관 데이터 명세 https://research.tue.nl/p/en/datasets/bpi-challenge-2019 ; 공식 challenge https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ .

이 XES 조달 원장에는 76,349 구매 문서, 251,734 line item(케이스), 1,595,923 이벤트 행, 42 활동 및 627 사용자가 있다(공식 데이터 설명; user 필드 비어 있거나 NONE인 경우 존재). 케이스는 구매 문서와 품목의 조합. 3-way matching과 기타 흐름들이 서로 다르다. 산술상 한 문서당 평균 line item은 251,734/76,349≈3.30, case당 이벤트 행은 1,595,923/251,734≈6.34이다. 이 값으로 실제 이벤트 중복률을 추정할 수 없다. 문서와 item이 다대다 이벤트를 공유하는 실제 관계가 원본에 남아 있는지 별도로 확인해야 하기 때문이다.

Kabierski 외, 2026, Process Science 3, 15, https://link.springer.com/article/10.1007/s44311-026-00043-x (§Applying the Classification Scheme to Object-Centric Event Logs, BPI'19 challenge 원문 열람). 저자들은 기존 challenge 분석의 실패를 다음처럼 정리한다.

| 조달 자료의 문제 | 자동차 물류에 대한 반대 교훈 |
|---|---|
| 위탁 거래에서 다른 프로세스에 속하는 invoice 정보가 없고, 변환한 OCEL에 invoice 객체 유형도 없음 | 운송·재고를 서로 다른 시스템이 기록한다면 OCEL 변환 후에도 누락된 source를 자동 복원할 수 없음 |
| 기간 밖 timestamp, 지정된 종료 사건이 없는 기록, 불완전/희귀 케이스 필터링 | 열린 작지, 장기 대기 및 희귀 장애를 자동으로 제외하면 목표 모집단 변화 |
| Remove payment block의 보완 사건 결손 또는 다른 프로세스 활동일 가능성 | 시작/종료 중 하나가 없는 도크 구간과 잘못된 상태 이벤트의 구분 필요 |
| invoice 처리 정보가 여러 item과 관계될 수 있는데 하나의 item에만 기록됨 | 결손된 E2O를 연결 규칙으로 확정하지 말고 근거/미상을 표시 |

이는 조달 원시 로그의 문제를 분석한 사례이며 동일 오류가 TAKT에 있다는 실증은 아니다. 정확한 누락 링크 수, OCPM을 적용한 후 물리적 정답까지 독립 재검증한 개선율은 not found. 기존 보고서의 Berti 외 조달 사례에서 업무량과 처리시간의 상관(0.89)은 특정 기록의 관측치이며 causal effect가 아니다. 해당 원문 https://link.springer.com/article/10.1007/s41060-023-00427-3 (기존 보고서에서 확인한 내용의 반대 해석). 작업량 자체가 오래 머무는 작업을 더 많이 포함하면 공통 duration 성분 또는 역방향 영향이 있을 수 있다. TAKT에서 이를 차량 추가의 비용 절감률로 쓰지 말아야 한다.

### 4.4 항만 실제 무효과: 예약 및 대기 분석의 좋은 결과가 정책 효과를 보장하지 않는다

Genevieve Giuliano, Thomas O'Brien, 2007, Transportation Research Part D: Transport and Environment 12(7), 460–473, Reducing port-related truck emissions: The terminal gate appointment system at the Ports of Los Angeles and Long Beach, https://doi.org/10.1016/j.trd.2007.06.004 ; 출판사 초록/결론 https://www.sciencedirect.com/science/article/abs/pii/S1361920907000600 .

캘리포니아 AB 2650 대응 예약제에 대한 2004년 1월~2005년 6월 16개월 모니터링에서 대기 또는 처리시간이 줄었다는 증거를 찾지 못했다. 개입 이전 gate queue 자료 부재와 실행 동기 문제가 해석을 제한한다. 이는 관측적 무효과 사례이며 예약이 모든 조건에서 해롭다는 인과 판정은 아니다.

후속 상세 보고서: Genevieve Giuliano, Sara Hayden, Paul Dell'aquila, Thomas O'Brien, 2008-02, METRANS Project 04-06, Evaluation of the Terminal Gate Appointment System at the Los Angeles/Long Beach Ports. https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf ; 서지 https://trid.trb.org/View/851359 . PDF 본문 추출 p.54–55(Table 23, Fig.13 설명)를 확인했고 페이지 screenshot은 cache miss로 시각적 대조가 되지 않았다. 따라서 그래프의 개별 점은 인용하지 않는다.

| 해당 터미널의 표본 관측 | 수치 |
|---|---:|
| 수입 pickup 모든 거래 평균 처리시간(예약 포함) | 52.6분 |
| 예약 수입 pickup 평균 | 84.6분 |
| 예약 평균 - 전체 평균(자체 산술) | +32.0분 |
| Table 23의 날짜별 수입 거래 중 예약 비율 | 6.1%, 1.8%, 8.8%, 5.3% |

숫자 출처: 위 METRANS 보고서 p.54–55. 예약군 평균의 비교 대상은 예약을 포함한 전체 평균이므로 예약 vs 비예약의 정확한 차이와 혼동하면 안 된다. 예약이 복잡한 거래에 더 많이 사용되었을 가능성을 저자가 제시했다. 전체 표본 모집단에서의 예약 처치 효과와 신뢰구간은 not found. 이 수치는 대기시간만의 수치도 아니고 순수 도크 경합도 아니다.

상반 조건의 근거: Nathan Huynh, 2009, Transportation Research Record 2100, 47–57, Reducing Truck Turn Times at Marine Terminals with Appointment Scheduling, https://doi.org/10.3141/2100-06 . 출판사 검색 초록에서 이산사건 시뮬레이션으로 내부 야드 turn time 약 44% 개선을 보고한다. 전문 직접 확인 및 실제 현장 무작위 비교는 not found. 실측 무효과와 다른 결론이 가능한 조건은 모델의 예약 간격, 처리용량, 지연·미도착 가정 및 실제 운영의 협조가 다를 때다. 두 연구는 서로 다른 estimand/대상이며 같은 정책의 재현 실패라고 단정할 수 없다.

TAKT에서 차량 대기 단축, 빈 복귀 제거, 도크 예약, 부품 적시 입고의 결과도 각각 별개의 중간 지표다. 하나의 시간을 줄이면 다른 위치의 대기가 늘 수 있고 생산은 그대로일 수 있다. 이 가능성을 외부수요/법규/장부를 고정한 별도 정책 팔에서 시험해야 한다. 증거: 위 항만 사례 및 §3의 수학적 반례. 실제 자동차 인바운드 정책 효과의 재현 실패를 보고한 동일 설정의 외부 논문은 not found.

### 4.5 연구 생태계의 증거 공백

Emilio Sulis, Laura Genga, Niels Martin, 2026, International Journal of Data Science and Analytics 22, article 198, Simulation and process mining: review and outlook, https://link.springer.com/article/10.1007/s41060-026-01166-x . 저자의 체계적 고찰은 선정한 105편 중 업무 시뮬레이션에 OC 패러다임을 사용한 연구를 당시 하나만 찾았다고 보고한다. 이는 조사 선정 기준에 관한 결과이지 2026년 현재 모든 OCPM 연구가 한 편이라는 뜻이 아니다. 이 고찰의 문제 제기는 자동 생성한 시뮬레이션 모델의 신뢰성, 상호작용과 데이터 준비 부담이다. TAKT와 동일한 엔진에서 OCPM과 잘 설계된 관계형 계측을 정답 차단으로 독립적으로 재현·비교한 연구는 not found. 독립 재현 실패도 not found. 발표된 성공 사례의 수와 실제 정확도 효과는 구분한다.

## 5. 공개 데이터와 도구 — 무엇을 검증할 수 없나

아래는 기존 보고서의 자료 목록을 확대하는 대신 각 자료의 실패 시험 역할을 부여한 것이다. 원 파일 전수 다운로드, 파일 해시, 파서 설치·버전별 상호호환 실행은 이번 조사에서 하지 않았다.

| 자료/도구 | 확인된 근거와 한계 | 권장 반증 시험 |
|---|---|---|
| Knopp & Graves, 2023, Zenodo, Container Logistics Object-centric Event Log v1 | CPN Tools로 생성한 인공 OCEL 2.0, SQLite와 CPN 공개. 실제 컨테이너 물류 관측 및 실제 현장 차단 정답이 아니다. 원문 https://zenodo.org/records/8289900 열람. | 2개 객체 관계 누락/오연결, 차량 ID 충돌, 중복 eventId에 대한 검사. v2와 비교할 때 버전/해시 고정; https://zenodo.org/records/8428084 의 파일 비교는 not found |
| Prasetyo, Sarno, Sungkono, Waspada, Budiraharjo, 2023, Mendeley Data v1 | 하역 시작 경계(선박에서 내린 뒤)부터 출문까지의 컨테이너 dwell 과정. 저장소는 3개월 기록을 설명, CC BY 4.0. https://data.mendeley.com/datasets/yvp2b4rtp3/1 | 같은 컨테이너 case의 단계 간 간격과 총 dwell은 테스트 가능. 교차 차량, 도크 요청, 실제 조립 부족과 공유 원천 ID의 정답은 not found |
| Hanung Nindito Prasetyo 외, 2024, Data in Brief 57, 110906 | 시드 논문 https://www.sciencedirect.com/science/article/pii/S2352340924008692 는 직접 403, https://pmc.ncbi.nlm.nih.gov/articles/PMC11424786/ 는 접근 검증 화면. 기존 일반 보고서가 원문 사본을 확인한 상태. DOI https://doi.org/10.1016/j.dib.2024.110906 | 자료 설명의 dwell 경계와 독립 차량 대기 경계를 구분. 해당 자료가 OCEL shared-event 정답을 제공하는지 not found |
| BPI Challenge 2019, van Dongen, 2019, 4TU.ResearchData | 실제 조달 XES, 결손·상대적으로 다른 업무 흐름. https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://link.springer.com/article/10.1007/s44311-026-00043-x | 누락 invoice·종료 사건·case 필터링의 민감도. 물류 차단 정답으로 쓰지 않음 |
| OCEL 2.0/2.1 공개 사양 | 2.0 JSON/XML/SQLite, 2.1 CSV 및 묶음 CSV/Parquet 안내. https://www.ocel-standard.org/specification/overview/ | 문법 검증 및 라운드트립 전후 원천 eventId, E2O qualifier, 관계 유효 시간, 속성 변화, 물량 차이. 모든 도구가 동일하게 처리한다는 증거 not found |
| PM4Py 공개 API | 단일 object type flatten 및 여러 OCEL 포맷 reader/writer 문서. https://processintelligence.solutions/static/api/2.7.17/generated/pm4py.ocel.ocel_flattening.html ; https://github.com/process-intelligence-solutions/pm4py | raw eventId가 변환 후 남는지와 merge/drop의 적용 규칙 검사; 평탄화를 정답 손실 기준과 분리, 버전과 의존성 고정 |
| OCPA, Adams·Park·van der Aalst, 2022, Software Impacts, 100438 | 설치·OCEL 2.0 import·process execution·conformance/performance 문서. https://doi.org/10.1016/j.simpa.2022.100438 ; https://ocpa.readthedocs.io/en/latest/ ; https://github.com/ocpm/ocpa | 공식 import 지원과 특정 precision/fitness 알고리즘 지원은 별개. 2026년 논문의 timeout/변환 조건 재검증. CPU/RSS/시간 제한, 실패 포함 coverage |
| ProM OCELStandard | 공개 tool-support 문서 https://www.ocel-standard.org/tool-support/software/ocpm_prom/ | 독립 parser/모델 재생의 후보. 해당 버전과 PM4Py/OCPA의 출력 동치 또는 실제 TAKT 규모 검증: not found |

시드 van der Aalst, 2023, Mathematics 11(12), 2691, https://www.mdpi.com/2227-7390/11/12/2691 은 직접 429, DOI도 429; 검색의 논문 본문과 기존 보고서가 확인한 기관 사본 https://publications.rwth-aachen.de/record/961617/files/961617.pdf 을 근거 범위로 사용했다. 다른 신규 문헌을 우선 사용했다.

특히 문법 스키마에 통과해도 없는 lot를 invented object로 만들거나 같은 물리 트럭을 다른 ID로 등록하는 오류는 남는다. 형식 호환성, 물리 의미의 정답성, 원인 진단 및 정책 효과는 네 개의 독립 검증 관문으로 둔다.

## 6. 소형판 반례 시험 — 실제 계산 결과(합성, 엔진 실행 아님)

### 6.1 목적과 공정한 비교 팔

정상판에서 OCPM이 순진한 평탄화보다 우세하다는 결과를 재연하는 데 그치지 않고, **같은 정보로 분석했을 때 개선이 사라지는 경우와 로그가 완벽히 같아도 원인 정답이 달라지는 경우**를 구성했다.

- F0: order case 평탄화, 원천 공유 이벤트의 물량을 case별로 합산, release부터 batch start 또는 horizon까지를 실제 차단 시간으로 간주. 의도적으로 잘못된 순진 기준.
- F1-sparse: 동일 로그에서 원천 eventId를 유지하는 정규 관계형/SQL 조회 및 case view. 관측하지 못한 guard는 unknown.
- OC-sparse: 같은 sparse 사건과 관계를 하나의 object-centric graph/원장으로 조회. 엔진의 미관측 guard는 동일하게 unknown.
- F1+: F1과 동일한 기본 원장에 관측 가능한 전체 guard snapshot을 붙임. order-tick을 중복 없이 직접 집계.
- OC+: 같은 추가 guard를 객체 관계와 연결하여 unique order-tick으로 집계.

F1+는 OCEL 전용 알고리즘을 쓰지 않는 강한 기준이다. 관계형에 동일 E2O 정보가 있다면 이미 손실 없는 저장이 가능하다. 동일 함수와 같은 정보의 두 표현이 일치하는 것은 수학적으로 예상되며, 정확도 동률은 독립 상용 도구 성능 비교가 아니다. 이 시험은 OCEL 라이브러리를 설치해 실행한 것이 아니라 Python으로 논리 구조를 재현·계산한 것이다.

### 6.2 시나리오와 엔진과 독립된 oracle 계약

H=12 tick=360초, half-open [0,12), 두 트럭 T1/T2, 각각 투어 V1/V2, 공급처 도크 D(용량1), 목적지 Dp, 공장 P의 품목 A 재고, 공장 Q의 B 계정, 공장 R의 C 계정. O1/O2는 P의 작지로 A를 각각 2개 요구, O3는 R에서 자재 준비 완료 및 즉시 시작, O4는 Q에서 B 부족으로 전 horizon 실제 시작 불가. 실제 물질 lot ID는 없음. e6의 O1/O2 링크는 **가상 시험에 명시한 계획상 수령 관계**이며 물리 소비 lot가 아니다. 실제 엔진에서 계획 관계가 없다면 기록하지 않는다는 원칙을 유지한다. 모든 수치는 본 연구 합성 가정이다.

| ID | tick | 활동 | 관계 / 수량 |
|---|---:|---|---|
| e1 | 0 | arrive | T1, V1, S1, D |
| e2 | 0 | arrive | T2, V2, S2, D |
| e3 | 0 | service_start | T2, V2, S2, D |
| e4 | 4 | service_end | T2, V2, S2, D |
| e5 | 4 | load_start | T1, V1, S1, D, S:A |
| e6a | 5 | load_end | T1, V1, S1, D, S:A; A 4개 |
| e6 | 6 | receipt | T1, V1, S3, Dp, P:A, O1/O2 planned; A 4개 |
| e7 | 0 | release | O1 |
| e8 | 0 | release | O2 |
| e9 | 0 | release | O3 |
| e10 | 0 | release | O4 |
| e11 | 6 | batch_start | O1, P:A (소비 2개, guard 상태 표와 대조) |
| e12 | 8 | batch_start | O2, P:A (소비 2개) |
| e13 | 0 | batch_start | O3, R:C |

T1은 [0,4) 대기, [4,5) 적재, [5,6) 이동하여 tick6 입고; 목적지 도크 서비스의 상세 시간은 이 최소 fixture에서 모델링하지 않는다. T2는 [0,4) 공급처 도크 점유, tick4 해제. O1은 tick6 시작 후 [6,8) 라인 점유, O2는 tick8 시작. O4는 H에서 right-censored.

**세계 A와 B는 같은 관측 로그를 갖는 별개 가능한 세계**이다. 정책 효과 비교가 아니라 정보 결손의 반례이므로 숨은 초기 상태의 차이를 의도적으로 허용한다. 두 세계 모두 같은 release와 같은 관측된 운송 사건을 갖는다.

| 숨은 상태 | 세계 A | 세계 B |
|---|---|---|
| 공급처 T1 pickup의 자재 준비 | [0,4) 준비됨 | [0,4) 준비 안 됨, tick4부터 준비 |
| P:A 잔고 | tick6 직전 0, 입고 4, 두 배치 소비로 0 | 동일 |
| O1에 대한 P 라인 | [0,6) free | 이전 배치가 [0,6) 점유(초기 상태가 다름); 해당 변화는 sparse log에 없음 |
| O2 | O1이 끝날 때까지 시작 가능한 슬롯/선정 상태가 아님 | 동일 |
| O3 | 시작 가능, tick0 시작 | 동일 |
| O4 | [0,12) 선택·라인 free·자재 부족 | 동일 |

따라서 독립 수작업 oracle로 지정한 차단 시간 벡터(순서 O1,O2,O3,O4)는 A=[6,0,0,12], B=[0,0,0,12] tick. 이 oracle을 분석기의 입력 레이블로 주지 않고 명시적인 state schedule에서 pending, selected, lineFree, materialOK를 생성해 F1+/OC+가 산출하도록 했다. 일부 구간의 otherGuardsOK는 모두 참으로 설정했다(실제 법규 완화가 아니라 이 소형 반례의 조건; 실제 실험에서는 법적 시계 포함). 도크·재고 guard가 동일 시각에 전환되면 정해진 상태 업데이트 후 구간을 판정한다.

### 6.3 이벤트·물량·시간 보존 계산

Python으로 위 14개 이벤트를 tuple 목록으로 구성했다. 두 세계에서 같은 직렬화의 SHA-256은 2e64e17415ecbcef36fcec9ade4e4bd6a8236345ffd8c19933693afc3e225670 (Python json.dumps(E), 아래 재현 스니펫의 tuple 순서/공백 방식). 이는 합성 sparse event list의 해시이지 실제 TAKT 엔진/장부 해시가 아니다.

| 측정 | 계산 결과 | 해석 |
|---|---:|---|
| 원천 unique eventId | 14 | 2개 동시 도착 e1/e2 포함 |
| order projection의 관계 행 | 9 | unique covered events=8, 결손=6, 수렴 초과=1; 14−6+1=9 |
| order projection receipt 행 | 2 | e6 공유 |
| 순진한 주문별 receipt 수량 합 | 8개 | 실제 입고 4개 대비 +4개(100% 과대) |
| eventId/이동량 기준 입고 | 4개 | 원천 보존 |
| (tick,activity)만으로 중복 제거한 arrive | 1개 | 실제 도착 2개 중 1개 손실 |
| 수렴 초과율 / 결손률 | 1/8=12.5% / 6/14≈42.9% | 서로 다른 분모 |
| P:A 물량 보존 | 0+4−2−2=0 | 두 작지의 실제 소비는 별도 상태 변화; receipt link에 곱하지 않음 |

수치 출처: 자체 Python 검산 및 명시한 합성 데이터. 문헌에서 가져온 통계가 아니다. 물리 수량에 고유 source movementId를 부여하는 설계는 OCEL 관계 명세 https://www.ocel-standard.org/specification/overview/ 를 활용한 적용 제안.

| T1의 대기 원인(단위 tick) | A | B |
|---|---:|---:|
| 전체 정차 대기 [0,4) | 4 | 4 |
| raw dock contention | 4 | 4 |
| raw material not ready | 0 | 4 |
| dock only | 4 | 0 |
| 두 제약 overlap | 0 | 4 |
| 원인 union | 4 | 4 |

B에서 raw 합은 8 tick이지만 물리 대기는 4 tick=120초. 도크만 먼저 비우는 국소 변화로 해당 시간만큼 시작을 앞당길 수 있다는 결론은 B에서 성립하지 않는다(다른 준비 제약이 계속 활성). A에서는 다른 제약이 유지된다는 가정하에 도크 제약 해소가 가능한 시작 시각을 앞당길 수 있다. 전체 네트워크 비용 효과는 어느 경우에도 실제 정책 replay 없이는 not found.

### 6.4 차단 분류 결과: 평탄화 개선은 정보의 개선과 구별해야 한다

F0가 release→batch_start 또는 H를 그대로 차단으로 보면 [6,8,0,12] tick. order-level 양성은 T_block>0. 각 세계의 4개 고유 작지가 고정 분모. TP/FP/FN/TN, F1-score=2TP/(2TP+FP+FN), MAE=Σ_o|T_hat−T|/4 tick/order로 정의했다. F1 분석 팔과 F1-score의 이름이 혼동되지 않도록 표에는 F1+ (방법), F1-score (지표)로 구분한다.

| 세계 | 분석 | TP | FP | FN | TN | MAE tick/order | F1-score |
|---|---|---:|---:|---:|---:|---:|---:|
| A | F0 | 2 | 1 | 0 | 1 | 2.0 | 0.8 |
| A | F1+ | 2 | 0 | 0 | 2 | 0 | 1 |
| A | OC+ | 2 | 0 | 0 | 2 | 0 | 1 |
| B | F0 | 1 | 2 | 0 | 1 | 3.5 | 0.5 |
| B | F1+ | 1 | 0 | 0 | 3 | 0 | 1 |
| B | OC+ | 1 | 0 | 0 | 3 | 0 | 1 |

자체 Python 검산. A의 F0 MAE=60초/order, B=105초/order. F1+와 OC+의 차단 정확도 개선 차이는 두 세계에서 정확히 0이다. 이는 guard 기반 계산에 필요한 관측이 모두 같고 알고리즘도 동등하다는 조건에서의 **null result**이지, OCPM의 시각화·연결 조회·유지보수의 이점을 부정하지 않는다.

F1-sparse와 OC-sparse에서는 적어도 O1의 정답이 미상이다. O1의 가능한 차단 범위는 이 두 세계에 국한하면 [0,6] tick. O4도 sparse log만으로 자재 부족/미선정/설비 점유를 확정할 수 없다. 추가 가정 없이 모든 sparse 주문의 정확한 coverage를 평가할 근거는 not found. 따라서 무리하게 네 작지에 숫자를 채워 F1-score를 보고하지 않는다. F0가 B에서 O1에 거짓 양성을 낸 반면 OC-sparse가 unknown이라고 정직하게 출력할 수 있는 것은 certainty 표현의 개선이지 원인 검출 정확도가 입증된 것은 아니다.

O1에 대하여 동일 가중 A/B의 로그 분석기에 MAE≥3 tick, 이진 오류율≥0.5라는 §2의 하한이 실제 구성에서 적용된다. 독립 seed가 아니라 동일 관측의 두 가능성에 대한 반례이므로 통계적 CI를 부여하지 않는다.

### 6.5 재현용 계산 스니펫

아래는 이 채팅에서 실행한 최소 검산 로직의 재현판이다. 별도 코드 파일은 생성하지 않고 이 보고서 안에만 싣는다. 엔진과 라이브러리 시험을 대체하지 않는다. 명시한 원장, 계산, oracle만으로 재검산할 수 있다.

~~~python
import json, hashlib
H = 12
E = [
 ('e1',0,'arrive',('T1','V1','S1','D'),0),
 ('e2',0,'arrive',('T2','V2','S2','D'),0),
 ('e3',0,'service_start',('T2','V2','S2','D'),0),
 ('e4',4,'service_end',('T2','V2','S2','D'),0),
 ('e5',4,'load_start',('T1','V1','S1','D','S:A'),0),
 ('e6a',5,'load_end',('T1','V1','S1','D','S:A'),4),
 ('e6',6,'receipt',('T1','V1','S3','Dp','P:A','O1','O2'),4),
 ('e7',0,'release',('O1',),0),
 ('e8',0,'release',('O2',),0),
 ('e9',0,'release',('O3',),0),
 ('e10',0,'release',('O4',),0),
 ('e11',6,'batch_start',('O1','P:A'),0),
 ('e12',8,'batch_start',('O2','P:A'),0),
 ('e13',0,'batch_start',('O3','R:C'),0)
]
F = [(e,o) for e in E for o in e[3] if o.startswith('O')]
receipts = [e for e,o in F if e[2]=='receipt']
print(len(E), len(F), len({e[0] for e,o in F}))
print(sum(e[4] for e in receipts),
      sum(e[4] for e in {e[0]:e for e in receipts}.values()))
print(hashlib.sha256(json.dumps(E).encode()).hexdigest())
assert len({e[0] for e in E if e[2]=='arrive'}) == 2
assert len({(e[1],e[2]) for e in E if e[2]=='arrive'}) == 1

def metric(pred, truth):
    tp = sum(a>0 and b>0 for a,b in zip(pred,truth))
    fp = sum(a>0 and b==0 for a,b in zip(pred,truth))
    fn = sum(a==0 and b>0 for a,b in zip(pred,truth))
    tn = len(truth)-tp-fp-fn
    mae = sum(abs(a-b) for a,b in zip(pred,truth))/len(truth)
    den = 2*tp+fp+fn
    return tp,fp,fn,tn,mae,2*tp/den if den else None

for world in ('A','B'):
    # Independently stipulated interval oracle, not fed into inference
    truth = [6,0,0,12] if world=='A' else [0,0,0,12]
    guards = []
    for k in range(H):
        invP = 0 if k<6 else 4-2*(k>=6)-2*(k>=8)
        if k==6: invP=4
        if k==8: invP=2
        for o in range(4):
            pending=[k<6,k<8,False,True][o]
            head=[k<6,k>=6,False,True][o]
            pfree=(world=='A' or k>=6) and not 6<=k<8
            free=[pfree,pfree,True,True][o]
            sufficient=[invP>=2,invP>=2,True,False][o]
            guards.append((o,k,pending,head,free,sufficient))
    relational=[sum(1 for i,k,p,h,f,s in guards
                    if i==o and p and h and f and not s)
                for o in range(4)]
    oc=[len({k for i,k,p,h,f,s in guards
             if i==o and p and h and f and not s})
        for o in range(4)]
    assert relational==truth==oc
    dock=set(range(4))
    material={k for k in range(4) if world=='B'}
    print(world, truth, metric([6,8,0,12],truth),
          metric(relational,truth), metric(oc,truth))
    print(len(dock),len(material),len(dock-material),
          len(dock&material),len(dock|material))
~~~

유의: 이 코드는 실행 상태의 정교한 물리 적재·운행 모델이 아니라 guard schedule에 대한 계산 fixture다. T1 원천/목적지 양쪽 상태 변경을 별도의 이동 경계로 두었고, P의 사전 시작 snapshot과 점유 구간을 의도적으로 단순화했다. 계산은 분류용이며 실제 비용·운행 휴식·외부 수요 테이프를 엔진에 재생하지 않았다. 내부 ledger 비간섭과 실제 법규 보존 테스트 결과는 not found.

### 6.6 다음 실제 소형판의 반증 계획

실제 엔진에서 다음 시험을 동일 시뮬레이션 입력과 분리된 oracle로 수행한다. 계측 ON/OFF의 상태/원장/외부 난수 tape 해시 일치, 신규 legal violation 없음, 기존 blocked-order 정의 변화 없음이 먼저다. 최적화·레버를 변경하지 않는다. 관측 guard를 추가해도 엔진의 판단 결과는 변하지 않아야 한다.

| 반증 시험 | 실패 판정(사전 규약 제안) |
|---|---|
| source state transition ID, 모든 shared relation, 동일 tick 독립 사건 | 원천 사건 하나라도 유실/합성/잘못 병합 또는 오연결 |
| transfer별 수량, 계정별 잔고 | 선언한 수치 정밀도를 넘는 보존 오차, 임의 lot가 정답에 사용됨 |
| 도크 요청/점유/해제, 차량 가용·법적 휴식, readiness 철회 | exact tick 합집합·노출의 불일치, 중복 시간, 준비 철회 누락 |
| 기존 head/line/BOM/정책·법규 guard 기반 분리 oracle | 잠재 부족/미선정/라인 busy를 실제 차단으로 오인, unknown을 확정 레이블로 변환 |
| H 직전 열린 작지와 대기, 초기 진행 구간 | 검열 제거 또는 전체 모집단에서 제외하여 지표를 개선 |
| F1+ vs OC+ (동일 원천과 동일 availableAt) | 사전 등록한 실용적 정확도 증분이 검증되지 않으면 우위 claim 보류 또는 기각 |
| 로그 스키마나 파서로 인한 결함 주입 | 알려진 ID/관계/상태 손실 미검출; 없는 위반 생성 |
| 같은 시간 예산에서 end-to-end 실용성 | timeout/실패를 포함하면 기준보다 개선이 없음 |

합성판에 대한 0 tick/0 ID 오류는 정수 엔진의 설계 목표이며 외부 산업 표준이 아니다. 실제 엔진 판정에 대한 요구 오차, 허용 runtime·메모리, 실용적 차이 δ는 아직 사용자 결정이나 엔진 사양이 없으므로 not found. 동일한 물리·업무 정답을 F1+와 OC+에 공통 사용한다. 원천 guard 추가로 정확도가 좋아진 효과와 새로운 graph 분석기의 효과를 분리하기 위해 정보량을 교차한 2×2 실험을 권한다. 출처 개념: https://doi.org/10.1016/j.is.2026.102766 ; https://doi.org/10.1007/978-3-031-82225-4_30 ; https://link.springer.com/article/10.1007/s10115-026-02904-0 .

## 7. 실험 평가의 반대 증거 — 모집단, 공유 baseline, 희귀 장애와 불확실성

### 7.1 배포 대상과 독립 단위가 없으면 개선률을 해석할 수 없다

내부 프로젝트의 Leipzig/Regensburg, Škoda, Mikawa, Asan, Spartanburg는 특정 구현 판 목록이지 실제 전 세계 공장에 대한 무작위 표본이 아니다. 배포 모집단의 시나리오·보드·차량·수요·고장 확률의 외부 대표 가중치: not found. 내부 문서 00-PROJECT-BRIEF.md(공개 URL not found). 따라서 우선 조건부 판별 성능, 정의한 시나리오 평균 및 희귀 장애 스트레스 성능을 분리한다.

한 판 안의 트럭·작지·연결성분·이벤트 관계·tick은 대기 원인과 재고를 공유할 수 있다. 독립 표본은 독립 외생 난수 실현을 사용한 seed block/판 실행 묶음이다. 같은 seed에서 F0/F1/OC 모두 같은 실행을 분석하면 모두 paired 측정이다. policy를 다르게 실행할 때 같은 seed 숫자만이 아니라 외부 수요/고장 원천별 tape가 일치하는지 확인한다. 기존 평가 근거: Averill M. Law, 2023, Winter Simulation Conference, Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas, https://www.informs-sim.org/wsc23papers/124.pdf (기존 보고서에서 확인한 출처). 관계 그래프의 성분 하나가 거대한 케이스가 될 수 있다는 별도 근거 https://doi.org/10.1007/978-3-031-82225-4_30 .

예를 들어 15 seed pair에 각 1000 event row가 있어도 독립 n=15이지 15000이라고 주장할 수 없다. 가상 등크기 cluster m과 내부 상관 ρ를 가정한 평균 분산의 배율(직접 유도)은 1+(m−1)ρ이다. m=1000, ρ=0.1이면 100.9; 행을 독립으로 처리한 SE는 이 이상화 사례에서 약 √100.9≈10.0배 작아진다. 이는 내부 상관을 가정한 수학 예시이며 TAKT의 ρ 추정치가 아니다. 실제 ρ 및 독립 반복의 필요 수는 not found.

### 7.2 공유 baseline 및 다중 탐색의 승자 편향

동일 baseline B를 이용한 여러 팔의 seed별 변화 D_{A,j}=Y_{A,j}−Y_{B,j}, D_{C,j}=Y_{C,j}−Y_{B,j}의 공분산은

$$\operatorname{Cov}(D_A,D_C)=\operatorname{Cov}(A,C)-\operatorname{Cov}(A,B)-\operatorname{Cov}(B,C)+\operatorname{Var}(B).$$

확립된 공분산 전개식. 예시로 A,B,C가 서로 독립이고 분산이 같으면 차이들의 상관은 1/2이다. 실제 paired 정책에서는 이 가정이 성립하지 않을 수 있으므로 추정된 전체 seed-block contrast covariance를 보존한다. baseline을 한 번만 실행한 뒤 모든 seed/팔이 재사용하면 baseline의 불확실성이 별도 공통 오차가 된다. 그 경우 독립 짝 수를 과장하지 말고 공통 상태 및 조건을 명시한다.

Charles W. Dunnett, 1955, Journal of the American Statistical Association 50(272), 1096–1121, A Multiple Comparison Procedure for Comparing Several Treatments with a Control, https://doi.org/10.1080/01621459.1955.10501294 (출판사 서지 확인). 공통 대조군의 여러 비교라는 설계에서 동시 오차 제어가 필요한 전형적 문제다. 원래 독립 그룹 모형을 TAKT의 CRN paired 자료에 그대로 적용하지 않는다. 전체 contrast 벡터를 seed block 단위로 재표집하거나 사전 지정 Bonferroni/Holm 등의 가족 단위 오차 제어, 또는 적합한 반복측정 동시 대비 방법을 사용한다. 비교군과 primary outcome을 분석 전에 고정한다.

가상 산술: 독립인 20개의 참 영가설을 각각 α=.05로 시험하고 하나라도 양성이면 성공이라고 하면 확률은 1−(1−.05)^20≈.642이다. 실제 공유 baseline의 상관이 있으면 이 숫자는 달라진다. 예시는 도구/파라미터/케이스 정의를 많이 시험한 뒤 최선 결과만 공개하는 위험을 설명한다. 탐색 seed와 최종 holdout seed를 구분하고, 실패 팔 및 중간에 변경한 metric도 지식베이스에 남긴다.

### 7.3 희귀 장애 과대표집이 결론을 뒤집는 수학적 사례

정상층 h=0, 희귀 고장층 h=1. 개선량을 양수일수록 좋게 정의한다. 가상 예시에서 정상층 Δ_0=−1 tick/order, 희귀층 Δ_1=+10 tick/order. 시험이 각각 50%이면 시험 평균 +4.5 tick/order, 실제 배포 비중 π_0=.95, π_1=.05라면 배포 평균 −0.45 tick/order. **동일 층별 효과라도 가중치에 따라 반대 결론이다.** 이 숫자는 직접 만든 사례이며 실제 TAKT의 가중치가 아니다.

일반식, Δ_h는 독립 seed-block에서 측정한 층별 평균 차이:
$$\widehat\Delta_{pop}=\sum_h\pi_h\bar d_h,\quad
\operatorname{Var}(\widehat\Delta_{pop})=\sum_h\pi_h^2s_h^2/n_h+2\sum_{h<g}\pi_h\pi_g\operatorname{Cov}(\bar d_h,\bar d_g).$$

π는 배포 비중으로 합 1, n_h는 독립 block 수, s_h는 해당 층 block 차이의 표준편차. 가중치와 block 관계를 알 때의 직접 선형 결합 분산식. 공분산을 무시하면 공유 seed의 영향을 제거할 수 없다. π가 미상이면 균등 macro, 샘플 구성비, 층별 결과 및 π 민감도만 제시하고 실제 전체 개선률은 not found. 샘플 strata에 π_h>0인 층이 아예 없으면 대표 평균을 점 추정할 근거가 없다. 층화/반복 통계의 방법 근거: https://online.stat.psu.edu/stat506/Lesson06 ; https://www.informs-sim.org/wsc23papers/124.pdf (기존 보고서 확인 범위). 수학 예시는 본 보고서 유도.

### 7.4 unknown, 검열, 실패까지 포함하는 판정

동일 분모 eligible order 집합 U에서 실제 y와 예측 ŷ를 비교한다. 결과를 내지 못한 U_unknown의 비율을 보고하고, 평가 가능한 subset에서의 F1-score와 전체 모집단에서의 보수적 오류 경계를 함께 제공한다.

$$coverage=|\{o\in U:\hat y_o\ {\rm known}\}|/|U|.$$

$$err_{\rm low}=E_{known}/|U|,\quad err_{\rm high}=(E_{known}+|U_{unknown}|)/|U|.$$

E_known은 평가 가능한 주문 중 오분류 수. 실제 label도 미상이라면 별도 oracle coverage를 명시하고 위 경계를 보수적으로 확장한다. 단순 F1-score에 이 경계를 그대로 대입하지 않고 TP/FP/FN 가능한 범위를 구한다. timeouts도 unknown/failure로 표시한다. §4.2의 conformance 실패 사례가 이 평가 원칙의 직접적 동기: https://link.springer.com/article/10.1007/s10115-026-02904-0 .

유한 horizon에서 이미 끝난 기다림만 평균을 내면 긴 미종료 기다림이 빠질 수 있다. 자체 예시: H=12에서 완료 대기 2, 4와 진행 중인 10 tick 관측이 있으면 완료 평균은 3 tick이지만 관측 제한 duration 평균은 (2+4+10)/3=16/3 tick이다. 후자는 전체 eventual wait의 평균이 아니며 미종료 구간의 하한이다. 본 연구 목표는 고정 H 안에서 발생한 실제 차단 tick의 보존으로 제한하고, horizon 이후 완료 시간 추정은 별도 estimand로 둔다. 미완료 작지가 0 tardiness로 처리되는 기존 ledger 문제를 이 분석에서 변경하지 않는다. 기존 due-in-horizon OTIF 분모도 유지한다. 데이터 근거의 결손과 필터링 사례: https://link.springer.com/article/10.1007/s44311-026-00043-x .

### 7.5 불확실성: 무효과 증명과 유의하지 않음을 구별

지표를 MAE 감소로 두면 d_j=MAE_{F1+,j}−MAE_{OC+,j}, 단위 tick/order, 양수 개선. 고정 모집단/독립 seed block의 paired mean 및 표준 오차:

$$\bar d=\frac1n\sum_jd_j,\quad s_d^2=\frac1{n-1}\sum_j(d_j-\bar d)^2,\quad CI=\bar d\pm t_{n-1,1-\alpha/2}s_d/\sqrt n.$$

정규성/적절한 t 근사 및 n>1이 필요한 구간. 작은 표본, 불안정 비율에서는 block bootstrap/분자·분모 및 민감도 분석을 같이 사용한다. 기존 출처 Law 2023 https://www.informs-sim.org/wsc23papers/124.pdf . 동등성/실용적 개선에 대한 본 연구 권고: 사전에 최소 의미 있는 개선 δ>0을 정하고 CI 하한이 δ를 넘을 때만 개선을 채택한다. 상한도 δ 이하라면 해당 계약에서 의미 있는 개선을 지지하지 않는다. CI가 넓게 걸치면 불확실이지 효과 없음이 아니다. 대칭 동등성 주장은 사전 정한 [-δ,δ]에 필요한 신뢰구간이 들어오는 별도 시험으로 구별한다. δ를 데이터에서 사후 결정하지 않는다. 실제 δ와 반복 수, 배포 오차율, 유의/동등 판정은 not found. §6의 exact null은 두 결정론적 표현의 동일 결과로서 이 CI를 계산할 독립 표본이 아니다.

## 8. 개발·지식베이스의 거부권: 어떤 주장을 올리지 말아야 하는가

다음 규칙은 논문의 보편적 요구사항이 아니라 TAKT의 반증 중심 채택 계약 제안이다.

| 주장 레코드 필드 | 필요 내용 |
|---|---|
| claimStatus | proven_identity / fixture_counterexample / engine_tested / no_increment / inconclusive / rejected 등과 이유 |
| population | 판 버전, 외부 수요 생성 규칙, 장애 원인 분포와 가중치의 근거, 희귀 stress와 정상 운영 분리 |
| independentUnit | 외생 realization/seed-block ID, baselineRunId, 공동 비교군, 학습·시험 분리 |
| event provenance | eventSchemaVersion, 원천 state transition ID/qualifier, availableAt, relation 근거와 missing reason |
| estimand | 분자·분모·단위, 정의된 guard와 duration, raw/only/union, censoring, unknown coverage |
| comparison | 동일 정보 F1+/OC+, sparse/complete 교차 팔, 계측 ON/OFF, 별도의 정책 팔 |
| uncertainty | n independent blocks, 층별 수치/CI, 다중 비교, timeout/failed/unknown 수와 경계 |
| oracle | 분석기와 독립된 상태/주입 기록, oracle 접근 시점, 검증 불능 항목 |
| invariants | identity/quantity/duration, 엔진 상태/ledger/OTIF/법적 제약/외부 demand hash |
| counterexamples | 같은 관측의 다른 원인, giant component, 결과 동률, 반대 방향의 seed, 데이터 결손 |
| sourceURL | 외부 근거 원문 URL 및 확인 범위, 내부 자료 공개 URL not found |

사전 판정은 다음처럼 분리한다. (i) 원천 ID·수량·tick 및 장부 무결성 실패 → exporter/계측 자체 거부. (ii) OC가 동일 정보 F1보다 개선되지 않으면 진단 우위 claim 거부 또는 불확실, 단 저장·조회 편의의 채택은 별도. (iii) 추가 상태 계측으로만 좋아진 결과면 효과를 계측에 귀속. (iv) 실제 정책 시험에서 개선되지 않으면 그래프 진단 자체의 정확성 여부와 별개로 정책 claim 거부. (v) 배포 가중치 미상 또는 복잡한 판이 미평가이면 모집단 전체 개선 주장 금지.

실제 engine 시험에서는 기존 장부(C_stop, C_late, truck wages/fuel/depreciation, inventory holding 등), 현행 OTIF의 due-in-horizon 분모 및 legal violation 판정, 외부 demand와 초기 상태, 기존 no-new-blocked-order 조건을 그대로 사용한다. 계측 변화 팔의 비용이 달라지면 성과가 아닌 비간섭 실패로 먼저 조사한다. 비용 함수 자체를 수정하는 실험은 alternative ledger라는 이름의 독립 팔로 구분하며 기존 장부를 보존한다. 프로젝트 근거 00-PROJECT-BRIEF.md, 공개 URL not found. 통제 반복 평가 근거: https://www.informs-sim.org/wsc23papers/124.pdf .

## 9. 반대 증거와 남은 공백에 대한 최종 판정

- 확립: 공유 이벤트의 ID와 관계를 보존해야 한다. 그러나 정확하지 않은 ID 또는 결손된 관계는 OCEL에서도 오류를 낸다. 동일 관측의 두 세계에서 실제 차단이 다른 반례는 관측 정보만으로는 모든 원인을 식별할 수 없음을 증명한다.
- 문헌 사례의 실패: 연결성분 접근의 계산 timeout과 시각화 곤란, 일부 SAP 로그에서 대안적 케이스 정의의 열위, OCPA를 사용한 연구의 적합성 계산 누락, 실제 조달 데이터의 결손·오연결, LA/Long Beach 항만의 예약제 무효과 관측.
- 자체 검산: 공유 수량 중복과 동시 사건 잘못 병합을 확인했다. 정답 guard를 추가한 관계형과 객체 중심 분석의 차단 정확도는 동률이었다. sparse 로그에서는 두 세계를 구별할 수 없었다. 수량/시간/정답 검산은 해당 합성 fixture에만 한정된다.
- not found: 자동차 인바운드 실측에서 트럭·도크·작지·품목 계정 전체의 정답 guard와 공유 이벤트를 공개한 독립 데이터, 동일 강한 기준선 대비 OCPM 진단 정확도 개선율 및 재현 실패율, 실제 TAKT 엔진 계측·오버헤드·법규·장부·수요 비간섭 검증, 실제 외부 배포 가중치, 라이브러리 간 완전한 relation/quantity round-trip, 적절한 최소 반복 수와 실용적 δ.
- 조사 한계: MDPI/ScienceDirect 직접 접근 429/403, 일부 최신 논문 직접 open cache miss; 위에 명시한 검색 본문/기관 서지 수준만 사용. METRANS PDF 본문 확인, screenshot cache miss. 시드 dwell 논문은 기존 보고서가 확보한 원문 사본에 대한 확인 기록과 직접 열린 데이터 저장소에 제한. 외부 자료의 자동 탐지 성능을 독립 재실행하지 않았다. 본 합성판은 엔진이나 라이브러리를 설치해서 검증한 것이 아닌 결정론적 Python 산술과 상태 분류 시험이다.

최종 반대 판정: **OCPM은 관측 사실의 다대다 표현과 조회를 위한 후보이다. 그러나 원인 진단의 필수조건도 충분조건도 아니다. 원천 guard를 충분히 계측하고 동일 정보를 손실 없이 보존하는 관계형 분석이 더 단순하고 동등하게 정확한 경우에는 그 방식이 우선이다. 실제 증분 효과가 검증된 경우에만 OCPM 진단 계층을 추가한다.**

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경 권고 | 근거 원문/공식 URL |
|---|---|
| OCEL schema pass를 채택 근거로 단독 사용하지 말고 원천 identity·관계 대조를 hard gate로 삼는다 | https://doi.org/10.1016/j.is.2026.102766 ; https://link.springer.com/article/10.1007/s44311-026-00043-x ; https://www.ocel-standard.org/specification/overview/ |
| 준비·경합·선정·라인·재고 guard가 없다면 원인을 unknown과 범위로 표시한다. lot 계보를 만들지 않는다 | https://doi.org/10.1016/j.is.2026.102766 ; https://arxiv.org/abs/2204.10662 ; https://www.vdaalst.com/publications/p1259.pdf ; 자체 반례 §2·6(외부 URL not found) |
| synchronization/pooling과 raw 대기를 인과적 절감량으로 합산하지 않는다 | https://doi.org/10.1007/978-3-031-17995-2_20 ; https://doi.org/10.1016/j.is.2024.102434 ; https://doi.org/10.1016/j.trd.2007.06.004 |
| 단일 case의 결손뿐 아니라 객체 중심 연결성분의 폭발·발산·잘못된 투영을 검사한다 | https://doi.org/10.1007/978-3-031-82225-4_30 ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 |
| 복잡한 판의 timeout과 unknown까지 분모에 넣고 문법·모델 fitness와 물리 적합성을 분리한다 | https://link.springer.com/article/10.1007/s10115-026-02904-0 ; https://icpmconference.org/2021/precision-and-fitness-in-object-centric-process-mining/ |
| 공개 물류 데이터는 합성 관계·dwell 경계의 반증에 사용하되 실제 차단 정답은 엔진 oracle로 확보한다 | https://zenodo.org/records/8289900 ; https://data.mendeley.com/datasets/yvp2b4rtp3/1 ; https://doi.org/10.1016/j.dib.2024.110906 |
| 순진한 flat만 비교하지 말고 동일 정보·동일 예산의 F1+를 반드시 비교하며 동률도 결과로 등록한다 | https://doi.org/10.1016/j.is.2024.102434 ; https://doi.org/10.1007/978-3-031-82225-4_30 ; 자체 Python 검산 §6(외부 URL not found) |
| 예약·배차·차량 추가의 효과는 별도 정책 팔에서 검증한다. 기존 ledger, 법규, 외부 demand 불변 | https://doi.org/10.1016/j.trd.2007.06.004 ; https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf ; https://doi.org/10.3141/2100-06 |
| 배포 비중, seed-block, 공유 baseline covariance, 사전 지정 다중 비교와 실패 seed를 명시한다 | https://doi.org/10.1080/01621459.1955.10501294 ; https://www.informs-sim.org/wsc23papers/124.pdf ; https://online.stat.psu.edu/stat506/Lesson06 |
| 실제 TAKT의 정확도 향상 및 비용효과가 미입증이면 보류한다. 진단과 정책 효과를 분리한다 | https://link.springer.com/article/10.1007/s41060-026-01166-x ; https://link.springer.com/article/10.1007/s10115-026-02904-0 ; 실제 TAKT 근거 not found |
