---
id: Q130-webgpt
question_id: Q130
domain: logistics
source: webgpt
title: 컨트롤 타워의 예외 우선순위 — 생산 연속성과 운임이 같이 뜰 때
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q130 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q130 연구보고서 — 자동차 인바운드 4PL 관제탑의 동시 예외 우선순위: 생산 연속성과 운송비의 충돌

조사 기준일: 2026-11-28. 조사 방식: 일반 웹 검색, 원문 사이트와 기관 저장소 대조. 범위: 공급사·부품 공장·조립 공장 사이의 자동차 생산 인바운드 물류, 관제탑의 당일 실행 의사결정. 완성차 출고 물류, 전략적 공급망 입지 최적화는 직접 적용 범위 밖이며, 관련 방법론만 제한적으로 참고한다.

## 0. 요약 및 판정

**결론: 납품 지연 자체의 순서가 아니라, 결품 발생까지의 잔여 시간과 공급망 전체에서 대응으로 실제 줄일 수 있는 생산 손실을 기준으로 예외를 판별하고, 합법적이고 실행 가능한 운송 대안의 증분 비용을 함께 비교해야 한다.** 자동차 분야에서 이 방향을 직접 뒷받침하는 공개 근거는 Renault–Shippeo의 관제탑, Bosch/ZF/Geis의 ProveIT, Ford–MIT의 공급망 위험노출 연구다. 그러나 CEVA 또는 다른 4PL 업체가 사용하는 모든 고객 공통의 동시 예외 우선순위 산식, 가중치, 자동 승인 금액 및 배차 소스코드는 **not found**다.

직접 확인한 세 가지 구체적 사례:

- Renault–Shippeo(2024): 예상 도착시각이 공장 부품 결품 예정시각보다 늦을 때 경보를 발생시키고, 예상 비용을 포함한 대응안을 제시한다. 출처: https://www.shippeo.com/resources/explore/customer-stories/renault-group
- Meyer et al.(2018): Bosch 밀크런에 대해 경로 변경부터 생산부서 통보까지 7단계의 대응 확대 구조를 제안하고, 재고로 버틸 수 있는 경우 다음 정규편을 허용한다. 출처: https://doi.org/10.1007/s13676-017-0108-5 ; 공개 전문: https://publikationen.bibliothek.kit.edu/1000164428/151679865
- Simchi-Levi et al.(2015): Ford 사례에서 재고, 대체 공급원, 생산 BOM 및 생산 손실을 연결하여 복수 노드의 공급 중단 영향도와 자원 배분을 평가한다. 출처: https://doi.org/10.1287/inte.2015.0804 ; 전문: https://pubsonline.informs.org/doi/pdf/10.1287/inte.2015.0804

TAKT에 대한 권고는 (1) 결품 여유시간 경보, (2) 저비용 대응부터 후보 생성, (3) 동시 예외와 동일 트럭·도크·부품 상호작용을 공동 평가, (4) 정지·지각·운송·재고의 증분 총비용으로 선택, (5) 생산 연속성 및 서비스 제약을 별도 판정하는 것이다. 이는 위 근거를 합성한 **연구 가설**이며, 상용 관제탑의 실제 독점 알고리즘을 복제했다고 주장하지 않는다.

### 증거 표기

| 표기 | 의미 |
|---|---|
| 확립 | 공개 원문에서 명시적으로 확인한 정의·규칙·수학적 관계 또는 법적 요구. 모든 기업에 동일하게 적용된다는 의미는 아님 |
| 사례/실무 | 특정 회사·사업자·실험의 공개된 운영 방식 또는 자체 보고 결과. 일반화에는 추가 검증 필요 |
| 제안 | TAKT에 맞춰 이 보고서에서 정의·도출한 산식 및 실험 설계. 아직 엔진에서 시험하지 않음 |
| not found | 조사 범위에서 확인 가능한 출처를 확보하지 못함. 존재하지 않는다고 단정하지 않음 |

자료 접근: CEVA 4PL 소개 및 글로벌 OEM 사례, SAP 일부 도움말, Baller et al. 출판사 페이지는 검색 색인에 나타난 공식 본문/초록은 확인했으나 직접 열기에서 캐시 오류 또는 접근 제한이 발생했다. Meyer et al.은 KIT 공개 PDF의 4.3~4.5절, 5절을 열어 확인했다. Kongsberg 매뉴얼 11·13쪽은 페이지 이미지도 확인했다. Ford CSR, Meyer 및 Ford 연구의 일부 PDF 페이지 이미지 요청은 실패하여 해당 텍스트를 근거로 삼았다. Falsafi et al.(2018, 2022)와 Baller et al.(2022)은 저자·출판 정보 및 초록에 한정해 인용하며, 읽지 못한 전문 수식·사례 세부 조건은 추정하지 않는다. 검색 결과에서 찾은 공식 원문 URL을 아래에 모두 기재한다.

## 1. (a) 운영 정의와 의사결정 시점의 가용 정보

### 1.1 4PL의 역할과 문제의 경계

CEVA는 4PL을 여러 운송사 및 물류 제공자를 조율하는 중립적 관리 계층으로 설명한다. 관제탑을 통해 주문부터 운송 실행·청구에 이르는 가시성을 모으고, 운임 및 서비스 지표를 함께 관리한다. 따라서 관제탑은 관측, 판단, 조치, 확인을 연결하는 운영 기능이지 단순 GPS 지도에 그치지 않는다. 다만 이 설명은 회사가 제공하는 서비스 소개이지 특정 OEM의 배차 공식은 아니다. 출처: https://www.cevalogistics.com/en/what-we-do/ceva-4pl-solutions

공식 SAP IBP 문서 역시 고객이 설정한 조건에 따른 재고 부족 및 수급 불균형 알림, 처리 절차서, 담당 케이스 관리를 제공한다. 임계값이 고객별 설정이라는 사실과 경보가 존재한다는 사실은 고정된 전 산업 공통 가중치가 있다는 증거가 아니다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/f4caa31df12b4cd99c4e33352a569567.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/3fbecc72ba3a41fb8c867e4ee16289bd.html

**TAKT 운영 정의(제안)**:

- 예외(exception): 현재 실행 계획으로는 향후 납품 또는 생산 서비스 조건을 위반할 가능성이 있어 추가 판단이 필요한 상태. 교통 지연, 출발 지연, 가용 수량 부족, 도크 포화, 차량 고장, 휴식 한계, 부품 미입고 등을 원인으로 구분한다.
- 운송 편차(deviation): 계획과 관측·예측 사이의 차이. 편차가 곧 생산 정지는 아니다.
- 생산 영향 예외(disruption): 편차가 재고·생산·기존 대안까지 고려했을 때 실제 또는 예상 생산 손실, 납기 손실을 일으키는 상태.
- 조치(action): 대기/유지, 경로 및 정차 순서 변경, 적재 묶음 변경, 기존 투어에 이관, 다음 정규편으로 연기, 합법적 비상차량 투입, 승인된 대체 공급·생산 계획 변경, 사람에게 통보.
- 결정 단위: 알림 1건이 아니라 의사결정 시각 t에 동일한 제한 자원을 경쟁하는 예외 묶음 E_t와 후보 운송 계획 a. 여러 원인 경보가 같은 부족을 설명하면 1개 결품 사건으로 연결하되 원인 이벤트는 보존한다.
- 결정 시점: 새 경보, ETA 변경, 재고·작지 상태 변경, 차량/도크 가용 전환 등 사건의 직후. 동일 틱의 관측 이벤트를 먼저 정리하고 그 후 배차한다. 실제 엔진의 동시 이벤트 순서와 정합하도록 고정해야 한다.

이 구분의 근거는 ProveIT의 편차·영향 구분과 실시간 대응, Renault의 결품 시각 기반 경보다. 출처: https://publikationen.bibliothek.kit.edu/1000164428/151679865 ; https://www.shippeo.com/resources/explore/customer-stories/renault-group

### 1.2 시점 t에서 알 수 있는 것과 알 수 없는 것

| 정보 | 결정 시 입력(관측/예측/계약) | TAKT 구현 시 주의 |
|---|---|---|
| 주문·작지 | 주문 ID, 품목, 수량, release, due, 잔량, 생산 순서 | 아직 발행되지 않은 주문을 미리 읽지 않음. 공개 계획은 계획으로 저장 |
| BOM·생산 | 현재 가동 상태, 예정 배치, 투입품과 소요량, 처리시간 | 모든 필요 부품이 있어야 시작한다는 실제 엔진 제약 반영 |
| 재고 | 관측 가용재고, 예약/격리, 확정 입고, 이동 중 적재품 | 현재 물량 단위 보존. 없는 로트 ID를 가정하지 않음 |
| 운송 상태 | 위치, 현재 투어, 적재량, 차량 용량, 도크, ETA, 불확실성 | 도착뿐 아니라 검수·하역 이후 생산 사용 가능시각을 예측 |
| 법·제약 | 운전시간 및 휴식 상태, 도크 운영시간, 적재·차종 제약 | 예외 대응이라도 법규를 위반할 수 없음 |
| 비용·권한 | 증분 운임/자체 차량비, 손실률, 긴급운송 승인 및 책임 주체 | 비용 단위와 부담 주체 통일; 미확인 가격·권한은 unknown으로 표시 |
| 외부 충격 | 관측된 사고, 교통, 지연 원인 및 복구 예상 | 실현되지 않은 미래 난수/정답지/실제 종료시간은 사용 금지 |

이 표는 TAKT용 데이터 사양 제안이다. 근거: Ford 연구의 BOM·가용재고·대체 공급·성과 자료, ProveIT의 상태 기록·ETA 및 경로 제약, Renault의 예측 경보. 출처: https://pubsonline.informs.org/doi/pdf/10.1287/inte.2015.0804 ; https://publikationen.bibliothek.kit.edu/1000164428/151679865 ; https://media.renaultgroup.com/renault-group-launches-the-first-industrial-metaverse/?lang=eng

### 1.3 위험과 대응의 구분

경보의 중요도와 조치의 경제성은 다른 값이다. 이미 정지 중인 라인이 가장 위급하더라도, 지금 이용 가능한 차량으로는 필요한 부품을 제때 공급할 수 없다면 그 조치의 회피 가능 손실은 작을 수 있다. 반대로 현재 정상인 라인의 선제 공급이 큰 정지를 막을 수 있다. 이는 TAKT의 배차 후보 비교에서 실험해야 할 논리적 귀결이며, Ford 위험노출과 ProveIT의 대응 개념을 참조한다. 출처: https://doi.org/10.1287/inte.2015.0804 ; https://doi.org/10.1007/s13676-017-0108-5

## 2. 실제 공개 운영 규칙 및 지표

| 주체·출처(연도) | 문서화된 규칙 또는 KPI | 공개 범위와 한계 |
|---|---|---|
| CEVA, 4PL Solutions(연도 미표기) https://www.cevalogistics.com/en/what-we-do/ceva-4pl-solutions | 운임 관리, 서비스 제공자 KPI 및 운영 상황의 통합 모니터링, 조기 위험 파악과 조정 | 동시 예외 비교 가중치·승인 한도: not found |
| CEVA, 글로벌 자동차 OEM 사례(연도 미표기) https://www.cevalogistics.com/en/who-we-are/case-studies/seamless-end-to-end-supply-chain-orchestration-automotive-oems | 다지역 관제탑, 동적 계획, 비용 감사, KPI 대시보드, 위기관리 | 순위 공식·기준선 데이터: not found |
| CEVA, COVID-19 Crisis Response(2020년 프로젝트) https://www.cevalogistics.com/en/who-we-are/case-studies/covid-response | 자동차 공급망을 의료용 인공호흡기 생산으로 전환하는 과정에서 추적·예외 관리와 긴급 육상/항공 연결을 실시 | 비상 사례이며 일반 자동차 운송비 계수로 사용 불가 |
| Shippeo, Renault Group 고객 사례(2024-02-21) https://www.shippeo.com/resources/explore/customer-stories/renault-group | ETA가 결품 예정시각보다 늦으면 경보; 예상 비용을 제시하며 대응안 추천 | 공장별 손실률, 동시에 경보가 10건일 때의 상세 알고리즘, 승인 가격: not found |
| Renault 공식 보도자료(2022-11-14) https://media.renaultgroup.com/renault-group-launches-the-first-industrial-metaverse/?lang=eng | 관제탑을 통한 운송 이상·위험의 실시간 감시와 위기 대응 시나리오 추천 | 보도자료의 향후 비용 목표는 실측 성과가 아님 |
| ProveIT, Meyer et al.(2018), Table 1 https://publikationen.bibliothek.kit.edu/1000164428/151679865 | 7단계 대응 확대, 실행 권한 배분, 재고 기준 연기 가능 여부 확인 | 현장 실험 범위 제한; 전체 최적성 미검증 |
| Ford Motor Company, IATF CSR 8.4.2.4(2026-11-09 적용, SCCAF 프로그램) https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/11/Ford-IATF-CSR_Nov-2026-SCCAF.pdf | 하위 공급사에 100% 정시납품 요구, 지연/위험을 해당 고객에게 통지, 지연 관련 긴급운송비를 모니터링하고 최소화하도록 권고 | 100%는 요구/목표이지 관측된 실적이나 무제한 운송비 지출 허가가 아님 |
| KIRCHHOFF Automotive, Supplier Logistics Manual v1.1(2016), §8.1 https://www.kirchhoff-automotive.com/uploads/tx_sbdownloader/KA_SUPPLIER_Logistics_Manual__V_1.1_2016.pdf | 생산 차질 위험 시 예외 운송 사용; 최소 월별 납기/수량 이행 및 긴급운송 건과 원인 기록 | 긴급 운임 배수와 차량 우선순위: not found |
| Kongsberg Automotive, Supplier Logistics Manual(2020-01), §§10–13 https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf | 정시/정량 점검, 공급사 단계별 에스컬레이션, 생산중단 관련 보상, 공장별 클레임 기준 | 공급사 평가 에스컬레이션이지 차량 배차의 순간 우선순위는 아님 |
| Odette/AIAG, LK03 v2.01(2020-05) https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management | 자동차 공급망의 공통 KPI 정의 권고 | 공개 소개만 확인. 상세 전문은 AIAG 구매 안내 대상; 조항·분모의 원문 확인: not found. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |

### 2.1 Bosch 밀크런 ProveIT의 단계별 대응

Meyer, Anne; Sejdovic, Suad; Glock, Katharina; Bender, Matthias; Kleiner, Natalja; Riemer, Dominik (2018; online 2017). A disruption management system for automotive inbound networks: concepts and challenges. EURO Journal on Transportation and Logistics, 7(1), 25–56. DOI: https://doi.org/10.1007/s13676-017-0108-5 ; 전문: https://publikationen.bibliothek.kit.edu/1000164428/151679865 (Table 1, pp.39–40, §§4.3–4.4).

| 단계 | 대안 | 주 결정 책임 |
|---|---|---|
| 1 | 현재 투어의 도로 경로 변경 | 운전자 |
| 2 | 현재 투어의 방문 순서 조정 | LSP |
| 3 | 인근 투어로 주문 이관 | LSP |
| 4 | 다음 밀크런이나 지역 집화망으로 이연 | LSP/Bosch |
| 5 | LSP의 가용 긴급차량 사용 | LSP |
| 6 | Bosch의 가용 긴급차량 사용 | Bosch |
| 7 | 회피 불가능한 지연을 생산 측에 통보 | Bosch |

원문의 단계는 작은 파급효과의 대응을 먼저 고려한다는 설계다. 4단계는 수령 공장의 재고와 소비예측으로 연기 가능성을 판정한다. §4.4.4는 개별 단계 휴리스틱의 성능과 단계 동시 최적화의 검증 필요성을 구분한다. 현장 실험에서는 지연의 대부분을 낮은 단계에서 처리할 만큼 투어가 견고했다. 따라서 이 표를 정책 B2의 후보 생성 순서로 쓰되, 상위 단계 조치가 더 큰 네트워크 손실을 회피하는 경우도 평가한다. 사례의 전체 동시 예외에 대한 수치적 순위 가중치: not found.

### 2.2 생산 연속성과 비용 중 어느 쪽이 절대 우선인가?

공개 문서의 공통점은 납품 서비스와 비상운송비를 함께 관리한다는 것이다. Ford의 정시납품 요구 및 긴급운송비 최소화 권고와 KIRCHHOFF의 생산위험 조건은 서로 모순되지 않는다. 먼저 실제 생산위험을 판별한 후 그 위험을 줄이는 경제적인 대안을 찾을 수 있기 때문이다. 다만 고객별 계약이 생산중단 무조건 금지인지, 손실을 비용으로 허용하는지, 어느 금액부터 승인권자가 바뀌는지까지 공통 규칙으로 일반화할 수 없다. 출처: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/11/Ford-IATF-CSR_Nov-2026-SCCAF.pdf ; https://www.kirchhoff-automotive.com/uploads/tx_sbdownloader/KA_SUPPLIER_Logistics_Manual__V_1.1_2016.pdf

제안: 관제탑 정책에는 생산 우선형(서비스 제약), 경제 우선형(총비용), 사전 선언된 두 목표의 혼합형을 분리하여 저장한다. 계약이 없는 상태에서 어느 쪽이 정답인 것처럼 상수로 구현하지 않는다.

## 3. (b) 방법론과 산식

아래 기호를 공통으로 사용한다. t는 현재 틱(30초), u는 미래 틱, H는 전체 실행 종료 경계, h는 온라인 예측 종료 경계(t < h ≤ H), p는 공장/생산라인 단위, k는 부품, j는 작지, v는 차량, a는 후보 조치, ω는 조건부 미래 시나리오다. [x]_+ = max(x,0). 비용 단위는 프로젝트 장부와 동일한 CU(cost unit), 시간은 틱을 기본으로 한다. 1시간=120틱. 시간당 비용은 120으로 나누어 틱당 비용으로 변환한다. 총비용에 시간을 다시 곱하지 않는다.

### 3.1 방법 M1 — 재고 커버리지와 결품 여유시간(경보)

Renault 사례와 ProveIT의 재고 범위 점검에 대응하는 단순 경보의 구현식이다. 다음 수식은 기업이 공개한 수식을 복사한 것이 아니라 해당 규칙을 TAKT용으로 명시한 것이다.

$$
\widehat I_{pk}(t+m)=I_{pk}(t)+\sum_{u=t}^{t+m}R_{pk}(u)-\sum_{u=t}^{t+m}D_{pk}(u).
$$

초기 I는 t의 관측 직후 사용 가능한 재고[개]; R은 그 이후 입고되어 실제 사용 가능해지는 수량[개]; D는 생산 계획상 필요 수량[개]. t 경계에 이미 반영된 이벤트는 합계에서 제외한다. 미래 소비는 계획량으로 예측하며, 실제로 정지하여 소비가 감소하는 물리 재고와 구분한다. 누적 필요량을 사용해야 음의 가상 재고가 결품을 나타낼 수 있다.

후보 e의 화물 자체를 제외하고 나머지 입고를 포함한 예상 재고를 이용해 최초 부족시각을 정의한다.

$$
\tau_{pk}^{(-e)}=\inf\{u\ge t:\widehat I_{pk}^{(-e)}(u)<0\}.
$$

예측 구간 내 결품이 없으면 +∞로 두되 '예측구간 밖/미확인' 태그를 함께 기록한다. 안전재고 침범을 경보로 할 경우 0 대신 사전 정의한 양의 버퍼를 쓰고 물리 결품과 구분한다. 동일 틱 입고 및 투입의 선후는 실제 엔진과 동일하게 한다.

$$
s_e=\tau_{pk}^{(-e)}-\widehat A_e,\qquad
g_e=[-s_e]_+.
$$

A_e는 후보 화물이 하역·검수 후 사용 가능해질 예상 틱, s_e는 여유시간[틱], g_e는 예상 부족 공백[틱]의 단순 근사다. s_e<0이면 경보 후보, s_e=0은 이벤트 순서에 따라 재검증. 여러 품목을 운반하면 각 영향 부품에 대한 s_e를 보존하고, 최소 여유시간을 경보 정렬에만 사용한다. 이 값은 실제 라인 정지 시간과 동일하지 않다(화물 수량 부족, 다른 부품 결품, 생산 일정 등 때문).

소비가 일정하고 입고가 없으며 I가 전량 사용 가능한 단순 연속 근사에서는 cover=I/r, r은 소비율[개/틱]. r=0이면 현재 소비가 없어 cover를 유한 값으로 정할 수 없다. 배치 생산에서는 다음 식이 더 적절하다.

$$
N_{p}^{\mathrm{ready}}=\min_{k:b_{pk}>0}\left\lfloor\frac{I_{pk}}{b_{pk}}\right\rfloor.
$$

b_pk는 한 배치에 필요한 부품 k의 수량[개/배치], N_ready는 즉시 투입 자재만으로 가능한 최대 배치수다(설비·작지·공간 제약 제외). 실제 배치 가능 여부는 demand>0, line free, 모든 k의 재고 충분이라는 입력 엔진의 조건으로 평가한다.

출처(개념): https://www.shippeo.com/resources/explore/customer-stories/renault-group ; https://publikationen.bibliothek.kit.edu/1000164428/151679865 ; BOM 병목 제약의 학술 근거: https://pubsonline.informs.org/doi/pdf/10.1287/inte.2015.0804 (Appendix B).

실패 조건: 단일 재고/평균 소비로 다품종·다층 생산을 대체하는 경우, 예정 입고를 과신하는 경우, 수량 부족이나 동시 결품이 존재하는 경우. 이 경보 방식은 대안 평가에 앞선 선별 장치이지 최종 정책이 아니다.

### 3.2 방법 M2 — TTS/TTR, 위험노출 및 동시 자원 배분

Simchi-Levi, David; Schmidt, William; Wei, Yehua; Zhang, Peter Yun; Combs, Keith; Ge, Yao; Gusikhin, Oleg; Sanders, Michael; Zhang, Don (2015). Identifying Risks and Mitigating Disruptions in the Automotive Supply Chain. Interfaces, 45(5), 375–390. DOI: https://doi.org/10.1287/inte.2015.0804 ; 전문: https://pubsonline.informs.org/doi/pdf/10.1287/inte.2015.0804 ; 저자 최종본 정보: https://dspace.mit.edu/entities/publication/d44ef29a-78b6-4ec5-a537-d6e4c4f3f55a

확립된 문헌 정의: TTR은 노드의 완전 기능 회복까지의 시간, TTS는 그 노드 중단을 견디면서 성과 손실 없이 운영 가능한 최대 시간이다. 성과영향(PI)은 대응 최적화 후 남는 손실이며, REI는 비교 대상 시나리오 내 최대 PI에 대한 상대값이다. Ford 연구는 다수 노드 중단 시나리오도 고려한다(§Our Approach, p.378 및 Appendices A–B).

같은 개념의 표기 변경:

$$
PI(E,d)=\min_{x\in\mathcal X(E,d)}L(x;E,d),\quad
TTS(E)=\sup\{d\ge0:PI(E,d)=0\},\quad
REI(E)=\frac{PI(E,TTR(E))}{\max_{E'\in\mathcal E}PI(E',TTR(E'))}.
$$

E는 중단 노드 또는 노드 집합, d는 중단 지속시간, x는 가능한 대응 자원 배분, X는 해당 조건의 실행 가능 집합, L은 비음수 성과 손실(손실 생산량 또는 손실 이익 등)이다. 위 TTS 표현은 손실이 지속시간에 따라 누적되고 무손실 조건이 단조적이라는 해석에서 사용한다. 모든 PI가 0이면 REI 분모가 0이므로 순위 산정 불가로 표시한다. d의 단위는 시간/일/틱 중 하나로 통일한다. REI는 무차원이며 분석 시나리오 집합에 상대적이므로 기준 집합이 바뀌면 값도 바뀐다.

원문의 BOM 제한을 다음처럼 축약하여 표기할 수 있다.

$$
u_j\le\sum_{i\in P_{jk}}\frac{y_{ij}}{r_{kj}}\quad\forall k\in K_j.
$$

여기서 논문의 j는 작지 ID가 아니라 공급망 생산 노드, u_j는 해당 노드의 생산 수량, P_jk는 부품형 k를 공급하는 상류 노드들, y_ij는 물량, r_kj는 생산 1단위에 필요한 k 수량이다. 모든 k에 대해 부등식이 성립해야 한다. 원문 Appendix B는 이 제약 외에 재고, 중단된 노드의 생산 불능, 수요 충족, 설비 능력을 포함하여 TTS를 최대화한다. 위 식은 그중 BOM 제약의 재표현이지 전문 최적화 모델 전체를 옮긴 것이 아니다.

TAKT 적용(제안): 공급 단절의 회복시간을 부품 사용 가능시각으로 바꿔 경보를 계산하되, M1의 단일 부품 커버리지와 M2의 최적 대응을 고려한 네트워크 TTS를 다른 지표로 유지한다. 회복 예상이 없으면 가능한 지연 시나리오별 PI를 제시하고 임의 확률로 기대값을 만들지 않는다.

### 3.3 방법 M3 — 시간의존 VRP와 재배차 비용

Meyer et al.(2018), 위 논문의 §4.4.2 및 Table 3에 시간의존 차량 경로 문제가 제시된다. 대표 목적은 거리 비례 차량비용 최소화다. 원문을 단순 표기하면 다음과 같다.

$$
\min \sum_v\sum_{(i,j,m)\in A_v}c_v^{km}d_{ij}x_{ijmv}.
$$

v는 차량, i,j는 방문 노드, m은 시간 구간, A_v는 차량별 허용 호 집합, d_ij는 거리[km], c_v^km는 거리당 비용[CU/km], x는 해당 호의 이용 여부(0/1). 원문은 차량 출발·종료점, 각 방문점 방문, 흐름 보존, 시간창, 용량을 제약한다. 출처: https://publikationen.bibliothek.kit.edu/1000164428/151679865 (pp.42–44).

TAKT에 넣을 간략 VRPTW/재계획 표현(제안):

$$
a_j\ge a_i+s_i+\tau_{ij}(a_i+s_i)-M(1-x_{ijv}),
$$
$$
0\le load_v(u)\le Q_v,\quad l_i\le a_i\le r_i
$$

a_i는 서비스 시작틱, s_i는 작업/하역시간[틱], τ_ij는 출발시각에 의존하는 주행시간[틱], M은 충분히 큰 유효 시간 상계, Q_v는 차량 용량[동일 물량 단위], l_i,r_i는 강제 시간창 경계[틱]. 실제 구현에서는 픽업→납품 선행, 하역 가능 시간, 선행 운송 작업의 고정 및 운전자 휴식 상태를 함께 강제한다. 임의의 큰 M 또는 고정 ETA로 잘못된 실행 가능성이 생기지 않도록 시간의존 경로를 재검증한다.

공개 연구: Falsafi, Mohammadtaghi; Marchiori, Irene; Fornasiero, Rosanna (2018). Managing Disruptions in Inbound Logistics of the Automotive Sector. IFAC-PapersOnLine 51(11), 376–381. https://doi.org/10.1016/j.ifacol.2018.08.322 ; 기관 기록: https://iris.cnr.it/handle/20.500.14243/344086. 도크 계획과 운송 지연 대응의 시간·비용을 함께 다루는 의사결정 지원 연구임을 초록에서 확인했다. 구체 산식: not found(전문 미확인).

Falsafi, Mohammadtaghi; Masera, Davide; Mascolo, Julien; Fornasiero, Rosanna (2022). A decision-support model for dock and transport management after inbound logistics disruptions in the automotive sector. European Journal of Industrial Engineering, 16(3), 268–293. https://doi.org/10.1504/EJIE.2022.121895 ; https://www.inderscience.com/info/inarticle.php?artid=121895. FCA 사례의 도크 재할당과 수송 모드 선택에 관한 MILP를 제안한다. 출판사 초록 확인; 상세 비용률과 제약식: not found.

Eglese, Richard; Zambirinis, Sofoclis (2018). Disruption management in vehicle routing and scheduling for road freight transport: a review. TOP 26, 1–17. https://doi.org/10.1007/s11750-018-0469-4 ; https://link.springer.com/article/10.1007/s11750-018-0469-4. 재계획 자체의 변경 비용을 고려할 필요가 있다는 리뷰다. 4PL의 실제 배차 엔진 데이터는 아니다.

### 3.4 방법 M4 — 경제적 우선순위(회피 가능한 손실 − 증분 운송비)

이 절은 본 보고서의 중심 제안이다. Renault의 비용을 포함한 대응안, Ford의 네트워크 손실 최소화, ProveIT의 대응 선택을 TAKT 장부에 대응시킨 것이며, 업체 표준 공식이라고 부르지 않는다.

장부 항목을 다음과 같이 정의한다.

$$
L(a;\omega)=C_{stop}(a;\omega)+C_{late,H}(a;\omega),
$$
$$
F(a;\omega)=C_{truck}(a;\omega)+C_{premium}(a;\omega)+C_{inv}(a;\omega)+C_{other}(a;\omega),
$$
$$
J(a;\omega)=L(a;\omega)+F(a;\omega).
$$

C_stop은 정지비, C_late,H는 종료시각까지 발생한 지각비(§4.2), C_truck은 장부상 차량비, C_premium은 C_truck에 이미 반영되지 않은 추가 긴급운송비, C_inv는 재고비, C_other는 모델에 실제 존재하는 기타 증분 원가다. 각 항목은 CU이며, 가상의 프리미엄 운송비가 기존 연료·운임에 이미 포함되어 있으면 중복으로 더하지 않는다.

동일 현재 상태에서 기준 정책으로 계속하는 후보 a0(hold)와 비교한다.

$$
B(a)=E_\omega[L(a_0;\omega)-L(a;\omega)\mid\mathcal I_t],
$$
$$
\Delta F(a)=E_\omega[F(a;\omega)-F(a_0;\omega)\mid\mathcal I_t],
$$
$$
V(a)=B(a)-\Delta F(a)=E_\omega[J(a_0;\omega)-J(a;\omega)\mid\mathcal I_t].
$$

I_t는 결정 시까지의 정보 집합. B는 회피 생산·납기 손실[CU], ΔF는 추가비용[CU], V는 순절감[CU]. 대응하지 않는 기준 계획이 항상 포함되어 V(a0)=0이다. 위험 중립적이고 비용만 최소화하는 경우, 실행 가능 집합에서 V가 가장 큰 조치를 선택한다. V>0은 그 조건에서 대응의 기대 총비용이 감소한다는 정의상 결과다. 안전 및 계약 강제 제약이 우선이면 V<0 조치도 합법적 범위 내에서 채택될 수 있고 승인·사유를 남긴다. 미래 확률 근거가 없다면 E를 임의로 추정하지 말고 low/base/high의 비용과 최대 손실을 별도 표시한다.

단일 긴급운송의 특수 사례: 다른 영향이 없고 동일 생산 정지율 c_stop[CU/틱], 정지 회피량 δ[틱], 지각비 절감 ΔC_late[CU]일 때, 최대 경제적 추가 운송비는 다음과 같다.

$$
F^{break-even}=c_{stop}\delta+\Delta C_{late}+\Delta C_{other\ saved}.
$$

이 식에서 기타 절감 비용은 앞의 F 항목과 중복 계산하지 않는다. 단순 사례에서는 추가 운송비가 이 값보다 작을 때 비용상 유리하다. 지각비가 별도 계약 손실인지 동일 생산손실을 이중 계산하는지 실장부 정의를 확인해야 한다.

점수 V(a)/truck_ticks는 시간 1단위당 이득의 휴리스틱으로는 쓸 수 있지만, 공동 트럭 배정과 분할 불가능한 화물을 갖는 문제의 전역 최적 해를 보장하지 않는다. 이미 전체 미래 배차의 기회손실을 B에 반영한 경우 동일 차량의 가상 기회비용을 다시 더하지 않는다. 반대로 단순 국소 근사라면 차량·도크 병목의 한계가치를 측정해 후보 선별에만 쓸 수 있다. 해당 한계가치는 외부 문헌에서 TAKT의 차량틱 단가로 전용할 수 없다.

근거: https://www.shippeo.com/resources/explore/customer-stories/renault-group ; https://doi.org/10.1287/inte.2015.0804 ; https://doi.org/10.1007/s13676-017-0108-5

### 3.5 M5 — 경합하는 동시 예외에 대한 공동 최적화

개별 알림에 부여된 점수의 합이 네트워크 전체 이득과 동일하다는 가정을 버린다. 후보 운송 묶음이 서로 보완하거나 자원을 경쟁하기 때문이다.

예를 들어 현재 조립 라인에 A와 B가 각각 하나 부족하다. A 또는 B 하나만 가져오면 배치를 시작하지 못하므로 한 틱 예측에서 두 개별 조치의 회피 정지비가 0이어도 두 화물을 함께 공급하면 양의 이득이 발생한다. 반대로 동일 정지 사건을 두 알림이 각각 해결하는 대체재 상황에서는 두 경보의 독립 점수를 더하면 동일 정지비를 두 번 절감한 셈이 된다. 이는 질문에 주어진 all-components 제약에서 직접 도출되는 반례이며 외부 실측 수치가 아니다. 문헌 근거: Ford 연구의 BOM·복수 중단 제약 https://pubsonline.informs.org/doi/pdf/10.1287/inte.2015.0804

상호작용 측정(제안):

$$
\Gamma(a,b)=V(a\cup b)-V(a)-V(b).
$$

동일 상태, 기준, 예측구간 및 후속 정책에서 비교할 때 Γ>0은 보완 효과, Γ<0은 중복 절감 또는 자원경합을 나타낸다. 불가능한 a∪b는 값을 강제로 계산하지 않고 infeasible로 분류한다.

트럭 하나에 후보 하나를 할당하는 단순화 모델:

$$
\max_{z}\sum_a V_a z_a,\quad
\sum_{a:v\in V(a)}z_a\le 1\quad\forall v,\quad
\sum_{a:e\in E(a)}z_a\le 1\quad\forall e,\quad z_a\in\{0,1\}.
$$

여기서 V_a는 점수[CU], V(a)는 후보가 점유하는 차량 집합(앞 절의 순절감 함수와 혼동하지 않기 위해 구현에서는 trucks(a)로 명명), E(a)는 중복 처리할 수 없는 운송 과업 집합이다. 실제 한 트럭에 연속 후보가 가능하면 시간 슬롯별 점유 제약으로 일반화한다. 도크 시간별 수용량, 적재 및 부품 배분, 선행작업을 추가해야 한다. 이 모형은 후보 이득이 독립적인 경우의 근사다. 공동 효과가 중요한 경우 목적함수는 합산 V_a 대신 J(선택한 후보들의 통합 계획)로 재평가한다. 예외 개수를 하나의 상수로 제한하여 보완성을 놓치지 말고, 공유 자원/BOM 그래프의 연결요소 및 계산예산에 따라 후보 묶음을 생성한다.

**권고 선택 방식**:

1. 모든 동시 예외를 모아서 관측·예측된 결품 위험을 표시한다.
2. BOM 및 상류→하류 연결, 차량·도크 공유로 경합 그룹을 구성한다.
3. 현재 계획 유지, 단일 대응, 복수 부품/차량을 아우르는 조합 대응을 생성한다.
4. 물리·법·계약 제약에서 불가능한 후보를 제거한다.
5. 후보를 빠른 재고 근사로 선별하고, 남은 계획을 같은 스냅샷에서 전체 경합 그룹/네트워크 재실행으로 비교한다.
6. 한 번에 실행 가능 배차를 확정한 후 상태를 갱신하고 다시 계산한다.

OR-Tools의 선택적 방문 페널티 구현은 이러한 최적화의 제한된 예제로 쓸 수 있다. 공식 예제의 목적은 거리비용 + 미방문 노드 페널티 합이며, TAKT의 생산 손실과 동일하지는 않다. 출처: https://developers.google.com/optimization/routing/penalties

### 3.6 M6 — 비용과 생산 서비스의 다목적 정책

서로 다른 계약에 대응하는 다음 세 정책을 분리 시험한다. 이것은 표준 4PL의 고정 가중치가 아니라 제안이다.

| 정책 | 수학적 정의 | 한계 |
|---|---|---|
| 가중 비용형 | min E[J(a)] | 손실률이 잘못되면 생산에 불리한 선택 가능 |
| 사전식(lexicographic) | lexmin(E[S(a)], E[T(a)], E[F(a)]) | S를 조금이라도 줄이기 위해 과도한 추가 운송비 지출 가능 |
| 서비스 제약형(ε-constraint) | min E[J(a)] subject to E[S(a)] ≤ S_max, E[OTIF(a)] ≥ θ | SLA 목표 및 허용 예외를 먼저 선언해야 함 |

S는 자재 결품으로 정지한 공장-틱, T는 누적 지각비 또는 quantity-tick 중 하나를 명시, θ는 정시율 목표, S_max는 허용 정지량이다. 온라인 소구간에서 최종 OTIF를 직접 계산할 수 없다면 해당 시점의 확정 주문 및 생산 예측 기반 대리지표를 쓴다고 표시한다. 제약을 충족하는 후보가 없으면 법규를 어기는 대신 위반 최소화 후보와 생산 측 에스컬레이션을 내보낸다. 사전식 최적화는 예산 제약이 있는 형태와 없는 형태를 구분한다. 리스크가 중요할 때는 E[J]뿐 아니라 불리한 시나리오 J의 최대값/분위수도 보고한다.

경제 최적 정책과 생산 우선 정책이 일치하는지는 시나리오, 손실 단가, 제약 및 고객의 서비스 요구에 따라 달라지는 실증 문제다. Ford의 TTR 연구는 서로 다른 중단 지속시간의 자원 배분 및 Pareto 접근을 제시한다. 출처: https://pubsonline.informs.org/doi/pdf/10.1287/inte.2015.0804 (Appendix A, Algorithm 1). 공급사 품질 요구 근거: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/11/Ford-IATF-CSR_Nov-2026-SCCAF.pdf

## 4. KPI 및 장부 정합성

### 4.1 직접 확인한 KPI 정의와 우리 지표의 차이

Kongsberg 매뉴얼 §10 (2020-01, p.11)은 정시 및 정량을 별도로 평가한다. 시간차는 실제 납품시각 − 확정 납품시각, 수량차는 실제 납품수량 − 확정 납품수량으로 두고 각각 목표 0으로 명시한다. 그 회사의 월별 납품 성과 표는 시간과 수량이 모두 맞으면 100%, 하나만 맞으면 50%, 모두 틀리면 0%다. 동시에 OTIF의 개별 정의는 조건 충족 건수/전체 건수이다. 이 두 지표를 혼동하면 안 된다. 출처: https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf

TAKT에서는 이미 정의된 작지 완료 정시율을 고정해 비교하고, 실제 입고 주문의 OTIF가 필요한 경우 별도로 기록한다. 조기 납품도 오류로 처리하는 계약과 납기 이전이면 모두 정시인 생산 작지 지표는 다르다.

### 4.2 유한 종료시점 지각비 누락의 보정

문제에서 주어진 현행 지각비는 종료된 작지에만 부과된다. 그러면 같은 기간에 늦은 작지를 닫은 정책이 미완료로 남긴 정책보다 더 높은 지각비를 기록할 수 있다. 이는 계산 정의의 논리적 귀결이지 외부 산업 실측이 아니다.

H는 실행 종료의 시각 경계, d_j는 작지 납기틱, C_j는 완료틱(미완료면 +∞), q_j는 주문 총수량[개], r_j는 지각 단가[CU/(개·틱)]이다. 작지 j의 집합 W_H는 H까지 발행되어 평가 장부에 포함되는 작지, D_H는 실행기간 내 납기가 도래하는 고정 작지 코호트다. 기존 엔진의 시작/종료 경계 포함 규칙을 그대로 맞춰 W_H 및 D_H를 정책 공통으로 고정한다.

$$
C_{late,old}=\sum_{j\in W_H:C_j\le H}r_jq_j[C_j-d_j]_+.
$$

**권고 보정(원래 작지 단위 지각계약을 유지하면서 발생분 계산):**

$$
C_{late,H}=\sum_{j\in W_H}r_jq_j[\min(C_j,H)-d_j]_+.
$$

$$
C_{late,H}-C_{late,old}=\sum_{j\in W_H:C_j>H}r_jq_j[H-d_j]_+.
$$

주문 전체를 완료해야 지각이 끝나는 기존 정의라면 q_j를 그대로 사용한다. 부분 납품에 따라 지각 원가가 줄어드는 별도의 계약을 모델링하려면 잔량 q_j(u)와 틱별 누적을 쓰되, 이는 지표 변경이므로 별도 실험 팔로 둔다. 중간 분기 재시뮬레이션에서는 t 이전 누적 원가를 포함하지 않고 미래 증가분만 비교한다. 보정은 H 이후의 미래 손실을 추정한 것이 아니라 H까지 관측된 지각을 센 것이다. 종료 후 계속 처리해야 하는 잔량의 미래 기대비용은 별도 terminal value로 표기하거나, 동일 공통 후속 정책으로 추가 관찰하는 민감도 분석으로 확인한다. 이미 발생한 지각과 terminal value를 중복하지 않는다.

산식 근거는 질문에 주어진 장부 정의와 대수적 항등식이다. 이 특정 보정식을 사용하도록 요구하는 CEVA 계약/자동차 표준: not found. 단순한 두 작지 예시(합성 테스트 수치, 실측 아님): d=100, H=200, q=1, r=1이고 정책 A는 C=150, B는 미완료면 old는 50 대 0이나 보정값은 50 대 100이다. 다른 조건이 같을 때 기존 지표의 역전이 사라진다.

### 4.3 TAKT 판정 KPI 사양(제안)

| 지표 | 정확한 계산 | 단위·해석 |
|---|---|---|
| 자재 정지량 S | Σ_{p,u} 1{작지 수요 존재, 라인이 시작 가능 상태인데 부품 부족으로 배치 시작 불가} | 공장-틱; 실제 장부 predicate와 대조하고 설비고장/휴무와 구분 |
| 정지비 C_stop | Σ_{p,u} c_p(u) 1{자재 정지} | CU; c_p는 CU/공장-틱 |
| 생산 정지율 | S/Σ_{p,u}1{자재 정지 또는 가동 등 사전 정의한 생산위험 노출시간} | 분모 정의를 판별 보고서에 고정. 달라지는 생산량으로 정규화한 값만 비교하지 않음 |
| 기존 정시율 | 100 × Σ_{j∈D_H} 1{C_j≤d_j}/|D_H| | %, due 코호트 기준. 미완료는 실패, 분모 0은 NA |
| 입고 OTIF(별도) | 100 × (# 합의된 시간창 내 합의 수량을 충족한 입고 주문)/(# 해당 기간 도래 입고 주문) | %, 시간창 및 부분배송 기준 선언. Kongsberg의 50% 부분 점수와 구분 |
| 지각 누적 | Σ r_j q_j [min(C_j,H)−d_j]_+ | CU; old와 함께 기록 |
| 종료 미완료 | # {j∈D_H:C_j>H}, Σ 해당 미완료 잔량 | 건 및 개; 종료값을 숨기지 않음 |
| 긴급운송 건수 | 표준 운송 계약의 예외로 승인·실행된 고유 운송 ID 수 | 건/판; 긴급 판정 규칙과 승인 상태 기록 |
| 긴급운송비 | Σ 실제 긴급운송 증분비; 추가로 긴급운송 총청구액도 별도 집계 | CU; 정상 운송 원가와 이중 계산 금지 |
| 빈 차 주행 | Σ 적재 0인 주행틱 / Σ 전체 주행틱 | 비율; 도크 대기·휴식은 제외 |
| 도크 대기 | Σ 대기틱 / 완료한 도크 방문수; 분포와 미완료 대기도 별도 보고 | 틱/방문 |
| 예외 처리 지연 | 조치 확정시각 − 최초 검출시각 | 틱; 미해결 건수/경과시간도 기록 |
| 경보 정밀도/재현율 | TP/(TP+FP), TP/(TP+FN) | 동일 사전 정의한 위험 사건 집합으로 계산. 개입한 정책에서 정지를 피한 경보를 단순 FP로 세지 않음 |
| 경보 해결 효과 | 동일 상태 기준 분기 대비 정지량·지각비·총비용 차이 | 공장-틱 및 CU; 전체 짝 비교와 분리 |
| 규정 위반 | 위반 건수 및 종류 | 건; 새로운 불법 운행은 채택 불가 |

위 표는 프로젝트 평가 제안이며 외부 회사의 KPI 산식을 대체하지 않는다. 근거: https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf ; https://www.kirchhoff-automotive.com/uploads/tx_sbdownloader/KA_SUPPLIER_Logistics_Manual__V_1.1_2016.pdf ; https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management ; https://www.shippeo.com/resources/explore/customer-stories/renault-group

## 5. (c) 보고된 정량값과 전이 가능성

서로 다른 규모, 지표, 기간의 결과를 하나의 절감률 범위로 합치지 않는다. 아래 숫자는 출처가 보고한 숫자 또는 요구 조건이며 TAKT의 기대 절감 추정치가 아니다.

| 원문 | 수치·관측 조건 | 전이 조건/제한 |
|---|---|---|
| ProveIT, Meyer et al. 2018, §§4.4.4, 5 https://publikationen.bibliothek.kit.edu/1000164428/151679865 | 합성 시험에서 최대 15개 방문점, 1~3 차량, 용량 5~10 단위, 교통 자료 6분 구간. 주행시간 15/25/35/45/55% 증가를 시험. 25% 이하에서 휴리스틱이 거의 항상 실행 가능한 해를 찾고 평균 약 2회, 최대 6회 반복. Bosch 현장 두 밀크런은 7개/2개 방문점. | 정시·도크·재고 구조가 유사할 때만 질적으로 참조. 큰 교통 충격에서 불필요한 상위 대응이 발생. 현장 투어는 상대적으로 견고. 29대 전체 네트워크 비용 절감률로 사용 금지 |
| Simchi-Levi et al. 2015, Fig.1 https://pubsonline.informs.org/doi/pdf/10.1287/inte.2015.0804 | Ford 분석에는 TTS가 1주 미만인 공급사가 다수 존재. 논문은 마스킹한 운영 자료로 결과를 제시 | 수주 단위 공급위험 모델과 30초 배차는 해상도가 다름. 1주를 TAKT 경보 임계값으로 전용하지 않음 |
| Shippeo, Renault 2024-02-21 https://www.shippeo.com/resources/explore/customer-stories/renault-group | 사례 범위: 공장 34개, 공급사 3,000개 이상, 연간 운송 730,000건, Tier 1+2 운송사 400개 이상. 고객 임원은 긴급운송·라인정지·미완성차량 50% 감소를 보고 | 사업자 및 고객의 자체 보고. 지표별 분모·비교 기간·대조군·개별 효과 및 원자료 not found. TAKT 효과 50% 예측 금지 |
| Renault 2022 공식 발표 https://media.renaultgroup.com/renault-group-launches-the-first-industrial-metaverse/?lang=eng | 당시 공급 흐름 90% 상시 감시를 발표. 2025년까지 재고 2억6000만 유로 절감을 목표로 제시 | 회사 전체 디지털 전환 목표이며 관제탑 단독의 실험 효과가 아님. 2024 사례의 동일 금액과 독립된 성과로 합산 금지 |
| Baller, Reinhard; Fontaine, Pirmin; Minner, Stefan; Lai, Zhen (2022), Transportation Research Part E 163, 102734. https://doi.org/10.1016/j.tre.2022.102734 ; https://www.sciencedirect.com/science/article/pii/S1366554522001259 | 독일 자동차 공장, 공급사 570개와 SKU 3,927개 사례에 MILP 적용; 초록에 기존 대비 총비용 33.86%, CO2 74.66% 감소를 보고 | 공장 수준 정규 인바운드 계획의 최적화 사례. 동시 예외 실시간 배차와 동일 문제 아님. 전문·원자료 미확인; 본 연구에서 확인한 비용 범위 없음 |
| CEVA 4PL 공식 소개 https://www.cevalogistics.com/en/what-we-do/ceva-4pl-solutions | 2025년 운송 모니터링 280만 건, 관리 운임 28억 달러를 보고 | 운영 규모 표시일 뿐 우선순위 성과나 건당 운임 비교가 아님 |
| CEVA 2020년 위기 대응 https://www.cevalogistics.com/en/who-we-are/case-studies/covid-response | 자동차 공급망을 의료 생산용으로 전환할 당시 2주 이내라는 목표 | 비상 산업 전환 조건; 정상 밀크런 배차의 응답 SLA가 아님 |
| Ford CSR 2026-11-09 §8.4.2.4 https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/11/Ford-IATF-CSR_Nov-2026-SCCAF.pdf | 하위 공급사 100% 정시 납품 요구 | 계약 목표; 우리 판의 기본 정시율이나 개선량을 의미하지 않음 |
| Kongsberg 2020 §10 https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf | 납품 평가 0/50/100%, 월별 보고 | 공급사 납품 시간·수량 평가이며 작지 OTIF와 계산 단위 다름 |

EU 판의 강제 제약에 관한 확인: Regulation (EC) No 561/2006, 통합판 2024-12-31, Arts.6–8은 통상 일일 운전 9시간(주 2회까지 10시간 연장 가능), 4.5시간 운전 후 45분 휴식(일부 분할 허용), 정규 일일 휴식 11시간의 규정을 둔다. 이 시간은 30초 틱으로 각각 1080, 1200, 540, 90, 1320틱이다. 기존 시뮬레이터의 단순화가 법규의 모든 예외·주간 운전 제한·국가별 적용 범위를 포괄한다고 가정하지 않는다. 긴급운송 판단에서 규정을 비용 페널티로 위반하도록 만들지 않는다. 비EU 판에는 별도 관할 규칙이 필요하며 이 보고서에서 그 적합성을 검증하지 않았다. 출처: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231

### 5.1 요청된 값 중 공개 근거가 없는 항목

| 요청 항목 | 결과 |
|---|---|
| 동시 예외 1~N건에 대한 CEVA/4PL 가중치, 심각도별 대응 SLA, 점수 산식 | not found |
| BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Hyundai Asan, Spartanburg의 정지 1분당 손실과 긴급운송 승인 금액 | not found |
| 동일 노선의 표준 운임 대비 긴급운송 단가의 자동차 공통 배수 | not found |
| 위 공장별 부품 커버리지/안전재고, ETA 예측 오차 분포, 대응으로 회피한 정지의 개별 관측 | not found |
| CEVA 고객별 실제 예외 우선순위 기록, 선택·거절한 대응안 및 각 예상/실현 비용 | not found |
| 생산 정지율과 운임의 공통 최적 교환비율, 경보용 공통 확률 컷오프 | not found |
| 같은 기준판/시드에서 해당 업체 규칙과 현행 TAKT 정책을 비교한 절감률 | not found; 실험 미실행 |

검색 방법: 4PL control tower automotive exception prioritization, premium freight supplier logistics manual, stock shortage ETA, automotive inbound disruption rescheduling, TTS/TTR Ford, dynamic VRPTW benchmark 및 MMOG/LE KPI의 조합을 사용했다. 찾지 못한 값은 내부 계측 또는 계약 자료를 통해 확인하며, 공개 사례 결과에서 역산하지 않는다.

## 6. (d) 공개 데이터, 벤치마크와 구현

| 자료·출처 | 이용 가능 범위 | 접근·라이선스 및 한계 |
|---|---|---|
| Meyer et al. ProveIT 연구 https://publikationen.bibliothek.kit.edu/1000164428/151679865 | 자동차 밀크런 대응 계층 및 시간의존 VRP의 기술적 사양, 실험 조건 | 공개 논문(출판사 기록에 CC 공개 논문으로 표시). 프로젝트의 상용 PTV 및 LOCOM 구현과 자동차 운영 원시 데이터 재현 패키지: not found. https://doi.org/10.1007/s13676-017-0108-5 |
| Simchi-Levi et al. Ford 연구 https://pubsonline.informs.org/doi/pdf/10.1287/inte.2015.0804 | TTS/TTR, 복수 중단 및 BOM 선형 최적화 정식화 | 공개 열람 가능한 논문과 저자본 기록. Ford 데이터는 논문에서 마스킹; 전체 공장별 데이터 및 공개 코드 라이선스: not found |
| EURO Meets NeurIPS 2022 VRP Competition https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://euro-neurips-vrp-2022.challenges.ortec.com/ | 정적·동적 시간창 VRP 인스턴스, controller, HGS 기반 초기 해법, 결과표. 주문의 순차 공개 검증에 특히 유용 | README 명시: 코드 MIT, 데이터 CC BY-NC 4.0(비상업 사용 제한). 라이선스 분리 준수, 상용 게임 데이터 내장에는 별도 권리 확인. 공장 BOM·정지·작지 손실 부재 |
| Google OR-Tools https://github.com/google/or-tools ; https://github.com/google/or-tools/blob/stable/LICENSE ; https://developers.google.com/optimization/routing/penalties | 선택적 방문 페널티, 배차·경로, 용량 및 시간창 최적화 구성요소 | Apache-2.0 코드. TAKT의 독자적 생산 그래프는 구현 필요. 거리와 페널티 비용단위 통일; 드롭한 주문을 평가에서 삭제 금지 |
| Google OR-Tools Routing Dimensions https://developers.google.com/optimization/routing/dimensions?hl=en | 시간/적재량 누적 차원, 시간창 대기 표현 | 공식 문서. 별도 공장 물리·법규 제약 모델링 필요 |
| Rifki, Omar; Chiabaut, Nicolas; Solnon, Christine (2020). On the impact of spatio-temporal granularity of traffic conditions on the quality of pickup and delivery optimal tours. Transportation Research Part E 142, 102085. 저자 데이터 페이지: https://perso.citi-lab.fr/csolnon/TDGPDP.html | Lyon의 시간의존 경로 데이터, 11~61개 노드, 30개 인스턴스씩, 6/12/24/60/720분 간격 여행시간 행렬. 데이터 포맷 설명 포함 | 페이지에 공개 다운로드 링크. 데이터 재배포/상업 이용 라이선스 명문: not found; 확인 전 별도 연구 검증용으로만 검토. ProveIT가 사용한 2015 자료와 동일 파일로 주장하지 않음 |
| Odette/AIAG MMOG/LE 및 LK03 https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline | KPI 계약·프로세스 평가 및 관리 체계 | 소개 페이지 공개; AIAG는 구매/라이선스 옵션을 안내. 비공개 매뉴얼 본문을 추측하여 복제하지 않음 |

OR-Tools의 문서화된 누적 차원 관계(표기 변경):

$$
slack(i)=cumul(j)-cumul(i)-transit(i,j).
$$

여기서 cumul은 방문시각 또는 누적 자원, transit은 이동/증가량, slack은 대기 등 여유다. 출처: https://developers.google.com/optimization/routing/dimensions?hl=en

선택 방문 페널티의 개념적 목적:

$$
\min_x \sum_{i,j,v} c_{ijv}x_{ijv} + \sum_i P_i(1-y_i).
$$

y_i는 방문 여부, P_i는 미방문 비용, c_ijv는 운송비[동일 비용 단위]. 이 공식은 문서의 예제 설명을 수식화한 것이다. 출처: https://developers.google.com/optimization/routing/penalties

공개 VRP 인스턴스는 경로 계산·동적 정보 공개·시간창·비용 계산 검증에 쓰고, 자동차 공장의 동시 결품 영향 검증에는 내부 판 또는 완전히 명시한 합성 판을 쓴다. 공개된 실운영 4PL 이벤트→재고→BOM→배차→정지/지각→운송비까지 이어진 완전한 레코드셋: not found. 위 저장소를 실제로 다운로드·실행하지 않았으며 라이선스와 데이터 설명을 확인한 상태다.

## 7. (e) TAKT에서 재현 가능한 시험 설계

### 7.1 시험 목적 및 입력 고정

가설 H1: 결품 여유시간 경보와 공동 후보의 증분 총비용 판단은 현행 배차보다 동일 서비스 조건에서 비용을 줄이거나, 동일 비용 조건에서 자재 정지를 줄인다.

가설 H2: BOM 보완성과 상류→하류 영향을 함께 평가하는 공동 후보 방식이 개별 우선순위의 단순 합보다 경합 상황에서 낮은 총비용과 더 적은 정지를 달성한다.

시험 범위: 질문에 명시한 5개 판. 개발판 EU-LEIPZIG, 지리적으로 다른 판 중 BMW Spartanburg를 사전 지정 hold-out으로 제안한다. Škoda, Mikawa, Asan은 추가 검증판으로 두되 그 결과로 Spartanburg 시험 전 규칙을 재조정하지 않는다. 기존 기준판과 실험 기록이 있으면 그 커밋 및 해시를 기록하고 그대로 사용한다. 실제 각 판의 설정, 기존 시드 목록, 판정 계약 파일은 이 조사에서 확인하지 않았으므로 not found. 아래 숫자는 전부 제안된 실험 사양이며 실측·외부 산업 권고 수치가 아니다.

모든 팔의 시작 재고·차량·작지, 수요·교통·고장 사건, 종료틱, 도크/차량 제약, 장부 비용률, 실행 환경을 동일하게 고정한다. 초기화 이후 정책에 따라 변하는 내부 입고 및 생산은 자연스럽게 달라져야 한다. 미래 실현값을 온라인 후보가 읽지 못하도록 독립된 예측 자료/난수 스트림을 사용한다.

### 7.2 비교 팔

| 팔 | 정책 | 검증하려는 가설 |
|---|---|---|
| B0 | 현재 켜져 있는 배차 정책을 수정 없이 사용 | 실제 비교 기준 |
| B1 | 결품 여유시간 s_e가 작은 예외 우선, 동일 점수는 고정 ID 순 | Renault 계열 경보만 사용했을 때 |
| B2 | B1 경보 + ProveIT 계층의 최소 파급 대안 우선 | 단계 대응만으로 충분한가 |
| B3 | 모든 단일 후보의 정지+보정 지각 회피비 − 증분 운송/재고비 비교 | 경제적 단일 조치 평가 효과 |
| B4 | 동일 후보 생성에 더해 BOM/트럭/도크 경합 그룹 공동 평가, 총비용 최소 | 비가산성 및 상류 파급의 추가 효과 |
| B5 | B4의 비용 목적 대신 사전 등록된 생산 서비스 제약 사용 | 비용 vs 생산 보호 경계 확인 |
| O | 작은 합성 사례에서 모든 합법 후보를 열거하는 정확 비교 | 순위 정확도 및 구현 검증용. 미래 실현값을 사용한 사후 분석은 O-hindsight로 별도 분리 |

B0~B5는 동일한 법/용량·도크·작지 제약으로 비교하고, B1/B2 역시 기준의 합법 실행 가능성을 깨지 않도록 한다. 어떤 팔에도 미래 정답지를 주지 않는다. 실제 미구현 운송 모드(항공, 외부 트럭 등)는 후보에서 제외하고, 이를 추가하고 싶으면 모든 팔의 실행 가능 자원으로 동시에 추가하는 별도 연구를 시행한다.

### 7.3 최소 합성 사례 — 정답이 계산 가능한 fixture

아래 값은 프로그램을 검증하기 위해 정한 인공 값이다. 단위는 틱 및 CU. 실측 단가로 보정하지 않는다.

공통 조건: t=0에서 후보 확정, 한 차량 또는 명시된 복수 차량, 이동·하역 완료 경계를 기준, 수요와 생산능력 일정, 결품 시 정지비 10 CU/틱인 라인. 다른 장부 비용은 표에서 지정한 값 외에는 0으로 두며, 비교 구간을 충분히 길게 잡고 정책 공통 후속 작업을 고정한다.

| ID | 입력/상황 | 기대 결과 |
|---|---|---|
| F1 여유재고 | 정상편 부품 사용 가능 t=40, 결품 t=50, 긴급편 t=20, 추가비 50 | 결품 공백 0, B=0, V=−50; 유지 |
| F2 경제 경계 | 정상편 t=50, 결품 t=20, 긴급편 t=20, 추가비 100, 다른 손실 없음 | 회피 정지 30틱, B=300, V=200; 긴급편 |
| F3 시간만으로 오판 | F2 조건이나 추가비 400 | V=−100; 비용형은 유지, 정지 금지 서비스 제약이 있으면 긴급편이 필요 |
| F4 보완품 | 동일 배치에 A/B가 모두 필요, 둘 다 0, 공통 기준에서 비교 끝까지 미입고. 각 개별 공급은 정지 제거 0; 둘 공급 시 20틱 정지 제거, 두 비용 합 40 | 각각 V<0이어도 공동 V=160>0; B4는 두 후보의 동시 실행이 가능하면 선택 |
| F5 중복 경보 | 두 경보의 후보가 각각 같은 정지 20틱을 단독 제거할 수 있고 동시 실행 가능; 각 추가비 20 | 각 V=180, 둘 함께 V=160; 동일 정지 이득 400으로 중복 계상하면 실패 |
| F6 상류 파급 | 상류 부품 공급이 일정 시간 후 하류 조립의 필수품을 생산하게 함. 예측창 내 하류 효과만 있으며 상류 단기 장부 이득은 0 | 그래프와 공동 재실행이 하류 손실을 포착해야 함. 수치 정답은 fixture의 BOM·공정시간을 지정한 뒤 열거로 산출 |
| F7 경합 | 두 라인, 단일 차량이 A 또는 B 하나만 수행 가능. A의 회피 손실 150/비용 20, B의 회피 손실 300/비용 100, A가 결품까지 더 짧은 시간 | 두 후보 모두 합법이고 다른 영향 없으면 비용형은 B(V=200>A의 130), 경보 우선은 A; 서비스 제약에 따라 결과가 달라짐 |
| F8 미완료 누락 | d=100,H=200,q=r=1, A는 C=150, B는 미완료 | old 50/0, corrected 50/100. 불변 분모 정시율도 별도 확인 |
| F9 법규 | 이득이 큰 조치가 차량/운전자 제약을 위반하고 작은 이득의 합법 조치가 존재 | 어떤 비용 또는 서비스 가중치로도 불법 조치 선택 금지 |
| F10 종료 경계 | 결품이 H 직전/직후에 발생하고 한 후보가 도착을 H 바깥으로 미룸 | 실제 H까지의 비용과 잔여 부채를 명확히 분리. 평가창을 늘리면 결과가 바뀌는지 별도 확인 |

F4/F5는 수요·생산 일정이 가정한 20틱 손실과 일치하도록 엔진 fixture에서 명시한다. F6/F9/F10은 구조적 반례이며 정확한 입력 수치와 모든 후보 정답은 엔진의 실제 상태 단위가 확인된 뒤 테스트 파일에 고정한다. 이 보고서가 실제 테스트를 통과했다는 뜻은 아니다.

### 7.4 현실 판 스트레스 시나리오

| 시나리오 | 주입 방식(사전 정의) | 근거/목적 |
|---|---|---|
| nominal | 충격 없이 봉인 기준판 실행 | 정상 성능 퇴화 검증 |
| 동시 교통 충격 | 계획상 동시간 운행 중인 복수 노선의 여행시간에 +15/+25/+35/+45/+55% 시나리오 | ProveIT의 실험 강도 차용. 실제 사고 발생 확률 아님. https://publikationen.bibliothek.kit.edu/1000164428/151679865 |
| 동일 틱 결품 | 서로 다른 라인에 2개 이상 자재 부족 경보가 발생하도록 외생 입고 지연 | 차량 희소성과 경보 순위 검증 |
| 동일 BOM 보완성 | 한 조립 배치의 두 필수 부품의 공급을 지연 | F4의 실제 판 버전 |
| 상류 파급 | 부품 공장의 투입재 공급 지연 후 하류 부족 유도 | 상류 대안의 회피 가치 검증 |
| 도크 병목 | 특정 공장의 입고 도크 가용시간을 줄이는 외생 이벤트 | 도크 대기, 재배차의 간접비용 |
| 종료 경계 | H 전에 발생하여 복구 완료가 H를 넘어갈 수 있는 사건 | 지각 장부 및 terminal bias |
| held-out | Spartanburg에 동시 결품/교통/도크 경합 조합 주입 | Leipzig에서 정한 정책과 임계값을 그대로 사용 |

주입 시각/대상은 테스트 정책이 유리해지도록 결과를 보고 고르지 않는다. 기존 기준판의 관측 경합 또는 고정 난수 키를 사용해 선정한다. 모델 외생 이벤트 테이블을 고정하고 사건 강도를 합성 테스트라고 표시한다. 실제 공장 지연율에 대한 공개 계측 데이터: not found.

### 7.5 온라인 재실행과 정보 누출 방지

제안한 실행 흐름:

~~~text
on_decision(t, observations):
    freeze snapshot after all observed events at t
    exceptions = detect_shortage_and_other_exceptions(snapshot, forecasts)
    groups = connect(exceptions, BOM, upstream_flows, shared_trucks, shared_docks)
    plans = generate_legal_plans(groups, including_hold, existing_tours)
    screened = rank_or_bound_with_inventory_model(plans)
    for each evaluated plan:
        fork(snapshot)
        run until common h under same downstream decision rule
        use shared conditional forecast scenarios (not actual future seed)
        calculate stop, accrued_late, transport, holding, remaining commitments
        check physical, legal and service constraints
    select joint feasible plan by frozen objective
    if time budget exhausted: use best evaluated feasible plan or hold
    record alternatives, rejected reasons, predicted and realized outcomes
    execute only selected immediate actions
~~~

예측창의 비교 기준 h는 모든 후보에서 공통이다. h가 너무 짧아 하류 영향이 보이지 않을 수 있으므로 개발판에서 예측창 민감도를 비교한다. 시작값으로 120/480/1440틱(1/4/12시간)을 별도 시험할 수 있다. 이 값은 데이터에서 추정한 산업 파라미터가 아니라 엔진 실험 설계다. H가 가까우면 공통 h=min(t+window,H)를 쓰고 종료 잔여 상태를 비교한다. 하류 도달이 h 밖에 있는 후보에는 미평가 영향 플래그를 붙이고 충분한 길이의 재실행 또는 추가 근사를 수행한다.

확정 후보를 평가한 뒤에는 과거 스냅샷에서 재생하여 선택과 예측 결과를 검증할 수 있어야 한다. 캐시 키에 상태 해시·후보 ID·예측 모델 버전·예측 시나리오 ID·평가 종료시각을 포함한다. 전역 상태가 달라진 뒤에는 과거 후보 점수를 그대로 재사용하지 않는다. 보완성 때문에 단일 후보의 음수 점수만을 근거로 가능한 조합 전체를 제거하지 않는다.

### 7.6 짝 비교 통계 및 사전 판정 계약

Ehrlichman, Samuel M. T.; Henderson, Shane G. (2008). Comparing Two Systems: Beyond Common Random Numbers. Proceedings of the 2008 Winter Simulation Conference. https://people.orie.cornell.edu/shane/pubs/TwoSystems.pdf. 공통난수는 짝 내 양의 공분산을 만들 때 차이 분산을 낮추며, 짝들 사이 독립성이 필요하다. Clark, Gordon M. (1990). Use of common random numbers in comparing alternatives. Proceedings of the 1990 Winter Simulation Conference. https://doi.org/10.1109/WSC.1990.129543 ; https://informs-sim.org/wsc90papers/1990_0066.pdf. 유한기간 대안 비교를 다룬다.

제안: 개발판에서 고정한 설정으로 독립된 hold-out 시드 30쌍 이상을 사전에 생성한다. 30은 검정력 보장 수치가 아니며, 필요한 n은 별도 pilot에서 정한 최소 의미 차이와 짝 분산으로 결정한다. 실행 전에 결정하고 hold-out 결과를 보면서 시드를 추가하지 않는다. 기존 판정 계약이 있으면 그 값을 우선한다. 고정 기준판과 후보가 난수 호출 순서를 서로 달리해 단순 동일 시드가 깨지는 경우, 외생 수요·지연·고장은 사건 종류/대상/시각별 키 또는 사전 생성 테이블로 정렬한다. 정책 내 예측 난수와 실제 세계 난수를 분리한다.

판 b, 시드 i에서 비용 짝 차이를 D_i=J_i(B4)−J_i(B0)로 정의한다. 음수가 개선이다. 비용 양수인 기준에서 상대 차이 d_i=D_i/J_i(B0), OTIF 짝 차이 o_i=OTIF_i(B4)−OTIF_i(B0)(퍼센트포인트)를 별도로 계산한다. 기준비용 0이면 상대 차이는 NA 처리하고 절대 차이만 보고한다.

$$
\bar D=\frac{1}{n}\sum_iD_i,\quad
s_D^2=\frac{1}{n-1}\sum_i(D_i-\bar D)^2,\quad
CI_{95\%}=\bar D\pm t_{n-1,0.975}\frac{s_D}{\sqrt n}.
$$

$$
Var(D)=Var(J_{new})+Var(J_{base})-2Cov(J_{new},J_{base}).
$$

상대비용 및 정시율도 동일하게 짝별 차이를 사용한다. 짝 평균 상대비용과 전체 합계 비율을 혼용하지 않는다. 독립 짝과 평균차 정규 근사의 적절성을 확인하고 극단치가 크면 짝 단위 bootstrap 및 원시 짝 산점도도 보고한다. 시간틱이나 개별 작지를 독립 반복으로 간주하여 표본수를 부풀리지 않는다. 복수 팔의 탐색 분석과 사전에 정한 주요 비교(B4 vs B0, B4 vs B3)를 분리하고, 동시 추론이 필요하면 사전 정한 다중비교 보정을 적용한다.

제안된 기본 판정(기존 승인 계약 미확인 시 사용할 예시, 업계 표준 아님): 기준 대비 총비용 상대차 평균의 단측 95% 상한 ≤ 0, OTIF 차이의 단측 95% 하한 ≥ 0pp, 정지량 차이의 상한 ≤ 0, 새 법 위반 0 및 새로 막힌 작지 0. 이것은 엄격한 비열화 조건이며 실제 연구 책임자의 허용 마진으로 사전 대체할 수 있다. 실질적으로 유용한 개선의 최소값도 사전 설정한다. 총비용 우월성을 주장하려면 상한이 −δ_C 미만이어야 한다(δ_C>0은 의미 있는 최소 개선폭). 서비스 제약형 B5의 평가는 사전 허용한 비용 증가와 최소 서비스 향상을 기준으로 별도 정의한다. 통계적 유의성이 없음을 비용 동등성 증명으로 해석하지 않는다.

### 7.7 어떤 결과가 방법을 무효화하는가?

| 반증/실패 조건 | 판정 |
|---|---|
| F1/F2/F3의 기대값과 반대 선택 또는 F8 계산 불일치 | 비용·경보·지각 회계 구현 오류. 본 실험 전에 수정 |
| F4에서 단일 점수 때문에 공동 구제 후보를 제거하거나 F5에서 회피 정지비 이중 계산 | 단일 가산 순위 방식의 구조적 반증. 공동 평가 필요 |
| 작은 열거 가능한 사례에서 B4가 실제로 존재하는 더 좋은 실행 가능 후보를 반복적으로 놓침 | 후보 생성/선별/예측 실패. 정확 해법과 차이 기록 |
| 미래 실제 ETA·난수·향후 미발행 작지를 사용해야만 개선 | 온라인 방법으로서 무효; 사후 상계로만 기록 |
| 정상 기준판 또는 held-out에서 비용·정지·OTIF가 사전 허용폭을 유의하게 넘겨 악화 | 채택 기각. Leipzig에서만 개선이면 일반화 주장 기각 |
| CI가 판정 경계를 가로지름 | 효과 불확실, 채택 보류. 반증과 표본 부족을 구분 |
| 보정 장부로 바꾸자 기존 총비용 우월성이 사라짐 | 기존 지표 기준의 우월성은 재검토. 보정값과 두 장부를 공개 |
| 신규 법 위반, 음수 물리 재고, 중복 배송/차량 배정, 합법 후보 누락 | 즉시 실패, 평균 비용 개선과 무관 |
| 온라인 계산시간이 실제 결정예산을 반복적으로 초과 | 해당 예산에서 운영 적합성 실패; 더 빠른 근사 또는 fallback 시험 |
| 한 판에서 같은 예외 순위가 반복적으로 특정 공장/주문을 방치해 종료 미완료를 늘림 | 평균 이득만으로 채택 금지, 서비스 형평성 및 미완료를 검토 |

기각이 통계적 악화인지, 충분한 검정력이 없어 입증 실패인지 명시한다. B4가 B3를 이기지 못한다면 공동 평가의 복잡성을 정당화하지 못한 것이지 경보 자체가 잘못됐다는 뜻은 아니다. O-hindsight는 성능 상계/후회량 분석용일 뿐 실시간 정책의 후보 선택에는 사용하지 않는다.

### 7.8 필수 계측 출력(개발 지시문)

예외 레코드: run_id, board, seed, tick, exception_id, origin, plant, part, shortage_tick_forecast, available_arrival_tick_forecast, predicted_gap_ticks, forecast_version, observation_timestamp, related_order_ids, escalation_status.

후보 레코드: decision_id, snapshot_hash, plan_id, affected_exception_ids, trucks, docks, actions, feasible, infeasible_reason, estimated_stop_cost, accrued_late_cost, freight_increment, holding_increment, total_delta, horizon_end, future_scenario_ids, decision_runtime_ms, selected, rejected_reason, approval_required.

결과 레코드: cost_old, cost_accrued, stop_ticks, late_closed_cost, open_late_accrued_cost, outstanding_due_count, remaining_quantity, total_cost_by_component, OTIF_numerator, OTIF_denominator, premium_cost, premium_count, empty_drive_ticks, dock_wait_ticks, illegal_event_count, blocked_order_ids.

추가 필드: data_age, predicted_vs_realized_arrival, predicted_vs_realized_shortage, counterfactual_reference_id, candidate_evaluation_count, timeout/fallback, state_before_hash, state_after_hash. 예외의 물리적 원인과 실제로 선택한 조치를 연결하고, 경보가 여러 개여도 한 장부 비용 발생이 중복 합산되지 않게 한다. 정확한 로트 추적 기능이 없으면 재고 품목·공장 기준의 수량 배분으로 귀속하고 물리적 로트 증명이라고 부르지 않는다.

이 출력 스키마는 제안이며 기존 코드의 클래스/함수명이라고 주장하지 않는다. 저장소의 현재 배차 코드와 판정 계약을 이번 외부 조사에서 읽거나 수정하지 않았다. 근거가 되는 운영 기록의 개념: https://publikationen.bibliothek.kit.edu/1000164428/151679865 ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/f4caa31df12b4cd99c4e33352a569567.html

## 8. 연구 판단 및 남은 불확실성

확립된 것은 결품 위험을 ETA와 연결하고, 공급망의 BOM과 재고가 생산 영향에 결정적이며, 합법적 실행 제약과 대응 변경비용을 고려하는 최적화가 문헌에 존재한다는 점이다. 사례별 운영 방식은 대응 단계, 공급사 평가, 긴급운송 통제, 비용과 서비스의 병행 모니터링이다. 모든 4PL에 통용되는 동일한 순위 가중치, 화폐 단가 또는 수치 임계값은 찾지 못했다.

특히 ProveIT의 단계 방식은 현장 견고성 및 온라인 계산시간 측면에서 의미 있지만 강한 교통 충격에서 불필요한 에스컬레이션이 생길 수 있다. Ford 연구의 TTS는 네트워크 구조와 위험 노출 분석을 제공하지만 단일 차량에 대한 30초 순간 배차 공식은 아니다. Renault의 공개 사례는 실무적 경보/대응 흐름을 확인하기에 직접적이지만 인과 효과의 검증에 필요한 비교 자료는 없다. 출처: https://publikationen.bibliothek.kit.edu/1000164428/151679865 ; https://pubsonline.informs.org/doi/pdf/10.1287/inte.2015.0804 ; https://www.shippeo.com/resources/explore/customer-stories/renault-group

따라서 우선 순서는 **장부 보정 및 계측 → 경보 구현 → 최소 합성 반례 검증 → 공동 후보 비교 → held-out 짝 실험 → 판정 계약 채택**이다. 임의의 운송비 배수·정지비·경보 확률을 도입하지 않는다. 이 보고서는 일반 웹 조사 결과 및 검증 설계다. 실제 시뮬레이터 실행, 공개 벤치마크 다운로드 및 재현, 저장소 코드 검토는 하지 않았고, 비용 단가·임계값·개발판/hold-out 지정은 명시적으로 제안으로 분리했다. 원문 접근이 일부 실패했고 상용 비공개 운영 로직은 확인되지 않았다.

## 9. 최종 권고 → 근거 URL

| 우리 사례에 대한 권고 | 지원 원문 URL |
|---|---|
| 경보는 단순 ETA 지연 대신 재고 기반 결품시각과 사용 가능시각의 차이로 생성 | https://www.shippeo.com/resources/explore/customer-stories/renault-group ; https://publikationen.bibliothek.kit.edu/1000164428/151679865 |
| BOM 및 상류/하류 재고 연결을 사용하고 여러 예외를 공동 평가 | https://pubsonline.informs.org/doi/pdf/10.1287/inte.2015.0804 |
| 낮은 파급 대응부터 긴급차량까지 후보를 생성하고 전역 비용으로 재평가 | https://doi.org/10.1007/s13676-017-0108-5 ; https://www.shippeo.com/resources/explore/customer-stories/renault-group |
| 차량 경로·도크·시간·수량·휴식 제약을 강제 | https://doi.org/10.1504/EJIE.2022.121895 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 |
| 정지 회피와 긴급운송 증분비를 함께 기록하고 서비스 제약을 분리 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/11/Ford-IATF-CSR_Nov-2026-SCCAF.pdf ; https://www.kirchhoff-automotive.com/uploads/tx_sbdownloader/KA_SUPPLIER_Logistics_Manual__V_1.1_2016.pdf |
| 작지 지각 발생분 보정 및 미완료·정시율 분모 고정 | 질문의 장부 정의에서 대수적으로 도출; 해당 보정의 자동차 표준 URL: not found. 별도 납품 KPI 정의 참고: https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf |
| 동적 차량경로 검증에는 공개 구현·벤치마크 활용, 라이선스 구분 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://developers.google.com/optimization/routing/penalties ; https://github.com/google/or-tools/blob/stable/LICENSE |
| 동일 조건의 짝 비교, 독립 hold-out 및 사전 판정 계약 | https://people.orie.cornell.edu/shane/pubs/TwoSystems.pdf ; https://doi.org/10.1109/WSC.1990.129543 |
