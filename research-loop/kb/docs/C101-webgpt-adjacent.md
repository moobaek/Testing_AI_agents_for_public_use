---
id: C101-webgpt-adjacent
question_id: C101
domain: environment-energy
source: webgpt-adjacent
title: 압축기 부하·무부하 사이클의 비에너지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AIR_COMPRESSOR 행의 공정 모델·실측 연결 한계
---
# C101 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 압축공기 단위당 전력 에너지 — 이웃 분야의 축약 모델, 제어·최적화 및 독립 검증 방법 (2021–2026)

조사일: 2026-11-29 (KST). 조사 방식: 일반 채팅에서 직접 웹 검색, 공개 논문 본문·초록, 표준 공개 페이지, 제조사 원자료 표 및 공개 데이터 저장소 확인. Deep Research 미사용.

## 0. 이번 시각의 결론

선행 일반조사 C101(840줄, blob 096d9b3a91c973c00f26f5c5e4f139ce21640d35)을 GitHub에서 읽었다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C101/webgpt.md . 기존 보고서는 FAD 환산, ISO 1217/11011, DOE 시험법, 부하/무부하 상태기계, 저장조, Kaeser 성능표, 2025년 Zaim 공장 사례 및 Del Monte 시간표를 이미 설명한다. 본 보고서는 이를 다시 조사하는 대신 다른 제조사의 성능점, 건물 HVAC, 철도, 천연가스 운송, 운영 연구, 에너지 성과 측정 및 최근 반도체 CDA 사례의 이전 가능한 방법에 집중한다. 기존 자료는 단위·경계·시험 계약의 연결에만 제한적으로 사용한다.

**권고: 부하율을 직접 전력에 곱하는 장치 모델을 넘어서, 조건이 붙은 장비 맵 + 이산 모드 + 저장 상태 + 공정 서비스 계량 + 제어 정책을 분리한 공통 유틸리티 자원 모델을 만들자.** 냉동기 모델이 부분부하·최소 언로딩·사이클·과잉 생산을 따로 표현하는 방식, 가스망 최적화의 운전 가능 영역과 조합 선택, 철도 로그의 운전 상태 및 사건 태그, IPMVP의 조건 보정된 기준선, BOPTEST의 고정 시나리오·KPI 계약을 조합하는 제안이다. 원리와 실제 전력계수의 출처를 혼동하지 않는다. 근거: https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/chillers.html ; https://doi.org/10.1016/j.ifacol.2022.07.056 ; https://doi.org/10.1038/s41597-022-01877-3 ; https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp ; https://doi.org/10.1080/19401493.2021.1986574 .

| 구분 | 이번 조사에서 추가되는 것 | 한계 |
|---|---|---|
| 확립된 정의/공개 구현 | 질량·시간 적분; 측정 경계별 성과; HVAC 부분부하/사이클 분리, 기기별 성능 맵 | HVAC 수치 계수는 공기 압축기에 사용 불가 |
| 통상 실무 및 근거 있는 설계 | 장비 운전점·타이머의 모델화, 시간순 로그 분할, 조건 보정된 기준선, 공급·수요의 공동 최적화 | 특정 현장/장비의 실제 효율은 별도 계측 필요 |
| 조건부 연구 결과 | 가스망 수치 최적화, HVAC MPC 및 학습 기반 제어, 반도체 압력 최적화 | 다른 설비의 절감률·학습 모델 정확도 보편화 금지 |
| not found | 동일 산업용 공기 압축기의 실전력·기준상태 유량·흡입조건·토출압·제어 모드가 모두 공개된 장기간 원시 이력과 독립 시험용 다압력 맵을 한꺼번에 갖춘 데이터 | 이번 검색으로 확인하지 못함; 존재하지 않는다는 뜻이 아님 |

판정 근거: https://www.iso.org/standard/79367.html ; https://doi.org/10.1080/19401493.2021.1986574 ; https://doi.org/10.1371/journal.pone.0332833 ; https://doi.org/10.1002/appl.70163 ; https://zenodo.org/records/7766691 .

### 0.1 가정과 조사 한계

- 공정 어댑터가 요구 유량과 최소 압력·품질을 생성하고, 공유 공급 계통이 실제 전달을 결정한다고 가정한다. 로컬 압축기가 있으면 별도 자원으로 모델링한다.
- 기존 C101의 건조공기 100 kPa(abs), 293.15 K 기준체적을 내부 저장 단위로 유지하되, 원문의 acfm, m³/h, 표준체적을 자동 동일시하지 않는다. 이는 프로젝트 선택이지 보편 기준 상태가 아니다.
- 틱 크기는 엔진 입력으로 받고 필요한 경우 하위 시간 분할을 허용한다. 예시의 30초는 설명용이며 공장 틱의 실제 길이는 여기서 확정하지 않는다.
- 모델의 목적은 생산 및 공조·공압 유틸리티의 전기에너지와 서비스 부족 예측이다. 안전제어 구현·현장 제어값 배포·실제 안전인증은 범위 밖이다.
- 공개된 논문 수치, 제조사 선언치, 제조사 계측 사양, 직접 계산, 본 보고서의 가상 검증 입력을 구별한다. 완전 원문 접근이 막힌 경우 검색에 노출된 초록/본문 부분 및 공식 기관 페이지까지만 근거로 삼는다. 유료 표준 전문, 압축기 성능표의 원시 시험 로그와 실제 설치 교정기록, 대용량 공개 CSV의 전체 수치 재실행: not found 또는 미실행으로 표시한다.
- 출처가 있는 결과와 이 보고서의 이전 설계안을 명시적으로 나눈다. 아래 수식 가운데 ‘제안’은 외부 논문의 원식을 그대로 옮긴 것이 아니라 제어·보존·계측 원리를 적용한 것이다.

## 1. (a) 건물 냉동기와 철도에서 배우는 경계 및 계측

### 1.1 공정 수요와 시설 전력은 동일한 관측량이 아니다

건물에서는 냉방 요구와 냉동기가 전달한 냉열, 전기 입력, 냉각탑·펌프 같은 보조동력의 경계를 구분한다. EnergyPlus 24.2 Engineering Reference의 Electric Chiller Model Based on Condenser Entering Temperature 절에서 실제 냉방량, 가용 용량, 부하비 및 전력이 별도로 계산된다. https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/chillers.html . 압축공기에도 이 인터페이스를 옮긴다. 에너지 절감 평가 경계는 EVO IPMVP의 Retrofit Isolation(설비 단위 A/B), Whole Facility(C), Calibrated Simulation(D)이라는 서로 다른 평가 목적에서 힌트를 얻을 수 있다. https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp .

| 이웃 분야의 역할 | C101 데이터 계약 (제안) | 계측·해석 규칙 |
|---|---|---|
| 냉방 요청/열부하 | requestedAirRef | 레시피에 의한 요청 기준유량, 실제 소비와 구분 |
| 공급 기기의 생산능력 | availableFAD | 토출 압력, 흡입 절대압·온도·수분, 회전 모드별 성능 맵 |
| 냉방 서비스 | deliveredAirRef, goodAirRef | 공정 포트별 실측 전달량, 압력 및 품질 충족량 |
| 열 저장·배관 | storedDryAirMass, headerPressure | 초·말 상태와 손실을 독립 보존 |
| 전기 계량 | packageRealPower, dryerPower, facilityPower | 패키지와 시설 경계별 전력 적산, 중복합산 금지 |
| 환경조건 | suctionState, localRoomState | 흡입실 조건과 공정실 조건의 센서 위치 및 역할 분리 |

표는 설계 제안. 모델 구조 출처: https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/chillers.html ; https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp ; 기존 표준 경계 확인: https://www.iso.org/standard/46580.html?browse=tc .

### 1.2 기준 상태를 보존한 공통 인터페이스

프로젝트의 건조 이상기체 환산식(기존 C101과 동일한 계약, 실제 인수시험 전체 절을 대신하지 않음):

$$
p_d=p-\phi p_{\rm sat}(T),\quad \dot m_d=\frac{p_d q_{\rm actual}}{R_d T},\quad q_r=\dot m_d/\rho_r,\quad \rho_r=p_r/(R_dT_r).
$$

$p$는 절대압 Pa, $\phi$는 상대습도(0~1), $p_{\rm sat}$은 포화수증기압 Pa, $R_d$는 건조공기의 비기체상수 J/(kg K), $T$는 K, $q_{\rm actual}$은 해당 단면 m³/s, $\dot m_d$는 건조공기 kg/s, $q_r$는 기준체적 m³(ref)/s다. 압력비 $r=p_{2,\rm abs}/p_{1,\rm abs}$는 흡입·토출 절대압의 비이며 게이지압의 비가 아니다. FAD는 시험에서 토출량을 명시한 흡입 상태로 환산한 값이다. 유량계가 이미 기준 상태로 환산한 경우 중복 환산하지 않는다. 참조: https://www.iso.org/standard/44769.html ; https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 ; https://www.nrel.gov/docs/fy21osti/77820.pdf .

추가 요구: 로컬 공정 포트의 수요가 일정하다고 해서 압축기 흡입 및 토출 상태가 일정하다고 간주하지 않는다. 포트 요청량이 실제 유량에 미치는 관계는 별도의 계측으로 식별한다. 예를 들어 동일한 액추에이터 레시피의 압력, 동작횟수, 유량을 측정해야 한다. 상태 변화와 압력/전류의 연계 사례는 아래 Stržinar 등(2024)의 자료에서 확인된다. https://doi.org/10.1016/j.dib.2024.110619 . 포트별 FAD 소비량을 그 자료에서 직접 얻을 수 있는 것은 아니다.

### 1.3 서비스 제약과 분모

틱 $k$의 기간 $h_k$ [h], 실제 적산 전력 $\bar P_k$ [kW], 공급량 $q_{s,k}$, 전달량 $q_{j,k}$ 및 요청량 $d_{j,k}$ [m³(ref)/h]를 사용한다. 공정 $j$의 요구압 $p_{j,\min}$ 및 품질 $c_j$가 충족되는지 $g_j(t)\in\{0,1\}$로 기록한다. 틱 내에서 상태가 변화하면 구간을 분할해 계산한다.

$$
E_W=\sum_k h_k\bar P_k,\quad V_{\rm gen}=\sum_k h_k q_{s,k},\quad V_{\rm del}=\sum_{k,j}h_kq_{j,k}.
$$
$$
V_{\rm good}=\int_W\sum_j g_j(t)q_j(t)\,dt,\qquad
SEC_{\rm good}=\frac{E_W}{V_{\rm good}},\quad
U_{\rm good}=\int_W\sum_j[d_j(t)-g_j(t)q_j(t)]_+dt.
$$

$E_W$ [kWh], $V$와 $U_{\rm good}$ [m³(ref)], SEC [kWh/m³(ref)]; 시간 $t$는 h, $[a]_+=\max(a,0)$. 전력과 유량의 합계를 각각 적분한다. $V_{\rm good}=0$이면 SEC는 undefined이지 0이 아니다. 요청을 초과 공급한 공기는 부족량을 음수로 상계하지 않는다. 품질·압력 충족이 서비스의 일부라는 설계는 공정별 요구사항에 따라 바뀌며, ISO 8573-1 분류와 연결할 수 있다. https://www.iso.org/standard/46418.html . 경계 근거: https://www.iso.org/standard/46580.html?browse=tc ; KPI 설계의 유사 예: BOPTEST §3.4, https://doi.org/10.1080/19401493.2021.1986574 .

이전하면 안 되는 것: HVAC의 냉열 kWh와 압축공기의 m³를 같은 효용으로 계산하는 것, 철도 안전압 값을 반도체 공정압으로 사용하는 것, 압축기 흡입 습도를 클린룸 품질과 동일시하는 것. 프로젝트에 필요한 공정별 최소압 및 품질, 허용 서비스 중단시간의 실측 계약: not found.

## 2. (b) HVAC 부분부하 모델에서 가져올 제어 구조

### 2.1 EnergyPlus의 세 개의 곡선과 서로 다른 부하비

미국 DOE EnergyPlus 24.2(2024) Engineering Reference, Electric Chiller Model Based on Condenser Entering Temperature 절은 가용 능력 보정, 온도에 따른 에너지 입력비(EIR), 부분부하에 따른 EIR을 별도의 곡선으로 표현한다. 최소 언로딩 아래의 과잉 냉방(false loading)과 최소 부하 아래의 기동/정지 사이클도 구별한다. https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/chillers.html .

원리 요약(아래 표기는 본 보고서에서 재정의):

$$
Q_{\rm av}=Q_{\rm rated}f_{\rm cap}(T_e,T_c),\quad x=Q_{\rm demand}/Q_{\rm av},
$$
$$
c=\min(1,x/x_{\min}),\qquad x_{\rm eff}=\max(x,x_{\rm unload}),
$$
$$
P_{\rm cool}=\frac{Q_{\rm av}}{COP_{\rm ref}} f_T(T_e,T_c) f_{\rm PLR}(x_{\rm eff})c .
$$

여기서 $Q_{\rm av},Q_{\rm rated},Q_{\rm demand}$는 냉열 kW, $P_{\rm cool}$은 전기 kW, 온도 $T_e,T_c$는 곡선에 정의된 온도 단위, $x,x_{\min},x_{\rm unload},c,COP_{\rm ref},f$는 무차원이다. 실제 구현의 최대 부하 제한·열회수 등 추가 조건은 원문에 있다. 이 모델 구조는 참조용이고 냉동기 곡선 또는 COP를 압축공기 단위 에너지에 적용하지 않는다.

**이전할 원리:** 실제 환경에서 달라지는 가용 능력과 요구 부하비를 분리하고, 최소 연속 공급량 아래에서 무부하 회전/정지/블로다운 중 어느 동작을 하는지는 제어기가 결정하도록 한다. 각 상태별 전력과 전달량을 독립 함수로 둔다.

### 2.2 압축기에 대응되는 하이브리드 모델 (제안)

장비 $i$의 상태 $s_i$는 OFF, START, LOAD, UNLOAD, BLOWDOWN, VSD, TRIP 등 중 장비에 실제 존재하는 모드만 갖는다. $z$는 압력비·흡입온도·흡입압·습도 등을 포함한 상태 벡터, $Q_i(z)$는 해당 조건에서 가용 FAD [m³(ref)/h], $P_i(s_i,z,x_i)$는 패키지 실전력 [kW]다.

$$
x_i=\frac{q_i}{Q_i(z)},\qquad
P_i(s,z,x)=
\begin{cases}
P_{O,i}(z)&s=OFF\\
P_{U,i}(z,\tau)&s=UNLOAD\\
P_{L,i}(z)&s=LOAD\\
\mathcal{M}_i(q_i,z)&s=VSD
\end{cases}
$$

$\tau$는 모드 진입 후 경과 시간 [s]. START/BLOWDOWN은 별도 실측된 과도전력 적분과 공기 손실을 사용하며, 계수 미확보 상태는 unknown으로 표시한다. $P_{U,i}$가 시간에 따라 변하는지는 장비별 가설이고 상수일 때만 상수 맵을 쓴다.

하나의 일정한 창에서 정속 장비가 정지하지 않고 저장량 순변화가 없으며 무부하 토출이 0이라면 $x$를 실제 부하 시간 비율로 놓을 수 있다. $a=P_U/P_L$로 정의하면

$$
\bar P=P_L\{x+a(1-x)\},\qquad SEC=\frac{P_L}{Q_L}\left(1-a+\frac a x\right),\quad x>0.
$$

$Q_L$은 기준체적/h이며 따라서 SEC는 kWh/m³(ref)이다. 예를 들어 제조사 GA7-100의 선언치 $P_L=9.8$ kW, $P_U=3.1$ kW에서 $a=0.3163$이다. 위 가정에서 $x=0.5$이면 $\bar P/P_L=0.6582$, 전부하 대비 SEC의 배율은 1.3163이다. 이는 본 식의 계산 예이지 실측된 50% 운전 결과가 아니다. 출처: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-100%20CAGI%20Data%20Sheet.pdf .

VSD에서 $0<x<x_{\min}$일 때 $c=x/x_{\min}$을 시간분율로 적용하는 HVAC 유사식은 **실제로 그 시간분율만 최소 속도로 동작하고 나머지 동안 정지/무부하하며 저장 순변화가 없을 때에만** 허용된다. 정지전력 또는 무부하전력은 남은 분율만큼, 과도 에너지는 중복 없이 추가한다.

$$
\bar P=c\,P_{\min}+(1-c)P_{\rm rest}+E_{\rm tr}/h
$$

$E_{\rm tr}$ [kWh]는 이미 정상 상태 전력에 포함되지 않은 천이 추가분, $h$ [h]는 창 길이, $P_{\rm rest}$ [kW]는 실제 비생산 상태 전력. 조건을 만족하지 않으면 모델은 다음의 저장 상태와 이벤트 제어를 실행한다. 출처 및 원리: https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/chillers.html ; https://www.nrel.gov/docs/fy21osti/77820.pdf . 저부하 기동 손실의 일반 계수: not found.

### 2.3 저장조는 작은 재고 모델처럼 취급

$\Delta t$ [h]에 대해 기준체적 환산 저장량 $S$ [m³(ref)]을 상태변수로 두고

$$
S_{k+1}=S_k+\Delta t\left(\sum_i q_{i,k}-\sum_j q_{j,k}-q_{\rm leak,k}-q_{\rm purge,k}-q_{\rm vent,k}\right).
$$
$$
p_{\rm abs}=\frac{\rho_r S R_d T_{\rm tank}}{V_{\rm tank}}.
$$

각 $q$ [m³(ref)/h], 탱크 물리체적 $V_{\rm tank}$ [m³], $T_{\rm tank}$ [K]. 두 번째 식은 건조·등온에 가까운 집중정수 이상기체 가정이다. 압축성 가스망의 공간별 압력 상태와 운전가능 조건을 축약하여 사용하는 설계이며 장거리 가스망의 계수를 가져오는 것이 아니다. 출처: https://doi.org/10.1016/j.ifacol.2022.07.056 ; 기존 직접 모델 https://doi.org/10.3390/su131810340 .

부족한 재고를 음수 저장량으로 허용하는 대신 미충족 서비스를 발생시킨다. 압력밴드 상·하한 통과와 최소운전시간/정지시간을 틱 내부에서 처리한다. 모든 $q$와 보조전력, 누설, 배관 저장의 경계가 동일한지 검증한다. 탱크 충전 또는 방전만으로 SEC의 단기 비교가 왜곡되는 것을 막기 위해 동일한 초기 상태와 말기 상태 제약(또는 말기 저장 변화량을 별도로 보고)을 사용한다. 이는 보존식으로부터의 설계 선택이다.

## 3. (b)(c) 운영 연구: 가스망·냉동기·압축기 그룹 제어

### 3.1 2021–2026년의 직접 관련 방법

| 연구(저자, 연도, 발표처) | 확인한 방법/증거 | 우리에게 이전 | 이전 금지/한계 |
|---|---|---|---|
| Hiller, Saitenmacher, Walther (2021), Mathematical Methods of Operations Research 94, 171–195 | 가스 압축기 스테이션 하위망의 조합 구조를 이용한 전처리 | 불가능한 모드 조합을 미리 제거하고 허용 조합을 캐시 | 천연가스 배관 물성이나 비용 계수를 공압에 직접 이전하지 않음. https://doi.org/10.1007/s00186-021-00745-x |
| Ghilardi, De Pascali, Casella, Barbati, Palazzo, Martelli (2022), IFAC-PapersOnLine 55(9), 321–326 | 시공간 이산화, 압축기 맵의 convex-hull 선형화, 기기 on/off 결정, 4개 스테이션·29개 배관 수치 사례 | 성능점 보간과 기기 선택을 분리한 MILP 근사 | 연료 구동 압축기 전력계수와 물리망 수치의 직접 이전 불가. https://doi.org/10.1016/j.ifacol.2022.07.056 |
| Hennings, Hoppmann-Baum, Zittel (2024), Open Journal of Mathematical Optimization 5, article 1 | 실제 규모의 과도 가스망 문제에서 MIP 휴리스틱과 압축 가능영역의 개선 | 대규모 공장에 후보 탐색과 검증된 시뮬레이터 재생을 분리 | 최적화 해의 실행 가능성과 실제 기계 안전의 동일시 금지. https://www.numdam.org/articles/10.5802/ojmo.29/ |
| Zhao, Chen, Li, Liu (2024), Energy and Buildings 324, 114919 | 데이터센터 다중 냉동기 MPC, 냉방 수급 균형 및 IT 부하 기반 예측 | 미래 공정 수요가 압축기 시퀀스에 미치는 영향 모형화 | 냉동기 성능식과 논문 절감률은 공압에 전용하지 않음. https://doi.org/10.1016/j.enbuild.2024.114919 |
| Xu, Song, Nie, Zhu, Xiong, Zhou, Song, Xiao (2025), 环境工程, DOI 10.13205/j.hjgc.202508014 | 중국 산업단지 공압 설비 선정·공급 스케줄·시간대 요금·수요 불확실성을 MILP로 결합; 논문 초록의 시나리오 계산 결과는 에너지 33.33–34.56% 감소 | 공급기 선택뿐 아니라 이동 가능한 공정 수요와 피크비용을 함께 고려 | 최적화 시나리오 결과이지 일반적인 실측 절감률 아님. 본문 재열람 실패, 초록으로 한정. https://www.sciengine.com/hjgc/doi/10.13205/j.hjgc.202508014 |
| Qiu, Zhao, Ning, Yu (2026), PLOS ONE 21(3), e0332833 | 압축기 surge/choke, 우회 및 방향 이산 결정이 포함된 가스망 SLP 수치 최적화; 논문 데이터 공개 선언 | 원심형을 정속 스크류의 두 점 모델과 별개로 취급하고 운전 가능 영역 제약 적용 | 중국 가스망의 수치 결과는 공장 공기압축기 계측 검증이 아님. https://doi.org/10.1371/journal.pone.0332833 ; https://github.com/masonYau/gasNetworkData/tree/main |

자료 접근 등급: Hiller 및 Hennings 원문 페이지를 열람했다. Ghilardi, Zhao, Xu, Qiu는 출판사 검색에서 제공된 초록/본문 일부와 서지정보를 확인했으며 일부 페이지의 직접 재열람에 실패했다. 각 논문의 최적화 결과를 본 엔진에서 재현한 실행 로그는 not found. 2026년 Qiu의 데이터 저장소는 논문의 Data Availability가 가리키는 위치이고 저장소의 개별 파일 수치 재검증은 하지 않았다.

### 3.2 시설용 최적화의 최소 수식 (프로젝트 설계안)

고정된 공정 수요를 먼저 충족하는 공급 최적화부터 시작한다. 각 시간 $k$, 장비 $i$의 이산 상태에 대한 이진 변수 $u_{i,k}^{L},u_{i,k}^{U},u_{i,k}^{O}$와 VSD의 연속 유량 $q_{i,k}$, 기동 지표 $v_{i,k}$를 사용한다. 같은 모드가 동시에 활성화되지 않도록 상태 합계를 1로 둔다. VSD 모델은 별도의 VSD 이진 변수와 맵 영역을 가진다.

$$
\min\sum_k h_k\{c_k(\sum_i P_{i,k}+P_{{aux},k})+\lambda U_k\}+\sum_{i,k}c_{{start},i} v_{i,k}+c_{\rm peak}P_{\rm peak}.
$$

$h_k$ [h], $c_k$ [원/kWh], $P$ [kW], $U_k$ [m³(ref)/h], $\lambda$ [원/m³(ref)], $c_{\rm start}$ [원/회], $v$ [0/1], $P_{\rm peak}$ [kW], $c_{\rm peak}$ [원/kW]로 비용 단위는 원이다. $P_{\rm peak}$는 실제 계약의 최대수요 산정창과 일치하도록 별도 모델링한다. 모든 시간의 제약은 저장량 보존, 최소 말단 압력, 기기 가동영역, 최소 운전/정지시간, 최대 공급량, 불가능한 동시 모드의 배제 및 말기 저장 조건이다.

중요 공정의 서비스 부족은 작은 경제적 벌점으로 허용하는 대신 하드 제약 또는 사전 정의한 사전식 우선순위로 처리할 수 있다. 예: 먼저 필수 공정의 $U_{\rm good}$를 0 또는 승인된 한계 이하로 유지하고 그 안에서 에너지/비용을 최소화한다. 절감률과 가격 민감도는 출력이며 전력 맵 계수가 아니다. 근거가 되는 문제 유형: https://doi.org/10.1016/j.ifacol.2022.07.056 ; https://doi.org/10.13205/j.hjgc.202508014 ; https://doi.org/10.1371/journal.pone.0332833 . 위 가중치·목적함수는 본 연구의 제안으로 실제 요금 및 공정 중단 비용은 not found.

맵 근사는 인접한 두 운전점 $m,m+1$ 사이에서 $\theta\in[0,1]$로

$$
q=(1-\theta)q_m+\theta q_{m+1},\qquad
P=(1-\theta)P_m+\theta P_{m+1}.
$$

$q$ [m³(ref)/h], $P$ [kW]. 정적 1차원 맵에서만 사용한다. MILP의 SOS2/인접구간 제약 등으로 멀리 떨어진 점의 임의 볼록 조합이 기계의 실제 성능처럼 선택되는 것을 방지한다. 원심형에서는 흡입 상태·압력비에 따른 surge/choke 및 속도 범위 안의 점만 선택한다. 그 영역 밖은 unknown 또는 infeasible. 산업용 CDA 원심형의 공개 완전 맵은 not found. 근거: https://doi.org/10.1016/j.ifacol.2022.07.056 ; https://doi.org/10.1371/journal.pone.0332833 .

### 3.3 MPC·불확실성·학습 모델의 역할

MPC(Model Predictive Control)는 이 보고서의 제안으로 미래 $H$개 구간의 수요·저장·가격을 놓고 위 목적과 제약을 풀되 첫 행동만 적용하고 다음 관측 후 재최적화한다. 시간창 길이, 최소 안전 저장량 및 센서 유효성 기준은 사용 장비와 제어 스케일을 보고 지정해야 한다. 데이터센터 유사 연구: Zhao 등 (2024), https://doi.org/10.1016/j.enbuild.2024.114919 . 가스망의 강건 최적화 예: Two-stage robust power cost minimization in a natural gas compressor station, Petroleum Science 19(1), 409–428 (2022), https://doi.org/10.1016/j.petsci.2021.10.005 . 후자의 저자 및 전체 본문은 이번 열람에서 확인하지 못해 상세 수치와 계수를 채택하지 않는다.

Zheng, Zabala, Febres, Blum, Wang (2025), Journal of Building Performance Simulation 18(4), 530–545는 HVAC 제어용 날씨 예측오차를 AR(1)로 생성하는 연구를 발표했다. https://doi.org/10.1080/19401493.2025.2453537 ; 공식 연구소 초록 https://bies.lbl.gov/publications/quantifying-and-simulating-weather . 우리에게 이전할 것은 시간적으로 상관된 수요 오차의 생성 구조이지 날씨 오차 계수 자체가 아니다.

$$
d_{k+\ell}^{\rm forecast}=d_{k+\ell}^{\rm true}+e_{k+\ell},\qquad e_{k+1}=\rho e_k+\sigma\xi_k .
$$

$d,e,\sigma$ [m³(ref)/h], $\rho$ 무차원, $\xi$ 평균 0·분산 1의 표준화 잔차. 위 식은 프로젝트 실험 후보이며 실제 제어기가 미래의 $d^{\rm true}$를 볼 수 있다는 뜻이 아니다. 시나리오 생성기가 미래 참값과 예보를 함께 생성하고 컨트롤러에는 예보만 전달한다. 수요는 음수가 되지 않도록 실제 생산상태에서 생성하고, 시프트·고장·배치 동시 시작 등의 구조적 변동은 별도 사건으로 둔다. 공장별 $\rho,\sigma$와 잔차 분포의 실측치: not found. 실제 잔차로 교정하기 전에는 스트레스 시험일 뿐이다.

ML은 모드 식별, 수요 예측, 물리 맵 잔차 보정에 한정하는 순서를 권고한다. 예를 들어 $P_{\rm pred}=P_{\rm map}+\delta_\theta(z,x,s)$의 잔차 모델은 [kW]를 출력하며 전력 음수, 불가능 유량, 범위 밖의 무표시 외삽을 허용하지 않는다. 학습 전후에 동일한 수요 이력으로 비교한다. 공장별 독립 검증에서 향상이 확인되기 전에는 기존 맵을 대체하지 않는다. 근거: 철도 예지보전 데이터 https://doi.org/10.1038/s41597-022-01877-3 ; 실제 반도체 회귀 모형 https://doi.org/10.1002/appl.70163 ; BOPTEST https://doi.org/10.1080/19401493.2021.1986574 .

## 4. (c)(d) 기존 C101에 없던 성능표 — 계수의 수치와 적용범위

### 4.1 Atlas Copco 정속 스크류: 동일 제품군의 서로 다른 압력 정격

Atlas Copco, 2023-10-24 제조사 CAGI 양식의 preliminary data(정속, 단일단, 공랭식), 미국 Federal Uniform Test Method 적용 표. 데이터 원위치는 각 PDF p.1, 항목 3–5, 10–13 및 하단 주석이다. 서로 다른 모델 번호이므로 동일 개체의 다압력 실험으로 간주하지 않는다.

| 모델 | 토출 정격 psig | 최대 전유량 압력 psig | 정격 acfm | 전부하 kW | 영유량 kW | 계산 $P_U/P_L$ |
|---|---:|---:|---:|---:|---:|---:|
| GA7-100 | 100 | 107 | 45.8 | 9.8 | 3.1 | 0.3163 |
| GA7-125 | 125 | 132 | 42.6 | 10.2 | 3.0 | 0.2941 |

각 행 출처:
- GA7-100: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-100%20CAGI%20Data%20Sheet.pdf
- GA7-125: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-125%20CAGI%20Data%20Sheet.pdf

정격 흡입상태로 환산된 acfm이며 모델별 정격/유량점이 다르다. 양식의 공차표에서 두 기종의 유량 범주(17.6~53 cfm)는 유량 ±6%, 비에너지 ±7%, 영유량 전력 ±10%이다. 이는 인수시험/선언값의 허용공차로서 실제 현장 계측기의 확장불확실성이 아니다. 양식은 CAGI가 보고된 데이터를 독립 검증하지 않았다고 명시한다. 독립 시험 원시 로그, 실제 흡입 압력·습도·온도, 과도 무부하 상태의 시간상수: not found. 위 두 비율 0.294–0.316은 두 특정 선언점에서 계산한 범위이고 모집단 분포가 아니다.

### 4.2 Atlas Copco VSD 맵: 최소 회전 운전점과 0유량 구별

Atlas Copco (2021-11-11), GA22VSDS-150 C90, 단일단 스크류, 공랭식, 데이터시트 항목 3은 실제 시험 전부하 운전압 102 psig이다. 파일명 및 모델명에 있는 150을 시험압력으로 해석하지 않는다. 공개 원표 p.1 항목 8, 9 및 그래프의 수치를 정리했다.

| 유량 acfm | 패키지 입력 kW | 계산 용량비 (176.4 acfm 기준) |
|---:|---:|---:|
| 34.3 | 6.4 | 0.1944 |
| 55.5 | 9.7 | 0.3146 |
| 98.4 | 16.4 | 0.5578 |
| 119.7 | 19.7 | 0.6786 |
| 142.3 | 23.4 | 0.8067 |
| 176.4 | 29.1 | 1.0000 |

출처: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsds/GA22VSDs%20150%20-%20102psi%20Air%20Cooled.pdf . 제조사 인덱스: https://www.atlascopco.com/en-us/compressors/cagi-data-sheets .

이 표의 국소 선형기울기 $\Delta P/\Delta q$는 0.1549~0.1672 kW/acfm이다(인접점 간 직접 계산). 연속 운전 하한은 19.44% 용량점이며 그 이하의 속도/토출 성능은 not found. 0유량 전력은 양식 항목 9에 0.0 kW로 선언되어 있지만, 주석상 무부하 전력이 1% 미만인 경우 0으로 표기할 수 있다. 정지 대기 및 순간 기동/무부하 순환 전력의 정확한 0을 증명하는 것이 아니다. 유량·비에너지 공차는 34.3 acfm에서 각각 ±6%, ±7%; 55.5~176.4 acfm에서는 각각 ±5%, ±6%이다. 영유량 전력 공차 ±10%를 0에 곱해서 무오차라고 판단하지 않는다. 계측기 자체 정확도와 원시 시험값: not found.

단위 변환만 확인하면, 1 acfm = 1.6990108 m³/h(동일한 흡입 기준 조건에서). 최소점 SEC는 약 0.1098 kWh/m³(해당 흡입 상태), 최대점은 약 0.0971이다. FAD 기준 상태가 다르면 추가 질량 환산이 필요하다. 정속 선언치와의 차이만으로 기술 우열을 판단하지 않는다. 표에 보이는 시험압력·용량·보조동력·수요가 다르기 때문이다.

PDF 웹 스크린샷을 세 성능표에서 요청했지만 모두 캐시 오류로 실패하였다. 정속 표의 행 번호와 텍스트/표 추출, VSD 표의 항목 8 유량·전력 열과 특정전력의 대응을 이용했다. VSD 수치는 원본 시각 대조 후 증거 등급을 승격할 것을 권고한다. 동일 모델의 175 psi 표시 파일 링크도 열람에 실패했으므로 다압력 맵이 확보됐다고 판단하지 않는다.

### 4.3 다른 산업의 수치와 혼동하지 말아야 할 운전 영역

| 자료/운전 조건 | 범위 및 의미 | 모델의 사용/불사용 |
|---|---|---|
| CSA C837-16 (R2021), Monitoring and energy performance measurements of compressed air systems | 공개 scope는 3상 5 hp 이상 정지형 용적식 장비 및 2.5–17 bar(g)의 산업/상업 적용 | 계량·기준선 표준의 적용 범위이지 모든 압축기의 성능 또는 안전 영역이 아님. https://webstore.ansi.org/standards/csa/CSAC83716R2021 |
| GA7 두 기종 | 100/125 psig 정격, 해당 정속 패키지의 두 전력점 | 토출압 변화 계수 또는 무부하 시간상수는 not found. §4.1의 각 PDF |
| GA22VSDS-150 C90 | 102 psig, 34.3–176.4 acfm | 동일 시험 조건 내부만 보간. https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsds/GA22VSDs%20150%20-%20102psi%20Air%20Cooled.pdf |
| 원심 가스압축기 | 운전가능 영역은 장치별 surge/choke 및 압력비·유량·속도에 좌우 | 스크류 두 점 모델을 그대로 사용하지 않음. https://doi.org/10.1371/journal.pone.0332833 |
| HVAC 냉동기 | 최소 언로딩과 사이클을 구별 | 제어 구조만 이전. 냉동기 수치·COP 사용 금지. https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/chillers.html |

## 5. (d) 공개 시계열과 계측기의 불확실성

### 5.1 철도: 실제 압축기 모드/유량/압력을 1 Hz로 관찰

Bruno Veloso, Rita P. Ribeiro, João Gama, Pedro Mota Pereira (2022), Scientific Data 9, 764, The MetroPT dataset for predictive maintenance. 본문 Methods의 analog/digital sensors, Data Records, Figs. 2–3, Technical Validation Table 2 및 Figs. 6–8에 실제 관측량과 사건이 있다. https://doi.org/10.1038/s41597-022-01877-3 ; 원문 https://www.nature.com/articles/s41597-022-01877-3 .

철도 APU의 2022년 1~6월 자료는 약 1 Hz, 10,979,547점·20개 변수로 기술된다. 센서에 탱크 압력, 패널 압력, 오일 온도, 패널 유량, 모터 전류와 흡입·토출 밸브 신호 등이 포함된다. 저자는 정지, 무부하, 부하에서 전류가 각각 대략 0, 4, 7 A라고 설명한다. 저압 이벤트·누설·건조기 밸브 이상을 상태 검증에 이용할 수 있다. **전류비 4/7을 전력비로 사용할 수 없다.** 실제 실전력은 전압·위상·파형의 결합 측정이 필요하다. 여기에는 그 전력 이력이 없으므로 kWh/m³ 검증의 대용으로 쓰지 않는다.

자료 저장소:
- 논문이 연결한 MetroPT 원본: https://doi.org/10.5281/zenodo.6854240 (이번 직접 열람은 429/리다이렉트 오류).
- MetroPT2 (Veloso, Gama, Ribeiro, Pereira, 2022), Zenodo V2: https://zenodo.org/records/7766691 . 공개 Files 항목에서 MetroPT2.csv(1.2 GB, MD5 056e04fd1874eaef4697d6b6657502c3), dataset_train.csv(1.6 GB, MD5 83c713c0f8a6c2f24418cca999b2a8eb). 설명상 2022-04-28~07-28, 7,116,940행, 21개 속성, 1 Hz; 6월 4일 공기누설과 7월 11~14일 오일누설의 기록을 구분한다. 정확한 시간순 분할은 아래 설계에 사용한다.
- MetroPT-3: https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset . 별도의 2020년 자료이며 유량계 채널이 있다는 가정을 하지 않는다. 이번 검증에서는 MetroPT2를 선택한다.

이들 자료의 패널 유량이 공정 전달량인지 압축기 생산량인지 저장조에 대한 정확한 경계/부호를 확인한 뒤 입력 또는 출력으로 정한다. 전체 CSV를 다운로드해 열과 결측, 시계, 단위 및 교정정보를 실제 재검사하지는 않았다.

### 5.2 철도에서 사용하는 계기의 공개 정확도

원 논문 References 4, 6, 7에 명시된 장비: ifm PT5414 압력계, SD6500 공기유량계 및 LEM AT-B420L 전류변환기. https://www.nature.com/articles/s41597-022-01877-3 . 제조사의 2023 사양은 해당 제품 계측 능력을 파악하는 후보이며 2022년 설치 개체의 교정성적서와 동일하다고 간주하지 않는다.

| 계기 및 원자료 위치 | 제조사 표기 | 프로젝트 불확실성 해석 |
|---|---|---|
| PT5414, ifm, Measuring/setting range, Accuracy/deviations | 0–16 bar, 특성편차 ±0.5% span 미만, 반복성 ±0.05% span 미만(온도변동 10 K 미만) | 0.5% span은 0.08 bar; 개별 판독 상대오차 ±0.5%라는 뜻이 아니다. https://www.ifm.com/de/en/product/PT5414 |
| SD6500, ifm, Accuracy/deviations, 23 °C | 공기 품질 class 141: ±(2% MW + 0.5% MEW), class 344: ±(6% MW + 0.6% MEW); MW=측정값, MEW=측정범위 상한 | 품질과 측정점에 따라 상대오차가 달라진다. 저유량에서는 full-scale 항이 중요하다. https://www.ifm.com/ie/en/product/SD6500 |
| SD6500 시간응답 | 제조사 유량 응답 <0.1 s(dAP=0, T09), 설정 감쇠 0–5 s | 로그의 1초 간격과 센서 응답·감쇠·통신시각을 구분. https://www.ifm.com/ie/en/product/SD6500 |
| AT-B420L | 모터 전류의 계기 사양 및 실설치 교정 불확실성 | not found; 전류 관측용일 뿐 kW 계측으로 승격 금지. https://www.nature.com/articles/s41597-022-01877-3 |

예를 들어 SD6500의 판독값이 범위 상한의 10%라고 가정하면 사양상 class 141의 상대오차 한계는 2%+0.5%/0.1=7%; class 344는 6%+0.6%/0.1=12%이다. 이 두 값은 본 보고서의 계산 예이지 철도 데이터의 실제 불확실성이 아니다. 두 계기 모두 실제 설치 오차·온도·품질·교정·배관 직관 조건의 영향은 별도 필요하다. 제조사 사양의 오차 한계가 통계적 표준불확실성이라는 근거도 없으므로 분포를 선언하지 않고 신뢰구간으로 바꾸지 않는다.

### 5.3 제조 현장의 공정 상태 라벨

Žiga Stržinar, Boštjan Pregelj, Janko Petrovčič, Igor Škrjanc, Gregor Dolanc (2024), Data in Brief 55, 110619, Time series insights from the shopfloor: A real-world dataset of pneumatic pressure and electrical current in discrete manufacturing. https://doi.org/10.1016/j.dib.2024.110619 ; 원문 공개 데이터 v3 https://data.mendeley.com/datasets/ypzswhhzh9/3 .

소형 전동 구동부의 EOL 시험 공정 데이터로, 7일·약 150개 생산품, 100 Hz, 24단계 작업 라벨 및 3,674개 구간이 논문 초록에서 확인된다. Mendeley v3의 Files/Download All이 실제 파일 위치이고 상태기계의 동작에 따라 구간을 잘라 제공한다. 공압 압력·동작 전류와 작업단계가 연결되므로 레시피 이벤트 기반 수요 생성기를 시험하는 데 적합하다. 그러나 토출 FAD와 압축기 실전력 이력은 not found; 측정된 공정 전류를 공용 압축기의 전력으로 사용할 수 없다. 파일별 열 이름, 개별 센서 정확도·교정 기록은 이번 직접 열람에서 not found. 논문 페이지 재열람은 접근 차단되었으나 공개 저장소 설명은 열람했다.

### 5.4 증거 목록 — 한 자료에 모든 채널을 요구하지 않는다

| 자료 | 원시 표/그림/파일 | 사용 가능한 검증 | 아직 없는 것 |
|---|---|---|---|
| Atlas Copco, 2021·2023 | §4 PDF p.1 항목 8/9 또는 3/10/11 | 정적 전력-유량 맵 및 무부하비 | 실제 계측 로그/동적 수요·과도계수 |
| MetroPT2, 2022 | https://zenodo.org/records/7766691, MetroPT2.csv; 논문 Figs. 2–3 및 6–8 https://doi.org/10.1038/s41597-022-01877-3 | 시간적 모드, 압력·유량, 누설 이벤트의 구조 | 동기 kW, 실제 압축기 전체 맵·흡입조건 및 실제 교정 |
| Stržinar 등, 2024 | https://data.mendeley.com/datasets/ypzswhhzh9/3 | 작업 이벤트와 공정 압력/전류 관계 | 공정 FAD·공용 kW 및 교정 세부 |
| Musa & Mohd Ali, 2026 | https://doi.org/10.1002/appl.70163, Tables 2, 3, 5 및 Figs. 2–4 | 시설 압력·평균 유량·전력 에너지 집계 | 원시 이력 비공개; 동기 측정/교정 원본 |
| Qiu 등, 2026 | https://github.com/masonYau/gasNetworkData/tree/main ; https://doi.org/10.1371/journal.pone.0332833 | 네트워크 최적화 문제 구성 후보 | 공기 압축기의 실측 에너지 자료 아님 |

## 6. 2026년 반도체 CDA 최신 직접 연구: 원심형까지 확장할 필요

Abdul Rahim Musa, Abdul Malik Mohd Ali (2026), Applied Research, Digital Twin–Enabled Pressure Optimization for Energy, Cost, and Carbon Reduction in Centrifugal Compressors: Industrial Validation in Semiconductor Manufacturing, 2026-08-17 공개. https://doi.org/10.1002/appl.70163 ; 공개 검색에서 본문이 노출된 출판사 페이지 https://onlinelibrary.wiley.com/doi/full/10.1002/appl.70163 . 말레이시아 반도체 공장의 운전 레코드 20,577개를 사용했다는 저자의 보고다. §3.1–3.5는 압력·유량·흡입온도·전력의 동기 수집과 압력 변경 전 디지털 트윈 평가를 설명한다. 시험압력은 8.9→8.5→8.0→7.5 bar이며 장비는 원심형이다. 압력의 gauge/absolute 기준은 공개 집계표만으로 확정할 수 없어 원단위 bar를 보존한다.

원문 §3.2 식(1)의 회귀식을 본 연구의 기호로 나타내면

$$
P=\beta_0+\beta_1 p_d+\beta_2 Q+\beta_3 T_{\rm in}+\epsilon .
$$

$P$ [kW], $p_d$ [bar], $Q$ [m³/h], $T_{\rm in}$ [K], $\epsilon$ [kW]. 비표준화 회귀라면 $\beta_0$ [kW], $\beta_1$ [kW/bar], $\beta_2$ [kW/(m³/h)], $\beta_3$ [kW/K]이다. Table 3은 압력 0.84 (p<0.001), 유량 0.06 (p=0.34)를 제시하나 실제 원단위에 적용할 완전한 절편·온도계수·정규화 역변환·공분산과 예측오차의 정확한 정의가 확인되지 않았다. 따라서 계수 0.84를 kW/bar로 채택하지 않는다.

Table 5에서 저자가 공개한 집계는 다음과 같다(원자료와 단위 그대로).

| 관측량 | baseline | optimized |
|---|---:|---:|
| 토출압 bar | 8.9 | 7.5 |
| 에너지 kWh/day | 64,619 | 57,890 |
| 평균 유량 m³/h | 12,337 | 13,506 |

출처: https://doi.org/10.1002/appl.70163 , Table 5, Figs. 2–4. 저자는 전력에너지 10.25% 감소, 모델 예측오차 5% 미만, 유량 변화가 통계적으로 유의하지 않음을 보고했다. 수치의 새로운 독립 계산: 표의 에너지 차이를 baseline으로 나누면 (64619−57890)/64619=10.41%이다. 원문의 10.25%와 일치하지 않으므로 반올림·집계 기간·분석 정의가 확인될 때까지 두 수치를 함께 보관한다. 또한 표의 평균 유량은 수치상 약 9.48% 증가했다. 유량이 요구범위에 있다는 보고와 유량이 완전히 동일하다는 주장은 다르다. 비유의성은 사전 동등성 한계를 만족했다는 증명이 아니다.

만약 에너지와 유량 집계가 같은 24시간·같은 측정 경계에 대응한다면, 계산상 baseline SEC=64619/(24×12337)≈0.2182, optimized SEC=57890/(24×13506)≈0.1786 kWh/m³(원문의 유량 상태). 이것은 조건부 직접 계산이고 정확한 FAD 기준, 기기별 kW, 보조기기 포함 여부 및 기간 일치 여부를 확인하기 전에는 C101 계수에 넣지 않는다. 저자가 제시한 연간 절감량 Table 4/6의 21.13 GWh/year와 이 표의 일간 차이 6,729 kWh/day를 단순히 365일로 환산한 약 2.456 GWh/year는 같은 경계인지 not found. 임의로 규모 배율을 만들지 않는다.

Data Availability Statement는 계약상 원시 데이터가 공개되지 않으며 요청에 따라 제공할 수 있다고 명시한다. 본문 직접 열람 요청은 실패했고 검색에 노출된 본문·표를 읽었다. 따라서 장비별 안정화 시간, 압력 기준, 서지 여유, 실제 흡입 상태/유량의 기준 및 계기 불확실성, 독립 held-out 분할과 전체 계수는 not found. 이 연구는 **원심형에도 압력별 맵과 안전 영역을 추가해야 한다는 현장 근거**이지 정속 스크류 계수를 변경하거나 동일 절감률을 모든 공장에 약속하는 근거가 아니다.

## 7. (e) 측정·검증의 이웃 분야 방법: 기준선과 블라인드 테스트

### 7.1 에너지 관리 및 경제학적 반사실

ISO 50006:2023, 제2판, Energy management systems — Evaluating energy performance using energy performance indicators and energy baselines는 EnPI 및 EnB의 수립·사용·유지와 성과 측정에 관한 지침이다. https://www.iso.org/standard/79367.html . CSA C837-16(R2021)은 압축공기 계측·기준선에 이를 연결하는 표준이다. https://webstore.ansi.org/standards/csa/CSAC83716R2021 . 원문 유료 세부절은 not found. EVO IPMVP Core Concepts 2022의 공식 공개 안내는 절감량을 직접 측정하는 것이 아니라 일관된 조건으로 보정한 전후 에너지 소비의 차이로 평가하고, 프로젝트별 M&V 계획과 경계를 정의하도록 한다. https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp .

따라서 프로젝트에서 시설 에너지 검증용 기준선(물리 모델과 별도)을 둘 수 있다.

$$
\widehat E_0(X)=b_0+b_1 V_{\rm del}+b_2 H_{\rm run}+\sum_j b_{3j}N_j+b_4 Z_T+\ldots,
$$
$$
\widehat{\Delta E}=\widehat E_0(X_1)-E_1 .
$$

$E,E_1$ [kWh], $V_{\rm del}$ [m³(ref)], $H_{\rm run}$ [h], $N_j$ [해당 생산 종류의 수량], $Z_T$ [예: 기준 온도 초과시간의 K·h], $b_i$는 해당 단위의 역수로 kWh가 되도록 추정, $X_1$은 비교기간의 외생·동일 서비스 조건이다. 단일 공장 회귀에서 중복되는 설명변수나 부하/공정 수와 유량 사이의 공선성을 확인한다. 공정 정지로 유량이 줄어든 것은 동등 서비스 조건의 효율 개선과 구별한다. 전후 변경의 영향을 받는 변수(예: 압축기 기동 횟수)를 무심코 보정 변수로 사용해 정책 효과를 제거하지 않는다.

위 회귀식은 설계 예시다. 정확한 $b_i$ 및 비교기간의 경제적 허용오차는 not found. 물리 맵의 검증과 통계 기준선 검증은 상호 보완이지만 같은 시험은 아니다. 동일한 공장·생산 조건에서 비교한다는 취지는 IPMVP에서 이전하며, 실제 인과효과의 확정은 교란·시기·서비스 차이에 대한 별도 검토가 필요하다. 출처: https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp ; https://www.iso.org/standard/79367.html .

경제적 배부와 물리적 전력은 구별할 것. 기간 총에너지 $E_W$에 대해 회계 배부는 예를 들어 $A_j=E_W V_j/\sum_j V_j$로 정의할 수 있다($A_j$ [kWh], $\sum_j V_j>0$). 실제 공정 $j$의 수요를 변경했을 때의 한계에너지는 동일 초기 상태와 외생 수요에서의 두 정책 재생 결과 $M_j=[E(d+\delta d_j)-E(d)]/\delta V_j$ [kWh/m³(ref)]로 별도 정의한다. 맵·모드·저장 제어의 비선형성 때문에 배부와 한계량이 같다는 보장은 없다. 말기 상태와 공정 서비스가 동일한 비교를 사용한다. 본 정의는 운영 최적화와 IPMVP 경계를 결합한 프로젝트 제안이며 물리 계측에 의한 개별 공정 전력이라는 주장이 아니다. 근거: https://doi.org/10.1016/j.ifacol.2022.07.056 ; https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp .

### 7.2 BOPTEST: 동일한 가상 공장과 KPI를 공유

Blum, Arroyo, Huang, Drgoňa, Jorissen, Walnum, Chen, Benne, Vrabie, Wetter, Helsen (2021), Journal of Building Performance Simulation 14(5), 586–610. https://doi.org/10.1080/19401493.2021.1986574 ; LBNL 서지·초록 https://eta-publications.lbl.gov/publications/building-optimization-testing ; 공개 프로젝트 https://ibpsa.github.io/project1-boptest/ .

BOPTEST는 Modelica/FMI 기반 가상 건물, 실행환경, 제어 입력 API 및 공통 KPI를 제공한다. 서로 다른 제어기를 같은 시험 케이스로 비교할 수 있지만 가상 모델에 대한 정책 성능 평가 자체가 실측 물리 정확도 검증은 아니다. 건물의 불쾌감 누적 지표의 개념(논문 §3.4)을 공정 공급 서비스에 다음과 같이 이전한다.

$$
D_p=\sum_j\int_W[p_{j,\min}(t)-p_j(t)]_+dt .
$$

$p_j,p_{j,\min}$ [bar, 같은 기준], $t$ [h], $D_p$ [bar·h, 공정 합]. 공정 평균으로 나눌 때는 공정 수 $J$를 명시한다. 순간 최저압 및 미충족량 $U_{\rm good}$도 함께 보존한다. 단순히 $SEC$가 낮다고 정책을 합격시키지 않는다. 예측 시나리오와 물리 에뮬레이터를 고정하고 제어기에 허용된 관측·예측 정보 및 조작 가능 레버만 제공한다. 이 방식은 공통 엔진의 상태 저장/복구와 결합 가능한 제안이다.

### 7.3 H1: 정적 제조사 맵의 공개 재현 시험 (완전 블라인드 아님)

§4.2의 GA22VSDS 맵에서 입력 및 평가 지점을 분리한다. 개발자가 34.3, 98.4, 142.3, 176.4 acfm 네 점의 전력만 받아 구간선형 맵을 만들고 평가자가 나머지 두 점 55.5, 119.7 acfm의 실제 전력을 보관한다. 압력 102 psig, 해당 데이터시트 시험 조건으로 고정. 입력 이력은 정적 한 점씩 1시간에 해당하는 평균 유량으로 해석하여 단위 검사를 할 수 있으나 실제 1시간 실측이라는 뜻은 아니다.

$$
\widehat P(55.5)=6.4+(16.4-6.4)\frac{55.5-34.3}{98.4-34.3}\approx9.7073\ {\rm kW}
$$
$$
\widehat P(119.7)=16.4+(23.4-16.4)\frac{119.7-98.4}{142.3-98.4}\approx19.7964\ {\rm kW}.
$$

| 점 acfm | 공개 선언 kW | 계산 예측 kW | 오차 kW |
|---:|---:|---:|---:|
| 55.5 | 9.7 | 9.7073 | +0.0073 |
| 119.7 | 19.7 | 19.7964 | +0.0964 |

출처: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsds/GA22VSDs%20150%20-%20102psi%20Air%20Cooled.pdf . 계산은 독자적 보간 점검으로 RMSE 약 0.0684 kW. 이 표의 공개값을 이미 보았으며 완전 블라인드가 아니고, 제조사 데이터가 실측 원시 기록인 것도 아니다. 장치가 실제 압력 변동/사이클에서 동작하는 경우를 통과한 것이 아니다. 진짜 독립 정적 검증은 같은 모델의 다른 시험 장비/다른 날에 고정된 입력점으로 계측하거나 제조사에 미열람 시험점을 요청해야 한다.

### 7.4 H2: 철도 데이터로 검증할 수 있는 것은 무엇인가

공개 MetroPT2 파일(https://zenodo.org/records/7766691)에 대해 다음 시간순 분할을 사전에 제안한다. 날짜는 공개 설명의 관측 범위 안에서 연구자가 선택한 것으로 특정 일자의 모든 채널 존재 여부는 실제 CSV에서 확인해야 한다. 시간대는 원자료의 기록 관례로 고정하고 확인되지 않으면 not found.

| 구분 | 입력/목적 | 평가 데이터 |
|---|---|---|
| 학습 | 2022-04-28~05-20: 압력·유량·초기 모드·밸브/전류로 모드 분류기 및 전력 외 동특성 식별 | 해당 기간 내부의 연속 시간 블록 |
| 교정/허용범위 | 05-21~05-31: 계수 선택, 정상 모드 상태와 예측 허용오차 후보의 설정 | 학습 기간에 포함되지 않는 연속 블록 |
| H2-normal | 06-01 00:00~06-03 00:00(끝 제외), 정상 이력 후보 | 최초 압력/모드와 실제 유량, 외생 관측만 입력; 다음 압력 및 모드 변화 예측 |
| H2-stress | 06-04 00:00~06-05 00:00(끝 제외) | 누설 사건; 시간대와 라벨은 평가자만 공개, 알려지지 않은 누설은 입력으로 주지 않는 경우의 모델 적용 한계 확인 |

유량계 위치에 따라 H2-normal에서 유량이 공급량이면 공급 입력을 사용하고 수요/저장량을 다른 독립 채널로 확인해야 한다. 수요·저장조 유효체적 및 온도가 식별되지 않으면 압력의 닫힌 동적 재생은 not found. 압력의 관측 이력을 입력으로 주고 밸브/전류 모드를 예측하는 조건부 검증은 가능하나 이를 압력 예측으로 계산하지 않는다. 모든 상태 분류 입력/정답 센서의 중복을 금지한다(예: 전류를 정답 분류에 사용한다면 같은 시점 전류를 입력으로 넣지 않는다).

오차: 압력 RMSE [bar], 사건/천이 시각 절대오차 [s], loaded 시간비 차이 [percentage point], 유량을 독립 예측한 경우 RMSE [m³/h, 원단위]. 압력계 사양에서 0.08 bar 특성편차 한계를 확인했으나 실제 불확실성은 unknown이므로 합격 기준을 확정할 수 없다. 에너지 RMSE [kW], SEC [kWh/m³]의 실제 시험은 동기 실전력 부재로 not found. 이 자료로 압축기 모델 전체를 검증했다고 표기하지 않는다. 사건·데이터 근거: https://doi.org/10.1038/s41597-022-01877-3 ; https://zenodo.org/records/7766691 ; 계기 사양 https://www.ifm.com/de/en/product/PT5414 .

### 7.5 H3: 실제 공장 CDA의 독립 보류 검증 — 사전등록 가능한 프로토콜

반도체 시설에서 실제 H3를 수행하려면 2026년 Musa & Mohd Ali 연구의 보유 이력 또는 다른 계측 공장의 신규 계측이 필요하다. 원 데이터는 공개되지 않았으므로 이번 보고서의 실제 검증 결과는 not found. https://doi.org/10.1002/appl.70163 . 다음은 수행 조건과 입력을 구체화한 **신규 시험 설계**이며 해당 저자의 비공개 절차를 재현했다는 주장이 아니다.

| 구분 | 사전 고정할 사항 |
|---|---|
| 장비 계수 학습 | 별도 인수시험/정상 운전 기간의 패키지별 P–Q–p–흡입상태 맵, 실제 제어기 상태 및 블로다운 계수; 평가기간의 전력은 은닉 |
| 평가 기간 | 이후 연속 7일 한 생산 사이클을 최초 후보로 선택; 시작·끝 날짜, UTC 오프셋, 설비 변경 및 고장 제외규칙을 등록. 7일은 프로젝트 예시이며 필요하면 별도 새 평가계획을 작성 |
| 입력 이력 | 시간당 공정 계획·실제 요청 유량, 외생 온도/흡입압/습도, 건조기 상태, 사용 가능 장비와 압력밴드, 초기 저장 질량/온도/압력과 모드 타이머. 1초 원시 계측 또는 제어 주기를 포착하는 동기 로그를 확보하고 시간 적분 후 엔진 틱으로 정렬 |
| 조건부 시험 | 압력/모드 이력을 입력으로 준 뒤 패키지 kW·kWh만 예측; 수요-압력-모드 결합 정확도의 주장 금지 |
| 결합 시험 | 수요, 외생조건, 제어 설정, 초기 상태만 입력; 토출 및 말단 압력, 실제 전달량, 운전 모드, 전체 전력까지 예측 |
| 독립 관측 | 전력계로 적분한 패키지/시설 kWh, 유량계 적산량과 원기준 상태, 말단 압력/품질, 로컬 서비스 미충족량; 계기 정확도, 교정일 및 시간동기 정보 |
| 교란 통제 | 생산 종류·교대·정비·설비 구성·누설·환경 및 가격 변경을 기록. 제어 정책 비교에는 외생 조건/서비스 동등성 및 초말 저장조건을 고정 |
| 공개 시점 | 입력·코드·맵·계수·판정 계약 해시를 고정한 후 독립 평가자가 출력 관측을 공개. 재적합한 경우 새 기간을 사용 |

이웃 분야 근거: https://doi.org/10.1002/appl.70163 ; https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp ; https://doi.org/10.1080/19401493.2021.1986574 . 이 기간과 센서 요구는 프로젝트 설계 결정이며 산업 표준에서 모든 공장에 7일·1초를 명령한다는 뜻은 아니다.

### 7.6 허용오차와 계측 불확실성은 목적에서 먼저 결정

관측 $y_k$와 예측 $\hat y_k$에 대해
$$
{\rm RMSE}_y=\sqrt{\frac{\sum_k h_k(\hat y_k-y_k)^2}{\sum_k h_k}},\quad
b_E=\widehat E-E,\quad r_E=\frac{\widehat E-E}{E},\quad
b_{SEC}=\widehat{SEC}-SEC.
$$

$h_k$ [h]로 가중; RMSE의 단위는 관측량의 단위(kW, bar, m³(ref)/h), $b_E$는 kWh, $r_E$는 무차원($E>0$, %로 보고할 때 ×100), $b_{SEC}$는 kWh/m³(ref). 0에 가까운 유량/에너지에서 상대오차는 사용하지 않는다.

계측 불확실성 전파(일차 근사): $R=E/V$, $V>0$이면
$$
u_R^2\simeq \frac{u_E^2}{V^2}+\frac{E^2 u_V^2}{V^4}-2\frac{E}{V^3}{\rm Cov}(E,V).
$$

$u_E$ [kWh], $u_V$ [m³(ref)], $u_R$ [kWh/m³(ref)]. 이 식은 계측의 공분산을 유지하며 계기 스펙의 최대오차를 자동으로 표준불확실성 $u$로 해석하지 않는다. 공통 교정 오차는 많은 틱을 평균한다고 사라지지 않는다. 시간창 및 블록 단위의 상관을 고려한다. 근거: JCGM 100:2008, https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; 에너지 기준선 https://www.iso.org/standard/79367.html ; IPMVP https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp .

허용오차 선택은 실제 결정 민감도에서 시작한다. 예시로 두 정책의 최소 의미있는 에너지 차이가 $D$ [kWh]이면, 정책당 보수적인 최대 오차 예산 $T_E$가 $2T_E<D$여야 두 오류의 최악 부호에서도 에너지 순위가 보존된다는 충분조건을 얻는다(삼각부등식). 실제 상대 정책 오차가 상관되면 짝차의 불확실성을 직접 추정하고 무조건 독립이라고 놓지 않는다.

| 평가량 | 허용오차 선택 절차(평가 전) | 예시 (프로젝트 제안) |
|---|---|---|
| 총 E, SEC | 정책의 최소 의미 있는 차이와 계측 불확실성에서 절대/상대 한계 산정 | 100 kWh 차이를 분간해야 하는 시험이라면 정책별 40 kWh 오차 예산(2×40<100) |
| 말단 압력 | 실제 공정 최소압과 운영 여유보다 작은 예측 허용오차 계약 | 0.2 bar를 후보로 두되 계측/공정 여유가 이를 허용하는 경우에만 |
| 서비스 부족 | 공정 요구 및 실제 업무 중단 허용량 | 필수 공정 0 m³(ref) 미충족을 예시 하드 제약으로 선택 |
| 모드 천이 | 로그 샘플링과 실제 제어 타이머를 고려 | 시각 오차 1개 로그 간격 이내 등 후보; 실제 기록 동기 정확도가 충분해야 함 |
| 시설 정책 비교 | 동일 수요/초말 저장 조건의 반복 블록/짝 비교, 사전에 정의한 분석 창 | 절감률뿐 아니라 압력 부족·생산수량·시작횟수 동시 보고 |

실제 공장의 승인된 허용오차·최소 정책 차이는 not found. 위 숫자는 선택 예시이지 출판된 합격규격이 아니다. 참값과의 비교 불확실성 상한 $U$ 및 응용 한계 $T$가 주어진 경우 $|b|+U\le T$면 합격, $|b|-U>T$면 불합격, 나머지는 inconclusive로 두는 보수적 계약도 가능하다. 기존 C101의 V0 보존→V1 정적 맵→V2 동적→V3 시설 검증 등급을 유지하고 이웃 분야의 시험을 등급별로 추가한다.

## 8. 공통 엔진에 이전할 구조와 우선순위

내부 설계안: 이미 프로젝트가 가진 FMI/Modelica 연결과 상태 저장/복구를 전제로(개별 공압 구현 여부는 별도 확인 필요) 유틸리티 인터페이스를 다음처럼 확장한다. BOPTEST의 API/에뮬레이터 구분과 에너지 관리 경계가 출발점이다. https://ibpsa.github.io/project1-boptest/ ; https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp .

| 모듈 | 최소 필드/책임 | 다음 단계 |
|---|---|---|
| ProcessDemand | toolId, recipeState, requestedFlowRef, requiredPressure, quality, deliveredFlowRef | 라벨별 수요/유량 실측 연결 |
| UtilityMap | deviceId, technology, mode, suctionState, dischargePressure, flowRef, packagePower, interpolationDomain, evidenceURL | 정속 선언점, VSD 다점 맵, 원심형 feasible region 분리 |
| UtilityState | tankMass, temperature, controllerModes, timers, branchState | 상태 복구 시 타이머까지 일치 |
| UtilityController | hysteresis, sequencing, constraint, forecast, action, fallback | 기본 제어기를 먼저 검증하고 MPC/MILP는 별도 실험 팔 |
| UtilityLedger | generated, delivered, good, leak, purge, storageDelta, unmet, kWh by boundary | 평균 SEC/한계 SEC/비용 배부 별도 |
| EvidenceTestCase | datasetVersion, channels, units, boundaries, meterSpec, uncertainty, fitWindow, testWindow, tolerance, hash, evidenceGrade | H1/H2/H3 시험별 판정 범위 명확화 |

우선순위 P0: 장비별 지도/단위/경계 및 모드의 출처 저장, 가용 용량과 수요의 분리. P1: 저장/압력/상태 천이 및 서비스 부족을 보존하고, H1 정적 보간을 단위시험에 추가한다. P2: 철도 H2와 제조 공정 라벨을 읽는 데이터 어댑터를 추가하되 에너지 검증과 구분한다. P3: 시설에 실제 kW 및 공정 유량을 계측해 H3를 독립 실행한다. P4: 검증된 모델 위에서 조합 최적화, 예보 오차 및 MPC를 평가한다. 순서는 연구자의 제안이며 연구 문헌이 지정한 유일한 개발 순서가 아니다.

## 9. 확립/통상/미확정의 판정과 조사 한계

| 주장 | 판정 및 출처 |
|---|---|
| 장비 가용 능력, 부분부하, 최소 언로딩, 사이클을 구분할 수 있다 | 확립된 공개 HVAC 모델 구조; 공압 적용은 설계 제안. https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/chillers.html |
| 장비의 성능점과 운전가능 조합을 최적화에 연결할 수 있다 | OR 수치모델의 사례; 실제 공장 성과와 구별. https://doi.org/10.1016/j.ifacol.2022.07.056 ; https://doi.org/10.1371/journal.pone.0332833 |
| 정속 영유량 전력비는 약 0.29~0.32이다 | 두 특정 제조사 선언점만 성립; 보편 범위 아님. https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-100%20CAGI%20Data%20Sheet.pdf ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-125%20CAGI%20Data%20Sheet.pdf |
| 철도 압축기 공개 유량·압력·전류 시계열을 이용할 수 있다 | 공개 데이터 확인. 전류는 kW가 아님. https://zenodo.org/records/7766691 ; https://doi.org/10.1038/s41597-022-01877-3 |
| 압력 조정으로 모든 공장에 약 10% 절감이 생긴다 | 일반화 not found. 특정 2026 사례에 한정, 공개 집계 숫자와 논문 절감률도 구별. https://doi.org/10.1002/appl.70163 |
| 예측 오차가 5% 미만이라는 문구가 독립 공장 모델의 합격을 보장한다 | not found; 오차 정의·독립 평가 창·교정 및 목적의 확인 필요. https://doi.org/10.1002/appl.70163 ; https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp |
| 학습이나 MPC가 반드시 기존 제어보다 효율적이다 | not found; 동일 서비스 및 동일 시나리오의 비교 필요. https://doi.org/10.1080/19401493.2021.1986574 |
| 통계적 비유의성이 서비스 동등성을 증명한다 | 미확정; 프로젝트는 실제 최소 서비스와 동등성 한계를 사전에 정할 것. 사례 https://doi.org/10.1002/appl.70163 ; 비교 경계 https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp |

이번 조사는 2021–2026년 웹 검색 결과 중 공개적으로 확인한 자료에 제한되며 체계적 문헌고찰이나 전수 검색이 아니다. 일부 2026/2025 논문의 직접 본문 접근이 차단되어 검색에서 노출된 본문·표 또는 초록만 활용했다. 세 제조사 PDF의 screenshot 요청은 실패했으므로 원 PDF 시각 대조가 필요하다. 철도 CSV와 제조 현장 파일의 전체 다운로드·재실행 및 계측기 설치 개체 교정 확인은 미수행. 서로 다른 제조사의 성능표와 철도 유량을 결합해 마치 한 장비의 전력과 유량을 동시에 측정한 듯한 검증을 만들지 않았다. 실제 기기별 다압력/흡입상태 성능, 과도 전력·기동 에너지, 원심형 전체 운전 가능 맵, 실제 허용오차, 미열람 산업 원시 데이터의 완전 검증은 not found. 기준 상태, 시험 기간 분할, 목적함수, 예시 허용오차는 사용자 확정값이 아닌 본 보고서의 선택이다.

## 10. 최종표 — 이번 이웃 분야 시각이 우리 사례에서 바꾸는 것

| ID | 무엇을 바꿀 것인가 | 근거 URL |
|---|---|---|
| C101-A01 | 냉동기의 용량·EIR·사이클 분리 원리를 가져오고, 공압의 공급량·전력·모드를 각각 기록한다. 냉동기 계수는 사용하지 않는다. | https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/chillers.html |
| C101-A02 | 제조사마다 다른 영유량 전력 및 최소 VSD 용량을 저장. GA7 두 점·GA22VSDS 여섯 점을 새로운 초기 맵 후보로 추가한다. | https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-100%20CAGI%20Data%20Sheet.pdf ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-125%20CAGI%20Data%20Sheet.pdf ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga22-37-vsds/GA22VSDs%20150%20-%20102psi%20Air%20Cooled.pdf |
| C101-A03 | 다중 공급 장비의 허용 조합과 맵을 제어 최적화에 연결하고, 최적화 후보를 원 물리 모델에서 다시 평가한다. 원심형 surge/choke 영역을 별도로 요구한다. | https://doi.org/10.1007/s00186-021-00745-x ; https://doi.org/10.1016/j.ifacol.2022.07.056 ; https://www.numdam.org/articles/10.5802/ojmo.29/ ; https://doi.org/10.1371/journal.pone.0332833 |
| C101-A04 | 실제 공정 수요와 공급 스케줄·전력요금을 함께 평가하되 필수 서비스는 별도 제약으로 유지한다. | https://doi.org/10.13205/j.hjgc.202508014 ; https://doi.org/10.1016/j.enbuild.2024.114919 |
| C101-A05 | 철도 1 Hz 로그에서 압력·유량·모드의 시간 구조와 누설 스트레스 시험을 설계한다. 전류로 kWh를 대신하지 않는다. | https://doi.org/10.1038/s41597-022-01877-3 ; https://zenodo.org/records/7766691 ; https://www.ifm.com/ie/en/product/SD6500 ; https://www.ifm.com/de/en/product/PT5414 |
| C101-A06 | 작업단계 라벨과 로컬 압력 관측을 공정 수요 생성기의 독립 인터페이스로 추가한다. | https://doi.org/10.1016/j.dib.2024.110619 ; https://data.mendeley.com/datasets/ypzswhhzh9/3 |
| C101-A07 | 최근 반도체 CDA 사례를 근거로 원심형 압력·유량·흡입 상태의 별도 계측 계획을 세운다. 집계값은 조건부 벤치마크로만 사용한다. | https://doi.org/10.1002/appl.70163 |
| C101-A08 | 시설 에너지 기준선과 단위당 전달량의 경계를 명시하고, 같은 서비스 및 외생 조건으로 보정된 비교를 한다. | https://www.iso.org/standard/79367.html ; https://webstore.ansi.org/standards/csa/CSAC83716R2021 ; https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp |
| C101-A09 | 동일한 에뮬레이터·KPI·제어 입력 계약으로 정책 실험을 재현한다. 예보 오차도 실제 관측에 맞춰 별도 생성한다. | https://doi.org/10.1080/19401493.2021.1986574 ; https://ibpsa.github.io/project1-boptest/ ; https://doi.org/10.1080/19401493.2025.2453537 |
| C101-A10 | 공개 성능점 H1, 철도 상태 H2, 실제 공장 H3를 분리한다. 사전에 계측 불확실성·허용오차·데이터 분할을 등록하고 결과를 본 뒤 기준을 바꾸지 않는다. | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.evo-world.org/en/products-services-mainmenu-en/protocols/ipmvp ; https://zenodo.org/records/7766691 ; https://doi.org/10.1002/appl.70163 |
