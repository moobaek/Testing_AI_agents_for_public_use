---
id: Q134-webgpt
question_id: Q134
domain: logistics
source: webgpt
title: 끌어당기기 통제(CONWIP · POLCA · 간반) — 운송 용량이 모자란 다단계 공급에서
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q134 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q134 연구 보고서 — 운송 용량이 제한된 다단계 공급망에서 CONWIP·POLCA·Kanban의 WIP 상한은 흐름을 균형화하는가, 아니면 상류를 굶기는가?

조사일: 2026-11-28. 일반 웹 검색으로 생산통제 원전, 수리적 관계, 자동차 물류 사례, 비교 시뮬레이션, 공개 코드 및 실험 방법을 조사하였다. 딥리서치 도구는 사용하지 않았다.

## 0. 결론 및 판정

**결론: 둘 다 가능하다. WIP 상한은 과잉 투입과 대기열을 제한하는 수단이지, 생산능력 또는 운송능력을 만들어 내는 수단은 아니다.** 필요한 부품이 모두 모여야 가동되는 조립 네트워크에서는 총량 상한만으로 분기별 균형을 보장하지 못한다. 너무 낮은 상한은 실제 자재 부족뿐 아니라 카드 부족에 따른 조기 유휴(premature idleness)를 유발할 수 있다. 근거: Hopp & Spearman (2004), https://doi.org/10.1287/msom.1030.0028 ; Takahashi et al. (2005), https://doi.org/10.1016/j.ijpe.2004.06.003 ; Thürer et al. (2017), https://doi.org/10.1016/j.jmsy.2017.05.006 .

특히 이번 문제에 직접 연결되는 두 가지 근거는 다음과 같다.

- Ciemnoczolowski & Bozer (2013), 단일 운반차의 순환 공급 모델: 안정적인 시스템에서도 카드 수와 운반차의 물리적 적재능력이 작업장 starvation에 큰 영향을 미쳤다. https://doi.org/10.1080/00207543.2012.656331
- Suri & Krishnamurthy (2003), POLCA 설계 보고서: 조립 공정에서 다른 부품이 부족하여 기존 카드가 묶이면, 아직 가동 가능한 생산능력이 있더라도 다른 작업이 막힐 수 있음을 명시하고 한정된 안전 카드를 제안하였다. https://qrm.engr.wisc.edu/wp-content/uploads/sites/4/2022/09/how-to-plan-and-implement-POLCA.pdf

**TAKT 적용 권고: 전역 CONWIP, 품목·수취처별 Kanban, 공정쌍별 POLCA를 각각 분리하여 비교한다. 조립 완성에 필요한 부족 부품의 흐름을 보호하는 동기화·예외 팔을 별도로 검증한다. 차량/도크의 물리적 제약은 카드로 대체하지 않는다.** 이는 문헌을 바탕으로 한 연구 가설이며, TAKT에서 우월함을 확인한 결과는 아니다.

| 구분 | 판정 |
|---|---|
| 확립된 관계 | 동일 경계·단위에서 Little의 법칙과 카드 보존식; 운송 용량에 따른 처리율 상한 |
| 조건부 연구결과 | 적정 WIP 제한의 대기시간 감소, 국소/전역 카드의 상대 성능, 동기화 CONWIP 및 POLCA 예외의 효과 |
| 실무 지침 | Toyota의 카드 계산식 및 POLCA 초기 카드 산정식, 안전 카드·여유능력 지침 |
| 미확립 | 5개 TAKT 판 각각의 최적 카드 수, 공장 간 도로 운송을 포함한 세 방법의 보편적 순위, 실제 자동차 조립 OTIF 개선률: not found |
| 현재 결정 | 즉시 채택하지 않고 계측 및 사전등록 비교 실험부터 수행할 것을 권고 |

## 1. 조사 범위와 프로젝트 전제

### 1.1 연구 질문의 경계

공급자 → 허브 → 부품 공장 → 조립 공장으로 이동하는 자재와, 유한 차량·도크·공장 처리능력을 갖는 다단계 네트워크를 대상으로 한다. 대상은 생산 작지 투입, 재보충 요청, 차량 출발, 입고, 조립 소비의 결합 문제다. 단순한 직렬 제조라인이나 공장 내 AGV/견인차 연구는 메커니즘의 참고 근거로 활용하되, 공장 간 장거리 물류 실증과 구별한다.

내부 자료(00-PROJECT-BRIEF.md, 2026-11-28, 프로젝트 제공 자료로 공개 URL 없음): Leipzig 기준 24,780틱(30초/틱, 206.5시간, 약 8.604일), 다른 판은 각 판에 설정된 기간을 사용한다. 라인이 비어 있고 작지가 존재하며 모든 BOM 부품이 확보된 때에만 배치 생산이 시작된다. 재고는 공장×품목 수량이며 입고 이후 물리 로트 식별이 없다. 장부는 정지, 지각, 차량 비용, 재고 보유 비용 등을 포함한다. 이 자료의 관측값은 내부 잠정치이며 외부 논문 검증값이 아니다.

내부 자료에서 Leipzig 총비용의 약 54%가 정지, 약 32%가 지각이고, 29대의 차량으로 빈 복귀를 제거한 15짝 비교에서 정시율 +3.06%p, 총비용 +3.27%이며 비용 차이 구간은 [-2.31,+8.82]%였다. 즉, 단순 운송시간 절감이 곧 총비용 개선을 의미하지 않았다. 이 수치로 카드의 효과를 추정하지 않는다. 출처: 위 프로젝트 제공 자료.

### 1.2 근거의 등급과 접근 범위

A: 정리 또는 명시된 가정 아래의 수학 관계. B: 실제 데이터를 이용한 연구/현장 사례 또는 검증된 사례 기반 시뮬레이션. C: 합성 시뮬레이션/제한된 사례. D: 개발자 보고서·실무 설계 지침. P: 본 보고서가 제안하는 TAKT 모델·시험 설정. 같은 논문도 주장별 등급이 다를 수 있다. 검색은 CONWIP 원전, POLCA card sizing/starvation, kanban/milk-run capacity, assembly synchronization, automotive divergent lines, 공개 simulation benchmark 및 terminating simulation output analysis를 중심으로 수행했다. 모든 데이터가 공개된 체계적 메타분석은 아니다. 일부 출판사 페이지의 403/429 오류로 저자 저장소·공개 PDF·출판사 초록을 구분하여 사용하였다. PDF 화면 확인도 일부 실패하였으나 접근 가능한 추출 본문을 확인하였다. 원문 표를 읽지 못한 비교 연구의 구체 수치는 not found로 남긴다.

## 2. (a) 의사결정의 운영적 정의

### 2.1 무엇을 제한하는가

i,j: 공장/작업 셀, k: 품목, e=(i,j): 방향성 공급 링크, o: 작지, t: 틱, H: 종료 틱, v: 차량. 서로 다른 품목 개수의 단순 합으로 WIP를 비교하지 않는다. 다음 세 종류의 경계를 명시한다(제안 P; 카드 개념 출처 https://doi.org/10.1287/msom.1030.0028 및 https://doi.org/10.1080/00207549008942761).

| 상태 | 단위 | 제어상의 의미 |
|---|---|---|
| I[j,k,t] | 양품 개수 | j의 사용 가능한 실제 재고, 예약분 제외 여부 명시 |
| P[i,k,t] | 개수 | 공정 중인 물량 |
| F[i,k,t] | 개수 | 생산 완료 후 출하 가능한 물량 |
| X[e,k,t] | 개수 | 운송 중·도크 입고 대기 중 물량; 하역 승인 전에는 소비 불가 |
| Q[e,k,t] | 개수 | 승인된 미출고 재보충량, 물리 재고가 아니라 채무/예약 |
| W[l,t] | 카드 또는 표준 작업량 | 루프 l에서 발급되어 아직 돌아오지 않은 신용량 |
| B[o,t] | 개수 | 고객 작지 미완료 수량(투입 전 대기 포함) |
| U[v,t] | 상태/틱 | 차량 이동·상하차·휴식·대기·가용 상태 |

CONWIP의 제한 대상은 시스템에 투입되어 아직 루프 완료 이벤트를 만나지 못한 작업, Kanban은 특정 품목·보충 루프에 속한 허가된 용기/물량, POLCA는 공정쌍의 작업량이다. 이미 출발한 트럭을 회수하거나, 입고한 자재를 상한을 맞추기 위해 폐기하는 의미가 아니다. 카드와 재고는 별개 원장에 기록한다.

### 2.2 실제 결정과 당시 가용 정보

의사결정 시점은 외생 작지 도착, 배치 시작/완료, 카드 반환, 보충 신호, 차량 가용·도크 가용, 입고/소비 이벤트 또는 다음 틱이다. 결정함수 π는 시점 t에 관측된 상태 S_t와 이미 공개된 일정만 사용한다. 미래 난수, 실제 미래 이동시간, 미공개 주문·고장, 종료 이후 정답은 사용하지 않는다.

| 결정 | 당시 알 수 있는 정보 | 허용 제어 |
|---|---|---|
| 생산 투입 | 현재 승인된 작지, 공정·재고·BOM, 카드 잔여량 | 발급/보류, 작업 선택 |
| 재보충 | 실재고, 이미 주문/운송 중 물량, 소비신호, 공개 수요 | 품목과 수량, 중복 요청 차단 |
| 차량 배차 | 요청 큐, 적재능력, 위치, 법정 운행·휴식, 도크, 추정 ETA | 적재와 경로 선택, 우선순위 |
| 조립 시작 | 현재 자재의 동시 가용성, 라인, 공개 작지 | 정상 물리적 가동 여부 |
| 예외 카드 | 카드 점유 상태, 관측된 부족·정체·대기 이유 | 한정된 추가 승인, 추적·회수 |

원전의 승인 개념: Spearman et al. (1990), https://doi.org/10.1080/00207549008942761 ; Suri & Krishnamurthy (2003), https://qrm.engr.wisc.edu/wp-content/uploads/sites/4/2022/09/how-to-plan-and-implement-POLCA.pdf . TAKT의 시간·데이터 구조에 맞춘 표의 구체 결정 시점은 P.

### 2.3 카드 수불과 재고 수불의 불변식

루프 l의 카드 상한 K_l, 사용 중 카드 W_l, 가용 카드 A_l=K_l−W_l. 신규 투입이 c_l(o)장 필요하면 A_l≥c_l(o)일 때만 발급한다. 발급·반환량을 각각 u_l(t), r_l(t)라 두면

$$W_l(t+1)=W_l(t)+u_l(t)-r_l(t),\qquad 0\le W_l(t)\le K_l.$$

안전 카드 E_l을 쓰는 팔은 정규 카드와 별도 식을 두어 W_l≤K_l+E_l을 검증한다. 카드의 단위는 1개 작지, 1용기 또는 표준 작업량 중 하나를 사전 고정하고 전환 계수를 기록한다. 식은 카드 보존을 수학화한 P이며 원리의 근거는 위 두 원전이다.

품목 k의 공장 i 재고 보존식(제안 P):

$$I_{ik}(t+1)=I_{ik}(t)+R_{ik}(t)+Y_{ik}(t)-S_{ik}(t)-C_{ik}(t)-D_{ik}(t).$$

R은 실제 입고, Y는 생산 양품 산출, S는 실제 출고, C는 실제 소비, D는 불량/폐기 개수. 운송 중 재고는 출고에서 증가하고 입고에서 감소한다. 모든 항은 [개/틱 구간]이다. 승인만으로 R 또는 Y를 올리지 않는다.

조립 제품 p의 배치 크기를 b_p[완성품 개/배치], BOM 계수를 a_kp[부품 개/완성품 개]라 하면

$$\text{ready}_p(t)=\mathbf1\{I_{jk}^{free}(t)\ge a_{kp}b_p,\ \forall k:a_{kp}>0\}.$$

라인·작지 조건도 만족해야 배치가 시작된다. 병목 부족은 단순 총재고가 아니라 최소 완성 키트 수로 측정한다.

$$M_p(t)=\min_{k:a_{kp}>0}\left\lfloor I^{free}_{jk}(t)/a_{kp}\right\rfloor.$$

여러 조립품이 공유하는 재고는 동시에 같은 물량을 예약하지 않도록 실제 배정 상태에서 계산한다. 키트 수는 진단용이지, 물리 로트의 추적은 아니다. 조립 분기 동기화의 문헌 근거: https://doi.org/10.1016/j.ijpe.2004.06.003 .

## 3. (b) 표준 방법 및 방정식

### 3.1 공통 물리: Little의 법칙, 병목, 상한의 효과

John D. C. Little (1961), A Proof for the Queuing Formula: L = λW, Operations Research 9(3), 383–387. 정상성 등 명시 가정 아래 다음 관계를 증명했다: https://doi.org/10.1287/opre.9.3.383 .

$$\overline W=\lambda\,\overline{CT}.$$

W는 경계 안 평균 작업 수 [작업], λ는 안정 상태의 처리율 [작업/틱], CT는 경계 안 평균 체류시간 [틱/작업의 체류]. 단위를 통일한다. 이는 상한 K를 낮추면 처리율이 동일하다는 보장이 아니라 처리율이 유지될 때 체류시간이 짧아지는 관계다.

Spearman & Hopp (1998), Teaching Operations Management from a Science of Manufacturing, Production and Operations Management 7(2), 원문 https://citeseerx.ist.psu.edu/document?doi=d06f4fd51dff3c73e33f9919c6c6411c31e27e4d&repid=rep1&type=pdf . 변동이 없고 단일 흐름·폐쇄 직렬계의 이상적 최선 성능:

$$W_0=r_b T_0,\qquad TH_{\rm best}(w)=\min(w/T_0,r_b),$$
$$CT_{\rm best}(w)=\max(T_0,w/r_b).$$

r_b는 병목 최대 처리율 [작업/틱], T_0는 빈 시스템에서 대기 없이 지나는 원시 처리시간 [틱], w는 해당 경계의 일정한 작업 수 [작업], W_0는 이상적 임계 WIP다. 운송을 경계에 넣을 경우 필수 이동·하역 시간도 T_0에 포함하고 경계 전체 병목을 찾는다. 분기 조립, 여러 SKU, 무한하지 않은 수요, 차량 공동 사용에는 이 식을 최적 카드의 공식으로 직접 적용하지 않는다.

유한 기간 H에서는 완료한 작업의 평균 체류시간만 사용하면 초기·미완료 작업을 놓친다. 정확한 표본 경로 점유식(P, Little 법칙의 면적 해석)은

$$\sum_{t=0}^{H-1} W(t)=\sum_o \max(0,\min(C_o,H)-\max(r_o,0)),$$

여기서 r_o는 해당 경계 진입시각, C_o는 퇴장시각(미퇴장은 ∞), tick 단위이며 각 작업 가중치가 동일하고 W(t)는 구간 [t,t+1)의 점유다. 가중 카드라면 우변에 해당 가중치를 곱한다. 완료자만 집계하지 않으며 초기 재고/작업의 잔류도 포함한다. 참고: Little (2011), Little’s Law as Viewed on Its 50th Anniversary, Operations Research, 공개 원문 https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf .

### 3.2 CONWIP (Constant Work In Process)

Spearman, Woodruff & Hopp (1990), CONWIP: a pull alternative to kanban, International Journal of Production Research 28(5), 879–894. DOI https://doi.org/10.1080/00207549008942761 ; 공개 읽기용 원문 https://sjharchives.sclhealth.org/digital/api/collection/p17090coll25/id/417/download .

공정별 카드가 아니라 정해진 전체 흐름의 총 작업을 통제한다. 완료하면 카드가 입구로 돌아가고 백로그에서 다음 허가 가능한 작지를 선택한다. 특정 종류의 작업을 반복 생산해야 한다는 조건이 약하며 제품 선택 및 시퀀싱은 별도 문제다. 상한 K가 같아도 공급이 부족하거나 휴지 시점에는 실제 WIP가 K 미만일 수 있다.

TAKT용 구현(P):
- 공장 간 흐름에서 1카드를 조립 계획에 대응하는 1표준 배치 또는 표준 작업량으로 정의하고 BOM 전체를 충당하는 발주·예약 계획에 연결한다.
- 전체 물류 루프의 마지막 이벤트는 단순 트럭 출발이나 입고가 아니라 정의된 조립 배치 완료로 고정한다. 카드가 반환된 후 대기 중인 정상 수요를 승인한다.
- 재고에 로트 정체성이 없으므로 조립 배치와 upstream 부품 생산의 연결은 수량 할당 원장으로 구현한다. 이는 가상 귀속이며 실제 로트 추적이라고 주장하지 않는다.
- 전역 상한을 모든 종류의 부품 개수로 합산하는 대신 최종 배치 단위로 정규화한다. 공유 품목은 원장상 중복 귀속 금지. 이미 승인된 작지의 필수 보충을 신규 완성품 카드 요구로 중복 차단하지 않는다.
- 별도의 순수 운송 CONWIP(미완료 운송 요청 cap)는 생산 CONWIP와 동치가 아니다. 필요하면 별도 팔로 둔다.

동기화 CONWIP: Takahashi, Myreshka & Hirotani (2005), Comparing CONWIP, synchronized CONWIP, and Kanban in complex supply chains, International Journal of Production Economics 93–94, 25–40, https://doi.org/10.1016/j.ijpe.2004.06.003 . 서로 다른 분기 리드타임을 고려한 발주 시점 조절을 비교하여 재고 감소가 가능한 조건을 제시했다. 본 논문의 구체 수치 표 원문은 not found(출판사 본문 접근 제한, 공개 초록과 본문 발췌 확인).

TAKT용 단순 동기화 구현(P, 논문 원식의 재현이라고 주장하지 않음):

$$\tau_{o,k}^{plan}=\max(r_o,\ d_o-\widehat L_{o,k}-\widehat L_{asm,o}),$$

d_o는 작지 납기, r_o는 공개/승인 가능 시작 시점, Lhat_o,k는 해당 품목 준비·생산·운송·도크까지 추정 소요 틱, Lhat_asm,o는 조립 예상 소요 틱. τ가 빠른 느린 분기를 먼저 요청하고 나머지 분기의 입고를 맞춘다. 추정치가 과거 관측 또는 현재 공개 일정에서만 나온다는 조건을 적용한다. 예상 분기가 불가능하면 작지를 삭제/보류하여 지표 분모에서 빼지 않고 위험 플래그를 남긴다.

### 3.3 Kanban (품목별 재보충)

Sugimori, Kusunoki, Cho & Uchikawa (1977), Toyota production system and Kanban system Materialization of just-in-time and respect-for-human system, International Journal of Production Research 15(6), 553–564. DOI https://doi.org/10.1080/00207547708943149 ; 공개 읽기용 본문 https://www.tandfonline.com/doi/pdf/10.1080/00207547708943149 .

원문은 운반 Kanban과 생산 Kanban을 구분하고, 후공정이 자재를 사용하면 전공정 재보충이 연쇄적으로 허가되는 구조를 설명한다. 원문 p.561의 카드 산정식:

$$y=\frac{D(T_w+T_p)(1+\alpha)}{a}.$$

y [카드 수], D [부품 개/시간], T_w [카드 대기시간], T_p [처리시간], a [개/용기], α [무차원 정책 변수]. 논문의 당시 지침은 a가 일일 필요량의 10% 이하, α가 10% 이하이다. 이는 당시 Toyota 공장 맥락의 지침이며 도로 운송을 포함한 TAKT의 보편 한계가 아니다. 수요 증가에도 카드 수가 고정되면 리드타임 개선이 없을 경우 초과근무 또는 라인 정지가 생길 수 있다고 원문은 설명한다.

TAKT 확장(P):

$$K_{e,k}^{(0)}=\left\lceil \frac{\widehat D_{e,k}\widehat L_{e,k}(1+\alpha_{e,k})}{a_{e,k}}\right\rceil.$$

Lhat은 보충 신호 → 실제 사용 가능 입고까지의 전체 예상 소요시간, 즉 신호 대기·생산/피킹·배차 대기·주행·도크를 포함한다. 모든 시간은 tick으로 정규화한다. 원문의 실무식을 운송 환경에 맞게 확장한 것이며, 표준 확률 서비스 수준 보장식은 아니다.

단일 통합 전자카드 팔의 경우 카드 1장은 일정 수량의 부품을 하나의 수취처에 보충하는 권리다. 초기 카드가 실재고·운송 중·주문 중·빈 카드 상태로 분할되고, 소비 이벤트가 해당 카드의 다음 재보충 요청을 발생시키며, 동일 카드가 동시에 두 운송에 쓰이지 않는다. 부분 소비는 누적하여 용기 수량에 도달할 때 신호를 발생시키거나 사전등록한 부분 용기 규칙을 따른다. 두 카드식의 경우 생산 및 운반 루프를 분리하고 중복 물량 귀속을 방지한다.

확률적 대안(P)은 훈련 시 관측한 보호기간 동안의 소비량 Z [개]를 사용하여

$$K_{e,k}^{(q)}=\left\lceil Q_q(Z_{e,k})/a_{e,k}\right\rceil,\qquad Q_q(Z)=\inf\{z:P(Z\le z)\ge q\}.$$

q는 설계 분위수이며 공급 부족과 운송 대기를 포함한 실제 조립 OTIF의 보장값이 아니다. 품목별 서비스 수준을 조립 전체 서비스 수준과 같게 놓지 않는다. 운송 과부하 시에는 리드타임이 상한에 내생적으로 변하므로 이 초기값으로 고정 성능을 추정할 수 없다. 운송 안정성 근거: https://doi.org/10.1080/00207543.2012.656330 ; https://doi.org/10.1080/00207543.2012.656331 .

### 3.4 POLCA (Paired-cell Overlapping Loops of Cards with Authorization)

Suri & Krishnamurthy (2003), How to Plan and Implement POLCA: A Material Control System for High-Variety or Custom-Engineered Products, University of Wisconsin–Madison Center for Quick Response Manufacturing, Technical Report, May 2003. 원문 https://qrm.engr.wisc.edu/wp-content/uploads/sites/4/2022/09/how-to-plan-and-implement-POLCA.pdf . 관련 저널: Planning and implementing POLCA, Production Planning & Control (2009), https://doi.org/10.1080/09537280903034297 .

POLCA 카드가 나타내는 것은 특정 SKU의 재고 보충이 아니라 다음 셀 방향으로 작업을 내보낼 수 있는 승인 신호다. A→B→C 흐름에서 A/B 카드는 A 작업 시작 전에 붙고 B 작업 완료 후 다음 셀로 넘어갈 때 A에 반환된다. B/C 카드도 B 진입 후 B에서 작업 시작하기 전에 필요하므로 두 루프가 겹친다. 상위 일정의 작지 허가 일자와 카드 가용성이 동시에 충족되어야 한다. 제품 다양성에 따라 카드가 여러 작업을 공유할 수 있다.

원전 p.8의 산정식:

$$N_{A/B}=(LT_A+LT_B)\frac{NUM_{A,B}}{D}.$$

LT_A, LT_B [일]은 각 셀의 평균 리드타임(대기 포함), NUM_A,B [표준 작업량/계획기간]은 두 셀을 통과하는 수요, D [일]은 기간, N은 카드 수. 실제 수는 정수로 결정한다. 작업량 quantum을 표준 용기 또는 표준 작업시간으로 일관되게 정의한다.

공장 간 이동을 명시하는 확장(P; 원전에는 셀 LT 기반 식이 있고, 이동·회송 포함 식은 다른 적용 논문에서도 보고됨: https://www.mdpi.com/2071-1050/13/6/3452 ):

$$N_{i/j}^{(0)}=\left\lceil\frac{NUM_{i,j}}{D}(LT_i+MT_{ij}+LT_j+RT_{ji})(1+s)\right\rceil.$$

MT_ij는 이동·입고까지 [일], RT_ji는 카드의 논리 반환시간 [일], s는 추가 여유율. 전자 카드의 RT는 실제 통신·처리 지연만 반영한다. LT_i,j에 MT가 이미 포함되어 있으면 중복 가산하지 않는다.

공장 네트워크에서 POLCA 루프를 겹치게 하려면, 구성품 A/B 카드가 부품 출하에서 끝나는 것이 아니라 B의 해당 작업 완료까지 남는 원전 의미를 구현해야 한다. 분기 합류에서는 부족한 다른 품목 때문에 카드가 회수되지 않을 수 있다. 카드만으로 조립부품 수량이나 트럭 슬롯이 확보되지는 않는다.

실무 안전 카드: Suri & Krishnamurthy 원전 pp.9–10은 다른 부품의 공급 부족 때문에 기존 카드가 붙은 작업이 막히면 안전 카드로 교체하고 정상 카드를 반환하며, 부족 해소 후 해당 안전 카드를 회수하는 방법을 제시한다. 통상 10%라는 설계 지침을 보고했으며 상시 부족을 숨기는 용도가 아니다. Thürer et al. (2017)은 별도 starvation avoidance(SA) 카드를 통해 다른 셀의 카드 한계가 원인이 된 조기 유휴를 완화하는 시뮬레이션을 수행했다. https://doi.org/10.1016/j.jmsy.2017.05.006 ; https://eprints.lancs.ac.uk/id/eprint/86290/1/JMS_Manuscript_May_2017.pdf .

두 예외의 차이: 안전 카드는 부품 부족으로 묶인 카드의 교체, SA 카드는 실제 처리 가능한 작업이 있는데 카드 제한으로 굶는 셀에 추가 투입. TAKT에서는 각각 독립 이벤트로 기록한다. 카드 상한 예외는 법정 운행시간, 차량 용량, 도크/재고 물리 제한을 해제하지 않는다.

## 4. 왜 균형과 starvation이 동시에 가능한가?

### 4.1 메커니즘

Pettersen & Segerstedt (2009), Restricted work-in-process: A study of differences between Kanban and CONWIP, International Journal of Production Economics 118(1), 199–207, https://doi.org/10.1016/j.ijpe.2008.08.043 . 다섯 확률적 생산시설의 제한 재고 비교에서 동일 최대 WIP라면 CONWIP의 처리율이 더 높았지만 체류시간도 더 길 수 있었고, 동일 실현 평균 WIP 및 변동 조건에서는 평균 산출률이 같았다고 보고했다. 따라서 최대 WIP와 실현 WIP를 함께 비교해야 한다. 연구는 실제 카드 운영 전체가 아닌 재고 상한 비교였다.

Thürer, Stevenson & Protzman III (2016), Card-based production control: a review of the control mechanisms underpinning Kanban, ConWIP, POLCA and COBACABANA systems, Production Planning & Control 27(14), 1143–1157, https://research.lancaster-university.uk/en/publications/card-based-production-control-a-review-of-the-control-mechanisms-/ . 카드 루프 구조, 품목 특성, 경로/처리시간 변동, 재고로 공정 분리 여부가 선택에 중요하며 일부 Kanban 비판이 생산 Kanban이 아닌 WIP Kanban에만 해당함을 지적한다. 이것은 문헌 종합 근거로 사용하며 1차 효과 추정으로 사용하지 않는다.

| 상황 | 원인과 예상 결과(문헌에 근거한 P) |
|---|---|
| 상류 과잉 생산·하류 대기 | 적정 카드 제한은 불필요한 추가 투입을 보류할 수 있음 |
| 총 WIP 충분, 특정 부품 없음 | 전역 CONWIP만으로는 분기 균형과 조립 완성을 보장하지 못함 |
| 국소 카드가 묶임 | 실제 유휴능력과 투입 가능한 작지가 있어도 작업이 차단될 수 있음 |
| 빈 트럭 없음·도크 포화 | 보충 카드가 있어도 이동·입고 불가, 실물 starvation 가능 |
| 상류에 카드 없음, 수요도 없음 | 의도된 유휴; 자재 부족 또는 조기 유휴와 구별 |
| 상류 자재는 충분, 카드만 없음, 후공정 위험 | 제어 때문에 발생한 조기 유휴 후보; 동기화 또는 한정 SA의 대상 |
| 트럭이 한 품목을 대량 배송 | 다른 품목이 부족하면 조립 완성량이 늘지 않음 |

근거: https://doi.org/10.1016/j.ijpe.2004.06.003 ; https://doi.org/10.1016/j.jmsy.2017.05.006 ; https://doi.org/10.1080/00207543.2012.656331 .

### 4.2 운송의 물리적 제한

Bozer & Ciemnoczolowski (2013), Performance evaluation of small-batch container delivery systems used in lean manufacturing – Part 1: system stability and distribution of container starts, International Journal of Production Research 51(2), 555–567, https://doi.org/10.1080/00207543.2012.656330 . 순환 공급에서 운반차 물리 용량과 운전자 시간 활용의 두 안정성 조건을 도출했다. 이어 Ciemnoczolowski & Bozer (2013), Part 2: number of Kanban and workstation starvation, IJPR 51(2), 568–581, https://doi.org/10.1080/00207543.2012.656331 은 안정 조건에서 카드 수와 운반차 용량이 starvation에 더 큰 영향을 주는 결과를 보고했다(공개 출판사 초록 확인; 원문 분석식의 계수 및 수치 표 not found).

TAKT의 간략한 독립 검산식(P; 위 논문의 공식 자체는 아님):

$$\rho_{vol}=\frac{\sum_k d_k v_k}{m C_v/f_c^{-1}}=\frac{\sum_k d_k v_k\,T_c}{m C_v},\qquad \rho_{time}=\frac{\sum_h\lambda_h E[\tau_h]}{M}.$$

d_k [개/틱], v_k [용적/개], m [동일 순환에 배치된 차량 대수], C_v [용적/차량], T_c [틱/순환], f_c=1/T_c [순환/틱]. λ_h [유형 h 투어/틱], τ_h [차량 점유 틱/투어], M [가용 차량 대수]. 첫 식은 동일 순환 주기와 한정된 단순 배송 구조 가정 아래 수요 용적/공급 용적 비율이다. 두 번째 식은 시간 요구량/차량 시간 공급 비율이다. 장기 무제한 대기열과 외생 수요를 가정할 때 과부하가 지속되면 상한을 낮추어도 처리하지 못한 수요가 사라지지 않는다. 다만 노선·다종 화물·시간창·도크 제약을 가진 TAKT의 충분조건은 아니다. ρ가 1 미만이라도 동기화·확률적 변동·적재 조합 때문에 부족할 수 있다.

실제 적재 가능성은 각 차량 투어에서 다음을 각각 검사한다:

$$\sum_k x_{vk}m_k\le M_v,\qquad \sum_k x_{vk}v_k\le V_v,$$

x는 적재 개수, m_k[kg/개], v_k[m³/개], M_v[kg], V_v[m³]. 필요 시 실제 게임의 팔레트 슬롯/차종 제한도 적용한다. 차고지·빈 차량 이동·법정 휴식·상하차·도크 점유 등 실제 시간을 현재 운송 모델에서 그대로 계산한다.

### 4.3 분석적 반례: 총량으로 충분한가?

다음은 문헌 효과 수치가 아니라 **논리 검증용 합성 예제**다. 조립 1대에 A와 B가 각 1개 필요하다. A만 10개, B는 0개라면 총재고 10개지만 완성 키트는 0개다. A=5, B=5라면 같은 총량에서 5대분 키트가 된다. 한 트럭이 다음 틱에 A를 10개 더 가져와도 첫 상태의 완성량은 0이며 B를 하나 가져오면 한 대분이 가능하다. 단순 전역 cap의 충분성 가설은 이 반례로 부정된다. 다만 조립 배치별 전역 카드가 BOM을 일관되게 예약하는 구현은 별개의 가설이다. 연구 기반: Takahashi et al. (2005), https://doi.org/10.1016/j.ijpe.2004.06.003 .

또 다른 합성 예제: 하나의 루프가 120틱마다 4용기를 운송한다면 운송률 상한은 4/120용기/틱, 시간당 4용기다. 2개 용기가 동시에 순환하며 각 카드가 반환되기까지 최소 120틱이면 카드 자체의 상한은 시간당 2용기다. 수요가 시간당 3용기라면 차량 능력이 남아도 카드 때문에 부족하다. 4카드로 늘리면 카드 상한은 시간당 4용기가 되지만, 운송·도크 변동이 존재한다면 실제 부족 0을 보장하지 않는다. 근거의 일반 원리: https://doi.org/10.1287/opre.9.3.383 및 https://doi.org/10.1080/00207543.2012.656330 .

## 5. (c) 보고된 수치와 전이 가능성

수치는 공개 본문·표에 확인한 범위만 제시한다. 절대 카드 수를 서로 다른 공정·품목에 복사하지 않는다.

| 연구·근거 유형 | 확인한 수치 또는 결과 | 조건과 전이 한계 | 출처 |
|---|---|---|---|
| Sugimori et al. (1977), Toyota, D | α≤10%; 용기 용량≤일일 필요량 10% | 평준화된 수요와 작업 개선을 전제로 제시한 정책값. 공장 간 도로 운송에 그대로 적용 불가 | https://www.tandfonline.com/doi/pdf/10.1080/00207547708943149 |
| Spearman et al. (1990), C | 10개 작업센터, 처리시간 CV=0.5, 500기간 실행·초기 100 제외, 10짝 반복 비교 | 일반화된 제조라인의 push 대비 CONWIP 실험. 운송 공유 없음. 효과 크기 추정에 그래프 판독값 미사용 | https://sjharchives.sclhealth.org/digital/api/collection/p17090coll25/id/417/download |
| Suri & Krishnamurthy (2003), D/B | 필요 능력에 10–15% 여유 지침, 안전 카드 통상 10% | 저자 설계 지침, 확률 보증 아님. 차량 수 10–15% 추가 규칙으로 해석 금지 | https://qrm.engr.wisc.edu/wp-content/uploads/sites/4/2022/09/how-to-plan-and-implement-POLCA.pdf |
| 동일 보고서 Olsen Engineering 사례, B | 제품별 리드타임 22–68% 감소; 셀별 WIP·재고 75%~90% 초과 감소 | 다품종 기계부품 업체, 약 6개월에 걸친 도입 및 공정 개선 포함. 카드 단독 인과효과나 TAKT 예상 절감률 아님 | https://qrm.engr.wisc.edu/wp-content/uploads/sites/4/2022/09/how-to-plan-and-implement-POLCA.pdf |
| 동일 보고서 motor control center 사례, B | 7루프 총 227카드, 루프당 약 30카드; 추가 안전 카드 10% | 카드 quantum이 제품 블록(평균 2 sections), 본 환경과 단위 다름 | https://qrm.engr.wisc.edu/wp-content/uploads/sites/4/2022/09/how-to-plan-and-implement-POLCA.pdf |
| Thürer et al. (2017), C | 8,10,12,14,16,무한 카드/루프; SA 0,1,2,무한; 216개 설정×100회 | 고다품종 작업장, 카드 배정 및 작업 순서 3×3 비교. 1개 SA에서도 개선 보고, 적은 정상 카드에서 효과 증가. 차량 네트워크 효과는 미검증 | https://eprints.lancs.ac.uk/id/eprint/86290/1/JMS_Manuscript_May_2017.pdf |
| Pettersen & Segerstedt (2009), C | 5개 시설, 평균 처리시간 60분/작업; 동일 최대 WIP와 동일 실현 WIP에서 결론 다름 | 재고 상한 비교, 카드·물류 운영을 완전히 재현한 모델 아님. 전체 결과표 수치 not found | https://doi.org/10.1016/j.ijpe.2008.08.043 |
| Takahashi et al. (2005), C | 서로 다른 분기 LT를 고려한 동기화 CONWIP의 재고 감소 조건 보고; 정확 효과 수치 not found | 복잡한 조립 공급망과 매우 관련 있으나 유한 도로 차량·법규 적용 입증 아님 | https://doi.org/10.1016/j.ijpe.2004.06.003 |
| Frazee & Standridge (2016), B | 배치 처리 광학 제조 사례에서 CONWIP가 더 낮은 최대 WIP에서 최대 처리율 달성, 높은 WIP에서는 유사; 절대 최적값 not found | 출판사 초록은 POLCA의 일부 조건 우위라고 서술하지만 최종 공개 PDF 초록은 CONWIP 우위/동등을 보고. 최종 PDF 버전을 우선하고 차이를 기록함 | https://www.econstor.eu/bitstream/10419/188778/1/v09-i02-p0432_1248-8716-1-PB.pdf ; https://jiem.org/index.php/jiem/article/view/1248 |
| Farnoush & Wiktorsson (2013), Journal of Management Control, B | 자동차 고다품종 분기형 제조라인 3종 POLCA와 m-CONWIP 비교, 해당 사례에서 m-CONWIP 추천; 정확 수치 not found | 자동차 생산라인 사례이지 공장 간 트럭 공급망 실험은 아님. 연구기관 초록 확인 | https://doi.org/10.1007/s00187-013-0177-z ; https://www.ipr.mdu.se/publications/3241-POLCA_and_CONWIP_performance_in_a_divergent_production_line__an_automotive_case_study |

### 5.1 가장 직접적인 물류 수치: 자동차 부품 공장 milk-run

Ki-Hwan G. Bae, Lee A. Evans & Alan Summers (2016), Lean Design and Analysis of a Milk-Run Delivery System: Case Study, Proceedings of the 2016 Winter Simulation Conference, pp.2855–2866, https://www.informs-sim.org/wsc16papers/251.pdf . 미국 자동차 배기계 생산시설의 실제 기초 자료를 토대로 만든 DES. 10회의 운반 시험 평균 속도 2.9 ft/s, 슈퍼마켓 적재 약 5분, 빈 용기 하역 약 3분. 순환 실험은 24시간 3회 반복×16조건, 총 48회. 계획 배송 간격 30–45분, 간격 45분 초과를 starvation으로 정의한다. 즉 논문의 starvation은 TAKT의 실제 BOM 부족 정지 틱과 정확히 같은 지표가 아니다. On-demand 실험은 요청부터 배송까지 45분 초과를 사용하므로 비교 시 정의 차이도 고려해야 한다.

| 운반차 대수 / 조건 | 24시간 총 starvation [작업장·시간] | 비고 |
|---|---:|---|
| 1 / 느린 하역·느린 주행 | 9.82926 | 표 3, 최적 경로 |
| 1 / 느린 하역·빠른 주행 | 6.24113 | 표 3 |
| 1 / 빠른 하역·느린 주행 | 1.97291 | 표 3 |
| 1 / 빠른 하역·빠른 주행 | 0.92803 | 표 3 |
| 2 / 네 하역·주행 조합 모두 | 0 | 표 3, 해당 반복 평균 |
| 1 / on-demand | 3.520 | 표 7, 운반차 이용률 99.525% |
| 2 / on-demand | 0.00423 | 표 7, 이용률 70.763% |
| 3 / on-demand | 0 | 표 7, 이용률 46.662% |

출처: 위 WSC 논문 표 3, 7 및 §5.3. 해석: 운반 자원이 거의 포화된 경우에도 배송 정책과 변동에 따라 품절이 크게 달라지고, 차량을 늘리면 이 사례에서는 차이가 작아졌다. 단, 논문은 실내 운반차 연구이므로 Leipzig 트럭의 대수와 시간은 비례 이전하지 않는다. 또한 이 실험은 CONWIP/POLCA/Kanban 3종 직접 대결이 아니다.

### 5.2 실제 공장 간 자동차 운송의 시간 척도

Florian Klug (2023; online 2022), Synchronization and stability in automotive transportation networks, Naval Research Logistics 70(2), 165–183. DOI https://doi.org/10.1002/nav.22089 ; 공개 논문 https://www.econstor.eu/bitstream/10419/287872/1/NAV_NAV22089.pdf . 독일 대형 OEM의 TMS 자료, Bavaria milk-run 12개 조사 후 1개 상세 모델, 도로 운송 1년 관찰, 12개 지역 JIS 공급처의 1개월 자료. 다음은 표 2·5의 운송 반복 주기이며, 한 방향 주행시간과 동일하지 않다.

| 분류 | 평균 [h] | 표준편차 [h] |
|---|---:|---:|
| OEM milk-run 계획 주기 | 7.85 | — |
| 지역 milk-run 공급자 | 7.81 | 0.80 |
| 지역 C 공급자 | 67.2 | 18.0 |
| 국내 C 공급자 | 153.6 | 85.0 |
| 국제 C 공급자 | 204.0 | 177.0 |
| 지역 JIS A 공급자 | 0.35 | 0.07 |

표의 전이 가능 부분은 분기별 주기와 변동이 크게 다를 수 있다는 사실이다. 국제 C 공급자의 평균 주기 204h는 TAKT Leipzig의 약 206.5h 기간과 비슷하므로, 외부 주기 수준을 도입한다면 초기 파이프라인·종료 경계 처리가 특히 중요하다(P). 실제 BMW·Škoda·Toyota·Hyundai의 품목별 카드·운송주기·OTIF 원자료는 not found. Klug 연구의 모델은 수정 Kuramoto 동기화 모델이고 카드 정책 비교 실험은 아니다.

### 5.3 전이 조건 체크리스트

- 수요 평준화 및 공개 스케줄, BOM 공유도, 셀별 처리시간·고장 변동, 생산 배치/운송 용기 크기, 차량 가동률, 도크 시간창, 분기 리드타임, 공급자 공간 제약을 각각 기록한다.
- 문헌의 절대 카드 수 대신 유효 커버리지 K*a / D [틱], K / (D*L/a) [무차원], 차량 용량 대비 수요 및 카드 부족 비율을 비교한다.
- 평균 LT뿐 아니라 P50/P90/P95, 실제 완료된 보충뿐 아니라 우측 절단된 보충의 미완료 수와 대기 하한을 같이 보고한다.
- 운송과 생산능력이 구조적으로 부족한 경우 부족을 밖으로 옮겨 숨기지 않는다.

위 항목은 실험 설계 P. 근거: https://doi.org/10.1080/00207543.2012.656330 ; https://doi.org/10.1080/00207543.2012.656331 ; https://doi.org/10.1016/j.ijpe.2004.06.003 ; https://doi.org/10.1002/nav.22089 .

## 6. (d) 공개 데이터·벤치마크·오픈소스

| 리소스 | 공개 범위와 접근 조건 | TAKT 사용 방법·한계 |
|---|---|---|
| Bae et al. WSC 2016, https://www.informs-sim.org/wsc16papers/251.pdf | PDF 공개 열람, IEEE 저작권 표기. 논문 입력 분포와 실험 표 공개. 원시 이벤트 자료·실행 파일 공개 라이선스 not found | 실내 milk-run에 대한 작은 독립 검산; 차수·시간 분포 및 starvation 정의 비교 |
| Thürer et al. (2017), https://eprints.lancs.ac.uk/id/eprint/86290/ | 저자 수락본 CC BY-NC-ND 4.0. 모델 설명·실험 요인 공개. 원시 시드별 출력 및 코드 not found | POLCA/SA 개념을 독립 구현하고 방향을 확인. 저자 PDF를 변경하여 재배포하지 않음 |
| Klug (2023), https://hdl.handle.net/10419/287872 ; https://www.econstor.eu/bitstream/10419/287872/1/NAV_NAV22089.pdf | 논문 CC BY-NC 4.0; 표의 경험적 분포는 공개, OEM TMS 원자료 공개 다운로드 not found | 도로 운송 분기별 주기·변동 스트레스 테스트의 참고값, 실제 지도 재현 근거는 아님 |
| Spearman et al. (1990), https://sjharchives.sclhealth.org/digital/api/collection/p17090coll25/id/417/download | 읽기용 논문 PDF, 공개 코드/원데이터 라이선스 not found | 직렬 제조라인 원전 모형 검산, 동일 시드 기법 참조 |
| Simulatte, Mezzogori & Mercogliano, 2026, https://github.com/dmezzogori/simulatte ; https://doi.org/10.5281/zenodo.21027366 | 저장소 README에 MIT 명시, Python/SimPy 기반, CONWIP 투입 및 생산·창고·AGV 모델 문서화. 버전에 따른 API 변동 주의 | 단일 CONWIP/내부 물류 참조 구현 후보. POLCA/Kanban·공장 간 차량 법규 완전 구현 여부 not found. 실제 실행 검증하지 않음 |
| Stockpyl, L. V. Snyder, https://github.com/LarrySnyder/stockpyl ; https://stockpyl.readthedocs.io/en/latest/ ; https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html | MIT, 다단계·다품목/BOM·재고 정책 시뮬레이션, 예제와 seed API 공개. Snyder (2023), INFORMS TutORials in Operations Research, pp.156–197, 패키지 README 서지 | 다단계 재고 수불·base-stock 대조 및 BOM 검산. 공장 간 트럭 배차·POLCA 비교 구현 자체는 아님 |
| NIST SimPROCESD, https://github.com/usnistgov/simprocesd | 비동기 제조라인의 유한 버퍼 DES, 공개 코드. 구체 파일의 라이선스 세부는 이번 조회에서 확인하지 못함: not found | finite-buffer blocking/starvation 검산 후보. 라이선스 확인 전 코드 복제 금지 |

문헌에 공개된 입력 분포와 표만 사용하여 독립 구현할 수 있는 부분과 공개 원시 데이터로 모델을 실증 검증할 수 있는 부분은 구별한다. 공개 저장소의 README는 기능 근거이지 성능 또는 정확성 검증 근거가 아니다. GitHub 코드 실행/라이선스 파일 전수 검토를 수행하지 않았다.

가장 필요한 완전 공개 데이터셋, 즉 동일 자동차 공장 간 네트워크에서 BOM·작지 release/due/quantity·차량 위치/운행/적재·도크 대기·재고·card 이벤트·작지 완료 및 비용을 묶은 공통 시드의 CONWIP/POLCA/Kanban 비교는 **not found**. Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg 각각의 실제 최적 카드 수, 실제 비용률, 원시 운송 로그도 **not found**. 따라서 TAKT의 내부 모델은 외부 출처의 범위 내에서 구조적으로 검증하되 실험 결과를 실제 OEM 성과라고 부르지 않는다.

## 7. (e) 재현 가능한 TAKT 실험 계획

### 7.1 시험할 가설

H1: 기준 대비 적절한 투입 상한은 수요 대비 처리율·OTIF를 악화시키지 않고 총비용 또는 혼잡을 줄인다.
H2: 분기별 자재 불균형이 원인일 때 전역 cap보다 품목별/공정쌍별 또는 동기화 cap이 조립 정지를 더 잘 억제한다.
H3: 운송 자원이 부족할수록 과도하게 낮은 상한에서 조기 유휴 및 자재 부족이 늘며, 제한적인 SA가 일부 회복할 수 있다.
H4: 운송의 물리적 과부하는 카드 상한만으로 제거할 수 없다.

이들은 문헌에서 영감을 얻은 P이며 실제 효과가 0 또는 반대일 수 있다. 비교 근거: https://doi.org/10.1016/j.ijpe.2008.08.043 ; https://doi.org/10.1016/j.ijpe.2004.06.003 ; https://doi.org/10.1016/j.jmsy.2017.05.006 ; https://doi.org/10.1080/00207543.2012.656331 .

### 7.2 계측 우선 — 행동은 바꾸지 않는 B0/B0' 동일성 확인

계측 팔 B0'은 같은 코드·정책·초기 상태로 추가 이벤트만 기록해야 한다. 기준판 B0과 동일 시드에서 배차·작지 완료·정지·총비용·재고 수불의 결과가 정확히 동일해야 한다. 계획 승인 이전부터 원래 고객 작지 목록과 납기를 고정한다.

| 로그 | 필수 필드 |
|---|---|
| order | orderId, plantId, item/product, demandReleaseTick, productionAdmissionTick, dueTick, qty, completionTick 또는 null |
| material | eventId, tick, from/to, itemId, qty, onHandBefore/After, reservedQty, inTransitQty, shortageQty |
| card | loopId, cardId 또는 집계 tokenId, quantum, regular/safety/SA, issue/return/swap tick, order allocation, reason, outstanding |
| vehicle | vehicleId, tourId, load units/weight/volume, depart/arrive/unload, drive/rest/dock ticks, feasible status |
| decision | tick, policyId, observable state hash, candidate list, reason denied, priority score, selected action |
| stage state | ready order, physically ready, active demand, card eligible, material missing, blocked output, fleet/dock waiting, unavailable, selected state |
| ledger | per-tick stoppage, cost by component, closure tardiness, horizon accrued tardiness, due cohort, end backlog |

카드 집계는 기존 물리 로트 모델이 없더라도 수량 배정 기준으로 가능하다. 원장과 물리 수불이 불일치하거나 동일 물량이 두 카드에 중복 귀속되면 해당 팔은 무효다.

### 7.3 비교 팔 및 통제

| 팔 | 제어 | 비교 목적 |
|---|---|---|
| B0 | 현재 기준판, 원래 투입·재보충·배차 방식 그대로 | 실제로 현재 쓰는 정책의 성능 |
| B1 | 공통 승인 원장만 활성화, 상한 무한대, B0의 행동 그대로 | 구현 부작용 제거 및 K→∞ 회귀 테스트 |
| C | 전역 완성품 배치 CONWIP | 단일 전체 상한 효과 |
| K | 품목×수취처 Kanban | 소비 기반 국소 보충 효과 |
| P | 공정쌍 POLCA | 경로·다품목 용량 신호 효과 |
| SC | C + 분기별 공개 LT 동기화 | 조립 분기 시점 보정의 추가 효과 |
| PS | P + 제한 안전/SA 카드 | 조기 유휴 완화 효과 |
| KS(선택) | K + BOM 완성에 기여하는 부족품 우선순위 | 카드와 배차 우선순위의 상호작용; K와 직접 분리 |

첫 단계의 C/K/P/SC/PS는 동일 배차 점수 및 경로 생성기, 동일 차량 수, 도크, 공장 능력, 수요와 원래 법규를 유지한다. 카드는 생산 투입/보충 허가에만 관여한다. KS는 배차 우선순위까지 바꾸는 별도 후보로 분리한다. 가능하다면 이후 best policy×dispatch에 대한 별도 2×2 실험을 수행한다. 동시에 여러 레버를 고치고 카드 효과라고 보고하지 않는다.

K→∞가 B0와 반드시 동일하지 않은 이유: 원래 카드 기반의 소비 신호나 작업 순서 자체가 정책을 바꿀 수 있다. 따라서 C/K/P 각각의 무제한 버전을 병행하고, B1의 원장만 활성화한 조건은 B0와 동등해야 한다. 특정 카드 정책의 무제한 버전과 B0 차이도 별도 기록한다.

### 7.4 설정값과 시험 예산 — 문헌 수치와 연구자 설정값의 구분

아래 숫자는 모두 **제안 P**이며 외부 최적값을 추정한 것이 아니다. 기존 프로젝트의 판정 계약이 있으면 그 값을 실험 전에 우선 적용한다.

| 요인 | 사전등록 제안 |
|---|---|
| 기간 | Leipzig H=24,780틱; 다른 판은 원래 정의된 기간, 모든 팔 동일 |
| 튜닝판 | Leipzig/Regensburg 및 Mlada Boleslav의 기존 봉인 시나리오 |
| 보류판(held-out) | Mikawa를 1차 보류판, Asan·Spartanburg를 추가 외부검증판으로 지정; 튜닝 중 결과 열람 금지 |
| 시드 | 튜닝 134001–134015, 보류 134101–134130; 시드 집합 충돌 없음 확인 |
| 차량 조건 | 각 판 기준 F0, max(1,floor(0.8F0)), ceil(1.2F0). Leipzig 29대라면 23/29/35대(실험 설정, 내부 과거 40대 관측과 다른 설계) |
| 상한 초기값 | C는 훈련판의 동일 단위 W0 또는 D*L 기반, K/P는 §3 식에서 산정 |
| 상한 배수 | 0.5,0.75,1,1.25,1.5,2,∞; 양수 수요 루프 ceil 처리, 동일 반올림으로 중복된 조건 제거 |
| α, s | 최초 0 또는 0.10을 별도 표시, 이후 추가 튜닝 자유도 제한 |
| 안전/SA | 0, 루프당 1개, max(1,ceil(0.1K))를 별도 후보로 비교; 정규 카드와 분리 |
| 변동 스트레스 | 기존 변동성, 도크 서비스 시간 1.25배, 1개 중요한 공급분기의 추가 고정 지연(훈련 기준 보충 LT의 0.5배); 차량·수요 시드 동일 |
| 최종 표본 | 보류 30짝/판×고정 팔; 결과 변동성이 크면 추가 시드를 사전 계획으로만 확장 |

튜닝에서 평균 비용·OTIF·정지·WIP의 Pareto 곡선을 구한 뒤 판정 계약을 만족하는 최소 비용 후보 1개를 방법별로 잠근다. 기준 팔과 동률이면 단순한 방법을 우선하는 것은 사전등록한 설계 선호다. held-out에서는 카드 산정 방식, 배수, 예외 규칙 및 우선순위를 재최적화하지 않는다. 다만 고정된 산정 함수를 새 판의 관측 가능한 입력에 적용하는 것은 허용한다. 보류판에 과거 이미 정책 최적화가 이루어진 이력이 있으면 진정한 독립 보류판이 아니므로, 새 시나리오·시드로 전환하여 명시한다.

시드 관리: 공통 난수는 수요, 처리시간, 운송, 고장별 스트림으로 분리하고 가능한 경우 객체/이벤트 식별자에 묶는다. 단일 전역 RNG 시드만 같게 하면 정책이 이벤트 발생 순서를 바꿔 서로 다른 난수를 소비할 수 있다. 원전 CONWIP 연구는 작업센터별 난수 스트림을 사용하였다(https://sjharchives.sclhealth.org/digital/api/collection/p17090coll25/id/417/download). Law (2023), Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas, Winter Simulation Conference, https://www.informs-sim.org/wsc23papers/124.pdf , 독립 반복 및 종료형 시뮬레이션의 분석을 설명한다.

초기 조건: 동일 seed에서 모든 팔이 동일 실재고, 출발 전 운송, 공개 작지 및 차량 상태로 시작한다. 초기 WIP가 상한보다 많다면 실제 물량을 제거하지 말고 초과분이 소진될 때까지 신규 발급을 멈추는 이행 규칙을 사용하고 초기 초과량을 기록한다. 기존 운송을 취소하지 않는다. 초기 카드를 가상 수량 할당으로 충당하는 방법도 명시한다. 종료형 비교의 메인 결과에 임의 warm-up 삭제를 적용하지 않는다. 별도의 더 긴 정상상태 분석이 필요하면 초기 조건·warm-up을 별도 사전등록한다.

### 7.5 주요 지표의 정확한 정의

(1) 현재 OTIF: U_H={o:0≤d_o≤H}의 고객 작지(기존 엔진의 경계 포함 규칙과 일치하도록 검증). 작지 완료 시각 C_o=∞는 미완료.

$$OTIF_H=\frac{\sum_{o\in U_H}\mathbf1\{C_o\le d_o\}}{|U_H|}.$$

분모는 생산 승인 여부에 영향받지 않는 외생 due cohort. 분모가 0이면 NA. 작지 수 기준이며 품목 수량 가중 OTIF를 보조지표로 따로 제공한다.

(2) 정지 비용: 기존 장부를 수정하지 않고 재산출 가능한 reason별 원장 보존.

$$C_{stop}=\sum_{i,t=0}^{H-1} c_i^{stop} z_i(t),$$

z_i(t)=1은 원래 정의상 수요가 있고 라인이 자재 부족으로 가동 불가인 틱, c_i^{stop} [비용 단위/틱]. 상한 때문에 승인되지 않았지만 실제 가동 가능한 틱은 z의 원래 의미와 혼합하지 않고 따로 기록한다. 비용 원장에 없는 유휴를 임의 비용화하지 않는다.

(3) 현재 지각 비용(완료시에만 부과):

$$C_{late,closed}=\sum_{o:C_o\le H} q_o u_o \max(0,C_o-d_o).$$

q_o [작지 수량], u_o [비용 단위/(개·틱)]. 현재 규칙은 미완료 작지가 이미 늦어도 비용이 0이다. 개선 팔이 늦은 작업을 더 완료하면 장부 지각액이 증가할 수 있다. 이는 제공된 장부 정의에서 직접 도출한 편향이지 외부 사례의 주장 아님.

(4) 종료까지 누적된 지각 비용(공통 비교용 보정, P):

$$C_{late,accrued}=\sum_{o:r_o\le H}q_o u_o \max(0,\min(C_o,H)-d_o).$$

r_o는 외생 공개 release, 완료 C_o=∞이면 min(C_o,H)=H. 종료까지 이미 발생한 지각만 부과하므로 미래 지각의 예측이나 완결 총비용은 아니다. 미완료 중 이미 지각한 경우, 현재 장부 대비 차이는 q_o u_o(H−d_o). 시뮬레이션 시작 전 납기가 지난 작지가 존재하는 경우 시작 전 누적액을 차감하거나 별도 공통 초기 채무로 표시하여 창 내 발생 비용과 혼합하지 않는다. 기존 엔진이 부분완료 비용을 인정하지 않는다면 전체 작지 수량 q_o 기준을 유지하고, 별도 수량잔여 기준 민감도만 보고한다. 중복 계상 방지: 전체 비용에서 원래 지각 항을 빼고 accrued를 넣는다.

$$C_H^*=C_H-C_{late,closed}+C_{late,accrued}.$$

이 보정식은 새 레버가 아니라 모든 팔에 동일 적용하는 평가 기준 후보이다. 원래 비용 C_H도 함께 기록한다. 장기 영향을 확인하는 보조 실험: H 이후 신규 외생 주문을 중지하고 기존 cohort의 완료까지 동일 정책·물리 조건으로 연장, 사전 지정된 한계까지 추적한다. 연장 한계 이후 미완료는 따로 집계하고 완결 비용으로 간주하지 않는다.

(5) 진단 지표:

| 지표 | 정의 |
|---|---|
| 처리율 | 해당 기간 완료 조립 수량/H, 작지 수/H 별도 |
| 미완료 | 원래 due cohort의 미완료 작지 수 및 잔여 수량, 지각 연령; 승인 전 백로그 포함 |
| WIP | 평균 실현 WIP=(1/H)ΣW(t); 최대·분위수, 품목별 현물 재고, 운송 중, 공정 중, 미승인 주문 별도 |
| 자재 starvation | 분모: 수요 존재+라인 가용 틱; 분자: 해당 틱 중 BOM 부족 |
| 제어 유휴 | 분모: 외생 적격 작지 있고 라인 가용 및 재료 충분한 틱; 분자: 카드/상한만으로 투입 불가능한 틱 |
| 출력 blocking | 작업 완료했지만 실제 하류 공간 부족 때문에 이동·퇴장 못한 틱 |
| 정상 유휴 | 외생 적격 수요 없음; 제어 유휴와 구분 |
| 가용차량 부족 | 허가된 배송 수요가 있으나 차량 시간·적재·법규 제약으로 출발 불가한 틱/해당 수요 존재 틱 |
| 도크 대기 | 도착→하역 시작 틱, 평균·상위 분위수 |
| 키트 균형 | M_p(t), 품목별 커버리지, 부족 BOM 때문에 남은 잉여 구성품 양 |
| 카드 효과 | 정상/예외 카드 점유, 반환 지연, 카드 차단 횟수·틱, 안전 카드 회수 실패, 초과량 |
| 법규 | 새로운 운전/휴식 위반 건수, 물리 용량 위반, 재고 음수, 작지 교착 |

주된 starvation은 상류, 부품 공장, 조립 공장을 분리한다. 원인이 여러 개면 복수 flag와 별도로 사전에 정한 우선순위의 상호배타 상태를 기록한다. 모든 유휴의 합이 관측 가능 시간과 일치해야 한다. 예를 들어 자재 부족과 카드 부족이 동시에 존재하는 경우를 카드 단독 유휴로 분류하지 않는다. 지표는 TAKT 설계 P. 학술적 동기: https://doi.org/10.1016/j.jmsy.2017.05.006 ; https://doi.org/10.1080/00207543.2012.656331 ; https://www.informs-sim.org/wsc16papers/251.pdf .

### 7.6 통계와 판정 계약

판·차량 조건별 동일 시드의 독립 짝을 사용한다. 비용 상대 차이 및 OTIF 차이는 다음과 같다.

$$D_s^C=100(C_{a,s}^*-C_{0,s}^*)/C_{0,s}^*,\qquad D_s^O=100(OTIF_{a,s}-OTIF_{0,s}).$$

비용 기준 0이면 절대 차이로만 평가하고 예외를 기록한다. s는 짝 시드, a는 정책. D^C 단위 [%], D^O 단위 [%p]. 비용 개선은 음수, OTIF 개선은 양수. 독립 짝 n개의 차이에 대해

$$\bar D=\frac1n\sum_sD_s,\qquad s_D^2=\frac1{n-1}\sum_s(D_s-\bar D)^2,$$
$$CI_{95\%}=\bar D\pm t_{n-1,0.975}\frac{s_D}{\sqrt n}.$$

이는 짝 차이 평균의 t 구간이며 비정규·이상치·작은 표본에서는 불확실성이 크다. 강건성 확인으로 seed pair 단위 bootstrap을 병기할 수 있다. 개별 트럭·작지·틱을 독립 표본으로 간주하지 않는다. 여러 후보의 통계적 확증 주장을 할 경우 비교 수에 맞춘 Holm 등의 보정 또는 단일 확증 후보를 사전에 고정한다. 통계 방법의 기초 출처: Law (2023), https://www.informs-sim.org/wsc23papers/124.pdf . 구체 판정 여유·다중비교 방식은 P.

다음은 사용자의 기존 판정 계약이 제공되지 않은 상태에서 제안하는 **시험용 계약**이다. 값은 외부 실증에서 얻은 임계치가 아니다.

| 항목 | 예시 채택 조건 |
|---|---|
| 누적 보정 총비용 | D^C의 95% CI 상한 ≤ 0% (비용 우위 주장에는 상한 <0%) |
| OTIF | D^O의 95% CI 하한 ≥ −1%p; 기존 계약이 더 엄격하면 우선 적용 |
| 정지/미완료 | 조립 정지 및 종료 overdue-open의 쌍별 분포 공개. 신규 교착·원래 없던 영구 미완료 0 |
| 정상 물리 | 신규 법규·용량·재고 수불·카드 보존 위반 0 |
| 성능 일반화 | 보류판에서 같은 계약 충족; 실패하는 조건을 채택 범위에서 명시적으로 제외 |

비용 감소를 확인하지 못한 비열등 팔은 실증 우위로 부르지 않는다. 모든 시드에서 무손실을 요구하는 계약은 평균 신뢰구간 계약과 다르며 기존 계약에 그 요구가 있다면 별도로 검사한다. 신뢰구간이 경계를 가로지르면 채택도 통계적 기각도 아닌 보류다.

### 7.7 어떤 관측이면 방법을 기각하는가?

- C: 총량 WIP는 줄지만 조립 정지·overdue-open·비용이 악화되고, 충분한 카드 범위에서도 held-out에서 판정 계약을 실패하면 전역 CONWIP 채택을 기각한다. 분기 균형 메커니즘 가설은 품목별 커버리지·키트 수가 악화되는지 확인한다.
- K: 국소 cap 때문에 많은 카드가 한 루프에 남아 있고 다른 루프가 고갈되면서 조립 정지 또는 제어 유휴가 증가하고, 카드 증설/동기화로도 비용·OTIF 계약을 만족 못 하면 해당 카드 규칙을 기각한다.
- P: 다른 부품 부족에 카드가 묶여 조기 유휴가 심해지거나 다단계 카드 교착이 신규로 발생하면 엄격 POLCA 구현을 기각한다. PS가 실제 정지·미완료를 줄이지 못하거나 WIP와 비용만 증가시키면 안전/SA 가설도 기각한다.
- SC: 분기별 입고 시간 정렬·키트 가용성이 개선되지 않거나, 긴 분기의 앞당긴 생산 때문에 비용만 늘면 동기화 구현의 추가 가치 가설을 기각한다.
- 운송 제약 상호작용: 차량 감소 조건에서 순효과가 나빠지면 최소 적용 가능 운송능력 조건을 별도로 보고한다. 어떤 카드 설정도 수요를 처리하지 못할 경우 공급능력 부족을 원인 후보로 본다.
- 장부 검증: 기존 장부에서만 이득이고 누적 보정 비용, 완료 작지, overdue-open 지표에서 이득이 사라지면 비용 개선 주장 기각.

기각은 문헌 전체의 이론을 부정하는 것이 아니라 TAKT에 구현한 규칙과 검증된 조건의 유효성을 부정하는 것이다. 위 판단은 P; 근거는 https://doi.org/10.1016/j.ijpe.2008.08.043 ; https://doi.org/10.1016/j.ijpe.2004.06.003 ; https://doi.org/10.1016/j.jmsy.2017.05.006 ; https://doi.org/10.1080/00207543.2012.656331 .

### 7.8 최소 단위 테스트 및 실행 명세

아래 의사코드는 설계 명세이며 저장소 실행 코드로 확인한 결과가 아니다.

    for board, fleet, exogenous_seed in frozen_manifest:
        initial = load_initial_snapshot(board, exogenous_seed, fleet)
        for arm, frozen_parameters in registered_arms:
            state = exact_restore(initial)
            initialize_card_ledger_from_existing_pipeline(state)
            for t in range(H):
                apply_observable_exogenous_events(t)
                process_due_arrivals_and_unloads(t)
                process_due_production_completions_and_card_returns(t)
                update_external_demand_backlog(t)
                compute_eligible_releases_using_only_observed_state(t)
                issue_cards_atomically_or_log_denial(t)
                dispatch_using_existing_feasibility_and_priority(t)
                start_physically_feasible_batches(t)
                record_state_and_costs(t)
                assert_conservation_and_vehicle_legality()
            export_fixed_due_cohort_and_terminal_ledger()
        compute_paired_differences_against_B0()

실제 엔진의 기존 틱 내 이벤트 순서와 다르다면 기존 순서를 우선하고 위 명세를 수정하여 모든 팔 동일 적용한다. 순서 변경이 효과로 혼입되어서는 안 된다.

| 테스트 | 입력 및 기대 결과 |
|---|---|
| T1 비활성 | B0/B1 동일, 동일 state hash 및 비용 |
| T2 카드 보존 | K=1에서 2개 작업 중 최초 하나만 승인, 반환 전 두 번째 금지 |
| T3 운송 포함 | 출고 시 카드 미반환, 입고·루프 종료 정의에 맞는 이벤트에서만 반환 |
| T4 조립 합류 | A=10, B=0, BOM 1:1이면 키트 0; B 1개 입고 후 최대 1개 증가 |
| T5 SA | 가용 자재·작지가 있지만 정상 카드 없음 → 제어 유휴; 허용된 SA 1장 이내 복구, 완료 후 회수 |
| T6 카드와 법규 | 카드가 남아도 운전휴식 제약·적재 상한·도크가 불가능하면 출발 금지 |
| T7 유한 기간 | 미완료 o, H>d_o이면 원래 지각 0, accrued=q*u*(H−d_o) |
| T8 극단 수요 | 수요 0에서 카드 추가 발급으로 생산 과잉 발생 금지(정책이 요구하는 계획 버퍼는 사전 명시) |
| T9 초기 초과 | 초기 WIP>K, 기존 물량 유지, 상한 이하로 내려올 때까지 신규 정상 카드 발급 없음 |
| T10 공유 부품 | 두 작지가 동일 1개 부품을 동시에 예약할 수 없음 |
| T11 순환 교착 | 두 셀 각각 후속 카드 부족으로 대기, 교착 계측; 무한 예외로 숨기지 않음 |
| T12 미래 정보 | 상태는 같고 아직 관측 안 된 미래 난수만 다른 두 입력에서 현재 선택이 동일 |

추가 재현 자료로 engine commit SHA, board hash, scenario JSON, RNG stream schema, initial snapshot hash, arm config, raw order/card/tour ledger, comparison CSV, 판단 계약, 분석 코드 및 로그 스키마를 저장하는 것을 제안한다. 현 요청은 연구 보고서 1파일만 커밋하도록 되어 있어 이 파일들 또는 실행 코드를 생성하지 않는다.

## 8. 증거의 한계와 최종 판단

이번 조사에서 가장 직접적인 것은 Toyota와 CONWIP 원전, POLCA 설계 보고서와 SA 비교, 공장 내 운송 안정성 연구, 조립 분기 동기화 및 실제 자동차 도로 운송 주기 연구다. 이들은 서로 다른 물리적 경계와 결과 지표를 사용하므로 효과 크기를 하나로 합산할 수 없다. 5개 판의 실제 데이터에 적합한 WIP 상한·비용/OTIF 개선률은 not found. 공장 간 동일 운송제약 아래 세 방법을 일대일로 비교한 공개 원시 데이터도 not found. 출판사 접근 제한으로 Takahashi et al.의 상세 수치, Bozer/Ciemnoczolowski의 상세 분석식, 일부 비교 실험표는 확보하지 못했다. 실제 TAKT 엔진 소스·원시 로그를 검사하거나 시뮬레이션을 실행한 것은 아니다.

확립: 상한은 허가량을 제어하며 처리능력이 아니다. 공급망의 물리적 수불과 조립 부품 동시 가용성은 상한과 별도 검사해야 한다. 조건부: 카드가 지나치게 작거나 위치가 맞지 않으면 starvation이 생기고, 일부 환경에서는 전역 cap/동기화 또는 국소 루프가 이를 개선한다. 실무: 카드 산정식은 초기 후보값을 제시하지만 고정된 범용 최적값이 아니다. 미확립: 모든 자동차 공급망에서 어느 방식이 이긴다는 명제. 따라서 현재 판단은 **계측 후 비교 실험 대상으로 채택, 운영 기본 정책으로의 즉시 채택은 보류**다.

참고: 본 보고서의 모든 내부 비용률, 시드 수, 판 선택, 상한 배수, 허용 여유 및 시험용 판정 계약은 프로젝트 제공 맥락 또는 명시적으로 제안한 값이다. 실제 프로젝트 판정 계약과 현행 엔진의 이벤트 순서·기준판 구현에 맞게 확정하여야 한다.

## 9. 우리 경우의 추천 → 근거 URL

| 추천 | 근거 |
|---|---|
| 현재 기준판과 전역 CONWIP를 비교하되 상한과 실현 평균 WIP를 모두 기록 | Spearman et al. (1990) https://doi.org/10.1080/00207549008942761 ; Pettersen & Segerstedt (2009) https://doi.org/10.1016/j.ijpe.2008.08.043 |
| 동기화 CONWIP로 조립 BOM 분기별 리드타임을 보정 | Takahashi et al. (2005) https://doi.org/10.1016/j.ijpe.2004.06.003 |
| 반복 공급 SKU에는 소비 기반 Kanban, 카드 초기값은 보충 전체 LT로 산정 | Sugimori et al. (1977) https://doi.org/10.1080/00207547708943149 |
| POLCA의 공정쌍·겹침·회수 규칙을 보존하고 안전/SA 카드를 분리 | Suri & Krishnamurthy (2003) https://qrm.engr.wisc.edu/wp-content/uploads/sites/4/2022/09/how-to-plan-and-implement-POLCA.pdf ; Thürer et al. (2017) https://doi.org/10.1016/j.jmsy.2017.05.006 |
| 차량·도크 용량과 카드 상한을 독립 제약으로 처리하고 fleet 스트레스 시험 | Bozer & Ciemnoczolowski (2013) https://doi.org/10.1080/00207543.2012.656330 ; Ciemnoczolowski & Bozer (2013) https://doi.org/10.1080/00207543.2012.656331 ; Bae et al. (2016) https://www.informs-sim.org/wsc16papers/251.pdf |
| 실제 분기별 운송 주기와 변동을 따로 계측하고 보류판에서 확인 | Klug (2023) https://doi.org/10.1002/nav.22089 |
| 유한 기간 전체 수요를 유지하고 종료 미완료 지각 누적액을 공통 평가 | 제공 장부 정의에서 직접 도출한 보정; 유한 기간 면적 관계 Little (1961) https://doi.org/10.1287/opre.9.3.383 ; Law (2023) https://www.informs-sim.org/wsc23papers/124.pdf |
| 공개 시뮬레이터는 메커니즘 및 수불 검산용으로만 활용 | https://github.com/dmezzogori/simulatte ; https://github.com/LarrySnyder/stockpyl |
| 짝 시드, 고정 baseline, 독립 held-out, 기각 조건을 사전등록 | Law (2023) https://www.informs-sim.org/wsc23papers/124.pdf ; Spearman et al. (1990) https://doi.org/10.1080/00207549008942761 |
