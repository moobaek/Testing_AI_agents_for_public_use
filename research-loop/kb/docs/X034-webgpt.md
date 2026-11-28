---
id: X034-webgpt
question_id: X034
domain: factory-sim
source: webgpt
title: 재진입 팹의 공정 대기시간 제한
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #11 — 단순 생산량 최적화가 공정 사이 허용 대기시간 위반으로 수율을 떨어뜨리는 상황을 모델링해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X034 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X034 연구 보고서 — 반도체 팹 공정 간 최대 대기시간(CQT), 보류·재작업·폐기 및 투입 제어

조사 기준일: 2026-11-28. 일반 웹 검색, 공개 논문 본문·저자 소속기관 자료·MES 공급사 기술 문서·공개 GitHub 소스 및 경로 데이터 직접 확인. Deep Research 미사용.

## 0. 결론과 근거의 등급

**권고: 최대 공정 간 대기시간은 설비의 평균 대기시간이나 납기 페널티가 아니라 로트별로 작동하는 품질 제약으로 구현한다. 위반 시 별도의 품질 처분 상태를 발생시키고, 재작업은 실제 공정 경로와 설비 부하로 복귀시키며, 폐기는 양품 산출량에서 제외한다. 투입 제어는 CQT 시작 전 안전 영역에서 하고, 터널 내부에서는 잔여 시간과 다음 설비들의 공유 용량을 고려하여 우선순위를 결정한다.**

- **확립된 모델링 개념:** 공정 완료에서 후속 공정 시작까지 허용시간을 설정하고, 여러 단계에 걸친 제약을 표현하며, 위반 시 품질 저하·재작업·폐기 가능성을 고려한다. 근거: Klemmt & Mönch (2012), Kopp et al. (2020), Lima et al. (2020 online), https://informs-sim.org/wsc12papers/includes/files/inv171.pdf ; https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf ; https://doi.org/10.1080/00207543.2020.1711984
- **실무 관행을 뒷받침하는 자료:** 제조실행시스템(MES)의 경고·초과 시점별 규칙, hold/rework 처분, 입구에서의 로트 방출 통제. 공급사 문서는 기능·관행 근거이지 특정 공장의 자격 승인된 공정 사양이 아니다. https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf ; https://www.inficon.com/en/news/managing-time-constraints-between-process-steps-in-wafer-fabs
- **조건부 연구 결과:** CQT 우선 디스패칭과 입구 투입 제한은 특정 모의 팹에서 위반을 줄일 수 있다. 처리량·사이클타임과의 교환관계, 제품 믹스 변경 시 성능 저하, 경제적 이득의 지속성은 별도 검증 사항이다. https://doi.org/10.1109/WSC48552.2020.9383889 ; https://www.informs-sim.org/wsc22papers/333.pdf
- **우리 프로젝트의 설계 제안:** 아래 상태기계, 장부, 확률 임계값, 교차 검증 및 기각 계약은 위 문헌을 바탕으로 이 보고서가 제안하는 규격이다. 아직 구현 또는 채택된 사실이 아니다.
- **not found:** TAKT 12단계 라인의 각 제품/레시피별 승인된 양산 Q-time 사양, hold 해제 권한별 실제 정책, 재작업 성공확률·횟수 상한·실제 폐기 원가, 공개 원시 MES의 로트별 제약과 위반 후 처분을 모두 포함한 데이터. 연구용 설정을 양산 사양으로 대체하지 않는다.

범위: 웨이퍼 전공정 중심의 CQT/Time Link/Time Constraint Tunnel(TCT) 관리. 후공정에도 일반 상태기계를 적용할 수 있으나 실제 허용시간은 개별 검증해야 한다. 이 보고서는 사용자가 제공한 TAKT/AMS 내부 상황(12단계, 62개 고정 시점, 81개 채점 가능 사건, 59/65→14/71→8/71→7/71→0/81, 79초 평가/120초 예산, 실제 설비 유지보수 5/5, top1 설비 일치 16/92)을 설계 입력으로 사용한다. 이 수치들은 외부 연구 결과가 아니며 별도의 공개 URL은 not found. 본 조사에서 TAKT를 실행하거나 실제 holdout 정책 실험을 완료한 것은 아니다.

## 1. 공정 경로와 로트별 시계

### 1.1 재진입(reentrant) 경로

반도체 팹에서는 동일 설비군을 여러 번 방문하고, 서로 다른 제품의 로트들이 같은 설비를 공유한다. 배치 공정, 자격 제한, 셋업과 고장도 존재한다. Klemmt & Mönch (2012), Winter Simulation Conference (WSC), pp. 2173–2183 전후, §2; https://informs-sim.org/wsc12papers/includes/files/inv171.pdf . Kopp, Hassoun, Kalir & Mönch (2020), IEEE Transactions on Semiconductor Manufacturing 33(4), 522–531, https://doi.org/10.1109/TSM.2020.3001933 .

**제안:** 로트 경로를 설비군 목록이 아닌 순서가 있는 방문 객체로 구성한다. 같은 Clean 장비를 1차·2차 방문했을 때 다른 operation_visit_id를 갖는다. 재작업으로 이전 방문을 되풀이할 때는 attempt_id를 추가한다. route_id와 route_version, product_id 및 recipe_revision을 고정하며, 방문의 설비군 및 자격 조건은 별도 필드로 둔다. 로트가 분할되면 계보와 활성 제약을 상속하고, 합쳐지는 경우는 동일 레시피에서 허용된 절차만 적용한다. 서로 다른 마감은 단순 평균하지 않는다.

예시(가상의 공정 구성): Clean#1 → Coat#1 → Exposure#1 → PEB#1 → Develop#1 → Etch#1 → Metrology#1 → Clean#2 → Coat#2 → … . 이는 사용자 12단계 게임을 실제 팹의 모든 단계를 이미 구현했다고 해석한 것이 아니다. 화면의 12개 구역과 내부 방문/하위 단계는 분리한다. PEB(노광 후 베이크)가 별도 화면에 없더라도 노광과 현상 사이의 하위 이벤트로 둘 수 있다. 노광 후 지연이 화학증폭 레지스트의 결과에 영향을 준다는 실험: Dean et al. (1997), Journal of Photopolymer Science and Technology 10(3), 425–443, https://doi.org/10.2494/photopolymer.10.425 ; Hwang & Jung (2000), Journal of Polymer Science Part B: Polymer Physics 38(1), 148–153, https://onlinelibrary.wiley.com/doi/abs/10.1002/%28SICI%291099-0488%2820000101%2938%3A1%3C148%3A%3AAID-POLB18%3E3.0.CO%3B2-U .

### 1.2 제약의 기준 이벤트와 활성 시계

가장 일반적인 본 보고서의 기본값은 선행 방문의 실제 공정 완료 → 후속 방문의 실제 공정 시작이다. 그러나 Klemmt & Mönch의 스케줄링 수식은 시작→시작 최대 지연으로 정식화하고, MES 문서도 시작/종료 이벤트 선택의 필요성을 보여 준다. 따라서 start/start, end/start, end/end, start/end를 구분해 설정해야 한다. 출처: https://informs-sim.org/wsc12papers/includes/files/inv171.pdf ; https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf (p.15, Fig.11은 lithography track-out→etching track-in).

제안하는 데이터 규격:

| 객체 | 주요 필드 | 의미/단위 |
|---|---|---|
| Lot | lot_id, parent_lot_id, wafer_count, product_id, route_version, visit_id, attempt_id | 로트 계보, 재진입 및 재작업 구분 |
| TimeLinkSpec | link_id, start_visit, start_event, end_visit, end_event, max_s, warning_s, clock_mode, environment_class, disposition_rule_id, source_url, evidence_class, revision | 허용시간·경고시간은 초, 이벤트 정의와 근거 |
| ActiveTimeLink | link_id, attempt_id, anchor_at_s, deadline_at_s, elapsed_s, remaining_s, status, violation_event_id | 절대시각·잔여시간·위반 기록 |
| HoldRecord | hold_id, lot_id, reason, entered_at, authorization, disposition, released_at | 엔지니어링 보류의 별도 상태 |
| ReworkPlan | reset_visit, recipe, permitted_count, required_resources, renewed_link_ids, qualification, cost_model | 허가된 재작업 경로 |
| DecisionTrace | timestamp, candidate_lots, queue_snapshot, active_links, risk, action, reason, outcome | AMS 및 재현용 사건 기록 |

동시에 여러 제약이 작동할 수 있다. 예를 들어 A→D, B→C가 중첩되면 B→C 완료가 A→D 마감에 영향을 주지 않는다. 제약마다 독립적으로 활성화하고 해제한다. Klemmt & Mönch (2012) §2.1은 인접·비인접·비중첩·중첩 조합을 구분하고, Lima et al.은 중첩·연속된 제약을 TCT로 설명한다. https://informs-sim.org/wsc12papers/includes/files/inv171.pdf ; https://doi.org/10.1080/00207543.2020.1711984

### 1.3 안전 영역의 방출 보류와 엔지니어링 보류 구별

| 상태 | 의미 | 시계 처리 권고 |
|---|---|---|
| SAFE_WAIT | 제약이 아직 시작되지 않은 안전 영역에서 방출 대기 | 해당 제약의 시계는 아직 생성되지 않음. 다른 활성 제약은 계속 |
| RELEASED/IN_PROCESS | 입구 통과 또는 공정 수행 | 명세에 지정된 기준 이벤트에서 시계 활성화 |
| QTIME_ACTIVE | 활성 시간 링크를 가진 상태(위 상태들과 직교) | 이동·셋업·배치 대기·비가동·일반 보류 포함, 경과시각 계속 |
| WARN | 경고시각 도달 또는 예측 위험 초과 | 우선처리/대체 자격설비/예약 검토; 한 번씩 이벤트 기록 |
| ENGINEERING_HOLD | 품질 판단을 기다리는 로트 | 일반 hold가 물리적 열화 시계를 멈추지는 않는다고 가정. 검증된 보존 모드에만 명시적 예외 |
| REWORK | 승인된 재작업 및 재검사 | 새로운 시도 ID. 재작업으로 물리적 상태가 복구되는 링크만 승인된 기준 이벤트로 다시 시작 |
| SCRAP | 폐기 확정 | 생산 자원 차지 종료, 누적비용 및 불량 수량 남김 |
| RELEASE_AUTHORIZED | 엔지니어가 증거와 사유로 사용 가능 판정 | 기존 위반은 삭제하지 않음. 허용된 후속 경로만 |
| GOOD_COMPLETE | 최종 양품 판정 완료 | 동일 웨이퍼 중복 산출 금지 |

이 상태표는 TAKT 권고이다. MES 공급사의 hold/rework 경고·초과 기능은 https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf 에서 확인했다. TCT 입구의 안전 영역과 투입 제어 개념은 Lima et al. (2020 online), International Journal of Production Research, https://biopen.bi.no/bi-xmlui/bitstream/handle/11250/2637317/Lima-Borodin-DauzerePeres-Vialletelle.pdf?sequence=5 에서 확인했다. 공급사 관행을 모든 공정에 강제 적용한다는 뜻은 아니다. hold에 의한 시계 중지 여부의 제품별 공식 조건은 not found.

위반 시 처분은 즉시 자동 scrap으로 단순화하지 않는다. 위반 기록(품질 한계 불충족), 판정 대기(hold), 처분(승인된 재작업, scrap 또는 품질 승인 특채)을 분리한다. 반대로 임의의 특채로 위반 비용을 없애지도 않는다. 재작업이 가능한 clean→bake 예와 허용되지 않는 공정 예가 모두 문헌에 있으므로 로트별 처분 규정이 필요하다. Robinson & Giglio (1999), WSC, https://informs-sim.org/wsc99papers/127.PDF ; Klemmt & Mönch (2012), https://informs-sim.org/wsc12papers/includes/files/inv171.pdf .

제안하는 상태 전이:

    SAFE_WAIT --gate_release--> PROCESS/QUEUE --anchor_event--> ACTIVE_LINK
    ACTIVE_LINK --warning--> WARN (기록, 계속 진행)
    ACTIVE_LINK --valid target event--> SATISFIED
    ACTIVE_LINK --expired, target not reached--> VIOLATED --> ENGINEERING_HOLD
    ENGINEERING_HOLD --authorized rework--> REWORK_ROUTE --> NEW_ATTEMPT
    ENGINEERING_HOLD --authorized scrap--> SCRAP
    ENGINEERING_HOLD --qualified disposition--> RELEASE_AUTHORIZED
    final operation + quality acceptance --> GOOD_COMPLETE

ACTIVE_LINK는 전역 로트 상태가 아니라 링크 상태다. 제약의 종료는 명세에 맞는 이벤트에서만 발생한다. 경고·초과의 사건 로그는 불변이며, 마지막 시점까지 대상 공정을 시작하지 않은 로트도 초과하면 즉시 계상한다. 만료 이벤트를 반드시 처리하도록 타이머를 이벤트 큐에 넣는다. 타이머는 (lot_id, link_id, attempt_id)로 키를 지정하고 취소된 구세대 이벤트를 무효화한다.

### 1.4 방출 전에 무엇을 알고 무엇을 모르는가

현재 시점 t에서 MES가 가지고 있는 경로, 활성 링크의 절대 마감, 경과시간, 설비 자격, 현재 대기열·잔여 가공시간, 승인된 PM·예약과 hold 상태는 관측값이다. 아직 시작되지 않은 링크의 실제 anchor 시각 및 미래 고장·가공시간·운반시간은 일반적으로 실현값을 알 수 없다. 방출 전에는 예측분포로 다룬다. Yedidsion et al. (2022), WSC, §3, https://www.informs-sim.org/wsc22papers/333.pdf ; Lima et al. (2020 online), https://doi.org/10.1080/00207543.2020.1711984 ; May, Oberst & Lanza (2024), Journal of Intelligent Manufacturing 35, 4259–4276, https://link.springer.com/article/10.1007/s10845-024-02472-6 .

제안: 계획된 입구/출구 이벤트의 동시 예측으로 신규 링크 위험을 평가하고, 기존 활성 제약은 실제 남은 시간으로 평가한다. 방출은 팹 전체 입고와 TCT 입구 방출을 구분한다. 입구 전 안전 영역으로 표시해도 이전 링크가 작동 중이라면 무기한 대기할 수 없다.

## 2. 수식: 선행 제약, 위반확률 및 처리량 손실

### 2.1 시간 및 자원 제약

기호: i=로트, k=경로 방문, m=설비, h=시간 링크, S(i,k)=실제 공정 시작[초], C(i,k)=실제 완료[초], p(i,k,m)=처리시간[초], u(i,k)=후속 이동·취급에 필요한 최소 시간[초], Q(i,h)=허용 최대 경과시간[초]. 기본 시간은 달력 경과시간이며 화면 틱과 별개이다.

$$ C_{ik}=S_{ik}+p_{ikm},\qquad S_{i,k+1}\ge C_{ik}+u_{ik}. $$

$$ S_{i,b}-C_{i,a}\le Q_{ih}\quad(a<b). $$

이는 완료→시작 버전이며, 선행 가공이 Q에 포함되는 시작→시작 제약은 다음과 같다.

$$ S_{i,b}-S_{i,a}\le Q_{ih}^{SS}. $$

동일 선행 공정의 가공시간이 고정이고 기준 이벤트의 의미가 동일한 경우에만 $Q^{SS}=Q^{ES}+p_{i,a,m}$로 변환할 수 있다. 랜덤 가공시간에서는 임의의 평균 p로 변환하지 않는다. 문헌 근거: Klemmt & Mönch (2012), WSC, §2의 시간 제약 및 MIP, https://informs-sim.org/wsc12papers/includes/files/inv171.pdf ; Kopp et al. (2020), WSC, §2.1, https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf . u 및 변환식은 이를 확장한 본 보고서의 정의/대수적 도출.

설비 사용의 제안된 제약: 각 방문은 자격 설비 집합 M(i,k) 중 하나에 할당, $\sum_{m\in M(i,k)}x_{ikm}=1$, $x_{ikm}\in\{0,1\}$. 동일 단일 처리 설비에 할당된 임의의 서로 다른 방문 A,B는 $C_A+s_{AB}\le S_B$ 또는 $C_B+s_{BA}\le S_A$ 중 하나를 충족한다(s는 셋업시간). 배치 설비는 호환 레시피, 최소·최대 배치량, 동시 시작/완료 또는 실제 cascading 모델을 따로 적용하고 PM·고장 구간과 겹치지 않도록 한다. 이는 문헌의 재진입·셋업·배치 조건을 우리 모델에 옮긴 규격이다. https://informs-sim.org/wsc12papers/includes/files/inv171.pdf ; https://doi.org/10.1109/TSM.2020.3001933

### 2.2 마감, 위반, 잔여 시간

일반화하여 $A_{ih}$는 anchor 이벤트 시각, $E_{ih}$는 target 이벤트 시각, $D_{ih}$는 절대 마감, $L_{ih}(t)$는 잔여시간이다.

$$ D_{ih}=A_{ih}+Q_{ih},\quad L_{ih}(t)=D_{ih}-t. $$

$$ V_{ih}=\mathbf1(E_{ih}>D_{ih}),\quad B_{ih}=\max(0,E_{ih}-D_{ih}). $$

$V_{ih}$는 위반 여부(0/1), $B_{ih}$는 초과시간[초]. 완료 시각이 아직 없는 경우 $t>D_{ih}$인 로트는 이미 위반이며, $B_{ih}^{LB}(t)=\max(0,t-D_{ih})$는 알려진 최소 초과시간이다. hold·폐기가 선택되어 target 자체가 생기지 않아도 최초 위반 사건을 삭제하지 않는다. 전산 처리에서는 동시시각에 target을 먼저 평가하거나 동치의 원자적 판정을 구현하여 $E=D$를 준수로 기록한다. 분해능이 불충분하면 보수적 rounding을 하되 오차를 따로 보고한다. 이것은 완료→시작 정의(https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf)를 유한 시간 사건 장부로 확장한 권고다.

### 2.3 해석적인 위반확률(단순한 두 공정 기준)

Robinson & Giglio (1999), Capacity Planning for Semiconductor Wafer Fabrication with Time Constraints between Operations, WSC, §3–4, https://informs-sim.org/wsc99papers/127.PDF 는 clean–bake 두 공정, 제한시간 내 시작하지 못하면 clean을 다시 수행하는 경우에 M/M/c 근사를 조사한다. 논문은 재작업으로 인한 비마르코프성을 인정하며, 안정된 지수분포 서비스 환경에서 근사의 타당성을 시험했다.

표준 M/M/c 대기시간 꼬리의 일관된 표현(그 논문의 식 (1) PDF 추출 결과에는 CDF와 밀도 형태 사이에 혼동 가능성이 있으므로 원문 식을 그대로 전사하지 않고 Erlang-C 정규화 형태로 유도하여 제시):

$$ a=\lambda/\mu,\quad \rho=\lambda/(c\mu)<1, $$
$$ P_0=\left[\sum_{n=0}^{c-1}{a^n\over n!}+{a^c\over c!(1-\rho)}\right]^{-1}, $$
$$ P_{\rm wait}={a^c\over c!(1-\rho)}P_0,\qquad
P(W_q>q)=P_{\rm wait}\exp[-(c\mu-\lambda)q],\quad q\ge0. $$

여기서 $\lambda$는 로트 도착률[lot/h], $\mu$는 단일 설비 서비스율[lot/h], c는 설비 수, $a$는 무차원 offered load, $W_q$와 q는 시간[h]. 지수는 무차원이다. 독립적인 Poisson 도착, 지수 서비스, FIFO, 일정 c 및 정상상태를 가정한다. q가 0이면 대기할 확률, q가 증가하면 꼬리가 감소한다. 일정 운반시간 d[h]가 추가될 경우 $q=Q-d$로 바꿀 수 있으나 q<0이면 모든 도착의 해당 제약 충족이 불가능하다. 가변 운반·셋업·배치·우선순위·겹치는 터널·실패 재순환의 일반적인 예측식으로 사용하지 않는다.

한 번의 재작업으로 반드시 복구되는 원문의 단순 모형에서 외부 도착률 $\lambda_b$[lot/h], 재작업 확률 r, 세정의 총 방문률 $\lambda_c$는

$$ \lambda_c=\lambda_b(1+r),\qquad \lambda_c/(c_c\mu_c)<1. $$

이는 Robinson & Giglio 논문 식 (2)–(3)의 구조이며, 반복 횟수 무제한에 적용하면 안 된다. 논문은 지수/지수 조건 평균 재작업확률 0.279, 균일/균일 0.168, 상수/상수 0.000을 보고했다(Table 3). 이 값은 특정 실험 설정 전체의 평균이며 실제 공장 재작업률이 아니다. 고부하와 변동성이 결과에 영향을 미친다는 보고와 함께 근사 사용 한계를 보인다. https://informs-sim.org/wsc99papers/127.PDF

### 2.4 실제 운전에서의 위반확률 예측

제안: 현재 관측 상태 $X_t$ 및 행동 a(방출/보류/대체설비)를 조건으로, 이미 활성화된 링크에 대해

$$ p_{ih}(t,a)=P(E_{ih}>D_{ih}\mid X_t,a)=P(T^{rem}_{ih}>L_{ih}(t)\mid X_t,a). $$

$T^{rem}$은 대상 이벤트까지의 잔여 시간[초]으로 이동·배치·셋업·다른 로트 경쟁·가공·고장 등 포함. 신규 링크는 아직 마감이 없으므로 $P(E_{ih}-A_{ih}>Q_{ih}\mid X_t,a)$를 사용한다.

터널 전체의 확률은

$$ p_i^{tunnel}=P(\bigcup_{h\in H_i}\{V_{ih}=1\}\mid X_t,a),\qquad
p_i^{tunnel}\le\min(1,\sum_{h\in H_i}p_{ih}). $$

공유 설비와 같은 고장으로 위반이 연관되므로 일반적으로 독립 곱 $1-\prod_h(1-p_{ih})$을 사용하지 않는다. 위 부등식은 합집합 확률의 상계이고, 보고서의 정의이다. 추정은 동일 관측 스냅숏에서 M개의 조건부 시나리오를 평가:

$$ \widehat p_i={1\over M}\sum_{r=1}^M\mathbf1(\exists h: V_{ih}^{(r)}=1). $$

이때 M은 시나리오 수이며 신뢰구간과 calibration은 시나리오의 독립성/표본설계에 맞게 계산한다. $M=1$은 확률의 신뢰 가능한 추정이 아니다. 분포 예측의 지원 근거: Lima, Borodin, Dauzère-Pérès & Vialletelle (2019), Computers in Industry, https://doi.org/10.1016/j.compind.2019.04.014 ; 같은 저자들(2020 online), International Journal of Production Research, https://doi.org/10.1080/00207543.2020.1711984 ; May et al. (2024), https://doi.org/10.1007/s10845-024-02472-6 .

May et al.은 산업 데이터에 대해 단측 예측 구간을 사용한다. 우리 평가에 사용할 제안된 PICP 정의는 $n^{-1}\sum_j\mathbf1(T_j\le U_j)$, U는 예측 상한[초], n은 검증 관측수. 예측구간 폭, 위험구간별 calibration 및 Brier score $n^{-1}\sum_j(\widehat p_j-V_j)^2$를 함께 기록한다. 90% 상한이 실제로 90% 정도를 포함하는지, 특히 중요 제품의 실패를 과소예측하지 않는지 검증한다. May et al. 2024 §numerical experiments, https://link.springer.com/article/10.1007/s10845-024-02472-6 . Brier score는 여기서 제안하는 이진 예측 오차의 명시적 정의이다.

### 2.5 실제 처리량과 재작업 부하

아래 식들은 문헌의 단순 2단계 용량 관계를 일반화한 **우리 장부의 제안**이다. 단위 일관성 및 로트 수량 보존을 강제한다. 근거: Robinson & Giglio 1999, https://informs-sim.org/wsc99papers/127.PDF ; Lima et al. 2019, https://doi.org/10.1016/j.compind.2019.04.014 .

- 측정 구간 H[h], $N_{\rm good}(H)$=최종 양품 웨이퍼 수, $N_{\rm scrap}$=폐기 웨이퍼 수. 양품 처리량 $TH_g=N_{\rm good}(H)/H$ [wafer/h], 폐기량도 wafer 단위로 기록한다. 로트 기준 TH도 분리한다.
- 총 가동 설비시간 $A_m(H)=\int_0^H n_{m,available}(t)\,dt$ [machine-h] (설비군 m의 사용 가능 수). 정상·재작업·재검사·셋업 점유 $B_m=B^{first}_m+B^{rw}_m+B^{inspect}_m+B^{setup}_m$ [machine-h]. 중복 범주로 합산하지 않는다. 실현 점유율 $\rho_m=B_m/A_m$ (단일 자원 및 동시 배치의 중복 점유를 금지). 비가동 사유 및 분모를 같이 보고.
- 원래 제품 믹스 x와 경로별 평균 정상 작업량 $v_{m,p}$ [machine-h/lot], 기대 추가 재작업 작업량 $e_{m,p}$, 기대 양품 수 $g_p$ [wafer/입고 lot]를 가정하면 정상상태의 근사 상한은

$$ \lambda_{\max}\le \min_m {a_m\over \sum_p x_p(v_{m,p}+e_{m,p})},\quad \sum_p x_p=1, $$
$$ TH_g\le\lambda_{\max}\sum_p x_pg_p. $$

여기서 $a_m$은 시간당 사용 가능 설비시간[machine-h/h], $\lambda_{\max}$는 lot/h. 수량·제품 믹스·배치 공동 점유 배분을 명시하며, 실제 처리량은 고장, blocking, 기아, 배치, 대기 때문에 이 상한보다 작을 수 있다. 비정상상태에서 상한으로 실적을 대체하지 않는다.

단순 예: 한 번 실패 후 반드시 1회 복구되는 모델의 평균 방문수는 $1+r$. 별개의 모형에서 매 시도 독립 실패확률 r, 최대 추가 재작업 K회, 실패하면 폐기, 성공하면 종료라는 가정하에는

$$ E[N_{\rm attempts}]=\sum_{j=0}^{K}r^j,\qquad P_{\rm scrap}=r^{K+1}. $$

이는 기하급수 가정에서의 수학적 도출일 뿐 실제 공정의 재작업 성공률이나 독립성의 증거는 아니다. 실제 r, K, 복구성공 확률: not found.

기준 FIFO A 대비 정책 B의 양품 처리량 손실:

$$ \Delta TH_{\rm loss}={TH_{g,A}-TH_{g,B}\over TH_{g,A}}\quad(TH_{g,A}>0). $$

양수면 손실. 경제 장부(모든 항은 동일 화폐 또는 게임 비용단위):

$$ J=C_{\rm process}+C_{\rm transport}+C_{\rm hold}+C_{\rm inspect}
+C_{\rm rework}+C_{\rm scrap}+C_{\rm shortage}+C_{\rm terminal}. $$

비용은 각 사건/점유시간으로 실제 발생시키고 동일 비용을 두 번 부과하지 않는다. 예를 들어 재작업의 추가 설비시간을 C_process에 이미 넣었다면 C_rework는 추가 재료·검사 등 별도 항목에 한정한다. 설비 부하에 따른 처리량 손실은 실현 부족량 비용으로 반영하고 동일 손실을 다시 그림자가격으로 부과하지 않는다. 폐기에서 누적 가공 원가가 이미 발생했다면 순 추가 폐기비/잔존 가치만 추가한다. 공정별 원가계수 공개 근거: not found. 단순 경고 수를 화폐로 바꾸지 않는다.

## 3. 문헌 수치와 벤치마크 성능

### 3.1 시간 설정값: 실제 사양과 모델 입력을 구별

| 출처 | 보고 시간/조건 | 판정 |
|---|---|---|
| Robinson & Giglio (1999), WSC, abstract, https://informs-sim.org/wsc99papers/127.PDF | 특정 bake의 선행 clean 후 2 h 안에 시작하지 않으면 세정 재실시라는 예 | 저자 제시 산업 예시. 공장명·레시피·승인 사양 not found |
| Yedidsion, Dawadi, Norman & Zarifoglu (2022), WSC, §4.2, https://www.informs-sim.org/wsc22papers/333.pdf | wet bench→furnace 200 min; wet bench 20 min; 두 furnace 600/700 min | 단순 시뮬레이터 설정값, 양산 허용시간 아님 |
| PySCFabSim 공개 LVHM route_1~10 텍스트 직접 집계, https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_LVHM | CQT 1,2,4,5,6,8,10,16,24 hr | 모델 입력. §4.2에서 빈도 및 표본 행 공개 |
| Hwang & Jung (2000), J. Polym. Sci. B: Polymer Physics 38(1),148–153, https://onlinelibrary.wiley.com/doi/full/10.1002/%28SICI%291099-0488%2820000101%2938%3A1%3C148%3A%3AAID-POLB18%3E3.0.CO%3B2-U | ArF 193 nm resist PED 시험 5–30 min, 가속 오염 환경 35 ppb; 특정 용매 조건에서 30 min 후 0.16 µm L/S 패턴 관찰 | 재료·공정 특성 시험. 30 min을 양산 max Qtime으로 해석 불가. 출판사 검색 본문/초록 확인, 재개방 시 cache miss |
| Dean, Miller, Carpio, Petersen & Rich (1997), J. Photopolymer Sci. Technol. 10(3),425–443, https://doi.org/10.2494/photopolymer.10.425 | DUV resist의 coat→expose와 expose→PEB 지연, ammonia 및 공정 조건 변화 연구 | 메커니즘 근거; TAKT용 범용 허용시간 not found |

결론: 제품별 승인된 사양이 없는 상황에서 모든 Clean→Coat, Exposure→Develop, Etch→Metrology에 동일한 2시간 등을 설정하는 것은 타당하지 않다. 설계 단계에서는 synthetic/benchmark/qualified_spec을 명확히 태깅한다. 포토의 경우 exposure→PEB와 PEB→develop을 혼동하지 않는다. 후공정 dicing→die attach, wire bonding→molding 등 TAKT 대상 제품별 Qtime 수치와 처분 성공률은 not found. 특정 레시피·온습도·캐리어 보존 조건과 품질 기준을 붙인 자격 시험 없이 전용하지 않는다.

### 3.2 SMT2020 CQT 확장 연구: 가장 직접적인 비교

Denny Kopp, Michael Hassoun, Adar Kalir, Lars Mönch (2020), Integrating Critical Queue Time Constraints into SMT2020 Simulation Models, WSC 2020, pp.1813–1824, DOI https://doi.org/10.1109/WSC48552.2020.9383889 . 전문 https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf .

저자들은 SMT2020 데이터셋 2에 입구 투입 중단과 CQT 우선순위 규칙을 도입했다. 10개 제품의 CQT 구간 수는 기본 274개, 복잡 조건 441개(추가 lithography 관련 구간). 2년 시뮬레이션과 1년 warm-up, 조합별 독립 반복 10회. BASE는 priority→setup→CR(납기 critical ratio)이고 FIFO가 아니다. QTCR 및 QTS는 CQT-aware 항을 추가한 것이다. 표는 원문 Table 5/6에서 필요한 열을 추출하여 비교한 것이며, TH는 PRL(일반 생산 로트)에 대한 표의 집계값(제품별 결과를 묶은 값, 전체 팹 합계로 읽지 말 것), ACT와 ONTIME도 PRL, 위반율은 완료한 CQT 구간 중 초과 비율이다.

| CQT 조건/정책 | PRL TH (lot, 논문 집계) | PRL ACT (day) | PRL ONTIME (%) | 전체 CQT 위반율 (%) | Litho 구간 위반율 (%) |
|---|---:|---:|---:|---:|---:|
| 기본, BASE | 3802 | 37.7 | 92.7 | 17.5 | 18.6 |
| 기본, QTCR | 3802 | 37.5 | 93.4 | 9.4 | 1.2 |
| 기본, QTS | 3799 | 37.7 | 91.3 | 9.3 | 1.1 |
| 복잡, BASE | 3802 | 37.7 | 92.7 | 21.1 | 25.6 |
| 복잡, QTCR | 3804 | 37.6 | 94.0 | 13.6 | 16.7 |
| 복잡, QTS | 3803 | 37.5 | 93.8 | 13.8 | 17.2 |
| 복잡, 작은 방출 임계값 + BASE | 3598 | 63.5 | 0.1 | 13.0 | 13.7 |
| 복잡, 작은 방출 임계값 + QTCR | 3800 | 38.4 | 89.5 | 8.6 | 6.1 |
| 복잡, 작은 방출 임계값 + QTS | 3797 | 38.4 | 89.9 | 8.5 | 6.1 |

출처(표 전체): https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf , Tables 5–6. 작은 방출 임계값은 저자들의 모형 설정으로, LithoTrack_FE_95는 50/85 lots, FE_115는 55/125 lots의 두 임계값 사용(Table 3). 장비군별 대기/예정 로트 수를 함께 고려한 stopping 로직이지 시간 허용치가 아니다.

해석: 기본 조건에서 QTCR은 위반율을 17.5→9.4%로 8.1 percentage points 낮췄다(표의 수치 차이). 복잡 조건에서도 release gate가 도움이 되지만 BASE와 과도한 stop을 결합하면 사이클타임 및 정시율이 악화된다. 저자들은 HVLM 데이터셋 1에서 CR 대신 FIFO를 사용하는 예비 실험에서 QTCR/QTS를 적용했을 때 일부 성능 악화를 관찰했다고 서술한다(§4.4). 이 대조는 믹스 holdout 시험의 직접 동기이다.

**중대한 제한:** 이 논문의 위반 후 개별 로트 폐기·재작업 물량·설비시간·재작업비가 처리량 장부에 어떻게 실제 반영됐는지 확인 가능한 처분 상세 및 결과는 not found. 원문 §2는 scrap 가능성을 언급하지만 보고된 %VL과 TH를 경제적 양품 처리량으로 간주할 근거는 부족하다. 또한 논문 실험은 nested CQT를 제외한다. 따라서 위반 감소를 TAKT의 해결 판정에 곧바로 사용하면 안 된다.

저자 QTCR 식 (1)의 형태:

$$ QTCR_i(t,k)=
\begin{cases}
(D_i-t)/\sum_{j=k}^{n}p_{ij}, & t\le D_i\\
(D_i-t)\sum_{j=k}^{n}p_{ij}, & t>D_i.
\end{cases} $$

n은 출구 방문, k는 현재 방문, p는 처리시간. 점수가 작을수록 우선한다. 원문 규칙은 지연 전후 단위가 각각 무차원과 시간 제곱으로 달라지는 순서용 지표이다. 경과시간 정의와 기준 이벤트를 혼동하지 않는다. QTS는 공정별 예상 대기·처리시간 비중으로 CQT를 나눠 국소 마감이 가장 이른 로트를 우선한다(식 2–6). TAKT에서는 위험으로 인한 Hold가 확정된 로트가 음수 QTCR 때문에 정상 설비를 무단 점유하지 않도록 먼저 처분 상태를 확인한다. https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf , §3.1.

### 3.3 단순 터널의 release 연구: zero violations의 함정

Harel Yedidsion, Prafulla Dawadi, David Norman, Emrah Zarifoglu (Applied Materials, 2022), Deep Reinforcement Learning for Queue-Time Management in Semiconductor Manufacturing, WSC, pp.3275–3282, https://www.informs-sim.org/wsc22papers/333.pdf . Pre-gate의 행동은 release/hold, wet bench 내부 FIFO, furnace는 잔여 CQT가 가장 짧은 로트 우선. 따라서 Always는 일반 FIFO-only의 결과가 아니다. 평가 에피소드 30회(동일 난수 시드), 시간 단계 100 min, 최대 100단계 또는 10개 로트 완결로 종료. 아래는 Table 1 일부이며 warm-up 위반 평균 0.97을 뺀 값이다.

| Gate 정책 | 추가 위반/episode | 성공/episode | makespan (timesteps) | furnace utilization | 완료 로트 CT (min) |
|---|---:|---:|---:|---:|---:|
| Always release | 29.9 | 2.40 | 31.33 | 0.94 | 2182 |
| Random | 14.1 | 3.13 | 31.47 | 0.93 | 2235 |
| Never release | 0 | 1.97 | 93 | 0.10 | — |
| Frequency | 2.9 | 7.77 | 33.30 | 0.87 | 2324 |
| Kanban | 0 | 9.03 | 55.40 | 0.56 | 3194 |
| Capacity | 0 | 10.03 | 46.43 | 0.63 | 2855 |
| Q-learning | 0 | 11.03 | 33.40 | 0.88 | 2303 |
| PPO | 0 | 11.83 | 32.10 | 0.93 | 2207 |

출처: https://www.informs-sim.org/wsc22papers/333.pdf , Table 1, §4.2. 원문 표의 makespan 열의 단위는 timestep(본문 중 minutes 서술과 구분).

핵심 제한은 §4.2.1에서 **제약 위반 로트도 경로를 끝까지 계속 진행시키는 관례**를 적용했다는 것이다. 배치/장비 dedication/다중 QTC까지 확대하는 것은 향후 과제다. 따라서 0은 실제 총 위반 0이 아니고 조정 위반 0이다. Never release 역시 조정 위반 0이면서 이용률이 0.10에 불과하다. PPO의 우수성은 이 단순화된 설정에서의 연구 결과이지 재작업과 폐기를 실제 부담한 양산 수익 검증이 아니다. 온라인 계산이 가볍다는 보고는 AMS 후보 평가 예산의 동기가 되지만 TAKT의 실제 추론 시간 수치는 not found.

### 3.4 관련 연구의 역할과 외부 검증 한계

| 연구(저자, 연도, venue) | 접근 및 확인 사항 | 적용 제한 |
|---|---|---|
| Klemmt & Mönch, 2012, WSC, https://informs-sim.org/wsc12papers/includes/files/inv171.pdf | time-lag 제약 분류, list scheduling과 MIP 분해 비교 | 단순화된 flexible flowshop 및 생성 문제; 전체 재진입 팹 실측 아님 |
| Robinson & Giglio, 1999, WSC, https://informs-sim.org/wsc99papers/127.PDF | 재작업 방문률과 용량, M/M/c 근사 및 DES 비교 | 두 공정·분포 가정에 조건부 |
| Lima et al., 2019, Computers in Industry, https://doi.org/10.1016/j.compind.2019.04.014 | 여러 로트의 TCT 방출 가능 확률, scheduling-based sampling, 산업 데이터 실험 | 공개 원시 trace 및 TAKT 전용 성능 not found |
| Lima et al., 2020 online, IJPR, pp.860–884, https://doi.org/10.1080/00207543.2020.1711984 | 순차 샘플링, 실제 규모 문제로 방출 가능성 추정 | 허용확률과 사후처분은 제품별 정책 |
| May, Oberst & Lanza, 2024, Journal of Intelligent Manufacturing, https://doi.org/10.1007/s10845-024-02472-6 | 실측 전이 로그, GRU/LSTM 및 단측 구간 예측 | 단순 인접 제약 중심, 예측 정확도와 정책 경제성 별개 |
| Kim, Lee & Park, 2023, WSC, Queue Time Prediction Methodology in Semiconductor Fab, https://www.informs-sim.org/wsc23papers/181.pdf | SMAT2022에 기반한 기계학습 및 다중 해상도 시뮬레이션의 예측 정확도/시간 비교 | TAKT의 120초 예산에서 비용 절감 재현 not found |

## 4. 공개 데이터·코드 및 산업 실측 자료

### 4.1 SMT2020과 SMAT2022: 출처와 재현 가능한 범위

Kopp, Hassoun, Kalir, Mönch (2020), SMT2020—A Semiconductor Manufacturing Testbed, IEEE TSM 33(4),522–531. 저자 기관 https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ 및 DOI https://doi.org/10.1109/TSM.2020.3001933 . 공개 데이터 배포 페이지 https://p2schedgen.fernuni-hagen.de/index.php/downloads/simulation 의 SMT2020 Datasets 다운로드 항목 확인. 4개 모형은 HVLM(고용량·저다품종), LVHM(저용량·다품종), 각 engineering lots 추가 버전이다. CQT 처분을 완비한 실제 MES 로그는 아니다. Engineering lot은 개발/실험 로트의 분류이며 engineering hold와 동의어가 아니다.

Kwanwoo Lee, Siyong Song, Daesoon Chang, Sangchul Park (2022), SMAT2022 저장소 README https://github.com/kwoo-lee/SMAT2022/blob/main/README.md . 4개 엑셀 모형 HVLM, LVHM, HVLM_E, LVHM_E, AMHS용 Address, Rail, Bay, Equipment, PortType, Port, VehicleType, Vehicle, ZCU라는 문서화된 데이터 항목(README는 추가 시트를 8개라고 서술하나 실제 목록은 9개; 이를 임의로 수정하지 않고 가져올 때 확인), 원 SMT2020 폴더와 Windows PINOKIO demo가 제공된다고 명시한다. 학회 발표 예정 표기 및 Kim et al. 2023의 후속 사용 확인(https://www.informs-sim.org/wsc23papers/181.pdf); Lee et al. 2022의 독립 학회 논문 제목/DOI 확정: not found. AMHS 이동시간이 CQT에 포함될 수 있는 검증용 자료로 유용하나 실제 공장 차량 위치 trace는 아니다. 이번 조사에서 엑셀 바이너리 내부 전체를 실행/검증한 것은 아니다.

### 4.2 PySCFabSim: 실제 공개 경로 CQT 파라미터

Kovács, Tassel, Ali, El-Kholany, Gebser & Seidel (2022), A Customizable Simulator for Artificial Intelligence Research to Schedule Semiconductor Fabs, ASMC, pp.1–6, https://doi.org/10.1109/ASMC54647.2022.9792520 ; 연구기관 https://tugraz.elsevierpure.com/en/publications/a-customizable-simulator-for-artificial-intelligence-research-to-/ . 공개 Python DES 및 MIT 라이선스: https://github.com/prosysscience/PySCFabSim-release ; 개발자 문서 https://prosysscience.github.io/PySCFabSim-release/ .

GitHub 플러그인으로 master의 datasets/SMT2020_LVHM 10개 route 텍스트를 읽고 탭 구분 헤더 STEP_CQT, CQT, CQTUNITS가 모두 필요한 행을 추출했다(구체적으로 STEP_CQT와 CQT가 비어 있지 않은 행, 관측된 CQTUNITS는 모두 hr). 아래는 문헌 수치 전사가 아니라 이 보고서의 **공개 파일 직접 집계**다. 중복되는 경로 방문도 각 설정 행으로 센다.

| route | nonempty CQT 행 수 | 소스 URL |
|---|---:|---|
| 1 | 29 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_1.txt |
| 2 | 38 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_2.txt |
| 3 | 41 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_3.txt |
| 4 | 25 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_4.txt |
| 5 | 11 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_5.txt |
| 6 | 27 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_6.txt |
| 7 | 24 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_7.txt |
| 8 | 20 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_8.txt |
| 9 | 23 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_9.txt |
| 10 | 26 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_10.txt |
| 합계 | 264 | https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_LVHM |

| CQT 값(hr) | 행 수 |
|---:|---:|
| 1 | 44 |
| 2 | 116 |
| 4 | 31 |
| 5 | 6 |
| 6 | 13 |
| 8 | 23 |
| 10 | 15 |
| 16 | 4 |
| 24 | 12 |
| 합계 | 264 |

출처: 위 경로 파일 10개, https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_LVHM . 이 집계와 Kopp CQT 논문의 기본 274개(모든 제품에서 각 1개 차이)가 일치하지 않는다. 원 배포 엑셀과 포맷 변환의 정확한 차이 원인은 not found. 불일치 자체를 데이터 검사 항목으로 남긴다. HVLM 폴더에 route_3.txt와 route_4.txt가 있다는 것도 확인했다: https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_HVLM . 조사 기준 branch는 master; 재현 작업에서는 별도 커밋 SHA 및 파일 SHA를 저장해야 한다.

추출 사례(출발 STEP, DESC, 대상 STEP_CQT, CQT):
- route_1: 30, 034_Wet_Etch, 31, 2 hr; 36, 041_Dry_Etch, 37, 1 hr; 99, 108_Wet_Etch, 100, 10 hr. https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_1.txt (조회 blob eeacfeaf70d34e4cae0305885afec646a5c35daf).
- route_5: 191, 554_Dry_Etch, 193, 4 hr(비인접). https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_5.txt .
- route_8: 149, 277_Wet_Etch, 156, 8 hr(비인접). https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_LVHM/route_8.txt .

포맷에는 RWKSTEP, REWORK, RWKTYPE 및 StepPercent가 별도로 존재한다. 단순 재작업 확률 컬럼을 CQT 초과 후 물리적 복구 규칙과 동일시하지 않는다. https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/classes.py

### 4.3 PySCFabSim 소스 감사: 그대로 채택하지 말 것

공개 README는 FIFO/CR 재현을 안내한다. 실제 greedy_runner.py는 시드 0~9, 730일, HVLM/fifo와 LVHM/cr 두 조합을 실행한다. 같은 믹스에 두 정책을 적용하는 교차 비교가 아니다. 출처 https://github.com/prosysscience/PySCFabSim-release/blob/master/README.md ; https://github.com/prosysscience/PySCFabSim-release/blob/master/reproduce_dispatcher_experiments.sh ; https://github.com/prosysscience/PySCFabSim-release/blob/master/greedy_runner.py .

| 소스 감사 대상 | 확인한 동작/위험 | TAKT에서 필요한 조치 |
|---|---|---|
| classes.py:91–140,178–179 | STEP_CQT/CQT/CQTUNITS를 읽고 단일 cqt_waiting/cqt_deadline 필드 사용. 별도 has_to_rework는 확률과 로트별 반복 제한 | 복수 활성 링크, 명시적 처분 규칙, 시도별 이력 |
| instance.py:90–96,128–136 | dispatch에서 cqt_deadline = actual_step.cqt_time으로 대입한 뒤 current_time과 비교. get_interval은 기간을 초로 변환. 앵커 시각을 더하지 않는 것으로 보이는 정적 코드상 결함 후보 | 절대 마감 = 실제 앵커+기간으로 고치고 시간 이동 불변성 테스트 |
| instance.py:128–136 | 같은 dispatch에서 신규 CQT 설정이 기존 것을 덮을 수 있음. 대상 dispatch 시 on_cqt_violated 호출 후 필드를 지움. 기본 경로에 위반을 scrap/rework로 연결하는 강제 분기 없음 | 각 링크 별 처리; 기존 링크 종료→새 링크 생성 순서 및 이벤트 기반 처분 |
| dispatcher.py | machine 인자가 있을 때 fifo/CR 모두 CQT 활성 여부 및 셋업 등의 우선 항을 먼저 둠. fifo는 순수 선입선출이 아님 | 무제약 FIFO, 공통 제약 FIFO, CQT priority 별도 정의 |
| plugins/interface.py | on_cqt_violated 기본 구현 pass | 기록 콜백을 물리적 처분으로 간주하지 않음 |
| plugins/cost_plugin.py | 일반 납기 지연/미완료 비용을 정의. CQT 재작업/폐기 원가 구현 확인되지 않음 | 제약 위반 및 자원 사용·양품 장부 새로 검증 |

소스 URL(표 행별): https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/classes.py ; https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/instance.py ; https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/tools.py ; https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/dispatching/dispatcher.py ; https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/plugins/interface.py ; https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/plugins/cost_plugin.py .

확인된 blob: classes.py 9d6446884c630ebf3269b57db902e918372c0bed, instance.py babfe5cc151132a5824388f537ab5f07a0ae8096. 위 내용은 읽은 master 스냅숏의 정적 분석이며, 다른 fork/버전에 동일 결함이 존재한다는 주장 또는 실제 실행에서 재현했다는 주장이 아니다. 원본 코드는 수정하지 않았다. 날짜가 다른 동일 상대 지연의 결과가 동일해야 한다는 재현 테스트를 우선한다. 별도 공개 fork의 수정 유무는 이번 조사에서 검증하지 않았다.

Kovács, Tassel, Gebser & Seidel (2022), A Customizable Reinforcement Learning Environment for Semiconductor Fab Simulation, WSC, 2663–2674, https://informs-sim.org/wsc22papers/270.pdf ; 논문은 FIFO 사용 시 데스크톱에서 2년 규모를 약 20분에 모의했다고 보고한다. 이는 전체 팹의 연구용 실행 속도 사례이지 TAKT 79초 what-if를 대체하는 실행 벤치마크가 아니다. 별도의 CQT 정확성/경제 장부 재현 성능은 not found.

### 4.4 문헌에 기술된 산업 trace와 공개성

| 자료 | 실제 산업 데이터라는 근거 및 규모 | 공개 원시 데이터 여부 |
|---|---|---|
| Lima et al. (2019), Computers in Industry, https://doi.org/10.1016/j.compind.2019.04.014 | 고다품종/중용량 wafer facility의 다중 로트 방출 수치 실험 | 논문 접근 메타/초록 확인; 원시 MES 다운로드 not found |
| Lima et al. (2020 online), IJPR, STMicroelectronics Crolles 공동저자, https://biopen.bi.no/bi-xmlui/bitstream/handle/11250/2637317/Lima-Borodin-DauzerePeres-Vialletelle.pdf?sequence=5 | §6, Table 1: 5개 대표 TCT, 최대 4개 제약, 인스턴스 평균 약 600 lot 및 7,000 operation, 30–200 machine. 월별로 시점을 선택, 기계 고장/자격 변화에 따른 누락 설명 | 저자 승인 원고 및 집계표 공개. 원시 lot/recipe/hold/rework/scrap trace not found |
| May et al. (2024), JIM, https://link.springer.com/article/10.1007/s10845-024-02472-6 | 산업 팹 장비 1,000대 초과, 여러 달의 전이 이력 수백만 항목, 웨이퍼별 time constraint 정보. Table 3 예시와 Table 6 구간 예측 비교 | 논문 공개; 완전한 익명 원시 trace와 처분 데이터 다운로드 not found |
| SMT2020/SMAT2022/PySCFabSim | 공개 벤치마크 모형의 route, WIP, order, tool/AMHS 데이터 | 재현 가능한 모의 입력이지 실제 로트의 사건 이력은 아님 |

우리에게 필요한 별도 산업 검증 파일(제안): anonymized lot_id, route/recipe revision, wafer_count, source/target event type/time, 승인 max_time, hold reason/enter/exit, carrier/storage condition, equipment family, planned/unplanned down, rework path/attempt/time/resource use, final disposition & yield, cost basis. 데이터가 없다면 실험실의 공정 품질 vs 지연 곡선과 모의 시나리오를 명확히 분리한다. 원시 실측 자료에서 위반 없는 경우도 포함해야 선택편향을 피할 수 있다.

## 5. TAKT의 정책 후보와 공개 벤치마크 이식

### 5.1 FIFO와 CQT-aware release의 정의

문헌에서 CQT-aware dispatch와 release control은 별개 행동이다. 근거: Kopp et al. 2020 §3.2 https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf ; Yedidsion et al. 2022 §3–4 https://www.informs-sim.org/wsc22papers/333.pdf .

**정책 A(ordinary FIFO)**: 안전 영역의 로트는 기존 정책과 설비 가용성에 따라 추가 CQT gate 없이 입구로 방출. 동일한 자격·셋업·배치·긴급등급 하에서는 해당 설비 대기열 도착 시각이 가장 이른 로트를 선택한다. 생산 우선순위 및 최소 배치 규칙을 유지한다면 양 팔 공통으로 기록한다. 단, 품질 처분 규칙은 모든 정책 동일. 실험용 무조건 FIFO가 품질 승인 없는 로트를 가공하도록 하면 안 된다.

**정책 B(gated FIFO)**: 입구 방출만 변경, 내부 디스패칭은 A와 동일. 현재 용량의 workload + 예상 이동/처리시간을 통해 가능한 모든 활성/예정 제약을 평가한다. $p^{tunnel}\le\alpha$ 및 하류 용량 기준 충족 시 방출, 아니면 안전 영역에서 보류하고 다음 유의미한 이벤트에서 재평가.

**정책 C(CQT dispatch only)**: A와 같은 방출, 활성 링크가 있는 로트는 잔여시간/예측 slack에 따라 우선. **정책 D(gate+dispatch)**: B와 C를 결합. 2×2 비교를 통해 효과가 투입제어인지 우선순위인지 식별한다.

보조 양 팔: E는 Never release(지표 오류 검출용, 채택 대상 아님), F는 실제 가능한 예약을 활용한 보수적 release(자원 점유까지 계산), Oracle은 미래를 아는 상한 진단(채택 대상 아님). 모든 비교는 동일 quality spec, 동일 처분 규칙, 동일 작업 수요 및 같은 시드의 외생 이벤트를 사용한다.

### 5.2 가벼운 후보 평가와 AMS 통합

79초 what-if/120초 예산이라는 사용자 제공 내부 상황에서 전체 공장 branch를 후보마다 실행하는 정책을 기본값으로 삼지 않는다. CQT clock과 route의 정적 제약은 결정론적 검사, 장비의 workload/도착 예측은 작은 모델, 최종 소수의 유망 후보에만 고정된 실행 예산을 사용한다. 확률형 sampling을 사용하는 경우 계산 상한과 신뢰도 부족으로 보류하는 경우를 따로 기록한다. 이 구성은 본 보고서의 설계 선택이며, 어떤 후보 수를 고정하거나 실제 속도를 보증하지 않는다. 샘플링 방출 모델 근거 https://doi.org/10.1080/00207543.2020.1711984 ; 경량 온라인 정책 가능성 연구 https://www.informs-sim.org/wsc22papers/333.pdf ; 예측 다중 해상도 https://www.informs-sim.org/wsc23papers/181.pdf .

간단한 초기 slack 규칙(제안):

$$ \widehat s_{ih}(t)=D_{ih}-t-\widehat T^{rem}_{ih},\qquad \widehat s_i=\min_{h\in H_i^{active}}\widehat s_{ih}. $$

슬랙이 작을수록 긴급하지만, 이미 위반하고 격리된 로트는 가공 후보가 아니다. 아직 발동하지 않은 터널의 보수적 release는 $\widehat q_{1-\alpha}(E-A)\le Q$ (해당 예측 분위수)와 공유 자원 가용성을 함께 확인한다. 여러 링크는 결합확률 또는 보수적 합집합 상계로 처리한다. 위험 임계값 alpha 및 예약량은 훈련 믹스에서만 선택하고 holdout을 보며 수정하지 않는다. 실제 공정에서 허용하는 alpha는 not found; 연구에서는 사전에 지정한 민감도 격자를 사용하고 양산 승인과 구별.

AMS 매핑 제안:

| AMS 단계 | 새 신호/판정 |
|---|---|
| 상태 식별 | 설비 off/idle/ramp/full과 별개로 로트 SAFE_WAIT/ACTIVE/HOLD/REWORK/SCRAP 식별 |
| 정보 간격 | 최소 활성 CQT 잔여시간, 경고·고장·도착 이벤트 기반 갱신. PCA 주기와 별개로 clock 갱신 |
| 패턴 구분·대표 센서 | 설비 변화와 대기·이동·배치·hold로 인해 발생한 시간 지연 구분. 마감/위반은 직접 계산된 값으로 유지 |
| 순위·fishbone | 위반 링크→실제 경쟁 설비/운반/hold 이유/재작업 루프의 인과 후보. 설비 센서 상관이 원인이라고 확정하지 않음 |
| 확률나무 | $P(\mathrm{violation}\mid X_t,a)$, 처분 조건부 확률 및 근거 분리 |
| 최적 경로·레버 | 입구 release, 자격 대체설비, batch timing, 이동 우선순위, 실제 가능한 maintenance 등. 이미 승인된 maintenance 중복 추천 금지 |
| 결과 판정 | 초과가 줄었는지와 양품/재작업/용량/비용까지 충족했는지 별도 보고 |

특히 단기 자기종료 사건에서 보이는 위반 위험을 해당 레버가 해결했다고 오인하지 않도록 같은 초기 상태의 action/hold 쌍을 평가한다. 엔지니어가 승인한 Qtime 자체를 느슨하게 만들거나 hold에 시계 정지를 넣는 것을 정책 개선으로 인정하지 않는다. AMS의 기존 진단 실패와 신규 CQT 시간제약은 별개 과제이며 이를 추가한다고 기존 0/81 해결률이 자동으로 개선된다는 증거는 not found.

## 6. 검증 실험: 보류한 제품 믹스(holdout) 및 기각 조건

아래는 실제 수행 결과가 아니라 실행할 사전등록 실험 계약이다. 연구 근거: SMT2020 CQT 정책의 LVHM/HVLM 차이와 stop tradeoff(https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf); 재작업 용량 영향(https://informs-sim.org/wsc99papers/127.PDF); 산업 release 확률 샘플링(https://doi.org/10.1080/00207543.2020.1711984).

### 6.1 실험 순서

| 단계 | 훈련/검증 자료 | 완료 조건 |
|---|---|---|
| V0 단위/불변성 | 손으로 계산할 수 있는 인공 로트 | 시계, 동일시각, 이동, hold, 재작업, 폐기, 장부 검증 |
| V1 축소 터널 | Robinson 두 공정 및 Yedidsion의 단순 모형 | 논문 정의와 같은 측정으로 비교; 그 후 처분 모형을 켜고 다시 평가 |
| V2 공개 benchmark | LVHM/HVLM route와 order, AMHS 확장 | 원본 해시 저장, 시작/종료 이벤트 및 포맷 검증, baseline 재현 오차 기록 |
| V3 개발 믹스 | 훈련 제품 비율·설비 부하·CQT 설정 시나리오 | 위험 예측/임계값/레버 선택 완료 후 동결 |
| V4 holdout | 보류한 제품 믹스, 독립 시드·변경된 제품군 조합 | 동일 demand·capacity·처분의 A/B/C/D paired runs |
| V5 TAKT | 12단계 지도, 동일 고장/환경/consumable 사건 | AMS 진단·연결 레버·경제적 해결을 기존 기준판과 비교 |
| V6 산업 검증 | 독립 실측 공정·MES | 실제 품질 허용시간 및 처분 계수 검증. 현재 자료 not found |

보류할 것은 시드만이 아니라 제품 믹스 자체다. 예: 개발에서는 LVHM의 특정 사전 등록 비율 벡터, 테스트에서는 공개 HVLM/다른 LVHM 비율 및 다른 bottle-neck/기계 자격 구성을 통째로 보류한다. 이 비율의 실제 수치는 연구자가 임의로 확정하지 않고 실행 전에 기록한다. 신규 제품 레시피가 있는 경우에는 해당 route/품질 규정을 개발에서도 보지 않는 별도 zero-shot 검증을 수행한다. 절대시간 Qtime은 제품별 규정이고 믹스가 바뀌어도 임의로 조절하지 않는다.

각 seed pair에서 initial WIP 및 기존 활성 deadline, 외부 주문, 예정 PM, 외생 고장/환경, 공통 자원의 시간 기반 이벤트를 동일하게 유지한다. 정책 분기로 난수 호출 순서가 달라지는 문제를 피하려면 자원/로트/방문/시도/외생 이벤트에 난수 스트림을 키로 배정한다(제안). 정책이 달라져 실제 재작업 횟수나 작업량이 달라지는 것은 인과 결과이므로 억지로 동일하게 만들지 않는다. 완료 사건을 독립 표본으로 세어 유의성을 부풀리지 않고 seed pair 또는 독립 run을 추론 단위로 삼는다.

### 6.2 지표와 유한 시간 분모

종료시점 H에 아직 진행중인 제약이나 입구에서 기다리는 로트가 많으면 완료된 CQT만의 분모로 성능을 높일 수 있다. 완료 구간 %VL(문헌 호환 지표)과 고정 도착/수요 코호트 기반 지표를 동시에 보고한다.

| 지표 | 제안 정의 / 분모 |
|---|---|
| 완료 CQT 위반율 | 완료된 link attempt 중 초과 수 / 완료된 link attempt 수 (Kopp et al. 논문 호환) |
| 만료 코호트 위반율 | 관측 가능한 활성 link attempt 중 마감 경과 또는 종료 판정이 난 것의 위반 수 / 판정 가능 link attempt 수; 아직 마감 이전 활성은 censored로 별도 |
| 최초시도 위반/수요 | fixed offered cohort의 최초 링크 시도에서 한 번 이상 위반한 로트 수 / 제약 대상 offered lot 수, 입구 미방출·미판정 수도 함께 |
| 양품 수요 충족률 | fixed cohort의 H 내 양품 인도 웨이퍼 / fixed cohort demand wafer |
| 미방출/미완료 | fixed cohort 중 H 시점 각 상태별 로트·웨이퍼 수, 입구 미방출 포함 |
| 재작업률 | 하나 이상 재작업한 서로 다른 로트 / 동일 offered cohort; 추가 시도 횟수, wafer-h, machine-h 별도 |
| 폐기율 | 폐기 웨이퍼 / offered cohort wafer; 최종 양품 수와 함께 |
| 초과량 | 초과시간 합과 p95, 종료 미완료의 알려진 하한 및 censored 수 |
| 설비 용량 | 일반 작업·재작업·검사·셋업·고장/PM·기아/대기 시간. 설비군별 가용시간 분모 |
| CT/정시 | 전체 도착→양품 완료 CT, safe wait 포함; due cohort 기준 정시 인도율 및 잔여 backlog |
| J | §2.5 비용 총합 및 양품당 비용(분모가 0이면 정의 불가), fixed cohort 기준 미처리 부담 포함 |

특히 $N_{offered}=N_{unreleased}+N_{WIP}+N_{good}+N_{scrap}$의 웨이퍼 수량 보존식을 초기 WIP 및 분할/병합을 조정하여 양 팔에서 확인한다. 재작업 재투입은 새로운 offered wafer로 세지 않는다. 관측 창은 충분한 초기화 후 공통 수요 cohort 및 drain 구간을 고정한다. 중간에 남은 제약의 위반은 마감에서 기록하며, drain 종료 후 아직 남은 것은 terminal WIP, 미출고, 잠재 비용의 명시적 범위로 보고한다. censored 표본을 무조건 성공/실패로 간주하지 않는다. 위반 관측율 자체는 방출 정책에 따라 denominator가 변할 수 있으므로 고정 수요 및 good output 결과 없이 정책 우열을 주장하지 않는다.

### 6.3 짝 비교와 기각 계약

사전에 실제 업무에서 의미 있는 비열등 한계 $\delta_{TH}$, $\delta_{CT}$, $\delta_{J}$ 및 최소 위반 감소 $\epsilon_V$, 각 원가계수·허용 변동 범위를 고정한다. 실제 값은 프로젝트 판단 자료 not found. 숫자를 문헌에서 추정해 대신 정하지 않는다.

동일한 holdout 믹스 m, seed pair s에 대해

$$ d_V=V_A-V_B,\quad d_G=TH_{g,B}-TH_{g,A},\quad d_C=CT_B-CT_A,\quad d_J=J_B-J_A. $$

V는 사전등록한 고정 코호트 지표 및 만료 지표를 함께 사용(분모도 검증). $d_V>0$은 개선, $d_G>0$은 개선, $d_C>0,d_J>0$은 악화. paired mean $\bar d=n^{-1}\sum_s d_s$, paired SD $s_d=\sqrt{\sum_s(d_s-\bar d)^2/(n-1)}$, 독립 짝의 정규 근사가 적절하면 양측 95% CI $\bar d\pm t_{0.975,n-1}s_d/\sqrt n$. 작은 표본/비대칭/희귀 실패는 짝 단위 재표본화 등 적절한 방법과 그 한계를 제시하고, 믹스별 결과 및 다중 판단도 사전 등록한다. 충분한 반복 수는 pilot의 분산 및 최소 효과크기로 결정한다. 이는 표준 짝 차이의 수학적 정의와 본 보고서의 실험 계약으로서, 실제 신뢰구간 결과는 not found.

| 판정 항목 | 제안 통과 조건(사전 고정된 한계 사용) |
|---|---|
| 품질 제약 개선 | $LCB(d_V)>\epsilon_V$; 미방출 또는 미판정 증가만으로 생긴 개선이 아니어야 함 |
| 양품 처리량 | $LCB(d_G)\ge-\delta_{TH}$ |
| 전체 CT/납기 | $UCB(d_C)\le\delta_{CT}$, 고정 due cohort에 대한 정시율도 비열등 |
| 경제성 | 실제 재작업·폐기·용량·terminal 비용을 포함한 $UCB(d_J)\le\delta_J$; 목표가 순비용 절감이면 $UCB(d_J)<0$ |
| 강건성 | 사전 보류한 각 중요 믹스/부하, 현실적인 비용·처분·고장 범위에서 위 조건 만족 |
| 장부와 품질 규정 | 시계/재작업/폐기/물량 불변성 통과; 미승인 특채, 위험 미래정보, 사양 완화 없음 |

기각(또는 채택 보류)의 구체적 사례:

1. violation-only 모형에서는 감소하지만 hold/rework/scrap을 활성화하고 재작업의 공유 용량을 점유시키면 B의 개선이 사라진다.
2. 위반율이 내려가도 입구 미방출·종료 WIP·미처리 수요가 늘어나 good throughput 또는 경제 조건을 위반한다.
3. 개발 믹스에서만 성능이 좋고 holdout 제품 믹스에서 비열등 조건을 위반한다.
4. 평균은 개선 방향이지만 paired CI가 개선/비열등 한계를 확인하지 못한다. 실패라고 단정하기보다는 채택 보류하고 불확실로 표시한다.
5. 비현실적으로 무상 재작업, 무상 hold, 설비 무제한 또는 제약 시간이 리셋되는 계산 오류에 성능이 의존한다.

반드시 두 모드를 실행한다: M0=위반 표시만 하는 논문 재현용(양산 주장 금지), M1=실제 처분·용량·비용 켜짐(최종 판정). M0의 숫자를 M1 결과로 바꾸어 쓰지 않는다. 특히 M1의 비용·양품·위반 감소가 함께 견디는 경우에만 정책을 채택한다. 실제 TAKT holdout 결과: not found(본 작업에서 실행하지 않음).

### 6.4 최소 단위 테스트(제안, 숫자는 합성 예시)

| 테스트 | 입력/기대 |
|---|---|
| 정확한 한계 | anchor=100, Q=60초, target=160 → 준수; target=161 → 위반 1초 |
| 절대시각 이동 | 위 모든 시각에 1000초 더해도 결과 동일. PySCFabSim 정적 결함 후보 검증 |
| 비인접 제약 | A→D의 anchor 이후 중간 B/C 처리·운반·배치시간 포함 |
| 중첩 | A→D 및 B→C를 동시에 생성, B→C 충족 후 A→D 유지 |
| 시작/완료 이벤트 | start-start vs end-start에서 차이가 선행 처리시간과 일치(고정 처리시간) |
| 보류 | Qtime 진행 중 hold 30초도 경과에 포함. 안전 영역에서 해당 링크가 미발동인지 구분 |
| 미완료 | target 없음, H가 deadline보다 늦으면 초과 이벤트가 한 번 존재 |
| 폐기 | 초과→hold→scrap 후 동일 로트 양품 생산/dispatch 불가; 이전 비용 보존 |
| 재작업 | 초과→hold→승인된 reset_visit로 실제 재진입, 관련 자원시간 증가, 시계 갱신 조건·최초 위반 보존 |
| 배치/셋업 | 설비 선택/예약 순간이 아닌 명세상 물리 공정 시작에서 target 판정 |
| 고장/PM | 계획 후 고장 발생 시 예약 보장 실패 가능; 실제 처분 흐름 검증 |
| 스냅숏 | 활성 링크/hold/타이머·RNG 상태 포함 save/restore 후 같은 이력 |
| 비교군 조작 | Never release는 위반 수 감소하더라도 고정 수요의 양품·경제 지표로 기각 |

## 7. 근거 목록, 조사 제한, 구현 우선순위

원문 및 공식 자료(각 항목의 세부 주장과 숫자는 위에 URL을 연결했음):

| ID | 서지 및 URL | 확인 수준 |
|---|---|---|
| S1 | Jennifer K. Robinson, Richard Giglio (1999), Capacity Planning for Semiconductor Wafer Fabrication with Time Constraints between Operations, WSC. https://informs-sim.org/wsc99papers/127.PDF | 논문 텍스트 §3–5 |
| S2 | Andreas Klemmt, Lars Mönch (2012), Scheduling Jobs with Time Constraints between Consecutive Process Steps in Semiconductor Manufacturing, WSC. https://informs-sim.org/wsc12papers/includes/files/inv171.pdf | 논문 텍스트, §2 스크린샷 |
| S3 | Denny Kopp, Michael Hassoun, Adar Kalir, Lars Mönch (2020), SMT2020—A Semiconductor Manufacturing Testbed, IEEE TSM 33(4) 522–531. https://doi.org/10.1109/TSM.2020.3001933 ; https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ | 기관 서지/초록 및 공개 데이터 |
| S4 | Kopp, Hassoun, Kalir, Mönch (2020), Integrating Critical Queue Time Constraints into SMT2020 Simulation Models, WSC 1813–1824. https://doi.org/10.1109/WSC48552.2020.9383889 ; https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf | 전문 텍스트와 표 |
| S5 | Alexandre Lima, Valeria Borodin, Stéphane Dauzère-Pérès, Philippe Vialletelle (2019), Sampling-based release control of multiple lots in time constraint tunnels, Computers in Industry. https://doi.org/10.1016/j.compind.2019.04.014 | 초록/서지; 본문 재개방 제한 |
| S6 | 같은 저자들 (2020 online), A sampling-based approach for managing lot release in time constraint tunnels in semiconductor manufacturing, International Journal of Production Research. https://doi.org/10.1080/00207543.2020.1711984 ; https://biopen.bi.no/bi-xmlui/bitstream/handle/11250/2637317/Lima-Borodin-DauzerePeres-Vialletelle.pdf?sequence=5 | 저자 승인 원고 및 산업 인스턴스 표 |
| S7 | Harel Yedidsion, Prafulla Dawadi, David Norman, Emrah Zarifoglu (2022), Deep Reinforcement Learning for Queue-Time Management in Semiconductor Manufacturing, WSC. https://www.informs-sim.org/wsc22papers/333.pdf | 전문 텍스트, Table 1 및 실험 방법 |
| S8 | Donguk Kim, Byeongseon Lee, Sangchul Park (2023), Queue Time Prediction Methodology in Semiconductor Fab, WSC. https://www.informs-sim.org/wsc23papers/181.pdf | 본문 텍스트, 접근 범위 내 모델 비교 |
| S9 | Marvin Carl May, Jan Oberst, Gisela Lanza (2024), Managing product-inherent constraints with artificial intelligence: production control for time constraints in semiconductor manufacturing, JIM 35, 4259–4276. https://link.springer.com/article/10.1007/s10845-024-02472-6 | 공개 전문, 산업 자료 설명 |
| S10 | João Cortez, Critical Manufacturing, Advanced MES Capabilities for Semiconductor Front-End Manufacturing, p.15. https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf | 공급사 기술 문서, 독립 표준/사양 아님 |
| S11 | INFICON, Managing Time Constraints between Process Steps in Wafer Fabs. https://www.inficon.com/en/news/managing-time-constraints-between-process-steps-in-wafer-fabs | 공급사 실무 설명 |
| S12 | Benjamin Kovács, Pierre Tassel, Ramsha Ali, Mohammed El-Kholany, Martin Gebser, Georg Seidel (2022), A Customizable Simulator for Artificial Intelligence Research to Schedule Semiconductor Fabs, ASMC. https://doi.org/10.1109/ASMC54647.2022.9792520 ; https://github.com/prosysscience/PySCFabSim-release | 기관 서지와 소스 직접 확인 |
| S13 | Kovács, Tassel, Gebser, Seidel (2022), A Customizable Reinforcement Learning Environment for Semiconductor Fab Simulation, WSC. https://informs-sim.org/wsc22papers/270.pdf | 논문 텍스트 검색 결과 |
| S14 | Lee, Song, Chang, Park (2022), SMAT2022. https://github.com/kwoo-lee/SMAT2022/blob/main/README.md | 저장소 README, 논문 DOI not found |
| S15 | Kim R. Dean, Daniel A. Miller, Ronald A. Carpio, John S. Petersen, Georgia K. Rich (1997), Effects of Airborne Molecular Contamination on DUV Photoresists, J. Photopolymer Sci. Technol. 10(3),425–443. https://doi.org/10.2494/photopolymer.10.425 | 출판사/SEMATECH 저자 연구 초록 |
| S16 | Seok-Ho Hwang, Jae-Chang Jung (2000), Post-exposure delay stability for 193 nm single-layer photoresist: Solvent effect, J. Polym. Sci. B 38,148–153. https://onlinelibrary.wiley.com/doi/abs/10.1002/%28SICI%291099-0488%2820000101%2938%3A1%3C148%3A%3AAID-POLB18%3E3.0.CO%3B2-U | 출판사 검색 텍스트/초록 |

조사 제약: 여러 공개 PDF의 스크린샷 요청이 cache miss로 실패했으므로 해당 결과는 접근 가능한 전문 텍스트/표로 검토했다. Klemmt 2012의 시간 제약 분류 페이지는 이미지로도 확인했다. Lima 2019와 Hwang 2000 출판사 페이지의 일부 재개방이 제한됨을 표에 명시했다. 실제 산업 trace 전체와 양산 공정별 승인 제한·경제계수, SMT2020 원본과 PySCFabSim 변환의 구간 개수 차이 원인, 우리 정책의 홀드아웃 수치: not found. 소스 감사는 공개 master의 정적 분석이다. 외부 시뮬레이터 및 TAKT 본체를 실행하지 않았으며 공개 연구 숫자는 재현 실험의 목표이지 우리 시스템의 실측 결과가 아니다.

구현 순서 제안: (1) 로트별 방문/attempt 및 복수 time link의 절대시계와 장부, (2) hold→승인 처분→자원 재진입/폐기, (3) 동일 품질 정책의 FIFO와 CQT-aware gate, (4) 공개 LVHM/HVLM 및 AMHS 테스트, (5) 보류 믹스의 비용/양품까지 포함한 짝 비교, (6) AMS에 위험·레버·경제성 연결. 최적화 전에 시계와 물량 장부를 검증하는 순서는 본 보고서가 선택한 설계 권고다.

## 8. 최종 권고 → 근거 매핑

| TAKT/AMS 권고 | 지원 근거(원문 URL) |
|---|---|
| 로트별 재진입 방문 ID 및 복수 max-lag, 기준 이벤트 명시 | https://informs-sim.org/wsc12papers/includes/files/inv171.pdf ; https://doi.org/10.1080/00207543.2020.1711984 |
| CQT 입구 safe wait와 품질 hold를 분리; 절대 마감과 실제 잔여시간 기록 | https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf ; https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf |
| 위반은 품질 처분으로 연결, 재작업 경로와 추가 설비 부하/폐기 양품손실을 장부에 반영 | https://informs-sim.org/wsc99papers/127.PDF ; https://doi.org/10.1016/j.compind.2019.04.014 |
| 모델 CQT 1–24 hr을 연구 데이터로만 사용; 양산 시간 사양은 별도 승인 | https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_LVHM ; https://doi.org/10.2494/photopolymer.10.425 |
| QTC 시계·콜백·FIFO 의미를 원본 코드에서 감사하고 단위 시험 | https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/instance.py ; https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/dispatching/dispatcher.py |
| SMT2020/SMAT2022를 각각 reentrant 및 AMHS 공개 시험 입력으로 사용 | https://doi.org/10.1109/TSM.2020.3001933 ; https://github.com/kwoo-lee/SMAT2022/blob/main/README.md |
| 확률/슬랙 기반 gate 및 저비용 평가; 관측과 미래 예측 분리 | https://doi.org/10.1080/00207543.2020.1711984 ; https://doi.org/10.1007/s10845-024-02472-6 ; https://www.informs-sim.org/wsc23papers/181.pdf |
| 보류 믹스에서 FIFO와 gate/dispatch를 분리 비교; 재작업·용량·양품·terminal 비용 반영 후 개선이 사라지면 기각 | https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf ; https://www.informs-sim.org/wsc22papers/333.pdf ; https://informs-sim.org/wsc99papers/127.PDF |
