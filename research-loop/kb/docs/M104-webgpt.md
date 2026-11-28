---
id: M104-webgpt
question_id: M104
domain: manufacturing-processes
source: webgpt
title: 전극 슬러리 혼합 동력과 균질화 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — BATTERY_MIXING 행의 공정 모델·실측 연결 한계
---
# M104 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M104 연구 보고서 — 전극 슬러리 균질화에 필요한 시간과 에너지의 축약 공정 모델

조사 기준일: 2026-11-28. 대상: 이산시간 공장 시뮬레이터의 배터리 전극 슬러리 배치 혼합 공정. 일반 웹 검색으로 교반 공학의 원 논문, 배터리 실험 논문, 저자 공개본, 국제표준의 공개 설명 및 계측 자료를 조사했다. 아래의 **확립**은 물리적 정의·보존식 또는 해당 조건에서 검증된 실험 결과, **관행**은 조건부 공학적 사용법, **논쟁/한계**는 물질·기하·실험 조건에 따라 달라지는 주장, **설계안**은 이 조사에서 제시한 구현 방법으로서 별도 검증이 필요한 것을 뜻한다. **not found**는 이번 검색에서 해당 증거를 확보하지 못했다는 뜻이지, 그러한 문헌이 존재하지 않는다는 단정이 아니다.

## 0. 결론 및 채택 판정

**권장 모델: Metzner–Otto 비뉴턴 교반 동력 모델 + 투입 순서별 질량보존 이벤트 + 분배 혼합 및 응집체 해체의 독립 상태 모델.** 동력·전력 장부는 물리적 보존식으로 관리하되, 혼합 완료는 회전수, 누적 전력량 또는 점도 하나로 결정하지 말고 공간 균일성, 응집체 크기 및 정해진 전단 조건의 유변학적 품질을 함께 평가한다.

교반 공학에서 유효 전단속도와 유효 Reynolds 수에 기반한 동력 상관식이 제안된 원전은 Metzner & Otto (1957), AIChE Journal 3(1), 3–10, https://doi.org/10.1002/aic.690030103 이다. 이후 Jain & Misumi (2024), Journal of Chemical Engineering of Japan 57, 2387459에서는 교반기 형상과 유동 지수에 따른 상수 변화를 조사했다. https://doi.org/10.1080/00219592.2024.2387459

배터리 분야에서는 Cushing, Zheng, Higa & Liu (2021), Polymers 13, 4033의 점도 안정화와 미세구조 변화가 일치하지 않는 관찰, Kwade 등 (2023), KONA Powder and Particle Journal 40, 50–73의 교반기별 비에너지–카본블랙 크기 관계, Haberzettl 등 (2023), Batteries 9, 581의 고형분에 따른 전력 곡선 및 최종 유변학이 이 분리의 근거다. https://doi.org/10.3390/polym13224033 ; https://doi.org/10.14356/kona.2023006 ; https://doi.org/10.3390/batteries9120581

| 모듈 | 채택 판정 | 조건 |
|---|---|---|
| 질량·시간·축동력·전력량 | 채택 | 계측 경계와 분모 명시 |
| Metzner–Otto + 교반기별 Po–Re | 조건부 채택 | 단일축·충분히 유동하는 슬러리, 해당 기하 및 유변학 범위에서 계수 식별 |
| 분배 혼합/응집 해체 상태의 지수 완화 모델 | 구현 후보 | 아래 제시한 설계안이며 보편 계수는 not found |
| 투입 순서 및 농도 변화 | 채택 | 레시피 이벤트와 상태 이력을 보존; 계수 및 초기화는 실험 보정 |
| 점도 단독 완료 판정 | 기각 | 독립 품질 측정 없이는 균질성 증명 불가 |
| 유성 교반기·Eirich·볼밀의 일반 단일 임펠러 상수 사용 | 기각 | 장치별 부하 지도 또는 독립 측정 필요 |
| 문헌만으로 실제 생산라인의 균질화 시간 및 전력량 정확도 인증 | 보류 | 독립 원시 데이터, 사전 허용오차, 현장 시험 필요 |

위 표는 본 보고서의 공학적 판단이다. 문헌에 없는 범용 혼합시간, 범용 에너지 문턱, 범용 공간 균일성 허용오차는 설정하지 않는다.

### 0.1 범위·가정

- 습식 리튬이온전지 전극용 배치 슬러리. 음극은 흑연/Si계–수계 CMC/SBR, 양극은 활물질–도전재–PVDF/NMP 등으로 구별한다. 두 조성은 Reynolds 등 (2022), Energy Technology 10, 2200545 및 Haberzettl 등 (2023)의 구체적인 시험에 근거한다. https://doi.org/10.1002/ente.202200545 ; https://doi.org/10.3390/batteries9120581
- 배치가 하나의 가공 중인 물질 객체이다. 추적 대상은 입자 좌표 전체가 아니라 성분별 질량, 품질 상태, 온도, 시간, 에너지 및 레시피 이력이다.
- 건식 전극 제조, 연속 압출, 유동장 전체, 전기화학 반응 및 셀 수명 자체는 이번 축약식의 예측 대상이 아니다. 연속 공정은 별도의 체류시간/질량유량 경계가 필요하다. 관련 실제 공정 비교: Kwade 등 (2023), §4.2, https://doi.org/10.14356/kona.2023006 ; Haarmann, Grießl & Kwade (2021), Energy Technology, https://doi.org/10.1002/ente.202100250
- 본문 수식은 SI 단위로 실행한다. rpm, min, kWh, Wh/dm³, kJ/kg는 입력·보고 변환 단위로만 사용한다. 공장 이벤트 간격과 물리 적분 간격은 같을 필요가 없다고 설계한다.
- 표에 제시한 논문 시험 조건은 실제 논문의 관측 범위이지 안전 운전 범위 또는 생산 품질 보증 범위가 아니다.

## 1. (a) 공정 경계 및 계측

### 1.1 입출력 및 시간 경계

설계안: 시작 시각을 원료 계량 완료 후 첫 혼합 개시로 하고, 종료 시각은 모든 투입 종료 후 품질 확인 및 배출 승인으로 정의한다. 바인더 용해를 상류 별도 공정으로 두는 경우 그 시간/유틸리티는 상류 장부에, 동일 배치 경계에 넣는 경우 해당 배치 장부에 넣는다. 건식 예혼합, 습식 고형분 농축 혼합, 희석, 바인더 추가, 탈포, 샘플링/대기 및 배출을 구분한다. 실제 단계별 레시피의 예: Haberzettl 등 (2023), Fig. 2; Takeno 등 (2021), Fig. 1. https://doi.org/10.3390/batteries9120581 ; https://www.jstage.jst.go.jp/article/electrochemistry/89/6/89_21-00076/_html/-char/en

| 경계 | 입력 | 출력/측정 |
|---|---|---|
| 원료 | 성분별 투입 질량, 고형분 함량, 입도, 로트, 용매, 바인더 상태 | 질량 및 조성 장부 |
| 장치 | 용기/임펠러 형상, 충전량, 회전속도 이력, 투입순서 | 토크, 전력, 회전수, 운전시간 |
| 열/환경 | 재킷 조건, 온도, 진공 여부, 증발·손실 | 슬러리 온도, 냉각 유틸리티, 필요시 용매 회수량 |
| 품질 | 초기 응집/공간 농도, 샘플링 방법 | 위치별 조성, 응집체 입도, 점도 곡선/항복응력, 필요시 전도성 및 기포 |
| 종료 | 승인 기준, 지속시간, 후속 코팅 사양 | 완료/보류/범위 밖, 배치 질량, 시간, 에너지, 품질 벡터 |

이것은 설계 입력 계약이다. 논문에서 모든 항목이 한꺼번에 측정된 경우는 not found.

### 1.2 고형분 및 조성

**확립: 질량분율 정의 및 질량보존.** 성분 i의 투입 질량을 $m_i$ [kg], 해당 원료에서 비휘발성 고형분 질량분율을 $s_i$ [kg/kg]라 하면,

$$
m_s=\sum_i s_i m_i,\qquad m=\sum_i m_i,\qquad
w_s=\frac{m_s}{m},\qquad \mathrm{TSC}=100w_s\ \%.
$$

건조 고형분 기준 성분 조성 $x_{i,d}=s_i m_i/m_s$ [kg/kg dry], 습윤 슬러리 기준 $x_{i,w}=s_i m_i/m$ [kg/kg slurry]. 수계 바인더 분산액의 물, PVDF 용액의 NMP 등을 고형분과 분리한다. 바인더 용액 전체 질량을 고형분으로 잡지 않는다. 실제 논문에서 최종 고형분과 건조 조성을 별도 보고하는 예: Haberzettl 등 (2023) §2, Reynolds 등 (2022) §Experimental. https://doi.org/10.3390/batteries9120581 ; https://doi.org/10.1002/ente.202200545

측정 권장: 빈 용기 질량 $m_0$, 젖은 시료 포함 질량 $m_1$, 정의된 건조 절차 후 질량 $m_2$로부터,

$$
w_{s,\mathrm{grav}}=\frac{m_2-m_0}{m_1-m_0}.
$$

ISO 3251:2019는 도료·바인더·충전재 포함 분산액의 비휘발성 물질 질량분율을 다루며, 결과가 가열 시간과 온도에 의존함을 명시한다. 전극 슬러리에 그대로 인증된 표준이라는 뜻은 아니다. 수계/NMP계 별도로 건조 종료 기준, 잔류 용매와 열분해 가능성, 시료량·반복·저울 불확도를 정한다. https://www.iso.org/standard/73848.html

부피분율이 필요할 때 성분 밀도 $\rho_i$ [kg/m³]와 체적 가산 가정을 이용해

$$
V_{\mathrm{ideal}}=\sum_i\frac{m_i}{\rho_i},\quad
\phi_s=\frac{\sum_{i\in s}m_i/\rho_i}{V_{\mathrm{ideal}}},\quad
\rho_{\mathrm{ideal}}=m/V_{\mathrm{ideal}}.
$$

여기서 i는 용액이 아니라 고형분/용매로 분리한 실제 구성 성분이다. 기포·팽윤·혼합체적 변화가 있으면 실측 부피/밀도로 대체한다. 위 식은 가정으로부터의 계산이며, 모든 전극 슬러리에 대한 체적 가산 오차 범위는 not found. 체적분율 및 고형분 농도의 효과에 대한 배터리 연구: https://doi.org/10.1002/ente.202200545 ; https://doi.org/10.14356/kona.2023006

### 1.3 임펠러 기하와 회전속도

설계안: CAD 또는 실측으로 다음 기하 벡터를 수집한다. 형식, 임펠러 직경 $D$ [m], 용기 내경 $T$ [m], 액높이 $H$ [m], 바닥 및 벽 간극 $C$ [m], 날개 수·폭·각도 $\theta$, 배플 수·폭, 다축 중심거리, 자전/공전축과 회전 방향, 충전 높이 및 실제 부피 $V$ [m³]. 무차원 기하 $D/T,H/T,C/T$를 함께 저장한다. 기하의 중요성은 Metzner & Otto (1957), Jain & Misumi (2024)의 교반 실험에 근거한다. https://doi.org/10.1002/aic.690030103 ; https://doi.org/10.1080/00219592.2024.2387459

축 회전수 표시값 $n_{\rm rpm}$ [rev/min], $N=n_{\rm rpm}/60$ [s⁻¹], 각속도 $\omega=2\pi N$ [rad/s]. 원형 회전날 끝 속도는 $u_{\rm tip}=\pi DN$ [m/s]. 자전/공전 또는 팬과 로터가 독립 구동되면 각각 계측한다. 유성 교반기의 명목 rpm 또는 팁속도를 임의 단일 임펠러의 N으로 변환하지 않는다. 장치별 분산 거동 차이: Kwade 등 (2023), Fig. 9, https://doi.org/10.14356/kona.2023006

### 1.4 토크, 기계동력, 전력량

**확립: 회전 기계의 일률 정의.**

$$
P_{\rm shaft}=\sum_j \omega_j\Gamma_j
=\sum_j 2\pi N_j\Gamma_j.
$$

$\Gamma_j$ [N·m]는 j축의 부하 토크, $P$ [W=J/s]이다. 회전 방향을 포함한 부호로 모터에서 부하로 들어가는 양의 일률을 정의한다. 동일한 동력계통의 모터측·임펠러측을 두 번 더하지 않는다. 소형 교반계의 토크 계측 및 마찰 보정에 관한 실험: Kaiser, Werner, Jossen, Kraume & Eibl (2017), Engineering in Life Sciences 17, 500–511, https://doi.org/10.1002/elsc.201600096

측정 위치에 따라 필요한 보정을 다르게 정의한다. 부하 토크가 센서에 관측된 총 토크라면 (설계안)

$$
\Gamma_{\rm fluid}=\Gamma_{\rm meas}
-\Gamma_0(N,T_{\rm temp},p_{\rm vac})
-I_{\rm rot}\dot\omega ,
\qquad P_{\rm fluid}=\omega\Gamma_{\rm fluid}.
$$

$\Gamma_0$는 같은 속도·온도·압력의 무부하 손실 토크 [N·m], $I_{\rm rot}$ [kg·m²]는 센서 하류 회전체 관성이다. 가속 항은 센서 경계에 존재할 때만 빼며 타레와 중복 제거하지 않는다. 고정속도에서는 가속항이 0이다. 작은 부하에서는 영점 오차를 음의 에너지로 누적하거나 근거 없이 0으로 잘라내지 않고 계측 한계로 기록한다. 위 식은 토크 평형에 따른 설계식이다. 실험적 마찰/영점의 중요성: https://doi.org/10.1002/elsc.201600096

전기 입력 경계는 별도:

$$
E_{\rm grid}=\int_{t_0}^{t_1}P_{\rm meter}(t)\,dt,\qquad
E_{\rm fluid}=\int_{t_0}^{t_1}P_{\rm fluid}(t)\,dt.
$$

실측 전력계의 유효전력 $P_{\rm meter}$는 장치 전체인지 특정 구동기의 전력인지 명시한다. 팬·로터·스크레이퍼·진공·냉각 펌프·제어·대기를 공장 원가 장부에 각각 구분한다. 모터 효율이 알려지지 않으면 전기에너지를 축일로 동일시하지 않는다. 별도 순전력 지표 $P_{\rm net,elec}=P_{\rm loaded,elec}-P_{\rm idle,elec}$도 정의 가능하다. 실제 배터리 연구에서 무부하 전력을 제외한 지표를 사용하는 예: https://doi.org/10.3390/batteries9120581 ; https://doi.org/10.14356/kona.2023006

에너지 분모를 명시한다.

$$
e_{w}=E/m_{\rm wet,final},\qquad
e_{d}=E/m_{\rm dry,final},\qquad e_V=E/V_{\rm final}.
$$

단위 J/kg wet, J/kg dry, J/m³ 또는 보고용 kWh/kg, Wh/dm³. $1\,\mathrm{Wh}=3600\,\mathrm{J}$, $1\,\mathrm{dm^3}=10^{-3}\,\mathrm{m^3}$. 같은 E와 최종 조성이라면 $e_d=e_w/w_s$. 투입 단계별 질량·부피가 바뀌는 공정에서는 $\sum_r E_r/V_r$와 $(\sum_r E_r)/V_{\rm final}$이 일반적으로 다르다. 모델의 품질 상태를 구동하는 순간 비에너지 $\int P_{\rm fluid}/m(t)\,dt$도 최종 질량당 에너지와 구분한다. 위 식은 정의/단위변환/대수이다. 분모의 실제 차이 사례: Haberzettl 등 (2023), Table 2, https://doi.org/10.3390/batteries9120581 ; Kwade 등 (2023), §4.1, https://doi.org/10.14356/kona.2023006

## 2. (b) 비뉴턴 동력 지배식 및 투입 순서

### 2.1 동력수와 유효 Reynolds 수

**확립된 상사 정의, 조건부 경험 상관식.** 단일 회전축 교반 탱크의 대표 동력수 및 유효 Reynolds 수:

$$
Po=\frac{P_{\rm fluid}}{\rho N^3D^5},\qquad
Re_g=\frac{\rho ND^2}{\eta_{\rm eff}},\qquad
\dot\gamma_{\rm eff}=K_sN.
$$

$\rho$ [kg/m³] 슬러리 밀도, $D$ [m], $N$ [s⁻¹], $\eta_{\rm eff}$ [Pa·s], $\dot\gamma_{\rm eff}$ [s⁻¹], $K_s$ 무차원 Metzner–Otto 상수, $Po,Re_g$ 무차원이다. 원전: A. B. Metzner & R. E. Otto (1957), Agitation of Non-Newtonian Fluids, AIChE Journal 3(1), 3–10, https://doi.org/10.1002/aic.690030103. 최근 실험 검토: Jain & Misumi (2024), https://doi.org/10.1080/00219592.2024.2387459. 일반적인 교반 전문서: E. L. Paul, V. A. Atiemo-Obeng & S. M. Kresta (eds., 2004), Handbook of Industrial Mixing, Wiley, https://doi.org/10.1002/0471451452

유효 전단속도는 동력 상관용 대표값이지 탱크 전역의 국소 전단속도, 최대 전단 또는 전단이 없는 정체영역을 의미하지 않는다. 특히 고농도 배터리 물질과 다축 행성운동에 단일 $K_s$를 자동 적용하는 근거는 not found.

### 2.2 유변학: power-law, Herschel–Bulkley, 점도 평탄부

정해진 온도와 조성, 전단 이력에서 전단응력을 $\tau$ [Pa], 전단속도를 $\dot\gamma$ [s⁻¹]라 한다.

Power-law (Ostwald–de Waele):

$$
\tau=K\dot\gamma^n,\qquad
\eta(\dot\gamma)=K\dot\gamma^{n-1}.
$$

$K$ [Pa·sⁿ] 일관성 계수, $n$ 무차원 유동 지수. $n<1$이면 이 식 안에서 전단박화, $n=1$이면 일정 점도, $n>1$이면 전단농화이다. 항복응력이 있는 유동 영역의 Herschel–Bulkley 근사:

$$
\tau=\tau_y+K\dot\gamma^n,\qquad
\eta_{\rm eff}=\frac{\tau_y}{K_sN}+K(K_sN)^{n-1}\quad (N>0).
$$

$\tau_y$ [Pa]는 시험법으로 정의·식별한 항복응력이다. 전단 0인 상태에서 이 겉보기 점도 식을 직접 계산하지 않는다. 위 모델은 정상 단순전단 및 유동 영역의 근사이며, 실제 항복 전 변형과 정체 공간을 풀지 않는다. 관련 동력 상관: https://doi.org/10.1080/00219592.2024.2387459 ; 실제 배터리 유변학: https://doi.org/10.1002/ente.202200545

전극 슬러리가 저전단/고전단 점도 평탄부 또는 항복 항을 보일 때는 Reynolds, Hare, Slater, Simmons & Kendrick (2022), Energy Technology 10, 2200545의 Cross 계열 + 항복 항을 후보로 한다.

$$
\eta(\dot\gamma)=\eta_\infty+
\frac{\eta_0-\eta_\infty}{1+(\lambda_c\dot\gamma)^m}
+\frac{\tau_y}{\dot\gamma}.
$$

$\eta_\infty,\eta_0$ [Pa·s]는 Cross 항의 두 점도 매개변수, $\lambda_c$ [s] 시간 매개변수, $m$ 무차원 곡선 지수. 항복 항이 존재할 때 $\eta_0$는 전체 겉보기 점도의 실제 영전단 극한이 아니다. 논문 원문 및 표: https://doi.org/10.1002/ente.202200545 ; https://pure-oai.bham.ac.uk/ws/files/177835661/Energy_Tech_2022_Reynolds_Rheology_and_Structure_of_Lithium_Ion_Battery_Electrode_Slurries.pdf

**관행:** 회전형 유변계로 정해진 온도, 전단속도 범위, 전처리, 휴지 및 상향/하향 sweep를 기록하고 회귀한다. ISO 3219-2:2021의 공개 설명은 회전 및 진동 유변계의 일반 원칙을 다룬다. 표준의 유료 전문을 확보했다고 주장하지 않는다. https://www.iso.org/standard/76033.html

### 2.3 층류·전이·난류 구간

교반기 형상 벡터 $g$가 고정되고 유효 Reynolds 수의 해당 구간에서 실험적으로 $Po=B_g/Re_g$가 성립한다면,

$$
P_{\rm fluid}=B_g\eta_{\rm eff}N^2D^3 .
$$

$B_g$ 무차원 층류 상수. power-law를 대입한 파생식:

$$
P_{\rm fluid}=B_g K K_s^{n-1} N^{n+1}D^3 .
$$

Herschel–Bulkley를 대입하면,

$$
P_{\rm fluid}=B_gD^3
\left(\frac{\tau_y N}{K_s}
+K K_s^{n-1}N^{n+1}\right).
$$

이는 탱크 내 전체 유동장이 해당 상사에 적합하다는 조건에서의 대수적 파생이지, 항복응력 슬러리의 보편 동력식은 아니다. 충분히 높은 Re에서 형상별 동력수 평탄부를 실제 확인하면

$$
P_{\rm fluid}=Po_\infty(g)\rho N^3D^5 .
$$

전이에서는 실측 $Po_g(Re_g)$를 로그–로그 구간 보간하는 방식을 우선한다. 단순 $Po=B_g/Re_g+Po_\infty$는 검증 전에는 기본값으로 쓰지 않는다. 일반 동력 상관의 원전 및 실험: https://doi.org/10.1002/aic.690030103 ; https://doi.org/10.1080/00219592.2024.2387459 ; https://doi.org/10.1002/elsc.201600096 ; 여러 임펠러의 형상별 상관식 표: https://doi.org/10.1155/2012/106496

$N=0$일 때 교반에 의한 동력은 0으로 분기 처리하되, 전기 대기부하, 구조 회복 및 침강은 별개다. 다축 교반기는 실제 축별 토크를 합산할 수 있으나 단일축 독립 상관식을 상호작용 검증 없이 합산하지 않는다. 이중 임펠러 동력과 배치의 영향: Hiraoka 등 (2001), Chemical Engineering Research and Design 79, 805–810, https://doi.org/10.1205/02638760152721613

### 2.4 분배 혼합의 시간 척도

Ascanio (2015), Chinese Journal of Chemical Engineering 23, 1065–1076은 추적자 균일화 시간을 측정하는 다양한 방법을 검토하고, 문헌 상관식 $Nt_m=\alpha Re^\beta$를 정리한다. $t_m$ [s]는 사전에 정한 균일 기준의 도달시간, $\alpha,\beta$ 무차원 적합 계수이다. 원래 문헌에는 Moo-Young, Tichar & Dullien (1972), AIChE Journal 18, 178–182의 배치 교반기 혼합효율 연구가 포함된다. https://doi.org/10.1016/j.cjche.2014.10.022 ; https://cjche.cip.com.cn/EN/10.1016/j.cjche.2014.10.022

주의: 추적자 혼합시간은 탄소 응집체 해체 또는 바인더 미세구조 안정화와 같은 개념이 아니다. 배터리 슬러리에 대한 단일 범용 $\alpha,\beta$ 및 완료 임계값은 not found. Cushing 등 (2021)의 점도/미세구조 불일치 실험이 독립 품질 판정 필요성을 지지한다. https://doi.org/10.3390/polym13224033

### 2.5 투입 순서: 성분 질량과 품질 상태를 함께 업데이트

**확립(해당 실험 범위):** Takeno, Katakura, Miyazaki, Abe & Fukutsuka (2021), Electrochemistry 89, 585–589에서 동일한 Mg-LCO/AB/PVDF 최종 조성이라도 혼합 경로에 따라 점도, 탄소 네트워크, 저항 및 건조 전극의 구조가 달랐다. https://doi.org/10.5796/electrochemistry.21-00076

**논쟁/조건부:** 특정 바인더가 먼저 또는 마지막이어야 한다는 범용 법칙은 not found. Takeno 등의 두 공정은 투입 순서뿐 아니라 중간 농도, 시간과 회전속도까지 달라 순서 효과만의 독립 계수를 주지 않는다. 수계 음극에 대해서는 Haberzettl 등 (2023)이 혼합 고형분에 따른 CMC 흡착 및 유변학 변화를 조사했다. https://doi.org/10.3390/batteries9120581

설계안: 레시피 이벤트 r는 $(t_r,\Delta m_{i,r},s_i,\mathrm{phase}_r,N_r,T_r)$와 함께 저장한다. 순간 투입과 손실에 대해,

$$
m_i^+=m_i^-+\Delta m_{i,\rm feed}-\Delta m_{i,\rm loss},
\qquad m^+=\sum_i m_i^+ .
$$

$+$와 $-$는 이벤트 직후/직전. 바인더 용해 상태, 젖음 여부, 혼합 경로(건식, 고형분 농축, 희석, 바인더 투입), 고전단 누적량을 저장하여 같은 최종 조성이라도 다른 상태가 가능하도록 한다.

성분 농도 $c$를 질량분율 또는 체적분율 중 하나로 정의하고 가중치와 일치시키면, 미혼합 두 영역을 한 배치로 합치는 시점의 분산은 다음 분산 분해로 계산할 수 있다.

$$
\bar c^+=f\bar c_1+(1-f)\bar c_2,
$$
$$
\sigma_+^2=f\sigma_1^2+(1-f)\sigma_2^2
+f(1-f)(\bar c_1-\bar c_2)^2 .
$$

$f$는 기존 영역의 질량(질량 농도 기준) 또는 체적(체적 농도 기준) 분율이다. 유입 원료가 별도 영역을 차지한다는 가정에서 성립하는 수학적 항등식이다. 완전 즉시 혼합이라는 가정을 하지 않는다. 투입 위치에 따른 순환/응집의 추가 효과는 실험으로 식별한다.

$\eta_{\rm eff}$의 매개변수와 분산 완화 계수는 레시피 단계·$w_s$·온도·재료·전단 이력의 함수로 둔다. 이 함수의 전극 종류를 가로지르는 공개 독립 보정표: not found. 투입 경로를 모델에 남겨야 한다는 근거: https://doi.org/10.5796/electrochemistry.21-00076 ; https://doi.org/10.3390/batteries9120581

## 3. 권장 축약 품질 모델 및 이산시간 실행

이 절의 상태 방정식은 구현 제안이며 논문에 완성된 범용 모델로 발표된 것이 아니다. 논문은 모델 구조 선정의 근거를 제공하며 계수는 반드시 별도로 보정한다.

### 3.1 서로 다른 관측량 두 가지 이상

분배 혼합(distributive): 동일 샘플링 계획에서 위치별 성분 농도 $c_i$ (예: kg 도전재/kg 슬러리), 시료 가중치 $w_i$ (합 1), $\bar c=\sum_iw_ic_i$.

$$
h=\frac{\sqrt{\sum_i w_i(c_i-\bar c)^2}}{\bar c},
\quad \bar c>0.
$$

$h$는 무차원 공간 변동계수(CV), $100h$는 %. 이는 지정한 위치 집합의 가중 모집단 지표이다. 독립 동일 크기 시료에서 모집단 분산을 추정할 목적이면 표본분산 분모 $q-1$ ($q$는 시료 수)로 별도 표기한다. 성분이 없는 단계에서는 해당 CV를 미정으로 저장한다. 총 고형분 CV와 탄소 또는 바인더 CV는 별도이며, 평균 조성 오류와 공간 분산은 둘 다 확인한다.

분산 혼합(dispersive): $d=x_{50,3}$ [µm]는 관심 응집체의 체적기준 중앙 직경. $x_{90,3}$ [µm], 과대입자 체적비, 또는 검증된 영상분석 면적비를 보완 지표로 둔다. 활물질이 섞인 다봉 분포 전체 중앙입도와 CB만의 응집체 중앙입도를 혼용하지 않는다. ISO 13320:2020 레이저 회절 입도 분석의 일반 표준: https://www.iso.org/standard/69111.html ; 배터리 CB 분산 및 비에너지 관계의 예: Kwade 등 (2023), Fig. 9, https://doi.org/10.14356/kona.2023006

유변학 관측 $\mathbf y_\eta=[\eta(\dot\gamma_1),...,\eta(\dot\gamma_l),\tau_y,G'(\omega_1),...]$을 독립적으로 관리한다. $\eta$ [Pa·s], $\tau_y,G'$ [Pa], $\omega$ [rad/s]. 점도는 균일성의 필요 조건 중 하나일 수 있으나 단독 충분조건으로 사용하지 않는다. Cushing 등 (2021), Figs. 2–3; Takeno 등 (2021), Table 1 및 Figs. 3, 5–6. https://doi.org/10.3390/polym13224033 ; https://doi.org/10.5796/electrochemistry.21-00076

### 3.2 분배 혼합 완화식

설계안: 검증된 순환 영역에서 $Q_{\rm circ}=N_QND^3$ [m³/s]를 가상 순환 유량으로 사용하거나, 직접 $k_h=a_hN$ [s⁻¹]를 적합한다. $N_Q$ 및 $a_h$ 무차원. 아래에서 $k_h=b_h Q_{\rm circ}/V$로도 정의 가능하다. $b_h$ 무차원 효율. 실측으로 $k_h$를 맞출 수 있으면 $b_h,N_Q$를 따로 식별했다고 주장하지 않는다.

$$
\frac{dh}{dt}=-k_h(h-h_\infty),\quad
h_{j+1}=h_\infty+(h_j-h_\infty)e^{-k_h\Delta t_j}.
$$

$h_\infty\ge0$은 해당 조건에서의 잔류 불균일도, $k_h\ge0$이다. $\Delta t_j$ [s] 동안 조건이 일정하다고 가정한 정확 갱신이다. 정체 영역, 침강, 유입이 없는 제한 조건에서는 단조 감소를 표현한다. 비단조 현상이 확인되면 별도 침강/재응집/유입 항 또는 구획 모델이 필요하다. 기초 근거는 추적자 혼합 시간 상관 및 정의: https://doi.org/10.1016/j.cjche.2014.10.022. 전극 슬러리에서 $a_h,b_h,N_Q,h_\infty$의 신뢰 가능한 공개 범용 계수: not found.

### 3.3 응집체 해체와 비에너지

설계안: 일정 조성, 교반기, 응력 강도에서 최소 모델을

$$
de=\frac{P_{\rm fluid}(t)}{m(t)}dt,\quad
\frac{dd}{de}=-k_E(d-d_\infty)
$$
$$
d_{j+1}=d_\infty+(d_j-d_\infty)
\exp(-k_E\Delta e_j),\quad
\Delta e_j=\frac{P_{{\rm fluid},j}\Delta t_j}{m_j}.
$$

$e,\Delta e$ [J/kg wet], $k_E$ [kg/J], $d,d_\infty$ [µm]. $k_E,d_\infty$는 장치·성분·농도·전단강도별 보정 파라미터. 전기 순비에너지로 교정한 경우 축동력 버전과 섞지 말고 에너지 경계를 명시한 별도 계수 집합을 만든다.

응력 강도에 대한 관측 변수를 추가할 때는 대표 $\tau_{\rm eff}=\eta_{\rm eff}K_sN$ [Pa] 또는 장치별 팁속도를 사용하고, 일정 강도 이하에서 실질 해체가 없으면 $k_E$를 감소시키거나 0으로 분기하는 형태를 실험으로 선택한다. 단일 $\tau_{\rm eff}$를 국소 응집체 파괴 응력으로 해석하지 않는다. Kwade 등 (2023) Fig. 9의 교반기별 강도/에너지 관계, Grießl, Huber, Scherbauer & Kwade (2021), Advanced Powder Technology 32, 2280–2288의 배터리 도전재 분산 모델 연구가 근거다. https://doi.org/10.14356/kona.2023006 ; https://doi.org/10.1016/j.apt.2021.05.003

이 지수식의 전극 슬러리 보편 $k_E,d_\infty$는 not found. 원 논문 Grießl 등의 회귀식 전체 및 계수 원표는 접근 제한으로 not found; 이 보고서의 지수식을 그 논문의 식이라고 인용하지 않는다.

정지 후 재응집이나 점도 회복이 중요하다면 예를 들어 구조 변수 $z\in[0,1]$에

$$
\frac{dz}{dt}=(1-z)/t_{\rm rec}-b_z\dot\gamma_{\rm eff}^{\,q_z}z
$$

를 추가할 수 있다. $t_{\rm rec}$ [s], $q_z$ 무차원, $b_z$ [s^(q_z−1)]. 회복 및 파괴 항을 독립 시험으로 식별한다. 점도만으로 h, d, z를 동시에 역추정하지 않는다. 입자 파손 및 바인더 변화는 별도의 손상 상태로 모델링할 수 있으나 현 자료로 해당 계수를 확정하지 않는다. 배터리 슬러리 구조 및 전단 이력 연구: https://doi.org/10.1002/ente.202200545 ; https://doi.org/10.3390/batteries9120581 ; 흑연 손상에 관한 Huber, Adam, Grießl & Kwade (2022), Journal of Power Sources, 231455, https://doi.org/10.1016/j.jpowsour.2022.231455

### 3.4 균질화 시간의 해와 에너지 계산

설계안: 고정 조건, 추가 투입 없음, $k_h>0$, $k_E P/m>0$, 초기 상태가 목표보다 나쁜 경우,

$$
t_h=\frac{1}{k_h}
\ln\left(\frac{h_0-h_\infty}{h_{\rm lim}-h_\infty}\right),
$$
$$
t_d=\frac{m}{k_EP_{\rm fluid}}
\ln\left(\frac{d_0-d_\infty}{d_{\rm lim}-d_\infty}\right).
$$

$h_{\rm lim},d_{\rm lim}$은 제품/샘플링 사양의 허용 상한. 초기 충족 시 해당 시간은 0, 목표가 점근값 이하인데 초기 미충족이면 유한시간 달성 불가로 처리한다. 유변학 제약과 마지막 투입 후 유지 시간 $t_{\rm dwell}$까지 만족하는 가장 이른 시각을 선택한다. 두 상태만 있을 때는 $t_{\rm req}=\max(t_h,t_d)+t_{\rm dwell}$ (모든 조건이 이후 유지된다는 가정)이고, 고정동력 축에너지는 $P_{\rm fluid}t_{\rm req}$이다. 계수와 초기값이 주어지지 않으면 계산 결과는 unknown이지 임의 평균시간이 아니다.

다단계 레시피에서는 $t_{\rm req}$를 위 식 한 번으로 계산하지 않는다. 각 단계 이벤트 후 상태를 갱신하고 임계값을 재평가한다. 레시피 계획시간 $t_{\rm recipe}$, 품질 도달 예측시간 $t_{\rm quality}$, 실제 QA 승인시각 $t_{\rm release}$를 따로 기록한다.

### 3.5 계산 절차/공통 엔진 인터페이스

설계안:

1. 재료 로트·계량·초기 품질·장치 기하·레시피 입력과 단위, 계수 출처 및 유효범위를 검증한다.
2. 예정된 투입/속도 전환 시각에서 물리 적분 구간을 분할한다. 질량과 농도 이벤트를 먼저 반영한다. 정지 또는 건식 모드면 별도 부하식/계측값을 사용한다.
3. 습식 유동이 보정 범위에 있으면 $\eta_{\rm eff}, Re_g, Po, P_{\rm fluid}$를 계산한다. 토크 실측 모드, 단일축 상관식 예측 모드, 장치별 다변량 부하 지도 모드를 구분한다.
4. 에너지·필요시 열 장부를 갱신하고 h, d, z를 갱신한다. 계측된 전력은 예측 모델의 훈련/검증을 구별하여 사용한다.
5. 조건에 맞는 시료 품질 예측을 출력한다. 모든 종료 게이트가 만족되고 유지 조건을 충족한 경우에만 종료한다.
6. 범위 밖이나 식별 불능은 명시적으로 상태를 보류한다. 레시피 종료를 자동 품질 합격으로 치환하지 않는다.
7. 저장/복구 시 시간, 단계 인덱스, 성분별 질량, 온도, h/d/z 및 각 경계 에너지와 계수 버전을 보존한다. 공장 틱 사이의 투입/속도 전환 및 품질 도달 시각을 별도로 기록한다.

에너지 적분 예: 구간 일정값이면 $E_{j+1}=E_j+P_j\Delta t_j$, 연속 변화가 있을 때는 해당 구간을 세분하거나 적분법을 사용한다. 시간격자 절반으로 재실행해 수치오차가 전체 허용오차 예산의 할당분 이하인지 확인한다. 온도 영향이 크면 선택적으로

$$
m c_p\frac{dT_{\rm temp}}{dt}
=P_{\rm diss}+UA(T_{\rm jacket}-T_{\rm temp})-\dot m_{\rm evap}L_v
$$

를 일정 질량/혼합 체적에서 사용하고, 투입 구간에는 유입 엔탈피·질량 변화 항을 추가한다. $c_p$ [J/(kg·K)], $U$ [W/(m²·K)], $A$ [m²], $\dot m_{\rm evap}$ [kg/s], $L_v$ [J/kg]. 전력-열 변환 및 재킷 계수는 검증이 필요하다. 이 온도식은 제어체적 에너지 보존으로부터의 구현 후보이지 전극별 검증된 열 모델이 아니다. 해당 조성의 독립 열물성, 실제 $UA$의 공개 교반 시험 수치: not found.

## 4. (c) 발표된 계수·측정조건·실패 영역

### 4.1 독립 교반 공학 실험의 계수

| 물리 계수/관측 | 발표값 및 조건 | 사용 판정 및 출처 |
|---|---|---|
| Metzner–Otto 상수 | 원전의 평날 터빈 중심 상관. 다양한 비뉴턴 유체와 2–8 inch 터빈. 고전적 대표값은 후속 문헌에서 약 13으로 인용되나 기하에 따라 달라짐 | 단일 상수 보편화 금지. Metzner & Otto (1957), https://doi.org/10.1002/aic.690030103 ; Jain & Misumi (2024), https://doi.org/10.1080/00219592.2024.2387459 |
| Jain–Misumi의 $K_s$ 식 | paddle/경사 paddle: $K_s=a(1-n)^{-1.91}$, $a=3.4(\sin\theta)^{1.04}(D/T)^{0.867}$ (Eq. 23–24). HEC 수용액 약 1.75–3 wt%, 시험 n 약 0.48–0.62, 무배플 용기 $T=H=0.20$ m, 6날 paddle $D/T=0.25–0.75$, 4날 경사 paddle $D/T=0.35–0.45$ | 해당 시험 재료 및 형상 내 사용. 90° paddle에서 이 범위의 양 끝을 식에 넣으면 약 3.6–16.8(본 보고서 계산, 직접 측정 최소·최대값 아님). n→1로 외삽하면 특이해지므로 사용 금지. Jain & Misumi (2024), J. Chem. Eng. Japan, https://doi.org/10.1080/00219592.2024.2387459 ; https://ynu.repo.nii.ac.jp/records/2001363 |
| 난류 Rushton 터빈 동력수 | $Po=4.17\pm0.14$ (저자 보고 값), $Re>10^4$. 2 L 작업체적, 수용액/자당 용액, 150–450 rpm, 밀도 998.2–1286.5 kg/m³, 점도 0.89–58.5 mPa·s의 실험 범위 | 전극 슬러리 값이 아니다. 2017 Kaiser 등, Engineering in Life Sciences, Figs. 5–6. https://doi.org/10.1002/elsc.201600096 |
| 서로 다른 교반계의 난류 동력수 | 약 0.3–4.5, Re=10⁴에서 비교. 장치별 차이 | 위 Kaiser 등의 여러 일회용/재사용 교반계 시험. 배터리 공장 장치의 범위로 전용 금지. https://doi.org/10.1002/elsc.201600096 |
| $B_g$ 층류 계수 | 장치별 값 및 형상 상관을 측정하여 $Po Re$ 평탄부에서 구함. 실제 대상 전극 슬러리와 실제 임펠러 조합의 독립 $B_g$ 범위: not found | 2012년 Correlation of Power Consumption for Several Kinds of Mixing Impellers, Table 1–2의 형상별 상관 참고, https://doi.org/10.1155/2012/106496. 전문 접근 차단으로 표의 모든 세부 계수를 옮기지 않음 |
| $\alpha,\beta$ 혼합시간 또는 $k_h,k_E,d_\infty$ | 전극 슬러리에 공통이고 독립적으로 검증된 수치: not found | 추적자 방법론 Ascanio (2015), https://doi.org/10.1016/j.cjche.2014.10.022 ; 도전재 분산 실험 Kwade 등 (2023), https://doi.org/10.14356/kona.2023006 |

Jain–Misumi 연구에서 $K_s$는 n과 형상에 의존한다. 원전의 상수화 가정이 모든 교반기/유체에 적용되는지에 관해서는 조건부로 보아야 한다. 위 경험식은 전극 슬러리에 대한 계측이 아니며, HEC 수용액에서 얻은 값이 고농도 입자계에서도 유지된다는 근거는 not found. DOI 원문은 검색 색인에서 Eq. 23–24 및 방법을 확인했으나 발행사 전문 직접 요청은 차단되었다. 대학 저장소 서지/초록도 확인했다. https://www.tandfonline.com/doi/full/10.1080/00219592.2024.2387459 ; https://ynu.repo.nii.ac.jp/records/2001363

### 4.2 실제 배터리 슬러리 유변학 계수 사례

Reynolds 등 (2022), Energy Technology 10, 2200545, Table 2. 물 기반 흑연 음극 조성 시험에서 Cross 계열 + 항복 항의 적합값을 공개한다. 최종 음극 건조 조성은 흑연 95.25%, CMC 1.5%, SBR 2.25%, CB 1%, 최종 습윤 고형분 49.5 wt%로 보고되었다. 아래 두 행은 해당 논문 표의 구성별 회귀값이며 공장 일반 범위나 계측기 불확도가 아니다.

| 조성(논문 표의 성분명) | $\eta_\infty$ Pa·s | $\eta_0$ Pa·s | $\lambda_c$ s | $\tau_y$ Pa | $m$ |
|---|---:|---:|---:|---:|---:|
| graphite + CB + CMC | 0.0000 | 33.3819 | 0.7028 | 0.2158 | 0.1699 |
| graphite + CB + CMC + SBR | 0.0000 | 47.0182 | 0.6422 | 0.2794 | 0.4253 |

출처: https://doi.org/10.1002/ente.202200545 ; 공개 본문 Table 2, https://pure-oai.bham.ac.uk/ws/files/177835661/Energy_Tech_2022_Reynolds_Rheology_and_Structure_of_Lithium_Ion_Battery_Electrode_Slurries.pdf

즉 두 행에 한정해 $\eta_0=33.3819–47.0182$ Pa·s, $\lambda_c=0.6422–0.7028$ s, $\tau_y=0.2158–0.2794$ Pa, $m=0.1699–0.4253$이라는 관측된 회귀값 범위를 얻는다. 0.0000은 표의 반올림 정밀도 값이며 실제 고전단 점도가 정확히 0이라는 의미가 아니다. 이 값들을 임의의 양극 NMP 슬러리나 다른 고형분/바인더 분자량으로 넘기지 않는다. 논문의 양극과 음극의 차이 자체가 재료별 식별을 요구한다. 위 범위의 출처는 동일 Table 2.

독립 식별 실험 제안:

- 알려진 뉴턴 표준액과 대상 임펠러로 회전수별 토크를 측정하여 $B_g$ 및 $Po(Re)$를 먼저 결정한다.
- 같은 재료의 독립 유변학 곡선을 측정한다. 비뉴턴액의 토크로 $K_s$를 보정한다. 단일 power-law 층류 동력 데이터만으로는 $B_g K K_s^{n-1}$의 곱이 보이므로 세 계수를 독립 식별할 수 없다(위 식의 대수적 결과). $n=1$이면 동력에서 $K_s$가 사라진다.
- 고정 농도에서 서로 다른 속도와 시간의 위치별 CV 및 응집체 크기를 측정하여 $k_h,h_\infty$ 및 $k_E,d_\infty$를 맞춘다. 마지막 점만으로 초기값과 완화율과 점근값을 동시에 추정하지 않는다.
- 투입 순서 시험은 다른 변수의 동시 변경을 피하도록 설계하고, 반복시험으로 계수 추정 불확도를 보고한다.

### 4.3 동력과 품질 모델의 운전 범위 및 거부 조건

| 조건 | 근거/문제 | 대응 |
|---|---|---|
| 형상·충전량·Re 범위 밖 | 형상별 동력수 및 유효 전단 상수 변동. https://doi.org/10.1080/00219592.2024.2387459 ; https://doi.org/10.1002/elsc.201600096 | 장치별 보정 범위의 외삽 거부 |
| 항복/정체 영역, 전체 유동이 안 되는 페이스트 | 유효 전단 대표값으로 공간 혼합을 보장 못 함. 실제 고형분 농축 혼합에서 국소 플라스틱 거동 관찰. https://doi.org/10.3390/batteries9120581 | 정체 구획 또는 장치 전용 부하 모델; 위치별 채취로 확인 |
| 단순 전단박화 이외 점도 plateau·전단농화·이력 의존 | Haberzettl 등 Fig. 6, Reynolds 등 Table 2. https://doi.org/10.3390/batteries9120581 ; https://doi.org/10.1002/ente.202200545 | Cross/HB/구간별 측정곡선, 필요시 구조 상태; 범위 밖 표시 |
| 같은 E라도 강도/교반기 차이 | Kwade 등 Fig. 9. https://doi.org/10.14356/kona.2023006 | 장치·팁속도 조건별 $k_E,d_\infty$; 공통 energy-only 모델 금지 |
| 건식·습윤 전환, 반죽, 볼밀·유성·팬/로터 | 실제 장치 구조 및 혼합 방식이 다름. https://doi.org/10.3390/batteries9120581 ; https://doi.org/10.3390/polym13224033 ; https://doi.org/10.14356/kona.2023006 | 실측 부하 지도 또는 별도 모델 |
| 과도한 혼합 및 재료 손상 | 흑연 처리 강도에 따른 입자 변화 연구. https://doi.org/10.1016/j.jpowsour.2022.231455 | 손상 게이트/미검증 상태 도입, 무한 혼합이 최적이라는 결론 금지 |
| 투입 순서 변경/새 원료 | Takeno 등 및 Haberzettl 등. https://doi.org/10.5796/electrochemistry.21-00076 ; https://doi.org/10.3390/batteries9120581 | 단계 이력 보존, 조성 같아도 재보정 |
| 기포·자유표면 와류·증발·온도변화 | 단순 비기포 단일상 상관의 가정이 달라짐. Kaiser 등 비통기 시험 조건. https://doi.org/10.1002/elsc.201600096 | 밀도/열/기체 경계 계측, 부하 지도 별도 |
| 점도 또는 토크 평탄부만으로 완료 | Cushing 등 Figs. 2–3. https://doi.org/10.3390/polym13224033 | CV/입도 등 독립 측정 필수 |

추가 무차원 진단값(설계안): 항복응력/점성응력 비 $Bi=\tau_y/[K(K_sN)^n]$, 자유표면 효과의 대표 $Fr=N^2D/g_0$, $g_0$ [m/s²]. 서로 다른 문헌 정의가 있을 수 있어 이 정의를 메타데이터에 저장한다. $Bi$가 커질 때 전역 유동 여부를 토크만으로 단정하지 않는다. 배터리 전극 슬러리 전반에 보편적인 $Bi$ 또는 $Fr$ 거부 문턱의 공개 실험 검증값: not found. **정량 거부 기준은 실제 계수의 검정 영역 및 해당 장치 데이터로 설정**한다.

## 5. (d) 공개 데이터: 혼합 곡선과 독립 품질 측정의 연결

### 5.1 사례 A — 단계별 실제 전력 곡선, 최종 점도: Haberzettl 등

Haberzettl, Filipovic, Vrankovic & Willenbacher (2023), Batteries 9(12), 581. DOI https://doi.org/10.3390/batteries9120581
공개 논문: https://www.mdpi.com/2313-0105/9/12/581
KIT 저장소: https://publikationen.bibliothek.kit.edu/1000167398
저자 공개 PDF(그림·표 확인에 사용): https://www.mvm.kit.edu/download/ame/AME_Haberzettl%20et%20al.%20Mischbedingungen%20Anodenslurries%20CMC-Adsorption%20Rheo_%20Beschichtung_%20Zelltests%20Batteries%2030.11.23.pdf
보충자료 주소: https://www.mdpi.com/article/10.3390/batteries9120581/s1

시험: Eirich EL1의 팬/로터/스크레이퍼 계통, 실온 약 22°C. CMC는 2 wt% 용액으로 미리 용해. 고형분 건조 기준 조성은 graphite 86.58%, SiOx 9.62%, CB 2%, CMC 0.9%, SBR 0.9%. 최종 슬러리 고형분 60 wt%. 중간 고형분 HSCM을 60, 63, 66, 69 wt%로 변경했다. 아래 속도·시간은 Fig. 2의 시험 레시피이다.

| 구간 | 조작 | 로터 끝속도 m/s | 활성 혼합시간 min |
|---|---|---:|---:|
| 건식 예혼합 | 활물질 및 CB | 10 | 1 |
| 고형분 혼합 준비 | CMC 용액 및 물 투입 후 저속 | 1.3 | 2 |
| 고형분 농축 혼합 | 60/63/66/69 wt% 조건 | 20 | 10 (69 wt%는 추가 2분) |
| SBR 투입 | 저속 | 1.3 | 1 |
| SBR 혼합 | 고속 | 10 | 4 |
| 최종 물 투입 | 저속 | 1.3 | 1 |
| 최종 균질화 | 고속 | 10 | 5 |

60/63/66 wt% 조건의 활성 교반시간 합은 24분(건식 1분 포함), 습식 23분이다(표의 산술합). 투입/중단 시간을 포함한 Fig. 5의 실제 시간축과 같지 않다. P-Low 비교 조건은 60 wt% 고형분 혼합에서 낮은 로터 끝속도 3 m/s를 사용한다. 출처: 위 DOI, Fig. 2 및 보충 Fig. S1.

**공개 전력 곡선:** Fig. 5(a–d), P60/P63/P66/P69. 로터 구동기의 시간별 전기 입력 및 단계 표시가 있다. 고형분 농축 구간에서 전력 변화와 69 wt% 조건의 불규칙 부하가 관측된다. P69의 초기 혼합 곤란은 단순 정상 유체 상관의 적용 한계 사례이다. 건식의 별도 전력 곡선 및 축 토크 원시 시계열은 not found. Fig. 5와 Table 2를 함께 사용하되 전기를 축일과 혼동하지 않는다.

**공개 수치 표:** Table 2, 단계별 무부하 제외 비에너지의 합. 단위 Wh/dm³. 분모는 각 단계 슬러리 체적; 최종 제품 부피로 일괄 나눈 값으로 재해석하지 않는다.

| 실험 조건 | 보고된 단계별 비에너지 합 Wh/dm³ | SBR 추가 혼합 구간 Wh/dm³ |
|---|---:|---:|
| P60 | 29.1 | 3.0 |
| P63 | 45.0 | 4.1 |
| P66 | 59.0 | 7.7 |
| P69 | 85.9 | 31.9 |
| P-Low | 11.5 | 0.6 |

출처: 위 논문 Table 2. $E_r$ 및 무부하 보정 경계·단계 부피 $V_r$를 동일하게 재현하여 비교한다. 모든 행은 논문의 실험값이며 가동 최적값이 아니다.

**짝지어진 품질 데이터:** Fig. 6의 최종 슬러리 점도–전단속도 곡선, Fig. 7의 상등액 유변학, 논문의 흡착 및 건조 전극 관찰. 최종 고형분이 같더라도 점도와 거동이 달라지며, 높은 고형분 혼합 조건은 단순한 전단박화 곡선 하나로 표현하기 어렵다. 다만 Fig. 5의 매 시각에 대응하는 위치별 탄소 농도 또는 응집체 입도 곡선은 not found; 최종 품질과 전력 이력의 배치별 짝이다.

측정조건: MCR 302e 회전 유변계, 50 mm 평행판, 0.3 mm 간극, 25°C; 전단속도 sweep 약 0.05–1000 s⁻¹, 전단응력 sweep 약 0.01–1000 Pa. 논문에 명시된 sweep 및 전처리 절차를 복제해야 한다. 출처: 위 논문 방법절 및 Fig. 6. 실제 장비 토크/전력 교정 성적서, 해당 데이터 점별 유변계 절대 불확도, 반복 배치별 원시 숫자 CSV 및 공간 CV 시계열: **not found**. 발행사 직접 열기는 일부 접근제한이 있었고, 저자 공개 PDF의 그림·표 및 색인 본문을 대조했다.

활용 판정: 에너지/전력 경로 및 최종 점도 게이트의 공개 검증 후보 A급. 공간 균일성 도달시간의 검증 데이터로는 불충분.

### 5.2 사례 B — 시간·비에너지·CB 응집체 크기의 짝: Kwade 등

Arno Kwade, Marcel Möller, Jannes Müller, Jutta Hesselbach, Sabrina Zellmer, Stefan Doose, Julian Mayer, Peter Michalowski, Malcolm Powell & Sandra Breitung-Faes (2023), Comminution and Classification as Important Process Steps for the Circular Production of Lithium Batteries, KONA Powder and Particle Journal 40, 50–73. https://doi.org/10.14356/kona.2023006
공개 전문: https://www.jstage.jst.go.jp/article/kona/40/0/40_2023006/_html/-char/en

§4.1 Fig. 9는 저자들이 제시한 배터리 슬러리 CB 분산 비교 예이다(논문 형식은 리뷰). 무부하를 뺀 장치 전기 에너지를 슬러리 질량으로 나눈 비에너지 [kJ/kg slurry]와 CB 체적기준 중앙입도 [µm]의 관계가 표시되어 있으며, 각 시험의 점은 왼쪽부터 15, 30, 45, 60 min의 혼합시간이다. 실험 장치 Dispermat AE03 dissolver와 NETZSCH PMH10 유성 교반기의 결과가 구분된다. Fig. 9의 조건은 dissolver 0.6 L 및 6/9/12 m/s, 유성 교반기 5 L 및 15.24/20.32/25.39 m/s, 70 wt% 고형분 NMP 슬러리이며 건조 조성 NCM111 95.5%, CB 1.5%, 도전성 흑연 0.75%, PVDF 2.25%로 제시된다. 숫자와 조건은 Fig. 9/§4.1에 한정한다.

그림에서 dissolver는 시험 범위 안에서 비에너지 중심의 관계로 표현되는 반면 유성 교반기는 강도별 도달 크기가 달라진다. 따라서 동일 비에너지라는 이유만으로 두 기계를 같은 응집 해체 모델로 묶을 수 없다. 이것은 **특정 실험의 결과**이지 모든 dissolver에서 팁속도와 농도가 중요하지 않다는 주장이 아니다.

공개 원위치: Fig. 9 (x: specific energy, y: CB size, 심볼: 시간). 원시 점별 파일 링크는 **not found**. 논문 페이지에는 2024-03-01 데이터 가용성 항목 추가가 표시되어 있으나, 이번에 열어 읽을 수 있었던 HTML에서 실제 Fig. 9 숫자 파일과 그 교정/반복 측정 데이터는 확인되지 않았다. https://www.jstage.jst.go.jp/article/kona/40/0/40_2023006/_article/-char/en

장치별 실측 토크, 전력 곡선의 전체 시계열, 응집체 입도 장치의 교정 불확도, 동일 시각·여러 공간의 CV: **not found**. 그림 좌표 추출을 할 경우 원시값이 아니라 디지털화 추정값이라는 플래그를 붙이고 축 눈금/픽셀 분해능의 추가 오차를 보고한다. 본 조사에서 좌표를 숫자로 추출하지 않았다.

관련 원 연구: Grießl, Huber, Scherbauer & Kwade (2021), Advanced Powder Technology 32, 2280–2288, https://doi.org/10.1016/j.apt.2021.05.003. 도전재 분산 과정의 공정 조건과 모델 연구이지만, 이번 검색에서 회귀 계수 원표 및 충분한 원시 시계열을 확보하지 못했다: not found.

활용 판정: 응집체 크기–비에너지–시간 상태 모델의 공개 그림 검증 후보. 순수 공간 균질성, 실측 전력 이력 및 불확도까지 모두 갖춘 데이터는 아님.

### 5.3 사례 C — 시간별 점도와 시료 영상: Cushing 등

Alex Cushing, Tianyue Zheng, Kenneth Higa & Gao Liu (2021), Viscosity Analysis of Battery Electrode Slurry, Polymers 13(22), 4033. https://doi.org/10.3390/polym13224033
공개 기관 PDF: https://escholarship.org/content/qt59r8b6r5/qt59r8b6r5.pdf
서지/초록: https://pubmed.ncbi.nlm.nih.gov/34833332/

물–흑연–CB–CMC 슬러리를 실험실 용기 회전 방식으로 혼합하며, 약 300 rpm, 2 mm ZrO₂ 볼 30개, 약 23°C 등 방법절 조건을 제시한다. Brookfield DV-E, HB-3 스핀들, 약 5 mL 시료, 반복 측정 조건이 보고된다. Fig. 2의 시간–점도 비교(측정 스핀들 10 rpm)와 Fig. 3의 2 h/4 h 혼합 미세구조 영상(여러 배율)이 공개되어 있다. 장치의 혼합 rpm과 유변 측정 rpm은 다르다.

핵심 실험 해석: 점도에 나타나는 안정화와 미세구조의 안정화 시점이 달랐다. 따라서 점도 plateau는 균질화 판정의 충분조건이 아니다. 영상은 벌크 전역의 정량 CV가 아니라 특정 관측 시야이므로, 이 결과를 공간 농도 허용오차로 바꾸면 안 된다.

한계: Fig. 2와 본문 조성 표기에서 CB 비율 등 해석이 일치하지 않는 부분이 있어 정확한 배치 재현 조성으로 채택하지 않았다. 원 PDF 텍스트와 초록을 읽었으나 PDF 그림 스크린샷 요청은 실패하여 영상의 세부 화소/수치를 직접 분석하지 않았다. 해당 논문의 혼합 토크, 소비전력, 점별 원시 CSV, 실제 실험기 교정 및 시료 위치별 불확도: not found.

DV-E 제조사 계측 참고자료: https://www.brookfieldengineering.com/-/media/ametekbrookfield/manuals/lab%20viscometers/dve%20instructions.pdf?la=en ; 제조사 표준 스핀들 조건의 일반 정확도 표기는 읽기값 자체가 아닌 full-scale 기준 약 ±1%이다. 해당 논문의 실제 오차나 해당 시료 측정범위와 동일시하지 않는다. 기기 매뉴얼 전문 및 논문의 실제 교정기록 대조: not found.

활용 판정: 점도 단독 종료 규칙에 대한 반례 및 독립 영상 측정 필요성 확인. 이 자료로 축에너지 모델을 식별할 수 없다.

### 5.4 사례 D — 투입 순서와 최종 유변학/미세구조: Takeno 등

Mitsuhiro Takeno, Seiji Katakura, Kohei Miyazaki, Takeshi Abe & Tomokazu Fukutsuka (2021), Relation between Mixing Processes and Properties of Lithium-ion Battery Electrode-slurry, Electrochemistry 89(6), 585–589. https://doi.org/10.5796/electrochemistry.21-00076
공개 전문: https://www.jstage.jst.go.jp/article/electrochemistry/89/6/89_21-00076/_html/-char/en

Mg-LCO/AB/PVDF 건조 질량비 97:1:2, 96:2:2, 95:3:2를 비교한다. HIVIS MIX 2P-03의 레시피 Fig. 1은 두 경로를 제시한다.

| 순서 | Process 1 | Process 2 |
|---|---|---|
| 초반 | 활물질+AB를 먼저 혼합, NMP로 고농도 반죽, 30 rpm 30 min | AB+NMP 95 rpm 10 min |
| 중반 | NMP 추가 95 rpm 10 min | PVDF/NMP 추가 95 rpm 10 min |
| 후반 | PVDF/NMP 추가 95 rpm 10 min | Mg-LCO/NMP 추가 95 rpm 10 min |

Table 1에는 전단속도 0.01 s⁻¹와 1 s⁻¹의 정상점도비 $TI=\eta(0.01)/\eta(1)$ (무차원, 논문 정의)이 있다. 이 지표를 시간 의존 틱소트로피의 완전한 동역학 계수로 해석하지 않는다.

| AB 건조 wt% | Process 1 TI | Process 2 TI |
|---:|---:|---:|
| 1 | 2.6 | 31.2 |
| 2 | 4.8 | 13.4 |
| 3 | 39.5 | 70.5 |

Fig. 3에서 3 wt% AB 건조 전극의 SEM으로 Process 1의 약 10 µm AB 덩어리와 Process 2의 상대적 균일성이 비교된다. Fig. 5는 저장탄성률, Fig. 6은 슬러리 전기적 체적저항을 보고한다. 유변 시험은 TA Instruments ARES, 25°C, 50 mm cone-plate, 각도 0.02 rad. 위 레시피와 수치 모두 해당 전문 §2–3, Fig. 1, Fig. 3, Table 1에서 확인.

한계: 건조 전극 SEM은 슬러리 전체 공간 CV의 동시 직접 측정이 아니며, 저자들은 공통 건조 조건에 기초해 슬러리 분산 차이로 해석한다. 두 경로에서 회전수, 시간, 중간 고형분 및 순서가 동시 변경된다. 순서 하나의 인과계수, 혼합 전력/토크, 시계열 점도, 영상 통계와 실제 계측 불확도: not found.

활용 판정: 투입순서에 따른 상태 모델의 구조 및 최종 품질 검증. 전력·균질화 시간 동시 검증에는 부족.

### 5.5 사례 E — 조성별 독립 유변학: Reynolds 등

Carl D. Reynolds, Sam D. Hare, Peter R. Slater, Mark J. H. Simmons & Emma Kendrick (2022), Rheology and Structure of Lithium-Ion Battery Electrode Slurries, Energy Technology 10, 2200545. https://doi.org/10.1002/ente.202200545
공개 원문: https://pure-oai.bham.ac.uk/ws/files/177835661/Energy_Tech_2022_Reynolds_Rheology_and_Structure_of_Lithium_Ion_Battery_Electrode_Slurries.pdf

예를 들어 양극 NMC622/PVDF/CB의 건조비 96/2/2 및 최종 고형분 60 wt%와 수계 흑연계 음극 49.5 wt%를 각각 시험했다. 원문의 Experimental 및 Table 2는 제조 이력과 구성별 유변 모델 적합 결과를 제공한다. 이는 실제 공정 조건의 독립 점도 시험을 모델 입력으로 넣는 데 유용하다. 4.2절에 수치 예를 제시했다. 최종 유변학과 실제 혼합 동력 동시 시계열 및 계측 불확도 원자료는 not found.

### 5.6 데이터 품질 판정표

| 자료 | 입력 이력 | 전력/에너지 | 입도/공간/유변 | 원시 데이터 위치 | 이번 확보 수준 |
|---|---|---|---|---|---|
| Haberzettl 2023 | 단계별 속도·시간·농도 Fig. 2 | Fig. 5, Table 2 | 최종 점도 Fig. 6, 상등액 Fig. 7 | https://doi.org/10.3390/batteries9120581 | 배치별 짝지어진 그림·수치 표, 원시 CSV/계측 불확도 not found |
| Kwade 2023 | Fig. 9 각 장치 속도와 15/30/45/60 min | Fig. 9 순비에너지 | CB 입도 | https://www.jstage.jst.go.jp/article/kona/40/0/40_2023006/_html/-char/en | 시간별 짝지어진 그림, 위치별 CV/원시 파일/불확도 not found |
| Cushing 2021 | 혼합시간, 방법절 | not found | Fig. 2 점도, Fig. 3 영상 | https://escholarship.org/content/qt59r8b6r5/qt59r8b6r5.pdf | 점도와 영상, 조성 재현·전력·교정 불완전 |
| Takeno 2021 | Fig. 1 | not found | Table 1, Figs. 3, 5, 6 | https://www.jstage.jst.go.jp/article/electrochemistry/89/6/89_21-00076/_html/-char/en | 투입 이력과 최종 품질, 중간 이력/불확도 not found |
| Reynolds 2022 | Experimental | not found | Table 2 및 점도 곡선 | https://doi.org/10.1002/ente.202200545 | 독립 유변 회귀값, 동력 짝 not found |

**증거 결론:** 공개된 동력–유변학 및 시간–비에너지–응집체 크기 사례는 찾았다. 그러나 동일한 배치에서 시간별 토크·속도·전력·공간별 조성·응집체 크기·유변학·실제 교정 불확도를 모두 공개한 완전한 정량 벤치마크는 not found. 없는 증거를 서로 다른 논문의 데이터를 같은 배치처럼 결합하여 만들지 않는다.

## 6. 계측 불확도 및 실험 계획

### 6.1 공개 계측 근거와 한계

Kaiser 등 (2017)의 소형 교반계에서 공기 베어링의 마찰손실을 토크 계측 범위의 0.5% 미만으로 낮춘 시험 및 Rushton 동력수 4.17±0.14는 실제 계측 방법의 참고치다. 이 ±값의 의미를 전극 슬러리 토크계의 표준불확도나 95% 신뢰구간으로 치환하지 않는다. https://doi.org/10.1002/elsc.201600096

Jain & Misumi의 토크 계측 방법과 관련된 UNIPULSE TM320의 제조사 표시 비선형성 0.02% FS ±1 digit는 모니터 사양이지 센서, 설치, 샘플링, 영점 및 타레를 포함한 전체 실험 정확도가 아니다. https://www.unipulse.com/product/tm320/ ; https://doi.org/10.1080/00219592.2024.2387459

불확도 일반 원칙의 출처: Taylor & Kuyatt (1994), NIST Technical Note 1297, Guidelines for Evaluating and Expressing the Uncertainty of NIST Measurement Results. https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty

### 6.2 불확도 전파식

측정값 벡터 $\mathbf x$, 공분산 행렬 $\Sigma_x$, 유도량 $y=f(\mathbf x)$일 때 1차 근사:

$$
u_y^2=\nabla f^\mathsf{T}\Sigma_x\nabla f .
$$

$u_y$는 표준불확도, 확장불확도 $U_y=k_{\rm cov}u_y$이며 적용한 포함계수, 분포 및 포함확률 근거를 기록한다. NIST TN1297 위 URL.

토크/회전수의 독립성 가정 하에 $P=2\pi N\Gamma$이면

$$
u_P^2=(2\pi\Gamma)^2u_N^2+(2\pi N)^2u_\Gamma^2.
$$

$\Gamma=\Gamma_{\rm meas}-\Gamma_0$의 경우 각 표준불확도 및 공분산, 필요시 가속 항 오차도 포함한다. 같은 영점/교정으로 얻은 여러 시간점은 독립이라고 가정하지 않는다. $E=\sum P_j\Delta t_j$에 대해 시간간격 오차를 무시할 수 있는 경우

$$
u_E^2=\sum_j\sum_k\Delta t_j\Delta t_k
\operatorname{Cov}(P_j,P_k).
$$

마지막 질량을 분모로 쓰는 e의 불확도는 독립 가정에서 $(u_e/e)^2=(u_E/E)^2+(u_m/m)^2$. Po의 분모에 N³,D⁵가 있으므로 같은 독립 가정에서

$$
(u_{Po}/Po)^2=(u_P/P)^2+(u_\rho/\rho)^2+
9(u_N/N)^2+25(u_D/D)^2.
$$

이 식에서 P를 같은 N으로 계산한 경우 공분산을 포함하는 원식으로 돌아간다. 위 수식들은 정의식에 NIST 오차 전파를 적용한 결과이며, 특정 장비에 대한 불확도 실측 수치가 아니다.

### 6.3 권장 현장 계측 계약

| 계측 대상 | 기록/보정 요구 | 주의 |
|---|---|---|
| 질량/고형분 | 원료 로트·저울 교정·건조 온도/시간·반복·회수 손실 | ISO 3251:2019 적용 가능성 검토, https://www.iso.org/standard/73848.html |
| 토크/속도/전력 | 회전수 동기화, 양방향 영점, 타레, 교정, 분해능, 가속 및 구동 경계 | https://doi.org/10.1002/elsc.201600096 |
| 점도/항복/탄성률 | 온도, 전단 이력, 시료 장착, slip/기포/침강 여부, 기기 유효 토크 범위 | ISO 3219-2:2021, https://www.iso.org/standard/76033.html |
| CB 입도 | 분포의 대상·가중 기준, 희석/초음파 조건, 광학 모델, 원시 분포·반복 | ISO 13320:2020, https://www.iso.org/standard/69111.html ; https://doi.org/10.14356/kona.2023006 |
| 공간 분산 | 고정 위치, 샘플 크기와 방향, 채취 후 분석까지 경과시간, 성분분석과 배치 반복 | 추적자 측정 한계, https://doi.org/10.1016/j.cjche.2014.10.022 |
| 데이터 그림 디지털화 | 원본 DOI, 그림 번호·축(선형/로그)·단위, 픽셀 보정, 추출 좌표와 추출 오차 | 설계안, 원시 계측 불확도를 대체하지 못함 |

전극 슬러리용 실제 위치별 샘플 수, 시험기 교정오차 및 정해진 보편 허용오차의 표준화된 숫자는 not found. 현장에서는 예를 들어 상·중·하 및 중심·벽 측의 고정 구획을 사전에 등록하고, 실제 채취 가능성/대표성에 맞추어 독립 배치 수와 위치 수를 정한다. 위치 순서와 휴지시간, 희석의 영향 및 채취로 인한 교란을 시험한다. 이 샘플 설계는 본 보고서의 권고이지 발표된 배터리 표준은 아니다.

## 7. (e) 보류 검증(held-out validation) 계약

### 7.1 공개 자료에 대한 검증 설계

목표는 보정 곡선 적합과 독립 예측을 분리하는 것이다. 아래는 프로토콜이며 실제 독립 검증을 수행하여 합격했다는 뜻이 아니다. 공개 논문의 결과를 조사자가 이미 읽었으므로 이 조사 자체는 블라인드가 아니다. 차후 별도 평가자가 보정 자료와 검증 출력을 분리하여 재실행하거나 새로운 반복 배치 결과를 잠근 상태에서 예측해야 진정한 사전 검증이 된다.

**H1: Haberzettl P63 보류 사례.** P60 및 P66만 모델 보정에 사용하고 P63의 전력/에너지/점도 출력은 평가용으로 제외한다. P-Low는 별도 속도 변동 시험으로 분리하고, P69는 교반 불능/페이스트 상태의 범위 밖 판정용으로 분리한다. 출처: https://doi.org/10.3390/batteries9120581 ; Fig. 2, Fig. 5, Table 2, Fig. 6.

P63의 공개 입력 이력:

- 장치 Eirich EL1, 해당 논문의 기하·로터 경계, 실온 약 22°C, 최종 건조 성분 graphite/SiOx/CB/CMC/SBR=86.58/9.62/2/0.9/0.9 wt%, 최종 고형분 60 wt%, 중간 HSCM 63 wt%, CMC 2 wt% 사전 용해액.
- 활성 단계의 시간 원점으로부터: 0–60 s 건식 10 m/s, 60–180 s CMC/물 저속 1.3 m/s, 180–780 s 고형분 혼합 20 m/s, 780–840 s SBR 저속 1.3 m/s, 840–1080 s SBR 10 m/s, 1080–1140 s 물 저속 1.3 m/s, 1140–1440 s 최종 10 m/s. 이 시각들은 Fig. 2의 활성 혼합시간을 단위변환하여 합산한 것으로 투입 정지 시간을 포함하지 않는다. 실제 전력 곡선 시간축을 비교하려면 Fig. 5의 이벤트 기준과 투입 정지 원시 로그를 얻거나 단계별 활성 시간축으로 정렬한다. 완전한 실제 투입 시간 로그: not found.
- 모델 초기 질량 및 부피, 계량 이력, 실제 로터 지름/자전, 팬/스크레이퍼 이력, 타레를 동일 경계로 재현한다. 해당 시험의 모든 독립 원시 입력이 공개된 것은 아니므로 누락된 항목은 not found 또는 별도 계측으로 남긴다.

예측 대상: (i) 단계별 로터 순전력 [W] 대 시간 [s], (ii) Table 2와 같은 정의의 단계별 및 총합 비에너지 [Wh/dm³], (iii) 최종 점도 곡선 [Pa·s] 대 지정 전단속도 [s⁻¹] (예: 해당 논문 Fig. 6 범위 안의 사전 고정 공통 전단 격자), (iv) 실제 반복 배치를 추가할 경우 위치별 CV, 응집체 입도와 균질화 도달시간.

공개 표만으로 동작하는 제한적 비교 기준(설계안): P60/P66의 단계별 비에너지 합에 중간 고형분 63%의 선형 보간을 적용하면

$$
\widehat e_{\Sigma,63}=29.1+
(59.0-29.1)\frac{63-60}{66-60}=44.05\ {\rm Wh/dm^3}.
$$

이는 공개된 두 보정 행의 대수적 계산이고, P63 관측값을 이미 알고 있는 상태에서 설정한 **후향적 기준선**이다. 사전 블라인드 검증 점수로 제출하지 않는다. 또한 에너지 표 보간만으로 h/d, 실제 혼합시간 또는 축일이 예측되었다고 주장하지 않는다. 완전한 동력/품질 모델의 계수 식별 및 독립 합격 결과: not found.

**H2: Kwade Fig. 9의 장치·속도 보류 사례.** 예를 들어 0.6 L dissolver의 6 및 12 m/s의 네 시점으로 지수 모델의 공통 계수를 보정하고 9 m/s의 15, 30, 45, 60 min 전 시점(비에너지 및 CB 입도)을 한 시험군으로 보류한다. 유성 교반기는 별도의 조건별 계수를 식별하며 다른 장치로의 전이를 보류 시험으로 평가한다. 조성·장치·시간은 §5.2. 출처: https://doi.org/10.14356/kona.2023006
입력 예측 모드 A는 측정된 비에너지를 입력해 d만 검증하며, 모드 B는 속도 이력으로부터 전력/비에너지까지 예측하여 d를 동시에 검증한다. A를 B의 정확도라고 보고하지 않는다. Fig. 9 원시 수치와 불확도를 확인하지 못했으므로 실제 보정 및 수치 오차 계산: not found.

### 7.2 진정한 독립 검증을 위한 현장 반복 배치 H3

설계안: 동일 원료 계열·실제 생산용 교반기에서 위 P63 경로와 동일하거나, 생산라인의 중간 고형분 및 투입 경로를 명시한 새 레시피를 사용한다. 먼저 별도 보정 배치에서 뉴턴 유체 부하 지도, 유변학 및 h/d 곡선을 측정한다. H3는 보정에 쓰지 않은 원료 로트 또는 미공개 배치로 지정한다.

입력 로그: $(t,N_j,\Delta m_i,T_{\rm temp},p_{\rm vac},V,m)$를 물리 초 단위로 저장하고 기하, 실제 초기 CV·입도, 재료의 독립 유변계수, 냉각 경계를 함께 고정한다. 테스트 데이터 관리자가 결과를 봉인하고 예측기에는 입력 이력 및 초기 독립 측정만 제공한다. 동일 시험의 최종 유변학 및 토크 출력으로 매개변수를 다시 맞추지 않는다.

권장 관측: 단계 전환 직전/직후, 혼합 중 사전 정의 시각, 종료 후보 및 휴지 후의 시료를 채취한다. 온라인 토크·전력과 오프라인 시료 시각을 동기화한다. 질량·기하·계측기의 실제 값이 지정되기 전에는 절대 에너지/시간 숫자를 만들어 넣지 않는다.

검증 목표 시간:

$$
t_{\rm obs}=\inf\{t\ge t_{\rm last\,feed}:
h(t)\le h_{\rm lim},\, d(t)\le d_{\rm lim},\,
\mathbf y_\eta(t)\in A_\eta
\ \text{for the defined dwell window}\}.
$$

$A_\eta$는 후속 공정으로부터 사전에 승인받은 점도/항복/탄성률 허용영역. 실제 이산 샘플에서 도달시간은 마지막 실패 시각과 최초 합격 확인 시각 사이의 구간으로 기록한다. 이 구간을 무시하고 확정 정답 초 단위로 만들지 않는다. 종료까지 도달하지 않으면 우측 검열(미도달)로 분리한다. $t_{\rm pred}$와 실측 승인시간을 비교할 때 샘플링 지연과 QA 대기를 별도 기록한다.

### 7.3 오차의 정의 및 단위

| 항목 | 오차/점수 | 단위 및 분모 |
|---|---|---|
| 전력 곡선 | $\mathrm{RMSE}_P=\sqrt{\sum_{j=1}^{q}(\widehat P_j-P_j)^2/q}$ | W, 사전 고정 공통 시간점 q. 시간 간격 다르면 $\sqrt{\sum_j\Delta t_j(\widehat P_j-P_j)^2/\sum_j\Delta t_j}$ |
| 에너지 | $\widehat E-E_{\rm obs}$ 및 $100(\widehat E-E_{\rm obs})/E_{\rm obs}$ | J 또는 Wh, 상대 %, 실측 양수 E 분모 |
| 비에너지 | $\widehat e-e_{\rm obs}$ | Wh/dm³ 또는 kJ/kg, 같은 경계/분모 |
| 입도 | $\widehat x_{50,3}-x_{50,3}$, $x_{90,3}$도 동일 | µm |
| 공간 균일성 | $100(\widehat h-h_{\rm obs})$ | CV의 percentage point, 정해진 성분·시료 가중치 |
| 유변 곡선 | $\sqrt{\sum_{j=1}^l(\ln(\widehat\eta_j/\eta_j))^2/l}$ 및 전단속도별 $\widehat\eta_j-\eta_j$ | 무차원 log ratio 및 Pa·s; 양의 점도, 사전 고정 전단 격자 l |
| 항복응력 | $\widehat\tau_y-\tau_{y,\rm obs}$ | Pa, 동일 측정 정의 |
| 균질화 시간 | $\widehat t_{\rm req}-t_{\rm obs}$ | s, 실측 도달시간 구간 및 미도달 별도 |
| 제품 합격 판정 | false accept, false reject, 미판정 | 분모=각 실제 부적합/적합 배치 수, 미판정도 별도 보고 |

위 지표는 본 보고서가 제안한 검증 정의이다. 검증 데이터의 수가 시계열 점 수인지 독립 배치 수인지 구분한다. 시계열 다수 점을 독립 반복 배치처럼 처리하지 않는다. 실제 반복 배치의 에너지 및 시간 오차 분포: not found.

### 7.4 결과를 보기 전에 허용오차를 결정하는 법

**사전 등록(설계안):** 보정에 사용한 데이터, 보류 대상, 모델 식, 파라미터/버전, 관측 경계 및 분모, 평가 시각/위치, 불확도 계산법, 최대 허용오차를 보고서 또는 검증 계약으로 봉인한다.

- 시간 허용 $\delta_t$ [s]: 생산 계획이 허용하는 작업 완료시각 오차 및 다음 공정 버퍼에서 정한다. 전체 레시피 길이의 임의 백분율을 보편 규칙으로 강제하지 않는다.
- 에너지 허용 $\delta_E$ [J] 또는 $\delta_e$ [Wh/dm³]: 설비/배치 비용 결정을 바꾸지 않는 최대 오차를 원가 담당이 사전 승인한다. 일정한 전력단가 $p_E$ [원/kWh]의 단순 비용 경계라면 $\delta_{E,\mathrm{kWh}}\le\delta_{\rm cost}/p_E$로 정할 수 있다.
- $\delta_h$ [percentage point], $\delta_d$ [µm], $\delta_\eta$ [Pa·s 또는 log ratio]: 코팅 두께/도전재 균일성/전극 품질 공차로부터 공정 기술자가 할당한다. 보편적 실제 전극 품질 허용오차 수치: not found.
- 계측 분해능, 샘플링, 반복성, 그림 디지털화 및 모델/수치오차는 전체 허용오차에 포함되거나 별도 예산으로 명시한다. 시험 불확도가 용도 공차보다 큰 경우 정확도 합격을 주장할 수 없다.

보수적 판정 규칙 예(설계안): 스칼라 예측오차 $\epsilon$ 및 오차의 확장불확도 $U$에 대해

$$
|\epsilon|+U\le\delta \quad\Rightarrow\quad \mathrm{pass},
$$
$$
|\epsilon|-U>\delta \quad\Rightarrow\quad \mathrm{fail},
$$

그 외는 inconclusive. 반복 배치의 공정 변동과 계측 불확도를 분리하고, 이 규칙의 포함확률/독립성 가정을 명시한다. 도달시간 구간 측정은 구간 전체에 대해 판단한다. 분류 결과에는 false accept를 별도 중대 실패로 둘 수 있다. 불확도 일반 원칙 출처: https://www.nist.gov/pml/nist-technical-note-1297. 위 판정 규칙은 본 보고서의 보수적 선택이며, NIST가 전극 슬러리에 이 규칙을 직접 요구한다고 해석하지 않는다.

현재는 실제 제조 라인의 허용 공차와 독립 교정 자료가 제공되지 않았다. 따라서 수치 허용오차의 최종 승인, H1–H3의 독립 합격 결과, 모델이 생산 의사결정을 보증하는지 여부는 **not found / 미검증**으로 남긴다.

## 8. 자료 검색·판정 한계와 재현성

직접 일반 웹 검색에서 non-Newtonian stirred tank power number, Metzner Otto constant impeller geometry, electrode slurry mixing order, specific energy carbon black dispersion, slurry mixing time viscosity micrographs, rheology coefficients, torque measurement uncertainty, data availability/공개 논문 저장소를 탐색했다. 주요 자료는 J-STAGE 공개 전문, KIT 저자 공개 PDF, Birmingham 공개 PDF, eScholarship 논문, 학술지 원문/초록, ISO 공개 표준 설명 및 NIST 계측 문서였다. PDF 자료는 그림 검토를 위한 스크린샷도 시도했으며 일부 링크는 403/429 또는 캐시 제한으로 실패했다. 전문을 열지 못한 자료는 검색 색인/초록 범위를 넘어 임의의 수치 또는 실험 결론을 옮기지 않았다.

구현에서 독자적으로 결정한 사항: 단일축 교반 동력과 다축 장치 모델을 구별하고, 품질의 최소 상태를 h와 d로 분리하며, 온도와 전단 이력은 필요에 따라 추가하도록 했다. 지수 완화식, 투입 이벤트 처리, 승인 게이트, 검증 보류 방법은 이 연구의 제안이며 표준으로 확정된 것이 아니다. 논문의 특정 계수를 다른 기계/조성의 기본값으로 채택하지 않는다.

확인하지 못한 자료 목록: 전극 슬러리 범용 $B_g,K_s,k_h,k_E,h_\infty,d_\infty$의 독립 계수표, 실제 대상 장치의 회전수–토크 지도, 각 단계 정확한 전체 실제 시간 로그, 모든 지표를 동일 배치에서 동시 측정한 원시 CSV, 실제 계측기 교정기록 및 배치 반복 공분산, 공장 승인 허용오차, 완전한 독립 검증 결과 — 각각 **not found**.

## 9. 최종 권고–근거 URL 매핑

| ID | 권고/채택 조건 | 근거 및 원위치 (전체 URL) |
|---|---|---|
| M104-R01 | 습윤/건조 기준 질량분율·단계별 고형분·질량보존을 물질 객체에 저장 | ISO 3251:2019, https://www.iso.org/standard/73848.html ; Haberzettl et al. (2023), Methods/Fig. 2, https://doi.org/10.3390/batteries9120581 ; Reynolds et al. (2022), Experimental, https://doi.org/10.1002/ente.202200545 |
| M104-R02 | CAD/실측 기하와 독립 회전수를 저장, 토크 기반 축일 및 전기입력 분리 | Metzner & Otto (1957), AIChE J., https://doi.org/10.1002/aic.690030103 ; Kaiser et al. (2017), Eng Life Sci., https://doi.org/10.1002/elsc.201600096 |
| M104-R03 | 단일축에 Metzner–Otto 기반 유효 Re와 기하별 Po–Re 적용; $K_s$ 범위 밖 외삽 금지 | Metzner & Otto (1957), https://doi.org/10.1002/aic.690030103 ; Jain & Misumi (2024), J. Chem. Eng. Japan, Eq. 23–24, https://doi.org/10.1080/00219592.2024.2387459 ; https://ynu.repo.nii.ac.jp/records/2001363 |
| M104-R04 | 비뉴턴 유변식을 조성별 독립 시험으로 식별하고 필요한 경우 Cross+항복 항 사용 | Reynolds et al. (2022), Energy Technology, Table 2, https://doi.org/10.1002/ente.202200545 ; https://pure-oai.bham.ac.uk/ws/files/177835661/Energy_Tech_2022_Reynolds_Rheology_and_Structure_of_Lithium_Ion_Battery_Electrode_Slurries.pdf ; ISO 3219-2:2021, https://www.iso.org/standard/76033.html |
| M104-R05 | 분배 혼합 h와 응집 해체 d를 독립 상태로 분리; 지수식 계수 실험 보정 | Ascanio (2015), Chin. J. Chem. Eng., https://doi.org/10.1016/j.cjche.2014.10.022 ; Kwade et al. (2023), KONA, Fig. 9, https://doi.org/10.14356/kona.2023006 ; Grießl et al. (2021), Adv. Powder Technol., https://doi.org/10.1016/j.apt.2021.05.003 |
| M104-R06 | 점도 plateau 단독 합격 금지; 위치별 조성/입도/유변학 동시 게이트 | Cushing et al. (2021), Polymers, Figs. 2–3, https://doi.org/10.3390/polym13224033 ; https://escholarship.org/content/qt59r8b6r5/qt59r8b6r5.pdf ; ISO 13320:2020, https://www.iso.org/standard/69111.html |
| M104-R07 | 투입 순서 이벤트 및 농도 이력 유지; 동일 최종 조성이라도 결과 구분 | Takeno et al. (2021), Electrochemistry, Fig. 1, Table 1, Figs. 3, 5–6, https://doi.org/10.5796/electrochemistry.21-00076 ; https://www.jstage.jst.go.jp/article/electrochemistry/89/6/89_21-00076/_html/-char/en ; Haberzettl et al. (2023), https://doi.org/10.3390/batteries9120581 |
| M104-R08 | 고형분 농축 혼합의 전력–최종 점도 검증은 Eirich 공개 실험 사용, P69는 범위 밖 시험 | Haberzettl et al. (2023), Figs. 2, 5–7, Table 2, https://doi.org/10.3390/batteries9120581 ; https://publikationen.bibliothek.kit.edu/1000167398 ; https://www.mvm.kit.edu/download/ame/AME_Haberzettl%20et%20al.%20Mischbedingungen%20Anodenslurries%20CMC-Adsorption%20Rheo_%20Beschichtung_%20Zelltests%20Batteries%2030.11.23.pdf |
| M104-R09 | 장치별 응집체 크기–비에너지–혼합시간 검증; 공통 energy-only 계수 금지 | Kwade et al. (2023), KONA §4.1 Fig. 9, https://www.jstage.jst.go.jp/article/kona/40/0/40_2023006/_html/-char/en ; https://doi.org/10.14356/kona.2023006 |
| M104-R10 | 소형 교반계 타레/영점, 계측 불확도 및 분모 차이를 별도 저장 | Kaiser et al. (2017), https://doi.org/10.1002/elsc.201600096 ; NIST TN1297 (1994), https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| M104-R11 | 독립 배치 보류, 사전 공차와 불확도 예산, 미도달·범위 밖·미판정 기록 | 검증 계약은 본 보고서 설계안. 시험 후보와 계측 근거: https://doi.org/10.3390/batteries9120581 ; https://doi.org/10.14356/kona.2023006 ; https://www.nist.gov/pml/nist-technical-note-1297 |
| M104-R12 | 고전단 손상/과혼합·새 장치·연속식은 별도 검증; 유성 및 Eirich에 단일축 동력수 강제 금지 | Huber et al. (2022), J. Power Sources, https://doi.org/10.1016/j.jpowsour.2022.231455 ; Haarmann et al. (2021), Energy Technology, https://doi.org/10.1002/ente.202100250 ; https://doi.org/10.14356/kona.2023006 ; https://doi.org/10.3390/batteries9120581 |

