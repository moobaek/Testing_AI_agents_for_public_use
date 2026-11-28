---
id: Q114-webgpt-practice
question_id: Q114
domain: logistics
source: webgpt-practice
title: 빈 차 재배치 — 머무름 · 차고 복귀 · 미리 옮기기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q114 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q114 연구보고서: 자동차 인바운드 물류의 공차 대기·복귀·선제 재배치 — 현장 실무, 표준, 벤더

조사 기준일: 2026-11-29 (한국 시간). 일반 웹 검색, 공식 문서 및 공개 사례 중심. Deep Research 미사용.

## 0. 결론 및 조사 범위

**현장에 가장 가까운 결론은 강제 허브 복귀를 제거하는 것과 공차를 예측 수요지로 이동시키는 것을 서로 다른 개선으로 다루라는 것이다.** 자동차 공급망은 허브를 실제 집하·합배송·시퀀싱·용기 회수에 사용한다. 그러한 업무가 있는 복귀는 불필요한 공차 이동과 같지 않다. 반면 TMS의 연속 운송(continuous moves)에는 투어 중간의 불필요한 차고지 경유를 생략하거나, 복귀 거리·운송 사이 대기시간을 조절하는 실제 설정이 있다. 근거: Oracle OTM 26b https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_continuous_moves.htm ; Kuehne+Nagel Leipzig 자동차 물류 https://newsroom.kuehne-nagel.com/kuehne--nagel-expands-its-service-portfolio-for-automotive-production-logistics-in-leipzig/

다음 세 수준을 구별한다.

| 근거 수준 | 이번 조사에서 확인한 것 | 그 근거로 주장할 수 없는 것 |
|---|---|---|
| 확립된 문서상의 기능·정의 | Oracle 연속 운송의 중간 차고지 생략 및 비용 계수, Google의 출발·종착지 지정, Bosch 공급사 운송 주문 마감, Odette 메시지 유형 | 기능의 존재만으로 비용 절감 또는 보편적 채택을 주장할 수 없다 |
| 실제 운영 및 관행 | BMW Spartanburg의 JIS 호출·재고 가시성·야드, Ford 집하 네트워크, 운송사 연속 운송·공차 연결, 미국·일본·영국의 운송 통계·운영 규칙 | 개별 사례의 성과를 세 가지 공차 정책 중 어느 하나의 인과 효과로 귀속할 수 없다 |
| 미확인·검증할 가설 | TAKT에서 현 위치 대기 대비 예측 재배치의 순생산비용 효과, 보드별 실제 정차 가능점과 수요 예측 품질 | 공개 대조실험 및 원시 데이터가 없으므로 특정 절감률·승자·거리 임계값은 not found |

기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q114/webgpt.md (master, 읽은 blob SHA 84bdf9cd19b6788343eaa2e731f5c8818bffb176). 해당 보고서가 다룬 학술 대기전략, 차량 배분, 확률적 DPDP, 공개 경쟁 데이터, OHT, 종료 시점 지각 보정의 문헌 재서술은 피했다. 이번 편은 OEM·공급사 지침, 업계 표준, 상용 운송관리 시스템, 현장 사례, 공식 운송 통계 및 실제 시스템에 구현할 설정·검증 관점에 집중한다. 기존 보고서와 겹치는 개념은 실험 비교의 일관성을 위해서만 유지한다.

조사 범위: Oracle Transportation Management, SAP TM, Google Route Optimization, Bosch, AIAG/Odette, VDA/VW, ISO, 일본 국토교통성, 영국 DfT, 미국 FMCSA/ATRI, OEM 및 3PL 사례, 현장 적용 논문, 공개 라우팅 엔진. 회사 문서·공식 기관 및 표준 발행자 자료 우선. 일부 문서는 검색 결과의 공식 문서 발췌 또는 공개 카탈로그까지만 확인되었고, 전체 표준 유료 본문, 일부 PDF 그림 및 상세 사례 데이터는 열람되지 않았다. 따라서 미확인 조항 번호나 수치는 추정하지 않는다. 이 보고서는 모든 표준을 전수 검토한 체계적 문헌고찰이 아니며 현장 조사나 시뮬레이션 재실행도 아니다.

## 1. (a) 현장의 의사결정: 공차의 정의보다 운송 의무의 유무가 중요하다

### 1.1 운송 상태 분류

실무에서는 트랙터와 트레일러가 분리될 수 있고, 회수용 빈 용기 자체가 운송 대상일 수 있다. BMW Spartanburg 사례는 트레일러 야드에서 내려놓은 트레일러를 재고 보관 수단으로 활용한다. 현대글로비스는 자동차 부품 JIT/JIS와 물류용기 회수 서비스를 소개한다. 따라서 '차량이 비었다'와 '업무가 없다'를 동일시하면 안 된다. 출처: Christopher Ludwig, 2023-08-21, Automotive Logistics, BMW 인바운드 인터뷰 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; Hyundai Glovis 부품물류 공식 소개 https://www.glovis.net/en/home/business/logistical/parts-logistics

아래는 우리 엔진의 계측 제안이며 외부 표준의 상태 이름을 그대로 인용한 것이 아니다.

| 상태 | 실제 상황 | Q114의 행동 대상? |
|---|---|---|
| LOADED_SERVICE | 부품 또는 회수 용기를 운반하거나 상하차 | 아니오 |
| EMPTY_COMMITTED | 확정 픽업을 향하는 공차 또는 배정된 빈 트레일러 회수 | 아니오. 실제 공차거리에는 반영하되 임무를 변경하지 않음 |
| EMPTY_MANDATORY | 법적·계약적 차고지 귀환, 정비, 교대, 급유, 지정 용기 교환 | 아니오. 공통 운영 제약 |
| IDLE_AVAILABLE | 하역 및 현재 임무 종료, 다음 확정 배정 없음, 운전자·차량 가용 | 예 |
| IDLE_RESERVED | 미래에 실행할 이미 알려진 임무 또는 차량 예약 | 예약을 지키는 범위에서만 가능 |
| EMPTY_SPECULATIVE | 아직 배정되지 않은 예상 수요를 위해 이동 | 예. 공차 비용과 중단·재지시 가능성 기록 |
| PARKED / BREAK | 합법적 대기점 또는 실제 휴식 상태 | 가용 여부를 별도로 판정. 도크 점유와 분리 |

결정 이벤트는 마지막 운송 의무의 완료, 차량 예약 변경·취소, 실제 수요 공개, 재배치 중 안전한 재지시 지점, 정해진 재검토 시점이다. 재검토 시점은 엔진 제안이지 업계 표준값이 아니다. 30초 시뮬레이션 틱마다 모든 차량을 이동시키거나 재지시할 필요는 없다. 이벤트 단위의 의사결정과 물리 상태를 갱신하는 30초 단위를 분리할 수 있다.

| 정책 | 운용 정의 |
|---|---|
| RETURN | 기존 강제 투어 복귀 규칙을 그대로 실행하는 기준. 지정 허브는 실제 지정 허브이며, 강제 복귀 도중 주문 배정 가능 여부도 원래와 동일 |
| STAY | 다음 운송 업무가 배정될 때까지 마지막 하차지 또는 그 인근의 허용된 비도크 대기점에 정차. 불가하면 동일한 공통 예외 규칙 사용 |
| PROACTIVE | 운송 의무가 없는 가용 차량을 현재 대기점·허브·다른 허용점 중 조건부로 배치. 실제 운송 수요의 예약·생성·재고 이동과 분리 |

차고지 종단 복귀(end of shift return), 투어마다 복귀(return after every tour), 빈 트레일러 회수, 다음 주문 연결(deadhead to known pickup)은 네 개의 다른 사건이다. Oracle의 연속 운송 기능은 이미 존재하는 운송들을 연결하고 중간 차고지를 생략할 수 있다는 근거이지, 아직 알려지지 않은 수요를 예측하여 빈 차를 보내는 기능을 입증하지 않는다. 출처: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_continuous_moves.htm

### 1.2 실제 현장은 미래를 얼마나 알고 있는가: Bosch 운송 계약과 호출 메시지

Robert Bosch GmbH, Supplier Logistics Manual, v6, 2024-04, 공급사 물류 지침(특히 pp. 8, 18, 26–27): https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

- 생산 승인 기간은 일반적으로 4주, 자재 승인 기간은 8주로 제시한다. 범위 밖의 예고는 비구속적이다. 이러한 승인 기간이 곧 개별 트럭 픽업 요청의 확정 기간은 아니다.
- 최신 rolling call-off가 이전 자료를 대체하며 운송 중인 물량의 납품일을 변경할 때는 협의가 필요하다.
- LCL/LTL 집하·하역 시간의 일반적 범위는 08:00–16:00이며, FTL 및 milk run 시간은 별도로 조율한다.
- 일반적 운송 주문 마감은 전일 11:00이다. 마감 이후의 변경 또는 이미 물류업체에 발주된 운송의 변경은 통보해야 한다.
- 주문·운송 계획에는 수량, 포장 규격·중량 등 물류 정보가 필요하다. 공급사 귀책 특별 운송도 일반 운송과 다른 관리 대상이다.

이 숫자는 Bosch 공급사 지침의 관행이며 전 OEM의 공통 수치가 아니다. 예컨대 전일 11시 확정 운송이라면 당일에 해당 요청을 모르고 있다가 갑자기 생기는 모델과는 정보 구조가 다르다. 반대로 수주 예고를 실현된 물량으로 간주하면 과대 예측을 만든다. 우리 실험은 다음 정보를 시각별로 분리해야 한다.

| 입력 | 알려지는 순간 | 사용 범위와 단위 |
|---|---|---|
| 계획 예고(forecast) | 실제 메시지 수신 시 | 공급사별 품목·수량(개/포장단위)과 예정 날짜, 버전 |
| 운송 요청·JIT 호출 | 공개·확정 시 | 픽업지, 인도지, 예약 시간창, 수량·포장·적재 호환성 |
| 출하 통지(ASN) | 실제 출하 정보 수신 시 | 실제 출하 및 예상 도착, 발행·수신 시각 |
| 운송 상태·지연 | 상태 통지 수신 시 | 차량·트레일러 위치와 ETA, 상태 시각 |
| 입고 확인 | 실제 입고 처리 시 | 수량, 인도 완료, 검수 상태 |
| 내부 생산 계획 및 재고 | 정책에 제공하도록 승인된 관측 시 | BOM, 현재 재고, 공개된 생산 예정, 공급 부족 위험 |

표의 데이터 항목은 위 Bosch 지침 및 다음 Odette 메시지 자료를 우리 엔진에 매핑한 설계이다. 예고와 확정 업무를 나누는 메시지 구조의 근거: https://www.odette.org/resources/digital-messaging ; https://www.odette.org/resources/process

정책은 시각 t에 이미 수신한 버전만 조회한다. 생성 시각 e, 관측 가능 시각 a, 실제 납기 d는 다른 필드로 둔다. 정보 집합을 F_t = {m : a_m ≤ t}로 정의한다. 수정 메시지는 수신 후에만 효력을 갖는다. 시뮬레이션 안에 미래 주문의 배열이 있어도 정책에는 넘기지 않는다. 이미 알려진 계획을 활용하는 것과 미리 생성된 미래 난수를 훔쳐보는 것은 다르다.

### 1.3 물류 관련 표준과 가이드라인에서 실제로 확인할 수 있는 것

| 문서/발행 기관·연도 | 확인된 역할 | 공차 위치 정책에 주는 의미 |
|---|---|---|
| AIAG/Odette MMOG/LE v6 (2023), 공식 소개 https://www.odette.org/mmognp/mmog_introduction_v6.pdf | 자동차 자재·물류 운영 평가. Full 176개 기준, Basic 96개 기준; 운송 관련 4.4 및 6.6, 역량·추적성·프로세스 관리 | 정책의 추적성과 운영 품질을 평가하는 근거. 모든 투어의 복귀 또는 선제 배치를 지시하는 공개 조항은 not found |
| Odette Digital Messaging 카탈로그 (2025 버전 자료, 2026-02 공개 표시) https://www.odette.org/resources/digital-messaging | JM01 DELFOR(예고), JM02 DELJIT(JIT 지시), JM03 DESADV(출하 통지), JM05 RECADV(입고 통지) | 계획·호출·실적을 분리할 수 있는 데이터 계약 |
| Odette Process/Logistics 자료 https://www.odette.org/resources/process | 포장관리 LG14, 운송 주문 OM30–33, 운송 상태 OM41/42 관련 카탈로그 | 주문과 진행 상황의 구별 및 회수 용기 계측. 세부 전문 필드는 원문을 별도 확인해야 함 |
| VDA 4939/4994 및 VW 공급사 EDI 안내 https://www.vwgroup-supply.com/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_37.html | VW 안내에서 물류 서비스 제공자의 운송 문서 VDA 4939 및 글로벌 운송 라벨 VDA 4994 적용 안내, VDA 4987 출하 통지 관련 자료 | 실물 운송·식별 기록의 근거. 라벨을 부착했다고 공차가 예측 배치되는 것은 아님 |
| ISO 14083:2023, ISO 공식 초록 https://www.iso.org/standard/78864.html ; Smart Freight Centre GLEC https://smartfreightcentre.org/page/glec | 운송 사슬 온실가스 배출량 정량화·보고 방법, GLEC 구현 가이드 | 공차 정책의 배출량을 별도 평가할 수 있음. 경제적 최적 위치나 의무 복귀 횟수를 정하지 않음 |

MMOG/LE의 기준 가중치(F1/F2/F3)는 성숙도/중요도 평가용이며 시뮬레이션 비용 가중치가 아니다. 전체 평가표는 라이선스가 있는 상품으로 제공된다: https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now . ISO 14083 전체 본문 및 관련 상세 배출 할당 절차를 본 보고서에서 확인하지 못했으므로 ISO 적합 산정식을 임의 작성하지 않는다.

IEC, SEMI, VDI, ASTM, SAE, ISO 및 VDA 범위에서 자동차 도로 인바운드의 유휴 공차에 대해 RETURN/STAY/PROACTIVE를 직접 비교하여 특정 정책을 요구하는 표준·보편적 임계거리: **not found**. 이는 그러한 문서가 절대 존재하지 않는다는 전수검색 결론이 아니다. 공장 내 AGV의 대기 위치 지침을 외부 도로 트럭의 운전자·주차·시간창 문제에 그대로 적용하지 않는다.

## 2. (b) 실제 TMS의 레버와 우리 시뮬레이터의 계산식

### 2.1 Oracle OTM: Continuous Moves (연속 운송)

Oracle, Transportation Management Cloud 26b, OTM Online Help, Logic Configuration – Continuous Moves:
https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_continuous_moves.htm

| 벤더 설정 | 공식 문서 내용 | TAKT 대응 레버 |
|---|---|---|
| CM SKIP DEPOTS WITHIN TOUR | 기본 FALSE. TRUE면 depot 기능을 사용하는 투어에서 프로파일에 지정된 첫 출발 및 마지막 차고지 외 중간 차고지 경유 생략 | 중간 복귀 생략. 종단 귀환 및 실제 집하 업무까지 제거하지 않음 |
| CM RETURN DISTANCE COST FACTOR | 기본 0. 높이면 투어의 종료점이 초기 출발점에 가까운 투어를 선호. 투어 구성 시 비용에만 사용되며 운송·운전자 비용으로 별도 보존되지 않음 | 복귀 친화도에 대한 계획 점수. 실제 지출 장부에 가산하면 안 됨 |
| CM WAIT TIME PENALTY | 0–100 범위, 기본 0. 연결 운송 사이 긴 대기 억제 | 대기 회피 점수. 비용/틱으로 환산하는 공식은 not found |
| CM COST TOLERANCE IN MERGE ALGORITHM | 기본 0. 병합의 비용상 이익이 없는 경우 허용하지 않음. 양수는 거리 기반에서 불리한 병합의 허용 폭 | 무조건 연결하지 않는 경제적 승인 문턱 |
| CM DISCOUNT PERCENTAGE | 0–100%, 기본 10%. 공통 거리의 할인 관련 값 | 운임 계약 할인과 물리 비용 절감의 분리 |

Oracle 문서는 이미 계획된 shipment의 연결에 관한 것이다. 우리 실험에서 다음 주문을 알고 있는 공차 접근의 점수와 미래 예상 주문을 향한 사전 이동의 점수를 동일한 기능이라고 부르지 않는다.

Oracle, 26b, Bulk Plan Tuning – Continuous Moves Logic:
https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/bulk_plan_manager/solution_quality_tuning/bulk_plan_tuning_continuous_moves_logic.htm

설명된 방법은 분리 운송과 결합 운송의 비용 차이에 기초한 savings, concurrent savings, insertion, 2/3-opt, enumeration 및 MIP column generation 등이다. 문서가 제시하는 튜닝 예시는 아래와 같다(해당 세부 페이지는 공식 검색 발췌도 사용, 모든 설정의 전체 내부 목적함수는 not found).

| 항목 | Oracle 문서의 권고 예시 | 30초 틱/거리 환산 |
|---|---:|---:|
| CM MAX DISTANCE BETWEEN SHIPMENTS | 200 mi | 약 321.87 km |
| CM MAX DURATION BETWEEN SHIPMENTS | 5 h | 600틱 |
| CM MAX DURATION OF TOUR | 2 days | 5,760틱 |
| 최대 연결 shipment 수 | 4 | 건수 |
| 완전 열거 대상 규모 권고 | 30 shipments | 건수 |

이 수치는 자동차 공장의 실측 분포가 아니라 상용 제품의 튜닝 예시다. 특히 수십 km 규모 JIS 운송에 200 mi를 그대로 넣는 것은 근거가 없다. 제품의 heuristic 설정과 우리 보드의 거리·시간 제약을 별도 저장한다.

Oracle의 연속 운송 정의와 empty leg 비용 배분: https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/shipment_manager/continmv_shipmnt.htm ; 요율 조건 및 장비 호환성: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/rate_manager/cm_rule_data.htm

확정된 두 운송 a,b의 비용 절감은 비교용으로 다음과 같이 정규화할 수 있다.

$$S_{a,b}=C(a)+C(b)-C(a\oplus b).$$

C(a), C(b): 각각 독립 실행 시 동일 비용 경계에서 계산한 총 운송비(비용 단위); C(a⊕b): 연결 운송의 실제 빈 접근거리·대기·서비스 및 귀환 제약을 포함한 비용. 양수 S는 결합 이점이다. 이는 위 Oracle savings 개념을 우리 표기로 옮긴 것이며 Oracle의 비공개 세부 비용 엔진을 복제한 식은 아니다.

특히 허브를 경유하는 빈 이동이 두 shipment 비용에 각각 배분되어 있더라도 실물 이동은 한 번만 발생한다. 우리 원장은 차량 이벤트로부터 비용을 단 한 번 계상한다. 계획 알고리즘 점수와 운임 송장 배분값은 진단 자료로 별도 기록한다.

### 2.2 SAP TM: 상업적 연속 운송 할인은 실제 절약한 연료가 아니다

SAP, S/4HANA Transportation Management, Continuous Moves Discount, 공식 도움말:
https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/85669bd1f1ae4bb19699f24ff9614728.html?version=latest

문서의 계산 예시: 원래 운임 1,000 및 2,000에 각각 10%, 20% 할인 적용. 조정된 운임 900 및 1,600, 합계 2,500. 원래 합계 3,000과 비교해 500의 상업적 할인이다. 이 값은 운송차량의 실제 거리 또는 인건비 절감의 실측값이 아니다.

$$C_{\rm invoice}=\sum_i R_i(1-\delta_i).$$

R_i는 원래 운임(화폐 단위), δ_i는 할인율(무차원). 위 예시의 계산식을 정리한 것이다. 자가 운송을 모델링한 TAKT의 임금·연료·감가 비용과 계약 운임을 동시에 계상하면 중복이 될 수 있다. 실험 중 비용 모드(자가차량 실물비용 또는 외주운임)를 고정한다.

SAP의 triangulation 기능 자료에는 빈 컨테이너/철도차량 공급·반환 연결이 설명된다. 일반 도로 트레일러의 공차 예측 배치와 동일한 기능으로 간주할 수 없다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/3b9c73535edfe047e10000000a441470.html

### 2.3 Google Route Optimization: 종착지 생략은 실제 선택 가능한 계약이다

Google Maps Platform, Route Optimization API, Vehicle 및 ShipmentRoute 문서(온라인, 버전 고정일 not found):
https://developers.google.com/maps/documentation/route-optimization/reference/rpc/google.maps.routeoptimization.v1
https://developers.google.com/maps/documentation/route-optimization/parameter-list
https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentRoute?hl=en

차량의 종료 위치를 주지 않으면 마지막 서비스 지점에서 끝나는 열린 경로를 표현할 수 있다. 반대로 종료 위치 지정은 차고지 귀환 같은 계약을 모델링한다. 출발 위치를 생략하면 첫 방문지에서 출발하는 것으로 간주될 수 있으므로, 실제 현재 위치에서 접근하는 공차거리를 삭제하면 안 된다. usedIfRouteIsEmpty는 작업이 없는 차량에도 출발점에서 종료점까지의 이동을 모델에 포함할지를 제어한다. 거리·총 운용시간·주행시간·고정비·휴식 및 시간창 설정과 별도 경로 지표가 제공된다.

다음은 비용 구성요소의 관계를 나타내는 우리 표기이다.

$$C_v=c_{\rm km}D_v+c_{\rm h}T_v+c_{\rm drive}T^{\rm drive}_v+c_{\rm fixed}I_v.$$

D_v: 총 거리(km); T_v: 전체 운용시간(h); T^drive_v: 주행시간(h); I_v: 계약에 따른 차량 사용 지시변수; c_km: 거리당 비용(화폐/km), c_h와 c_drive: 시간당 비용(화폐/h), c_fixed: 고정비(화폐). 실제 비용 항목에 따라 서로 중복되지 않도록 계수를 설정한다. 특히 고정 임금은 차량을 재배치한다고 반드시 줄지 않는다.

이 문서는 열린 경로와 닫힌 경로가 제품 모델에서 별도로 지정 가능하다는 강한 근거다. 사용자가 제공하지 않은 미래 주문의 확률분포를 자동 학습하고 공차 위치를 찾아준다는 증거는 아니다. 문서상의 API 호출과 실제 현장 전체 정책 검증을 구분한다.

### 2.4 현장형 선제 배치의 최소 구현: 예고, 공차 연결, 승인 게이트

공차를 이동시키는 후보가 있다고 해서 이동부터 할 필요는 없다. 현장에 친화적인 첫 구현은 다음 순서를 따르는 것이다(자체 제안). 근거는 운송 확정·변경 통제의 Bosch 문서, 연속 운송 제약의 Oracle 문서 및 4.4절 실제 예측 운영 사례다.

1. 이미 확정·배정 가능한 작업은 기존 dispatch로 처리하고 해당 차량은 대상에서 제외한다.
2. 허브의 실제 기능이 필요한 작업 또는 교대/휴식/장비 제약은 공통 의무로 처리한다.
3. 유휴 차량별 허용된 정차점 후보(현재 위치 포함)를 생성한다. 차량 및 정차점의 허용 용량을 공동으로 점검한다.
4. 공개된 예고의 시각·신뢰도 및 상류 출하 가능성을 적용하여 각 후보의 기대 이익을 계산한다.
5. 현재 위치 대기보다 예상 순이익이 충분히 양수인 경우에만 이동한다. 이동 중 신규 확정 수요를 수신하면 동일한 재지시 규칙으로 재판정한다.

간단한 승인식은 다음과 같다. A는 STAY, B는 허용점 j로 선제 이동하는 행동이다.

$$G_j=\sum_s p_s\big[L_s(A)-L_s(B)\big]-\big[M(B)-M(A)\big]-K_j.$$

s: 의사결정 시점에 만들 수 있는 수요·교통·출하 시나리오, p_s: 조건부 확률(합계 1); L_s: 구간 내 생산 정지·지각 및 관련 미래 운송/혼잡의 비용(비용 단위); M: 즉시 공차 이동의 증분 비용(비용 단위); K_j: 주차·재지시·잠긴 운송 의무 등 L과 M에 포함하지 않은 추가 기회비용(비용 단위). 중복 없이 항목을 분리해야 한다. 양수 G_j가 충분한 후보만 배치하고, 모든 후보가 비양수이면 STAY. 추정 오차가 큰 경우 보수적 여유 η≥0을 두어 G_j>η를 승인 조건으로 사용할 수 있다.

한 예상 수요에 대한 단순화: 수요 발생 시 이동비 제외 순이익 b>0, 미발생 시 추가 손실 w≥0, 즉시 이동비 m≥0이면

$$G=p b-(1-p)w-m,\qquad p>\frac{m+w}{b+w}.$$

b,w,m은 동일 화폐 단위, p는 발생 확률이다. 이는 자체 유도한 손익분기 식이며 실제 현장 표준의 숫자가 아니다. b+w=0이면 확률 문턱을 사용하지 않고 직접 순이익을 비교한다. 보통 실제 수요가 확정되기 전에는 p=1로 두지 않는다. 한 차가 복수의 예상 주문을 커버할 수 있는 경우와 여러 차가 한 공급사로 몰리는 경우는 독립적인 차량별 이익을 단순 합산할 수 없다. 공동 후보 검증이 필요하다.

Bosch·Oracle에서 이 특정 식 또는 b,w,m,p의 자동차 인바운드 표준 계수: **not found**.
근거가 되는 운영 제약 및 실무 비교: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_continuous_moves.htm ; https://www.optimaldynamics.com/resource/a-data-driven-approach-to-reducing-exceptions

## 3. (c) 실제 운영에서 쓰는 수치 및 전이 범위

### 3.1 법규와 운영 정책: 돌아와야 하는 경우와 돌아올 필요가 없는 경우

미국 FMCSA, Hours of Service 요약 및 국경 운전자 안내:
https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations
https://www.fmcsa.dot.gov/international-programs/hours-service-requirements-cross-border-drivers

일반 화물 운전자 규칙에서 10시간 연속 휴식 후 최대 11시간 운전, 14시간 운용 창, 누적 8시간 운전 이후의 30분 휴식 조건을 별도 검사한다. short-haul 예외의 요건은 통상 근무 신고 위치로 복귀하고 14시간 내 종료하며 150 air-mile 반경 내에서 운용하는 것 등을 포함한다. 이는 각 투어에서 반드시 허브 복귀하라는 규칙이 아니다. air-mile은 도로 주행거리와 같지 않다. 예외 적용의 실제 여부는 운전자와 계약 조건을 확인해야 한다. 30초 틱으로 환산하면 10h=1,200, 11h=1,320, 14h=1,680, 8h=960, 30min=60이다. 모두 시간 환산이지 보드 기본값 변경 권고가 아니다.

기존 유럽 규칙은 기존 조사 및 프로젝트가 이미 다룬다. 법령 원문: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 본편의 비교에서는 현재 엔진의 운전자 제약을 전 팔에 고정하고, 지역별 법규를 새로 구현한 실험은 별도 버전으로 한다. 실제 미국의 short-haul 예외 여부 및 지정된 독일·체코·일본·한국 보드의 업체별 운전 계약, 개별 시설의 귀환 의무: not found.

### 3.2 일본 물류 정책: 대기 시간과 하역 시간의 구별

일본 국토교통성, 개정 물류법 포털 및 산정방법:
https://www.revised-logistics-act-portal.mlit.go.jp/
https://www.revised-logistics-act-portal.mlit.go.jp/method/

공식 정책은 연간 구속시간 125시간 감축, 1회 운행당 하주 대기 및 하역 등 시간 합계 2시간 이내, 한 인도/인수당 1시간 이내를 목표로 제시한다. 전체 적재효율 44%, 절반 이상의 차량에서 50%라는 정책 목표도 있다. 이는 일본 정책상의 목표이며 Toyota Mikawa의 실제 도크 SLA, 모든 차량의 법적 절대 상한 또는 실제 서비스 시간 분포가 아니다. 적재효율의 정책 정의를 공차거리율과 동일하게 해석하지 않는다. 방법 문서는 일찍/늦게 도착한 경우의 하주 귀책 시간 등 실제 정차와 관리용 집계의 차이도 설명한다.

국토교통성의 승무 기록 안내: 차량 총중량 8t 이상 또는 최대적재량 5t 이상 등의 해당 대형차에 대해 하주 사유의 30분 이상 대기 시 도착·출발, 상하차 시작·종료 등 기록 요건을 제시한다. https://www.mlit.go.jp/jidosha/jidosha_fr4_000026.html

2026-07-10 발표, 국토교통성의 2025년도 트럭 운송 실태 조사(2025년 4–8월 조사 대상의 일반적 운행): 1회 운행의 평균 구속시간 10시간 13분, 하주 대기·하역 및 부수 작업 합계 2시간 02분, 이전 조사와 비교해 구속시간 1시간 16분 단축. https://www.mlit.go.jp/report/press/tokatsu02_hh_000084.html

30초 틱 변환: 2시간=240틱, 1시간=120틱, 30분=60틱, 2시간 02분=244틱. 244틱을 개별 공장 도크 처리시간으로 넣으면 안 된다. 운행 단위 합계이며 작업과 대기가 섞여 있다.

우리 제안: 다음 시각을 각각 계측한다. gate 도착 t_g, 예약 허용 시작 t_a, 작업 시작 t_s, 종료 t_e, 출차 t_x. 모든 값은 틱이다.

$$W_{\rm physical}=[t_s-t_g]_+,\quad H_{\rm service}=[t_e-t_s]_+,\quad W_{\rm post}=[t_x-t_e]_+.$$

추가적으로 예약 시간보다 일찍 도착한 시간과 하주 귀책 대기를 별도 기록한다. 귀책 기준은 실제 계약 및 해당 정부 산정 방법을 구현해야 하며, 단순히 max(t_g,t_a)를 적용하면 모든 예외가 반영된다고 주장하지 않는다. 공차 대기 주차와 도크 대기를 구별하여 선제 배치가 도크 병목을 만드는지를 판정한다.

### 3.3 미국 운송사 실제 비용과 detention

American Transportation Research Institute (ATRI), 2024-09 공개, Research on Truck Driver Detention:
https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/

2023년 조사에서 2시간을 초과하는 detention이 정차의 39.3%에서 발생했고, 운전자당 연 117–209시간의 detention(운송 업종별 차이)을 보고했다. 조사에 참여한 운송사 94.5%가 detention을 청구하지만 실제 지불되는 송장은 절반 미만이라고 설명한다. 이는 미국 운송 전반 조사이며 자동차 인바운드의 실제 도크 시간 확률로 직접 사용할 수 없다. 실제 차량 대기 비용과 계약상 회수 금액도 별개다.

ATRI, 2025-07 및 2026-07 발행, Operational Costs of Trucking 보도자료:
https://truckingresearch.org/2025/07/new-atri-report-shows-trucking-profitability-severly-squeezed-by-high-costs-low-rates/
https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/

| 조사 대상 연도 | 전체 평균 운영비(USD/mile) | 연료 제외(USD/mile) |
|---|---:|---:|
| 2024 | 2.260 | 1.779 |
| 2025 | 2.336 | 1.854 |

출처는 위 ATRI 연도별 공개 결과. 전체 평균 운영비는 거리 기준 집계로 시간비용·고정비 등이 섞여 있으므로 추가 공차 1km의 한계비용으로 사용할 수 없다. 평균 비용을 공차거리로 곱한 뒤 이미 부과된 운전자 임금이나 감가를 다시 넣으면 중복이다. BMW/Škoda/Toyota/Hyundai 전용 운송의 실제 연료·임금·감가 단가 및 공차 한계비용: not found.

### 3.4 영국 공차거리: 분모가 명확한 외부 대조 자료

UK Department for Transport, Domestic road freight statistics, April 2025 to March 2026:
https://www.gov.uk/government/statistics/domestic-road-freight-statistics-april-2025-to-march-2026/domestic-road-freight-statistics-united-kingdom-april-2025-to-march-2026
원표: https://www.gov.uk/government/statistical-data-sets/domestic-road-freight-activity-rfs01

2026년 3월까지 12개월 동안 총 18,975백만 km 중 5,714백만 km의 공차 이동, 반올림해 30%. 전년 3월까지 12개월은 31%. 공개된 분기 수치의 예: 2025년 1분기 33%, 4분기 27%, 2026년 1분기 28%. 출처의 영국 조사 대상 화물 운송 집계이며 BMW 공장별 목표가 아니다.

$$R_{\rm empty,km}=100\frac{\sum_v D_{v,empty}}{\sum_v D_{v,all}}.$$

D는 km, 분모는 전체 주행거리이다. 0 km 운행에서는 NA로 처리한다. 같은 차량을 시간 기준으로 계측한 공차 차량틱 비율과는 다르다. 분리해서 공개하면 도로 운송 통계와 비교 가능한 정의를 얻는다. 공차율이 낮아져도 운행 총량이 급증하면 공차 절대거리는 증가할 수 있으므로 분자와 분모도 보고한다. DfT 원표의 RFS0117은 적재/공차/전체 거리, RFS0125는 공차 및 적재 관련 차량 분류, RFS0126은 사업/차량 분류를 제공한다. 2021년 3분기 조사 방법 변경 전후의 장기 추세도 주의가 필요하다.

## 4. 산업 실제 사례와 학술 방법 사이의 간극

### 4.1 우리 보드가 모델로 삼는 자동차 공장의 공개 자료

| 현장 | 확인된 운영 내용 | 이 문제에 대한 증거의 한계 |
|---|---|---|
| BMW Leipzig | Kuehne+Nagel, 2009 계약 발표(2010년 1월 시작), 약 44,000m²에서 입고·시퀀싱·라인 공급·회수 용기·Kanban 등을 지원. https://newsroom.kuehne-nagel.com/kuehne--nagel-expands-its-service-portfolio-for-automotive-production-logistics-in-leipzig/ | 허브/물류 센터에 실제 작업이 있다는 근거. 공차 복귀의 빈도나 효과 없음 |
| BMW Regensburg/Leipzig | BMW Group, 2026, 부품 운송 전기트럭 도입 소개. https://www.bmwgroup.com/en/news/general/2026/new-electric-trucks.html | 차종·운송 노선 운영 근거. 대기/복귀/선제 배치 정책 비교 없음 |
| BMW Spartanburg | Ludwig, 2023, Automotive Logistics, BMW 담당자 인터뷰. https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 | JIS 호출 및 가시성·야드 운영의 강한 현장 관련성. 직접 정책 실험은 아님 |
| Škoda Mladá Boleslav | Škoda Auto 공식 보도자료, AccelerateIT/Microsoft와 디지털화 및 컨테이너 적재 최적화 소개. https://www.skoda-storyboard.com/en/press-releases/skoda-auto-speeds-up-its-digital-transformation-with-accelerateit-and-microsoft/ | 컨테이너 적재 최적화는 도로 공차 위치 최적화가 아님 |
| Toyota Mikawa | 일본 물류법 및 Toyota 공급망 관련 업계 사례는 존재하나 Mikawa에 특정된 실제 공차 위치 결정 정책 및 수치 not found. 일본 정책 참고 https://www.revised-logistics-act-portal.mlit.go.jp/ | 일본 전체 정책을 해당 공장 실측으로 대체하지 않음 |
| Hyundai Asan | Hyundai Glovis의 공식 부품 물류 서비스는 JIT/JIS, 통합 물류센터 및 용기 회수를 소개. https://www.glovis.net/en/home/business/logistical/parts-logistics | Asan 공장 전용 차량 이동 로그 및 세 정책 대조 실험 not found |

Spartanburg는 이번 조사에서 특히 유용한 시간 구조의 사례다. Ludwig (2023)의 인터뷰 기사에는 약 200 JIS deliveries, JIS 공급사 거리 약 30 miles(약 50 km) 이내, 약 3시간의 현지 재고, 라인 사용 3–8시간 전 호출, ASN 기반의 운송 중 1–2시간 재고 가시성, 전체 약 18시간의 커버리지 및 더 먼 JIT 공급사가 언급된다. 이들은 기사에서 설명한 해당 운영의 수치이고 서로 다른 재고·시간 개념이다. 야드 트레일러 활용과 중요한 품목의 우선순위를 지정하는 자재 통제 시스템도 소개한다. 출처: https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032

따라서 실험에서 호출 리드타임이 3–8시간인 스트레스 시나리오를 선택할 수는 있지만, 그것이 Leipzig 판의 측정값이라고 등록할 수는 없다. 예상 수요가 픽업 위치에 관한 것인지 인도 위치에 관한 것인지, 해당 시간까지 실제 출하 가능한지, 트레일러와 도크가 있는지가 중요하다. 호출부터 라인 도착까지의 시간과 운송차량이 픽업지에 접근하는 시간은 다르다.

### 4.2 OEM/3PL의 집하 및 연속 운송 사례: 사례별 분모

| 사례 및 출처 | 공개 수치 | 무엇이 비교되었나 / 전이 한계 |
|---|---|---|
| Penske, Ford Motor Company case study (발행연도 not found) https://www.penskelogistics.com/pdfs/01_ford_case_study_updated.pdf | 10개 ODC 집하센터, 하루 약 1,200대 트레일러 처리, 다수의 적재가 용량 95%, 재고 15% 감소(벤더 보고) | 네트워크와 집하 통합 전반의 결과. 허브의 가치가 존재할 수 있음을 보여주나 복귀만 조작한 대조군 없음 |
| MODE Global, Automotive Case Study (고객명 및 발행연도 not found) https://www.modeglobal.com/resource/automotive-case-study/ | 100개 이상 공급사·6개 공장, JIT 리드타임 12–24h, 12개월 scorecard 99% | 여러 운송사 간 트레일러 활용·회수 용기 연결 등의 개선 사례. scorecard 분모와 독립 검증 not found, 우리 OTIF 아님 |
| J.B. Hunt, Dedicated Contract Services, freight network optimization 사례 (종이·박스 제조사, 연도 not found) https://www.jbhunt.com/blog/dedicated-contract-services/how-freight-network-optimization-drives-efficiency | 기존 세 왕복 노선 총 782 miles → 연결 운송 499 miles. 동일 제시 숫자의 단순 차이 283 miles, 약 36.2% 감소 | 총 노선거리이며 공차거리만의 감소가 아님. backhaul 등을 연결한 사례, 자동차 공장 또는 예측 배치의 절감률 아님 |
| VASCOR 및 Toyota 관련 과거 업계 인터뷰, Inbound Logistics https://www.inboundlogistics.com/articles/driving-efficiencies-in-automotive-logistics/ | 375 tractors 및 580 drivers, 예정 시간 15분 이내 운송 관리, 노선 정기 계획 및 회수 용기 언급 | 역사적 사례의 특정 운송사 규모 및 시간 관리. Mikawa 특정 수치·현재 KPI는 아님 |

공개 사례는 서로 다른 시기, 지역, 계약, 운송 단위에 관한 것이다. 각 수치를 범위의 양 끝으로 조합하여 자동차 선제 배치가 15–36% 비용을 줄인다고 결론 내릴 수 없다. 사례에서 사용한 KPI의 원시 분모, 비교군 별 공차거리와 고정비, 정책 이외의 동시 변화: 대부분 not found.

### 4.3 실제 운송사 적용 연구: 인간 배차와 알고리즘의 차이

Warren B. Powell, Atif Marar, J. Gelfand, S. Bowers, 2002, "Implementing Real-Time Optimization Models: A Case Application from the Motor Carrier Industry", Operations Research, 50(4), 571–581.
DOI https://doi.org/10.1287/opre.50.4.571.2852
출판사 원문 https://pubsonline.informs.org/doi/pdf/10.1287/opre.50.4.571.2852

이 연구는 실제 트럭 운송사의 실시간 배차 시스템 도입을 다룬다. 약 6개월 실거래 자료를 이용해 당시 배차 선택과 시스템 선택을 시점 단위로 비교하는 평가 방법을 설명한다. 저자들이 보고한 개선 수치에는 공차 마일 5–10% 감소, 정시성 1–3% 개선, 운전자 귀가 관련 1–4% 개선이 포함되며, 실제 현장에서 배차 담당자가 시스템 권고를 변경하는 비율도 20–40% 수준으로 보고된다. 수치는 논문의 보고 범위로 인용하며 우리 작지 OTIF의 퍼센트포인트로 변환하지 않는다. 실행 강조 기간의 공차 감소 보고와 시점별 재생 비교는 독립적인 무작위 정책실험이 아니며 동일 효과를 중복 합산하지 않는다.

**현장 적용의 가장 중요한 교훈은 배차 담당자가 알고 있는 제약이 데이터 모델에서 누락되면 추천이 실제 운영에서 거부될 수 있다는 점이다.** 또한 한 의사결정의 대안 선택만 평가하는 replay는 대안을 실행했을 경우 바뀌었을 다음 차량 위치와 다음 배차를 모두 재현하지 않는다. 따라서 점수·배차 추천의 단기 검증과 독립적인 전체 유한기간 정책 실험은 별개다. 논문은 도로 운송사의 사례이며 자동차 BOM/라인 정지비/세 가지 대기점 정책을 직접 검증하지 않았다. 원시 거래 데이터의 공개 다운로드 및 라이선스: not found.

### 4.4 현대 예측 배차 벤더 사례: 공차를 무조건 줄이는 것도 답은 아니다

Optimal Dynamics, 운송사 BCB 사례 및 디지털 트윈 운송 계획 자료(벤더 공식 소개, 발행연도 not found):
https://www.optimaldynamics.com/resource/a-data-driven-approach-to-reducing-exceptions
https://www.optimaldynamics.com/resource/how-to-grow-scale-a-trucking-business-using-a-digital-twin-what-if-scenario-planning
https://www.optimaldynamics.com/resource/an-asset-based-operators-guide-to-optimizing-a-load-acceptance-plan

BCB 사례에서는 더 유리한 후속 화물을 확보하기 위해 허용 공차거리를 늘리고 운전자 서비스 범위를 확대하는 방향의 운영 변화를 소개한다. 이는 공차거리를 무조건 최소화하는 것이 아니라 차량의 미래 가치에 따라 적정 공차를 허용한다는 실무 사례다. 별도 digital twin 자료의 예시 성과에는 트럭당 매출 19.6% 증가, 동일 시간에 60% 더 많은 freight planning, 트랙터 16% 감축 가능성 등이 소개된다. 서로 다른 KPI이며 마지막 수치는 가능성/what-if 성격이지 실현된 트랙터 감축이라고 단정하지 않는다. 벤더 자체 보고로서 독립 평가, 정확한 원가/수요 분모, 세 정책별 원자료는 not found.

이 사례는 Q114의 방향성에 관련되지만 중요한 차이가 있다. 운송사의 목적은 화물 매출, 네트워크 균형, 운전자 운영 등일 수 있다. TAKT는 정지 비용과 지각 비용을 포함한다. 매출이 높은 새로운 운송을 찾는 정책과 생산에 필요한 품목의 결품을 예방하는 정책은 동일 목적함수가 아니다.

### 4.5 공개 근거로 결론 내릴 수 있는 범위

| 질문 | 판정 |
|---|---|
| 투어마다 복귀를 없애는 실무적 옵션이 존재하는가? | 확립: Oracle의 중간 차고지 생략 및 Google의 열린 경로 설정 |
| 실제 운송에서는 후속 운송을 연결하고 공차 접근을 비용화하는가? | 확립된 제품 기능 및 현장 관행: Oracle, Penske, J.B. Hunt 등 |
| 향후 주문을 예상하여 허용 공차를 늘리는 운영 사례가 있는가? | 벤더 사례에서 확인: Optimal Dynamics. 독립적인 효과 크기는 미확인 |
| 세 정책을 생산 공장 공급 조건에서 동일 차량 수·수요·단가로 비교한 실측 자료가 있는가? | not found |
| 산업 표준이 특정 대기 위치·거리·예측 정확도·보편적인 우승 정책을 지정하는가? | not found |
| 공차거리 최소화가 우리 생산비용 최소화와 같은가? | 아님을 검사해야 함. 목적함수와 KPI가 다른 문제라는 모델상 사실이며 우리 판에서의 실제 효과는 실험 필요 |

이 절의 근거는 각각 2.1–2.3절, 4.1–4.4절에 명시한 원문 URL이다. 직접 세 팔 비교에 대한 미발견을 어느 정책도 우수하지 않다는 증거로 해석하지 않는다.

## 5. (d) 공개 데이터, 구현, 접근 조건

기존 Q114 일반 조사에서 Huawei DPDP, RinSim, dvrpsim 등 동적 벤치마크를 다뤘으므로 반복하지 않는다. 이번에는 현장 자료와 실무 경로 인터페이스를 추가한다.

| 자료 및 URL | 접근 조건 | 우리 사례에 쓸 수 있는 것 | 쓸 수 없는 것 |
|---|---|---|---|
| DfT RFS01 https://www.gov.uk/government/statistical-data-sets/domestic-road-freight-activity-rfs01 | ODS 공개 원표. GOV.UK는 별도 표시 제외 Open Government Licence v3.0 https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ | 공차거리 분자/분모 및 차량종별 집계 정의 검산 | 공장별 주문 시계열, 개인 트럭 경로 |
| MLIT 정책·산정법 https://www.revised-logistics-act-portal.mlit.go.jp/method/ 및 실태 조사 https://www.mlit.go.jp/report/press/tokatsu02_hh_000084.html | 공식 웹 공개. 원시 차량별 조사기록 및 개별 자료 재배포 조건 not found | 대기·작업·구속시간을 따로 계측하고 목표 시나리오 구성 | Toyota/Mikawa의 정확한 확률 분포 |
| Bosch Supplier Logistics Manual https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf | 공식 공개 PDF, 저작권 및 업체별 계약 별개, 원문을 코드에 재배포하는 라이선스 not found | 예고/확정/변경 데이터 계약 및 마감 예시 | 실제 주문 시퀀스 |
| Odette 자료 https://www.odette.org/resources/digital-messaging ; https://www.odette.org/resources/process | 카탈로그 공개, 개별 사양 접근/등록 및 사용 조건에 따름. MMOG/LE 전체 평가 도구는 라이선스 상품 https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now | 메시지 공개·변경 인터페이스 설계 | 실제 OEM 거래 파일 및 모든 표준의 무제한 재사용 권리 |
| Oracle 및 Google 공식 문서 https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_continuous_moves.htm ; https://developers.google.com/maps/documentation/route-optimization/reference/rpc/google.maps.routeoptimization.v1 | 온라인 도움말 공개, 상용 실행 환경/계약/요금은 별도. 엔진 코드 라이선스 not found | 오픈/클로즈드 투어·연결 제약 및 설정 정의 | 무료 독립 실행형 실제 벤더 최적화 엔진 |
| VROOM Project https://github.com/VROOM-Project/vroom ; API https://github.com/VROOM-Project/vroom/blob/master/docs/API.md | BSD-2-Clause, 공개 소스 | 출발·종착점의 지정 및 생략, shipment·시간창·용량·사용자 비용행렬·휴식 조건을 검산 | 알려지지 않은 수요의 예측 자체, 생산 BOM, 실시간 유휴정책 |
| jsprit https://github.com/graphhopper/jsprit | Apache-2.0 공개 소스 | 집배·backhaul·시간창·차량별 제약을 포함한 경로 모델 검산 | OEM 운행 로그 및 생산 장부 자체 |
| ATRI 공개 결과 https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ | 공개 요약. 해당 운송사별 raw dataset의 공개 조건 not found | 시간 및 운영비 규모의 외부 sanity check | 공장별 한계비용 추정 및 개별 정책 인과 분석 |

VROOM의 start/end 생략은 API가 지원하는 열린 경로 모델이다. 실제 현재 좌표를 start로 지정하고, STAY는 단지 다음 실제 요청이 없을 때 원래 장소에 정차한다. 빈 요청 배열에 미래 수요를 흉내 낸 가짜 shipment를 삽입하여 운송 완료로 기록해서는 안 된다. 선제 이동은 우리 상태 머신의 별도 행동이다. VROOM 또는 jsprit를 비교 엔진으로 쓰더라도 픽업 완료나 납품 완료의 정의는 엔진의 실물 이벤트 기준으로 통일한다. 라이선스와 API의 근거는 위 저장소 및 API 문서. 실제 호출, 라이선스 파일을 특정 커밋으로 고정한 실행, 결과 일치 검증은 아직 하지 않았다.

공개 OEM 실제 차량별 GPS·ASN·호출·도크 예약·재고·BOM·비용이 연결된 원자료, 지정 다섯 보드의 실제 세 팔 실험, 실제 예측 재배치 시스템의 독립 재현용 데이터와 라이선스: **not found**. 공개 제품 설명을 학습 데이터라고 부르지 않는다.

## 6. (e) TAKT에서의 재현 실험: 현장 조건을 통제해야 한다

이 절은 제안하는 실행 설계이며 실행 결과가 아니다. 실험의 기준값 및 기존 판정 계약은 프로젝트 소유자의 확정 설정을 우선한다. 사용자가 준 30초 틱 및 약 8.6일과 프로젝트 브리프(Leipzig 24,780틱, 29대)는 내부 조건이며 실제 OEM 값이 아니다. 프로젝트 내부 브리프의 공개 URL: not found. 선행 조사와 실험 용어: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q114/webgpt.md

### 6.1 우선 재현할 기존 잠정 결과

프로젝트 브리프 00-PROJECT-BRIEF.md, 2026-11-28, 내부 잠정 측정(원시 로그 및 공개 URL not found):

| Leipzig 29대, 15 시드 짝 | 복귀 제거 효과 |
|---|---:|
| OTIF | +3.06 pp, 보고된 구간 [+2.07,+4.11] |
| 총비용 | +3.27%, 보고된 구간 [-2.31,+8.82] |
| 빈 복귀 차량 시간 비중 | 24.56% → 거의 0 |
| 가용 공차 0대인 틱 비중 | 90.35% → 90.16% |
| 도크 대기 | 약 1.7배 |

이는 Q114의 실제 관심사를 드러내지만 원시 시드별 자료를 재검산하지 않았다. 공차가 줄었다는 항목이 허브 빈 복귀만 의미하는 경우, 그 이동이 확정 픽업 접근이나 대기로 옮겨갔는지 확인해야 한다. 도크 대기 증가 원인 및 총비용 증가 가능성의 기여분은 미확인이다. 현장에서는 도크와 야드가 별개라는 BMW 사례 및 대기/작업 구별의 MLIT 자료에 비추어 이를 계측할 이유가 충분하다. https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; https://www.revised-logistics-act-portal.mlit.go.jp/method/

### 6.2 실험 팔과 고정 변수

| 팔 | 바뀌는 요소 | 의도 |
|---|---|---|
| A RETURN | 정확히 기존의 강제 빈 복귀 | 현행 기준판 재현 |
| B STAY | 비필수 강제 복귀 제거, 합법적 대기 | 이동을 하지 않는 것 자체의 효과 |
| C SCHEDULE | B + 실제 공개된 확정 예정 픽업/예약만 고려하여 조건부 위치 선택. 기존 배차에서 바로 수행 가능한 작업은 기존대로 처리 | Oracle 연속 운송 및 현장 일정 가시성에서 얻는 효과 |
| D PROACTIVE | C + 비구속적 예고 및 훈련된 확률 전망으로 아직 확정되지 않은 수요에 대한 배치 | 순수 예측 정보의 추가 가치 |
| D0 NO-FORECAST | D와 동일한 후보·계산·승인 로직, 실제 예측 대신 개발 기간의 평균 공간분포만 입력 | 복잡한 예측 모델 없이 공간 균형 효과를 확인 |

C에서 아직 수행할 수 없는 예약 업무를 미리 가까이에서 기다리는 것은 가능하되 이를 즉시 픽업 완료로 만들지 않는다. C의 일정이 A/B에 제공되었던 확정 주문 정보와 동일한지 기록하며, 계획을 추가 제공하는 효과와 순수 재배치 효과가 섞이면 별도 계측한다. D0는 진단용 보조 팔이며 주 비교는 D 대 B, C 대 B, D 대 C이다.

고정: 차량 수, 초기 상태, 재고·BOM, 시드별 외생 수요 및 교통, 공급능력, 도크 수, 기존 확정 주문 배차, 비용 단가, 운전자 규칙, 업무 우선순위, 물리적인 이동·상하차, 시뮬레이션 종료 기준. 반환 물류 또는 필수 복귀 의무는 모든 팔에 공통이다. STAY의 장소가 불법이거나 불가능하면 공통 예외 처리하고 예외 발생 수를 공개한다. A의 기존 이벤트 우선순위 자체에 강제 복귀가 들어 있다면 이를 정확히 보존하고 차이를 명시한다.

설계 근거: Oracle의 중간 depot 생략·복귀 선호 분리 https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_continuous_moves.htm ; Bosch 일정·주문 마감 https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

### 6.3 개발판, 홀드아웃, 시드와 사전 등록

개발판: Leipzig 현행 판과 별도 개발용 시드 20개(예: 114000–114019). 확증: Leipzig의 미사용 시드 30개(예: 114100–114129) 및 별도 보류판 Mikawa의 미사용 시드 30개(예: 114200–114229). 이는 본 보고서의 제안이고 실제 기존 시드 사용 이력·판별 튜닝 이력은 not found. 이미 사용된 시드는 교체한다. Mikawa 자체가 이미 재배치 정책 튜닝에 쓰였다면 진정한 홀드아웃으로 인정할 수 없으므로 다른 미사용 보드 또는 사전 동결한 신규 조건을 채택한다. 미국/일본 법규를 바꾸어야 한다면 지역화 검증을 별도로 하고 동일 팔에는 동일 규칙을 사용한다.

표본 수 30은 실무 초기 검증의 제안일 뿐 필요한 검정력의 근거가 아니다. 기존 paired difference 분산과 허용 비용·정시율 마진으로 필요한 시드 수를 확증 이전에 정한다. 비교 대상을 본 뒤 마진 또는 후보를 바꾸지 않는다.

- 동일 외생 이벤트에는 같은 난수 키를 사용한다. 예: seed, 이벤트 종류, 품목/공장/시간 키. 정책의 분기 횟수가 늘어도 외생 RNG 소비 순서가 바뀌지 않게 한다.
- 훈련된 예측 모델의 SHA, 학습 데이터, 메시지 공개 시각, 원래 엔진과 변경 엔진 SHA, 보드·계약·단가 hash, 후보 설정·계산 제한, 무효 실행 규칙을 기록한다.
- 실제 새 수요와 실제 교통 이벤트는 모든 팔에서 같은 값이지만, 그로 인해 발생하는 내생 차량·재고 상태는 달라질 수 있어야 한다.
- 차량별 권고/거부 이유, 임무 유형, 비용 점수와 실현 비용을 함께 저장한다. 평가 시점의 snapshot에서 동일한 입력이 재생되는지 검산한다.

짝지은 비교의 통계 참고: NIST/SEMATECH e-Handbook, paired observations https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm . 실제 운송 적용에서 시점별 선택과 장기간 counterfactual을 구별하는 근거: Powell et al. 2002 https://doi.org/10.1287/opre.50.4.571.2852

### 6.4 현장 데이터 계약 및 행동 로그

최소 레코드 (제안):

| 필드 | 의미 |
|---|---|
| decision_id, tick, vehicle_id, actual_position | 실제 결정 시점/차량/위치 |
| cargo_quantity, trailer_id, duty_id, obligation_reason | 물리 적재 및 운송 의무를 분리 |
| forecast_id, version, issued_tick, received_tick | 전망과 실제로 알게 된 시각 |
| request_id, release_tick, scheduled_pickup, due_tick | 실제 요청 및 시간창 |
| parking_id, capacity, current_occupancy, dock_id | 합법 주차와 도크를 구별 |
| action, candidate_position, eta_ticks, route_km | 선택 및 물리 이동 계획 |
| predicted_gain, movement_cost, congestion_cost, veto_reason | 계획 점수 및 탈락 원인 |
| actual_pickup_tick, actual_delivery_tick, cancel_tick | 실현 기록 |
| actual_empty_km, empty_drive_ticks, parking_ticks, dock_wait_ticks | 분해된 공차·대기 |
| legal_violation, blocked_order_id, terminal_open_orders | 안전·생산·기간 말 결과 |

이 스키마는 Odette 메시지 범주 https://www.odette.org/resources/digital-messaging 및 MLIT 승무기록 https://www.mlit.go.jp/jidosha/jidosha_fr4_000026.html 에서 운영 정보를 구별하는 관행을 우리 로그에 반영한 것이다. 실제 Odette XML/EDIFACT 필드 구조 또는 해당 법규의 인증 포맷이 아니다.

### 6.5 최소 결정 검산용 합성 fixture

공장 H(허브), L(마지막 하차), P(다음 픽업)의 직선 거리 좌표를 각각 0, 10, 12 km로 가정한다. 이동속도는 모든 경로에서 1 km/tick으로 단순화하고(물리 실측이 아닌 테스트용), 차량 하나가 tick 0에 L에서 유휴 상태가 된다. P의 확정 주문은 tick 20에 처음 공개된다. 주차·도크·근무 제약은 우선 없는 것으로 설정하고, 상하차 시간은 0으로 한다. 손계산 기대 결과:

| 팔 | tick 20 이전 공차거리 | tick 20 주문 이후 P까지 공차거리 | 접근 시간 | 총 공차거리 |
|---|---:|---:|---:|---:|
| A: H로 즉시 복귀 | 10 km | 12 km | 12틱 | 22 km |
| B: L에 정차 | 0 | 2 km | 2틱 | 2 km |
| D: P로 선제 이동 | 2 km | 0 | 0틱 | 2 km |

D가 미래를 안다는 가정은 fixture에서는 명시적 공개 예고로만 제공한다. P가 실제 요청을 내지 않는 별도 fixture에서는 A 10 km, B 0, D 2 km이다. 선제 이동한 D가 주문을 생성하거나 완료로 기록하면 테스트 실패. P가 tick 1에 요청을 내는 fixture에서는 이동 중의 실제 위치로 계산하며 P에 순간 이동하지 않는다. L에 정차 불가, P 주차 만차, 운전자 휴식 필요도 각각 추가한다. 도크 점유는 별도 이벤트를 만들지 않는 한 0이어야 한다.

VROOM 또는 jsprit로 알려진 주문의 열린/닫힌 경로를 독립 검산하는 근거: https://github.com/VROOM-Project/vroom/blob/master/docs/API.md ; https://github.com/graphhopper/jsprit . 위 숫자는 실행 측정값이 아닌 이 보고서의 합성 손계산 정답이다. 비교 엔진은 미래 주문 예측이 아닌 이미 알려진 경로 제약의 검산에만 사용한다.

### 6.6 외부 실무 수치를 이용한 스트레스 실험

다음은 외부 자료의 수치를 차용한 스트레스 조건이지 실제 보드 보정값이 아니다. 정확한 현재 보드의 거리와 도크 모델을 변경하지 않는 기본 확증과 별도로 실행한다.

| 스트레스 축 | 제안 조건 | 관련 외부 근거 |
|---|---|---|
| 전망 가시성 | 요청 시 즉시 공개 / 사전 3h / 사전 8h 예고. 확정과 예고를 구별하고 취소·정정 실험 추가 | BMW Spartanburg 인터뷰 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 마감 및 변경 통제 | 예시 전일 11:00 운송 확정, 마감 후 변경 시 메시지 지연과 승인 규칙 별도 | Bosch https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| 혼잡 | 물리 대기와 서비스의 합계가 1h 또는 2h 수준에 이르는 조건, 주차와 도크 별도. 구체 도크 서비스 분포 not found | 일본 정책 https://www.revised-logistics-act-portal.mlit.go.jp/ |
| 운전자 귀환 | 투어 종료마다 복귀 vs 근무 종료 때 의무 복귀. 법규와 계약 변경은 분리 | FMCSA https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations ; Oracle https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_continuous_moves.htm |
| 수요 편중 및 공차 허용 | 공장 한 곳의 수요 급증·허탕 예측·동시 다수 차량의 이동. 이동비보다 생산 손실이 큰/작은 시나리오 | Optimal Dynamics https://www.optimaldynamics.com/resource/a-data-driven-approach-to-reducing-exceptions |

정확한 취소율·예고오차 분포·시설별 주차 공간 수치 not found. 그 값은 내부 로그에서 추정하거나 합성 가정으로 명시하고 민감도 범위를 등록한다. 외부 통계 숫자를 그대로 모든 도크 서비스에 적용하지 않는다.

### 6.7 KPI와 유한기간 비용 장부

아래 정의는 사용자가 제공한 TAKT 평가 계약 및 본 보고서의 계측 제안이다. 외부 표준 OTIF로 포장하지 않는다.

운행기간을 틱 t=0,...,T-1, 종료 경계 T라 하자. 작업 o의 납기 d_o, 실제 완료 C_o(미완료는 +∞), 수량 q_o(개), 지각 단가 γ_o(비용 단위/개/틱), 공장 p의 정지 단가 α_p(비용 단위/틱), 해당 틱에서 수요가 있고 자재 부족 때문에 배치를 시작 못하는 지시변수 B_p(t)이다.

$$C_{\rm stop}=\sum_{t=0}^{T-1}\sum_p \alpha_p B_p(t).$$

$$C_{\rm late,close}=\sum_{o:C_o\le T}\gamma_o q_o[C_o-d_o]_+.$$

$$C_{\rm total,old}=C_{\rm stop}+C_{\rm late,close}+C_{\rm wage}+C_{\rm fuel}+C_{\rm depreciation}+C_{\rm holding}+C_{\rm other}.$$

정확한 종료 경계 포함 규칙은 엔진 기존 이벤트 규약을 따른다. C_other는 실제 계약에 있는 항목만 포함한다. 미완료 지각의 장부 누락이 의심되는 상황에서는 원래 장부와 함께 아래 shadow 원장을 산출한다.

$$C_{\rm overdue,open}=\sum_{o:a_o\le T<C_o}\gamma_o q_o[T-d_o]_+,$$

$$C_{\rm total,accrued}=C_{\rm total,old}+C_{\rm overdue,open}.$$

a_o는 작지 공개 틱. 이는 이미 경과한 지각의 수학적 보정이며 미래의 지각비를 추정한 값이 아니다. 모든 팔에 동일 적용한다. 계약상 부분 완료 단가나 중복 비용이 있는지는 확인이 필요하고 현재 외부 동일 원장 규격 not found. 기존 Q114 일반 조사에 상세 논의가 있다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q114/webgpt.md

$$OTIF=100\frac{\sum_{o:d_o\in[0,T]}\mathbf1(C_o\le d_o)}{|\{o:d_o\in[0,T]\}|}.$$

분모는 기간 내 납기 작지 건수. 미완료도 분모에서 제외하지 않는다. 시작 전 작지와 기간 경계는 기존 엔진 정의대로 하고, 외생 작지 cohort도 고정하여 비교한다. 분모가 0이면 NA. 다른 업체의 OTIF 또는 MODE scorecard와 동일하다고 해석하지 않는다.

| 지표 | 측정/분모 |
|---|---|
| 공차거리 | km. 강제 허브 복귀, 알려진 픽업 접근, 선제 재배치, 필수 기타 이동을 상호배타적으로 기록. 트레일러/회수용기 업무 분리 |
| 공차거리율 | 공차 km / 총 km, 절대거리와 함께. DfT https://www.gov.uk/government/statistical-data-sets/domestic-road-freight-activity-rfs01 |
| 가용 공차 부족 | 가용 차량 0대인 틱 / 전체 틱 및 지역별 부족 시간 |
| 접근 시간 | 공개된 실제 요청→픽업 시작, 완료·미완료를 구분. 배정 후 접근시간도 별도 |
| 대기 | 주차 대기, 도크 물리 대기, 작업 시간, 출차 지연. 대기 및 작업 구분 근거 https://www.revised-logistics-act-portal.mlit.go.jp/method/ |
| 예측 유효성 | 선제 이동 중/후 사전 등록한 전망 구간 안에 실제로 도움을 준 픽업 수 / 선제 이동 수. 추가 거리 및 헛이동 건수 함께 |
| 비용 | 구 장부, 누적 지각 shadow 장부, 비용항목별 분해 및 운송 계약 비용의 중복 검산 |
| 서비스 | OTIF의 분자·분모, 지각 미완료 수량, 공장별 결품 정지틱, 실제 생산량 |
| 운영 제약 | 새 법규 위반, 기존 확정 운송에 생긴 새 차단, 후보 계산 제한, 주차 초과, 재지시 횟수, 실패/시간초과 |

차량 이동 이벤트에서 발생한 실물 주행 비용만 실제 원장에 계상한다. Oracle의 구성용 return distance factor, merge 할인, SAP 송장 할인 등이 같은 항목에 추가로 들어가지 않게 한다. 관련 벤더 근거: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_continuous_moves.htm ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/85669bd1f1ae4bb19699f24ff9614728.html?version=latest

### 6.8 채택, 실패 및 반증 조건

각 시드 s, 팔 X와 기준 Y에 대하여

$$d^C_s=100(C_{X,s}-C_{Y,s})/C_{Y,s},\qquad d^O_s=OTIF_{X,s}-OTIF_{Y,s}.$$

비용 차이는 기준 비용 대비 %, 정시율 차이는 pp(위 OTIF를 이미 %로 정의). 기준 비용이 0인 경우 절대차이로 보고한다. 평균 상대차와 평균 비용의 상대차는 별도로 표기한다. 독립 시드 짝의 차이 d_s를 사용하고 짝 안의 차량·작지를 독립 반복으로 세지 않는다.

$$\bar d=\frac1n\sum_s d_s,\quad s_d^2=\frac{\sum_s(d_s-\bar d)^2}{n-1},\quad CI_{95\%}=\bar d\pm t_{0.975,n-1}s_d/\sqrt{n}.$$

NIST/SEMATECH e-Handbook paired data 방법: https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm . 실제 결과 분포에 맞춰 사전에 정한 추가 검정 또는 paired bootstrap을 병행할 수 있다.

기존 판정 계약의 허용 비용 상한 ε_C, 정시율 허용 마진 ε_O는 내부 소유자가 이미 승인한 값을 사용한다(현재 구체 값 not found). 새로운 계약을 임의 확정하지 않는다. 아래는 사전 등록 제안이다.

| 가설 | 채택의 최소 증거 | 무효화 또는 보류 |
|---|---|---|
| B가 A 대비 운영적으로 유리 | 기존 계약 통과, 생산 장부/공차/대기 분해 결과 일치 | 단지 빈 복귀 항목만 감소하고 총비용·OTIF 계약 위반이면 채택 불가 |
| D가 B보다 가치가 있음 | 홀드아웃에서 누적 총비용 개선 또는 승인된 비열등 계약과 정시율 개선, 법규 및 차단 조건 통과 | 비용 악화가 확실하거나 정시율 허용 마진 초과 악화 또는 새 차단 발생 시 해당 후보 기각. 불확실한 구간이면 보류 |
| D의 예측 자체가 가치가 있음 | D 대 C 및 D 대 D0 비교에서 승인한 개선 확인 | C/D0와 구별되는 이익을 입증하지 못하면 예측 도입 근거 미확인. 확실하게 손해면 기각 |
| 현장 정보에 적합 | 공개 시각을 늦추거나 예고 취소 시 예상한 방향으로 성과가 변함 | 미래 실제 이벤트를 선조회하거나 가짜 shipment로 이익을 얻으면 무효 |
| 현장 제약에 적합 | 주차·도크·운전자 제약 모두 충족 | 새 법규 위반, 차량·재고 보존 오류, 도크·주차 초과, 기존 확정 주문의 새 차단 발생 시 배포 불가 |

주 비교를 D 대 B로 지정하고 C 대 B, D 대 C, D 대 D0는 사전 지정 보조 비교로 한다. 다수 후보를 확증 데이터에서 골라 우승자를 보고하는 방식은 사용하지 않는다. 유효한 확증에서 95% 구간의 비용 차이 하한이 승인한 악화 한도보다 크거나 정시율 차이 상한이 허용 마진보다 작은 경우에는 실질적 악화를 뒷받침한다. 반대로 구간이 양쪽 가능성을 열어둔 경우 비열등성이나 동등성이 입증되지 않은 것이다.

특히 선제 배치가 전체 비용을 개선한다고 주장하려면 구 장부와 shadow 장부에서 방향이 어떻게 다른지 반드시 보인다. 지각 누락 보정이 아직 승인되지 않았다면 shadow 결과를 진단용으로만 사용하고, 그 차이 때문에 채택이 바뀔 수 있는 경우 장부 계약을 먼저 확정한다.

## 7. 현장과 학계의 간극, 실행 순서 및 한계

이 시각에서 추가된 것은 새로운 복잡한 확률 최적화 알고리즘이 아니라 다음의 운영 경계다.

첫째, 연속 운송·허브 생략·선제 공차 배치는 같은 레버가 아니다. Oracle은 중간 depot 생략과 복귀거리 가중치를 따로 제공하고, Google은 종착지 의무를 따로 표현한다. 따라서 기존 허브 복귀 제거를 재현한 뒤, 알려진 일정으로 얻는 이익과 아직 확정되지 않은 수요 예측으로 얻는 이익을 분리하는 것이 유용하다. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_continuous_moves.htm ; https://developers.google.com/maps/documentation/route-optimization/reference/rpc/google.maps.routeoptimization.v1

둘째, 생산 공장 공급망에서는 '현재 알고 있는 것'이 구체적인 메시지와 계약 시간이다. Bosch와 Odette의 문서를 근거로 예고·확정·출하·입고의 관측 시점을 분리한다. 미래 수요가 이미 상당 부분 공개되어 있는 경우부터 확인한 후 예측 모델을 추가한다. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://www.odette.org/resources/digital-messaging

셋째, 빈 복귀 제거의 결과가 도크 대기 증가로 옮겨갈 수 있는지를 현장형 로그로 검증한다. 주차/도크/트레일러를 구별하고 대기 비용을 실제와 귀책 기준으로 각각 계측한다. 관련 근거는 BMW Spartanburg 및 MLIT 자료다. https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; https://www.revised-logistics-act-portal.mlit.go.jp/method/

넷째, 실무 최적화는 공차 자체를 무조건 줄이는 문제와 다르다. 실제 운송사 현장 적용 논문은 인간 배차와 데이터 누락의 문제를 보이며, 예측 운송 벤더 사례는 일부 공차를 더 허용하는 운영을 소개한다. 두 자료 모두 자동차 생산 원장과 직접 대응하는 세 팔 통제 실험은 아니다. https://doi.org/10.1287/opre.50.4.571.2852 ; https://www.optimaldynamics.com/resource/a-data-driven-approach-to-reducing-exceptions

권고 실행 순서(자체 제안): (1) 기존 A/B 로그와 종료 미완 원장 재검산, (2) 허브의 필수 업무와 비필수 복귀 분리, (3) 주차·도크·운전자 및 메시지 공개 시각 계측, (4) C와 D0의 단순 레버 구현, (5) D의 추가 효과를 홀드아웃에서 검증, (6) 확증에서 실패하면 복잡한 예측 정책의 적용을 보류한다.

제한 및 재현 상태: 특정 OEM의 통제 실측, 개별 시설의 주차 및 도크 용량, 실제 공급사별 확정/취소/예고의 거래 시계열, 정확한 자동차 운송 단가, 상용 알고리즘 내부 코드와 계수, 기존 판정 마진과 실제 시드별 원시 결과는 not found. 일부 상용 문서와 PDF는 공식 검색 발췌 및 추출 텍스트로만 접근 가능했고 원문 전 조항 또는 그림을 검증하지 못했다. 회사 사례 성과는 벤더/회사 자체 보고 또는 업계 인터뷰로서 독립 대조시험과 구별했다. 개발/홀드아웃 판, 시드 수와 번호, 합성 fixture, 승인식 및 스트레스 수준은 조사자가 제안한 것이며 사용자 승인 또는 실제 실행 결과가 아니다. 직접 세 정책의 비교 실측은 여전히 not found. 이를 숨기기 위해 다른 산업의 절감률이나 제품 기본값을 이식하지 않는다.

## 8. 최종 요약 — 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 권고 | 현장·표준·벤더 근거 |
|---|---|
| 강제 중간 복귀와 실제 허브 업무/종단 복귀를 분리 | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_continuous_moves.htm ; https://newsroom.kuehne-nagel.com/kuehne--nagel-expands-its-service-portfolio-for-automotive-production-logistics-in-leipzig/ |
| 확정 주문 연결과 예측 수요 재배치를 별도 레버로 검증 | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/bulk_plan_manager/solution_quality_tuning/bulk_plan_tuning_continuous_moves_logic.htm ; https://www.optimaldynamics.com/resource/a-data-driven-approach-to-reducing-exceptions |
| 예고/확정/ASN/입고 메시지의 수신 시각으로 미래 정보 통제 | https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://www.odette.org/resources/digital-messaging |
| 실제 주차·도크·트레일러·대기·작업·운전자 귀환 의무를 분리 | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; https://www.revised-logistics-act-portal.mlit.go.jp/method/ ; https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations |
| 공차거리율의 분자·분모와 비용 계정, 실물비와 계획 점수를 각각 검산 | https://www.gov.uk/government/statistical-data-sets/domestic-road-freight-activity-rfs01 ; https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/planning/logic_configuration_continuous_moves.htm |
| 열린/닫힌 경로의 알려진 주문 검산과 실제 예측 정책 실험을 구별 | https://developers.google.com/maps/documentation/route-optimization/reference/rpc/google.maps.routeoptimization.v1 ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md ; https://github.com/graphhopper/jsprit |
| 인간의 예외 제약과 권고 거부 이유를 기록하고 전체 기간 홀드아웃으로 승인 | https://doi.org/10.1287/opre.50.4.571.2852 ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm |
| 공개된 세 정책의 직접 공장 실측 부재를 명시하고 실제 효과는 자체 실험으로 판정 | 위 OEM·벤더 사례는 직접 대조실험이 아님. 직접 실측 not found. 기존 장부와 검증 정의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q114/webgpt.md |
