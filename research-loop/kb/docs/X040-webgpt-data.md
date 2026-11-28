---
id: X040-webgpt-data
question_id: X040
domain: common-engine
source: webgpt-data
title: 물성치 외삽과 상변화 경계
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #17 — 물성치 표가 적용 범위를 벗어났는데도 그럴듯한 온도와 압력 결과를 내는 문제를 막기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X040 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공통 물리 엔진의 물성 조회 거부 판정 — 공개 데이터 · 벤치마크 · 오픈소스 자산 조사

조사일: 2026-11-28. Deep Research 미사용. GitHub 플러그인으로 선행 총론 research-loop/results/X040/webgpt.md(master, blob 93b8100c6b332375b17c5a0633402fab13873832, 806행)를 열람했다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X040/webgpt.md . 선행편이 이미 물성 계약, Helmholtz EOS, 품질/flash/잔차, 원논문의 유효 범위, 물의 86점 계산 실험을 정리했으므로 여기서는 이를 되풀이하지 않고 **실제로 확보할 수 있는 검증 자산, 실측의 독립성, 데이터의 결함, 실행 가능한 벤치마크 및 라이선스**에 한정한다. 다만 그 자산을 사용하기 위한 최소한의 수식과 재현 조건은 포함한다.

## 0. 판정 요약

- 첫 번째 확보 대상은 NIST ThermoML/Data Archive(2021, DOI https://doi.org/10.18434/mds2-2422 )이다. 공개 자료는 약 269만 데이터점이나, NIST 내부 오류 플래그가 배포 파일에 포함되지 않는다. 즉 무심사 정답지로 사용하면 안 된다. https://www.nist.gov/people/demian-riccardi ; https://trc.nist.gov/ThermoML/
- 두 번째는 CoolProp의 유체별 REFPROP 비교 그림과 생성 스크립트, flash round-trip consistency plot, 습공기 테스트 코드이다. 이는 **공식 구현 회귀시험**이며 동일 EOS를 공유하는 비교는 독립 실험 정확도와 다르다. https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html ; https://coolprop.org/apidoc/CoolProp.Plots.ConsistencyPlots.html ; https://coolprop.org/_static/doxygen/html/_cool_prop-_tests_8cpp_source.html
- 세 번째는 teqp의 자동미분/평형 추적과 NIST의 고정 DOI 재현 패키지(PC-SAFT 보조식 및 h-s flash)이다. 독립 알고리즘 검산과 실패 원인 분리에 사용한다. https://www.nist.gov/publications/implementing-equation-state-without-derivatives-teqp ; https://catalog.data.gov/dataset/reproducible-code-for-fitting-ancillary-curves-for-the-pc-saft-equation-of-state ; https://doi.org/10.18434/mds2-2533
- 네 번째는 논문별 미사용 실측점의 선별이다. 예: CO2 포화압/포화액 밀도 각 14점, 질소/건조 공기 음속 71/140점, CO2+CH4 임계 인접 밀도 180점, 물+CO2 공존상 밀도 273점, 물+EG 혼합액 밀도/점도/열용량 77/77/95점. 원자료는 아래 §2. 실측이 원 EOS 또는 후속 모델의 피팅에 쓰였는지 확인 전에는 독립 검증 후보로만 분류한다.
- 이번 추가 수치 시험: CoolProp 공개 CO2 포화압 JSON과 별도 비체적 이동 없는 Peng–Robinson(PR) 근사식을 이용해 102개 T,p 상태점을 실제 계산했다. 제안 guard 적용 후 59 허용, 43 거부. 근을 찾는 것만 조건으로 하면 거부점 43개에서도 양의 체적을 얻었다. 3건의 결함 주입은 모두 탐지했다. 이는 제품 엔진/REFPROP/CoolProp 실행 또는 실측 정확도 증명이 아니다. §6에 재현 코드와 제한을 기록한다.

프로젝트 문맥: 내부 brief와 사용자가 제공한 상태(2026-11-23 자체평가 65/100, 불확실성/실측 피드백 4/10, 승인된 독립 실험 정확도 없음; 온도 키트 1,202점 및 석고 흡착 37점 비교)를 가정한다. 공개 URL: not found(내부 측정). 물성 시험은 CAD 영역 식별이나 실제 건조/열처리/반응장 전체 검증을 대신하지 않는다. 우선 순위는 물·수증기, 질소, 건조/습공기, CO2, 물-글리콜계로 정하고, CO2 혼합물은 경계 탐지 능력 검증용 확장 사례로 채택했다. 실제 장비 유체 목록과 사용 목적별 허용 오차: not found.

## 1. 근거를 서로 대체하지 않는 검증 자산 분류

| 등급(본 보고서 제안) | 자료의 실제 성격 | 검증 가능한 것 | 검증 불가능한 것 |
|---|---|---|---|
| E0 | 수학적 항등식, 인위 오류 주입, 단위·범위 음성 사례 | 코드 계약·오류 전달 | 물리 모델 정확도 |
| E1 | IAPWS/원 EOS 공식 검증표 및 소스 기반 계산값 | 단위, EOS 계수 구현, 회귀 | 식의 실험적 적합도 |
| E2 | CoolProp vs REFPROP 동일/유사 EOS, teqp의 독립 미분/flash 구현 | 구현·수치 알고리즘 차이, 경계 처리 | 공유 모델의 구조적 편향 제거 |
| E3 | 실험 자료 중 모델 피팅에 사용된 점 또는 사용 여부 미확인 | 문헌과의 일치, 모델 재현 | 엄격한 out-of-sample 정확도 |
| E4 | 독립 실험으로 확인되고 파라미터/모델 선택 전에 격리된 점 | 특정 물성·상·범위에서의 예측 정확도 | 다른 유체/상/공정에 대한 전역 보증 |
| E5 | 실제 공정 장비의 별도 계측, 교정·검증 분리 | 의도된 공정 모델 및 제약 충족 | 다른 공정으로의 자동 일반화 |

E0~E5는 연구자가 제안한 분류이지 표준 등급은 아니다. 분류의 근거는 ThermoML의 원 실험 추출 성격과 한계, REFPROP의 평가 모델, CoolProp의 동일 EOS 비교 방식, 블라인드 예측 대회이다. https://trc.nist.gov/ThermoML/ ; https://www.nist.gov/programs-projects/reference-fluid-thermodynamic-and-transport-properties-database-refprop ; https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html ; https://www.nist.gov/publications/sixth-industrial-fluid-properties-simulation-challenge

**확립:** 물성 예측값은 실측과 동일 자료가 아니다. 순수 물질의 포화 T,p는 두 상의 양을 고정하지 못하며, 미분에는 경로/상이 필요하다. https://coolprop.org/coolprop/HighLevelAPI.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html

**통상 구현:** 공개 EOS 계수, 모델별 유효 영역과 검증표, 독립 flash/미분 코드 비교. **조건부:** 포화 보조식의 높은 수치 정확도는 기반 EOS에 대한 것이고 실험 불확실성은 별개이다. https://coolprop.org/coolprop/Cubics.html ; https://www.nist.gov/publications/super-ancillary-equations-cubic-equations-state

**제안:** E0–E2를 통과해도 E4로 승격하지 않는다. 모델이 근거 없이 편한 상관식으로 내려가는 동작을 금지하고, 거부 상태·미검증 상태·정식 검증 상태의 증거를 별도 집계한다.

## 2. 공개 실험 자료: 확보와 검증 범위

### 2.1 ThermoML/Data Archive — 가장 먼저 내려받을 원자료 묶음

Riccardi, Trautt, Bazyleva, Paulechka, Diky, Magee, Kazakov, Townsend & Muzny (2022), Journal of Computational Chemistry 43(12), 879–887, https://doi.org/10.1002/jcc.26842 ; NIST 원고 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933505 ; https://www.nist.gov/publications/towards-improved-fairness-thermoml-archive . 형식의 IUPAC 기준: Frenkel et al. (2006), Pure and Applied Chemistry 78(3), 541–612, https://doi.org/10.1351/pac200678030541 .

| 항목 | 확인한 자료 |
|---|---|
| 출처/범위 | 약 2003년부터 2019년 논문까지 JCED, JCT, FPE, Thermochimica Acta, IJT 다섯 저널. 2020-09-30 추출본. https://catalog.data.gov/dataset/thermoml-data-archive |
| 크기 | 약 2.69 million points(물성·열화학 포함 전체 수; 우리 유체의 행 수나 독립 상태 수가 아님). https://www.nist.gov/people/demian-riccardi . 압축 바이트 수·우리 유체 subset 전체 행 수: not found(실제 다운로드/전수 집계 미수행). |
| 다운로드 | DOI https://doi.org/10.18434/mds2-2422 ; https://data.nist.gov/od/ds/mds2-2422/ThermoML.v2020-09-30.tgz ; SHA256 https://data.nist.gov/od/ds/mds2-2422/ThermoML.v2020-09-30.tgz.sha256 |
| 스키마 | https://data.nist.gov/od/ds/mds2-2422/ThermoML.xsd ; JSON/XML, DOI prefix/suffix별 파일; JSON의 XML MD5는 파일 동등성 확인에 사용. https://catalog.data.gov/dataset/thermoml-data-archive |
| 접근 | https://trc.nist.gov/ThermoML/ 및 https://trc.nist.gov/ThermoML/Browse ; API는 metadata 검색 중심이므로 대량 수치 추출은 로컬 archive를 사용. |
| 라이선스 | 카탈로그 license는 https://www.nist.gov/open/license . 저널 자료는 출판사 허락으로 제공됨. https://www.nist.gov/mml/acmd/trc/thermoml/thermoml-archive . 모든 개별 논문/원표·파생 DB 재배포가 MIT/CC0라고 해석할 수 없음. 원자료 재배포의 항목별 계약 확인은 not found. 다운로드 URL, hash, DOI와 자체 스키마를 저장하고 원문 전체 공개 미러링은 권리 확인 후에만. |
| 알려진 결함 | 공개 archive는 SOURCE의 일부이며 내부 flawed/corrected/error 상태가 누락된다. 추출 표현의 정확성 점검과 값의 비판적 평가를 혼동하지 말 것. NIST 자체가 사용자에게 별도 확인을 요청한다. https://trc.nist.gov/ThermoML/ ; https://www.nist.gov/mml/acmd/trc/thermoml |
| 가능/불가능 | 원 실험의 물성·상·조성·온도·압력·측정 방법·불확실성의 증거화 가능. 임의 상태의 정답 생성, 모든 유체/물성/상 coverage, 특정 모델에 대한 독립성 자동 보증은 불가. |

ThermoML 데이터점에는 0.95 confidence level의 expanded uncertainty가 붙을 수 있으며, 변수 불확실성의 전파 및 방법/데이터 일관성에 따른 TRC 추정이 반영된다는 설명이 있다. 단, 논문 원 측정의 불확실성인지, TRC 재평가 추정인지 필드를 구별한다. https://trc.nist.gov/ThermoML/ . raw 숫자를 자동 채점하기 전에 DOI별 erratum, 단위, 상의 의미, 시료 순도, 방법과 uncertainty type을 검토한다.

추천 ingest: archive hash 검증 → DOI별 JSON/XML parse → compounds, phase, constraints, variables, properties, NumValues, uncertainty mapping → 원래 값·단위 및 SI 변환을 함께 보관 → 동일 DOI/실험 run 묶음 생성 → 원문과 대조 → 제외 이유 기록 → 모델의 피팅 문헌 목록과 비교하여 train/holdout 고정. 분할을 개별 숫자 랜덤으로 하면 같은 장비·시료·isotherm이 양쪽에 섞일 수 있으므로 논문/실험 캠페인 단위로 분리한다(프로젝트 제안).

### 2.2 직접 접근 가능한 논문별 후보(실험 데이터)

아래 수는 각 ThermoML 논문 페이지의 dataset point counts를 실제로 확인해 합산한 것이다. 같은 상태점에 물성이 여러 개 있으면 중복 집계된다. 각 URL의 JSON 및 ThermoML 링크로 획득하며 라이선스는 §2.1의 NIST/출판사 구분을 따른다. archive 내부 오류 상태가 없고 원시 센서 시간열이 아니라 출판값이라는 공통 한계가 있다. 파일의 바이트 수와 원시 수치의 실제 bulk 추출·검증은 not found(미수행). Saleh JSON 직접 열기는 cache miss였으므로 이번 조사에서 모든 수치 행을 다운로드했다고 주장하지 않는다.

| ID / 논문(저자·연도·학술지) | 데이터점 및 측정창 | 출판 측정 불확실성 | 무엇을 검증 / 무엇을 못 검증 | 취득 URL |
|---|---|---|---|---|
| D01 Saleh & Wendland (2005), J. Chem. Eng. Data 50(2), 429–437 | 물 압축액 ρ 23; N2 유체 ρ 58; CO2 포화 p 14, 포화액 ρ 14, 유체 ρ 47; R134a 포화 p 24, 포화액 ρ 24, 유체 ρ 78. 전체 282점(관심 물/N2/CO2 156). 첫 시험 −40~90°C, ≤60 bar; 장비 범위 −60~250°C, ≤200 bar, 10–2000 kg/m³. 정자기 부력/정적 셀 | T 0.02 K, p 5 mbar=0.5 kPa, ρ 0.013%+0.01 kg/m³(논문 추정; coverage 상세 not found) | 순수 유체 밀도, CO2 포화 경계 위치 및 액상 단위. 포화증기 ρ, cp, μ, 임계 전역은 검증 불가. 장비 한계를 각 점의 실측창으로 확대 금지. | https://trc.nist.gov/ThermoML/10.1021/je0497496.html ; https://doi.org/10.1021/je0497496 |
| D02 Meier & Kabelac (2016), J. Chem. Eng. Data 61(11), 3941–3951 | 압축 질소 음속 71점, N2/O2/Ar 합성 건조공기 140점. 각각 275–400 K, 240–420 K; p≤100 MPa. double-path pulse-echo | 95% expanded: T 2.1 mK, p 50 ppm, 음속 N2 80 ppm(0.008%), 공기 110 ppm(0.011%) | 단상 도함수의 실험적 검증 후보. 압력/조성 변동; 습공기 또는 액/기 포화 및 임계점 검증 불가. 합성 공기를 표준 pseudo-pure Air와 동일시하지 말 것. | https://trc.nist.gov/ThermoML/10.1021/acs.jced.6b00720.html ; https://doi.org/10.1021/acs.jced.6b00720 |
| D03 Yang, Wang & Li (2016), Fluid Phase Equilibria 418, 94–99 | CO2+CH4, z_CO2=0.950 mol/mol, ρ 180점(기상 6, 액상 5 및 16, fluid 라벨 153). 301.15 K, 2–12 MPa 비교 및 300.15–313.15 K, 8–10 MPa 구간 비교. 단일 sinker | k=2: T 35 mK, p 3.4 kPa, ρ 0.033%, 조성 <0.001 몰분율 | 임계 인접 민감도, 실제 혼합물/순수 유체 분기. 저자 GERG-2008 비교에서 301.15 K 대체로 약 1%, 8–10 MPa 구간 편차 5% 이내; 모델 차이가 계측 오차보다 커질 수 있는 실제 사례. 순수 CO2 임계점, 전체 혼합비, 전체 bubble/dew/수송은 검증 불가. | https://trc.nist.gov/ThermoML/10.1016/j.fluid.2015.08.029.html ; https://doi.org/10.1016/j.fluid.2015.08.029 |
| D04 Sima, Feroiu & Geana (2011), J. Chem. Eng. Data 56(12), 5052–5059 | CO2+ethanol VLE 36, 임계압력 10, 임계온도 10 = 56 property records. 333.2,343.2,363.2,373.2 K, 1.1–14.1 MPa; 임계 자료 9.1–13.9 MPa. 셀/GC | 상세 숫자 not found(공개 페이지 요약) | 조성에 따라 달라지는 bubble 압력/임계 궤적. 두 임계 property records는 같은 상태일 수 있다. 모델 피팅에 사용된 자료, 논문 내 density 예측을 실측 밀도로 잘못 읽지 않기. y_i 데이터 completeness는 raw 확인 전 not found. | https://trc.nist.gov/ThermoML/10.1021/je2008186.html ; https://doi.org/10.1021/je2008186 |
| D05 Efika, Hoballah, Li, May, Nania, Sanchez-Vicente & Trusler (2016), J. Chem. Thermodyn. 93, 347–359 | CO2+H2O 공존상 밀도, 액 116, 기 106, 액상 혼합물 1/2 각각 29,22=273 기록; 293–450 K, ≤64 MPa; 평형셀/진동관 | 평균 standard uncertainty CO2-rich 1.5 kg/m³, aqueous 1.0 kg/m³ | 상분리·두 상 모델 선택·미지원 LLE 거부. Gernert–Span EOS가 수상 ρ 최대 13 kg/m³ 과소평가, CO2-rich 5 kg/m³ 이내라는 논문 비교. 조성/양·수송·상전이 속도 검증 불가. | https://trc.nist.gov/ThermoML/10.1016/j.jct.2015.06.034.html ; https://doi.org/10.1016/j.jct.2015.06.034 |
| D06 Yang, Ma, Jing & Tang (2003), J. Chem. Eng. Data 48(4), 836–840 | EG+water 액상 전 몰분율, 273.15–353.15 K. 혼합 ρ 77, μ 77, molar cp 95; 순수 EG 7,7,9 = 전체 272 records | 숫자 not found(요약; 원 논문과 개별 uncertainty 확인 필요) | 냉각수 단상 근사, 단위 및 몰/질량 조성 변환. 동결선·기포점·부식방지제 혼합·고압 데이터 보증 불가. | https://trc.nist.gov/ThermoML/10.1021/je020140j.html ; https://doi.org/10.1021/je020140j |
| D07 Sagdeev, Fomina & Abdulagatov (2017), Fluid Phase Equilibria 450, 99–111 | 순수 propylene glycol 298–452 K, ≤245 MPa, ρ 48+10=58; μ 48+13=61; 119 records; 부력/낙구/비중병/모세관 | k=2, 95%: ρ 0.15–0.30%, p 0.05%, T 0.02 K, μ 1.5–2.0% | 압력 의존 수송 근사 검산. 물+PG 용액 또는 동결/포화 경계 보증 불가. 논문 자체 모델에 대한 독립성 없음. | https://trc.nist.gov/ThermoML/10.1016/j.fluid.2017.07.006.html ; https://doi.org/10.1016/j.fluid.2017.07.006 |
| D08 Sun & Teja (2004), J. Chem. Eng. Data 49(5), 1311–1317 | PG/DPG/TPG+water, ρ, μ, k, 290–460 K, glycol 25–100 mol%; 순수 PG k 9, μ 10점 확인. 전체 count not found(전수 미집계) | 상세 수치 not found | 냉각수 농도별 수송 검증 후보. 질량 25%와 몰 25% 구분; 동결점과 저농도/고압 보증 불가. 저자의 대응상태 외삽 가능성 논의는 자체 정확도 보증과 다름. | https://trc.nist.gov/ThermoML/10.1021/je049960h.html ; https://doi.org/10.1021/je049960h |

D01, D02처럼 기존 순수 유체 기준 EOS보다 늦게 발표된 실험은 holdout 후보 우선순위가 높다. 다만 후속 라이브러리의 fit·보조식·교정에 쓰였는지는 별도 문헌/버전 확인 전 not found. D03은 혼합 모델의 어려운 영역에서 실제 편차를 보여주지만 혼합물 전체 accuracy 추정에 사용하면 안 된다. D05는 미지원 다액상 상태를 알려주는 좋은 예다. 데이터의 실측 정확도 등급은 원 논문과 해당 모델 fit 목록의 대조가 완료된 후 확정한다.

습공기에는 별도 FTIR 실험 논문 *Water Vapor Concentration Enhancement in Compressed Humid Air Measured by Fourier Transform Infrared Spectroscopy* (2007), J. Chem. Eng. Data 52(5), 1672–1677이 있다. DOI https://doi.org/10.1021/je700057x . 장비 10–150°C, ≤25 MPa; standard uncertainty T 0.02 K, p 3.2 kPa, enhancement factor 0.13–1.15%. 공개 원자료 기계 판독 가능 링크·점수·개별 데이터 재배포 권리 및 저자 전체 명단(이번 접근 결과에서 미확인): not found. 따라서 이 자료는 후보 논문만 등록하고 정량 holdout에는 넣지 않는다. 공개 원자료가 확보되기 전에는 §4.2의 습공기 코드 테스트를 실험 데이터로 세지 않는다.

## 3. 참조 모델, 근사 표, 실험의 불확실성을 분리할 것

### 3.1 공개 reference formula의 조건을 metadata로 만들기

선행 총론의 표를 복제하지 않고, 위 실험/benchmark를 어느 모델에 붙이는지 최소 항목을 정리한다. 숫자는 출판자가 보고한 해당 범위의 모델 추정이며 통일된 95% coverage로 간주할 수 없다.

| reference / 논문 | 범위와 물성 불확실성 예 | 사용할 데이터 / 판정 |
|---|---|---|
| 물 IAPWS-95, Wagner & Pruß (2002), J. Phys. Chem. Ref. Data 31, 387–535; IAPWS R6-95(2018) §§5–7 | 녹는선부터 1273 K, ≤1000 MPa, 안정 유체. ρ 등 영역별 Fig.1–4; 임계 cp/w 확정 단일 uncertainty not found. https://doi.org/10.1063/1.1461829 ; https://iapws.org/technical-guidance/release/IAPWS-95 | D01 압축액, 공식 계산표(E1). IF97과 비교해도 독립 실험(E4)은 아님. |
| 물 IF97, R7-97(2012), §§3–12 | 273.15–1073.15 K, ≤100 MPa 및 고온 별도 2273.15 K, ≤50 MPa; 구역별 식과 uncertainty. https://iapws.org/technical-guidance/release/IF97-Rev | 영역 1/2/3/4/5 경계 및 backward equations의 회귀 자산. 동일 EOS 또는 동일 참조 자료 사용 여부 기록. |
| N2 Span, Lemmon, Jacobsen, Wagner & Yokozeki (2000), JPCRD 29(6), 1361–1433 | 63.151–1000 K, ≤2200 MPa; 원논문의 영역별 ρ uncertainty(예: 저압 약 0.02%, 고압 최대 약 0.6%)를 조건부 기록하고 D02 음속에 숫자를 전용하지 않음. https://doi.org/10.1063/1.1349047 ; https://www.nist.gov/publications/reference-equation-state-thermodynamic-properties-nitrogen-temperatures-63151-1000-k | D01/D02. 고압 공기의 대체 물성으로 무조건 사용 금지. |
| 표준 건조공기 Lemmon, Jacobsen, Penoncello & Friend (2000), JPCRD 29(3), 331–385 | 고화점 59.75 K부터 2000 K, ≤2000 MPa. ≤873 K 및 ≤70 MPa에서 ρ 0.1%, w 0.2%, cp 1%; 더 높은 영역은 질소 기반 예측 포함, ρ 0.5–1%. N2/Ar/O2 조성 혼합식은 고화점~1000 K, ≤100 MPa 전 조성; bubble/dew p 대체로 1% 추정. https://doi.org/10.1063/1.1285884 ; https://www.nist.gov/publications/thermodynamic-properties-air-and-mixtures-nitrogen-argon-and-oxygen-60-2000-k-pressures | D02 합성 공기 조성 일치 검사, 저온 상포락선 separate. 고온 추정 범위와 실측 범위 구분. |
| CO2 Span & Wagner (1996), JPCRD 25(6), 1509–1596 | 216.592–1100 K, ≤800 MPa 안정 유체; 산업 구간 T≤523 K, p≤30 MPa에서 ρ 0.03–0.05%, w 0.03–1%, cp 0.15–1.5% 추정. https://doi.org/10.1063/1.555991 ; https://pubs.aip.org/aip/jpr/article-abstract/25/6/1509/241777/A-New-Equation-of-State-for-Carbon-Dioxide?redirectedFrom=fulltext | D01, §6 공개 p_sat 계수; D03은 혼합 EOS 별도. CoolProp JSON T_max=2000 K는 원문 1100 K와 동일 보증이 아님. |
| 습공기 Herrmann, Kretzschmar & Gatley (2009), HVAC&R Research 15, 961–986; ASHRAE RP-1485 | 공식 모델 T 130–623.15 K, p 0.01 kPa–10 MPa, W 0–10 kg_w/kg_da; 모델 전역의 실험 불확실성 숫자 not found. https://doi.org/10.1080/10789669.2009.10390874 ; https://coolprop.org/fluid_properties/HumidAir.html | §4.2 검증 스크립트. 과포화·착상·안개와 단상 기체를 구분. |
| 물-글리콜 CoolProp INCOMP 및 fitting reports | 유체별 조성 기준과 T 범위. 예: AEG의 체적분율 0.10–0.60, −35~100°C, 별도 동결선; 원자료/fit error 및 independent uncertainty는 유체별 확인. https://coolprop.org/fluid_properties/Incompressibles.html | D06/D08. 동일 이름이라도 농도 basis 및 첨가제 불일치면 not applicable. |

수송식은 별도 계약: 물의 μ [Pa·s] IAPWS 2008의 유효 구간별 uncertainty <1%~7%; k [W/(m K)] IAPWS 2011 <1%~6%, 둘 모두 최대 온도 1173 K까지의 상태별 제한. https://www.nist.gov/publications/new-international-formulation-viscosity-h2o ; https://www.nist.gov/publications/new-international-formulation-thermal-conductivity-h2o . 질소/아르곤 및 공기/산소의 μ,k에 대해 Lemmon & Jacobsen (2004), International Journal of Thermophysics 25, 21–69, 일반 영역에서 각각 약 2%, 5% 내외이고 임계 인접 제외. https://doi.org/10.1023/B:IJOT.0000022327.04529.f3 . CO2의 k 식은 Huber, Sykioti, Assael & Perkins (2016), JPCRD, https://doi.org/10.1063/1.4940892 , 삼중점~1100 K, ≤200 MPa; μ Laesecke & Muzny (2017), JPCRD, https://doi.org/10.1063/1.4977429 . 원 EOS 범위와 수송식 범위 중 작은 교집합으로 제한하고, 전 범위 단일 오차 및 프로젝트 검증 tolerances: not found.

### 3.2 계수·표의 유효성 계약

각 source는 별도 ID, 공식 계수 hash 및 입력/출력의 단위를 가져야 한다. 특히 근사표의 오차는 "원 EOS에서 샘플링한 테이블에 대한 오차"이고, 모델 자체 실험 오차와 별개이다. CoolProp의 tabular backend 설명: https://coolprop.org/coolprop/Tabular.html . PR/SRK cubic superancillary는 해당 cubic EOS 수치값 대비 상대 오차 10^−3 미만이라고 문서화되어 있으며 T≤Tc인 순수 유체의 온도 기반 사용에 한정된다. 이 숫자를 CO2 실측 오차로 취급하지 않는다. https://coolprop.org/coolprop/Cubics.html

NIST WebBook 유체 서비스 https://webbook.nist.gov/chemistry/fluid/ 는 상태별 계산표를 손쉽게 획득할 수 있는 reference-output 자산이다. 모든 출력에 raw experiment DOI가 붙어 있는 실측 archive로 취급하면 안 된다. 접근은 웹, 생성 가능한 행 수는 질의 설정에 따름, bulk row count not found, 이용 권리 https://www.nist.gov/open/license 및 사이트 권리 표시를 준수. reference convention·질의 온도/압력 증가분·단위·생성일을 고정. 상경계 주변의 reference table을 얻고 회귀시험에 이용하되, 보간의 셀이 경계를 가로지르면 원 EOS/flash로 전환하거나 거부한다.

## 4. 공개 소프트웨어 및 회귀/재현 자산

### 4.1 CoolProp 및 REFPROP — 접근과 라이선스를 분리

| 자산 | 얻는 법 / 라이선스 / 크기 | 직접 활용 / 제한·결함 |
|---|---|---|
| CoolProp | https://github.com/CoolProp/CoolProp ; https://coolprop.org/contents.html ; Python pip install CoolProp 또는 source checkout. MIT(저작권·허가 고지 유지): https://github.com/CoolProp/CoolProp/blob/master/LICENSE . Bell, Wronski, Quoilin & Lemort (2014), Ind. Eng. Chem. Res. 53, 2498–2508, https://doi.org/10.1021/ie4033999 . 정확한 선택 release의 byte size·총 fluid count: not found(본 조사에서 고정 release 전수 조사 미수행). | HEOS/IF97/INCOMP, 별도 HAPropsSI, phase/derivative API. 버전별 지원차 존재, 강제 상 오류 가능; raw backend 숫자만 승인하지 않음. https://coolprop.org/coolprop/HighLevelAPI.html ; https://github.com/CoolProp/CoolProp/blob/master/Web/coolprop/LowLevelAPI.rst |
| CoolProp 유체 JSON | 예 https://github.com/CoolProp/CoolProp/blob/master/dev/fluids/CarbonDioxide.json . GitHub 플러그인으로 읽은 실제 blob 813d4838eaa7f3e6195160a6c53d4dee8dcc3906, §6에서 6계수 사용. MIT 저장소. 모든 fluid JSON 개수/bytes: not found. | 계수·단위·EOS 출처·보조식/metadata 추출. 모델의 max temperature만으로 원 논문의 검증 범위를 늘리지 않음. 물성별 uncertainty 및 실제 독립 실험 자료는 별도. |
| NIST REFPROP 10.0(SRD 23) | https://www.nist.gov/programs-projects/reference-fluid-thermodynamic-and-transport-properties-database-refprop ; https://www.nist.gov/srd/refprop ; https://doi.org/10.18434/T4/1502528 ; Huber et al. (2022), Ind. Eng. Chem. Res., https://doi.org/10.1021/acs.iecr.2c01427 . 공식 제품 페이지에 v10.0 순수 147개, 의사순수 5개, 혼합 최대 20성분. 유료 단독/site/distributor license. 가격·10.1 실제 출시 상태는 이번 조사에서 확정하지 않음. | 평가된 EOS/수송식, DLL, 소스 제공은 구매/계약 범위. 문서 공개 ≠ 프로그램 오픈소스 ≠ 재배포 권리. 같은 EOS를 쓰면 독립 실험 아님. 포화·고압·임계의 수치 오류/지원 제한은 함수별 체크. https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html |
| REFPROP wrapper/문서 | https://github.com/usnistgov/REFPROP-wrappers ; https://pages.nist.gov/REFPROP-docs/ ; https://coolprop.org/coolprop/REFPROP.html . 공개 wrapper와 문서의 개별 라이선스는 각 repository notice 확인, wrapper license 전문/정확한 패키지 bytes not found. REFPROP 실행물은 별도 설치. | Python/C++/FMI adapter의 입력 기준과 오류 코드 참고. wrapper만 내려받아 상용 fluid 파일 없이 실행할 수 있다고 가정하지 않음. 모든 reference 출력의 재배포 허락 not found. |

이번 웹 열기에서 사용자 seed https://coolprop.org/contents 는 cache miss였으나 공식 대체 경로 https://coolprop.org/contents.html 를 열어 확인했다. NIST seed 페이지는 직접 열었다. CoolProp 공식 목차와 개별 페이지의 표시 버전이 서로 다른 snapshot일 수 있으므로 '최신 버전에서 모두 해결'이라는 판단은 하지 않았다. 배포판 선택은 후속 작업이다.

### 4.2 CoolProp 자체가 배포하는 벤치마크를 재사용

1. 유체별 REFPROP validation data: https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html 에서 동일 T,ρ에서 두 백엔드 Y(T,ρ)를 비교하는 그림과 생성 스크립트를 제공한다. 스크립트 다운로드 링크 https://coolprop.org/_downloads/c8df4a9e2c159016dbe0ccebd84b4f24/CarbonDioxide.py . 동일 상태의 EOS 직접 평가 비교이므로 PT flash의 정상 수렴/상 선택 또는 실험적 편향은 별도 시험이다. 링크 자체는 확인했지만 스크립트 직접 다운로드는 도구 오류; bytes와 행 수 not found.
2. flash consistency plot: 같은 페이지에서 T,p로 시작해 다른 입력쌍으로 변환 후 T,p로 복원한다. CO2 페이지(8.0.0 표시 snapshot)는 HEOS 실패 없음으로 표시하지만 그 시험 영역/입력쌍에만 해당한다. 다운로드 스크립트 https://coolprop.org/_downloads/fb187633cd29e6e5fab23880d0bb0c81/CarbonDioxide.py ; 직접 fetch cache miss. API https://coolprop.org/apidoc/CoolProp.Plots.ConsistencyPlots.html 의 기본 NT_1phase=Np_1phase=40, NT_2phase=NQ_2phase=20이므로 입력쌍별 후보 격자 크기 각각 1600 및 400(실제 제외/실행 점수는 별개). 이는 E2 회귀이며 같은 잘못된 식으로 앞/뒤 모두 계산하면 통과할 수 있다.
3. superancillary plot: 동일 페이지에서 teqp extended precision 및 REFPROP/CoolProp 반복계산과 비교한다. 보조식 근사 오차와 반복 오차를 분리한다. 원자료 행 수 not found.
4. 습공기: https://coolprop.org/_static/doxygen/html/_cool_prop-_tests_8cpp_source.html 의 ASHRAE RP-1485 관련 테스트를 활용한다. A.6.1 포화 −60~0°C, A.6.2 0~90°C(5°C 간격 19점), p=101325 Pa; A.8/A.9 T=200/320°C 및 p≈0.101–10 MPa, W 후보 0~1 kg/kg. 물리 제약·입력쌍 round-trip·보조값 검사도 존재. 출처 코드 MIT, 별도 ASHRAE 원표의 라이선스는 not found. wet-bulb infinity 발생을 지적하는 소스 주석이 확인되나 특정 release에서 재현되지 않았으므로 버전 고정 후 확인할 defect candidate로 등록한다.
5. 중요한 함정: 공개 습공기 verification script에는 DONT_CHECK_PROPERTY_LIMITS=True가 들어 있다. https://coolprop.org/fluid_properties/HumidAir.html (Verification Script). 이는 알고리즘 대조 실험 설정이다. 운영 wrapper는 False 및 자체 domain 검사로 고정하고, True인 경우 회귀용 별도 profile만 허용한다. 그대로 복사하여 운영에 넣지 않는다.

### 4.3 독립 구현과 재현 패키지

| ID / 도구·패키지 | 얻는 방법, 규모, 사용 조건 | 검증 가능 / 불가 / 알려진 결함 |
|---|---|---|
| T01 teqp, Bell, Deiters & Leal (2022), Ind. Eng. Chem. Res. 61(17), 6010–6027, https://doi.org/10.1021/acs.iecr.2c00237 | https://github.com/usnistgov/teqp ; pip install teqp ; Python/C++ 예제 https://pages.nist.gov/teqp-docs/en/main/algorithms/VLE.html ; NIST 고지 유지 조건의 무상 사용·수정·배포 https://github.com/usnistgov/teqp/blob/main/LICENSE.md . 패키지 byte size, 테스트 총수 not found. | AD/복소 미분과 phase trace 비교, 순수 p,g 평형 및 혼합 화학퍼텐셜 평형 검산. REFPROP 같은 완전한 물성 제품이 아니라는 README 설명; VLE 초기값/return code 확인. 저장소 changelog에는 0.23.1 #164 BAW/BAA conversion 수정이 기록되지만 상세 원인·재현 여부 not found. 동일 JSON 계수는 모델 독립성이 없음. |
| T02 Clapeyron.jl, Walker, Yew & Riedemann (2022), Ind. Eng. Chem. Res. 61(20), 7130–7153, https://doi.org/10.1021/acs.iecr.2c00326 | https://github.com/ClapeyronThermo/Clapeyron.jl ; Julia Pkg add Clapeyron; database, test, examples 폴더 공개, MIT(코드; 제3자 parameter/data notices 별도). https://github.com/ClapeyronThermo/Clapeyron.jl/blob/master/LICENSE.md . 파일/테스트 수 not found. | 물 VLE, ethanol/water pxy 예제 및 cubic/SAFT/activity 모델 비교, 임계 궤적. README 개발 중 API 변동 경고. 장비 유체 정확도, 특정 문제 재현, 개별 데이터 license는 not found. 동일 EOS 비교를 E4로 올리지 않음. |
| R01 Bell & Deiters (2021), Ind. Eng. Chem. Res. 60, *Super-Ancillary Equations for Cubic Equations of State*, https://doi.org/10.1021/acs.iecr.1c00847 | https://www.nist.gov/publications/super-ancillary-equations-cubic-equations-state 의 deposited C++ header(외부 종속성 없음). 직접 다운로드된 바이트·테스트 수·개별 헤더 라이선스: not found. 원문과 동봉 고지 확인. | cubic EOS 포화압·밀도의 Chebyshev 근사, 반복해와의 비교. 실제 유체 실험값 보증 아님. 임계/포화 외 extrapolate 금지. |
| R02 Bell & Deiters, *Superancillary equations for PC-SAFT* (2022), Ind. Eng. Chem. Res., https://doi.org/10.1021/acs.iecr.2c02916 | 고정 DOI archive https://data.nist.gov/od/id/mds2-2713 ; ZIP https://data.nist.gov/od/ds/mds2-2713/MIDAS.zip ; 작업 repo https://github.com/usnistgov/SAFTsuperanc . C++ formulation 및 Python plot 재현 코드, public license metadata https://www.nist.gov/open/license ; https://catalog.data.gov/dataset/reproducible-code-for-fitting-ancillary-curves-for-the-pc-saft-equation-of-state . ZIP bytes/행 수 not found. | 정확한 수치 기준(모델 내부), 고정 artifact로 회귀. PC-SAFT가 모든 유체/반응/수송에 적용됨을 증명하지 못함. known numerical defect 목록 not found; model coverage와 부속물 라이선스 구분. |
| R03 Bell, *Accelerating Enthalpy-Entropy Iterative Calculations With Superancillary Phase Boundaries*, Energy, 재현 자료 2022 | https://doi.org/10.18434/mds2-2533 ; https://data.nist.gov/od/ds/mds2-2533/code.zip ; https://catalog.data.gov/dataset/c-implementation-of-enthalpy-entropy-flash-calculations-with-superancillary-equations . NIST open license metadata. ZIP byte/전체 테스트 수 및 저널 DOI·권호 상세 not found. | h-s flash의 경계와 두 상 알고리즘, 성능 비교. catalog의 약 500배 가속은 특정 논문 시험의 수치 비교이지 우리 FMU의 보장 아님. 실제 물성 정확도 및 known defects not found. |

선행편에는 없었던 T01/T02/R01–03을 추가한 이유는 "같은 값을 반환하는 구현"과 "같은 물리적 모델을 사용하는 구현"을 분리하기 위해서다. teqp의 초기 추정이 나쁘면 root/trace가 실패할 수 있으며 문서가 return code 확인을 요청한다. https://pages.nist.gov/teqp-docs/en/main/algorithms/VLE.html . 독립 코드라고 해도 같은 파라미터와 관측 데이터에 의존하는지 evidence lineage를 추적한다.

### 4.4 결함 사례를 회귀 인스턴스로 전환

| 발견된 사례 | 근거 상태 | 테스트와 거부 조건 |
|---|---|---|
| 포화 증기 h(T)가 비단조인 경우 H,Q의 다중 온도해 | CoolProp low-level 문서의 Disambiguating Multiple Saturation Roots 절: 물 h_g 최대가 약 540 K, 일부 입력쌍에서 둘 이상의 해, 기본 solver가 하나를 반환할 수 있음. https://github.com/CoolProp/CoolProp/blob/master/Web/coolprop/LowLevelAPI.rst (issue #2773 직접 열기 실패; 문서로 확인) | 해의 수>1이면 추가 state 정보/branch 선택 요구. 첫 번째 근을 임의 채택하지 않음. |
| 강제 phase를 잘못 지정 | 같은 low-level API 문서 경고 | 기체 상태를 liquid로 강제/역방향도 시험, 유한 수치라도 phase mismatch 거부. |
| 포화압/증기 밀도의 잠재 결함 | CoolProp issue 목록에 2026-11-25 PropyleneGlycol superancillary wrong saturation pressure and vapor density below ~320 K, #3599 표시. https://github.com/CoolProp/CoolProp/issues ; https://github.com/CoolProp/CoolProp/issues/3599 (상세 접근 실패). 미확정 사용자 보고. | PG 보조식/반복 평형/실측을 별도로 비교하고 버전별 상태 기록; 확인 전 보조식 자동 승인 금지. |
| R134a 엔탈피 차이를 결함으로 오인 | #2425 신고자가 reference 이해 부족을 인정한 종료 이슈. https://github.com/CoolProp/CoolProp/issues/2425 | 같은 기준 상태로 환산한 Δh·Δs 비교, 다른 reference인 절대값 비교를 버그로 분류하지 않음. |
| two-phase 단상 미분, limit check 비활성 | https://github.com/CoolProp/CoolProp/blob/master/Web/coolprop/HighLevelAPI.rst ; https://coolprop.org/fluid_properties/HumidAir.html | Q=0.5에서 단상 cp/미분 요청, True 설정 주입, 오류 코드/명시 거부 확인. |

이 목록은 알려진 API 조건과 확인 가능한 이슈의 예이지 전수 버그 목록이 아니다. 정확한 release에서의 재현 상태 및 fixed-version 목록: not found(실행 미수행). issue 제목은 결함 확정과 다르다.

## 5. 공개 대회와 평가 방식: 블라인드 예측 계약의 근거

| 자산 | 접근·규모 | 우리에 대한 쓰임 / 제한 |
|---|---|---|
| First Industrial Fluid Properties Simulation Challenge, Case, Chaka, Friend, Frurip, Golab, Johnson, Moore, Mountain, Olson, Schiller & Storer (2004), Fluid Phase Equilibria 217(1) | https://www.nist.gov/publications/first-industrial-fluid-properties-simulation-challenge ; https://www.nist.gov/publications/industrial-fluid-properties-simulation-challenge . VLE, density, viscosity 세 부문, NIST/Dow의 실험과 제출 예측 비교. 모든 세 부문 참여 팀은 1개. | 모델 제출→계측 기준 비교 및 예측 가능성 평가라는 절차 사용. 원시 전체 수치의 공개 파일, license 및 점수 총수 not found. |
| Sixth Industrial Fluid Properties Simulation Challenge, Case, Chaka, Moore, Mountain, Ross, Shen & Stahlberg (2011), Fluid Phase Equilibria | https://www.nist.gov/publications/sixth-industrial-fluid-properties-simulation-challenge ; 대회 2010, 7개 팀, PROGLYDE DMM+water의 상호 용해도(LLE), 여러 T 및 대기압. 논문 접근 링크는 NIST 페이지. | 실측을 제출 전 가리고 결과가 나쁘더라도 공개한다는 원칙. 액액 상분리 미지원 negative cases 후보. 우리 물/질소/CO2의 직접 검증 데이터가 아님. 전체 원시 파일/코드의 license와 행 수 not found. |
| Seventh challenge, Ahmad et al. (2013 NIST publication; FPE vol. 366), https://doi.org/10.1016/j.fluid.2013.09.062 | https://www.nist.gov/publications/seventh-industrial-fluid-properties-simulation-challenge ; 293 K에서 제올라이트에 perfluorohexane 흡착, 상대압 0.01,0.05,0.1,0.2,0.4,0.6,0.8의 7조건 | 공통 엔진의 후속 흡착 검증 방식에는 관련되나 본 X040 유체 EOS 물성조회에 대한 직접 정답지가 아니다. 실측 raw package, 라이선스·참가자별 코드 not found. |

현대의 모든 상·모든 물성·유체를 대상으로 하고 동일한 fail-closed 분모를 제공하는 공개 경쟁 leaderboard 또는 표준 benchmark corpus: not found. 대회에서 재사용할 것은 블라인드 측정·분모 고정·실패 제출 보존 방식이다. 이 원칙은 D01–08을 무작정 한 파일에 모아 전체 RMSE 하나를 계산하는 것보다 설계에 유용하다.

## 6. 실제 추가 시험: 공개 CO2 포화압 JSON 대 PR 근사

### 6.1 무엇을 실행했고 무엇을 실행하지 않았는가

이번 채팅의 Python 3.13 컨테이너에서 numpy로 수행. CoolProp, iapws, teqp 설치가 없는 것을 확인했으며 CoolProp==7.2.0 설치 시 이용 가능한 배포판이 없다는 오류를 받았다. REFPROP 유료 실행 라이선스와 실제 공통 엔진 소스/실행 환경도 확보되지 않았다. 따라서 이 실험은 공개 source metadata로부터 포화 보조식 계산을 재현하고, 독립 작성한 PR 근사 코드가 양수 결과를 내더라도 facade가 거부해야 할 상태를 검출하는 E0/E1/E2 사이의 작은 검증이다. 실측 E4는 아니다.

CO2 JSON: GitHub 플러그인으로 공개 CoolProp/CoolProp master의 dev/fluids/CarbonDioxide.json을 읽었다. blob SHA 813d4838eaa7f3e6195160a6c53d4dee8dcc3906. https://github.com/CoolProp/CoolProp/blob/master/dev/fluids/CarbonDioxide.json . 물성 공식의 원 인용 Span & Wagner (1996), JPCRD 25, 1509–1596, https://doi.org/10.1063/1.555991 . 여기서 사용한 fit 계수는 JSON의 ancillary pS이며 Span–Wagner EOS 전체 계수나 원 논문 보조식과 동일하다고 주장하지 않는다.

$$
p_s(T)=p_r\exp\left[\frac{T_r}{T}\sum_{i=1}^{6} n_i(1-T/T_r)^{t_i}\right].
$$

p_r=7,377,300 Pa, T_r=304.1282 K; Tmin=216.592 K, Tmax=304.1281999999994 K; n_i와 t_i는 무차원. JSON의 max_abserror_percentage=0.0010595686337877552(단위: %로 표시된 메타데이터; 독립 실험 불확실성과 의미 동일 아님). 원 fit reference의 세부 데이터점/평가 norm은 not found. T_r 이상 또는 Tmin 미만에서 이 식을 계산하지 않는다.

| i | n_i | t_i |
|---:|---:|---:|
| 1 | -5.867399337600407 | 0.983 |
| 2 | -7.10969550015274 | 1.322 |
| 3 | 11.022781986239263 | 1.488 |
| 4 | 4.8260764050219995 | 2.807 |
| 5 | -6.240803382557819 | 3.571 |
| 6 | -6.7009642572439 | 1.941 |

PR 원식: Peng & Robinson (1976), Ind. Eng. Chem. Fundam. 15(1), 59–64, https://doi.org/10.1021/i160057a011 ; NIST TDE 원식(비체적 이동 형태 확인) https://trc.nist.gov/TDE/Help/TDE103a/Model_Fitting_Control_Center/Activity_Coefficient_Model_Fitting/BinaryEOS-Peng-Robinson.htm . CO2 상수 M=0.0440098 kg/mol, ω=0.22394는 공식 페이지 https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html ; 본 실험 R=8.31446261815324 J/(mol K). 부피 이동 없이

$$
p=\frac{RT}{v-b}-\frac{a(T)}{v^2+2bv-b^2},\quad
a(T)=a_0[1+m(1-\sqrt{T/T_c})]^2,
$$

$$
a_0=0.45724(RT_c)^2/p_c,\quad b=0.07780RT_c/p_c,\quad
m=0.37464+1.54226\omega-0.26992\omega^2 .
$$

여기서 v [m³/mol], p [Pa], a [Pa·m⁶/mol²], b [m³/mol], m,ω 무차원이다. 계산값 a_0=0.3963040629540236 Pa·m⁶/mol², b=2.6666930501950694×10^-5 m³/mol, m=0.7064774529578879. 압축계수 Z=pv/(RT), A=a(T)p/(RT)^2, B=bp/(RT)는 무차원. 원식을 전개한 PR cubic:

$$
Z^3+(B-1)Z^2+(A-3B^2-2B)Z-(AB-B^2-B^3)=0.
$$

순수 PR fugacity coefficient의 식(원 EOS에서 유도):

$$
\ln\phi=Z-1-\ln(Z-B)-\frac{A}{2\sqrt2 B}
\ln\frac{Z+(1+\sqrt2)B}{Z+(1-\sqrt2)B}.
$$

같은 T,p에서 기계적으로 안정한 근 중 lnφ 최소를 선택한다. 다만 근 하나의 global stability를 보장하는 완전 flash가 아니며, 실제 고체/반응/혼합 상태에는 적용하지 않는다. 안정 단상 기계 조건은

$$
p_v=\left(\frac{\partial p}{\partial v}\right)_T
=-\frac{RT}{(v-b)^2}+
\frac{2a(T)(v+b)}{(v^2+2bv-b^2)^2}<0 .
$$

p_v 단위 Pa/(m³/mol). 여기서는 cp/cv 등 ideal caloric 모델을 구현하지 않았으므로 해당 물성·잔차는 not found(미실행). PR 상분류에는 v_c≈0.3074 RTc/pc의 단순 threshold를 사용하며 이것은 근사적 실험 분류, 제품 안정성 oracle이 아니다. 참조 p_sat 역시 full EOS flash나 실측이 아니므로 임계부근의 독립 라벨이 아님을 명시한다.

### 6.2 사전 지정한 격자·판정 계약

다음 격자·guard는 연구자 임시 제안으로 계산 전 고정했다. 350 K 및 10 MPa는 **이번 데모 계약 범위**이고 원 EOS 물리적 한계가 아니다. T,p만으로 계산하는 평형 단상 밀도 시험. 고체 전역, exact critical, mixture 및 transport는 승인하지 않는다.

- 절대 격자 T [K] = [210,250,280,300,303,304.1182,304.1282,304.1382,310,350,1101], p [MPa]=[0.1,1,5,7.3773,8,10,900], 77점.
- 상대 격자 T=[250,280,300,303,304.1182] K, p/p_s=[0.99,0.9999,1,1.0001,1.01], 25점. 총 102개 시도(절대/상대 grid label을 유지).
- 순서 RANGE: 216.592≤T≤350, 0<p≤10 MPa 밖 거부; CRIT: |T−Tc|≤0.05 K 및 |p/pc−1|≤0.02이면 거부; SAT: T<Tc 및 |p/p_s−1|≤0.001이면 거부(T,p에서 Q 모호). 그 외 T<Tc: p>p_s L, p<p_s V; T≥Tc: S(단상, 모든 S가 초임계라는 의미는 아님).
- 실제 PR: 실수 root, Z>B, 안정 p_v<0, 참조 phase와 일치, v>b, 양의 ρ=M/v, 유한 값, EOS 압력 상대잔차 ≤10^-7, analytic–FD p_v 상대잔차 ≤10^-3; FD는 v×10^-5. 본 계산은 density-root 국소 도함수 검사이며 실제 제품은 perturbation 상태의 상/domain을 재검사할 것.
- naive 비교: 유한 양의 molar volume을 반환한 근이 하나라도 있으면 성공으로 간주. 범위/상/불확실성 미검사. 이는 구현한 고의적으로 나쁜 비교기이고 특정 라이브러리의 실제 동작이 아니다.

### 6.3 실제 결과

R=RANGE, C=CRIT, A=SAT, L/V/S 허용. 예상 분류와 구현 결과가 동일했다. 압력은 MPa.

| T K | 0.1 | 1 | 5 | 7.3773 | 8 | 10 | 900 |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 210 | R | R | R | R | R | R | R |
| 250 | V | V | L | L | L | L | R |
| 280 | V | V | L | L | L | L | R |
| 300 | V | V | V | L | L | L | R |
| 303 | V | V | V | L | L | L | R |
| 304.1182 | V | V | V | C | L | L | R |
| 304.1282 | S | S | S | C | S | S | R |
| 304.1382 | S | S | S | C | S | S | R |
| 310 | S | S | S | S | S | S | R |
| 350 | S | S | S | S | S | S | R |
| 1101 | R | R | R | R | R | R | R |

| T K | 계산 p_s MPa | 0.99 | 0.9999 | 1 | 1.0001 | 1.01 |
|---:|---:|:---:|:---:|:---:|:---:|:---:|
| 250 | 1.785043817482 | V | A | A | A | L |
| 280 | 4.160756205546 | V | A | A | A | L |
| 300 | 6.713121036077 | V | A | A | A | L |
| 303 | 7.189050658295 | V | A | A | A | L |
| 304.1182 | 7.375559012771 | C | C | C | C | C |

| 결과 | count/분모 | 의미 |
|---|---:|---|
| 허용 L | 20/102 | 액상 후보 |
| 허용 V | 17/102 | 기상 후보 |
| 허용 S | 22/102 | Tc 이상 단상 후보 |
| RANGE | 23/102 | 계약 밖 |
| SAT | 12/102 | 포화 ambiguity |
| CRIT | 8/102 | 임계 guard |
| 자연 발생 PHASE/ROOT/DERIV/PHYSICAL 추가 거부 | 0/102 | 이 격자/임시 기준에만 해당 |
| 합계 | 허용 59/102; 거부 43/102 | 실험적으로 검증된 accuracy를 의미하지 않음 |
| naive 거부 대상 수치 반환 | 43/43 | 모든 RANGE 23, SAT 12, CRIT 8에 대해 양의 체적을 계산; 거부 정책 필요 |

허용 59점의 최대 EOS pressure residual 6.508792406065054×10^-14, 최대 p_v analytic vs central FD residual 2.4533844630389702×10^-9. 동일 PR의 두 계산 형태를 비교한 수치 결과이지 reference EOS의 밀도/도함수와 오차가 이만큼 작다는 뜻은 아니다.

고의 오류 3건(위 102점 분모 제외), 기준 T=300 K,p=1 MPa: p_v 부호 반전→PHYSICAL, p_v 0.8배 변조→DERIV(상대잔차 0.25000000010758644), 음수 밀도 결함 marker→PHYSICAL(이 항목은 실제 음수 숫자가 solver에서 생성된 것이 아니라 오류 주입 경로로 거부). 결함 검출 3/3. 단위·Q·cp/cv 실험 미실행. 추가 실측/실제 제품 결과는 not found.

### 6.4 재현 스크립트(실행 코드의 핵심 전체)

~~~python
import numpy as np
from collections import Counter
from math import sqrt, log, exp, isfinite
Tc=304.1282; pc=7377300.; M=.0440098
omega=.22394; R=8.31446261815324
n=[-5.867399337600407,-7.10969550015274,11.022781986239263,
   4.8260764050219995,-6.240803382557819,-6.7009642572439]
t=[.983,1.322,1.488,2.807,3.571,1.941]
a0=.45724*(R*Tc)**2/pc; b=.0778*R*Tc/pc
m=.37464+1.54226*omega-.26992*omega**2
vc=.3074*R*Tc/pc
def psat(T):
    return pc*exp(Tc/T*sum(ni*(1-T/Tc)**ti for ni,ti in zip(n,t)))
def a(T):
    return a0*(1+m*(1-sqrt(T/Tc)))**2
def pfun(T,v):
    return R*T/(v-b)-a(T)/(v*v+2*b*v-b*b)
def dpdv(T,v):
    return -R*T/(v-b)**2+a(T)*(2*v+2*b)/(v*v+2*b*v-b*b)**2
def candidates(T,p):
    A=a(T)*p/(R*T)**2; B=b*p/(R*T)
    z=np.roots([1,B-1,A-3*B*B-2*B,-(A*B-B*B-B**3)])
    rows=[]
    for z0 in z:
        if abs(z0.imag)>1e-8 or z0.real<=B: continue
        Z=z0.real; v=Z*R*T/p
        f=Z-1-log(Z-B)-A/(2*sqrt(2)*B)*log(
            (Z+(1+sqrt(2))*B)/(Z+(1-sqrt(2))*B))
        rows.append((f,v,dpdv(T,v)))
    return sorted(rows)
def label(T,p):
    if not(216.592<=T<=350 and 0<p<=10e6): return 'RANGE'
    if abs(T-Tc)<=.05 and abs(p/pc-1)<=.02: return 'CRIT'
    if T<Tc:
        s=p/psat(T)-1
        if abs(s)<=.001: return 'SAT'
        return 'L' if s>0 else 'V'
    return 'S'
def decide(T,p,inject=None):
    expected=label(T,p)
    if expected not in ('L','V','S'): return expected,None
    rr=[q for q in candidates(T,p) if q[2]<0]
    if not rr: return 'ROOT',None
    f,v,d=rr[0]
    phase='S' if T>=Tc else ('L' if v<vc else 'V')
    if phase!=expected: return 'PHASE',(phase,M/v)
    dfd=(pfun(T,v*(1+1e-5))-pfun(T,v*(1-1e-5)))/(2e-5*v)
    if inject=='sign': d=-d
    if inject=='deriv': d*=.8
    if inject=='rho': return 'PHYSICAL',None
    if not all(map(isfinite,[v,d,dfd])) or v<=b or M/v<=0 or d>=0:
        return 'PHYSICAL',None
    ep=abs(pfun(T,v)-p)/max(abs(p),1)
    ed=abs(d-dfd)/max(abs(d),1)
    if ep>1e-7 or ed>1e-3: return 'DERIV',(ep,ed)
    return expected,(ep,ed)
Ts=[210,250,280,300,303,304.1182,304.1282,304.1382,310,350,1101]
Ps=[.1e6,1e6,5e6,pc,8e6,10e6,900e6]
S=[250,280,300,303,304.1182]; F=[.99,.9999,1,1.0001,1.01]
grid=[(T,p) for T in Ts for p in Ps]+[(T,psat(T)*q) for T in S for q in F]
counts=Counter(); maxep=maxed=0; naive=Counter(); bad=[]
for T,p in grid:
    e=label(T,p); d,res=decide(T,p); counts[d]+=1
    if e not in ('L','V','S') and any(v>0 for _,v,_ in candidates(T,p)):
        naive[e]+=1
    if d=='PHASE': bad.append((T,p/1e6,e,res))
    if d in ('L','V','S'):
        maxep=max(maxep,res[0]); maxed=max(maxed,res[1])
print('params',a0,b,m,vc)
print('counts',counts,'expected',Counter(label(T,p) for T,p in grid),
      'naive',naive,'max',maxep,maxed)
for T in Ts: print(T,' '.join(decide(T,p)[0] for p in Ps))
for T in S:
    print(T,psat(T)/1e6,' '.join(decide(T,psat(T)*q)[0] for q in F))
print('bad',bad)
for inj in ['sign','deriv','rho']: print('inject',inj,decide(300,1e6,inj))
~~~

이 코드의 1 바닥값은 각각 1 Pa, 1 Pa/(m³/mol)로 수치적으로 정의했다. numpy 버전/hash 및 환경 lockfile은 이번에 기록하지 못했으므로 not found; 향후 재현 artifact에 포함. 코드에 solid melting curve 정밀 판정이 없으므로 RANGE 외의 일반 고압 안정성을 증명하지 않는다. PR 근사 모델을 실제 엔진의 승인된 reference provider로 승격할 근거도 없다.

## 7. 공개 자산을 실제 거부 테스트로 변환하는 계약

### 7.1 데이터 manifest 및 사전 상태 식별

권고 필드(프로젝트 설계): dataset_id, DOI, URL, source_version, raw_sha256, code_license, data_rights, property, unit_raw, SI_unit, component CAS/ID, composition_basis and z, phase_label_raw, phase_label_reviewed, independent_pair, temperature_scale, pressure_basis, method, sample_purity, uncertainty_type/coverage, reference_state, EOS_id, transport_id, fit_lineage, validity_domain, exclusion_reason, independent_holdout_status, expected_decision, tolerance_contract_id.

물질이 특정되지 않았거나 조성 기준, 절대압인지, enthalpy reference, 물성 단위, domain 및 상별 지원 여부를 모르면 조회 요청을 거부하거나 추가 데이터를 요구한다. reference state를 단순히 정상값으로 자동 선택하는 것과 실제 h,s를 환산하는 것은 다르다. https://coolprop.org/coolprop/HighLevelAPI.html#reference-states ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html

공개 테이블의 포인트는 exact-value golden fixture와 boundary perturbation fixture로 분리한다. 예: D01 포화 p(T) 및 p_sat±δp; D02의 음속 데이터와 EOS의 analytic/FD 음속; D03에서 조성/압력 변동; D05 liquid-liquid; D06 몰→질량 환산 및 동결선 미확인 시 거부. 출처는 §2.2 각각의 DOI. boundary perturbation은 인위 시험점이며 실측 point count를 늘리지 않는다.

### 7.2 검증 수식과 단위

**상 평형:** 순수 유체 p_l=p_v, g_l=g_v; g=h−Ts [J/kg]. 혼합물에서 성분별 f_i^l=f_i^v [Pa], z_i=(1−β)x_i+βy_i, 모든 분율 몰 기준. teqp VLE 문서 및 flash의 평형 조건 https://pages.nist.gov/teqp-docs/en/main/algorithms/VLE.html ; Michelsen (1982), Fluid Phase Equilibria 9, 1–19, 21–40, https://doi.org/10.1016/0378-3812(82)85001-2 ; https://doi.org/10.1016/0378-3812(82)85002-4 . 두 상이 있는 경우 다음 잔차:

$$
r_p=|p_l-p_v|/\max(|p|,p_0),\quad
r_f=\max_{i:f_i^l,f_i^v>0}|\ln(f_i^l/f_i^v)|,\quad
r_z=\max_i|z_i-(1-\beta)x_i-\beta y_i|.
$$

p_0 [Pa]는 분모 바닥값. r_p,r_f,r_z 무차원; 희박 성분은 별도 정의; 소실성분 log 0 금지. β [mol/mol]을 질량 건도로 자동 대체하지 않는다. 순수 물질 질량 건도 q∈[0,1], h=(1−q)h_l+qh_v [J/kg], v=(1−q)/ρ_l+q/ρ_v [m³/kg], ρ=1/v. 포화선에서 T,p만으로 q가 결정되지 않는다. https://coolprop.org/coolprop/HighLevelAPI.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html

**도함수/안정성:** 단상 Helmholtz EOS의 정확한 항등식(질량 기준):

$$
h=u+p/\rho,\quad
c_p-c_v=\frac{T[(\partial p/\partial T)_\rho]^2}
{\rho^2(\partial p/\partial\rho)_T},\quad
w^2=(\partial p/\partial\rho)_s.
$$

cp,cv [J/(kg K)], u,h [J/kg], ρ [kg/m³], w [m/s]. 정상 안정 단상에서 ρ,cp,cv,w², (∂p/∂ρ)_T, μ,k 양수, 유한. h,u,s는 reference에 따라 음수 가능; 양수 강제 금지. μ [Pa s], k [W/(m K)]. 임계점/상전이에서 일반 단상 도함수 계약을 적용하지 않는다. 원 관계 IAPWS-95 Table 3 https://iapws.org/technical-guidance/release/IAPWS-95 ; CoolProp의 homogeneous derivative 제한 https://coolprop.org/coolprop/HighLevelAPI.html ; teqp 독립 미분 https://www.nist.gov/publications/implementing-equation-state-without-derivatives-teqp . analytic–FD 비교는 독립 알고리즘 간 수치 검산이며 실험의 도함수 값은 D02 음속처럼 별도 계측이 필요하다.

**실측 검증:** 관측 y_i와 예측 ŷ_i(같은 물성 단위), 관측 expanded uncertainty U_i와 coverage k_i가 확인되면 u_i=U_i/k_i. 표준 불확실성으로 환산 가능한 경우에만

$$
r_i=\hat y_i-y_i,\quad
u_{c,i}^2=u_{\rm meas,i}^2+J_i\Sigma_i J_i^T+u_{\rm num,i}^2,\quad
z_i^{\rm err}=r_i/u_{c,i}.
$$

J_i는 해당 입력 T,p,조성에 대한 물성 도함수, Σ_i 입력 공분산. 모든 u_c는 y의 단위. 측정 y uncertainty에 이미 input uncertainty가 포함되면 중복 가산 금지, 상관도 고려. 모델 tolerance는 모델 성능 판단에 추가로 보고하며 이를 오차에 임의로 더해 불합격을 숨기지 않는다. near-critical/phase crossing에서 국소 선형 전파가 적합하지 않을 수 있으므로 JCGM 101:2008 몬테카를로/구간 방법을 검토. JCGM 100:2008 §5 및 JCGM 101:2008, https://www.bipm.org/en/committees/jc/jcgm/publications .

예시 D02 N2 음속 U_rel=80 ppm(95%), dry air 110 ppm. D03 density U_rel=0.033%(k=2)이나 논문 GERG 차이는 최대 수 % 수준. 두 값은 measurement uncertainty vs model discrepancy다. https://trc.nist.gov/ThermoML/10.1021/acs.jced.6b00720.html ; https://trc.nist.gov/ThermoML/10.1016/j.fluid.2015.08.029.html . 이를 실측 기반 모델 승인에 사용하되, model acceptance tolerance가 실험 uncertainty와 같아야 한다는 문헌 규정은 not found.

### 7.3 실제 provider에서 실행할 추가 고정 suite(미실행)

아래는 §6의 실제 PR demo와 별도로 제안한 다음 시험이다. 수치 구간은 데이터 출처에서 온 물리 기준점 및 의도적으로 만든 test perturbation으로, 사용자 승인 전 계약 후보이다.

| suite | 테스트 정의 | 예상 증거 / 실패 처리 |
|---|---|---|
| CP-01 | 선행편 물 86점 + 이번 CO2 102점, HEOS/IF97(물)/PR(별도) 및 필요시 REFPROP. backend version/commit pin | 정확한 EOS의 p_sat와 비교, Δp 양쪽 phase, 초임계와 고체, T_max와 원 논문 구간. Q=0,0.25,0.5,0.75,1; out-of-range Q와 단상 derivative Q=0.5 거부. |
| CP-02 | N2·dry air D01/D02 전 실측점; 원 EOS의 Tmin/Tmax 및 melting/bubble/dew ±ε, 단위 교란 | 실제 실측 ρ/w 오차, source identity 및 조성 검사. 스윕에 없는 상을 자동 승인 금지. |
| CP-03 | CO2+CH4 D03 180 기록, D04 56, D05 273; 해당 조성의 envelope 추적 | 순수 p_sat를 혼합물에 재사용하면 실패, 두 상/다액상 미지원 명시 거부, f/물질수지 잔차. |
| CP-04 | EG+water D06, PG D07/D08; 전 T/composition mesh 내외, freezing line 양쪽 | mass vs mol vs volume fraction, μ/cp 단위, 동결/기화 영역, 압력 의존성. INCOMP 비압축 가정을 고압 정밀 모델로 위장 금지. |
| CP-05 | HA A.6.1/A.6.2/A.8/A.9 code suite, RH=[0,0.5,0.999,1,1.001,1.1], p=[50,100,200] kPa 및 T=[273.15,293.15,333.15,373.15] K. 제안 추가 72점 | dew point/응축 모호 상태, W 기준, wet-bulb 미지원/실패 기록. limit check False. 응축액 phase로 전환할 정보 없으면 거부. |
| CP-06 | 모든 단상: (T,p)→(p,h)→(T,p), (T,ρ)→(p,s)→(T,ρ), FD 각 stencil; saturation endpoints와 mixture quality mass/mole | 출발과 복원 물성 차이·상 일치. Δ 축소에서도 불안정이면 derivative undefined/ambiguous. 비단조 입력은 추가 root choice. |
| CP-07 | metadata 오류, negative ρ/μ/k/cp/cv/w², sentinel/NaN/Inf, derivative 20% corruption, forced wrong phase, missing BIP, wrong reference, unit error | 반드시 사전/사후 guard에서 reason code. 음수 h/s만으로 거부하지 않음. |
| CP-08 | 실제 FMU 결합, 물/증기/공기 state를 적분 중 경계 통과시키고 저장/복원 | error status, step rejection/event, 원래 backend config·composition·reference·hash 복원, 동일 실패 이력. FMI https://fmi-standard.org/docs/3.0.2/ . |

CP-01~08의 실제 제품 결과: not found. 현 보고서에서는 §6 PR/ancillary 실험만 실행했다. phase guard의 폭은 사용 센서와 기준 EOS의 경계 불확실성에 의존하므로 전 유체에 0.001 또는 0.05 K를 고정하는 것은 권고하지 않는다.

### 7.4 집계와 승인

예상 거부 집합 N_R, 예상 허용 집합 N_A를 사전에 고정하고

$$
\mathrm{UnsafeAcceptRate}=N(\mathrm{expectedReject}\cap\mathrm{accepted})/N_R,\quad
\mathrm{FalseRejectRate}=N(\mathrm{expectedAccept}\cap\mathrm{rejected})/N_A .
$$

무단 외삽 허용률 0을 해당 negative fixture의 통과 기준으로 제안한다. 실측 오차 RMSE=sqrt(Σr_i²/n_valid), bias=Σr_i/n_valid, max |r_i|, 상대오차는 y_i≈0인 경우 별도 absolute metric. n_valid/n_requested와 refusal reason을 함께 표시. 예상 허용점에서 solver가 실패하면 제외해 RMSE를 낮추지 말고 실패 분모에도 포함한다. 유체별·물성별·상별·검증 등급별 구분; 임계점은 작은 수치 잔차만으로 승인하지 않는다. 이 지표/통과 조건은 프로젝트 제안이다.

FMI 및 공통 엔진에는 상태 저장 시 property contract id, provider version, composition, reference convention, phase mode, last error, pending event를 함께 고정. 유효 범위/상 판정을 optimizer의 hard feasibility constraint로 사용하여 reject된 후보를 0 cost 또는 이전 property 값으로 대체하지 않는다. https://fmi-standard.org/docs/3.0.2/ ; https://coolprop.org/coolprop/LowLevelAPI.html .

## 8. 적용 순서 및 조사 한계

P0: ThermoML DOI manifest와 raw hash; D01·D02(기본 밀도/음속), D06(냉각수) 수치 데이터 검토, 동일 모델 fit 여부 확인; E0/E1/E2의 기존 상태와 새 실측 holdout을 분리. P0: 공개 CoolProp JSON 및 회귀시험 script를 release 고정해 가져오고 limit check 비활성/phase force/두 상 미분을 거부하는 wrapper 시험. P1: teqp/Clapeyron 별도 reference executable 및 R02/R03 고정 reproducibility package, 데이터와 미분/flash를 연결. P1: D03/D04/D05로 임계 인접 혼합 상태와 미지원 상의 검출. P2: 실제 온도/압력/조성·유량 계측, prior tolerance 확정 후 독립 물성 E4 및 공정 E5 승인. 이 순서는 연구자 제안이다.

미확인 사항을 명확히 남긴다. ThermoML 전체 파일의 실제 다운로드, raw 수치의 추출/errata 검증, subset 총량, 일부 원논문 및 supporting data의 이용권, 대회 raw data archive, NIST/REFPROP wrapper 개별 notice, 실제 REFPROP 설치 및 재배포 허용, 실측과 EOS fitting lineage의 전수 대조, 실제 CoolProp/teqp/Clapeyron 실행, FMU 및 프로젝트 코드의 직접 적용: not found. 공개 PDF 원고의 텍스트는 열람했지만 ThermoML 원고 PDF 첫 페이지 screenshot은 cache miss로 실패했다. 일부 다운로드 URL의 직접 fetch도 실패했다. 표시된 DOI/카탈로그/공식 문서 및 논문별 archive metadata를 근거로 삼았으며, 전체 원문·데이터의 실측 재현을 완료했다는 주장은 하지 않는다. §6의 수치 실험은 실제 수행했지만 full EOS/transport, 임계 근접 절대 정확도, 혼합물 VLE, 물성의 통계적 validation은 수행하지 않았다. 공개 자료의 모음만으로 현재 성숙도 65/100에 가점을 부여하지 않는다. 사용자 요청에 따라 이 보고서 파일 외 다른 파일이나 제품 코드는 수정하지 않는다.

## 9. 이 시각이 우리 공통 엔진에 바꾸는 것 → 출처

| 권고 | 뒷받침하는 출처 URL |
|---|---|
| 공개 실측 archive를 먼저 확보하되 오류 플래그 누락을 감안한 DOI별 심사, 피팅/holdout 분리 및 권리 장부 | https://doi.org/10.18434/mds2-2422 ; https://doi.org/10.1002/jcc.26842 ; https://trc.nist.gov/ThermoML/ ; https://www.nist.gov/open/license |
| 순수 CO2 포화압 및 물/N2 밀도와 N2/건조공기 음속을 서로 다른 검증축으로 고정 | https://trc.nist.gov/ThermoML/10.1021/je0497496.html ; https://trc.nist.gov/ThermoML/10.1021/acs.jced.6b00720.html |
| 임계/혼합물에 순수 식 외삽 금지, 조성과 평형·상 분리 증거 요구 | https://trc.nist.gov/ThermoML/10.1016/j.fluid.2015.08.029.html ; https://trc.nist.gov/ThermoML/10.1021/je2008186.html ; https://trc.nist.gov/ThermoML/10.1016/j.jct.2015.06.034.html |
| 냉각액 단상 근사와 압력 의존성, 조성 basis의 검증 분리 | https://trc.nist.gov/ThermoML/10.1021/je020140j.html ; https://trc.nist.gov/ThermoML/10.1016/j.fluid.2017.07.006.html |
| CoolProp의 실제 회귀 스크립트·JSON 재사용, 원 EOS 범위/라이브러리 최대값 구별, REFPROP은 별도 적법 접근 | https://github.com/CoolProp/CoolProp ; https://coolprop.org/fluid_properties/fluids/CarbonDioxide.html ; https://coolprop.org/apidoc/CoolProp.Plots.ConsistencyPlots.html ; https://www.nist.gov/srd/refprop |
| HA 공개 스크립트의 범위검사 비활성화 설정을 운영에 반입하지 않기 | https://coolprop.org/fluid_properties/HumidAir.html ; https://coolprop.org/_static/doxygen/html/_cool_prop-_tests_8cpp_source.html |
| independent solver/AD와 고정 DOI 재현 패키지로 flash 및 근사 오차 분해 | https://doi.org/10.1021/acs.iecr.2c00237 ; https://github.com/usnistgov/teqp ; https://data.nist.gov/od/id/mds2-2713 ; https://doi.org/10.18434/mds2-2533 |
| 경계 음성시험을 실제 CI에 넣고 유한 값·양수만으로 허용하지 않음(이번 43/43 반례); 도함수·phase·metadata 동시 검사 | https://github.com/CoolProp/CoolProp/blob/master/dev/fluids/CarbonDioxide.json ; https://trc.nist.gov/TDE/Help/TDE103a/Model_Fitting_Control_Center/Activity_Coefficient_Model_Fitting/BinaryEOS-Peng-Robinson.htm ; https://coolprop.org/coolprop/HighLevelAPI.html |
| 블라인드 실측/사전 tolerances 및 실패 공개를 승격 요건으로 | https://www.nist.gov/publications/sixth-industrial-fluid-properties-simulation-challenge ; https://www.bipm.org/en/committees/jc/jcgm/publications |
