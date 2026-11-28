---
id: Q118-webgpt-practice
question_id: Q118
domain: logistics
source: webgpt-practice
title: 도크와 트럭 중 무엇이 병목인지 가리는 법과 도크 예약
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q118 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q118 보완 연구 — 현장에서는 도크·하역과 차량의 제약을 어떻게 구별하고 예약을 운영하는가

조사일: 2026-11-29. 일반 웹 검색과 GitHub 플러그인 사용. Deep Research 미사용.

## 0. 범위, 근거 등급 및 결론

기존 일반 조사 research-loop/results/Q118/webgpt.md를 master에서 읽었다(조회 당시 blob SHA 4030c3bae19c4f92633ef9065d4b507694281bf3). 기존 보고서의 Little 법칙, 활성기간법, MILP/CP-SAT, 학술 합성 벤치마크, 공통난수 실험을 재조사하기보다는, 이번에는 실제 OEM의 입차 절차, 공급 계약, 정부 측정 방식, 상용 시스템의 제약 설정 및 운영 사례를 추가한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q118/webgpt.md

근거 등급은 다음과 같다.

- **[규정]** 적용 관할·계약 당사자·버전 안에서 확인된 법령 또는 계약상 요구. 다른 공장에 자동 적용되지 않는다.
- **[권고]** 정부 가이드라인, 산업 협회 권고, 표준화된 정보 교환 방식. 알고리즘 성능을 보증하지 않는다.
- **[운영]** OEM 또는 사업자가 공개한 운영 프로세스와 자사 계측·사례. 일반적 인과효과와 구별한다.
- **[벤더]** 제품 설명, 고객 성공사례, 기술 문서. 기능의 존재를 뒷받침하나 성과의 독립 검증은 별도이다.
- **[정의/유도]** 아래에서 명시적으로 정한 분모·회계 경계·수학적 귀결.
- **[제안]** 우리 판에 추가할 설계 및 검증 계약. 현장 통계나 국제 표준의 의무 수치가 아니다.
- **[not found]** 이번 공개 검색에서 확보하지 못한 증거.

**핵심 결론: 문 수가 부족한지, 지게차·인력·검수·야드 등 실제 하역 자원이 부족한지, 차량/운전자가 부족한지를 구별하는 것이 현장적이다. 시간창 예약은 물리 자원 증설이 아니라 운송 계획과 처리 가능 용량의 동기화다. 특히 현장의 예약 준수·체류시간 KPI가 개선되어도 차량이 공장 밖에서 기다리거나 출발을 늦췄다면 네트워크 병목은 해소되지 않을 수 있다.**

실제 산업 근거는 세 층으로 나뉜다. Škoda는 입차 허용 범위, 취소 마감, 적재용기 정보, 운전자 가용 조건을 명시한다. Mercedes-Benz Wörth는 ETA 갱신과 입차 허가, 공장 외부 대기까지 운용한다. Oracle OTM은 예약에 필요한 자원 종류와 캘린더, 우선순위, 허용오차를 설정한다. 이 사례들은 단순한 방문 건수 제한보다 더 풍부한 운영 모델을 요구한다.

- Škoda Auto / Volkswagen AG, Allgemeine Regeln für LKW-Fahrer und Speditionen, v1.5, 2024-01-01, §§3–5: https://www.rudolph-log.com/fileadmin/user_upload/Download/Anweisungen_VW/Allgemeine_Regeln_fuer_LKW-Fahrer_und_Speditionen_SKODA_AUTO_DE_2024_v_1.5.pdf
- Daimler, Wörth 입고 운송 자동 통신 도입 발표, 2020: https://www.daimlertruck.com/en/newsroom/pressrelease/daimler-logistics-automatic-communications-process-for-inbound-plant-deliveries-daimler-it-and-inbound-logistics-at-the-woerth-plant-manage-innovation-project-in-partnership-with-inform-and-fleetboard-logistics-47366553
- Oracle Transportation Management 25C, Location Manager: Resource: https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm

우리 내부 브리프의 Leipzig 29대, 15 시드 짝에서 빈 복귀를 제거하자 정시율은 +3.06%p, 도크 대기는 약 1.7배였고 가용 유휴 차량이 없는 틱 비율은 90.35%에서 90.16%로 거의 같았으며 총비용 변화 방향은 확정되지 않았다. 이 수치는 내부 잠정 계측이며 실제 OEM 실적이 아니다. 대기 1.7배의 정확한 분모 및 표본경로 원시 로그: not found. 특히 도크 대기 증가만으로 도크 문 증설을 승인할 수 없다는 기존 보고서의 결론은 유지한다. 내부 근거: 00-PROJECT-BRIEF.md(2026-11-28, 프로젝트 제공 자료; 공개 URL not found).

이번 보고서가 추가하는 것은 **예약 장부·실행 장부·자재 공급 장부·차량/운전자 장부의 분리**, 현장별 규칙을 파라미터로 입력하는 방법, 그리고 대기 장소를 바꾼 것을 진짜 개선으로 오판하지 않는 검증이다.

## 1. (a) 현장 의사결정: 누가 언제 무엇을 알고 결정하는가

### 1.1 OEM의 운영 절차 — Škoda, Mercedes-Benz, Toyota, BMW

| 출처와 근거 등급 | 실제 확인한 내용 | 우리 판에서의 의미 |
|---|---|---|
| Škoda Auto / Volkswagen AG(2024), 운전자 및 운송사 규칙 v1.5, §§3–4 [규정] | 운송사가 B2B 시스템에서 도착 예약을 하고 차량 번호·유형, 상하역 장소, 용기 수, 통관 및 빈 용기 정보를 제공한다. 정기 예약과 잔여 예약의 접수 마감이 다르며 취소 기한이 있다. | 정기 밀크런 예약과 잔여·긴급 예약을 분리한다. 한 트럭이 여러 하역 지점을 방문할 수 있다. 예약 입력으로 운송 품목과 적재용기 수를 받아야 한다. https://www.rudolph-log.com/fileadmin/user_upload/Download/Anweisungen_VW/Allgemeine_Regeln_fuer_LKW-Fahrer_und_Speditionen_SKODA_AUTO_DE_2024_v_1.5.pdf |
| Škoda LKW Infopoint, LKW CONTROL(게시연도 not found) [운영] | 공장 내부 트럭 조정 및 시간창 예약 시스템이며 운송사는 SYNCRO SUPPLY를 통해 예약한다. | 공장 입차부터 실제 하역점 이동까지 별도 실행기가 필요하다. https://lkwinfopoint.skoda-auto.cz/en/w/lkw-control-1 |
| Mercedes-Benz AG Supplier Portal, Transport Management(게시연도 not found) [운영] | 운송계획 담당자가 노선별 시간창을 계획하고 운송사가 확인한다. 추가 비정기 슬롯, 운행 중 ETA 비교, 입차 가능 여부에 따른 자동·수동 등록, 정기 운송의 투어 계획을 구분한다. | 예약을 운송사의 자율 선택만으로 모형화하지 않는다. 공장 계획과 운송사 확인, 동적 예외를 모두 표현한다. https://supplier.mercedes-benz.com/docs/DOC-1495 |
| Daimler(2020), Wörth 트럭 생산공장, 공식 보도자료 [운영] | 출발 등록, 주기적 ETA 전송, 입차 허가, 지연 시 외부 대기 및 가능한 휴식의 조정, 앱 바코드 등록을 연계한다. | 실제 입차 여부는 예약 유무만이 아니라 현장 상태에 따라 결정된다. 외부 대기도 관측한다. https://www.daimlertruck.com/en/newsroom/pressrelease/daimler-logistics-automatic-communications-process-for-inbound-plant-deliveries-daimler-it-and-inbound-logistics-at-the-woerth-plant-manage-innovation-project-in-partnership-with-inform-and-fleetboard-logistics-47366553 |
| Christopher Ludwig(2013), Automotive Logistics, Toyota Kentucky Separation Centre 현장 인터뷰 [운영/산업 매체] | 정시 도착 시간창과 별도의 하역 계획 간격을 사용하고, 팔레트 목적지를 기준으로 분류·후속 공장 배송을 수행한다. 계획 화물과 스캔 실적이 불일치할 경우 관리자 확인을 요구하는 시스템도 소개된다. | 도착 예약 시점, 문 서비스, 재고 사용 가능 시점을 동일한 사건으로 취급하지 않는다. https://www.automotivelogistics.media/lean-logistics/toyotas-total-supply-chain-vision/180366 |
| Saskia Graser / BMW Group(2024-10-29), Regensburg PressClub 보도자료 [운영] | 내부 물류 자동운송 시스템 ATS가 납품 우선순위에 따라 경로를 안내하고 조립에 필요한 부품의 적시 공급을 지원한다. | 도크 이후 공장 내부 운송이 별도 자원일 가능성을 고려한다. 외부 트럭의 도크 대기 데이터로 해석하지 않는다. https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory%3A-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system |

Škoda의 현행 운송사 매뉴얼은 2024년 공개 표시본을 운송사 사이트에서 확보한 것이다. 개별 공장의 2026년 최신 계약과 일치하는지는 not found. Škoda 공식 LKW Infopoint와 Mercedes-Benz TM 페이지는 검색에 노출된 해당 기관의 텍스트는 확보했으나 직접 열기에서 각각 캐시 오류, 본문 미표시가 발생했다. 이 두 문서는 확인된 기능만 사용한다.

### 1.2 예약은 정보의 계약이지 실적의 확정값이 아니다 [제안]

아래 키를 별개 객체로 두고 시간 변경 이력을 보존한다. 위 OEM 절차와 VDA 수송 상태 정보, Oracle OTM의 예약 기능에서 도출한 우리 시스템 데이터 계약이며 그 시스템의 공식 필드명은 아니다.

| 객체 | 결정 시점에 사용할 값 | 아직 사용할 수 없는 값 |
|---|---|---|
| transport_order | 화물 준비 예측, 운송 요청 발행시각, 공급·수요 위치, 확정량, 방문 순서, 차량 요구 | 향후 고장·실제 지연 |
| appointment | 예약 생성시각, 최초·현행 시간창, 확정/취소 상태, 장소·자원 그룹, 요청 수량, 예약 변경권한 | 실제 입차와 실제 처리 종료 |
| vehicle/driver | 현재 위치, 현시점까지의 운행·휴식 이력, 트랙터/트레일러 연결, 가용 적재량 | 미래 운행 실현값 |
| gate/yard | 현재 등록, 대기 차량, 입차 허가, 야드 공간, 호출 대상 | 아직 등록되지 않은 실제 차량 상태 |
| unloading_task | 가능한 문과 장비, 예상 작업량, 안전 준비, 실제 확보한 자원 | 아직 관측되지 않은 종료시각 |
| receipt | 실제 받은 수량, 검수·적치·생산 투입 가능 상태 | 모든 예약 화물이 이상 없이 도착했다는 가정 |

ETA는 반드시 발행시각, 대상 방문 ID, 예측 도착값, 데이터 출처와 함께 기록한다. 계획자가 알고 있었던 미래 예정표와 시뮬레이터가 알고 있는 미래 실제 난수는 분리한다. 예약 변경의 이력도 최초 약속을 지우지 말고 버전별로 유지한다.

근거: VDA 4945 v3.2(2026-10) 수송 상태의 표준화된 전달이라는 공개 설명 https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 ; Oracle OTM 26C 예약 변경과 결과 필드 https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/warehouse_flow_mgmt/select_stop_location_for_appointment.htm ; Wörth 2020 운영 발표 https://www.daimlertruck.com/en/newsroom/pressrelease/daimler-logistics-automatic-communications-process-for-inbound-plant-deliveries-daimler-it-and-inbound-logistics-at-the-woerth-plant-manage-innovation-project-in-partnership-with-inform-and-fleetboard-logistics-47366553 .

### 1.3 운영 단계의 경계

우리 판의 상태 전이는 다음처럼 정의할 것을 제안한다. 방문에 따라 일부 단계는 생략 또는 반복된다.

    요청/화물 준비 → 예약 요청 → 확정 또는 보류 → 차량 배정
    → 출발 → ETA 갱신 → 공장 외부 도착/입차 허가
    → 등록 → 야드 대기 → 호출 → 문 점유 → 안전 준비
    → 하역 → 문 해제 → 반납 용기/다음 문 또는 출차
    → 검수·적치·내부 운송 → 생산 사용 가능

실제 처리 순서는 물류 유형마다 달라지므로 단일 전역 순서를 모든 방문에 강제하지 않는다. 예를 들어 drop 방식은 트랙터가 트레일러를 놓고 떠날 수 있다. Oracle OTM 25C의 Appointment Activity Type에서 Live와 Drop을 구별한다. BMW Regensburg 내부 운송은 이 표에서 마지막 단계의 중요성을 보여주는 사례이지 도크 처리시간 표본이 아니다.

출처: https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm ; https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory%3A-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system

## 2. (b) 현장 기준, KPI 및 계산법

### 2.1 표준과 가이드라인은 어디까지 답을 주는가

| 발행기관/문서/연도 | 확인된 범위 | 이 질문에 적용하는 방식 |
|---|---|---|
| AIAG / Odette, MMOG/LE version 6 (해당 판의 소개와 교육자료 확인) [권고] | 자동차 공급망 관리 능력의 자기평가·개선 도구이며 용량 계획과 디지털화 등의 주제를 다룬다. | 용량 자료, 협력사 통신, 예외 처리 및 성과 관리의 체크리스트 참고. 도크 병목 85% 등의 숫자 표준이 아님. 전문 평가 항목 원문과 도크 관련 조항: not found. 라이선스 조건은 기관에서 확인. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| Odette LK03 v2.01, Key Performance Indicators for Automotive Supply Chain Management(2020-05) [권고] | OEM과 공급사 사이 KPI 정의를 조화시키는 산업 권고. | KPI 명칭·분모를 공유할 근거. 해당 본문의 도크 대기, 예약 준수, OTIF 정확한 공식은 이번 공개 열람에서 not found. https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management |
| Odette LK02 v1.0, Key Performance Indicators for LSPs(2007-09) [권고] | 물류 서비스 제공자 성과에 대한 공통 정의의 권고. | 트럭·운송사 평가와 공장 생산 평가의 경계 구분. 개별 공식 전문 not found. https://www.odette.org/process/planning-and-performance |
| VDA 4945 v3.2(2026-10), Transport status report with EDI [권고] | 송하인에서 중간 환적을 거쳐 최종 수하인까지 정의된 운송 사건의 상태 정보 전달. | 이벤트 발생시각과 상태 메시지의 전송시각 구분. 세부 코드 목록·스키마 ZIP 직접 확인 not found. https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 |
| VDA 4945 및 4996의 실제 사용, Daimler(2020), Wörth [운영] | OEM이 두 VDA 권고에 따라 입차 운송 통신을 디지털화했다고 발표. | ETA와 실행 상태 연계 구현의 근거. 4996 표준 전문·판번호·정확한 필드: not found. https://www.daimlertruck.com/en/newsroom/pressrelease/daimler-logistics-automatic-communications-process-for-inbound-plant-deliveries-daimler-it-and-inbound-logistics-at-the-woerth-plant-manage-innovation-project-in-partnership-with-inform-and-fleetboard-logistics-47366553 |
| GS1 EPCIS/CBV 2.0(2022/구현 가이드 2.0) [표준/권고] | 공급망 사건의 시간과 발생 지점 및 사건 이후 물체 위치를 구별하는 표현. | 도크에서 스캔된 사건과 재고가 존재하는 위치의 구별, 사건 로그의 시간 동기화 참고. 모든 물리 부품의 개별 lot 추적을 강제 구현했다는 뜻은 아님. https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ |
| 일본 METI·MAFF·MLIT, 물류 적정화·생산성 향상 가이드라인(2023-06-02) [권고] 및 MLIT 개정 물류효율화법 안내 [규정 설명] | 대기 및 하역·부대작업을 측정하고 개선하며, 도착 지정이 있는 경우 대기 시작 산정 방법을 구별한다. | 일본 판의 운영 KPI 설계에 직접 유용하다. 전 세계 공장의 평균 하역시간 표준으로 쓰지 않는다. https://www.mlit.go.jp/report/press/tokatsu01_hh_000687.html ; https://www.revised-logistics-act-portal.mlit.go.jp/method/ |
| OSHA, 29 CFR 1910.178(k), (m), (n), 미국 [규정] | 지게차가 올라가는 차량·트레일러의 움직임 방지, 바닥 확인, 도크판 안전 확보 등. | 안전 준비를 하역 서비스 시간 안에 넣고 안전 제약을 최적화로 제거하지 않는다. 적용 관할·장비와 대체 보호수단을 확인. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.osha.gov/enforcement/directives/std-01-11-007 |
| EU Regulation (EC) No 561/2006, 통합본 2024-12-31, Arts. 4, 7 [규정] | break는 운행이나 다른 작업을 하지 않는 회복 시간이며 rest도 자유롭게 쓸 수 있는 시간 조건을 갖는다. | 도크 대기와 법정 휴식의 동시 충족을 명시적 자격 조건으로 계산한다. 차량 이동 대기라는 이유만으로 휴식 리셋 금지. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 |

ISO, IEC, SEMI, ASTM, SAE, VDI 가운데 이 질문의 자동차 인바운드 네트워크에 대해 **물리 도크 문 수·차량 수의 binding constraint 판정식, 공통 최적 예약 폭, 보편적인 하역시간 또는 이용률 임계값을 직접 명시한 공개 표준**: not found. 이들 기관에 도크·하역 장비·안전과 관련된 표준이 없다는 주장은 아니다. 이번 검색에서 직접 적용 가능한 문서와 조항을 확인하지 못했으므로 이름만 그럴듯한 규격을 임의로 붙이지 않는다.

### 2.2 체류시간과 계약상 대기시간을 병행하는 이유

일본 국토교통성의 개정 물류효율화법 설명(법 제30조)은 화물 인수·인계를 위해 화주 등의 사정으로 대기한 시간을 산정한다. 지정시간보다 일찍 도착하면 지정된 시작부터, 시간창 안 또는 이후에 도착하면 도착 또는 신속히 등록한 시각부터 계산한다. 업무에서 완전히 벗어날 수 있는 시간 및 특정 귀책 외 추가 지연은 제외되는 조건이 있다. 자세한 적용 조건은 원문 참조: https://www.revised-logistics-act-portal.mlit.go.jp/method/ . 일본 후생노동성의 운전자용 안내도 2025년 4월부터 기록 대상 차량이 확대된다고 설명한다: https://driver-roudou-jikan.mhlw.go.jp/truck/shipping .

[정의/유도] 방문 i에 대해 a_i = 시설 또는 인근 도착 틱, r_i = 즉시 접수한 경우 그 접수 틱(그렇지 않으면 a_i), l_i = 지정 도착 시간창의 시작 틱, b_i = 첫 하역 등 작업 시작 틱, g_i = 시설 또는 인근 대기 포함 방문 종료 틱으로 둔다. 예약이 없는 경우 l_i 항을 사용하지 않는다.

$$
h_i=
\begin{cases}
\max(r_i,l_i), & \text{지정 도착 시간이 있는 경우},\\
r_i, & \text{그 외}.
\end{cases}
$$

$$
W_i^{report}=[b_i-h_i-E_i]_+,\qquad W_i^{physical}=[b_i-a_i]_+,\qquad T_i^{visit}=g_i-a_i.
$$

여기서 E_i는 해당 산정 구간 안에서 적법하게 제외할 수 있는 구간의 합집합 길이[틱]이며 동일 시간 중복 차감 금지. [x]_+ = max(0,x). W_report는 위 일본 안내의 기본 첫 작업 전 산정법을 간단히 구현한 값으로, 업무 중간에 반복되는 대기나 실제 법적 보고의 모든 예외를 자동 충족한다는 뜻이 아니다. 현장 계약의 책임 판정에는 원문 적용 조건과 실제 귀책 증거를 추가한다.

예시(합성, 분 단위): 예약 시작 09:00, 공장 외부 도착 08:00, 작업 시작 09:15, 작업 종료·출차 09:45, 차감 가능 시간 0일 때, 보고상 대기 15분이지만 실제 작업 전 대기는 75분, 방문 체류는 105분이다. 예약 시작을 08:00으로 기록했을 때와 비교하여 차량의 물리 경로가 동일하면, 보고상 대기만 줄고 실제 차량 확보량은 그대로다. 30초/틱 환산: 각각 30, 150, 210틱. 이는 현장 데이터가 아니라 계산 검산 사례다.

즉 **계약 KPI의 제외 규칙을 시뮬레이터 원가 장부의 제외 규칙으로 사용하면 안 된다.** 차량이 여전히 다른 운송을 못 한다면 기회비용이 존재할 수 있다. 반대로 실제로 법정 휴식을 완료할 수 있었다면 그 효과를 별도 계측하여 이후 운행 자격을 반영해야 한다. 근거: 위 일본 MLIT 산정 안내와 EU 561/2006 Art.4. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231

### 2.3 현장 용량은 어떤 분모로 보는가

[제안] 창 h의 길이를 H_h[틱], 문 d가 예약 가능한 시간의 집합을 A_d(h), 실제 물리적으로 사용 가능한 시간의 집합을 V_d(h), 실제 문 점유를 O_d(h), 안전 준비를 포함한 유효 작업 상태를 B_d(h)라고 한다. 예약 계획과 실제 가용 캘린더가 다를 수 있다. |·|는 시간 집합의 틱 수.

$$
K_D^{plan}(h)=\sum_d |A_d(h)|,\qquad
K_D^{actual}(h)=\sum_d |V_d(h)|.
$$

$$
U_D^{plan}(h)=\frac{\sum_d |A_d(h)\cap R_d(h)|}{K_D^{plan}(h)},\qquad
U_D^{occ}(h)=\frac{\sum_d |V_d(h)\cap O_d(h)|}{K_D^{actual}(h)}.
$$

R_d(h)는 물리 문에 실제 매핑된 예약 시간 구간의 합집합이다. 예약이 문 그룹까지만 지정되었다면 그룹 예약 부하를 별도 집계하고 존재하지 않는 문별 배정을 추정하지 않는다. B_d와 O_d의 차이로, 문은 점유됐지만 작업이 불가한 시간을 구한다. 원시 예약 요구량의 합은 중복 예약이 있으면 합집합 이용률과 다르므로 별도 과예약 오류를 집계한다. 분모 0은 휴무 또는 정의 불가로 표시한다. 정규 가용시간 외 점유는 초과근무·예외로 별도 기록한다.

하역팀, 지게차, 검수 및 야드도 각각 가용 자원-틱과 점유 자원-틱을 계산한다. 도크 예약 문 수 하나로 합치지 않는다. Oracle OTM은 자원별 달력과 예약 가능 여부, 호환 제약을 구성할 수 있다고 문서화한다: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/location_manager/location_resource_type.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/location_manager/location_resource.htm .

[제안] 도크를 점유 중인 방문 수뿐 아니라 현재 작업 준비된 입고 수요를 분모로 한 차단율을 다음처럼 구한다.

$$
B_r=\frac{\sum_t\sum_{i\in Q^{ready}(t)} 1[r\in M_i(t)]}{\sum_t |Q^{ready}(t)|}.
$$

- Q_ready(t): 시각 t에 해당 단계의 선행 조건이 충족되었으며 서비스가 필요한 대기 작업들의 집합.
- M_i(t): 작업 i를 실제로 막는 제약의 집합(차량, 운전자, 입차, 문, 팀, 장비, 적치, 기타). 예컨대 호환 문은 없지만 아무 문이나 사용할 수 있는 상황을 가정하지 않는다.
- B_r는 무차원이며 0~1. 동시 차단 가능하므로 여러 r의 B_r 합은 1을 넘을 수 있다. 배차 단계와 입고 단계의 분모는 각각 별도 보존하며 수치를 직접 비교할 때 동일 위험 모집단인지 확인한다.

예약 가능 캘린더와 물리적으로 열려 있는 문은 다르다. 예약부하가 100%인데 실제 문이 비어 있다면 노쇼·ETA 오차·과도한 버퍼·권한이 먼저 후보이다. 문 점유가 높으나 작업팀 대기가 크면 문이 아니라 팀이나 작업 준비가 제약 후보이다. 반대로 문과 팀이 모두 준비되고 운송 준비 화물이 남는데 가용 차량이 없다면 차량/운전자가 제약 후보이다. 이들은 원인 확정이 아니라 다음의 독립 완화 실험을 선택하는 운영 신호다.

### 2.4 예약·입차 KPI 사전 정의 [제안]

| 지표 | 분자/분모 및 단위 | 쓰임 |
|---|---|---|
| 원약속 기준 예약 준수율 | 최초 확정된 예약 시간창 안에 실제 도착한 방문 수 / 해당 관측창 도착 예정 확정 방문 수 | 재예약으로 최초 약속 위반을 숨기지 않음 |
| 최신 예약 준수율 | 최종 승인 시간창 안 도착한 방문 수 / 같은 고정 방문 모집단 중 예약 대상 수 | 운영 대응 성과; 최초 기준과 함께 보고 |
| 노쇼율 | 취소 없이 허용창을 지나 미도착한 확정 방문 수 / 확정 방문 수 | 예약만 잡아두는 문제 |
| 취소·변경율 | 취소 또는 변경된 고유 예약 수 / 최초 예약 수; 변경 건수는 별도 | 스케줄 안정성, 관리 작업량 |
| ETA 오차 | e_i = 실제 도착 틱 - 시점 t에서 발행된 ETA 틱; MAE = sum(abs(e_i))/n | 예측 선행시간별 정확도; n은 평가 가능한 예측 수, 미래 실현값 사용 금지 |
| 자원 유효 작업률 | 안전 준비·직접 하역 등 정의된 작업 틱 / 실제 가용 자원-틱 | 문·팀·지게차별로 분리 |
| 방문 처리율 | 완료한 방문 수 / 관측 운영시간[시간] | 화물량이나 작지 수와 혼동 금지 |
| 화물 처리율 | 수령한 용기 또는 품목 수량 / 운영시간[시간] | 작업 믹스를 통제하여 전후 비교 |
| 전체 물류 체류 | 출발 전 대기·주행·공장 외부 대기·등록·내부 대기·하역·다음 가용까지의 상태별 시간 | 예약으로 대기 장소만 옮기는 현상 검출 |

조기 도착, 늦은 도착, 취소, 미도착, 미종결 방문을 별도 표시한다. 승인된 취소의 분모 처리도 사전에 명시하고 변경/취소로 인해 사라진 배송수요를 생산 평가에서 제거하지 않는다. 예약 준수율은 작지 정시율(OTIF)과 독립 지표이며, 우리 판의 OTIF 정의를 산업계 표준 OTIF 정의라고 주장하지 않는다. 지표 명칭의 산업 근거: Odette LK03 https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management ; KPI의 제품 기능: Transporeon https://www.transporeon.com/en_US/platform/dock-yard-management-hub/shipper/time-slot-management . 정확한 위 수식은 본 보고서 제안이지 LK03 전문에서 인용한 것이 아니다.

## 3. (b) 실제 벤더가 제공하는 방법: 자원 캘린더, 가변 슬롯, 우선순위, 호출

### 3.1 Oracle OTM의 운영 형태

Oracle Transportation Management 25C/26B/26C 공식 온라인 도움말에서 확인한 기능은 다음과 같다.

| 설정 | 구현 의미 | 문서 |
|---|---|---|
| 자원 종류 및 개별 문·그룹 | 캘린더에 의해 허용 슬롯을 열고 호환성 규칙을 적용할 자원을 지정 | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/location_manager/location_resource_type.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/location_manager/location_resource.htm |
| 최소 슬롯 폭과 활동시간 | 방문 작업시간에 필요한 슬롯 수를 할당; 배송 시간창 준수와 허용오차를 설정 | https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm |
| 우선순위·재예약·상시 예약 만료 | 자원이 부족할 때 낮은 우선순위의 예약을 조정하는 기능, 상시 예약의 cutoff 및 운송사 예약 마감 | https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm |
| 예약 실행 | 제약으로 지정된 자원 종류별 첫 가용 슬롯 탐색 후 수동 조정 가능 | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/schedule_appointment.htm |
| 배정 옵션 | 개별 자원 후보의 가능·불가능 여부와 선호순 표시 | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/warehouse_flow_mgmt/appointment_options.htm |

이 제품의 전체 내부 최적화 목적함수, tie-breaking, 탐색 복잡도, 최적성 증명, 실제 고객별 기본 예약 폭의 분포: not found. 아래 방법은 제품을 복제한 것이 아니라 문서화된 제약 구조를 작은 시뮬레이터에 옮긴 제안이다.

### 3.2 예약 시간 폭 및 다중 자원 용량식 [제안/유도]

방문 i의 예상 활동시간을 적재 단위 수량에 따라 구성한다.

$$
\widehat p_i=p_{0,i}+\sum_{k}n_{ik}\tau_{ik}+p_{setup,i}+p_{inspect,i}.
$$

p0는 문서·접수 등 모형 경계 안의 고정 시간, n_ik는 용기 유형 k의 개수, τ_ik는 단위당 처리시간[틱/개], p_setup과 p_inspect는 작업 준비와 검사시간[틱]. 모든 항의 합은 틱. 병렬 작업이면 단순 합이 부적절할 수 있으므로 별도 precedence 또는 중첩 시간으로 모델링한다. 실측 없이는 각 계수 not found.

Cargoclix의 Würth 사례에서는 예약 시 팔레트 수에 따라 필요한 시간창 길이를 결정하는 방식이 설명된다. Transporeon도 화물 특성 및 자원을 바탕으로 가변 예약시간을 제공한다고 설명한다. 이는 함수 구조의 근거이지 위 선형계수 또는 정확한 수식을 공개한 것은 아니다.

- https://start.cargoclix.com/project-details/zeitfenstermanagement-lost-rampenstau-bei-wurth/
- https://www.transporeon.com/en_US/platform/dock-yard-management-hub/shipper/time-slot-management

예약 단위 Δ[틱], 예상 준비/활동시간 p_hat[틱], 정책상 버퍼 v_i[틱]일 때, 보수적으로 올림한 예약 단위 수:

$$
m_i=\left\lceil\frac{\widehat p_i+v_i}{\Delta}\right\rceil.
$$

예: Δ=30틱(15분), p_hat=80틱(40분), v=10틱(5분)이면 m=3(45분 예약). 이는 합성 예제다. 예약이 실제 45분 만에 끝난다는 뜻이 아니다.

자원 종류 r별 시간 단위 u에 예약되는 수량을 q_ir, 예약 점유 여부를 x_iu∈{0,1}, 해당 시간의 예약 가능 수량을 C_ru로 놓으면 제약은 다음처럼 쓸 수 있다.

$$
\sum_i q_{ir}x_{iu}\le C_{ru},\qquad \forall r,u.
$$

r은 호환 문 그룹, 하역팀, 지게차 등 실제 필요한 자원을 나타낸다. 정수 자원 개수 단위가 서로 다르므로 r별 제약을 따로 평가한다. x는 예약 자원 구간이며 실제 물리 점유와 분리한다. 각 방문에 대해 필요한 연속 슬롯 수와 선행 작업, 운전자 가용성 및 야드 용량을 만족시켜야 한다. 다중 문이 필요한 트럭은 모든 하역을 동시에 가정하지 않고 순서·이동시간을 고려한다. 슬롯 수가 충분하더라도 안전·운송 경로 조건 위반이면 예약 후보에서 제외한다.

예를 들어 문 3개·하역팀 2개이고 모든 작업이 두 자원을 동시에 한 개씩 사용하면 순간 처리 가능 대수는 min(3,2)=2 이하이다. 세 문에 모두 예약해 놓으면 팀 제약이 숨겨진다. 반대로 실제 작업 전후 팀이 필요 없는 점유 단계가 있다면 min 식은 동시 하역에만 적용한다. 근거: Oracle 자원 유형 문서 및 실제 하역 자원 매핑 기능 https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/location_manager/location_resource_type.htm ; https://www.transporeon.com/en_US/platform/dock-yard-management-hub/shipper/time-slot-management .

### 3.3 실무형 정책 — 예약권 확보와 당일 배정을 구별

[제안] 복잡한 전역 최적화 이전에 다음 운영 규칙을 기준으로 구현한다.

1. **정기 투어 우선 계획:** 반복 밀크런/JIS 배송의 기존 확정 시간을 우선 예약 장부에 올리고, 예약 만료와 취소 시점에 남은 슬롯을 해제한다.
2. **잔여 용량 공개:** 신규 요청은 실제 문·팀 캘린더의 교집합과 호환 그룹, 예상 작업량을 기준으로 첫 실행 가능 후보를 반환한다.
3. **입차 통제:** 최초 예약과 최종 예약, 실제 등록을 비교한다. 허용창을 넘으면 즉시 무조건 거부하지 말고 긴급도, 남은 자원, 후속 작지 영향, 외부 대기를 기록하여 재예약/예외 배정한다.
4. **호환 작업 호출:** 입차 완료 차량 중 선행 조건 충족, 안전 준비 가능, 문·팀 확보 가능인 방문만 후보로 호출한다. 동일 우선순위에는 대기 시간이 긴 순서를 쓴다.
5. **ETA 재계획:** 새 ETA가 현재 예약을 위협하면 영향을 받은 예약만 재검토한다. 이미 진행 중인 안전 작업을 중단해 슬롯을 맞추지 않는다.
6. **예외 및 수동 권한:** 지각·미도착·긴급 운송·통관·장비 고장·적치 차단의 원인과 변경 승인 주체를 기록한다.

근거: Škoda v1.5 §§3–4의 정기/잔여 예약 및 입차 통제 https://www.rudolph-log.com/fileadmin/user_upload/Download/Anweisungen_VW/Allgemeine_Regeln_fuer_LKW-Fahrer_und_Speditionen_SKODA_AUTO_DE_2024_v_1.5.pdf ; Oracle OTM의 가용 자원 탐색 https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/schedule_appointment.htm ; Cargoclix 2025 Auto Move(ETA 및 예약 상태 변경에 따른 재예약 기능) https://start.cargoclix.com/2025/10/14/cargoclix-expands-slot-time-slot-management-system-with-dynamic-auto-move-function/ .

우선순위 구현에는 [제안] 생산위험과 예약 준수, 변경 부담, 대기 누적을 별도로 보여준다. 예를 들면 다음 사전 순서의 lexicographic comparator를 사용할 수 있다.

$$
(\text{hard feasibility},\ \text{predicted stockout risk},\ \text{promise class},\ \text{waiting age},\ \text{stable ID}).
$$

위 순서는 실험 후보이며 실제 벤더가 사용하는 점수식으로 주장하지 않는다. 생산위험은 결정 시각까지 알려진 재고·BOM·release와 ETA로만 계산한다. 위험이 비슷할 때 최초 약속과 오래 대기한 차량을 존중하는 장치를 둔다. 정확한 자동차 OEM의 내부 priority weights: not found. 도크 처리율만 최대화하는 최적화와 생산 납기를 지키는 정책을 구별하는 것이 핵심이다.

### 3.4 병목 판정에 필요한 운영 관찰표

| 현상 | 먼저 확인할 증거 | 독립 조치 / 반대 설명 |
|---|---|---|
| 차량 가용 부족과 도크 대기 동시 발생 | 트랙터·운전자 시간, 외부 대기 포함, 귀책과 휴식 자격 | 문/팀/호출만 개선했을 때 가용 트럭이 회복되는지; 아니면 트럭 또는 운전자가 별도 제약 |
| 예약 만석, 문 실제 유휴 | 노쇼, 미등록, ETA, 교대, 취소 회수, 호환성 | 예약 회수·ETA 기반 배정으로 같은 문 수에서 개선될 수 있음 |
| 모든 호환 문 점유, 팀 가용, 준비된 차량 큐 지속 | 물리 점유와 작업 진행을 동시 확인 | 문 추가만으로 공급 완료가 빨라지는지 확인 |
| 문은 비었으나 적합 팀/지게차 없음 | 작업자 교대 및 장비 상태, 안전 자격 | 팀/장비 증원만 시험; 문 증설 효과는 별도 |
| 하역 완료는 빠르지만 생산 정지 지속 | 검수·적치·내부 운송과 생산 BOM 동시 충족 | 자재 공급 시점을 확인, 도크만의 개선으로 채택 금지 |
| 야드 큐가 줄었으나 공장 외부 대기 증가 | 최초 화물 준비부터 출차 후 가용까지의 전 경로 | 대기 이전인지 실제 감소인지 식별 |

이 표는 제안된 진단 규칙이다. 직접 근거는 Mercedes-Benz Wörth의 입차 허가 및 외부 대기, Oracle 자원 캘린더, BMW Regensburg의 조립 공급 과정이다. https://www.daimlertruck.com/en/newsroom/pressrelease/daimler-logistics-automatic-communications-process-for-inbound-plant-deliveries-daimler-it-and-inbound-logistics-at-the-woerth-plant-manage-innovation-project-in-partnership-with-inform-and-fleetboard-logistics-47366553 ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/location_manager/location_resource_type.htm ; https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory%3A-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system .

## 4. (c) 현장의 숫자: 계약 한계, 예약 파라미터, 실제 계측과 벤더 성과를 구별

### 4.1 OEM·공공기관의 실제 시간 규칙

1분=2틱, 1시간=120틱으로 환산한다. 아래 값은 해당 출처의 조건 안에서만 유효하다.

| 주체/자료/연도 | 원문 수치 및 30초 틱 환산 | 전이 조건 및 사용 금지 |
|---|---|---|
| Škoda Auto / Volkswagen AG v1.5(2024), §3 p.11 | 정기 슬롯 전날 16:00까지, 잔여 슬롯 전날 16:01~23:59 예약; 취소는 해당 시간창 최소 60분 전(120틱) | 동일 규칙을 적용하는 시나리오에서만 예약·취소 기능을 검산한다. 보편적인 슬롯 길이가 아니다. https://www.rudolph-log.com/fileadmin/user_upload/Download/Anweisungen_VW/Allgemeine_Regeln_fuer_LKW-Fahrer_und_Speditionen_SKODA_AUTO_DE_2024_v_1.5.pdf |
| 같은 Škoda §4.1 p.13 | Mladá Boleslav·Kvasiny 등의 명시된 주차장 접근 범위: 예약 기준 60분 전부터 15분 후까지(-120/+30틱). Vrchlabí에는 해당 주차기 조건의 예외와 접수 기준이 있음 | 예약 폭, 실제 하역시간, 생산 납기 허용오차와 다르다. 시설별 기준 시각을 확인해야 함. 동일 URL: https://www.rudolph-log.com/fileadmin/user_upload/Download/Anweisungen_VW/Allgemeine_Regeln_fuer_LKW-Fahrer_und_Speditionen_SKODA_AUTO_DE_2024_v_1.5.pdf |
| 같은 Škoda §5.2 p.17 | 운전자는 정시 슬롯 시작부터 최소 3시간(360틱) 작업 수행 가용성을 확보, 늦으면 중앙 접수부터 산정. 출차용 주차장 최대 15분(30틱). | 3시간은 실제 하역시간이나 법정 연속 주행시간이 아니다. 운전자 가용성·입차조건의 외부 사례. https://www.rudolph-log.com/fileadmin/user_upload/Download/Anweisungen_VW/Allgemeine_Regeln_fuer_LKW-Fahrer_und_Speditionen_SKODA_AUTO_DE_2024_v_1.5.pdf |
| Mercedes-Benz Special Terms 2025, MBST 29/15 §3.5 [계약] | 공급사 측 빈 용기 하역, 적재 및 행정처리의 계약상 최대: 소량화물 2.5t 또는 10m³까지 30분(60틱), 부분화물 10t 또는 40m³까지 45분(90틱), FTL 60분(120틱) | 공급사 차량 제공/합의 시간창에서의 복합 처리시간 상한. 조립공장 하역 평균·분포로 대입 금지. 당사자 간 별도 합의 가능. https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00002454.2025-04.EN.pdf |
| Daimler, Wörth(2020) [운영] | 이동 중 ETA 상태를 15분(30틱)마다 그리고 사전 정의된 거리 지점에서 전달 | ETA 업데이트 간격 실험의 좋은 실제 입력. 15분마다 반드시 도크 재최적화하는 규칙이라는 뜻은 아니다. https://www.daimlertruck.com/en/newsroom/pressrelease/daimler-logistics-automatic-communications-process-for-inbound-plant-deliveries-daimler-it-and-inbound-logistics-at-the-woerth-plant-manage-innovation-project-in-partnership-with-inform-and-fleetboard-logistics-47366553 |
| Christopher Ludwig(2013), Automotive Logistics, Toyota Kentucky Separation Centre [현장 인터뷰] | 175 트레일러/일, 8,900m³/일, 315 공급사, 도착창 30분(60틱), 하역 계획 간격 20분(40틱) | 북미 특정 분류센터의 역사적 사례. 20분은 계획 간격으로 읽으며 트럭별 실측 서비스시간 평균·표준편차 아님. 일본 Mikawa에 직접 대입 금지. https://www.automotivelogistics.media/lean-logistics/toyotas-total-supply-chain-vision/180366 |
| 일본 METI·MAFF·MLIT(2023) [권고] | 1운행당 대기·하역 등 약 3시간이라는 당시 문제 인식, 2시간 이내(240틱)를 목표로 하고 달성 후 1시간 이내(120틱) 추가 단축 노력 | 가이드라인 목표이며 한 문에서 하역하는 방문의 서비스 시간 분포나 법적 일률 최대값으로 사용 금지. https://www.mlit.go.jp/report/press/tokatsu01_hh_000687.html |
| MLIT(2026-07-10), 2025년도 일반화물 실운송 사업자 조사 [공공 집계] | 대표 1일 운행의 평균 구속시간 10시간 13분(1226틱), 대기·하역 등 2시간 2분(244틱). 전년도 대비 각각 1시간 33분, 1시간 16분 감소 | 일반화물의 운행 단위 집계이며 입고 방문 단위가 아님. 예약 시스템 단독의 인과효과를 나타내지 않음. https://www.mlit.go.jp/report/press/tokatsu02_hh_000084.html |
| BMW Group Regensburg(2024-10-29) [운영] | 약 50 무인 견인열차, 140대 이상 스마트 운송로봇, 하루 약 10,000 내부 부품 공급 이동 | 내부 물류의 규모 및 후속 공급 자원 예시. 외부 트럭 수, 하역 문 수, 외부 트럭 예약 처리율이 아니다. https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory%3A-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system |

이 수치들은 평균·최대 계약시간·운영 시간창·갱신 주기·정책 목표·운행당 평균을 섞지 말아야 한다는 것을 보여준다. 예를 들어 Škoda의 180분 잔여 업무 가능성이나 일본의 120분 목표를 하역 서비스시간으로 넣으면 모델 입력의 의미가 틀린다.

### 4.2 상용 시스템 도입 효과 및 신뢰도

| 발행자/연도/매체 | 보고된 변화 | 적용 가능성과 한계 |
|---|---|---|
| INFORM, MTU Aero Engines 고객 성공사례(게시연도 not found), 항공엔진 제조 [벤더/고객 인용] | 하루 약 60건, 4개 램프, 약 500 서비스 제공자. 평균 트럭 throughput time 56→46분(112→92틱), 자체 계산 감소율 17.86% | 동일한 문 수와 도착 집중의 사례로 참고 가능. 작업시간·대기시간·출입 경계 및 전후 표본 수 not found. 공장 밖 대기장 변경도 설명되므로 외부 대기 누락을 확인해야 함. 자동차 OTIF 개선율로 전이 금지. https://www.inform-software.com/en/success-stories/mtu-yard-management |
| Rishel, Bruce & Brownlee, Blake(2026-07-17), Supply Chain Management Review, From salon to dock door [실무 기사, 검색 노출 요약] | 기존 4개 도크를 유지하면서 간단한 Microsoft Bookings 기반 예약·운영 조정, 대기 차량 40대 초과→정상 운영 시 2~3대, 처리량 기록 개선을 보고 | 기존 자원 운영만 바꾼 사례로 가설 생성. 대기열 측정 시점·관측 기간·실제 도착량 통제 not found. 원문 직접 열기 실패, 공개 기사 요약만 확인. https://www.scmr.com/article/from-salon-to-dock-door-repurposing-scheduling-software-for-inbound-flow/Logistics |
| Nichirei Corporation, ESG 공개 정보(FY2021 실적), 일본 냉장·유통 물류 [사업자 자기보고] | 예약이 안정적으로 운영되는 센터에서 도입 전 약 70% 트럭 체류 2시간 이상, 도입 후 97%가 1시간 미만이라고 보고. FY2021 전국 30곳 도입. | 음식 유통, 자동차와 작업 믹스 차이. 성공적으로 운영된 센터에 관한 선택된 전후 비교이며 동일 기준의 평균·표본 수 not found. 원문 직접 열기 403; 검색에 노출된 회사 페이지 텍스트만 확인. https://nichirei.disclosure.site/en/themes/223 |
| Transporeon 제품 공개 설명(게시연도 not found) [벤더 광고] | 도크 대기 최대 40% 감소, 생산성 최대 20% 증가라는 제품 소개 수치 | 도입 효과의 보편 분포·검증 표본·분모 not found. 목표나 보장 성능으로 적용하지 않는다. https://www.transporeon.com/en/platform/dock-yard-management-hub/shipper/time-slot-management |
| INFORM(2024-05-08), SYNCROSUPPLY 출시 보도자료 [벤더] | 100개 이상 조직 도입을 밝히며 Volkswagen, Honda, Continental 등을 예시로 언급. 고객의 계획 dispatch 최대 85% 개선 및 인력 효율 20% 초과 개선을 광고 | 대상·기준·계측 분모·대조군 not found. 자동차 현장에 제품이 배치된 사실의 단서일 뿐 특정 공장의 개선율로 채택 금지. https://www.inform-software.com/en/news/syncrosupply/inform-expands-north-american-operations-for-syncrosupply-product-launch |
| ATRI(2024-09-10), Costs and Consequences of Truck Driver Detention 보고서 발표 [산업 조사] | 미국 2023년 응답 운전자들이 정차의 39.3%에서 detention을 보고; 부문별 연간 117~209시간 구속 보고 | 운전자 설문과 업종별 차이. 실제 문 점유나 수송 부족률의 직접 측정이 아님. 정차/초과대기의 세부 표본 기준은 공개 발표만으로 확정하지 않음. 원문 발표 직접 열기 403; 검색 노출 공식 요약으로 수치 확인. https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ |

평균과 백분위가 다른 자료를 합쳐 단일 '도크 하역시간 20~120분' 범위를 만들면 안 된다. 보고된 수치에서 계산한 유일한 변환은 단위 변환 또는 명시된 전후 감소율이다. 현장 실적은 도입과 동시에 운영 절차, 인력 배치, 정보 품질 및 도착 믹스가 바뀔 수 있어 독립적인 정책 인과효과로 취급하지 않는다.

### 4.3 대기 절감과 트럭 경제성 연결

[정의/유도] 트랙터가 다른 운송에 사용 불가능한 상태에서 줄어든 시간 A[트랙터·틱]은 평균 회수 차량 상당량 A/H로 환산할 수 있다. 단, 실제로 그 시간이 차량 위치·운전자 가용성·화물 준비·남은 운행 가능시간과 일치할 때만 추가 운송으로 이어진다.

$$
\Delta F_{\rm equiv}=\frac{A}{H},\qquad
\Delta F_{\rm deployable}\le \Delta F_{\rm equiv}
$$

두 번째 식은 같은 절약 시간에서 재배치 가능한 시간만을 세는 이 정의의 귀결이다. 실제 추가 차량 수를 추정하는 공식이 아니다. 운전자와 트랙터를 따로 기록하고, 대기와 법정 휴식이 겹치는 경우 휴식에 영향을 준 부분을 다시 원가 절감으로 중복 산입하지 않는다.

계약상 지연 비용은 운송사 청구 조건에서 정해지는 값이다. MBST 29/15 §3.5는 처리 지연에 따른 추가비용과 개별 협의 가능성을 명시한다. 따라서 일반화된 예시 계산은 아래처럼 둘 수 있지만 단가·무료시간·올림·예외는 계약별로 넣어야 한다.

$$
C_{\rm detention}=\sum_i c_i[W_i^{eligible}-f_i]_+.
$$

c_i는 비용/틱, W_eligible은 해당 계약상 청구 대상 체류 또는 대기[틱], f_i는 계약상의 포함 시간[틱]. 이 선형식은 우리 모델의 후보이며 Mercedes-Benz의 실제 청구 알고리즘이라고 주장하지 않는다. 실제 BMW/Škoda/Toyota/Hyundai 운송사 detention 단가, 무료시간, 도크 인건비·건설비: not found. 네트워크 소유 비용을 이미 계상한 경우 동일 원가를 외부 운송사 청구비로 다시 합산하지 않는다. https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00002454.2025-04.EN.pdf

벤더 사용료 역시 독립적인 운송 절감과 구별한다. Cargoclix ETA 공식 제품 페이지에는 앱 기반 ETA 0.5 EUR/예약, 텔레매틱스 연결 1 EUR/예약이 제시된다(제품 공개 가격; 지역·계약 및 변경 가능, 모든 비용 포함 아님). 우리 판 단가로 사용하려면 실제 계약이 필요하다. https://start.cargoclix.com/cargoclix-eta/

### 4.4 대상 판별 증거의 빈칸

| 실제 공장에 필요한 자료 | 이번 조사 결과 |
|---|---|
| BMW Leipzig/Regensburg, 각 도크 그룹의 실차량 도착/서비스 분포와 교대별 가용 문 수 | not found. Regensburg 공식 자료는 내부 운송 규모에 관한 별도 증거. |
| Škoda Mladá Boleslav 실제 시간창별 예약량, 도착 이력, 하역시간·인력·노쇼 원시 데이터 | not found. 공개 운전자 매뉴얼의 계약 규칙만 확보. |
| Toyota Mikawa 공장별 입차 및 하역 실측 분포 | not found. 일본 정부 전체 운송 조사와 북미 Toyota 사례는 보조 근거. |
| Hyundai Asan 및 BMW Spartanburg 실제 문/팀/차량 시간 자료, 동일한 예약 도입 전후 비교 | not found. 우리 판의 계측값을 실제 공장 데이터라고 표시하지 않는다. |
| 자동차 조립 생산 정지 비용, 운송사 계약 단가, 문 추가 CAPEX·팀 추가 OPEX의 공장별 원본 | not found. |
| 자동차 부품 인바운드의 범용 최적 이용률·슬롯 폭·하역시간·벤더 개선률, 무작위 현장 대조시험 | not found. |

## 5. (d) 공개 자료, 재사용 가능한 구현, 접근 조건

기존 보고서에 이미 있는 학술 Zenodo 54/500/640개 합성 인스턴스와 OR-Tools는 반복 나열하지 않는다. 이번에는 실제 인터페이스와 운영 수치의 공개 자료를 보충한다.

| 자원 | 접근 및 활용 | 이용 조건/한계 |
|---|---|---|
| Škoda 운전자·운송사 규칙 2024 v1.5 | 공개 PDF §3 예약, §4 운영, §5 운송차량 요구, 부록의 서식 존재 확인. 회귀 검산에 필요한 접수·취소·가용성 규칙 참고. https://www.rudolph-log.com/fileadmin/user_upload/Download/Anweisungen_VW/Allgemeine_Regeln_fuer_LKW-Fahrer_und_Speditionen_SKODA_AUTO_DE_2024_v_1.5.pdf | 공개 표시본이지만 자유 재배포 라이선스 not found. 실차 원시 로그 없음. PDF 이미지 렌더링 오류, 텍스트 본문으로 확인. |
| Mercedes-Benz Special Terms 2025 | 공개 공급사 계약조건 PDF. MBST 29/15 §§3.5–3.6에 공급 측 처리시간·문서 조건. https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00002454.2025-04.EN.pdf | 공급 계약 자료, 데이터셋 아님. 재배포 라이선스 not found. PDF 이미지 확인 오류, 텍스트 본문 확인. |
| 일본 MLIT 조사 결과(2026) 및 산정 방법 | 공공 발표의 운행 단위 집계값과 측정 규칙을 독립적인 단위·분모 검사에 활용. https://www.mlit.go.jp/report/press/tokatsu02_hh_000084.html ; https://www.revised-logistics-act-portal.mlit.go.jp/method/ | 공개 웹 열람 가능. 방문별 원시 CSV/라이선스 not found. 운행 단위와 방문 단위를 구별. |
| AIAG MMOG/LE, Odette LK03/LK02 | 자동차 공급망 평가·KPI 사전 확보의 후보. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/resources/process | AIAG는 라이선스/구매 안내, Odette는 해당 문서에 로그인/등록 후 다운로드 안내를 표시한다. 전문 열람 또는 무제한 재배포 권한 확보 아님. |
| VDA 4945 v3.2(2026-10) | 운송 상태 메시지 표준, 공식 페이지 ZIP 안내. https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 | 소개는 확인, ZIP 직접 열람·세부 코드·재배포 조건 not found. |
| GS1 EPCIS 2.0 및 구현 가이드 | 사건·위치·시간 표현의 참조 사양. https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ | 공개 문서 조회. 전체 표준 문서나 예제의 재배포 조건은 해당 GS1 문서 권리 표기를 따름. 도크 운영 실측 데이터 아님. |
| Oracle OTM 공식 문서 | 자원, 예약, cutoff, live/drop, 시간창, 재예약 기능의 요구사항 참고. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/location_manager/location_resource_type.htm | 공개 온라인 도움말. 상용 제품은 별도 라이선스. 실행 엔진, 내부 솔버 소스 및 고객 데이터 공개 not found. |
| Warp Tools, wearewarp/warp-tools (연도 not found) [오픈소스 후보] | GitHub README의 Dock / Appointment Scheduler(apps/dock-scheduler), 독립 SQLite 데이터베이스, 샘플 시드 데이터 및 실행 안내. README 기준 MIT 라이선스 표시. https://github.com/wearewarp/warp-tools | 도크 예약 UI·저장 구조의 후보. LICENSE 원문과 하위 앱 직접 열기는 캐시 오류. 코드 동작, 동시성, 호환성, 안전 제약 및 실제 도입 실적 검증 not found. 재사용 전 정확한 커밋의 LICENSE와 의존성·스키마를 검토한다. |
| INFORM/Transporeon/Cargoclix 사례 | 운영 규모, 기대 지표, 예외 처리 모델의 후보. https://www.inform-software.com/en/success-stories/mtu-yard-management ; https://www.transporeon.com/en/platform/dock-yard-management-hub/shipper/time-slot-management ; https://start.cargoclix.com/slot/ | 공개 소개를 열람할 수 있지만 원시 고객 이벤트 파일 및 시뮬레이터용 자유 재사용 라이선스 not found. |

우리 판 전체(운송 투어, 예약/야드, 문·하역팀, 공급 재고, 조립 BOM, 결품 정지와 마감 지각 비용)를 재현하는 검증된 산업 오픈소스 엔진은 이번 조사에서 not found. Warp는 새로운 구현 후보이지 평가가 완료된 산업 솔버가 아니다. 실제 시스템과 연결하지 않고 먼저 작은 예약/실행 API 모형을 만들 수 있다.

## 6. (e) 우리 시뮬레이션의 재현 실험 — 현장식 예약 제약이 실제 병목을 해소하는지

아래는 실행하지 않은 **사전등록 제안**이다. 기존 Q118 보고서의 독립 D/U/F 용량 실험과 공통난수 원칙을 전제로, 운영상 추가로 필요한 실험만 구체화한다. 엔진 버전, 현재 enable된 정책, 실제 계약 값, 실차량 원시자료는 이번 작업에서 확인하지 않았다. 실험 설정값은 산업 통계가 아니라 명시된 외부 계약 사례 또는 합성 검산값이다.

### 6.1 계측만 추가한 기준판을 우선 봉인

기준판 B는 실제 현재 활성화된 정책(강제 복귀/머무름 여부 포함)을 그대로 사용한다. 비교를 위해 일부러 기존 예약을 끄거나 약한 FCFS를 새 기준판으로 삼지 않는다. 실제 레버 설정값 not found. 기준판의 8.6일 런, Leipzig H=24,780틱(내부 브리프), 30초 단위, 초기 재고·차량 위치·초기 예약·주문 모집단·초기 대기·교대·난수 외생 입력을 해시로 보존한다.

계측용 로그를 추가하기 전후 동일 seed로 비용, 정시율, 이벤트 해시를 비교한다. 계측만으로 스케줄이나 난수 소비가 달라지면 성과 시험 중단. 외생 사건 ID를 기준으로 난수 재사용하고, 예약 여부에 의해 이동 횟수가 바뀌더라도 관계없는 수요나 고장 난수가 달라지지 않도록 한다. 기존 방법의 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q118/webgpt.md (원문이 인용한 공통난수: Glasserman & Yao, 1992, Management Science, https://doi.org/10.1287/mnsc.38.6.884).

새 이벤트 필드:

    appointment_id, first_window, latest_window, appointment_version
    created_at, confirmed_at, cancelled_at, cancellation_reason
    actual_outer_arrival, eligible_gate_time, gate_entry, gate_exit
    eta_issued_at, eta_value, eta_source, appointment_change_reason
    resource_group_id, reserved_resource_minutes, door_id
    dock_acquired, safety_ready, unload_start, unload_end, dock_released
    crew_id, forklift_id, staging_id, receiving_available_at
    driver_id, tractor_id, trailer_id, live_or_drop
    legal_break_eligible, break_started, break_completed
    wait_reason_mask, excluded_reporting_wait_reason
    shipment_id, planned_item_qty, received_item_qty

필드명은 제안이며 현행 코드의 실제 이름이 아니다. 내부 재고가 공장·품목별 총량이면 운송 ID는 입고까지의 기록에 한정하고 물리 lot의 추적성을 주장하지 않는다.

### 6.2 합성 검산: 현장 규칙을 틱에서 확인

다음은 결정론적 정답이 있는 인공 사례다. 명시되지 않은 자원은 충분하고 동일 초기 조건, 반열린 시간구간을 쓴다. 실제 공장 처리시간의 추정이 아니다.

| 사례 | 입력 | 사전 기대 결과 |
|---|---|---|
| A. 예약 단위 올림 | 15분(30틱) 최소 단위, 40분(80틱) 작업 예측, 5분(10틱) 버퍼 | 3슬롯 예약, 90틱. 실제 하역이 91틱이면 실제 점유는 91틱이고 다음 예약 충돌을 재계획; 강제로 90틱에 작업 종료시키면 실패. |
| B. 예약과 물리 작업 불일치 | 문 3, 팀 2, 3대 동시 도착, 직접 작업 각 40틱, 둘을 동시 확보해야 함 | 동시에 하역 가능한 대수 2. 3번째 시작은 40틱 이후, 종료 80틱. 세 문 예약 가능하다는 이유로 3대 동시 하역하면 실패. |
| C. 대기 KPI 착시 | 실제 외부 도착 0, 첫 작업 150, 종료 210틱, 최초 창 시작 0, 재예약 시작 120 | 보고상 대기는 150→30틱, 물리 대기 150틱·방문 210틱 불변, 차량 추가 가용 0. 예약 변경만으로 운송원가를 줄이면 실패. |
| D. 노쇼 슬롯 회수 | 문 1, 첫 예약 0~40틱 노쇼, 2번째 방문 준비 완료 0틱, 예약 40~80; 최초 예약의 회수 허용 시각 20틱 | 회수 미사용이면 두 번째 방문 40 시작, 회수 시 20 시작·60 종료. 회수 전에는 중복 확정 금지. |
| E. 휴식 적합성 | 차량 대기 90틱(45분), 하나는 업무로부터 완전히 벗어남·회복 가능, 다른 하나는 30틱 시점 차량 이동 업무 수행 | 전자의 적법성 조건이 충족되면 연속 휴식 90틱 인정, 후자는 동일한 연속 휴식으로 인정하지 않음. 세부 법정 규칙과 현재 기록 검증. |
| F. drop/live | 물리 문과 트레일러 점유 120틱. live 차량은 그동안 연결 유지, drop 차량은 분리 작업 완료 10틱 후 가용, 별도 연결 가능한 후속 작업 있음 | 문 점유 양쪽 120틱. 트랙터 점유 차이 110틱. 트레일러·야드 가용성 유지. |
| G. 취소 마감 | Škoda 사례형 예약 시작 600틱, 취소 마감 120틱 전 | 480틱까지 허용; 481틱은 늦은 취소 처리. 실제 계약의 경계 포함 여부는 입력 계약에서 고정한다. |
| H. 생산재고 지연 | 하역 종료 40틱, 검수·적치 완료 100틱, 다른 BOM 부품은 충분, 생산이 기다리는 상태 | 생산 시작 가능 시각 100틱; 40틱에 결품 정지를 해제하면 실패. |

B의 결과는 자원 제약의 직접적인 귀결, C는 일본 MLIT 정의를 변형한 합성 계산, E는 EU 휴식 정의의 회귀 테스트, F는 Oracle live/drop 구분, G는 Škoda 계약 입력의 회귀 테스트다. 근거 원문:
- https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm
- https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/location_manager/location_resource_type.htm
- https://www.revised-logistics-act-portal.mlit.go.jp/method/
- https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231
- https://www.rudolph-log.com/fileadmin/user_upload/Download/Anweisungen_VW/Allgemeine_Regeln_fuer_LKW-Fahrer_und_Speditionen_SKODA_AUTO_DE_2024_v_1.5.pdf

### 6.3 운용 개선 실험: 같은 물리 자원으로 어느 것이 효과를 내는가

| 팔 | 변경(다른 레버는 고정) | 실험 질문 |
|---|---|---|
| B | 실제 활성 기준판 | 기준 |
| S1 | 정기/잔여 예약, 교대 캘린더와 문·팀 호환 제약 | 실제 가용 용량에 맞춰 예약만 했을 때 개선되는가? |
| S2 | S1 + 수량 기반 작업시간/예약 폭 + 취소/노쇼 회수 | 예약 낭비와 과예약을 줄일 수 있는가? |
| S3 | S2 + ETA 실시간 갱신(15분 사례 및 다른 훈련 후보) + 재예약 | 변동 상황에서 대기와 지각을 개선하는가? |
| S4 | S3 + 입차 허가/외부 대기/호환 문 호출 + 생산 위험 우선 | 현장 통제와 공급 시점 연계가 네트워크 비용까지 줄이는가? |
| D | B + 후보 공장의 호환 문 1개 | 실제 물리 문 제약의 독립 개입 |
| U | B + 해당 하역팀 또는 장비 1단위 | 물리 문이 아닌 하역 자원 독립 개입 |
| F | B + 차량 1대 및 실제 가용 운전자(운전자는 별도 제한을 두는 경우 독립 팔 추가) | 차량 가용 능력의 독립 개입 |
| DU/DF/UF/DUF | 각 자원 조합 개입 | 공동 병목 여부 |
| S4+D / S4+U / S4+F | 예약 개선 이후 같은 독립 개입 | 병목 이동과 물리 증설의 잔여 가치 확인 |

기존 정책에 이미 있는 기능은 중복 팔에서 제외하며, 새 기능이 자원 수나 물리 하역시간을 동시에 몰래 개선하지 않도록 한다. S1~S4의 도크/팀/차량 수는 기준판과 동일. 외부 자료에서 확보한 15분 ETA 주기, 30분 도착창, 20분 하역 계획 간격은 별도의 사례로만 테스트하며 한 OEM의 일체형 표준으로 합치지 않는다. 초기 예상 처리시간은 우리 판의 과거 로그에서 유형·수량·교대별로 보정하고 신뢰구간을 저장한다. 실제 로그가 없으면 해당 보정 상태는 not found; 계획용 합성값과 사실값을 구분한다.

예약 계획이 운송사 측 출발을 늦출 수 있으므로 최초 화물 준비시각은 변경하지 않는다. 운송사의 재예약은 공장 정책과 상호작용할 수 있다. 도크 정책 비교에서 배차 ranking 자체는 고정하되 출발 가능 시간의 예약 제약은 명시적으로 변경한다. 최적화 실패 시 현재 안전한 배정 규칙으로 돌아가고 계산 제한, fallback 사유, 최초·변경 예약, 영향받은 다른 예약을 저장한다.

### 6.4 KPI 이중 장부와 유한기간 마감

사용자 제공 원가 정의에서 기존 장부와 진단 장부를 함께 산출한다. H는 종료 경계 틱, D_j는 작지 j의 납기 틱, C_j는 종료 시각(미종료면 정의 불가), q_j는 수량, k_j는 지각 단가[비용/(개·틱)]이다.

$$
J_{\rm late,old}=\sum_{j:C_j\le H}k_jq_j[C_j-D_j]_+.
$$

$$
J_{\rm late,accrued}=\sum_{j:D_j\le H} k_j q_j [C_j^*-D_j]_+,\qquad
C_j^*=
\begin{cases}
C_j,&\text{H 이내 종료},\\
H,&\text{H 시점 미종료}.
\end{cases}
$$

위 accrued 식은 전체 작지 수량에 지각 비용을 부과한다는 현재 정의를 그대로 연장한 경계 진단이다. 부분 완료 수량별 약정 원가가 필요하다면 별도 계약으로 변경해야 한다. H 이후의 최종 지각을 추정하지 않는다. 원문 Q118의 장부 경계 가설을 유지한다. 사용자 제공 정의 및 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q118/webgpt.md .

고정 주문 모집단 P={j: 해당 런 안에 납기가 있는 작지}, 분모가 0이면 미정으로 정의한다.

$$
OTIF=\frac{\#\{j\in P:C_j\le D_j,\ j\text{가 종료됨}\}}{|P|}.
$$

작지 생산 수량, 완성 수량, 미완료 수량, 기존 장부, 경계 진단 장부, 정지 비용, 트럭/연료/감가/재고 비용, 최초 예약 준수율, 최신 예약 준수율, 보고 대기와 물리 대기, 문·팀·차량 이용률, 외부 대기 및 실제 재배치 가능 차량시간을 나란히 기록한다.

운송사 계약 비용과 시뮬레이터 소유 비용은 적용 범위와 이전지급을 구별한다. 문·인력 증설에 대한 신뢰할 만한 현실 비용이 없는 경우 D/U/F 서비스 민감도만 판정하고 경제적 도입 결정은 보류한다.

### 6.5 어떤 차이가 binding constraint인가

[제안] J_service = 정지 비용 + 경계 누적 지각 비용으로 비교하되 완성량과 OTIF, 미완료를 함께 본다. 각 동일 시드 s의 기준 비용과 팔의 비용 차이를

$$
z_{r,s}=J_{{service},B,s}-J_{{service},r,s}
$$

로 정의한다. 양수는 절감이다. D, U, F 독립 개입 및 조합에서 z를 비교한다. 같은 1단위 추가가 용량 비율은 다를 수 있으므로 실제 추가 문-틱/팀-틱/차량-틱과 비용을 표시하고 비율로 임의 정규화하여 경제적으로 동등하다고 주장하지 않는다.

$$
\overline z_r=\frac{1}{n}\sum_{s=1}^n z_{r,s},\quad
CI_{95}=\overline z_r\pm t_{0.975,n-1}\frac{s_z}{\sqrt n}.
$$

n은 독립 시드 짝 수, s_z는 시드 짝 차이의 표본 표준편차. 짝 차이의 평균에 t 근사가 타당할 때 사용하고, 그렇지 않으면 시드 쌍 단위 재표본 분석을 보조로 한다. 독립 반복이 아닌 작지·틱을 독립 표본으로 간주하지 않는다. 공통난수 비교 근거: Glasserman & Yao(1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 .

진단 판단은 다음과 같다.

- D만 완화했을 때 공급·정지·경계 지각이 실질 개선되고 F/U보다 크며, 예약 개선 후에도 D의 효과가 남으면 **물리 문 병목** 후보를 확정하는 방향.
- U만 효과가 있고 D만은 실질효과가 없으면 **팀/장비 병목**. 팀 증설과 문 증가를 묶어 수행하지 않는다.
- F 또는 운전자 독립 팔이 효과적이면 **차량/운전자 제약**. S4 후 F 효과가 작아지면 차량을 묶고 있던 도크/야드 대기가 부분 원인이었을 가능성.
- S1~S4가 효과적이고 D/U/F 추가가 거의 효과가 없으면 **예약·배정·정보 제약**이 물리 자원 증설보다 좋은 레버일 가능성.
- 단일 완화가 작고 조합만 크게 효과가 있으면 공동 제약. 신뢰구간이 넓으면 불명확으로 판정한다.

### 6.6 홀드아웃, 반증 조건, 채택

Leipzig 훈련에서만 파라미터를 선택한다. 기존 프로젝트의 봉인된 판정 계약(비용 상대 상한, OTIF 마진, 새 위반 및 차단 작지 금지)을 우선 사용하고 실제 수치는 not found로 남긴다. 실험 전 소유자가 이미 확정한 숫자를 manifest에 넣어야 한다. 기존 계약을 대체하는 숫자를 임의로 확정하지 않는다. 제안 시드 집합: 훈련 1101~1120, 독립 검정 2101~2140, 홀드아웃 3101~3140. 이는 재현 가능한 후보 식별자이지 검정력 확보의 증거가 아니다. 파일럿 분산과 최소 실질효과로 검정 시드 수를 봉인하고 결과를 보고 변경하지 않는다.

외부 운영 규칙의 재현 검산은 Škoda 수치 기반 합성 판에서 실시하고, 정책 일반화 검증은 튜닝에 전혀 쓰지 않은 Mikawa 또는 Asan 구성 하나를 사전 봉인하여 시행한다. 해당 판이 과거 훈련에 사용되었다면 새 구성과 신규 시드를 봉인한다. 공장 고유 차량 배치·운행 시간·물리 캘린더 등 입력만 바꾸고 정책·판정식을 다시 맞추지 않는다. 실제 일본/한국 OEM의 입력값이 없으므로 현실 검증이라고 주장하지 않는다.

| 사전 무효화 조건 | 판단 |
|---|---|
| C 검산에서 보고 대기만 줄었는데 물리 대기/비용이 줄었다고 기록 | 장부 실패, 정책 시험 중단 |
| S 정책이 시설 안 대기를 줄이지만 시설 밖/출발지 대기를 증가시켜 전체 차량 가용·공급시점·비용이 개선되지 않거나 악화 | 네트워크 개선 주장 기각. 다만 야드 혼잡 또는 안전 자체의 개선은 별도 표시 |
| 도크 예약 성공이 미래 실제 도착시각, 미래 실제 하역 완료시각 또는 아직 발행되지 않은 주문을 사용 | 운영 가능성 주장 무효, oracle 실험으로만 분류 |
| 예약의 취소/재예약으로 최초 수요 분모가 감소하거나 OTIF가 겉으로 상승 | KPI 계약 실패 |
| 문 또는 팀 추가는 반응이 작고 운전자 추가만 효과적 | 물리 도크 병목 가설 기각 |
| 현장 KPI는 좋아지나 생산 정지, 미완료·경계 누적 지각, 비용 계약에 실패 | 전체 정책 채택 기각 |
| 도크 안전 준비/적재 호환성/운전자 휴식·운행 규칙 위반, 장부에 없는 작업 강제 종료, 예약 중복 | 하드 실패 |
| 훈련판에서만 효과 있고 봉인 홀드아웃의 기존 판정 계약에 실패 | 일반화 주장 기각. 판 한정 운영 가능성만 별도 검토 |
| 실질효과를 확인할 정밀도가 부족 | 불명확; 성공·실패를 단정하지 않음 |

### 6.7 재현 산출물과 실행 순서 [제안]

    manifest:
      engine_commit, board_id, tick_seconds, horizon_ticks
      initial_state_hash, original_due_order_ids_hash, exogenous_input_hash
      paired_seeds, resource_calendar_hash, policy_versions
      appointment_rule_version, reporting_boundary_version
      preregistered_decision_contract, heldout_board_id
    appointment_events:
      first_and_latest_window, booking_versions, cancellation_and_calloff
      eta_issue_time, eta_prediction, actual_arrival
    resource_events:
      actor_id, event_tick, resource_id, blocking_mask
      actual_service_interval, release_time, physical_wait_interval
      legal_break_eligibility
    paired_metrics:
      old_and_accrued_ledger, due_order_counts, ontime_counts, open_qty
      total_cost, stockout_ticks, physical_and_reportable_wait
      outside_wait, useful_truck_ticks, deployable_truck_ticks
      appointment_adherence_first_and_latest, resource_availability
      resource_occupancy, resource_blocking, violations

    1. validate_synthetic_operational_contract_cases()
    2. verify_instrumentation_does_not_change_baseline()
    3. train_S_parameters_on_training_seeds_only()
    4. freeze_policy_and_judging_contract()
    5. run_B_S_D_U_F_and_combinations_with_paired_exogenous_inputs()
    6. compute_deltas_and_uncertainty_on_testing_seeds()
    7. repeat_frozen_policy_on_sealed_heldout_case()
    8. publish_all_arms_and_rejections_without_reselecting()

기존 Q118 보고서가 이미 상세히 제공하는 학술 실험의 반복이 아니라, 예약 장부와 물리 장부를 분리하는 추가 검산의 목적이다.

## 7. 학술 모형과 실무의 차이 및 미해결 사항

| 학술 최적화에서 간략화할 수 있는 항목 | 실제 현장 문서가 보여주는 추가 요구 |
|---|---|
| 트럭 도착시각과 작업시간을 입력으로 고정 | ETA는 예측이며 갱신되고 예약·입차의 승인, 실측 종료와 다르다. Wörth 및 Škoda 운영 근거 |
| 문 한 개가 한 작업을 처리 | 문·팀·장비·안전 준비·후속 적치의 동시 가능 여부가 중요하다. Oracle 자원 문서와 OSHA 적용 규정 |
| 예약폭은 고정, 창 밖 방문은 불가능 | 정기·잔여 예약, cutoff, 우선순위, 허용오차, 노쇼 회수, live/drop 등이 별도 설정된다. Oracle·Škoda 문서 |
| 도크 앞 큐 길이만 최소화 | 물리 대기와 계약 보고 대기, 공장 밖 대기, 휴식 자격, 생산 자재 도착을 함께 평가한다. MLIT·Daimler·BMW 근거 |
| 최적 스케줄을 바로 시행 | 운송사 확인, 계획 변경 권한, 운영자 조정, 실측 상태 메시지 및 안전한 fallback이 필요하다. Mercedes-Benz TM·Oracle 문서 |

근거 원문: https://supplier.mercedes-benz.com/docs/DOC-1495 ; https://www.daimlertruck.com/en/newsroom/pressrelease/daimler-logistics-automatic-communications-process-for-inbound-plant-deliveries-daimler-it-and-inbound-logistics-at-the-woerth-plant-manage-innovation-project-in-partnership-with-inform-and-fleetboard-logistics-47366553 ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.revised-logistics-act-portal.mlit.go.jp/method/ .

**확인 한계와 임의 설계 결정:** 기존 조사와 중복되지 않는 현장 근거를 우선했다. 여러 OEM/벤더 페이지는 검색 노출 본문만 확보했고 일부 PDF 이미지 렌더링에 실패하여 추출된 본문 위주로 사용했다. VDA 최신 공개 소개의 ZIP 내부, MMOG/LE·Odette의 전문 조항, Warp Tools 라이선스 원문 및 하위 앱 실행은 직접 검증하지 못했다. 각 공장의 원시 도착/서비스 로그와 문·트럭 비용, 실제 개선 효과를 확보하지 못했다. 본 보고서는 실제 엔진을 실행하거나 정책 성능을 검정한 결과가 아니라 사전등록용 연구 설계다. 독립 팔의 증가량, 합성 예제, 예약 정책 순서, 시드 번호와 홀드아웃 후보는 제안이며 사용자 확정값이 아니다. 모든 수치 채택은 실제 판의 작업량, 자원 달력, 계약 및 원시 관측으로 검증한 후 결정한다.

## 8. 이 관점이 우리 판에서 바꾸는 것 → 출처

| 우리 판에 대한 변경 권고 | 지지 원문 URL |
|---|---|
| 예약·실제 입차·하역·재고 사용 가능 시점을 분리하고 최초/최종 약속을 보존 | https://supplier.mercedes-benz.com/docs/DOC-1495 ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/warehouse_flow_mgmt/select_stop_location_for_appointment.htm |
| Škoda형 정기/잔여 예약, 취소 마감 및 입차 허용 범위를 시설별 파라미터로 표현 | https://www.rudolph-log.com/fileadmin/user_upload/Download/Anweisungen_VW/Allgemeine_Regeln_fuer_LKW-Fahrer_und_Speditionen_SKODA_AUTO_DE_2024_v_1.5.pdf |
| 도크 문과 하역팀·장비를 독립 자원으로 두고 가변 예약 폭 및 실제 점유를 계산 | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/location_manager/location_resource_type.htm ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm ; https://start.cargoclix.com/project-details/zeitfenstermanagement-lost-rampenstau-bei-wurth/ |
| 외부 대기까지 포함한 물리시간과 화주 귀책·계약상 보고시간을 두 장부로 계측 | https://www.revised-logistics-act-portal.mlit.go.jp/method/ ; https://www.daimlertruck.com/en/newsroom/pressrelease/daimler-logistics-automatic-communications-process-for-inbound-plant-deliveries-daimler-it-and-inbound-logistics-at-the-woerth-plant-manage-innovation-project-in-partnership-with-inform-and-fleetboard-logistics-47366553 |
| ETA 주기와 재예약을 시험하고 휴식·안전 조건을 하드 제약으로 유지 | https://start.cargoclix.com/2025/10/14/cargoclix-expands-slot-time-slot-management-system-with-dynamic-auto-move-function/ ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 |
| 생산 투입 전 검수·내부 운송과 BOM 충족을 반영; 도크 완료를 생산 공급과 동일시하지 않음 | https://www.automotivelogistics.media/lean-logistics/toyotas-total-supply-chain-vision/180366 ; https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory%3A-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system |
| 계약 최대시간·하역 계획간격·통계 평균을 별개 입력으로 유지 | https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00002454.2025-04.EN.pdf ; https://www.mlit.go.jp/report/press/tokatsu02_hh_000084.html ; https://www.automotivelogistics.media/lean-logistics/toyotas-total-supply-chain-vision/180366 |
| 현행 정책 기준 및 봉인된 홀드아웃에서 물리 자원 D/U/F의 독립 개입과 S 예약 정책의 서비스 효과를 분리하여 반증 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q118/webgpt.md ; https://doi.org/10.1287/mnsc.38.6.884 ; 실험 팔 및 경계 KPI는 본 보고서 제안 |
