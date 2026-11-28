---
id: S115-webgpt-adjacent
question_id: S115
domain: semiconductor-processes
source: webgpt-adjacent
title: 와이어 본딩의 접합 강도와 공정창
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WIRE_BOND 행의 공정 모델·실측 연결 한계
---
# S115 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S115 — 이웃 분야 · 최근 동향: 와이어 본딩 강도 모델을 검증 가능한 공정창 모델로 만드는 방법

조사 기준일: 2026-11-29. 범위: 2021–2026년 자동차 전장·배터리 초음파 금속 용접, 전력반도체 접합 공정 간 간섭, 자동차 센서 패키지 파단역학, 복합재 접착 접합, 시스템생물학의 동역학 식별, 제조 실험 최적화, 통계적 예측 및 의료기기 모델 신뢰성. Deep Research 미사용.

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S115/webgpt.md 를 GitHub에서 읽고 출처 목록을 비교했다(원본 blob b88c3df50fb91c89927d256d989fe6a27fef540d). 기존 보고서의 Mayer–Schwizer 마찰 일률 기반 접합면 성장, 산화막 마모, Shah 계측, Zhou 2023 표, IEC/JEDEC 규격 설명을 반복하지 않는다. 이번 보고서의 새로운 출처로 보완하거나 기존 구조의 약점을 검토한다. 기존 원문에 있는 식과 직접 계수의 재인용은 필요한 연결점으로 제한한다.

판정 표시: **[확립]** 명시한 조건 아래의 물리·수학 관계, 권위 있는 방법론 또는 실측 결과; **[관행]** 특정 산업에서 사용하는 절차; **[조건부/논쟁]** 특정 재료·장비·측정 설계에 한정되거나 문헌 간 또는 문헌 내부의 해석 문제가 있는 사항; **[제안]** TAKT에 적용하기 위한 설계이며 외부에서 이미 검증된 결과가 아님. **not found**는 이번 검색에서 해당 증거를 확인하지 못했다는 의미이며, 존재하지 않는다는 뜻이 아니다. 일부 출판사 직접 열람은 제한되었고 공개 색인에 표시된 원문 발췌와 초록만 확인한 자료는 구별한다.

## 0. 결론 — 무엇을 바꿀 것인가

기존 S115의 물리적 골격(접합 성장과 경쟁 손상)을 유지하되 **단계 전이를 가진 입력 이력 모델 + 시험별 경쟁 파단 + 식별성 검사 + 위험 기반 공정창 판정**으로 보강한다. 단순한 power × dwell의 스칼라 회귀나 고정된 다항식으로 전체 공정창을 설명하지 않는다.

가장 중요한 새로운 근거는 다음과 같다.

| 인접 분야 | 최근 연구의 구체적 결과 | 우리 모델에 추가되는 것 | 직접 전이할 수 없는 것 |
|---|---|---|---|
| 자동차 배터리 Al/Cu 용접 | Li와 Balle(2026), Welding in the World: 상승·집중 상호작용·거시 접합·강도 개선·과용접의 다섯 단계 모델, 고하중 조건에서 큰 계면 마찰 일 없이도 거시 접합 관측. https://doi.org/10.1007/s40194-026-02502-2 | 단계별 메커니즘, 마찰 단일 가설의 반증 시험 | 배터리 판재 용접의 힘·진폭·에너지 임계값 |
| 자동차 부품 용접의 품질 관측 | Müller 등(2025), Welding in the World 69, 1961–1989: 품질 관측량의 정의, 초기 단계와 센서 결합이 예측성에 영향을 줌. https://doi.org/10.1007/s40194-025-01959-x | 강도와 관측기 모델을 분리; 초기 구간 정보 활용 | 해당 용접의 예측 오차를 미세 볼 접합의 오차로 전이 |
| 신호 변화점 기반 모니터링 | Stockemer 등(2026), Discover Mechanical Engineering 5, 45: 접선력 신호 기반 적응 구간화. https://doi.org/10.1007/s44245-026-00225-8 | 고정 tick보다 상태 전이·파형 이벤트 우선 | 변화점의 원인이 반드시 접합 성장이라는 인과 해석 |
| 전력반도체 조립 | Groth와 Hempel(2025, 온라인 2024), JMEP 34, 4546–4554: 후속 단자 초음파 용접이 이미 형성된 굵은 와이어의 heel 및 계면을 손상시킴. https://doi.org/10.1007/s11665-024-10313-z | 다음 공정으로 손상 상태 인계, pull·shear 분리 | 300 µm wedge의 피로·손상 계수를 미세 ball로 복사 |
| 자동차 압력센서 패키지 | Sun 등(2023), Micromachines 14, 1695: pull 위치와 shear 접촉 위치에 따른 파괴 및 응력 집중, 공개 하중 표. https://doi.org/10.3390/mi14091695 | 시험 형상과 강도 관측의 분리 검증 | 이미 제작된 센서 강도로 본딩 레시피→형성률 식별 |
| 구조용 접착·복합재 | Bernardin 등(2024), Materials 17, 4880: 모드별 응집력·파괴 에너지 식별. https://doi.org/10.3390/ma17194880 | 개시 강도와 파괴 에너지를 분리하는 계면 시험 | 수지 접착층의 계수, 시험편 치수 |
| 생물 동역학·통계 | Wieland 등(2021), Current Opinion in Systems Biology 25, 60–69 및 Heinrich 등(2025) 41, 100546: 구조적/실용적 식별성. https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1016/j.coisb.2025.100546 | 독립 계측 없이 모형이 맞아 보이는 문제를 검사 | 생물 모델의 속도 상수 자체 |
| 공정 최적화·위험 기반 V&V | Li 등(2026, 온라인 2025), IISE Transactions 58, 257–271; FDA 2023 비구속적 지침. https://doi.org/10.1080/24725854.2025.2475505 ; https://www.fda.gov/media/154985/download | 안전 제약과 성능 목적을 분리하고, 사용 목적마다 검증 계약 | 최적화 성공을 물리 검증이나 양산 인증으로 해석 |

**채택 등급 [제안]:** 상태 모델과 데이터 계약은 채택 후보. 재료·장비 계수는 미확보. 공정창을 검증한 물리 모델, 실제 제품 판정 모델, 자동 레시피 제어 모델로의 승격은 각각 보류한다. 이웃 산업에서 발견한 계수는 그 산업의 독립 프로파일에 등록할 수 있지만 S115 미세 접합에 수치 전이하지 않는다.

## 1. (a) 공정 경계와 계측 — 지령이 아닌 이력, 초기조건과 교란까지 기록

### 1.1 생산장비 내부 신호와 독립 계측의 이중 계층

Müller, Chen, Schiebahn, Reisgen(2023, 온라인 2022-12-11), Welding in the World 67, 395–415, 20 kHz, 4 kW 발전기 실험에서 외부 고주파 전압·전류 측정과 기계 변위·진동을 사용해 용접 품질 추정을 조사했다. 장비 자체의 종점 지표만으로 품질을 충분히 설명하기 어렵다는 연구 배경 아래 재료 경도·오염 교란도 시험했다. https://doi.org/10.1007/s40194-022-01428-9 (§2, Fig. 3 및 부록 Figs. 20–28). 이는 장비 센서가 무용하다는 뜻이 아니라, 독립 교정 및 관측 가능성 확인이 필요하다는 뜻이다.

Müller, Mirz, Schiebahn, Reisgen(2025), 같은 학술지 69, 1961–1989는 서로 다른 형상의 Cu 판재 시험에서 접합 시간 기준 B 실험을 150–390 ms, 20 ms 간격으로 바꾸고 에너지 기준 A 실험과 구분했다. §2.2/Table 7은 데이터 취득과 신호 대역을 명시한다. B에서 NI-9222(500 kS/s), NI-9223(1 MS/s) 장치로 아날로그 신호를 취득했고, 19.5–21 kHz와 그 고조파의 필터 및 Hilbert 변환 포락선으로 특징을 만들었다. 이 주파수, 샘플률, 용접시간은 해당 판재 장치의 사례이지 와이어 본딩 권장값이 아니다. https://doi.org/10.1007/s40194-025-01959-x.

[제안] 다음 표를 S115 계측 계약에 추가한다. 모든 센서에 측정 위치, 주파수 응답, calibration ID, 시각 기준, 결측 여부, 단위 및 불확도를 둔다.

| 입력 또는 교란 | 단위/정의 | 어떻게 계측·저장할지 | 이웃 분야의 근거 |
|---|---|---|---|
| 실제 수직력 F_N(t) | N; 지령과 분리 | 독립 힘센서로 접촉 전 영점 및 구간 파형, 하중 상승/하강을 기록. 압력 bar를 N으로 자동 변환 금지(작동 면적·전달비 필요) | Müller 등 2025, https://doi.org/10.1007/s40194-025-01959-x ; Gester 등 2026, https://doi.org/10.1007/s40194-026-02346-w |
| 구동/전달 초음파 | V(t) [V], I(t) [A], f [Hz], A_tip(t) [m, zero-to-peak], F_T(t) [N] | 전기 고주파 파형, 독립 레이저 진동 계측, 계면 상대운동 추정의 각 위치·위상·교정을 기록 | Müller 등 2023, https://doi.org/10.1007/s40194-022-01428-9 |
| 접촉·압착 | z(t) [m], 접촉면 S(t) [m²], T(t) [K] | 변위 이력, 중단 시편 면적/단면, 온도 계측. 실제 재료 온도와 장비 설정값 분리 | Müller 등 2025, https://doi.org/10.1007/s40194-025-01959-x ; Li & Balle 2026, https://doi.org/10.1007/s40194-026-02502-2 |
| dwell | s, 실제 US on부터 off | 접촉, 상승, 안정, 종료 각각의 timestamp; 포락선과 동기화 | Stockemer 등 2026, https://doi.org/10.1007/s44245-026-00225-8 |
| 패드 및 와이어 초기 상태 | 합금·표면층 ID, 두께 m, 경도 Pa, 조도 m, 오염량 kg/m² (가능할 때) | 재료 증명, 로트, 도금/산화막/하부 적층, 표면 검사, 중단 시편 관찰. 오염량 미측정이면 unknown 유지 | Helfers 등 2026, https://doi.org/10.1007/s44245-026-00291-y ; Fan 등 2024, https://doi.org/10.3390/mi15121512 |
| 공구·기하·공정 후 하중 | 공구 ID, wire/loop/ball 기하 m, 후속 진동·가속도 m/s² | 공구 교체·마모, loop 기하, 인접 공정 위치/시간과 상태 연결 | Groth & Hempel 2025, https://doi.org/10.1007/s11665-024-10313-z |
| 시험 입력 | hook 위치 m, tool 높이 m, 이동 속도 m/s, force channel N | 접합 레시피와 시험 입력을 서로 다른 테이블로 관리 | Sun 등 2023, https://doi.org/10.3390/mi14091695 |

수학적으로 전기 실전력의 주기 평균과 에너지는

$$
P_e(t)=\frac{1}{T_c}\int_t^{t+T_c}v(s)i(s)\,ds,\quad T_c=1/f,\qquad E_e=\int_0^{t_b}P_e(t)\,dt .
$$

여기서 P_e [W], E_e [J], T_c 및 t_b [s]. 계면에서 소비되는 일률 P_int와 전기 입력 P_e를 동일하게 취급하지 않는다. 전달 효율의 장비 공통 상수는 **not found**. [제안] 동기화된 독립 계측을 바탕으로 보정된 관측 방정식 $y_{\rm sensor}=h(x,u;\theta_{\rm inst})+\epsilon$을 둔다. 센서/구동기 특성과 재료 반응 파라미터를 같은 이름으로 저장하지 않는다. 관련 계측 방법: https://doi.org/10.1007/s40194-022-01428-9 ; 기존 S115 계면 일률 근거: https://doi.org/10.1088/0022-3727/43/32/325301.

### 1.2 오염·소재를 단순한 고정 감쇠계수로 만들면 안 되는 이유

Helfers, Stockemer, Schiebahn, Reisgen, Corves(2026-06-11), Discover Mechanical Engineering 5, 98, 구리 판재의 유기 오염막을 통제하여 실험한 결과 오염 종류·분포·용접 조건에 따라 결과가 달라지고, 초기/최종 스칼라만으로 모든 교란을 확인하기 어렵다고 보고한다. 논문의 예시 Extra Trees 모델은 140개 용접, 최대 R² 0.76, MAE 150 N(약 6%, 저자의 표시)을 보고했다. https://doi.org/10.1007/s44245-026-00291-y (§1.1, §4, abstract). [조건부] 해당 수치와 오염 메커니즘의 부호는 다른 합금이나 미세 pad에 보장되지 않는다.

[제안] pad 재료/표면 상태를 profile의 독립 입력으로 승격한다. 새로운 오염·세정 상태는 알려진 계수를 변경하는 이벤트가 아니라, 별도의 검증되지 않은 조건으로 우선 등록한다. 공통 표면 반응/마모 블록을 사용할 경우에도 물리량, 계측법 및 정의가 맞는지 먼저 확인한다.

## 2. (b) 지배식 — 이웃 분야의 단계 전이, 파괴역학 및 경쟁 파단을 결합

### 2.1 초음파 용접의 다섯 단계: 단일 dose 법칙에 대한 도전

Li와 Balle(2026-05-26), Welding in the World, Empirically based process model approach for ultrasonic metal welding of Al/Cu joints, https://doi.org/10.1007/s40194-026-02502-2. 공개 초록은 다섯 단계 경험 모형(초음파 상승, 큰 상호작용, 거시적 접합 형성, 강도 개선, 과용접)과 높은 힘 조건에서 큰 마찰 작업 없이도 접합이 형성된 관측을 제시한다. 원문 본문은 이번 열람에서 구독 미리보기만 제공되어 식·단계별 임계값은 **not found**. 논문의 raw data는 저자 요청 사항이다. 이것은 판재 공정의 결과이며 미세 와이어에서 마찰에 의한 접합면 형성이 잘못됐다고 결론낼 근거는 아니다. 다만 마찰만으로 모든 형성 경로를 설명한다는 가설을 검증 없이 보편화해서는 안 된다.

Goodarzi, Hashemi, Abedini(2024), Journal of Materials Research and Technology 31, 2236–2248, https://doi.org/10.1016/j.jmrt.2024.06.198 의 Al/Cu 박판 DOE에서는 소성변형과 산화층 분산, 미세 접합 영역 확대가 관찰되었다. 해당 조건의 최적 예측 인장전단 하중은 753.3 N, 용접시간 0.98 s, 장치 압력 2 bar, power 85%, 저자 보고 소프트웨어 오차 11.4%이다. 이 수치는 초록에 나온 **예측 최적점**이지 독립 검증 오차 한도나 미세 볼 본딩의 coefficient가 아니다.

[제안] 기존 성장식에 곧바로 임의의 추가 계수를 부착하지 말고 가설을 중첩 모델로 비교한다.

$$
x=(b,d_i,d_w,d_p,z,E,q),\quad
b,d_i,d_w,d_p\in[0,1],\quad q\in\{\mathrm{contact,ramp,form,consolidate,over,off}\}.
$$

b: 명목 접촉면 S [m²] 중 접합 면적의 분율; d_i, d_w, d_p: 각각 계면, wire/heel, pad의 손상 상태(무차원); z: 압착변위 [m]; E: 계면 누적 일 [J]; q: 이산 단계. b와 d는 동일 변수로 합치지 않는다. q는 유한상태 전이이며, 물리 센서 사건 또는 독립 보정된 조건에서만 전이한다.

비접합 면적에서 마찰 일률이 $P_u$ [W]로 계측 또는 추정될 때 기존 모델을 M1으로 둔다. M2는 다른 형성 경로가 있을 가능성을 검정하는 후보:

$$
\dot b=(1-b)a_q(u,x),\qquad
a_q=\frac{\beta P_u}{S(1-b)}+a_{\rm alt,q}(u,x)
$$

$$
\dot d_j=(1-d_j)r_{j,q},\quad
r_{j,q}=k_j\left[\frac{\chi_j}{\chi_{c,j}}-1\right]_+^{m_j}w_j(b,q),\quad j=i,w,p.
$$

$\beta$ [m²/J], a_q 및 a_alt [s⁻¹], k_j [s⁻¹], m_j 무차원, $\chi_j$와 $\chi_{c,j}$는 같은 단위의 독립 손상 유발량(예: 압력 Pa, 상대 소성변형 1 또는 일률밀도 W/m²); $w_j\ge0$ 무차원 노출 함수. $[s]_+=\max(0,s)$. b=1에서는 마찰 성장률을 0으로 정의하고, 분모 1-b가 0에 접근하는 구현 대신 가능한 경우 원식의 공통 인자를 해석적으로 소거해 a_q를 계산한다. $P_u$는 이미 미접합 면적 효과를 반영하는 정의여야 하며 (1-b)를 두 번 곱하지 않는다. 명목 면적을 고정할 수 없는 경우 bS를 상태로 보존하고 새 면적 생성에 따른 분율 변화를 따로 계산한다.

M1: a_alt=0, 기존 S115의 성장식에 대응. M2: 예컨대 압착 및 온도 활성 형성항을 추가하되 독립 중단 시편의 면적 증가 자료 없이는 적합하거나 활성화하지 않는다. M0: 일정 조건의 2차 반응표면(§4)을 비교 기준으로 둔다. 수학적 제안이며 a_alt의 실측 기능형/계수, k_j 및 임계값의 미세 본딩 독립 범위는 **not found**. 근거(물리 가설의 출처, 완성식 출처가 아님): https://doi.org/10.1109/EPTC.2003.1271615 ; https://doi.org/10.1007/s40194-026-02502-2 ; https://doi.org/10.1007/s11665-024-10313-z.

한 step에서 rate를 동결한 경우:

$$
b_{n+1}=1-(1-b_n)e^{-a_q\Delta t},\qquad
d_{j,n+1}=1-(1-d_{j,n})e^{-r_{j,q}\Delta t},\qquad
E_{n+1}=E_n+P_{\rm int,n}\Delta t .
$$

$\Delta t$ [s]이다. [확립: 위 식의 해석적 성질] 비음수 rate에서는 분율 범위가 유지된다. [제안] 단계 변화나 접촉 종료 시 tick을 분할하고, 상태 의존 rate가 큰 구간에서 step halving을 수행한다. 초음파 carrier를 직접 계산하는 시간격자와 주기 평균 물리격자와 공장 생산 tick을 구분한다. 적분 전후 상태, 실제 timestamp, 상태 전이 원인과 누적 E를 저장해 replay한다. 과용접 후 다시 정상 입력이 들어오더라도 손상은 저절로 감소하지 않는다. 치유가 있다면 별도 물리적 근거와 상태식을 요구한다.

### 2.2 변화점 검출은 단계 관측기이지 새 물리법칙이 아니다

Stockemer, Helfers, Pinto, Schiebahn, Reisgen, Corves(2026-03-26), Discover Mechanical Engineering 5, 45, https://doi.org/10.1007/s44245-026-00225-8. §3.2–4, Tables 6–9는 적응 분할과 고정 분할을 비교하고 접선력 계열을 기준으로 한 3구간, 50 특징의 조합을 우수한 설정으로 보고한다. 고정 분할 대비 예측 성능 개선은 작았고 해석가능성이 중요한 장점이었다. 실험은 5회 무작위 ShuffleSplit이므로 새로운 장비·재료에 대한 외부 검증으로 해석하지 않는다.

[제안] 오프라인 교정 단계의 변화점 검출은 다음의 대표적 비용 최소화 형태로 정의할 수 있다.

$$
\min_{K,\tau_1,\ldots,\tau_K}
\sum_{\ell=0}^K C(y_{\tau_\ell+1:\tau_{\ell+1}})+\lambda K,
\qquad \tau_0=0,\ \tau_{K+1}=N .
$$

$N$ 샘플 수, $\tau$ 샘플 인덱스, $C$는 구간 내 표준화된 다변량 잔차의 비용(무차원), $\lambda$ 추가 변화점 페널티(무차원). 비용함수는 계측 노이즈를 근거로 선택한다. 이는 일반화한 구현 제안이며 해당 논문의 모든 알고리즘 설정을 재현한 것은 아니다. phase detector가 발견한 시점을 단면 접합면, 변위, 하중과 비교하여 물리 phase label을 확정한다. 미래 데이터를 사용하는 양방향 분할은 retrospective 분석에만 사용하고 실제 제어용은 과거·현재 샘플만 사용한다. 확정되지 않은 phase는 unknown으로 남긴다.

### 2.3 복합재 접착의 cohesive zone model(CZM): 시험용 파단 블록에만 전이

Cricrì, Perrella, Berardi(2022, 온라인 2021-12-22), Fatigue & Fracture of Engineering Materials & Structures 45, 821–833, https://doi.org/10.1111/ffe.13636: Mode II end-notched flexure 시험과 digital image correlation(DIC)로 상대 접선 슬립장을 얻어 traction–separation law의 계수를 식별하는 방법을 비교한다. 자료는 저자 요청, 공개 보충 그림은 논문에 표시됨. 공개 초록 기준이며 개별 raw displacement field는 **not found**.

Bernardin, Sedlacek, Kozak, Kucerova, Lasova(2024), Materials 17(19), 4880, https://doi.org/10.3390/ma17194880 의 접착층 Mode I/II 연구는 강성, 손상 개시 응력, 파괴 에너지를 분리한다. 아래는 개념을 보여주기 위한 bilinear cohesive law로, 실제 볼 본딩의 형성식은 아니다.

$$
t_j(\delta)=
\begin{cases}
K_j\delta,&0\le\delta\le\delta_0\\
t_{c,j}\frac{\delta_f-\delta}{\delta_f-\delta_0},&\delta_0<\delta<\delta_f\\
0,&\delta\ge\delta_f
\end{cases}
$$

$$
\delta_0=t_{c,j}/K_j,\qquad G_{c,j}=\int_0^{\delta_f}t_j\,d\delta=\tfrac12 t_{c,j}\delta_f .
$$

$t_j,t_{c,j}$ [Pa] (면적당 traction), $\delta,\delta_0,\delta_f$ [m] (해당 방향의 계면 상대변위), $K_j$ [Pa/m], $G_{c,j}$ [J/m²]; Mode I=개구, Mode II=면내 전단. 이 삼각 law는 $\delta_f>\delta_0$ 조건에서 성립. 혼합모드에서 단순 후보는 $(G_I/G_{Ic})^m+(G_{II}/G_{IIc})^m=1$이며 m은 무차원이다. [조건부] Kouno 등(2024), Journal of Adhesion Science and Technology, https://doi.org/10.1080/01694243.2024.2348244 는 CFRP 접착 혼합모드의 비선형 에너지 기준이 선형 기준보다 해당 시험에 더 잘 맞았다고 보고한다. 어느 지수/기준이 금속 미세접합에 맞는지는 **not found**.

[제안] b와 d_i에 따라 시험 adapter에 전달하는 유효 면적 또는 traction을 감소시킨다. 예를 들어 $S_{\rm intact}=bS(1-d_i)$로 한 번만 감소시키고, 또 같은 d_i로 traction을 중복 감소시키지 않는다. $F_{\rm test}(\delta)\approx S_{\rm intact}t_{\rm eff}(\delta)$는 응력 균일 가정의 단순 후보이며 실제 shear tool의 모멘트, pad 적층 및 비균일 응력은 별도 기하 보정 또는 FEM으로 확인한다. 필요한 증거는 하중–변위 전체 곡선과 실제 파단면이다. 최대 하중만으로 K, t_c, G_c를 동시에 식별하는 것은 금지한다. Sun 등(2023)의 센서 접합 시험은 하중 위치에 따른 응력 분포와 손상 양상을 보여준다. https://doi.org/10.3390/mi14091695.

## 3. (c) 계수, 식별성 및 공정창 — 이웃 분야의 숫자는 어떤 의미인가

### 3.1 조건부 수치 및 자료 구분

| 출처(연도/venue) | 해당 실험의 수치·조건 | 우리 쪽에서의 사용 가능 범위 |
|---|---|---|
| Bernardin 등 2024, Materials 17, 4880, Table 3, https://doi.org/10.3390/ma17194880 | 두꺼운 접착층의 복합재 접합, Mode I/II 순서로 K=120/130 GPa/m, t_c=2.3/20.8 MPa, 모델 G_c=141.5/3848 J/m², 실험 G=137.5/3983 J/m². | 측정과 식별을 구분하는 데이터 구조. 표의 K와 t_c는 역추정 계수이지 독립 재료 상수로 취급할 수 없음. 단순 삼각 law에 무비판 대입하지 않음(예: Mode II에서 주어진 K, t_c, G_c의 일관성은 law 정의 확인 필요). 금속 전이 금지. |
| Müller 등 2025, Welding in the World, Table 2, https://doi.org/10.1007/s40194-025-01959-x | 4 kW 장치, B 시간 150–390 ms 간격 20 ms; A는 에너지 종료. | 같은 장치에서 time/energy 제어를 나눠 계측하는 실험 구조. 와이어의 ms 공정 범위와 무관. |
| Goodarzi 등 2024, JMRT 31, 2236–2248, https://doi.org/10.1016/j.jmrt.2024.06.198 | Al/Cu 판재 최적점 예측: 0.98 s, 2 bar, 85%, 753.3 N. | 반응표면 비교 기준. bar/%는 장비 지령 단위. 계수 범위 및 미세 pad 공정창으로 사용 불가. |
| Groth & Hempel 2025, JMEP, §2 및 Figs. 4–8, https://doi.org/10.1007/s11665-024-10313-z | 300 µm Al 및 AlMg0.5%, loop 높이 100–5000 µm. 후속 용접 20 kHz, leadframe 1.8 bar/50%/110 J, 단자 2 bar/60%/120 J. | 후속 공정 진동이 기존 손상 상태에 전달되는 별도 프로파일. 본딩기의 실제 F_N, A_tip, dwell 전체 이력 및 미세볼 계수는 not found. |
| Fan 등 2024, Micromachines 15, 1512, Tables 1–2, https://doi.org/10.3390/mi15121512 | 25 µm Ag 합금, KAIJO FB-988/2835 LED, N₂ 0.6 L/min. Ag-Au 볼 지령 0.45 N, 65 mW, 12 ms; Ag-Au-Pd 2#–4# 볼 0.70 N, 55 mW, 8 ms. | 같은 세팅의 비교와 별도 프로파일의 재현 후보. 표의 mW는 계면 실제 마찰 일률로 변환 불가. 이산 설정점은 연속 공정창이 아님. |
| Sun 등 2023, Micromachines 14, 1695, Table 2 및 §3, https://doi.org/10.3390/mi14091695 | 30 µm Au wire, 논문 FEM 입력 E=79 GPa, ν=0.42, 항복 응력 270 MPa. | 해당 모델이 사용한 인용 물성 예시. 대상 와이어의 독립 인장시험·열이력 교정은 not found. 형성/손상 kinetics 계수로 사용 금지. |

위 수치의 출처 위치는 각 행에 명시했다. **독립적으로 측정된 미세 볼 본딩의 $\beta,a_{\rm alt},k_i,k_w,k_p,m_j,\chi_{c,j}$와 동일 패드 적층에서의 혼합모드 $G_{Ic},G_{IIc}$ 범위: not found.** 판재·접착·굵은 wire의 수치를 이용해 보편적 SI 계수 범위를 만들어 내지 않는다.

### 3.2 시스템생물학에서 가져올 핵심: 구조적·실용적 식별성

Wieland, Hauber, Rosenblatt, Tönsing, Timmer(2021), Current Opinion in Systems Biology 25, 60–69, https://doi.org/10.1016/j.coisb.2021.03.005 ; Heinrich, Rosenblatt, Wieland, Stigter, Timmer(2025), Current Opinion in Systems Biology 41, 100546, https://doi.org/10.1016/j.coisb.2025.100546. 전자는 부분 관측 ODE에서 실용 식별성 평가의 어려움과 profile likelihood를 논하고, 후자는 구조적 분석 도구의 최근 발전과 실험 데이터 기반 벤치마크 필요를 논한다. 접합 실험과 공통되는 것은 내부 상태를 전부 관측할 수 없고 최종 출력만으로 여러 매개변수를 분리하기 어렵다는 수학적 구조다.

[확립: 예시 모델에서 직접 유도] 손상 없는 일정 힘/진폭 구간의 모델이 $b=1-e^{-kt}$, $Y=\tau S b$라면 짧은 dwell에서 $Y\approx \tau Skt$. 최종 하중 Y [N]만 있으면 $\tau$ [Pa], S [m²], k [s⁻¹]의 곱이 지배한다. 작은 t 구간에 한정해 k와 τ를 별개로 정밀 추정했다고 주장할 수 없다. 접합면적이나 충분히 긴 구간 관측, 또는 독립 τ 시험이 추가되어야 한다.

[제안] 가우스 오차 모델과 독립 관측 예에서

$$
\chi^2(\theta)=\sum_{r=1}^{n}\left(\frac{y_r-h_r(\theta)}{s_r}\right)^2,
\quad PL_j(v)=\min_{\theta:\theta_j=v}\chi^2(\theta).
$$

$y_r,h_r$는 같은 물리 단위, $s_r$ 표준불확도 또는 명시된 노이즈 척도(같은 단위), n 관측 개수. 상관된 관측은 $(y-h)^T\Sigma^{-1}(y-h)$로 일반화하고 공분산의 단위를 맞춘다. $\chi^2,PL$은 무차원. 단일 자유도에 대한 통상적 점근적 likelihood-ratio cutoff는 해당 regularity와 noise model이 성립할 때만 적용하며 경계·비식별 파라미터에서는 별도 재표본화/시뮬레이션으로 평가한다. 넓거나 닫히지 않는 구간을 임의로 잘라 확정 물성으로 등록하지 않는다. 근거: https://doi.org/10.1016/j.coisb.2021.03.005.

| 식별 대상 | 최우선 독립 측정 [제안] | 함께 fit하면 생기는 혼동 |
|---|---|---|
| 장비 전달함수와 마찰 | 독립 normal/tangential force 및 tip 진폭, load 조건별 calibration | 발생기 gain ↔ 접합 속도 |
| b 성장계수 | 중단 시편의 접합 면적 분율 vs dwell, 동일 재료와 표면 상태 | 면적 성장 ↔ 계면 응력 |
| pad/heel 손상 | 과여기 중단 후 단면 균열·pad 박리·neck 변형, 재료 인장 시험 | 접합 부족 ↔ 과잉 손상 |
| traction/파괴 에너지 | 하중–변위, 모드별 파단면, 장비 compliance, 형상 | K ↔ t_c ↔ G_c |
| 측정 잡음/로트 변동 | 교정 자료, 장비·작업자·로트별 반복 | 모델 discrepancy ↔ 공정 변동 ↔ 계측 오차 |

근거: https://doi.org/10.1111/ffe.13636 ; https://doi.org/10.3390/ma17194880 ; https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1007/s40194-022-01428-9. 세 개 층의 파라미터(measured, identified, assumed)는 별도 출처를 유지한다.

### 3.3 공정창을 확률 제약으로 표현

[제안] 레시피 벡터 $u=(F_N,A,f,t_b,T,\ldots)$와 재료·장비 프로파일 p에 대해, 검증된 입력 영역 D_p를 독립적으로 정의한다.

$$
\mathcal W_p=\{u\in D_p:\Pr(Y_{\rm pull}\ge L_p,Y_{\rm shear}\ge L_s,
M\notin\mathcal M_{\rm crit}\mid u,p)\ge1-\alpha\}.
$$

L_p, L_s [N]는 제품별 최소 시험 하중, $\mathcal M_{\rm crit}$는 pad cratering, lift-off 등 사용자가 지정한 치명 모드, $\alpha$ 무차원 허용위험. pull과 shear는 동일 접합을 동시에 파괴하여 측정할 수 없으므로 위 확률은 시험용 복제 시편으로 추정하는 잠재 결과의 결합 또는 대표 로트의 적합 개념이다. 결합분포를 측정하지 못하면 곱셈에 의한 독립 가정을 피하고, 개별 실패확률 상한의 합을 이용하는 보수적 union bound를 쓴다. 실제 제품 L과 α는 **not found**. 장비·재료·주파수·공구가 바뀌거나 D_p 밖의 이력은 unknown/out-of-domain. 공개 자료에서 관측된 여러 설정의 최소–최대 사각형 전체를 안전 영역으로 승인하지 않는다.

근거가 되는 이웃 공정 설계: Li, Wang, Kar, Jin(2026, 온라인 2025-05-02), IISE Transactions 58(3), 257–271, https://doi.org/10.1080/24725854.2025.2475505. 공정 파라미터의 feasibility constraint 추정과 최적점 탐색을 구분하는 실험 설계(원문 접속 제한으로 초록 확인). 이 방법론은 확률 제약을 둘 근거이지 위 결합확률의 실측 결과가 아니다.

## 4. (d) 공개 데이터, 시험 위치 및 측정 불확도: 새로운 검증 후보

### 4.1 자동차 센서 패키지 — 파단 adapter에 사용할 하중 원표

Yameng Sun, Kun Ma, Yifan Song, Tongtong Zi, Xun Liu, Zheng Feng, Yang Zhou, Sheng Liu(2023-08-30), Micromachines 14(9), 1695, Failure Analysis for Gold Wire Bonding of Sensor Packaging Based on Experimental and Numerical Methods. https://doi.org/10.3390/mi14091695 ; 공개 본문 https://www.mdpi.com/2072-666X/14/9/1695 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10535198/.

[확립: 해당 논문의 공개 표] MLX90807 자동차 센서, Au 와이어 지름 30 µm, FEM loop 길이 3.5 mm, hook은 ball에서 550 µm 지점에 500 µm/s로 작용. shear는 200 µm/s. §2–3 및 Fig. 1–4. Table 4의 15개 그룹 평균과 분산, Table 5의 개별 shear 값을 확보할 수 있다. 표의 g 또는 grams는 문맥상 하중을 gf로 해석하되, 원 단위를 그대로 보존한다. 1 gf=9.80665 mN의 단위 환산 근거: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 (기존 보고서에서 재사용).

Table 5, Failed shear force의 원표 데이터(숫자 그대로):

| 시편 번호 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 논문 표의 하중 (grams) | 42.6 | 43.8 | 41.8 | 39.8 | 40.1 | 41.3 | 40.8 | 42.4 | 42.1 | 43.2 |

출처: https://www.mdpi.com/2072-666X/14/9/1695 (Table 5). 위 열 10개의 산술 평균은 41.79 gf(약 409.8 mN), 최소–최대 39.8–43.8 gf(약 390.3–429.5 mN). Table 4 pull 그룹 평균의 최소–최대는 19.5038–22.0763 gf(약 191.3–216.5 mN); 개별 150개 하중은 Fig. 5의 그림으로 확인할 후보이며, 디지털 raw point는 **not found**. 표준편차와 그룹 평균의 범위는 gauge 불확도가 아니다.

| 항목 | 원문 위치 | 결과/주의 |
|---|---|---|
| Pull 파단 위치 | Fig. 7b | ball–wire 연결 부근 파단을 실험 이미지로 확인; 개별 모든 시편의 위치 코드는 not found. |
| Pull 위치 민감도 | Fig. 9 및 §4.1 | FEM 위치 변화 9/18 µm의 영향 비교. 시험 hook 위치 불확실성의 정량 분포 not found. |
| Shear 파단 위치/하중–변위 | Fig. 11a,b, Table 5 | 실험 파단 사진과 FEM 비교; 10개 행별 failure code, 힘센서 교정 증서, 개별 불확도 not found. |
| 표본 수 불일치 | §2.1 vs §4.1; §2.2, §4.2 vs Table 5 | pull 방법 70/7그룹, 결과 150/15그룹; shear 설명의 4개 센서/시편과 10개 표 행의 대응이 불명확. 분모를 임의 선택하지 않으며 정오표 not found. |
| 제조 레시피/독립 계수 | §2–3 | 본딩 단계의 실제 normal force, ultrasonic amplitude, dwell, pad stack 및 독립 kinetics coefficient 전체 세트 not found. |

모든 행의 출처: https://doi.org/10.3390/mi14091695. 본문 재접속은 429 및 PMC 검증 페이지로 실패했고, 공개 검색 색인에서 표와 해당 본문 발췌를 읽었다. 따라서 원표 숫자 전사와 본문 불일치의 확인은 가능했으나 원 그림의 정밀 좌표 추출 및 이미지 재검토는 미수행. 이 자료는 **파단/시험 adapter의 retrospective 재현 후보**이지 본딩 형성 kinetics의 독립 검증 자료는 아니다.

### 4.2 전력반도체 — 후속 공정 하중과 pull/shear의 분리

A. Groth, M. Hempel(2025, 온라인 2024-11-06), Journal of Materials Engineering and Performance 34, 4546–4554, https://doi.org/10.1007/s11665-024-10313-z. 공개 원문 §2–4, Figs. 3–8을 열람했다. 300 µm 순 Al과 AlMg0.5% 굵은 웨지 와이어가 있는 구조에서 이후 단자 초음파 용접을 가해 손상을 평가했다.

| 실험 및 관측 | 원문 위치 | 정량적/정성적 결과 |
|---|---|---|
| Leadframe 주변 100회 용접 | Figs. 4–5 | AlMg pull 약 70% 감소 및 shear 약 300 cN(3 N) 감소, heel 손상. 이미 떨어진 와이어를 pull 0으로 포함. |
| AMB/IGBT, 8단자 × 3회 용접 | Figs. 6–7 | 순 Al pull 약 100 cN(1 N) 감소와 파단형 변화; AlMg 다수는 시험 전 이미 탈락, 남은 연결의 heel 균열 관측. |
| Loop 높이 변화 | Fig. 8 | 100회 조건, 500–2000 µm 범위의 큰 shear 감소: 순 Al 약 13%, AlMg 약 30% (저자 서술). 단순 선형 높이 법칙 아님. |
| 시험기 조건 | §2.2, Fig. 3 | 10 kg pull/shear cartridge, pull hook 900 µm, shear height 30 µm. 이 정격은 force uncertainty가 아님. |

출처: https://doi.org/10.1007/s11665-024-10313-z. 개별 시편 하중의 machine-readable 표, 각 점의 실제 교정 불확도는 **not found**. Figs. 4/6/8의 평균 및 산포를 원 그림에서 읽을 수 있는 후속 작업 후보이며 이 보고서는 그림 디지타이징을 수행하지 않았다.

[제안] 공정 시작과 종료 사이의 본딩 모델과 별개로, 후속 공정마다 기존 x의 손상을 갱신하는 전이를 만든다. 반복 피로 가설을 적용하는 경우 별도 시험에서 $d_{\rm post}$의 증가율을 식별한다. Groth/Hempel 연구는 굵은 wire의 사례이므로 해당 70%, 30%를 미세 볼 본딩의 손상 기본값으로 옮기지 않는다. mold, degel, 열충격 등에 동일식이 맞는지도 **not found**. 전력반도체 사례가 가르치는 것은 손상 위치별 기록과 downstream 상태 보존의 필요성이다.

### 4.3 LED 합금 — 같은 레시피와 다른 재료의 대조

Fan, He, Chen, Zhang, Yang, Cao, Wang(2024-12-20), Micromachines 15(12), 1512, https://doi.org/10.3390/mi15121512 ; https://www.mdpi.com/2072-666X/15/12/1512. §2 Tables 1–2는 명목 설정, §3.1 Fig. 2는 같은 본딩 설정의 Ag-Au와 1# Ag-Au-Pd 비교 결과를 제공한다.

| 관측량 (Fig. 2) | Ag-Au | 1# Ag-Au-Pd |
|---|---:|---:|
| 평균 pull (g; 원문 단위) | 4.81 | 5.44 |
| 평균 ball shear (g; 원문 단위) | 43.64 | 54.83 |

출처: https://doi.org/10.3390/mi15121512. [조건부/논쟁] 저자 초록은 Ag-Au-Pd 92%가 이상적 위치에서 파단했다고 서술하나, 공개 색인의 §3.1 본문은 1# 92%를 neck breakage로 적고 동시에 신뢰성이 우수하다고 해석한다. Fig. 2c의 직접 원 이미지 확인 및 정오표 **not found**(출판사 429 및 PDF 접근 실패). 따라서 1# 파단 분포는 모순으로 플래그하고 보정·검증에 사용하지 않는다. Ag-Au 77% neck, 23% middle도 Fig. 2c 및 분모 확인 전에는 문헌 보고값으로만 저장한다. 개별 하중 raw table, per-sample shear 파단 위치, Dage Series 4000 Bs250 시험기의 실제 측정 불확도는 **not found**. 소재 변경에서 pull과 shear를 각각 예측하고 failure code를 검토하는 대조 시험으로 가치가 있지만 위 평균을 다른 profile에 전이하지 않는다.

### 4.4 불확도 및 실패 데이터 처리 — 계측 오류와 실제 미접합을 분리

Gester, Tetzner, Wagner, Gluchowski, Becker, Deutsch, Leoka(2026), Welding in the World 70, 1123–1144, https://doi.org/10.1007/s40194-026-02346-w, §2, Table 3, Figs. 3–6. 자동차 stranded wire/terminal 용접의 경우 장비 신호를 1 ms 간격, 최대 2400 포인트로 기록하고, pull-out 50 mm/min, preload 30 N의 조건을 보고한다. 양호군 중앙값 2850 N, terminal 오염군 247.66 N; 오염군에서 59건은 연결 실패로 pull-out 힘을 결정하지 못했다. 시험 데이터에 대해 저자 보고 분류 정확도 99.9%, 회귀 MAE 75 N. 원자료는 저자 요청이며 75 N을 S115 허용 오차나 교정 불확도로 사용할 수 없다. 해당 실험의 held-out 및 5-fold 무작위 검증은 다른 bonder·lot의 독립 검증이 아니다.

[제안] 시도 건수, 접합 실패, 검출한 불량, 시험 오류를 따로 센다. $N_{\rm attempt}$ 모든 시도, $N_{\rm joinfail}$ 실제 미접합, $N_{\rm invalid}$ 시험 도구 오류, $N_{\rm valid}$ 사전 정의 시험이 유효한 건수. 실패율 $p_{\rm joinfail}=N_{\rm joinfail}/N_{\rm attempt}$; 강도 평균 분모는 유효하게 시험된 모집단 또는 사전 정의한 0 포함 성능 변수에 따라 별도 기록. 측정 전 미접합을 모두 삭제하면 수율·안전성 판정이 왜곡된다. 반대로 시험기가 잘못 접촉한 값은 실제 약한 접합이라고 판정하지 않는다. Groth/Hempel의 0 포함 사례와 Gester의 결정 불능 사례를 서로 다른 코드로 보존한다. https://doi.org/10.1007/s11665-024-10313-z ; https://doi.org/10.1007/s40194-026-02346-w.

시험기 불확도는 실제 gauge 자료에서 $u_c^2=\nabla g^T\Sigma\nabla g$로 전파한다(측정모델 g, 입력 공분산 Σ, 결과 u_c는 N). 예: 교정, 반복성, resolution, hook 위치, shear 높이와 정렬에 대한 별도 성분. 양산 제품의 강도 산포를 장비 오차와 합쳐 보고하지 않는다. 근거: 기존 S115의 NIST TN 1297 §5 재사용 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; 시험 기하 민감도 https://doi.org/10.3390/mi14091695. 2026년 EN IEC 채택본 공개 미리보기의 pull 시험 장비 정확도 요구는 의도 파단 하중의 ±5% 또는 ±2.9 mN 중 큰 값이며, 이는 기기 요구사항이지 위 논문의 실측 불확도나 모델 허용오차가 아니다. https://standards.theiteh.com/catalog/standards/sist/57243c3d-088d-49f2-bf98-a5b7568389ec/sist-en-iec-60749-22-1-2026 (§4.3, IEC 60749-22-1:2025 기반). shear 시험에서는 부적절한 공구 접촉과 본딩 유발 cratering을 구별한다. https://standards.theiteh.com/catalog/standards/clc/04f34c79-1805-4620-85b1-77d039ecf5ac/en-iec-60749-22-2-2026 (§5.5).

### 4.5 경쟁 파단의 통계적 의미 — wire break는 계면 강도의 우측 검열

[제안] 시험별 잠재 파단 하중 $L_j$ [N]를 정의하고 관측 $Y=\min_j L_j$, $M=\arg\min_j L_j$로 둔다. j는 interface, heel/neck, wire, pad 등 시험이 관찰할 수 있는 모드. wire에서 먼저 끊겼다면 해당 시험의 같은 하중 좌표에서 계면의 잠재 파단 하중이 Y보다 작지 않았음을 의미하며, 계면 하중이 정확히 Y라는 관측은 아니다. Sun 등의 Fig. 7b, 11b와 Groth/Hempel의 pull·shear 분리 설명이 물리적 근거다. https://doi.org/10.3390/mi14091695 ; https://doi.org/10.1007/s11665-024-10313-z.

예를 들어 시험별 latent strength가 조건부 독립·연속이라는 **강한 가정** 아래 경쟁 파단 likelihood는

$$
\mathcal L(Y=y,M=j\mid x)=f_j(y\mid x)\prod_{k\ne j}S_k(y\mid x),\quad
S_k(y)=\Pr(L_k>y).
$$

$f_j$ [1/N], $S_j$ 무차원 생존함수, 관측밀도는 [1/N]. 시험기의 상한까지 파단하지 않으면 survival product, 모드 미상이면 가능한 밀도 합을 사용한다. 시험 전 미접합은 별도의 0점 질량/실패 코드로 두며, 위 연속 분포에 억지로 밀어 넣지 않는다. 이 식은 확률 독립 가정에서 직접 유도된 분석 후보이지 와이어 접합 latent strength의 독립성 증명이 아니다. 공통 로트·기하·손상 때문에 상관이 생기는 경우 조건부 random effect나 모드별 joint model을 사용하거나 부분 식별로 제한한다. 동일 접합에 pull 후 shear를 실시할 때 앞선 파괴가 후속 강도를 변경할 수 있으므로 사전 설계된 복제 시편군을 사용한다. 직접 전이된 확률분포 파라미터: **not found**.

## 5. 최근 동향(2021–2026)의 전이 가능성 및 공정창 최적화

| 연도 | 분야/논문 | 전이할 수 있는 원리 | 전이하면 안 되는 해석 |
|---|---|---|---|
| 2021 | Wieland 등, 시스템생물학 ODE, Current Opinion in Systems Biology 25. https://doi.org/10.1016/j.coisb.2021.03.005 | 구조적·실용적 식별 구분 | 최적 fit만으로 모든 계수 승인 |
| 2021/22 | Cricrì 등, 접착 파괴, FFEMS 45. https://doi.org/10.1111/ffe.13636 | 전체 변위장으로 파라미터를 분리 | 접착 소재 계수 이식 |
| 2022/23 | Müller 등, 전기 고주파 용접계측, Welding in the World 67. https://doi.org/10.1007/s40194-022-01428-9 | 전기·기계 계측의 교차 검증 | 전기 에너지=계면 접합 에너지 |
| 2023 | Sun 등, 자동차 센서 시험 모델, Micromachines 14. https://doi.org/10.3390/mi14091695 | pull/shear 위치와 파괴를 독립 관측 | 제작 recipe를 시험 결과에서 역으로 단정 |
| 2023 | FDA, 의료기기 CM&S 신뢰성 지침. https://www.fda.gov/media/154985/download | 사용 목적과 위험에 따라 사전 검증 설계 | 의료기기 규격이 반도체 양산 인증을 대체 |
| 2024 | Goodarzi 등, Al/Cu 용접 DOE, JMRT 31. https://doi.org/10.1016/j.jmrt.2024.06.198 | 국소 반응표면 기준 모델 | 장치별 최적점의 범용화 |
| 2024 | Ding, Wang, Ma, Tu, Ma, 3D printing MOBO, Quality and Reliability Engineering International 40, 2096–2115. https://doi.org/10.1002/qre.3513 | 품질–생산시간 목적 분리, 실제 확인 실험 | 가상점만으로 실제 최적점을 확인 |
| 2024/25 | Groth & Hempel, 전력반도체, JMEP 34. https://doi.org/10.1007/s11665-024-10313-z | 후속 공정에서 손상 상태 보존 | thick-wire 수명을 fine-wire에 복사 |
| 2025 | Müller 등, 다중센서와 관측량, Welding in the World 69. https://doi.org/10.1007/s40194-025-01959-x | 신호 종류·시간구간·시험 관측량의 비교 | 무작위 교차검증을 다른 장비 성능 보장으로 간주 |
| 2025 | Heinrich 등, ODE 식별성 갱신, Current Opinion in Systems Biology 41. https://doi.org/10.1016/j.coisb.2025.100546 | 식별성 벤치마크와 표준화된 기록 | 도구의 성공을 실측 확보로 간주 |
| 2025/26 | Li 등, active constraint learning, IISE Transactions 58. https://doi.org/10.1080/24725854.2025.2475505 | 제약 경계 학습과 목표 최적화 분리 | feasibility 모델을 절대 안전 보증으로 해석 |
| 2026 | Gester 등, 차량 전선, Welding in the World 70. https://doi.org/10.1007/s40194-026-02346-w | 장비신호 가상계측, 결함 분류 | 99.9% 정확도와 75 N 오차를 미세 본딩에 전이 |
| 2026 | Stockemer 등, 변화점, Discover Mechanical Engineering 5, 45. https://doi.org/10.1007/s44245-026-00225-8 | 단계별 신호 특징 | 변화점 수 및 50 특징을 고정 요구로 지정 |
| 2026 | Li & Balle, Al/Cu 용접 단계, Welding in the World. https://doi.org/10.1007/s40194-026-02502-2 | 마찰 단일 형성 가설의 대안 검증 | 다섯 단계가 모든 소재에서 보편적이라고 간주 |
| 2026 | Helfers 등, 오염 교란, Discover Mechanical Engineering 5, 98. https://doi.org/10.1007/s44245-026-00291-y | 교란 분리와 조건부 공정창 | 특정 오염 영향의 부호 일반화 |

### 5.1 비교할 가장 단순한 모형: 반응표면과 동역학

[제안] DOE에서 무차원화한 $z_i=(u_i-u_{i,0})/s_i$ (s_i는 사전 지정 물리 범위 척도, 단위 u_i와 같음)로

$$
\hat Y=\beta_0+\sum_i\beta_i z_i+\sum_i\beta_{ii}z_i^2+\sum_{i<j}\beta_{ij}z_i z_j.
$$

Y [N]이면 모든 β [N]. 2차 반응표면 M0는 고정 레시피의 국소 interpolation baseline이다. 물리 상태·시간 이력·재사용 가능한 재료 계수는 산출하지 못한다. 과잉 입력에서 감소를 보장하지도 않는다. 동일 범위에서 M1, M2 및 M0를 grouped held-out으로 비교한다. M2가 더 복잡하더라도 식별되지 않거나 성능 개선이 사전 기준 미만이면 M1 또는 M0의 제한된 사용을 택한다. 근거: Goodarzi 등, https://doi.org/10.1016/j.jmrt.2024.06.198 ; Wieland 등, https://doi.org/10.1016/j.coisb.2021.03.005.

### 5.2 운영연구/경제학: 모델 이용과 모델 검증을 분리

Can, El-Rahhal, Schulz, Thiele, Krüger(2024), Procedia CIRP 121, 156–161, https://doi.org/10.1016/j.procir.2023.09.243 의 공작기계 연구는 양산 중 허용 공간을 단계적으로 확장하고 Bayesian optimization을 이용하는 접근을 제시한다(공개 초록 확인). Ding 등(2024)의 3D 프린팅 실험은 실제 측정 데이터로 다목적 최적화를 갱신하고 확인 실험을 사용한다. https://doi.org/10.1002/qre.3513. Li 등(2025/26)은 feasibility constraint 추정과 최적점 탐색의 통합을 제시했다. https://doi.org/10.1080/24725854.2025.2475505. 이들 연구는 S115의 물리 계수 자체를 제공하지 않는다.

[제안] 품질 조건을 만족하는 후보에 한하여 실험 시간 및 재료 비용을 줄인다.

$$
\min_{u\in D_p}\ C_{\rm time}(u)+C_{\rm energy}(u)+C_{\rm scrap}(u)
\quad\mathrm{s.t.}\quad U[g_j(u)]\le0\quad \forall j .
$$

각 C는 같은 화폐 단위/접합 시도. g_j는 안전·품질 제약의 부호화 잔차(예: N 또는 무차원 위험), U는 불확도를 고려한 보수적 상한으로 g와 같은 단위. 탐색 알고리즘이 추천하는 다음 실험은 검증된 안전 조건, 전문가 승인, 하드웨어 제한을 넘을 수 없다. 내부 모형의 예측 strength 최대화만으로 탐색하지 않는다. 과잉 강도보다 패드 무손상과 불량률을 제약으로 유지한다. 실험 최적화는 계수 식별 실험과 일부 공통 데이터를 사용해도 되지만 최종 blind validation 데이터는 사용하지 않는다.

단순 제어 정책 후보 [제안]: phase estimate가 접합 완료의 보수적 하한을 충족하고 pad/heel 손상 상한에 여유가 있으면 초음파 종료를 검토한다. 센서 이상/위험 조건은 차단하고, 미검증 구간의 폐루프 제어는 금지한다. 실제 bonder에서 종료 지연 및 feedback 안정성 검증: **not found**. 초기 phase 신호의 정보가 크다는 관측은 https://doi.org/10.1007/s40194-025-01959-x ; 적응 분할 근거는 https://doi.org/10.1007/s44245-026-00225-8. 이는 제어 가능성을 시사할 뿐 제품의 자동 제어를 검증한 결과가 아니다.

## 6. (e) 검증 사례 — 먼저 무엇을 할 수 있어야 하는지 정하고, 결과는 나중에 확인

### 6.1 의료기기 신뢰성 체계에서 전이할 것

FDA/CDRH, Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions (final, 2023-11-17), https://www.fda.gov/media/154985/download ; 발행자 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions. 원문 PDF pp.17, 24, 32의 페이지 이미지와 본문을 확인했다. 의사결정에 모델을 얼마나 의존하는지, 틀린 결정의 결과가 얼마나 중대한지에 따라 증거 목표를 정하고, 사전에 계획한 bench validation과 retrospective 자료를 구별한다. 비구속적 의료기기 지침이며 단독 통계/ML 모델은 지침 범위 밖이다. ASME V&V 40 발행자 범위: https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices.

[제안] 공통 물리 엔진에 아래 사용목적(COU)을 구분해 저장한다.

| COU | 허용하는 사용 | 요구 증거 |
|---|---|---|
| G: 게임/교육 및 정성 공정 반응 | 강도·수율의 시나리오 반응, 미검증 표기 | 단위·범위·재현성·정성 방향 |
| R: 연구 레시피 후보/실험 설계 | 같은 profile에서의 후보 우선순위 | 독립 계측, 식별성, held-out 하중 및 파단 검증, 불확도 |
| P: 실제 양산 합격/제어 | 합격 판정·자동 setpoint | 대상 장비·제품별 승인된 시험, 치명 불량 누락 한계, 범위 이탈 차단, 반복 로트, 지속 감시 |

위 등급은 내부 설계 제안이며 FDA의 인증 단계가 아니다. 현재 S115는 G/R 구조 선정 후보이고 P 사용 증거 없음. 수치 허용오차는 COU별로 다른 계약을 작성한다. 관련 근거: https://www.fda.gov/media/154985/download (§V–VI).

### 6.2 공개 재현과 신규 blind case 분리

**A: retrospective 파단 시험 adapter.** Sun 2023의 geometry와 시험 조건(§4.1)으로 파단시험 블록을 실행하여 pull group 평균 및 shear 예측 N, 가능하면 force–displacement 곡선을 비교한다. Table 5 값은 이미 보고서 작성 시 읽었으므로 이번 보고서의 진정한 held-out이 아니다. 시험 geometry의 미공개 치수와 재료 독립 계수 부족으로 실제 수치 예측은 **not performed**. 이 사례를 모델 calibration/verification of observation layer로 분류한다. Groth/Hempel의 사례는 downstream 손상 분리 모형의 별도 검증용이다. https://doi.org/10.3390/mi14091695 ; https://doi.org/10.1007/s11665-024-10313-z.

**B: 신규 이력 교환 held-out(사전 설계, 아직 미실행).** Fan 등의 25 µm Ag-Au-Pd, KAIJO FB-988/2835 LED 사례의 표 2를 참고하여 동일한 조성, pad stack, capillary, atmosphere, loop와 실제 온도를 갖는 단일 profile에서 시행할 수 있다. https://doi.org/10.3390/mi15121512. 대상 장비·재료의 실제 조건이 일치하지 않으면 Fan의 설정을 무단 복사하지 않고 자체 교정된 profile을 우선한다.

다음 입력 이력은 저자 논문의 실험값이 아니라 명시적으로 만든 검증 프로토콜이다. 본딩 contact 및 US-on 타이밍은 실제 장비에서 측정한다. nominal F_ref=0.70 N, dwell=8 ms, nominal US_ref=55 mW라는 문헌 setting을 후보 중심으로 삼되 실제 측정 진폭 A_ref [m]와 f_ref [Hz]를 먼저 교정한다. A_ref의 수치 및 온도, pad 적층은 아직 **not found**. 보정 DOE에서 안전하게 확인한 낮은/높은 두 진폭 A_L, A_H를 사용한다(예시 설정은 A_L=0.9 A_ref, A_H=1.1 A_ref, 둘 다 이미 승인된 D_p 안에 있을 때만). 불가능하면 동일한 설계 구조로 profile의 검증된 내부점을 정한다. 실제 배치가 승인되기 전에는 실행하지 않는다.

| 이력 | US-on 구간 | 힘 및 기타 입력 | 목적 |
|---|---|---|---|
| H0 기준 | 0–8 ms: A_ref | 실제 F_N(t) 및 T(t), f_ref, 동일 초기 상태 측정 | 외부 로트 중심 검증 |
| H1 low→high | 0–4 ms A_L, 4–8 ms A_H | H0와 동일 조건, 실제 상승/전이 파형 저장 | 이력에 따른 형성 후 손상 분리 |
| H2 high→low | 0–4 ms A_H, 4–8 ms A_L | H1과 동일 조건·전체 dwell | 에너지/시간 합만 사용하는 M0 또는 누적 모델의 반증 |
| H3 경계 재현 | 보정에서 확인된 D_p의 상한 인접 내측점, 실제 8 ms 또는 사전 승인된 dwell | 공정창 상한과 pad/heel 관측, 강제 손상 유발 금지 | 과잉 여기 근방의 예측 및 abstain 판단 |

F와 T, f의 허용 편차, 공구 상승 시간, 안전 경계는 장비 교정서로 사전 확정하고 기록한다. nominal amplitude의 시간 합이 H1/H2에서 같아도 실제 마찰 일률과 에너지가 같다고 가정하지 않는다. 계측된 전체 history로 예측하고 E_e, E_int를 각각 보고한다. 만약 순서 변화에 대해 M1이 같은 결과를 내놓는다면 데이터가 다른 결과를 보이는지 독립적으로 검사한다. M2의 손상 rate가 b 또는 q에 의존하는 구조는 순서 의존성을 표현할 수 있지만 실제 차이 존재 자체는 **not found**.

**분할/실행 [제안].** calibration은 별도 생산 로트와 중단 시편, 모형 선택은 별도의 validation lot, 최종 B는 그 어느 것에도 쓰지 않은 신규 로트 전체로 봉인한다. H1/H2는 training에서 제외하고, 낮은/높은 일정 진폭은 training에 포함할 수 있다. 각 레시피·로트 안에서 pull군, shear군, 단면 검사군을 무작위 배정하고 wire/패드 위치가 군 사이에 균형을 이루도록 한다. 독립 실험자가 recipe와 실제 입력 이력만 제공한 뒤 예측/모델 hash를 동결하고 결과를 공개한다. 로트 수와 반복 수는 예비 분산, 치명 불량 목표 및 최소 의미차로 결정한다. 공개 근거: FDA prospective bench test 구분 https://www.fda.gov/media/154985/download ; 생물학 식별성 https://doi.org/10.1016/j.coisb.2021.03.005 ; 무작위 검증의 비교 사례 https://doi.org/10.1007/s44245-026-00225-8.

### 6.3 오차 단위, 사전 허용치, 분모

각 시험 k에 대하여 관측 N 값 $y_i$, 예측 $\hat y_i$, 유효 시험 수 n이라 두고

$$
e_i=\hat y_i-y_i,\qquad {\rm Bias}=\frac1n\sum_i e_i,\quad
{\rm MAE}=\frac1n\sum_i|e_i|,\quad {\rm RMSE}=\sqrt{\frac1n\sum_i e_i^2}.
$$

모두 N(또는 mN로 변환). 강도 관측 예: 시험별 mean peak N, failure class, 실제 미접합률, 독립 pad 손상 단면 분율(면적 분모를 명시), H1-H2 강도차 N, 동역학 중단 시편의 면적 분율 오차(percentage point). 공정 변동과 계측오차, 계산오차를 구분한다. Stockemer 등 §3.4.3의 N 단위 회귀 측정 참고: https://doi.org/10.1007/s44245-026-00225-8.

$$
{\rm FN}_{\rm crit}=\frac{\#\{\text{실제 치명 결함이나 모델이 안전으로 판정}\}}{\#\{\text{실제 치명 결함}\}},
\qquad
{\rm coverage}=\frac{\#\{y_i\in [l_i,h_i]\}}{n}.
$$

두 비율은 무차원. 실제 치명결함 분모가 0이면 FN은 0이 아니라 평가 불가. 불량 도전군과 정상군의 정의를 먼저 봉인한다. 안전 판정과 unknown/abstain을 별도 분류하여 abstain으로 FN을 기계적으로 낮추는 조작을 막는다.

허용오차는 공개 결과를 본 후 선정하지 않는다. 사용 담당자가 실제 제품 최소 강도 $L_k$, 의사결정상 구별해야 하는 최소 차 $\Delta_k$ [N], 최대 허용 누락률 $p^*$, gauge expanded uncertainty $U_k$ [N]를 제공하고 승인한다. 예시 사전 규칙 [제안]: 두 후보 차이의 각 예측 절대오차를 $\Delta_k/2$보다 작게 배정하며, 오차 예산에서 수치 오차와 측정 불확도 guardband를 뺀 나머지를 모델에 할당한다. 이것은 보수적 삼각부등식에 따른 예산 규칙이지 모든 통계적 불확도에 선형합을 강제하는 표준이 아니다. 예를 들어 사용자가 $\Delta_k=20$ mN을 승인했다면 후보별 예산 10 mN 미만이라는 산술 예시가 가능하지만, 해당 수치가 실제 제품에서 승인된 것은 아니다. 측정 불확도 및 로트 변동을 고려한 사전 upper confidence bound가 오차 한도보다 낮아야 pass. pad 치명 손상의 false negative 한도도 별도로 만족해야 pass. 결과가 불충분하면 inconclusive. 실제 제품 허용오차, gauge 교정 및 안전 기준: **not found**. 근거: FDA 지침 §§V–VI https://www.fda.gov/media/154985/download ; gauge 및 기하 https://doi.org/10.3390/mi14091695.

독립 Bernoulli 실패 관측 n개에서 실패 0건인 경우 단측 1-α 정확 상한은 $p_U=1-\alpha^{1/n}$ (직접 유도: $(1-p_U)^n=\alpha$)이다. 95% 상한을 1% 이하로 하고 싶다면 독립 299건 이상 필요하다(수학 예시이며 제품 기준 아님). wafer/lot 내 상관이 있으면 각 bond를 독립으로 세어 이 보장을 주장하지 않는다. 로트 단위 변동을 반영한 설계 또는 별도 모델이 필요하다.

### 6.4 최근 통계적 예측구간 — conformal을 안전 보증과 혼동하지 말 것

Angelopoulos, Bates(2023), Foundations and Trends in Machine Learning 16(4), 494–591, https://doi.org/10.1561/2200000101. Split conformal의 표준 절차: calibration에서 $r_i=|y_i-\hat y_i|$ [N]를 만들고, $k=\lceil(n+1)(1-\alpha)\rceil$번째 작은 잔차 q [N]를 택한다(범위 초과이면 무한/유보). 예측구간은 $[\hat y-q,\hat y+q]$이다. 교환가능한 calibration–미래 관측 조건에서 주변적 coverage 보장이 성립한다. 모든 recipe 또는 각 결함 계층마다 동일한 조건부 보장이 생기는 것은 아니다.

Barber, Candès, Ramdas, Tibshirani(2023), Annals of Statistics 51(2), 816–845, https://doi.org/10.1214/23-AOS2276 은 exchangeability 위반과 분포 변화 하의 예측을 연구한다. [제안] calibration과 final validation을 따로 두고 lot/day/tool 계층 및 공정창 경계별 coverage를 보고한다. 분포가 변경된 신규 재료/장비에서 단순 구간을 안전 인증으로 사용하지 않는다. 가령 held-out H1/H2의 강도 예측구간이 넓어 안전을 판정할 수 없으면 불확실로 남긴다. S115에서 실측 예측구간 및 coverage 결과는 **not found / not performed**.

## 7. 공통 엔진 및 연구 라이브러리의 변경 계약

[제안] 물리 계층은 production event 안에서 substep으로 상태를 갱신하고, measurement adapter는 시험 프로토콜을 독립적으로 해석한다. 계측/검증 층은 물리 계수와 측정 정의를 독립적으로 유지한다. 다음 구조는 구현 계약 제안이며 현재 코드에 적용했다는 뜻이 아니다.

    profile:
      wire_pad_tool_machine_id:
      domain: measured_envelope_and_history
      surface_state_id:
      coefficient_records: measured | identified | assumed | unknown
    formation:
      model_candidate: M1_friction | M2_phase_hybrid | M0_RSM
      states: [b, d_interface, d_wire, d_pad, z, E, phase]
      inputs: actual_normal_force_N, tip_amplitude_m, tangential_force_N,
              frequency_Hz, temperature_K, time_s, surface_state
      timestep_policy: event_split_and_convergence
    observation:
      test_geometry_id:
      instrument_calibration_id:
      predicted: peak_force_N, failure_mode, force_displacement_curve,
                 join_failure, pad_damage, predictive_interval_N
    evidence:
      dataset_source_url:
      original_figure_or_table:
      group_or_lot_id:
      denominators:
      conflicts:
      uncertainty:
      validation_contract:
      use_context: G | R | P
      validity: unknown | calibrated | heldout_pass | heldout_fail | out_of_domain

다음 공정은 x를 복사해 쓰는 것이 아니라 물리적 의미가 일치하는 경우에만 명시적 interface에서 인계받고, 없는 coupling은 unknown으로 남긴다. 이 구조의 근거는 후속 공정 손상 https://doi.org/10.1007/s11665-024-10313-z ; 관측량 분리 https://doi.org/10.1007/s40194-025-01959-x ; 계수 식별성 https://doi.org/10.1016/j.coisb.2025.100546 ; 사용 목적 기반 판정 https://www.fda.gov/media/154985/download 이다.

## 8. 조사 결과의 한계 및 미확인 자료

| 요청된 근거 | 이번 조사에서 확인된 범위 |
|---|---|
| 같은 미세 와이어 profile에서 실제 F_N, F_T, A_tip, 주파수, dwell, pad/와이어 초기 상태 및 pull/shear의 전체 동기화 공개 데이터 | not found. Fan은 명목 설정 및 통계, Sun은 시험결과 중심. https://doi.org/10.3390/mi15121512 ; https://doi.org/10.3390/mi14091695 |
| 접합 형성·과잉 손상의 독립 계수와 소재별 운영 범위 | not found. Al/Cu 용접 단계 모델과 접착 계면 계수는 별도 프로파일. https://doi.org/10.1007/s40194-026-02502-2 ; https://doi.org/10.3390/ma17194880 |
| pull/shear 하중과 시편별 파단 위치, 교정 불확도가 모두 들어 있는 공개 raw data | not found. Sun Table 5 개별 shear, Table 4 그룹 pull, Figs. 7/11 파단 사진. Groth/Hempel 그룹 도표 및 failure mode. Fan Fig. 2 그룹 자료. 개별 코드와 교정 문서는 없음. https://doi.org/10.3390/mi14091695 ; https://doi.org/10.1007/s11665-024-10313-z ; https://doi.org/10.3390/mi15121512 |
| Sun의 시험 수 및 Fan의 파단 코드 모순 정오표 | not found. 값을 보정하지 않고 플래그. https://doi.org/10.3390/mi14091695 ; https://doi.org/10.3390/mi15121512 |
| 신호 변화점이 물리 단계에 대응한다는 미세 wire의 독립 검증 | not found. 판재 연구의 해당 setup 결과는 존재. https://doi.org/10.1007/s44245-026-00225-8 |
| 실제 blind H1/H2 결과, 공정창 안전 계약, 제품별 허용오차 | not found / not performed. §6은 사전 설계, 실제 측정과 피팅 및 코드 검증은 미수행. |

열람 제약: Springer의 Müller 2023/2025, Gester 2026, Stockemer 2026, Helfers 2026, Groth/Hempel 본문 HTML 및 FDA 원문 PDF를 열람했다. Li/Balle 2026은 직접 열람에서 초록·그림 목록·데이터 공개 방침만 제공됐다. MDPI/PMC 직접 재열람은 429/보안 확인, Elsevier 일부와 Taylor & Francis는 429/403으로 제한되어 공개 검색 색인에 나타난 원문 표/본문/초록 및 서지 정보를 사용했다. 신규 원시 신호의 다운로드·FEM·모델 fitting·실험·그림 정밀 디지타이징은 수행하지 않았다. 모든 인접 분야를 완전하게 망라한 체계적 문헌고찰은 아니다. 신규 선택은 자동차 센서, 전력반도체, 초음파 판재/전선, 접착 파괴, 식별성, 최적화와 위험 기반 V&V에 집중했다. 독립 데이터가 없으므로 추가 손상·형성항의 수치는 지정하지 않았다. 2021–2026년 논문은 온라인 및 권호 출판연도가 다른 경우 함께 표기했다.

## 9. 최종 매핑 — 이 시각이 우리 사례에 바꾸는 것 → 출처

| ID | 우리 사례에 바꾸는 것 | 채택 조건/출처 URL |
|---|---|---|
| A01 | 기존 friction growth에 단계 상태를 더하되 단일 기구 가설과 대안 모델 비교 | 구조 후보; 대안 계수 not found. https://doi.org/10.1007/s40194-026-02502-2 ; https://doi.org/10.1007/s44245-026-00225-8 |
| A02 | 장비 전기 지령, 실제 진동·하중, 접합면 성장 계측을 분리 | profile별 교정. https://doi.org/10.1007/s40194-022-01428-9 ; https://doi.org/10.1007/s40194-025-01959-x |
| A03 | 표면 오염·경도·로트 조건과 초기 상태를 기록 | 새로운 영역 자동 적용 금지. https://doi.org/10.1007/s44245-026-00291-y ; https://doi.org/10.3390/mi15121512 |
| A04 | pull/shear 파단 시험 adapter에 기하와 파괴 개시/에너지를 분리 | 금속 계수 독립 확인 전 보류. https://doi.org/10.1111/ffe.13636 ; https://doi.org/10.3390/ma17194880 ; https://doi.org/10.3390/mi14091695 |
| A05 | downstream 손상 상태와 시험 전 탈락 기록 | 굵은 와이어에서의 근거, 미세 볼 전이 검증 필요. https://doi.org/10.1007/s11665-024-10313-z ; https://doi.org/10.1007/s40194-026-02346-w |
| A06 | Sun Table 4/5, Fan Fig. 2, Groth/Hempel Figs. 4/6/8을 별도 공개 벤치마크 등록 | 원문 모순·결측·uncertainty 플래그; 형성 검증으로 과대 해석 금지. https://doi.org/10.3390/mi14091695 ; https://doi.org/10.3390/mi15121512 ; https://doi.org/10.1007/s11665-024-10313-z |
| A07 | 구조적/실용적 식별성 및 독립 측정/역추정 계수의 구분 | profile likelihood 및 중단 시험. https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1016/j.coisb.2025.100546 |
| A08 | 품질·결함 위험 제약을 먼저 정의하고 DOE 및 constrained BO로 실험 선택 | 실제 확인 실험; 안전영역 밖 추천 금지. https://doi.org/10.1016/j.jmrt.2024.06.198 ; https://doi.org/10.1002/qre.3513 ; https://doi.org/10.1080/24725854.2025.2475505 |
| A09 | 별도 로트의 blind 입력 이력 교환 시험 및 사전 허용오차, COU 등급 계약 | 실행 전 동결; 아직 결과 없음. https://www.fda.gov/media/154985/download ; https://doi.org/10.1007/s44245-026-00225-8 |
| A10 | 예측구간 및 분포 이동에 따른 유보, 치명 결함 누락의 별도 분모 | exchangeability 확인; 불확실하면 abstain. https://doi.org/10.1561/2200000101 ; https://doi.org/10.1214/23-AOS2276 |

