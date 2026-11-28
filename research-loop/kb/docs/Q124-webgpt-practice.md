---
id: Q124-webgpt-practice
question_id: Q124
domain: simulation-evaluation
source: webgpt-practice
title: 물류 시뮬레이션(디지털 트윈) 타당성 확인 — 현장이 받아들이는 오차
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q124 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q124 · 현장 실무 · 표준 · 벤더
## 공장 물류 시뮬레이션·디지털 트윈은 실제 운영과 어떻게 대조하는가

- 조사 기준일: 2026-11-29 (KST)
- 관점: 현장 실무, 산업 표준·가이드, 벤더 문서, 공개 산업 사례
- 대상: 생산·물류 시스템의 처리량(throughput), 리드타임(lead time), 이용률(utilisation), 납기·정지·재고·운송 성과를 시뮬레이션과 실제 운영자료로 비교하는 일
- 범위 제한: 일반적인 시뮬레이션 V&V 문헌을 다시 요약하지 않는다. 대신 실제 공장·창고에서 KPI를 어떻게 정의하고 수집하는지, 산업 표준이 어디까지 규정하는지, 벤더 사례에서 어떤 검증 절차와 숫자가 공개되어 있는지에 집중한다.
- 증거 구분: **확립된 결과**는 표준·공식 가이드 또는 공개 실측 사례가 직접 뒷받침하는 내용, **일반적 실무**는 복수의 벤더·현장 사례에서 관찰되는 절차, **논쟁/미확인**은 적용 범위가 제한되거나 근거가 부족한 내용을 뜻한다.

## 0. 핵심 결론

1. 공장 현장에는 하나의 공통된 “시뮬레이션 정확도 허용치”가 있는 것이 아니다. VDI 3633 Blatt 13 초안은 수용 기준과 신뢰성 기준을 별도 주제로 다루지만, 공개된 표준 요약·벤더 사례에서 처리량 ±5%, 리드타임 ±10%, 이용률 ±3%p 같은 범용 허용치를 확인하지 못했다. 수용 기준은 모델의 의사결정 목적, 측정 오차, 운영 위험에 맞춰 프로젝트가 사전에 정해야 한다. [R01][R22][R23]

2. 공장 KPI를 검증할 때 먼저 해야 하는 일은 모델을 복잡하게 만드는 것이 아니라 실제 운영 데이터의 의미와 분모를 고정하는 것이다. VDI 4490은 입고부터 출하까지 물류 운영 KPI를 폭넓게 다루고, ISO 22400-2는 제조 운영 KPI를 공식·시간 거동·단위·사용자·생산 방법과 함께 기술하는 표준으로 소개된다. 반도체 설비에서는 SEMI E10/E79/E116이 설비 상태·가용성·생산성 측정의 공통 언어를 제공한다. [R03][R08][R09][R10][R13]

3. 물류 시스템에서는 장비 고장시간만으로 운영 성과를 판정하면 부족하다. VDI 4486의 성능가용도(Leistungsverfügbarkeit)는 대기시간 또는 지연된 적재 단위를 이용해 시스템이 약속한 물류 서비스를 실제로 수행했는지를 측정한다. 이는 차량·도크·버퍼·상류 공급·조립 라인이 상호 의존하는 자동차 인바운드 물류에 특히 잘 맞는 관점이다. [R04][R35]

4. 실제 현장 검증 사례에서 확인되는 절차는 대체로 실제 SAP/MES/설비 로그를 이용한 파라미터 설정, 일·주 단위의 실제값 대 시뮬레이션 비교, 전문가 검토, 반복 실행, 일부 통계 검정이다. 그러나 공개 사례 상당수는 별도의 시간상 홀드아웃, 효과 크기의 신뢰구간, 동등성 한계까지 공개하지 않는다. 따라서 “현장에서 검증했다”는 문구만으로 독립적인 예측 정확도가 입증됐다고 볼 수 없다. [R25][R26][R28][R29]

5. 공개된 수치 중 공장 실측과 시뮬레이션의 오차 범위를 직접 제시하는 사례로는 Festo CP Factory 생산 셀 사례가 있다. 27개 구성에서 평균 오차가 약 2.9~10.0%였고, 특정 3개 조건에서는 실제 반복시험 5회의 변동계수가 1.1% 미만이었다. 이는 해당 컨베이어·캐리어 구성의 실측 결과이지 자동차 인바운드 물류 전체에 적용할 수 있는 표준 허용치가 아니다. [R29]

6. 현재 프로젝트의 보드·시드 비교는 정책 간 상대 비교를 위한 내부 실험으로는 유효할 수 있지만, 실제 공장과의 검증은 별개의 주장이다. 프로젝트 브리프에는 실제 공장의 주문·차량·도크·설비 이벤트 로그가 포함되어 있지 않다. 따라서 현재 자료만으로 “BMW Leipzig 실공장에 대해 검증됐다”거나 “현장 예측 오차가 X%”라고 주장하는 것은 **근거 부족**이다. 보드가 특정 공장을 모델로 삼았다는 사실과 그 공장의 실측 자료로 검증했다는 사실은 구분해야 한다. [프로젝트 제공 브리프: 2026-11-28, 내부·잠정 자료]

---

## 1. 운영상 무엇을 검증하는가

### 1.1 검증 단위는 ‘모델 전체’가 아니라 의사결정과 KPI다

모델의 정확성은 사용 목적에 종속된다. 같은 모델도 다음 질문에 대해서는 충분할 수 있고, 다른 질문에는 부족할 수 있다.

- 오늘 2교대에 조립 라인을 멈추지 않으려면 어느 공급업체의 어떤 품목을 먼저 운송해야 하는가?
- 도크 한 곳을 추가하면 입고 대기와 라인 정지가 얼마나 줄어드는가?
- 트럭 수를 29대에서 40대로 늘리면 처리량은 얼마나 바뀌고, 추가 운송비보다 정지·지각 비용 절감이 큰가?
- 특정 고장 또는 공급 차질이 발생했을 때 OTIF, 작업지시 리드타임, 라인 정지시간의 분포가 어떻게 바뀌는가?

따라서 “시뮬레이션이 실제와 맞는다”라는 단일 주장을 쓰지 말고, 다음을 별도로 기록해야 한다.

1. **대상 의사결정**: 예를 들어 배차 우선순위, 차량 대수, 도크 용량, 보충 정책.
2. **적용 모집단**: 어느 공장·교대·요일·제품군·수요 수준·운송 경로·고장 유형에 적용할 것인가.
3. **예측 결과**: 시간당 입고량, 작업지시 완료시간, 대기시간, 설비·차량 이용률, OTIF, 정지 비용.
4. **정보 시점**: 의사결정 당시 실제로 알 수 있었던 입력은 무엇인가.
5. **오차·불확실성**: 측정 오차, 입력 오차, 모델 구조 오차, 시뮬레이션 난수 오차를 각각 어떻게 다루는가.

VDI 3633 Blatt 13 초안의 공개 설명은 수용 기준(acceptance criteria), 신뢰성 기준(credibility criteria), 검증·확인 계획, 데이터 취득·가공, 모델과 결과의 확인을 별도 항목으로 둔다. 이 구조는 “정확도 숫자 하나” 대신 목적별 수용 조건을 사전에 정의하라는 실무적 방향과 일치한다. [R01]

### 1.2 의사결정 시점의 정보 집합

의사결정 시각을 \(t\)라고 하고, 그 시점에 운영자가 실제로 이용할 수 있었던 정보를 \(\mathcal I_t\)라고 정의한다.

\[
a_t = \pi(\mathcal I_t)
\]

- \(a_t\): 시각 \(t\)에 선택한 배차·보충·설비 조치
- \(\pi\): 운영 정책 또는 의사결정 규칙
- \(\mathcal I_t\): 시각 \(t\)까지 기록·공개된 정보만 포함하는 정보 집합

자동차 인바운드 물류라면 \(\mathcal I_t\)에는 다음이 들어갈 수 있다.

- 시각 \(t\)에 확정·발행된 작업지시, 수량, 릴리스 시각, 납기
- 각 공장·품목의 현재 재고와 이미 예약된 물량
- 차량의 현재 위치·상태, 남은 운전시간, 휴식·일일 운전 제한
- 이미 접수된 운송 요청, 도크 예약, 입고 대기열
- 시각 \(t\)에 이용 가능했던 이동시간 예측, 교통·기상 정보
- 교대 일정, 휴일, 계획 정비, 당시 알려진 설비 상태
- 공급업체가 시각 \(t\)까지 통보한 출하·지연 상태

반대로 다음은 의사결정 시점 입력으로 쓰면 안 된다.

- 실제 도착 시각처럼 \(t\) 이후에야 알 수 있는 값
- 나중에 확정된 운송 경로·도크 배정·고장 원인
- 실제 생산 완료량 또는 최종 OTIF
- 사후에 수정된 작업지시·재고 값

이 구분은 ASTM F3682-25의 Goods Movement Process 상태 용어와 맞물린다. 이 표준은 운송 예측·계획·실행·정산 단계에서 상태와 이정표를 구분하고, 예를 들어 PREDICTED/PROJECTED, POSTED/PRE-BOOKED/BOOKED, EN ROUTE/DELIVERED, INVOICED/ARCHIVED와 같은 상태를 순서화한다. 시뮬레이션 입력 데이터에서도 “예측된 도착”, “예약된 운송”, “실제 출발”, “실제 도착”을 한 필드로 뭉개지 말아야 한다. [R17]

**실무 권고:** 이벤트 원장에 최소한 event_time, recorded_at, event_type, status, source_system, source_id, known_at_decision_time을 둔다. event_time은 사건이 실제 발생한 시각, recorded_at은 시스템에 기록된 시각이다. 사후 입력·수정 이벤트는 당시 정책이 알 수 있었던 정보와 구분한다. ASTM F3682-25는 상태의 의미와 순서를, ASTM F3804-26은 운송 단위 식별자에 Goods Movement Process Code를 붙여 운송 단계와 식별자를 연결하는 접근을 제공한다. [R17][R18]

### 1.3 적용 모집단과 표본 모집단을 분리한다

실제 배포 모집단 \(P_{\mathrm{deploy}}\)는 단순히 “모든 시드”가 아니다. 최소한 다음 층을 정의한다.

- 공장·보드 유형: Leipzig, Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg 등
- 교대·요일·계절·휴일 전후
- 수요 강도와 제품·부품 믹스
- 공급업체·운송 경로·거리·국경 통과 여부
- 차량 수·차량 가용성·도크 수·도크 처리능력
- 정상 운영, 공급 지연, 교통 차질, 도크 정체, 설비 정지 등 사건 유형
- 고장 원인 또는 희귀 원인 층

희귀 고장·희귀 원인을 의도적으로 많이 뽑는 것은 원인별 성능을 평가하기 위해 합리적일 수 있다. 다만 그 표본의 원시 비율을 그대로 배포 환경의 평균 성능으로 해석하면 안 된다. 표본 추출 비율과 배포 발생 비율이 다르기 때문이다.

층 \(h\)의 배포 비중을 \(p_h\), 실험 표본에서의 비중을 \(q_h\), 해당 층의 평균 정책 효과를 \(\bar d_h\)라고 하면 배포 모집단 기준 효과는 다음과 같이 추정한다.

\[
\widehat{\Delta}_{\mathrm{deploy}} =
\sum_{h=1}^{H} p_h \bar d_h
\]

동일한 표본을 가중치로 표현할 경우 관측치의 층 가중치는 \(w_h=p_h/q_h\)다. 희귀 원인을 과표집했다면 보고서는 반드시 다음 두 결과를 나란히 보여야 한다.

- **배포 가중 평균**: 실제 현장에서 기대되는 전체 평균 효과
- **원인별 조건부 결과**: 희귀 원인에서 정책이 실패하거나 악화시키는지 확인하는 안전성 결과

배포 비율 \(p_h\) 자체를 모르면 전체 평균은 “배포 가중치 미확정”으로 표시해야 한다. 이때 원인별 결과를 숨기고 하나의 통합 점수만 제시하면 희귀하지만 치명적인 실패가 평균에 묻힐 수 있다.

### 1.4 독립 표본 단위는 틱이나 행(row)이 아니다

30초 틱 24,780개가 있다고 해서 독립 표본 수가 24,780인 것은 아니다. 같은 공장·교대·운송 네트워크에서 이어지는 틱과 주문은 공통 수요, 재고, 차량 위치, 도크 상태를 공유한다. 주문 행도 동일한 운송 지연이나 설비 정지에 묶일 수 있다.

- 실제 공장 자료의 독립 단위 후보: 공장-일, 공장-교대, 독립된 운영 에피소드, 독립된 공급 차질 사건
- 시뮬레이션 자료의 독립 단위 후보: 사전에 정의한 시나리오·고장 유형 안의 독립 난수 시드 블록
- 정책 A와 기준 정책을 동일한 시드로 실행했다면 분석 단위는 시드별 짝 차이(pair difference)다.
- 같은 기준판을 여러 정책 실험에서 공유했다면 각 비교의 기준판 관측은 서로 독립이 아니다. 기준판을 여러 번 복제한 것처럼 표본 수를 부풀리면 안 된다.

실무적으로는 상위 단위(plant-day, episode, seed block)를 재표집하는 군집 부트스트랩 또는 사전에 지정한 짝 비교를 사용하고, 틱·주문은 군집 안의 관측으로 취급한다. 이 보고서의 권고는 사용자의 “여러 시나리오·시드·고장 유형이 기준판을 재사용하고 희귀 원인을 과표집한다”는 실험 구조를 전제로 한다.

---

## 2. 표준과 가이드가 실제로 제공하는 것

### 2.1 표준·가이드 비교

| 문서 | 현장 적용에서 유용한 부분 | 제공하지 않는 것 / 주의점 |
|---|---|---|
| VDI 3633 Blatt 13, Simulation of Systems in Materials Handling, Logistics and Production — Verification and Validation | 물류·생산 시뮬레이션의 V&V 계획, 수용 기준, 신뢰성 기준, 데이터·모델·결과 확인을 한 프로젝트 절차로 묶는 기준점. 공개 카탈로그에서는 초안(Draft)으로 확인됨. [R01] | 공개 자료에서 처리량·리드타임·이용률에 공통 적용하는 숫자형 허용 오차는 확인되지 않음. 초안이므로 계약상 요구사항으로 인용하기 전에 최신 발행 상태를 확인해야 함. |
| VDI 4486, Performance Availability of Intralogistics Systems | 설비 고장시간만이 아니라 실제 물류 서비스의 대기시간·지연 물량을 사용해 성능가용도를 계산하는 관점. [R04][R35] | 모든 자동차 물류 네트워크에 같은 공식·분모를 그대로 적용할 수 있는 것은 아님. 대상 서비스와 관찰 구간을 명시해야 함. |
| VDI 4490, Operational Logistics Key Figures from Goods Receiving to Dispatch | 입고에서 출하까지의 창고·물류 운영 KPI를 선정하는 현장용 참고 체계. 공개 설명은 약 350개 운영 물류 지표를 다룬다고 소개함. [R03] | 지표 목록이 모델 오차의 허용 밴드를 정해 주지는 않음. |
| VDI 4497, Emulation in the Realisation of Automated Logistics Systems | 실제 제어 프로그램·자동화 장치·물류 설비를 연결해 시뮬레이션과 제어 로직의 상호작용을 시험하는 에뮬레이션 관점. [R02] | 에뮬레이션에서 PLC·제어 로직이 정상 작동하는 것과 실제 공장 처리량·리드타임 예측이 정확한 것은 서로 다른 주장임. |
| VDI 4499 Blatt 1, Digital Factory — Fundamentals | 디지털 팩토리의 개념·데이터·시스템 관점에서 디지털 모델을 생산 시스템과 연결하는 배경 기준. [R05] | KPI의 수치형 수용 기준이나 통계적 신뢰구간을 대신하지 않음. |
| VDA 6.8, Logistics Process Audit | 자동차 공급망의 물류 프로세스·위험·운영 통제를 감사하는 관점. 물류 프로세스의 현장 상태를 점검하는 데 유용함. [R07] | 시뮬레이션 모델의 수치 정확도 표준은 아님. 감사 점수와 모델 오차를 같은 척도로 해석하지 말 것. |
| ISO 22400-2와 IEC 62264 계열 | 제조 운영 KPI의 정의·공식·단위·시간 거동을 통일하고, KPI를 작업 단위·운영 계층에 연결하는 참조. IEC 62264-2:2026의 공개 설명은 값·수량·기간 속성에 측정 불확실성 하위 속성을 포함한다고 설명함. [R12][R13] | KPI의 의미를 표준화하는 것과 그 KPI를 예측하는 시뮬레이션의 허용 오차를 정하는 것은 별개임. |
| SEMI E10 / E79 / E116 | 반도체 장비의 상태·RAM·이용률·생산성·OEE와 성능 추적을 위한 현장 측정 기준. [R08][R09][R10] | 반도체 장비의 상태 모델을 차량·도크·창고에 그대로 이식하면 안 됨. 물류 객체별 상태 정의가 필요함. |
| ASTM F3682-25 / F3804-26 / D8558-25 | 운송 상태·이정표·운송 단위 식별자·공급망 추적·데이터 검증을 위한 물류 이벤트 어휘와 데이터 연결 기준. [R17][R18][R19] | 운송 이벤트의 의미를 표준화하지만, 배차 정책의 비용 절감이나 생산 라인 정지 예측 정확도를 보장하지 않음. |
| SAE J2940_202002 | 모델 기반 제품 신뢰성·신뢰도 주장에 V&V와 정량적 confidence를 연결하는 지침. [R21] | 자동차 제품 신뢰성 평가가 주된 범위이며, 이산사건 물류 시뮬레이션에 직접 적용되는 KPI 허용 밴드는 아님. |
| ASTM F3601-23 | 구조 유한요소 모델의 검증·확인에 관한 실무 표준. [R20] | 항공기 구조 FEM 범위다. 물류 DES의 오차 허용치로 전용할 수 없음. |
| ASME VVUQ 50.1-2025 / VVUQ 20.1-2024 | 고급 제조 계산 모델의 생애주기에서 VVUQ를 관리하고, 여러 검증 변수의 오차를 다변량으로 평가하는 참고 기준. [R22][R23] | VVUQ 20.1은 CFD/열전달 계열 점별 검증 접근에서 확장된 다변량 지표다. DES에 적용할 때는 KPI의 상관·분포·시간창에 맞춰 재설계해야 함. |

### 2.2 VDI 3633: “검증을 했다”가 아니라 수용 기준을 먼저 정한다

VDI 3633 Blatt 13은 이 질문에 가장 직접적으로 연결되는 VDI 문서다. VDI 공식 페이지는 이 문서를 2023년 2월 발행된 초안(Draft)으로 표시하고, 이의 제기 기간이 2023년 7월 31일 종료됐다고 안내한다. 공개 설명은 데이터 취득·가공, 시뮬레이션 모델 작성, 실험 수행, 결과 분석까지 V&V가 이어진다고 명시한다. [R01]

현장 프로젝트에서는 모델을 만든 뒤 오차를 보고 합격 여부를 정하지 말고, 모델을 사용하기 전에 다음을 문서화하는 것이 적절하다.

- 이 모델로 어떤 운영 결정을 내릴 것인가?
- 어떤 KPI가 그 결정의 성패를 나타내는가?
- KPI의 실제값은 어느 시스템의 어떤 이벤트로 산출하는가?
- 기준 기간과 적용 모집단은 무엇인가?
- 측정 시스템 자체의 오차는 어느 정도인가?
- 어떤 오차가 나면 정책 순위 또는 의사결정이 바뀌는가?
- 어떤 공장·교대·수요·고장 유형까지 모델의 사용 범위로 인정하는가?

VDI 3633의 실무적 메시지를 “5% 오차면 통과”처럼 축약하면 안 된다. 공개 자료에서 확인되는 것은 수용 기준을 정해야 한다는 구조이지, 모든 물류 모델에 동일한 숫자를 적용하라는 지침이 아니다. [R01]

### 2.3 VDI 4486: 물류는 기술 가동률만으로 판정하지 않는다

VDI 4486의 성능가용도는 물류 시스템이 약속한 처리 서비스를 실제로 수행하는지를 본다. VDI의 공개 설명은 전통적인 구성요소별 상대 가용률(usable time / total operating time) 대신, 자재 흐름 시스템이 수행해야 하는 기능·성능에 초점을 두고 대기시간 또는 리드타임을 사용한다고 설명한다. [R04]

VDI 4486을 다룬 Güller, Hegmanns & Kuhn(2016)은 대기시간 기준과 지연 물량 기준의 성능가용도 계산 예를 제시한다. 실무에서 사용할 수 있는 두 가지 단순 형태는 다음과 같다. [R35]

\[
\eta_W = \frac{T_B-T_W}{T_B}
\]

\[
\eta_L = \frac{N-n}{N}
\]

- \(\eta_W\): 대기시간 기준 성능가용도
- \(T_B\): 관찰 기간 또는 기준 운전시간
- \(T_W\): 관찰 기간에 발생한 총 대기시간
- \(\eta_L\): 지연 적재 단위 기준 성능가용도
- \(N\): 관찰한 전체 적재 단위 수
- \(n\): 정해진 시간 내 처리되지 못한 지연 적재 단위 수

이 지표는 설비가 고장 상태가 아니더라도 상류 공급 부족, 하류 막힘, 대기열, 물류 우선순위 오류 때문에 실제 서비스가 지연되는 상황을 드러낸다. 자동차 인바운드 물류에서는 “트럭이 움직일 수 있었는가?”와 “필요한 부품이 조립 배치 시작 전에 도착했는가?”가 서로 다른 질문이므로, 기술 가동률과 서비스 성능을 별도 KPI로 두는 편이 타당하다. [R04][R35]

### 2.4 VDI 4497: 제어 로직 에뮬레이션과 운영 KPI 검증을 분리한다

VDI 4497은 자동화 물류 시스템의 실현 과정에서 에뮬레이션을 사용하는 가이드다. 실제 제어 기술과 물류 시스템을 연결해 PLC·제어 프로그램·설비 인터페이스의 동작을 시험하는 데 적합하다. VDI의 설명은 에뮬레이션이 원래 시스템과 같은 데이터를 받고 같은 프로그램을 실행해 같은 결과를 내도록 가상 모델을 실제 제어 기술에 연결하는 방식이라고 설명한다. [R02]

실무에서 다음 세 가지는 구분해야 한다.

1. **제어 로직 검증**: 실제 제어 프로그램이 인터페이스·상태 전이·안전 인터록을 예상대로 수행하는가?
2. **물리·운영 모델 확인**: 이동시간, 적재·하역시간, 대기열, 생산·소비량이 실제 시스템과 맞는가?
3. **정책 효과 확인**: 새 배차·보충 정책을 실제로 적용했을 때 비용·OTIF·정지시간이 개선되는가?

에뮬레이션에서 첫 번째가 통과했다고 해서 두 번째와 세 번째가 자동으로 통과하는 것은 아니다. 특히 실공장에 정책을 적용하기 전에는 시뮬레이션의 baseline fidelity와 정책 효과의 외부 확인을 별도 게이트로 두는 것이 좋다. [R02][R25][R28]

### 2.5 VDI 4490·ISO 22400-2·SEMI: KPI 정의가 먼저다

VDI 4490은 입고부터 출하까지 운영 물류 지표를 체계적으로 정리한 현장 참고 문서다. ISO 22400-2는 제조 운영 KPI를 공식, 구성 요소, 시간 거동, 단위·차원, 사용자 그룹, 생산 방법과 함께 정의하는 표준으로 BSI가 소개한다. 두 문서의 공통된 실무적 가치는 “이용률” 또는 “처리량”이라는 이름만으로는 KPI가 완성되지 않는다는 점이다. [R03][R13]

반도체 설비는 SEMI E10, E79, E116을 통해 상태·가용성·생산성·성능 추적을 표준화한다. SEMI E10은 장비 신뢰성·가용성·유지보수성·이용률을 측정하는 상태 체계를 제공하고, E79는 장비 생산성 측정을 다루며, E116은 장비 성능 추적을 다룬다. [R08][R09][R10]

따라서 공장 시뮬레이터에서 “utilization = busy time / total time” 한 줄만 저장하면 부족하다. 분모가 계획 운전시간인지, 교대시간인지, 설비가 생산 가능한 시간인지, 실제 생산이 가능한 시간인지 구분해야 한다. SEMI 장비 상태를 차량·도크에 적용할 때도 동일한 분모를 강제하지 말고 각 객체의 상태 의미를 정의해야 한다. [R08][R09][R10]

### 2.6 ASTM·SAE·ASME: 물류 이벤트·신뢰도·모델 생애주기

ASTM F3682-25는 운송 전·중·후 단계와 상태를 정리하는 Goods Movement Process 용어 표준이다. ASTM F3804-26은 Goods Movement Process Code를 운송 단위 식별자와 연결하는 방식을 다룬다. ASTM D8558-25는 공급망 추적성·인증·검증·감독을 다룬다. 이 문서들은 시뮬레이션 입력 데이터의 이벤트 의미와 출처 추적을 정리하는 데 쓸 수 있지만, 시뮬레이션 KPI의 예측 오차를 인증하지는 않는다. [R17][R18][R19]

ASTM F3601-23은 구조 유한요소 모델의 V&V에 관한 문서로, 물류 DES와 적용 분야가 다르다. “ASTM에도 V&V 표준이 있으므로 물류 모델에도 같은 허용치가 적용된다”고 해석하면 안 된다. [R20]

SAE J2940_202002는 제품 신뢰성 평가에서 모델 기반 정량 결과에 정량적 confidence를 함께 제시해야 한다는 원칙을 설명한다. 자동차 물류 DES에 직접 적용되는 표준은 아니지만, “개선율 숫자만 보고하고 불확실성은 생략하는” 보고 방식을 피하는 데 유용한 인접 기준이다. [R21]

ASME VVUQ 50.1-2025는 고급 제조 계산 모델의 생애주기(요구사항 설정, 모델 개발, 배포, 사용·유지, 폐기)에 VVUQ를 포함하는 가이드다. VVUQ 20.1-2024는 여러 검증 변수와 여러 위치·시점의 차이를 다변량으로 평가하는 지표를 제시한다. 처리량·리드타임·이용률처럼 상관된 KPI를 함께 평가하려는 프로젝트에는 유용한 참조지만, DES의 KPI 정의·분모·표본 구조를 별도로 정해야 한다. [R22][R23]

---

## 3. KPI와 오차의 운영 정의

### 3.1 처리량(throughput)

조립·생산 처리량은 일정한 관찰창에서 완료된 양품 수량을 계획 생산시간으로 나눈 값으로 정의한다.

\[
TH_{\mathrm{prod}} =
\frac{Q_{\mathrm{good}}}{T_{\mathrm{planned}}}
\]

- \(Q_{\mathrm{good}}\): 관찰창에서 완료된 양품 수량 [개, 대, lot]
- \(T_{\mathrm{planned}}\): 해당 생산이 예정된 시간 [h]
- \(TH_{\mathrm{prod}}\): 처리량 [개/h, 대/h, lot/h]

입고 처리량은 다음처럼 별도 정의한다.

\[
TH_{\mathrm{inbound}} =
\frac{Q_{\mathrm{received}}}{T_{\mathrm{dock-open}}}
\]

- \(Q_{\mathrm{received}}\): 실제 입고 처리된 수량 [pallet, box, piece]
- \(T_{\mathrm{dock-open}}\): 도크가 실제 운영 가능했던 시간 [h]

주문 건수/시간은 수량/시간과 다르다. 작업지시 수량이 다르면 완료 주문 수만 세는 방식은 생산량을 왜곡할 수 있다. 또한 생산 완료량, 도크 입고량, 차량 배송량은 서로 다른 시스템 경계의 처리량이므로 하나의 “throughput” 필드로 합치지 않는다. KPI 정의와 단위·시간창을 명시하는 ISO 22400-2 및 VDI 4490의 사용 취지에 맞춰 각 경계를 따로 기록한다. [R03][R13]

### 3.2 리드타임(lead time), 사이클타임, 지각

작업지시 \(i\)의 리드타임은 릴리스 시각부터 완료 시각까지로 정의한다.

\[
L_i = t_{\mathrm{close},i}-t_{\mathrm{release},i}
\]

- \(t_{\mathrm{release},i}\): 작업지시가 실행 가능한 상태로 발행된 시각 [s, min, h]
- \(t_{\mathrm{close},i}\): 작업지시가 완료·마감된 시각
- \(L_i\): 작업지시 리드타임

납기 지각은 다음과 같다.

\[
T_i = \max(0,\ t_{\mathrm{close},i}-t_{\mathrm{due},i})
\]

- \(t_{\mathrm{due},i}\): 약속 납기 시각
- \(T_i\): 지각시간 [s, min, h]

리드타임을 평균 하나로만 보고하지 않는다. 중앙값 \(P50\), 상위 꼬리 \(P90\) 또는 \(P95\), 그리고 관찰창 종료 시점의 미완료 주문 수를 함께 기록한다. 주문이 관찰창 종료 시점에 미완료라면 리드타임이 0인 것이 아니다. 완료 시각을 아직 관측하지 못한 우측 검열(right-censoring) 관측이다. 이런 주문을 평균 리드타임 계산에서 단순 삭제하면 늦게 끝나는 주문이 표본에서 빠져 리드타임이 낙관적으로 보일 수 있다.

프로젝트의 평가 장부처럼 작업지시가 닫힐 때만 지각 비용을 부과하는 구조라면, 종료 시점 미완료 주문을 별도 상태로 기록해야 한다. 그렇지 않으면 시뮬레이션 종료 직전에 늦은 주문을 더 많이 완료한 정책이 더 높은 지각 비용을 내고, 늦은 주문을 미완료로 남긴 정책은 지각 비용을 덜 내는 역전이 생길 수 있다. 이 문제는 “모델이 실제를 맞추는가”와 별도로 평가 장부의 정의를 검증해야 하는 이유다.

### 3.3 이용률(utilisation)과 가용성(availability)

일반적인 이용률은 다음처럼 정의할 수 있지만, 분모와 busy 상태의 의미를 반드시 명시해야 한다.

\[
U = \frac{T_{\mathrm{busy}}}{T_{\mathrm{scheduled}}}
\]

- \(T_{\mathrm{busy}}\): 정의한 busy 상태에 머문 시간
- \(T_{\mathrm{scheduled}}\): 대상 설비·차량이 계획상 이용 가능했던 시간
- \(U\): 이용률 [0,1] 또는 [%]

차량의 busy time을 적재 운전만으로 정의할지, 빈 이동·상하차·도크 대기까지 포함할지는 분석 질문에 따라 달라진다. 권고는 다음 두 지표를 분리하는 것이다.

\[
U_{\mathrm{service}} =
\frac{T_{\mathrm{loaded\ travel}}+
T_{\mathrm{empty\ reposition}}+
T_{\mathrm{load/unload}}}
{T_{\mathrm{fleet\ scheduled}}}
\]

\[
U_{\mathrm{queue}} =
\frac{T_{\mathrm{dock\ queue}}+
T_{\mathrm{other\ waiting}}}
{T_{\mathrm{fleet\ scheduled}}}
\]

빈 복귀나 재배치가 정책상 필요한 활동이라면 이를 “비생산”으로 한 번에 묶지 않는다. 반대로 대기시간을 busy에 포함하면 이용률은 올라가도 서비스 효율은 나빠질 수 있다. 그러므로 busy, queue, planned downtime, unplanned downtime, off-shift를 원시 상태로 남기고 보고서에서 분모를 선택해야 한다.

반도체 설비의 OEE는 장비 상태 정의를 전제로 한 지표다. SEMI E10/E79에 기반한 Wang & Pan(2011)의 설명에서는 다음 구성 요소가 사용된다. [R08][R09][R11]

\[
OEE = A \times O \times R \times Q
\]

\[
A = \frac{T_{\mathrm{uptime}}}{T_{\mathrm{total}}}
\qquad
O = \frac{T_{\mathrm{productive}}}{T_{\mathrm{uptime}}}
\]

\[
R =
\frac{Q_{\mathrm{actual}}}
{Q_{\mathrm{theoretical\ throughput}}\times T_{\mathrm{productive}}}
\qquad
Q =
\frac{Q_{\mathrm{actual}}-Q_{\mathrm{rework}}-Q_{\mathrm{scrap}}}
{Q_{\mathrm{actual}}}
\]

- \(A\): 가용 효율(available efficiency)
- \(O\): 운영 효율(operation efficiency)
- \(R\): 속도·생산률 효율(rate efficiency)
- \(Q\): 품질 효율(rate of quality)
- \(T_{\mathrm{uptime}}\): 장비 uptime
- \(T_{\mathrm{productive}}\): 실제 생산시간
- \(Q_{\mathrm{actual}}\): 실제 생산량
- \(Q_{\mathrm{theoretical\ throughput}}\): 이론 단위 처리능력
- \(Q_{\mathrm{rework}}\), \(Q_{\mathrm{scrap}}\): 재작업·폐기량

이 OEE 분해는 장비 생산성 측정에는 유용하지만, 차량·도크·창고의 물류 서비스 지표와 동일하지 않다. 물류 시뮬레이션은 OEE를 그대로 복사하지 말고, 운송 서비스 이용률·대기율·도크 점유율·정시 입고율을 별도 정의한다. [R08][R09][R11]

### 3.4 모델 오차

실측값을 \(y_i\), 시뮬레이션 값을 \(\hat y_i\)라 하면 오차는 다음과 같다.

\[
e_i = \hat y_i-y_i
\]

\[
Bias = \frac{1}{n}\sum_{i=1}^{n} e_i
\]

\[
MAE = \frac{1}{n}\sum_{i=1}^{n}|e_i|
\]

\[
RMSE = \sqrt{\frac{1}{n}\sum_{i=1}^{n}e_i^2}
\]

\[
WAPE = \frac{\sum_{i=1}^{n}|\hat y_i-y_i|}
{\sum_{i=1}^{n}|y_i|}\times100\%
\]

- Bias: 평균 과대·과소 예측 방향 [단위 동일]
- MAE: 평균 절대 오차 [단위 동일]
- RMSE: 큰 오차에 더 큰 가중치를 주는 제곱평균제곱근 오차 [단위 동일]
- WAPE: 실제값 합으로 정규화한 절대오차 [%]

처리량의 오차는 상대 백분율로, 이용률은 %가 아니라 **퍼센트포인트(%p)** 차이로, 리드타임은 분·시간 단위 절대오차와 P50/P90의 차이로 함께 보고하는 것이 해석에 유리하다. 실제값이 0에 가깝거나 0인 KPI에는 MAPE가 불안정하므로 WAPE 또는 절대오차를 사용한다.

### 3.5 정책 개선 효과와 불확실성

정책 \(\pi\)와 기준 정책 \(\pi_0\)를 동일한 시드·시나리오에서 실행한 짝 차이를 다음과 같이 둔다.

\[
d_j = Y_j(\pi)-Y_j(\pi_0)
\]

- \(j\): 독립 시드 블록 또는 독립 운영 에피소드
- \(Y_j\): 비용·OTIF·처리량 등 사전 정의된 KPI
- 비용 KPI라면 음수 \(d_j\)가 개선, OTIF라면 양수 \(d_j\)가 개선

짝 차이의 평균과 95% 신뢰구간은 다음과 같다.

\[
\bar d = \frac{1}{n}\sum_{j=1}^{n}d_j
\]

\[
CI_{95\%} =
\bar d \pm t_{n-1,0.975}\frac{s_d}{\sqrt n}
\]

여기서 \(s_d\)는 짝 차이의 표준편차다. 실제 공장 관측은 plant-day 또는 shift episode로 군집화해 재표집하고, 시뮬레이션은 독립 난수 시드 블록을 재표집한다. 동일한 시드에서 여러 주문·틱이 나왔다고 표본 수를 늘리지 않는다.

여러 정책이 동일한 baseline을 공유하면 각 정책과 baseline의 차이는 서로 상관된다. 기준판을 공유했다는 이유로 각 비교를 독립 표본으로 취급하지 않는다. 여러 정책 중 가장 좋은 결과만 사후 선택하면 우연히 유리한 정책이 선택될 가능성이 커지므로, 주요 비교를 사전 등록하거나 다중 비교 보정을 적용한다.

### 3.6 측정 불확실성

관측 KPI 자체도 완벽하지 않다. 시간 동기화, 수량 계수, 상태 분류, 누락 이벤트, 데이터 정정에 불확실성이 있다. 독립적인 측정 불확실성 성분 \(u_i\)를 결합할 때 GUM의 표준 불확실성 전파 원리를 적용할 수 있다.

\[
u_c^2 =
\sum_i c_i^2u_i^2+
2\sum_{i<j}c_ic_j u_{ij}
\]

\[
U = k u_c
\]

- \(u_i\): 입력량 \(i\)의 표준 불확실성
- \(c_i\): 측정량에 대한 민감도 계수
- \(u_{ij}\): 두 입력량의 공분산 항
- \(u_c\): 결합 표준 불확실성
- \(U\): 확장 불확실성
- \(k\): 포함인자(coverage factor)

정규 근사와 적절한 자유도 조건에서 \(k\approx2\)는 대략 95% 포함수준의 확장 불확실성에 자주 사용되지만, 표본 수·분포·상관관계가 다르면 자동으로 95%가 되는 것은 아니다. [R24]

IEC 62264-2:2026의 공개 설명은 값·수량·기간 속성에 측정 불확실성 하위 속성을 포함한다고 명시한다. 따라서 프로젝트의 공통 데이터 모델에도 KPI 값만 저장하지 말고 measurement_uncertainty, uncertainty_unit, coverage_factor, source_timestamp, quality_flag를 함께 보관하는 방향이 적절하다. [R12]

---

## 4. 현장에서 실제로 공개된 검증 방식과 숫자

### 4.1 Siemens Digital Logistics: 기가팩토리 — 과거 데이터가 없을 때의 검증

Siemens Digital Logistics의 2024년 기가팩토리 사례는 신규 배터리 공장의 공급망·내부 물류를 계획하면서 역사 데이터가 부족한 상황을 다룬다. 미래 생산량은 고객의 램프업 계획에서 만들고, 물류 흐름은 그 계획에서 도출했다. Plant Simulation 디지털 트윈으로 가정과 물류 설계를 검토하고 통계 실험을 수행했다고 설명한다. 이는 그린필드 프로젝트에서 실제 운영 로그 대신 계획 수요·생산 램프업을 기준으로 설계 가정을 시험하는 방법을 보여준다. 다만 실제 공장과의 사후 예측 오차나 독립 홀드아웃 결과는 공개하지 않는다. [R25]

### 4.2 Siemens / KS Industry Solutions: 디지털 트윈의 사업 효과 주장과 검증 정확도는 다르다

Siemens의 2026년 사례는 Plant Simulation과 Process Simulate를 사용한 가상 커미셔닝·생산 흐름 최적화를 소개한다. 고객 사례로 처리량 최대 15% 증가, 효율 10~20% 개선 등의 수치를 제시하지만, 이 숫자는 벤더가 보고한 사업 효과 주장이다. 공개 페이지에는 KPI별 실제값 대 예측값의 오차, 표본 수, 홀드아웃 기간, 95% 신뢰구간이 제시되지 않는다. 따라서 이 수치를 “모델의 예측 오차가 15% 이내” 같은 정확도 수치로 해석하면 안 된다. [R26]

### 4.3 Simio: 칠레 지역 유통센터 — 1년 SAP 데이터, 주간 비교, 전문가 검토

De la Fuente, Gatica, Smith(2019, Winter Simulation Conference 발표 사례)는 음료 유통센터의 인바운드 트럭·창고·인력·출하를 Simio로 모델링했다. 회사 SAP에서 2016년 10월부터 2017년 9월까지 1년 데이터를 사용했고, 주별 시뮬레이션 창고 용량과 실제 주별 값을 비교했다. [R28]

이 사례에서 공개된 검증 절차는 다음과 같다.

- 주별 시뮬레이션 결과와 실제 창고 용량을 비교했다.
- 두 비대응 표본 평균을 Student t-test로 비교했고, 등분산을 가정해 95% 신뢰수준에서 통계적으로 유의한 차이가 없다고 보고했다.
- 생산·작업 준비시간의 역사 기록이 부족해 해당 부분은 회사 전문가 판단으로 확인했다.
- 도착 프로세스의 경우 36회 반복 실행을 사용해 주별 트럭 도착 기대값을 맞췄다.
- 월별 수요 시나리오의 낙관·비관 조건을 예측치보다 각각 5% 높고 낮게 설정했다.
- 창고 점유율 80%를 증설 검토 신호로 사용했고, 기대 수요 조건의 시뮬레이션 점유율은 84.27%, 낙관 조건 84.92%, 비관 조건 82.47%였다. 이 80%는 창고 용량 계획 기준이지 모델 검증 오차 허용치가 아니다. [R28]

이 사례에서 실무적으로 배울 점은 세 가지다.

1. 도착 프로세스의 분포를 무조건 Poisson으로 가정하지 않고 실제 주별 데이터를 점검했다. 특정 공급 지역의 도착 수 분산/기댓값 비가 2.23으로 나타나 비정상 Poisson 가정이 적절하지 않다고 판단했다.
2. 과거 자료가 부족한 작업시간은 전문가 판단으로 보완했다. 이는 현장 실무에서 흔히 필요한 방법이지만, 전문가 판단은 독립적인 수치 검증보다 약한 근거로 표시해야 한다.
3. 95% 유의성 검정에서 차이가 유의하지 않다는 결과는 “동등하다”는 증명이 아니다. 공개 사례는 오차의 절대 크기, 신뢰구간, 사전 동등성 한계를 제시하지 않는다. 공개 설명에서 별도의 시간상 홀드아웃 기간도 확인되지 않는다. [R28]

### 4.4 Festo CP Factory: 실제 생산 셀과의 비교에서 관측된 2.9~10.0% 오차

ElMoaqet & Eltobgy(2026, Applied Sciences 16(18), 9356)는 CP Factory 생산 셀을 대상으로 IT/OT 통합, MES 제어, 이산사건 시뮬레이션을 다룬다. 실제 컨베이어·캐리어·배치·융합 조건을 바꾸며 하드웨어 결과와 Plant Simulation 결과를 비교했다. 공개 보고 수치에서 27개 구성의 평균 오차는 약 2.9~10.0% 범위로 제시된다. [R29]

보고된 실험의 세부 조건을 같이 봐야 한다.

- 27개 하드웨어 구성은 캐리어 수·배치 크기·융합 설정의 조합으로 구성됐다.
- 실제 반복시험 5회와 변동계수 1.1% 미만은 모든 27개 조건에 적용된 것이 아니라, 배치 크기 32개·융합 2개라는 고정 조건에서 캐리어 수 1·2·3개를 비교한 세 조건에 해당한다.
- 캐리어 수가 늘어날수록 오차가 커지는 원인으로 컨베이어 stop/queue 로직의 모델 누락이 논의됐다.
- 논문 본문은 약 5%를 흔히 인용되는 제조 DES 검증 임계값으로 언급하지만, 그 숫자는 VDI·SEMI·VDA의 공통 표준 허용치가 아니다. 해당 논문의 특정 생산 셀·모델 경계·측정 조건에서 나온 경험적 결과로만 취급해야 한다. [R29]

이 사례가 자동차 인바운드 물류에 주는 교훈은 “5%면 통과”가 아니라 **오차가 모델 구조의 누락된 대기·차단·정체 로직에 따라 커질 수 있으므로, 처리량만 맞추지 말고 큐·차단·상태 전이도 확인해야 한다**는 것이다.

### 4.5 반도체 현장: OEE 데이터의 미분류 손실을 자동 수집으로 줄인 사례

Wang & Pan(2011, Expert Systems with Applications 38(5), 5764–5773)은 반도체 조립 공정의 wire bonder 장비에서 설비 통신과 MES를 연결한 자동 데이터 수집(ADC)을 구현했다. 수동 기록에서 약 6%였던 미확인 OEE 손실 비율이 자동 수집 적용 후 거의 0%로 줄었다고 보고했다. lot가 끝날 때 UPH를 자동 수집해 스톱워치 기반 수작업 측정의 정확도·시의성 문제도 줄였다. [R11]

이 수치는 시뮬레이션 예측 오차가 6%에서 0%가 되었다는 뜻이 아니다. **모델을 검증하기 전에 실제 측정 데이터의 품질부터 개선해야 한다**는 현장 사례다. 실제 상태를 자동 감지하고 시간 구간을 기록하는 일이 수동 분류보다 신뢰성 있는 입력을 제공한다는 점이 핵심이다. [R11]

### 4.6 AnyLogic: RMSE 보정과 반복 수의 신뢰수준은 서로 다르다

AnyLogic의 Calibration Experiment는 실측 데이터와 모델 출력의 차이를 RMSE 등으로 평가하며 파라미터를 보정하는 벤더 기능이다. 문서에는 반복 실행 평균의 신뢰수준을 95%, 90%, 85% 등으로 설정하는 옵션도 설명되어 있다. [R27]

여기서 두 숫자를 혼동하면 안 된다.

- RMSE 최소화는 보정 데이터에 대한 적합도를 높이는 절차다.
- 95% 신뢰수준은 반복 실행 평균의 통계적 정밀도를 정하는 옵션이다.
- 어느 것도 별도의 홀드아웃 실제 데이터에 대한 예측 오차가 5% 이내임을 보장하지 않는다.

보정 데이터와 검증 데이터를 같은 기간에서 가져오면 과적합을 발견하기 어렵다. 벤더의 Calibration 기능을 쓸 때도 시간·공장·시나리오 단위의 분리된 검증 집합을 별도로 관리해야 한다. [R27]

---

## 5. 처리량·리드타임·이용률의 허용 오차 범위: 확인된 것과 확인되지 않은 것

### 5.1 공개된 숫자의 의미

| 공개 숫자 | 실제 의미 | 허용 오차 표준으로 전용 가능한가? |
|---|---|---|
| CP Factory 구성별 평균 오차 약 2.9~10.0% | 특정 컨베이어 생산 셀의 하드웨어와 시뮬레이션 결과 차이. 모델에 누락된 stop/queue 로직에 따라 차이가 커짐. [R29] | **불가.** 생산 셀·측정 조건·모델 구조에 한정된 실측 사례다. |
| CP Factory 일부 조건의 5회 반복시험 CV <1.1% | 캐리어 수 1·2·3개, 배치 32개, 융합 2개 조건에서의 실제 반복성. [R29] | **불가.** 27개 구성 전체의 불확실성이나 자동차 물류 모델의 오차를 뜻하지 않는다. |
| Simio 사례의 95% t-test | 주별 시뮬레이션과 실제 창고 용량의 평균 차이가 유의하지 않다고 보고한 통계 검정. [R28] | **불가.** 동등성 한계·오차 CI가 없으면 “실제와 충분히 같다”는 증명은 아니다. |
| Simio 사례의 수요 시나리오 ±5% | 예측 수요에 대해 저·고 수요 시나리오를 설정한 실험 입력. [R28] | **불가.** 입력 시나리오 범위이지 모델의 정확도 기준이 아니다. |
| Simio 사례의 창고 점유율 80% | 창고 증설 검토를 위한 운영 용량 기준. [R28] | **불가.** 이용률의 운영 경보값이지 예측 오차 밴드가 아니다. |
| SEMI OEE 데이터 미확인 손실 6% → 거의 0% | 자동 데이터 수집을 통해 수동 기록의 미분류 손실을 줄인 데이터 품질 개선. [R11] | **불가.** 모델 출력 오차가 아니다. |
| AnyLogic 95/90/85% confidence 옵션 | 반복 시뮬레이션 평균의 통계적 정밀도 설정. [R27] | **불가.** 모델의 실세계 예측 정확도 기준이 아니다. |
| Siemens 사례의 사업 효과 수치 | 신규 기가팩토리 설계·생산 라인 최적화에서 벤더가 보고한 사업 효과. [R25][R26] | **불가.** 독립 홀드아웃 예측 오차가 아니라 사업 효과 주장이다. |

### 5.2 실무적으로 정할 수 있는 수용 밴드

표준에서 숫자를 찾지 못했으므로, 프로젝트는 목적별 허용 밴드를 다음처럼 사전 등록해야 한다.

| KPI | 오차 단위 | 사전 등록할 수용 기준 | 반드시 함께 볼 항목 |
|---|---|---|---|
| 생산·입고 처리량 | 상대 오차 [%] 또는 절대 [개/h] | \(|Bias_{TH}|\leq\delta_{TH}\), 그리고 P50/P90 운영 구간별 오차가 기준 안에 있는가 | 수요·제품 믹스·교대별 오차 |
| 작업지시 리드타임 | 분 또는 시간 | \(|\hat P50-P50|\leq\delta_{L50}\), \(|\hat P90-P90|\leq\delta_{L90}\) | 미완료 주문, 우측 검열, 납기 지각 |
| 차량·설비 이용률 | 퍼센트포인트 [%p] | \(|\hat U-U|\leq\delta_U\) | 분모, 계획 정지, 비계획 정지, 대기시간 |
| OTIF | 퍼센트포인트 [%p] | \(|\widehat{OTIF}-OTIF|\leq\delta_{OTIF}\) | 납기 코호트, 완료/미완료 분모 |
| 라인 정지시간 | 분/교대 또는 분/일 | \(|\hat T_{stop}-T_{stop}|\leq\delta_{stop}\) | 부품 부족 원인, 설비 고장과 물류 정지 구분 |
| 총 비용 | 비용 단위 또는 상대 오차 [%] | \(|\hat C-C|\leq\delta_C\) | 정지·지각·운송·재고 항목별 잔차 |

\(\delta\) 값은 표준에서 가져오는 것이 아니라 다음 세 조건으로 정한다.

1. **의사결정 민감도**: 오차가 이 정도면 정책 A와 B의 순위가 바뀌는가?
2. **경제적 중요성**: 오차가 비용·OTIF·라인 정지의 의사결정 한계를 넘어서는가?
3. **측정 불확실성**: 실제 KPI 자체가 가진 측정 오차보다 지나치게 좁은 수용 밴드를 설정하고 있지는 않은가?

수용 판정은 “차이가 통계적으로 유의하지 않다”만으로 끝내지 않는다. 사전에 정한 동등성 한계 \([-\delta,+\delta]\) 안에 오차의 신뢰구간 전체가 들어오는지 확인하는 것이 더 적절하다. 즉, 표본이 적어서 차이를 발견하지 못한 것과 실제 오차가 작다는 것을 구분한다. 다변량 KPI를 함께 볼 때는 ASME VVUQ 20.1 같은 다변량 검증 지표를 참고할 수 있지만, 물류 KPI의 스케일·상관·시간창을 반영해 지표를 설계해야 한다. [R22][R23]

### 5.3 이전 결과가 말해 주는 것과 말해 주지 않는 것

**확립된 결과**
- VDI·SEMI·ISO/IEC KPI 문서들은 KPI의 정의·상태·단위·시간창을 명확히 하는 데 도움을 준다. [R03][R08][R09][R10][R12][R13]
- 실제 데이터와 시뮬레이션을 비교하는 현장 사례가 존재하며, 실측 자료·전문가 판단·반복 실행을 함께 사용한다. [R25][R26][R28][R29]
- 입력 데이터 품질은 KPI와 모델 결과의 신뢰성에 직접 영향을 준다. 반도체 OEE 자동 수집 사례는 미확인 손실 비율을 크게 낮췄다. [R11]

**일반적 실무**
- 과거 운영 로그로 입력 분포와 파라미터를 설정하고, 일·주 단위 실제 결과와 모델 결과를 비교한다. [R25][R28]
- 제어·자동화 시스템은 에뮬레이션으로 별도 시험하고, 물류 서비스 KPI는 실제 운영 결과와 비교한다. [R02][R25]
- 반복 실행·전문가 검토·통계 검정을 혼합하지만, 공개 사례에서 홀드아웃·동등성 한계·정책 효과 CI가 모두 갖춰진 경우는 드물다. [R27][R28][R29]

**논쟁 또는 미확인**
- “제조 DES는 5% 이내면 유효하다”는 범용 기준: **not found**. CP Factory 논문에서 5% 언급이 나오지만 표준의 공통 허용치가 아니다. [R29]
- 물류 리드타임의 표준 허용 오차(분 또는 %): **not found**.
- 트럭·도크·공장 이용률의 시뮬레이션 예측 허용 오차(%p): **not found**.
- 자동차 인바운드 네트워크 전체의 공개 실측 데이터와 정책 A/B 짝 비교 데이터: **not found**.
- 기준판을 여러 정책이 공유하는 경우의 공장 실증 설계와 불확실성 수치: 공개된 사례에서 충분한 자료를 찾지 못했다. **not found**.

---

## 6. 공개 데이터·벤치마크·오픈소스 구현

### 6.1 공개 물류 데이터

**Vrani, Apostolidis, Kapoutsis, Kosmatopoulos(2025), “Delivering data: A real-world dataset for last-mile delivery optimization”, Data in Brief 61, 111762.** 3PL 기업의 주문관리 시스템에서 얻은 의약품 배송 문제를 바탕으로 9일치 운송 거리·시간 행렬을 제공한다. 하루 60~85개 배송 정류장이 있고, 각 날짜별 거리 행렬과 낙관·비관·최빈 교통 시나리오의 시간 행렬을 포함한다. 주소는 익명화되어 있으며, 시간 행렬은 실제 배송 경로의 GPS 측정값이 아니라 교통 데이터와 예측을 사용하는 API로 생성됐다. [R30][R31][R32]

- 쓸 수 있는 부분: 운송 구간 시간의 변동성, 경로 선택, 시간창 제약, VRP/Monte Carlo 입력 검증
- 쓸 수 없는 부분: 자동차 부품 공급업체의 실제 도크 도착·하역시간, 조립 라인의 all-parts-ready 조건, 작업지시 릴리스·납기, 라인 정지 비용
- 접근: 논문은 CC BY-NC 4.0으로 공개된 것으로 표시된다. 원 데이터는 Zenodo 기록에서 내려받을 수 있고, 저자 GitHub에는 다운로드·전처리 스크립트가 있다. 논문 라이선스와 데이터 파일의 재배포 조건은 같다고 가정하지 말고 Zenodo의 개별 라이선스를 다시 확인해야 한다. [R30][R31][R32]

**자동차 인바운드 물류 전체를 검증할 수 있는 공개 데이터셋:** not found. 특히 공급업체·부품별 출하, 실제 트럭 GPS, 도크 대기, 입고 수량, 공장 재고, 작업지시 릴리스·납기, 라인 정지, 동일 기간의 정책 변경 전후 결과를 함께 제공하는 공개 데이터는 확인하지 못했다.

**CP Factory 실측 자료:** 공개 논문 안에 실측 구성과 집계 결과가 있지만, 별도의 이벤트 단위 원시 로그 파일을 다운로드하는 공개 데이터 저장소는 확인하지 못했다. 따라서 공개 벤치마크의 독립적인 재실행보다는 논문에 공개된 구성·표·오차 범위를 참고하는 용도다. [R29]

### 6.2 오픈소스 구현

| 구현 | 라이선스·접근 | 검증에 쓸 수 있는 부분 | 주의점 |
|---|---|---|---|
| JaamSim | GitHub 공개 저장소, Apache-2.0. [R33] | 이산사건 모델·반복 실험·시나리오 비교의 공개 구현 참고 | 실제 자동차 공장에 대해 검증된 정확도나 실측 데이터가 포함된 것은 아님. |
| FactorySimPy | GitHub 공개 저장소, MIT. [R34] | Python 기반 제조 흐름·공정·자원 모델의 구성과 테스트 코드 참고 | 저장소의 “validated components” 표현을 외부 실공장 검증 증거로 간주하지 말 것. 독립된 공장 실측 정확도 벤치마크는 확인되지 않음. |
| Simio / Siemens Plant Simulation / AnyLogic | 상용 제품이며 공개 문서·사례를 제공. [R25][R26][R27][R28] | 실제 데이터 연결, 보정 실험, 실험 관리자, 운영 모델 구축의 벤더 실무 참조 | 모델 파일·현장 데이터·세부 실험 조건은 공개되지 않는 경우가 많음. |

### 6.3 공개 자료의 전이 가능성

- 마지막 배송 VRP 데이터는 운송시간·경로 모델의 입력 검증에는 유용하지만, 자동차 인바운드 공급망의 생산·재고·도크·라인 정지까지 검증하지 못한다. [R30][R31]
- CP Factory 사례는 컨베이어·캐리어·정체·stopper 로직을 검증하는 생산 셀 수준의 참조다. 트럭·공급업체·도크·공장 간 네트워크 수준의 검증 자료는 아니다. [R29]
- 오픈소스 DES 엔진은 구현 재현성과 실험 자동화에 도움을 주지만, 소스 코드가 공개되어 있다는 사실은 실제 공장에 대한 타당성을 뜻하지 않는다. [R33][R34]

---

## 7. 우리 시뮬레이터를 위한 재현 가능한 테스트

### 7.1 현재 프로젝트에 대한 가정과 검증 상태

프로젝트 제공 브리프에 따르면 메인 Leipzig 보드는 30초 단위 틱을 사용하고, 한 실행은 24,780틱(약 8.6일)이다. 보드는 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota-area Mikawa, Hyundai Asan, BMW Spartanburg를 모델로 한다. 공장은 필요한 모든 부품이 재고에 있고 수요가 있으며 라인이 비어 있을 때 배치를 시작한다. [프로젝트 제공 브리프: 2026-11-28, 내부·잠정 자료]

이 정보는 테스트의 시간창과 모델 경계를 정하는 데 사용할 수 있지만, 실제 공장 데이터는 아니다. 현재 제공된 자료에는 실제 공급업체 도착 로그, 실제 차량 GPS, 도크 대기, MES 생산 완료, 재고 스냅샷, 라인 정지 이벤트가 포함되어 있지 않다. 그러므로 아래 테스트를 두 단계로 나눈다.

- **단계 A — 내부 정책 비교 검증**: 동일 시드·시나리오에서 기준 정책과 후보 정책을 비교한다. 이는 시뮬레이터 내부에서 정책 차이를 재현하는 시험이다.
- **단계 B — 실제 운영 검증**: 실제 공장 운영 로그로 baseline과 held-out 기간을 재생해 모델 KPI를 실제값과 비교한다. 이 단계가 없으면 실공장 정확도 주장을 하지 않는다.

### 7.2 사전 등록할 평가 계약

실행 전에 아래 항목을 YAML 또는 JSON 형태로 고정한다.

| 필드 | 반드시 기록할 내용 |
|---|---|
| target_population | 공장·교대·요일·계절·수요·제품 믹스·운송 경로·고장 유형별 배포 비율 |
| decision_time | 의사결정 시각과 그 시각에 사용 가능한 정보 집합 \(\mathcal I_t\) |
| information_cutoff | 데이터의 event_time과 recorded_at 중 어떤 시각을 사용했는지 |
| sampling_unit | 실제 plant-day/shift/episode 또는 시뮬레이션 seed block |
| baseline_id | 봉인한 기준 정책·모델 버전·기준판 ID |
| holdout_id | 보정에 사용하지 않은 기간·시나리오·고장 유형 ID |
| pairing_key | 정책 간 공통 seed, scenario, fault type, plant, shift 식별자 |
| weighting | 희귀 원인 과표집 시 층별 배포 가중치 \(p_h\)와 표본 비율 \(q_h\) |
| metric_definition | 처리량·리드타임·이용률·OTIF·정지시간·비용의 공식과 분모 |
| uncertainty | 측정 불확실성, 시뮬레이션 CI, 데이터 품질 플래그 |
| acceptance_margin | KPI별 \(\delta_{TH},\delta_{L50},\delta_{L90},\delta_U,\delta_{OTIF},\delta_C\) |
| analysis_plan | 짝 비교, 군집 단위, 부트스트랩·신뢰구간, 다중 비교 처리 |
| invalidation_rule | 어떤 오차·편향·순위 역전·데이터 누락이 발생하면 방법을 기각하는지 |

### 7.3 기준판(Baseline) 구성

1. **보드·모델 고정**: EU-LEIPZIG 보드, 모델 버전, 차량·도크·공장 파라미터, 이동시간·운전휴식 규칙, 비용 장부를 해시로 고정한다.
2. **기준 정책 고정**: 현재 운영 정책을 기준 정책 \(\pi_0\)로 등록하고 변경 금지 상태로 봉인한다.
3. **기준 실행**: 24,780틱(30초 틱, 약 8.6일) 실행을 기준 시간창으로 사용한다. 난수 시드 목록과 초기 상태를 저장한다.
4. **기준 출력**: 완료 수량, 입고 수량, 작업지시 리드타임 P50/P90, OTIF, 라인 정지시간, 지각시간, 차량 이동·대기·상하차 시간, 도크 대기, 재고, 총 비용을 이벤트 원장과 함께 저장한다.
5. **실제 운영 데이터가 있으면** 동일한 기준 기간의 실제 로그를 함께 저장한다. 실제 자료가 없다면 이 단계는 “시뮬레이터 기준판”이지 “실공장 기준판”이라고 부르지 않는다.

### 7.4 홀드아웃(Held-out) 사례

홀드아웃은 단순히 새로운 난수 시드 하나를 쓰는 것보다 강해야 한다. 기준판 보정에 쓰지 않은 별도 운영 기간 또는 별도 조건을 선택한다.

권장 홀드아웃 사례:

- 동일 보드의 별도 8.6일 운영창
- 기준판에 사용하지 않은 교대·요일·수요 믹스
- 사전에 정의한 공급 지연, 도크 정체 또는 운송시간 급증 중 하나
- 가능하면 보정 기간과 다른 공급업체·경로·부품 믹스

실제 공장 로그가 있으면 홀드아웃 기간은 파라미터 조정·모델 선택에 절대 사용하지 않는다. 시뮬레이션에 입력하는 미래 사건은 두 목적을 구분한다.

- **모델 구조 검증용 역사 재생**: 실제로 발생한 미래 운송·정비·주문 이벤트를 외생 입력으로 제공할 수 있다. 이는 공정·대기열·재고·장부 계산의 재현성을 확인하는 데 쓴다.
- **운영 정책의 실전 예측 평가**: 의사결정 시점에 실제로 알 수 없었던 미래 도착·고장·교통 실적을 입력으로 제공하면 안 된다. 그 시점의 예측 또는 계획 정보만 사용해야 한다.

역사 재생에서 실제 미래 입력을 사용한 결과를 “운영자가 당시 알 수 있었던 정보만으로 얻은 예측”이라고 부르면 안 된다. 전자는 모델의 구조적 재현성, 후자는 실제 배포 환경의 예측 성능을 평가한다.

### 7.5 정책 비교와 시드 설계

- 모든 정책 팔은 같은 시나리오·고장 유형·시드 블록을 공유해 짝 비교한다.
- 기준판을 여러 정책에서 재사용할 때는 기준판 ID를 공유하고, 기준판을 여러 번 독립 관측한 것처럼 표본 수를 늘리지 않는다.
- 희귀 원인은 의도적으로 과표집할 수 있지만, 최종 배포 평균은 \(p_h\)로 가중한다. 원인별 결과도 별도 표로 유지한다.
- 시드 하나가 여러 시나리오에 반복 사용되면 시드 블록을 상위 군집으로 취급한다. 동일 시드의 여러 결과를 모두 독립 표본으로 계산하지 않는다.
- 시뮬레이션 시드와 실제 공장 plant-day는 서로 다른 독립 단위다. 시뮬레이션 반복 수를 실제 공장 표본 수로 오인하지 않는다.

### 7.6 평가할 KPI

| 계층 | KPI | 관측 경계 | 검증 질문 |
|---|---|---|---|
| 공장 생산 | 양품 처리량, 배치 완료량 | 생산 완료 이벤트 | 실제 교대별 생산량과 모델이 맞는가? |
| 작업지시 | 릴리스-완료 리드타임 P50/P90 | 작업지시 상태 이벤트 | 평균뿐 아니라 지연 꼬리도 재현하는가? |
| 공급 | 정시 입고율, 부품 준비율 | 예약·출발·도착·입고 이벤트 | 필요한 부품이 실제 필요한 시각에 준비되는가? |
| 물류 | 차량 서비스 이용률, 빈 이동, 도크 대기 | 차량·도크 상태 이벤트 | 차량 시간의 사용과 병목 위치가 맞는가? |
| 라인 | 부품 부족 정지시간 | 라인 정지 원인 이벤트 | 부품 부족에 의한 정지와 설비 정지를 구분하는가? |
| 서비스 | OTIF | 납기 코호트와 완료 이벤트 | 납기 대상 분모와 미완료 주문을 올바르게 처리하는가? |
| 경제 | 정지·지각·운송·재고 비용 | 장부 항목 | 비용의 원인과 합계가 실제와 맞는가? |

### 7.7 합격 조건

각 KPI에 대해 사전에 정한 허용 밴드 \(\delta_k\)를 사용한다.

- 처리량: 상대 오차와 편향이 \(\delta_{TH}\) 이내
- 리드타임: P50·P90 절대오차가 각각 \(\delta_{L50}\), \(\delta_{L90}\) 이내
- 이용률: 분모를 고정한 퍼센트포인트 오차가 \(\delta_U\) 이내
- OTIF: 동일한 납기 코호트와 미완료 처리 기준에서 오차가 \(\delta_{OTIF}\) 이내
- 정지시간·비용: 각 장부 항목 및 총합의 오차가 사전 기준 이내
- 원인별: 희귀 원인에서 특정 KPI가 수용 밴드를 벗어나지 않는지 확인
- 정책 개선: 평균 개선값뿐 아니라 짝 차이의 95% CI, 적용 모집단 가중치, 독립 단위 수를 함께 보고

하나의 홀드아웃 사례는 모델을 **기각**할 수는 있지만, 넓은 배포 모집단 전체에 대해 정확하다는 것을 입증하기에는 부족하다. 일반화 주장을 하려면 서로 다른 날짜·교대·수요·장애 유형을 포함한 여러 독립 에피소드가 필요하다.

### 7.8 이 방법을 무효화하는 결과

아래 중 하나라도 발생하면 해당 사용 범위에 대한 모델 또는 정책 평가 방법을 통과로 판정하지 않는다.

1. 홀드아웃의 핵심 KPI가 사전 등록한 오차 밴드를 벗어난다.
2. 기준판과 후보 정책의 순위가 홀드아웃에서 역전된다.
3. 전체 평균은 통과하지만 특정 공장·교대·고장 유형에서 오차가 체계적으로 커진다.
4. 희귀 원인의 배포 가중치 \(p_h\)를 확인할 수 없거나, 가중치가 극단적이어서 결과가 소수 관측에 좌우된다.
5. 기준판을 공유한 여러 비교를 독립 표본처럼 계산해 불확실성을 과소평가한다.
6. 실제 기록 시각과 사건 발생 시각이 혼합되어 미래 정보 누출이 발생한다.
7. 실측 데이터의 미확인·누락 상태가 커서 실제 KPI 자체의 기준값을 신뢰할 수 없다.
8. baseline replay는 맞지만 실제 정책 전환 후 결과가 다른 방향으로 나타난다. 이 경우 baseline fidelity만으로 후보 정책의 반사실적 효과를 주장할 수 없다.

### 7.9 정책 효과를 실제로 확인하는 마지막 단계

시뮬레이션은 한 시점에 정책 A와 B를 동시에 실제 공장에 적용할 수 없는 반사실 문제를 갖는다. baseline 실제값과 모델 baseline이 맞는다는 사실만으로 새로운 정책의 실제 개선 효과가 입증되지는 않는다.

실제 정책 효과를 확인하려면 가능할 경우 다음 중 하나를 사용한다.

- 공장·라인·운영 에피소드 단위의 무작위 정책 배정
- 운영 간섭을 고려한 교대·일자 단위 switchback 시험
- 충분히 비교 가능한 공장·기간을 이용한 매칭 비교
- 위험이 큰 정책은 shadow mode로 먼저 실행해 실제 배차와 제안 배차의 차이·결과를 기록하고, 이후 제한된 범위에서 단계적으로 적용

재고·차량 위치·운송 중인 물량이 다음 기간으로 넘어가므로 switchback에서는 이전 정책의 잔류 효과와 초기 상태 차이를 통제해야 한다. 실제 실험이 불가능하면 “시뮬레이션상 정책 효과”로 보고하고, “현장 실증으로 확인된 개선”이라고 표현하지 않는다.

---

## 8. 우리 프로젝트에 대한 구체 권고

1. **평가 원장에 KPI 정의 레코드를 추가한다.** KPI 이름뿐 아니라 단위, 분모, 시간창, 관측 경계, 제외 상태, 완료·미완료 처리, 데이터 출처를 버전 관리한다. VDI 4490·ISO 22400-2·SEMI E10/E79를 KPI 어휘의 참고 기준으로 삼는다. [R03][R08][R09][R13]

2. **이벤트 원장에 “당시 알 수 있었는가”를 추가한다.** 예측·예약·출발·도착을 분리하고, event_time과 recorded_at을 저장한다. ASTM F3682/F3804의 상태·운송 단위 개념을 참고해 운송 이벤트를 정규화한다. [R17][R18]

3. **차량·도크·공장 상태 모델을 분리한다.** SEMI E10의 설비 상태를 차량에 복사하지 않는다. 차량은 loaded travel, empty reposition, loading, unloading, queue, rest, maintenance, off-shift를 별도 기록한다. [R08][R09][R10]

4. **기술 가동률과 물류 서비스 성능을 함께 평가한다.** VDI 4486의 대기시간·지연 적재 단위 기반 성능가용도 관점을 참고하고, 공장 측에는 부품 준비율·라인 정지시간·OTIF를 함께 둔다. [R04][R35]

5. **정책 효과는 짝 차이와 배포 가중 평균으로 보고한다.** 같은 시드·시나리오의 paired difference를 계산하고, 희귀 원인은 층별로 과표집하되 최종 평균은 실제 발생 비율로 가중한다.

6. **baseline 재사용을 명시적으로 모델링한다.** 평가 원장에서 baseline_id와 pairing_key를 공유하고, 다수 정책이 같은 baseline을 쓰는 비교는 독립 표본으로 계산하지 않는다.

7. **수용 밴드는 프로젝트가 정한다.** CP Factory의 2.9~10.0%는 비교 가능한 사례 숫자로만 저장한다. 우리 물류 모델의 처리량·리드타임·이용률 허용치는 경제적 의사결정 민감도와 실제 측정 불확실성으로 정한다. [R29][R24]

8. **실제 공장 데이터가 없으면 “현실 검증” 상태를 미완료로 둔다.** 현재 8.6일·30초 틱의 내부 시드 비교는 정책 비교이지, BMW·Škoda·Toyota·Hyundai 실공장의 예측 정확도를 입증한 결과가 아니다. 실제 운영 로그가 확보되면 별도의 baseline 기간과 홀드아웃 기간을 구성한다.

9. **공개 데이터는 하위 모듈 검증에만 쓴다.** Vrani 등(2025)의 배송 행렬은 이동시간·경로 모델의 참고 자료로, CP Factory 사례는 컨베이어·캐리어·정체 로직의 참고 자료로 사용한다. 어느 쪽도 자동차 인바운드 전체 네트워크의 대체 검증 데이터는 아니다. [R29][R30][R31]

10. **모델의 신뢰성 정보를 결과와 함께 저장한다.** KPI 값, 측정 불확실성, 예측 오차, 표본 단위, CI, 적용 모집단, 데이터 출처, 모델 버전, 홀드아웃 ID를 하나의 결과 카드에 묶는다. IEC 62264-2:2026의 측정 불확실성 속성 및 ASME VVUQ 50.1의 모델 생애주기 접근을 참고한다. [R12][R22]

---

## 9. 참고문헌과 접근 URL

아래 URL은 본 보고서에서 인용한 공개 표준 소개·벤더 자료·논문·데이터·소프트웨어 저장소다. 유료 표준은 공개 카탈로그 설명만 확인했으며, 조항 전문을 읽은 것처럼 인용하지 않았다. 표준을 계약·감사 기준으로 사용할 경우 최신 라이선스 원문과 개정 상태를 구매·확인해야 한다.

- **[R01] VDI 3633 Blatt 13**, Simulation of Systems in Materials Handling, Logistics and Production — Verification and Validation, VDI 표준 카탈로그의 초안 안내(2023-02, 의견 제출 종료 2023-07-31).  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation

- **[R02] VDI 4497**, Use of Emulation in the Realization of Automated Logistics Systems, VDI 표준 카탈로그(2022-11).  
  https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-4497-use-of-emulation-in-the-realization-of-automated-logistics-systems

- **[R03] VDI 4490**, Operational Logistics Key Figures from Goods Receiving to Dispatch, VDI 표준 카탈로그.  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-4490-operational-logistics-key-figures-from-goods-receiving-to-dispatch

- **[R04] VDI 4486**, Reliability for Intralogistics — Performance Availability, VDI 표준 카탈로그(2012-03).  
  https://www.vdi.de/en/home/vdi-standards/details/vdi-4486-reliability-for-intralogistics-performance-availability

- **[R05] VDI 4499 Blatt 1–5**, Digital Factory series, VDI 표준 카탈로그.  
  https://www.vdi.de/en/home/vdi-standards/details/default-b4e7bee96019346f0f63364359bbdd31

- **[R06] VDI 4498 Blatt 1–2**, Supply Chain Management and Supply Chain Risk Management, VDI 표준 카탈로그.  
  https://www.vdi.de/en/home/vdi-standards/details/default-244d08a68abb1a5f307ffa20776163f1

- **[R07] VDA 6.8**, Logistics Process Audit, VDA QMC 교육·자격 안내.  
  https://vda-qmc.de/en/education/vda-6-8-process-auditor-qualification-id-961/

- **[R08] SEMI E10-0422**, Specification for Definition and Measurement of Equipment Reliability, Availability, and Maintainability (RAM) and Utilization, SEMI 표준 스토어.  
  https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization

- **[R09] SEMI E79-0422**, Specification for Definition and Measurement of Equipment Productivity, SEMI 표준 스토어.  
  https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity

- **[R10] SEMI E116-0726**, Specification for Equipment Performance Tracking, SEMI 표준 스토어.  
  https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking

- **[R11] Tai-Yue Wang & Hsiao-Chun Pan (2011)**, “Improving the OEE and UPH data quality by Automated Data Collection for the semiconductor assembly industry”, *Expert Systems with Applications*, 38(5), 5764–5773. DOI: 10.1016/j.eswa.2010.10.056.  
  https://doi.org/10.1016/j.eswa.2010.10.056

- **[R12] IEC 62264-2:2026**, Enterprise-control system integration — Part 2: Object and attribute models for manufacturing operations management, IEC Webstore.  
  https://webstore.iec.ch/en/publication/68534

- **[R13] BS ISO 22400-2:2014+A1:2017**, Key performance indicators for manufacturing operations management — Definitions and descriptions, BSI Knowledge.  
  https://knowledge.bsigroup.com/products/automation-systems-and-integration-key-performance-indicators-kpis-for-manufacturing-operations-management-definitions-and-descriptions

- **[R14] Guodong Shao (2024)**, “Manufacturing Digital Twin Standards”, *Proceedings of the 2024 International Conference on Engineering Digital Twins (EDTconf 2024)*; NIST 공개 자료.  
  https://www.nist.gov/publications/manufacturing-digital-twin-standards

- **[R15] Guodong Shao, Joe Hightower & William Schindel (2023)**, “Credibility consideration for digital twins in manufacturing”, *Manufacturing Letters*, 35, 24–28. DOI: 10.1016/j.mfglet.2022.11.009.  
  https://doi.org/10.1016/j.mfglet.2022.11.009

- **[R16] NIST**, Digital Twins for Advanced Manufacturing, 프로젝트 설명·표준화·VVUQ 계획, 2026-07-20 갱신.  
  https://www.nist.gov/programs-projects/digital-twins-advanced-manufacturing

- **[R17] ASTM F3682-25**, Standard Terminology for Goods Movement Process (GMP).  
  https://store.astm.org/f3682-25.html

- **[R18] ASTM F3804-26**, Standard Practice for Applying a Goods Movement Process Code as Suffix to the ISO Transport Unit Identifier.  
  https://store.astm.org/f3804-26.html

- **[R19] ASTM D8558-25**, Standard Guide for Supply Chain Traceability, Authentication, Verification, Validation, and Oversight Using Emerging Technologies Including Blockchain.  
  https://store.astm.org/d8558-25.html

- **[R20] ASTM F3601-23**, Standard Practice for Structural Finite Element Model Verification and Validation.  
  https://store.astm.org/f3601-23.html

- **[R21] SAE J2940_202002**, Use of Model Verification and Validation in Product Reliability and Confidence Assessments.  
  https://saemobilus.sae.org/standards/j2940_202002-use-model-verification-validation-product-reliability-confidence-assessments

- **[R22] ASME VVUQ 50.1-2025**, Guide to a Model Life Cycle Approach That Incorporates Verification, Validation, and Uncertainty Quantification.  
  https://www.asme.org/codes-standards/find-codes-standards/vvuq501-vvuq-50-1-guide-to-a-model-life-cycle-approach-that-incorporates-verification-validation-and-uncertainty-quantification

- **[R23] ASME VVUQ 20.1-2024**, Multivariate Metric for Validation.  
  https://www.asme.org/codes-standards/find-codes-standards/vvuq201-vvuq-20-1-multivariate-metric-for-validation

- **[R24] JCGM 100:2008**, Evaluation of measurement data — Guide to the expression of uncertainty in measurement (GUM), BIPM/JCGM.  
  https://www.bipm.org/en/committees/jc/jcgm/publications

- **[R25] Siemens Digital Logistics (2024)**, “The dawn of the gigafactory”, 신규 배터리 공장 물류 설계와 데이터 부족 상황에서의 디지털 트윈 계획 사례.  
  https://blogs.sw.siemens.com/digital-logistics/2024/06/19/the-dawn-of-the-gigafactory/

- **[R26] Rajvi Vaidya (2026)**, “Driving production flow and virtual commissioning with Plant Simulation & Process Simulate”, Siemens Tecnomatix / KS Industry Solutions 사례.  
  https://blogs.sw.siemens.com/tecnomatix/driving-production-flow-and-virtual-commissioning-with-plant-simulation-process-simulate/

- **[R27] AnyLogic Help**, Calibration Experiment documentation.  
  https://anylogic.help/anylogic/experiments/calibration.html

- **[R28] Rodrigo De la Fuente, Juan Gatica & Raymond L. Smith III (2019)**, “A Simulation Model to Determine Staffing Strategy and Warehouse Capacity for a Local Distribution Center”, *Proceedings of the 2019 Winter Simulation Conference*, Simio case study page.  
  https://www.simio.com/case-studies/a-simulation-model-to-determine-staffing-strategy-and-warehouse-capacity-for-a-local-distribution-center

- **[R29] ElMoaqet & Eltobgy (2026)**, “Implementation of an Industry 4.0 Smart Factory: IT/OT Network Integration, MES-Based Control, and Offline Production Optimization Using Discrete Event Simulation”, *Applied Sciences*, 16(18), 9356.  
  https://www.mdpi.com/2076-3417/16/18/9356

- **[R30] Anna Vrani, Savvas D. Apostolidis, Athanasios Ch. Kapoutsis & Elias B. Kosmatopoulos (2025)**, “Delivering data: A real-world dataset for last-mile delivery optimization”, *Data in Brief*, 61, 111762. DOI: 10.1016/j.dib.2025.111762.  
  https://doi.org/10.1016/j.dib.2025.111762

- **[R31] Vrani et al. original data**, Zenodo record.  
  https://zenodo.org/records/15310106

- **[R32] Vrani et al. data scripts**, GitHub repository.  
  https://github.com/annavrani/Delivering-Data

- **[R33] JaamSim**, open-source discrete-event simulation repository, Apache-2.0.  
  https://github.com/jaamsim/jaamsim

- **[R34] FactorySimPy**, open-source manufacturing simulation repository, MIT.  
  https://github.com/mbalci/FactorySimPy

- **[R35] Mustafa Güller, Tobias Hegmanns & Axel Kuhn (2016)**, “Performance Availability and Anticipatory Change Planning of Intralogistics Systems: A Simulation-Based Approach”, *Logistics Journal*.  
  https://proc.logistics-journal.de/article/download/788/766/6348

---

## 10. 최종 권고와 근거 URL 매핑

| 우리 프로젝트 권고 | 바꾸어야 할 실무 | 근거 URL |
|---|---|---|
| KPI의 정의·분모·시간창을 먼저 고정 | 처리량·리드타임·이용률·OTIF를 각기 다른 운영 경계와 단위로 정의하고, “이용률” 분모를 고정한다. | https://www.vdi.de/en/home/vdi-standards/details/vdi-4490-operational-logistics-key-figures-from-goods-receiving-to-dispatch ; https://knowledge.bsigroup.com/products/automation-systems-and-integration-key-performance-indicators-kpis-for-manufacturing-operations-management-definitions-and-descriptions ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| 의사결정 시점 정보와 실제 사건을 분리 | predicted·booked·en-route·delivered 상태를 분리하고 event_time과 recorded_at을 보존해 미래 정보 누출을 막는다. | https://store.astm.org/f3682-25.html ; https://store.astm.org/f3804-26.html |
| 물류 서비스 성능을 장비 가동률과 분리 | 대기시간·지연 적재 단위·부품 준비율·라인 정지시간을 함께 평가한다. | https://www.vdi.de/en/home/vdi-standards/details/vdi-4486-reliability-for-intralogistics-performance-availability ; https://proc.logistics-journal.de/article/download/788/766/6348 |
| 자동 상태 계측을 우선한다 | 수동 사유 입력에 의존하지 말고 MES·설비 통신·차량 이벤트를 자동 수집해 미확인 손실과 누락을 줄인다. | https://doi.org/10.1016/j.eswa.2010.10.056 ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking |
| baseline과 holdout을 분리한다 | 보정에 사용하지 않은 운영 기간·교대·수요·장애 조건으로 예측을 평가한다. | https://www.simio.com/case-studies/a-simulation-model-to-determine-staffing-strategy-and-warehouse-capacity-for-a-local-distribution-center ; https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing |
| 여러 정책이 baseline을 공유하는 구조를 보존한다 | 동일 시드의 짝 차이를 계산하고 공통 baseline을 독립 표본처럼 중복 계산하지 않는다. | https://www.asme.org/codes-standards/find-codes-standards/vvuq501-vvuq-50-1-guide-to-a-model-life-cycle-approach-that-incorporates-verification-validation-and-uncertainty-quantification ; https://saemobilus.sae.org/standards/j2940_202002-use-model-verification-validation-product-reliability-confidence-assessments |
| 희귀 원인 과표집을 배포 가중치로 보정 | 원인별 성능과 실제 발생 비율로 가중한 전체 평균을 모두 보고한다. | https://www.nist.gov/publications/credibility-consideration-digital-twins-manufacturing ; https://www.asme.org/codes-standards/find-codes-standards/vvuq201-vvuq-20-1-multivariate-metric-for-validation |
| 숫자형 오차 밴드를 사전 등록한다 | 처리량 %, 리드타임 분, 이용률 %p, OTIF %p, 비용의 수용 기준을 의사결정 민감도와 측정 불확실성으로 정한다. | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://www.bipm.org/en/committees/jc/jcgm/publications ; https://www.asme.org/codes-standards/find-codes-standards/vvuq201-vvuq-20-1-multivariate-metric-for-validation |
| 2.9~10.0%를 보편 허용치로 채택하지 않는다 | CP Factory 수치는 특정 생산 셀의 실측 오차 범위로만 기록하고 자동차 물류의 기준으로 전용하지 않는다. | https://www.mdpi.com/2076-3417/16/18/9356 |
| 실제 공장 데이터가 확보되기 전에는 현실 검증을 주장하지 않는다 | 내부 paired-seed 정책 비교와 실공장 baseline/holdout validation을 서로 다른 상태로 표시한다. | https://www.nist.gov/programs-projects/digital-twins-advanced-manufacturing ; https://www.nist.gov/publications/manufacturing-digital-twin-standards ; https://www.simio.com/case-studies/a-simulation-model-to-determine-staffing-strategy-and-warehouse-capacity-for-a-local-distribution-center |
