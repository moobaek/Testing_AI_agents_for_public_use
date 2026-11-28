---
id: C102-webgpt-adjacent
question_id: C102
domain: environment-energy
source: webgpt-adjacent
title: 순환 냉각기의 부분 부하 성능과 전력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CHILLER 행의 공정 모델·실측 연결 한계
---
# C102 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C102 심화 연구 보고서 — 공정 냉각 수요에 대한 냉동기 전력 모델: 이웃 분야 · 2021–2026년 동향

조사일: 2026-11-29. Deep Research 미사용. 일반 웹 검색, 출판사 원문/초록, 기관 데이터 카탈로그, 저자 공개본을 조사했다.

## 0. 요약: 기존 기본 모델을 버리는 것이 아니라 적용 영역과 제어 계층을 확장한다

기존 일반 조사본을 GitHub에서 읽고 목차 및 사용 URL을 대조했다. 기존 보고서는 EnergyPlus ElectricEIR, ReformulatedEIR, AHRI/ASHRAE 시험, Modelica Buildings 계수, NIST IBAL, R410A 냉동기 시험, TECNALIA 데이터와 시간 순서 홀드아웃을 다룬다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C102/webgpt.md

이번 조사의 추가 결론은 **EIR을 넓은 계측 범위에서의 기준 모델로 유지하고, 데이터가 적을 때 비교할 3계수 Gordon–Ng 열역학 회색상자, 기동/보호 상태기계, 중앙 시설의 냉열 버퍼 및 다기기 부하 배분, 독립 불확실성 검증을 별도 모듈로 도입하자**는 것이다. 회색상자 모델을 무조건 채택하거나 특정 절감률을 공장에 이식하는 것은 권하지 않는다. 이 결론은 2025년 냉동기 M&V 모델 비교, 2021–2022년 지역냉방 운전 최적화 및 2026년 물리 구조화 모델의 결과를 종합한 설계 제안이다. https://doi.org/10.1016/j.apenergy.2024.124805 ; https://doi.org/10.1016/j.apenergy.2021.117389 ; https://watttime.org/wp-content/uploads/2023/11/2022-AppliedEnergy-vol321-Site-Demo-MPC-Chiller_Plant.pdf ; https://doi.org/10.1038/s41598-026-69395-5

| 기존 모델을 유지할 부분 | 이웃 분야에서 추가할 부분 | 우선순위(제안) |
|---|---|---|
| 정격·가용능력·부분부하의 분리 | 계측 희소 시 물리적 제약을 가진 회귀 모델과 경쟁 | P0 |
| 냉동기별 전력과 실제 공급 | 공정 수요와 시설 증발기 부하 사이의 저장·수송·혼합 | P0 |
| 저부하 평균 운전률 | 기동 이벤트, 최소 운전/정지시간, 보호 상태 및 적분 에너지 | P0 |
| 독립 시험 | 부하 기반 HIL, 고 lift/저 PLR 통째 보류, 장치 간 전이 시험 | P0 |
| 시설 전력 합산 | 전력계통 unit commitment와 유사한 복수기기 조합·부하 배분 | P1 |
| 오차 검증 | 계측 불확도, 조건부/전 과정 예측 구별, 예측구간과 범위 이탈 | P1 |
| 회귀 성능곡선 | 물리 구조화 ML 잔차 모델, MPC/RL은 제어의 별도 비교 대상 | P2 |

근거 등급: [확립] 보존법칙, 표준의 명시적 정의 및 정해진 수학 조건에서의 정리; [관행] 분야에서 사용되는 모델·시험·운영 방법; [조건부] 특정 장치/현장/자료에서 저자가 보고한 결과, 다른 시설로 일반화하지 않음; [제안] 본 제조 시뮬레이터의 설계 또는 사전 시험 계약; [not found] 이번 조사에서 원문 또는 필요한 공개 데이터를 찾지 못함.

가정: 수냉식 전동 증기압축 냉동기를 기본 대상으로 두되, 데이터센터 액체냉각, 주거용 공기열원 냉난방기, 지열 히트펌프, 병원·대학 지역냉방을 유사 구조의 이웃 분야로만 사용한다. 냉매, 압축기 구조, 유체 농도, 실제 도구별 냉각 계약 및 허용 온도·유량·압력·보호조건은 대상 장치에서 따로 식별한다. 30초 틱은 시험 예시이며 공장 엔진의 실제 고정 간격이라고 단정하지 않는다. 공장 실제 냉동기 실측, 에너지 비용 및 품질 임계값: not found.

## 1. 2021–2026년 연구의 지형: 무엇을 전이할 것인가

| 분야 / 연구(저자·연도·발표처) | 확인한 결과 또는 방법 | 제조 시뮬레이터로 전이할 것 | 전이하지 않을 것 / 근거 URL |
|---|---|---|---|
| 냉동기 M&V: Ssembatya, Baltazar, Claridge (2025), Applied Energy 378, 124805 | 전 부하 범위 계측이 있으면 biquadratic 및 가변 엔트로피 Gordon–Ng의 CV가 약 5%; 제한된 계측 기간에는 fundamental 및 Foliaco형 GN이 비교상 우세 | 동일 장치 데이터 가용성에 따라 후보 모델을 선택 | 약 5%를 팹 합격선으로 삼지 않음. https://doi.org/10.1016/j.apenergy.2024.124805 |
| 주거용 냉방: Cheng, Braun, Horton (2021), International Journal of Refrigeration 132, 133–144 | 내장 제어를 둔 부하 기반 시험, 39개 준정상점 중 최적 선정한 12점으로 학습한 모델의 오차가 시험영역에서 ±10% 이내라고 보고 | 시험점 선정·내장 제어를 포함한 식별 | 12점이면 모든 냉동기에서 충분하다는 해석 금지. https://doi.org/10.1016/j.ijrefrig.2021.09.001 |
| 동적 부하 배분: Arahal, Satué, Ortega (2021), Energy and Buildings 253, 111527 | 기동/정지 과도 및 유량·설정값을 고려한 다기기 최적화 | 기기별 상태, 유량·온도 및 전력의 시간 결합 | 논문의 병원 수요 시나리오와 공랭기 계수 직접 이식 금지. https://personal.us.es/mortega/OCOLA/pdf/OptimalChillerLoading_EnergyBuildings.pdf |
| 지역냉방: Campos, Liu, Schmidt, Yonkoski, Colvin, Trombly, El-Farra, Palazoglu (2021), Applied Energy 300, 117389 | UC Davis 중앙시설의 MILP 배분 및 축열, 환수온도 고려; 비교 정책 대비 최대 32% 비용 감소를 보고 | 저장과 운영 복잡성을 포함한 제어 | 비용 감소와 kWh 감소를 동일시하지 않음. https://doi.org/10.1016/j.apenergy.2021.117389 |
| 지역냉방 현장 MPC: Kim, Wang, Brugger, Blum, Wetter, Hong, Piette (2022), Applied Energy 321, 119343 | UC Merced 현장 적용 및 과거 비교기간; 초과 PV 전력 약 25%, 배출량 약 10%, 피크 약 10% 감소 보고 | 동일 냉열 서비스 및 저장량 조건을 맞춘 정책 평가 | 무작위 대조시험이나 냉동기 고유 COP 향상으로 해석하지 않음. https://watttime.org/wp-content/uploads/2023/11/2022-AppliedEnergy-vol321-Site-Demo-MPC-Chiller_Plant.pdf |
| 저부하 열펌프: Xu, Li, Xu, Shao, Wang, Gou, Zhao, Li (2022), International Journal of Refrigeration 133, 99–110 | 3종 저외기온 공기열원 열펌프 간헐 운전 시험에서 기동·대기 손실을 분리 | 시동 횟수 및 비가동 시간 의존 손실 | 난방 제상·기동 손실의 숫자를 냉동기에 복사하지 않음. https://doi.org/10.1016/j.ijrefrig.2021.10.002 |
| 제어 ML: Guo, Chaudhari, Coffman, Barooah (2023), ASME Journal of Engineering for Sustainable Buildings and Cities | 동일 정보와 목적에 맞춘 RL/MPC 시뮬레이션 비교 | 통제된 비교 실험 및 저렴한 제어기 후보 | 약 17% 절감은 해당 시뮬레이션, 실측 아님. https://doi.org/10.1115/1.4064023 ; https://arxiv.org/abs/2310.03814 |
| 계측 데이터: Winkler, Ramaraj (2023), NREL/TP-5500-84745 | 주택 가변용량 히트펌프의 운전 모드별 현장 측정 | 운전 상태 라벨, 장치별·시간별 분리 | 공기 유량 추정과 주택 제어·제상은 수냉식 팹과 다름. https://www.nrel.gov/docs/fy23osti/84745.pdf |
| 불확실성 통계: Gibbs, Candès (2024), JMLR 25(162), 1–36 | 온라인 분포 변화에 대응하는 conformal 추론 | 잔차 예측구간 보정과 온라인 감시 | 매 틱 안전 보장이나 인과 효과 추정은 아님. https://jmlr.org/papers/v25/22-1218.html |
| 의료시설: Yuan, Weng, Liu, Wang, Chen (2025), Case Studies in Thermal Engineering 76, 107368 | Gordon–Ng + 냉각탑 ε-NTU, 습구온도에 따른 가용능력 및 기기 조합 | 냉각탑·환경과 냉동기 상호작용 | 해당 병원 회귀계수/유량 근사를 팹에 적용하지 않음. https://doi.org/10.1016/j.csite.2025.107368 |
| 물리 기반 ML: Zhu et al. (2025), Energies 18(23), 6363 | 실운전 데이터 및 열수지 제약을 활용한 희소 입력·외삽 시험 | 독립 관측량을 예측하는 회색상자/잔차 비교 | 공개 원시 데이터는 요청 방식; 무제한 외삽 보증 아님. https://doi.org/10.3390/en18236363 |
| HPC: Gheni, Kerskes, Stergiaropoulos (2026), Applied Energy 403, 127061 | 직접 액체냉각 시설에서 공급온도 조정과 IT·공랭·액랭의 연계 분석 | 국소 서비스와 시설 전력의 결합 | 외부 지역냉방 전력은 추정값, 직접 계측 아님. https://doi.org/10.1016/j.apenergy.2025.127061 |
| 하이브리드 모델: Tian, Liu, Ma, Zhang et al. (2026), Scientific Reports, 2026-09-16 공개 accepted article | 준정상 대리모델과 별도 보호 이벤트 처리, 독립 날짜 및 conformal 검증 | 동작 영역별 모델, 보호 상태, 불확실성 | 논문 수치를 팹에 대한 독립 검증이라고 주장하지 않음. https://doi.org/10.1038/s41598-026-69395-5 |

위의 결과들은 각 연구가 보고한 것([조건부])이다. 특히 2026년 논문은 공개된 초록/본문 검색 내용에 근거하며 이번 조사에서 일부 출판사 상세 페이지의 열람이 차단되었다. 독립 재현 결과가 아니다.

## 2. (a) 공정 경계와 계측: 데이터센터와 지역냉방의 공통 교훈

### 2.1 수요, 전달 서비스, 설비 냉각량의 세 경계

[확립] 단상 유체의 준정상 열량은 엔탈피 유량 차이다. [제안] 공정 도구 i와 시설 증발기의 관측량을 별도 포트로 만든다.

$$
Q_{del,i}=\dot m_i(h_{r,i}-h_{s,i})
\simeq \rho_i\dot V_i c_{p,i}(T_{r,i}-T_{s,i}),
\qquad
Q_e=\dot m_e(h_{ei}-h_{eo}).
$$

Q는 양수의 열 제거율 [kW_th], m_dot은 질량유량 [kg/s], V_dot은 체적유량 [m³/s], h는 비엔탈피 [kJ/kg], ρ는 밀도 [kg/m³], c_p는 비열 [kJ/(kg·K)], s/r은 공급/환수, ei/eo는 증발기 입구/출구이다. 열을 전달하는 유량 및 공급온도 계약이 있는 도구는 열 제거율만 충족해도 안전하다고 볼 수 없다. 시설 내 손실·버퍼 변화도 열수지에 포함한다. 냉각수 세부 루프의 실제 측정 예는 Frontier HPC 데이터 논문이다. https://doi.org/10.1038/s41597-024-03913-w

공정 내부 상태가 있는 경우의 이산시간 축약식(제안):

$$
C_i(T_{i,k+1}-T_{i,k})=\Delta t_k
(Q_{gen,i,k}-Q_{del,i,k}+Q_{amb,i,k}),\qquad
Q_{del,i,k}\le Q_{req,i,k}\quad\text{(요청 상한 제어를 가정하는 경우)}.
$$

C_i [kJ/K]는 공정/국소 유체 유효 열용량, T_i [°C]는 공정의 열 상태, Q_gen [kW_th]는 공정 발열, Q_amb [kW_th]는 환경 순유입, Δt [s]. Q_req는 요청 냉각량 [kW_th]이다. 과냉각이 가능한 제어기라면 위 상한을 제거하고 별도의 과냉각량을 기록한다. 구체적인 반도체 공정 C_i, Q_gen, 온도에 따른 품질함수는 not found. 이 모델 형태는 원리적 제안이고, HPC나 건물의 유효 열용량 숫자를 공정에 대입하지 않는다.

### 2.2 시설 분배망을 독립 검증한 공개 사례

Frontier 슈퍼컴퓨터 실측 데이터(2024년 Scientific Data, DOI 10.1038/s41597-024-03913-w; 데이터 Grant et al., 2024, Figshare)는 2023-01-01부터 2023-12-31까지 10분 간격의 세 개 냉각 서브루프 유량·공급/환수온도, 계산된 폐열, 컴퓨팅 전력 및 시설 보조전력 자료를 제공한다고 명시한다. XLSX의 Readme와 Frontier2023 시트가 각각 채널 설명과 측정 기록이다. https://doi.org/10.1038/s41597-024-03913-w ; https://doi.org/10.6084/m9.figshare.24391240.v4

전이할 것은 분배 지점마다 냉열 계측값과 시설 부하를 연결하는 방법이다. 컴퓨팅 전력이나 시설 보조전력에 포함된 기기별 경계를 확인하지 않고 냉동기 입력전력으로 사용하면 안 된다. 직접 냉동기 Q_e/P_ch 맵과 냉매 포화온도·개별 계측기의 확대불확도는 해당 자료에서 이번 조사로 확인하지 못했다(not found). Figshare XLSX의 실제 셀은 열람하지 못했다.

2026년 Gheni 등의 직접액체냉각 HPC 연구는 2021-12-31~2023-09-30의 5분 간격 BMS 기록 184,008점을 보고했다. 공급수 설정값을 17°C, 20°C, 이후 14–25°C 범위의 외기 습구온도+6.5 K 제어로 바꾼 운영 이력을 조사했지만, 외부 지역냉방 냉동기의 전력계가 없어 그 부분은 EER=4로 추정했다. https://doi.org/10.1016/j.apenergy.2025.127061

따라서 시설 전체 절감 계산에서 실측 부분과 추정 부분을 구분할 수 있어야 한다. 17–25°C 범위는 데이터센터 냉각계 사례이지 공정 냉수의 허용온도 범위가 아니다. 팹의 허용 공급온도 및 그에 따른 수율 영향은 not found.

### 2.3 포트별 최소 계측 계약

| 포트/구분 | 기록 변수·단위·분모 | 자료 품질 플래그 |
|---|---|---|
| 도구별 냉각 포트 | Q_req 및 Q_del [kW_th], 공급/환수 T [°C], 질량유량 [kg/s] 또는 체적유량 [m³/s], 밸브·공정 상태 | measured / estimated / requested |
| 시설 증발기 | T_ei, T_eo, T_set [°C], V_dot [m³/s], 냉각량 Q_e [kW_th] | 유체 물성, 유량계 위치, 측정 지연 |
| 응축기 | T_ci, T_co [°C], V_dot_c [m³/s], 냉매 흡입·토출 압력(가능한 경우) [Pa absolute] | 물측 열량·압력 기반 lift 분리 |
| 본체 전력 경계 | P_ch [kW_e], 누적계량 E_ch [kWh_e], run/enable/보호 상태, 압축기 속도 | 압축기만/인버터 포함/보조기 포함 구분 |
| 시설 전력 경계 | 펌프·냉각탑·열교환기 보조장치 전력 [kW_e] | 외부 냉열 구매·전력 직접계량 구분 |
| 버퍼·분배 | 저장 냉열 S [kWh_th], 혼합 헤더 온도, 유량, 열누설 | 초기/최종 상태, 센서 데이터 지연 |

표는 구현 제안이다. 실측 다중 센서 구성의 추가 사례는 Zhu et al.의 2025년 논문 §4.1, https://doi.org/10.3390/en18236363 및 Frontier 공개자료 https://doi.org/10.6084/m9.figshare.24391240.v4 이다.

lift의 단위를 엄격히 고정한다. L_water=T_ci−T_eo [K] 또는 T_co−T_eo [K] 중 어느 것을 썼는지 기록한다. 냉매 lift는 L_sat=T_sat,cond−T_sat,evap [K], 냉매 물성 및 측정된 압력에 기반한다. 두 개를 동일 값으로 간주하지 않는다. PLR=p=Q_e/Q_av [1]와 고정 설계 용량 분모 p_design=Q_e/Q_design [1]도 별개이다. ASHRAE Handbook Fundamentals 2025, Ch.19의 냉동기 경험식과 GN 설명: https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch19/F25_Ch19_si.aspx . 기존 기준 모델의 가용능력 정의는 https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html 참조.

## 3. (b) 축약 모델 후보: 보존식 위의 회색상자와 제어기 분리

### 3.1 데이터가 충분할 때 EIR, 부족할 때 GN 경쟁 후보

Ssembatya et al. (2025, Applied Energy)의 제한 계측 대 전 범위 계측 비교가 이 보고서의 핵심 추가 근거다. 고온다습 지역의 VSD 원심 냉동기를 대상으로 계절을 포함한 짧은 계측 자료와 연간 범위 자료에서 모델의 우열이 달라졌다. 제한 자료에 대한 fundamental GN/Foliaco형의 상대 우세는 데이터 획득비가 큰 공장에 특히 유용한 가설이다. 논문에서 제안한 shoulder month(4·5·10월) 예는 해당 기후에서 넓은 운전영역을 확보하기 위한 조건이지 팹의 필수 계측 달이 아니다. https://doi.org/10.1016/j.apenergy.2024.124805

[제안] 기본 EIR 모델의 공통 API를 유지하고, 다음 3계수 열역학형을 교체 가능한 전력 계산기로 추가한다. 2025 ASHRAE Handbook Fundamentals Ch.19의 GN 설명은 내부 엔트로피 발생, 등가 누설열, 열교환기 열저항이라는 물리적 해석과 절대온도 사용을 명시한다. https://handbook.ashrae.org/Handbooks/F25/IP/F25_Ch19/F25_Ch19_ip.aspx

2020년 Foliaco, Bula, Coombes, Energies 13(9), 2135는 범위 밖의 선행 연구이지만 2025년 M&V 비교의 Foliaco형을 이해하는 데 직접 필요하므로 추가했다. 이 연구의 Eq.22–25를 P에 대해 정리하면(원 논문은 냉동기 압축기 전력 경계):

$$
P=\frac{Q L/T_e+S_gT_c+Q_\ell L/T_e+R Q^2/T_e}{1-RQ/T_e},
\qquad L=T_c-T_e.
$$

여기서 T_e는 증발기 냉수 출구 절대온도 [K], T_c는 응축기 냉각수 입구 절대온도 [K], Q는 실제 증발기 제거열 [kW_th], P는 압축기 전력 [kW_e], S_g는 모델상의 엔트로피 생성률 계수 [kW/K], Q_l은 등가 열누설 항 [kW], R은 열교환기 등가 열저항 [K/kW]. L [K]. 출처: https://doi.org/10.3390/en13092135 ; 공개 원문 Eq.22–25 https://psecommunity.org/wp-content/plugins/wpor/includes/file/2303/LAPSE-2023.22922-1v1.pdf

검산: 분자 모든 항 kW, 분모 무차원. 이 형태는 증발기 입구온도를 쓰는 original GN, COP를 응답으로 쓰는 다른 형태와 계수를 혼합하면 안 된다. Q_l은 등가 항이지 특정 부품에서 직접 독립 측정한 열누설을 뜻하지 않을 수 있다. 회귀에 절편을 넣는 변형은 전력 예측에 유리하더라도 물리 파라미터를 식별했다고 주장할 수 없다는 해당 논문의 논의를 유의한다.

[제안] 정상 운전 모드에서만 이 식을 적용한다. 분모 1−RQ/T_e가 충분히 양수이고, P≥0, 물성 및 측정영역 조건이 모두 충족해야 한다. Q=0일 때 수식이 P>0을 줄 수 있으므로 OFF/LOCKOUT 판단을 수식 밖에서 수행한다. 이 대리식만으로 최대 냉각능력 Q_av가 자동으로 결정되지 않는다. Q_av는 EIR 또는 독립 능력 맵을 공유하고, 속도·유량·압력에 따른 보호조건을 확인한다. 온도는 K로 변환하고 EIR의 °C 기반 곡선과 섞지 않는다.

가역 냉동기 한계의 검산식(확립):

$$
COP_{Carnot,c}=\frac{T_{evap,sat}}{T_{cond,sat}-T_{evap,sat}},\qquad
\eta_{II}=\frac{Q/P}{COP_{Carnot,c}}.
$$

모든 T는 K, COP와 η_II는 무차원이다. 이 한계는 동일 열원/열싱크 온도의 이상 가역 냉동 사이클에 대한 것이다. 수측 온도 proxy를 사용한 COP 비교는 엄밀한 냉매 사이클 검증이 아니다. GN은 열역학 법칙과 손실 근사로 만든 모델이라는 근거: ASHRAE Handbook 2025, https://handbook.ashrae.org/Handbooks/F25/IP/F25_Ch19/F25_Ch19_ip.aspx ; Foliaco et al. https://doi.org/10.3390/en13092135 .

### 3.2 단순한 저부하 사이클링: 열펌프에서 이전할 구조

Xu et al. (2022)은 저외기온 공기열원 난방 열펌프 세 종류의 간헐 운전 시험에서 기동 손실 2.0–17.3%, PLR이 0.2에서 0.1로 내려갈 때 대기 손실 지표가 4.2%에서 8.9%로 증가했다고 보고한다. 세부 손실 정의의 원문 분모와 장치별 개별 범위는 이번 세션에서 확인하지 못했으므로 이 숫자를 E_start [kWh/start]로 변환하지 않는다. https://doi.org/10.1016/j.ijrefrig.2021.10.002

2026년 Yousaf, Tanveer, Bradshaw, International Journal of Refrigeration 188, 106988는 14 kW급 가변속 R410A 공기열원 히트펌프의 난방 시험 33개 정상점과 10개 과도 시험을 보고했다. 외기 −8.3~15.6°C, 난방능력 3.6–16 kW, COP 3.2–5.5, 냉간 기동 시정수가 온간 기동보다 10–20% 길었다고 한다. 시험은 난방이며, 냉각 모드 팹 시정수나 절대 기동손실은 not found. 데이터 공개를 초록에서 명시했지만 원시 파일 주소와 정확한 불확도 표는 이번 조사에서 확인하지 못했다. https://doi.org/10.1016/j.ijrefrig.2026.106988

[제안] 시간 평균 운전률 모드(기존 조사)를 가장 싼 계산 경로로 유지하되, 동적 검증이 필요한 경우에는 다음 저차 상태기계로 전환한다.

$$
u_k\in\{0,1\},\quad
v_k=\max(0,u_k-u_{k-1}),\quad
t_{on,k},t_{off,k}\ge0 .
$$

u는 실제 압축기 운전 여부, v는 틱 경계 기동 사건 수(틱 내부 복수 전환이 가능하면 별도 이벤트 목록이 필요), t_on/off는 연속 운전/정지 시간 [s]. Tmin_on/off, lockout 타이머, 압축기 보호 조건을 입력으로 둔다. 요구 운전 명령과 실제 상태가 다를 수 있다.

$$
Q_e(t)=Q_{ss}(t)(1-\exp[-s(t)/\tau_Q]),\qquad
P(t)=P_{ss}(t)+A_P\exp[-s(t)/\tau_P]
$$

위는 START 구간의 예시 회색상자이지 인용 논문의 고유식은 아니다. s [s]는 기동 후 시간, τ_Q, τ_P [s]는 시간상수, A_P [kW_e]는 기동 전력 과도 진폭(부호는 계측으로 결정), Q_ss [kW_th], P_ss [kW_e]는 정상상태 지도 출력. 음수 전력이나 안전 위반이 나오면 모델 불능 상태. OFF에서는 계측한 P_idle을 사용한다. 기동 열상태를 warm/cold로 나눌 수 있지만 실제 τ 값은 not found.

$$
E_{ch,k}=\frac{1}{3600}\int_{t_k}^{t_{k+1}} P(t)dt,\qquad
D_{start}= \frac{1}{3600}\int_0^{t_s}(Q_{ss}-Q_e(t))dt .
$$

E_ch [kWh_e], D_start [kWh_th]는 기준 정상 운전 대비 부족한 냉열, t_s [s]는 사전 정의된 기동 평가 창. 초기 상태와 실제 기동 기록을 저장한다. A_P exp 항을 적분한 전력 손실과 별도 E_start를 동시에 넣지 않는다. 평균 cycling fraction과 실제 on/off 시간 적분 역시 중복 적용하지 않는다.

Arahal et al. (2021, Energy and Buildings)의 논문은 복수 공랭기에서 과도·운전 계획을 함께 고려하는 최적화 방법을 제시했다(§4, Table 1, Fig.3 및 시간별 시나리오). 이웃 분야에서 이를 기기 스케줄링과 제어 검증의 별도 모듈로 이전한다. https://personal.us.es/mortega/OCOLA/pdf/OptimalChillerLoading_EnergyBuildings.pdf

Lu, Hsieh, Liu, Xu (2026), Processes 14(8), 1266은 실제 상업 건물 2024년 5월~2025년 5월 기록의 전력·냉수 공급/환수온도·유량에서 cycling 감소를 위한 부하 임계값을 찾는 방법을 제시했다. 원시 시계열의 독립 다운로드와 팹에 적용 가능한 수치 임계값: not found. 본체 센서 기록으로 상태를 구별하고 임계값을 장치별 식별하는 관점만 가져온다. https://doi.org/10.3390/pr14081266

### 3.3 건물과 전력계통의 부하 배분: 복수 냉동기 + 저장고

[제안] 중앙시설 계층은 개별 기기의 EIR/GN/상태 모델을 호출하는 별도 최적화기다. S [kWh_th]를 이용 가능한 저장 냉열로 정의하고, Δt_h=Δt/3600 [h]라 하자.

$$
\begin{aligned}
\sum_j Q_{j,k}+Q_{dis,k}&=D_k+Q_{chg,k}-U_k,\\
S_{k+1}&=S_k+\Delta t_h(\eta_c Q_{chg,k}-Q_{dis,k}/\eta_d-Q_{loss,k}),\\
u_{j,k}Q_{j,min,k}&\le Q_{j,k}\le u_{j,k}Q_{j,max,k},\\
0&\le S_k\le S_{max}.
\end{aligned}
$$

D는 분배망에 배정된 수요, Q_j는 냉동기 j 실제 냉각량, U는 미충족 수요이며 0≤U≤D, Q_chg/dis는 저장 충/방전 열률, Q_loss는 저장 냉열 손실 [모두 kW_th]. η_c, η_d는 충/방전 효율 [1]. S의 정의와 실제 물 탱크 열량 계산이 일치하도록 기준온도를 고정한다. 충·방전 동시 허용 여부는 실제 배관 구조에 따라 다르며 단일 이상화 탱크라면 상호배타 조건을 추가한다. 이 식은 단순한 저장고 예시이며 층상 온도분포가 필요하면 단일 S로 충분하지 않다.

$$
\min_{u,Q,S} \sum_k \Delta t_h c_k P_{fac,k}
+\lambda_{peak}P_{peak}+\sum_{j,k}c_{start,j}v_{j,k}
+\lambda_u\sum_k\Delta t_h U_k,
\quad P_{peak}\ge P_{fac,k}.
$$

c_k [원/kWh_e] 전력단가, P_fac [kW_e] 냉동기·펌프·탑·보조기기 합, λ_peak [원/kW_e] 해당 청구 구간 피크 비용, c_start [원/start]는 독립적으로 확인한 마모 비용 등, λ_u [원/kWh_th]는 미충족 냉열의 경제 비용. 안전상 서비스가 필수이면 U=0 또는 공정별 온도/유량/압력 제약을 하드 제약으로 두며 비용항으로 위반을 허용하지 않는다. 기동에너지 이미 P_fac에 반영되면 c_start에 같은 전력비를 넣지 않는다. 시뮬레이터의 실제 요금표·마모비·미충족 비용은 not found. 피크 정의는 실제 요금계량 창의 평균 전력으로 정해야 하며 틱 최대값을 청구 피크라고 간주하지 않는다.

이전 근거: Campos et al., UC Davis 시설 운전 https://doi.org/10.1016/j.apenergy.2021.117389 ; Kim et al., UC Merced MPC https://watttime.org/wp-content/uploads/2023/11/2022-AppliedEnergy-vol321-Site-Demo-MPC-Chiller_Plant.pdf ; Guo et al., RL/MPC 비교 https://arxiv.org/abs/2310.03814 .

[제안] 30초 물리 틱과 제어 의사결정 주기를 분리한다. 유효 운전영역에서 piecewise-linear 전력곡선으로 MILP 후보를 찾고, 실제 적용 전에 원래 비선형 장치 모델과 물리 제약으로 재검산한다. 장치 상태에 따라 1대 또는 여러 대를 선택하고, 균등 PLR이나 균등 냉열량을 당연한 최적 배분으로 가정하지 않는다. 최적화가 실패하면 검증한 기본 제어 규칙으로 되돌리고 실패 사유를 남긴다. Guo et al. (2023)의 약 17% 결과는 동일 조건의 시뮬레이션 비교로 읽어야 하며 고가의 RL 학습을 우선할 근거는 아니다.

### 3.4 에너지 경제학: 공정별 할당과 한계 전력

[제안] 공정별 냉각량 비례로 시설비를 배부하는 회계 모형과 정책 변경의 한계 전력 평가를 분리한다.

$$
E^{alloc}_i=\sum_k \frac{Q_{del,i,k}}{\sum_lQ_{del,l,k}}P_{fac,k}\Delta t_h,
\qquad
\Delta E_i=E_{fac}(\text{with change }i)-E_{fac}(\text{baseline}).
$$

E_alloc과 ΔE [kWh_e]. 분모 0일 때 배부하지 않고 시설의 유휴·충전 전력 장부에 남긴다. 비례 배부는 요청자별 비용 분배 규약일 뿐 한계비용이 아니다. 저장·기동·냉각탑 영향이 있으면 ΔE의 부호나 크기가 단일 기기 COP만으로 정해지지 않는다. 반사실 비교에서는 동일 외기·공정 부하·기타 조건, 서비스 위반 지표, 동일 또는 동등한 초기·최종 S를 비교한다. UC Merced 연구의 §4.1은 비교기간을 선정할 때 냉방 부하 및 외부 신호와 시작/종료 저장 상태를 맞추는 절차를 설명한다. https://watttime.org/wp-content/uploads/2023/11/2022-AppliedEnergy-vol321-Site-Demo-MPC-Chiller_Plant.pdf

## 4. (c) 공개 계수와 측정조건: 수치가 있어도 그대로 쓰면 안 된다

### 4.1 물리 계수와 계측 불확도를 함께 공개한 선행 현장 연구

Foliaco, Bula, Coombes (2020), Energies 13, 2135, Table 1–4, 7, Fig.14. 2021–2026 최신 논문이 재평가한 모델의 선행 근거로만 포함한다. 대상은 콜롬비아 대학 건물의 R134a, York 원심 냉동기 550 TR, PRV 및 VSD, 증발기와 응축기 양쪽 정유량이다. 2018년 9월 학습 및 7월 별도 평가, 10분 온도 변화 1% 이하 안정 구간, 10% 미만 및 100% 초과 부하, 기동·정지 자료 제거. https://doi.org/10.3390/en13092135 ; https://psecommunity.org/wp-content/plugins/wpor/includes/file/2303/LAPSE-2023.22922-1v1.pdf

Table 2에서 추출한 계측 범위의 일부(논문 표에 기재된 불확도의 k/신뢰수준은 이번 조사에서 별도 확인하지 못함):

| 관측량 | 9월 학습 범위 | 7월 시험 범위 | 논문 보고 불확도 |
|---|---:|---:|---:|
| 증발기 냉수 출구 [°C] | 6.28–8.84 | 5.11–8.84 | ±1.25°C |
| 응축수 입구 [°C] | 24.06–31.39 | 24.67–30.00 | ±0.40°C |
| 압축기 입력 [kW_e] | 89.10–330.00 | 79.2–330.00 | ±6.00 kW |
| 증발기 능력 [kW_th] | 310.95–1847.40 | 310.95–1957.15 | ±12.85 kW |

같은 자료의 Table 4 중 출수 4.4–8.9°C 필터에서의 GN rearranged 계수 비교(한 장치, 여러 회귀 결과; 보편적 물성 범위 아님):

| 기호 | 단위 | 열역학 추정 평균 | GN rearranged 회귀 범위 |
|---|---|---:|---:|
| S_g | kW/K | 0.1623 | 0.2042–0.2726 |
| Q_l | kW | 677.79 | −74.673–239.73 |
| R | K/kW | 0.0063 | 0.0069–0.0077 |

출처: 위 논문의 Table 4. Q_l의 큰 불일치와 음의 회귀값은 실제 단일 열누설 계수를 관측했다고 말할 수 없게 한다. 원문 모델의 회귀/열역학 추정치를 독립적인 물성 시험이라고 부르지 않는다. Table 7의 평균화된 7월 자료에서 rearranged GN의 CV 3.57%, GNU 10.11%, Braun 17.49%라는 비교가 보고되었다(4.4–8.9°C 구간). 이 지표는 정상/평균 자료의 예측이며 틱별 과도 성능을 증명하지 않는다. https://doi.org/10.3390/en13092135

[제안] 신규 장치 프로필에 위 계수들을 복사하지 않는다. 동일 기기·물성·유량·온도 정의와 정상 운전점으로부터 식별하고, 직접 전력 잔차와 계수 불확도/공분산을 각각 검증한다. 공장 실제 계수, 원시 계측점 전체 파일 및 기동 계수: not found.

### 4.2 병원 냉동기: 최신 운전곡선과 데이터 품질 문제

Yuan et al. (2025), Case Studies in Thermal Engineering 76, 107368, Eq.1–3, Table 3–4, Fig.10은 실운전 COP–PLR 회귀 및 외기 습구온도와 냉각탑 ε-NTU를 통한 가용능력 추정을 제시했다. 논문 Table 4의 공급온도 7–13°C 조건에서 개별 3차 COP–PLR 곡선들이 보고된다. 그 7개 행의 계수별 관측 최솟값/최댓값(원 표에서 계산, 서로 섞어 새 곡선을 만드는 범위가 아님):

| 계수(PLR 무차원 다항식) | 행별 최솟값~최댓값 |
|---|---:|
| b0 | −6.44 ~ −2.64 |
| b1 | 29.60 ~ 50.75 |
| b2 | −58.04 ~ −22.26 |
| b3 | 2.86 ~ 20.92 |

출처 https://doi.org/10.1016/j.csite.2025.107368 ; 공개 본문 https://www.sciencedirect.com/science/article/pii/S2214157X25016284 .

이 자료의 핵심은 부하율에 공급온도 영향이 남는다는 점이지, 이 다항식이 p=0에서 물리적인 COP를 제공한다는 것이 아니다. 해당 표의 절편이 음수이므로 저부하/정지 영역으로 단순 외삽할 수 없다. 논문 Table 3에는 온도·전력 표본의 평균, 표준편차, 평균의 95% 구간이 있으며 이는 계측기 정확도/확대불확도와 다른 양이다. 또한 펌프 정격유량을 이용한 근사가 포함된다. 논문 표에서 열량식의 온도차 부호/비열 표기가 불명확한 부분은 공장 식에 그대로 사용하지 않고 §2의 차원 일관된 열수지로 재검산한다. 해당 논문의 GN 계수는 제조사 자료로 회귀했으므로 독립 실측 물성으로 분류하지 않는다. 실제 센서 교정 자료·원시 시계열 공개 다운로드: not found(데이터 제공은 요청 방식).

### 4.3 열펌프 실험에서의 계수/운전영역과 한계

Ortega, Sieres, Cerdeira, Álvarez, Santos (2024), Science and Technology for the Built Environment 30(6), 611–625는 R410A 가변속 brine-to-water 히트펌프 난방 모드에서 냉매 충전량을 1.15–1.50 kg 범위로 변화시켰으며 충전 과정 불확도를 ±5 g로 추정했다. B0W35와 B0W45 조건에서 속도와 압축기 전력의 상관을 분석했다. 기기·냉매 상태가 바뀌면 회귀맵이 달라질 수 있다는 구조적 교훈을 얻는다. https://doi.org/10.1080/23744731.2024.2312798 ; https://zenodo.org/records/14258572

추가로 Romberg, Höges, Vering, Müller (2026), Zenodo의 RWTH Aachen 히트펌프 시험 데이터(v2, 2026-11-18 공개라고 검색 결과에 표시)는 R290 가변속 brine-to-water 장치의 76개 정상점, 열원 입구 −3/2/7/12°C, 열싱크 출구 35/50/65°C, 속도 20–100 Hz, 계산량에 k=2 확대불확도를 제공한다고 설명한다. 원문 페이지 open은 실패하여 검색된 데이터 설명에만 근거한다. 실제 파일/개별 수치 확인 not found. https://zenodo.org/records/24335805

위 두 자료의 온도·냉매·속도는 난방 실험 장치의 범위이지 팹 수냉식 냉동기의 성능 보증 범위가 아니다. 외삽을 금지할 경계: 기기 정격 및 보호영역 밖, 최소 흐름 미만, 유체 농도/냉매 변경, 기동·정지·동결/고압 보호, 데이터에서 독립적으로 변화하지 않은 lift–유량 조합. 범위 밖 판정은 [제안]이며 실제 장치의 trip 값과 최소 순환량은 not found.

### 4.4 표준과 시험 설계의 최근 동향

ASHRAE Handbook Fundamentals 2025 Ch.19는 경험적 냉동기 모델에서 장치별 성능계수를 실제 예상 운전 범위의 자료로 보정하는 관행을 설명한다. https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch19/F25_Ch19_si.aspx

ANSI/ASHRAE/IES 90.1-2022 Addendum as (2025-04-30 승인)의 공개 문서는 건물 성능평가에 사용할 expanded chiller performance data 및 EIR/CAP 보정곡선의 역할을 설명한다. 이 표준은 건물 에너지 모델의 규정/기준이며, 제조 공정의 동적 기동 및 미충족 냉열 시험법을 제공하는 것과 다르다. 공개 PDF 텍스트를 열람했으나 이미지 확인은 실패했다. https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/90_1_2022_as_20250430.pdf

Cheng, Dhillon, Horton, Braun (2021), International Journal of Refrigeration 123, 124–137 및 Cheng, Braun, Horton (2021), 같은 저널 132, 133–144는 내장 제어를 살려 부하 기반 냉방 시험을 수행하고 시험점 선정과 회귀를 연결한다. https://doi.org/10.1016/j.ijrefrig.2020.11.016 ; https://doi.org/10.1016/j.ijrefrig.2021.09.001

[제안] 우리가 성능맵을 작성할 때는 정격 4점만으로 충분하다고 보지 않고 실제 제어기를 유지한 채 (1) 독립 온도·lift·유량 (2) 최소 운전 경계 (3) 반복되는 정상점 (4) 별도 전이시험을 설계한다. 시험 비용을 줄이려면 선형화된 민감도 행렬 J를 사용해 D-optimal 기준 log det(Jᵀ W J)을 최대화하는 후보 점 선정 방식을 검토한다. J_ij=∂f(x_i,θ)/∂θ_j, W는 관측 오차의 역공분산(또는 정규화 가중치)이며, 열·전력 단위를 맞춰야 한다. 목적은 파라미터 식별성 개선이지 실제 시험 결과 확인 없이 통과하는 것이 아니다. 이 공장에 적합한 최소 시험점 개수와 정확한 DOE 행렬: not found.

## 5. (d) 공개 실측 맵과 데이터셋 — 독립 검증할 수 있는 경계를 구분

다음은 기존 보고서의 NIST IBAL/TECNALIA와 중복하지 않도록 선정한 자료다. 원시 파일을 다운로드하여 수치 행을 추출하지 못한 경우 명시한다. 공개 링크가 있다는 사실과 실제 raw row 열람 성공은 다른 증거 등급이다.

| 공개 자료, 저자·연도·발표처 | 원시 파일 또는 표/그림 위치 | 실측·파생 관측값 / 불확도 | 사용 가능 범위와 결손 |
|---|---|---|---|
| Foliaco et al., 2020, Energies 13, 2135 | Table 2 실측 범위·불확도, Table 4 회귀계수, Table 7 및 Fig.14 별도 달 예측 | 수냉식 원심 냉동기 Q_e, P, 양측 온도, §4.1의 수치. | 정상상태 실제 냉동기 근거; 개별 실측 Q/P 원시 행은 not found. https://doi.org/10.3390/en13092135 |
| Yuan et al., 2025, Case Studies in Thermal Engineering 76 | Table 3 측정/산정 파라미터, Table 4 및 Fig.10 COP–PLR | 시설 기록 전력·온도, 근사 유량. 표의 통계적 CI를 계측 불확도로 사용하지 않음. | 냉동기 실제 운영 회귀 예, 데이터 요청 방식, raw not found. https://doi.org/10.1016/j.csite.2025.107368 |
| NREL/Northeastern, 2024 공개 HIL, Ramaraj & Sparn 2022 HIL 검증 | Test_Matrix.xlsx 및 AC_OAT75F_SP72F68F.csv 등 25 resources | 실제 냉방 장치 실내/외 유닛 전력 W, 실측 유량 CFM, 공급/환수온도, 계산된 냉방능력 kW, 1초 간격. 계측기별 불확도 수치 not found. | 개별 냉방기 과도·cycling 알고리즘 검증; 공랭기, 물측 lift 없음. https://data.nlr.gov/submissions/246 ; https://www.nlr.gov/docs/fy22osti/82562.pdf |
| Winkler & Ramaraj, 2023, NREL 기술보고서 및 DOE Heat Pump Database 2021–2023 | 사이트별 Raw Data, Formatted Data, Hourly Data; 보고서 Table 7–8, Fig.6, 62–63 등 | 5초 수집→30초 제공, 운전 모드, 냉난방능력·COP 파생, 전력 실측. 초기 공기 유량 flow plate 제조사 정확도 ±5%, §3의 전력 기반 유량추정. | 실가정 가변속 기기 및 기동/냉방 상태 검증. 냉수 계수 불가. https://heatpumpdata.energy.gov/data/studies/nrel-field-validation-air-source-heat-pumps-cold-climates-2021-2023 ; https://www.nrel.gov/docs/fy23osti/84745.pdf |
| Ortega et al., 2024, Science and Technology for the Built Environment; Sieres Zenodo | Experimental data.xlsx(75 실험), 논문 Fig.1 계측기 배치, Table 2 기기 정확도, Fig.9 압축기 전력 대 속도 | 온도·압력·유량·압축기 전력 원자료, 결과 그림의 k=3 불확도 밴드(일부 점). 개별 정확도 수치는 접근 제한으로 not found. | brine-to-water 난방. 원자료 위치 확인, 실제 XLSX 셀 미열람. https://doi.org/10.1080/23744731.2024.2312798 ; https://zenodo.org/records/14258572 |
| Frontier HPC & Facility Data, Grant et al., 2024, Figshare / Scientific Data | Frontier2023, Readme 시트 및 논문 Fig.6 폐열·분포 | 3개 서브루프 실측 온도·유량, 실측 컴퓨팅/보조전력 및 산출 폐열, 10분. 냉동기 독립 전력·계측 확대불확도 not found. | 시설·국소 열량 집계만 검증, 냉동기 맵은 아님. https://doi.org/10.6084/m9.figshare.24391240.v4 ; https://doi.org/10.1038/s41597-024-03913-w |
| Kim et al., 2022, Applied Energy 321 | Fig.3 배관/운영 경계, Fig.4 기존 제어 평균 시설전력, §4 현장 비교 | 캠퍼스 시설 전력 및 축열 제어 실증; Fig.4는 압축기·탑·펌프의 합. 기기별 원자료 및 계측 불확도 not found. | 시설 스케줄링 및 에너지 회계 검증에 참고, 단일 냉동기 Q/P 맵으로 사용 불가. https://watttime.org/wp-content/uploads/2023/11/2022-AppliedEnergy-vol321-Site-Demo-MPC-Chiller_Plant.pdf |

NREL HIL의 데이터 리소스 페이지와 DOE 열펌프 데이터 페이지는 실제로 열람했다. NREL HIL은 냉방시험에서 서로 다른 외기 및 온도 설정 이력으로 기기를 가동하고 장비 자체의 제어와 과도 동작을 측정한다. 실제 파일은 이번 조사에서 열지 않았다. https://data.nlr.gov/submissions/246

원시 자료로 신규 팹 냉동기의 계수를 검증했다고 말할 수 없다. **공개 팹 공정 냉각 요청, 실제 공급량, 수냉식 냉동기 Q/P, 냉매 압력, 실계측 불확도 및 기동 상태가 모두 동시 수록된 2021–2026 자료: not found.** 기존 보고서의 NIST 후보는 계속 우선순위에 두되 이웃 데이터가 검증하는 기능만 별도 표시한다.

## 6. 최근 ML·통계의 이전: 물리 구조와 예측구간, 외삽 기각

### 6.1 희소 데이터에서 물리적 제약을 사용하되 실제 관측과 중복하지 않는다

Zhu et al. (2025), Energies 18(23), 6363은 중국 남부 대형 건물의 2023년 15분 운영 자료 35,039점, 시간 순서 75% 학습/25% 시험, 열역학 제약 포함 신경망을 보고한다. 자료는 요청 방식이며 실제 raw 파일은 not found. https://doi.org/10.3390/en18236363

[제안] EIR 또는 GN을 기준 f0로 두고 실측 잔차 rθ를 더한다.

$$
\hat P=f_0(Q_e,T_e,T_c,\dot m,u)+r_\theta(x),\qquad
\hat Q_c-\hat Q_e-\hat P+\hat Q_{amb}+\dot U_{int}=0 .
$$

P [kW_e], Q_c 및 Q_e [kW_th], Q_amb [kW]는 주변으로 나가는 순열, U_int [kJ]는 기기 내부 에너지. 기기 내부에서 전력 모두 열로 바뀌는 정상 외부 경계라면 Q_c=Q_e+P−Q_amb. 독립 센서로 검증하며, Q_c를 이 식으로 생성한 뒤 같은 값으로 보존 오차가 작다고 자평하지 않는다.

손실 예시(본 보고서 설계):

$$
\mathcal L=\frac1n\sum_k\left(\frac{\hat P_k-P_k}{s_P}\right)^2
+\lambda\frac1n\sum_k\left(\frac{\hat Q_{c,k}-\hat Q_{e,k}-\hat P_k+\hat Q_{amb,k}+\dot U_{int,k}}{s_Q}\right)^2+\mu\|\theta\|^2.
$$

n은 학습 표본 수, s_P [kW_e], s_Q [kW]는 사전에 정한 양수 정규화 척도(예: 정격 또는 센서 불확도), λ, μ는 정규화된 가중치. θ를 정규화한 경우 손실 무차원. 물측 실제 Q_e를 입력하면 이는 전력의 조건부 추정이고 수요부터 공급까지의 독립 예측이 아니다. 상한/하한, 상태/보호 분기, 데이터 영역 이탈을 모델 밖에서 별도 검사한다.

Tian et al. (2026), Scientific Reports는 압축기 전력·출수온도를 예측하고 냉열·방열량·COP를 물측 관계로 재구성하는 PSHQ를 제안했다. 해당 accepted article의 초록은 비정상 구간 포함 시 5개 오차가 2.04–4.62배 증가했고, 보호 이벤트 보정 시 기준 전력 MAE가 67–86% 낮아졌다고 보고한다. 완전 독립 Day-8 시험에서 R² 0.8479–0.9364, split-conformal 포함률 0.8710–0.9220. 이 수치는 논문 조건의 결과이며 공장 장치 정확도는 아니다. 원문 직접 열기 실패, 출판사 검색에 노출된 상세 초록만 확인; 학습/시험 원시 행과 독립 재현은 not found. https://doi.org/10.1038/s41598-026-69395-5

즉 P2 단계에서 새 신경망을 채택하더라도 먼저 EIR/GN과 동일한 홀드아웃, 상태 분기 및 변수 입력 조건에서 경쟁시킨다. 보호 이벤트의 독립 상태 라벨을 기록하지 못하면 추론 정확도를 안전 상태 판정 근거로 사용하지 않는다.

### 6.2 conformal 예측구간의 조건과 제약

Gibbs & Candès (2021), NeurIPS 34, https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; Gibbs & Candès (2024), JMLR 25(162), 1–36, https://jmlr.org/papers/v25/22-1218.html 은 분포 변화 아래 온라인 예측집합을 보정하는 방법을 제시한다. 2024년 연구는 기존 적응 방식의 스텝 크기 조정 및 국소 구간 regret 특성을 다룬다. 이론 결과의 범위를 넘어 개별 보호 이벤트의 안전성이나 모든 시점의 조건부 포함확률을 주장하지 않는다.

고정 split-conformal의 예시: 학습과 분리한 m개의 교환가능한 보정 잔차 a_i=|P_i−P_hat_i| [kW_e]에 대해 1−α 목표 포함률의 순위 q를 구하고,

$$
q=a_{(\lceil(m+1)(1-\alpha)\rceil)},\quad
I_k=[\hat P_k-q,\hat P_k+q].
$$

순위가 m을 초과하면 유한 상한을 억지로 만들지 않는다. α [1]는 목표 미포함률, q [kW_e]. 고전 split의 보장은 교환가능성에 의존한다. 연속 공정 시계열에서 시간상관과 운전 모드 변경을 무시한 무작위 행 분할로 이 보장을 주장하면 안 된다. [제안] 날짜/운전 블록 기준으로 학습·보정·시험을 분리하고 저부하·고 lift·기동 그룹별 포함률과 평균 폭 [kW_e]을 보고한다. 모드가 바뀌면 보정 집합의 부족 여부를 출력한다.

$$
\mathrm{coverage}=\frac{\#\{k:P_k\in I_k\}}{n},
\quad
\overline w=\frac1n\sum_k(U_k-L_k).
$$

coverage는 무차원, n은 유효 홀드아웃 표본수, U_k/L_k는 여기서는 예측구간 상하한 [kW_e]이다(§3의 미충족량 U와 별개의 기호). 이 예측구간은 계측기 교정불확도와 다른 대상이다. 목표 coverage에 맞췄다고 전력 오차가 작다는 보장도 아니다. 제어기 안전 한계에는 따로 확인한 공학적 제약이 우선한다.

## 7. (e) 홀드아웃 검증 계약: 부하 기반 시험을 하나의 구체 사례로

### 7.1 공개 HIL로 독립적으로 확인할 부분 (실제로 수행하지 않은 사전 계획)

다음 데이터는 실제 파일명을 확인할 수 있어 기존 NIST 후보와 별도의 독립적인 동작 시험에 적합하다. NREL/Northeastern HIL 공개 카탈로그 https://data.nlr.gov/submissions/246 ; Ramaraj & Sparn (2022) HIL 검증 보고서 https://www.nlr.gov/docs/fy22osti/82562.pdf .

| 분할(제안) | 정확한 파일명 | 외기 [°C], 설정 [°F] | 사용 |
|---|---|---|---|
| 학습 | AC_OAT75F_SP72F68F.csv | 23.9, 72/68 | 동일 2단 냉방기의 정상점/기동 식별 |
| 학습 | AC_OAT85F_SP76F72F68F.csv | 29.4, 76/72/68 | 저·중부하 상태, 설정값 변화 |
| 보정 | AC_OAT95F_SP76F72F68F.csv | 35, 76/72/68 | 예측구간 및 후보 선택 |
| 홀드아웃 | AC_OAT105F_SP76F72F68F.csv | 40.5, 76/72/68 | 고 외기·동작 경계에서 전체 이력 예측 |
| 별도 OOD 탐색(홀드아웃 통과 후) | AC_OAT115F_SP76F72F68F.csv | 46.1, 76/72/68 | 외삽 기각·보호 판정; 사전 영역을 넘으면 정확도 통과를 요구하지 않음 |

실제 시간 순서와 각 설정 유지 시간은 CSV/시험행렬에서 읽어야 하며 파일명 문자열의 배열 순서를 곧 시간 순서로 단정하지 않는다. 모두 같은 장치/제어 구성인지 메타데이터와 함께 확인 후 봉인한다. 카탈로그는 1초 샘플, 외기 및 설정온도 제어, 실제 장비 전력과 공급온도/계산 능력을 명시한다. 시험 온도는 출수온도가 아닌 공기측 실험 조건이다. 이 자료의 실제 시계열 행·전력 오차는 not found. 본 시험은 팹 수냉식 EIR 계수 시험이 아니라 기동/정지 적분 및 HIL형 검증 경로의 이전 시험이다.

입력 이력 계약: 원본 행 시간, T_Outdoor_SP 또는 T_Outdoor 중 시험 목적에 정한 하나, T_Return_SP 또는 실제 환기 입구온도, T_SP_Thermostat, 초기 실내온도, 초기 기기 상태. 실제 측정 유량을 넣는 조건부 시험과 유량까지 예측하는 전 과정 시험은 구분한다. 실제 전력·공급온도·계산 냉량을 미리 입력하지 않는다. 관측량: P_obs=(Outdoor Unit Power+Indoor Unit Power)/1000 [kW_e], 두 계측 경계가 중복되지 않는다는 메타데이터 확인 필요. 냉열 Q_obs [kW_th]는 파일의 계산 채널이다. 실제 thermostat 입력 이력의 초 단위 시점은 not found(원본 미열람). 결과 열람 전 이 분할과 입력 열 목록을 봉인한다.

### 7.2 실제 수냉식 냉동기와 공정–시설 연결의 신규 시험

아래는 측정된 사례가 아니라 우리 장치에서 시행할 **합성 입력 계획**이다. 각 20분 구간을 사전 정의하고 30초 집계 및 원시 고속 계측을 병행한다. Q_ref [kW_th]는 동일 기기의 기준 용량, L_ref [K]는 허용 기준 수측 lift의 proxy. low/high는 제조사가 승인하고 독립 센서로 측정할 수 있는 범위 안에서 고른다. 실제 수치 및 최대 램프 속도는 not found.

| 시험 시간 [min] | 독립 요청 D/Q_ref [1] | 냉각원/제어 조건 | 목적 |
|---|---:|---|---|
| 0–20 | 0 | 이전 정지 이력 및 S_0 기록 | 대기전력, 저장 손실 |
| 20–40 | 0.60 | 기준 lift, 정상 공급 설정값 | 냉간 기동 |
| 40–60 | 0.20 | 기준 lift, 실제 상태 기록 | 최소 언로딩/운전률 |
| 60–80 | 0.80 | 안전한 높은 lift | 고 lift 부하맵 |
| 80–100 | 0.05 | 높은 lift 유지, 보호 우선 | 저부하 cycling 또는 저장 충전 |
| 100–120 | 0.00 | 정지 가능 시 정지, lockout 보존 | 냉열 서비스와 전력 분리 |
| 120–140 | 0.60 | 기준 lift 복귀 | 온간 재기동 |
| 140–160 | 0.95 | 기준 lift; 가용량 부족 시 U 기록 | 가용능력 |
| 160–180 | 0.30 | 유량 변경이 허용되면 승인 범위에서 실시 | ΔT–유량 동시 변화 |

수냉식 장치에서는 부하 발생기 또는 독립 도구 요청 계측, 실제 공급 유량·온도, 응축수 양측 유량/온도, 압축기 실제 운전·속도 및 개별 전력계, 버퍼 상태가 필요하다. 별도 제조사 승인 최소 운전시간이나 최대 온도/압력 제약이 우선한다. 공정에서 냉각 요청을 안전하게 바꾸기 어려우면 실험용 열부하 장치에서 실시한다. 제어기는 안전 조건 위반 명령을 거절하고 그 거절 이력을 시험 결과에 포함한다.

모델 입력: D, 경계 입수온도/유량(조건부 검증), 환경/응축기 외부 입력, 설정값, 초기 상태, 제어 명령 및 승인한 장치 프로필. 출력: Q_e(t), T_eo(t), P_ch(t), P_fac(t), S(t), U(t), run/start/lockout 및 영역 밖 기록. 전 과정 시험에서 관측된 출수온도와 실제 냉각량은 출력 검증용으로 격리한다. 시험 파일을 보고 계수를 맞춘 뒤 다시 같은 파일에서 합격을 주장하지 않는다.

참고: 부하 기반 실험 설계 https://doi.org/10.1016/j.ijrefrig.2021.09.001 ; 동적 HIL 데이터 https://data.nlr.gov/submissions/246 ; 시설 축열 검증 https://watttime.org/wp-content/uploads/2023/11/2022-AppliedEnergy-vol321-Site-Demo-MPC-Chiller_Plant.pdf . 정확히 위 이력을 가진 공개 팹 시험 결과는 not found.

### 7.3 오차 지표·불확도 및 허용치 사전등록

[제안] 같은 30초 창을 비교할 때 원시 관측 전력과 냉열을 실제 시간에 대해 적분한 후 집계한다. 먼저 유량×엔탈피 차를 계산해야 하며 평균 유량×평균 온도차와 항상 같지 않다. 시간 간격 불규칙이면 Δt_k를 가중치로 쓴다.

$$
e_{P,k}=\hat P_k-P_k,\quad
RMSE_P=\sqrt{\frac{\sum_k\Delta t_k e_{P,k}^2}{\sum_k\Delta t_k}},\quad
\Delta E=\sum_k e_{P,k}\Delta t_k/3600 .
$$

e, RMSE [kW_e], ΔE [kWh_e]. 냉각능력 RMSE_Q [kW_th], 공급온도 RMSE_T [K], 실제 미충족 냉열 누적오차 [kWh_th], event 시작시각 오차 [s], 기동 횟수 오차 [회]를 독립적으로 정의한다. 상대 에너지 오차 분모는 관측 E_obs [kWh_e]이며 양의 유효량일 때만 100ΔE/E_obs [%]. CVRMSE의 분모는 홀드아웃 관측 평균 전력, 기동 구간 등 평균이 검출한계보다 작을 때는 절대오차를 우선한다.

열량 계측 오차의 1차 근사(상관이 있으면 공분산 포함):

$$
u_Q^2=(c_p\Delta T)^2u_{\dot m}^2+(\dot m\Delta T)^2u_{c_p}^2+
(\dot m c_p)^2(u_{T_r}^2+u_{T_s}^2-2\operatorname{Cov}(T_r,T_s))
$$

여기서는 나머지 변수 상호 독립, u는 각 표준불확도. u_Q [kW_th]. 유량과 온도가 상관되거나 엔탈피 방식·글리콜 농도 변화가 있으면 전체 Jacobian–공분산 방식으로 바꾼다. ΔT가 작아지는 저부하에서는 상대 열량 불확도가 커질 수 있어 냉열 측정값의 사용 가능성을 먼저 판정한다. 근거: NIST TN1297의 불확도 전파(기존 보고서에서 사용한 표준과 동일하므로 보조 근거) https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; 실제 계측 보고 예 https://doi.org/10.3390/en13092135 ; https://www.nrel.gov/docs/fy23osti/84745.pdf .

| 판정 축 | 허용치를 결과 보기 전에 고르는 방법 | 현재 상태 |
|---|---|---|
| 에너지 비교 | 최소 의미있는 에너지 차 E_min [kWh_e]와 비용 결정을 정하고 오차 예산을 분배. 예시 τ_E=E_min/3(설계 예시) | 실제 E_min not found |
| 전력 예측 | 정격 P_ref에 비례한 절대 τ_P 또는 계량/제어 해상도에 맞는 kW 기준; 예시 τ_P=0.05P_ref(임시 제안, 규격 아님) | 실제 기준 not found |
| 공급 서비스 | 실제 공정 온도 허용폭, 최소 유량, 압력 및 냉각능력 계약에서 τ_T, τ_Q, U 허용치를 결정 | 공정 계약 not found |
| 기동/정지 | 실제 제어 허용 지연과 센서 샘플 속도를 기준으로 τ_time [s], τ_count [회]; 위험 보호 위반은 별도 실패 | 실제 타이머 not found |
| 범위 밖 | 모델이 OOD를 숨기지 않는지 확인, 경계 밖을 정확도 표본과 혼합하지 않음 | 새 테스트 필요 |
| 불확실성 | 목표 coverage, 최대 허용 예측구간 폭, 모드별 최소 시험 표본수, 시간 블록 단위의 CI를 봉인 | 실제 독립 보정 결과 not found |

계측 불확도가 합격 오차 예산보다 크면 기준을 완화하기보다 판정 불능으로 기록한다. 보수적 guard band를 사용할 경우, 시험 오차에 대한 확대불확도 상한까지 τ 안에 들면 합격, 하한도 τ 밖이면 불합격, 그 사이이면 불확정으로 정의할 수 있다. 시간상관이 있는 누적 에너지에 대해 독립 표본수 n을 과장하지 않는다. 비교 대상은 기본 EIR, GN, 필요 시 동적 보정 및 ML 잔차형이다. 각각 학습·보정 자료, 입력 정보, 외부 조건이 같아야 한다. 예측구간은 별도로 검증하고 개별 냉동기의 정확도를 시설 합계 정확도로 대체하지 않는다.

### 7.4 작은 수치 검산 — 계수·최적화·정책의 구분

[제안/합성] 두 냉동기의 가용능력을 각각 100 kW_th, 정상 작동 가능 범위 30–100 kW_th로 정하고, 일정 lift에서 A의 P_A=10+0.12Q_A, B의 P_B=5+0.20Q_B [kW_e]라 가정한다. OFF 전력 0, 기동손실·펌프·저장 없음. 기기나 공장 실측 계수 아님.

| 총 요청 [kW_th] | 조합 | 본체 합 전력 [kW_e] |
|---:|---|---:|
| 50 | A=50, B=off | 16 |
| 50 | B=50, A=off | 15 |
| 100 | A=100, B=off | 22 |
| 100 | B=100, A=off | 25 |
| 100 | A=50, B=50 | 31 |
| 140 | A=100, B=40 | 35 |
| 140 | A=70, B=70 | 37.4 |

효율 우열은 요청 부하와 활성화된 기기 수에 따라 달라진다. 같은 100 kW_th에서 B 대신 A가 절약하는 3 kW_e는 이 합성 정상점의 차이일 뿐, 실제 기동 비용과 이후 요청 이력에 따라 정책 선택이 달라질 수 있다. 30초 창의 3 kW 차이는 0.025 kWh_e. 이 예의 목적은 코딩 단위시험(부하·기동·최소량·전력 장부)이며 검증 실측이 아니다. 다기기 운영 구조의 근거: https://doi.org/10.1016/j.apenergy.2021.117389 ; https://personal.us.es/mortega/OCOLA/pdf/OptimalChillerLoading_EnergyBuildings.pdf .

## 8. 엔진 통합: 모델/제어/데이터 증거를 서로 독립된 축으로

공통 엔진의 기존 설계(외부 물리 모델 커넥터 및 상태 저장·복원)에 맞춘 아래 인터페이스를 제안한다. 프로젝트 내부 문서의 성숙도 수치를 외부 실증으로 사용하지 않는다.

| 모듈 / 권고 식별자 | 입력 / 저장 상태 | 출력과 검증 대상 |
|---|---|---|
| cooling.tool.thermal_port | Q_gen, T, 유량·설정, C_i, 품질 계약 | Q_req, Q_del, 미충족량/서비스 온도 |
| cooling.loop.buffer | S, 혼합, 배관/펌프 상태 | 증발기 요청, 저장 변화, 공급 조건 |
| chiller.eir | 계수 세트, 유효 영역, Q_av, 온도, PLR | 정상 전력, 가용능력 |
| chiller.gn_rearranged | S_g,Q_l,R, K 온도 관례, 장치 ID, 계측 경계 | 정상 전력, 분모/영역 검사 |
| chiller.hybrid_state | 실제 run, 보호 타이머, 직전 온도/기동 이력, 누적 에너지 | 실제 가동시간, 적분 kWh, 냉열 및 사건 |
| cooling.plant.dispatch | 기기 상태 및 성능곡선, S, 부하 예상, 비용 | 운전기 조합, 부하 배분, 제약 위반/불능 |
| cooling.evidence | 실측 vs 추정 vs 제조사 vs 합성, URL, 모델 버전, 훈련/시험 범위, 계측기 및 불확도 | 독립 검증 결과, OOD, 모델 유효성 상태 |

권고 실행 순서(제안): ① 데이터 경계와 단위 계약 및 합성 단위시험, ② 기존 EIR 대 GN 비교를 동일 정상점에서 실행, ③ 공개 HIL 시간 이력으로 상태기계 및 적분 검증(공랭기로 한정), ④ 신규 수냉식 독립 계측으로 냉열·전력·기동을 검증, ⑤ 저장·복수 장치 제어 포함, ⑥ ML/MPC/RL을 동일 서비스 제약 및 실제 계측 자료로 비교. 엔진 save/restore에 타이머, 냉열 저장, 이전 상태, 누적 장부를 포함한다. 데이터가 없을 때 다른 분야의 숫자를 기본값으로 인증하지 말고 uncalibrated를 명시한다.

## 9. 근거 공백·조사 한계 및 판정

| 요청 | 이번 시각에서의 성과 | 여전히 not found / 제한 |
|---|---|---|
| (a) 경계·계측 | Frontier 시설 서브루프, HPC 온도제어, 지역냉방 저장 및 병원 계측 사례 | 실제 팹 도구별 순간 수요와 공급 조건, 냉매 lift 동시 공개 |
| (b) 식/표준 | GN 3계수 식, 2025 Handbook/90.1 addendum, 동적 기동 구조 및 경제 최적화 | 대상 장치 보호 로직·동적 기동계수 |
| (c) 수치 범위 | 선행 GN 현장 회귀 범위 및 불확도, 2025 병원 COP 회귀 범위, 2021–2026 열펌프 조건 | 팹 대상 독립 식별 계수, 공분산, 정확한 검증 운전 영역 |
| (d) 공개 맵 | 실제 냉동기 현장 표/그림, HIL CSV 파일 목록, 열펌프 XLSX, HPC XLSX 메타데이터 | 모든 파일의 원시 수치 직접 열람, 단일 완전한 수냉식 팹 실측 Q/P 맵, 일부 계측기 불확도 |
| (e) 홀드아웃 | 파일명 단위 학습/보정/시험 분리 및 신규 수요 이력 시험 계약 | 실제 독립 시험 실행 결과, 사용자 승인된 합격 허용치 |
| 최근 논문 | 2021–2026 논문 원문 또는 검색된 출판사 본문/초록, 공공기관 카탈로그 | 일부 ScienceDirect/Nature/MDPI/Taylor & Francis 페이지 직접 접근 차단; 최신 논문의 완전한 원문·부록 확인 및 실험 재현 not found |

PDF 스크린샷은 시도했으며 Kim et al.의 p.5 Fig.4 및 제어 경계 설명을 화면으로 확인했다. 다른 일부 PDF 스크린샷은 캐시 오류가 발생하여 접근 가능한 텍스트로 확인했다. 최신 연구의 출판사 페이지가 직접 열리지 않은 경우 검색에서 제공된 출판사 초록/본문 내용 이상으로 단정하지 않았다. 데이터 카탈로그 원자료의 실제 다운로드·디지타이징·회귀 실행·홀드아웃 점수 산출은 하지 않았다. 따라서 이 보고서는 모델 선택과 실험 설계의 근거이며 실험 완료 보고서는 아니다.

## 10. 최종: 이웃 분야 관점 때문에 우리 경우에 달라지는 것 → 출처

| ID | 이번 관점으로 변경하거나 추가할 권고 | 근거 URL(원문/공개 자료) |
|---|---|---|
| C102-A01 | 기본 EIR 유지, 희소 계측에서 GN을 독립 경쟁 후보로 추가 | https://doi.org/10.1016/j.apenergy.2024.124805 ; https://handbook.ashrae.org/Handbooks/F25/IP/F25_Ch19/F25_Ch19_ip.aspx |
| C102-A02 | 3계수 GN은 정해진 온도 관례 및 물리 파라미터 범위를 함께 저장, 단일 사례 계수 복사 금지 | https://doi.org/10.3390/en13092135 ; https://doi.org/10.1016/j.csite.2025.107368 |
| C102-A03 | 국소 냉열·시설 냉열·기기 전력·추정 외부 전력을 분리 | https://doi.org/10.6084/m9.figshare.24391240.v4 ; https://doi.org/10.1016/j.apenergy.2025.127061 |
| C102-A04 | 실제 상태기계와 과도 냉열·전력 적분 추가, 평균 운전률과 중복 금지 | https://doi.org/10.1016/j.ijrefrig.2021.10.002 ; https://doi.org/10.1016/j.ijrefrig.2026.106988 ; https://doi.org/10.3390/pr14081266 |
| C102-A05 | 저장/기기 조합·부하배분 최적화와 장치 물리 모델을 분리 | https://doi.org/10.1016/j.apenergy.2021.117389 ; https://personal.us.es/mortega/OCOLA/pdf/OptimalChillerLoading_EnergyBuildings.pdf |
| C102-A06 | 시설비 비례배부와 반사실 한계전력을 구별, 동일 서비스 및 저장 상태로 정책 비교 | https://watttime.org/wp-content/uploads/2023/11/2022-AppliedEnergy-vol321-Site-Demo-MPC-Chiller_Plant.pdf |
| C102-A07 | 부하 기반 HIL·시험점 선정으로 학습, 보정, 고 lift/기동 홀드아웃을 분리 | https://doi.org/10.1016/j.ijrefrig.2021.09.001 ; https://data.nlr.gov/submissions/246 |
| C102-A08 | 공개 자료마다 독립 검증 가능 경계를 태깅하고 직접 냉동기 전력과 공기열펌프 자료를 혼동하지 않음 | https://zenodo.org/records/14258572 ; https://www.nrel.gov/docs/fy23osti/84745.pdf ; https://doi.org/10.1038/s41597-024-03913-w |
| C102-A09 | 계측 불확도와 모델 예측구간을 구별하고, 시간 분포 변화에 맞춰 보정/기각 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://jmlr.org/papers/v25/22-1218.html |
| C102-A10 | ML 잔차형은 보호 이벤트와 독립 출력 보존을 확인한 뒤에만 채택 | https://doi.org/10.3390/en18236363 ; https://doi.org/10.1038/s41598-026-69395-5 |
| C102-A11 | RL/MPC는 냉동기 물리 정확도의 대체가 아니라 동일 제약 아래 비교할 제어기 | https://doi.org/10.1115/1.4064023 ; https://arxiv.org/abs/2310.03814 |
| C102-A12 | 표준 등급·모델 검산·정상 실측 검증·동적 실측 검증·시설 정책 검증을 별도 통과 상태로 유지 | https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/90_1_2022_as_20250430.pdf ; https://doi.org/10.1016/j.ijrefrig.2021.09.001 ; https://doi.org/10.1016/j.apenergy.2024.124805 |
