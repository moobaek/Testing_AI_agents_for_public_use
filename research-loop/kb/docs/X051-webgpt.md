---
id: X051-webgpt
question_id: X051
domain: quality-metrology-maintenance
source: webgpt
title: 자기상관이 있는 공정의 관리도
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #28 — 센서가 연속적으로 비슷한 값을 내는 공정에서 허위 경보가 늘어나는 원인을 분리하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X051 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X051 연구보고서 — 자기상관이 있는 공장 신호의 관리도 오경보, 잔차 관리도와 보정 관리도, 독립 검증

조사일: 2026-11-28. 대상: TAKT와 같은 이산시간 생산 시뮬레이터 및 AMS 계측·감지 단계. 딥리서치 도구를 사용하지 않고 일반 웹 검색으로 표준, 원저 논문, 저자 소속기관, 공개 데이터 문서를 조사하였다. 아래의 수식 유도와 추가 수치실험은 문헌에서 직접 인용한 결과와 구분한다.

## 0. 결론 및 근거 수준

**채택 권고: 정상 운전상태별 기준 모델을 봉인하고, 한 스텝 앞 예측 혁신(innovation)에 대한 관리도와 원신호 수준을 감시하는 자기상관 보정 관리도를 경쟁 후보로 둔다. 보류 데이터에서 동일한 오경보 예산으로 검출 지연을 비교한다. 명목상 3σ, EWMA 3σ, CUSUM h=5만을 근거로 합격시키지 않는다.**

- **확립:** 전통적인 SPC의 독립성 가정이 위배되면 특히 이동범위 기반 Individuals–MR, EWMA, CUSUM의 성능이 설계값과 달라진다. ISO 7870-9는 정상 자기상관에 대한 잔차 방식 및 직접 한계 보정 방식을 다룬다. 출처: https://www.iso.org/standard/69641.html ; https://www.iteh.us/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020 ; https://www.nist.gov/programs-projects/statistical-process-monitoring-autocorrelated-data
- **확립된 조건부 결과:** 정확한 AR 모델에서 잔차는 혁신 오차가 된다. 하지만 높은 양의 자기상관에서 실제 지속 수준 변화의 잔차 신호가 빠르게 작아질 수 있다. 따라서 잔차 단독 감시가 항상 우수하지 않다. Runger & Willemain (1995), Journal of Quality Technology 27(4), 283–292: https://doi.org/10.1080/00224065.1995.11979608 ; 원문 https://scispace.com/pdf/model-based-and-model-free-control-of-autocorrelated-4lrtk3idhn.pdf
- **일반 실무:** 정상 이력(Phase I)으로 모델 및 한계를 산정하고 이후 데이터(Phase II)로 감시한다. 기준 표준물(check standard) 반복 측정과 Gauge R&R로 제품 변동과 계측 변동을 구분한다. 출처: https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm
- **조건부·논쟁적 선택:** 잔차 EWMA/CUSUM, 자기상관 보정 EWMA(EWMAST), 배치평균, 원관측 관리도 중 하나를 보편 최적이라고 선언할 근거는 없다. Lu & Reynolds (1999)의 비교에서는 원관측 EWMA와 잔차 Shewhart 조합이 전반적으로 양호하나 모든 상황에서 최적은 아니었다. 출처: https://doi.org/10.1080/00224065.1999.11979925 ; https://asq.org/quality-resources/articles/control-charts-for-monitoring-the-mean-and-variance-of-autocorrelated-processes?id=8436758662b54409b03906f5e1dd7a51
- **프로젝트 설계 권고(외부 표준의 규정 아님):** 경보와 정비 명령을 분리하고, 기준 판·검사 스케줄·고장 발생·수리 완료·독립 품질 확인을 함께 기록한다. 통계 감지의 개선과 경제성 개선을 별도 판정한다. 실제 반도체 라인에서 독립 참값·정비 개입·검사 변경·용량 손실까지 동일 시간축으로 갖춘 공개 검증 세트: **not found**.

## 1. 문제 경계, 샘플링, 데이터 가용성

### 1.1 무엇을 감시하는가

공정 상태와 계측 시스템의 상태를 서로 다른 상태 변수로 놓는다. 다음은 본 연구의 제안 모형이며 측정 시스템 분석의 근거는 C. M. Croarkin (2003), NIST/SEMATECH Engineering Statistics Handbook, Chapter 2이다. https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

$$
y_{i,t}=q_{i,t}+b_{g,t}+d_{g,o,t}+\eta_{i,g,t},\qquad
y^{ref}_{i,t}=q_{i,t}+\eta^{ref}_{i,t}.
$$

| 기호 | 뜻과 단위 |
|---|---|
| $q_{i,t}$ | 제품 i의 물리적 참값(예: 막두께 nm, 치수 μm, 질량 g), 시뮬레이터 내부 평가 전용 또는 독립 측정으로 추정 |
| $y_{i,t}$ | 생산계측기 g가 반환한 실제 관측값, 동일 물리 단위 |
| $b_{g,t}$ | 계측기의 편향·드리프트, 동일 물리 단위 |
| $d_{g,o,t}$ | 측정 조건·작업자 o·설정 차이에 따른 항, 동일 물리 단위 |
| $\eta_{i,g,t}$ | 측정 반복오차, 동일 물리 단위; 자기상관 가능 |
| $y^{ref}_{i,t}$ | 독립 기준계측 결과, 동일 물리 단위 |
| $\eta^{ref}_{i,t}$ | 기준계측 불확도에 대응하는 오차; 0으로 무조건 가정하지 않음 |

독립이고 평균 0인 가법 오차라는 제한된 가정 아래 $\mathrm{Var}(y)=\mathrm{Var}(q)+\mathrm{Var}(\eta)$, 더 일반적으로는 두 항의 공분산을 두 배 더한다. 단일 센서 값만으로 제품의 변화인지 센서 편향인지 일반적으로 식별할 수 없다. 예를 들어 $(q,b)$에 각각 $+a,-a$를 더하면 동일한 y가 나온다(본 보고서 모형에서의 대수적 비식별성). 따라서 기준 표준물의 반복 검사, 교차 계측, 작업자·게이지·제품을 포함한 반복 실험을 활용한다. NIST는 기준 표준물 이력으로 시간에 따른 편향과 변동을 추적하고 게이지 반복성·재현성·안정성 및 드리프트를 평가하도록 안내한다. 출처: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc222.htm

관리도는 통계적으로 정상 기준에서 벗어났는지를 묻는다. 규격 한계(USL/LSL)를 통계적 관리한계와 동일시하지 않는다. 불량 참값, 게이지 오류, 통계적 경보, 개입 효과는 서로 별개의 평가 항목으로 둔다(본 연구 권고; 관련 NIST SPC 개념: https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc3.htm).

### 1.2 샘플링 간격과 자기상관

시뮬레이션 계산 간격 $\Delta_{\rm sim}$과 실제 센서 샘플 간격 $\Delta_s$를 별도로 정의한다(초). 센서의 유효 측정 시점, 전달 시점, 결과가 실제 경보에 사용 가능해진 시점을 구분한다. 같은 센서 값을 여러 틱 동안 유지하는 zero-order hold는 새로운 관측이 아니다. 본 권고의 근거: ISO 7870-9의 정상 과정, 샘플링 간격 논의 및 NIST의 ACF 정의. https://www.iso.org/standard/69641.html ; https://www.iteh.us/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020 ; https://www.itl.nist.gov/div898/handbook/eda/section3/eda331.htm

약정상(weakly stationary) 구간에서:

$$
E[X_t]=\mu,\quad \gamma(k)=\mathrm{Cov}(X_t,X_{t-k}),\quad
\rho(k)=\gamma(k)/\gamma(0).
$$

$X_t,\mu$는 물리 단위, $\gamma$는 제곱 단위, $\rho$는 무차원, $k$는 샘플 수로 물리 시차는 $k\Delta_s$초이다. 등간격 n개 자료의 표본 ACF 추정 예:

$$
\widehat\rho(k)=
\frac{\sum_{t=k+1}^{n}(x_t-\bar x)(x_{t-k}-\bar x)}
{\sum_{t=1}^{n}(x_t-\bar x)^2}.
$$

독립 잡음이라는 귀무가설의 개별 시차에 대한 근사 비교선 $\pm1.96/\sqrt n$은 탐색 도구이지 모든 시차의 동시 신뢰대역도, 비선형 독립성의 보증도 아니다. 잔차 ACF, PACF, 잔차 분포, 제곱 잔차 및 이분산을 함께 살핀다. 출처: https://www.itl.nist.gov/div898/handbook/eda/section3/eda331.htm ; https://www.statsmodels.org/stable/statespace.html ; https://www.iteh.us/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020

연속 완화 과정의 한 예로 $\rho(\Delta)=\exp(-\Delta/\tau_c)$를 가정하면 $\tau_c$는 상관 시간(초)이다. 등간격 AR(1)에서 $\phi=\rho(1)$라 할 때 m개마다 관측하면 $\phi_{\rm new}=\phi^m$. 예를 들어 $\phi=0.9$, m=10이면 0.349로 줄어든다(가정된 AR(1)의 계산값, 현장 실측치 아님). 다만 짧은 이상을 건너뛰게 되므로 원래 고해상도 데이터는 보존하고 경보 해상도와 패턴 윈도우를 따로 선정한다. Runger & Willemain (1995) 및 Zhang (2001 발표, 2002 수록)의 배치 및 간격 논의: https://doi.org/10.1080/00224065.1995.11979608 ; https://ndl.ethernet.edu.et/bitstream/123456789/27934/1/Chandra%20Gulati%2C_2002.pdf

모든 센서에 적용할 단일 자기상관 임계값(예: 0.3만 넘으면 무조건 변경) 또는 보편적 초 단위 샘플링 범위: **not found**. 허용 오경보, 이상 지속시간, 운전 모드, 샘플 비용에 따라 결정하는 것이 본 연구의 권고다.

### 1.3 기준 이력과 시점 누출 방지

Phase I은 독립적인 정상 이력으로 구성하며 recipe, 제품군, 장비, 운전 모드(off/idle/ramp/steady), 센서 설정·단위, 검사 주기, 정비/교정 이력으로 구분한다. 이상을 이유 없이 삭제하지 말고 독립 기준 확인으로 배제 이유를 기록한다. Phase I 내에서 시간순 검증 및 모델 선택, 별도 정상 보정 세트에서 경보 한계 결정, 마지막에 한 번도 보지 않은 Phase II 시드·시계열에서 성능을 평가한다. 정상 전환·시동 구간을 정상 상태와 혼합하여 정상 과정으로 간주하지 않는다. NIST 과거 정상 이력 가정 및 ISO 정상 과정 범위, Jensen 등 (2006), Journal of Quality Technology 38(4), 349–364의 모수 추정 효과 리뷰: https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm ; https://www.iso.org/standard/69641.html ; https://doi.org/10.1080/00224065.2006.11918623

경보 시점의 정보집합을 정의한다.

$$
{\cal F}_{t^-}=\sigma(\text{시각 t 이전에 수신한 관측과 당시 알려진 운전 입력}),
\quad
\widehat y_{t|t^-}=E_0[Y_t|{\cal F}_{t^-}].
$$

현재 y가 들어온 후에만 잔차와 통계량을 계산한다. 고장의 실제 시작/종료, 미래 검사 결과, 미래 정비 결과, 전체 시계열 smoothing, 미래 이동평균, Phase II에서 다시 추정한 기준은 감지기의 입력 금지. 평가기는 참값과 개입 로그에 접근 가능하지만 온라인 감지기는 불가능해야 한다. 상태공간의 filtered와 smoothed 구분 및 예측 사용 근거: https://www.statsmodels.org/stable/statespace.html . 이 데이터 접근 계약과 아래 필드는 본 연구의 구현 제안이다.

| 기록 묶음 | 최소 필드 |
|---|---|
| 관측 | run_id, sensor_id, equipment_id, lot/wafer_id, event_time, available_time, y, unit, sample_interval_s, quality_flag, observed_mode, recipe |
| 기준 | model_id/version/hash, Phase I ID, fit_end_time, model_type, parameter_vector, sampling_policy, variance_scale, limit_version, state_init |
| 경보 | alarm_time, prediction, innovation, statistic, limit, model_version, alarm_id, eligible_exposure, 이유 코드 |
| 독립 평가 | true_fault_id, fault_onset/end, true_q 또는 reference_measurement와 불확도, reference_time, intervention_type, intervention_start/end, inspection_change, capacity_loss |
| 결과 | detection, delay_s, false_alarm_episode, independent_outcome, missed/censored, intervention_cost, good_output |

## 2. 전통적 관리도가 언제 오작동하는가 — 수식

### 2.1 I–MR의 분산 과소추정

NIST Individuals chart의 통상적인 정의는 $MR_t=|X_t-X_{t-1}|$이고 한계는 $\bar X\pm3\overline{MR}/1.128$이다. 독립 정규 표본 2개의 범위 상수 1.128은 $2/\sqrt\pi$의 반올림이다. 출처: https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm

정상 Gaussian AR(1), 주변 분산 $\sigma_x^2$ 및 lag-1 $\phi$라는 가정에서 차분의 분산과 절댓값 평균을 유도하면:

$$
\begin{aligned}
\mathrm{Var}(X_t-X_{t-1})&=2\sigma_x^2(1-\phi),\\
E[MR_t]&=2\sigma_x\sqrt{(1-\phi)/\pi},\\
\widehat\sigma_{\rm MR}&\longrightarrow \sigma_x\sqrt{1-\phi}.
\end{aligned}
$$

따라서 정상 이력 무한 길이 근사에서 한 점 초과 확률은
$$p_{\rm point}=2[1-\Phi(3\sqrt{1-\phi})],$$
$\Phi$는 표준정규 누적분포함수이다. 아래 숫자는 원저의 측정 결과가 아니라 이 식의 계산값이다. 근거 공식과 AR(1) 가정: https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm ; https://doi.org/10.1080/00224065.1995.11979608

| $\phi$ | MR 추정 σ/실제 주변 σ | 실효 한계(주변 σ 단위) | 정상 한 점 초과 확률(근사) |
|---:|---:|---:|---:|
| -0.5 | 1.225 | 3.674 | 0.024% |
| 0 | 1 | 3 | 0.270% |
| 0.25 | 0.866 | 2.598 | 0.937% |
| 0.5 | 0.707 | 2.121 | 3.389% |
| 0.75 | 0.500 | 1.500 | 13.361% |
| 0.9 | 0.316 | 0.949 | 34.278% |

**주의:** 참 주변 σ를 사용한 raw Individuals ±3σ라면 정상 Gaussian AR(1)의 주변 한 점 초과확률 자체는 $\phi$와 무관하게 0.270%이다. 그러나 초과가 시간상 군집화되고 최초 경보의 run-length 분포가 달라질 수 있다. $1/p_{\rm point}$는 독립 시행이 아닌 경우 최초 경보 ARL이 아니다. I–MR과 참 σ 기반 Individuals를 구분해야 한다. 이는 위 식으로 유도되는 구별이며 일반 SPC의 상관 영향에 대한 원저: https://doi.org/10.1080/00401706.1994.10485393 ; https://doi.org/10.1080/00224065.1995.11979608

### 2.2 부분군 평균의 관리한계

크기 n의 연속 측정 평균 $\bar X_n$에 대해 공분산을 직접 합산하면

$$
\mathrm{Var}(\bar X_n)=\frac{\sigma_x^2}{n}\left[1+2\sum_{k=1}^{n-1}(1-k/n)\rho(k)\right].
$$

괄호를 $D_n$이라 하면 $n_{\rm eff}=n/D_n$은 평균 분산 관점의 유효 표본 수(검정 전체의 보편 자유도 아님). 양의 상관에서는 독립 가정의 $\sigma_x/\sqrt n$이 작아지고, 음의 상관에서는 반대일 수 있다. AR(1)에서 $\rho(k)=\phi^k$, 큰 n에 대한 $D_n\to(1+\phi)/(1-\phi)$. $\phi=0.9$이면 극한 설계효과 19(유도값). 시간순 표본 평균의 한계는 이 분산을 써야 하고, 배치 간 상관도 따로 검증한다. 출처: Zhang (2001/2002) 위 발표 논문, 383–394쪽의 보정 평균 관리도 설명 https://ndl.ethernet.edu.et/bitstream/123456789/27934/1/Chandra%20Gulati%2C_2002.pdf ; Runger & Willemain (1995) https://doi.org/10.1080/00224065.1995.11979608

### 2.3 정상 AR과 잔차

AR(p):

$$
X_t-\mu=\sum_{j=1}^p\phi_j(X_{t-j}-\mu)+\epsilon_t,\qquad E[\epsilon_t|{\cal F}_{t-1}]=0.
$$

$p$는 시차 차수, $\phi_j$는 무차원, $\epsilon_t$는 물리 단위, 그 표준편차 $\sigma_e$도 같은 단위. 정상 AR(1) $|\phi|<1$에서 Gaussian iid $\epsilon_t\sim N(0,\sigma_e^2)$를 가정하면 $\sigma_x^2=\sigma_e^2/(1-\phi^2)$, $\rho(k)=\phi^k$. 기준 추정값을 봉인하고

$$
\widehat X_{t|t-1}=\hat\mu+\hat\phi(X_{t-1}-\hat\mu),\quad
r_t=X_t-\widehat X_{t|t-1},\quad u_t=r_t/\hat\sigma_e
$$

로 표준화한다. ARX는 예측 가능한 레시피·제어입력의 효과를 포함한다. 불규칙 측정 간격이라면 등간격 AR 계수를 그대로 적용하지 말고 간격별 상태전이 모형 또는 해당 간격 모델을 이용한다(설계 권고). 정확한 AR(1) 모델에서는 $r_t=\epsilon_t$. 하지만 오차의 독립성과 분포는 실제 보류 데이터에서 검증해야 한다. Alwan & Roberts (1988), Journal of Business & Economic Statistics 6(1), 87–95, 잔차 SPC의 원저: https://doi.org/10.1080/07350015.1988.10509640 ; Zhang (2001/2002): https://ndl.ethernet.edu.et/bitstream/123456789/27934/1/Chandra%20Gulati%2C_2002.pdf

### 2.4 상태공간/혁신 방식

센서가 공정 참상태와 잡음을 모두 담을 때의 일반 선형 상태공간 표현(설계 후보):

$$
\begin{aligned}
s_t&=A_t s_{t-1}+B_t a_t+w_t,\quad w_t\sim N(0,Q_t),\\
y_t&=H_t s_t+D_t a_t+v_t,\quad v_t\sim N(0,R_t),\\
\hat s^-_t&=A_t\hat s^+_{t-1}+B_t a_t,\\
P^-_t&=A_tP^+_{t-1}A_t^\top+Q_t,\\
\nu_t&=y_t-H_t\hat s^-_t-D_t a_t,\\
S_t&=H_tP^-_t H_t^\top+R_t,\\
u_t&=S_t^{-1/2}\nu_t,\\
K_t&=P^-_tH_t^\top S_t^{-1},\\
\hat s^+_t&=\hat s^-_t+K_t\nu_t,\quad
P^+_t=P^-_t-K_tS_tK_t^\top.
\end{aligned}
$$

$s_t$는 물리 상태 벡터(온도, 드리프트 등 성분별 단위), $a_t$는 당시 알고 있는 입력, $A,B,H,D$는 성분 간 단위 변환을 포함하는 계수 행렬, $P,Q$는 상태 공분산, $R,S$는 관측 단위의 공분산, $\nu_t$는 관측 단위의 혁신, $u_t$는 무차원. 독립 정규 과정·관측 잡음과 올바른 모형이라는 가정에서 표준화 혁신이 정규 백색잡음이 된다. 다변량은 $S_t=L_tL_t^\top$ Cholesky 분해 후 $L_t^{-1}\nu_t$로 표준화 가능하며, 정상 $d$차원 혁신의 제곱합 $\nu_t^\top S_t^{-1}\nu_t\sim\chi_d^2$ (정규 모형에서의 분포 결과). 상태와 계수를 구분하고 Phase II에서 계수는 고정하되 필터 내부 상태는 인과적으로 갱신한다. 출처: https://www.statsmodels.org/stable/statespace.html ; 표준화 혁신 구현 https://github.com/statsmodels/statsmodels/blob/main/statsmodels/tsa/statespace/kalman_filter.py

R과 Q가 물리적으로 식별되지 않으면 센서 고장인지 제품 고장인지 분리했다는 주장을 하지 않는다. 기준 표준물과 반복·교차 계측으로 독립 추정하며, 상태추정이 이상을 흡수하는 문제에 대비하여 원신호/절대 물리 규격 감시도 병행한다(권고). 출처: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://doi.org/10.1080/00224065.1999.11979925

### 2.5 Shewhart, EWMA, CUSUM의 온라인 재귀식

표준화 잔차 $u_t$에 대한 Shewhart: $|u_t|>L$이면 경보. i.i.d. 표준정규에서 $L=3$이면 양측 정상 한 점 확률은 $2[1-\Phi(3)]$이다. 단위 없는 비교. NIST Individuals chart: https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm

EWMA:

$$
Z_0=0,\quad Z_t=(1-\lambda)Z_{t-1}+\lambda u_t,\quad 0<\lambda\le1.
$$
$$
\mathrm{Var}_0(Z_t)=\frac{\lambda}{2-\lambda}\left[1-(1-\lambda)^{2t}\right]
$$

는 독립 단위분산 혁신 및 $Z_0=0$일 때의 유도값이다. $|Z_t|>L\sqrt{\mathrm{Var}_0(Z_t)}$이면 경보; 일정한 정상상태 한계는 $L\sqrt{\lambda/(2-\lambda)}$. 둘은 초기 구간에서 같지 않으므로 구현 옵션과 초기화를 명시한다. 원시 단위의 X를 투입한다면 중심 $\mu$, 분산 $\sigma_x^2$를 곱한다. NIST의 작은 변화 검출 및 평활 계수 예시 0.2–0.3(0.15도 사용)은 출발 후보이지 산업 공통 최적 설정이 아니다. 출처: https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm

양측 tabular CUSUM:

$$
C_0^+=C_0^-=0,\quad
C_t^+=\max(0,C_{t-1}^++u_t-k),\quad
C_t^-=\max(0,C_{t-1}^--u_t-k).
$$

$\max(C_t^+,C_t^-)>h$에서 경보. $u,k,h,C$는 무차원 표준화 관측 단위. 정규 독립이고 목표 이동량이 $\delta_u$일 때 $k=\delta_u/2$가 표준적인 시작 선택이다. NIST Dataplot은 $k=0.5$, $h=5$를 기본 예로 제공하며 h의 흔한 범위는 4–5이다. 이 값만으로 ARL이 보증되지 않는다. https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/cusum.htm ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/cusumarl.htm

### 2.6 원신호 EWMAST: 상관을 없애지 않고 한계를 고친다

$Z_t=(1-\lambda)Z_{t-1}+\lambda X_t$, $Z_0=\mu$로 놓고 $a=1-\lambda$이면 정상 일반 과정의 EWMA 분산은 이중 공분산 합으로 유도된다.

$$
\mathrm{Var}(Z_t)=\sigma_x^2\frac{\lambda}{2-\lambda}
\left[1-a^{2t}+2\sum_{k=1}^{t-1}a^k\rho(k)(1-a^{2(t-k)})\right].
$$
$$
\mathrm{Var}(Z_\infty)=\sigma_x^2\frac{\lambda}{2-\lambda}
\left[1+2\sum_{k=1}^\infty a^k\rho(k)\right].
$$
$$
\text{AR(1):}\quad
\mathrm{Var}(Z_\infty)=\sigma_x^2\frac{\lambda}{2-\lambda}\frac{1+a\phi}{1-a\phi}.
$$

$\lambda$와 $a,\phi,\rho$는 무차원, $Z$는 원신호 단위. $\mu\pm L\sqrt{\mathrm{Var}(Z)}$를 후보 한계로 둔다. 예: $\lambda=.2$, $\phi=.9$에서 분산 팽창계수 $(1+.72)/(1-.72)=6.143$, 표준편차는 독립 한계보다 2.478배 크다(유도값). 이 조정은 주변 분산에 관한 정확한 식이지 최초 경보 ARL의 보정 자체는 아니므로 $L$을 다시 검증한다. 출처: N. F. Zhang (1998), Technometrics 40(1), 24–38, https://doi.org/10.1080/00401706.1998.10485479 ; Zhang (2001/2002), 분산식 (6), https://ndl.ethernet.edu.et/bitstream/123456789/27934/1/Chandra%20Gulati%2C_2002.pdf ; ISO 7870-9 §4.3.1 https://www.iteh.fr/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020

잔차 경보와 수준 경보를 OR로 합치면 개별 경보 한계를 유지하더라도 합성 오경보가 증가할 수 있다($P(A\cup B)=P(A)+P(B)-P(A\cap B)$). 따라서 장비·센서 집합 전체 OR, 다중 경보 규칙, AMS 운전상태별 중복 감지까지 포함하여 보정한다. Lu & Reynolds (1999) 조합 비교: https://doi.org/10.1080/00224065.1999.11979925

### 2.7 왜 정확한 잔차 모델도 지속 이동을 놓칠 수 있는가

정상 $X_t=\mu+V_t$, $V_t=\phi V_{t-1}+\epsilon_t$라 하고 첫 변화 시각 $\tau$부터 관측 수준에 일정량 $d$가 더해진다고 가정한다. AR 계수와 평균은 고정하고 실제 직전 관측을 사용하면

$$
E[r_t]=
\begin{cases}
0&t<\tau,\\
d&t=\tau,\\
(1-\phi)d&t>\tau .
\end{cases}
$$

$d$는 원신호 물리 단위이며 $\delta_x=d/\sigma_x$, $\delta_e=d/\sigma_e$를 구분한다. 이후 잔차 표준화 이동량은 $\delta_x\sqrt{(1-\phi)/(1+\phi)}$. $\phi=.9$, $\delta_x=1$이면 첫 혁신 이동량 2.294, 이후 약 0.229이다(유도). 구조 방정식의 절편에 d를 투입하는 변화는 이 관측 level shift와 다른 fault mechanism이며 시간 응답을 별도로 생성해야 한다. 원저: Runger & Willemain (1995), 식 (5)–(12) https://scispace.com/pdf/model-based-and-model-free-control-of-autocorrelated-4lrtk3idhn.pdf ; https://doi.org/10.1080/00224065.1995.11979608

동일 논문에서 $\epsilon$이 iid 정규이고, 처음 이동량 $d/\sigma_e$ 이후 이동량 $(1-\phi)d/\sigma_e$인 잔차 Shewhart의 정확한 ARL을 구할 수 있다. $p_1=P(|N(d/\sigma_e,1)|>L)$, $p_2=P(|N((1-\phi)d/\sigma_e,1)|>L)$이면

$$
\mathrm{ARL}_{\rm RES}=1+(1-p_1)/p_2.
$$

따라서 첫 기회를 놓치면 높은 $\phi$에서 지연이 길어질 수 있다. 이는 모델이 잘못되었다는 뜻이 아니라 감지 목표의 변환이다. 원신호의 보정 EWMAST 및 절대 규격 점검을 후보로 두는 이유다.

### 2.8 추정 오차와 잔차

실제 $\mu,\phi$ 대신 고정 추정값 $\hat\mu,\hat\phi$를 쓰면 정상에서 다음의 분해가 성립한다.

$$
r_t=\epsilon_t+(\phi-\hat\phi)(X_{t-1}-\mu)+(1-\hat\phi)(\mu-\hat\mu).
$$
$$
E_0[r_t]=(1-\hat\phi)(\mu-\hat\mu),\quad
\mathrm{Var}_0(r_t)=\sigma_e^2+(\phi-\hat\phi)^2\sigma_x^2
$$

(정상 AR(1), Phase I 추정값을 조건으로 고정, 현재 혁신과 직전 상태 독립). 잔차의 시간 상관도 남을 수 있고, 분모 $\hat\sigma_e$가 잘못 추정되면 관리한계 오차가 더해진다. 관련 원저 Nima Shariati (2021, 온라인 2020), Communications in Statistics – Theory and Methods 50(24), 5738–5758: https://doi.org/10.1080/03610926.2020.1736303 ; https://www.tandfonline.com/doi/full/10.1080/03610926.2020.1736303 . 그러므로 참 모수 알고 있는 실험과 실제 추정한 Phase I 실험을 구분한다.

## 3. ARL, 오경보, 검출 지연의 정의 및 비교 조건

첫 경보 샘플 번호를 $T=\inf\{t\ge1:g_t>h_t\}$라고 정의한다. 양측의 경우 $g_t$는 절댓값/양방향 최대 통계량이다.

$$
\mathrm{ARL}_0=E_0[T]=\sum_{m=0}^{\infty}P_0(T>m),\qquad
\mathrm{ARL}_1=E_1[T]
$$

$\mathrm{ARL}_1$은 처음 샘플부터 변화한 zero-state 실험의 경우이다. iid 단일점 Shewhart에서는 $P(T>m)=(1-\alpha)^m$이므로 $\mathrm{ARL}_0=1/\alpha$; $L=3$에서 약 370.4샘플. EWMA와 CUSUM은 독립 관측을 넣어도 통계량은 과거와 연결되어 있으므로 이 기하분포 공식을 적용하지 않는다. VanBrackle & Reynolds (1997), EWMA and CUSUM Control Charts in the Presence of Correlation (Communications in Statistics – Simulation and Computation), ARL 및 정상상태 ARL의 적분/Markov 계산: https://digitalcommons.kennesaw.edu/facpubs/1175/ ; NIST CUSUM ARL https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/cusumarl.htm

Markov 상태 $z$가 관리도 내부 통계량과 필요한 AR 상태를 포함하고 $D$가 계속 감시하는 영역이라면 1단계 조건부 기댓값으로

$$
m(z)=1+\int_D m(z')P(dz'|z),\quad z\in D,\qquad m(z)=0\quad (z\notin D).
$$

상태 격자에서 $m=\mathbf1+Pm$, $m=(I-P)^{-1}\mathbf1$ (흡수까지 유한한 경우), $P$는 비경보 상태 간 substochastic 전이행렬. EWMA/CUSUM/상관 데이터의 상태를 빠뜨리면 계산이 틀어진다. 적분 및 Markov 접근의 근거: https://digitalcommons.kennesaw.edu/facpubs/1175/ ; Wardell, Moskowitz & Plante (1994), Technometrics 36(1), 3–17 https://doi.org/10.1080/00401706.1994.10485393

유한 관측창 H에서는 첫 경보가 없는 반복을 폐기하지 않는다.

$$
\widehat F_0(H)=\frac{\sum_{i=1}^{N_0}\mathbf1(T_i\le H)}{N_0},\qquad
\widehat{\mathrm{RMST}}_0(H)=N_0^{-1}\sum_{i=1}^{N_0}\min(T_i,H).
$$

$N_0$는 정상 독립 평가 스트림 수. RMST는 H까지 제한된 평균(단위 샘플), H 이후 미경보는 우측 검열로 남긴다. 이 값은 ARL의 하한이지 무한 ARL의 완전한 추정값이 아니다. 시간으로 변환할 때 등간격이면 $\mathrm{ATS}=\Delta_s\mathrm{ARL}$ (초), 단 실제 첫 관측 기준 및 전달 지연을 포함할 때에는 타임스탬프로 직접 계산한다.

변화 시각 $\tau$를 주입한 평가에서는 선행 오경보가 없었던 스트림에 대해 $\mathcal D=T-\tau+1$ (샘플, 변화 당일 검출은 1). 실제 물리 시간 지연은 $t_{\rm alarm}-t_{\rm fault}$ (초, 동시 검출 0). 변화 이전 경보 비율 $P(T<\tau)$, 조건부 지연 $E[\mathcal D|T\ge\tau]$, 그리고 유한 창 W에서의 검출률 $P(\tau\le T<\tau+W|T\ge\tau)$을 함께 보고한다. 선행 오경보 스트림과 후행 미검출 스트림을 별도 보고하고 조건부 지연에만 숨기지 않는다. 운전 중 재시작은 경보 episode 정의와 reset 규칙을 미리 고정한다. Wardell 등(1994) run-length 분포 원저 및 평균만 보는 것의 한계: https://doi.org/10.1080/00401706.1994.10485393 ; https://journals.sagepub.com/doi/10.1111/j.1937-5956.1994.tb00121.x

실제 운영 오경보율은 정상 평가 가능한 감시시간으로 나눈다.

$$
\mathrm{FAR}_{h}=N_{\rm false\ episodes}/T_{\rm eligible,normal,h}.
$$

분자는 중복 알림을 episode로 묶은 정상 오경보 수, 분모는 정상 상태에서 검사/감시가 활성화된 시간(h); 장비별 또는 전체 장비시간을 명시한다. 생산 중지 및 미측정 시간이 분모를 인위적으로 바꾸지 않도록 전체 예정 시간당 수치와 감시 커버리지도 보고한다. 경보 하나가 여러 센서를 울리는 경우 중복 집계와 고장 이벤트 매칭(허용 시간창·동시 사건)을 사전 정의한다. 이것들은 본 연구의 시뮬레이터 판정 정의이며 특정 ISO 의무 수치는 아니다.

## 4. 기존 문헌의 정량 및 정성 비교

### 4.1 원저의 공개 ARL 수치: Runger & Willemain (1995)

George C. Runger, Thomas R. Willemain (1995), Model-Based and Model-Free Control of Autocorrelated Processes, Journal of Quality Technology, 27(4), 283–292. 출판사 https://doi.org/10.1080/00224065.1995.11979608 ; 공개 원문 https://scispace.com/pdf/model-based-and-model-free-control-of-autocorrelated-4lrtk3idhn.pdf . 원문 Table 1, p.285 및 식 (8)–(12)의 일부를 재정리했다. 모수 정확히 알려진 Gaussian AR(1), 잔차 Shewhart ±3$\sigma_e$, abrupt level shift, 이동량 분모는 혁신 표준편차 $\sigma_e$이다. ARL 단위는 관측 개수.

| $\phi$ | $d/\sigma_e=0$ | 0.5 | 1 | 2 | 4 |
|---:|---:|---:|---:|---:|---:|
| 0 | 370.38 | 155.22 | 43.89 | 6.30 | 1.19 |
| .25 | 370.38 | 212.32 | 80.37 | 13.59 | 1.32 |
| .50 | 370.38 | 280.33 | 152.69 | 37.93 | 2.00 |
| .90 | 370.38 | 364.51 | 345.87 | 260.48 | 32.74 |
| .99 | 370.38 | 368.95 | 362.76 | 312.00 | 59.30 |

해석: 동일한 정상 ARL에서 $d/\sigma_e=1$ 변화의 검출 지연이 43.89에서 345.87로 증가한다($\phi=0$ 대비 .90). 이것은 주변 표준편차 기준으로 같은 크기의 이동을 비교한 표가 아니다. 위 2.7절의 식으로 재계산 가능하다. 출처: 같은 논문의 Table 1, https://scispace.com/pdf/model-based-and-model-free-control-of-autocorrelated-4lrtk3idhn.pdf

같은 원저의 Table 6 (p.290)는 더 긴 정상 CUSUM ARL 20,000관측에 맞춘 잔차 방식(RES)과 단순 비중첩 배치평균 방식(UBM)을 비교한다. 아래는 해당 표 일부이며 이동량은 원표의 $d/\sigma_e$, 관측 단위 지연이다. 배치크기 b는 원관측 수.

| $\phi$ | 방법 | b | 정상 ARL | 이동 0.5 | 이동 1 | 이동 2 |
|---:|---|---:|---:|---:|---:|---:|
| .25 | RES | 1 | 20000 | 133 | 27 | 10 |
| .25 | UBM | 4 | 20000 | 120 | 24 | 9 |
| .50 | RES | 1 | 20000 | 246 | 54 | 19 |
| .50 | UBM | 8 | 20000 | 215 | 47 | 19 |
| .90 | RES | 1 | 20000 | 2237 | 760 | 296 |
| .90 | UBM | 58 | 20000 | 1958 | 646 | 257 |
| .99 | RES | 1 | 20000 | 14011 | 10355 | 6441 |
| .99 | UBM | 596 | 20000 | 12690 | 8761 | 5071 |

출처: https://scispace.com/pdf/model-based-and-model-free-control-of-autocorrelated-4lrtk3idhn.pdf ; https://doi.org/10.1080/00224065.1995.11979608 . 배치가 유효한 대안일 수 있다는 증거이지, b=58 또는 b=596을 실제 센서에 그대로 적용하라는 뜻은 아니다. 특히 짧은 고장에는 한 배치의 수집시간 자체가 지연이다. 원문 PDF의 텍스트 표를 열어 확인했고 페이지 이미지 접근은 실패했다; Table 1은 제시한 수식으로도 검산할 수 있다.

### 4.2 NIST 비교 연구의 확인 범위

| 연구(저자, 연도, 발표처) | 확인한 결과 | 확인 한계 및 URL |
|---|---|---|
| Nien F. Zhang (1999), Comparisons of Control Charts for Autocorrelated Data, NIST 서지상 Journal of the American Statistical Association | EWMAST, residual CUSUM/EWMA, X chart의 ARL 비교를 연구한다는 초록을 확인 | 정식 권·호·쪽, DOI, 완전한 원문과 수치표 **not found**. NIST 서지 표기만 인용; 다른 2000 논문과 동일하다고 단정하지 않음. https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data |
| Zhang (1998), A Statistical Control Chart for Stationary Process Data, Technometrics 40(1), 24–38 | 강하지 않은 자기상관 및 크지 않은 이동에 EWMAST가 유리하다는 초록 | 해당 논문의 수치표 원문 **not found**. https://doi.org/10.1080/00401706.1998.10485479 |
| Zhang (2000), Statistical control charts for monitoring the mean of a stationary process, Journal of Statistical Computation and Simulation 66, 249–258 | 후속 저자 발표에서 $\phi=.25,.5,.75,.9$ 및 $d/\sigma_x=.5,1,2,3$ 실험 설명. 명목 EWMA/CUSUM이 .25에서도 정상 ARL 감소 | 2000 원문의 전체 수치표 **not found**. NIST 연구목록 https://www.nist.gov/programs-projects/statistical-process-monitoring-autocorrelated-data ; 저자 후속 발표 원문 https://ndl.ethernet.edu.et/bitstream/123456789/27934/1/Chandra%20Gulati%2C_2002.pdf |
| Zhang (2001 발표/2002 논문집), Statistical Process Monitoring for Autocorrelated Data, Advances in Statistics, Combinatorics and Related Areas, pp.383–394 | 원문 비교 설명: .25에서 EWMAST·잔차 EWMA·잔차 CUSUM 비슷함; .5에서 EWMAST 유리; .75에서 작은/중간 이동에 EWMAST 유리; .9에서 중간/큰 이동에는 잔차 X, 작은/중간 이동에는 EWMAST와 X가 유리한 경우 | NIST 웹 서지는 2001 및 Journal of Applied Mathematics and Decision Sciences로 별도 표기; 실제 접근한 논문집 원문 기준으로 인용. https://www.nist.gov/publications/statistical-process-monitoring-autocorrelated-data ; https://ndl.ethernet.edu.et/bitstream/123456789/27934/1/Chandra%20Gulati%2C_2002.pdf |
| Chao-Wen Lu, Marion R. Reynolds Jr. (1999), EWMA Control Charts for Monitoring the Mean of Autocorrelated Processes, Journal of Quality Technology 31(2), 166–188 | AR(1)+관측 잡음 모형. 약/중간 상관에서는 잔차 EWMA와 보정 원관측 EWMA 검출시간이 비슷하며 큰 상관과 큰 변화에서 잔차가 다소 빠름 | 원문 수치표/모수 추정 효과 세부 수치 **not found**. 출판사 초록 https://doi.org/10.1080/00224065.1999.11979913 |
| Lu & Reynolds (1999), Control Charts for Monitoring the Mean and Variance of Autocorrelated Processes, Journal of Quality Technology 31(3), 259–274 | 원관측 EWMA+잔차 Shewhart의 조합이 전반적으로 양호하나 모든 변화에 최적은 아님 | 원문 수치표 **not found**. https://doi.org/10.1080/00224065.1999.11979925 ; https://asq.org/quality-resources/articles/control-charts-for-monitoring-the-mean-and-variance-of-autocorrelated-processes?id=8436758662b54409b03906f5e1dd7a51 |

위 연구들의 상관 강도 정의, 변화 생성법, 오경보 보정, 시작상태가 서로 같지 않을 수 있다. 특히 Lu & Reynolds의 AR(1)+측정 잡음은 순수 AR(1)과 다르다. 우열이 다르다는 사실을 단순한 모순으로 판정하지 않는다.

실측 사례: P. Winkel & N. F. Zhang (2004), Serial correlation of quality control data—on the use of proper control charts, Scandinavian Journal of Clinical and Laboratory Investigation 64(3), 195–203. 수개월 정상으로 판단된 임상 검사 QC 계측에서 양의 상관 시 통상 EWMA의 오경보, EWMAST의 감소가 보고됐다. https://doi.org/10.1080/00365510410005442 ; https://pubmed.ncbi.nlm.nih.gov/15222629/ ; https://www.nist.gov/publications/serial-correlation-quality-control-data-use-proper-control-charts . NIST의 별도 등록 초록에 11개 시계열 중 6개 유의 상관이 보고되어 있다. https://www.nist.gov/publications/statistical-process-control-biochemical-and-hematological-quality-control-data . 이를 반도체 공장 일반 비율로 해석하지 않는다. 각 시계열의 독립 hold-out 정상 경보 정확한 횟수 및 원시 다운로드 데이터: **not found**.

### 4.3 추정 오차 및 기준 오염에 대한 문헌 근거

Jensen, Jones-Farmer, Champ & Woodall (2006), Effects of Parameter Estimation on Control Chart Properties: A Literature Review, Journal of Quality Technology 38(4), 349–364는 Phase I 추정의 추가 변동이 Phase II 성능을 바꾼다는 문헌을 정리했다. https://doi.org/10.1080/00224065.2006.11918623 ; https://digitalcommons.georgiasouthern.edu/math-sci-facpubs/494

Shariati (2021), Communications in Statistics – Theory and Methods 50(24), 5738–5758은 AR(1) 기준 표본 200개, 모의 반복 1000회, 정상 목표 ARL 370.37, level shift 0, 1, 2, 3 주변 표준편차 등을 대상으로 LS와 강건 추정 IRFFT 잔차 관리도를 비교했다(온라인 원문 §5 검색 가능한 내용). 오염 없는 Phase I에서는 LS 검출 지연이 조금 더 짧았으며 오염 있는 Phase I에서는 강건 방식 지연이 작고 오염이 증가할 때 차이가 커졌다고 보고한다. https://www.tandfonline.com/doi/full/10.1080/03610926.2020.1736303 ; https://doi.org/10.1080/03610926.2020.1736303 ; 저자 소속기관 https://lup.lub.lu.se/search/publication/22487f77-44f8-434c-b859-c96584f0315a . 해당 논문의 각 오염 조합별 Table 1/2 정확한 ARL 숫자: **not found**(출판사 직접 열기 403, 검색 색인으로 본문 일부 확인). 강건 방식이 모든 공장 데이터에 최적이라는 결론은 지지하지 않는다.

특정 공정에서 요구되는 최소 Phase I 표본 수의 일반 기준: **not found**. 모수 조건부 오경보 성능의 하위/상위 분위수와 표본 크기 민감도를 보류 실험으로 측정한다. 다음 절에서는 이러한 빈칸을 명시하고 독립적인 수치실험을 추가한다.

## 5. 본 조사에서 실제 실행한 재현 수치실험 (문헌 수치 아님)

### 5.1 설정과 비교 방법

별도 Python/NumPy/Numba 모의실험을 현재 채팅에서 실행하였다. 생성 원리는 Runger & Willemain (1995)의 AR(1) 및 관측 수준 이동식, NIST I–MR/EWMA/CUSUM, Zhang EWMAST 분산식이다. 근거 URL: https://doi.org/10.1080/00224065.1995.11979608 ; https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm ; https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/cusum.htm ; https://doi.org/10.1080/00401706.1998.10485479 . 아래의 결과는 본 보고서 자체의 합성 데이터로, 외부 출판된 실측치가 아니며 원본 생성 코드가 5.5절에 있다.

- 정상 $x_0\sim N(0,1)$, $x_t=\phi x_{t-1}+\sqrt{1-\phi^2}\epsilon_t$, $\epsilon_t\sim N(0,1)$ 독립. 주변 표준편차를 모든 $\phi$에서 1로 맞췄다.
- $\phi\in\{0,.25,.5,.9,-.5\}$, 관측 수준 $y_t=x_t+d$ for t≥1; $d\in\{0,.5,1,2\}$ (주변 σ 단위). 변화 직전 관측은 $x_0$. 급격한 level shift만, t=1 발생, zero-state 관리도 시작.
- 정상 보정용 4000개 스트림 seed=51001, 길이 370; 보류 평가용 다른 4000개 seed=51002, 길이 2500. 같은 평가 난수를 모든 알고리즘과 변화 조건에 적용해 짝 비교. 표준정규 혁신 float32, 최초 상태 float64. 7개 알고리즘의 상태는 0으로 시작.
- I–MR raw는 Phase I 무한길이 이상적 $\sigma_{\rm MR}=\sqrt{1-\phi}$를 이용한다(실제 MR 추정 오차 제외). raw EWMA 및 raw CUSUM은 주변 σ=1의 관측을 독립이라고 잘못 가정한 명목 비교군. 잔차 I, EWMA, CUSUM은 참 $\phi$와 $\sigma_e$ 사용. EWMAST는 참 ACF로 정상상태 분산 보정. $\lambda=.2$, EWMA의 일정 한계 사용, CUSUM $k=.5$; 명목 한계 L=3, h=5.
- 공정 정상에서 370관측 이내 경보 위험 목표 $p_*=1-(1-.00269979606326)^{370}\simeq0.632$를 설정. 이는 비교용 가상의 목표이지 공장 허용 오경보 정책이 아니다. 보정 스트림마다 최초 370점 통계량의 최댓값을 구하고 그 $(1-p_*)$ 분위수를 경보 한계로 고정하였다. EWMAST와 raw EWMA의 통계량은 상수배만 다르므로 이 방식의 개별 한계 보정 후 두 경보 결과는 동일하다.
- 평가에서는 $F_0(370)$, $E[\min(T,2500)]$, 미경보 검열 비율을 계산한다. 위험값은 0–1 비율이며 RMST 단위는 관측 수. 정상 이력에서 실모수를 추정한 추가 실험은 5.4절.
- 실험적 한계: 참모수 비교는 실제 공장 독립 참값을 사용하지 않는다. 재보정 없이 상태가 변하는 실험, 시동 모드, 고장 종료, 결측·비정규 및 여러 센서 합성 경보는 아래 향후 검증 항목이며 아직 실측 평가하지 않았다.

### 5.2 정상 오경보: 명목 한계의 실패

각 셀은 보류 4000 스트림에서 정상 370샘플 안에 적어도 한 번 오경보가 난 비율(%). 반올림된 실험값.

| $\phi$ | raw I–MR | raw EWMA | raw CUSUM | 잔차 I | 잔차 EWMA | 잔차 CUSUM | EWMAST |
|---:|---:|---:|---:|---:|---:|---:|---:|
| -.5 | 8.4 | 0.2 | 0.0 | 63.3 | 49.0 | 54.4 | 55.8 |
| 0 | 63.3 | 49.0 | 54.4 | 63.3 | 49.0 | 54.4 | 49.0 |
| .25 | 96.8 | 91.3 | 96.0 | 63.3 | 49.0 | 54.4 | 43.1 |
| .5 | 100.0 | 99.9 | 99.9 | 63.3 | 49.0 | 54.4 | 34.6 |
| .9 | 100.0 | 100.0 | 100.0 | 63.3 | 49.0 | 54.4 | 16.9 |

정상 RMST(2500 관측 제한)도 다음과 같다.

| $\phi$ | raw I–MR | raw EWMA | raw CUSUM | 잔차 I | 잔차 EWMA | 잔차 CUSUM | EWMAST |
|---:|---:|---:|---:|---:|---:|---:|---:|
| -.5 | 1890.9 | 2482.5 | 2495.4 | 374.6 | 553.9 | 472.4 | 445.7 |
| 0 | 374.6 | 553.9 | 472.4 | 374.6 | 553.9 | 472.4 | 553.9 |
| .25 | 110.0 | 150.0 | 117.5 | 374.6 | 553.9 | 472.4 | 653.1 |
| .5 | 35.0 | 61.7 | 52.6 | 374.6 | 553.9 | 472.4 | 813.8 |
| .9 | 6.6 | 33.8 | 29.0 | 374.6 | 553.9 | 472.4 | 1445.3 |

검열 비율(정상 2500 이후 미검출) 예: $\phi=-.5$ raw I–MR/EWMA/CUSUM은 각각 55.6%, 98.7%, 99.6%; $\phi=.9$ EWMAST 29.7%; 잔차 I/EWMA/CUSUM은 각각 0.1%, 1.4%, 0.6%로 모든 $\phi$에서 동일했다. 0% 또는 100% 반올림 수치는 정확한 모집단 확률이 아니다. 명목 EWMA의 한계는 독립에서도 이 실험의 목표와 다르며, 자기상관 분산만 맞춘 EWMAST도 고정 L=3이면 같은 최초 경보 위험을 갖지 않는다. 따라서 목표에 비해 너무 빈번하거나 너무 둔감한 양쪽 실패가 있다.

### 5.3 정상 보정 뒤 검출 지연을 비교

보정 한계와 보류 정상 위험. 각 한계는 해당 알고리즘 점수의 단위, $\phi$ 순서에 대응. I–MR 열 L은 MR σ 단위이다.

| $\phi$ | raw I–MR L | raw EWMA L | raw CUSUM h | 잔차 I L | 잔차 EWMA L | 잔차 CUSUM h | EWMAST L |
|---:|---:|---:|---:|---:|---:|---:|---:|
| -.5 | 2.432 | 1.930 | 2.676 | 2.995 | 2.865 | 4.802 | 2.948 |
| 0 | 2.995 | 2.865 | 4.802 | 2.995 | 2.865 | 4.802 | 2.865 |
| .25 | 3.456 | 3.438 | 6.838 | 2.995 | 2.865 | 4.802 | 2.808 |
| .5 | 4.219 | 4.162 | 10.304 | 2.995 | 2.865 | 4.802 | 2.725 |
| .9 | 8.615 | 5.868 | 32.806 | 2.995 | 2.865 | 4.802 | 2.367 |

보류 데이터의 보정 후 정상 370관측 이내 경보율은 61.6–64.2% 범위, 제한 평균은 368.7–384.9관측, 검열 비율은 약 0–0.3%였다. (각각 35개 표 조합의 최소·최대, 자체 계산.) 이 실험의 가상 목표 63.2%에 근접하며 표본 4000에서 비율의 대략적인 표준오차 $\sqrt{p(1-p)/4000}$는 p=.632에서 0.0076이다. 하지만 이는 목표 ARL=370을 직접 맞춘 것이 아니고, 작은 검열 차이와 수명분포 차이는 남는다.

다음 표는 **보정 후** 변화 발생 첫 샘플부터 첫 경보까지의 제한 평균 지연(관측 수), 모든 스트림 분모 4000. EWMAST는 보정된 raw EWMA와 동일하므로 별도 표시. 실제 수치는 5.5절 재현 코드 결과.

| $\phi$ | $d/\sigma_x$ | raw I–MR | raw EWMA | raw CUSUM | 잔차 I | 잔차 EWMA | 잔차 CUSUM | EWMAST |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| -.5 | .5 | 153.1 | 14.3 | 21.7 | 60.7 | 13.1 | 13.0 | 14.3 |
| -.5 | 1 | 43.7 | 4.8 | 5.4 | 10.3 | 4.7 | 5.0 | 4.8 |
| -.5 | 2 | 5.8 | 2.3 | 2.3 | 2.1 | 2.4 | 2.6 | 2.3 |
| 0 | .5 | 155.5 | 36.9 | 36.2 | 155.5 | 36.9 | 36.2 | 36.9 |
| 0 | 1 | 44.1 | 9.8 | 10.0 | 44.1 | 9.8 | 10.0 | 9.8 |
| 0 | 2 | 6.2 | 3.6 | 3.9 | 6.2 | 3.6 | 3.9 | 3.6 |
| .25 | .5 | 160.8 | 58.2 | 49.8 | 205.6 | 60.4 | 59.7 | 58.2 |
| .25 | 1 | 46.6 | 15.1 | 14.4 | 76.1 | 15.3 | 15.2 | 15.1 |
| .25 | 2 | 7.1 | 4.7 | 5.3 | 12.1 | 4.6 | 4.9 | 4.7 |
| .5 | .5 | 175.3 | 90.9 | 69.8 | 258.2 | 100.4 | 99.9 | 90.9 |
| .5 | 1 | 54.4 | 24.4 | 21.6 | 124.0 | 26.7 | 25.6 | 24.4 |
| .5 | 2 | 8.8 | 6.6 | 7.9 | 24.1 | 6.6 | 6.6 | 6.6 |
| .9 | .5 | 228.1 | 204.7 | 174.3 | 338.8 | 264.2 | 277.9 | 204.7 |
| .9 | 1 | 91.3 | 82.6 | 72.9 | 219.6 | 131.7 | 130.4 | 82.6 |
| .9 | 2 | 17.9 | 18.9 | 25.5 | 11.0 | 18.0 | 17.8 | 18.9 |

예를 들어 $\phi=.9$, 작은 이동 .5에서 잔차 I보다 보정 원관측 CUSUM이 빠르지만 큰 이동 2에서는 잔차 I가 가장 빠르다. 본 실험의 임계값·k·λ 및 초기화 조건에서만의 비교이고, 다른 설정을 최적화한 원저와 순위가 반드시 동일할 필요는 없다. 명목 raw I–MR의 $\phi=.9$, 이동 .5에서 5.6관측 지연은 정상에서도 6.6관측마다 최초 경보가 발생하는 설계 실패의 결과이므로 그 속도를 우수 성능으로 인정하지 않는다. 물리 시간은 각 수치에 실제 센서 샘플 간격을 곱해야 한다. 5.3 표는 정상 위험만 맞춘 비교이지 정비 경제성까지 합격한 결과가 아니다.

### 5.4 추정 모수 민감도: 실제 Phase I 추정 후 고정

각 반복에서 독립 정상 훈련 n=50,200,1000개를 생성한 후 AR(1) intercept+slope OLS, $\hat\phi$를 [-.99,.99]로 절단, $\hat\mu=\hat c/(1-\hat\phi)$, 잔차 σ 추정 자유도 n−3. 훈련 난수 seed=51003+n. 이 추정값을 각 스트림마다 고정하고 보류 seed=51002의 같은 과정에 잔차 명목 한계를 사용한다. 참모수 알고리즘 기준 정상 위험(I/EWMA/CUSUM)은 63.3/49.0/54.4%; 참모수 ARL 제한 평균은 374.6/553.9/472.4. 각 열의 위험 분모 4000개 독립 Phase I/II 쌍, RMST 단위 관측. 추정모수 보정을 추가하지 않았으므로 성능 변동을 드러내는 민감도 실험이다.

| 실제 $\phi$ | n | 추정 $\hat\phi$ 중앙값 | 정상 위험 % (I/E/C) | 정상 RMST (I/E/C) | 1 주변 σ 이동 RMST (I/E/C) |
|---:|---:|---:|---|---|---|
| .5 | 50 | .456 | 68.4/68.5/71.6 | 431.3/489.5/455.1 | 172.9/61.7/54.1 |
| .5 | 200 | .489 | 65.5/56.5/61.6 | 391.2/534.1/482.9 | 136.5/36.2/30.8 |
| .5 | 1000 | .498 | 63.8/50.1/55.4 | 379.4/559.3/494.3 | 127.3/32.9/28.4 |
| .9 | 50 | .835 | 73.0/82.5/84.5 | 367.8/261.1/236.2 | 230.3/172.8/153.5 |
| .9 | 200 | .885 | 66.4/64.7/70.0 | 381.0/436.8/371.2 | 228.4/195.5/165.1 |
| .9 | 1000 | .897 | 63.8/52.1/57.9 | 381.0/526.2/451.8 | 220.9/180.0/154.0 |

예를 들어 $\phi=.5$, n=50에서 정상 위험이 커지면서 잔차 I의 제한 평균도 오히려 커졌다. 정상 run length 분포가 넓어진 탓에 평균과 일정 시간 내 오경보가 서로 다른 정보를 주는 사례이다. n=50, $\phi=.5$ 정상 I/E/C의 검열 비율 3.6/7.7/7.4%라는 결과도 함께 고려한다. 참모수에서 $\phi=.9$, 이동 1의 명목 I/E/C 지연은 223.0/180.8/148.1이다. 따라서 일부 추정 조건에서 검출 지연이 줄거나 늘 수 있으며 오경보 교정 없이 비교할 수 없다. 위 값은 공개 논문에서 가져온 것이 아니라 본 조사에서 실제 생성한 숫자이다. 문헌에서 추정 불확도의 근거: https://doi.org/10.1080/00224065.2006.11918623 ; https://doi.org/10.1080/03610926.2020.1736303

이 실험은 추정값에 대한 평균 성능만 집계했으며, 각 단일 고정 기준 모델별 조건부 위험을 측정할 충분한 다중 평가 복제를 수행하지 않았다. 조건부 보증은 추가 검증 필요. 기준 오염, 모형 차수 오류, 비정규 오차에 대한 검증 숫자 **not found**(이 자체 실험에서는 미실행; 문헌 정성 결과는 4.3절).

### 5.5 재현 코드 (Python 3 + numpy + numba)

아래는 위 자체 실험에 사용한 알고리즘·시드·초기화·추정 및 요약 재현 코드이다. NumPy 난수 버전, 부동소수점 차이로 소수점 마지막 자리는 달라질 수 있으니 환경 버전을 고정해 비교할 것. N=4000, H=2500에서 점수 배열의 메모리 사용량은 약 280 MB(7×4000×2500×4 bytes); 작은 배치로 실행하여도 된다. 난수 생성 방식 근거(다른 구현 대안): R stats arima.sim https://cran.r-project.org/doc/manuals/r-devel/packages/stats/refman/stats.html ; AR 및 관리도 식의 문헌은 5.1절과 동일하다.

    import numpy as np
    from numba import njit
    from math import sqrt

    @njit
    def scores(phi, delta, Z, x0, mu, ph, se):
        # columns: raw I-MR, raw EWMA, raw CUSUM,
        # residual I, residual EWMA, residual CUSUM, EWMAST
        n, H = Z.shape
        out = np.empty((n, H, 7), np.float32)
        s = sqrt(1-phi*phi)
        lam, a = .2, .8
        v = sqrt(lam/(2-lam)*(1+a*phi)/(1-a*phi))
        vi = sqrt(lam/(2-lam))
        for i in range(n):
            x = x0[i]
            prev = x
            ewx = ewr = cpx = cnx = cpr = cnr = 0.
            for j in range(H):
                x = phi*x + s*Z[i,j]
                y = x + delta
                r = (y-mu[i]-ph[i]*(prev-mu[i]))/se[i]
                prev = y
                ewx = a*ewx + lam*y
                ewr = a*ewr + lam*r
                cpx = max(0., cpx+y-.5)
                cnx = max(0., cnx-y-.5)
                cpr = max(0., cpr+r-.5)
                cnr = max(0., cnr-r-.5)
                out[i,j,0] = abs(y)/sqrt(1-phi)
                out[i,j,1] = abs(ewx)/vi
                out[i,j,2] = max(cpx,cnx)
                out[i,j,3] = abs(r)
                out[i,j,4] = abs(ewr)/vi
                out[i,j,5] = max(cpr,cnr)
                out[i,j,6] = abs(ewx)/v
        return out

    @njit
    def runlen(s, lim):
        n, H, m = s.shape
        out = np.full((n,m), H+1, np.int32)
        for i in range(n):
            for k in range(m):
                for j in range(H):
                    if s[i,j,k] > lim[k]:
                        out[i,k] = j+1
                        break
        return out

    N, H, K = 4000, 2500, 370
    target = 1-(1-0.00269979606326)**K
    nom = np.array([3.,3.,5.,3.,3.,5.,3.])

    def inputs(seed, h):
        rng = np.random.default_rng(seed)
        return (rng.standard_normal((N,h),dtype=np.float32),
                rng.standard_normal(N))

    def summary(t):
        return ((t<=K).mean(axis=0),
                np.minimum(t,H).mean(axis=0),
                (t>H).mean(axis=0))

    for phi in [0., .25, .5, .9, -.5]:
        mu = np.zeros(N)
        ph = np.full(N, phi)
        se = np.full(N, sqrt(1-phi*phi))
        Z, x0 = inputs(51001,K)
        s = scores(phi,0.,Z,x0,mu,ph,se)
        cal = np.quantile(s.max(axis=1),1-target,axis=0)
        del s,Z
        Z,x0 = inputs(51002,H)
        for d in [0.,.5,1.,2.]:
            s = scores(phi,d,Z,x0,mu,ph,se)
            for name,limits in [('nom',nom),('cal',cal)]:
                print(phi,d,name,limits,summary(runlen(s,limits)))
            del s
        if phi in [.5,.9]:
            for n in [50,200,1000]:
                rng = np.random.default_rng(51003+n)
                train = np.empty((N,n))
                train[:,0] = rng.standard_normal(N)
                for j in range(1,n):
                    train[:,j] = (phi*train[:,j-1]+
                        sqrt(1-phi*phi)*rng.standard_normal(N))
                x,y = train[:,:-1],train[:,1:]
                xm,ym = x.mean(1),y.mean(1)
                bh = (((x-xm[:,None])*(y-ym[:,None])).sum(1)/
                      ((x-xm[:,None])**2).sum(1))
                bh = np.clip(bh,-.99,.99)
                c = ym-bh*xm
                muh = c/(1-bh)
                seh = np.sqrt(((y-c[:,None]-bh[:,None]*x)**2
                              ).sum(1)/(n-3))
                for d in [0.,1.]:
                    s = scores(phi,d,Z,x0,muh,bh,seh)
                    t = runlen(s,nom)
                    print('est',phi,n,d,np.median(bh),
                          [z[3:6] for z in summary(t)])
                    del s

## 6. ISO와 공개 데이터: 사용할 수 있는 검증 자원

### 6.1 ISO 7870-9:2020의 확인

공식 ISO 페이지에서 제목 Control charts — Part 9: Control charts for stationary processes, 2020-06 초판, 2026년 재확인으로 유효하다는 점을 확인했다. https://www.iso.org/standard/69641.html

제공된 iTeh URL은 검색 색인에서 본문 일부를 확인했으나 직접 open에서는 cache miss가 발생했다. 별도 iTeh 표준 preview PDF의 텍스트와 다른 언어의 동일 표준 판매 페이지도 확인했다. https://www.iteh.us/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020 ; https://cdn.standards.iteh.ai/samples/69641/6a0cf9ea075e4a13b0f7a443f0857627/ISO-7870-9-2020.pdf ; https://www.iteh.fr/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020

| 범위 | 확인 내용 및 적용 |
|---|---|
| §1, §4.1 | 정상 과정의 관리도; 공정 자체 및 측정계 양쪽에서 자기상관 가능 |
| §4.2 | 잔차 관리도와 모델 유효성 점검. 알루미늄 냉간 압연 냉각액 점도 일별 50개 예제 및 ACF 잔차 점검 |
| §4.3.1 | 원자료 EWMA 통계량의 상관을 반영한 한계 조정 |
| §5 | 분산 변화 감시 범위. NIST Zhang & Pintar의 EWMS 관련 연구도 참고 |
| §6 | 샘플링 간격 및 비중첩 평균 같은 데이터 처리 대안; 간격을 늘리면 중요한 이벤트를 놓칠 수 있음 |
| Annex B | 전통적 관리도에 양의 자기상관이 미치는 영향 비교의 존재 확인. 공식 원문 표 전체와 개별 ARL **not found** |

§6 내용 검색 가능한 공개 페이지: https://previewnorm.com/iso/ISO%207870-9-2020%20PDF.pdf (비공식 미러로 출처 수준 제한). 분산 변화: Nien F. Zhang & Adam L. Pintar (2014 온라인), Monitoring Process Variability for Stationary Process Data, Quality and Reliability Engineering International, https://doi.org/10.1002/qre.1672 ; NIST 연구목록 https://www.nist.gov/programs-projects/statistical-process-monitoring-autocorrelated-data . NIST 개별 등록 페이지는 학술지 메타데이터가 목록과 다르므로 DOI와 연구목록을 우선했다: https://www.nist.gov/publications/monitoring-process-variability-stationary-process-data .

ISO 공식 유료 전문을 구입하거나 전체 규범 요구를 대조하지 않았다. 표준 완전 준수 인증의 근거로 이 조사를 사용하지 않는다. ISO가 공장 전용 특정 오경보율, 특정 훈련 데이터 수, 특정 k/h/λ를 의무화한다는 근거 **not found**.

### 6.2 재현용 자료와 원천 데이터

| 자료·저자/연도/발표처 | 검증 가능한 대상 | 제약 및 원천 URL |
|---|---|---|
| 본 보고서의 Gaussian AR(1) 발생기 | φ, 변화 시각/크기, 참 혁신, 동일 시드, 무고장 대조, 추정 오차, 오경보/지연 회귀 테스트 | 합성 실험, 실제 공장 물리 계수 아님. 5.5절 코드; 모델 근거 https://doi.org/10.1080/00224065.1995.11979608 |
| R stats arima.sim | ARMA/ARIMA 정상/비정상 데이터 발생, 혁신 분포 변경 및 시드 재현 | 물리·정비 라벨은 별도 정의. https://cran.r-project.org/doc/manuals/r-devel/packages/stats/refman/stats.html |
| Rieth, Amsel, Tran, Cook (2017), Harvard Dataverse, Additional Tennessee Eastman Process Simulation Data for Anomaly Detection Evaluation | 정상/고장 train/test, faultNumber·simulationRun·sample 기반 분리. 20종 고장, 반복 500개, 3분 간격, 훈련 25시간·시험 48시간. | 합성 화학 플랜트 데이터이며 실제 반도체 기준측정 아님. 원 데이터 DOI https://doi.org/10.7910/DVN/6C3JR1 ; 후속 원저의 데이터 설계 설명 https://doi.org/10.1016/j.compchemeng.2021.107281 |
| Reinartz, Kulahci, Ravn (2021), Computers & Chemical Engineering 149, 107281 + DTU Data | 28가지 고장·6 운전모드, 고장별 500시드, 100h/3min; setpoint 및 mode transition, 다중 고장 크기. AMS 모드별 기준 검증에 특히 유용. | CC0 공개 자료. 다운로드 전체 약 132.96 GB 표시; 필요한 subset부터 사용. 실측 제품 참값은 아님. https://doi.org/10.1016/j.compchemeng.2021.107281 ; https://doi.org/10.11583/DTU.13385936.v1 |
| Bathelt, Ricker, Jelali (2015), Revision of the Tennessee Eastman Process Model, IFAC-PapersOnLine 48(8), 309–314 | 공개된 모의 모델 계열로 고장/설정 개입을 제어한 신규 실험 설계, 재현성 문제와 수정 논의 | MATLAB/Simulink 등 환경 검토 필요; 이 채팅에서 실제 TE 시뮬레이터 실행하지 않음. https://doi.org/10.1016/j.ifacol.2015.08.199 |
| NIST/SEMATECH 기준 표준물 EWMA 예제 | 같은 표준물의 측정 이력으로 계측 편향·장기 변동 감시, R&R 설계 | 실제 생산 참값과 정비 개입 동시 공개 세트 아님. https://itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| ISO 냉각액 점도 예제 | 일별 50개 측정, 자기상관/잔차 차트 검토의 사례 | 원시 50개 전체를 기계판독 CSV로 확보 **not found**. 그림/검색 색인만 확인. https://www.iteh.us/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020 |

외부 데이터의 다운로드 링크와 메타데이터는 조사하였으나 큰 데이터셋을 내려받아 전체 무결성 검증이나 외부 벤치마크 실험을 하지는 않았다. 실공장 동일 제품의 독립 기준계측, 계측기 교정 및 정비 전후와 용량 손실을 동시에 포함하는 공개 ARL 비교 연구: **not found**. 따라서 순서는 합성 AR(1) 단위시험 → TE 외부 합성 복제 → 실제 공정에서 독립 기준계측을 갖춘 시험 → 경제성 판정이다.

## 7. TAKT/AMS 적용 설계와 판정 계약(제안)

### 7.1 AMS와 관리도 관계

AMS의 상태 분류 및 정보량 기반 샘플링 단계에서 모드별 샘플 간격, 패턴 시간창, 정상 ACF와 모델을 정의한다. 이후 감지 단계에 다음 후보를 넣고 PCA/원인 순위 단계와 독립시킨다. 잔차 백색화는 정상 모델 설명을 개선하는 수단이지 원인 판정을 보증하지 않는다. 근거: https://doi.org/10.1080/07350015.1988.10509640 ; https://doi.org/10.1080/00224065.1999.11979925 ; https://www.iso.org/standard/69641.html

| 적용 조건 | 후보 | 불합격 사유 |
|---|---|---|
| 정상 상태에서 독립에 가까운 혁신, 분포와 한계 검증 성공 | Shewhart, 잔차 EWMA/CUSUM | 보류 정상 오경보 목표 미충족 |
| 예측 가능한 공정 동역학 및 일정한 센서 간격 | AR/ARX 잔차 Shewhart+EWMA/CUSUM | 잔차 상관 지속, 파라미터 불안정, 누출 |
| 센서 잡음과 실제 공정 상태가 다름, Q/R 식별 자료 존재 | 상태공간 표준화 혁신+수준 감시 | Q/R 식별 실패, 기준 교정 누락 |
| 높은 양의 상관과 지속 작은 평균 변화 | EWMAST, 보정 raw CUSUM, 배치평균 경쟁 | 정해진 위험에서 느린 검출, 배치 지연 |
| 분산 변화·센서 노이즈 증가 | 혁신 제곱 또는 분산관리도 별도 보정 | 평균 감지만으로 불량을 대리하거나 상관 무시 |
| 기준 없는 신규 모드/레시피, 거의 단위근, 불규칙 시계열 | 모델 검증/데이터 부족 상태, 별도 정상 동적 모형, 물리 규격 안전 한계 | 정상 정적 관리한계를 무단 적용 |

원신호와 잔차를 같이 표시하고 원인의 제품/계측/환경/정비 구분은 독립 evidence로 넘긴다. 물리 규격이나 안전 제약은 통계 관리도의 비경보 여부만으로 해제하지 않는다.

### 7.2 구체적 검증 순서

**A. 데이터·기준 봉인.** 모델 구조 및 차수, $\hat\mu,\hat\phi,\hat\sigma$, 상태공간 $A,B,H,Q,R$, 초기화, 단위, sample cadence, 센서 선택, 모드 분류 모델, 평활/참조값, 한계, reset, episode 규칙, 참값 매칭 규칙을 version/hash로 묶는다. Phase I train, 별도 calibrate, Phase II final test를 run_id 또는 시드 단위 분리한다. 같은 원 스트림을 잘게 무작위 섞어 train/test 분리 금지. 상태 추정은 causal update만. 모수 재학습은 승인·독립 정상 확인·새 버전 및 재검증으로 분리.

**B. 정상 위험의 사전 지정.** 허용 FAR(정상 장비시간당 오경보), $F_0(H)$ 또는 $\mathrm{ARL}_0$ 최소치, 감시시간·커버리지, 다중 경보 합성 범위, 시뮬레이션 길이와 검열을 미리 지정한다. 예를 들어 H=370, 목표 위험 .632는 5절의 교육용 실험 계약이다. 실제 공장은 훨씬 긴 무경보 시간을 요구할 수 있으며 Runger & Willemain은 고빈도 감시에서 370관측 ARL이 부족할 수 있다고 지적했다. https://doi.org/10.1080/00224065.1995.11979608 . 370을 보편 현장 기준으로 채택하지 않는다.

**C. 보정 및 확증 시험.** 각 고정 모델/차트마다 동일한 정상 위험 조건에서 임계값을 조정할 수 있는 권한을 주되 최종 보류 데이터에 들어가기 전에 잠근다. 차트 OR, 여러 센서, 운영상태 전환/재시작, 결측, 계측 간격 및 연속 측정 규칙도 통째로 검증한다. 정상 시험은 최소한 point exceedance, episode/hour, $F_0(H)$, RMST, censored fraction, 초기화별 분포를 보고한다. 이상 시험은 paired seeds로 동일 고장을 넣어 지연, 적기 검출률, 미검출률, 선행 오경보율 및 물리 단위 지연을 보고한다. 후속 재정비 또는 새 검사 때문에 관측이 달라지면 평가 참값은 공통 독립 관측으로 비교한다.

**D. 스트레스 시험 설계(본 연구에서 정한 시험 격자, 공장 실측 범위 아님).** 
| 축 | 제안 격자 |
|---|---|
| 상관 | $\phi=-.5,0,.25,.5,.75,.9,.99$, AR(2), ARMA(1,1), 거의 단위근은 별도 모델 적합성 시험 |
| 수준 변화 | $d/\sigma_x=0,\pm.25,\pm.5,\pm1,\pm2,\pm3$; 원저 비교 시 $\sigma_e$도 병기 |
| 시간 변화 | 짧은 펄스·지속 계단·램프 드리프트, 변화 시점 무작위 및 운전 중간, 복귀 |
| 계측 오류 | 편향 점프, 누적 드리프트, 분산 증가, stuck sensor, 교정, 검사 누락·불규칙 간격 |
| Phase I | 50/200/1000 및 더 긴 표본, 독립 시드, 기준 오염·모델 차수 오류·파라미터 오차 |
| 시간 비용 | 실제 샘플 초·전달 지연, 유지보수 소요시간, 다중 경보·정비 대기, 무고장 정상 모드 전환 |

설계 근거: https://doi.org/10.1080/00224065.1995.11979608 ; https://doi.org/10.1080/00224065.2006.11918623 ; https://doi.org/10.1080/03610926.2020.1736303 ; https://doi.org/10.11583/DTU.13385936.v1 . 실제 수치 격자를 채택하기 전 공정 담당자 및 기준계측 결과로 조정한다.

**E. 합격 규칙.** 정상 위험 미보정 모델은 검출이 아무리 빨라도 탈락. 예를 들어 정상 목표 $F_*$와 허용 오차 $\varepsilon$를 지정하여 보류 실험의 95% 신뢰구간이 $[F_*-\varepsilon,F_*+\varepsilon]$ 안에 들어오는지 검사하거나, 오경보 상한만이 목표라면 단측 상한 $\le F_{\max}$을 요구한다. 하한이 지나치게 작아도 검출 성능이 부족하면 탈락한다. 독립 스트림 이항 비율의 Wilson 구간 또는 시드 단위 bootstrap을 이용할 수 있다. 시계열 점을 독립 복제로 간주하는 bootstrap은 피한다. 고장 검출 후보의 짝 차이 $D_i=\mathcal D_{i,A}-\mathcal D_{i,B}$는 공통 고장·공통 horizon 조건의 제한 지연과 검출률로 비교하고 쌍별 신뢰구간을 보고한다. 검열 처리 동일, 모델 채택 후에는 다시 같은 보류 세트로 최적화하지 않는다. 이 규칙은 통계 실험 설계 제안이며 ISO에서 지정한 수치가 아니다. 문헌의 ARL 비교 근거 https://doi.org/10.1080/00401706.1994.10485393 ; 모수 추정 효과 https://doi.org/10.1080/00224065.2006.11918623

### 7.3 고장 감지에서 실제 제품 개선·생산능력으로 이어지는 독립 판정

경보 A는 조사 요청일 뿐 수리가 아님. 제품 참값 또는 독립 측정, 계측기 표준물, 개입 타임스탬프로 아래 네 조건을 분리한다.

1. 무고장 정상 스트림 경보 없음(오경보 비용 측정).
2. 제품/공정 고장 감지: 기준 계측도 악화, 고장 존재, detection delay.
3. 계측 고장 감지: 제품 기준은 정상인데 계측기의 check standard 또는 교차계측 결과 악화.
4. 정비 조치 후 결과: 참 고장이 독립적으로 해소되었는가, 실제 불량률·가동시간·좋은 생산량이 개선되었는가.

개입 실험 설계(제안): 같은 시드·같은 외생 고장 발생으로 정책 A/B를 분기하고 A=기존 검사/정비, B=새 관리도 기반 검사/정비. 검사 변경 때문에 정비 시점이 바뀌어 두 경로가 갈라지는 것은 효과 자체이며, 동일하게 유지해야 할 것은 외생 난수 및 사건 생성 방식이지 이후 관측 이력 강제 동일화가 아니다. 계측기 교정만 한 팔, 물리 설비 수리만 한 팔, no-op/현행 팔을 독립 비교한다. 실제 계측계 측정 표준에 대한 근거 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; 공개 고장 및 설정 개입 데이터 설계 근거 https://doi.org/10.1016/j.compchemeng.2021.107281

생산 비용 장부는 프로젝트에서 사전에 합의할 식으로 정의한다. 예:

$$
J_\pi=C_{\rm inspect}+C_{\rm repair}+C_{\rm scrap}
 +C_{\rm rework}+C_{\rm lost}+C_{\rm false\ response}.
$$

$$
C_{\rm lost}=\int_{0}^{H_{\rm time}}c_{\rm capacity}(t)
             I_{\rm maintenance\ lost\ capacity}(t)\,dt
$$

$c_{\rm capacity}$: 통화/시간, 지시함수는 정비 때문에 실제 생산능력이 손실된 구간에서 1(부분 손실은 0–1), $H_{\rm time}$: 평가 시간. 검사/수리/재작업 비용은 실제 자원 소비, scrap 비용은 독립 판정 불량 수를 근거로 한다. 이미 good_output 손실을 금액으로 반영했다면 동일 생산 손실을 이중 계산하지 않는다. 실제 용량 기회비용은 공장의 병목 여부·주문·재고에 따라 달라질 수 있으므로 시뮬레이터 장부를 명시한다. 모든 항은 같은 통화 단위. 외부에 보편적으로 적용 가능한 반도체 정비비·기회비용 계수: **not found**; 회사·설비 독립 실측 필요.

품질 불량률 $n_{\rm bad,ref}/n_{\rm evaluated,ref}$, 참 고장 해소율 $n_{\rm cleared,ref}/n_{\rm actionable\ faults}$, 정비시간 비율 $t_{\rm maint}/t_{\rm scheduled}$, good throughput $n_{\rm good,ref}/H_{\rm time}$을 별도 보고한다(제안 지표 정의, 검사 계획이 바뀔 때 분모와 독립 평가 범위 고정). 기준 측정이 전수 불가능하면 고정 확률표집 또는 동일 독립 검사 계획으로 비교하고 포함확률을 명시한다. 고장 해소 확인과 경제성 합격은 별도 열이다. NIST 기준표준물/계측오차 평가 근거 https://itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

### 7.4 실패와 운영 중 재학습

다음 상황에는 관리도의 정상 교정을 새로 검증하지 않고 성능 개선을 선언하지 않는다.

- 새 레시피·제품·장비·센서·측정 간격, 모델 부적합 또는 정상 기준 파라미터 변동.
- 정상 점검에서는 경보가 빈번하나 실제 독립 참값은 정상이거나, 반대로 독립 참값은 악화되나 잔차 관리도가 감지하지 않음.
- 모델 업데이트가 고장이나 계측 편향을 정상으로 흡수. 독립 기준 확인 없이 자동 재학습하여 경보를 지우지 않음.
- 장비/다중 센서 통합의 정상 오경보 예산 초과, 결측으로 감시시간 감소, 또는 보류 시드에서 지연 개선이 재현되지 않음.

새 기준 버전의 학습 데이터·승인 근거·변경 전후 조건부 성능·독립 품질 결과와 이전 버전으로 복원하는 정보를 보관한다. ISO 잔차 모델 유효성 점검 및 NIST 기준 이력 근거: https://www.iteh.us/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020 ; https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm

## 8. 근거의 공백 및 연구의 한계

- NIST 지정 seed 1999 연구의 초록은 직접 열었으나 그 연구의 원문 ARL 수치표, 권·호·페이지 및 DOI **not found**. 이를 1998/2000 연구의 수치로 대체하지 않았다.
- 지정 iTeh 웹페이지의 검색 색인 및 ISO 공식 페이지·preview PDF는 확인했으나 유료 ISO 전문, Annex B 수치표 전체 및 PDF 페이지 이미지 확인 **not found**(페이지 스크린샷 접근 실패). 원문의 수치표를 접근한 Runger & Willemain도 이미지 대신 추출 텍스트를 확인했다.
- Lu & Reynolds, Zhang 1998/2000, Shariati 추정 오차 관련 상세 ARL 표 및 실제 공장별 파라미터 추정 오차 구간 **not found**. 출판사 초록 또는 공개 색인 본문/후속 저자 발표가 지원하는 범위에서만 인용. 직접 계산한 수치와 별도 재현 결과를 제공하였으며 외부 발표치라고 주장하지 않는다.
- 실제 공장 검출기 비교, 게이지 기준 참값과 정비 비용/개입을 갖춘 paired dataset **not found**. TE와 자체 데이터는 합성 검증 단계에 적합하나 실제 설비 성능을 대체하지 않는다.
- 실제 프로젝트 센서 데이터, 샘플 간격, 모델 계수, fault prevalence 및 정비 비용을 전달받아 적합시키지 않았다. AR(1) 정규성과 순간 지속 이동은 자체 실험 가정. 실험 4000 시드, 2500 한계, 370시점 위험과 OLS 표본 수는 조사자가 정한 비교 설정이며 공장 도입 기준이 아니다. 실험 반복으로 조건부 기준별 충분한 복제, 긴 ARL 직접 보정, 운전 중간 변화 및 실제 생산용량 효과 측정은 후속 과제로 남는다.
- 직접 commit 요청에 따라 이 Markdown 원문 하나에 결과와 재현 코드를 함께 담는다. 프로젝트 코드, 설정, 다른 연구 결과 파일은 변경하지 않는다.

## 9. 권고–근거 URL 매핑 (최종)

| ID | 프로젝트 권고 | 근거 수준 및 판정 항목 | 지원 출처 URL |
|---|---|---|---|
| R01 | 시뮬레이션 틱과 센서 간격·가용 시각 분리, 정상 상태별 ACF 측정 | 확립된 상관 영향+설계 권고; 시간단위와 누출 시험 | https://www.itl.nist.gov/div898/handbook/eda/section3/eda331.htm ; https://www.iso.org/standard/69641.html ; https://doi.org/10.1080/00224065.1995.11979608 |
| R02 | I–MR과 참 주변 σ의 Individuals를 구분; 명목 3σ 무검증 적용 금지 | 수식 유도+정상 교정 시험; 2.1/5.2절 | https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm ; https://doi.org/10.1080/00401706.1994.10485393 |
| R03 | Phase I 정상 기준, 모델/한계/초기화/리셋을 버전으로 봉인; Phase II 검증 분리 | 실무+추정 오차 연구; 미래 정보 차단 | https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm ; https://doi.org/10.1080/00224065.2006.11918623 ; https://www.statsmodels.org/stable/statespace.html |
| R04 | AR/ARX 또는 상태공간 혁신 감시, 잔차 ACF·분포·분산 검증 | 확립된 조건부 모형; 보류 정상 검정 | https://doi.org/10.1080/07350015.1988.10509640 ; https://www.statsmodels.org/stable/statespace.html ; https://github.com/statsmodels/statsmodels/blob/main/statsmodels/tsa/statespace/kalman_filter.py |
| R05 | 잔차 Shewhart/EWMA/CUSUM 후보 | 표준적 재귀식; k/h/λ는 보정 대상으로 취급 | https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm ; https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/cusum.htm ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/cusumarl.htm |
| R06 | 원수준 EWMAST/보정 raw CUSUM 또는 배치 평균을 경쟁시키고 합성 경보 전체 보정 | 원저의 조건부 비교; 높은 상관의 잔차 이동 약화 | https://doi.org/10.1080/00401706.1998.10485479 ; https://doi.org/10.1080/00224065.1995.11979608 ; https://doi.org/10.1080/00224065.1999.11979925 ; https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data |
| R07 | 정상 위험/ARL 및 검열·지연 평가, 동일 오경보 조건을 충족하지 못한 명목 한계 탈락 | run-length 이론+본 보고서 보류 실험; 실제 시간 지표 | https://digitalcommons.kennesaw.edu/facpubs/1175/ ; https://doi.org/10.1080/00401706.1994.10485393 ; https://journals.sagepub.com/doi/10.1111/j.1937-5956.1994.tb00121.x |
| R08 | 작은 Phase I·추정 오차·오염·모델 부적합 시험 | 문헌 및 자체 5.4절 민감도; 조건부 성능 추가 검증 | https://doi.org/10.1080/00224065.2006.11918623 ; https://doi.org/10.1080/03610926.2020.1736303 |
| R09 | 분산/측정 잡음 변화 별도 감시 | 정상 과정의 분산 관리도 문헌; 변화별 라벨 | https://doi.org/10.1002/qre.1672 ; https://www.nist.gov/programs-projects/statistical-process-monitoring-autocorrelated-data ; https://www.iso.org/standard/69641.html |
| R10 | 자체 발생기 → TE 공개 데이터 → 실제 공장 독립검증 | 재현 가능 합성 자료; 실제 공장 성능 보증은 not found | https://doi.org/10.7910/DVN/6C3JR1 ; https://doi.org/10.11583/DTU.13385936.v1 ; https://doi.org/10.1016/j.compchemeng.2021.107281 ; https://doi.org/10.1016/j.ifacol.2015.08.199 ; https://cran.r-project.org/doc/manuals/r-devel/packages/stats/refman/stats.html |
| R11 | 기준 표준물, 게이지 R&R, 독립 제품 품질/계측 고장 라벨 | 계측 시스템 분석의 실무; 단일 센서의 비식별성 방지 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc222.htm |
| R12 | 검사/정비 개입의 paired 평가, 물리 해소·경제성 별도 판정, 생산용량 손실 포함 | 프로젝트 설계 권고; TE 개입 및 독립 기준계측 근거는 존재, 실제 장부 계수는 not found | https://doi.org/10.1016/j.compchemeng.2021.107281 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| R13 | 운전 중 정상 모델 유효성 감시 및 독립 확인된 새 기준만 승인 | 표준 정상 과정 범위와 잔차 방식; 재학습은 별도 승인 | https://www.iso.org/standard/69641.html ; https://www.iteh.us/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020 ; https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm |
