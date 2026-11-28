---
id: C102-webgpt-data
question_id: C102
domain: environment-energy
source: webgpt-data
title: 순환 냉각기의 부분 부하 성능과 전력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CHILLER 행의 공정 모델·실측 연결 한계
---
# C102 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공정 냉각 수요에 따른 냉동기 전력 — 재사용 가능한 데이터와 검증 자산 조사

조사일: 2026-11-29. 일반 웹 검색, 기관 데이터 카탈로그, 논문 원문/공개 초록, 소스 저장소 및 공식 문서를 열람했다. Deep Research 미사용. 선행 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C102/webgpt.md (열람 당시 blob a8089c6cde5db6c48818518df6aaaf9bc3110a94)를 읽고, 그곳의 일반 이론 조사와 세 가지 장치 계수표는 반복하지 않는다. 기존 NIST 이틀 샘플, TECNALIA, Inampudi 등의 자료는 새 데이터 입수 경로, 결함, 검증 계약을 설명하는 경우에만 재사용한다.

## 0. 이 시각에서의 결론

**준정상 ElectricEIR 장치 모델은 채택 후보로 유지하되, 그 모델의 소스 코드·계수 레코드·합성 벤치마크·독립 실측 데이터를 네 종류의 자산으로 분리한다.** 구현 재현의 첫 대상은 EnergyPlus와 Modelica Buildings, 실측 검증의 첫 대상은 NIST IBAL 전체 실험 DB, 복수 냉동기 및 시설 결합의 첫 대상은 LBNL/PNNL 합성 플랜트 데이터다. BOPTEST는 제어기 폐루프 검증에, Copper는 선정 사양만 주어졌을 때 초기 곡선 구성에 사용한다. 근거: https://github.com/NatLabRockies/EnergyPlus/blob/develop/datasets/Chillers.idf ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.ElectricEIR.html ; https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/database ; https://faultdetection.lbl.gov/dataset/simulated-chiller-plant/ ; https://github.com/ibpsa/project1-boptest ; https://github.com/pnnl/copper .

조사의 한계: 이번 세션에서는 공개 데이터의 설명, 파일 위치, 일부 표/레코드와 라이선스는 확인했으나 대용량 ZIP, CSV, XLSX의 실측 원시 행을 내려받아 검산하거나 회귀하지 않았다. 실제 held-out 결과 및 냉동기별 기동 손실 계수는 not found. 특히 팹 공정 장치별 냉각 요청부터 공급·시설 전력까지 연결된 공개 독립 실측 자료는 not found. 아래의 실험 선택 계약, 합성 입력, 허용치는 프로젝트 적용 제안이며 검증 완료 결과가 아니다.

| 증거 등급(본 보고서 제안) | 의미 | 판정 가능한 것 | 판정할 수 없는 것 |
|---|---|---|---|
| M1 | 실제 장비 원시 계측과 계측 불확도·조건 | 동일 장비, 관측된 영역의 물리 오차 | 다른 공장으로 무조건 일반화 |
| M2 | 실제 실험 데이터/논문이나 일부 조건·원시 행 부족 | 조건부 비교, 추가 실험 설계 | 완전한 독립 정확도 |
| C | 장치별 제조사 성능 회귀/선정 프로그램 자료 | 곡선 구현·프로필 초기화 | 별도의 실측 검증 |
| S | 시뮬레이션 또는 모델 간 비교 | 알고리즘·경계·수치 재현 | 장비 물리 정확도 |
| A | 유사 냉동시스템·시설 총량·대회 자료 | 보조 처리·센서·평가 설계 | 대상 냉동기 전력 계수 |
| R | 규격·정의·공식 소스 | 명시된 식·단위·동작 관례 | 임의 실제 기계의 성능 보증 |

가정: 단상 냉수 또는 농도가 확인된 글리콜, 전동 수냉식 증기압축 냉동기, 공정별 열교환기와 시설 공급계통. 전력 경계는 압축기/본체/보조기기/시설을 분리한다. 30초 비교 간격은 예시이며 사용자 제조 시뮬레이터의 실제 고정 틱이라고 단정하지 않는다. 아래에서 '확립'은 보존법칙 및 문서화된 정의, '관행'은 실무 처리 방식, '조건부'는 장치·조건 의존 실증 또는 비교, '제안'은 프로젝트에서 검증할 설계다.

## 1. (a) 데이터 계약: 실제 냉각 서비스와 전력의 대응

### 1.1 최소 채널과 측정 경계

데이터 소스의 계측 위치를 먼저 읽는다. IBAL의 실험 DB는 센서와 제어 설정을 구분하고 설비 도면 및 센서 메타데이터를 제공한다. https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/database . TECNALIA 공개 설명에는 냉동기와 말단 fan-coil의 냉열·유량·온도·전력/제어 채널이 있다. https://zenodo.org/records/4746415 . 이 두 자료가 제조 현장 자체는 아니지만 공통 경계 스키마를 설계하는 데 적합하다.

| 정규화 필드 | 단위 | 취득·정의 및 검증 용도 |
|---|---|---|
| experiment_id, equipment_id, timestamp, dt | ID, ISO 시간, s | 원 장치·실험·시계·실제 샘플 구간 보존 |
| Q_req,i | kW_th | 도구의 독립 냉각 요청/히터 명령, 장부 또는 부하 명령; 실측 Q와 혼동 금지 |
| flow_e, T_ei, T_eo | kg/s 또는 m³/s, °C, °C | 증발기 측 교정된 유량과 입수(환수)·출수(공급) 온도 |
| flow_c, T_ci, T_co | 동일 | 응축기 쪽 입·출수, 방열량과 수측 lift 확인 |
| p_evap, p_cond, refrigerant | Pa(abs), 식별자 | 냉매 포화온도 기반 lift; 미계측이면 결측 |
| Q_e, Q_del,i | kW_th | 증발기 및 공정에서 실제 제거한 열률 |
| T_sp, enable, actual_on, speed | °C, boolean, boolean, Hz 또는 rpm | 명령과 실제 상태, 최소 운전 이하의 주기 검증 |
| P_comp, P_ch, P_pump, P_tower | kW_e | 압축기와 장치 본체, 펌프와 냉각탑의 경계를 각각 보존 |
| fluid, concentration, calibration_id | 물성·질량분율·ID | 글리콜 물성 및 역사적 교정계수 |
| uncertainty, quality, evidence_kind | 원 단위, 플래그, 범주 | 불확도, 결측, 범위, 출처 종류 |

위 표는 제안한 공통 데이터 계약이다. 계측 예: NIST Pertzborn (2016), NIST TN1933, https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf ; IBAL 샘플 채널 https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data ; TECNALIA https://zenodo.org/records/4746415 . 센서가 없는 변수를 예측값으로 채운 경우에는 measured가 아닌 derived/modelled로 표시한다.

### 1.2 파생량을 다시 계산할 수 있어야 한다 — 확립된 열수지 및 정의

$$
Q_e=\dot m_e(h_{ei}-h_{eo})\simeq\rho\dot V_e c_p(T_{ei}-T_{eo}),\qquad Q_c=\dot m_c(h_{co}-h_{ci}).
$$

Q는 kW_th, 질량유량은 kg/s, 체적유량은 m³/s, 밀도 kg/m³, 엔탈피 kJ/kg, 비열 kJ/(kg·K), 온도차 K다. 증발기 제거열과 응축기 방열을 각각 양으로 정의한다. 단상이며 물성을 적절히 평가하고 경계 저장 변화가 작을 때 근사식이 성립한다. 냉매측 lift $L_r=T_{sat}(p_{cond})-T_{sat}(p_{evap})$ [K], 수측 근사 lift $L_w=T_{co}-T_{eo}$ [K], EIR의 독립 변수인 $T_{ci}-T_{eo}$는 서로 다른 지표다. 압력은 절대압력, 냉매와 포화기준을 기록한다. 근거: https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf ; https://bigladdersoftware.com/epx/docs/26-2/engineering-reference/chillers.html ; https://handbook.ashrae.org/handbooks/A23/SI/a23_ch48/A23_Ch48_si.aspx .

$$
PLR=Q_e/Q_{av},\quad f_{rated}=Q_e/Q_{ref},\quad COP=Q_e/P_{ch},\quad EIR=1/COP.
$$

Q_av는 현재 온도 조건의 가용 기준 능력, Q_ref는 고정 정격 능력 [kW_th], P_ch는 해당 전원 경계의 유효전력 [kW_e]. PLR과 정격부하율은 분모가 다르며 COP/EIR은 영분모이면 결측 처리한다. 근거: https://bigladdersoftware.com/epx/docs/26-2/engineering-reference/chillers.html ; https://www.ahrinet.org/scholarships-education/education/contractors-and-specifiers/hvacr-equipmentcomponents/liquid-chillers .

프로젝트의 시설 경계 제안:

$$
E_{fac}=\sum_k(\sum_j P_{ch,j,k}+\sum_l P_{pump,l,k}+\sum_m P_{tower,m,k}+P_{aux,k})\Delta t_k/3600.
$$

E는 kWh_e, 시간 s, 전력 kW_e. 공정 부하 합은 냉동기 측 열량과 혼합·배관 열유입·열저장으로 연결하되 동일하다고 강제하지 않는다. 시설 COP는 시간 창의 실제 공급 냉열 kWh_th / 시설 전력량 kWh_e, 단일 시점 COP 평균이 아니다. 근거가 되는 장치 분리: https://faultdetection.lbl.gov/dataset/simulated-chiller-plant/ ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.ElectricEIR.html .

## 2. (b) 실행 가능한 기준 모델과 코드의 차이

### 2.1 EnergyPlus ElectricEIR

미국 DOE EnergyPlus Engineering Reference 26.2의 Electric Chiller Model, https://bigladdersoftware.com/epx/docs/26-2/engineering-reference/chillers.html 및 https://energyplus.readthedocs.io/en/v26.2.0/guides/engineering-reference/14.3-chillers.html . 실제 계산 소스: https://github.com/NatLabRockies/EnergyPlus/blob/develop/src/EnergyPlus/ChillerElectricEIR.cc .

$$
B(x,y;a)=a_0+a_1x+a_2x^2+a_3y+a_4y^2+a_5xy,\quad
Q_{av}=Q_{ref}B(x,y;a),\quad F_T=B(x,y;b).
$$
$$
p=Q_e/Q_{av},\quad r=\min(1,p/p_{min}),\quad z=\max(p,p_{unl}),\quad
P_{ch}=\frac{Q_{av}}{COP_{ref}}F_T(g_0+g_1z+g_2z^2)r.
$$

식은 냉각 양수, 정상 운전 허가, 양의 Q_av와 p_min, p≤p_max, 평균 전력의 관례다. Q_ref,Q_av,Q_e [kW_th], P_ch [kW_e], COP_ref [1], x,y [°C], p,p_min,p_unl,p_max,r,z [1]. 온도곡선 상수는 무차원, 일차계수는 입력 °C 척도의 역단위, 이차 및 교차항은 역제곱 단위, g는 무차원. 냉각 요청을 가용능력·유량·출수 하한·제어로 제한한 Q_e를 사용한다. OFF에서 주 전력 0, 대기전력은 관측된 경우에만 별도 모델. r은 평균 사이클링 비율이지 관측된 실제 기동 횟수가 아니다. 별도 p를 곱하지 않는다. 근거: 위 공식 문서 및 소스.

**중요한 코드 차이:** EnergyPlus 26.2의 CAPFT 설명은 x를 leaving chilled water **setpoint**로 명시한다. Modelica Buildings ElectricEIR 문서는 실제 증발기 출수온도 TEvaLvg를 사용하는 모델이다. 충분한 냉각으로 설정점에 도달하면 차이가 줄지만 능력 제한, 부하 급변 시 같은 입력이 아니다. 선행 보고서의 실제 출수 x를 EnergyPlus와 완전히 동일하다고 받아들이지 말고, 'EPlus-reference'와 'Buildings-reference' 어댑터를 분리한다. 이 차이는 이번 조사에서 확인한 구현 계약이며 어느 쪽이 팹에서 더 정확한지는 not found. 출처: https://bigladdersoftware.com/epx/docs/26-2/engineering-reference/chillers.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.ElectricEIR.html .

ReformulatedEIR은 응축기 출수 T_co와 PLR의 상호작용을 포함하므로 응축기 열수지와 반복계산을 필요로 한다. 독립 검증 없이 두 회귀식 중 하나의 우월성을 선언하지 않는다. https://energyplus.readthedocs.io/en/latest/guides/engineering-reference/14.3-chillers.html .

### 2.2 규격과 저부하에서 재현할 수 없는 값

- ANSI/ASHRAE Standard 30-2025는 시험방법, AHRI 550/590-2023은 정격 및 부분부하 평가의 기준이다. 공식 안내 https://webstore.ansi.org/standards/ashrae/ansiashrae302025 ; https://www.ahrinet.org/scholarships-education/education/contractors-and-specifiers/hvacr-equipmentcomponents/liquid-chillers ; 공개 사본 https://manuals.plus/m/60649b6002c44bd6e1d6601ce9164ffd29426550262a680f3b8993d537cd02b3.pdf . 정격 네 점을 실제 운영 이력으로 간주하지 않는다. 전문 재배포 권한은 not found.
- 실제 ON/OFF 및 VSD의 차이를 측정한 Olszewski (2022), Applied Energy 309, 118440, https://doi.org/10.1016/j.apenergy.2021.118440 ; https://www.sciencedirect.com/science/article/pii/S0306261921016652 . 연구 초록은 명목부하 20–100%의 실험과 도출 모델 유효구간 50–100%를 보고한다. 안정화 후 최소 20분 측정으로 설명한다. 특정 장치 연구 결과이며 모든 냉동기의 부분부하 규칙으로 이전하지 않는다. 전문·원시 데이터 파일, 라이선스, 개별 시험점 전력 및 계측기 불확도는 not found. 따라서 조건부 검증 연구로만 등재한다.
- 실제 시동 에너지, 최소 on/off, 재기동 잠금이 필요한 경우 상태기계의 별도 실측이 필요하다. 제안 식: $E_k=P_{run,k}t_{on,k}/3600+P_{off,k}t_{off,k}/3600+N_{start,k}E_{start}$ [kWh_e]; 전력 kW_e, 시간 s, 기동 횟수 N, 기동당 추가 에너지 E_start [kWh_e/start]. r 기반 평균 모델과 이 식을 이중 적용하지 않는다. 대상 장치에서 독립 측정된 E_start 및 타이머 자료: not found.

### 2.3 오픈소스 입수와 재현 자산

| 자산 | 입수·라이선스·규모 | 적용 및 한계 | 원문 URL |
|---|---|---|---|
| EnergyPlus ElectricEIR C++ 및 Chillers.idf | 저장소 develop의 파일, 웹 열람 시 IDF 약 1.36 MB/28,132행, C++ 약 150 KB/2,620행; 저장소 BSD 계열의 상표 관련 조건 포함 라이선스 확인 필요 | 식·입력 레코드·곡선 테스트. 이동하는 develop을 그대로 동결 버전으로 쓰지 않음. 제조사 기반 계수이지 원시 시험 자료가 아님 | https://github.com/NatLabRockies/EnergyPlus/blob/develop/datasets/Chillers.idf ; https://github.com/NatLabRockies/EnergyPlus/blob/develop/src/EnergyPlus/ChillerElectricEIR.cc ; https://github.com/NatLabRockies/EnergyPlus |
| Modelica Buildings, ElectricEIR | 라이브러리 설치 후 Buildings.Fluid.Chillers.Data.ElectricEIR 및 Examples, Validation; 저장소 BSD 3-Clause, 해당 버전 및 외부 종속 라이선스 확인; 패키지 크기 not found | 현재 공통 엔진과 FMI 연동 후보. Modelica 열용량과 평활화 등 때문에 EnergyPlus와 시간별 결과가 반드시 같지는 않음. 독립 실측이 아님 | https://github.com/modelica-3rdparty/Buildings ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.ElectricEIR.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.Data.ElectricEIR.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.Validation.html |
| PNNL Copper | GitHub BSD-2-Clause, Python 패키지 및 문서, 문서 버전 0.3.0; 저장소 파일 수·바이트 not found | 사양 및 IPLV 등을 만족하도록 초기 곡선 생성. 실제 Q/P 맵이 없는 상태에서 자동 생성한 결과는 측정이 아님 | https://github.com/pnnl/copper ; https://pnnl.github.io/copper/ ; https://pnnl.github.io/copper/Code%20Documentation.html ; https://copper.pnnl.gov/ |
| NIST IBA-Project | MATLAB/Python/FORTRAN 자료와 모델 소스, NIST 자체 라이선스 및 고지 조건; 전체 규모 not found | 계측과 모델 연구 재현 후보. 해당 소스 전체 실행·버전 일치 미확인 | https://github.com/usnistgov/IBA-Project ; https://raw.githubusercontent.com/usnistgov/IBA-Project/main/LICENSE.md |
| BOPTEST | Docker 실행, API와 사전 컴파일 FMU; BSD-3-Clause 계열 라이선스, 추가 기여 및 제3자 조건 확인; 전체 FMU 바이트 not found | 폐루프 제어·시설 KPI·시나리오 재현. 합성 건물 데이터 | https://github.com/ibpsa/project1-boptest ; https://github.com/ibpsa/project1-boptest/blob/master/license.md ; https://api.boptest.net |

위 라이선스는 코드 또는 게시 자료에 대한 것이다. 제조사 원시 시험점이나 상표를 자동 재배포할 권한을 의미하지 않는다. 버전 고정 SHA, 라이선스 사본과 출처를 자산마다 저장하는 것이 제안이다. 특히 Copper의 generator 소스 https://pnnl.github.io/copper/_modules/copper/generator.html 에는 무작위 seed와 곡선 검사의 구현이 있어 반복성 설정에 유용하다. 동일 정격 COP와 IPLV를 만족하는 곡선은 여러 개일 수 있다(정격 집계만으로 다수 계수가 유일하게 식별되지 않는다는 수학적 판단). 제조사 실측과 동치라는 결론은 내리지 않는다.

## 3. (c) 기존 보고서에 없는 장치 계수 레코드와 선언 영역

다음 두 레코드는 공개 Modelica Buildings의 EnergyPlus 변환 데이터다. 이전 보고서의 세 장치와 다른 최소 PLR 및 정격 조건 사례를 선택했다. 소스는 해당 장치 레코드의 Definition 절이다. 원시 계측점과 회귀 계수의 통계적 신뢰구간은 not found. 두 레코드 모두 명목 물 유량과 ConstantFlow의 원 EnergyPlus 설정이 있지만 실제 시험이 그 유량에서만 수행되었는지, 유량별 측정 범위와 시험실 불확도는 not found.

| 레코드 | A: York YT 563 kW / vane | B: Multistack MS 172 kW / None |
|---|---:|---:|
| Q_ref [kW_th] | 562.6 | 172.3 |
| COP_ref | 10.61 | 3.67 |
| x_ref [°C] | 6.11 | 4.44 |
| y_ref [°C] | 12.78 | 18.33 |
| 증발기 기준 유량 [m³/s] | 0.01514 | 0.00738 |
| 응축기 기준 유량 [m³/s] | 0.02410 | 0.00959 |
| 출수 x 선언범위 [°C] | 6.11–12.78 | 4.44–8.89 |
| 응축기 입수 y 선언범위 [°C] | 12.78–23.89 | 18.33–35.00 |
| p_min / p_unl | 0.09 / 0.09 | 0.40 / 0.40 |
| p_max | 1.03 | 1.03 |

A 출처: https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.Data.ElectricEIR.ElectricEIRChiller_York_YT_563kW_10_61COP_Vanes.html .
B 출처: https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.Data.ElectricEIR.ElectricEIRChiller_Multistack_MS_172kW_3_67COP_None.html .
정격 COP 차이를 압축기 유형 하나의 효과로 해석할 수 없다. 기준 응축기 온도가 서로 다르며 장치와 계수도 다르다.

| 계수 | A | B |
|---|---:|---:|
| a0 | -1.288612E-01 | 9.839419E-01 |
| a1 | -8.919540E-02 | 1.094957E-01 |
| a2 | -2.190195E-03 | -4.547595E-03 |
| a3 | 1.538357E-01 | -2.311886E-02 |
| a4 | -5.129402E-03 | 2.595943E-04 |
| a5 | 7.813636E-03 | -5.093307E-04 |
| b0 | -5.781003E-01 | 9.396181E-01 |
| b1 | -1.169130E-01 | -5.754225E-02 |
| b2 | -4.760535E-03 | 2.561677E-03 |
| b3 | 2.230082E-01 | 1.081450E-02 |
| b4 | -5.313649E-03 | 1.839935E-04 |
| b5 | 6.846644E-03 | 5.269319E-05 |
| g0 | 5.203969E-01 | 4.747786E-03 |
| g1 | -7.775900E-01 | 1.072374E+00 |
| g2 | 1.255394E+00 | -7.758317E-02 |

출처: 위 A/B Definition의 수치 그대로, 냉각능력 부호만 프로젝트의 양수 관례로 바꿨다. 단순 집계로 g0=0.004747786–0.5203969, g1=-0.7775900–1.072374, g2=-0.07758317–1.255394, 최소 PLR=0.09–0.40이다. 이는 두 공개 레코드의 범위이지 보편적인 통계 범위가 아니다. 특히 g2의 부호도 달라 계수를 한 개씩 무작위 혼합할 수 없다. 기존 세 장치에서의 최소 PLR 0.09–0.19를 모든 기계의 범위로 설정하면 B를 배제한다. 근거: 위 두 장치 링크와 선행 보고서 §3 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C102/webgpt.md .

**재현 검산 제안.** 각 장치의 기준 x,y를 사용해 CAPFT, EIRFT, EIRFPLR(1)을 평가하고 기록한다. 정규화가 실제로 1과 얼마나 다른지 남긴다. 원 레코드의 다항식을 무단 재정규화하지 않는다. 각 장치에서 p=0, p_min/2, p_min, p_min+0.01, 0.5, 1, p_max를 시험하되 중복점은 제거한다. 그리드 온도는 각각의 선언 범위에만 놓는다. 범위 밖에서는 예외/미검증 플래그를 확인하고 실제 안전운전으로 인정하지 않는다. 다항식의 유효영역과 물리적으로 가능한 조합은 다르므로 실제 보호 한계, 최소 유량, 고 lift·surge, 결빙, 순간 반복 기동은 장치 자료로 검증할 때까지 not found. 근거: https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.Data.ElectricEIR.html ; https://bigladdersoftware.com/epx/docs/26-2/engineering-reference/chillers.html .

## 4. (d) 공개 실측 자료: 데이터 카탈로그와 실험 원시 위치

### 4.1 D01 — NIST Intelligent Building Agents Laboratory 전체 실험 DB (최우선)

기관: NIST, Intelligent Building Agents Project Data, 2022 공개 카탈로그. 
- 카탈로그 https://catalog.data.gov/dataset/intelligent-building-agents-project-data ; 데이터 식별자 https://data.nist.gov/od/id/mds2-2751 .
- 직접 실험 선택 https://ibal.nist.gov/ ; 이용 안내 https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/database .
- 데이터 규모: 공식 안내 약 300개 센서/구동기, 약 850개 제어 관련 process data, 10초 간격. 전체 실험 수, 원시 행 수와 파일 바이트는 not found. 이 값들은 샘플링 주기와 채널 수이지 유효 독립 관측점 수가 아니다.
- 권리: 카탈로그의 NIST 라이선스, https://www.nist.gov/open/license . NIST 저작물과 외부 기여, 표준 참조 데이터 등에 대한 예외 및 고지 조건을 확인한다. 전체 데이터를 우리 저장소에 자동 복제하지 않고 출처·조건부터 고정한다.

**입수 절차(재현 제안).** DB 안내의 Experiments에서 'DOE Formal Testing', 'Charge' 등 제목으로 실험을 탐색하고, 선정한 실험의 start/end·experiment ID를 내보낸다. Measurements에서 두 냉동기, 증발/응축 루프와 전력의 동일 시간창 데이터를 취득한다. scaled/raw, process data, sensor definitions, 당시 metadata CSV를 모두 저장한다. 공식 설명은 메타데이터 파일명 날짜가 해당 날짜까지의 데이터에 유효하다고 명시한다. 예제 chillerData.py 링크 https://www.nist.gov/document/chillerdatapy 도 제공되나 코드 직접 다운로드는 이번 열람에서 실패했다. https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/database .

**공개 결함 목록:** NIST는 센서 추가/제거, 재교정으로 인한 환산계수의 시간 변화, 제어 로직 변경 때문에 일부 채널이 전 기간에 존재하지 않는다는 점을 명시한다. https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/known-issues . 따라서 최신 환산계수로 모든 raw 전압을 변환하면 안 된다. 기존 보고서에서 발견된 샘플 페이지의 ch1_e_in_rtd 이름과 Chiller 2 설명 불일치도 도면과 역사적 메타데이터로 확인한다. https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data .

계측·표 위치: Pertzborn (2016), Design and Instrumentation of the Intelligent Building Agents Laboratory, NIST Technical Note 1933, Table 3 및 §§5.3–5.6, Tables 15,17. https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf . 선행 보고서의 계측 요약에 따르면 유량계 사양의 한 예는 유속 0.3 m/s 초과 시 지시값 1%, RTD Class A 예는 ±(0.15+0.002|T|) °C, DAQ 항 0.126°C이다. 이는 개별 계측기 사양/불확도 항이며 모든 측정 행의 동일 확대불확도가 아니다. 시험 당시 교정 성적, 실제 유속, 센서 쌍의 공분산을 확인한다. 원문과 선행 보고서 URL: https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C102/webgpt.md .

실제 Q/P 원자료 위치는 DB의 raw/scaled 파일. 기존 공개 이틀 샘플은 RawData.csv, ScaledData.csv, Metadata.csv, ProcessData.csv 링크 및 Table 1/2가 직접 안내한다. 36 kW 명목 Chiller 2, R410A, 30% 프로필렌글리콜, 10초 수집 조건이다. https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data . 표와 그림 비교는 Pradhan, Pertzborn, Zhang, Wen (2020), ASHRAE Transactions 126(2), 458–466, Table 3 충전 시험, Table 4 오차, Figure 3 Chiller 2 시간 이력, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=929443 . PDF 스크린샷 조회 실패로 정확한 표의 열 매핑을 확인할 수 없어 수치쌍 전사는 하지 않았다. 실제 raw Q/P 행, 독립 실험 ID와 파일 해시 및 새로운 수치 결과는 not found. **M1 후보**, 자료를 확보하고 채널 및 불확도를 확인한 뒤 확정한다.

### 4.2 D02 — NIST/Drexel HIL: 실제 냉동기와 가상 건물의 접점

Wen 등 (2023), Hardware-in-the-loop Laboratory Performance Verification of Flexible Building Equipment in a Typical Commercial Building, 데이터 DOI https://doi.org/10.18434/mds2-3058 ; https://data.nist.gov/od/id/mds2-3058 ; https://catalog.data.gov/dataset/hardware-in-the-loop-laboratory-performance-verification-of-flexible-building-equipment-in ; https://researchdiscovery.drexel.edu/esploro/outputs/dataset/Hardware-in-the-loop-Laboratory-Performance-Verification-of-Flexible/991021960806004721 . 카탈로그는 1,189 resources를 표시한다. 이것을 1,189개의 독립 실험으로 해석하지 않는다. NIST 프로젝트 설명은 14시간짜리 시험 100회 이상을 안내한다. https://www.nist.gov/programs-projects/si-optimized-building-controls .

권리: 공개 NIST 카탈로그 조건과 지정 논문·최종 보고서 인용 요구를 따른다. https://catalog.data.gov/dataset/hardware-in-the-loop-laboratory-performance-verification-of-flexible-building-equipment-in ; https://www.nist.gov/open/license . 입수: DOI 데이터 페이지의 파일/리소스 목록에서 장치와 제어 시나리오별 다운로드. 이번 세션에서는 PDR 화면이 로딩 상태여서 실제 파일명과 전체 바이트, 개별 채널·불확도는 not found.

Chen 등 (2022), ASHRAE Transactions, Development of a Hardware-in-the-Loop Testbed for Laboratory Performance Verification of Flexible Building Equipment, https://www.nist.gov/publications/development-hardware-loop-testbed-laboratory-performance-verification-flexible-building . 실장비와 모델 건물을 폐루프로 결합하고 제어 응답을 다루는 연구다. Li, Chen, Wen, Fu, Pertzborn, O’Neill (2025), Journal of Building Performance Simulation, https://doi.org/10.1080/19401493.2025.2452657 에서 냉동기 보정 연구를 연결할 수 있다. 논문 전문 직접 접근은 실패하여 해당 모델 계수와 개별 시험 조건은 not found.

검증 가능: 실제 설비에 전달한 명령-응답-에너지 시계열의 후보, 정책에 따른 설비 동작 지연. 검증 불가: 가상 부하까지 실제 팹 측정으로 간주, 원시 파일 및 냉동기 경계 확인 없이 장치의 정확도 선언. HIL의 modeled building load와 measured equipment를 구분해서 저장한다. **M2 후보**.

### 4.3 D03 — TECNALIA KUBIK: 시설과 말단의 동시 기록(기존 자료의 결함 보강)

Eguiarte Fernandez, De Agustin Camacho (2021), Zenodo https://doi.org/10.5281/zenodo.4746415 ; https://zenodo.org/records/4746415 ; https://scienceportal.tecnalia.com/en/datasets/experimental-cooling-data-in-kubik-lab-building-during-the-2020-s/ . 다운로드 대상은 Zenodo Files의 cooling july_october.xlsx (웹 표기 15.3 MB; md5 8ddfa47739c6fd2c4bbdaf1cbb3e074c). 기존 보고서의 약 14.6 MB 표기와 단위/표기 차이가 있을 수 있으므로 이번에는 원 페이지 표기를 사용한다. 데이터 기간 2020-07-01~10-31, 10분 주기, 냉동기 두 대와 말단 fan-coil 두 대. 데이터 설명은 CC BY 공개로 안내된 선행 보고서와 일치하나 이번 Rights 렌더링에서 상세 버전 확인은 not found. 배포 전에 원 레코드 권리 필드를 재확인한다.

특히 원 저장자가 결측 및 오류값을 제거하지 않은 raw라고 경고한다. https://zenodo.org/records/4746415 . 실제 Q/P 쌍 후보는 HVAC_WP301.W(냉열 W)와 HVAC_ENF1_CVM.W(유효전력 W); kWh 누적 채널도 별도 존재. HVAC_CP301.PV 유량, HVAC_SP301.PV 출수, HVAC_SP302.PV 입수, HVAC_Enfriadora1.SP 설정값, HVAC_ENF1_m.OUT 운전 명령. 단위와 두 번째 장치의 매핑은 원 메타데이터 확인. 검증 가능: 국소 부하와 실제 냉열·전력의 10분/시간 집계, 계측값 교차 검산. 불가: 응축기 lift 및 실제 30초 사이클링, 공정 품질, 센서 불확도가 명시되지 않은 절대 정확도. 정확한 원시 행, 교정 성적, 응축기 온도: not found. **M2**.

### 4.4 D04 — 공개 실험 그림, 원시 파일이 없는 경우의 경계

Inampudi, Botticella, Elbel (2021), IOP Conference Series: Materials Science and Engineering 1180, 012050, https://doi.org/10.1088/1757-899X/1180/1/012050 . 기존 보고서에서 확인한 Table 2 계측 불확도(온도 ±0.1°C, 질량유량 ±0.2%, 전력 ±0.5%, 산정 냉각능력 ±2.8%, COP ±2.9%)와 Table 3 시험조건, Figures 4–5의 Q/P 맵을 재현 데이터 후보로 연결한다. 논문 사본 https://www.researchgate.net/publication/354800052_Part_load_performance_of_single_and_two_stage_compressors_-_a_comparative_experimental_study_in_a_R410A_chiller_unit . 원시 CSV·전체 점 수·데이터 라이선스는 not found. 실제 점을 그림에서 전사한 결과는 not found. 추후 그래프 디지타이징을 한다면 PDF 버전/페이지/축/점 좌표/픽셀 오차를 기록하고 측정 불확도와 합성하되 원시 데이터로 분류하지 않는다. **M2**.

추가 탐색에서 Olszewski (2022) 실험의 ON/OFF 및 VSD 공개 초록은 확인했으나 수치 도표 전체의 무료 접근 및 데이터 패키지를 확인하지 못했다(§2.2). 최신 소형 스크롤 냉동기 연구 Energies 19(23), 5642는 공개 검색 색인에서 46 kW 명목, 실제 5.7–12.0 kW, 12–26% 정격 부하의 냉각 모드 실험 설명을 찾았으나 원문 페이지 재열람이 실패했다. https://www.mdpi.com/1996-1073/19/23/5642 . 저자, 원시 데이터, 센서 불확도, 라이선스 및 전체 표: not found(접근 실패). 숫자는 후보 검색 단서일 뿐 채택 근거로 사용하지 않는다.

### 4.5 D05 — RP-1043: 널리 인용되는 실험이 곧 오픈 데이터는 아니다

Comstock (1999), Development of Analysis Tools for the Evaluation of Fault Detection and Diagnostics in Chillers, Purdue/ASHRAE RP-1043, 보고서 204쪽 서지 https://books.google.com/books/about/Development_of_Analysis_Tools_for_the_Ev.html?id=O6MqywAACAAJ . 연구에서 활용된 시험 장치는 약 90 RT(약 316 kW) R134a 원심식 냉동기이며 정상/고장 조건에서 64개 특성 등을 사용했다는 후속 논문 설명이 있다. https://www.sciencedirect.com/science/article/abs/pii/S0378778814004733 ; https://www.mdpi.com/1996-1073/14/7/1945/xml ; https://www.mdpi.com/2227-9717/11/12/3299 . 후속 논문의 분류 및 전처리 방식이 달라 행 수·고장 유형 수를 하나의 값으로 통합하지 않는다. ASHRAE 연구보고서 입수 안내 https://www.ashrae.org/technical-resources/research/research-reports . Sandia 소개 링크 https://www.sandia.gov/raiice/2026/09/29/chiller-operation-data-set/ 는 직접 열람 실패했다.

원본 데이터 파일 다운로드, 이용/재배포 라이선스, 파일 바이트, 계측기의 원 시험 불확도, 실제 원시 Q/P 행은 not found. 권리 확인 없이 제3자 GitHub 재배포본을 사용하지 않는다. 조건부 고장·운전영역 비교 대상으로만 기록하고 공개 독립 검증 데이터 확보 건수에는 넣지 않는다.

### 4.6 D06 — 냉동기 자체가 아닌 공개 냉동시스템 실측 재현 패키지

Sun, Im, Bae, Munk, Kuruganti, Fricke (2021), Scientific Data 8, 144, Dataset of low global warming potential refrigerant refrigeration system for fault detection and diagnostics. https://doi.org/10.1038/s41597-021-00927-6 . ORNL 실험은 약 43 kW급 CO2 상업용 냉동 시스템, 공랭 가스쿨러, 다중 압축기 및 글리콜/전기 히터의 모의 부하를 갖춘다. 논문 Table 4에 12 CSV, Table 5에 계측기 사양, Table 6에 실제-모델 비교, Figure 3에 압축기 전력 이력이 있다. 1초 또는 3초 수집, 정상과 고장 시험을 대응 비교하는 Python 코드도 설명한다. 직접 데이터 DOI https://doi.org/10.6084/m9.figshare.13232627 . 메타데이터 DOI https://doi.org/10.6084/m9.figshare.14384321 . 논문은 CC BY 4.0; 데이터 파일 라이선스는 DOI 접근 실패로 not found, 파일 바이트 not found. Table 5/6 개별 수치 웹 열람 실패로 구체 불확도와 Q/P 수치쌍도 not found.

유용성: 부하 변화와 실제 압축기 전력의 대응, 다중 압축기 staging, 고장/정상 쌍의 평가 코드를 참고할 수 있다. 그러나 transcritical CO2/공랭 시스템은 수냉식 ElectricEIR 계수의 독립 검증 데이터가 아니다. 해당 자료를 냉동기 계수 보정에 직접 사용하지 않는다. **A**.

### 4.7 D07 — 인접 장치에서 가져올 수 있는 실험 패키지

| 자료·저자/연도 | 입수 위치·규모·권리 | 검증 가능/불가 및 결함 |
|---|---|---|
| Sieres 및 Ortega 등, 2024, Science and Technology for the Built Environment 30(6), 611–625, 가변용량 heat pump 냉매 충전량 연구 | https://zenodo.org/records/14258572 ; https://doi.org/10.1080/23744731.2024.2312798 ; Experimental data.xlsx 46.1 kB, 75 실험, md5 ab4ffc32b5dbddf5f2ce562150bc046c. 데이터 라이선스의 실제 값은 Rights 렌더링에서 not found. | 온도, 게이지 압력, 체적유량, 압축기 전력 원자료 스키마; 논문 Fig.1 센서 위치, Table 2 계측 정밀도. 전문 403으로 개별 값과 냉각 모드 여부 not found. 대상 냉동기 검증에 직접 사용 금지. |
| Pan, Wang, Peng, 2019, 흡착식 냉동기 폐열 활용 실험 | https://data.mendeley.com/datasets/jdc56tjc7z/1 ; DOI https://doi.org/10.17632/jdc56tjc7z.1 ; Research data.rar 993 KB, CC BY 4.0 | 데이터센터 및 유리/LCD 제조 폐열 조건, 냉수·냉각수·열매체 온도. 제조 관련 실제 자료의 좋은 예이나 열구동 흡착식 장치라 전동 EIR 검증 불가. 실제 파일 수치·계측 불확도 not found. |

위 두 자료는 데이터 패키지 및 계측 경계 설계 참고(A)이며, C102 실측 검증 성공 건수에 포함하지 않는다.

## 5. 합성 벤치마크와 대회: 모델 정확도와 엔진 동작을 분리

### 5.1 S01 — LBNL/PNNL simulated chiller plant

Granderson, Lin, Chen, Casillas 등 (2022), LBNL Fault Detection and Diagnostics Datasets, OEDI, https://doi.org/10.25984/1881324 ; https://data.openei.org/submissions/5763 . 정확한 냉동기 자료 페이지 https://faultdetection.lbl.gov/dataset/simulated-chiller-plant/ . 라이선스: OEDI CC BY 4.0 링크. 다운로드: 해당 chiller plant 페이지의 Inventory PDF(737 KB), simulated chiller plant data sets ZIP(1.14 GB), TTL(페이지 표시 약 2 KB, TBD). 폼 입력 및 쿠키 필요. OEDI의 전체 랜딩 페이지에 표시되는 다운로드 크기는 FCU 리소스 등의 별도 항목이므로 냉동기 ZIP 크기와 혼동하지 않는다.

데이터는 EnergyPlus/Modelica 연성 시뮬레이션으로 생성되었고, 12층 건물 부하와 세 냉동기, 1·2차 루프, 응축수 및 탑으로 구성된다. 21 CSV, 7종 고장과 다양한 심각도 및 정상 1종, 365일, 1분 주기, 77 데이터 포인트(채널), 데이터 크기 8.14 GB로 명시. https://faultdetection.lbl.gov/dataset/simulated-chiller-plant/ . 이론상 정상 1분 행 수는 365×24×60=525,600이나 실제 행 수 및 누락은 파일 검사 전 not found.

인벤토리 https://fdddata.lbl.gov/data/Simulated_LBNL_FDD_Data_Sets_Chiller_Plant/LBNL_FDD_Data_Sets_Chiller_Plant.pdf 에서 설비 배치, Table 2의 계측 포인트/단위, 시나리오와 제어 조건을 확인한다. PDF의 일부 페이지 스크린샷도 확인했다. staging 조건의 예로 0.95 부하율과 30분 대기 조건이 문서에 나타나지만 이는 합성 제어기 정책이지 실제 압축기의 재기동 잠금시간 계측값이 아니다. 개별 CSV 이름 및 실측 센서 교정 성적은 not found(합성에는 실측 성적이 없음).

검증 가능: 여러 도구의 부하 합성, 장치별 전력 합계 및 서비스 공급, 냉동기 staging, 고장 라벨에 따른 AMS의 탐지/원인/레버 경로, 1분 기준의 수치 재현. 검증 불가: 동일 EnergyPlus 계열에서 생성한 자료로 실제 냉동기 물리 정확도 증명, 1분 자료로 30초 이하 기동 검증. 생성 모델을 코드의 정답으로 쓰는 시험과 외부 실험 시험을 분리한다. 알려진 범위 한계는 1개 합성 건물/기후 및 정의된 제어·고장 조건. 파일 내부의 추가 결측/중복/오류율은 not found.

### 5.2 S02 — BOPTEST: 실행 가능한 폐루프 시험대

Blum 등 (2021), Building Optimization Testing Framework (BOPTEST) for simulation-based benchmarking of control strategies in buildings, Journal of Building Performance Simulation 14(5), 586–610, https://doi.org/10.1080/19401493.2021.1986574 . 테스트 사례 multizone_office_complex_air, https://ibpsa.github.io/project1-boptest/testcases/ibpsa/testcases_ibpsa_multizone_office_complex_air/ . 문서 버전 v0.9.0의 사례에는 3개 냉동기, 12층을 3개의 대표 층으로 축약한 건물, Spawn EnergyPlus+Modelica와 FMU가 설명된다. API https://api.boptest.net ; 코드/실행 안내 https://github.com/ibpsa/project1-boptest ; 라이선스 https://github.com/ibpsa/project1-boptest/blob/master/license.md . 파일 크기와 정확한 시간별 관측 행 수 not found.

입수 및 재현 제안: 저장소 태그/커밋·Docker 이미지 digest·test case 버전을 고정하고 해당 사례를 실행, available measurements/inputs를 확인한다. peak_cool_day 또는 typical_cool_day 같은 명시된 시나리오를 고정하고 초기화, warmup, step, advance, KPI 및 결과 이력을 보관한다. 동일 에너지 가격·날씨·제어 입력의 paired run을 구성한다. 실제 공장에 BOPTEST의 비용·쾌적도 지표를 그대로 쓰지 말고 공정 서비스 온도 및 미충족 냉열로 바꿔 별도 계약을 만든다. 이 모델의 한계는 건물 기반 및 합성 ground truth, FMU가 내부 상세 센서·계수 모두를 외부에 노출하지 않을 수 있다는 점. 실제 센서 불확도와 대상 팹 실측 결과 not found.

### 5.3 A01 — 실제 대회 데이터: ASHRAE Great Energy Predictor III와 BDG2

ASHRAE 2019 GEPIII, Kaggle https://www.kaggle.com/c/ashrae-energy-prediction/data ; https://www.kaggle.com/competitions/ashrae-energy-prediction/overview/dataset-references . 데이터 페이지 표기 6 CSV, 2.61 GB, 3년 시간별 자료, meter 종류 electricity/chilledwater/steam/hotwater. 라이선스 Subject to Competition Rules, 별도 확인 필요. 사이트 0의 전기 계량값이 kBTU로 기록된 단위 문제가 공지되어 있다. 시간별 전력량과 순간 전력, 냉수 열량을 혼동하면 안 된다. 리더보드의 점수 RMSLE는 이 프로젝트의 kW 절대 오차가 아니다.

Miller, Kathirgamanathan, Picchetti, Arjunan, Park, Nagy, Raftery, Hobson, Shi, Meggers (2020), Scientific Data 7, 368, https://doi.org/10.1038/s41597-020-00712-x ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7591488/ . BDG2는 1,636 비주거 건물, 3,053개 계량기, 2016–2017년 시간별 약 5,360만 측정값의 공개 데이터다. 저장소 https://github.com/buds-lab/building-data-genome-project-2 에서 data/meters/raw, cleaned, kaggle, metadata 및 notebooks 취득. 저장소 라이선스 CC BY-SA 4.0: https://github.com/buds-lab/building-data-genome-project-2/blob/master/LICENSE . Kaggle의 조건과 BDG2 권리는 구분한다. 실제 압축기 계측·수온·유량과 불확도는 not found. 논문은 cleaned에서 장시간 0과 전력 0값 등을 제거했다고 설명하므로 실제 OFF 상태를 검증하려면 raw와 함께 봐야 한다. 자료 규모는 실제 건물 다양성을 의미할 뿐 장치별 Q/P 맵의 수가 아니다.

검증 가능: 시설 총량 예측 기준선, 날짜별 홀드아웃, 결측 및 단위 오류 처리, 집계와 요금 장부. 불가: 전력계가 건물 전체이므로 냉동기 전용 전력으로 가정하는 것, lift·부분부하·사이클링 계수 식별. 이번 검색에서 수냉식 냉동기의 실측 Q/P, lift, 기동상태까지 공개하며 블라인드 평가하는 직접 경쟁 대회는 not found. 따라서 대회 자료의 랭킹을 냉동기 물리 정확도 증거로 사용하지 않는다.

## 6. 원자료 품질과 운전영역 확인

### 6.1 실제 현장 자료에서의 결측 위험 — 조건부

2025년 Sustainability 17(5), 2196, Performance Prediction of a Water-Cooled Centrifugal Chiller in Standard Temperature Conditions Using In-Situ Measurement Data, https://www.mdpi.com/2071-1050/17/5/2196 . 서울 건물의 두 원심 냉동기에서 15분 간격 자료를 분석했다. 논문 §3.3의 표는 최초 118,464, 결측/이상치 제거 89,091, 에너지수지 기준 제거 25,549, 남은 3,824를 보고한다. 남은 비율은 계산상 약 3.23%인데 본문 설명은 약 2%로 서술한다. 또한 본문의 열수지 제거 기준 문구에는 ±5% 'within'과 위반의 관계가 모호하게 나타난다. 이를 그대로 전처리 규칙으로 복사하지 않는다. 공개 검색 결과에서 Table 1 센서 사양과 COP 불확도 §3.2.2 위치는 확인했으나 전체 원문 재열람 실패, 저자명과 원자료 라이선스/실측 행은 not found. 이 연구의 보정계수는 여기서 채택하지 않는다. **관행과 논쟁적 선택을 구분:** 물리 잔차 검사를 활용하는 것은 유용하지만 모델이 기대하는 단조성을 기준으로 시험 관측을 삭제하면 모델 실패 영역을 없앨 수 있다. 이 문제는 본 보고서의 방법론적 지적이다.

### 6.2 계측 불확도와 검증 가능 영역

NIST TN1297 Appendix A, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; §7 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty .

$$
u_Q^2=J_Q\Sigma J_Q^\top,\qquad
u_{\Delta T}^2=u_{Ti}^2+u_{To}^2-2\,cov(T_i,T_o).
$$
$$
(u_Q/Q)^2\approx (u_m/\dot m)^2+(u_{c_p}/c_p)^2+(u_{\Delta T}/\Delta T)^2.
$$

J_Q는 Q의 계측 입력 미분 벡터, Σ는 공분산, u_Q [kW_th], u_deltaT [K], 상대 불확도는 무차원. 마지막 근사식은 독립항 가정일 때만 사용한다. 작은 ΔT에서 상대 오차가 커지므로 무조건 삭제하지 않고 절대 오차와 검출한계를 별도로 표시한다. 예시(가정): u_deltaT=0.15 K이면 ΔT=5 K의 온도차 상대항은 3%, ΔT=0.5 K에서는 30%다. 이 계산은 특정 계측기의 보증값이 아니다.

권장 검증 전 처리 계약(제안):
1. 원시 단위·스케일링·센서 날짜를 먼저 고정한다. 정격 COP/모델 예측과 무관하게 결측 및 물리 계측 범위만 검사한다.
2. $b=Q_c-Q_e-P_{ch}$ [kW]를 열수지 진단값으로 저장한다. 과도 상태, 장치 내부 저장, 외부 열누설, 전력 경계 차이로 비영이 될 수 있다. 장치가 안정화된 것으로 정의한 구간의 잔차만 불확도와 비교한다.
3. 물측 lift와 PLR의 공통 지지영역을 장치별로 저장한다. 온도 최소/최대의 직사각형 전체가 측정된 것은 아니므로 실제 샘플의 convex hull, 최근접 거리, 유량·상태별 지지 여부도 기록한다. 계수 레코드의 선언 범위는 실험 관측영역과 별도다.
4. OFF, 저부하, 과도, 정상부하, 고 lift에 대해 원래 모집단/유효 개수/제외 사유를 모두 저장한다. 시험 데이터를 이용한 계수 선택이나 정제 임계값의 사후 조정 금지.
5. 파일의 DOI/실험 ID, SHA256, 라이선스, 파일 크기, 행 수, 시간대, 시작/종료, 결측률, 파싱 코드 버전, raw-to-scaled 규칙과 불확도 출처를 manifest에 기록한다. 본 조사에서 각 원시 파일의 SHA256 및 행 수: not found.

## 7. (e) 사전 봉인된 held-out 검증 계약

### 7.1 M-H1: NIST IBAL 실제 시간 이력, 조건부 전력 예측

새로 내려받을 DB의 전 실험 목록을 이용한다. 재현 가능한 선정 규칙(제안): 동일 물리 장치 Chiller 2, 동일 유체 조성, 동일 계측 경계 및 제어 버전, 냉각 모드인 실험 중 필수 채널을 가진 날짜를 정렬한다. 첫 2/3 실험 ID로 보정, 마지막 1/3은 전력 관측값을 열지 않고 시험으로 봉인한다. 하나의 연속 이력은 분리하지 않는다. 같은 계측 구간의 반복이 다른 split에 들어가지 않도록 동일 날짜/연속 실험은 하나의 그룹으로 묶는다. 학습에 충분한 실험이 없으면 추가 측정까지 판정 보류한다. 전체 DB와 원리 근거: https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/database ; https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/known-issues .

구체적으로 재현 가능한 초기 후보는 공개 샘플의 이틀 충전 중 두 번째 충전의 전체 10초 이력(정지→재시작 포함). 학습에 사용하지 않고, NIST의 설명에 나온 충전 구간을 timestamp와 제어 신호로 확인하여 전체 파일과 마스크를 동결한다. https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data . 실제 시작/종료 timestamp와 데이터 행 번호는 다운로드 미완료로 not found. 따라서 아직 이 케이스는 선택 규칙이 명시된 시험 후보이지 봉인 완료가 아니다. 선행 보고서의 첫째 날/둘째 날 시험과 달리 전체 DB에서 calibration shift를 검사하고 다른 실험으로 훈련하는 것이 핵심이다.

| 계약 요소 | 명세 |
|---|---|
| 입력 이력 | 원 10초 timestamp, flow_e, T_ei, T_eo, T_ci, enable 및 유체, 동일 metadata로 Q_e 계산; 필요 시 응축기 측 채널; T_sp와 actual_on을 독립 기록 |
| 예측 관측량 | P_ch [kW_e], 해당 구간 누적 전력량 E [kWh_e] |
| 금지 입력 | 시험 P_ch, 전력으로 역산한 COP·PLR, 미래 전력 및 미래 상태. 조건부 시험에서만 측정 T_eo와 Q_e 허용 |
| 상태 | 입력으로 제공한 초기 루프온도·운전 명령, 초기화 방법 고정 |
| 출력 해상도 | 원 10초 및 비교용 30초 평균; Q는 샘플별 계산 후 시간가중 집계 |
| 별도 검증 | 실제 on-time과 기동 횟수는 센서가 확인되는 경우에만 평가 |
| 합격 계약 | 아래 §7.3의 사용목적·불확도·절대 오차 기준을 시험 관측값 공개 전에 고정 |
| 현재 결과 | not found: 다운로드, 훈련, 실제 예측, 판정 미실행 |

독립 부하 요청 명령이 없으면 이 시험은 Q→P의 조건부 예측만 검증한다. 실제 수요→냉수 공급→전력의 전체 시스템 정확도로 확대 해석하지 않는다.

### 7.2 S-H1: 고정 입력과 모델 재현(실측이 아닌 합성 단위 시험)

§3의 A/B 레코드에서 각 장치 자신의 정격 x,y, 명목 유량, p_max, p_min을 사용한다. x는 reference adapter에서 설정/실제값을 같게 유지하고, 증발기 입수온도는 해당 실제 제거열과 유량의 열수지에 맞게 계산한다. 응축기 입수 일정, 냉각능력 충분 여부를 분리해 계산한다. 제어 입력은 다음 고정 순서로 30초씩 6틱, 180초이다. 아래는 본 보고서가 정한 입력이며 실측 아님.

| 시간 [s] | 요청/현재 Q_av | enable | 관측할 분기 |
|---|---:|---|---|
| 0–30 | 0 | OFF | 0전력(대기 제외) |
| 30–60 | p_min/2 | ON | 평균 r=0.5 |
| 60–90 | p_min | ON | r=1 전환 |
| 90–120 | 0.50 | ON | 정상 부분부하 |
| 120–150 | 1.10 | ON | p_max=1.03 공급 제한과 미충족 |
| 150–180 | 0 | OFF | 정지·누적량 |

예측 P_ch, Q_e, Q_unmet, r, E [kW_e, kW_th, kW_th, 1, kWh_e]를 동일 단위와 수식으로 독립 스칼라 계산 및 외부 모델에 비교한다. EPlus의 CAPFT 입력 관례와 Buildings의 평활화·동적 저장을 동일하게 만들 수 없는 경우 해당 차이를 명시하고 정상상태 점만 비교한다. 사전 합격선 예시(제안): 순수 스칼라 계산에는 상대 10^-8 또는 절대 10^-8 kW 중 큰 값, 외부 엔진의 수치 허용치는 solver 설정을 기반으로 별도 고정. 엔진 실행·실측 합격 결과는 not found. 근거: https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.ElectricEIR.html ; https://bigladdersoftware.com/epx/docs/26-2/engineering-reference/chillers.html ; §3 두 레코드 원문.

### 7.3 M-H1 지표 및 허용치 — 결과 확인 전 선택

$$
e_k=\hat P_k-P_k,\quad
RMSE_{P,w}=\sqrt{\frac{\sum_k e_k^2\Delta t_k}{\sum_k\Delta t_k}},\quad
Bias_{P,w}=\frac{\sum_k e_k\Delta t_k}{\sum_k\Delta t_k}.
$$
$$
E_{obs}=\sum_k P_k\Delta t_k/3600,\quad
\Delta E=\sum_k e_k\Delta t_k/3600,\quad
RE_E=100\Delta E/E_{obs}.
$$

예측과 관측 P는 kW_e, 시간 s, RMSE/Bias kW_e, E_obs와 ΔE kWh_e, RE_E %. E_obs가 검출한계보다 클 때만 상대오차를 정의한다. 온도 및 공급열의 RMSE는 동일 식에 K와 kW_th를 사용한다. 불확도는 $u_e^2=u_{P,obs}^2+J_f\Sigma_xJ_f^\top$ (독립 오차 가정)에서 계산하고 상관이 있으면 공분산을 반영한다. NIST 불확도 원리 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

허용치의 실제 프로젝트 값은 not found. 아래는 결과 공개 전에 담당자가 승인할 예시 판정 계약:
- 냉각 요청 서비스 온도/미충족 냉열은 공정 품질 허용치로 결정. 서비스 기준이 없으면 에너지 모델만 평가.
- 비용 레버의 최소 유의 절감액 C_min [원]과 전기 단가 c [원/kWh]를 사전에 정하면 E_min=C_min/c [kWh]. 차이를 구분할 수 있을 정도로 작은 오차 예산 δ_E를 정한다. 같은 정책 비교에서 양쪽 예측 오차 상관을 고려한다.
- 탐색용 절대 전력 RMSE≤0.05 P_ref kW, 기간 |RE_E|≤5%를 예시로 선택 가능. P_ref=Q_ref/COP_ref. 실험기의 계측 및 입력 불확도가 목적 허용치를 넘으면 기준을 완화하지 않고 판정 불가. 이 값은 표준 또는 논문이 보증한 합격값이 아니라 제안이다.
- 유효 데이터 비율, OFF/저부하/정상/고 lift의 표본 수, 평균 오차, 누적 에너지, 미충족 냉열을 함께 보고한다. 전체 RMSE만 낮아도 저부하 오차는 별도 실패할 수 있다. 시간 상관이 있으면 실험 단위 또는 시간 블록 단위 불확도 평가를 사전에 선택한다.
- 테스트 관측값 열람 후 변경한 허용치로 합격을 선언하지 않는다. 새 독립 실험을 확보할 때까지 기존 시험을 탐색으로 분류한다.

실측 전 과정을 위한 후속 시험의 입력 계약은 독립 열원/공정 요청 및 공급 설정 이력을 외생적으로 주고 T_eo,Q_e,P_ch를 동시에 예측하는 것이다. NIST HIL 자료에서 실제 장비와 시뮬레이션 부하의 경계가 확인되면 첫 후보로 선택한다. https://doi.org/10.18434/mds2-3058 . 30초 부하 급변에서 실측 서비스·전력 동시 공개 이력은 not found.

## 8. 연구 라이브러리 운영과 남은 증거 공백

제안한 자산 등록 키: evidence_id, kind(measured_lab/measured_field/HIL/manufacturer_curve/simulation/adjacent), source_url, DOI, version/commit, license, access_method, file_name, bytes, checksum, instrument_id, uncertainty_type, signal_roles, measured_envelope, declared_envelope, train_ids, test_ids, metric_contract, validation_status. 출처 URL로부터 원자료를 별도로 받아야 할 경우 license_verified 이전에는 공개 배포하지 않는다.

| 구체 요청 | 이번 확인 결과 |
|---|---|
| 독립 장치별 전체 EIR 계수 및 선언 영역 | 두 추가 공개 레코드 확보; 실제 원시 회귀 및 공분산 not found |
| 원시 실측 냉각능력과 전력의 쌍, 양측 수온·유량 | NIST IBAL 파일/채널 경로, TECNALIA 파일 및 채널, 논문 맵 위치 확보. 원시 행 직접 검산 not found |
| 실험 불확도 | NIST 계측 보고서 및 기존 R410A 논문 표. 전체 장치·모든 측정 행의 불확도 not found |
| 실제 팹 국소 부하–공급–전력 전 과정 | not found |
| 장치 고유 저부하 기동/정지 손실 | not found |
| 동일 공장 내 독립 장치 간 검증 및 외부 공장 검증 | not found |
| 대회 | GEPIII 건물 총량 대회 확인. 냉동기 직접 블라인드 Q/P/lift 대회 not found |
| 실측 holdout 실행 결과 | not found; 계약만 정의 |
| 재현 소스 | EnergyPlus, Buildings, Copper, NIST, BOPTEST의 입수 경로 확인. 실제 빌드·FMU 실행 결과 not found |

조사 방법상 URL의 공개 접근성과 파일 다운로드 성공을 구분했다. 기존 보고서와 같은 자료를 사용할 때는 데이터 결함, 더 큰 DB, 채널 매핑, 또는 데이터 접근성만 보완했다. 일부 출판사 페이지와 PDF 스크린샷, NIST PDR 및 figshare 다운로드 화면이 실패하여 그 부분은 추정으로 채우지 않았다. 자료의 실제 라이선스와 파일을 확인하기 전에는 자동 수집·복제하지 않는다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 — 최종 권고 및 출처

| ID | 우리 사례에서 바꿀 것 | 근거 URL |
|---|---|---|
| C102-D01 | NIST 전체 DB에서 실험 ID와 당시 메타데이터·교정계수를 묶어 독립 실측 시험 자산화 | https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/database ; https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/known-issues ; https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf |
| C102-D02 | 실장비와 가상 부하가 공존하는 HIL에서 측정/합성 경계를 구분하고 명령-응답 이력을 보존 | https://doi.org/10.18434/mds2-3058 ; https://www.nist.gov/publications/development-hardware-loop-testbed-laboratory-performance-verification-flexible-building |
| C102-D03 | 국소 도구 냉열과 시설 냉동기·펌프 전력을 따로 계측하고 결측/오류가 남은 raw를 별도 보관 | https://zenodo.org/records/4746415 ; https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data |
| C102-D04 | EnergyPlus setpoint와 Buildings actual outlet 관례를 모델 버전으로 분리하고 저장·복원 및 동일 입력 시험 | https://bigladdersoftware.com/epx/docs/26-2/engineering-reference/chillers.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.ElectricEIR.html ; https://github.com/NatLabRockies/EnergyPlus/blob/develop/src/EnergyPlus/ChillerElectricEIR.cc |
| C102-D05 | 장치별 계수 세트 전체와 p_min/p_unl, 정격·온도범위를 보존. 최소 PLR 0.40 사례를 포함하여 저부하 분기 시험 | https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.Data.ElectricEIR.ElectricEIRChiller_York_YT_563kW_10_61COP_Vanes.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.Data.ElectricEIR.ElectricEIRChiller_Multistack_MS_172kW_3_67COP_None.html |
| C102-D06 | Copper 초기 곡선은 제조사/추정 등급으로만 등록하고 실측 검증 표시는 별도로 유지 | https://github.com/pnnl/copper ; https://pnnl.github.io/copper/_modules/copper/generator.html |
| C102-D07 | LBNL 21개 합성 시나리오로 다중 냉동기 staging·고장·AMS 경계 테스트를 추가하되 물리 검증 점수와 분리 | https://faultdetection.lbl.gov/dataset/simulated-chiller-plant/ ; https://doi.org/10.25984/1881324 |
| C102-D08 | BOPTEST로 고정 날씨/부하/가격·제어의 폐루프 비교 계약을 구성 | https://github.com/ibpsa/project1-boptest ; https://ibpsa.github.io/project1-boptest/testcases/ibpsa/testcases_ibpsa_multizone_office_complex_air/ ; https://doi.org/10.1080/19401493.2021.1986574 |
| C102-D09 | 실제 ON/OFF 및 VSD의 측정 분기 필요. 평균 r을 실제 기동 횟수로 오인하지 않음 | https://doi.org/10.1016/j.apenergy.2021.118440 ; https://doi.org/10.1088/1757-899X/1180/1/012050 |
| C102-D10 | 정제 시 0값을 보존하고 데이터 누락·단위 결함을 명시하며 관측된 지지영역별 결과를 기록 | https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/known-issues ; https://zenodo.org/records/4746415 ; https://doi.org/10.1038/s41597-020-00712-x ; https://www.mdpi.com/2071-1050/17/5/2196 |
| C102-D11 | 대회 데이터는 시설 집계·홀드아웃 방법에만 활용하고 냉동기 자체 성능 증거로 사용하지 않음 | https://www.kaggle.com/c/ashrae-energy-prediction/data ; https://github.com/buds-lab/building-data-genome-project-2 |
| C102-D12 | 장치·시간 단위 홀드아웃과 kW/kWh/K/kW_th 오차 예산을 사전 고정, 계측 불확도 때문에 분해 불가능하면 판정 보류 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/database ; https://doi.org/10.18434/mds2-3058 |
