---
id: X051-webgpt-critic
question_id: X051
domain: quality-metrology-maintenance
source: webgpt-critic
title: 자기상관이 있는 공정의 관리도
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #28 — 센서가 연속적으로 비슷한 값을 내는 공정에서 허위 경보가 늘어나는 원인을 분리하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X051 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X051 반대 증거 연구보고서 — 자기상관 관리도의 실패 조건과 반증 가능한 도입 계약

조사일: 2026-11-28. 대상: TAKT 생산 시뮬레이터, AMS 감지 및 검사·정비 결정. 이 문서는 기존 일반 조사와 다른 시각의 후속 보고서다. Deep Research를 사용하지 않았다. 기존 보고서의 AR(1) 관리도 비교, 표준 재귀식, 문헌표, 자체 실험 및 참고문헌을 GitHub에서 확인하였다(원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X051/webgpt.md ; 읽은 blob SHA 109287185f44189e7142ddbd8587b35eff31173f). 기본 개론과 기존 실험을 반복하지 않고 기존 조사의 취약한 가정을 반증하는 원저, 정량 비교 및 별도 합성 시험을 중심으로 구성한다. 필수 정의는 재현과 판정을 위한 최소한으로 다시 명시한다.

## 0. 결론 — 반대 증거가 변경하는 도입 원칙

**자기상관을 제거했다는 사실은 고장 검출 능력, 정상 교정, 원인 식별, 경제성 중 어느 것도 보증하지 않는다.** 정상 이력의 평균 ARL을 충족해도 개별 고정 기준 모델이 실패할 수 있고, 올바른 모델이라도 고장 서명이 예측에 흡수되어 검출 기회가 사라진다. 따라서 기존 조사에서 제시한 잔차 관리도와 보정 원신호 관리도를 모두 유지하되, 다음 반증 조건을 통과하기 전에는 자동 정비 권한을 부여하지 않는다.

- **[확립·조건부]** 시간 모형 오차로 ARL이 과도하게 작아지거나 커진다. ARIMA 계수 오차와 고장 형상 오차 모두를 다룬 Apley & Shi (1999)의 원저에 직접적인 반례가 있다. https://doi.org/10.1080/07408179908969913
- **[확립·조건부]** Phase I을 여러 번 추정하고 평균낸 정상 성능이 한 번 학습하여 배치한 개별 기준의 성능을 보증하지 않는다. Gandy & Kvaløy (2013), Scandinavian Journal of Statistics 40(4), 647–668. https://doi.org/10.1002/sjos.12006 ; 공개 저자 원고 https://arxiv.org/abs/1111.4180
- **[경쟁 가설]** 높은 자기상관에서도 한 점 경보가 유리한 고장, 누적 통계량이 유리한 고장, 고장 응답 형상을 이용하는 검정이 유리한 고장이 다르다. 복잡한 GLRT도 단순 CUSUM을 항상 이기지 않는다. https://doi.org/10.1080/07408179908969913 ; https://doi.org/10.1080/00224065.2008.11917747
- **[실무·주의]** 잘못 교정한 계측기는 통계적으로 안정되어 있어도 참값을 정확히 측정하지 못한다. 기준 표준물 자체의 훼손도 경보 원인이다. https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; https://itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm
- **[프로젝트 제안]** 감지기의 합격은 독립적으로 관측 가능한 고장, 정상 위험 교정, 제한시간 내 검출, 참제품 결과 및 정비 용량 비용을 분리하여 판정한다. 실제 TAKT 센서 로그, 추정 계수, 고장별 허용 지연, 독립 기준계측, 정비 기회비용은 본 조사에 제공되지 않았으므로 수치 임계값은 정책 확정안이 아니다. 실제 공장 전향적 재현·독립 참값·정비 경제성을 함께 검증한 공개 데이터는 **not found**.

근거 구분: 아래 [원저]는 연구자가 보고한 조건부 수치·결과, [유도]는 가정으로부터의 수학적 귀결, [자체 시험]은 현재 채팅에서 실행한 합성 반례, [제안]은 프로젝트 구현 및 판정 규칙이다. 논문의 시뮬레이션 결과를 현장 실측이라 부르지 않는다. 반례의 존재는 전체 방법의 무효화를 뜻하지 않는다.

## 1. 정상 기준, 샘플링, 관측 가능성에서 발생하는 실패

### 1.1 자기상관을 정상으로 선언하는 순간 이미 가설을 선택한 것이다

Gilbert, Kirby & Hild (1997), *Charting Autocorrelated Data: Guidelines for Practitioners*, Quality Engineering 9(3), 367–382는 상관된 변동을 공통원인으로 취급할지 특별원인으로 취급할지를 먼저 결정하는 실무 문제를 제기한다. https://asq.org/quality-resources/articles/charting-autocorrelated-data-guidelines-for-practitioners?id=5ad4d54e6a064805a890eaf85377911a

가령 장비의 정상 열완화에 따른 상관과 오염 누적에 따른 상관은 같은 ACF 모양을 가질 수 있다. 전자를 모델링하여 제거하는 것은 타당할 수 있으나, 후자까지 정상 모델에 넣으면 오히려 제거해야 할 이상을 지운다. [제안] 이를 판정하기 위해 운전상태·레시피·장비·제품군·툴링·교정 버전·제어 입력을 구분하고, 독립 제품 판정과 보전 로그가 정상이라고 확인한 기간만 Phase I 후보로 둔다. 정상 표본이라고 이름 붙였다는 이유만으로 정상이라고 간주하지 않는다.

| 의심되는 패턴 | 대립 가설 | 반증 자료 및 처리 |
|---|---|---|
| 완만하게 증가하는 온도·압력 | 정상 기동 / 열저항 증가 | 제어 명령, 운전 모드, 독립 열계측; 고장 기간을 정상으로 학습 금지 |
| 주기적 양·음 변동 | 서로 다른 치공구 교번 / 치공구 하나의 불량 | tool_id별 기준, 같은 부품 교차 측정 |
| 장시간의 평균 이동 | 제품 물리 변화 / 계측 교정 편향 | check standard, 독립 기준 제품 측정 |
| 잔차가 조용함 | 정말 정상 / 제어기가 고장을 보상 | 조작량·에너지·포화 여부 및 독립 제품 검사 |
| 정비 후 경보 감소 | 실제 수리 성공 / 센서 재교정·검사 중단 | 물리 고장 라벨, 고정 독립 검사, 생산 가능 시간 |

이 표는 프로젝트 반증 설계이다. 계측기 상태에 관한 권위 자료: https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; 툴링 교번과 실제 차량 조립 사례: Apley & Shi (1999) §2.2, https://doi.org/10.1080/07408179908969913 ; 저자 원문 https://citeseerx.ist.psu.edu/document?doi=213360cfb8d386993b23fdf8604c0fb9f8de79df&repid=rep1&type=pdf

### 1.2 느리게 측정하면 독립에 가까워져도 감지하지 못할 수 있다

[유도] 정상 AR(1) 관측 $x_t$의 간격을 $\Delta_s$초, 1시차 상관을 $\phi$로 두면 $m$개마다 관측할 때 새 1시차 상관은 $\phi^m$이다. 물리적으로 동일한 과정의 샘플 빈도를 바꿀 뿐 고장이 작아지지는 않는다. 다음은 독립성 개선과 고장 포착의 정면 충돌을 나타내는 간단한 반례다. 길이 $w$초의 단일 펄스, 위상은 샘플링 간격 내 균등, 순간 샘플링이며 펄스 밖에 잔류 신호가 없다고 가정하면

$$P(\text{적어도 한 번 펄스 관측})=\min(1,w/(m\Delta_s)).$$

이는 검출 확률의 상한이다(경보가 정상 오경보만으로 우연히 발생한 경우는 펄스 검출로 세지 않음). 예를 들어 기본 간격 1 s, $\phi=.9$, $w=2$ s라는 **가상 값**:

| m | 새 샘플 간격(s) | 새 lag-1 상관 | 이상 구간 자체가 관측될 확률 |
|---:|---:|---:|---:|
| 1 | 1 | .900 | 100% |
| 2 | 2 | .810 | 100% |
| 5 | 5 | .590 | 40% |
| 10 | 10 | .349 | 20% |
| 20 | 20 | .122 | 10% |

값은 위 가정에서 계산되었다. 적분 센서, 비동기 센서, 임계치 트리거와 잔류 응답이 존재하면 위 포착 상한을 그대로 쓰지 않는다. 독립성만 개선하는 thinning은 단시간 사건에 역효과가 날 수 있으므로 AMS의 정보량 단계에서 경보용 주기, 분석용 패턴 윈도, 원시 취득률을 각각 관리해야 한다. 샘플링·정상 과정에 관한 기준: ISO 7870-9:2020, https://www.iso.org/standard/69641.html ; https://standards.theiteh.com/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020 ; Apley & Shi (1999), §1–2 https://doi.org/10.1080/07408179908969913

또한 ARL이 같은 경우에도 실제 시간은 다르다. 일정 간격에서 첫 경보 샘플 기준의 평균 시간은 $\mathrm{ATS}=\Delta_s E[T]$ (s; 최초 샘플의 시점 원점 정의에 따라 오프셋 조정)이다. 비정기 간격에서는 실제 가용시간 차이를 직접 합산한다. 센서 취득 빈도가 높은 방법만 샘플 단위 ARL로 비교하면 시간당 오경보 예산이 달라진다. 본 판정은 실제 예정 장비시간, 정상 감시 가능 시간, 제품당 검사 수를 별도 분모로 둔다.

### 1.3 검사 정책이 바뀌면 데이터 생성 과정부터 바뀐다

[유도] $Q_i$를 제품 i의 참특성, $I_i\in\{0,1\}$를 생산검사 포함 여부, $D_i=\mathbf1\{Q_i\notin[LSL,USL]\}$를 참불량 라벨이라 하자. 검사 불량률 $\sum I_iD_i/\sum I_i$는 전체 불량률 $\sum D_i/N$과 일반적으로 같지 않다. 특히 $P(I_i=1\mid D_i)$가 다르면 비교 기준이 달라진다.

예: 가상의 동일한 제품집단 1000개, 불량 100개. A는 100개 검사 중 불량 10개를 포함, B는 의심제품을 100개 검사하여 불량 40개를 포함하면 검사 불량률은 10%와 40%이나 전체 참불량률은 둘 다 10%다. 이는 실제 공장 통계가 아닌 대수적 반례다. 검사량을 줄여 경보 수가 줄었다고 품질 개선으로 판정하면 안 된다. 알려진 양의 포함확률 $\pi_i$와 전체 대상 수 $N$을 갖는 무작위 독립 감사라면 설계 기반 추정량 $\widehat p=N^{-1}\sum_{i:I_i=1}D_i/\pi_i$를 사용할 수 있다(각 항의 기댓값으로 불편성 확인; 분산은 표집설계에 의존). $\pi_i=0$인 영역을 데이터로 평가했다고 할 수 없다. 외부 근거의 범위는 측정 과정의 비교 가능성과 기준표준물 사용까지이며 이 샘플링 계약은 프로젝트 제안이다. https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc222.htm

[제안] 경보 계산에는 이벤트 발생시각보다 **가용시각**이 중요하다. 예측 $\hat y_{t|t^-}$에 접근 가능한 정보집합 $\mathcal F_{t^-}$는 해당 관측의 도착 전 이미 수신된 센서, 명령, 레시피 정보만 포함한다. 관측이 도착한 뒤 $r_t=y_t-\hat y_{t|t^-}$ 계산. 사후 정비 결과, 미래 제품 검사, 양방향 smoothing, 사후 고장 라벨, 미래 관측으로 선택한 모드 등은 평가기 전용이다. 데이터 분리 단위는 샘플이 아니라 원 run/seed 및 연속 시간 블록이다. 불규칙 누락·검사 중지·정비 중 중복 유지값은 새 독립 관측으로 세지 않는다. 상태공간에서 prediction/filtering/smoothing의 분리 근거: https://www.statsmodels.org/stable/statespace.html

## 2. 올바른 잔차 모형이어도 실패하는 수학적 조건

### 2.1 필요한 정의와 동역학적 반례

[유도] 물리 단위의 신호 $x_t$가 정상 Gaussian AR(1)이라고 놓는다.

$$x_t-\mu=\phi(x_{t-1}-\mu)+\epsilon_t,\quad |\phi|<1,\quad \epsilon_t\overset{iid}{\sim}N(0,\sigma_e^2),\quad \sigma_x^2=\sigma_e^2/(1-\phi^2).$$

$\sigma_x$는 원관측 주변 표준편차, $\sigma_e$는 혁신 표준편차(같은 물리 단위), $\phi$는 무차원, $t$는 샘플 번호. $\rho(k)=\phi^k$이고 lag k의 실제 시차는 $k\Delta_s$초이다. 고정 정상 추정값으로 $r_t=y_t-\hat\mu-\hat\phi(y_{t-1}-\hat\mu)$, $u_t=r_t/\hat\sigma_e$를 정의한다.

원신호에 부가되는 고장 $b_t$가 있을 때 $y_t=x_t+b_t$로 놓으면 정확한 AR 모델 아래

$$r_t=\epsilon_t+b_t-\phi b_{t-1}.$$

이제 정상으로부터의 지속 변위를 다음 두 가지 개입으로 구분한다.

- 관측/제품에 순간적으로 직접 더해진 변위: $b_{\tau+j}=d$ ($j\ge0$), $b_{\tau-1}=0$이면 최초 잔차 기대변화는 $d$, 이후 $(1-\phi)d$.
- 내부 동역학을 구동하는 입력 변화: $b_t=\phi b_{t-1}+(1-\phi)d\mathbf1(t\ge\tau)$이면 $b_{\tau+j}=d(1-\phi^{j+1})$, 잔차 기대변화는 처음부터 항상 $(1-\phi)d$.

둘 다 최종 물리 변위 d(물리 단위)에 수렴하나 첫 잔차가 다르다. $\sigma_x=1$로 정규화한 경우 직접 계단의 최초 표준화 잔차 기대값은 $d/\sqrt{1-\phi^2}$, 지속 잔차와 동적 입력 잔차 기대값은 $d\sqrt{(1-\phi)/(1+\phi)}$. $\phi=.9$, $d/\sigma_x=2$이면 전자는 약 4.588, 후자는 약 .459이다. **높은 양의 상관에서 잔차 Shewhart가 큰 이동을 잘 검출한다는 결론이 고장 입력 방식에 따라 뒤집힌다.** 이는 원저의 forecast recovery 개념을 다른 고장 발생 방정식에 적용한 자체 유도이다. 근거: Apley & Shi (1999), §2–4, https://doi.org/10.1080/07408179908969913 ; 기존 일반 보고서의 AR(1) step 결과 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X051/webgpt.md

### 2.2 추정이 틀리면 잔차는 다시 상관된다

[유도] 평균을 정확히 알고 중심화한 정상 AR(1)에서 동결 모델의 계수만 $\hat\phi$로 틀렸다고 하자. $a=\phi-\hat\phi$. 그러면

$$r_t=\epsilon_t+a x_{t-1},\quad \gamma_r(0)=\sigma_e^2+a^2\sigma_x^2,$$

$$\gamma_r(k)=a\phi^{k-1}\sigma_e^2+a^2\phi^k\sigma_x^2,\quad k\ge1.$$

잔차 분산을 참값으로 다시 표준화해도 $\rho_r(k)=\gamma_r(k)/\gamma_r(0)$가 0이 아닌 한 누적 관리도의 정상 독립성은 복구되지 않는다. $\sigma_x=1$, $\phi=.9$에서 $\hat\phi=.8$일 때 $\gamma_r(0)=.20$, $\gamma_r(1)=.028$, $\rho_r(1)=.14$. $\hat\phi=.97$이면 $\gamma_r(0)=.1949$, $\gamma_r(1)=-.00889$, $\rho_r(1)\approx-.0456$. 계수 과소 추정과 과대 추정은 서로 다른 방향의 잔차 의존성을 유발한다. 모든 값은 모형에서 계산한 것이며 산업 관측치가 아니다. 원저 비교와 정합: Apley & Shi (1999), Tables 2–3; Apley & Lee (2003), Technometrics 45(3), 187–198, https://doi.org/10.1198/004017003000000014 ; Apley & Lee (2008), Journal of Quality Technology 40(4), 428–447, https://doi.org/10.1080/00224065.2008.11917747

[유도] 더 일반적으로 잔차 ACF가 0이어도 독립을 보증하지 않는다. 예를 들어 $z_t$가 iid 표준정규이고 $u_t=z_tz_{t-1}$이면 $E[u_t]=0$, $E[u_t^2]=1$, $E[u_tu_{t-1}]=0$이고 모든 비영 시차 공분산은 0이다. 그러나 $E[u_t^2u_{t-1}^2]=E[z_t^2]E[z_{t-1}^4]E[z_{t-2}^2]=3$, 따라서 제곱 잔차 공분산은 2이다. 즉 정상 iid 정규를 가정하는 CUSUM/EWMA의 한계 교정은 잔차 ACF 검사만으로 입증되지 않는다. 이 예는 본 보고서의 수학적 반례이며 실제 신호에서 해당 분포가 관측되었다는 주장 아님. ISO가 정상 과정/잔차 접근을 다루는 범위: https://www.iso.org/standard/69641.html ; NIST 측정 관리의 단일 분포·무상관 전제: https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm

### 2.3 고정 상태공간 모델도 제품과 센서 오차를 자동 식별하지 못한다

상태공간 후보의 최소 정의:

$$s_t=A s_{t-1}+B a_t+w_t,\quad y_t=Hs_t+D a_t+v_t,$$
$$\hat s^-_t=A\hat s^+_{t-1}+Ba_t,\quad P^-_t=AP^+_{t-1}A^\top+Q,$$
$$\nu_t=y_t-H\hat s^-_t-Da_t,\quad S_t=HP^-_tH^\top+R,\quad u_t=S_t^{-1/2}\nu_t,$$
$$K_t=P^-_tH^\top S_t^{-1},\quad\hat s^+_t=\hat s^-_t+K_t\nu_t,\quad P^+_t=P^-_t-K_tS_tK_t^\top.$$

$s$ 상태, $a$ 당시 알려진 제어입력, $w,v$ 각각 과정 및 계측 오차; $Q,R$ 대응 공분산, $P$ 상태추정 오차 공분산, $\nu$ 관측 단위 혁신, $S$ 혁신 공분산, $K$ Kalman 이득, $u$ 무차원. 행렬 성분에는 물리 단위 변환이 포함된다. 올바른 선형 Gaussian 모델과 초기조건 아래 표준화 혁신의 분포를 이용한다. 구현 참고: https://www.statsmodels.org/stable/statespace.html

[유도] 제품과 계측 편향이 모두 random walk라고 가정하면 $s_t=(q_t,b_t)^\top$, $A=I_2$, $H=(1,1)$인 경우 관측 가능성 행렬 $\mathcal O=(H^\top,(HA)^\top)^\top$의 rank는 1이다. 즉 단일 $y=q+b+v$로 두 상태를 분리할 수 없다. 독립 기준 제품 관측 $H_{\rm ref}=(1,0)$ 또는 독립 표준물 편향 관측이 있을 때 이 예의 행렬 rank는 2가 된다. 실제로는 기준 오차·교정 추적성·시점 차이를 따로 확인해야 한다. $Q/R$을 적합시켜 혁신이 작아져도 비식별 구조가 저절로 해결되지 않는다.

NIST는 측정 절차나 교정 자체가 잘못된 경우 안정성 감시로 측정 간 비교 가능성을 확보할 수는 있어도 정확도를 보장하지 못한다고 설명한다. 표준물 자체 변화, 기준 손상, 환경 변화도 고려해야 한다. https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; https://itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm

[제안] AMS의 운전 중 상태 갱신은 허용하되, 계수와 한계 변경은 금지한다. 특히 Kalman filter가 고장 상태를 정상 상태로 계속 추종할 수 있는지를 별도 시험한다. 고장 라벨을 상태 추정에 제공하지 않는다. 제품 수준 감시, 계측 기준 감시, 동역학 혁신 감시를 독립 채널로 남긴다.

## 3. EWMA·CUSUM의 숨은 가정 및 다른 후보의 실패

### 3.1 최소 수식과 잘못된 명목 한계

표준화 입력 $u_t$에 대해 Shewhart 통계량 $|u_t|$, EWMA와 양측 tabular CUSUM은

$$Z_t=(1-\lambda)Z_{t-1}+\lambda u_t,\quad 0<\lambda\le1,\quad Z_0=0,$$
$$C_t^+=\max(0,C_{t-1}^++u_t-k),\quad C_t^-=\max(0,C_{t-1}^--u_t-k),\quad C_0^\pm=0.$$

경보는 각각 $|u_t|>L$, $|Z_t|>h_E(t)$, $\max(C_t^+,C_t^-)>h_C$. $L,k,h_E,h_C$ 및 통계량은 무차원이다. iid 단위분산일 때 $\operatorname{Var}(Z_t)=\lambda[1-(1-\lambda)^{2t}]/(2-\lambda)$이다. 일반 정상 공분산 $\gamma_u(k)$에서는

$$\operatorname{Var}(Z_t)=\lambda^2\sum_{i,j=0}^{t-1}(1-\lambda)^{i+j}\gamma_u(i-j).$$

평균 변위를 찾는 CUSUM에서 정규 iid 지속 이동량 $\delta$ 기준 $k=\delta/2$는 하나의 시작 설정이지 변위가 진동하거나 반전되는 동적 잔차에도 최적이라는 뜻이 아니다. 참고: NIST https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm ; https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/cusum.htm ; Apley & Shi https://doi.org/10.1080/07408179908969913

반대 방향의 실패도 있다. 정상 Gaussian 주변분포에 참 $\sigma_x$로 설정한 원신호 단일점 3σ 한계는 상관이 있어도 한 점 초과 확률 $2[1-\Phi(3)]$을 유지한다. 반면 I–MR은 양의 상관 시 차분 기반 $\hat\sigma$가 과소, 음의 상관 시 과대 추정될 수 있다. 최초 경보 분포는 상관에 의해 달라지므로 어느 경우에도 한 점 초과 확률만으로 ARL을 보증하지 않는다. 기존 보고서 §2.1에서 이를 상세히 유도했다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X051/webgpt.md ; NIST Individuals 정의 https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm

### 3.2 동적 고장 서명을 활용하는 GLRT도 만능이 아니다

Apley & Shi (1999), IIE Transactions 31(12), 1123–1134. ARIMA 모델의 역필터가 고장 형상을 변환한다는 관점이다. 고장 발생시점 $s$와 형상 $f$를 후보로 두고, 표준화 잔차가 독립 정규이며 $E[u_i]=d g_{i-s}$라 할 때 진폭 $d$를 프로파일링한 양측 GLR의 한 형태는 다음과 같다(본 보고서의 단순화 유도).

$$\hat d(s,t)=\frac{\sum_{i=s}^{t}g_{i-s}u_i}{\sum_{i=s}^{t}g_{i-s}^2},\qquad
G_t=\max_{\max(1,t-M+1)\le s\le t}\frac{|\sum_{i=s}^{t}g_{i-s}u_i|}{\sqrt{\sum_{i=s}^{t}g_{i-s}^2}}.$$

여기서 $u$ 무차원, $d$ 표준화 진폭(무차원), $g$ 단위진폭의 표준화 잔차 서명, $M$ 탐색창(샘플), $G_t$ 무차원. AR(1)의 직접 수준 계단에 대해서 $g_0=1$, $g_j=1-\phi$ ($j>0$)로 쓰면 $d$는 혁신 σ로 나눈 원수준 이동량이다. 임계값은 $s$ 및 형상 후보 전체의 최대통계량을 대상으로 보정한다. 잔차 형상의 진동은 단순 누적 통계량을 상쇄시킬 수 있으므로 유력한 경쟁 후보지만, 잘못된 서명에는 취약하다.

원저: https://doi.org/10.1080/07408179908969913 ; 공개 PDF https://citeseerx.ist.psu.edu/document?doi=213360cfb8d386993b23fdf8604c0fb9f8de79df&repid=rep1&type=pdf

### 3.3 오경보를 평균으로 요약할 때의 함정

첫 경보 샘플 $T=\inf\{t\ge1:g_t>h_t\}$, 정상에서 $\mathrm{ARL}_0=E_0[T]=\sum_{m=0}^{\infty}P_0(T>m)$. 이상이 첫 관측부터 존재하면 $\mathrm{ARL}_1=E_1[T]$이며, 운전 중 발생한 경우 $E[T-\tau+1\mid T\ge\tau]$와 구분한다. iid 단일점의 경보 확률 $\alpha$이면 $T$는 기하분포이고 $1/\alpha$가 ARL이지만, 상관된 원관측 또는 기억을 가진 차트는 이 공식의 독립 조건을 위반한다. Markov 상태 $z$와 비경보 영역 $\mathcal D$에 대해

$$m(z)=1+\int_{\mathcal D}m(z')P(dz'|z),\quad m(z)=0\ (z\notin\mathcal D).$$

이는 상태의 1단계 전이로부터의 유도이며 이산화하면 $m=(I-P)^{-1}\mathbf1$ (유한 기대시간일 때). 원신호 AR 상태, 잔차 예측상태, 차트 내부 통계량을 필요한 만큼 포함해야 한다. 관련 원저의 방법: Apley & Shi §4.1, https://doi.org/10.1080/07408179908969913

유한 평가창 H에 대해서 $\widehat F_0(H)=N_0^{-1}\sum_i \mathbf1(T_i\le H)$, $\widehat R_0(H)=N_0^{-1}\sum_i\min(T_i,H)$. $N_0$는 독립 정상 스트림 수, H와 $R_0$는 샘플 수. 미경보 스트림을 삭제하면 수명이 길어지는 검열 조건을 숨긴다. ARL이 같아도 짧은 시간의 사고 대응 위험이 다를 수 있으므로 둘 다 기록한다.

더 중요한 것은 Phase I 정상 자료 $D$를 뽑아 모델 $\hat\theta(D)$와 한계 $h(D)$를 결정한 뒤 실제로 고정 배치한다는 사실이다.

$$\mathrm{CARL}_0(D)=E_0[T\mid D],\qquad \mathrm{UARL}_0=E_D[\mathrm{CARL}_0(D)].$$

Gandy & Kvaløy (2013), *Guaranteed Conditional Performance of Control Charts via Bootstrap Methods*, Scandinavian Journal of Statistics 40(4), 647–668, 공개 원고 §1의 Figure 1은 iid 정규 평균 추정 CUSUM에서도 평균 성능을 맞춘 설계와 개별 기준의 조건부 성능 보증이 다름을 보여준다. 논문의 예는 평균 이동 1, 참 평균이 알려졌을 때 정상 ARL 100인 한계 2.84; Phase I 크기 1000에서도 추정 효과가 남는다. 조건부 보정을 90% 확률로 ARL 최소 100에 맞추는 예가 제시된다. 이 예를 자기상관 데이터의 수치 결과로 인용하지 않는다. https://doi.org/10.1002/sjos.12006 ; https://arxiv.org/abs/1111.4180

[유도·계산] 독립 정규, 알려진 σ=1, 평균 0, Phase I 평균 $\hat\mu$만 추정한 Shewhart에서도 정상 한계 $\hat\mu\pm3$의 조건부 오경보 확률은 $p(e)=1-\Phi(3-e)+1-\Phi(3+e)$, $e=\hat\mu-\mu$, 조건부 ARL은 $1/p(e)$다. Phase I 크기 n이면 $e\sim N(0,1/n)$이고 $|e|$의 90% 분위수는 $1.6448536/\sqrt n$. 따라서 CARL의 하위 10% 분위수는 다음과 같다. SciPy 정규 분포 꼬리 함수로 현재 채팅에서 계산했다(자체 계산).

| n | 90% 절대 평균 추정오차(σ) | 하위 10% CARL(샘플) |
|---:|---:|---:|
| 20 | .3678 | 216.4 |
| 50 | .2326 | 290.8 |
| 200 | .1163 | 347.1 |
| 1000 | .0520 | 365.5 |

참 평균/분산을 알 때 약 370.4인 데 비해 작은 기준 표본의 일부 장비는 훨씬 빨리 오경보를 낸다. 상관된 Phase I에서는 위 iid 계산을 그대로 쓸 수 없다. 새로운 보증 계약 예:

$$P_D\{\mathrm{CARL}_0(D)\ge A_*\}\ge1-\beta\quad\text{또는}\quad
P_D\{F_0(H\mid D)\le p_*\}\ge1-\beta.$$

$A_*$ 최소 정상 ARL(샘플), $p_*$ 최대 H 내 정상 경보 확률, $\beta$ 기준 학습 실패 허용 확률. 목표와 허용오차는 공장 위험 예산에 따라 정한다. 이는 정해진 하나의 배치 기준에서는 독립 검증 반복을 충분히 수행해야 한다는 의미다.

자기상관을 무시한 iid 부트스트랩은 이 문제의 해결책이 아니다. Capizzi & Masarotto (2009), *Bootstrap-based design of residual control charts*, IIE Transactions 41(4), 275–286은 AR-sieve 근사로 시간 의존성과 추정 불확도를 반영하여 GLR/CUSUM/EWMA의 한계를 설계하는 방법을 다룬다. 해당 방법은 AR 무한차수 표현 및 근사의 타당성에 의존한다. 원문 수치표 **not found**(직접 열기 실패; 출판사 초록 확인). https://doi.org/10.1080/07408170802120059 ; https://www.tandfonline.com/doi/full/10.1080/07408170802120059

## 4. 기존 보고서에 없는 핵심 원저의 정량 반례

### 4.1 ARIMA 추정오차 및 이동 형상 오류: Apley & Shi (1999)

원저 PDF의 추출 본문 Tables 2–4 및 §4.1–4.3을 확인했다. 출판사 DOI https://doi.org/10.1080/07408179908969913 ; 원문 PDF https://citeseerx.ist.psu.edu/document?doi=213360cfb8d386993b23fdf8604c0fb9f8de79df&repid=rep1&type=pdf . PDF 페이지 이미지 열기는 실패했으므로 표 전사는 텍스트 추출을 근거로 한다. 아래 숫자는 논문 저자가 보고한 모의/계산 비교이며 실공장 오경보 실측이 아니다. 논문 모델의 혁신 σ=1, 목표 정상 ARL=500 관측, 정규 ARIMA 잔차, 양측 검정; 잔차 분산은 정확히 추정했다고 가정한다. $P_{20}(d)$는 변화 후 20관측 이내 신호 확률이고 d는 논문의 원신호 이동 크기(혁신 σ=1의 물리 단위). $\mathrm{ARL}_0$은 관측 수. GLRT는 논문 방식이며 §5의 자체 구현과 동일하지 않다.

**원저 Table 3, Model 6:** 실제 ARMA(1,1), AR 다항식 $1-.8B$, MA 다항식 $1-.5B$ (논문 표기 $B$는 backshift, MA 계수 부호 주의). AR 추정만 .9 또는 .7로 잘못 둔다. d=1.5.

| 관리도 | 정확 모델 ARL0 | 정확 모델 P20 | AR 과대 .9 ARL0 | P20 | AR 과소 .7 ARL0 | P20 |
|---|---:|---:|---:|---:|---:|---:|
| GLRT | 500 | .590 | 1087 | .158 | 162 | .831 |
| CUSUM (K=.5) | 500 | .610 | 4223 | .122 | 133 | .854 |
| Shewhart | 500 | .186 | 492 | .118 | 479 | .286 |

정상 위험 관점에서 .7 추정에서 CUSUM의 85.4% 검출을 우수하다고 곧장 선언할 수 없다. 정상 ARL이 목표 500에서 133으로 줄었다. 반대 방향의 .9 추정은 정상 ARL 4223과 함께 20관측 검출 확률 .122를 낸다. 단순 Shewhart의 정상 ARL은 상대적으로 둔감한 경우다. 즉 예측계수만 틀린 상황에서 복잡한 누적 차트가 더 위험해질 수 있다.

**원저 Table 4, 고장 형상 오류:** 모델 자체는 정확하지만 가정된 한 스텝 계단과 달리 실제 변화는 3관측에 걸쳐 $d/3,2d/3,d$로 성장한다. 아래는 원저 표의 일부로, 각 셀은 계단형 → 3관측 램프의 $P_{20}$.

| 모델 (원저 번호, d) | GLRT | Shewhart | CUSUM K=.5 |
|---|---|---|---|
| 2 (MA(2) 차분 IMA, d=2) | .617 → .100 | .273 → .072 | .063 → .044 |
| 4 (AR(1), $\phi=.9$, d=3) | .566 → .178 | .494 → .112 | .267 → .244 |
| 6 (ARMA(1,1), d=1.5) | .590 → .543 | .186 → .149 | .610 → .582 |

특히 모델 4에서 GLRT는 변화 형상만 달라져 K=.5 CUSUM보다 낮은 20관측 검출률을 보인다. 반면 모델 6에서는 비교적 덜 민감하다. 원저의 비교에서는 진동형 서명에 GLRT가 강하고 지속 잔차가 충분히 크면 조정 CUSUM이 약간 우수할 수 있다. AR(.9)의 단기 검출 기준에서는 Shewhart도 강한 경우가 있다. 논문의 tail 근사, Markov 격자 및 특정 고장 모델에 의존하므로 무조건 일반화하지 않는다. 원저 §§4.1–4.3, https://doi.org/10.1080/07408179908969913

### 4.2 실제 생산 사례 — 상관은 없애야 할 잡음이 아니라 설계 정보일 수 있다

같은 Apley & Shi 원저 §2.2 및 Fig.3에 차량 조립 치수(mm), 다수 툴링에 의한 음의 1시차 상관 및 차량 번호 60에서의 알려진 shim 이동 사례가 있다. 평균 이동 추정 0.35 mm이며, ARIMA(4,0,3) 잔차에 진동형 서명이 보인다. 이는 고장 개입과 계측 시계열이 연결된 사례이지만 모든 차량의 독립 참값, 재현 가능한 원시 파일, 정비로 소비한 생산시간, 전향적 holdout 결과는 **not found**. 현장 효과를 입증한 통제실험이라고 과장하지 않는다. https://doi.org/10.1080/07408179908969913 ; 공개 원문 https://citeseerx.ist.psu.edu/document?doi=213360cfb8d386993b23fdf8604c0fb9f8de79df&repid=rep1&type=pdf

프로젝트에서는 tool_id, chamber_id, slot/lot, 재료 공급 변경, 공정 개입과 센서 관측을 연결해야 한다. 모형을 단순히 AR(1)로 고정하면 정상 다수 툴링의 교번 패턴과 실제 단일 툴 고장을 혼합할 수 있다.

### 4.3 새로운 문헌의 부정적·조건부 결과 교차검토

| 연구 (저자·연도·발표처) | 기존 주장에 대한 반대 근거 | 접근 수준 및 URL |
|---|---|---|
| Apley & Lee (2003), Technometrics 45(3), 187–198 | 추정모형 불확실성에 따라 잔차 EWMA 한계를 넓혀야 할 수 있다. 참모수 기준 성능이 배치 성능과 다르다. | 출판사 초록 확인, 본문 정량표 not found. https://doi.org/10.1198/004017003000000014 |
| Apley & Lee (2008), Journal of Quality Technology 40(4), 428–447 | ARMA 모델오차에 잔차 EWMA가 취약하나 연구한 조건에서는 원관측 EWMA보다 일반적으로 강건하다는 분석. 원신호 보정이 항상 더 안전하다는 주장에 반대. | 출판사 초록 확인, 전체 원문/민감도 수치표 not found. https://doi.org/10.1080/00224065.2008.11917747 |
| Gandy & Kvaløy (2013), Scandinavian Journal of Statistics 40(4), 647–668 | UARL이 아닌 조건부 성능을 보정하는 방법을 제시. Phase I 추정 자체를 평균내면 운용 중인 기준의 실패를 숨길 수 있다. | 공개 저자 원고 §1 및 방법 확인. https://arxiv.org/abs/1111.4180 ; https://doi.org/10.1002/sjos.12006 |
| Capizzi & Masarotto (2009), IIE Transactions 41(4), 275–286 | 추정 오차 반영한 bootstrap 잔차 관리도. 모형을 안다고 간주한 한계의 과다 오경보를 교정하는 접근. | 출판사 초록; 원문 수치표 not found. https://doi.org/10.1080/07408170802120059 |
| Yang & Yang (2005), International Journal of Advanced Manufacturing Technology 26, 623–630 | 연속 두 공정에 대해 상관과 계측 오차가 함께 성능에 영향을 미칠 수 있는 문제를 다룸. 공정 단독 감시로 오차 전파가 제거된다고 볼 수 없다. | 출판사 초록 확인, 세부 수치 not found. https://doi.org/10.1007/s00170-004-2011-0 |
| Gilbert, Kirby & Hild (1997), Quality Engineering 9(3), 367–382 | 자기상관을 특별원인으로 볼지 공통원인으로 볼지 선택이 실무의 선결 조건. | ASQ 초록 확인, 본문 정량표 not found. https://asq.org/quality-resources/articles/charting-autocorrelated-data-guidelines-for-practitioners?id=5ad4d54e6a064805a890eaf85377911a |

상호 반박 관계를 과도하게 단정하지 않는다. 예컨대 모델이 정확한 조건의 검출력, 모델이 틀린 조건의 민감도, 개별 기준의 오경보 보증은 서로 다른 목적이다. 비교에 동일한 상관계수만 사용해도 MA 계수·변화 위치·단위·시작상태가 다르면 같은 결론을 기대할 수 없다. 독립 팀이 동일 데이터와 코드로 원저 표를 완전 복제하여 실패했다고 발표한 연구, 부정 결과만의 체계적 목록: **not found**. 여기서 확인한 것은 방법의 조건부 실패 및 반례이며 형식적 재현 실패를 발견했다고 주장하지 않는다.

## 5. 현재 채팅의 별도 실행 시험 — 동일한 최종 변화량에서 발생기전만 바꾸기

기존 webgpt.md의 실험은 시작부터 직접 수준 이동을 주입한 AR(1)과 여러 관리도 비교였다. 이번에는 운전 중간의 이상, 다른 물리적 고장 형상, 고정된 한계의 모형오차 스트레스에 집중한다. 원리는 §2, §3 및 Apley & Shi (1999) https://doi.org/10.1080/07408179908969913 를 참조하되 원저의 수치를 재현한다고 주장하지 않는다. NumPy로 실제 실행한 자체 합성 결과이다.

### 5.1 시험 계약

- N=6000 독립 스트림씩 정상 한계보정(seed 51061) 및 독립 보류(seed 51062). 각 스트림 100개 관측, 초기값 정상 $N(0,1)$. 모든 $\phi$에서 원관측 주변 σ=1; iid Gaussian 혁신. 정상위험 $F_0(100)=0.10$을 목표로 통계량별 최대값의 경험적 90% 분위수에서 한계를 동결한다. 0.10은 연구용 비교 설정이지 실제 공장 위험 허용치가 아니다.
- 이상 발생 51번째 관측(코드 0-based index 50), 전후 독립 난수를 다시 생성하지 않고 같은 보류 정상 스트림에 deterministic profile을 더한다. 직접 step, 10샘플 ramp, AR 상태의 동적 입력(§2.1), 3샘플 pulse. $d/\sigma_x=.5,1,2$; $\phi=0,.5,.9$.
- S=잔차 Shewhart, C=잔차 CUSUM($k=.5$), E=원관측 EWMA($\lambda=.2$, 물리 단위/본 시험 σ=1), G=잔차 GLR step 서명 탐색(최근 최대 20샘플). 각 통계량은 0에서 시작하며 정규화 방식은 재현 코드와 동일. GLR은 원저 전체 구현이 아닌 단순 창 제한 변형이다.
- 정상 시험은 H=100 내 최초 경보 여부. 이상 시험은 앞선 50점 동안 경보하지 않은 스트림을 분모로 51–70번째 관측 중 첫 경보를 낸 비율 $P_{20}$, 제한 평균 지연 $\sum_{i:T_i\ge\tau}\min(T_i-\tau+1,20)/N_{\rm survive}$ 보고. 검출 못하면 20샘플로 제한(실제 무한 ARL 아님). 선행 경보는 따로 기록. 서로 다른 차트의 조건부 분모가 달라질 수 있어 통계적 우열 주장에는 동일 시드의 교집합 또는 전체 스트림 성능도 검증해야 한다.
- 짧은 펄스에서 20관측 내 경보에는 펄스 종료 후의 경보도 포함된다. 실제 조치 가능 성능은 펄스 종료 전 검출률을 별도로 계산해야 한다. 따라서 아래 pulse 결과는 개입 적기의 보증이 아니다.

### 5.2 보류 정상 교정 및 모델오차

각 셀 S/C/E/G 순서, 백분율(%). 모든 정상 스트림 분모는 6000. 각 행은 해당 phi에 맞춘 참모수에서 보정한 결과.

| 실제 $\phi$ | 동결 한계 S / C / E / G | 정상 100샘플 내 경보율 % |
|---:|---|---|
| 0 | 3.287 / 5.614 / 1.057 / 3.655 | 9.3 / 10.4 / 9.8 / 10.2 |
| .5 | 3.287 / 5.614 / 1.544 / 3.686 | 9.3 / 10.4 / 10.1 / 10.0 |
| .9 | 3.287 / 5.614 / 2.253 / 3.505 | 9.3 / 10.4 / 10.4 / 9.8 |

보정과 시험은 분리했다. 다만 한계 불확도 및 허용오차의 정식 확증검정은 하지 않았으므로 모든 후보가 통계적으로 동등하다는 주장 아님.

같은 정상 $\phi=.9$ 스트림에서 정상 평균과 혁신 분산은 그대로 두고 **예측계수와 그 계수에 의존하는 GLR 템플릿만** .8 또는 .97로 바꾼 의도적 불일치 시험(정상 한계는 참 .9 기준 그대로 고정). 이는 잘못된 버전 조합/계수 오차의 효과 시험이며 각각 다시 정상 보정한 비교가 아니다.

| 예측 $\hat\phi$ | S 정상 경보율 % | C | E | G |
|---:|---:|---:|---:|---:|
| .8 | 12.7 | 58.0 | 10.4 | 50.3 |
| .9 | 9.3 | 10.4 | 10.4 | 9.8 |
| .97 | 10.7 | 2.5 | 10.4 | 6.1 |

원관측 E가 변하지 않는 것은 실험 설계상 해당 예측계수를 사용하지 않기 때문이다. 실제 E의 한계를 정하는 ACF가 잘못되었으면 E도 달라질 수 있다. 이 시험은 참과 다른 추정으로 재학습한 정책의 실제 conditional performance가 아니며, 오차에 노출된 명목 한계의 취약성을 드러낸다.

### 5.3 고장 형상을 바꾼 경우의 제한시간 검출률

아래는 실제 실행 결과 중 지속 변화량 $d/\sigma_x=1$을 고정하여 상관과 고장 형상을 비교한 것이다. 각 열은 변화 전 최초경보가 없던 독립 스트림에 대한 20관측 이내 경보율 %, S/C/E/G 순서. 선행 오경보율은 $\phi=0$에서 4.8/5.0/5.1/5.1%, .5에서 4.8/5.0/5.3/5.0%, .9에서 4.8/5.0/4.9/4.7%.

| $\phi$ | 형상 | S | C | E | G |
|---:|---|---:|---:|---:|---:|
| 0 | step | 19.3 | 92.8 | 87.1 | 88.6 |
| 0 | ramp | 13.9 | 79.4 | 74.2 | 71.9 |
| 0 | pulse | 4.8 | 8.4 | 8.0 | 8.8 |
| .5 | step | 7.8 | 43.3 | 39.8 | 37.4 |
| .5 | ramp | 5.4 | 29.8 | 28.9 | 24.2 |
| .5 | dynamic input | 6.6 | 39.9 | 37.3 | 33.5 |
| .5 | pulse | 4.1 | 4.7 | 4.1 | 5.1 |
| .9 | step | 18.0 | 14.3 | 12.7 | 23.4 |
| .9 | ramp | 3.1 | 9.2 | 9.8 | 5.2 |
| .9 | dynamic input | 2.6 | 6.1 | 6.2 | 3.8 |
| .9 | pulse | 27.0 | 7.1 | 3.0 | 24.8 |

$\phi=0$의 dynamic input은 step과 동일하여 별도 행 생략. 이어서 높은 상관 .9에서 변화 크기까지 바꾼 비교(동일 단위 및 분모).

| $d/\sigma_x$ | 형상 | S | C | E | G |
|---:|---|---:|---:|---:|---:|
| .5 | step | 3.5 | 4.4 | 4.2 | 4.3 |
| .5 | dynamic input | 2.0 | 3.1 | 3.0 | 2.5 |
| 2 | step | 90.8 | 68.0 | 54.0 | 95.3 |
| 2 | ramp | 7.2 | 41.9 | 43.3 | 19.1 |
| 2 | dynamic input | 4.9 | 24.0 | 26.0 | 11.1 |
| 2 | pulse | 98.2 | 47.9 | 7.1 | 97.4 |

$\phi=.9$, $d/\sigma_x=2$에서 제한 평균 지연(관측 수)은 다음과 같다. 미검출도 20으로 포함했다.

| 형상 | S | C | E | G |
|---|---:|---:|---:|---:|
| step | 2.8 | 9.8 | 14.5 | 2.6 |
| ramp | 19.2 | 16.4 | 17.0 | 18.5 |
| dynamic input | 19.5 | 18.2 | 18.5 | 19.2 |
| pulse | 1.6 | 11.8 | 18.9 | 1.8 |

**반례 해석:** 큰 직접 계단에서 강한 G와 S는 동일한 최종 물리 변화의 램프 및 동적 입력에서는 약해진다. 높은 상관에서 E의 큰 펄스 검출이 낮은 것은 누적 평활에 의한 한 가지 실패 사례다. 모델이 정확해도 고장 발생기의 정의가 다른 실험 결과를 만든다. 작은 이동 조건에서 검출률 자체가 정상 배경 경보 가능성에 가까울 수 있으므로 모델이 유효하게 고장을 검출했다는 해석은 추가적인 정상 대응창 위험 비교가 필요하다. 숫자는 위 고정 가정과 시드에 국한하며 통계적 유의성이나 생산 설비 정확도를 주장하지 않는다.

### 5.4 재현 코드 (본 채팅에서 실행한 NumPy 코드)

외부 방법 근거 https://doi.org/10.1080/07408179908969913 ; NIST 재귀식 https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/cusum.htm . 이 코드는 본 연구가 작성한 합성 반례로 외부 코드 복제가 아니다. 실행하면 정상 한계와 보류 정상 위험, 선행 경보율, 20샘플 검출률, 제한 지연을 출력한다. NumPy 환경 차이로 마지막 자릿수는 달라질 수 있다.

    import numpy as np
    N,H,tau,W=6000,100,50,20
    # 0-based onset index 50, first affected observation = 51
    def noise(seed,phi):
        r=np.random.default_rng(seed)
        x=np.empty((N,H+1)); x[:,0]=r.normal(size=N)
        e=r.normal(size=(N,H)); s=np.sqrt(1-phi**2)
        for t in range(H):
            x[:,t+1]=phi*x[:,t]+s*e[:,t]
        return x

    def stat(x,phi,ph):
        u=(x[:,1:]-ph*x[:,:-1])/np.sqrt(1-phi**2)
        v=np.zeros((len(x),H,4)); v[:,:,0]=abs(u)
        cp=np.zeros(len(x)); cn=cp.copy(); ew=cp.copy()
        for t in range(H):
            cp=np.maximum(0,cp+u[:,t]-.5)
            cn=np.maximum(0,cn-u[:,t]-.5)
            ew=.8*ew+.2*x[:,t+1]
            v[:,t,1]=np.maximum(cp,cn); v[:,t,2]=abs(ew)
            su=np.zeros(len(x)); g=np.zeros(len(x))
            for m in range(1,min(t+1,20)+1):
                j=t-m+1; z=u[:,j]+(1-ph)*su
                g=np.maximum(g,abs(z)/np.sqrt(1+(m-1)*(1-ph)**2))
                su+=u[:,j]
            v[:,t,3]=g
        return v

    def first(v,lim):
        a=v>lim
        return np.where(a.any(1),a.argmax(1),H)

    for phi in (0.,.5,.9):
        x=noise(51061,phi)
        lim=np.quantile(stat(x,phi,phi).max(1),.9,axis=0)
        print('phi',phi,'limits',lim.round(3))
        x=noise(51062,phi)
        for ph in ([phi] if phi!=.9 else [.8,.9,.97]):
            tt=first(stat(x,phi,ph),lim)
            print('normal ph',ph,(100*(tt<H).mean(0)).round(1))
            if ph!=phi: continue
            for d in (.5,1.,2.):
                for shape in ('step','ramp','input','pulse'):
                    f=np.zeros(H+1); j=np.arange(1,H-tau+1)
                    if shape=='step': f[tau+1:]=d
                    if shape=='ramp': f[tau+1:]=d*np.minimum(j/10,1)
                    if shape=='input': f[tau+1:]=d*(1-phi**j)
                    if shape=='pulse': f[tau+1:tau+4]=d
                    tt=first(stat(x+f,phi,ph),lim)
                    eligible=tt>=tau
                    det=(tt>=tau)&(tt<tau+W)
                    p=(100*det.sum(0)/eligible.sum(0)).round(1)
                    delay=(np.where(eligible,np.minimum(tt-tau+1,W),0)
                           .sum(0)/eligible.sum(0)).round(1)
                    print(d,shape,'prior%',
                          (100*(~eligible).mean(0)).round(1),
                          'p20%',p,'capdelay',delay)

제한: 정상 한계의 보류 검증은 참모수 중심이고 개별 추정 기준 반복의 계층적 시험은 아직 하지 않았다. raw CUSUM, EWMAST의 별도 행은 이번 시험에서 생략(기존 보고서 참조). 실제 여러 센서의 OR, 재시작, 모드 전환, 비정규 잔차, 정비 비용, 표집 편향을 합친 현장 평가 **not found**. 이 표를 알고리즘 도입 판정 자체로 사용하지 않는다.

## 6. 지정 자료 검증 및 외부 데이터로 실패를 재현하는 방법

### 6.1 NIST 및 ISO가 말하는 범위와 말하지 않는 범위

| 근거 | 실제 확인 내용 | 회의적 판단 |
|---|---|---|
| Nien F. Zhang (1999), Comparisons of Control Charts for Autocorrelated Data, NIST 등록 서지 Journal of the American Statistical Association, https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data | 지정 페이지 직접 열어 저자·날짜·초록 확인. 잔차 X 차트가 원관측 X/EWMA보다 검출 능력이 떨어지는 경우를 명시하고 EWMAST와 잔차 CUSUM/EWMA 등의 비교를 예고/설명한다. | 지정 연구의 DOI·정식 권호쪽·완전 원문 및 ARL 표 not found. 기존 보고서에서 확인하지 못한 숫자를 임의로 채우지 않는다. NIST 등록 사실만으로 특정 방법의 최적성 증명 아님. |
| ISO 7870-9:2020, Control charts — Part 9: Control charts for stationary processes, https://www.iso.org/standard/69641.html | ISO 공식 페이지에서 2026-06-23 재확인, 현행판, 정상 과정 범위를 확인. 공개 미리보기에는 잔차·보정 EWMA/CUSUM·변동 감시 및 비교 목차가 있다. | 정상 과정의 지침이지 신규 비정상 레시피, 물리 고장 식별, 정비 최적화, 현장 ARL 숫자의 무조건 보증이 아니다. |
| 지정 iTeh https://www.iteh.us/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020 ; 대체 https://standards.theiteh.com/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020 ; PDF https://cdn.standards.iteh.ai/samples/69641/6a0cf9ea075e4a13b0f7a443f0857627/ISO-7870-9-2020.pdf | 지정 및 대체 웹페이지 직접 열기는 실패, 검색 색인 확인. 미리보기 PDF의 텍스트는 열었으나 페이지 이미지 실패. 목차 및 서문·범위 확인. | 전문 및 Annex B 수치표 전체 not found. 표준의 구체적 수치 요구를 읽었다고 주장하지 않는다. |

### 6.2 공개 자료의 누락과 선택 편향

Tennessee Eastman(TE) 자료는 기존 조사에서 소개했으므로 전체 목록을 되풀이하지 않는다. 대신 고장별 실패 은폐 가능성에 집중한다. *Statistical Process Monitoring of the Tennessee Eastman Process Using Parallel Autoassociative Neural Networks and a Large Dataset*, Processes (2019), 7(7), 411의 §4 공개 검색 색인은 Fault 3, 9, 15의 관측 변화가 매우 작다는 이유로 제외하고, 사용한 데이터에 Fault 21이 없어 제외했다고 명시한다. https://www.mdpi.com/2227-9717/7/7/411 ; https://doi.org/10.3390/pr7070411 . 출판사 직접 열기 429; 본문 일부 색인만 확인했으므로 저자 이름 전체와 원시 결과 재현은 **not found**(이번 접근 범위). 제외 자체가 학술 부정이라는 의미가 아니다. 그러나 TAKT에서 검출하기 쉬운 고장만 평가해 전체 AMS 검출률로 제시하면 선택 편향이 발생한다. 어떤 고장이 평가에서 제외되는지 분모와 함께 고정해야 한다.

새 데이터 후보: Helwig, Pignanelli & Schütze (2015), *Condition monitoring of hydraulic systems* [Dataset], UCI Machine Learning Repository, 2018 기탁. https://doi.org/10.24432/C5CW21 ; https://www.archive.ics.uci.edu/dataset/447/condition%2Bmonitoring%2Bof%2Bhydraulic%2Bsystems ; ZeMA 데이터 미러 https://zenodo.org/records/1323611

| 자료 속성(공개 제공자 메타데이터) | 실패 시험 활용 | 제한 |
|---|---|---|
| 실험 유압 장치, 2,205 사이클, 각 60초 | 동일 시간축에서 반복 동작, phase별 기준, 사이클 내 vs 사이클 간 상관 | 양산 제품 품질의 참값과 동일하지 않다. |
| 압력·전력 100 Hz, 유량 10 Hz, 온도 등 1 Hz | 취득률 변경, 집계·thinning·비동기 전달·지연 평가 | 단순 행/점 무작위 분리 금지. 사이클 및 연속 조건 구간 단위 분리. |
| cooler, valve, pump leakage, accumulator 조건을 의도적으로 변화시키고 profile.txt에 사이클별 라벨 | 단일·복합 변화 및 고장 강도에 따른 detectability 비교 | 조건 라벨은 시점별 독립 제품 기준 측정과 다름. |
| stable flag: 0=안정, 1=정적 상태 미도달 가능 | Phase I의 전환 구간 혼입 및 잘못된 라벨 해석 시험 | 1을 안정으로 처리하면 의미가 뒤집힘. 라벨은 평가용, 감지 시점 실제 가용 여부 별도. |

표 근거: UCI 제공자 메타데이터 위 URL 및 DOI. 직접 페이지 열기 502와 미러 429였으나 메타데이터 색인은 확인했다. ZIP을 내려받거나 파일을 실행하지 않았다. 데이터 라이선스는 UCI 메타데이터상 CC BY 4.0. 센서별 실제 오경보·ARL, 제품 검사 변경과 정비로 줄어든 생산량 동시 라벨 **not found**.

[제안] 외부 벤치마크를 사용하더라도 최소 원본 데이터 해시, 시간순 분할, 상태 라벨 사전 해석, 샘플 시간 단위, 데이터 누락 및 고장 평가 가능 범위를 기록한다. 시뮬레이터가 생성한 고장 레이블을 훈련/감지기에 몰래 공급하지 않는다. 표준 원저에서 불검출로 알려진 고장을 별도 난이도 계층으로 보고하되 전체 분모에서도 숨기지 않는다.

## 7. TAKT/AMS용 반증 시험 및 채택·기각 계약

프로젝트 배경(사용자가 제공한 01-FACTORY-SIM-BRIEF.md, 내부 잠정 기록): AMS는 운전상태와 정보량에 따라 기준·샘플링을 설정하고 감지에서 원인·레버·정비로 이어진다. 이 문서는 실제 AMS의 신규 고장 감지율을 측정하지 않았다. 기존 X051 적용 설계는 유지하되 아래를 추가한다. 외부 근거는 해당 행의 URL에 제시하며 수치 기준을 표준의 의무 사항으로 오인하지 않는다.

### 7.1 고정 기준 성능을 따로 판정하는 반복 구조

[제안] 정상 학습 D_j, 보정 C_j, 최종 정상 및 이상 평가 E_j를 분리한다. J개의 서로 다른 정상 기준 이력(얇은 상태, 장비별 공유·개별 학습 포함)마다 $\hat\theta_j,h_j$를 한 번 봉인하고 B개의 독립 정상 스트림을 평가한다. 한 모델 안의 B 반복과 다른 기준 사이의 J 반복을 구분한다.

$$\hat F_{0,j}(H)=B^{-1}\sum_{i=1}^{B}\mathbf1(T_{ij}\le H),\quad
\widehat{\mathrm{CARL}}_{0,j}^{(H)}=B^{-1}\sum_i\min(T_{ij},H).$$

B는 독립 평가 스트림 수, J는 독립 Phase I 기준 수. 기준별 신뢰구간과 기준간 위험 분위수를 보고한다. 제한 CARL을 무한 ARL이라고 표기하지 않는다. 이항 단측 신뢰상한 예: 독립 스트림 B개 중 0 경보라도 95% exact 상한은 $1-.05^{1/B}$이다(이항 무경보 확률 $(1-p)^B=.05$의 해). 따라서 0건 관찰만으로 위험 0을 선언하지 않는다. 여러 센서와 운전 모드를 동시에 보증하려면 다중비교 조정 또는 최대 통계량·공동 정상 위험 보정이 필요하다. 실제 기준 J, B, 목표 위험, 최소 시간, 허용 $\beta$는 사전에 합의하며 본 조사에서 확정하지 않는다. 근거: https://doi.org/10.1002/sjos.12006 ; https://doi.org/10.1080/07408170802120059

특히 $m$개의 완전 독립 센서의 각 동일 시간창 오경보확률이 p이면 합성 OR 위험 $1-(1-p)^m$이다. 가상 p=.01, m=100이면 약 .634. 상관된 센서에 이 식을 적용할 수 없으므로 전체 경보망을 동시 실행한 보류 위험으로 판정한다. 이 값은 수학적 예시이며 AMS 측정치 아님.

### 7.2 시나리오별 기각 규칙

| 검증 항목 | 대립/반증 시나리오 | 기각 조건(제안) |
|---|---|---|
| 정상 위험 | 높은 양·음 상관, ARMA, 계수 틀림, 계측 분산·모드 변화, 결측, 재시작 | 고정 기준 정상 위험 신뢰상한이 사전 상한보다 높거나 기준별 하위 성능 미달 |
| 정상 기준 품질 | 오염된 Phase I, 상태별 소량 이력, 공유모수에서 장비 개별 특성 변화 | 평균 성능만 통과, 조건부 위험 보증 실패; 정상 여부 독립 근거 없음 |
| 이상 형상 | 관측 편향 step, 설비 동적 입력 step, 느린 drift, 짧은 pulse, 양·음 교번, 분산 변화 | 일부 유리한 step에서만 성능 향상; 핵심 이상 클래스의 사전 지연/검출 계약 미달 |
| 샘플링 | 같은 물리 고장에 여러 취득/전송 간격, 배치 지연, 샘플 중지 | 샘플 단위 개선이 시간 단위로 재현 안 됨; 감시 커버리지 감소 |
| 온라인 인과성 | 고장 시각/후속 검사 제거, 미래 필드 제거, 실제 가용 시각으로 재실행 | 검출이 사후 정보를 사용할 때만 나타남 |
| 독립 원인 | 제품 고장 vs 게이지 편향 vs 기준표준물 변동, 동시 발생 | 동일 원신호에 서로 다른 진실을 구분하지 못하면서 원인 확정 및 정비 권고 |
| 정책 효과 | 검사만 변경/계측 교정/물리 수리/no-op, 동일 외생 시드 | 경보는 줄어도 참제품·실제 해소·용량·총비용이 개선되지 않음 |

근거: https://doi.org/10.1080/07408179908969913 ; https://doi.org/10.1080/00224065.2008.11917747 ; https://doi.org/10.1002/sjos.12006 ; https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; https://www.iso.org/standard/69641.html . 실제 공장 고장별 위험 상한·경제 계수 **not found**; 운영 계약에 명시해야 한다.

### 7.3 고장이 관측 가능한지와 조치할 가치가 있는지를 독립적으로 판정

[제안] 이상 이벤트 $i$의 시작과 끝을 $\tau_i,e_i$ (초), 독립 평가 유효 종료를 $h_i$ (초), 최초 매칭 경보 가용시각을 $a_i$로 두고, 조치 허용시간 $w_i$초 및 정비 소요 $m_i$초를 명시한다. 단순 검출뿐 아니라 $a_i+m_i\le\min(e_i,\tau_i+w_i,h_i)$ 조건을 충족할 가능성을 기록한다(고장 종료 후에도 잔여 피해 수리가 가치 있는 경우에는 별도의 기준 사용). 
- 이벤트 적기 검출률: $\sum_i \mathbf1(\tau_i\le a_i\le\tau_i+w_i)/N_f$; $N_f$는 사전 선정한 독립 실제 고장 이벤트 수, 미검출 포함, 평가창 부족은 별도 검열 표시.
- 샘플 FDR: 이상 라벨 샘플 중 경보인 샘플 비율. 이벤트 검출률과 혼용 금지. 긴 고장 한 개가 짧은 고장 여러 개보다 평가에 크게 기여할 수 있다.
- 정상 오경보: $\mathrm{FAR}=N_{\rm false\,episodes}/T_{\rm normal,eligible,h}$ (episode/정상감시 장비시간 h); 전체 예정 장비시간당 오경보와 감시 커버리지도 함께 보고한다.
- 참제품 품질: $N_{\rm bad,ref}/N_{\rm ref}$ (독립 감사 제품 수 분모). 검사 변경에 따른 표집분모와 동일하지 않다.
- 정비 효과: $\Delta N_{\rm good}$, $\Delta t_{\rm unavailable}$, $\Delta J$는 동일 외생 시드와 참값 평가정책을 사용한 현행 대비 짝차이. $N_{\rm good}$은 기준 확인 양품 수, $t$는 생산능력 상실 시간, J는 통화 단위 총비용. 미해소·자가소멸을 구분하고 경보 자체를 해소로 세지 않는다.

이벤트별 정상 오경보 시간창과 $w_i$를 미리 등록한다. 관측 불가능한 고장을 사후에 분모에서 제외하여 전체 검출률을 부풀리지 않는다. 별도 검출가능성 계층, 전체 고장 기준, 독립적으로 조치 가능한 사건 기준을 모두 유지한다. NIST 계측 안정성과 기준 참값 근거 https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; 고장 응답 및 적기 검출 근거 https://doi.org/10.1080/07408179908969913 ; 복합 고장 공개 장치 https://doi.org/10.24432/C5CW21

비용 반례(수식과 가상의 숫자): 알림 이후 예방정비로 회피하는 불량/후속정지의 기대비용을 $B_{\rm avoided}$, 검사·정비 직접비용을 $C_{\rm action}$, 실제 병목 용량 손실을 $C_{\rm cap}=\int c(t)f_{\rm lost}(t)\,dt$, 오정비의 추가 손실을 $C_{\rm false}$로 두면 현행 대비 이득은

$$\Delta V=B_{\rm avoided}-C_{\rm action}-C_{\rm cap}-C_{\rm false}.$$

단위는 모두 통화, $c$는 통화/시간, $f_{\rm lost}$는 손실된 유효 생산용량의 비율. 가상 회피비용 100, 직접비 20, 생산용량 손실 90, 오정비 비용 0이면 완전히 고장을 고쳐도 순효과 -10이다. 이 수식은 프로젝트 장부 예시이며 실제 공장 비용 계수·유효 병목 시간은 **not found**. 손실 양품의 금액과 이미 계상된 기회비용을 이중합산하지 않는다. 고장 해소가 경제성 합격을 뜻하지 않는다.

### 7.4 무엇을 대체할지 — 폐기 조건이 먼저다

전통적 관리도를 일괄 삭제하는 결론은 지지하지 않는다. 기존 알고리즘을 동일 교정·동일 시간·동일 데이터 계약에서 비교할 강한 기준으로 유지한다. 독립에 가까운 혁신의 단순 Shewhart가 빠른 직접 변위·짧은 이상에서 경쟁력이 있고 모형 추정에 덜 민감한 경우가 있다. 반면 알려진 지속 작은 이동은 CUSUM/EWMA, 진동형 고장 서명은 GLR, 원수준 변화는 보정된 수준 감시가 유력하지만 모두 부정 조건이 있다. 근거 https://doi.org/10.1080/07408179908969913 ; https://doi.org/10.1080/00224065.2008.11917747 ; https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data

새 기준에는 독립 정상 증거, 시간 인과성, 모델오차 스트레스 및 conditional calibration을 요구하고, 차트 조합을 늘릴 경우 통합 오경보 위험도 재검증한다. 최종 보류 데이터에서 실패한 명목 한계는 기각하고 보정용 세트로 돌아가 새 버전을 만든다. 재학습으로 기존 최종 시험을 무효화한 뒤 같은 시험에 맞춰 성공했다고 선언하지 않는다. 이 결정 구조가 본 관점의 핵심 권고다.

## 8. 남은 공백·검증 수준·조사자 결정

- 직접 연 원저: Apley & Shi (1999) PDF 본문 추출, Gandy & Kvaløy 공개 원고, NIST 지정 비교 초록, NIST 계측 통제 지침, ISO 공식 서지 및 미리보기 추출. PDF 스크린샷 접근 실패. 출판사 차단/캐시 오류/429가 있었던 자료는 검색 색인·초록 수준의 근거만 사용했다. ISO 전문과 NIST 지정 연구 정량표는 not found.
- 구체적인 독립 산업 시계열 복제 연구 중 동일한 표준 관리도, 정상 위험, 추정오차, 제품·계측 참값, 정비 용량 손실을 동시에 비교한 결과는 not found. 정식 재현 실패, 출판편향의 정량적 크기, 개별 공장별 ARL 및 경제 비용의 보편적인 수치 범위도 not found. 본 조사는 부정적 조건과 반례를 보여주며 실제 TAKT 실측이나 독립 제3자 재현을 대신하지 않는다.
- 기존 보고서를 반복하지 않기 위해 새로운 원저로 Apley & Shi의 Tables 3–4, Gandy & Kvaløy의 조건부 성능, Apley & Lee의 상대 강건성 및 Capizzi & Masarotto의 추정오차 보정을 중점 선택했다. 이 선택은 전 문헌의 체계적 검색 또는 메타분석이 아니다.
- 자체 시험의 6000 스트림, H=100, 목표 .10, 20샘플 지연창, $\phi$와 진폭 격자, 10샘플 램프 및 3샘플 펄스는 조사자가 선택한 가상 스트레스 조건이다. 제조현장의 확정 범위나 임계값이 아니다. 개별 기준별 다중 검증, 동시 경보 합성 및 정비 분기 실험은 구현 제안이며 실제 프로젝트 코드에는 적용하지 않았다.
- 외부 데이터의 원시 압축파일을 직접 실행하거나 데이터 무결성을 검사하지 않았다. 신규 결과 파일 외 프로젝트 코드/다른 연구 파일은 수정하지 않는다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 — 최종 권고·출처 매핑

| ID | TAKT/AMS에서 바꿀 사항 | 뒷받침하는 출처 URL |
|---|---|---|
| C01 | 상관 자체가 특별원인인지 먼저 반증; 상태·툴링·교정별 기준. 정상 확인 없이 백색화 금지. | https://asq.org/quality-resources/articles/charting-autocorrelated-data-guidelines-for-practitioners?id=5ad4d54e6a064805a890eaf85377911a ; https://doi.org/10.1080/07408179908969913 |
| C02 | 틱·취득·전달 시간을 분리하고 thinning을 짧은 고장에 별도 검증, 시간 단위 오경보 예산. | https://www.iso.org/standard/69641.html ; https://doi.org/10.1080/07408179908969913 |
| C03 | 고장 주입을 관측 step, 동역학 입력, 램프, 펄스 등으로 분리하고 잔차와 원수준·GLR을 경쟁시킨다. | https://doi.org/10.1080/07408179908969913 ; https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data |
| C04 | 모수·한계·템플릿을 함께 봉인, 양방향 AR 추정오차·분포 및 의존성 시험. 명목 한계 실패 시 기각. | https://doi.org/10.1198/004017003000000014 ; https://doi.org/10.1080/00224065.2008.11917747 ; https://doi.org/10.1080/07408179908969913 |
| C05 | 평균 ARL 대신 기준별 정상 위험 및 조건부 성능의 하위 분위수까지 판정, 상관을 반영한 보정. | https://doi.org/10.1002/sjos.12006 ; https://arxiv.org/abs/1111.4180 ; https://doi.org/10.1080/07408170802120059 |
| C06 | 제품·센서 상태 독립 참값과 기준 표준물 확보, 안정성을 정확도로 혼동 금지, 검사 정책 변화 시 분모 고정. | https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; https://itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm ; https://doi.org/10.1007/s00170-004-2011-0 |
| C07 | 어렵거나 미검출인 고장도 누락 금지, 외부 실험 장치의 여러 취득률과 라벨을 검증용으로 활용. | https://doi.org/10.24432/C5CW21 ; https://doi.org/10.3390/pr7070411 |
| C08 | 고장 적기 검출, 원인 식별, 참제품 개선, 정비 시간, 경제 이득을 별도 판정하고 자동 정비는 그 후 승인. | https://doi.org/10.1080/07408179908969913 ; https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; 실제 비용 계수 not found |
| C09 | 정상 교정·인과성·보류 시험을 통과한 차트만 채택, 기존 단순 차트도 공정한 기준으로 유지. | https://www.iso.org/standard/69641.html ; https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data ; https://doi.org/10.1080/07408179908969913 |
