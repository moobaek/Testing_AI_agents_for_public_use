---
id: Q128-webgpt-practice
question_id: Q128
domain: logistics
source: webgpt-practice
title: 특송(프리미엄 프레이트) 승인 — 언제 쓰고 누가 내고 정지 비용의 몇 배까지인가
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q128 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q128. 자동차 공급망의 Premium Freight 승인·비용 부담·시뮬레이션 모델
## 관점: 현장 실무 · 표준 · 벤더

- 조사 기준일: 2026-11-29
- 대상: 자동차 부품의 공급업체 → 부품공장 → 조립공장 입고 운송
- 범위: Premium Freight, PFA(Premium Freight Authorization), AETC(Authorized Excess Transportation Cost), PFR(Premium Freight Request), PTA(Premium Transportation Authorization), 공급업체 귀책·고객 귀책, 운임·생산중단 비용의 정산
- 기존 일반 조사: 같은 폴더의 \`webgpt.md\`에 있는 일반 연구조사와 학술문헌 목록은 반복하지 않는다. 이번 문서는 OEM·Tier 공급업체의 공개 물류 지침, 산업 평가체계, ERP/TMS 벤더 문서, 현장 사례를 우선한다. 학술 문헌은 현장 규칙과의 차이를 설명하는 데 필요한 사례만 추가한다.

### 근거 수준 표기

- **확인된 규칙**: 공개된 표준·공식 공급업체 지침·벤더 매뉴얼에 명시된 내용.
- **기업별 관행**: 특정 OEM·공장·지역·고객계약에서 실제로 문서화된 규칙. 다른 회사에 자동 전이할 수 없다.
- **업계 추정/홍보 수치**: 업계 보고서 또는 벤더의 개선 성과 주장. 원자료·분모·표본이 없으면 계수로 사용하지 않는다.
- **TAKT 제안**: 공개 규칙을 바탕으로 한 시뮬레이터 설계 제안. 산업 표준이 정한 공식이라고 주장하지 않는다.
- **not found**: 공개 자료에서 요청한 정의·수치·데이터를 확인하지 못했다는 뜻이다. 유료 표준 원문이나 비공개 OEM 계약까지 존재하지 않는다는 뜻은 아니다.

---

## 0. 결론 요약

1. **Premium Freight는 운송 모드 하나가 아니라 표준 운송 조건에서 벗어난 예외 운송이다.** Schaeffler의 글로벌 지침은 운송 방식, 운송 수단, 운임 지급 주체의 변경까지 관리 범위로 본다. Tristone도 합의된 표준 운송 절차에서 벗어난 운송을 Premium Freight로 정의한다. [S14][S19]

2. **PFA와 AETC는 같은 객체가 아니다.**
   - PFA는 긴급 운송 자체를 기록·승인하는 업무 객체다.
   - AETC는 계약 운임 조건을 초과하는 추가 운송비를 고객에게 승인받는 코드·요청이다.
   - Infor Supplier Exchange에서는 AETC가 필요한 경우 초과 비용 승인과 AETC 번호 할당 전까지 shipper를 게시할 수 없다. [S01][S02][S03][S04]

3. **정지 비용의 몇 배까지 급행 운임을 허용한다는 자동차 업계 공통 배수는 찾지 못했다.** IATF와 MMOG/LE는 공급업체 성과, 긴급 운송 리드타임, 특별 운송비의 측정·관리와 관련되지만 2배·5배·10배의 승인 공식을 제공하지 않는다. [S08][S11][S15]

4. 공개 문서에서 확인한 실제 금액 기준은 기업별로 다르다.
   - Schaeffler 북미 운송 가이드: 운송비가 **$250 초과**이면 PFR 승인 필요. [S16]
   - ZF Hungária 2020 공장 지침: 긴급 운송 실제 비용에 **10% 처리비**를 더해 정산하며, 별도로 조립 작업자당 시간당 €75, 생산라인 시간당 €1,050의 정지 청구액을 제시한다. [S18]
   - Tristone 2024 지침: 연간 긴급 운송이 3회 이상이면 최소 5일 생산량 등의 안전재고를 요구할 수 있다. 이는 비용 배수가 아니라 반복 발생에 대한 예방 규칙이다. [S20]
   - KIRCHHOFF 2025 공급업체 매뉴얼: Express shipment 50점, 생산라인 정지 100점 감점. 이는 금액이 아닌 공급업체 평가 점수다. [S23]

5. 비용 부담은 공통적으로 **귀책 원인(cost-by-cause)**을 중심으로 구분된다. 공급업체의 생산·출하·품질 문제면 공급업체가 부담하고, 고객의 계획 변경이나 급격한 수요 변경이면 고객이 부담할 수 있다. 단, 정확한 귀책 범위와 청구 방법은 개별 계약·공장 지침에 따른다. [S14][S18][S19][S21]

6. TAKT에는 고정 배수보다 다음 규칙이 적합하다.

   **표준 운송으로는 안전 도착시각을 맞출 수 없고, 긴급 운송으로 실제 다음 생산 배치를 앞당길 수 있으며, 예상 회피 비용이 추가 운송비보다 클 때 승인한다.** 여기에 PFA/AETC 승인 상태와 귀책·비용 부담자를 별도 상태로 기록한다.

---

## 1. 운영 정의: 무엇을 언제 결정하는가?

### 1.1 Premium Freight, PFA, AETC의 구분

| 용어 | 운영상 의미 | 혼동하면 안 되는 점 |
|---|---|---|
| Premium Freight | 합의된 표준 운송 경로·수단·모드·운임 지급 조건을 벗어난 예외 운송 | 항공 운송만을 뜻하지 않는다. 긴급 트럭, 전용차, 특송, 항공 전환 등이 포함될 수 있다. |
| PFA | Premium Freight Authorization. 고객 측 계획자 등이 긴급 운송의 부품·수량·필요일·운송업체·추정비·귀책 등을 기록하고 승인하는 업무 객체 | 운송비 초과 승인 코드인 AETC와 동일하지 않다. |
| AETC | Authorized Excess Transportation Cost. 계약 운임 조건을 초과하는 운송비의 고객 승인 요청·승인 번호 | 운송 자체의 물리적 실행이나 정지 비용 대비 배수를 뜻하지 않는다. |
| PFR | Schaeffler에서 사용하는 Premium Freight Request | Infor PFA/AETC와 비슷한 기능을 하지만 같은 데이터 표준은 아니다. |
| PTA | ZF 문서에서 사용하는 Premium Transportation Authorization 번호 | 고객 부담 긴급 운송을 식별·승인하는 고객별 참조번호다. |

Schaeffler의 글로벌 지침은 Premium Freight를 단순히 항공으로 바뀐 운송으로 한정하지 않는다. 운송 모드, 수단 또는 운임 지급 주체가 표준 조건에서 달라지는 경우도 포함한다. Tristone의 정의 역시 표준 운송 절차의 이탈에 초점을 둔다. 따라서 시뮬레이터에서 \`mode == air\`만으로 Premium Freight를 판정하면 실제 계약·업무를 충분히 표현하지 못한다. [S14][S19]

PFA, AETC, PFR, PTA는 이번 조사에서 확인한 고객·벤더 시스템의 업무 용어다. ISO·IATF·VDA 공통 코드로 규정된 단일한 국제 용어라는 근거는 **not found**다.

### 1.2 Infor Supplier Exchange에서 확인되는 PFA 데이터

Infor Supplier Exchange 2026.10의 PFA 상세 화면에는 다음 정보가 기록된다. [S01][S05]

| 필드 | 의미 | 시뮬레이션에서의 역할 |
|---|---|---|
| Facility | 수요가 발생한 시설 | 수요·정지 비용 귀속 공장 |
| Ship To | 부품 수령 시설 | 목적지 |
| Supplier | 공급업체 | 출발지·귀책 후보 |
| Part | 부품 코드 | 부족 품목 |
| Required Quantity | 필요한 수량 | 긴급 출하량 |
| Date Required | 부품이 필요한 날짜·시간 | 안전 도착시각 계산의 기준 |
| Dock | 입고 도크 | 도크·하역 제약 |
| Pull Signal | 해당 요구의 pull 신호 | 기존 수요와의 연결 |
| Expeditor | PFA를 만든 계획자 | 요청자·작업 이력 |
| Authorized By | 긴급 운송을 승인한 사용자 | 승인 권한·감사 이력 |
| Carrier | 운송업체 | 운송 모드·ETA·비용 |
| Estimated Cost | 추정 운송비 | 승인 시점의 비용 입력 |
| Actual Cost | 실제 운송비 | 운송 후 정산 |
| Responsibility | 초과 비용을 부담하는 회사 | 고객 또는 공급업체의 비용 귀속 |
| Reason | PFA 사유 코드 | 원인 분류·월별 분석 |
| AETC Number | 계약 초과 운임이 승인됐음을 나타내는 코드 | 초과 비용 승인 참조 |

PFA 이력은 Open, Published, Closed 상태를 구분한다. 게시된 PFA는 실제 비용을 입력할 수 있고, 완료된 건은 이력·비용 분석에 사용된다. [S01][S05]

**중요한 시간 구분:** Estimated Cost는 승인 전에 사용할 수 있지만 Actual Cost는 운송 이후에 확인되는 사후 값이다. 따라서 시뮬레이션의 의사결정은 실제 운임을 미리 알고 있는 것처럼 계산하면 안 된다. 승인 시점에는 견적·추정치를 사용하고, 도착·입고 후 Actual Cost를 기록해 오차를 계산해야 한다.

Infor PFA 상세 필드에는 Date Required가 있으나, 승인 전의 확률적 ETA 분포가 완전한 형태로 들어 있다는 근거는 찾지 못했다. 실제 ETA는 운송업체·TMS·운송 추적 시스템과 연결해야 한다. [S01][S05]

### 1.3 AETC는 계약 초과분의 승인 절차다

Infor는 shipper가 생성된 뒤 운임이 계약 조건을 초과하면 공급업체가 AETC 요청을 제출할 수 있다고 설명한다. AETC 요청에는 다음 정보가 있다. [S02][S03][S04]

- Shipper No.
- Ship Date
- Request Date
- Excess Cost
- Comments
- AETC No.
- Responsibility
- Status: Accepted, Rejected, Waiting Approval

여기서 Excess Cost는 **계약 조건을 초과하는 추가 운송비**다. 전체 운송비와 구분해야 한다. 고객은 Waiting Approval 상태의 요청을 승인하거나 거절한다. AETC 번호는 해당 초과 비용이 승인됐음을 나타낸다. [S02][S03][S04]

Infor의 명시적 시스템 규칙은 다음과 같다.

> 초과 운송비가 승인되고 고객이 AETC 번호를 할당하기 전에는 shipper를 게시할 수 없다.

이것은 물류 최적화 알고리즘이 아니라 ERP 업무 흐름의 통제 규칙이다. 시뮬레이션에서도 운송 결정과 승인 상태를 분리해야 한다. [S02]

Infor LN의 별도 AETC 필드는 책임 주체에 Carrier를 포함할 수 있다. 반면 Supplier Exchange PFA 화면에서는 Responsibility가 Customer 또는 Supplier로 표시된다. 즉, 책임 주체의 분류 범위는 제품·고객 구현에 따라 달라진다. [S04][S07]

### 1.4 실제 현장의 의사결정 시점에 필요한 정보

문서에서 확인한 정보와 시뮬레이션에서 추가로 필요한 정보를 구분한다.

| 정보 그룹 | 결정 전에 필요한 항목 | 공개 문서에서 확인된 근거 |
|---|---|---|
| 수요·생산 | 부품, 수량, 필요 시각, 시설, 도크, 기존 요구 충족 여부 | Infor PFA |
| 공급업체 준비 | 원인, 생산능력, 실제/목표 생산량, 대체 생산, 대체 부품, 부분 출하 가능성, 복구 계획 | Schaeffler·Tristone |
| 운송 | 표준 모드, 긴급 모드, 운송업체, 견적, 출발·도착 예상시각, 운송 추적 | Infor·Schaeffler TDC/TMS |
| 비용 | 표준 계약 운임, 긴급 운임, 초과분, 처리비, 취소·추가 비용 | Infor AETC·ZF |
| 승인 | PFA/PFR/PTA 번호, AETC 상태, 승인자, 비용 부담자 | Infor·Schaeffler·ZF |
| 귀책 | 공급업체·고객·운송업체·공장 내부 원인, 근거 자료 | Schaeffler·Plastic Omnium·Tristone |

Schaeffler의 공급업체 지침은 장애 발생 시 원인, 생산능력, 실제 생산량과 목표 생산량, 인력 가용성, 대체 생산, 특수 운송, backlog 회복 계획 등을 요구한다. Tristone 역시 원인, 생산능력, 대체 생산·부품, 부분 출하, Premium Freight 가능성과 예상 시간, 에스컬레이션·회복 계획을 요구한다. [S14][S19]

Schaeffler의 Transportation Data Cube 사례는 경로·운송업체를 비용, 속도, 신뢰성, 탄소 배출 관점에서 비교하는 실제 기업 내부 도구를 보여준다. 공개된 설명상 이 도구는 사내 운영 도구이며, 소스 코드나 원시 운송 데이터는 공개되지 않았다. [S17]

**TAKT 적용:** PFA 기록만으로는 의사결정에 충분하지 않다. PFA의 요구시각·수량·비용·승인자에 MES의 재고·BOM·배치 조건, TMS의 견적·ETA·운송업체 신뢰도, 공급업체의 생산 준비 정보를 결합해야 한다.

---

## 2. 산업 표준·가이드라인

### 2.1 IATF 16949: Premium Freight 발생 횟수 요구의 변경

IATF 16949:2016의 SI 19에는 공급업체 성과 모니터링 항목으로 Premium Freight 발생 횟수가 포함되었다가 삭제·복원·삭제되는 변경 이력이 있다.

| 문서 시점 | SI 19의 상태 |
|---|---|
| 2020년 8월 | 공급업체 성과 모니터링 최소 지표에 Premium Freight 발생 횟수 추가 |
| 2021년 7월 | 해당 항목 삭제 |
| 2022년 5월 | 해당 항목 다시 포함 |
| 2024년 11월 | 해당 항목 다시 삭제 표시 |

2024년 11월 공식 SI 19 문서에서는 8.4.2.4의 최소 공급업체 모니터링 지표에 제품 적합성, 수령 공장 생산 차질, 납품 일정 준수가 남아 있고, Premium Freight 발생 횟수 항목은 취소선으로 표시되어 있다. 설명은 Premium Freight가 고객 만족도 요구사항에 이미 포함되어 있고, 공급업체별 발생 횟수 측정은 QMS의 최소 필수 지표라기보다 내부 성과관리 지표라는 취지다. [S08][S09][S10][S11]

**판정:** 모든 자동차 공급업체가 동일한 Premium Freight 발생 횟수를 반드시 측정해야 한다는 현행 IATF 최소 요구사항으로 해석하면 안 된다. 고객별 CSR, 공급업체 매뉴얼, 구매계약은 별도로 Premium Freight 기록·보고를 요구할 수 있다.

IATF 16949의 전체 표준 본문은 라이선스 문서다. 여기서는 공개된 SI 문서로 확인되는 범위만 사용했다. SI 19의 2024년 문구를 넘어서는 비공개 고객별 요구사항은 **not found**다.

### 2.2 AIAG/Odette MMOG/LE V6

MMOG/LE는 AIAG와 Odette가 개발한 자동차 공급망 자재관리·물류 프로세스 평가 도구다. 법률이나 ISO 인증 표준과 동일한 성격으로 취급하면 안 된다. OEM과 Tier 공급업체가 공급망 관리 역량을 평가하고 개선하는 데 사용한다. [S12][S13]

공개된 V5/V6 비교 문서에서 Premium Freight와 직접 관련된 기준은 다음과 같다. [S15]

| 기준 ID | 공개 비교 문서의 요구 내용 | Premium Freight와의 연결 |
|---|---|---|
| 1.3.2.4 | 표준 및 긴급 운송 리드타임을 측정 | 표준·긴급 운송 시간 차이 |
| 1.3.2.6 | 표준 SCM 비용과 비효율로 발생하는 특별 비용을 측정 | Premium Freight를 특별 비용으로 분리 |
| 6.6.1.2 | 운송 문제 해결 절차를 보유 | Premium Freight·demurrage 등의 예외 처리 |
| 6.6.1.3 | 운송 추적 | 출하부터 입고까지 추적 |

MMOG/LE가 요구하는 것은 표준·긴급 리드타임과 특별 비용을 식별·측정하고 운송 예외를 관리하는 체계다. **정지 비용의 2배·5배와 같은 경제적 승인 배수는 공개 기준에서 찾지 못했다.**

AIAG의 MMOG/LE 제품 설명에는 MMOG/LE 적용으로 Premium Freight 비용을 최대 85% 줄일 수 있다는 성과 문구가 있다. 그러나 공개 설명만으로는 표본, 기준 기간, 비용 분모, 비교 집단, 인과 추정 방법을 확인할 수 없다. 따라서 이는 “최대 개선 주장”이지, 시뮬레이터의 PF 비용 계수나 기대 절감률로 사용할 수 없다. [S12]

### 2.3 ISO·VDA·SEMI·IEC·VDI·ASTM·SAE

| 체계 | 확인 결과 | 판정 |
|---|---|---|
| ISO 9001:2026 | 품질경영시스템의 일반 요구사항을 다룬다. 공개 ISO 소개 페이지에서 PFA/AETC, Premium Freight 승인 배수, 정지 비용 배수를 확인하지 못했다. 전체 규격 본문은 별도 접근이 필요하다. | PF 전용 공식 not found [S10a] |
| IATF 16949:2016 | SI 19에서 Premium Freight 발생 횟수의 필수 최소 지표 여부가 변경된 이력 확인 | 발생 횟수는 고객별 내부 KPI로 관리 가능 |
| VDA 물류 문서·프로세스 심사 | Tristone 지침은 VDA 4922/4912 등을 운송 주문·납품 문서 참조로 사용한다. PF 비용의 공통 배수나 AETC 승인액은 찾지 못했다. | 문서·심사 계층이며 PF 승인 공식은 not found |
| VDA 4922 / 4912 등 | Tristone 등의 공급업체 문서에서 운송 주문·납품 문서 형식으로 참조된다. | 문서·EDI 계층이며 PF 경제 승인 공식은 아님 |
| SEMI | 자동차 입고 물류의 PFA/AETC 승인 배수·정산식을 공개 자료에서 찾지 못했다. | not found |
| IEC | 동일 | not found |
| VDI | 동일 | not found |
| ASTM | 동일 | not found |
| SAE | 동일 | not found |

ISO 9001:2026의 공개 정보는 https://www.iso.org/standard/88464.html 에서 확인했다. VDA 문서가 운송·물류 메시지나 공정 심사에 사용되는 사실과 Premium Freight 비용 승인 공식의 존재는 별개의 문제다. VDA 배송 문서가 있다고 해서 PF 배수가 정해지는 것은 아니다. [S10a][S19]

### 2.4 표준 관점의 결론

- IATF: 공급업체 성과·고객 생산 차질·납기 준수는 중요하지만, PF 발생 횟수는 최소 필수 지표에서 삭제된 이력이 있다.
- MMOG/LE: 표준·긴급 운송 리드타임, 특별 비용, 운송 문제 해결 절차를 측정·관리한다.
- VDA: 운송 문서·물류 프로세스 관리의 참조가 되지만, PF/정지비 배수는 찾지 못했다.
- ISO·IEC·SEMI·VDI·ASTM·SAE: 공개 자료에서 자동차 Premium Freight의 공통 승인 배수·비용 분담 공식은 찾지 못했다.

따라서 **산업 표준에 근거한 단일한 PF/line-stop cost multiple은 not found**다.

---

## 3. 현장 문서와 벤더의 실제 결정·비용 부담 규칙

### 3.1 Schaeffler 글로벌 Logistics Guideline

Schaeffler의 글로벌 공급업체 물류 지침은 고객·공급업체 간 Premium Freight 책임을 원인과 운임 지급 계정에 따라 분리한다. [S14]

핵심 규칙:

1. 공급업체가 공급 차질의 원인이라면 공급업체가 특수 운송을 준비하고 비용을 부담한다.
2. 공급업체가 준비하지 못하는 경우 Schaeffler가 운송을 준비할 수 있지만, 원인이 공급업체라면 비용을 공급업체에 청구할 수 있다.
3. Schaeffler 계정으로 운송을 진행하려면 PFR 번호를 운송업체에 제공한다.
4. PFR 번호가 없는 경우 공급업체가 운송비를 먼저 지급하고, 이후 credit/debit 방식으로 정산하는 절차가 적용될 수 있다.
5. 원인과 운송 계획을 설명하고, 공급업체는 생산능력·대체 생산·특수 운송·복구 계획을 제시해야 한다.

여기서 PFR 번호는 고객 부담 운송비를 추적·승인하는 참조번호다. **PFR 번호 자체가 운임 배수나 허용 금액을 의미하지 않는다.**

### 3.2 Schaeffler North America: $250 승인 기준

Schaeffler Group North America의 2024-11-20 운송 가이드는 운송비가 $250를 초과하면 PFR이 필요하다고 명시한다. 긴급 항공·지상 운송은 구매·운송·계획 부서의 승인을 받고, 운송업체 설정 전에 승인된 PFR을 제출해야 한다. [S16]

\[
\text{PFR required} =
\begin{cases}
1, & C_{\text{transport}} > \$250\\
0, & C_{\text{transport}} \le \$250
\end{cases}
\]

이 식은 Schaeffler 북미 가이드의 금액 기준을 그대로 옮긴 것이다. 보편적인 자동차 산업 기준이 아니다.

문서가 $250를 표준 운임을 제외한 추가 비용으로 보는지 전체 운송비로 보는지는 명확하지 않다. **해당 금액의 분모·계산 기준은 not found.** 이 값을 다른 OEM, 국가, 통화, 계약에 적용하지 않는다.

### 3.3 ZF Hungária — 정지 청구액과 운송비 처리비

ZF Hungária Eger 공장의 2020 물류 지침에는 다음 금액이 기록되어 있다. [S18]

| 항목 | 문서 값 |
|---|---:|
| 조립라인 정지 청구 | €75 / 작업자 / 시간 |
| 생산라인 정지 청구 | €1,050 / 시간 |
| 공급업체 귀책 Premium Freight 정산 | 실제 운송비 + 10% 처리비 |

긴급 운송 실제비용에 10%를 가산하는 규칙은 다음과 같다.

\[
C_{\text{PF,bill}} = C_{\text{PF,carrier}} + 0.10C_{\text{PF,carrier}}
= 1.10C_{\text{PF,carrier}}
\]

이는 운송비에 대한 처리비다. 정지 비용의 10%도 아니고, 정지 비용의 1.1배도 아니다.

문서의 정지 청구액을 이용하면 다음과 같은 비교식을 만들 수 있다.

생산라인 정지 기준:

\[
T_{\text{BE,line}} =
\frac{1.10C_{\text{PF,carrier}}}{1050}
\quad [h]
\]

작업자 수가 N명인 조립라인 기준:

\[
T_{\text{BE,assembly}} =
\frac{1.10C_{\text{PF,carrier}}}{75N}
\quad [h]
\]

여기서 \(T_{\text{BE}}\)는 해당 PF 운임을 상쇄하는 데 필요한 정지 회피 시간이다.

TAKT의 한 틱은 30초이므로 이 문서의 시간당 금액을 단순 환산하면:

\[
1050/120 = 8.75\text{ EUR/tick}
\]

\[
75/120 = 0.625\text{ EUR/(worker·tick)}
\]

이 값은 30초 틱으로 변환한 산술값일 뿐, TAKT의 비용 계수로 바로 사용할 값이 아니다. ZF의 금액은 특정 공장의 공급업체 청구 기준이며, 공장의 실제 한계 생산손실과 같다고 확인되지 않았다. 또한 문서가 2020년 공장 지침이므로 현재 계약 적용 여부는 별도 확인해야 한다. [S18]

### 3.4 Tristone Flowtech — 반복 긴급 운송을 안전재고로 전환

Tristone의 Global Supplier Logistics Manual Release 2.0(2024-11-01)은 Premium Freight를 표준 운송 절차에서 벗어난 운송으로 정의한다. 공급업체 귀책의 긴급 운송은 공급업체가 준비하고 비용을 부담한다. 공급업체가 준비하지 못하거나 거부하면 Tristone이 운송을 준비하고 비용 및 적절한 보상 수수료를 공급업체에 청구할 수 있다. [S20]

문서에 명시된 반복 발생 기준:

- 한 해에 긴급 운송이 3회 이상 발생하면 Tristone은 안전재고를 요구할 수 있다.
- 재고량은 통상 두 표준 배송 사이의 평균 수량 이상이어야 한다.
- 최소 5일 생산량보다 적어서는 안 된다.

이를 간단히 나타내면:

\[
SS_{\text{required}} \ge
\max(\bar Q_{\text{between standard deliveries}},
Q_{\text{5 production days}})
\]

이 식은 문서의 문장을 수식 형태로 정리한 것이다. 3회/5일은 Tristone의 공급업체 지침이지 업계 표준이 아니다.

Tristone 다운로드 페이지에는 2025-10-30자 Release 2.1도 등록되어 있다. 이번 세부 조항의 검증은 열람 가능한 Release 2.0을 기준으로 했다. Release 2.1에서 같은 조항이 유지되었는지는 **not found**이므로, 실제 계약 적용 전에 최신판을 확인해야 한다. [S21]

### 3.5 Plastic Omnium Lighting — 귀책 원인별 비용 부담

Plastic Omnium Global Supplier Quality Manual(2022-11-16)은 Premium Freight와 생산중단 비용을 원인에 따라 구분한다. [S22]

| 원인 예시 | 비용 부담 원칙 |
|---|---|
| 공급업체 생산 지연 | 공급업체 부담 |
| 공급업체의 늦은 출하 | 공급업체 부담 |
| 공급업체 품질 문제·수량 문제 | 공급업체 부담 |
| 공급업체 물류·운송 관리 문제 | 공급업체 부담 |
| 고객의 계획 변경으로 리드타임 단축 | 고객 부담 가능 |
| 고객의 급격한 수요 증가 | 고객 부담 가능 |

고객 부담의 특별 운송은 사전 비용 통보·승인 절차와 연결된다. 공급업체 귀책의 Premium Freight 및 생산라인 정지 관련 비용은 실제 비용에 따라 청구하는 원칙이 명시되어 있다.

따라서 다음 세 가지는 분리해야 한다.

1. 실제 운송 자원 비용
2. 계약상 귀책 주체에게 부과하는 청구액
3. 고객이 사전에 승인한 예외 운송비

문서에 등장하는 별도 고정 품질·배송 위반 수수료를 Premium Freight 자체의 비용 배수로 해석해서는 안 된다. Premium Freight 정산의 공통 배수는 **not found**다. [S22]

### 3.6 KIRCHHOFF Automotive — 월별 발생 기록과 공급업체 평가

KIRCHHOFF Supplier Manual v1.3(2025-12-02)은 Premium Freight 발생을 기록하고 월별로 원인을 보고하도록 한다. Delivery Performance 평가에서 Express shipment는 50점, 생산라인 정지는 100점 감점한다. [S23]

| 사건 | 공급업체 평가 감점 |
|---|---:|
| Express shipment | 50점 |
| Production line stoppage | 100점 |

이 수치는 화폐가 아니다. 100점 감점이 50점 감점의 두 배 비용을 의미하지 않는다. 실제 원가나 청구 배수로 환산할 근거도 **not found**다.

### 3.7 비용 부담 규칙의 종합

| 상황 | 실제 운송을 준비하는 주체 | 최종 비용 부담의 일반적 문서 원칙 | 근거 |
|---|---|---|---|
| 공급업체의 생산·출하 지연 | 공급업체 또는 고객이 대신 준비 | 공급업체 귀책이면 공급업체 부담·청구 가능 | Schaeffler, Tristone, Plastic Omnium |
| 고객의 계획 변경·리드타임 단축 | 고객 또는 공급업체 | 고객 귀책이면 고객 부담 가능, 사전 승인 필요 | Plastic Omnium |
| 고객 계정으로 긴급 운송 | 공급업체가 예약하거나 고객이 주선 | PFR/PFA/PTA/AETC 참조번호 필요 | Schaeffler, Infor, ZF |
| 계약 운임 초과 | 공급업체가 AETC 요청 | 고객 승인 및 AETC 번호가 필요 | Infor |
| 운송업체 귀책 | 계약별 상이 | 업계 공통 귀책·청구 규칙 not found | Infor LN은 Carrier 책임 필드 지원 |
| 불가항력·정치적 장애 | 계약별 상이 | 공통 배수·공통 부담자 not found | 공개 자료에서 확인 불가 |

**현장 공통 패턴:** 운송비를 누가 먼저 지급하는지와 최종적으로 누가 부담하는지는 다를 수 있다. 고객이 운송업체에 먼저 지급하고 공급업체에 chargeback을 할 수 있다. 따라서 시뮬레이션에서 \`booking_party\`, \`cash_payer\`, \`cost_owner\`, \`cause_party\`를 하나의 필드로 합치지 않는다. [S14][S16][S18][S19][S22]

---

## 4. 보고된 숫자와 전이 가능성

### 4.1 현장에서 확인된 숫자

| 출처 | 공개된 수치 | 무엇을 뜻하는가 | 다른 공장으로 전이할 때의 한계 |
|---|---:|---|---|
| Schaeffler North America, 2024 | $250 | 운송비가 이 금액을 초과하면 PFR 필요 | 북미 고객 지침. 표준 운임 차감 여부 not found |
| ZF Hungária, 2020 | 실제 PF 운임 +10% | 특수 운송 처리비 | Eger 공장·해당 계약 기준 |
| ZF Hungária, 2020 | €75/작업자·시간 | 조립라인 정지 청구 | 실제 생산손실이 아닌 공급업체 청구 기준일 수 있음 |
| ZF Hungária, 2020 | €1,050/시간 | 생산라인 정지 청구 | 공장·계약별 금액 |
| Tristone, 2024 | 연 3회 이상 | 반복 긴급 운송에 따른 안전재고 요구 가능성 | Tristone 전용 기준 |
| Tristone, 2024 | 최소 5일 생산량 | 반복 문제의 안전재고 하한 | 공장·부품의 보충주기와 생산량에 종속 |
| KIRCHHOFF, 2025 | 50점 / 100점 | Express shipment / 생산라인 정지의 평가 감점 | 금액이 아닌 점수 |
| AIAG MMOG/LE 제품 설명 | 최대 85% 절감 | MMOG/LE 적용 성과 주장 | 표본·기간·분모·방법 not found |
| McKinsey, 2019 | 7–10% | 인도 자동차 기업의 물류비 구성 예시에서 Premium Freight 항목 | 라인 정지비 대비 비율 아님 |
| Shingo Prize 수상기업 자료, 2004 | 생산비의 평균 0.12% | 2003년 수상 제조기업 표본의 Premium Freight 비용 비율 | 수상기업 표본·오래된 자료 |
| Automotive Logistics, 2012 | 약 €30,000 | 스페인에서 터키로 엔진 20대를 전세 항공기로 운송한 사례 | 단일 사례, 정상 운임·정지비 분모 없음 |

출처: Schaeffler [S16], ZF [S18], Tristone [S20], KIRCHHOFF [S23], AIAG [S12], McKinsey [S25], Quality Digest [S26], Automotive Logistics [S24].

### 4.2 비용 비율을 서로 혼동하면 안 된다

다음은 서로 다른 지표다.

#### A. 긴급 운송 승인 금액 기준

\[
C_{\text{transport}} > \$250
\]

Schaeffler 북미의 PFR 발급 기준이다. 라인 정지비와의 배수가 아니다. [S16]

#### B. 운송비 처리비

\[
C_{\text{PF,bill}} = 1.10C_{\text{PF,carrier}}
\]

ZF Hungária의 10% 처리비다. 긴급 운임 자체에 대한 가산이다. [S18]

#### C. Premium Freight의 총 물류비 내 비중

McKinsey의 인도 물류 보고서는 자동차 기업의 비용 구성 예시에서 Premium Freight를 7–10% 항목으로 표시한다. 이는 표의 비용 구성 비율이지, Premium Freight가 정지 비용의 7–10%라는 의미가 아니다. 원자료의 개별 회사명·세부 표본·실제 청구 건별 원가는 공개되어 있지 않다. [S25]

#### D. 생산비 대비 Premium Freight

2004년 Quality Digest가 소개한 Shingo Prize 수상 제조기업 자료는 Premium Freight를 생산비의 평균 0.12%로 제시한다. 해당 집단에는 자동차 공급업체 10곳 등이 포함되어 있다. 이는 2003년 자료를 기반으로 한 과거의 우수기업 표본이다. 현재 자동차 산업 평균으로 사용해서는 안 된다. [S26]

#### E. 개선 성과

AIAG 제품 설명의 최대 85% 절감은 MMOG/LE 도입에 따른 성과 주장이다. 이는 한 건의 긴급 운임이 정지 비용의 몇 배인지 알려주지 않는다. 표본과 산식도 공개 자료에서 확인하지 못했다. [S12]

### 4.3 전이 가능한 숫자와 전이하면 안 되는 숫자

| 숫자 | TAKT에 사용할 수 있는 방식 | 사용하면 안 되는 방식 |
|---|---|---|
| Schaeffler $250 | 고객별 PFR 금액 임계값을 설정하는 데이터 구조 참고 | 모든 공장에 $250 적용 |
| ZF +10% | 계약상 처리비 필드의 사례 | PF 운임에 보편적으로 10% 추가 |
| ZF €75/작업자·시간, €1,050/시간 | 시간당 정지 청구액과 실제 손실을 분리하는 사례 | 실제 공장 정지 손실의 보편 계수 |
| Tristone 3회/5일 | 반복 긴급 운송이 안전재고 정책으로 연결되는 사례 | 모든 공급업체에 5일 재고 의무 |
| KIRCHHOFF 50/100점 | 발생 횟수·정지 사건을 공급업체 점수로 관리하는 사례 | 금전 비용으로 환산 |
| McKinsey 7–10% | 물류비 중 Premium Freight가 무시할 수 없는 항목이 될 수 있다는 참고 | 정지 비용의 7–10%로 해석 |
| Shingo 0.12% | 우수기업 집단의 과거 비용 비중 참고 | 2026년 전체 자동차 업계의 목표값 |
| €30,000 전세 항공 사례 | 전용 운송의 고액 비용 가능성을 보여주는 사례 | 현재 노선의 견적·운임 배수 |

### 4.4 라인 정지 비용 대비 배수에 대한 직접 답변

이번 조사에서 다음 값은 찾지 못했다.

- 자동차 업계 공통 Premium Freight / line-stop cost 배수
- OEM 공통의 2배·3배·5배 승인 규칙
- PFA 금액에 따라 승인권자를 나누는 국제 공통 금액 구간
- 항공 운임과 정지비의 공통 손익분기 시간
- AETC의 공통 최대 승인 한도

확인된 기업별 규칙은 금액 임계값, 처리비, 점수 감점, 반복 발생 횟수, 안전재고 요구 등 서로 다른 형태다. 이들을 하나의 “Premium Freight multiplier”로 합치는 것은 잘못이다.

---

## 5. 공개 데이터·벤치마크·오픈소스

### 5.1 공개된 데이터와 벤치마크

| 자료 | 접근 형태 | 공개된 정보 | 공개되지 않은 정보 |
|---|---|---|---|
| Infor Supplier Exchange 2026.10 | 제품 도움말 공개, 소프트웨어 사용은 별도 라이선스 | PFA/AETC 필드·상태·승인 흐름 | 실제 고객의 출하별 원가·승인 데이터 |
| MMOG/LE V6 | AIAG/Odette 라이선스 플랫폼 | 평가 기준·공개 V5/V6 비교·플랫폼 설명 | 사이트별 상세 평가 데이터 |
| Schaeffler Global Logistics Guideline | 공급업체용 공개 PDF | PFR, 귀책, 공급업체 대응·정산 원칙 | 실제 PFR별 운임·정지 시간 |
| Schaeffler North America Transportation Guide | 공개 PDF | $250 PFR 기준 | 실제 승인 건별 비용·효과 |
| ZF Hungária Logistics Guideline | 공개된 공장별 PDF | 10% 처리비, 정지 청구액 | 실제 청구·운송 거래 원자료 |
| Tristone GSLM | 공개 PDF 및 다운로드 목록 | 반복 긴급 운송·안전재고·공급업체 복구 절차 | 실제 긴급 운송 건별 운임 |
| Plastic Omnium Supplier Manual | 공개 접근 가능한 PDF | 귀책별 비용 부담 | 거래별 원가·정지 시간 |
| KIRCHHOFF Supplier Manual | 공개 PDF | 월별 보고·점수 감점 | 점수와 실제 화폐 손실의 환산 데이터 |
| McKinsey / Quality Digest / Automotive Logistics | 공개 보고서·기사 | 집계값·사례 | 원시 운송·PFA 거래 데이터 |

Infor 도움말은 공개 웹에서 읽을 수 있지만, Infor 문서 자체는 Infor 소프트웨어 라이선스와 연결된 기밀·독점 자료라고 명시한다. 따라서 문서가 웹에서 보인다는 사실이 소프트웨어나 문서의 자유로운 재배포 권리를 뜻하지 않는다. [S01][S02]

### 5.2 MMOG/LE 접근 조건

Odette는 MMOG 평가 플랫폼을 사용하려면 사이트별 라이선스가 필요하다고 안내한다. 공개된 가격은 사이트당 3년 유효 €110이며, 2023-01-23 이후 구매·갱신된 라이선스는 라이선스 기간 동안 최신 및 이전 버전의 평가 카탈로그 접근을 포함한다. 플랫폼에는 10,000개 이상의 사이트와 60,000건 이상의 평가가 등록되어 있다고 안내되어 있다. [S13]

이 숫자는 플랫폼 규모이지 공개 데이터셋의 크기가 아니다. 평가 결과의 사이트별 원자료를 자유롭게 다운로드할 수 있다는 뜻은 아니다.

AIAG는 MMOG/LE V6 자료와 교육·라이선스 옵션을 제공한다. 공개 V5/V6 비교 문서는 읽을 수 있지만, 전체 카탈로그·평가 제출·고객 피드백을 사용하려면 라이선스 플랫폼을 사용해야 한다. [S12][S13][S15]

### 5.3 공개 오픈소스 구현

GitHub 플러그인에서 다음 키워드로 검색했다.

- premium freight
- AETC
- expedite shipment logistics simulation
- automotive premium freight authorization

자동차 공급망의 PFA/AETC 승인·귀책·비용 정산을 구현한 신뢰할 만한 공개 오픈소스 프로젝트는 **not found**다. 공개된 공급업체 매뉴얼과 ERP 도움말은 업무 규칙을 보여주지만, 실행 가능한 참조 구현이나 원시 데이터는 제공하지 않는다.

일반적인 구현 기반으로는 다음을 사용할 수 있지만, 둘 다 PFA/AETC 정책을 제공하는 것은 아니다.

- SimPy: Python 이산사건 시뮬레이션 프레임워크, MIT 라이선스. https://github.com/simpx/simpy
- Google OR-Tools: 차량 경로·스케줄·최적화 도구, Apache-2.0 라이선스. https://github.com/google/or-tools

Schaeffler Transportation Data Cube는 기업 내부 경로·비용·신뢰성 비교 도구 사례지만, 공개된 것은 소개 자료이며 소스 코드·실제 운송 데이터는 공개되지 않았다. [S17]

### 5.4 공개 데이터의 결론

다음 형태의 공개 원시 데이터셋은 **not found**다.

- 부품·수량·표준 운임·긴급 운임이 함께 있는 실제 출하 데이터
- PFA/AETC 요청·승인·거절·실제 운임 데이터
- 공급업체 귀책 코드와 고객 귀책 코드가 연결된 자료
- 동일 사건의 실제 라인 정지 시간과 PF 비용
- PFA 승인 지연시간, 견적 회신시간, 긴급 운송 ETA 오차의 분포

따라서 TAKT의 수치 보정은 공개 문서의 특정 금액을 그대로 복사하기보다, 자체 견적·실제비용·입고·정지 이벤트를 계측해 수행해야 한다.

---

## 6. 학술 방법과 현장 실무의 차이

### 6.1 직접 관련된 학술 사례

**Avci, M. G. & Selim, H. (2018). “A multi-objective simulation-based optimization approach for inventory replenishment problem with premium freights in convergent supply chains.” Omega, 80, 153–165. DOI: 10.1016/j.omega.2017.08.016.** [S27]

이 연구는 여러 공급업체의 자재가 모여 완제품을 만드는 수렴형(convergent) 자동차 공급망의 재고 보충과 Premium Freight를 함께 다룬다. 실제 다국적 자동차 공급망 사례를 사용하고, 여러 자재의 공급 지연·공급 유연성·재고 수준을 함께 고려한다.

공개 초록·미리보기에서 확인되는 의사결정 변수와 목적 구조는 다음과 같다.

- 수요 예측 조정 계수 \(\gamma\)
- 자재별 안전재고 \(SS_i\)
- 공급업체 유연성 \(F_i\)
- 총 재고 보유 비용
- 입고 Premium Freight 비율
- 출고 Premium Freight 비율

논문은 다목적 Differential Evolution 계열의 MODE/D를 사용하고 NSGA-II 등과 비교한다. 공개 초록·미리보기만으로는 입고·출고 PF 비율의 정확한 분모, 모든 수식 계수, 기업별 원시 데이터, 실제 PFA 승인 워크플로를 확인할 수 없다. 해당 세부사항은 **not found**이며, 논문 전문은 출판사 접근 조건을 확인해야 한다. [S27]

이 논문은 TAKT의 “여러 부품이 모두 있어야 조립 배치를 시작할 수 있는” 구조와 관련성이 높다. 다만 논문에서 다루는 재고·공급업체 유연성 최적화와 현장의 PFA/AETC 업무 승인은 다른 계층이다.

### 6.2 학술 최적화와 현장 운영의 차이

| 차원 | 학술 최적화에서 자주 쓰는 표현 | 현장 문서에서 확인된 운영 | TAKT에 필요한 보완 |
|---|---|---|---|
| 결정 단위 | 재고량, 안전재고, 공급업체 유연성, 운송 모드 | 특정 부품·수량·필요일·도크·운송업체에 대한 PFA | 개별 shipment·part 단위 이벤트 |
| 시간 | 주기적 검토, 기간별 수요·리드타임 | 필요시각에 맞춘 예외 승인, 운송업체 ETA | 30초 틱의 안전 도착시각 |
| 비용 | 보유비·긴급 운송비·재고부족 비용 | 표준 운임, 초과 운임, 처리비, 실제비, 청구액 | 증분 운임과 정지·지각 회피 비용 분리 |
| 승인 | 최적화기가 운송 선택을 결정 | 계획자·운송·구매의 승인, PFA/PFR/PTA 번호 | 승인 상태 머신과 승인 지연 |
| 귀책 | 공급 불확실성·공급업체 유연성 | 공급업체·고객·운송업체·공장 귀책과 chargeback | 비용 부담자와 실제 자원 비용 분리 |
| 사후 정산 | 기대 비용 또는 평균 비용 | 추정비와 실제비 비교, AETC 승인, 월별 원인 보고 | 견적 오차·실제비용·원인 기록 |
| 성과 | 총비용·재고·Premium Freight 비율 | 공급업체 납기, PF 발생, 생산중단, 점수 감점 | PF 빈도·비용·정지 회피를 각각 측정 |

**차이의 핵심:** 학술적 최적화는 어떤 재고·공급업체·운송 선택이 비용을 줄이는지 계산하는 데 강하다. 현장 매뉴얼은 누가 승인하고, 누가 운송을 예약하고, 누가 돈을 먼저 내며, 최종적으로 누가 부담하는지와 실제비용을 어떻게 정산할지를 더 구체적으로 규정한다.

TAKT는 두 계층을 결합해야 한다.

1. 물리·경제 계층: 긴급 운송이 실제 생산 배치를 얼마나 앞당기고 정지·지각 비용을 얼마나 줄이는가?
2. 업무·계약 계층: 이 운송이 표준 조건에서 벗어나는가? PFA/AETC 승인이 필요한가? 누가 비용을 부담하는가?

---

## 7. TAKT 시뮬레이션에 권장하는 모델

아래 수식은 공개 표준이 정한 공식이 아니다. Infor의 PFA/AETC 필드, Schaeffler·Tristone·Plastic Omnium의 비용 귀책 규칙, ZF의 실제 운송비·정지 청구 사례를 이용해 구성한 TAKT용 제안이다. [S01][S02][S14][S18][S19][S22]

### 7.1 Premium Freight를 단순한 운송 모드가 아니라 상태 머신으로 모델링

권장 상태:

\[
\text{Candidate}
\rightarrow \text{PFA Open}
\rightarrow \text{PFA Published}
\rightarrow \text{Shipper/ASN}
\rightarrow \text{In Transit}
\rightarrow \text{Received}
\rightarrow \text{Actual Cost Recorded}
\rightarrow \text{Closed}
\]

AETC가 필요한 경우 별도 흐름을 둔다.

\[
\text{Not Required}
\quad\text{or}\quad
\text{Requested}
\rightarrow
\text{Waiting Approval}
\rightarrow
\begin{cases}
\text{Accepted}\\
\text{Rejected}
\end{cases}
\]

Infor는 AETC가 필요한 shipper의 게시를 승인·번호 할당 전까지 막는다. 따라서 시뮬레이터에서는 물리적 차량 이동과 ERP상 shipper 게시를 별도 이벤트로 둘 수 있다. 실제 운송 출발이 게시 이벤트에 종속되는지는 각 고객의 EDI/TMS 운영 규칙에 맞춰 설정한다. [S02][S03][S04]

상태 머신은 적어도 다음 시간을 기록해야 한다.

- 위험 감지 시각
- PFA 생성 시각
- 승인 요청 시각
- 승인 완료 시각
- 운송업체 견적 확정 시각
- shipper/ASN 게시 시각
- 차량 출발 시각
- 실제 도착 시각
- 입고 완료 시각
- Actual Cost 입력 시각
- PFA/AETC 종료 시각

승인 지연시간의 업계 공통 평균은 **not found**다. 실제 로그에서 측정하거나 별도의 시나리오 변수로 둔다.

### 7.2 의사결정 시점의 물리적 조건

공장 p의 부품 i에 대해 다음을 정의한다.

| 기호 | 정의 | 단위 |
|---|---|---|
| \(t\) | 현재 시뮬레이션 틱 | tick |
| \(I_{p,i}(t)\) | 현재 사용 가능한 재고 | units |
| \(R_{p,i}(t)\) | 이미 예약된 입고량 | units |
| \(D_{p,i}(t)\) | 생산에 필요한 누적 소비량 | units |
| \(b_i\) | 다음 생산 배치에 필요한 부품 i 수량 | units/batch |
| \(T_{\text{need},i}\) | 부품 i 부족으로 다음 배치가 막히기 시작하는 시각 | tick |
| \(L_{\text{dock}}\) | 도크·하역 소요시간 | tick |
| \(L_{\text{quality}}\) | 입고 검사·사용 가능 처리시간 | tick |
| \(ETA_m\) | 운송 모드 m의 예상 도착시각 | tick |
| \(C_m\) | 운송 모드 m의 견적 운임 | currency/shipment |

예상 가용 재고를 다음과 같이 계산한다.

\[
A_{p,i}(t)
=
I_{p,i}(t)
+
R_{p,i}(t)
-
D_{p,i}(t)
\]

다음 배치의 안전 도착시각은 다음처럼 둘 수 있다.

\[
T_{\text{safe},i}
=
T_{\text{need},i}
-
L_{\text{dock}}
-
L_{\text{quality}}
\]

이 값은 단순한 납품 due date가 아니다. 실제로 부품을 사용해 배치를 시작할 수 있어야 하는 시각이다.

### 7.3 여러 부품이 모두 필요한 조립 조건

배치 b에 필요한 부품 집합을 \(K_b\)라고 하자.

각 부품의 사용 가능 시각을 \(T_{\text{available},i}\)라 하면 다음 배치의 가장 빠른 시작 시각은 다음과 같다.

\[
T_{\text{start},b}
=
\max_{i \in K_b} T_{\text{available},i}
\]

즉, 가장 늦게 준비되는 필수 부품이 배치 시작을 결정한다.

이 조건은 Premium Freight 판단에서 특히 중요하다.

- 두 부품이 부족한데 한 부품만 급행으로 보내면 다른 부품이 여전히 늦게 도착할 수 있다.
- 이 경우 급행 운송은 배치 시작 시각을 전혀 앞당기지 못할 수 있다.
- 급행을 여러 부품에 함께 적용하거나 부분 출하·대체 부품·대체 생산을 결합해야 효과가 생길 수 있다.

따라서 **급행 도착시각만 비교하지 말고, 급행 이후의 전체 배치 가능시각을 다시 계산해야 한다.**

### 7.4 긴급 운송 수량

다음 배치에 필요한 최소 추가 수량을 계산한다.

\[
q^{PF}_i
=
\max\left(
0,\;
b_i
-
I_{p,i}(t)
-
R^{\text{normal}}_{p,i}(T_{\text{safe},i})
\right)
\]

여기서:

- \(q^{PF}_i\): 긴급 운송으로 추가 확보해야 할 부품 수량
- \(b_i\): 다음 배치의 부품 i 필요량
- \(I_{p,i}(t)\): 현재 재고
- \(R^{\text{normal}}_{p,i}(T_{\text{safe},i})\): 안전 도착시각까지 정상 운송으로 도착할 예정 수량

이것은 한 배치를 열기 위한 최소량이다. 여러 배치에 걸쳐 급행할지 여부는 수량 후보별로 시뮬레이션 비용을 다시 계산한다.

### 7.5 긴급 운송비는 증분 비용으로 계산

표준 운송비가 이미 기본 계획에 포함되어 있다면, Premium Freight의 증분 비용은 다음과 같다.

\[
C_{\text{PF}}^{inc}
=
C_{\text{PF}}^{quote}
-
C_{\text{standard}}^{contract}
+
C_{\text{handling}}
+
C_{\text{other}}
\]

- \(C_{\text{PF}}^{quote}\): 긴급 운송 견적
- \(C_{\text{standard}}^{contract}\): 원래 계약상 정상 운송비
- \(C_{\text{handling}}\): 추가 처리비
- \(C_{\text{other}}\): 취소·재예약·추가 하역 등 실제 추가비

단, 긴급 운송이 정상 운송을 대체하는 것이 아니라 별도 추가 출하라면 정상 운송비를 무조건 빼면 안 된다. 기본 계획에서 이미 비용을 지불하는지, 정상 운송이 계속 진행되는지에 따라 계산한다.

Infor의 AETC Excess Cost는 계약 초과분을 뜻한다. 따라서 PFA의 전체 추정 운송비와 AETC의 초과 운송비를 같은 값으로 저장하지 않는다. [S02][S03]

ZF Hungária 사례의 10% 처리비는 해당 공장 계약 규칙을 재현할 때만 다음과 같이 적용한다.

\[
C_{\text{handling}}=0.10C_{\text{PF,carrier}}
\]

이를 모든 보드에 기본값으로 적용하지 않는다. [S18]

### 7.6 경제적 승인 규칙

기본 정책은 “긴급 운송비가 정지비의 몇 배 이하면 승인”이 아니라, 같은 시점에서 정상 운송과 긴급 운송의 전체 장부 차이를 비교하는 것이다.

\[
\Delta J_m
=
J(\text{expedite with mode }m)
-
J(\text{standard transport})
\]

\[
\text{Approve}(m)
=
\begin{cases}
1, & \Delta J_m < 0 \text{ and authorization is valid}\\
0, & \text{otherwise}
\end{cases}
\]

여기서 J는 TAKT의 평가 장부다.

\[
J =
C_{\text{stoppage}}
+
C_{\text{tardiness}}
+
C_{\text{truck}}
+
C_{\text{inventory}}
+
C_{\text{other}}
\]

정지 비용 절감은 다음처럼 분리할 수 있다.

\[
\Delta C_{\text{stoppage}}
=
C_{\text{stoppage}}^{base}
-
C_{\text{stoppage}}^{PF}
\]

지각 비용 절감은 다음과 같다.

\[
\Delta C_{\text{tardiness}}
=
C_{\text{tardiness}}^{base}
-
C_{\text{tardiness}}^{PF}
\]

전체 비용 절감액이 긴급 운송의 증분 비용보다 크면 경제적으로 유리하다.

\[
C_{\text{PF}}^{inc}
<
\Delta C_{\text{stoppage}}
+
\Delta C_{\text{tardiness}}
+
\Delta C_{\text{other}}
\]

이 식은 TAKT용 의사결정 공식이다. 산업 표준이 정한 공통 공식은 아니다.

### 7.7 비용 배수 KPI를 직접 정의한다면

정지 비용만 고려하는 경우:

\[
M_{\text{PF:stop}}
=
\frac{C_{\text{PF}}^{inc}}
{\Delta C_{\text{stoppage}}}
\]

정지·지각 회피를 함께 고려하는 경우:

\[
M_{\text{PF:avoided}}
=
\frac{C_{\text{PF}}^{inc}}
{\Delta C_{\text{stoppage}}+\Delta C_{\text{tardiness}}}
\]

- \(M < 1\): 회피한 장부 비용이 긴급 운송 증분 비용보다 큼
- \(M = 1\): 손익분기
- \(M > 1\): 회피한 비용보다 긴급 운송 증분 비용이 큼

이 배수는 TAKT가 자체적으로 정의하는 분석 KPI다. 산업에서 이미 합의된 Premium Freight 승인 배수가 아니다.

분모가 0이면 비율을 계산하지 않는다. 급행 운송이 정지·지각을 줄이지 못했는데 운임만 발생한 경우를 별도 실패 사례로 기록한다.

### 7.8 불확실한 ETA와 견적

실제 현장에서는 견적과 ETA가 확정값이 아닐 수 있다. 운송 모드 m의 안전 도착 가능성을 다음과 같이 정의할 수 있다.

\[
p_m =
P(ETA_m \le T_{\text{safe}})
\]

불확실성을 반영한 기대 비용 차이는 다음과 같다.

\[
E[\Delta J_m]
=
\sum_{\omega}
P(\omega)\Delta J_{m,\omega}
\]

여기서 \(\omega\)는 운송 지연, 공급업체 준비 지연, 도크 대기 등 가능한 시나리오다.

실제 시뮬레이션에서는 동일한 랜덤 시드로 정상 운송과 긴급 운송을 비교해 미래 운송 조건을 동일하게 유지한다. 의사결정 시점에 알 수 없는 실제 도착시간·실제 운임을 미리 참조하면 정보 누출이다.

### 7.9 비용 부담자와 시스템 총비용을 분리

권장 데이터 구조:

- \`cause_party\`: supplier / customer / carrier / plant / force_majeure / unknown
- \`booking_party\`: 운송을 실제로 예약한 주체
- \`cash_payer\`: 운송업체에 먼저 지급하는 주체
- \`final_cost_owner\`: 계약상 최종 부담자
- \`pfa_id\`
- \`aetc_id\`
- \`pfr_id\` 또는 \`pta_id\`
- \`estimated_cost\`
- \`actual_cost\`
- \`contract_standard_cost\`
- \`incremental_cost\`
- \`chargeback_amount\`
- \`reason_code\`

공급업체가 운임을 부담하더라도 운송업체에 지급되는 자원 비용 자체가 사라지는 것은 아니다. 네트워크 전체 비용을 계산할 때 chargeback은 회사 사이의 비용 이전이지, 운송 자원 비용에 추가로 더할 새로운 사회적 비용이 아니다.

따라서:

\[
C_{\text{network}}
=
C_{\text{carrier/resource}}
+
C_{\text{stoppage}}
+
C_{\text{tardiness}}
+
C_{\text{inventory}}
+
\cdots
\]

\[
C_{\text{chargeback}}
=
C_{\text{PF,bill}}
\cdot
\mathbf{1}[\text{supplier responsible}]
\]

chargeback은 기업별 손익·정산 보고에 별도로 표시한다. 네트워크 총비용에 운임과 chargeback을 동시에 더하면 중복 계산이 된다.

### 7.10 권장 승인 정책

다음 순서로 구성한다.

1. **위험 감지:** 현재 재고·예정 입고·생산 소요량으로 안전 도착시각을 계산한다.
2. **배치 가능성 검사:** 급행 운송이 모든 필수 부품의 도착시각을 바꾸어 다음 배치를 실제로 앞당기는지 확인한다.
3. **대안 비교:** 정상 운송, 부분 출하, 전용 트럭, 특송, 항공, 대체 생산·대체 부품을 비교한다.
4. **비용 계산:** 정상 운임 대비 증분 비용과 정지·지각 회피 비용을 계산한다.
5. **귀책 판정:** 공급업체·고객·운송업체·공장 중 원인을 기록한다.
6. **승인 확인:** 고객 부담 또는 계약 초과 운임이면 PFA/PFR/PTA/AETC 승인 상태를 확인한다.
7. **출하:** 실제 운송 수단·운송업체·ETA·출발시각을 기록한다.
8. **입고·정산:** 실제 운송비, 도착시각, 수량, PFA/AETC 종료 상태를 기록한다.
9. **재발 방지:** 공급업체별 월간 PF 발생률·원인·비용을 보고한다.

---

## 8. 재현 가능한 TAKT 검증 실험

### 8.1 실험 가설

**H1:** 필수 부품의 배치 시작 제약과 증분 운송비를 함께 고려하는 PFA 정책은 Premium Freight를 무조건 허용하는 정책보다 전체 비용을 낮춘다.

**H2:** 정상 운송과 긴급 운송의 ETA 차이만 보고 결정하면, 다른 필수 부품이 여전히 부족한 상황에서 불필요한 긴급 운송을 승인할 수 있다.

**H3:** 비용 귀책·승인 상태를 분리하지 않으면 네트워크 총비용과 기업별 비용 부담을 혼동하거나 chargeback을 중복 계산한다.

### 8.2 기준 정책(Baseline)

- 현재 TAKT의 정상 운송·배차 정책을 사용한다.
- Premium Freight는 비활성화한다.
- 모든 정상 운송비, 트럭 비용, 재고 비용, 정지 비용, 지각 비용은 기존 장부 규칙대로 계산한다.
- 기준 정책의 무작위 시드는 치료 정책과 동일하게 사용한다.

### 8.3 실험 정책(Treatment)

다음 조건을 모두 검사한다.

1. 정상 운송 ETA가 안전 도착시각을 넘는다.
2. 긴급 운송 ETA는 안전 도착시각 안에 들어온다.
3. 긴급 운송이 실제로 다음 생산 배치의 시작을 앞당긴다.
4. 긴급 운송의 증분 비용이 회피 비용보다 작다.
5. 고객 부담 또는 계약 초과 운임이면 PFA/AETC 승인이 유효하다.
6. 귀책 주체와 최종 비용 부담자가 기록된다.

정책은 실제 비용 장부를 사용해 정상 운송과 긴급 운송의 차이를 계산한다.

### 8.4 검증 단계

#### A. 결정론적 기능 시험

| 시험 | 입력 상황 | 올바른 결과 |
|---|---|---|
| 양성 대조군 | 다음 배치의 유일한 부족 부품을 긴급 운송하고 안전 도착시각 전에 입고 | 다음 배치 시작이 앞당겨지고, 비용 절감과 운임을 비교 |
| 음성 대조군 | 필수 부품 두 개가 부족하지만 한 개만 긴급 운송 | 나머지 부품이 배치를 막으면 정지 회피 효과가 없는 것으로 판정 |
| 늦은 도착 | 긴급 운송도 안전 도착시각 이후 도착 | 정지 회피가 없으면 운임을 승인하지 않음. 지각 감소 등 다른 효과가 있을 때만 전체 장부 비교 |
| 비용 부담 시험 | 같은 물리적 운송 효과에 공급업체 귀책과 고객 귀책을 각각 적용 | 네트워크 총비용은 동일한 물리 비용으로 기록하고 기업별 비용 부담만 다르게 처리 |
| AETC 승인 시험 | 계약 초과 운임, AETC Waiting Approval | AETC가 승인되기 전 shipper 게시를 허용하지 않음 |
| 견적 오차 시험 | Estimated Cost와 Actual Cost 차이가 큼 | 실제비용을 사후 기록하고 견적 오차를 KPI로 집계 |

#### B. 짝지은 무작위 시드 시험

제안 프로토콜(산업 표준이 아니라 TAKT의 재현성 시험 설계):

- 보정 보드: BMW Leipzig
- 보정 시드: 0–29, 30개 짝
- 홀드아웃 보드: BMW Spartanburg
- 홀드아웃 시드: 1000–1029, 30개 짝
- 각 시드에서 Baseline과 Treatment를 동일한 랜덤 시드로 실행
- 홀드아웃 보드·시드는 정책 파라미터 튜닝에 사용하지 않는다.

실제 프로젝트의 고정 시드 목록이 별도로 관리된다면 위 번호 대신 해당 시드 ID를 고정해도 된다. 중요한 조건은 실험 전에 시드 목록과 홀드아웃을 봉인하는 것이다.

#### C. 홀드아웃 핵심 사례

BMW Spartanburg 홀드아웃에서 두 필수 부품이 동시에 부족한 시나리오를 만든다.

- 부품 A의 긴급 운송은 정상 운송보다 일찍 도착한다.
- 부품 B는 여전히 늦게 도착한다.
- 부품 B가 도착하기 전에는 생산 배치를 시작할 수 없다.

**기대 결과:** A만 긴급 운송해도 배치 시작시각이 변하지 않으므로, 정지 회피만을 근거로 A의 Premium Freight를 승인하면 안 된다. 다른 생산·지각 효과가 실제로 발생하는 경우는 전체 장부 차이로 별도 평가한다.

이 사례는 단일 부품의 ETA 개선과 다부품 배치 가능성의 차이를 검증한다.

### 8.5 기록할 결과 지표

| 지표 | 정의 |
|---|---|
| Total Cost | 기존 장부의 총비용 |
| Line-stop ticks | 수요가 있으나 자재 부족으로 배치를 시작하지 못한 틱 |
| Tardiness Cost | 작업지시 완료 시점의 지각 비용 |
| OTIF | 실행 기간 안에 납기가 도래한 작업지시 중 납기 내 완료된 비율 |
| PF Occurrence Rate | 긴급 운송 건수 / 전체 출하 건수 |
| PF Incremental Spend | 표준 운임을 제외한 추가 긴급 운송비 |
| PF Cost per Stop Tick Avoided | PF 증분 비용 / 회피한 정지 틱 |
| PFA Approval Rate | 승인된 PFA / 전체 PFA 요청 |
| AETC Rejection Rate | 거절된 AETC / 전체 AETC 요청 |
| Estimate Error | Actual Cost - Estimated Cost |
| Cause Mix | 공급업체·고객·운송업체·공장 원인별 PF 건수·비용 |
| Unapproved Shipment Count | 승인되지 않은 상태에서 진행된 고객 부담·계약 초과 출하 수 |

### 8.6 판정 기준

시드 k에서 Treatment와 Baseline의 비용 차이를 정의한다.

\[
\Delta J_k = J_{\text{Treatment},k} - J_{\text{Baseline},k}
\]

평균 차이는 다음과 같다.

\[
\bar{\Delta J}
=
\frac{1}{N}\sum_{k=1}^{N}\Delta J_k
\]

짝지은 비용 차이의 95% 신뢰구간을 계산한다.

권장 통과 조건:

1. 홀드아웃의 평균 총비용 차이가 유리한 방향이어야 한다.
2. 비용 차이의 95% 신뢰구간 상한이 0보다 작으면 비용 개선 근거가 강하다.
3. OTIF가 사전 정의한 비열등성 한계보다 나빠지지 않아야 한다.
4. 새로운 법규 위반, 새로운 차단 작업지시, 승인되지 않은 고객 부담 출하가 없어야 한다.
5. PF 비용이 실제 정지 회피나 지각 감소로 이어지는지 확인해야 한다.

신뢰구간이 0을 포함하면 성공으로 확정하지 않고 **판정 보류**로 둔다. 30개 짝은 제안한 엔지니어링 시험 규모이며, 통계적 검정력에 대한 업계 표준 표본 수는 **not found**다.

### 8.7 방법을 무효화하는 결과

다음 중 하나가 발생하면 현재 정책을 무효 또는 수정 대상으로 판정한다.

- 다른 필수 부품이 계속 부족한데도 한 부품만 급행해 배치 시작을 앞당기지 못한다.
- 긴급 운송 ETA가 안전 도착시각을 넘는데도 정지 회피를 기대하고 승인한다.
- 견적·승인 시점에 알 수 없는 실제 도착시간이나 실제 운임을 정책이 사용한다.
- 계약상 표준 운임을 이미 계산했는데 PF 전체 운임을 다시 더해 중복 비용을 만든다.
- chargeback을 운송 자원 비용에 중복해서 더한다.
- 고객 부담 AETC가 승인되지 않았는데 shipper를 게시한다.
- 홀드아웃에서 총비용이 악화되고 OTIF도 사전 정의한 허용 범위를 벗어난다.
- 공급업체 귀책과 고객 귀책을 구분하지 못해 잘못된 비용 부담자를 기록한다.

### 8.8 유한 실행 기간의 주의점

TAKT는 약 8.6일의 유한 실행 기간을 사용한다. 작업지시 지각 비용이 완료 시점에 한 번 부과되는 구조에서는, 실행 종료 시 미완료된 지각 작업지시의 비용이 평가에서 누락될 수 있다. 이 문제는 Premium Freight가 더 많은 작업지시를 실행 종료 전에 완료시키는 경우 정책 간 비용 비교를 왜곡할 수 있다.

따라서 최소한 다음 두 결과를 함께 보고한다.

1. 기존 장부 규칙으로 계산한 비용
2. 실행 종료 시 미완료 작업지시를 완료까지 계속 시뮬레이션하거나, 잔여 지각을 terminal backlog cost로 평가한 민감도 결과

이 보정 없이 PF 정책이 더 많은 지각 작업지시를 완료해 장부상 지각 비용이 증가하는 경우, 그 증가를 곧바로 정책 실패로 해석하지 않는다.

---

## 9. 최종 판단

### 질문별 답

| 질문 | 확인 결과 |
|---|---|
| Premium Freight의 운영 정의 | 표준 운송 조건에서 벗어난 예외 운송. 항공만을 뜻하지 않음 |
| PFA와 AETC의 차이 | PFA는 긴급 운송 승인 객체, AETC는 계약 초과 운임 승인 코드·요청 |
| 의사결정 시점 정보 | 부품·수량·필요일·도크·공급업체·운송업체·추정비·귀책·승인자. 실제 ETA·견적 분포는 TMS와 연결 필요 |
| 산업 표준의 비용 배수 | not found |
| 실제 금액 승인 기준 | Schaeffler 북미의 $250 초과 PFR |
| 실제 운임 처리비 | ZF Hungária의 실제 운송비 +10% |
| 정지 비용과 연결된 실제 수치 | ZF Hungária의 작업자당 €75/시간, 생산라인 €1,050/시간. 특정 공장 청구 기준 |
| 반복 발생 기준 | Tristone 연 3회 이상 긴급 운송 시 최소 5일 생산량 등의 안전재고 요구 가능 |
| 공급업체 평가 점수 | KIRCHHOFF Express shipment 50점, 생산라인 정지 100점 감점 |
| 비용 부담 | 공급업체·고객 귀책을 구분하는 cost-by-cause가 다수 문서에서 확인됨 |
| 공개 거래 데이터 | not found |
| 공개 PFA/AETC 오픈소스 구현 | not found |

**최종 권고:** TAKT는 Premium Freight를 단순히 “더 빠른 트럭”으로 구현하지 않는다. PFA와 AETC를 별도 승인 객체로 만들고, 정상 운임 대비 증분 비용, 다부품 배치의 실제 시작시각, 정지·지각 회피 비용, 귀책·최종 비용 부담자를 분리한다. 산업 자료에서 확인된 $250, 10%, 3회, 5일 등의 숫자는 고객·공장별 설정 사례로만 보존하고 공통 기본값으로 사용하지 않는다.

---

## 10. 출처 목록 — URL 전체

### Infor Supplier Exchange

**[S01]** Infor, *Premium Freight Overview*, Supplier Exchange 2026.10.  
https://docs.infor.com/se/2026.10/en-us/se/secuhelp/premiumfreightoverview.html

**[S02]** Infor, *Authorized Excess Transportation Cost*.  
https://docs.infor.com/se/2026.10/en-us/se/sesuhelp/aetc.html

**[S03]** Infor, *Creating an AETC Request for Shipper*.  
https://docs.infor.com/se/2026.10/en-us/se/sesuhelp/shipperaetcrequest.html

**[S04]** Infor, *Accepting or Rejecting an AETC Request*.  
https://docs.infor.com/se/2026.10/en-us/se/secuhelp/shipreplytoaetcrequest.html

**[S05]** Infor, *Premium Freight Authorization*.  
https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaviewauthdetail.html

**[S06]** Infor, *Premium Freight Authorization History*.  
https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfahistorylist.html

**[S07]** Infor LN, *Authorized Excess Transportation Cost*.  
https://docs.infor.com/ln/2026.x/en-us/lnolh/whoutbshipmug/whom000772.html

### 산업 표준·평가체계

**[S08]** IATF, *IATF 16949:2016 Sanctioned Interpretations*, August 2020.  
https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf

**[S09]** IATF, *IATF 16949:2016 Sanctioned Interpretations*, July 2021.  
https://www.iatfglobaloversight.org/wp/wp-content/uploads/2021/07/IATF-16949-SIs-July-2021.pdf

**[S10]** IATF, *IATF 16949:2016 Sanctioned Interpretations*, May 2022.  
https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf

**[S11]** IATF, *IATF 16949:2016 Sanctioned Interpretations*, November 2024.  
https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf

**[S12]** AIAG, *Global Materials Management Operations Guideline / Logistics Evaluation (MMOG/LE)*, Version 6 product and licensing information.  
https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline

**[S13]** Odette, *MMOG — Assessment, Platform and Licence*.  
https://www.odette.org/mmog/

**[S15]** AIAG/Odette, *MMOG/LE Version 5 / Version 6 Comparison*.  
https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf

**[S10a]** ISO, *ISO 9001:2026 — Quality management systems — Requirements*.  
https://www.iso.org/standard/88464.html

### OEM·공급업체 물류 지침과 벤더 사례

**[S14]** Schaeffler, *Logistics Guideline — Schaeffler's Logistics Requirements for Suppliers*.  
https://www.schaeffler.com/remotemedien/media/_shared_media_rwd/01_company_1/suppliers_4/set_of_rules/logistics_guideline_en.pdf

**[S16]** Schaeffler Group North America / CoLinx, *Schaeffler Transportation Guide*, 2024-11-20.  
https://www.schaeffler.com/remotemedien/media/_shared_media_rwd/03_worldwide_1/websites_worldwide/usa_4/colinx_routing_guidelines_schaeffler_usa.pdf

**[S17]** PMI, *Sustainability at the Supply Chain Awards 2022 in Frankfurt*, Schaeffler Transportation Data Cube case.  
https://www.pmi-m.de/en/about-us/news/detail/sustainability-at-the-supply-chain-awards-2022-in-frankfurt-hosted-by-pwc-logistik-heute/

**[S18]** ZF Hungária, *Logistics Guideline ZF Hungária*, revised 2020.  
https://www.zf.com/hungary/media/downloads/ZFH_Logistics_Guideline_EN_2020.pdf

**[S19]** Tristone Flowtech, *Global Supplier Logistics Manual*, Release 2.0, 2024-11-01.  
https://www.tristone.com/media/qr1mka0o/tfo_m_01_gslm_global-supplier-logistics-manual_rel_2-0.pdf

**[S20]** Tristone Flowtech, *Downloads* page, listing Global Supplier Logistics Manual Release 2.1 dated 2025-10-30.  
https://www.tristone.com/downloads

**[S22]** Plastic Omnium Lighting, *Global Supplier Quality Manual*, 2022-11-16.  
https://www.opmobility.com/wp-content/uploads/2022/12/plastic-omnium-global-supplier-quality-manual.pdf

**[S23]** KIRCHHOFF Automotive, *Supplier Manual*, Version 1.3, 2025-12-02.  
https://www.kirchhoff-automotive.com/fileadmin/user_upload/Downloads/Supplier_Manual_2025.pdf

### 산업 보고서·현장 사례

**[S24]** Malcolm Ramsay and Malcolm Wheatley, “Air freight: The high cost of speed,” *Automotive Logistics*, 2012-10-01.  
https://www.automotivelogistics.media/air-freight-the-high-cost-of-speed/

**[S25]** Detlev Mohr et al., *Fast and Furious: Riding the Next Growth Wave of Logistics in India and China*, McKinsey & Company, September 2019.  
https://www.mckinsey.com/~/media/McKinsey/Featured%20Insights/Asia%20Pacific/Riding%20the%20next%20growth%20wave%20of%20logistics%20in%20India%20and%20China/Riding-the-next-growth-wave-of-logistics-in-India-and-China.pdf

**[S26]** Quality Digest, “Shingo Prize recipients / lean manufacturers” report on Premium Freight as a percentage of production cost, March 2004.  
https://www.qualitydigest.com/mar04/departments/shingo.html

### 학술 연구

**[S27]** M. G. Avci and H. Selim, “A multi-objective simulation-based optimization approach for inventory replenishment problem with premium freights in convergent supply chains,” *Omega*, Vol. 80, 2018, pp. 153–165.  
https://doi.org/10.1016/j.omega.2017.08.016

### 일반 오픈소스 구성요소 — PFA/AETC 구현은 아님

**[S28]** SimPy, discrete-event simulation framework, MIT License.  
https://github.com/simpx/simpy

**[S29]** Google OR-Tools, optimization and vehicle routing, Apache-2.0 License.  
https://github.com/google/or-tools

---

## 11. 우리 사례에 대한 최종 변경 권고

| TAKT에 적용할 권고 | 근거 출처 |
|---|---|
| Premium Freight를 항공 여부가 아니라 표준 운송 조건의 이탈로 판정 | Schaeffler 글로벌 지침 [S14], Tristone [S19] |
| PFA와 AETC를 별도 객체로 구현하고, AETC 승인 전 shipper 게시를 막음 | Infor [S01]–[S06] |
| 표준 운임·긴급 운임·초과 운임·실제 운임을 분리 | Infor [S02]–[S06], MMOG/LE [S15] |
| 승인 시점에는 견적·ETA를 사용하고, 입고 후 Actual Cost를 기록 | Infor [S05][S06] |
| 운송 예약자·선지급자·최종 비용 부담자·귀책 원인을 별도 저장 | Schaeffler [S14], Plastic Omnium [S22], Infor [S04] |
| 다부품 배치의 모든 필수 조건을 검사한 뒤 긴급 운송의 효과를 평가 | Avci & Selim [S27]와 TAKT 배치 제약의 결합 |
| 고정 배수 대신 동일 시드의 정상 운송 vs 긴급 운송 장부 차이로 승인 | MMOG/LE의 비용 측정 [S15], ZF의 별도 운임·정지 청구 사례 [S18] |
| 반복 PF를 안전재고·공급업체 복구계획과 연결 | Tristone [S19], KIRCHHOFF [S23] |
| $250·10%·3회·5일은 고객별 설정 예시로만 저장 | Schaeffler [S16], ZF [S18], Tristone [S19] |
| 실제 PFA/AETC 거래 데이터는 내부 계측으로 확보 | 공개 데이터·오픈소스 조사 결과: not found |

