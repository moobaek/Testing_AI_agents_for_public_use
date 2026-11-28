---
id: M112-webgpt-adjacent
question_id: M112
domain: manufacturing-processes
source: webgpt-adjacent
title: 금속 열처리의 냉각 곡선과 경도
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — HEAT_TREATMENT 행의 공정 모델·실측 연결 한계
---
# M112 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M112 추가 연구 보고서 — 담금질 경도 축약 모델: 이웃 분야의 방법과 2021–2026년 동향

조사 기준일: 2026-11-29. 대상: TAKT 금속가공 및 공통 물리 엔진의 공정 라이브러리. 기존 일반 조사본 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M112/webgpt.md (master, blob f4cb70fe9792792302f08593d9a308e9d74385c4)를 GitHub 플러그인으로 읽었다. 기존 보고서의 열수지, Jominy 대응, JMAK–Scheil, KM, Maynier 경도식, S45C·1045·4140·4340·42CrMo4·41Cr4 실험 및 검증 제안을 다시 나열하는 대신, 새 근거가 바꾸는 설계 사항을 연구한다. 검색 범위는 자동차 열간 프레스 성형, 용접 열영향부, 제트 냉각·비등, 배터리 열관리, 적층제조, 통계적 역문제와 최적화·검증이다. 2021–2026년 자료를 우선하되 정의의 원전과 표준은 예외로 한다. 딥리서치 미사용. 논문 공개 본문·저자 기관 사본·발행기관 메타데이터를 구분했다. 일부 출판사 원문은 접근 제한(403/429), PDF 스크린샷은 cache miss로 실패했으므로 그림을 정밀 판독하거나 데이터를 내려받아 수치 재현했다고 주장하지 않는다. URL은 직접 확인한 원문 또는 공식 공개 페이지다.

## 0. 추가 연구의 결론

**추천: 온도·조직 상태를 보존하는 물리 코어는 유지하고, 그 위에 (i) 열경계 역추정의 식별 가능성 검사, (ii) 복합 냉각 이력용 재료 모델, (iii) 검증 범위별 선택 가능한 축약 모델과 실패 반환, (iv) 독립 시험에 근거한 품질·비용 제약을 추가한다.** 경도를 직접 회귀하는 단일 모델로 교체하는 것은 추천하지 않는다. 자동차 열간 프레스 성형의 22MnB5 실험에서는 복잡 냉각에 맞춘 모델이 표준 비등온 JMAK 및 K–V 모델보다 경도 MAE를 줄였다. 그러나 이것은 특정 소재·성형 경로에서의 비교이지 침지 담금질에 같은 계수를 사용할 근거가 아니다. Hart-Rawung et al. (2023), Journal of Materials Processing Technology 313, 117856, https://doi.org/10.1016/j.jmatprotec.2023.117856 .

| 이웃 분야 | 문제의 대응 관계 | 가져올 것 | 가져오면 안 되는 것 |
|---|---|---|---|
| 열간 프레스 성형 | 냉각 접촉 → 상변태 → 국소 경도 | 복합 냉각 경로, 변형 이력, 공간별 경도 검증 | 금형 접촉 h를 액체 욕에 대입 |
| 용접 HAZ | 조성 및 열 이력 → 변태 개시/종료 및 경도 | 변태 존재 여부와 개시점 분리, 로트/강종 외부검증 | 용접 가열 조건을 담금질 가열 조건과 동일시 |
| 제트 냉각·비등 | 측정된 내부 T → 표면 열유속 역추정 | 센서 전달함수, 독립 비변태 프로브, 고 Bi 한계해 | 초기 역추정 열유속 피크를 물리적 진실로 단정 |
| 배터리 열관리 | 발열 및 냉각 경계 → 분포 온도 | 공통 열망, 모델·물성·이산화·솔버 분리 | 전지 발열식 또는 전지 열물성 자체 |
| 적층제조 | 온도 이력 → 조직·성질 | 블라인드 제출, 데이터 계약, 관측량별 점수 | 용융·응고의 수치를 고상 변태의 수치로 전용 |
| 통계·ML·제어 | 제한된 실험에서 적합·검증·의사결정 | 그룹 홀드아웃, 민감도, 불확도, 안전 제약 | 무작위 시간점 분할, 모델 신뢰구간을 안전 보증으로 간주 |

표는 본 보고서의 전이 판단이다. 근거: https://doi.org/10.1016/j.jmatprotec.2023.117856 ; https://doi.org/10.1080/27660400.2022.2123262 ; https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 ; https://doi.org/10.5334/jors.309 ; https://www.nist.gov/ambench ; https://doi.org/10.1038/s41524-024-01316-4 ; https://doi.org/10.1016/j.jprocont.2025.103467 .

판정 용어: **확립** = 보존법칙 또는 명시된 시험/검증 원칙; **실무·연구 적용** = 조건을 명시하여 실험 혹은 모델에 사용한 방법; **조건부/논쟁** = 단순화 또는 타 공정 전이의 성능이 보장되지 않음; **제안** = TAKT에 맞춰 도출한 사양, 실행·합격 사실 아님. 확인되지 않은 수치나 자료는 not found. 기존 공통 엔진 설명에서 고체 열망은 이미 구현된 것으로 전제하되 이 보고서는 코드를 검토하거나 정확도를 인정한 것이 아니다. 적용하려는 부품은 균질 저합금/탄소강, 오스테나이트화 후 냉각, 템퍼링 이전으로 기본 한정한다. 특수강·침탄층·용접·성형·유도가열은 조건부 별도 어댑터다.

## 1. (a) 공정 경계: 다른 산업이 제안하는 입력과 관측량의 구분

### 1.1 재료와 설비의 이력은 분리하되 연결한다

용접 재료통합(PSPP: process–structure–property–performance) 관점은 공정 이력, 조직, 물성, 제품 성능을 각각 연결한다. Minamoto, Tsukamoto, Kasuya, Watanabe, Demura (2022), Science and Technology of Advanced Materials: Methods 2(1), 402–415, §1–2, https://doi.org/10.1080/27660400.2022.2123262 ; 공개 사본 https://mdr.nims.go.jp/datasets/c5548153-dfa1-475b-ab9a-aee2b691d3b0?locale=en . 이 구조를 옮기면 경도가 품질 판단의 유일한 상태도, 냉각계수 식별의 유일한 관측값도 아니게 된다.

| 계층 | 입력·관측·단위 | 이번 시각에서 추가할 계측/메타데이터 | 근거 URL |
|---|---|---|---|
| 소재 | 용강 ID, 성분 wt%, 오스테나이트 결정립, 이전 조직 | 조성 실측값/규격 상한/미측정을 명확히 구분, 가열 최고온도·가열속도 K/s·유지 s·변형 이력 | https://doi.org/10.1080/27660400.2022.2123262 ; https://doi.org/10.1016/j.jmatprotec.2023.117856 |
| 형상 | 치수 mm, 셀 체적 m³, 노출 면 m², 깊이 mm | 표면·모서리·상/하/측면 ID, 가공 및 산화층, 탈탄 제거 깊이, 압흔 좌표 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 |
| 액체 욕 | 온도 °C, 유체 ID, 농도, 유량 m³/s, 상대유속 m/s | 교반·노즐 배치·침지 방향·유량 배분·액면·배치 질량 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 |
| 금형(별도) | 접촉압 MPa, 금형 온도 °C, 접촉 시간 s | 코팅 질량 g/m², 표면 상태, 압력 상승 이력, 접촉 면별 금형 온도 | https://doi.org/10.1016/j.applthermaleng.2023.121604 ; https://doi.org/10.1080/08916152.2025.2578537 |
| 냉각 계측 | 열전대 T(t), s, °C | 샘플링 간격과 센서 응답시간 분리, 센서 설치 깊이 및 접촉저항, 교정 및 공통 시각 | https://doi.org/10.1016/j.ijheatmasstransfer.2021.122398 ; https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 |
| 상변태 | 팽창량, 조직분율, 변태 개시온도 °C | 독립 팽창계 경로와 성형/용접 조건 표시, 현미경 좌표와 측정법 | https://doi.org/10.1016/j.jmatprotec.2023.117856 |
| 경도 | HV(하중 명시), HRC, 깊이 mm | 절단/연마 후 표면 기준, 경도 시험 위치와 냉각 센서 위치의 대응, 반복·교정 불확도 분리 | https://store.astm.org/standards/e92 ; https://store.astm.org/standards/e18 ; https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 |
| 유틸리티 | 전력 kW, 냉각수 kg/s, 입출구 T, 유량 m³/s | 펌프·칠러 별 계측, 부품 간 공유설비 할당, 총 유량과 면별 유속 구분 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 ; https://docs.pybamm.org/en/v23.5_a/source/examples/notebooks/models/thermal-models.html |

표의 필드 및 측정 계약은 제안이다. 화학 조성 시험의 기준은 기존 보고서가 참조한 ASTM E415 https://store.astm.org/standards/e415 , 경도 시험은 E92/E18, 경화능은 A255 https://store.astm.org/standards/a255 를 유지한다. 표준 발행기관의 공개 설명 외 전문 요구조건과 유효 최신 판의 모든 세부 수치 검증은 not found. 금형과 액체 욕을 동일한 장비 유형으로 취급하지 않는다. 열수지 포트만 공통화한다.

### 1.2 유틸리티와 경도 사이를 관측 가능한 중간 상태로 연결한다

[제안/보존식 도출] 일정 질량·비열 가정의 측정 열량:
$$Q_w=\int_{t_0}^{t_f}\dot m_w c_{p,w}(T_{out}-T_{in})\,dt,\quad E_{elec}={1\over3600}\int_{t_0}^{t_f}P_{elec}(t)\,dt.$$
$\dot m_w$ kg/s, $c_{p,w}$ J/(kg·K), 온도차 K, 시간 s, $Q_w$ J, $P_{elec}$ kW, $E_{elec}$ kWh. 냉각기 제거열과 전력은 별도다. 배치당 에너지 $E_{\rm batch}/N_{\rm completed}$ [kWh/완료 부품]의 분모는 동일 배치 완료 부품 수이며, 불량품 처리 비용 포함 여부를 따로 지정한다. 펌프 동력의 액체 운동 및 열로의 분배는 계측이 필요하다. 장비 전력에서 경도를 바로 회귀하면 설비 상태 및 욕온도 교란에 취약할 수 있으므로 면별 경계 → 내부 열이력 → 조직 → 경도의 경로를 기본으로 한다. 이는 모델 설계 제안이며 보존식 및 열 경계 구조 근거: https://docs.pybamm.org/en/v23.5_a/source/examples/notebooks/models/thermal-models.html ; https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 .

Lee, Kaviany, Lee (2022)의 흐름 배치 비교에서 여러 제트의 높은 냉각 성능은 상대적으로 낮은 총 유량에서도 나타났다. 따라서 모든 설비에 통용되는 유량·펌프 kW → h → 경도 단일 보정계수: not found. https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 .

### 1.3 용접의 냉각 시간은 좋은 보조 지표지만 충분한 상태는 아니다

$t_{8/5}=t(500^\circ C)-t(800^\circ C)$ [s], $\bar v_{8/5}=300/t_{8/5}$ [K/s]. 각 온도의 하강 교차시각 정의와 위치를 명시한다. Sisodia, Śliwiński, Węglowski (온라인 2025-12-13, 권호 2026-02), Data in Brief 64, 112387은 고강도 용접 강재의 실제 열 이력 공개 자료다. https://doi.org/10.1016/j.dib.2025.112387 . 이 값은 냉각 성능을 비교하기 위한 공통 출력으로 적합하나, 동일한 $t_{8/5}$라도 그 구간 밖의 재가열, 등온 유지, 변형이 달라지는 경우에는 조직 동일성을 보장하지 않는다는 것이 모델 가정에 대한 논리적 귀결이다. 복합 경로에 대한 실험 비교 근거 https://doi.org/10.1016/j.jmatprotec.2023.117856 .

[제안] 수치 예가 아닌 반증 시험: A와 B의 800→500°C 통과 시간은 같게 하고, A는 이후 바로 실온으로 냉각, B는 베이나이트 변태 가능 온도에서 유지한 후 냉각한다. 단일 $t_{8/5}$-경도 모델은 둘에 같은 값을 내며 상태모델은 유지 중 조직을 갱신한다. 해당 두 경로가 실제 특정 용강에서 어느 정도 HV 차이를 보이는지에 대한 동일 조건 실측: not found. 따라서 재료별 팽창계 시험으로 검증한다.

## 2. (b) 인접 분야의 수학을 축약 모델에 연결

### 2.1 배터리 모델 라이브러리의 열 코어와 물리 상태

Sulzer, Marquis, Timms, Robinson, Chapman (2021), Journal of Open Research Software 9(1), 14, Python Battery Mathematical Modelling(P​​yBaMM)은 모델, 이산화, 풀이기를 분리한 라이브러리다. https://doi.org/10.5334/jors.309 ; https://github.com/pybamm-team/PyBaMM . 공식 문서는 평균 온도 모델, 두께 방향 1D, 면내 모델의 서로 다른 열 경계를 설명한다. https://docs.pybamm.org/en/v23.5_a/source/examples/notebooks/models/thermal-models.html .

[확립된 에너지 보존, 아래 식은 TAKT용 구현 제안] 체적열용량 $C_v=\rho c_p$ [J/(m³·K)], 셀 열용량 $C_i=C_v V_i$ [J/K], 연결 열전도도 $G_{ij}$ [W/K], 냉각 경계 $h_i$ [W/(m²·K)], 면적 $A_i$ [m²], $\dot q_i^{v}$ [W/m³]로 두면:
$$ C_i\dot T_i=\sum_jG_{ij}(T_j-T_i)-\sum_{b\in\partial i}A_b q''_b+V_i\dot q_i^v,\qquad q''_b=h_b(T_{s,b}-T_b).$$
$$ \dot q_i^v=\sum_m L_m^v\dot f_{m,i}.$$
$T_i$ °C 또는 K, $T_{s,b}$ 실제 면온도, $T_b$ 냉각 유체 온도, $L_m^v$ J/m³ 단위 전체 국소 체적분율당 변태 방출열, $f_{m,i}$ 0–1. 물성 및 열용량은 온도·조직의 함수, $G_{ij}$는 양수. 면온도와 셀 중심온도를 구분한다. 전지의 전기화학 발열을 강재 상변태 발열로 바꾸되 에너지 포트 정의만 재사용한다. 고체 열전도 및 상변태 결합 근거: 기존 보고서의 https://doi.org/10.2355/isijinternational.54.1396 ; 인접 구현 https://docs.pybamm.org/en/v23.5_a/source/examples/notebooks/models/thermal-models.html .

2노드 RC 축약 후보(제안):
$$
C_s\dot T_s=G_{cs}(T_c-T_s)-A h(T_s-T_b)+Q_s,\qquad
C_c\dot T_c=G_{cs}(T_s-T_c)+Q_c .
$$
$C_s,C_c$ J/K, $G_{cs}$ W/K, $Q_s,Q_c$ W(해당 영역 변태열), $T_s$ 표층 대표온도, $T_c$ 중심 대표온도. 실제 계면 온도는 표층 전도저항을 포함한 별도 면 계산으로 결정한다. $C_s+C_c$는 전체 열용량과 일치시킨다. 이 모델은 부품 전체의 단면 경도 분포를 보장하지 않는다. 반경별 경도 깊이가 필요하면 1D 이상으로 승격한다. 2노드의 범용 최적 분할 깊이·독립 검증오차: not found.

### 2.2 제트 비등의 고 Bi 해석해: 냉각 모델의 상한 시험

Lee et al. (2022), International Journal of Heat and Mass Transfer 189, 122702, §2.3, Eq.6–9는 강한 제트 냉각을 내부 전도 제한에 가까운 조건으로 비교했다. https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 ; 기관 공개 PDF https://htp.engin.umich.edu/wp-content/uploads/sites/119/2022/02/Jet-and-immersion-quench-boiling.pdf .

상수 열물성, 균일 초기온도, 반무한 고체 및 표면을 일정 욕온도로 고정한 이상 경계에서:
$$\alpha_{th}={k\over \rho c_p},\qquad
{T(x,t)-T_b\over T_0-T_b}=\operatorname{erf}\left({x\over 2\sqrt{\alpha_{th}t}}\right),\quad
q''_{\rm out}(t)={k(T_0-T_b)\over\sqrt{\pi\alpha_{th}t}}.$$
$\alpha_{th}$ m²/s, $k$ W/(m·K), $\rho$ kg/m³, $c_p$ J/(kg·K), $x$ m(표면으로부터 내부), $t$ s, $q''$ W/m². Biot 수 $Bi=hL/k$ 무차원이며 $L$은 이 비교의 고체 특성 길이(m). 해당 논문 Eq.6의 고 Bi 조건은 $Bi>10$이다. 이것은 집중 열용량($Bi$가 작을 때)의 반대 극한이다. 열 침투 길이 $\sqrt{\alpha_{th}t}$ [m]가 전체 두께나 모서리 거리와 비교 가능해지면 반무한 가정이 부적합하다(해석해의 경계조건에서 도출). 위 이상해는 초기 열유속이 특이하므로 첫 물리 스텝에서 실제 유속처럼 넣지 않는다. 필요하면 구간 평균 $\bar q''_{[0,\Delta t]}=2k(T_0-T_b)/\sqrt{\pi\alpha_{th}\Delta t}$를 해 검증용으로만 쓴다(적분 도출). 상변태 잠열, 유한 h, 실제 제트 불균일을 포함하면 이 해가 엄밀한 모든 경우의 상한이라는 보장은 없다.

전이: (1) 변태 없는 고체의 극한 해 시험으로 열 코어의 정확성 확인, (2) 빠른 냉각에서 센서 응답성의 독립 검토, (3) 단일 온도 대신 단면 모델 선택. 출처 위 Eq.6–9. 높은 Bi라고 곧바로 마르텐사이트 100%라는 보편식: not found.

### 2.3 역열전도와 제어의 시스템 식별: h(T)의 자유도를 제한

Gomez, Nieuwenhuizen, van der Geld, Kuerten, Bsibsi, van Esch (2022), International Journal of Heat and Mass Transfer 194, 122953, https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 ; https://research.tue.nl/en/publications/inaccuracies-in-the-inverse-heat-conduction-problem-solution-and-/ . 물 분사 급랭 가상실험에서 초기온도, 센서 접촉, 노이즈 처리가 역추정 결과에 주는 영향을 분석했다. 초기 내부 온도 오프셋은 $\pm1,\pm3$ °C 조건을 포함했고 Fig.11에서 초기 열유속 추정에 큰 영향을 보였다. 초반 비등곡선의 비물리적 피크를 실제 표면 현상과 동일시하지 말 것을 권고한다.

[제안] 물리 제약을 가진 저차원 역문제:
$$h(T_s,T_b,u,r;\theta)=\sum_{\ell=1}^p \exp(\theta_\ell)B_\ell(T_s,T_b,u,r)\ h_{\rm ref},\qquad
\widehat\theta=\arg\min_\theta\left\{\sum_{k,i}{(z_{ik}-\widehat z_{ik}(\theta))^2\over \sigma_{ik}^2}
+\lambda\|D\theta\|_2^2\right\}.$$
$h_{\rm ref}$ 기준 스케일 W/(m²·K), $B_\ell$ 비음수 무차원 기저(온도 구간, 유동조건, 면 역할 $r$에 따른), $\theta_\ell$ 무차원 로그 계수, $z_{ik}$ 센서 i의 시각 k 온도(°C), $\widehat z$ 센서 관측모델 예측, $\sigma_{ik}$ 온도 표준불확도 K, $D$ 무차원 차분 연산자, $\lambda$ 무차원 정규화 강도. 정규화는 유일한 물리계수를 보장하는 것이 아니라 자료가 구별하기 어려운 변화를 억제하는 선택이다. 비등 전환점은 반드시 매끈해야 하는 것이 아니므로 관측·독립 근거가 있는 전이를 억지로 평활화하지 않는다. $T_s-T_b$가 작으면 $q''/(T_s-T_b)$의 분모 문제를 피하려고 열유속 자체와 에너지 잔차를 검토한다. 식은 위 IHCP와 Idrees et al.의 regularization 사용에서 영감을 얻은 자체 설계이며 문헌의 최적화식을 그대로 복제한 것이 아니다. https://doi.org/10.1080/08916152.2025.2578537 .

Thermocouple response time estimation and temperature signal correction for an accurate heat flux calculation in inverse heat conduction problems (2022), IJHMT 185, 122398, https://doi.org/10.1016/j.ijheatmasstransfer.2021.122398 . 발행사 공개 설명은 빠른/느린 열전대의 비교 실험과 예제 MATLAB 코드를 안내한다. 공개 전문에서 저자 명단 및 코드를 본 조사에서 독립 확인: not found. 센서 모델 제안:
$$\tau_i {d\widehat z_i\over dt}=T(x_i,t)-\widehat z_i,\quad z_i=\widehat z_i+b_i+\epsilon_i.$$
$\tau_i$ s(독립 동특성 교정으로 얻는 시간상수), $x_i$ m, $b_i$ K 고정 바이어스, $\epsilon_i$ K 잡음. 노이즈가 있는 관측값을 미분해서 바로 표면 열유속으로 삼지 않고 센서 출력의 순방향 계산으로 적합한다.

식별성 점검(제안):
$$J_{(i,k),\ell}={1\over \sigma_{ik}}{\partial\widehat z_{ik}\over\partial\theta_\ell},\quad F=J^\top J,\quad \kappa={s_{\max}(J)\over s_{\min}(J)}.$$
$J,F,\kappa$는 위 정규화에서 무차원. $s$는 특이값. $s_{\min}=0$이면 무한대. 독립 가우시안 오차·국소 선형 근사에서 $F$는 정보행렬 후보이고, 센서 오차가 상관되면 $F=J_0^\top\Sigma^{-1}J_0$를 쓴다($J_0$는 비정규화 민감도, $\Sigma$ K²). 작은 특이값 방향에서 여러 h 곡선이 거의 동일 T를 낼 수 있다. 열전대 한 개에서 h, k, 비열, 잠열, 센서 지연을 동시에 결정하지 않는다. 서로 다른 깊이 센서와 독립 물성·센서 시험을 활용하고, 식별되지 않은 계수는 고정값이 아니라 범위로 남긴다. 실제 배치에 대한 임계 조건수, $\lambda$, h 기저 수의 보편값: not found. 민감도 접근 근거: Lee et al. §2.2 Eq.1–2 https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 ; 배터리의 파라미터 민감도 사례 Song & Choe (2022), Applied Energy 313권 여부 미확인, article 117920, https://doi.org/10.1016/j.apenergy.2021.117920 .

### 2.4 금형 담금질: 경계와 잠열을 동시에 구분

Singh, Bhattacharya, Butcher, Daun (2024), Applied Thermal Engineering 236(B), 121604, https://doi.org/10.1016/j.applthermaleng.2023.121604 . 열간 프레스에서 지연 센서 보정 후 평균 HTC가 31% 높아졌고, 소재 내부 온도를 균일하다고 가정할 때 평균 HTC가 최대 16% 과소평가될 수 있었다(해당 실험, 보편 오차가 아님). Singh (2023) Waterloo 학위논문 공개 설명은 접촉압, 코팅, 표면 거칠기와 순간 HTC를 연구한다. https://uwspace.uwaterloo.ca/items/3edea64b-8b8f-4dc4-b5e3-76cf48901b33 .

[제안] 공통 엔진에서 금형은 액체 욕 대신 두 고체의 열 포트를 연결한다:
$$q''_{\rm contact}=h_c(p,T_s,T_d,\zeta)(T_s-T_d),\quad
Q_{s\to d}=A_c q''_{\rm contact}.$$
$p$ Pa(문헌 값은 MPa에서 변환), $T_d$ 금형 계면온도 °C, $\zeta$ 코팅·표면·접촉상태의 벡터, $A_c$ m², $Q_{s\to d}$ W. 금형으로 들어가는 열과 소재에서 나가는 열의 부호는 반대. 접촉압·온도에 따른 계수와 접촉 영역을 명시한다. 금형 냉각 유로의 유틸리티는 별도 열망으로 연결한다. 두 고체의 내부 물성을 다루면서 계면에 임의 h를 추가하여 동일 저항을 중복 계산하지 않는다. 근거 https://doi.org/10.1080/08916152.2025.2578537 .

### 2.5 상변태: 단순 JMAK에서 복합 이력으로의 진전

Hart-Rawung, Buhl, Horn, Bambach, Merklein (2023), JMPT 313, 117856, https://doi.org/10.1016/j.jmatprotec.2023.117856 . 등온·선형·비선형 냉각 및 변형의 영향을 함께 모델링하는 unified JMAK를 제안했다. 등온 450–725°C, 연속 냉각률 5–40°C/s의 연구 조건이다. 단순 JMAK와 K–V 대비의 실험 결과는 §3에 정리했다. 일반 조사본의 기본 모델에 필요한 것은 이 논문의 계수 복사가 아니라 비선형 이력에 대한 모델 교체 가능성이다.

[제안] 공통 상태 인터페이스:
$$\mathbf f=(f_A,f_F,f_P,f_B,f_M),\quad f_j\ge0,\quad \sum_j f_j=1,$$
$$ \mathbf f_{n+1}=\Phi(\mathbf f_n,\mathbf w_n,T_n,T_{n+1},\Delta t,\mathbf c,d_\gamma,\epsilon_p),\quad \mathbf w_{n+1}=\Psi(\mathbf w_n,T_n,T_{n+1},\Delta t,\ldots).$$
$\mathbf f$ 체적분율(전체 국소 체적을 분모), $\mathbf w$ 잠복량·누적 변태량·최대 과냉도 등의 내부 기억, $\mathbf c$ 실측 성분 질량%, $d_\gamma$ 오스테나이트 결정립 크기 m, $\epsilon_p$ 소성변형률 무차원, $\Delta t$ s. 등온 JMAK의 기존 표현 $X=1-\exp(-b(T)t^{n(T)})$에서 $b$ s$^{-n}$, $X,n$ 무차원. 단조 무확산 변태의 기존 KM 표현 $\Delta f_M=f_A[1-\exp(-\alpha_M\Delta s)]$에서 $\Delta s$ 새로 도달한 과냉도 증가량 K, $\alpha_M$ K$^{-1}$. 자세한 가산법과 경쟁 변태는 기존 보고서를 유지한다. 원전 https://doi.org/10.1016/0001-6160(59)90170-1 ; 비교 실험 https://doi.org/10.1016/j.jmatprotec.2023.117856 .

등온 유지·변형·재가열이 있는 경우 기본 $\Phi$의 검증 범위를 확인하고 새로운 모델 ID로 분리한다. 가열 시 역변태 및 템퍼링을 단조 냉각 모델에 억지로 넣지 않는다. unified JMAK의 저자별 보정항 전체 및 TAKT 대상 강종의 독립 계수 범위: not found(공개 검색으로 확인한 실험 조건과 성능만 인용). 보정항을 추측해 구현하지 않는다.

### 2.6 용접 HAZ 재료정보학: CCT를 학습하는 방식

Minamoto et al. (2022) 위 논문은 임계 냉각률과 개시온도를 나누어 예측하고 중첩 교차검증을 사용한다. NRIM Atlas 자료의 디지타이징 및 검토, 누락 질소의 0 처리와 일부 저속 영역 보완은 본문의 데이터 처리 절에 명시돼 있다. 해당 논문은 경도 모델을 향후 통합 대상으로 명시하므로 이미 경도 예측까지 검증했다고 해석하지 않는다. https://doi.org/10.1080/27660400.2022.2123262 ; 정정 https://doi.org/10.1080/27660400.2022.2139396 .

Geng, Mao, Wu, Wang, Xue, Zhang, Ullah, Wang (2022), Journal of Materials Science & Technology 107, 207–215, https://doi.org/10.1016/j.jmst.2021.07.038 ; https://www.jmst.org/EN/10.1016/j.jmst.2021.07.038 . 용접 SH-CCT를 분류기·kNN·랜덤포레스트의 조합으로 예측하고, 조성·냉각시간에서 경도를 나타내는 기호회귀도 시도했다. 공개 초록에서 주장한 일부 높은 분류 정확도를 독립 신규 용강의 경도 정확도로 간주하지 않는다. 정확한 원회귀식 계수, 반복시험 원자료, 신규 소재 홀드아웃 성능: not found(본문 접근 제한).

[제안] 분리형 재료 어댑터의 수식:
$$p_j=P(\text{phase }j\text{ occurs}\mid\mathbf c,\eta,v),\quad
\widehat T_{s,j}=g_j(\mathbf c,\eta,v)\ \text{if within support}.$$
$\eta$ 초기 조직·가열 및 변형 이력, $v$ 명시한 평균 냉각속도 K/s, $p_j$ 0–1(상분율과 다름), $T_{s,j}$ °C. $g_j$는 변태 개시온도이며 관측 경도 또는 분율이 아니다. 분류 확률을 직접 조직분율로 사용하지 않는다. 측정된 TTT/CCT를 먼저 채택하고, 학습 모델은 보간이 필요한 재료 데이터의 후보 생성기로 사용한다. $H=H_{\rm phys}+\delta_H(\mathbf c,\eta,\mathbf f,\text{history})$ [HV, 같은 시험 하중]의 잔차 모델은 충분한 독립 자료가 생긴 뒤 검토한다. 물리 모델을 넘어서는 보정 폭은 교정 범위 안에서 제한하고, 경도 출력에 HRC와 HV를 혼합하지 않는다. 잔차 모델 학습·정확도: not found.

## 3. (c) 최근 실험 계수·성능과 운영 한계

아래 수치들은 서로 다른 관측 대상의 실험 결과다. 특히 W/m²와 W/(m²·K)는 구분하며 h와 열유속을 같은 수치로 복사하지 않는다.

| 연구/연도 | 관측값·조건 | 의미 및 제한 | 근거 URL |
|---|---|---|---|
| Lee, Kaviany, Lee (2022), IJHMT | 열유속 0.5–5 MW/m² 범위의 불확도 평가; 확장 상대 불확도 10–15%, Table 1; 강제 침지 유량 60/90/120 m³/h | 열유속 범위이지 h 범위 아님; 해당 장치 및 역추정 조건 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 |
| Gomez et al. (2022), IJHMT | 초기온도 오프셋 −3, −1, +1, +3°C를 시험한 가상 실험, Fig.11 | 실측 h의 보편 오차 범위가 아니라 역문제 민감도 시험 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 |
| Singh et al. (2024), Applied Thermal Engineering | 센서 지연 보정 시 평균 HTC +31%, 집중열 모델에서 최대 16% 과소평가 | Al-Si 코팅 22MnB5 접촉 금형, 욕 h와 전용 불가 | https://doi.org/10.1016/j.applthermaleng.2023.121604 |
| Idrees, He, Rigas, Brosius, Merklein, Rausch, Fröba (온라인 2025, 권호 2026), Experimental Heat Transfer 39(6), 551–571 | 150 g/m² Al-Si 코팅 22MnB5, insert 온도 700°C, 접촉압 1.0–18.7 MPa: 시간평균 HTC 3.0–6.0, 최대 HTC 8.1–9.5 kW/(m²·K) | Beck 역추정 방법의 결과. 주어진 조건의 금형 접촉 계수이며 침지/오일·제트 계수 아님 | https://doi.org/10.1080/08916152.2025.2578537 ; https://cris.fau.de/publications/353549389/ |
| Hart-Rawung et al. (2023), JMPT | 22MnB5, 등온 450–725°C, 5–40 K/s 연속 냉각 | 해당 실험 범위 밖의 JMAK 보정계수 전용 불가 | https://doi.org/10.1016/j.jmatprotec.2023.117856 |
| Minamoto et al. (2022), STAM Methods | Ac3 예측 Table 4: RMSE 27.0°C, MAE 21.2°C, $R^2=0.661$ | 변태 관련 온도 예측 오차이지 HV 오차가 아님; 질소 등 누락 입력 처리 주의 | https://doi.org/10.1080/27660400.2022.2123262 |

Idrees 연구의 보충자료와 모든 시간별 HTC 원표·계기 불확도는 본 조사에서 다운로드 검증하지 않았다: not found. 위 값은 초록 및 대학 기관 기록에서 확인한 값이다. 금형 접촉 사례는 공통 엔진의 금형 열망을 지원하지만, 새로운 강종이나 코팅·접촉압 범위 밖에서는 별도 식별과 검증이 필요하다.

### 3.1 경도 정확도: 복잡 이력에서 모델 선택이 달라진다

Hart-Rawung et al. (2023)의 축소 B-pillar 성형 검증은 아래 경도 MAE를 보고했다. 이 값은 논문 저자의 모델·시험 조건의 결과다. https://doi.org/10.1016/j.jmatprotec.2023.117856 .

| 모델 | 저자 보고 MAE [HV] | 평균 상대오차(저자 보고) |
|---|---:|---:|
| unified JMAK | 33.06 | 9% |
| 기존 non-isothermal JMAK | 43.92 | 13% |
| Kirkaldy–Venugopalan | 67.70 | 20% |

동일 MAE 비교에서 unified 모델의 감소율은 $(43.92-33.06)/43.92\approx24.7\%$, K–V 대비 약 $51.2\%$이다(표에서 계산, 신규 실험 아님). 원문의 등온 비교는 제안 모델 오차 2% 미만이라고 설명하고, 연속냉각 비교에서는 K–V의 최대오차 15%를 보고한다. 초록의 해당 변태오차의 정확한 표본수와 분모 재검증: not found. 경도 MAE를 해당 %와 직접 비교하지 않는다. 실제 비교 위치의 열 이력은 FEM 결과를 사용한 것이므로 측정된 국소 T를 넣는 독립 검증과도 다르다. Fig.32와 논문 §2 및 비교 결과 근거는 같은 DOI다.

[전이 판단] 기본 JMAK가 모든 침지 담금질에서 열등하다는 증거는 아니다. 복합 냉각/정체/변형 시 기본형을 도전 모델과 비교하도록 승격 규칙을 두어야 한다. 실측된 독립 데이터에서 더 복잡한 모델이 정해진 오차 개선과 실행시간 조건을 만족하지 못하면 단순 모델을 유지한다. TAKT에서 검증한 상대 MAE 감소율, 속도 향상률, 각 계수의 확률분포: not found.

### 3.2 운영 범위와 실패 반환

| 실패 원인 | 운영 범위 검사의 제안 | 모델 반환 | 근거 |
|---|---|---|---|
| 초기 비등·젖음의 비정상 | 초기 센서 응답과 시간 해상도 확인, 초기 역추정 구간의 데이터 품질 마스크 | heat_flux_unresolved, h 외삽 금지 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 |
| 열 경계의 공간 편차 | 상/하/측면·제트 충돌점의 면별 계측; 1D 대칭 가정 위반 확인 | face_network 또는 2D/3D 승격 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 |
| 복합 열 이력·변형 | 등온 유지, 재가열, 소성변형 및 초기 조직의 지원 여부 | 별도 재료 어댑터, 없으면 UNKNOWN | https://doi.org/10.1016/j.jmatprotec.2023.117856 |
| 소재 조성 미계측 | 실제 로트와 문헌 소재 조성·전처리 차이, 누락 성분 표시 | uncertainty 또는 UNKNOWN | https://doi.org/10.1080/27660400.2022.2123262 |
| 열전달 파라미터 식별 불능 | 민감도/특이값, 별도 온도 센서 잔차, 열수지 | 범위 예측 또는 재계측 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 |
| 모델 범위 이탈 | 강종·두께·욕·경로·측정 위치별 검증 좌표 | OUT_OF_DOMAIN | https://standards.nasa.gov/node/263 ; https://doi.org/10.1038/s41524-024-01316-4 |

이 상태값 이름은 구현 제안이다. 모든 형상에 통용되는 최대 허용 두께, h(T)의 보편 범위, 강종 독립 JMAK/KM 계수 범위, 안전한 냉각속도 또는 균열 없는 경도 상한: not found. 기존 보고서의 계수는 각각 측정 조건이 있는 근거 카드로 유지한다. 위 표의 최신 수치를 그 범위에 덧붙이는 방식으로 관리한다.

## 4. (d) 새 공개 자료: 실제 냉각 이력과 경도의 짝

### 4.1 A1 — SNCM439: 4종 냉각 방식의 국소 온도 이력과 깊이별 경도 (가장 직접적인 추가 후보)

Sang Gun Lee, Massoud Kaviany, Jungho Lee (2022), International Journal of Heat and Mass Transfer 189, 122702, Role of quenching method on cooling rate and microstructure of steels: Variations in coolant and its flow arrangement. https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 ; 공개 PDF https://htp.engin.umich.edu/wp-content/uploads/sites/119/2022/02/Jet-and-immersion-quench-boiling.pdf .

| 위치 | 제공 정보 | 용도/한계 |
|---|---|---|
| Fig.2, Fig.3, §2.1 | 변 길이 60 mm 큐브, SUS310S 비변태 열프로브와 SNCM439 소재, 센서 구멍·면 배치, 물/오일/강제침지/여러 제트 | CAD 및 경계 매핑; 서로 다른 소재 데이터 분리 |
| Eq.3, Table 1, §2.2 | 열유속으로부터 h 산출 및 계측/물성 불확도 | 열 경계 식별의 근거 |
| Fig.6–14 | SUS310S 열 이력/열유속 비교, 고 Bi 해 비교 | 비변태 열 검증; SNCM439 경도 정답으로 사용 금지 |
| Fig.15, p.16 | SNCM439의 표면 아래 1 mm 온도 이력: 상/측/하면, 4가지 냉각법 | 열 이력 시험; 중심 실측으로 오인 금지 |
| Fig.16, p.16 | 냉각법별 SNCM439 SEM 조직 | 경도와 별도 조직 검증 |
| Fig.17(a), p.17 | SNCM439의 표면부터 깊이 방향 HV 프로파일(저자 본문: 여러 제트 표면 690 HV, 오일 563 HV) | 경도 검증 후보; 탈탄층 약 200 μm 제거 후의 기준면 주의 |

Table 1은 측정온도 변동 ±5°C, 열전도율 불확도 10%, 비열 4.8%, 추정 열유속의 상대 확장 불확도 10–15%를 보고한다. §2.1은 K형 열전대의 백금저항온도계 교정 및 10 samples/s를 기술한다. 교정에 관한 0.1°C와 실제 계측 변동 ±5°C는 동일한 불확도 항이 아니다. 경도 하중·원시 반복값·경도기 교정 성적 및 전체 센서/압흔 동일 ID 매핑: not found. 자료는 표 및 그림 형태로 공개 접근 가능하나 원시 CSV 다운로드: not found. PDF 텍스트, 그림 캡션 및 서술 수치를 읽었고 스크린샷 요청 실패로 곡선 자체의 수치 디지타이징은 미실행.

실제 열 이력을 가진 SNCM439와 비변태 프로브로 h를 식별하는 SUS310S를 구분할 수 있다는 점이 추가 가치다. 소재와 냉각법이 같다고 센서와 경도 위치가 같은 것도 아니다. Fig.15의 1 mm 이력을 Fig.17의 x=0 표면 또는 중심 이력으로 대체하면 오류다. 변태·탈탄 영향 및 좌표 보정의 독립 근거가 필요하다. 원문 DOI 및 PDF 위와 같음.

### 4.2 A2 — 22MnB5 열간 프레스: 선형·등온·비선형 이력

Hart-Rawung et al. (2023), https://doi.org/10.1016/j.jmatprotec.2023.117856 ; https://www.sciencedirect.com/science/article/pii/S0924013623000018 . §2.1.1, Table 1, Fig.2–4: 1.5 mm 시편, DIL805 A/D/T 팽창계, Ar 냉각 및 시편 중앙 S형 열전대. 명목 열처리 950°C, 5 K/s 가열, 300 s 유지 후 30 K/s로 800°C까지 냉각, 변형을 거친 뒤 등온 시험에서는 50 K/s로 유지온도까지 냉각 후 200 s 유지한다. Table 1은 최대 성분 wt% (예 C 0.25, Mn 1.35, B 0.004)이지 실제 로트 분석값이 아니다. Fig.30은 부분 열간 프레스 부품 단면(전개 위치)의 HV0.2 분포, Fig.32(a)는 FEM 열 이력, Fig.32(b)는 경도 비교를 제시한다. 냉각 영역과 가열 영역의 국소 조직 및 경도 차이가 존재한다.

장점: 통상적 연속 냉각뿐 아니라 등온 및 복잡한 실제 제조 경로의 검증 후보. 제약: 부품 위치별 Fig.32(a)는 직접 계측 온도가 아니고 수치해석 결과. 저자가 원데이터는 요청 시 제공한다고 명시. 공개 시계열 CSV, 개별 압흔·경도기 불확도, 실측 국소 열 이력과 단면 경도의 완전한 짝: not found. 출판사 색인에서 해당 섹션과 그림 설명을 열람했으나 직접 open은 403으로 제한됐다. 수치 디지타이징은 하지 않았다. 침지욕 모델의 h를 교정하는 데이터가 아니라 재료 경로 모델의 추가 스트레스 시험으로 채택한다.

### 4.3 A3 — 두 온도 금형의 경도 표: 22MnB5와 20MnAl

Votava, Jirková, Kučerová, Jeníček et al. (2023), Materials 16(1), 442, Study of Transition Areas in Press-Hardened Steels in a Combined Tool for Hot and Cold Forming, https://doi.org/10.3390/ma16010442 ; https://www.mdpi.com/1996-1944/16/1/442 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9821929/ .

Table 2의 두 소재 공통 조건: 950°C 가열, 15 min 유지, 금형 가열부 약 425°C·냉각부 약 20°C, 금형 체류 10/70/140/210/900 s. Table 3의 일부 22MnB5 경도 HV10을 비교(표기된 ±는 원문의 보고 산포이며 계기 확장 불확도로 간주하지 않음):

| 체류 s | 냉각부 C [HV10] | 전이부 T [HV10] | 가열부 H [HV10] |
|---:|---:|---:|---:|
| 10 | 469 ± 7 | 254 ± 2 | 216 ± 4 |
| 140 | 420 ± 3 | 342 ± 8 | 259 ± 4 |
| 900 | 453 ± 1 | 245 ± 2 | 219 ± 2 |

원자료 위치: Table 2–4, Fig.5(양쪽 열 곡선 및 형상), Fig.6–7(22MnB5 조직), Fig.13(20MnAl 전이영역 경도 분포). 해당 표는 실제 측정값이며 부품 두께 방향의 모든 경도를 의미하지 않는다. Table 3의 ± 정의 및 반복수·좌표별 실제 냉각 시계열·교정 불확도 전문 재검증: not found. Fig.5의 캡션은 heating curves로 표시되므로 완전한 냉각 곡선으로 오인하지 않는다. 자료는 출판사 검색 색인에서 표를 확인했으나 직접 열람이 429 및 PMC 브라우저 확인에 막혔다. 따라서 독립 경도 관측식의 조건부 시험에만 사용. 위 DOI.

### 4.4 A4 — 용접 실제 온도 시계열 공개 ZIP (2025–2026)

Sisodia, Śliwiński, Węglowski (2025), Mendeley Data v1, https://doi.org/10.17632/c7d9mt9h9x.1 ; https://data.mendeley.com/datasets/c7d9mt9h9x/1 . 데이터 논문은 Data in Brief 64 (2026), 112387, https://doi.org/10.1016/j.dib.2025.112387 . 파일 EBW_ThermalCycle_CoolingTime_Data_HSSS.zip (공개 페이지 표기 360 KB). S690QL/S960QL/S1300QL 전자빔 용접, K형 열전대·MGC Plus AB22A, 용접 중앙선에서 1.55/2 mm 위치, 일반 및 빔 진동 조건. 저장소 설명은 $t_{8/5}$ 1.24–2.24 s를 보고한다. CC BY 4.0. ZIP 실제 내용을 직접 내려받아 검증하지 않았다.

용도: 열이력 파서, 시간 단위, 교차시각 검증, 시간 하위스텝 시험. 냉각욕은 없는 용접 시험으로 h(T)나 SNCM439 경도에 전용할 수 없다. 짝지어진 단면 경도 원시표, 경도기 및 열전대의 수치 불확도: not found. 이 경우 온도 기반 검증만 허용하고 경도까지 맞혔다고 판정하지 않는다.

### 4.5 A5 — NIMS 용접 CCT와 자료 권리

NIMS/JST CCT Diagram Database(CCTD) https://weldcct.nims.go.jp/en/ 는 용접 열영향부 경도 및 조직과 용접 조건 검토 목적의 자료를 제공한다. 등록·이용신청 필요 및 대량수집/스크래핑 금지를 명시한다. 데이터가 웹에 보인다고 대량 추출·재배포 가능한 것으로 취급하지 않는다. 자료의 특정 로트 원시 팽창곡선 및 합법적인 대량 다운로드 권한: not found. Minamoto 논문의 공개 사본과 정정 문서는 모델 구조 검토에만 쓴다. https://mdr.nims.go.jp/datasets/c5548153-dfa1-475b-ab9a-aee2b691d3b0?locale=en ; https://doi.org/10.1080/27660400.2022.2139396 .

### 4.6 데이터 채택 판단

| 자료 | 실제 T(t) | 경도/조직 | 계기 불확도 | 분류 |
|---|---|---|---|---|
| A1 SNCM439/SUS310S | Fig.15 및 열 프로브 그림 | Fig.17 깊이별 HV, Fig.16 조직 | 열·열유속 일부 Table 1, 경도 not found | 결합 검증 후보, 좌표와 시험 매칭 선행 |
| A2 22MnB5 | 팽창계 명목 경로 Fig.3; 부품 FEM 이력 Fig.32 | Fig.30/32 | not found | 재료 모델 도전 검증 |
| A3 22MnB5/20MnAl | 금형 온도·체류시간; 실측 냉각 원표 not found | Table 3/4, Fig.13 | 표의 ± 외 not found | 국소 경도 조건 검증 |
| A4 전자빔 용접 | 공개 ZIP 안내 | 경도 원표 not found | not found | 온도 파서·교차시각 검증 |
| A5 NIMS CCT | CCT 도표 제공(접근 조건 존재) | 자료 설명의 예측 목적 | not found | 재료 근거 후보, 권리 확인 |

근거는 A1–A5의 원문 URL. 동일 부품 ID를 가진 시간별 원시 온도, 실제 용강 조성, 정확한 욕 설정, 단면 HV 원시 반복 및 독립 계기 불확도가 모두 포함된 즉시 실행 가능한 공개 CSV 벤치마크: not found. 그래프 수치 판독을 원자료로 표기하지 않는다.

## 5. (e) 통계와 적층제조의 사전 검증 관행을 이식

### 5.1 NIST AM Bench: 답을 가린 상태로 결과를 제출

NIST AM Bench 공식 2022 문제 정의 https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems , 답안·측정 자료 https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results . 2022-01은 IN718 적층물의 냉각률, 용융 관련 시간, 조직·응력 등을 서로 다른 관측량으로 다룬다. 특정 픽셀·층, 처리 알고리즘, 방사율 가정, 온도 교차점 및 결측값 처리 등을 정의한다. 2025 문제는 2025-08-29 제출 마감과 지정 결과 템플릿을 제공했다. https://www.nist.gov/ambench/am-bench-2025-measurements-and-challenge-problems . 데이터 참조 안내(2026-11-06 갱신) https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance . 실제 블라인드 문제를 운영한다는 점을 https://www.nist.gov/ambench 에서 확인했다. IN718 용융 냉각률 수치나 방사율 자체를 강재 담금질에 옮기지 않는다.

[제안] TAKT 데이터 공개의 두 단계:
1. 입력 봉투: case_id, heat_id, batch_id, 좌표·단위, 실제 조성, 열처리, 형상, 경계·계측법, 훈련용 별도 데이터, 출력 정의와 템플릿, 허용오차 산정 규칙. 답 경도 및 테스트 조직 제외.
2. 제출 봉투: 코드·계수 해시, 설정, 예측값, 범위 판정, 불확도, 수치 수렴, 계산시간, 예측 파일 해시. 제출 후 독립 평가자가 관측값 공개. 이후 수정 모델은 새 버전·새 홀드아웃으로 평가한다.

### 5.2 새 홀드아웃 계획 H-A: SNCM439 냉각법 단위 외부 검증

아래는 A1의 출판된 조건을 이용한 **사전등록 후보**이며 실제 블라인드 시험이 아니다. 본 보고서 작성자는 출판 결과 일부를 이미 보았고 따라서 숫자를 숨긴 새로운 독립 실행을 하지 않았다. 독립 담당자가 원자료를 확보해 다음 계약을 잠가야 한다.

| 항목 | 지정 |
|---|---|
| 시험 대상을 가리는 단위 | SNCM439 60 mm 큐브의 오일 침지 조건 전체를 하나의 그룹으로 지정; 물·강제침지·제트의 데이터 및 별도의 소재 계수로 모델을 개발 |
| 열 경계 입력 | 오일의 실제 온도, 교반/침지 조건, 시작온도 이력; 논문 명목 초기 900°C, Eq.3의 냉각제 기준 20°C를 시험 자료의 실제 값과 대조 후 확정. 욕 조건이 일치하는 SUS310S 오일 데이터를 별도 교정 입력으로 사용 가능 |
| 재료 입력 | 실제 SNCM439 로트 조성 및 독립 CCT/TTT/물성, 초기 조직. 공개 완전한 로트 정보: not found, 확보 전 PENDING |
| 열 예측 | 상·측·하면 표면 아래 1 mm의 $T_i(t)$; Fig.15(b)와 동일 위치/시각. 추정 h에는 동일 오일 SNCM439 테스트 곡선을 쓰지 않음 |
| 경도 예측 | Fig.17(a)의 오일 조건 깊이별 HV, 정확한 압흔 하중·면·표면 기준을 확인하여 좌표 정렬. 계측 불확도·반복값 not found이므로 최종 합격 판정 PENDING |
| 예측 이력 | 입력 $T_b(t)$, 유동 경계, 초기 $T(\mathbf x)$, 초기 $\mathbf f$, 시간 스텝, 센서 모델; 별도 재료 단독 경로는 Fig.15(b)의 독립 측정 이력을 입력하되 시험 경도는 봉인 |
| 검증 분리 | 다른 소재 SUS310S의 열경계 전용 정확도를 별도 확인. SNCM439의 h와 경도 계수를 Fig.17 오일 답에 동시 적합 금지 |
| 데이터 근거 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 ; https://htp.engin.umich.edu/wp-content/uploads/sites/119/2022/02/Jet-and-immersion-quench-boiling.pdf |

Fig.15(b)의 1 mm 이력만으로 다른 깊이 전부의 경도를 계산할 수 없다. 특히 1 mm 경도 관측점이 일치하는지 불명확하면 재료 단독 시험도 PENDING. Fig.17의 오일 곡선 전체를 예측하는 결합 시험은 면별 열모델이 필요하다. 각 냉각법의 단면 경도와 초기상태를 정확히 연결할 수 없다면 논문 그림 기반 회귀 비교로만 분류하고 독립 합격은 보류. 예측·잔차 실측: not found.

### 5.3 H-B: 새로운 22MnB5 복합 이력 검증

A2의 열간 프레스 팽창계 경로를 별도 어댑터 단독 평가에 사용. 예시 홀드아웃 후보로 동일 소재의 등온 유지 조건 하나를 통째로 선택한다. 명목 입력을 950°C/300 s 유지 → 30 K/s로 800°C → 기록된 변형 → 50 K/s로 $T_i$까지 냉각 → 200 s 유지 → 실제 최종 냉각 이력으로 정의한다. $T_i$와 변형 이력은 논문 Fig.3–4의 실제 시험 케이스 중 하나(450–725°C 등온 시험 범위 내)를 데이터 담당자가 고정한다. 공개 자료에서 개별 조건별 실측 시계열·경도 원표 쌍: not found. 따라서 본 단계는 입력 원표 확보 전 PENDING이며 명목 온도와 실제 온도를 동일시하지 않는다. 예측 관측량: 동일 위치의 HV 및 팽창곡선으로 산출한 상분율. 근거 https://doi.org/10.1016/j.jmatprotec.2023.117856 .

더 강한 시험은 다른 금형 온도/접촉압으로 만들어진 새로운 부품을 통째로 봉인한 뒤, 실제 국소 열 이력과 경도 횡단면을 계측하는 것이다. 22MnB5 금형계수의 참고 범위는 Idrees et al. https://doi.org/10.1080/08916152.2025.2578537 이지만, 정확한 새로운 금형과 코팅에서 재교정해야 한다. 실측 및 제품별 허용오차: not found.

### 5.4 예측오차, 계측 불확도와 용도에 맞춘 tolerance

관측량별 단위를 분리한다. 시간은 실제 시간축에 정렬하여 미리 정한 관측점 수 $N_T$, 깊이별 경도는 동일 시험 하중·좌표의 유효 관측점 수 $N_H$:
$$
{\rm RMSE}_T=\sqrt{{1\over N_T}\sum_{i=1}^{N_T}(\hat T_i-T_i)^2}\ [K],\quad
{\rm MAE}_H={1\over N_H}\sum_{i=1}^{N_H}|\hat H_i-H_i|\ [HV].
$$
$$
e_{8/5}=\widehat t_{8/5}-t_{8/5}\ [s],\quad
E_{\max,H}=\max_i|\hat H_i-H_i|\ [HV],\quad
e_{d}=\hat d_H-d_H\ [mm].
$$
$H_i$는 같은 HV 하중(예 HV10)으로 측정된 경도, $d_H$는 제품이 정한 최소 경도 기준을 만족하는 연속 깊이. 오류 단위가 다르므로 하나의 RMSE로 섞지 않는다. 전체 시편/배치별 MAE도 산출한다. 그림에서 얻은 픽셀 수는 독립 반복 시험 수가 아니다. 합격률의 분모는 사전에 정한 유효 부품 수이며 예측 불가능한 부품은 합격에서 제외하고 별도 분모와 건수를 공개한다.

NASA-STD-7009B(2024-03-05)의 공식 설명은 프로젝트에 맞는 acceptance criteria 및 모델 신뢰성의 수명주기 관리를 요구한다. https://standards.nasa.gov/node/263 . NASA 표준을 적용받는 제품이란 주장이 아니라 검증 방법의 전이이다. 기존 보고서의 NIST TN1297 결합·확장 불확도 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty 를 유지한다.

[제안] 허용오차를 정하는 순서:
- 제품 도면 또는 공정 사용 목적에서 최소 경도 $H_{\min}$, 최대/최소 경화깊이 및 의사결정 경계(재작업/폐기/합격)를 먼저 고정한다. 이 값들은 사용자 승인 전 not found.
- 별도 반복 시편·기준블록·열전대 교정에서 관측 불확도 $u_{\rm obs}$를 결정. 모델 입력의 불확도 $u_{\rm input}$, 수치 적분 오차 $E_{\rm num}$ 및 독립 비교 오차를 기록한다.
- 독립 표준불확도와 공분산을 포함한 비교 불확도를 산정한다. 독립인 경우 예로 $U_{\rm compare}=k_c\sqrt{u_{\rm obs}^2+u_{\rm input}^2}$ [HV]; $k_c$는 coverage factor, 근사 적용 조건 명시. 모형 형식 자체의 오차와 이 항을 구분.
- 사전 허용 예측오차 $B_H$ [HV]는 공정 의사결정에서 허용할 최대 오판 위험에 맞춰 설정. 예비 연구용 목표로 기존 보고서와 같은 30 HV 또는 별도의 3 HRC를 고려할 수 있으나 표준이나 실험값이 아니고 서로 변환하지 않는다. 본 시험에서는 승인된 $B_H$가 없으므로 자동 합격 금지.
- 예시 보수적 규칙 $E_{\max,H}+U_{\rm compare}+E_{\rm num}\le B_H$. 여러 위치의 U가 다르면 위치별 부등식을 적용한다. 이는 설계 제안이지 NASA 표준의 공식 수식이 아니다. 불확도가 커서 판정 못 하면 INCONCLUSIVE. 데이터 누락은 PENDING, 범위 밖은 OUT_OF_DOMAIN, 실제 기준 초과는 FAIL로 구분.

공장 의사결정에 필요한 $B_H$, $B_T$, $B_d$의 보편값: not found. 22MnB5 모델의 저자 보고 MAE 33.06을 우리 합격선으로 역으로 선정하지 않는다. 근거 https://doi.org/10.1016/j.jmatprotec.2023.117856 ; https://standards.nasa.gov/node/263 .

## 6. ML·통계·운영연구: 예측 성능을 공정 선택으로 연결하는 최근 동향

### 6.1 중첩 검증 및 OOD(분포 밖) 검증

Omee, Fu, Dong, Hu, Hu (2024), npj Computational Materials 10, 144, https://doi.org/10.1038/s41524-024-01316-4 . 재료 데이터의 무작위 분할은 중복·유사 사례 때문에 성능을 높게 평가할 수 있고, OOD 테스트에서 그래프 신경망의 성능 저하를 확인했다. 이 연구의 대상은 구조 기반 재료 물성 예측으로 담금질의 동일한 정량 오차를 제시하지 않는다. Minamoto et al.의 이중 교차검증은 적은 자료에서 하이퍼파라미터 선정과 외부 평가를 분리하는 직접 이웃 사례다. https://doi.org/10.1080/27660400.2022.2123262 .

[제안] 검증 그룹 $g=(heat\_id,batch\_id,geometry\_id,quench\_condition)$에서 의도한 일반화 질문에 따라 외부 분할 키를 선택한다.

| 질문 | 홀드아웃 기준 | 피팅에 금지할 정보 |
|---|---|---|
| 같은 로트 새 부품 | 전체 부품/배치 | 그 부품의 모든 시간·깊이·경도 |
| 다른 두께 | 두께/형상 전체 그룹 | 해당 형상의 온도 곡선과 경도 |
| 다른 냉각법 | 냉각법 전체 | 해당 소재의 해당 냉각법 경도/열곡선 |
| 다른 로트·강종 | 용강 로트 또는 강종 | 해당 로트의 CCT, 경도 등 목표 정보; 독립 측정 성분은 허용 입력으로 명시 |
| 다른 공정(금형→침지) | 공정 어댑터 종류 | 이웃 공정 계수를 동일 계수로 전용하지 않음 |

동일 로트 보간과 신강종 외삽을 한 평균점수로 합치지 않는다. 외부 그룹을 평가하는 동안 내부 그룹 CV로만 모델·정규화 강도를 선택한다. 모든 분할은 근거 ID와 원본 해시로 저장한다. 공통 엔진에서 현재 데이터가 이 수준의 일반화에 충분한지: not found.

### 6.2 예측구간 및 분포 변화 대응

Gibbs & Candès (2024), Journal of Machine Learning Research 25, 1–36, Conformal Inference for Online Prediction with Arbitrary Distribution Shifts, https://www.jmlr.org/papers/volume25/22-1218/22-1218.pdf 는 시간에 따라 변하는 분포에서 온라인 예측구간을 갱신하는 방법을 연구한다. 이 연구의 온라인 성능 보장은 임의 개별 신강종의 조건부 경도 정확도 보장과 다르다. 이 보고서에서 원문 전문·해당 정리의 모든 조건 검증은 not found(검색된 초록과 발행 메타데이터 수준).

[제안/기본 split-conformal 구성] 학습과 분리된 교정용 독립 부품 $g=1,\dots,m$에서 $s_g=\max_{x\in\mathcal X_g}|H_g(x)-\hat H_g(x)|$ [동일 척도의 HV]를 구한다. $m$은 교정 부품 수이지 시간점 수가 아니다. 정해진 위치집합 $\mathcal X$에서 허용 미포함 확률 $\alpha$를 사전 선정하고, $s_g$를 정렬하여 $q=s_{(\lceil(m+1)(1-\alpha)\rceil)}$를 선택한다(인덱스가 m을 넘으면 무한대 또는 불충분으로 반환). 예측구간은 $[\hat H(x)-q,\hat H(x)+q]$. 부품 그룹이 교환 가능할 때의 그룹 최대잔차 기반 주변적 포함을 목표로 한다. 동일 용강에서 상관된 다수 부품은 로트 수준으로 묶거나 교환가능성을 별도 검토한다. 신규 소재, 욕 노화, 센서 드리프트를 겪는 경우 교환 가능성이 깨질 수 있다. 데이터 없이 확률구간을 보증하지 않는다. 온라인 변화 대응의 참고 출처는 위 JMLR 논문이며 이 split-conformal 식 자체의 원전은 Vovk, Gammerman, Shafer (2005), Algorithmic Learning in a Random World, Springer, https://doi.org/10.1007/b106715 (이번 연구에서 전체 책 전문 검증 not found).

### 6.3 PINN·축약 대리 모델의 자리

Krishnapriyan, Gholami, Zhe, Kirby, Mahoney (2021), NeurIPS 34, https://papers.nips.cc/paper_files/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html . 반응·확산 등을 포함한 PDE에서 물리 잔차를 손실함수에 넣는 것만으로 안정적으로 학습되지 않을 수 있음을 보였다. 해당 결과는 담금질 자체의 실험 성능 비교가 아니다. [제안] 물리 계산을 대체하는 PINN 도입은 우선순위를 낮추고, 1D/열망의 보존식을 하드 제약으로 유지한다. 필요하면 고비용 2D/3D 참조해를 근사하는 대리 모델을 별도 등록하여 다음을 평가한다.
$$\Delta t_{\rm wall}=t_{\rm reference}-t_{\rm surrogate}\ [s],\quad
{\rm speedup}=t_{\rm reference}/t_{\rm surrogate},\quad
\Delta E=|E_{\rm surrogate}-E_{\rm reference}|\ [J].$$
같은 하드웨어·동일 출력/정확도 조건에서 측정한다. 열 보존 잔차, 상분율 음수·합 위반, 경화깊이 오차, OOD 실패율도 기록한다. PINN/대리 모델의 TAKT 실측 속도 향상과 정확도: not found. 따라서 마케팅상의 속도배수를 가정하지 않는다.

### 6.4 제어와 운영연구: 설정값 탐색에 적용

Krishnamoorthy (2025), Journal of Process Control 152, 103467, ECCBO: An inherently safe Bayesian optimization with embedded constraint control for real-time process optimization, https://doi.org/10.1016/j.jprocont.2025.103467 . 빠른 제약 제어와 느린 Bayesian optimization의 분리, 안전 필터를 정상상태 예제로 제안한다. 유한시간의 급랭에서 경도나 균열이 나중에 관측되는 상황까지 무위반이 자동으로 보장되는 것은 아니다. 실제 담금질 적용 실험: not found.

[제안] 빠른 내부 루프는 실제 경계(유량·욕 온도)를 유지하며, 느린 바깥 루프는 설정값/체류시간을 선택한다.
$$
\min_{\mathbf u\in\mathcal U_{\rm validated}} J(\mathbf u)=c_e E(\mathbf u)+c_w V_w(\mathbf u)+c_t t_{\rm cycle}(\mathbf u)+c_r\,p_{\rm reject}(\mathbf u),
$$
$$ \inf_{\theta\in\Theta}H_{\min,part}(\mathbf u,\theta)\ge H_{\rm spec},\quad
\sup_{\theta\in\Theta}T_b(\mathbf u,\theta)\le T_{b,\lim},\quad
\mathbf g_{\rm mech}(\mathbf u,\theta)\le0.$$
$\mathbf u$ 냉각 유량 m³/s, 욕 설정 °C, 체류시간 s 등 제어 벡터. $E$ kWh/부품, $V_w$ L/부품, $t_{\rm cycle}$ s/부품, $p_{\rm reject}$ 부품 불합격 확률(0–1). $c_e,c_w,c_t,c_r$ 각각 비용단위/kWh, /L, /s, /불합격 부품. $J$ 비용단위/부품. $H_{\min,part}$ 사전 규정한 평가 위치의 최소 경도(HV 동일 하중), $H_{\rm spec}$ 품질 하한, $\Theta$ 검증된 계수·입력 불확실성 집합, $\mathcal U_{\rm validated}$ 검증된 운전점 집합, $\mathbf g_{\rm mech}$ 잔류응력·균열·변형 등 별도 한계에 대한 제약. 제약은 미확인 물리 모델의 출력으로 충족되었다고 판정하지 않는다. 연속 검색의 $\inf,\sup$를 유한 샘플로만 근사하면 그 샘플 범위의 조건부 결과임을 표시한다. 비용 계수와 실제 불합격 확률, 기계적 제약의 검증 모델: not found. 최종 경도만 맞는다고 균열 안전성이 증명되지 않는다. 실제 실행은 작업자 승인 및 독립 설비 안전제약이 필요하다.

정책 평가에서는 물류 시스템처럼 동일한 랜덤 조건을 공유한 비교를 쓸 수 있지만, 평균 비용이 낮아졌다는 사실이 품질 실패를 상쇄하지 않게 품질을 독립 제약으로 둔다. 이 구분은 TAKT용 제안이며 ECCBO의 정상상태 연구 결과를 양산 담금질 안전 보증으로 인용하지 않는다. 위 DOI 및 https://standards.nasa.gov/node/263 .

## 7. 구현 구조 및 연구 우선순위(제안)

공통 엔진의 기존 고체 열망을 확장한다. 모델과 경계·관측·검증 모듈을 분리하는 PyBaMM 및 NIST 방식의 이식이다. https://doi.org/10.5334/jors.309 ; https://www.nist.gov/ambench/am-bench-2025-measurements-and-challenge-problems .

| 계층/블록 ID 후보 | 입력 및 저장 상태 | 통과해야 할 검사 |
|---|---|---|
| thermal_core | 형상 셀, 물성, T, 에너지, 물리 시간 | 열 보존, 고 Bi/단열 해, 격자·시간 수렴 |
| liquid_quench_boundary | 유체·면 ID, $h(T)$ 또는 $q''$, 젖음/비등 상태, 실제 유량·욕온도 | 독립 프로브 비교, 초기 데이터 품질 마스크, 식별성 |
| die_contact_boundary | 접촉압, 코팅, 금형 T, 접촉 영역·h | 경계 열수지 및 압력별 독립 교정 |
| observation_TC | 센서 깊이, 응답시간, 바이어스, 관측 T | 독립 교정 및 센서 위치/시각 일치 |
| phase_adapter | 소재 ID, 초기 조직, CCT/TTT, $\mathbf f,\mathbf w$, 변형 이력 | 보존·단조 냉각·등온 및 경로 시험 |
| hardness_observation | 시험 척도/하중, 좌표, 조직, 측정 H | 독립 표면/깊이 경도, 조건별 오차 |
| validation_contract | 입력/출력/해시, 그룹 분할, $B,U$, 근거 URL | PENDING/INCONCLUSIVE/FAIL/PASS 분리, OOD |
| search_controller | 검증범위, 설비 레버, 불확도, 에너지/비용 | 유틸리티 수지, 독립 품질 제약, 범위 검사 |

저장·복원은 $\mathbf f$뿐 아니라 잠복 기억 $\mathbf w$, 계면 상태, 센서 지연 상태, 욕 열량, 적분 시간과 모델 버전을 포함해야 한다. 재실행할 때 같은 입력 이력과 같은 상태로 수치 결과가 재현되는지 시험한다. 이는 물리 정확도와 별개의 소프트웨어 검증이다. 화학·열물성·경도 계수 레코드에 단위, 분모, 시험 조건, 출처 DOI, 표/그림 번호, 원시/디지타이징/역추정 구분, 보정 및 검증 그룹 ID, 계기 불확도를 기록한다.

우선순위(비용 및 구현순서는 자체 결정, 사용자 승인 전):
1. SNCM439 Fig.15/17 좌표 및 실제 계측 조건 확인과 독립 시험 자료 확보.
2. 역추정과 센서 관측 모델, 열수지 및 고 Bi 해의 자동 시험.
3. 로트별 재료 모델의 복합 이력 테스트, H-A/H-B의 입력과 답 분리.
4. 충분한 데이터가 쌓인 경우에만 그룹 외삽 시험과 예측구간, 대리 모델 검토.
5. 승인된 품질 허용오차 및 불확도 계약을 통과한 영역에서만 공정 설정 탐색.

본 조사에서 새 모듈 구현·실행, 원시 데이터 추출, 홀드아웃 예측, 검증 합격, 절감 비용 측정은 수행하지 않았다: not found. 자료를 설계 및 시험 사양으로 활용하되 제조 보증으로 과장하지 않는다.

## 8. 최종 표 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경 권고 | 채택 판단 | 근거 URL |
|---|---|---|
| 온도·조직·경도 분리 및 복합 이력 대응 재료 어댑터 | 우선 도입, 기본 모델 유지 | https://doi.org/10.1016/j.jmatprotec.2023.117856 ; https://doi.org/10.1080/27660400.2022.2123262 |
| 센서 동특성·열경계 역추정 식별성 검사 및 비물리적 초기 피크 마스크 | 우선 도입 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 ; https://doi.org/10.1016/j.ijheatmasstransfer.2021.122398 ; https://doi.org/10.1016/j.applthermaleng.2023.121604 |
| 고 Bi 극한 해와 면별 냉각 모델 | 열 코어 검증 및 승격 규칙 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 |
| 접촉 금형과 액체 욕을 다른 어댑터로 분리 | 금형 계수의 침지 전용 금지 | https://doi.org/10.1080/08916152.2025.2578537 ; https://uwspace.uwaterloo.ca/items/3edea64b-8b8f-4dc4-b5e3-76cf48901b33 |
| SNCM439 냉각 이력/깊이별 경도를 신규 검증 후보로 | 좌표·원자료·불확도 확인 전 PENDING | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122702 ; https://htp.engin.umich.edu/wp-content/uploads/sites/119/2022/02/Jet-and-immersion-quench-boiling.pdf |
| 열간 프레스 경로/경도 표와 용접 실측 열 이력으로 분리 시험 | 데이터가 지원하는 출력만 검증 | https://doi.org/10.3390/ma16010442 ; https://doi.org/10.1016/j.jmatprotec.2023.117856 ; https://doi.org/10.17632/c7d9mt9h9x.1 |
| CCT 생성기를 별도 학습 후보로, 누락 입력과 권리 표시 | 검증 전 독립 경도 모델 대체 금지 | https://doi.org/10.1016/j.jmst.2021.07.038 ; https://doi.org/10.1080/27660400.2022.2123262 ; https://weldcct.nims.go.jp/en/ |
| 배터리 모델 라이브러리의 물리 코어·이산화 분리 재사용 | 공통 엔진 설계로 채택 | https://doi.org/10.5334/jors.309 ; https://docs.pybamm.org/en/v23.5_a/source/examples/notebooks/models/thermal-models.html |
| 적층제조처럼 블라인드 제출 및 NASA식 용도별 판정 계약 | 새 검증의 필수 관문 | https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://www.nist.gov/ambench/am-bench-2025-measurements-and-challenge-problems ; https://standards.nasa.gov/node/263 |
| 그룹 분할·OOD·예측구간 및 PINN 보조 사용 | 충분한 독립 자료 확보 후 조건부 | https://doi.org/10.1038/s41524-024-01316-4 ; https://www.jmlr.org/papers/volume25/22-1218/22-1218.pdf ; https://papers.nips.cc/paper_files/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html |
| 검증된 범위에서만 비용 최적화하고 품질을 제약으로 분리 | 안전 및 공정 품질 미검증 시 추천 제한 | https://doi.org/10.1016/j.jprocont.2025.103467 ; https://standards.nasa.gov/node/263 |
