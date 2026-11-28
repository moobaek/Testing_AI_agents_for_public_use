---
id: C105-webgpt-data
question_id: C105
domain: environment-energy
source: webgpt-data
title: 공장 맵의 공조 에너지와 청정도 절충
origin: platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md — 공조·오염·원가·수율 패널의 공동 평가
---
# C105 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C105 보완 연구 보고서 — 클린룸 풍량 변경에 따른 팬 에너지: 재사용 가능한 공개 검증 자산

- 조사일: 2026-11-29
- 관점: 공개 데이터, 벤치마크 인스턴스, 재현 패키지, 오픈소스 실행 모델, 제어 경쟁대회
- 비교 대상: 기존 C105 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C105/webgpt.md (master, 열람한 blob 2958baff7a8c1583c66a7227a390bf09a360a161)
- 방법: 일반 웹 검색으로 정부 데이터 카탈로그, 대학·연구기관 자료, 학술지 논문 및 보충자료 안내, 소프트웨어 공식 문서, 공개 저장소 및 경쟁대회 자료를 조사했다. Deep Research를 사용하지 않았다. 기존 보고서에서 다룬 Loomans·Faulkner·Xu의 수치 및 사례 계산은 반복하지 않고, 기존 자료에 없던 검증 자산과 그 접근 조건을 우선한다.

## 0. 요약과 채택 판정

**새로 발견한 가장 가까운 공개 실험은 Pistochini, Jaeger, Cappa, Corsi(2025), Environmental Science: Processes & Impacts 27, 1629–1639이다.** MERV 13 공기청정기 4개를 40주간 사용하면서 유효전력을 기록하고, 시험실에서 입경별 입자 제거율·필터 전후 차압·여과 효율을 측정했다. 실제 클린룸은 아니고 팬 풍량은 직접 계측하지 않고 추정했다. 논문 및 보충자료를 통한 부분 재현에는 적합하나 반도체 현장의 통합 검증 자료로 대체할 수 없다. 원문: https://doi.org/10.1039/D4EM00406J ; https://pubs.rsc.org/en/content/articlehtml/2025/em/d4em00406j

**즉시 확보 우선순위는 EPA의 실제 다운로드 가능 XLSX이다.** Holder, Halliday, Virtaranta(2022), Indoor Air 32(11), e13163은 풍량 제어 단계와 필터 상태에 따른 전력 및 연기 제거 성능을 보고한다. 새 필터의 높은 속도와 연기 부하 필터에서 전력이 거의 같아도 청정 서비스가 현격히 다르다. 이 자료는 에너지 절감이 청정도 제약을 만족하는지를 분리 평가할 수 있는 좋은 회귀 시험이다. 그러나 PM2.5 질량 농도 중심 시험이므로 반도체의 개수 기반 청정등급 검증에는 사용할 수 없다. https://doi.org/10.1111/ina.13163 ; https://catalog.data.gov/dataset/dataset-for-diy-air-cleaner-efficacy-testing ; https://doi.org/10.23719/1527973

**공통 물리 엔진에 신규 구현할 범위를 줄일 수 있다.** Modelica Buildings v13.0.0부터 AirFilters 패키지가 정식 추가되었고, 필터 포집 질량·차압 보정·여과 효율·변동 저항을 위한 실행 가능한 검증 모델이 있다. 2025년 12월에는 필터 압력손실에 무조건 제곱 저항을 적용하던 이전 구현이 교체되었다. 본 조사에서는 실제 소스가 노출된 버전별 생성 문서와 릴리스 설명을 비교했다. https://github.com/lbl-srg/modelica-buildings/discussions/4584 ; https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_AirFilters_BaseClasses.html ; https://build.openmodelica.org/Documentation/Buildings%40master.Fluid.AirFilters.BaseClasses.PressureDropWithVaryingFlowCoefficient.html

**결론의 한계:** 실제 반도체 생산 클린룸에서 시간 동기화된 팬 유효전력·실제 풍량·필터 자체 차압·입경별 실내 원시 개수·재실/공정 상태를 모두 포함하고, 다운로드와 재사용 조건까지 확인되는 공개 원시 데이터는 이번 보완 조사에서도 **not found**이다. 아래의 인접 분야 자료는 각각의 물리적 구성 요소, 계측 실패 및 회귀 시험을 검증할 수 있을 뿐이다.

| 자산 | 재사용 등급 | 검증 가능한 항목 | 판정 근거 |
|---|---|---|---|
| EPA 2022 시험 XLSX | A: 공개 데이터 링크 및 이용조건 확인 | 속도별 소비전력, PM2.5 청정 공기 공급률(CADR), 필터 오염 반례 | https://catalog.data.gov/dataset/dataset-for-diy-air-cleaner-efficacy-testing |
| Pistochini 등 2025 | B: 논문 및 보충표 기반, 원시 파일 미확인 | 입경별 제거·필터 차압·전력의 장기 변화, 측정 결함 | https://doi.org/10.1039/D4EM00406J |
| DTU Nanolab 2025 | C: 직접적인 산업 유사 환경, 포스터 초록 | ISO 7 FFU 풍량·전력·공간별 입자 측정 계획 및 공개 곡선 | https://enris2025.org/wp-content/uploads/2025/05/ENRIS2025-Abstract_Book.pdf |
| NIST CONTAM | A: 실행 도구 및 라이브러리, B: 실험 요약 | 입경별 오염 이동·침착·제거 수지, 다구역 경계 | https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam/download-contam ; https://www.nist.gov/el/beed/nist-multizone-modeling/case-studies/case-5 |
| Modelica Buildings AirFilters | A: 소스 및 합성 실행 시험 | 차압 모델, 포집 상태, 효율표, 결합·회귀 검증 | https://github.com/lbl-srg/modelica-buildings ; https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_AirFilters_BaseClasses.html |
| BOPTEST 및 ADRENALIN | A: 오픈소스·벤치마크, 별도 실측 아님 | 동일 기준·시간·외생 입력으로 제어 알고리즘 비교 | https://ibpsa.github.io/project1-boptest/testcases/index.html ; https://www.adrenalin.energy/BOPTEST-Challenge-Smart-building-HVAC-control |

A 등급은 자산의 접근성과 재현 가능성을 뜻하며 현장 정확도가 높다는 등급이 아니다. B는 공개 수치/실험 요약 재현, C는 후보나 제한된 공개 근거다. 실제 데이터를 실행·검증한 정도는 각 절에서 명시한다. 본 연구는 공개 원시 파일의 존재·접근 조건을 확인하는 데 집중했으며 XLSX 및 FMU 바이너리 자체를 내려받아 실행하지 않았다.

## 1. (a) 검증 자산의 단위와 의사결정 시점

### 1.1 관측 단위: 무엇을 서로 연결해야 하는가

우리 시뮬레이터에 적용할 다음 스키마는 본 보고서의 제안이다. 동일한 물리 변수라도 실험 설계가 다른 경우 연결하지 않는다. 예를 들어 가정용 필터에서 얻은 차압을 반도체 방의 농도와 합쳐 하나의 실측 행으로 만들지 않는다. 동시 풍량·FFU 차압·전기입력 및 선택적인 필터 자체 차압 기록 방법은 Xu의 표준화 시험 자료에도 명시되어 있다. https://escholarship.org/uc/item/51t8r332

| 레벨 | 관측 단위 및 조인 키 | 필요한 데이터 | 용도 |
|---|---|---|---|
| 장비 | fan_id, filter_id, condition_id, repeat_id | 실제 Q(m³/s), n(rpm), 팬 압력상승(Pa), 필터 차압(Pa), 전력(W) | 팬 곡선·저항·효율 |
| 구역 | zone_id, location_id, bin_id, interval_id | 입자 원시 개수 N(개), 샘플 부피 Vs(m³), 농도 C(개/m³), 공정·재실, 방 차압 | 입경·공간별 청정도 |
| 필터 수명 | filter_id, load_state_id, measured_at | 질량(kg), 누적 운전시간(h), 기준 풍량에서 차압, 입경별 효율 | 로딩·교체·효율 저하 |
| 시설 | meter_boundary_id, time interval, fan_group_id | 중복되지 않는 계측 전력, 실제 분기 풍량, 외기 및 배기, 설비 운전 상태 | 유틸리티 총량·증분 에너지 |
| 정책 | scenario_id, seed, policy_id, decision_time | 설정, 당시 관측, 실제 서비스, 위반, 에너지 | 같은 조건의 짝 비교 |

입자 측정은 최소한 원시 개수와 샘플 체적을 저장해야 한다. ISO 14644-1의 개수 기반 등급과 CADR 시험의 PM2.5 질량 농도는 다른 측정량이다. https://www.iso.org/standard/14644-1 ; https://doi.org/10.1111/ina.13163

입경 b의 실내 농도:

$$C_b=N_b/V_s.$$

N_b는 해당 입경 구간의 계수 개수, V_s는 실측 샘플 체적(m³), C_b는 개/m³이다. 누적 채널(예: 특정 지름 이상)과 배타 구간을 구분한다. 질량농도(μg/m³)를 개수농도로 바꾸려면 크기 분포, 밀도 및 형상에 관한 추가 측정이 필요하다. 해당 제조 공정의 독립 변환 계수: not found. 근거: https://www.iso.org/standard/14644-1 ; Pistochini 등은 광학 지름과 공기역학 지름의 정합 및 센서 보정을 별도로 수행했다: https://doi.org/10.1039/D4EM00406J

### 1.2 결정 정보와 사후 레이블

결정 시점 t에서 현재까지 확인된 입자 농도, 센서의 데이터 품질, 실제 풍량·차압·팬 전력, 현재 필터 상태, 공정 일정 및 알려진 외부 조건만 사용한다. 변경 후 실측 전력이나 장래 최대 농도는 레이블이다. 제어기 검증용 별도 테스트와 정해진 경계조건을 제공하는 BOPTEST의 설계에서 이러한 평가 분리 방식의 참고점을 얻었다. https://ibpsa.github.io/project1-boptest/docs-userguide/introduction.html ; https://www.adrenalin.energy/BOPTEST-Challenge-Smart-building-HVAC-control

가정: 연구 대상은 비일방향류를 우선하는 청정 구역과 공유 팬 시스템이다. 장비 형식·필터 등급·실제 제어 하한·공정별 허용농도는 미제공 상태이므로 not found. 아래 수치는 제품 보증이나 현장 안전 운전 범위가 아니다. 기존 C105 일반 보고서가 다룬 ISO 14644-16 기반 에너지 효율화와 IEST FFU 시험을 경계조건으로 유지한다. https://www.iso.org/standard/66331.html ; https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC036

## 2. (b) 재사용 코드로 구현할 물리 관계 및 검증 지표

본 절은 기존 일반 보고서의 모든 지배식 재서술 대신 공개 자산에서 실제 시험할 수 있는 식과 상태 변수에 집중한다.

### 2.1 팬 운전점·전력

$$
Q=\dot m/\rho,\quad P_{air}=Q\Delta p_{fan},\quad P_{el}=P_{air}/\eta_{wa}.
$$

Q: 실제 체적 풍량(m³/s), ṁ: 공기 질량유량(kg/s), ρ: 밀도(kg/m³), Δp_fan: 일관된 압력 기준으로 측정한 팬 압력 상승(Pa), η_wa: 팬·모터·구동기를 포함한 해당 경계의 전기-공기 효율(무차원), P_air 및 P_el: W. 추가 고정 부하의 경계를 명시해야 한다. 정지 상태에는 별도 소비전력 자료가 필요하다. 공식 시험 근거: https://www.amca.org/assets/resources/public/pdf/Publications/amca-210-25-downloadable.pdf ; https://escholarship.org/uc/item/51t8r332

$$\Delta p_{fan}(Q,n)=\Delta p_{network}(Q)+\Delta p_f(Q,L),\quad E=\sum_k P_{el,k}\Delta t_k/3.6\times10^6.$$

에너지 식에서 분모 전체는 (3.6×10^6 J/kWh)이며 P는 W, Δt는 초, E는 kWh. L은 필터 부하 상태다. 제곱 저항과 상사 법칙은 운전점을 제한한 비교 대상일 뿐이다. FFU 전체 외부 압력과 팬 자체 압력, 필터 차압, 방 차압은 별도로 저장한다. FFU의 전기입력 맵을 이미 사용했다면 필터 에너지를 추가 합산하지 않는다. 출처: https://escholarship.org/uc/item/51t8r332 ; https://www.amca.org/assets/resources/public/Standards%20for%20Member%20Download/amca-201-23.pdf

새로운 실험 참고: Wanyi Zhang, Deng Wang, Shuang Zhang, Zhenglong Yang, Zhongping Lin(2022), Building and Environment 207 Part B, 108516은 FFU 4대의 시험을 통해 회전수·외부 정압·필터 변화에 대한 성능 추정법을 검토했다. 논문 초록에서 제시된 유리한 추정 조건은 최대 회전수에서 기준값을 얻고, 추정 운전점 회전수가 최대의 70% 초과이며, 외부 정압이 50–150 Pa인 경우다. 연구가 보고한 편차 5% 미만을 우리 FFU에 그대로 허용오차로 가져오지 않는다. 원시 시험표·코드·독립 데이터 라이선스: not found. 출판사 초록 및 공개 부분 확인: https://doi.org/10.1016/j.buildenv.2021.108516 ; https://www.sciencedirect.com/science/article/abs/pii/S0360132321009112

### 2.2 기존 엔진에서 직접 재사용 가능한 로딩 식

Modelica Buildings.Fluid.AirFilters.Data.Generic 및 BaseClasses.PressureDropWithVaryingFlowCoefficient의 생성 코드에 근거하여, 정방향 정상 유동 및 영점 정규화 영역 밖에서 다음 식으로 해석할 수 있다.

$$
R_L=b^M,\quad M=\min(1,L/L_{max}),\quad
\Delta p_f=\Delta p_0 R_L(\dot m/\dot m_0)^{1/m}.
$$

R_L: 차압 보정 인자, b: 최대 포집량에서의 기준 차압 배율(무차원), M: 정규화 포집량(본 보고서에서 0–1로 클램프한 상태 정의; 실제 구현의 포화 처리를 소스별 확인), L 및 L_max: 포집 질량(kg), Δp_0: 새 필터의 정격 차압(Pa), ṁ_0: 정격 질량유량(kg/s), m: 유량 지수(무차원). m=0.85라는 기본값은 Li 등의 일반 환기용 백필터 자료에서 얻은 기본값으로 소개된다. 1/m≈1.176이지 2가 아니다. b=2이면 정격 유량에서 차압이 두 배라는 파라미터 해석이지, 모든 필터가 수명 말기에 정확히 두 배가 된다는 실측 주장이 아니다. https://simulationresearch.lbl.gov/modelica/releases/v13.0.0/help/Buildings_Fluid_AirFilters_Data.html ; https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_AirFilters_BaseClasses.html ; https://doi.org/10.1016/j.seppur.2021.120209

주의: 공식 생성 문서에는 과거 제곱 저항 설명 일부가 남아 있지만 실제 표시된 새 모델 정의에는 dpCor^m 및 powerLawFixedM의 분기가 있다. 2025-12-10 수정 이력은 과거 구현의 필터 제곱저항 가정을 명시적으로 교체했다고 기록한다. 따라서 문서의 설명식 한 줄이 아니라 고정 버전의 실행 모델로 검증할 것. https://build.openmodelica.org/Documentation/Buildings%40master.Fluid.AirFilters.BaseClasses.PressureDropWithVaryingFlowCoefficient.html ; https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_AirFilters_BaseClasses.html

**이론과 시험의 구별:** 위 식으로 새 필터와 로딩 필터의 저항을 구현할 수 있다는 것은 확립된 코드 동작의 해석이다. 해당 지수와 배율이 HEPA/ULPA 또는 공정 환경의 실측에 맞는다는 주장은 별개이며 not found. 압력 부하와 효율 감소가 독립일 수 있다는 것은 EPA 및 Pistochini 자료가 보여주는 반례다. https://doi.org/10.1111/ina.13163 ; https://doi.org/10.1039/D4EM00406J

### 2.3 입경별 청정 서비스: 자연 감쇠·팬에 의한 침착·필터 제거 분리

공개 자료와 직접 대응하는 지표는 CADR(clean air delivery rate)이다. 감쇠 시험에서 입경 b의 로그 농도 기울기를 k_b로 정의한다.

$$k_b=-d\ln C_b/dt.$$

시간 t를 h로 쓰면 k_b는 h⁻¹, C_b의 단위는 동일 시험 내에서 유지한다. 완전혼합 및 1차 감쇠 조건에서,

$$C_b(t)=C_b(0)e^{-k_b t},\quad CADR_b=V(k_{on,b}-k_{off,b}).$$

V: 시험실 공기 체적(m³), CADR_b: m³/h, k_on 및 k_off: 청정기 켜짐 및 꺼짐 시 감쇠계수(h⁻¹). 자연 침착과 침기 제거가 동일하다는 단순화의 근거는 감쇠 시험 설계에서 찾을 수 있다. https://doi.org/10.1039/D4EM00406J ; https://escholarship.org/uc/item/0053f42f

Pistochini 등은 팬만 작동하고 필터는 없는 모의 장치를 별도로 측정했다. 필터에 의한 제거량을 분리하기 위해 다음 관계를 사용했다.

$$CADR_{filter,b}=V(k_{on,b}-k_{fan,noFilter,b}),\quad
\eta_b=1-C_{down,b}/C_{up,b},\quad
Q_{est,b}=CADR_{filter,b}/\eta_b.$$

여기서 η_b는 해당 입경의 단일 통과 여과 효율(SPFE), C_down 및 C_up은 동시에 측정된 필터 하류 및 상류 개수 농도, Q_est,b는 직접 풍량 측정이 아닌 추정 m³/h다. η_b≈0이면 이 비율은 불안정하다. 침착을 필터 포집으로 계산하면 필터 수명과 실내 청정 성능에 대한 상태 추정이 함께 왜곡될 수 있다. 원문 Eq. 1–4: https://pubs.rsc.org/en/content/articlehtml/2025/em/d4em00406j

공정 운영 중 지속 발생원 G_b가 있고 외부 유입을 따로 계산하는 단일 구역 모델의 본 보고서 제안:

$$
V\frac{dC_b}{dt}=G_b+Q_{in} C_{in,b}-Q_{out}C_b-Q_r\eta_b C_b-Vk_{dep,b}C_b.
$$

Q_in, Q_out, Q_r: 외부 유입·유출·재순환 m³/h, G_b: 개/h, k_dep,b: h⁻¹. 필터 전후 누설은 효율 또는 별도 우회 분기로 나타낸다. G_b 및 경계농도 일정, Q_in=Q_out인 단순 조건에서 정상상태는

$$C_{ss,b}=\frac{G_b+Q_{in}C_{in,b}}{Q_{out}+Q_r\eta_b+Vk_{dep,b}}.$$

농도 목표 C_max,b를 달성하는 최소 Q_r은 η_b>0일 때

$$Q_{r,min,b}=\max\left(0,\frac{(G_b+Q_{in} C_{in,b})/C_{max,b}-Q_{out}-Vk_{dep,b}}{\eta_b}\right).$$

이 식은 완전혼합, 일정한 발생·유입·효율·손실이라는 가정하에 수지식을 풀어 얻은 제안이다. 일반 방/다구역 오염 수지의 검증 참고: https://www.nist.gov/services-resources/software/contam ; https://www.nist.gov/el/beed/nist-multizone-modeling/case-studies/case-5 ; https://doi.org/10.1039/D4EM00406J

구역 전체 농도가 같아도 실제 공정 위치의 국소 농도가 다를 수 있다. 동일 제약을 판정할 때 임계 위치별 측정과 압력 계층을 유지하고, 일방향류와 비일방향류에 같은 k를 무조건 적용하지 않는다. 직접 클린룸 측정 후보: https://enris2025.org/wp-content/uploads/2025/05/ENRIS2025-Abstract_Book.pdf ; ISO 시험: https://www.iso.org/standard/14644-3

## 3. (c,d) 공개 실험 및 데이터 자산 인벤토리 — 취득·규모·라이선스·한계

### D01. EPA DOE가 아닌 EPA ORD: DIY 공기청정기 성능 원시 데이터 패키지

- 서지: Amara L. Holder, Hannah S. Halliday, Larry Virtaranta (2022), Impact of do-it-yourself air cleaner design on the reduction of simulated wildfire smoke in a controlled chamber environment, Indoor Air 32(11), e13163. https://doi.org/10.1111/ina.13163
- 데이터 DOI: https://doi.org/10.23719/1527973
- 카탈로그: https://catalog.data.gov/dataset/dataset-for-diy-air-cleaner-efficacy-testing
- 직접 다운로드: https://pasteur.epa.gov/uploads/10.23719/1527973/DIY%20Data%20Tables%20and%20Dictionary%2020220926.xlsx
- 공개 조건: 카탈로그 public, EPA 데이터 라이선스는 별도 명시가 없으면 미국 정부 생성 데이터 public domain이며 무보증이다. https://pasteur.epa.gov/license/sciencehub-license.html
- 규모: 카탈로그에 XLSX 1개(데이터 표와 사전), 논문 Table 2에 조건별 16개 행(기준 저·중·고속, 다른 필터/설치, 부하 및 비교 상용 장비). 실제 XLSX 파일 바이트, 시트·원시 행 수, 체크섬: not found/미확인. 논문 공개 표와 카탈로그의 직접 다운로드 링크를 확인했으며 파일 자체를 열지는 않았다.

실험 조건: 29.3 m³ 챔버, 자연 외기교환 약 0.7±0.09 h⁻¹, 온도 22.7±0.8°C, RH 36.6±8.9%. 팬 입력은 전력 로거로 10초 해상도, 보고된 정확도 0.5 W로 측정. 입자는 DustTrak의 PM2.5와 중량 보정에 근거한다. 즉 대기 질량 농도이며 ISO 개수 등급과 같은 열을 만들 수 없다. https://pmc.ncbi.nlm.nih.gov/articles/PMC9828579/

| 시험 조건 | CADR (cfm) | 소비전력 (W) | 직접 비교 |
|---|---:|---:|---|
| 새 기준 필터·저속 | 79.7 | 58.8 | 깨끗한 상태 기준 |
| 새 기준 필터·중속 | 96.9 | 67.5 | 저속보다 제거·전력 모두 증가 |
| 새 기준 필터·고속 | 111.2 | 77.1 | 보류용 속도 |
| 연기 부하·고속 | 4.31 | 76.1 | 거의 같은 소비전력, 제거량 붕괴 |
| 먼지 부하·고속 | 22.9 | 77.8 | 오염 종류가 다른 보류 후보 |

위 숫자는 Table 2에 보고된 중심값 일부만 옮긴 것이다. 반복 시험 변동과 원문 부록은 다음 출처에서 확인해야 한다. https://doi.org/10.1111/ina.13163 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9828579/

같은 별도 필터 시험 풍량 819 cfm에서 새 필터 차압은 0.27±0.01 inH₂O, 연기 부하 필터는 0.29±0.01 inH₂O로 보고되었다(약 67 및 72 Pa, 1 inH₂O≈249 Pa로 환산). 연기 부하 질량은 10.0±1.1 mg이다. 위 819 cfm은 실내 CADR 111.2 cfm의 운전점 풍량이 아니므로 두 값으로 팬 효율을 역산하면 안 된다. 실험자는 전하 특성의 상실 가능성을 해석으로 제시했으며 모든 HEPA 여재에서 같은 현상이 일어난다는 결론은 아니다. https://onlinelibrary.wiley.com/doi/10.1111/ina.13163

가능: 실제 전기입력과 여과 서비스가 함께 달라지는 실험, 모델의 부하 상태 감도, 에너지-청정도 트레이드오프, 동일 기준의 상대 원단위. 불가능: 반도체 HEPA/ULPA 로딩 수명, 입경별 실내 개수, 정확한 장비 팬 곡선, 동시 계측된 필터 차압·실내 입경별 농도·전력 전체 시간행. 해당 자료: not found. 검증 우선순위 P0(구성 요소와 반례).

### D02. UC Davis 40주 MERV 13 실험: 실제 차압과 입경별 제거를 연결

Theresa Pistochini, Graham Jaeger, Christopher D. Cappa, Richard L. Corsi (2025; 온라인 2024-10-25), Longevity of size-dependent particle removal performance of do-it-yourself box fan air filters, Environmental Science: Processes & Impacts, 27, 1629–1639. https://doi.org/10.1039/D4EM00406J ; https://pubs.rsc.org/en/content/articlehtml/2025/em/d4em00406j

논문은 CC BY 3.0 Unported 공개 논문이다(출판 PDF의 라이선스 표기: https://pubs.rsc.org/ka/content/articlepdf/2025/em/d4em00406j ; 라이선스 https://creativecommons.org/licenses/by/3.0/). 저자 데이터 가용성 항목은 논문과 전자 보충자료(ESI)에 결론 평가에 필요한 자료가 있다고 밝힌다. 출판사 HTML에서 ESI 표 번호 및 계측 내용을 확인했지만 ESI 파일 직접 조회는 캐시 실패했다. 따라서 별도 원시 CSV/XLSX, ESI 파일의 정확한 크기·독립 데이터 라이선스, 원시 시간행 및 해시: not found. ESI 취득은 DOI 출판 페이지의 Supplementary information 링크를 우선한다. 후보 직접 주소 https://www.rsc.org/suppdata/d4/em/d4em00406j/d4em00406j1.pdf 는 이번 조회에서 미확인이다.

| 관측 자산 | 규모·조건 | 검증 가능 | 주요 제한 |
|---|---|---|---|
| 전력 기록 | 4개 장치·40주·5분 기록, 9시간/일 타이머, ESI Fig. S3 | 수명 기간 전기입력 변화 | 타이머 약 1 W 포함, 장치 2 마지막 배치 전력 결측 |
| 시험실 감쇠 | 120 m³, 5초 간격 입경 측정, 30분 장치 운전 감쇠 | CADR 및 자연 손실 분리 | 공간 혼합, 농도 검출한계·센서 비선형 |
| 크기별 CADR | 7개 광학 입경 구간 0.35–3.0 μm, 3속도, 5개 시점, ESI S4–S6 | 입경별 서비스·변화율 | 일부 APS 교정 시간 제한 |
| SPFE | 동시 상하류 OPC 5초 간격 2분 평균, ESI S7–S9 | 입경별 필터 효율 | 10주·20주 테스트 누설로 무효 |
| 추정 풍량 | CADR_filter/SPFE, ESI S10–S12 | 서비스와 효율의 일관성 | 풍량 직접 계측 아님, 입경별 추정 불일치 |
| 필터 자체 정압 | 차압계 및 튜브, ESI S13 | 로딩에 따른 자체 저항 변화 | 10주·20주 누설로 결과 신뢰성 낮음 |

출처: 같은 논문의 Methods, Results, Limitations, Data availability. https://pubs.rsc.org/en/content/articlehtml/2025/em/d4em00406j

직접 수치 및 비교 범위:

- 고속에서 새 필터 장치 차압 7.1–7.2 Pa, 최종 8.2–10.9 Pa. MERV 13 저저항 DIY 장치의 결과이며 청정실 HEPA 필터 차압 기본값으로 사용하지 않는다.
- 가장 많이 쓴 속도에서 4장치의 초기 전력 약 60.1–86.5 W, 최종 약 60.3–87.1 W(선형 적합 결과, 직접 끝점 측정값과 구별). 장치 2는 결측 후 외삽이 포함되었다.
- 같은 필터 브랜드 장치 3개를 합한 회귀에서 포집량 추정 4.8 g일 때 새 상태 대비 CADR은 0.35–1.0 μm에서 62–63%, 1.0–3.0 μm에서 69–70%로 추정되었다. 다른 브랜드는 장치 하나뿐이라 일반화 불가.
- 반복 시험에서 두 입경 그룹의 CADR 변동(2표준편차)이 6%와 5%였다. 필터 효율의 상대 불확실성은 논문의 최선 가정에서도 약 20%로 평가되었다.

이 수치는 장기 사용 후 압력 상승과 제거 성능의 변화가 동일 비율로 움직이지 않는 사례다. https://doi.org/10.1039/D4EM00406J

독립 회귀 시험에 특히 중요한 결함: 10주 및 20주 SPFE 시험에서 측정기 접근구를 제대로 밀봉하지 않아 우회 유동이 발생했다. 해당 두 시점의 SPFE 및 차압을 보정 자료로 사용하지 말아야 한다. CADR 시험은 밀봉 상태가 유지되었다고 보고됐다. 필터 포집 질량은 PM10 기반 추정량이며 실제 질량을 연속 계량한 것이 아니다. 이러한 불확실성이 있는 시험에서 Q_est=CADR/η를 정답 풍량으로 채택할 수 없다. https://pubs.rsc.org/en/content/articlehtml/2025/em/d4em00406j

P0 부분 검증 후보. ESI 취득에 성공할 경우 (box_id, week, speed, bin) 키로 CADR/SPFE를 조인하고 차압과 전력은 각 시험 시각·배치별 경계를 유지한다. 조인 때문에 행이 늘어나더라도 하나의 전력 계량을 입경 7개에 각각 합산하지 않는다. 파일·조건별 데이터 사전 확인 전에는 동시 원시 로그라고 부르지 않는다.

### D03. 실제 ISO 7 청정실의 새로운 후보: DTU Nanolab

Leif Steen Johansen, Anahita Sadat Hosseini Rad, Jan Vasland Eriksen(2025), Characterization of Fan Filter Unit Operation in a New ISO 7 Cleanroom, 4th European Nanofabrication Research Infrastructure Symposium(ENRIS 2025), Bologna, Poster P03, ENRIS25-0051, Abstract Book p.55. https://enris2025.org/wp-content/uploads/2025/05/ENRIS2025-Abstract_Book.pdf

공개 초록에는 126 m²의 폴리머 제조 ISO 7 방, 천장 높이 2.4 m, 플리넘 0.6 m, FFU 피복 약 25%, H14 저차압 HEPA가 기재되어 있다. 126×2.4=302.4 m³는 본 보고서의 명목 체적 계산이며 설비 점유 및 실제 공기 체적 보정 전 수치다. 연구팀은 속도별 풍량·전력·소음, 19개 지점의 입자농도, 스월 디퓨저 유무 비교, 재실 인원에 따른 장기 농도 변화를 측정했다고 밝혔다. 공개 그래프는 풍량 대비 전력의 두 구성별 비교다. 필터 자체 차압 원시 데이터, 정확한 입경 채널별 표, 장기 로그, 상세 시험 데이터 라이선스, 별도 데이터 파일 크기: not found. PDF 페이지 스크린샷 조회가 캐시 오류로 실패하여 초록 추출 텍스트와 그림 설명만 사용했으며 도표의 수치 디지타이징은 하지 않았다.

이 후보의 가치는 실제 청정실 FFU와 위치별 입자 계측을 함께 가진 연구팀을 식별한 데 있다. 19개 위치는 방 중앙 센서 하나로 공간 성능을 대표할 수 있는지 검증하는 데이터 요청 단위가 된다. 다만 공정 설비 설치 지연 중 수행한 시험이므로 정상 반도체 생산 상태와 구별할 것. 초록만으로 검증에 충분한 자료가 공개된 것은 아니다. https://enris2025.org/wp-content/uploads/2025/05/ENRIS2025-Abstract_Book.pdf

### D04. NIST 독립 오염 수지 검증 사례 및 입력 라이브러리

Steven J. Emmerich, Steven J. Nabinger(2000), Measurement and Simulation of the IAQ Impact of Particle Cleaners in a Single-Zone Building, NIST Interagency/Internal Report. https://www.nist.gov/publications/measurement-and-simulation-iaq-impact-particle-cleaners-single-zone-building

- 공식 실험 사례: https://www.nist.gov/el/beed/nist-multizone-modeling/case-studies/case-5
- 규모: 1실 주택 시험 시설, 공기청정기 2종의 별도 24 h 시험 2회. 관측한 입자 침착, 침기·침투, 여과 효율을 모델 입력으로 사용. 24 h 평균 환기율이 측정치의 5% 이내, 모든 측정 입경의 24 h 평균 농도가 측정치의 30% 이내였다고 보고했다. 이 평균 정확도는 순간 피크나 반도체 청정등급 검증이 아니다. https://www.nist.gov/el/beed/nist-multizone-modeling/case-studies/case-5
- 프로그램 및 라이선스: CONTAM/ContamX, NIST의 public domain 소프트웨어; 수정·재배포 시 출처 및 변경 안내를 요구하며 보증하지 않는다. https://www.nist.gov/services-resources/software/contam
- 다운로드: https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam/download-contam ; 공개 다운로드 페이지의 CONTAM 3.4.0.8(2026-01-08), Windows GUI 설치파일 약 5.9 MB, ContamX 3.4.0.3 Windows 또는 Linux x64 약 1 MB, 배포 SHA256 명시.
- 입력 자료: https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam/contam-input-data ; 4종 입력 라이브러리(유로 요소·풍압 계수·필터·스케줄), ALLDATA.ZIP 12.8K, NISTIR6585 문서 198K. 데이터 파일에 대한 독립 라이선스 및 필터 라이브러리 전체 행 수: not found. 소프트웨어 이용 조건을 데이터에 자동 전가하지 않는다.
- 프로젝트 예제: https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam/contam-tutorials ; simple AHS 스프레드시트·프로젝트 및 결합 다구역-CFD 예제 ZIP. 예제 파일별 바이트, 저작권 조건: not found.
- 원 논문의 입경별 원시 24 h 시간행, 재현 가능한 해당 케이스 PRJ 파일, 팬 전력·필터 자체 차압과 결합된 공개 데이터: not found.

채택: 공통 물리 엔진의 다구역 오염 수지와 압력 방향에 대한 독립 참조 계산기로 사용한다. 같은 방 형상 및 입력에 대해 축약 모델과 CONTAM 예측을 비교할 수 있다. 두 프로그램의 일치만으로 현장 실측 정확도를 승인하지 않으며, 30% 평균오차를 반도체 청정 허용치로 정하지 않는다.

### D05. FFU 시험 절차와 인증 성능표: 공개 참조는 가능하나 일반 원시 자료는 아님

Tengfang Xu 등의 LBNL 공개 시험법 자료, Standard Methods of Characterizing Performance of Fan Filter Units, Version 3.0 (2007), LBNL-62118. https://escholarship.org/uc/item/51t8r332 ; https://eta-publications.lbl.gov/sites/default/files/lbnl-62118.pdf

이 시험법은 FFU 풍량, 유닛 차압, 전기입력, 선택적인 HEPA/ULPA 자체 차압, 가능할 때 회전수를 같은 운전 조건으로 기록하도록 제시한다. 전기입력 경계에는 속도 제어·표시·변압기·부속품을 포함한다. 참조 표 작성 시 1 atm, 20°C 조건의 공기량 환산을 지정한다. 문서가 제공하는 압력·풍량 응답 보고 방법은 기존 C105의 모델과 호환된다. 원시 시험 데이터 패키지가 아니라 공개 방법 문서이다. 이용조건·별도 데이터 라이선스·원시 행 수: not found. https://escholarship.org/uc/item/51t8r332

AMCA Certified Ratings Program (CRP), 산업 팬의 제조사별 인증 데이터 접근 창구: https://www.amca.org/certify/amca-certified-rating-program-search.html ; https://www.amca.org/certify/

개별 인증 카탈로그에는 풍량·정압·축동력 곡선 및 시험 조건이 있을 수 있다. 시험 조건을 충족한 인증 수치와 단순히 시험 표준을 사용했다고 광고하는 자료는 구별된다. https://www.amca.org/educate/articles-and-technical-papers/amca-inmotion-articles/inside-the-amca-certified-ratings-program.html

취득 절차: 제조사/제품 종류/인증 종류를 검색하고 특정 모델의 카탈로그에서 풍량·압력·동력 경계·시험 조건을 기록한다. 데이터베이스 전체 모델 수, 공개 다운로드 가능한 통합 CSV, 명시적 원시 데이터 재배포 라이선스 및 실제 클린룸 FFU의 필터 수명·입경별 방 농도: not found. 카탈로그의 무료 열람과 자유 재배포를 동일시하지 않는다. 에너지 모델 검증에 사용할 경우 전기입력과 축동력 차이를 유지한다. 인증은 방 청정성의 보증이 아니다.

### D06. ENERGY STAR 공기청정기 인증 데이터: 제품 간 서비스 원단위 비교

U.S. EPA ENERGY STAR Certified Room Air Cleaners V3.0, 기관 데이터셋(2025-04-08 발행, 카탈로그 표시 2026-11-12 갱신). https://catalog.data.gov/dataset/energy-star-certified-room-air-cleaners-v3-0

- 접근: public, JSON/XML/CSV 3가지 제공. CSV 다운로드 https://data.energystar.gov/api/v3/views/gaa3-swy6/export.csv?accessType=DOWNLOAD ; 컬럼 메타데이터 https://data.energystar.gov/api/views/gaa3-swy6/columns.json ; 데이터 라이선스 https://edg.epa.gov/EPA_Data_License.html
- 규정·인증 조건: V3.0 요건(2025-10-09 발효), https://www.energystar.gov/products/air_cleaners
- 규모: 조회 시점에 갱신되는 인증 모델 데이터; 3개 형식은 같은 데이터의 배포 형식이다. 정확한 행 수, 바이트, 특정 스냅샷 해시: not found(파일 미다운로드).
- 가능: 해당 소비자용 제품 시험 조건과 지표에 대한 분포, CADR/W 비교 후보, 모델별 식별 및 테스트 데이터의 컬럼 사전 설계.
- 불가능: 단일 FFU의 실제 풍량-압력 전체 곡선, 필터 부하 상태에서의 시간 변화, 반도체 실내 크기별 개수 로그, 국소 공정 청정도 또는 현장 전력의 검증. 실제 제품 모델별 전력 조건은 컬럼 및 인증 방법을 확인하고 사용한다.
- 알려진 자료적 한계: 동적 갱신 때문에 시점 고정 없이 재현하면 행이 바뀔 수 있다. 특정 모델의 실제 운전 상태 및 노화 상태는 인증 목록과 같다고 가정하지 않는다. 데이터의 고유 결측률/오류율: not found.

### D07. 시설 공조 시험 데이터: LBNL FDD와 ORNL VAV

Jessica Granderson, Guanjing Lin, Yimin Chen, Armando Casillas, Piljae Im, Sungkyun Jung, Kyle Benne, Jiazhen Ling, Ravi Gorthala, Jin Wen, Zhelun Chen, Sen Huang, Draguna Vrabie(2022), LBNL Fault Detection and Diagnostics Datasets, DOE Open Energy Data Initiative, https://doi.org/10.25984/1881324 ; https://data.openei.org/submissions/5763 ; https://faultdetection.lbl.gov/data/

공식 카탈로그는 7종 HVAC 설비에 대한 정상/결함 조건, 시뮬레이션과 실험 및 현장 데이터를 구분하며 CSV와 PDF 설명, Brick TTL 의미 모델을 제공한다. LBNL 웹사이트에는 단일 덕트 AHU는 EnergyPlus/Modelica 365일 시뮬레이션, RTU는 시뮬레이션·실험·현장 1–183일 등으로 분류되어 있다. OEDI에는 749.45 kB/3파일이라는 다운로드 묶음 표시가 있으나 링크된 전체 운영 시계열 총량을 의미하는지는 확인하지 않았다. 전체 CSV 바이트/행 수 및 개별 채널 스키마 미확인. 공개 카탈로그: https://catalog.data.gov/dataset/lbnl-fault-detection-and-diagnostics-datasets ; https://faultdetection.lbl.gov/data/ ; https://data.openei.org/submissions/5763 (CC 표지, 구체적인 CC 종류는 이번에 확인하지 못했으므로 재배포 조건 not found).

Sungkyun Jung, Yeobeom Yoon, Piljae Im(2025), Datasets of Faults in Variable Air Volume Terminal Units in a Multi-Zone Commercial Building, Scientific Data 12, 763. ORNL 2층 Flexible Research Platform에서 댐퍼 고착 3세트 및 토출 풍량 센서 결함 2세트의 정상·고장 조건을 시험했고 데이터 해상도는 1분이다. https://www.ornl.gov/publication/datasets-faults-variable-air-volume-terminal-units-multi-zone-commercial-building

해당 ORNL 논문의 독립 데이터 리포지터리 직접 ZIP, 파일 크기, 라이선스 및 구체적인 팬 전력·필터 차압 열의 확인: not found. 따라서 이를 즉시 검증 가능한 완전 데이터가 아니라 후보로 분류한다.

재사용 범위: 제어 명령과 실제 서비스의 차이, 댐퍼/센서 오류 시 유틸리티 관측, 설비별 계측 시계열 스키마, 단일/공유 설비 구분. 실제 팬 전력 열이 존재하는지는 데이터 사전을 확인할 것. 청정실 입경별 농도와 필터 로딩의 동기화 정답은 not found. 시뮬레이션 생성 데이터는 실제 독립 계측으로 잘못 집계하지 않는다.

### D08. 실제 클린룸 공간 분포 및 네 번째 팬 운전점 자료 후보

기존 일반 보고서와 달리 추가로 확보한 Zhang 등(2022) FFU 성능 모델은 4대 실험과 회전수/외부 정압 적용 범위를 제시한다. https://doi.org/10.1016/j.buildenv.2021.108516

전자산업 클린룸 풍량 저감과 입자 분포에 대한 실험은 FFU 피복률 50%, 25%, 속도비 80%, 50%, 40%, 입자원 위치 4조건, 16개 하위 구역을 비교했다. 공개 출판사 본문 일부에서 6.6×5.4×3 m 시험실과 16개 FFU 구성 및 공간적 비균일성을 확인했다. 원문: https://www.sciencedirect.com/science/article/pii/S2352710221004484 ; 저자·정확한 연도/권호·원시 데이터 링크·라이선스의 추가 검증: not found. 따라서 이 자료는 구역 평균으로 안전을 판정하는 방법을 반증할 후보이며 공개 시험표 및 재현 패키지로 채택하지 않는다.

## 4. 오픈소스 및 재현 패키지: 어떤 층까지 실행할 수 있는가

### O01. Modelica Buildings.Fluid.AirFilters — 직접 재사용 최우선

Michael Wetter, Wangda Zuo, Thierry S. Nouidui, Xiufeng Pang(2014), Modelica Buildings library, Journal of Building Performance Simulation 7(4), 253–270. https://doi.org/10.1080/19401493.2013.765506

코드: https://github.com/lbl-srg/modelica-buildings ; 릴리스: https://github.com/lbl-srg/modelica-buildings/releases ; 다운로드: https://simulationresearch.lbl.gov/modelica/download.html

라이선스: 수정된 3-clause BSD. 공개 개선물에 대한 추가 조항도 있으므로 전문을 보존하고 확인할 것. https://github.com/lbl-srg/modelica-buildings/blob/master/Buildings/legal.html

v13.0.0 릴리스(2026-05-04)에서 AirFilters 패키지가 추가된 것으로 명시되고, 공식 저장소 README는 v14.0.0(2026-10-05)을 안내한다. 본 보고서는 실험 추적이 가능한 v13.0.1의 생성 문서를 기준으로 한다. 저장소 전체 용량 및 라이브러리의 정확한 모델 총수: not found. AirFilters.BaseClasses.Validation에는 5개 공개 시험 모델이 있다. https://github.com/lbl-srg/modelica-buildings/discussions/4584 ; https://build.openmodelica.org/Documentation/Buildings%40master.Fluid.AirFilters.BaseClasses.Validation.html ; https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_AirFilters_BaseClasses_Validation.html

| 모델/함수 | 검증 의도 | 검증 성격 |
|---|---|---|
| FiltrationEfficiency | 정규화 포집량 변화에 따른 효율 보간 및 상한 | 합성 램프 입력 |
| FlowCoefficientCorrection | 부하에 따른 저항 보정 | 합성 램프 입력 |
| MassAccumulation | 오염 포집 질량의 적산 | 보존 검증 |
| MassTransfer | 필터 통과 오염 물질 전달 | 구성 요소 검증 |
| PressureDropWithVaryingFlowCoefficient | 같은 압력의 유량, 저항 증가 시 감소 | 합성 압력/보정 스텝 |

검증 근거: https://build.openmodelica.org/Documentation/Buildings%40master.Fluid.AirFilters.BaseClasses.Validation.html ; https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_AirFilters_BaseClasses.html

특정 재현 인스턴스: PressureDropWithVaryingFlowCoefficient 시험에는 200 Pa 압력 램프, 정격 질량유량 0.2 kg/s, 비교 저항의 m=0.5 및 변화 보정 신호가 포함된다. 0.5 s 이전 두 저항의 유량은 같고, 이후 변동 저항 유량이 작아진다고 문서는 설명한다. 이는 물리식/구현의 단위 시험이며 외부 HEPA 실측과 일치한 검증이 아니다. https://build.openmodelica.org/Documentation/Buildings%40master.Fluid.AirFilters.BaseClasses.Validation.PressureDropWithVaryingFlowCoefficient.html

알려진 결함·주의:
1. 2025-12-10에 이전의 무조건 제곱 저항 구현이 교체되었다. https://build.openmodelica.org/Documentation/Buildings%40master.Fluid.AirFilters.BaseClasses.PressureDropWithVaryingFlowCoefficient.html
2. v13.0.x 생성 문서의 FiltrationEfficiency 서술에 효율 0.98→0.88이라는 예시가 있으나 같은 페이지에 표시된 모델의 지정 효율 배열은 0.7, 0.6, 0.5이다. 문서 서술과 코드 파라미터의 차이가 있으므로 이 숫자를 그대로 골든 정답으로 두지 않고 고정 버전의 모델 실행 결과와 식으로 확인한다. https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_AirFilters_BaseClasses_Validation.html
3. 여과 효율 보간을 계산할 수 있다고 해서 필터 등급, 미세 입자효율, 누설, 정전기 효과 및 포집 계수가 자동 검증된 것은 아니다. https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_AirFilters_BaseClasses.html ; https://doi.org/10.1039/D4EM00406J

권고하는 실행 방법(제안, 이번 연구에서는 실행하지 않음): 릴리스 태그·SHA를 잠그고 OpenModelica에서 위 Validation 패키지를 각각 simulate한다. FMI 경계에서 실제 유량, Δp, 포집량, 각 오염 물질 유출량을 내보내고, 정격값·부하·유량 지수를 교차 시험한다. 팬은 이미 쓰는 Movers와 결합한다. 질량 기반 trace substance 모델의 개수 입경을 사용하는 경우 단위 및 포집 질량의 변환을 별도 검증한다. 입자 개수와 질량을 단순 동일시하지 않는다. 저장/복구 검증 시 포집량·적산 에너지·농도·제어기 상태를 저장한다.

### O02. CONTAM — 다구역 오염 수지 독립 솔버

위 D04의 NIST 패키지를 사용한다. 구현 공개 이용조건은 public domain, 수정 고지, 무보증. Windows GUI와 Linux/Windows 실행 엔진 제공. 배포 크기·해시는 D04 참조. 공개 소스 저장소의 전체 위치와 특정 버전 빌드 재현성: not found(배포 바이너리 확인). https://www.nist.gov/services-resources/software/contam ; https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam/download-contam

사용 목적: 압력에 의한 구역 간 유량과 입자 침착/여과/농도 응답의 독립 계산. 자체 전기 팬 소비전력과 HEPA 노화 계수 검증은 별도 데이터가 필요하다. 같은 입력을 넣은 두 솔버가 일치하면 구현 교차검증이고, 실제 데이터에 일치해야 모델 유효성 검증이다.

### O03. BOPTEST — 제어기 비교용 인스턴스와 공개 API

David Blum, Javier Arroyo, Sen Huang, Ján Drgoňa, Filip Jorissen, Harald Taxt Walnum, Yan Chen, Kyle Benne, Draguna Vrabie, Michael Wetter, Lieve Helsen(2021), Building optimization testing framework (BOPTEST) for simulation-based benchmarking of control strategies in buildings, Journal of Building Performance Simulation 14(5), 586–610. https://doi.org/10.1080/19401493.2021.1986574 ; https://eta.lbl.gov/publications/building-optimization-testing

- 소스 https://github.com/ibpsa/project1-boptest ; 라이선스 https://github.com/ibpsa/project1-boptest/blob/master/license.md (수정된 BSD 3-clause, 개선물 추가 조항, 서비스 하위 라이선스 확인).
- 취득 https://ibpsa.github.io/project1-boptest/software/ (v0.9.0, 2025-11-18, ZIP 및 공개 서비스).
- 규모: 공식 v0.9.0 사례 페이지의 완료 목록 9개, 개발 중 2개. 그중 Multizone Office Simple Air, Multizone Office Complex Air, BESTEST Air가 우선 참고 대상. 실제 FMU 파일 크기와 전체 해시 not found. https://ibpsa.github.io/project1-boptest/testcases/index.html
- 가능: 동일 초기상태/외생 조건의 제어기 비교, REST API 기반 시계열 관측과 제어 입력 교환, 에너지 및 제약 KPI, 현장과 무관한 고정 회귀 인스턴스.
- 불가능: 기존 사례 목록에 반도체 클린룸 FFU/입경별 입자/필터 로딩의 실측 결합 인스턴스 not found. 에뮬레이터의 예측은 실측으로 간주하지 않는다.
- 제한: 모델 검증 및 제어 성능 평가를 구별해야 한다. 공통 경계 데이터, 초기값, 기본 제어, 평가 구간을 동결한다. 테스트 인스턴스가 바뀌면 점수를 직접 비교하지 않는다. https://ibpsa.github.io/project1-boptest/docs-userguide/introduction.html

### O04. ADRENALIN 경쟁대회: 블라인드 제어 시험의 운영 레퍼런스

ADRENALIN 2024 Smart building HVAC control competition, SINTEF 주관 BOPTEST 기반 공개 문제: https://www.adrenalin.energy/BOPTEST-Challenge-Smart-building-HVAC-control ; https://www.adrenalin.energy/

공개 규칙: 학습과 경쟁 단계에 서로 다른 경계조건을 제시하고, 2개 에뮬레이터 × typical_heat_day/peak_heat_day의 4개 평가 조합을 사용한다. 학습용 FMU는 로컬 BOPTEST v0.6.0 또는 서비스에서 사용하도록 안내했고, 경쟁 단계 제출은 서버 실행으로 제한했다. 수상자 알고리즘 BSD-3 공개 조건이 명시된다. https://www.adrenalin.energy/BOPTEST-Challenge-Smart-building-HVAC-control ; https://github.com/ibpsa/project1-boptest/releases/tag/v0.6.0

Starting kit 데이터 레코드: https://data.sintef.no/feature/fe-7d9861ec-ae6e-4947-ae43-85f27fee3cd3 ; 현재 조회한 레코드의 파일 목록은 비어 있었다. 실제 FMU 다운로드 가능 여부, 파일 크기, 전체 수상 코드 위치 및 개별 데이터 라이선스: not found. 공개 경쟁 규칙이 데이터셋의 현시점 다운로드 가능성을 보장하지 않는다.

후속 결과 논문: Harald Taxt Walnum, Balázs András Tolnai, David Blum, Jicheng Shi, Colin N. Jones, Deep Dessai, Wenbin Wang, Wenjie Xu, Sebastien Gros, Igor Sartori(2026), Smart building HVAC control challenge: experience and solutions from the ADRENALIN project, Journal of Building Performance Simulation, 1–22. https://doi.org/10.1080/19401493.2026.2656363 ; https://www.sintef.no/en/publications/publication/019df1539b7a-911a8085-9cbb-4f23-8b7a-9129a7188c90/

실제 결과의 중요한 분모는 등록 138, 학습 제출 팀 22, 최종 자격 12, 최종 제출 5, 모든 시나리오 유효 제출 3이다(논문 4.1). 최종 단계 9%라는 초록 요약과 전체 유효 제출 수를 혼동하지 않는다. 논문이 보고하는 열에너지 비용 절감은 팬 전력 절감과 다른 지표다. 여기서 재사용할 것은 대회 수치가 아니라 보류 조건·기본 제어·실행 검증·실패 분모다. 반도체 청정실 팬 에너지와 입자 제약 자체를 경쟁하는 공개 대회: not found.

## 5. 재사용 가능한 수치와 전이 제한 정리

| 자료 | 수치/운전 조건 | 범위의 의미 및 전이 | 출처 |
|---|---|---|---|
| Holder 2022 | 29.3 m³, 새 기준 저·중·고 58.8–77.1 W, CADR 79.7–111.2 cfm | PM2.5 제거와 전기입력, 반도체 개수 등급에 전이 금지 | https://doi.org/10.1111/ina.13163 |
| Holder 2022 부하 반례 | 연기 부하 CADR 4.31 cfm, W 76.1 | 압력·전력만으로 청정성을 추정하면 실패할 수 있음 | https://onlinelibrary.wiley.com/doi/10.1111/ina.13163 |
| Pistochini 2025 | 4장치, 40주, 고속 자체 차압 7.1–7.2 → 8.2–10.9 Pa | 장치 필터 차압, H14/ULPA 계수 아님 | https://doi.org/10.1039/D4EM00406J |
| Pistochini 2025 | 0.35–1 및 1–3 μm, 4.8 g 추정 포집량에서 초기 CADR의 62–63%, 69–70% | 여과 효율 노화의 실험적 반례; 특정 MERV 브랜드 | https://doi.org/10.1039/D4EM00406J |
| Zhang 2022 | 4 FFU, 최대 RPM의 70% 초과, ESP 50–150 Pa, 보고 편차 5% 미만 | 원문 추정 조건, 전체 필터 차압이나 범용 성능 보증 아님 | https://doi.org/10.1016/j.buildenv.2021.108516 |
| CONTAM 사례 | 2×24 h 평균 환기율 오차 5% 이내, 입자농도 30% 이내 | 주택 시험 사례, 피크 및 ISO 합격과 별개 | https://www.nist.gov/el/beed/nist-multizone-modeling/case-studies/case-5 |
| Buildings AirFilters | 기본 m=0.85, 1/m≈1.176 | 일반 환기용 필터를 토대로 한 코드 기본값, HEPA 보정값 not found | https://simulationresearch.lbl.gov/modelica/releases/v13.0.0/help/Buildings_Fluid_AirFilters_Data.html |
| DTU 2025 | 126 m² ISO 7, 19 위치 | 실제 산업 유사 방의 공간 계측 후보; 원시 데이터 not found | https://enris2025.org/wp-content/uploads/2025/05/ENRIS2025-Abstract_Book.pdf |

### 필요한 공개 동기 데이터의 충족 여부

| 데이터 | 팬 W | 필터 자체 Δp | 입경별 실내 제거/농도 | 실제 Q | 재실·공정 | 완전 동기 원시 파일 |
|---|---|---|---|---|---|---|
| D01 EPA | 실측 | 별도 필터 시험 | PM2.5 질량 중심 | 별도 시험/명목값, 동기 Q not found | 실험 챔버 | not found |
| D02 UC Davis | 장기 실측 | 실측, 일부 시점 무효 | 크기별 감쇠·효율 | 추정 | 설치 장소·운전 일정 | not found |
| D03 DTU | 측정 보고 | not found | 19위치 측정 보고, 크기별 표 not found | 측정 보고 | 재실 관련 측정 보고 | not found |
| D04 NIST | not found | not found | 실측 비교 보고 | 환기율 비교 | 주택 시험 | not found |
| D05 FFU 인증 | 모델별 시험 경계 확인 필요 | 통합 not found | not found | 성능표 후보 | 해당 없음 | not found |
| D07 FDD | 채널 확인 필요 | not found | not found | 설비별 데이터 사전 확인 | 일부 시험 상태 | 청정실 3종 동시 자료 not found |

각 행은 D01–D07에서 언급한 동일 출처에 근거한다. 원 자료 URL: https://catalog.data.gov/dataset/dataset-for-diy-air-cleaner-efficacy-testing ; https://doi.org/10.1039/D4EM00406J ; https://enris2025.org/wp-content/uploads/2025/05/ENRIS2025-Abstract_Book.pdf ; https://www.nist.gov/el/beed/nist-multizone-modeling/case-studies/case-5 ; https://www.amca.org/certify/amca-certified-rating-program-search.html ; https://faultdetection.lbl.gov/data/

**확립된 결과:** 실제 운전점의 풍량·압력·전기입력을 동시 측정하는 시험 체계, 입자 감쇠에 의한 CADR 정의, 오염 수지의 독립 계측 검증 방식은 재사용 가능하다. https://escholarship.org/uc/item/51t8r332 ; https://doi.org/10.1039/D4EM00406J ; https://www.nist.gov/el/beed/nist-multizone-modeling/case-studies/case-5

**일반 관행:** 시험과 모니터링 시 입자 측정·경계·상태를 기록하고 인증 데이터와 장비 곡선을 활용하며, 에너지 원단위를 동일한 서비스 조건에서 평가한다. https://www.iso.org/standard/14644-3 ; https://www.iso.org/standard/66331.html ; https://www.amca.org/certify/amca-certified-rating-program-search.html

**미확정/논쟁 및 모델 의존:** 압력 변화가 언제나 효율 저하를 예측하는지, 실험실에서 성공한 풍량 저감이 실제 생산 중 장기 제품 품질을 유지하는지, 저차압 필터에 특정 로딩 회귀식을 적용해도 되는지. 필터 부하 이후 CADR이 큰 폭으로 줄었지만 전력 변화는 작은 실험이 직접 반례다. https://doi.org/10.1111/ina.13163 ; https://doi.org/10.1039/D4EM00406J

## 6. (e) 신규 재현 벤치마크: EPA 데이터 기반 전력 예측과 청정 서비스 일치 비교

기존 일반 보고서에서 이미 실시한 Loomans Case 2/3 계산을 되풀이하지 않는다. D01의 공개 표 값만 사용한 독립적인 숫자 회귀 시험을 제안한다. 본 절 계산은 이번 조사에서 실제로 산술 확인했지만 현장 실험을 추가 시행한 것이 아니다.

### 6.1 지표와 합격의 순서

시간 구간을 h로 표시하고 실제 점유(또는 생산으로 보호해야 하는 공기 체적) V_occ,z(t) m³를 사용한다.

$$E_{fan}=\sum_j\int_0^T P_j(t)dt/1000,\quad
H_{occ}=\int_0^T\sum_z V_{occ,z}(t)dt,\quad
I_{occ}=E_{fan}/H_{occ}.$$

P_j: 중복되지 않는 팬 계량 경계의 W, E_fan: kWh, T: h, H_occ: m³·h, I_occ: kWh/(m³·h). 전체 시험 기간의 E/V_occ도 kWh/m³로 별도 기록한다. 완전 무점유라 H_occ=0이면 해당 지표는 정의 불가이며 0으로 넣지 않는다. 무점유 중에도 같은 시설의 전력을 분자에 포함한다. 점유 체적은 공급 공기 누적 체적이 아니라 보호 대상의 실제 공간 체적이다. 이 원단위는 본 보고서의 비교 규칙이며 ISO의 공식 원단위라고 주장하지 않는다. 기준 벤치마킹 참고: https://www.iso.org/standard/66331.html ; https://eta-publications.lbl.gov/sites/default/files/lbnl-3392e.pdf

청정 서비스의 동등성은 다음 선행 제약으로 정의한다(본 보고서 제안).

$$C_{z,b,\ell}(t)\le C_{max,z,b,\ell}\quad
\forall z,b,\ell,t\in\mathcal T_{protected}.$$

ℓ: 중요 측정 위치, b: 입경, T_protected: 제품 노출과 작업 시간, C_max: 개/m³. 차압·최소 풍속·온습도·배기 및 재가동 회복시간 제약도 동일하게 적용한다. 동등 목표라는 것은 같은 한계 및 서비스 기준을 만족한다는 뜻이지 모든 순간의 농도값이 동일하다는 뜻은 아니다. 청정 목표 시험 참고: https://www.iso.org/standard/14644-1 ; https://www.iso.org/standard/14644-3

### 6.2 공개 값에서 기준·보정·보류를 고정

원 데이터 출처: Holder 등 2022 Table 2, https://doi.org/10.1111/ina.13163 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9828579/ ; 공개 XLSX: https://doi.org/10.23719/1527973

| 구분 | 입력 CADR (cfm) | 실측 W | 역할 |
|---|---:|---:|---|
| 기준 B: 새 필터 저속 | 79.7 | 58.8 | 보정·기준 정책 |
| 보정 T: 새 필터 중속 | 96.9 | 67.5 | 계수 식별 |
| 보류 H1: 새 필터 고속 | 111.2 | 77.1 | 속도 전이 검증 |
| 보류 H2: 연기 부하 고속 | 4.31 | 76.1 | 로딩 시 서비스 붕괴 |

수치를 열람한 후 보류 분할을 정한 후향적 회귀 시험이며 진정한 블라인드 검증이 아니다. CADR를 팬의 실제 풍량으로 간주하는 것은 잘못이므로, 아래 M0은 CADR 세제곱을 무심코 적용하는 잘못된 방법을 검출하기 위한 기준이지 팬 상사 법칙 자체의 검증이 아니다.

$$\widehat P_0(D)=58.8(D/79.7)^3,$$

$$\widehat P_1(D)=aD+b,\quad a=(67.5-58.8)/(96.9-79.7),\quad b=58.8-a(79.7).$$

D: CADR cfm, a≈0.505814 W/cfm, b≈18.486628 W. b는 회귀 절편이며 팬 대기전력으로 해석하지 않는다. H1에 대해 M0은 159.704 W, M1은 74.733 W를 예측한다. H1 실측 77.1 W 대비 M1 절대 상대오차 약 3.07%다. M0 오차 약 107.14%. H2에 대한 M1의 외삽은 20.667 W, 실측 76.1 W 대비 오차 72.84%다. H2의 D는 보정 범위를 벗어나므로 이 외삽은 모델 사용을 정당화하지 않는다. 데이터 출처: https://doi.org/10.1111/ina.13163 ; 위 수치는 본 보고서의 계산.

따라서 필터 상태가 동일한 세 점의 적합만으로 일반화를 승인할 수 없으며, 같은 전력으로 충분한 제거 성능을 전달한다는 가정도 기각된다. H2 실측 제거량은 새 필터 고속의 약 3.88%인데 전력은 약 98.70%이다. 이 차이는 원문 연구에서 보고한 실제 연기 부하 조건의 비교이며 다른 종류 HEPA 여재로 정량 전이하지 않는다.

### 6.3 같은 청정 서비스 하의 체적 원단위 — 제한된 합성 시험

원자료 29.3 m³ 챔버를 고정하고, 다음은 본 보고서에서 명시적으로 정한 합성 비교 조건이다.

- 1 h 동안 29.3 m³ 모두를 보호할 대상으로 표시한다(실제 EPA 시험에 사람이 점유했다는 의미는 아니다).
- 시작 농도와 자연 감쇠가 같고, 추가 발생원 및 외부 오염 유입이 없는 완전혼합 챔버를 가정한다.
- 농도 기준을 C(0) 이하로 정한다. 새 필터 저속의 1 h 제거 서비스와 같은 누적 CADR을 제공하되, 후보는 높은 속도로 먼저 운전하고 이후 정지한다. 정지 전력은 예시에서 0 W로 가정한다. 실제 FFU의 정지 전력, 재가동 과도, 최소 풍량, 방 압력은 not found이며 현장 적용에는 반드시 반영한다.
- PM2.5 질량 기준의 상대 제거만 평가한다. 입경별 ISO 청정 서비스 및 실제 생산 중 동등 청정 결과는 not found. 이 합성 케이스는 기존 코드의 에너지 계산/제약 필터 검증용이다.

1 cfm = 1.69901079552 m³/h의 단위 변환을 사용하면 기준 D_B=135.41116 m³/h이다. 기간 T=1 h에서

$$A_B=D_BT,\quad k_{clean}=D_B/V\approx4.62154\ h^{-1}.$$

A_B는 추가 청정 공기 공급의 누적 체적(m³)이고, 자연 감쇠를 공통으로 제외한 최종 상대농도는 exp(-A_B/V)≈0.00984이다. 후보 j의 작동시간 비율 f_j=D_B/D_j, 0≤f_j≤1이다. 먼저 작동시키면 추가 발생원이 없는 조건에서 누적 제거량이 기준보다 작아지지 않고 마지막 순간에 같아진다. 일정한 자연 감쇠 항도 양쪽에 동일하게 작용한다. 그래서 이 제한된 모형에서는 최종 청정 서비스가 같고 중간 농도도 후보가 더 나쁘지 않다. 실제 점유자가 계속 입자를 발생시키는 조건에서는 이 관계가 성립한다고 가정하지 않는다. 감쇠 모델의 근거: https://doi.org/10.1039/D4EM00406J ; 입력값: https://doi.org/10.1111/ina.13163

$$E_j=P_j f_j T/1000,\quad I_j=E_j/(29.3\,T).$$

| 정책 | f (운전시간 비) | E (kWh/1 h) | I (kWh/(m³·h)) | 기준대비 에너지 차 | 청정 서비스 판정 |
|---|---:|---:|---:|---:|---|
| B 저속 1 h | 1.00000 | 0.058800 | 0.00200683 | 0% | 기준 |
| 중속 먼저 운전 | 0.82250 | 0.055519 | 0.00189483 | 약 -5.58% | 합성 조건 동등 |
| H1 고속 먼저 운전 | 0.71673 | 0.055260 | 0.00188599 | 약 -6.02% | 합성 조건 동등 |
| H2 연기 부하 고속 | 18.49188 | 해당 없음 | 해당 없음 | 계산 금지 | 1 h 내 목표 달성 불가 |

H2에서 1 h보다 긴 시간이 필요하다고 에너지 원단위 분모까지 변경하여 합격 처리해서는 안 된다. 만약 H2를 1 h 내내 켜면 에너지는 0.0761 kWh이지만 청정 서비스가 맞지 않으므로 에너지 절감 후보에서 제외한다. 해당 시점의 기준 CADR을 만족하는 실제 다른 장비 조합은 not found. 위 표는 Table 2 공개 값으로 만든 재현 가능한 산술 벤치마크이지 논문이 실제 이 정책들을 시행한 결과는 아니다.

### 6.4 재현 코드 (Python 표준 라이브러리)

아래 코드를 단일 파일로 옮겨 실행 가능하다. 값의 출처는 위 EPA 논문 및 카탈로그이며 외부 라이브러리가 필요 없다. 이번 조사에서 핵심 수치 산술을 계산 실행으로 확인했다. 정확한 XLSX 추출 및 원시 시간행에서 CADR 재추정은 미실행이다.

~~~python
import math

# Holder et al. (2022), Indoor Air 32(11), Table 2
# https://doi.org/10.1111/ina.13163
# CADR in cfm, active power in W
rows = {
    "B_low": (79.7, 58.8),
    "T_mid": (96.9, 67.5),
    "H1_high": (111.2, 77.1),
    "H2_smoke": (4.31, 76.1),
}
V = 29.3  # m3
T = 1.0   # h; synthetic experiment
CFM_TO_M3H = 1.69901079552
d0, p0 = rows["B_low"]
d1, p1 = rows["T_mid"]
a = (p1 - p0) / (d1 - d0)
b = p0 - a * d0

def relerr(pred, obs):
    return abs(pred - obs) / obs

for key in ("H1_high", "H2_smoke"):
    d, p = rows[key]
    cube = p0 * (d / d0)**3
    linear = a * d + b
    print(key, "cube", cube, relerr(cube, p),
          "linear", linear, relerr(linear, p))

target_dose = d0 * CFM_TO_M3H * T  # m3
print("target additional-clean-air dose", target_dose)
print("additional-cleaning final C/C0",
      math.exp(-target_dose / V))
E0 = p0 * T / 1000

for name, (d, p) in rows.items():
    f = d0 / d
    if not 0 <= f <= 1:
        print(name, "infeasible", "required duty", f)
        continue
    E = p * f * T / 1000
    I = E / (V * T)
    print(name, "duty", f, "E_kWh", E,
          "I_kWh_m3_h", I,
          "saving", 1 - E/E0)

assert rows["H2_smoke"][0] < d0
assert relerr(a * rows["H1_high"][0] + b,
              rows["H1_high"][1]) < 0.10
assert relerr(a * rows["H2_smoke"][0] + b,
              rows["H2_smoke"][1]) > 0.10
~~~

0.10은 비교용 제안 임계값이지 ISO 또는 IEST의 정확도 합격 기준이 아니다. 이 시험의 회귀 성능을 채택하려면 측정 불확실성·반복 수·실제 적용 범위에 맞춘 별도의 사전 계약이 필요하다. 3개 깨끗한 장치 조건에서 통과해도 다른 장치·부하 상태의 보장은 되지 않는다.

### 6.5 차압 및 입경 서비스가 있는 추가 벤치마크 설계

D02 UC Davis 자료가 확보되면 다음 비교를 수행한다(제안, ESI 미확보로 수치 실행 not found).

| 팔 | 보정 | 보류 | 예측·검증 |
|---|---|---|---|
| P0 압력-only | 0주 장치의 Q와 Δp | 40주 동일 장치 | 차압 변화 설명 |
| P1 로딩 저항+효율 | 0주·30주에서 각 입경 SPFE, Δp 및 직접 계측 전력 | 40주 및 별도 장치 | CADR_b, 전력, 서비스 |
| P2 공간수지 | 자연 감쇠, 팬만 작동 감쇠, 구역 체적 | 필터 작동 입경별 감쇠 | k_b 및 CADR_filter,b |
| P3 실제 공장 | 독립 장비의 새/사용 필터 맵 | 다른 필터 수명 및 공정/재실일 | 동등 청정 조건의 시설 팬 I_occ |

10주·20주 SPFE 및 차압은 알려진 누설로 보정에 사용하지 않는다. 장치 2 결측 전력의 외삽 값을 실제 측정 레이블로 사용하지 않는다. 5분 전력과 짧은 입자 시험을 같은 원시 행으로 무조건 조인하지 않는다. 근거: https://pubs.rsc.org/en/content/articlehtml/2025/em/d4em00406j

후보 평가 시 검증 목표를 고정한다.

$$NMAE_P=\frac{\sum_t|\widehat P_t-P_t|}{\sum_t P_t},\quad
RE_E=|\widehat E-E|/E,$$

$$ViolationRate=\frac{\sum_{z,b,\ell,t}\mathbf 1(C_{z,b,\ell}(t)>C_{max,z,b,\ell})\Delta t}{\sum_{z,b,\ell,t}\Delta t}.$$

첫 두 값은 무차원으로 분모가 0이면 절대 단위 오차를 따로 보고한다. 위반률은 측정 유효·보호 대상의 시간×입경×위치 가중치 정의가 고정될 때에만 비교 가능하며, 최대 피크와 위치별 위반도 병기한다. 미계측 구간은 0으로 채우지 않고 별도 coverage를 보고한다. 이들은 본 연구의 판정 제안이다. 입자 위치 및 시험의 기준: https://www.iso.org/standard/14644-3

**무효화 조건:** 보류에서 전력/에너지 오류가 사전에 정한 한계를 넘거나, 유효한 측정에서 한 입경 또는 한 중요 위치라도 허용 기준을 위반하거나, 부하 상태에 따른 제거 감소를 재현하지 못하거나, 같은 서비스 하에서 실제 기준보다 에너지를 더 사용하면 개선으로 채택하지 않는다. 입자 측정이 없거나 경계가 혼합되어 청정도 동등성 판정 자체가 불가능하면 불합격과 구별하여 not found/검증 보류로 처리한다. 실제 압력·팬 곡선의 권고 모델 전체를 물리적으로 검증한 결과: not found.

## 7. 우리 공통 물리 엔진 및 제조 시뮬레이터에 넣을 재현 패키지 설계

본 절은 연구 자산으로부터 도출한 구현 제안이다. 저장소에는 이번 보고서만 생성하며 아래는 후속 구현 명세이지 기존 파일을 변경했다는 의미가 아니다.

| 단계 | 파일/논리 자산 제안 | 골든 데이터 출처 및 허용 범위 |
|---|---|---|
| 01 manifest | source_manifest.json | 데이터 URL, DOI, 라이선스, 취득일, 원시 SHA256, 미확인 표시 |
| 02 fixture | EPA Table 2 일부의 최소 숫자 입력 | https://doi.org/10.23719/1527973 ; 실제 파일 취득 이후 시트·행 식별 |
| 03 clean service | CADR decay synthetic case | https://doi.org/10.1039/D4EM00406J ; 정의와 단위만 재사용 |
| 04 unit test | Buildings AirFilters 검증 실행 결과 | https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_AirFilters_BaseClasses_Validation.html |
| 05 solver crosscheck | CONTAM 단일/다구역 동일 입력 | https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam/contam-tutorials |
| 06 component observed | D02 ESI 입경·차압·전력 | https://doi.org/10.1039/D4EM00406J ; 공개 파일·조건 확인 후 |
| 07 integrated observed | 실제 공정/시설 팬·필터·입자 로그 | not found, 신규 계측 |
| 08 blind contract | 기준제어와 동결된 보류 시나리오 | https://www.adrenalin.energy/BOPTEST-Challenge-Smart-building-HVAC-control |

최소 메타데이터 필드: source_url, source_version, raw_sha256, license_url, observation_type(measured/simulated/derived/digitized/assumed), measurement_boundary, sample_start, sample_end, actual_flow, flow_method, fan_power_W, power_method, fan_pressure_Pa, filter_pressure_Pa, room_pressure_Pa, filter_id, load_mass_kg, loading_method, particle_bin_low_um, particle_bin_high_um, bin_type, count_raw, sample_volume_m3, count_method, location_id, occupancy, process_state, invalid_reason, uncertainty, split_id, data_coverage. 실측·추정·문헌 그림 판독·가정 및 단위를 각각 표시한다.

실험에서 관측하지 않은 값을 숫자 0으로 채우지 말고 null 및 reason=not_found를 기록한다. 계산된 Q_est와 직접 Q를 다른 열로 유지한다. 장치·입경·시각·재실/공정 별로 독립 경계 식별자를 붙인다. 공유 설비 전력은 시설 경계에서 한번만 집계한다. 단일 팬의 에너지 변화와 시설 총 에너지 변화를 구분한다.

최소 회귀 목록(제안):
- EPA clean low/mid → held-out high, loaded high 불능 분류.
- 필터 포집량 증가와 동일 Q에서 차압 상승, 같은 Δp에서 유량 감소.
- 같은 전력에서 입경별 제거 효율이 다를 때 다른 청정 상태 예측.
- 자연 감쇠와 팬 유도 침착을 중복 필터 포집하지 않는지 확인.
- 1h 시간 경계·에너지 적분 및 점유 체적시간 분모의 일관성.
- 두 구역의 공유 팬 에너지 중복 계상 방지, 변경하지 않은 공정의 청정 서비스 유지.
- 중간상태 저장·복구 시 필터 부하, 입경별 농도, 적산전력 및 스케줄의 재현.
- 실제 데이터 미확인 구간을 정답·0·통과로 처리하지 않음.

권고 우선순위: P0는 EPA 데이터 확보와 계산 회귀, Buildings AirFilters 고정 버전 실행 및 질량/개수 변환 검사다. P1은 UC Davis ESI 확보와 결측/누설 시험 필터링 및 CONTAM 교차 시험이다. P2는 실제 장비 제조사 자료와 직접 ISO 7 연구팀 또는 우리 실측실을 통해 팬·필터·입자 동기 계측을 확보하는 것이다. 이 순서는 통합 데이터 부재를 숨기지 않으면서 구현 검증부터 진행하기 위한 연구 제안이다.

## 8. 조사 한계와 보류 사항

1. 기존 일반 보고서의 blob을 읽고 주요 절과 출처 목록을 확인했다. 기존 Loomans/Faulkner/FFU LBNL 결과를 다시 계산하지 않았고 새 근거 위주로 선정했다. 다만 표준·기본 보존식·기존 Modelica 사용 경계는 필요한 만큼 유지했다.
2. EPA XLSX는 정부 카탈로그의 실제 다운로드 주소와 이용약관을 확인했지만 바이너리 내용, 전체 행, 파일 크기·체크섬은 확인하지 못했다. 수치 벤치마크는 논문 Table 2에 근거하며 XLSX를 실행했다고 주장하지 않는다.
3. UC Davis 논문/Methods/Results/보충자료 번호와 데이터 가용성 문장을 공개 검색의 본문 추출로 확인했다. 직접 출판사 열기는 403, ESI 후보 직접 열기는 캐시 실패했다. 논문과 보충자료에 필요한 결과가 있다는 저자의 진술을 인용할 뿐 실제 보충표를 다운받거나 원시 데이터와 대조했다고 주장하지 않는다.
4. DTU 자료는 공개 학회 초록 p.55로 확인했고 PDF 이미지 조회는 캐시 실패했다. 논문급 실측 표와 공개 원시 데이터는 not found.
5. NIST CONTAM 및 Modelica Buildings, BOPTEST는 다운로드/소스 및 공식 실행 예제의 존재와 조건을 확인했으나 실제 솔버·FMU를 설치하거나 실행하지 않았다.
6. 상용 공기청정기/일반 HVAC/주택 및 학술대회 자료를 포함한 것은 사용자의 추가 지시가 없는 상태에서 근접 검증 자산을 찾기 위한 범위 결정이다. 반도체 현장 수치 전이 및 ISO 청정등급 대체는 금지한다.
7. 통합 공개 데이터와 실제 점유 중 반도체 제품 수율까지 같은 조건으로 유지하며 측정한 공개 원단위: not found. 본 보고서의 EPA 비교는 공개 측정값을 이용한 후향적 합성 시험이고 청정 서비스와 실제 운전 안전에 대한 독립 현장 검증은 아니다.

## 9. 최종 권고 — 이 관점이 우리 사례에 바꾸는 것

| 우리 사례에 반영할 변경 | 재사용 근거 URL |
|---|---|
| 먼저 공개 EPA XLSX와 데이터 사전 취득; 깨끗한 속도 보류와 부하 상태 실패를 별개 회귀 시험으로 고정 | https://doi.org/10.23719/1527973 ; https://catalog.data.gov/dataset/dataset-for-diy-air-cleaner-efficacy-testing ; https://doi.org/10.1111/ina.13163 |
| 필터 차압 증가만으로 청정 서비스를 판단하지 말고 입경별 효율 상태·누설을 독립 관리; 40주 자료의 유효 시점만 사용 | https://doi.org/10.1039/D4EM00406J ; https://onlinelibrary.wiley.com/doi/10.1111/ina.13163 |
| 실제 FFU 응답면은 직접 시험 조건 및 압력 경계를 갖춘 성능표로 한정 | https://doi.org/10.1016/j.buildenv.2021.108516 ; https://escholarship.org/uc/item/51t8r332 ; https://www.amca.org/certify/amca-certified-rating-program-search.html |
| 기존 Modelica에 AirFilters를 재사용하고 지수/효율/포집 검증을 버전 잠금; 무조건 제곱 저항을 피함 | https://github.com/lbl-srg/modelica-buildings/discussions/4584 ; https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_AirFilters_BaseClasses.html ; https://build.openmodelica.org/Documentation/Buildings%40master.Fluid.AirFilters.BaseClasses.PressureDropWithVaryingFlowCoefficient.html |
| 다구역·침착 수지의 교차 검증을 CONTAM으로 분리; 평균과 순간 피크를 별도 검증 | https://www.nist.gov/el/beed/nist-multizone-modeling/case-studies/case-5 ; https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam/download-contam |
| 국소 중요 위치별 청정도·재실 조건을 계측하고 DTU 19지점 시험을 데이터 확보 후보로 지정 | https://enris2025.org/wp-content/uploads/2025/05/ENRIS2025-Abstract_Book.pdf ; https://www.iso.org/standard/14644-3 |
| 공유 팬의 계측 스키마와 결함 모드를 구분하고, 합성·실험·현장 자료에 별도 증거 등급 부여 | https://faultdetection.lbl.gov/data/ ; https://doi.org/10.25984/1881324 |
| 같은 청정 제약이 만족될 때만 점유 체적시간으로 나눈 에너지 비교; 달성 불능 팔에 절감률을 부여하지 않음 | https://www.iso.org/standard/66331.html ; https://doi.org/10.1111/ina.13163 ; https://doi.org/10.1039/D4EM00406J |
| 기준 제어, 보류 경계조건, 실행 결과 제출, 유효/무효 분모를 동결하는 경쟁형 평가 계약 도입 | https://doi.org/10.1080/19401493.2021.1986574 ; https://www.adrenalin.energy/BOPTEST-Challenge-Smart-building-HVAC-control ; https://doi.org/10.1080/19401493.2026.2656363 |
| 통합 검증 공백은 별도 미충족 항목으로 유지하고 실제 HEPA/ULPA 및 공정 환경의 동기 계측을 신규 확보 | https://escholarship.org/uc/item/51t8r332 ; https://www.iso.org/standard/14644-3 ; https://doi.org/10.1039/D4EM00406J |
