---
id: X031-webgpt-practice
question_id: X031
domain: dispatch-loading
source: webgpt-practice
title: 전기트럭 충전 대기와 잔량 제약
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #7 — 전기트럭을 도입했을 때 운송 능력과 전력 설비 병목을 함께 계산할 수 있어야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X031 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X031 연구보고서 — 전기 트럭 배차와 공유 차고지 충전기의 결합: 현장 실무 · 표준 · 벤더

조사일: 2026-11-28. 조사 방식: 일반 웹 검색, 표준 발행기관의 공개 서지·범위, 제조사 데이터시트·매뉴얼, 정부 지침, 업계 실측 사례 및 공개 데이터 카탈로그 대조. Deep Research 미사용.

## 0. 결론 및 기존 보고서와의 차이

**배차 시스템에 필요한 것은 충전기 정격 kW를 이용한 단순한 충전시간 계산기가 아니라, 다음 운행에 필요한 에너지를 충전 완료 시각까지 확보하는 차량별 충전 계약과, 물리적 접속구·공유 전력모듈·사이트 전력·실제 도착 및 출차를 관리하는 차고지 실행 계약이다.** 차량의 충전 수용곡선과 차고지 전력분배 상태가 변할 때마다 이 계약을 재판정해야 한다.

기존 일반 조사편 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X031/webgpt.md (읽은 blob SHA: b7d3b2aacc9a4267bacb6c55e9ef3258d3a5585b)는 EVRP 학술 연구, FASTSim, ANL 충전시험, 독일 eActros 19대, 미국 3개 차군 일정 CSV의 재계산, 기본 에너지·충전 수식 및 합성 반례를 이미 다뤘다. 이 편에서는 그 학술 알고리즘 및 CSV 수치 재계산을 반복하지 않고, 구매 사양·시험 경계·실제 충전관제의 정보·전력 제약·실제 운송사 운행 사례를 보강한다. 사용자 지정 세 시드 자료는 자료 유형과 재생 가능성을 확인하기 위해 다시 검토한다.

| 증거 분류 | 이번 조사에서 추가로 확인한 사항 | 근거 URL |
|---|---|---|
| 확립: 표준의 적용 범위 | ISO/SAE 충전성능 시험, EV–EVSE 통신, DC 충전설비의 안전/인터페이스 표준은 서로 역할이 다르다. 어느 하나도 모든 트럭의 충전곡선이나 최적 배차를 정하지 않는다. | https://www.iso.org/standard/84172.html ; https://www.iso.org/standard/77845.html ; https://webstore.iec.ch/en/publication/32973 |
| 제조사 문서로 확인 | 배터리 총 설치량과 가용량은 다를 수 있으며, 20–80% 충전시간은 피크 전력과 단순히 일치하지 않는다. | https://www.mercedes-benz-trucks.com/content/dam/brandhub/markets/gb/files/product-sheets/eActros-600-product-sheet.pdf.coredownload.pdf |
| 벤더 실행 기능으로 확인 | 공유 전력모듈을 차량 수용전력에 맞게 재배분하는 충전기, 예정 출차·SOC를 받아 스케줄링하는 차고지 관리시스템이 존재한다. | https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management ; https://assets.ctfassets.net/17si5cpawjzf/3y4u0UGYIyzTq78lEsX0v0/d1448b0f195dc17dac9c6d50464a762e/DepotFinity_Product_Data_Sheet_V5.1.pdf |
| 관측: 현장별 조건부 | 유럽 중량급 트랙터-트레일러, 중국 자동차 부품 운송 및 건설 운송 사례에서 충전 시작 SOC, 충전 지속시간, 에너지 소비가 다르게 관측된다. | https://www.theicct.org.cn/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf ; https://www.theicct.org.cn/wp-content/uploads/2026/02/ID-455-%E2%80%93-Yangtze-freight_working-paper_final.pdf ; https://theicct.org/wp-content/uploads/2024/11/ID-248-%E2%80%93-Zhengzhou-trucks_final2-1.pdf |
| 실무상 통상적 지침 | 출차 요구, 배터리 상태, 체류 시간과 전력 한도를 함께 관리하고 계측 원천을 확인한다. | https://www.energy.gov/cmei/femp/smart-charge-management-implementation-federal-fleets ; https://www.energy.gov/cmei/femp/best-practices-measuring-and-reporting-electricity-use-federal-fleet-electric-vehicles |
| 조건부·미검증 | 특정 벤더의 우선순위 제어, FCFS, 부분 충전, 완충 등 어느 것이 TAKT 정시율과 생산손실에 최적인지는 not found. 공개 자료를 연결한 실제 재생 시험도 아직 하지 않았다. | https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management ; https://www.energy.gov/cmei/femp/smart-charge-management-implementation-federal-fleets |

### 0.1 범위와 가정

프로젝트 제공 내부 브리프(00-PROJECT-BRIEF.md, 2026-11-28, 공개 URL: not found)는 30초 틱, Leipzig 기준 24,780틱, 공장·허브·운송차량, 동일 시드 짝 비교, 총비용·정시율·법규 위반·막힌 작지를 판정하는 유한기간 이산사건 시뮬레이터를 설명한다. 이것은 외부 실증 결과가 아니라 이 보고서가 적용될 프로젝트 입력이다.

첫 구현의 범위는 전기 트랙터 또는 전기 단일차체 화물차, 수동 분리 가능한 비구동 트레일러, 여러 화물의 수집·배달, 지정 차고지의 전도식 충전으로 가정한다. 전기 구동 트레일러, 냉동기 독립 배터리, 배터리 교환, 도로상 동적 충전, V2G 등은 별도의 에너지 원장을 갖도록 남겨 둔다. 실제 배터리 물리 모델·포트 종류·도로 규제는 지역별 및 차종별 입력이다. 자료가 없을 때 10% reserve, 80% 충전 상한, 150 kW 일정 전력 등을 실차의 보편적 기본값으로 확정하지 않는다.

이하 '표준'은 확인한 판의 공개 적용 범위, '벤더'는 제조사 명세/기능 주장, '실측'은 해당 조사에서 실제로 관측·보고된 값, '재계산'은 공개 수치로부터 명시한 가정하에 계산한 값, '제안'은 TAKT 구현 계약이다. 법규와 표준의 전문 접근 권한 또는 공식 인증서가 없는 부분은 해당 내용의 법적 준수나 인증을 주장하지 않는다.

## 1. 표준과 현장 지침: 어떤 계약을 어디에서 가져올 것인가

### 1.1 표준의 역할과 한계

| 발행기관/연도/문서 | 공개 범위에서 확인한 내용 | TAKT에서 가져올 것 / 가져오면 안 되는 것 | 원문 URL |
|---|---|---|---|
| ISO/SAE, 2024, ISO/SAE 12906:2024, Electrically propelled road vehicles — Test procedures for evaluating charging performance | 비교 가능한 일반적 조건에서 EV 충전 성능을 평가하고 운전자/운영자에게 정보를 제공할 시험 절차. ISO/TC 22/SC 37, 2024-12 발행. | 충전 시험의 조건·측정 구간·결과를 보존한다. 이 표준의 존재로 차종별 SOC–전력 곡선이나 최소 reserve가 정해졌다고 하지 않는다. 전문 세부 시험 조항: not found. | https://www.iso.org/standard/84172.html |
| ISO, 2019, ISO 15118-1:2019, Road vehicles — Vehicle to grid communication interface — General information and use-case definition | EVCC와 SECC 간 통신의 일반 정보와 이용 사례. EV 내부 배터리 통신 자체를 모두 정의하는 것이 아님. | EV–충전기 협상과 BMS/차량 텔레매틱스의 정보 원천을 분리한다. | https://www.iso.org/standard/69113.html |
| ISO, 2022, ISO 15118-20:2022, 2nd generation network layer and application layer requirements; Amd 1:2026 | EV–EVSE 애플리케이션 계층 및 충전 제어 통신, 양방향 관련 기능. 2026년 7월 개정 공시에는 MCS 서비스 등이 포함된다. | 지원 프로토콜·펌웨어·협상 가능 전력/전압·전류를 별도 호환성 조건으로 둔다. 실제 차량/포트에 구현된 기능인지는 별도로 확인. | https://www.iso.org/standard/77845.html ; https://www.iso.org/standard/87920.html |
| IEC, 2023, IEC 61851-23:2023, DC electric vehicle supply equipment | DC 전력공급설비의 안전, 시험, 열관리 및 여러 출력 관련 범위. 공개 범위에 공급측 A 최대 1,000 V AC/1,500 V DC, 차량측 B 최대 1,500 V DC가 나타난다. | DC EVSE의 전압·전류·출력·설비 제한과 장애 상태를 모델링한다. 범위상 최대값을 개별 제품의 실사용 사양으로 쓰지 않는다. | https://webstore.iec.ch/en/publication/32973 |
| IEC, 2026, IEC 61851-23-3:2026, megawatt charging system 관련 DC EVSE | 공개 색인상 MCS용 DC 설비, 차량측 최대 1,250 V DC, IEC TS 63379 커플러 관련. 원문 상세 페이지 직접 로딩은 실패했다. | MCS와 CCS의 포트 호환성 및 설비 경계를 구분한다. 구체 조항 및 적합성 시험 확인: not found. | https://webstore.iec.ch/en/publication/69016 |
| SAE International, 2025-03, SAE J3271_202503, Technical Information Report (TIR), Megawatt Charging System for Electric Vehicles | 공개 색인에서 MCS 커플러·통신·냉각·전력망 및 상호운용성 관련 범위 확인. 기술정보보고서이며 그 자체를 법규 또는 확정적 권고 규격으로 부르지 않는다. 본문 페이지 직접 열람 지연. | 인터페이스/열적 한계를 자산 사양에 기록한다. 배차에서 무조건 MW급 출력을 사용할 수 있다는 근거는 아니다. 전문: not found. | https://saemobilus.sae.org/standards/j3271_202503-sae-megawatt-charging-system-electric-vehicles ; https://doi.org/10.4271/J3271_202503 |
| Open Charge Alliance, OCPP 1.6 / 2.0.1 / 2.1, 공식 프로토콜 안내 | 충전기–관리시스템 통신. 1.6도 smart charging을 지원; 2.0.1은 장치관리·거래 처리·스마트 충전을 확장, 1.6과 하위 호환되지 않음. OCA는 OCPP 2.0.1이 2024년 IEC 63584로 국제표준화되었음을 안내한다. | 포트 상태·거래·측정·제한·오류를 수집하는 어댑터. 물류 ETA나 화물 인수/인도 기록, 실제 SOC의 품질은 다른 시스템과 결합해야 한다. | https://openchargealliance.org/protocols/open-charge-point-protocol/ |
| European Commission, 2022, Regulation (EU) 2022/1379, Official Journal | 중량급 차량의 에너지/CO2 관련 인증 규정 개정에 전동화 등 기술이 반영된다. | 인증된 차량 성능 경계와 실제 운행 조건을 구분한다. 인증 수치를 경로의 실제 소비량으로 치환하지 않는다. | https://eur-lex.europa.eu/eli/reg/2022/1379/oj/eng |
| European Commission, 2022, Implementing Regulation (EU) 2022/1362, Official Journal | 규정 적용 대상 중량급 트레일러가 차량 에너지 소비 및 무배출차 주행거리에 미치는 영향을 별도로 다룬다. O3/O4의 해당 범위와 제외조건에 유의. | 트레일러 형상·구름저항·연결관계·화물 질량을 분리한다. 특정 경로의 연비를 이 규정 하나로 확정하지 않는다. | https://eur-lex.europa.eu/eli/reg_impl/2022/1362/oj/eng |
| European Commission, 도로안전 공식 안내, 발행연도 not found | 화물 고정 및 비정상 하중에 관한 안전 안내. | 중량 합계 이외의 하중 배치와 고정 조건도 매 정차 때 확인한다. 국가/차량별 법정 수치는 적용 시점별 확인. | https://road-safety.transport.ec.europa.eu/eu-road-safety-policy/priorities/safe-vehicles/cargo-securing-and-abnormal-loads_en |

조사 범위에서 VDA/VDI, ASTM, SEMI 등의 문서 중 전기 트럭 경로와 SOC 의존 충전 및 공유 포트 큐를 하나의 검증 가능한 배차 계약으로 규정한 전문: not found. 무관한 규격을 나열하여 근거 수를 늘리지 않았다. 공개 표준 서지는 표준 전문을 읽었다는 뜻이 아니며, 적합성 인증이나 개별 차량 지원 여부도 별도 증거가 필요하다.

### 1.2 현장 실무 지침이 요구하는 데이터

미국 DOE Federal Energy Management Program의 Smart Charge Management Implementation for Federal Fleets(발행연도 not found)는 차량 운행 일정, 체류 시간, 충전설비, 전기 공급 및 운영 이해관계자 정보를 결합하는 접근을 제시한다. 관리 충전에서는 출발 필요 시각과 SOC 등 우선순위를 활용할 수 있다. 이는 정부 차량의 구현 지침이지, 모든 자동차 부품 운송사에 강제되는 법규가 아니다. 출처: https://www.energy.gov/cmei/femp/smart-charge-management-implementation-federal-fleets .

동 프로그램의 Best Practices for Measuring and Reporting Electricity Use for Federal Fleet Electric Vehicles(발행연도 not found)는 충전 세션의 위치, 시각, 에너지, 가능하면 SOC 등 텔레매틱스 측정과 충전기 자료를 이용하는 방식 및 데이터가 부족한 경우의 추정을 설명한다. 측정값과 주행거리 환산 추정값을 같은 정확도의 센서값으로 취급하지 않는다. 출처: https://www.energy.gov/cmei/femp/best-practices-measuring-and-reporting-electricity-use-federal-fleet-electric-vehicles .

DOE Alternative Fuels Data Center의 전기차 fleet 안내는 차량·EVSE 호환성, 운행 요구, 인프라, 네트워크 충전관리 등을 고려하도록 안내한다. 출처: https://afdc.energy.gov/vehicles/electric-fleets . 특정 차고지에 몇 기가 필요한지, 어느 전력으로 몇 분 충전해야 하는지의 보편적인 답은 not found.

## 2. 현장 장비/관제 데이터의 소유권과 정보 품질

### 2.1 무엇을 어디서 읽는가

다음은 실무 시스템과 TAKT 객체 사이의 제안 매핑이며 외부 API의 원문 스키마가 아니다.

| 소유 객체 | 제안 필드(단위 및 의미) | 원천과 확인할 함정 |
|---|---|---|
| Tractor / Vehicle | tractor_id, VIN/가명키, class, curb_kg, GVWR/GCWR_kg, axle_limit_kg, towing/connector_type, pack_id, position, availability, driver_id | 차량 사양 및 차상 계측. 배터리와 구동 에너지는 현재 트랙터의 것이다. 차량 모델/축 조합별 사양: https://www.freightliner.com/trucks/ecascadia/specifications/ |
| Pack/BMS | nominal_kWh, usable_kWh, SOC_raw_pct, SOC_display_pct, SOC_usable, SOH, pack_temp_C, battery_voltage_V, max_accept_kW, limit_reason, measured_at | SOC의 분모·버퍼·센서 정의 확인. 일부 차종의 실제 remaining energy/SOH/온도 자료는 없거나 정의가 다를 수 있다. https://developers.geotab.com/myGeotab/guides/electricVehicles/ ; https://support.geotab.com/help/mygeotab/energy-and-sustainability/energy/electric-vehicle-data-diagnostics-and-api-tools |
| Trailer | trailer_id, tare_kg, axle_positions, load_positions, dimensions, aero_configuration, tire_class, reefer_energy_source, attached_tractor_id | 트레일러가 경로별 에너지에 미치는 영향을 구동 팩과 독립 관리. EU 인증 규정에 트레일러 영향이 별도 취급됨: https://eur-lex.europa.eu/eli/reg_impl/2022/1362/oj/eng |
| Freight / Stop | freight_id, kg, m3, loading_position, precedence, appointment, actual_loading/unloading, dock_id, service_s | 운송 주문/도크·차량 기록. 차량 이동만 관측해서 실제 화물의 인수·인도 성공을 추론하지 않는다. 안전 지침: https://road-safety.transport.ec.europa.eu/eu-road-safety-policy/priorities/safe-vehicles/cargo-securing-and-abnormal-loads_en |
| Port / Power group | station_id, EVSE_id, connector_id, physical_bay_id, accessible_vehicle_geometry, connector_type, max_V/A/kW, power_group_id, module_count, module_state, power_allocation, status | 접속구 수와 동시에 공급 가능한 전력이 다르다. 실제 모듈 배분 예시: https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management |
| Depot / EMS | site_id, meter_boundary, service_limit_kW, dynamic_site_limit_kW(t), background_kW(t), tariff, outage/derating intervals | 변압기·사이트·공용 캐비닛의 전력을 중복 집계하지 않는다. 전력 공급 및 fleet 관리 지침: https://www.energy.gov/cmei/femp/smart-charge-management-implementation-federal-fleets |
| Session | actual_gate_arrival, queue_entry, plug_start, transaction_start, first_positive_power, power_samples, last_positive_power, transaction_end, unplug, bay_release, departure, energy_meter_AC/DC, SOC_begin/end, fault_code | OCPP 거래 종료가 실제 주차면 해방과 동시인지 확인. 충전하지 않으나 충전 구역에 정차한 차도 표시하는 현장 도구: https://support.geotab.com/help/mygeotab/reports/sustainability-reports/ev-charge-monitoring |
| Plan / Dispatch | plan_version, next_required_trip_id, predicted_arrival_p50/p90, actual_arrival, latest_departure, target_energy_kWh, reservation_id, assigned_port/group, risk_budget | 예측 도착과 실측 도착을 분리. 도착 SOC 및 출발계획 비교, 적응적 우선순위를 지원하는 상용 솔루션 사례: https://assets.ctfassets.net/17si5cpawjzf/3y4u0UGYIyzTq78lEsX0v0/d1448b0f195dc17dac9c6d50464a762e/DepotFinity_Product_Data_Sheet_V5.1.pdf |

모든 상태에는 관측 시각과 수신 시각, 출처, 실제/추정 플래그, 단위, 값의 유효기간, 변환 버전을 붙인다(설계 권고). 예: OCPP 미수신을 SOC 0으로 채우지 않고, 예약이 있다고 차량이 실제 접속한 것으로 처리하지 않는다. 타임존은 명시하고 내부 시각축은 일관되게 유지한다. 원천의 차이는 DOE 계측 지침 및 OCPP 프로토콜의 분업과 부합한다. https://www.energy.gov/cmei/femp/best-practices-measuring-and-reporting-electricity-use-federal-fleet-electric-vehicles ; https://openchargealliance.org/protocols/open-charge-point-protocol/ .

### 2.2 Geotab 사례: 충전 완료 예상 표시와 실제 타당성 판정의 차이

Geotab의 EV Data Diagnostics/API Tools 및 개발자 문서(공개 문서, 발행연도 not found)는 차량별 사용 가능한 SOC·충전 상태·전력·최신 시각 등의 자료를 다룬다. 일반적인 usable SOC 보고는 주행·충전 중 1 percentage point 변화와 관련된 갱신 규칙을 설명하며, 일부 차종의 잔존 에너지 신호는 사용 가능 에너지인지 총 에너지인지 확인해야 한다. API의 추정 플래그를 활용하고 실제 구현 지원 여부를 VIN/차종별 검증할 것을 권고한다. 출처: https://support.geotab.com/help/mygeotab/energy-and-sustainability/energy/electric-vehicle-data-diagnostics-and-api-tools ; https://developers.geotab.com/myGeotab/guides/electricVehicles/ .

특히 EV Charge Monitoring 보고서의 충전 완료 예측은 현재 충전 전력이 계속된다고 가정해 90%까지의 시간을 표시하고, 충전관리시스템이 출력을 변경하면 예측이 달라질 수 있음을 설명한다. 충전 구역에 멈춰 있지만 실제 충전 중이 아닌 차량 및 충전을 마친 차량을 이동시켜 자리를 해방하는 운영에도 활용된다. 출처: https://support.geotab.com/help/mygeotab/reports/sustainability-reports/ev-charge-monitoring .

**격차:** 현장 대시보드의 단순 현재 속도 ETA는 감시 화면에서 유용할 수 있지만, 그 ETA가 예약과 경로의 hard feasibility를 인증한다고 해석해서는 안 된다. TAKT에서는 current_power_eta와 curve_and_queue_eta를 별도 필드로 두고 차이를 계측한다. Geotab 문서의 현재 전력 가정은 이 구분의 직접 근거이지 Geotab의 전체 제품에 비선형 제어가 없다는 증거는 아니다.

### 2.3 Siemens 사례: 배차·출발요구와 충전관리의 접점

Siemens, DepotFinity Product Data Sheet V5.1(2026-03, 제품 데이터시트)은 기능 레벨에 따라 OCPP 1.6 통신, 사이트 전력 제한, 원격 리셋, 부하 이동, 정전 후 재시작, VDV 463 연계 충전요구/정보, VDV 261 관련 사전 열관리, 운행/차고지 블록 일정 CSV 또는 API 연계, 가장 이른 출발을 고려한 적응적 우선순위, 그룹 최대전력 및 요금, 접속 시 실제 SOC와 계획 SOC 비교 및 알림 등을 소개한다. 차량 운행 계획을 충전과 통합하는 구체적인 벤더 구현 방향이 확인된다. 출처: https://assets.ctfassets.net/17si5cpawjzf/3y4u0UGYIyzTq78lEsX0v0/d1448b0f195dc17dac9c6d50464a762e/DepotFinity_Product_Data_Sheet_V5.1.pdf .

이 기능들은 제품/라이선스/통합 환경별 지원을 전제로 한다. VDV 인터페이스의 원래 적용 환경 및 특정 트럭의 지원 여부를 검토하지 않고 모든 트럭에 적용 가능한 의무규격으로 간주하지 않는다. Siemens의 내부 충전곡선 추정 알고리즘과 동일 조건에서의 실제 개선량: not found.

권고: 배차 엔진이 차고지에 전달할 최소 계약은 vehicle_id, connector, ETA 분포/최근 실측, arrival_energy, target_energy, latest_departure, service constraints이다. 충전 엔진이 반환할 것은 feasible/conditional/infeasible, assigned port, 예상 시작/완료/분리 시각, 배정 전력 시간열, 부족 에너지, 실패 원인이다. 실제 접속 SOC가 다르거나 고장이 생기면 계획 계약을 갱신한다. 이는 위 상용 제품 사례와 DOE 지침으로부터 도출한 TAKT 설계이며 벤더 API를 그대로 복제한 것은 아니다. https://www.energy.gov/cmei/femp/smart-charge-management-implementation-federal-fleets .

## 3. 차량 구매 사양으로 확인하는 가용 SOC와 비선형 충전

### 3.1 Mercedes-Benz eActros 600: 피크와 구간 평균의 차이

Mercedes-Benz Trucks, eActros 600 영국 제품 데이터시트(발행연도 not found; 현재 판매 사이트와 문서의 판은 분리)는 설치 배터리 용량 621 kWh, 신품 및 제조사 내부 정의 조건의 usable 600 kWh, LFP, CCS 최대 400 kW, 20–80% 약 60분(최적 조건 20°C, 500 A), MCS 최대 1,000 kW, 20–80% 약 30분(해당 문서의 내부 시뮬레이션 근거)을 제시한다. 차량 range는 4×2 트랙터, 40 t 결합중량, 20°C 및 사전 준비 조건 등이 붙은 제품 값이다. 출처: https://www.mercedes-benz-trucks.com/content/dam/brandhub/markets/gb/files/product-sheets/eActros-600-product-sheet.pdf.coredownload.pdf .

해당 문서의 작성 당시 MCS 관련 설명을 현재 표준 발행 상태로 확대 해석하지 않는다. 제조사 현행 소개 페이지에는 다른 SOC 시작점과 시험 조건의 충전시간도 있으므로 10–80%와 20–80%의 수치를 서로 대체하지 않는다. https://www.mercedes-benz-trucks.com/gb/en/trucks/eactros.html . 제조사 지역 페이지별 모델/조건의 차이도 확인한다. https://www.hasmer.mercedes-benz-trucks.com/kr/ko/trucks/eactros.html .

다음은 제품 수치를 이용한 **조건부 재계산**이다. SOC가 가용 저장 에너지에 선형이고 600 kWh가 해당 SOC의 분모인 경우에만 성립한다. 충전기 입력 AC와 팩 저장 에너지는 동일하다고 가정하지 않는다.

$$
\Delta E = B_{\rm usable}(s_b-s_a)=600(0.8-0.2)=360\ {\rm kWh}
$$

$$
\bar P_{\rm stored}=\Delta E/\Delta t,\qquad
t_{\rm peak}=\Delta E/P_{\rm peak}
$$

| 방식 | 문서 구간/시간 | 계산된 저장 에너지 구간 평균 | 피크 일정 모델의 시간 | 차이 |
|---|---:|---:|---:|---:|
| CCS | 20–80%, 약 60 min, 최대 400 kW | 360 kW | 54 min | 약 6 min 과소 |
| MCS | 20–80%, 약 30 min(내부 모사), 최대 1,000 kW | 720 kW | 21.6 min | 약 8.4 min 과소 |

입력 근거: 위 eActros 제품 데이터시트 URL. 이 계산은 제조사 문서의 근사시간과 가정된 SOC 에너지 분모의 산술적 비교이지 실측 충전곡선 추정이 아니다. 621–600=21 kWh, 총 설치량 대비 약 3.38%라는 차이 또한 해당 제품 문서의 두 수치에 대한 재계산이다. 두 값의 차이가 모든 온도·SOH에서 고정되거나 그 전부가 배차 reserve라는 뜻은 아니다.

같은 60% SOC 구간에서 하나의 평균 전력만 맞춰도 저SOC·고SOC·충전 시작온도·전류 제한·부분 충전의 개별 시간은 여전히 식별 불가능하다. eActros 600의 실제 공개 SOC별 전력 knot 원자료, 저온 및 노화별 수용곡선: not found. 따라서 제품 요약만으로 80% 이후의 전력을 임의로 정하지 않는다.

### 3.2 Freightliner eCascadia: 전류와 차량 구성의 영향

Daimler Truck North America/Freightliner, eCascadia 공식 사양 페이지(발행연도 not found)와 2023 Spec Sheet. 공식 사양에는 사용 가능 291/438 kWh 구성 및 180/270 kW 충전 구성 등이 나타난다. 단일/탠덤 구동축 등 구성에 따라 GCW 및 적용 사양이 달라진다. 출처: https://www.freightliner.com/trucks/ecascadia/specifications/ .

2023 데이터시트의 0–80% 충전시간 표는 291 kWh에서 200 A 약 200분, 400 A 약 90분, 600 A N/A; 438 kWh에서 200 A 약 300분, 400 A 약 150분, 600 A 약 90분을 제시한다. 문서의 충전 구성과 전류 조건에 한정되며 현행 사이트의 특정 구매 구성과 무조건 동일하지 않다. 출처: https://dtnacontent-dtna.prd.freightliner.com/content/dam/enterprise/documents/eCascadia%20Spec%20Sheet_2023.pdf .

| 2023 표, 0–80% | 200 A | 400 A | 600 A | 0.8B 가정의 에너지 |
|---|---:|---:|---:|---:|
| 291 kWh | 약 200 min | 약 90 min | not applicable | 232.8 kWh |
| 438 kWh | 약 300 min | 약 150 min | 약 90 min | 350.4 kWh |
| 438 kWh 조건부 평균 저장전력(재계산) | 70.08 kW | 140.16 kW | 233.6 kW | 위 에너지/시간 |

근거: 2023 제품 데이터시트 URL 상동. 표의 근사 시간으로부터 계산한 값이다. 전압·전류·효율·SOC의 순간 변화를 복원한 것이 아니다. 600 A 조건을 모든 포트 또는 단일 커넥터에서 사용 가능하다고 가정하지 않고 차량/커넥터의 실제 복수 접속 지원과 설비 구성을 확인한다. 복수 접속이 필요한 모델은 물리 자원도 그 수만큼 예약해야 한다. 충전 케이블 냉각, 커넥터별 전류, 팩 수용전력, 사이트 제약을 동시에 확인한다. 이러한 경계 구분은 DC 충전설비와 통신 표준의 범위에도 부합한다. https://webstore.iec.ch/en/publication/32973 ; https://www.iso.org/standard/77845.html .

## 4. 현장 사양을 계산 모델로 바꾸는 방법

이 절은 이전 일반 보고서의 경로 최적화 논문을 다시 설명하는 것이 아니라 실제 제품 데이터의 경계·전력분배 기능을 계산 가능한 계약으로 번역한 제안이다. 수식은 보존법칙과 정의 또는 그 유도이며, 제조사에서 아래 TAKT 수식 자체를 규정했다는 의미는 아니다.

### 4.1 운행에 필요한 최소 에너지: 정차마다 적재 및 트랙터를 다시 읽는다

현재 트랙터 v의 가용 에너지 E_v[kWh]와 SOC 좌표 s_v를 정의한다. B_v는 해당 온도·SOH 조건에서 보정된 usable capacity[kWh]이다. SOC가 에너지 선형일 때만 E_v=B_v s_v를 쓴다. 그 외에는 제조사/실측 보정 E_v=F_v(s_v,T,SOH)를 사용한다. 원시 SOC의 단위가 %이면 100으로 나눈다. 온도 또는 SOH 때문에 접근 가능량이 달라지면 저장 에너지 보존과 접근 가능 영역을 분리하며, 용량 변화만으로 에너지를 생성하거나 삭제하지 않는다. 제품 분모의 근거: https://www.mercedes-benz-trucks.com/content/dam/brandhub/markets/gb/files/product-sheets/eActros-600-product-sheet.pdf.coredownload.pdf ; 텔레매틱스 신호 정의: https://developers.geotab.com/myGeotab/guides/electricVehicles/ .

정차 i에서 인도 화물 D_i, 인수 화물 P_i, 작업 전후 화물 집합 L_i^-, L_i^+를 분리한다.

$$
L_i^+=(L_i^-\setminus D_i)\cup P_i,\quad
m_i=m_{\rm tractor}+m_{{\rm trailer},i}+\sum_{\ell\in L_i^+}m_\ell+m_{\rm other}
$$

모든 질량 kg. 공차에 포함된 운전자·부품을 다시 합산하지 않는다. 현재 트레일러 연결관계, 화물의 실제 적재 위치, 인수/인도 선행관계 및 각 작업 중간 상태를 검증한다. 정적 두 지지점의 단순 모델에서는 지지점 간격 l[m], 지지점 A 기준 각 질량 중심 x_j[m], g[m/s²]일 때 R_B=gΣm_j x_j/l[N], R_A=gΣm_j−R_B[N]이다. 실제 차량의 킹핀 전달력·다축 구조·동하중·축 제한은 별도 입력이 필요하다. 지역의 안전 규정과 인증 모델 방향: https://road-safety.transport.ec.europa.eu/eu-road-safety-policy/priorities/safe-vehicles/cargo-securing-and-abnormal-loads_en ; https://eur-lex.europa.eu/eli/reg_impl/2022/1362/oj/eng .

구간 i의 에너지 보존을 다음과 같이 설정한다.

$$
E_{i+1}^{-}=E_i^+-Q_i,\qquad
Q_i=\frac1{3600}\int_{t_i}^{t_{i+1}}
(P_{\rm traction}+P_{\rm aux}+P_{\rm reefer,tractor}-P_{\rm regen})\,dt
$$

t: s; P: kW; Q_i: kWh. traction은 양의 배터리측 견인 전력, regen은 실제 팩으로 들어간 회생 전력, aux는 실제 배터리 공급 보조부하이다. 냉장 트레일러 자체 에너지는 별도 원장으로 추적한다. 회생 전력은 팩의 SOC·온도·전력 한계에 의해 제한되고, 그 초과분을 저장량으로 계산하지 않는다(보존 모델 설계). 거리 0인 도크 대기·충전 대기에는 kWh/km 대신 kW·h 경계를 사용한다.

차량 데이터가 충분하면 다음의 단순 물리항을 사용해 구간 모델을 보정한다.

$$
P_{\rm wheel}=\frac{v}{1000}\left[
m_{\rm eff}a+mg(C_{\rm rr}\cos\theta+\sin\theta)
+\tfrac12\rho(C_dA)_{\rm combo}v_{\rm rel}|v_{\rm rel}|
\right]
$$

v: m/s; a: m/s²; m_eff: 회전 관성 포함 등가 질량 kg; θ: 경사 rad; C_rr: 무차원 구름저항; ρ: kg/m³; C_dA: 현재 결합 형상의 항력면적 m²; P_wheel: kW. 모터·인버터 등 변환 효율과 출력 한도를 거쳐 배터리 에너지에 연결한다. 지역 운송의 실제 소비 관측과 트레일러 에너지 영향의 규제상 분리 근거: https://www.theicct.org.cn/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf ; https://eur-lex.europa.eu/eli/reg_impl/2022/1362/oj/eng . 계수의 차종별 독립 측정치: not found.

연구 라이브러리에는 동일 경로·속도·기후·초기 SOC 조건에서 bobtail, 빈 트레일러, 부분 적재, 최대 허용 적재의 E_trip을 비교하는 대조 케이스를 보관한다. 제안 기여도는 다음처럼 순서를 고정한다.

$$
\Delta E_R=F(T,R,0)-F(T,0,0),\qquad
\Delta E_L=F(T,R,L)-F(T,R,0)
$$

T,R,L: 트랙터·트레일러·화물; F: 동일 조건의 구간 에너지[kWh]. 항력 및 제어 상호작용 때문에 물리적으로 완전히 독립인 세 부품의 실측 분해라는 뜻은 아니다. 동일 트랙터·트레일러·부품화물과 기후, 세그먼트 및 SOC를 연결한 공개 쌍시험: not found. 규제의 트레일러 영향에 대한 분리와 중국 부품 물류 실사례가 이 시험 제안의 직접 동기이다. https://eur-lex.europa.eu/eli/reg_impl/2022/1362/oj/eng ; https://www.theicct.org.cn/wp-content/uploads/2026/02/ID-455-%E2%80%93-Yangtze-freight_working-paper_final.pdf .

### 4.2 예비량: 완충 목표와 구간 내 hard reserve를 구분

E_res,v: 운영상 예비 저장 에너지[kWh]. 경로 r의 임의 시각 u까지의 누적 net consumption Q_r(u)[kWh]를 계산하고, 출발시 E_dep에 대해 다음을 검사한다.

$$
M_r=\min_{u\in r}\{E_{\rm dep}-Q_r(u)-E_{\rm res,v}(u)\}\ge0
$$

충전 이벤트 이전 경로에 대해 최대 누적 소비량을 고려한 출발 목표는 다음과 같다.

$$
E_{\rm target}=\max_{u\in r}[Q_r(u)+E_{\rm res,v}(u)]
$$

실제 목표는 도착 후 다음 작업의 필요량, 충전 가능한 대안 위치, 운전자·시간창과 함께 설정하고 B_v를 넘으면 해당 계획을 거절한다. 불확실성이 있으면 온도·하중·ETA 등의 공동 분포에서 경로 단위 예측오차의 상한을 설정할 수 있다. 독립적인 구간 P95를 단순 합산하여 전체 경로 P95라고 부르지 않는다. 충전 완료 목표와 BMS 하한/운영 예비량을 혼동하지 않는다. 특정 차량 SOC reserve와 위험확률의 보편 표준 수치: not found. 출발 요구 및 SOC를 반영하는 실무 지침: https://www.energy.gov/cmei/femp/smart-charge-management-implementation-federal-fleets ; https://assets.ctfassets.net/17si5cpawjzf/3y4u0UGYIyzTq78lEsX0v0/d1448b0f195dc17dac9c6d50464a762e/DepotFinity_Product_Data_Sheet_V5.1.pdf .

### 4.3 SOC 의존 수용전력과 시간 적분

차량의 수용전력 A_v(s,T,SOH,h)[kW], 커넥터 한계 P_port,c[kW], 전압 V_v[V], 전류 한계 I_c[A], 공용 모듈 할당 P_alloc,vc[kW], 상태 U_c(t)∈{0,1}를 둔다. h는 예열·직전 운행 등의 필요한 이력 상태이다. x_vc(t)∈{0,1}는 실제 접속/점유이다.

$$
0\le P_{{\rm DC},vc}\le x_{vc}U_c(t)\min\{A_v(s,T,SOH,h),P_{{\rm port},c},V_v I_c/1000,P_{{\rm alloc},vc}\}
$$

$$
P_{\rm stored}=\eta_b P_{\rm DC}-P_{\rm aux,ch,batt},
\qquad dE/dt=P_{\rm stored}/3600
$$

η_b: DC 커넥터에서 팩 저장까지의 정의된 무차원 효율; P_aux,ch,batt: 그 효율 정의에 아직 반영되지 않은 충전 중 배터리 공급 보조부하[kW]. 효율과 보조부하를 이중 차감하지 않는다. DC 미터와 팩 에너지 차이도 원인 확인 없이 모두 손실로 단정하지 않는다. 장비 전류와 전압·통신 범위: https://webstore.iec.ch/en/publication/32973 ; https://www.iso.org/standard/77845.html ; 실제 차량별 수치 차이: https://dtnacontent-dtna.prd.freightliner.com/content/dam/enterprise/documents/eCascadia%20Spec%20Sheet_2023.pdf .

할당 및 온도 등의 조건이 고정되고 P_stored(s)>0인 구간의 충전시간은 다음과 같다. 단위 h.

$$
t_{\rm charge}=\int_{E_a}^{E_b}\frac{dE}{P_{\rm stored}(E)}=\int_{s_a}^{s_b}\frac{B_v\,ds}{P_{\rm stored}(s)}
$$

두 번째 등식은 E=B_v s이고 B_v 고정일 때에만 성립한다. 구간별 선형 수용곡선의 경우 P(s)=a+bs(단위 kW, s 무차원)이고 다른 제약을 이미 적용했으면 다음의 닫힌형 계산이 가능하다.

$$
\Delta t_k=
\begin{cases}
B_v(s_{k+1}-s_k)/a,&b=0,\ a>0,\\
(B_v/b)\ln\frac{a+b s_{k+1}}{a+b s_k},&b\ne0,\ P(s)>0 .
\end{cases}
$$

이 식은 적분의 수학적 유도이다. 어떤 OEM도 이 선형 형태를 보편적인 전지 특성으로 규정한 것이 아니다. OEM 실험값에서 직접 보간하고 외삽 금지 영역을 명시한다. 출력이 SOC 이외의 시각/온도/공유 전력에 따라 달라지거나 고장으로 0이 되는 경우 단일 SOC 적분을 전체 세션에 적용하지 않고 시간 순서대로 사건을 재생한다. 배차 틱이 30초라면 1틱 전력 공급 P[kW]는 P/120 kWh이다. 단, 곡선 knot·도착·고장·복구·목표 도달·접속 해제 이벤트가 틱 내부에서 발생하면 그 시각에서 서브스텝을 나눈다(제안). 동기: 차량별 충전 성능 시험 https://www.iso.org/standard/84172.html ; 제품 조건별 차이 https://www.mercedes-benz-trucks.com/content/dam/brandhub/markets/gb/files/product-sheets/eActros-600-product-sheet.pdf.coredownload.pdf ; 동적 전력 재배분 https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management .

## 5. 충전소의 공유 전력 및 대기열: 벤더의 실제 구조

### 5.1 Kempower 전력모듈과 동적 배분

Kempower, Power Unit Owner's Manual NAM 및 Satellite Owner's Manual NAM, Charging power management(온라인 매뉴얼, 발행연도 not found)는 공유 모듈에서 여러 충전 위치로 전력을 배분하며 세션 중에 차량의 전력 요구 변화에 따라 재배분하는 예시를 제공한다. 매뉴얼에는 4×50 kW, 총 200 kW의 모듈을 여러 충전 포인트가 공유하는 사례가 있고, 모듈의 2×25 kW 채널과 차량 전압/구성에 따른 할당 단위의 차이가 나타난다. 예시상 400 V에서 25–200 kW, 800 V 적응형 구성에서 50–200 kW 등의 조건부 범위이다. 이 수치는 특정 문서에 나타난 구성 사례이지 모든 Kempower 설치의 사양이 아니다. 출처: https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management ; https://tip.kempower.com/r/doc/satellite-owner-s-manual-nam/charging-power-management .

제조사 Power Unit 제품 페이지는 특정 병렬 구성에서 최대 1,200 kW, 최대 12개 충전 포인트 및 25 kW 배정 단위 등의 기능을 안내한다. 페이지의 제조사 가용성 주장은 조사한 공개 페이지에서 fleet-specific 사건 분포·측정 분모와 연결되지 않으므로 사설 차고지 고장 확률로 채택하지 않는다. 출처: https://kempower.com/solution/kempower-power-unit/ .

이 구조에서 충전 위치가 4개라는 사실이 차량마다 200 kW, 합계 800 kW를 공급할 수 있다는 의미가 아니다. 동등 배분 또는 우선순위 배분 사례가 매뉴얼에 나타나며, 어느 정책이 우리 제조업 허브에서 OTIF/비용에 최적인지는 not found.

### 5.2 실행 자원 제약

제안 변수: x_vc(t) 접속 점유; b_vp(t) 물리 주차면 p 점유; n_vg(t) 전력 그룹 g의 할당 채널 수; N_g(t) 가용 채널 수; q_g[kW/channel]는 해당 장비에 맞는 채널 전력. q_g=25 kW는 위 특정 사례의 단순화에만 사용한다.

$$
\sum_v x_{vc}(t)\le1,\quad
\sum_v b_{vp}(t)\le1,\quad
\sum_v n_{vg}(t)\le N_g(t)
$$

$$
P_{{\rm alloc},vg}(t)\le q_g n_{vg}(t),\qquad
\sum_{v,c\in g}P_{{\rm DC},vc}(t)\le G_g(t)
$$

G_g는 공용 캐비닛 또는 그룹의 실제 DC 전력 상한[kW]. 모듈이 고장나면 N_g와 G_g를 감소시킨다. 실제 전압별 채널 결합·매트릭스 연결 제한은 제품 구성에 맞는 호환성 집합으로 추가한다. 두 커넥터를 이용하는 차량을 모델링할 경우 두 점유의 합과 차량 합산 수용전력까지 검사한다.

사이트 전력은 다른 경계이다. η_EVSE는 AC에서 DC까지의 효율, P_bg는 공장/건물 기타 부하, P_EVSE,aux는 그 효율에 포함하지 않은 충전설비 보조부하로 정의한다.

$$
P_{\rm site,AC}(t)=P_{\rm bg}(t)+P_{\rm EVSE,aux}(t)
+\sum_{v,c}P_{{\rm DC},vc}(t)/\eta_{{\rm EVSE},c}(t)
\le P_{\rm grid,available}(t)
$$

모든 P: kW. DC 모듈 한도와 AC 사이트 한도를 같은 값으로 두지 않는다. meter의 범위가 사이트 전체인 경우 차량별 에너지 계측과 합산할 때 경계를 분리한다. 출처 방향: https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management ; https://www.energy.gov/cmei/femp/smart-charge-management-implementation-federal-fleets ; https://www.energy.gov/cmei/femp/best-practices-measuring-and-reporting-electricity-use-federal-fleet-electric-vehicles .

### 5.3 예약 시각과 실제 포트 점유를 구분

차고지 도착 A, 충전 요청 Q, 물리 접속 시작 B, 처음 양의 전력 공급 S, 마지막 양의 전력 구간 종료 F, 분리 완료 U, 주차면 해방 R, 출차 D. 시각은 초 또는 h 중 하나로 통일한다. 세션 연결상태, 포트 출력상태, 주차면 점유상태는 서로 독립이다. 차량이 실제 도착한 뒤에만 해당 세션의 접속이 가능하며, 작업·준비 시간이 필요한 경우 Q≥A, B≥Q, R≥U, D≥R(출차를 해당 주차면에서 끝낸다고 가정)이다. 장애가 있을 때 S와 F 사이에 전력이 0인 구간도 생길 수 있다.

| 제안 지표 | 정의 | 단위/분모 |
|---|---|---|
| depot dwell | D−A | min 또는 h/차고지 방문 |
| queue | B−Q | min/충전 요청; 기간 말 대기 중이면 censor |
| plug occupation | U−B | min/물리 접속 |
| bay occupation | R−주차면 진입 시각 | min/주차면 점유 |
| energized time | ∫1[P_DC(t)>0]dt | h/session; 통신 오류는 미관측 별도 |
| power interruption while plugged | ∫1[x=1, P_DC=0, 충전 필요]dt | h/session; 의도적 정지와 장애 구분 |
| average DC power | DC 전달 kWh / energized hours 또는 plug hours | kW; 어떤 분모인지 이름에 포함 |

OCPP의 장치·거래 경계, Geotab 충전 모니터링 기능 및 DOE 계측 지침이 동기이다. https://openchargealliance.org/protocols/open-charge-point-protocol/ ; https://support.geotab.com/help/mygeotab/reports/sustainability-reports/ev-charge-monitoring ; https://www.energy.gov/cmei/femp/best-practices-measuring-and-reporting-electricity-use-federal-fleet-electric-vehicles . 표의 운영 지표 이름/계산 규약은 TAKT 제안이며 OCPP가 물리 주차면을 모두 측정한다는 의미가 아니다.

### 5.4 배차 우선순위와 실행 중 재판정

다음 작업의 가장 늦은 출차 시각 d_v^max와 예상 충전·분리 완료 \hat r_v를 정의해 slack L_v=d_v^max−\hat r_v를 계산한다(h). 단순한 dispatch baseline은 접수순서(FCFS), 비교 후보는 작은 slack 우선, 출차 계약 및 에너지 부족량에 따른 우선순위, 도크와 전력 자원 공동 예약이다. 계획 생성에서 P(t)와 \hat r_v가 다른 차량에도 영향을 주므로 한 차량의 예약 확정 후 타 차량 완료시각을 재계산한다. 충분한 reserve를 만족하는 부분충전이 가능한지 판정할 수 있으나, 모든 정책에서 80%가 최적이거나 FCFS보다 이득이라는 결론은 내리지 않는다.

실무 근거: Kempower의 배분방식/재배분 https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management ; Siemens의 출차 기준 적응적 우선순위 https://assets.ctfassets.net/17si5cpawjzf/3y4u0UGYIyzTq78lEsX0v0/d1448b0f195dc17dac9c6d50464a762e/DepotFinity_Product_Data_Sheet_V5.1.pdf ; DOE 운영 지침 https://www.energy.gov/cmei/femp/smart-charge-management-implementation-federal-fleets .

재판정 트리거(제안): ① 하역·인수·트레일러 교체 ② 차량 ETA 변경 ③ 도착 실측 SOC 수신 ④ 충전 시작/목표 SOC 도달/전류 저감 ⑤ 포트·전력모듈 장애 및 복구 ⑥ 예정 도크/출차 변경 ⑦ 운전자 상태 변경. 출차 허가 직전에 다음 안전 도착점까지의 reserve, 실제 에너지, 물리 적재, 도크/시간창, 충전예약 일관성을 독립 검사한다. 계획상 필요량이 모자란 경우 출발을 강제하지 않고 재배차/지연/미운행을 사건으로 기록한다.

## 6. 실제 상용차의 운행·충전 관측과 수치 이전의 한계

아래 자료는 모두 일반 연구편의 독일 eActros 19대나 ANL의 충전시험과 다른 현장 자료를 우선 선별했다. 차량 클래스·질량·온도·관측 단위·충전 장소를 혼합해 공통 확률분포로 만들지 않는다.

### 6.1 유럽: 실제 중량급 트랙터-트레일러의 전력소비와 차고지 세션

Pierre-Louis Ragon (2025-08), Real-world use cases for zero-emission heavy tractor-trailers for goods transport in the EU, International Council on Clean Transportation (ICCT), ECTA 협력 연구보고서. 원문: https://www.theicct.org.cn/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf . 발표 페이지: https://theicct.org/publication/rw-use-cases-for-zet-heavy-tractor-trailers-for-goods-transport-in-the-eu-aug25/ .

보고서는 91대의 유럽 전기 4×2 트랙터-트레일러 운영 사례를 다룬다. 중량 및 자료 범위는 사례별 다르며, 에너지 소비 자료는 전체 91대의 동일한 raw daily panel이 아니다. 사례 1은 30대의 일별 약 7개월 및 20대의 주별 약 2개월 자료, 사례 2는 1대의 일별 약 9개월, 사례 3은 1대의 월별 약 14개월 및 일별 약 1개월 등으로 나뉜다. 사례별 결합중량 조건은 사례 1 약 30–44 t, 사례 2 40 t, 사례 3 42 t 수준이다. 원문 상동.

| 원문 사례 | 보고 평균 에너지 | 환산 | 자료의 사용 한계 |
|---|---:|---:|---|
| EU 사례 1 | 116 kWh/100 km | 1.16 kWh/km | 운행 조건/기간 혼합 |
| EU 사례 2 | 110 kWh/100 km | 1.10 kWh/km | 1대의 관측으로 모집단 전이 불가 |
| EU 사례 3 | 107 kWh/100 km | 1.07 kWh/km | 한 차량의 월별/일별 혼합 |
| 원문 사례별 낮은 관측값 및 사례별 최대 예 | 최소값들은 약 92–97 kWh/100 km 범위; 사례 1 최대 약 150, 사례 3 최대 약 115 kWh/100 km | 0.92–0.97, 1.50, 1.15 kWh/km | 극값 및 서로 다른 표본/집계 단위. 차량일 공통 백분위가 아님 |

근거는 ICCT 보고서 본문 및 Fig. 6, URL 상동. 발표 페이지의 검색 색인 요약에서 단위가 kWh/km로 나타나는 불일치가 있어 본문 표/그림의 kWh/100 km를 채택했다. 독립 측정 경계의 차량별 AC→DC→팩 세부 자료는 not found. Fig. 6에 나타난 적합 분포를 원시 관측의 백분위나 온도/질량과 결합된 확률분포로 해석하지 않는다.

사례 1의 충전관리 소프트웨어는 1,200건 이상 충전 세션을 분석했고, AC/DC 혼합 평균 충전 전력이 약 43 kW로 보고된다. 시작 시각 분포는 약 80%가 10–17시, 약 50%가 12–15시, 약 9%가 20–08시이다. 원문 서술에 따르면 약 45%의 세션이 3시간 미만이고 약 24%는 8시간 이상이다. 그림의 텍스트 추출과 서술의 경계가 정확히 일치하는지 원시 자료와 이미지로 재확인하지 못했으므로 45% 항목은 원문 서술값으로만 보존한다. 세션 지속시간을 차량의 차고지 전체 체류시간이나 실제 양의 전력 공급시간으로 대체하지 않는다. Fig. 10의 별도 SOC 자료는 1,645건의 세션이며 58%가 50%를 넘는 SOC에서 시작하고 83%가 90–100%에서 종료, 평균 시작 50%, 종료 94%이다. 원문의 SOC는 usable 기준 설명이 붙으므로 다른 OEM의 raw SOC와 동일시하지 않는다. 보고서가 설명하는 제조사 용량 버퍼를 TAKT 운영 reserve로 일률 채택하지 않는다. 충전기의 전력 공급 효율은 사례에 걸쳐 평균 약 95%로 보고되나 팩 저장효율이 아니다. 세션별 동일 차량 연결 및 depot dwell P50/P95, 큐 대기 및 고장 로그 원자료: not found. 출처: 위 ICCT 보고서 URL.

**적용:** 유럽 판 초기 검증에는 4×2 중량급 사례별 이동 소비 분포와 낮 시간대 군집, 긴 충전 세션, 시작/종료 SOC 분포를 각각 prior로 둘 수 있다. 서로 다른 세션 집계를 무작위로 조인해 가상의 동일 차량 실측을 만들지 않는다. 충전기 포트별 순간 전력/접속점유·차고지 체류·기상·중량의 결합 시계열 없이는 full joint validation에 사용할 수 없다.

### 6.2 중국: 자동차 부품 운송 자체를 다룬 현장 사례

Pei, Wu, Liu (2025-12), Yangtze 지역의 화물차 전동화 실운송 사례 연구, ICCT Working Paper ID-455(2026-02 업로드 URL), 2025년 인터뷰 및 현장 방문 기반. 원문: https://www.theicct.org.cn/wp-content/uploads/2026/02/ID-455-%E2%80%93-Yangtze-freight_working-paper_final.pdf .

자동차 부품 운송 사례는 18 t급 단일차체 전기 트럭 8대, 정격 배터리 330 kWh, 공차 약 11.2 t(비교 디젤 약 9 t), 최대 적재량 약 6.8 t(디젤 9 t)이다. 산술적으로 (9−6.8)/9≈24.4% 적재량 감소이며, 해당 차량 비교에만 해당한다. 트랙터-트레일러가 아니라 단일차체 차량의 사례이므로 탈착형 트레일러 효과의 직접 근거는 아니다. 원문 URL 상동.

| 구간/정차 | 보고된 운행 및 충전 | TAKT에서 테스트할 상태 변화 |
|---|---|---|
| 차고지 출발 | 1일차 화물 5–6 t, 240 kW 차고지 충전기, 전날 밤 SOC 약 15→100% | 초기 충전 조건, 만재에 가까운 적재 상태, 가용 용량 미확인 |
| 1번째 운행 | 약 265 km, 약 3.5 h, 첫 도착 SOC 약 15% | 중간 도착 에너지와 시간창 |
| 첫 배달/충전 | 화물 약 40% 하역, 공용 240 kW 충전, 약 1.5 h에 15→90% | 하역으로 다음 구간 질량 변경. 충전은 공용 포트, 점유/큐 자료 없음 |
| 두 번째 운행 | 약 185 km, 약 3 h, 남은 화물 하역 | 부분 적재의 후속 소비 |
| 두 번째 목적지 | SOC 약 30→100%, 공용 60 kW 야간 충전 | 낮은 출력 장시간 세션 |
| 복귀 | 2일차 빈 차 약 450 km, 약 5.5 h, 중간 공용 240 kW 충전에서 약 15→100%, 약 1.5 h | 공차 이동·중간 충전·시간창. 복귀 내 개별 세그먼트 거리 not found |

출처: 위 ICCT working paper 자동차 부품 운송 사례. 전체 편도 450 km, 왕복 900 km로 묘사된다. 관측 및 인터뷰 기준 겨울 주행거리 약 30–40% 감소가 언급되지만 동일 온도·동일 중량·동일 배터리 상태로 통제한 성능시험이 아니다. 약 월 2–3회 왕복 및 연간 약 32,000 km, 비교 디젤보다 약 반나절 추가 소요가 소개되며, 목적지의 충전 인프라 개선을 가정한 운행시간 단축은 관측치와 구분한다. 원문 URL 상동.

SOC에서 실제 에너지를 계산하려면 정격과 가용량의 차이를 알아야 한다. 이 사례의 usable B 및 SOC 에너지 mapping: not found. 따라서 다음 값은 실측 소비로 승격하지 않고 **분모 불확실성이 있는 조건부 계산**만 제공한다. B를 kWh로 놓고 SOC가 에너지 비율이라고 가정하면:

$$
\begin{aligned}
Q_1&=0.85B,&c_1&=0.85B/265,\\
Q_2&=0.60B,&c_2&=0.60B/185,\\
\bar P_{\rm stored,stop1}&=0.75B/1.5=0.5B.
\end{aligned}
$$

Q: kWh; c: kWh/km; P: kW; t: h. B가 정격 330 kWh와 같다고 가정하는 예시에서는 c1≈1.0585, c2≈1.0703 kWh/km, 첫 정차 충전 저장전력 평균 약 165 kW이다. 이 가정은 제조사 usable 확인 전에는 채택하지 않는다. 특히 중량 감소에도 c2가 c1보다 작지 않은 이 예시만으로 화물질량 효과가 음수 또는 0이라고 주장할 수 없다. 속도/경사/날씨/정차/측정 분모가 통제되지 않았다. 입력 근거 URL 상동.

### 6.3 중국: 대규모 상용 전기차 데이터의 SOC와 충전 분포

Mao, Zhang, Rodriguez, Wang, Hao (2023), Real-world performance of battery electric heavy-duty vehicles in China, ICCT 연구보고서. https://theicct.org/wp-content/uploads/2023/04/HDV-BEVs-real-world_final2.pdf .

2021년 중국 18개 도시, 선택된 9개 모델의 11,993대 자료, 30초 전송 기반 집계가 보고된다. 실제 자료의 차군·도시별 표본 불균형 및 집계 조건에 유의한다. Fig. 6에서 이벤트 단위 평균 충전 C-rate는 대략 0.4C 수준으로 나타난다. 이는 순간 전력곡선이 아니다. Fig. 7의 충전 시작 SOC 비중은 30–40% 18%, 40–50% 19%, 50–60% 16%로 나타나며, 이 세 구간의 합은 53%이다. 서술상 다른 집계 표현과 차이가 있어 이를 임의로 보정하거나 '60% 이상'으로 단정하지 않는다. 종료 90–100% 약 78%가 그림에 나타난다. 낮에는 대체로 1시간 이하의 짧은 충전, 야간에는 3–4시간이 흔한 분포가 설명된다. 보고서의 기온 및 속도 분석에서 일평균 기온 0°C 미만/30°C 초과와 고속 조건 등을 구분하며, 특수 용도차의 높은 소비가 나타나는 사례도 있다. 이는 보편적 온도 보정계수가 아니다. 원문 URL 상동.

이벤트 평균 C-rate의 모델 정의(저장에너지 선형 가정)는

$$
\bar C_{\rm event}=(s_b-s_a)/t_{\rm charge} \quad [{\rm h}^{-1}],\qquad
\bar P_{\rm stored}=B_{\rm usable}\bar C_{\rm event}\quad[{\rm kW}].
$$

C-rate의 전류/전하 분모가 다른 자료라면 직접 변환하지 않는다. 0.4C라는 이벤트 평균이 SOC 90%에서도 일정하게 0.4C라는 뜻은 아니다. 원시 VIN별 충전 전압/전류 및 물리 접속구 점유·공용 차고지 큐를 포함한 다운로드: not found.

### 6.4 중국 건설 차량: 계절·반복 운행의 비교용 경계

Liu, Niu (2024-11), Zhengzhou 전기 건설 트럭 운행 분석, ICCT report ID-248. https://theicct.org/wp-content/uploads/2024/11/ID-248-%E2%80%93-Zhengzhou-trucks_final2-1.pdf .

15대 계절 관측에서 일일 이동거리는 일반적으로 약 95–170 km, 평균 143 km, 3–5회 왕복, 약 9시간 작업, 평균 약 148 kWh/100 km, 일평균 충전 약 2시간(보고된 약 1 h 30 min–2 h 20 min 범위), 하루 1회 충전 27%, 2회 73%가 보고된다. 시작 SOC 40% 미만 비중 약 54%, 종료 90–100% 약 70%이다. 겨울과 여름의 단위거리 에너지 차이는 차량별 +0.41–18.27%, 평균 약 +8.7%로 보고된다. 계절별 작업량/운행 패턴이 다르며 공용 충전 이용 사례이다. 충전기 방문 우회거리, 트레일러-화물 단위 동일조건 분리 및 실제 예약 대기 분포: not found. 출처: 위 ICCT 보고서.

이 연구를 지역 제조업 트랙터의 에너지율이나 겨울 감산계수로 직접 대입하면 차종/현장/노면/운행 패턴이 혼입된다. 반면 연속 왕복, 짧은 충전창, 하루 복수 충전, 계절 민감도라는 테스트 유형은 유용하다.

### 6.5 북미 업계 실증: NACFE Run on Less

North American Council for Freight Efficiency (NACFE), 2024, Run on Less – Electric DEPOT: Scaling BEVs in the Real World. 공식 발표 https://nacfe.org/news/nacfe-releases-report-run-on-less-electric-depot-scaling-bevs-in-the-real-world/ ; 보고서 접근 https://nacfe.org/research/scaling-bevs/ .

북미 10개 차고지, 11개 OEM, Class 2b–8의 22대 차량, 18일 동안의 운영 관측이 소개된다. 공식 현장 발표에는 750 kW급 충전을 이용한 특정 Tesla Semi 사례 및 24시간 1,076 miles 운행 같은 고이용 사례가 있다. 이것은 해당 차량과 운영조건의 사례이며 평균 중량급 트럭의 일일 주행거리나 상시 가능한 전력/가용시간이 아니다. 출처: https://nacfe.org/news/depots-prove-bevs-are-capable-and-improving/ . 보고 기간 중의 충전 인프라 운영에 관한 긍정적 기술도 장기간 특정 사설 차고지의 고장 발생률 및 복구시간 분포로 변환할 수 없다.

공개 발표와 보고서 접근 안내는 확인했으나 가입이 필요한 원시 텔레매틱스 전체 취득, 차량별 화물·트레일러·포트·고장 결합 자료 및 held-out 재계산: not found. 사례 그림/업계 발표는 현장 요구를 확인하는 근거로 사용하되 학술 검증 표본처럼 취급하지 않는다.

### 6.6 어떤 관측값을 우리 판으로 이전할 수 있는가

| 자료 | 이전 가능한 초기 시험 형태 | 이전을 금지할 수치/범위 |
|---|---|---|
| EU 91대 운영 사례 | 4×2 중량급 지역/장거리 에너지 규모, 낮 시간대 세션 군집, 장시간 세션 | 사례별 평균과 최대를 Leipzig의 모든 차량 분포로 치환. 세션을 주차시간/큐 시간으로 치환 |
| 중국 18 t 자동차 부품 운송 | 실제 부품 운송의 다정차 하역·부분 적재·공용/차고지 충전의 순서 | 정격 330 kWh를 검증 없이 usable로 확정, 겨울 주행거리 감소를 모든 지역 공통 계수로 채택 |
| 중국 11,993대 집계 | SOC 구간 및 세션 시간의 경계 시험, 차군별 온도·속도 영향 비교 | 이벤트 평균 0.4C를 순간 충전 전력 상수로 사용 |
| Zhengzhou 건설차 | 복수 충전/반복 운행/계절 민감도 시험 | 건설차 소비율을 자동차 부품 물류 트랙터에 직접 이식 |
| NACFE | 높은 이용률·다른 차고지의 전력 설계·복수충전 사례 | 최고 이용 사례의 성능을 평균 가용 truck-hours 또는 고장률로 사용 |

근거: 각각 https://www.theicct.org.cn/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf ; https://www.theicct.org.cn/wp-content/uploads/2026/02/ID-455-%E2%80%93-Yangtze-freight_working-paper_final.pdf ; https://theicct.org/wp-content/uploads/2023/04/HDV-BEVs-real-world_final2.pdf ; https://theicct.org/wp-content/uploads/2024/11/ID-248-%E2%80%93-Zhengzhou-trucks_final2-1.pdf ; https://nacfe.org/news/nacfe-releases-report-run-on-less-electric-depot-scaling-bevs-in-the-real-world/ .

## 7. 공개 데이터의 실제 재생 가능성: 시드 3개 확인 및 실무적 접근

사용자 지정 URL 세 곳을 직접 확인했다. 연구 라이브러리는 각 데이터가 실제로 무엇을 관측하고 무엇을 모사하는지 표시해야 한다. 아래 링크는 다운로드 입구/공식 설명/대체 카탈로그이고, 모든 원시 파일을 다운로드해 새로 실험했다는 뜻은 아니다.

| 공개 자료/기관/연도 | 확인 내용 및 단위 | 용도와 제한 | URL |
|---|---|---|---|
| National Laboratory of the Rockies (NLR), Fleet DNA, 공개 페이지 연도 not found | 대형 Class 7–8 tractor 분류에 70대/1,150 운행일, tractor와 별도인 delivery van 분류에 94대/974 운행일 등 클래스별 운행 자료가 소개됨. | 속도/주행일/차군의 운행 prior. 동 차량의 EV 팩 SOC·충전곡선·예약 로그를 제공한다고 가정하지 않는다. | https://www.nlr.gov/transportation/fleettest-fleet-dna |
| NLR Drive Cycle Tool (DriveCAT), 공개 페이지 연도 not found | 속도-시간 사이클 및 거리/정지/평균속도 등 비교. | 상세 소비 모델의 속도 입력, 반복 재생·정차 패턴 스트레스 시험. 실제 차고지 도착일 및 충전 세션의 연결은 not found. | https://www.nlr.gov/transportation/drive-cycle-tool |
| NLR DRIVE tool, 공개 페이지 연도 not found | GPS/CAN 등 자료를 이용한 운행 사이클 분석·대표 사이클 생성 도구. | 실제 운행을 요약하되 hold-out 자료를 학습 대표 사이클에 섞지 않는다. | https://www.nlr.gov/transportation/drive |
| Bruchon, Borlaug, Liu, Jonas, Sun, Le, Wood 등(2024), NLR Data Catalog #231, XLSX v2(2024-12-18) | 지역/전국 차군 운행거리·domicile dwell·모사 충전 프로파일 관련 자료. | 시장/시설 계획 prior 및 집계 검증. 실제 SOC/포트 장애를 가진 차량일 원시 공동 분포가 아님. | https://data.nlr.gov/submissions/231 ; https://docs.nlr.gov/docs/fy24osti/88241.pdf ; https://data.openei.org/submissions/8280 |
| OEDI #8223 / NLR #162, Borlaug 등(2021), 차고지 프로파일·시간표 | 15분 집계의 81개 모델링 프로파일(3개 fleet, 규모 및 충전 조건 조합) 관련 공개 자료. | 사이트 전력 집계 검증. 30초별 실제 EV 세션 곡선은 아님. 기존 조사에서 이미 확인한 일정 CSV와 동일 연구 계열. | https://data.openei.org/submissions/8223 ; https://data.nlr.gov/submissions/162 ; https://github.com/NatLabRockies/hdev-depot-charging-2021 |
| NACFE, 2024 보고서 및 현장 발표 | 22대 등 실제 운영 사례의 요약. 데이터 접근 조건 별도. | 다른 차고지·차군의 현장 사용 가능성을 검토. 원시 결합 자료 취득 미완료. | https://nacfe.org/research/scaling-bevs/ ; https://nacfe.org/news/nacfe-releases-report-run-on-less-electric-depot-scaling-bevs-in-the-real-world/ |

DriveCAT 예시를 주행거리 하나가 아닌 운행 유형 단위로 사용한다. 다음은 공식 도구에 표시된 사이클 요약값이다. 출처: https://www.nlr.gov/transportation/drive-cycle-tool .

| 사이클 | 시간(min) | 거리(mi) | 정지 횟수 | 실무 검증의 목적 |
|---|---:|---:|---:|---|
| Port Drayage Creep Queue | 22.18 | 0.26 | 6 | 매우 낮은 평균 속도, 주행거리만으로는 설명하기 어려운 대기 보조부하 |
| Port Drayage Metro Highway | 52.83 | 26.66 | 7 | 고속 비중이 다른 운행 입력과 대조 |
| Class 6 EV | 61.63 | 16.09 | 26 | 중형 EV의 빈번한 가감속/정차 조건 |
| Class 3 EV | 61.62 | 6.53 | 32 | 다른 경량 클래스와 짧은 거리·다정차의 경계 시험 |

정지 횟수 정의는 도구의 요약 정의를 따르며 화물 하역 횟수 또는 충전 횟수와 같지 않다. 0.26 mile 이동 22.18 min 같은 사례의 kWh/km는 대기 보조부하를 포함하면 커질 수 있으므로, 해당 구간의 kWh와 시간별 부하를 따로 평가한다. 사이클 입력의 속도·거리·경사·온도·적재량을 모두 실측으로 간주하지 않는다. 실제 원시 자료와 차량 스펙이 연결되지 않으면 해당 결과는 simulated energy이지 measured energy가 아니다.

### 7.1 케이스를 합성할 때의 규율

제안하는 라이브러리의 증거 등급:

- E1: 같은 차량·날짜·트레일러·화물·속도·SOC·충전전력·실제 도착/출차·포트 오류를 연결한 실측. 공개 E1 통합 데이터: not found.
- E2: 실제 운행 사례 또는 실제 충전 세션의 독립 관측. 위 ICCT/NACFE 사례.
- E3: 제품 시험 구간/벤더 사양·운영 매뉴얼. eActros, eCascadia, Kempower, Siemens. 시간창이나 전력한도를 검증할 수 있으나 현장 분포는 아님.
- E4: 실제 운행의 집계 및 이를 이용한 모사 프로파일. Fleet DNA, DriveCAT, #231/#162에서 각각 해당 데이터 유형을 표시.
- E5: 결정적 합성 반례 및 시나리오. 코드의 물리/자원 불변식은 검증하지만 예측 정확도는 증명하지 않음.

위 등급은 TAKT 제안이다. 자료 원천: https://www.nlr.gov/transportation/fleettest-fleet-dna ; https://www.nlr.gov/transportation/drive-cycle-tool ; https://data.nlr.gov/submissions/231 ; https://nacfe.org/research/scaling-bevs/ . 실제 자료 간 vehicle_id가 연결되지 않는다면 무작위 결합한 SOC·기온·운행거리 등을 관측 쌍이라고 기록하지 않는다. 결합분포가 없을 때는 가능한 결합조건을 명시한 합성 시나리오를 만들고 별도 식별자를 부여한다.

## 8. 충전기 장애와 held-out 운행일: 현장과 동일한 실패 의미 만들기

### 8.1 장애 계측 및 복구의 운영 의미

Open Charge Alliance, 2024-09, OCPP uptime monitoring/downtime detection 관련 백서 v1.3(미국·한국 등 오류 분류 안내 포함). OCPP 메시지는 장애 감지에 도움이 되지만 가용성의 전체 원인·운영 책임이나 물리 접근 가능성을 모두 제공하는 것은 아니다. 출처: https://openchargealliance.org/ocpp-info-whitepapers/159297-2/ .

장애를 단일 Bernoulli 사건 또는 일정 uptime 숫자로만 줄이지 않는다(설계 권고). 차고지의 실측 고장 시작·지속·복구분포, 포트 간 상관, 충전 완료 후 방치 시간: not found. 공개 충전소 통계 또는 벤더 광고 가용성을 사설 자동차 부품 차고지의 확률로 치환하지 않는다. Siemens의 정전 후 재시작 및 원격 리셋 기능도 실제 복구 시간이나 성공률을 보장하지 않는다. https://assets.ctfassets.net/17si5cpawjzf/3y4u0UGYIyzTq78lEsX0v0/d1448b0f195dc17dac9c6d50464a762e/DepotFinity_Product_Data_Sheet_V5.1.pdf .

| 시험 장애 유형(제안) | 강제되는 상태 변화 | 판정 |
|---|---|---|
| 포트 하나 접속 전 불능 | U_c=0, 새 접속 불가 | 호환 대체 포트 없으면 큐/출차 지연 |
| 세션 중 통신/전력 중단 | P=0 또는 확인된 제한, x=1 가능 | 물리 분리 전 이 포트의 중복 할당 불가 |
| 공유 캐비닛 모듈 저감 | N_g, G_g 감소 | 포트가 모두 정상이어도 동시 전력 감소 |
| 전체 사이트 정전 | AC limit 및 DC 공급 중단 | 배터리 공급 대기부하·출차 계약 재계산 |
| 복구 지연/핸드셰이크 실패 | reset 후 ready/plug 상태 분리 | 복구 명령 시각부터 전력 공급을 가정하지 않음 |
| 만충 차량의 포트 방치 | 전력 0, 물리 점유 유지 | 빈 전력 채널과 빈 포트/주차면이 다름 |
| 늦은 도착과 장애 동시 | 예약시각과 실제시각 차이 | 다음 차량 예약을 포함하여 재판정 |

근거 방향: OCA 백서 URL 상동; Kempower 실제 공유 구조 https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management ; Geotab의 충전구역 정차 상태 감시 https://support.geotab.com/help/mygeotab/reports/sustainability-reports/ev-charge-monitoring .

측정 지표의 제안 정의: 관측 가능한 시간 T_obs, 이용 가능한 상태 시간 T_up, 미관측 T_unknown을 별도 기록한다. uptime_known=T_up/(T_obs−T_unknown), 미관측률=T_unknown/T_obs. 서비스 능력은 여기에 별도로 ∫P_available dt[kWh] 및 실행가능 요청의 비율로 표시한다. 운영 시간/전체 시간의 분모를 미리 고정한다. 동일 99% uptime이라도 수요 밀집 직전의 연속 장애와 비혼잡 시각에 흩어진 장애는 차량 시간에 다른 영향을 줄 수 있다는 것이 시험 가설이다. OCA 측정 지침을 참조하되 위 분모식은 프로젝트 운영지표 제안이며 법규 또는 OCA의 공식 산식이라고 주장하지 않는다.

### 8.2 held-out 재생의 구체 절차

1. 차량·차고지·날짜·계절을 기준으로 데이터 분할을 동결한다. 동일 운행일의 일부 틱을 학습하고 나머지 틱을 독립 검증으로 취급하지 않는다. 차량 내 미관측 날짜 시험과 차량/사이트 자체의 전이 시험을 구분한다. 대표 사이클을 만들 때에도 hold-out 차량일을 제외한다. 데이터 입력 근거: https://www.nlr.gov/transportation/drive ; https://www.nlr.gov/transportation/drive-cycle-tool .
2. 학습 구간에서 에너지 모델, 실제 BMS SOC mapping, 충전곡선, 온도/하중 조건을 보정하고, 곡선 knots별 측정 범위 및 에너지 경계를 동결한다. OEM 충전시간만 있다면 해당 구간의 적분 비교를 하고 곡선 전체가 식별되었다고 하지 않는다. https://www.iso.org/standard/84172.html ; https://www.mercedes-benz-trucks.com/content/dam/brandhub/markets/gb/files/product-sheets/eActros-600-product-sheet.pdf.coredownload.pdf .
3. open-loop replay에서는 실제 속도·정차·적재·충전 요구 및 실제 포트 제한의 사건열을 입력해 고정된 운행의 예측오차를 확인한다. closed-loop policy replay에서는 정책이 변경한 경로와 충전시각을 시뮬레이터가 계산해야 하며 원래 실측의 미래 SOC나 ETA를 새 경로에 강제로 덮어쓰지 않는다. 원래 경로 외의 결과는 반사실적 모사로 라벨링한다.
4. 실제 관측 가능한 시점의 ETA와 SOC만 배차에 전달한다. 관제시스템의 현재 전력 지속 가정 ETA를 대조 팔로 보관하되 독립 replay에서 사용하지 않는다. 실현된 ETA, 포트 오류, 전력저감은 해당 사건 시각에 공개한다. Geotab 문서 근거: https://support.geotab.com/help/mygeotab/reports/sustainability-reports/ev-charge-monitoring .
5. 비교 팔 A: 상수 정격/현재 전력+단순 포트; B: 곡선+물리 포트; C: B+공유 모듈/사이트/실제 입출차; D: C+장애/복구 및 동적 재배차. 필요하면 A와 C에서 차고지 충전 상태를 추가한 제어 팔을 따로 둔다. 동일 시드·차량일·초기 에너지·외생 사건으로 비교하고 공급/도착 변동을 정책의 난수 소비 순서에서 분리한다. 제품 실제 구현 완료/최적 정책: not found. 구조 근거: https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management ; https://assets.ctfassets.net/17si5cpawjzf/3y4u0UGYIyzTq78lEsX0v0/d1448b0f195dc17dac9c6d50464a762e/DepotFinity_Product_Data_Sheet_V5.1.pdf .
6. 실제 장애 분포가 있으면 관측된 시간 구간을 재생하고 없으면 합성 장애를 시드별 공통 입력으로 주입한다. 시험용 빈도·지속시간·저감 정도는 명시적으로 synthetic이라고 기록한다. 안전/물리/시간 hard 제약 위반이 하나라도 발생한 스케줄을 경제적 이득으로 구제하지 않는다.
7. 고정된 계획 및 독립 checker와 정책 자체의 비교를 분리한다. 공개 자료만으로 full held-out joint replay를 수행했다고 하지 않는다. 이번 조사에서 실제 TAKT 코드나 차량 원시 시계열을 실행한 결과: not found.

### 8.3 truck-hours, reserve 및 거짓 타당성의 판정 정의

고정된 다음 작업 집합과 그 우선순위에 대해 I_v^ready(t)=1일 조건: 차량·운전자·필요 트레일러·작업 준비가 사용 가능하고, 다른 작업 또는 물리 충전·분리에 묶여 있지 않으며, 해당 작업을 지금 시작해 reserve 및 시간 hard 제약을 지킬 수 있다. 임의로 짧은 운행 하나가 가능하다고 모든 배차에 대해 available로 기록하지 않는다. 운행중인 생산적 시간과 대기/도크/휴식의 병행 여부는 별도 표로 보존한다.

$$
H_{\rm ready}=\sum_v\int_0^H I_v^{\rm ready}(t)\,dt,\quad
f_{\rm ready}=H_{\rm ready}/(NH)
$$

H: 관측기간 h; N: 계획 차량수; H_ready: vehicle-h; f_ready: 무차원. 종료 전에 배차 가능 상태가 된 시간만 적분한다. 트레일러 사용 시간을 트랙터 시간에 더하지 않는다. 차량 주 상태의 합은 각 차량의 H를 넘지 않는다. 운전자 휴식 인정 여부는 적용 규정 및 실제 활동에 따르며 자동으로 충전 시간을 법정 휴식으로 인정하지 않는다(프로젝트 검증 제안).

$$
O_H=\widehat H_{\rm ready}-H_{\rm ready,replay},\quad
o_H=O_H/H_{\rm ready,replay}.
$$

O_H: vehicle-h, o_H: 무차원. 분모 0은 NA로 처리하고 절대 오차를 병기한다. 실측값이 아닌 모사 replay는 synthetic/model replay 라벨을 붙인다. 미래의 트럭 가용 시간 과대평가를 검증하되 출차 준비된 차량을 실제 운행한 시간과 동일시하지 않는다.

| 지표 | 정의 / 단위 / 분모 | 반증 기준 제안 |
|---|---|---|
| 최소 예비 마진 | min_{v,t}(E_v−E_res,v), kWh; 또는 min(s−s_res), SOC fraction | 수치오차 허용범위를 초과한 음수 한 번이면 실행 스케줄 기각 |
| 거짓 타당성 | replay hard 실패 계획 수 / 계획기가 feasible이라고 승인한 수 | 분모 0은 NA, 취소/미출차 별도; 결정적 반례에서 0이어야 함 |
| 출발 계약 실패율 | 마감 내 출차 준비/출차를 못한 요청 수 / 기간 내 예정 요청 전체 | 요청을 없애서 성공률을 올리는 착시 방지 |
| 충전시간 오차 | Σ abs(예측 시간−실측 시간)/n, min/session | 실제 plug/energized 어느 정의인지 고정 |
| 차량일 에너지 편향 | Σ(예측 kWh−실측 kWh)/n, kWh/vehicle-day | 원장 경계 같을 때만 비교 |
| 큐 | 평균 및 P50/P90/P95 대기 min/request; 종료 미처리 수 별도 | 종료 시점 미완료 요청을 누락하지 않음 |
| 초과 점유·전력 | 동일 포트/주차면 중복 시간 h, 사이트/모듈 한도 초과 시간 h 및 전력 kW | 결정적 사례에서 0 |
| 과대 truck-hours | O_H, o_H 및 차량/일 단위 짝 차이 | 명백한 결정적 과대예측은 반증; 실측 허용오차는 사전 선언 |
| 물류 성과 | 기간 내 due 작지 중 정시 완료 / 기간 내 due 작지 전체, 총비용 | hard 제약 판정 통과 이후 paired 비교, 미완료 포함 |

이 표는 사전등록 평가 계약을 위한 제안이다. 실측 허용한계 δ_E, δ_H, 허용 확률의 보편 표준값: not found. 차량일/차고지/시드 단위 짝 차이 및 불확실성 구간으로 과대 편향을 판단하고 30초 틱을 독립 표본으로 세지 않는다. 허용치를 만족하지 못해 인증하지 못한 경우와 통계적으로 과대 편향이 확인된 경우를 구분한다. 검증 지표의 동기: ISO/SAE 충전 성능 시험 https://www.iso.org/standard/84172.html ; DOE 계측 지침 https://www.energy.gov/cmei/femp/best-practices-measuring-and-reporting-electricity-use-federal-fleet-electric-vehicles ; OCA 장애 계측 백서 https://openchargealliance.org/ocpp-info-whitepapers/159297-2/ ; 프로젝트 내부 브리프(공개 URL: not found).

## 9. 벤더 구조를 반영한 결정적 정답지: 공유 캐비닛의 재배분 및 정전

아래 숫자는 **실측 계수나 현장 발생률이 아닌 의도적으로 고정한 합성 테스트 입력**이다. Kempower의 200 kW 공유 모듈·전력 재분배 구조가 동기이며 제품의 실제 제어 알고리즘 또는 OEM의 실제 수용곡선이라고 주장하지 않는다. https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management .

### 9.1 입력

- 두 차량 A/B, 각각 usable 200 kWh, SOC 50%로 동시 도착(t=0), 목표 175 kWh(87.5%), reserve 20 kWh(10%)를 시험 상수로 설정.
- 포트 두 개, 공유 캐비닛 200 kW, 시험상 25 kW 단위 채널 8개. 차량 A는 최초 50 kWh를 받는 동안 최대 150 kW 수용, 이후 50 kW. B는 목표에 이를 때까지 150 kW 수용.
- 첫 배정 A/B 각 100 kW, A의 수용 한도가 낮아지면 유휴 전력 50 kW를 B에 추가 할당. 모듈 고장, 효율 손실, 보조부하, 분리시간은 지정 시험 이외에는 0 또는 효율 1. 실제 사용 환경에서는 별도 항으로 돌린다.
- 공통 출차 준비 마감 t=0.9 h(54 min=108틱). 다음 경로의 최대 누적 net consumption 155 kWh. 따라서 175 kWh 미만에서 강제 출발하면 20 kWh reserve를 위반한다.
- 준비시간 측정 horizon H=1.25 h, 실제 운행 출차는 하지 않는 별도 계측용 반례로 설정한다. 준비 완료 이후 다른 의무가 없다고 가정한다.
- 장애 팔은 캐비닛 전체가 [0.5,0.75) h 동안 출력 0, 두 차량은 접속 유지, 복구 즉시 이전 제어로 재개한다고 단순화한다.

### 9.2 손계산 정답

처음 0.5 h 동안 A와 B 각각 50 kWh를 받는다. A는 이제 50 kW, B는 150 kW까지 수용 가능하다. B는 남은 25 kWh를 25/150=1/6 h에 받으므로 t=2/3 h 완료. A는 이 기간에 50/6=8.333… kWh를 받고 잔여 16.666… kWh를 1/3 h에 채워 t=1 h 완료한다. 정전 팔에서는 재개 시각만 0.25 h 늦으므로 A=1.25 h, B=11/12 h이다. 상수 전력 비교 팔은 두 차량에 100 kW씩 공급한다고 가정하여 각각 0.75 h, 정전 포함 시 각각 1 h에 완료한다.

| 팔 | A 완료 | B 완료 | 0.9 h 마감 | H_ready(관측 H=1.25 h) |
|---|---:|---:|---|---:|
| 상수 100 kW씩, 무장애 | 0.75 h | 0.75 h | 모두 가능이라는 예측 | 1.000 vehicle-h |
| SOC 의존+동적 재배분, 무장애 | 1.00 h | 2/3 h | A 실패 | 5/6≈0.833 vehicle-h |
| 상수 100 kW씩, 정전 포함 | 1.00 h | 1.00 h | 모두 실패 | 0.500 vehicle-h |
| SOC 의존+동적 재배분, 정전 포함 | 1.25 h | 11/12 h | 모두 실패 | 1/3≈0.333 vehicle-h |

무장애에서 상수 팔은 1/6 vehicle-h(실현 모사 대비 20%) 과대평가. 정전 포함 상수 팔 또한 1/6 vehicle-h(실현 모사 대비 50%) 과대평가. 장애와 실제 SOC 수용 제약을 무시한 첫 행을 실제 장애 팔과 비교하면 2/3 vehicle-h 과대평가이다. 이 비율들은 위 합성 조건에서 산출한 손계산이며 업계 실측 오차율이 아니다.

마감에 무리하게 출발시킬 경우 무장애 A: E_dep=100+50+0.4×50=170 kWh, 경로 중 최소 15 kWh. 정전 A: E_dep=100+50+0.15×50=157.5 kWh, 최소 2.5 kWh. 정전 B: E_dep=100+50+0.15×150=172.5 kWh, 최소 17.5 kWh. 모두 해당 차량에서 20 kWh reserve를 위반한다. 30초 틱에서는 무장애 A 완료 120틱, B 80틱; 정전 A 150틱, B 110틱이다. 독립 checker는 이 정확한 경계를 검증해야 한다.

추가 변형: 고장 대신 0.5 h에 50 kW 모듈 하나가 탈락해 총전력이 150 kW가 되면 A 50 kW, B 100 kW로 제한되어 B는 t=0.75 h 완료, A는 1 h 완료한다는 기대값을 얻는다. 이것은 포트 수가 유지되어도 전력 자원이 감소하는 반례이다. 복수 커넥터를 요구하는 세션, 도크 지연, 목표 도달 이후 10분 방치, 불완전 복구 시나리오는 그 시간을 별도 시험 상수로 두고 포트와 주차면 해방의 차이를 검사한다. 벤더 구조·현장 감시 근거: https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management ; https://support.geotab.com/help/mygeotab/reports/sustainability-reports/ev-charge-monitoring .

### 9.3 실측 자료를 얻을 때의 추가 정답지

자동차 부품 운송 사례(265 km → 40% 하역 및 부분 충전 → 185 km → 야간 충전 → 공차 복귀)는 현장 이벤트 순서의 골격으로 보존한다. 해당 실제 차량에서 usable·SOC·화물 정확 중량·구간별 전력·시간 원장을 획득하기 전에는 330 kWh 정격에서 계산한 에너지를 목표 오차 0인 정답으로 고정하지 않는다. 원문: https://www.theicct.org.cn/wp-content/uploads/2026/02/ID-455-%E2%80%93-Yangtze-freight_working-paper_final.pdf .

향후 현장 획득 요청(제안): 차량별 SOC/pack voltage/current/temperature 및 에너지 경계, 차량/트레일러 결합·축하중·정차별 인수인도 기록, 운전·휴식·도크 사건, EVSE DC·AC 미터·전력 그룹별 할당·포트 점유/장애/복구, gate/plug/unplug/departure 시각, 차량/차고지별 시간 동기화, 실제 동일 차량의 겨울/온난기 운행일 및 독립 실측 오차. 외부 동기: https://www.energy.gov/cmei/femp/best-practices-measuring-and-reporting-electricity-use-federal-fleet-electric-vehicles ; https://openchargealliance.org/protocols/open-charge-point-protocol/ ; https://eur-lex.europa.eu/eli/reg_impl/2022/1362/oj/eng .

## 10. 실무와 학술 방법 사이의 격차, 구현 우선순위

기존 학술 조사편의 문제를 일반화한 최적화 모델은 제한조건과 계산의 정확성을 설명하는 데 유용하다. 이 편의 새로운 현장 자료는 아래처럼 모델에 들어갈 실제 의미와 측정 경계를 제시한다. 이 비교는 두 영역이 서로 배타적이라는 뜻이 아니며 모든 현장 업체가 같은 방식으로 동작한다는 주장도 아니다.

| 설계 주제 | 단순 추상화의 위험 | 실무 자료에서 확인한 보정 방향 | 근거 URL |
|---|---|---|---|
| SOC | 표시 SOC×gross capacity | usable/gross 및 차량별 신호 정의 분리 | https://www.mercedes-benz-trucks.com/content/dam/brandhub/markets/gb/files/product-sheets/eActros-600-product-sheet.pdf.coredownload.pdf ; https://developers.geotab.com/myGeotab/guides/electricVehicles/ |
| 충전시간 | 정격 kW로 시간 계산 | 구간별 시험 및 전류 조건, 수용전력·공용 전력·조건 변화 | https://www.iso.org/standard/84172.html ; https://dtnacontent-dtna.prd.freightliner.com/content/dam/enterprise/documents/eCascadia%20Spec%20Sheet_2023.pdf |
| 충전 ETA | 현재 속도 ETA를 확정 약속으로 사용 | Geotab 표시 가정과 실행용 비선형·전력배분 예측을 분리 | https://support.geotab.com/help/mygeotab/reports/sustainability-reports/ev-charge-monitoring |
| 충전 용량 | 충전기 n개×동일 kW | 채널·모듈·포트·주차면·AC 사이트 분리 | https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management |
| 일정 | 도착시간/전력 확정 | 출차 요구·실제 SOC·경로 변경·복구에 따라 재배차 | https://assets.ctfassets.net/17si5cpawjzf/3y4u0UGYIyzTq78lEsX0v0/d1448b0f195dc17dac9c6d50464a762e/DepotFinity_Product_Data_Sheet_V5.1.pdf |
| 현장 자료 | 운행거리와 배터리 평균을 임의 결합 | 같은 세션/차량/기간/계측 경계 연결, 차군 및 기후 차이 | https://www.theicct.org.cn/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf ; https://theicct.org/wp-content/uploads/2024/11/ID-248-%E2%80%93-Zhengzhou-trucks_final2-1.pdf |
| 가용성 | 평균 uptime만으로 트럭 가용시간 추정 | 실제 고장 시간 구간·물리 점유 및 출차 요구에 대한 재생 | https://openchargealliance.org/ocpp-info-whitepapers/159297-2/ |

구현 순서(사용자 판정 전의 제안):

P0. 차량–트레일러–화물–정차–배터리–포트–전력그룹 객체 및 원장 분리. 계측과 실행 행동을 분리하고 기록부터 시작한다.

P1. OEM별 gross/usable/SOC mapping 및 충전시험 조건·구간 시간 보정. 속도/질량/기후/대기 부하가 명시된 세그먼트 에너지 모델. 범위 밖 조건은 unknown/미검증으로 표시.

P2. SOC 의존 곡선과 모듈/전류/AC 전력/물리 점유 계약. 먼저 §9 정답지의 사건시간, reserve 및 준비 차량시간을 맞춘다. 반례 하나를 통과해도 실차 정확도로 승격하지 않는다.

P3. 정차 완료 및 실제 도착/접속 SOC, 고장 시점에 배차 타당성을 재판정한다. 출차 목표는 다음 실제 작업에 따라 결정한다. 충전기 공유로 타 차량의 완료 예측이 바뀌는지 계측한다.

P4. 공개 사이클/운행일 및 OEM 데이터로 증거 등급별 replay, 사전등록한 paired 판정 계약으로 검증한다. 현지 차량일 및 연계 로그 없이는 예측 정확도 승인을 보류한다.

P5. 공장 정지·작지 지각·정시율·차량 운행비에 충전 때문에 변화한 truck-hours를 연결한다. 충전비는 선언된 AC 경계에서 평가하고, 기존 시간 임금/차량비에 충전 대기시간이 이미 포함된다면 임의로 중복 과금하지 않는다. 유한 horizon 종료시 미완료 주문·잔여 에너지·충전 중 물리 점유를 저장한다. 프로젝트 내부 브리프의 비용·정시율 정의를 따른다(공개 URL: not found).

각 라이브러리 레코드에는 source URL 원문, authors/year/venue, 문서 판 및 취득 날짜, source hash(파일을 실제 취득한 경우), empirical/manufacturer/model/synthetic 라벨, 차량·배터리·SOC·기후·하중·충전 포트·미터 경계, 관측 분모/시간 해상도, 입력 범위, missingness, holdout partition, tolerance contract, expected outputs 및 실행 결과를 넣는다. 실제 소스 파일을 다운로드하지 않았다면 해시를 임의 기입하지 않는다.

## 11. 확인 범위와 남은 불확실성

| 항목 | 확인 결과 |
|---|---|
| 기존 일반편 | GitHub에서 master의 webgpt.md를 읽고 출처와 범위를 비교했다. URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X031/webgpt.md |
| 사용자 시드 3개 | https://www.nlr.gov/transportation/fleettest-fleet-dna ; https://www.nlr.gov/transportation/drive-cycle-tool ; https://data.nlr.gov/submissions/231 직접 확인. #231 파일 전체 다운로드·재생은 이번 편에서 실시하지 않음. |
| 표준 | ISO/SAE 12906, ISO 15118, IEC 61851 등 공식 공개 범위 및 서지 검토. 전문 조항, 특정 차량 인증 및 IEC 61851-23-3/SAE J3271 전문 직접 열람: not found. |
| 벤더 | Geotab 온라인 자료, Kempower 매뉴얼, Mercedes/Freightliner 차량 사양, Siemens 제품 데이터시트 확인. 제품 데이터시트의 내부 시뮬레이션/마케팅과 독립 실측 분리. 일부 PDF 페이지 이미지 대조가 실패해 텍스트 확인에 한정됨. |
| 현장 | ICCT 유럽 및 중국 3종 이상의 보고서, NACFE 업계 실증 공개 내용 확인. 일부 도표/본문 단위 및 구간 표기에 차이가 있어 원문 서술 또는 그림 중 채택한 경계를 본문에 명시했다. 원시 자료가 없으면 정밀 분포 fitting을 보류. |
| 공개 데이터 공백 | 동일 자동차 부품 운송 차량에서 SOC, 실제 usable, 트레일러 연결, 화물 무게/배치, 구간 전력·기후, 포트 큐·전력 공유·장애·출차를 연결한 원시 시계열: not found. 현지 판의 reserve 및 장기 장애 분포: not found. |
| 실제 재현 | 이번 보고서는 소스 검토와 제품 수치 재계산, 벤더 구조 기반 합성 정답지 손계산까지 수행했다. TAKT 코드 변경, full held-out 실제 운행/고장 replay, 제조사 충전곡선 추정 실행 및 실차 계측: not found. 성능 개선률을 주장하지 않는다. |
| 채택 판단 | 물리/자원 경계 및 재판정 구조는 채택 권고, 수치와 정책의 우월성은 보정·현지 독립 검증 전 미확정. 공통 SOC reserve, 차량별 정밀 충전곡선, 사이트 최적 포트 수, 보편 충전 정책, 지역별 가용시간 향상률: not found. |

## 12. 최종 매핑 — 이 실무·표준·벤더 시각이 우리 경우에 바꾸는 것

| ID | 우리 경우의 변경 권고 | 직접 근거 URL(전문) |
|---|---|---|
| X031-P01 | 팩 gross/usable/표시 SOC/운영 reserve를 별도 입력하고, 제조사 시험 조건을 보존한다. | https://www.iso.org/standard/84172.html ; https://www.mercedes-benz-trucks.com/content/dam/brandhub/markets/gb/files/product-sheets/eActros-600-product-sheet.pdf.coredownload.pdf ; https://developers.geotab.com/myGeotab/guides/electricVehicles/ |
| X031-P02 | 트랙터·트레일러·화물을 분리해 매 정차/탈착/인수·인도 이후 에너지 및 적재 타당성을 재판정한다. | https://eur-lex.europa.eu/eli/reg_impl/2022/1362/oj/eng ; https://road-safety.transport.ec.europa.eu/eu-road-safety-policy/priorities/safe-vehicles/cargo-securing-and-abnormal-loads_en ; https://www.theicct.org.cn/wp-content/uploads/2026/02/ID-455-%E2%80%93-Yangtze-freight_working-paper_final.pdf |
| X031-P03 | 정격 대신 차량별 SOC/온도/전류 의존 수용곡선과 적분을 사용한다. 표의 구간 시간만 있으면 그 구간만 검증한다. | https://www.iso.org/standard/84172.html ; https://dtnacontent-dtna.prd.freightliner.com/content/dam/enterprise/documents/eCascadia%20Spec%20Sheet_2023.pdf ; https://webstore.iec.ch/en/publication/32973 |
| X031-P04 | 포트·주차면·전력모듈·사이트 AC 한도를 각각 예약하고 장애 시 동적 재배분한다. | https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management ; https://tip.kempower.com/r/doc/satellite-owner-s-manual-nam/charging-power-management ; https://www.energy.gov/cmei/femp/smart-charge-management-implementation-federal-fleets |
| X031-P05 | 현재 전력 지속 ETA와 실행 타당성 ETA를 분리하고 실제 도착/출차·SOC 요구에 따라 재판정한다. | https://support.geotab.com/help/mygeotab/reports/sustainability-reports/ev-charge-monitoring ; https://assets.ctfassets.net/17si5cpawjzf/3y4u0UGYIyzTq78lEsX0v0/d1448b0f195dc17dac9c6d50464a762e/DepotFinity_Product_Data_Sheet_V5.1.pdf |
| X031-P06 | 실제 에너지·충전 세션·차고지 체류·기후 분포를 구별하고 차군별 조건부 prior로만 전이한다. | https://www.theicct.org.cn/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf ; https://theicct.org/wp-content/uploads/2023/04/HDV-BEVs-real-world_final2.pdf ; https://theicct.org/wp-content/uploads/2024/11/ID-248-%E2%80%93-Zhengzhou-trucks_final2-1.pdf |
| X031-P07 | Fleet DNA·DriveCAT·#231·#162의 자료 유형/분모를 동결하고 hold-out 운행일을 누출 없이 재생한다. | https://www.nlr.gov/transportation/fleettest-fleet-dna ; https://www.nlr.gov/transportation/drive-cycle-tool ; https://www.nlr.gov/transportation/drive ; https://data.nlr.gov/submissions/231 ; https://data.openei.org/submissions/8223 |
| X031-P08 | OCPP/텔레매틱스/물류 원장으로 세션의 실제 경계를 결합하고 포트·모듈 장애를 시간 구간으로 재현한다. | https://openchargealliance.org/protocols/open-charge-point-protocol/ ; https://openchargealliance.org/ocpp-info-whitepapers/159297-2/ ; https://www.energy.gov/cmei/femp/best-practices-measuring-and-reporting-electricity-use-federal-fleet-electric-vehicles |
| X031-P09 | §9 공유 전력 정답지와 실제 운행일을 분리해 reserve 위반 및 available truck-hours 과대예측을 반증하고, hard 제약 이후에만 경제 성과를 비교한다. | https://tip.kempower.com/r/doc/power-unit-owner-s-manual-nam/charging-power-management ; https://www.iso.org/standard/84172.html ; https://nacfe.org/research/scaling-bevs/ ; https://www.nlr.gov/transportation/drive-cycle-tool |
