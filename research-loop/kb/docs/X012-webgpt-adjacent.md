---
id: X012-webgpt-adjacent
question_id: X012
domain: logistics
source: webgpt-adjacent
title: 운송 부하를 반영한 작지 투입 제어
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #12 — 트럭을 두고 경쟁하는 내부 작업을 언제 실행 가능 상태로 내보낼지 별도 제어할 필요가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X012 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X012 연구 보고서 — 이웃 분야 · 최근 동향: 이동 자원과 생산 자원의 실행 허가를 함께 제어할 수 있는가

조사일: 2026-11-28 (KST). 판정: **검증할 가치가 높은 제어 레버이지만, 공유 차량 제약에서는 반례가 존재한다. 채택 보류, 반증 실험 권고.**

## 0. 범위, 기존 보고서와의 차이, 근거 등급

GitHub master의 기존 일반 조사 webgpt.md를 읽었다. blob SHA a09086e25392793d8bc80f9a37529a700d1bc5a5. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md . 기존 문서는 CONLOAD, SA, LUMS-COR, 공개 팹 모델, 29대 실험 및 종단 장부를 이미 자세히 다룬다. 여기서는 이를 재작성하지 않고, 새 문헌으로 다음 판단을 추가한다. (1) 물류 자원이 생산의 이동 병목인 경우의 직접적인 부정적 실험, (2) 창고 피킹·공항 출발 미터링·당일배송의 실행 허가, (3) 조립 동기화, 계층적 생산 허가와 제한 버퍼, (4) 2021~2026년 예측·학습·제어의 발전, (5) 이 관점으로 달라지는 반증 설계.

시드 두 편은 다시 확인했다. 2021 IJPR 원문 URL은 직접 열기 403이나 검색 색인 본문에서 실험 전제를 확인했다: https://www.tandfonline.com/doi/full/10.1080/00207543.2020.1797208 . WSC 2020 원문은 직접 읽었다: https://informs-sim.org/wsc20papers/189.pdf . 기존 문서에 없는 문헌을 우선했다. 검색어: material handling order release control, direct workload control, assembly job shops coordination, sequential zone picking workload control, dynamic dispatch waves, airport surface metering, adaptive time limit, admission control, fab aggregate modeling, semiconductor discrete-event benchmark. 일반 웹 검색이며 Deep Research 미사용. 체계적 문헌고찰의 완전성이나 실험 재현을 주장하지 않는다.

근거 등급: [정의/유도] 주어진 모형의 수학적 결과, [모의실험] 논문의 특정 조건에서의 결과, [현장 관측] 실제 데이터이나 인과효과 보장 없음, [현장 실증 보고] 운영기관 자체 집계, [제안] TAKT에 새로 적용할 가설, [not found] 확인 못한 값·자료. 출판연도는 권호 연도를 우선하고 온라인 공개 연도 차이를 병기한다.

프로젝트 전제는 제공된 내부 요약과 기존 보고서에 따른다. Leipzig는 24,780틱, 1틱=30초, 트럭 29대 고정 실험, 외부 작지·수량·납기 고정. 현 장부는 재료 부족 정지, 완료시 지각, 운송·재고 비용으로 구성한다. 내부 잠정 측정에서 복귀 제거 실험은 15짝에서 정시율 +3.06%p, 총비용 +3.27%로 비용 방향이 불명확했으며 가용 차량 부족이 거의 해소되지 않고 도크 대기가 증가했다. 이 수치는 WLC의 효과가 아니다. 내부 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

### 0.1 이번 관점의 핵심 판정

- 생산 순서와 투입 허가를 분리할 수 있다는 것은 이미 확립된 제어 구조다. 그러나 **작업 선택지를 줄이는 것이 항상 유리하지는 않다.** 운반 차량이 제약이면 그 반대인 실험도 있다.
- 물리적으로 트럭을 점유하는 대기와 물품만 기다리는 사전 풀은 비용이 다르다. 공항 출발 미터링은 이런 차이의 좋은 현장 유사 사례다. 다만 TAKT에서 이동 전 대기가 정말로 자원을 해방하는지 계측해야 한다.
- 작업 건수보다 남은 작업량을 더 자주 갱신하는 접근에 2026년 창고 분야의 신규 실증 근거가 있다.
- 복잡한 전역 COLA만 시험하지 말고 국소 직접부하와 하류 공간/조립 동기화를 각각 반증 가능한 별도 팔로 시험한다.
- 최적화·RL로 바로 넘어가지 않는다. 먼저 상태·비용의 보존, 허가가 실제 행동을 바꾸는지, 처리량과 전체 대기가 어떻게 변하는지 증명한다.

각 근거와 적용 한계는 아래 절에서 다룬다.

## 1. 가장 가까운 이웃: 제조 작업장과 공유 자재운반 차량

### 1.1 2021년의 직접적인 반례 — WLC가 운반 병목에서 역효과를 내다

Matthias Thürer, Mark Stevenson (2021), *Material handling and order release control in high-variety make-to-order shops: an assessment by simulation*, Operations Management Research 14, 494–506. 출판사: https://doi.org/10.1007/s12063-021-00229-5 . 저자 원고: https://eprints.lancs.ac.uk/id/eprint/161276/1/PURE_Thurer_and_Stevenson_OMR_2021.pdf .

[모의실험] 순수 job shop(경로 방향성이 약한 작업장)과 general flow shop(방향성이 있는 작업장)에서 작업장 dispatch, 차량 선택, 작업 투입 제어를 함께 평가했다. 생산설비와 운반차량을 같이 모델링했다는 점에서 반도체 원전보다 TAKT의 병목 구조에 가까운 연구다. 저자들은 순수 job shop에서는 WLC가 납기 성능에 해로울 수 있고, 방향성이 있는 작업장에서는 납기 훼손 없이 현장 체류시간을 줄일 수 있다고 결론 내린다. 특정 실험의 결론이지 모든 운송망에 대한 정리는 아니다.

조건(논문 §3, Table 8): 차량 6대, 이동 거리 계수 k=0.33 또는 0.43, 단일 적재 기준 순수 job shop 차량 이용률 약 70%/91%, 복수 적재는 용량 10에 작업 크기 1~4이고 같은 목적지만 합적재. 첫 공정까지와 고객 출하는 별도 운반 체계로 제외. 단방향 경로이며 차량은 다음 요청이 없으면 마지막 하차 위치에서 기다린다. 모든 주문 수락, 자재 가용, 경로/처리시간 정보 보유. LUMS-COR norm 8, 10, 12, 14, 16 및 무한, 주기 4, 공정당 계획 체류 허용량 10(모두 논문 모형 시간 단위).

| Table 8 조건, LOQ 차량 발의 규칙 | 전체 체류 TTT | 투입 후 SFTT | 지각 주문 비율 | 평균 지각 | 차량 이용률 |
|---|---:|---:|---:|---:|---:|
| 순수 job shop, norm 16 | 33.5 | 30.3 | 8.8% | 1.5 | 90.6% |
| 순수 job shop, norm 12 | 34.1 | 28.6 | 10.5% | 1.7 | 90.6% |
| 순수 job shop, norm 8 | 36.2 | 24.0 | 16.8% | 3.0 | 90.4% |
| general flow shop, norm 16 | 28.1 | 25.4 | 3.7% | 0.3 | 74.8% |
| general flow shop, norm 12 | 28.3 | 24.3 | 4.0% | 0.5 | 74.9% |
| general flow shop, norm 8 | 28.0 | 20.9 | 4.6% | 1.1 | 74.7% |

공통: k=0.43, 단일 적재, station-initiated SD, 생산 MODD dispatch. 원고 Table 8(25쪽), 위 URL. LOQ는 가장 긴 출고대기열을 우선하는 차량발의 선택 규칙이다. 표는 norm 간 비교이며 무한 한도 대비 수치로 오인하지 않는다. TTT/SFTT와 지각시간 단위는 논문의 모형 시간이다. 표의 값에서 유도하면 순수 shop에서 norm 16→8일 때 사전 대기는 3.2→12.2, SFTT 30.3→24.0이지만 TTT 33.5→36.2이고 지각 주문 비율은 8.0%p 악화한다. 차량 이용률은 거의 변하지 않는다. 직접 원문 표 텍스트를 확인했으나 PDF 화면 검증은 cache miss였다.

[제안] 이 수치가 바로 우리 반증의 형태다. 조립 방향성만 보고 성공을 기대하지 말자. 전체 물류망은 상류→하류 방향의 생산 DAG와, 공차 재배치 및 공통 차량이 순환하는 그래프가 결합되어 있다. 차량이 모든 공장을 오갈 수 있으므로 생산 경로가 정렬되더라도 차량의 선택 문제는 순수 job shop에 가까워질 수 있다. LOQ는 별도 비교 후보로만 두고 기존 dispatch를 바꾸지 않는다. 차량의 이용률이 높은 것 자체, 또는 허가 후 체류시간의 감소 자체는 승리 조건이 아니다. 정확한 TAKT 경로 방향성·공차거리·부품별 제약에 따른 이식 효과: not found.

### 1.2 제한 버퍼가 있는 경우 — 반대 방향의 조건부 근거

Thürer, Lin Ma, Stevenson (2021), *Workload Control order release in general and pure flow shops with limited buffer size induced blocking: an assessment by simulation*, International Journal of Production Research 59(8), 2558–2569. 서지 및 초록: https://ideas.repec.org/a/taf/tprsxx/v59y2021i8p2558-2569.html .

[모의실험] 후속 작업장 버퍼가 가득 차면 전 공정의 작업물이 남아 자원을 막는 상황에서 WLC가 blocking 악영향을 완화한다고 보고했다. 이 결과와 §1.1은 모순이 아니라 환경 차이에 대한 경고다. 본 논문의 정확한 버퍼 크기별 효과 표는 not found(접근한 초록에서 확인 불가).

[제안] 목적지 재고가 이미 충분한 것과 실제 도크/버퍼가 가득 찬 것은 다르다. 게이트의 이익은 후자와 같은 물리적 제약을 줄일 때 특히 기대할 수 있다. TAKT에서 도크 앞 대기차량이 주행 가능한 차량을 빼앗는다면 WLC 후보, 단순히 요청 객체가 메모리 큐에 많이 존재하는 것이라면 혼잡의 근거가 아니다. 도크 수용 가능성과 기존 stock limit를 관측하되 원래 모델에 없던 물리 용량 제한은 새로 가정하지 않는다. 강제 blocking을 추가하는 실험은 명시적인 별도 모형이다.

### 1.3 직접 부하(Direct WLC) — 국소 입구가 전역 계산을 대체할 수 있는가

Nuno O. Fernandes, Matthias Thürer, Mark Stevenson (2022; 온라인 2020), *Direct Workload Control: simplifying continuous order release*, IJPR 60(4), 1424–1437. https://doi.org/10.1080/00207543.2020.1857451 ; 저자 원고 https://eprints.lancs.ac.uk/id/eprint/149093/1/IJPR_Direct_WLC_PURE_Copy.pdf .

[정의] 자원 g에 직접 도착한 작업량 L^D_g, 그 자원에 도착하기 전 상류의 간접 부하 L^I_g, 그 자원 작업을 완료하고 하류에 있는 부하 L^C_g를 구분한다. Direct WLC는 첫 자원 g(i)의 직접 부하만 사용한다.

$$
\text{admit}(i)=1\{L^D_{g(i)}+p_{i,g(i)}\le N_{g(i)}\}.
$$

p는 해당 첫 공정 시간, N은 그 작업장의 시간 단위 norm. 대기열이 비면 첫 공정이 해당 자원인 풀 작업을 norm과 별도로 허가하는 규칙을 추가한다. [모의실험] 평균 성능은 복잡한 aggregate 접근과 유사했지만 경로 길이별 납기 결과가 달랐고, 첫 작업이 norm보다 큰 주문의 사전 대기가 길어졌다. 실험은 균형 자원, 1~6공정, 평균 1 시간 단위의 절단 Erlang-2, 상한 4, 90% 목표 이용률, 외생 납기 여유 U(35,55)였다. 논문 §2–5.

[제안] 운송 ready pool에서 즉시 차량에 실을 수 있는 의무의 직접 부하를 따로 제한하는 국소 팔을 둔다. 간접 작업을 무시하는 간단한 팔도 평가해야 복잡한 경로예측의 추가 가치가 드러난다. 한계: 물류의 최초 지점은 작업장이 아니라 차량의 현재 위치·적재 적격성에 의해 달라질 수 있다. 그러므로 공장별 독립 허가가 같은 트럭의 용량을 중복 약속하지 않도록 전역 차량 예산을 원자적으로 갱신해야 한다. 장거리/여러 부품 의존 작업의 대기 age와 납기 악화를 별도 검사한다.

### 1.4 조립 동기화 — 단품의 정시 완료보다 kit의 동시 준비

Jianjun Liu, Martin J. Land, Jos A. C. Bokhorst, Qingxin Chen (2023; 온라인 2022), *Improving coordination in assembly job shops: redesigning order release and dispatching*, Flexible Services and Manufacturing Journal 35, 669–697. https://doi.org/10.1007/s10696-022-09454-x ; 저자 대학 https://research.rug.nl/en/publications/improving-coordination-in-assembly-job-shops-redesigning-order-re/ .

[모의실험, 초록 확인] 진행·긴급도·부하 상태로 사전 풀의 순서를 개선하고 조립에 중요한 부품을 적기에 투입하는 선택 방식을 평가했다. 투입 후의 동적 dispatch 역시 함께 연구했으며 정적 방식보다 좋았다고 보고한다. 세부 성능 수치·정확한 원전 선택식은 not found(대학의 출판본 PDF 링크도 cache miss). 따라서 두 변경을 동시에 시행한 결과를 우리 gate 단독 효과로 해석할 수 없다.

[제안] 조립을 위해 자재의 단순 수량 합보다 동시에 사용 가능한 배치 수를 정의한다. p 공장, k 부품, b_pk 배치당 소요량, I_pk(t) 물리 재고, R_pk(t) 이미 확정된 예약량, D_p^batch(t) 현재 미충족 배치 수.

$$
K_p(t)=\min\left(D_p^{batch}(t),\min_{k:b_{pk}>0}\left\lfloor\frac{[I_{pk}(t)-R_{pk}(t)]_+}{b_{pk}}\right\rfloor\right).
$$

K_p 단위는 배치. 실제 즉시 사용 가능량만 계산하며 계획 ETA는 별도 예측량이다. 중복 예약 금지. 수요가 여러 품종이면 BOM과 예약을 품종별로 해결해야 한다. 수량 배분은 회계상 귀속이며 내부 재고에 실제 lot identity가 생기는 것은 아니다. [유도] 부품별 10개+10개가 필요한 한 배치에 A만 20개 있어도 B=0이면 K=0. 그래서 A 배송 한 건의 한계 kit가 0인 경우에도 A+B 최소 묶음의 한계 kit는 1일 수 있다. 이 비가산성 때문에 개별 배송 점수와 단일 배송 override는 충분하지 않다.

## 2. 생산계획의 최근 변화: 생성·투입·실제 실행을 독립 레버로

### 2.1 2025 계층형 material flow control

Thürer, Fernandes, Hermann Lödding, Stevenson (2025; 온라인 2024), *Material flow control in make-to-stock production systems: an assessment of order generation, order release and production authorization by simulation*, Flexible Services and Manufacturing Journal 37, 1–37. https://doi.org/10.1007/s10696-024-09532-2 .

[정의/모의실험] 주문 생성, 현장 투입, 생산 허가는 서로 다른 세 단계이며 상위 단계의 부하가 다음 단계의 작업량을 제한한다. WLC의 norm 후보 3.5/4/4.6/5.3/6.1 모형 시간, POLCA 루프 카드 수 4/6/8/10 및 즉시 처리 기준을 비교했다. 적절한 WLC norm은 재고 충족률을 높일 수 있었으나 생산 허가 POLCA의 효과는 경로별로 달랐다. Table 7의 Type 1 즉시 허가 86.4%, 카드 4는 78.4%라는 역효과가 보고된다. 여기서 fill rate는 고객 주문 도착 즉시 재고로 충족하는 비율이며 모든 주문은 결국 충족한다고 가정한다. 우리 OTIF와 다르다. 데이터는 저자 요청 방식(§Data availability), 공개 파일 직접 다운로드는 not found.

[제안] TAKT에서는 외부 수요 생성 단계를 봉인하고, 내부 의무 공개→실행 허가→물리 시작만 분리한다. 생산 WLC와 운송 토큰을 서로 독립적으로 켜고 끌 수 있어야 한다. 목적지 쌍의 POLCA형 공간 토큰은 도크 슬롯 또는 인수 가능량의 한도에 빗댈 수 있으나 고정 셀 경로와 동일한 개념은 아니다. 한 토큰을 입구에서 잡고 실제 완료에 돌려주며, 도크 토큰과 차량 토큰의 동시 획득 실패 시 부분 예약은 해제한다. 물리적으로 적재된 트럭에 이미 약속한 예약을 취소하지 않는다. 교착 상태를 계측한다.

### 2.2 조기생산/납기 사이의 적응형 허가창

Stefan Haeussler, Philipp Neuner, Matthias Thürer (2023; 온라인 2022), *Balancing earliness and tardiness within workload control order release: an assessment by simulation*, Flexible Services and Manufacturing Journal 35, 487–508. https://doi.org/10.1007/s10696-021-09440-9 . 자료: https://data.mendeley.com/datasets/4n83dt4tzm/2 (v2, CC BY-NC 3.0).

[모의실험] 순수 job shop에서 planned release date를 기준으로 미래 작업의 투입 후보 범위를 제한하는 time limit를 부하 상태에 따라 켜고 껐다. 항상 시간창을 제한하면 납기가 악화될 수 있고, 제한이 없으면 조기 완료와 재고가 증가할 수 있다. 연구에서는 고부하 시에만 time limit를 적용하는 Overload 방식의 균형 성능이 좋았다. §4.3의 time limit=10, 부하 수준 15,20,25,30,35는 그 모형의 탐색값이다. 이를 우리 틱 수로 환산할 물리 기준은 not found.

[제안] 후보 내부 작업 i에 대해 외부 납기 d_j에서 예상 잔여 리드타임을 빼서 latest desired authorization을 추정한다.

$$
\ell_i(t)=\min_{j\in J_i}\left(d_j-\widehat L_{ij}(t)\right),\qquad
z_i(t)=\ell_i(t)-t.
$$

J_i는 실제 충족에 기여할 수 있는 부모 작지 집합 또는 수량귀속, L_hat은 허가부터 부모 완료까지 예측한 시간(tick). 값 z는 납기 여유이며 d_j 자체를 변경하지 않는다. 미래 작업을 지나치게 일찍 보내 재고를 늘리는 것이 문제라면 고부하 때 z_i가 큰 후보에만 추가 보류창을 적용할 수 있다. 단, 우선순위의 변경과 허가의 변경을 분리하고, 오판이 잦으면 즉시 허가로 돌아가는 팔을 둔다. 원전 결과가 혼류·이동 병목에 유지된다는 증거는 not found.

## 3. 창고·항공·당일 배송: 물리 이동을 시작하기 전 대기시키는 실전 문제

### 3.1 2026년 11월의 창고 연구 — 건수보다 잔여 작업을 세는 근거

Sebastian Debold, Jochen Gönsch (2026-11-25), *Deep reinforcement learning for dynamic capacity control in sequential zone picking systems*, OR Spectrum, online first. https://doi.org/10.1007/s00291-026-00880-z ; 저자 프리프린트 https://ssrn.com/abstract=7395158 .

[정의] carton limit는 창고 내 상자 수를 제한하고 pick limit는 미처리 피킹량을 제한한다. 논문 식 (3)의 구조를 단순화해 표기하면 다음과 같다.

$$
x_t=\mathbf1\{n_t<CL_{\max}\;\land\;
\sum_{o\in O_t}\sum_i D^t_{io}+\sum_i D_{io'}\le PL_t\}.
$$

n_t는 시스템 내 박스 수, CL_max는 물리 상한(개), O_t는 현재 박스 집합, D^t_io는 SKU i의 박스 o 잔여 피킹 수량, o'는 다음 박스, PL_t는 잔여 피킹 수 상한. 피킹을 수행할 때마다 잔여 부하가 감소한다. 박스 수는 출구에서 나갈 때만 줄어드는 지연 신호다.

| 결과 | 비교와 분모 | 근거 등급 |
|---|---|---|
| 평균 처리량 +2.3% | 300 모의실험 사례의 ex-post 정적 최적 pick limit 대 carton limit, 논문 결론(초록은 약 2% 표현) | 모의실험, 사후 최적 비교 |
| 시간당 picks +6%, 재순환 -7% | HelloFresh 100개 초과 zone, 4개월 자료에서 pick limit가 binding인 시간대와 carton limit가 binding인 시간대 비교 | 현장 관측 |
| 평균 처리량 약 +7%, 약 8% 사례에서 +20% 이상 | 학습한 동적 PPO 정책과 정적 기준 | 모의실험 |

출처: 위 DOI §7–8. 11 zone 모형, 30주 주문 데이터, 각 주 60,000건. ex-post 정적 비교에서 carton 1~180, pick 1,4,...,538 후보. 실제 운영 데이터는 비무작위이며 저자도 편향 가능성을 배제할 수 없다고 명시한다. 실제 원시 데이터 공개 및 동일 기준 비용·납기 효과는 not found. 논문 직접 open은 cache miss였으나 출판사에 색인된 본문 식, §7, §8 및 SSRN 초록을 확인했다. 최신 온라인 공개일은 2026-11-25이다.

[제안] 이 연구가 기존 보고서의 잔여 truck-tick 가설을 직접 강화한다. 전체 주문이 완료되기 전에도 상차·주행·하차가 끝나면 완료된 작업량을 즉시 제거한다. 다만 박스 수와 마찬가지로 물리 점유 자원은 별도 제한한다. 미완료 주문 수 한도와 잔여 부하 한도는 둘 다 유용할 수 있다. 순회가 끝나기 전 완료한 배송을 잔여 부하에서 빼는 대신 앞으로 남은 공차 복귀와 다른 하차는 그대로 센다. 차를 풀어주는 물리 사건과 회계상 완료 사건을 분리한다. 우리에게 전용되는 것은 갱신 신호의 구조이지 +7% 성능값이 아니다.

### 3.2 항공 출발 미터링 — 저비용 공간에 기다리게 한다

NASA (2022), *NASA Delivers on Making Gate to Gate Flights More Efficient*, NASA Ames의 ATD-2 운영 시범 보고. https://www.nasa.gov/centers-and-facilities/ames/nasa-delivers-on-making-gate-to-gate-flights-more-efficient/ . 제어 방법과 편익 산정의 2020년 기술 원전: https://ntrs.nasa.gov/citations/20205003126 ; https://ntrs.nasa.gov/api/citations/20205005940/downloads/RTC_RMTC_User_Manual_2020_08_31.pdf .

[현장 실증 보고] Charlotte 시범에서 엔진을 켜고 활주로에 대기하는 시간을 일부 게이트 대기로 옮겼다. NASA는 4년간 참여 항공기 연료 100만 gallon 초과, 엔진 가동 약 250일 절감으로 집계했다. 별도 북부 Texas 2020-11~2021-09 시범에서 편익 산정 조건을 충족한 84편에 7천 gallon 초과 연료 절감, 24시간 지연 회피를 보고했다. 다양한 ATD-2 기법이 함께 포함되어 있으므로 전부 단일 gate-hold의 인과효과라고 주장하지 않는다. [정의] 예상 과잉 지상주행/활주로 대기가 목표치를 넘으면 일부 지연을 pushback 이전으로 옮기는 제어다.

[제안] 운송 의무의 사전 풀에 아직 물품이 있는 상태와 차량이 이미 상차·배차되어 묶인 상태를 구분한다. 다음 식은 항공 미터링에서 영감을 얻은 TAKT 예시이며 NASA 원전 식을 그대로 옮긴 것이 아니다.

$$
h_i(t)=[\widehat w_{dock,i}(t)-w_{dock,target}]_+,
\quad 0\le h_i\le [z_i(t)-m_i]_+.
$$

h_i는 후보 의무의 추가 보류(tick), w_dock은 예상 도크 대기, z_i는 부모 납기 여유, m_i는 불확실성 완충 시간. 시간창으로 운송을 늦추더라도 그 동안 차량이 실제 해방되고 대체 실행이 가능한지를 기록한다. 엔진을 끄는 항공기와 달리 트럭 임금·감가가 계속 발생하거나 게이트에서 물품이 공간을 막을 수 있다. 따라서 감소한 도크 대기만 보고 이득을 인정할 수 없다. 기존 장부를 사용하고 도크 대기 감소가 재고·상류 공간 대기·조립 정지로 이동했는지 평가한다. 항공 시범의 연료 절감률을 우리 트럭에 이식하지 않는다.

### 3.3 당일배송의 dynamic dispatch waves — 지금 보낼 것인가, 합적재를 기다릴 것인가

Leon Lan, Jasper M. H. van Doorn, Niels A. Wouda, Arpan Rijal, Sandjai Bhulai (2024), *An Iterative Sample Scenario Approach for the Dynamic Dispatch Waves Problem*, Transportation Science 58(4), 726–740. https://doi.org/10.1287/trsc.2023.0111 ; 원고 https://arxiv.org/abs/2308.14476 ; 코드 https://github.com/leonlan/dynamic-dispatch-waves .

[정의/모의실험] 요청은 순차 공개되고 정해진 시점에 이미 알려진 요청 중 지금 출발시킬 집합을 선택한다. 미래 수요를 샘플링한 경로 최적화 시나리오의 합의로 출발·보류·미결을 분류하고 반복한다. threshold형과 Hamming 거리형 ICD가 경쟁력 있는 결과를 보였다. 논문 §5는 8시간/8개 epoch, 36개 조건 조합, 3회 반복·회당 30시나리오·1epoch lookahead, 출발 threshold 0.4~0.7, 보류 threshold 0.2~0.5 탐색을 보고한다. 원전 목적은 모든 요청의 납기 제약을 만족하면서 이동비 최소화하는 것이다.

[제안] i를 이번 시점에 실행하도록 각 샘플 시나리오가 고르는 비율을 계산한다.

$$
\hat p_i=\frac{1}{M}\sum_{\omega=1}^M x_i^{(\omega)},\quad
x_i^{(\omega)}\in\{0,1\}.
$$

표본 합의형 허가의 간단한 버전: p_hat≥theta_go이면 허가 후보, p_hat≤theta_hold이고 여유시간·부품 하한 충족이면 보류 후보, 나머지는 기존 규칙 또는 다음 검토. theta_go>theta_hold. p_hat은 시나리오 합의이지 주문 성공 확률로 보정된 수치는 아니다. 예측기는 현재까지 공개된 데이터에서 생성한 독립 미래를 사용해야 하며, 시험 시드의 실제 미래 수요/고장 정보를 읽으면 안 된다. 기존 배차가 고르는 묶음을 후보로 사용하면 별도 VRP 최적화를 도입하지 않고도 일부 전용 가능하다. 완전 ICD는 배차·경로까지 최적화하므로 게이트 단독 비교와는 다른 팔이다. 29대 고정, 운전자 제약, 다단계 생산 BOM, soft tardiness 및 stock cost는 원전 조건과 다르다.

공개 저장소는 MIT, 2024-03-19 archive이며 README에 configs/data/ddwp/instances/experiments와 ORTEC 사례 파일을 명시한다. 예시 경로 instances/ortec/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt 및 configs/icd-double-threshold.toml; 실행 예와 5초 계산 epoch를 제공한다. URL https://github.com/leonlan/dynamic-dispatch-waves . 직접 실행/개별 파일 내용 검증은 not found. 재현을 시도할 때 입력·난수·코드 commit을 봉인한다.

### 3.4 경제학의 admission control과 다른 점: 주문 거절은 금지

Eungab Kim (2025; 온라인 2024), *Inventory rationing, admission control, and production capacity allocation in a make-to-stock/make-to-order manufacturing system*, International Transactions in Operational Research 32(3), 1593–1619. https://doi.org/10.1111/itor.13521 .

[모의실험/수치 예제, 초록 확인] MTS 재고 배분, MTO 주문 수락/거절, 생산 용량 배분을 MDP로 다루며 선형 임계값 휴리스틱의 평균 최적값 차이가 1.2% 이내라고 보고한다. 이 논문의 고객 주문 거절 가능성이 TAKT와 근본적으로 다르다. 정확한 비용 계수나 배치별 성능 표는 not found. 이 연구에서 가져올 것은 상태에 따른 용량·재고의 희소성 평가이며, 수익성이 낮은 주문을 없애는 권한은 가져오면 안 된다.

[유도] 외부 주문 수락 여부 y_j와 내부 허가 x_i(t)를 구분하면, 본 비교에서 y_j=1은 상수, x_i만 변수다. 미허가 x_i=0은 reject가 아니라 pending이다. 외부 수요를 바꾸거나 외부 고객을 거절하는 revenue management는 별도 모델이며 X012의 primary arm에서는 제외한다. 경제적 한계비용은 허가 후보 평가에 활용할 수 있지만 원래 총비용·수요 분모를 대체하지 않는다.

## 4. 제어이론·통계·기계학습의 전용: 신호, 지연, 안정성

### 4.1 단순 피드백을 먼저: 증가하는 backlog와 과잉 입구 사이

[제안/정의에서 유도] 다음은 §3.1 창고의 잔여 피킹량, §3.2의 예상 대기, §2.2의 적응형 시간창에서 합성한 이산 피드백 모델이다. 문헌의 원전 알고리즘이나 안정성 정리라고 주장하지 않는다. 근거: https://doi.org/10.1007/s00291-026-00880-z ; https://doi.org/10.1007/s10696-021-09440-9 ; https://ntrs.nasa.gov/citations/20205003126 .

자원 r에 대해 평가 주기 t→t+Δ 동안 새로 허가된 점유 추정량 A_r, 수행한 점유량 S_r, 추정 변화/계획 변경 E_r:

$$
W_r(t+\Delta)=W_r(t)+A_r(t,t+\Delta)-S_r(t,t+\Delta)+E_r(t,t+\Delta).
$$

단위 truck-tick 또는 machine-tick. E_r는 실제 수요가 아닌 작업량 추정의 변화로서 별도 원장에 둔다. 취소된 예약과 재배치 추정치 업데이트를 누락하지 않는다. 미허가 작업은 이 식의 W_r에 넣지 않되 별도 P_r로 집계한다. 고정 경로/정확한 소진 모형에서 E_r=0일 때 이 식은 단순 보존식이다.

자원 유효 용량 K_r(t,h), 현재 잔여 허가량 W_r, 허용 부하 비율 β_r. W_r/K_r는 무차원이며 서로 다른 자원 원시 시간을 합산하지 않는다. 제어 가능한 경우 한 가지 적응형 정책 예시:

$$
\beta_r(t+\Delta)=\mathrm{clip}_{[\beta_{\min},\beta_{\max}]}
\left(\beta_r(t)-k_b\,b_r(t)+k_s\,s_r(t)\right).
$$

b_r는 최근 Δ의 해당 자원 점유 중 blocking 비율, s_r는 실제 실행 가능한 후보가 pool에 있는데 허가 때문에 자원이 노는 시간 비율. k_b, k_s 무차원 이득. 순수한 자재 부족을 s_r로 잘못 센다면 부하를 더 넣어 악화할 수 있다. b_r가 증가하면 허가를 줄이는 후보, s_r가 증가하면 허가를 풀어주는 후보이다. 둘의 원인이 같은 시점에 공존하면 정책은 중립일 수도 있으므로 별도 하류 보호 규칙이 필요하다.

측정 잡음으로 인한 과도한 스위칭을 피하기 위해 지수평활 zbar_{t+1}=αz_t+(1−α)zbar_t, 0<α≤1 또는 서로 다른 열기/닫기 임계값, 최소 유지 시간을 시험한다. 파라미터는 pilot에서만 정한다. 30초 틱마다 조정이 최선이라는 근거는 not found. 게이트 갱신과 실제 효과가 주행·생산 시간만큼 지연되므로 높은 이득은 이론적으로도 위험할 수 있다는 가설을 폐루프 시계열로 확인한다. 전체 물류망에 대한 안정성 보증, 최적 이득, 임계값은 not found.

### 4.2 적응형 리드타임과 강화학습

Manuel Schneckenreither, Stefan Haeussler, Christoph Gerhold (2021), *Order release planning with predictive lead times: a machine learning approach*, IJPR 59(11), 3285–3303. https://doi.org/10.1080/00207543.2020.1859634 ; https://www.tandfonline.com/doi/pdf/10.1080/00207543.2020.1859634 . 기존 관측시간으로 고정 리드타임을 산정하는 대신 예측 리드타임을 사용하는 연구다. 이번에 원문 색인 초록을 확인했으며 세부 오류·효과 수치는 not found.

Schneckenreither, Haeussler, Juanjo Peiró (2022), *Average reward adjusted deep reinforcement learning for order release planning in manufacturing*, Knowledge-Based Systems 247, 108765. https://doi.org/10.1016/j.knosys.2022.108765 . [모의실험, 초록 확인] 다단계 다제품 flow shop에서 강화학습으로 리드타임을 동적으로 설정하고, 특히 고이용률에서 다른 비교 방법보다 유리한 결과를 보고한다. Elsevier 본문 접근 403; 정확한 개선폭·학습 코드 공개는 not found. 2026 Debold & Gönsch 연구의 PPO 역시 학습형 부하 설정을 제안하나 목적이 주로 처리량이고 고정 수요 집합의 창고 실험이다.

[제안] 학습형 게이트는 먼저 ETA/잔여 처리량 분위수 예측에 사용한다. 상태 입력은 관측 가능한 (자원별 잔여 시간, 직접 대기, 미허가 age, 도크 queue, 품종별 kit 위험, 차량 위치·잔여 법적 가용시간, 생산/고장 상태)만 허용한다. 행동은 β_T 및 β_P의 조정 또는 ready 작업 허가로 제한한다. 실제 배차와 운전 법규는 기존 엔진의 hard mask로 보존한다. 학습 시드를 평가 시드와 분리하고, 모델 예측값은 기록하며 분포 이동을 별도 평가한다.

[정의/제안] 유한 판의 학습 문제에서 기존 장부의 비용 증가량 ΔC_legacy를 주 보상으로 쓰되, 종단 미완료를 숨기지 않기 위해 명시적 보조 항을 둔 대안만 학습한다.

$$
J(\pi)=E_\pi\left[C_{\rm legacy}(H)+\lambda_B C_{\rm overdue,open}(H)\right],
\qquad
Q_{\rm fulfilled}(H)\ge Q_{\rm baseline}(H)-\epsilon .
$$

λ_B는 기존 장부 변경이 아닌 학습 목적에만 쓰는 대안 계수(예: 1인 별도 실험), Q는 외부 충족량, ε는 사전등록 비열등 마진이다. 기존 장부는 평가시에 별도로 원값을 보고한다. 모든 정책의 법규·물리 제약은 행동 feasible set에서 강제한다. 평균 보상 최적화의 결과를 유한 H 목적과 동일시하지 않는다. RL이 단순 fixed guard보다 유리한 29대 근거, 적합한 네트워크 구조와 학습량: not found. 예측 모델은 기준 고정 임계값의 개선이 검증된 뒤 비교한다.

### 4.3 상세 팹 모형의 대용 예측과 분포 보정

Patrick C. Deenen, Jeroen Middelhuis, Alp Akcay, Ivo J. B. F. Adan (2024; 온라인 2023), *Data-driven aggregate modeling of a semiconductor wafer fab to predict WIP levels and cycle time distributions*, Flexible Services and Manufacturing Journal 36, 567–596. https://doi.org/10.1007/s10696-023-09501-1 .

[현장 데이터 기반 모델 검증] Nexperia MES에서 얻은 약 8개월, 약 12,000 lot, 340개 제품 타입, lot당 평균 53회 작업영역 방문 자료에 대해 작업영역을 집약 대기행렬로 모델링했다. WIP 의존 effective processing time과 순서 추월 정보를 추정하고 실제 상태 snapshot으로 초기화하여 주기시간 분포 및 WIP 예측을 검증한다. 이 논문은 허가정책의 인과적 개선을 입증하는 연구가 아니다. 원시 MES의 공개 다운로드와 우리 물류의 계수는 not found.

[제안] 이 구조를 그대로 이식하기보다 차량 위치 그룹·목적지 도크별로 소요시간 분포를 실제 사건 로그에서 추정한다. 주문별 ETA 오차와 실제 허가→완료 리드타임, 하류 도착 예측 오차를 독립 holdout에서 검사한다. 예를 들어 예측 분위수 Qτ에 대한 관측 포함률

$$
\widehat{\mathrm{coverage}}_\tau=
\frac1n\sum_{i=1}^n\mathbf1\{L_i\le\widehat Q_{\tau,i}\}.
$$

L_i와 Q_hat 모두 tick. 기대 포함률 τ와 비교하되 완료된 관측만 남기면 미완료 장거리 작업이 제거된다. 따라서 종료 미완료의 right-censoring과 제한된 horizon을 명시하거나 동일 run-off 데이터에서 검증한다. 이 식은 분위수의 정의에서 도출한 검사이고 문헌의 보고 수치가 아니다. 초기 snapshot을 사용한 예측은 현재 save/restore 기능의 활용 방향이지만 정책이 갈라진 뒤 미래 상태를 공유한다고 가정하면 안 된다.

## 5. 원전 제어 규칙을 같은 단위로 이식하는 방법 — 보충 정의

다음은 일반 조사 원전 수식을 다시 길게 설명하는 대신, 인접 분야가 요구한 차이를 중심으로 한 구현 계약이다. 원전 참조: Oliver Rose (1999), WSC, https://www.informs-sim.org/wsc99papers/123.PDF ; Glassey & Resende (1988), IEEE Transactions on Semiconductor Manufacturing 1(1), 36–46, https://www.resende.info/mauricio/doc/sa-ieee.pdf ; Thürer, Stevenson, Silva, Land, Fredendall (2012), Production and Operations Management 21(5), 939–953, https://doi.org/10.1111/j.1937-5956.2011.01307.x ; Neuner, Haeussler, Ilmer (2020), WSC, https://informs-sim.org/wsc20papers/189.pdf . 원전 설명 및 경계 차이 상세는 기존 X012 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md .

### 5.1 상태와 수요 보존

| 항목 | 조작적 정의(본 실험) |
|---|---|
| 외부 demand release a_j | 외생 주문 공개 시각. ID, q_j, d_j, BOM/품종 고정 |
| 사전 풀 P | 외부 수요를 만족시키기 위해 이미 생성되었으나 미허가인 내부 의무; 선행자재 미준비와 준비된 보류를 분리 |
| 내부 authorization u_i | 준비된 의무를 실행 후보로 넣는 사건. 생성 e_i 및 실제 시작 s_i와 별도 |
| 운송 잔여 부하 W_T | 허가 후 남은 차량 점유량 추정, truck-tick. 공차 재배치·상하차·주행·차량 점유 대기, 공유 순회 구간 중복 제거 |
| 생산 잔여 부하 W_P,g | 설비군 g의 허가 후 잔여 점유량, machine-tick |
| 하류 관측 WIP | 실제 가용 재고, 예약, 이미 이동 중인 수량 및 ETA, 생산 진행량, kit 준비량. 미래 예측과 실측 분리 |
| 외부 backlog B | 공개 후 미충족 주문 수·수량, 미허가 내부 의무를 가진 외부 주문도 포함 |

동일한 초기 주문 집합을 두 팔에 넣고 누적 수량 D(t)=Σ_{a_j≤t}q_j (초기 포함, 한 번만 계수), y_j(t)는 외부 수요의 충족 수량으로 두면 B_q(t)=D(t)−Σ_j y_j(t)이다. 풀 이동은 D와 B의 차를 줄이지 않는다. 생산된 중간 부품이나 도착한 트럭을 최종 주문 충족으로 오인하지 않는다. 이 계약은 §2.1 2025의 계층화와 §3.4의 주문 거절 차이를 반영한 TAKT 정의다.

### 5.2 세 종류의 허가 규칙 및 별개 한도

자원 r∈{T,P_1,...,P_G}. T는 전체 공유 차량군, P_g는 생산 설비군. i는 현재 후보 의무 또는 모형에서 정한 경로 예약 단위. 물류는 순회 공유를 계산하고 생산은 BOM의 선행자원과 설비 적합성을 검사한다.

**CONLOAD 참조 팔**: b_ir는 i의 전체 경로에서 자원 r이 필요로 하는 점유량, Fbar_h는 제품군 h의 평균 허가→전체 완료 시간. L_r=Σ_{i∈active} b_ir/Fbar_h(i). 원전과 같이 i 전체 완료까지 기여량을 유지. 신규 후보를 넣어 L_r+b_ir/Fbar≤θ_r일 때 허가하는 prospective 버전을 지정한다. 원전 Rose는 엄격 부등호를 사용하는 예가 있고 WSC 구현은 임계 트리거와 차이가 있으므로 정확히 원전을 재현하는 별도 시험에서는 그 판의 규약을 따른다. 차원: b는 resource-tick, Fbar는 tick, L과 θ는 자원 대수에 대응하는 무차원량. θ_T와 θ_P,g를 분리하고 29대 명목 수를 항상 유효 용량으로 보지 않는다. 29대 법정/물리 가용에 따라 추정 K_T를 산출한다. 평균 Fbar는 pilot의 같은 생애 경계에서 측정해 고정한다.

**COLA / LUMS-COR 참조 팔**: 고정 선형 경로의 k번째 공정 점유량 p_ik를 경로 순번 k로 나눠 해당 자원에 가산하고 공정 완료 시 같은 기여량을 제거한다.

$$
L_r^{COR}(t)=\sum_{i\in A(t)}\sum_{k:r_{ik}=r,\ k\ {\rm unfinished}}p_{ik}/k,
\quad
L_r^{COR}+\Delta L_r^{COR}(i)\le N_r.
$$

모든 관련 자원에서 각각 검사. 일정 주기에 풀 후보를 정해진 순서로 평가하며, 직접 부하가 비면 시작 자원에 해당하는 작업을 꺼내는 연속 예외를 둔다. 공유 순회·병렬 BOM의 DAG에는 원전의 선형 순번이 유일하지 않다. 기존 보고서의 DAG 보정은 별도 가설이며 p/k를 기계적으로 적용하지 않는다. 예컨대 동일 필수 부품 두 갈래 중 하나가 아직 허가되지 않은 상황은 단순 k로 모델링할 수 없다.

**잔여 부하 팔(인접 분야의 핵심 추가)**:

$$
W_T(t)=\widehat W_T(A_T,t),\quad W_{P,g}(t)=\sum_{i\in A_P}\hat p_{ig}^{rem}(t),
$$

$$
W_r(t)+\Delta W_r(i\mid A_r,t)\le\beta_r K_r(t,h_r)
\quad\text{for every relevant }r .
$$

K_r는 미래 h_r틱의 법적·물리적 총 가용 resource-tick 추정(이미 허가된 작업량을 다시 차감하지 않음), β_r 무차원. 운송 증가분은 후보를 합친 순회 재평가 차이이다. 고정 시간 추정이 음의 증가분을 허용할 경우 순회 공유와 추정오차를 별도로 검사한다. 법정 휴식은 처리량에서 제외하거나 점유 시간에 포함하는 규약 중 하나를 정하여 이중 차감하지 않는다. hard legal/physical check는 별개다. 창고의 pick limit처럼 잔여 시간이 소진되는 사건에서 갱신하고 실제 물리 제한을 동시에 유지한다. https://doi.org/10.1007/s00291-026-00880-z .

### 5.3 Starvation Avoidance를 차량과 조립으로 분리

원전 SA는 병목까지의 리드타임 내 도달 가능 부하를 virtual inventory로 보고 기아를 방지한다. 고정 병목에 도달할 예상시간≤h인 미완료 단계의 기대 병목 처리량을 V_B라 두고 V_B가 리드타임 기반 하한 아래일 때 새 lot을 허가하는 구조다. 원전의 위치 집합 정의, 고장 보정, alpha는 https://www.resende.info/mauricio/doc/sa-ieee.pdf 및 기존 X012 §2.4를 따른다.

[제안] 차량 기아와 생산 기아는 별개다. D^ready_T가 0이고 합법적으로 실행할 수 있는 미허가 운송이 있으며 유효 차량이 놀고 있다면 direct-SA를 발동한다. 조립 p의 예측 kit 준비량 Khat_p(t+τ)가 예측 가동 배치 수 아래이면 안전한 최소 후보 묶음을 고른다. 시간 창 τ는 실제 부품 리드타임 분포에서 선택하며 미래 실제 난수를 사용하지 않는다. 구체적 형태:

$$
\widehat K_p(t+\tau)<\widehat B_p^{needed}(t,t+\tau)
\ \land\
\exists S\subseteq P_{\rm ready}: \widehat K_p(t+\tau\mid S)>\widehat K_p(t+\tau\mid\varnothing).
$$

그때만 가능한 최소 S의 허가를 검토한다. 예측 K에는 중복 예약 제거·ETA 도착 확률·다른 이미 확정된 소모가 반영되어야 한다. 예외가 workload soft norm을 넘길 수 있으나 도크의 실제 수용량·적재·운전자 휴식·선행 조건을 넘겨서는 안 된다. 여러 차량의 공차 이동으로 인해 실제 장기 부족이 생기는지 관측하고, 단순히 모든 기아를 허가 예외로 풀어 gate가 무력화되지 않았는지 검사한다.

## 6. 팹 자료와 공개 재현: 기존 자료 외에 얻은 것

### 6.1 시드 원문과 이웃의 결과를 같이 놓으면

Neuner, Haeussler & Ilmer (2020), *Periodic workload control: a viable alternative for semiconductor manufacturing*, WSC, Table 4. https://informs-sim.org/wsc20papers/189.pdf . 아래는 차이를 설명하기 위한 최소 발췌로 기존 보고서의 재서술이 아니다.

| loose due-date slack 모의실험 | 총비용($) | backorder 비용($) | 설명 |
|---|---:|---:|---|
| COLA tight 1900, 8640 | 125,459.84 | 6,870.62 | 총비용 최저 |
| SA 3 | 163,157.59 | 3,140.52 | SA 최저 총비용 |
| ConLOAD 2.3 | 169,031.08 | 1,137.69 | ConLOAD 최저 총비용 |

원문은 WIP, 완제품 재고, backorder 비용의 합을 비교하며 warm-up 800 period, 관측 1,000 period. 실험 탐색에는 SA α=2.5~4.5, ConLOAD 2.0~2.4, COLA norm 1900~2100 및 time limit 8640~12960이 있다(해당 Table 4 범위). COLA의 비용 우위는 backorder까지 항상 감소했다는 뜻이 아니다. TAKT와 같은 차량·정지·완료시 지각 장부가 아니다.

Neuner & Haeussler (2021), *Rule based workload control in semiconductor manufacturing revisited*, IJPR 59(19), 5972–5991. https://doi.org/10.1080/00207543.2020.1797208 . 이 논문은 재진입·고장·배치의 팹 구조를 포함하되 시드 원문의 직접 페이지 403으로 전체 수치 재검증은 not found. 기존 보고서의 수치를 이번 조사에서 독립 확인한 것으로 주장하지 않는다.

새 문헌 §1.1의 차량 제약 반례, §3.1의 실제 창고 신호 변경 관측을 결합하면, 단순 규칙의 이득과 실패의 양쪽 경로가 모두 충분히 그럴듯하다. 팹의 높은 설비가동률과 차량의 높은 이용률은 동일 병목을 뜻하지 않는다. 고정 경로/병렬 설비의 보정값을 위치 이동/공차/도크/법적 운전시간이 있는 자원에 그대로 이식할 근거는 not found.

### 6.2 공개 자료 목록 — 추가 발굴과 기존 자료의 역할

| 자료, 저자/연도/venue | 직접 확인한 것 | 적용/한계 |
|---|---|---|
| SMT2020, 기존 일반 조사 | 기존 보고서가 PySCFabSim 공개 입력 order.txt, WIP.txt, route_3.txt, fromto.txt, tool.txt.1l, downcal.txt 등 명시 | 팹 release 알고리즘 검증의 기존 참조, 이번에 파일 재실행 안 함. https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_HVLM ; https://doi.org/10.1109/TSM.2020.3001933 |
| SMAT2022, 기존 일반 조사 | 기존 보고서의 AMHS 포함 자료 | 이동 자원 유사성을 보는 기존 후보. https://github.com/kwoo-lee/SMAT2022 ; https://informs-sim.org/wsc22papers/339.pdf |
| Pendyala, Sarjoughian, Potineni, Yellig (2024), arXiv preprint | Intel 모형 기반 DEVS-Suite 8단계 MiniFab, 372 모의실험 시나리오(원전 Table 1), wafer 생성/수리 방식 변화 | 시계열 예측·간이 모델 자료. 원고가 가리키는 GitHub는 직접 조회 404, 실제 파일명/다운로드/실행 not found. 정식 NeurIPS 채택 여부 not found. https://arxiv.org/abs/2408.09307 ; https://github.com/comses/SCFM |
| Haeussler, Neuner, Thürer (2023), FSMJ | Adaptive WLC 결과 데이터 v2 등록 페이지, CC BY-NC 3.0 | 시간창 비교의 통계 검증. 개별 파일 목록 not found, 실행코드는 저자 요청. https://data.mendeley.com/datasets/4n83dt4tzm/2 ; https://doi.org/10.1007/s10696-021-09440-9 |
| Lan et al. (2024), Transportation Science | 공개 MIT 코드 및 instances, configs, README의 ORTEC 사례·실행 예 | 허가/보류·합적재 비교용, 생산 BOM/법규는 따로 이식. https://github.com/leonlan/dynamic-dispatch-waves ; https://arxiv.org/abs/2308.14476 |
| Deenen et al. (2024), FSMJ | 실제 팹 상태 예측 방법 및 평가 | 원시 MES 공개 파일 not found; 예측 방법 참고. https://doi.org/10.1007/s10696-023-09501-1 |
| Debold & Gönsch (2026), OR Spectrum | 창고 모형·실제 데이터 평가의 식/조건/결과 | 원시 현장 데이터 및 전체 실행코드 not found. https://doi.org/10.1007/s00291-026-00880-z |

기존 일반 조사에 없는 공개 완전 wafer-fab 모델+CONLOAD/SA/LUMS-COR 코드+동일 원전 실험 입력 전체를 묶어 즉시 재현할 수 있는 신규 패키지는 not found. 위 자료의 공개 시계열이나 경로 인스턴스를 완전 팹 투입제어 benchmark로 주장하지 않는다.

## 7. 29대 반증 실험 — 이웃 연구 때문에 달라지는 비교

### 7.1 실험 팔, 외부 수요와 순위 규칙 고정

모든 팔에서 29대 소유, 원래 지도, 재고 초기화, 외부 주문 ID/a_j/q_j/d_j, BOM, 기존 dispatch·복귀 선택·생산 순서·법규·장부를 동일하게 고정한다. 아래의 규칙 이외의 변경은 금지. P, T gate의 무한 버전과 현재 정책은 이벤트·장부·물리 상태 해시가 같아야 한다.

| 팔 | 내부 허가 차이 | 검증 가설 |
|---|---|---|
| A | 즉시 허가, 현재 배차/생산 | 비교 기준 |
| A0 | 풀 계측, N_T=N_P=∞, 예외 비활성 | 계측 때문에 물리가 바뀌지 않는가 |
| B | 운송만 잔여 workload 상한 | 도크 점유/차량 작업 과부하 완화 |
| C | 운송+생산 잔여 상한, 예외 없음 | 이중 gate의 순수 기아 효과 |
| D | C+최소 하류 kit-SA 및 차량 direct-SA | 출력 저하를 막는가 |
| E | 직접부하 기반 gateway 제어+공유 차량 원자 예산 | 복잡한 경로 보정 없이 효과가 있는가 |
| F | 원전 CONLOAD와 COLA 각각의 참조 팔 | 잔여량 방식이 고정 기여량 방식보다 나은가 |
| G | D+관측 blocking/기아 기반 적응형 β 또는 시간창 | 고정 norm이 특정 stress에서만 맞는가 |
| H (추후) | D+샘플 합의형 허가, 동일 배차 | 미래 합적재 가능성을 평가할 가치가 있는가 |

[제안] F는 서로 다른 두 팔로 분리한다. G의 피드백과 time limit 역시 따로 비교한다. H가 경로까지 최적화하면 H'라는 명시적 대안이다. D를 G/H보다 우선한다. 원전과 동일한 파라미터라 주장하지 않는다. 근거: https://doi.org/10.1007/s12063-021-00229-5 ; https://doi.org/10.1080/00207543.2020.1857451 ; https://doi.org/10.1007/s10696-024-09532-2 ; https://doi.org/10.1007/s00291-026-00880-z ; https://doi.org/10.1287/trsc.2023.0111 .

### 7.2 스트레스 층: 차량 수가 같아도 부하 방향성과 충격 종류가 다르다

기존 일반 조사 §5.2의 S0/S1/S2/S3를 유지하되 단순 총강도 이외에 충격 종류를 별도 기록한다. 정확한 원래 29대 스트레스 입력 파라미터 및 기존 WLC 실험 결과 not found. 아래는 사전등록할 제안이지 측정값이 아니다.

| stress | 고정 외부 수요, 29대 | 별도 진단 |
|---|---|---|
| S0 | 기존 기준판 | 자연 발생 기아/도크 혼잡 |
| S1 | 운송 소요시간 또는 유효 가용시간의 낮은 충격 | 이동 병목과 허가 후 선택지 감소 |
| S2 | 중간 강도 충격, 특히 기존 도크 처리 저하 | blocking 완화 여부 |
| S3 | 강한 동시 운송/도크 충격 | 불가능한 처리 요구가 backlog로 드러나는가 |

같은 총 유효 부하 비율이어도 S1형 차량 이동 병목과 S2형 도크 공간 병목의 결과가 다를 수 있다는 가설을 시험한다. 가능하면 총 가용량 감소가 비슷한 두 별도 stress 팔을 만들되, 실제 엔진이 허용하는 shock만 사용한다. 정책 간에는 동일 exogenous shock tape. 각 층에 같은 외부 수요가 입력되며 stress 층끼리 수요 강도를 바꾸는 것은 별도의 demand-stress 실험이다. 0/10/20/30% 가용 감소는 기존 일반 보고서에서 제안한 예시일 뿐 측정이나 확정값이 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md ; 층 구분의 학술 근거 https://doi.org/10.1007/s12063-021-00229-5 .

[제안] θ/β의 pilot 후보는 일반 보고서의 격자를 재사용할 수 있으나, 추가로 정책에 의해 선택된 작업이 아닌 외생적으로 발생한 운송 의무의 offered workload를 추정한다. ρ_T=W_offered/K_T, ρ_P,g=W_offered,P,g/K_P,g. 1 초과는 추정 시간창의 공급 대비 요구 과다라는 뜻이며, 수요를 숨겨 부하를 낮추지 않는다. 전 구간 합산만 하지 말고 이동·도크·생산의 시간대별 병목을 구분한다.

### 7.3 검증할 추가 지표 및 반증 서명

기존 장부를 그대로 유지한다. H는 원래 종료틱 규약. C_j는 외부 주문 완료틱이며 미완료=∞, q_j는 전체 주문량, r_j는 cost/(unit·tick), d_j 납기. legacy 지각은 완료 사건에서만 r_j q_j[C_j−d_j]_+를 부과. 검열을 드러내는 보조 장부:

$$
C_{\rm open}(H)=\sum_{a_j\le H,\ C_j>H} r_jq_j[H-d_j]_+,
\qquad C_{\rm accrued}=C_{\rm legacy}+C_{\rm open}.
$$

이는 주어진 비용 정의에서 도출한 이미 발생한 연체의 하한이고 미래 완전 지각비가 아니다. 원래 장부 교체 아님. 기존 OTIF는 due cohort 전체에 대해 Σ1{C_j≤d_j}/N_due이며 미허가 주문도 분모에 남는다. backlog의 유한 구간 면적은 주문 단위로 Σ_{t=0}^{H−1}B_N(t)=Σ_j[min(C_j,H)−max(a_j,0)]_+ (틱의 도착/완료 경계 일치 가정). 원래 수요와 완료량으로 재계산하여 풀/현장 분류가 성능을 바꿔 보이는 일을 막는다. 근거: 내부 장부 정의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 총 체류와 현장 체류 구분을 통한 반례 https://doi.org/10.1007/s12063-021-00229-5 .

| 서명 | 측정(짝 차이) | 판정 |
|---|---|---|
| 사전 대기로 이동 | SFTT 감소, TTT/전체 backlog 면적 증가 | 진짜 리드타임 개선 주장을 반증 |
| 종료 미완료 숨김 | legacy 감소, accrued 이득 소멸 | 비용 절감 주장을 기각/불확실하면 보류 |
| 차량 선택지 소실 | 합법 idle 차량+ready 미허가 의무 동시 존재; 합적재 가능 건 감소 | guard가 너무 타이트한지 검토 |
| 상류/조립 기아 | 재료 또는 kit 부족으로 정지, 또는 guard-only idle 증가; 외부 충족량 감소 | 출력 감소를 일으킨 guard 탈락 |
| 물리 blocking 완화 | 동일 출력/납기에서 차량 점유 도크시간·비용 감소 | 메커니즘 지지 |
| 특정 경로·품종 희생 | 긴 경로/큰 주문/필수 부품의 pool age 및 지각 꼬리 증가 | 평균만의 개선은 불충분 |
| 예외 남용 | 예외 허가 비중, 한도 초과량/시간이 과다; A와 행동 동일 | 실제 gate 효과 없음 |
| 진동 | β 및 허가율·직접 부하의 시계열이 반복 과잉/기아 | 피드백 이득/갱신주기 재설계 |
| 위법/교착 | 새 법규 위반, 새로운 blocked work order 또는 토큰 순환 대기 | 즉시 기각 |

법적 운전/휴식 조건은 기존 모델대로 유지한다. 새 판정 마진을 임의로 넣지 않는다. 기존 상대 비용/정시율 마진 정확한 값: not found. 엄격한 출력 감소 반증은 명확히 gate에 기인한 실제 완성 생산량/외부 충족량 감소 시 탈락. 통계적으로 효과가 불확실하면 우수하다고 채택하지 않는다. 상류 완성 수와 최종 외부 충족량을 둘 다 보고한다.

### 7.4 짝 통계 및 튜닝 과적합 방지

짝 단위 차이 D_s=X_gate,s−X_A,s, 평균 및 95% t구간(독립 seed 쌍 및 근사 적절성 조건):

$$
\bar D=\frac1n\sum_s D_s,\quad
CI_{95}=\bar D\pm t_{n-1,0.975}s_D/\sqrt n .
$$

불확실성은 seed pair를 단위로 산정하며 주문/틱을 독립 반복으로 세지 않는다. 상대비용은 원래 계약 정의대로 계산하고 OTIF는 %p. 근거: Ehrlichman & Henderson (2008), WSC, https://informs-sim.org/wsc08papers/027.pdf . 동적 정책을 비교할 때 공통 seed 숫자만으로 동일 외생 사건을 보장하지 못하므로 외부 수요 및 자원별 충격을 고정 테이프 또는 사건 ID 기반 난수로 봉인한다. 정책이 미래 실제 외생 난수에 접근할 수 없게 한다.

주요 비교는 D−A, S0 및 사전등록한 가장 중요한 stress 층. 나머지는 메커니즘 비교이며 다중 선택의 불확실성을 기록한다. pilot과 최종 평가를 분리하고 고정 norm, direct norm, 적응 norm을 같은 계산 예산/관측 범위로 검증한다. 기존 15짝은 연결성을 위한 pilot으로 이용 가능하지만 정확한 필요한 최종 시드 수는 분산과 마진에 의존하여 not found. 실제 효과표에는 아무 숫자도 만들어 넣지 않는다.

| 29대 층 | A 즉시허가 vs B 운송 gate | A vs D 이중+SA | A vs E 직접 gate | A vs G 적응 gate |
|---|---|---|---|---|
| S0 | not found | not found | not found | not found |
| S1 | not found | not found | not found | not found |
| S2 | not found | not found | not found | not found |
| S3 | not found | not found | not found | not found |

위 모든 셀은 미실행. 요구되는 출력: n, paired seed/tape hashes, legacy 및 accrued 비용, 원래 OTIF, 외부 충족량, 전체/연체 backlog, SFTT/TTT, 도크 점유 대기, guard-only idle, legal/blocked, CI, 판정 사유. 이 보고서의 구현·실행은 없었다.

## 8. 종합 판정 및 한계

이웃 분야를 통해 달라지는 점은 단순히 반도체 투입제어의 가능성을 긍정하는 것이 아니라 **언제 투입제어를 하지 말아야 하는지를 명시하는 것**이다. 직접적인 자재운반 제약 연구는 순수 job shop에서의 성능 저하를 보고했고, 조립 연구는 임계 부품과 시간 조정을 강조하며, 창고 현장 연구는 개수 대신 잔여 작업량 갱신의 가치를 보여준다. 공항 미터링은 대기를 비용이 낮은 공간으로 옮길 가능성을 보여주지만, 경제적 이득은 실제 자원 해방 여부에 달려 있다. 출처: https://doi.org/10.1007/s12063-021-00229-5 ; https://doi.org/10.1007/s10696-022-09454-x ; https://doi.org/10.1007/s00291-026-00880-z ; https://ntrs.nasa.gov/citations/20205003126 .

[제안] 첫 구현은 A0→B→C→D→E 순으로 진행한다. 하나의 공장에 대한 국소 개선을 전체 네트워크 개선이라고 판정하지 않는다. 29대 고정 상태에서 높은 차량 부하와 도크 충격을 분리해 상반 결과를 찾아낸다. D가 비용·전체 지각·출력·법규 조건을 통과한 뒤만 G/H를 비교하고 Leipzig 통과 후 동일 튜닝 생성 규칙을 다른 판에서 독립 확인한다.

조사 한계 및 자체 결정:
- 기존 문서를 읽고 출처 중복을 줄였다. seed 2021 IJPR은 403, 여러 PDF screenshot은 cache miss였다. WSC 2020과 차량 제약 저자 원고는 원문 텍스트·표 확인. 2026 OR Spectrum은 검색 색인된 출판사 원문 식·방법·결론 및 SSRN 확인, 직접 열기는 실패. Liu 조립 연구의 출판본 PDF 및 Elsevier ML 전문은 직접 접근 실패. 확인된 초록·서지와 확인된 표를 구분했다.
- 원시 실제 BMW/Škoda/Toyota/Hyundai 공급망의 WLC 실증, 29대 최적 한도, 실제 29대 스트레스 조건별 gate 효과, 고장/도크·장거리 조합의 정확한 파라미터: not found. 문헌 결과는 TAKT 결과가 아니다.
- 공개 추가 벤치마크 파일 중 SCFM 실제 저장소 직접 조회 404; Mendeley 개별 파일과 실험 코드, 논문의 실제 현장 데이터 공개: not found. 공개 코드/모델을 실행하지 않았다.
- 직접/간접 부하 분리, 도크 보류, kit 최소 묶음, 적응형 β, 피드백 이득, sample consensus 및 추가 실험 팔은 본 보고서에서 결정한 시험 설계이며 논문의 원래 정책이 아니다. 원 장부/외부 수요/법규를 변경하지 않고 비교할 것을 전제로 한다.

최종 판정: **가설 연구 채택, 운영 정책 채택 보류.** 이식 근거는 충분하지만 실패 조건도 구체적이다. 대기열을 눈에 안 보이는 위치로 이동시키는 정책은 채택하지 않는다.

## 9. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 바꾸는 점 | 근거 |
|---|---|
| 순수 이동 병목에서 WLC 역효과를 주 가설과 동등하게 시험 | https://doi.org/10.1007/s12063-021-00229-5 ; https://eprints.lancs.ac.uk/id/eprint/161276/1/PURE_Thurer_and_Stevenson_OMR_2021.pdf |
| 직접부하만 보는 간단한 팔, 긴 작업·oversize의 꼬리 지각 검사 | https://doi.org/10.1080/00207543.2020.1857451 |
| 생성·투입·실행 허가 분리, 차량·도크·생산의 독립 토큰 | https://doi.org/10.1007/s10696-024-09532-2 ; https://ideas.repec.org/a/taf/tprsxx/v59y2021i8p2558-2569.html |
| 개수보다 잔여 작업량을 사건마다 갱신, 출력과 함께 평가 | https://doi.org/10.1007/s00291-026-00880-z |
| 임계 부품과 조립 kit 동기화, 단일 배송 override 반증 | https://doi.org/10.1007/s10696-022-09454-x |
| 도크 대기 대신 자원 해방되는 사전 풀; 비용 이동 계측 | https://ntrs.nasa.gov/citations/20205003126 ; https://www.nasa.gov/centers-and-facilities/ames/nasa-delivers-on-making-gate-to-gate-flights-more-efficient/ |
| 시나리오 합의형 보류와 독립 시간창; 경로 변경은 별도 대안 | https://doi.org/10.1287/trsc.2023.0111 ; https://github.com/leonlan/dynamic-dispatch-waves ; https://doi.org/10.1007/s10696-021-09440-9 |
| RL은 뒤 단계, 실제 미래 난수 없이 리드타임과 상태 예측 검증 | https://doi.org/10.1016/j.knosys.2022.108765 ; https://doi.org/10.1007/s10696-023-09501-1 |
| 주문 거절 금지, 미허가 포함 전체 백로그·원래 납기 유지 | https://doi.org/10.1111/itor.13521 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 팹 공개 모델과 배송 인스턴스는 분리 검증, 29대 결과는 실제 짝실험만 인정 | https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets ; https://github.com/kwoo-lee/SMAT2022 ; https://arxiv.org/abs/2408.09307 ; https://informs-sim.org/wsc08papers/027.pdf |
