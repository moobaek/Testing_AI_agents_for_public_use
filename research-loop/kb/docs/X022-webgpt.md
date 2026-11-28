---
id: X022-webgpt
question_id: X022
domain: simulation-evaluation
source: webgpt
title: 동일 틱 사건 순서의 편향
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #22 — 30초 틱에서 같은 시각의 하역과 생산 착수 순서가 배차 성능 차이로 잘못 계측되는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X022 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X022 연구 보고서 — 30초 틱에서 동시 사건 순서에 의한 배차 정책 편향 및 인공 기아 검증

- 조사일: 2026-11-28 (KST)
- 대상: TAKT 자동차 부품 인바운드 물류 DES(이산사건 시뮬레이션), 특히 트럭 해제·하역 완료·재고 소비·배차의 동일 틱 충돌
- 방법: 일반 웹 검색, 학술대회 공개 원문·저자 공개 원문·대학 저장소·공식 매뉴얼·공개 소스 조회. Deep Research 미사용.
- 판정 수준: **일반적인 위험은 입증됨 / 현재 TAKT에서 발생하는지와 정책 효과의 크기는 미측정 / 제안하는 단계·실험 설계는 검증 전.**

## 0. 요약 및 결론

**발생할 수 있다.** 동일 시각으로 기록된 두 사건의 상태 변경이 교환 가능하지 않다면, 순서만 바꿔도 이후 궤적과 최종 성과가 바뀐다. 순차 실행도 이 문제를 피하지 못한다. 2021년 ROSS 연구에서는 모델 난수 시드를 고정하고 순서용 난수 시드만 바꾼 1,000회 네트워크 실험에서 성과 분포의 차이를 관찰했다. 2007년 MOOSE 연구는 동일 시각의 큐 입출력 순서에 따라 손실이 발생하는 예를 들고 분기 분석을 구현했다. 이는 물류 모델에서 재고 입고/소비, 도크 해제/대기, 트럭 해제/배차가 같은 경계에 겹치는 경우의 직접적인 구조적 유사 사례다. 단, 네트워크 연구의 수치를 자동차 물류 비용에 전용할 수는 없다. 출처: Neil McGlohon & Christopher D. Carothers, 2021, Winter Simulation Conference (WSC), https://informs-sim.org/wsc21papers/005.pdf ; Patrick Peschlow & Peter Martini, 2007, NSTools, https://eudl.eu/pdf/10.4108/nstools.2007.2019 ; Andrea Piccione & Alessandro Pellegrini, 2023, IEEE/ACM DS-RT, https://www.alessandropellegrini.it/publications/Pic23c.pdf .

가장 중요한 것은 **재현성(한 순서의 반복), 인과 정확성(잘못된 순서를 금지), 순서 선택의 비편향성(특정 ID나 정책에 유리한 우선권 제거), 정책 효과의 강건성(허용 가능한 순서가 달라져도 판정 유지)을 서로 분리**하는 것이다. 균일한 난수 우선권도 실제 현장의 물리적 선후나 실제 자원 배정 규칙을 보장하지 않는다. 어떤 시점에 어떤 정보를 보았고, 무엇이 실제로 사용 가능했는지를 모델 명세로 정해야 한다. 근거: https://informs-sim.org/wsc21papers/005.pdf ; https://www.alessandropellegrini.it/publications/Pic23c.pdf ; Alex ChungHen Chow & Bernard P. Zeigler, 1994, WSC, https://www.cs.mcgill.ca/~hv/articles/DiscreteEvent/DEVS/p716-chow.pdf .

권고 순서: (i) 현재 엔진 그대로 기준판 및 로그 봉인, (ii) 동시 사건의 인과 DAG 도출, (iii) 동일 체크포인트에서 비교불가능 사건만 교환하고 결정·외생 입력을 고정한 반사실 검사, (iv) 합법적 원자적 갱신과 명시적 의사결정 스냅숏 대안 검토, (v) 별도 순서용 난수로 짝 비교, (vi) 동일 물리 시간·수요·법규·장부를 보존한 15/5/1초 해상도 민감도 검사, (vii) 순서 의존적인 정책 개선 주장을 보류 또는 반증. 15/5/1초는 본 보고서가 제안하는 실험점이며 문헌에서 검증한 최적 틱이 아니다.

## 1. 연구 범위·근거 등급·전제

### 1.1 프로젝트 입력과 보존 계약

내부 입력: 프로젝트 첨부 00-PROJECT-BRIEF.md (2026-11-28, 5~25행). 이 문서는 외부 논문이 아니라 잠정 내부 측정·요약이다. 공개 URL: not found. 원본 공개 링크를 꾸며내지 않는다. 사용자 제공 과제 조건과 합쳐 다음을 기준으로 삼는다.

| 항목 | 기준판 조건 |
|---|---|
| 물리 시간 | 1틱 30초; Leipzig 24,780틱 = 743,400초 = 약 8.604일(산술 도출) |
| 판 | EU-LEIPZIG 중심, Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg 등; 판 목록과 실제 배치 비중은 실행 매니페스트 확인 필요 |
| 생산 | 수요 존재, 라인 가용, 모든 BOM 품목 수량 충족 시 배치 시작 |
| 물류 | 트럭, 허브, 공장, 도크, 운행/휴식 및 적재 제약; 정책은 투어 묶음·보충 순위 |
| 장부 | 정지, 작지 종료 시 지각, 트럭 임금·감가·연료·마모·자본, 재고·통행료·숙박 등 기존 항목 |
| 판정 | 짝 시드, 상대 비용 한계, 정시율 마진, 새 법규 위반 없음, 새 blocked 작지 없음 |
| 계측 | 재고는 공장×품목별 합계; 물리적 lot ID가 없다는 내부 전제. 이벤트 ID는 계측용이며 물리 lot을 새로 가정하지 않음 |

기존 장부에 종료 시 미완료 작지의 지각 비용이 0이라는 별도 의심이 있다. X022에서는 이 구조를 그대로 보존하며, 미완료/지각 backlog를 진단 지표로만 별도 보고한다. 장부 변경이 필요하면 별도 연구 팔로 표시한다. 기존 법규 모형의 수치 및 적용 범위는 내부 입력을 그대로 사용하고 이 연구에서 법률의 완전성을 재검증하지 않는다.

현재 물류 엔진의 실제 콜백, 이벤트 큐 comparator, tick rounding, 트럭 상태 정의, 현장 관측 시간표, 실제 동시 사건 발생률, 정책별 로그 및 최종 결과: **not found** (이 보고서에서 코드 실행 및 원장 재검증을 하지 않았음). 아래 사건 이름은 구현을 특정하지 않는 제안 명칭이다. 기존 판정 계약의 수치 마진 또한 not found.

### 1.2 근거 표기

- [확립] 수학적으로 도출되거나 명시된 가정 아래 형식적으로 입증되는 결과.
- [문헌 실험] 특정 도구·모형에서 측정된 결과; TAKT로 일반화하지 않는다.
- [관행/구현] 실제 공식 도구가 제공하는 방식; 보편적 정답이라는 의미가 아니다.
- [논쟁/미정] 정답이 모델 의미·관측 가능성·분포에 의존하는 경우.
- [제안/도출] 본 프로젝트를 위한 설계·가상 반례·산식. 실제 측정값이 아니다.
- [not found] 이번 탐색에서 원문 또는 요청한 근거를 확보하지 못한 경우. 존재하지 않는다는 뜻은 아니다.

## 2. 동시 사건의 의미론

### 2.1 시간 양자화와 상태

[정의/제안] 물리 시각을 초 단위 $\tau_e$, 틱 크기를 $\Delta$ (초/틱), 정수 틱을 $k_e$라 하자. 바닥 양자화의 예는

$$k_e=Q_\Delta(\tau_e)=\lfloor\tau_e/\Delta\rfloor,\qquad t_k=k\Delta.$$

이 경우 $k_e=k_f$라고 $\tau_e=\tau_f$인 것은 아니다. 같은 구간 $[k\Delta,(k+1)\Delta)$의 사건이 충돌한다. 실제 엔진이 ceil·round·기간 누적 중 무엇을 쓰는지는 not found이며, 위 식은 설명용이다. 시간 해상도가 실제 다른 사건을 동일 시각으로 만들 수 있다는 공식 설명: SimPy, Time and Scheduling, https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html .

각 사건을 $e=(k,\mu,id,type,parents,payload,R,W)$로 기록한다. $\mu$는 같은 물리 시간 안의 논리적 단계 또는 microstep(무차원), id는 안정적인 사건 식별자, parents는 생성/선행 사건, $R,W$는 읽기·쓰기 상태 키. 상태 $S$는 재고, 라인/트럭/도크, 작업 지시, 예약, 미래 이벤트, RNG 상태, 비용 장부 및 법규 카운터를 포함한다. 전이 $F_e(S)$는 그 상태에 대한 함수다. 출처(사건-상태의 기본 정의): McGlohon & Carothers, 2021, WSC, https://informs-sim.org/wsc21papers/005.pdf . 세부 스키마는 제안이다.

### 2.2 물리적 선후, 논리 인과, 비교불가능, 경쟁

[확립/도출] Lamport(1978, Communications of the ACM 21(7), pp.558–565)의 happens-before 관계는 부분순서이며 총순서 확장이 가능하다. 논리적 총순서는 실제 선후의 추가 관측이 아니다. DES에서는 이를 모델의 실제 제약으로 옮긴다. https://lamport.org/pubs/time-clocks.pdf ; https://doi.org/10.1145/359545.359563 .

동일 틱 사건 집합 $E_k$에 대해 $e\prec f$인 근거를 별도 기록한다.

1. CAUSE: 사건 e가 f를 직접 생성(부모→자식)하거나 선행 거래를 성공시켜야 f가 정의됨.
2. TIME: 더 정확한 물리 시각 또는 법적/설비 시간 제약이 e가 먼저임을 증명.
3. CONTRACT: 사전 명세된 도크 예약, 자원 인수인계, 작업 승인/배차 시점, 생산 BOM 소비 등의 업무 전제.
4. 위의 추이 폐쇄. 순환이 나오면 명세 또는 사건 모델을 점검한다. 실제 동시 원자 거래를 그래프 순환으로 풀지 않는다.

$e\parallel f$는 $e\not\prec f$이고 $f\not\prec e$라는 의미다. 두 사건이 비교불가능하더라도 동일한 도크/재고/트럭을 두고 경쟁할 수 있다. 반대로 단순 프로그램 호출 순서, 객체 배열 순서, ID 크기, 큐 삽입순이 물리적 인과라는 근거는 없다. 동시 사건에서 인과를 지켜 순차/분산 결과를 동일하게 만들려는 기존 연구: Ki Hyung Kim, Yeong Rak Seong, Tag Gon Kim & Kyu Ho Park, 1997, Simulation Practice and Theory 5(3), 253–268, https://doi.org/10.1016/S0928-4869(96)00009-2 ; 공개 초록 https://www.sciencedirect.com/science/article/pii/S0928486996000092 .

### 2.3 TAKT 사건 DAG 후보 (프로젝트 제안)

| 사건 | 필수 선행 조건·간선 | 임의 순서일 가능성이 있는 쌍 |
|---|---|---|
| ARRIVE(v,d) | 실제 운행 종료, 도착 허용 시간 | 서로 다른 차량 도착; 같은 도크 요청은 경쟁 |
| UNLOAD_START(v,d) | 도착, 도크 할당, 화물 존재 | 두 독립 도크 시작 |
| UNLOAD_COMPLETE(v,p,q) | 해당 하역 시작 및 소요 시간 완료 | 서로 독립적인 하역 완료 |
| STOCK_POST(p,i,q) | 해당 화물의 하역 완료 및 실제 재고 사용 승인 | 독립 품목 입고; 같은 품목 입고는 용량 등 부수 효과 검토 |
| DOCK_RELEASE(d) | 점유 작업의 실제 종료 | 타 도크 해제 |
| TRUCK_RELEASE(v) | 하역/차량 작업 종료 및 해당 운전자의 합법적 배차 가능 상태 | 다른 트럭 해제 |
| WORK_RELEASE(j) | 외생 작업 지시의 release | 독립 작지 release |
| BATCH_START(j) / CONSUME | 라인 가용, 수요, 모든 BOM 확보 및 원자 예약 | 같은 재고를 경쟁하는 서로 다른 배치 |
| DISPATCH_REQUEST | 사전 정의된 관측 시점 | 독립 후보 계산 |
| DISPATCH_COMMIT(v,route) | 결정 결과, 트럭·운전자·적재·도크 등 제약 재검증 | 여러 가용 트럭의 독립 경로, 공유 자원 경쟁 제외 |
| ACCOUNT | 명시된 30초 비용 관측 경계 / 작업 종료 사건 | 비용 적분 순서가 수량·시간을 바꾸어서는 안 됨 |

하역과 STOCK_POST가 구현상 하나의 거래라면 쪼개지 않는다. DOCK_RELEASE와 TRUCK_RELEASE가 같은 거래인지도 현장 및 코드 확인 사항이다. TRUCK_RELEASE와 DISPATCH_COMMIT 간선은 해당 배차가 해제된 트럭을 이용할 때 필수다. 반면 트럭이 해제되기 전 스냅숏을 관측하도록 정의된 정책의 DISPATCH_REQUEST 자체에 무조건 TRUCK_RELEASE→REQUEST를 강제하면 정책 정보 집합을 바꾼다. 마찬가지로 재고가 실제로 사용 가능한 경계 이후에 생산이 예약될 때만 STOCK_POST→BATCH_START를 강제한다. 물리적 시각·계약이 없으면 충돌을 명시적으로 해결할 대안 팔이 필요하다. 위 표는 현장 SOP가 아닌 가설이다. 개념적 근거: https://informs-sim.org/wsc21papers/005.pdf ; https://www.cs.mcgill.ca/~hv/articles/DiscreteEvent/DEVS/p716-chow.pdf .

### 2.4 결정 스냅숏과 정보 공정성

[제안] 정책 $a$가 틱 $k$에서 볼 수 있는 정보 집합을 $\mathcal F_{k,p}$라 하고, 읽기 전용 결정 스냅숏 $S^{obs}_{k,p}$를 명시한다. $p$는 사전 정의된 관측 단계다.

$$A^a_k=\pi_a(S^{obs}_{k,p},U^a_k),\qquad A^a_k\in\mathcal A(S^{obs}_{k,p}).$$

$A$는 경로/트럭/수량 등 결정, $\pi$는 정책, $U$는 정책의 선택용 난수, $\mathcal A$는 관측 상태에서 합법적인 후보 집합이다. 실제 commit 시 재검증은 모든 정책에 동일한 규칙으로 한다. 기준 정책과 후보 정책이 같은 틱 번호에서 판단해도 한쪽만 하역 완료 후 상태를 보거나 한쪽만 트럭 해제 전에 후보를 확정한다면 동일 정보 비교가 아니다. 두 정책에 항상 동일한 실제 상태를 강요하는 것도 잘못이다. 앞선 정책 결정으로 인한 진짜 상태 차이는 허용하되 관측 시점·데이터 제공 규칙·행동 가능 빈도는 일치시킨다.

같은 틱 내 미래 정보의 사전 공개 금지, 순차 commit으로 인한 정책별 숨은 우선권 금지, 원자적 자원 예약, 정책 자체의 tie-break(예: 동일 점수 차량 선택)와 엔진 사건 tie-break의 구분을 계약에 기록한다. 이것은 본 보고서 설계이며 TAKT 구현 증거는 not found. 이론적 근거: https://lamport.org/pubs/time-clocks.pdf ; https://www.cs.mcgill.ca/~hv/articles/DiscreteEvent/DEVS/p716-chow.pdf .

## 3. 순서 의존의 수학적 검출

### 3.1 교환성과 허용 순열

[도출] 두 비교불가능 사건이 공통 시작 상태에서 모두 정의되어 있을 때

$$F_f(F_e(S))=F_e(F_f(S))$$

이면 그 상태에서 교환 가능하다. 단순히 마지막 재고만 같은 것으로는 부족하다. 비교에 미래 이벤트, 예약, 금전 원장, 난수 배정, 관측 가능한 출력, 실패 여부를 포함해야 한다. 둘 중 한 순서에서 precondition이 실패한다면 역시 순서 민감이다. $W_e\cap(R_f\cup W_f)=W_f\cap(R_e\cup W_e)=\varnothing$이고 숨은 공통 효과가 없으면 교환성의 충분조건으로 사용할 수 있다. 공유 상태가 있다는 사실만으로 필수 인과 간선을 만들면 안 된다. 합산처럼 교환 가능한 공유 쓰기도 존재한다.

$P_k=(E_k,\prec)$의 선형 확장 집합을

$$\mathcal L(P_k)=\{\sigma:\sigma\text{ is a permutation of }E_k,\ e\prec f\Rightarrow \sigma^{-1}(e)<\sigma^{-1}(f)\}$$

로 정의한다. $m=|E_k|$인 완전 무제약 집합은 $m!$개, 제약이 있으면 그 이하이다. 해당 상태에서 실행 불가능한 순서는 사전 물리 전제인지, 잘못된 원자성·경쟁 해결에 의한 실패인지 구별해 기록한다. 동시 자식이 실행 중 생기면 정적 목록만 뒤섞지 말고 동적으로 DAG를 확장하거나 체크포인트 분기를 한다. 근거: https://eudl.eu/pdf/10.4108/nstools.2007.2019 ; https://informs-sim.org/wsc21papers/005.pdf .

### 3.2 물류 최소 반례 (가상 산술, 실제 결과 아님)

가정: 한 라인에 수요가 있고 라인은 비어 있으며, 품목 X 재고 0개, 동일 틱에 1개 하역 완료 U와 1개 소비를 전제로 배치 시작을 검사하는 C가 있다. 물리적으로 사용 가능하다는 경계 계약은 아직 명시되지 않았고 두 사건의 실제 선후는 알려지지 않았다고 한다. 실패한 C는 다음 틱에만 재시도하고 정지 단가를 $c$ [비용단위/라인/30초 틱]라 한다.

| 순서 | C 관측 재고 | 결과 | 그 틱의 정지 장부 예 |
|---|---:|---|---:|
| U→C | 1 | 시작, 잔량 0 | 0 |
| C→U | 0 | 시작 실패, 잔량 1 | c |

두 사건의 입력은 동일하고, 차이는 단지 정의된 관측 시점과 처리 순서다. 입고가 경계에 이미 사용 가능해야 한다는 현장 명세 아래 두 번째 결과가 발생하면 인공 기아(artificial starvation)다. 반대로 C의 의사결정 시각이 실제로 먼저라면 정상 대기일 수 있으므로 둘을 혼동하지 않는다. 1틱 실패가 언제나 전체 작지 30초 지연에 그치는 것은 아니다. 후속 도크/차량/마감/배치의 분기로 전파될 수 있다. 전파는 가능성이지 측정치가 아니다. 원형 사례: Peschlow & Martini의 큐 enqueue/dequeue, 2007, https://eudl.eu/pdf/10.4108/nstools.2007.2019 .

차량 해제 반례: 가용 차량 수 0, 시각 경계에서 트럭 1대가 합법적으로 해제되고 배차 요청 발생. Release→snapshot이면 후보 1대, snapshot→Release이면 후보 0대. 정해진 관측 경계에서 해제가 이미 유효했어야 하는지에 따라 인공 배차 지연 판정이 달라진다. 도크가 빈 상태와 하역 예약의 경합도 같은 구조다.

정책 부호 반전 가능성을 보여주는 별도 가상 예: 두 순서 r1/r2에서 기준 비용 100/100, 후보 비용 99/101 비용단위라 가정하면 개선량(기준−후보)은 +1/−1. 동일한 물리 입력이라도 일방의 순서 선택만 보고 일반적인 비용 절감이라고 주장할 수 없다. 이것은 반증 논리를 위한 숫자이지 TAKT 측정값 또는 문헌 보고값이 아니다.

## 4. 세 가지 구현 방식과 권고

### 4.1 결정론적 tie-break: 재현 기준선

[관행] SimPy는 같은 시각에 이벤트 등록 순서를 이용해 처리 순서를 정하는 방식을 설명한다. OMNeT++ 6.2 매뉴얼 §4.1.3은 시간, 스케줄링 우선순위, 삽입순의 계층적 순서를 설명한다. https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html ; https://doc.omnetpp.org/omnetpp/manual/ . 이 방식은 재현에 유용하지만 엔진 ID/등록순이 실제 물리적 우선권인지에 대한 증거가 되지 않는다.

[제안] 기존 엔진 comparator를 먼저 보존한 뒤 별도 기준 팔에서는 DAG의 준비 집합(선행 사건이 처리된 사건)에서 사전 명세 priority, 안정적인 id로 결정론적 위상 정렬을 실시한다. 물리적 인과 간선은 priority보다 우선한다. 안정적 id는 시나리오+업무 객체+사건 의미+원인 식별자에서 구성하되 충돌을 점검한다. 생성 순번이나 배열 인덱스를 업무 우선순위로 사용하지 않는다. id 오름/내림, 타입 등록순, 저장 순서를 바꾸는 metamorphic test를 둔다. 출처: https://informs-sim.org/wsc21papers/005.pdf ; https://www.alessandropellegrini.it/publications/Pic23c.pdf .

2023년 Piccione & Pellegrini의 payload 비트 비교는 모델 정보가 없는 상황에서 결정론을 확보하는 실용적 비교 방법이다. 그러나 payload의 비트 패턴이 물리적 순서를 의미하거나 정책 편향이 제거됨을 증명하지는 않는다. 바이트 순서/직렬화/패딩/동일 payload의 의미를 명세해야 한다는 것은 우리 적용상의 주의다. 원문: https://www.alessandropellegrini.it/publications/Pic23c.pdf .

### 4.2 난수 tie-break: 재현 가능한 순서 스트레스

[제안] 인과적으로 준비된 경쟁 집합에 동일 분포의 우선권을 부여한다. 정책 A/B에서 사건 의미상 동일한 사건에 동일 순서용 키를 대응시키되 정책 고유 사건은 고유 키를 사용한다.

$$r_e=\mathrm{CBRNG}(K_{\rm tie},\mathrm{stableEventId}(e)),\qquad K_{\rm tie}\perp K_{\rm exo},K_{\rm policy}.$$

$r_e$는 무차원 우선권(이상적으로 균일 난수), K는 별도 도메인의 시드/키. 의사난수 구현에서 수학적인 독립성을 보장한다는 뜻이 아니라 독립적인 실험 키를 배정하고 다른 스트림 소비량으로 순서를 바꾸지 않는 설계다. 동률이면 추가 독립 키 및 고유 식별자로 해결하고 충돌 로그를 남긴다. Counter-based RNG의 원리: John K. Salmon, Mark A. Moraes, Ron O. Dror & David E. Shaw, 2011, SC11, https://thesalmons.org/john/random123/papers/random123sc11.pdf ; 공식 문서 https://random123.com/releases/docs/ .

난수 순서의 분포를 분명하게 적는다.

- 완전 antichain에서 i.i.d. 연속 균일 키를 정렬하면 각 순열의 확률은 $1/m!$이다(대칭성으로 도출).
- 일반 DAG에서 매 순간 준비 집합에서 균일 선택하거나 초기 random priority를 정해 위상 정렬하는 것은 일반적으로 선형 확장 전체에 균일하지 않다. 예: a→c, b는 독립. 준비 집합 균일 선택은 abc, acb, bac에 각각 1/4, 1/4, 1/2를 준다. 균일 선형 확장 목표라면 각각 1/3이어야 한다. 따라서 '무작위'와 '모든 허용 순서에 균일'을 구별한다(본 보고서 도출).
- 소규모 정적 DAG에서 완성 가능한 확장 수 $L(P\setminus v)$를 계산할 수 있다면 준비 사건 v의 선택 확률을 $L(P\setminus v)/L(P)$로 두어 균일 확장을 생성할 수 있다. $L(P)=\sum_{v\in\min P}L(P\setminus v)$, $L(\varnothing)=1$. 동적 사건 발생은 별도 분기 모델이 필요하다.
- 현장 순서의 확률 분포가 측정된 경우 이를 우선 사용한다. 균일 순서는 현실 확률이 아니라 명시적인 스트레스 분포일 수 있다.

[문헌 실험/논쟁] McGlohon & Carothers(2021)는 영지연 자식의 단순 독립 키가 인과를 깨는 문제, 부모 키에 독립 난수를 더하면 긴 후손 사슬이 불리해지는 문제를 설명한다. 논문의 사전식 키 벡터는 부모의 prefix에 값을 추가하는 방식이다. WSC §4.3 Assumption 6은 부모와 그 영지연 자식 사이에 그 부모와 관계없는 사건이 끼어들지 않는다는 제한을 둔다. 따라서 임의 DAG의 모든 선형 확장에 대한 균일 분포라는 주장이 아니다. TAKT에서 독립 하역 사건이 사슬 중간에 물리적으로 개입할 수 있다면 해당 가정을 자동 채택하지 않는다. 출처: https://informs-sim.org/wsc21papers/005.pdf ; https://arxiv.org/abs/2105.00069 .

### 4.3 원자적 단계 갱신 (atomic phase update)

[확립/형식론] Classic DEVS의 select 방식과 달리 Parallel DEVS는 동시 입력을 bag으로 다루고 내부/외부 충돌에 대한 confluent transition을 명시한다. Chow & Zeigler, 1994, WSC, https://www.cs.mcgill.ca/~hv/articles/DiscreteEvent/DEVS/p716-chow.pdf .

축약 표기:

$$M=(X^b,Y^b,S,\delta_{\rm int},\delta_{\rm ext},\delta_{\rm con},\lambda,ta).$$

$X^b,Y^b$는 입력·출력 사건 bag, S 상태 집합, $ta:S\to\mathbb R_{\ge0}\cup\{\infty\}$ 시간 진행(초), $\lambda$는 출력, $\delta_{\rm int}:S\to S$, $\delta_{\rm ext}:Q\times X^b\to S$, $Q=\{(s,e):0\le e\le ta(s)\}$ 및 $\delta_{\rm con}:S\times X^b\to S$는 상태 전이이다. e는 경과시간(초). 구현별 표기 차이가 있을 수 있다. 충돌 시 어떤 전이를 택할지 명시하는 formalism이지 물류에서 무조건 입고 우선이라는 뜻이 아니다.

[제안] 현재 콜백 순서 자체를 물리 의미로 간주하지 않고 다음의 원자 단계 대안을 만든다. 이 표는 예시 모델 계약이며, 사전에 현장 업무 의미를 확인해야 한다.

| 단계 | 읽기 / 쓰기 | 제약 |
|---|---|---|
| P0 수집 | 경계까지 실제 완료된 사건, 수요 release, 운전자 시간, 이전 상태 | 경계 이후 입력은 관측 금지 |
| P1 물리 완료 | 하역/생산 완료, 입고 승인, 도크/트럭 해제를 후보 효과로 작성 | 동일 화물 이중 하역 및 시간 역전 금지 |
| P2 원자 commit | P1의 합법적 재고/자원 변경 및 외생 수요 반영 | 순수 합산 또는 명시적 용량/경쟁 해결 |
| P3 배치 시작/소비 | 확정된 재고·라인·수요에서 모든 BOM 확보, 원자 예약/소비 | 부분 소비 금지, 재고 음수 금지 |
| P4 결정 스냅숏 | 모든 정책에 동일 정의의 관측 시점, 읽기 전용 상태 | P3 전 관측이 실제 계약이라면 P3/P4 관계를 별도 명세 |
| P5 배차·자원 예약 | 후보 행동을 검증하여 원자 commit | 중복 배차/도크 점유, 운전 제약 위반 금지 |
| P6 장부/미래 | 고정 경계에서 원장 및 실패 이유 기록, 미래 이벤트 enqueue | 물리 경과 없는 microstep마다 정지 비용을 부과하지 않음 |

예를 들어 사용 가능 재고 $I_{pi}^*$ [개], 확정 입고 $u_e$ [개], 합법적으로 확정된 배치 집합 $J_p$와 배치별 BOM $b_{ji}$ [개/배치], 소비 이외의 반출 $o_{pi}$ [개]라면,

$$I_{pi}^*=I_{pi}^{-}+\sum_{e\in U_{pi}}u_e,\qquad I_{pi}^{+}=I_{pi}^{*}-\sum_{j\in J_p}b_{ji}-o_{pi}\ge0.$$

모든 품목 및 차량/도크의 제약을 동시에 만족할 때만 거래를 commit한다. $I^-,I^+$는 경계 전/후 수량. 창고 용량 또는 입고검사 제약이 있다면 P2 합산 전에 별도 해결. 집합의 결정은 기존 정책에 속하는 우선권과 물리 제약을 유지한다. 예약을 실제 소비와 함께 이중 차감하지 않도록 보유/예약/가용을 구분한다. 단순히 순서를 바꿔 일괄 입고시키는 것은 도크 처리능력이나 법적 가능 시점을 바꿔선 안 된다.

0시간 사건은 $(t,\mu)$의 논리적 microstep으로 처리하되 물리 시간이 흐른 것으로 비용이나 운행시간을 더하지 않는다. 유한 종료 조건, 반복 상태/무진전 검출, 원인 trace를 둔다. 고정 단계 사이에 실제 30초 지연을 삽입하거나 자식 사건을 무조건 다음 틱으로 미루지 않는다. 실제 처리기간은 따로 보존한다. 원자 단계 자체를 바꿀 때는 현재 의미론과 다른 실험 팔로 보고한다. 근거: https://www.cs.mcgill.ca/~hv/articles/DiscreteEvent/DEVS/p716-chow.pdf ; https://informs-sim.org/wsc21papers/005.pdf .

### 4.4 선택 표

| 방법 | 재현 | 인과 보장 | 비편향/강건성 | 비용 |
|---|---|---|---|---|
| 기존 삽입순/고정순 | 동일 큐 조건에서 가능 | 별도 명세 필요 | 순서 하나만 관찰 | 낮은 구현비 예상 |
| DAG+안정 키 | 가능 | DAG 간선이 옳다면 보장 | 잔여 순서 편향 가능 | 위상 정렬 |
| DAG+별도 난수 | 순서 시드 고정 시 가능 | 준비 집합에서만 뽑으면 보장 | 분포 조건부 탐색; 현실 무편향은 별도 | 키·큐 및 반복 비용 |
| 원자 phase / confluence | 명세·경쟁 해결 고정 시 가능 | 모델 의미가 맞을 때 | 암묵적 중간 상태 제거, 단계 편향은 검증 필요 | 거래 검증/버퍼 |
| 체크포인트 분기 | 기록한 순서 재현 가능 | 허용 순서만 선택 | 탐색 범위 안에서 최악/최선 추정 | 분기 수에 따라 증가 |

정성 비교는 본 보고서 도출. 근거: https://eudl.eu/pdf/10.4108/nstools.2007.2019 ; https://informs-sim.org/wsc21papers/005.pdf ; https://www.alessandropellegrini.it/publications/Pic23c.pdf .

## 5. 문헌 조사 결과

### 5.1 지정 출처 1: ROSS, McGlohon & Carothers (2021)

Neil McGlohon & Christopher D. Carothers, Toward Unbiased Deterministic Total Orderings of Parallel Simulations with Simultaneous Events, 2021 Winter Simulation Conference, DOI 10.1109/WSC52266.2021.9715459 (IEEE 등록 2022년, 학회 발표 2021년).
- 지정 IEEE: https://ieeexplore.ieee.org/abstract/document/9715459
- 학회 공개 원문: https://informs-sim.org/wsc21papers/005.pdf
- 상세 기술보고서: https://arxiv.org/abs/2105.00069 ; https://nmcglo.com/public-files/papers/2021_arxiv_ordering.pdf
- WSC PDF 표지의 이름 표기는 오탈자로 보이는 차이가 있어 arXiv 저자명과 논문 본문을 따른다.

[문헌 실험] WSC §5–6 및 기술보고서 §5–6: PHOLD(동시 사건 희소), Event-Ties(정수 시간·영지연 사슬), Event-Ties-Stress(영지연 트리), 네트워크 모형을 비교. 다음은 보고값이며 TAKT 측정이 아니다.

| 실험 | 보고 결과 | 출처 |
|---|---|---|
| PHOLD | 기술보고서에서 200만 LP, 목표 remote 10%, 약 13억 net events. 순서용 키의 실행비 증가, 높은 병렬화에서 절대 격차 작아짐 | https://nmcglo.com/public-files/papers/2021_arxiv_ordering.pdf §6 |
| Event-Ties | 65,536 LP, 목표 remote 50% 설정, 39,190,528 net events(Table 2); 순서 민감한 상태의 재현성 시험 | https://nmcglo.com/public-files/papers/2021_arxiv_ordering.pdf §6 |
| Event-Ties-Stress | 131,072 LP, 깊이 5의 3분기 영지연 트리, 약 39억 total events, 목표 remote 10%; 기존 ROSS는 순차 외에 진전이 매우 어려웠다고 보고 | https://nmcglo.com/public-files/papers/2021_arxiv_ordering.pdf §6 |
| CODES 네트워크 | 3,078노드 Dragonfly 중 2,048노드 LAMMPS 통신 workload, 1,000회; 모델 RNG 고정, tie RNG만 변경, 시간에 추가하던 noise 제거. 최대 패킷 지연 및 최대 통신 시간 분포가 달라짐 | https://informs-sim.org/wsc21papers/005.pdf §6.1/Fig.5 |

기술보고서 Table 2의 LP1 최종값(모형의 상태값, 물리 단위 not found)을 비교하면 다음과 같다. 각 행의 net events는 동일하게 39,190,528이다.

| Rank 수 | TB 없음 | TB 있음 |
|---:|---:|---:|
| 1 | 35.0814 | 34.7264 |
| 32 | 34.4111 | 34.7264 |
| 128 | 34.4010 | 34.7264 |

출처: https://nmcglo.com/public-files/papers/2021_arxiv_ordering.pdf Table 2. 이벤트 수 일치만으로 결정론을 확인할 수 없다는 점이 특히 중요하다. WSC 연구의 강건성 결과는 네트워크/병렬 실행에서 얻은 것이며, 단일 스레드 TAKT의 시간 비용 절감률은 not found. 그림의 정밀 runtime 값과 histogram 빈도는 원문 그림 캡처 접근 실패로 수치화하지 않았다.

### 5.2 지정 출처 2: Piccione & Pellegrini (2023)

Andrea Piccione & Alessandro Pellegrini, Practical Tie-Breaking for Parallel/Distributed Simulations, 2023 IEEE/ACM 27th International Symposium on Distributed Simulation and Real Time Applications (DS-RT), pp.74–83, DOI 10.1109/DS-RT58998.2023.00018.
- 지정 IEEE: https://ieeexplore.ieee.org/abstract/document/10305602
- 저자 공개 원문: https://www.alessandropellegrini.it/publications/Pic23c.pdf
- 저자 서지: https://www.alessandropellegrini.it/publications/Pic23c.html
- 대학 서지: https://art.torvergata.it/handle/2108/363224

[문헌 실험] 이벤트 payload 비교 기반으로 순차/병렬 실행의 재현성을 확보하는 접근이다. ROOT-Sim 연구의 Fig.5~9 및 결과 절에서 PHold처럼 tie가 드문 경우 차이는 크지 않았으나 E-TIES의 쉬운/어려운 설정에서는 큐 추출 비용 차이가 커졌고 rollback 증가만으로 성능 차이를 설명하지 못했다. TBC 사례의 거시 결과에는 눈에 띄는 차이가 없었지만 tie-break 없이 같은 PRNG 시드로도 궤적이 조금 달랐다고 보고한다. 즉 순서 문제는 모델별로 효과가 다르며, 결정론의 가치는 디버깅에도 있다. 정확한 그래프별 시간·비율은 캡처 실패로 not found. 출처: https://www.alessandropellegrini.it/publications/Pic23c.pdf (Figs.5–9).

[비교] 2021년 방식은 비교불가능 순서의 무작위 탐색을 지원하고, 2023년 방식은 결정론적이고 모델 도움 없이 적용 가능한 비교를 중심에 둔다. 둘 다 물리적 정답이나 배차 우위 강건성의 자동 보증은 아니다. 출처: 위 두 논문의 원문.

### 5.3 지정 출처 3: Carboni (2019)

John M. Carboni, The Effect of Modeling Simultaneous Events on Simulation Results, Air Force Institute of Technology 석사학위 논문, 2019-03-22, AFIT-ENG-MS-19-M-014, DTIC AD1074721.
- https://scholar.afit.edu/etd/2249/
- 원문 다운로드 시도: https://scholar.afit.edu/cgi/viewcontent.cgi?article=3250&context=etd (403)

[확인: 기관 초록] 일반 DES 순서 결정과 Classic DEVS의 명시적 선택을 비교하고 PythonPDEVS를 사용했다. 기관 초록은 동시 사건 선택의 명시적 모델링이 결과에 중요한 영향을 줄 수 있다고 보고한다. **실험별 수치·모델 파라미터·표·코드: not found**. 원문 다운로드가 차단되었고 대체 원문을 확보하지 못했다. 초록을 전문인 것처럼 인용하지 않는다.

### 5.4 Peschlow & Martini (2007): 순서 분기와 비용

Patrick Peschlow & Peter Martini, A Discrete-event Simulation Tool for the Analysis of Simultaneous Events, NSTools '07, Nantes, 2007-10-22. https://eudl.eu/pdf/10.4108/nstools.2007.2019 ; https://doi.org/10.4108/nstools.2007.2019 . 저장소 게시일은 2010년으로 표시되지만 원문 학회 연도 2007년을 따른다.

[문헌 실험] MOOSE는 분기, 저장/복원 및 공유 LP cloning을 사용한다. 원문 §4.4의 합성 설정은 300 LP, 각 초기 사건 3개, 지정한 동시 사건 3개씩 두 묶음, 1,000 가상 시간단위, 4대 1.8 GHz 호스트, 여러 반복과 95% CI이다. 3!×3!=36개 분기. 비용 비율 $BO=t_{\rm branching}/t_{\rm tiebreak}$ (무차원; t는 실행 wall time).

| 동기화 방법 | 36분기 BO(원문 근사 보고값) |
|---|---:|
| optimistic | 18.5 |
| conservative deadlock detection | 3 |
| synchronous/global clock | 1.3 |
| conservative deadlock avoidance | 35 |

출처: https://eudl.eu/pdf/10.4108/nstools.2007.2019 §4.4. 고전적인 독립 분기 비용의 기준은 약 36배였으나 공유 효과에 따라 달라졌다. TAKT의 copy-on-write 분기 가능성에는 유의미한 근거이나 1.3배 비용을 기대값으로 사용할 수 없다. MOOSE 현재 재현 가능한 공개 코드/버전: not found.

### 5.5 형식적 선례 및 일반 구현

| 자료 | 확인 내용 | URL |
|---|---|---|
| Lamport, 1978, CACM | 인과적 부분순서와 총순서 확장의 구별 | https://lamport.org/pubs/time-clocks.pdf |
| Chow & Zeigler, 1994, WSC | Parallel DEVS의 동시 충돌 및 confluence | https://www.cs.mcgill.ca/~hv/articles/DiscreteEvent/DEVS/p716-chow.pdf |
| Kim, Seong, Kim & Park, 1997, Simulation Practice and Theory | 순차/분산 DEVS의 인과 일치 순서; 초록 확인, 상세 측정값 not found | https://doi.org/10.1016/S0928-4869(96)00009-2 |
| SimPy 공식 매뉴얼 | 동일 시각 등록 순서, 양자화로 인한 동시성 | https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html |
| Ciw 공식 문서 | 동시 예약 사건에서 균일 난수 선택을 구현; 단 일반 DAG의 전체 확장 균일성 증명은 아님 | https://ciw.readthedocs.io/en/latest/Background/mechanisms.html |

**문헌의 공통점:** 임의 순서로 인해 결과가 바뀌는 문제와 재현성 문제가 실재한다. **논쟁/조건부:** 어떤 순서를 '정답'으로 정할지, 균일 순서 평균을 실제 기대값으로 볼지, 얼마만큼의 계산 비용을 지불할지. **미확인:** 30초 자동차 인바운드 물류에 대한 보편적 bias 크기, 인공 기아 비율, 최소 안전 틱, 비용/정시율 개선 부호의 변화량. not found.

## 6. 공개 구현과 재현용 벤치마크

### 6.1 공개 소스·도구

| 구현 | 확인 범위·활용 | URL |
|---|---|---|
| ROSS | 공개 저장소, v8.0.0에서 별도 core RNG, 영지연 tie, 사용자 priority 도입(공식 릴리스 설명). 모델과 core RNG 시드 분리 | https://github.com/ROSS-org/ROSS ; https://ross-org.github.io/announcement/release-8.0.0.html |
| ROSS core | v8.0.0의 core/tw-event.c, ross-types.h 및 queue 디렉터리 존재를 GitHub API로 확인. 정확한 이식 전 소스 검토 필요 | https://github.com/ROSS-org/ROSS/blob/v8.0.0/core/tw-event.c ; https://github.com/ROSS-org/ROSS/blob/v8.0.0/core/ross-types.h ; https://github.com/ROSS-org/ROSS/tree/v8.0.0/core/queue |
| PHOLD | v8.0.0 models/ 디렉터리에서 phold 확인. 순서 키의 기본 오버헤드/실행률 대조군 | https://github.com/ROSS-org/ROSS/tree/v8.0.0/models/phold ; https://ross-org.github.io/ROSS-docs/docs/html/phold-gvt-hook_8main_8c_source.html |
| ROSS Event-Ties / Stress | 2021 기술보고서에 생성 알고리즘 및 파라미터 있음. v8.0.0 models/에는 PHOLD만 확인; 전용 벤치마크 원본 공개 코드 URL not found. 논문 알고리즘 기반 독자 구현 가능 | https://nmcglo.com/public-files/papers/2021_arxiv_ordering.pdf ; https://api.github.com/repos/ROSS-org/ROSS/contents/models?ref=v8.0.0 |
| PythonPDEVS | 공식 문서에 Classic/Parallel DEVS, 간단한 큐, RNG, checkpoint, scheduler 예시 항목 확인. 공개 GitHub 미러 존재; AFIT 모델 원본 동일 여부 not found | https://msdl.uantwerpen.be/documentation/PythonPDEVS/ ; https://github.com/capocchi/PythonPDEVS |
| xDEVS Python | 공개 저장소와 xdevs/examples/devstone 경로를 GitHub API로 확인. 독립 비교용 | https://github.com/iscar-ucm/xdevs.py ; https://github.com/iscar-ucm/xdevs.py/tree/main/xdevs/examples/devstone |
| DEVStone | Ezequiel Glinsky & Gabriel A. Wainer, 2005, DS-RT, pp.265–272; 구조별 성능 합성 벤치마크. 후속 Gabriel Wainer, Ezequiel Glinsky & Marcelo Gutierrez-Alcaraz, 2011, SIMULATION 87(7), 555–580. 물류 정책 정확성 자체의 벤치마크는 아님 | https://doi.org/10.1109/DISTRA.2005.18 ; https://doi.org/10.1177/0037549710395649 |
| pyjevsim | 공식 문서에 zero-delay, LI/HI/HO 토폴로지, 다른 DEVS 엔진과 비교 runner 기재 | https://pyjevsim.readthedocs.io/en/latest/benchmark.html |

현 조사에서 소스를 다운로드·빌드·실행하지 않았다. 라이선스 세부, 실험 코드의 커밋 SHA, ROSS와 PythonPDEVS의 성능 수치 재측정: not found. 코드를 TAKT에 이식하는 것은 이 연구의 요구가 아니므로 엔진 교체를 추천하지 않는다.

### 6.2 TAKT용 미세 벤치마크 설계 (전부 제안/예상 결과)

| ID | 시험 | 오라클 |
|---|---|---|
| M1 | 동일 틱 독립 두 사건; 각기 다른 재고 키 변경 | 모든 허용 순서에서 전체 상태/장부/미래 이벤트 동일 |
| M2 | 하역 1개/배치 요구 1개/초기 재고 0 | 물리 경계 규칙에 따라 시작 또는 대기; 불법 순서 금지, §3 반례 재현 |
| M3 | 트럭 해제와 배차 | 해제 유효 시점에 맞는 동일 관측 후보; 중복 배차 없음 |
| M4 | 도크 1개, 도크 해제, 대기 차량 두 대 | 실제 예약/큐 우선권 존중, 미정 경쟁은 명시적으로 해결 |
| M5 | BOM A/B, 한 품목만 부족, 두 독립 입고 | 부분 소비 금지, 모든 부품 확보 여부 일치 |
| M6 | 두 배치가 한 품목 1개 경쟁 | 하나만 승인, 나머지는 명시된 이유로 실패 |
| M7 | 영지연 부모→자식→손자 및 독립 사건 | 인과 위반 0; 삽입순·ID 역전에도 명세 유지 |
| M8 | 영지연 cycle | 유한 종료 또는 명시적 오류; 정지 비용 중복 금지 |
| M9 | 같은 경계 마감과 작지 완료/종료 horizon | 기존 inclusive/exclusive 정의와 정확히 일치 |
| M10 | 운전시간 한계, 휴식 완료, 배차가 같은 경계 | 기존 시간/법적 전제 위반 0 |
| M11 | 같은 틱 여러 배차가 트럭·도크·화물 경쟁 | 원자 예약·수량 보존, 모든 정책의 동일 제약 |
| M12 | Event-Ties 사슬 및 Stress 트리, 동시 fan-in/out | 같은 고정 시드/규칙에서 trace hash 동일; 다른 허용 순서는 의도대로 차이 |

M1~M12의 숫자와 사례는 합성 시험 설계다. 원리 출처: https://eudl.eu/pdf/10.4108/nstools.2007.2019 ; https://informs-sim.org/wsc21papers/005.pdf ; https://www.cs.mcgill.ca/~hv/articles/DiscreteEvent/DEVS/p716-chow.pdf .

## 7. 외생 난수 매칭과 순서 난수의 분리

[확립] Common Random Numbers(CRN)의 목적은 정책 간 차이의 추정 분산을 줄이는 것이다. Paul Glasserman & David D. Yao, 1992, Management Science 38(6), 884–908, https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers .

$$\operatorname{Var}(Y_B-Y_A)=\operatorname{Var}(Y_B)+\operatorname{Var}(Y_A)-2\operatorname{Cov}(Y_B,Y_A).$$

$Y_A,Y_B$는 정책별 비용/정시율 등 동일 단위의 확률 변수. 양의 공분산이면 동일 횟수의 독립 비교보다 짝 비교 분산이 줄지만 항상 보장되지는 않는다. 동일 시드라는 문자열이 동일 외생 실현을 의미하는 것은 아니다. 실행 순서/정책에 따라 RNG 소비 횟수가 달라지면 대응이 어긋날 수 있다(이 프로젝트에 대한 설계상 도출).

| 난수 영역 | 키 예시 (제안) | A/B 간 대응 | 순서 교환 실험 |
|---|---|---|---|
| 외생 수요/고장/환경 | board, replicate, source, stable occurrence id | 동일 외생 기회에 동일 draw | 고정 |
| 운행/서비스의 확률적 입력 | 물리적 서비스 기회/트럭/경로/방문·시각 등 사전 계약에 맞는 키 | 의미가 대응되는 기회만 매칭 | 원래 잠재 변수 고정 |
| 정책 선택 | policy namespace, decision id, replicate | 규칙에 따라 공통 또는 독립, 사전 선언 | 고정 결정 재생 단계에서는 사용하지 않음 |
| 엔진 tie-break | replicate, tie replicate, stable event id | 공유되는 사건은 같은 우선권; 없는 사건은 고유 키 | 이 영역만 바꿈 |

$K_{\rm tie}$를 변경해도 $K_{\rm exo}$의 입력 테이프 hash가 변하면 실험 무효. 정책에 따라 발생 여부가 달라지는 서비스/고장(예: 누적 사용시간 기반)은 실제 발생 시각까지 강제 고정하는 것이 아니라 잠재 난수·위험모형·외생 자극을 고정한다. 순서만을 비교하는 국소 실험에서는 공통 체크포인트의 이미 예약된 사건을 고정할 수 있다. 전체 정책 재실행에서 내생 상태에 따른 실제 발생 시각의 차이는 진짜 효과일 수 있다. ROSS v8의 모델 RNG와 core RNG 분리 사례: https://ross-org.github.io/announcement/release-8.0.0.html ; counter-based RNG: https://random123.com/releases/docs/ .

## 8. 실제 반증 실험 프로토콜

### 8.1 Stage A: 계측만 켜고 기존 결과 봉인

기준판 현재 커밋, 판 입력 hash, horizon, 모든 난수 키·RNG 버전, 외생 입력/잠재 난수 hash, 장부 버전, 법규 설정, 정책 커밋/파라미터, 의사결정 관측 단계, 정렬 comparator를 실행 매니페스트로 남긴다. 계측 off/on에서 기존 결과가 동일한지 먼저 확인한다. 보고 스키마(제안):

| 범주 | 필드 |
|---|---|
| 이벤트 | tick, physicalTimeIfKnown, phase, stableEventId, parentIds, eventType, source/destination, readSet, writeSet, rank, tieKey, comparator |
| 상태 | snapshotHash, before/afterHash, inventoryAvailable/reserved, lineState, dockState, truckState, legalCounters, pendingEventsHash |
| 결정 | decisionId, policyId, observationPhase, observationHash, eligibleSetHash, action, rejectedReason |
| 장부 | entryId, workOrderId, plantId, interval, category, quantity, rate, amount, blockedReason |
| 무작위 | modelKey, exogenousTapeHash, tieKeyNamespace, semanticDrawId, replicateId |
| 재생 | checkpointId, restoreHash, divergenceFirstEvent, causalEdgesWithReason, attemptedOrder, legalityVerdict |

내부 상태에 숨은 전역 변수, RNG 상태, 생성/삭제 대기 사건, 원장도 복원 범위에 포함한다. 기준판 생성 및 복원 반복에서 일치하지 않으면 다음 단계의 순서 효과를 해석하지 않는다. 근거: https://eudl.eu/pdf/10.4108/nstools.2007.2019 .

### 8.2 Stage B: 동일 결정 고정, 순서만 변경하는 국소 반사실

1. 첫 동시 충돌 직전 상태 $S_0$를 저장. 동일 외생 사건 집합과 payload, 결정(action), 시간, 수량, 난수, 기존 판정/장부를 고정.
2. 사건별 필수 간선의 근거를 붙이고 비교불가능 쌍만 고른다. 이미 알려진 실제 시간 순서를 깨지 않는다.
3. 기준 허용 순서와 인접한 비교불가능 사건을 교환한 순서(또는 DAG의 전체/샘플 확장)를 동일 체크포인트에서 각각 실행.
4. 정책 함수는 이 단계에서 다시 호출하지 않고 기존에 기록한 결정의 시각/내용을 재생한다. 결정이 달라진 상태에서 불가능하면 강제 실행하거나 법규를 우회하지 말고 ACTION_INFEASIBLE 및 최초 precondition 차이를 기록. 이후 궤적의 비교는 공통 실행 가능 구간으로 제한한다.
5. 틱 종료 전체 상태/원장/미래 사건/실패 원인 hash를 비교하고 첫 분기 지점 확인. 필요하면 정책 동일 규칙 재생으로 확장하되 고정 결정 단계와 구별한다.

현재 프로젝트 체크포인트와 copy-on-write 분기 존재는 내부 요약에만 기초한다(공개 URL not found). 연구 근거: MOOSE, https://eudl.eu/pdf/10.4108/nstools.2007.2019 .

[정의] 동일 시작 상태에서 같은 물리 사건과 고정 행동의 허용 두 순서가, 원장/재고/합법적인 실행 가능성/blocked 여부에서 달라지는 경우를 순서 의존 증거로 기록한다. 그 차이가 실제 물리 제약과 모순되면 구현 결함의 강한 증거다. 단, 순서 미정인 진짜 경쟁의 결과 차이는 구현 오류라고 자동 분류하지 않는다.

분기 최적화: 충돌 그래프(공유 읽기/쓰기/생성/예약/원장), 독립 연결요소, 검증된 교환성, 전상태 hash의 동치에 따라 중복 분기를 줄인다. 미래 사건·난수까지 같다는 것이 확인되지 않으면 최종 재고만 같은 가지를 병합하지 않는다. 제한된 탐색에는 완료한 허용 순서 수, 잘라낸 분기 기준, 남은 범위, 시간 예산, 최소/최대가 표본인지 전수인지 표시한다.

### 8.3 Stage C: 전체 짝 정책 실험 (결정은 정책마다 재계산)

| 팔 | 시간 해상도 | 순서 의미 | 비교 목적 |
|---|---:|---|---|
| C0 | 30초 | 기존 엔진 | 기존 개선 재현 |
| C1 | 30초 | 인과 DAG + 안정 ID | 명시적 결정론 |
| C2 | 30초 | DAG 내 무작위 순서, 동일 tie seed pairs | 순서 민감도 |
| C3 | 30초 | 원자 phase/confluence | 상태 가시성 대안 |
| C4 | 15초 | 동일 의미, 외생 테이프 유지 | 시간 양자화 민감도 |
| C5 | 5초 | 동일 의미 | 시간 양자화 민감도 |
| C6 | 1초 또는 event-time 참조 | 동일 의미 | 수렴/잔여 tie 확인 |

각 팔에서 기준 정책 A와 후보 정책 B를 동일 입력/외생 시드로 짝지어 실행한다. 가능한 경우 tie seed도 짝지운다. C0와 C2의 차이는 순서 처리 방법, C2와 C3의 차이는 충돌 의미, C2와 C4~C6은 동일 의미를 유지했을 때의 해상도 차이를 목표로 한다. C3가 의미 계약을 변경한다면 명시적으로 대안이라 표시한다. C4~C6은 기존 의미 팔과 무작위 순서 팔 양쪽에서 실행하는 교차 설계가 이상적이다. 실행 환경과 시간 예산에 따라 축소할 수 있지만 누락 셀과 이유를 남긴다.

권고 초기 탐색: 현재 사용 중인 독립 시드 목록을 봉인하고, 각 시드에서 예시로 8개 순서 시드를 실행. 표준오차와 최악 사례를 파악한 뒤 새 외생 시드로 독립 확인. 8은 예산 설계 예시이며 충분한 표본이라는 증거는 not found. 기존 시드에서 정책을 선정한 경우 해당 시드 실험은 탐색으로 표시한다.

### 8.4 해상도 변경 시 장부·물리·법규 불변

$\Delta_0=30$초, 새 $\Delta\in\{15,5,1\}$초. $T=743400$초(Leipzig 예)를 고정하면 틱 개수는 각각 49,560, 148,680, 743,400개(산술 도출). 기존 판의 종료 경계 처리 정의를 먼저 확인한다.

- 원래 외생 사건의 물리 시각, 수요 수량, 초기 재고, 지도, 운행/하역/생산 소요시간, 휴식 요건을 초 단위로 고정하고 재양자화한다. 실제 입력이 30초 틱만 존재하면 15/5/1초의 하위 시각을 복원할 수 없다. 숨은 sub-tick offset을 임의로 실제라고 하지 않는다. 경계 정렬 유지 arm과 독립적으로 사전 지정한 offset 스트레스 arm을 구별하고, 현장 정밀 시각 분포는 not found로 남긴다.
- 정책 판단 주기/재시도 주기는 기존 물리 초로 보존한다. 1초 틱에서 배차를 30배 자주 호출하는 것은 별도 정책 변화 팔이다. 실제 조건 충족 시 즉시 시작이 기존 명세라면 그 조건 평가 방식을 동일하게 유지한다.
- 기존 운행/휴식 제한을 틱 수가 아니라 물리 시간으로 동일하게 변환한다. 예: 내부 기준 540×30=16,200초 연속 운전, 1,080×30=32,400초 일일 운전, 90×30=2,700초 휴식, 1,320×30=39,600초 일일 휴식. 기존 내부 규칙의 산술 변환이며 법규의 독립 검증은 아니다. 모든 팔 동일 예외·달력·시간 기준.
- 정지 단가 $c_p^{30}$ [비용단위/라인/30초], 지각 단가 $r_j^{30}$ [비용단위/개/30초] 및 시간에 비례하는 임금·보유 비용은 초 단가를 유지한다. 상세 기존 단가 not found.
- 장부의 평가 시각도 보존하는 엄격한 비교 arm과, 물리 시간 적분으로 변경하는 보조 arm을 구별한다. 전자는 원래 30초 계측 경계에서 원래 조건·기존 반올림·종료 규칙을 적용한다(예: 세밀한 물리 상태를 30초 경계에서 평가). 후자는 동일 단가의 시간 적분이지만 샘플링 의미 변경이므로 보조 분석으로 명시한다.
- 지각은 기존과 동일하게 작지 close 때 한 번만 계상. 미완료 작지의 지각 비용은 여전히 0. 새 terminal charge 금지. 지각 반올림도 기준 arm에서는 원래 틱 변환을 사용하고, 물리 초 기반 정확 지각은 별도 지표. 통행료 등 사건별 단가는 해상도에 따라 나누지 않는다. 연료 등 비시간 항목은 기존 물리 거리/사용량 규칙 유지.

상술은 본 보고서의 실험 통제 및 단위 도출이다. 양자화 문제의 출처: https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html . 자동차 물류에 특화한 해상도 수렴 표준·수치: not found.

## 9. 평가 지표와 산식

### 9.1 기존 원장과 별도 진단

[내부 계약 및 단위 도출] horizon $T$ [초], 원래 틱 인덱스 $k=0,\dots,N_0-1$, $N_0=T/30$. $H_{pk}\in\{0,1\}$은 기존 정지 과금 조건(대기 수요/자재 부족 등 정확한 기존 predicate를 재사용)이 참이면 1이다.

$$C_{\rm stop}^{30}=\sum_p\sum_{k=0}^{N_0-1} c_p^{30}H_{pk}.$$

$$C_{\rm late}^{30}=\sum_{j:\mathrm{closed\ in\ horizon}} q_j r_j^{30}\max(0,k_j^{close}-k_j^{due}).$$

$q_j$ [개/작지], $k^{close},k^{due}$ [틱], $r^{30}$ [비용단위/개/틱]. 폐쇄 여부/경계 포함 규칙은 기존 원장 그대로다. 전체 비용

$$C=C_{\rm stop}+C_{\rm late}+C_{\rm truck}+C_{\rm inventory}+C_{\rm other}.$$

모든 C는 비용단위. 시간 적분 보조 arm의 정지 비용은

$$C_{\rm stop}^{time}=\sum_p(c_p^{30}/30)\int_0^T H_p(t)\,dt\quad\text{또는}\quad \sum_{p,k}(c_p^{30}\Delta/30)H_{pk}^{\Delta}.$$

지각의 초 단위 보조 지표는 closed 작지에 대해 $q_j(r_j^{30}/30)\max(0,t_j^{close}-t_j^{due})$이다. 원래 샘플링을 적분으로 바꾼 것은 대안 평가이며 원장 항목을 임의로 대체하지 않는다.

정시율(사용자의 기존 정의):

$$O=\frac{\sum_{j\in\mathcal D_T}\mathbf1(\mathrm{closed}_j\land t_j^{close}\le t_j^{due})}{|\mathcal D_T|},\qquad \mathcal D_T=\{j:\text{due date inside run}\}.$$

$O$는 0~1 비율, %로 보고할 때 100배, 정책 차이는 percentage point(pp). 분모가 0이면 NA(0%로 처리하지 않음). 동일 외생 작지 집합·마감 경계를 보존한다. 주문 분할/병합이 정책에 따라 달라진다면 원래 외생 작지 기준으로 매핑한다. 출처: 프로젝트 브리프 00-PROJECT-BRIEF.md, 내부 자료 공개 URL not found.

### 9.2 동시성 진단 (새 지표, 기존 장부에 더하지 않음)

| 지표 | 정의와 단위 |
|---|---|
| 동시 사건 비중 | $\sum_k |E_k|\mathbf1(|E_k|\ge2)/\sum_k|E_k|$; 사건 수 기준 비율. 무이벤트 run은 NA |
| 충돌 틱 비중 | $\#\{k:\exists e\parallel f\text{ and conflicting}\}/N$; 전체 틱 또는 활성 틱 분모를 명시 |
| 비교불가능 충돌 수 | $\sum_k\#\{\{e,f\}:e\parallel f,\text{ 공유 효과 가능}\}$; unordered pair 수, 동적 생성 중복 금지 |
| 순서 민감 쌍 비율 | 서로 다른 허용 결과를 낸 실제 검사 쌍 수/검사한 허용 쌍 수; 샘플에 한정 |
| 인공 기아 witness 수 | 동일 물리 사건과 행동에서 사용 가능해야 할 자재가 임의 처리순 때문에 관측되지 않은 고유 (라인, 틱, 작지) 수 |
| 인공 기아 지속 | $\sum_p\int_0^T \mathbf1(\text{order-only artificial starvation})dt$; line-seconds; 중복 원인 제거 |
| 인공 해제/배차 지연 | 기존 관측 계약상 이미 가용했어야 하는 트럭이 임의 순서로 제외된 고유 decision-truck 수 및 seconds |
| blocked | 기준에 없고 후보에 생긴 고유 작지 ID 집합. 일시적 재시도 실패와 horizon의 지속 blocked 정의를 구별 |
| 미완료 backlog | horizon open 작지 수 및 수량; due 안에 있으나 미종료인 수량도 별도; 원장에는 추가하지 않음 |
| 성능 | wall seconds/run, committed events/s, peak memory bytes, branch count, checkpoint bytes, sort/queue/commit 시간, RNG/로그 비용 |

위 인공 기아의 counterfactual은 현장 의미가 명시된 경우만 확정한다. 의미가 불명확하면 order-sensitive starvation이라는 별도 분류를 쓴다. 원리 출처: https://eudl.eu/pdf/10.4108/nstools.2007.2019 ; https://informs-sim.org/wsc21papers/005.pdf .

### 9.3 순서·해상도 민감도

정책 A=기준, B=후보. 판/원인 층 h, 독립 외생 시드 s, 순서 시드 r, 해상도 $\Delta$.

$$D^C_{hsr\Delta}=C_A-C_B,\qquad D^O_{hsr\Delta}=100(O_B-O_A).$$

두 지표 모두 양수면 후보 개선. 비용 차이 [비용단위], 정시율 차이 [pp]. 상대 비용 개선 $100(C_A-C_B)/C_A$ [%]는 $C_A>0$일 때만 계산하고 mean-of-ratios와 ratio-of-means를 혼용하지 않는다.

동일 h,s,$\Delta$의 허용 순서 집합 R에서

$$R^C_{hs\Delta}=\max_{r\in R}D^C-\min_{r\in R}D^C,$$

$$F_{hs\Delta}=\mathbf1(\min_r D^C<0<\max_r D^C),$$

$$p^-_{hs\Delta}=\frac{\#\{r:D^C_{hsr\Delta}<0\}}{|R|}.$$

$R^C$는 비용 범위, F는 부호 반전 지시자, $p^-$는 관찰한 순서에서 후보 비용 악화 비율(분포 선언 시 해당 스트레스 분포의 추정). D가 정확히 0인 경우와 사전 지정한 실질적 무차이 범위는 별도 보고. 순서 전수 탐색이 아닌 경우 min/max는 표본 최솟값/최댓값이다.

해상도 변화의 짝 interaction:

$$J^C_{hsr}(\Delta,\Delta_0)=D^C_{hsr\Delta}-D^C_{hsr\Delta_0},$$

정시율도 동일. 순서 대응이 어려운 경우 동일 외생 시드에서 각 해상도별 순서 평균의 차이를 계산한다. 해상도 수렴 판단은 $|\bar D_\Delta-\bar D_{\Delta'}|$를 사전 지정한 실제 의사결정 마진과 비교한다. 비매끄러운 이벤트 모형에 이차 정확도 등을 가정하지 않는다. 1초는 자동적인 정답이 아니다. 산식은 본 보고서 도출, 순서 민감도 근거: https://informs-sim.org/wsc21papers/005.pdf .

## 10. 배포 모집단·표본 단위·불확실성

### 10.1 추정 대상과 층화

[제안] 대상 모집단은 '향후 배포에서 발생하는 판/운영조건/수요/고장/시간 경계에서 기존과 후보 정책의 성과 차이'로 명세한다. 층 $h$는 판×부하×고장 유형 등 **사전에** 고정하고, 외생 시드 s를 독립 반복 단위로 한다. 같은 시드에서 여러 트럭, 작지, 틱, fault events, r, 해상도, 정책을 반복해도 독립 실험 단위를 늘리지 않는다. 판들을 고정 시험 사례로 선택한 경우 결론은 해당 판과 입력 분포 조건부이며, 실제 전체 자동차 산업에 대한 대표성은 별도 증거가 필요하다.

희귀 고장을 과대표집하는 stress suite의 비율을 현실 발생비로 착각하지 않는다. $w_h$는 배포 모집단에서 층 h의 비중($\sum_h w_h=1$, 단위 없음), $n_h$는 층별 독립 시드 수. 실제 배포 가중치 not found. 그때는 층별 효과, 동일 가중 판 평균(benchmark estimand), 희귀 원인 stress 결과를 분리한다. 한 고장이 포함된 run이 여러 유형에 중복된다면 서로 배타적인 층을 새로 정의하거나 실제 표본추출 단위와 다중분류 추정량을 명시해야 한다. 근거: Penn State STAT 506 stratified sampling, https://online.stat.psu.edu/stat506/Lesson06 .

### 10.2 짝 반복과 중첩된 순서 시드

각 h,s에서 $m_{hs}$개 순서 시드가 있을 때

$$Z_{hs}(\Delta)=\frac1{m_{hs}}\sum_{r=1}^{m_{hs}}D_{hsr\Delta},\quad \bar Z_h=\frac1{n_h}\sum_s Z_{hs}.$$

각 시드 평균에 동일 가중치를 두고, 한 어려운 시드만 추가로 순서 분기를 많이 실행했다고 표본 가중치를 키우지 않는다. $D$는 비용 차이 또는 pp. 각 Z는 명시한 tie 분포에 대한 Monte Carlo 평균이다. 조건부 worst-case가 목표라면 Z 대신 min 등 사전 정의한 함수 사용. 독립 시드의 표준편차 및 짝 평균의 CI:

$$s_h^2=\frac1{n_h-1}\sum_s(Z_{hs}-\bar Z_h)^2,\qquad \bar Z_h\pm t_{1-\alpha/2,n_h-1}\frac{s_h}{\sqrt{n_h}}.$$

$\alpha$는 오류율(예 0.05는 제안), t는 Student t 분위수. 독립 반복 및 평균의 정규 근사가 성립할 때 사용한다. $n_h<2$이면 시드 간 분산 추정 불가. 비대칭/소표본에서는 독립 시드 단위 paired bootstrap을 보조로 쓰되 표본 크기 한계를 보고한다. 0이 CI 안에 든다는 사실은 동등성의 증명이 아니다. 근거: NIST/SEMATECH e-Handbook §7.3.1.2, https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; Glasserman & Yao 1992, https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf .

층이 서로 독립이고 가중치를 알고 있는 Monte Carlo 설정에서(유한 모집단 보정 없는 독립 반복 가정),

$$\hat\theta=\sum_h w_h\bar Z_h,\qquad \widehat{\operatorname{Var}}(\hat\theta)=\sum_h w_h^2 s_h^2/n_h.$$

같은 시드를 여러 판에 공통 사용해 서로 상관되면 이 식을 그대로 쓰지 않는다. 동일 독립 시드 block을 묶어 가중 합 차이를 계산 후 block 분산을 추정하거나 공분산 항을 추가한다. 가중치 자체가 추정값이면 추가 불확실성도 별도로 반영한다. 근거(층 가중 원리): https://online.stat.psu.edu/stat506/Lesson06 .

총분산 분해의 개념적 도출: $Var(D)=Var_s(E_r[D|s])+E_s(Var_r[D|s])$. 순서 민감도와 외생 시드 간 변동을 함께 보고한다. 동일한 순서 시드들을 여러 독립 외생 시드에 공통 적용할 때는 순서 seed 집합 고정 조건부 추정인지 교차 random effects인지 사전에 명시한다. 순서가 독립 seed별로 새로 표집된 경우 외생 seed cluster 재표집에 순서 내 반복의 유한 Monte Carlo 오차도 포함된다. 실제 표준오차·독립 seed 수: not found.

### 10.3 재사용 기준판과 다중 비교

같은 기준판 A를 후보 B1, B2, B3 등에 재사용하면 비교치들은 상관된다. 예를 들어 $Cov(C_A-C_{B1},C_A-C_{B2})=Var(C_A)-Cov(C_A,C_{B2})-Cov(C_{B1},C_A)+Cov(C_{B1},C_{B2})$ (공분산 선형성으로 도출). A의 복제 횟수를 늘려 n으로 세지 않는다. 공유 시드 block별 모든 팔의 결과를 함께 저장·재표집하고 사전 등록한 주요 비교 및 보조 비교를 구분한다. 확인적 여러 비교는 예시로 Bonferroni의 $\alpha/m$ per-comparison 한계를 사용할 수 있다(합집합 상계로 도출; m은 확인 비교 수). 독립군 Dunnett 방법을 CRN paired 자료에 그대로 적용하면 가정이 다르므로 피한다. Dunnett, 1955, Journal of the American Statistical Association 50(272), 1096–1121, https://doi.org/10.1080/01621459.1955.10501294 ; SciPy 공식 가정 https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.dunnett.html .

### 10.4 표본 크기와 탐색/확인 구별

[제안] 실무상 중요한 최소 비용 개선 또는 pp 마진 d를 기존 판정 계약에서 가져온다. 독립 시드 차이의 파일럿 표준편차 $\sigma_D$로 평균 차이 CI의 목표 반폭 h를 정한 뒤, 정규 근사에서 $n\approx(z_{1-\alpha/2}\sigma_D/h)^2$로 초기 예산을 산출할 수 있다. 정확한 크기는 t 분위수, 층화, 다중 비교, 순서 중첩을 고려해 조정. 파일럿의 최악 순서를 발견했다고 그 데이터로 후보를 고르고 같은 데이터로 무조건 확인 판정을 내리지 않는다. 독립적인 확인 시드를 사용하고 중간 중단 조건을 사전 등록한다. 근거(CI 식): https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm . 현재 TAKT의 적정 n, h, $\sigma_D$: not found.

## 11. 판정 및 반증 조건

### 11.1 무엇을 반증하는가

다음 세 주장을 분리한다.

1. **순서 불변 개선**: 모든 허용 가능한 순서/검사 조건에서 정책 B가 기준 A 대비 계약을 만족한다.
2. **분포 평균 개선**: 사전 지정한 배포 분포 및 tie 분포에서 평균 효과가 계약을 만족한다.
3. **특정 구현에서의 개선**: 현재 고정 comparator 및 30초 해상도에서만 성립한다.

한 허용 순서에서 부호가 반전되면 (1)은 반증된다(단, 수치 오차나 사전에 지정한 실질 마진 이내 차이는 구별). 그것만으로 (2)의 평균 개선까지 수학적으로 반증되는 것은 아니나, 평균/최악 위험을 다시 계산해야 한다. 현장 의미와 모순되는 새 blocked 작지, 인공 기아, 위법 배차가 오로지 임의 순서로 발생하면 정책 또는 엔진의 '안전한 개선' 승격을 보류한다. (3)만 남았는데 일반적인 물류 최적화 성과라고 주장하면 안 된다. 이는 논리적 판정 규칙이며 출처는 연구 결과를 현장 계약에 적용한 본 보고서 도출이다. 근거: https://eudl.eu/pdf/10.4108/nstools.2007.2019 ; https://informs-sim.org/wsc21papers/005.pdf .

| 관찰 | 판정 권고 |
|---|---|
| 물리적으로 동등한 순서에서 상태/원장 불일치 | 의미론 결함 후보; 최소 witness 기록, 정책 효과 승격 보류 |
| 이미 입고/해제 유효한 시점인데 임의 순서로만 기아/차량 부족 발생 | 인공 기아/인공 차단 반증; 명세에 맞게 수정 후 재시험 |
| 허용 순서에 따라 개선 부호가 반전 | 순서 불변 개선 반증; 평균 주장은 별도 CI 및 위험 평가 |
| 30초만 개선, 15/5/1초에서 부호 또는 마진 변화 | 시간 양자화 강건성 실패 또는 unresolved; 원인 분해 |
| 모든 관찰 팔 동일 방향이나 CI가 마진을 못 넘음 | 불충분, 우월/동등 판정 금지 |
| 통계 계약, 법적 제약, blocked 계약, 순서/해상도 민감도 모두 충족 | 사전 선언 모집단과 검사 범위 조건부 승격 후보 |

예시 계약 기호: $\delta_C$는 허용 상대 비용 증가율 [%], $\delta_O$는 허용 정시율 하락 [pp]. 손실 방향으로 $L_C=100(C_B-C_A)/C_A$라 하면 확인적 one-sided upper confidence bound $U(L_C)\le\delta_C$, $L(D^O)\ge-\delta_O$ (L은 one-sided lower bound) 및 기존 no-new-violation/no-new-blocked 조건을 적용한다. 우월 개선을 주장할 때는 그에 맞는 양의 개선 마진을 별도로 명시한다. 실제 계약 수치를 대체하지 않는다. 전수 proof가 아닌 표본 결과에서 '모든 가능한 순서'를 인증하지 않는다.

### 11.2 성능·실행 가능성

기준 실행 시간 $W_0$와 실험 팔 시간 W [wall seconds]에서 $W/W_0$ 및 $100(W-W_0)/W_0$ [%]를 기록. 사건당 queue/정렬/commit/RNG/로그 시간을 분해하고 동일 물리 horizon에서 이벤트 수, 틱 호출 수, 메모리, I/O를 보고한다. COW 공유 이익과 가지 분기 비용은 실제 재측정. ROSS·MOOSE 수치는 다른 병렬/분산 구조라 TAKT 성능 예측치로 쓰지 않는다. 근거: https://informs-sim.org/wsc21papers/005.pdf ; https://www.alessandropellegrini.it/publications/Pic23c.pdf ; https://eudl.eu/pdf/10.4108/nstools.2007.2019 .

제안 구현 의사코드(실제 엔진 파일 변경 없음):

    snapshot = capture_full_state()
    for admissible_order in chosen_orders(snapshot.events, causal_edges):
        restore(snapshot)
        assert exogenous_hash == sealed_hash
        replay_fixed_actions_without_forcing_infeasible_actions()
        process_ready_events(admissible_order)
        validate_inventory_trucks_docks_legal_and_ledger()
        store_trace_and_first_divergence()

    for stratum in target_strata:
        for independent_seed in sealed_seed_list:
            freeze_exogenous_latent_draws()
            for resolution in declared_resolutions:
                for tie_seed in declared_tie_seeds:
                    run_baseline_with_declared_semantics()
                    run_candidate_with_same_exogenous_and_matched_tie_keys()
                    store_paired_results_and_contract_verdicts()
            aggregate_at_independent_seed_level()

계측 실험과 의미 변경을 분리하고, 순서 변경 시 정책을 다시 호출하는 전체 실험과 행동 고정 국소 실험을 혼동하지 않는다.

## 12. 지식 베이스에 남길 증거 카드 및 미해결 항목

### 12.1 레코드 필수 필드 (제안)

claim_id, proposition, claim_scope, source_type, full_source_urls, paper_author_year_venue, source_access(full/abstract/code/listing), measured_vs_assumed, policy_a/b, board_set, target_population, strata_weights, independent_unit, n_by_stratum, tie_distribution, tie_reps_per_seed, exogenous_matching_contract, shared_baseline_id, tick_seconds, physical_horizon, decision_cadence, ledger_hash, legality_hash, causal_semantics_version, comparator_version, seed_manifest, raw_trace_refs, estimate_units, denominator, CI_method, CI_level, sign_flip_witness, no_new_blocks, pre_registered_margin, result_verdict, limitations.

각 개선 주장은 정책+장부+시간 의미+외생 입력+순서 분포+표본 단위를 함께 식별해야 한다. 순서 알고리즘을 수정할 때 과거와 같은 시드라고 해도 기준판 의미가 달라질 수 있으므로 새로운 의미론 버전의 기준판을 병기한다. 기존 성과 기록을 덮어쓰지 않는다.

### 12.2 not found 및 수행 한계

| 요구 | 상태 |
|---|---|
| 현재 TAKT의 실제 사건 순서, rounding, 결정 snapshot 및 인공 기아 빈도 | not found; 엔진 소스·원시 로그 미검증 |
| 30초 자동차 인바운드 DES의 동일 사건 순서에 따른 비용/정시율 정량 효과 | not found |
| 보편적인 안전 시간 해상도/업무별 진짜 순서 분포 | not found |
| Carboni 2019 전문, 표별 수치와 원본 모델 | not found; 기관 PDF 403 |
| ROSS Event-Ties/Stress 전용 원본 코드, MOOSE 현재 공개 빌드 경로 | not found; 논문 알고리즘과 ROSS core/PHOLD만 확인 |
| 2021/2023 그래프 원시 데이터 및 정확한 그래프별 실행시간 | not found; 공개 PDF 텍스트는 읽었으나 주요 그림 screenshot 요청 실패. 기술보고서 Table 2와 MOOSE 본문 수치만 사용 |
| TAKT 실제 배포 층 가중치, 최종 판정 마진, 통계력·CI·정책 부호 | not found |
| ROSS/DEVS/TAKT의 실험 직접 실행 | 수행하지 않음; 공개 구현 위치 및 실험 설계까지 |

이번 조사는 seed 문헌 세 건, 공개 학회/저자 원문, 관련 학술 원문 및 공식 문서, GitHub 공개 디렉터리를 확인했다. 검색어는 simultaneous events DES, tie-breaking, ROSS Event-Ties, Parallel DEVS confluence, Carboni AD1074721, MOOSE branching, DEVStone, CRN 및 stratified sampling 등을 사용했다. 검색은 체계적 문헌고찰의 완전성을 주장하지 않는다. 내부 연구 조건을 지킨다는 전제에서 단계 순서, 15/5/1초 시험점, 난수 분포·계측 항목 등은 연구자의 제안으로 명시했다.

## 13. 권고 → 근거 URL 매핑 (최종 표)

| ID | 권고 | 근거 수준·출처 URL |
|---|---|---|
| R01 | 동일 틱을 물리적 동일 시각으로 해석하지 말고 실제 양자화 계약 공개 | 공식 구현 문서: https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html |
| R02 | 모델 인과 DAG 및 근거 라벨, 비교불가능 사건만 교환 | 형식론/문헌: https://lamport.org/pubs/time-clocks.pdf ; https://doi.org/10.1016/S0928-4869(96)00009-2 ; https://informs-sim.org/wsc21papers/005.pdf |
| R03 | 재고/차량/도크 충돌 및 상태 교환성 검사 | 문헌 + 프로젝트 도출: https://eudl.eu/pdf/10.4108/nstools.2007.2019 ; https://www.alessandropellegrini.it/publications/Pic23c.pdf |
| R04 | 기존 기준판 봉인 및 안정적인 결정론적 위상 정렬 팔 | 관행/문헌: https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html ; https://www.alessandropellegrini.it/publications/Pic23c.pdf |
| R05 | 외생·정책·순서 RNG 분리, 대응 의미별 난수 키, CRN 짝짓기 | 원문/공식 구현: https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; https://informs-sim.org/wsc21papers/005.pdf ; https://ross-org.github.io/announcement/release-8.0.0.html ; https://thesalmons.org/john/random123/papers/random123sc11.pdf |
| R06 | 순서 무작위화 분포 선언, 영지연 자식의 인과 유지 | 문헌/수학적 도출: https://informs-sim.org/wsc21papers/005.pdf ; https://arxiv.org/abs/2105.00069 |
| R07 | 원자 phase, 결정 스냅숏, confluence, 경쟁 자원 원자 예약 | 형식론 + 제안: https://www.cs.mcgill.ca/~hv/articles/DiscreteEvent/DEVS/p716-chow.pdf ; https://scholar.afit.edu/etd/2249/ |
| R08 | 동일 행동/외생 사건 고정 체크포인트에서 순서만 교환 | 분기 실험: https://eudl.eu/pdf/10.4108/nstools.2007.2019 |
| R09 | 전체 짝 정책 재실행, tie-only random seed 변경 및 해상도 교차 시험 | 문헌 + 프로젝트 설계: https://informs-sim.org/wsc21papers/005.pdf ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers ; https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html |
| R10 | 기존 장부·법적 제약·수요·물리 horizon·의사결정 cadence 고정, 변경은 별도 팔 | 사용자/내부 계약(공개 URL not found); 시간 양자화 공식 설명 https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html |
| R11 | PHOLD, Event-Ties 사슬/트리, DEVS 큐/DEVStone 및 물류 미세 반례 벤치마크 | https://github.com/ROSS-org/ROSS/tree/v8.0.0/models/phold ; https://nmcglo.com/public-files/papers/2021_arxiv_ordering.pdf ; https://msdl.uantwerpen.be/documentation/PythonPDEVS/ ; https://github.com/iscar-ucm/xdevs.py/tree/main/xdevs/examples/devstone ; https://doi.org/10.1177/0037549710395649 |
| R12 | 성능 계측은 큐/정렬/분기/원자 commit 시간 분해 및 동일 물리 horizon 기준 | https://www.alessandropellegrini.it/publications/Pic23c.pdf ; https://eudl.eu/pdf/10.4108/nstools.2007.2019 ; https://informs-sim.org/wsc21papers/005.pdf |
| R13 | 배포 모집단·층 가중·독립 외생 시드 단위·짝 CI, 희귀 원인 과표집 분리 | https://online.stat.psu.edu/stat506/Lesson06 ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers |
| R14 | 공유 기준판 상관·다중 비교 고려, 확인 시드 분리 | https://doi.org/10.1080/01621459.1955.10501294 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.dunnett.html ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm |
| R15 | 부호 반전/임의 순서로 생긴 신규 차단은 강건성 주장 반증; 통계 평균 개선은 별도 | 논리적 도출 + 문헌: https://informs-sim.org/wsc21papers/005.pdf ; https://eudl.eu/pdf/10.4108/nstools.2007.2019 |
