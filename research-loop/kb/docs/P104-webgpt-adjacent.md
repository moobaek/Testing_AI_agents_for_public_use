---
id: P104-webgpt-adjacent
question_id: P104
domain: common-engine
source: webgpt-adjacent
title: 석고 가습 뒤 탈착 시 수분 이력의 복원
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 첫 가습 종료점 이외 탈착·열결합 미검증
---
# P104 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P104 · 이웃 분야 · 최근 동향
## 습도 반전 뒤 석고 탈착 예측: 인접 분야의 2021–2026년 방법과 이전 가능성

## 0. 범위와 결론

이 문서는 기존 연구 파일 research-loop/results/P104/webgpt.md의 일반 조사와 중복을 줄이기 위해, 직접 석고 연구를 다시 요약하기보다 건축물리·목재·시멘트계 결합재·토양물리·산업용 흡착 건조·제어·통계·머신러닝에서 같은 문제를 어떻게 다루는지 조사한다. 기존 보고서가 이미 다룬 석고 직접 자료, Künzel 계열 열·수분 방정식, ISO 12571/24353, EN 15026, 기존 석고 흡착 곡선은 배경으로만 취급한다.

**핵심 판단은 “구조는 이전 가능하지만, 계수와 석고 예측 정확도는 아직 입증되지 않았다”이다.**

1. 습도 반전 뒤의 수분량은 현재 상대습도만의 함수가 아니다. 이전 최고·최저 습도, 현재 젖음/건조 방향, 시편 온도, 내부 수분 분포와 외부 경계층이 함께 영향을 준다. 목질 섬유판의 2024년 모델은 scanning branch와 온도 의존성을 함께 넣어 벽체 실험을 재현했고, 2025년 알칼리 활성 결합재 연구는 일정 RH 단계에서도 단일 Fick 확산 가정이 장시간 질량 응답을 항상 설명하지 못함을 보였다. (Huttunen & Vinha, 2024, *Journal of Building Performance Simulation*: https://doi.org/10.1080/19401493.2023.2293847 ; Chidiac et al., 2025, *Construction and Building Materials*: https://doi.org/10.1016/j.conbuildmat.2025.141583)

2. 가장 실용적인 엔진 구조는 **경로 기억 상태 \(z_h\) + 온도 의존 평형 저장량 + 수분 의존 수송 + 열수지 + 온라인 상태 추정**의 조합이다. 단일 평균 등온선이나 단일 확산계수만으로 모든 습도 반전 경로를 설명한다고 가정하면 안 된다. (Huttunen & Vinha, 2024: https://doi.org/10.1080/19401493.2023.2293847 ; Willems, 2022, *International Journal of Thermal Sciences*: https://doi.org/10.1016/j.ijthermalsci.2021.107296 ; Chai et al., 2025, *Computers in Industry*: https://doi.org/10.1016/j.compind.2025.104274)

3. 공개된 반복 습도 실험 중 질량과 온도 계측을 함께 포함하는 가장 유용한 재료 수준 자료는 2024년 가문비나무 데이터다. 다만 온도는 질량을 잰 시편과 별도의 동종 시편에서 측정되므로, 같은 시편의 순간 질량–온도 상관을 검증하는 자료는 아니다. 석고에서 반복 RH 반전·시간별 질량·시편 내부 온도를 같은 시편에 동시 기록한 공개 데이터는 **not found**. (Richter et al., 2024, *Data in Brief* 55, 110686: https://doi.org/10.1016/j.dib.2024.110686 ; Mendeley Data v1: https://doi.org/10.17632/dbfdm6sy6x.1)

4. 목재·실리카겔·토양·알칼리 활성 결합재의 계수는 석고에 그대로 옮길 수 없다. 특히 석고의 자유수/흡착수와 결정수는 질량 기준에서 분리해야 한다. 2025년 석고 열분석 자료와 NASA의 저수증기압 자료는 가열 또는 진공 조건에서 결정수 손실이 흡습성 수분 변화와 혼동될 수 있음을 보여준다. (ACS, 2025: https://doi.org/10.1021/acsomega.5c03392 ; NASA NTRS, 2022: https://ntrs.nasa.gov/citations/20220010268)

5. 따라서 현재 프로젝트의 37점 첫 가습 종점 표는 유용한 **기준선**이지만, scanning curve·열적 지연·수분 의존 확산계수·흡착열을 독립 식별하는 자료는 아니다. 석고 고유의 \(D_\mathrm{eff}(u,T)\), 흡착열 \(q_s(u,T)\), 표면 물질전달계수의 독립 측정 범위와 동일 시편 온도–질량 데이터는 이 조사에서 **not found**.

---

## 1. 예측 대상과 의사결정 시점의 정의

### 1.1 “습도 반전 뒤 탈착 예측”의 운영 정의

결정 시점 \(t_0\)는 경계 상대습도 \(\phi_\infty(t)\)의 변화 방향이 바뀌는 시점으로 정의한다.

\[
\operatorname{sign}\left(\frac{d\phi_\infty}{dt}\right)_{t_0^-}
\ne
\operatorname{sign}\left(\frac{d\phi_\infty}{dt}\right)_{t_0^+}
\]

예를 들어 RH를 올리다가 내리기 시작하거나, 내리다가 다시 올리기 시작하는 순간이다. \(t_0\)에서 모델이 알아야 할 것은 현재 RH 하나가 아니라 다음의 상태다.

- 과거 RH 및 온도 이력: 모든 주요 turning point, 각 전환 시각, 각 전환점에서의 수분량.
- 현재 상태: 시편 질량, 표면·중심 온도, 가능하면 내부 수분 분포의 추정값.
- 현재 경계: 공기 RH·온도·유속, 표면 열·물질전달 조건.
- 재료·형상: 석고 배합/밀도/기공 구조, 시편 두께, 노출 면적, 표면 마감, 건조·가습 전처리.
- 향후 입력: 사용자가 제시한 RH·온도·유속 스케줄. 미래 측정값은 의사결정 시점에 사용할 수 없다.

관측 단위는 센서 행(row)이 아니라 **시편 × 재료 배치 × 형상 × 전처리 이력 × 습도 사이클**이다. 동일 시편의 연속 1분 측정치를 독립 표본처럼 무작위 분할하면 사이클 누출(leakage)이 생긴다. 반복 사이클 또는 시편 단위로 홀드아웃해야 한다. 반복 RH 실험과 경로 의존성이 실제로 관찰된 자료로는 Huttunen & Vinha(2024), Frandsen et al.(2025), Richter et al.(2024)가 있다. (https://doi.org/10.1080/19401493.2023.2293847 ; https://doi.org/10.1016/j.buildenv.2025.112695 ; https://doi.org/10.1016/j.dib.2024.110686)

### 1.2 예측값과 의사결정값

예측값은 한 개의 평형 수분량이 아니라 다음의 시간 궤적과 불확실성 분포여야 한다.

\[
\mathcal{Y}(t_0,H)=
\left\{
u(t_0+\tau),\
T_\mathrm{core}(t_0+\tau),\
T_\mathrm{surface}(t_0+\tau)
\right\}_{0\le \tau\le H}
\]

여기서 \(u\)는 기준 건조 고체 질량에 대한 물 질량비 \([\mathrm{kg/kg}]\), \(H\)는 예측 지평 \([\mathrm{s}]\)다. 파생 출력은 다음과 같다.

- 종료 잔류 수분 \(u(H)\) 및 목표 수분까지의 시간 \(t_{90}\) 또는 \(t_\mathrm{target}\).
- 사이클 시작/종료점의 질량 드리프트.
- 가습 시 온도 최대값과 그 시각, 탈착 시 온도 최소값과 그 시각.
- 각 예측값의 신뢰/예측 구간.

실제 의사결정은 RH·온도·유속 스케줄 \(a\)를 골라 잔류 수분 목표와 온도 제한을 만족시키는 문제로 둘 수 있다.

\[
a^\star=
\arg\min_a
\mathbb{E}\left[
c_E E(a)+c_t t_\mathrm{target}
+c_u\max(0,u(H)-u^\star)
\right]
\]

제약은 예를 들어 \(P(u(H)\le u^\star)\ge 1-\alpha\), \(P(T_\mathrm{max}\le T_\mathrm{lim})\ge 1-\beta\)로 둔다. 이는 이 보고서의 엔진 적용 제안이며, 석고에 대해 검증된 비용함수나 허용 확률은 **not found**다. 산업용 실리카겔 건조기의 2026년 연구는 경제적 MPC와 상태 추정을 결합해 운전 스케줄을 최적화하는 사례를 제공하지만, 비용 계수나 에너지 절감량을 석고 공정에 옮길 수는 없다. (Chai et al., 2026, *Computers & Chemical Engineering* 207, 109569: https://doi.org/10.1016/j.compchemeng.2026.109569)

### 1.3 석고의 질량 기준: 결정수를 자유수로 세지 말 것

흡습성 수분의 기준은 단순한 “105°C 오븐 건조 질량”으로 정의하지 않는 것이 안전하다. ASTM C1789-24는 석고 패널 수분 측정기 교정에서 수분 함량을 다루며 결정수(crystalline water)를 자유수/흡착수와 구분한다. 다만 이 표준은 동적 RH 사이클 질량 실험의 완전한 절차서가 아니라 수분 측정기 교정 표준이다. (ASTM C1789-24: https://www.astm.org/c1789-24.html)

2025년 ACS 연구는 석고의 열분석에서 온도 상승에 따라 수화수가 손실될 수 있음을 보고했다. NASA 자료는 수증기 분압 약 \(0.7\ \mathrm{Pa}\)의 진공 조건에서 석고 탈수에 걸리는 시간이 10°C에서 약 67일, 20°C에서 약 20일, 30°C에서 약 7일, 40°C에서 약 2일, 50°C에서 약 1일 수준으로 짧아지는 자료를 제시한다. 이는 일반 대기 조건의 보편적 속도상수가 아니라 **저수증기압 진공 환경**의 경계 사례다. (ACS, 2025: https://doi.org/10.1021/acsomega.5c03392 ; NASA NTRS, 2022: https://ntrs.nasa.gov/citations/20220010268)

따라서 이 보고서의 수분비는 다음처럼 정의한다.

\[
u_h(t)=\frac{m(t)-m_\mathrm{ref}}{m_\mathrm{ref}}
\]

- \(m(t)\): 시각 \(t\)의 시편 질량 \([\mathrm{kg}]\)
- \(m_\mathrm{ref}\): 결정상과 골격 질량을 바꾸지 않는 것으로 검증된 기준 질량 \([\mathrm{kg}]\)
- \(u_h\): 기준 질량당 흡습성 수분 \([\mathrm{kg/kg}]\)

결정수 상태가 변할 수 있는 온도·진공 영역에서는 별도 변수 \(n_\mathrm{crystal}\) 또는 상분율을 둬야 한다. 석고용으로 상변화 없이 기준 질량을 만드는 단일 보편 절차는 **not found**. TGA/XRD 또는 이에 상응하는 상분석으로 실험 전후 결정상 불변성을 확인하는 것을 권한다.

---

## 2. 2021–2026년 인접 분야의 방법

### 2.1 건축물리·목재: 온도 의존 scanning capacity를 직접 모델에 넣기

Huttunen & Vinha(2024)는 저밀도 섬유판(LDF)의 온도 의존 및 이력 의존 흡습을 실험하고, 외벽 실험의 열·수분 해석에 적용했다. *Journal of Building Performance Simulation* 17(4), 395–405, DOI 10.1080/19401493.2023.2293847. 논문은 기존 흡착/탈착 주곡선과 현재 수분량을 이용해 scanning 상태의 미분 수분용량을 계산한다. (저자 제공 CC BY 원문: https://trepo.tuni.fi/bitstream/handle/10024/207742/Temperature-dependency_of_hysteretic_sorption_in_hygrothermal_modelling_of_wood_fibreboard_sheathing_analysis_of_exterior_wall_laboratory_experiments.pdf?sequence=1)

주곡선의 평형 수분량을 각각 \(u_a(\phi,T)\), \(u_d(\phi,T)\)라 두고,

\[
\xi_a=\frac{\partial u_a}{\partial\phi},\qquad
\xi_d=\frac{\partial u_d}{\partial\phi}
\]

라 하면, 논문의 scanning 미분용량 구조는 다음과 같다.

\[
\xi_\phi =
\begin{cases}
\displaystyle
\frac{
A(u-u_a)^B\xi_d+(u_d-u)^B\xi_a
}{
(u_d-u_a)^B
}, & \dot\phi\ge 0\\[1.1em]
\displaystyle
\frac{
(u-u_a)^B\xi_d+A(u_d-u)^B\xi_a
}{
(u_d-u_a)^B
}, & \dot\phi<0
\end{cases}
\]

온도에 따른 저장량 변화는 주곡선의 온도 미분을 현재 위치에 따라 보간한다.

\[
\theta=\frac{u-u_a}{u_d-u_a},\qquad
\xi_T=(1-\theta)\frac{\partial u_a}{\partial T}
+\theta\frac{\partial u_d}{\partial T}
\]

시간 이산화에서의 상태 갱신은

\[
u_{k+1}=u_k+\xi_\phi\Delta\phi+\xi_T\Delta T
\]

형태다. 여기서 \(A,B\)는 무차원 적합계수, \(\xi_\phi\)는 RH 단위 변화당 수분량 변화 \([\mathrm{kg/kg}]\), \(\xi_T\)는 온도 변화당 수분량 변화 \([\mathrm{kg/(kg\,K)}]\)다. 이 식은 단일 방향 전환과 scanning branch를 위한 간결한 근사로 유용하지만, 임의의 다중 중첩 반전 이력을 완전히 보존하는 Preisach형 기억 연산자와 동일하다고 간주하면 안 된다. (Huttunen & Vinha, 2024: https://doi.org/10.1080/19401493.2023.2293847)

이 연구에서 적합한 LDF 계수의 예는 다음과 같다.

| 파라미터 | 보고값 | 단위 | 적용 조건 |
|---|---:|---|---|
| 일반화 모델 \(A,B\) | \(A=0.9,\ B=3.3\) | 무차원 | LDF 보드 |
| 방향별 모델 \(A_\mathrm{up},B_\mathrm{up}\) | \(0.4,\ 2.1\) | 무차원 | 가습 방향 |
| 방향별 모델 \(A_\mathrm{down},B_\mathrm{down}\) | \(0.9,\ 3.0\) | 무차원 | 건조 방향 |
| 적합 탐색 범위 | \(A=0.1\)–\(1.5,\ B=1.5\)–\(3.5\) | 무차원 | 해당 LDF 실험의 탐색 범위 |

이 숫자는 **LDF 목질 섬유판의 적합값**이지 석고의 사전값이 아니다. 같은 연구의 벽체 검증에서 온도 예측은 실측보다 약 1–2°C 낮았고, 온도 의존 흡습과 이력 효과를 넣었다고 해서 온도 예측 오차가 자동으로 해결되지는 않았다. (Huttunen & Vinha, 2024: https://doi.org/10.1080/19401493.2023.2293847)

Huttunen & Vinha(2024)의 후속 연구는 336개 시뮬레이션을 비교했다. 비 누수(rain-tight) 벽체에서는 이력·온도 의존 모델의 곰팡이 위험 차이가 작았고, 누수가 있는 벽체의 일부 환기 조건(약 25–50 ACH)에서 차이가 더 두드러졌다. 즉 “이력 모델을 추가하면 항상 큰 개선”이라는 결론은 성립하지 않는다. 같은 논문에서 LDF의 수분 확산계수는 RH 80%에서 \(2.82\times10^{-12}\ \mathrm{m^2/s}\), RH 100%에서 \(4.85\times10^{-10}\ \mathrm{m^2/s}\)로 제시됐고, 비교용 데이터베이스 값은 각각 \(7.66\times10^{-13}\), \(5.06\times10^{-10}\ \mathrm{m^2/s}\)였다. RH 80%에서 약 3.7배 차이가 나지만 100%에서는 차이가 훨씬 작다. 이 값은 LDF에 대한 예시이며 석고에 적용할 수 없다. (Huttunen & Vinha, 2024, *Journal of Building Performance Simulation* 17(5), 585–597: https://doi.org/10.1080/19401493.2024.2370558)

**이전할 아이디어:** 주곡선만 저장하지 말고 현재 branch와 현재 수분 위치를 상태로 유지한다.  
**이전하지 않을 것:** \(A,B,D_w,\mu\) 값을 석고의 계수로 사용하지 않는다.

### 2.2 열·수분 동시 전달: 온도는 경계 RH와 겉보기 확산계수를 바꾼다

Willems(2022)는 흡착제와 주변 공기 사이의 열·수증기 전달에서 흡착열에 의한 시편 온도 변화가 경계조건을 바꾼다는 점을 분석했다. *International Journal of Thermal Sciences* 172, 107296. 시편 표면의 수증기 분압은 \(p_{v,s}=\phi_s p_\mathrm{sat}(T_s)\)이고, 주변 공기의 수증기 분압은 \(p_{v,\infty}=\phi_\infty p_\mathrm{sat}(T_\infty)\)다. 표면 온도 \(T_s\)가 주변 온도 \(T_\infty\)와 다르면 동일한 수증기 분압에서도 표면 상대습도는 달라진다.

\[
\phi_s =
\frac{\phi_\infty p_\mathrm{sat}(T_\infty)}
{p_\mathrm{sat}(T_s)}
\]

외부 경계층의 물질전달은 예를 들어

\[
j_{v,n}=\beta_m(\rho_{v,\infty}-\rho_{v,s})
\]

로 둘 수 있다. \(j_{v,n}\)은 수증기 질량유속 \([\mathrm{kg/(m^2s)}]\), \(\beta_m\)은 표면 물질전달계수 \([\mathrm{m/s}]\), \(\rho_v\)는 수증기 밀도 \([\mathrm{kg/m^3}]\)다. \(\rho_v=p_v/(R_vT)\)이며 \(R_v\)는 수증기의 비기체상수 \([\mathrm{J/(kg\,K)}]\)다.

Willems는 시편 내부 확산의 대표 시간척도를

\[
\tau_1=\frac{4L^2}{\pi^2D}
\]

로, 시편의 열완화 시간척도를

\[
\tau_2=\frac{m_0c_p}{\kappa}
\]

로 정리한다. \(L\)은 한쪽 면 노출 슬래브의 특성 두께 \([\mathrm{m}]\), \(D\)는 수분 확산계수 \([\mathrm{m^2/s}]\), \(m_0\)는 시편 질량 \([\mathrm{kg}]\), \(c_p\)는 비열 \([\mathrm{J/(kg\,K)}]\), \(\kappa\)는 시편–주변 사이 열전도도 \([\mathrm{W/K}]\)다. 논문은 등온 가정에서 추정한 동적 수분 전달계수가 열적 완화가 느린 시편에서는 정상상태 값과 달라질 수 있음을 보인다. 따라서 온도 계측 없이 질량 응답만 맞추면 열저항을 지나치게 작은 \(D\)로 흡수할 수 있다. (Willems, 2022: https://doi.org/10.1016/j.ijthermalsci.2021.107296)

2021년 Maaroufi et al.은 발포 폴리스티렌 콘크리트의 수증기 흡착 이력과 열·수분 전달을 함께 모델링했다. 이 재료에서 비이력 모델과 이력 모델의 계산 차이가 조건에 따라 최대 약 28%까지 나타났다. 이 수치는 석고의 오차가 아니라 해당 복합재료의 사례이며, “이력 무시가 항상 무해하지 않다”는 근거로만 이전할 수 있다. (Maaroufi et al., 2021, *Journal of Building Engineering* 42, 102321: https://doi.org/10.1016/j.jobe.2021.102321)

Thorell & Wadsö(2017)는 DVS 장치에서 외부 기체 경계층 저항과 증발 냉각을 보정하는 실험법을 제시했다. RH를 0.9→0.7→0.5→0.3→0.1→0.3→0.5→0.7→0.9로 10분씩 바꿨을 때, 젖은 면직물 시편의 온도는 약 25°C에서 약 18°C까지 내려갔다가 회복했고, 물 팬은 약 25.5°C에서 약 21.2°C까지 내려갔다. 논문은 시편 온도를 질량 측정과 동시에 얻지 못해 별도의 유사 시편에서 온도를 측정했다고 명시한다. 즉 온도 보정의 중요성을 보여주는 방법론 자료이지 동일 시편의 완전 동시 데이터는 아니다. (Thorell & Wadsö, 2017/2018, *Drying Technology* 36(3), 332–340: https://doi.org/10.1080/07373937.2017.1331239 ; Lund University 공개 저자 원고: https://lup.lub.lu.se/search/files/29726918/Peer_revieved_AM.pdf)

### 2.3 시멘트계 결합재: 수분 의존 수송과 비-Fickian 장시간 응답

Chidiac et al.(2025)은 알칼리 활성 결합재(alkali-activated binders) 5종의 동적 수증기 흡착을 측정했다. 시편은 지름 약 24 mm, 두께 4–5 mm의 디스크였고, 95% RH에서 50% RH까지 5% 간격으로 내린 뒤 다시 올리는 사이클을 수행했다. 두 번째 사이클은 흡수 방향을 85% RH까지만 수행했고, 별도로 11% RH에서 최대 2주까지 관찰했다. 평형은 10분 동안 시간당 질량 변화가 0.01 wt.% 미만이거나 100시간 제한에 도달하는 기준으로 판정했다. (Chidiac et al., 2025, *Construction and Building Materials* 483, 141583: https://doi.org/10.1016/j.conbuildmat.2025.141583)

이 연구는 일정 RH 단계의 시간 응답을 다음 Weibull식으로 표현했다.

\[
MR(t)=\frac{M(t)-M_0}{M_\infty-M_0}
=1-\exp\left[-\left(\frac{t}{\alpha_w}\right)^{\beta_w}\right]
\]

- \(M(t)\): 시간 \(t\)의 시편 질량
- \(M_0\): 해당 RH 단계 시작 질량
- \(M_\infty\): 해당 RH 단계의 평형 질량
- \(\alpha_w\): 시간척도 \([\mathrm{s}]\)
- \(\beta_w\): 무차원 형상계수
- \(MR\): 해당 단계의 정규화 질량 변화율 \([-]\)

저자들은 Weibull 및 dual-porosity 모델을 비교했고, 단일 Fick 모델의 전형적 가정인 균일 초기 수분분포, 일정 RH 경계, 수분량과 무관한 확산계수가 장시간 비평형 데이터에서 문제가 될 수 있다고 지적했다. 수치 결과로는 RH 65–95%의 일부 단계에서 최종 질량 변화의 약 90%에 도달하는 데 약 8시간, RH 55%에서는 하루 이상, RH 11%에서는 약 2주가 필요했고, 일부 치밀한 슬래그계 결합재는 2주에도 완전 평형에 도달하지 않았다. 이 시간은 해당 AAM 조성·두께·시험 장치의 결과이지 석고 건조 시간 예측값이 아니다. Weibull \(\alpha_w,\beta_w\)의 재료별 전체 수치 범위는 접근 가능한 본문에서 **not found**. (Chidiac et al., 2025: https://doi.org/10.1016/j.conbuildmat.2025.141583)

**이전할 아이디어:** 평형 등온선과 동적 수송을 분리한다. RH 단계별 질량 응답을 하나의 \(D\)로만 맞추지 말고, 수분 의존 \(D(u,T)\), 두 시간척도, 또는 Weibull형 축약 모델을 비교한다.  
**이전하지 않을 것:** AAM의 \(\alpha_w,\beta_w\), 8시간/2주 응답을 석고에 적용하지 않는다.

### 2.4 동적 이슬점 등온선(DDI): 반복 scanning curve를 빠르게 측정하는 방법

Frandsen et al.(2025)은 광물·바이오 기반 건축재료 12종에 Dynamic Dewpoint Isotherm(DDI) 방법을 적용해 반복 흡착/탈착 곡선을 측정했다. 시험은 약 23°C, 약 150 mL/min 유량, RH 약 10–90% 범위의 단계 변화로 수행됐고, 시료 질량은 약 0.5–5 g 범위였다. 논문은 반복 사이클에서 첫 사이클이 불안정할 수 있음을 보여주며, 반복 주곡선·중간 곡선·비평형 응답을 구분할 필요성을 강조한다. (Frandsen et al., 2025, *Building and Environment* 279, 112695: https://doi.org/10.1016/j.buildenv.2025.112695)

수치상 칼슘실리케이트의 45% RH에서의 이력량은 건조 질량 기준 약 2.85%로 보고됐고, 다수 광물 재료는 0.8% 이하였지만 바이오 기반 재료는 더 큰 값을 보였다. 이는 “광물 재료는 이력이 작다”는 일반화가 안전하지 않음을 보여준다. 다만 이 연구에는 석고가 없으므로 석고의 이력 크기를 추정할 수 없다. RH 90%에서 일부 목재·헴프 재료는 DDI 값이 DVS 평형값보다 상대적으로 약 9–12% 낮았으며, 고RH에서 비평형 측정이 모세관 응답을 충분히 따라가지 못할 수 있음을 보였다. (Frandsen et al., 2025: https://doi.org/10.1016/j.buildenv.2025.112695)

**이전할 아이디어:** 단일 흡착–탈착 한 쌍이 아니라 여러 RH 반전과 nested scanning curve를 측정해 \(u_\mathrm{eq}(\phi,T,z_h)\)를 만든다.  
**이전하지 않을 것:** DDI의 23°C, 시료 질량, RH 단계 수, 이력량을 석고의 검증 조건이나 계수로 취급하지 않는다. 특히 RH 90% 이상에서 DDI 곡선을 석고의 완전 평형 데이터로 간주하지 않는다.

### 2.5 산업용 실리카겔: 온도별 흡착/탈착 경로를 분리

Hraiech et al.(2025)은 고정층 실리카겔에서 27, 33, 44°C와 여러 RH 단계의 흡착·탈착 등온선을 측정했다. 층 두께는 3 cm, 층 부피는 약 2.12 L였고, 질량과 입·출구 공기 온도·RH를 1분 간격으로 기록했다고 보고한다. 흡착은 RH 44, 53, 64, 74, 82% 단계, 탈착은 44°C에서 RH 45, 55, 63, 74, 83% 단계를 포함했다. 실험은 반복 수행됐고 논문은 자료가 본문 안에 있다고 명시한다. 별도 원시 CSV/엑셀 파일은 **not found**. (Hraiech et al., 2025, *Scientific Reports* 15, 29041: https://doi.org/10.1038/s41598-025-14677-7)

논문이 제안한 경험식은 다음과 같다.

\[
X_\mathrm{ads}=0.65\,\phi^{1/1.05}T_C^{-0.16}
\]

\[
X_\mathrm{des}=0.1813\,\phi^{1/1.25}T_C^{0.16}
\]

여기서 \(X\)는 실리카겔 건조 질량당 물 질량 \([\mathrm{kg/kg}]\), \(\phi\)는 0–1 범위의 RH, \(T_C\)는 섭씨 온도다. 흡착식은 MAE 1.2%, RMSE 1.5%, \(R^2=0.99\)를 보고했고, 탈착식은 평균 오차 약 10%를 보고했다. 흡착과 탈착의 정확도가 다르며, 이 식은 \(T_C\)를 직접 쓰는 경험식이므로 섭씨 0도 부근 또는 27–44°C 범위 밖으로 외삽하면 안 된다. 실리카겔의 경험식 계수를 석고에 옮길 수 없다. (Hraiech et al., 2025: https://doi.org/10.1038/s41598-025-14677-7)

이 연구는 흡착열 \(\Delta H_\mathrm{ads}\)가 수분량 증가에 따라 감소한다고 보고하지만, 석고에 적용 가능한 수치 범위는 제공하지 않는다. 석고의 \(q_s(u,T)\)는 **not found**.

### 2.6 토양물리: scanning curve를 단순 branch가 아닌 경로 상태로 본다

토양의 soil-water retention curve(SWRC)는 모세관 압력/흡인력에 대한 액상 수분 보유량을 나타낸다. 수증기 흡착인 석고와 물리적으로 동일하지 않지만, 같은 현재 입력에서 과거 젖음/건조 경로에 따라 출력이 달라지는 이력 문제를 다룬다.

Zheng et al.(2026)은 공극의 팽창·수축을 반영하는 path-driven structural evolution 모델을 제시했다. 초록은 4개의 추가 파라미터로 주곡선과 scanning curve를 표현하고, UNSODA에서 추출한 토양 20종과 10개 SWRC 모델을 비교해 평균 RMSE 0.0133, 대부분 0.025 미만을 보고한다. RMSE의 정규화 분모/단위와 4개 파라미터의 단위는 공개 초록에서 **not found**. 코드는 공개 GitHub 저장소에서 확인할 수 있다. (Zheng et al., 2026, *Journal of Hydrology*, DOI 10.1016/j.jhydrol.2026.136300: https://doi.org/10.1016/j.jhydrol.2026.136300 ; 코드: https://github.com/ShiweiZheng/Path-Driven-SWRC-Hysteresis-Model)

**이전할 아이디어:** 현재 RH와 현재 수분량만으로 부족하면, 마지막 turning point 또는 공극 구조의 축약 기억 상태 \(z_h\)를 추가한다.  
**이전하지 않을 것:** 토양의 모세관 압력, 수리전도도, SWRC 파라미터를 석고 수증기 흡착 계수로 바꾸어 쓰지 않는다.

### 2.7 통계·모델 불확실성: 좋은 적합도와 물리적 타당성을 구분

Thybring et al.(2021)은 목재의 수증기 흡착 자료에 BET, GAB, Hailwood–Horrobin, Dent 등 12개 포물선형 등온선 모델을 적합하고, 단층 흡착량·1차/2차 수분·흡착 엔탈피를 독립 측정값과 비교했다. 모델들은 데이터 적합이 가능해도 독립 측정 물리량을 정확히 예측하지 못했고, 측정 불확실성을 3배로 늘려도 결론은 바뀌지 않았다. 즉 등온선의 좋은 회귀 적합을 근거로 모델 파라미터를 물리 상수로 해석하면 안 된다. 석고에 대한 직접 반증은 아니지만, 경험 등온선 계수와 기공/흡착 메커니즘 계수를 분리해야 한다는 강한 경고다. (Thybring et al., 2021, *Colloids and Surfaces A* 627, 127214: https://doi.org/10.1016/j.colsurfa.2021.127214)

Monsalve-Bravo et al.(2024)은 유리상 고분자의 기체 흡착 등온선을 Bayesian 방식으로 해석했다. 단일 가스의 제한된 압력 범위 자료만으로는 여러 파라미터 조합이 비슷한 적합도를 낼 수 있고, 혼합기체 예측의 불확실성이 커질 수 있음을 보였다. 데이터와 코드는 Figshare로 공개돼 있다. 기체/고분자 계의 파라미터 값은 석고에 적용할 수 없지만, 37점의 한쪽 방향 등온선만으로 석고의 이력·열·확산 파라미터를 동시에 식별하기 어렵다는 통계적 교훈은 이전 가능하다. (Monsalve-Bravo et al., 2024, *Journal of Membrane Science* 689, 122833: https://doi.org/10.1016/j.memsci.2024.122833 ; 자료·코드: https://doi.org/10.6084/m9.figshare.25419217)

권장 추정은 점추정 하나가 아니라

\[
p(\theta,\delta\mid Y)\propto
p(Y\mid\theta,\delta)\,p(\theta)\,p(\delta)
\]

로 파라미터 \(\theta\)와 모델 불일치 \(\delta\)를 함께 추정하는 것이다. 예측은

\[
p(u(t),T(t)\mid Y)
=
\int p(u(t),T(t)\mid\theta,\delta)
p(\theta,\delta\mid Y)\,d\theta\,d\delta
\]

로 낸다. 시편별 파라미터 편차는 계층모형으로, 시간 잔차의 자기상관은 AR(1) 또는 시간상관 오차로 처리한다. 이 수식은 이 프로젝트에 대한 통계적 권고이며, 석고에 대해 이미 검증된 사전분포는 **not found**.

### 2.8 머신러닝: 물리모델을 대체하기보다 기억·잔차·상태 추정에 사용

De & Brewick(2024)은 이력 구조계에 대해 저충실도 물리모델과 고충실도 자료를 결합하는 bi-fidelity DeepONet을 제안했다. 저충실도 모델이 고충실도 시스템의 이력 구조를 충분히 대표할 때 계산량을 줄이는 데 유용하지만, 두 모델의 물리적 불일치가 크면 보정모델의 성능이 악화될 수 있다. 석고에서는 현재의 단순 확산모델을 저충실도, 이력·열 결합 모델을 고충실도로 두고, 신경망은 두 모델 사이의 잔차만 학습하는 구성이 더 안전하다. (De & Brewick, 2024, *Computer Methods in Applied Mechanics and Engineering* 418, 116517: https://doi.org/10.1016/j.cma.2023.116517)

Chai et al.(2025)은 산업용 실리카겔 건조기에서 기계론 모델과 GRU 기반 보정을 결합하고, moving-horizon estimation(MHE)으로 흡착제 수분 상태를 추정했다. 60초 샘플링과 20개 관측점 추정 창을 사용한 사례에서 공기 습도 추정 오차는 5.6%에서 1.2%로, 실리카겔 수분 추정 오차는 5.2%에서 3.7%로 감소했다고 보고했다. 이는 실리카겔 건조기 사례이지 석고 검증이 아니다. (Chai et al., 2025, *Computers in Industry* 168, 104274: https://doi.org/10.1016/j.compind.2025.104274)

Chai et al.(2026)은 같은 산업 계열에서 hybrid model, MHE, variable-horizon economic MPC를 결합했다. 초록은 에너지 사용 약 6.5% 감소와 흡착 수분량 약 6–10% 증가를 보고한다. 이는 특정 실리카겔 공정의 운영 성과로, 석고의 에너지 절감률이나 최적 온도를 의미하지 않는다. 이전 가능한 것은 “현재 상태를 추정한 뒤 다음 사이클의 길이와 운전 조건을 최적화한다”는 구조다. (Chai et al., 2026, *Computers & Chemical Engineering* 207, 109569: https://doi.org/10.1016/j.compchemeng.2026.109569)

---

## 3. 엔진에 권장하는 결합 모델

### 3.1 상태 구성

최소 상태는 다음과 같이 둔다.

\[
x(t)=
\left[
u(\mathbf{x},t),\
T(\mathbf{x},t),\
z_h(t)
\right]
\]

- \(u\): 기준 건조 고체 질량당 수분 \([\mathrm{kg/kg}]\)
- \(T\): 시편 내부 온도 \([\mathrm{K}]\)
- \(z_h\): 이력 상태. 최소한 현재 젖음/건조 방향과 마지막 turning point를 포함한다.
- \(\mathbf{x}\): CAD 영역 안의 공간 좌표.

단일 반전에서는 Huttunen형 branch 보간을 쓸 수 있다. 중첩 반전이 중요한 경우에는 turning-point stack 또는 Preisach/Prandtl–Ishlinskii 계열 play operator를 추가한다. 예를 들어 play 상태는

\[
p_{r,k}=
\max\left(\phi_k-r,\,
\min(\phi_k+r,p_{r,k-1})\right)
\]

로 갱신하고, scanning 평형 수분량은

\[
u_\mathrm{eq}(\phi,T,z_h)
=
b_0(T)+b_1(T)\phi+
\sum_i w_i p_{r_i}
\]

처럼 둘 수 있다. \(r_i\)는 RH 축의 무차원 폭, \(w_i\)는 수분비 기여도다. 이 식은 이 프로젝트의 **후보 축약식**이며, 위 인용 연구의 정확한 석고 모델식이 아니다. \(r_i,w_i\)는 석고 반복 반전 데이터로 추정해야 한다. 토양의 path-driven 모델과 이력 신경망 연구는 기억 상태를 두는 근거를 제공하지만, 계수는 제공하지 않는다. (Zheng et al., 2026: https://doi.org/10.1016/j.jhydrol.2026.136300 ; De & Brewick, 2024: https://doi.org/10.1016/j.cma.2023.116517)

### 3.2 수분 수송

다공성 재료의 수증기와 액상 수분 수송을 구분하는 형태는 다음과 같다.

\[
\rho_d\frac{\partial u}{\partial t}
=-\nabla\cdot(\mathbf{j}_v+\mathbf{j}_l)
\]

\[
\mathbf{j}_v
=-\delta_p(\phi,T,u,z_h)
\nabla\left[\phi p_\mathrm{sat}(T)\right]
\]

\[
\mathbf{j}_l
=-\rho_dD_u(u,T,z_h)\nabla u
\]

- \(\rho_d\): 기준 건조 고체의 겉보기 밀도 \([\mathrm{kg/m^3}]\)
- \(\delta_p\): 수증기 투과계수 \([\mathrm{kg/(m\,s\,Pa)}]\)
- \(D_u\): 수분비 기준 유효 확산계수 \([\mathrm{m^2/s}]\)
- \(\mathbf{j}_v,\mathbf{j}_l\): 수증기/액상 수분 질량유속 \([\mathrm{kg/(m^2s)}]\)

\(D_u\)는 상수라고 고정하지 말고, 우선 \(D_u(u,T)\)를 실험에서 식별한다. Arrhenius 온도 의존성을 쓸 경우 후보식은

\[
D_u(T)=D_\mathrm{ref}
\exp\left[
-\frac{E_D}{R_u}
\left(\frac{1}{T}-\frac{1}{T_\mathrm{ref}}\right)
\right]
\]

이다. \(D_\mathrm{ref}\)는 기준온도 확산계수 \([\mathrm{m^2/s}]\), \(E_D\)는 활성화에너지 \([\mathrm{J/mol}]\), \(R_u\)는 기체상수 \([\mathrm{J/(mol\,K)}]\)다. 이 형태는 후보 온도 보간식이지 석고의 검증된 법칙은 아니다. 석고의 \(D_\mathrm{ref},E_D\) 수치 범위는 **not found**.

### 3.3 열수지와 흡착열

간결한 에너지식은

\[
C_\mathrm{eff}\frac{\partial T}{\partial t}
=
\nabla\cdot(\lambda\nabla T)
+
\rho_d q_s(u,T,z_h)\frac{\partial u}{\partial t}
+Q_\mathrm{other}
\]

로 둘 수 있다.

- \(C_\mathrm{eff}\): 체적 열용량 \([\mathrm{J/(m^3K)}]\)
- \(\lambda\): 열전도도 \([\mathrm{W/(mK)}]\)
- \(q_s\): 수분 흡착 1 kg당 순 열방출량 \([\mathrm{J/kg}]\). 흡착이 발열이면 양수로 정의한다.
- \(Q_\mathrm{other}\): 외부 열원/열손실/기타 반응 열원 \([\mathrm{W/m^3}]\)

흡착 시 \(\partial u/\partial t>0\)이면 발열, 탈착 시 \(\partial u/\partial t<0\)이면 냉각 항이 된다. 수증기 엔탈피 수송을 별도 항으로 명시할 때는 \(q_s\)에 같은 잠열을 중복 포함하지 않아야 한다.

등량 수분 조건의 등량흡착열은 다중 온도 등온선으로

\[
q_\mathrm{st}
=
-R_u\left[
\frac{\partial\ln p_v}{\partial(1/T)}
\right]_u
\]

로 구할 수 있다. \(q_\mathrm{st}\)는 몰 기준 \([\mathrm{J/mol}]\)이며, 질량 기준 열량은 물의 몰질량으로 나눈다. 목재의 2026년 연구는 여러 온도 등온선을 함께 적합한 모델이 단일 온도별 HH 적합보다 열량계 결과와 더 잘 일치할 수 있고, 단일 온도별 HH 적합은 저수분 구간에서 과적합된 흡착열 피크를 만들 수 있음을 보고했다. 이는 석고에서도 온도별 등온선 여러 개와 독립 열량 측정을 함께 쓰는 편이 안전하다는 근거다. (Shi et al., 2026, *Wood Science and Technology* 60(4): https://doi.org/10.1007/s00226-026-01781-8)

석고의 \(q_s(u,T)\) 실측 범위는 **not found**. 목재, 실리카겔, AAM의 흡착열을 대입하지 않는다.

### 3.4 상태 추정과 setpoint 탐색

질량과 온도 관측으로 내부 수분·이력 상태를 추정할 때는 MHE를 사용할 수 있다.

\[
\min_{x_{k-N:k},\theta}
\left\|x_{k-N}-\bar{x}\right\|_{P^{-1}}^2
+
\sum_{i=k-N}^{k}
\left\|y_i-h(x_i)\right\|_{R^{-1}}^2
+
\sum_{i=k-N}^{k-1}
\left\|w_i\right\|_{Q^{-1}}^2
\]

제약은

\[
x_{i+1}=f(x_i,u_i,\theta)+w_i
\]

로 둔다. \(x\)에는 수분장, 온도장, 이력 상태 \(z_h\)가 들어간다. \(y_i\)는 질량·표면온도·중심온도, \(u_i\)는 경계 RH·온도·유속이다. \(P,Q,R\)는 초기상태·모델잡음·관측잡음 공분산이다. 실리카겔 산업 건조기에서 MHE가 미측정 흡착제 수분을 추정한 사례는 이 구조의 실용성을 보여준다. (Chai et al., 2025: https://doi.org/10.1016/j.compind.2025.104274)

MHE에서 추정한 \(x\)와 파라미터 불확실성을 이용해 setpoint를 탐색한다. 예측 후보를 빠르게 많이 평가해야 하면 물리모델을 저충실도, 측정 기반 보정을 고충실도로 두고 bi-fidelity surrogate를 학습한다. 다만 저·고충실도 모델의 이력 구조가 다르면 surrogate가 외삽에 실패할 수 있으므로, 전체 물리모델을 대체하는 신경망보다 잔차 보정이 우선이다. (De & Brewick, 2024: https://doi.org/10.1016/j.cma.2023.116517)

**상태 저장/복원 요구:** \(u,T\)뿐 아니라 \(z_h\), 마지막 turning point, MHE 공분산/추정 상태, 신경망을 쓴다면 hidden/cell state까지 저장해야 한다. 현재 RH·온도·질량만 저장하고 이전 RH 경로를 버리면, 동일 시점부터 재시작해도 다음 탈착 곡선이 달라질 수 있다. 이력 상태를 정확한 저장·복원 대상으로 취급하는 것은 위 scanning 모델과 상태 추정 구조에서 도출되는 엔진 설계 권고다.

---

## 4. 수치 범위와 이전 가능성 요약

| 출처/재료 | 보고된 값 | 단위·분모 | 실험/모델 조건 | 석고로의 이전 |
|---|---|---|---|---|
| Huttunen & Vinha 2024, LDF | \(A=0.9,B=3.3\); 방향별 \(A_\mathrm{up}=0.4,B_\mathrm{up}=2.1,A_\mathrm{down}=0.9,B_\mathrm{down}=3.0\) | 무차원 | 목질 섬유판의 scanning/온도 의존 모델 | branch 상태와 온도 항의 구조만 이전. 계수 이전 금지. https://doi.org/10.1080/19401493.2023.2293847 |
| Huttunen & Vinha 2024, LDF | \(D_w(80\%RH)=2.82\times10^{-12}\), \(D_w(100\%RH)=4.85\times10^{-10}\) | \(\mathrm{m^2/s}\) | LDF 보드; 고RH 범위 | 크기와 RH 의존성의 예시만. 석고 값 아님. https://doi.org/10.1080/19401493.2024.2370558 |
| Richter et al. 2024, spruce | \(\beta_m=0.0135\) (공기 1.0 m/s), \(0.0070\) (공기 0.3 m/s) | \(\mathrm{m/s}\) | 표면 물질전달계수; 23°C, RH 72/95%, 목재 시편 | 유속/표면 경계층을 별도 계측해야 한다는 근거. 석고 계수 아님. https://doi.org/10.1016/j.dib.2024.110686 |
| Richter et al. 2024, spruce | 질량 측정 불확실성 약 ±7 mg(95%); 수분량 불확실성 약 ±0.008 kg/kg | 질량/건조질량 기준 | 해당 장치·시편·측정법 | 다른 장치·석고에는 새 불확실성 평가 필요. https://doi.org/10.1016/j.dib.2024.110686 |
| Frandsen et al. 2025, 건축재 12종 | 칼슘실리케이트의 \(H_{45}\approx2.85\%\), 다수 광물 재료 \(\le0.8\%\) | 건조질량 기준 이력량 | 약 23°C DDI, 반복 RH 사이클 | 광물 재료도 이력량이 작다고 단정할 수 없다는 근거. 석고 수치 아님. https://doi.org/10.1016/j.buildenv.2025.112695 |
| Chidiac et al. 2025, AAM | RH 65–95%에서 질량 변화의 약 90%까지 약 8h; RH 55%에서 1일 이상; RH 11%에서 최대 약 2주 | 시간 | 24 mm × 4–5 mm 디스크, 일정 RH 단계 | 시간척도와 평형 판정이 RH·조성·두께에 민감하다는 근거. https://doi.org/10.1016/j.conbuildmat.2025.141583 |
| Hraiech et al. 2025, silica gel | 흡착식 MAE 1.2%, RMSE 1.5%, \(R^2=0.99\); 탈착 평균 오차 약 10% | 논문 오차 지표 | 27–44°C, 흡착 RH 44–82%, 탈착 44°C에서 RH 45–83% | 흡착/탈착 성능을 별도 보고해야 한다는 근거. 계수 이전 금지. https://doi.org/10.1038/s41598-025-14677-7 |
| Chai et al. 2025, silica gel dryer | 공기 RH 오차 5.6→1.2%; 흡착제 수분 오차 5.2→3.7% | 보고된 상대 오차 | 60 s 표본, MHE 20점 창 | 온라인 상태 추정 구조만 이전. https://doi.org/10.1016/j.compind.2025.104274 |
| Zheng et al. 2026, soil | 평균 RMSE 0.0133; 20개 토양 | 초록에서 RMSE 분모/단위 not found | 액상 SWRC path-driven 모델 | 경로 상태 아이디어만 이전. https://doi.org/10.1016/j.jhydrol.2026.136300 |
| 석고 | \(D_\mathrm{eff}(u,T)\), \(q_s(u,T)\), \(\beta_m\)의 독립 측정 범위 | — | 석고 RH 반전·동시 열/질량 검증 | **not found** |

---

## 5. 공개 검증 자료와 접근 조건

| 자료 | 반복 습도/질량/온도 내용 | 접근·사용 조건 | 한계와 용도 |
|---|---|---|---|
| Richter et al. 2024, spruce wood | 45일 실험. 23°C에서 RH 72/95% 장기 사이클 3회(각 약 4–5일), 팬 이상 사이클 1회, 이후 16/8시간 반복 사이클 3회. 질량은 수시간 간격으로 수동 계량, 온도는 1분 간격. 온도는 질량을 잰 시편과 별도 동종 시편의 바닥면 온도 차로 기록. | *Data in Brief* 논문 CC BY 4.0, Mendeley Data v1 파일 공개(CC BY 4.0). DOI: https://doi.org/10.1016/j.dib.2024.110686 ; 데이터: https://doi.org/10.17632/dbfdm6sy6x.1 | 공개 원시 엑셀을 이용한 외부 재현 시험의 최우선 후보. 단, 질량과 온도는 같은 시편이 아니므로 시편 수준의 순간 질량–온도 상관을 검증하지 못한다. 목재 계수는 석고에 이전 불가. |
| Hraiech et al. 2025, silica gel fixed bed | 3 cm 흡착층, 약 2.12 L. 27/33/44°C와 RH 단계. 질량·입출구 온도/RH를 1분 간격 기록했다고 기술. | *Scientific Reports* 오픈 액세스, CC BY 4.0. https://doi.org/10.1038/s41598-025-14677-7 | 데이터는 본문 안에 있다고 명시; 원시 CSV/엑셀은 not found. 온도는 입출구 공기 계측으로, 시편 내부 온도와 같지 않다. 산업 시스템 수준의 열·질량 응답 비교에 사용. |
| Chidiac et al. 2025, alkali-activated binders | 95→50→95% RH 단계 및 별도 11% RH 장시간 시험, 질량 응답. | *Construction and Building Materials* 오픈 액세스 논문 및 보충자료. https://doi.org/10.1016/j.conbuildmat.2025.141583 | 시간별 질량 곡선은 있지만 동일 시편 온도 trace는 없음. 원시 CSV는 not found. 광물 결합재의 동적 질량 응답·평형 판정에 사용. |
| Frandsen et al. 2025, DDI 12종 | 반복 흡착/탈착 등온선과 scanning 응답. | *Building and Environment* 오픈 액세스(CC BY 4.0). https://doi.org/10.1016/j.buildenv.2025.112695 | 시편 내부 온도 trace와 원시 시간별 질량 파일은 not found. 12종 목록에 석고는 없음. 반복 경로 측정법 참고. |
| Thorell & Wadsö 2017, DVS | 0.9→0.1→0.9 RH 단계, 10분 유지. 질량 변화율과 온도 그래프를 제시하지만 온도는 질량 계량과 별도 유사 시편에서 측정. | Lund University 저자 원고 PDF는 개인 연구/학습용 다운로드 허용, 상업적 이용·재배포 금지. https://lup.lub.lu.se/search/files/29726918/Peer_revieved_AM.pdf | 온도 보정과 외부 물질전달계수 측정의 방법론 자료. 2017년 자료이며 원시 CSV는 not found. |
| Zheng et al. 2026, UNSODA 토양 | scanning SWRC를 위한 20개 토양 검증 및 경로 상태 모델. | 논문 DOI 및 공개 코드 저장소: https://doi.org/10.1016/j.jhydrol.2026.136300 ; https://github.com/ShiweiZheng/Path-Driven-SWRC-Hysteresis-Model | 액상 토양 수분보유곡선 자료이며 수증기 흡착·시편 온도–질량 동시 기록 자료가 아니다. 모델 구조/재현 코드 참고. |
| 석고 전용 | 반복 RH 반전, 같은 시편의 시간별 질량과 내부 온도 trace, 재료 배치/형상/전처리 메타데이터를 모두 포함한 공개 자료 | **not found** | 석고의 외부 홀드아웃 검증은 별도 실험이 필요하다. |

### 공개 자료의 핵심 해석

- 2024 spruce 데이터는 실제 파일을 내려받아 사이클 분할과 질량 드리프트 계산을 재현할 수 있다는 점에서 가장 가치가 높다. 하지만 온도는 companion specimen이므로 온도 극값의 시간은 사이클 단위로만 비교하고, 동일 시편의 질량 변화율과 온도 변화를 직접 상관시키지 않는다. (Richter et al., 2024: https://doi.org/10.1016/j.dib.2024.110686 ; Mendeley Data: https://doi.org/10.17632/dbfdm6sy6x.1)
- 2025 silica gel 자료는 1분 간격으로 기록했다고 기술하지만 원시 파일은 공개되지 않고 본문에 데이터가 제공된다고만 적혀 있다. 그래프 디지털화는 가능하더라도 기계 판독 원시 데이터와 동일한 재현성을 갖지 않는다. (Hraiech et al., 2025: https://doi.org/10.1038/s41598-025-14677-7)
- 석고에서 동일 시편의 질량과 중심/표면 온도를 동시에 기록한 공개 사이클 자료는 **not found**. 따라서 다른 재료의 데이터는 모델 구현과 계측 파이프라인의 외부 점검에는 쓰되, 석고의 독립 실험 정확도로 보고하면 안 된다.

---

## 6. 재현 가능한 비교 실험

### 6.1 모델 비교군

| 모델 | 구성 | 검증하려는 가설 |
|---|---|---|
| B0 기준선 | 프로젝트의 현재 37점 첫 가습 데이터에서 만든 단일값 \(u_\mathrm{eq}(\phi)\), 상수 \(D\), 열–수분 피드백 없음, 이력 상태 없음 | 현재 모델의 성능 |
| B1 branch-only | 흡착/탈착 주곡선과 Huttunen형 \(\xi_\phi\), 온도 의존 저장량은 없음 | scanning branch만으로 질량 드리프트가 개선되는가 |
| M1 결합모델 | \(u_\mathrm{eq}(\phi,T,z_h)\), \(D_u(u,T)\), 표면 \(\beta_m\), 열수지와 \(q_s\) 포함 | 이력+열+수송 결합이 질량과 온도 극값을 함께 예측하는가 |
| M2 선택적 보정 | M1 + MHE 또는 저·고충실도 잔차 모델 | 온라인 관측으로 상태 오차를 보정할 수 있는가 |

B0의 37점 데이터는 프로젝트 내부 기준선이지 독립 실험 검증값이 아니다. 첫 가습 곡선 하나로 탈착 branch를 설명한다고 가정하지 않는다.

### 6.2 공개 spruce 데이터로 구현 검증

1. Mendeley Data v1의 원시 파일과 논문의 실험 조건을 고정하고, 파일 해시·버전·전처리 스크립트를 기록한다. (https://doi.org/10.17632/dbfdm6sy6x.1)
2. 첫 두 장기 평형 사이클을 파라미터 보정에 사용하고, 세 번째 장기 사이클을 같은 조건의 내부 검증으로 둔다.
3. 이후의 16/8시간 반복 사이클 3회(공기 유속 약 0.3 m/s)를 완전히 홀드아웃한다. 장기 사이클과 짧은 사이클 사이의 전이 능력을 평가한다.
4. RH, 공기 온도, 유속을 실측 경계 입력으로 넣는다. 논문에 보고된 표면 물질전달계수 예시 \(\beta_m=0.0135\ \mathrm{m/s}\) (1.0 m/s), \(0.0070\ \mathrm{m/s}\) (0.3 m/s)는 목재 시험의 고정값으로만 사용한다. (Richter et al., 2024: https://doi.org/10.1016/j.dib.2024.110686)
5. 팬 이상 사이클은 정상 학습에서 제외하고, 실측 RH/유속 경계를 넣은 교란 테스트로 별도 평가한다.
6. 온도 데이터는 별도 companion specimen에서 측정되므로, mass trace와 1분 단위 pointwise correlation을 만들지 않는다. 온도 극값의 부호·발생 시각은 사이클 단위 지표로만 사용한다.

### 6.3 사이클 질량 드리프트

한 사이클 \(k\)의 시작과 끝은 같은 RH와 같은 경로 방향에 도달한 시점으로 맞춘다. 기준 질량 \(m_\mathrm{ref}\)에 대한 사이클 드리프트는

\[
D_k=
\frac{m(t_{k,\mathrm{end}})-m(t_{k,\mathrm{start}})}
{m_\mathrm{ref}}
\]

로 정의한다. \(D_k\)의 단위는 \(\mathrm{kg/kg}\)이다. 반복 사이클 사이의 누적 드리프트는

\[
G_k=D_k-D_{k-1}
\]

로 둔다. 모델의 홀드아웃 오차는

\[
RMSE_D=
\sqrt{
\frac{1}{K}
\sum_{k=1}^{K}
(\widehat D_k-D_k)^2
}
\]

로 계산한다. 이력 루프의 모양을 추가로 비교하려면

\[
A_k=\oint_k u\,d\phi
\]

를 계산한다. \(\phi\)는 무차원 RH이므로 \(A_k\)의 단위는 \(\mathrm{kg/kg}\)다. \(D_k\)는 사이클 종료 시 잔류 드리프트, \(A_k\)는 루프 면적을 측정하므로 둘을 함께 보고한다.

### 6.4 온도 극값 시각

RH 반전 시각을 \(t_r\), 시편 온도와 주변 온도의 차를 \(\Delta T=T_s-T_\infty\)라 둔다. 다음 RH 전환 전까지의 창에서

\[
\tau_T^+
=
\arg\max_t \Delta T(t)-t_r
\]

\[
\tau_T^-
=
\arg\min_t \Delta T(t)-t_r
\]

로 정의한다. \(\tau_T^+\)는 가습/흡착에 따른 발열 극값의 지연, \(\tau_T^-\)는 건조/탈착에 따른 냉각 극값의 지연이며 단위는 분(min)이다. 예측 오차는

\[
e_{\tau^+}=|\widehat{\tau_T^+}-\tau_T^+|,\qquad
e_{\tau^-}=|\widehat{\tau_T^-}-\tau_T^-|
\]

로 둔다. 극값의 시간뿐 아니라 진폭 오차도 함께 기록한다. 2024 spruce 데이터에서는 온도 로그가 1분 간격이므로 그보다 세밀한 시간 정확도를 주장할 수 없다. 질량 측정은 수시간 간격이므로 질량 변화율의 순간 극값을 1분 단위로 검증할 수 없다. (Richter et al., 2024: https://doi.org/10.1016/j.dib.2024.110686)

### 6.5 석고 전용 홀드아웃 실험 제안

공개 자료로 석고 정확도를 검증할 수 없으므로 다음은 신규 실험 제안이다.

- 시편 하나의 질량을 연속 계량하면서 같은 시편의 중심과 표면에 열전대를 설치한다. 주변 RH·온도·유속도 동기화한다.
- 기준 질량은 결정수를 잃지 않는 상태로 정의하고, 실험 전후 TGA/XRD로 결정상 변화를 확인한다.
- 보정 세트는 23°C에서 주 흡착/탈착 곡선과 한 개의 부분 반전 경로를 포함한다. 예시 경로는 30→90→60→90→30% RH다.
- 홀드아웃은 다른 시편 또는 다른 재료 배치에서, 두 번째 온도(예: 30°C)와 중첩 반전 경로(예: 30→90→45→75→30→90% RH)를 사용한다. 위 RH 수치는 시험 설계 예시이며 석고에 대해 검증된 운전 한계가 아니다.
- 보정에 쓰지 않은 경로와 온도에서 B0, B1, M1을 비교한다. 표본 행이 아니라 시편/사이클 전체를 홀드아웃한다.
- 동일한 시편에서 \(D_k\), \(A_k\), \(\tau_T^+\), \(\tau_T^-\)를 모두 평가한다.

### 6.6 제안 모델을 무효화하는 결과

다음 중 하나가 발생하면 이력·열 결합 모델을 채택하지 않거나 구조를 수정해야 한다.

1. 홀드아웃 경로에서 M1이 B0보다 \(RMSE_D\)와 온도 극값 시각 오차를 개선하지 못한다.
2. 90% 또는 95% 예측구간이 홀드아웃 관측을 반복적으로 포함하지 못한다. 즉 파라미터 불확실성과 모델 불일치가 과소평가됐다.
3. 같은 RH·온도·현재 수분량에서 이전 turning point에 따른 차이가 측정 불확실성보다 작고, 이력 상태를 추가해도 예측이 개선되지 않는다. 이 경우 더 단순한 모델이 정당하다.
4. 잔차가 항상 탈착 방향에서만 한쪽으로 치우치거나, RH 반전 폭/시편 두께에 따라 체계적으로 커진다. 이는 branch 모델 또는 수송 모델이 빠진 현상을 의미한다.
5. 온도 극값 시각이 예측과 맞지 않는데 질량만 맞는다. 열용량·흡착열·경계 열전달이 잘못 식별됐을 가능성이 높다.
6. 질량 손실과 함께 결정상 변화가 확인된다. 이 경우 가역 흡습·탈착 모델만으로는 설명할 수 없고, 결정수/상변화 상태를 별도 모델링해야 한다.

프로젝트의 사전 검증 허용오차는 제공된 정보에서 **not found**. 임의의 “1% 이내” 같은 합격선을 만들지 않는다. 센서 불확실성, 사용 목적의 잔류수분 허용량, 목표 시간, 온도 안전 한계를 먼저 정하고 그 값으로 사전 등록한다. spruce 자료의 ±0.008 kg/kg는 그 목재·장치의 불확실성이므로 석고의 허용오차로 재사용하지 않는다.

---

## 7. 표준의 역할과 한계

| 표준 | 이 문제에서 쓸 역할 | 하지 않는 것 | 접근 |
|---|---|---|---|
| ISO 24353:2008/Amd 1:2021 | RH 변화에 대한 흡착/탈착 및 반복 습도 응답 시험의 측정 틀 | 시편 내부 온도와 이력 상태를 포함하는 석고 열·수분 모델의 계수를 제공하지 않음 | ISO 표준 본문 유료: https://www.iso.org/standard/70307.html |
| EN 15026:2023 | 건축 구성요소의 비정상 열·수분 수치해석 검증 틀; Annex A.6.3에서 이력 현상을 언급 | 모든 scanning curve, 반전 기억, 석고 결정수 반응을 자동 제공하지 않음 | CEN/BSI 표준 본문 유료: https://knowledge.bsigroup.com/products/hygrothermal-performance-of-building-components-and-building-elements-assessment-of-moisture-transfer-by-numerical-simulation |
| ASTM C1789-24 | 석고 패널 수분 측정기의 교정과 수분 정의 확인 | 동적 RH 반전 실험이나 내부 수분 확산 모델 검증 표준은 아님 | ASTM 표준 본문 유료: https://www.astm.org/c1789-24.html |

표준의 구체적인 판본·조항은 기존 webgpt.md에서 이미 다뤘으므로 여기서는 역할 경계만 정리했다. ISO 24353은 습도 변화에 대한 재료 응답을 측정하는 데 유용하지만, 온도 변화가 동시에 발생하는 반전 실험을 완전히 대체하지 않는다. EN 15026은 수치해석의 틀을 제공하지만, 석고의 scanning memory와 결정수 상태를 대신 식별하지 않는다. (ISO 24353: https://www.iso.org/standard/70307.html ; EN 15026:2023: https://knowledge.bsigroup.com/products/hygrothermal-performance-of-building-components-and-building-elements-assessment-of-moisture-transfer-by-numerical-simulation)

---

## 8. 이전 가능한 것과 이전할 수 없는 것

| 인접 분야에서 가져올 것 | 석고 엔진에서의 적용 | 가져오면 안 되는 것 |
|---|---|---|
| 목질 섬유판의 branch별 \(\xi_\phi\), \(\xi_T\) 모델 | 첫 번째 이력 상태 모델의 구조와 온도 의존 저장량 | LDF의 \(A,B,D_w,\mu\) 계수 |
| Willems의 열완화/경계 RH 보정 | 표면 온도와 국소 RH를 결합하고 외부 경계층을 분리 | 목재·실리카겔의 열완화 계수 |
| AAM의 Weibull/dual-porosity 동역학 | 고정 RH 단계에서 단일 Fick 모델과 비교할 축약 동역학 모델 | AAM의 시간척도와 평형 시간 |
| DDI의 반복 scanning curve 측정 | 주곡선 외에 nested reversal 데이터 확보 | DDI의 23°C 결과를 석고 평형값으로 간주 |
| 토양 SWRC의 path-driven 기억 상태 | turning point stack 또는 축약 공극 기억 \(z_h\) | 토양의 액상 수분보유·수리전도 계수 |
| 산업용 건조기의 MHE/EMPC | 질량·온도 관측으로 \(u,z_h\) 추정 후 RH/T setpoint 최적화 | 실리카겔의 에너지 절감률·계수 |
| Bayesian 및 bi-fidelity 학습 | 파라미터 구간·모델 불일치 추정, 물리모델 잔차 보정 | 고충실도 데이터 없이 신경망으로 물리모델 대체 |
| 목재/실리카겔의 온도 의존 흡착열 | 다중 온도 등온선과 열량 측정으로 \(q_s\) 식별 | 타 재료의 \(q_s\) 수치 |
| 석고의 결정수 분석 | 수분 기준 질량과 상변화 상태를 분리 | 105°C 오븐 건조 질량을 무조건 자유수 기준으로 사용 |

---

## 9. 이 관점이 우리 사례를 바꾸는 결론

| 우리 사례에 대한 변경/권고 | 근거 출처 |
|---|---|
| 현재 RH·수분량만 저장하지 말고 마지막 반전점과 이력 상태 \(z_h\)를 save/restore 상태에 포함 | Huttunen & Vinha 2024: https://doi.org/10.1080/19401493.2023.2293847 ; Zheng et al. 2026: https://doi.org/10.1016/j.jhydrol.2026.136300 |
| 온도 변화에 따른 국소 표면 RH와 열완화를 질량 전달 경계조건에 포함 | Willems 2022: https://doi.org/10.1016/j.ijthermalsci.2021.107296 ; Thorell & Wadsö 2017: https://doi.org/10.1080/07373937.2017.1331239 |
| 수분 확산계수는 상수 하나로 고정하지 말고 \(D_u(u,T)\)를 실험으로 식별 | Chidiac et al. 2025: https://doi.org/10.1016/j.conbuildmat.2025.141583 ; Huttunen & Vinha 2024: https://doi.org/10.1080/19401493.2024.2370558 |
| 석고용 흡착열 \(q_s\)와 phase-stable 기준 질량을 별도 실험으로 확보 | Shi et al. 2026: https://doi.org/10.1007/s00226-026-01781-8 ; ASTM C1789-24: https://www.astm.org/c1789-24.html ; NASA NTRS 2022: https://ntrs.nasa.gov/citations/20220010268 |
| 2024 spruce 원시 데이터로 질량 사이클 드리프트와 온도 극값 평가 코드를 외부 검증 | Richter et al. 2024: https://doi.org/10.1016/j.dib.2024.110686 ; Mendeley Data: https://doi.org/10.17632/dbfdm6sy6x.1 |
| 석고는 같은 시편에서 질량·표면온도·중심온도를 동시 계측한 별도 홀드아웃 실험을 수행 | 공개 석고 동시 데이터 not found; spruce dataset의 companion-sample 한계: https://doi.org/10.1016/j.dib.2024.110686 |
| 예측값은 단일 점이 아니라 \(u(H)\), \(t_\mathrm{target}\), 온도 극값과 posterior predictive interval로 출력 | Monsalve-Bravo et al. 2024: https://doi.org/10.1016/j.memsci.2024.122833 ; Chai et al. 2025: https://doi.org/10.1016/j.compind.2025.104274 |
| setpoint 탐색은 MHE 상태 추정과 variable-horizon MPC로 확장하되, 경제 성과는 석고 데이터로 다시 검증 | Chai et al. 2026: https://doi.org/10.1016/j.compchemeng.2026.109569 |

**최종 권고:** 현재의 단일 등온선 모델을 바로 폐기할 필요는 없다. 이를 B0로 고정하고, 먼저 branch-only B1을 추가한 뒤, 온도·수분 수송을 결합한 M1을 단계적으로 비교한다. 공개 spruce 데이터는 코드와 지표의 외부 점검에 사용하고, 석고의 독립 정확도 주장은 같은 시편 질량–온도 동시 계측과 경로 홀드아웃 실험이 끝난 뒤에만 한다. 석고 고유 \(D_u\), \(q_s\), scanning parameter의 수치 범위와 검증 허용오차는 현재 **not found**.

---

## 참고문헌 및 공개 자료

1. Huttunen, P., & Vinha, J. (2024). Temperature-dependency of hysteretic sorption in hygrothermal modelling of wood fibreboard sheathing: analysis of exterior wall laboratory experiments. *Journal of Building Performance Simulation*, 17(4), 395–405. https://doi.org/10.1080/19401493.2023.2293847
2. Huttunen, P., & Vinha, J. (2024). Effect of temperature-dependent and hysteretic sorption in computational mould risk analyses of wood fibreboard sheathing. *Journal of Building Performance Simulation*, 17(5), 585–597. https://doi.org/10.1080/19401493.2024.2370558
3. Willems, W. (2022). Improved boundary conditions for models of coupled heat and water vapor transfer between an adsorbent and the ambient. *International Journal of Thermal Sciences*, 172, 107296. https://doi.org/10.1016/j.ijthermalsci.2021.107296
4. Maaroufi, M., Bennai, F., Belarbi, R., & Abahri, K. (2021). Experimental and numerical highlighting of water vapor sorption hysteresis in the coupled heat and moisture transfers. *Journal of Building Engineering*, 42, 102321. https://doi.org/10.1016/j.jobe.2021.102321
5. Thorell, A., & Wadsö, L. (2017/2018). Determination of external mass transfer coefficients in dynamic sorption (DVS) measurements. *Drying Technology*, 36(3), 332–340. https://doi.org/10.1080/07373937.2017.1331239
6. Richter, J., et al. (2024). Dynamic moisture transport in spruce wood under cyclic step changes in relative humidity: experimental data. *Data in Brief*, 55, 110686. https://doi.org/10.1016/j.dib.2024.110686
7. Richter et al. (2024), Mendeley Data v1, CC BY 4.0. https://doi.org/10.17632/dbfdm6sy6x.1
8. Frandsen, H., et al. (2025). Water vapour sorption in twelve mineral and bio-based building materials measured by the Dynamic Dewpoint Isotherm method. *Building and Environment*, 279, 112695. https://doi.org/10.1016/j.buildenv.2025.112695
9. Chidiac, T. J., et al. (2025). Kinetic modelling of dynamic vapour sorption for predicting equilibrium isotherms in alkali-activated binders. *Construction and Building Materials*, 483, 141583. https://doi.org/10.1016/j.conbuildmat.2025.141583
10. Hraiech, I., Zallama, B., Belkhiria, S., Zili-Ghedira, L., Maatki, C., Hassen, W., Hadrich, B., & Kolsi, L. (2025). Experimental characterization of silica gel adsorption and desorption isotherms under varying temperature and relative humidity in a fixed bed reactor. *Scientific Reports*, 15, 29041. https://doi.org/10.1038/s41598-025-14677-7
11. Thybring, E. E., Boardman, C. R., Zelinka, S. L., & Glass, S. V. (2021). Common sorption isotherm models are not physically valid for water in wood. *Colloids and Surfaces A: Physicochemical and Engineering Aspects*, 627, 127214. https://doi.org/10.1016/j.colsurfa.2021.127214
12. Shi, J., Zhou, F., Qian, L., Dong, H., Cai, J., Lv, J., & Avramidis, S. (2026). Water sorption in wood: temperature and extractive influence on heat of sorption. *Wood Science and Technology*, 60(4). https://doi.org/10.1007/s00226-026-01781-8
13. Zheng, S., et al. (2026). A path-driven structural evolution framework for SWRC hysteresis inspired by pore expansion and contraction processes. *Journal of Hydrology*. https://doi.org/10.1016/j.jhydrol.2026.136300
14. Zheng et al. (2026), model code. https://github.com/ShiweiZheng/Path-Driven-SWRC-Hysteresis-Model
15. Monsalve-Bravo, G. M., et al. (2024). Interpreting gas sorption isotherms in glassy polymers using a Bayesian framework. *Journal of Membrane Science*, 689, 122833. https://doi.org/10.1016/j.memsci.2024.122833
16. De, S., & Brewick, P. T. (2024). A bi-fidelity DeepONet approach for modeling hysteretic systems under uncertainty. *Computer Methods in Applied Mechanics and Engineering*, 418, 116517. https://doi.org/10.1016/j.cma.2023.116517
17. Chai, Y., et al. (2025). State estimation for industrial desiccant air dryers using hybrid mechanistic and machine learning models. *Computers in Industry*, 168, 104274. https://doi.org/10.1016/j.compind.2025.104274
18. Chai, Y., et al. (2026). Variable-horizon economic model predictive control for cyclic industrial air dryers using hybrid models and state estimation. *Computers & Chemical Engineering*, 207, 109569. https://doi.org/10.1016/j.compchemeng.2026.109569
19. ASTM C1789-24. Standard Test Method for Calibration of Hand-Held Moisture Meters on Gypsum Panels. https://www.astm.org/c1789-24.html
20. ISO 24353:2008/Amd 1:2021. Hygrothermal performance of building materials and products — Determination of moisture adsorption/desorption properties in response to humidity variation. https://www.iso.org/standard/70307.html
21. EN 15026:2023. Hygrothermal performance of building components and building elements — Assessment of moisture transfer by numerical simulation. https://knowledge.bsigroup.com/products/hygrothermal-performance-of-building-components-and-building-elements-assessment-of-moisture-transfer-by-numerical-simulation
22. ACS (2025). Geochemical Transformations of Gypsum Under Multiple Environmental Settings and Implications for Ca-Sulfate Detection on Mars. https://doi.org/10.1021/acsomega.5c03392
23. NASA NTRS (2022). Thresholds of Temperature and Time for Mars Sample Return. https://ntrs.nasa.gov/citations/20220010268
24. Monsalve-Bravo et al. Bayesian data/code record. https://doi.org/10.6084/m9.figshare.25419217
