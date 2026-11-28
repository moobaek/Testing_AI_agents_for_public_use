---
id: M109-webgpt-adjacent
question_id: M109
domain: manufacturing-processes
source: webgpt-adjacent
title: 4단 압연의 패스별 하중과 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — FOUR_HIGH_ROLLING 행의 공정 모델·실측 연결 한계
---
# M109 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 다단 스트립 압연의 축약 물리 모델: 이웃 분야의 계측·제어·압밀·학습·검증에서 가져올 것

- 조사일: 2026-11-29.
- 관점: 일반 압연 이론을 재조사하는 것이 아니라, 2021–2026년의 인접 분야 연구를 통해 기존 M109의 모델 선택·계측·검증 계약을 보완한다.
- 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M109/webgpt.md (master에서 GitHub 플러그인으로 읽음; blob SHA 782290cf2e5a64e7f234a38109718ffbf83a38d4).
- 조사 방식: 일반 채팅의 웹 검색, 출판사 본문·기관 저장소·데이터 저장소·표준기관 자료 대조. Deep Research 미사용.
- 증거 구분: **[확립]** 보존식·정의·명시적 가정 아래 성립하는 이론, **[관행]** 특정 실험이나 산업 연구에서 쓰인 방법, **[조건부]** 소재·설비·운전 영역·모델에 의존하는 결과, **[논쟁/미해결]** 다른 해석 또는 전용 불가·검증 부족, **[제안]** 이번 조사에서 도출한 구현·시험 규칙. **not found**는 이번 조사에서 요구한 수준의 공개 근거를 확인하지 못했다는 뜻이다.
- 단위: 내부 SI. 출판 표의 mm, μm, MPa, kN, MN은 원 단위를 보존한다. 온도 식은 K. 독립 입력, 계산 입력, 관측, 모델 출력, 명목 설계값을 구분한다.

## 0. 결론 — 기존 M109의 뼈대를 유지하되 모델의 계약을 바꾼다

**권고: 금속 열간 압연의 Sims/슬래브–Hitchcock–스탠드 스프링–패스 간 열수지 모델을 유지하고, 관측 모델과 소재별 이력 상태, 외삽 감지, 독립 검증 장치를 추가한다. 배터리 전극·분말 압밀은 같은 롤링 인터페이스 아래 별도 물리 모델로 분리한다.** 최근의 압연–미세조직 연성 연구는 단순 온도·압하량만으로 후속 패스 힘을 결정할 경우 오차가 누적될 수 있음을 보여 주며, 전극 캘린더링 연구는 부하 상태의 갭과 언로딩 후 두께가 다름을 실제 계측으로 보여 준다. 출처: Seppälä 등, 2026, Materials & Design 263, 115694, https://doi.org/10.1016/j.matdes.2026.115694 ; Diener 등, 2022, Energy Technology 10, 2101033, https://doi.org/10.1002/ente.202101033 .

| 이웃 분야 | 가져올 것 | 가져오지 않을 것 |
|---|---|---|
| 배터리 전극 캘린더링 | 부하 갭의 독립 계측, 언로딩 후 회복, 공극률·면밀도, 계수의 설비별 교정 | 강판의 비압축성 체적 보존을 전극 코팅층에 그대로 적용하거나 전극 회복 계수를 강판에 적용. https://doi.org/10.1002/ente.202101033 |
| 제약 분말 롤 압밀 | 폭당 힘, 닙 체류시간, 압밀 중/후 밀도, 독립 압축시험 | 분말 압밀 압력·마찰계수를 열간 강판에 이전. https://doi.org/10.3390/pharmaceutics14112399 |
| 제어공학 | 관측기, 갭 액추에이터·장력·선속도 동역학, 다단 예측, 제약조건 | 시뮬레이션 속도제어 성능을 물리 검증이나 실제 제어 승인으로 오인. https://doi.org/10.1016/j.jprocont.2021.07.002 ; https://doi.org/10.1016/j.isatra.2021.12.030 |
| 기계학습 | 물리 모델 잔차의 제한된 보정, 강종 이동 검증, 실시간/오프라인 분리 | 미래 패스의 실측값으로 현재를 예측하거나 과거 상관관계를 제어 개입의 인과식으로 사용. https://doi.org/10.1016/j.jmapro.2024.08.053 ; https://doi.org/10.2355/isijinternational.ISIJINT-2023-446 |
| 통계·계산 검증 | 코일 단위 분리, 불확도·모델 오류의 별도 표기, 사용 목적에 맞춘 사전 판정 기준 | 센서 샘플을 독립 코일로 간주하거나 예측구간의 포함률을 제품 공차 충족률로 간주. https://www.jmlr.org/beta/papers/v25/22-1218.html ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
| OR·경제성 | 실행 가능한 패스 스케줄, 에너지·시간·스크랩의 물리량 기반 비용 | 예측 하중이 낮다는 이유로 안전 한계·재료 품질 제약을 비용으로 상쇄. https://doi.org/10.1016/j.ejor.2023.10.005 ; https://doi.org/10.1007/s10845-023-02115-2 |

이번에 추가로 확인한 두 가지 데이터 경로는 (1) 2026년 Oulu대의 6패스 파일럿 실험과 (2) 기존 M109에서 다룬 2025년 Udofia 등의 산업 데이터에 저자가 별도로 명시한 보충 데이터 다운로드 경로이다. 전자는 실제 패스 힘·온도·시간의 수치 표를 제공하지만 두께는 명목 스케줄이고, 후자는 저자가 전체 자료 공개를 명시했으나 이번 세션에서는 실제 첨부 파일을 내려받아 행 단위 검사하지 못했다. **완전한 독립 갭–힘–실측 두께의 공동 검증이나 계측 불확도 확인은 여전히 not found.** 따라서 새로운 자료는 검증 후보를 늘리지만 검증 통과를 의미하지 않는다. https://doi.org/10.1016/j.matdes.2026.115694 ; https://www.mdpi.com/2075-4701/15/12/1346 ; https://www.mdpi.com/article/10.3390/met15121346/s1 .

## 1. 공통 공정 경계와 계측 계약 — 배터리·제약·연속제어에서 배울 점 (a)

### 1.1 소재의 상태와 설비의 상태를 별개로 전달

[제안] 압연 패스 i는 같은 물질 좌표의 스트립 구간을 추적한다. 입측 기준면부터 롤 닙, 언로딩 후 출측 기준면까지가 한 패스이고, 다음 스탠드/역전 패스까지 별도의 이송·냉각 이벤트가 이어진다. 엔진의 물리 시간과 작업 스케줄 시간은 같을 필요가 없다. 모델은 정상부 대표 구간에 먼저 적용하고 물림·이탈 과도 구간은 별도 지원 대상으로 둔다. 근거는 동적 속도 동기화 연구와 파일럿 다단 압연 연구이다. Knechtelsdorfer, Steinboeck, Schausberger, Kugi (2021), Journal of Process Control 104, 168–177, https://doi.org/10.1016/j.jprocont.2021.07.002 ; Seppälä 등 (2026), https://doi.org/10.1016/j.matdes.2026.115694 .

$$
x_i=(m_i,\ell_i,w_i,H_i,T_i(z),a_i,d_i,\chi_i,\mathrm{lotID},t_i)
$$

- $m$ 질량[kg], $\ell$ 길이[m], $w$ 폭[m], $H$ 입측 전 두께[m], $T(z)$ 두께 방향 좌표 $z$[m]에서 온도[K] (저충실도에서는 평균값), $a$ 미회복 등가변형률[1], $d$ 대표 결정립 크기[m], $\chi$ 재결정 분율[1], $t$ 물리 시각[s]. 미세조직 상태를 지원하지 않는 프로필은 해당 변수를 생략하고 운전 범위를 제한한다. 상태 변수의 구체적 선택은 제안이며, 미세조직과 열의 이력 연성 근거는 Idzik, Krämer, Hirt, Lohmar (2024, 온라인 2023), Journal of Intelligent Manufacturing 35, 1469–1490, https://doi.org/10.1007/s10845-023-02115-2 및 Seppälä 등 (2026), 위 DOI이다.
- 설비 상태 $z_i^{\mathrm{mill}}=(S_i,M_i,R_i,E_{R,i},\nu_{R,i},\omega_i,T_{R,i},\text{coolant},\text{calibrationID})$. 실제 무부하 환산 갭 $S$[m], 강성 $M$[N/m], 롤 반경 $R$[m], 롤 탄성계수 $E_R$[Pa], 포아송비 $\nu_R$[1], 롤 각속도 $\omega$[rad/s], 롤 온도 $T_R$[K]. 소재의 상태와 독립적이며 롤 교체·연삭·열팽창·갭 영점 교정을 설비 상태로 기록한다. 기준 모델: Prinz 등 (2019), https://doi.org/10.1115/1.4043575 .

### 1.2 관측값을 물리 상태나 명령값과 구별

Diener, Ivanov, Haselrieder, Kwade (2022), Energy Technology 10, 2101033, 본문과 Fig. 2–3, https://onlinelibrary.wiley.com/doi/full/10.1002/ente.202101033 는 캘린더 롤 양측에 변위 센서를 배치하여 부하 갭의 변화를 확인한다. 이는 금속 압연기에서 명령 갭을 실제 출측 두께로 넣지 말라는 기존 M109의 결론에 새로운 실험적 비유를 제공한다. 전극 실험의 수치가 금속 압연기의 강성이나 스프링백을 정해 주지는 않는다.

| 채널 | 저장할 물리량·단위 | 독립 계측과 해석의 구분 / 근거 |
|---|---|---|
| entryGauge | $H^{obs}$ [m] | 같은 소재 구간 입측 두께계 또는 추적 가능한 시편 두께. 표면 온도 및 냉간 환산 여부 기록. 계획 두께와 다름. https://doi.org/10.1016/j.matdes.2026.115694 |
| exitGapCommand / gapPosition | $S_{cmd},S^{obs}$ [m] | 명령과 실제 무부하 환산 위치를 분리하고 교정 ID 저장. https://doi.org/10.1115/1.4043575 |
| loadedGap | $g^{obs}$ [m] | 부하 상태 롤 닙 직접 관측 또는 독립 강성 교정으로 추정. 롤 양측의 변위 계측은 롤 접촉면 중심의 변형을 모두 관측한다는 뜻이 아님. https://doi.org/10.1002/ente.202101033 |
| exitGauge | $h^{obs}(\tau)$ [m] | 언로딩 후 위치/시간 $\tau$ 명시. 회복이 있는 소재에서 부하 갭과 다름. https://doi.org/10.1002/ente.202101033 |
| rollingForce | $F^{obs}$ [N] | 설비 분리력 기준 정의, 좌우 로드셀의 합인지 한쪽인지 기록. 평균과 물림 피크 분리. https://doi.org/10.2355/isijinternational.ISIJINT-2022-438 |
| rollSpeed / stripSpeed | $\omega$ [rad/s], $v$ [m/s] | 엔코더의 롤 속도와 독립 소재 속도계를 구분. 선진율과 스탠드 간 속도 관측의 근거: https://doi.org/10.1016/j.jprocont.2021.07.002 |
| flowStress | $\sigma_{\rm eq}(\varepsilon,\dot\varepsilon,T,a,d)$ [Pa] | 독립 고온 압축/비틀림 재료 시험, 시험 로트·온도·속도·변형률 이력 명시. 압연 힘으로 맞춘 값은 별도 추정 파라미터. https://doi.org/10.1016/j.matdes.2026.115694 ; https://store.astm.org/standards/e209 |
| temperature | $T_{\rm surf},T_{\rm core}$ [K] | 열전대 중심값과 표면 방사온도/평균온도를 별도 관측으로 둠. https://doi.org/10.1016/j.matdes.2026.115694 |
| utility | $P_{\rm el}$ [W], $\dot V_{\rm water}$ [m³/s], $T_w$ [K] | 실제 계측 전력·유량 및 경계조건을 명령·추정과 분리. 설비별 계수는 기존 M109의 열수지 참조. https://doi.org/10.1016/j.applthermaleng.2007.03.009 |
| material/history | lot, coil, segment, pass, time | 소재 단위 경로와 샘플링/계측 시점을 보존. 배터리 공개 데이터의 전후 상태 메타데이터 사례: https://doi.org/10.1016/j.dib.2025.112433 |

[제안] 각 계측 채널에 센서 위치[m], 타임스탬프[s], 시계 동기 오차[s], 분해능, 교정 편향, 반복성, 확장불확도와 포함인자, 온도/측정 속도 영향, 결측·포화 코드를 추가한다. 타깃 두께, 무부하 갭, 부하 갭, 출측 실측 두께를 서로 다른 데이터 필드로 관리한다. 이 계측 원장 작성 원칙은 NIST TN1297을 참조하되 특정 압연기 센서의 불확도 수치는 문헌의 분해능으로 대체하지 않는다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

### 1.3 다단 제어가 요구하는 질량흐름과 시간 지연

[확립, 일정 밀도·폭 및 균일 단면 가정] 금속 정상부는

$$
\dot m=\rho wH v_{\rm in}=\rho wh v_{\rm out},\qquad
v_R=R\omega,\qquad
s=\frac{v_{\rm out}-v_R}{v_R}.
$$

$\rho$[kg/m³], $\dot m$[kg/s], $v_{\rm in},v_{\rm out},v_R$[m/s], $s$[1] (분모는 롤 주변속도, 0에서는 미정). 스탠드 간 자유 스트립 구간에 대해 밀도 일정일 때 제어체적 체적변화율은 $dV/dt=Q_{\rm upstream}-Q_{\rm downstream}$ [m³/s]이며 $Q=whv$이다. 장력과 루퍼의 기구학·탄성은 별도 모델이다. 2021년 Knechtelsdorfer 등의 연구는 다단 압연 속도 동기화에서 모델과 적응 제어를 함께 고려했으며 실제 공장 모델 검증과 제어기 시뮬레이션은 구분된다. https://doi.org/10.1016/j.jprocont.2021.07.002 ; https://repositum.tuwien.at/handle/20.500.12708/137697 .

[제안] 센서 위치 차이가 $D$[m]이면 소재 구간의 시간 정렬은 $\int_{t_1}^{t_2}v(t)\,dt=D$를 풀어 얻는다. $D/v$는 속도 일정 근사이다. 같은 벽시계 시각의 F1과 F2 샘플을 동일 소재로 연결하지 않는다. 실측 두께가 아직 도착하지 않은 순간의 정책 계산에는 그 값을 주입하지 않는다. 근거: 위 속도 동기화 연구.

## 2. 금속 스트립 핵심 물리의 최소 확장 (b)

### 2.1 힘–갭 연립 해는 그대로 유지하되 관측식을 추가

기존 M109의 이론 계보를 반복하지 않기 위해 핵심 식만 명시한다. [확립된 선형화/조건부 고착마찰 근사] 대칭 롤·평면변형·정상부에서 다음과 같이 시작한다.

$$
g=S+F/M,\quad \Delta=H-g,\quad
R'=R\left(1+\frac{16(1-\nu_R^2)}{\pi E_R}\frac{F}{w\Delta}\right),\quad L\simeq\sqrt{R'\Delta}.
$$

$$
\bar\sigma_{\rm eq}=\frac{1}{\Delta\varepsilon_{\rm eq}}\int_{\varepsilon_0}^{\varepsilon_0+\Delta\varepsilon_{\rm eq}}\sigma_{\rm eq}(\varepsilon,\dot\varepsilon,T,\ldots)d\varepsilon,\qquad
\Delta\varepsilon_{\rm eq}=\frac{2}{\sqrt3}\ln(H/g).
$$

$$
F_{\rm phys}=w L\left[\frac{2}{\sqrt3}\bar\sigma_{\rm eq}Q_p-\frac{\sigma_{\rm in}+\sigma_{\rm out}}{2}\right],\qquad
F=F_{\rm phys}.
$$

$g$ 부하 갭[m], $S$ 무부하 환산 갭[m], $F$ 총 분리력[N], $M$[N/m], $\Delta$[m], $R,R',L$[m], $E_R$[Pa], $\nu_R$[1], $w$[m], $\bar\sigma_{\rm eq}$[Pa], $\varepsilon,\Delta\varepsilon_{\rm eq}$[1], $\dot\varepsilon$[s⁻¹], $Q_p$[1]은 Sims의 기하학적 압력계수이며 기존 M109 §2.4의 기호 정의를 그대로 사용한다. $\sigma_{\rm in},\sigma_{\rm out}$[Pa]는 인장 양의 종방향 응력이다. 평면변형 저항으로 이미 환산된 재료시험 데이터에는 $2/\sqrt3$를 두 번 곱하지 않는다. 언로딩 후 두께는 일반화하여 $h=g+\delta_{\rm rec}$, $\delta_{\rm rec}$[m]로 둔다. 기존 열간 평균 모델에서는 $h\simeq g$로 교정한 근사임을 명시한다. 기준 문헌: Sims (1954), https://doi.org/10.1243/PIME_PROC_1954_168_023_02 ; Prinz 등 (2019), https://doi.org/10.1115/1.4043575 ; Gaber 등 (2022), https://doi.org/10.1186/s44147-022-00145-w ; 회복 관측 확장의 인접 근거 Diener 등 (2022), https://doi.org/10.1002/ente.202101033 .

[제안] 양의 압하량, 장력 범위, 물림 성립, 접촉 가정과 수치 수렴을 검사한다. $g$와 $h$를 분리할 경우 스탠드 강성의 교정 경계도 갱신해야 한다. $F/M$이 이미 특정 계측 위치의 롤 변형을 포함했다면 같은 변위를 별도로 다시 더하지 않는다. 비원형 롤 접촉 형상의 실험 근거: Li, Matsumoto, Utsunomiya (2018), https://doi.org/10.2355/isijinternational.ISIJINT-2017-623 . 모든 소재의 보편적인 편평화비 또는 압하율 전환 기준은 **not found**.

### 2.2 제어공학적 감도와 관측기

[확립: 위 연립식의 국소 미분에서 유도] $F=f(g,u,\theta)$, $g=S+F/M$일 때 $M$을 고정하고 입력 $u$ 또는 계수 $\theta$의 작은 변화를 고려하면

$$
\delta g=\frac{M\delta S+f_u\delta u+f_\theta\delta\theta}{M-f_g}.
$$

$f_g=\partial f/\partial g$[N/m], $f_u,f_\theta$는 해당 입력 단위당 N, 분자는 N, 분모 N/m. 특정 해 근처에서만 유효하며 $M-f_g\ne0$가 필요하다. 이 식은 Prinz 등의 갭–힘 모델을 미분한 본 보고서의 유도이다(https://doi.org/10.1115/1.4043575). [제안] 분모의 작은 크기, 계수 식별 민감도, 관측값과 예측값의 잔차를 수치 진단으로 사용한다. 모든 설비에 공통인 임계 수치는 **not found**.

제어공학의 전이는 다음과 같은 물리 상태와 관측식의 구분에 있다.

$$
\hat x^-_{k+1}=f(\hat x^+_k,u_k,\theta,\Delta t_k),\qquad
y_k=\mathcal H(x_{k-d_k},z_k^{\rm mill})+b_k+\epsilon_k,
$$

$$
\hat x^+_k=\hat x^-_k+K_k[y_k-\mathcal H(\hat x^-_{k-d_k},z_k^{\rm mill})].
$$

$\Delta t_k$[s]는 실제 이벤트 시간, $d_k$는 관측 지연에 대응하는 샘플 수(가변 시간의 경우 물리 시각으로 정렬), $y$는 센서 벡터, $b$ 편향, $\epsilon$ 측정 잡음, $K$는 관측 오차를 상태 단위로 바꾸는 이득 행렬이다. 위 식은 개념적으로 단순화한 관측기 제안이다. 지연된 관측을 정확히 보정하려면 저장된 당시 상태에 적용하고 이후 입력으로 재전파하거나 검증된 지연 관측기를 사용한다. 현재 상태에 무조건 더하는 알고리즘으로 해석하지 않는다.

[관행] Hu, Sun, Shi, Peng, Zhang, Zhang (2022), ISA Transactions 129, 206–216, https://doi.org/10.1016/j.isatra.2021.12.030 는 인접 스탠드를 이용한 분산 모델 예측 제어를 제시한다. Knechtelsdorfer, Baumann, Steinboeck, Kugi (2025), Journal of Process Control 152, 103463, https://doi.org/10.1016/j.jprocont.2025.103463 는 횡방향 스트립 운동에 MPC를 적용하는 연구이다. 후자는 두께와 분리력 자체의 검증 자료가 아니다. 시뮬레이션에서 보고한 미소한 추종오차를 물리 센서의 분해능이나 실제 공장 정확도로 채택하지 않는다. 이 프로젝트에 필요한 최소 기능은 갭·온도·힘·속도의 관측 구분과 상태 복원이며, 실제 설비 제어기 전면 재현은 별도 작업이다.

### 2.3 마찰: 비대칭 롤링의 두 중립점에서 얻는 경고

[조건부] 대칭 슬래브 근사에 마찰을 넣을 경우 계면 전단응력의 크기·방향을 예컨대

$$
\tau_j=\min(\mu_j p_j,k_s)\operatorname{sgn}(v_{R,j}-v_{\rm strip,j}),\qquad j=1,2
$$

로 모델링한다. $\tau_j,p_j,k_s$[Pa], $\mu_j$[1]은 Coulomb 계수, $k_s$[Pa]는 재료/경계 모델에 맞게 정의한 전단 한계, $v$[m/s]. 부호는 소재에 작용하는 접선 방향의 convention이며 중립점/고착영역은 별도 경계조건으로 처리한다. 고착마찰 전제의 Sims에서 마찰계수를 단순 곱하는 것과 다르다. 기존 이론 출처: Orowan (1943), https://doi.org/10.1243/PIME_PROC_1943_150_025_02 .

새로운 인접 근거: Qilin Zhao, Xianlei Hu, Xianghua Liu (2023), Materials 16, 6286, https://doi.org/10.3390/ma16186286 ; 공개 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10532530/ . 비대칭 역전 냉간 압연에서 상하 롤 속도가 달라 두 중립점과 교차 전단영역이 형성되는 모델을 분석한다. 430 스테인리스강의 실험 조건과 모델 비교는 §4 및 Fig. 20–23에 있다. 속도비가 변할 때 힘·토크가 달라지므로 단일 대칭 마찰계수의 전용은 부적절하다. 논문에서 보고한 특정 방향의 효과를 모든 속도비·재료·장력 조건에 일반화하지 않는다.

[제안] 모델 등록 시 symmetricHot, symmetricCold, asymmetricCold를 구분한다. 속도비 $\lambda_v=v_{R,1}/v_{R,2}$[1]가 1이 아닌 영역은 두 계면을 구별한 프로필에서만 지원한다. 토크 $\mathcal M_j$[N·m]의 부호를 유지하여

$$
P_{\rm mech}=\sum_j\mathcal M_j\omega_j\quad[\mathrm W]
$$

로 롤 축의 순 기계동력을 기록한다. 실제 전기 입력/회생은 드라이브 효율과 전력계로 별도 기록해야 하므로 힘 감소만으로 전력 비용 절감이라고 판정하지 않는다. 근거: 위 논문의 비대칭 압연 힘·토크 비교. 대상 열간 설비에서 독립 측정된 양 롤별 $\mu_j$, 회생 효율과 검증 범위는 **not found**.

### 2.4 패스 간 냉각: 최근 미세조직–온도 연성 연구

[확립] 평균 열 모델은 체적 내 온도차가 허용오차 이내라는 조건 아래 다음과 같이 쓸 수 있다.

$$
m c_p\frac{d\bar T}{dt}=\dot Q_{\rm plast}+\dot Q_{\rm fric,in}-\sum_j A_j h_j(T_j-T_{\infty,j})-\sum_j A_j\epsilon_j\sigma_{\rm SB}(T_j^4-T_{\rm env,j}^4).
$$

$m$[kg], $c_p$[J/(kg·K)], 열률 $\dot Q$[W], 면적 $A_j$[m²], 열전달계수 $h_j$[W/(m²·K)] (여기서는 두께 기호와 문맥상 구별), $\epsilon_j$[1] 방사율, $\sigma_{\rm SB}$[W/(m²·K⁴)] Stefan–Boltzmann 상수, 온도[K]. 플라스틱 변형 열과 소재에 유입되는 마찰 열을 별도로 기록하고 에너지 중복계상을 피한다. 출처: 기존 압연 열수지 Colás (1995), https://doi.org/10.1088/0965-0393/3/4/002 ; Panjkovic (2007), https://doi.org/10.1016/j.applthermaleng.2007.03.009 ; 상수 https://physics.nist.gov/cgi-bin/cuu/Value?sigma .

[확립, 1D 열전도 가정] 필요한 경우 두께 방향 열전도로 승격한다.

$$
\rho c_p\frac{\partial T}{\partial t}=\frac{\partial}{\partial z}\left(k_T\frac{\partial T}{\partial z}\right)+\dot q_v,\qquad
-k_T\frac{\partial T}{\partial n}=h_j(T_s-T_{\infty,j})+\epsilon_j\sigma_{\rm SB}(T_s^4-T_{\rm env,j}^4).
$$

$k_T$[W/(m·K)], $z$[m], $\rho$[kg/m³], $\dot q_v$[W/m³], $n$ 바깥 법선 방향 좌표, $T_s$ 표면온도[K]. 접촉·공랭·분무는 서로 다른 경계구간이다. 신규 참조: Idzik, Krämer, Hirt, Lohmar (2024), Journal of Intelligent Manufacturing 35, 1469–1490, Eq. 20–23 및 열 모델의 경계 조건, https://doi.org/10.1007/s10845-023-02115-2 ; https://link.springer.com/article/10.1007/s10845-023-02115-2 .

[조건부] Seppälä, Ilmola, Kaijalainen, Larkiola (2026), Materials & Design 263, 115694, https://doi.org/10.1016/j.matdes.2026.115694 ; 공개 저자본 https://oulurepo.oulu.fi/bitstream/handle/10024/61048/nbnfioulu-202602231923.pdf?sequence=1 은 중심 열전대의 온도와 체적 평균 온도를 동일시할 수 없음을 파일럿 압연의 형상과 함께 논의한다. 소형 실험 시편은 길이·폭 방향 열손실도 중요하고, 대형 산업 스트립 중앙의 두께 방향 근사와 동일한 열 경계를 기대할 수 없다. 실험 힘에 맞추어 온도 오프셋을 탐색한 결과는 독립 온도 교정이 아니다.

[조건부] 고온 소재의 패스 간 회복/정적 재결정은 다음과 같은 계열의 축약식으로 나타낼 수 있다.

$$
t_{50}=A\,\varepsilon^p d^s\dot\varepsilon^q
 \exp(Q_{\rm app}/(\mathcal R T)),\qquad
\chi(t)=1-\exp[-\ln 2\,(t/t_{50})^{n_a}].
$$

$t,t_{50}$[s], $t_{50}$은 등온 조건에서 분율 0.5에 도달하는 시간, $\varepsilon$[1], $d$[m], $\dot\varepsilon$[s⁻¹], $p,s,q,n_a$[1], $Q_{\rm app}$[J/mol], $\mathcal R$[J/(mol·K)], $T$[K], $\chi$[1]. $A$는 선택한 단위에서 시간[s]을 만드는 계수이고 각 논문의 mm/μm 및 속도 convention을 확인해야 한다. 이 식은 최근 연구의 미세조직 모델 계열을 표현한 것으로, 특정 강종의 원식/계수 표를 그대로 전사한 것이 아니다. 온도가 변할 때 매 tick에서 경과시간을 0으로 초기화하여 등온 분율식을 반복하는 구현은 금지한다. 재결정 이력의 누적은 별도로 검증된 전이 법칙이 필요하다. 근거: Seppälä 등 (2026), 위 DOI, 재결정 가정 비교 Fig. 11–13; Idzik 등 (2024), 위 DOI.

[제안] 초기 버전에는 materialCurve(T, strain, strainRate) + cooling + optional recoveryState를 둔다. 회복 미지원 프로필은 다패스 재현 검증 없이 후속 패스의 힘을 정확하다고 주장하지 않는다. 강종·결정립·변형률 조건을 모두 포함한 독립 재결정 파라미터 세트의 범용 수치 범위는 **not found**.

## 3. 배터리 캘린더링: 같은 롤, 다른 소재 변화

### 3.1 부하 갭 측정과 회복량 분리

Diener, Ivanov, Haselrieder, Kwade (2022), Energy Technology 10, 2101033, https://doi.org/10.1002/ente.202101033 ; https://onlinelibrary.wiley.com/doi/full/10.1002/ente.202101033 . 저자들은 실제 롤 갭의 변화 및 회복 계산에 필요한 계측을 제안하고 Fig. 2–3에서 설비의 폭당 하중과 갭 변화를 비교한다.

[정의/제안] 폭당 힘 $q_\ell=F/w$[N/m] (산업 데이터는 N/mm 또는 kN/cm로 제공되므로 단위 변환 필요).

$$
g=S+C_\ell q_\ell,\qquad C_\ell=\frac{dg}{dq_\ell}\quad[\mathrm{m^2/N}].
$$

[조건부 실험값] 위 연구의 해당 캘린더에서 보고된 기울기 0.061 μm/(N/mm)는 SI로 $6.1\times10^{-11}$ m²/N이다. 예를 들어 $q_\ell=600$ N/mm에서 선형식을 사용한 변화량은 36.6 μm이다(계산 예시, 관측값 아님). 출처: 같은 논문 Fig. 2–3. 실험 장비·계측 기준에 종속되므로 강판 롤링 장비에 넣을 기본값이 아니다. 실제 부하 갭에 대한 독립 절대 교정의 확장불확도는 **not found**.

[정의] Diener 등의 Eq. (6)에 따른 회복률 표현은

$$
SB_g=\frac{h_{\rm after}-g}{g}
$$

로 쓸 수 있으며 분모는 부하 갭, 무차원이다. [제안] 압밀로 달성한 압하 중 얼마가 회복되는지 별도로 보고할 때는

$$
SB_\Delta=\frac{h_{\rm after}-g}{H-g}
$$

를 사용한다. 두 비율은 분모가 다르므로 수치 비교 시 변환 없이는 동일 지표가 아니다. $h_{\rm after},g,H$[m]이며 $H-g=0$이면 후자는 정의되지 않는다. 위 출처는 첫 지표의 출처이자 계측 근거이며, 둘째는 본 보고서의 보조 정의이다.

[최근 동향·조건부] Meyer 등 (2026), Energy Storage Materials, article 105482, https://doi.org/10.1016/j.ensm.2026.105482 는 건식 전극의 탄성/점탄성 회복을 연구한다. 공개 초록에서 일반화 Maxwell 모델을 이용한 시간의존 거동을 확인하였다. 상세 계수와 백분율의 정확한 분모·시험별 원시 데이터는 **not found**. 따라서 금속 모델에 시간상수를 이전하지 않는다.

[제안] 회복이 지배적인 소재에는 간단한 관측 모델을 먼저 검토한다.

$$
h(\tau)=g+\sum_{j=1}^{2}A_j(1-e^{-\tau/\tau_j}),\qquad A_j\ge0,\ \tau_j>0 .
$$

$\tau$[s]는 언로딩 이후 물리 시간, $A_j$[m] 회복 진폭, $\tau_j$[s] 시간상수. 두 항은 예시 구조이며 Maxwell 구성식을 직접 동일시하지 않는다. 상온/가열 롤, 전극 조성, 압밀 이력별 반복 계측으로 보정한다. 보정 데이터 밖에서 회복이 단조라는 가정도 검증해야 한다. 근거: Meyer 등 및 Diener 등 위 DOI. 범용 $A_j,\tau_j$는 **not found**.

### 3.2 밀도 변화: 금속의 비압축성 체적 갱신을 공유하지 않는다

[확립: 질량과 부피의 정의] 건식 전극 코팅층의 면밀도 $m_A$[kg/m²], 언로딩 후 코팅층 두께 $h_c$[m], 혼합 고체의 진밀도 $\rho_s$[kg/m³]를 정의하면

$$
\rho_b=m_A/h_c,\qquad \phi=1-\rho_b/\rho_s .
$$

$\rho_b$[kg/m³] 벌크밀도, $\phi$[1] 공극률(전체 코팅층 부피가 분모). 포일과 코팅층의 질량 및 두께를 분리하고 길이가 늘어나면 면밀도를 갱신한다. 다성분 진밀도와 잔류 용매 여부는 별도 입력이다. 전극 압밀 연구 근거: Diener 등 (2022), 위 DOI; Sonzogni 등 (2024), Powder Technology 442, 119891, https://doi.org/10.1016/j.powtec.2024.119891 (입자 수준 시뮬레이션으로 공극·전극 거동을 다룬 사례); Wang 등 (2025), Journal of Energy Storage 139, 118698, https://doi.org/10.1016/j.est.2025.118698 (전극 압밀 힘/압력 모델 사례, 공개 초록에서 확인).

[관행] Hidalgo 등 (2023), Journal of Power Sources 573, 233091, https://doi.org/10.1016/j.jpowsour.2023.233091 ; https://wrap.warwick.ac.uk/id/eprint/175592/ 는 전극 제조 변수의 상호작용을 실험설계로 연구한 사례다. 이와 같은 설계는 압하, 속도, 온도 및 초기 소재 상태를 한 번에 바꾸는 실험에서 단순 회귀 계수를 물리 계수로 오인하는 문제를 줄이는 방향으로 전용할 수 있다. 구체적 교호작용 계수의 금속 전용 근거는 **not found**.

[제안] 소재 프로필별 지배 상태를 분리한다.

| 프로필 | 상태 변화 | 유지할 보존량·관측 |
|---|---|---|
| 금속 열간 평판 | 소성 두께 감소·온도·재결정 | 질량, 평면변형 조건의 체적, 출측 힘·두께·온도. https://doi.org/10.1016/j.matdes.2026.115694 |
| 배터리 건식 코팅층 | 공극 감소·회복·두께 | 고체 질량, 면밀도, 공극률, 회복 후 두께. https://doi.org/10.1002/ente.202101033 ; https://doi.org/10.1016/j.ensm.2026.105482 |
| 분말 압밀 | 압력·체류시간에 따른 상대 밀도 변화 | 질량흐름, 압밀 중/후 상대 밀도, 분리력. https://doi.org/10.3390/pharmaceutics14112399 |
| 액상 코팅 닙 | 별도 유동·전달 모델 필요 | 이 조사에서 고체 압연 계수를 액상 코팅 닙에 전용할 근거 **not found**. |

이 인터페이스를 공유해도 constitutiveLaw, stateUpdate, observationMap, validityDomain은 소재별로 등록한다.

## 4. 제약 분말 롤 압밀: 하중을 폭과 체류시간으로 표준화

[관행] Chi So, Leung, Muliadi, Narang, Mao (2021), International Journal of Pharmaceutics 601, 120579, https://doi.org/10.1016/j.ijpharm.2021.120579 는 분말 롤 압밀에서 힘과 최대 압력의 관계, 닙 각 및 마찰의 영향이 특정 영역에서 달라짐을 이론적으로 조사한다. Lück, De Saeger, Kleinebudde (2022), Pharmaceutics 14, 2399, https://doi.org/10.3390/pharmaceutics14112399 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9694291/ 은 Johanson 계열 모델과 압밀 속도·체류시간의 영향을 분말 실험으로 비교한다. Li, Tseng, Paul (2024), International Journal of Pharmaceutics 660, 124366, https://doi.org/10.1016/j.ijpharm.2024.124366 은 분말 롤 압밀에서 속도/체류시간의 영향을 다룬 최근 연구이다. 분말의 압밀 법칙은 열간 금속 소성 유동응력의 대체식이 아니다.

[확립: 정의, 균일 정상 흐름 가정] 폭당 힘과 상대밀도는

$$
q_\ell=F/w,\quad t_d=\theta_d/\omega,\quad
SF_{\rm gap}=\frac{\dot m}{\rho_s w g v},\qquad
SF_{\rm ribbon}=\frac{\rho_{b,\rm after}}{\rho_s}.
$$

$q_\ell$[N/m], $t_d$[s], $\theta_d$[rad]는 정의된 압밀 접촉 각도, $\omega$[rad/s], $\dot m$[kg/s], $\rho_s$[kg/m³], $g,w$[m], $v$[m/s]. $SF$[1]의 분모는 고체 진밀도에 대응하는 질량 또는 밀도이다. 균일 단면과 정상 유량 가정이 성립할 때만 첫 밀도식을 적용한다. 닙 각과 체류시간은 문헌의 정의를 확인하고 분모를 혼용하지 않는다. 출처: Lück 등 (2022), 위 DOI, 압력–체류시간 비교. 위 질량흐름 식은 본 보고서의 직접적인 정의 기반 유도이며 특정 논문의 모든 가정을 대체하지 않는다.

| 연구·조건 | 논문의 조건 또는 보고 범위 | 판정 |
|---|---|---|
| Lück 등 (2022), BRC25, 미결정 셀룰로오스(MCC) | 롤 지름 250 mm, 폭 25 mm, 갭 2 mm; specific compaction force 2.9–7.6 kN/cm, 최대 압력 환산값 약 41–106 MPa, 1–10 rpm | 힘/폭과 압력 환산은 별개. 동일 분말·장비의 실험 범위. https://doi.org/10.3390/pharmaceutics14112399 |
| 같은 연구, lactose | 3.5–10.3 kN/cm, 최대 압력 환산값 약 66–193 MPa, 1–10 rpm | 앞 행과 다른 분말. 최대 압력을 직접 독립 계측한 센서 불확도는 **not found**. https://pmc.ncbi.nlm.nih.gov/articles/PMC9694291/ |
| 같은 연구의 안정 조건 | 약 1분의 안정 운전, 기준 편차 ±0.1 kN/cm 및 ±0.1 mm | 안정화 판정 기준이지 계측 불확도가 아니다. https://doi.org/10.3390/pharmaceutics14112399 |
| Li 등 (2024) | 보고한 롤 회전속도 조건 1–15 rpm | 혼합물별 시간 효과. 금속의 rpm 기준이나 시간상수로 전용 금지. https://doi.org/10.1016/j.ijpharm.2024.124366 |

[조건부/미해결] 분말에서 닙 각·상대밀도·체류시간을 반영하면 압력과 하중의 관계를 더 잘 설명할 수 있지만 단일 계수의 일반화는 불가하다. Lück 등의 논문에서 재료별 속도 효과가 다르므로, $q_\ell$ 하나만 같다고 최종 밀도를 같게 가정하지 않는다. 금속에서 전이할 것은 폭 정규화, 실제 접촉시간, 힘–두께뿐 아니라 상태 변화 관측이라는 설계 방식이다. 금속의 분말 압밀 계수 전용 및 보편 닙 각 임계값은 **not found**. https://doi.org/10.1016/j.ijpharm.2021.120579 ; https://doi.org/10.3390/pharmaceutics14112399 .

## 5. 2021–2026 압연 자체의 최신 교훈: 축약 모델+관측+재료 이력 (c)

### 5.1 실험 조건과 파라미터의 종류를 함께 보존

| 출처·계수/조건 | 측정·추정 방식 | 범위 및 모델 실패의 의미 |
|---|---|---|
| Seppälä 등 (2026), μ | μ=0.2–0.5의 모델 민감도 탐색, 온도 오프셋 0, −50, −100, −150 °C 비교 | 직접 마찰 측정 범위가 아님. 비교에서 μ=0.3, −100 °C 조합이 선택되었으나 하중을 본 뒤의 보정이므로 독립 검증 아님. https://doi.org/10.1016/j.matdes.2026.115694 |
| 같은 연구, 변형률속도 | 명목 6패스의 Table 2 속도 범위 2.32–3.88 s⁻¹; 재결정 관련 Gleeble 응력완화 시험은 장비 제약으로 0.1 s⁻¹ | 압연 이력과 독립 시험의 속도 차이를 그대로 기록해야 함. 시험 전체 변형률 정의와 불확도는 원문 확인 후 교정 필요. https://oulurepo.oulu.fi/handle/10024/61048 |
| 같은 연구, 재결정 | Fig. 11–13에서 가정 비교 | 완전 재결정을 가정한 모델은 후반 힘을 낮게, 재결정 없음 가정은 초반 힘을 높게 예측하는 사례. 전 패스 단일 회복분율은 부적합할 수 있음. https://doi.org/10.1016/j.matdes.2026.115694 |
| Diener 등 (2022), $C_\ell$ | 갭 계측과 폭당 힘의 관계, 0.061 μm/(N/mm) | 해당 전극용 캘린더의 선형 기울기. 강판 압연기 강성에 전용하지 않음. https://doi.org/10.1002/ente.202101033 |
| Zhao, Hu, Liu (2023), 비대칭 냉간 실험 | 430 강, 원 시편 0.5 mm, 폭 80 mm, 작업롤 지름 88 mm, 저속 롤 4 m/min, 유화액, 명목 35% 압하의 세 패스 | 비대칭 속도·윤활의 영향 및 두 중립점. 고온 열간 대칭 모델의 수치 계수 전용 금지. https://doi.org/10.3390/ma16186286 |
| Idzik 등 (2024), 패스간 시간 | 설계 스케줄과 파일럿 실험에서 세 번째 패스 이후 약 30 s 지연 사례, Table 6 및 Fig. 8 | 스케줄 이탈이 미세조직/온도 예측을 바꿈. 그림의 모델 온도·두께를 실측으로 오인하지 않음. https://doi.org/10.1007/s10845-023-02115-2 |

기존 M109가 정리한 독립 열간 압축시험의 강종별 온도·변형률속도 영역과 롤 접촉/분무 HTC 조건을 유지한다(예: 독립 압축 데이터 https://data.mendeley.com/datasets/xm85449wg5/1 ; 접촉 HTC https://doi.org/10.4028/www.scientific.net/KEM.504-506.1043 ; 분무 HTC https://doi.org/10.1016/j.ijthermalsci.2018.10.026). 이번 관점에서는 중복 수치를 나열하지 않고 **계수의 출처 등급**을 데이터 구조에 넣는 것을 권고한다.

[제안] 각 계수는 value, unit, material, machine, measurementMethod, measuredOrInferred, calibrationDataset, uncertainty, supportDomain, provenanceURL을 갖는다. directMeasured / calibratedInverse / literaturePrior / assumed / fittedResidual을 구별한다. 보정된 값의 범위와 독립 측정 범위를 합쳐 보고하지 않는다. 특히 μ, 유동응력, 온도 오프셋이 모두 동일 힘 채널에 맞추어진 경우 셋을 개별 검증되었다고 표시하지 않는다. 근거: Seppälä 등 (2026), 위 DOI; 아래 §6의 모델 불일치 식별 연구.

### 5.2 미세조직·스케줄 최적화의 실제 전용 범위

Idzik, Krämer, Hirt, Lohmar (2024; online 2023), Journal of Intelligent Manufacturing 35, 1469–1490, https://doi.org/10.1007/s10845-023-02115-2 는 열·하중·미세조직 축약 모델을 사용하여 열간 압연 패스 계획에 심층 강화학습을 적용하고 실험실 스케줄을 수행한다. 보상에는 목표 두께, 결정립, 힘, 에너지 및 최종 기계적 성질과 관련된 항이 포함된다. 실험과 모델 스케줄 사이의 실제 지연을 논의한다. Table 6의 계획/실행 조건 및 Fig. 8의 모사 결과와 실제 소재 실험을 구분한다. 공개된 완전 패스별 실측 힘·실측 갭·계측 불확도 테이블은 **not found**.

[제안] 패스 스케줄의 설계는 물리 상태 전이와 분리한다. 상태 전이 함수는 고정하고 스케줄러가 각 패스의 목표 갭, 속도, 냉각·대기 시간을 제안하도록 한다. 실제 실행 중 변한 대기시간으로 상태 전이를 다시 계산한다. 최종 목표 달성만으로 중간 하중과 두께를 검증했다고 기록하지 않는다. 근거: 위 연구.

### 5.3 운영 영역을 단순 min/max가 아닌 조건 조합으로 정의

[제안] 유효 영역은 $\mathcal D=\{(\text{grade},T,\dot\varepsilon,\varepsilon,d,H/w,\Delta/R,\lambda_v,\mu,\ldots)\}$로서 개별 변수의 극값을 모아 만든 직육면체가 아니다. 다음은 승격 및 중단 정책의 예이며 논문이 보증한 범용 숫자가 아니다.

| 실패 또는 분포 이동 | 대응 | 근거 |
|---|---|---|
| 소재/강종/상태가 학습·재료시험 외부 | 미검증 외삽 상태; 독립 재료시험/새 검증 필요 | https://doi.org/10.2355/isijinternational.ISIJINT-2023-446 ; https://doi.org/10.1016/j.matdes.2026.115694 |
| 롤 갭 감소, 접촉 비원형·스탠드 변형 증가 | 원형 Hitchcock 근사를 중단하고 롤 접촉 고급 모델 승격 | https://doi.org/10.2355/isijinternational.ISIJINT-2017-623 |
| 비대칭 속도 또는 강한 장력 변화 | 두 계면/장력 동역학 모드로 승격 | https://doi.org/10.3390/ma16186286 ; https://doi.org/10.1016/j.jprocont.2021.07.002 |
| 패스 간 회복·재결정 영향 증가 | 이력 변수와 독립 재료계수 필요 | https://doi.org/10.1016/j.matdes.2026.115694 |
| 표면·중심 온도 차 또는 측면 냉각 영향 | 평균 → 1D → 다차원 열 모델 | https://doi.org/10.1007/s10845-023-02115-2 ; https://doi.org/10.1016/j.matdes.2026.115694 |
| 가열·냉각·회복이 큰 다공성 소재 | 별도 압밀·회복 모델 | https://doi.org/10.1002/ente.202101033 ; https://doi.org/10.3390/pharmaceutics14112399 |
| 물림·이탈 피크가 평가 목표 | 정상부 평균 모델만으로 판정하지 않음 | https://doi.org/10.2355/isijinternational.ISIJINT-2022-438 |

특정 소재 및 설비에서 위 승격 경계를 정량적으로 검증한 공통 통합 기준은 **not found**.

## 6. 기계학습·통계에서 가져올 것은 무엇인가

### 6.1 순수 데이터 모델 대신 물리 잔차의 제한적 보정

최근 연구들:
- Wan, Zhang, Yin, Tian, Li (2024), Journal of Manufacturing Processes 129, 253–260, https://doi.org/10.1016/j.jmapro.2024.08.053 : 산업 열간 후판에서 이론 압연력의 온라인 적응/보정 사례.
- Niu, Zhang, Yang, Huang (2025), ISIJ International 65, 97–103, https://doi.org/10.2355/isijinternational.ISIJINT-2023-446 : 전이학습과 Inception–LSTM 계열 모델의 압연력 예측 사례. 강종/공장별 분포 이동 대응 방향을 참고하되 훈련에 없는 재료·독립 센서 검증까지 증명한 것은 아니다.
- Dong 등 (2024), Expert Systems with Applications 245, 123047, https://doi.org/10.1016/j.eswa.2023.123047 : 물리 지식과 신경망 결합의 압연력 예측 연구.
- Shang 등 (2025), Journal of Manufacturing Processes 151, 655–678, https://doi.org/10.1016/j.jmapro.2025.07.054 : 구성식과 순차 신경망 등을 결합한 연구. 현재 예측에 미래 패스 관측을 사용하는 양방향 구조는 오프라인 재구성에서만 허용하거나 입력 마스킹을 검증해야 한다.
- Duanmu, Fu, Guo (2026, online 2026-09-29), Ironmaking & Steelmaking, https://doi.org/10.1177/03019233261492582 : 물리 모델 보정과 데이터 모델의 최근 연구. 공개 색인/초록 확인에 한정되어 상세 성능, 독립 시험 분할 및 계측 데이터는 **not found**.
- Karniadakis 등 (2021), Nature Reviews Physics 3, 422–440, https://doi.org/10.1038/s42254-021-00314-5 : 분야 일반의 물리 정보 기반 기계학습 개관. 물리 제약이 유용할 수 있다는 방법론적 참조이지 압연기의 검증 증거는 아니다.

[제안] 최소 모델의 물리식을 교체하기 전에 같은 장비/강종에서 예측 잔차 하나를 관리한다.

$$
F_{\rm model}(g,u)=F_{\rm phys}(g,u)\exp(b),\qquad
b_{k+1}=(1-\alpha_b)b_k+\alpha_b\ln(F_k^{obs}/F_k^{phys}).
$$

$F$[N], $b$[1], $\alpha_b$[1] ($0<\alpha_b\le1$), 분모는 동일 패스 입력의 보정 전 물리 예측 힘이다. 양의 힘의 안정 구간에서만 사용한다. 이 식은 최근 적응 모델 사례를 참고한 **본 보고서의 설계 예시**이며 Wan 등의 원식을 인용한 것이 아니다. 보정은 관측 이후 다음 패스/다음 코일에서만 적용하고, 공동 검증 동안 계수는 동결한다. 추정 $b$를 독립적인 μ 또는 소재 유동응력으로 해석하지 않는다. 외삽·센서 고장·비정상 상태에는 적응을 중지하며 보정 한계는 개발 데이터에서 사전 등록한다. 힘 보정을 연립 갭 계산의 내부에 넣어야 두께와 힘이 일관된 해가 된다. 근거: Wan 등, 위 DOI 및 물리 정보 기반 학습의 일반 문헌.

[제안] 잔차 모델을 검증할 순서는 물리만 → 단일 보정 → 소재별 보정 → 복잡한 순차 모델이다. 새 모형은 동일 입력의 그룹 단위 미사용 데이터에서 오차, 편향, 외삽률, 계산시간과 제약 위반률을 함께 비교한다. 직접 비교한 대상 시스템의 결과는 **not found**.

### 6.2 계수 식별과 모델 불일치를 분리

[확립된 문제 설정] Brynjarsdóttir, O'Hagan (2014), Inverse Problems 30, 114007, https://doi.org/10.1088/0266-5611/30/11/114007 는 모델 불일치를 고려하지 않은 파라미터 추정의 문제를 분석한다. 측정 $y$에 대해

$$
y=f(u,\theta)+\delta(u)+\epsilon
$$

로 표현하면 $f$는 물리 모델, $\theta$는 계수, $\delta$는 모델 구조의 불일치, $\epsilon$은 측정 오차이다. 항의 단위는 동일 관측 단위[N, m, K 등]이다. $\theta$와 $\delta$를 힘 채널 하나로 자유롭게 보정하면 물리 계수와 잔차의 구별이 불충분할 수 있다. 2026년 Seppälä 등의 마찰–온도 오프셋 탐색은 압연에서 실제로 주의해야 할 예이다. https://doi.org/10.1016/j.matdes.2026.115694 .

[제안] 계수 감도 행렬 $J_{ij}=\partial f_i/\partial\theta_j$를 측정 단위와 계수 스케일로 정규화하여 특이값·순위·조건수를 검사한다. 독립 갭 교정, 소재 압축시험, 온도/힘/토크/슬립을 이용해 관측 채널을 확장한다. 정규화 감도가 거의 같은 방향이면 단일 힘 자료로 각각의 계수를 식별했다고 승인하지 않는다. 전체 공장 프로필에서 필요한 최소 실험 개수와 보편 조건수 컷오프는 **not found**.

### 6.3 최근 분포 이동 연구: 예측구간은 안전 보증이 아니다

Gibbs, Candès (2021), Advances in Neural Information Processing Systems 34, Adaptive Conformal Inference Under Distribution Shift, https://papers.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; 같은 저자의 2024년 JMLR 25(162), https://www.jmlr.org/beta/papers/v25/22-1218.html ; Zaffran 등 (2022), ICML, PMLR 162, https://proceedings.mlr.press/v162/zaffran22a.html . 이 연구들은 순차 데이터 및 변화하는 분포에서 예측구간을 다루는 통계적 접근이다. 장기적/주변적 포함률에 관한 보장을 개별 강종 또는 위험한 패스에 대한 조건부 정확성으로 바꿔 해석해서는 안 된다.

[제안] 코일/시편 단위로 보정한 결합 오차 점수:

$$
s_j=\max_{i\in\mathrm{passes}(j)}\max\left(
\frac{|\hat F_{ji}-F_{ji}^{obs}|}{B_F},
\frac{|\hat h_{ji}-h_{ji}^{obs}|}{B_h}\right).
$$

$B_F$[kN], $B_h$[mm]는 용도 기반 사전 모델 오차 예산; 각 힘/두께 오차는 동일 단위로 바꾼다. $s_j$[1]은 코일 j의 최대 정규화 오차. 별도 보정 코일 $n_c$개에서 점수를 정렬해 $k=\lceil(n_c+1)(1-\alpha)\rceil$번째 순서통계량 $q$를 정한다. $0<\alpha<1$은 미포함 목표 비율; $k>n_c$면 유한 상한을 근거 없이 지정하지 않는다. 교환가능성이 성립하는 그룹을 가정한 split conformal의 응용 제안이며, 패스별 독립성을 가정하지 않는다. 완전한 상이 강종의 분포 이동에서는 이 가정을 보증할 수 없다. 위 통계 연구를 방법론 근거로 삼는다.

$$
\widehat{\rm coverage}=\frac{1}{N_{\rm test}}\sum_j\mathbf1(s_j\le q).
$$

분모는 독립 미사용 코일/시편 수이며 센서 샘플 수가 아니다. 예측구간 폭도 N, m 또는 위 정규화 단위로 별도 보고한다. $q$가 크면 포함률이 높아도 제품 허용오차를 만족하지 않을 수 있다. 물리 승인 기준 $B_F,B_h$와 불확도는 아래 §8에서 별도로 유지한다. 특정 압연 데이터에서 이 점수의 실제 커버리지 및 필요한 보정 그룹 수는 **not found**.

## 7. 공개 패스 데이터: 이번 관점에서 발견한 추가 자료 (d)

### 7.1 Oulu대 2026년 6패스 실험 — 신규 수치 표, 힘·온도·시간

Oskari Seppälä, Joonas Ilmola, Antti Kaijalainen, Jari Larkiola (2026), Materials & Design 263, 115694. https://doi.org/10.1016/j.matdes.2026.115694 ; 기관 저장소 https://oulurepo.oulu.fi/handle/10024/61048 ; 공개 PDF https://oulurepo.oulu.fi/bitstream/handle/10024/61048/nbnfioulu-202602231923.pdf?sequence=1 .

이 연구는 소형 실험용 역전 압연에서 소재별 미세조직과 하중 예측을 분석한다. Table 1은 화학조성, Table 2는 계획 스케줄, Table 3은 실제 기록된 패스 힘·온도·시간이다. B4의 B강은 논문 Table 1에서 C 0.078 wt%, Nb 0.053 wt%로 보고된다(분모는 강 조성의 질량). 여기서는 실제 관측과 명목 두께를 고의로 나누어 전사한다. B4 중심 열전대 온도는 두께 평균이 아니다.

| 패스 | 명목 입→출 두께 [mm], Table 2 | 실제 평균 분리력 [kN], Table 3 | 실제 패스 온도 [°C], Table 3 | 패스 시간 [s] | 이후 패스간 시간 [s] |
|---:|---:|---:|---:|---:|---:|
| 1 | 40→30.5 | 254.6 | 1210 | 0.36 | 15.44 |
| 2 | 30.5→24.4 | 247.3 | 1169 | 0.38 | 13.06 |
| 3 | 24.4→19.5 | 285.3 | 1125 | 0.46 | 13.40 |
| 4 | 19.5→15.6 | 319.9 | 1079 | 0.50 | 13.86 |
| 5 | 15.6→12.5 | 368.7 | 1026 | 0.60 | 15.44 |
| 6 | 12.5→10 | 429.8 | 968 | 0.74 | 8.10 (이후 급랭 전) |

출처: 위 PDF, Table 2(p.3), Table 3(p.5), Fig. 3–4의 기록과 비교. PDF의 텍스트 추출을 확인했으나 페이지 스크린샷 요청에서 캐시 오류가 발생하여 표 이미지의 별도 시각 대조는 못 했다. 따라서 원문 위치를 명기했으며 데이터 라이브러리 수입 전에 표를 원본과 재대조할 것을 권고한다. 위 명목 두께를 출측 두께 실측이라고 주장하지 않는다. Table 3의 시간을 다음 패스 사이 지연으로 해석하되 실제 제어 이벤트 파일 구축 시 타임스탬프 정의를 재확인한다.

추가 비교: B3의 네 패스 평균 힘은 204.5, 238.4, 268.6, 325.9 kN이고 명목 시작 두께는 24.4 mm이다(Table 2–3). A4의 여섯 패스 평균 힘은 352.2, 328.0, 343.9, 383.6, 451.9, 539.6 kN이다(Table 3). A4의 초기 온도 기록은 완전하지 않다. 서로 다른 시작 온도와 시험 이력으로 인해 A/B 차이를 Nb의 순수 인과효과로 평가하지 않는다. 출처: 같은 DOI 및 PDF.

| 필요한 관측/입력 | 확인 수준 |
|---|---|
| 실제 패스 평균 힘 및 패스별 시간·온도 | Table 3 수치. Fig. 3의 시간 이력 예시, Fig. 4의 비교, Fig. 8의 모사와 관측 비교 |
| 원시 힘/온도 시계열 파일 | 저자는 데이터의 요청 가능성을 명시하나 직접 공개된 파일은 **not found** |
| 패스별 독립 실측 입측·출측 두께 | 명목 Table 2와 구별되는 독립 데이터 **not found** |
| 독립 실제 무부하 갭, 롤 반경/속도 및 폭 이력·강성의 완전한 입력 패키지 | 이번 조사에서 충분한 수치 확인 **not found** |
| 힘/두께/온도 센서 교정의 합성·확장불확도 | **not found** |

자료 위치와 모든 표의 출처: https://doi.org/10.1016/j.matdes.2026.115694 ; https://oulurepo.oulu.fi/handle/10024/61048 . 따라서 B4는 **명목 기하·온도 조건에서 힘의 다패스 변화 재현을 검사하는 후보**이다. 독립 갭에 의한 두께 예측 검증 및 완전 입력이 갖춰진 힘 검증을 통과한 자료가 아니다. 실제 온도를 강제하는 시험과 열을 함께 전파하는 시험은 별도로 구분한다.

### 7.2 기존 M109의 Udofia 데이터 경로 보완 — 다운로드 링크 발견

Udofia, Messer, Greivel, Newman, Thomas (2025), Metals 15, 1346, https://doi.org/10.3390/met15121346 ; https://www.mdpi.com/2075-4701/15/12/1346 . 기존 보고서 §7.4의 집계표는 반복하지 않는다. 새로 확인한 사실은 논문의 Data Availability / Supplementary Materials 문구에서 전체 데이터의 별도 공개 경로를 제시한다는 점이다.

**보충자료 경로: https://www.mdpi.com/article/10.3390/met15121346/s1**

이번 조사에서 해당 링크로 실제 첨부 파일 다운로드·내용 파싱을 완료하지 못했다. 따라서 기존 보고서의 "개별 코일별 전체 행 CSV not found"는 "저자 공개 경로 발견; 파일 접근과 스키마 검증은 미완료"로 보완한다. 파일의 실제 확장자, 개별 코일 ID, 파일 해시, 각 패스의 조인 가능성, 원시 센서 불확도는 **not found**. 기존 원문 파일은 수정하지 않는다.

[조건부] 논문의 데이터 집합은 7,797 코일, 38,980 레코드, 10 강종이며, 보고 범위는 입측 두께 1.87–35.6 mm, 출측 1.51–27.83 mm, 힘 4.8–38.1 MN, 온도 1091–1306 K이다. 본문 §3.3에서 속도 정보의 생성 방법을 설명하므로 전 스탠드 속도를 모두 독립 측정된 센서로 취급하지 않는다. 마지막 스탠드의 속도 실측을 이용해 앞 스탠드 속도를 질량흐름으로 추산하는 정보는 입력 데이터의 출처 태그에 반영해야 한다. 출처: 같은 논문 Table 1 및 §3.3. 5스탠드의 단순 완전 조합이면 38,985개이므로 총 레코드의 차이 원인은 파일 확인 전 **not found**.

저자 회귀식의 한 형태는 차원을 명시해

$$
F_{\rm emp}=113.1\ {\rm MPa}
\left(\frac{\dot\varepsilon}{1\ {\rm s}^{-1}}\right)^{0.3141}
wL
$$

로 표시할 수 있다. 이때 $w,L$[m]이면 결과 N, $w,L$[mm]와 계수를 N/mm²로 표현해도 결과 N이다. 보고 적합도 $R^2=0.946$ (논문의 해당 적합 모델 및 데이터에 대한 지표). $R^2$는 동일 표본의 평균 대비 잔차 제곱합의 설명 정도이며 센서 정확도나 새 강종의 예측 오차 보증이 아니다. 출처: 같은 논문 Eq. 47–48 및 관련 결과. 서로 상관된 스탠드별 온도·변형률·속도 때문에 적합식의 지수만으로 속도 개입의 인과 효과를 인정하지 않는다.

[제안] 보충 파일의 접근이 가능해지면 (i) 코일 및 스탠드 ID, (ii) 실제/계산 속도, (iii) 실제 출측 두께/목표 두께, (iv) 압연력 및 단위, (v) 강종과 온도, (vi) 갭/장력/롤 반경, (vii) 결측·중복·센서 교정 기록을 검사한다. 갭이 없다면 힘 조건부 재현에만 사용하고, 측정된 출측 두께를 입력과 예측 정답으로 동시에 사용하지 않는다. 실제 원자료 검증 결과는 **not found**.

### 7.3 냉간 비대칭 연구: 힘·토크의 동시 검증

Zhao, Hu, Liu (2023), Materials 16, 6286, https://doi.org/10.3390/ma16186286 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10532530/ .

- 실험: 430 스테인리스강, 초기 시편 두께 0.5 mm, 폭 80 mm, 작업롤 직경 88 mm, 저속 롤 4 m/min, 명목 35% 압하의 3패스 역전 냉간 압연; 원문 §4.
- Fig. 20–23: 모델과 실험 힘/토크 비교. 일부 조건의 힘·토크는 안정 구간 여러 측정점(30개)을 평균하여 비교한다.
- 명목 35%를 세 번 적용할 경우 계산 두께는 0.325, 0.21125, 0.1373125 mm이다. 이는 본 보고서의 수학적 계산이며 실측값이 아니다.
- 원시 수치 표로부터 같은 구간의 실측 출측 두께·분리력·두 토크·부하 갭을 모두 얻는 자료, 계측 불확도 및 그림 원시 수치 파일은 **not found**.

위 논문의 그림은 비대칭 힘 모델의 검증 후보지만 열간 압연의 정확도 승인 증거가 아니다. 그림에서 디지털화한 값은 원본 센서 데이터와 분리하고 축 판독 불확도를 기록한다. 힘뿐 아니라 두 롤 토크를 비교하는 설계만 전이한다.

### 7.4 후판 공정의 머리부 충격과 평균값 분리

Jiao, He, Gao, Wang, Zhang, Hao (2023), ISIJ International 63, 660–669, https://doi.org/10.2355/isijinternational.ISIJINT-2022-438 ; https://www.jstage.jst.go.jp/article/isijinternational/63/4/63_ISIJINT-2022-438/_html/-char/ja .

원문 Table 3의 계산 스케줄과 Table 4의 두께 관련 결과, Fig. 10의 실제 힘 파형을 별개로 취급한다. 후판의 폭변화/회전 및 물림 충격은 일정 폭 정상부 스트립 모델과 다르다. 평균 힘의 정확도가 피크 하중 정확도를 보증하지 않는다는 교훈을 준다. 원시 공동 행 데이터와 각 계측 채널의 불확도는 **not found**. 시간 파형을 검증 목표로 선택할 때의 원자료 경로 후보이다.

### 7.5 배터리 공개 데이터: 전후 소재 상태를 연결하는 형식의 참고

Guk 등 (2026), Data in Brief 64, 112433, https://doi.org/10.1016/j.dib.2025.112433 ; 데이터 저장소 버전 4 (2025), https://data.mendeley.com/datasets/c62yn37d9h/4 . 데이터 논문과 저장소에서 캘린더링 전후의 전극 특성 및 초음파 관련 데이터의 공개를 확인했다. 예시 경로는 Anode/GA_1 및 Cathode/NMC622_1 하위의 before-calendering.json / after-calendering.json 형태이며 샘플 ID를 중심으로 전후 상태를 연결한다. 메타데이터의 웹 속도, 롤 갭, 코팅 질량/면적, 두께 및 밀도 단위를 파일마다 점검해야 한다. 속도 단위의 차이도 원자료 import 시 검사 대상이다.

[조건부] 공개 스키마는 전극의 상태 및 후속 계측을 검토하는 데 유용하지만 힘 센서 원시 데이터, 같은 소재의 실제 부하 갭 및 교정 불확도는 **not found**. 이번 조사에서 저장소의 개별 JSON 파일 다운로드·수치 재계산까지 완료하지 않았다. 후속 초음파나 출측 두께는 이후 측정이 가능해진 관측값이며 사전 공정 개입의 독립 입력으로 쓰면 안 된다. 출처: 위 논문 및 저장소.

### 7.6 데이터 증거의 정리

| 자료 | 신규성 | 힘 관측 | 실제 두께 | 독립 갭/완전 불확도 | 사용 가능 수준 |
|---|---|---|---|---|---|
| Seppälä 2026 Table 3 | 신규 다패스 표 | 수치 6패스 | 명목 두께만 확보 | not found | 조건부 force replay 후보. https://doi.org/10.1016/j.matdes.2026.115694 |
| Udofia 2025 supplementary | 기존 논문의 추가 공개 경로 | 논문 집계; 개별 파일 미검사 | 논문 집계; 개별 파일 미검사 | not found | 파일 확보 후 코일 단위 평가 후보. https://www.mdpi.com/article/10.3390/met15121346/s1 |
| Zhao 등 2023 | 신규 냉간 비대칭 | 그림·비교 | 명목 조건과 실측 구별 필요 | not found | 두 토크 포함 조건부 검증. https://doi.org/10.3390/ma16186286 |
| Jiao 등 2023 | 신규 후판 동역학 | 실제 파형 그림 | 표의 설계/관측 구별 필요 | not found | 피크와 정상부의 별도 시험. https://doi.org/10.2355/isijinternational.ISIJINT-2022-438 |
| Guk 등 2026 | 인접 전극 원자료 공개 경로 | not found | 전후 메타데이터 | not found | 전극용 상태 연결/회복 계측 형식 참고. https://data.mendeley.com/datasets/c62yn37d9h/4 |

**공개 완전 자료의 최종 판정: 동일 소재의 각 패스마다 실제 독립 갭·실측 입출 두께·실측 힘·속도·독립 유동응력·냉각 경계·교정 불확도를 모두 제공하는 자료는 이번 조사에서 not found.** 신규 문헌의 공개 표와 첨부 경로 발견은 의미 있지만 그 빈칸을 임의의 센서 정밀도 또는 보정값으로 채우지 않는다.

## 8. Held-out 검증 계약 — 통계·항공우주 검증 분야의 전용 (e)

### 8.1 용도와 판정 규칙부터 동결

NASA-STD-7009B (2024), Standard for Models and Simulations, https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; NASA-HDBK-7009 (2026년 공개 페이지의 B판), https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 . 모델 사용 목적, 입력·출처, 검증 및 수용 기준의 기록을 참고한다. 이는 압연 설비의 법적 인증 표준을 뜻하지 않는다. NIST TN 1297의 합성/확장불확도와 ASME V&V 20의 특정 물리 변수 검증 접근도 참고한다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

[제안] 계약은 세 계층으로 나눈다.

| 시험 | 예측 입력 | 보류 관측 | 판정 범위 |
|---|---|---|---|
| V1 조건부 힘 | 실제/명목 기하 및 실제 온도, 독립 재료계수 | 각 패스 실제 힘 | 해당 기하가 실측이면 조건부 힘 재현; 명목뿐이면 더 낮은 증거 등급 |
| V2 두께–힘 연성 | 초기 실측 두께, 실제 독립 갭, 롤 속도/장력/온도, 독립 강성·재료 모델 | 실제 출측 두께와 힘 | 갭과 힘의 연립 해 검증 |
| V3 연쇄 물리 | 초기 상태 및 모든 외부 경계 입력, 패스간 시간/분무/공랭, 이후 패스에 예측 상태만 전달 | 패스별 실제 힘·두께·온도·속도 및 최종 소재 상태 | 전체 pass-to-pass 검증 |

V1에 실제 다음 패스 온도와 출측 두께를 제공하는 것은 조건부 힘 예측에 허용할 수 있지만 V3 검증으로 계산하지 않는다. 이 구분은 신규 Oulu 연구의 계획 두께/실제 기록, Idzik의 스케줄 이탈 사례를 참고한 설계이다. https://doi.org/10.1016/j.matdes.2026.115694 ; https://doi.org/10.1007/s10845-023-02115-2 .

### 8.2 현재 공개 자료를 이용한 검증 후보의 명시

**공개 자료 후보 A: Seppälä B4**. §7.1 표의 6패스 명목 두께와 실제 패스 시간/온도 이력을 사용한다. 이 연구의 보고된 힘은 이미 열람했으므로 이번 조사에서 사전 블라인드 held-out이라고 주장하지 않는다. 이미 하중을 활용한 저자 보정 μ 및 온도 오프셋을 그대로 넣으면 해당 논문의 보정 재현이다. 초기 폭/롤/갭·독립 재료곡선 등 입력 패키지를 확보하지 못하면 V1도 미완료로 표시한다. 출처: https://doi.org/10.1016/j.matdes.2026.115694 .

**공개 자료 후보 B: Udofia 보충자료**. 데이터 파일을 확보하고 코일 ID가 검증되면 시계열/코일 단위로 학습·튜닝·보정·시험 그룹을 동결한다. 예측 목표는 각 스탠드 분리력[kN]이다. 실제 갭 및 교정 정보가 있으면 V2로 확장하며 없으면 V1에 한정한다. 이 조사에서 데이터 파일이 열리지 않았으므로 독립 코일의 행을 지정하거나 실행된 오차를 보고하지 않는다. https://www.mdpi.com/article/10.3390/met15121346/s1 ; https://doi.org/10.3390/met15121346 .

### 8.3 실제 독립 검증을 위한 새로운 시편 이력: B5 제안

[제안; 실측 자료 또는 안전 운전 지시가 아님] Oulu 연구의 B4 명목 6패스 경로에서 착안하되, 독립된 B강 로트의 새 시편 B5를 구한다. 다음 명목 조건은 시험 설계 예시이며 원문 B4를 따라잡도록 정한 것이지 현재 장비의 운전 보증이 아니다. 시험 책임자가 물림·최대 힘·토크·온도·소재 안전조건을 승인하고 실제 값을 독립 계측하여 입력 파일을 만든다. 근거: Seppälä 등 (2026), Table 1–3, https://doi.org/10.1016/j.matdes.2026.115694 .

| 시점 | 사전 설정할 명목 경로 및 독립 입력 이력 | 봉인할 관측값 |
|---|---|---|
| 시작 | B4와 같은 재료계열, 새 로트 B5, 초기 40 mm 명목 두께, 실제 초기 H/w/m/T(z), 독립 소재곡선, 롤 반경/강성/갭 교정 | 별도 중심/표면 온도와 입측 두께 확인 채널 |
| 패스1 | 출측 목표 30.5 mm, 실제 무부하 환산 S1(t), 실제 양 롤 rpm·장력·속도·냉각 경계. 명목 패스 후 15 s 대기 | F1(t), h1(t), T1(t), 속도 |
| 패스2 | 목표 24.4 mm, 실제 S2(t) 및 입력 이력. 명목 패스 후 13 s 대기 | F2(t), h2(t), T2(t) |
| 패스3 | 목표 19.5 mm, 실제 S3(t) 및 입력 이력. 명목 패스 후 13 s 대기 | F3(t), h3(t), T3(t) |
| 패스4 | 목표 15.6 mm, 실제 S4(t) 및 입력 이력. 명목 패스 후 14 s 대기 | F4(t), h4(t), T4(t) |
| 패스5 | 목표 12.5 mm, 실제 S5(t) 및 입력 이력. 명목 패스 후 15 s 대기 | F5(t), h5(t), T5(t) |
| 패스6 | 목표 10 mm, 실제 S6(t) 및 입력 이력. 이후 실제 냉각 경계 별도 기록 | F6(t), h6(t), T6(t), 최종 소재 상태 |
| 전체 | 실제 시각, 시편 좌표, 주변 온도, 물/접촉 조건, 보정된 재료와 설비 계수, sensor calibration 및 파일 해시 | 봉인된 모든 출력 및 계측 불확도 |

대기 시간은 위 B4 기록을 반올림한 명목 시험 설계 값이며 관측값이나 공장 지정 기준이 아니다. 예측은 V3에서 패스1의 예측 두께·온도·미세조직을 패스2에 전달하며 실제 h1/T2를 몰래 주입하지 않는다. V1에서는 실측 h/T를 입력으로 제공하여 힘 모델의 구조적 오차를 분리한다. 실제 갭/속도/강성/계수의 수치 이력은 시험 전 입력 담당자가 제공해야 한다. 현재 이 새 실험의 입력 파일 및 관측 결과는 **not found**. 완전한 수치 블라인드 검증을 수행했다고 주장하지 않는다.

### 8.4 오차 단위, 불확도와 허용오차를 결과 보기 전에 결정

[정의/제안] 패스별 안정부 평균의 창, 중량/길이/시간 가중 여부, 피크 검증 필요성을 사전에 지정한다. $N_p$는 유효한 독립 소재–패스 관측 수이다.

$$
e_{F,i}=(\hat F_i-F_i^{obs})/10^3\quad[\mathrm{kN}],\qquad
e_{h,i}=10^3(\hat h_i-h_i^{obs})\quad[\mathrm{mm}],\qquad
e_{T,i}=\hat T_i-T_i^{obs}\quad[\mathrm{K}],
$$

$$
{\rm RMSE}_y=\sqrt{\frac1{N_p}\sum_i e_{y,i}^2},\qquad
{\rm Bias}_y=\frac1{N_p}\sum_i e_{y,i},\qquad
{\rm MaxAE}_y=\max_i|e_{y,i}|.
$$

분모는 해당 평가의 유효 소재–패스 수이며 독립 코일 수와 별도로 보고한다. 힘의 상대오차를 추가할 때는 $100(\hat F-F^{obs})/F^{obs}$[%]로 정의하고 관측 힘이 0인 공회전에서는 사용하지 않는다. 피크 하중의 오차 단위는 kN이되 안정부 평균과 별도 지표이다. 앞의 정의는 본 보고서의 평가 계약이며 물리 계측 검증 원칙의 참조는 NASA-STD-7009B 및 NIST TN1297이다. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

[제안] 허용오차 $B_y$는 시뮬레이터 사용 목적에서 역으로 정한다. 예를 들어 고객 두께 공차가 ±0.20 mm이고 모델 몫을 공차의 1/2로 사전 승인하면 $B_h=0.10$ mm이다. 파일럿 설비의 독립 설계 하중 기준이 400 kN이고 계획 용도의 모델 오차 몫을 5%로 승인하면 $B_F=20$ kN이다. 이 숫자는 **가상의 계약 예시**이며 실제 B5 장비의 안전 한계·공차가 아니다. 온도 허용오차는 소재 유동응력/재결정 예측의 허용 민감도 및 센서 불확도에서 정하고 실제 값은 **not found**. 실제 관측 결과를 열어 본 뒤 위 예시를 조절하여 합격시키지 않는다.

$$
u_{\rm val}^2 \simeq J\Sigma_{\rm in}J^\mathsf T+u_{\rm obs}^2+u_{\rm num}^2
$$

독립성을 가정한 스칼라 관측량의 예. $J$는 입력 감도, $\Sigma_{\rm in}$ 입력 공분산, $u_{\rm obs},u_{\rm num}$ 관측 및 수치 표준불확도, $u_{\rm val}$은 해당 오차와 동일 단위. 의존성이 있으면 공분산 항을 포함한다. $U_{\rm val}=k_{\rm cov}u_{\rm val}$, 포함인자 $k_{\rm cov}$와 분포/자유도는 계측 근거에 따라 사전에 정한다. 출처: NIST TN1297 §5–6, 위 URL 및 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

본 보고서의 보수적 판정 제안:
- 합격: 사전에 지정된 모든 필수 관측에서 $|e_y|+U_{\rm val,y}\le B_y$.
- 불합격: 필수 관측 중 $|e_y|-U_{\rm val,y}>B_y$가 존재.
- 그 외: 판정 보류. 입력 누락, 계수 외삽, 불확도 미확정, 해 미수렴도 보류로 기록.

이는 NIST 또는 NASA가 압연에 직접 요구하는 수치 규정이 아니다. 센서 사양표의 분해능과 측정 불확도, 표본 평균의 표준편차를 혼동하지 않는다. 실제 B5의 $U_{\rm val}$, 예측오차 및 판정은 **not found**.

### 8.5 데이터 분리와 모델 동결

[제안] 개별 행의 무작위 분할 대신 로트/코일/일자 단위 그룹 분리를 우선한다. 실제 운영의 다음 시점 예측이라면 시간 순서대로 미래 그룹을 보류한다. 새 강종 전이는 in-domain과 별개 시험으로 다룬다. 보정 데이터에서 맞춘 잔차 모형의 계수·변수 스케일·하이퍼파라미터·외삽 감지법·안정구간·제외 규칙을 포함해 전부 동결한다. 시험 그룹에서 수정하면 해당 그룹을 개발 세트로 전환하고 새 시험 그룹을 사용한다. 예측 입력 이력 및 관측 파일 해시, 구현 버전, solver 설정, 물리 시간, 기준 승인 시각을 원장에 기록한다. 근거: 통계적 분포 이동 연구 https://www.jmlr.org/beta/papers/v25/22-1218.html ; NASA-STD-7009B https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; 전이학습 연구 https://doi.org/10.2355/isijinternational.ISIJINT-2023-446 .

## 9. 운영연구와 경제성: 물리 모델을 스케줄러와 분리

Torres, Greivel, Betz, Moreno, Newman, Thomas (2024), European Journal of Operational Research 314, 496–508, https://doi.org/10.1016/j.ejor.2023.10.005 : 직접 장입과 생산 스케줄링의 OR 모델 사례. Idzik 등 (2024), https://doi.org/10.1007/s10845-023-02115-2 : 물리·미세조직 및 강화학습을 결합한 패스 설계 사례. Gao, Wu, Zhou, Cao, Liu, Wang, Liu (2025), Journal of Manufacturing Processes 153, 138–150, https://doi.org/10.1016/j.jmapro.2025.09.007 : 물리 정보 기반 학습을 압연 스케줄/미세조직 관련 문제에 적용한 연구. Che 등 (2026), Journal of Manufacturing Systems 86, 356–375, https://doi.org/10.1016/j.jmsy.2026.03.012 : 최근 강화학습 기반 스케줄링 연구 사례. 연구 사례의 절감량을 이 프로젝트에서 재현할 수 있다는 근거는 **not found**.

[제안] 물리 엔진의 예측을 이용해 계획 변수 $u_i$를 고르는 최적화 문제의 예:

$$
\min_{\{u_i\}}\sum_i(c_{\rm el}E_i+c_wV_i+c_t\Delta t_i+C_{{\rm scrap},i})
$$

$$
F_i\le F_{\max,i},\quad |\mathcal M_{ij}|\le\mathcal M_{\max,ij},\quad
h_N\in[h_\mathrm{lo},h_\mathrm{hi}],\quad
T_i\in\mathcal T_i,\quad x_i\in\mathcal D_i .
$$

$E_i$[kWh], $V_i$[m³], $\Delta t_i$[s], 비용 계수 $c_{\rm el}$[통화/kWh], $c_w$[통화/m³], $c_t$[통화/s], $C_{\rm scrap}$[통화]. $F$[N], $\mathcal M$[N·m], $h$[m], $T$[K]. 전력계에서 $E_i=\int P_{\rm el}\,dt/(3.6\times10^6)$[kWh] (W·s를 kWh로 변환), $V_i=\int\dot V_wdt$[m³]. 중간 스탠드의 재료 조건과 장비 한계를 별도 제약으로 둔다. $\mathcal D_i$는 모델 유효 영역이다. 실제 비용 계수 및 설비 안전 한계는 해당 공장의 계약/계측/설계 자료에서 입력한다. 이 최적화식과 비용 항의 선택은 위 OR 및 패스 설계 연구를 참고한 프로젝트 제안이다.

안전 한계와 물리 지원 범위를 비용 가중치로 상쇄하지 않는다. 설비 한계에 가까운 해는 검증 불확도를 포함한 여유를 두고, 경계 밖 후보는 평가 보류 또는 고급 모델로 보내도록 한다. OR의 최적해, MPC의 추종 결과, 신경망의 회귀 적합도 모두 물리 정확도 승인과 다르다.

## 10. 공통 물리 엔진에서 권고하는 변경 명세

[제안] 기존 모델을 대체하지 않고 어댑터의 다음 계약을 확장한다.

| 구분 | 추가할 인터페이스 | 이유 |
|---|---|---|
| 소재 모델 | materialState, materialCurve, microstructureState, recoveryLaw | 강판/전극/분말이 다른 상태를 사용. https://doi.org/10.1016/j.matdes.2026.115694 ; https://doi.org/10.1002/ente.202101033 |
| 기계 모델 | gapCommand, gapPosition, loadedGap, standCompliance, rollContactModel | 설정과 관측 및 접촉 변형의 분리. https://doi.org/10.1115/1.4043575 ; https://doi.org/10.1002/ente.202101033 |
| 관측 모델 | sensorLocation, measuredOrDerived, sampleDelay, calibrationID, uncertainty | 같은 소재 구간의 관측 및 동기 보장. https://doi.org/10.1016/j.jprocont.2021.07.002 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
| 패스 업데이트 | solveForceGap, advanceCooling, advanceRecovery, advectSegment | 상태 연성·실제 물리 시간. https://doi.org/10.1007/s10845-023-02115-2 ; https://doi.org/10.1016/j.matdes.2026.115694 |
| 적응 모드 | frozenPhysics / boundedResidual / disabledOnOOD | 계수 추정과 잔차 보정 분리. https://doi.org/10.1016/j.jmapro.2024.08.053 ; https://doi.org/10.1088/0266-5611/30/11/114007 |
| 검증 계약 | inputHash, outputHoldoutHash, useCase, tolerance, uncertainty, gradeSplit, status | 수치 검증/실측 검증/실제 승인 분리. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
| 계획 인터페이스 | proposeSchedule, rejectUnsupported, hardConstraints, energyWaterLedger | 최적화가 물리 모델을 덮어쓰지 않도록. https://doi.org/10.1016/j.ejor.2023.10.005 ; https://doi.org/10.1007/s10845-023-02115-2 |

[제안] 최소 구현 순서:
1. 갭–힘 연립, 단위, 질량/열 장부, 독립 상태/관측 태그를 먼저 고정한다.
2. 2026 Oulu Table 2/3을 서로 다른 유형의 데이터로 등록하고 공개 보충자료(Udofia) 접근·스키마를 확인한다.
3. 실제 장비에서 독립 갭·힘·온도·유동응력의 시험 설계를 수행하고, 독립 다단 검증의 사전 계약을 등록한다.
4. 배터리/분말 어댑터는 같은 기계 API만 공유하고 재료 모델과 불확도를 분리한다.
5. 충분한 그룹 단위 검증 자료가 모인 뒤에만 적응/ML/최적화의 복잡도를 높인다.

필수 수치 단위시험은 무한 강성에서 $g\to S$, 강체 롤에서 $R'\to R$, 동일 폭·밀도의 체적유량 일치, 금속/다공성 소재별 질량 보존, 회복식에서 $\tau=0$일 때 $h=g$, 열경계 변경 후 시간 적분 수렴, 같은 상태·입력으로 저장/복원한 결과 일치이다. 이는 위 수식의 수학적 극한 또는 제안한 코드 시험이며 수행 결과는 **not found**.

## 11. 조사 한계, 미확인 항목, 채택 판정

- 기존 M109 원문을 GitHub에서 직접 열람하고 주요 식/문헌·데이터를 대조했다. Sims 등의 고전 문헌은 모델 인터페이스를 정의하기 위한 최소한만 재사용했다.
- 2021–2026 제어, 재결정, 배터리 캘린더링, 분말 압밀, 기계학습, 통계 검증 및 OR 문헌을 확인했다. 출판사 접근 제한이 있는 몇몇 최근 연구는 공개 초록/색인으로만 확인했으며 이를 독립 계수와 검증 결과의 근거로 확장하지 않았다. 확인된 2026 문헌이 해당 분야의 완전한 최신 목록이라고 주장하지 않는다.
- Oulu 공개 PDF는 텍스트 확인 및 표 위치 확인을 했으나 페이지 이미지 스크린샷 오류로 시각적 이중 대조가 되지 않았다. 수치 표를 데이터 원장에 편입하기 전 원문 확인이 필요하다.
- Udofia 보충자료 및 배터리 데이터 저장소의 공개 경로를 확인했지만 실제 파일 다운로드·파싱과 코일/샘플별 원자료 검사는 미수행이다. 원시 파일의 존재 여부와 다운로드 성공 여부를 동일하게 취급하지 않는다.
- 계수 전용의 정량적인 범용 컷오프, 모든 채널 교정 불확도, 독립 갭·실측 두께·힘·소재곡선·냉각 이력을 동시에 제공하는 완전한 패스 원자료, 독립 held-out 모델 실행 결과는 **not found**.
- 사용자가 개별 강종·공차·장비를 지정하지 않았으므로 대칭 금속 열간 압연을 기본으로 선택했다. 새 B5 검증 경로, 회복 관측식, 잔차 보정, 예시 허용오차와 스케줄 제약은 설계 제안이다. 실제 계측 결과나 특정 산업의 법적/안전 규정이 아니다.
- 최종 판정: **기본 모델 조건부 구현 후보 유지; 독립 두께–힘 검증 미완료; 이웃 분야의 상태·계측·검증 방법 채택 권고, 물성 계수 직접 전용 불승인.**

## 12. 이 관점이 우리 시스템에서 바꾸는 것 → 근거 URL (최종 대응표)

| 변화 | 근거 URL (전체 주소) |
|---|---|
| 금속과 전극의 공통 롤링 API는 유지하되 부하 갭·언로딩 후 두께·공극률·회복을 분리 | https://doi.org/10.1002/ente.202101033 ; https://doi.org/10.1016/j.ensm.2026.105482 ; https://doi.org/10.3390/pharmaceutics14112399 |
| 폭당 하중·접촉시간·소재 상태를 보존하고 분말 계수를 금속으로 이전하지 않음 | https://doi.org/10.3390/pharmaceutics14112399 ; https://doi.org/10.1016/j.ijpharm.2021.120579 ; https://doi.org/10.1016/j.ijpharm.2024.124366 |
| 두께–힘 연립 해와 독립 갭 계측, 장력·속도 지연을 연결 | https://doi.org/10.1115/1.4043575 ; https://doi.org/10.1016/j.jprocont.2021.07.002 ; https://doi.org/10.1016/j.isatra.2021.12.030 |
| 비대칭 및 과도 힘의 별도 프로필, 토크와 전력의 분리 | https://doi.org/10.3390/ma16186286 ; https://doi.org/10.2355/isijinternational.ISIJINT-2022-438 |
| 평균 온도에서 1D/다차원 열 및 패스 간 회복·재결정 이력으로 승격 | https://doi.org/10.1007/s10845-023-02115-2 ; https://doi.org/10.1016/j.matdes.2026.115694 |
| Oulu 6패스 실측 힘·온도·시간 표를 신규 검증 후보로 등록하되 명목 두께와 구별 | https://oulurepo.oulu.fi/handle/10024/61048 ; https://doi.org/10.1016/j.matdes.2026.115694 |
| Udofia 전체 데이터의 저자 공개 경로를 추가 확인 대상으로 지정, 파일 검증 전 승인 금지 | https://doi.org/10.3390/met15121346 ; https://www.mdpi.com/article/10.3390/met15121346/s1 |
| 전극 전후 데이터의 샘플 ID·단위·관측 구분을 다른 제조 어댑터에 적용 | https://doi.org/10.1016/j.dib.2025.112433 ; https://data.mendeley.com/datasets/c62yn37d9h/4 |
| 단순 물리 잔차 보정부터 시작하고 계수 식별과 구조 오차를 구별 | https://doi.org/10.1016/j.jmapro.2024.08.053 ; https://doi.org/10.2355/isijinternational.ISIJINT-2023-446 ; https://doi.org/10.1088/0266-5611/30/11/114007 |
| 코일/로트 단위 held-out 분리, 예측구간 포함률과 물리 허용오차를 분리 | https://papers.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://www.jmlr.org/beta/papers/v25/22-1218.html ; https://proceedings.mlr.press/v162/zaffran22a.html |
| 독립 입력·출력 봉인·센서 불확도·사전 오차 예산으로 승인, 미확인 시 보류 | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
| 물리·검증·스케줄 최적화를 분리하고 비용으로 안전/품질 제약을 상쇄하지 않음 | https://doi.org/10.1016/j.ejor.2023.10.005 ; https://doi.org/10.1007/s10845-023-02115-2 ; https://doi.org/10.1016/j.jmapro.2025.09.007 |
