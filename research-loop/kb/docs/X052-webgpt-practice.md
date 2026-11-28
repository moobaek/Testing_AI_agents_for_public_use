---
id: X052-webgpt-practice
question_id: X052
domain: environment-energy
source: webgpt-practice
title: 재이용수 오염 축적과 막 성능
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #29 — 재이용률을 높여도 오염물 축적이나 막 성능 저하가 발생할 수 있어 물 수지와 품질을 함께 계산해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X052 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 반도체 용수 재이용 루프의 운전 가능 영역: 현장 실무·표준·벤더 관점

- 조사 기준일: 2026-11-28.
- 범위: 팹의 장비별 물 사용과 공장 공동 유틸리티를 연결하는 제조 시뮬레이터. 물 수요, 공급 수질, 회수, 농축 및 방류, 막 상태, 전력, 처리능력의 측정·운전·판정에 집중한다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X052/webgpt.md (master, 읽은 blob SHA 28ff6ecdc4decb0056e8e95fd2a476424d67c76e). 이미 일반 물질수지, A/B 막 모델의 학술 논쟁, 학술 파일럿, 충격부하 논문, TSMC/PUB/Xylem 사례, 합성 시험과 구현 순서를 폭넓게 다룬다. 본 문서는 그 결과를 다시 서술하는 대신 ISO의 산업용 수질·비용 경계, PUB의 의무 산식, ASTM 정상화의 적용 한계, Toray/Hydranautics 운전 조건, DuPont의 대만 실제 현장 표, 시정부의 운영 실적, 벤더 파일럿 및 공개 방류 자료를 추가한다.
- 방법: Deep Research 미사용. 일반 웹 검색, 기관/벤더 원문, 공개 표준 개요, PDF 텍스트 및 확보 가능한 원문 페이지 이미지 대조. 표준 유료 본문 전체를 열람한 것은 아니며 본문 조항·의무 수치가 공개 개요에서 확인되지 않으면 추정하지 않았다. 지정 ScienceDirect 두 건은 직접 접근 시 403으로 차단되었으나 출판사 검색 색인의 초록/본문 일부를 확인했다. PDF 일부 페이지 이미지도 접근 실패했다. 자료를 내려받거나 실제 플랜트를 가동하여 시험한 것이 아니다.
- 증거 표기: [확립] 정의·보존식; [표준/규정] 기관이 공개한 적용 범위 또는 명문 규정; [관행] 운전 가이드; [현장 보고] 운영자·시정부·벤더의 수치(독립 감사·재현과 구별); [설계 예측] 벤더 모델 산출값 또는 목표; [조건부] 전이/인과/일반화 미확정; [제안/계산] 이 시뮬레이터의 설계나 명시적 가정에서 산출한 값. **not found**는 이번 조사에서 확인하지 못함을 뜻한다.
- 가정: 비압축성 물, 탱크 완전혼합 근사, 시간단위 h, 유량 m³/h, 농도 mg/L, 외부 신수/구매 재생수/내부 재이용은 별도 구분. 대상 팹의 구매 사양, 막과 배관, 폐수 허가, 약품, 실시간 농도 및 전력계 자료가 제공되지 않았으므로 실제 한도나 파라미터를 가정해서 인증하지 않는다. 냉각탑은 별도 소비처, 전공정 UPW 원수는 후단 정제의 입력이지 최종 POU 제품수가 아니다. 시뮬레이션 시간간격과 품질 분석 간격은 별도로 정한다.

## 0. 결론: 회수율보다 실제로 공급 가능한 적합수의 양

현장 관점에서 가장 큰 추가사항은 물을 최대한 돌리는 알고리즘이 아니라 **운전 승인 영역(operating envelope), 계측 가능성, 막 열화의 판정, 유지보수 중의 대체 공급을 한꺼번에 모델링하는 것**이다.

[현장 보고] 대만 팹에서 실제 폐수 회수계통 두 곳의 RO 농축수와 유기 배수를 섞어 냉각탑 보충수를 만드는 경우, DuPont은 동일 제품수 45 m³/h에서 두 막의 초기 전력 원단위 0.51 및 0.42 kWh/m³, 제품수 전도도 205 및 115 μS/cm를 보고했다. 반면 운전 중 압력 상승과 막 교체·세정이 필요했다. 별도의 75% 회수율 조건 및 연간 전기비 절감 추정은 ROSA 설계 모델 결과이다. https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf

[표준/관행] 막 운전 중 계측값은 압력, 온도, feed 농도, 회수율의 변화만으로도 달라진다. ASTM D4516의 정상화 개념과 Toray의 유지보수 규칙을 채택하되 산업 폐수에 대한 적용 가능성은 검증해야 한다. https://store.astm.org/standards/d4516 ; https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf

[규정] 싱가포르 PUB의 적용 대상 전공정 신규/증설 프로젝트에는 50% 최소 재이용률이 있다. 이는 막의 50% 회수율이 아니다. 전·후공정 통합 공장인 우리 사례에서도 계량 경계를 분리할 필요가 있다. https://www.pub.gov.sg/Public/WaterLoop/Water-Conservation/Water-Efficiency-Requirements-Non-Domestic ; https://www.pub.gov.sg/-/media/PUB/Public/WaterLoop/Water-Conservation/Mandatory-Water-Efficiency-Requirements/PUB-SR-for-Mandatory-Water-Efficiency-Requirements.pdf

[제안] 우선 도입할 것은 경로별 수질 승인, 실제 공급가능량, 장치별 정상화 상태와 최소 reject, 세정 및 오염 배출부채다. 실제 팹의 물/전력 절감률, 종별 배제율과 오염속도, 독립적인 농도 spike 동적 replay의 합격 여부는 **not found**이다. 아래 수치들은 현장 스케일·시험 입력·검산에 사용하고 일반화된 보편 계수로 사용하지 않는다.

## 1. 표준·규정의 실제 적용 범위와 데이터 계약

### 1.1 표준 레지스트리 — 우선순위와 한계

| 기관/연도/문서 | 공개 범위에서 확인된 목적 | 우리 모델에 미치는 변화 및 한계 | 원문 URL |
|---|---|---|---|
| ISO, 46001:2019, Amd 1:2024, 물 효율 경영시스템 | 조직의 사용수량 감축·대체·재사용, 측정 및 기록 관리 | 실제 경계별 계량 및 개선 전후 추적. 2026년 CD는 개발 중인 개정안이므로 확정 규정으로 취급하지 않음 | https://www.iso.org/standard/68286.html ; https://www.iso.org/standard/92424.html |
| ISO, 22447:2019, 산업 폐수 분류 | 산업종류와 물리·화학·생물학적 성상으로 분류 체계를 제공 | 배수의 출처 및 성상 분류 코드. 상세 코드표 not found | https://www.iso.org/standard/73237.html |
| ISO, 23044:2020, 산업 폐수의 연수화 및 탈염 | 침전, IX, NF, RO, ED, EDI의 평가/비교, 유입·출구 경도·알칼리도 등 | 연수화와 막 탈염은 상이한 장치. 냉각·보일러·생산·세척에 맞는 목적지 구분. 팹의 특정 수질 수치는 not found | https://www.iso.org/standard/74377.html |
| ISO, 22449-1:2020, 산업 냉각 재생수 사용 기술지침 | 산업 보조 냉각계의 재생 보충수 설계·운전 | 냉각수는 UPW와 독립 경계. 공정 안전 인증의 대체가 아님 | https://www.iso.org/standard/73239.html |
| ISO, 22449-2:2020, 산업 냉각 비용분석 | 신규 산업 냉각계의 비용 비교, 제거 열량 kWh를 기준으로 한 LCOCW | 물 1 m³ 생산 단가 외에 냉각 서비스 단가를 별도 기록. 기존 시설의 retrofit에 적용할 때는 가정 명시 | https://www.iso.org/standard/73245.html |
| ISO, 23070:2020, 도시 하수 RO 설계 | 원수·설비·운전 및 유지보수·비상 대응 가이드 | 외부 생활하수 재생수 계통 참고. 반도체 폐수의 직접 규격이 아니며 설계/규제 수치 자체는 범위 밖 | https://www.iso.org/standard/74487.html |
| ASTM International, D4516-19a, RO 운전 데이터 정상화 | 동일 참조 조건으로 비교하는 RO 성능 표준화; 고배제 및 유의 누설 없는 시스템 대상, 단계별 분석 | 원수 변화와 막 열화를 구분. 폐수에 반드시 적용 가능하다고 할 수 없다는 명시적 범위 제한. 원문 계산 절차 전체 not found | https://store.astm.org/standards/d4516 |
| SEMI, F98-0326 및 F63-1224 (선행 보고서에서 검토) | 재사용수 처리 경로와 반도체 UPW 품질 관리 | 표준 최신 수치표와 개별 장비의 승인 조건은 not found. 유입수와 POD/POU 사양의 구분 유지 | https://store-us.semi.org/products/f09800-semi-f98-guide-for-treatment-of-reuse-water-in-semiconductor-processing ; https://store-us.semi.org/products/f06300-semi-f63-guide-for-ultrapure-water-used-in-semiconductor-processing |
| US EPA, 1983년 E&EC Effluent Guidelines, 40 CFR Part 469, Subpart A | 반도체 제조시설 방류 규제; 직접·간접 방류의 허가/관리 경계 | 폐수 방류 허용치와 장비 공급 수질을 구별. 적용되는 개별 팹의 permit limit는 not found | https://www.epa.gov/eg/electrical-and-electronic-components-effluent-guidelines |

ISO 46001은 조직 운영관리의 근거이지, 특정 RO 모델의 배제율 표준이 아니다. ISO 23044는 경도/염도 조절이 필요한 용도에 관한 지침이지 초순수 전체 품질의 대체 규격이 아니다. EPA의 PFAS 관련 상세 연구에서는 자료가 제한적이라는 점을 밝힌다. 따라서 PFAS가 관측되지 않았거나 방류 허가에 특정 항목이 없다고 제품수 중 농도가 0이라고 판단하지 않는다. https://www.iso.org/standard/68286.html ; https://www.iso.org/standard/74377.html ; https://www.epa.gov/eg/electrical-and-electronic-components-effluent-guidelines

IEC, VDA, VDI, SAE 가운데 이번 문제에 대해 반도체 재이용 경로·물질별 농도와 막 회수율을 직접 규정하는 유효 문서: **not found**. 관련도가 높은 ISO·SEMI·ASTM 및 현지 법령에 집중한다. 특정 물질의 UPW POU 한도, 특정 현장의 냉각탑/스크러버 재이용 승인 사양, 개별 막의 폐수별 성능 보증치는 **not found**.

### 1.2 현장에서 필요한 라우팅 시점 자료

[제안] P&ID상의 물리 경로에 계량기·샘플 포트·밸브·상태 ID를 붙인다. 특히 수요와 물리적 공급, 적합 공급, 순환을 서로 다른 사건으로 기록한다.

| 위치/경계 | 라우팅 시점 필수 입력 | 전력/능력/품질 관측 | 근거 |
|---|---|---|---|
| 공장 입구 | 신수, 구매 재생수, 대체 수원별 Q와 누적 V, 공급 제한 | 수원 성상, 구매 단가·수원별 계량 | https://www.iso.org/standard/68286.html ; https://www.pub.gov.sg/-/media/PUB/Public/WaterLoop/Water-Conservation/Mandatory-Water-Efficiency-Requirements/PUB-SR-for-Mandatory-Water-Efficiency-Requirements.pdf |
| 전공정/후공정 | 장비별 recipe의 수요 Q(t), 압력, 온도, 품질 프로파일, 배수량과 배수 헤더 | 서비스 적합 m³, 완료 lot/wafer, 계측 위치, 배수 성상 | https://store-us.semi.org/products/f06300-semi-f63-guide-for-ultrapure-water-used-in-semiconductor-processing ; https://www.iso.org/standard/73237.html |
| 배수 분리와 저장 | 린스/스크러버/CMP/산·유기 배수, 탱크 V와 물질 질량, 우회/격리 위치 | 농도·온도·pH·LOD, 샘플 시각과 결과 수신 시각, 사용 가능 부피 | https://www.xylem.com/ko-kr/resources/blog-posts/making-waves/liquid-assets-boosting-semiconductor-industry-resilience/ ; https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf |
| 전처리/RO 열차 | 막 ID/장치 stage, 막 면적, 운전 mode, feed/permeate/reject 유량, 공급 온도, 유입수 염도 | 압력, 차압, 정상화 제품수량·salt passage, 여과상태, 세정·약품·전력, 사용가능 모듈 | https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf |
| 냉각·스크러버 | 요구 보충수, 공급수 성상, 증발/배출, 블로다운·처리용량 | 전도도, 스케일/부식 제약, 실제 냉각 서비스 | https://www.iso.org/standard/73239.html ; https://www.energy.gov/cmei/femp/best-management-practice-10-cooling-tower-management |
| 최종 방류/위탁/고형물 | reject, 슬러지, 폐수 저장량, 허용 부피 및 질량부하, 반출 | 실제 농도·유량·허가 및 배출 통계 기간, 처리 전력·비용 | https://www.epa.gov/eg/electrical-and-electronic-components-effluent-guidelines ; https://echo.epa.gov/tools/data-downloads/icis-npdes-dmr-summary |

[관행] Toray의 RO manual TMM-230 Table 1.C는 지표수/3차 처리수 조건에서 온라인 계측(예: feed 전도도·pH·탁도·온도·압력 및 제품수 전도도·유량), 운전 기록, 개별 이온 정기분석을 나누고 있다. 참조 조건은 SDI ≤4(피크 5), 탁도 ≤0.05 NTU(피크 0.1). 같은 manual Table 1.A는 연수화된 음용수/지하수 조건을 SDI ≤2(피크 3)로 구분한다. 이 수치는 원수 범주에 따른 해당 벤더의 감시 지침 예이고 우리 팹 사양은 아니다. PDF의 Table 1.C 페이지 이미지와 추출 텍스트의 개정판 표시가 서로 다를 수 있어 조달 시 실제 최신 판본을 고정한다. https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf

[제안] 실제 관측은 다음 자료구조로 보존한다.

- Stream: stream_id, origin, destination, source_class, Q_m3h, cumulative_m3, temperature_C, sample_time, report_time.
- Chemistry: species_id, concentration, unit, basis (as C/N/ion/compound), dissolved_or_total, method, LOD, LOQ, uncertainty, ND_flag. 별도로 pH, 전도도와 보정온도, TOC, 탁도, SDI, 입자 및 생물 지표.
- Asset: membrane_sku, element_id, bank_id, area, pressure_feed/concentrate/permeate, normalized_flow, normalized_passage, deltaP, pretreatment_capacity, hours, clean_event, seal_check, mode, power_meter_id.
- Route approval: limit_set_id, intended_use, valid_from/to, sample_age, decision, decision_reason, fallback, qualified_volume.
- Facility: source intake, delivered_reuse, external_discharge, treatment/storage stock, net kWh, thermal kWh, volume and mass ledger, production denominator.

불소·Ca·Mg·알칼리도·SiO₂·Cl·황산염·인산염·암모늄·TOC는 대만 사례의 실제 원수표에서 관측된 항목이다. TMAH, 요소, PFAS, 금속 착물 등은 지정 파일럿에서 검토된 별도 위험종이므로 해당 공정 chemistry에 존재할 때 추가한다. TOC를 TMAH 질량에 더하거나 conductivity를 모든 종의 농도로 환산하지 않는다. https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf ; https://www.sciencedirect.com/science/article/pii/S0011916425005910

## 2. 현장 지표와 물질수지: 회수율, 법정 재이용률, 실제 절감률을 분리

### 2.1 PUB의 법정 산식 및 경계

[규정] PUB, Stipulated Standard & Requirements on Mandatory Water Efficiency Requirements, 2024년 1월 초판, §1 및 §3. 2024-01-01 이후 해당 planning application을 제출하는 신규/증설 프로젝트, 연간 60,000 m³ 이상 물 사용 조건의 전공정 팹에 최소 50% 재이용률 요구. 운영단계에서는 temporary occupation permit을 받은 해 이후 네 번째 calendar year부터 해당 연도 사용 조건을 충족하는 시설에 요구된다는 지침이다. 후공정만을 같은 50% 범주로 분류하지 않는다. https://www.pub.gov.sg/Resources/News-Room/PressReleases/2023/03/New-recycling-requirements ; https://www.pub.gov.sg/-/media/PUB/Public/WaterLoop/Water-Conservation/Mandatory-Water-Efficiency-Requirements/PUB-SR-for-Mandatory-Water-Efficiency-Requirements.pdf

공개 문서 9쪽 §3.1의 정의:

$$
RR_{\mathrm{PUB}}=100\frac{R+AS}{AWU+R+AS}.
$$

AWU는 해당 시설/부분의 연간 물 사용량, R은 연간 재사용수, AS는 대체 수원량으로 각각 m³/year이다. 문서의 경계와 수원 분류에 따르며, 순환 펌프의 모든 통과 유량을 R로 더하지 않는다. 전·후공정 공존 시 §3.3에서 별도 계량과 공유수원의 할당을 다룬다. PUB 공급수의 AWU에는 NEWater가 포함되는 예가 있으므로 구매 재생수를 내부 R에 다시 합산하지 않는다. 실제 적용 시 PUB와 계량도를 확인한다. https://www.pub.gov.sg/-/media/PUB/Public/WaterLoop/Water-Conservation/Mandatory-Water-Efficiency-Requirements/PUB-SR-for-Mandatory-Water-Efficiency-Requirements.pdf

[계산] 가상 AWU=60,000, 내부 R=50,000, AS=10,000 m³/year이면 RR=50%. 그러나 신수 절감량은 동일 서비스 기준의 신수 장부가 없으면 알 수 없고, RO 막이 90% 회수하더라도 이 RR이 자동으로 90%가 되지 않는다.

| 별도로 표시할 지표 | 분모/정의 (제안, PUB 산식 제외) |
|---|---|
| 장치 수리회수 y | Vp/Vf, 장치 경계 |
| 순 적합 재생수 생산율 | Vqualified,out/Vexternal,feed, CIP·역세척·reject까지 포함한 처리계 경계 |
| 공장 신수 절감량 | Fbase−Fpolicy [m³], 같은 생산 및 재고 조건 |
| 공장 신수 절감률 | 100(Fbase−Fpolicy)/Fbase [%] |
| 내부 회수수의 실서비스 비율 | Vreuse,qualified/Vtotal,qualified, 중복 순환 유량 제외 |
| 공급 미충족률 | Σ(D−Qqualified)Δt / ΣDΔt, 같은 기간 및 목적지 |
| 법정 RR | PUB 등 실제 관할 지침의 산식, 연도와 적용 대상 명시 |

비교 사례: PUB 2023 보도자료의 기존 전공정 팹 중앙값은 43%, 2025-12 업종 벤치마크의 전공정 평균은 46%, 전공정 제외 반도체 평균은 29%다. 평균/중앙값과 시점이 다르므로 차이를 동일 코호트의 개선 효과로 해석할 수 없다. https://www.pub.gov.sg/Resources/News-Room/PressReleases/2023/03/New-recycling-requirements ; https://www.pub.gov.sg/Public/WaterLoop/Water-Conservation/Resources-on-Water-Efficiency-Measures/Sectoral-Water-Efficiency-Benchmark

### 2.2 막과 저장조의 최소 보존식

[확립/계산] 단일 장치의 준정상 구간에서 Qf, Qp, Qc는 원수/투과/농축수 유량 [m³/h], Cfi, Cpi, Cci는 화학종 i의 농도 [mg/L]이다. 이 단위에서 QC는 g/h이다.

$$
Q_f=Q_p+Q_c,\qquad Q_f C_{f,i}=Q_p C_{p,i}+Q_c C_{c,i}
$$

$$
y=\frac{Q_p}{Q_f},\quad s_i=\frac{C_{p,i}}{C_{f,i}},\quad R_i=1-s_i,\qquad C_{c,i}=C_{f,i}\frac{1-ys_i}{1-y}.
$$

실제 막·탱크 축적, 침전, 반응, backwash가 있다면 해당 상태 및 출구를 수지에 포함한다. Cf=0일 때 배제율을 정의하지 않으며, Qf=0일 때 회수율을 정의하지 않는다. 동일 시각의 서로 다른 경계에서 계산한 R은 직접 비교하지 않는다. 벤더의 회수 및 농축 개념: https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf

[제안] 탱크의 Vi [m³], Mi [g]는 보존 상태로 두고, 혼합 농도 C=Mi/V로 계산한다. 유입/유출 Q에 추가 생성 G와 소비 D [g/h]를 포함한 Δt [h] 시간 전진식:

$$
V^{k+1}=V^k+\Delta t(\sum Q_{\rm in}-\sum Q_{\rm out}-Q_{\rm evap})
$$

$$
M_i^{k+1}=M_i^k+\Delta t(\sum Q_{\rm in}C_{{\rm in},i}-\sum Q_{\rm out}C_{{\rm out},i}+G_i-D_i).
$$

위 예에서 증발은 물 부피만 차감하는 비휘발성 종 가정이다. 침전/흡착은 저장된 고형물/흡착 질량으로, 분해는 생성물·필요시 원소 장부로 이전한다. 탱크가 비었을 때 농도를 0으로 두어 남은 고형물을 소멸시키지 않는다. 각 source/target 사이에 동일량 이동, 경계 외 반출만 공장 장부에 유출로 기록. ISO 산업폐수 연수화/탈염의 처리 구분과 벤더의 다단 농축 사례에 근거한 구현 제안: https://www.iso.org/standard/74377.html ; https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf

### 2.3 냉각탑의 오염 축적과 후단 처리능력

[관행] US DOE Federal Energy Management Program, Best Management Practice #10: Cooling Tower Management. 통상 2–4 cycles, 수질/약품 조건에 따라 6 이상 가능하다는 가이드다. 보충수와 블로다운 계량기, 전도도 제어기, 누수 확인을 권한다. 이것을 반도체 모든 냉각계의 정해진 허용값으로 해석하지 않는다. https://www.energy.gov/cmei/femp/best-management-practice-10-cooling-tower-management

[계산] 정상상태 비휘발성 보존성 종, 약품 및 침전 무시, E=증발, W=비산, B=blowdown, Qm=보충수 [m³/h]에서:

$$
Q_m=E+B+W,\qquad Q_m C_m=(B+W)C_{\rm tower},\qquad
N=\frac{C_{\rm tower}}{C_m}=\frac{Q_m}{B+W}.
$$

$$
B+W=\frac{E}{N-1},\quad Q_m=\frac{NE}{N-1}.
$$

실제 약품이나 반응으로 전도도 변화가 있으면 농축비의 대리지표로만 사용한다. DOE는 전도도와 유량으로 산출한 농축비를 비교하도록 안내한다. 위 수식에서 W=0, E=10 m³/h를 가정하면 N=3에서 B=5, Qm=15, N=6에서 B=2, Qm=12. 보충수 20% 감소, B 60% 감소(고정 증발·무비산 계산). DOE가 일반 안내로 제시하는 50% 블로다운 감소와는 수학적 가정/운전조건이 다르므로 수치를 강제로 일치시키지 않는다. https://www.energy.gov/cmei/femp/best-management-practice-10-cooling-tower-management

[제안/계산] 재이용수 공급이 5 m³/h 늘어도 보충수 성상 악화로 N이 6에서 3으로 감소한다면 총 보충수는 12→15, 외부 보충수는 12→10 m³/h로 2만 절감된다(기존 재이용 0 가정). 5 m³/h의 재이용수 생산량을 신수 5 m³/h 절감으로 계상하면 잘못이다. 블로다운이 2→5로 늘어 후단 처리 상한이 4 m³/h라면 이 정책은 불합격이다. 위 숫자는 합성 시험이며 현장 측정치가 아니다. ISO 22449-1 및 DOE 운영관행을 적용한 예이다. https://www.iso.org/standard/73239.html ; https://www.energy.gov/cmei/femp/best-management-practice-10-cooling-tower-management

## 3. 막 설비의 실제 운전 제한, 정상화, 세정

### 3.1 데이터시트의 시험점과 허용 영역은 다르다

[벤더 사양] Nitto/Hydranautics, ESPA2-LD datasheet, 2016-03-17. 한 특정 composite polyamide spiral wound element의 수치다. https://membranes.com/wp-content/uploads/2017/02/ESPA2-LD.pdf

| 분류 | 조건/수치 | 모델 반영 (제안) |
|---|---|---|
| 초기 성능 시험점 | NaCl 1,500 ppm, 150 psi(1.05 MPa로 표기), 25°C, 회수율 15%, pH 6.5–7.0, 30분 후 | reference_condition ID를 지정 |
| 초기 물 생산량·염 배제 | 37.9 m³/day, 99.6%(최소 99.5%), 면적 37.1 m² | 단일 요소 기준. 종별 폐수 rejection으로 전이 금지 |
| 요소별 물 생산량 편차 | ±15% | 제조 편차 예, 시간열화 계수 아님 |
| 최대 유입·압력 | 17.0 m³/h, 600 psig(4.14 MPa); 요소 차압 최대 15 psi | stage별 유량/압력 검사 |
| 제품 대 농축 제약 | 농축수:투과수 최소 5:1 (각 요소) | 단일 요소 수리회수 한도 |
| 화학/온도 | 연속 pH 2–10.6, 세정 pH 1–12(별도 제약), 최대 45°C, 잔류 염소 <0.1 ppm | 모두 동시에 극한값에서 운전한다는 허가 아님 |
| 원수 오염지표 | 탁도 ≤1 NTU, SDI15 ≤5 | 전처리/격리 및 제조사 권장 여유 고려 |

[계산] 단일 요소 Qc/Qp≥5이면 해당 요소 y≤1/6=16.67%. 전체 열차는 직렬 stage로 75% 회수가 가능할 수 있지만, 개별 요소에 75%를 부여하면 데이터시트 조건을 위반한다. 초기 flux = 37.9×1000/(24×37.1)≈42.56 L/(m²·h). 이 flux를 압력으로 나눈 값은 삼투압 보정이 없는 겉보기 수치이며, 물의 실제 유효 투과계수 A의 독립 측정은 아니다. 실폐수 종별 계수 B_i 및 요소/금속 착물 rejection 보증: **not found**. 근거: 위 데이터시트.

특히 위 사양의 최대 온도나 pH는 일반화하지 않는다. 세정용 산/염기, 온도, 막 재질, 지속시간 및 제조사 보증조건의 조합이 중요하다. 지정 EoL 재생 논문의 고온 특수처리를 이 제품의 일반 CIP로 복사하지 않는다. https://membranes.com/wp-content/uploads/2017/02/ESPA2-LD.pdf ; https://www.sciencedirect.com/science/article/pii/S2214714426000395

### 3.2 정상화 및 오염 상태의 식별

[표준/조건부] ASTM D4516-19a의 공개 개요는 RO 성능 데이터를 같은 조건으로 보정하여 비교하며, 농축수 직렬 stage는 분리하여 평가하도록 한다. 고배제 및 유의 누설이 없는 시스템을 전제하고 폐수에 반드시 적용되는 것은 아니라고 밝힌다. 따라서 단순한 온도 보정만으로 모든 실제 폐수 조건의 정상화 완료를 주장하지 않는다. https://store.astm.org/standards/d4516

[제안] 정상 상태를 추정하기 위한 근사식은 공급사 검증 계산의 대리로만 사용한다.

$$
NDP=\tfrac12(P_f+P_c)-P_p-(\bar\pi_{fc}-\pi_p),\quad Q_p=S_m A_{\rm eff}(T,z)NDP
$$

$$
Q_{p,N}=Q_p\frac{NDP_{\rm ref}}{NDP}\frac{TCF(T_{\rm ref})}{TCF(T)}.
$$

P는 bar, π는 삼투압 bar, Sm은 막 면적 m², A_eff는 m³/(m²·h·bar), TCF는 무차원 온도 영향 함수, z는 막 상태. 평균 feed/농축 압력은 축약 가정이며 평균 삼투압을 정의하는 방법은 공급사 프로그램이나 실측으로 보정한다. NDP≤0에서는 이 정상화식을 사용하지 않는다. TCF를 곱/나눗셈 어느 방향으로 정의했는지도 구현에 명시한다. 위 식은 A(T,z)=A_ref(z)TCF(T)/TCF(T_ref) 가정에서 유도했다. 참고: Hydranautics의 normalizing bulletin, 2001년 자료 사본 https://www.bigbrandwater.com/assets/library/hydranautics/hydranautics-membrane-performance-normalization.pdf ; Toray TMM-230 https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf

[제안] 참조조건에서의 상대 지표:

$$
d_Q=1-Q_{p,N}/Q_{p,N,0},\quad d_s=s_N/s_{N,0}-1,\quad d_P=\Delta P_N/\Delta P_{N,0}-1.
$$

세 지표는 무차원이다. s_N은 동일 참조조건의 salt passage이며 개별 물질 s_i와 다르다. 정상화 기준을 stage·막 ID·시운전 시점으로 보존한다. 분모 0 또는 관측 누락은 not found/undefined로 처리한다. d_s는 rejection 감소의 percentage point가 아니다. 예를 들어 참조 passage 0.004가 0.0048이 되면 20% 상대 증가이나 rejection은 99.60→99.52%(−0.08 percentage point)이다.

[관행] Toray TMM-310, 2026-04 표시판의 세정 검토 조건은 정상화 차압 >20% 증가 또는 정상화 투과량 >10% 감소 또는 정상화 salt passage >20% 증가다. 이전 보고서에서 조사한 DuPont 2022 계열 지침은 차압 10–15% 증가, 투과량 10% 감소, passage 5–10% 증가를 예로 들었다. 서로 다른 제조사 문서의 수치가 하나로 합쳐지지 않는다는 점이 핵심이다. https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf ; https://www.dupont.com/content/dam/dupont/amer/us/en/water-solutions/public/documents/en/RO-NF-FilmTec-Cleaning-Procedures-Manual-Exc-45-D01696-en.pdf

| 상태 변수/사건 | 현장적 의미 | 구현상 레버/판정 |
|---|---|---|
| 정상화 유량 저하 | 투수 성능 저하의 증상 | 공급량/압력 예측; 단독으로 화학종별 rejection을 변경하지 않음 |
| 정상화 passage 증가 | 용질 통과 증가, 막/실링 문제 등 점검 | 제품수 검사·격리, 물질별 s_i를 별도 확인 |
| stage 차압 상승 | 유로 저항 증가 | 압력·유량 제한, stage별 fouling 진단 |
| CIP / 모듈 교체 | 가동 제한 및 상태 변화 | 세정수/약품/전력/오염폐액, 대체 공급, 재검사 |
| 원수 급등/전처리 이상 | 외부 교란 | 격리·부하 제한 및 오염상태 누적, 시간지연 반영 |

위 진단 관계는 단일 원인 판별이 아니라 후보이며, Toray TMM-610의 stage별 진단 관점을 사용한 자체 설계다. https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf

[제안] 오염층 동역학의 현장용 최소 파라미터화: F(t) 가역 오염저항(무차원), H(t) 비가역 성능 손상(무차원), d_i(t) 특정 물질의 passage 관련 상태.

$$
A_{\rm eff}=\frac{A_{\rm clean}(T)}{1+F+H},\qquad s_i=s_{i,0}(C,T,pH,Q,y)(1+d_i)
$$

$$
F_{k+1}=F_k+\Delta t\,k_f\,L_k,\quad F^+=(1-\eta_{\rm CIP})F^-,
\quad H^+=H^-+\Delta H_{\rm event}.
$$

L [g/(m²·h)]는 실측 또는 별도 추정된 막 오염 부하, k_f [m²/g], η_CIP [0,1], ΔH는 세정/운전으로 발생할 수 있는 비가역 변화. 단순 오염 저항은 실제 침적 질량과 동일하지 않으므로 물질 장부에는 따로 M_deposit을 둔다. s_i가 범위를 벗어나거나 농도 자료가 모순되는 경우 보정 실패로 판정하고 수지 위반을 숨기지 않는다. d_i를 F에 강제로 비례시키지 않는다. 실제 k_f, η_CIP, H·d_i의 종별 장기 계수 및 신뢰구간은 **not found**. 위 식은 연구용 제안이지 검증된 제조사 모델이 아니다. 근거가 되는 현장 열화와 세정 회복: https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf ; https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf

## 4. 현장·파일럿의 정량 근거: 설계 목표와 실적을 분리

### 4.1 대만 반도체 공장: RO concentrate recovery system (ROCRS)

**주요 신규 근거.** DuPont Water Solutions, *Employing FilmTec Eco Platinum-440i to Recycle RO Brine Cost-effectively in a Semiconductor Plant*, 사례 문서 45-D02519-en; 운영 시작 2014년 6월, 관련 Ronald Wen-Jung Chang et al., IDA World Congress, 2015년 9월(벤더 문서가 명시한 발표 참고문헌, 발표 전문 not found). 2022-04-05 설명 페이지와 사례 PDF의 표·본문을 확인했다. https://www.dupont.com/knowledge/water-recycling-at-taiwanese-semiconductor-plant.html ; https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf

기존 acidic wastewater reclaim standby train을 활용하여 CMP 및 스크러버 RO 농축수에 유기 배수를 혼합, 활성탄 및 non-oxidative biocide 전처리 후 냉각탑용 보충수를 생산한 사례다. 첫 stage 5 vessel, 둘째 stage 2 vessel, vessel당 5 elements. 다음 표는 벤더 Table 2에서 라우팅·보존 검산에 필요한 수치만 추려 단위를 붙인 것이다.

| 배수 | 유량 m³/day | pH | F mg/L | SiO₂ mg/L | TOC mg/L(보고 기준) | 알칼리도 mg/L as CaCO₃ |
|---|---:|---:|---:|---:|---:|---:|
| 유기 배수 | 200–250 | 5.82 | 1.12 | 0.5 | 448 | 2.5 |
| CMP 계통 RO 농축수 | 300–400 | 9.9 | 2.2 | 2.6 | 36 | 150 |
| local scrubber RO 농축수 | 700–800 | 10.61 | 99 | 49.6 | 43 | 720 |

출처: https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf (Table 2). 제품수 개별 F, SiO₂, TOC 값, 동시 시간별 자료, ND 검출한계는 not found. 숫자를 막 직전 feed로 간주하지 않는다. 활성탄 등의 앞단 혼합수에서 처리 이후 농도는 변화할 수 있다. pH는 단순 평균하지 않는다.

[설계 예측] Table 1의 ROSA 결과(동일 예상 feed TDS 1,643 mg/L, y=75%, 제품수 45 m³/h, 35 elements, 전기료 US$0.10/kWh).

| 요소 모델 | feed 압력 bar | 펌프 SEC kWh/m³ | 제품수 TDS mg/L | 전기비 US$/year |
|---|---:|---:|---:|---:|
| BW30HR-440i | 14.85 | 0.69 | 21.70 | 27,200 |
| BW30HRLE-440i | 11.23 | 0.52 | 49.15 | 20,498 |
| Eco Platinum-440i | 10.71 | 0.50 | 24.67 | 19,710 |

이 표의 연간 US$7,490 차이는 ROSA 모델 기반 예상 절감액이다. 원문은 펌프 전기 경계이고 실제 처리설비 전체 OPEX가 아니다. https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf

[현장 보고] Table 3의 초기 운전 데이터는 다음과 같이 별도로 존재한다.

| 요소 | Qp m³/h | feed 압력 bar | 전체 차압 bar | SEC kWh/m³ | 제품수 전도도 μS/cm |
|---|---:|---:|---:|---:|---:|
| HRLE-440i | 45 | 11 | 4.0 | 0.51 | 205 |
| Eco Platinum-440i | 45 | 9 | 1.9 | 0.42 | 115 |

출처: 같은 PDF Table 3. 설계 표의 TDS와 현장 표의 전도도는 다른 지표. 서로 변환하거나 설계 예측값을 현장값으로 바꾸지 않는다. 관측은 초기값 비교이며 무작위 동시대조 시험이 아니다. 전력계 사양, 제품수 종별 분석, Table 3의 실제 동시 유입 유량과 feed 농도: **not found**.

[현장 보고] 같은 PDF Fig.2–3 및 본문에는 Eco Platinum 초기 9 bar→약 60일 뒤 10 bar→심한 오염 구간 13.6 bar, HRLE 사용 약 3주 사이 전체 정상화 차압 4.0→7.2 bar, 세정 후 Eco Platinum 재투입 시 성능 회복을 보고한다. 1·2단 차압 차이를 구별하는 그림도 있다. 이는 특정 배수/막/전처리의 실운전 이력이며 60일의 보편적 CIP 주기를 의미하지 않는다. https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf

### 4.2 추가 파일럿 및 실증/상업 운전

| 출처(기관·연도·발표 장소) | 공급 원수·서비스 및 기술 | 공개 정량 결과/한계 |
|---|---|---|
| ROTEC/WFI, EMEA semiconductor desalination pilot, 2023 설치 | 다섯 산업 배수에 별도 처리 경로, 3:2:1 vessel FR-RO, 153 m³/day 용량 표기 | 기준 70%, 목표 88–94%, 벤더가 시연한 회수 88–90%는 구분. 에너지·약품 절감 정량값, 종별 잔류농도, 정확한 용량 경계 및 원시 로그 not found. https://rotec-water.com/project-stories/semiconductor-desalination-pilot-emea/ |
| T. Kono, T. Matsushiro(Toshiba Asia Pacific), PUB *Innovation in Water Singapore*, Vol.6, 2014-06, p.28 | Tampines 처리시설에서 반도체 고불소 배수, functional powder 및 여과 | 처리 F <15 mg/L, 100 cycle 초과 동안 ≤15 mg/L 보고. 유입 농도 전표·회수율·흡착용량·SEC·원시 로그 not found. UPW 공급기준 아님. https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Resources/R-and-D/Vol_6.pdf |
| Greg Johnson, New Logic Research, *Semiconductor CMP Wastewater*, 연도 표기 not found, 2014 파일럿/2015 실규모 설치 | Silicon Valley CMP, 0.05 μm 진동 여과막, 이후 DI 처리 및 냉각탑/방류 가능 경로 | feed SS 약 0.2%, 농축수 부피 약 5%, 농축 SS 약 4%, flux 294 LMH, 운반비 95% 감소 보고. 전력 원단위 및 여과수 SS 정량값 not found. 95% 운반비 감소는 95% 신수 절감과 다름. https://www.vsep.com/pdf/CMP-Case-Study.pdf |
| PUB, 2022 Best Practice Guide, SSMC, pp.20 사례 | local scrubber 배수의 별도 회수 후 동일 사용처, filtration/RO/IX | 2012 사업으로 연 300,000 m³ 초과 및 S$700,000 초과 절감, 단순 회수기간 1년 미만 보고. 전체 회사의 2018 재이용률 65%. 특정 운전조건의 제품수 전후 분석/전력 not found. https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Public/Singapore-Water-Loop/Water-Conversation/Resources-on-Water-Efficiency-Measures/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf |
| Grundfos, Black & Veatch, WateReuse Association, *Accelerating Industrial Reuse*, 2025, pp.17–18 | 미국 남동부 SiC 웨이퍼 팹 Pureflow retrofit; 별도 Intel WATR 공장 | SiC 시설 하루 평균 180,000 US gal 재활용 보고; WATR 9 MGD 용량, 유입 폐수의 98%를 설비 용도에 회수 가능 보고. 종별 농도와 에너지 not found. https://watereuse.org/wp-content/uploads/2025/09/Accelerating-Industrial-Reuse-White-Paper-2025.pdf |
| Veolia Water Technologies, End-of-pipe system case, 연도 not found | 생물처리, 막, 열 증발/결정화 조합; 10 MGD 사용과 8.9 MGD 하수 배출을 가진 가정 시설의 분석 | 회수로 8.7 MGD 신수 대체, 87% 신수 감소, 약 98% 하수 감소라는 벤더 분석. 실제 특정 고객 실측이라고 확인할 수 없음, 전체 에너지·슬러지 자료 not found. https://watertech.veolia.com/global/en/resources/case-studies/end-pipe-system-slashes-water-usage-87-semiconductor-fabrication-plant |

ROTEC 88–90%, New Logic의 미세여과 농축 부피, WATR 98%, Veolia 87%는 장치·기술·분모가 다르다. 단일 RO 회수율 범위 87–98%로 입력하는 것을 거부한다. 미세여과를 용존 물질 RO 배제율에 전이하는 것도 거부한다. 위 사례의 공통점은 용도 분리와 전처리 및 농축수 처리이지 하나의 보편 상수 아니다.

### 4.3 운영자와 공공기관의 실적: Intel/Chandler OBRF

[현장 보고] City of Chandler, *2021–22 Adopted Budget*, Public Works & Utilities, p.493, Ocotillo Brine Reduction Facility (3930). 시가 Intel 공장의 산업폐수 2.65 MGD 흐름을 RO, lime softening, IX, brine concentrator로 처리하여 지하수 함양 또는 산업 재사용 경로로 공급하는 시설이다. 공개 성과 표는 목표 및 실제를 구별한다. https://www.chandleraz.gov/sites/default/files/2021-22_Adopted_Budget_Book.pdf

| 회계연도 | 자료 성격 | 산업폐수 회수율 | 함양+재이용 (million US gal) | 수질 시험 횟수 |
|---|---|---:|---:|---:|
| 2018–19 | actual | 92.0% | 306 | 1,134 |
| 2019–20 | actual | 93.5% | 795 | 5,000 |
| 2020–21 | year-end estimate | 93.5% | 750 | 4,900 |
| 2021–22 | projected | 93.0% | 600 | 4,600 |

시정부는 2018–19에 공사 관련 약 4개월 가동 정지, 2021–22에는 별도 Intel 물 시설의 가동으로 예상 회수량 감소를 설명한다. 수질 시험 건수를 종별 농도 시계열로 해석하지 않는다. 용수 회수율과 회수수의 팹 내부 사용률도 동일하지 않다. https://www.chandleraz.gov/sites/default/files/2021-22_Adopted_Budget_Book.pdf

WateReuse의 2025 백서는 OBRF가 brine 96%를 제조용으로 돌리고, 별도 WATR가 폐수 유입의 98%를 냉각·abatement 등에 공급할 수 있다고 보고한다. 2021년 시정부의 93.5%와 2025년의 96%는 경계·기간 및 목표/실적의 차이로 동일 관측치가 아니다. 특정 원인에 의한 개선률은 not found. https://watereuse.org/wp-content/uploads/2025/09/Accelerating-Industrial-Reuse-White-Paper-2025.pdf

[제안] 외부 시설 위탁·지하 함양·내부 공급을 서로 다른 출구로 만들고, 처리시설의 가동정지 이벤트를 서비스 능력에 반영한다. 저장조가 버티지 못할 때 외부 공급/위탁 경로가 없으면 생산계획에 영향을 주도록 한다. 실제 가동시간, 허가된 유량/부하, 전기비의 기간별 실측은 **not found**.

### 4.4 지정 자료 3건의 교차 확인 (중복 방지용)

| 자료 | 이번 시각에서 추가로 판단할 점 | 원문 URL |
|---|---|---|
| Jonghun Lee 등, 2025, Desalination 613, 119115 | 75% 초과 회수, RO 제품 DOC 0.5 mgC/L; 별도 lab UPW 후처리의 ≥18.2 MΩ·cm 및 <1 ppb DOC. 요청제공 raw. 이는 공장 내 막 후단 품질검증이 필요한 이유이며, 실제 POU 인증이나 장기 운영비 보증이 아님. 직접 본문 403 | https://www.sciencedirect.com/science/article/pii/S0011916425005910 ; https://doi.org/10.1016/j.desal.2025.119115 |
| Glen Sundstrom, Xylem, 2024-11-14, Making Waves | Silfex 정밀부품 공장의 특정 UPW 폐수 15% 감소, 배출수 최대 80% 재이용 가능. 실무 핵심은 배수별 양과 성분 조사 및 공정 소유자의 유입수 승인. 측정 시계열 not found | https://www.xylem.com/ko-kr/resources/blog-posts/making-waves/liquid-assets-boosting-semiconductor-industry-resilience/ |
| Chulmin Lee, Masamitsu iiyama, Seong Min Kang, 2026, Journal of Water Process Engineering, article 109481 | EoL 막 12개 중 8개 선별, 214일 현장 평가. 재생품의 수리성능과 rejection 기준을 모두 통과해야 한다는 사례. 일반 CIP 보증치로 전용 금지. 직접 본문 403; 원시 데이터 공개 not found | https://www.sciencedirect.com/science/article/pii/S2214714426000395 ; https://doi.org/10.1016/j.jwpe.2026.109481 |

## 5. 물과 에너지의 현장 계량: 실제 서비스 원단위

[확립/계산] 압력 상승 ΔP [bar], 펌프 유량 Q [m³/h], 전체 효율 η(무차원)의 단순 전력 근사:

$$
P_{\mathrm{pump}}=\frac{Q\Delta P}{36\eta}\ [\mathrm{kW}],\quad E=\sum_k P_k\Delta t_k\ [\mathrm{kWh}].
$$

이 식은 유체에 가해지는 압력 일을 전기 입력으로 환산한 것으로, 회수 에너지, 대기·세정, 다른 펌프와 처리장치의 부하가 있으면 전력계 총계로 따로 반영한다. 대만 사례의 표 1·3에서 압력/SEC의 관계를 검산할 수 있다. https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf

[계산] 대만 Table 3의 45 m³/h와 SEC 0.51/0.42를 곱하면 각각 22.95/18.90 kW 상당의 소비율이다. 실제 동일 전력 경계의 제품 유량을 분모로 했다고 가정한 환산이며 별도의 전력 실측이 아니다. 상대차 17.65%. 설계 Table 1의 y=75%가 실제 Table 3에도 성립하고 펌프 단독 및 ΔP=feed pressure라고 추가 가정하면 Qf=60 m³/h이고 겉보기 효율은 각각 약 0.799/0.794. 이 계산은 두 표를 결합한 조건부 검산으로 효율의 독립 실측이 아니다.

[설계 예측] Table 1의 45 m³/h×24×365×0.10 US$/kWh×0.69 kWh/m³=27,199.8 US$/year로 보고 27,200을 재현한다. 즉 24시간·365일 일정 운전 가정에서 추정된 전기비다. 실제 연간 가동률/요금/세정 비용으로 바꾸려면 현장 로그 필요. https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf

[제안] 시설 전체의 전력 원단위와 실제 적합 서비스 원단위를 분리:

$$
SEC_{\rm train}=\frac{\int P_{\rm train}(t)dt}{V_{\rm permeate}},\quad
SEC_{\rm qualified}=\frac{\int P_{\rm reuse\ system}(t)dt}{V_{\rm qualified}},\quad
SEC_{\rm incremental}=\frac{E_{\rm policy}-E_{\rm base}}{F_{\rm base}-F_{\rm policy}}.
$$

단위 kWh/m³; 분모는 각각 투과수량, 실제 적합 공급량, 순 신수 절감량(양수일 경우만). 냉각계는 ISO 22449-2의 열 제거 서비스 기준 비용분석을 참고한다. 다음은 해당 ISO의 공개 목적에 기반한 자체 일반화된 계산식이며 유료 본문 공식의 전사가 아니다.

$$
LCOCW^\ast=\frac{\sum_{a=0}^n Cost_a/(1+d)^a}{\sum_{a=0}^n HeatRemoved_a/(1+d)^a}.
$$

Cost_a는 a년의 건설/운영/유지보수/폐기 등 중복 없는 실질 비용(원화 등 동일 통화), HeatRemoved_a는 제거 열량 [kWh_th], d는 실질 할인율, n은 분석 기간 [year]. 단위 통화/kWh_th. 신규 시설의 수명주기 비교 또는 retrofit의 증분 분석에서 선택하고 둘을 섞지 않는다. 전기 kWh_el와 열 kWh_th도 구별한다. https://www.iso.org/standard/73245.html

[제안] 장비별 전력 계량은 직접 전력과 공용 설비 전력을 중복 청구하지 않는다. 공용 전력의 회계상 배분을 하려면 예를 들어 동일 품질 헤더의 적합 수요량 기준 비례 배분을 할 수 있지만, 이것은 실제 추가 수요의 한계전력과 다르다. 변경 정책의 한계전력은 paired simulation의 공장 총전력 차분으로 평가한다. 시설별 실제 전기 계량 경계·요금·약품·막 교체비·농축수 처리비는 **not found**.

## 6. 데이터 이용 가능성 및 현장 replay 시험

### 6.1 공개 데이터 레지스트리

| ID | 데이터 | 공개 수준과 부족한 항목 | 사용 목적 및 URL |
|---|---|---|---|
| P1 | DuPont 대만 ROCRS, Tables 1–3, Figs.2–3 | 공개 PDF. 표 1은 설계, 표 2는 배수 성상, 표 3은 운전 비교, 그림은 차압·유량 추세. 종별 동시 C_f/C_p/C_c, CSV, 전력계 로그 not found. | 원수 혼합/SEC 검산, fouling 및 세정 사건의 목표값. https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf |
| P2 | Hydranautics ESPA2-LD 데이터시트 | 공개 PDF, 초기 NaCl 조건 및 경계. 실제 폐수 성능/시계열 not found | 요소 운전한계 시험. https://membranes.com/wp-content/uploads/2017/02/ESPA2-LD.pdf |
| P3 | ROTEC 2023 FR-RO pilot | 공개 사례 페이지, 회수율 실증 요약; 원수별 농도와 제품수 시계열, pilot table not found | 고회수 구조 시나리오. https://rotec-water.com/project-stories/semiconductor-desalination-pilot-emea/ |
| P4 | Toshiba/PUB 2014 고불소 시험 | 공개 기관 보고, 100 cycle 초과 결과 요약. paired raw not found | 전처리 결과 범위 및 반복 안정성의 목표. https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Resources/R-and-D/Vol_6.pdf |
| P5 | New Logic CMP 실규모 사례 | 공개 벤더 문서. SS 및 농축 부피 근사값; CSV/제품 SS 정량 not found | 보존형 입자/고형물 부하 검산. https://www.vsep.com/pdf/CMP-Case-Study.pdf |
| P6 | Chandler OBRF 공공 예산서 | 연도별 실제/예측 운영 지표 공개, 개별 농도/전력 시계열 not found | 처리용량·정지·재이용 서비스의 연간 경계. https://www.chandleraz.gov/sites/default/files/2021-22_Adopted_Budget_Book.pdf |
| P7 | US EPA ICIS-NPDES DMR | 다운로드 가능한 연도/주별 CSV ZIP, 허가된 outfall과 오염종의 보고 측정값/한도. 특정 팹의 내부 RO 원자료가 아님. 이번 조사에서 파일을 실제 내려받아 특정 팹 레코드를 추출하지 않음 | 외부 방류 경계 검증에 활용 가능. https://echo.epa.gov/tools/data-downloads ; https://echo.epa.gov/tools/data-downloads/icis-npdes-dmr-summary ; https://echo.epa.gov/tools/data-downloads/icis-npdes-dmr-and-limit-data-set |
| P8 | Lee 등, 2025 실제 반도체 UF/2단 RO 파일럿 | 공개 초록, raw는 request-only. 전체 paired pilot table 직접 확인 not found | DOC·회수율 등 목표, 요청 후 독립 replay. https://www.sciencedirect.com/science/article/pii/S0011916425005910 |
| P9 | Kim 등, 2026 충격부하 실험, Desalination and Water Treatment 101772 (선행 보고서) | 선행 보고서의 요청 제공 자료. 이번 시각에서 원시 데이터 확보 not found | TMAH/Ca/B 충격 시험의 비교 목표, 전체 파일럿 운전으로 전이 금지. https://doi.org/10.1016/j.dwt.2026.101772 |
| P10 | Lee/iiyama/Kang, 2026 EoL RO 현장 평가 | 초록 및 일부 본문, 원시 로그 공개 not found; 저자 요청 제공 여부 별도 미확인 | 성능 열화/재생 후 장기 비교. https://www.sciencedirect.com/science/article/pii/S2214714426000395 |

EPA DMR의 monitoring location, permit feature/outfall, parameter, statistical base, concentration/quantity 및 No Data Indicator를 구별한다. 공장 방류 농도의 월 평균이나 최대값으로 막의 초 단위 rejection을 역산하지 않는다. 공공 데이터의 누락값은 0이 아니다. https://echo.epa.gov/help/loading-tool/monitoring-data-download-help

**공개 raw에 대한 최종 판정:** 팹 내부의 동일 시간대 feed/permeate/concentrate 유량·화학종 농도, 압력·온도·막 ID·세정 이력·전력까지 포함하는 다운로드 가능한 데이터셋은 **not found**. 공개 표와 그림, 정부 방류 CSV가 존재한다는 사실은 독립적인 내부 공정 replay를 완료했다는 의미가 아니다. 요청 가능 자료를 실제 확보하거나 재사용 권한을 확인하지 않았다.

### 6.2 실제 원수표로 만든 혼합 부하 검산 및 spike 주입

[계산/제안] P1 Table 2의 유량 범위 중간값을 사용하여 혼합 직후, 전처리 이전의 기준 시나리오를 정의한다. 유량과 농도가 실제로 동시에 측정된 시계열은 없으므로 중간값 조합은 합성 입력이다. 모든 계산은 원문에서 추린 값을 기반으로 한다.

$$
Q_{\rm mix}=225+350+750=1325\ {\rm m^3/day},
\qquad C_{{\rm mix},i}=\frac{\sum_j Q_j C_{j,i}}{Q_{\rm mix}}.
$$

| 물질 | 혼합 계산 mg/L | 유입 부하 kg/day (계산) | 실제로 비교 가능한 원문 관측 |
|---|---:|---:|---|
| F | 56.81 | 75.272 | 원천 배수 1.12/2.2/99 mg/L |
| SiO₂ | 28.85 | 38.2225 | 0.5/2.6/49.6 mg/L |
| TOC | 109.92 | 145.65 | 448/36/43 mg/L |

위 표는 흐름당 원자료가 아닌 중간 유량 가정의 결과이다. pH를 혼합 평균하지 않는다. 원문 혼합 후 및 전처리 후 화학종 측정 농도는 not found. TOC는 탄소 계량지표로 개별 화합물의 총 질량과 합산하지 않는다. 출처: https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf

[합성 시험] F 원천 99 mg/L였던 scrubber RO 농축수가 일시 198 mg/L가 된다고 가정하면 혼합 F는 112.85 mg/L. 전처리에서 F 변화가 없다는 단순 가정, y=0.75 및 겉보기 R_F=0.99 또는 0.98 (실측 막 계수 아님)에서 다음처럼 계산된다.

| 시나리오 | Cf mg/L | R_F | Cp mg/L (계산) | Cc mg/L (계산) |
|---|---:|---:|---:|---:|
| 기준 혼합/정상막 | 56.81 | 99% | 0.568 | 225.53 |
| feed spike | 112.85 | 99% | 1.129 | 448.01 |
| passage 2배 | 56.81 | 98% | 1.136 | 223.83 |
| spike+passage 2배 | 112.85 | 98% | 2.257 | 444.63 |
| spike+회수율 50% | 112.85 | 99% | 1.129 | 224.57 |

표의 수치는 반올림. 가상의 목적지 한도 F≤1 mg/L, 가상 농축측 한도 F≤250 mg/L를 정하면 첫 행만 두 조건을 만족한다. 저회수 행은 농축측은 적합하나 제품수 부적합이고 공급량 감소도 발생한다. 이 한도는 어떤 팹 규격이나 법규의 수치가 아니다. 실제 제품 F 농도, 실제 spike 기간, 해당 막의 F rejection은 not found이므로 실제 농도 replay 합격 판정을 내릴 수 없다. 수식의 출처는 https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf ; 원수 관측 출처 https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf .

P1의 제품수 전도도 실운전 목표는 115 또는 205 μS/cm이다. 그러나 전도도에서 F의 실제 농도를 유도하지 않는다. 농도 실측 비교를 위해서는 해당 시점의 전체 이온 성상과 처리 후 F 실측이 필요하다.

### 6.3 고형물 수지 및 막 열화의 독립적인 현장 검산 목표

[계산] P5 New Logic의 0.2% feed 고형물, 5% 농축수 부피, 4% 농축 고형물 관측은 밀도가 동일하고 두 질량분율의 기준이 동일하다는 근사에서 다음과 같다. 100 m³ 원수가 1,000 kg/m³라면 200 kg의 고형물이 들어온다. 농축 5 m³가 같은 밀도라면 5,000 kg×0.04=200 kg이 나간다. 따라서 여과수에 남은 입자 질량이 거의 없다는 근사와 수지가 일관된다. 실제 여과수 SS, slurry 밀도, 측정 오차가 없으므로 정확한 수지 폐쇄의 검증은 아니다. 용존염이나 유기물까지 100% 제거됐다고 간주하지 않는다. https://www.vsep.com/pdf/CMP-Case-Study.pdf

[제안] P1의 막 운전 이력을 사용한 테스트: 초기 Qp=45 m³/h, 압력 9 bar, 차압 1.9 bar 및 관측 초기 SEC를 보정에만 사용하고, 약 60일의 압력 10 bar와 fouling 이후 13.6 bar를 별도 검증 목표로 등록한다. HRLE의 차압 4→7.2 bar는 +80% 상대 변화(계산)로 세정/교체 필요성을 검토할 사건이다. 해당 벤더에 Toray 임계값을 실제 적용하는 것은 금지하고, 모드 전환의 합성 테스트에만 별도 비교한다. 그림을 디지타이즈하거나 날짜별 농도/온도 입력을 확보하지 않았으므로 독립 예측 성공은 미확인. 출처: https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf

[제안] P8/P9/P10의 실측 농도 및 rejection 비교 계획(선행 보고서에 있던 수치 중 시험 목표만 참조):

| 시험 | 고정 입력/관측 목표 | 판정 |
|---|---|---|
| 반도체 폐수 파일럿 정상 운전 | P8 feed, stage별 Q 및 농도·운전 시계열을 요청; DOC 0.5 mgC/L, 회수 >75% | 집계 목표 확인, 전체 동적 replay not found |
| 실폐수 첨가 spike | P9 실제 배경 및 +500 mg/L 첨가 조건. TMAH/Ca/B 최종 보고값 1.4/4.1/4.3 mg/L (선행 보고서) | 단일 끝점 목표, 전 단계 원시값/시간열 not found |
| reduced rejection | P10 막 ID와 참조조건, 초기 및 장기 salt passage·압력. P1의 제품 전도도 및 차압 상태를 독립 벤치마크로 사용 | 실제 종별 농도와 동시 Q 입력 not found, 막 상태와 오염종의 영향 독립 검증 보류 |
| 고불소 전처리 | P4 출구 F≤15 mg/L 100회 초과 보고 | cycle별 실제 feed/출구 표 not found |
| 방류 | P7 실제 outfall·permit·통계기간 일치, 선택 시설 CSV 확보 후 비교 | 다운로드 가능한 자료 종류 확인. 실제 시설 레코드 검산 미실행 |

출처: https://doi.org/10.1016/j.desal.2025.119115 ; https://doi.org/10.1016/j.dwt.2026.101772 ; https://doi.org/10.1016/j.jwpe.2026.109481 ; https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Resources/R-and-D/Vol_6.pdf ; https://echo.epa.gov/tools/data-downloads/icis-npdes-dmr-summary ; https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf

## 7. 운전 승인과 판정 계약 — 현장 방법을 시뮬레이터에 이식

### 7.1 품질, 처리능력, 공급 신뢰도를 하드 제약으로

[제안] 목적지 j, 물질 i의 승인 농도 상한 Lij, 농도 보수적 추정 상한 C^U, 분석 유효시간 τ_i에 대해 다음을 모두 검사한다. Lij는 현장의 수신 사양 또는 허가에서 읽고 임의의 기본값을 넣지 않는다. pH/온도 등 구간 사양 및 비저항 하한도 별도 평가한다.

$$
C_{ij}^U(t)\le L_{ij},\quad t-t_{{\rm sample},i}\le\tau_i,\quad
Q_{{\rm qualified},j}\le Q_{{\rm delivered},j}\le D_j.
$$

$$
Q_{f,u}\le Q_{f,u}^{\max},\quad Q_{c,u}\ge Q_{c,u}^{\min},\quad
\Delta P_{u}\le\Delta P_{u}^{\max},\quad V_{\rm waste}\le V_{\rm waste}^{\max},
\quad \sum Q_{\rm waste} C_{{\rm waste},i}\le L_{{\rm treatment},i}.
$$

마지막 L_treatment,i는 처리 가능 질량부하 [g/h], 단순 최대 유량과 다르다. 실제 저장량은 유출입 수지로 업데이트. 농축수 처리에 우회가 없거나 용량 초과하면 회수량을 억지로 맞추지 않고 적합수 부족을 기록한다. 모듈/단계 단위 최소 농축수 유량과 플랜트 총 reject 처리용량은 구별한다. 근거: https://membranes.com/wp-content/uploads/2017/02/ESPA2-LD.pdf ; https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf ; https://www.iso.org/standard/74377.html

운전 상태를 OFF, STARTUP_FLUSH, VALIDATING, RUN_QUALIFIED, DIVERT, CIP, REPAIR, STANDBY로 두는 것은 이 보고서의 제안이다. 밸브 선택은 실제 처리시설의 상호잠금/승인 규칙을 따르며, 아직 결과가 도착하지 않은 분석값을 미래 정보로 사용하지 않는다. 오염 농도 spike로 인한 품질 불명확 시 격리 저장, 승인된 다른 용도, 대체 신수/재생수 및 제한 생산을 후보로 한다. 승인되지 않은 희석/혼합으로 방류 규정을 우회하지 않는다. 근거: https://www.xylem.com/ko-kr/resources/blog-posts/making-waves/liquid-assets-boosting-semiconductor-industry-resilience/ ; https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf ; https://www.epa.gov/eg/electrical-and-electronic-components-effluent-guidelines

### 7.2 절감 후보를 거부하는 검증 계약

[확립/제안] 매 tick 및 실험 전체에서 물과 보존성 화학종의 수지 잔차:

$$
e_V=V_{\rm in}-V_{\rm out}-(V_{\rm end}-V_{\rm start}),\qquad
e_i=M_{{\rm in},i}+M_{{\rm generated},i}-M_{{\rm out},i}-M_{{\rm consumed},i}-\Delta M_{{\rm stored},i}.
$$

단위 m³ 및 g(또는 kg으로 일관 변환). 저장량에는 탱크, 막 내 holdup, 침전, 농축/폐수, 흡착재를 포함한다. 반응종의 원소 장부에서는 내부 생성/소비가 상쇄되는 형태를 적용한다. 수치오차 허용값은 계산 정밀도와 적분 방식에 따라 사전등록하고 실측 잔차의 허용범위는 계측 불확실성 및 채취 정렬로 별도 정한다. 대상 시설의 독립 허용오차 수치 not found.

농도 replay 점수(제안):

$$
MAE_i=\frac1{n_i}\sum_{k=1}^{n_i}|\widehat C_{i,k}-C_{i,k}|,\quad
E_{{\rm peak},i}=\left|\max_k\widehat C_{i,k}-\max_k C_{i,k}\right|,
$$

$$
E_{{\rm load},i}=\left|\sum_k \widehat Q_{k}\widehat C_{i,k}\Delta t_k-
\sum_k Q_k C_{i,k}\Delta t_k\right|.
$$

n_i는 유효 독립 관측수, 농도오차 단위는 mg/L, 부하오차 단위는 g. 도착시각·측정 위치·단위·LOD가 일치하는 관측만 비교한다. 검출한계 아래 자료를 0으로 채우지 않는다. 실측 검증 허용오차의 공통 산업 수치 not found. 실제 부하 spike와 reduced rejection 사건을 calibration과 hold-out으로 나누어 계수를 고정한 뒤 비교한다. 시뮬레이터가 미래 관측이나 동일 끝점에서 역산한 계수로 스스로를 합격시키지 못하게 한다. 데이터 계약의 근거: https://store.astm.org/standards/d4516 ; https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf ; https://echo.epa.gov/help/loading-tool/monitoring-data-download-help

절수 후보의 거부 조건(제안):
1. 불합격/미확인 품질을 적합수로 계상; 수질 승인 게이트 위반.
2. 물·용질 수지 위반, 음수 저장, 오염 질량 삭제, 연속 순환 유량의 이중 계상.
3. RO 요소/단계 수리 조건, 압력, feed 성상, 전처리 질량부하, 농축수 처리 또는 방류 한도 위반.
4. CIP/고장 중 제품 공급을 계속 계상, 또는 세정 후 검사 없이 정상 복귀.
5. 실험 기말 오염 및 농축수 저장부채 증가, 저장수 고갈을 이용한 겉보기 절감.
6. 동일 생산량·품질·공정 서비스 및 냉각 열 제거량 기준의 미충족.
7. vendor design prediction을 실측이라고 처리하거나 서로 다른 수원·막·서비스에 검증 없이 계수를 전이.

합격 후보끼리만 F, 전력, 비용, 안정성 및 폐기물의 Pareto 비교를 한다. 단일 회수율 최대화는 판정 계약으로 채택하지 않는다. 근거: https://www.iso.org/standard/68286.html ; https://www.iso.org/standard/73245.html ; https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf ; https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf

### 7.3 학술적 모델과 실제 현장 운전의 간극

| 학술/단순 시뮬레이션에서 흔히 생길 수 있는 가정 (비교용, 모든 연구가 그렇다는 뜻 아님) | 현장 문서에서 확인된 요구/사례 | 우리 변경 |
|---|---|---|
| 회수율 하나를 최적화 | PUB의 시설 RR, 벤더의 장치 회수, 냉각의 농축비는 다른 정의 | 분모·경계·적합수·생산량 KPI 분리 |
| 정해진 막 A/B, 일정 rejection | 정상화·stage별 운전 기록, 막 오염·세정·교체 | 시변 열화/오염·유량/전력·관측 상태, 막별 보정 |
| 막 시험 NaCl 배제를 모든 종에 적용 | 특정 시험점의 단일 요소 사양; 대만 feed 성분 다변화 및 지정 파일럿 잔류 | 종별 실측 계수와 운전영역, 적용 불가 표시 |
| 항상 정격용량 이용 | Chandler의 정지와 OBRF/WATR 분리, 대만 막 교체 | availability, CIP 일정, 저장·backup 경로 |
| 실측과 설계 예측의 혼합 | 대만 표 1 ROSA vs 표 3 초기 운전 | evidence_kind 및 비교 cohort 고정 |
| 모든 회수수의 용도 동일 | ISO 냉각수 별도 지침, Xylem 공정 소유자 승인 | 수신처 수질·금지 경로, 미확인 격리 |

표의 근거: https://www.pub.gov.sg/-/media/PUB/Public/WaterLoop/Water-Conservation/Mandatory-Water-Efficiency-Requirements/PUB-SR-for-Mandatory-Water-Efficiency-Requirements.pdf ; https://www.iso.org/standard/73239.html ; https://membranes.com/wp-content/uploads/2017/02/ESPA2-LD.pdf ; https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf ; https://www.chandleraz.gov/sites/default/files/2021-22_Adopted_Budget_Book.pdf ; https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf ; https://www.xylem.com/ko-kr/resources/blog-posts/making-waves/liquid-assets-boosting-semiconductor-industry-resilience/

### 7.4 채택 순서 및 남은 자료

[제안] 공통 물리 엔진에 연결하기 전에 먼저 위 수요·서비스·오염질량·전력 계측 경계를 고정한다. 장치별 상태 및 분석 도착 이벤트를 snapshot에 포함해 복원 이후 동일 입력에 동일 결과를 재현해야 한다. 그 다음 제조사 운전창과 공정 소유자 수신 규격을 등록하고, 공개 정적 표로 단위/수지/전력 검산, 합성 spike 테스트를 거친 뒤 현장 자료로 독립 검증한다. 실제 데이터 확보 없이 최적화가 물리적으로 인증됐다고 표기하지 않는다.

추가 확보 우선순위: (1) 대상 팹 P&ID와 장비별 수요·배출 수질 및 수신 승인표, (2) 실제 설치 막의 SKU/정격/보증 및 농축수 처리 제한, (3) 대만 사례·지정 파일럿의 시간 정렬된 Q/C/P/T/power/CIP 기록, (4) site permit 및 계량기 불확실성, (5) 제품 수질 기준 및 검증용 독립 사건. 모든 해당 자료는 현재 **not found** 또는 요청 전 단계다. 특정 기업 공개 자료에 없는 사실은 가정하지 않았다.

## 8. 최종 권고 — 이 관점이 우리 사례에서 바꾸는 것과 출처

| 변경 사항 | 판정 | 근거 URL |
|---|---|---|
| 장치 회수율과 전·후공정/공장 법정 재이용률, 신수 절감률을 분리 | 채택 | https://www.pub.gov.sg/-/media/PUB/Public/WaterLoop/Water-Conservation/Mandatory-Water-Efficiency-Requirements/PUB-SR-for-Mandatory-Water-Efficiency-Requirements.pdf ; https://www.iso.org/standard/68286.html |
| 배수 출처·성상 분류, 공정 소유자의 목적지별 품질 승인과 측정 시각 기록 | 채택 | https://www.iso.org/standard/73237.html ; https://www.xylem.com/ko-kr/resources/blog-posts/making-waves/liquid-assets-boosting-semiconductor-industry-resilience/ |
| 냉각탑의 농축비/블로다운 및 열 제거량을 독립 상태/서비스로 연결 | 채택 | https://www.iso.org/standard/73239.html ; https://www.iso.org/standard/73245.html ; https://www.energy.gov/cmei/femp/best-management-practice-10-cooling-tower-management |
| 막 요소별 유량·압력·원수·최소 reject 조건과 초기 NaCl 시험점을 별도 profile로 적용 | 조건부 채택, SKU별 실측 필요 | https://membranes.com/wp-content/uploads/2017/02/ESPA2-LD.pdf |
| 정상화 flow/passage/차압, stage별 진단, 세정 및 교체·검사 이벤트 | 채택, 열화 계수 not found | https://store.astm.org/standards/d4516 ; https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf |
| 대만 ROCRS의 공개 원수표, 제품수 전도도·압력·SEC, 오염/세정 이력을 검증 목표에 추가; 설계값 분리 | 채택, 동적 replay 미검증 | https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf |
| 고회수·전처리·실규모 정지 사례를 독립 용량/부하 스트레스 시험으로 사용 | 채택, 경계별 제한 | https://rotec-water.com/project-stories/semiconductor-desalination-pilot-emea/ ; https://www.pub.gov.sg/-/media/Images/Feature/Content-Pages/Resources/R-and-D/Vol_6.pdf ; https://www.vsep.com/pdf/CMP-Case-Study.pdf ; https://www.chandleraz.gov/sites/default/files/2021-22_Adopted_Budget_Book.pdf |
| 공장 외부 방류 기록의 측정 위치, 기간, 허가 한도와 내부 회수 데이터 분리 | 채택 | https://www.epa.gov/eg/electrical-and-electronic-components-effluent-guidelines ; https://echo.epa.gov/tools/data-downloads/icis-npdes-dmr-summary |
| feed spike/reduced rejection에서 종별 실측을 확보하기 전 동적 검증 합격 보류; 품질·수지·처리능력 위반 절감 탈락 | 채택, 실측 replay not found | https://doi.org/10.1016/j.desal.2025.119115 ; https://doi.org/10.1016/j.dwt.2026.101772 ; https://doi.org/10.1016/j.jwpe.2026.109481 ; https://www.water.toray/knowledge/manual/pdf/TorayRO_HandlingManual.pdf |

