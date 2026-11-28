---
id: Q137-webgpt-data
question_id: Q137
domain: logistics
source: webgpt-data
title: 매트릭스 · 유연 생산의 부품 공급 동기화(2019 – 2026)
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q137 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q137 · 공개 데이터 · 벤치마크 · 오픈소스
## Material supply and part-supply synchronization for matrix and flexible production systems, 2019–2026

작성 기준일: 2026-11-29  
범위: 공개 데이터, 벤치마크 인스턴스, 재현 패키지, 오픈소스 구현, 대회·시뮬레이터만을 중심으로 조사했다. 기존 Q137 일반 조사에서 다룬 알고리즘 계보와 일반적인 AGV 스케줄링 문헌은 반복하지 않는다.

## 0. 요약

### 핵심 결론

2019–2026년 공개 자료를 확인한 결과, **자동차 inbound logistics의 공급업체→부품공장→조립공장, 다품목 BOM 동시 준비, 차량·운전자 제약, 라인 정지 비용, 지각 비용, OTIF를 한꺼번에 검증할 수 있는 공개 벤치마크는 찾지 못했다.** 공개 증거는 다음처럼 서로 다른 문제층으로 분리돼 있다.

1. **Matrix manufacturing AGV dispatch:** 생산 셀의 자재 호출, 재고, 납기, AGV 이동과 충돌을 다룬다. 2023년 Science Data Bank 공개 데이터 선언이 있으나 파일 수·용량·라이선스를 확인하지 못했다. 2024년 Foxconn 사례 논문은 100개 인스턴스를 보고하지만 전체 원자료 다운로드는 not found다. 2026년 다중 구획 AGV 연구의 100개 실제 인스턴스는 합리적 요청에 의한 제공이다. [S01][S02][S03]
2. **Flexible job-shop / cell scheduling:** 2024년 FJCS 데이터 43개는 247 KB, CC BY 4.0으로 공개되어 있다. 셀 간 운송시간과 순서 의존 준비시간을 검증할 수 있지만, 차량 fleet과 경로 충돌은 없다. [S04]
3. **Assembly line feeding / supermarket design:** 2024년 자동차 OEM 선행관계 그래프 12개, 2026년 ALFP 36개 인스턴스, 2026년 SALFP 인스턴스·해답 데이터가 있다. 정책·공급빈도·슈퍼마켓·차량 규모의 전략적 결정을 검증하는 데 유용하지만, 30초 단위의 동적 dispatch 데이터는 아니다. [S06][S08][S09]
4. **Battery / charging / capacity:** 2021년 ASP-BC 데이터셋은 1.2 MB로 공개되어 있고, 2026년 에너지 인지형 multi-AGV 패키지는 데이터 CC BY 4.0·코드 MIT로 공개되어 있다. 전자는 생산 BOM 동기화가 아니라 왕복 운송·배터리 문제이고, 후자는 무선 충전 창고 문제다. [S05][S14]
5. **Traffic / path planning / competitions:** LoRR 2026과 3D MAPF 2024는 대규모 경로·충돌·작업 할당을 검증한다. RoboCup Logistics League(RCLL)는 실제 생산 단계와 로봇 운송이 결합된 대회형 testbed다. 어느 것도 자동차 공급망의 재고·비용 원장을 대신하지는 않는다. [S15][S16][S17]
6. **Open-source execution tools:** OpenTCS(MIT)와 Open-RMF(Apache-2.0)는 차량 fleet, transport order, traffic negotiation을 구현·시험하는 데 쓸 수 있다. 그러나 이들은 검증된 생산 공급 데이터셋이 아니다. [S18][S19]

**실무 권고:** 공개 자료를 하나의 만능 benchmark로 쓰지 말고, FJCS로 셀·작업 동기화, ALFP/SALFP로 line-feeding 정책, matrix AGV 사례로 호출·납기·수량 계산, ASP-BC로 배터리, LoRR/3D MAPF로 경로 충돌을 각각 검증한 다음, 우리 시뮬레이터에서 동일 seed의 통합 held-out 실험을 해야 한다.

### 공개 자산의 즉시 사용 우선순위

| 우선순위 | 자산 | 재사용 가치 | 제한 |
|---|---|---|---|
| A | FJCS 43 instances | 셀 간 운송·준비시간·재진입·납기 | 차량 fleet/충돌 없음 |
| A | ALFP 36 instances, SALFP instances/solutions | line feeding·supermarket·fleet sizing | 정적 설계 문제 |
| A | 자동차 OEM precedence graphs 12개 | 실제 자동차 조립 선행관계 | 전체 비용·공급 원자료는 별도 |
| A | ASP-BC | 배터리·충전·AGV 작업 순서 | 라이선스 not found, 생산 BOM 없음 |
| B | Liu et al. Science Data Bank | matrix AGV 자재 호출·납품 만족 | 파일·라이선스 확인 미완료 |
| B | LoRR 2026 / 3D MAPF | 경로·충돌·대규모 작업 할당 | 공정·자재 수량 없음 |
| B | RCLL | 생산 공정과 로봇 운송 통합 | 라이선스 혼재, 자동차 규모와 다름 |
| C | 2026 zero-buffer code | 무버퍼 조립라인의 AGV 동기화 | 합성 인스턴스, 원자료 없음 |
| C | 2026 energy-aware package | 배터리·충전 재현 | 창고 무선충전, 생산 공급 아님 |

## 1. 증거 범위와 판정 원칙

### 1.1 무엇을 재사용 가능한 증거로 인정했나

- **데이터셋:** 입력 인스턴스와 파일을 내려받을 수 있고, 파일 형식·크기·라이선스를 확인할 수 있는 자료.
- **벤치마크:** 논문에 인스턴스 구조·목적함수·기준 결과가 명시되어 있어 적어도 일부를 독립적으로 재구성할 수 있는 자료.
- **재현 패키지:** 실행 코드, 데이터, 실행 방법, 결과 파일, 버전 또는 DOI가 함께 있는 자료.
- **오픈소스 도구:** fleet control, traffic scheduling, transport order 실행, simulator integration에 사용할 수 있는 코드.
- **대회·testbed:** 공개 규칙과 시뮬레이터로 반복 가능한 과제를 제공하는 자료.

논문이 Open Access라는 사실은 원자료 공개를 뜻하지 않는다. GitHub 저장소가 공개되어 있다는 사실도 라이선스가 있다는 뜻은 아니다. Mendeley Data의 CC BY 4.0 메타데이터만으로 실제 파일을 다운로드할 수 있다고 단정하지 않는다. Mendeley는 파일이 제한된 metadata-only record도 허용하므로, 파일 목록과 다운로드 가능 여부를 별도로 확인해야 한다. [S20]

### 1.2 확립된 사실·일반 관행·논쟁점

| 구분 | 판정 |
|---|---|
| 확립된 사실 | 생산 셀 간 작업 스케줄과 운송 스케줄을 통합한 연구가 존재한다. 운송시간·작업장 위치·자재 호출·납기·차량 용량·배터리·버퍼를 제약으로 모델링한다. [S01][S02][S03][S04][S05] |
| 확립된 사실 | line feeding은 공급정책, 공급빈도, supermarket 위치·크기, 차량 종류·대수, 경로를 함께 결정하는 전략적 설계 문제로도 다뤄진다. [S06][S07][S08][S09] |
| 일반 관행 | Kanban, milk-run/tugger, supermarket, line-side stocking, kitting, boxed supply, sequencing은 서로 다른 공급정책으로 사용된다. 정책 선택은 부품 수요 패턴·라인 공간·운송비·차량 용량에 의존한다. [S06][S07][S08] |
| 일반 관행 | 가장 가까운 차량, 가장 이른 납기, 정해진 순환 노선, 재고 보충점은 구현하기 쉬운 dispatch 기준이지만, 전체 BOM 준비나 하류 라인 정지의 가치를 직접 표현하지 못할 수 있다. [S01][S02] |
| 논쟁점 | 논문 간 RPD, delivery satisfaction, collision count, total cost의 정의와 기준점이 같지 않다. 서로 다른 논문의 개선율을 같은 척도로 비교할 수 없다. [S02][S03] |
| 논쟁점 | 격자형 MAPF 성능은 도로망·도크·교차로·운전자 휴식·트레일러 길이가 있는 자동차 inbound logistics에 그대로 이전되지 않는다. [S15][S16] |
| not found | 생산 BOM, supplier lead time, 차량 경로, 실제 재고, 라인 정지, OTIF, 운송비가 모두 포함된 공개 자동차 inbound 데이터셋. |
| not found | 여러 자동차 공장의 tugger/RTLS 원시 위치 로그와 자재 호출·소비·납품을 연결한 공개 원자료. |

## 2. 운영 정의와 의사결정 시점 정보

### 2.1 공급 의사결정 단위

이 보고서에서는 다음을 서로 구분한다.

1. **자재 보충 요청(material replenishment request):** 작업장 또는 라인 측 재고가 기준 아래로 내려가거나, 생산계획에 따라 특정 자재량을 보충해야 하는 요청.
2. **운송 작업(transport task):** 출발지, 목적지, 자재 종류, 수량, 호출시각, 최신 도착시각, 적재·하역시간을 가진 차량 작업.
3. **배치 운송(batch transfer):** 하나의 차량 적재량 또는 trailer train에 여러 자재·반제품 운송 요청을 묶는 결정.
4. **kit-ready / all-parts-ready:** 작업지시의 모든 필수 구성품이 필요한 수량만큼 생산 투입 위치에 준비된 시각.
5. **line-feeding policy:** 부품별로 line stocking, boxed supply, kitting, sequencing, supermarket 또는 정기 milk-run 중 어떤 공급 방식을 쓸지 결정하는 상위 정책.

matrix AGV 연구에서는 자재 호출, 목표 재고, 예상 도착, 차량 경로와 용량이 중심이다. flexible assembly job-shop에서는 작업지시·BOM·하위 조립품 완료 예측·버퍼·차량 상태가 중심이다. line-feeding 연구에서는 부품·스테이션·소비량·공급빈도·공간·차량 규모가 중심이다. 이들은 동일한 의사결정이 아니다. [S01][S02][S03][S08][S09][S11]

### 2.2 의사결정 시점에 사용 가능한 정보

| 정보 | 온라인 결정 시 사용 가능 여부 | 출처·주의 |
|---|---|---|
| 현재 AGV 위치·상태·적재·배터리 | 가능 | 차량 상태를 기준으로 실시간 dispatch/경로를 계산하는 문제의 기본 입력. [S02][S03][S11] |
| 현재 작업장 재고·호출 시각·목표 재고 | 가능 | matrix AGV 모델의 자재량 계산에 사용. [S02][S03] |
| 작업장 좌표·거리·통행 가능 경로 | 가능 | matrix grid 및 MAPF 데이터에서 제공. [S02][S15][S16] |
| 요청 수량·최신 도착 시각·하역시간 | 요청이 발생했거나 예측값이 있을 때 가능 | Foxconn matrix 사례의 작업별 필드. [S02] |
| 생산 주문 release·due·BOM | 주문이 공개된 뒤 가능 | dynamic assembly job-shop의 주문 기반 scheduling. [S11] |
| 하위 조립품의 예상 완료시각 | 예측값으로 사용 가능 | look-ahead real-time scheduling에서 사용하는 예측 정보. 실제 미래 완료시각과 구분해야 한다. [S11] |
| 소비율·예상 이동시간·예상 하역시간 | 예측값으로 사용 가능 | 동적 보충량 계산에서 ETA까지의 소비량을 반영. [S02][S03] |
| 아직 발생하지 않은 고장·지연·미공개 주문의 실제 결과 | 사용 불가 | 미래 실현값을 입력하면 look-ahead가 아니라 미래정보 누출(leakage)이 된다. 본 보고서의 재현시험 규칙. |
| 향후 몇 시간/며칠의 예측 수요 | 예측치로만 사용 가능 | 장기 look-ahead는 예측오차와 함께 기록해야 한다. [S11] |

**권장 decision snapshot:** 매 dispatch 결정 시각 \(t\)마다 현재 상태, 공개된 작업·보충 요청, 예측 ETA, 차량 상태, 재고, 버퍼, 선택 가능한 행동, 각 행동의 점수, 실제 결과를 함께 저장한다. 공개 논문에서 이 항목을 모두 포함하는 공통 표준 스키마는 not found다.

### 2.3 Matrix AGV 사례에서 관측 가능한 작업 정보

Sang et al. (2024)은 10×10 matrix workshop의 AGV dispatch 문제에서 작업장 좌표, 자재 호출시각, 자재량, 최신 납품시각을 사용한다. AGV 속도·적재용량·하역시간과 단위 자재 무게·소비시간도 계산에 들어간다. 100개 인스턴스를 10·20·30·40·50개 작업으로 나누고 각 크기별 20개를 사용했으며, 논문에는 10개 작업 예시가 표로 제시된다. 전체 100개 입력 파일의 공개 다운로드 경로는 not found다. [S02]

### 2.4 Flexible assembly job-shop의 온라인 정보

Lai et al. (2026)은 dynamic distributed assembly job-shop with batch parts transfer를 다루며, 주문 release, 하위 조립품 완료 예측, 차량의 실시간 상태, 제한된 버퍼, 배치 운송을 연결한다. 짧은 look-ahead는 수분 단위, 긴 look-ahead는 수시간~수일 범위의 의사결정에 사용한다. 이는 미래 실제값을 미리 아는 것이 아니라 현재 시점의 예측값으로 계획을 세우는 구조다. 원시 데이터와 실행 코드의 공개 링크는 확인되지 않았다. [S11]

## 3. 재사용 가능한 모델·식·측정량

이 절은 기존 일반 알고리즘 조사를 반복하지 않고, 공개 인스턴스에서 실제로 재현할 수 있는 식과 측정량만 정리한다.

### 3.1 Matrix AGV: ETA까지의 자재 소비를 반영한 보충량

Zeng et al. (2026)의 다중 구획 AGV 모델은 호출 시점 재고와 예상 도착까지의 소비량을 이용해 운송량을 계산한다.

\[
q_j^m =
\left[
(S_m-S_{jm}^{call})+
\left\lceil\frac{T_j^{arr}-T_j^{call}}{t_m}\right\rceil
\right]\omega_m
\]

- \(q_j^m\): 작업장 \(j\)에 운송할 자재 \(m\)의 중량(kg).
- \(S_m\): 자재 \(m\)의 목표 버퍼 재고(개).
- \(S_{jm}^{call}\): 호출시점 작업장 재고(개).
- \(T_j^{arr}\): 예상 도착시각(s).
- \(T_j^{call}\): 자재 호출시각(s).
- \(t_m\): 소비 시간 계수.
- \(\omega_m\): 자재 단위 중량(kg/개).

주의: 원문은 \(t_m\)을 consumption rate라고 설명하지만 수식에서는 시간 차이를 \(t_m\)으로 나눈다. 차원 일관성을 위해서는 \(t_m\)이 초/개와 같은 단위당 소비시간이어야 한다. 논문 용어와 수식 단위의 정확한 대응은 모호하므로, 그대로 코드에 옮기지 말고 단위 검증을 해야 한다. [S03]

Manhattan grid를 사용하는 경우:

\[
d_{ij}=|x_i-x_j|+|y_i-y_j|
\]

\[
t_{ij}=\frac{d_{ij}}{v}
\]

- \(d_{ij}\): grid distance(cell).
- \(v\): AGV 속도(cell/s) 또는 실제 길이 단위로 환산한 속도.
- \(t_{ij}\): 이동시간(s).

예상 도착시각은 출발 위치에 따라 다음처럼 구성할 수 있다.

\[
T_j^{arr}=T_0+t_{0j}
\]

또는

\[
T_j^{arr}=T_i^{arr}+\bar t+t_{ij}
\]

여기서 \(\bar t\)는 이전 작업에서 하역·서비스를 마치는 시간(s)이다. 이 구조는 경로 예약과 도크 대기까지 포함한 실제 ETA 모델보다 단순하다. [S03]

차량의 다중 구획 용량 제약은 다음처럼 표현할 수 있다.

\[
\sum_m q_j^m \le Q,\qquad q_j^m\le Q_m,\qquad \sum_m Q_m=Q
\]

\(Q\)는 총 적재용량(kg), \(Q_m\)은 자재별 구획 용량(kg)이다. 이는 용량 제약의 일반적 표현이며, 실제 논문의 구획 배분 변수·제약을 구현할 때는 원문을 기준으로 확인해야 한다. [S03]

### 3.2 Matrix AGV: 운송·차량·시간 비용

Sang et al. (2024)의 모델은 차량 비용, 거리 비용, 시간 관련 페널티를 결합한다.

\[
C_a=c_a\sum_i\sum_k x_{0ik}
\]

\[
C_d=c_d\sum_i\sum_j\sum_k x_{ijk}d_{ij}
\]

\[
C_t=c_t\left[
\sum_i\sum_j\sum_k x_{ijk}(t_j^{latest}-W_j^r)
+\sum_k\sum_h c_h^k Z_t^h
\right]
\]

\[
\min F=C_a+C_d+C_t
\]

- \(x_{ijk}\): AGV \(k\)가 노드 \(i\)에서 \(j\)로 이동하면 1인 변수.
- \(d_{ij}\): 이동 거리.
- \(t_j^{latest}\): 작업 \(j\)의 최신 납품 시각(s).
- \(W_j^r\): 작업 \(j\)의 도착 시각(s).
- \(Z_t^h\): 충돌 회피를 위한 지연시간 관련 변수.
- \(c_a,c_d,c_t,c_h^k\): 논문에서 정의한 비용 계수.

논문은 도착시간과 충돌 회피 지연을 비용에 포함한다. 다만 그 비용 계수와 단위는 해당 Foxconn 사례에 맞춰 설정되어 있어 우리 비용 단위로 바로 옮길 수 없다. [S02]

### 3.3 Flexible job-shop cell scheduling: 작업과 셀 간 이동

FJCS-SDFSTs-ITTs 데이터는 sequence-dependent family setup times와 inter-cell transportation times를 가진다. 기본 평가량은 makespan과 total tardiness다.

\[
C_{\max}=\max_j C_j
\]

\[
TT=\sum_j\max(0,C_j-d_j)
\]

- \(C_j\): 작업 \(j\) 완료시각.
- \(d_j\): 작업 \(j\) 납기.
- \(TT\): 작업별 지각시간 합(s 또는 benchmark time unit).
- \(C_{\max}\): 전체 완료시간.

작업 간 준비시간은 앞선 작업의 제품군과 다음 작업의 제품군에 따라 달라진다. 셀 간 운송시간은 작업이 다른 셀로 이동할 때 추가된다. 이 데이터는 생산·운송 결합을 검증하지만, 운송을 수행하는 차량의 위치·충돌·배터리 상태를 포함하지 않는다. [S04]

### 3.4 Assembly line feeding: 전략적 비용 모델

ALFP/SALFP 데이터는 각 부품의 공급정책, 공급빈도, 라인 스테이션, supermarket 배치·크기, 차량 종류·규모, 운송거리와 비용을 함께 결정하는 문제에 적합하다. 정적 설계 모델을 일반화하면 다음과 같은 비용 항목을 둘 수 있다.

\[
C_{design}=C_{feed}+C_{transport}+C_{space}+C_{handling}+C_{fleet}
\]

- \(C_{feed}\): line feeding policy별 비용.
- \(C_{transport}\): 운송거리·운행빈도·차량 운영비.
- \(C_{space}\): supermarket와 line-side 공간 비용.
- \(C_{handling}\): 준비·분류·적재·하역 비용.
- \(C_{fleet}\): 차량 종류와 대수 비용.

이 식은 공개 자료에서 확인되는 비용 항목을 묶은 권장 decomposition이며, 특정 논문의 원래 목적함수와 동일하다고 주장하지 않는다. ALFP/SALFP의 원래 목적함수·결정변수는 원문과 데이터 파일을 기준으로 구현해야 한다. [S06][S07][S08][S09]

### 3.5 경로 충돌·용량·배터리

MAPF에서 두 차량이 같은 시각 같은 vertex를 점유하지 않도록 하는 제약은 다음처럼 쓸 수 있다.

\[
p_k(t)\ne p_l(t)\quad (k\ne l)
\]

서로 반대 방향으로 같은 edge를 동시에 통과하는 swap conflict도 금지한다.

\[
(p_k(t),p_k(t+1))\ne(p_l(t+1),p_l(t))
\]

- \(p_k(t)\): 시간 \(t\)에서 차량 \(k\)의 위치.
- \(t\): MAPF의 이산 시간 step.

실제 AGV 도로망에서는 vertex/edge 외에 교차로 점유, 회전반경, 도크, 양방향 통행, 안전거리, 적재 길이, 보행자, 도로 우선권이 필요하다. MAPF grid에서 검증한 충돌 회피를 그대로 자동차 트럭 도로망에 적용할 수 없다. [S15][S16]

배터리 상태는 다음과 같은 에너지 수지로 관리할 수 있다.

\[
E_k(t+\Delta t)=E_k(t)-e_k^{move}-e_k^{load}+e_k^{charge}
\]

- \(E_k\): 배터리 에너지(kWh 또는 Wh).
- \(e_k^{move}\): 이동에너지.
- \(e_k^{load}\): 적재량·운행조건에 따른 추가 에너지.
- \(e_k^{charge}\): 충전으로 유입된 에너지.

이 식은 권장 상태 업데이트 표현이다. ASP-BC와 energy-aware multi-AGV 패키지의 실제 배터리 소모식·충전 모델은 각 자료의 원문과 코드에서 확인해야 한다. [S05][S14]

### 3.6 우리 시뮬레이터에 필요한 동기화 지표

다음 지표는 문헌 전체에서 통일된 표준으로 확인된 것이 아니라, 공개 벤치마크의 목적함수를 우리 문제에 맞게 연결하기 위한 권장 정의다.

**(1) Kit-ready time**

작업지시 \(i\)에 필요한 부품 집합을 \(B_i\), 부품 \(m\)의 필요 수량이 확보되는 시각을 \(t_{im}^{available}\)이라 하면:

\[
t_i^{kit}=\max_{m\in B_i}t_{im}^{available}(q_{im})
\]

**(2) Line-ready time**

\[
t_i^{line}=\max(t_i^{release},t_i^{machine-free})
\]

**(3) Synchronization delay**

\[
\delta_i^{sync}=\max(0,t_i^{kit}-t_i^{line})
\]

**(4) All-components-ready rate**

\[
KAR=\frac{1}{N}\sum_{i=1}^{N}\mathbf{1}(t_i^{kit}\le t_i^{line})
\]

분모 \(N\)은 평가기간에 투입 가능했던 작업지시 수다. 작업지시 개수 기준이며, 수량 가중치 기준은 별도 지표로 보고한다.

**(5) Quantity-weighted material fill rate**

\[
MFR=\frac{\sum_i\sum_m \min(q_{im},q_{im}^{delivered})}
{\sum_i\sum_m q_{im}}
\]

분자는 평가기간에 필요한 수량 중 실제 공급된 수량, 분모는 전체 필요 수량이다. 단위는 무차원 비율이다.

**(6) Line starvation ticks**

\[
S=\sum_p\sum_t I_{p,t}
\]

\[
I_{p,t}=
\mathbf{1}\left(
demand_p(t)>0\land
\exists m:\ stock_{p,m}(t)<required_{p,m}(t)
\right)
\]

\(p\)는 공장·라인, \(t\)는 30초 tick, \(m\)은 필수 부품이다. \(S\)는 라인에서 수요가 있는데 필수 자재 부족으로 batch를 시작할 수 없는 tick 수다.

**(7) OTIF**

\[
OTIF_N=\frac{1}{N}\sum_i
\mathbf{1}(complete_i\land t_i^{close}\le d_i)
\]

\[
OTIF_Q=
\frac{\sum_i q_i\mathbf{1}(complete_i\land t_i^{close}\le d_i)}
{\sum_i q_i}
\]

첫 번째는 작업지시 개수 기준, 두 번째는 수량 기준이다. 둘을 함께 보고해야 부분 납품과 대량 주문의 영향을 구분할 수 있다.

**(8) Tardiness**

\[
T_i=\max(0,t_i^{close}-d_i)
\]

\[
C_{late}=\sum_i q_i r_i T_i
\]

\(q_i\)는 수량, \(r_i\)는 단위당 tick 지각비용, \(T_i\)는 tick 기준 지각시간이다. 평가 종료시점 \(H\)에 미완료인 작업지시는 별도로 다음의 잔여 지각 하한을 보고한다.

\[
T_i^{H}=\max(0,H-d_i)
\]

기존 장부가 완료 시점에만 지각비용을 부과한다면, \(T_i^H\)를 기존 비용에 몰래 합산하지 말고 terminal backlog / residual lateness로 별도 보고한다. 그렇지 않으면 평가기간 말에 늦은 작업을 완료하지 않고 남겨두는 정책이 유리해 보일 수 있다.

**(9) Marginal dispatch value**

\[
V_i(t)=
\mathbb{E}[C_{shortage}+C_{late}\mid hold]
-\mathbb{E}[C_{shortage}+C_{late}\mid dispatch]
-C_{transport}-C_{inventory}-C_{energy}
\]

이는 제안하는 점수식이다. dispatch 시 회피할 것으로 예상되는 shortage·tardiness 비용에서 운송·재고·에너지 비용을 뺀다. 양수일 때만 실행 후보로 삼고, 차량 용량·시간창·법규·경로 제약을 반드시 별도 검사한다. 논문에 공통 표준식으로 존재한다고 주장하지 않는다.

## 4. 공개 데이터·벤치마크·재현 패키지 인벤토리

### 4.1 Matrix manufacturing / AGV dispatch

#### A. Liu et al. (2023): 동적 생산환경의 multi-AGV dispatch

- 논문: Lei Liu, Ting Qu, Matthias Thürer, Lin Ma, Zhongfei Zhang, Mingze Yuan (2023), International Journal of Production Research.
- 제목: A new knowledge-guided multi-objective optimisation for the multi-AGV dispatching problem in dynamic production environments.
- 데이터: Science Data Bank DOI 10.11922/sciencedb.01412.
- 논문은 데이터 인스턴스가 공개 저장소에 있다고 명시한다.
- 문제: matrix layout의 dynamic replenishment, 불확실한 작업장 보충시간, 확률적 하역 효율, delivery satisfaction을 soft constraint로 다룬다.
- 목적: 운송비와 delivery-time deviation을 함께 최적화한다.
- 비교: 다섯 종류의 기존 multi-objective algorithm보다 우수했다고 보고한다.
- 정확한 퍼센트 개선: accessible abstract에서 not found.
- 파일 수·총용량·파일 형식·데이터 라이선스: not found.
- 코드: 공개 링크 not found.
- 한계: 데이터 파일을 직접 내려받아 인스턴스 스키마와 완전성을 확인하지 못했다. 따라서 공개 데이터 선언은 확인했지만, 본 조사에서는 재현 가능한 파일 패키지로 검증하지 못했다.

접근: 논문 DOI와 Science Data Bank DOI로 검색한다. 현재 접근 가능한 페이지에서 데이터 파일 manifest·용량·라이선스를 확인하지 못했으므로, 실험에 넣기 전에 실제 파일 다운로드와 checksum을 확인해야 한다. [S01]

#### B. Sang et al. (2024): Foxconn matrix workshop 사례

- 논문: Hongyan Sang, Zikang Li, Xianjun Zhang, Wenqiang Zou, Biao Zhang, Leilei Meng (2024), Tsinghua Science and Technology 29(5), 1355–1367.
- 제목: An Effective Optimization Method for Integrated Scheduling of Multiple Automated Guided Vehicle Problems.
- 레이아웃: 10×10 matrix workshop.
- 인스턴스: 100개, 작업 10·20·30·40·50개, 크기별 20개.
- 수집: Foxconn matrix 생산 작업장, 각 인스턴스는 6분 내 작업 요청 집합으로 구성.
- 실행: 인스턴스당 10회 반복, 알고리즘 실행 제한 5초.
- 논문 표에는 10개 작업 사례가 공개되어 있다.
- 전체 100개 원자료 파일과 코드: not found.
- 데이터 라이선스: 논문은 공개되어 있으나 underlying Foxconn data의 별도 라이선스는 not found.

측정 결과:
- 논문 Table 7의 5개 10-task 인스턴스 평균에서 DIWO의 RPD 2.89, collision count 3.64를 보고한다.
- 비교 알고리즘 DIWO-base의 평균 RPD는 22.10, collision count 6.58이다.
- 이는 전체 100개 인스턴스 전체 평균이 아니라 표에 제시된 5개 10-task 사례의 평균으로 해석해야 한다.
- 논문은 100개 인스턴스×10회 실험에 Wilcoxon paired signed test를 적용한다.

중요한 정의 문제:
\[
RPD=100\frac{f_{cur}-f_{min}}{f_{min}}
\]
논문에서 \(f_{min}\)은 현재 모집단의 최소 목적함수 값이다. 따라서 이 RPD는 알려진 최적해 대비 optimality gap이 아니다. 타 논문의 RPD와 직접 비교하면 안 된다. Collision count의 세부 정규화 분모도 not found다. [S02]

#### C. Zeng et al. (2026): multi-compartment AGV, 100개 실제 인스턴스

- 논문: Junhai Zeng, Wei Xie, Mi Pan, Langwen Zhang (2026), Arabian Journal for Science and Engineering.
- 제목: Scheduling Multi-Compartment AGVs in Matrix Manufacturing Workshops Using a Discrete Harris Hawk Optimizer.
- 인스턴스: 100개 실제 문제.
- 보고 결과: 평균 RPD 1.984%, 최선 0.212%; 8개 비교 알고리즘과 비교.
- 데이터 접근: reasonable request를 통한 제공.
- 공개 파일·파일 수·용량·라이선스: not found.
- 코드: 공개 저장소 not found.

장점은 자재별 구획 용량, 시간창, 동적 보충량을 함께 고려한다는 점이다. 단점은 공개 벤치마크 파일이 아니고, Manhattan grid 거리 가정과 소비계수 단위 정의를 검증해야 한다는 점이다. [S03]

#### D. 2026 Mendeley Data의 신규 matrix/AGV 기록

| 데이터 기록 | 공개 메타데이터 | 확인되지 않은 부분 |
|---|---|---|
| Dataset for Integrated Operation Scheduling and Multi-AGV Routing, DOI 10.17632/h58n39kdfj.1 | CC BY 4.0, 2026, multi-AGV routing·operation scheduling | 파일 목록·용량·인스턴스 수·실제 다운로드 not found |
| Automated Guided Vehicle Scheduling with Battery and Capacity Constraints, DOI 10.17632/khjwbcb42y.1 | CC BY 4.0, 2026, 배터리·적재용량 제약 | 파일 목록·용량·인스턴스 수·관련 논문 상세 not found |

두 기록 모두 잠재적으로 유용하지만, 공개 메타데이터만으로 재현 가능하다고 판단하면 안 된다. Mendeley Data에는 metadata-only 또는 파일 제한 기록이 가능하므로, 파일 manifest와 실제 다운로드를 확인한 뒤에만 benchmark 목록에 편입한다. [S20][S21]

### 4.2 Flexible job-shop cell scheduling / line feeding

#### A. FJCS-SDFSTs-ITTs: 43개 인스턴스

- 논문: Deliktas, Özcan, Ustun, Torkul (2024), Data in Brief 54, 110320.
- 제목: A benchmark dataset for multi-objective flexible job shop cell scheduling.
- DOI: 10.1016/j.dib.2024.110320.
- Mendeley Data: rtzby7pv7m/1.
- 파일: RAR 247 KB.
- 라이선스: CC BY 4.0.
- 총 인스턴스: 43개.
- Small: 4–9 jobs, 2–4 families, 6–11 machines, 2–4 cells, 13–30 operations.
- Medium: 10–15 jobs, 2–4 families, 8–16 machines, 2–4 cells, 31–48 operations.
- Large: 20–50 jobs, 4–6 families, 22–40 machines, 4–6 cells, 71–175 operations.
- Real: 58 parts, 4 families, 41 machines, 4 cells, 269 operations.

검증 가능:
- flexible job assignment.
- sequence-dependent family setup time.
- inter-cell transportation time.
- re-entrant cell flows.
- makespan / total tardiness.

알려진 결함:
- 실제 산업 사례는 1개뿐이다.
- 일부 누락된 인스턴스 값은 무작위로 생성됐다.
- 생성된 processing time은 정수 균등분포 1–10, setup/transport time은 1–8, due date는 1–110 범위다.
- AGV 대수·차량 위치·차량 충돌·배터리·supplier lead time·재고 소진은 없다.

판정: 셀 사이 생산·운송 동기화의 최우선 공개 데이터다. 차량 dispatch 정답지로 오용하지 않는다. [S04]

#### B. 자동차 OEM 선행관계 그래프 12개

- 논문: Nico Schmid, Bruno Montreuil, Veronique Limère (2024), International Journal of Production Economics 277, 109354.
- 제목: Modeling and solving integrated assembly line balancing, assembly line feeding, and facility sizing problems.
- 데이터: Generated assembly line balancing precedence graphs from automotive OEM.
- Mendeley Data DOI: 10.17632/tsp5gfd559.1.
- 데이터: 3개 조립라인 × 4개 order-strength level = 12 precedence graphs.
- 형식: CSV 그래프 12개와 PDF 시각화 자료.
- 라이선스: CC BY 4.0.
- 파일 총용량: not found.
- full industrial input/cost data: 논문에서는 요청 시 제공으로 기술; 공개 그래프만으로 전체 경제성 모델을 재현할 수 없다.

논문은 통합 line balancing·line feeding·facility sizing의 결과로 분리 계획 대비 최대 20% 비용 감소를 보고한다. 이는 한 자동차 제조사 사례의 모델 결과이지, 공개 12개 그래프만으로 독립 재현 가능한 20% 보장이 아니다. [S06]

#### C. 2026 ALFP 데이터: 36개 인공 인스턴스

- 논문: Ebenezer Olatunde Adenipekun, Veronique Limère, Nico Schmid (2026), International Journal of Production Research.
- 제목: Jointly optimizing assembly line feeding and supermarket layouts.
- 논문 DOI: 10.1080/00207543.2026.2677823.
- 데이터 DOI: 10.17632/tjfdttxvd5.1.
- 인스턴스: 36개 인공 인스턴스.
- 문제 규모: 7개 station, 49–74 parts, 19–35 part families.
- 형식: CSV.
- 라이선스: CC BY 4.0.
- 파일 목록·개별 파일 크기·전체 용량: accessible metadata에서 not found.

입력은 부품·스테이션·소비/공급 빈도·거리·비용을 포함하고, 출력은 부품별 공급정책, 일반 셀 또는 라인 통합 셀 배정, 셀 위치·크기 등을 포함한다. Gurobi, valid inequalities, symmetry breaking, heuristic 및 case 결과가 데이터 설명에 언급된다.

검증 가능:
- 공급정책 선택.
- supermarket 위치·크기.
- line-integrated cell과 일반 셀의 선택.
- 정적 차량·공급 빈도·공간 비용 trade-off.

검증 불가:
- 30초 단위의 AGV dispatch.
- stochastic unloading·supplier delay.
- 동적 BOM all-parts-ready.
- 차량 간 경로 충돌.
- 라인 정지 tick 원장.

논문 초록의 개선율 수치: accessible abstract에서 not found. [S08]

#### D. SALFP: Strategic Assembly Line Feeding Problem

- 논문: Hannah Verplancke, Emmanouil Thanos, Gohar Porbar, El-Houssaine Aghezzaf, Veronique Limère (2026), International Journal of Production Research.
- 제목: Designing efficient line feeding systems for low-volume, high-variety manufacturing.
- 논문 DOI: 10.1080/00207543.2026.2731240.
- 데이터: Instances and solutions for SALFP.
- Mendeley Data DOI: 10.17632/zz9jybff2b.1.
- 형식: CSV.
- 라이선스: CC BY 4.0.
- 데이터 설명은 instances and solutions를 명시한다.
- 인스턴스 수·파일 수·용량: not found.

문제는 저물량·고다양성 생산에서 공급정책, 준비 셀 배치·크기, 차량 fleet 선택·규모, 공급 경로를 함께 결정하는 전략적 설계다. 실제 다운로드를 확인한 후에만 benchmark로 편입한다. [S09]

#### E. Part feeding / internal transportation의 산업 결과

- 논문: Nico Schmid, Ebenezer Olatunde Adenipekun, Veronique Limère (2025), INFORMS Journal on Applied Analytics 55(2), 154–177.
- 제목: Part Feeding and Internal Transportation Decision Making for a Machinery Manufacturer.
- DOI: 10.1287/inte.2023.0039.
- 보고 결과: 해당 machinery manufacturer의 사례에서 기존 할당 대비 최대 56% 비용 절감; 제한된 대안 조건에서도 최소 23% 비용 절감 보고.
- 데이터·실행 코드: 공개 링크 not found.
- 전이 한계: 한 제조사의 정적/전략적 part-feeding 결정이며, 자동차 inbound의 동적 supplier delay·라인 정지·OTIF 결과가 아니다. [S07]

### 4.3 배터리·충전·차량 용량

#### A. ASP-BC

- 논문: Boccia, Masone, Sterle, Murino (2023), European Journal of Operational Research 307, 590–603.
- 제목: The parallel AGV scheduling problem with battery constraints: A new formulation and a matheuristic approach.
- DOI: 10.1016/j.ejor.2022.10.023.
- Zenodo: 5703131.
- 공개 파일: ASP-BC Instances.zip 1.0 MB, Results.xlsx 199.1 KB.
- 총용량: 약 1.2 MB.
- 라이선스: dataset license not found.
- 코드: 공개 링크 not found.

논문은 최대 150개 작업·10대 AGV의 MILP, 최대 200개 작업·10대 AGV의 matheuristic을 다룬다. 평균 optimality gap 1% 미만, 기존 운영 대비 약 10% 개선을 보고한다. 이는 해당 배터리 제약 문제와 비용 정의의 결과다.

검증 가능:
- AGV 작업 배정·순서.
- 배터리 부족과 충전 결정.
- 왕복 운송 작업의 makespan.

검증 불가:
- 모든 BOM 구성품의 동시 준비.
- 조립 batch start와 라인 정지.
- 실제 supplier network·도로 교통·운전자 휴식. [S05]

#### B. 2026 energy-aware multi-AGV reproducibility package

- Zenodo record: 23114943.
- 패키지: 약 2.5 MB ZIP.
- 데이터 라이선스: CC BY 4.0.
- 코드 라이선스: MIT.
- 구성: raw per-run CSV, summary CSV(mean/SD/quantiles), run notes, reproduction/check report.
- 저자·학술지: 익명 패키지로 공개되어 저자·학술지·peer-review status not found.
- 검증 보고: 데이터 전용 체크 4개 수행, manuscript table 대조 체크 13개는 LaTeX source가 없어 skip.
- 대상: wireless-charging warehouse의 energy-aware multi-AGV scheduling.

배터리·충전 정책의 재현 패키지로는 유용하지만, 생산공정·자재 BOM·라인 정지의 증거는 아니다. [S14]

#### C. Zero-buffer AGV-supported assembly line software

- 논문: He, Yu, Yu (2026), IISE Transactions.
- 제목: Scheduling of AGVs in AGV-supported assembly lines consisting of zero-buffer workstations.
- DOI: not found in accessible publisher metadata.
- GitHub branch: AGV_Schedule.
- 코드 라이선스: GitHub branch LICENSE는 MIT.
- Zenodo software archive: record 21921187, 약 167.3 KB.
- Zenodo record 자체의 별도 license: not found.
- 데이터: 논문은 empirical/third-party data를 사용하지 않고, 설명된 절차와 파라미터로 synthetic instances를 생성했다고 명시한다.

보고 결과:
- small instances에서 Gurobi 대비 평균 gap 최대 2.99% 수준.
- large instances에서 5개 비교방법 대비 각각 38.69%, 21.22%, 22.66%, 28.38%, 29.06% 개선 보고.
- 10-workstation line에서 2–3 AGV가 많은 AGV를 투입했을 때의 이득 중 60–80%를 얻는다고 보고.

전이 한계:
- 차량이 인접 workstation 사이에서 제품을 옮기는 zero-buffer assembly line이다.
- 공급업체→부품공장→조립공장 네트워크가 아니다.
- multi-component BOM 동시 준비와 stochastic inbound 공급은 검증하지 않는다.
- 합성 인스턴스 생성 절차는 있지만 실제 공장 원자료는 없다. [S13]

### 4.4 제한·비공개 자료

#### A. Limited-buffer / multiple-load AGV supplementary data

- 논문: Seidelmann, Mostaghim, Real-Time Scheduling for Dynamic Flexible Assembly Job-Shops with Limited Buffers and Multiple-Load AGV Dispatching.
- Journal of Scheduling 출판 기록: 2026.
- Zenodo supplementary record: 15798024.
- 현재 버전 파일 크기: 약 49.4 MB; 전체 버전 합계 약 80.9 MB.
- 접근: Restricted.
- 라이선스: not found.
- 코드·데이터 공개 다운로드: not found.

문제는 dynamic flexible assembly job-shop, limited buffers, multiple-load AGV dispatching으로 우리 생산·운송 결합 문제에 매우 가깝다. 그러나 기록이 restricted이므로 공개 benchmark로 취급할 수 없다. [S12]

#### B. Mendeley metadata-only 가능성

2026년 신규 AGV 데이터 기록 중 일부는 CC BY 4.0 메타데이터는 보이지만 파일 목록·크기·다운로드를 확인하지 못했다. Mendeley Data는 파일 접근이 제한된 metadata-only record를 허용한다. 따라서 “CC BY 4.0”만으로 실제 파일이 공개됐다고 단정하지 않는다. [S20][S21]

### 4.5 실제 자동차 tugger / RTLS 자료

#### Pekarčíková et al. (2025): RTLS 기반 자동차 자재 공급

- 논문: Pekarčíková et al. (2025), Applied Sciences 15(16), 9102.
- 제목: Simulation-Based Optimization of Material Supply in Automotive Production Using RTLS Data.
- DOI: 10.3390/app15169102.
- 현장 범위: 2 tugger trains, 4 production lines, RTLS 측정.
- 한 달 관찰에서 보고된 문제: 충돌 9건, 작업자 수동 자재 회수 17건, 잘못된 barcode scan 11건.
- 데이터 공개: Data Availability Statement는 “No applicable”.
- 원시 RTLS 로그·시뮬레이션 모델 파일: not found.

논문 표의 수치 해석에 주의:
- 950은 simulation production capacity per line.
- 825는 actual production capacity per line.
- 이 수치를 950개 simulation scenario와 825개 observed record로 해석하면 안 된다.
- 표에는 simulated/expected와 actual의 loading time <105/<120 min, tugger time <20/<44 min, Kanban replenishment <2/<1.32 min이 함께 제시된다. Kanban 항목은 숫자만 보면 simulated <2가 actual <1.32보다 낮은 성능을 보장하지 않는다. 본문 서술과 표의 비교 기준이 완전히 일치하는지 확인이 필요하다.
- 공개 원자료가 없으므로 이 논문은 현장 계측 항목·실패 유형·보정 기준으로 사용하고, 수치를 그대로 benchmark 정답지로 사용하지 않는다. [S10]

### 4.6 경로·충돌·대회 benchmark

#### A. League of Robot Runners (LoRR), 2024–2026

- 2024 논문: Chan et al. (2024), ICAPS System Demonstrations, The League of Robot Runners: Competition Goals, Designs, and Implementation.
- 2026 benchmark archive: MAPF-Competition/Benchmark-Archive.
- 2026 code archive: MAPF-Competition/Code-Archive.
- 2026 benchmark: 10 main-round, 5 test-round instances.
- 일부 평가 인스턴스는 최대 10,000 agents 규모.
- 2026 대회는 warehouse logistics에서 stochasticity/uncertainty를 다루는 과제를 포함한다.
- GitHub repository size metadata: Benchmark-Archive 약 330,607 KB, Code-Archive 약 443,327 KB. 이는 GitHub 저장소 크기이지 단일 dataset ZIP 크기는 아니다.
- Benchmark-Archive root license: not found.
- Code-Archive: team별 제출물·라이선스가 다르므로 개별 확인 필요.

검증 가능:
- 대규모 multi-agent path planning.
- task assignment와 lifelong task execution.
- congestion과 route conflict.
- stochastic delay/uncertainty 대응.
- simulation runtime과 task completion.

검증 불가:
- 자재 종류·수량·BOM.
- line-side inventory와 batch start.
- 공급업체·부품공장·조립공장 간 생산 계보.
- 우리 비용 원장과 OTIF.

대회 점수는 완료 작업 수와 virtual-best 기준을 이용한다. 이를 우리 total cost나 OTIF와 같은 지표로 비교하면 안 된다. [S15][S16]

#### B. MAPF in 3D Warehouses: Dataset and Analysis (2024)

- Q. Wang, R. Veerapaneni, Y. Wu, J. Li, M. Likhachev (2024), Proceedings of ICAPS 34, 623–632.
- DOI: 10.1609/icaps.v34i1.31525.
- 데이터: 3D warehouse map benchmark, 1개 기본 map과 14개 추가 변형(총 15개).
- 실험: 10 random seeds, 60초 solver timeout.
- 보고된 solver 조건: 특정 suboptimality bound 5에서 최대 700 agents, 더 엄격한 bound 1.02에서 최대 170 agents 수준의 결과가 보고된다.
- 파일 크기·데이터 라이선스: not found.

검증 가능:
- 다층 창고의 경로 탐색.
- elevator/level 연결.
- 3D route conflict와 solver scalability.

검증 불가:
- 자재 호출·소비·BOM.
- production schedule.
- supplier lead time·tugger route·truck legal constraints.

이 자료는 3D 경로 스트레스 테스트용이지 생산 동기화 benchmark가 아니다. [S17]

#### C. RoboCup Logistics League (RCLL), 2025 rulebook / simulator

- Rulebook: robocup-logistics/rcll-rulebook.
- Simulator: robocup-logistics/rcll-simulator.
- Refbox: robocup-logistics/rcll-refbox.
- Gazebo world/plugin: robocup-logistics/gazebo-rcll.
- 2025 rulebook의 simulation challenge는 2–3 robots를 사용하며 각 로봇이 retrieve와 deliver 작업을 수행하고 C3 제품을 완성하도록 한다.
- 규칙은 production orders, machine sequence, delivery windows, robot tasks, machine downtime을 포함한다.
- 공개 refbox repository에는 compressed benchmark fixtures가 존재한다. 개별 파일의 정확한 의미를 모두 설명하는 manifest는 not found.
- rcll-refbox 및 gazebo-rcll: GPL-2.0.
- rcll-simulator root LICENSE: not found.
- rulebook repository license: not found.

RCLL은 생산 공정과 자재/제품 운송을 하나의 폐루프 testbed에서 시험한다는 점에서 유용하다. 다만 경기 규모가 작고, 자동차 supplier network나 수십 대 트럭·수일 horizon을 검증하지 않는다. 라이선스가 확인되지 않은 simulator/rulebook 코드는 재배포·파생 사용 전에 권리 확인이 필요하다. [S18]

### 4.7 오픈소스 실행 도구

#### OpenTCS

- 저장소: openTCS/opentcs.
- 라이선스: MIT.
- 기능: transport order, vehicle model, dispatching, routing, vehicle communication adapter.
- Loopback/virtual vehicle adapter를 이용한 통신·운행 흐름 시험이 가능하다.
- 공개 production-supply benchmark data: not found.

사용 권고: 우리 시뮬레이터의 AGV control/transport order adapter를 외부 fleet manager와 비교하거나, 차량 명령·상태 전이 인터페이스를 검증하는 용도. OpenTCS 결과를 곧바로 생산 동기화 성능으로 간주하지 않는다. [S19]

#### Open-RMF

- 저장소: open-rmf/rmf_traffic, open-rmf/rmf_demos.
- 라이선스: Apache-2.0.
- 기능: traffic schedule, multi-fleet adapter, traffic negotiation, task dispatch, robot fleet interoperability.
- rmf_demos에는 manufacturing and logistics world, conveyor와 workcell을 포함한 데모가 있다.
- 공개 automotive material supply benchmark: not found.

사용 권고: 다중 fleet의 통행권·예약·교차로 협상과 외부 로봇 fleet 연결을 검증하는 통합 도구. 생산 BOM, line stop, OTIF는 우리 모델에서 별도로 계측해야 한다. [S19]

## 5. 수치 결과와 전이 가능 범위

| 연구·자산 | 보고 수치 | 적용 조건 | 우리 문제로의 전이 한계 |
|---|---|---|---|
| Sang et al. 2024 matrix AGV | 100 instances; 10–50 tasks; 10×10 grid; 10 repeats; 5 s runtime | Foxconn matrix workshop, 표의 5개 10-task 사례에서 DIWO RPD 2.89 / collision 3.64 | 전체 100개 원자료 not found; RPD는 optimum gap 아님 |
| Zeng et al. 2026 multi-compartment AGV | 100 real instances; average RPD 1.984%, best 0.212% | multi-compartment, time windows, matrix workshop | 데이터는 reasonable request; Manhattan grid와 계수 단위 검증 필요 |
| FJCS 2024 | 43 instances; real case 58 parts/41 machines/4 cells/269 operations | setup + inter-cell travel + due dates | fleet/route/vehicle 상태 없음 |
| ALFP 2026 | 36 artificial instances; 7 stations, 49–74 parts, 19–35 families | line feeding + supermarket layout | 동적 dispatch·stochastic delay 없음 |
| Automotive OEM graphs 2024 | 12 precedence graphs; integrated planning 최대 20% 비용 감소 보고 | 한 자동차 제조사 사례와 re-engineered graph | 전체 cost data on request |
| Part feeding 2025 | 기존 할당 대비 최대 56% 비용 감소; 제한된 해에서도 최소 23% | machinery manufacturer 한 곳의 정책·운송 설계 | 동적 자동차 inbound 데이터 없음 |
| DDAJSP-BT 2026 | mean order tardiness 최대 59.16% 감소; assembly waiting 최대 20.29% 감소 | dynamic distributed assembly, batch transfer, look-ahead | 공개 데이터·코드 not found |
| RTLS automotive 2025 | 1개월: 충돌 9, 수동 회수 17, barcode 오류 11; simulation capacity 950 vs actual 825 units/line | 2 tugger trains, 4 production lines | raw RTLS·simulation data not applicable/not found; 표의 Kanban 비교 해석 주의 |
| Zero-buffer AGV line 2026 | small instance Gurobi gap 최대 2.99%; large case에서 비교방법 대비 21.22–38.69% 개선 보고 | synthetic zero-buffer assembly line | 실제 supplier network·BOM 동기화 아님 |
| ASP-BC 2023 | MILP 최대 150 jobs, matheuristic 최대 200 jobs, 10 AGVs; 평균 gap <1% 보고 | battery-constrained round-trip transport | 데이터 라이선스 not found; 생산 BOM 없음 |
| LoRR 2026 | 10 main-round + 5 test-round; 최대 10,000 agents | large-scale MAPF/task assignment, uncertainty | material supply·production 없음 |
| 3D MAPF 2024 | 15 maps, 10 seeds, 60 s timeout | 3D warehouse pathfinding | line feeding·재고 없음 |

**전이 원칙:** 논문에서 보고한 퍼센트는 같은 목적함수·같은 분모·같은 인스턴스 분포·같은 실행 제한이 확인될 때만 비교한다. RPD, IGD, HV, collision count, total cost, OTIF는 서로 대체할 수 없다.

## 6. 우리 시뮬레이터를 위한 재현 시험

### 6.1 목적

30초 tick, 약 8.6일의 finite horizon에서 자재 보충 정책이 생산 batch 시작 가능 시점과 라인 정지·지각을 실제로 개선하는지 검증한다. 공개 데이터는 각 물리·운영 하위 기능의 외부 검증에 사용하고, 최종 성능 판정은 우리 시뮬레이터의 paired-seed test로 한다.

### 6.2 비교 정책

- **B0 — 현행 정책:** 현재 사용 중인 tour-bundle dispatch와 replenishment ranking을 그대로 유지한다.
- **B1 — 단순 기준:** earliest due date와 nearest available vehicle을 조합한 투명한 greedy 기준. 튜닝 없이 고정한다.
- **C1 — 동기화 인지 정책:** 호출 시점 재고, ETA까지의 소비량, all-components-ready, 라인 준비시각, 차량 용량·경로·배터리를 함께 사용한다. 요청별 marginal dispatch value \(V_i(t)\)를 계산하고, feasibility를 통과한 후보 중 양수 가치가 가장 큰 작업을 선택한다.

C1의 자재량은 Zeng et al.의 fill-to-target + ETA 소비량 식을 출발점으로 하되, 단위 검증을 통과한 소비율·단위 중량만 사용한다. [S03]

### 6.3 공개 데이터로 하는 외부 검증

1. **FJCS 43 instances:** small/medium에서 작업 배정·family setup·inter-cell travel 계산을 재현한다. Large와 real instance는 parameter tuning에 사용하지 않고 held-out 검증으로 남긴다. [S04]
2. **Sang 2024 T10 example:** 논문 Table 3의 10-task 사례를 수동 재구성해 call time, latest delivery, material quantity, Manhattan travel, ETA, collision count를 확인한다. 이 사례의 시간(초)은 우리 tick으로 올림 변환한다: \(tick=\lceil seconds/30\rceil\). 전체 100개 데이터가 아니라 공개된 예시만 재현 가능하다는 한계를 기록한다. [S02]
3. **ALFP 36 / SALFP:** 실제 파일 다운로드를 확인한 뒤, line feeding 정책·supermarket·fleet sizing의 입력/출력 결과를 재현한다. 파일 manifest가 확인되지 않으면 다운로드 성공 전까지 검증 완료로 표시하지 않는다. [S08][S09]
4. **ASP-BC:** 배터리·충전·차량 작업 순서만 별도 하위 시험으로 재현한다. 라이선스 확인 전 결과 파일을 재배포하지 않는다. [S05]
5. **LoRR 2026 / 3D MAPF:** 경로 충돌·교통 혼잡·대규모 task assignment stress test에만 사용한다. 이 점수는 production synchronization 결과로 환산하지 않는다. [S15][S16][S17]

### 6.4 우리 시뮬레이터의 paired-seed 시험

**기본 실행**
- 동일 board, 동일 random seed, 동일 horizon에서 B0/B1/C1을 쌍으로 실행한다.
- 한 tick은 30초로 고정한다.
- 전체 horizon은 기존 약 8.6 simulated days로 고정한다.
- 각 정책의 random number stream이 비교 중 달라지지 않도록 공통 난수(common random numbers)를 사용한다.
- 결정 시점마다 state snapshot, 후보 작업, ETA, 선택 행동, score, 실제 결과를 기록한다.

**튜닝과 hold-out**
- 튜닝 seed와 validation seed를 분리한다.
- 최종 held-out은 최소 30 paired seeds를 목표로 하되, 실제 표본 수는 사전 pilot의 paired variance와 검출하려는 최소 효과 크기로 power analysis를 한 뒤 동결한다.
- 한 board 전체를 parameter tuning에서 제외한다. 예를 들어 나머지 board로 계수를 정하고, 사전에 지정한 Spartanburg 또는 Asan board를 최종 hold-out으로 사용한다.
- held-out에는 학습 중 보지 않은 조합을 넣는다: 3개 이상 필수 구성품을 가진 주문, supplier delay, stochastic unloading, dock queue, low battery/charging, machine downtime, route conflict.
- 시험 전에 cost bound, OTIF margin, 법규·blocked-order 판정 조건을 고정한다. 결과를 본 뒤 임계값을 바꾸지 않는다.

### 6.5 필수 평가 지표

| 지표 | 단위·분모 | 목적 |
|---|---|---|
| Total cost | 비용 단위/run | 최종 경제성 |
| Reduced ledger | stoppage + tardiness 비용/run | 자재 동기화 효과를 차량비용과 분리 |
| Line starvation | tick 및 초/라인 | 자재 부족으로 시작 불가한 시간 |
| Work-order OTIF | 정시 완료 작업지시 / due-in-run 작업지시 | 기존 OTIF 정의 |
| Quantity-weighted OTIF | 정시 공급 수량 / due 수량 | 큰 주문의 영향 |
| Kit-ready delay | 초 또는 tick/작업지시 | 마지막 필수 구성품이 준비되는 지연 |
| Material fill rate | 공급 수량 / 필요 수량 | 부분 공급·미공급 측정 |
| Inventory holding | unit·tick 또는 비용 | 과잉 선행 납품의 비용 |
| AGV loaded/empty distance | km 또는 cell-distance | 차량 효율 |
| AGV queue/conflict time | 초/차량 | 경로·도크 혼잡 |
| Battery/charging | kWh, 충전시간 | 에너지 제약 |
| Terminal unclosed lateness | tick·수량 | horizon censoring 노출 |

### 6.6 방법을 무효화하는 결과

다음 중 하나라도 발생하면 C1이 일반화 가능한 개선이라고 판정하지 않는다.

1. **Held-out 실패:** 튜닝에 쓰지 않은 board/seed에서 reduced ledger 개선이 사라지거나, paired confidence interval이 사전 설정한 개선 한계를 넘지 못한다.
2. **OTIF 악화:** 비용은 낮아져도 OTIF가 사전 등록한 허용 margin보다 더 떨어진다.
3. **동기화 실패:** 운송거리·차량 활용률은 좋아지지만 kit-ready delay, line starvation tick 또는 all-components-ready rate가 개선되지 않는다.
4. **안전·운영 위반:** 새 법규 위반, 새로운 blocked work order, 차량 용량 초과, 충돌 또는 deadlock이 발생한다.
5. **미래정보 누출:** C1이 의사결정 시점에 알 수 없는 실제 미래 처리완료·고장·지연값을 사용해야만 이득을 낸다.
6. **정책 취약성:** supplier delay, unloading variance, dock queue의 작은 변화만으로 결과가 역전된다.
7. **horizon 편향:** 종료시점 미완료 주문의 residual lateness/backlog를 별도로 보고했을 때 이득이 사라진다.

### 6.7 재현 패키지로 남길 산출물

각 run에 대해 다음을 저장한다.

- board/model version, seed, run horizon, tick size.
- 입력 데이터 DOI/버전/파일 checksum/라이선스.
- 정책 파라미터와 변경 이력.
- 매 decision snapshot과 선택된 transport task.
- ETA, 예상 소비량, 적재량, 차량 상태, 경로 예약.
- 실제 도착·하역·재고·batch start 결과.
- total cost, reduced ledger, OTIF, kit-ready, starvation, inventory, route conflict.
- paired difference \(ΔC_s=C_{C1,s}-C_{B0,s}\), \(ΔOTIF_s=OTIF_{C1,s}-OTIF_{B0,s}\) 및 paired confidence interval.

이 패키지는 공개 벤치마크의 결과를 우리 비용 원장과 연결하는 재현 증거가 된다.

## 7. 공개 접근성·라이선스 판정표

| 자산 | 접근/크기 | 라이선스 | 재사용 판정 |
|---|---|---|---|
| FJCS 43 | RAR 247 KB | CC BY 4.0 | 즉시 사용 |
| ASP-BC | ZIP 1.0 MB + XLSX 199.1 KB | not found | 다운로드 후 라이선스 확인 |
| Automotive precedence graphs | 12 CSV + PDF, 용량 not found | CC BY 4.0 | 그래프 재사용 가능, full cost data는 별도 |
| ALFP 36 | CSV, 용량 not found | CC BY 4.0 | 파일 manifest 확인 후 사용 |
| SALFP | CSV instances/solutions, 용량 not found | CC BY 4.0 | 파일 다운로드 확인 후 사용 |
| Science Data Bank matrix data | 공개 데이터 선언, manifest not found | not found | 실제 파일 접근 검증 전 조건부 |
| Foxconn 100 instances | 논문 표 일부만 공개 | underlying data license not found | 전체 benchmark로는 불가 |
| Zeng 2026 100 instances | reasonable request | not found | 공개 benchmark로는 불가 |
| 2026 ALFP integrated routing record | Mendeley metadata, files not found | CC BY 4.0 metadata | metadata-only 가능성 확인 |
| 2026 battery/capacity record | Mendeley metadata, files not found | CC BY 4.0 metadata | metadata-only 가능성 확인 |
| Zero-buffer code | GitHub branch + 167.3 KB Zenodo software | GitHub MIT; Zenodo license not found | 코드 사용 가능, 데이터는 합성 |
| Energy-aware package | ZIP 2.5 MB | data CC BY 4.0, code MIT | 에너지 하위 시험에 사용 |
| Limited-buffer multi-load AGV | Zenodo 49.4 MB version, restricted | not found | 공개 재사용 불가 |
| LoRR benchmark/code | GitHub repo 약 330.6/443.3 MB | benchmark root not found; code per-team | 라이선스별 확인 필요 |
| 3D MAPF | 15 maps, 용량 not found | not found | 경로 검증 전용 |
| RCLL | simulator/refbox/Gazebo code | GPL-2.0 일부, simulator/rulebook not found | GPL 및 미확인 권리 검토 |
| OpenTCS | GitHub source | MIT | fleet integration tool |
| Open-RMF | GitHub source/demos | Apache-2.0 | traffic/fleet integration tool |

## 8. 조사에서 찾지 못한 자료

- 자동차 inbound logistics에서 supplier, component plant, assembly plant, truck, work order, BOM, inventory, driver regulation, cost ledger, OTIF를 함께 제공하는 공개 데이터: **not found**.
- tugger train의 RTLS raw trace와 line-side inventory/consumption/order를 연결한 공개 데이터: **not found**.
- Foxconn matrix workshop 100/110개 전체 AGV 인스턴스 파일과 실행 코드: **not found**.
- matrix AGV 2026년 100개 실제 인스턴스의 공개 다운로드: **not found**; 합리적 요청 제공만 확인.
- 통일된 all-components-ready, material synchronization, line starvation metric 표준: **not found**.
- 모든 논문에서 공통으로 사용하는 RPD 정의: **not found**.
- OpenTCS/Open-RMF의 자동차 inbound benchmark dataset: **not found**.
- 2025 RTLS 논문의 원시 위치 로그와 시뮬레이션 모델 파일: **not found**.
- Mendeley 2026 integrated multi-AGV routing 및 battery/capacity 기록의 실제 파일 manifest: **not found**.

## 9. 결론

공개 데이터만으로 자동차 inbound material synchronization 전체를 검증할 수는 없다. 대신 공개 자산을 기능별로 조합할 수 있다.

- 생산·셀 간 이동: FJCS 43.
- line feeding·supermarket·fleet sizing: ALFP 36, SALFP.
- 자동차 조립 선행관계: OEM precedence graphs 12.
- matrix AGV 호출·납기·수량: Liu et al. Science Data Bank 기록과 Sang et al. 공개 10-task 사례.
- 배터리·충전: ASP-BC 및 energy-aware package.
- 경로·충돌·대규모 task assignment: LoRR 2026, 3D MAPF.
- 생산+로봇 통합 testbed: RCLL.
- fleet/traffic 실행 도구: OpenTCS, Open-RMF.

가장 큰 공백은 **실제 자재 호출·소비·BOM·재고·차량 위치·납품·라인 정지·OTIF를 동일한 시계열로 제공하는 공개 데이터**다. 따라서 우리 시뮬레이터의 event log와 paired-seed hold-out 실험이 최종 외부 검증의 중심이어야 한다.

## 10. 출처 목록

각 출처의 역할은 본문 인용 번호와 연결된다. 파일·라이선스·수치가 확인되지 않은 항목은 본문에서 not found로 표시했다.

**[S01] Liu et al. (2023), International Journal of Production Research.**  
A new knowledge-guided multi-objective optimisation for the multi-AGV dispatching problem in dynamic production environments.  
논문: https://doi.org/10.1080/00207543.2022.2122619  
Science Data Bank: https://doi.org/10.11922/sciencedb.01412  
Science Data Bank record: https://www.scidb.cn/en/s/7VNFVf

**[S02] Sang et al. (2024), Tsinghua Science and Technology 29(5), 1355–1367.**  
An Effective Optimization Method for Integrated Scheduling of Multiple Automated Guided Vehicle Problems.  
논문: https://doi.org/10.26599/TST.2023.9010087  
접근 가능한 원문 PDF: https://acikerisim.baskent.edu.tr/server/api/core/bitstreams/06ea51cf-79ed-44ec-a3ac-3775517a8f1c/content

**[S03] Zeng, Xie, Pan, Zhang (2026), Arabian Journal for Science and Engineering.**  
Scheduling Multi-Compartment AGVs in Matrix Manufacturing Workshops Using a Discrete Harris Hawk Optimizer.  
논문: https://doi.org/10.1007/s13369-026-11311-0

**[S04] Deliktas, Özcan, Ustun, Torkul (2024), Data in Brief 54, 110320.**  
A benchmark dataset for multi-objective flexible job shop cell scheduling.  
논문: https://doi.org/10.1016/j.dib.2024.110320  
데이터: https://data.mendeley.com/datasets/rtzby7pv7m/1

**[S05] Boccia, Masone, Sterle, Murino (2023), European Journal of Operational Research 307, 590–603.**  
The parallel AGV scheduling problem with battery constraints: A new formulation and a matheuristic approach.  
논문: https://doi.org/10.1016/j.ejor.2022.10.023  
데이터: https://zenodo.org/records/5703131

**[S06] Schmid, Montreuil, Limère (2024), International Journal of Production Economics 277, 109354.**  
Modeling and solving integrated assembly line balancing, assembly line feeding, and facility sizing problems.  
논문: https://doi.org/10.1016/j.ijpe.2024.109354  
자동차 OEM precedence graph 데이터: https://data.mendeley.com/datasets/tsp5gfd559/1

**[S07] Schmid, Adenipekun, Limère (2025), INFORMS Journal on Applied Analytics 55(2), 154–177.**  
Part Feeding and Internal Transportation Decision Making for a Machinery Manufacturer.  
논문: https://doi.org/10.1287/inte.2023.0039

**[S08] Adenipekun, Limère, Schmid (2026), International Journal of Production Research.**  
Jointly optimizing assembly line feeding and supermarket layouts.  
논문: https://doi.org/10.1080/00207543.2026.2677823  
데이터: https://data.mendeley.com/datasets/tjfdttxvd5/1

**[S09] Verplancke, Thanos, Porbar, Aghezzaf, Limère (2026), International Journal of Production Research.**  
Designing efficient line feeding systems for low-volume, high-variety manufacturing.  
논문: https://doi.org/10.1080/00207543.2026.2731240  
SALFP instances and solutions: https://data.mendeley.com/datasets/zz9jybff2b/1

**[S10] Pekarčíková et al. (2025), Applied Sciences 15(16), 9102.**  
Simulation-Based Optimization of Material Supply in Automotive Production Using RTLS Data.  
논문: https://doi.org/10.3390/app15169102

**[S11] Lai et al. (2026), Computers & Industrial Engineering.**  
Look-ahead-enabled real-time scheduling in dynamic distributed assembly job shops with batch parts transfer.  
논문: https://doi.org/10.1016/j.cie.2026.112167

**[S12] Seidelmann, Mostaghim (2026), Journal of Scheduling.**  
Real-Time Scheduling for Dynamic Flexible Assembly Job-Shops with Limited Buffers and Multiple-Load AGV Dispatching.  
Zenodo supplementary record: https://zenodo.org/records/15798024  
DOI: not found.

**[S13] He, Yu, Yu (2026), IISE Transactions.**  
Scheduling of AGVs in AGV-supported assembly lines consisting of zero-buffer workstations.  
GitHub branch: https://github.com/qrmbqh/Scheduling-of-AGVs-in-AGV-supported-assembly-lines-consisting-of-zero-buffer-workstations/tree/AGV_Schedule  
Zenodo software: https://zenodo.org/records/21921187  
DOI: not found in accessible publisher metadata.

**[S14] Energy-aware multi-AGV scheduling reproducibility package (2026).**  
Zenodo: https://zenodo.org/records/23114943  
논문 venue/authors: not found.

**[S15] Chan et al. (2024), ICAPS System Demonstrations.**  
The League of Robot Runners: Competition Goals, Designs, and Implementation.  
ICAPS demo page: https://icaps24.icaps-conference.org/demos/  
Competition: https://www.leagueofrobotrunners.org/

**[S16] League of Robot Runners benchmark and code archives (2026).**  
Benchmark archive: https://github.com/MAPF-Competition/Benchmark-Archive/tree/main/2026%20Competition  
Code archive: https://github.com/MAPF-Competition/Code-Archive/tree/master/2026%20Competition

**[S17] Wang, Veerapaneni, Wu, Li, Likhachev (2024), Proceedings of ICAPS 34, 623–632.**  
MAPF in 3D Warehouses: Dataset and Analysis.  
논문: https://doi.org/10.1609/icaps.v34i1.31525  
MAPF benchmark portal: https://mapf.info/index.php/Main/Benchmarks

**[S18] RoboCup Logistics League repositories and rulebook.**  
Rulebook: https://github.com/robocup-logistics/rcll-rulebook  
Simulator: https://github.com/robocup-logistics/rcll-simulator  
Refbox: https://github.com/robocup-logistics/rcll-refbox  
Gazebo: https://github.com/robocup-logistics/gazebo-rcll  
Refbox license: https://github.com/robocup-logistics/rcll-refbox/blob/master/LICENSE  
Gazebo license: https://github.com/robocup-logistics/gazebo-rcll/blob/master/LICENSE.md

**[S19] Open-source fleet/traffic tools.**  
OpenTCS: https://github.com/openTCS/opentcs  
OpenTCS MIT license: https://github.com/openTCS/opentcs/blob/master/LICENSES/MIT.txt  
Open-RMF traffic: https://github.com/open-rmf/rmf_traffic  
Open-RMF demos: https://github.com/open-rmf/rmf_demos  
Open-RMF traffic license: https://github.com/open-rmf/rmf_traffic/blob/main/LICENSE.md  
Open-RMF demos license: https://github.com/open-rmf/rmf_demos/blob/main/LICENSE

**[S20] Mendeley Data metadata-only / file access guidance.**  
https://data.mendeley.com/help

**[S21] 2026 Mendeley Data candidate records.**  
Integrated Operation Scheduling and Multi-AGV Routing: https://data.mendeley.com/datasets/h58n39kdfj/1  
Automated Guided Vehicle Scheduling with Battery and Capacity Constraints: https://data.mendeley.com/datasets/khjwbcb42y/1

## 11. 이 관점이 우리 사례에 바꾸는 것

| 우리 사례에서 바꿀 점 | 근거 출처 |
|---|---|
| 운송 요청량을 호출시점 재고만으로 고정하지 않고 ETA까지 소비량을 반영해 계산한다. | [S02][S03] |
| 생산 셀·작업 스케줄과 셀 간 운송시간·준비시간을 독립 검증한다. | [S04] |
| line-feeding 정책·supermarket·fleet sizing을 dispatch와 별도 계층에서 검증한다. | [S06][S07][S08][S09] |
| all-components-ready, kit-ready delay, quantity fill rate를 기존 OTIF와 함께 계측한다. | [S01][S02][S11] |
| 배터리·충전은 생산 동기화와 분리된 하위 benchmark로 검증한다. | [S05][S14] |
| 경로 충돌은 LoRR/3D MAPF로 스트레스 테스트하되 자동차 도로망에 그대로 전이하지 않는다. | [S15][S16][S17] |
| 실제 tugger의 계수 보정은 RTLS 논문을 참고하되 원시 데이터가 없으므로 우리 현장 계측으로 대체한다. | [S10] |
| 최종 성능 주장은 paired-seed held-out board에서 reduced ledger·OTIF·blocked order·법규 위반을 함께 통과해야 인정한다. | [S04][S11][S15] |
| fleet-control/traffic integration은 OpenTCS 또는 Open-RMF로 시험하되, 생산 비용 원장은 우리 시뮬레이터가 계속 소유한다. | [S18][S19] |
