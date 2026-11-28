---
id: Q133-webgpt-practice
question_id: Q133
domain: logistics
source: webgpt-practice
title: 백프레셔 · MaxWeight 스케줄링 — 조립(동기화) 제약과 공용 차량이 있는 망에서
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q133 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q133 — Backpressure / MaxWeight와 조립·공유 운반자원: 현장 실무 · 표준 · 벤더 관점

작성 기준일: 2026-11-29  
대상: 자동차 부품 인바운드 물류의 이산사건 시뮬레이션, 공급사·부품공장·조립공장 간 트럭, BOM 조립 동기화, 공유 차량·도크·운전자 제약

## 0. 범위, 조사 방법, 핵심 결론

이 문서는 같은 Q133의 일반 조사 파일인 [기존 학술·알고리즘 조사](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q133/webgpt.md)를 먼저 읽고 작성했다. 그 파일이 이미 다룬 MaxWeight의 고전적 안정성 정리, 학술적 반례, matching/assembly 네트워크 논문, supply-chain backpressure 연구, 알고리즘 변형과 실험 설계를 다시 장황하게 반복하지 않는다. 여기서는 현장 실무자가 실제로 쓰는 데이터·호출·배차·비용·KPI와 표준·벤더 문서의 범위를 중심으로 정리한다. 수학적 정의는 현장 의사결정에 연결하는 데 필요한 최소한만 다시 적는다.

조사 범위는 ISO, IEC, VDA, VDI, SEMI, ASTM, SAE 및 자동차 업계 지침, Toyota 생산시스템 자료, SAP·Oracle 공식 제품 문서, 공개 산업 사례, 공개 코드와 벤치마크다. 표준 전문이 유료이거나 공개 미리보기만 있는 경우에는 확인 가능한 범위와 확인할 수 없는 범위를 분리했다. 공개 자료에서 찾지 못한 수치나 정의는 임의로 추정하지 않고 **not found**라고 표시한다.

### 0.1 핵심 결론

1. 공개적으로 확인한 자동차 물류 표준·OEM 공급사 지침·주요 TMS/APS 벤더 문서에서는 Backpressure 또는 MaxWeight를 자동차 인바운드 배차의 표준 알고리즘으로 규정하거나 실제 제품 알고리즘으로 명시한 사례를 찾지 못했다. **산업 표준 알고리즘으로서의 Backpressure/MaxWeight: not found.** [S01–S24, S29–S38]

2. 공개 자료에서 확인되는 실무 구조는 대체로 다음의 계층형 조합이다.
   - 생산 수요·납기·차종/품번 순서의 호출: JIT/JIS, 납품 스케줄, delivery call-off
   - 재고 보충 신호: Kanban / pull / supermarket
   - 공급사 집하와 공장 내 공급: 정기 Milk-run, 정해진 경로·회차·정차지
   - 생산 및 운송 계획: 유한 용량 APS, TMS의 hard/soft constraint와 비용 기반 최적화
   - 공장 도착 후: Yard Management, 도크·게이트·인력·하역장 용량 관리 [S03–S20, S29–S38]

3. 조립 동기화는 단순히 부품별 재고가 큰지 작은지의 문제가 아니다. 한 작업지시의 BOM에 필요한 부품이 모두 있어야 조립 배치가 시작되는 구조에서는, 실무적으로 중요한 양은 개별 품목의 대기량만이 아니라 **해당 작업지시의 완전한 키트가 몇 개 만들어지는지**다. Toyota의 JIT 설명도 한 부품의 결품만으로 완성차 조립이 막힐 수 있음을 명시한다. [S31]

4. 트럭은 독립된 서비스 채널이 아니다. 한 차량이 여러 운송 요청을 동시에 수행할 수 없고, 적재량·운행시간·도크·시간창·경로 순서가 결합된다. VDI 3636은 트럭 도착·출발과 도크·게이트·인력·하역장비의 계획·조정·제어를 별도 Yard Management 문제로 다룬다. Oracle OTM 문서도 차량 자원 스케줄과 경로 생성이 완전히 같은 단계에서 최적화되지 않는 구현상의 경계를 공개한다. [S11, S35–S38]

5. 따라서 우리 시뮬레이터에 가장 현실적인 적용은 Backpressure를 전체 TMS의 대체물로 보는 것이 아니라, **조립 키트 완성 가능성에 기반한 온라인 우선순위 점수**로 쓰고, 실제 실행 가능한 트럭·경로·도크 조합은 별도의 제약 최적화기로 고르는 하이브리드다. 이 조립 키트 점수는 이 보고서가 제안하는 모델링 방법이지, VDA/VDI/ISO가 규정한 공식 Backpressure 식은 아니다.

### 0.2 근거 수준 구분

| 구분 | 이 보고서에서 확인한 내용 | 해석 |
|---|---|---|
| 확립된 실무 사실 | JIT/JIS 호출, Kanban/pull, Milk-run, 시간창·차량용량·도크용량·운전자 가용성, 물류 KPI와 프로세스 감사가 표준·벤더 문서에 나타남 | 현장 시스템의 실제 입력·제약·운영 관행으로 취급 가능 |
| 공통 관행 또는 대표 사례 | 정기 Milk-run, 고정 경로, IT-Kanban, ACO/GA·2-opt/3-opt·MIP 등 최적화 | 여러 공개 사례에서 관찰되지만 모든 OEM·공장에 보편적이라고 단정할 수 없음 |
| 학술적으로 확립되었으나 현장 적용은 별개 | MaxWeight의 특정 큐잉 네트워크 안정성 결과, Perturbed MaxWeight 등 | 모델 가정이 충족되는지 확인해야 하며, 유한 기간 총비용·OTIF 최적성을 뜻하지 않음 |
| 논쟁적·제한적 증거 | 단일 공장 사례의 개선율, 공급망 벤더의 마케팅 수치, 특정 알고리즘의 성능 | 표본·조건·비용함수·대조군이 공개되지 않으면 우리 계수로 전용하지 않음 |
| not found | 자동차 OEM 인바운드에서 실제 운영 중인 Backpressure/MaxWeight의 공개 배포 사례, 표준화된 pressure 계수, 범용 30초 배차 주기, 공개 OEM 원시 운송 이벤트 데이터 | 없다고 단정하는 것이 아니라 공개 조사 자료에서 확인되지 않았다는 뜻 |

## 1. 현장 의사결정의 실제 단위와 의사결정 시점 정보

### 1.1 무엇을 결정하는가

실무에서 트럭 배차의 의사결정 단위는 단순히 “품목 A를 어느 공장으로 보낼 것인가”가 아니다. 한 번의 의사결정은 다음을 함께 포함할 수 있다.

- 어떤 트럭·운전자에게 운송 요청을 배정할 것인가
- 한 회차에 어느 공급사·허브·공장을 어떤 순서로 방문할 것인가
- 각 정차지에서 어떤 품목을 몇 개 싣고 내릴 것인가
- 어느 시간창에 픽업·납품할 것인가
- 기존 회차에 합칠지, 별도 회차를 만들지, 다음 Milk-run까지 기다릴지, 긴급 운송을 쓸지
- 도착지 도크·게이트·하역 인력의 용량을 어떻게 예약할 것인가

VDI 3636의 Yard Management 범위는 트럭의 도착·출발 프로세스에 대한 계획, 조정, 배차, 제어를 포함하고, 램프·게이트·직원·하역 보조장비의 사용률을 높이면서 혼잡과 체류시간을 줄이는 것을 목표로 한다. 단순 수동 호출부터 복잡한 수학적 최적화까지 구현 범위가 달라질 수 있지만, 물품 자체의 공급·회수 조직은 이 지침의 범위 밖이라고 명시한다. 즉 운송계획과 공장 야드 운영은 연결되지만 같은 문제는 아니다. [S11]

### 1.2 의사결정 시점에 확인할 정보

| 정보 묶음 | 실무에서 사용하는 정보 | 표준·제품 근거 | 모델링 시 주의점 |
|---|---|---|---|
| 생산 수요 | 고객 주문, 생산계획, 작업지시, 수량, 납기, 생산순서, 변경·취소 호출 | VDA 6.8은 고객 요구·생산계획·호출·병목·자재 가용성을 생산계획 입력으로 다룬다. VDA 4984는 납품 스케줄과 호출 메시지를 정의한다. [S03, S19] | 확정 주문, 예측, sequence call-off를 같은 확실성으로 취급하지 말 것 |
| 조립 순서 | 차종·옵션·차량별 생산순서, JIS 순서, 특정 부품의 sequence call-off | Volkswagen의 DELJIT/SYNCRO 및 VDA 4984의 JIS 관련 메시지·gross demand 항목 [S19, S20] | sequence가 동결되기 전에는 최종 도착시각·품목 우선순위가 바뀔 수 있음 |
| BOM 및 부품 재고 | 작업지시별 구성품 수량, 공장·품목별 가용재고, 예약재고, 결품, 입고예정 | SAP IBP의 component coefficient 및 dependent component demand key figure [S32] | 부품별 재고만으로 조립 가능 여부를 대체하지 말 것 |
| 입고예정 | 공급사 출하 예정, 확정 운송, 픽업·도착 ETA, 지연·미도착 상태 | VDA 4984의 스케줄·호출 메시지, SAE J1587의 차량 데이터 교환 항목, SAP/Oracle TMS [S19, S20, S29, S35] | 확정 ETA와 예측 ETA를 구분하고 ETA 오차를 따로 계측할 것 |
| 차량·운전자 | 차량 위치, 적재용량, 현재 적재량, 차량 종류, 운전자 근무·운행시간, 휴식·일일 운전 제한 | VDI 4458 fleet management, SAE J1587 차량 정보, EU Regulation 561/2006 [S08, S29, S30] | EU 법규를 미국·일본·한국 보드에 그대로 적용하면 안 됨 |
| 경로·시간창 | 이동시간, 정차 순서, 공급사·공장 운영시간, 픽업·납품 시간창, 상하차 서비스시간 | SAP TM VSR, Oracle OTM route optimization, VDA 6.8 transport concept [S03, S34–S38] | 이동시간은 상태·시간대에 따른 예측값이며, 정차 순서에 따라 전체 ETA가 달라짐 |
| 도크·야드 | 도크별 시간당 처리능력, 게이트, 대기공간, 하역 인력, 지게차·크레인, 예약된 도착 | VDI 3636, Oracle OTM location capacity [S11, S38] | 트럭이 이동 가능하더라도 도크가 없으면 서비스가 완료되지 않음 |
| 보충 정책 | Kanban 신호, supermarket 재고, 최소·최대 재고, 보충 주기, Milk-run 회차 | Toyota TPS, VDI 2512, VDI 5586 [S05, S06, S31] | 재고 보충 신호는 전체 네트워크 최적 배차와 동일하지 않음 |

### 1.3 VDA 4984가 보여주는 실제 호출 정보

Volkswagen Group의 VDA 4984 납품 호출 지침은 공급망에서 실제로 교환되는 메시지의 종류와 시간 정보를 보여주는 유용한 공개 자료다. 공개 지침에서 확인되는 메시지 유형에는 납품 스케줄, JIT 호출, 일일 호출, JIS gross demand 관련 메시지가 포함된다. 지침의 메시지 구분에는 forecast·호출 성격의 구분 코드와 납품일·가장 이른 도착·가장 늦은 도착 등 시간 정보가 등장한다. BGM+242 일일 호출에 대해서는 가까운 미래의 일정 범위(지침에서 5~18일 범위로 설명되는 구간)가 제시된다. 이는 **Volkswagen 메시지 구현의 호출 horizon**이지, 모든 자동차 회사의 운송 리드타임이 5~18일이라는 뜻은 아니다. [S19]

이 자료에서 중요한 실무적 시사점은 다음과 같다.

- 현장 시스템은 현재 재고만 보지 않고 예측 스케줄, firm call-off, JIT/JIS 호출을 구분한다.
- 납품 요청은 단일 due tick이 아니라 earliest/latest time window를 가질 수 있다.
- 생산순서가 바뀌면 JIS 호출이 바뀔 수 있으므로, 운송계획은 확정 구간과 변경 가능한 구간을 나눠야 한다.
- VDA 4984는 데이터 교환 지침이지, 어떤 호출을 먼저 실어야 하는지 또는 어떤 트럭 경로를 선택해야 하는지 정하는 알고리즘이 아니다. Backpressure pressure 값은 **not found**. [S19, S20]

### 1.4 우리 시뮬레이터의 결정 시점 정의

우리 모델의 한 틱은 30초이고 전체 run은 약 8.6일이다. 그러나 조사한 표준·벤더 문서에서 모든 배차를 30초마다 재계산해야 한다는 규정은 찾지 못했다. **범용 배차 갱신 주기: not found.**

따라서 의사결정은 “매 틱 무조건 배차”로 고정하기보다 아래 사건에서 발생하는 이벤트 기반 decision epoch로 정의하는 편이 현장 시스템의 구조에 가깝다.

1. JIT/JIS 또는 납품 호출 수신
2. Kanban/supermarket 보충 신호 발생
3. 트럭이 회차를 마치거나 새 운송 요청을 받을 수 있게 됨
4. ETA 변경, 공급사 출하 지연, 도크 예약 변경
5. 조립 작업지시의 sequence 또는 납기 변경
6. 예정된 batch start 전에 구성품 부족이 예상됨
7. 긴급 운송·회차 재편성·다른 트럭으로의 재배정이 필요해짐

이는 권고하는 시뮬레이션 이벤트 설계이며, 특정 표준이 정한 공통 이벤트 목록은 아니다.

## 2. 현장에서 쓰는 방법과 Backpressure/MaxWeight의 연결

### 2.1 JIT/JIS와 Kanban: 수요를 전달하는 신호

Toyota Production System은 JIT를 필요한 것을, 필요한 때에, 필요한 양만큼 만드는 방식으로 설명하고 Kanban을 생산·보충 신호로 사용한다. 조립에 필요한 부품 하나가 없으면 완성품을 만들 수 없다는 점도 Toyota의 생산시스템 설명에 명시되어 있다. [S31]

VDI 2512는 서로 다른 생산 단계 사이의 JIT/JIS 공급 원칙을 다루고, VDA 4984와 Volkswagen의 EDI 지침은 납품 스케줄과 JIT/JIS 호출을 시스템 간 데이터로 교환하는 방식을 다룬다. [S05, S19, S20]

이 방식과 Backpressure는 일부 직관을 공유하지만 동일하지 않다.

- Kanban은 소비·인출·보충 필요를 전달하는 pull 신호다.
- JIT는 필요한 시점과 양을 맞추는 공급 원칙이다.
- JIS는 부품을 생산·조립 순서에 맞춰 공급하는 방식이다.
- Backpressure는 네트워크의 upstream/downstream queue 상태 차이를 이용해 서비스 방향·우선순위를 정하는 제어 규칙이다.

따라서 Kanban 카드 수나 JIS sequence를 그대로 Backpressure queue length로 간주해서는 안 된다. 실제 재고·예약·확정입고·생산순서가 어느 시점에 알려지는지 명시해야 한다. [S05, S19, S20, S31]

### 2.2 Milk-run: 반복 경로와 회차 용량

VDI 5586은 공장 내부 Milk-run 시스템의 계획과 dimensioning을 다루고, VDI 5587은 생산 공급 시스템의 기본·설계·실무 예를 다룬다. 이들은 공급점, 회차, 정차지, 운반량, 공급주기와 내부 물류 흐름을 설계하는 데 관련된다. 단, VDI 5586은 공장 내부 Milk-run용이므로 공급사 간 장거리 도로 운송 트럭에 그대로 적용하는 표준은 아니다. [S06, S07]

외부 공급사 Milk-run에서는 공급사 방문 순서와 회차가 미리 계획되는 경우가 공개 연구에서 관찰된다. Baals, Emde, Jabali(2026)는 자동차 JIT 부품 공급을 위한 Milk-run 배정 문제를 다루면서, 실제 운영에서는 Milk-run 경로와 대략적인 스케줄을 미리 고정하는 관행을 모델링한다. 정확한 납기 시점은 생산순서가 확정된 뒤에야 알려질 수 있고, 변동에 대응하기 위한 express shipment와 회차 간 재배정이 필요할 수 있다고 설명한다. [S41]

Milk-run의 최소한의 운영 계산은 다음과 같이 표현할 수 있다. 이는 VDI가 지정한 단일 표준식이 아니라 회차 시간과 적재 가능성을 시뮬레이터에서 명시하기 위한 정의다.

\[
T_{\mathrm{tour}}
=
\sum_{e\in \mathrm{route}} t^{\mathrm{drive}}_e
+
\sum_{s\in \mathrm{stops}}
\left(t^{\mathrm{load}}_s+t^{\mathrm{unload}}_s+t^{\mathrm{wait}}_s\right)
+
t^{\mathrm{break}}
\]

- \(T_{\mathrm{tour}}\): 회차 전체 소요시간, 시간 단위
- \(t^{\mathrm{drive}}_e\): 경로 구간 \(e\)의 이동시간, 시간
- \(t^{\mathrm{load}}_s,t^{\mathrm{unload}}_s\): 정차지 \(s\)의 상·하차시간, 시간
- \(t^{\mathrm{wait}}_s\): 공급사·도크·시간창으로 인한 대기시간, 시간
- \(t^{\mathrm{break}}\): 법정·운영 휴식시간, 시간

적재 제약은 품목 부피 또는 중량 단위를 통일해 다음처럼 표현할 수 있다.

\[
\sum_m v_m q_{rm} \leq Cap_r
\]

- \(q_{rm}\): 트럭 \(r\)에 싣는 품목 \(m\)의 수량, 단위
- \(v_m\): 품목 \(m\) 한 단위의 부피 또는 중량 환산계수
- \(Cap_r\): 트럭 \(r\)의 적재용량, 동일 단위

이 식은 트럭별 적재용량을 검사할 뿐, BOM 키트 완성이나 도크·운전자 동시 제약을 자동으로 해결하지 않는다.

### 2.3 Yard Management: 도크는 별도의 공유 서버다

VDI 3636은 트럭 도착·출발 프로세스의 계획·조정·배차·제어를 다루며, 도크·게이트·직원·하역장비의 자원 사용률을 높이고 트럭 혼잡과 체류시간을 줄이기 위해 도착 흐름을 하루·주·월 단위로 평준화할 수 있다고 설명한다. 시스템 구현은 수동 호출부터 수학적 최적화까지 다양하다. 다만 물품 자체의 공급·회수 조직은 해당 지침의 범위 밖이다. [S11]

이것은 우리 모델에서 다음 두 결정을 분리해야 한다는 뜻이다.

- 네트워크 결정: 어느 트럭이 어느 공급사에서 무엇을 싣고 어느 공장으로 갈 것인가
- 야드 결정: 그 트럭이 어느 도크에 언제 도착하고 어느 인력·하역장비를 사용할 것인가

트럭이 목적지에 도착했더라도 도크가 가득 차 있으면 실제 납품 완료가 아니다. 따라서 도크 대기시간을 운송시간이나 단순한 트럭 유휴시간에 합쳐 없애지 말고, 별도의 공유 자원 queue로 계측하는 것이 좋다. [S11, S38]

### 2.4 유한 용량 APS/TMS: 벤더가 공개하는 최적화 구조

SAP와 Oracle의 공식 문서는 실제 운송·생산 소프트웨어가 사용하는 의사결정 구조를 보여준다.

- SAP IBP는 BOM component coefficient, dependent component demand, 구성품의 late-delivery/non-delivery 비용률 등 구성품 의존 수요를 나타내는 key figure를 제공한다. [S32]
- SAP IBP의 비용 key figure에는 inventory holding cost per unit per day, late delivery cost per unit per day, non-delivery cost per unit, transportation cost per unit, fixed transportation cost 등 여러 항목이 있다. 비용 값은 실제 통화 금액이라기보다 목적함수 내 상대적 중요도를 나타내는 추상 숫자로 입력할 수 있다고 설명한다. [S33]
- SAP Transportation Management의 VSR optimizer는 freight unit 배정, 경로·순서·차량·시작시간을 최적화하며 hard constraints와 soft constraints를 구분한다. 문서와 교육자료는 evolutionary local search 기반 최적화와 비용·penalty 기반 평가를 설명한다. [S34]
- Oracle Transportation Management는 multi-stop route sequencing에 enumeration, 2-opt, 3-opt, MIP 및 time-window MIP 등을 제공한다. 알고리즘 선택 기준과 계산비용은 정차 수 및 문제 설정에 따라 달라진다. [S37]
- Oracle OTM의 Fleet Aware Bulk Plan과 Resource Scheduler는 차량 자원 스케줄과 작업 배정을 다루지만, route 생성과 resource assignment가 완전히 하나의 통합 단계에서 수행되는 것은 아니다. 여러 bulk plan이 같은 resource schedule을 동시에 읽으면 자원 중복 배정 위험이 생길 수 있다고 벤더 문서가 경고한다. [S35, S36]

이들 제품은 현장에서 중요한 제약과 비용을 모델링하지만, 공개 문서에서 Backpressure/MaxWeight라는 이름의 알고리즘은 찾지 못했다. 또한 SAP IBP의 BOM dependent demand가 곧바로 SAP TM의 개별 도로 트럭 경로와 완전한 조립 키트를 하나의 최적화 문제로 풀어준다는 공개 근거도 **not found**다.

### 2.5 Backpressure / MaxWeight의 최소 수학 정의

고전적인 MaxWeight의 간단한 표현은 현재 queue 길이와 가능한 서비스량의 곱을 최대화하는 것이다. [S49 및 기존 Q133 일반 조사]

\[
\mu^*(t)
\in
\arg\max_{\mu\in \mathcal{S}(s_t)}
\sum_i Q_i(t)\mu_i(t)
\]

- \(Q_i(t)\): 시각 \(t\)의 queue 또는 buffer 상태, 품목·장소별 수량
- \(\mu_i(t)\): 해당 queue에서 처리·이동·소비되는 서비스량, 단위/시간 또는 단위/결정 epoch
- \(\mathcal{S}(s_t)\): 현재 상태 \(s_t\)에서 실제로 가능한 서비스 집합

단일 품목이 upstream \(i\)에서 downstream \(j\)로 이동하는 경우의 backpressure weight는 보통 다음과 같이 쓸 수 있다.

\[
W_{i\rightarrow j}(t)=Q_i(t)-Q_j(t)
\]

- \(Q_i\): upstream buffer의 대기량
- \(Q_j\): downstream buffer의 대기량
- 양의 차이는 upstream에서 downstream으로 서비스를 제공할 유인을 나타냄

일반적인 processing activity \(a\)가 여러 buffer를 소비·생성한다면, \(\Delta_{ia}\)를 activity 한 번의 실행으로 buffer \(i\)에 발생하는 순유입량이라고 정의할 때 다음 형태로 쓸 수 있다.

\[
W_a(t)=-\sum_i Q_i(t)\Delta_{ia}
\]

이 식의 의미는 activity가 queue 상태에 미치는 순변화를 queue weight로 평가한다는 것이다. 실제 안정성 정리는 도착과정, feasible service set, 제어 가능한 activity, 큐잉 네트워크 구조 등 구체적인 가정에 의존한다. 이 수식만으로 자동차 공급망의 안정성이나 비용 최적성이 자동 보장되는 것은 아니다. [S49]

### 2.6 조립 동기화를 반영하는 키트 완성량

자동차 조립에서 한 작업지시 \(w\)의 키트가 완성되려면 필요한 모든 구성품이 있어야 한다. Toyota의 JIT 설명과 VDA 6.8의 material availability·bottleneck·JIS 관련 요구는 이러한 조립 동기화의 실무적 중요성을 뒷받침한다. [S03, S31]

다음은 우리 시뮬레이터에 적용할 수 있는 조립 인식형 quantity다. 이는 표준 Backpressure 식이 아니라, 개별 부품 queue의 단순 합산이 완전한 키트의 수를 잘못 평가하는 문제를 줄이기 위한 제안이다.

\[
K_w(t;a)=
\min\left[
q_w^{\mathrm{remaining}},
\min_{m\in BOM(w)}
\left\lfloor
\frac{
I_{p(w),m}(t)
+
R_{p(w),m}(t;\tau_w)
+
x_{wm}(a)
}{
b_{wm}
}
\right\rfloor
\right]
\]

- \(K_w(t;a)\): 후보 운송계획 \(a\)를 실행했을 때 작업지시 \(w\)에 대해 확보 가능한 완전한 키트 수, 키트
- \(q_w^{\mathrm{remaining}}\): 작업지시의 잔여 생산수량, 완제품 단위
- \(BOM(w)\): 작업지시 \(w\)에 필요한 구성품 집합
- \(I_{p(w),m}(t)\): 목적 공장 \(p(w)\)의 품목 \(m\) 현재 가용재고, 부품 단위
- \(R_{p(w),m}(t;\tau_w)\): 계획 시작시각 \(\tau_w\) 이전에 도착이 확정된 입고예정량, 부품 단위
- \(x_{wm}(a)\): 후보 운송계획 \(a\)가 추가로 공급하는 품목 \(m\)의 양, 부품 단위
- \(b_{wm}\): 완제품 한 개에 필요한 품목 \(m\)의 BOM 소요량, 부품/완제품

실제 batch start에는 라인 가용성·수요·batch size 조건도 필요하므로 다음과 같이 구분한다.

\[
K_w^{\mathrm{start}}(t;a)
=
\mathbf{1}\{\text{line free and demand exists}\}
K_w(t;a)
\]

\[
\Delta K_w(a)=
K_w^{\mathrm{start}}(t;a)
-
K_w^{\mathrm{start}}(t;\mathrm{hold})
\]

- \(\Delta K_w(a)\): 아무 운송도 하지 않는 hold 대비 후보 계획이 추가로 확보하는 키트 수

이 수량을 사용하면 개별 부품을 더 많이 옮겼지만 완전한 키트 수는 늘지 않는 행동을 낮게 평가할 수 있다. 후보 계획의 우선순위를 다음처럼 만들 수 있다.

\[
W^{\mathrm{kit}}(a)
=
\sum_w \omega_w(t)\Delta K_w(a)
-
\lambda_{\mathrm{truck}}\Delta C_{\mathrm{truck}}(a)
-
\lambda_{\mathrm{inv}}\Delta C_{\mathrm{inv}}(a)
\]

- \(\omega_w(t)\): 작업지시 \(w\)의 키트 한 개를 추가 확보할 때 회피되는 정지·지각 손실의 한계가치, 비용/키트
- \(\Delta C_{\mathrm{truck}}(a)\): 후보 운송계획의 추가 운송비용, 비용 단위
- \(\Delta C_{\mathrm{inv}}(a)\): 추가 재고 보유비용, 비용 단위
- \(\lambda_{\mathrm{truck}},\lambda_{\mathrm{inv}}\): 서로 다른 단위를 맞추는 계수 또는 정규화 가중치

이 점수는 **assembly-aware pressure heuristic**으로 부를 수 있지만, MaxWeight의 throughput-optimality를 그대로 보존한다는 증명은 없다. 실제 안정성 주장을 하려면 이 score가 유도하는 서비스 규칙과 feasible action set에 대해 별도 분석이 필요하다.

### 2.7 트럭을 공유 서버로 모델링하기

트럭 \(r\)의 경로·운송·적재 결정을 하나의 joint action \(a\)로 묶고, 실행 가능한 집합을 다음과 같이 정의하는 편이 안전하다.

\[
\mathcal{A}(s_t)=
\left\{
a:
\begin{array}{l}
\sum_j x_{rj}(a)\leq 1 \quad \forall r,\\
\sum_m v_m q_{rm}(a)\leq Cap_r \quad \forall r,\\
e_s\leq ETA_s(a)\leq l_s \quad \forall s,\\
\sum_r z_{rd}(t;a)\leq D_d(t) \quad \forall d,\\
H_r(a)\leq H_r^{\mathrm{legal}} \quad \forall r
\end{array}
\right\}
\]

- \(x_{rj}(a)\): 트럭 \(r\)이 운송 작업 \(j\)를 수행하면 1인 배정 변수
- \(q_{rm}(a)\): 트럭 \(r\)이 운반하는 품목 \(m\)의 수량
- \(v_m\): 품목 \(m\)의 적재용량 계수
- \(Cap_r\): 트럭 \(r\)의 적재용량
- \(ETA_s(a)\): 후보 계획에서 정차지 \(s\)에 도착할 예측시각
- \([e_s,l_s]\): 정차지의 허용 도착 시간창
- \(z_{rd}(t;a)\): 트럭 \(r\)이 시각 \(t\)에 도크 \(d\)를 점유하면 1
- \(D_d(t)\): 도크 \(d\)의 동시 처리용량
- \(H_r(a)\): 후보 계획에서 운전자 \(r\)이 사용하는 운전시간
- \(H_r^{\mathrm{legal}}\): 적용 관할의 법적·운영 한도

Backpressure 점수는 이 feasible set 안에서만 최적화해야 한다.

\[
a_t^*
\in
\arg\max_{a\in\mathcal{A}(s_t)}
W^{\mathrm{kit}}(a)
\]

독립된 운송 요청마다 따로 최대 pressure를 고르면 한 트럭을 두 작업에 동시에 배정하거나, 같은 도크를 여러 트럭이 동시에 사용하는 불가능한 서비스 벡터를 만들 수 있다. Oracle OTM이 fleet resource schedule과 work assignment를 별도 관리하고 동시 bulk plan의 중복 배정 위험을 경고하는 것은 이러한 shared-server 문제를 제품 수준에서도 다룬다는 사례다. [S35, S36]

## 3. 안정성 결과와 조립·matching 제약에서의 실패 위험

### 3.1 안정성 정리의 현장 해석

표준 MaxWeight는 특정 확률적 큐잉 네트워크에서 도착률이 capacity region 안에 있고, 가능한 서비스 집합이 정확히 모델링되며, 정책이 해당 서비스 집합을 올바르게 최적화한다는 조건 아래 throughput stability를 보장하는 대표 정책이다. Tassiulas와 Ephremides(1992)의 고전 결과가 이 계열의 출발점이다. [S49]

그러나 현장 물류에서 다음 세 가지를 혼동하면 안 된다.

1. **Queue stability**: 장기적으로 queue가 무한히 커지지 않는가
2. **Service level**: 납기 내 완제품·부품 공급 비율이 높은가
3. **Economic optimality**: 정지·지각·운송·재고 총비용을 최소화하는가

첫 번째에 대한 정리가 두 번째와 세 번째를 자동으로 보장하지 않는다. 특히 현재 시뮬레이터의 8.6일 유한 horizon에서 얻은 총비용과 OTIF는 유한 기간 성능이지, 양의 재귀성이나 장기 queue stability의 수학적 증명이 아니다.

### 3.2 Complementarity / underflow 문제

Huang과 Neely(2011)는 processing network에서 queue underflow와 서비스 가능성 제약을 다루며, 표준 MaxWeight에 queue perturbation을 넣는 Perturbed MaxWeight 계열을 제시한다. 요점은 일부 네트워크에서 단순한 queue weight만으로는 필요한 입력 자원이 바닥나지 않도록 보장하기 어렵다는 것이다. [S49]

자동차 조립에서의 보완성은 다음처럼 나타난다.

- BOM이 A 1개 + B 1개 → 완제품 1개라고 하자.
- 조립공장에는 A가 충분히 있고 B가 없다.
- 공급사 쪽 A queue가 크고 B queue가 작다면, 품목별 queue 차이만 보는 단순 pressure는 A를 먼저 운반하도록 점수를 줄 수 있다.
- 하지만 A를 더 가져와도 완전한 키트 수는 늘지 않는다. B를 1개 가져오면 조립 가능 키트가 1개 늘어난다.

이 예는 산업 현장에서 측정한 수치가 아니라 complementarity를 드러내기 위한 설명용 반례다. 핵심은 **부품 이동량 증가와 생산 가능한 키트 수 증가가 같지 않다**는 것이다.

따라서 개별 품목별 pressure를 쓰더라도 작업지시별 BOM의 병목 구성품, 완전 키트 수, sequence due date를 별도로 반영해야 한다. SAP IBP의 component coefficient 및 dependent component demand key figure는 상용 계획 시스템에서도 BOM 의존성을 별도 데이터로 표현한다는 근거다. [S32]

### 3.3 Matching과 assembly의 차이

Matching queue에서는 호환되는 입력 쌍·그룹이 모여야 서비스가 일어난다. Assembly에서는 한 작업지시의 여러 구성품이 BOM 비율대로 모여야 batch가 시작된다. 둘 다 독립 queue를 각각 최대화하는 것으로는 충분하지 않을 수 있다.

다만 “assembly가 있으면 모든 MaxWeight가 실패한다”는 결론도 옳지 않다. 중요한 것은 다음이다.

- 실제 matching/BOM compatibility가 service feasibility에 포함되어 있는가
- 필요한 구성품의 underflow·예약·확정입고를 상태에 포함했는가
- batch start 및 라인 가용성 조건이 action set에 반영되어 있는가
- 트럭·도크·운전자·경로의 공유 자원 제약이 동시에 반영되어 있는가

구체적인 matching network의 안정성 조건과 MaxWeight 반례는 기존 Q133 일반 조사 파일에 정리되어 있으므로 여기서는 반복하지 않는다. [P1]

### 3.4 공유 서버가 만드는 별도의 실패

조립 보완성과 별개로, 공유 트럭·도크·운전자 제약을 빠뜨리면 다음 문제가 생긴다.

| 빠진 제약 | 잘못된 결과 | 현장 문서에서 확인되는 관련 통제 |
|---|---|---|
| 트럭당 동시 작업 1개 | 한 트럭이 두 운송 요청을 동시에 수행 | VDI 4458 fleet management, SAP/Oracle vehicle resource [S08, S34–S36] |
| 적재량·부피·중량 | 트럭 적재량 초과 또는 일부 품목 누락 | SAP VSR, Oracle equipment/capacity [S34–S38] |
| 도크·게이트 용량 | 도착한 트럭이 하역하지 못하고 대기 | VDI 3636, Oracle location capacity [S11, S38] |
| 운전자 운행·휴식시간 | 법적 운행 제한 위반 | EU Regulation 561/2006 등 관할 법규 [S30] |
| 경로 순서·시간창 | 개별 운송은 가능해도 전체 회차가 시간창을 위반 | SAP VSR, Oracle multi-stop routing [S34, S37] |
| 계획 동시 실행 시 자원 중복 | 여러 최적화 작업이 같은 차량을 중복 예약 | Oracle Fleet Aware Bulk Plan 경고 [S35, S36] |

### 3.5 현장 적용에 대한 판단

- **확립된 사실:** 표준·벤더는 BOM dependent demand, hard/soft constraints, vehicle capacity, time windows, dock/resource schedule을 별도 항목으로 모델링한다. [S03, S11, S32–S38]
- **학술적으로 확립된 사실:** MaxWeight 계열은 정해진 모델과 조건 아래 queue stability를 다루며, underflow·matching·non-convex service constraints가 있으면 단순한 형태의 정책을 그대로 적용할 수 없다. [S49 및 P1]
- **not found:** 공개된 자동차 OEM의 실제 inbound truck dispatch에서 MaxWeight/Backpressure를 production deployment로 사용했다는 검증 가능한 사례.
- **실무 결론:** raw per-part pressure를 바로 트럭 배차에 적용하지 말고, 완전 키트의 한계 증가량을 계산한 뒤 차량·도크·운전자 제약을 포함한 joint action에서 선택해야 한다.

## 4. 표준·가이드라인 조사

### 4.1 자동차 공급망과 생산 물류

| 표준·지침 | 현장 범위와 공개적으로 확인되는 내용 | Backpressure/MaxWeight와의 관계 | 접근 조건 |
|---|---|---|---|
| AIAG/Odette MMOG/LE V6 [S01, S02] | 자동차 공급망의 자재관리·생산계획·납품·물류 프로세스 성숙도를 평가하는 self-assessment. V6 소개 자료는 Full/Basic assessment와 F1/F2/F3 중요도 분류 및 점수 기준을 제시한다. | 알고리즘 표준이 아니라 공급망 운영 프로세스·역할·측정·개선 평가. Pressure 식은 not found. | Odette의 V6 introduction PDF는 공개. 실제 평가 도구·사이트 라이선스는 별도 구매. |
| VDA 6.8 [S03, S04] | Supply Chain Process Audit. 프로젝트·공급사·조달·운송·사내 물류·고객 물류 프로세스를 감사한다. 공개 Yellow Volume에는 생산계획 입력, 자재 가용성, 병목, 운송 콘셉트, 시간창 관리, 공급사·물류서비스 관리 등이 나타난다. | 생산·물류 정보와 프로세스 요구를 정의하지만 특정 배차 알고리즘이나 안정성 정리는 제공하지 않는다. | 2024 Yellow Volume 공개 PDF는 미리보기/초기판. 최종 발행본은 VDA QMC에서 유료 구매. |
| VDA 4984 / Volkswagen EDI delivery call-off [S19, S20] | 납품 스케줄, JIT/JIS 관련 호출, 수량·일자·시간창 등 공급사와 OEM 사이의 데이터 교환. | 알고리즘이 아니라 수요·호출·시간창 정보 인터페이스. | 공개 구현 가이드가 있으나 재사용·상업적 배포 라이선스는 별도 확인 필요. |
| VDI 2512 [S05] | 여러 생산단계 사이의 JIT/JIS 공급 원칙. | 생산순서와 공급 동기화의 운영 원칙이지 queue pressure 계산법은 아니다. | VDI 지침 유료 구매. |
| VDI 5586 Blatt 2 [S06] | 공장 내부 Milk-run 시스템의 계획·dimensioning. | 회차·정차·운반량·내부 공급 설계에 참고. 도로 트럭의 공급사 간 VRP 표준은 아니다. | VDI 지침 유료 구매. |
| VDI 5587 [S07] | 생산 공급 시스템의 기본, 설계, 실무 예. | 공급시스템 설계 지침. MaxWeight 식은 not found. | VDI 지침 유료 구매. |
| VDI 3636 [S11] | 공장·물류센터의 트럭 도착·출발·야드·도크·게이트·하역 인력·장비 계획과 제어. 도착 흐름 평준화 및 도크 처리능력 활용을 다룬다. | 트럭과 도크를 공유 자원으로 취급해야 한다는 실무 근거. 경로별 Backpressure 알고리즘은 not found. | 2021년 발행, 독·영문, 유료. 공개 요약에서 범위 확인 가능. |
| VDI 4458 [S08] | 산업용 트럭의 fleet management system과 계획·모니터링·인터페이스. | 공장 내부 차량 fleet 관리 참고. 외부 도로 트럭 TMS와 구분해야 한다. | VDI 지침 유료 구매. |
| VDI 2510 [S09] | Automated Guided Vehicle Systems(AGVS) 설계·운영. 현재 공개 페이지에 draft 상태가 표시된다. | 공장 내부 AGV/AMR 시스템 지침이지 road-truck 배차 알고리즘은 아니다. | Draft/표준 상태는 구매 페이지에서 확인 필요. |
| VDI 2695 [S17] | 디젤·전동 지게차의 운영비 산정. | 고정비·운영비 범주를 생각하는 데 참고 가능하지만 도로 트럭의 임금·연료·감가상각 계수로 전용할 수 없다. | VDI 지침 유료 구매. |

### 4.2 물류 KPI와 시뮬레이션 비용

| 표준·지침 | 확인한 범위 | 우리 사례에 대한 의미 | 접근 조건 |
|---|---|---|---|
| VDI 4400 Blatt 1·2 [S14, S15] | 조달 물류·생산 물류 KPI. 공개 목차에는 planned start date 기준 availability, minimum inventory, delivery reliability, delivery date reliability, delivered quantity reliability 등의 지표가 나타난다. | OTIF 하나만 보지 말고 날짜 신뢰도·수량 신뢰도·생산 시작시점 자재 가용성을 분리 계측할 근거. | 공개 목차는 확인 가능하나 상세 공식·계산규칙은 전문 유료. |
| VDI 4490 [S16] | 입고부터 출하까지의 운영 물류 key figures. | 공장 내부 물류의 세부 KPI 체계 참고. | 전문 유료. |
| VDI 4405 Blatt 1 / VDI 4434 [S18] | 사내 물류 및 조달 물류의 activity-based costing. | truck/dock/handling 활동별 비용을 분리하는 비용 원가체계 참고. 도로 트럭의 보편 계수는 공개 자료에서 not found. | 전문 유료. |
| VDI 3633 Blatt 3 [S50] | 물류·자재흐름·생산 시뮬레이션의 실험계획과 결과평가. | seed pair, 반복횟수, 요인, 평가 지표를 사전에 정의하는 실험 설계의 참고 기준. | 전문 유료. |
| VDI 3633 Blatt 7 [S12] | 물류·생산 시뮬레이션의 비용 시뮬레이션. | 비용 항목·비용 발생 규칙을 모델에 명시하고, 모델에 포함되지 않은 비용은 결과에 반영되지 않는다는 점을 관리할 근거. | 2023년 개정판, 전문 유료. |
| VDI 3633 Blatt 13 [S13] | 물류·생산 시뮬레이션의 verification and validation 지침. 공개 페이지의 발행·초안 상태는 확인 시점에 따라 확인 필요. | 독립 데이터·검증 기준·모델 범위를 문서화하는 데 참고. | 공개 페이지에서 상태 확인, 전문 유료 또는 초안. |
| ISO 22400-2:2014 [S23] | Manufacturing Operations Management의 KPI 정의·설명·공식 구조. | 생산 운영 KPI 표준이며 자동차 공급망의 truck routing/OTIF 표준은 아니다. VDI 4400이 물류 KPI에 더 직접적이다. | ISO 전문 유료, 공개 abstract·목차 확인 가능. |
| IEC 62264-3:2016 [S22] | Manufacturing Operations Management 활동 모델과 Level 4 business planning/logistics와 Level 2 process control 사이의 활동·정보 흐름. | 생산계획·실행·재고·자원관리 시스템 간 역할과 인터페이스를 정의하는 데 유용하지만 MaxWeight 정책을 규정하지 않는다. | IEC/ISO 전문 유료. |

### 4.3 로봇·반도체·차량 관련 인접 표준

| 표준 | 실제 적용 범위 | 우리 문제와의 경계 |
|---|---|---|
| VDA 5050 v3.0 [S21] | 공장 내부 AGV/AMR과 fleet control 사이의 주문·상태·경로·구역 인터페이스. 공개 명세는 traffic management logic을 표준화하지 않고 routing, prioritization, congestion, deadlock 처리 알고리즘을 정하지 않는다. | 내부 무인운반차 인터페이스에는 참고 가능하지만 공급사 간 도로 트럭의 dispatch 알고리즘은 아니다. |
| ISO 3691-4:2023 / ISO/DIS 3691-4 [S24] | driverless industrial trucks와 그 시스템의 안전 요구사항 및 검증. 2026년 DIS는 public road 운행을 범위 밖으로 두며, self-evolving logic/AI 관련 위험을 표준의 범위에서 제외하는 문구를 포함한다. | AGV/AMR 안전 기준이다. 도로 트럭 경로 최적화나 MaxWeight를 정의하지 않는다. DIS의 AI 관련 문구를 AI 사용 금지로 해석해서는 안 된다. |
| SEMI E84 [S25] | 반도체 공정 장비와 carrier handoff의 parallel I/O 인터페이스. | 반도체 AMHS handoff 인터페이스이지 차량 배차 정책이 아니다. |
| SEMI E90 [S26] | 반도체 기판·substrate tracking. | 생산 중인 substrate의 위치·상태 추적이지 자동차 부품 truck queue가 아니다. |
| SEMI E94 [S27] | 반도체 Control Job Management. | 장비·공정 제어 job의 관리 인터페이스이지 외부 운송 경로 최적화가 아니다. |
| ASTM F45 [S28] | Driverless industrial vehicles 및 autonomous industrial vehicle의 성능·시험·안전 관련 표준화 위원회. | 위원회 범위는 확인되지만 자동차 inbound truck dispatch의 Backpressure/MaxWeight 표준은 not found. |
| SAE J1587 [S29] | Heavy-duty vehicle applications의 전자 데이터 교환. 차량·운전자·상태·운송 관련 데이터 교환에 참고. | 차량 데이터와 ETA 입력의 인접 표준이지 차량 배차 최적화 알고리즘은 아니다. |
| EU Regulation 561/2006 [S30] | EU 도로 운송의 운전·휴식시간 제한. 일반적으로 4.5시간 운전 뒤 45분 휴식, 일일 운전시간 9시간(주 2회 10시간 연장 가능), 일일 휴식 11시간 등의 규칙을 둔다. | EU 보드에만 적용 가능성을 확인해 hard constraint로 사용. 미국·일본·한국 보드에는 해당 관할 규정을 별도 적용해야 한다. |

### 4.4 KPI 표준에서 OTIF를 어떻게 다뤄야 하는가

VDI 4400의 공개 목차는 생산·조달 물류 KPI를 날짜 신뢰도와 수량 신뢰도 등으로 나누어 다룬다. 이 접근은 단일 OTIF 비율로 모든 문제를 숨기지 않도록 한다. [S14, S15]

우리 프로젝트의 OTIF는 다음과 같이 정의되어 있다.

\[
OTIF_{\mathrm{project}}
=
\frac{
\sum_w \mathbf{1}\{d_w\in[t_0,T]\land c_w\leq d_w\}
}{
\sum_w \mathbf{1}\{d_w\in[t_0,T]\}
}
\]

- \(d_w\): 작업지시 \(w\)의 due tick
- \(c_w\): 작업지시가 완전히 닫힌 tick
- \(t_0,T\): 시뮬레이션 시작·종료 tick
- \(\mathbf{1}\{\cdot\}\): 조건이 참이면 1, 아니면 0

이것은 프로젝트의 work-order completion 기준 OTIF이며, 모든 자동차 공급망에서 공통으로 쓰는 단일 표준 공식이라고 볼 수 없다. 공개된 VDA 6.8·MMOG/LE 소개 자료만으로는 OTIF의 분자·분모, 부분수량 처리, due date window, late-but-complete 처리에 대한 보편적 단일 공식이 확인되지 않았다. **공개 표준 미리보기에서 공통 OTIF 공식: not found.**

따라서 다음 지표를 함께 보고하는 것이 좋다.

- due date 내 완전 완료율(현재 프로젝트 OTIF)
- 날짜 신뢰도(납품일 또는 완료일 기준)
- 수량 신뢰도(요청수량 대비 실제 완료수량)
- planned start 시점의 material availability
- 작업지시별 지각시간과 미완료 잔량
- 라인 정지 tick 및 정지 원인
- 공급사·품목·도크별 결품 및 대기

## 5. 벤더 문서와 실제 산업 사례의 수치

### 5.1 SAP: BOM 의존 수요와 비용 기반 최적화

SAP IBP는 component coefficient와 dependent component demand를 별도 key figure로 제공한다. 또한 구성품 수요의 late delivery cost rate와 non-delivery cost rate를 설정할 수 있다. 이는 구성품 공급 지연이 하위 생산계획에 미치는 영향을 비용으로 반영할 수 있는 상용 계획 시스템의 예다. [S32]

SAP IBP의 공개 비용 정의에는 다음 항목이 포함된다. [S33]

- 재고 보유비용: 단위당·기간당
- 지각 납품비용: 단위당·기간당
- 미납품비용: 단위당
- 운송비용: 운송 단위당
- 고정 운송비용
- 생산비용과 고정 생산비용

SAP는 입력하는 비용 값이 실제 통화 금액이 아니라 최적화에서 상대적 비중을 나타내는 추상 값일 수 있다고 설명한다. 따라서 SAP의 비용 계수 숫자를 우리 시뮬레이터의 비용 단위로 그대로 복사해서는 안 된다. [S33]

SAP Transportation Management의 VSR optimizer는 차량·freight unit·경로·순서·시간을 비용과 제약으로 최적화한다. hard constraint는 반드시 지켜야 하는 조건이고, soft constraint는 위반 시 penalty를 부과하는 조건으로 취급한다. 공개 교육자료는 evolutionary local search 기반의 VSR 최적화와 route/vehicle/cost/penalty 항목을 설명한다. [S34]

**우리 사례에 적용할 점:** BOM dependent component demand는 조립 보완성을 표현하는 데이터 구조의 좋은 예다. 반면 SAP IBP의 계획 비용과 SAP TM의 차량 경로 최적화가 하나의 MaxWeight 알고리즘으로 통합되어 있다고 볼 근거는 없다. 제품 모듈·최적화 단계·데이터 인터페이스를 분리해 봐야 한다.

### 5.2 Oracle OTM: 실제 차량·도크·시간창 제약

Oracle OTM의 공개 문서는 다음과 같은 실무 기능을 보여준다. [S35–S38]

- Fleet Aware Bulk Plan과 resource schedule을 통한 차량 자원 가용성 관리
- work assignment와 차량별 작업 배정
- Location Capacity에서 dock door, 노동력 등 장소별 시간 버킷 용량 관리
- route sequencing에서 enumeration, 2-opt, 3-opt, MIP, Time Window MIP 등의 선택
- 시간창 MIP는 더 정확한 최적화가 가능하지만 정차 수가 많아지면 계산시간이 증가할 수 있음
- 일부 경로 생성·자원 배정 기능은 단계가 나뉘어 있어, 동일 자원 스케줄을 여러 bulk plan이 동시에 읽으면 중복 배정 위험이 생길 수 있음

Oracle 문서에 나타나는 정차 수에 따른 기본 알고리즘 선택의 예는 다음과 같다. 이는 Oracle 제품의 기본 설정 예이지 산업 전체의 표준 범위가 아니다. [S37]

| 정차 수 | 문서에 나타나는 기본 선택 예 | 해석 |
|---:|---|---|
| 4개 이하 | 완전 열거(enumeration) 계열 | 가능한 순서를 직접 비교할 수 있는 작은 문제 |
| 5~7개 | 3-opt 계열 | 국소 경로 개선 |
| 8개 이상 | 2-opt 계열 | 정차 수 증가에 따른 계산량 관리 |

이 수치는 우리 트럭의 최적 정차 수를 뜻하지 않는다. 단지 현업 TMS가 경로 규모에 따라 서로 다른 알고리즘과 계산시간 trade-off를 둔다는 사례다.

### 5.3 자동차·제조 현장 사례

#### 사례 A — 자동차 부품 공장의 Milk-run 개선

Amaral 등(2022), “Internal Logistics Process Improvement using PDCA: A Case Study in the Automotive Sector”, 공개 산업 사례는 자동차 부품 공장 내부 Milk-run 운영을 분석한다. 이 연구는 실제 회차 관찰과 현장 개선을 사용하며, 단순 이론적 route benchmark가 아니다. [S39]

공개 자료에서 보고된 주요 수치는 다음과 같다.

- Milk-run 한 회차에 취급하는 자재 종류가 대략 40~70개 범위
- 관찰된 실제 회차시간 평균 약 1시간 47분
- 초기 목표 회차시간은 1시간
- 작업표준 개선 후 평균 회차시간이 약 1시간 37분으로 단축
- Excel 기반 이상화 계산에서는 약 1시간 10분 수준의 회차가 가능하다고 분석
- 한 사례의 회차 구성에서 최대 점유율 약 80%, 실제 자재 관련 비중 약 68%, 폐기물·역물류 관련 비중 약 12%가 보고됨
- 개선 과정에서 약 2,856개 부품과 약 9,220유로의 절감이 보고됨

이 숫자는 단일 공장·특정 Milk-run·관찰기간에 대한 사례 결과다. 1시간 37분을 우리 도로 트럭의 이동시간으로 쓰거나, 40~70개 자재 종류를 트럭 적재수량의 표준으로 적용할 근거는 없다. transferable한 것은 “회차시간을 이동시간만으로 보지 말고 정차·상하차·대기·역물류·작업표준으로 분해한다”는 계측 방법이다. [S39]

#### 사례 B — IT-Kanban과 AI 기반 Milk-run 최적화

Menanno 등(2023), “Optimizing milk-run system and IT-based Kanban with artificial intelligence”, International Journal of Industrial Engineering and Management 계열의 공개 연구는 IT-Kanban 신호와 Milk-run 경로·배송시각을 함께 최적화한다. 알고리즘은 ACO(Ant Colony Optimization)와 GA(Genetic Algorithm)를 사용하며, MaxWeight/Backpressure를 사용하지 않는다. [S40]

공개 논문에서 보고된 결과는 다음과 같다.

- 리드타임 약 39% 감소
- 자재 취급시간 약 48% 감소
- WIP 약 22% 감소
- 작업장 자재 부족(starvation) 약 43% 감소
- 기계 포화도 약 37% 증가
- 최소 요청량 \(Q_{\min}\)을 35~55 단위 범위에서 시험하고 45 단위에서 최적 결과를 보고한 사례가 있다.

이 연구는 공장 내부의 여러 mono-product assembly line과 supermarket/IT-Kanban 구조를 대상으로 한다. 도로 트럭의 공급사 네트워크, mixed-model JIS 조립, 운전자 법정시간, 장거리 ETA 오차를 직접 검증한 것은 아니다. 저자들은 WIP와 각 경로의 운송비용 간 상관관계를 충분히 반영하지 못한 점 등을 한계로 언급한다. 따라서 개선율을 우리 비용 장부의 예상 개선율로 가져오면 안 된다. [S40]

#### 사례 C — JIT 자동차 부품 공급의 불확실 납기와 Milk-run

Baals, Emde, Jabali(2026), “Optimal Assignment of Shipments to Milk Runs for Just-in-Time Part Supply Under Uncertain Due Dates”, Transportation Science 60(4), 652–674는 자동차 부품 JIT 공급에서 shipment를 Milk-run에 배정하는 문제를 다룬다. 논문은 공급사·물류서비스 제공자·OEM 사이의 실제 운영 특성을 모델링하며, due date가 생산순서 확정 이후에 더 정확해질 수 있다는 불확실성을 다룬다. [S41]

- 첫 단계에서 Milk-run 경로·스케줄에 shipment를 배정하고, 이후 due date가 확정되거나 바뀌면 express delivery 등 recourse를 선택하는 2-stage stochastic optimization 구조다.
- 70개 computational instance에서 62개가 최적해로 해결되었다고 보고한다.
- 이 62/70은 알고리즘의 computational result이지, 실제 공장 OTIF가 88.6% 개선되었다는 뜻이 아니다.
- 저자들은 overlapping Milk-run routes가 현장에서는 아직 흔하지 않지만, 구현 가능성이 있는 운영 선택이라고 논의한다.
- 공개된 online appendix는 확인되지만, OEM의 원시 GPS·ASN·BOM·도크·라인정지 로그 전체가 공개된 것은 **not found**. [S41]

이 논문은 우리 사례와 특히 관련이 있다. 생산순서가 늦게 확정되면 현재 queue pressure만으로 계획을 고정하기 어렵고, 확정 이후의 재배정·긴급 운송을 별도 recourse로 모델링해야 하기 때문이다.

### 5.4 실무 수치의 전용 가능성

| 수치 | 출처·조건 | 우리 사례에 전용 가능한 것 | 전용하면 안 되는 것 |
|---|---|---|---|
| MMOG/LE V6 Full 176개, Basic 96개 평가 기준; F1/F2/F3 가중치와 A/B/C 점수기준 | 자동차 공급망 프로세스 성숙도 평가 [S01] | 공급망 운영 프로세스 체크리스트·중요도 분류 | 배차 정책의 성능이나 OTIF 예측치 |
| VDA 4984의 5~18일 call-off 구간 | Volkswagen EDI 구현 지침 [S19] | 확정·예측 수요 horizon을 구분하는 입력 구조 | 모든 공급사의 실제 리드타임 |
| 40~70개 자재/회차, 약 1h47→1h37 | 자동차 공장 내부 Milk-run 단일 사례 [S39] | 회차시간 분해·현장 계측 항목 | 도로 트럭의 평균 운송시간 |
| -39% lead time, -48% handling time, -22% WIP, -43% starvation | IT-Kanban + ACO/GA 단일 공장 사례 [S40] | IT-Kanban과 경로·시간 최적화를 결합하는 실험 아이디어 | 우리 보드에서 기대할 개선율 |
| 70개 중 62개 최적해 | 2-stage stochastic Milk-run 계산 실험 [S41] | due-date uncertainty와 recourse를 시험하는 방법 | 현장 서비스 수준 또는 비용 절감률 |
| 4/5~7/8+ stop 알고리즘 선택 예 | Oracle OTM 제품 기본 설정 [S37] | solver의 정차 수별 계산비용을 시험할 근거 | 산업 전체의 최적 정차 수 |
| SAP IBP의 abstract cost values | SAP 제품 문서 [S33] | 비용항목 간 상대 가중치를 분리하는 설계 | 통화·비용단위 계수의 직접 복사 |
| Backpressure pressure 계수·범용 안정성 임계치 | 공개 표준·벤더 문서에서 확인되지 않음 | 자체 실험으로 계측·보정해야 함 | 외부 표준값이 있다고 가정하는 것 |

## 6. 공개 데이터, 벤치마크, 오픈소스 구현

### 6.1 오픈소스

| 구현 | 용도 | 라이선스·접근 | assembly/shared-truck 적합성 |
|---|---|---|---|
| SNC toolbox [S46] | stochastic network control, MaxWeight/Backpressure 계열 실험 | GitHub 공개, Apache-2.0 | 학술 제어 알고리즘의 출발점. 자동차 BOM·트럭·도크 모델은 별도 구현 필요. 기존 Q133 일반 조사에서도 이미 다뤘으므로 여기서는 반복하지 않는다. |
| Google OR-Tools [S44, S45] | VRP, CVRP, VRPTW, pickup-and-delivery, capacity/time dimension | GitHub 공개, Apache-2.0 | 공유 트럭·시간창·픽업/납품 baseline을 구현하기 좋다. BOM 키트·라인 정지·JIS sequence는 별도 제약·목적함수로 추가해야 한다. |
| PyVRP [S42, S43] | CVRP, VRPTW, heterogeneous fleet, multi-depot/multi-trip, pickup/delivery 등의 차량경로 최적화 | 핵심 라이브러리 MIT. 일부 compatibility/sequencing 등 Enterprise 기능은 별도 상용 범위 | 우리 트럭 경로 baseline에 유용. BOM assembly synchronization은 기본 VRP만으로 자동 처리되지 않는다. |
| VDA 5050 public repository [S21] | AGV/AMR와 fleet control 사이의 인터페이스 명세 | 공개 repository/spec; PDF의 재사용·상업적 구현 조건은 원문 라이선스 확인 필요 | 내부 무인운반차 인터페이스에 참고. 도로 트럭 TMS가 아니며 traffic-management algorithm은 명세하지 않는다. |

### 6.2 공개 벤치마크와 데이터

| 데이터·벤치마크 | 공개 내용 | 사용 가능성 | 한계 |
|---|---|---|---|
| Solomon VRPTW benchmark [S47, S48] | 56개 문제군, 각 100개 고객 규모의 time-window VRP 데이터 | 차량용량·시간창·경로 순서 알고리즘의 비교 baseline | BOM·조립 키트·작업지시·라인 정지·도크·운전자 법규가 없다. |
| Li & Lim pickup-and-delivery benchmark [S47] | pickup-and-delivery와 time-window 제약을 갖는 공개 VRP benchmark 계열 | 공급사 픽업과 공장 납품의 pickup/delivery 제약 시험 | 조립 보완성이나 생산계획과의 연결은 별도 구현 필요. |
| Amaral et al. 2022 사례 [S39] | 자동차 공장 Milk-run 개선 수치와 공정 설명 | 회차시간·자재 취급·역물류 측정 항목 참고 | 원시 트럭 GPS/ASN/BOM 이벤트 데이터는 not found. |
| Menanno et al. 2023 사례 [S40] | IT-Kanban, ACO/GA, 생산라인 starvation·WIP 성능 결과 | 내부 물류 경로·보충 실험의 비교 근거 | 공개된 raw event trace와 우리와 동일한 비용 장부는 not found. |
| Baals et al. 2026 online appendix [S41] | 불확실 due date의 Milk-run 배정 computational experiment 부록 | 2-stage recourse 문제의 재현성 검토 | OEM의 완전한 실제 운송 데이터와 사용 라이선스는 not found. |

**공개 자동차 OEM 원시 데이터: not found.** 이번 조사에서 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg에 대해 작업지시 release/due, BOM, 품목별 재고, ASN, 트럭 GPS, 운전자 근무시간, 도크 예약, line-stop cost가 함께 제공되는 공개 데이터셋은 찾지 못했다.

따라서 Solomon/Li-Lim은 차량 경로 알고리즘만 검증하는 외부 benchmark로 쓰고, 조립·공급망 제약은 시뮬레이터 내부의 합성 hold-out instance로 추가해야 한다.

## 7. 우리 시뮬레이터에서 재현 가능한 실험

### 7.1 실험 목적

목표는 “Backpressure가 이론상 안정적인가”를 8.6일 run 하나로 증명하는 것이 아니다. 목적은 현장형 baseline에 비해 조립 키트 완성·라인 정지·OTIF·운송비용이 개선되는지, 그리고 공유 트럭·도크 제약과 BOM 보완성이 들어간 hold-out case에서도 효과가 유지되는지 확인하는 것이다.

### 7.2 비교군

| Arm | 정책 | 역할 |
|---|---|---|
| B0 | 현재 시뮬레이터의 incumbent dispatch rule | 기존 성능 기준 |
| B1 | 현장 관행 baseline: 정기 Milk-run + Kanban/pull 보충 + JIT/JIS call-off + hard truck/dock/driver constraints | 학술 정책이 실제 운영 구조보다 나은지 비교 |
| T1 | raw Backpressure/MaxWeight: 품목별 upstream/downstream queue pressure, 단 joint feasible action set은 적용 | 부품별 queue pressure만으로 충분한지 확인 |
| T2 | assembly-aware Backpressure: \(\Delta K_w\)로 완전 키트 증가량을 계산하고, 트럭·도크·운전자 제약 안에서 경로·적재를 선택 | 조립 보완성을 반영한 후보 |
| T3 | T2 + 짧은 look-ahead 또는 ledger delta 평가 | pressure score가 실제 정지·지각 비용과 일치하는지 확인 |

B1의 Milk-run 주기·경로·Kanban trigger는 VDI 2512/5586 및 VDA 4984/6.8에서 확인되는 운영 구조를 참고하되, 공개 자료에 없는 수치는 우리 보드의 실제 수요·리드타임에서 산정한다. [S03, S05, S06, S19]

### 7.3 튜닝 케이스와 홀드아웃 케이스

- **튜닝 보드:** EU-LEIPZIG에서 pressure weight, kit value, route cost weight, 재계획 시점을 조정한다.
- **홀드아웃 보드:** 예를 들어 TOYOTA-MIKAWA를 사용하되, 파라미터 튜닝·임계값 선택·정책 수정에 사용하지 않는다.
- **홀드아웃 스트레스 시나리오:** 다음을 합성해 넣는다.
  1. 한 조립 작업지시가 A/B/C 세 구성품을 동시에 요구한다.
  2. 공장에는 A가 충분하고 B/C가 부족하다.
  3. 한 대의 트럭이 공급사 A/B/C와 조립공장 배송을 공유한다.
  4. 도크 용량은 제한되어 동시에 한 대만 하역할 수 있다.
  5. JIS sequence 또는 due time이 계획 이후 변경된다.
  6. EU 보드에서는 운전자의 4.5시간 연속운전·휴식 제한에 근접한 상태를 포함한다.
- **정보 누출 방지:** 홀드아웃 보드의 결과를 보고 weight를 다시 조정하지 않는다. 홀드아웃 결과는 최종 한 번만 평가한다.

이 hold-out은 실제 Toyota 공장의 비공개 운영 데이터를 주장하는 것이 아니라, 우리 시뮬레이터의 Toyota-area 보드에 조립 보완성과 공유 자원 문제를 의도적으로 주입하는 재현 가능한 합성 시험이다.

### 7.4 매 decision epoch에 기록할 입력·출력

각 결정 시점 \(t\)마다 다음을 기록한다.

- 입력 상태: 공장·품목별 재고, 예약재고, BOM, open work orders, release/due tick, 생산순서, line state
- 입고 상태: 확정 출하, 예측 ETA, earliest/latest time window, 미도착·지연 상태
- 차량 상태: truck ID, 위치, 현재 적재량, 잔여 용량, 운전자 운전·휴식 잔여시간
- 도크 상태: 도크별 예약·점유·대기열·하역 인력
- 정책 내부값: queue pressure, kit count, \(\Delta K_w\), 각 feasible action의 점수, 제외된 action과 사유
- 선택 결과: 트럭·경로·정차순서·품목·수량·예정시각
- 결과 이벤트: 실제 도착, 하역 완료, batch start, line-stop 발생·종료, 작업지시 완료

### 7.5 평가 지표와 비교식

seed pair \(s\)마다 baseline과 후보 정책의 차이를 계산한다.

\[
\Delta J_s=J_s^{\mathrm{candidate}}-J_s^{\mathrm{baseline}}
\]

\[
\Delta OTIF_s=
OTIF_s^{\mathrm{candidate}}-OTIF_s^{\mathrm{baseline}}
\]

여기서 총비용 \(J\)는 최소한 다음 항목을 분리해 보고한다.

\[
J =
C_{\mathrm{stop}}
+
C_{\mathrm{late}}
+
C_{\mathrm{truck}}
+
C_{\mathrm{inventory}}
+
C_{\mathrm{other}}
\]

- \(C_{\mathrm{stop}}\): 자재 부족으로 batch start가 불가능한 tick의 line-stoppage 비용
- \(C_{\mathrm{late}}\): 작업지시 지각 비용
- \(C_{\mathrm{truck}}\): 운전자·차량·연료·감가상각·거리·시간·통행료 등 운송비용
- \(C_{\mathrm{inventory}}\): 품목·공장별 재고 보유비용
- \(C_{\mathrm{other}}\): 도크·긴급운송·숙박 등 추가 비용

SAP IBP가 공개적으로 구분하는 late delivery cost per unit per day와 non-delivery cost per unit을 참고하면, 미완료 작업지시의 terminal cost를 별도 처리하는 편이 자연스럽다. 현재 프로젝트의 tardiness가 order close 시점에 한 번만 부과되는 구조라면, run 종료 시점까지 닫히지 않은 작업지시의 잔여 지각·미납품 손실을 0으로 두지 않도록 terminal penalty 또는 잔여 지각량을 추가 보고해야 한다. [S33]

30초 tick을 사용하므로 하루는 \(86{,}400/30=2{,}880\) tick이다. SAP IBP의 per-unit-per-day 계수를 우리 tick 단위로 환산할 경우 단위 변환을 명시해야 한다. 예를 들어 일 단위 지각률 \(c_{\mathrm{day}}\)를 단순 선형으로 tick 단위에 옮기면 \(c_{\mathrm{tick}}=c_{\mathrm{day}}/2{,}880\)이지만, 실제 비용률의 시간 선형성은 자체 비용정책으로 확인해야 한다. [S33]

총비용·OTIF 외에 다음을 반드시 별도 보고한다.

- line-stop ticks 및 원인별 정지시간
- 완전 키트 확보량과 batch start 가능량
- 작업지시별 lateness 및 run 종료 시 미완료 잔량
- truck utilization, empty km, 운송 회차 수
- 도크 대기시간·점유율·동시 용량 위반
- 운전자 법규 위반 수
- 부품별 재고 과잉·결품·입고예정 신뢰도
- queue/backlog의 장기 drift

### 7.6 결과가 나오면 방법을 기각해야 하는 조건

다음 중 하나라도 발생하면 해당 Backpressure 변형은 채택하지 않는다.

1. **키트 무효:** T1/T2가 개별 부품 이동량은 늘리지만 완전 키트 수와 batch start를 늘리지 못하고, line-stop ticks도 줄이지 못한다.
2. **공유 자원 위반:** 트럭 중복 배정, 적재량 초과, 도크 용량 초과, 운전자 법정시간 위반이 발생한다.
3. **현장 baseline 대비 무효:** T2가 B1(Milk-run + Kanban + JIT/JIS + hard constraints) 대비 사전 등록한 비용 개선 기준과 OTIF margin을 만족하지 못한다.
4. **비용-서비스 trade-off 악화:** OTIF가 올라가더라도 총비용이 허용 범위를 넘거나, 총비용이 줄더라도 OTIF가 사전 등록한 margin보다 나빠진다.
5. **홀드아웃 실패:** 튜닝 보드에서만 성능이 좋고, 미사용 보드·미사용 seed·3-component kit 시나리오에서 개선이 사라진다.
6. **장기 queue drift:** 충분한 공급능력이 있는 subcritical load에서도 queue/backlog가 지속적으로 증가한다.
7. **예측 의존성 과다:** 확정 정보만 사용하면 성능이 사라지고, 미래 sequence/ETA를 사실상 미리 아는 정보 누출에 의존한다.

기존 프로젝트의 사전 등록된 상대 비용 한계, OTIF margin, 법규 위반 금지, 신규 blocked work order 금지 기준을 그대로 적용한다. 그 기준의 정확한 수치가 이 보고서에서 확인되지 않으므로 새 임계값을 임의로 만들지 않는다.

### 7.7 유한 기간과 안정성 시험 분리

8.6일 run은 실제 운영 기간의 비용·OTIF 비교에는 유용하지만, queue stability를 증명하기에는 짧을 수 있다. 안정성 검증은 별도 장기 실험으로 분리하고, 공급 부하를 여러 수준으로 변화시켜 queue/backlog가 bounded한지 확인한다. 실험설계·비용 시뮬레이션·검증 문서화는 VDI 3633 계열 지침을 참고할 수 있다. [S12, S13, S50]

## 8. 최종 판단

### 8.1 무엇이 실제 현장 관행인가

- 자동차 공급망의 수요 신호는 JIT/JIS call-off와 Kanban/pull이 중심이다.
- 공급사 집하·공장 내부 공급은 정기 Milk-run과 경로·회차·적재량 계획을 사용한다.
- 생산계획과 운송계획은 BOM, 자재 가용성, 생산순서, due date, 차량·도크·운전자 가용성을 별도 데이터로 관리한다.
- 상용 TMS/APS는 hard/soft constraints와 비용 기반 최적화, local search·2-opt/3-opt·MIP 등을 사용한다.
- 공개 표준·벤더 문서에서 MaxWeight/Backpressure를 자동차 인바운드 배차의 표준 구현으로 확인하지 못했다.

### 8.2 우리 사례에 대한 권고

1. **Backpressure를 바로 도입하지 말고, pressure의 단위를 먼저 정의한다.** 개별 부품 queue 차이인지, 완전 키트 추가 수인지, 라인 정지·지각 손실의 한계가치인지 분명히 구분한다.
2. **조립 보완성을 우선 반영한다.** 작업지시별 BOM을 이용해 후보 운송계획이 추가로 몇 개의 완전 키트를 만드는지 계산한다.
3. **트럭·도크·운전자를 joint feasible action set으로 묶는다.** 독립된 lane별 pressure 최대화는 공유 서버를 중복 배정할 수 있다.
4. **현장 baseline을 둔다.** 현재 dispatcher만 비교하지 말고, Milk-run + Kanban + JIT/JIS + 시간창·용량·법규 제약을 갖춘 운영 baseline을 추가한다.
5. **비용을 항목별로 유지한다.** SAP IBP/TM과 VDI의 비용 구조를 참고하되, 실제 계수는 우리 데이터에서 추정한다. 특히 미완료 작업지시의 terminal cost를 별도 처리한다.
6. **유한 기간 성능과 장기 안정성을 별도 평가한다.** 8.6일 run의 비용·OTIF 결과만으로 안정성을 주장하지 않는다.

결론적으로 현장 실무 관점에서 Backpressure/MaxWeight는 기존 JIT/JIS·Kanban·Milk-run·TMS를 대체하는 산업 표준이 아니다. 조립 키트 완성량을 반영하는 online priority layer로 제한하고, 실제 실행은 shared truck/dock/driver feasibility를 만족하는 경로·자원 최적화에 맡기는 편이 근거에 맞는다.

## 9. 참고문헌·표준·제품 문서

아래 URL은 이 보고서에서 사용한 원문 또는 공식 제품·표준 소개 페이지다. 표준 전문이 유료인 경우에는 공개된 범위만 인용했다.

### 자동차 공급망·프로세스 감사·호출

- [S01] Odette, MMOG/LE V6 Introduction and Assessment Instructions, PDF.  
  https://www.odette.org/mmognp/mmog_introduction_v6.pdf
- [S02] Odette, MMOG/LE.  
  https://www.odette.org/mmog-le
- [S03] VDA QMC, VDA 6.8 Potential Analysis Yellow Volume, 2024, PDF.  
  https://www.vda-qmc.de/wp-content/uploads/2024/05/VDA-6.8-Potential-Analysis-Yellow-Volume.pdf
- [S04] VDA, VDA 6.8 Supply Chain Process Audit publication announcement, 2024.  
  https://www.vda.de/en/press/press-releases/2024/241206_PM_QMC_Volume_6_8
- [S19] Volkswagen Group Supply, VDA 4984 Delivery Call-Off / Global DELFOR implementation guideline, PDF.  
  https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/delivery_call_offs/_vda_4984___global_delfor/VDA4984_Lieferabruf_VWGroup_EN.pdf
- [S20] Volkswagen Group Supply, Electronic Data Interchange supplier information.  
  https://www.vwgroupsupply.com/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_30.html

### VDI 물류·차량·KPI·시뮬레이션 지침

- [S05] VDI 2512, Principle rules for just-in-time/just-in-sequence supplies of different production levels.  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-2512-principle-rules-for-just-in-timejust-in-sequence-supplies-of-different-production-levels
- [S06] VDI 5586 Blatt 2, In-plant milk-run systems — Planning and dimensioning.  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-5586-blatt-2-in-plant-milk-run-systems-planning-and-dimensioning
- [S07] VDI 5587, Production supply systems — Basics, design and practical examples.  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-5587-production-supply-systems-basics-design-and-practical-examples
- [S08] VDI 4458, Fleet management systems for industrial trucks.  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-4458-fleet-management-systems-for-industrial-trucks
- [S09] VDI 2510, Automated guided vehicle systems (AGVS).  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-2510-automated-guided-vehicle-systems-agvs-1
- [S11] VDI 3636, Planning and control systems for disposal and control of truck delivery processes — Yard management.  
  https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3636-planning-and-control-systems-for-disposal-and-control-of-truck-delivery-processes-yard-management
- [S12] VDI 3633 Blatt 7, Simulation of systems in material handling, logistics and production — Simulation of costs.  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-7-simulation-of-systems-in-material-handling-logistics-and-production-simulation-of-costs
- [S13] VDI 3633 Blatt 13, Simulation of systems in material handling, logistics and production — Verification and validation.  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-material-handling-logistics-and-production-verification-and-validation
- [S14] VDI 4400 Blatt 1, Logistic indicators for procurement.  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-4400-blatt-1-logistic-indicators-for-procurement
- [S15] VDI 4400 Blatt 2, Logistic indicators for production.  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-4400-blatt-2-logistic-indicators-for-production
- [S16] VDI 4490, Operational logistics key figures from goods receiving to dispatch.  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-4490-operational-logistics-key-figures-from-goods-receiving-to-dispatch
- [S17] VDI 2695, Determination of operating costs for diesel and electric fork-lift trucks.  
  https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-2695-ermittlung-der-betriebskosten-fuer-diesel-und-elektro-gabelstapler
- [S18] VDI 4405 Blatt 1, Activity-based cost analysis in internal logistics; VDI 4434, Activity based costing in procurement logistics.  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-4405-blatt-1-activity-based-cost-analysis-in-internal-logistics  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-4434-activity-based-costing-in-procurement-logistics
- [S50] VDI 3633 Blatt 3, Simulation of systems in material handling, logistics and production — Planning and evaluation of experiments.  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-of-systems-in-material-handling-logistics-and-production-planning-and-evaluation-of-experiments

### VDA 5050·ISO·IEC·SEMI·ASTM·SAE·법규

- [S21] VDA 5050, public specification repository and V3.0.0 specification PDF.  
  https://github.com/VDA5050/VDA5050  
  https://github.com/VDA5050/VDA5050/blob/main/VDA5050-V3.0.0-2025-03.pdf
- [S22] IEC 62264-3:2016, Enterprise-control system integration — Part 3: Activity models of manufacturing operations management.  
  https://www.iso.org/standard/67480.html
- [S23] ISO 22400-2:2014, Manufacturing operations management — Key performance indicators — Part 2: Definitions and descriptions.  
  https://www.iso.org/standard/54497.html
- [S24] ISO 3691-4:2023, Industrial trucks — Safety requirements and verification — Part 4: Driverless industrial trucks and their systems; ISO/DIS 3691-4 under development.  
  https://www.iso.org/standard/83545.html  
  https://committee.iso.org/standard/88615.html
- [S25] SEMI E84, Specification for Enhanced Carrier Handoff Parallel I/O Interface.  
  https://store-us.semi.org/products/e08400-semi-e84-specification-for-enhanced-carrier-handoff-parallel-i-o-interface
- [S26] SEMI E90, Specification for Substrate Tracking.  
  https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking
- [S27] SEMI E94, Specification for Control Job Management.  
  https://store-us.semi.org/products/e09400-semi-e94-specification-for-control-job-management
- [S28] ASTM Committee F45, Driverless Industrial Vehicles.  
  https://www.astm.org/get-involved/technical-committees/committee-f45
- [S29] SAE J1587_201301, Electronic Data Interchange Between Microcomputer Systems in Heavy-Duty Vehicle Applications.  
  https://www.sae.org/standards/content/j1587_201301/
- [S30] Regulation (EC) No 561/2006 on the harmonisation of certain social legislation relating to road transport.  
  https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng

### Toyota·SAP·Oracle 제품 문서

- [S31] Toyota, Toyota Production System — Just-in-Time and Jidoka.  
  https://global.toyota/en/company/vision-and-philosophy/production-system/
- [S32] SAP Integrated Business Planning, Key Figures for Component and Dependent Component Demand.  
  https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c33a6be8a67c4efbb9f8f25664c6a51b/28369155bb43292de10000000a44147b.html
- [S33] SAP Integrated Business Planning, Cost Rules and Cost Key Figures.  
  https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING
- [S34] SAP Learning, Vehicle Scheduling and Routing Optimizer (VSR) in SAP Transportation Management.  
  https://learning.sap.com/
- [S35] Oracle Transportation Management, Fleet Aware Bulk Plan.  
  https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/fleet_aware_bulk_plan.htm
- [S36] Oracle Transportation Management, Resource Scheduler and Work Assignments.  
  https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/resource_scheduler.htm
- [S37] Oracle Transportation Management, Multi-stop Route Sequencing Algorithms.  
  https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/multi_stop_route_sequencing.htm
- [S38] Oracle Transportation Management, Location Capacity.  
  https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/location_capacity.htm

### 산업 사례·학술 논문

- [S39] Amaral et al. (2022), “Internal Logistics Process Improvement using PDCA: A Case Study in the Automotive Sector.”  
  https://doi.org/10.2478/bsrj-2022-0027
- [S40] Menanno et al. (2023), “Optimizing milk-run system and IT-based Kanban with artificial intelligence.”  
  https://doi.org/10.1080/21693277.2023.2179123
- [S41] Baals, Emde and Jabali (2026), “Optimal Assignment of Shipments to Milk Runs for Just-in-Time Part Supply Under Uncertain Due Dates,” Transportation Science, 60(4), 652–674.  
  https://doi.org/10.1287/trsc.2025.1047
- [S49] Huang and Neely (2011), “Utility Optimal Scheduling in Processing Networks,” Performance Evaluation, 68(11), 1002–1021.  
  https://doi.org/10.1016/j.peva.2011.07.009

### 오픈소스·벤치마크

- [S42] PyVRP, source code and MIT license.  
  https://github.com/PyVRP/PyVRP
- [S43] Wouda et al. (2024), “PyVRP: a high-performance VRP solver package,” INFORMS Journal on Computing.  
  https://doi.org/10.1287/ijoc.2023.0055
- [S44] Google OR-Tools, Vehicle Routing with Time Windows documentation.  
  https://developers.google.com/optimization/routing/vrptw
- [S45] Google OR-Tools source code and Apache-2.0 license.  
  https://github.com/google/or-tools
- [S46] Stochastic Network Control toolbox (SNC), source code and Apache-2.0 license.  
  https://github.com/stochasticnetworkcontrol/snc
- [S47] SINTEF, Solomon and Li & Lim VRPTW benchmark instances.  
  https://www.sintef.no/projectweb/top/vrptw/
- [S48] Solomon (1987), “Algorithms for the Vehicle Routing and Scheduling Problems with Time Window Constraints,” Operations Research, 35(2), 254–265.  
  https://doi.org/10.1287/opre.35.2.254

### 내부 선행 조사

- [P1] Q133 general survey already read for this report.  
  https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q133/webgpt.md

## 10. 우리 사례에서 이 관점이 바꾸는 것 → 근거

| 우리 사례에 대한 권고 | 이 관점에서 바뀌는 설계 | 근거 |
|---|---|---|
| 부품별 queue pressure를 그대로 배차 우선순위로 쓰지 않는다 | 작업지시별 BOM으로 후보 배송이 추가로 만드는 완전 키트 수 \(\Delta K_w\)를 계산한다 | Toyota TPS [S31], SAP IBP component-dependent demand [S32], Huang & Neely 2011 [S49] |
| 트럭을 독립 링크가 아닌 shared server로 모델링한다 | 트럭·운전자·적재량·경로·도크·시간창을 하나의 feasible action set에 넣는다 | VDI 3636 [S11], VDI 4458 [S08], SAP VSR [S34], Oracle OTM [S35–S38] |
| 현장형 baseline을 추가한다 | Milk-run + Kanban/pull + JIT/JIS call-off + hard constraints를 B1로 두고 incumbent와 함께 비교한다 | VDI 2512 [S05], VDI 5586 [S06], VDA 4984 [S19], VDA 6.8 [S03] |
| 비용과 서비스 지표를 분해한다 | line-stop, late, non-delivery, truck, inventory, dock wait를 따로 계측하고 날짜·수량 신뢰도와 OTIF를 분리한다 | SAP IBP [S32, S33], VDI 4400 [S14, S15], VDI 4490 [S16] |
| 도크를 별도 자원으로 둔다 | 도착한 트럭이 즉시 납품 완료되는 것으로 처리하지 않고 gate/dock/labor capacity와 queue를 계산한다 | VDI 3636 [S11], Oracle Location Capacity [S38] |
| 안정성 주장과 유한기간 성능을 분리한다 | 8.6일 run은 cost/OTIF 성능평가로 쓰고, 별도 장기 subcritical-load 실험에서 queue drift를 확인한다 | VDI 3633 실험·비용 지침 [S12, S50], MaxWeight 이론 [S49] |
| 알고리즘을 채택하기 전에 홀드아웃을 둔다 | EU-LEIPZIG에서 조정하고 다른 보드의 3-component kit + 1 truck + 1 dock 시나리오에서 검증한다 | Baals et al. 2026 [S41], Solomon VRPTW benchmark [S47, S48], OR-Tools/PyVRP [S42–S45] |
