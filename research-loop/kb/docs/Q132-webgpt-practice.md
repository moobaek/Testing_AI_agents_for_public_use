---
id: Q132-webgpt-practice
question_id: Q132
domain: logistics
source: webgpt-practice
title: 커버 기간(Reichweite)이 가장 짧은 부품 먼저 — 세트 완성과 부딪칠 때
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q132 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q132 — 자동차 인바운드 물류: Reichweite 경보와 생산 가능성 우선순위의 실무적 결합

조사일: 2026-11-29 (KST). Deep Research 미사용. 조사자: 웹 GPT. 대상: TAKT 자동차 인바운드 물류 시뮬레이션.

## 0. 결론 및 기존 보고서와의 차이

**현장 관점의 결론: 최단 커버리지 우선(SCF)은 자재 부족의 조기 발견과 보충 요청의 우선순위에 유용하다. 그러나 실제 생산 가능성과 같은 지표는 아니다. 자동차 공급망 표준은 커버리지, 수요 호출, 출하·운송 정보, 생산 차질을 별도로 다루며, 상용 제조 시스템은 작업지시별 필수 자재가 충족되는지 따로 판정한다. TAKT에서도 이 두 층을 분리하고, 실제 배차 순위는 조립 가능 시점과 다른 주문에 대한 기회비용까지 반영하는 방식으로 검증하는 편이 타당하다.**

- [공식 규격] Catena-X CX-0145 v1.0.1은 고객·공급사별 배정된 재고에 대한 Days of Supply(DoS) 교환 규격이다. 계획 기간은 약 1~4주이고 영업일 종료 시점의 예상 재고를 기준으로 미래 수요의 충족 기간을 표시한다. 특정 고객 배정이 없는 Build-to-Stock 재고에는 적용하지 말라고 명시한다. 이는 배차 최적화 알고리즘 규격이 아니다. https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange
- [벤더 기능] Oracle Fusion Cloud Manufacturing은 주문별 가용성·부족, 재고 배정 순서, 예상 공급, 재배정 및 release/hold를 관리한다. Microsoft Dynamics 365의 유한자재·유한능력 일정계획은 필요한 수량의 자재와 설비 능력이 함께 가용해야 시작할 수 있는 구조를 명시한다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-work-order-material-availability-workbench.html ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/operations-scheduling
- [산업 KPI] Odette/AIAG LK03(2020)은 생산 순서 변경, 미완성 제품, 생산 정지를 구분한다. 따라서 납품 정확도 또는 정시율 개선만으로 생산 정지 감소를 증명할 수 없다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf
- [현장 사례] BMW Regensburg의 공장 내 부품 공급은 납품 우선순위와 정확한 조립 순서를 운송 제어에 결합한다. Škoda Mladá Boleslav의 자동 창고도 JIS를 사용한다. 이는 실무적 타당성에 대한 정성적 근거이지 공장 간 SCF 대 키트 기반 트럭 배차의 비교 실험은 아니다. https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory:-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en ; https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/
- [직접 효과 크기] 같은 운송 용량·수요·BOM·난수 조건으로 SCF와 키트 기반 자동차 공장 간 배차를 비교한 공개 현장 실험 및 정지 감소율: **not found**. 어느 정책이 모든 환경에서 우월하다는 산업 규격: **not found**.
- [프로젝트 적용 제안] SCF를 제거하지 말고 경보 및 비교 기준으로 유지한다. 작업지시의 부족 원인 집합과 예상 입고, 실제 사용 가능 시점, 순서 및 운송 제약을 이용하는 비교팔을 신설한다. 판단 기준은 기존 장부와 실제 정지 틱이고, 키트 완성도 자체를 최종 KPI로 삼지 않는다.

### 0.1 조사 범위와 근거 수준

기존 일반 조사 원문 research-loop/results/Q132/webgpt.md(master, 읽은 blob SHA 41ca90fd6f921d0dc30f2488a6295cb318875ff6)를 GitHub 플러그인으로 읽었다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q132/webgpt.md

기존 원문은 SAP의 정적/입고 포함 커버리지, ATO/NHB, 정수계획, 학술 논문, CRN, Stockpyl 및 OR-Tools를 이미 다뤘다. 본 보고서는 그 이론 서술을 반복하지 않고, 새 근거로 Catena-X, Odette/AIAG, VDA, IATF, Oracle, Microsoft, DDMRP 구현, Toyota의 역사 자료, BMW/Škoda 자체 발표, Tractus-X PURIS 및 ERPNext에 집중한다. 검색어: Reichweite, Days of Supply, Fehlteile, material availability assignments, production disruption, JIS delivery instruction, net flow position, short-term supply management, supplier logistics requirements, production planning report.

근거 유형을 구별한다. N = 산업 규격의 명시적 요구 또는 권고(법률/계약과 별개); C = OEM의 해당 계약 또는 자체 현장 발표; V = 벤더의 문서화된 제품 기능 및 계산 예제(시장 보급률이나 효과 검증과 별개); P = TAKT에 대한 자체 계산 및 실험 제안. 학술 논문의 재요약은 하지 않는다. 기관명, 발행 연도/버전, 문서명·발행처 및 URL을 명시한다. 버전별 발행일이 페이지에 없는 경우 연도 not found로 표시한다.

내부 전제는 질문과 제공된 00-PROJECT-BRIEF.md(2026-11-28)에 근거한다. 해당 내부 자료에는 외부 공개 URL이 없으며 외부 실증자료로 간주하지 않는다. 기존 일반 보고서에 있는 내부 수치 또한 잠정값이다. Leipzig 기준 24,780틱, 1틱 30초(약 8.604일), 재고는 공장·품목별 집계, 배치 시작에 모든 필수 부품 필요. 이번 조사에서는 엔진 코드, 실제 OEM 거래 데이터 및 실험 실행 결과를 확인하지 않았다.

## 1. (a) 현장의 의사결정 단위: 재고 경보와 생산 재개는 다르다

### 1.1 무엇을 보는가: 실무 정보의 세 층

| 층 | 실무 객체 | 주된 질문 | TAKT 적용 | 근거 URL |
|---|---|---|---|---|
| 조달/재고 | 품목·공장/거래처별 재고, 배정된 재고, 미래 DoS | 언제 결품인가? | 품목별 RC 경보 | https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange |
| 생산계획/실행 | 작업지시, 자재 리스트, 실제 가용량, 부족량, 작업 우선순위 | 이 작지를 생산할 수 있는가? | 다음 배치의 필수 부품 부족 벡터 및 완성 예상 시각 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-work-order-material-availability-workbench.html |
| 운송/납품 | 호출, 운송 오더, 출하통지, ETA, 수령 확인 | 어떤 공급이 언제 사용 가능한가? | 출하 예정/운송 중/입고/사용 가능 상태 분리 | https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://catenax-ev.github.io/docs/Jupiter/standards/CX-0118-ActualDeliveryInformationExchange |
| 평가 | 납품 정확도, 생산 차질, 협력·대응 | 얼마나 정확히 공급했고 어떤 생산 손실을 만들었나? | 기존 OTIF 및 정지 장부와 별도 공급 KPI | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |

[P] 권장 배차 이벤트: 기존 투어 번들 생성기에서 합법 후보를 생성한 후 그 중 하나를 선택하는 시점. 모든 팔에서 차량 수, 적재 제약, 주행 및 휴식 규칙, 도크 정책, 생산 순서, 운송 후보 생성기를 동일하게 둔다. SCF는 부족 경보 순서, 키트 기반 방식은 기존 생산 순서에서 필요한 배치가 시작 가능해지는지 평가하는 순위로 정의한다. 물리적 키팅 장비 도입이나 재고를 특정 작지에 영구 예약하는 기능 변경은 별도 실험이다.

### 1.2 결정 시각에 실제로 알 수 있는 것

| 필드 | 단위·의미 | 정책에서 허용할 정보 | 금지하는 해석 |
|---|---|---|---|
| item_id, site_id, supplier/customer_id | 식별자 | 현재 알려진 품목과 거래 관계 | 타 회사의 전량 재고가 무조건 자기 몫이라는 해석 |
| on_hand_usable | 개 | 수령 및 사용 가능 판정이 끝난 재고 | 운송 중 재고를 이미 사용 가능하다고 합산 |
| allocated / reserved | 개 | 기존 엔진이 실제로 지원하는 예약·배분, 또는 분석용 가상 배분 | 같은 재고를 여러 주문에 동시에 배정 |
| demand, BOM, operation, release | 개/배치, tick | 발표된 작업·생산 일정과 BOM 버전 | 미래 랜덤 수요나 임의 순서 변경 |
| dispatch readiness / ASN | 수량, tick | 공급사 출하 예정·출하 준비 정보, 보고 시점 | 출하통지를 물리 입고로 간주 |
| ETA, unload_estimate | tick | 현재 관측으로 산출한 예상 도착·하역 완료 | 난수로 결정될 실제 미래 ETA 조회 |
| missing_set, shortage_qty | 품목 집합, 개 | 현재 생산 순서의 부족 원인과 수량 | 품목 하나의 경보를 정지 원인 전체로 동일시 |
| last_updated, valid_until, source | tick, 식별자 | 정보의 나이와 확정/예측 구분 | 최신이 아닌 관측을 현재 참값으로 사용 |

위 필드 설계는 Catena-X의 재고·배송·수요 정보 분리 및 Oracle의 실제 재고/예상 공급/주문별 부족 구분에 기반한 P 제안이다. 근거: https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange ; https://catenax-ev.github.io/docs/Io/standards/CX-0122-ItemStockExchange ; https://catenax-ev.github.io/docs/Jupiter/standards/CX-0118-ActualDeliveryInformationExchange ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html

특히 현재 TAKT가 로트 단위 정체성을 저장하지 않는다는 내부 전제상, ASN 번호와 실재고 간 추적이 구현되어 있다고 가정하지 않는다. 가상 배분을 계산하더라도 그 결과를 엔진의 실제 예약으로 바꾸지 않는다.

## 2. (b) 자동차 산업 규격 및 공식 가이드

### 2.1 Catena-X CX-0145: Reichweite 자체의 표준화

Catena-X Automotive Network e.V., CX-0145 Days of Supply Exchange v1.0.1, Catena-X Library, CX-Saturn 공개본(개별 문서 발행 연도 not found; 조회판 버전 명시). 5.1절은 다음을 규정한다. 공급자·고객에 배정된 재고를 대상으로 양방향 교환할 수 있으나 무관한 고객/경쟁 상대에게 수평 공유해서는 안 된다. 5.2.2절의 DoS는 특정 영업일 말 예상 재고가 그 이후 입고를 가정하지 않을 때 얼마나 수요를 충족하는지 나타낸다. 단일·복수 조달처를 구분한다. https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange

[N→P, 문서의 설명을 재현한 수식] 고객 측 k일 말 예상 재고를 P_k, 당일 수요를 D_k, 당일 입고를 R_k(모두 개)라고 한다. 문서의 예제처럼 수요 처리와 입고의 시간 순서를 고정하면 계획 수지는 다음과 같다.

$$P_k=P_{k-1}-D_k+R_k.$$

공급사 측은 D_k를 출하 수요, R_k를 생산 완료 수량으로 바꾼다. 이 수지는 계획 값으로서 음수가 될 수 있고 음의 물리 재고를 허용한다는 뜻이 아니다. 특정 일자 k의 말 재고 P_k를 미래 수요에 소진한다고 할 때, 연속된 양의 일별 수요를 가정한 본 보고서의 분수 일수 재현식은 다음과 같다.

$$m=\max\{h\ge0:\sum_{r=1}^h D_{k+r}\le P_k\},\qquad
DoS_k=m+\frac{P_k-\sum_{r=1}^mD_{k+r}}{D_{k+m+1}}.$$

P_k가 음수인 경우 부족 상태로 별도 표시한다. 미래 수요가 0인 날, 계획 데이터가 끝난 경우, 정확히 0에 도달한 경우의 세부 규칙을 이 식만으로 표준 전체와 동일하다고 주장하지 않는다. 무수요일 처리와 우측 검열은 별도 명시해야 한다. 분모 D_{k+m+1}>0일 때만 분수 계산한다. 본 식은 원문의 설명과 정상 예제에서 도출한 것이며 문서의 모든 사례를 그대로 전재한 공식이 아니다.

#### 공개 규격의 예제로 검증할 수 있는 산술

CX-0145 Table 12의 일부 숫자만 이용한 독립 재계산(개, 일). https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange

| 영업일 | 당일 수요 | 당일 입고 | 일말 예상 재고 | 자체 재계산 DoS |
|---|---:|---:|---:|---:|
| 0 | 해당 없음 | 해당 없음 | 100 | 2.00(40+60 충족) |
| 1 | 40 | 0 | 60 | 1.00(다음날 60 충족) |
| 2 | 60 | 60 | 60 | 1.20(50 및 다음 50의 20%) |
| 3 | 50 | 100 | 110 | 2.00(50+60 충족) |
| 4 | 50 | 0 | 60 | 1.00 |
| 5 | 60 | 0 | 0 | 0.00(다음날 수요 50) |
| 6 | 50 | 40 | -10 | 이미 부족; 이후 계획 미제공 |

주의: 공개 CX-0145 Table 12 및 설명은 Day 5에 일말 재고 0과 DoS 0.80을 동시에 기재하고, Day 6에는 수지 -10과 서술상 재고 0이 혼재한다. 공급사 Table 13도 같은 형태이다. 따라서 원문의 Day 5~6은 정답 회귀시험으로 무비판적으로 복사하지 않는다. 정상 예제 Day 0~4만 공식 문서 예시 회귀시험에 사용하고, Day 5~6은 위 독립 산술과 문서 불일치로 표시한다. 정정판 또는 이 0.80을 설명하는 추가 계산 규칙: not found. 이를 숨기거나 저자가 제시한 값인 것처럼 0.00으로 정정하지 않는다.

TAKT 적용 시 영업일 말 DoS와 30초 단위 예상 첫 결품 시점은 별개의 값이다. 하루 안에 오전 결품 후 오후 입고가 있으면 하루 말 재고가 양수일 수 있다. 시간대별 평가에서는 처음 결품이 발생한 틱을 기록한다. 원문 DoS는 분산된 기업 간 공유용이고 30초 단위의 트럭 선택 최적화는 P 제안이다.

### 2.2 PURIS 및 보완 정보 규격

Catena-X CX-0146 v2.0.1(Supply Chain Disruption Notifications, 공개 Library; 발행 연도 not found)은 결품 방지에 보완적으로 사용하는 표준으로 CX-0118, 0120, 0121, 0122, 0128, 0145를 나열한다. 장애의 원인, 영향, 해결 조치 등을 전달하는 규격이며, 경보 이후 어떤 배송을 선택할지 수치 최적화하는 알고리즘은 아니다. https://catenax-ev.github.io/docs/standards/CX-0146-SupplyChainDisruptionNotifications

| 식별자 | 객체 | 우리 판의 대응 데이터 | 근거 |
|---|---|---|---|
| CX-0118 v2.0.0 | 배송 정보 교환 | 확정 출하 및 예상 입고 | https://catenax-ev.github.io/docs/Jupiter/standards/CX-0118-ActualDeliveryInformationExchange |
| CX-0122 v2.0.0 | 품목 재고 교환 | site/품목별 재고 관측 | https://catenax-ev.github.io/docs/Io/standards/CX-0122-ItemStockExchange |
| CX-0120, CX-0121 | 단기 자재 수요, 계획 생산 출력 | 발표된 수요와 상류 예정 공급 | https://catenax-ev.github.io/docs/standards/CX-0146-SupplyChainDisruptionNotifications |
| CX-0145 v1.0.1 | DoS | 품목 경보 및 미래 부족 | https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange |
| CX-0146 v2.0.1 | 공급망 장애 통지 | 장애 발생/인지/통지/조치 시각 | https://catenax-ev.github.io/docs/standards/CX-0146-SupplyChainDisruptionNotifications |

[P] 같은 재고라도 공급사 A 몫과 공급사 B 몫으로 배정돼 있다면 고객 전체 재고를 두 곳에 각각 공유하거나 합산하면 안 된다. TAKT의 단일 소유 엔진 내부에서 전체 관측을 사용할 수 있는지와 현실 다기업 데이터 접근을 별도 모드로 둔다. 실제 파트너 데이터의 교환은 자격·권한 및 사용 조건에 좌우된다. https://www.cofinity-x.com/use-case-explorer ; https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange

### 2.3 VDA: 요구 수량·시각을 연결하는 물류 메시지

VDA Arbeitskreis Kommunikation und Informationstechnologie, VDA 4984 v3.0(2022-03), VDA Recommendation 및 VDA 4985 v3.1(2023-04), VDA Recommendation은 제조사→공급사 및 공급사→상류 공급사 사이의 납품 일정·JIT 호출을 EDIFACT로 교환한다. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04

[P] 요구량 계획과 출하·입고 이벤트를 분리한 최소 메시지 모델: calloff_id, published_at, due_at, quantity, ship_from, receive_at, acknowledged_at, dispatch_at, estimated_arrival, available_at. 변경 버전 번호 및 수량 차이를 보존한다. 이 필드명은 본 보고서 자체 제안이지 VDA 원문 세그먼트 명세의 전재나 완전한 VDA 적합성 주장이 아니다. 공개 소개 페이지를 읽었고 ZIP 내부의 세그먼트·정확한 필수 필드 및 판별 규칙은 미검증이다. 정확한 VDA 세그먼트 전체 매핑: not found(이번 조사에서).

### 2.4 MMOG/LE와 IATF: 결품의 관리 및 대응을 검증할 것

AIAG/Odette, Global MMOG/LE v6.0, Introduction and Instructions, 2023년 3월. SCM 자체평가 및 지속개선 도구이며 v6 개정은 부족·위기 관리와 상류 공급사까지의 적용을 강화했다. 상세 카탈로그는 라이선스 획득이 필요하다. https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now

IATF Global Oversight, IATF 16949:2016 Sanctioned Interpretations, May 2022, SI 3, 6.1.2.3: 외부 공급 중단 등에 대한 연속 공급 비상계획, 영향 및 기간의 고객 통지, 적절한 주기의 효과 시험 및 기록을 요구한다. 이는 품질경영시스템의 비상계획 요구이지 평시 배차 점수 공식이 아니다. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf

[P] 시뮬레이터에는 정상 운송 외에 공급 중단이 인지된 시점, 영향을 받는 작지, 대체 수송 후보, 대응 전후 예상 정지 시간을 기록하는 장애 대응 시험을 둔다. 정기적인 실험 및 대응 이력의 재생이 가능해야 한다. MMOG/LE의 정확한 특정 평가 문항 번호, SCF 사용 의무 및 정량 Reichweite 경보 임계값은 not found.

ISO 22400-1:2014, Automation systems and integration — KPIs for manufacturing operations management — Part 1, ISO 공식 카탈로그는 제조 KPI 구성·교환·활용을 위한 산업 중립적 프레임워크를 설명한다. https://www.iso.org/standard/56847.html

ISO/IEC/VDI/SAE/ASTM/SEMI 전체 유료 표준 본문을 전수 확인하지 않았다. 이번 조사에서 본 질문의 SCF 대 키트 완성도 배차 우열이나 모든 OEM에 공통인 수치 임계값을 정하는 해당 기관 표준 조항은 not found. 표준의 부재를 입증한 것은 아니다. 자동차 전용 공개 근거(Catena-X, VDA, Odette/AIAG)가 질문에 직접 대응하므로 우선 사용한다.

### 2.5 Odette/AIAG LK03: 최종 결과를 실제 생산 차질로 계측

Odette International Ltd / AIAG, Key Performance Indicators for Automotive Supply Chain Management, LK03 v2.01, May 2020, §2.1, §2.4, Appendix A. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

[N] 생산 차질의 세 범주는 생산 순서/일정 변경과 보류, 미완성 제품, 자재 부재로 생산 불가능한 상태이다. 납품 정확도는 품목과 합의된 측정 기간별 수량·시각의 일치 및 기존 초과·미납 여부를 따로 측정한다. 측정 주기, Incoterms 등에 따른 측정점, 공급 방식별 적용 차이는 계약에 맞춰야 한다.

Appendix A의 delivery accuracy 공식을 수학 기호로 표현하면:

$$DA=100\,\frac{\sum_{(i,k)\in E}\mathbf1\{\text{정확한 납품}_{ik}\}}{|E|}\ \%. $$

E는 유효한 측정 대상 품목-기간 쌍의 집합이다. 분모가 0이면 N/A. 합의된 수량과 시각 및 이전 미납·초과 기준을 충족해야 정확한 납품이다. 작업지시가 닫힌 비율이 아니므로 TAKT의 주문 완료 기반 OTIF와 구별한다. VMI는 동일 문서 §2.1.7에서 합의된 최소/최대 재고 범위의 준수로 변형할 수 있다고 설명한다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

[P] TAKT용 결과 지표는 다음처럼 분리한다.

| 지표 | 정의/단위 | 변경 여부 |
|---|---|---|
| S | 재료 부족으로 시작 불가한 공장-틱 합계 | 주지표; 기존 엔진 계측 확인 |
| S_min | S/2, 공장-분(30초/틱) | 보고용 변환 |
| 생산 순서 변경/보류 | 해당 건수/수량 | 현재 엔진이 허용할 때만 별도 계측 |
| 불완전 생산품 | 완성하지 못한 채 다음 단계로 넘어간 제품 수 | 해당 동작이 없다면 모델 범위 밖 N/A |
| DA | 위 Odette 방식의 품목-기간 납품 정확도 | 신규 진단; 실제 계약에 맞는 데이터가 있을 때 |
| OTIF | 기존 작지 납기·종료 기준 정시율 | 기존 평가 계약 유지 |

실제 산업 지침의 점수표 예시가 있다고 해서 해당 가중치를 우리 장부 비용단가로 복사해서는 안 된다. 실제 계약상 손실 보상과 시뮬레이션의 비용단위/tick은 다른 값이다. 공장별 실제 금액, 유로/분, SCF 우선순위 가중치: not found.

## 3. (b) 벤더 구현: 보충 계획과 완성 가능한 작지의 분리

### 3.1 DDMRP: 자재별 위험 순위도 반드시 단순 I/소비율은 아니다

Microsoft, Dynamics 365 Supply Chain Management, Demand-driven planning, Microsoft Learn(문서 자체 버전/발행 연도 not found); SAP Integrated Business Planning, Demand-Driven Replenishment, 공식 Help(조회 페이지 버전/발행 연도 not found). https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-planning ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/924d86ad265841f3a63e0d88299e65ff.html

[V] 보충 계획의 net flow position(NF)은 다음과 같다.

$$NF_i=I_i+O_i-D_i^q,$$

I_i는 현재 실재고, O_i는 미수령 확정 공급량, D_i^q는 qualified demand(과거 미충족, 현재 수요, 기준에 맞는 미래 주문 급증량 등), 모두 개. Microsoft는 최대 재고 M_i(개) 대비 net flow의 비율을 보충 계획 우선순위에 사용한다.

$$Priority_i=100 NF_i/M_i\quad(M_i>0).$$

값 0은 높은 우선순위, 100은 낮은 우선순위라고 설명한다. 음수나 100 초과 등 범위 밖 값을 제품이 어떻게 처리하는지 이 페이지로는 확정하지 못했으므로 그대로 이식하지 않는다. 재주문 조건이 충족되면 보충 제안량은 M_i-NF_i이다. SAP IBP는 net flow가 yellow 상단 이하일 때 green 상단까지 보충하는 예제를 설명한다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/dc87d46d18fe41718c92db3d642bf17d.html

SAP S/4HANA Cloud의 Demand-Driven Replenishment 문서는 소비율과 분리된 리드타임으로 적·황·녹 버퍼를 산출하고 BOM 사용 및 소비 변동 등을 바탕으로 버퍼 품목을 선정한다고 설명한다. https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/4694a223d18b4f648ea0b2872cf1d2c5.html?locale=en-US

실무와의 연결: 커버리지 경보는 유지하되, 이미 운송 중인 공급이나 확정 공급을 무시하고 중복 긴급 운송하는지 확인한다. 반대로 NF에 포함된 공급은 당장 도착한 실재고가 아니므로 생산 시작을 허용하는 데 사용해서는 안 된다. DDMRP는 보충 오더 계획 기능이고 보완재들의 동시 충족 또는 특정 차량 최적 배차 우월성의 증거는 아니다. 버퍼를 실제로 지정하지 않은 TAKT에서 DDMRP 팔을 임의 버퍼값으로 생성하는 것은 권고하지 않는다.

### 3.2 Oracle Fusion Cloud Manufacturing: 작지별 부족 수량 및 배정 변경

Oracle Corporation, Oracle Fusion Cloud SCM Using Manufacturing 25D, Material Availability Workbench/Assignments(2025년 릴리스 계열), Oracle 공식 문서. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-work-order-material-availability-workbench.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html

[V] 계획자는 품목·고객·일자 등의 작업지시 우선순위 조건을 정의한다. 계산 프로세스는 사용 가능한 재고를 순서에 따라 배정한 후 부족과 예상 입고를 표시한다. 작업 상태는 전체/부분/불가 등으로 검토하며 중요 자재를 충족한 주문을 release하고 결품 작업을 hold할 수 있다. 낮은 우선순위의 배정을 해제해 높은 우선순위 작업으로 돌리는 기능도 있다. 비필수 재료 및 대체 부품 적용은 설정에 의존한다.

공식 문서의 부족량 계산을 기호로 표현한다.

$$e_{ji}=\max(0,Open_{ji}-(Projected_{ji}+Allocated_{ji}-Picked_{ji})).$$

j=작지, i=품목, Open=최종 조립을 위해 아직 불출해야 할 수량, Projected=우선순위 배정 기준 가용 수량, Allocated=피킹 과정에 할당된 수량, Picked=확정 피킹량, 모두 개. max는 문서에서 충족 시 부족 0으로 처리하는 설명을 반영했다. 식을 사용하기 전에 Projected에 Allocated/Picked가 어떤 상태로 반영되어 있는지 제품과 엔진의 회계 경계를 맞춰야 한다.

[V, 문서 예제의 산술 재구성] 제품 하나에 Box, Processor, Storage Unit이 각각 1개 필요한 서버 예시에서 품목별 재고 100개, WO1=70개, WO2=40개를 순서대로 배정한다. 피킹 전 순서상 WO1은 충족되고 WO2의 잔여 가용량은 품목당 30개로 완전 충족에는 각 10개 부족하다. 피킹 배정 후 원문의 표/본문 역시 WO2에 10개 부족을 표시한다. 단, 첫 번째 표(피킹 release 전)의 shortage 열은 WO2에 0을 표시하면서 상태는 부분 가용이라고 되어 있다. 이 부분은 공식 문서의 단계별 표시 차이 또는 불일치이며 첫 번째 표의 0을 물리적 부족 0으로 취급하지 않는다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html

[P] 우리 엔진에는 동일한 피킹 회계 단계가 확인되지 않았으므로 위 공식을 그대로 적용하지 않는다. 기존 재고에서 이전 가상 배분을 차감한 잔여 가용량 V_{ji}와 해당 배치 요구량 B_{ji}로 계산한다.

$$e^{TAKT}_{ji}=[B_{ji}-V_{ji}]^+,\qquad
Ready_j=\mathbf1\{\forall i\in Critical(j):e^{TAKT}_{ji}=0\}.$$

여기서 [x]^+=max(0,x). Critical(j)는 기존 엔진의 필수 BOM 품목 전체이다. Oracle의 설정상 비필수품 제외를 TAKT에 임의 추가하지 않는다. 실제 준비 여부에는 생산 능력·배치 release도 포함되므로 Ready는 자재 준비만 나타낸다. 문서의 기능을 현장 채택률 또는 수치 효과의 증거로 과대 해석하지 않는다.

### 3.3 Microsoft Dynamics 365: 자재와 능력의 동시 가용, 부분 배치 구분

Microsoft, Dynamics 365 Supply Chain Management, Operations scheduling, Microsoft Learn(문서 발행 연도 not found)은 finite materials 및 capacity를 함께 고려한 일정계획에서 필요 수량의 자재와 자원이 같은 시점에 가용하지 않으면 작업을 시작할 수 없다고 설명한다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/operations-scheduling

Microsoft, Release BOM and formula lines to the warehouse, Microsoft Learn(문서 발행 연도 not found)은 생산 오더 전체 대신 특정 공정 또는 생산량 일부에 대해서만 원자재를 출고할 수 있음을 문서화한다. 예제: 1,000개 생산 주문 중 다음 교대에 100개를 생산할 계획이면 100개에 대응하는 원자재를 release할 수 있다. 이는 실제 공장의 보편적인 배치 크기가 아니라 교육용 예시다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse

[P] TAKT에서는 작지 전체의 주문량을 한 번에 완성할 수 없다는 이유로 시작 가능한 배치까지 막지 않는다. BOM 필요량은 정확히 기존 배치 단위로 환산한다. 운송·조립 정책의 차이와 작업지시 분할 규칙 변경을 섞으면 안 된다. Microsoft Business Central의 생산 오더 released 상태도 물리적 피킹 또는 최초 작업 실행과 동의어는 아니다. https://learn.microsoft.com/en-us/dynamics365/business-central/production-about-production-orders

### 3.4 ERPNext: 재현 가능하고 읽어볼 수 있는 구현

Frappe Technologies 및 기여자, ERPNext 공식 사용자 문서(문서별 연도 not found) 및 공개 소스. Production Planning Report는 납기나 주문 금액으로 정렬한 순서에 따라 가용 자재를 주문에 배분하는 기능을 설명한다. 가구 생산 예제에서는 탁자·의자 중 현재 재고로 하나만 만들 수 있을 때 납기가 빠른 주문을 선택한다. 자동차 물류 실측은 아니지만, 작지 우선순위로 공용 재고를 배분하는 간단한 기능 시험에 적합하다. https://docs.frappe.io/erpnext/production-planning-report

Production Plan 문서의 보충량 계산은 BOM 총필요량에서 projected quantity를 빼는 구조이다. 예제의 완제품 100개, 부조립품 재고 20개 및 생산 예정 20개는 추가 부조립품 필요량 60개, 원재료 재고 20개 및 구매 예정 40개는 해당 예제의 원재료 필요량 40개로 제시된다. 단순 예제는 공급 도착 시각과 다단계 선후행을 검증하지 않는다. https://docs.frappe.io/erpnext/production-plan

소스 라이선스는 GPL-3.0이며 실제 구현을 별도 실험 서비스로 실행하거나, 문서의 계산 동작을 독립 구현한 회귀시험으로 사용할 수 있다. 코드를 직접 복사·결합하거나 재배포하기 전에 라이선스 의무를 별도로 검토한다. https://github.com/frappe/erpnext/blob/develop/license.txt ; https://github.com/frappe/erpnext

## 4. (c) 산업 사례와 공개 수치: 무엇을 가져올 수 있는가

### 4.1 OEM 계약 및 운용 방식

BMW Group, International Terms and Conditions for the Purchase of Production Materials and Automotive Components(IPC), version 2022-12-01, BMW 공식 PDF, §3.3~3.7, §4.3. 지정 계약에서 JIT/JIS를 요구하고, 수량·납기 위반 가능성이 알려지면 시정 조치 및 지체 없는 통지를 요구한다. 버퍼 재고가 약정되었거나 위기 공급 상황이면 월별(또는 별도 정한 합리적 기간) 재고 통지를 규정한다. 특정 공급업체와의 약정·책임에 따른 손해배상 조건을 포함한다. https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

월별 통지는 계약의 특정 재고 정보 통지 조건이지 실시간 재고 감시 주기 또는 1개월치 안전재고 권장값이 아니다. 이 IPC는 SCF나 키트 배차 가중치를 지정하지 않는다.

Saskia Graser/BMW Group(2024-10-29), PressClub Global, Regensburg ATS 보도자료. 공급 신호를 중앙 운송 제어에 연결하고 납품 우선순위에 맞춰 경로를 관리한다. 차량별로 다른 순서부품의 순서 준수가 특히 중요하다. 공장 내 수송 사례이므로 공장 간 차량 규모·거리·리드타임으로 이식하면 안 된다. https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory:-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en

Škoda Auto(2018-11-13), Škoda Storyboard, Mladá Boleslav 자동 소형부품 창고 보도자료. 자동 창고에서 부품을 꺼내 JIS로 조립라인에 공급한다. Škoda Auto(2020-09-29), Kvasiny 로봇 JIS 공급 보도자료는 현재 조립 차량에 맞는 배터리를 식별해 공급하는 사례다. 둘 다 사내 마지막 구간의 순서 제약 증거이다. https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ ; https://www.skoda-storyboard.com/en/press-releases/robot-delivers-just-in-sequence-parts-directly-to-the-production-line-at-the-skoda-auto-plant-in-kvasiny/

Toyota Motor Corporation, 75 Years of Toyota, Production Parts Logistics 및 Goguchi Production Control System Adopted(역사 자료, 해당 페이지 발행 연도 not found). Toyota의 설명은 필요 품목·시점·수량에 맞춘 pull을 공장 간 물류에도 적용하며, 초기 Koromo 생산관리에서 최종 조립에 대응하여 공정 간 동일 그룹 수량으로 부품을 관리했다는 사례를 담는다. 이는 부품별 수량 균형과 최종 조립 동기화를 뒷받침하는 역사적 정성 근거이다. 현재 Mikawa 현장의 구체적인 우선순위 점수나 실측 효과의 근거는 아니다. https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html ; https://www.toyota-global.com/company/history_of_toyota/75years/text/taking_on_the_automotive_business/chapter2/section4/item6.html

### 4.2 수치, 분모, 전이 조건

아래 수치는 유형별로 분리했다. 특히 보도자료의 설비 규모를 정책의 효과 크기로 읽지 않는다.

| 수치 | 무엇을 측정·규정했나 | 조건 및 TAKT 전이 | 출처 URL |
|---|---|---|---|
| 1~4주 | CX-0145 공급 가시성 계획 기간 | 배정된 재고를 교환하는 단기 계획; 30초 배차 평가 창 또는 안전재고 일수 아님 | https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange |
| DoS 1.00, 1.20, 2.00일 | CX-0145의 정상 산술 예시 일부 | 예제 검증만; 현장 안전재고 범위 아님 | https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange |
| 월별 또는 별도 합의 주기 | BMW IPC의 조건부 재고 통지 | 계약에 따른 보고; 배차 결정 시각 아님 | https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| 57초/완성차, 최대 1,400대/근무일 | BMW Regensburg의 생산 간격 및 일 생산 규모 발표 | 차종·교대·사내 흐름 조건. 57초=1.9 TAKT 틱의 단위 환산만 가능. 2틱으로 고정하면 60초가 되어 원문 takt와 다름. 운송 및 배치 사이클로 복사 금지 | https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory:-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en |
| 약 50 견인차 열차, 140 초과 STR, 약 10,000 부품배송/근무일 | Regensburg 사내 ATS 운용 규모 | 차량별 편차, 거리, 적재량, 정지시간 분포 not found. 공장 간 트럭 수로 전이 금지 | 같은 BMW 공식 URL: https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory:-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en |
| 71,000 SLC 수용, 입고·피킹 각각 시간당 최대 580 SLC | Mladá Boleslav 자동 창고, 2018년 발표 | 소형 적재용기 단위; 부품 개수/시간 또는 트럭 도크 처리량으로 바꾸려면 용기당 수량과 경계 실측 필요 | https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| 45,000 SLC 수용 | Kvasiny 유사 소형부품 창고, 2017년 설치(2018년 Mladá Boleslav 자료에 비교 수록) | 저장 용량이며 재고 목표량 아님 | https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| 10대분 그룹 | Toyota 초기 Goguchi 역사 설명의 그룹 수량 예제 | 동일 그룹의 필요 부품을 동기화하는 예제; 현재 물류 표준 로트량 아님 | https://www.toyota-global.com/company/history_of_toyota/75years/text/taking_on_the_automotive_business/chapter2/section4/item6.html |
| 0~100 우선순위 척도, 예시 53 | Microsoft DDMRP의 최대 재고 대비 net flow 우선순위 설명 | buffer 적용 품목의 계획 순위; 보완재 배차 점수 아님 | https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-planning |
| 100개 재고, 70/40개 작지 | Oracle의 자재 배정 설명 예제 | 순서별 공용재고 차감의 검증 fixture로 활용 가능; 실측치 아님 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html |

### 4.3 필요한 값 중 아직 찾지 못한 것

| 찾고자 한 실무 수치 | 결과 |
|---|---|
| Leipzig/Regensburg의 부품별 실제 Reichweite 적색/황색 경보 기준, 공장 간 긴급 수송 순위 가중치 | not found |
| Mladá Boleslav의 공장 간 품목별 운송 우선순위 및 정지 시간 비교 데이터 | not found |
| Mikawa 현재 실제 부품별 커버리지 임계값 및 JIT/JIS 예외 처리 순위 | not found |
| Hyundai Asan, BMW Spartanburg의 본 질문과 동일한 배차 정책 수치·원자료 | not found(기존 일반 보고서가 사용한 Spartanburg 인터뷰는 이번 새 근거에 중복 사용하지 않음) |
| 업계 전체의 허용 결품 수, 목표 조립 키트 완성률, 동일 조건 SCF 대비 감소율 | not found |
| 실제 공장별 정지 손실 단가, 공급사 페널티 단가, 긴급 수송 단가를 동일 통화·시간 기준으로 비교 가능한 범위 | not found |
| 전체 자동차 공장군에 공통인 적정 예측 창, 30초 정책 계산 예산 | not found |

따라서 현재 판에 임의의 2시간/4시간 경보, 95% 완성률, 특정 유로/분 손실을 실무 표준으로 넣지 않는다.

## 5. 현장 방법과 학술 방법의 간극

| 쟁점 | 확인된 실무 접근 | 이론 또는 TAKT와의 차이 | 필요한 조치 |
|---|---|---|---|
| 재고 커버리지 | 배정된 품목 재고와 일말 예측, 공급 파트너 교환(CX-0145) | 짧은 실제 중단이 일말 재고에서 사라질 수 있음 | 일 단위·틱 단위를 병행 |
| 계획과 실행 | ERP 보충 요청, 주문 배정, release/hold(Oracle/DDMRP) | 주문 배정 알고리즘을 트럭 투어 순위로 그대로 옮길 수 없음 | 동일 투어 후보의 결과 차이를 계측 |
| 다단계 정보 | VDA 호출 및 공급 정보 교환, Catena-X 장애 통지 | 전체 공장/품목의 완전한 실시간 상태를 항상 볼 수 있다는 가정과 차이 | published/observed/available 시점 기록 |
| 생산 순서 | JIS 및 유한 자재·능력 | 순서가 자유로운 키트 극대화와 다름 | 현재 생산 순서 고정, 배치별 평가 |
| 정지 방지와 실제 손실 | LK03의 납품 정확도, 차질 분류 | 높은 품목별 정확도가 곧 낮은 정지 틱이라는 보장 없음 | 공장 정지와 작지 OTIF 별도 결과 |
| 장애 대응 | IATF 비상계획, MMOG/LE 위기 관리 | 정적인 우선순위만으로 다단계 장애 해결 불가 | 관측 지연 및 공급 장애 스트레스 시험 |

근거: https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-work-order-material-availability-workbench.html ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-planning ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://catenax-ev.github.io/docs/standards/CX-0146-SupplyChainDisruptionNotifications ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/operations-scheduling ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; https://www.odette.org/mmognp/mmog_introduction_v6.pdf

위의 실무 접근은 문서화된 규격·기능·사례에 근거한다. 실제 OEM 전체가 같은 구현을 쓴다는 일반화, 이들 방법의 채택률과 비용 개선률, 학술 최적해에 대한 산업 현장의 평균 최적성 격차는 not found.

## 6. (d) 공개 데이터, 표준 예제, 오픈소스

| 자원/발행 주체 | 공개 내용·접근 조건 | 무엇을 검증할 수 있나 | 무엇을 검증할 수 없나 |
|---|---|---|---|
| Catena-X CX-0145 v1.0.1, Catena-X Library | HTML 공개 규격, 예제 표/JSON 및 API 설명; 실거래 정보는 파트너 권한 필요. 문서 재배포 조건은 별도 확인 | DoS의 정상 산술, 거래 상대별 재고, 업데이트 시점 | 실제 OEM의 결품 분포와 정책 효과 |
| Eclipse Tractus-X PURIS, 기여자들 | 공개 GitHub, 코드 Apache-2.0, 비코드 LICENSE_non_code CC-BY-4.0 표시 | 단기 공급 정보 교환, 테스트 데이터 및 메시지 연동의 기반 | 독립적인 자동차 트럭 배차 최적화 엔진 또는 실제 OEM 원자료 |
| ERPNext, Frappe 및 기여자 | 공개 GitHub GPL-3.0, 웹 제조 문서 | 공용 재고의 주문별 배분, 다단계 BOM, 자재 이송 | 실제 자동차 도크/운송·정지 로그 |
| Odette/AIAG LK03(2020) | PDF 공개 열람, 저작권 보호; 무단 복제 금지 | 납품 정확도 및 생산 차질 분류 | SCF/키트 배차 정책의 원시 기록 |
| Oracle/Microsoft 제조 문서 | 공개 열람 문서, 상용 소프트웨어 접근 조건은 계약/라이선스에 따름 | 계획·할당 단계별 계산 예제, 업무 흐름 | 공개 자동차 실험 데이터 |

URL: https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange ; https://github.com/eclipse-tractusx/puris ; https://eclipse-tractusx.github.io/docs-kits/26.06/kits/puris-kit/operations-view/ ; https://github.com/frappe/erpnext ; https://github.com/frappe/erpnext/blob/develop/license.txt ; https://docs.frappe.io/erpnext/production-planning-report ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/operations-scheduling

Tractus-X PURIS는 특히 이번 관점에서 추천하는 새로운 소스이다. Operations View 문서의 검색 색인에는 로컬 테스트와 통합 테스트 안내가 있고 GitHub 원문에서는 라이선스를 확인했다. 다만 Operations View 원문 URL은 열기 시 cache miss였고, 실제 설치/통합 테스트나 샘플 파일 다운로드 및 실행은 하지 않았다. 소스 파일의 특정 함수에 이 정책 알고리즘이 있다는 주장은 하지 않는다.

완전한 공개 벤치마크의 요구사항: 시간표가 있는 작지, BOM, 수요 발표 시각, 각 위치의 초기 재고, 출하와 사용 가능 시각, 적재·도크·운전자 제약, 공급 장애, 두 정책의 독립 반복 및 결과 장부. 이를 모두 포함하고 실제 SCF 대 키트 정책을 검증할 수 있는 공개 OEM 데이터셋: **not found**.

## 7. (e) 재현 시험: 실무와 맞추되 우리 엔진의 기존 계약은 유지

이 절은 모두 P 제안이며 아직 실행된 결과가 아니다. 기존 일반 보고서의 학술 정책 팔을 전부 재작성하지 않고, 표준·벤더 문서에서 얻은 실무 측면에 특화된 시험을 제안한다.

### 7.1 정의와 실무형 정책

현재 결정 틱 t, 기존 후보 집합 A_t, 작업 j의 필수 품목 i, 필요량 B_ji(개/배치), 가상 순차 배분 후 사용 가능량 V_ji(u|t,a)(개), 예상 사용 가능 시각 u(tick), 후보 a의 결과, 관측 정보 집합 F_t를 둔다. 실제 가용성은 도크 하역 및 기존 엔진 입고 이벤트 이후만 인정한다.

$$Ready_j(u|t,a)=\mathbf1\{V_{ji}(u|t,a)\ge B_{ji}\ \forall i\in Critical(j)\}.$$

라인 자유 상태 L_j(u), 이미 발표되어 작업 시작 가능한 상태 D_j(u)를 각각 0/1 지시값으로 정의한다. 기존 엔진의 선택 순서에 따라 다음 실행 가능한 배치만 평가하고 선행 배치의 소비는 차감한다. 단순화된 예상 최초 시작 시각은 다음과 같다.

$$T_j(a)=\inf\{u\ge t:Ready_j(u|t,a)L_j(u)D_j(u)=1\}.$$

비용 예측에 쓸 때는 후보마다 같은 창 W와 같은 다른 운송·생산 조건으로 계산해야 한다. 끝까지 시작하지 못하면 >t+W(검열)로 표시한다. 이 수식은 Dynamics 365의 유한자재·능력 및 Oracle 작지별 자재 가용성 개념에 착안한 자체 구현이며 해당 상용 제품의 내부 알고리즘이라고 주장하지 않는다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/operations-scheduling ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-work-order-material-availability-workbench.html

| 팔 | 정책 | 변경하는 것 |
|---|---|---|
| P0 | 현재 활성화된 제품 정책(기준판) | 없음 |
| P1 | 기존 일반 보고서와 같은 SCF(정적 재고/계획 소비율, 작은 순) | 품목 경보→후보 순위만 |
| P2 | 발표 수요·예상 입고 기준 첫 결품 시점과 도착 슬랙 | 품목 경보의 품질만 개선 |
| P3 | 실무형 작지 준비 우선: 후보가 기존 생산순서의 필수 BOM을 언제 충족시키는지 평가 | 순서대로 가상 재고 차감, 예상 창 내 추가 배치 시작 수, 첫 시작 시각, 동률 기존 규칙 |
| P4 | 부족 경보 + 생산 가능성 + 예정 운송 기회 | 동일 후보 중 예상 재료 정지 감소 비용을 우선, 동률은 P2 긴급도 및 기존 tie-break |

P3은 완성 배치가 추가로 많아지는 순서를 기본으로 두되 시각을 별도로 저장한다. P4의 진단 점수는 다음의 단순 예상 차질로 한다.

$$\widehat S(a)=\sum_{p,u\in[t,t+W)}\mathbf1\{\text{수요 존재, 라인 자유, 필요한 배치의 자재 부족}\},$$

$$G(a)=\sum_p c_p[\widehat S_p(a_{ref})-\widehat S_p(a)],$$

c_p는 해당 공장의 기존 비용단위/틱 정지 단가, G는 비용단위, a_ref는 모든 후보에 공통인 기준 운송 계획. 점수가 클수록 우선. 기준 행동을 hold로 할지 기존 선택으로 할지는 기존 엔진의 적법성과 실험 계약을 확인하고 동결한다. 후보 묶음을 새로 생성하는 정책과 순위만 바꾸는 실험을 분리한다. 단순 결품 종류 수나 품목 가중치를 임의로 최대화하지 않는다.

정지 감소가 없는 단독 배송이라도 보완 배송과 함께 필요하면 버리지 않는다. 상류 배송은 최종 조립의 실제 투입 가능 시각을 별도로 산정한다. 초기 시험은 현재 엔진의 합법 후보만으로 수행하며 추가 묶음 생성이나 실제 작지 hold/release 변경은 별도 단계이다.

### 7.2 공개 예제 회귀시험 및 실무형 반례

| ID | 입력 | 정답/검증 |
|---|---|---|
| V1 | CX-0145 Day 0~4 예제(§2.1) | 2.00, 1.00, 1.20, 2.00, 1.00일 |
| V2 | CX-0145 Day 5~6(§2.1) | 독립 수지 0, -10. 원문 0.80 불일치 명시; 엔진 회귀 정답으로 원문 오류 복사 금지 |
| V3 | Oracle 예제 품목별 100, WO1=70, WO2=40 | 순차 배정 후 WO1 70, WO2 최대 30, WO2 각 10 부족. 첫 표의 shortage 0 표시를 물리적 가용으로 해석하지 않음 |
| V4 | 1,000개 작지, 기존 배치 100개(교육용 Microsoft 예제에서 차용) | 자재 준비 판단은 실제 다음 100개 배치 기준. 나머지 900개까지 한 번에 있어야 한다고 가정하지 않음 |
| V5 | 하루 안에 수요 1개가 먼저 발생, 그보다 늦게 1개 입고, 시작 재고 0 | 일말 수지 0이지만 입고 전 부족 틱>0 |
| V6 | 미출하/출하 예정/실제 운송 중/하역 완료 이벤트의 순서 기록 | 하역 및 사용 가능 이전에는 배치 시작 불가 |
| V7 | 품목 A, B를 모두 필요로 하는 배치, A만 보충할 수 있고 B는 창 안 공급 불가능 | 해당 A 배송만으로 재개했다고 표시 금지 |
| V8 | 발표 수요와 재고가 같고 미발표 미래 수요만 다름 | 정책은 두 상태에서 같은 결정을 해야 함 |
| V9 | SCF가 낮은 버퍼 품목의 확정 입고가 이미 예정 | ETA 보정 팔에서 공급 중복 여부 확인; 정적 SCF와 분리 |
| V10 | JIS 순서 A→B이고 B 배치만 완성 가능, A 결품 | 기존 엔진 순서가 고정이라면 B 선행 생산 금지. 순서 변경 모드는 별도 실험 |

V1~V4 근거 URL: https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse . V5~V10은 이 보고서의 자체 설계이고 실측 수치가 아니다.

다음 작은 결정론적 반례는 실무적 교훈인 '자재 경보 순서와 생산 재개 순서의 불일치'를 직접 검증한다. 기존 일반 보고서의 반례를 재인용하지 않고 다음 입력을 제안한다. 하나의 트럭이 배송 한 건에 2틱을 쓰고 다음 배송을 시작할 수 있다. 하역 완료는 해당 시각의 생산 시작 판단보다 먼저 처리한다. 초기 두 공장 X/Y는 각각 한 배치가 대기 중, 이후 새 수요 없음, 설비 자유. X의 A,B는 각각 재고 0, BOM 각 1. Y의 C는 재고 0, BOM 1. B는 외생 확정 입고가 t=10에만 들어오며 차량 후보는 A 또는 C, 두 배송 모두 적법하고 동일 비용. t=0~9의 10틱을 평가한다.

| 행동 순서 | X 최초 시작 | Y 최초 시작 | X 정지 틱 | Y 정지 틱 | 전체 |
|---|---:|---:|---:|---:|---:|
| A(2), C(4) | 10 | 4 | 10 | 4 | 14 |
| C(2), A(4) | 10 | 2 | 10 | 2 | 12 |

SCF의 세 품목 경보가 모두 0일 수 있고, 기존 tie-break가 A를 먼저 고르면 위 첫 행을 재현한다. 키트/생산 재개 점수는 Y의 C를 먼저 선택할 수 있다. SCF가 동률에서 이미 C를 선택하면 두 정책이 같다. 반대로 Y에 당장 생산 수요가 없거나 X의 B 입고가 t=2로 앞당겨지면 같은 결론을 그대로 주장할 수 없다. 따라서 SCF의 무조건 열등이 아니라 조건에 따라 우선순위가 달라져야 한다는 시험이다. 14 및 12는 자체 fixture의 산술이지 산업 실증치가 아니다.

### 7.3 비교 및 홀드아웃 절차

| 단계 | 대상 | 통제·판정 |
|---|---|---|
| 계측 확인 | P0 기준판 계측 전/후 | 이벤트 순서·장부·작지 상태·상태 해시 일치, 기록만 늘어남 |
| 회귀시험 | V1~V10 및 작은 2공장 반례 | 기대값, 시간 경계, 중복 배정 없는지 확인 |
| 개발 | EU-LEIPZIG, 사용되지 않은 개발 시드 15개를 예시로 제안 | 관측 지연, 예측 창 W, 동률 규칙, 계산 예산 결정 |
| 동결 비교 | EU-LEIPZIG 신규 30 시드짝을 예시로 제안 | P3-P1 주 비교 및 P4-P0 도입 비교, P2-P1 원인 분리 |
| 외부 홀드아웃 | Škoda Mladá Boleslav 판의 신규 30 시드짝(제안) | 정책 동결. 해당 판이 이미 튜닝에 사용됐다면 미사용 판으로 사전 교체 |
| 현실성 스트레스 | 동일 판에서 정보 지연, 일부 확정 입고 지연, 복수 결품, JIS 순서 의존, 상류 장애 | 각 변경값 사전등록. 정상 정책 성능과 스트레스 결과 별도 보고 |

Škoda를 이 관점의 주 홀드아웃으로 고른 것은 기존 일반 보고서의 Mikawa 선택을 복제하지 않기 위한 제안이며, 실제 독립성이 확인된 것은 아니다. 15/30쌍은 시작 설계값이고 검정력 근거에 의한 산업 수치가 아니다. 실제 필요한 시드 수는 개발 짝차 분산과 사전 정의한 최소 의미 효과량으로 정한다. 사용되지 않은 시드는 로그에서 확인한다. 결과 보고 전에 코드 SHA, 판 입력 해시, 난수 스트림별 외생 사건의 고정 규칙, 후보 생성기, W, 판정 계약을 봉인한다. 현재 프로젝트의 정확한 비용 허용폭, OTIF 허용폭 및 W는 not found.

### 7.4 장부·실무 KPI와 실패 판정

기존 비용 장부는 유지한다. H를 종료 틱, C_j를 완료 틱(미완료이면 +∞), d_j를 납기, Q_j를 주문량(개), r_j를 비용단위/(개·tick)라고 할 때 기존 close 시점 비용과 보조 누적 비용을 다음처럼 같이 표시한다.

$$C_{late}^{legacy}=\sum_{j:C_j\le H}r_j Q_j[C_j-d_j]^+,$$

$$C_{late}^{accrued}(H)=\sum_{j:\,released_j\le H}r_j Q_j[\min(C_j,H)-d_j]^+.$$

두 식의 평가 경계는 엔진에서 H 틱의 이벤트 포함/제외 정의를 확인한 뒤 고정한다. Q_j가 전체 작지 수량을 사용하는 현재 계약을 그대로 따른 보조 지표이며 부분 납품의 실무 청구 규칙을 뜻하지 않는다. 미완료 지각 주문이 정책에 따라 증가해 기존 장부에서 지각 비용이 사라지는 문제를 드러낸다. 실제 공급사 배상 방식의 보편적 수식은 not found. BMW IPC §3.5는 계약 위반에 따른 손해 배상 가능성을 명시할 뿐 이 비용 공식을 제공하지 않는다. https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

기존 OTIF는 질문에서 정한 작지 단위 지표로 계속 계산한다.

$$OTIF_H=100\,\frac{\#\{j:due_j\in[0,H],\,C_j\le due_j\}}{\#\{j:due_j\in[0,H]\}}\ \%.$$

분모 0은 N/A. 수요가 외생 고정되어 있어야 팔 간 비교가 가능하고, 정책에 의해 생성되는 상류 작지의 코호트가 달라지면 동일 외생 고객 주문을 따로 집계한다. Odette 납품 정확도 DA와 동일시하지 않는다.

짝차는 시드 k별 D_k=S_{P3,k}-S_{P1,k}로 고정한다. 통계 계산은 기존 일반 보고서 §7.5의 사전등록 시드짝 및 신뢰구간 방식을 재사용한다(학술 서술은 여기서 중복하지 않음). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q132/webgpt.md

| 결과 | 판정 |
|---|---|
| 사전등록 주 비교에서 정지 틱 짝차 95% CI 상한이 0보다 작고 독립 홀드아웃에서도 실용 기준 충족 | 해당 조건에서 P3 정지 감소 지지 |
| 홀드아웃에서 P3-P1 차이 CI 하한이 0보다 큼 | 해당 조건에서 P3의 우월성 주장은 반증 |
| CI가 0을 포함 | 방향 미확정; 산업 사례를 이유로 성공 처리하지 않음 |
| 키트 완성도는 증가했지만 정지 틱은 줄지 않음 | 준비 지표와 목표가 어긋남; 해당 키트 점수의 목표 적합성 실패 |
| P2가 P3보다 효과적 | 해당 환경에서는 정보 개선이 완성도 점수보다 중요할 수 있음. 메커니즘 로그 확인 |
| 기존 P0보다 OTIF/누적 비용 악화가 판정 계약 위반, 법규 위반, 새로 막힌 작지, 중복 재고 소비 발생 | 제품 정책 승격 불가(무결성 위반은 실험 자체 무효) |
| 로그에서 정보 누출, 생산순서 변경, 호출 수요 변경, 팔별로 다른 후보 생성기 또는 처리시간을 발견 | 비교 계약 위반. 순위 효과와 다른 기능 효과 분리 후 재실행 |

### 7.5 현장 방식에 특화된 계측 산출물

결정마다 아래를 CSV/JSONL 등 기계 판독 가능 형식으로 기록한다. 이름은 신규 설계 제안이며 엔진의 현행 API 필드명으로 주장하지 않는다.

    decision_id, decision_tick, board_id, seed, policy, state_hash, info_hash
    candidate_id, route_bundle_id, item_id, site_id, qty, legal
    demand_published_tick, observation_tick, stock_available, allocated_virtual
    calloff_due_tick, planned_receipt_tick, asn_status, eta_tick, available_tick
    static_cover, projected_business_day_dos, first_shortage_tick, slack_tick
    next_work_order, next_batch, bom_version, missing_item_ids, shortage_qty
    predicted_first_start, predicted_stop_ticks, score, tie_break, chosen
    actual_available_tick, actual_stop_ticks, disruption_type

실제 데이터가 없는 필드는 UNKNOWN 또는 NOT_MODELLED로 명시한다. 누락을 숫자 0으로 변환하지 않는다. 표준의 JSON/EDI 적합성을 지금 단계에 주장하지 않는다. 실무 적합성에 필요한 메시지 흐름 및 가용성 계산부터 회귀시험으로 확보한다.

## 8. 조사 한계와 확정/미확정 분리

- 확정 가능한 것은 공개 규격의 의미, 명시된 벤더 기능 및 OEM이 자체 발표한 특정 현장 사례이다. 표준이 최적 배차 방법을 규정하는 것은 아니고, 제품에 기능이 존재한다고 현장 보급률이나 우월성이 입증되는 것도 아니다.
- Catena-X CX-0145 Day 5~6 및 Oracle 초기 예제의 표시 불일치를 확인했다. 임의로 원문을 정정하지 않았다. Odette LK03 생산 정지 정의 및 납품 정확도 공식은 PDF 화면도 확인했다. MMOG/LE 서문 화면 확인, BMW IPC·IATF PDF 및 LK03 일부 페이지 화면 조회는 cache miss였고 해당 부분은 읽힌 PDF 텍스트에 의존했다. SAP Missing Parts 페이지는 열기 시 본문이 표시되지 않아 근거에서 제외했다. PURIS Operations View는 검색 색인에 의존한 부분이 있다.
- ISO 22400은 공개 카탈로그 수준, MMOG/LE 상세 유료 카탈로그 및 VDA ZIP 내부 세그먼트는 미확인이다. 산업 표준 전체를 전수 검토했다는 주장을 하지 않는다.
- 실무에서 쓰는 SCF/키트 가중치, 공장별 안전재고 기준, 직접 정지 감소율, 동일 OEM의 정책별 원자료는 not found. 기존 일반 보고서보다 새로운 근거를 우선했지만 본 질문의 직접 비교 증거는 추가 확보하지 못했다.
- 선택한 홀드아웃 판, 예시 시드 수, 정책 점수, 계산 경계는 조사자의 제안이다. 실제 시뮬레이터 구현, GitHub의 엔진 소스나 로그, 오픈소스 예제 실행은 검증하지 않았다. 공개 문서에서 제시한 수치와 자체 시험값을 분리했다.
- 우리 판에 권고하는 핵심은 '커버리지 경보 → 주문별 필수부품의 완성 예상 및 공급 차질 → 기존 합법 운송 행동의 순위 → 실제 정지·비용 검증'이라는 분리된 절차이다. 어느 팔을 기본값으로 승격할지는 독립 홀드아웃 검증 뒤 판정한다.

## 9. 최종 매핑 — 이 관점이 우리 사례에 바꾸는 것

| 우리 사례 권고 | 실무적 근거 | 지원 출처 URL |
|---|---|---|
| Reichweite는 경보로 남기고 배정 재고·일말 DoS·틱별 첫 결품을 분리 | 자동차 산업 DoS 의미와 적용 범위 | https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange |
| 수요 호출, 예상 입고, 실재고, 장애 통지, 사용 가능 시점을 구분 | VDA 및 Catena-X 정보교환 | https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://catenax-ev.github.io/docs/standards/CX-0146-SupplyChainDisruptionNotifications |
| 공용 재고 중복 배분 금지, 작지의 전체 필수자재와 배치 크기 확인 | Oracle 자재 할당·Microsoft 유한자재 일정 및 부분 release | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/operations-scheduling ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse |
| 보충 계획의 긴급도와 실제 물리적 가용성을 혼동하지 않음 | DDMRP net flow와 버퍼 | https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-planning ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/924d86ad265841f3a63e0d88299e65ff.html |
| 혼류 조립 순서와 부품 동기화를 유지, 사내 물류 수치를 공장 간 배차에 무단 이식하지 않음 | OEM 실제 사례 및 역사 | https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory:-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system?language=en ; https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ ; https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html |
| 납품 정확도와 생산 정지, 보류·미완성품을 독립 KPI로 구분 | Odette/AIAG LK03 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 비상 공급의 정보 지연과 대응 계획을 별도로 시험 | MMOG/LE 및 IATF 비상계획 | https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf |
| 공개 예제와 코드로 정보 모델·재고 배분을 회귀 검증하되 실제 성능 비교는 자체 동결 실험으로 | Tractus-X PURIS Apache-2.0, ERPNext GPL-3.0, 표준 예제 | https://github.com/eclipse-tractusx/puris ; https://github.com/frappe/erpnext/blob/develop/license.txt ; https://docs.frappe.io/erpnext/production-planning-report ; https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange |
