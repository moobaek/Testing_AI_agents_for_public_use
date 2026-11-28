---
id: Q01-webgpt-practice
question_id: Q01
domain: logistics
source: webgpt-practice
title: 차가 하차지에 머물 때 상하차 자리 혼잡 — 빈 복귀를 없애도 가용 차가 안 느는 이유
origin: 복귀 선택 실험(v1305) — 빈 복귀 점유 24.56%p 가 사라졌는데 가용 0대 틱은 90.35% → 90.16%, 상하차 자리 대기 약 1.7배
---
# Q01 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 운송의 공차 복귀 제거 이후: 현장의 운송 연결, 도크 예약, 야드 및 납품 정확도 관리

조사일: 2026-11-29. 조사 범위: 자동차 생산부품 인바운드와 이에 직접 전용 가능한 일반 도로운송 운영. 기존 Q01 일반 조사 원문을 master에서 읽었다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q01/webgpt.md, 읽은 blob SHA ce9cdfde0c37a792308dacacc843ec7043b3416f). 기존 문서의 OVRP, Kingman, Little, Powell, Roser 등의 학술적 설명을 반복하기보다 실제 계약, 업무 시스템, 현장 사례, 측정 기준에 집중한다. Deep Research는 사용하지 않았다.

## 0. 결론: 현장이라면 빈 복귀 제거로 끝내지 않는다

**우리가 없앤 것은 불필요한 차량 이동의 한 종류이지, 공장의 입출고 작업 자체가 아니다. 실무적으로 다음 개선 단위는 '트럭 한 대의 다음 화물'이 아니라 '연결되는 운송 작업 + 양쪽 도크의 예약 가능 시간 + 정해진 부품 공급시점 + 차량·트레일러 자원'이다.** Oracle의 상용 TMS에서 연속운송은 별도의 계획 기능이며, 작업 간 거리·시간, 운송자, 운송 시간창을 제약한다. Fleet-aware 계획에는 위치별 도어 용량을 고려하는 설정까지 존재한다. 즉 이러한 조합은 추상적인 학술모형에만 있는 것이 아니다.
- Oracle Transportation Management(OTM), Cloud 26c, Continuous Move Shipments: https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/shipment_manager/continmv_shipmnt.htm
- Oracle OTM 26b, Logic Configuration – Resource Scheduler: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_resource_scheduler.htm

이번 보고서의 핵심 판정은 다음과 같다.

| 주장 | 판정 | 근거 |
|---|---|---|
| 공차 복귀를 줄이고 운송들을 연결하는 운영이 상용 시스템에 존재한다 | 확립된 실무 기능 | Oracle 위 문서 |
| 도크·하역 인력·작업시간을 함께 예약하고 도착을 분산한다 | 확립된 실무 기능 | SAP EWM, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/b01229f30240482f9a1acd4ac553bb8a.html |
| 자동차 공급자는 예정 수량, 픽업 시간창 및 상차 준비에 책임을 지며, 합의된 처리시간을 관리한다 | 특정 OEM의 계약 사례로 확립 | Mercedes-Benz Special Terms 2025, MBST 29/15 §§3.1–3.5, https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/ALD00002454.2025-04.EN.pdf |
| 트레일러 위치와 대기시간을 관리하면 차량과 입고 처리 간 결합을 완화할 수 있다 | 실무 운영 방식 및 벤더 현장 사례 | Kaleris, Daimler Case Study, 2022-09-26, https://kaleris.com/case-study/daimler-case-study/ |
| 빈 복귀를 없애면 도크 대기가 항상 1.7배가 된다 | not found; 보편 법칙 아님 | 동일 네트워크 전후 공차거리와 도크 대기를 함께 검증한 자동차 현장 자료를 찾지 못함 |
| 우리 판에서 트럭 병목이 도크 병목으로 확정적으로 이동했다 | 아직 미판정 | 현재 집계치는 여러 원인과 양립; 아래의 방문단위 계측 및 개입 필요 |

**근거 등급:** A = 법령·정부통계·발행기관의 표준/공식 권고, B = OEM 계약 또는 공식 기술문서(요건·기능의 증거), C = 기업·LSP·벤더의 사례 공개(자기 보고, 독립 대조군 없음), P = 우리 판의 계산·설계 제안. B는 적용 범위 밖의 의무를 뜻하지 않으며, C의 수치는 실험의 보편 효과크기나 독립 실측 계수가 아니다. 본 보고서는 공개 자료 범위에서 판단하며 유료 표준 전문, 비공개 계약·현장 원시로그, OEM별 노선·수수료는 확인하지 못했다.

## 1. 우리 판의 결과를 실무 지표로 다시 읽기

내부 자료 00-PROJECT-BRIEF.md(2026-11-28, 잠정 측정)와 질문의 수치: EU-LEIPZIG의 29대, 15개 시드 짝에서 24,780틱(틱당 30초), 빈 복귀 시간 24.56% → 약 0%, idle 트럭 0대인 시점 비중 90.35% → 90.16%, trips +18%, 도크 대기 약 1.7배, 상류 배송 +26%~+172%, 조립 배송 +9%~+10%, 정시율 +3.06%p [2.07, 4.11], 비용 +3.27% [−2.31, 8.82]. 외부 실측이 아니라 프로젝트 제공 수치다. 구간의 통계적 산출 방식은 이 보고서에서 독립 검증하지 않았다.

(P) 동일 기간·29대가 모두 존재하고 분모가 전체 차량시간이라고 가정하면 한 판의 차량 총시간은 29 × 24,780 / 120 = 5,988.5 차량·h다. 빈 복귀 분류에서 24.56%가 약 0으로 줄었다면 약 1,471 차량·h가 기존 분류에서 사라진 셈이다. 이는 일하지 않는 시간이 그만큼 실제로 생겼다는 뜻이 아니다. 새로운 차량시간 장부에서 이 양은 적재주행, 다른 공차이동, 도크 대기, 서비스, 휴식 등으로 다시 나타나야 한다. 해당 분모가 운행 가능시간 등 다른 것이면 이 환산은 무효다.

(P) 방문수가 trips와 같은 비율로 증가했고, 1.7배가 전체 도크 대기시간의 비율이라고 **가정할 때만** 다음이 성립한다.

$$
\frac{\overline W_1}{\overline W_0}=
\frac{W_{\rm total,1}/W_{\rm total,0}}{N_{\rm visit,1}/N_{\rm visit,0}}
=\frac{1.7}{1.18}\approx 1.44.
$$

W_total: 차량·h 또는 차량·tick; N_visit: 방문 건수; 평균 W: h/방문 또는 tick/방문. 즉 방문당 평균은 약 44% 증가라는 조건부 산술이다. 다중 정차 투어의 방문수는 trips와 다르며, 원래 1.7배가 방문당 평균이면 이 계산을 하면 안 된다. 해당 정의와 실제 방문수는 not found(제공된 집계만으로 미확인). 우선 계측할 이유다.

공차 비율 역시 다음 3개를 따로 본다(P; 도로운송 거리 기준의 출처는 아래 Eurostat).

$$
r_{\rm empty,km}=100\frac{D_{\rm empty}}{D_{\rm total}},\qquad
r_{\rm empty,time}=100\frac{T_{\rm empty\ travel}}{\sum_v T_v},\qquad
r_{\rm zeroIdle}=100\frac{\sum_t \mathbf1\{I(t)=0\}\Delta t}{T}.
$$

D는 km, T_v는 각 차량의 관측시간(h 또는 tick), I(t)는 그 시점의 배차 가능 idle 차량수, T는 판 기간. 첫 번째는 거리 비율, 두 번째는 차량시간 비율, 세 번째는 시간축에서의 사건 발생 비율이다. 세 수치는 서로 대체할 수 없다. Empty return to hub와 empty reposition to pickup을 별도 상태로 기록하고, 빈 용기를 싣는 복귀는 화물 또는 용기 적재로 분리한다.

## 2. (a) 고정 밀크런, 삼각운송, continuous move: 현장은 어떤 방식으로 연결하는가

### 2.1 허브 기능과 차량의 강제 복귀를 구분

| 실무 운송 방식 | 적용 관점 | 우리 판에서 독립적으로 모델링할 것 |
|---|---|---|
| 계획형 밀크런 | 정기적 다중 픽업/납품 및 수량 통합 | 정차열, 시간창, 적재 용량, 반복 주기 |
| 허브/크로스도크 집하 | 여러 운송에서 들어온 부품을 목적지에 맞게 통합 | 화물 환적·정렬·출고 작업, 도크와 중간재고 |
| backhaul/삼각·다각 연결 | 이전 납품 이후 후속 화물을 이어 싣는 방식 | 후속 픽업 위치와 시간, 적재 여부 및 비연결 공차 |
| continuous move/driver work assignment | 여러 shipment를 하나의 차량·운전자 작업열에 배정 | 시간·거리·휴식·장비 적합성·종료 위치·예약 |
| 긴급 특별편 | 일반편으로 생산공급을 보장하기 어려울 때 | 승인, 긴급도, 별도 비용 및 용량 사용 |

이 표는 Mercedes-Benz의 직송·지역운송·특별편 구분, Penske의 Ford 집하, Oracle의 work assignment를 우리 모델로 옮긴 분류(P)이며, 하나의 ISO 운송 분류를 그대로 인용한 것이 아니다.
출처: Mercedes-Benz Special Terms 2025 §§2.2–2.4, https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/ALD00002454.2025-04.EN.pdf ; Penske/Ford, https://www.penskelogistics.com/pdfs/01_ford_case_study_updated.pdf ; Oracle, https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm

**Ford/Penske 사례(C, Penske Truck Leasing, 2015, Ford Motor Company: Six Sigma initiatives streamline operations).** 분산 운송에서는 부분 적재 차량이 같은 공장으로 향하면서 노선이 중복되는 문제가 있었다. 집하를 통합한 10개 ODC(Order Dispatch Center)에서 목적지별 적재를 결합하고 예정된 배송을 운영하였다. 사례는 하루 700대 초과 입고 및 500대 초과 출고 트레일러, 대부분의 적재가 95% 용량, 공장 재고 15% 감소, 예정 시각 15분 이내 픽업·납품 준수를 보고한다. 과거 네트워크 재설계 사례이며 95%의 정확한 중량/부피 분모 및 독립 원시자료는 not found. 15분은 해당 계약 운영의 허용시간이지 자동차 전 산업 표준이 아니다. 원문 pp.1–2: https://www.penskelogistics.com/pdfs/01_ford_case_study_updated.pdf

Ford의 사례는 중요한 반례다. 우리 판의 강제 복귀 제거는 차량이 빈 채로 허브에 가는 의무를 없애는 것으로 해석해야 한다. **허브라는 화물 통합 시설까지 없애거나, 모든 화물을 즉시 개별 운송하게 만드는 정책으로 확대해서는 안 된다.** Ford 사례에서 허브 통합과 운송 효율 개선은 공존한다. 허브 강제 복귀 여부와 화물 통합 여부를 별도 실험 요인으로 둔다(P).

Ryder의 General Motors 사례(C, Ryder 2024 Investor Day, 슬라이드 47, SEC 공개 제출자료)는 미국·멕시코·캐나다에서 40개 이상 제조 사이트의 인바운드 물류를 관리하며, 노선 설계, 전용 운송, 크로스도킹, 회수용기 관리를 함께 제공한다고 설명한다. 각 부품의 공급계획(PFEP)에 관한 가시성도 강조한다. 노선별 공차 km와 도크 혼잡 전후 자료는 not found. https://www.sec.gov/Archives/edgar/data/85961/000008596124000125/ryder2024investorday_fin.htm

### 2.2 빈 용기 회송을 없어진 공차로 혼동하지 말 것

Odette의 Packaging Management Guidelines LG14(v1.0, 2017-09)는 용기 풀의 설정·유지, 용기 회계 및 빈 용기 공급망의 공통 업무 프로세스를 다룬다. https://www.odette.org/resources/process

Volkswagen의 VDA 4933 T2 적용 EDI 가이드(2022-11-21 인쇄본, VW 2.0)는 빈 포장용기 운송 자체에 별도 운송지시를 정의한다. 이는 빈 트럭과 빈 포장용기를 실은 트럭이 같은 것이 아님을 보여주는 실제 메시지 규격 사례다. https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/other_edi_messages/vda_4933_t2_global_desadv_transportauftrag_leergut/VDA_4933_T2_-_Global_DESADV_Packaging_Transport_Order_VDA_2.0_-_VW_2.0_EN.pdf

(P) 판에서 운송 화물의 종류를 부품/빈 용기/기타와 무적재로 구분한다. 빈 용기가 실제 모델에 없다면 이번 판에서 그 비용을 추정하지 않는다. 다만 이후 현실 비교에서 용기회수 누락이 허브 복귀 제거를 과대평가하지 않는지 별도 검토한다.

### 2.3 실무에서 공개된 거리·공차 수치

| 자료·연도·종류 | 실제 보고값 | 분모와 한계 |
|---|---|---|
| Eurostat, Road freight transport by journey characteristics, 2026-08 추출, 2025년 데이터(A) | EU 21.8%; 국내 운송 26.0%; 국제 운송 12.9% 공차 거리 | 공차 vehicle-km / 전체 vehicle-km; 자동차 전용 아님; 등록 차량 조사 범위 |
| DHL Supply Chain, Management Update & Site Visit, 2022-05-13, p.27(C) | EMEA 초기 6개월 약 21,000 shipment 결합으로 540만 km 이상 절감 보고 | 네트워크 분석의 기업 공개 총 거리 절감; 공차만인지 및 도크 전후 not found |
| SmartHop/Ryder, Ryder Dedicated Fleets in Pilot Increased Backhaul Revenue by 60% in 9 Months(C, 발행연도 not found) | 9개월 backhaul 매출 +60% | 매출 증가율; 공차거리·순비용·대기 감소율로 변환 불가 |

Eurostat: https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=1832606267778350 ; 데이터 출처 https://ec.europa.eu/eurostat/databrowser/view/ROAD_GO_TA_TOTT/default/table
DHL: https://group.dhl.com/content/dam/deutschepostdhl/de/media-center/investors/documents/presentations/2022/DHL_SupplyChain_Management_Update_2022.pdf
SmartHop: https://www.smarthop.com/case-study/ryder-dedicated-fleets

동일 자동차 인바운드 현장에 강제 depot-return만을 제거한 전후 실험에서 공차 km와 도크 대기를 함께 공개한 자료: **not found**. 위 수치들은 정책의 유효성을 보장하는 계수가 아니다. 특히 EU 21.8% 거리와 우리 판의 24.56% 차량시간을 바로 비교하지 않는다. DHL은 차선(lane) 조합과 backhaul 기회를 함께 검토하며, SmartHop은 기존 전용 운송의 시간표를 보완하는 후속 화물을 찾는 방식이다. 양자는 다음 출발지만 가깝다는 기준보다 연결 운송의 적합성을 고려한다는 사례이지, 정량적 인과 비교는 아니다.

### 2.4 상용 연속운송의 제약식

Oracle OTM 26a REST Rate Offerings는 후속 작업 연결시간 및 공차거리의 최대값, 공차거리 대비 본선거리의 제한 항목을 제공한다. 문서의 상대 공차 한도식은 다음과 같다(벤더 명시 정의, B).

$$
R_{\rm maxEmpty}=100E/L,
$$

E: 허용 최대 공차거리, L: shipment의 line-haul 거리(같은 길이 단위, 예 km). 숫자의 산업 공통 권장값은 not found.
출처: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmra/op-rateofferings-get.html

(P) 우리 판의 후보 연결 i → j는 다음을 동시에 충족하도록 만든다.

$$
d_{ij}\le D_{\max},\quad
a_j-f_i\le H_{\max},\quad
a_j\ge f_i+t_{ij},\quad
\operatorname{feasible}(v,i,j)=1.
$$

f_i: 이전 운송 완료 tick, a_j: 다음 픽업 예정 tick, t_ij: 실제 경로 이동 tick, d_ij: 공차 연결거리(km), D_max: 최대 연결거리(km), H_max: 최대 연결시간(tick). feasible은 차량 적재한계, 운전자 운행/휴식 규칙, 도크 예약, 화물 준비시각 및 필요 장비를 동시에 만족함을 뜻한다. 허용치 수치 자체는 OEM이나 판의 요구에 맞춰 정해야 한다. Oracle 문서에는 동일 운송사업자, 최대 연결거리, 시간창, 최대 연결 건수 등 제약이 있으며, continuous move와 별도의 capacity commitment를 같은 bulk plan에서 함께 사용할 때의 한계도 명시한다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/shipment_manager/continmv_shipmnt.htm

## 3. (b) 도크 대기·detention: 현장의 시간창과 처리능력

### 3.1 실제 기준을 단위별로 분리

| 발행기관, 문서 | 수치 | 정확한 적용 범위 및 틱 환산 |
|---|---|---|
| Mercedes-Benz AG, Special Terms 2025, MBST 29/15 §3.5, p.61 (B) | 소형 package freight: 2.5 t 이하 또는 10 m³ 이하 최대 30분; partial load: 10 t 이하 또는 40 m³ 이하 최대 45분; FTL 최대 60분 | 공급자 픽업 시 빈 용기 하차+상차+행정처리 허용시간. 각각 60/90/120틱. 모든 공장 수입 하역의 평균 시간이 아니다. |
| METI/MAFF/MLIT 일본 3성 가이드, 2023-06-02(A) | 화주가 대기+하역 등을 2시간 이내로 줄이고, 달성하면 1시간 이내 목표 | 일본 정책 지침; 240틱/120틱. 도크 순수 대기만이 아님. |
| MLIT, 2026-07-10 발표, 2025년도 대표 운행 조사(A) | 운행당 평균 구속 10시간 13분, 대기+하역 등 2시간 2분; 전회 대비 해당 시간 1시간 16분 감소 | 운행당, 각각 1,226틱, 244틱, 152틱. 일본 일반 화물운송 대표 운행; 방문당/자동차 전용 수치 아님. |
| ATRI, 2024-09-10 연구 발표(C, 산업 연구기관) | 2023년 운전자 응답 전체 stop 중 39.3%가 2시간 초과 detention; 업종별 연간 117~209시간 | 2시간=240틱; 자기보고, 미국 조사. 39.3%는 시간 비중이 아닌 stop 비율. |
| Penske/Ford 2015 사례(C) | 예정 시각 15분 이내 픽업·납품 | 30틱. 시간창 준수 기준이지 작업시간 아님. |

Mercedes-Benz 원문: https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/ALD00002454.2025-04.EN.pdf
일본 3성, 가이드 발표: https://www.mlit.go.jp/report/press/tokatsu01_hh_000687.html
MLIT 실태조사 발표: https://www.mlit.go.jp/report/press/tokatsu02_hh_000084.html
ATRI, New Research Documents Substantial Financial and Safety Impacts from Truck Driver Detention: https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/
Penske/Ford: https://www.penskelogistics.com/pdfs/01_ford_case_study_updated.pdf

Mercedes-Benz 문서 §§3.1–3.4는 공급자와 운송사가 합의한 픽업시간, 입고 예정시각 및 사전 운송통지의 중요성을 보여준다. 전날 정오까지 수량을 통지하고, 별도 합의가 없는 경우 정해진 평일 수거 가능시간을 전제로 준비하도록 규정한다. 따라서 ready가 되는 즉시 무조건 트럭을 보내는 것과는 다른 업무 구조다. 위 허용시간을 곧바로 도크의 일정한 서비스시간으로 설정해서는 안 된다. 작업 종류, 실제 수량, 문서, 서비스 시작·종료를 따로 측정해야 한다.

일본의 최신 산정 포털(A)은 화주 등 사유의 대기시간을 예약 유무 및 조기 도착 여부에 따라 다른 기산점으로 산정하며, 하역 등에 직접 종사하지 않은 시간은 하역 등 시간에서 제외한다. 단순 gate-to-gate와 화주 귀책 대기가 일치하지 않는다는 실무적 근거다. https://www.revised-logistics-act-portal.mlit.go.jp/method/

(P) 따라서 다음 세 시간은 동시 보고한다. 도크 방문 i의 실제 도착 A_i, 체크인 G_i, 예약 시작 a_i, 작업 시작 B_i, 종료 E_i, 출문 X_i를 tick 단위로 기록한다.

$$
W_{\rm physical,i}=B_i-A_i,\qquad S_i=E_i-B_i,\qquad D_i=X_i-A_i.
$$

여기서 W_physical은 도착 이후 실제 작업 전 시간, S는 연속 단일 서비스일 때 도크 처리시간, D는 총 체류시간이다. 구내 이동·휴식·별도 행정작업은 상태 구간으로 따로 기록한다. (간소화한 P 진단식) 예약 조기 도착분은 max(0,a_i−A_i), 예약 시작 이후의 작업 전 시간은 max(0,B_i−max(A_i,a_i))로 분리한다. 조기 서비스가 발생하면 조기 대기는 실제 작업 전 시간 범위로 제한한다. 일본 법적 산정이나 미국 계약상 detention 청구에 그대로 대입해서는 안 된다. 해당 계약, 화주 귀책 및 제외 시간 규칙이 적용되어야 한다.

예시로 미국식 2시간 기준 detention 지표를 흉내 내고자 할 때에는 $F_{2h}=\sum_i\mathbf1\{D_i>240\}/N$ 및 $H_{2h}=\sum_i\max(0,D_i-240)/120$ 를 계산할 수 있다(P). F는 해당 방문 비율, H는 초과 차량·h이며, 실제 계약이 정의한 D_i와 일치할 때만 detention에 대응한다. 판에 특정 현장 계약상의 실제 detention 단가: **not found**. 내부 급여·감가상각·연료 장부와 중복 과금하지 않는다.

### 3.2 도크는 단순히 문 개수만 있는 자원이 아니다

SAP S/4HANA TM의 공식 교육 문서(B)는 정액 작업시간과 물량 단위당 시간, 준비/마무리, 시설 운영시간, 하역 자원의 용량, 차량 달력 및 연결·분리시간을 모델링한다. SAP EWM Dock Appointment Scheduling(B)은 창고 업무 부하를 하루에 걸쳐 분산하고 운송자의 차량 대기를 줄이는 용도를 명시한다.
- SAP, Practicing Freight Order Scheduling, S/4HANA Cloud Private Edition, 버전별 온라인 교육: https://learning.sap.com/courses/applying-planning-and-execution-in-sap-s-4hana-cloud-private-edition-transportation-management/practicing-freight-order-scheduling_c29dc1ee-ba8f-46b1-9803-1d7c2c1051fb
- SAP, Practice Freight Order Scheduling: https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/practice-freight-order-scheduling
- SAP EWM, 2025 FPS02 도움말: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/b01229f30240482f9a1acd4ac553bb8a.html

(P) 이에 대응하는 최초 서비스시간 모형은 다음이다.

$$
S_i=s_{\rm fixed,j,k}+b_{j,k}q_i+s_{\rm prep,i}+s_{\rm final,i}+\epsilon_i.
$$

j: 위치, k: 화물/상하차 작업 유형, q_i: 팔레트·용기 등의 작업 수량(단위 일치), b: tick/수량, 나머지는 tick. 준비/마무리가 이미 fixed에 포함되면 중복 계상하지 않는다. 측정 자료가 없으므로 b와 오차분포의 수치: **not found**. 임의 범위를 제시하지 않는다.

Oracle Dock Scheduling의 resource 항목은 최소 slot 간격과 작업시간에 따른 필요 slot 수, 예약우선순위, 저순위 예약 재배치, 시간창 강제를 별도로 설정한다. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/location_manager/resource.htm
예약 시 위치에 지정된 제약 자원 종류를 확인한다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/shipment_manager/schedule_appointment.htm

Transporeon Time Slot Management(B)은 램프·지게차 등 화물별 적합 자원을 할당하며 작업시간과 KPI를 관리한다고 설명한다. https://www.transporeon.com/en_US/platform/dock-yard-management-hub/shipper/time-slot-management

### 3.3 현장용 부하 계산: 포화와 도착 집중을 구분한다

기존 Q01 일반 보고서의 대기행렬 이론 대신, 도크 근무표·예약표에 적용할 유한구간 수지식을 제안한다(P). 시간대 h, 자원 종류 r별로 그 시간에 사용 가능한 용량을 정의한다.

$$
C_{jr,h}=\sum_{t\in h}c_{jr}(t)\Delta t,\qquad
\widehat \rho_{jr,h}=\frac{\sum_{i\in\mathcal A_{j,h}}\widehat S_{ir}}{C_{jr,h}}.
$$

c_jr(t): 해당 시각 가용 도어·작업자·지게차 수, C: 자원·tick, A_j,h: 그 시간대 처리 요구가 도착하는 방문, S_hat_ir: 각 방문의 자원 소요 예상량(자원·tick). 이는 실제 이용률이 아니라 도착 작업량을 가용 자원시간과 비교한 값이다. 시간대 밖까지 이어지는 작업을 모두 도착 시간대에 귀속한 경우 예약 잔량이나 이월을 함께 관리해야 한다. 분모 0인 시간은 별도 휴무 구간으로 처리한다.

실제 바쁜 자원시간의 비율은

$$
U_{jr,h}=\frac{\sum_{t\in h}busy_{jr}(t)\Delta t}{C_{jr,h}}.
$$

$\widehat\rho$가 1보다 크면 해당 시간대 도착분만으로도 그 시간의 가용량을 넘는 것이다(단, 예약 사전작업·이월을 별도 고려). 평균 U가 낮더라도 특정 하역도어 호환성, 교대, 특정 시간대 집중으로 대기할 수 있다. 반대로 U가 높다고 생산 병목이 반드시 도크인 것은 아니다. SAP와 Oracle의 작업·달력·용량 기능은 이런 세분화를 실제로 지원한다. 위 수지식과 해석은 우리 판용(P)이며 벤더 내부 최적화 수식을 주장하는 것이 아니다.

예시(P, 측정값 아님): 한 도크에서 한 작업이 30분을 점유하고 중단 없이 60분 가동한다면 이론상 2건/h, 45분이면 장기 평균 1.33건/h, 60분이면 1건/h이다. 이것은 물리적인 산술일 뿐 Mercedes-Benz 허용 처리시간을 실제 서비스시간으로 간주한 보정치가 아니다. 허용시간보다 빨리 처리될 수 있고 동시에 여러 자원이 필요할 수 있다.

실제 방문 예약 구현은 (i) 준비시각 이후의 출발 및 예약, (ii) 도크·작업자 등 동시 확보, (iii) ETA가 변경될 때 예약 재배치, (iv) 긴급편의 우선순위와 기존 예약의 지연 기록으로 구성한다. Cargoclix는 ETA와 SLOT의 연동 및 실제 ETA/상태에 따른 Auto Move를 문서화하였다. https://start.cargoclix.com/cargoclix-eta/ ; https://start.cargoclix.com/2025/10/14/cargoclix-expands-slot-time-slot-management-system-with-dynamic-auto-move-function/

### 3.4 현장 사례와 한계

- Cargoclix, Humbaur 상용차·트레일러 제조사 사례(2021-11-23, C): Gersthofen 출하 부문 하루 약 28대 트럭을 대상으로 SLOT을 사용하고 전날 15시까지 예약을 허용한다. 대기 감소량 원시 수치는 not found. 출하 사례이지 자동차 부품 입고 전후 대기 효과는 아니다. https://start.cargoclix.com/2021/11/23/humbaur-reduces-waiting-times-for-truck-drivers-with-slot/
- Cargoclix, Würth 산업 유통 사례(발행연도 not found, C): 팔레트 수에 맞춰 예약 길이를 자동 산정하고 무예약 차량은 더 오래 대기할 수 있도록 운영하며 평균 대기 최대 약 1시간을 보고한다. 이전 평균, 표본수, 분포는 not found. https://start.cargoclix.com/project-details/zeitfenstermanagement-lost-rampenstau-bei-wurth/
- Cargoclix, Reisser Group 사례(2026-10-08, C): 예약 우선 규칙과 함께 평균 대기 5분을 보고한다. 기존 평균 수치와 자동차 산업 적용 근거는 not found. https://start.cargoclix.com/2026/10/08/stress-free-monday-mornings-how-the-reisser-group-optimized-its-logistics/

따라서 이 수치들을 Leipzig의 목표 시간으로 직접 채택하지 않는다. 예약의 존재가 항상 순수 처리량을 높인다는 주장도 성립하지 않는다. 같은 서비스 능력에서 분산은 혼잡 감소에 도움이 될 수 있으나 모든 시간에 물량이 용량을 초과한다면 예약은 대기를 출발 전 또는 외부 주차장으로 옮길 뿐이다(P). 판에서 사전대기까지 추적해야 한다.

## 4. (c) 가까운 ready load 우선의 실패 모드와 실제 TMS의 대응

### 4.1 실제 제품의 선택·연결 방식

Oracle OTM Resource Scheduler(26b, B)는 다음 설정을 제공한다. 이는 벤더의 공개 기능이지 실제 자동차 현장마다 동일 값을 사용하는 표준은 아니다. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_resource_scheduler.htm

| 벤더 설정 | 공개 동작 요약 | 우리 정책에서의 대응(P) |
|---|---|---|
| WA CONSIDER LOCATION CAPACITY | 활성화 시 도어 용량 충돌을 고려하여 작업 연결 | 픽업·납품 도크의 가용 슬롯을 후보 선정에서 검사 |
| RS PAIRWISE CONSOLIDATION | 두 운송씩 우선 결합 후 더 큰 작업열로 병합 | 근거리 한 건이 아니라 최소 2개 운송 연결의 편익 비교 |
| RS SAVINGS CALCULATION TYPE | 거리 기반 또는 비용 기반 | 단순 km와 총비용의 선택 분리 |
| RS WAIT TIME PENALTY | 설정값 0–100, 기본값 0; 작업 간 긴 대기를 피하도록 조정 | 대기 회피 가중치; 설정 수치의 물리 단위/우리 비용률은 not found |
| WA MAX DISTANCE / DURATION BETWEEN SHIPMENTS | 작업 간 거리·시간 제한 | 멀리 떨어진 후속 화물, 과도한 대기 방지 |
| WA PENALTY COST OF UNUSED RESOURCE | 자원 미사용에 대한 최적화 벌점 조절; 기본값 0 | 필요 시 작업 부하 균형을 고려하되 실비와 분리 |
| WA CONSOLIDATION ALGORITHM TYPE | Sequential Savings 또는 Column Generation | 저비용 후보군 비교부터 시작하고 필요할 때 고급 최적화 검토 |

별도로 Oracle은 empty equipment repositioning을 하나의 shipment로 생성하는 기능을 문서화한다. 장비 호환성 검사 생략이라는 이 기능의 제한도 문서에 명시되어 있으므로 우리 판의 재배치에는 호환성 검사를 유지해야 한다. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/equip_manager/actions/equipment_repositioning.htm

Oracle Work Assignment Planning은 작업열에 포함된 shipment 거리/시간과 운송 간 slack·empty distance를 결과로 제공한다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/work_assignment_planning.htm
Oracle Modeling Work Assignment는 운송 간 slack, 정차 대기, 이동, 공차 이동, 활동, 휴식시간을 구분한다. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/asset_mgt/resource/lnm_work_assignment.htm

**현장-학술 간 차이:** 일반 보고서의 미래 차량 위치가치 및 동적 최적화 결과를 상용 제품의 특정 구현과 동일시할 수 없다. 상용 제품에서 확인 가능한 것은 구체적 시간·장비·위치 용량 및 작업 간 절감 제약, 최적화에 영향을 주는 가중치다. 내부 위치가치 함수의 수치, 자동차 업체가 사용하는 ADP/RL 적용률, nearest-ready가 자동차 공장에서 만드는 bunching의 측정된 효과크기: **not found**.

### 4.2 우리 판의 군집화를 확인할 수 있는 조건

(P) idle 트럭 여러 대가 짧은 시간차로 같은 ready 공급지에 몰리고 그 공급지의 출고 도크 또는 도착지의 입고 도크에 부하가 중첩될 수 있다. 반대로 중앙 허브를 없앴기 때문에 이전보다 분산될 수도 있다. 우리 판에서 어떤 방향인지는 로그 없이 판정하지 않는다. 다음 지표로 구분한다.

$$
B_{j,h}=\max_{t\in h}N_{\rm arriving,j}([t,t+w)),
$$

w: 고정 이동창 길이(tick); N: 같은 창 안 실제 도착 차량수; B의 단위는 대/창. 창은 실측 도크 서비스 시간 규모에 맞춰 설정하고 팔 간 동일하게 유지한다. 도크 방문에 대해 예약시간·실제 ETA·실제 도착·동시 대기량을 비교한다. 총 도착건수 증가만으로 B가 커질 수 있으므로 $B_{j,h}/N_{\rm arriving,j}(h)$와 도착 시간대별 자원 부하도 함께 보고한다. N=0인 창은 NA.

위치 부족은 단순 차량 수가 아니라 예상 필요수와 실제 공급가능수의 차로 정의한다.

$$
G_{j,h}=\max(0,n^{\rm need}_{j,h}-n^{\rm reachable}_{j,h}).
$$

need는 h까지 시작해야 할 유효 운송을 차량의 실제 적재/작업시간/묶음 가능성을 반영해 환산한 차량수, reachable은 기존 확정운송과 휴식을 제외하고 해당 시간까지 도달 가능한 차량수. G는 대수. 실제 수요를 count of loads로 바로 대수로 환산하면 안 된다. 신뢰할 만한 need 추정이 없으면 후보화물 수와 도달 가능차량 수를 원자료로 따로 보고한다. 이 정의는 P이며 표준 공식이 아니다.

상류 증가율의 원인은 세 가지를 분리해야 한다: (1) 상류 작업이 짧고 가까워 같은 차량시간으로 더 많이 수행됨, (2) 조립 공급의 긴급도/도착지 가용성을 배차가 누락함, (3) 조립행 부품 자체가 아직 생산·포장되지 않아 차량을 재배치해도 운송할 수 없음. 추가로 배송 건수와 팔레트·부품 수량 차이를 분리한다. 상류 건수가 적은 기준 팔은 큰 상대 증가율이 쉽게 나올 수 있으므로 절대 증가량도 함께 보고한다.

### 4.3 실무 적용형 배차 개선(P)

학술적 위치가치 학습 이전에 TMS와 유사한 제약형 rolling-horizon 후보 비교를 도입할 가치가 있다.

1. 화물의 material-ready와 양쪽 시설의 calendar, 현재 차량 위치/장비/휴식 제약으로 실행 가능 후보만 생성한다.
2. 단일 후보와 그 뒤 실제로 연결할 수 있는 후속 운송을 비교한다. 도크 예상 슬롯을 중복 예약하지 않는다.
3. 조립 부족을 실제로 완화하는 정도와 종료 위치의 다음 수요 부족을 함께 고려한다. 공급이 충분하고 아직 납기 여유가 큰 상류 화물은 자동으로 최고순위가 되지 않도록 한다.
4. 다음 화물 후보가 없거나 긴급 부족 위치가 존재할 때만 선택적 재배치를 후보로 넣는다. 원래의 매 투어 강제 허브복귀와 다르다.

최소 비교 목표함수(예시 P):

$$
J(p)=C_{\rm vehicle}(p)+C_{\rm waiting}(p)+
\widehat C_{\rm lineStop}(p)+\widehat C_{\rm late}(p)+
\widehat C_{\rm positionGap}(p).
$$

p: feasible 후보 작업열; C 각각 비용 단위. vehicle 항에는 이미 들어 있는 급여·감가상각·연료를 waiting에 다시 넣지 않는다. waiting은 별도 기회비용을 비교용으로 사용하는 경우 평가 장부와 분리한다. late와 stop은 계획 평가 구간 내 예측이며 실제 실현 비용이 아니다. positionGap의 물리계수나 학술적으로 최적의 look-ahead 길이는 not found. 사용 가능한 판의 상태 저장/복구와 축약 장부로 평가하는 것을 권고하되, 모든 후보를 전기간 재시뮬레이션해야 한다고 가정하지 않는다. 가중치는 paired 검증 전 고정한다.

## 5. (d) Drop-and-hook, 트레일러 풀 및 야드

### 5.1 실제 운영의 장비 상태

Oracle OTM Special Services for Planning Equipment(26b, B)는 PICKLOADED(이미 적재된 트레일러 픽업), DROPLOADED(적재 트레일러를 하역하지 않고 내려놓음), MOVE EMPTY(빈 장비 이동), CHECK INVENTORY(장비 재고에 맞춘 공차 이동)를 구분한다. 출발지 빈 장비 부족과 도착지 빈 장비 과잉에 따른 이동 선택도 존재한다. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/special_services_for_planning_equipment.htm

Oracle Yard Management R12.2(B)는 게이트에서 power unit과 trailer 등 장비를 체크인하고, 야드 이동, 도크 예약, 체크아웃을 관리한다. https://docs.oracle.com/cd/E26401_01/doc.122/e53453/T632044T632632.htm

Uber Freight Powerloop(B, 실제 서비스 안내)는 미리 적재된 트레일러의 픽업과 지정 장소의 drop을 지원하고 live unload가 필요할 때에는 이를 표시한다. 공유 트레일러 풀과 backhaul을 함께 제공한다. https://help.uber.com/en/freight/carrier/article/uso-de-powerloop?nodeId=28edc291-d1ac-4a9f-a1bc-7b50b0591801 ; https://www.uberfreight.com/en-US/services/drop-trailer

상용 요금의 예로 Powerloop의 2025-07-22 사용약관은 합의된 기간을 넘겨 정상 반납하지 않은 트레일러에 24시간당 USD 100의 loss-of-use charge(부분일 시간 비례)를 명시한다. 이 값은 특정 상용 계약의 트레일러 미반납 부담이며 도크 대기 단가나 자동차 공장 detention 표준이 아니다. https://www.uberfreight.com/en-US/legal/uber-freight-use-charges-for-powerloop-trailers

### 5.2 자동차 제조 현장: Daimler Trucks Saltillo

Kaleris, Daimler Case Study, 2022-09-26(C; 2012년 멕시코 Saltillo 공장 도입 사례)은 도입 당시 평균 야드 트레일러 550대, 하루 약 250 truckload arrivals and departures(입·출고 표현의 합계/각각 분모 불명확), 야드 트랙터 7대, 도크 150문을 보고한다. 필요 부품을 실은 트레일러를 제때 처리하지 못해 생산에 지장이 생기기도 했다. 야드 위치 정확도 99%, 트레일러 이동시간 50% 감소, detention fee 50% 감소가 도입 후 결과로 제시된다.
원문: https://kaleris.com/case-study/daimler-case-study/
PDF p.2: https://kaleris.com/wp-content/uploads/2025/01/Kaleris-Case-Study-Daimler.pdf

위 수치는 **트레일러 야드 관리와 자원 분리의 실제 사례**로 의미가 있지만, 동일 조건에서 live load와 drop-and-hook만 바꾼 독립 대조 실험이 아니다. 대기시간이 정확히 50% 줄었다는 뜻도 아니다. 요금이 50% 줄었다는 지표와 야드 이동시간 50%를 혼동하지 않는다. 트레일러 550/250을 자동으로 평균 체류 일수로 해석하지 않는다. 입출고 단위와 평균 재고의 관측범위가 일치하는지 확인하지 못했기 때문이다.

### 5.3 판에 필요한 분리 모델(P)

트럭(tractor + driver), 트레일러, yard slot, yard tractor(spotter), dock crew의 자원 ID와 상태를 분리한다.

| 흐름 | 현재 live load/unload | drop-and-hook 실험 |
|---|---|---|
| 도로 차량 | 도착 → 도크 대기 → 하역 완료 → 출발 | 도착 → 적재 트레일러 분리 → 빈/적재 트레일러 연결 또는 단독 출발 |
| 트레일러 | 도로 차량과 함께 체류 | 야드 대기 → yard move → 도크 작업 → 빈/적재 풀 복귀 |
| 자재 | 도크 완료 후 입고 | 트레일러 drop만으로 재고 증가 금지; 실제 하역 및 입고 이벤트 후에만 가용 |
| 새로운 제한 | 도어, 서비스 작업자 | 기존 제한 + 야드 공간, 트레일러 수·호환성, spotter 능력 |

상태 변화가 동일 tick에 발생하면 이벤트 순서를 정하고 동시에 동일 트레일러가 두 차량에 붙지 않도록 한다. 풀의 장비 보존식은 다음처럼 구현한다.

$$
N^{\rm trailer}=N_{\rm road}+N_{\rm yard,loaded}+N_{\rm yard,empty}
+N_{\rm dock}+N_{\rm other}.
$$

각 항은 서로 배타적인 위치/상태의 트레일러 대수, 신규 조달/폐기 없을 때 총량 일정. 개별 위치에서 $N_{\rm yard,j}(t)\le K_j$ (K_j: 야드 주차가능 대수)로 제한한다. 전체 재고가 여유 있어도 특정 출발지에서 적합한 트레일러가 부족할 수 있다.

(P) 기존 로그에서 트레일러의 필요 재고를 평가하는 첫 방법은 도착·서비스·이동·반출을 별도 이벤트로 두고, 시간대별 누적 도착수와 누적 반출수의 차를 추적하는 것이다.

$$
Y_j(t)=Y_j(0)+A_j(0,t]-R_j(0,t].
$$

Y_j: 해당 야드 트레일러 재고(대), A_j/R_j: 입장/반출 누적 대수. 야드에서 도크로 나가는 경우 도크와 야드를 별도 경계로 설정했는지 먼저 명시한다. 기준 팔에서 관측한 peak는 관측된 운송정책의 결과일 뿐 최소 적정 풀 크기가 아니다. 풀 확대 및 점유 상한을 단계적으로 시험한다. 자동차 공장 공통 trailer-to-tractor ratio, 표준 drop/hook 시간, spotter당 표준 처리량: **not found**. Daimler의 규모를 29대 판에 비례 환산하지 않는다.

## 6. (e) 이벤트 로그를 기반으로 트럭·도크·자재 준비 병목 판정

### 6.1 산업 표준의 가장 중요한 교훈: 측정 단위를 합의하고 추적한다

| 문서(발행기관, 연도) | 직접 확인한 범위 | 우리 판 연결 |
|---|---|---|
| Global MMOG/LE, Odette/AIAG, 2004 도입, v6 안내 | 자동차 공급망 프로세스 역량 평가 도구; IATF 16949 목표와 정렬 | 물류 계획·실행·예외·개선의 평가틀. 세부 문항 전문 미확인 |
| LK03, Odette/AIAG, v2.01 May 2020, §§2.1.3–2.1.7 및 App. A | 품목·수량·시간별 납품 정확도, 예외·정정 | 작지 종료 OTIF와 별도 물류 납품 지표 |
| LK02, Odette, 2007-09, v1.0 | LSP KPI 공통 정의의 발행 정보 | 세부 식 전문 not found |
| OM41, Odette, 2021 발표, v2.2 Feb 2026 카탈로그 | EDIFACT IFTSTA 기반 운송 진행 상태 보고 | 운송·중간거점·도착 이벤트 연결 |
| GS1 EPCIS/CBV Release 2.0, 2023-03 ratified guideline | what/when/where/why/how와 비즈니스 단계 완료 이벤트 | 이벤트 ID, 물품, 위치, 단계, 계획/거래 링크 |
| ISO 22400-1:2014 / ISO 22400-2:2014 | 제조운영 KPI의 정의·공식·단위·시간 특성의 틀 | 공장 배치 상태 및 라인 KPI 명세. 외부 도로운송 도크 병목 공식으로 인용하지 않음 |

URL:
- MMOG/LE: https://www.odette.org/mmog ; AIAG v6 안내 https://china.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline
- LK03 원문: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf
- LK02/LK03/OM46 카탈로그: https://www.odette.org/resources/planning-and-performance
- OM41: https://www.odette.org/news/story/publication-of-iftsta-message ; https://www.odette.org/resources/technologies
- GS1 EPCIS: https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/
- ISO 22400-1: https://www.iso.org/standard/56847.html ; ISO 22400-2: https://www.iso.org/standard/54497.html

ISO/IEC/SEMI/VDI/ASTM/SAE 문서 중 이 자동차 인바운드 문제에 대해 빈 복귀 제거 시의 보편 도크 혼잡 효과, 허용 도크 이용률, 트레일러 비율을 직접 규정하는 공개 표준: **not found**. 직접 관련성 있는 Odette/AIAG 및 OEM 요구를 우선한다. 2026년 ISO 22400-2 개정안은 발행 완료 표준으로 사용하지 않았다.

### 6.2 첫 계측은 방문과 자원의 연결이다

(P) 한 번의 계측 변경으로 아래 최소 데이터를 수집한다. 실제 배차 의사결정은 변경하지 않는다. 모든 이벤트에 seed, arm, event_tick, 순서번호, 관련 자원 ID를 넣는다. 시간은 30초 정수 tick로 저장하고 보고 단계에서 120으로 나누어 h로 변환한다. 비즈니스 이벤트의 구조는 GS1과 Odette에서, 방문의 도착/작업시작/종료 계측은 MLIT에서, vehicle/shipment work-assignment 시간 분류는 Oracle에서 근거를 얻었다. 이는 정확한 EPCIS/OM41 메시지 적합성 인증이 아니라 내부 데이터 설계다.

| 로그 묶음 | 기록할 필드/이벤트 | 구분할 것 |
|---|---|---|
| 배차 | decision_id, vehicle_id, candidates, selected/rejected reason, pickup/delivery node, 예상 소요, slot feasibility, due, 준비 및 수량 | 가까운 후보 편향, 예약충돌, 조립 긴급도, 차량 위치 |
| 화물 준비 | order/release, component_id, qty_requested, qty_ready, production_finish, packing/staging_ready, ready_confirmed, pickup_time | 생산·포장 미준비 vs 준비 후 미픽업 |
| 방문 | visit_id, shipment_id, vehicle_id, trailer_id(있다면), node, dock_group, 예약 start/end, ETA, 도착, gate-in, queue entry, service start/end, gate-out | 순수 대기/문서/서비스/휴식, 조기 도착, 예약 준수 |
| 도크/인력 | door_id, compatible_load_types, calendar, busy start/end, crew/forklift availability, idle reason, blocked reason | 가용 도크 부족 vs 자재/인력/하역공간 부족 |
| 조립 | order_id, batch, BOM, shortage item, shortage start/end, actual material receipt, line free, batch start/finish | 실제 생산 가능한 부품 세트 부족, 다른 라인 정지 사유 |
| 야드 | trailer drop/hook, trailer status, yard slot, spotter task, unload, inventory receipt | 차량 대기와 트레일러 대기 분리 |

관련 출처: https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://www.odette.org/news/story/publication-of-iftsta-message ; https://www.revised-logistics-act-portal.mlit.go.jp/method/ ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/asset_mgt/resource/lnm_work_assignment.htm ; https://docs.oracle.com/cd/E26401_01/doc.122/e53453/T632044T632632.htm

부품 재고가 현재 (plant,item) 수량으로만 관리되는 내부 설계를 감안한다. 배송이 특정 배치의 특정 물리 로트에 직접 소비되었다고 주장할 수 없으므로, 품목별 수량 수지 및 가상 배정/부족 변화로만 귀속한다. 배송 후 부족 해소는 인과 확인이 아니라 후보 표시이며, 상태 분기 재실행으로 검증해야 한다(P).

### 6.3 유한 기간의 정확한 대기 수지

(P) 기간 [0,T]에 방문 i가 큐에 들어간 tick Q_i와 서비스 시작 B_i를 기록한다. 종료 전에 시작하지 않은 방문은 B_i=+∞로 두고, 초기 대기열 방문은 Q_i가 0 이전일 수 있게 한다.

$$
W_{\rm clipped}=\sum_i\left[\min(B_i,T)-\max(Q_i,0)\right]_+,
\qquad
\overline L_q=\frac{1}{T}\sum_{t=0}^{T-1}L_q(t)\Delta t.
$$

적절한 동일 이벤트 경계에서 $W_{\rm clipped}=\sum_t L_q(t)\Delta t$가 성립한다. 즉 오른쪽 경계의 미처리 차량도 빠뜨리지 않는 수지 검사다. 단위는 차량·tick. 첫 식은 관측기간에서 잘린 실제 대기이며, 종료 전 처리된 방문만의 평균 대기와 다르다. 보고 시 완료 방문 N, 기간 말 미완료 큐 N_end, 미완료 대기 노출을 함께 적는다. 이것은 기존 일반 보고서의 정상상태 Little 관계를 실제 유한 기간의 로그에 적용한 직접적인 수학적 수지(P)이며 표준의 공식이 아니다.

차량시간은 모든 상태로 배타적으로 분해하여 합이 관측시간과 일치해야 한다. 중복 계측되는 dock occupancy와 vehicle occupancy는 각기 다른 자원의 장부에서 합산한다. 트럭의 queue 시간과 도크의 busy 시간이 동시에 발생해도 그 자체가 오류는 아니다.

### 6.4 현장형 병목 판별표

| 가능한 구속 자원 | 가장 먼저 볼 동시 증거 | 반대 증거 / 확인 실험(P) |
|---|---|---|
| 도로 차량/운전자 | 준비되고 도크 슬롯도 있는 화물이 운송 가능 차량을 기다림; 지역별 도달 가능차량 부족 | 배차 가능한 차량이 충분한데 대기한다면 정책 제약 확인; +1 차량을 별도 시험 |
| 출고 도크 | 차량이 준비 완료된 화물 앞에서 대기하고 호환 도크·인력이 계속 점유 | 도크 문이 비었는데 화물이 준비되지 않으면 자재 원인; +1 호환 도크 또는 인력 용량 완화 |
| 입고 도크 | 입고 대기 중인 조립 필요 부품이 존재, 호환 하역 자원 점유 | 문이 비었으나 입고 공간이 가득 차거나 인력이 없으면 해당 자원 원인; 도어 추가만으로는 해결 안 됨 |
| 자재 준비 | 계획된 픽업에 화물 부족; 도크/트럭이 대기 또는 다른 화물을 운송 | 실제 ready인 화물이 방치되면 배차 문제; readiness 개선 반사실 |
| 배차 불균형 | 한 지역에 도착 밀집, 다른 지역의 준비 완료 긴급화물 미픽업; 도어 예약 충돌 | 시간창·종료 위치 고려 배차와 paired 비교 |
| 트레일러/야드 | 도로 차량이 빈 트레일러를 못 구하거나 야드 포화, spotter 작업 밀림 | 도크 능력 또는 필요 부품 우선 호출이 문제인지 분리; 풀/spotter/야드 개입 |

표는 위 실무 문서로부터 구성한 진단 설계(P)다. 일반 보고서의 평균 active period 방법 자체를 새 표준으로 제시하지 않는다. ISO 22400은 제조 KPI의 체계를 제시하지만 네트워크의 실제 한계자원을 자동 판정해 주지 않는다. 우리 판에서는 자원별 기다리는 이유를 배타적 단일 원인으로 단정하기보다 동시 원인 플래그 및 최초 원인을 저장한다. 자재 미준비 때문에 차량이 빈 도크 앞에 정차한 경우에 도크 병목으로 표시하지 않도록 하는 것이 중요하다.

## 7. 납품 KPI와 비용 장부: 업계 기준으로 보면 trips 증가는 목표가 아니다

### 7.1 납품 정확도와 우리 작지 정시율의 분모는 다르다

Odette/AIAG LK03(v2.01, May 2020), §§2.1 및 Appendix A는 자동차 납품의 품목별 예정 수량·시간대에 실제 수량·시간이 맞는지를 평가한다. 정시 판단의 인도 경계는 계약상의 인도조건을 따른다. 예를 들어 고객 입고 시점을 평가하는 조건과 출하 시점을 평가하는 조건이 다를 수 있다. 무요구·무납품 기간은 측정에서 제외하며, 기존 미납/초과 납품을 만회한 기간도 원칙적으로 정확한 기간으로 분류하지 않는다. VMI 등은 별도 방식이 필요하다. 출처 원문 pp.10–12, 20–22: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

원문의 기간 집계식(기호만 바꾸어 표기):

$$
DA=100\frac{\sum_{(k,h)\in M}\mathbf1\{\text{accurate}(k,h)\}}{|M|}.
$$

k: 품번(필요시 공급자–수요자 구간 추가), h: 계약으로 정한 시간대(일, 교대, 시간 등), M: 측정 대상 품번×시간대의 집합. accurate는 합의된 수량 및 시간에 부합하고 이전 기간의 미납/초과 등 관련 조건을 충족하는 경우. 허용 오차나 예외는 계약에 따른다. 원문에는 개별 납품 또는 sequence를 이용한 예제도 있다. 이는 작지 완료의 OTIF와 동일 공식이 아니다.

ASCM SCOR Digital Standard, RL.1.1 Perfect Customer Order Fulfillment(온라인 정의)는 완전 수량, 약속한 시점/장소/고객, 문서, 상태를 함께 충족하는 주문의 비율을 정의한다. https://scor.ascm.org/performance/reliability/RL.1.1
SCOR의 지표도 우리의 생산 작지와 분모가 다르다. 우리 판의 OTIF 이름은 유지하더라도 의미를 명시하고 외부 납품 KPI라고 표시하지 않는다(P).

(P) 판의 최소 계기판:
- 현행 작지 정시율 = 기한이 기간 안에 속하며 기한까지 완료된 작지 수 / 해당 기한 작지 전체 수. 기한 내 미완료는 분모에 포함하되 분자에는 포함하지 않는다.
- 실제 부품 납품 정확도 = 확정 수량·시간창에 맞은 품목별 공급 요구의 비율. LK03 전체 규칙을 구현하지 않았다면 'LK03-inspired'로 표시한다.
- 차량 생산성 = 실제 납품 물량/차량·h, loaded km/차량·h, 납품 건수/차량·h를 각각 보고한다.
- 조립 물류 성과 = 조립행 실제 입고 부품 수량, 부족 BOM의 감소량, 조립 완료 수량, 자재부족 정지 tick, 공급 지연 노출.
- 계약 예외와 계획 변경: 원래 약속과 수정 약속을 모두 보존하고 원인과 변경시각을 기록한다.

납품 횟수의 상류 +172%가 동일 수량 증가나 조립 가치 증가를 뜻하지 않는 이유다. 팔레트와 부품 수량, 과잉 입고, 미납 품목, 조립 투입가능시점까지 함께 본다.

### 7.2 비용의 비교 가능한 경계

ATRI 2025 Operational Costs of Trucking(2025-07-01 발표, C)은 미국 트럭 운행의 2024년 평균 비용을 USD 2.260/mile, 연료 제외 USD 1.779/mile로 보고한다. https://truckingresearch.org/2025/07/new-atri-report-shows-trucking-profitability-severly-squeezed-by-high-costs-low-rates/
ATRI 2026 발표(2026-07-15, 2025 데이터)는 USD 2.336/mile, 연료 제외 USD 1.854/mile이다. https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/

이는 거리당 운행원가 벤치마크이지 도크 대기 1시간의 기회비용이나 Leipzig의 원화/비용단위 계수가 아니다. our truck wages/depreciation/fuel과 이 평균 운송비를 모두 더하면 중복 계상될 수 있다(P). 자동차 실제 라인 정지 단가, 조립 지각 단가 및 해당 공장 계약 detention 단가: **not found**.

현행 판의 종료 시 미완료 작지에 지각 비용이 0이라는 문제는 기존 일반 보고서에 이미 있다. 이 보고서에서는 새로운 계약 또는 벌점을 임의 채택하지 않는다. 정책 진단용으로 종료 시 미완료 기한초과 노출

$$
E_{\rm open}(T)=\sum_{i\in open(T)}q_i\max(0,T-d_i)
$$

를 별도로 기록한다(q_i: 작지 수량, T,d_i: tick, E_open: 수량·tick). 기존 닫힌 작지 지각 비용 및 OTIF와 함께 제시하고, 최종 장부 변경은 별도 판정 대상으로 둔다. Odette의 이전 기간 backlog까지 고려하는 실무 KPI는 미납을 숨기지 말아야 한다는 방향의 별도 근거다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

## 8. 실행 순서: 무엇을 먼저 측정하고 어떤 실험으로 확정할 것인가

(P) Phase A – 행동을 바꾸지 않는 계측부터. 기존 depot-return / stay-after-tour 15개 시드 짝에 적용. 각 팔의 외생 난수 및 동일 판 경계를 유지한다. 기존 결과와 같은 이벤트·장부가 재현되는지 확인하고 계측이 행동을 바꾸지 않았는지 검증한다.

1. 전체 차량시간 수지 및 공차 km를 먼저 대조한다. 사라진 허브복귀 시간이 어디로 갔는지 차량·h를 표시한다.
2. 모든 픽업/납품 도크의 방문 수, 방문당 대기 p50/p90/p95 및 종료 시 미처리 수, 실제 서비스시간, 시간대별 용량/작업량을 확인한다. 방문/트립/배송의 분모를 분리한다.
3. ready-to-pickup 노출, 물량 부족에 의한 대기, 도크 대기, 차량 없음, 정책상 후보 탈락을 노드별·시간대별로 비교한다.
4. 조립 부족 품번과 조립행 준비완료 화물의 관계를 확인하고 상류 물량의 절대 증가량, 기준 재고 대비 초과량 및 실제 입고량을 집계한다.

Phase B – 개입을 단독으로 검증. 다음 팔은 실제 권고 수치가 아니라 인과 진단을 위한 개입 설계다.

| 팔(모두 stay-after-tour 대비) | 고정할 것 | 판정할 것 |
|---|---|---|
| B1: +1 차량 | 도크·ready·배차규칙 | 차량 한계효과 |
| B2: 혼잡 위치의 호환 도어/인력 +1 | 차량·ready·배차 | 도크 한계효과; 도어만 늘려 인력이 같은 경우도 따로 |
| B3: readiness 지연 완화 | 외부 수요·수량, 차량·도크 | 준비 지연의 영향; 공급능력/비용을 무시한 진단용 반사실은 현장 정책과 구분 |
| B4: 예약 및 ETA 재배치 | 총 도크 서비스능력 | 혼잡을 다른 장소로 옮긴 것인지, 실제 조립 서비스 개선인지 |
| B5: 2개 작업 연결 + 조립 위험 고려 + 선택적 reposition | 트럭 수·도크 용량 | 가까운 ready 후보 편향 및 위치 제약 효과 |
| B6: 특정 레인의 drop-and-hook | 도크 능력, 자재 생산량; 추가 trailer/yard 비용 명시 | 도로차량과 도크 서비스 분리의 효과 |

위 개입의 산업적 동기는 Oracle의 자원 제한/재배치, SAP의 도크 예약, Mercedes-Benz의 준비시간·하역 계약, Kaleris의 야드 사례다. 실제 실험 수치나 가중치에는 표준이 없다. 후보 위치는 계측에서 수요 대기와 실제 자원 포화가 함께 관측된 지점으로 선택하고, 결과를 보고 선정하는 편향을 방지하도록 선정 규칙을 먼저 고정한다.

Phase C – 시드 짝마다 아래를 산출한다. 기준 비용이 0이 아닌 경우 상대 차이 $\delta_s=100(C_{1,s}-C_{0,s})/C_{0,s}$, 정시율 차이 $\Delta_s=OTIF_{1,s}-OTIF_{0,s}$(%p)와 생산량·정지·미완료 노출·대기 차이를 함께 보고한다. 동일 시드의 정책 간 차이를 유지하고, 기존 판정 계약의 비용·정시율·법적 위반·막힌 작지 조건을 유지한다. 개입 자체가 물리적으로 불가능하거나 판정 계약을 못 만족하면 채택하지 않는다.

비용이 감소하지 않고 조립 성과도 개선되지 않으면 도크 혼잡을 줄였다는 이유로 채택하지 않는다. 반대로 공차가 소량 늘어도 조립 부족·총비용이 줄고 판정 계약을 만족한다면 선택적 재배치를 금지할 이유는 없다. 정시율과 총 비용의 방향 불일치는 기존 미완료 지각 장부 문제를 함께 진단해야 한다.

## 9. 이 관점의 한계와 추가 확인 대상

- 자동차 개별 공장(Leipzig, Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg)의 실제 비공개 도크별 근무표·계약 처리시간·운송자별 라인 정지 비용 및 실제 트레일러 풀 크기: **not found**. 타 OEM 사례를 판의 특정 공장 실측으로 표기하지 않았다.
- depot-return 제거의 공차 km와 dock waiting을 함께 보고한 대조 현장실험, nearest-ready의 실측 군집화 효과크기, 자동차 공통 서비스시간 분포 및 최적 도크 이용률: **not found**.
- Oracle/SAP/Cargoclix 기능은 기능의 존재를 입증할 뿐 채택 효과나 전 업체 보급률은 입증하지 않는다. Ford/Daimler/SmartHop 등의 숫자는 공개 사례 자체의 보고치이며 통제 실험의 인과 계수가 아니다.
- Mercedes-Benz 및 Eurostat, DHL PDF는 웹에서 해당 본문을 읽었으나 페이지 이미지 조회는 캐시 오류로 실패했다. Odette LK03 및 Penske/Ford, Kaleris/Daimler 핵심 페이지는 이미지로도 확인했다. Oracle continuous move, SAP 일부 도움말, ATRI 일부 페이지의 직접 열기는 캐시/접근 제한으로 실패하여 검색엔진에서 제공한 해당 공식 문서 본문 및 접근 가능한 관련 공식 문서를 사용했다. 미확인 전문의 세부 조항·수치로 확장하지 않았다.
- 본 보고서에 제시한 P 수식, 임시 진단 팔, 이벤트 필드와 용량모형은 프로젝트를 위한 설계 제안이지 국제표준의 조항 또는 검증된 실측 보정치가 아니다. 특히 실제 도크 대기 1.7배의 분모와 trips/방문의 동일성, 차량시간의 분모는 이번 로그를 열어 확인하지 못했다.

## 10. 우리 사례에 대한 권고 → 근거 URL

| 이 관점이 우리 사례에서 바꾸는 것 | 뒷받침 출처 |
|---|---|
| 강제 차량 허브복귀와 화물 집하·통합을 분리한다. 운송을 연결하되 시간·거리·도크 가용성 제약을 둔다. | https://www.penskelogistics.com/pdfs/01_ford_case_study_updated.pdf ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_resource_scheduler.htm |
| 공차 시간·공차 km·빈 용기 적재를 서로 다른 KPI로 측정한다. | https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=1832606267778350 ; https://www.odette.org/resources/process |
| 물량/작업별 도크 서비스시간 및 예약 전후 실제 대기를 별도 계측한다. 30/45/60분은 특정 OEM 처리시간 상한으로만 참고한다. | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/ALD00002454.2025-04.EN.pdf ; https://www.revised-logistics-act-portal.mlit.go.jp/method/ ; https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/practice-freight-order-scheduling |
| 동일 총용량의 도크 예약/ETA 분산 팔을 별도로 시험한다. | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/b01229f30240482f9a1acd4ac553bb8a.html ; https://start.cargoclix.com/2025/10/14/cargoclix-expands-slot-time-slot-management-system-with-dynamic-auto-move-function/ |
| nearest-ready만 비교하지 말고 2건 연결·지역 자원 부족·선택적 재배치 및 도어 충돌을 함께 판단한다. | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_resource_scheduler.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/equip_manager/actions/equipment_repositioning.htm |
| drop-and-hook는 별도 trailer/yard/spotter 자원과 비용으로 모델링한다. 입고 전에는 조립 재고를 증가시키지 않는다. | https://kaleris.com/case-study/daimler-case-study/ ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/special_services_for_planning_equipment.htm ; https://docs.oracle.com/cd/E26401_01/doc.122/e53453/T632044T632632.htm |
| 방문 이벤트와 자재 준비·도크·운송 자원을 연결하고, 미완료 대기 노출까지 합산해 paired 병목 개입을 판정한다. | https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://www.odette.org/news/story/publication-of-iftsta-message ; https://www.revised-logistics-act-portal.mlit.go.jp/method/ ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/asset_mgt/resource/lnm_work_assignment.htm |
| 작지 정시율은 보존하고 품번·시간창·수량 기반 납품 정확도 및 backlog를 별도 표시한다. | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://scor.ascm.org/performance/reliability/RL.1.1 |
