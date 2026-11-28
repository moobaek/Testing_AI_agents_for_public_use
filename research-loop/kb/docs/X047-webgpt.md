---
id: X047-webgpt
question_id: X047
domain: manufacturing-processes
source: webgpt
title: 전지 초기 활성화와 후속 수명
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #24 — 전극 제조 이후 활성화 공정의 생산능력과 제품 수명이 서로 연결되도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X047 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X047 연구보고서 — 배터리 화성(formation)의 시간·초기 품질·장기 수명 축약 모델

- 조사 기준일: 2026-11-28
- 적용 대상: TAKT 제조 시뮬레이터의 셀 단위 공정 어댑터 및 공통 물리 엔진
- 판정: **조건부 채택 — 화성 시간·전하·전력 장부와 초기 지표는 직접 검증 가능. 수명은 화학계 및 사용 조건별 확률 예측 모델로 제한. 안전 인증과 새로운 화학계에 대한 외삽은 별도 실험 전 보류.**
- 조사 방법: 일반 웹 검색, 학술 출판사 색인 본문, 저자 공개 논문 PDF, 연구기관 원문 및 데이터 저장소·코드 문서 교차 확인. 딥리서치 도구 미사용.
- 표기: **확립** = 정의·보존법칙 또는 명시된 조건에서 직접 검증된 결과; **관행** = 널리 사용하는 시험/모델이지만 조건 의존; **가설/논쟁** = 메커니즘 또는 외삽에 불확실성이 있음; **제안** = 본 보고서의 구현·판정 규칙으로 문헌의 실증 결과와 구별; **not found** = 이번 조사에서 확인하지 못함(부재를 증명하지 않음).

## 0. 요약 및 채택 결론

배터리 화성을 한 개의 '화성 속도 → 수명' 함수로 축약하면 안 된다. 입력 레시피에 따른 전하·에너지·온도 이력, 화성 직후의 리튬 재고와 용량·저항, 전극 이용 범위, 이후의 열화율 및 위험을 분리하는 하이브리드 축약 모델은 채택할 가치가 있다.

핵심 근거:

- Cui et al. (2024, Joule, 8, 3072–3087)은 단결정 NMC532/인조 흑연 셀 186개를 62개 화성 조건에서 평가했다. 첫 충전의 빠른 전류 조건은 수명 평균 약 50%, 최대 70% 향상과 관련되었다. 단순 SEI 보호 효과 외에 초기 리튬 재고 감소가 양·음극 이용 범위를 이동시킨다는 해석을 제시했다. https://doi.org/10.1016/j.joule.2024.07.024 ; https://data.matr.io/8/
- Weng et al. (2021, Joule, 5, 2971–2992)은 NMC111/흑연 파우치 셀에서 56시간 대비 14시간 화성의 수명 이점을 관찰했지만 고온 수명 시험 종료 시 팽창 문제를 발견했다. 낮은 SOC에서의 펄스 저항이 해당 셀의 초기 손실 및 수명과 관련되었다. https://doi.org/10.1016/j.joule.2021.09.015 ; https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf
- Mao et al. (2018, Journal of Power Sources, 402, 107–115)은 NMC811/흑연 셀에서 가장 짧은 화성이 오히려 금속 리튬 석출 및 열화와 연결됨을 관찰했다. 따라서 빠를수록 좋다는 단조식은 반례가 있다. https://doi.org/10.1016/j.jpowsour.2018.09.019 ; https://www.ornl.gov/publication/balancing-formation-time-and-electrochemical-performance-high-energy-lithium-ion
- Manmi et al. (2024, Journal of The Electrochemical Society, 171, 100530)은 기존 0차원 SEI 모델들이 첫 화성 사이클과 후속 사이클 사이의 손실 차이를 크게 과소평가함을 보였다. 장기 SEI 모델을 초기 형성에 그대로 이식하지 않는다. https://doi.org/10.1149/1945-7111/ad8548
- Rhyu et al. (2025, Joule, 9, 101884)은 Cui의 데이터에서 화성 마지막 방전 곡선의 두 특징으로 프로토콜 단위 외부 교차검증에서 평균 9.87% 수명 예측 오차를 보고했다. 별도 열화 사이클 없이 수명 예측이 가능하다는 직접적인 선행 사례다. 그러나 다른 제조사·화학계·안전·수명 분포 전체에 대한 검증 결과는 아니다. https://doi.org/10.1016/j.joule.2025.101884 ; https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf

**제안:** 엔진에는 (A) 시간/에너지 보존, (B) 화성 전후 초기 상태 전이, (C) 장기 수명 확률 분포, (D) 별도 품질·안전 판정의 네 층을 분리해 등록한다. A를 맞췄다고 B~D가 검증된 것으로 처리하지 않는다. 수명 보너스와 안전 불합격을 상쇄하지 않는다.

## 1. 공정 경계 및 화성 전에 알려진 값과 등급 판정 전에 관측되는 값

### 1.1 범위와 가정

본 보고서는 액체 전해질 리튬이온 풀셀, 우선 NMC/흑연 계열을 대상으로 한다. 화성은 조립/전해액 주입 이후, 전기화학적 초기 활성화와 계면 안정화에 해당한다. 이후 휴지, 가스 제거, 밀봉, 조건화와 등급 검사를 공정 경계에서 명시적으로 구분한다. 세부 순서와 레시피는 셀 설계마다 다르므로 여기서의 순서를 생산 표준으로 강제하지 않는다. 참고: Manmi et al. (2024) https://doi.org/10.1149/1945-7111/ad8548 ; 화성 종합 검토 https://doi.org/10.1039/D3EE03559J

셀 ID와 제조 lot ID는 모든 공정에서 보존한다고 가정한다. 배터리 팩/BMS 제어, 차량 운행수명, 전고체 전지, 금속리튬 전지, 팩 열전파를 현재 검증 범위에 포함하지 않는다. 셀 화학 조성, N/P 설계비, 전해액 조성, 활성물질 로딩, 온도 센서/계측 정확도, 안전 한계는 사용자 공정 프로파일에서 받는다. 특정한 실공장 수치 및 승인 조건은 주어지지 않았으므로 임의 기본값으로 채우지 않는다.

### 1.2 시간 경계와 설비 자원

**제안:** 각 셀의 상태 기계를 FILLED → WETTING → FORMATION_CC/CV → REST/VERIFY → DEGAS/RESEAL → CONDITIONING → PRE_GRADE_TEST → GRADE → ACCEPT/REJECT/QUARANTINE으로 표현한다. 공정에 따라 생략·반복·순서 변경을 허용한다. 화성 레시피의 실제 step ID와 시작/종료 조건을 별도로 보존한다.

| 지표 | 정의 및 단위 | 사용처 |
|---|---|---|
| t_elec | 실제 충·방전 및 정전압 제어 구간의 합, h/셀 | 사이클러 전기화학 단계 |
| t_recipe | 해당 논문 또는 공장의 화성 레시피에 포함되는 모든 단계의 소요시간, h/셀 | 출처별 비교; 포함/제외 항목 필수 |
| t_channel | 사이클러 채널 점유시간, h/셀 (채널을 놓지 않은 휴지 포함) | 병목 및 설비 투자 |
| t_chamber | 온도 조절 공간 점유시간, h/셀 | 병목 및 냉난방 |
| t_gate | 주입 완료부터 출하 등급 판정까지의 경과시간, h/셀 | 제조 리드타임 |
| t_wait | 자원 대기와 운송·재작업 등 공정 외 지연, h/셀 | 이산사건 모델 |
| Y | 합격 셀 수 / 동일 모집단의 투입 셀 수 | 수율; 미결·폐기·재작업 별도 |

위 시간들은 서로 중복될 수 있다. 예를 들어 채널에 연결한 휴지의 시간은 t_recipe와 t_channel에 모두 들어갈 수 있으므로 단순 합산하지 않는다. 병렬 운용 시 셀별 자원시간과 공장 벽시계 시간도 구분한다.

근거: Weng 논문에서 진단 단계가 화성시간에 포함되지 않으며, Cui 논문에서는 주입 후 24시간 유지 구간을 시간 비교 그림에서 제외하고 후속 휴지시간을 포함했다. https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf ; https://www.sciencedirect.com/science/article/abs/pii/S2542435124003532

### 1.3 계측 계약

| 필드 | 단위/분모 및 정의 | 언제 사용 가능 | 근거 또는 제안 |
|---|---|---|---|
| cell_id, lot_id, material_id, geometry_id | 고유 ID | 조립부터 | 제안: 분할·배치효과 관리 |
| I_set, I_meas, V_set, V_meas, step_id, timestamp | A, V, s | 화성 중 | https://data.matr.io/8/ ; https://doi.org/10.1016/j.joule.2021.09.015 |
| C-rate | 전류 절댓값(A)/고정 명목용량(Ah), h^-1; 기준 용량 정의 필수 | 레시피 사전 | https://doi.org/10.1016/j.joule.2024.07.024 |
| T_set, T_amb, T_surface, T_core_est | °C 기록, 식에는 K; 설정값/환경/실측/추정 구분 | 화성 중 | https://doi.org/10.1149/1.2113792 |
| Q_ch,1, Q_dis,1 | 첫 충·방전 전하량, Ah/셀 | 첫 사이클 종료 | https://doi.org/10.1016/j.joule.2021.09.015 |
| Q_dis,last, Q0 | 최종 검증 또는 별도 기준 용량시험 방전량, Ah/셀 | 검사 완료 후 | https://doi.org/10.1016/j.joule.2024.07.024 |
| Q_irr, ICE | 불가역 손실 추정량 Ah/셀, 초기 쿨롱 효율 % | 대응 충·방전 종료 | https://doi.org/10.1016/j.joule.2021.09.015 |
| R_LS, R_high | 지정 SOC·온도·펄스 방향/크기/시간의 DC 저항, Ω | 해당 시험 완료 후 | https://doi.org/10.1016/j.joule.2021.09.015 |
| Q(V), dQ/dV, dV/dQ | Ah, Ah/V, V/Ah; 단조 충전 또는 방전 step별 | 전압 곡선 수집 후 | https://doi.org/10.1016/j.joule.2025.101884 |
| OCV, voltage_decay | 정해진 휴지 후 V, V/h | 휴지 완료 후 | https://doi.org/10.1016/j.joule.2024.07.024 |
| gas_volume, pouch_thickness, swelling | mL/셀, mm, 초기 대비 증가율; 압력·측정 시점 명시 | 해당 계측 후 | https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf |
| AC/grid power, charger in/out energy, HVAC energy | W, Wh/채널 또는 배치; 교류 계량기 경계 | 생산 중 | 제안: 전력계로 독립 측정; 연구 원자료에서 공장 전력계 원시기록 not found |
| LLI, LAM, x_n, x_p, SEI_thickness | Ah 또는 mol, 전극 활성 용량 변화, 무차원 이용률, m | 측정/적합 후에만 관측 가능 | https://doi.org/10.1016/j.joule.2024.07.024 ; https://doi.org/10.1149/1945-7111/ad8548 |
| lifetime, knee, future_swelling, EOL | 사이클/EFC/일, 미래 열화 시점·안전결과 | 등급 이후의 시험 | https://doi.org/10.1016/j.joule.2024.07.024 ; https://doi.org/10.1016/j.joule.2021.09.015 |

마지막 행은 학습 레이블이지 등급 판정 전의 입력이 아니다. LLI(활성 리튬 재고 손실), LAM(활성물질 손실), SEI 두께는 일반적인 셀 단자 V/I만으로 독립적인 직접 계측값으로 간주하지 않는다. 전압 피팅에서 얻는 값은 추정치로 구분하고 오차·모델 버전을 보존한다. 관련 방법: Weng et al. (2023), Frontiers in Energy Research, differential voltage analysis for battery manufacturing process control, https://doi.org/10.3389/fenrg.2023.1087269

### 1.4 무엇이 초기 용량인가

**확립/관행:** 용량은 정해진 온도, 전류, 전압 종료 조건, 휴지·이력의 함수이다. IEC 62660-1:2018은 차량 구동용 리튬이온 셀의 성능·수명 시험을 규정한다. https://webstore.iec.ch/en/publication/28965

따라서 Q_nom(설계 명목용량), Q_dis,1(첫 방전량), Q_dis,last(레시피 마지막 검증 방전량), Q0,ref(별도 표준화된 시작 용량)를 별도 필드로 둔다. 같은 시험조건의 Q0,ref로만 이후 retention을 나눈다. Cui 연구에서는 초기 C/20 용량 범위가 0.24–0.27 Ah, 3C/4에서는 0.24–0.25 Ah로 달랐다. https://www.sciencedirect.com/science/article/abs/pii/S2542435124003532

## 2. 보존식과 저차원 물리 모델

이 절의 단위와 부호는 구현 제안이며 원 논문의 부호 관례를 그대로 따른다고 가정하지 않는다. 전류 I>0은 셀 충전, I<0은 방전, 시간 t는 초, 전압 V는 셀 단자전압이다. 별도의 전극 전류밀도는 A/m²로 쓰며 SEI 부반응의 크기는 양수로 정의한다.

### 2.1 전하와 에너지 적분 — 확립: 보존 및 정의

$$
I^+(t)=\max(I,0),\quad I^-(t)=\max(-I,0)
$$

$$
Q_c=\frac{1}{3600}\int I^+(t)\,dt,\quad Q_d=\frac{1}{3600}\int I^-(t)\,dt\quad[\mathrm{Ah/cell}]
$$

$$
E_c=\frac{1}{3600}\int V(t)I^+(t)\,dt,\quad E_d=\frac{1}{3600}\int V(t)I^-(t)\,dt\quad[\mathrm{Wh/cell}]
$$

$$
Q_{\rm throughput}=Q_c+Q_d,\quad E_{\rm net}=E_c-E_d
$$

$$
CE=100\frac{Q_d}{Q_c},\quad EE=100\frac{E_d}{E_c}
$$

Q_c와 Q_d는 대응하는 충전·방전 구간에 대해 정의한다. CE는 쿨롱 효율(%), EE는 단자 기준 에너지 효율(%). 분모가 0인 경우 null/undefined 처리한다. 전하량을 양극/음극 SOC 변화로 직접 동일시하려면 부반응이 없는 등 별도 가정이 필요하다. 주기 시작·끝 SOC가 같지 않다면 E_net을 곧바로 손실열이라 부르지 않는다.

$$
Q_{\rm irr,1}^{\rm obs}=Q_{c,1}-Q_{d,1},\qquad ICE=100 Q_{d,1}/Q_{c,1}
$$

Weng은 서로 다른 초기 레시피를 비교하기 위해 첫 충전량과 화성 말기의 공통 저율 방전량을 사용한 지표도 보고한다. 같은 사이클의 ICE와 그 프로토콜 전체 지표를 혼용하지 않는다. LLI를 Q_irr만으로 완전히 식별할 수 있다는 주장에는 제한이 있다. 출처: Weng et al. https://doi.org/10.1016/j.joule.2021.09.015 ; IEC 성능 시험 범위 https://webstore.iec.ch/en/publication/28965

이산 시간 적분은 각 제어 step 내부의 측정 구간에서 사다리꼴을 쓰되, 부호가 바뀌거나 CC→CV 이벤트가 발생하면 구간을 먼저 분할한다. 실제 데이터 timestamp 차이로 적분하고 명목 sampling interval을 맹목적으로 적용하지 않는다. 예: E_c ← E_c + (V_k I_k^+ + V_{k+1} I_{k+1}^+)Δt/7200. 장치의 누적 용량·에너지 컬럼과 다시 계산한 값의 차이를 로그로 남긴다. (제안)

### 2.2 셀 에너지와 공장 전력은 다른 장부

**제안:** 사이클러의 교류 입력 및 회생 전력을 계측하면 직접 적분하고, 없을 때만 아래의 교정 모델을 사용한다.

$$
P_{\rm grid}= \frac{VI^+}{\eta_{\rm ch}}-\eta_{\rm reg}VI^-+P_{\rm aux}+P_{\rm HVAC,alloc}
$$

$$
E_{\rm grid}=\frac{1}{3600}\int P_{\rm grid}\,dt
$$

P_grid, P_aux, P_HVAC,alloc는 W, η_ch와 η_reg는 무차원 효율. 회생하지 않는 설비는 η_reg=0으로 모델링하되, 방전 에너지의 발열/처리 부하는 별도 장부에 넣는다. HVAC는 배치별 전력 측정과 할당 규칙을 사용하고 셀 단위와 설비 단위에서 중복 가산하지 않는다. 다른 셀로 재사용한 전력을 계통으로 송전한 것으로 이중 차감하지 않는다. 공장 전체의 순수입·수출을 각각 적분해 요금계약을 반영한다.

전력 소비에 영향을 주는 화성/조건화 설비의 근거는 Manmi et al. https://doi.org/10.1149/1945-7111/ad8548 및 화성 리뷰 https://doi.org/10.1039/D3EE03559J 이다. 위 회생 장부는 본 보고서의 회계식이며 지정 데이터에서 실제 장비 η_ch, η_reg, HVAC 배분 계수의 독립 측정값은 **not found**. 따라서 0.9 등의 임의 효율을 채택하지 않는다.

### 2.3 단자 전압과 열 축약 모델 — 관행/제안

충전 양의 부호 관례로 일차 RC 등가회로를 사용할 수 있다.

$$
V=U(z,T,\mathbf h)+I R_0+v_p,\qquad
\dot v_p=-\frac{v_p}{R_p C_p}+\frac{I}{C_p}
$$

$$
\dot z = \frac{I-I_{\rm side}}{3600 Q_{\rm ref}}
$$

z: SOC(무차원, 0~1); U: 준평형 OCV(V); R_0, R_p: Ω; C_p: F; v_p: 분극전압(V); I_side: 정의한 순 부반응 전류(A); Q_ref: Ah. 부반응이 발생하는 휴지 또는 방전의 경우 일관된 리튬 재고 상태를 따로 업데이트하고 SOC 포화 절단으로 보존 오차를 숨기지 않는다. 이 모델은 초기 미활성 셀의 전극 상태 전 구간을 일반적인 완성 셀 OCV로 표현한다는 보장이 없다. 반쪽셀 OCP 곡선 및 전극 상태를 쓰는 확장 모델을 마련하고, 실제 V(t)를 재현하지 못하는 경우 레시피 시간 예측을 막는다.

온도에 대해 셀 내부를 한 점으로 대표하는 제안:

$$
C_{\rm th}\dot T =
I(V-U)+IT\frac{\partial U}{\partial T}+\dot Q_{\rm side,extra}
-G(T-T_a)
$$

C_th: J/K, G: W/K, T와 T_a: K, I(V-U): W, ∂U/∂T: V/K, Q_dot_side,extra: 이미 포함되지 않은 추가 부반응열 W. 충전 양의 부호로 표현한 Bernardi 계열 단순화이며 정확한 발열항은 선택한 상태모델의 에너지 경계에 맞춰야 한다. C_th=m c_p, G=hA 등은 각각 독립 열량계·냉각곡선으로 교정한다. 분극의 일시적 에너지 저장까지 분리하는 정밀 모델에서는 해당 저장항을 따로 고려한다. 온도차가 큰 셀·급격한 발열·가스/상변화에서 한 점 모델은 재검증 없이 사용하지 않는다.

Bernardi, Pawlikowski & Newman (1985), Journal of The Electrochemical Society 132, 5–12, 일반 에너지수지(반응·혼합·상변화·저항 발열 고려): https://doi.org/10.1149/1.2113792 . 축약 전기화학 모델 비교: https://doi.org/10.1149/1945-7111/ad8548 . 지정 공개 자료에서 개별 셀의 독립 측정 C_th, G, 엔트로피 계수 및 초기 OCV/RC 전 범위 테이블은 **not found**.

CC는 지정 전류가 유지되는 동안, CV는 V_limit을 유지하도록 전류를 계산하면서 I_cut 또는 dwell 시간에 도달할 때까지 실행한다. 전압/전류/온도 제어 및 단계 종료는 계측·제어 이벤트로 다루고 안전 범위 이탈은 적분을 중지하고 실패 상태로 저장한다. 특정 논문의 수치를 실공정 운전 명령으로 자동 적용하지 않는다.

### 2.4 SEI 성장 반응과 확산 — 축약식의 물리 근거

**확립된 구조/논쟁적 적용:** 흑연 음극의 SEI 형성·성장은 활성 리튬 손실에 영향을 준다. 하지만 어느 수송 과정이 성장 속도를 지배하는지, 두께/조성이 초기 화성에서 어떻게 변하는지는 모델 의존적이다. Manmi et al. (2024, JES) 식 (2a,2b,4,5)는 용매 확산과 표면 반응을 직렬 제한으로 표현한다. 본 보고서는 해당 식을 양수 반응 전류밀도 관례로 옮긴다. https://doi.org/10.1149/1945-7111/ad8548

$$
j_{\rm sei}=\frac{F c_e}{1/k_r+\delta/D_{\rm eff}},\quad
k_r=k_0 \exp\left[-\frac{E_r}{R_g}\left(\frac1T-\frac1{T_{\rm ref}}\right)\right]
\exp\left[-\frac{\alpha F\eta_{\rm sei}}{R_gT}\right]
$$

$$
D_{\rm eff}=D_0 \exp\left[-\frac{E_D}{R_g}\left(\frac1T-\frac1{T_{\rm ref}}\right)\right],\qquad
\dot\delta=\frac{\bar V_{\rm sei}}{n_e F}j_{\rm sei}
$$

$$
\dot L_{\rm sei}=\frac{A_{\rm eff}}{3600}j_{\rm sei}\quad[\mathrm{Ah/s}]
$$

| 기호 | 의미 및 단위 |
|---|---|
| j_sei | SEI 생성에 사용되는 전류밀도의 양수 크기, A/m² |
| F, R_g | 패러데이 상수 C/mol, 기체 상수 J/(mol·K) |
| c_e | SEI 외측 용매 유효 농도, mol/m³ |
| k_r, k_0 | 유효 표면 반응 속도계수, m/s; 후자는 기준 온도 계수 |
| D_eff, D_0 | 유효 용매 확산계수, m²/s |
| δ | SEI 유효 두께, m |
| η_sei | 부반응 전극 과전압 V; 음수일수록 환원 구동력이 커지는 관례 |
| α | 전하 전달 계수, 무차원 |
| E_r, E_D | 반응/확산 활성화 에너지, J/mol |
| A_eff | 유효 내부 반응 면적, m² (기하학적 투영 면적과 구분) |
| V̄_sei | 유효 SEI 몰부피 m³/mol |
| n_e | SEI 생성물 1 mol당 전달 전자 mol수, 화학양론에 따라 결정 |
| L_sei | SEI 반응 전하당량 누적 Ah/셀, 활성 Li 소비로 환산 시 화학양론 확인 |

위 j_sei 식은 Manmi의 1전자 용매 소비 모델을 기준으로 썼다. 다른 반응 화학양론을 쓸 때 분자의 몰 유량과 전자수·Li 소비수를 일관되게 수정한다. E_r/E_D의 Arrhenius 형태와 참조 온도 재표현은 엔진 구현 제안이다. η_sei는 단자 V가 아니라 음극의 국소 전극/전해질 전위와 평형 부반응 전위로 정의한 값이다. 풀셀 V를 대신 쓰는 경우 경험적 대리지표라는 표기를 붙인다.

용매 확산 제한에서 반응이 충분히 빠르고 T와 경계조건이 일정하면

$$
j_{\rm sei}\simeq\frac{Fc_eD_{\rm eff}}{\delta},\qquad
\dot\delta=\frac{K}{\delta},\quad
K=\frac{\bar V_{\rm sei}c_eD_{\rm eff}}{n_e}
$$

$$
\delta(t)=\sqrt{\delta_0^2+2Kt}.
$$

K의 단위 m²/s. 반응 제한에서는 δ/D_eff가 작으므로 j_sei≈Fc_e k_r이고 일정 조건에서 δ가 시간에 선형 증가한다. 혼합 제한 모델은 초기 δ→0에서 순수 1/δ 특이점을 줄일 수 있다. 일정 계수인 한 구간에서 a=1/k_r, b=1/D_eff, B=V̄_sei c_e/n_e라고 두면

$$
a(\delta_1-\delta_0)+\frac b2(\delta_1^2-\delta_0^2)=B\Delta t.
$$

안정적인 양의 증가분:

$$
\Delta\delta=
\frac{2B\Delta t}{a+b\delta_0+\sqrt{(a+b\delta_0)^2+2bB\Delta t}}
$$

a: s/m; b: s/m²; B 무차원. 시간변화가 큰 레시피는 구간을 더 잘게 나눈다. 반응 및 확산 모형 근거: Manmi et al. https://doi.org/10.1149/1945-7111/ad8548 ; PyBaMM 단순 SEI 예제 https://docs.pybamm.org/en/latest/source/examples/notebooks/creating_models/6-a-simple-SEI-model.html . 마지막 두 식은 해당 혼합 제한식에서 직접 적분한 구현 유도식이다.

### 2.5 SEI 성장의 모델 파라미터와 적용 한계

아래는 Manmi et al.의 비교 계산 Table I에 제시한 모델 입력값이며 **실공장 독립 실측 범위가 아니다**. 단위와 원문에서 제시한 복수 값을 보존한다. https://doi.org/10.1149/1945-7111/ad8548 ; https://wrap.warwick.ac.uk/id/eprint/188413/1/Manmi_2024_J._Electrochem._Soc._171_100530.pdf

| 파라미터 | 비교 논문의 수치 | 지위/사용 제한 |
|---|---:|---|
| k_SEI (m/s) | 10^-7, 10^-10, 7×10^-13 | 모형 입력/민감도 사례, 범용 물성 아님 |
| D_sol (m²/s) | 10^-14, 10^-22, 0.8×10^-22 | 모델 제한 기작에 따라 매우 다름 |
| c_sol,e (mol/m³) | 4541 | 해당 모델 용매 농도 |
| U_SEI (V) | 0.0 | 해당 모델의 유효 평형전위 가정 |
| D_Li0 (m²/s) | 10^-20 | 중성 Li 이동 모형의 입력; 용매 D와 혼용 금지 |
| δ_initial (nm) | 10^-3 | 수치 특이점 회피용 초기값, 물리 실측 아님 |

독립적으로 측정된 동일 화학계·온도·SOC에 대한 k_r, D_eff, A_eff, V̄_sei, E_r, E_D의 공분산 포함 세트: **not found**. 따라서 위 수치로 수명 예측을 확정하지 않는다. k_r c_e 또는 D_eff c_e와 A_eff의 곱이 전하 손실에 들어가므로 전체 셀 CE만으로 이들을 각각 식별하기 어렵다는 점은 식에서 직접 확인할 수 있다. 두께 자체를 알고 싶으면 독립 구조 분석, 리튬 재고를 알고 싶으면 전극 용량/반쪽셀 곡선 등의 데이터가 필요하다.

Manmi의 실험은 NMC92/5/3 양극과 흑연+8 wt% SiO_x 음극의 2032 코인셀, 25°C, 1 M LiPF6 EC:EMC=3:7 및 2 wt% VC로 이루어졌으며 C/20 초기 두 사이클과 후속 1C 사이클을 비교했다. 첫 사이클 손실 규모가 후속 대비 약 두 자릿수 차이였으나 기존 0D 모델은 그 차이를 충분히 설명하지 못했다. 위 조건 자체도 검증 실패 사례이지 권장 운전창이 아니다. https://doi.org/10.1149/1945-7111/ad8548

Pinson & Bazant (2013, JES 160 A243–A250)은 SEI 중심의 장기 용량 감소 모형을 제시했다. https://web.mit.edu/bazant/www/papers/pdf/Pinson_2012_JECS_capacity_fade.pdf
von Kolzenberg, Latz & Horstmann (2020, ChemSusChem 13, 3901–3910)은 반응/확산/이동의 지배영역 전환에 따라 시간 지수가 0~1 범위에서 달라지는 모형을 제안했다. https://doi.org/10.1002/cssc.202000867 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7496968/

**논쟁/한계:** sqrt(t)는 확산 제한 가정에서 유도되는 특수해이지 모든 데이터에 강제할 법칙이 아니다. Manmi의 논문은 기존 데이터에서 1/2 지수의 통계적 타당성에 대한 반론도 소개한다. 화성 직후 과도 손실, 고전류에 의한 리튬 석출, 복합 SEI/CEI, 균열·신생 면적·전해액 고갈·양극 열화를 하나의 두께로 모두 설명하지 않는다. 관련 검토: https://doi.org/10.1149/1945-7111/ad8548 ; https://doi.org/10.1002/cssc.202000867

### 2.6 초기 화성 전용 보정 — 제안, 검증 전 가설

초기 반응 가능 표면의 소모를 나타내는 유효 활성 상태 s∈[0,1]을 두고 첫 화성의 추가 비가역 손실을 분리하는 모델 후보를 둔다.

$$
\dot s=-k_{\rm act}(T,\eta,z)s,\qquad
j_{\rm form}=j_{\rm sei}+j_*s f(T,\eta,z)
$$

$$
\dot L=\frac{A_{\rm eff}j_{\rm form}+I_{\rm other,irr}}{3600}
$$

k_act: s^-1, j_*: A/m², f: 무차원 양수 함수, I_other,irr: A, L: 총 비가역 전하당량 Ah. s는 직접 측정된 피복률이 아니라 식별 가능한 경우에만 쓰는 잠재 변수다. j_form과 δ 사이의 질량수지는 SEI를 실제로 생성하는 부분만 사용하고 기타 반응을 두께로 환산하지 않는다. CE 시계열과 표준화 초기 용량으로 s 항의 필요성을 검정한다. s에 대한 독립 데이터가 없다면 더 단순한 첫 사이클 손실 회귀를 쓰고 물리 예측으로 과장하지 않는다.

이 추가항은 Manmi et al.의 실패 결과에서 도출한 **엔진 모델 후보**이지 그 논문이 검증한 공식이 아니다. https://doi.org/10.1149/1945-7111/ad8548 . 새 항의 검증 계수 및 보편적인 수명 향상 효과는 **not found**.

### 2.7 전극 이용 범위를 별도 상태로 — 용량과 수명의 역설

Cui 연구의 해석을 수용하려면 SEI 두께 외에 활성 Li 재고와 양·음극의 용량·이용범위 상태를 보존해야 한다. https://doi.org/10.1016/j.joule.2024.07.024

**제안:** Q_n, Q_p를 각각 사용 가능한 음극/양극의 전하당량 Ah, x_n,x_p를 Li 점유율(무차원)로 놓는다. 전극별 OCP U_n(x_n,T), U_p(x_p,T)를 반쪽셀 데이터로 적합한다.

$$
Q_{\rm Li}=Q_n x_n+Q_p x_p,\quad Q_{\rm Li}(t)=Q_{\rm Li,0}-L_{\rm Li}(t)
$$

$$
U_{\rm cell}=U_p(x_p,T)-U_n(x_n,T)
$$

이때 Q_Li는 해당 단순화에서의 두 전극 활성 재고를 전하단위로 표현한 것이다. 전해질·금속석출·비활성 재고가 중요한 경우 별도 저장항을 추가한다. 충전으로 양극의 Li 점유율은 감소하고 음극은 증가하며, 총 활성 재고는 부반응에 따라 변한다. 동일 풀셀 상·하한 전압에서도 양·음극의 상하한 점유율은 재고에 따라 달라질 수 있다.

공통 저율 시험 곡선의 전압에 대해 U_cell(Q)와 관측 V(Q)를 최소제곱 적합하되 전극 용량·재고 제약을 적용한다. 적합값 LLI/LAM을 독립 직접 측정값으로 승격하지 않는다. Weng의 DVA 방법: https://doi.org/10.3389/fenrg.2023.1087269 ; Cui의 분석 코드·반쪽셀 자료: https://github.com/cx26/formation-analysis

**가설/조건부 해석:** Cui는 빠른 화성의 초기 Li 소모에 따른 이용창 이동과 고온 화성의 계면 품질 개선을 구별했다. 그러므로 '초기 손실이 항상 나쁘다'와 '더 많은 Li 소모가 항상 좋다'를 모두 금지한다. 두 번째 주장 특히 위험하다. Mao의 석출 반례도 참조한다. https://doi.org/10.1016/j.joule.2024.07.024 ; https://doi.org/10.1016/j.jpowsour.2018.09.019

### 2.8 초기 저항, 전압곡선 및 관측 모델

표준 펄스에서

$$
R_\tau =\frac{|V(t_0+\tau)-V(t_0^-)|}{|I_{\rm pulse}-I_{\rm pre}|}\quad[\Omega]
$$

SOC 추정 방식, T, 기준 전류, 펄스 방향, τ(s), 휴지시간을 고정한다. Weng의 R_LS는 5% SOC의 10초 방전 펄스 저항으로, 1C 펄스였다. 해당 연구에서 R_LS가 수명과 음의 상관 r≈-0.84를 보였고, 실온 모델 테스트 오차 6.9% 대 평균 예측 13.3%였다. 이것은 특정 시험의 회귀 오차이며 전체 화학계에 대한 검증 수치가 아니다. https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf

Rhyu의 화성-only 특징은 마지막 방전 단계 B의 Q^B(V) 차이이다. 외부 fold 1 예:

$$
f_1=Q^B(3.57\,{\rm V})-Q^B(3.60\,{\rm V}),\qquad
f_2=Q^B(3.60\,{\rm V})-Q^B(3.66\,{\rm V}).
$$

각 단위 Ah. 다른 fold에서 선택 전압 경계가 달랐다. 이 값은 해당 셀 곡선의 특징이고 제조사가 요구하는 전압 제어값이 아니다. 동일 방전 단계와 전류·온도 이력에서만 비교한다. https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf (Table 4)

R_LS는 별도 검사 비용과 SOC 정확도를 요구할 수 있고, Rhyu는 다른 화성 온도 비교 시 그 단독 사용에 한계가 있다고 지적했다. 그러므로 pre-grade에 존재하는 측정 항목으로만 feature를 만들며, 시험을 추가하면 그 시간·전력을 장부에 넣는다. https://doi.org/10.1016/j.joule.2025.101884

## 3. 장기 열화 및 수명 확률 모델

### 3.1 수명과 시험 정의 — 확립/관행

$$
SOH_Q(n)=Q_{\rm dis}(n;\pi_{\rm use})/Q_{0,\rm ref},\quad
N_\rho=\inf\{n:SOH_Q(n)\le \rho\}
$$

n: 사이클 수, ρ: 무차원 임계치(시험 계획에서 정함), π_use: 사용/열화 시험의 온도·전압창·전류·휴지·SOC·압력·진단주기. Q_dis와 Q0,ref는 동일 시험법의 Ah. 예를 들어 Cui는 80% 용량, Weng은 70% 용량 시점을 주요 수명 기준으로 사용한다. 수치 자체를 직접 비교하지 않는다. https://www.sciencedirect.com/science/article/abs/pii/S2542435124003532 ; https://doi.org/10.1016/j.joule.2021.09.015

추가 평가량(제안):

$$
E_{\rm life,out}=\sum_{n=1}^{N_\rho}E_{d,n},\quad
N_{\rm EFC,d}=\frac{\sum_n Q_{d,n}}{Q_{0,\rm ref}},\quad
N_{\rm EFC,abs}=\frac{\sum_n(Q_{c,n}+Q_{d,n})}{2Q_{0,\rm ref}}
$$

단위 Wh/셀, 무차원 등가 완전 사이클. 두 EFC 정의는 다를 수 있어 이름과 분모를 보존한다. 논문에 다른 EFC 정의가 있으면 그대로 재현하는 별도 필드를 둔다. 실제 절대 방전용량/출력과 retention을 동시에 평가해야 초기 용량을 낮춘 셀이 수명 사이클 수만으로 부당하게 승리하지 않는다. IEC 성능 및 수명 시험 범위: https://webstore.iec.ch/en/publication/28965

### 3.2 가장 작은 장기 열화 후보 — 제안

기준 시험 조건이 하나인 경우 우선 단순한 비음수 열화식과 잔차 확률 모형부터 검증한다. 화성 후 상태 h에 초기 용량, LLI, R_LS, 전극 이용 범위 및 초기 손실 특징을 담는다.

$$
Q_{\rm ref}(t,n)=\max(0,Q_{0,\rm ref}-a(h,\pi)\big[(t+t_0)^\beta-t_0^\beta\big]-b(h,\pi)n-c(h,\pi)(n-n_k)_+^p)
$$

t: 화성 이후 경과일; t_0>0: 유효 시프트 일; n: 누적 사이클 수; n_k: knee 사이클; p,β: 무차원 지수; a: Ah/day^β, b: Ah/cycle, c: Ah/cycle^p. 계수는 비음수 제약을 사용하고 데이터에 정당화될 때만 knee 항을 활성화한다. (x)_+=max(0,x). Q_ref의 절단은 수치 표현이며 용량 0 도달 시 모델의 상태 종료 이벤트도 기록한다.

이 식은 달력 열화/사이클 열화/가속 열화의 경험적 분리 후보이다. 실제 달력/사이클 열화가 단순 가산된다는 보편적 주장이나 knee를 초기 특징으로 정확히 예측할 수 있다는 주장이 아니다. t와 n이 단일 정속 사이클 시험에서 거의 공선성이므로 달력 항과 사이클 항을 독립 식별하려면 서로 다른 휴지·사용률 또는 별도 저장 실험이 필요하다. 식별되지 않으면 하나를 제거한다.

SEI의 시간 의존에 관한 근거: Pinson & Bazant (2013) https://web.mit.edu/bazant/www/papers/pdf/Pinson_2012_JECS_capacity_fade.pdf ; von Kolzenberg et al. (2020) https://doi.org/10.1002/cssc.202000867 ; 실제 knee 및 열화 궤적: https://doi.org/10.1016/j.joule.2021.09.015 ; https://doi.org/10.1016/j.joule.2024.07.024

사용 조건별 변화 계수(예: Arrhenius 온도 보정, SOC·전류 의존)는 서로 다른 열화 온도·사용시험을 통해 별도로 추정해야 한다. 모든 온도·SOC를 포괄하는 이 데이터용 독립 파라미터 세트 및 물리적 knee 예측기: **not found**.

### 3.3 수명 분포는 평균 하나로 표현하지 않는다 — 제안

$$
\log N_i=\beta_0+\boldsymbol\beta^\top\phi(\theta_i,\mathbf m_i,\hat{\mathbf h}_i,\pi_i)+u_{\rm lot(i)}+\epsilon_i
$$

$$
u_{\rm lot}\sim{\cal N}(0,\sigma_{\rm lot}^2),\quad \epsilon_i\sim{\cal N}(0,\sigma_{\rm cell}^2)
$$

θ_i: 화성 레시피 입력, m_i: 등급 판정 전 관측, ĥ_i: 축약 물리 상태 추정, π_i: 고정 미래 시험 조건, φ: 사전에 고정한 특징 함수. log N의 μ,σ는 사이클 수의 자연로그 척도에서 무차원이다. lognormal 후보의 생존 함수·분위수는

$$
S(n)=1-\Phi((\ln n-\mu)/\sigma),\quad
N_p=\exp(\mu+\sigma\Phi^{-1}(p)).
$$

lot 효과와 cell 효과를 합성할 경우 조건부/주변 분산을 구별한다. 정규·로그정규·Weibull 가정 중 held-out calibration을 통과한 모델을 선택하며 특정 분포가 배터리 수명에 보편적으로 참이라고 주장하지 않는다. Weibull 대안 S(n)=exp[-(n/λ)^k]에서 λ는 사이클 척도, k는 무차원 형상 계수이다.

시험 종료까지 EOL 미도달 데이터는 우측 검열로 취급하여 사건 지표 d_i를 넣는다.

$$
\ell=\sum_i[d_i\log f_N(n_i)+(1-d_i)\log S(n_i)].
$$

단락, 탭 파손, 팽창 등은 원인 분류가 가능한 경우 별도 실패 사건 또는 경쟁위험으로 관리한다. 이를 모두 무작위 검열로 치환하지 않는다. 원인 정보가 없으면 민감도 분석을 한다. 위 식은 일반 확률 모형의 정의를 적용한 제안이며, 지정 데이터의 수명분포 검증 결과는 아직 없음. 근거가 되는 개별 셀 변동 및 배제 문제: https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf ; https://github.com/cx26/formation-analysis ; https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf

## 4. 실제 발표된 화성시간 및 수명 결과 비교

동일 온도·조성·전압창·종료 기준인 연구 내 비교만 직접 효과량으로 쓴다. 다른 논문의 수명 사이클은 단위가 같아도 물리 시험이 같지 않다.

| 저자/연도/학술지 | 화학계·시험 경계 | 화성시간/조건 | 후속 시험·효과 | 적용 한계와 URL |
|---|---|---|---|---|
| An, Li, Du, Daniel & Wood (2017), J. Power Sources 342, 846–852 | NMC532/흑연, EC:DEC의 1.2 M LiPF6, 파우치 | 기준 대비 약 3배 단축; 절대 시간은 본 조사에서 원문 근거 not found | 1,300 사이클 비교에서 잔존 용량 및 임피던스 개선 | 조건별 시간·효과의 보편화 금지. https://doi.org/10.1016/j.jpowsour.2017.01.011 ; https://doi.org/10.1016/j.jpowsour.2017.03.071 ; https://www.ornl.gov/publication/fast-formation-cycling-lithium-ion-batteries |
| Mao, An, Meyer, Li, Wood, Ruther & Wood (2018), J. Power Sources 402, 107–115 | NMC811/흑연, 첨가제 없는 표준 전해질 | 다섯 조건 10–86 h; 26–30 h 중간 구간 우세 | 10 h 조건에서 Li 석출과 더 큰 열화. 과도한 시간도 이점 보장 안 함 | 같은 제조법에서의 최적점이다. 온도·세부 시험 전 범위 not found. https://doi.org/10.1016/j.jpowsour.2018.09.019 ; https://www.sciencedirect.com/science/article/pii/S037877531830990X |
| Weng, Mohtat, Attia, Sulzer, Lee, Less & Stefanopoulou (2021), Joule 5, 2971–2992 | NMC111/흑연, 2.36 Ah 명목 파우치, 최초 40셀 | 실온 화성 56→14 h, 진단 시간 제외 | 실온·45°C, 3.0–4.2 V, 1C/1C, CV 10 mA 종료, 70% EOL: 빠른 군 100 사이클 이상 증가 | 후속 고온 팽창 반례, 탭 결함 제외 이력 필요. https://doi.org/10.1016/j.joule.2021.09.015 ; https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf ; https://batterycontrolgroup.engin.umich.edu/software-data |
| Cui, Kang, Wang, Rose, Lian, Geslin, Torrisi, Bazant, Sun & Chueh (2024), Joule 8, 3072–3087 | SC-NMC532/인조흑연; 1 M LiPF6 EC/EMC/DMC=1:1:1, 2 wt% VC | 62 레시피, 186셀; 첫 2단 CC의 고전류 및 55°C 조건 비교. 기준 C/20·40°C. 24 h 전처리 제외한 전체 시간 수치 범위 not found | 30°C, 3–4.4 V, 1C 충전 CV 종료 C/20, 3C/4 방전, 80% EOL; 약 400–1300 사이클; 높은 첫 충전전류 평균 50%/최대 70% 증가 | 수명 향상과 초기 손실 및 전극 이용창 이동은 해당 조성과 시험에 한정. https://doi.org/10.1016/j.joule.2024.07.024 ; https://www.sciencedirect.com/science/article/abs/pii/S2542435124003532 |
| Manmi, Tuchel, Kendrick & Brosa Planella (2024), JES 171, 100530 | NMC92/5/3, 흑연+SiOx 코인셀 | 6 h 휴지 및 초기 두 C/20 사이클; 후속 세 1C 사이클 비교 | 초기 CE 손실의 규모를 기존 0D 모형이 설명 못 함; 장기 수명 효과는 not found | 모델 반증 시험용. https://doi.org/10.1149/1945-7111/ad8548 |
| Rhyu, Schaeffer, Li, Cui, Chueh, Bazant & Braatz (2025), Joule 9, 101884 | Cui 데이터 재분석(독립 신규 셀 시험 아님) | 마지막 화성 방전 Q(V) 두 특징 | 프로토콜별 외부 검증 평균 9.87% 수명 예측 오차 | 수명점 예측 성과로서, 모든 위험과 분포 검증 결과는 아님. https://doi.org/10.1016/j.joule.2025.101884 ; https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf |

보충: RSC 화성 종합 리뷰는 5 Ah 파우치의 특정 단일 사이클 고속 방식에서 1시간 미만, 1000사이클 비교 성능 사례를 소개한다. 원 논문의 세부 데이터·라이선스·시험 레시피를 이번 조사에서 독립적으로 완전히 확인하지 못했으므로 모델의 검증된 1시간 운전창으로 채택하지 않는다. https://doi.org/10.1039/D3EE03559J

### 4.1 시간 해석의 함정

Weng 사례에서 시간 단축률은 (56−14)/56=75%, 해당 화성 레시피만 점유하고 다른 병목이 전혀 없는 가상 채널 처리능력 비는 56/14=4이다. 이는 본 보고서의 산술적 유도이지 실제 공장 전체 처리량 4배를 검증한 결과가 아니다. 실제 채널점유에는 검사와 휴지가, 총 리드타임에는 대기·재작업이 들어간다. https://doi.org/10.1016/j.joule.2021.09.015

Cui의 프로토콜은 첫 충전 이전 24 h 1.5 V 유지, 첫 2단 충전, 상한 정전압 유지, 검증 사이클, 말기 방전 유지, 가스 제거 및 후속 휴지를 포함한다. 화성시간 그래프는 24 h 유지 구간을 제외한다. 따라서 논문에서 직접 비교한 t_recipe와 공장의 t_gate를 같은 값으로 놓지 않는다. https://www.sciencedirect.com/science/article/pii/S2542435124003532

### 4.2 초기 품질 지표와 수명이 같은 방향일 필요가 없는 실측 사례

Weng 논문 Table 1의 대표 그룹 평균(기준→빠른 화성):

| 지표 | 기준 | 빠른 화성 | 해석 제한 |
|---|---:|---:|---|
| 화성 말기 방전용량 (mAh) | 2370 | 2362 | 초기 용량은 작게 감소 |
| Q_c−Q_d (mAh) | 346 | 369 | 사용한 정의의 초기 비가역 손실 증가 |
| 화성 효율 CE_f (%) | 87.3 | 86.5 | 공통 종점 기준의 CE_f |
| 저SOC 10 s 저항, 실온 (mΩ) | 139.7 | 130.0 | 시험 온도/SOC/펄스 고정 |
| 저SOC 10 s 저항, 45°C (mΩ) | 48.7 | 43.8 | 고온과 실온 값을 혼합하지 않음 |

출처: https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf (Table 1).

이 초기 손실·저항의 변화는 수명 개선과 같이 관찰되었다. 그러나 같은 논문의 고온 열화 시험에서 종료 시 빠른 화성군 9/10, 기준군 2/10에서 육안 팽창이 보고되었다(논문에 기록된 관측 분모 그대로). 저SOC 저항은 이 팽창을 신뢰성 있게 예측하지 못했다. 논문 실험절에는 탭 용접 문제로 기준 45°C 군에서 한 셀을 제외했다는 설명도 있어 데이터별 유효 모집단/팽창 분모를 별도 검증해야 한다. 이를 39셀과 40셀 중 하나로 일괄 수정하지 않는다. https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf

**판정:** 같은 절대 초기 용량·출력·안전 합격 기준을 적용하지 않은 '수명 증가'는 화성 공정 개선의 충분조건이 아니다.

## 5. 공개 데이터 출처, 측정 변수, 라이선스 감사

### 5.1 데이터 A: Battery Data Commons → TRI 원본

Battery Data Commons는 원자료 저장소가 아니라 외부 배터리 데이터의 메타데이터 레지스트리다. 성능 카테고리에서 bdc_000026, Battery Formation and Electrode Utilization Dataset를 확인했다. https://batterydatacommons.org/find-data/?category=performance ; https://batterydatacommons.org/about/

원본: https://data.matr.io/8/ . 이 랜딩 페이지를 실제 열어 제목, 저자, 측정자료 설명, 버전, 라이선스를 확인했다.

| 항목 | 감사 결과 |
|---|---|
| 제공기관 | Toyota Research Institute 자료 페이지; 논문 저자는 Cui et al. (2024) |
| 실험 설계 | 186셀, 62 프로토콜, 조건당 3셀 계획 |
| 현행 공개 버전 | 2025-03-03 업로드, 이전 2024-07-31 버전도 명시 |
| 라이선스 | **CC BY-NC 4.0** — 원본 페이지에 명시: https://creativecommons.org/licenses/by-nc/4.0/ |
| 측정자료 | 화성 원시자료; BEEP으로 정리된 열화 사이클 보간자료 및 요약 |
| 코드/보조 데이터 | https://github.com/cx26/formation-analysis |
| 재분석 자료 | Rhyu et al. 코드/가공자료 https://doi.org/10.5281/zenodo.14916092 ; https://zenodo.org/records/14916092 |
| 전체 모집단 보존 | GitHub README는 단락·탭 파손 등으로 실패한 일부 셀이 공유 데이터에서 제외되었다고 명시 |
| Rhyu 유효 수명 표본 | EOL에 정상 도달한 178셀을 사용, 나머지 8셀의 개별 사유·원시 레코드 전체는 not found |
| 파일 감사 수준 | 랜딩 페이지 및 논문·코드 README 확인. 대용량 원본 ZIP을 내려받아 모든 셀·열 헤더·단위·checksum을 대조하지는 못했음 |
| 실제 센서 온도 채널 | 레시피 온도와 시험 환경은 확인. 셀 내부/표면 온도 시계열의 모든 파일 내 존재 여부 not found |
| 안전/수율 원자료 | 모든 투입 셀의 단락·가스·독립 안전시험·합격 분모 및 공장 grid meter 로그 not found |
| 보조 코드 라이선스 | 원 저장소 README/최상위 파일 목록에서 명시적 라이선스 not found; 데이터 CC 라이선스를 코드에 자동 확장하지 않음 |

출처: https://data.matr.io/8/ ; https://www.sciencedirect.com/science/article/abs/pii/S2542435124003532 ; https://github.com/cx26/formation-analysis ; https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf ; https://zenodo.org/records/14916092

확인한 6개 레시피 입력은 첫 충전의 CC1/CC2, 전환전압, 검증 사이클 수, 화성 온도, 후속 OCV 휴지시간이다. 코드 README에서 화성·열화·진단 요약, 저항, DVA 전극 지표, 프로토콜 입력, 수명, 반쪽셀 곡선 자료의 존재를 확인했다. 논문은 열화 시험 중 저율 용량과 HPPC도 명시한다. https://github.com/cx26/formation-analysis ; https://doi.org/10.1016/j.joule.2024.07.024

**라이선스 판정:** 비상업적 연구 재현용 사용을 우선하며, 상용 시뮬레이터의 훈련/제품 배포에 대한 허가가 자동으로 주어졌다고 가정하지 않는다. CC BY-NC 4.0의 조건과 실제 사용 목적을 확인하고 필요한 경우 권리자 허가를 받는다. 공개 다운로드 가능성과 무제한 상업적 사용은 동일하지 않다. https://creativecommons.org/licenses/by-nc/4.0/

### 5.2 데이터 B: Sandia RAIICE → University of Michigan fast formation

사용자가 제시한 Sandia 카탈로그:
https://www.sandia.gov/raiice/2026/09/29/battery-test-data-fast-formation-study/

Sandia의 검색 색인에 게시일 2026-09-29, 자료 갱신일 2021-09-24, University of Michigan 제공 및 README 포함이 나타난다. 따라서 이를 2026년 신규 독립 셀 실험이라고 세면 안 된다. Sandia 페이지 직접 열기는 cache miss였고 실제 다운로드 링크 목적지는 그 페이지에서 독립 확인하지 못했다. 동일 제목의 연구팀 원본 DOI와 공식 연구실 페이지, Joule 논문에서 자료의 출처를 교차 확인했다.

- 데이터 DOI: https://doi.org/10.7302/pa3f-4w30
- 원본 랜딩: https://deepblue.lib.umich.edu/data/concern/data_sets/b2773w109
- 공식 연구실 데이터 안내: https://batterycontrolgroup.engin.umich.edu/software-data
- 저자 코드: https://github.com/wengandrew/fast-formation
- 저자 코드 DOI: https://doi.org/10.5281/zenodo.5525258
- 연구 논문: https://doi.org/10.1016/j.joule.2021.09.015
- 저자 공개 논문: https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf

| 항목 | 감사 결과 |
|---|---|
| 제공기관 | University of Michigan, Sandia는 발견 카탈로그 |
| 셀 및 프로토콜 | NMC111/흑연, 명목 2.36 Ah, 계획 40셀, 화성 2종, 열화온도 2군 |
| 시험 종료 | 연구실 안내에는 초기 용량 50% 미만까지 시험한 것으로 설명. 논문의 주 수명 지표는 70% 도달 사이클 |
| 측정자료 | Maccor 사이클러, Voltaiq 내보내기 CSV: 화성·열화 시계열, 가공 특징, 추가 코인셀 자료 |
| 전압/전류/시간 및 용량 | 논문 및 연구실 설명으로 확인; HPPC와 저율 RPT 포함 |
| 온도 | 실온/고온 군과 온도 계측 조건 확인. 모든 원시 파일에 셀 실측 온도가 포함되었는지는 not found |
| 등급전 진단 | Q_ch/Q_dis, CE, OCV decay, R_LS 등의 계산 가능성이 논문에 명시 |
| 가스/두께 | 논문에서 일부 팽창·두께 관측 보고; 셀 전체 원시 측정 테이블 및 동일 종료 상태에서의 반복 안전시험 not found |
| 데이터 라이선스 | **not found**. Deep Blue 직접 열기 403 및 DOI 리디렉션 실패; 이번 조사에서 법적 라이선스 문구 독립 확인 불가 |
| 코드 라이선스 | 공개 README는 raw data가 저장소에 없고 DOI에서 받도록 안내. 코드 별도 라이선스 not found |
| 전체 파일 수준 검증 | Sandia 원본 링크/README 및 Deep Blue ZIP 직접 검사 not found; 파일별 헤더·단위·누락셀·checksum 미검사 |
| 용도 | 독립 화학계·온도 도메인 진단/전이 검증용; 미확인 라이선스는 재배포/훈련에 사용하기 전 해소 |

출처: 위 DOI 및 연구실/논문/코드 URL, Sandia RAIICE 카탈로그 https://www.sandia.gov/raiice/raiice-cycle-3-energy-lifecycle-dataset-catalog/

이 자료는 레시피 2개로만 구성되어 있어 다양한 미관측 레시피를 학습하기에는 구조적 한계가 있다. 한 레시피로 학습하여 다른 레시피 하나를 테스트할 수는 있으나 두 점으로 비선형 레시피 반응면이나 희귀 안전사건 확률을 검증할 수 없다. 외부 자료와 합칠 때 70%/80% 수명 임계치를 그대로 혼합하지 않고 시험곡선에서 공통 정의를 재산출한다(제안).

### 5.3 동일 데이터의 중복과 독립성

Rhyu (2025)는 Cui (2024) 데이터를 사용한다. 따라서 새로운 186셀 독립 복제가 아니다. Weng 원자료를 사용하는 다른 재분석도 별도 독립 실험으로 세지 않는다. https://doi.org/10.1016/j.joule.2025.101884 ; https://doi.org/10.1016/j.joule.2021.09.015

자료 다운로드 후 아래 manifest를 필수로 저장한다(제안): source_url, source_version, retrieved_at, license_spdx 또는 license_text_url, permission_status, sha256, cell_id, protocol_id, lot_id, chemistry_id, temperature_source, unit, timestamp, clock-reset rules, expected_population, excluded_cells, missing_cells, failure_cause, source_file. 연구 자료의 원본과 파생 특징은 다른 식별자를 갖는다. 원시 컬럼 명칭을 확인하지 않고 가상의 CSV 스키마가 실재한다고 주장하지 않는다.

### 5.4 검색했으나 근거 부족한 항목

| 요구 근거 | 결과 |
|---|---|
| 개별 셀의 전력계 AC/HVAC/회생 전력과 수명까지 같은 ID로 묶은 공개 자료 | not found |
| 동일 화성 프로토콜을 여러 제조사가 독립 재현하고 전극 화학 및 시험을 통제한 대규모 공개 자료 | not found |
| 지정 자료에서 SEI의 초기 두께·조성·면적·물성·전극 이용창의 독립 실측 전수 데이터 | not found |
| 동일 초기 품질/동일 안전 기준까지 만족하는 상업 공장의 총 화성 시간-수명 비교 | not found |
| Sandia/Deep Blue 원본 자료의 명시 라이선스 | not found |
| 두 데이터의 전체 원본 파일과 모든 컬럼·checksum 확인 | not found (다운로드/전수검사 미수행) |
| 외삽 가능한 보편 수명 계수 및 안전한 최대 C-rate·최고 온도 | not found |
| 화성 데이터만으로 abuse 시험 결과와 현장 위험을 입증한 보정된 확률 모델 | not found |

## 6. 선정 프로토콜 학습 및 미관측 프로토콜 블라인드 수명 분포 검증

**중요:** 이 절은 실행 가능한 사전등록 시험계획이다. 이번 조사는 공개 논문·데이터 명세·라이선스 검토이며 실제 원본 다운로드, 독자 학습, 블라인드 추론 수치 생성은 수행하지 않았다. 실제 TAKT 모델 성능·95% 예측구간 coverage 및 공장 수율에 대한 결과는 **not found**. 문헌의 9.87%를 우리 모델의 달성값으로 복제해 쓰지 않는다.

### 6.1 예측시점 2종을 분리

P0: 레시피 적용 전. θ, 화학/lot/설계, 예정 사용 프로파일만 사용할 수 있다. 이 단계는 아직 존재하지 않는 m(측정값)을 물리 예측 m̂로 생성해야 한다. m̂의 불확실성까지 수명 분포에 전파한다.

P1: 레시피 종료 또는 등급 판정 직전. 실제 화성 계측 및 이미 완료된 진단만 사용할 수 있다. 향후 열화 사이클의 용량/저항과 EOL은 절대 입력에 넣지 않는다. 예를 들어 P1의 시간이 마지막 방전 종료라면 그 이후 HPPC/OCV 휴지 데이터도 금지한다. 별도 시험을 허용한 P1+ 모델을 만들면 진단 비용을 기록한다.

참고: Weng의 BOL 진단 모델 https://doi.org/10.1016/j.joule.2021.09.015 ; Rhyu의 formation-only 모델 https://doi.org/10.1016/j.joule.2025.101884

### 6.2 데이터 분리 절차

1. 데이터 A에서 프로토콜 테이블과 셀별 상태/원시 시계열, 수명 레이블을 별도 저장소로 정규화한다. 단락 및 미도달, missing을 반드시 구분한다.
2. 모든 셀을 protocol_id로 그룹화한다. 같은 프로토콜의 세 반복 셀을 학습/시험에 흩어놓지 않는다.
3. 제안 고정 블라인드 시험: 62개 프로토콜 ID의 메타데이터만 가지고 레시피 특성의 균형을 고려해 개발 50개, 봉인 시험 12개를 정한다(숫자는 설계안이며 연구 결과 아님). 개발에서는 그룹 기반 nested CV를 적용한다. 시험 분할·시드·레이블 해시를 봉인한다.
4. 추가 재현 시험: Rhyu 방식에 따라 62개 프로토콜을 다섯 외부 fold로 분리하고 내부 검증을 수행한다. 원 연구는 178 정상 EOL 도달 셀을 이용했다. 이 결과와 동일한 모집단/레이블 정의로 재현 실험을 따로 만들고, 안전 사건을 포함하는 실제 판단은 별도 시험으로 한다. https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf
5. 스트레스 테스트: 높은 전류군 전부 제외, 가장 높은 화성온도군 전부 제외, 장시간 휴지군 제외 등 레시피 방향별 hold-out을 만든다. 중간 보간과 외삽을 구별한다. 테스트에 레시피가 없는 화학계는 OOD로 태깅한다.
6. 데이터 B는 라이선스 및 원자료 확보를 전제로 별도 외부 검증을 실시한다. 두 레시피만으로 전체 반응면 검증이 되지 않음을 명시한다. 시험온도별 층화, 공통 EOL 정의 및 별도 원문 EOL 정의의 재현을 수행한다.
7. 보유자가 TEST 레이블을 봉인하고 모델은 셀별 예측분포, 그룹별 분포, 신뢰 상태, 모델 SHA, feature schema, 랜덤 seed를 먼저 제출한다. 그 다음 레이블 공개 및 일회 판정. 같은 TEST로 여러 번 개선 후 '블라인드'라고 부르지 않는다.

실제 분할 대상 ID 목록은 원자료 입수/정규화 전 **not found**. 분할 방법을 지정했지만 수행된 분할이라고 주장하지 않는다.

### 6.3 비교할 모델 및 독립 계측

| 모델 | 입력 | 역할 |
|---|---|---|
| M0 | 학습 셀의 평균/중앙 수명 또는 경험 분포 | 무조건 기준 |
| M1 | 화성시간만 | 시간-수명 단조 가정의 반증 기준 |
| M2 | 6개 레시피 조건 및 소재·설계 | 레시피 기반 사전 예측 |
| M3 | 초기 용량·CE·Q_irr, 가능하면 R_LS | 일반 BOL 진단 |
| M4 | Q(V) 두 특징 또는 학습 내에서 선택한 곡선 특징 | formation-only 예측 기준 |
| M5 | 레시피+물리 상태 LLI/이용창/온도/SEI+관측+불확실성 | 최종 하이브리드 후보 |
| M6 | 허용된 검사 후 추가 데이터 | 추가 검사 시간·전력 대비 예측 이득 |

근거: M2/M4 비교는 Rhyu et al. https://doi.org/10.1016/j.joule.2025.101884 ; M3는 Weng et al. https://doi.org/10.1016/j.joule.2021.09.015 ; M5의 상태 선택은 Cui 및 Manmi https://doi.org/10.1016/j.joule.2024.07.024 ; https://doi.org/10.1149/1945-7111/ad8548 . 모델 번호와 기준은 본 보고서 제안.

M4 특징의 경계나 미분 smoothing을 시험 fold에서 선정하지 않는다. 표준화, 결측 보간, 하이퍼파라미터, 분포 family, 임계치 선택도 학습 fold 내부에서만 수행한다. 물리 계수는 가능한 독립 시험(열, 펄스, 반쪽셀, 저율 용량, SEI 실측)으로 먼저 고정하고 장기 수명으로 모든 계수를 역추정하지 않는다. 서로 다른 계수 조합이 같은 V/Q를 만들면 식별 실패로 남긴다.

### 6.4 평가량과 통계 계약

셀 i의 실측 수명 N_i, 점 예측 N̂_i, 검증 셀 수 m.

$$
MAE=\frac1m\sum_i|\hat N_i-N_i|,\quad
RMSE=\sqrt{\frac1m\sum_i(\hat N_i-N_i)^2}
$$

$$
MAPE=\frac{100}{m}\sum_i\left|\frac{\hat N_i-N_i}{N_i}\right|.
$$

MAE/RMSE는 사이클, MAPE는 %. N_i=0 또는 검열 표본에서는 MAPE를 그대로 쓰지 않는다. 모든 프로토콜을 균등 평가하는 경우 먼저 그룹별 지표를 계산하고 그룹 수로 나눈 macro-average와 전체 셀 micro-average를 함께 보고한다.

수명 분포 검증 제안:

$$
\mathrm{Coverage}_{1-\alpha}=\frac1m\sum_i{\bf1}(l_i\le N_i\le u_i),\quad
\mathrm{Width}=\frac1m\sum_i(u_i-l_i)
$$

$$
CRPS(F_i,N_i)=\int_{-\infty}^{\infty}(F_i(z)-{\bf1}\{z\ge N_i\})^2 dz.
$$

[l_i,u_i]는 사전에 고정한 예측구간이며 coverage는 무차원, width와 CRPS는 사이클. CRPS는 완전 사건 관측에서 계산한다. 검열을 포함할 경우 적절한 검열 보정이나 생존 likelihood를 사용하고 단순 탈락시키지 않는다. 희귀 실패 여부는 별도 Brier score 및 사건 확률 calibration을 보고한다. 동일 프로토콜의 반복 셀은 독립 프로토콜 수를 늘리지 않으므로 프로토콜/lot 단위 bootstrap 또는 계층 모형을 사용한다.

예측 분포 비교: 각 프로토콜의 평균/중앙값, 하위 수명 분위수, 예측 분포의 구간 폭, 실제 반복 셀의 분산을 보고한다. 세 반복 셀로 극단 하위 분위수를 정밀 실측했다고 주장하지 않는다. 목표 coverage 예로 90% 구간을 사전등록하고 표본이 작으면 불확실성 구간도 보고한다(90%는 설계안).

문헌 기준: Rhyu의 protocol-wise 검증 결과 https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf ; Weng의 수명 변동·가스 이슈 https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf . 위 평가식은 본 보고서의 명시적인 정의다.

### 6.5 동일 품질·안전에서만 개선 채택

생산 조건 A(기준), B(후보). 같은 lot/설계, 동일한 표준 성능시험 및 안전 사양을 적용한다. 제조 공정 비교의 샘플 배정은 무작위화·블로킹하고 시뮬레이션에서는 동일 난수 시드/셀별 잠재 변동을 사용한다. 실제 셀을 물리적으로 똑같은 난수 시드로 재제조할 수 있다는 뜻은 아니다.

**제안 품질 게이트:** 절대 Q0,ref≥Q_min, E0≥E_min, R0≤R_max(지정 SOC/온도에서), OCV decay≤D_max, 가스/팽창≤G_max, 누설/절연/단락 검사, 제조사 전류·전압·온도 운전한계 준수. 통과 후 수명 분포의 하한, 절대 수명 에너지, 수율 및 분포를 비교한다. 모든 임계치는 사전 제품 요구사항으로 지정하며 문헌에서 임의 숫자를 가져오지 않는다.

IEC 62660-1:2018은 차량 구동용 셀 성능·수명 시험, IEC 62660-2:2018은 신뢰성/abuse, IEC 62660-3:2022는 안전 요구사항을 다룬다. 공식 범위 확인: https://webstore.iec.ch/en/publication/28965 ; https://webstore.iec.ch/en/publication/27387 ; https://webstore.iec.ch/en/publication/65084 . 이번 조사에서 유료 전체 규정 및 구체 합격 수치 검토는 **not found**. 이 모델로 IEC 적합성을 인증하지 않는다.

제안 수명 비열등성 및 위험 판정(예시 형태, 마진은 품질 담당자가 사전 확정):

$$
\operatorname{LCB}_{1-\alpha}[\mu_{N,B}-\mu_{N,A}]\ge -\Delta_N
$$

$$
\operatorname{LCB}_{1-\alpha}[q_{p,B}-q_{p,A}]\ge -\Delta_q,\quad
\operatorname{UCB}_{1-\alpha}[p_{\rm fail,B}-p_{\rm fail,A}]\le\Delta_f
$$

$$
\operatorname{LCB}_{1-\alpha}[Y_B-Y_A]\ge-\Delta_Y.
$$

μ_N: 목표 시험의 평균 수명(사이클); q_p: 하위 p 분위수; p_fail: 사전 정의한 위험사건 확률; Y: 전체 투입 셀 중 합격 비율; LCB/UCB: 단측 신뢰한계. Δ_N,Δ_q: 사이클; Δ_f,Δ_Y: 확률 차이. 위험 허용도는 제품 승인 기준에 맞추며, 필요한 절대 안전 요구사항을 통과하지 못하면 차이의 신뢰한계와 무관하게 거절한다. 표본이 작아 판단 불가하면 보류한다.

그 다음 비용/효율을 계산한다.

$$
C_{\rm good}=\frac{C_{\rm electricity}+C_{\rm capital}+C_{\rm labor}+C_{\rm material}+C_{\rm rework}+C_{\rm disposal}}{N_{\rm accepted}}
$$

$$
E_{\rm good}=E_{\rm grid,all}/N_{\rm accepted},\quad
H_{\rm good}=H_{\rm channel,all}/N_{\rm accepted},\quad
TH=N_{\rm accepted}/t_{\rm plant}
$$

원/합격 셀, Wh/합격 셀, channel-hour/합격 셀, 셀/h. 분모가 0이면 개선으로 판정하지 않고 undefined 또는 실패 상태. 실패·재작업·검사 및 미결 셀에도 들어간 자원비용은 분자에 남긴다. 아직 화성이 끝나지 않은 셀을 horizon 끝에서 비용/수율에서 지워 유리하게 만들지 않는다. 대기/미결은 별도 기록하고 공통 완료조건 또는 종료 정산 규칙으로 비교한다. (제안)

**거절 규칙:** (i) 초기 용량 저하로 retention 분모만 낮아졌을 때, (ii) 미합격/미결 셀을 제거했을 때만 비용이 줄 때, (iii) 안전시험을 건너뛰거나 팽창/석출 악화를 숨길 때, (iv) 별도 진단 시간을 제외할 때만 시간 우위가 남을 때, (v) 같은 사용조건에서 재평가하자 수명/수율 이점이 사라질 때, (vi) 라이선스 미해결·미계측 외삽이 근거일 때 채택하지 않는다.

직접 반례: Mao의 너무 짧은 화성 및 Weng의 고온 팽창. https://doi.org/10.1016/j.jpowsour.2018.09.019 ; https://doi.org/10.1016/j.joule.2021.09.015

## 7. TAKT 공통 물리 엔진 및 이산 공정 구현안

### 7.1 인터페이스와 상태 소유

**제안 모델 ID:** battery.formation.hybrid.v1 (이름 임의 선택, 아직 코드 없음).

| 계층 | 읽는 값 | 쓰는 값 | 검증 |
|---|---|---|---|
| RecipeEventAdapter | stage, I/V/T 제어, 종료조건, 자원 요구 | step transitions, channel release | 실험 레시피 이벤트 replay |
| UtilityLedger | 실제 V/I/t 및 설비 AC 측정 | Q_c/Q_d, E_c/E_d, grid energy, 자원시간 | 적분·전력계 대조 |
| ElectroThermal | 초기 SOC/전극 상태, OCP/RC/thermal | V,T, z, polarization | 독립 펄스·온도·곡선 |
| FormationState | 위 상태, SEI/비가역 반응 | δ, LLI, Q_n/Q_p, 위험 플래그 | 초기 Q, CE, DVA 및 잔차 |
| DiagnosticAdapter | 현재까지 관측만 | ICE, Q(V) features, R_LS, measurement error | 등급전 timestamp 검사 |
| LifetimePredictor | recipe/상태/관측, 미래 사용 프로파일 | 수명분포 및 OOD 상태 | 블라인드 프로토콜 검증 |
| QualitySafetyGate | 공통 사양과 실제 안전검사 상태 | accept/reject/unknown, 이유 | 동일 품질 및 독립 안전시험 |

공통 엔진에 시간 적분·단위 변환·이벤트·state checkpoint·계수 버전·난수 관리·결과 검증을 배치하고, 소재별 반쪽셀 데이터 및 레시피 구성은 배터리 어댑터로 둔다. CAD 없이도 셀 ID/구조/자원 설정으로 이 경로를 실행할 수 있도록 한다. 실제 화성 도메인용 고차원 해석을 추가할 때만 상세 geometry와 전기화학 공간모델을 호출한다.

### 7.2 권장 실행 순서

- 레시피 검증: 제조사·화학계별 허용창과 증거 상태가 존재하는지 확인한다.
- 상태 저장: 셀 ID, step, 이전 측정점, 누적 Q/E, v_p, T, δ, L, Q_n/Q_p, x_n/x_p, RNG state, 모델/데이터 버전, 자원 점유, 검사 진행 상태.
- 다음 이벤트(시간 종료, V_limit, I_cut, T_limit, 설비 fault)까지 적분. 공장 틱이 물리 이벤트를 건너뛰면 내부 substep으로 정확한 경계 시각을 계산한다.
- 계측 데이터가 있으면 물리 예측을 교정/비교하되 원시 데이터와 추정값을 구분한다.
- 물리 종료 시 실제 용량/저항/기타 관측 모델과 수명 분포를 생성하고, 누락 검사 또는 OOD에서는 승인하지 않는다.
- 다음 공정은 셀 상태와 등급 여부를 입력으로 받는다. 재작업/보류/폐기/반품을 ledger와 함께 기록한다.

상태 저장·재개 검증은 동일 레시피·시드에서 연속 실행과 중간 checkpoint 복원 후 실행의 step 순서, 누적 Q/E, V/T, 상태 및 분포 draw를 비교한다. 물리 timestep 반감 시험으로 오차 허용치를 사전에 정하고, 수치 결과가 재현되더라도 실험 정확도가 확보된 것은 아님을 표시한다.

### 7.3 비교 솔버와 모델 재사용

PyBaMM은 단순 SEI 모형 예제와 더 상세한 전기화학 모델을 제공하므로 독립 계산 비교용으로 검토할 가치가 있다. 공식 예제 https://docs.pybamm.org/en/latest/source/examples/notebooks/creating_models/6-a-simple-SEI-model.html ; 모델 옵션 소스 https://github.com/pybamm-team/PyBaMM/blob/main/packages/pybamm/src/pybamm/models/full_battery_models/base_battery_model.py

Manmi의 비교 코드: https://github.com/mmsg-warwick/zero-dimension-comparison-SEI/ ; https://doi.org/10.5281/zenodo.13848115 . 이것은 모델의 실패 영역까지 재현하기 위한 기준이다. 코드 라이선스·버전·실행성은 실제 도입 전에 따로 확인한다. 이 조사에서 해당 코드 실행 및 TAKT 통합 성능 측정은 **not found**. FMI 래핑 가능 여부 역시 직접 검증하지 않았으므로 자동 통합 지원으로 기록하지 않는다.

### 7.4 운전창/중단/외삽 계약

| 조건 | 허용 또는 중단 원칙 | 근거 |
|---|---|---|
| 동일 화학계·형식·전해액의 학습 프로토콜 근방 | 내부 보간 후보, 실제 검증 오차 포함 | https://doi.org/10.1016/j.joule.2024.07.024 |
| 첫 화성의 새로운 고전류·높은 온도 | 미검증 조합이면 OOD. 고전류와 고온 효과를 단순 합산하지 않음 | https://doi.org/10.1016/j.joule.2024.07.024 |
| Ni-rich, SiOx, LFP 등 다른 화학/구조 | 상태식은 재사용 가능하지만 계수 및 안전창 재보정 | https://doi.org/10.1149/1945-7111/ad8548 ; https://doi.org/10.1016/j.jpowsour.2018.09.019 |
| 급격한 초기 손실을 장기 SEI로 계산 | 초기 전하수지/CE 잔차가 기준 밖이면 모델 거절 | https://doi.org/10.1149/1945-7111/ad8548 |
| 금속 리튬 석출, 단락, 가스 팽창, 급격한 온도구배 | 단일 SEI·평균 온도 모델의 안전 판정 금지 | https://doi.org/10.1016/j.jpowsour.2018.09.019 ; https://doi.org/10.1016/j.joule.2021.09.015 |
| 사용 조건이 달라지는 경우 | 새 π_use로 재검증. 수명 시험 온도와 화성온도 분리 | https://doi.org/10.1016/j.joule.2021.09.015 |
| 안전 허용창 불명 | 레시피 추천/생산 승인 보류; not found | https://webstore.iec.ch/en/publication/65084 |

수치적인 applicability distance는 연속 레시피 입력의 학습 분포 및 화학계/설계 범주를 조합하여 정의한다. 단순한 각 변수 min-max 내부 여부뿐 아니라 상호작용 조합도 검사한다. OOD threshold는 학습 데이터 및 hold-out에서 고정할 모델 운영 정책이다. 화학계 무관 보편 거리 기준이나 안전 임계값: not found.

### 7.5 검증 사다리와 연구 진행 순서

| 단계 | 독립 검증 산출물 | 실패 시 |
|---|---|---|
| V0 | 단위·전하·에너지·step 전이·저장 복원 시험 | 코드 수정 |
| V1 | 실측 I/V 시계열 replay의 Q/E 및 시간 장부 | 계측/부호/종료 이벤트 점검 |
| V2 | 표준 시험에서 Q0, CE, Q_irr, R_LS, T, DVA 잔차 | 계수 식별 또는 모델 구조 수정 |
| V3 | protocol group held-out 수명점·분포 예측, M0~M6 비교 | M5 채택 보류, 단순 모델 유지 |
| V4 | 외부 제조 lot 및 데이터 B/새 레시피의 blind 검증 | 운전창 축소 |
| V5 | 동일 초기 품질·수율·안전·사용수명 검정, 전력계/자원 장부 대조 | 공정 최적화 승인 거절 |

절대 수치 허용오차 및 마진은 검증 용도(게임 재현/생산 검토/승인), 측정 불확실성 및 제품 규격에 근거해 사전 지정한다. 아직 제공되지 않은 허용오차·실제 설비 성능은 not found.

## 8. 증거 수준 최종 판정

| 주장 | 판정 |
|---|---|
| I/V/t가 있으면 충방전 전하와 단자 에너지를 재구성할 수 있다 | 확립: 적분 정의, 계측오차 고려 |
| 특정 NMC/흑연에서 빠른 화성으로 수명이 개선될 수 있다 | 실험으로 확립된 사례; 일반화는 보류 |
| 화성시간 하나로 수명을 설명할 수 있다 | 거절: Mao 반례 및 Cui 시간-수명 약한 관계 |
| 초기 CE가 낮으면 수명이 반드시 짧다 | 거절: Weng 관측의 반대 방향 |
| 초기 손실이 많을수록 수명이 반드시 길다 | 거절: 메커니즘·화학계·석출 조건에 의존 |
| SEI의 sqrt(t) 성장으로 초기 화성까지 설명할 수 있다 | 제한/논쟁: 2024 비교 실험에서 기존 0D 모형의 부족 확인 |
| 저SOC 저항과 Q(V) 특징으로 수명을 조기 추정할 수 있다 | 조건부 실증: Weng/Rhyu; 사용조건·추가 진단 여부 분리 |
| 여러 화학계에서 범용 안전 인증이 가능하다 | not found |
| 수명 분포의 blind 예측을 TAKT에서 검증했다 | not found: 실행 전 |
| 원자료 공개이므로 상용 학습·배포도 가능하다 | 거절: TRI CC BY-NC 4.0 및 Michigan 미확인 |

출처: https://doi.org/10.1016/j.jpowsour.2018.09.019 ; https://doi.org/10.1016/j.joule.2024.07.024 ; https://doi.org/10.1016/j.joule.2021.09.015 ; https://doi.org/10.1149/1945-7111/ad8548 ; https://doi.org/10.1016/j.joule.2025.101884 ; https://data.matr.io/8/ ; https://webstore.iec.ch/en/publication/65084

## 9. 출처 감사 및 한계

1. DOI와 출판 원문의 접근 가능한 검색 색인, 기관 저장소와 저자 PDF를 대조했다. 특히 Weng의 수명 그림과 Rhyu의 프로토콜 분할·포함 모집단은 PDF 페이지를 시각적으로도 확인했다. Manmi의 기관 PDF 본문은 읽었으나 페이지 이미지 요청은 cache miss였다.
2. 사용자 seed의 ScienceDirect 원문 직접 열기는 403이었다. 검색 색인의 출판사 본문/실험절·저자 목록 및 TRI 공개 데이터 페이지로 확인했다. BDC 필터와 Sandia RAIICE 상세 페이지는 직접 열기 cache miss였으며 색인에서 확인했다. Deep Blue 데이터 DOI/랜딩과 Zenodo 재분석 자료 직접 열기에도 접근 제한이 있었다. Zenodo 검색 색인에서 파일 목록까지 확인했다.
3. 연구 원자료 대용량 압축파일, 셀별 표본·헤더 전수 확인 및 수명 학습/재현을 수행하지 않았다. 따라서 라이선스 미확인 항목과 측정 컬럼 미확인 항목을 명시했다. 논문에서 일부 안전 위험 데이터가 제거되거나 후속 측정 시점이 다를 수 있으므로 합격률 또는 위험률을 만들지 않았다.
4. 문헌 수치는 실험 화학계/전압/온도/종료조건에 한정된다. 보고서의 추가 s 상태, RC+열 상태 및 확률분포/판정 계약은 도입 설계안이며 실증 완료 결과가 아니다. 고전류·고온 레시피를 실제 배터리에서 무검증으로 적용하는 운전 지침이 아니다.
5. 본 조사는 논문과 데이터 접근성 중심의 일반 검색으로 수행한 비체계적 문헌 조사다. 모든 연구를 포괄하거나 효과량 메타분석을 수행하지 않았다. 권리자 명시 라이선스 이외에 상업적 학습·배포 권리를 법률적으로 확정하지 않았다.

## 10. 최종 권고 ↔ 근거 URL 매핑

| 권고 ID | TAKT 도입 결정 | 근거 종류 | 근거 URL (전체 주소) |
|---|---|---|---|
| X047-R01 | 화성/조건화/진단/등급 공정 경계 및 자원시간 분리 | 직접 공정 실험 및 리뷰 | https://doi.org/10.1016/j.joule.2021.09.015 ; https://doi.org/10.1016/j.joule.2024.07.024 ; https://doi.org/10.1039/D3EE03559J |
| X047-R02 | 셀 I/V/t로 Ah, Wh, CE를 독립 재구성; EOL 용량 조건 통일 | 측정법/시험 범위 | https://doi.org/10.1016/j.joule.2021.09.015 ; https://webstore.iec.ch/en/publication/28965 |
| X047-R03 | 셀 단자전력과 실제 공장 AC·회생·HVAC 장부 분리 | 에너지수지/화성 비용, 장부식은 제안 | https://doi.org/10.1149/1.2113792 ; https://doi.org/10.1149/1945-7111/ad8548 |
| X047-R04 | 0D 반응-확산 SEI 모델을 장기 물리 후보로만 사용 | 직접 모형/반증 | https://doi.org/10.1149/1945-7111/ad8548 ; https://doi.org/10.1002/cssc.202000867 ; https://web.mit.edu/bazant/www/papers/pdf/Pinson_2012_JECS_capacity_fade.pdf |
| X047-R05 | 초기 손실 전용 보정과 독립 계수 식별; 근거 부족 시 보류 | 기존 모델의 첫 사이클 한계 | https://doi.org/10.1149/1945-7111/ad8548 ; https://doi.org/10.5281/zenodo.13848115 |
| X047-R06 | 활성 Li 재고·전극 이용범위·초기 용량을 별도 상태로 전달 | 직접 화성 연구와 전압 분석 | https://doi.org/10.1016/j.joule.2024.07.024 ; https://doi.org/10.3389/fenrg.2023.1087269 ; https://github.com/cx26/formation-analysis |
| X047-R07 | 저SOC 저항은 측정 온도·SOC·펄스 고정, 진단 비용 반영 | 초기 진단 직접 연구 | https://doi.org/10.1016/j.joule.2021.09.015 ; https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf |
| X047-R08 | 마지막 화성 방전의 Q(V) 특징을 별도 진단 없는 기준 모델로 검증 | 프로토콜 단위 검증 연구 | https://doi.org/10.1016/j.joule.2025.101884 ; https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf ; https://doi.org/10.5281/zenodo.14916092 |
| X047-R09 | BDC의 bdc_000026→TRI 버전 고정, 라이선스 확인 후 사용 | 실제 데이터 페이지/라이선스 | https://batterydatacommons.org/find-data/?category=performance ; https://batterydatacommons.org/about/ ; https://data.matr.io/8/ ; https://creativecommons.org/licenses/by-nc/4.0/ |
| X047-R10 | Sandia/UM 자료는 독립 온도·화학계 검증 후보; 라이선스 확인 전 재배포 보류 | 원본 DOI, 기관 카탈로그, 저자 코드 | https://www.sandia.gov/raiice/2026/09/29/battery-test-data-fast-formation-study/ ; https://doi.org/10.7302/pa3f-4w30 ; https://batterycontrolgroup.engin.umich.edu/software-data ; https://github.com/wengandrew/fast-formation |
| X047-R11 | 프로토콜 단위 blind split, 수명분포/검열/누락 표본 감사 | 직접 split 사례, 실패셀 제외 경고 | https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf ; https://github.com/cx26/formation-analysis ; https://doi.org/10.1016/j.joule.2021.09.015 |
| X047-R12 | 같은 초기 용량·출력·안전 사양에서만 수명·시간·비용 비교 | 고속 화성 반례 및 표준 범위 | https://doi.org/10.1016/j.jpowsour.2018.09.019 ; https://doi.org/10.1016/j.joule.2021.09.015 ; https://webstore.iec.ch/en/publication/28965 ; https://webstore.iec.ch/en/publication/27387 ; https://webstore.iec.ch/en/publication/65084 |
| X047-R13 | 독립 솔버와 checkpoint·시간적분 교차검증, 실제 승인과 분리 | 공개 모형 구현과 비교 코드 | https://docs.pybamm.org/en/latest/source/examples/notebooks/creating_models/6-a-simple-SEI-model.html ; https://github.com/mmsg-warwick/zero-dimension-comparison-SEI/ ; https://doi.org/10.1149/1945-7111/ad8548 |
| X047-R14 | 전체 합격 셀 기준 에너지/시간/비용과 하위 수명·실패위험 비교 | 품질·수명 변동 및 안전의 직접 사례, 판정식은 제안 | https://doi.org/10.1016/j.joule.2021.09.015 ; https://doi.org/10.1016/j.joule.2024.07.024 ; https://webstore.iec.ch/en/publication/65084 |
