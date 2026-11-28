---
id: P106-webgpt-practice
question_id: P106
domain: common-engine
source: webgpt-practice
title: 재순환 건조의 시간 가변 급기 조건 시험
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 급기 수분 두 경계에서만 후보를 판정
---
# P106 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P106 · 현장 실무 · 표준 · 벤더
## 재순환 건조 루프에서 과도 입구 습도를 전파해야 한다는 증거

- 조사 기준일: 2026-11-29
- 관점: 현장 운전·계측, 산업 표준·핸드북, 벤더 문서, 산업 보고서·사례, 공개 검증 자료
- 대상: 공기 또는 수증기를 건조 매체로 사용하는 재순환 가열·건조 루프
- 범위 제외: 기존 일반 조사에서 다룬 Modelica/FMI 일반론과 범용 건조 방정식의 반복

## 요약 판정

**결론: 시간변화 입구 습도를 전파하는 것은 현장 실무와 산업 핸드북에 부합한다. 다만, 공개 자료에서 '재순환 루프 + 입구 습도 step과 ramp + 제품 질량의 연속 측정 + 실제 복귀(return) 공기 습도 센서'를 한 실험에서 모두 제공하는 완전한 검증 세트는 찾지 못했다.**

확인된 근거는 다음처럼 나뉜다.

1. ASHRAE의 산업 건조 시스템 장은 재순환율이 건조공기의 습도에 영향을 주므로 건조기 전체의 공기 습도 분포를 계산해야 한다고 명시한다. 2023판에는 재순환율 72.5%와 72.1%인 산업 건조 예제가 있다.
2. 산업 계측 문헌은 공급공기 습도를 제어변수로, 배출공기 습도를 제품의 수분 제거 상태를 관측하는 변수로 구분한다. 배출 습도와 제품 질량·초기/최종 수분을 함께 사용해 수분수지를 확인한다.
3. 제조사 문서는 복귀공기를 제습·여과·냉각하고 다시 가열하는 실제 폐회로 구조, 배출 습도에 따른 배기 팬 제어, 노점 계측 등을 보여준다.
4. 공개 실험자료는 제품 질량과 공기 습도의 step 또는 ramp 응답을 각각 제공한다. 그러나 제품 질량·복귀공기 센서·재순환 루프가 동시에 갖춰진 공개 자료는 확인되지 않았다.
5. 따라서 엔진에는 입구 습도비의 시간 이력, 혼합 체적, 운송 지연, 제품의 수분 방출, 복귀공기 부하를 연결하는 동적 상태가 필요하다. 이 구조의 정확도는 별도 시험으로 검증해야 한다.

이 보고서에서 **확립된 사실**, **현장에서 흔히 쓰는 관행**, **이번 엔진에 제안하는 모델링 가설**을 구분한다. 벤더 제품의 수치나 특정 재료의 계수를 보편적 상수로 취급하지 않는다.

---

# 1. (a) 의사결정량·관측 단위·의사결정 시점

## 1.1 전파할 양은 RH가 아니라 건공기 기준 습도비다

실무 계산의 기본 상태량은 상대습도(RH) 하나가 아니라 습도비다.

\[
W=\frac{m_v}{m_{da}}
\]

- \(W\): 습도비, kg water/kg dry air
- \(m_v\): 수증기 질량, kg
- \(m_{da}\): 건조 공기 질량, kg

공기와 수증기를 이상기체 혼합물로 근사하면 다음과 같다.

\[
W=0.621945\frac{p_v}{P-p_v}
\]

\[
p_v=\phi p_{ws}(T)
\]

- \(P\): 혼합기체 절대압력, Pa
- \(p_v\): 수증기 분압, Pa
- \(p_{ws}(T)\): 온도 \(T\)에서의 포화수증기압, Pa
- \(\phi\): 상대습도(0~1)
- \(T\): 온도
- \(W\)의 실무 표시 단위: g water/kg dry air

노점 \(T_{dp}\)를 측정하면 \(p_v=p_{ws}(T_{dp})\)로 계산할 수 있다. RH는 온도에 민감하므로 히터가 공기를 가열하면 수증기 질량이 변하지 않아도 RH는 낮아진다. 따라서 RH를 그대로 물질수지 상태량으로 사용하면 현열 가열과 수분 제거를 혼동한다.

**확립된 사실:** ASHRAE 2023 산업 건조 시스템 장은 공급·배출·보충공기 습도비를 g/kg dry air로 계산하고, 수분 제거량을 건조공기 질량유량과 습도비 차이로 연결한다.

출처: ASHRAE, *2023 ASHRAE Handbook—HVAC Applications*, Chapter 31, “Industrial Drying Systems”, 특히 §2 “Applying Hygrometry to Drying” 및 §3 “Dryer Calculations”.
https://handbook.ashrae.org/Handbooks/A23/SI/A23_Ch31/a23_ch31_si.aspx

## 1.2 제품 수분은 건량 기준으로 보관한다

제품의 수분 함량은 습량 기준과 건량 기준을 구분해야 한다.

\[
X_{db}=\frac{m_w-m_d}{m_d}
\]

\[
X_{wb}=\frac{m_w-m_d}{m_w}
\]

- \(X_{db}\): 건량 기준 수분 함량, kg water/kg dry solid
- \(X_{wb}\): 습량 기준 수분 함량, kg water/kg wet product
- \(m_w\): 젖은 제품 질량, kg
- \(m_d\): 건조 고형물 질량, kg

변환식은 다음과 같다.

\[
X_{db}=\frac{X_{wb}}{1-X_{wb}}
\]

건조 고형물 질량이 일정하다고 보면 제품에서 빠져나온 물의 질량은 다음과 같다.

\[
M_{evap,prod}=m_d\left[X_{db}(t_0)-X_{db}(t_1)\right]
\]

건량 기준은 분모가 고정되므로 동적 수분수지에 편리하다. Richter et al.(2024)의 공개 가문비나무 데이터도 건조 목재 질량을 기준으로 수분 함량을 kg/kg로 계산한다. Innes와 Redman(2005)의 산업 목재 보고서 역시 \(u=(m_w-m_d)/m_d\)를 사용한다.

출처:
- Jan Richter, Kamil Staněk, Pavel Kopecký, 2024, *Data in Brief*, 55, 110729. https://doi.org/10.1016/j.dib.2024.110729
- T. Innes, A. Redman, 2005, *Improvement of Hardwood Drying Schedules*, Forest and Wood Products Research and Development Corporation, Project PN01.1302. https://era.dpi.qld.gov.au/id/eprint/3139/1/PN01.1302_Improved_drying_schedules_2005.pdf

## 1.3 의사결정의 운영 정의

이 보고서에서 의사결정은 시각 \(t_k\)에서 다음 제어 설정값을 선택하는 것으로 정의한다.

\[
u_k =
\{\text{재순환율, 보충·배기 유량, 히터 설정, 제습기 재생 설정, 순환 유량}\}_{t_k}
\]

의사결정의 결과량은 단순한 현재 RH가 아니다.

\[
y_k =
\left\{
X_{db}(t_k+H),
T_p(t_k+H),
W_s(t),W_r(t),
E(t),\text{제약 위반 여부}
\right\}
\]

- \(H\): 예측 지평, s 또는 min
- \(T_p\): 제품 온도, K 또는 °C
- \(W_s\): 제품 구간 공급공기 습도비, kg/kg dry air
- \(W_r\): 제품 구간 복귀공기 습도비, kg/kg dry air
- \(E\): 에너지 사용량, J 또는 kWh

목표 예시는 잔류 수분 \(X_{db}(t_k+H)\)가 목표 이하가 되도록 하면서 제품 온도, 에너지, 최대 RH/노점, 결로 및 설비 운전 제약을 만족하는 설정값을 선택하는 것이다.

**이번 엔진에 대한 제안:** 기존에 선언된 두 경계조건에서 후보별 판정을 하는 기능을, 시간 이력이 있는 공급공기 상태를 입력으로 받는 기능으로 확장한다. 이때 미래의 실제 습도 측정값을 의사결정 시점에서 이미 알고 있는 것처럼 사용하지 않는다. \(t_k\)까지의 측정 이력, 현재 상태, 예정된 설정값, 명시적으로 제공된 외기 예보만 사용한다.

## 1.4 관측 단위는 시간 × 위치 × 제품 배치다

한 개의 RH 평균값이나 한 개의 제품 수분값만 저장해서는 지연과 수분수지를 식별할 수 없다.

| 관측 단위 | 필수 필드 | 단위·설명 |
|---|---|---|
| 시간 | timestamp, sample interval | UTC 또는 명시된 설비 시계, s |
| 외기·보충공기 | \(T,\phi\) 또는 \(T_{dp},P\) | °C, 0~1 또는 °C, Pa |
| 혼합기 출구·공급 | \(T,W,\dot m_{da}\) | °C, kg/kg dry air, kg/s |
| 제품 구간 출구·복귀 | \(T,W,\dot m_{da}\) | °C, kg/kg dry air, kg/s |
| 제습기 | 입·출구 \(W,T\), 재생 상태 | kg/kg dry air, °C, 운전 모드 |
| 배기·응축수 | 배기 유량·습도, 응축수 질량 | kg/s, kg/kg dry air, kg |
| 제품 | batch ID, \(m_w,m_d,X_{db},T_p\) | kg, kg, kg/kg, °C |
| 설비 상태 | fan speed, damper, heater, wheel speed | %, 위치, kW 또는 명시된 단위 |

가능하면 공급 센서는 혼합기·히터 이후 제품 진입 전, 복귀 센서는 제품을 통과한 뒤 제습기나 보충공기와 섞이기 전 위치에 둔다. 이렇게 해야 제품이 공기에 추가한 수분과 외기 혼합·제습 효과를 분리할 수 있다.

Kemp(2007)는 입구 습도 계측과 배출 습도 계측을 별도 기능으로 설명하고, 배출 측정으로 제품의 수분 제거를 추정할 때 제품의 초기·최종 수분을 함께 측정해 교차 확인하도록 설명한다.
출처: Ian C. Kemp, 2007, “Humidity Effects in Solids Drying Processes”, *Measurement and Control*, 40(9), pp. 268–271. https://doi.org/10.1177/002029400704000901

## 1.5 센서 응답시간도 관측 모델에 포함한다

Vaisala HMP7 제조사 사양은 다음과 같다.

- RH 측정 범위: 0~100% RH, 최대 +95°C 노점 조건
- +23°C에서 RH 정확도: 0~90% RH 범위에서 ±0.8% RH
- RH \(T_{63}\) 응답시간: 15 s
- 온도 측정 범위: −70~+180°C
- +23°C에서 온도 정확도: ±0.1°C
- 온도 소자: IEC 60751 F0.1 등급 Pt100 RTD

\(T_{63}\)는 센서 출력이 입력 변화의 약 63%에 도달하는 시간이다. 센서를 1차 지연으로 근사하면

\[
\tau_s\frac{dW_{meas}}{dt}=W_{true}-W_{meas}
\]

에서 \(\tau_s\approx T_{63}\)로 둘 수 있다. 이는 센서 자체의 근사 모델이지, 덕트·혼합실의 전체 지연을 의미하지 않는다. 실제 설치의 보호 필터, 유속, 오염, 샘플링 간격은 별도로 확인해야 한다.

출처: Vaisala, *HMP Series with MMP8 and TMP1 User Guide*, HMP7 specifications.
https://docs.vaisala.com/r/M212022EN-M/en-US/GUID-39149B80-C4B3-4179-A200-6F86CD12FCEC

---

# 2. 산업 표준·핸드북이 실제로 다루는 범위

## 2.1 관련 표준과 가이드라인

| 문서 | 판·상태 | 실제로 지원하는 검증 요소 | 다루지 않는 것 |
|---|---|---|---|
| ASHRAE Handbook—HVAC Applications, Ch.31 | 2023 | 재순환율, 공급·배출·보충공기 습도비, 수분 제거량, 상업용 건조기 계산, 실험실과 상업 설비 차이 | 동적 혼합 체적과 시간 지연의 표준 검증 절차 |
| BS EN ISO 5167-1 | 2022, BSI Current | 원형 만관에서 차압식 유량계의 유량 계산, 설치와 불확도 | 맥동 유량 측정, 혼합공기 습도 측정 |
| BS EN ISO 12570 | 2000+A2:2018, BSI Current | 고온 건조법에 의한 재료 수분 함량의 기준 측정 | 연속 온라인 수분 센서의 동적 응답 |
| BS EN ISO 12571 | 2021, BSI Current | 다공성 건축재의 흡습 특성, 데시케이터·항온항습실 방법, 평형 수분 함량 | 산업용 재순환 루프의 과도 응답 |
| BS EN ISO 12572 | 2016+A1:2024, BSI Current | 등온 cup method로 수증기 투과도·투과율 측정 | 공정 중 시간변화 습도와 복귀공기 피드백 |
| BS EN 60068-3-11 | 2007 | 기후시험 챔버의 온습도 조건 불확도 계산을 위한 지침 | 건조기 루프의 제품 수분수지와 운송 지연 |
| BS 1339-1 | 2002, 2024-03-05 철회 | 과거 습도 용어·정의·공식 문서 | 현재 신규 설계의 현행 표준으로 사용 불가 |

출처:
- ASHRAE 2023 Handbook, Chapter 31: https://handbook.ashrae.org/Handbooks/A23/SI/A23_Ch31/a23_ch31_si.aspx
- BSI, BS EN ISO 5167-1:2022: https://knowledge.bsigroup.com/products/measurement-of-fluid-flow-by-means-of-pressure-differential-devices-inserted-in-circular-cross-section-conduits-running-full-general-principles-and-requirements-1
- BSI, BS EN ISO 12570:2000+A2:2018: https://knowledge.bsigroup.com/products/hygrothermal-performance-of-building-materials-and-products-determination-of-moisture-content-by-drying-at-elevated-temperature
- BSI, BS EN ISO 12571:2021: https://knowledge.bsigroup.com/products/hygrothermal-performance-of-building-materials-and-products-determination-of-hygroscopic-sorption-properties-1
- BSI, BS EN ISO 12572:2016+A1:2024: https://knowledge.bsigroup.com/products/hygrothermal-performance-of-building-materials-and-products-determination-of-water-vapour-transmission-properties-cup-method-2
- BSI, BS EN 60068-3-11:2007: https://landingpage.bsigroup.com/LandingPage/Undated?UPI=000000000030110126
- BSI, BS 1339-1:2002 status: https://knowledge.bsigroup.com/products/humidity-terms-definitions-and-formulae

### 표준에 대한 해석

- ISO 12570은 제품 수분 함량을 기준 측정값과 비교하는 데 유용하다. 하지만 온라인 질량 센서나 제품 내부 수분 확산의 시간상수를 정해 주지는 않는다.
- ISO 12571은 평형 흡습 곡선을 얻는 데 유용하다. 동적 흡습·탈습의 속도나 재순환 루프의 체류시간을 정해 주지 않는다.
- ISO 12572는 등온 cup 시험이다. 재료의 수증기 투과 특성을 비교하는 자료이지, 공급공기 습도의 step/ramp에 대한 제품 질량 응답 시험이 아니다.
- ISO 5167-1은 차압식 유량 측정의 기준으로 사용할 수 있지만, 만관·단상·아음속 조건에 한정되며 맥동 유량에는 적용되지 않는다. 따라서 팬 제어로 유량이 빠르게 변하는 구간은 별도 검증이 필요하다.
- IEC 60068-3-11은 온습도 시험 챔버의 조건 불확도에 참고할 수 있지만, 건조기 루프의 수분수지나 제품의 수분 제거량을 검증하는 표준은 아니다.
- BS 1339-1:2002는 BSI에서 2024년 3월 5일 철회된 것으로 표시된다. BSI 페이지에서 대체 문서는 확인하지 못했다.
- VDI·SEMI·VDA·SAE 문서 중 재순환 건조 루프의 시간변화 입구 습도 전파와 제품 질량·복귀공기 센서를 함께 검증하는 직접 적용 표준은 찾지 못했다. 이는 이번 공개 검색 범위의 결과이며, 해당 기관의 모든 유료 문서를 완전 조사했다는 뜻은 아니다.

## 2.2 ASHRAE 산업 건조 예제: 현장 수치의 기준점

ASHRAE 2023 Chapter 31의 첫 번째 예제는 젤라틴 건조기다.

| 스트림 | 건구온도 | 습구온도 | 습도비 |
|---|---:|---:|---:|
| 공급공기 | 50°C | 30°C | 18.7 g/kg dry air |
| 배출공기 | 40°C | 29.5°C | 22 g/kg dry air |
| 보충공기 | 27°C | 18.6°C | 10 g/kg dry air |

이 예제에서 공기의 수분 픽업은

\[
22-10=12\ \mathrm{g/kg_{da}}
\]

이고, 계산된 재순환 비율은 72.5%, 보충공기 비율은 27.5%다. 건조 제품은 bone-dry gelatin 41 kg/h이며 초기·최종 수분은 각각 건량 기준 228%, 32%다.

두 번째 예제는 수산화마그네슘 연속 건조기다.

- 제품 처리량: 0.38 kg/s
- 수분 함량: 82% wet basis에서 4% wet basis로 감소
- 물 제거율: 0.285 kg/s
- 순환공기: 71.1°C dry bulb, 37.8°C wet bulb
- 공급공기 습도비: 29.0 g/kg dry air
- 보충공기 습도비: 8.7 g/kg dry air
- 건조층 통과 속도: 1.27 m/s
- 건조층 적재량: 33.3 kg/m²
- 실험 건조시간: 25 min
- 경험에 의한 상업 설비 건조시간: 42.5 min
- 재순환 비율: 72.1%

이 예제들은 재순환 비율과 제품의 수분 방출이 공급·배출 공기 습도에 연결된다는 직접적인 실무 근거다. 다만 이 값들은 특정 젤라틴·수산화마그네슘 건조 예제이지, 다른 재료나 건조기의 보편적인 설정값이 아니다. 특히 실험실 건조시간에 1.7을 곱한 상업 설비 보정은 해당 예제의 경험값이며 일반 상수로 전용하면 안 된다.

출처: ASHRAE, *2023 ASHRAE Handbook—HVAC Applications*, Chapter 31, §2–3.
https://handbook.ashrae.org/Handbooks/A23/SI/A23_Ch31/a23_ch31_si.aspx

## 2.3 현장 운전 관행: 습도·유량·배기를 함께 제어한다

ASHRAE는 재순환율이 바뀌면 건조공기 습도도 달라지므로 건조기 전체의 습도 상태를 분석해야 한다고 명시한다. 터널 건조기에서는 트레이 과적재가 압력손실을 키워 공기 유량을 떨어뜨릴 수 있고, 제어판에 검증된 유량을 표시하며 고·저 유량 및 고습도 경보를 두는 실무를 설명한다.

즉, 습도만으로 공정 상태를 판단하는 것은 부족하다. 유량과 제품 적재량이 달라지면 같은 습도비라도 제품이 받는 물질전달 조건은 달라진다.

출처: ASHRAE 2023 Handbook, Chapter 31, §2 및 “Tunnel Dryers”.
https://handbook.ashrae.org/Handbooks/A23/SI/A23_Ch31/a23_ch31_si.aspx

## 2.4 벤더 문서에서 확인되는 실제 제어 구조

### Conair — 수지 건조기의 폐회로

Conair의 수지 건조기 설명은 제품 호퍼에서 수분을 흡수한 공기를 복귀시키고, 필터·제습 휠을 거쳐 재가열한 후 제품에 다시 공급하는 폐회로를 설명한다. 제습 휠은 별도 재생공기로 수분을 제거한다.

이는 다음 구조를 실제 설비의 기본 구성으로 취급한다는 근거다.

\[
\text{제품 구간}\rightarrow\text{복귀공기}\rightarrow
\text{제습}\rightarrow\text{가열}\rightarrow\text{제품 구간}
\]

출처: Conair, “Resin Dryers: What do they do, and how do they work? The basics?”
https://www.conairgroup.com/resources/resource/resin-dryers-what-do-they-do-and-how-do-they-work-the-basics/

### Novatec — 노점 계측과 복귀공기 처리

Novatec NovaWheel PowerGuard 제품 문서는 공정공기 출구의 Vaisala 노점 센서, 복귀공기 예냉기, 필터·드레인을 설명한다. 해당 제품군의 운전 지침에는 복귀공기 온도를 140°F(약 60°C) 이하로 유지해야 −40°F(−40°C) 노점 수준을 얻을 수 있다는 조건이 제시된다. 센서 교체 주기도 연간으로 제시한다.

이 수치는 해당 제습 휠 제품의 조건이다. 모든 제습기·재순환 건조기에 적용되는 보편 한계가 아니다.

출처: Novatec, “NovaWheel PowerGuard Desiccant Wheel Dryer”.
https://www.novatec.com/products/novawheel-powerguard-desiccant-wheel-dryer/

### ANDRITZ — 배출 습도 설정값으로 배기 팬을 제어

ANDRITZ Feed & Biofuel 건조 제어 브로슈어는 건조 구역별 재순환 팬과 배기 흐름을 설명한다. 배출공기 습도 설정값을 사용해 배기 팬 속도를 조절하고, 구역별 공기 재순환과 제품 체류시간을 관리한다. 제시된 펠릿 건조기의 제품층 두께는 110 mm, 체류시간은 약 20 min, 건조온도 범위는 81~110°C다.

이는 복귀·배출 습도가 단순 보고용 값이 아니라 실제 설비의 배기 조절에 연결될 수 있음을 보여준다. 다만 브로슈어는 특정 펠릿 건조 시스템의 제품 자료이며, 제어 알고리즘의 정확도나 동적 응답 검증 데이터를 제공하지 않는다.

출처: ANDRITZ, *Drying Control*, Feed & Biofuel brochure.
https://www.andritz.com/resource/blob/600390/bf516d2b6f946204493abce645c2f3fe/drying-control-brochure-data.pdf

### Valmet — 산업 건조 후드의 습도·압력·유량 관리

Valmet의 제지 건조 후드 사례는 후드 내부 습도와 압력, 공기 유량의 균형을 다룬다. 문서에 제시된 사례에서는 후드의 습도 측정값이 설계 기준보다 낮았고, 누기와 과도한 배기·급기가 에너지 사용을 높이는 문제로 설명된다. 후드 습도 센서는 6개월마다 재교정하는 관행이 제시된다.

문서의 수치는 제지 건조 후드 사례이므로 목재·수지·다공성 제품의 건조 루프에 그대로 옮기면 안 된다. 다만 산업 현장에서 습도 센서, 공기 유량, 압력 및 에너지 소비를 함께 관리한다는 증거다.

출처: Valmet, “Optimizing dryer hood ventilation”.
https://www.valmet.com/insights/articles/up-and-running/performance/XTControl/

## 2.5 현장과 학술 모델의 차이

Kemp(2007)는 배출 습도 계측이 고온·고습·분진·필터 오염 때문에 어렵고, 실제 공장에서는 자동제어만이 아니라 운전자의 수동 조정도 여전히 중요하다고 설명한다. 반면 학술 모델은 재료의 표면 물질전달, 공극 내 확산, 섬유 내부 확산, 흡습 이력 등을 분리해 모델링한다.

**해석:** 실제 현장에서는 모든 내부 물리장을 직접 측정하지 못한다. 현장 제어는 공급·배출 습도, 온도, 유량, 제품 질량, 팬·댐퍼 설정값처럼 계측 가능한 값으로 구성된다. 학술 모델의 상세한 재료 물성은 현장 측정값과 연결되지 않으면 실제 제어 개선을 보장하지 않는다.

출처:
- Ian C. Kemp, 2007, *Measurement and Control*, 40(9), pp. 268–271. https://doi.org/10.1177/002029400704000901
- ASHRAE, 2023 Handbook, Chapter 31. https://handbook.ashrae.org/Handbooks/A23/SI/A23_Ch31/a23_ch31_si.aspx
- Valmet, “Optimizing dryer hood ventilation”. https://www.valmet.com/insights/articles/up-and-running/performance/XTControl/

---

# 3. (b) 혼합 체적·운송 지연·복귀공기 수분 부하를 포함하는 방법

이 절의 동적 방정식은 산업 표준이 지정한 특정 차수의 모델이 아니다. ASHRAE의 건조공기 수분수지와 현장 재순환 구조를 바탕으로, 보존법칙을 적용해 이번 엔진에 권고하는 최소 모델이다.

## 3.1 재순환 혼합기

복귀공기와 외기·보충공기가 완전히 혼합되는 이상적인 혼합기에서는 건공기 질량유량으로 가중한 습도비를 사용한다.

\[
W_{mix}=
\frac{\dot m_{da,r}W_r+\dot m_{da,m}W_m}
{\dot m_{da,r}+\dot m_{da,m}}
\]

- \(\dot m_{da,r}\): 복귀공기 건공기 질량유량, kg/s
- \(\dot m_{da,m}\): 보충공기 건공기 질량유량, kg/s
- \(W_r\): 복귀공기 습도비, kg/kg dry air
- \(W_m\): 보충공기 습도비, kg/kg dry air

재순환 비율은

\[
r=\frac{\dot m_{da,r}}
{\dot m_{da,r}+\dot m_{da,m}}
\]

이므로

\[
W_{mix}=rW_r+(1-r)W_m
\]

이 된다.

제습기·응축기·흡착기가 혼합기 뒤에 있다면 그 장치에서 제거되는 수분을 별도 항으로 처리한다.

\[
W_s=W_{mix}-\frac{\dot m_{water,remove}}{\dot m_{da,total}}
\]

- \(W_s\): 제품 구간 공급 습도비
- \(\dot m_{water,remove}\): 제습기·응축기 등이 제거하는 물의 질량유량, kg/s

제습 장치의 수분 제거율을 상수로 두는 것은 초기 축약 모델에는 가능하지만, 재생 상태나 포화·흡착 부하가 변하는 경우에는 독립적인 상태가 필요하다.

## 3.2 혼합 체적의 동적 수분수지

완전혼합 체적 \(V\) 안에 있는 건공기 질량을 \(M_{da,V}\)라고 하자. 체적 내 습도비는 \(W_V\)다.

\[
M_{da,V}\frac{dW_V}{dt}
=
\sum_i\dot m_{da,i}W_i
-
\sum_j\dot m_{da,j,out}W_V
+
\dot m_{evap}
-
\dot m_{cond}
-
\dot m_{ads}
\]

- \(M_{da,V}\): 체적 내부 건공기 질량, kg
- \(W_i\): 각 유입 스트림 습도비, kg/kg dry air
- \(\dot m_{da,i}\): 유입 건공기 질량유량, kg/s
- \(\dot m_{da,j,out}\): 유출 건공기 질량유량, kg/s
- \(\dot m_{evap}\): 체적 내부 제품 등에서 공기로 증발하는 물, kg/s
- \(\dot m_{cond}\): 응축으로 제거되는 물, kg/s
- \(\dot m_{ads}\): 제습제·벽면 등에 흡착되어 공기에서 빠지는 물, kg/s

유입·유출 건공기 질량유량이 같고, 외부 수분원과 제거원이 없는 단일 혼합 체적이라면

\[
\frac{dW_V}{dt}=\frac{W_{in}-W_V}{\tau_V}
\]

\[
\tau_V=\frac{M_{da,V}}{\dot m_{da}}
\]

이 된다. 일정 밀도와 일정 체적유량을 근사하면

\[
\tau_V\simeq\frac{\rho_{da}V}{\dot m_{da}}
=\frac{V}{Q}
\]

이다.

- \(\tau_V\): 혼합 체적의 시간상수, s
- \(\rho_{da}\): 체적 상태에서 건공기 밀도, kg/m³
- \(Q\): 같은 상태 기준 체적유량, m³/s

이 모델은 체적 내부가 잘 섞인다는 가정이다. 실제 설비에서 유동 단락, 성층화, 사각지대가 있으면 단일 혼합 체적은 응답을 지나치게 빠르게 예측할 수 있다.

## 3.3 덕트의 운송 지연

단면과 유속이 일정하고 벽면 흡착·응축·누기가 없는 단순 덕트에서는

\[
W_{out}(t)=W_{in}(t-\tau_d)
\]

\[
\tau_d=\frac{L}{u}=\frac{V_{duct}}{Q}
\]

- \(L\): 덕트 길이, m
- \(u\): 평균 유속, m/s
- \(V_{duct}\): 덕트 체적, m³
- \(Q\): 체적유량, m³/s
- \(\tau_d\): 순수 운송 지연, s

이 지연은 혼합 체적의 시간상수와 다르다. 혼합 체적은 입력을 완만하게 만들고, 플러그 흐름 지연은 입력의 도착 시점을 늦춘다.

## 3.4 혼합 체적 여러 개를 직렬로 연결하는 근사

실제 배관·혼합실을 하나의 이상적 CSTR로 표현하기 어렵다면 동일한 혼합 체적 \(N\)개를 직렬 연결할 수 있다.

전체 평균 체류시간을 \(\tau_m\)으로 두면 선형 근사 전달함수는

\[
H(s)=e^{-s\tau_d}
\left(1+\frac{s\tau_m}{N}\right)^{-N}
\]

이다.

- \(s\): 라플라스 변수
- \(N\): 직렬 혼합 체적 수
- \(\tau_m\): 직렬 혼합 체적의 전체 평균 체류시간
- \(\tau_d\): 별도로 둔 순수 운송 지연

\(N=1\)은 하나의 완전혼합 체적, \(N\)이 커질수록 플러그 흐름에 가까워진다. \(N\)은 문헌에서 가져올 보편 상수가 아니다. 빈 루프에서 수행한 step 시험이나 별도의 추적 시험으로 식별해야 한다.

**권고:** 초기 구현은 1개 혼합 체적 + 명시적 덕트 지연으로 시작한다. step 응답의 상승시간·감쇠를 설명하지 못할 때만 직렬 체적 수를 늘린다.

## 3.5 제품에서 복귀공기로 이동하는 수분 부하

제품 구간을 제어체적으로 잡으면

\[
\frac{dM_{v,cv}}{dt}
=
\dot m_{da,s}W_s
+
\dot m_{evap}
-
\dot m_{da,r}W_r
-
\dot m_{cond}
\]

이다.

- \(M_{v,cv}\): 제품 구간 공기 내부 수증기 질량, kg
- \(\dot m_{da,s}\): 공급 건공기 질량유량, kg/s
- \(\dot m_{da,r}\): 복귀 건공기 질량유량, kg/s
- \(W_s,W_r\): 공급·복귀 습도비
- \(\dot m_{evap}\): 제품에서 공기로 증발하는 물, kg/s
- \(\dot m_{cond}\): 제품 구간 내부 응축수 발생률, kg/s

유입·유출 건공기 질량유량이 같으면

\[
\dot m_{evap}
=
\dot m_{da}(W_r-W_s)
+
\frac{dM_{v,cv}}{dt}
+
\dot m_{cond}
\]

가 된다.

정상상태이고 제품 구간 내 응축이 없다면

\[
\dot m_{evap}=\dot m_{da}(W_r-W_s)
\]

이다.

이 식이 복귀공기 습도를 제품의 수분 방출과 연결하는 핵심이다. 공급 습도만 제품 모델에 입력하고 복귀 습도를 독립적인 출력으로 계산하지 않으면, 제품에서 빠져나온 수분이 재순환 공급공기에 미치는 영향을 잃는다.

ASHRAE 2023 Chapter 31은 정상상태에서 건조 제품의 물 제거율이 공기 습도비 차이와 건공기 유량으로 연결된다는 식을 제공한다. 위의 시간 미분 항은 같은 보존법칙을 과도 상태로 확장한 것이다.

출처: ASHRAE 2023 Handbook, Chapter 31, §3 “Dryer Calculations”.
https://handbook.ashrae.org/Handbooks/A23/SI/A23_Ch31/a23_ch31_si.aspx

## 3.6 제품 수분 상태와 연결

건조 고형물 질량이 일정하다면

\[
m_d\frac{dX_{db}}{dt}=-\dot m_{evap}
\]

이다.

표면 물질전달을 축약하면 다음 형태를 쓸 수 있다.

\[
\dot m_{evap}
=
\beta A
\left[
\rho_{v,s}(T_p,X_{db},\mathcal H)
-
\rho_{v,a}
\right]
\]

- \(\beta\): 표면 질량전달계수, m/s
- \(A\): 노출 면적, m²
- \(\rho_{v,s}\): 제품 표면 평형 수증기 밀도, kg/m³
- \(\rho_{v,a}\): 공기 수증기 밀도, kg/m³
- \(T_p\): 제품 온도
- \(\mathcal H\): 흡습·탈습 이력 상태

이 식은 표면 전달만으로 충분한 경우의 축약형이다. 내부 수분 확산이 느리면 기존 다공성 제품 모델이 내부 상태를 계산해야 한다. 표면 물질전달계수와 내부 확산계수를 하나의 상수로 합치면 공기 측 지연과 제품 내부 지연을 구분할 수 없다.

Richter et al.(2024)은 가문비나무 시편의 표면 질량전달계수를 물의 증발 질량 손실과 Fick 법칙을 이용해 별도로 측정했다. Ramarao와 Chatterjee(1997)는 종이 시트의 외부 표면 전달, 공극 내 수증기 확산, 섬유 내부 수분 이동을 구분했다.

출처:
- Richter et al., 2024, *Data in Brief*, 55, 110729. https://doi.org/10.1016/j.dib.2024.110729
- B.V. Ramarao, S.G. Chatterjee, 1997, “Moisture Sorption by Paper Materials under Varying Humidity Conditions”, *The Fundamentals of Papermaking Materials*, 11th Fundamental Research Symposium, Cambridge, pp. 703–749. https://doi.org/10.15376/frc.1997.2.703

## 3.7 재순환 루프 전체 수분수지

전체 루프를 제어체적으로 잡으면 내부 재순환 흐름은 경계에서 상쇄된다.

\[
\frac{dM_{v,loop}}{dt}
=
\dot m_{da,makeup}W_{makeup}
+
\dot m_{evap}
-
\dot m_{da,bleed}W_{bleed}
-
\dot m_{cond}
-
\dot m_{des}
\]

- \(M_{v,loop}\): 루프 내부 공기에 저장된 수증기 질량, kg
- \(\dot m_{da,makeup}\): 보충공기 건공기 질량유량, kg/s
- \(W_{makeup}\): 보충공기 습도비
- \(\dot m_{da,bleed}\): 배기·배출 건공기 질량유량, kg/s
- \(W_{bleed}\): 배기 습도비
- \(\dot m_{des}\): 제습기·흡착기에서 제거되는 물의 질량유량, kg/s

이 식은 외기 유입, 제품 증발, 배기, 응축, 제습기 제거를 모두 기록하는 루프 수준의 물질수지다. 내부 복귀 유량을 외부 유입·유출로 중복 계산하면 수분수지가 맞지 않는다.

## 3.8 센서 지연과 실제 설비 지연의 분리

센서 응답, 덕트 지연, 혼합 체적 지연을 하나의 지연 상수로 합치지 않는다.

\[
W_{sensor}(t)
=
\mathcal H_{sensor}\left[W_{physical}(t)\right]
\]

초기에는 1차 센서 지연을 사용하고, 제품 구간의 공기 상태는 혼합 체적·운송 지연 모델에서 계산한다. 센서의 \(T_{63}\)와 설치 후 step 응답을 확인해 계측 지연을 따로 식별한다.

Vaisala HMP7의 \(T_{63}=15\) s는 센서 자체 사양이다. 이 값을 덕트 체류시간이나 건조기의 혼합 시간상수로 쓰면 안 된다.

출처: Vaisala, *HMP Series with MMP8 and TMP1 User Guide*, HMP7 specifications.
https://docs.vaisala.com/r/M212022EN-M/en-US/GUID-39149B80-C4B3-4179-A200-6F86CD12FCEC

## 3.9 엔진의 저장·복원 상태

**이번 엔진에 대한 설계 권고:** 중간 상태를 저장하고 정확히 복원하려면 다음 항목을 상태 스냅샷에 포함한다.

- 각 혼합 체적의 \(M_{v,V}\) 또는 \(W_V\)
- 각 덕트의 지연 버퍼 또는 과거 경계 입력 이력
- 제습기·흡착기의 수분 부하와 재생 상태
- 제품의 \(X_{db}\), 내부 수분 분포, 흡습 이력
- 센서 필터 상태
- 응축수 누적량과 배기·보충 유량의 적분 상태

현재 \(W\)와 제품 수분만 저장하고 지연 버퍼를 저장하지 않으면, 복원 후 동일한 미래 입력을 주어도 이전과 같은 복귀공기 응답이 나오지 않는다. 지연 요소는 과거 입력을 기억하기 때문이다.

---

# 4. (c) 현장 수치·계수 범위·적용 한계

아래 수치는 서로 다른 장비·재료·시험 조건에서 나온다. 공통 엔진의 기본값으로 바로 복사하지 않는다.

## 4.1 산업 운전 및 설계 예제

| 출처·조건 | 보고된 값 | 단위·분모 | 적용 한계 |
|---|---|---|---|
| ASHRAE 젤라틴 건조 예제 | 재순환 72.5%, 보충 27.5% | 공기 질량유량 비율 | 41 kg/h bone-dry gelatin, 특정 온습도 조건 |
| ASHRAE 젤라틴 예제 | 공급 18.7, 배출 22, 보충 10 | g/kg dry air | 정상상태 습도비 |
| ASHRAE 수산화마그네슘 예제 | 재순환 72.1%, 보충 27.9% | 공기 질량유량 비율 | 연속 컨베이어 건조기 |
| ASHRAE 수산화마그네슘 예제 | 공급 29.0, 보충 8.7 | g/kg dry air | 71.1°C 순환공기, 37.8°C 습구 |
| ASHRAE 수산화마그네슘 예제 | 공기 속도 1.27, 적재 33.3 | m/s, kg/m² | 특정 건조층 형상 |
| ASHRAE 상업화 예제 | 실험실 25 min → 상업 42.5 min | min | 경험 보정 1.7배, 보편 상수가 아님 |
| Novatec NovaWheel | 복귀공기 140°F 이하, 노점 −40°F 목표 | °F | 특정 제습 휠 제품의 운전 조건 |

출처:
- ASHRAE 2023 Handbook, Chapter 31: https://handbook.ashrae.org/Handbooks/A23/SI/A23_Ch31/a23_ch31_si.aspx
- Novatec NovaWheel PowerGuard: https://www.novatec.com/products/novawheel-powerguard-desiccant-wheel-dryer/

## 4.2 산업 계측 문헌의 수치

Kemp(2007)는 건조기 설계·운전 계산 사례를 제시한다.

| 항목 | 문헌의 값 | 단위 | 해석·제한 |
|---|---:|---|---|
| 증발 수분 부하 예제 | 120 | kg/h | 특정 공정의 수분 제거량 |
| 공기 습도비 차이 | 36 | g/kg dry air | 공급·배출 차이 |
| 계산 공기량 | 약 3,330 | kg/h dry air로 해석되는 질량유량 | 습도비 차이를 이용한 질량수지 |
| 설계 여유 | 10 | % | 해당 설계 예제의 여유 |
| 노점 10°C 부근의 습도비 | 약 7~8 | g/kg dry air | 대기압 부근의 공기 조건 |
| 제습 휠 출구 예시 | 2 이하 | g/kg dry air | 강한 제습을 사용하는 특정 설비 사례 |
| 가죽 건조 재순환 예시 | 40~50% RH, 40~80°C | RH, °C | 해당 재료·설비 운전 사례 |
| 수분수지 교차 확인 | 약 5% 이내 | 질량수지 차이 | 해당 문헌의 실무 확인 기준, 보편 표준 합격값 아님 |

Kemp는 수분수지가 약 5% 이내에서 일치하는지 확인하는 실무 사례를 설명한다. 이는 특정 산업 문헌의 교차 확인 기준이지 모든 재료·계측 시스템에 적용되는 표준 허용오차가 아니다.

주의할 단위 문제도 있다. 논문 본문에는 일부 제약조건의 절대습도 단위가 g/kg로 인쇄되어 있지만, 식과 다른 표의 수치와 일관되지 않는 부분이 있다. 따라서 해당 근사식을 단위 확인 없이 코드에 옮기지 않는다. 이 단위 모순을 해소할 원저자의 정정 자료는 찾지 못했다.

출처: Ian C. Kemp, 2007, “Humidity Effects in Solids Drying Processes”, *Measurement and Control*, 40(9), pp. 268–271.
https://doi.org/10.1177/002029400704000901

## 4.3 제지 건조 후드의 산업 사례

Valmet 사례는 다음 값을 제시한다.

- 측정된 후드 습도: 약 109 g/kg
- 설계 기준으로 제시된 습도: 약 160 g/kg
- 후드 누기량 관련 공기: 약 57 kg/s
- 열 손실 추정: 약 2.8 MW 또는 증기 약 4.9 t/h
- 문서의 에너지 비율: 증기 사용량의 약 7.3%
- 별도 팬 최적화 사례: 팬 전력 약 500 kW 절감, 약 4개월 투자회수 사례

원문은 후드의 습도·압력·공기 유량의 균형과 센서 재교정을 다룬다. 109 g/kg와 160 g/kg의 분모가 본문에서 명확히 지정되지 않은 경우가 있으므로, 이 값을 엔진의 건공기 기준 습도비 계수로 바로 사용하지 않는다. 제지 후드의 공기 흐름과 일반 재순환 건조 루프는 서로 다른 설비 경계다.

출처: Valmet, “Optimizing dryer hood ventilation”.
https://www.valmet.com/insights/articles/up-and-running/performance/XTControl/

## 4.4 센서 수치

| 장비 | 사양 | 단위·조건 | 해석 |
|---|---|---|---|
| Vaisala HMP7 | RH 정확도 ±0.8 | %RH, +23°C, 0~90%RH | 제조사 교정 기준 |
| Vaisala HMP7 | RH \(T_{63}\) 15 | s | 센서 응답, 루프 지연 아님 |
| Vaisala HMP7 | 온도 정확도 ±0.1 | °C, +23°C | 제조사 교정 기준 |
| Vaisala HMP7 | 온도 범위 −70~+180 | °C | 프로브 헤드 범위 |

출처: Vaisala HMP Series User Guide, HMP7 specifications.
https://docs.vaisala.com/r/M212022EN-M/en-US/GUID-39149B80-C4B3-4179-A200-6F86CD12FCEC

## 4.5 재료별 물질전달계수: 가문비나무

Richter et al.(2024)의 실험은 23°C에서 상대습도 72%와 95% 사이의 step 변화를 가문비나무 시편에 적용했다.

| 항목 | 보고값 | 조건 |
|---|---:|---|
| 시편 크기 | 20 × 50 × 5 | mm |
| 공기 온도 | 23 | °C |
| RH 수준 | 72 ↔ 95 | %RH |
| 공기 속도 | 1.0 및 0.3 | m/s |
| 표면 질량전달계수 \(\beta\) | 0.0135 | m/s, 1.0 m/s 공기 |
| 표면 질량전달계수 \(\beta\) | 0.0070 | m/s, 0.3 m/s 공기 |
| 위치별 계수 차이 | 최대 약 15 | % |
| 질량 표준불확도 | ±3.4 | mg, 보정 질량 계산 포함 |
| 질량 확장불확도 | ±7 | mg, 약 95% 신뢰수준 |
| 수분 함량 확장불확도 | ±0.008 | kg/kg, 약 ±4% 상대 |
| 공기 데이터 기록 간격 | 1 | min |

이 계수는 5 mm 두께, 한쪽 면만 노출된 가문비나무 시편, 특정 풍속·시험장치의 결과다. 다른 제품, 형상, 온도, RH, 유동장에 그대로 적용하면 안 된다. 문헌은 시편 위치별 계수 차이가 최대 15%였다고 보고하므로, 위치 평균 하나만 사용하면 실제 장치의 국소 편차를 놓칠 수 있다.

출처: Jan Richter, Kamil Staněk, Pavel Kopecký, 2024, *Data in Brief*, 55, 110729.
https://doi.org/10.1016/j.dib.2024.110729

## 4.6 재료별 계수: 종이 시트의 ramp 흡습 실험

Ramarao와 Chatterjee(1997)는 종이 시트의 흡습 응답을 실험하고 외부 표면 전달, 공극 내 수증기 확산, 섬유 내부 수분 이동을 구분했다.

| 항목 | 보고값 | 단위·조건 |
|---|---:|---|
| 시편 면적 | 10 × 10 | cm |
| 두께 | 약 0.29 | mm |
| 평량 | 290 | g/m² |
| 시험 온도 | 약 23.7 | °C |
| ramp RH | 15 → 45 | %RH |
| ramp 지속시간 | 30~120 | min |
| 표면 전달계수 \(k_f\) | 0.25 | cm/s = 0.0025 m/s |
| 공극 수증기 확산계수 \(D_p\) | 0.0063 | cm²/s = \(6.3\times10^{-7}\) m²/s |
| 섬유 내부 전달계수 \(k_i\) | 0.0035 | s⁻¹ |
| RH 평균에서 최대 편차 | 1.04 | %RH |
| 평형 수분 함량 평균에서 최대 편차 | 0.06 | % |

\(k_i=0.0035\ \mathrm{s^{-1}}\)는 해당 실험에서 ramp 응답을 설명하도록 얻은 값이다. 저자들은 \(k_i\)가 약 0.01 s⁻¹보다 커지면 모델 응답에 미치는 영향이 작아진다고 설명한다. 이는 종이 시트와 해당 선형화 모델의 결과이지, 모든 다공성 제품의 섬유·공극 전달계수 범위가 아니다.

출처: B.V. Ramarao, S.G. Chatterjee, 1997, “Moisture Sorption by Paper Materials under Varying Humidity Conditions”, *The Fundamentals of Papermaking Materials*, 11th Fundamental Research Symposium, Cambridge, pp. 703–749.
https://doi.org/10.15376/frc.1997.2.703
공개 PDF: https://bioresources.cnr.ncsu.edu/wp-content/uploads/2020/03/1997.2.703.pdf

## 4.7 수치의 전용 가능성 요약

- ASHRAE의 재순환 비율 72.1~72.5%는 실제 산업 설계 예제에서 나온 기준점으로 쓸 수 있지만, 엔진 기본값으로 고정하면 안 된다.
- Kemp의 10% 설계 여유와 5% 수분수지 확인은 실무 사례다. 표준 허용오차로 간주하면 안 된다.
- Valmet의 제지 후드 수치는 제지 공정의 환기·에너지 사례다. 제품 건조의 표면 물질전달계수로 사용할 수 없다.
- Novatec의 −40°F 노점과 140°F 복귀공기 조건은 특정 제습 휠 제품의 사양이다.
- 가문비나무와 종이 시트의 \(k_m,\beta,D_p,k_i\)는 해당 재료·형상·시험조건에서만 직접적인 근거가 있다.
- 독립 실험 없이 임의의 계수 범위를 공통 물리 엔진의 보편 기본값으로 설정할 근거는 찾지 못했다.

---

# 5. (d) 공개 step/ramp 검증자료와 접근 조건

## 5.1 완전한 통합 데이터 세트는 찾지 못했다

요청한 조건은 다음 네 요소가 같은 공개 실험에 들어 있어야 한다.

1. 입구 습도 step 시험
2. 입구 습도 ramp 시험
3. 제품 질량의 시간별 측정
4. 제품 구간의 복귀공기 습도 센서

이 네 조건을 모두 만족하는 공개 자료는 찾지 못했다. 대신 서로 보완적인 공개 자료 세 개와 현장 벤더 자료를 확인했다.

## 5.2 자료 A — 가문비나무의 RH step 변화와 질량 측정

**논문:** Jan Richter, Kamil Staněk, Pavel Kopecký, 2024, “Data from the experiment of dynamic moisture transport in spruce wood under cyclic step-changes in relative humidity 72–95 %”, *Data in Brief*, 55, 110729.

- 실험 기간: 45일
- 온도: 23°C
- RH: 72%와 95% 사이의 step 변화
- 시편: 20 × 50 × 5 mm 가문비나무
- 공기 터널: 5개, 각 단면 92 × 92 mm²
- RH·온도 센서: 각 시편 터널의 입구와 출구, 주 챔버, 습도 공급 용기
- 공기 조건 기록: 1분 간격
- 시편 질량: Sartorius L420S 정밀저울로 수동 측정
- 각 측정에서 시편은 실험실 환경에 30~40초 노출
- 초기 공기 속도: 1.0 m/s, 후속 조건: 0.3 m/s
- 장기 평형: 각 RH 단계에서 약 4~5일
- 후속 주기 시험: 95/72% RH를 16/8시간으로 전환

데이터 시트는 시편 기본 정보, 질량·수분 함량 변화, 시편 온도 차이, 경계조건, 흡습 함수, 수증기 투과 함수로 구성된다. 공기 온도·RH 경계조건은 시편이 있는 두 터널의 입구·출구 센서 네 개의 평균이다. 이는 제품 구간의 입·출구 측정으로 볼 수 있지만, 공기가 실제로 복귀해 다시 공급되는 폐회로는 아니다.

**측정·시험 제한**
- 질량은 연속 load cell이 아니라 수동 저울로 측정했다.
- 측정 때마다 시편이 30~40초 동안 챔버 밖 실험실 조건에 노출됐다.
- 네 번째 주기 중 팬 하나가 고장 나 목표 RH가 벗어났다. 저자들은 실제 조건이 기록되어 있어 그 주기의 재료 거동 데이터는 활용 가능하다고 설명한다.
- 1032시간 시점의 질량 측정이 누락됐다.
- PMMA 챔버가 RH 변화에 따라 변형되고 일부 접합부가 파손되어 유연 테이프로 보수했다.
- 수분 투과 함수의 유효성은 RH 70% 초과 범위로 제한된다고 명시돼 있다.

**접근·이용 조건**
- 논문: 공개 접근, CC BY 4.0
- 데이터: Mendeley Data, DOI 10.17632/dbfdm6sy6x.1
- 데이터 URL: https://data.mendeley.com/datasets/dbfdm6sy6x/1
- 논문 URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/

이 자료는 step에 대한 재료 질량 응답, 공기 입·출구 센서, 재료 물성 함수를 함께 제공한다. 다만 완전한 재순환 루프의 return-to-supply 지연을 검증할 수는 없다.

## 5.3 자료 B — 종이 재료의 ramp 습도와 연속 질량 측정

**논문:** B.V. Ramarao, S.G. Chatterjee, 1997, “Moisture Sorption by Paper Materials under Varying Humidity Conditions”, *The Fundamentals of Papermaking Materials*, 11th Fundamental Research Symposium, Cambridge, pp. 703–749.

실험 장치는 건조공기와 포화공기를 혼합해 시험 챔버의 습도를 조절하고, Mettler PM 200 recording balance에 종이 시트를 걸어 질량을 연속 측정했다.

- 시편: 10 × 10 cm, 약 0.29 mm 두께
- 재료: 290 gsm bleached kraft linerboard
- 시험 RH ramp: 15%에서 45%까지
- ramp 시간: 30~120 min
- 시편 질량: 연속 기록
- 실험 후 oven-dry 질량을 측정해 수분 함량 산정
- RH 평균 편차: 최대 1.04%
- 평형 수분 함량 평균 편차: 최대 0.06%

이 논문은 RH의 step과 ramp 변화를 제어기에 프로그램할 수 있다고 설명한다. 다만 **시간에 따른 질량 응답을 제시한 과도 실험은 ramp 시험**이고, step 데이터는 주로 각 RH 수준에서 평형에 도달한 후 얻은 흡습·탈습 곡선이다. 따라서 시간분해 step 질량 응답과 ramp 질량 응답을 모두 제공하는 자료로 과장하면 안 된다.

또한 시험 장치는 건조공기와 포화공기를 섞어 챔버를 연속 통과시키는 구조다. 실제 복귀공기를 재순환하는 폐회로는 아니며, 제품 구간 return-air 센서도 확인되지 않는다.

**접근·이용 조건**
- 공개 PDF: https://bioresources.cnr.ncsu.edu/wp-content/uploads/2020/03/1997.2.703.pdf
- DOI: https://doi.org/10.15376/frc.1997.2.703
- 원시 CSV 데이터: 찾지 못함
- 별도 재사용 라이선스: 찾지 못함

이 자료는 ramp 입력에 대한 연속 제품 질량 응답을 검증하는 데 유용하다. 다만 종이의 선형 흡습 등온선 근사는 저자들이 작은 RH 변화에 대해 사용한 것이며, RH 90~100% 부근에서는 등온선 외삽과 응축 가능성 때문에 오차가 커진다고 보고한다.

## 5.4 자료 C — 산업용 목재 건조의 30분 고습도 처리와 null result

**보고서:** T. Innes, A. Redman, 2005, *Improvement of Hardwood Drying Schedules*, Forest and Wood Products Research and Development Corporation, Project PN01.1302, Final Report.

실제 산업용 목재 건조 조건을 모방한 0.13 m³ 실험용 가마에서 건조 조건과 적재 질량을 5분 간격으로 측정했다.

- 재료: spotted gum, 100 × 26 mm 보드
- 고습도 처리: 70°C dry-bulb, 1°C wet-bulb depression에서 30분
- 시험 시점: 평균 수분 함량 15%와 11%에서 각각 시험
- 비교: 각 시험에서 처리군과 비처리군 15개 보드씩
- 평가: 최종 수분 함량과 건조 속도 차이

**중요한 부정적 결과:** 두 시험 모두 고습도·증기 처리를 한 보드와 처리하지 않은 보드 사이에서 건조 속도에 유의한 차이를 확인하지 못했다. 즉, 짧은 고습도 처리가 항상 건조 속도에 의미 있는 영향을 주는 것은 아니다.

이는 습도 step 또는 pulse를 넣었을 때 제품 수분 응답이 항상 크게 나타날 것이라고 가정하면 안 된다는 실무 반례다.

**제한**
- 보고서에서 입·출구 복귀공기 센서 쌍을 확인하지 못했다.
- 질량과 건조 조건은 5분 간격으로 측정했으나, 연속 제품 load cell 로그는 아니다.
- 시험은 특정 수종·온도·가마·처리시간 조건이다.
- 공개 CSV 원시 데이터는 찾지 못했다.

**접근·이용 조건**
- 공개 보고서: https://era.dpi.qld.gov.au/id/eprint/3139/1/PN01.1302_Improved_drying_schedules_2005.pdf
- 저작권: Forest and Wood Products Research and Development Corporation, 2005
- 보고서에 명시된 이용조건: 출처를 표시하면 전체 또는 일부 복제할 수 있으나, 판매하거나 상업적 이익을 위해 사용해서는 안 된다. 그 밖의 목적은 저작권자의 사전 서면 허가가 필요하다.

## 5.5 산업 센서·벤더 자료는 보완 자료이지 제품 질량 검증 데이터가 아니다

| 자료 | 확인되는 내용 | 빠진 내용 |
|---|---|---|
| Conair 수지 건조기 | 폐회로, 제품 호퍼 복귀공기, 제습 휠, 재가열 | step/ramp 원시 데이터, 제품 질량 로그 |
| Novatec NovaWheel | 공정공기 노점 센서, 복귀공기 예냉, 제습 휠 운전조건 | 공개된 제품 질량·복귀 습도 동시 로그 |
| ANDRITZ Drying Control | 재순환 팬, 배출 습도 설정값, 배기 팬 제어 | 동적 step/ramp 검증 데이터 |
| Valmet 제지 건조 후드 | 습도·압력·공기 유량 최적화, 센서 재교정 | 제품 질량과 재순환 루프의 통합 원시 로그 |

출처:
- Conair: https://www.conairgroup.com/resources/resource/resin-dryers-what-do-they-do-and-how-do-they-work-the-basics/
- Novatec: https://www.novatec.com/products/novawheel-powerguard-desiccant-wheel-dryer/
- ANDRITZ: https://www.andritz.com/resource/blob/600390/bf516d2b6f946204493abce645c2f3fe/drying-control-brochure-data.pdf
- Valmet: https://www.valmet.com/insights/articles/up-and-running/performance/XTControl/

## 5.6 공개 자료의 종합 판정

| 요구 조건 | 공개 자료에서 확인 | 판정 |
|---|---|---|
| 습도 step | Richter et al. 2024, Innes & Redman 2005의 고습도 처리 | 확인 |
| 습도 ramp | Ramarao & Chatterjee 1997 | 확인 |
| 제품 질량 측정 | 세 자료 모두 제공하나 측정 방식·간격이 다름 | 확인 |
| 제품 구간 공기 입·출구 센서 | Richter et al. 2024 | 확인 |
| 실제 재순환 루프 | 벤더 문서에서 구조 확인 | 확인 |
| step/ramp + 연속 제품 질량 + 실제 return-air 센서 + 재순환 루프의 단일 공개 데이터 | 확인되지 않음 | **not found** |
| 완전한 통합 원시 CSV·라이선스 | 위 자료별로 다름 | **not found** |

**결론:** 공개 자료를 서로 다른 목적에 사용해야 한다. Richter는 step 재료 응답과 입·출구 공기 경계조건, Ramarao는 ramp와 연속 제품 질량, Innes/Redman은 산업 조건에서의 고습도 pulse와 null result, 벤더 문서는 재순환 루프의 실제 구성과 제어를 뒷받침한다. 이 자료들을 하나의 완전한 폐회로 실험 데이터처럼 합쳐서는 안 된다.

---

# 6. (e) phase lag와 질량수지 폐쇄를 이용한 재현 가능한 비교

## 6.1 비교할 두 모델

### M0 — 현재 방식의 기준 모델

현재 엔진의 선언된 경계조건 방식에 대응하는 준정상 모델이다.

- 현재 입력 습도비를 제품 경계조건으로 즉시 전달
- 덕트 운송 지연 없음
- 혼합 체적의 저장량 없음
- 복귀공기 수분 부하가 다음 공급공기 상태에 미치는 동적 피드백 없음
- 제품의 기존 열·수분 모델은 유지

이는 현재 엔진의 경계조건 기능을 보존한 기준선이다.

### M1 — 과도 습도 전파 모델

- 보충공기·복귀공기의 질량유량 가중 혼합
- 유한 혼합 체적의 수증기 저장
- 덕트 운송 지연
- 제품에서 공기로 이동하는 수분 부하
- 복귀공기와 제습기·배기·보충공기의 연결
- 센서 응답 지연
- 제품 수분 상태와 공기 수분수지의 상호작용

M0와 M1은 제품 재료 모델, 초기 제품 상태, 열전달 조건, 공기 질량유량, 제품 형상, 제어 설정값을 동일하게 유지한다. 차이는 공기 측 동적 습도 전파를 포함하는지 여부다.

## 6.2 시험 계측 배치

최소한 다음 위치에 동기화된 센서가 필요하다.

1. 외기·보충공기 입구
2. 혼합기·제습기 뒤, 제품 진입 전 공급공기
3. 제품 구간을 통과한 직후 복귀공기
4. 제습기 출구 또는 응축수 배출부
5. 제품 질량과 제품 온도

각 공기 측 위치에는 온도와 RH 또는 노점, 가능하면 압력과 건공기 질량유량을 기록한다. 제품은 연속 load cell을 우선하고, 불가능하면 시간별 질량과 표준 건조법으로 보정한다.

유량 측정은 BS EN ISO 5167-1:2022의 적용 조건을 확인한다. 이 표준은 만관·단상·아음속 차압식 유량 측정에 대한 것이며 맥동 유량에는 적용되지 않는다.

출처: BSI, BS EN ISO 5167-1:2022.
https://knowledge.bsigroup.com/products/measurement-of-fluid-flow-by-means-of-pressure-differential-devices-inserted-in-circular-cross-section-conduits-running-full-general-principles-and-requirements-1

## 6.3 1단계 — 제품 없는 빈 루프의 공기 지연 식별

제품을 제거하거나 비흡습성 더미를 사용해 공기 측 응답을 먼저 식별한다.

1. 공급 측 습도비를 \(W_L\)에서 \(W_H\)로 step 변화시킨다.
2. 공급·복귀 위치의 온도, RH/노점, 유량을 동기 기록한다.
3. RH를 습도비로 변환한다.
4. 각 센서의 \(T_{63}\)와 설치 후 응답을 별도로 측정한다.
5. 제품 구간 공급센서의 응답시간과 복귀센서의 응답시간을 비교한다.
6. 혼합 체적의 \(\tau_V\), 덕트 지연 \(\tau_d\), 직렬 혼합 체적 수 \(N\)을 추정한다.

이 단계에서 제품 수분 방출이 없으므로 공기 측 지연과 혼합을 분리하기 쉽다. 이 식별 결과를 제품이 들어 있는 시험에 그대로 적용할 수 있는지는 별도 검증한다.

## 6.4 2단계 — 제품이 있는 상태의 step/ramp 식별

제품의 초기 건량, 초기 수분, 형상, 노출 면적, 적재량을 고정한다.

권장 보정 시험은 다음과 같다.

- 일정한 온도·유량·재순환율에서 공급 습도비를 낮은 수준에서 높은 수준으로 step 변화
- 같은 시작·끝 습도비에서 30~120 min 범위의 ramp 중 하나를 선택
- 제품 질량, 제품 온도, 공급·복귀 습도비를 동기 측정
- 초기·최종 제품 수분을 표준 건조법으로 교차 확인

30~120 min은 Ramarao와 Chatterjee(1997)의 종이 시트 ramp 시험에서 보고된 시간 범위다. 다른 제품의 시험 시간을 반드시 그 범위로 제한해야 한다는 뜻은 아니다.

출처: Ramarao & Chatterjee, 1997, pp. 703–749.
https://doi.org/10.15376/frc.1997.2.703

## 6.5 보정에 사용하지 않는 held-out 입력 프로파일

보정에서 사용한 단일 step과 단일 ramp만으로 모델을 평가하면 안 된다. 아래는 재현을 위한 제안 시험 프로파일이다. 수치는 **시험 설계값**이며 보편 산업 운전값이라는 뜻은 아니다.

시험 시작 전 실제 장비의 포화·결로·재료 허용조건을 확인한다.

- 압력: 101.3 kPa로 고정하는 시험 예시
- 제품 구간 온도: 50°C로 고정하는 시험 예시
- 보충공기 습도비 \(W_{makeup}\): 10 g/kg dry air에서 시작
- 높은 습도비 단계: 15 g/kg dry air
- 중간 습도비 단계: 12.5 g/kg dry air
- 재순환 비율: ASHRAE 젤라틴 예제와 같은 72.5%를 재현용 기준점으로 사용
- 공기 유량: 전체 시험에서 일정하게 유지

held-out 프로파일:

| 구간 | 입력 프로파일 | 시간 |
|---|---|---:|
| 1 | 10 → 12.5 g/kg dry air ramp | 30 min |
| 2 | 12.5 g/kg dry air 유지 | 30 min |
| 3 | 12.5 → 15 g/kg dry air step | 즉시 변경 |
| 4 | 15 g/kg dry air 유지 | 45 min |
| 5 | 15 → 10 g/kg dry air ramp | 90 min |
| 6 | 10 g/kg dry air 유지 | 최소 4개 혼합 시간상수 또는 평형 확인까지 |

M1의 혼합 체적·지연·재료 계수는 이 held-out 프로파일을 보기 전에 고정한다. M0와 M1 모두 같은 입력을 받는다. 이 프로파일은 단일 증가 step이나 단일 증가 ramp와 달리 중간 단계, 역방향 ramp, plateau를 포함하므로 입력 이력에 대한 일반화 능력을 평가할 수 있다.

## 6.6 지표 1 — phase lag

step 시험에서는 정규화된 입력 변화의 50% 도달시간을 사용한다.

\[
\tau_{50}=t_{50,out}-t_{50,in}
\]

- \(t_{50,in}\): 입구 센서가 step 변화량의 50%에 도달한 시간
- \(t_{50,out}\): 공급 또는 복귀 측 센서가 대응 변화량의 50%에 도달한 시간
- \(\tau_{50}\): 측정 위치 간 지연, s 또는 min

빈 루프에서는 입구와 공급·복귀 센서의 응답으로 공기 측 지연을 측정한다. 제품이 있는 경우 복귀 습도는 제품에서 증발한 수분의 영향을 받으므로, 단순한 입력·출력 상관만으로 공기 지연을 계산하지 않는다. 제품 수분 방출과 공기 저장량을 M1에서 함께 예측하고 측정 복귀 습도와 비교한다.

주기 성분을 이용하는 경우 교차 스펙트럼으로 위상 지연을 계산할 수 있다.

\[
\tau_\phi(f)=
-\frac{\arg S_{xy}(f)}{2\pi f}
\]

- \(S_{xy}(f)\): 입력 \(x\)와 출력 \(y\)의 교차 스펙트럼
- \(f\): 주파수, Hz
- \(\arg S_{xy}\): 위상차, rad

이때 입력은 \(W_{in}\), 출력은 제품 진입부의 \(W_s\)를 우선 사용해 공기 측 전달 지연을 본다. 제품이 있는 상태에서 복귀공기 \(W_r\)를 분석할 때는 제품 수분 방출 항을 같이 고려한다.

**합격 기준:** phase lag 오차의 보편적인 산업 표준 허용값은 찾지 못했다. 따라서 센서 응답·시간 동기화·샘플링의 확장불확도를 계산하고, 사전에 정한 측정 불확도 범위 안에서 모델이 지연을 재현하는지 판단한다.

## 6.7 지표 2 — 제품-공기 질량수지 폐쇄

제품 구간에서 공기로 이동한 수분을 공기 측에서 계산한다.

\[
M_{evap,air}
=
\int_{t_0}^{t_1}
\left[
\dot m_{da,r}W_r-\dot m_{da,s}W_s
\right]dt
+
\Delta M_{v,cv}
+
M_{cond}
\]

- \(\dot m_{da,r},\dot m_{da,s}\): 복귀·공급 건공기 질량유량, kg/s
- \(W_r,W_s\): 복귀·공급 습도비, kg/kg dry air
- \(\Delta M_{v,cv}\): 제품 구간 공기 내부 수증기 저장량 변화, kg
- \(M_{cond}\): 제품 구간에서 생긴 응축수, kg

제품 질량에서 계산한 증발 수분은

\[
M_{evap,prod}
=
m_d\left[X_{db}(t_0)-X_{db}(t_1)\right]
\]

이다.

상대 질량수지 잔차는

\[
\epsilon_{MB}
=
\frac{M_{evap,prod}-M_{evap,air}}
{M_{evap,prod}}
\]

로 정의한다.

부호를 유지해 잔차의 방향도 기록한다. 양의 잔차가 반복되면 제품에서 줄어든 수분보다 공기 측에서 회수한 수분이 적다는 뜻이며, 누기·센서 위치·수분 저장·응축·배기·유량 오차를 점검해야 한다.

Kemp(2007)는 산업 실무 예에서 약 5% 이내의 수분수지 일치를 교차 확인 기준으로 설명한다. **제안:** 계측 불확도 예산이 5% 이하일 때만 5%를 초기 목표로 사용한다. 측정 불확도가 더 크면 해당 불확도 범위와 수분수지 잔차를 함께 보고한다. 5%는 보편 표준 허용오차가 아니다.

출처: Kemp, 2007, *Measurement and Control*, 40(9), pp. 268–271.
https://doi.org/10.1177/002029400704000901

## 6.8 M0와 M1의 비교표

| 평가 | M0: 준정상 경계조건 | M1: 동적 습도 전파 |
|---|---|---|
| 입구 습도 변화 | 즉시 전달 | 혼합·운송 지연 반영 |
| 공기 저장량 | 없음 | 혼합 체적별 저장 |
| 복귀 수분 부하 | 다음 공급에 동적 반영 안 함 | 복귀·보충 혼합에 반영 |
| 제품 질량 예측 | 동일한 제품 모델 사용 | 동일한 제품 모델 사용 |
| phase lag | 구조적으로 0 또는 즉시 반응 | 측정 가능한 지연·감쇠 예측 |
| 질량수지 | 공기 측 저장량을 생략 | 공기 저장량·배기·응축 포함 |
| held-out 평가 | 비교 기준 | 미사용 프로파일로 평가 |

## 6.9 제안 방법을 무효화하는 결과

다음 중 하나가 발생하면 M1의 현재 구조나 파라미터화가 충분하다는 주장을 기각하거나 보류해야 한다.

1. **held-out 프로파일에서 phase lag를 재현하지 못한다.** 보정 step에서는 맞지만 역방향 ramp·다단계 프로파일에서 공급 또는 복귀 습도의 지연·감쇠가 측정값과 다르면 단일 혼합 체적·단순 지연 구조가 부족한 것이다.
2. **M1이 M0보다 나아지지 않는다.** held-out의 phase lag, 복귀 습도, 제품 잔류 수분 예측에서 개선이 없거나 불확도 범위 내에서 차이가 없으면 동적 모델의 추가 복잡성을 정당화하기 어렵다.
3. **질량수지 잔차가 계측 불확도를 지속적으로 벗어난다.** 제품 질량 감소와 공기 측 수분 증가가 일치하지 않으면 누기, 응축, 제습기 제거, 벽면 흡착, 공기 저장량, 유량 또는 센서 위치의 누락을 의심해야 한다.
4. **센서 지연이 루프 지연과 구별되지 않는다.** 센서 \(T_{63}\)와 샘플링 간격이 전체 지연과 비슷하거나 더 크면 현재 계측으로 지연 파라미터를 식별할 수 없다.
5. **같은 유량·온도 조건에서도 프로파일마다 식별된 혼합 시간상수가 크게 달라진다.** 이 경우 비선형 유동, 밸브 상태, 유량 분배, 흡착·응축 또는 공간적 혼합 차이를 단순 CSTR로 설명할 수 없는 것이다.
6. **제품의 질량 감소가 복귀공기 수분 증가와 반복적으로 대응하지 않는다.** 제품에서 수분이 다른 경로로 이동하거나, 제품 질량 측정이 물 이외의 휘발분·재료 손실을 포함하는지 확인해야 한다.

**판정 원칙:** M1이 하나의 step에 잘 맞는다는 사실만으로 검증 완료라고 하지 않는다. 보정에 사용하지 않은 프로파일에서 phase lag와 수분수지를 동시에 통과해야 한다.

---

# 7. 이번 공통 물리 엔진에 대한 적용 권고

## 7.1 먼저 추가할 모델

1. **습도 상태량 표준화:** 공기 연결 포트에서 RH만 주고받지 말고 \(T,P,W\)를 유지한다. RH·노점은 측정 변환값 또는 사용자 표시값으로 둔다.
2. **혼합 체적:** 공급 플리넘·제품 챔버·복귀 플리넘·제습기 앞뒤를 각각 독립된 상태 체적으로 구성한다.
3. **운송 지연:** 덕트 길이·유량·단면으로 초기 지연을 계산하고, step 시험으로 보정한다.
4. **제품 수분 부하:** 제품 모델이 계산한 증발 질량유량을 공기 측에 전달하고, 공기 측에서 계산한 수분 유입량을 다시 제품 질량수지와 비교한다.
5. **재순환·보충·배기:** 내부 재순환과 외부 유입·유출을 명시적으로 분리한다.
6. **제습기 상태:** 흡착·재생 또는 응축 제거량을 독립 상태로 둔다. 처음부터 복잡한 제습기 물리모델을 구현할 필요는 없으며, 검증된 제조사 모델 또는 측정된 제거량 경계조건으로 시작할 수 있다.
7. **센서 동역학:** \(T_{63}\)와 실제 샘플링을 별도 상태로 관리한다.
8. **저장·복원:** 혼합 체적 수증기 재고, 지연 버퍼, 제품 수분 이력, 제습기 부하, 센서 필터 상태를 모두 저장한다.

## 7.2 단계별 검증 순서

| 단계 | 시험 | 목적 | 종료 조건 |
|---|---|---|---|
| V1 | 빈 루프 step | 혼합 체적·덕트 지연·센서 지연 | phase lag 식별 |
| V2 | 제품 ramp | 재료의 수분 응답과 공기 수분 부하 | 제품 질량·복귀 습도 동시 예측 |
| V3 | held-out 다단계 입력 | 과적합·이력 의존성 검사 | phase lag와 질량수지 모두 통과 |
| V4 | 재순환율 변화 | 보충·복귀 혼합 효과 | 다른 재순환 비율에서 재검증 |
| V5 | 온도·유량 변화 | 물성·밀도·전달계수 변화 | 별도 조건의 예측 검증 |

## 7.3 지금은 보류할 주장

- 모든 다공성 재료에 하나의 표면 질량전달계수를 적용할 수 있다는 주장: **not found**
- 제품 형상과 유량이 바뀌어도 하나의 혼합 시간상수로 설명할 수 있다는 주장: **not found**
- 산업 표준이 재순환 건조기의 transient inlet humidity 전파 모델 차수나 허용 phase lag를 지정한다는 주장: **not found**
- 공개 데이터만으로 제품 질량·복귀공기·재순환 루프를 모두 독립 검증했다는 주장: **not found**
- 5% 수분수지 폐쇄를 모든 재료·설비의 공식 합격 기준으로 사용할 수 있다는 주장: **not found**

## 7.4 최종 권고

현재 공통 엔진은 재순환 가열·건조 루프와 다공성 제품 모델을 이미 연결하고 있지만, 시간변화 공급 습도와 독립 실험 정확도는 아직 검증되지 않았다. 따라서 우선순위는 고차원 CFD나 임의의 복잡한 재료 물성으로 확장하는 것이 아니다.

**우선순위는 공기 측 수분 재고와 시간 지연을 보존하는 최소 동적 모델, 복귀 습도 센서, 제품 질량 측정, 질량수지 폐쇄 시험이다.**

이 구조가 독립된 step/ramp 시험과 held-out 입력을 통과한 다음에야 임의의 3-D 배관, 가변 유체 물성, 비균일 표면 반응 등 더 복잡한 기능을 확장하는 것이 타당하다.

---

# 8. 이번 관점이 우리 사례에 바꾸는 것

| 권고 | 우리 사례에 대한 변경 | 근거 |
|---|---|---|
| RH 대신 \(W\)를 기본 상태량으로 사용 | 모든 공기 연결 포트에 \(T,P,W\)를 유지 | ASHRAE 2023 Ch.31: https://handbook.ashrae.org/Handbooks/A23/SI/A23_Ch31/a23_ch31_si.aspx |
| 재순환 혼합을 명시 | 복귀·보충 유량 가중 혼합 노드 추가 | ASHRAE 2023 Ch.31; Conair: https://www.conairgroup.com/resources/resource/resin-dryers-what-do-they-do-and-how-do-they-work-the-basics/ |
| 혼합 체적과 덕트 지연 분리 | 공기 상태 저장량과 transport-delay buffer 추가 | ASHRAE의 재순환 습도수지; 제안된 보존법칙 모델 |
| 복귀공기 수분 부하 연결 | 제품의 증발량을 복귀공기 \(W_r\)에 전달 | ASHRAE 2023 Ch.31; Kemp 2007 |
| 제품 질량으로 교차 검증 | 공기 측 수분 증가와 제품 질량 감소를 비교 | Richter et al. 2024; Innes & Redman 2005 |
| step과 ramp를 따로 시험 | 빈 루프 step, 제품 ramp, held-out 다단계 프로파일 | Richter et al. 2024; Ramarao & Chatterjee 1997 |
| 5%는 잠정 교차 확인값으로만 사용 | 측정 불확도와 함께 수분수지 잔차 보고 | Kemp 2007 |
| 상태 복원에 지연 이력 포함 | 지연 버퍼·공기 수증기 재고·제품 이력 저장 | 동적 수지식과 엔진의 exact restore 요구 |
| 실제 운전 계측을 모델에 반영 | 공급·복귀 습도, 온도, 유량, 센서 응답을 별도 입력 | Vaisala HMP7; Novatec; Valmet |

---

# 9. 참고문헌·표준·벤더 원문 URL

## 산업 핸드북·실무 논문

1. ASHRAE. 2023. *ASHRAE Handbook—HVAC Applications*. Chapter 31, “Industrial Drying Systems”. https://handbook.ashrae.org/Handbooks/A23/SI/A23_Ch31/a23_ch31_si.aspx
2. Kemp, Ian C. 2007. “Humidity Effects in Solids Drying Processes”. *Measurement and Control*, 40(9), 268–271. https://doi.org/10.1177/002029400704000901

## 표준·표준 카탈로그

3. BSI. BS EN ISO 5167-1:2022. *Measurement of fluid flow by means of pressure differential devices inserted in circular cross-section conduits running full — General principles and requirements*. https://knowledge.bsigroup.com/products/measurement-of-fluid-flow-by-means-of-pressure-differential-devices-inserted-in-circular-cross-section-conduits-running-full-general-principles-and-requirements-1
4. BSI. BS EN ISO 12570:2000+A2:2018. *Hygrothermal performance of building materials and products — Determination of moisture content by drying at elevated temperature*. https://knowledge.bsigroup.com/products/hygrothermal-performance-of-building-materials-and-products-determination-of-moisture-content-by-drying-at-elevated-temperature
5. BSI. BS EN ISO 12571:2021. *Hygrothermal performance of building materials and products — Determination of hygroscopic sorption properties*. https://knowledge.bsigroup.com/products/hygrothermal-performance-of-building-materials-and-products-determination-of-hygroscopic-sorption-properties-1
6. BSI. BS EN ISO 12572:2016+A1:2024. *Hygrothermal performance of building materials and products — Determination of water vapour transmission properties — Cup method*. https://knowledge.bsigroup.com/products/hygrothermal-performance-of-building-materials-and-products-determination-of-water-vapour-transmission-properties-cup-method-2
7. BSI. BS EN 60068-3-11:2007. *Environmental testing — Calculation of uncertainty of conditions in climatic test chambers*. https://landingpage.bsigroup.com/LandingPage/Undated?UPI=000000000030110126
8. BSI. BS 1339-1:2002. *Humidity — Terms, definitions and formulae*. Withdrawn 2024-03-05. https://knowledge.bsigroup.com/products/humidity-terms-definitions-and-formulae

## 공개 실험·산업 보고서

9. Richter, Jan; Staněk, Kamil; Kopecký, Pavel. 2024. “Data from the experiment of dynamic moisture transport in spruce wood under cyclic step-changes in relative humidity 72–95 %”. *Data in Brief*, 55, 110729. https://doi.org/10.1016/j.dib.2024.110729
10. Richter et al. Mendeley Data, DOI 10.17632/dbfdm6sy6x.1. https://data.mendeley.com/datasets/dbfdm6sy6x/1
11. Ramarao, B.V.; Chatterjee, S.G. 1997. “Moisture Sorption by Paper Materials under Varying Humidity Conditions”. *The Fundamentals of Papermaking Materials*, 11th Fundamental Research Symposium, Cambridge, pp. 703–749. https://doi.org/10.15376/frc.1997.2.703
12. Ramarao & Chatterjee 공개 PDF. https://bioresources.cnr.ncsu.edu/wp-content/uploads/2020/03/1997.2.703.pdf
13. Innes, T.; Redman, A. 2005. *Improvement of Hardwood Drying Schedules*. Forest and Wood Products Research and Development Corporation, Project PN01.1302. https://era.dpi.qld.gov.au/id/eprint/3139/1/PN01.1302_Improved_drying_schedules_2005.pdf

## 벤더 문서·제품 자료

14. Conair. “Resin Dryers: What do they do, and how do they work? The basics?” https://www.conairgroup.com/resources/resource/resin-dryers-what-do-they-do-and-how-do-they-work-the-basics/
15. Novatec. “NovaWheel PowerGuard Desiccant Wheel Dryer”. https://www.novatec.com/products/novawheel-powerguard-desiccant-wheel-dryer/
16. ANDRITZ. *Drying Control*, Feed & Biofuel brochure. https://www.andritz.com/resource/blob/600390/bf516d2b6f946204493abce645c2f3fe/drying-control-brochure-data.pdf
17. Valmet. “Optimizing dryer hood ventilation”. https://www.valmet.com/insights/articles/up-and-running/performance/XTControl/
18. Vaisala. *HMP Series with MMP8 and TMP1 User Guide*, HMP7 specifications. https://docs.vaisala.com/r/M212022EN-M/en-US/GUID-39149B80-C4B3-4179-A200-6F86CD12FCEC

---

## 최종 결론

현장 실무와 산업 핸드북은 재순환율, 보충·배기공기, 공급·복귀 습도비, 제품 수분 제거량을 하나의 물질수지로 연결한다. 따라서 시간변화 입구 습도는 독립된 시나리오 값으로만 취급하지 말고, 혼합 체적·운송 지연·제품 증발·복귀공기 부하를 거쳐 제품 경계조건으로 전달해야 한다.

다만 공개된 실험자료는 step, ramp, 제품 질량, 공기 입·출구 계측을 부분적으로만 함께 제공한다. **실제 재순환 루프에서 step/ramp 입구 습도, 연속 제품 질량, 복귀공기 센서를 동시에 기록한 완전한 공개 검증 세트는 not found.**

따라서 이 기능의 구현은 산업적으로 타당하지만, 독립 실험 정확도가 확인되기 전에는 검증 완료로 표시하지 않는다. 우선 빈 루프의 step으로 공기 지연을 식별하고, 제품이 있는 ramp 시험으로 수분 부하를 검증한 다음, 보정에 사용하지 않은 다단계 입력에서 phase lag와 질량수지 폐쇄를 동시에 확인한다.
