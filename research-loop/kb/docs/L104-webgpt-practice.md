---
id: L104-webgpt-practice
question_id: L104
domain: dispatch-loading
source: webgpt-practice
title: 드롭 트레일러 교환에서 견인차와 트레일러 수의 균형
origin: platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md — 교환 거점·미리 적재 조건이 실제판에 없음
---
# L104 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

## 현장 실무 · 표준 · 벤더 관점 보고서

### 조사 질문

지역 제조 물류 시뮬레이터에서 트랙터(tractor), 트레일러(trailer), 화물(load)을 독립 객체로 표현할 때, 트레일러 풀의 크기를 트랙터 대수와 별도로 결정해야 한다는 실무 근거는 무엇인가? 특히 사전 적재(preloading), 트레일러 체류(dwell), 거점별 수급 불균형, 교환(hook/unhook) 시점을 반영하고, 공개된 검증 자료와 재현 가능한 비교 방법을 제시한다.

## 1. 결론 요약

**판정: 트레일러 풀은 트랙터 차량대수와 별도 의사결정 변수로 두는 것이 타당하다. 다만 업계 평균 trailer-to-tractor ratio를 그대로 목표값으로 사용해서는 안 된다.**

근거는 다섯 가지다.

1. **자동차 공급망의 실제 데이터 교환에서도 운송수단과 트레일러를 구별한다.** Volkswagen Group의 VDA 4987 T2 구현 지침은 운송수단을 TDT 세그먼트로, 별도 무동력 운송장비인 트레일러를 EQD 세그먼트로 식별한다. 화물의 운송 지시·중량·적재 단위는 다시 별도 필드로 표현한다. 따라서 tractor, trailer, freight를 한 개의 vehicle 객체로 합치는 것은 실제 EDI 데이터 모델과 맞지 않는다. [S02]

2. **트레일러의 체류시간과 트랙터의 작업시간은 다르다.** TMC의 북미 트레일러 임대·리스 회사 조사에서는 트레일러가 트랙터에 연결되지 않은 채 며칠·몇 주, 경우에 따라 몇 달 동안 머물 수 있고, 사업장 내 임시 저장용으로도 사용된다고 설명한다. 적재·하역 대기와 사전 적재가 트랙터와 트레일러의 점유시간을 분리한다. [S01]

3. **업계에서 관찰되는 비율의 범위가 넓다.** ATRI 2022 보고서의 운송업체 응답 평균은 트랙터 1대당 트레일러 2.82대다. NACFE는 일반적인 산업 평균이 2~4대 사이에 보고되지만 개별 차량 운영은 1.5~9대까지 차이가 난다고 기록했다. 반면 2026년 불가리아 물류회사 사례는 보고된 차량 수를 단순 나누면 트랙터 800대 이상, 트레일러 650대, 약 0.81대/트랙터다. 이 수치들은 운영 형태와 자산 범위가 다르므로 하나의 목표 비율로 합칠 수 없다. [S03][S04][S05]

4. **실제 운영기관은 트레일러 유휴와 재배치를 별도로 관리한다.** USPS OIG는 2019년 1월부터 2020년 3월까지 임차 트레일러 7,746대 중 평균 1,005대(13.0%)가 한 달 내내 사용되지 않았다고 보고했다. 같은 보고서는 USPS가 최적 트레일러 대수를 산정한 분석을 수행하지 않았다고 명시했다. 즉 별도 자산으로 관리하는 것만으로 최적 풀 크기가 자동으로 정해지는 것은 아니다. [S06]

5. **공개 원시 검증 데이터에는 큰 공백이 있다.** 트랙터와 트레일러의 ID, GPS, 연결·분리 시각, 거점 체류, 화물 상태가 모두 독립 이벤트로 기록된 완전 공개 데이터셋은 이번 조사에서 **not found**다. DT-CARGO는 공개 트럭 주행 데이터지만 실제 트레일러 ID나 연결·분리 이벤트는 제공하지 않는다. USPS YMS 매뉴얼과 벤더 문서는 데이터 구조와 보고서 종류를 보여 주지만 원시 고객 이벤트 로그를 공개하지 않는다. [S07][S08][S09][S10]

따라서 권장 모델은 다음과 같다.

- \(N_P\): 트랙터 수
- \(N_T\): 서비스 가능한 트레일러 풀 수
- \(N_L\): 화물·운송 주문 수

\(N_P\)와 \(N_T\)를 별도 변수로 최적화하고, \(N_T/N_P\)는 결과를 요약하는 지표로만 사용한다. 트레일러는 사전 적재 시작부터 하역 완료 후 다시 사용 가능한 시점까지 점유되며, 트랙터는 연결·운행·분리 후 다시 운행 가능한 시점까지만 점유된다. [S01][S02][S03][S06]

### 근거 수준 표기

- **확립된 사실**: 표준·공식 감사·공개 시스템 문서가 명시하는 내용.
- **현장 관행**: 운송업체·리스업체·물류 사업자의 보고서나 사례에서 관찰되는 방식.
- **제한적/논쟁적 근거**: 단일 회사, 공급업체 작성 사례, 불완전한 표본, 원시 데이터 미공개 또는 분모가 불명확한 수치.
- **본 보고서의 제안**: 위 근거를 시뮬레이터에 적용하기 위한 설계식과 검증 절차. 표준이 직접 규정하는 공식과 구별한다.

## 2. 범위와 가정

### 2.1 용어와 관측 단위

| 객체 | 정의 | 기본 관측 단위 | 독립적으로 유지할 상태 |
|---|---|---|---|
| 트랙터 \(p\) | 동력을 제공하고 운전자가 운행하는 차량 | tractor-hour, tractor-tick, 운행 구간 | 위치, 운전자 가용성, 운행·휴식 상태, 연결된 trailer ID |
| 트레일러 \(r\) | 별도 동력 없이 트랙터에 연결되거나 야드에 독립적으로 놓이는 운송장비 | trailer-hour, trailer-day, trailer event | 위치, 유형, 적재 상태, 연결된 tractor ID, 정비 상태, 가용 시각 |
| 화물 \(l\) | 운송 주문 또는 적재 단위의 집합 | load, shipment, handling unit | 중량, 부피, 치수, 납기, 출발지·도착지, 정차 순서, 적재·하역 상태 |
| 정차 \(s\) | 픽업·배송·환적·야드 교환이 일어나는 지점 | stop event | 도착·서비스 시작·종료·출발 시각, 창고·도크·야드 상태 |
| 트레일러 이동 \(m\) | 한 트레일러가 특정 운송 작업에 배정되어 다시 사용 가능해질 때까지의 한 주기 | trailer move / trailer cycle | 배정·사전 적재·연결·분리·하역·반납 시각 |

본 보고서에서는 **한 번의 trailer move**를 트레일러가 화물 운송 작업에 처음 예약되거나 사전 적재를 시작한 시각부터, 운송을 마치고 하역·검사까지 끝나 다시 사용 가능한 시각까지로 정의한다. 한 번의 다중 정차 운송은 같은 화물 작업이면 하나의 move로 센다. 운송 중 트랙터가 바뀌어도 트레일러와 화물 작업이 이어지면 같은 move다. 하역 후 다음 작업에 새로 배정되면 새 move다. 빈 트레일러 재배치는 별도 empty move로 기록한다. 이 정의는 본 보고서의 재현 실험을 위한 운영 정의다.

### 2.2 의사결정량

의사결정은 “트랙터 1대당 트레일러 몇 대인가?”가 아니라 다음과 같이 정의한다.

\[
N_T^* =
\min \{N_T:\ \text{서비스·물리·시간 제약을 만족하고 총비용이 최소}\}
\]

트랙터 수는 별도 문제다.

\[
N_P^* =
\min \{N_P:\ \text{운전자 규정·운행시간·트랙터 호환성·납기 제약을 만족}\}
\]

트레일러 유형과 위치가 다르면 하나의 총량만으로는 충분하지 않다. 실제 의사결정은 다음처럼 나눠야 한다.

\[
N_{T,k,i}
\]

- \(k\): 트레일러 유형 또는 호환성 클래스
- \(i\): 허브·공장·공급사·야드 등 위치
- \(N_{T,k,i}\): 위치 \(i\)에서 유형 \(k\)로 사용 가능한 풀 크기

예를 들어 냉장 트레일러, 일반 커튼사이더, 박스형, 평판형, 특수 랙 운송 트레일러는 서로 완전히 대체할 수 없다. 트랙터와 트레일러의 연결 장치도 규격·승인·차량 구성에 맞아야 한다. UN Regulation No. 55는 차량 간 기계식 연결장치와 구성품의 승인·호환성을 다루지만, 트레일러 풀의 적정 대수나 트랙터 대비 비율은 정하지 않는다. [S11]

### 2.3 의사결정 시점에 알 수 있는 정보

**실제 관측 또는 계획 데이터로 알 수 있는 항목**

- 트랙터 ID, 트레일러 ID, 화물 ID, 운전자 ID
- 각 자산의 마지막 확인 위치와 시각, 연결·분리 상태
- 트레일러 유형, 치수, 자체중량, 최대 적재량, 축 구성, 정비·검사 상태
- 트랙터의 연결장치·제동·전기 인터페이스와 허용 견인 조건
- 화물의 수량, 중량, 부피, 포장·적재 단위, 픽업·배송 위치, 납기, 정차 순서
- 도크 예약, 픽업 준비 시각, 사전 적재 완료 예정 시각
- 실제 과거의 사전 적재시간, 연결·분리시간, 하역시간, 거점 체류시간, 빈 트레일러 재배치시간
- 이미 예약된 운송 작업과 현재 야드의 empty / loading / loaded-ready / unloading / maintenance 수량

Volkswagen Group의 VDA 4987 T2는 운송수단 식별, 트레일러 식별, 운송 이동 유형, 화물 중량과 적재 단위를 별도로 표현한다. TDT는 운송수단 식별을, EQD는 트레일러·스왑바디 등 추가 무동력 운송장비 식별을 나타낸다. TMD에는 FTL과 적재·하역 중 밀크런 유형이 구분되어 있다. [S02]

**예측으로만 알 수 있는 항목**

- 향후 도크 대기시간
- 예정된 사전 적재의 실제 완료 시각
- 미래 교통·기상 지연
- 고객이 트레일러를 하역 후 얼마나 오래 야드에 둘지
- 다음 작업의 화물 유형과 트레일러 호환성 변화
- 정비·고장으로 인한 갑작스러운 가용 대수 감소

이 항목은 단일 확정값보다 위치·시간대·트레일러 유형별 분포로 관리한다. 실제 현장 보고서도 트레일러가 며칠·몇 주·몇 달 동안 연결되지 않은 채 있을 수 있다고 지적한다. [S01]

**결정 시점의 정보 누수 방지**

이벤트의 실제 발생 시각과 시스템이 그 이벤트를 수신한 시각을 분리한다. GS1 EPCIS 2.0은 eventTime과 recordTime을 구분한다. 시뮬레이터가 시각 \(t\)에 결정을 내릴 때는 recordTime이 \(t\) 이하인 정보만 사용한다. 나중에 들어온 GPS·야드 이벤트를 과거 시점의 의사결정 입력으로 소급 적용하면 안 된다. [S10]

## 3. 실제 표준·지침과 현장 방법

### 3.1 표준은 풀 크기보다 식별·호환성·적재 안전을 규정한다

| 표준·지침 | 실제 범위 | 트레일러 풀 모델에 주는 의미 | 풀 크기 비율 규정 여부 |
|---|---|---|---|
| VDA 4987 T2 Global DESADV | 자동차 공급망의 출하·운송 데이터 교환 | 트랙터/운송수단, 트레일러, 화물·적재 단위를 분리 식별 | **not found** |
| VDA 5007 | 자동차 산업의 재사용 포장용기 관리·풀 계획 | 회전재고, 회전일수, 배송 빈도, 예비재고, 수리·세척·손실을 고려 | 도로 트레일러에 직접 적용되는 비율은 **not found** |
| GS1 EPCIS 2.0 | 공급망 이벤트의 기록·교환 | 자산의 무엇·언제·어디서·왜·어떻게를 이벤트로 보존하고 연결·분리 관계 표현 | **not found** |
| VDI 2700 Blatt 4 | 도로차량 적재·하중 분배 계획 | 적재 위치와 축 하중·조향축/구동축 하중 조건을 검증 | **not found** |
| EU Directive 2014/47/EU Annex III | 도로 운송 적재물 고정 상태 검사 | 제동·가속 시 적재물 고정 요구조건을 검증 | **not found** |
| UN Regulation No. 55 | 차량 간 기계식 연결장치와 구성품 승인 | 트랙터-트레일러 호환성 클래스와 승인 조건을 확인 | **not found** |
| ASTM / SAE / SEMI | 이번 조사 범위에서 trailer-pool sizing을 직접 규정하는 표준 | 특정 표준의 풀 비율·trailer-days/move 기준은 **not found** | **not found** |

**VDA 4987 T2의 직접적인 중요성**

Volkswagen Group의 2022년 11월 28일 인쇄본은 다음을 명시한다.

- TDT의 8213은 운송수단 식별정보다. 수단에 따라 트럭·캐리지의 등록번호 등을 전달한다.
- 트레일러, 굴절식 트레일러 또는 추가 운송장비의 식별은 EQD 세그먼트에 둔다.
- EQD의 장비 유형 코드에는 TE(Trailer)가 포함된다.
- EQD 8260은 사용된 장비의 식별번호를 전달한다.
- EQD는 자체 추진력이 없는 추가 운송장비가 사용될 때 전송한다.
- TMD는 FTL과 적재·하역 중 밀크런 등 운송 이동 유형을 구분한다.
- 출하 중량과 순중량, 적재 단위 정보는 별도 MEA·CPS·PAC·GIN 구조로 전달한다. [S02]

이는 단순한 모델링 선호가 아니라 실제 자동차 공급망 메시지 구조와 정합적인 설계다. 권장 내부 데이터 구조는 다음과 같다.

\[
\text{Shipment} \rightarrow \text{Load} \rightarrow \text{HandlingUnit}
\]

\[
\text{TransportTask} \rightarrow \text{TractorID} + \text{TrailerID}
\]

단, TDT와 EQD는 출하 메시지의 식별 필드다. 모든 연결·분리 시각을 기록하는 이벤트 로그 자체를 대신하지는 않는다. [S02]

**VDA 5007의 풀 계획식은 유용하지만 적용 범위를 구별해야 한다.**

VDA 5007은 도로 트레일러가 아니라 자동차 산업의 재사용 포장용기 풀을 다룬다. 이 지침은 풀 계획 시 생산 프로그램, 제품, 회전일수 내 생산 단위, 제품 배송 빈도, 평균 회전시간, 운송 개념, 예비재고, 현재 재고, 회수 빈도, 용기당 충전량, 세척·수리·손실을 고려하도록 한다. 단순 회전재고의 개략 계산식은 다음과 같다. [S12]

\[
N_{\text{pack}} \approx
\frac{Q_{\text{pack/day}}}{F_{\text{per pack}}}
\times \tau_{\text{cycle}}
\]

- \(Q_{\text{pack/day}}\): 하루에 필요한 포장 단위 수량 [pack/day]
- \(F_{\text{per pack}}\): 포장용기 1개당 적재 수량 [unit/pack]
- \(\tau_{\text{cycle}}\): 회전시간 [day]
- \(N_{\text{pack}}\): 필요한 포장용기 회전재고 [pack]

트레일러에 적용하면 다음과 같은 **유사 모델**을 만들 수 있다. 이는 VDA가 도로 트레일러에 직접 규정한 공식이 아니라, 포장용기 풀의 회전재고 개념을 트레일러에 옮긴 파생식이다.

\[
\bar N_T \approx
\lambda_m \times \tau_T + N_{\text{reserve}} + N_{\text{unavailable}}
\]

- \(\lambda_m\): 하루 트레일러 이동 시작 수 [move/day]
- \(\tau_T\): 트레일러가 사전 적재 시작부터 하역·검사 후 재사용 가능해질 때까지의 평균 점유시간 [day]
- \(N_{\text{reserve}}\): 서비스 수준을 위한 예비 트레일러 [trailer]
- \(N_{\text{unavailable}}\): 정비·손상·검사 등으로 사용 불가능한 트레일러 [trailer]
- \(\bar N_T\): 평균적인 풀 수요 [trailer]

이 식은 평균 회전량의 초기 추정에만 사용한다. 피크 시간, 위치별 불균형, 서로 다른 트레일러 유형, 예약된 사전 적재, 교환 지연은 평균식 하나로 해결되지 않는다. VDA 5007 자체도 손실·파손·수리·세척이 회전시간과 비가용 재고를 증가시킨다고 명시한다. [S12]

### 3.2 사전 적재와 체류시간을 반영하는 이벤트 모델

트레일러의 상태는 다음처럼 나누는 것이 실무적으로 유용하다.

| 트레일러 상태 | 풀에서 의미하는 것 | 트랙터 시간에 포함되는가? |
|---|---|---|
| EMPTY_AVAILABLE | 빈 상태로 즉시 배정 가능 | 아니오 |
| PRELOADING | 화물을 적재 중 | 보통 아니오 |
| LOADED_READY | 적재 완료, 트랙터 연결 대기 | 아니오 |
| COUPLED / IN_TRANSIT | 트랙터와 연결되어 운행 중 | 예 |
| DROPPED / UNLOADING | 목적지 야드에서 분리되어 하역 중 | 아니오 |
| EMPTY_INSPECTION | 하역 후 검사·정리 중 | 아니오 |
| MAINTENANCE | 수리·검사로 비가용 | 아니오 |
| STORAGE_ONLY | 운송보다 임시 저장 목적으로 사용 | 아니오 |

**사전 적재**

트레일러는 트랙터가 도착하기 전에 적재를 시작할 수 있다. 따라서 트레일러 점유 시작시각은 트랙터의 출발시각이나 연결시각이 아니라 사전 적재가 시작된 시각이다.

- \(t_{\text{preload}}\): 사전 적재 시작
- \(t_{\text{ready}}\): 적재·검사 완료 후 출고 가능
- \(t_{\text{tractor}}\): 트랙터가 연결할 준비가 된 시각
- \(t_{\text{hook}}\): 실제 연결 작업시간

\[
t_{\text{depart}} =
\max(t_{\text{ready}},t_{\text{tractor}})
+t_{\text{hook}}
\]

트랙터가 먼저 도착했지만 적재된 트레일러가 준비되지 않았다면 트랙터의 trailer-wait는 다음과 같다.

\[
W_{\text{trailer}} =
\max(0,\ t_{\text{ready}}-t_{\text{tractor}})
\]

반대로 트레일러가 먼저 준비되면 트랙터가 도착할 때까지의 시간은 트레일러의 loaded-ready dwell이다. 이 시간은 트랙터 대기시간이 아니다.

**체류시간을 하나의 평균으로 합치지 않는다.**

거점 \(i\), 트레일러 유형 \(k\)별로 다음을 분리한다.

\[
D^{\text{preload}}_{i,k}
=t_{\text{hook}}-t_{\text{preload}}
\]

\[
D^{\text{unload}}_{i,k}
=t_{\text{empty-ready}}-t_{\text{unhook}}
\]

\[
D^{\text{empty}}_{i,k}
=t_{\text{next-preload}}-t_{\text{empty-ready}}
\]

- 사전 적재 체류: 적재를 시작하고 트랙터에 연결되기까지
- 하역 체류: 트레일러가 분리된 뒤 빈 상태로 재사용 가능해지기까지
- 빈 트레일러 체류: 재사용 가능 상태가 된 뒤 다음 적재가 시작되기까지

각각의 P50·P90·P95를 거점, 교대조, 화물 유형, 트레일러 유형별로 계산한다. 특정 공장의 하역시간이 길거나, 특정 공급사에서 빈 트레일러가 쌓이거나, 반대 방향 수요가 부족한 경우 전체 평균은 그 병목을 숨긴다. USPS OIG가 위치별로 유휴 비율이 다르고 트레일러 분류·시설 정보가 잘못 기록된 사례를 보고한 점도 위치별 재고와 데이터 품질을 따로 관리해야 하는 근거다. [S06]

### 3.3 풀 크기와 위치별 재고 균형

모든 트레일러가 동일하고 위치 간 이동이 즉시 가능하다는 단순 가정에서는, 각 트레일러 작업 \(m\)의 점유 구간을 정의해 최소 동시 필요량을 계산할 수 있다.

\[
N_{T,\min} =
\max_t
\sum_m
\mathbf{1}
\left[
a_m \le t < r_m
\right]
\]

- \(a_m\): 트레일러 작업의 점유 시작시각. 사전 적재가 있으면 preload start, 없으면 작업 예약 또는 배정 시각 [time]
- \(r_m\): 하역·검사 후 트레일러가 다시 사용 가능해지는 시각 [time]
- \(\mathbf{1}[\cdot]\): 조건이 참이면 1, 아니면 0
- \(N_{T,\min}\): 해당 작업표를 실행하는 데 필요한 최소 동시 트레일러 수 [trailer]

이 식은 주어진 작업표에서 동시에 점유되는 트레일러 수의 하한을 구한다. **위치 간 재배치 시간, 유형 호환성, 고장, 예비재고가 없는 이상적 하한**이다. 따라서 실제 풀 크기는 여기에 임의의 고정 비율을 더하는 대신, 위치별 재고와 서비스 수준을 포함한 시뮬레이션으로 결정한다.

거점 \(i\), 유형 \(k\)에서 빈 트레일러 가용 재고 \(E_{i,k,t}\)의 기본 수지식은 다음과 같다.

\[
\begin{aligned}
E_{i,k,t+\Delta t} =\;&E_{i,k,t}
+A^{\text{empty}}_{i,k,t}
+U^{\text{done}}_{i,k,t}
+R^{\text{in}}_{i,k,t}\\
&-P^{\text{start}}_{i,k,t}
-H^{\text{empty}}_{i,k,t}
-R^{\text{out}}_{i,k,t}
-M^{\text{start}}_{i,k,t}
\end{aligned}
\]

- \(E\): 빈 상태로 사용 가능한 트레일러 수 [trailer]
- \(A^{\text{empty}}\): 빈 트레일러 도착 수 [trailer/interval]
- \(U^{\text{done}}\): 하역 완료 후 빈 상태로 풀에 복귀한 수 [trailer/interval]
- \(R^{\text{in}},R^{\text{out}}\): 빈 트레일러 재배치 유입·유출 수 [trailer/interval]
- \(P^{\text{start}}\): 사전 적재를 시작하여 빈 가용 풀에서 빠진 수 [trailer/interval]
- \(H^{\text{empty}}\): 빈 트레일러를 연결해 이동시키는 수 [trailer/interval]
- \(M^{\text{start}}\): 정비·검사로 비가용 상태가 된 수 [trailer/interval]
- \(\Delta t\): 집계 간격 [time]

사전 적재 중인 수, 적재 완료 후 연결 대기 수, 연결된 이동 중 수, 하역 중 수는 별도 상태 재고로 관리한다. 빈 가용 재고만으로 전체 트레일러 풀을 표현하면 사전 적재된 트레일러가 이중 배정되는 오류가 생긴다.

**위치별 불균형**

전체 풀에 트레일러가 충분해도 특정 공장에 필요한 유형이 없으면 운송은 불가능하다. 따라서 다음을 모두 기록한다.

- 노드별 empty available 수
- 노드별 preloading 수
- 노드별 loaded-ready 수
- 노드별 unloading / inspection 수
- 노드별 maintenance 수
- 이동 중 트레일러의 목적지와 예상 도착시각
- 빈 트레일러 재배치시간과 비용

### 3.4 트랙터 풀과 트레일러 풀의 분리

트랙터 점유 구간은 트레일러 점유 구간과 다르다.

\[
B_p =
[t^{p}_{\text{tractor-ready}},
t^{p}_{\text{tractor-free}})
\]

트랙터는 운행, 연결·분리, 운전자가 트레일러에 붙어 있어야 하는 현장 적재·하역, 법정 휴식 및 실제 대기시간 동안 점유된다. 드롭 트레일러 운영에서는 트레일러가 하역을 기다리는 동안 트랙터는 다른 작업을 할 수 있다. 반대로 라이브 로딩·언로딩으로 트랙터가 현장에 붙어 있어야 한다면 그 체류는 트랙터 점유시간이다.

고정 작업표에서 트랙터의 최소 동시 필요량은 다음과 같이 정의할 수 있다.

\[
N_{P,\min} =
\max_t
\sum_p
\mathbf{1}[t\in B_p]
\]

트레일러 최소량과 트랙터 최소량을 별도로 계산한다. \(N_T/N_P\)는 이 계산의 결과이지, 두 자산의 필요량을 묶는 제약식이 아니다.

### 3.5 연결·분리시간과 실제 교환

실제 교환시간은 다음을 분리해 기록한다.

\[
T_{\text{exchange}} =
T_{\text{unhook}}+
T_{\text{yard-move}}+
T_{\text{hook}}+
T_{\text{check}}
\]

- \(T_{\text{unhook}}\): 기존 트레일러 분리시간 [s 또는 min]
- \(T_{\text{yard-move}}\): 야드 내 이동·스팟터 작업시간 [s 또는 min]
- \(T_{\text{hook}}\): 새 트레일러 연결시간 [s 또는 min]
- \(T_{\text{check}}\): 연결·제동·전기·안전 확인시간 [s 또는 min]

이 값은 물리적 교환시간이다. 2026년 불가리아 회사 사례에서 BLE로 기록한 0.8초는 **교환 이벤트의 시스템 등록시간**이지, 물리적 연결·분리시간이 아니다. 이 두 시간을 혼동하면 트랙터의 실제 대기시간을 과소평가한다. [S05]

공개 자료에서 자동차 공장·물류 거점의 일반적인 물리적 hook/unhook 평균 또는 P90 값은 **not found**다. 따라서 이 값은 현장 계측 또는 시뮬레이터의 명시적 가정으로 둬야 한다.

## 4. 각 정차 후 물리적 적재 가능성 재검사

트레일러 풀 크기만 분리해도 물리적 적재 제약이 자동으로 해결되지는 않는다. 트랙터-트레일러 연결 가능성, 화물 적재 가능성, 각 정차 이후의 잔여 하중을 매 정차마다 다시 검사해야 한다.

### 4.1 중량·부피·축 하중

기본 총중량 제약:

\[
m_{\text{trailer tare}}+
\sum_{j\in L_s}m_j
\le GVWR_{\text{trailer}}
\]

부피 제약:

\[
\sum_{j\in L_s}v_j
\le V_{\text{usable}}
\]

- \(m_{\text{trailer tare}}\): 트레일러 자체중량 [kg]
- \(m_j\): 화물 \(j\)의 중량 [kg]
- \(L_s\): 정차 \(s\) 이후 트레일러에 남아 있는 화물 집합
- \(GVWR_{\text{trailer}}\): 트레일러의 허용 총중량 [kg]
- \(v_j\): 화물 부피 [m³]
- \(V_{\text{usable}}\): 실제 사용 가능한 적재 부피 [m³]

총중량이 허용 범위 안에 있어도 적재 위치에 따라 축 하중이 초과될 수 있다. 정적 평형의 단순 모델에서 킹핀 기준 트레일러 축 반력은 다음과 같다.

\[
R_A =
\frac{
m_Tg(x_T-x_K)+
\sum_j m_jg(x_j-x_K)
}{
x_A-x_K
}
\]

\[
R_K =
(m_T+\sum_jm_j)g-R_A
\]

- \(m_T\): 트레일러 자체중량 [kg]
- \(x_T\): 트레일러 자체중량 중심 위치 [m]
- \(x_K\): 킹핀 위치 [m]
- \(x_A\): 트레일러 축군의 등가 위치 [m]
- \(x_j\): 화물 \(j\)의 종방향 중심 위치 [m]
- \(g\): 중력가속도 [m/s²]
- \(R_A\): 트레일러 축군의 수직 반력 [N]
- \(R_K\): 킹핀에 전달되는 수직 반력 [N]

이 식은 단순 정적 모델이다. 실제 허용 하중은 트레일러 형상, 축군, 트랙터 축 배치, 도로·법규 조건에 따라 검증해야 한다. VDI 2700 Blatt 4는 도로차량의 하중 분배 계획을 다루며 허용 축 하중, 조향축·구동축의 최소 하중, 휠 하중 차이 등을 고려하도록 한다. [S13]

### 4.2 화물 고정

EU Directive 2014/47/EU Annex III의 검사 기준은 화물 고정 상태에 대해 전방 0.8g, 측방 0.5g, 후방 0.5g의 가속도 계수를 사용한다. 단순 요구 관성력은 다음과 같이 나타낼 수 있다. [S14]

\[
F_{\text{forward}}=0.8mg
\]

\[
F_{\text{lateral}}=0.5mg
\]

\[
F_{\text{rear}}=0.5mg
\]

- \(m\): 고정 대상 화물 질량 [kg]
- \(g\): 중력가속도 [m/s²]
- \(F\): 해당 방향의 요구 관성력 [N]

이는 화물 고정의 전체 설계식을 대체하지 않는다. 마찰계수, 고정장치, 고정점, 포장·팔레트, 차체 강도와 실제 운송 조건을 함께 확인해야 한다. VDI 2700은 독일의 적재물 고정 지침이며, 전체 표준 원문은 유료다. [S13][S14]

### 4.3 정차별 상태 갱신

정차 \(s\)에서 배송된 화물과 픽업된 화물을 반영한다.

\[
M_{s+1} =
M_s-
\sum_{j\in D_s}m_j+
\sum_{j\in P_s}m_j
\]

\[
V_{s+1} =
V_s-
\sum_{j\in D_s}v_j+
\sum_{j\in P_s}v_j
\]

- \(M_s\): 정차 \(s\) 이후 남은 화물 총중량 [kg]
- \(V_s\): 정차 \(s\) 이후 남은 화물 부피 [m³]
- \(D_s\): 정차 \(s\)에서 배송하는 화물 집합
- \(P_s\): 정차 \(s\)에서 픽업하는 화물 집합

각 정차 이후 총중량·부피뿐 아니라 적재 위치, 축 하중, 화물 고정, 다음 정차에서의 하역 접근성을 다시 확인한다. 한 트레일러에 여러 정차의 화물이 실렸다면, 후순위 배송 화물이 앞쪽 화물에 막히는 적재 순서 제약도 별도 검사한다. 이 마지막 접근성 검사는 시뮬레이터의 운영 제약으로 구현할 사항이며, VDA 4987 자체가 적재 순서 알고리즘을 제공하는 것은 아니다. [S02][S13][S14]

### 4.4 시간 창

정차 \(s\)의 시간 창이 \([e_s,l_s]\), 서비스 시간이 \(q_s\), 이전 정차에서 이동시간이 \(\tau_{s-1,s}\)이면:

\[
t^{\text{start}}_s =
\max(t^{\text{arrival}}_s,e_s)
\]

\[
t^{\text{departure}}_s =
t^{\text{start}}_s+q_s
\]

\[
t^{\text{arrival}}_{s+1} =
t^{\text{departure}}_s+\tau_{s,s+1}
\]

- \(e_s\): 가장 이른 서비스 시작 가능 시각 [time]
- \(l_s\): 허용되는 가장 늦은 도착 또는 서비스 시작 시각 [time]
- \(q_s\): 적재·하역·검사 서비스시간 [time]
- \(\tau_{s,s+1}\): 정차 간 이동시간 [time]

실제 서비스가 시작될 수 있는 시각과 트레일러의 loaded-ready 시각을 분리해야 한다. VDA 4987 T2는 출하일, 요청 배송일, 운송 이동 유형, 운송수단과 추가 운송장비 식별을 전달할 수 있지만, 도크 대기시간 분포나 실제 사전 적재시간을 제공하는 것은 아니다. [S02]

## 5. 실제 현장 수치와 전이 가능성

### 5.1 트랙터 대비 트레일러 비율

| 출처·연도 | 보고된 값 | 분모·표본 | 해석과 전이 한계 |
|---|---|---|---|
| ATRI, 2022 | 2021년 응답 평균 2.82 trailers/truck; 2020년 2.90, 2019년 2.55, 2018년 2.70, 2017년 2.76 | 미국 운송업체 응답 평균. 보고서의 효율성 지표는 운송업체별 응답 평균이며 트럭 대수나 업종별로 가중하지 않는다고 설명 | 미국 운송업체의 참고값이다. 자동차 공장 인바운드나 특정 지역 셔틀의 목표값은 아니다. [S03] |
| ATRI, 2022 | 조사에 포함된 트럭-트랙터 173,322대, 트레일러 552,351대 | 전체 장비 수의 단순 나눗셈은 약 3.19 trailers/tractor | 2.82는 응답별 평균, 3.19는 총량 나눗셈이다. 평균의 분모를 명시하지 않으면 숫자 비교가 잘못된다. [S03] |
| NACFE, 2020 | 산업 평균 보고 범위 2~4, 개별 fleet 1.5~9; Top 100 for-hire 평균 2.6; Top 25 평균 3.0 | 2019 Transport Topics Top 100의 합계는 트랙터 390,969대, 트레일러 1,030,543대 | 북미 대형 운송업체와 공기역학 장치 투자수익을 위한 비율 자료다. 특정 공장의 시간창·도크·적재 유형을 반영한 최적 풀 크기가 아니다. [S04] |
| NACFE, 2020 | 한 대형 fleet에서 트레일러 연간 주행거리 약 24,000 mile, 트랙터는 115,000~130,000 mile | 회사 한 곳의 보고 사례 | 트랙터와 트레일러의 활동량이 다를 수 있다는 사례다. 전 업계 평균으로 전이할 수 없다. [S04] |
| TMC, 2021 | FTR Transportation Intelligence가 fleet 운영 전반에서 2.5대 초과 trailer/tractor 비율을 보고했다고 인용 | TMC가 15개 대형 렌탈·리스 업체에 조사 요청, 12개 업체가 응답 | TMC 설문 결과 자체의 통계적 평균이 아니라 FTR 인용값이다. 트레일러가 임시 저장에 쓰이고 적재·하역 체류가 길다는 정성 근거가 더 중요하다. [S01] |
| 2026 불가리아 사례 | 800대 이상 트랙터, 트레일러 650대; 단순 계산 약 0.81 trailer/tractor | 단일 물류회사 사례. 차량 수의 소유·운용·차종 범위가 세부적으로 분해되지 않음 | 다른 북미 비율과 직접 비교할 수 없다. 고정 비율이 보편 규칙이 아님을 보여 주는 단일 사례로만 사용한다. [S05] |

ATRI는 트레일러/트랙터 비율 외에도 shipper·receiver에서의 평균 체류를 보고했다. 전체 평균은 정차당 1시간 54분, 냉장 운송은 3시간 16분, LTL은 1시간이었다. 25대 이하 fleet는 2시간 23분, 1,000대 초과 fleet는 1시간 37분으로 보고됐다. 이 값은 트랙터가 현장에 머무는 dwell의 참고값이지, 드롭된 트레일러의 하역·야드 체류시간이 아니다. 트레일러 풀 모델에 그대로 대입하면 안 된다. [S03]

ATRI는 트럭-트랙터의 평균 교체주기를 8.7년, 트레일러를 15.4년으로 보고한다. TMC는 트랙터 보유기간을 3~7년, 트레일러 수명을 흔히 15~20년으로 언급한다. 서로 다른 표본과 정의지만 트랙터와 트레일러의 자본·교체주기가 다를 수 있다는 실무 근거다. [S01][S03]

### 5.2 트레일러 유휴·체류 관리

USPS OIG의 2020년 감사는 다음을 보고했다.

- 2019년 1월부터 2020년 3월까지 임차 트레일러 7,746대 중 평균 1,005대, 즉 13.0%가 한 달 전체에 사용되지 않았다.
- 같은 기간 약 39.3%는 한 달 중 10일 이하 사용됐다.
- USPS 정책은 한 달 중 10일 이상 지속적으로 사용되지 않는 임차 트레일러를 반납하거나 재배치하도록 했다.
- 유휴 트레일러에 연간 약 570만 달러를 지출한 것으로 추정했다.
- USPS는 최적 트레일러 보유량 및 임차 대 소유 비율을 분석하지 않았다고 OIG가 지적했다.
- 트레일러 자산 기록 12,235건 중 9,070건(74.1%)에 오류가 있었다. 활성 임차 트레일러 중 PS Form 5201 검사 문서가 SEAM에 입력된 비율은 12.6%였다.
- 2020년 5월 기준 임차 9,544대, 소유 2,905대였다. 트레일러의 전형적 예상 수명은 13년이지만 소유 트레일러는 22~50년 된 것이었다. 임차 계약은 보통 3년 후 2년 옵션 두 번으로 최대 7년이었다. [S06]

이 자료에서 시뮬레이터에 전이할 것은 13%나 10일이라는 숫자를 그대로 목표로 쓰는 것이 아니다. **유휴 판정, 반납·재배치 정책, 소유·임차 구분, 데이터 품질 관리가 풀 운영의 일부**라는 점이다. USPS OIG는 저장 목적으로 사용하는 트레일러를 운송용 유휴와 구별해야 한다는 점도 보여 준다. 저장 전용 트레일러를 이동이 없다는 이유로 자동 유휴 처리하면 안 된다. [S06]

### 5.3 사전 적재·드롭 트레일러 사례

ITS Logistics는 상위 10개 자동차 제조업체 중 한 곳을 위한 드롭 트레일러 풀 사례에서 16개 시설, 200대 이상의 트레일러, 하루 70개 초과 운송 레인, 98% 정시 배송을 보고했다. 이 사례는 자동차 제조 공급망에서 드롭 트레일러 풀과 사전 배정된 트레일러를 사용하는 현장 사례다. 다만 고객이 익명이고 트랙터 수, 트레일러별 체류 분포, 사전 적재시간, 원시 이벤트 로그는 공개하지 않는다. 따라서 200/70을 트레일러/트랙터 비율이나 최적 풀 공식으로 해석하면 안 된다. [S08]

### 5.4 트레일러 교환 이벤트의 계측 사례

Melkonyan, Enkov, Melkonyan(2026)은 불가리아 물류회사 한 곳에서 TMS와 BLE/LTE 추적을 사용해 트레일러 교환을 기록한 사례를 보고했다. 보고 수치는 다음과 같다.

- 트랙터 800대 이상, 트레일러 650대.
- 주간 교환 이벤트는 기준 기간 약 100회에서 적용 기간 약 115회로 증가.
- 12개월 기준 교환 이벤트는 5,240건에서 5,980건으로 증가.
- 잘못된 트레일러 연결은 142건에서 11건으로 감소.
- 교환 등록시간은 수동 450초에서 BLE 자동 등록 0.8초로 감소.
- BLE 이벤트 누락은 0.3%로 보고됐다. [S05]

이 사례는 트랙터·트레일러의 별도 식별과 교환 이벤트 계측이 실제로 가능하다는 근거다. 하지만 0.8초는 이벤트 등록 지연이며 물리적 hook/unhook 시간이 아니다. 또한 단일 회사의 전후 비교이고 원시 로그가 공개되지 않아 독립적으로 재계산할 수 없다. 저자들은 데이터가 논문에 제시된 형태 외에는 요청을 통해서만 제공될 수 있다고 밝혔다. 따라서 이 수치를 풀 크기나 교환시간의 보편 기준으로 사용하지 않는다. [S05]

### 5.5 수치의 적용 범위

| 수치 | 사용 가능한 목적 | 사용하면 안 되는 목적 |
|---|---|---|
| ATRI 2.82 | 북미 운송업체의 carrier-level 비율에 대한 민감도 시작점 | 특정 공장에 필요한 최적 trailer 수 |
| NACFE 1.5~9 | 비율 민감도 범위 설정 | 모든 지역·업종에 적용되는 확률분포 |
| USPS 13% 월간 미사용 | 유휴 자산 감지 로직의 비교 사례 | 모든 공장에 13% 유휴를 목표로 적용 |
| USPS 10일 정책 | 일정 기간 미사용 시 반납·재배치하는 운영 정책의 사례 | 법적 기준 또는 제조업 표준 |
| ATRI 1시간 54분 현장 체류 | 라이브 로딩·언로딩의 트랙터 체류 prior | 드롭된 트레일러의 dwell |
| ITS 200대 / 16시설 | 자동차 제조 공급망의 드롭 트레일러 풀 사례 | 트랙터 대수 또는 trailer-days/move 계산 |
| BLE 0.8초 등록 | 교환 이벤트 자동 기록의 지연 목표 참고 | 물리적 연결·분리 작업시간 |
| trailer-days per move 업계 기준 | **not found** | 외부 벤치마크로 목표값 설정 |

이번에 확인한 자료에서 자동차 인바운드 제조 물류에 적용할 수 있는 보편적 평균 trailer-days per move, 사전 적재시간 P50/P90, 물리적 연결·분리시간 P50/P90은 **not found**다. 이 값은 내부 이벤트 계측으로 구해야 한다.

## 6. 공개 검증 자료와 접근 조건

### 6.1 공개 원시 데이터

| 자료 | 공개되는 내용 | 접근 조건 | 트레일러 풀 검증에 대한 한계 |
|---|---|---|---|
| DT-CARGO | 54대의 독일 대형 트럭, 4개 fleet, 7개월 운행, 약 126만 km, 속도 데이터와 차량·투어 ID | Zenodo에서 공개 다운로드. 논문은 CC BY 4.0. Zenodo 데이터셋 레코드의 라이선스 필드는 비어 있어 재배포 권리는 별도 확인 필요 | 트럭 주행 분석에는 유용하지만 실제 trailer ID, load ID, coupling/uncoupling 이벤트는 제공하지 않는다. [S07] |
| USPS YMS VOA Manual | Trailer Event Detail, Site Visits by Trailer, Yard Tractor Activity/Summary 등 보고서와 상태·체크인·체크아웃 업무 구조 | 공개 PDF. 2012년 매뉴얼의 공개 사본이 ChattAPWU에 게시 | 원시 이벤트 로그가 아니며, 현재 시스템 버전과 일치하는지 확인할 수 없다. [S09] |
| USPS OIG Leased Trailer Audit | 유휴 비율, 자산 수, 정책, SEAM 데이터 오류, 검사 문서 비율 | 공개 감사 보고서 PDF | 개별 trailer_id별 원시 위치·연결·분리 이력은 공개하지 않는다. [S06] |
| 2026 불가리아 교환 사례 | 트랙터·트레일러 수, 교환 건수, 잘못된 연결 건수, 등록 지연, 누락률 | 공개 논문. 원시 데이터는 논문에 모두 포함되지 않으며 저자 문의 대상 | 실제 이벤트별 tractor_id/trailer_id 시계열을 공개하지 않아 재생 검증 불가. [S05] |
| ITS 자동차 제조업체 사례 | 200대 이상 트레일러, 16시설, 70개 초과 일일 레인, 98% 정시 배송 | 회사 공개 사례 페이지 | 고객 익명, 트랙터 수와 원시 이벤트 이력 미공개. [S08] |

**DT-CARGO의 활용과 한계**

Balke와 Adenaw의 DT-CARGO 데이터셋은 54대의 N3급 트럭에서 수집된 주행 자료다. 논문은 7개월, 약 126만 km, 10 Hz 속도 데이터와 투어·트랙 정보를 설명한다. 짧은 트랙(1 km 이하) 82,024건은 주행 분석의 일부 단계에서 제외됐으며, 이 짧은 이동에는 야드 내 이동·주차·셔틀 같은 작업이 포함될 수 있다. [S07]

이 자료는 트랙터 이동·속도·주행시간을 시험하는 데는 사용할 수 있지만, 트레일러 풀 검증에는 충분하지 않다. 실제 연결된 trailer_id, trailer load state, trailer dwell, freight ID, trailer arrival/departure 이벤트가 없기 때문이다. 데이터셋 레코드의 라이선스 메타데이터가 명확하지 않으므로 원본 재배포 전 권리 확인도 필요하다. [S07]

### 6.2 공개된 현장 시스템 매뉴얼

USPS의 2012년 VOA YMS 매뉴얼은 다음과 같은 운영 구분을 보여 준다.

- 트레일러 체크인·체크아웃에서 Trailer Number, Owner, Load Status, Planned Departure, 적재율 등을 기록한다.
- 트레일러 이벤트 상세 보고서는 트레일러별 Site Visit과 상태 변경을 조회하는 용도로 설명된다.
- Site Visits by Trailer 보고서가 존재한다.
- Yard Tractor Activity와 Yard Tractor Summary 보고서가 별도로 존재한다.
- Bobtail은 트레일러 없이 이동하는 트랙터 상태로 구분한다. [S09]

이 문서는 현장에서 트레일러의 사이트 방문·상태 이력과 야드 트랙터 활동을 분리해 관리하는 운영 예를 제공한다. 다만 2012년 사용자 매뉴얼이며 원시 CSV 이벤트 데이터가 포함된 공개 데이터셋은 아니다. Yard Tractor Activity가 도로 트랙터의 전체 운행 이력을 의미한다고 단정할 수도 없다. [S09]

### 6.3 벤더 문서: 별도 자산과 연결 이벤트

| 벤더 | 공개 문서가 보여 주는 기능 | 접근 조건과 제한 |
|---|---|---|
| Omnitracs | Trailer Event History Report에서 이벤트 날짜·시각·유형·위치·상태·SCAC·가능한 경우 Tractor ID를 조회·내보내는 기능을 설명 | 문서는 공개되지만 실제 고객 데이터는 계정·제품 권한이 필요하다. 공개 원시 데이터셋은 아니다. [S15] |
| Powerfleet | Trailer Utilisation Report에서 Days Connected, Assets Connected, Assets Connected %, Distance 등의 지표를 제공 | 연결 일수는 자산 연결 상태를 보는 지표다. 화물 적재 여부·트레일러의 실제 사용 가능 여부와 같지 않다. 실제 데이터는 고객 플랫폼에서 조회한다. [S16] |
| Samsara | Trailer Stats History API로 trailer ID와 기간을 지정해 GPS·온도·reefer 등 이력을 조회하는 문서를 제공. Asset Gateway의 Tethered/Untethered 연결 상태도 별도 문서화 | API 토큰과 Read Trailer Statistics 권한이 필요하다. GPS 이력만으로 연결·분리나 화물 적재를 확정할 수 없다. Tethered 상태는 7-way 전기 연결과 설치 상태에 의존한다. [S17][S18] |
| Schmitz Cargobull TrailerConnect | 트레일러 위치·상태·온도·이벤트 이력과 연결 상태를 관리하는 텔레매틱스 기능을 제공 | 트레일러 장비·서비스·고객 계정이 필요하다. 공개 제품 문서는 실제 이벤트 로그를 제공하지 않는다. [S19] |

벤더 자료에서 공통적으로 확인되는 것은 **트레일러를 트랙터의 하위 속성으로만 취급하지 않고 별도 자산 ID와 위치·상태·연결 이력으로 관리한다는 점**이다. 그러나 각 벤더의 “connected”, “utilized”, “available” 정의는 서로 같지 않다. 예를 들어 Days Connected는 실제 적재량이나 화물 운송시간이 아니며, GPS 위치가 있다는 사실만으로 트레일러가 특정 트랙터에 연결되었다고 단정할 수 없다. [S15][S16][S17][S18][S19]

### 6.4 공개 자료의 최종 판정

- 트랙터와 트레일러가 분리된 자산 ID를 갖는 실제 시스템 문서: **확인**
- 트레일러별 도착·출발·상태 이벤트를 기록하는 현장 매뉴얼: **확인**
- 트레일러별 연결·분리 이력을 조회하는 상용 벤더 문서: **확인**
- 트랙터와 트레일러의 독립적인 원시 이벤트를 모두 포함한 공개 재생 데이터셋: **not found**
- 동일 이벤트에 freight/load ID, trailer ID, tractor ID, hook/unhook, site dwell, load state가 모두 포함된 공개 데이터: **not found**
- 공개 원시 자료만으로 trailer-days per move를 재계산할 수 있는 사례: **not found**

따라서 외부 자료는 데이터 모델과 수치의 plausibility check로 사용하고, 알고리즘의 실제 검증은 내부 이벤트 로그 또는 별도로 계측한 테스트 데이터로 수행해야 한다.

## 7. 재현 가능한 비교 실험

### 7.1 실험 목적

두 가지 질문을 분리해서 검증한다.

1. 트랙터 수를 고정한 채 트레일러 수를 늘리면 트랙터의 trailer-wait가 감소하는가?
2. 트레일러 수를 늘려 얻는 서비스 개선이 trailer-days per move와 트레일러 자본·유지비 증가를 정당화하는가?

트랙터와 트레일러를 동시에 늘리는 실험만 수행하면 어느 자산이 병목을 해결했는지 알 수 없다.

### 7.2 비교 팔

| 팔 | 트랙터 수 | 트레일러 수 | 운영 방식 | 목적 |
|---|---:|---:|---|---|
| A0 기준선 | 현재 기준 \(N_P^0\) | \(N_T=N_P^0\) | 1:1 고정 연결, 드롭·풀 사전 적재 없음 | 기존 단순 모델의 기준 |
| A1 운영 분리 | \(N_P^0\) | \(N_P^0\) | 트레일러 상태 분리, 사전 적재, 연결·분리 이벤트 허용 | 풀 크기는 같게 두고 운영 방식 효과 측정 |
| A2 트레일러 스윕 | \(N_P^0\) | 여러 \(N_T\) 후보 | A1과 동일한 운영 방식, \(N_T\)만 변경 | 트레일러 풀의 독립적인 한계효과 측정 |
| A3 트랙터 스윕 | 여러 \(N_P\) 후보 | A2에서 선택한 \(N_T^*\) | 동일한 트레일러 풀과 운영 방식 | 트랙터 수의 독립적인 한계효과 측정 |

A0의 1:1은 비교를 위한 구조적 기준선이지 업계 평균이나 최적 비율이라는 주장이 아니다.

A2에서 사용할 민감도 비율은 다음과 같이 설정할 수 있다.

\[
\rho = \frac{N_T}{N_P}
\]

\[
\rho \in
\{1.0,\ 1.5,\ 2.0,\ 2.6,\ 2.82,\ 3.0,\ 4.0,\ 6.0\}
\]

이 값들은 NACFE·ATRI 보고의 범위와 평균을 포함하는 실험점이다. 6.0은 높은 비율의 민감도 점검이고, 2.6 또는 2.82를 정답으로 선택한다는 뜻은 아니다. 트레일러 수는 정수로 반올림해 실행한다. [S03][S04]

### 7.3 주요 지표 1: 트레일러가 없어 기다리는 트랙터

**정의**

트랙터 \(p\)가 다음 조건을 모두 만족할 때만 trailer-wait 상태로 센다.

- 운전자와 트랙터가 작업을 수행할 수 있다.
- 운송 작업이 예약되어 있다.
- 해당 위치에서 필요한 유형의 트레일러가 없다.
- 기다리는 이유가 도크·화물·운전자 휴식·교통이 아니라 트레일러 가용성 부족이다.

\[
I^{\text{wait}}_{p,t} =
\mathbf{1}
[
\text{tractor-ready}
\land
\text{move-scheduled}
\land
\text{no-compatible-trailer}
]
\]

총 trailer-wait 시간:

\[
W_T =
\sum_p \sum_t I^{\text{wait}}_{p,t}\Delta t
\]

- \(W_T\): 트레일러 부족으로 기다린 총 트랙터 시간 [tractor-hour]
- \(\Delta t\): 시뮬레이션 시간 간격 [hour]
- \(I^{\text{wait}}_{p,t}\): 조건이 참이면 1

정규화 비율:

\[
W_{\text{rate}} =
\frac{W_T}
{H^{\text{scheduled-ready}}_P}
\]

- \(H^{\text{scheduled-ready}}_P\): 예정 작업이 있고 실제 작업 가능한 전체 트랙터 시간 [tractor-hour]
- \(W_{\text{rate}}\): 예정된 가용 트랙터 시간 중 트레일러 부족으로 손실된 비율 [dimensionless]

별도로 시각 \(t\)의 대기 트랙터 수를 기록한다.

\[
N_{\text{wait}}(t)=\sum_p I^{\text{wait}}_{p,t}
\]

보고 항목은 총 tractor-hour, scheduled-ready 시간 대비 비율, 평균 대기 트랙터 수, P95 동시 대기 트랙터 수, 최대 동시 대기 트랙터 수다.

### 7.4 주요 지표 2: trailer-days per move

“Trailer-days per move”는 이번 조사에서 업계 표준 정의를 찾지 못했다. 따라서 두 가지를 분리해 정의한다.

**A. 풀 자본 강도: trailer-days per move-start**

\[
TDPM_{\text{pool}} =
\frac{
\int_{t_0}^{t_1}N_{\text{owned}}(t)\,dt
}{
M_{\text{start}}
}
\]

- \(N_{\text{owned}}(t)\): 시간 \(t\)에 보유·임차 중인 트레일러 수 [trailer]
- \(t_0,t_1\): 측정 구간 [day]
- \(M_{\text{start}}\): 같은 구간에 시작된 트레일러 move 수 [move]
- \(TDPM_{\text{pool}}\): move 시작 1건당 투입된 전체 풀 자산 일수 [trailer-day/move]

이 값은 이동 중인 트레일러뿐 아니라 유휴·정비·대기 자산까지 풀에 묶여 있는 비용을 반영한다. numerator와 denominator는 같은 측정 구간을 사용한다.

**B. 작업 점유 강도: occupied trailer-days per completed move**

\[
TDPM_{\text{cycle}} =
\frac{
\sum_m
(t^{m}_{\text{release}}-t^{m}_{\text{commit}})
}{
M_{\text{completed}}
}
\]

- \(t^{m}_{\text{commit}}\): move \(m\)의 트레일러 점유 시작시각. 사전 적재가 있으면 preload start [day]
- \(t^{m}_{\text{release}}\): 하역·검사 후 재사용 가능해진 시각 [day]
- \(M_{\text{completed}}\): 완료된 move 수 [move]
- \(TDPM_{\text{cycle}}\): 완료 move 1건당 작업 점유일수 [trailer-day/move]

두 지표는 서로 대체할 수 없다. \(TDPM_{\text{cycle}}\)이 낮아도 유휴 트레일러를 과도하게 보유하면 \(TDPM_{\text{pool}}\)은 높다. 반대로 \(TDPM_{\text{pool}}\)이 낮아도 특정 노드에서 트레일러가 부족하면 trailer-wait와 납기 손실이 증가할 수 있다.

### 7.5 유한 시뮬레이션 구간의 검열 문제

8.6일의 유한 구간 끝에 아직 사전 적재 중이거나 이동 중이거나 하역 중인 트레일러가 있을 수 있다. 완료된 move만 분모로 쓰면서 구간 끝의 미완료 작업을 빼면 \(TDPM_{\text{cycle}}\)이 낮게 편향될 수 있다.

재현 실험에서는 다음 중 하나를 선택해 사전 등록한다.

1. 측정 구간 이후 모든 측정 구간 내 시작 move가 재사용 가능 상태가 될 때까지 cooldown을 수행한다.
2. 미완료 move는 right-censored로 표시하고 완료된 move와 별도 보고한다.
3. \(TDPM_{\text{pool}}\)은 풀 자산 일수와 같은 구간의 move 시작 수를 사용해 계산하고, 완료율을 별도 지표로 제시한다.

측정 종료 시점에 미완료 move를 0일 점유로 취급해서는 안 된다.

### 7.6 학습·검증·홀드아웃 분리

**권장 내부 실험 설계**

- 캘리브레이션: EU-LEIPZIG, Skoda Mlada Boleslav, Toyota-area Mikawa, Hyundai Asan
- 홀드아웃: BMW Spartanburg 보드 전체
- 홀드아웃 보드의 체류시간·사전 적재시간 분포로 파라미터를 재조정하지 않는다.
- 같은 수요·화물·시간창·운전자 규칙·랜덤 시드를 A0~A3에 사용한다.
- 30개 paired seed를 초기 재현 실험의 사전 등록값으로 제안한다. 30은 업계 표준 수치가 아니라 초기 비교를 위한 실험 설계값이다. 표본 수는 파일럿 분산을 확인한 뒤 검정력 분석으로 늘릴 수 있다.
- 기존 프로젝트의 한 run은 약 8.6일, tick은 30초이므로 모든 팔에서 동일한 시간 해상도와 측정 구간을 사용한다.

실제 BMW Spartanburg 이벤트 원시 자료가 없다면 이 홀드아웃은 **시뮬레이션 일반화 시험**이지 실제 공장에 대한 외부 검증이라고 주장하지 않는다. 별도의 스트레스 테스트로 한 거점의 P90 dwell을 두 배로 설정하거나 특정 거점의 inbound/outbound 흐름을 불균형하게 만들 수 있지만, 그 값은 실측치가 아닌 실험 입력이라고 명시한다.

**외부 사례와의 비교**

ITS Logistics 사례의 200대 이상 트레일러·16시설·70개 초과 일일 레인·98% 정시 배송은 운영 사례의 방향성 점검에 사용할 수 있다. 불가리아 사례의 5,240→5,980 교환 이벤트, 142→11 잘못된 연결은 연결 이벤트 계측과 데이터 품질 지표의 방향성 점검에 사용할 수 있다. 두 사례 모두 원시 이벤트 로그가 공개되지 않으므로 수치 재현의 독립 홀드아웃 데이터로 사용할 수는 없다. [S05][S08]

### 7.7 합격 조건과 방법을 기각할 조건

**합격 조건**

- A2가 같은 \(N_P\)에서 A0보다 \(W_T\)와 \(W_{\text{rate}}\)를 낮춘다.
- 최소한의 \(N_T\) 증가로 목표 서비스 수준과 OTIF를 달성한다.
- \(TDPM_{\text{pool}}\) 증가와 트레일러 자본·임차·정비 비용이 서비스 개선에 비례한다.
- 홀드아웃에서도 trailer-wait와 비용의 방향성이 유지된다.
- 모든 정차에서 중량·부피·축 하중·화물 고정·트랙터-트레일러 호환성·시간창 제약을 통과한다.
- 새 법규 위반이나 새로 막힌 작업 지시가 발생하지 않는다.

**방법을 기각하거나 적용 범위를 제한해야 하는 결과**

1. **트레일러가 병목이 아니다.** A2에서 \(N_T\)를 늘려도 \(W_T\)가 거의 줄지 않고, 실제 지연이 도크·운전자 휴식·화물 준비·교통에서 발생한다면 풀 확장은 해결책이 아니다.
2. **고정 비율이 홀드아웃에서 더 낫다.** 이벤트 기반 방법이 단순 2.6 또는 2.82 비율 기준선과 통계적으로 구별되지 않거나, 비용이 더 크고 서비스 수준도 개선하지 못한다면 복잡한 방법을 채택할 근거가 없다.
3. **홀드아웃에서 예측이 무너진다.** 훈련 구간의 dwell 분포로 산정한 \(N_T\)가 홀드아웃에서 반복적으로 trailer-wait와 납기 손실을 과소평가하면 위치별 불균형·꼬리 체류·유형 호환성 모델이 충분하지 않다.
4. **데이터 품질이 부족하다.** trailer_id, tractor_id, hook/unhook, load state, site arrival/departure의 누락·중복이 결과를 바꿀 정도라면 이벤트 기반 산정값은 신뢰할 수 없다. USPS OIG가 74.1%의 leased trailer asset records 오류를 확인한 사례는 데이터 품질이 실제 운영 문제임을 보여 준다. [S06]
5. **트레일러와 트랙터가 항상 1:1로 움직인다.** 드롭·프리로드·야드 대기·트랙터 교체가 거의 없고 두 자산의 점유 구간이 사실상 일치한다면 별도 풀의 효과가 작을 수 있다. 이 경우에도 자산 ID는 분리해 두되 운영 정책은 고정 연결로 둘 수 있다.

### 7.8 비용 분해

트레일러 풀을 따로 평가하려면 비용도 자산별로 분리한다.

\[
C_{\text{total}} =
C_{\text{tractor}}+
C_{\text{trailer}}+
C_{\text{freight}}+
C_{\text{exchange}}+
C_{\text{inventory}}+
C_{\text{service-loss}}
\]

| 비용 항목 | 포함할 비용 | 귀속 기준 |
|---|---|---|
| \(C_{\text{tractor}}\) | 트랙터 감가·리스, 연료, 트랙터 정비·마모, 운행 관련 비용 | tractor_id와 운행시간·거리 |
| \(C_{\text{trailer}}\) | 트레일러 감가·리스, 트레일러 정비·타이어, 트레일러 일수 기반 보유비 | trailer_id와 보유·정비 일수 |
| \(C_{\text{freight}}\) | 적재·하역, 화물 손상, 주문별 처리비 | load_id / handling_unit_id |
| \(C_{\text{exchange}}\) | 연결·분리, 야드 스팟터, 빈 트레일러 재배치 | hook/unhook 및 empty move 이벤트 |
| \(C_{\text{inventory}}\) | 공장·허브 재고 보유비 | item·plant·시간 |
| \(C_{\text{service-loss}}\) | 화물 부족으로 인한 라인 정지, 작업 지시 지각, 납기 실패 | 영향을 받은 주문·부품·공장 |

라인 정지와 작업 지시 지각은 화물 서비스 결과이지 트레일러 감가상각비가 아니다. 원인 분석을 위해 tractor/trailer 이벤트와 연결할 수는 있지만, 모든 손실을 트랙터나 트레일러 하나에 직접 귀속하면 중복 계산이 생긴다. 다중 화물이 한 트레일러에 실린 경우에는 주문별 비용을 유지하고, 기여도는 별도 원인 분석 또는 반사실 비교로 산정한다.

## 8. 실무 적용 권고

1. **데이터 모델을 분리한다.** Tractor, trailer, load, handling unit, stop, transport task를 독립 ID로 둔다. VDA 4987 T2의 TDT/EQD 구조를 참고한다. [S02]
2. **트레일러 상태를 이벤트 기반으로 관리한다.** preload start/end, loaded-ready, hook, unhook, arrival, departure, unload complete, inspection, maintenance, reposition을 기록한다. GS1 EPCIS의 eventTime/recordTime과 위치·객체 관계를 참고한다. [S10]
3. **풀 크기는 회전시간과 동시 점유로 산정한다.** VDA 5007의 회전재고 개념을 초기 추정에 쓰되, 트레일러의 위치별 재고·사전 적재·하역 체류·재배치 시간을 추가한다. [S12]
4. **현장별 dwell을 분리한다.** 평균 하나 대신 거점·트레일러 유형·화물 유형별 P50/P90/P95를 유지한다. USPS OIG의 유휴·재배치 감사는 위치와 데이터 품질이 중요하다는 현장 근거다. [S06]
5. **물리적 적재 제약을 매 정차 후 다시 확인한다.** 총중량·부피·축 하중·화물 고정·하역 접근성·연결 호환성을 검증한다. [S11][S13][S14]
6. **업계 비율은 실험점으로만 사용한다.** ATRI 2.82, NACFE 2.6 또는 2~4 범위는 민감도 분석의 시작점이지 최적 비율이 아니다. [S03][S04]
7. **검증은 두 지표를 함께 본다.** 트랙터의 trailer-wait와 trailer-days per move를 함께 보고, OTIF·라인 정지·총비용·불법 운행·적재 불가능 여부를 서비스 제약으로 둔다.
8. **공개 데이터가 없다는 사실을 감춘 채 검증했다고 주장하지 않는다.** 공개된 DT-CARGO와 현장 사례는 보조 검증 자료다. 독립적인 원시 tractor/trailer 이벤트 로그를 내부에서 계측해야 한다. [S05][S07][S09]

## 9. 자료 목록

아래 자료는 이번 현장 실무·표준·벤더 관점에서 우선 사용한 공개 자료다. 보고서 본문에서 인용한 사실은 해당 출처 ID와 연결했다.

**[S01] Technology & Maintenance Council (TMC), 2021.** *North American Trailer Rental/Lease Company Survey Report: Next Generation Trailer Expectations*, TMC IR-2021-1, Executive Summary, American Trucking Associations. 조사 요청 15개 대형 렌탈·리스 업체 중 12개 응답. 전체 보고서는 TMC에 문의해야 하며 공개본은 Executive Summary다.  
URL: https://tmc.trucking.org/sites/default/files/TMC_IR_2021_1_Next_Gen_Trailer_EXEC_SUM.pdf

**[S02] Volkswagen Aktiengesellschaft, 2022.** *VDA 4987 T2 Despatch Advice Material — VDA 3.0; VW 4.0*, EDI Implementation Guidelines, print date 2022-11-28. TDT 운송수단 식별, EQD 트레일러·스왑바디 식별, TMD 운송 이동 유형을 설명한다.  
URL: https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/lieferscheindaten/vda_4987___global_desadv/VDA4987T2GlobalDESADV_VDA3.0_VW4.0_EN.pdf

**[S03] Alex Leslie and Dan Murray, 2022.** *An Analysis of the Operational Costs of Trucking: 2022 Update*, American Transportation Research Institute (ATRI), industry report. 2021년 운송업체 응답의 트레일러/트랙터 비율, 현장 체류, 자산 교체주기를 포함한다.  
URL: https://truckingresearch.org/wp-content/uploads/2022/08/ATRI-Operational-Cost-of-Trucking-2022.pdf

**[S04] Rick Mihelic, Dave Schaller, Mike Roeth et al., 2020.** *Confidence Report on Trailer Aerodynamic Devices*, North American Council for Freight Efficiency (NACFE), 2020-09-09. 2019 Transport Topics Top 100의 트랙터·트레일러 수와 trailer-to-tractor ratio를 표로 제시한다.  
URL: https://nacfe.org/wp-content/uploads/2020/09/FullAeroTrailorConfidenceReport2020.pdf

**[S05] Rafi Garo Melkonyan, Svetoslav Hristosov Enkov, and Vanya Nachkova Melkonyan, 2026.** *Impact of IoT (BLE) and LTE on Fleet Efficiency: A Case Study in Trailer Swap Optimization*, Logistics, 10(9), Article 213. 단일 불가리아 물류회사 TMS 및 BLE/LTE 교환 이벤트 사례. 원시 이벤트 데이터는 공개되지 않는다.  
URL: https://www.mdpi.com/2305-6290/10/9/213

**[S06] U.S. Postal Service Office of Inspector General (USPS OIG), 2020-12-04.** *Assessment of the U.S. Postal Service’s Leased Trailers*, Report Number 20-234-R21. 유휴 트레일러, 정책, 임차·소유 수, SEAM 자산 기록 오류 및 검사 문서 문제를 보고한다.  
URL: https://www.uspsoig.gov/reports/audit-reports/assessment-us-postal-services-leased-trailers  
PDF: https://www.uspsoig.gov/sites/default/files/reports/2023-01/20-234-R21.pdf

**[S07] Georg Balke and Lennart Adenaw, 2023.** *DT-CARGO: A public dataset of trucks' anonymized recorded driving and operation data*, Data in Brief, 48, 109246. 독일 N3급 트럭 주행 데이터셋. 논문은 CC BY 4.0으로 공개되며 데이터셋 레코드의 재배포 라이선스는 별도 확인이 필요하다.  
논문 URL: https://www.sciencedirect.com/science/article/pii/S2352340923001808  
데이터셋 URL: https://zenodo.org/records/7599687

**[S08] ITS Logistics, 2025.** *Drop Trailer Pool for Top 10 Automotive Manufacturer*, company case study. 16개 시설, 200대 초과 트레일러, 70개 초과 일일 레인, 98% 정시 배송을 보고한다. 고객은 익명이며 원시 이벤트 로그는 공개하지 않는다.  
URL: https://its4logistics.com/case-studies/drop-trailer-pool-for-top-10-automotive-manufacturer/

**[S09] U.S. Postal Service, 2012.** *VOA Yard Management System (YMS) Manual*, 2012-04-23. Trailer Event Detail, Site Visits by Trailer, Yard Tractor Activity 등 운영 화면·보고서 설명을 포함한다. 공개 사본은 ChattAPWU에 게시되어 있다.  
URL: https://www.chattapwu.org/PDFs/VOA_Manual.pdf

**[S10] GS1, 2022.** *EPCIS and Core Business Vocabulary (CBV) Standard, Version 2.0*. 이벤트의 eventTime, recordTime, readPoint, bizLocation, aggregation/association 관계를 정의한다.  
URL: https://ref.gs1.org/standards/epcis/2.0.0/

**[S11] United Nations Economic Commission for Europe (UNECE), 2001.** *UN Regulation No. 55 — Uniform provisions concerning the approval of mechanical coupling components of combinations of vehicles*. 기계식 연결장치의 승인과 연결 구성품을 다룬다. 아래 공개 PDF는 2001년 개정본이므로 실제 법규 적용 시 최신 개정 시리즈를 확인해야 한다.  
URL: https://unece.org/fileadmin/DAM/trans/main/wp29/wp29regs/2015/R055r1e.pdf

**[S12] Verband der Automobilindustrie (VDA), 2017.** *VDA 5007 — Leitfaden zum Behältermanagement*, Version 1.0, July 2017. 자동차 산업의 재사용 포장용기 식별·풀 계획·회전재고·수리·세척·손실 및 재고 수지를 설명한다. 도로 트레일러 표준은 아니며 풀 계획의 유사 사례로 사용한다.  
URL: https://www.vda.de/dam/jcr%3A0fc577b6-9b1e-4f97-a79e-50c04420d553/VDA-5007-DE-Leitfaden-zum-Behaeltermanagement-V3p0-2017-07.pdf

**[S13] Verein Deutscher Ingenieure (VDI), 2026.** *VDI 2700 Blatt 4 — Ladungssicherung auf Straßenfahrzeugen; Lastverteilungsplan*, 2026-01. 도로차량 하중 분배 계획과 축 하중 조건을 다룬다. 전체 표준은 유료다.  
URL: https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-2700-blatt-4-ladungssicherung-auf-strassenfahrzeugen-lastverteilungsplan

**[S14] European Parliament and Council, 2014.** *Directive 2014/47/EU on the technical roadside inspection of the roadworthiness of commercial vehicles circulating in the Union*, Annex III, cargo securing. 전방 0.8g, 측방·후방 0.5g 검사 기준을 포함한다.  
URL: https://eur-lex.europa.eu/eli/dir/2014/47/oj/eng

**[S15] Omnitracs, product documentation.** *Trailer Event History Report*. 트레일러 이벤트 날짜·시각·유형·위치·상태와 가능한 경우 tractor ID를 조회하는 보고서 설명. 공개 문서는 제품 기능 설명이며 고객 원시 데이터는 공개하지 않는다.  
URL: https://customer.omnitracs.com/help/ttracsWeb/help/en_US/Content/Reports/Trailer_Event_History_Report.htm

**[S16] Powerfleet, product documentation.** *Trailer Utilisation Report*. Days Connected, Assets Connected, Assets Connected %, Distance 등의 트레일러 활용 지표 설명. 실제 데이터는 고객 플랫폼에 있다.  
URL: https://knowledge.powerfleet.com/hc/en-us/articles/360052781212-Trailer-Utilisation-Report

**[S17] Samsara, developer documentation.** *Get Trailer Stats History*. 트레일러별 과거 GPS·온도·reefer 등 통계 조회 API. API 토큰과 Read Trailer Statistics 권한이 필요하다.  
URL: https://developers.samsara.com/reference/gettrailerstatshistory

**[S18] Samsara, support documentation.** *Asset Gateway Connection Status*. Trailer Asset Gateway의 Tethered/Untethered 상태와 연결 상태를 설명한다. 연결 상태는 설치된 케이블·전기 연결에 영향을 받는다.  
URL: https://kb.samsara.com/hc/en-us/articles/360004988171-Asset-Gateway-Connection-Status

**[S19] Schmitz Cargobull, product documentation.** *TrailerConnect*. 트레일러 위치, 상태, 텔레매틱스 데이터와 이벤트 이력 기능을 설명한다. 실제 데이터는 장비와 고객 서비스 접근 권한이 필요하다.  
URL: https://www.cargobull.com/en/services/telematics/trailerconnect

## 10. 권고와 근거 URL 대응표

| 권고 | 우리 시뮬레이터에 적용할 변경 | 근거 URL |
|---|---|---|
| R1. 트랙터와 트레일러 풀을 독립 변수로 둔다 | \(N_P\), \(N_T\) 별도 스윕. \(N_T/N_P\)는 결과 지표로만 유지 | https://truckingresearch.org/wp-content/uploads/2022/08/ATRI-Operational-Cost-of-Trucking-2022.pdf ; https://nacfe.org/wp-content/uploads/2020/09/FullAeroTrailorConfidenceReport2020.pdf ; https://tmc.trucking.org/sites/default/files/TMC_IR_2021_1_Next_Gen_Trailer_EXEC_SUM.pdf |
| R2. Tractor ID, Trailer ID, Load ID를 분리한다 | TDT/EQD 유사 구조와 freight/handling-unit 계층을 구현 | https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/lieferscheindaten/vda_4987___global_desadv/VDA4987T2GlobalDESADV_VDA3.0_VW4.0_EN.pdf ; https://ref.gs1.org/standards/epcis/2.0.0/ |
| R3. 사전 적재·하역·빈 체류·정비를 별도 상태로 기록한다 | preload start부터 empty-ready까지 trailer occupancy 계산, 노드별 상태 재고 수지 | https://www.vda.de/dam/jcr%3A0fc577b6-9b1e-4f97-a79e-50c04420d553/VDA-5007-DE-Leitfaden-zum-Behaeltermanagement-V3p0-2017-07.pdf ; https://www.uspsoig.gov/sites/default/files/reports/2023-01/20-234-R21.pdf ; https://tmc.trucking.org/sites/default/files/TMC_IR_2021_1_Next_Gen_Trailer_EXEC_SUM.pdf |
| R4. 정차마다 적재 물리 제약을 재검사한다 | 중량·부피·축 하중·화물 고정·트랙터-트레일러 연결 호환성 확인 | https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-2700-blatt-4-ladungssicherung-auf-strassenfahrzeugen-lastverteilungsplan ; https://eur-lex.europa.eu/eli/dir/2014/47/oj/eng ; https://unece.org/fileadmin/DAM/trans/main/wp29/wp29regs/2015/R055r1e.pdf |
| R5. trailer-wait와 trailer-days per move를 함께 측정한다 | \(W_T\), \(W_{\text{rate}}\), \(TDPM_{\text{pool}}\), \(TDPM_{\text{cycle}}\) 보고 | https://www.uspsoig.gov/reports/audit-reports/assessment-us-postal-services-leased-trailers ; https://truckingresearch.org/wp-content/uploads/2022/08/ATRI-Operational-Cost-of-Trucking-2022.pdf ; https://www.mdpi.com/2305-6290/10/9/213 |
| R6. 공개 자료는 외부 plausibility check로만 사용한다 | DT-CARGO는 트랙터 주행 검증에, YMS·벤더 문서는 이벤트 스키마 검증에 사용하고, 별도 내부 원시 로그를 계측 | https://zenodo.org/records/7599687 ; https://www.chattapwu.org/PDFs/VOA_Manual.pdf ; https://customer.omnitracs.com/help/ttracsWeb/help/en_US/Content/Reports/Trailer_Event_History_Report.htm ; https://developers.samsara.com/reference/gettrailerstatshistory |

**최종 판단:** 트레일러 풀을 트랙터 대수와 별도로 모델링할 실무 근거는 충분하다. 하지만 공개 근거는 보편적인 최적 비율이나 trailer-days per move를 제공하지 않는다. 가장 재현 가능한 접근은 자동차 업계의 분리된 식별 구조를 채택하고, 사전 적재부터 재사용 가능 상태까지 트레일러의 실제 점유 이벤트를 계측한 뒤, 트랙터 대기시간과 trailer-days per move를 같은 paired-seed 실험에서 비교하는 것이다.
