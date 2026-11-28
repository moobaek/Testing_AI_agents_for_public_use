---
id: C105-webgpt-practice
question_id: C105
domain: environment-energy
source: webgpt-practice
title: 공장 맵의 공조 에너지와 청정도 절충
origin: platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md — 공조·오염·원가·수율 패널의 공동 평가
---
# C105 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C105 현장 실무 보고서 — 청정 성능을 유지하는 풍량 변경과 팬 에너지의 계측·검수·조달 기준

조사일: 2026-11-29  
대상: 반도체 제조 시뮬레이터의 FFU(Fan Filter Unit), 재순환 공조, 외기 보충 공조 및 공정 배기; 공정별 요구와 공용 유틸리티의 서비스 전달·전력 장부.  
관점: 현장 운영자, 설계·시운전 담당자, 설비 제조사와 구매자, 에너지 성능 검증 담당자. 학술 이론의 재조사가 목적이 아니다.

## 0. 결론 — 현장에서 승인하는 것은 풍량 절감이 아니라 검증된 청정 서비스

**권고: C105에 단일 팬 세제곱 모델 대신 '공급사 운전점 성능표 + 설치 후 시운전 보정 + 필터 상태 + 승인된 청정 서비스 운전 범위 + 실측 전력 장부'를 갖춘 운영 프로파일을 등록한다.** 실무 표준은 팬 선정·설치 후 확인·청정실 운영·에너지 기준선 관리가 서로 다른 작업임을 보여준다. SEMI S23의 장비별 유틸리티 요구량 및 모드 구분과 S6의 배기 안전성은 국소 공정과 시설 경계를 연결하는 근거다. https://www.iso.org/standard/34619.html ; https://www.iso.org/standard/87617.html ; https://www.iso.org/standard/88599.html ; https://www.iso.org/standard/79367.html ; https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment

이번 조사에서 특히 새롭게 확인한 내용은 다음과 같다.

| 발견 | 실무 의미 | 근거 |
|---|---|---|
| ISO 12759-6:2024 FEI의 적용 하한: 정압 기준 공기동력 125 W 초과 또는 풍량 2.0 m³/s 초과 | 소형 FFU에 일반 산업용 팬 에너지 등급을 무조건 요구하지 않는다. 실제 W와 운전점별 EPI가 우선 | https://www.iso.org/standard/83063.html |
| ISO/TR 16219:2024 및 ISO 5802:2001 | 시험 덕트에서 얻은 팬 곡선이 실제 설치 형상을 자동 보증하지 않음 | https://www.iso.org/standard/87617.html ; https://www.iso.org/standard/34619.html |
| TOPWELL DC FFU 1200×750의 동일 풍량 23.6 m³/min, 900/1000/1100 rpm에서 입력 87/119/146 W | 풍량 하나로는 전력 식별 불가. 공급사 차압·전력 곡선을 실제 보정 자료로 사용 가능. 필터 없는 시험임 | https://www.sdel.com.sg/pdf/cleanroom_fan_filter_unit.pdf |
| Terra Universal 2×4 ft HEPA, 120 V, 60 Hz의 세 설정 800/720/590 cfm과 420/380/360 W | 실제 판매 사양의 단계별 풍량·전력은 단순 세제곱 외삽과 크게 다름 | https://www.terrauniversal.com/media/asset-library/W/h/WhisperFlow-Product-Data-and-Submittals-1788-50-Rev19.pdf |
| Camfil Silent Hood H14: 모델별 초기 저항 70/100/145 Pa; 추천 최종 차압은 초기의 2배 | 필터 교체 이벤트와 정격 풍량에서의 차압 비교를 추가할 근거. 모든 HEPA의 보편 교체 규칙은 아님 | https://www.camfil.com/en/products/epa-hepa-and-ulpa-filters/cleanroom-panels/silenthood/silent-hood-_-35143 |
| TSMC 2025년 FFU 효율 개선, 55% → 60% 초과 | 풍량 저감 외에도 동일 서비스에서 장비 효율 개선 가능; 공급사 모델 버전을 관리해야 함 | https://esg.tsmc.com.tw/zh-Hant/articles/374 |
| 공개적으로 다운로드 가능한 동기화된 팬 실측 W·필터 전후 Pa·입경별 방 입자수 원자료 | not found. 제조사 표·산업 사례의 부분 검증과 실제 현장 합격을 분리해야 함 | 아래 제5장 접근성 표 |

**판정: 운영 모델 구조와 계측·검수 계약은 채택 권고. 대상 설비 계수 및 동일 청정도에서의 실측 에너지 절감 보증은 보류.** 실제 공정 배기·청정도·압력·회복 조건을 낮추는 근거로 이 보고서를 단독 사용하지 않는다.

## 1. 기존 총론과의 관계, 조사 방법, 가정

기존 총론을 GitHub 플러그인으로 master 브랜치에서 읽었다. 원본은 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C105/webgpt.md 이며 읽은 blob SHA는 2958baff7a8c1583c66a7227a390bf09a360a161 이다. 원본은 이미 AMCA 201/210, LBNL FFU 실험, Whyte의 입자수지, Loomans의 압력별 실측 반례, Modelica Movers 및 공개 데이터 부족을 다룬다. 본 보고서는 그 결과를 재작성하지 않고 실무 증거를 보충한다. ISO 14644-1/-2/-3/-16 및 IEST FFU 시험은 연결에 필요한 최소 범위만 재인용한다.

검색은 일반 웹 검색으로 ISO/SEMI/AMCA 공식 페이지, Eurovent 업계 권고, 제조사(Envirco, Terra Universal, TOPWELL, Camfil, TSI) 제품·시험 문서, 공장 운영사(TSMC), 정부/시설 에너지 보고, 시운전 사례(B2Q, EECO2, Telstar), 데이터 포털 및 공개 저장소의 cleanroom particle count/fan power/filter differential pressure/data CSV/FFU performance 등으로 진행했다. DOI와 제조사 문서의 실제 공개 페이지/추출 본문을 대조했다. ISO 및 SEMI의 유료 전문은 구매하지 않았다. TOPWELL, Terra 및 Eurovent PDF는 추출 텍스트를 열어 읽었으나 페이지 이미지 조회가 캐시 오류로 실패했다. 따라서 그림의 수치를 눈대중으로 추출하지 않고 명시된 표와 식만 사용했다. 일부 웹페이지는 열기 오류가 나 검색 색인 또는 공식 초록까지만 확인했으며 해당 경우를 아래 명시한다.

가정: 공장 실제 설계도, FFU 일련번호, 필터 계측, 청정등급 및 작업별 요구량은 제공되지 않았다. 방 체적 및 재실 일정의 수치 예시는 본 보고서가 만든 테스트 픽스처다. 반도체 청정실의 일반적인 입자 관리와 전기 팬을 대상으로 하고, 제약 사례는 운영·검수 절차의 참고만 허용한다. 공기 중 개수 농도를 웨이퍼 결함, AMC, 표면 입자, 미생물 기준으로 대체하지 않는다. ISO 14644-1의 범위: https://www.iso.org/standard/14644-1

근거 등급:
- **확립/표준:** 공개 범위에서 확인한 물리 관계, 표준의 적용 대상과 정의.
- **관행/지침:** 권고 절차, 제조사 구매·운영 사양, 시운전 단계. 보편적으로 강제되는 수치 아님.
- **산업 실측·자체 보고:** 공급사 시험 표, 공장 운영사의 자체 보고. 제3자 재현과 동일시하지 않음.
- **추정·잠재량/미확정:** 절감 모델, 연간 환산, 마케팅 표현, 타 장비로의 전이.
- **본 보고서 제안:** 시뮬레이터의 스키마, 비교식, 가정 수치, 검수 허용오차. 표준 의무로 간주하지 않음.
- **not found:** 조사 범위에서 해당 증거를 확인하지 못함. 존재하지 않는다는 주장이 아님.

## 2. (a) 의사결정과 관측 단위: 현장 운영 명세

### 2.1 네 가지 서로 다른 레버

| 레버/조작 단위 | 실제 전달·계측량 | 설정 변경 전 확인할 사항 | 실무 근거 |
|---|---|---|---|
| FFU 풍량 설정 또는 정속/회전수 변경 | Q (m³/s), n (rpm), 유효 전력 W | 유닛 모델, 필터 종류, 차압, 실제 제어 모드 | https://www.envirco-hvac.com/products/index.aspx?prod=MAC10_IQ |
| FFU 대수 및 운전 그룹 변경 | 활성 유닛 수, 구역별 공급·리턴 풍량, 유동 분포 | 비활성 유닛 위치, 제품 노출, 공정별 최소 공급 | https://www.b2qassociates.com/project/semiconductor-manufacturer-clean-rooms |
| 재순환 RCU/AHU 설정, 정압 또는 풍량 리셋 | 실제 분기 풍량, 전체 유효 전력, 댐퍼 개도 | 시운전·밸런싱 결과, 국소 정압, 인접 구역 영향 | https://www.iso.org/standard/34619.html ; https://www.b2qassociates.com/project/semiconductor-manufacturer-clean-rooms |
| MAU/공정 배기 변경 | 외기·배기 풍량, 방 차압, 별도 전력 | 장비 안전배기 최소값, 공정 상태, 열습기 및 보충량 | https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment |

본 보고서 제안 관측 단위는 '공조 제어 그룹/실제 팬 × 방 또는 국소 보호구역 × 시험 구간 × 공정·재실 상태 × 필터 상태'다. 제어 그룹에는 제어 명령 하나로 같이 움직이는 유닛의 ID가 들어간다. 모드 변경은 풍량 설정값의 변화량뿐 아니라 제어기 알고리즘, 최소·최대 제한, 활성 유닛 수를 함께 기록한다.

SEMI S23-1021E2(2021 기술 개정, 2023 편집 수정)의 공개 범위에는 반도체 제조 장비의 에너지·유틸리티·재료 측정, 효율 목표·개선 검증 및 process/idle/rest/sleep 모드가 포함된다. 따라서 공정 모드를 단순히 사람이 있느냐 없느냐로 대체하지 않고 장비 서비스 수요를 별도 태그로 저장하는 것이 타당하다(구현 제안). https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment

### 2.2 의사결정 시점과 사후 자료를 구분

| 시점 | 실제로 입력해야 하는 자료(제안) |
|---|---|
| 설계/조달 | 발주 요구 Q_min, Q_nom, Q_max, 팬 곡선, 필터 사양, 전압·주파수, 제어 모드, 압력 기준면, 허용 설치 조건 |
| 시운전 | 설정과 실제 풍량 편차, RPM, 필터 전후 차압, 외부 정압, 팬/그룹 유효 W, 방압, 위치별 입경별 카운트, 공정 상태 |
| 운영 결정 직전 | 마지막 유효 샘플 시각, 실측 Q·W·Pa·rpm, 필터 이력, 승인된 운전 범위, 현재 공정·재실·문 상태, 계획된 일정, 센서 고장 플래그 |
| 사후 평가 전용 | 실제 미래 입자 농도·공정 이벤트·전력·환경, 시험 합격 여부 및 회복시간 |

ISO 14644-4:2022는 신규 및 수정 설치의 요구→설계→시공→시운전/검증 과정에 적용되고, ISO 14644-5:2025는 운영 통제 프로그램(OCP: 인력, 반입, 청소, 유지관리, 감시)을 다룬다. 각각의 업무에 맞춰 데이터를 구분하는 위 표는 본 보고서의 실무 적용안이다. https://committee.iso.org/standard/14644-4 ; https://www.iso.org/standard/88599.html

### 2.3 장비 수요와 시설 공급의 이중 장부

SEMI S23의 에너지 등가값 접근은 장비가 직접 쓰는 전력과 장비가 요구하는 외부 유틸리티를 같이 보고할 수 있게 한다. 다만 등가 에너지를 시설의 실측 전력 위에 다시 더하면 중복 계상이 된다. https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment

본 보고서 제안:
- 공정 레코드: tool_id, mode, required_cleanliness_profile, min_local_flow, exhaust_required_m3_s, heat_W, moisture_kg_s, source_count_by_size.
- 서비스 레코드: zone_id, utility_id, Q_delivered, local_velocity, C_size, room_pressure, T, RH, constraint_status.
- 시설 계량 레코드: meter_id, boundary_id, unique_fan_group, P_true_W, timestamp, meter_quality, cumulative_kWh.

$$
E_{\mathrm{fan,facility}}=\sum_{j\in \mathcal{M}} E_j,\qquad
\Delta E_i=E_{\mathrm{facility}}(a_i)-E_{\mathrm{facility}}(a_0).
$$

여기서 M은 중복 없는 팬 전력계 경계 집합, a_i는 공정 i의 변경 후 운전, a_0는 기준이다. 두 에너지는 동일 기간 kWh다. 공유 유틸리티의 공정별 증분 비용은 시설 차분으로 계산하고 합계에 또 추가하지 않는다. 회계 배분을 한다면 가중치 합을 1로 고정하고 물리적 한계전력과 구별한다. M&V 경계와 기준선의 일반 원칙: https://www.iso.org/standard/60043.html ; https://www.iso.org/standard/79367.html

공정 배기를 입자수 기반 저감 제어와 혼동하지 않는다. SEMI S6-0618은 시설 배기와 연결되는 반도체 장비의 안전 성능·시험을 대상으로 한다. 장비 안전 최소 배기는 실제 대상 장비의 검증자료에서 획득하며 범용 수치는 not found. https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment

## 3. (b) 현장 실무의 방법과 표준

### 3.1 어떤 표준이 어떤 서류/측정을 책임지는가

| 발행 주체·판본 | 목적과 현장 역할 | 이번 접근 수준/한계 | 출처 |
|---|---|---|---|
| ISO 14644-4:2022 | 개조·신규 방의 설계·시공·시운전 및 검증 | 공식 공개 범위, 전문 유료 | https://committee.iso.org/standard/14644-4 |
| ISO 14644-5:2025 | 운영 통제 프로그램, 관리·유지보수·감시 | 공식 공개 범위, 개별 산업 공정 요건은 범위 밖 | https://www.iso.org/standard/88599.html |
| ISO 14644-1/-2/-3/-16 | 분류, 감시, 시험, 에너지 효율 접근 | 총론 연결용, 공개 범위만 | https://www.iso.org/standard/14644-1 ; https://committee.iso.org/standard/14644-2 ; https://www.iso.org/standard/14644-3 ; https://www.iso.org/standard/66331.html |
| ISO 5801:2017 및 Amd 1:2025; ANSI/AMCA 210 | 표준 시험 유로의 팬 성능 | 판본/공식 범위; 시험 조건 기록 | https://committee.iso.org/committee/51820/x/catalogue/ ; https://www.amca.org/publish/ |
| ISO 5802:2001 및 Amd 1:2015 | 설치 상태 팬 성능 시험, 풍량·압력·회전수·밀도 등 | 공식 범위/공개 목차; 전문 유료 | https://www.iso.org/standard/34619.html ; https://www.iso.org/standard/66364.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A5802%3Aed-1%3Av1%3Aen |
| ISO/TR 16219:2024 | 설치 형상과 시스템 효과에 의한 팬 성능 저하 | 기술보고서의 공식 공개 범위; 형상별 수치는 전문 미확인 | https://www.iso.org/standard/87617.html |
| AMCA 208-18/214-21 및 ISO 12759-6:2024 | 운전점별 FEI와 팬 입력전력 비교 | AMCA 정의·ISO 공개 범위; 소형 유닛 적용 하한 확인 | https://www.amca.org/publish/publications-and-standards/amca-standards/ansi/amca-standard-208-18-calculation-of-the-fan-energy-index.html ; https://www.amca.org/amca-members-area/member-library/amca-standard-214.html ; https://www.iso.org/standard/83063.html |
| IEST-RP-CC036 | FFU 성능 시험 | 총론 연결용 공개 소개 | https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC036 |
| SEMI S23-1021E2 / S6-0618 | 장비 모드별 유틸리티 효율 / 장비 배기 안전 및 시험 | SEMI 공식 초록, 전문 유료 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment |
| Eurovent 4/24–2023 | 실제 풍량, 운영시간, 필터 교체 방식, 효율에 따른 일반 환기용 필터 에너지 평가 | 공개 원문, ISO 16890 기반으로 HEPA/ULPA에 직접 계수 전이 금지 | https://www.eurovent.eu/publications/eurovent-4-24-2023-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-english/ |
| ISO 50006:2023 / ISO 50015:2014 | 에너지 성능지표·기준선 및 M&V | 공식 공개 범위. 청정 방의 자체 점유 체적지표를 표준의 지정 지표로 주장하지 않음 | https://www.iso.org/standard/79367.html ; https://www.iso.org/standard/60043.html |

IEC·VDA·VDI·ASTM·SAE의 문헌 중 위 직접 문제에서 이 표준군에 추가할, 팬 입력 W·필터 자체 차압·입경별 실내 농도를 함께 제공하는 공개 시험표 및 데이터는 not found. 해당 표준군이 무관하거나 존재하지 않는다는 뜻이 아니라 본 조사에서 직접 적용을 검증하지 못했다는 뜻이다.

### 3.2 조달: FEI가 높으면 모든 풍량에서 절약되는가?

AMCA의 Fan Energy Index는 동일 풍량·압력 운전점에서 기준 팬과 실제 팬의 전기입력 비다(AMCA 208-18 §5.1, AMCA 공식 설명). https://www.amca.org/advocate/energy-efficiency-and-system-performance/about-fan-energy-index/ ; https://www.amca.org/assets/resources/public/assets/uploads/AMCA_208-18.pdf

$$
FEI_i=\frac{FEP_{\mathrm{ref},i}}{FEP_{\mathrm{act},i}}
$$

i: 풍량 Q_i(m³/s), 팬 정압 또는 전압(총압) 상승 Δp_i(Pa)으로 정의된 운전점; FEP_ref, FEP_act: 각각 기준·실제 전기입력 W(같은 단위 사용), FEI: 무차원. 여기서 '기준 팬'은 계산 규정의 비교 기준이지 우리 공장 기존 팬의 전력이 아니다. FEI는 전력 절감률 그 자체가 아니며 서로 다른 i의 FEI만으로 기간 에너지를 비교할 수 없다.

**중요한 적용 제한:** ISO 12759-6:2024 공식 초록은 Q×팬 정압이 125 W 초과 또는 Q가 2.0 m³/s 초과인 운전점에 한하여 FEI 계산이 가능하다고 명시한다. 또한 circulating fans 및 air curtains는 범위 밖이다. 순환 공조라는 시스템 명칭만 보고 팬 제품의 표준 분류를 판정해서는 안 된다. AMCA 214-21 공개 소개 역시 다른 장치 내부에 내장된 팬 자체의 시험을 적용 범위에서 구별한다. 작은 FFU의 구매 비교에는 동일 필터·동일 외부 정압·동일 풍량의 실제 전기 W 및 단위 전달 풍량당 W를 먼저 요구한다. https://www.iso.org/standard/83063.html ; https://www.amca.org/amca-members-area/member-library/amca-standard-214.html

### 3.3 장비 성능표와 실제 설치: 팬 곡선의 운전점 결정

본 보고서 제안 최소 모델(기본 물리 관계는 총론과 동일, 여기서는 실제 조달/검수 방식만 규정):

$$
\Delta p_{\rm fan}(Q,n;\theta_{\rm vendor}) =
\Delta p_{\rm path}(Q,L,d;\theta_{\rm site}),
\qquad
P_{\rm wire}(Q,n) = \frac{Q\Delta p_{\rm fan}}{\eta_{\rm wire}}.
$$

Q: 실제 풍량 m³/s, n: RPM, L: 필터 부하 또는 식별 가능한 상태, d: 댐퍼·그룹·제어 모드, θ_vendor: 제품 성능표/전력맵, θ_site: 현장 네트워크 저항·설치 보정 파라미터, Δp: Pa, η_wire: 같은 경계의 전기입력 대비 공기동력 효율(무차원), P_wire: W. 총압 기준인지 정압 기준인지 일치시킨다. 직접 전기입력 표가 있으면 우선 보간하고 위 효율식은 일관성 검사에 사용한다. 보조 부하를 전기계측과 효율 분모에 중복 포함하지 않는다.

ISO 5802 공개 서론은 설치 유로가 시험 표준 유로와 다를 때 입·출구 조건에 의한 성능 차이를 명시한다. ISO/TR 16219:2024도 이러한 효과가 정확한 형상에 의존하므로 제시 결과는 추세 지침임을 밝힌다. 따라서 공급사 곡선만으로 현장 유효 전력을 보증하지 않는다. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A5802%3Aed-1%3Av1%3Aen ; https://www.iso.org/standard/87617.html

설치 보정의 권고:
1. 공급사 곡선에 필터 미포함/포함, 흡입 그릴, 전압/주파수, 제어 프로그램, 시험 기준면을 표시한다.
2. 설치 후 Q와 W의 쌍을 여러 정상 운전점에서 측정한다. 압력 탭을 팬 전후·필터 전후·방/인접방 각각 독립 설치한다.
3. 성능표의 Q/Pa/W에 맞는 범위 안에서 보간하고, 설치 보정 계수를 별도 보관한다. 음의 전력·효율 위반·허용 외삽은 차단한다.
4. 같은 정압과 풍량으로 유지되더라도 전기 효율은 장비별로 다르므로, 모터/팬 교체는 별도 자산 프로파일로 관리한다.

현장 시험/시스템 효과의 근거: https://www.iso.org/standard/34619.html ; https://www.iso.org/standard/87617.html ; https://www.sdel.com.sg/pdf/cleanroom_fan_filter_unit.pdf

Envirco MAC 10 IQ는 EC 모터가 정압과 필터 로딩 변화에 따라 토크·속도를 조정하여 설정 풍량을 유지하는 제품이라고 명시한다. 제조사 제시 범위 250–660 cfm(약 0.118–0.311 m³/s), 90 fpm(약 0.457 m/s)에서 235 W, Modbus RTU·0–10 V·수동 설정 방식. 이 자료는 일정 풍량 운전이 실제 제품 기능임을 보여주지만 전 구간 실측 전력 곡선 및 방 청정성 보증은 아니다. https://www.envirco-hvac.com/products/index.aspx?prod=MAC10_IQ

정속 운전과 일정 풍량 운전은 같은 필터가 막혀도 결과가 다르므로(교점 및 제어 모델에서 도출), 프로파일에 control_mode=speed/constant_flow/static_pressure/group_stage를 추가한다. 일정 풍량 제어에서 공급 능력을 초과하면 Q_actual<Q_set 또는 과부하 플래그를 내보낸다. 모델 한계 설정에 필요한 제조사 곡선이 없는 경우 not found로 표시한다.

### 3.4 필터 상태 및 교체: 실무 에너지 계산

Eurovent AISBL/IVZW/INPA (2023), Eurovent 4/24–2023, 첫 판, Brussels, *Energy consumption evaluation of air filters for general ventilation purposes*, §2는 일반 환기용 필터 저항에 귀속되는 에너지 산정법을 제시한다. 공장 HEPA 직접 검증용은 아니지만, 실사용 풍량/시간/효율 및 교체 방법을 반영하는 운영 모델의 유용한 근거다. https://www.eurovent.eu/wp-content/uploads/eurovent-rec-4-24-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-2023-2.pdf

상수 운전의 필터 저항 기여 전력/에너지(해당 문서 Eq. 1을 단위에 맞춰 표기):

$$
P_f=\frac{Q\Delta p_f}{\eta},
\qquad
E_f=\frac{Q\overline{\Delta p_f}\,t_h}{1000\eta}.
$$

Q: m³/s, Δp_f: 필터 자체 전후 차압 Pa, t_h: h, η: 해당 경계의 효율(무차원), P_f: W, E_f: kWh, 평균 Δp_f는 일정 풍량 조건의 시간 평균. 필터에 귀속한 부분 전력은 이미 팬 전체 W에 포함되므로 시설 합계에 재가산하지 않는다. 실제 제어기나 효율이 달라지면 부분 전력의 근사이며, 교체의 순수 절감은 전체 시스템 재계산으로 구한다.

시간 기반 교체: 부하 시험에서 얻은 먼지 공급량 m_i(g)와 차압 p_i(Pa)의 쌍을 이용해 평균 차압을 가중 적분하는 Eurovent 4/24 §2.1의 개념을 사용한다. 상태 기반 교체에 대한 일반 환기용 권고식(Eq. 3)은 다음과 같다.

$$
\overline{\Delta p_f}=\tfrac23\Delta p_0+\tfrac13\Delta p_{\rm final}.
$$

Δp_0: 초기 저항 Pa, Δp_final: 미리 정의된 최종 저항 Pa. 전체 필터 수명 구간에 대한 권고 근사로, 실제 청정실 로딩곡선이 없다고 HEPA/ULPA에 그대로 채택하지 않는다. 예를 들어 Δp_final=2Δp_0이면 평균은 4Δp_0/3이라는 계산 결과이며 특정 HEPA 측정값이 아니다. Eurovent 문서는 실제 효율 및 운영시간을 모를 경우 일반 환기 비교 기본값 0.5, 6000 h/a를 허용하지만 24시간 연속 공정에 자동 전이하지 않는다. 문서 자체도 표준 시험과 실제 환기 적용의 차이를 경고한다. 동일 출처: https://www.eurovent.eu/wp-content/uploads/eurovent-rec-4-24-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-2023-2.pdf

Camfil Silent Hood H14 모델별 공개 표는 rated airflow에서 초기 차압 70, 100, 145 Pa의 옵션과 추천 교체 차압 2×initial, MD 최대 최종 차압 500 Pa를 제시한다. 검색 색인의 제조사 사양표까지 확인했으며 직접 페이지 열기는 오류가 났다. 최대 허용 차압은 에너지 최적 교체값과 동일하지 않다. 예컨대 MG 초기 70 Pa의 2배는 140 Pa, MX 초기 100 Pa는 200 Pa, MD 초기 145 Pa는 290 Pa로 계산할 수 있지만, 실제 센서 오차·필터 누설·처리량을 반영한 교체 시점은 별도 현장 규정이 필요하다. https://www.camfil.com/en/products/epa-hepa-and-ulpa-filters/cleanroom-panels/silenthood/silent-hood-_-35143

시뮬레이터 상태 제안: 필터 ID, Δp_clean(Q), Δp_loaded(Q), Δp_final 기준, 초기 설치 날짜 및 측정 시각을 보관한다. 사용 필터의 부하 질량을 모를 때 임의 kg를 생성하지 않고 다음 상태지표를 사용한다.

$$
z_f(t)=\frac{\Delta p_f(Q_{\rm ref},t)}{\Delta p_{\rm clean}(Q_{\rm ref})}.
$$

z_f: 무차원, Q_ref: 명시한 동일 기준 풍량(m³/s), Δp: Pa. 기준 풍량 이외에서는 별도 검증된 저항곡선으로 환산한다. 환산 곡선 없이는 not found. 차압을 기준으로 교체할 때에도 누설·필터 손상·공정 위험성에 의한 조기 교체를 막지 않는다. 실제 로딩 질량에 따른 대상 HEPA·ULPA 독립 계수 및 운영 전 기간 곡선: not found.

### 3.5 최소 청정 서비스: 모니터링과 승인된 운전 범위

표준과 실무를 연결하는 권고: 방 전체 목표 등급, 공정 노출 위치의 청정 성능, 압력 계층, 국소 풍속, 회복시간, 온습도 및 안전배기를 각기 검수한다. ISO 14644-4/-5의 설계·운영 구분, ISO 14644-1/-3의 분류/시험 및 SEMI S6의 배기 시험 범위에 근거한다. https://committee.iso.org/standard/14644-4 ; https://www.iso.org/standard/88599.html ; https://www.iso.org/standard/14644-1 ; https://www.iso.org/standard/14644-3 ; https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment

현장 센서 사례: TSI AeroTrak 6310 산업용 원격 입자계는 공급사 공개 사양에 따르면 1 cfm(28.3 L/min), 최대 4 채널, 0.5 µm 포함, ISO 21501-4 적합 교정 및 Modbus 등 출력 인터페이스를 지원한다. 이는 장비 선택 예시이며 우리 공정에 충분한 최소 입경·측정점·샘플량을 정해 주지는 않는다. 제조사 검색 색인 확인, 직접 열기 캐시 오류. https://tsi.com/industrial-manufacturing/products/cleanroom-particle-counters/remote-particle-counters/aerotrak-remote-particle-counter-with-integrated-pump-6310

$$
V_s=q_s t_s,\qquad C_{\ge d}=\frac{N_{\ge d}}{V_s}.
$$

q_s: 샘플 유량 m³/s, t_s: 샘플 시간 s, V_s: 샘플 체적 m³, N_≥d: 입경 d µm 이상 개수, C_≥d: 개/m³. 예: q_s=28.3 L/min, 1 min이면 V_s=0.0283 m³로 1개 관측은 약 35.3개/m³다(산술 예). 입자 0개가 나와도 농도 0을 보증하지 않으므로 원시 개수 및 체적, 센서 범위, 상태를 유지한다. 누적 채널인지 배타 구간인지 제조사 정의를 확인한다. 현장 계측 및 분류 근거: 위 TSI 제품 페이지 및 https://www.iso.org/standard/14644-1

입자 모델은 기존 총론의 입경별 수지를 사용하되, 실무 시운전용으로 다음과 같이 독립 회복계수를 식별하는 간단한 절차를 권고한다(모델 제안).

$$
C_d(t)=C_{\infty,d}+(C_{0,d}-C_{\infty,d})e^{-\lambda_d t},
\quad
\widehat\lambda_d=\frac{1}{t_2-t_1}
\ln\frac{C_d(t_1)-C_{\infty,d}}{C_d(t_2)-C_{\infty,d}}.
$$

C: 동일 위치·입경의 개/m³, t: s, λ_d: s⁻¹, C_∞: 해당 모드의 배경 농도(독립 측정), C_0: 시험 시작 농도. 위 식은 오염원 종료 후 일정 유효 제거율, 일정 배경의 1차 수지 해로서, 양의 로그 인자 및 안정된 시험 조건에서만 사용한다. 실제 작업 중 배출·문 개방·재비산으로 발생이 지속되면 별도의 동적 수지를 적용한다. 일정한 λ의 적용 범위는 방·위치·입경·설정별 회복시험으로 제한한다. 근거: https://www.iso.org/standard/14644-3 ; https://www.iso.org/standard/66331.html ; 총론 참고 https://eprints.gla.ac.uk/121682/

정책 선택은 다음의 제안식으로 표현한다.

$$
a^*=\arg\min_{a\in\mathcal{A}_{\mathrm{qualified}}} E_{\rm fan}(a)
\quad\text{s.t.}\quad
C_{z,d,\ell}(t)\le L_{z,d,\ell,m},\
v_\ell(t)\ge v_{\min,\ell,m},\
\Delta p_{\rm room}\in[\Delta p_{\min},\Delta p_{\max}],\
Q_{\rm ex}\ge Q_{\rm safe},\
t_{\rm recovery}\le t_{\rm approved}.
$$

a: 풍량 설정·팬 대수/제어 방식; A_qualified: 설치 후 승인된 운전점·상태 집합; z: 구역, d: 입경, ℓ: 위치, m: 운전 모드; L: 허용 개/m³; v: 작업면 m/s; Δp_room: 인접 공간 차압 Pa; Q_ex/Q_safe: 실제 및 안전 최소 배기 m³/s; t_recovery/t_approved: 회복시간 s. 온습도·제품 노출·공정별 추가 제약도 등록한다. 이 식은 표준 자체의 최적화 공식이 아니라 여러 표준·현장 규칙을 제약으로 변환한 것이다. 허용치·승인 범위 미등록 또는 센서 결측·고장 시 자동 저감을 보류하고 현장 승인 모드로 복귀한다.

최소 ACH/풍속·일률적인 저감률·입자 경보 마진·복귀 지연에 대한 반도체 전체 공정의 공통 수치: not found. 실무 최적화는 시설·공정이 요구하는 실제 최소 성능을 자산별로 승인하는 것이 핵심이다. ISO 14644-4 공식 범위는 특정 기술 구현을 일률 지정하지 않는다. https://committee.iso.org/standard/14644-4 ; https://www.iso.org/standard/88599.html

## 4. (c) 공개된 현장 수치와 전이 범위

### 4.1 공급사 시험 표 및 실제 운전점

#### A. TOPWELL, Clean Room Fan Filter Unit 카탈로그, DC FFU 1200×750, 인쇄 p.19

발행자: TOPWELL(공급사 문서, 명시 발행연도 not found), SDEL 공개 호스팅. 표는 fan static pressure가 필터를 제외한 유닛, 흡입 그릴 포함임을 표시한다. 공급사가 시험·검증을 설명하나 해당 운전점별 원시계측 기록 및 교정 성적서는 not found. https://www.sdel.com.sg/pdf/cleanroom_fan_filter_unit.pdf

| RPM | 풍속(m/s, 표기값) | 풍량(m³/min) | 팬 정압(mmAq) | Pa 환산 | 전기입력(W) | 공급사 표기 효율 |
|---:|---:|---:|---:|---:|---:|---:|
| 900 | 0.35 | 23.6 | 11.4 | 111.8 | 87 | 51% |
| 1000 | 0.35 | 23.6 | 17 | 166.7 | 119 | 55% |
| 1100 | 0.35 | 23.6 | 21 | 205.9 | 146 | 55% |

Pa 환산에는 1 mmAq≈9.80665 Pa 사용. 풍량은 23.6/60=0.393333 m³/s. Q×Δp/P 계산으로 효율 약 50.5%, 55.1%, 55.5%를 얻으며 표기와 반올림 수준에서 대응한다. 전기입력은 87→146 W(약 67.8% 증가)인데 실제 풍량은 동일하다. 이 자료의 정압은 필터 차압 자체가 아니다. 로딩이 이만큼 변했다고 가정하지 말 것.

여기에서 정압 기준 공기동력은 약 44.0, 65.6, 81.0 W이고 Q<2 m³/s이므로 ISO 12759-6의 공식 적용 하한을 모두 충족하지 못한다. 따라서 이 운전점에는 ISO FEI 대신 실측 W 및 단위 풍량당 W를 기록하는 것이 합리적이다. https://www.iso.org/standard/83063.html

#### B. Terra Universal, WhisperFlow FFU Product Data & Submittal Sheet, Doc 1788-50, Rev.5.3, 인쇄 p.2

공급사 공개 표의 2×4 ft 표준 HEPA, 120 V/60 Hz와 동일 크기 ULPA, 그리고 208–230/240 V의 전력행을 비교한다. 문서는 ANSI/AMCA 210-07 및 ANSI/ASHRAE 51-07 시험을 언급하며, 이 표의 현장 설치 후 성능·필터 부하 원자료는 제공하지 않는다. 문서명/URL의 Rev19와 인쇄 Rev.5.3가 다르므로 데이터 버전에는 양쪽을 기록한다. https://www.terrauniversal.com/media/asset-library/W/h/WhisperFlow-Product-Data-and-Submittals-1788-50-Rev19.pdf

| 필터·전기 조건 | High cfm / W | Medium cfm / W | Low cfm / W |
|---|---:|---:|---:|
| HEPA, 120 V/60 Hz | 800 / 420 | 720 / 380 | 590 / 360 |
| ULPA, 120 V/60 Hz | 660 / 440 | 640 / 425 | 580 / 415 |
| HEPA, 208–230/240 V, 표기 60/50 Hz | 풍량 별도 미구분 / 380 | 풍량 별도 미구분 / 310 | 풍량 별도 미구분 / 240 |

전기 조건의 표기가 다르면 풍량도 같다고 단정할 수 없으므로 마지막 행에는 임의 cfm을 붙이지 않았다. HEPA 120 V의 High→Low는 표기 풍량 26.25% 감소, 전기입력 14.29% 감소다. 동일 외부 저항·필터 부하·실내 청정 조건의 대조 실험은 아니다. ULPA의 경우 같은 Low 설정에서도 HEPA와 전달 서비스/전력 값이 다르므로 필터 선택이 모델 변수여야 한다.

단위 풍량당 전력의 정의 및 환산:
$$
SFP=P_{\rm wire}/Q,\qquad
e_{\rm delivered}=\frac{P_{\rm wire}}{3.6\times10^6 Q}.
$$
P: W, Q: m³/s, SFP: W/(m³/s) 또는 Pa 상당량, e_delivered: kWh/전달 m³. 1 cfm≈0.00047194745 m³/s. HEPA 120 V High의 Q≈0.37756 m³/s, SFP≈1112 W/(m³/s), e_delivered≈0.000309 kWh/m³. Low의 Q≈0.27845 m³/s, SFP≈1293 W/(m³/s), e_delivered≈0.000359 kWh/m³. 즉 전체 W 감소와 전달 공기당 에너지 개선은 같은 뜻이 아니다(위 공급사 표에서 도출). 이 값은 방 체적당 원단위가 아니다.

#### C. 필터 조달 수치 및 현장 전이

Camfil Silent Hood H14 검색 색인에서 확인한 동일 치수 610×610×135 mm 계열의 사양은 MD/MX/MG 각각 정격 차압 145/100/70 Pa, 정격 유량 605 m³/h로 표시된다(해당 모델행 기준). H14 및 필터별 ISO 29463 시험 프로토콜을 언급한다. 단, 필터 연결 구조와 모델이 다르므로 이 수치만으로 동일 FFU에 물리적으로 장착 가능하다고 단정하지 않는다. https://www.camfil.com/en/products/epa-hepa-and-ulpa-filters/cleanroom-panels/silenthood/silent-hood-_-35143

정격 Q=605/3600≈0.1681 m³/s와 가상의 η_wire=0.50를 고정하면, 초기 145 Pa 대비 70 Pa의 필터 저항 기여 입력 차이는 Q×75/0.5≈25.2 W다. 이 값은 **공급사 저항값과 임의 효율 가정으로 산출한 부분 전력 예시**로, 두 실장 FFU의 계측 전력차가 아니다. 필터 외부 저항과 제어 반응까지 바뀌면 차이가 달라질 수 있다. 근거: https://www.camfil.com/en/products/epa-hepa-and-ulpa-filters/cleanroom-panels/silenthood/silent-hood-_-35143 ; https://www.eurovent.eu/publications/eurovent-4-24-2023-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-english/

### 4.2 공장 및 운영사에서 실제로 보고하는 수치

| 자료/저자·연도·발표처 | 수치와 분모 | 근거의 성격·전이 제한 | 원문 URL |
|---|---|---|---|
| Hu, S.-C.; Wu, J.-S.; Chan, D.Y.-L.; Hsu, R.T.-C.; Lee, J.C.-C. (2008), Energy and Buildings 40(9), 1765–1770 | 8인치 DRAM fab의 재순환 0.00018, MAU 0.0042, 일반배기 0.0007 kWh/m³; 7,270 FFU, 정압 153 Pa, 효율 약 30% 보고; 1시간 감시에서 5 s 샘플 | 실제 시설 감시 자료 기반 연구. 전달 공기 m³ 기준 시스템 지표; MAU 포함 하위 장부를 순수 팬 W로 단정 금지. 2008년 대상 공장 한정. 공개 초록/본문 미리보기 확인, 전문 접근 오류 | https://doi.org/10.1016/j.enbuild.2008.03.006 ; https://www.sciencedirect.com/science/article/abs/pii/S0378778808000662 ; https://ntut.elsevierpure.com/en/publications/power-consumption-benchmark-for-a-semiconductor-cleanroom-facilit/ |
| TSMC, 林易增·曾宏毅·黃偉強·許誌修(Y.T. Lin, H.Y. Tseng, Wei-Chiang Huang, C.H. Hsu), 2025-09-26, 공식 ESG 사례 | 운전 효율 55%→60% 초과, 팬 크기 및 운전 요구 유지, 블레이드 지름 400→448 mm, 5개 fab phase에 약 44,000대 도입. 중국어 원문은 단일 fab 연간 평균 156萬度電=1,560,000 kWh 절감, 805 tCO₂e | 운영사 자체 실측 보고. 풍량 저감이 아니라 설계 개선. 영문판 절감 수치와 원문 불일치(아래). 개별 팬 W·시간·입자수 원자료 not found | https://esg.tsmc.com.tw/zh-Hant/articles/374 ; https://esg.tsmc.com.tw/en-US/articles/374 |
| B2Q Associates, Semiconductor Manufacturer Clean Rooms, Massachusetts, 기업 프로젝트 사례(발행연도 not found) | 청정실 Class 10,000~10 표기, 전체 프로젝트 연간 계산 절감 2.0 million kWh 초과 및 50,000 therms | 전력계·밸런싱·입자·재실 자료로 설계, 실제 리턴 입자센서로 범위 내 리셋. 사무실/냉방·기타 조치도 포함한 프로젝트 절감값이며 FFU 팬만의 실측값이 아님 | https://www.b2qassociates.com/project/semiconductor-manufacturer-clean-rooms |
| EECO2, BFS filling room air change rate reduction, Cleanroom Technology, 2014-02-25 | 8개 방 중 4개 시험 후 확대; 연간 455,000 kWh 절감 보고 | 기존 Grade A 수준 설계에서 Grade C 요구로 조정 및 AHU 개선이 함께 있었다. 동일 초기 서비스에서 풍량만 변경한 대조 실측이 아님 | https://cleanroomtechnology.com/bfs-filling-room-air-change-rate-reduction-case-study-185956 |
| Gerard López Cabrera (Telstar), 2025-06-26, Cleanroom Technology, Venair SmartCR | 상업 단계 30%, 상세설계 35% 절감 추정 | 인라인 입자계로 급기 제어, Grade C. 두 수치는 설계 예측이고 최종 실적은 유료 본문에서 확인해야 함. 최종 계측 절감 not found | https://www.cleanroomtechnology.com/impact-reducing-airflow-cleanroom-particle-counting |
| U.S. DOE FEMP, 2025 FEDS Spotlight Honorees, 2026-05-20 시상; NASA GSFC Zao Huang 및 Hector Dietsch | 2025 시험에서 연간 약 USD 350,000 잠재 에너지 비용 절감 | 무재실/저활용 청정실 팬 속도 setback. 비용 잠재치이지 kWh나 동일 청정도 실측 공개값이 아님 | https://www.energy.gov/cmei/femp/2025-feds-spotlight-honorees |

TSMC 자료의 언어판 차이는 연구 라이브러리 데이터 품질에 중요하다. 중국어 원문은 156萬度電(156만 kWh)이라고 쓰지만 영문판은 156 kilowatt-hours라고 표기한다. 두 문서는 같은 날짜·저자·프로젝트이며 효율 수치 및 CO₂e 수치는 같다. 이 보고서는 명시적인 중국어 원문의 156만 kWh/fab·year를 우선 기록하고 번역 충돌 플래그를 부여한다. 독립 계량 원자료는 not found이므로 이 값을 우리 팬 모델의 정답으로 사용하지 않는다. 또 제목의 '60% Efficiency Gain'을 60% 상대 절감으로 읽지 않는다. 본문은 효율 수준 60% 초과라는 뜻이다. 같은 공기동력에서 효율 0.55→0.60만 가정한 입력전력비는 0.55/0.60=0.9167이고 약 8.33% 절감이다(산술 예; 60% 초과의 정확한 실제 값 아님). https://esg.tsmc.com.tw/zh-Hant/articles/374 ; https://esg.tsmc.com.tw/en-US/articles/374

### 4.3 전이 승인 기준: 무엇을 그대로 쓰고 무엇을 다시 측정하는가

| 수치 유형 | 전이 가능한 대상 | 반드시 확인하거나 재계측할 것 |
|---|---|---|
| 표준의 FEI 정의, 압력·전력 단위 | 동일 적용 대상 및 기준면의 모든 모델 | FEI 적용 하한 및 팬 유형 |
| 공급사 곡선 Q-Pa-W | 동일 모델·팬/필터 조합·전기 조건, 시험 범위 안의 보간 | 설치 효과, 실제 전압/주파수, 필터 상태, 제어기 버전 |
| 필터 교체 추천 차압 | 특정 모델의 공급사 지정 운전 조건 | 정격 풍량 환산, 누설/손상, 현장 오염원, 안전 요구 |
| 공장 단위 풍량당 kWh | 비슷한 공조 구성의 규모 검토와 sanity check | 공장별 계측 경계, 계절, 공정, 공조 종류, 열습도/배기 |
| 공급사·운영사 절감률 | 후보 레버 선정 | 기준선·작업량·등급·측정기간·분모·비교 설정; 자체 데이터 필요 |

근거: https://www.iso.org/standard/83063.html ; https://www.iso.org/standard/87617.html ; https://www.sdel.com.sg/pdf/cleanroom_fan_filter_unit.pdf ; https://www.camfil.com/en/products/epa-hepa-and-ulpa-filters/cleanroom-panels/silenthood/silent-hood-_-35143 ; https://www.iso.org/standard/79367.html ; https://doi.org/10.1016/j.enbuild.2008.03.006

## 5. (d) 공개 검증 자료: 다운로드할 수 있는 것과 실제 빠져 있는 것

검증 요구는 동일 설비/방, 동일 타임스탬프, 설정 변경 전후의 (1) 실제 유효 팬 전력 W, (2) 필터 자체 전후 차압 Pa, (3) 입경별 방 개수 농도 또는 원시 개수와 샘플 체적이다. 추가로 Q/RPM/제어 상태, 공간 체적, 위치·공정·재실 상태가 있어야 조건을 맞출 수 있다.

| 자료 | 팬 W | 필터 자체 차압 | 입경별 방 개수 | 접근 조건·활용/제한 |
|---|---|---|---|---|
| TOPWELL PDF | 입력 W 운전점 표 | 없음(필터 미장착 팬 정압) | 없음 | 공개 PDF; 명시 오픈 데이터 라이선스 not found. 숫자 표로 부분 모델 시험. https://www.sdel.com.sg/pdf/cleanroom_fan_filter_unit.pdf |
| Terra WhisperFlow PDF | W, 풍량 표 | 동기 측정 not found | 없음 | 공개 PDF; 문서 재배포 권한 not found. 제품 사양에 한정. https://www.terrauniversal.com/media/asset-library/W/h/WhisperFlow-Product-Data-and-Submittals-1788-50-Rev19.pdf |
| Camfil Silent Hood | 없음 | 초기/추천 최종 차압 사양 | 없음 | 공개 제품 표 색인, 다운로드·개별 시험 protocol 실물 not found; 독립 원자료 아님. https://www.camfil.com/en/products/epa-hepa-and-ulpa-filters/cleanroom-panels/silenthood/silent-hood-_-35143 |
| Hu 등 2008 | 시설 감시 기반 집계 지표 | 일부 팬 정압(필터 전후 구분 불가) | 동기 원시값 not found | 공식 초록/미리보기 공개, 전문 구매/기관 접근; FMS 원시 파일 및 라이선스 not found. https://www.sciencedirect.com/science/article/abs/pii/S0378778808000662 |
| B2Q | 전력계를 사용했다고 명시 | not found | 입자 측정 사용했으나 크기별 원자료 not found | 공개 프로젝트 요약, 발주자 이름/자료·라이선스 not found. https://www.b2qassociates.com/project/semiconductor-manufacturer-clean-rooms |
| TSMC | 전력 절감 집계 | not found | not found | 공개 ESG 기사, 저작권 명시. 운전점 원자료 not found. https://esg.tsmc.com.tw/zh-Hant/articles/374 |
| Telstar/Venair | 설계 추정 및 제어 사례 | not found | 인라인 카운터 사용, 원자료 not found | 공개 일부, 전문 구독. 최종 실적 검증 not found. https://www.cleanroomtechnology.com/impact-reducing-airflow-cleanroom-particle-counting |
| University of Southampton (2022), Portable clean room, UFM Data Portal | 없음 | 없음 | CFD 농도·유속·환기량, 센서 실측과 구분 | 데이터 요청형, 라이선스 not stated, 공개 직접 다운로드 보장 안 됨. https://www.urbanfluidmechanics.org/data-portal/portable-clean-room/ |
| Moqlero/Parmess reporting service | 없음 | 통합 시계열 not found | 입자분류·회복 등 보고서 양식 | 웹의 예시는 데모라고 명시. 실제 공장 관측치로 금지. https://www.clean-room.net/reports?lang=en |
| Carrillo, Mendeley Data v3, 2026-09-08(총론에도 등장) | 없음 | not found | CFU/m³ 생물학적 개수이지 입경별 비생물 입자 카운트 아님 | CC BY 4.0; 공개 자료의 분모가 달라 탈락. https://data.mendeley.com/datasets/d8wsvcm4sn/3 |

Eurovent 4/24 원문은 출처를 명시하면 일반적으로 재현을 허용하는 저작권 안내를 제공하지만 제3자 소유 자료는 별도 허락이 필요하다. 이는 실제 공장의 원자료 라이선스가 아니다. https://www.eurovent.eu/wp-content/uploads/eurovent-rec-4-24-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-2023-2.pdf

결론: 요구된 세 계측 종류를 함께 보유하고 자유롭게 검증할 수 있는 공개 원자료는 **not found**. 전력 실측 원시 데이터와 공급사 정격표의 구분, 필터 정압과 방/팬 정압의 구분, 입자 개수와 질량·CFU의 구분을 유지한다. 아래 재현은 공개 숫자 표를 통한 부분 반증 및 조건부 원단위 계산이지 완전한 실증이 아니다.

## 6. (e) 재현 가능한 비교: 점유 체적당 청정 서비스 비용

### 6.1 지표의 정의 및 분모 고정

ISO 50006:2023은 에너지 성능지표와 기준선의 설정·유지 및 개선 입증을, ISO 50015:2014는 조직/구성요소의 M&V 원칙을 다룬다. 본 보고서의 점유 체적 원단위는 이 원칙에 맞춘 **프로젝트 정의**이며 해당 표준이 청정실에 의무화한 특정 지표가 아니다. https://www.iso.org/standard/79367.html ; https://www.iso.org/standard/60043.html

$$
E=\sum_k\frac{P_k\Delta t_k}{3.6\cdot10^6},\qquad
H_V=\sum_{z,k} V_z\,o_{z,k}\,\Delta t_{k,h},\qquad
I_{\rm occ}=\frac{E_{\rm period}}{H_V}.
$$

P_k: 중복 없이 합산된 팬 전기입력 W, Δt_k: 초, Δt_k,h: 시간 h, V_z: 사전에 고정한 관리 대상 방/구역 체적 m³, o_z,k: 동일 정의의 점유/서비스 필요 플래그 0/1, H_V: m³·h, I_occ: kWh/(m³·h). 분자의 E_period에는 점유 외 setback 및 재가동 에너지까지 포함한다. 동일 관측 기간의 비교에서 V, o 및 생산량/노출 상태를 후보가 바꾸지 못하도록 고정한다. H_V=0이면 이 지표는 정의하지 않는다. 별도로 E_period/ΣV_z(kWh/m³/기간)와 e_delivered(kWh/전달 공기 m³)를 보고한다. 다수 공유 유틸리티의 분모에서 중복된 방 체적을 합산하지 않는다.

청정도는 '같은 등급 이름'만으로 매칭하지 않는다. 제안 matched-service contract:
- 기준과 후보의 작업량, 제품 노출 시각, 방·작업면 위치, 방 체적, 공정/재실, 외부 오염 및 초기 필터 상태를 짝지음.
- 승인된 입경별 농도 상한, 위치별 성능, 회복시간, 방압·온습도·국소 풍속·배기 요구를 모두 만족. 평균값만 낮고 피크를 넘으면 실패.
- 기준보다 입경·위치별 상한 초과 비율/시간이 승인된 비열등 한계를 넘지 않고, 의도된 공정 서비스가 동일할 것. 승인 한계는 현장 사전 정의이며 공통 수치 not found.
- 차압 센서·전력계·입자계의 교정 상태, 결측 처리, 측정 불확실성을 저장.

근거: https://www.iso.org/standard/14644-1 ; https://www.iso.org/standard/14644-3 ; https://www.iso.org/standard/88599.html ; https://www.iso.org/standard/60043.html ; https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment

### 6.2 공개 수치에 대한 장비 수준 보류 비교 1 — 압력 상태 식별

TOPWELL 1200×750의 900 rpm·1000 rpm을 보정에 사용하고 1100 rpm을 보류한다. 모두 Q=23.6 m³/min. 출력 목표는 전기 W. 실제 자료는 공급사 표이며 방의 실측 청정도는 없다. https://www.sdel.com.sg/pdf/cleanroom_fan_filter_unit.pdf

모델 A0: 풍량만의 함수, 기준 87 W. 보류 Q 동일하므로 87 W 예측, 관측 146 W, 절대 상대오차 59/146=40.41%.

모델 A1: 압력과 W의 국소 선형 관계(보정 두 점만 사용; 단위 mmAq).
$$
\widehat P(p)=87+\frac{119-87}{17-11.4}(p-11.4).
$$

p=21 mmAq에서 예측 141.857 W, 관측 146 W, 절대 상대오차 약 2.84%. 이 식은 주어진 동일 Q에서의 압력·전력 상관 보간/짧은 외삽일 뿐 필터 로딩의 동역학이나 일반 팬 곡선이 아니다. 보류점은 보정 구간보다 높은 압력으로 외삽이므로 실제 운영 후보 승인에는 사용할 수 없다. 알려진 카탈로그의 행을 사후 분할한 사례이며 진정한 블라인드 독립 검증이 아니다.

### 6.3 공개 수치에 대한 장비 수준 보류 비교 2 — 설정 변경

Terra HEPA 120 V/60 Hz의 High(800 cfm, 420 W)를 기준, Medium(720 cfm, 380 W)을 보정, Low(590 cfm, 360 W)를 보류한다. 원자료: https://www.terrauniversal.com/media/asset-library/W/h/WhisperFlow-Product-Data-and-Submittals-1788-50-Rev19.pdf

모델 B0(기준 상사법칙): P=420(Q/800)^3. 보류 예측 약 168.5 W, 관측 360 W, 약 53.2% 과소 추정. 이 모델은 전기입력의 일정 효율·유사 운전점 가정을 충족하지 못했을 수 있다.

모델 B1(단순 선형): P=20+0.5Q, Q는 cfm, 20 W, 기울기 0.5 W/cfm. 보류 예측 315 W, 관측 360 W, 상대오차 12.5%. 두 점의 회귀 계수를 모터 고정손실 등 실제 물리량으로 해석하지 않는다.

모델 B2(실무 권고): 해당 필터/전기 조건의 제조사 단계별 W/Q 표 + 설치 보정 및 필터 차압 + 승인 운전 범위. 보류 행을 공개 사양으로 가져오면 360 W를 그대로 조회할 수 있으나 이는 예측 성공이 아닌 사양 조회다. 설치된 다른 필터 상태에서의 독립 예측 정확도는 not found.

### 6.4 점유 체적 원단위: 재현용 조건부 테스트 픽스처

본 보고서가 임의로 선택한 시뮬레이터 테스트 가정: 10개의 동일 Terra 2×4 HEPA 120 V FFU, 방 체적 V=1000 m³, 1일 24 h, 점유 8 h, 비점유 16 h. 기준은 하루 내내 High, 후보는 점유 High/비점유 Medium 또는 Low다. 팬 그룹 전력만 계산하고 다른 시설·열·습도 전력은 포함하지 않는다. 이 픽스처의 체적·대수·일정은 실측값이 아니다. 전력 입력의 출처는 https://www.terrauniversal.com/media/asset-library/W/h/WhisperFlow-Product-Data-and-Submittals-1788-50-Rev19.pdf 이다.

$$
H_V=1000\cdot8=8000\ \mathrm{m^3h},
\quad E_B=\frac{10\cdot420\cdot24}{1000}=100.8\ \mathrm{kWh},
$$
$$
E_M=\frac{10(420\cdot8+380\cdot16)}{1000}=94.4\ \mathrm{kWh},
\quad E_L=\frac{10(420\cdot8+360\cdot16)}{1000}=91.2\ \mathrm{kWh}.
$$

| 조건(가정) | 팬 kWh/일 | kWh/(점유 m³·h) | kWh/m³/일 | 기준 대비 팬 절감 |
|---|---:|---:|---:|---:|
| 기준 High 24 h | 100.8 | 0.01260 | 0.1008 | 0% |
| Medium 저감(보정 사용) | 94.4 | 0.01180 | 0.0944 | 6.35% |
| Low 저감(보류 사양으로 계산) | 91.2 | 0.01140 | 0.0912 | 9.52% |

**이 표는 matched cleanliness를 조건으로 한 산술 비교다.** 모든 상태의 청정도·회복 성능이 동일 서비스 합격인 경우에만 원단위를 비교하도록 한 예시다. 실제 방에서 Low가 가능한지, 8 h 시작 전 회복에 필요한 시간/전력이 얼마인지, 국소 입자 성능이 유지되는지는 not found. 실제 점유 전에 복귀 시간이 추가될 경우 Low 시간에서 차감하여 에너지를 재계산한다. 따라서 이 예시를 현장 실측 절감률로 사용할 수 없다.

보류 Low를 B0의 세제곱으로 대신하면 E≈60.56 kWh/일, I≈0.00757 kWh/(m³·h)로 사양 기반 91.2 kWh 대비 크게 낮다. B1의 선형 예측으로는 84.0 kWh, I=0.01050으로 7.89% 낮다. 전력 모델의 오류가 에너지 사업성 판단까지 전파되는 테스트다.

다음 파이썬 코드는 두 부분 비교와 원단위를 외부 라이브러리 없이 재현한다. 데이터 원본은 TOPWELL p.19, Terra p.2: https://www.sdel.com.sg/pdf/cleanroom_fan_filter_unit.pdf ; https://www.terrauniversal.com/media/asset-library/W/h/WhisperFlow-Product-Data-and-Submittals-1788-50-Rev19.pdf

~~~python
# Manufacturer table values, not raw field telemetry.
# TOPWELL: fixed 23.6 m3/min, fan static pressure without filter.
q_top = 23.6/60
top = [(11.4,87),(17,119),(21,146)]
p0,w0 = top[0]
p1,w1 = top[1]
p_hold,w_hold = top[2]
w_pressure = w0 + (w1-w0)/(p1-p0)*(p_hold-p0)
print("TOPWELL pressure model:", w_pressure,
      "relative abs error", abs(w_pressure-w_hold)/w_hold)
print("TOPWELL Q-only error:", abs(w0-w_hold)/w_hold)
for p,w in top:
    print("air power W and static wire-air ratio:",
          q_top*p*9.80665, q_top*p*9.80665/w)

# Terra 120 V, 60 Hz, 2x4 HEPA
QH, PH = 800.,420.
QM, PM = 720.,380.
QL, PL = 590.,360.
pred_cubic = PH*(QL/QH)**3
slope = (PH-PM)/(QH-QM)
pred_linear = PH+slope*(QL-QH)
V, n, h_occ, h_low = 1000.,10,8.,16.
def energy(p_off):
    return n*(PH*h_occ+p_off*h_low)/1000
base = energy(PH)
for name,p in [('base',PH),('medium',PM),('held_low_spec',PL),
               ('held_low_cubic',pred_cubic),
               ('held_low_linear',pred_linear)]:
    e=energy(p)
    print(name, round(p,4), round(e,4), round(e/(V*h_occ),6),
          round(e/V,6), round(100*(1-e/base),3))
for name,p in [('cubic',pred_cubic),('linear',pred_linear)]:
    print(name, "holdout power relative abs error", abs(p-PL)/PL)
~~~

### 6.5 실제 시설에서 시행할 검증 계약(제안)

표준·벤더 자료만으로 matched cleanliness 실측을 채우지 못했으므로 대상 설비의 시운전 데이터 확보가 필요하다.

| 시험 단계 | 기준/변경 및 보류 설계 | 관측/판정 |
|---|---|---|
| FAT(공장 인수시험) 또는 공급사 성능표 수령 | 동일 FFU/필터 유형, 서로 다른 풍량·정압·전기 조건 | Q, fan Δp, true W, rpm, filter included flag; 시험 영역/측정 불확실성 |
| SAT(설치 후 인수시험)/밸런싱 | 동일 승인 방, 최소/정격/최대 설정; clean 및 사용 필터를 포함 | Q/RPM/W, 필터 차압·팬 차압·방압 각각, 작업 위치 풍속·입자 농도 |
| 운전 기준 B | 기존 승인 일정과 실제 작업 상태; 공용 팬 경계 | 계측 E, 입경별 개수, 샘플체적, 위치·시간·실제 공정 |
| 후보 A | 동일 서비스 요구 아래 풍량 setback 또는 그룹 제어 | 청정 조건과 에너지 모두 비교; 불합격이면 안전 모드 복귀 |
| 독립 보류 H | 다른 시험일/로딩 구간/동일 모델의 다른 유닛 또는 독립 작업조; 사전에 고정 | 데이터 누출 금지, 예측/실측의 W와 누적 E, 제약 통과 및 위치별 피크 |
| 장기 M&V | 승인된 후보에 한하여 일정 및 필터 교체·계절 보정 | 기간 kWh, 점유 체적시간, 에너지 기준선, 실제 공정 서비스 차이 |

FAT/SAT라는 명칭 및 표의 구체적 절차는 본 보고서의 검수 서류 제안이며 ISO의 명시된 서식이라고 주장하지 않는다. 실무 근거: ISO 14644-4 요구~시운전 과정, ISO 5802 현장 팬 시험, ISO 50006 기준선, ISO 50015 측정·검증, B2Q의 밸런싱 및 입자 측정 사례. https://committee.iso.org/standard/14644-4 ; https://www.iso.org/standard/34619.html ; https://www.iso.org/standard/79367.html ; https://www.iso.org/standard/60043.html ; https://www.b2qassociates.com/project/semiconductor-manufacturer-clean-rooms

전력/에너지 오차는 프로젝트 초기 계약 예시로 다음을 사용한다(허용치 10%는 임시 선택, 표준 아님).
$$
NMAE_P=\frac{\sum_k |\widehat P_k-P_k|\Delta t_k}{\sum_k P_k\Delta t_k},
\quad
RE_E=\frac{|\widehat E-E|}{E}.
$$
P는 W, E는 kWh, Δt는 s(양변 같은 단위), 오차는 무차원. 분모가 0인 정지 사례는 절대 W 또는 kWh 오차로 별도 평가한다. 보류에서 NMAE_P>0.10 또는 RE_E>0.10이면 검증 범위에서 실패 처리하고 계측 오차·장비 특성을 다시 분석한다. 합격 기준은 시험 전 실제 목적과 불확실성에 맞게 확정해야 한다.

비교 정책의 절감률은 1-E_A/E_B이고, I_occ 및 보정된 작업량은 같은 비교 쌍에서 함께 보고한다. 기간·기준선 정상화는 ISO 50006 및 ISO 50015의 일반 원칙에 연결하되, 이 보고서는 IPMVP/ISO 전문의 특정 옵션 준수 인증을 주장하지 않는다. https://www.iso.org/standard/79367.html ; https://www.iso.org/standard/60043.html

**무효화 조건:** (i) 설치 후 동일 풍량에서도 필터·압력·제어 상태에 따른 W 차이를 놓치거나 보류 오차 한계 초과, (ii) 입자수 상한·국소 풍속·방압·회복시간·배기 중 하나라도 승인 조건 위반, (iii) 공정 서비스가 동일하지 않거나 적합한 동일 청정성에서 절감이 재현되지 않음, (iv) 검증되지 않은 외삽/누설·센서 오류에서 저감이 실행됨. (i)는 전력 모델 실패, (ii)~(iv)는 운영 정책 실패이며 둘을 구별한다. 청정도 불합격 구간을 사후 제외하여 에너지 원단위를 좋게 만드는 것을 금지한다. 측정 불확실성을 고려해 절감이 0과 구별되지 않을 경우 경제적 채택 보류. 공개된 완전한 매칭 현장 데이터가 없으므로 실제 보류 시험의 결과는 not found.

## 7. 우리 공통 물리 엔진/TAKT에 등록할 실무 프로파일

### 7.1 자산 및 검수 자료의 상태 소유권

| 모듈/데이터 계약(제안) | 핵심 필드 | 실제 승인 자료 |
|---|---|---|
| FanAssetProfile | vendor/model/serial, voltage_hz, filter_included, pressure_basis, performance_curve, input_power_map, control_mode, valid_range, source_url, revision | 공급사 성능표 및 동일 구성의 시험 |
| InstalledAirNetwork | fan_id, duct/plenum/zone links, installed_correction, measured_balancing, actual flow, shared group | SAT/밸런싱 및 현장 시험 |
| FilterLifecycle | filter_id, media, clean_curve, actual_dp, ref_flow, change_threshold, replacement_event, integrity_state | 차압 시험, 교체 전후 기록, 필터 검수 |
| ProcessServiceContract | tool_mode, min_exhaust, local velocity, particle_size_limit, thermal/humidity requirements, protected_location | 공정/장비 안전 및 환경 승인 |
| ZoneMonitor | particle_raw_count, threshold_um, sample_volume_m3, sample_start/end, location, calibration, room_pressure, quality_flag | 입자계/환경 기록 |
| EnergyMeterLedger | meter_id, boundary, unique fan group, true_W, energy_kWh, uncertainty, allocation_only flag | 전력계 및 적산값 |
| QualifiedOperatingEnvelope | allowed settings/occupancy/product states, recovery test, restrictions, evidence_version, approval | 승인 검수 결과, 실패 상태 |
| M&VExperiment | baseline, candidate, holdout_id, workload, matched_service, timestamps, frozen_model, tolerance, verdict | 검증 계약과 결과 |

표는 제안 스키마이며 데이터 타입·필드는 프로젝트 선택이다. 근거: https://www.iso.org/standard/34619.html ; https://www.iso.org/standard/87617.html ; https://www.iso.org/standard/88599.html ; https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://www.iso.org/standard/60043.html

기존 공통 엔진이 유체 네트워크 및 상태 저장/복구를 관리한다는 프로젝트 브리프에 맞춘 구현 결정: 팬·공기 네트워크를 공동 유틸리티 요소로 유지하고, 공정 어댑터에서 서비스 요구와 발생량을 제공한다. 각 스냅샷에 filter_state, control_mode, 활성 팬 집합, 센서 마지막 유효 샘플 및 에너지 적산을 포함한다. 실제 대상 코드의 통합 여부는 not found이며 구현은 이 보고서의 범위 밖이다.

### 7.2 구현 우선순위

P0: 제조사별 Q-Pa-W 운전점 표와 시험 경계를 자산화하고, 설치 후 동기 계측에서 풍량/전력/필터 차압/입경·위치별 카운트를 함께 저장한다. 값이 없으면 가상의 표준값을 넣지 말고 not found 또는 가정으로 명시한다. 제조사 표가 동일 장비를 설명하지 않으면 검증용 사례로만 사용한다.

P1: 모드별 제어 능력과 최소 서비스를 정의하고, 센서 실패·필터 누설·설정 미달·안전배기 제약 등 실패 상태를 먼저 모델링한다. 공장별 데이터는 승인된 시험 범위 내에서만 보간한다.

P2: 동일 청정 서비스의 에너지 원단위, 실제 설치 보정과 필터 교체 정책, 독립 보류 검증, 기준 대비 경제성 판정을 연결한다. 공장 전체 비용에서는 실제 시설 팬 계량 경계를 우선하며 공정별 등가 에너지는 이중 합산하지 않는다.

관련 근거: https://www.iso.org/standard/87617.html ; https://www.iso.org/standard/88599.html ; https://www.iso.org/standard/79367.html ; https://www.eurovent.eu/publications/eurovent-4-24-2023-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-english/ ; https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment

### 7.3 실제 현장 관행과 학술 모델의 차이

| 학술/모형에서 흔히 이상화하는 항목 | 현장 실무 관점의 대응 | 근거 |
|---|---|---|
| 깨끗한 일정 저항과 매끄러운 풍량 함수 | 필터 교체 조건·기준 풍량·전압·제어 프로그램 및 단계별 성능표를 관리 | https://www.camfil.com/en/products/epa-hepa-and-ulpa-filters/cleanroom-panels/silenthood/silent-hood-_-35143 ; https://www.terrauniversal.com/media/asset-library/W/h/WhisperFlow-Product-Data-and-Submittals-1788-50-Rev19.pdf |
| 설정 Q가 즉시 실제 Q가 됨 | 일정 풍량 EC 제어와 정속 제어를 분리하고 설치 보정·능력 제한 사용 | https://www.envirco-hvac.com/products/index.aspx?prod=MAC10_IQ ; https://www.iso.org/standard/87617.html |
| 평균 농도/등급만 만족 | 운영 프로그램, 시험 위치·공정 노출·방 압력·안전배기 및 복귀 검증을 같이 관리 | https://www.iso.org/standard/88599.html ; https://www.iso.org/standard/14644-3 ; https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment |
| 모든 절감은 풍량 감소로 달성 | 팬/모터 효율 자체 개선 및 설비 교체도 후보; TSMC의 동일 운전 요구 사례 | https://esg.tsmc.com.tw/zh-Hant/articles/374 |
| 전체 공장 절감률로 팬 모델 성능 판정 | 계측 경계·분모·기준선·다른 조치의 효과를 분리 | https://www.b2qassociates.com/project/semiconductor-manufacturer-clean-rooms ; https://www.iso.org/standard/60043.html |

이는 현장 자료에서 확인한 방식과 그에 대응하는 구현 권고를 대비한 것이며 학술 연구 전체가 해당 이상화에 의존한다는 주장은 아니다.

## 8. 근거 수준 최종 판정 및 한계

확립: 운전점별 팬 전력 지표와 시험 기준, 설치 환경에 따른 성능 차이의 가능성, 에너지 지표·기준선 관리, 청정실 운영 프로그램의 필요성. https://www.iso.org/standard/83063.html ; https://www.iso.org/standard/87617.html ; https://www.iso.org/standard/88599.html ; https://www.iso.org/standard/79367.html

관행: 공급사 FFU 사양 및 제어 기능을 사용하고 실제 풍량·입자 계측·밸런싱으로 저감 범위를 설정하는 방법, 상태/시간 기반 필터 교체와 에너지 계산. https://www.envirco-hvac.com/products/index.aspx?prod=MAC10_IQ ; https://www.b2qassociates.com/project/semiconductor-manufacturer-clean-rooms ; https://www.eurovent.eu/publications/eurovent-4-24-2023-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-english/

미확정/해석상 위험: 동일 방 체적과 입자 상한에서 설비 종류를 넘어 공통 절감률이 존재한다는 주장, 공급사 단계값을 현장 계량치로 보는 주장, 전체 프로젝트 절감률을 FFU만의 절감으로 돌리는 주장, FEI를 소형 FFU 전부에 적용하는 주장, 일반 환기 ISO 16890 로딩 계수를 HEPA/ULPA에 직접 전이하는 주장. 각 자료의 범위가 이를 지지하지 않는다. https://www.iso.org/standard/83063.html ; https://www.eurovent.eu/publications/eurovent-4-24-2023-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-english/ ; https://www.b2qassociates.com/project/semiconductor-manufacturer-clean-rooms

한계:
- 전체 표준 전문의 조항별 준수 여부: not found(유료 전문 미열람).
- PDF 페이지 이미지 조회 실패로 명시 텍스트/표만 사용했다. Camfil/TSI 일부는 제조사 검색 색인 사양까지만 확인했다.
- 동일 시간의 팬 전기 W, 필터 자체 Pa, 입경별 실내 개수, 실제 점유 체적을 포함한 공개 현장 원시 데이터: not found.
- 독립 검증을 위한 대상 공장·팬·필터·설치 계수와 실측 합격 여부: not found.
- 제6장 비교는 공급사 자료의 사후 행 분할과 가상 방/일정으로 작성한 재현용 테스트다. 실제 신규 설치의 블라인드 보류 실측 및 matched cleanliness 입증은 not found.
- TSMC 원문/영문 수치 불일치를 기록하고 중국어 원문을 우선하였다. 실제 계량장부 미공개로 독립 확인 not found.
- 실험 허용오차 10%, 시험 체적·대수·일정, 점유 체적시간 정의와 승인 범위 자료 구조는 명시적 사용자 결정이 없는 부분에 대한 제안이다. 표준 강제 규정이나 실제 프로젝트 값을 뜻하지 않는다.

## 9. 최종 대응표 — 이번 시각이 우리 사례에 바꾸는 것

| ID | 우리 사례에 바꾸는 것 | 직접 근거 URL |
|---|---|---|
| C105-P01 | FFU에 실제 Q-Pa-W 성능표와 모델·전기·필터·시험 경계 버전 부착 | https://www.sdel.com.sg/pdf/cleanroom_fan_filter_unit.pdf ; https://www.terrauniversal.com/media/asset-library/W/h/WhisperFlow-Product-Data-and-Submittals-1788-50-Rev19.pdf |
| C105-P02 | 소형 FFU에 FEI를 무조건 계산하지 말고 W와 SFP를 우선 사용 | https://www.iso.org/standard/83063.html ; https://www.amca.org/advocate/energy-efficiency-and-system-performance/about-fan-energy-index/ |
| C105-P03 | 설치 상태 보정 및 실제 풍량/압력/전력 검수, 공급사 곡선과 분리 | https://www.iso.org/standard/34619.html ; https://www.iso.org/standard/87617.html |
| C105-P04 | 일정 풍량 EC/정속/정압/대수 제어를 별개 모드로 구현 | https://www.envirco-hvac.com/products/index.aspx?prod=MAC10_IQ ; https://www.b2qassociates.com/project/semiconductor-manufacturer-clean-rooms |
| C105-P05 | 필터 초기·교체 차압 및 기준 풍량을 저장하고 로딩 전이는 독립 보정 | https://www.camfil.com/en/products/epa-hepa-and-ulpa-filters/cleanroom-panels/silenthood/silent-hood-_-35143 ; https://www.eurovent.eu/publications/eurovent-4-24-2023-energy-consumption-evaluation-of-air-filters-for-general-ventilation-purposes-first-edition-english/ |
| C105-P06 | 승인된 운전 범위 밖·센서 고장·청정 회복 실패는 자동 저감 불가 | https://committee.iso.org/standard/14644-4 ; https://www.iso.org/standard/88599.html ; https://www.iso.org/standard/14644-3 |
| C105-P07 | 공정 모드별 유틸리티 요구 및 안전 배기를 청정 FFU와 분리 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment |
| C105-P08 | 실제 공장 사례는 장비 교체·공유 시설·분모의 sanity check로 활용하며 자기보고와 실측 원자료를 분리 | https://esg.tsmc.com.tw/zh-Hant/articles/374 ; https://esg.tsmc.com.tw/en-US/articles/374 ; https://doi.org/10.1016/j.enbuild.2008.03.006 ; https://www.b2qassociates.com/project/semiconductor-manufacturer-clean-rooms |
| C105-P09 | 점유 체적시간 분모 고정, 전체 기간 에너지 및 동일 청정 서비스 합격, 독립 보류 시험을 사전 계약 | https://www.iso.org/standard/79367.html ; https://www.iso.org/standard/60043.html ; https://www.iso.org/standard/14644-1 |
| C105-P10 | TOPWELL/Terra 표를 부분 반증 픽스처로만 등록하고 통합 공개 실측 자료는 not found로 유지 | https://www.sdel.com.sg/pdf/cleanroom_fan_filter_unit.pdf ; https://www.terrauniversal.com/media/asset-library/W/h/WhisperFlow-Product-Data-and-Submittals-1788-50-Rev19.pdf |

