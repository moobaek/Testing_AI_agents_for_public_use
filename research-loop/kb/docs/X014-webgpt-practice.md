---
id: X014-webgpt-practice
question_id: X014
domain: dispatch-loading
source: webgpt-practice
title: 배차 계획 변경 비용과 동결 구간
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #14 — 계획을 자주 바꾸는 숨은 비용과 공급 약속의 불안정성이 다음 배차의 품질을 낮추는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X014 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X014 실무 조사보고서 — 이미 공지된 배차·생산 계획을 어떻게 안정화하는가

- 조사일: 2026-11-28
- 대상: TAKT 지역 제조 물류 시뮬레이션, 우선 EU-LEIPZIG, 기존 29대.
- 범위: 실제 항공사 운항통제센터(OCC), 공항 출발 순서 관리, 자동차 공급업체 납품 확약, ERP/TMS/경로 최적화 제품, 운송 안전 지침 및 공개 교란 기록. 학술 알고리즘의 일반 분류는 기존 조사본에 위임한다.
- 기존 조사본: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md — GitHub master에서 읽음. 기존 연구의 시드 논문, ROADEF, Delft 사례 및 일반 수학 모형을 확인했고, 이번 보고서는 그 결과를 대체하거나 반복 열거하기보다 실무에서 실제로 정의한 업무 상태, 권한, 시간창, 수정 횟수, 제약, 성과의 차이를 조사한다.
- 내부 조건: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/prompts/X014.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md . 내부 수치는 자체 자료의 잠정 측정이며 외부 산업 통계가 아니다.
- 방법: 일반 웹 검색, 표준·운영자 매뉴얼·제품 기술 문서·실제 도입 보고 및 공개 코드/데이터 진입점을 확인. 딥리서치 미사용. 원시 항공사 운항통제 로그 및 실제 TAKT 29대 실험은 미확보·미실행.

## 0. 결론 — 운영 통제의 대상으로 '계획 발표'를 정의해야 한다

**조건부 검증 후보.** 현장 자료는 재계획을 하지 않는 것이 목적이 아니라, 실행 주체에게 전달된 약속과 최신 운영 상태를 별도로 관리하고, 필요한 변경만 권한에 맞춰 실행하는 것이 목적임을 보여준다. 특히 이번 조사에서 발견한 실무 근거는 다음과 같다.

| 현장 근거 | 무엇을 입증하는가 | 무엇은 입증하지 않는가 | 출처 |
|---|---|---|---|
| 공항 A-CDM | 최신 준비시간과 확정된 출발 순서를 분리하고, 근접 구간에서 예외적으로 변경하는 운영 규칙이 실제 존재 | 모든 항공사에 적용되는 최적 동결 시간 | https://www.eurocontrol.int/concept/airport-collaborative-decision-making ; https://www.airservices.gov.au/noc/filex.asp?file=A-CDM%5C%5C%5C%5C%5C%5C%5C%5CA-CDM_Procedure_Manual.pdf |
| Frankfurt 공항 | TSAT 발표 뒤 변경 횟수의 상한을 실제 운영 규칙에 둠 | 변경을 무조건 3회 이하로 막아야 한다는 보편 법칙 | https://cdm.frankfurt-airport.com/content/fraport-company-cdm/en/local-a-cdm-procedure.html |
| Oracle Transportation Management | 승인·수락·적재·운행 단계에 따라 계획 변경 권한이 다르며 계획/예측/실적 시각을 각각 관리 | 모든 TMS가 같은 상태와 권한을 가진다는 주장 | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/multi_create_shipments/shipment_stop_dtail.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/change_start_date.htm |
| UN/EDIFACT·Odette·Bosch | 확정 납품과 생산 허가, 자재 구매 허가, 단순 전망은 다르게 취급 | 수송 배정과 생산/구매 확약의 시간이 같다는 주장 | https://service.unece.org/trade/untdid/d01c/tred/tred4017.htm ; https://www.odette.org/uploads/resources/document/OM02_DELFOR-DELINS.pdf ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| Timefold | 고정하기 어려운 미착수 작업에 대해 기존 배정 대비 변경량을 벌점으로 사용하는 상용 제품 명세가 존재 | 제품 기본 점수가 실제 발생 비용이거나 우리 판의 최적 계수라는 주장 | https://docs.timefold.ai/field-service-routing/latest/real-time-planning/real-time-planning-minimize-disruption |
| Lufthansa·Google·SWISS | 당일 신속한 교란 대응과 이후 재최적화가 구분되는 실제 운영 시스템이 있고 운영상 성과가 보고됨 | 동결 또는 변경 벌점 하나만의 인과 효과 및 29대 자동차망의 효과 | https://pubsonline.informs.org/doi/10.1287/inte.2025.0296 ; https://cloud.google.com/customers/swiss |

판정은 '현장 적용 가능성이 높은 방법, 그러나 효과 미입증'이다. 현장 사례에서 가져올 것은 **공개 계획의 상태·변경 권한·수신 확인·예외·이력·다음 자원 연결의 확인**이다. 다른 산업의 수치나 점수 자체를 TAKT의 비용 장부로 옮기지 않는다.

근거 구분: [확립] 공식 규정 및 표준에 명시된 내용, 산술과 정의. [관행] 특정 운영자/제품이 공개한 프로세스. [보고 성과] 도입 주체가 보고한 결과로, 독립 인과 추정과 구분. [논쟁/미확인] 보편 최적값, 인과, 범용성. [제안/가정] 이번 조사자의 이식 설계·계산 사례로 실제 측정 아님. **not found**는 접근 가능한 조사 범위에서 확인되지 않았다는 뜻이다.

## 1. 항공 실무: 일정·예측·출발 허가를 구별한다

### 1.1 표준 및 운영 정의

EUROCONTROL, 2025, *EUROCONTROL Specification for Airport Collaborative Decision Making (A-CDM)*, EUROCONTROL-SPEC-198, ed. 1.0, 2025-01-30. 공항·항공사·조업사·네트워크 관리자 사이의 운영 정보 교환과 주요 사건을 명세한다. https://www.eurocontrol.int/sites/default/files/2025-01/eurocontrol-specification-for-acdm.pdf

IATA, *Aviation Information Data Exchange (AIDX)*, 공개 표준 안내(페이지 연도 not found; 공개 구현 가이드 v22.1). IATA RP 1797A, ACI RP 501A07, ATA RP 30.201A로 승인된 메시지 표준이며 운항 구간 식별, 운항 시각, 교란 세부사항, 상태, 공항 자원, 여객·화물 및 기재 정보를 교환한다. 스키마·예제 메시지 다운로드도 제공한다. https://www.iata.org/en/publications/info-data-exchange/

[확립/정의] 아래 항공 시각의 요지는 A-CDM의 서로 다른 시각 및 결정 권한이다. 약어가 같은 시간대를 가리키는 것처럼 보여도 실제 의미는 다르다.

| 항공 필드 | 운영 의미 | TAKT 권장 대응 |
|---|---|---|
| SOBT (Scheduled Off-Block Time) | 원래 예정된 주기장 출발 시각 | 최초 공지한 트럭 출발/작지 착수 시각 |
| EOBT (Estimated Off-Block Time) | 비행계획에 제출한 예상 주기장 출발 시각 | 외부 시스템에 등록한 예정 출발 시각 |
| EIBT (Estimated In-Block Time) | 예상 주기장 도착 시각 | 현재 예측한 도크 도착 시각 |
| TOBT (Target Off-Block Time) | 항공사/조업사가 제시하는 출발 준비 목표 | 상차·서류·운전자 준비가 끝날 예상 시각 또는 책임자가 제시하는 준비 목표 |
| TSAT (Target Start-up Approval Time) | 관제의 출발 준비 승인 예상 시각 | 도크/교차로/출발 자원에서 제공한 실행 슬롯 |
| TTOT (Target Take-Off Time) | 목표 이륙 시각 | 하류 통행/출발 용량까지 고려한 목표 통과 시각 |
| AOBT/AIBT (Actual Off-/In-Block Time) | 실제 주기장 출발/도착 | 실제 사건 시각 |

항공 정의 근거: https://www.eurocontrol.int/sites/default/files/2025-01/eurocontrol-specification-for-acdm.pdf ; https://cdm.frankfurt-airport.com/content/fraport-company-cdm/en/local-a-cdm-procedure.html . 오른쪽 열은 자체 대응이며 1:1 등가 표준이 아니다. 특히 TOBT는 단순 관측 ETA와 달리 담당자가 공유하는 준비 목표다.

A-CDM 규격의 시간 계산 예(모두 같은 시간 기준, 분 또는 초):

$$
EIBT = ELDT + EXIT,\qquad TTOT = TOBT + EXOT.
$$

ELDT는 예상 착륙 시각, EXIT는 예상 택시 인 소요시간, EXOT는 예상 택시 아웃 소요시간이다. 두 번째 식은 TSAT 발행 전 등 해당 마일스톤의 계산식이며, 이미 확정된 TSAT·CTOT가 있으면 별도 순서 결정이 개입한다. 자동으로 계산한 준비 예상이 기존 비행계획 시간에서 벗어나면 경보를 발생시킨다. 출처: EUROCONTROL-SPEC-198, §5.1.5–5.1.9, https://www.eurocontrol.int/sites/default/files/2025-01/eurocontrol-specification-for-acdm.pdf .

현장 이식의 핵심은 다음과 같다. 예측기가 현재 위치에서 구한 ETA를 바꾸는 일과, 이미 통지한 트럭/도크/설비 배정이나 약속 시간을 바꾸는 일은 별개의 사건이다. 시뮬레이터의 ETA는 사실에 맞춰 업데이트되어야 하며 동결 대상이 아니다. ETA 때문에 실제 예약을 취소·재확정할 때에만 계획 변경 이벤트를 추가한다. Oracle TMS도 이 구분을 실제 제품에서 구현한다(§3.1).

### 1.2 실제 동결 및 메시지 기준의 차이

아래 값들은 운영자별 **실제 문서에 적힌 값**이며 적용 대상과 분모를 분리했다. TAKT 1 tick=30초라는 내부 정의를 사용한 환산은 자체 계산이다(1분=2 tick). 공항의 분 단위를 그대로 정책 기본값으로 결정하지 않는다.

| 기관 / 발행물 | 실무 기준 | TAKT 환산(시간에 한함) | 범위·출처 |
|---|---|---:|---|
| EUROCONTROL, 2025, A-CDM §5.1.8–9 | 수동 TOBT와 EOBT 차이 ±15분을 검사; TTOT 변동 5분 이상이면 T-DPI-t 갱신이 최소 요구; 더 자주 갱신 가능. TSAT 발표 뒤 변경 규칙 강화·벌칙은 현지 구현에 맡김 | 30, 10 tick | 메시지 전송 문턱이지 모든 배정을 5분 또는 15분 동결하라는 규정이 아님. https://www.eurocontrol.int/sites/default/files/2025-01/eurocontrol-specification-for-acdm.pdf |
| Airservices Australia, David Horn·Suzie Bourne·Jesper Bronsvoort, 2025, C-PROC0389 v3 §9.2.2.2–4 | 예정 출발 20시간 전부터 계산; TSAT 30분 전 안정화, 이후 제한적 변경. TOBT가 TSAT 이하이면 TSAT 유지 가능 | 2,400, 60 tick | 호주 A-CDM 적용 공항의 출발 순서 규칙. https://www.airservices.gov.au/noc/filex.asp?file=A-CDM%5C%5C%5C%5C%5C%5C%5C%5CA-CDM_Procedure_Manual.pdf |
| Fraport/DFS, Frankfurt Local A-CDM Procedure(웹페이지 발행일 not found) | TOBT 자동 생성 가능 최조 시점 EOBT 90분 전; 기존 TOBT와 갱신 차이 ±5분; TSAT 발행 이후 TOBT 변경 최대 3회, 이후 삭제·재등록 | 180, 10 tick; 3회는 건수 | 프랑크푸르트 공항의 로컬 업무 규칙, 2010-11-03부터 A-CDM 의무 절차. https://cdm.frankfurt-airport.com/content/fraport-company-cdm/en/local-a-cdm-procedure.html |
| Manchester Airport, Airport Collaborative Decision Making FAQ(날짜 not found) | TSAT 발행 전 자유 업데이트, 발행 후 TOBT 최대 5회; 추가 변경 시 기존 TOBT 삭제 후 재입력. FAQ는 향후 Eurocontrol 연계시 카운터 재설정 뒤 3회라고 별도 언급 | 5회 | FAQ 시점 로컬 절차. 미래 전환 여부 not found. https://www.manchesterairport.co.uk/aviation-professionals/airport-collaborative-decision-making/ |
| FAA, EDCT Lookup(날짜 not found) | 동적으로 발행되는 이륙 제한 시각을 출발 45분 이내 재확인 권고 | 90 tick | 재확인 권고이지 45분 동안 변경 불가라는 뜻이 아님. https://www.fly.faa.gov/edct/ |

[관행] 호주 운영 매뉴얼은 안정화 후에도 준비 목표가 기존 승인 시각을 넘거나, 앞 순번 취소/지연으로 자리가 생기거나, 활주로 구성 또는 흐름 통제가 바뀌거나, 시스템 전체의 중요한 변화가 생기면 순서를 다시 계산한다. 출처: Airservices Australia, C-PROC0389 v3 §9.2.2.3–4, 위 URL. 따라서 정책 동결은 물리적 확약과 다르며, 복구 사건마다 어느 제약을 완화하는지 명시해야 한다.

Frankfurt와 Manchester의 숫자가 다르고 삭제·재입력 경로가 있다는 점에서, 변경 횟수 자체는 물리 상한이 아니라 업무·통신 질서다. TAKT에서는 삭제 후 재공개를 허용하더라도 안정성 감사의 누적 횟수와 최초 공지 기준을 초기화하지 않는 것을 제안한다. 공항의 재입력 절차를 숨김 수단으로 복제하지 않는다. 근거: 두 공항 FAQ/운영 페이지(표의 URL); 이식 규칙은 자체 제안.

### 1.3 기술 표준과 법적 제한의 경계

| 자료 | 확인한 내용 | 근거의 한계 |
|---|---|---|
| EUROCAE, ED-141A, 2025, *Minimum Technical Specifications for Airport CDM Systems* | A-CDM 기술·비기능 요구사항을 다루며 EUROCONTROL-SPEC-198을 보완. https://www.eurocae.net/product/ed-141a-minimum-technical-specifications-for-airport-cdm-systems/ | 공개 제품 설명 확인. 유료 조항 전문 및 변경 벌점 수치 not found |
| EUROCAE WG-111, ED-146A, 2025, *Guidelines for Test and Validation Related to Airport CDM Interoperability* | 상호운용성 시험 지침 발행 목록 확인. https://www.eurocae.net/working-group/wg-111/ | 상세 시험 벡터와 항공사 변경 수 목표 not found |
| European Commission, Implementing Regulation (EU) 2021/116, Common Project One | 해당 ATM 기능에서 출발 관리와 A-CDM 통합, 공동 순서 계산 및 실제 이륙에 맞춘 시각 갱신 요구. https://eur-lex.europa.eu/eli/reg_impl/2021/116/oj/eng | 유럽 항공 운용 규정의 적용 범위이며 도로 물류에 직접 적용되지 않음 |
| IEC, IEC 62264-3:2016, *Enterprise-control system integration — Part 3* | 사업 계획·물류(Level 4)와 공정제어(Level 2) 사이의 제조운영 활동 모델 범위 확인. https://webstore.iec.ch/en/publication/33511 | 전체 유료 본문과 구체적 배차 동결 알고리즘 not found |
| ISO·SEMI·VDI·ASTM·SAE | 이번 질문(공지된 미착수 배차의 재계획 횟수/시간 벌점)에 직접 적용 가능한 보편 수치 규정 not found | 관련 분야에 표준이 없다는 뜻이 아니며, 적재와 법적 제약은 §5의 직접 근거를 사용 |

## 2. 자동차 공급망의 실제 확약 — 단순히 '이미 발표됨'으로 처리하지 않는다

### 2.1 UN/EDIFACT와 Odette

UNECE, UN/EDIFACT D.24A, *Delivery schedule message (DELFOR)* 및 D.01C, 데이터 요소 4017. 메시지는 구매자/수요자가 공급자에게 납품 요구와 생산·자재 준비의 권한을 전달하고 수신자가 수락, 거절, 변경 제안을 회신할 수 있게 한다. 계약이 적용 기준이다. 출처: https://service.unece.org/trade/untdid/d24a/trmd/delfor_c.htm ; https://service.unece.org/trade/untdid/d01c/tred/tred4017.htm ; 보조 공개 구판 https://unece.org/fileadmin/DAM/trade/untdid/d97a/trmd/delfor_d.htm .

Odette, 1997-06, *DELINS/DELFOR Implementation Guidelines*, D96A, Part 1, §2.3–2.4. 구매자와 판매자의 책임을 구분하고 품목/납품 단위별 확약 등급을 표시한다. 이 가이드의 기간 예시는 전망 1개월~1년, 확정 납품 1일~1개월이다. 현대의 모든 OEM 계약의 실제 기간이나 강제 표준이 아니다. 출처: https://www.odette.org/uploads/resources/document/OM02_DELFOR-DELINS.pdf .

| 코드 4017 | 의미 | TAKT에 제안하는 대응 |
|---:|---|---|
| 4 | 계획/전망 | 공지된 수요 전망. 자원을 독점하지 않음 |
| 3 | 자재 확약 | 특정 자재 구매·준비 승인; 트럭과 설비는 아직 바꿀 수 있음 |
| 2 | 생산 및 자재 확약 | 생산 준비나 착수 권한을 발행; 실제 착수 상태는 별도 |
| 1 | 확정 | 수량 및 납품 시각 약속; 계약의 정식 변경 경로 적용 |

정의 출처: https://service.unece.org/trade/untdid/d01c/tred/tred4017.htm ; https://www.odette.org/uploads/resources/document/OM02_DELFOR-DELINS.pdf . 코드 번호는 단순 우선순위나 모든 필드의 경직도 점수가 아니다. 예컨대 확정 납품에 동일한 트랙터 ID가 반드시 포함된다는 근거는 not found. 계약상 확정 수량을 보존하면서 같은 의무를 다른 적법한 트랙터로 수행할 수 있는지 여부를 별도로 판단한다.

Volkswagen Group, *VDA 4984 T2 Delivery call-off*, VDA 2.1 / VW 1.9, 2025 인쇄본, Material Logistics §1.1–2. 공개 EDI 실무 가이드는 delivery schedule, JIT call-off 및 순서 호출에 대한 미리보기 등을 구별한다. 그룹 참여 범위와 예외가 명시되므로 Škoda 전체 또는 모든 협력사에 일률 적용한다는 결론은 내리지 않는다. https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/delivery_call_offs/_vda_4984___global_delfor/VDA4984_Lieferabruf_VWGroup_EN.pdf . 원 VDA 전체 유료/별도 배포 문서 및 실제 OEM별 동결 시간은 not found.

### 2.2 Bosch의 서면 변경과 이미 이동 중인 화물

Bosch, 2024-04, *Supplier Logistics Manual* v6.0, C/SCL-PP, pp. 8–9, §2.1–2.2.

| 실무 항목 | 매뉴얼 내용 | 적용 주의 |
|---|---|---|
| Rolling call-off | 최신 발행본이 앞선 호출을 대체 | 기존 수신본/책임 이력까지 삭제한다는 의미가 아님 |
| 생산 허가 | 일반적으로 4주 | FCA의 수량 및 픽업일 기준, DAP/DDP는 공급자 실제 출하일 기준 |
| 자재 허가 | 일반적으로 8주 | 계약상 합의로 변경 가능 |
| 변경 승인 | 생산·자재 허가 변경은 서면, 기간 차이는 합의 | 운송 기사/설비의 단순 변경과 별개 |
| 운송 중 | 일반적으로 도착일 변경 안 함; 예외는 공급자와 Bosch Logistics 합의 | 운행 중 경로 전환은 본 실험 변수에서 제외 |
| 수요 전망 | 허가 기간 바깥 수량은 비구속 전망 | 확정 주문 수량을 지우거나 바꾸는 허가는 아님 |

출처: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf .

이 자료가 중요한 이유: 최신 계획을 반복해서 공유하더라도, 무엇을 변경할 수 있는지와 어떤 승인 절차를 거칠지가 별개다. 4·8주를 TAKT의 8.6일 판 동결 창으로 적용하면 모든 작업을 지나치게 묶을 수 있다. 기간 단위가 다르고 확약 대상도 다르다. 이식할 것은 필드별 확약 등급, 명시적 승인과 변경 사유이며 주 단위 숫자는 운송 동결 설정으로 사용하지 않는다.

## 3. 현재 ERP·TMS·경로 솔버에서 확인된 변경 제어

### 3.1 Oracle Transportation Management — 정차지 계획/추정/실적

Oracle, OTM Cloud 26B, *Shipment Stop Details* 및 *Change Stop Time* (공개 기술 문서; 개별 웹페이지 발행일 not found).

| 상태 또는 기능 | 실제 제품의 동작 | TAKT 적용 |
|---|---|---|
| Planned / Estimated / Actual | 정차지별 세 종류의 도착·출발 시각 관리; 수락 이후 자동 상태 갱신으로 계획 시각을 바꾸지 않음 | 동일 stopId에 promise, eta, actual 필드를 독립 기록 |
| Planned time | 수락 시 확정; 계획자/dispatch manager 변경 권한 | 권한 있는 재확정 이벤트만 PLAN_REVISION |
| Estimated time | 운송인 또는 계획자가 최신 지연을 반영 | 예측값을 계속 갱신 |
| Change Stop Time: Planned | 수락·픽업 통지·적재·운행 등 상태에서 일반 변경 동작 제한 | 변경의 금지와 통제된 예외를 명시 |
| Fixed checkbox | 일부 자동 시간 재계산보다 고정 값을 우선할 수 있음 | 고정값 때문에 실제 불가능한 일정이 되면 TAKT는 검증 실패 처리 |

출처: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/multi_create_shipments/shipment_stop_dtail.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/change_start_date.htm .

특히 Oracle 문서의 예시는 08:00 출발 후 통상 2시간 이동인 정차의 도착을 09:00으로 고정할 수 있음을 설명한다. 이는 소프트웨어의 시간 필드 고정 기능이지 1시간 만에 2시간 거리 운행이 가능하다는 의미가 아니다. 우리 판의 물리 가능성 판정이 고정 입력보다 우선해야 하는 구체적 반례로 사용한다. 출처: 위 Shipment Stop Details. [제안] 이러한 후보는 promise와 ETA 간 충돌로 기록하고, 실제 상태를 조작하지 않으며, 안전한 대체 슬롯으로 재승인한다.

Oracle OTM 25C/26B, *Shipment Status* 및 *Tender Shipment*는 실행 승인 이전, 운송 자원 확보 요청, 수락 등 상태를 구분한다. 26A *Resequence Stops*는 정차 순서를 변경한 후 전체 정차 시간이 다시 계산되고 운송 요율이나 서비스 제공자도 바뀔 수 있다고 설명한다. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/shipment_manager/shipment_status_def.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/tender_shipment.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/shipment_manager/resequence_stops.htm .

이것은 실무에서 '새로운 최적 경로를 계산함', '수락된 운송 배정을 바꿈', '후속 정차를 실제로 전환함'이 다른 권한의 행위임을 보여준다. 본 시험의 재배정은 미착수 공개 작업만을 대상으로 한다.

### 3.2 SAP와 Oracle 공급계획 — 동결 때문에 공급 부족을 뒤로 밀 수 있다

SAP, S/4HANA Cloud Public Edition 2608 및 SAP ERP 6.0 EHP8, *Planning Time Fence*, *Firming Type*, *Firming Planned Orders Using the Planning Time Fence*:

- 자재별 또는 MRP 그룹별로 planning time fence를 설정하고, 근접 조달 제안을 자동 변경으로부터 보호한다.
- Firming type 0은 자동 확정하지 않으며, type 1은 동결 창에 들어오는 기존 조달 제안을 조건에 맞춰 확정하고 새 조달 제안을 창 끝으로 이동한다.
- SAP ERP 지침은 기간 결정 시 자재 최대 리드타임을 고려하도록 안내한다.

출처: https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/cc11ab8ac2144ae7b6e8b4154f5c9075.html ; https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/03127aa0b6a148598335d3dd881d4976.html ; https://help.sap.com/docs/SAP_ERP/85d3fce10e264972a0155c8b46ecf93b/12adce5314894208e10000000a174cb4.html?locale=en-US .

Oracle, Fusion Cloud Supply Planning 26A, *Considerations for Configuring Supply Plan Attributes*의 planning time fence control은 기간 안에서 생산·구매·이동 주문을 새로 만들거나 당겨오지 않지만, 과잉 공급이면 늦추거나 취소할 수 있다고 명시한다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/faspf/considerations-for-configuring-supply-plan-attributes.html .

[확립된 제품 동작, 논쟁적 이식] 이 두 제품의 동결은 기존 계획의 자동 변경을 막는 것 외에도 신규 수요 대응 방법을 바꾸거나 공급을 창 뒤로 밀 수 있다. 따라서 우리 시험에서 공급 부족이 동결 이후로 밀리면 단순히 'MRP에서 쓰는 방식'이라며 받아들이지 않는다. **외부수요와 원래 기한은 변경 불가**, 지연/미완료는 별도 진단한다. 제품 동작은 위 URL, 반증 규칙은 본 조사 제안.

### 3.3 Google Maps Route Optimization API — 이미 계산한 경로에서 순차적으로 잠금을 완화

Google, *Route Optimization API REST v1 — InjectedSolutionConstraint*, 공식 API 문서(연도 not found). 이전 경로를 넣고 시간 및 방문 순번의 임계값을 기준으로 제약 완화 수준을 선택할 수 있다. 두 임계 조건을 함께 설정하면 AND, OR가 필요하면 별도 두 규칙을 제공한다. 출처: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/InjectedSolutionConstraint?hl=en .

| 수준 | 의미 | 우리 적용 제안 |
|---|---|---|
| 완화 없음 | 방문 시작 및 순서 등 유지 | 법적/물리적 확약 중 고정할 필드 |
| RELAX_VISIT_TIMES_AFTER_THRESHOLD | 같은 차량·순서, 시각 완화 | 지연 시 도착 약속 재확정 허용, ETA는 별도 |
| RELAX_VISIT_TIMES_AND_SEQUENCE_AFTER_THRESHOLD | 차량은 유지, 순서 변경 가능 | 아직 착수하지 않은 미래 투어의 일부 변경 |
| RELAX_ALL_AFTER_THRESHOLD | 차량 재배정까지 허용 | 미확약 작업의 전역 복구 |

주의: API는 완화 수준에 따라 방문을 수행하지 않을 수도 있고, 주입한 skippedShipments가 계속 스킵되도록 제약할 수 있다. 이를 그대로 우리 외부수요 삭제로 이식하면 안 된다. 방문 미배정은 별도 명시적 잔존 의무로 남겨야 한다. 근거: 같은 REST 문서. API 기능 공개와 해당 서비스의 구현 소스 공개는 구분한다(내부 솔버 코드 not found).

### 3.4 Timefold — 소프트 변경 벌점의 실무 구현과 수치

Timefold, *Field Service Routing — Real-time planning: minimizing disruption on replanning*, 제품 공개 문서 latest(페이지 발행일 not found). 변경 전후의 차량 교대, 차량 및 방문 시작 시각을 비교하는 소프트 제약을 기술한다. 문서 기본 계수를 자체 표기하면 다음과 같다.

$$
D_j^{TF}=w\left(100\,1[h'_j\ne h_j]+100\,1[v'_j\ne v_j]+|\tau'_j-\tau_j|\right).
$$

$h_j,v_j$는 원래 차량 shift ID 및 차량 ID, 프라임은 변경 후 값이다. $\tau$는 초 단위 서비스 시작 시각, 지표 함수는 0/1, $w$는 설정 가능한 무차원 가중치, $D$는 소프트 점수 벌점이다. 차량과 shift가 모두 바뀌면 200점이다. 30초 tick을 그대로 환산하면 시간 변경 1 tick당 30점(가중치 1 가정)이다. 이것은 화폐가 아니며 실제 재계획 업무비용 측정치도 아니다.

출처: https://docs.timefold.ai/field-service-routing/latest/real-time-planning/real-time-planning-minimize-disruption . 검색 색인에서 계수 및 정의 확인, 직접 페이지 열기는 cache miss. 문서와 독립적으로 실제 서비스 실행/현재 기본값 검증은 not found.

Timefold의 별도 *pinning visits* 문서는 방문 하나를 고정하거나 shift 선두의 연속 구간을 고정하는 두 방식 및 이미 특정 물품을 차량에 적재한 상황을 설명한다. https://docs.timefold.ai/field-service-routing/1.37.x/real-time-planning/real-time-planning-pinning-visits .

[제안] Timefold의 수치를 그대로 택하지 말고 변경의 종류별 상대적 불편, 준비 착수 정도, 수신자 수를 기록한다. 첫 3팔에서는 하나의 안정성 가중치만 바꿔 검증한다. 제품의 100:100:초당 1이라는 비율과 최적 가중치의 관계는 not found. 동일한 최적화 점수 스케일의 제품을 사용한다는 가정도 하지 않는다.

## 4. 실제 항공 복구 도입 성과와 반대 증거

### 4.1 Lufthansa Group·SWISS·Google OPSD — 당일 대응과 후속 재최적화

Toby O. Davies, Daniel Duque, Emily Masten, Tom Tangl, Eric Bruneton, Alejandra Estanislao, Jon Orwant, Daniel Bogado Duffner, Michael Frey, Christian Most (2026), *Decision Support for Schedule Recovery at Lufthansa Group Airlines*, INFORMS Journal on Applied Analytics 56(1), 58–75. 저자는 개발·도입 주체인 Google, SWISS 및 Lufthansa 소속이다. https://doi.org/10.1287/inte.2025.0296 ; 공개 본문 https://pubsonline.informs.org/doi/10.1287/inte.2025.0296 .

도입팀의 시스템은 당일의 긴급 교란 대응과 이후 일정 재최적화를 분리한다. 기재·승객·승무원 자원의 독립 문제를 연결하고, 빠른 실현 가능한 복구 뒤 후속 최적화로 잔여 손실을 줄인다. 실제 운항통제 담당자가 제안 시나리오를 검토하고 실행할 수 있도록 지원한다. 보조 출처: Google Cloud, *SWISS Case Study*, https://cloud.google.com/customers/swiss .

| 지표 | 보고값 및 분모/기간 | 해석 |
|---|---|---|
| 실제 운용 | 2022년 1월~2025년 1월, 1,038일; 공식 계획 발행 6,797회 | 발표 시점으로 나눈 계산상 평균 6.55회/사용일; 개별 항공편의 변경 횟수 아님 |
| 채택 변경 | 222,714건, 운항통제 전체 변경의 26% | 제안 중 채택률이 아니라 전체 운영 변경 중 솔버 제안 실행 비중 |
| 적용 범위 | 항공기/장비 관련 61,192건으로 표현된 영향 규모, 전체 운항편의 24.7% | 원문의 서술 단위가 서로 섞여 있으므로 이 값을 고유 항공기 대수로 해석하지 않음 |
| Schedule Optimizer 효과 | 2025년 1월 기준 CHF 8.5m 운영비, 14.7 kt CO2 절감 | 실무 보고치; 평가된 시나리오 비용 차이 포함. 엄격한 무작위 대조 아님 |
| 전체 OPSD | 초록: EUR 12m, 14 kt CO2 이미 절감; 그룹 확대로 연 EUR 30m, 50 kt CO2 예상 | 초록의 요약 및 전망; 앞 행과 통화·범위·시점이 달라 합산 금지 |
| 수동 대비 전역 변경 | 수동은 다음날 최대 20 rotations, 시스템은 3일 범위에서 100 초과 변경을 정기 수행 | 시간범위가 다른 비교이며 더 많은 변경이 효율·강건성에 도움이 될 수 있다는 운영상의 반례 |

표 출처: Davies et al., 2026, *Impact and Adoption* 및 초록, https://pubsonline.informs.org/doi/10.1287/inte.2025.0296 . 숫자는 도입팀의 보고치이며, 공지 미착수 작업당 변경 횟수 감소율·동결군과 자유군의 통제 비교는 not found.

실무적 차이는 단순 최적화보다 데이터 정합성과 준비·연결 제약이 중요하다는 점이다. 도입 논문은 다음 운항 연결에서 최소 회전 시간을 단지 항공기 유형으로만 결정하지 않고 앞뒤 운항 조건에 따라 구분하며, 연결 시간이 지나치게 빡빡하지 않게 만드는 벌점도 설명한다. 긴급 복구와 이후 개선의 목적을 분리한 설계는 TAKT에서 즉시 조치와 원래 계획 근접 복구를 별도 결정으로 다룰 근거다. 출처: https://doi.org/10.1287/inte.2025.0296 .

[논쟁] 변경 횟수 최소화와 물리적 강건성은 동치가 아니다. 장기 구간의 적극적 재배치로 하류 교란을 줄일 가능성도 있다. 따라서 '100건보다 20건이 항상 좋다'는 가설은 이 자료와 양립하지 않는다. 반대로 미래 계획을 무제한 다시 발표하는 것이 좋은지도 검증된 것이 아니다. 이 프로젝트의 연구 범위에서는 같은 외생 상황에서 근접 계획의 변경이 실제로 불필요했는지를 확인하는 것이 목적이다.

### 4.2 Continental Airlines — 규정과 인력 확약을 포함하는 복구

Gang Yu, Michael Argüello, Gao Song, Sandra M. McCowan, Anna White (2003), *A New Era for Crew Recovery at Continental Airlines*, Interfaces 33(1), 5–22. CALEB Technologies의 CrewSolver 도입팀은 승무원 재배치에서 법규, 계약, 근무 품질과 원 일정 복귀를 고려했다고 보고한다. 2001년 주요 교란에 한해 약 USD 40m 절감으로 추정했으며 INFORMS 2002년 Edelman Award의 사례다.

출처: https://doi.org/10.1287/inte.33.1.5.12720 ; https://www.informs.org/Recognizing-Excellence/Award-Recipients/Continental-Airlines2 .

분모는 2001년 주요 교란의 운영비 절감 추정이며 전체 항공편당 절감액, 미착수 변경 비율, 변경 벌점 단독의 효과가 아니다. 원시 비용 로그, 일별 이전/이후 계획 버전, 동결 제약의 단독 기여도는 not found. [제안] TAKT에서 트랙터와 운전자 가능 시간을 분리하고, 복구 시 다음 휴식 의무까지 확인한다. 법규 완화를 벌점으로 매수하지 않는다.

### 4.3 EUROCONTROL A-CDM 17개 공항의 운영 성과

EUROCONTROL, 2016-03, *A-CDM Impact Assessment, Final Report* (공개 페이지 2016-04-18). 17개 완전 도입 공항 자료를 기반으로 현지 및 네트워크 영향을 평가한다.

| 보고 지표 | 수치/단위 | 단위와 한계 |
|---|---|---|
| 평균 taxi-out 절감 | 출발당 0.25~3분 | 공항별 평균 개선 범위이지 개별 항공편 신뢰구간 아님 |
| 평균 일정 준수 개선 | 항공편당 0.5~2분 | 공항별 보고 개선 범위 |
| 주기장 배정 개선 | 17곳 중 11곳이 유의미한 혜택 보고 | 응답/운영 평가이지 p값 기준이 확인된 통계적 유의성은 아님 |
| Prague 예시, 2015 | 이륙시각 정확성 평균 오차로 보고된 값 7→1.5분; 정확성 표준편차 11.8→5.5분(T-DPI-s), 4.3분(A-DPI) | 메시지 단계 및 관측 조건이 다름; 원시 시각의 signed/absolute 산식과 동일 모집단 재계산 not found |
| Prague 예시, 2015 | ATFM delay share index 1.0→0.9; 약 11,600분 적은 ATFM 지연, EUR 0.8m 추정 | 네트워크 지연 비용 추정; 제조 OTIF와 직접 비교 불가 |

출처: https://www.eurocontrol.int/sites/default/files/2019-04/a-cdm-impact-assessment-2016.pdf ; https://www.eurocontrol.int/publication/airport-collaborative-decision-making-cdm-impact-assessment . 보고서 요약 및 Prague 사례 확인. 공항별 교란 대응 정책, 데이터 품질, 공항 용량 등 여러 변경을 함께 포함한다. 30분 동결 또는 세 번의 변경 제한만 독립적으로 바꾼 실증은 not found.

[제안] 도착 예측에 대해서는 다음 지표를 따로 계산한다. 이 식은 위 보고서의 정확한 재현 공식이 아니라 우리 시뮬레이터의 계측 정의이다.

$$
MAE_h=\frac{1}{|E_h|}\sum_{(j,k)\in E_h}|\hat a_{jk}-a_j|,\quad
Bias_h=\frac{1}{|E_h|}\sum_{(j,k)\in E_h}(\hat a_{jk}-a_j).
$$

$\hat a_{jk}$는 발표된 ETA, $a_j$는 실제 도착 tick, $E_h$는 실제 도착을 관측할 수 있고 예측 리드타임 구간 h에 속하는 (정차지 ID, 예측 시점) 쌍 집합. 단위 tick; 분으로 보고할 때 0.5를 곱한다. 표본 수와 미도착·검열 건을 함께 기록한다. 잦은 ETA 갱신만으로 안정성 감소라고 보지 않는다.

### 4.4 실무와 논문 사이의 주요 간극

| 일반적인 연구 가정/비교의 위험 | 현장 근거 | TAKT 판단 |
|---|---|---|
| 항상 전역 최적해를 계산해서 실행 | OPSD는 당일 대응 시간제한과 후속 재최적화를 구분 | 빠른 가능해와 더 느린 미래 최적화의 역할을 분리. https://doi.org/10.1287/inte.2025.0296 |
| 모든 작업의 변경 비용을 하나로 취급 | 납품·생산·자재 허가는 서로 다름 | 필드별 확약 상태와 작업 준비 단계를 별도. https://service.unece.org/trade/untdid/d01c/tred/tred4017.htm |
| 자원별 순차 결정만 하면 충분 | ROADEF/Amadeus 공식 문제 제기가 기재 변경의 승무원·여객 파급을 지적 | 도크/상류/조립 연결 의무까지 전체 검증. https://roadef.org/challenge/2009/en/sujet.php |
| 계획 고정은 물리 가능성을 보장 | OTM의 fixed time은 계산된 이동시간보다 이른 시각도 고정 가능 | 시간 필드와 실제 경로 검증의 분리. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/multi_create_shipments/shipment_stop_dtail.htm |
| 동결은 언제나 생산을 안정화 | SAP/Oracle은 새 공급의 창 안 배치 제한이나 이월 가능 | 기간 뒤로 부족을 미루는 효과를 실패로 판정. https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/03127aa0b6a148598335d3dd881d4976.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/faspf/considerations-for-configuring-supply-plan-attributes.html |

## 5. 트럭·트레일러·화물의 분리와 정차별 적재 가능성 재확인

### 5.1 운송 실무의 직접 근거

[확립] EU Directive 2014/47/EU, 2014, Annex III, I, 도로 검사 적재 안전 원칙은 화물 무게에 대해 전방 0.8배, 측방과 후방 각 0.5배에 해당하는 힘에 견디고 전도도 방지하도록 하며, 적재 분포는 허용 최대 및 필요한 최소 축하중을 고려한다. 이 부속서는 EN 12195-1, EN 12640, EN 12642 등 관련 규격을 나열한다. https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02014L0047-20220927 .

영국 DVSA, 2023, *Securing loads on HGVs and goods vehicles — 2. Load securing: the basics*는 중간 정차에서 화물 일부를 싣거나 내리면 전체 중량, 개별 축하중, 고정 및 안정성에 미치는 영향을 고려하도록 한다. 총중량이 감소해도 특정 축이 과부하될 수 있는 diminishing load effect가 핵심이다. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics .

영국 지침은 독일·한국·일본·미국 법령을 대체하지 않는다. 주 실험에서는 기존 판의 법규와 자원 제약을 유지한다. EU 운전·휴식 관련 근거: Regulation (EC) No 561/2006, https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 . 새 축하중/고정 모델이 필요하면 A/B/C 공통 검증기 또는 별도 구조 변경 실험을 명시한다. 기존 판이 이미 어느 수준까지 축하중을 계산하는지 not found.

### 5.2 자체 최소 상태 모델

| 객체 | 상태 |
|---|---|
| tractor | 위치, 운전자, 결합 트레일러 ID, 자체 질량·축별 제약, 운행/정비 가능성 |
| trailer | 위치, 결합 트랙터 ID, 차체 무게/치수, 킹핀과 축 위치, 적재 위치·고정 상태 |
| freight | 화물 ID/수량/질량/부피, 준비 시각, 픽업·배송 의무, 현재 보관/차량 위치 |
| stop | 자원 예약, 서비스 종류, 처리 시간, 출발 전 재검증 상태 |
| production job | 수량, 원 기한, 준비/착수/완료 상태, 재고 필요량, 설비·작업 배정 |

정차 s에서 품목 i 수량에 대한 보존:

$$
q_{i,r,s+1}=q_{i,r,s}+p_{i,r,s}-d_{i,r,s},\quad q_{i,r,s+1}\ge0.
$$

$q$는 트레일러 r의 탑재 수량(개 또는 해당 품목 기본 단위), $p,d$는 해당 정차에서 실제 실은/내린 수량. 모든 화물의 위치·잔여 의무는 동시에 갱신한다. 적재 중량 $M_r=m_r+\sum_i m_iq_{i,r}$, $m_r$는 빈 트레일러 질량 kg, $m_i$는 품목 단위 질량 kg/개. 차량별 허용 중량, 축별 제한, 부피, 결합 가능성, 고정, 시간창, 재고·운전자 시계 검증은 각각 독립한다.

$$
a_{s+1}\ge a_s+h_s+\ell_{s,s+1}+b_s.
$$

$a_s$는 서비스 시작 tick, $h_s$는 서비스 및 필요한 정차지 준비 tick, $\ell$은 이동 tick, $b_s$는 그 사이 추가 법정 휴식/대기 tick(서비스와 중복해서 세지 않음). 실제 ETA는 해당 제약을 충족하는 예측을 사용하며 고정 예약을 충족하지 못하면 위반 후보로 표시한다.

[자체 파생식] 두 지지점(킹핀 0, 트레일러 축 그룹 L m)에서 정지, 수평, 준정적 반력을 가정할 경우:

$$
R_A/g=\frac{m_rx_r+\sum_i m_iq_ix_i}{L},\quad R_K/g=M_r-R_A/g.
$$

$R_A,R_K$는 N, $g$는 중력 가속도 m/s², $x_r,x_i$는 킹핀 기준 종방향 질량중심 m, L은 양 지지점 간 거리 m. $R/g$는 kg 상당의 축하중 표기다. 트랙터 축간 거리 $L_t$, 킹핀 위치 $x_K$ (앞축 기준 m)일 때 트랙터 앞/뒤축의 추가 kg 상당 하중은 각각 $(R_K/g)(1-x_K/L_t)$, $(R_K/g)x_K/L_t$. 자체 유도한 정적 모멘트 보존식이며 실차 다축 서스펜션·동하중·타이어·미끄럼·고정 강도 모델을 대체하지 않는다. 실차 허용값은 제조사 및 실제 관할 규정의 값을 넣어야 한다. 관련 안전 근거: https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02014L0047-20220927 ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics .

### 5.3 재현용 '화물을 덜었는데 위반' 시험 (실제 차량 제원 아님)

[가정/수학적 합성 fixture] 트레일러 지지점 간 8 m, 공차 4 t의 질량중심 x=4 m, 앞 화물 A=6 t at x=2 m, 뒤쪽 오버행 화물 B=2 t at x=10 m. 이 오버행 위치의 구조·치수 허용은 fixture 가정이다. 트랙터 공차 앞 4 t, 뒤 3 t, 축간 4 m, 킹핀 x=3.6 m. 예시 축 허용값: 트랙터 뒤축 8.6 t, 다른 조건은 만족한다고 가정. 8.6 t는 법령/제조사 제원이 아니다.

| 상태 | 트레일러 총 t | 킹핀 하중 t 상당 | 트레일러 축 t 상당 | 트랙터 앞/뒤축 t 상당 | 합성 뒤축 판정 |
|---|---:|---:|---:|---|---|
| A+B 적재 | 12 | 6.0 | 6.0 | 4.60 / 8.40 | 통과 |
| 첫 정차에서 B만 하차 | 10 | 6.5 | 3.5 | 4.65 / 8.85 | 실패 |
| 대체 순서: A만 먼저 하차 | 6 | 1.5 | 4.5 | 4.15 / 4.35 | 해당 최대치만 통과 |

계산: 최초 $R_A/g=(4×4+6×2+2×10)/8=6$ t. B 하차 후 $(4×4+6×2)/8=3.5$ t, 킹핀 6.5 t. 조합차 총질량은 19→17 t인데도 트랙터 뒤축 8.40→8.85 t가 된다. 마지막 행은 최소 축하중·고정·시간 등 다른 조건을 통과했다고 단정하지 않는다. 가정과 산식은 자체 구성; 현장 문제의 근거는 DVSA diminishing load 지침 및 EU Annex III의 축하중 원칙(위 URL).

이 fixture에서 B를 먼저 내리는 일정이 공개되어 있더라도 출발 승인을 내리면 안 된다. B를 내리기 전 미착수 범위의 순서를 바꾸거나 안전한 재배치/고정을 실행하고 다시 검증한다. 트랙터만 교환하는 경우에도 트레일러 위치와 실제 연결, 새 트랙터 축하중, 운전자 시간을 확인한다. 트레일러를 다른 도크에 남겨두고 화물이 트랙터와 함께 순간 이동하는 재계획은 실패다.

## 6. 현장형 복구 결정 수식 — 비용 장부와 변경 정책을 분리

[제안] 일반 보고서의 모형 전체를 반복하지 않고, 제품과 운영 문서에서 확인한 **필드별 잠금, 승인된 재계획, 제한적 변경, ETA와 예약 분리**를 구현하는 최소 조건을 정의한다.

### 6.1 공개 계획과 변경 카운터

- $P^0$ 최초 공지. 최초 수신자·시각, 작업 ID, 자원, 수량, 순서, 약속 시간창을 보존한다.
- $P^-$ 직전 실제 공지본. 비교 기준이며 후보 점수의 변화만으로 갱신하지 않는다.
- $P$ 미공개 후보. 후보 탐색 횟수에는 제한이 있을 수 있으나 공개 개정과 별도다.
- $S_k$ 실제 물리 상태 및 최신 예측. 실제 이력과 ETA를 포함하고 사실에 맞춰 수정 가능.
- $U_k$ 시점 k 이전에 공지되었고 아직 착수하지 않은 작업 집합. 최초 공지 및 완료는 개정 분모에 혼입하지 않는다.

$g_{jf}$는 작업 j의 계획 필드 f 값(트랙터/트레일러/운전자/화물/순서/설비/예약 등), $g^-_{jf}$는 이전 공개값. 의미 있는 범주 변경 또는 사전 확정한 시간 허용범위 초과를 $d_{jf}=1$로 두고 아니면 0으로 둔다. 순서는 고유 ID 선후관계 기준으로 측정하고 새 방문 삽입에 따른 숫자 인덱스 변화만으로 세지 않는다.

$$
z_j=\max_f d_{jf},\quad
r_j^{(k)}=r_j^{(k-1)}+z_j,\quad R=\sum_k\sum_{j\in U_k}z_j.
$$

$z_j$ 단위 0/1, $r_j$ 누적 작업 개정 건, R 전체 개정 건. A→B→A는 두 번이며 삭제·재공지를 하면 같은 의무 ID 아래 기록한다. 시간창 변경은 최초 및 직전 공지 대비 tick을 별도 보고한다. ETA 이벤트는 $z_j$가 아니다. 기사의 ETA가 바뀌고 도크 예약을 그대로 유지하면 z=0; 예약을 바꾸면 z=1이다. 도로 주행 중 목적지·다음 방문을 바꾸는 중도 전환은 별도 사건이며 본 시험에서는 기존 규칙을 모든 팔에 유지한다.

근거: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/multi_create_shipments/shipment_stop_dtail.htm ; https://cdm.frankfurt-airport.com/content/fraport-company-cdm/en/local-a-cdm-procedure.html ; https://service.unece.org/trade/untdid/d24a/trmd/delfor_c.htm . 위 지표는 자체 정의이며 표준에서 요구하는 산식이 아니다.

### 6.2 확약은 필드별로 잠근다

각 작업·필드에 $H_{jf}\in\{0,1\}$ (실제 또는 비면제 확약), $F_{jf}\in\{0,1\}$ (근접 정책 동결), $e_{jf}\in\{0,1\}$ (승인된 정책 예외)를 둔다.

$$
d_{jf}\le 1-H_{jf},\qquad d_{jf}\le 1-F_{jf}+e_{jf}.
$$

$F_{jf}=1$ 조건은 예를 들어 직전 약속시각 $s^-_j$까지 남은 시간이 준비기간 $f_{jf}$ 이하이거나 해당 작업의 freeze 진입 사건이 있었을 때다(모두 tick). $s^-_j$를 일부러 밀어서 잠금이 자동 해제되지 않게 잠금 진입 후엔 승인된 해제 사건을 요구한다. $e_{jf}$는 정책만 해제할 수 있으며 $H_{jf}=1$을 무효화하지 못한다.

예: 실제로 화물 B가 트레일러 R에 실려 있으면 위치·재고 상태는 모든 팔에 동일한 불변 제약이다. 적법한 하역/재결합을 실제 새 작업으로 계획하는 것은 가능하나, 이미 발생한 상차 사실을 소급 변경할 수 없다. 설비에 실제 배치가 착수했다면 해당 실행 역사를 바꾸지 않는다. 확정 납품 수량의 유지와 트랙터 교체 가능성은 독립이다.

정상 변경 예산 B_k(건/결정)과 예외를 분리하기 위해 $E_j$를 변경 작업의 예외 여부(승인 기록과 연결)라 하면,

$$
\sum_{j\in U_k} z_j(1-E_j)\le B_k,\qquad \sum_{j\in U_k} z_j E_j \text{ 는 별도 보고}.
$$

$z_jE_j$는 필요하면 보조 이진변수 $u_j$로 선형화($u_j\le z_j,\ u_j\le E_j,\ u_j\ge z_j+E_j-1$). 예외가 아닌 변경 필드가 함께 포함된 경우는 정상 예산에서 차감하거나 혼합 변경 분리 규칙을 사전에 고정한다. 예외를 무한정 지정해 예산을 회피하지 않는다.

근거: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/InjectedSolutionConstraint?hl=en ; https://www.airservices.gov.au/noc/filex.asp?file=A-CDM%5C%5C%5C%5C%5C%5C%5C%5CA-CDM_Procedure_Manual.pdf ; https://docs.timefold.ai/field-service-routing/1.37.x/real-time-planning/real-time-planning-pinning-visits . 이 식과 예산은 본 조사 설계이며, 운항 표준에서 그대로 가져온 식은 아니다.

### 6.3 같은 원 후보 점수를 사용한 복구

시점 k의 공통 상태 $S_k$, 공통 후보 집합 $\mathcal C_k$, 모든 법적/물리적 제약을 적용한 집합 $\mathcal F(S_k)$, 기존 최대화 원점수 $Q(P|S_k)$를 정의한다. 안정성 비용은 평가 장부에 추가하지 않고 후보 선택 단계에만 적용한다.

$$
P_k^*=\arg\max_{P\in\mathcal C_k\cap\mathcal F(S_k)}
\left[Q(P|S_k)-\lambda_c\sum_j w_j z_j-\lambda_t\sum_j w_j |s_j-s^-_j|\right].
$$

$w_j$는 고정 무차원 영향 가중치(첫 실험 1), $\lambda_c$는 기존 점수 단위/변경 작업, $\lambda_t$는 점수 단위/tick. 착수시각이 없는 이월/미배정은 변경 상태로 기록하고 허구의 시각을 만들어 시간 벌점을 계산하지 않는다. 기존 Q가 최소화 비용이면 부호를 바꾼다. Q가 G/tick 등의 점수라면 벌점 역시 같은 점수 단위가 되어야 한다. 화폐 장부에 임의로 섞지 않는다.

두 후보 keep, switch가 법적·물리적으로 모두 가능하며 다른 변경이 없다면 변경 조건은

$$
Q_{switch}-Q_{keep}>\lambda_c\Delta Z+\lambda_t\Delta U.
$$

$\Delta Z$는 이번 비교의 변경 작업 수 차이, $\Delta U$는 약속 시간 편차 tick 합의 차이. 동점은 기존 공지를 유지하는 규칙을 모든 팔 공통으로 정한다(기존 타이브레이커 변경이라면 별도 명시). 시간·건수의 벌점 수치는 Timefold에서 구현 가능성만 확인했으며 TAKT 최적값은 not found. 출처: https://docs.timefold.ai/field-service-routing/latest/real-time-planning/real-time-planning-minimize-disruption ; https://doi.org/10.1287/inte.2025.0296 .

복구 window $[t_k,t_k+H]$를 사건마다 앞으로 이동한다. H와 의사결정 간격은 세 팔 공통, 사용 가능한 정보는 당시의 상태까지만. 의무가 H를 넘으면 없어진 것으로 취급하지 않는다. 후보 평가 중 새 물리 사건이 발생해 snapshot이 무효가 된 경우, 최신 상태에서 재검증 후 원자적으로 공지한다. 이미 공지된 계획을 후보 생성 중 간헐적으로 내보내지 않는다.

### 6.4 예외 규칙 — 안전 보존, 영향 평가, 수신 확인

| 상황 | 처리 | 운영 근거 |
|---|---|---|
| ETA만 소폭 변동, 기존 예약 유효 | ETA만 최신화, 개정 없음 | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/multi_create_shipments/shipment_stop_dtail.htm |
| 예약보다 준비 예상이 늦음 | 늦음을 즉시 표시. 기존 슬롯 불가능하면 정책 예외 검토, 새 슬롯 확정, 수신 확인 | https://www.airservices.gov.au/noc/filex.asp?file=A-CDM%5C%5C%5C%5C%5C%5C%5C%5CA-CDM_Procedure_Manual.pdf |
| 앞 순번 취소/시설 용량 회복 | 미착수 작업에 유효한 빈 슬롯을 제안; 실제 확약 보존 | 같은 Airservices URL |
| 장비 고장/운전자 휴식/적재 불가 | 불법·불가능 후보 제외. 적법한 대체를 찾거나 작업을 잔존 의무로 보류. 예외 승인으로 불법 운행 허용 금지 | https://doi.org/10.1287/inte.33.1.5.12720 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 |
| 순수 점수 소폭 이득 | 하드·정책 고정 준수; 소프트 팔에서는 변경 이득이 벌점보다 클 때만 | https://docs.timefold.ai/field-service-routing/latest/real-time-planning/real-time-planning-minimize-disruption |
| 한 공장 변경이 연쇄 부족을 일으킬 가능성 | 도크, 상류, 조립의 후속 연결을 평가하고 필요시 후보 범위 확대 | https://roadef.org/challenge/2009/en/sujet.php ; https://doi.org/10.1287/inte.2025.0296 |
| 이미 이동 중인 화물/실행 중 생산 | 기존 물리 사건 보존. 별도 인계·하역 등의 가능한 거래만; 중도 전환은 실험 처치 아님 | https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |

위 처리열은 자체 업무 계약 초안이다. 안전 조치에 대한 예외 승인이 필요하다는 뜻은 아니며 법적·물리적으로 필요한 정지·안전 조치는 즉시 수행한다. 사람이 없는 게임에서는 승인자를 별도 외생 변수가 아닌 공통 사전 규칙/기계 판정으로 구현하고 모든 팔에서 동일하게 기록한다.

## 7. 공개 인스턴스, 코드 및 현장 교란 데이터

실제 운항사 ERP/OCC의 전체 데이터는 공개 자료의 상당수가 결과와 메시지 정의 수준에 머문다. 일반 조사본의 학술 데이터 목록에 없는 운영 소스를 중심으로 다음과 같이 분리한다.

| 소스 / 저자·연도 | 실제 획득 가능 정보 | 재현 용도 및 제한 | URL |
|---|---|---|---|
| Amadeus/ROADEF Challenge 2009 (기존 일반 조사와 중복, 산업 벤치마크이므로 재사용) | 공식 항공 복구 문제, 인스턴스, checker 진입점, 순위/평가 | 공개 기준해 검증; 항공사 실제 공지·수락 로그 아님 | https://roadef.org/challenge/2009/en/sujet.php ; https://roadef.org/challenge/2009/en/instances.php ; https://roadef.org/challenge/2009/en/verif.php |
| IATA AIDX, 표준 가이드·스키마·샘플 메시지 | 공개 다운로드 진입점 | 메시지 상태 및 버전 교환 fixture. 실제 동결 효과/시간대별 후보 점수 아님 | https://www.iata.org/en/publications/info-data-exchange/ |
| FAA ATCSCC Advisory Database | 날짜와 유형(ground stop, ground delay, flow programs 등) 선택 | 실제 외생 용량 교란 사건을 설계하는 원자료, 개별 승객·기재 확약 not found | https://www.fly.faa.gov/adv/advAdvisoryForm |
| FAA OPSNET | 공식 일별 운영 및 지연 집계, 공개 공개시차 존재 | 공항 수준 지연 기초 분포, 계획 버전별 불안정성 복원 불가 | https://www.aspm.faa.gov/opsnet/sys/main.asp |
| EUROCONTROL ADRR | 실제 항공기 궤적/공역 정보의 연구용 상세 자료 | 로그인/이용 조건 적용; 무제한 익명 공개 전체 데이터셋 아님. 접근 승인·다운로드 미실행 | https://www.eurocontrol.int/dashboard/aviation-data-research |
| Timefold Solver Community, Apache-2.0 공개 레포 및 Quickstarts | Java/Kotlin 솔버 및 vehicle-routing, flight-crew-scheduling, food-packaging 등의 예제 | 하드/소프트 제약, pinning, 기본 이동 가능성의 단위 시험. 실항공 복구 데이터/상용 Field Service 모델과 동일 소스 아님 | https://github.com/TimefoldAI/timefold-solver ; https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/README.md ; https://github.com/TimefoldAI/timefold-quickstarts/blob/stable/use-cases/vehicle-routing/README.md |
| Google Route Optimization API REST 명세 | 이전 경로 주입 및 제약 완화 인터페이스 | API 요청 fixture 재현 가능, 서비스 내부 소스와 항공 실측 인스턴스는 not found | https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/InjectedSolutionConstraint?hl=en |
| Lufthansa OPSD (Davies et al., 2026) / Continental CrewSolver (Yu et al., 2003) | 운영 시스템 설계 및 정량 성과 논문 | 동일 실제 입력·이전 발표 버전·수정 사유·실행 결과를 제공하는 공개 패키지 또는 솔버 원코드 not found | https://doi.org/10.1287/inte.2025.0296 ; https://doi.org/10.1287/inte.33.1.5.12720 |

공개 레포 README와 데이터 접근 페이지 확인까지 수행했으며 실제 다운로드·컴파일·checker 실행은 not found. 기존 조사본의 Delft 공개 교란 데이터 및 별도 연구 코드(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md §5)를 참고하되, 이번 보고서에서 새로운 현장 실측 데이터라고 중복 계상하지 않는다.

### 7.1 FAA 공개 사건 기반 재현 시나리오

FAA ATCSCC, 2025-04-11, Operations Plan ADVZY 058: SAN의 저시정에 따른 ground stop 후 ground delay program 전환이 기록되어 있다. https://www.fly.faa.gov/adv/adv_otherdis?adv_date=04112025&advn=58&facId=ATCSCC&title=ATCSCC+ADVZY+058+DCC+04%2F11%2F2025+OPERATIONS+PLAN&titleDate=04%2F11%2F2025 .

FAA ATCSCC, 2025-07-03, Operations Plan ADVZY 099: 뇌우 관련 다수 공항의 ground stop 및 ground delay program 전환 전망을 기록한다. https://www.fly.faa.gov/adv/adv_otherdis?adv_date=07032025&advn=99&facId=ATCSCC&title=ATCSCC+ADVZY+099+DCC+07%2F03%2F2025+OPERATIONS+PLAN&titleDate=07%2F03%2F2025 .

[제안] 이 공개 사건을 각각 단일 도크 일시 중단→제한 처리로 재개, 상호 의존한 다수 도크의 동시 용량 감소→단계적 회복으로 이식한다. 공개 사건이 실제 제조 도크의 확률이나 지속시간을 제공하는 것은 아니다. 테스트의 12, 24, 60 tick 같은 지속시간은 합성 값으로 명시하고, 외생 이벤트 파일을 사전에 세 팔 공통으로 고정한다. 교란 정보가 나중에 바뀌었을 때는 당시 공개된 정보만 알고 있는 상태에서 복구한다(미래 통지 미리보기 금지).

## 8. TAKT 29대 비교 — 실무형 시험 계약

### 8.1 동일하게 유지할 것

프로젝트 요약에 따르면 1 tick=30초, EU-LEIPZIG 한 실행 24,780 tick(약 8.6일), 기존 장부는 정지·지각·트럭 및 재고 등 비용을 포함하며 OTIF는 실행 내 기한이 돌아오는 작지의 정시 종료 비율이다. 이전 29대 짝 비교 관행과 별도로 이번 효과는 미측정이다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

기존 체크리스트에는 차량이 할 일 목록 소진 뒤 다음 계획을 받는 구현이 언급되어 있다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md . 따라서 실제 배차에서 공지 이후 미착수 배정 개정이 발생하는지 우선 계측한다. 공개 범위를 확대하는 기능은 실험 처치와 섞지 않고, 없다면 별도 구조 변경 대조를 둔다.

| 통제 항목 | 규칙 |
|---|---|
| 차량 자원 | 기존 29대 그대로. 트랙터 분리 모델이 있으면 동일 트랙터·트레일러 수와 운전자 수, 위치, 초기 결합을 유지. 새 트레일러를 암묵적으로 추가하지 않는다 |
| 외부 수요 | 작지 ID, release/due/quantity 및 외생 교란 시간은 세 팔 공통 |
| 물리·법규 | 기존 운전·휴식, 적재, 도크, 재고, 설비 제약과 현재 중도 전환 정책 그대로 |
| 예측 | 동일 정보 시점, 동일 ETA 계산, 동일 후보 생성기·점수 함수·평가 시간·결정 주기 |
| 공개 | 같은 최초 공지 범위·공개 조건, 수신 이벤트 및 예약 취급 기준 |
| 장부 | 비용 항목, 단가, 정지 비용 발생 조건, 완료시 지각 부과, 종료시각과 OTIF 분모를 그대로 |
| 난수 | 동일 시드 짝, 외생 이벤트는 의사결정 RNG 소비 순서에 따라 달라지지 않도록 사건 키 또는 별도 스트림으로 봉인 |
| 평가 | 승인 판정 계약과 통계 절차 사전등록. 실제 허용 비용 상한·OTIF 허용폭 숫자는 not found; 임의 변경 금지 |

### 8.2 세 팔의 실험 레버

| 팔 | 기존 하드 확약 | 미착수 소프트 확약 | 추가 안정성 벌점 |
|---|---|---|---|
| A 자유 재계획 | 공통 보호 | 기존 후보에 대해 자유 | 0 |
| B 근접 동결 | 공통 보호 | 약속이 준비시간 이내면 고정, 사전 승인 예외만 | 0 |
| C 소프트 변경 벌점 | 공통 보호 | 후보 탐색 허용 | $\lambda_c>0$, 필요시 $\lambda_t>0$ |

첫 비교에서 별도 정상 변경 예산은 무한대(제약 미적용)로 고정하고, 이후 보조 비교에만 건수 상한을 적용해 동결과 벌점의 효과를 섞지 않는다. 창을 고르는 사전 근거로 호주 30분 안정화(60 tick)를 참고하고 **실험 가정** F={15,30,60}분을 개발 시드에서 시험할 수 있다. 현장의 실제 도크/설비 준비시간을 측정해 검증 전에 고정한다. 상용 기본값·생산 주 단위 허가를 그대로 사용하지 않는다.

[제안] 점수 규모 S를 동일 후보 스냅샷의 정상적인 작은 이득 크기에서 정하고 λ_c={0.25S,0.5S,S,2S}를 개발용으로 비교한다. 최초 비교는 시간 변경 항을 0 또는 하나의 사전고정 값으로 두고, 필드별 가중치는 이후 분리 연구. 추가 예산 실험 B={1,3,5} 변경 작업/결정은 공항의 3·5회 규칙과 달리 전체 복구 회차당 작업 수를 세는 자체 가정이며 업계 권고값이 아니다. 적절한 범위 not found. 출처(운영 참고점): https://www.airservices.gov.au/noc/filex.asp?file=A-CDM%5C%5C%5C%5C%5C%5C%5C%5CA-CDM_Procedure_Manual.pdf ; https://cdm.frankfurt-airport.com/content/fraport-company-cdm/en/local-a-cdm-procedure.html ; https://www.manchesterairport.co.uk/aviation-professionals/airport-collaborative-decision-making/ .

### 8.3 실제 실행 전 통과할 계산 가능한 29대 fixture

[합성 시험] 29대 중 27대는 동일한 확약된 일을 진행. 나머지 두 차량의 다음 미착수 운송 의무 j1, j2는 최초 P로 공지되어 있다. Q는 두 작업의 트랙터 배정을 서로 교환하는 대체 후보, 화물과 트레일러는 실제 위치·인계 가능성·수량을 보존하고 공통 검증기를 통과한다는 초기 가정이다. 두 작업 시작은 tick 50, F=60 tick. C는 작업 변경 1건당 2점, Q(P), Q(Q)는 공통 가상의 기존 점수(클수록 좋음). 시각 약속과 다른 자원은 유지한다.

| 결정 tick | 원점수 P | 원점수 Q | A 자유 | B 동결 | C 소프트 |
|---:|---:|---:|---|---|---|
| 최초 공지 | — | — | P | P | P |
| 0 | 50 | 51 | Q | P | P |
| 10 | 52 | 50 | P | P | P |
| 20 | 50 | 53 | Q | P | P |
| 30 | 50 | 57 | Q | P | Q |
| 실제 공지 변경 회차 | — | — | 3 | 0 | 1 |
| 작업 개정 건 | — | — | 6 | 0 | 2 |

C에서 교환은 두 작업의 개정이므로 총 벌점 4점. 처음 세 번의 미세한 이득 1~3점은 변경하지 않으며 마지막 7점은 변경한다. 모든 팔 공통 기회 분모는 2작업×4결정=8, 개정률 A=6/8=75%, B=0%, C=2/8=25%. 고유 공지 작업 2개 기준 개정 건/작업은 3, 0, 1이다. 나머지 27개 하드 작업은 이 비교의 변경 기회 분모에 넣지 않는다. 이는 알고리즘 sanity test이며 실측이 아니다.

추가 예외 fixture: tick 30에서 P의 트랙터가 고장으로 운행 불가능하고 Q만 적법하다고 공통 입력을 바꾸면 B도 고장에 대한 정책 예외를 기록하고 Q를 선택하거나 공통 물리 복구가 가능해질 때까지 보류해야 한다. P를 실행하면 실패. 법적 제약은 동결 해제의 대상이 아니다. (§5.3의 하차 후 축하중 위반도 같은 방식으로 테스트.)

추가 ETA fixture: tick 10에서 예상 도착이 8 tick 늦어졌으나 기존 도크 여유 내 도착 가능하면 ETA를 업데이트하고 P/Q의 약속 자체를 수정하지 않은 팔의 개정 횟수는 증가하지 않아야 한다. 여유를 넘겨 슬롯을 실제 변경하면 해당 작업의 개정이 발생한다.

### 8.4 반증 fixture — 안정성이 좋아 보이는 가짜 개선

[합성 반례] 위 시험에서 P를 유지하면 결정적 부품이 늦고, Q는 적법하게 일찍 배송한다고 가정한다. P의 결과로 수요가 있으나 재료 부족 때문에 시작할 수 없는 공장 정지가 12 tick, 수량 $q$ 작지의 완료 지각이 12 tick이며 종료 전 완료하고 기타 비용은 같다고 하자.

$$
L_B-L_C=12c_{idle}+12q c_{late},\qquad
OTIF_B-OTIF_C=-1/N_{due}
$$

$c_{idle}$=해당 공장 기존 정지 비용 G/tick, $c_{late}$=해당 작지 지각 단가 G/(수량·tick), $N_{due}$=공통 실행 내 기한 도래 작지 수. 이 경우 B의 개정이 0이어도 승인 계약 비용/OTIF를 벗어나면 실패한다. 정책 예외가 이미 사전에 정의한 임계조건에서 발동한다면 B의 추가 변경을 기록하고 비교한다.

더 강한 반례: B가 늦은 작지를 실행 종료 T 뒤로 밀어 완료시 지각 비용을 회피한다고 가정한다. 기존 장부는 해당 시점까지 지각 비용을 0으로 기록하지만, 이는 업무 개선의 증거가 아니다. 기존 장부는 수정하지 않고 다음 진단을 병행한다.

$$
OTIF_a=\frac{\sum_{j\in J_{due}}1[C_{ja}\le d_j]}{|J_{due}|},\qquad
A^{open}_a=\sum_{j\in J_{due}:C_{ja}>T}q_j\max(0,T-d_j).
$$

$C_{ja}$=팔 a의 작지 완료 tick(미완료는 ∞), $d_j$=원래 due tick, $q_j$=원래 수량, $J_{due}$=공통 기한 도래 코호트, $T$=기존 종료 tick. $A^{open}$ 단위 수량·tick이며 화폐 장부가 아니다. 다른 단위의 품목 수량 합은 품목별로 나누거나 정의된 단위 환산이 있을 때만 합산한다.

$$
D^{short}_{p,i}=\sum_{t=0}^{T-1}\max(0,b_{p,i}(t)-I_{p,i}(t))\,\Delta t
$$

$p$=공장, i=품목, $b$=현재 대기 중 실제로 착수할 배치에 필요한 수량, $I$=가용 재고, $\Delta t=1$ tick. 단위 품목수량·tick. 대기 수요가 없으면 b=0. 누적 미래 미도래 수요를 임의로 b에 넣지 않는다. 공장별 정지 tick 및 최초 부족시각, 종료시 잔여 부족량도 함께 기록한다. 동일 원래 코호트의 잔여 의무는 공통 추가 추적 구간에서 확인하되 기존 판의 평가 비용/OTIF를 연장값으로 대체하지 않는다.

내부 장부와 지평 문제가 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 동결로 신규 공급을 창 끝에 배치할 수 있는 제품 사례: https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/03127aa0b6a148598335d3dd881d4976.html . 위 반례/수식은 자체 계산이며 실제 29대의 성과로 인용하지 않는다.

### 8.5 판정 지표와 실험 프로토콜

| 지표 | 정의/단위/분모 |
|---|---|
| 누적 공지 개정 R | §6.1의 작업 개정 건; 중복 수신 로그 제거 |
| 정규화 개정 | R / 고유 최초 공지 작업 수; R / 미착수 공개 작업×의사결정 기회 수. 두 분모 모두 공개 |
| 근접 개정 | 정책 F를 세 팔 공통 분석 기준으로 사용해 해당 구간 개정 건/해당 구간 개정 기회 수 |
| 공개 리드타임 | 최초 약속 시작 tick − 최초 발행 tick. 분위수, 미공지/누락 건 |
| 변경 부담 | 트랙터, 트레일러, 화물, 생산 설비, 도크, 수량, 시간별 개정 건과 통지 대상 수; 비용화하지 않음 |
| ETA 품질 | §4.3 MAE/Bias 및 예측 관측 수; 미도착 분리 |
| 기존 장부 L | 정지·지각·운영·재고 등 기존 G, 신규 벌점 포함하지 않음 |
| 기존 OTIF | §8.4; 공통 due 코호트의 정시 완료 비율 |
| 안전/법적 가능성 | 불법 실행 건, 물리 불가능 후보 제외 건, 실제 정차 후 검증 실패 건을 구분 |
| 부족 은닉 | $A^{open}$, 미완료 작지 수·수량, 품목별 $D^{short}$, 추가 구간 완료/부족 |
| 실무 변경권한 | 정상/예외 건, 재승인, 실패 사유, 오래된 공지 재사용, 계산시간/타임아웃 |

출처 범위: 지표는 자체 설계. 현장 구분의 근거 https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/multi_create_shipments/shipment_stop_dtail.htm ; https://cdm.frankfurt-airport.com/content/fraport-company-cdm/en/local-a-cdm-procedure.html ; 기존 장부/OTIF https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

절차:

1. 계측만 추가하고 기준판의 상태/장부/행동 동일성 확인. 실제 공개된 미착수 작업이 없으면 X014 불안정 가설 자체를 보류한다.
2. 동일 저장 상태의 후보 ID, 원 점수 단위 및 원점수 해시를 세 팔에서 비교. 다르면 구현 실패. 각 팔의 제약·벌점 적용 후 점수만 다르게 한다.
3. 개발 시드에서 레버 값을 선택하고 별도 검증 시드에 앞서 봉인. 실제 29대 전체 실행을 동일 시드 짝으로 비교한다. 15짝(45판)은 이전 내부 관행에 따른 예비 시험 제안이며 검정력 입증이 아니다. 닫힌 루프에서 상태가 달라지면 이후 후보 집합도 달라질 수 있다. 이는 처치의 결과이며 점수 함수 변경과 구별한다. 같은 상태 재생에서만 후보 점수 해시 동일을 요구한다.
4. 기존 승인 계약의 비용·OTIF·법 위반·신규 막힘 판정과 안정성·지평 은닉 진단을 함께 적용. 승인 숫자 미확인 시 채택은 보류.
5. 단일 시드·교란별 최악 사례, 공장/품목별 하류 정지와 실제 변경 사유를 함께 리뷰한다.

짝 시드 i에 대해 $d_i=L_{bi}-L_{Ai}$ (G), $d_i^{rel}=(L_{bi}-L_{Ai})/L_{Ai}$ (기준 비용 양수일 때), $o_i=100(OTIF_{bi}-OTIF_{Ai})$ (%p), $r_i=R_{bi}-R_{Ai}$ (건). 평균 $\bar d=\sum_i d_i/n$, 표본 표준편차 $s_d=\sqrt{\sum_i(d_i-\bar d)^2/(n-1)}$ 및 통계 구간을 짝 단위로 산출. 계약이 허용할 경우 근사 95% 구간 $\bar d\pm t_{n-1,0.975}s_d/\sqrt n$를 제안한다. n은 독립 시드 짝 수. 관측 tick/작지 수를 독립 시드 수로 착각하지 않는다. 승인 판정 방식이 따로 있으면 우선한다. 통계 산식은 자체 표기, 프로젝트 짝 비교 원칙은 위 내부 자료.

**반증:** 공지량 축소·공개 시각 지연·요청 삭제·기한 변경·실행 종료 이후 부족 이월만으로 개정 지표가 감소하면 실패. 기존 비용/OTIF가 승인 허용폭을 벗어나거나 새 법 위반/막힘이 생기면 실패. 정량 개선이 유의하게 입증되지 않았으면 미입증/보류(실패와 구별). 안정성 점수는 비용 장부를 보상하는 별도 화폐 항으로 사용하지 않는다.

### 8.6 실제 TAKT 결과(미실행)

| 29대 실측 지표 | A | B | C |
|---|---|---|---|
| 총비용 G 및 짝 차이 | not found | not found | not found |
| 기존 OTIF 및 짝 차이 | not found | not found | not found |
| 공지 개정 및 근접 변경 횟수 | not found | not found | not found |
| 실제 시간창 위반, 예외, 막힘 | not found | not found | not found |
| 종료 미완료 수량/부족 은닉 진단 | not found | not found | not found |
| 계산시간, 현장 실측 준비시간 | not found | not found | not found |

현장 사례의 보고 성과나 합성 fixture의 점수로 이 표를 채우지 않는다.

## 9. 실무 이식용 최소 구현 계약과 남은 확인사항

[제안] 다음 이벤트는 동작 변경 없는 계측부터 적용한다. 스키마 이름은 실제 엔진의 검증된 코드명이 아니다.

| 이벤트 | 최소 필드 |
|---|---|
| publish | obligationId, version, previousVersion, firstPublishTick, publishTick, recipient, promisedStart/window, tractorId, trailerId, freightIds/qty, stopIds, machineId, commitmentByField |
| acknowledge / reject / counteroffer | obligationId, version, actor, tick, response, reason; 수신 처리와 실제 실행 분리 |
| forecast_update | obligationId/stopId, tick, old/new ETA, inputSnapshotHash, predictedReadyTick |
| candidate_decision | stateHash, candidateIds, rawScore/unit/hash, physicalLegalVerdict, freeze/penalty, chosenId |
| revise / withdraw | immutable obligationId, from/toVersion, fields, old/new values, reason, recipient acknowledgement, countSinceFirst, normalOrException |
| commit / release | commitment 종류(정책/실물/법적/계약), field, 실제 승인·인계 사건, lock/releaseTick |
| stop_complete / recheck | trailer position/coupling, loaded quantities, axle or existing capacity check, securing check scope, dock state, driver clock, next-leg feasibility |
| recovery_end | remaining obligation, remaining resource positions, original ledger, fixed due cohort, open age, shortage segments, violations |

근거: IATA AIDX와 UN/EDIFACT 메시지 상태 https://www.iata.org/en/publications/info-data-exchange/ ; https://service.unece.org/trade/untdid/d24a/trmd/delfor_c.htm ; Oracle OTM 계획/추정/실적 https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/multi_create_shipments/shipment_stop_dtail.htm ; DVSA 정차 후 적재 영향 https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics .

조사 범위 및 결손:

| 항목 | 확인 상태 |
|---|---|
| 기존 webgpt.md | GitHub master 원문 읽기 완료, 중복 문헌을 제외하려고 기존 URL 목록 확인 |
| 시드 1: Jan Evler, Ehsan Asadi, Henning Preis, Hartmut Fricke (2021), Journal of Air Transport Management 92, 102021 | 직접 재열기 403. 기존 보고서의 공개 본문 사본 확인 결과만 참조. 이번 시각에서 새 실무 수치 추가 not found. https://www.sciencedirect.com/science/article/pii/S0969699721000041 ; https://doi.org/10.1016/j.jairtraman.2021.102021 |
| 시드 2: Felipe Delgado, Cristóbal Sirhan, Mathias Katscher, Homero Larrain (2020), Journal of Air Transport Management 85, 101799 | 직접 재열기 robots 차단. 공개 전문·실무 시스템 성과 추가 확인 not found. https://www.sciencedirect.com/science/article/pii/S0969699719302479 ; https://doi.org/10.1016/j.jairtraman.2020.101799 |
| 시드 3: Luis Cadarso, Vikrant Vaze (2023, 온라인 2022), Transportation Science 57(3), 813–837 | PDF가 출판사 초록 페이지로 리다이렉트. 최종 본문 수치·계수 추가 확인 not found. https://pubsonline.informs.org/doi/pdf/10.1287/trsc.2022.1174 |
| A-CDM, Bosch, VW 가이드 | PDF 텍스트 및 주요 페이지 스크린샷 확인. EUROCONTROL impact report, Airservices 및 Odette는 텍스트 확인, 페이지 스크린샷 요청 cache miss |
| SAP/Timefold 및 UNECE D.24A | 검색 색인에 해당 공식 문서 본문 확인; 일부 직접 페이지 열기에서 본문 없음/cache miss/403. 버전별 실제 제품 실행과 전체 계약 문구는 not found |
| Lufthansa 실제 운영 효과 | 2026 적용 논문 공개 HTML 본문 확인. 원시 운영 변경 이벤트, 비용 절감 독립 감사 및 동결 단독 효과 not found |
| 특정 BMW Leipzig/Regensburg, Škoda, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 실제 확정 배차 시각·변경 단가·횟수 제한 | not found. Bosch·VW 가이드, UN/EDIFACT, 타 업계 운영 사례를 이 공장의 실제 수치로 간주하지 않음 |
| 직접적인 ISO/IEC/SEMI/VDI/ASTM/SAE 표준에 따른 공통 변경 벌점, 동결 최적 시간 | not found. IEC 공개 범위와 항공/EDI/적재 직접 자료만 사용 |
| 항공사 실제 29대 대응 통제 실험, TAKT 3팔 실행 | not found. 본 연구에서 프로그램 실행하지 않음 |
| 법·물리의 기존 판 적용 상세, 승인된 판정 계약의 수치 | not found. 사전등록 전에 코드·원문 확인 필요 |

이번 조사자가 정한 것은 필드별 잠금 모형, 30분을 포함한 탐색 격자, 합성 차량 하중 및 29대 점수 fixture, 추가 진단 지표, 예외/이벤트 계약이다. 이는 적용 가설이며 실측 또는 표준 적합 인증이 아니다. 실제 운영 사례의 숫자를 출처 범위 밖으로 확대하지 않았다.

## 10. 최종 권고 — 이번 '현장 실무 · 표준 · 벤더' 관점이 바꾸는 것

| 우리 사례에서 바꿀 것 | 이번 관점의 직접 근거 및 출처 URL |
|---|---|
| 공개 계획/예측/실적을 독립 필드로 관리하고 수락된 공지 이력을 보존 | Oracle OTM, IATA AIDX: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/multi_create_shipments/shipment_stop_dtail.htm ; https://www.iata.org/en/publications/info-data-exchange/ |
| 시간창이 아닌 필드/업무 확약을 구분: 전망, 자재, 생산, 확정 납품, 물리 실행 | UN/EDIFACT, Bosch, VW VDA 가이드: https://service.unece.org/trade/untdid/d01c/tred/tred4017.htm ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/delivery_call_offs/_vda_4984___global_delfor/VDA4984_Lieferabruf_VWGroup_EN.pdf |
| 근접 동결은 운영 정책으로 제한하고 ETA는 지속 갱신, 안전·용량 변화의 예외 기록 | EUROCONTROL, Airservices Australia: https://www.eurocontrol.int/sites/default/files/2025-01/eurocontrol-specification-for-acdm.pdf ; https://www.airservices.gov.au/noc/filex.asp?file=A-CDM%5C%5C%5C%5C%5C%5C%5C%5CA-CDM_Procedure_Manual.pdf |
| 변경 제한은 재공개로 우회하지 못하게 최초 작업 ID와 누적 횟수 유지 | Frankfurt·Manchester의 실제 로컬 변경 횟수 제한에서 착안: https://cdm.frankfurt-airport.com/content/fraport-company-cdm/en/local-a-cdm-procedure.html ; https://www.manchesterairport.co.uk/aviation-professionals/airport-collaborative-decision-making/ |
| 이전 배정 대비 소프트 벌점과 다단계 완화 구현, 단 계수·화폐 장부 분리 | Timefold, Google Route Optimization API: https://docs.timefold.ai/field-service-routing/latest/real-time-planning/real-time-planning-minimize-disruption ; https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/InjectedSolutionConstraint?hl=en |
| 각 정차 후 실제 트랙터·트레일러·화물의 질량·위치·시간·고정 가능성을 재검증 | EU Annex III 및 DVSA diminishing load 지침: https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02014L0047-20220927 ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| 즉시 교란 수습과 이후 비긴급 재최적화 분리, 하류 파급까지 확인; 적은 변경이 목적 그 자체가 아님 | Davies et al. 2026, Yu et al. 2003, ROADEF/Amadeus: https://doi.org/10.1287/inte.2025.0296 ; https://doi.org/10.1287/inte.33.1.5.12720 ; https://roadef.org/challenge/2009/en/sujet.php |
| 공개 메시지·교란·제약 시험을 별도 확보하고 실제 엔진 성과로 오인하지 않음 | https://www.iata.org/en/publications/info-data-exchange/ ; https://www.fly.faa.gov/adv/advAdvisoryForm ; https://roadef.org/challenge/2009/en/instances.php ; https://github.com/TimefoldAI/timefold-quickstarts |
| 같은 29대·같은 원점수·수요·법규·장부로 A/B/C 실행, 부족 이월·미완료 증가면 반증 | SAP/Oracle 동결의 공급 지연 가능성과 내부 장부: https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/03127aa0b6a148598335d3dd881d4976.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/faspf/considerations-for-configuring-supply-plan-attributes.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
