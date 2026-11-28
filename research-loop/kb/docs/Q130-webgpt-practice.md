---
id: Q130-webgpt-practice
question_id: Q130
domain: logistics
source: webgpt-practice
title: 컨트롤 타워의 예외 우선순위 — 생산 연속성과 운임이 같이 뜰 때
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q130 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q130 · 물류 관제탑의 동시 예외 우선순위: 현장 실무 · 표준 · 벤더

작성 기준일: 2026-11-29  
대상: 자동차 부품 인바운드 물류의 4PL/Control Tower, OEM·공급업체·운송사 운영, 운송비와 생산 연속성 사이의 의사결정  
기존 조사와의 관계: 같은 저장소의 research-loop/results/Q130/webgpt.md를 먼저 읽었다. 그 문서에서 이미 다룬 CEVA, Shippeo/Renault, Bosch ProveIT, Ford CSR, KIRCHHOFF, Kongsberg 등의 일반 사례를 반복하지 않고, IATF·VDA·Odette·VDI·SEMI·ASTM, Oracle·project44·FourKites, 4flow 사례, 공급업체 매뉴얼을 중심으로 확장한다.

## 0. 요약과 판정

### 0.1 질문에 대한 직접 답

**자동차 인바운드 물류에서 생산 연속성과 운임이 충돌할 때 적용되는, 업계 공통의 단일 수치 우선순위 공식은 공개 자료에서 찾지 못했다.**

공개된 현장 자료에서 확인되는 운영 형태는 대체로 다음의 조합이다.

1. **예외 탐지·분류:** 예정/실제 운송 이벤트, ETA, 배송 일정, ASN, 재고 및 생산계획의 차이를 규칙으로 감지한다.
2. **긴급도·영향도 분류:** Normal/High/Hot, 경고/오류, 고객 영향, 생산 차질, 재고 부족 위험 등으로 사람의 주의를 배분한다.
3. **계약·책임 확인:** 공급업체 귀책인지, 고객 지시인지, 운송사 귀책인지에 따라 프리미엄 운송의 승인과 비용 부담을 나눈다.
4. **운송 실행 최적화:** 운송사별 운임, 서비스 수준, 운송시간, 차량 용량과 가용성을 비교해 운송사를 배정하거나 경로를 바꾼다.
5. **사람의 에스컬레이션:** 공장 자재 담당, 구매, 4PL T-Desk, 운송사, 공급업체가 정해진 책임과 승인권에 따라 대응한다.
6. **사후 KPI 평가:** 배송 정확도, ASN, 생산 차질, 프리미엄 운송, 공급업체 협력도 등을 월간·분기별로 평가한다.

이 구조는 4flow의 자동차 4PL 전환 사례, IATF 16949의 공급업체 모니터링, Odette의 공급업체·LSP KPI, Henniges와 AGC의 공급업체 평가표, Oracle TMS의 운송사 용량 배정 규칙, project44와 FourKites의 예외 관리 문서에서 각각 확인된다. [S01][S05][S09][S10][S19][S21][S23][S27][S28]

따라서 실무적으로는 **예외의 주의 우선순위(queue priority)** 와 **실제 운송 행동의 경제적 선택(action selection)** 을 분리해야 한다. 예외를 먼저 보게 만드는 순위가 곧바로 긴급운송 실행 명령이 되어서는 안 된다.

### 0.2 확인된 것과 확인되지 않은 것

| 판정 | 내용 |
|---|---|
| 확립된 사실 | IATF, VDA, Odette, VDI 등의 문서는 공급업체 성과, 물류 프로세스, 위험관리, 운송 이벤트 및 KPI 정의를 제공한다. [S05-S18] |
| 확립된 사실 | 일부 TMS는 운송사 선택 비용 차이와 차량 용량 부족을 이용한 가중 순위를 실제로 사용한다. [S19] |
| 확립된 사실 | 상용 관제 플랫폼은 규칙 우선순위, 사용자 지정 사건 우선순위, 재고 부족 위험, 고객/매출 영향 등을 제공한다. [S21-S23] |
| 확립된 사실 | 공급업체 매뉴얼과 계약은 프리미엄 운송비의 귀책·승인·차감 규칙을 구체적으로 정한다. [S25-S27] |
| 공통 관행 | 생산 차질·배송 일정·고객 영향이 일반 운송비 절감보다 높은 수준으로 에스컬레이션되는 경우가 있다. 다만 적용 기준과 권한은 회사·계약마다 다르다. [S01][S25-S27] |
| 논쟁/비표준 | 생산중단 비용과 프리미엄 운송비를 하나의 가중합으로 계산하는 것이 업계 공통 표준이라는 근거는 찾지 못했다. |
| not found | BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 각각의 현재 공장별 프리미엄 운송 승인 임계값과 예외 우선순위 산식. |
| not found | 업계 공통의 “라인 정지 1분당 비용”, “허용 가능한 긴급운송비/정지비 비율”, “ETA가 몇 분 늦으면 무조건 특송” 같은 보편적 숫자. |

### 0.3 이 보고서의 핵심 권고

우리 시뮬레이터는 예외별 단독 점수로 차량을 하나씩 배정하기보다, **동시에 발생한 예외 전체와 공유 차량·도크·운전시간 제약을 함께 놓고, 각 실행안과 대기안의 전체 장부 차이를 비교**해야 한다.

\[
\text{NetBenefit}(a)
=
C(\text{hold}\mid I_t)-C(a\mid I_t)
\]

여기서 \(I_t\)는 결정 시점까지 관측된 정보, \(a\)는 실행 가능한 공동 운송계획이다. NetBenefit가 양수이면 그 계획이 예상 총비용을 낮춘다. 단, 고객 계약이나 안전·법규가 생산 연속성을 절대 조건으로 정하면 먼저 제약조건으로 처리해야 한다.

---

## 1. 운영상 의사결정의 정의

### 1.1 예외와 우선순위를 분리한다

이 보고서에서 **예외(exception)** 는 다음 중 하나가 계획과 다르거나, 계획대로 진행되지 않을 가능성이 충분히 높아진 사건을 말한다.

- 공급업체 출하 예정시간 또는 실제 출하시간의 이탈
- 픽업 누락, 운송 중 지연, ETA 변경
- ASN 누락·수량 불일치
- 차량·운전사·운송사 용량 부족
- 도크·입고 시간창·통관·경로 제약
- 생산계획 변경 또는 공급업체 생산능력 부족
- 예상 재고가 다음 생산 배치의 요구량 아래로 떨어질 위험

**예외 우선순위**는 사람이 어떤 사건을 먼저 검토하고 에스컬레이션할지를 정하는 값이다. **운송 행동의 우선순위**는 어떤 화물·공장·경로에 제한된 차량을 실제로 배정할지 정하는 값이다. 둘은 같지 않다.

예를 들어 project44는 규칙의 우선순위를 순서대로 평가하고, 여러 규칙에 동시에 해당하면 가장 높은 우선순위 규칙으로 사건을 생성하는 동작을 설명한다. 이 기능은 사건 분류의 충돌을 해결하는 것이지, 두 화물의 생산중단 비용과 운임을 계산하는 최적화는 아니다. [S21]

FourKites는 재고 부족 위험을 매출 영향과 고객 등급으로 평가하고 재고 이동·공급업체 긴급운송·경로 변경을 권고한다고 설명한다. 그러나 공개 문서에는 그 점수의 산식이나 가중치가 공개되어 있지 않다. [S23]

### 1.2 결정 시점에 사용할 수 있는 정보

결정 시각을 \(t\)라고 할 때, 의사결정에 사용할 수 있는 것은 **시각 \(t\)까지 시스템에 도착해 알려진 정보**뿐이다. 나중에 확인된 실제 도착시간을 과거 결정에 사용하면 미래정보 누출이다.

| 정보 영역 | 결정 시점에 필요한 값 | 공개 표준·제품 근거 |
|---|---|---|
| 생산 요구 | 공장, 품목, BOM, 작업지시 수량, 릴리스 시각, 납기, 다음 배치 시작 조건 | IATF 공급업체 모니터링, Odette LK03, 4flow 사례 [S01][S05][S10] |
| 재고 | 현재고, 예약/할당량, 품질 보류량, 예정 입고, 공급업체 재고 또는 VMI min/max | Odette LK03, Odette VMI 및 공급망 메시지 [S10][S12] |
| 출하 | 예정 픽업, 실제 픽업, ASN 수량, 포장·중량·부피, 출하 장소 | VDA·Odette EDI, 4flow TMS 사례 [S01][S16][S17] |
| 운송 | 운송사, 차량 종류, 용량, 경로, 예정·실제 이벤트, ETA, 위치, 도크 예약 | VDA 4933/4945 계열, Odette OM41, GS1 EPCIS, FourKites [S16][S18][S23] |
| 운송비 | 표준 운임, 긴급 운임, 운송사별 견적, 거리·시간·장비별 비용, 추가 서비스 비용 | Oracle OTM, 4flow 사례 [S01][S19] |
| 실행 가능성 | 차량 가용성, 운전·휴식 규칙, 용량, 도크, 공급업체 출하 가능시각, 고객 승인 | TMS 및 계약·공급업체 매뉴얼 [S01][S25-S27] |
| 귀책·승인 | 공급업체/운송사/고객 귀책, 긴급운송 승인자, 비용 부담 주체 | Toyota 계약, Henniges·AGC 매뉴얼 [S25-S27] |
| 정보 품질 | 이벤트 발생시각, 시스템 수신시각, ETA 신뢰도, 마지막 갱신시각 | GS1 EPCIS 2.0.1, Odette Track & Trace [S12][S18] |

GS1 EPCIS는 이벤트의 발생시각(eventTime)과 저장소가 기록한 시각(recordTime)을 구분한다. 재현 가능한 결정 실험에서는 recordTime이 결정 시각보다 늦은 이벤트를 해당 결정의 입력에서 제외해야 한다. [S18]

### 1.3 자동차 생산에서 중요한 파생량: 다음 배치가 실제로 시작 가능한가

단순히 품목 하나의 재고가 낮다는 이유만으로 긴급운송을 실행하면 안 된다. 우리 시뮬레이터에서는 생산 배치가 시작되려면 모든 필수 부품이 동시에 있어야 한다. 따라서 예외의 가치는 “이 화물이 도착하면 다음 배치가 시작 가능한가?”로 평가해야 한다.

배치 \(b\), 공장 \(p\), 필수 품목 집합 \(K_b\)에 대해:

\[
\operatorname{KitReady}_{p,b}(t)
=
\prod_{k\in K_b}
\mathbf{1}\left[I_{p,k}(t^-)\ge q_{b,k}\right]
\]

- \(I_{p,k}(t^-)\): 시각 \(t\) 직전 공장 \(p\)에서 사용할 수 있는 품목 \(k\)의 재고
- \(q_{b,k}\): 배치 \(b\)가 필요로 하는 품목 \(k\)의 수량
- \(\mathbf{1}[\cdot]\): 조건이 참이면 1, 아니면 0

이 식은 우리 시뮬레이터의 배치 시작 조건을 표현한 모델 정의이지, VDA나 ISO가 규정한 공식은 아니다.

품목별 다음 부족 시각은 다음처럼 정의할 수 있다.

\[
\tau_{p,k}(t)
=
\min\{\tau\ge t:
\text{시각 }\tau\text{에 예정된 배치 중 품목 }k\text{ 부족으로 시작할 수 없는 배치가 존재}\}
\]

여기서 미래 재고는 시각 \(t\)에 이미 알려진 예정 입고와 생산 소비만 반영한다. 이산 배치 모델에서는 평균 시간당 소비량보다 실제 BOM·배치 시작 조건을 이용하는 편이 정확하다.

---

## 2. 현장 4PL 운영 사례와 역할 분리

### 2.1 자동차 4PL 전환 사례

H. Döner, Ö. Vayvay, P. Vardarlıer, Z. T. Kalender (2025), “Logistics operations management in the Industry 4.0 era: a case study for transition of an automotive company’s operations to fourth-party logistics structure,” *Transport*, 40(3), 280–296, DOI 10.3846/transport.2025.22869. [S01]

이 연구는 자동차 공급업체의 4PL 전환 사례를 분석한다. 사례에서 4PL은 단순 운송사가 아니라 운송 주문, 운송사 선정, 적재·경로, 비용, 예외 처리를 조정하는 관리 주체다. 그러나 운송사 계약과 에스컬레이션·위기관리의 책임은 고객사 중앙 구매조직과 분리되어 있다. [S01]

| 주체 | 사례에서 설명된 역할 |
|---|---|
| 4PL T-Desk | 운송 주문 관리, 운송사 입찰·배정, 운송 실행 모니터링, 예외 처리 |
| 고객사 중앙 구매조직 | 운송사 계약, 운송사 에스컬레이션, 위기관리 지원 |
| 공급업체 | 운송 주문 확인·수정, 픽업 준비, 지연·문제 통보 |
| 운송사 | 픽업·운송·납품, 이벤트·상태 보고 |
| 고객 공장 | 생산·자재 정보, 입고 및 공급계획, 특별운송 관련 현장 판단 |

이 사례에서 표준 운송 주문의 약 90%는 기존 계약 운송사에 자동 배정되고, 비표준 주문 약 10%는 별도 입찰·협상으로 처리된다. 운송사는 서비스 수준과 가격을 비교해 선택한다. 이는 표준 흐름과 예외 흐름을 분리하는 실제 운영 예다. 다만 동시 예외의 생산중단 비용과 긴급운임을 결합하는 공개 산식은 제시되지 않는다. [S01]

사례의 주문·배정 절차에는 픽업 2일 전 주문 마감, 주문 접수 후 5시간 이내 운송사 입찰, 픽업 2일 전 16시까지 배정이라는 시간 기준이 포함된다. 이 수치는 해당 회사의 사례 절차이지 업계 공통 SLA가 아니다. [S01]

### 2.2 사례의 성과와 전이 한계

논문은 다음 수치를 보고한다. [S01]

| 수치 | 사례 보고 |
|---|---:|
| 운송관리 시스템 전환 기간 | 5개월 |
| 사례 기업의 2017년 운송비 지출 | 약 1억 3,500만 유로 |
| 유럽 사업장 | 약 70곳 |
| 부분 적재 운송 사례의 운송기간 | 9일에서 7일로 단축 |
| 전사 비용 절감 보고 | 약 10% |
| 터키 지사의 첫해 절감 보고 | 243,311유로 |

이 수치는 단일 기업의 4PL/TMS 전환 사례다. 비용 절감은 운송 주문 통합, 운송사 선정, 적재율·네트워크 개선을 포함한다. 따라서 10%를 “긴급운송을 생산중단 비용과 비교해 최적화하면 기대할 수 있는 절감률”로 사용해서는 안 된다. 공개된 원시 운송 주문·운임·생산 데이터도 제공되지 않는다. [S01]

### 2.3 관제탑 제품군의 구조 차이

Nucleus Research의 2025 Control Tower Technology Value Matrix는 관제탑 제품군을 가시성 중심의 기존 시스템 위 오버레이 방식과 계획·실행 시스템에 통합된 방식으로 구분해 설명한다. 제품마다 이벤트 가시성, 분석, 계획, 실행 자동화의 범위가 다르므로 “control tower”라는 명칭만으로 자동 배차·승인 권한을 가정할 수 없다. [S02]

---

## 3. 산업 표준·가이드라인

### 3.1 ISO 22301 및 ISO/TS 22318: 공급망 연속성

- ISO 22301:2019, *Security and resilience — Business continuity management systems — Requirements*. [S03]
- ISO/TS 22318:2021, *Security and resilience — Business continuity management systems — Guidelines for supply chain continuity*. [S04]

ISO 22301은 조직의 업무연속성 관리체계를 다루고, ISO/TS 22318은 공급망 연속성 관리 지침을 제공한다. 공급망 중단 위험, 공급업체 의존성, 대응계획, 대체 공급경로 등을 설계하는 근거로 쓸 수 있다. 그러나 두 문서는 자동차 인바운드 트럭의 실시간 우선순위나 생산중단 비용 대 긴급운임의 가중치를 정하지 않는다. [S03][S04]

### 3.2 IEC 31010: 위험평가 기법

IEC 31010:2019, *Risk management — Risk assessment techniques*. [S05]

이 문서는 위험평가 기법의 선택·적용을 다룬다. 가능성, 결과, 불확실성 등을 평가할 수 있는 여러 기법을 제공하지만 자동차 물류 예외에 대한 단일 점수, 고정 임계값 또는 운임 승인 규칙을 강제하지 않는다. 위험 매트릭스나 FMEA를 실시간 배차 점수로 그대로 옮기는 것은 표준의 요구가 아니다. [S05]

### 3.3 IATF 16949: 공급업체 모니터링의 최소 지표

IATF 16949:2016 Sanctioned Interpretation 19, 조항 8.4.2.4 Supplier monitoring. 공식 통합 문서: 2024년 11월판. [S06]

SI 19는 최소한 다음 공급업체 성과지표를 모니터링하도록 설명한다.

- 공급된 제품의 요구사항 적합성
- 입고 공장의 고객 차질(customer disruptions), yard hold 및 stop ship 포함
- 배송 일정 성과

중요한 버전 주의사항: 같은 SI 19의 문서에는 과거 목록의 “프리미엄 운송 발생 건수”가 취소선으로 표시되어 있다. 변경 근거는 프리미엄 운송이 고객만족 요구사항에 이미 포함되며, 공급업체의 프리미엄 운송 발생 건수를 측정하는 것은 조직의 품질경영시스템 범위 밖의 내부 공급업체 성과지표라는 취지다. 따라서 프리미엄 운송 발생 건수를 IATF의 현행 모든 공급업체에 대한 필수 최소지표라고 단정하면 안 된다. 고객별 요구사항이나 회사 자체 공급업체 평가표에서 별도로 관리할 수 있다. [S06]

IATF의 공급망 비상계획 관련 해석은 계획의 효과를 주기적으로 시험하는 것(예: 시뮬레이션), 고객 차질 위험에 맞춘 시험, 계획의 검토·통보·교육을 다룬다. 이는 시뮬레이터를 단순 비용 최적화가 아니라 비상계획 검증에도 사용할 수 있다는 근거다. [S06]

### 3.4 VDA 6.8: Supply Chain Process Audit

VDA 6.8, *Supply Chain Process Audit*, 최종판은 2024년 12월 발행되었다. [S07]

VDA 6.8은 공급망 물류 프로세스의 성숙도·적합성을 감사하는 체계다. 공급업체와 물류 프로세스가 안정적으로 운영되는지 평가하는 데 적합하지만, 동시 운송 예외의 실시간 배차 점수는 아니다. [S07]

공개된 초기 Yellow Volume(2024년 5월 공개본)에서는 질문별 점수 10/8/6/4/0, 전체 획득점수 비율, A/B/C 분류, 중요 질문으로 구성된 별도 critical path 및 하향 판정 규칙을 볼 수 있다. 초기 공개본의 전체 점수는 다음 형태다. [S08]

\[
E_{\mathrm{pot}}
=
\frac{\sum_i p_i}{\sum_i p_{i,\max}}\times100
\]

- \(p_i\): 질문 \(i\)에서 획득한 점수
- \(p_{i,\max}\): 질문 \(i\)의 최대 점수

초기 공개본의 등급은 A: 90% 이상, B: 80% 이상 90% 미만, C: 80% 미만으로 제시된다. 단, 이 자료는 2024년 5월의 초기 공개본이며 최종판은 2024년 12월 발행되었다. 최종판의 세부 점수표를 공개 전문으로 대조하지 못했으므로, 이 수치를 최종판의 확정 기준이라고 단정하지 않는다. [S07][S08]

### 3.5 AIAG/Odette MMOG/LE: 버전 7 주의

MMOG/LE는 자동차 공급망의 자재관리·물류관리 프로세스 성숙도를 평가하고 개선계획을 세우는 업계 도구다. 이는 실시간 사건 큐의 순위 알고리즘이 아니다. [S09]

2026년 11월 2일 Version 7 출시가 AIAG의 공개 행사 자료에 나타난다. 따라서 Version 6 소개서의 점수 기준을 Version 7에 그대로 적용하면 안 된다. Version 7의 전체 기준표와 공식 수치 판정 규칙은 공개 1차 자료에서 확인하지 못했다. [S09]

### 3.6 Odette LK03: 공급업체 KPI

Odette/AIAG, *Key Performance Indicators for Automotive Supply Chain Management*, LK03, Version 2.01, 2020년 5월. [S10]

LK03은 공급업체와 고객 간 자동차 공급망 KPI를 공통 정의로 정리한다. 생산 차질을 포함하지만, 운송사 배차 최적화 산식은 아니다.

주요 지표는 다음과 같다.

- Delivery Accuracy
- Advanced Shipping Notice (ASN) Performance
- Material Handling and Identification
- Production Disruptions
- Supplier Cooperation

**Delivery Accuracy**는 단순히 작업지시 한 건의 OTIF를 세는 방식이 아니다. 고객이 정한 일정의 측정 기간별로 약속된 시간과 수량이 맞았는지 평가한다. 개념식은 다음과 같다. [S10]

\[
DA =
100\times
\frac{N_{\mathrm{OK}}}{N_{\mathrm{relevant}}}
\]

- \(N_{\mathrm{OK}}\): 해당 측정 기간에 시간과 수량 요구사항을 모두 만족한 기간 수
- \(N_{\mathrm{relevant}}\): 평가 대상이 되는 전체 측정 기간 수
- \(DA\): 배송 정확도(%)

LK03의 중요한 운영 규칙은 부족 배송이나 미납으로 생긴 backlog가 다음 측정 기간에도 남으면 그 기간 역시 정확하지 않은 것으로 처리한다는 점이다. 초과 배송도 해당 측정 기간에 영향을 준다. VMI는 일반적인 배송 시각 대신 합의된 최소·최대 재고 범위가 측정 기준이 될 수 있다. [S10]

이는 우리 시뮬레이터의 종료 시점 문제와 연결된다. 미완료·지연 작업지시가 시뮬레이션 종료 시점에 남았다는 이유만으로 지각 노출을 0으로 만드는 방식은 LK03의 기간별 backlog 처리와 맞지 않는다.

LK03의 예시 scorecard 가중치는 다음과 같다. 이것은 고객이 사용할 수 있는 예시이지 업계 전체의 의무 가중치는 아니다. [S10]

| 영역 | 예시 가중치 |
|---|---:|
| Delivery Accuracy | 40% |
| ASN Performance | 30% |
| Material Handling and Identification | 15% |
| Production Disruptions | 10% |
| Supplier Cooperation | 5% |

Production Disruptions는 필요한 부품이 없어 생산계획 변경, 미완성 생산량, 라인 정지 등이 발생하는 경우를 다룬다. 그러나 이 지침은 라인 정지 1분당 금액이나 프리미엄 운송 승인 비용을 공통 수치로 정하지 않는다. [S10]

### 3.7 Odette LK02: 운송사·LSP KPI

Odette, *Key Performance Indicators for LSPs*, LK02, Version 1.0, 2007년 9월. [S11]

LK02는 운송사·물류서비스 제공업체의 서비스 KPI를 다룬다. 이 문서는 오래된 공개 가이드이므로 현재 모든 OEM 계약의 목표치라고 보면 안 된다.

대표 지표와 개념식은 다음과 같다.

\[
ArrivalPrecision =
100\times
\frac{\text{합의된 시간창 안에 도착한 건수}}
{\text{전체 도착 건수}}
\]

\[
LateAlert =
100\times
\frac{\text{지연 도착 전에 통보한 지연 건수}}
{\text{전체 지연 도착 건수}}
\]

\[
FillRate =
100\times
\frac{\text{실제 적재된 용량}}
{\text{합의된 가용 용량}}
\]

이 문서의 예시에는 Arrival Precision 목표 99.9%, Late Delivery Alert 목표 100%, Fill Rate 목표 85%가 나타난다. 예시 실적은 각각 99%, 94/157(약 60%), 75%다. 이는 2007년 가이드의 계산 예시이지 현재 자동차 업계의 평균이나 보편적 목표치가 아니다. 목표는 고객과 운송사 간 서비스 수준 합의에 따라 정해야 한다. [S11]

이 KPI는 운송사가 늦게 도착했는지뿐 아니라 **늦을 것을 미리 통보했는지**를 별도 계측한다. 우리 모델에서도 실제 지연과 지연 조기통보를 별도 KPI로 기록하는 것이 적절하다.

### 3.8 Odette의 최신 데이터 교환 지침

Odette의 공개 자료 목록에는 자동차 인바운드 물류에서 사용할 수 있는 EDI/API가 정리되어 있다. [S12]

| 메시지/가이드 | 역할 | 공개 목록의 버전·시점 |
|---|---|---|
| OA02 Automotive Supply Chain API for Transport Track & Trace | 운송 과정의 REST API 데이터 모델·기능 | Version 1.0, 2021년 9월 |
| JM01 DELFOR | 자동차 납품 예측·일정 | Version 2025, 2026년 2월 |
| JM02 DELJIT | 자동차 JIT 납품 지시 | Version 2025, 2026년 2월 |
| JM03 DESADV | 출하 통지(ASN) | Version 2025, 2026년 2월 |
| JM05 RECADV | 입고 통지 | Version 2025, 2026년 2월 |
| JM08 INVRPT | 재고 보고 | Version 2025, 2026년 2월 |
| OM41 IFTSTA | 운송 상태 보고 | Version 2.2, 2026년 2월 |
| OM45 | 물류 편차 보고 | Version 1.0, 2021년 5월 |
| OM46 | 배송 정확도 보고 | Version 1.0, 2021년 5월 |

Odette의 OM45/OM46은 고객이 물류 편차와 배송 정확도 결과를 공급업체에 전자적으로 전달하는 방식이다. LK03은 고객이 각 배송 또는 편차 직후 보고를 전달하는 방향을 권고한다. [S10][S12]

Odette에는 공급업체의 계획·실제 생산능력을 점검하는 LG11 Production Capacity Assessment Tool과 공급망 위험관리 가이드 LG10도 있다. 이는 공급업체의 생산능력 부족을 배송 지연이 발생하기 전에 감지하는 데 더 직접적으로 맞는다. [S12]

Odette의 자료는 무료 로그인·등록 후 다운로드 가능한 항목이 많다. 무제한 공개 전문이나 오픈소스 라이선스와는 다르므로, 다운로드 조건과 문서별 사용권을 확인해야 한다. [S12]

### 3.9 VDI: 물류 KPI·관제·공급망 위험

| 지침 | 적용 범위 | 이 질문과의 관계 |
|---|---|---|
| VDI 4400 | 조달·생산·유통 물류의 성과지표 | 배송일 편차, 수량 편차, 조달 물류비 등 KPI 구조 |
| VDI 4493 | Intralogistics Control Centre | 물류 관제센터를 시각화에서 자원·KPI 감시, 계획·제어로 단계적으로 발전시키는 지침 |
| VDI 4498 Blatt 2 | Supply Chain Management — Risk Management in the Supply Chain | 공급망 위험 식별·평가·대응, 공급업체·물류사·고객 간 조정 |

VDI 4493은 내부물류 관제센터를 대상으로 하므로 공장 간 트럭 배차에 그대로 적용되는 표준은 아니다. 다만 관제 기능을 시각화, 성과·자원 감시, 계획·제어로 단계화하는 운영 설계 참고자료다. VDI 4400의 공개 자료만으로 세부 KPI의 모든 계산식과 벤치마크 수치를 확인하지 못했으며, 전문은 유료다. VDI 4498 Blatt 2 역시 공급망 위험관리 지침이지 동시 예외의 운임·생산비 가중치를 정하는 공식은 아니다. [S13][S14][S15]

### 3.10 SEMI·ASTM·SAE의 범위

- **SEMI E41 Exception Management:** 반도체 제조장비의 예외관리와 관련된 문서지만 SEMI 카탈로그에서 inactive로 표시된다. 자동차 부품 인바운드 트럭의 생산중단·운임 우선순위 기준으로 적용할 수 없다. [S35]
- **ASTM F49:** ASTM F49는 공급망 디지털 정보의 공유·사용을 다루는 표준화 위원회다. 이번 공개 조사에서 생산중단 비용과 프리미엄 운임을 비교하는 직접 적용 ASTM 표준·우선순위 산식은 찾지 못했다(not found). [S36]
- **SAE:** 공개 검색 범위에서 자동차 인바운드 물류의 동시 예외를 생산중단 비용과 프리미엄 운임으로 비교하는 직접 적용 표준은 찾지 못했다(not found).

---

## 4. 실제 운송 데이터 표준: 결정 시점의 입력을 어떻게 확보하는가

### 4.1 VDA EDI

VDA의 EDI 권고 목록과 Volkswagen Group의 공급업체 EDI 자료에서 확인되는 대표 메시지는 다음과 같다. [S16][S17]

| 메시지 | 일반적인 목적 |
|---|---|
| VDA 4984 | 납품 일정/DELFOR |
| VDA 4985 | JIT 납품 지시/DELJIT |
| VDA 4986 | JIS 납품 지시 |
| VDA 4987 | 출하 통지/ASN/DESADV |
| VDA 4933 | 운송 주문 |
| VDA 4945 | 운송 상태/IFTSTA |
| VDA 4990 | 재고 보고 |

VDA 목록에는 과거 VDA 4905·4913과 같은 메시지가 더 이상 권고되지 않지만 일부 업무에서 여전히 사용되는 상황도 나타난다. 이는 현장 데이터 인터페이스가 최신 권고만으로 정리되지 않고 구형 메시지와 신형 메시지가 공존한다는 점을 보여준다. [S16]

Volkswagen Group 공급업체 EDI 자료에도 운송 주문·출하 통지·운송 상태와 관련된 가이드가 게시되어 있다. 이는 OEM별로 메시지 버전과 공급업체 온보딩 요건을 별도로 확인해야 한다는 뜻이다. [S17]

### 4.2 GS1 EPCIS 2.0.1

GS1 EPCIS 2.0.1은 공급망 이벤트의 발생시각, 기록시각, 위치, 업무 단계, 상태, 출발·도착 대상, 수량 및 센서 정보를 교환하는 표준이다. [S18]

우리 시뮬레이터에서 중요한 필드는 다음과 같다.

- eventTime: 실제 이벤트가 발생한 시각
- recordTime: 이벤트가 시스템에 기록된 시각
- readPoint / bizLocation: 이벤트가 발생한 위치 또는 사업장
- bizStep: 출하, 운송, 입고 등 업무 단계
- disposition: 이벤트 이후 객체의 상태
- sourceList / destinationList: 출발·도착 관련 주체
- quantityList: 수량
- sensorElementList: 센서 데이터

실험 시점 \(t\)의 입력으로 사용할 이벤트는 recordTime \(\le t\)인 것으로 제한한다. eventTime이 과거여도 recordTime이 결정 시점 이후라면 당시에는 알 수 없었던 정보이므로 제외한다. 이는 과거 결정의 재현성과 미래정보 누출 방지에 중요하다. [S18]

---

## 5. 상용 TMS·Control Tower의 실제 우선순위 방법

### 5.1 Oracle Transportation Management: 운송사 용량 부족 시 비용 차이 기반 가중 순위

Oracle Transportation Management 26c 문서에는 운송사별 요금 차이와 가용 용량을 반영해 화물 배정 순서를 정하는 Carrier Capacity Weighting Factor가 설명되어 있다. 이 보고서에서 확인한 가장 명시적인 벤더 제공 수치 순위 공식이다. [S19]

화물 \(i\)에 대해 실행 가능한 운송사 옵션의 비용을 낮은 순서로 \(c_{i,1},c_{i,2},c_{i,3}\)라 하자. Oracle 문서의 가중 순위 개념은 다음과 같이 쓸 수 있다.

\[
WR_i =
\alpha(c_{i,2}-c_{i,1})
+
(1-\alpha)(c_{i,3}-c_{i,2})
\]

- \(WR_i\): 화물 \(i\)의 가중 순위
- \(c_{i,1}\): 가장 저렴한 실행 가능 운송사 옵션의 비용
- \(c_{i,2}\): 두 번째로 저렴한 옵션의 비용
- \(c_{i,3}\): 세 번째로 저렴한 옵션의 비용
- \(\alpha\): Carrier Capacity Weighting Factor, 0과 1 사이의 설정값

Oracle의 문서 예시는 다음과 같다. [S19]

| 화물 | 운송사 1 비용 | 운송사 2 비용 | 운송사 3 비용 |
|---|---:|---:|---:|
| A | 500 | 600 | 1,000 |
| B | 100 | 500 | 700 |

\(\alpha=0.7\)이면:

\[
WR_A=0.7(600-500)+0.3(1000-600)=190
\]

\[
WR_B=0.7(500-100)+0.3(700-500)=340
\]

이 경우 B가 먼저 배정된다. \(\alpha=0.3\)으로 바꾸면 A의 순위가 더 높아진다. 즉, 운송사 용량이 제한될 때 어떤 화물에 희소한 운송사 선택권을 먼저 배분할지 운송사 간 비용 차이로 조정하는 방식이다. [S19]

**한계:** 이 공식에는 공장 재고, 다음 배치 시작 가능성, 라인 정지 비용, 작업지시 지각 비용이 직접 들어 있지 않다. 따라서 우리에게는 운송사 선택/용량 배분 비교 기준으로 유용하지만, 생산 연속성 대 운임의 완전한 통합 목적함수는 아니다.

Oracle은 장비가 부족할 때 shipment priority, weight, volume, ERU 등 shipment preference criteria를 사용할 수 있는 설정도 제공한다. 이것 역시 운송 용량 배분의 기준이지 공장 생산중단 비용의 산식은 아니다. [S20]

### 5.2 project44: 규칙 순서와 사용자 지정 사건 우선순위

project44의 Proactive Exception Management 문서에 따르면 Shipment Rules는 우선순위 순서로 평가된다. 하나의 화물이 여러 규칙에 동시에 해당하면 가장 높은 우선순위의 규칙에 따라 사건을 생성한다. [S21]

이 방식의 장점:
- 동일한 이벤트가 여러 예외 유형으로 중복 생성되는 것을 줄일 수 있다.
- 고객별 규칙을 운영자가 명시적으로 통제할 수 있다.
- 규칙별 사건 수를 사전에 살펴 알림 폭주를 조정할 수 있다.

한계:
- 가장 높은 규칙 하나만 사건화하면 두 번째로 중요한 원인이 보이지 않을 수 있다.
- 규칙 순서가 생산중단의 경제적 영향이나 공유 차량의 기회비용을 자동 계산하지 않는다.
- 공개 문서에서 규칙 우선순위를 생산중단 비용과 운임으로 계산하는 공식은 찾지 못했다.

project44의 Cases 기능은 Normal/High 등의 사건 우선순위를 사용자에게 제공하고, 사용자가 사건 우선순위를 조정할 수 있게 한다. 이는 자동 경제 최적화보다 사람의 검토 순서를 관리하는 기능에 가깝다. [S22]

### 5.3 FourKites: 재고 부족 위험·매출 영향·고객 등급

FourKites의 Inventory Twin 및 Stockout Prevention 자료는 ERP/WMS의 재고, 주문, 운송 중 화물 및 수요 데이터를 결합해 재고 부족 위험을 예측하고, 매출 영향과 고객 등급을 기준으로 위험을 평가한다고 설명한다. 권고 행동에는 공급업체 긴급운송, 재고 이전, 경로 변경 등이 포함된다. [S23]

FourKites는 재고 부족을 7~14일 전에 예측할 수 있다고 제품 자료에서 주장한다. 이는 제품의 마케팅·기능 설명이지 독립적으로 검증된 정확도 벤치마크가 아니다. 공개된 산식, 가중치, 오차분포, 자동차 OEM별 성능 수치는 찾지 못했다. [S23]

FourKites API의 shipment priority 값은 Normal/High/Hot 등 사용자·고객 측에서 전달하는 우선순위 정보와 연결된다. 이를 제품의 재고 위험 점수와 같은 것으로 취급하면 안 된다. [S23]

**우리에게 주는 의미:** 매출 영향·고객 등급은 경영 보고와 고객 서비스 우선순위에는 쓸 수 있지만, 생산 라인에서 다음 배치가 실제로 시작 가능한지와는 다르다. BOM 전체의 재고와 생산 스케줄을 별도로 계산해야 한다.

### 5.4 시장 보고서의 시사점

Nucleus Research의 2025 Control Tower Technology Value Matrix는 관제탑 시장이 단일 제품 유형이 아니며, 가시성 오버레이형과 계획·실행 통합형 제품이 공존한다고 설명한다. 따라서 제품의 “AI prioritization”이라는 표현만 보고 실제 의사결정 권한, 입력 데이터, 자동 실행 범위를 가정해서는 안 된다. [S02]

---

## 6. OEM·Tier 1 공급업체의 프리미엄 운송 책임과 점수표

### 6.1 Henniges Automotive Supplier Quality Manual

Henniges Automotive의 2024년 Supplier Quality Manual은 공급업체 평가표에서 Premium Freight와 Customer Disruption을 별도 항목으로 둔다. 문서의 예시 점수표는 Premium Freight에 5점, Customer Disruption에 10점을 배정하고, 고객 차질이 발생하면 전체 점수표를 Red로 만드는 override 규칙을 설명한다. [S27]

이것은 단순 가중합만 사용하는 것이 아니라 **고객 차질을 aggregate score보다 우선하는 hard override로 취급하는 사례**다. 공급업체 개선계획의 우선순위는 점수뿐 아니라 부품의 중요도와 고객 품질 영향도 고려한다. 다만 이것은 Henniges가 자사 공급업체를 평가하는 매뉴얼이지 BMW·VW·Daimler의 공식 OEM 배차 알고리즘은 아니다. [S27]

### 6.2 AGC Automotive Americas Supplier Manual

AGC Automotive Americas의 2024년 공급업체 매뉴얼은 분기별 공급업체 scorecard의 예시를 제공한다. 전체 점수에서 Delivery Performance가 45%이고, Delivery Performance 내부에서는 문서 정확도 30%, 지연·부분 납품 40%, Premium Freight 30%로 구성된다. 품질과 다른 운영 지표도 별도 점수로 평가한다. [S28]

이 비율은 AGC의 공급업체 평가 방식이며 업계 표준 가중치가 아니다. 이 문서는 공급업체 귀책의 배송 문제로 발생한 긴급운송비를 공급업체 책임으로 처리할 수 있도록 하고, 귀책이 공급업체에 있지 않다고 판단하면 증빙과 함께 이의를 제기할 수 있게 한다. [S28]

### 6.3 Toyota Motor Engineering & Manufacturing North America와 Tesla의 계약 사례

SEC에 제출된 Toyota Motor Engineering & Manufacturing North America와 Tesla 간 2011년 계약 문서에는 배송 지연이 어느 당사자의 행위·누락으로 발생했는지에 따라 긴급운송비를 배분하는 조항이 포함된다. 공급업체 귀책으로 납품 실패가 예상되는 경우 공급업체가 신속한 운송을 선택하고 비용을 부담하는 내용이 있으며, 고객 측 원인인 경우 비용 부담을 달리 처리한다. [S29]

이는 Toyota의 모든 공급업체나 일본 Mikawa 공장에 적용되는 일반 규정이 아니라, 특정 북미 계약의 사례다. 하지만 실제 계약에서는 생산 연속성과 운송비의 충돌이 하나의 공통 경제식으로 해결되기보다 **귀책, 고객 지시, 승인, 비용 부담**으로 처리될 수 있음을 보여준다.

### 6.4 이 세 자료에서 얻는 실무 규칙

| 운영 질문 | 문서에서 확인되는 방식 | 우리 모델에 필요한 필드 |
|---|---|---|
| 누가 긴급운송을 승인하는가? | 고객 공장·고객 구매·4PL·공급업체의 계약상 권한에 따름 | 승인자, 승인시각, 승인상태 |
| 누가 운임을 부담하는가? | 귀책과 계약에 따라 공급업체/고객/운송사로 배분 | 원인코드, 책임주체, chargeback |
| 고객 차질은 단순 점수인가? | 일부 공급업체 scorecard에서는 Red override | 고객 차질 발생 여부, severity override |
| 프리미엄 운송은 KPI인가? | 회사별 scorecard에서는 포함할 수 있으나 IATF 최소지표로 일반화할 수 없음 | 프리미엄 운송 횟수·비용·귀책 별도 기록 |
| 운임을 절감하면 항상 좋은가? | 고객 차질과 공급업체 책임이 별도 판단됨 | 시스템 자원비용과 계약상 비용부담 분리 |

---

## 7. 현장 KPI와 계산식의 비교

아래 식은 각 문서의 정의를 수학 기호로 정리한 것이다. 서로 분모와 평가 대상이 다르므로 숫자를 직접 비교하면 안 된다.

| KPI/방법 | 식 또는 정의 | 분모·단위 | 문서와 한계 |
|---|---|---|---|
| Odette LK03 Delivery Accuracy | \(100N_{OK}/N_{relevant}\) | 측정 기간 수, % | 공급업체 일정 정확도. 작업지시 OTIF와 다름. [S10] |
| Odette LK02 Arrival Precision | \(100N_{window}/N_{arrivals}\) | 전체 도착 건수, % | 계약된 도착 시간창에 도착한 비율. [S11] |
| Odette LK02 Late Alert | \(100N_{alert}/N_{late}\) | 실제 지연 건수, % | 지연 전에 통보한 비율. 도착 정시율과 별도. [S11] |
| Odette LK02 Fill Rate | \(100V_{loaded}/V_{available}\) | 가용 적재 용량, % | 차량 적재율. 생산 영향은 반영하지 않음. [S11] |
| Odette LK03 Production Disruptions | 일정 변경, 미완성 생산량, 라인 정지 등 고객 정의 지표 | 건수·수량·고객별 평가 | 공통 화폐 비용 산식은 not found. [S10] |
| Oracle Carrier Capacity Weighted Rank | \(\alpha(c_2-c_1)+(1-\alpha)(c_3-c_2)\) | 운송사별 비용 차이 | 제한된 운송사 용량의 화물 배정 순위. 생산중단 비용 미포함. [S19] |
| VDA 6.8 초기 공개본 | \(\sum p_i/\sum p_{i,max}\times100\) | 감사 질문 점수, % | 공급망 프로세스 감사; 최종판 수치 대조 필요. [S08] |
| Henniges scorecard | 항목별 가중 점수 + 고객 차질 Red override | 점수/등급 | 공급업체 평가; 배차 순위가 아님. [S27] |

### 7.1 사용자가 정의한 OTIF와의 차이

우리 시뮬레이터의 OTIF는 다음과 같다.

\[
OTIF_T =
\frac{
\#\{w:d_w\le T \land c_w\le d_w\}
}{
\#\{w:d_w\le T\}
}
\]

- \(w\): 작업지시
- \(d_w\): 납기 틱
- \(c_w\): 완료 틱
- \(T\): 시뮬레이션 종료 틱

이는 **런 안에 납기가 도래한 작업지시 중 납기 내 완료된 비율**이다. Odette LK03의 Delivery Accuracy는 일정 측정 기간의 수량·시간 정확도를 보는 것이므로 동일한 KPI가 아니다. [S10]

### 7.2 유한 시뮬레이션 종료 시 지각비용

현재 장부가 작업지시 종료 시 한 번 지각비용을 부과한다면, 종료 시점까지 미완료인 지연 작업지시는 지각비용이 0으로 남을 수 있다. 이는 정책 비교를 왜곡한다.

종료 틱 \(T\)까지 누적 지각 노출을 평가하는 방법은 다음과 같다.

\[
C_{\mathrm{late}}(T)
=
\sum_w r_w q_w
\max\left(0,\min(c_w,T)-d_w\right)
\]

- \(r_w\): 작업지시 \(w\)의 단위 지각비용
- \(q_w\): 작업지시 수량
- \(d_w\): 납기 틱
- \(c_w\): 완료 틱; \(T\)까지 미완료면 \(T\)로 취급

이 식은 완료된 작업지시에는 기존의 \((완료-납기)\times 수량\times 단위요율\)을 적용하고, 종료 시 미완료인 작업지시에도 종료 시점까지의 지각 노출을 반영한다. 이어지는 시뮬레이션에서 중복 부과하지 않도록 매 틱 누적하거나 마지막 누적값만 유지해야 한다.

Odette LK03의 기간별 backlog 평가가 보여주는 실무적 교훈은 미납이 다음 평가기간에도 남아 있으면 그 기간 역시 정확하지 않은 것으로 본다는 것이다. [S10]

---

## 8. 보고된 수치와 전이 가능성

| 출처 | 공개된 숫자 | 무엇을 의미하는가 | 전이 조건·주의 |
|---|---:|---|---|
| 4flow 자동차 4PL 사례 | 표준 주문 약 90%, 비표준 약 10% | 자동 배정과 수동 협상의 업무 분리 | 단일 기업의 주문 구조. 모든 자동차 공급망의 비율 아님. [S01] |
| 4flow 자동차 4PL 사례 | 48시간 전 주문 마감, 5시간 내 입찰, 픽업 2일 전 16시 배정 | 사례 회사의 운영 SLA | 다른 지역·OEM·운송 계약에 그대로 적용 불가. [S01] |
| 4flow 자동차 4PL 사례 | 약 10% 비용 절감, 터키 지사 243,311유로 | 4PL/TMS 전환 성과 | 운송 통합·운송사 관리 등 여러 변화의 합계. 긴급운송 최적화만의 효과 아님. [S01] |
| 4flow 자동차 4PL 사례 | 부분 적재 운송 9일→7일 | 특정 통합 운송의 기간 개선 | 특정 경로·물량의 사례. [S01] |
| Odette LK02 | Arrival Precision 목표 예시 99.9%, 실적 예시 99% | 시간창 도착 KPI 예시 | 2007년 문서 예시이며 SLA별 시간창이 다름. [S11] |
| Odette LK02 | Late Alert 목표 예시 100%, 실적 예시 94/157(약 60%) | 지연 사전통보 KPI 예시 | 지연 자체의 비율이 아님. 사전통보 성과임. [S11] |
| Odette LK02 | Fill Rate 목표 예시 85%, 실적 예시 75% | 가용 차량 용량 대비 적재 비율 | 운송사 계약·차량 제약에 따라 달라짐. [S11] |
| Odette LK03 | 40/30/15/10/5% | 배송 정확도/ASN/취급/생산 차질/협력도 예시 가중치 | 예시 scorecard이며 고객별 조정 가능. [S10] |
| Henniges | Premium Freight 5점, Customer Disruption 10점; 고객 차질 시 전체 Red | 공급업체 scorecard의 hard override | Henniges 공급업체 평가 규칙. OEM 전체의 공통 점수표 아님. [S27] |
| AGC | 전체 점수 중 Delivery Performance 45%; 그 내부에서 Premium Freight 30% | 프리미엄 운송을 공급업체 평가에 포함하는 예 | AGC 공급업체 매뉴얼의 가중치. [S28] |
| FourKites | 재고 부족 위험 7~14일 전 예측 주장 | 제품 기능의 예측 선행기간 | 독립 검증 정확도·오차분포·학습 표본은 공개 자료에서 찾지 못함. [S23] |
| Oracle OTM | \(\alpha\in[0,1]\) | 운송사 용량 가중치 | 고객 설정값이며 시장에서 관측된 고정 최적값이 아님. [S19] |
| VROOM | Task priority 0~100 | 라우팅 문제에서 작업 우선순위 필드 | 생산중단 비용의 화폐 환산값이 아님. [S31] |
| Routific 공개 벤치마크 | 264개 익명 배송 인스턴스 | 경로 품질 비교용 데이터 | 자동차 인바운드·재고·생산 차질 데이터가 아님. [S33][S34] |

**not found:** 자동차 인바운드 업계 전체의 프리미엄 운송비 비중, 라인 정지 1분당 통일 단가, 생산중단을 피하기 위해 지불할 운임 상한, 공장별 표준 재고 커버리지 임계값, 고객 등급별 공통 우선순위 점수.

---

## 9. 공개 데이터와 오픈소스 구현

### 9.1 OpenEPCIS

OpenEPCIS Community Edition은 GS1 EPCIS 이벤트를 저장·조회하는 오픈소스 구현이다. Apache License 2.0 기반이며 이벤트 수집·검색과 표준 데이터 교환을 시험하는 데 사용할 수 있다. Community Edition은 인증·다중 테넌트 등 운영 환경의 보안 기능이 제한되어 있어 개발·시험용으로 취급해야 한다. 우선순위 계산이나 배차 최적화 엔진은 아니다. [S30]

적용 제안:
- VDA/Odette 운송 상태와 EPCIS 이벤트를 정규화해 기록
- 이벤트 발생시각과 수신시각을 분리
- 결정 시점별 snapshot을 저장
- 시뮬레이션 seed와 decision_id로 입력 이벤트를 재현

### 9.2 VROOM

VROOM은 차량 경로 문제를 푸는 오픈소스 엔진이며 BSD-2-Clause 라이선스를 사용한다. API는 차량 용량, 시간창, 작업 우선순위, 차량별 비용, 휴식·시간 제약 등을 표현할 수 있다. [S31][S32]

VROOM의 task priority는 0~100이다. 이는 모든 작업을 수행할 수 없을 때 높은 우선순위 작업을 더 잘 배정하도록 하는 경로 최적화 입력이다. 이 값 자체가 “이 부품을 배송하면 피할 수 있는 라인 정지비용”을 계산하지는 않는다. [S31]

따라서 VROOM은 다음의 하위 문제에 적합하다.
- 주어진 우선순위·비용을 가진 운송 작업의 차량·경로 배정
- 차량 용량과 시간창, 휴식 등 실행 가능성 평가
- 사용자 정의 비용과 생산 위험을 외부에서 계산한 뒤 경로 최적화에 전달

생산중단 비용을 VROOM의 priority 0~100에 임의로 선형 변환해서 넣는 것은 표준 방법이 아니다. 변환 기준은 별도로 검증해야 한다.

### 9.3 Routific Route Quality Benchmark

Routific의 공개 Route Quality Benchmark는 264개 익명 배송 인스턴스를 제공한다. 데이터는 CC BY-NC 4.0으로 표시되어 비상업적 사용 조건을 확인해야 하며, 관련 코드 저장소는 Apache-2.0 라이선스를 표시한다. [S33][S34]

공개 설명에는 정적 OSRM 이동시간 행렬, 배송지의 동등한 우선순위, 균일한 속도 가정 등이 포함된다. 따라서 차량 경로 엔진의 기초 품질을 비교하는 데는 쓸 수 있지만 자동차 인바운드의 공급업체·BOM·공장 재고·라인 정지·프리미엄 운임 의사결정 벤치마크는 아니다. [S33][S34]

### 9.4 공개 데이터의 공백

다음 항목을 한 데이터셋에서 함께 제공하는 공개 자동차 인바운드 벤치마크는 찾지 못했다.

- 공급업체별 출하·픽업·운송 이벤트
- 실제 운송사별 견적과 긴급운임
- 공장별 품목 재고·예약·소비
- BOM과 생산 배치 시작 조건
- 라인 정지 시작·종료 시각
- 작업지시 납기·완료·미완료 이력
- 운송비 귀책·chargeback
- 같은 seed 또는 동일 조건의 정책 비교 결과

따라서 공개 경로 데이터와 오픈소스 라우팅 엔진을 그대로 사용해도 우리 시뮬레이터의 핵심 의사결정은 검증되지 않는다. 생산·재고·비용을 포함한 자체 held-out 시나리오가 필요하다.

---

## 10. 현장 실무와 학술 최적화 방법의 차이

| 측면 | 현장 실무·표준·벤더에서 확인된 방식 | 학술적 최적화 접근과의 차이 |
|---|---|---|
| 의사결정 단위 | 사건, shipment, supplier, customer, carrier별 규칙과 승인 | 여러 주문·차량·공장을 하나의 수리모형에서 공동 최적화할 수 있음 |
| 위험 측정 | ETA 지연, stockout risk, customer tier, severity, supplier scorecard | 확률분포·기대 손실·강건성·시나리오 기반 비용을 명시적으로 계산 |
| 비용 | 운임 견적, 표준 운임, 프리미엄 운송, chargeback, 서비스 수준 | 목적함수 안에서 운송비·재고비·지각비·정지비를 함께 계산 |
| 생산 영향 | stop ship, yard hold, customer disruption, stockout alert | 생산 스케줄과 BOM, batch feasibility를 제약·비용으로 모델링 |
| 실행 | 규칙, 수동 에스컬레이션, 계약상 승인, TMS 배정 | 수리 최적화 결과를 실행안으로 제시 |
| 공개성 | 고객별 규칙·점수 가중치·승인 한계가 비공개인 경우가 많음 | 모델식과 실험조건을 논문에서 공개할 수 있음 |
| 데이터 | EDI/API·TMS·ERP·WMS·MES가 분리되어 있고 갱신주기가 다름 | 데이터가 정형화·완전하다고 가정하는 경우가 있어 실제 적용에서 데이터 정합성이 병목 |

실무가 최적화를 하지 않는다는 뜻은 아니다. Oracle의 비용 차이 기반 carrier capacity rank처럼 구체적 수리·휴리스틱이 존재한다. 다만 공개된 실무 문서는 대체로 운송비와 차량 용량을 배정하는 문제, 사건을 분류하는 문제, 공급업체를 평가하는 문제를 나누어 다룬다. 생산중단 비용과 운임을 동시에 계산하는 전체 목적함수는 공개 문서에서 확인되지 않았다. [S01][S19][S21][S23]

우리의 차별점은 단순히 더 복잡한 점수를 만드는 것이 아니다. **공장 배치 시작 조건, 여러 부품의 동시 필요, 차량·도크의 공유 제약, 지각 노출, 프리미엄 운임을 같은 재현 가능한 시뮬레이션 안에서 평가**하는 데 있다.

---

## 11. 우리 시뮬레이터에 권장하는 결정 구조

### 11.1 1단계: 실행 가능성 필터

후보 행동 \(a\)가 다음 조건을 만족하지 않으면 제거한다.

- 차량이 사용 가능함
- 적재 용량·부피·중량 제약을 만족함
- 운전·휴식·일일 운전시간 규칙을 만족함
- 도크·픽업·납품 시간창을 만족함
- 공급업체가 해당 시각에 출하할 수 있음
- 필요한 운송·고객 승인이 확보됨

법규와 안전 제약은 비용 가중치로 대체하지 않는다.

### 11.2 2단계: 생산 영향 계산

각 후보 운송계획에 대해 다음을 계산한다.

- 다음 배치가 시작 가능한지
- 해당 운송이 없으면 최초로 막히는 배치가 언제인지
- 이 운송만으로 부족한지, 다른 품목도 함께 도착해야 하는지
- upstream component plant에 배송하는 것이 downstream assembly plant의 생산에 언제 영향을 주는지
- 이미 재고가 충분한 품목에 대한 추가 운송인지

이는 개별 화물의 가격이나 제품 가치만으로 판단할 수 없다.

### 11.3 3단계: 모든 예외의 공동 행동계획 평가

후보 행동집합을 \(\mathcal A_{\mathrm{feasible}}\)라 하자. 실행안의 전체 장부는 다음처럼 정의한다.

\[
C(a)=
C_{\mathrm{stop}}(a)
+
C_{\mathrm{late}}(a)
+
C_{\mathrm{truck}}(a)
+
C_{\mathrm{inventory}}(a)
+
C_{\mathrm{other}}(a)
\]

- \(C_{\mathrm{stop}}\): 생산 수요가 있지만 자재 부족으로 배치를 시작하지 못한 틱의 비용
- \(C_{\mathrm{late}}\): 작업지시 지각 비용
- \(C_{\mathrm{truck}}\): 운전사 임금, 연료, 감가상각, 마모, 통행료 등
- \(C_{\mathrm{inventory}}\): 재고 보유 비용
- \(C_{\mathrm{other}}\): 모델에 포함된 기타 비용

공동 최적화는 다음과 같다.

\[
a^*=
\arg\min_{a\in\mathcal A_{\mathrm{feasible}}}
\mathbb E[C(a)\mid I_t]
\]

단독 예외 \(e_i\)의 행동을 비교할 때는 다음의 net benefit를 표시할 수 있다.

\[
NB_i(a)=
\mathbb E[C(\mathrm{hold})-C(a)\mid I_t]
\]

- \(NB_i(a)>0\): 실행안이 예상 총비용을 줄임
- \(NB_i(a)<0\): 운송 행동의 추가비용이 회피되는 비용보다 큼

단, 공유 차량이 여러 예외에 동시에 사용될 수 있으므로 \(NB_i\)만 개별 정렬해 순서대로 실행하면 안 된다. 실제 선택은 전체 행동계획 \(a^*\)에서 해야 한다.

### 11.4 생산 연속성을 hard constraint로 볼지 비용으로 볼지

모든 생산 차질을 절대 금지해야 하는 고객 계약이나 안전 요구가 있으면 다음처럼 제약으로 둔다.

\[
C_{\mathrm{stop},p}(a)\le B_p
\]

- \(B_p\): 공장 \(p\)에 대해 계약·운영정책으로 허용한 최대 정지 노출

반대로 정지 자체가 허용되고 경제적 손실로 평가된다면 \(C_{\mathrm{stop}}\)을 목적함수에 포함한다. 생산 연속성을 언제나 무조건 최우선으로 두면 프리미엄 운임이 무한히 커져도 특송하는 정책이 될 수 있다. 반대로 운임만 최소화하면 생산 차질을 과소평가할 수 있다.

### 11.5 자원비용과 계약상 비용부담을 분리

Toyota 계약과 Henniges·AGC 매뉴얼은 운임의 귀책과 비용 부담이 계약·공급업체 규칙에 따라 달라질 수 있음을 보여준다. [S25-S28]

시뮬레이터에서는 다음 두 장부를 분리하는 것이 좋다.

1. **시스템 자원비용:** 실제로 사용된 차량·운전시간·연료·특송 자원의 비용
2. **계약상 비용부담:** 해당 비용을 OEM, 공급업체, 운송사 중 누가 부담하는지

공급업체에 chargeback을 부과했다고 실제 운송 자원비용이 사라지는 것은 아니다. 전체 네트워크 효율을 평가할 때 chargeback을 자원비용에 더해 이중 계산하지 않아야 한다.

### 11.6 사람에게 보여주는 우선순위

화면에서는 다음과 같은 범주를 사용할 수 있다. 이 범주는 제안이며 업계 표준의 공통 임계값이 아니다.

| 표시 | 의미 | 자동 실행 여부 |
|---|---|---|
| P0 — 즉시 검토 | 다음 배치 시작이 임박했고 실행 가능한 행동이 생산 차질을 바꿀 가능성이 있음 | 승인·경제성 평가 전 자동 실행하지 않음 |
| P1 — 긴급 | ETA가 재고 소진/다음 배치 시각을 넘길 가능성이 높음 | 대체 운송·재고 이전·공급업체 출하 확인 |
| P2 — 주의 | 배송 지연은 있지만 재고 커버리지가 남아 있음 | 표준 운송·운송사 재배정 검토 |
| P3 — 관찰 | 생산 영향이 없거나 데이터 이상만 확인됨 | 알림·상태 갱신 |

P0는 “무조건 특송”이 아니라 “사람이 즉시 판단해야 하는 사건”이다. 실제 운송은 공동 비용 평가와 계약 승인에 따라 선택한다.

---

## 12. 재현 가능한 시뮬레이션 검증

### 12.1 기준선

기준선은 현재 운영 중인 tour bundle + replenishment ranking 정책으로 한다. 현재 value/time 점수와 stop-score 변형이 비교 대상이라면 둘을 별도 기준선으로 기록한다.

기준선은 다음 조건을 고정한다.

- 동일한 board와 초기 상태
- 동일한 random seed
- 동일한 30초 tick
- 동일한 운송사·차량·운전시간·도크 제약
- 동일한 비용 계수
- 동일한 작업지시·생산계획
- 동일한 이벤트 수집 범위

### 12.2 시험 방법

비교군은 최소 세 가지로 둔다.

A. 기존 value/time 또는 replenishment ranking  
B. 단순 시간 기반 규칙: 다음 재고 부족/배치 차단 시각과 ETA 비교  
C. 제안 방식: 동시에 발생한 예외 전체에 대해 feasible joint action을 만들고 전체 장부 차이 최소화

Oracle식 carrier capacity weighted rank는 별도 비교 기준으로 추가할 수 있지만, 생산중단 비용을 포함하지 않는다는 점을 명시한다. [S19]

### 12.3 Held-out 충돌 사례

**시험 시나리오: 한 대의 차량을 두 공장의 예외 중 어디에 쓸 것인가**

- 결정 시각 \(t\)에 공장 A와 공장 B에서 동시에 운송 예외가 발생한다.
- 공장 A의 다음 생산 배치는 품목 X와 Y가 모두 있어야 시작할 수 있다.
- Y는 현재 재고가 충분하지만 X의 예정 도착은 배치 시작 시각 이후다.
- 공장 B의 품목 Z도 지연 중이지만, 현재 재고가 다음 몇 개 배치의 수요를 충족한다.
- 지금 이용 가능한 차량은 한 대뿐이며, X 또는 Z 중 하나의 긴급 운송에 우선 배정할 수 있다.
- 각 운송의 실제 추가 운임, 예상 도착시간, 운전·도크 제약은 해당 seed의 시뮬레이터 데이터에서 가져온다. 임의의 금액이나 시간 임계값을 새로 넣지 않는다.

검증할 질문:

1. X 운송이 실제로 A의 배치 시작 가능성을 바꾸는가?
2. Z를 지금 운송하지 않아도 B의 다음 배치가 시작 가능한가?
3. X만 도착해도 충분한가, 다른 필수 부품도 동시에 필요하지 않은가?
4. X를 긴급 운송하는 데 드는 추가 비용이 회피되는 정지·지각 비용보다 작은가?
5. 운송을 Z에 배정하면 X의 지연으로 발생하는 전체 비용은 얼마인가?
6. 두 예외를 동시에 고려한 공동 계획이 개별 예외 점수 순서와 다른 결과를 내는가?

이 시나리오는 value/time이 높은 품목과 실제로 다음 배치의 startability를 바꾸는 품목이 다를 수 있음을 검증한다. 그러나 생산중단을 피하는 것이 언제나 경제적으로 최선이라는 가정도 하지 않는다. 긴급운송비가 회피 가능한 장부 비용보다 크면 hold가 맞을 수 있다.

### 12.4 실험 절차

1. 기준판의 초기 상태와 이벤트 입력을 고정한다.
2. 각 결정 시점에서 recordTime \(\le t\)인 정보만 읽는다.
3. 동시에 열린 예외를 모두 수집한다.
4. 기준선과 후보 정책이 같은 상태 snapshot에서 시작하도록 한다.
5. 가능한 공동 운송계획을 만들고 차량·도크·운전시간 제약으로 불가능한 계획을 제거한다.
6. 각 계획을 동일한 seed로 런 종료까지 평가한다.
7. 전체 비용과 OTIF, 생산 차질, 운송비를 계산한다.
8. 기준선과 후보의 seed별 차이를 짝지어 분석한다.
9. 튜닝에 쓰지 않은 held-out seed와 최소 한 개의 held-out 충돌 시나리오에서 재검증한다.

### 12.5 측정 지표

| 측정값 | 계산 목적 |
|---|---|
| 전체 장부 비용 | 정책의 최종 경제성 |
| 생산 정지 틱·정지 에피소드 | 생산 연속성 |
| 지각 비용·종료 시 미완료 지각 노출 | 납기 위험과 유한 구간 편향 |
| OTIF | 작업지시 정시 완료 비율 |
| 프리미엄 운송 횟수·증분 운임 | 긴급 대응 비용 |
| 차량 임금·연료·감가상각·빈 주행 | 운송 자원 효율 |
| 도크 대기·차량 대기·유휴 차량 틱 | 병목과 차량 부족 |
| 신규 blocked work order | 생산계획 악화 여부 |
| 운전·휴식·용량·시간창 위반 | 실행 가능성 |
| 결정 계산시간 | 실제 운영에서 사용할 수 있는지 |

### 12.6 통계 비교

seed \(s\)에서 후보 정책과 기준선의 비용 차이를 다음과 같이 둔다.

\[
\Delta C_s=C_{\mathrm{candidate},s}-C_{\mathrm{baseline},s}
\]

\[
\overline{\Delta C}=
\frac{1}{n}\sum_{s=1}^{n}\Delta C_s
\]

상대 비용 변화는 다음과 같다.

\[
R_C=
100\times
\frac{\sum_s C_{\mathrm{candidate},s}-\sum_s C_{\mathrm{baseline},s}}
{\sum_s C_{\mathrm{baseline},s}}
\]

OTIF 차이는 percentage point로 보고한다.

\[
\Delta OTIF=OTIF_{\mathrm{candidate}}-OTIF_{\mathrm{baseline}}
\]

동일 seed의 짝 비교와 paired bootstrap 또는 paired confidence interval을 사용한다. 표본 수와 판정 경계는 실험 전에 등록해야 하며, 공개 업계 자료만으로 적절한 표본 수를 추정할 수는 없다.

### 12.7 방법을 기각해야 하는 결과

다음 중 하나라도 발생하면 해당 방법은 현장 적용 준비가 되지 않은 것으로 판정한다.

- 사전 등록한 상대 비용 허용범위를 충족하지 못함
- OTIF 허용 하한 또는 개선 여유를 충족하지 못함
- 새로운 법규 위반, 운전·휴식 위반, 용량·도크 위반 발생
- 신규 blocked work order 증가
- held-out 충돌 사례에서 재고가 충분한 Z를 긴급운송하고 실제 배치 시작을 바꾸는 X를 반복적으로 놓침
- 한 부품의 도착만으로는 BOM 전체가 준비되지 않는데도 그 화물을 생산 차질 해결로 계산함
- recordTime 이후에 수집된 미래 이벤트를 입력했을 때만 좋은 성능이 나옴
- seed별 비용 개선이 일부 seed에만 의존하고 held-out seed에서 사라짐
- 실행 계산시간이 실제 결정 시간 예산을 초과함

사전 등록할 판정 계약은 상대 비용 한계, OTIF 여유, 신규 법규 위반 없음, 신규 blocked work order 없음으로 구성한다. 정확한 수치 경계는 프로젝트 소유자가 등록해야 하며, 현재 공개된 업계 표준에서 대신 가져올 수 없다.

---

## 13. 확인되지 않은 항목(not found)

다음은 이번 공개 조사에서 확인하지 못했다.

1. BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 각각의 현행 공장별 긴급운송 승인 금액·시간·재고 임계값.
2. 위 OEM들의 현재 공급업체 포털에서 사용하는 전체 실시간 예외 우선순위 점수와 가중치.
3. 생산중단 비용과 프리미엄 운송비를 동시에 최적화하는 OEM 공통 공식.
4. 자동차 업계 전체의 평균 프리미엄 운송비 비중 또는 목표 상한.
5. 라인 정지 1분당 공통 금액 또는 업계 공통 허용 정지시간.
6. FourKites의 stockout risk 점수 산식, 가중치, calibration data, 실제 자동차 공장별 오차분포.
7. project44의 shipment rule priority를 경제적 손실로 자동 환산하는 공식.
8. VDA 6.8 최종 2024년 12월판의 모든 세부 점수표와 초기 Yellow Volume과의 차이.
9. MMOG/LE Version 7의 공식 공개 전체 기준표와 숫자 판정 규칙.
10. 공개된 자동차 인바운드 데이터셋 중 생산계획·BOM·재고·실제 운송 이벤트·운임·라인 정지·귀책을 함께 제공하는 것.
11. SAE 공개 표준 중 이 질문에 직접 적용되는 생산중단 대 운임 예외 우선순위 공식.
12. 공급업체 귀책이 아닌 운송사 지연에 대해 모든 OEM이 공통으로 사용하는 비용 배분 규칙.

---

## 14. 출처 목록

각 출처는 위 본문에서 [Sxx]로 인용했다. 표준의 공개 개요, 유료 전문, 공급업체별 내부 매뉴얼, 벤더 제품 설명을 구분해서 사용해야 한다.

### 사례 연구·산업 보고서

**[S01]** H. Döner, Ö. Vayvay, P. Vardarlıer, Z. T. Kalender (2025). “Logistics operations management in the Industry 4.0 era: a case study for transition of an automotive company’s operations to fourth-party logistics structure.” *Transport*, 40(3), 280–296. DOI: https://doi.org/10.3846/transport.2025.22869  
전문: https://bmee.vilniustech.lt/index.php/Transport/article/download/22869/13248

**[S02]** Nucleus Research (2025). *Control Tower Technology Value Matrix*.  
https://dam.infor.com/api/public/content/da3be50a26574c09b82476bd9a567a92?v=406efd85

### ISO·IEC·IATF·VDA·AIAG·Odette

**[S03]** ISO 22301:2019.  
https://www.iso.org/standard/75106.html

**[S04]** ISO/TS 22318:2021.  
https://www.iso.org/standard/79001.html

**[S05]** IEC 31010:2019.  
https://webstore.iec.ch/en/publication/59809

**[S06]** IATF, *IATF 16949:2016 Sanctioned Interpretations*, November 2024 consolidated PDF.  
https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf

**[S07]** VDA QMC (2024). *VDA 6.8 Supply Chain Process Audit*, final publication announcement, December 2024.  
https://www.vda.de/en/press/press-releases/2024/241206_PM_QMC_Volume_6_8

**[S08]** VDA QMC (2024). *VDA 6.8 Yellow Volume*, initial public version, May 2024.  
https://www.vda-qmc.de/wp-content/uploads/2024/05/VDA-6.8-Yellow-Volume_2024-05-30.pdf

**[S09]** AIAG, MMOG/LE Version 7 public announcement and collaboration hub.  
https://www.aiag.org/collaboration-hub

**[S10]** Odette/AIAG (2020). *Key Performance Indicators for Automotive Supply Chain Management*, LK03, Version 2.01.  
https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

**[S11]** Odette (2007). *Key Performance Indicators for LSPs*, LK02, Version 1.0.  
https://www.odette.org/uploads/resources/document/LK02_Key_Performance_Indicators_for_LSPs.pdf

**[S12]** Odette, Planning & Performance Resources. Includes LK02/LK03, OA02, JM01/JM02/JM03/JM05/JM08, OM41, OM45/OM46, LG10 and LG11.  
https://www.odette.org/resources/planning-and-performance  
Odette process and Track & Trace resources: https://www.odette.org/resources/process

**[S13]** VDI 4400, Logistics performance indicators.  
https://www.vdi.de/richtlinien/details/vdi-4400-blatt-1-logistikkennzahlen-fuer-die-beschaffungslogistik

**[S14]** VDI 4493, Control centre for intralogistics.  
https://www.vdi.de/richtlinien/details/vdi-4493-leitstand-fuer-die-intralogistik

**[S15]** VDI 4498 Blatt 2, Supply Chain Management — Risk Management in the Supply Chain.  
https://www.vdi.de/richtlinien/details/vdi-4498-blatt-2-supply-chain-management-risikomanagement-in-der-supply-chain

**[S16]** VDA EDI Recommendations.  
https://www.vda.de/en/services/standardization/edi-recommendations

**[S17]** Volkswagen Group Supply, EDI standards and supplier information.  
https://www.vwgroupsupply.com/en/services/edi/edi-standards

**[S18]** GS1 EPCIS 2.0.1 standard.  
https://ref.gs1.org/standards/epcis/2.0.1/

**[S16-S18]** The above standards and message specifications define process/event data and interoperability; they do not define the economic priority score for the simulator.

### SEMI·ASTM

**[S16]** SEMI E41, *Specification for Exception Management*, SEMI standards catalogue.  
https://store-us.semi.org/

**[S17]** ASTM F49 Digital Information in the Supply Chain catalogue and F3803-26/F3804-26 entries.  
https://www.astm.org/  
ASTM catalogue metadata is used only; the paid standard bodies are not reproduced or analyzed here.

### TMS·Control Tower vendor documentation

**[S19]** Oracle Transportation Management 26c, Carrier Capacity Weighting Factor.  
https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/

**[S20]** Oracle Transportation Management 26c, planning parameters and shipment preference criteria.  
https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/list_of_planning_parameters.htm

**[S21]** project44, *Proactive Exception Management With Shipment Rules*.  
https://support.project44.com/hc/en-us/articles/4879124179997-Proactive-Exception-Management-With-Shipment-Rules

**[S22]** project44, *Priority for Cases*.  
https://support.project44.com/hc/en-us/articles/4879090478109-Priority-for-Cases

**[S23]** FourKites, Inventory Twin / stockout prevention product material.  
https://www.fourkites.com/  
FourKites developer documentation: https://developers.fourkites.com/

### 공급업체 매뉴얼·계약

**[S27]** Henniges Automotive, *Supplier Quality Manual*, Revision 18, 2024.  
https://www.hennigesautomotive.com/wp-content/uploads/2024/04/GLB-QM-02-Henniges-Supplier-Quality-Manual-Rev-18.pdf

**[S28]** AGC Automotive Americas, *Supplier Manual*, Revision 12, 2024.  
https://www.agc-automotive.com/

**[S29]** Toyota Motor Engineering & Manufacturing North America / Tesla, SEC-filed agreement and exhibits, 2011.  
https://www.sec.gov/Archives/edgar/data/1318605/000119312511308489/d226201dex101.htm

### 공개 구현·벤치마크

**[S30]** OpenEPCIS Community Edition documentation and repository.  
https://openepcis.io/docs/platform-overview/community-edition/  
https://github.com/openepcis/epcis-repository-ce

**[S31]** VROOM API documentation.  
https://github.com/VROOM-Project/vroom/blob/master/docs/API.md

**[S32]** VROOM BSD-2-Clause license.  
https://github.com/VROOM-Project/vroom/blob/master/LICENSE

**[S33]** Routific Route Quality Benchmark repository.  
https://github.com/Routific/route-quality-benchmark

**[S34]** Routific public benchmark dataset README and access terms.  
https://github.com/Routific/route-quality-benchmark/blob/main/datasets/public-benchmark/README.md

---

## 15. 우리 사례에 대한 최종 권고

| 우리 사례의 권고 | 근거 출처 |
|---|---|
| 예외 우선순위와 실제 긴급운송 실행을 분리한다. | project44 규칙 우선순위, FourKites 재고 위험, 4flow T-Desk 역할 [S01][S21][S23] |
| 다음 배치의 BOM 전체 충족 여부와 재고 소진 시각으로 생산 영향을 계산한다. | Odette LK03 Production Disruptions, VDA/Odette 납품 일정·ASN·운송 상태 메시지 [S10][S12][S16][S17] |
| 동시에 열린 예외 전체를 공유 차량·도크·운전시간 제약 아래 공동 평가한다. | Oracle의 carrier capacity weighted rank는 운송사 용량 배정에 유용하지만 생산비용은 별도 계산해야 함 [S19][S20] |
| 실행안과 hold의 전체 장부 차이로 특송 여부를 결정한다. | 4flow의 서비스 수준·운임 비교 및 Oracle의 운송사 비용 차이 기반 배정 [S01][S19] |
| 고객 차질은 단순 가중합과 별도 hard override 또는 계약 제약으로 표현할 수 있게 한다. | Henniges 공급업체 scorecard의 Customer Disruption Red override [S27] |
| 프리미엄 운송비의 귀책·승인·chargeback을 시스템 자원비용과 분리한다. | AGC Supplier Manual 및 Toyota/Tesla 계약 [S28][S29] |
| recordTime 기준으로 결정 당시 정보만 사용하고 이벤트를 재현한다. | GS1 EPCIS 2.0.1 및 OpenEPCIS [S18][S30] |
| VROOM은 차량 경로·용량·시간창의 하위 엔진으로만 사용하고 생산 위험 점수는 외부에서 계산한다. | VROOM API 및 BSD-2-Clause 라이선스 [S31][S32] |
| 종료 시 미완료 지각 작업지시도 종료 시점까지의 지각 노출을 계산한다. | Odette LK03의 기간별 backlog·Delivery Accuracy 평가 방식 [S10] |
| 현행 기준선과 paired seed, held-out 충돌 사례, 사전 등록된 비용·OTIF·법규 판정으로 검증한다. | IATF contingency-plan testing, Odette KPI, 본 보고서의 재현 실험 설계 [S06][S10][S11] |

