---
id: X048-webgpt
question_id: X048
domain: quality-metrology-maintenance
source: webgpt
title: 측정 불확도와 합격 가드밴드
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #25 — 계측 오차가 있는 경계 제품의 합격 판정을 수율과 고객 위험 관점에서 일관되게 계산해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X048 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X048 연구 보고서 — 규격 경계에서 측정불확도를 반영한 적합성 판정: 합격·불합격·판정 유보

- 조사일: 2026-11-28
- 대상: TAKT 제조 시뮬레이터의 검사·계측·정비 모델과 독립 검증용 연구 라이브러리
- 연구 질문: 참값이 관측되지 않는 상황에서 측정값과 불확도를 이용해 제품을 어떻게 처분하고, 잘못된 합격 및 불합격의 위험을 어떻게 정량적으로 검증할 것인가?
- 방법: 일반 웹 검색으로 BIPM/JCGM, ILAC, ISO, Eurachem/CITAC, NIST 및 Sandia의 원문·공식 안내·공개 데이터·공개 코드 저장소를 확인. 자체 Python/SciPy 수치적분과 난수 모의실험을 수행했다. Deep Research는 사용하지 않았다.
- 표기: **확립** = 정의·수학적 관계·확인된 표준 내용; **관행/지침** = 해당 기관의 권고나 특정 규격의 적용 규칙; **조건부/논쟁 가능** = 모델·사전분포·비용·계약에 의존하는 선택; **제안** = TAKT 적용 설계; **자체 계산** = 이 연구에서 생성한 수치로서 문헌의 실험 관측치가 아님.
- 조사 가정: 우선 하나의 연속형 품질특성, 개별 제품 전수검사, 검사로 제품 특성이 변하지 않는 상황을 다룬다. 기본 예제는 상한 규격, 정규 공정 및 가산 정규 측정오차다. 양측 규격, 비정규 오차, 표본검사, 교정편향 및 정비 중 용량 손실은 확장한다. 계약 위험 한도나 실제 설비 불확도는 주어지지 않았으므로 아래 5%, 1% 등의 채택 예시는 실험용 가정이지 실제 공장 승인값이 아니다.

## 0. 요약 및 채택 결론

**채택 권고:** 제품의 물리 상태를 나타내는 참값 생성 모델, 검사기가 만들어 내는 관측 모델, 관측을 이용한 판정 정책, 독립 기준검사에 의한 검증 장부를 분리한다. 기본 판정 정책은 적합확률 p_c를 계산하여 소비자위험 한도를 만족하면 합격(A), 생산자위험 한도를 만족하는 부적합 근거가 있으면 불합격(R), 어느 쪽도 충족하지 못하면 유보(H)로 둔다. 유보품은 재검사·상위 정밀 검사·격리로 보낸다. 합격의 증거가 부족한 것과 부적합이 입증된 것은 다르다.

JCGM 106은 제품별 사후 위험과 모집단 전체의 공동 사건 위험을 구별한다. 그러므로 전체 검사수 대비 오합격, 합격품 대비 불량품, 실제 불량품 대비 통과율을 별도로 계산해야 한다. 해당 문서의 §6–9와 Eurachem 2021의 비이진 규칙이 이 설계의 근거다.
출처: https://doi.org/10.59161/JCGM106-2012 ; https://www.eurachem.org/index.php/publications/guides/uncertcompliance

이번 자체 시험에서는 동일한 100만 개 참값과 난수를 공유해 네 가지 정책을 비교했다. 참 적합률은 69.0607%였다. 단순 합격은 합격률 67.7976%, 전체 오합격 4.7769%, 합격품 중 불량 7.0458%였고, 올바른 정규 사전분포를 사용한 3상태 규칙은 합격률 45.2303%, 전체 오합격 0.3178%, 합격품 중 불량 0.7026%, 유보율 43.1514%였다. 단, 계측기가 -0.4 µm로 편향되었는데 모델이 이를 모르자 동일 정책의 전체 오합격은 2.1726%로 증가했고, 합격품 중 불량은 3.6292%로 증가했다. -0.8 µm에서는 합격품 중 불량이 10.2972%에 이르렀다. 모두 합성 실험이며 §7에 원리, 분모, 원수, 재현 코드를 수록한다.

**채택하지 않을 것:** 측정값의 규격 내부 여부만으로 자동 출하하는 규칙, 유보품을 무조건 합격 처리하는 규칙, 교정이탈 상태에서 이전 위험값을 계속 보증하는 규칙, 전체 평균 위험만 통과하고 경계 개별 위험을 숨기는 규칙, 높은 명목 수율만으로 검사를 개선했다고 판단하는 규칙. 이들은 사전에 합의한 위험의 종류와 한도를 만족한다는 증거가 있는 경우에만 예외적으로 허용한다.

## 1. 물리량, 측정 결과, 사전 정보와 처분의 경계

### 1.1 용어 및 데이터 소유권

| 기호 / 필드 | 뜻과 단위 | 판정 당시 이용 가능 여부 | 근거 |
|---|---|---|---|
| X 또는 x_i | 정의된 측정대상 특성의 참값; 예: µm, Ω, ng/g | 시뮬레이터 평가자만 열람. 실제 생산에서는 일반적으로 직접 알 수 없음 | https://jcgm.bipm.org/vim/en/2.11.html |
| C | 참값 적합 집합, 예: [L,H], 또는 (-∞,H] | 규격 문서로부터 알려짐 | https://doi.org/10.59161/JCGM106-2012 |
| L,H | 하한·상한 규격. X와 같은 단위 | 알려짐; 개정번호 포함 | https://doi.org/10.59161/JCGM106-2012 |
| Z | 원시 기기 지시값; 해당 센서 단위 또는 변환 전 값 | 알려짐 | https://jcgm.bipm.org/vim/en/2.39.html |
| M=m | 교정과 보정을 적용한 측정값; X와 같은 단위 | 알려짐 | https://jcgm.bipm.org/vim/en/2.10.html |
| I | 판정 시점까지 확보된 정보: m, 교정 이력, 환경, 불확도, 검사법, 승인된 사전분포 등 | 알려짐; 미래 정보 금지 | https://jcgm.bipm.org/vim/en/2.9.html ; https://doi.org/10.59161/JCGM106-2012 |
| u_m | 조건부 측정 시스템 표준편차/표준불확도; X와 같은 단위 | 교정과 측정모델에서 추정 | https://doi.org/10.59161/JCGM106-2012 |
| y,u | I에 따른 X의 추정값과 표준불확도; X와 같은 단위 | 계산 가능 | https://jcgm.bipm.org/vim/en/2.26.html |
| U=ku | 확장불확도; k 무차원, U는 X와 같은 단위 | 계산 가능, k와 포함확률 및 분포 필요 | https://doi.org/10.59161/JCGM106-2012 |
| x_ref,u_ref | 독립 참조값과 참조 측정의 표준불확도 | 검증용. 운영 중 실제 상위 검사로 얻는 경우에만 그 이후 판정에 사용 | https://jcgm.bipm.org/vim/en/5.18.html |
| D | 판정 A/R/H 및 후속 처분 | 정책 출력 | https://www.eurachem.org/index.php/publications/guides/uncertcompliance |

VIM(JCGM 200:2012, International Vocabulary of Metrology)의 참값은 측정량 정의와 일치하는 값이며, 정의불확도가 충분히 작은 경우에 단일 참값으로 근사할 수 있다. 측정오차는 측정값과 참조값의 차이고 불확도는 사용 정보에 기반한 값의 분산 정도다. 참조값도 불확도를 가질 수 있다. 출처: https://jcgm.bipm.org/vim/en/2.11.html ; https://jcgm.bipm.org/vim/en/2.16.html ; https://jcgm.bipm.org/vim/en/2.26.html ; https://jcgm.bipm.org/vim/en/5.18.html

**제안:** 모델에서 참 적합 상태는 T_i=1{x_i∈C}로 고정하고, 운영자가 보는 값은 m_i 및 I_i에 한정한다. 판정 함수 D=δ(I)는 x_i, 나중에 확인된 x_ref, 주입 결함 ID 또는 미래 교정 정보를 읽을 수 없어야 한다. 실제 기준계측과 비교할 때 x_ref±u_ref를 무오차 정답으로 취급하지 않는다. 참조 불확도가 경계까지 닿는 경우 기준 라벨도 유보하거나 그 확률을 포함하여 채점한다. 근거: https://jcgm.bipm.org/vim/en/2.41.html ; https://doi.org/10.59161/JCGM106-2012

### 1.2 제품 변동과 검사기 변동을 분리하는 최소 모형

제안 모델:

$$
X_i=\mu_{\ell,t}+\eta_i,\quad \eta_i\sim g_{\ell,t}
$$

$$
M_{ij}=X_i+b_g(t)+a_{operator}+c_{environment}+\epsilon_{ij}
$$

여기서 μ는 로트·시각별 공정 중심, η는 개별품 물리 변동, b_g는 검사기 g의 잔여 편향 또는 드리프트, a와 c는 작업자·환경 영향, ε는 반복 측정오차다. 모두 해당 품질특성 단위다. 반복오차를 평균 0, 표준편차 σ_r로 놓는 것은 출발 가정이고 교정으로 알려진 편향을 먼저 보정한다. 장비 해상도는 별도 반올림 함수 Q_Δ로 구현하고, 검출한계나 포화는 censoring 모델로 기록한다.

독립·가산·동일분산 조건에서 Var(M)=Var(X)+Var(E). 상관이 있는 경우 공분산항 2Cov(X,E)를 포함한다. 따라서 검사 결과의 히스토그램만으로 두 변동원을 분리하지 않는다. 동일 제품 반복검사와 독립 기준품 교차검사를 통해 식별한다. 측정불확도 평가의 일반 전파식(1차 선형화):

$$
u_c^2(y)=\sum_j c_j^2u^2(q_j)+2\sum_{j<k}c_jc_k\,\operatorname{Cov}(q_j,q_k),\qquad c_j=\frac{\partial f}{\partial q_j}.
$$

q_j는 측정모델 입력(온도, 표준값, 보정계수 등), c_j는 감도계수, u_c는 출력과 동일 단위다. 강한 비선형, 비대칭, 혼합분포에서는 선형화 대신 확률분포 전파 및 수치적분/Monte Carlo를 사용한다. 이 측정모델 전파와 아래 §7의 생산·판정 모집단 Monte Carlo는 서로 다른 층이다.
출처: JCGM 100:2008, GUM; JCGM 101:2008, GUM Supplement 1; JCGM GUM-6:2020, Developing and using measurement models. 공식 목록 및 DOI: https://www.bipm.org/en/web/guest/publications/guides ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM101-2008 ; https://doi.org/10.59161/JCGMGUM-6-2020

NIST의 C. M. Croarkin (2003), NIST/SEMATECH Engineering Statistics Handbook, Chapter 2는 생산 계측기의 반복성·재현성·안정성·편향 및 교정의 분석을 제공한다. Theodore D. Doiron (2016), Cal Lab: International Journal of Metrology, “Dimensional Measurement Uncertainty from Data. Part 2: Uncertainty R&R”는 통상의 GR&R 값이 전체 교정불확도와 같지 않음을 지적하고 추가 변동원 포함을 제안한다. **관행/주의:** 반복 표준편차만을 u로 쓰지 않는다.
출처: https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.nist.gov/publications/dimensional-measurement-uncertainty-data-part-2-uncertainty-rr

## 2. JCGM 적합확률과 위험: 분모를 명시하는 수학

### 2.1 사후 적합확률 (확립)

JCGM 106:2012 §6–7, §9, Annex A의 체계를 우리 기호로 재표현한다. 참값의 사전밀도 g_0(x), 참값이 x일 때 측정결과 m의 조건부 밀도 h(m|x), 사후밀도 g(x|m)를 사용한다. 연속형 밀도의 단위는 해당 물리 단위의 역수다.

$$
g(x|m)=\frac{h(m|x)g_0(x)}{\int h(m|v)g_0(v)\,dv},\quad
p_c(m)=\Pr(X\in C|I)=\int_C g(x|I)\,dx.
$$

상한만 존재하면 C=(-∞,H]이고, p_c=F_{X|I}(H). 양측 규격이면 p_c=F(H)-F(L^-)이다. F는 사후 누적분포다. 연속분포에서 p_c=F(H)-F(L)이며, 이산·반올림·경계에 점질량이 있는 경우 포함 부등호를 계약으로 지정한다. 출처: https://doi.org/10.59161/JCGM106-2012

정규 사후분포 X|I∼N(y,u²)인 경우, Φ는 표준정규 CDF, φ는 PDF:

$$
p_c=\Phi((H-y)/u)-\Phi((L-y)/u),\quad
q_L=\Phi((L-y)/u),\quad
q_H=1-\Phi((H-y)/u),\quad
p_c+q_L+q_H=1 .
$$

상한만 있는 경우 q_L=0. u=0인 이상적 모델은 C의 지시함수로 처리하며, 정보 부족·교정불명 상태를 u=0으로 대체해서는 안 된다.

정규 사전과 측정모델의 결합:

$$
X\sim N(\mu_0,\sigma_0^2),\quad M|X=x\sim N(x+b,s^2)
$$

$$
v=(\sigma_0^{-2}+s^{-2})^{-1},\quad
y=v\left(\frac{\mu_0}{\sigma_0^2}+\frac{m-b}{s^2}\right),\quad u=\sqrt v .
$$

σ_0는 참 공정 변동, s는 조건부 측정오차의 표준편차, b는 알려진 편향(단위 모두 X와 동일), v는 사후분산이다. b가 불확실하면 단순 상수 보정이 아니라 그 분포와 상관성을 적분한다. g_0가 충분히 넓고 국소적으로 평탄하면 y≈m-b,u≈s. 공정과 검사기를 합친 관측 분산을 u로 넣는 것은 다른 모형이다. 출처: JCGM 106 Annex A.4, https://doi.org/10.59161/JCGM106-2012

### 2.2 위험의 정의: 서로 바꿔 쓸 수 없는 여섯 지표

JCGM 106 §9.3–9.5에서 특정 결과의 소비자위험은 합격시 1-p_c, 생산자위험은 불합격시 p_c이다. 전체 위험은 무작위 생산품이 실제 부적합인데 합격하는 공동 사건, 또는 실제 적합인데 불합격하는 공동 사건이다. 3상태의 경우 JCGM 이진 규칙을 A,R,H의 서로소 집합으로 확장하여 아래처럼 정의한다. 출처: https://doi.org/10.59161/JCGM106-2012

$$
R_C^*(m)=1-p_c(m)\quad (D=A),\qquad R_P^*(m)=p_c(m)\quad(D=R)
$$

$$
R_C=\Pr(X\notin C,D=A)=\int_{C^c}\int_A g_0(x)h(m|x)\,dm\,dx
$$

$$
R_P=\Pr(X\in C,D=R)=\int_C\int_R g_0(x)h(m|x)\,dm\,dx
$$

이진 정책에서는 R=A^c이나 3상태에서는 R≠A^c, A^c=R∪H이다. 모집단 N개가 있고, 실제 적합 N_C개, 부적합 N_B개, A/R/H 각각 N_A,N_R,N_H개, FA=실제 부적합인데 A, FR=실제 적합인데 R이라 하자.

| 지표 | 확률/표본 계산 | 분모 | 해석 |
|---|---|---|---|
| 특정 소비자위험 | 1-p_c(m) | 해당 관측의 사후 PDF 전체 | 이 제품 합격이 틀릴 위험 |
| 특정 생산자위험 | p_c(m) | 해당 관측의 사후 PDF 전체 | 이 제품 불합격이 틀릴 위험 |
| 전체 소비자위험 R_C | FA/N | 평가 대상 전체 검사품 | JCGM global consumer risk |
| 전체 생산자위험 R_P | FR/N | 평가 대상 전체 검사품 | JCGM global producer risk |
| 출하 오염률(conditional false accept) | FA/N_A = R_C/Pr(A) | 합격품 | 합격품 중 실제 부적합; 실제 출하 장부는 A 대신 최종 출하 사건 S |
| 불량 통과율(conditional on true bad) | FA/N_B | 실제 부적합품 | 부적합 검출 성능의 보수 지표 |
| 양품 오폐기율 | FR/N_C | 실제 적합품 | 진짜 양품 중 확정 불합격 |
| 참 적합률 | N_C/N | 검사 전 생산품 | 실제 공정품질 |
| 겉보기 합격률 | N_A/N | 검사품 | 검사 규칙에 의해 변함 |
| 양품 합격률 | (N_A-FA)/N | 검사품 | 올바르게 합격한 제품의 산출 |
| 유보율 | N_H/N | 검사품 | 추가 확인 및 WIP 부담 |

분모가 0이면 undefined로 보고하고 0%로 기록하지 않는다. 위 수식의 확장 및 표본추정은 JCGM 정의에서 유도했다. 출처: https://doi.org/10.59161/JCGM106-2012 ; Sandia Suncal의 conditional PFA 구현 관련 공식 릴리스 기록 https://github.com/sandialabs/suncal/releases

다른 문헌이나 표본검사 계획의 consumer/producer risk는 불량률이 정해진 로트에 대한 합격·불합격 확률을 뜻할 수 있다. 여기서는 JCGM 106 정의를 기본으로 하되 모든 보고서에 사건과 분모를 쓰고 용어만으로 비교하지 않는다. 표본검사를 별도 확장할 때 개별품 위험과 로트 합격 위험을 별개 계약으로 정한다. 출처: https://doi.org/10.59161/JCGM106-2012 ; https://www.eurachem.org/index.php/publications/guides/uncertcompliance

### 2.3 세 가지 확률의 관계 및 계약

**확립(수학):** 실제 조건부 분포가 올바르고 모든 합격품에 대해 q(m)≤α_C이면

$$
\Pr(X\notin C|A)=E[q(M)|A]\le\alpha_C,\qquad R_C\le\alpha_C\Pr(A)\le\alpha_C .
$$

역방향은 성립하지 않는다. 전체 R_C가 작은 경우에도 경계 부근의 특정 위험은 클 수 있다. 예를 들어 거의 모든 생산품이 양품이면 전체 오합격 사건 자체가 드물지만 특정 경계 측정의 위험이 반드시 작은 것은 아니다. 가정 분포가 틀리면 위 보장도 실패할 수 있다. 출처: https://doi.org/10.59161/JCGM106-2012 (§9; 식 17–18), 위 부등식은 전기대값 법칙에 따른 자체 유도.

**제안:** 계약에 α_C^* (개별 합격), α_P^* (개별 확정불합격), α_G (전체 오합격), α_ship (실제 출하품 중 부적합), 적용 모집단·기간·분포·교정 조건·검증 신뢰수준을 명시한다. 특정 위험과 고정된 참값의 반복검사 위험도 구별한다.

$$
a(x)=\Pr(D=A|X=x)=\int_A h(m|x)\,dm,\quad r(x)=\Pr(D=R|X=x).
$$

a(x)는 검사기의 운영특성(OC)이다. 불량 경계 x>H에서 a(x)를 제한하는 계약은 p_c(m) 계약과 다르다. 특히 공정 사전분포를 반영한 사후 규칙은 두 계약을 동시에 자동 보장하지 않는다. 이 차이를 §7.4에서 직접 검증한다.
출처: https://doi.org/10.59161/JCGM106-2012

## 3. 판정 규칙과 가드밴드

### 3.1 기본 3상태 규칙 (제안)

$$
\delta(I)=
\begin{cases}
A & p_c(I)\ge 1-\alpha_C^*,\ \text{calibration valid}\\
R & p_c(I)\le \alpha_P^*,\ \text{calibration valid}\\
H & \text{otherwise}.
\end{cases}
$$

두 한도의 합이 1 미만이어야 두 확정 상태가 겹치지 않는다. 기본 테스트는 α_C^*=α_P^*=0.05. 안전·거래·규격 계약이 요구하는 다른 값으로 대체한다. R은 단순한 출하 차단과 구분되는 확정 부적합 판정이다. 양측 규격에서 ISO GPS 방식으로 부적합 방향까지 입증해야 한다면 R 조건을 max(q_L,q_H)≥1-α_P^*로 바꾼다. p_c≤α_P^*와 이 조건은 일반적으로 같지 않으므로 별도 rule_id로 둔다. ISO 14253-1:2017 공개 정의 §3.4–3.7 및 uncertainty zone §3.12에서 개별 꼬리와 양측 적합확률을 구분한다.
출처: https://www.iso.org/standard/70137.html ; https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/iso-14253-1-2017-en.html ; https://www.eurachem.org/index.php/publications/guides/uncertcompliance

H 상태는 다음 중 계약에 정의된 조치를 취한다: 독립 정밀검사, 반복검사 후 전체 데이터 결합, 교정 상태 확인, 격리, 고객 승인 또는 재작업. 판정 유보는 합격이 아니며 납기 때문에 자동 합격으로 바뀌지 않는다. 재검사 정책이 수율·위험에 미치는 효과는 처음부터 순차정책 전체를 평가해야 한다. 근거: Eurachem 2021 §7의 반복측정·이상값 절차 문서화 권고 및 ILAC의 비이진 판정. https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf ; https://ilac.org/publications-and-resources/ilac-guidance-series/

### 3.2 단측 정규·평탄 사전인 경우의 가드밴드

상한 H, y=m, 일정 u인 경우, z_p=Φ^{-1}(p), U=ku. 합격한계 A_U=H-w_A, 확정불합격한계 R_U=H+w_R.

$$
w_A=z_{1-\alpha_C^*}u,\quad
w_R=z_{1-\alpha_P^*}u,\quad
w_A=rU,\quad r=z_{1-\alpha_C^*}/k.
$$

A: y≤A_U, R: y≥R_U, H: 중간. 하한에서는 부등호를 반대로 하여 A:y≥L+w_A, R:y≤L-w_R이다. 이진 규칙은 A 이외를 전부 R로 처리하므로 확정불합격 증거를 별도로 요구하는 3상태와 다르다.

JCGM 106 §8은 단순 합격 w=0, 엄격 합격 w>0(수용한계를 규격 안으로), 엄격 불합격 w<0(이진 수용한계를 규격 밖으로)을 설명한다. ILAC G8:09/2019 §4 및 §5 Table 1은 이러한 규칙을 고객 요구에 맞춰 제시한다.
출처: https://doi.org/10.59161/JCGM106-2012 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ ; 원문 사본 https://www.isobudgets.com/wp-content/uploads/2021/12/ILAC-G8-09-2019-Guidelines-on-Decision-Rules-and_Statements-of-Conformity.pdf

| 단측 규칙, 정규 사후, U=2u | w/u | 수용 경계의 명목 q=1-Φ(w/u) | 해석 |
|---|---:|---:|---|
| 단순 합격 | 0 | 50% | 경계에서 위험을 절반씩 공유하는 형태 |
| 95% 적합 확률 | 1.644854 | 5% | w≈0.82243U; ILAC 표의 0.83U 근사 |
| w=U | 2 | 2.275013% | ILAC 표의 2.5% 이하, k=2라는 조건 |
| w=1.5U | 3 | 0.134990% | ILAC 표의 0.16% 이하 |
| w=3U | 6 | 약 0.0009866 ppm | ILAC 표는 1 ppm 미만으로 표현 |
| 엄격 불합격 (이진 A=H+U) | -2 | 수용경계에서 97.724987% | 대신 그 경계에서 잘못된 확정불합격 위험 약 2.275% |

표의 정확한 수치는 정규 CDF로 자체 계산했다. 표의 단측·정규 전제를 제거하면 숫자는 그대로 적용되지 않는다. 95% 양측 포함구간의 k≈1.96과 단측 95% 분위수 1.644854도 다르다. 출처: ILAC G8:09/2019 Table 1, https://www.isobudgets.com/wp-content/uploads/2021/12/ILAC-G8-09-2019-Guidelines-on-Decision-Rules-and_Statements-of-Conformity.pdf ; JCGM 106 §7–8, https://doi.org/10.59161/JCGM106-2012

### 3.3 양측·다중 규격, 비정규 분포, 좁은 규격의 실패

두 규격 경계가 모두 존재하면 정확한 적합확률은 두 꼬리를 모두 제외해야 한다. 각각 5% 꼬리 기준을 쓴다고 합계도 5%가 되는 것은 아니다. 정규 대칭 사후분포와 고정 u에서는 규격 중앙에서의 최대 적합확률:

$$
p_{c,\max}=2\Phi\left(\frac{H-L}{2u}\right)-1 .
$$

따라서 α_C^*=5%라면 폭 H-L<2Φ^{-1}(0.975)u≈3.91993u인 경우 중앙에서도 95% 합격 조건을 만족할 수 없다. 예를 들어 폭 3.5u에서는 중앙 p_c≈91.9882%다. 양쪽에 각각 1.644854u를 빼는 단순 계산은 수용구간을 만들지만 실제 목표 위험을 위반한다. 폭 4u, 양쪽 w=2u인 경우 중앙의 합계 꼬리 위험은 약 4.55%이지 2.275%가 아니다. 따라서 양측에서는 정확 적분 또는 양 꼬리 α_L+α_H≤α_C^*의 보수적 배분을 사용한다.
출처: JCGM 106 §7.4, §7.7, https://doi.org/10.59161/JCGM106-2012 ; 위 숫자는 정규 CDF 자체 계산.

다중 품질특성 전부 충족이 필요할 때 p_c=P(∩_j C_j|I). 독립을 입증한 때만 ∏p_{c,j}를 사용하며, 보수적인 위험 할당은 Σα_j≤α_total이다. 한 측정기 교정 편향이나 환경을 공유하는 특성은 상관이 생길 수 있다. 합격품 전반에서 각 특성의 목표만 만족시켜도 제품 단위 목표를 초과할 수 있다. 출처: JCGM 102:2011 다중 출력 가이드 https://doi.org/10.59161/JCGM102-2011 ; JCGM 106의 확률 정의 https://doi.org/10.59161/JCGM106-2012 ; 결합 및 합집합 부등식은 자체 확장.

측정모델이 정규가 아니면 실제 사후 CDF를 사용한다. 자유도 ν가 작고 Student t 분포를 사용하는 경우 z 대신 t 분위수, 로그정규에서는 로그 공간의 분위수와 원단위 역변환, 이분산에서는 m 또는 x에 따른 u 및 적분, 해상도/포화/검출한계는 해당 관측의 확률질량을 사용한다. u의 추정오차나 드리프트를 무시한 단일 가드밴드는 일반적인 위험 보증이 아니다. 출처: Williams & Magnusson 편, Eurachem/CITAC (2021) Annex A–B, https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf ; JCGM 101 https://doi.org/10.59161/JCGM101-2008

### 3.4 공개 표준·지침 비교: 강제 규칙과 설계 선택의 구분

| 문서, 발행기관/연도 | 확인한 내용 | TAKT 적용 판단 | 출처 |
|---|---|---|---|
| JCGM 106:2012, JCGM WG1 | 사후 적합확률, 수용구간, 가드밴드, 개별·전체 위험 및 예제 | 핵심 계산 표준; 단일 위험 한도를 모든 공정에 강제하지 않음 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM106-2012 |
| ILAC G8:09/2019, ILAC | 단순/가드밴드 이진 판정 및 비이진 판정, Table 1 위험 예시, 계약·보고 | conditional pass/fail 모두 내부 H로 매핑하되 외부 보고 원래 상태 유지 | https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.isobudgets.com/wp-content/uploads/2021/12/ILAC-G8-09-2019-Guidelines-on-Decision-Rules-and_Statements-of-Conformity.pdf |
| ISO/IEC 17025:2017, ISO/IEC | 시험·교정기관 역량 표준. ILAC G8 §2가 7.1.3, 7.8.6 관련 합의·위험·판정 규칙 문서화를 설명 | 검사 서비스 계약 기록으로 활용; 시뮬레이터 자체가 인정기관이라는 주장 아님 | https://www.iso.org/standard/17025 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ |
| ISO 14253-1:2017, ISO/TC 213, 제3판 | GPS 작업물 및 계측기 규격 적합·부적합의 규칙. 공개 서문에서 이전 k=2 기본에서 적합확률 95% 기본으로 변경 확인; 공개 정의에서 uncertainty zone 확인 | 기하 치수 분야에 적용할 경우 별도 GPS 프로필. 전체 규범 조항의 공개 전문은 not found; 규범 적합 인증 전 정식 본문 확인 | https://www.iso.org/standard/70137.html ; https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/iso-14253-1-2017-en.html |
| Eurachem/CITAC 2021, A. Williams 및 B. Magnusson (eds.), 2nd ed., ISBN 978-0-948926-38-9 | 적합성 평가에서 불확도, 단순·엄격 합격/불합격, 유보, 정규/t/로그정규 예제 | 분석화학·재료시험 등의 유연한 판정 모형 | https://www.eurachem.org/index.php/publications/guides/uncertcompliance |
| S. D. Phillips, M. Krystek (2014), Technisches Messen 81(5) | 검사 결정의 경제성과 오합격·오불합격 비용의 균형을 강조 | 비용 최적화는 계약 위험의 제약 하에 수행. 저자 공식 초록 확인; 전문 확인은 not found | https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis |
| M. Dobbert (2008), NCSLI Measure 3(4), 44–48, DOI 10.1080/19315775.2008.11721446; 2008 NCSL International Workshop and Symposium 저자 자료 | 교정 대상의 사전 적합확률 정보가 제한될 때 가드밴드 전략 | 교정과 제품검사 위험의 분모를 혼동하지 말 것. Z540.3의 요구는 해당 계약의 문맥에 한정 | https://doi.org/10.1080/19315775.2008.11721446 ; https://ncsli.org/page/mj2008 ; https://keysight.zinfi.net/concierge/OEMs/keysight/wwwcontent/Syndication/pdf/MeasurementFundamentasKR/5991-1267.pdf |

ILAC의 4단계 비이진 규칙에서 상한 측정 y의 구역은 y≤H-w (Pass), H-w<y≤H (Conditional Pass), H<y<H+w (Conditional Fail), y≥H+w (Fail)로 해석할 수 있다. 실제 경계의 등호 및 반올림은 계약에 따라 고정한다. Conditional Pass를 내부 출하 승인으로 처리하면 원래 가드밴드의 개별 소비자위험 제한이 사라질 수 있다. JCGM의 이전 ISO 예시와 2017 GPS 판본의 차이도 구분한다.
출처: https://www.isobudgets.com/wp-content/uploads/2021/12/ILAC-G8-09-2019-Guidelines-on-Decision-Rules-and_Statements-of-Conformity.pdf (§4.2, Appendix B) ; https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/iso-14253-1-2017-en.html

## 4. 문헌의 정량 예제와 재현 조건

아래는 문헌이 제시한 교육용 계산 예제 또는 지침이며, 특정 반도체 공정 장비의 실측 계수가 아니다. 공개된 설명에서 확인되지 않는 센서 모델명, 교정증명서 ID, 원시 관측 행은 not found라고 구분한다.

### 4.1 JCGM 106 §9.5.3.2: 정밀 저항 생산

공정 참값을 N(1500 Ω,0.12² Ω²)로 두며, 규격 1499.8–1500.2 Ω. 고정밀 기준 저항계로 공정 산포를 조사했다고 가정한 예다. 생산용 고속 교정 저항계의 h(m|x)=N(x,0.04² Ω²), 교정불확도가 포함되었다. 수용한계 1499.82–1500.18 Ω, w=0.02 Ω=0.25U (이 예의 U=2u_m=0.08 Ω). 문헌의 적합률 약 90%, 전체 R_C≈1%, R_P≈7%. 출처: https://doi.org/10.59161/JCGM106-2012 (pp.27–28, 식 21, Annex A.15–17)

**자체 재현:** 위 가정을 그대로 수치적분하면 참 적합률 약 90.442%, 적합·합격 83.5393%, R_C≈0.987829%, R_P≈6.9026%, 합격률 84.5271%, 합격품 중 불량≈1.169%. 이 예에서 1%는 전체 생산품 분모의 근사치이며 1%의 개별 또는 출하품 위험 보증이 아니다. Seed 48027, N=1,000,000의 실제 자체 모의실험 결과: 참 적합 904,536개, 합격 845,687개, FA=9,980, FR=68,829; 전체 위험 0.9980%, 6.8829%. 계산 코드는 §7.5. 원시 기준계측과 실제 제품별 판정 라벨: not found.

### 4.2 JCGM 106 §9.5.4: 볼베어링 생산

반경방향 운동오차 X≥0, 상한 2 µm. 고정밀 기준장비 표본을 평균 1 µm, 표준편차 0.5 µm로 기술한 예제. 사전분포 Gamma(shape=4,rate=4 µm^-1), 생산검사 h(m|x)=N(x,0.25² µm²). 문헌은 수치적분을 이용해 R_C≈0.1% 목표에 r≈0.65, w≈0.325 µm, A≈1.675 µm(문헌 표시 약 1.7 µm), R_P≈7.5%를 제시한다. 가드밴드 계산에서 A를 표시용 반올림 값으로 저장하면 위험이 달라질 수 있으므로 원래 수치 및 적분 검증을 저장한다. JCGM의 이 예에서는 수용구간 하한 0 및 상한 A를 사용하며 음수 측정 처리 역시 실제 적용 전에 명시해야 한다. R_P는 §9.5의 전체 생산품 분모로 해석한다. 문헌 설명의 ‘fail inspection’ 표현과 무관하게 정의식이 분모의 기준이다. 원시 표본, 실제 보정증명서: not found.
출처: https://doi.org/10.59161/JCGM106-2012 (pp.28–32, 식 22–24 및 Fig.15–16)

### 4.3 Eurachem/CITAC 2021 Annex B: 정규, Student t, 로그정규

| 예제 | 측정량·규격 및 측정불확도 | 계산 및 판정 | 조건/주의 |
|---|---|---|---|
| 1, 스테인리스강 Ni | 16.0–18.0 mass % Ni, U=0.2 % Ni, k=2, u=0.1 % Ni(샘플링+분석 포함), m=16.1 % Ni | 정규, 단측 95% 분위수 1.64, w≈0.17 % Ni; 문헌의 한 자리 반올림 합격구간 16.2–17.8% Ni. 엄격 합격 정책에서는 불합격, 단순 합격이면 합격 | 이진 수용 규칙의 결과이며 확정 부적합 입증과 구분. 두 꼬리 합계 검증 |
| 2, 분석물 농도 | 상한 200 ng/g, u=2.2 ng/g, ν=8, m=203.7 ng/g | t_{0.95,8}≈1.86, w≈4.1 ng/g, 엄격 불합격 방식의 이진 수용한계 204.1 ng/g이므로 수용 | 생산자위험 보호 목적. 소비자 보호 합격으로 해석하면 안 됨 |
| 3, 금지물질 분석 | 상한 2 ng/g, 상대 u_rel=0.35, m=3.3 ng/g | 로그정규 근사, exp(1.64×0.35)≈1.78, 엄격 불합격 수용한계≈3.6 ng/g; 정규 근사이면 약 3.2 ng/g로 판정이 뒤집힘 | 분포 가정 자체가 정책 결과를 결정할 수 있음 |

출처(세 행 모두): A. Williams & B. Magnusson (eds.), Eurachem/CITAC, 2021, Annex B examples 1–3, https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf ; https://www.eurachem.org/index.php/publications/guides/uncertcompliance

### 4.4 교정 상태와 사전분포: 무엇이 확립이고 무엇이 조건부인가

- **확립:** 동일 규칙에서도 분포와 측정 시스템이 바뀌면 위험이 바뀐다. 전체 위험은 g_0와 h의 공동분포에 의존한다. 적합확률은 사용 정보로 조건화된다. https://doi.org/10.59161/JCGM106-2012
- **관행:** ILAC 표에서 제시되는 w=U 또는 w≈0.83U 등은 특정 정규·단측 조건의 예제다. https://www.isobudgets.com/wp-content/uploads/2021/12/ILAC-G8-09-2019-Guidelines-on-Decision-Rules-and_Statements-of-Conformity.pdf
- **조건부/논쟁 가능:** 공정의 사전 적합률을 사용하는 것이 유리하더라도, 공정이 이동하거나 기준검사가 대표적이지 않다면 낡은 prior는 위험을 과소평가할 수 있다. Dobbert (2008)는 교정의 사전 적합률 추정에 어려움이 있음을 설명한다. https://doi.org/10.1080/19315775.2008.11721446 ; https://keysight.zinfi.net/concierge/OEMs/keysight/wwwcontent/Syndication/pdf/MeasurementFundamentasKR/5991-1267.pdf
- **확립/관행:** 교정은 기준과 지시값의 관계를 설정하는 것이고 조정과 동일하지 않다. 추적성은 불확도를 포함한 문서화된 교정 사슬을 요구한다. 교정 직후 잔여 편향이 정확히 0이라고 가정하지 않는다. https://jcgm.bipm.org/vim/en/2.39.html ; https://jcgm.bipm.org/vim/en/2.41.html
- 실제 TAKT 장비의 센서별 오차분포, 온도 영향계수, 드리프트 속도, 정비 후 효과크기 및 품질특성별 고객 위험계약의 공통 공개 수치: **not found**. 위 문헌의 교육용 수치를 장비별 공정 상수로 복사하지 않는다.

## 5. 비용과 정비 용량의 결합

### 5.1 기대 손실 (제안, JCGM 및 NIST 경제 논의의 수학적 구현)

Phillips & Krystek (2014), Technisches Messen 81(5)의 공식 NIST 초록은 판정 규칙 선택을 비용과 연결한다. JCGM 106 §9.5.4–9.5.6도 가드밴드와 개선된 검사기의 비용·편익을 논의한다. 아래 식은 해당 개념을 시뮬레이터에서 구현하기 위한 자체 정식화이지 문헌의 특정 비용계수 인용이 아니다.
출처: https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis ; https://doi.org/10.59161/JCGM106-2012

C_FA=잘못 출하한 부적합품의 기대 추가 비용, C_FR=양품 오폐기·오재작업 비용, c_A,c_R=각 처분 기본비용, 모두 원/개 또는 통일된 cost units/개. q=p_c.

$$
L_A(I)=c_A+C_{FA}(1-q),\qquad L_R(I)=c_R+C_{FR}q
$$

c_A=c_R=0이면, 이진 무제약 기대손실 최소합격 조건은

$$
q\ge \frac{C_{FA}}{C_{FA}+C_{FR}} .
$$

이 비용 문턱이 계약의 q≥1-α_C^*보다 낮다면 계약을 우선한다. 예: 자체 가정 C_FA=19, C_FR=1이면 비용 문턱 0.95, C_FA=9이면 0.90. 후자는 5% 개별 위험 계약을 만족시키지 않는다. 이 숫자는 실제 보상금이 아니라 계산 검사용 가정이다.

유보 시 상위 검사 결과 M'을 얻는다면

$$
L_H(I)=c_{retest}+c_{delay}(I)+E\left[\min_{d\in\mathcal D_{\mathrm{allowed}}(I,M')}L_d(I,M')\mid I\right].
$$

c_retest는 재검사 비용/개, c_delay는 보관·대기·납기 비용/개, 허용 행동 집합은 소비자위험 계약 및 검사 유효성을 만족하는 행동만 포함한다. 반복은 최대 횟수·기한·종료 정책을 명시해야 한다. 확정 부적합이 아니어도 격리/폐기를 경제적으로 선택하는 경우 판정 상태 H와 처분 scrap을 별도 필드로 남긴다.

모집단의 기대 비용(단위 비용이 일정할 때):

$$
E[C_{decision}]=N(C_{FA}R_C+C_{FR}R_P+c_H P(H)+c_A P(A)+c_R P(R)).
$$

유보의 후속 실제 처분까지 비용을 계산한 경우 c_H를 같은 비용의 중복항으로 또 더하지 않는다. C_FA가 안전 문제처럼 비용으로 환원하기 어려운 경우 위험 한도를 하드 제약으로 유지한다.

### 5.2 정비와 검사기의 가동 용량 (시뮬레이터 제안)

장비 정비는 물리 상태 전이와 검사기 상태 전이를 구별한다.

$$
b_g(t^+)=b_{\mathrm{after}}+\xi_b,\quad
s_g(t^+)=s_{\mathrm{after}},\quad
m_{ij}(t)=x_i+b_g(t)+\epsilon_{ij}.
$$

정비로 실제 생산 공정이 개선되는 경우에는 별도로 μ_{ℓ,t}, σ_{ℓ,t}가 바뀐다. 정비 조치의 효과를 무조건 0 편향 또는 불량 제거로 모델링하지 않고, 독립 기준 측정과 전·후 교정 결과로 검증한다. 근거: NIST 측정 통제 및 drift, https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc453.htm ; https://itl.nist.gov/div898/handbook/mpc/section2/mpc224.htm

한 장비의 유한 기간 T_run(초)에서 제안하는 시간 장부:

$$
T_{\rm available}=T_{\rm scheduled}-T_{\rm maint}-T_{\rm other\,down}
$$

$$
N_{\rm inspect}\,t_{\rm inspect}+\sum_{i\in H} t_{{\rm re},i}\le T_{\rm available}
$$

이는 단일 자원, 비중복 상태, 동일 검사기에서 초기 검사와 재검사가 경쟁한다는 가정의 용량 부등식이다. 다중 검사기라면 각각의 상태와 큐를 시뮬레이션한다. 검사와 정비의 겹치는 정지를 중복 차감하지 않는다. 예제 가정 T_scheduled=3600 s, T_maint=600 s, 초기 검사 10 s/개, 다른 정지 없음이면 이론상 최대 초기 검사 300개, 정비가 없으면 360개이며 재검사는 이 용량을 추가 소비한다. 이 값들은 문헌 측정치가 아니다.

$$
C_{\rm total}=C_{\rm inspection}+C_{\rm reference}+C_{\rm maintenance}+C_{\rm lost\,capacity}+C_{\rm disposition}+C_{\rm customer}+C_{\rm delay}.
$$

실제 엔진이 정지 시간에 따른 생산량·미납·비용을 이미 계산한다면 같은 손실을 C_lost_capacity로 중복 차감하지 않는다. 최적화는 min E[C_total] subject to 합의된 위험 한도, 자원 제약, 출하 조건, 납기/보류 제한을 만족하는 정책을 고른다. 정비 전·후 동일 제품/기준품 비교와 같은 참값·공통 난수를 사용한 정책 팔을 만든다. 생산량, 최종 양품 출하, 오합격, 오불합격, 유보 WIP, 정비시간, 대기시간 및 기간 종료 미처리량을 함께 본다.
문헌 근거: 비용·위험의 균형 https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis ; 검사 불확도 개선의 경제성 https://doi.org/10.59161/JCGM106-2012 ; 시간·용량 식 및 엔진 연동은 자체 제안.

## 6. 공개 원문, 데이터 및 오픈 구현

### 6.1 JCGM 공식 가이드와 원문 접근성

| 자료 | 접근 및 용도 |
|---|---|
| BIPM JCGM 공식 가이드 목록 | https://www.bipm.org/en/web/guest/publications/guides — 열람 성공. JCGM 100, 101, 102, 106, GUM-6, VIM 등을 찾을 수 있음 |
| JCGM 106:2012 DOI 및 시작 링크 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM106-2012 — 최초 직접 열기는 캐시 오류였으나 공식 목록의 원문 PDF 링크와 별도 DOI 검색 결과에서 확인 |
| JCGM 106 영문 PDF | https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1775224174499&version=1.19 — 공개 57쪽 PDF 텍스트 열람, PDF 0-index 29쪽(인쇄 p.21) 이미지 확인; 일부 다른 페이지 이미지 조회 실패 |
| JCGM 100:2008 | https://doi.org/10.59161/JCGM100-2008E — 표준불확도·전파의 기본 가이드 |
| JCGM 101:2008 | https://www.bipm.org/en/doi/10.59161/jcgm101-2008 ; https://www.bipm.org/documents/20126/2071204/JCGM_101_2008_E.pdf — 분포의 Monte Carlo 전파 |
| JCGM GUM-6:2020 | https://doi.org/10.59161/JCGMGUM-6-2020 — 측정 모델 개발 |
| JCGM 200:2012 (VIM3) | https://doi.org/10.59161/JCGM200-2012 ; https://jcgm.bipm.org/vim/en/2.26.html — PDF 직접 다운로드는 시간 초과였으나 공식 VIM 웹 정의 확인 |
| ILAC G8 | https://ilac.org/publications-and-resources/ilac-guidance-series/ — 공식 안내 성공, 공식 다운로드 시간 초과. 발행기관 원문 사본 열람: https://www.isobudgets.com/wp-content/uploads/2021/12/ILAC-G8-09-2019-Guidelines-on-Decision-Rules-and_Statements-of-Conformity.pdf |
| Eurachem/CITAC 2021 | https://www.eurachem.org/index.php/publications/guides/uncertcompliance ; https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf — 공개 PDF 텍스트, 특히 Annex B 열람. 일부 이미지 요청은 429 오류 |

### 6.2 공개 검사 및 독립 기준 데이터

1. **NIST, 실제 실리콘 웨이퍼 저항률 게이지 연구.** C. M. Croarkin (2003), NIST/SEMATECH Engineering Statistics Handbook Chapter 2, §2.6.1. 100 Ω·cm 명목 웨이퍼 5장, 4점 프로브 5개, 6일, 2회 run, 하루 웨이퍼당 6번 측정. 각 일/웨이퍼/프로브에서 측정 평균과 반복 표준편차가 제공되어 총 2×6×5×5=300개 집계 셀에 해당한다. 동일 웨이퍼를 여러 프로브와 날짜에 비교하여 기기·시간 변동 성분을 확인하는 공개 검증 자료로 적합하다. 원시 6회 개별값 대신 집계 평균·표준편차가 공개되어 있는 점에 주의. 여기의 100 Ω·cm는 명목값이지 모든 웨이퍼의 독립 인증 참값이 아니다. 규격, 오합격/오불합격 독립 라벨, 정비 개입 이벤트는 **not found**.
   출처(배경): https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm
   출처(데이터 표 및 text download): https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm
   공식 저자 서지: https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process

2. **NIST, 저항률 check standard 시계열.** §2.6.2.1.1의 웨이퍼 #137 자료에는 웨이퍼/프로브 ID, 날짜·시간, 작업자, 습도, 온도, 6회 평균, 단기 표준편차, 자유도가 있다. 드리프트·안정성 및 환경 관련 모형 검증에 유용하다. 실제 참값 및 수리 intervention 전·후 효과 라벨은 **not found**.
   출처: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm

3. **JCGM 교육용 예제.** 위 저항/베어링의 가정된 분포 및 적분 결과는 수치 계산기 골든 케이스로 채택 가능하나, 실제 raw paired 제품 레이블을 제공하지 않는다. 원문 예제의 고정밀 계측기는 설명에 등장하지만 그 제품별 참조값·추적성 성적서는 **not found**.
   출처: https://doi.org/10.59161/JCGM106-2012

4. **독립 판정 결과와 개입 데이터의 미충족 사항.** 이번 검색에서 반도체·기계 가공 생산품별로 (a) 규격 개정, (b) 독립 추적 기준측정 및 불확도, (c) 양산 계측, (d) 교정 전후와 장비 정비 조치, (e) 처분 시각·후속 결과, (f) 재검사/샘플링 정책이 함께 연결된 공개 원시 자료는 **not found**. NIST 자료는 이 요구 중 계측 변동 추정에 적합한 부분 증거다. 따라서 합성 골든 케이스를 제품 현장 검증 완료의 증거로 승격하지 않는다.

### 6.3 오픈 구현

| 구현 | 확인 내용 | 도입 판단 |
|---|---|---|
| Sandia National Laboratories Primary Standards Lab, Suncal | GUM/MC, PFA/PFR, 위험곡선, GR&R, 조건부 PFA, 가드밴드 및 비용 기능. GitHub README는 GNU GPL 배포 명시. 공식 릴리스의 v1.6.4에서 조건부 PFA·그에 따른 가드밴드, v1.6.5에서 단측 PFR 수정, v1.7에서 비대칭 mincost 등의 변경 확인 | 독립 비교 오라클 및 검토 대상으로 우선 채택. 특정 tag/commit 및 단측 테스트 결과를 고정. GPL 조건 검토 없이 제품 코드 직접 편입하지 않음. 이번 조사에서 개별 risk.py 원문 요청은 캐시 실패; 패키지 실제 실행/라이선스 세부판 확인은 not found |
| Sandia Suncal Web | 공식 웹 페이지에 global/specific risk, conformity probability, 위험곡선 및 비용 최적화 기능 표시, beta | 사용자가 예제 수동 교차검증 가능; 온라인 실제 실행은 이번에 하지 않음 |
| NIST Dataplot | NIST 핸드북의 gauge 및 check-standard 사례에는 데이터·분석·매크로 안내가 있음 | 측정분산 성분 검증용, 적합성 위험 전체 엔진의 직접 대체재로 간주하지 않음 |
| 자체 NumPy/SciPy 참조 구현 | §7 실제 실행. 두 확률분포 가정, 네 판정 정책, 반복 및 스트레스 케이스, 적분·MC 대조 | 별도 검증 스크립트로 사용. 표준 준수 인증이나 실제 설비 계수 검증은 아님 |

출처: https://sandialabs.github.io/suncal/ ; https://github.com/sandialabs/suncal ; https://github.com/sandialabs/suncal/releases ; https://sandialabs.github.io/suncal/suncal/ ; https://www.itl.nist.gov/div898/handbook/mpc/mpc_d.htm ; https://docs.scipy.org/doc/scipy/reference/stats.html ; https://numpy.org/doc/stable/reference/random/generator.html

BIPM/JCGM 자체가 배포한 JCGM 106 규범적 공식 실행 코드와 개별품·모집단 전체 위험을 모두 검증한 공개 인증 test suite: **not found**. Sandia의 공개 코드와 JCGM의 수치 예제는 별도의 출처다.

## 7. 실제 수행한 합성 모집단 검증

### 7.1 실험 설계와 명목 조건

**자체 실험(외부 실험 데이터 아님).** X~N(9.5 µm,1² µm²), 상한 H=10 µm, M=X+0.4Z+b µm, Z~N(0,1), X와 Z 독립. µm 단위에서 b=0이 명목 교정 상태. 제품 수 N=1,000,000, NumPy default_rng(48026), 동일 X,Z를 모든 정책에 공유한다. 공정 참 적합확률 이론값 Φ(0.5)=69.1462%, 실제 난수 표본의 참 적합수 690,607, 부적합수 309,393. 시뮬레이션 판정은 M만 사용하며 평가 시에만 X를 사용한다.

네 정책:
- 단순 이진: A if M≤10, else R.
- w=U=0.8 µm 엄격 이진: A if M≤9.2, else R.
- 평탄 사전 정규 3상태: A if M≤9.342058549, R if M≥10.657941451, H otherwise.
- 참 공정 사전을 알고 있는 3상태: s=0.4, σ_0=1, 사후 u=0.371390676 µm, 사후 평균 y=9.5+(M-9.5)/1.16. α_C^*=α_P^*=0.05를 적용해 A≤9.371375371, R≥10.788624629, 중간 H. 이 사전분포의 정확성은 합성 세계에서만 알려져 있는 것이며 실제 공장에서는 독립 데이터로 추정하고 검증한다.

출처(모델 수학 및 판정 방식): https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM101-2008 ; 위 모든 공정·계측 숫자와 난수 시드는 연구자가 지정한 가정.

### 7.2 명목 결과: 원수, 수율과 위험

| 정책 | A 수 | R 수 | H 수 | FA 수 | FR 수 | 적합 & H 수 |
|---|---:|---:|---:|---:|---:|---:|
| 단순 이진 | 677976 | 322024 | 0 | 47769 | 60400 | 0 |
| w=U 이진 | 390235 | 609765 | 0 | 1100 | 301472 | 0 |
| 평탄 사전 3상태 | 441570 | 141621 | 416809 | 2688 | 3074 | 248651 |
| 사후 3상태 | 452303 | 116183 | 431514 | 3178 | 1332 | 240150 |

| 정책 | A/N % | H/N % | R_C=FA/N % | R_P=FR/N % | FA/A % | FA/N_B % | FR/N_C % | (A-FA)/N % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 단순 이진 | 67.7976 | 0 | 4.7769 | 6.0400 | 7.0458 | 15.4396 | 8.7459 | 63.0207 |
| w=U 이진 | 39.0235 | 0 | 0.1100 | 30.1472 | 0.2819 | 0.3555 | 43.6532 | 38.9135 |
| 평탄 사전 3상태 | 44.1570 | 41.6809 | 0.2688 | 0.3074 | 0.6087 | 0.8688 | 0.4451 | 43.8882 |
| 사후 3상태 | 45.2303 | 43.1514 | 0.3178 | 0.1332 | 0.7026 | 1.0272 | 0.1929 | 44.9125 |

출처: §7.5 자체 실행 결과. 계산 모델의 문헌 근거 https://doi.org/10.59161/JCGM106-2012

해석: w=U 이진은 불량 유출을 크게 낮추는 대신 전체의 30.1472%가 양품인데 불합격이다. 3상태 방식은 확정불합격과 유보를 분리하므로 확정 FR을 낮추지만 아직 많은 양품을 유보하고 있다. 양품 합격률 44.9125%를 최종 수율로 해석해서는 안 된다. H→상위 검사→최종 처분, 시간과 비용을 포함하여 최종 수율을 계산해야 한다. 합성 실험에서 최종 유보 처리 및 생산량은 실행하지 않았다.

### 7.3 해석적분과 MC의 일치, 교정 실패 및 prior 이동

명목 가정에서 A의 상한 a, R의 하한 r이라 할 때:

$$
R_C=\int_{10}^{\infty} \frac{1}{\sigma_0}\phi\left(\frac{x-\mu_0}{\sigma_0}\right)\Phi\left(\frac{a-x}{s}\right)\,dx
$$

$$
R_P=\int_{-\infty}^{10} \frac{1}{\sigma_0}\phi\left(\frac{x-\mu_0}{\sigma_0}\right)\left[1-\Phi\left(\frac{r-x}{s}\right)\right]\,dx .
$$

M의 주변분포는 N(9.5,1+0.16)이므로 A/N 및 R/N의 기대값도 CDF로 구한다. SciPy quad 계산 결과:

| 정책 | 이론 A% | 이론 R% | 이론 H% | 이론 R_C% | 이론 R_P% | 이론 FA/A% | 이론 양품합격% |
|---|---:|---:|---:|---:|---:|---:|---:|
| 단순 | 67.8762 | 32.1238 | 0 | 4.7724 | 6.0425 | 7.0310 | 63.1038 |
| w=U | 39.0298 | 60.9702 | 0 | 0.1103 | 30.2267 | 0.2825 | 38.9195 |
| 평탄 3상태 | 44.1706 | 14.1160 | 41.7134 | 0.2688 | 0.3109 | 0.6086 | 43.9018 |
| 사후 3상태 | 45.2469 | 11.5759 | 43.1772 | 0.3190 | 0.1358 | 0.7050 | 44.9279 |

동일 모델의 해석값과 MC값이 근접한다. 그러나 올바른 모델을 가정한 알고리즘 시험이므로 실제 장비의 가정이 맞음을 입증하지는 않는다. 출처: 자체 계산 §7.5; 적분의 기반 https://doi.org/10.59161/JCGM106-2012

**스트레스:** 사후 3상태 규칙의 추정된 b=0, μ_0=9.5 및 한계를 그대로 고정하고 실제 공정이나 검사기만 변화시켰다. 아래에 A/R/H 원수와 FA,FR 및 위험을 함께 제시한다. Δμ=+0.8은 X를 +0.8 이동, 다른 난수는 재사용. corrected는 실제 b=-0.4가 알려져 정확하게 보정한 가상 개입(교정 잔여불확도 없음이라는 강한 가정).

| 실제 변화 | A | R | H | FA | FR | FA/N % | FA/A % | 실제 모델에서 A 경계의 q |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 명목 | 452303 | 116183 | 431514 | 3178 | 1332 | 0.3178 | 0.7026 | 5% |
| b=-0.4 µm, 미보정 | 598637 | 58848 | 342515 | 21726 | 67 | 2.1726 | 3.6292 | 약 23.7% |
| b=-0.8 µm, 미보정 | 732636 | 26331 | 241033 | 75441 | 0 | 7.5441 | 10.2972 | 약 58.4% |
| Δμ=+0.8 µm, prior 갱신 없음 | 193897 | 325977 | 480126 | 3829 | 1353 | 0.3829 | 1.9748 | 약 8.89% |
| Δμ=+0.8, b=-0.4 | 311702 | 205204 | 483094 | 27659 | 58 | 2.7659 | 8.8735 | 약 33.75% |
| b=-0.4, 알려진 보정 적용 | 452303 | 116183 | 431514 | 3178 | 1332 | 0.3178 | 0.7026 | 5% |

실제 변화별 경계 위험은 변한 prior와 실제 b를 적용한 사후분포의 q(a) 계산값이다. 프로그램이 보고하는 명목 경계 위험 5%는 그대로여도 실제 위험이 커진다. 예를 들어 μ만 이동한 사례는 R_C<1%이고 FA/A<5%임에도 개별 위험 계약 5% 위반이다. b=-0.4에서는 R_C=2.1726%로 전체 1% 계약도 위반한다. 이는 별도 계약의 필요성을 보여준다.
출처: §7.5 자체 실행 및 정규 사후식; https://doi.org/10.59161/JCGM106-2012

**확률 교정 점검:** 결정 당시 q̂=1-p_c의 구간별 평균과 참 부적합률을 비교한다.

| q̂ 구간 | 명목 n | 명목 평균 q̂ % | 명목 실제 부적합 % | b=-0.4 n | 편향 평균 q̂ % | 편향 실제 부적합 % |
|---|---:|---:|---:|---:|---:|---:|
| [0,0.01) | 347226 | 0.136 | 0.143 | 491413 | 0.108 | 1.159 |
| [0.01,0.025) | 55657 | 1.656 | 1.590 | 57898 | 1.651 | 11.126 |
| [0.025,0.05) | 49420 | 3.633 | 3.634 | 49326 | 3.630 | 19.440 |
| [0.05,0.1) | 57595 | 7.280 | 7.209 | 54997 | 7.260 | 29.958 |
| [0.1,0.5) | 194143 | 26.962 | 27.033 | 164400 | 26.325 | 59.383 |
| [0.5,1] | 295959 | 84.287 | 84.330 | 181966 | 81.947 | 95.383 |

경계 바로 아래 합격 bin의 실제 위험 19.44%인데 예측 평균은 3.63%이다. 이러한 모델을 위험 계약 충족으로 판정해서는 안 된다. 명목 시험 결과를 실제 공정으로 외삽할 수 없음을 보여준다. 이 표는 합성 검증 자료; 수학적 근거 https://doi.org/10.59161/JCGM106-2012

### 7.4 고정된 참값 경계 격자와 계약 차이

X를 고정하고 각 점에서 독립 100,000회 M=X+0.4Z를 생성했다(seed 48028). 명목 사후 정책을 동일하게 적용한다. 참값≤10이 적합이므로 X=10.01은 부적합이다. 격자의 동일 표본수는 경계 검출용이며 실제 공정 비중을 뜻하지 않는다. 각 조건부 확률의 분모는 해당 참값에 대한 100,000번이다.

| X (µm) | 참 라벨 | 단순 A 이론% / MC% | 사후 3상태 A 이론% / MC% | 사후 3상태 R 이론% / MC% |
|---:|---|---:|---:|---:|
| 9.2 | 적합 | 97.725 / 97.636 | 66.583 / 66.464 | 0.004 / 0.001 |
| 9.6 | 적합 | 84.134 / 84.173 | 28.381 / 28.419 | 0.148 / 0.156 |
| 9.99 | 적합 | 50.997 / 50.740 | 6.098 / 6.077 | 2.294 / 2.275 |
| 10.01 | 부적합 | 49.003 / 49.204 | 5.518 / 5.532 | 2.579 / 2.592 |
| 10.4 | 부적합 | 15.866 / 15.876 | 0.506 / 0.504 | 16.563 / 16.642 |
| 10.8 | 부적합 | 2.275 / 2.218 | 0.018 / 0.011 | 51.134 / 51.321 |

사후 정책이 정확한 prior에서 개별 측정결과의 위험 5%를 보장해도, 고정된 참값 10.01 µm의 불량품을 반복 검사할 때 통과하는 비율은 약 5.5%다. 그러므로 계약이 sup_{x>10} a(x)≤0.05를 요구한다면 이 규칙은 실패다. 편향 없는 일정 정규 s를 가정하면 a(x)=Φ((a-x)/s)는 x 증가에 따라 감소하므로, 충분한 조건은 a≤H-sz_{0.95}=9.342058549 µm이다. 편향 b의 하한이 b_min으로 검증된다면 a≤H+b_min-sz_{0.95}라는 더 엄격한 조건을 사용할 수 있다. s 불확실 시에도 허용 조건 집합 전체에서 확인해야 한다. 이는 §2.3 식과 정규 CDF의 직접 유도이며 어떤 특정 규격의 추가 요구로 인용하는 것이 아니다.
출처: https://doi.org/10.59161/JCGM106-2012 ; 자체 계산 §7.5.

### 7.5 실제 실행 재현용 코드

Python 3, NumPy와 SciPy 사용. 아래 코드는 이번 실행과 동일한 난수 생성 순서와 수식이다. 출력 표의 반올림 자리수에 따라 미세하게 달라질 수 있다. API 근거: https://numpy.org/doc/stable/reference/random/generator.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html

~~~python
import numpy as np
from scipy.stats import norm, beta
from scipy.integrate import quad

N = 1_000_000
rng = np.random.default_rng(48026)
x0 = rng.normal(9.5, 1, N)
e = rng.normal(0, 1, N)
s, mu, T = 0.4, 9.5, 10.
z = norm.ppf(.95)
weight = 1 / (1 + s*s)
u = s / np.sqrt(1 + s*s)
a = mu + (T - z*u - mu)/weight
r = mu + (T + z*u - mu)/weight
rules = [
    ("simple", T, T),
    ("binary_wU", T-2*s, T-2*s),
    ("flat_3", T-z*s, T+z*s),
    ("post_3", a, r),
]

def one_sided_upper(f, n, confidence=.95):
    if n == 0: return float("nan")
    if f == n: return 1.
    return beta.ppf(confidence, f+1, n-f)

def evaluate(x, m, lo, hi):
    C = x <= T
    A = m <= lo
    R = (~A) & (m >= hi)
    H = ~(A | R)
    assert np.all(A.astype(int)+R.astype(int)+H.astype(int)==1)
    fa = int((A & ~C).sum())
    fr = int((R & C).sum())
    na,nr,nh,nc = map(int,(A.sum(),R.sum(),H.sum(),C.sum()))
    return dict(A=na,R=nr,H=nh,C=nc,FA=fa,FR=fr,
                HC=int((H&C).sum()),
                RC=fa/len(x),RP=fr/len(x),
                outgoing=fa/na if na else np.nan,
                missed=fa/(len(x)-nc) if len(x)>nc else np.nan,
                rejected_good=fr/nc if nc else np.nan,
                good_accept=(na-fa)/len(x),
                outgoing_ub=one_sided_upper(fa,na))

for bias in [0.,-.4]:
    for name,lo,hi in rules:
        print(bias,name,evaluate(x0,x0+s*e+bias,lo,hi))

for name,lo,hi in rules:
    f = lambda t: norm.pdf(t,mu,1)
    fa = quad(lambda t:f(t)*norm.cdf((lo-t)/s),T,np.inf)[0]
    fr = quad(lambda t:f(t)*norm.sf((hi-t)/s),-np.inf,T)[0]
    pa = norm.cdf(lo,mu,np.sqrt(1+s*s))
    pr = norm.sf(hi,mu,np.sqrt(1+s*s))
    print("integral",name,pa,pr,1-pa-pr,fa,fr,fa/pa,pa-fa)

for delta,bias in [(0,0),(0,-.4),(0,-.8),(.8,0),(.8,-.4)]:
    x = x0+delta
    m = x+s*e+bias
    true_y_at_a = mu+delta+weight*(a-bias-mu-delta)
    print("stress",delta,bias,evaluate(x,m,a,r),
          norm.sf((T-true_y_at_a)/u))
print("corrected", evaluate(x0,x0+s*e-.4,a-.4,r-.4))

for bias in [0,-.4]:
    m = x0+s*e+bias
    qhat = norm.sf((T-(mu+weight*(m-mu)))/u)
    for l,h in [(0,.01),(.01,.025),(.025,.05),
                (.05,.1),(.1,.5),(.5,1.0001)]:
        k = (qhat>=l)&(qhat<h)
        print("cal",bias,l,h,k.sum(),qhat[k].mean(),
              (x0[k]>T).mean())

rng = np.random.default_rng(48028)
for t in [9.2,9.6,9.99,10.01,10.4,10.8]:
    m = t+s*rng.normal(size=100_000)
    print("grid",t,(m<=T).sum(),(m<=a).sum(),(m>=r).sum(),
          norm.cdf((T-t)/s),norm.cdf((a-t)/s),
          norm.sf((r-t)/s))

# JCGM 106 resistor example
rng = np.random.default_rng(48027)
x = rng.normal(1500,.12,N)
m = x+rng.normal(0,.04,N)
C = np.abs(x-1500)<=.2
A = np.abs(m-1500)<=.18
print("resistor",C.sum(),A.sum(),(A&~C).sum(),(~A&C).sum())
f = lambda t: norm.pdf(t,0,.12)
accept = lambda t: norm.cdf((.18-t)/.04)-norm.cdf((-.18-t)/.04)
rc = sum(quad(lambda t:f(t)*accept(t),l,h)[0]
         for l,h in [(-np.inf,-.2),(.2,np.inf)])
ca = quad(lambda t:f(t)*accept(t),-.2,.2)[0]
ptrue = norm.cdf(.2,0,.12)-norm.cdf(-.2,0,.12)
print("resistor-integral",ptrue,rc,ptrue-ca,ca+rc,rc/(ca+rc))
~~~

### 7.6 검증 계약, 통계 신뢰구간과 실패 처리

**제안:** 아래는 연구용 초기 계약 예이며 실제 고객 계약을 대체하지 않는다.

- α_C^*=5%, α_P^*=5% (각 개별 사후 판정), α_G=1% (전체 검사품 오합격), α_ship=5% (최종 출하품 중 부적합). 불량 참값별 통과 한도가 필요한 경우 별도 설정한다. 규칙 후보의 기준은 비용 최소화보다 먼저 이 제약이다.
- 각 생산 조건/제품군/교정 상태별 명목 위험과 최악 조건 위험을 모두 평가하고, 최초 검사와 후속 검사 및 최종 출하를 별도 평가한다. 계약 적용 대상이 실제 출하라면 최초 A만 측정해서 승인할 수 없다.
- 이산 시뮬레이터의 난수 비교에서 N을 정책별로 동일하게 유지하고, 물리·측정·정비 RNG 스트림을 분리한다. 추가 재검사로 인해 다른 제품의 참값 난수가 변경되지 않도록 product_id와 stream_id로 난수를 고정한다. 같은 시드의 정책별 비용·용량 차이를 짝으로 계산한다.
- 확률이 정확히 알려진 합성 모델에서는 수치적분값을 오라클로 두고 단측 95% 신뢰 상한도 계산한다. 실제 설비는 로트·장비·날짜 의존성을 포함하므로 IID 이항 신뢰구간만 적용하지 말고 독립 검증 로트 또는 블록으로 재표본화한다.
- 제품이 한 개도 출하되지 않거나 모두 H라면 위험 추정치가 낮더라도 최종 생산성 검증 실패 또는 미판정이다. 최소 평가 분모, 양품 출하량, 최대 유보율, 지연 예산을 사전에 설정한다.

IID 이항 사건에서 n개 중 실패 f개의 단측 1-γ Clopper–Pearson 신뢰 상한:

$$
p_U=\operatorname{BetaQuantile}(1-\gamma;f+1,n-f),\quad f<n
$$

f=n이면 상한 1. f=0이면 p_U=1-\gamma^{1/n}. 95% 단측 상한으로 1% 이하를 주장하려면 0실패 조건에서도 n≥299, 0.1% 이하라면 n≥2995가 필요하다(자체 계산 n≥ceil(log(0.05)/log(1-target))). 명목 사후 3상태의 FA/A=0.7026%에 대한 자체 실행 95% 단측 상한은 0.7234%, b=-0.4에서는 3.6693%였다. 단순 이진의 상한은 7.0972%. 이는 출하오염률에 대한 예시이고 특정 개별 위험 상한이나 참값 조건부 위험을 대신할 수 없다. 신뢰구간 계산 근거: NIST Dataplot, Exact Binomial Confidence Limits, https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; 자체 코드 §7.5.

**결론:** 명목 모델에서 후험 3상태는 예시 위험 제약을 충족한다. 그러나 실제 bias/prior 이동이 감지되지 않는 상황에서는 같은 정책이 제약을 위반하므로 운영 승인 전에 교정유효성 체크 및 분포 이동 감지, 실패 시 H, 개별 조건부 위험 모니터링이 필요하다. 본 실험은 난수 샘플과 분석 모델의 검산이지 실물 장비의 위험 보증은 아니다.

## 8. 구현 명세와 독립 개입 실험

### 8.1 라이브러리의 권장 인터페이스

제안 구조는 세 층을 분리한다.

~~~text
ProductPhysicsState (evaluator only)
  product_id, lot_id, feature_id, x_true, unit, t_true
  physical_fault_id, true_process_state

MeasurementObservation (decision-time)
  observation_id, product_id, instrument_id, operator_id, t_observed
  raw_indication, corrected_value, unit, calibration_version
  method_version, environment, uncertainty_budget_version
  likelihood_model_id, process_prior_id, model_validity
  u, U, k, distribution, df, raw_data_refs

InspectionDecision (decision output)
  decision_id, spec_id, spec_version, rule_id, rule_version
  information_cutoff_time, p_conform, p_lower_bad, p_upper_bad
  alpha_specific_C, alpha_specific_P, alpha_global_C, alpha_ship
  A/R/H, reason_code, accepted_zone, numerical_error_bound
  next_action, retest_count, actual_disposition

IndependentReference (evaluator only, unless measured before decision)
  product_id, feature_id, x_ref, u_ref, method, traceability_id
  t_ref, referee_label_or_probability

InterventionEvent
  intervention_id, target (production_machine / inspection_instrument)
  cause, start, end, maintenance_duration, resources
  calibration_before, calibration_after, reference_before, reference_after
  physical_state_before, physical_state_after, cost
~~~

해당 설계 필드의 근거: VIM 결과와 추적성 https://jcgm.bipm.org/vim/en/2.9.html ; https://jcgm.bipm.org/vim/en/2.41.html ; ILAC G8 보고 및 계약 규칙 https://ilac.org/publications-and-resources/ilac-guidance-series/ ; NIST check standard https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm ; 세부 인터페이스는 자체 제안.

### 8.2 판정 실행 알고리즘 및 실패 조건

~~~text
inspect(obs, spec, contract):
    if observation missing / out-of-range / calibration expired
       / uncertainty model unvalidated / version mismatch:
        return H with reason (no automatic acceptance)

    compute likelihood, posterior from authorized information
    integrate p_C, q_L, q_H with numerical error bounds
    verify probabilities sum to one (within numerical tolerance)

    if conservative upper bound of nonconformance <= alpha_C:
        candidate = A
    elif conservative upper bound of conformance <= alpha_P
         (or configured direction-specific rejection rule):
        candidate = R
    else:
        candidate = H

    if candidate == A and any contractual population/ship/OC gate
       lacks valid qualification for current process state:
        return H with contract-risk reason

    record candidate, evidence, distribution and contract versions
    enqueue retest/hold or route final disposition
    do not read evaluator truth
~~~

수치 오차가 경계에 걸치면 판정을 유보하거나 적분/MC 정밀도를 높인다. posterior samples에서 적합확률을 추정하는 경우, 그 계산 오차의 신뢰구간과 측정불확도 자체를 별도로 관리한다. 위험분모 및 조건을 잘못 구성한 판정 함수를 테스트에서 차단한다.
근거: https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM101-2008 ; https://www.eurachem.org/index.php/publications/guides/uncertcompliance

### 8.3 독립 검증 데이터 수집·개입 레이블 계획

실제 데이터 확보를 위한 제안: 규격 바로 안/밖과 중앙을 포함하는 기준품, 독립 기준 장비의 인증값·불확도, 양산 기기의 원시값·반복값을 연결한다. 측정 순서 무작위화, 동일 기준품 교차 측정, 작업자·장비·날짜·환경 식별자, 정비 및 교정 전후 타임스탬프를 저장한다. 경계품을 과대표집한 평가에서는 실제 생산 위험으로 일반화할 때 생산 모집단 비중을 별도 추정·가중한다. 초기 불합격품만 기준계측하면 합격품의 잠재 FA를 놓치므로 A/R/H 모두 또는 확률표본을 검증한다.

비교 팔(실험 설계 제안):

| 팔 | 개입 | 바뀌어야 하는 변수 | 독립 검증 |
|---|---|---|---|
| A0 | 현행 검사·현행 정비 | 없음 | 기준 비교 |
| A1 | 판정 규칙만 변경 | rule_id, A/R/H, 재검사 흐름 | 동일 원시 측정·참값, FA/FR 비교 |
| A2 | 검사기 교정/정비 | b_g(t), s_g, 가동가능시간 | 기준품 독립 측정, 정비 전후 잔여오차, 용량 손실 |
| A3 | 생산장비 정비 | μ, σ 또는 물리 결함 상태, 생산정지 | 검사기 고정, 독립 기준 측정으로 제품 참 상태 확인 |
| A4 | 상위 정밀 재검사 | h', 비용, 큐, 실제 H 해소 | 초기 및 추가 측정 결합, 최종 출하 라벨 |

정비 전후 시계열에서 교정/조정/수리/교체를 서로 다른 intervention으로 표시한다. 교정으로 기준관계만 갱신한 경우와 장비 조정으로 실제 측정 응답을 바꾼 경우를 혼동하지 않는다. 기준 측정에 의한 참 불량 감소와 검사기의 FA 감소를 분리한다. 근거: https://jcgm.bipm.org/vim/en/2.39.html ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; 비교 팔은 자체 설계다.

반복측정에서는 독립 랜덤 성분만 평균으로 감소한다. 예를 들어 공통 잔여 편향 B와 반복오차 ε_j가 서로 독립인 모델이면 Var(mean error)=σ_B²+σ_r²/n. 같은 기기에서 계속 측정해 좋은 값 하나만 채택하면 본래 단회 규칙의 위험이 유지된다고 볼 수 없다. 규칙은 평균/우도 결합과 중단시점까지 포함하며, 상위 검사끼리 기준물질을 공유할 경우 상관도 처리한다. 실제 반복·재검사 전략별 순차 위험은 **not found**(대상 공정 전용 공개 검증 자료); 제안은 모델링 후 전체 정책 시뮬레이션으로 검증한다.
근거: https://doi.org/10.59161/JCGM100-2008E ; https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf

### 8.4 테스트 체크리스트 및 승인 기준

| 검증 ID | 입력/검사 | 실패 기준 |
|---|---|---|
| V01 | 참값과 관측값 분리, 측정기 편향 주입, 제품 물리 고정 | 검사기 정비만으로 참 공정품질이 바뀌는 오류; truth leakage |
| V02 | JCGM 저항 예제, 두 꼬리 정규 적분 | 수치적분·MC가 예제 및 사전 설정 허용오차와 불일치 |
| V03 | 단측 u>0에서 y=H, y=H−z u, y=H+z u | q 경계·단위·등호·반올림 오류 |
| V04 | 좁은 양측 규격 H−L=3.5u, 목표 95% | 합격 가능한 구간이 없는데 양쪽 독립 가드로 자동 합격 |
| V05 | 정상, 음의 편향, 분포 이동, 교정 만료 | 개별/전체/출하 위험 제한 위반 또는 모델 무효에도 A |
| V06 | §7.4 참값 격자·OC | 합의된 참값 조건부 위험 초과; 분모 혼용 |
| V07 | N=0, N_A=0, N_B=0, u 불명, 비정규·포화 | NaN을 합격이나 0위험으로 대체 |
| V08 | 동일 관측을 재검사, 의도적 반복 통과 선택 | 합의되지 않은 선택적 재검사로 FA 증가를 숨김 |
| V09 | 3상태 종료 및 기간 끝 H | N=N_A+N_R+N_H 불일치, 미처리량 소멸, 조건부 합격 자동 출하 |
| V10 | 검사/정비 동일 자원 및 상위 검사 큐 | 시간·정비 비용 이중 계산, 용량 초과, 미납 미반영 |
| V11 | 독립 참조 측정 불확도 | 참조값을 절대 참값으로 대체하여 경계 오분류 |
| V12 | 외부 공개 NIST 데이터 및 독립 Suncal 교차 계산 | 자료로 지지하지 않는 실장비 계수·정확도 주장 |

V01–V12는 구현 검증 계획이며 V02(저항 수치 재현), V03(정규 계산), V04(수학적 반례), V05–V06(합성 스트레스/격자)은 본 조사에서 계산했다. 실제 TAKT 구현 연결·실물 정비 개입 시험·Suncal 교차실행·시간 큐 시뮬레이션은 아직 수행하지 않았다.
근거: https://doi.org/10.59161/JCGM106-2012 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://sandialabs.github.io/suncal/

## 9. 증거 수준, 확인되지 않은 부분과 판정

| 주장 | 수준 | 판정 |
|---|---|---|
| 불확도를 이용해 적합확률 계산, 개별 및 전체 위험 분리 | 확립 | 채택 |
| 적합·부적합 입증이 모두 안 되는 구간 존재 | 확립된 개념/지침 | 채택 |
| 정규 단측에서 w=1.644854u이면 5% | 정규 사후·평탄 prior 등 명시된 조건의 수학 | 조건부 채택 |
| w=U이면 모든 경우 소비자위험 2.5% 이하 | 잘못된 일반화 | 반려 |
| prior를 사용하면 항상 안전 | 모델·안정성 의존; 이번 합성 반례 존재 | 반려 |
| 3상태 규칙이면 실제 출하 위험이 자동 보장 | 후속 처리와 유효성에 의존 | 반려 |
| 비용 최적화가 위험한도를 대체 가능 | 계약에 의존; 본 프로젝트에서는 위험 하드제약 | 반려 |
| NIST 웨이퍼 데이터로 계측 변동을 평가 | 공개 실측 부분 증거 | 채택(범위 한정) |
| 본 조사로 실제 TAKT 설비별 불확도/정비효과 인증 | 독립 실측 및 개입 자료 not found | 보류 |

근거: https://doi.org/10.59161/JCGM106-2012 ; https://www.eurachem.org/index.php/publications/guides/uncertcompliance ; https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; §7 자체 실험.

한계: BIPM 공식 목록과 JCGM 106 본문을 확인했지만 일부 PDF 화면 조회는 실패했다. ILAC G8의 공식 내려받기는 시간 초과되어 동일 발행 문서의 공개 사본 텍스트를 읽었다. ISO 14253-1은 공식 서지 및 GSO 공개 미리보기 정의까지 확인했으며 유료 전문 규범 조항 전체는 확인하지 못했다. Phillips & Krystek 및 Doiron은 NIST 저자 공식 서지·초록을 사용했다. Sandia 구현의 공식 기능·소스 저장소·릴리스는 확인했으나 별도 실행 또는 개별 risk.py 원문 확인에 성공하지 못했다. 실제 생산품 단위의 독립 참값·처분·개입이 함께 붙은 공개 데이터와 보편적 비용계수는 not found. 5%·1% 시험 계약, 정규 공정의 평균/분산, 편향 주입값, 용량 예제는 연구자가 선택한 합성 가정이다. 실제 운영 계약을 확정하거나 실제 설비의 계측 불확도를 인증한 것은 아니다.

## 10. 최종 권고와 근거 URL 매핑

| 권고 ID | 채택할 작업 | 근거 URL (직접 기재) |
|---|---|---|
| X048-R01 | 참 물리상태, 관측, 판정, 독립 기준 결과 분리. 미래 및 truth 정보 접근 금지 | https://jcgm.bipm.org/vim/en/2.11.html ; https://jcgm.bipm.org/vim/en/2.9.html ; https://jcgm.bipm.org/vim/en/5.18.html |
| X048-R02 | 측정불확도 예산, 교정·추적성, 반복/재현/편향 별도 계측 | https://jcgm.bipm.org/vim/en/2.26.html ; https://jcgm.bipm.org/vim/en/2.39.html ; https://jcgm.bipm.org/vim/en/2.41.html ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| X048-R03 | JCGM p_c 및 Bayes 분포를 표준 계산 인터페이스로 채택 | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGMGUM-6-2020 |
| X048-R04 | A/R/H 3상태, 조건부 합격은 별도 승인 없이는 H | https://www.eurachem.org/index.php/publications/guides/uncertcompliance ; https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/iso-14253-1-2017-en.html |
| X048-R05 | 개별 위험·전체 위험·합격품 조건부 위험·불량품 통과율 계약과 분모 명시 | https://doi.org/10.59161/JCGM106-2012 ; https://github.com/sandialabs/suncal/releases |
| X048-R06 | 단측 가드밴드 수식은 전제 명시, 양측은 정확 꼬리 합산, 비정규는 실제 CDF/MC | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM101-2008 ; https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf |
| X048-R07 | ISO GPS 및 ISO/IEC 17025 프로필 분리, 적용 규격 및 판정 계약 개정 관리 | https://www.iso.org/standard/70137.html ; https://www.iso.org/standard/17025 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ |
| X048-R08 | 사전분포와 교정 상태 변화의 검증, 무효 시 자동 출하 중단 | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.1080/19315775.2008.11721446 ; https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc453.htm |
| X048-R09 | 위험 하드제약 아래 검사·유보·정비·용량·비용 최적화 | https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis ; https://doi.org/10.59161/JCGM106-2012 |
| X048-R10 | JCGM 저항/베어링, Eurachem 정규/t/로그정규 예제를 회귀 골든 케이스로 사용 | https://doi.org/10.59161/JCGM106-2012 ; https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf |
| X048-R11 | NIST 웨이퍼 게이지 자료로 변동 성분 검증; 실제 기준·처분·개입 라벨 별도 확보 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm |
| X048-R12 | Suncal을 독립 비교 후보로 사용, 버전·단측 수정·라이선스 확인 | https://sandialabs.github.io/suncal/ ; https://github.com/sandialabs/suncal ; https://github.com/sandialabs/suncal/releases ; https://sandialabs.github.io/suncal/suncal/ |
| X048-R13 | 알려진 near-limit 모집단으로 해석/MC/OC·확률 교정 검증, 위험 초과 정책 반려 | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM101-2008 ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; §7 자체 수치 실험 |
| X048-R14 | 정비를 생산장비 효과와 검사기 효과로 구별, 개입 시각·기준계측·소비용량·최종 처분 기록 | https://jcgm.bipm.org/vim/en/2.39.html ; https://itl.nist.gov/div898/handbook/mpc/section2/mpc224.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm ; https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis |

