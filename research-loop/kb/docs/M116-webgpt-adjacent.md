---
id: M116-webgpt-adjacent
question_id: M116
domain: manufacturing-processes
source: webgpt-adjacent
title: 레이저 절단 속도와 절폭·보조 가스 소모
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LASER_CUTTING 행의 공정 모델·실측 연결 한계
---
# M116 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M116 — 판재 레이저 절단의 절단폭·가스 사용량 축약 모델: 이웃 분야의 전이와 2021–2026년 동향

조사일: 2026-11-29. 대상: TAKT의 금속가공·배터리·코팅·조립 공정과 공통 물리 엔진. 기존 총론(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M116/webgpt.md)을 GitHub 플러그인으로 읽었다. 기존의 Lind 열수지, Vora Ti6Al4V 국소 회귀, Orazi 노즐 유량, ISO 9013 및 기존 보류 실험을 다시 조사하는 대신, 이웃 분야의 물리·계측·제어·실험설계가 그 모델을 어떻게 바꿔야 하는지 조사했다. Deep Research 미사용.

표기: [확립] 보존법칙 또는 표준의 명시적 범위, [실측] 특정 실험에서 직접 보고한 결과, [관행] 실제 적용 사례, [조건부] 재료·장비·모드에 의존하거나 전이가 검증되지 않은 결과, [제안] 본 조사에서 유도한 구현·검증 방법. not found는 이번 공개자료 접근에서 찾거나 확인하지 못했다는 뜻이다. 실제 검증을 수행한 것과 검증 계획을 구분한다.

## 0. 결론: 절단 모델을 공정 모드와 관측 가능성을 포함하는 작은 동적 시스템으로 확장하라

기존 총론의 에너지 게이트·절단폭·가스 적분·드로스 게이트는 유지한다. 추가할 것은 세 가지다.

1. **모드가 바뀌면 계수도 바뀐다.** 적층 제조에서 흡수율과 용융부 형태는 독립적인 고정 상수가 아니다. 배터리 집전체에서는 같은 선에너지를 주어도 빔의 조사강도와 펄스 방식에 따라 다른 결과가 나온다. 따라서 폭 하나의 선형식으로 철판·동박·알루미늄박·다층 전극을 모두 표현하지 않는다. 근거: Simonds et al. (2021), Applied Materials Today, https://doi.org/10.1016/j.apmt.2021.101049 ; Angeloni et al. (2024), Journal of Materials Processing Technology, https://doi.org/10.1016/j.jmatprotec.2023.118266 .
2. **가스 공급량과 제거 성능을 별개로 계측한다.** 공압 분야의 시험된 유량 특성은 공급망과 밸브의 축약에 적합하다. 그러나 박판에서 배출이 제한되는 이유는 유량만이 아니라 용융부의 표면장력·방향성·절단면 형상이다. 근거: ISO 6358-1:2013 및 2026년 불확도 개정 https://www.iso.org/standard/56612.html ; https://www.iso.org/standard/88078.html ; Suwito et al. (2026), Int J Adv Manuf Technol, https://doi.org/10.1007/s00170-026-18426-6 .
3. **제어와 모델 검증을 분리한다.** 가공 중 영상으로 드로스를 추정하는 모델과, 사전 설정으로 드로스를 예측하는 물리 모델은 서로 다른 입력 계약을 가져야 한다. 2026년 이중루프 연구는 전자의 활용을 보여 준다. 적층 제조 NIST AM-Bench의 사전 공개 입력·사후 공개 결과 방식은 후자의 검증에 전이 가능하다. 근거: Guerra et al. (2026), Optics & Laser Technology, https://doi.org/10.1016/j.optlastec.2026.114980 ; NIST, 2022 https://www.nist.gov/ambench/amb2022-01-benchmark-challenge-problems .

| 이웃 분야 | 가져올 구조 | 가져오면 안 되는 것 |
|---|---|---|
| 레이저 적층 제조·용접 | 실측 흡수, 열 모드, 단위 면적 조사량, 시간 정렬, 독립 열물성 및 블라인드 검증 | 용융풀 깊이=절단 관통 깊이, 용접 키홀 임계 흡수율=절단 임계값 |
| 배터리 전극·연료전지 박판 | 층별 출력, 조사강도/플루언스 좌표, 좌우 드로스와 결함 분류 | 박판의 계수를 mm급 판재에 전이 |
| 공압·유체 제어 | 유량 특성 시험, 기체 저장량 수지, 밸브 개폐 천이 | 공급 압력만으로 kerf 내부 전단력과 드로스 결정 |
| 공정 제어·통계 | 관측모델 분리, 상위 실패 감시, 실험 단위의 보류, 위험 제약 최적화 | 영상 분류 정확도를 사전 물리모델 정확도로 해석 |
| 생산계획·원가 | 양품당 자원 비용, 설비 가동시간과 공정 사용량을 분리 | 고압을 무조건 낭비, 최대 속도를 무조건 경제 최적점으로 평가 |

이 표는 전이 제안이며 각 근거는 아래에 상세히 연결한다. 가정: 최초 채택은 CW 금속 판재·재질별 프로파일이며, 실제 현장 장비의 상세 입력 이력·도면 공차는 제공되지 않았다. 펄스·박막·다층 소재·산소 절단을 동일 계수로 묶지 않는다. 이 보고서의 수치 예시는 문헌 데이터의 검증과 시뮬레이션 설계이지 실제 생산 장비의 운전 지시가 아니다.

## 1. (a) 이웃 분야에서 가져오는 공정 경계와 계측 계약

### 1.1 광학 입력을 장비 명령에서 분리: 적층 제조 계측 사례

[실측] NIST A-AMB2022-01은 적층 제조를 모사하는 금속판에 레이저를 조사하고, 적분구 반사광 측정과 고속 X선 영상으로 흡수출력과 용융부 형상을 동시에 얻었다. Ti6Al4V 데이터를 보정용으로, Al 5182를 당시 비공개 검증용으로 사용했다. 조사 장치의 사양: 파장 1070 nm, waist 직경 49.5 ± 5 µm, 시편면 직경 122.5 ± 3.0 µm(1/e²), 초점 아래 2.8 mm, 입사각은 표면 법선에서 7°. X선 50,000 frames/s, 노출 2.5 µs, 광학 신호 시간 분해능 40 ns. 수치와 ± 표기는 원문 방식 그대로이며, 전체 추적 가능한 확장불확도로 해석하지 않는다. 출처: NIST (2022), §2.1–2.4, https://www.nist.gov/ambench/amb2022-01-benchmark-challenge-problems .

[제안] M116에서 정의할 공정 경계는 다음 네 개의 장부를 연결한다. 공정 중간 상태를 저장하는 공통 물리 엔진의 목적에 맞게 모든 데이터에 동일 clock_id와 작업품 ID를 부여한다.

| 경계 | 입력 및 단위 | 독립 계측/실험 | 실패 시 |
|---|---|---|---|
| 재료 | 두께 h(x) [m], 층별 h_j [m], 재질/lot, T_i [K], 표면/코팅 | 여러 경로 위치에서 교정 마이크로미터 또는 박막 두께 측정; 다층은 단면과 층별 두께 | 알려지지 않은 재료를 스테인리스 기본값으로 채우지 않음 |
| 광학 | 실제 입사 P(t) [W], d_f 및 d(z) [m], z_f [m], 파장 λ [m], 모드 CW/PW, 펄스 파형 | 파워미터, 실측 caustic, 축별 beam width/정의, 센서 시간 정렬 | 명판 출력·파이버 직경을 실측 대신 쓰지 않음 |
| 운동 | 경로 위치 x(t) [m], v=dx/dt [m/s], 가속도 a [m/s²], 곡률 κ [1/m] | CNC/스캐너 위치 로그와 시간, 소재도 움직이는 경우 상대속도 | v=0이면 선에너지 미정, 피어싱 또는 정지 상태로 분기 |
| 공압 | 공급·헤드의 p_1,p_2 [Pa absolute], T_1 [K], 질량 유량 q_m [kg/s], 밸브 위치/노즐 ID | 교정된 가스별 유량계, 압력·온도, on/off 단계 응답 | 게이지압→절대압 변환 정보 및 기준 체적 조건 누락이면 unknown |
| 출력 | w_top, w_bottom, w_min [µm], 관통/분리 여부, D_height [µm], D_diameter [µm], 부착면적 [mm²], 잔여 질량 [kg] | 위치와 시간이 정합된 영상, 독립 단면/광학현미경, 검사한 길이와 표본 수 | 드로스 높이/직경/면적을 동일 물리량으로 합치지 않음 |

계측 선택의 근거: NIST 위 실험; ISO 11146-1:2021 빔 폭·전파 https://www.iso.org/standard/77769.html ; ISO 11554:2025 광출력 https://www.iso.org/standard/85866.html ; ISO 6358-1:2013 공압 유량 시험 https://www.iso.org/standard/56612.html ; ISO 3611:2023 마이크로미터 https://www.iso.org/standard/77951.html ; 실제 박판의 상·하면 영상 계측 Suwito et al. https://doi.org/10.1007/s00170-026-18426-6 . 여기서 계측 표는 구현 제안이며 표준 전체 조항 적합성을 보증하지 않는다.

### 1.2 배터리·코팅 분야: 한 개의 kerf 값이 놓치는 상태

[실측] Berhe, Oh, Park, Lee (2022), Journal of Materials Research and Technology 16, 322–334, 실리콘 음극 연구는 top/kerf/clearance/burr 폭을 구분하고 부분절단, 집전체 부분 용융, 활성층 완전 제거 등을 별도 현상으로 분류했다. 속도의 ANOVA 기여율로 kerf 53%, clearance 55%, burr 67%를 보고했다. 이는 해당 DOE에서의 변동 분해이지 물리 보편상수나 다른 조건의 인과 효과가 아니다. https://doi.org/10.1016/j.jmrt.2021.11.135 .

[실측/조건부] Angeloni, Magrini, Liverani, Fortunato (2025), Optics & Laser Technology 189, 113119는 코팅된 LIB 전극에서 속도 최대 11 m/s를 조사했고, 음극 5.5 m/s와 양극 4.4 m/s 조건에서 clearance 20 µm 미만과 HAZ 30 µm 미만의 고품질 결과를 보고했다. 이것은 실험별 재료·구조의 결과이고 가스 보조 두꺼운 철판의 허용치가 아니다. https://doi.org/10.1016/j.optlastec.2025.113119 ; https://hdl.handle.net/11585/1018070 .

[제안] 공통 엔진은 출력 자료형을 part_change = {cut_path, layer_removal_fraction[], separated, kerf_geometry, heat_affected_width, dross_side_metrics, unresolved_defects}로 관리한다. 금속 단층 프로파일에만 단일 두께, 다층에는 층 ID와 제거 상태를 별도로 둔다. 활성층만 제거되면 집전체가 아직 연결될 수 있으므로 complete를 발행하지 않는다. Berhe 연구의 실제 흡수율과 회귀계수 상세 전사 및 각 층의 시간별 독립 제거량: not found(이번에는 공개 초록/색인 접근 수준).

## 2. (b) 최소 지배식의 확장 — 에너지, 모드, 가스

### 2.1 선에너지에서 조사강도·체류시간까지

[확립/유도] 에너지를 시간과 이동거리로 적분한다. 기존 총론의 열수지에 다음 독립 입력 축을 추가한다. 정상 구간 v>0에서

$$
A_f=\frac{\pi d_f^2}{4},\quad I=\frac{P}{A_f},\quad
\tau_b=\frac{d_f}{v},\quad \Phi=I\tau_b=\frac{4P}{\pi d_f v},\quad
e_{\rm inc}=\frac{P}{v}.
$$

P [W] 실제 입사 광출력; d_f [m] 해당 공정면에서 정의된 유효 조사 직경(초점과 면이 다르면 d(z_surface) 사용); A_f [m²] 원형 등가 조사 면적; I [W/m²] 명목 면적 기준 평균 조사강도(가우시안 peak와 다름); τ_b [s] 대표 체류시간; Φ [J/m²] 명목 플루언스; e_inc [J/m] 선에너지. Angeloni et al. (2024) §2.2, Eqs. (1)–(4)의 CW 조사강도/플루언스 정의에 기반한 단위 변환과 유도. https://doi.org/10.1016/j.jmatprotec.2023.118266 .

예를 들어 공개 실험 Table 2의 CW_A1, CW_A3은 각각 P=170 W, v=4.75 m/s 및 P=500 W, v=14 m/s이다. 계산하면 e_inc=35.789와 35.714 J/m로 비슷하지만 원문의 I는 각각 5.1과 15.1 MW/cm²다. Φ는 두 조건에서 70 J/cm²로 설계되었다. 즉 P/v만 저장하면 두 실험의 독립 입력 차이가 소실된다. 이 비교는 입력 설계의 예이며 해당 두 시편의 동일/상이한 관통 결과나 절단폭을 새로 추정한 것이 아니다. 출처: Table 2 https://doi.org/10.1016/j.jmatprotec.2023.118266 .

펄스 프로파일에서 균일 펄스일 때의 정의 [제안/유도]:

$$
E_p=\int_{\rm pulse}P(t)dt,\quad
\bar P=f_p E_p,\quad N_b\simeq f_p d_f/v,\quad
\Phi_p=E_p/A_f.
$$

E_p [J/pulse], f_p [Hz], N_b [pulse] 대표 조사점 통과 중의 기대 펄스 수(기하 평균, 실제 정수 펄스 이력은 별도), Φ_p [J/m²/pulse]. 불균일 펄스·빔 overlap·scan acceleration에서는 실제 공간·시간 이력을 사용한다. 평균 P/v를 동일하게 맞춰도 peak power와 펄스 폭이 같다는 뜻이 아니다. 문헌의 펄스 플루언스 규약과 장비 출력 파형을 저장해야 한다. 근거: Angeloni et al. Eqs. (2),(4) https://doi.org/10.1016/j.jmatprotec.2023.118266 .

### 2.2 흡수 에너지와 열수지: 독립 계측이 먼저

흡수 광출력의 관측 경계:

$$
P_{\rm abs}(t)=P_{\rm in}(t)-P_{\rm refl}(t)-P_{\rm trans}(t),\qquad
\eta_A(t)=P_{\rm abs}(t)/P_{\rm in}(t).
$$

P_in, P_refl, P_trans [W]는 각각 경계를 통과하는 입사, 반사 및 투과·빠져나가는 광출력이다. 동일 광학 경계에서 산란된 출력도 회수하거나 불확도에 포함한다. P_in>0에서 η_A [-]는 입사 대비 흡수 분율, P_in=0에서는 미정이다. NIST의 적분구 방법은 투과 0인 금속 실험에서 사용되었다. 절단 관통 후 빠져나가는 광선을 무조건 0으로 놓으면 안 된다는 점이 이웃 분야와의 차이다. 근거: NIST §2.1 https://www.nist.gov/ambench/amb2022-01-benchmark-challenge-problems ; Simonds et al. (2021) https://doi.org/10.1016/j.apmt.2021.101049 .

[제안] 기존 열수지를 상태 구간 k에서 다음 형태로 일반화한다.

$$
\Delta E_{{\rm abs},k}=\int_{t_k}^{t_{k+1}}\eta_A(t)P(t)dt,\qquad
\Delta x_k=\int_{t_k}^{t_{k+1}}v(t)dt,
$$

$$
\Delta H_k=\Delta E_{{\rm abs},k}+\Delta E_{{\rm rxn},k}
-\Delta E_{{\rm loss},k}-\Delta E_{{\rm removal},k},
$$

$$
e_{{\rm abs},k}=\Delta E_{{\rm abs},k}/\Delta x_k,\quad
S_{E,k}=\frac{\Delta E_{{\rm abs},k}+\Delta E_{{\rm rxn},k}-\Delta E_{{\rm loss},k}-\Delta H_k}{\Delta x_k\sum_j h_j w_{{\rm req},j}H_{v,j}}.
$$

ΔE, ΔH [J]; Δx [m]; h_j 및 w_req,j [m]; H_v,j [J/m³] = ρ_j(∫ c_p,j dT + L_f,j), ρ_j [kg/m³], c_p,j [J/(kg·K)], L_f,j [J/kg]. e_abs [J/m], S_E [-]. ΔH는 별도로 독립 모형/계측에서 얻는 비제거 제어체적의 저장 에너지 변화이며, ΔE_removal은 실제 제거에 소비된 엔탈피다. 같은 에너지 항을 두 번 빼지 않는다. 계산식 S_E의 분자가 제거 엔탈피와 같아지는 완전한 에너지 회계의 경우, 관통 조건에 필요한 독립 목표 폭 w_req,j와 비교하는 진단량이다. ΔH를 목표 폭에 맞춰 역산하면 안 된다. Δx=0일 때 두 비율을 계산하지 않는다.

첫 버전은 질소·정상 직선에서 ΔH≈0, ΔE_rxn≈0을 가정하고, 일정 손실 모형을 쓴다. S_E<1이면 주어진 독립 필요 단면의 열량 부족, S_E≥1은 열량 조건일 뿐 가스 배출과 실제 분리 성공은 별도 검사다. 다층 전극의 증발/열분해·접착제 변화는 현재 합계가 포괄하지 못하므로 별도 엔탈피와 반응 모델 없이는 blocked로 처리한다. 식의 보존법칙 기반: 기존 총론의 Lind et al. (2023) https://doi.org/10.1007/s00170-023-11215-5 ; 전이 근거 Simonds et al. https://doi.org/10.1016/j.apmt.2021.101049 및 Berhe et al. https://doi.org/10.1016/j.jmrt.2021.11.135 .

### 2.3 용접·적층 제조에서 가져올 것은 모드 식별, 숫자 임계값은 아니다

[실측] Simonds et al. (2021), Applied Materials Today 23, 101049는 Ti6Al4V 판재 및 분말에서 실시간 흡수와 용융부 기하를 동시 측정했다. 용융부 공동의 변화가 광흡수 변화와 연결되었고 시간 의존 정규화 엔탈피 모형을 평가하였다. https://doi.org/10.1016/j.apmt.2021.101049 .

[제안] 열확산율 α=k/(ρc_p) [m²/s], 열전도율 k [W/(m·K)], 밀도 ρ [kg/m³], 비열 c_p [J/(kg·K)]로 두고 무차원 입력을 만들 수 있다.

$$
Pe_b=\frac{v d_f}{\alpha},\quad
Fo_h=\frac{\alpha\tau_b}{h^2},\quad
\Pi_E=\frac{\eta_A P/v}{H_v h d_f},\quad
\Pi_h=h/d_f .
$$

Pe_b, Fo_h, Π_E, Π_h 모두 무차원이다. 분모는 각각 열확산율, 두께 제곱, 빔 직경과 판재 두께로 정의한 단위길이 용융 에너지, 빔 직경이다. 이 정의들은 차원 분석에 의한 본 보고서의 특성 좌표이며 Simonds의 정규화 엔탈피를 그대로 복제한 식이 아니다. 보정 입력을 (Π_E, Pe_b, Π_h, Φ, I, gas_id, nozzle_id, material_id)로 구성한다. 실제 관통 경계나 회귀의 공통 무차원 임계값: not found. 미세 박막에서 h와 w가 비슷한 경우에는 용융물 유동의 형상·표면장력 효과를 별도 고려해야 한다. 근거: Suwito et al. (2026) https://doi.org/10.1007/s00170-026-18426-6 .

[조건부] Ma, Zhang, Shu, Luo, Jiang, Wang (2024), Advanced Engineering Informatics 62, 102825의 레이저 용접 연구는 속도별 용입깊이 데이터베이스를 이용한 제어와 OCT 검증을 다뤘다. 용접 깊이 관측 설계는 가져올 수 있지만 OCT의 용접 키홀 측정치를 불완전 절단 깊이에 그대로 사용할 수 있다는 직접 근거는 not found. https://doi.org/10.1016/j.aei.2024.102825 (공개 초록 수준).

### 2.4 가스 사용량: 공압 분야의 시험 계수와 축압 상태

[확립] ISO 6358-1:2013은 압축성 유체를 사용하는 공압 부품의 정상 유량 특성 시험을 명시한다. 2022년 재확인, 2020년 유효 컨덕턴스 개정, 2026년 4월 측정불확도 개정이 있다. 이력현상이나 내부 피드백이 있는 조압기, 측정 중 유체와 에너지를 교환하는 축압기 등은 기본 시험의 적용 대상이 아니다. https://www.iso.org/standard/56612.html ; https://www.iso.org/standard/88078.html .

[확립/정의] 표준의 공개 용어 정의에 따라 정상 유량 계측값으로 컨덕턴스를 계산한다.

$$
C_e=\frac{q_m}{\rho_{\rm ref}p_1}\sqrt{\frac{T_1}{T_{\rm ref}}},
\quad q_m=\rho_{\rm ref} C_e p_1\sqrt{\frac{T_{\rm ref}}{T_1}}.
$$

C_e [m³/(s·Pa)], q_m [kg/s], ρ_ref [kg/m³] 기준상태 기체 밀도, p_1 [Pa abs] 상류 정체압, T_1,T_ref [K]. q_v,ref=q_m/ρ_ref [m³/s]이고 기준상태를 명시한다. C는 초크 영역 C_e; b=p_2/p_1은 초크 경계의 임계 배압비; m은 아음속 지수다. 용어 공개본 https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/gso-iso-6358-1-2016-en.html ; 표준 원본 정보 https://www.iso.org/standard/56612.html . 2026년 개정의 유료 전문 및 세부 시험 조항 not found.

[제안] 데이터가 부족한 동안에는 실제 부품 시험에서 C_e(r) 표를 생성하고 r=p_2/p_1에 대해 보간한다. 단순 후보 특성(압력 의존성·개방 임계압·이력 없음, r∈[0,1])으로

$$
C_e(r)=C\begin{cases}1&r\le b\\
[1-((r-b)/(1-b))^2]^m&b<r\le1.\end{cases}
$$

C,b,m은 독립 유량시험으로 식별하며 0≤b<1, m>0을 사용한다. 이 식은 표준 계수 개념에 맞춘 제한적 축약 제안이지 ISO의 모든 공식과 적용 조건을 대체하는 규격 구현이 아니다. p_2>p_1이면 정방향 식의 적용을 중단한다. 가스종, 노즐, 배관·밸브 구성별 C,b,m의 독립 실측 보편 범위: not found. 관련 표준 공개 용어 https://standards.iteh.ai/catalog/standards/iso/e2e888a5-70ad-4fa4-bbdd-745f971e3ef0/iso-6358-1-2013 .

공압망에서 축압 체적을 포함하는 것이 필요한 경우 [제안/유도]:

$$
M_{k+1}=M_k+\int_{t_k}^{t_{k+1}}(q_{\rm in}-q_{\rm noz}-q_{\rm leak})dt,\qquad
p_k V=M_k R_s T_k .
$$

M [kg] 배관/탱크 내부 가스 질량, V [m³] 등가 체적, R_s [J/(kg·K)] 기체별 상수, q [kg/s] 유입/노즐/누출, p [Pa abs], T [K]. 고정 체적·이상기체 근사이고, 등온이 아니면 에너지 방정식 또는 측정 T(t)를 추가한다. 음의 저장 질량을 0으로 잘라 놓고 가스 장부를 잃지 않도록 보존적 적분 또는 작은 시간 단계를 사용한다. 실측 동특성으로 식별 가능한 최소 모델이며 해당 레이저 장비의 V, 누설, 밸브 응답 계수는 not found. 이 구조를 표준 인증 시험이라고 부르지 않는다. 근거: ISO가 정상 시험과 에너지 교환 부품을 구분하는 범위 https://www.iso.org/standard/56612.html ; 기존 총론의 이상 압축성 유동 참조 NASA https://www.grc.nasa.gov/WWW/k-12/airplane/mchkdrv.html .

$$
M_{\rm bought}=\int_{\rm job}q_{\rm in}dt,\quad M_{\rm noz}=\int_{\rm job}q_{\rm noz}dt,\quad
M_{\rm bought}=M_{\rm noz}+M_{\rm leak}+(M_{\rm end}-M_{\rm start}).
$$

각 M [kg/job]. 동일 경계에서 누출과 저장량 변화가 포함되어야 질량 장부가 닫힌다. 원가 계산은 공급량, 제거 능력 모델은 절단부의 실제 제트 조건을 사용한다. 표준 체적 V_ref=M/ρ_ref [m³]로 환산할 수 있으나 기준상태 없는 NL/min 입력은 거부한다.

### 2.5 배출 축약: 기체 운동량과 표면장력의 경쟁

[제안/차원 분석] 적층 제조의 용융부 제어와 박막 드로스 연구에서 얻는 교훈은, 가스 사용량을 늘려도 배출 성능이 비례한다는 보장이 없다는 점이다. 다음 특성 수를 후보로 둔다.

$$
We_g=\frac{\rho_g u_g^2\ell}{\sigma_m},\quad
Ca_m=\frac{\mu_m u_m}{\sigma_m},\quad
\Delta p_\sigma=\sigma_m(1/R_1+1/R_2).
$$

ρ_g [kg/m³] 절단부의 기체 밀도, u_g [m/s] 현지 가스 속도, ℓ [m] 용융부 특성길이, σ_m [N/m] 용융금속 표면장력, μ_m [Pa·s] 점도, u_m [m/s] 용융부 속도, R_1,R_2 [m] 부호가 정의된 곡률반경, Δp_σ [Pa] Young–Laplace 압력차. We_g와 Ca_m는 무차원이다. 측정 가능한 질량유량을 그대로 u_g로 놓지 않는다. 노즐 출구와 절단부의 유효속도 사이 전달 모델이 필요하다. Suwito et al. §1, §4의 표면장력 논의 https://doi.org/10.1007/s00170-026-18426-6 . 특정 We_g 임계값으로 양품 여부를 판정할 독립 검증: not found. 실제 초기 구현은 no-ejection/unstable/acceptable 상태 분류와 실측 맵으로 제한한다.

## 3. (c) 2021–2026년 공개 연구의 수치, 계수의 적용영역

### 3.1 배터리 박판: 조사강도·플루언스 공정창

Angeloni, Liverani, Ascari, Fortunato (2024), Journal of Materials Processing Technology 324, 118266, https://doi.org/10.1016/j.jmatprotec.2023.118266 ; 공개 대학 저장소 https://hdl.handle.net/11585/961898 .

| 조건 또는 지표 | 논문 보고값 | 측정/해석 조건 | 전이 한계 |
|---|---|---|---|
| 두께 | Al 12 µm, Cu 6 µm | 무코팅 집전체, CW/PW 비교 | mm 판재와 다른 영역 |
| 초점 직경 | CW 65 µm, PW 25 µm | 두 장비 비교 | 펄스 효과와 광학 차이가 혼재 |
| 전체 평균 폭 | CW 90 µm, PW 36 µm | §3.3에서 전체 조건 집계 | 개별 조건 또는 계측 오차 아님 |
| 평균 폭/초점 직경 (본 보고서 계산) | CW 90/65≈1.385, PW 36/25=1.44 | 위 집계 평균에서 유도 | 독립 β의 범위로 보지 않음 |
| CW 시험 최고 속도 | 28 m/s | 스캐너 조건 | 양품 보장 최고속도 아님 |
| Al CW 낮은 조사 조건에서 미절단/부분절단 | I≤5 MW/cm², Φ<100 J/cm² | §3.1.1, Fig. 5 | 이 장비·재료에만 한정 |
| Al CW 고플루언스·저조사 영역 | 재용융 두께/kerf 25–65% | Fig. 4–6에서 정의한 비율 | 드로스 높이와 다름 |

원문 §3.3/Fig. 15는 Al의 폭과 I 상관, Cu의 I와 Φ 효과가 각각 다름을 보고한다. 전체 폭 표준편차에 관한 §3.3의 수치와 §4.4의 서술은 단순 대입으로 일관되게 설명하기 어려워 본 보고서에서는 평균값만 사용한다. 보정 가능한 개별 시편 원시 폭, 기기 교정 불확도: not found. 공개 PDF는 텍스트 열람하였으나 화면 캡처 cache miss로 그림의 개별 좌표를 전사하지 않았다. 위 표 전체의 근거 URL: https://doi.org/10.1016/j.jmatprotec.2023.118266 .

### 3.2 연료전지·정밀 박판의 드로스 형성 상태 (2026)

Suwito, Brueckner, Kaplan (2026), International Journal of Advanced Manufacturing Technology 145, 3839–3854, 2026-06-27, https://doi.org/10.1007/s00170-026-18426-6 .

| 항목 | 공개 원문에서 확인된 값 | 조건 |
|---|---|---|
| 재료·가스 | AISI 316, 100 µm; N₂ 5 bar | CW fiber, 초점 62.5 µm, 초점면 상면, 노즐 직경/간격 각각 1 mm |
| 속도 | 2.7–12 m/min | 공작물 이동 |
| 형성 모드 | A(교대), S(한쪽), I(불규칙) | 하부 고속영상 4,000 fps, 250 µs 노출 |
| A의 방울 형성시간 | 17.8 ms, SD 3.18 ms, 범위 10–29 ms | 해당 원문 §3.2 |
| S의 방울 형성시간 | 3.37 ms, SD 212 µs, 범위 2–7 ms | 해당 원문 §3.2 |
| 드로스 직경 | 주로 220–420 µm, 최빈 약 260 µm | Fig. 8, 높이가 아님 |
| 폭 위치별 SD | 안정 약 9 µm, 불안정 약 72 µm | 10개 위치 광학영상, ImageJ; 계측불확도 아님 |

논문은 이 설정에서 20 bar까지 압력을 높이거나 노즐 간격을 줄여도 용융물 배출이 해결되지 않았다고 기술한다. 관통 실패가 나타나는 출력 하한 구간으로 50–90 W를 보고하지만 속도·초점 등을 고려한 해당 조건의 범위이지 새 설비의 운영 한계가 아니다. Fig. 7의 모드 지도, Fig. 8의 방울 직경 및 Fig. 9의 kerf, Table 3의 run-length가 검증 후보이고 원시 데이터는 저자 요청 방식이다. 직접 다운로드 가능한 시편별 폭·드로스 직경 정합 수치 원표: not found. 출처: §2–4 https://doi.org/10.1007/s00170-026-18426-6 .

[제안] 모드 상태 z_k∈{A,S,I,unseparated,unknown}와 드로스의 좌우 표식을 저장한다. 이전 상태를 조건으로 전이확률 T_ab(x)=Pr(z_next=b|z_now=a,x)를 맞추는 작은 마르코프 모형을 후보로 둘 수 있으나, 연속 체류시간 분포가 중요하면 준마르코프 또는 경험적 구간 모형이 더 적절한 후보이다. n_ab/n_a로 추정하는 경우 n_a는 관측된 a에서 나온 전이 수, n_ab는 그중 b로 간 수; 분모 0이면 미정. 논문의 특정 run length를 다른 소재의 전이행렬로 복제하지 않는다. T_ab의 독립 반복시험으로 얻은 범위: not found. 제품측과 스크랩측 중 어디에 부착했는지도 별도 기록한다. 모드 분리의 실측 근거는 위 논문이며 마르코프 적합은 본 보고서 제안이다.

### 3.3 적층 제조의 시간별 흡수 데이터가 의미하는 계수 한계

[실측] Simonds, Tanner, Artusio-Glimpse, Parab, Zhao, Sun, Williams (2024), Integrating Materials and Manufacturing Innovation 13, 175–184, https://doi.org/10.1007/s40192-023-00336-0 . A-AMB에서는 고정점 조사에서 흡수율 35%, 주사 조사에서 25%를 해당 실험의 키홀 정의에 사용했다. 이 수치는 재료 고유 absorptivity의 범위가 아니라 관측된 전이점을 정의하는 기준이다. 모든 모델이 고정점의 흡수 변동을 과소추정했고, 주사에서 관측된 주기 진동도 어느 모델도 재현하지 못했다. 주사 용융 깊이/폭은 대부분 과대예측이었다. 출처: Results, Figs. 3–9 및 Discussion.

따라서 η_A(mode, material, surface, angle) 또는 관측 가능한 국소 열상태에 따른 계수를 등록하되, 초기에는 계수가 없는 모드로 넘어가면 UNKNOWN을 내고 탐색을 차단한다. 일반 모델에서 25%, 35%를 절단 관통 경계로 사용하지 않는다. 재료 표면과 절단 전면의 각도·반사·투과가 다른 절단에 대해 동일 계수의 직접 실측 범위: not found.

### 3.4 공정창 등록 스키마

[제안] profile.support = {material/lot, layer_structure, h_range, laser_mode, wavelength, measured_caustic, power_range, speed_range, focus_range, gas_id, nozzle_id, standoff_range, pressure_reference, surface_state, boundary_support, thermal_mode, evidence_id}를 버전 관리한다. 단순한 각 변수의 min/max 사각형은 모든 조합이 검증된 영역과 같지 않다. 관측 조합의 국소 영역과 별도로 실패/미관측 영역을 저장한다. 동일 재질의 온도·조성 변화나 산소/질소/공기 전환도 새로운 프로파일로 둔다. 근거: Angeloni 2024 공정창 https://doi.org/10.1016/j.jmatprotec.2023.118266 ; Menold 2024의 탐색범위/실패비용 https://doi.org/10.37188/lam.2024.032 ; NIST 2024의 재료 전이 검증 https://doi.org/10.1007/s40192-023-00336-0 .

## 4. (d) 새 공개 절단폭–드로스 실측 자료: 속도별 정합 데이터와 계측 불확도

### 4.1 AISI 304 산소 보조·주파수 변경 실험 (기존 Vora 표와 별개)

Cebeci, Özlü, Demir (2022), Niğde Ömer Halisdemir University Journal of Engineering Sciences 11(2), 410–415, https://doi.org/10.28948/ngmuh.764983 ; 원문 PDF https://dergipark.org.tr/en/download/article-file/1189834 .

실험 조건: Table 2–3에 800 W 최대 장비 출력, 1064 nm, 산소 O₂, 2 mm 노즐, 20/24/28/32 mm/s, 3500/4000/4500/5000 Hz, 0.8/1 bar가 기재되어 있다. 100% 출력 설정을 실측 입사 800 W 또는 CW 평균출력으로 등치할 수 없고, 실제 펄스 파형·판재 두께 수치·빔 초점 실측·압력 기준·유량은 not found. 따라서 이 데이터는 산소 보조 경험적 응답 검증에 한하며, 기존 질소 열수지의 물리계수 추정용이 아니다.

본문에서 숫자가 직접 적힌 조합만 정합했다. 폭은 §3.2 Figs. 7–8, 드로스 높이는 §3.3 Figs. 9–10과 결론에서 가져왔다. 아래 표는 원래 모든 실험의 원시 표가 아니라 공개 본문에서 추출한 부분 데이터이다.

| 가스압(보고값) [bar] | v [mm/s] | f [Hz] | kerf [mm] | 드로스 높이 [mm] | 위치 |
|---:|---:|---:|---:|---:|---|
| 0.8 | 20 | 3500 | 2.33 | 1.75 | pp. 413–414, Figs. 7,9 |
| 0.8 | 20 | 4000 | 2.35 | not found | p. 413, Fig. 7 |
| 0.8 | 20 | 4500 | 2.43 | not found | p. 413, Fig. 7 |
| 0.8 | 20 | 5000 | 2.66 | 1.39 | pp. 413–414, Figs. 7,9 |
| 0.8 | 32 | 3500 | 1.17 | not found | p. 413, Fig. 7 |
| 0.8 | 32 | 4000 | 1.47 | not found | p. 413, Fig. 7 |
| 0.8 | 32 | 4500 | 1.49 | not found | p. 413, Fig. 7 |
| 0.8 | 32 | 5000 | 1.69 | 0.28 | pp. 413–415, Figs. 7,9 |
| 1.0 | 20 | 3500 | 2.43 | 1.28 | pp. 413–414, Figs. 8,10 |
| 1.0 | 20 | 5000 | 2.81 | not found | p. 415, 결론 |
| 1.0 | 32 | 3500 | 1.33 | not found | pp. 413,415 |
| 1.0 | 32 | 5000 | 1.88 | 0.21 | pp. 413–415, Figs. 8,10 |

출처(모든 행): https://dergipark.org.tr/en/download/article-file/1189834 . 24·28 mm/s의 모든 정확한 수치와 실험별 개별 반복값 not found. PDF 화면 캡처는 cache miss로 실패하여 도표의 좌표를 임의 판독하지 않았다. 원문에 일부 변화율과 절대값 사이 혼동 가능성이 있어 비율로 누락값을 복원하지 않았다.

[실측/관행] 저자는 폭과 드로스에 Insize ISM-PM200SA 디지털 현미경(영상 1600×1200)을 사용하고, 절단 시작 5 mm 위치 및 이후 30 mm 간격으로 네 지점에서 측정했다고 기술한다. 별도의 표면 조도계 교정은 본문에 나오지만 현미경 µm/pixel, 광학 배율별 교정, 작업자 반복성, 폭·드로스 확장불확도: not found. Table 2의 XY 위치 정확도 ±0.03 mm를 절단폭 측정불확도로 대체해서는 안 된다. 출처: p. 412 §2 https://dergipark.org.tr/en/download/article-file/1189834 .

이 자료의 핵심은 다른 가스·운전 모드에서 폭과 드로스가 동시에 변한다는 국소 데이터이다. 폭이 작아질수록 드로스가 언제나 작아진다는 전역 결론은 내려서는 안 된다.

### 4.2 산업별 공개 자료 카탈로그: 사용할 수 있는 것과 없는 것

| ID, 출처 | 공개 원자료/위치 | 검증 가능 출력 | 결손 또는 제한 |
|---|---|---|---|
| D1 Cebeci et al. 2022 https://doi.org/10.28948/ngmuh.764983 | PDF Figs.7–10, pp.413–415 및 위 정합 숫자 | 속도/주파수/압력별 폭·드로스 높이 | 개별 원시점, 불확도, 가스 실유량 not found |
| D2 Angeloni et al. 2024 https://doi.org/10.1016/j.jmatprotec.2023.118266 | Table 2–3 입력; Figs. 4–11 절단 형태 및 조건; Table 4, Fig.12 집계폭 | 집전체 조사창·결함 분류·폭 집계 | 개별 속도별 정합 폭/드로스 높이 원표·계측 불확도 not found; 3–5 측정 지점 평균 |
| D3 Suwito et al. 2026 https://doi.org/10.1007/s00170-026-18426-6 | Table 2–3, Figs.6–9; 하부 고속영상 | 모드, run length, 직경 및 폭 | 원시 데이터 저자 요청, 교정 불확도 not found |
| D4 Menold et al. 2024 https://doi.org/10.37188/lam.2024.032 | Fig.5–6 최적화 이력, Eq.11, Methods | 실패·burr·속도·R_z 및 목적함수 | 폭·가스 실유량 미보고/이번 접근 not found |
| D5 NIST A-AMB 2022 https://doi.org/10.18434/mds2-2525 | 원본/처리 X선 영상, 시간별 광흡수·동기 정보, https://www.nist.gov/ambench/amb2022-01-benchmark-challenge-problems | 흡수·용융폭/깊이, 열모델 검증 | 레이저 절단이 아님, 드로스/가스사용량 정답지 아님 |

추가 직접 자료: Pacher, Strada, Tanelli, Previtali, Savaresi (2021), IFAC-PapersOnLine 54(1), 1230–1235, 속도 피드백과 드로스 추정 https://doi.org/10.1016/j.ifacol.2021.08.146 . 이번에는 출판사 403으로 공개 초록을 확인했다. 원시 시계열/절단폭·유량의 정합 숫자는 not found. 같은 시편에 대해 속도, 실제 광출력, 실유량, 절단폭, 드로스와 그 계측불확도를 모두 함께 공개한 완전 데이터세트: not found.

## 5. 2021–2026년 제어·통계·운영연구의 전이

### 5.1 상위 감독과 하위 연속 품질 제어

2024년 Guerra, Caprio, Pacher, Gandolfi, Previtali, Savaresi, Tanelli, Procedia CIRP 124, 776–780의 연구는 6 mm Al5754의 절단 지지 격자를 동축 NIR 영상으로 식별했다. 격자 접촉 부근에서 용융물 유출과 공정 영상이 달라지는 문제를 다뤘다. https://doi.org/10.1016/j.procir.2024.08.223 (공개 원문 색인/초록).

Guerra, Caprio, Pacher, Tanelli, Savaresi, Previtali (2026), Optics & Laser Technology 200, 114980, 2026년 8월 권호, 이중루프 제어. 저자는 NIR 영상 기반 드로스 추정 R²>0.90, 공정 이상 분류 정확도>0.90, 실시간 속도 제어 생산성 증가 18–20%를 보고했다. 실험 분모·장비별 외부 검증·가스 감소량의 완전 수치: not found. 출판사 페이지와 대학 저장소 초록 확인, 원문 직접 열람은 403. https://doi.org/10.1016/j.optlastec.2026.114980 ; https://hdl.handle.net/11311/1312685 .

[제안] 시뮬레이터는 두 종류 모델의 입력과 목적을 엄격히 분리한다.

$$
\hat y_{\rm prior}(t)=f_\theta(u_{\le t},s_0),\qquad
\hat y_{\rm online}(t)=g_\phi(u_{\le t},s_0,\mathrm{image}_{\le t}).
$$

u는 시간별 제어입력, s_0는 초기 상태, y는 폭/드로스/관통 결과. f는 what-if 예측, g는 계측 후 상태 추정이다. 실제 센서 영상이 없는 가상 시뮬레이션에 실제 미래 영상의 특징을 넣지 않는다. 관측모델에서 출력을 추정하기 위해 사용하는 가상 센서는 물리 상태와 별도의 측정 잡음 모형으로 생성하고, 실제 관측 정확도와 별도 검증한다.

하위 루프에서는 드로스 또는 폭 편차에 따라 제한된 속도/출력 조정을 검토한다. 상위 루프는 미관통, 불안정, 지지 격자/간섭을 분류하여 저수준 모델의 적용을 중단하고 검사/보류 상태를 발행한다. 조정 방향과 제어이득은 재질별 실험으로 결정하며 보편 이득 not found. 근거: Pacher et al. 2021 https://doi.org/10.1016/j.ifacol.2021.08.146 ; Guerra et al. 2024 https://doi.org/10.1016/j.procir.2024.08.223 ; Guerra et al. 2026 https://doi.org/10.1016/j.optlastec.2026.114980 .

### 5.2 용접·연마·절단을 아우르는 베이지안 실험설계

Menold, Onuseit, Buser, Haas, Bär, Michalowski (2024), Light: Advanced Manufacturing 5, 355–365, https://doi.org/10.37188/lam.2024.032 ; 공개 HTML https://www.light-am.com/article/doi/10.37188/lam.2024.032 .

[실측/조건부] 논문의 절단 실험은 5 mm 스테인리스 1.4301, CW 1030 nm, 초점 직경 약 150 µm, 질소, 노즐 3 mm에서 P 3–8 kW, 압력 3–18 bar, 속도 0.5–8 m/min, 초점 위치 −16~10 mm, 간격 0.5–5 mm를 탐색했다. 전체 범위가 양품을 보증하지는 않는다. 저자 Eq.11의 비용은 실패 시 5000, 성공 시 h_b,v,R_z의 가중합이며 31번째 시험에서 h_b=0.04 mm, v=1351 mm/min, R_z=0.37 mm의 최소 비용을 얻었다. 전체는 103회에서 종료. 이 조건의 유량은 not found. 저자도 속도 가중이 약하여 상대적으로 낮은 속도를 얻었다고 설명한다. 출처: Results §Laser cutting, Fig.5–6, Methods.

[제안] f_\theta(x) = f_phys(x;\theta) + δ(x) 형태의 물리+잔차 모델을 만든다. θ는 독립 계측 가능한 계수, δ는 국소 회귀 또는 GP 잔차이다. δ가 에너지 부족을 무조건 보정하거나 관통 실패를 양품으로 뒤집지 못하게 한다. GP의 예:

$$
\delta(x)\sim GP(0,K),\quad
K_{ij}=k(x_i,x_j),\quad
\mu_*(x)=k_*^\top(K+\Sigma)^{-1}r,\quad
s_*^2(x)=k(x,x)-k_*^\top(K+\Sigma)^{-1}k_* .
$$

r_i=y_i−f_phys(x_i) [µm 또는 kg 등 목표별 단위], K 및 Σ [목표 단위 제곱], Σ는 관측 잡음 공분산, k_*는 신규 점과 훈련점의 공분산 벡터, μ_*와 s_*는 목표 단위. 커널 가정과 잡음이 타당할 때의 잔차 예측이며, 사후 분산은 자동으로 독립 실험의 신뢰한계가 되지 않는다. 훈련점이 다른 소재이면 동일 커널에 강제로 섞지 않는다. 실패 분류기와 성공 조건부 폭 회귀를 분리한다. GP 방법 및 BO의 실제 활용 근거: Menold et al. https://doi.org/10.37188/lam.2024.032 ; Rasmussen & Williams (2006), Gaussian Processes for Machine Learning, MIT Press, https://gaussianprocess.org/gpml/ .

탐색 문제를 다음처럼 구성한다(본 보고서 제안).

$$
\min_{x\in\mathcal X_{\rm allowed}}
\big(C_{\rm job}(x),\;T_{\rm job}(x)\big)
$$

$$
\Pr(\mathrm{through}|x)\ge 1-\epsilon,\quad
\Pr(D>D_{\lim}|x)\le \epsilon_D,\quad
\Pr(|w-w_{\rm target}|>B_w|x)\le\epsilon_w .
$$

x는 허용된 설정 조합, C_job [원/job], T_job [s/job], D_lim,w_target,B_w [µm], ε들은 합의된 허용 불량 위험(무차원)이다. 사전 추정 모델의 확률이 교정되지 않았으면 이 확률 제약을 만족한다고 판정하지 않는다. 데이터 확보는 허용 영역 내부의 불확실성·목표 개선을 함께 고려하고 실제 장비에서는 독립된 승인 운전 조건으로 제한한다. 비용의 한 숫자에 실패를 숨기기보다 제약을 먼저 적용한다. Menold 연구의 비용함수는 실례일 뿐 이 제약식의 검증 결과가 아니다.

[조건부] 적층 제조에서는 Song, Song, Jung, Lee, Choi, Lee (2024), Journal of Manufacturing Processes 127, 107–114가 저비용 밀도 측정과 고비용 현미경 데이터를 결합하는 다중 충실도 GP를 제안했다. https://doi.org/10.1016/j.jmapro.2024.07.085 (공개 초록). 본 공정은 CFD 결과(저충실도)와 실제 절단폭·드로스(고충실도)의 차이를 모델링하는 데 응용할 수 있다. CFD가 실측을 대체할 수 있다는 근거, 가스 보조 절단의 공통 다중 충실도 계수 범위는 not found.

### 5.3 생산·원가 모델의 분모

[제안] 기존 공정 장부를 제품별 경제 목적과 연결한다.

$$
C_{\rm job}=c_e E_{\rm grid}+c_g M_{\rm bought}+c_t T_{\rm busy}+C_{\rm inspect}+C_{\rm rework}+C_{\rm scrap}.
$$

c_e [원/kWh], E_grid [kWh/job] 설비 유입 전기에너지; c_g [원/kg], M_bought [kg/job] 위 공급 경계 사용량; c_t [원/s], T_busy [s/job]; 기타 비용 [원/job]. 광학 P를 전원 전력으로 사용하지 않는다. 압축기 전기비를 c_g에 이미 포함했다면 E_grid에서 중복하지 않도록 경계를 명시한다. 공급 가스 재고 변화가 있는 경우 구매량과 현재 사용량도 분리한다.

$$
C_{\rm good}=\frac{\sum_{i=1}^{n}C_i}{N_{\rm good}},\quad
G_L=\frac{\sum_i M_{{\rm bought},i}}{\sum_i L_{{\rm accepted},i}},\quad
Y=\frac{N_{\rm good}}{n}.
$$

C_good [원/양품], G_L [kg/m 양품으로 승인된 절단 길이], Y [-], n은 착수한 시편 수, N_good은 품질 승인 시편 수이다. 실패 시편의 자원도 분자에 포함한다. 분모가 0이면 비율 미정·자원 소비량 별도 출력. Menold의 가중 목적이 속도와 품질 간 균형을 변경했다는 관찰을 비용 설계의 근거로 사용한다. https://doi.org/10.37188/lam.2024.032 . 구체 원가 단가·실제 구매 에너지·작업품당 가스량 자료는 not found. 여기서 경제식은 본 프로젝트 회계 제안이다.

## 6. (e) held-out 검증 설계 — 과거의 실제 블라인드 시험을 본받되 결과는 꾸미지 않는다

### 6.1 적층 제조의 실제 블라인드 benchmark

NIST A-AMB2022-01: 보정용 Ti6Al4V 데이터 2022-01-21 공개, 결과 제출 기한 2022-04-22, 비교용 결과 2022-04-25 공개. 2024년 결과 논문은 8개 연구그룹의 56개 문제별 제출을 보고했다. 출처: https://www.nist.gov/ambench/amb2022-01-benchmark-challenge-problems ; Simonds et al. https://doi.org/10.1007/s40192-023-00336-0 .

| 당시 비공개 시험의 입력 | 실제 보고 조건 |
|---|---|
| 재료 | Al 5182, SRM 1241c, X선 투과방향 두께 1 mm |
| 레이저 | 473 W, 1.980 ms, 주사 700 mm/s |
| 빔 | 122.5 µm 직경, 초점에서 2.8 mm 아래, 법선 대비 7° |
| 관측량 | 시간별 흡수출력 [W], 흡수율 [%], 용융부 최대폭·깊이 [µm] |
| 원자료 위치 | §3.2, Al_Scan_TDA.csv 템플릿 및 공개 후 결과; https://doi.org/10.18434/mds2-2525 |

2024년 논문의 주사 실험에서 동일 조건 3회 평균의 최대 용융 깊이는 88.8±0.4 µm, 폭은 326±16 µm(SD)였다. 데이터의 반복성 수치이지 전체 기기 불확도가 아니다. https://doi.org/10.1007/s40192-023-00336-0 . **이 값들은 열모듈 벤치마크이지 절단폭 정답이 아니다.** 본 보고서에서는 원시 CSV 전체를 내려받아 실제 예측과 비교하지 않았고, 이미 공개된 값이므로 새 블라인드 시험이라고 부르지 않는다.

### 6.2 공개된 숫자로 한 사후 전이 스트레스 시험

[제안/계산] D1의 압력별 효과를 상수로 가정하는 단순 가법 보정 모델이 얼마나 위험한지 확인한다. 0.8 bar, 20 mm/s, 3500 Hz와 1.0 bar의 같은 속도/주파수 조합을 사용해 압력 차이에 의한 폭 증가를 +0.10 mm, 드로스 변화 −0.47 mm로 계산한다. 이 값을 0.8 bar, 32 mm/s, 5000 Hz의 실측 1.69 mm와 0.28 mm에 더한 후, 마지막 1.0 bar 조합과 비교한다.

| 응답 | 단순 예측 | 공개 비교값 | 예측−실측 |
|---|---:|---:|---:|
| kerf | 1.79 mm | 1.88 mm | −0.09 mm = −90 µm |
| 드로스 | −0.19 mm(물리 불가능) | 0.21 mm | −0.40 mm = −400 µm |
| 드로스를 0으로 제한해도 | 0 mm | 0.21 mm | −0.21 mm = −210 µm |

모든 실측은 Cebeci et al. pp.413–415 https://dergipark.org.tr/en/download/article-file/1189834 . 산술은 본 보고서의 계산이다. 음수는 모델 구조가 영역 변화에서 실패했음을 보이는 신호이며 측정값 자체를 부정하는 것이 아니다. 이 시험은 공개 데이터를 이미 열람한 상태의 사후 교차계산, 상호작용/상태 분리 필요성의 사례이며 사전에 봉인한 독립 검증은 아니다. 허용오차와 계측 불확도 not found이므로 승인 판정 NOT_EVALUATED. 수치 오차를 단일 보편 압력계수로 다시 맞추지 않는다.

### 6.3 M116 신규 봉인 검증 — 실제 미공개 시편 계획

[제안] 두께·재질을 한정한 정상 절단 프로파일의 새로운 미공개 시편을 검증한다. Menold의 5 mm 스테인리스/N₂ 실험은 시험 가능 입력 조합의 참고자료이고, 임의 새 장비의 안전·품질 운전을 보장하지 않는다. https://doi.org/10.37188/lam.2024.032 . 실제 설비 담당자가 안전한 입력과 노즐/광학 조건을 승인한 뒤 해당 입력을 고정한다. 시험의 정확한 현장 설정 및 사양: not found.

**V-M116-ADJ-01 (폭/드로스/관통+가스; 미수행)**

| 구간 | 입력 이력 설계 | 예측·실측 |
|---|---|---|
| preflow | t<0, 실제 밸브 개방시점, p1(t), p2(t), T(t), q_in(t), 초기 탱크 p | 공급량 [kg], 배관 압력 [Pa] |
| pierce | 승인된 P(t), 위치와 가스 시계열; 기존 정상 모델 영역 밖 | 시간 [s], 가스 [kg], 관통 시작 사건(별도 계측) |
| 정상 A | 실제 장비에서 승인된 P0,z0,p0, 동일 lot; 직선 길이 60 mm, v_A | w_top/w_bottom [µm], D_height [µm], 성공 여부 |
| 정상 B | 동일 조건, 새 시편 60 mm, v_B≠v_A | 같은 출력 |
| 정상 C | 동일 조건, 새 시편 60 mm, v_C; 이 속도와 lot의 출력 전부 보류 | 같은 출력, 누적 가스 [kg/job] |
| 천이 D | 별도의 미공개 시편 60 mm, 승인된 속도 A→B→A 및 실제 램프·정지 기록 | 위치별 폭·드로스, 결함 구간 시작/끝 [mm], 가스 [kg] |
| postflow 및 검사 | laser off 이후 실제 가스 off, 저장량 및 누설, 검사 결과 | M_bought, M_noz, ΔM [kg], separated |

60 mm는 Menold의 실험 길이를 참고한 본 검증 설계 선택이며 실제 검증은 미수행이다. 정상 시험은 시작부 20 mm 제외 등 평가 구간을 사전 지정한다(근거: Menold Methods의 60 mm 절단/후반 40 mm 계측, https://www.light-am.com/article/doi/10.37188/lam.2024.032). 천이 D는 의도적으로 정상 공정창 검증과 별도 점수를 매긴다. v_A, v_B, v_C의 실제 수치와 p0의 absolute 변환, P0, z0 및 실측 광학/가스 로그가 없으므로 실제 예측값 not found. 수치 입력의 예시는 시뮬레이션에서만 사용할 수 있다: v_A=1, v_B=2, v_C=1.5 m/min이면 정상 60 mm 시간은 각각 3.6,1.8,2.4 s(길이/속도 계산). 이것은 문헌 결과가 아니며 실제 공정 운전 지시가 아니다.

실험자는 명령/실측 속도·레이저 출력·가스 로그 및 초기 상태를 먼저 공개하고, 실측 kerf/dross/through 결과는 모델 작성자에게 제출 기한까지 비공개로 보관한다. 가스 검증에서는 실측 q_in(t)가 타깃이면 예측 입력으로 동일 q_in을 쓰지 않는다. 별도 pressure history 및 독립 보정 C_e를 입력하여 공급 질량을 예측하고 유량계 기록과 비교한다. 반대로 실측 유량 적분 모듈의 수치검증에서는 q_in을 입력으로 사용할 수 있지만 그 결과를 가스 모델의 예측 검증으로 주장하지 않는다.

보류 단위는 개별 프레임이 아닌 시편 전체/소재 lot/장비/속도 조합이다. 동일 시편의 단면 여러 점은 독립 시편 수 n에 더하지 않는다. 예측 파일에는 code/profile/data hash, units, clock_id, supported mode, unknown 이유를 저장한다. 시험 전 모델이 지원하지 않는 D 구간은 미지원으로 선언해야 하며 양품으로 집계하지 않는다. 근거: NIST의 실측 공개 시점 분리 및 제출 템플릿 https://www.nist.gov/ambench/amb2022-01-benchmark-challenge-problems .

### 6.4 검증 지표 및 합격 기준 사전 결정

[제안/정의] 시편 i별 연속 응답 오차 e_i=ŷ_i−y_i. 폭/드로스는 µm, 가스 질량 kg/job, 순간 유량 kg/s, 관통 경계 위치 mm.

$$
RMSE=\sqrt{\frac{1}{n}\sum_i e_i^2},\qquad
MAE=\frac{1}{n}\sum_i|e_i|,\qquad
Bias=\frac{1}{n}\sum_i e_i .
$$

n은 해당 응답의 유효 독립 시편 수이며 사전 계획된 전수 대비 결측·미지원 수도 보고한다. 실패 구간의 w_bottom은 0으로 대체하지 않고 해당 지표 미정으로 두되 관통 실패는 전체 시편 분모에서 제외하지 않는다. 가스 적분에는 미관통·재시도·pre/postflow를 포함한다.

$$
\mathrm{FPR}_{\rm unsafe}=
\frac{\#\{\mathrm{predicted\ through,\ observed\ not\ through}\}}
{\#\{\mathrm{observed\ not\ through}\}},
\quad
\mathrm{coverage}=\frac{\#\{\mathrm{valid\ predictions}\}}{N_{\rm planned}}.
$$

분모 0이면 null. unknown이 많은 모델이 적은 위험률을 얻는 것을 막기 위해 coverage와 검증 위험률의 신뢰구간을 함께 보고한다. 예컨대 불량 분류에 대해 독립 실제 실패 n_f개에서 false-pass 0건이어도 정확한 단측 이항 상한은 1−α^(1/n_f)로 0이 아니다(독립·동일 위험 가정). α는 허용할 제1종 위험의 크기이며 신뢰수준 1−α. 이는 P(0 successes)=(1−p)^n_f에서 유도한 통계식이지 공정의 실측 불량률이 아니다.

계측 불확도와 제품 사양을 분리한다. 예측과 실측의 오차 표준불확도 u_e²=u_pred²+u_meas²−2cov(pred,meas). 단위는 각 응답 단위의 제곱이다. 동일 교정기 등을 공유하면 공분산을 무시하지 않는다. 확장불확도 U=k_u u_e, k_u는 사전 정의. 기존 총론과 호환되는 판정 예:

$$
|e_i|+U_i\le T_i \ \Longrightarrow \mathrm{pass},\qquad
|e_i|-U_i>T_i \ \Longrightarrow \mathrm{fail}.
$$

나머지는 indeterminate. T_i는 모델 사용 목적의 허용 오차이다. 권고: 도면 폭/드로스 허용편차로부터 모델에 배정된 오차 예산, 가스 구매비 허용오차와 c_g로부터 kg 허용치, 시간/수율 의사결정 위험으로부터 관통 false-pass 허용 수준을 시험 전에 정한다. 예: T_g=B_cost/c_g (c_g>0), B_cost [원/job], T_g [kg/job]. 실제 T_w,T_D,T_g, 계측 U, 위험 기준은 not found. 보고서 작성 후 숫자를 맞추기 위해 정하지 않는다. 근거: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; JCGM 106:2012 https://doi.org/10.59161/JCGM106-2012 ; ISO 6358-1:2013/Amd 2:2026 https://www.iso.org/standard/88078.html . NIST의 순위용 오차 지표는 제품별 합격 허용치를 대신하지 못한다.

## 7. 이산시간 구현 계약과 전이 수준

### 7.1 시간 해상도를 공장 이벤트와 물리 이벤트로 분리

[제안] 작업품 단계는 discrete-event로 진행하되 레이저 하위 과정은 경로 이벤트에 따라 국소 적분한다. 공장 단계의 시간 스텝이 물리 현상을 해상할 정도로 작다고 가정하지 않는다. Suwito의 박판 방울 형성시간 ms 수준 및 NIST의 µs급 열/흡수 계측은 그런 해상도 차이를 보여준다. https://doi.org/10.1007/s00170-026-18426-6 ; https://www.nist.gov/ambench/amb2022-01-benchmark-challenge-problems .

제안된 상태전이:

    waiting -> gas_preflow -> pierce -> cut_steady / cut_transient
            -> gas_postflow -> inspect -> complete / rework / fail
                         \-> anomaly -> hold / inspect

각 하위 경로에서 ΔE_grid, ΔE_abs, ΔM_supply, ΔM_noz, Δx_ok, Δx_fail, Δx_unknown, geometry_patch, dross_left/right를 기록한다. 제어입력 변화·절단 시작/끝·곡률 변화·가스 개폐 이벤트 경계에 스텝을 맞춘다. 고정 작은 스텝이 필요하면 Δt를 반으로 줄였을 때 예측 폭·가스·관통길이의 변화가 사전에 정한 수치오차 예산보다 작도록 검사한다. 이 수렴시험은 실험 정확도 검증과 별개다.

저장 복구에는 gas inventory, valve state, path coordinate, thermal state, previous mode, RNG state, profile_hash, accepted geometry 등도 포함한다. 동일한 이벤트 이력으로 이어 실행한 결과가 처음부터 실행한 결과와 일치하는지 확인한다. 새로운 영역에서 물리 solver를 억지로 실행하지 않고 unsupported_reason과 함께 unknown을 반환한다. 원문의 ms/µs 숫자는 공통 엔진의 기본 Δt 권고값이 아니다. 상세 천이 상수: not found.

### 7.2 채택 등급

| 항목 | 1차 채택 | 독립 공정 검증 상태 |
|---|---|---|
| 광학·열수지, 입력 시간 적분, 가스 질량 보존 | 구현 | 식 수준 확립, 실제 프로파일 검증 필요 |
| 두 축 I/Φ 및 Pe_b, Fo_h, Π_h 특징값 | 구현 | 특징 정의/공정창; 보편 폭 회귀 미검증 |
| C_e 정상 가스 보간·압력 저장 모델 | 후보 채택 | 실제 헤드/노즐 유량 및 천이 계수 not found |
| 배터리 집전체·다층 전극 상태 | 별도 프로파일로 설계 | 공개 논문 조건부, 현장 독립 검증 pending |
| 좌우 드로스/모드 run-length | 박판 전용 후보 | 독립 전이계수 not found |
| 영상 기반 품질감시 및 제어 | 선택적 관측모듈 | 출판 사례, 우리 장비 재현 not evaluated |
| BO 및 GP 잔차 | 승인 영역 후보 선정 | 탐색 도구로만 채택, 정확도 보증 아님 |
| 양품당 비용과 가스 회계 | 구현 | 실제 원가/유량 확보 및 사업 의사결정 검증 필요 |
| D1 공개 교차계산 및 NIST 열 benchmark | 회귀 테스트 후보 | 사후 계산만, 공식 held-out 승인 없음 |

## 8. 자료 접근 한계 및 연구 공백

본 조사에서 GitHub 총론을 실제로 열람하였다. NIST benchmark 설명, 2024년 결과 논문, 2024년 배터리 집전체 논문의 PDF 추출 텍스트, 2022년 AISI 304 논문의 PDF 추출 텍스트, 2026년 박판 드로스 원문 HTML, Menold 2024년 원문 HTML, ISO 공개 범위를 열람하였다. PDF 화면 캡처는 두 논문에서 시도했으나 cache miss로 실패하여 그림에서 새 수치를 읽어 전사하지 않았다. 일부 출판사/대학 저장소의 직접 열람은 403/429였으며 해당 자료는 초록/공개 색인까지만 활용했다. NIST 원시 데이터 패키지의 실제 다운로드·분석 및 현장 시험은 수행하지 않았다.

이번 시각에서 not found인 핵심: 동일 시편에서 광학 출력·초점·실가스 유량·속도 이력·절단폭·드로스 높이·관통 상태·각 계측 불확도가 모두 연결된 공개 원시 데이터; 모든 산업에 전이 가능한 η_A,C_e,b,m 및 드로스 모드 계수; OCT 용접 깊이→절단 미관통 깊이의 독립 전이; 실제 프로젝트 허용오차와 검사 장비의 교정 기록; 2026년 제어 사례의 외부 기관 재현 및 동일 시편 자원 측정; 2026 ISO 개정 전문. 따라서 정확도 승인보다 측정 스키마와 실패·검증 계약의 도입을 먼저 권고한다.

## 9. 주요 신규 출처 — 서지, 원문과 데이터 접근 수준

| 저자/기관, 연도, 학술지 | 제목/내용 | URL |
|---|---|---|
| Simonds, Tanner, Artusio-Glimpse, Williams, Parab, Zhao, Sun, 2021, Applied Materials Today 23, 101049 | 동시 흡수/용융부 형상, 출판사 초록 및 NIST 기관 초록 | https://doi.org/10.1016/j.apmt.2021.101049 ; https://www.nist.gov/publications/causal-relationship-between-melt-pool-geometry-and-energy-absorption-measured-real-time |
| Pacher, Strada, Tanelli, Previtali, Savaresi, 2021, IFAC-PapersOnLine 54(1), 1230–1235 | Real-time velocity regulation for productivity optimization in laser cutting, 초록 | https://doi.org/10.1016/j.ifacol.2021.08.146 |
| Berhe, Oh, Park, Lee, 2022, J Mater Res Technol 16, 322–334 | Laser cutting of silicon anode for lithium-ion batteries, 공개 초록 및 색인 | https://doi.org/10.1016/j.jmrt.2021.11.135 |
| Cebeci, Özlü, Demir, 2022, NOHU J Eng Sci 11(2), 410–415 | 폭·드로스 높이·조도, 공개 원문 | https://doi.org/10.28948/ngmuh.764983 ; https://dergipark.org.tr/en/download/article-file/1189834 |
| NIST, 2022, A-AMB2022-01 | 공개 검증 계약·원시 데이터 목록 | https://www.nist.gov/ambench/amb2022-01-benchmark-challenge-problems ; https://doi.org/10.18434/mds2-2525 |
| Simonds, Tanner, Artusio-Glimpse, Parab, Zhao, Sun, Williams, 2024, Integr Mater Manuf Innov 13, 175–184 | 실제 블라인드 결과, 공개 원문 | https://doi.org/10.1007/s40192-023-00336-0 |
| Angeloni, Liverani, Ascari, Fortunato, 2024, J Mater Process Technol 324, 118266 | 집전체 고속 절단의 공정창, 공개 PDF 텍스트 | https://doi.org/10.1016/j.jmatprotec.2023.118266 ; https://hdl.handle.net/11585/961898 |
| Menold, Onuseit, Buser, Haas, Bär, Michalowski, 2024, Light: Advanced Manufacturing 5, 355–365 | 레이저 절단·용접·연마 BO, 공개 원문 | https://doi.org/10.37188/lam.2024.032 ; https://www.light-am.com/article/doi/10.37188/lam.2024.032 |
| Ma, Zhang, Shu, Luo, Jiang, Wang, 2024, Advanced Engineering Informatics 62, 102825 | 용입깊이 데이터베이스 제어/OCT, 초록 | https://doi.org/10.1016/j.aei.2024.102825 |
| Guerra, Caprio, Pacher, Gandolfi, Previtali, Savaresi, Tanelli, 2024, Procedia CIRP 124, 776–780 | 지지 격자 동축 모니터링, 공개 초록 | https://doi.org/10.1016/j.procir.2024.08.223 |
| Song, Song, Jung, Lee, Choi, Lee, 2024, J Manufacturing Processes 127, 107–114 | 적층 제조 다중 충실도 GP, 초록 | https://doi.org/10.1016/j.jmapro.2024.07.085 |
| Angeloni, Magrini, Liverani, Fortunato, 2025, Opt Laser Technol 189, 113119 | 코팅 전극 고속절단, 대학 공개 저장소의 초록 | https://doi.org/10.1016/j.optlastec.2025.113119 ; https://hdl.handle.net/11585/1018070 |
| Suwito, Brueckner, Kaplan, 2026, Int J Adv Manuf Technol 145, 3839–3854 | 박판 드로스 형성 모드, 공개 원문 | https://doi.org/10.1007/s00170-026-18426-6 |
| Guerra, Caprio, Pacher, Tanelli, Savaresi, Previtali, 2026, Opt Laser Technol 200, 114980 | 이중루프 품질·속도 제어, 출판사/대학 초록 | https://doi.org/10.1016/j.optlastec.2026.114980 ; https://hdl.handle.net/11311/1312685 |
| ISO, 2013, 2020, 2026 | ISO 6358-1 정상 유량 시험과 유효 컨덕턴스, 불확도 개정 | https://www.iso.org/standard/56612.html ; https://www.iso.org/standard/88078.html |
| JCGM, 2008, 2012 | 기존 총론과 연결하는 GUM/적합성 평가 기준 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |

## 10. 최종 대응표 — 이 시각이 우리 사례에서 바꾸는 것

| ID | 변경할 사항 | 전이 판정/검증 | 직접 근거 URL |
|---|---|---|---|
| A01 | P/v 외 I, Φ, τ_b, 빔 caustic을 입력으로 보존 | 직접 채택, 계수는 소재별 | https://doi.org/10.1016/j.jmatprotec.2023.118266 |
| A02 | 시간별 흡수와 열 모드, 투과/반사 분리 | 열수지 유지; 적층 제조의 계수 전이 금지 | https://doi.org/10.1016/j.apmt.2021.101049 ; https://doi.org/10.1007/s40192-023-00336-0 |
| A03 | 코팅 전극의 층별 제거/분리·HAZ·clearance 출력 | 별도 프로파일 | https://doi.org/10.1016/j.jmrt.2021.11.135 ; https://doi.org/10.1016/j.optlastec.2025.113119 |
| A04 | C_e(p2/p1), 가스 저장량 및 실측 불확도 원장 | 공압 구조 전이, 실제 계수 미검증 | https://www.iso.org/standard/56612.html ; https://www.iso.org/standard/88078.html |
| A05 | 드로스 좌우·모드·방울 지표, 폭과 별도 모델 | 박판 전용 후보 | https://doi.org/10.1007/s00170-026-18426-6 |
| A06 | 새로운 산소 절단 데이터로 압력/속도/주파수 상호작용 검사 | 사후 교차계산, 정식 합격 보류 | https://dergipark.org.tr/en/download/article-file/1189834 |
| A07 | 가상 사전 예측과 실시간 영상 관측을 분리하고 상위 실패 감시 추가 | 제어 구조 전이, 현장 센서 모델 재학습 | https://doi.org/10.1016/j.ifacol.2021.08.146 ; https://doi.org/10.1016/j.procir.2024.08.223 ; https://doi.org/10.1016/j.optlastec.2026.114980 |
| A08 | 제약 우선 BO/국소 GP 잔차, 물리-실측 다중 충실도 | 실험 선택 도구로 채택, 정확도 미보장 | https://doi.org/10.37188/lam.2024.032 ; https://doi.org/10.1016/j.jmapro.2024.07.085 |
| A09 | 양품당 비용·실제 공급 가스량, 실패 자원도 분자에 포함 | 프로젝트 회계 제안, 실제 단가 검증 | https://doi.org/10.37188/lam.2024.032 ; https://www.iso.org/standard/56612.html |
| A10 | 소재 lot·속도·시편 단위 봉인, 정답 공개 전 입력/예측/허용치 고정 | 우선 채택, 신규 시험 미수행 | https://www.nist.gov/ambench/amb2022-01-benchmark-challenge-problems ; https://doi.org/10.18434/mds2-2525 ; https://doi.org/10.59161/JCGM106-2012 |
| A11 | 이벤트 경계 적분, 모드·가스 재고·경로 상태 저장/복구 | 구조 채택, 천이 계수 미검증 | https://doi.org/10.1007/s00170-026-18426-6 ; https://www.nist.gov/ambench/amb2022-01-benchmark-challenge-problems |
