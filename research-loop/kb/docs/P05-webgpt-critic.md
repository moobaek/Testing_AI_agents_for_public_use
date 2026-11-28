---
id: P05-webgpt-critic
question_id: P05
domain: common-engine
source: webgpt-critic
title: 불확실성을 넣은 조정값 제안 — 예상 범위와 검증 수준을 어떻게 보여 주나
origin: 공통 엔진 급기 수분 시나리오(v1212) — 재료 · 경계조건 · 측정 오차의 불확실성을 조정값 제안에 반영
---
# P05 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공통 물리 엔진의 불확실성·강건 추천·신뢰도 표시: 반대 증거와 실패 조건

조사일: 2026-11-29. 범위: 공정 독립형 시스템 수준 모델, 특히 Modelica/OpenModelica/FMI 및 축약 열·유동·물질전달 모델을 조합한 뒤 운전 설정값을 찾는 엔진. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P05/webgpt.md 를 먼저 읽었다(원문 blob c12acac181c6914c0ba7857ff9894aaf2eaf91c6). 본 문서는 그 보고서의 방법 소개를 반복하지 않고, 반례·부정 결과·숨은 조건·실패 판정·사용자 오독을 집중 조사한다. 기존 문서에서 쓰지 않은 문헌을 우선하고, 요청된 표준 자체는 예외로 재확인한다.

표기: **확립** = 수학적 결과 또는 공식 규격의 명시적 조건; **실증 반례** = 논문·시험·사고조사의 관측 결과; **조건부/논쟁** = 가정·목적에 따라 결과가 달라지는 주장; **TAKT 제안** = 문헌을 근거로 한 자체 설계안, 외부 표준 요구사항으로 오인하지 말 것. 아래 수식의 예시 숫자는 명시적으로 실험값 또는 가상 반례·수학 계산값으로 구분한다.

## 0. 결론: 불확실성 계산의 성공과 현실 예측의 성공은 다르다

가장 위험한 설계는 모델을 수천 번 실행한 뒤 좁은 구간을 만들고, 그 구간과 높은 성숙도 점수를 근거로 운전 설정값을 확정하는 것이다. 계산 반복은 지정한 모델 내부의 불확실성을 전파할 뿐, 모델에서 빠진 물리나 검증하지 않은 경계조건에 대한 현실 오차를 자동으로 발견하지 못한다. Easterling(2001, Sandia National Laboratories, SAND2001-0243)은 계산모델의 예측능력을 실제 실험 및 대응 계산의 조합을 통해 측정해야 하고, 시험환경에서 관찰한 오차를 미시험 용도에 연결하는 별도의 추론이 필요하다고 지적한다. https://doi.org/10.2172/780290 ; https://www.sandia.gov/research/publications/details/measuring-the-predictive-capability-of-computational-models-principles-and-2001-02-01/

**반대 시각에서 가장 중요한 증거**:

| 반례 또는 부정 결과 | 실제 확인된 내용 | 출처 |
|---|---|---|
| 잘못된 민감도 분석이 학술지에서도 유통 | 고인용 논문 280건을 조사한 리뷰에서 42%가 입력공간을 제대로 탐색하지 못함 | Saltelli et al., 2019, Environmental Modelling & Software 114, 29–39. https://doi.org/10.1016/j.envsoft.2019.01.012 |
| 전역 다항식 혼돈의 조기 실패 | Kraichnan–Orszag 비선형 3상태 문제는 전역 polynomial chaos가 짧은 시간에도 실패하는 반례 | Wan & Karniadakis, 2005, J. Computational Physics 209, 617–642, §4.3. https://doi.org/10.1016/j.jcp.2005.03.023 |
| 검증 수치해석 자체의 한계 | interval 적분은 과대포락으로 지나치게 비관적이 되거나 적분이 중단될 수 있음 | Neher, Jackson & Nedialkov, 2007, SIAM J. Numerical Analysis. https://doi.org/10.1137/050638448 |
| 결합 모델의 자체 수치오차 | 느슨한 co-simulation 결합에서 발생한 에너지 잔차를 이용한 제어가 특정 quarter-car benchmark 오차를 최대 93% 줄임 | Sadjina et al., 2017, Engineering with Computers 33, 607–620. https://doi.org/10.1007/s00366-016-0492-8 |
| 실험실 사이 재현성의 조건 의존 | FDA 노즐, 전이유동에서 실험실 간 속도 관련 불확실성 약 60%, 제어 개선 후 약 15% | Hariharan et al., 2011, J. Biomechanical Engineering 133, 041002. https://pubmed.ncbi.nlm.nih.gov/21428676/ |
| 여러 CFD의 블라인드 예측 실패 | 24개 제출 결과 중 모든 시험조건에서 모든 관심량을 정확히 예측한 참가자 없음 | Ponnaluri et al., 2023, Ann. Biomedical Engineering 51, 253–269. https://pubmed.ncbi.nlm.nih.gov/36401112/ |
| Bayesian 모델 평균화의 조건부 실패 | 참 생성모델이 후보 목록에 없는 M-open 문제에서 표준 BMA의 모델 집중 및 예측 열세 사례 | Yao et al., 2018, Bayesian Analysis 13(3). https://doi.org/10.1214/17-BA1091 |
| 검증 범위 외삽과 경고 전달 실패 | Columbia 사고 조사에서 Crater의 검증 범위 밖 사용 및 가정·불확실성 전달 부족 확인 | Columbia Accident Investigation Board, 2003, Report Vol. I, p.145. https://www.nasa.gov/wp-content/uploads/static/history/columbia/reports/CAIBreportv1.pdf |
| 구간을 표시했는데 더 잘못 이해 | 95% 평균 추정 신뢰구간을 본 집단은 예측구간 집단보다 개별 효과를 과대평가하고 지불의사도 높았음 | Hofman, Goldstein & Hullman, 2020, ACM CHI, paper 327. https://doi.org/10.1145/3313831.3376454 |

TAKT의 내부 브리프(2026-11-28 작성, 11-23 자체 점검)는 65/100, 불확실성·실측 피드백 4/10, 독립 실험 정확도 채택 0건, 온도 제어 데이터 1,202점 및 석고 흡습 데이터 37점을 보고한다. 사용자 제공 내부 사실이며 외부 검증된 수치가 아니다. 자체 평가를 현실 성공확률이나 인증으로 바꾸지 않는다. 기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P05/webgpt.md

**TAKT 제안:** 현 상태에서 설정값 후보 생성과 실제 공정 추천을 구분한다. 적절한 독립 검증이 없는 용도에서는 시뮬레이션 조건부 후보만 제시하고 실운전 추천은 보류한다. 전역 강건성·실물 예측구간·인증을 주장하려면 그 각각의 반증 시험을 통과해야 한다.

## 1. 불확실성 전파의 반례: 표본을 늘려도 틀릴 수 있다

### 1.1 입력공간을 충분히 탐색하지 않은 민감도 분석

Saltelli, Aleksankina, Becker, Fennell, Ferretti, Holst, Li & Wu(2019), *Environmental Modelling & Software* 114, 29–39, Table 1 및 §§4.2, 6은 고인용 논문 280건을 조사했다. 전체 42%는 입력공간 탐색의 기초 요구를 만족하지 못했고, 24건은 민감도 분석이라고 다뤄졌으나 실제로는 불확실성 분석만 했다. 이는 전체 과학 분야의 무작위 대표 표본이나 TAKT의 직접 실패율이 아니다. https://publications.jrc.ec.europa.eu/repository/handle/JRC114437 ; https://nora.nerc.ac.uk/id/eprint/522586/1/N522586JA.pdf

**수학적 반례(자체 구성):** 정규화한 유입습도 편차 $a$와 열전달 편차 $b$가 각각 독립 Uniform[-1,1]이고 출력 편차가 $Y=ab$라고 하자. 기준점 (0,0)에서 하나씩 바꾸면 항상 $Y=0$이므로 OAT 민감도가 둘 다 0이다. 그러나

$$E[Y]=0,\qquad \operatorname{Var}(Y)=E[a^2]E[b^2]=1/9.$$

독립 입력의 1차 Sobol 지수는 $S_a=S_b=0$, 총효과 지수는 $S_{Ta}=S_{Tb}=1$이다. $S_i=\operatorname{Var}(E[Y|X_i])/\operatorname{Var}(Y)$, $S_{Ti}=1-\operatorname{Var}(E[Y|X_{-i}])/\operatorname{Var}(Y)$로 정의한다. 이는 물성의 실제 분포나 실험계수가 아니라 상호작용을 놓치는 분석의 반례다. 입력 공간 탐색과 상호작용 문제의 문헌: https://doi.org/10.1016/j.envsoft.2019.01.012

TAKT에서 특히 습도×풍량, 접촉저항×열원 배치, 인접 엘보 간격×방향, 압력×점도처럼 조합이 중요할 수 있는 항목은 OAT로 제외하지 않는다. 여기서 어떤 상호작용이 실제로 우세한지는 아직 미검증이며, 공정별 측정 필요. 민감도 분석은 주어진 입력 분포·관심량·운전조건에 조건부이며 구조적 오차의 크기를 직접 알려주지 않는다.

### 1.2 분포를 틀리게 주면 Monte Carlo의 수렴이 오히려 함정

고정된 설정값 $u$에서 $Y=M(u,\Xi)$이고 실패 지시함수 $I_i=1[g(u,\Xi_i)>0]$라 하면, 독립 동일분포 표본에서

$$\widehat p_f=\frac{1}{N}\sum_i I_i,\quad
\operatorname{Var}(\widehat p_f)=\frac{p_f(1-p_f)}{N}.$$

이는 **가정한 입력 법칙과 모델에서의** 실패율 추정이다. 예를 들어 입력에 실제 존재하는 시간변화나 장비별 편향이 모델에 없다면 표본을 무한히 늘려도 그것을 복구하지 못한다(Easterling, SAND2001-0243). https://doi.org/10.2172/780290

확률 입력을 실측으로부터 만들 때도 동일 센서의 영점 편향, 배치별 재료 차이, 시계열 자기상관을 분리해야 한다. 자체 반례: 온도 관측 $T_i=T_i^\ast+B+\epsilon_i$에서 공통 편향 $B$ [K]의 분산이 $\sigma_B^2$ [K²], 독립 잡음 $\epsilon_i$의 분산이 $\sigma_\epsilon^2$ [K²]라면

$$\operatorname{Var}(\bar T-\bar T^\ast)=\sigma_B^2+\sigma_\epsilon^2/n.$$

샘플 수가 증가해도 공통 편향은 남는다. 이 식은 독립 편향·잡음 가정의 직접 유도이며 센서 실제 수치가 아니다. 참고: JCGM 100:2008 GUM §5.2의 상관 입력 전파. https://www.bipm.org/en/doi/10.59161/jcgm100-2008

**경계조건 경로 반례:** 동일한 평균 유입 상대습도라도 일정한 공급과 건조 후반의 습도 상승은 서로 다른 최종 수분을 만들 수 있다. 이는 검증할 가설이지 TAKT에서 관측된 결과가 아니다. 시간함수 $b(t)$ 전체를 입력으로 정의하고 범위·상관시간·장비 모드·단위(상대습도 %, 절대습도 kg water/kg dry air 등)를 기록한다. 현재 두 선언 경계점에서의 계산으로 연속 구간 또는 시간변화 전체를 보장하지 않는다.

### 1.3 0회 실패를 성공률 100%라고 쓰지 말 것

Hanley & Lippman-Hand(1983), *JAMA* 249(13), 1743–1745는 사건이 0회 관측되었을 때도 위험이 0이라고 해석할 수 없음을 분석했다. https://doi.org/10.1001/jama.1983.03330370053031 ; https://jamanetwork.com/journals/jama/article-abstract/385438

고정 후보의 독립 확인표본 $N$에서 실패 0회라면 단측 신뢰수준 $1-\alpha$인 정확한 이항 상한은

$$p_U=1-\alpha^{1/N},\quad N_{\min}=\left\lceil\frac{\log\alpha}{\log(1-\varepsilon)}\right\rceil.$$

단측 95% 신뢰수준($\alpha=0.05$) 예시(수식 계산값, 시험 결과 아님):

| 독립 시험 수 N, 실패 0 | 실패율 상한 | 의미 |
|---:|---:|---|
| 20 | 13.91% | 20/20 성공은 99% 성공 입증이 아님 |
| 100 | 2.95% | 1% 이하 실패 주장 불충분 |
| 299 | 1.00% 미만 | 가정된 분포에서 1% 실패 상한 |
| 2,995 | 0.10% 미만 | 가정된 분포에서 0.1% 실패 상한 |

이는 **사전에 고정한 후보, i.i.d. 시험, 동일한 확률법칙, 완전한 결과 판정**에서만 성립한다. LHS 점을 그대로 독립 Bernoulli 반복으로 간주하거나, 같은 장비의 1,202개 시점을 독립 공정 배치 1,202개로 셈하거나, 후보를 재선택하면서 같은 확인 표본을 반복 조회하는 경우에는 위 보장을 그대로 적용하지 않는다. 이항 신뢰구간 참고: https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm

반대로 충분히 측정된 분포와 적절한 model discrepancy 및 독립 표본이 있으면 MC 자체는 유효한 방법이다. 문제는 샘플링 방식 자체가 아니라 적용 범위와 분모다.

### 1.4 실패한 해석을 삭제하는 문제

**자체 산술 경계:** 총 시도 $N$건 중 성공 $s$, 물리적 제약 위반 $f$, 계산 불능/종료시간 미도달 $r$이면 $N=s+f+r$. 같은 표본 집합의 성공 비율은 미확인 결과를 성공/실패 중 어느 쪽으로 분류하느냐에 따라

$$s/N\le p_{\rm empirical}\le(s+r)/N.$$

예시: 100건 중 목표 만족 90, 물리적 실패 0, 해석 실패 10이면 완료된 90건만 보고 100%를 주장할 수 없다. 전체 시도에서 확인된 성공은 90/100, 미확인 10/100이다. 위 범위는 표본 내 산술 식별범위이지 모집단 신뢰구간이 아니다. 신뢰수준을 주장할 때는 미확인을 실패 처리한 보수적 이항 경계 등 별도의 통계적 절차를 적용한다.

FMI 3.0.2(2024-11-27) §§2.2.4, 4.1.3, 4.2.1에는 early return, lastSuccessfulTime, error/fatal/discard의 의미가 구별되어 있다. 정상 상태 코드가 반환되어도 요청한 종료시간까지 진행했는지 확인해야 한다. https://fmi-standard.org/docs/3.0.2/

TAKT 제안: 완료·목표위반·불능·물리범위 밖 입력을 별도 상태로 보존한다. 물리적으로 불가능하다는 판정과 수치적으로 확인하지 못했다는 판정을 섞지 않는다. 불능을 무시한 조건부 평균/분위수만 화면에 출력하는 것도 금지한다.

## 2. PCE·interval·p-box: 빠르거나 엄밀하다는 말의 한계

### 2.1 전역 PCE가 불연속 및 장시간 문제에서 실패한 실제 사례

Wan & Karniadakis(2005), *Journal of Computational Physics* 209(2), 617–642, §4.3은 Kraichnan–Orszag 3-mode 문제에서 전역 다항식 혼돈 전개가 짧은 시간에도 실패하는 것을 설명한다. 입력 초기조건에 따라 해의 거동이 달라지고, 입력공간의 분할을 이용하는 ME-gPC가 이를 다룬다. 이는 ODE 수치 반례이며 TAKT DAE에서 측정한 실패율은 아니다. https://www.math.lsu.edu/~xlwan/papers/journal/megpc1.pdf ; https://doi.org/10.1016/j.jcp.2005.03.023

실패 여부의 판정에는 평균 오차만으로 불충분하다. 임의의 축약 모델 $\widetilde g$로 안전 제약 $g\le0$를 대신할 때, 위험한 오분류는

$$e_{\rm FN}=\frac{\#\{i:\widetilde g_i\le0,\ g_i>0\}}{\#\{i:g_i>0\}}.$$

분모는 실제 고충실도 계산에서 실패한 확인점 수이며 0이면 지표를 정의하지 않는다. 또한 추천 후보 자체를 기준으로 false-safe fraction $\#\{\widetilde g_i\le0,g_i>0\}/\#\{\widetilde g_i\le0\}$도 구분한다. 이는 본 보고서의 시험 지표다. 대리모델이 평균·분산을 맞춰도 경계면을 잘못 판정하는 경우를 걸러낸다. 출발 근거: 위 Wan & Karniadakis 논문.

정규화 잔류수분 및 온도 제약은 각각 공정 허용오차로 나누어 결합할 수 있다. 예를 들어 $g=\max[(T_{\max,\mathrm{path}}-T_{\lim})/s_T,(m_f-m_{\lim})/s_m]$이며 $s_T>0$ [K], $s_m>0$ [kg]는 사전 허용 스케일이다. 값이 작을수록 좋고 $g\le0$이 동시 만족이다. 이 정의는 TAKT 제안이다. 허용 스케일의 공통 표준값은 not found.

전역 full basis의 차수 $p$, 입력 차원 $d$에서 항 수 $\binom{d+p}{p}$라는 조합식으로 계산하면 d=20, p=3은 1,771개, p=4는 10,626개 항이다. sparse/국소 PCE는 항 수를 줄일 수 있으나 실제 위험경계 보장은 별개다. 기초 방법과 실패 조건: https://doi.org/10.1137/S1064827501387826 ; https://doi.org/10.1016/j.jcp.2005.03.023

**조건부 반전:** 응답이 매끄럽고 차원이 작으며 반복 최적화에 동일 대리모델을 재사용할 수 있으면 PCE가 유리할 수 있다. 그러나 밸브 개폐, 증발 영역 전환, 반응 임계조건 등은 전환점 양쪽을 독립 확인하기 전에는 전역 다항식 기반 성공률을 승인하지 않는다.

### 2.2 Interval이 넓다고 해서 공정이 정말 불가능한 것은 아니다

Neher, Jackson & Nedialkov(2007), *SIAM Journal on Numerical Analysis*, “On Taylor Model Based Integration of ODEs”는 interval 적분의 dependency problem 및 wrapping effect 때문에 보수적 포락이 커지거나 적분이 중단될 수 있다고 지적한다. https://doi.org/10.1137/050638448 ; https://www.cs.toronto.edu/pub/reports/na/Taylor_Models_ODES_2005.pdf

간단한 수학 반례: $x\in[1,2]$이면 $x-x=0$이지만 순진한 구간 연산은 $[1,2]-[1,2]=[-1,1]$이다. 동일한 변수의 재등장을 독립 범위처럼 취급했기 때문이다. 물리적으로 공유되는 변수를 두 개로 풀어버리면 모든 조합이 가능한 것처럼 된다. 동적 적분에서 기하학적으로 얽힌 상태집합을 매 단계 직육면체로 둘러싸도 유사한 과대포락이 누적될 수 있다. 위 논문 §2.2 참조.

TAKT 제안: 진짜 위반점(witness)과 넓은 포락으로 인해 판정하지 못한 경우를 구별한다. 상한이 양수라는 사실만으로 robust feasible이 없다고 결론 내리지 않는다. 포락 상한이 모든 불확실성 집합에서 0 이하일 때에만 충분조건으로 통과시키고, 음수 이하임을 보증하지 못하면 분할·정밀화하거나 미확인으로 남긴다. 검증된 수치포락은 방향 반올림, truncation error, existence 조건을 포함해야 하며, 통상 부동소수점 FMU의 최소·최대 관찰값은 엄밀 포락이 아니다.

### 2.3 p-box가 해결하지 못하는 의존성과 과도한 무지

Ferson, Kreinovich, Ginzburg, Myers & Sentz(2003), Sandia SAND2002-4015, §4.9.1 및 Fig.36은 의존관계를 독립으로 가정한 결합과 모르는 의존관계까지 허용한 결합이 다른 범위를 만든다는 예를 제시한다. https://www.cs.utep.edu/vladik/2003/sandia03.pdf

자체 계산 예: 두 제약의 위반 사건 A,B가 각각 0.05라고만 알려지면

$$\max(0,p_A+p_B-1)\le P(A\cap B)\le\min(p_A,p_B),$$
$$0.05\le P(A\cup B)\le0.10.$$

독립을 추가하면 합집합 확률은 0.0975가 되지만, 독립 자체에 대한 증거가 없다면 그 한 숫자만 제시할 이유가 없다. p-box도 주변 CDF만으로 결합 의존성을 자동 식별하지 못한다. 물성 동일 원천, 동일 배치, 공통 제어계통을 기록해야 한다.

Schöbi & Sudret(2017), *Probabilistic Engineering Mechanics* 48, 27–38은 free p-box와 parametric p-box 문제에 대해 이중 수준의 Kriging 기반 접근을 제안한다. 전통 확률입력보다 계산이 복잡하며, 논문의 수치실험은 분석 함수 및 두 공학 문제를 대상으로 한다. 임의의 stiff DAE에서 같은 효율이나 엄밀한 신뢰범위를 보장하는 결과는 아니다. https://doi.org/10.1016/j.probengmech.2017.04.001 ; https://arxiv.org/abs/1705.03947

제약 위반확률을 $p_f^-=\inf_{P\in\mathcal P}P(g>0)$, $p_f^+=\sup_{P\in\mathcal P}P(g>0)$로 표기할 수 있다. $\mathcal P$는 근거가 있는 주변 분포·의존성·경계조건들의 집합이다. $p_f^+>\varepsilon$인데 $p_f^-\le\varepsilon$이면 불확실한 분포 정보 탓에 판정을 확정하지 못한 것이지 실제 공정 실패가 확정된 것이 아니다.

**유효한 반대 조건:** 실제 결합분포를 잘 측정했다면 지나치게 넓은 p-box는 쓸모없는 보수성만 추가할 수 있다. 불확실성의 폭을 임의로 줄이는 대신 실측을 추가하거나 물리적 상관을 증명한다. 임의 분포 가정과 임의 무한 범위는 모두 금지.

## 3. stiff DAE와 FMI에서 놓치기 쉬운 계산 비용·수치오차

### 3.1 초기조건 재사용은 새로운 물성에 대해 보장되지 않는다

SUNDIALS IDA 공식 문서 §5.2.1–2(버전 6.7.0 문서에서는 §6.2)는 DAE의 초기값 및 초기 미분값이 $F(t_0,y_0,\dot y_0)=0$을 만족해야 함을 명시한다. BDF 방법의 차수 $q$는 1–5이며 매 적분 단계에서 비선형 대수계통을 푼다. https://sundials.readthedocs.io/en/latest/ida/Mathematics_link.html ; https://sundials.readthedocs.io/en/v6.7.0/ida/Mathematics_link.html

$$G(y_n)=F\left(t_n,y_n,\frac1{h_n}\sum_{i=0}^{q}\alpha_{n,i}y_{n-i}\right)=0,$$
$$J=\frac{\partial F}{\partial y}+\frac{\alpha_{n,0}}{h_n}\frac{\partial F}{\partial\dot y}.$$

$h_n$은 적분 간격 [s], $\alpha_{n,i}$는 무차원 BDF 계수, $y$는 각 상태의 물리 단위(K, kg, Pa 등), $J$는 해당 잔차에 대한 Jacobian이다. 계수는 시간간격 이력과 차수에 의해 정해지며 보편적인 고정 계수 범위로 다룰 수 없다.

공통 엔진이 정확한 state replay를 구현했다는 프로젝트 보고는 동일 조건 반복에 대한 근거다. 다른 재료 물성, 다른 분기 유량, 다른 형상에서 저장된 초기값을 그대로 쓸 수 있다는 근거는 아니다. FMI 3.0.2 §2.2.7.4 및 §4.2.1에서는 complete state get/set 및 algebraic loop 반복에서의 상태 복구를 다루며 해당 기능의 지원 여부는 capability flag에 의존한다. https://fmi-standard.org/docs/3.0.2/

TAKT 제안: 재생 분기마다 변경한 매개변수가 tunable인지, 재초기화·일관성 계산이 필요한지 확인하고, 저장 상태 복구 기능과 새 설정값에 대한 물리적으로 일관된 상태를 분리한다. 모델/FMU 버전, solver, tolerance, event mode, boundary path, 상태 소유자와 난수 상태를 기록한다.

### 3.2 FMU의 내부 허용오차가 결합 오차를 자동 제한하지 않는다

Sadjina, Kyllingstad, Skjong & Pedersen(2017), *Engineering with Computers* 33, 607–620은 power bond의 에너지 잔차로 비반복 co-simulation의 결합오차를 다룬다. 선형/비선형 감쇠를 갖는 quarter-car 문제에서 제안 방법으로 최대 93%의 오차 감소를 보고했다. 이는 특정 실험 결과의 최대치이며 우리 열·수분 시스템에서 93% 감소를 기대해도 된다는 의미가 아니다. https://doi.org/10.1007/s00366-016-0492-8 ; https://www.sintef.no/en/publications/publication/0198cc88d6f9-e165dba7-9e72-4d1a-b51b-d3f21422620f/

열 인터페이스의 양쪽 열유량이 각자 시스템으로 들어오는 방향을 양(+)으로 정의했다면 이상적으로 $\dot Q_A+\dot Q_B=0$이다. 잔차 정의의 TAKT 적용 예:

$$R_E(k)=\int_{t_k}^{t_{k+1}}(\dot Q_A+\dot Q_B)dt \quad [\mathrm J].$$

질량 인터페이스라면 $R_m(k)=\int(\dot m_A+\dot m_B)dt$ [kg]. 에너지·질량의 잔차를 각 모듈의 축적량, 외부 열원·물질원, 반응열까지 포함한 전체 balance와 별도로 기록한다. 잔차가 0이라는 것이 물리모델의 정확성 증명은 아니다. 반대로 수치상 잔차가 크면 UQ 범위를 물리적 변동으로 해석할 이유가 없다.

**제안 시험:** 같은 입력점에서 통신간격 $H,H/2,H/4$ [s] 및 내부 tolerance를 바꾸어 최종온도 [K], 수분 [kg], 구간 최대온도 [K], 목표 도달시간 [s], 제약부호를 비교한다. 이벤트 주변에서는 균일 시각 출력의 최댓값이 실제 수치해의 극값을 놓치는지 확인한다. FMI 3.0.2 §4.1.3은 불연속 출력·극값 전달 등을 위한 early return 기능을 설명한다. https://fmi-standard.org/docs/3.0.2/

### 3.3 비용의 정량식과 벤치마크 설계

실제 벽시계 시간의 자체 회계식을

$$C_{\rm total}=C_{\rm setup}+\sum_{i=1}^{N}(C_{{\rm init},i}+C_{{\rm int},i}+C_{{\rm retry},i})+C_{\rm fit}+C_{\rm confirm}$$

로 둔다. 모든 $C$는 wall-clock seconds 또는 동일 자원 기준 core-seconds로 명시하여 혼용하지 않는다. DAE 상태 수, 이벤트 수, Newton 반복, Jacobian 계산, linear solve, reject/retry 수를 함께 로그에 남긴다. 위 IDA 공식 문서는 초기조건 및 적분단계 비선형 풀이의 구체적인 계산을 뒷받침한다.

| 방법 | 비용이 커지는 조건 | 반증 시험 |
|---|---|---|
| MC/LHS | 각 불확실성 경로마다 초기조건 및 이벤트 풀이, 실패 재시도 | 평균뿐 아니라 p50/p95 시간 및 실패 수, 실제 확인 비용 |
| nonintrusive PCE | 높은 차원·차수, 매 후보마다 재학습, 불연속 경계 | 기저수·훈련수·독립 false-safe 비율 |
| intrusive PCE | 결합 계수 방정식이 커지고 기존 FMU의 black box 접근과 충돌 | 기존 해석기 대비 실제 총 비용 및 안정성 |
| interval | 의존·wrapping으로 분할 및 적분이 폭증 | 포락 폭, 미결정 영역, 실제 위반점 분리 |
| p-box | 분포/의존성 외부 탐색 및 내부 신뢰성 적분 | surrogate 포함 총 비용, 두 CDF 경계의 재확인 |

근거: https://doi.org/10.1016/j.jcp.2005.03.023 ; https://doi.org/10.1137/050638448 ; https://doi.org/10.1016/j.probengmech.2017.04.001 ; https://sundials.readthedocs.io/en/latest/ida/Mathematics_link.html . TAKT 동일 stiff DAE/FMU에서 네 방법을 동일 위험정확도 기준으로 비교한 실제 비용, 속도비, 적정 tolerance 범위: **not found**. 외부의 자동차 진동계, ODE 등의 시험값을 우리 공정에 전용하지 않는다.

## 4. 강건·확률제약 설정값: 추천 거부가 필요한 이유, 과도한 거부가 틀리는 이유

### 4.1 robust라는 이름은 무엇에 대한 robust인지 말해주지 않는다

Bertsimas & Sim(2004), “The Price of Robustness,” *Operations Research* 52(1), 35–53은 전통적인 강건 최적화가 지나치게 보수적일 수 있음을 출발점으로 삼아 불확실 계수의 동시 악화를 제한하는 예산형 접근을 제안한다. https://doi.org/10.1287/opre.1030.0065 ; https://www.mit.edu/~dbertsim/papers/Robust%20Optimization/The%20price%20of%20Robustness.pdf

정규화한 편차 $z_i$에 대해 $\mathcal U_\Gamma=\{z:|z_i|\le1,\sum_i|z_i|\le\Gamma\}$로 놓는 예가 있다. $\Gamma$는 무차원 불확실성 예산이며 $0\le\Gamma\le d$. 이 집합에서의 강건성은 물리적으로 허용한 변화 전체의 강건성과 같지 않다. 원 논문은 주로 선형 최적화 구조를 다루므로 arbitrary DAE 비선형 공정에서 같은 tractability나 확률 보장을 그대로 가져오지 않는다.

**자체 반례:** 입력 a,b가 [-1,1]이지만 물리적으로 항상 b=-a라면 제약 $a+b\le0$은 실제 입력집합 전체에서 만족한다. 그러나 상자 [-1,1]²를 쓰면 최대 2로 실패한다. 상자 강건 최적화가 feasible 후보를 모두 거부할 수 있으나 실제 문제는 가능하다. 반대로 실제 공동 변화가 가능한데 이를 금지하면 위험한 후보를 통과시킨다. 불확실성 집합의 정당성은 곧 보장의 범위다.

### 4.2 몇 개 모서리·시나리오만 확인하면 강건성이 증명된다는 오해

자체 반례: 무차원 불확실성 $\xi\in[0,1]$, 제약 $g(\xi)=\xi(1-\xi)-0.20$이면 양 끝에서 -0.20으로 통과하나 중앙 0.5에서는 +0.05로 실패한다. 따라서 두 습도 경계점에서 온도·수분을 충족한다고 해서 그 사이 모두 충족한다는 결론은 단조성/convexity 등 충분조건이 따로 입증되었을 때만 가능하다.

TAKT에서 검증할 식은

$$G(u)=\sup_{\xi\in\mathcal U}\max_j g_j(u,\xi).$$

모든 $g_j$는 양의 공정 스케일로 정규화한 무차원 제약으로 둔다. $G(u)\le0$에 대한 증명된 상한 $\bar G\le0$은 충분조건, 실제 위반점 $g_j>0$은 해당 후보의 반증이다. 국소 최적화 또는 표본 최대치가 0 이하인 것은 전체집합에 대한 증명이 아니다. 설정 공간 전체에 대해 $\inf_{u\in U}G(u)>0$이 입증된 때에만 명시한 수학 문제의 강건 불가능을 선언한다. 근거: Bertsimas & Sim의 불확실집합 개념 및 Garatti & Campi의 scenario 일반화. https://doi.org/10.1287/opre.1030.0065 ; https://doi.org/10.1007/s10107-024-02074-3

### 4.3 chance constraint의 분포 이동과 비볼록 scenario의 조건

Garatti & Campi(2025, online 2024), *Mathematical Programming* 209, 557–608, “Non-convex scenario optimization”은 기존 convex 중심 결과의 한계를 지적하고 non-convex wait-and-judge 이론을 확장한다. 다만 §1.1에서 시나리오들은 동일 확률공간의 i.i.d. 표본으로 기술되며, 새로운 일반화에도 알고리즘/복잡성에 대한 정리별 조건이 존재한다. 비볼록이므로 어떤 보장도 불가능하다는 주장은 부정확하지만, 아무 black-box 최적화 실행에 convex scenario 공식만 붙이면 보장된다는 주장도 부정확하다. https://link.springer.com/article/10.1007/s10107-024-02074-3

분포 $P$에서 $p_f\le\varepsilon$이라도 공급 상태가 다른 분포 $Q$로 변하면 같은 결론은 나오지 않는다. 자체 예: 드문 상태 A에서만 실패하는 후보의 $P(A)=0.005$, 새로운 환경에서 $Q(A)=0.05$이면 모델 자체가 같아도 위험은 10배다. 이는 예시이고 TAKT 측정값 아님.

분포강건 형태의 자체 적용식:

$$\sup_{Q:W(Q,\widehat P)\le\rho} Q(g(u,\Xi)>0)\le\varepsilon.$$

$W$는 선택한 비용거리에서의 Wasserstein 거리, $\rho$는 그 거리와 같은 단위(입력을 물리 스케일로 정규화하면 무차원), $\widehat P$는 경험분포. Mohajerin Esfahani & Kuhn(2018), *Mathematical Programming* 171, 115–166은 Wasserstein 모호성 집합의 최적화 및 가정 하의 유한표본 보장을 연구한다. 그러나 위의 불연속 chance indicator 및 stiff DAE에 관한 tractable reformulation을 자동 제공하는 것은 아니다. 분포반경 $\rho$를 임의 선택하거나 미래 환경이 그 집합에 실제 들어가는지 확인하지 않으면 보장이 비어 있다. https://link.springer.com/article/10.1007/s10107-017-1172-1

### 4.4 추천과 보류의 상태를 세분화

**TAKT 제안:** 기존 보고서의 infeasible/insufficient evidence 구분을 아래와 같이 구체화한다.

| 상태 | 필요한 근거 | 화면에서 허용할 표현 |
|---|---|---|
| 명목조건만 만족 | 명목 실행에서 제약 통과 | 탐색 후보, 운전 권고 아님 |
| 반증 발견 | 명시 집합 안 실제 위반점 | 해당 후보 강건하지 않음 |
| 계산/증거 부족 | 불능, 시간 예산, 통계 상한 부족, 넓은 포락 | 확인하지 못함 / 추천 보류 |
| 명시 문제의 불가능 증명 | 전역 하한/증명서 또는 문제 구조에서의 모순 | 선언한 집합·모델의 강건 후보 없음 |
| 조건부 강건성 확인 | 모든 집합에 대한 상한 또는 명시적 확률보장 | 선언된 모델·분포/집합에서만 통과 |
| 실운전용 결정지원 승인 | 위 통과 + 적용성·독립 검증·허용기준·위험별 리뷰 | 명시된 용도 내 추천 |

보류 후보에는 실패 조건, 증거가 부족한 이유, 추가 시험, 가능한 대안 설정값 및 필요한 사용자 결정을 표시한다. 제약 한계는 사후에 임의로 바꾸지 않는다. 근거: https://doi.org/10.1287/opre.1030.0065 ; https://doi.org/10.1007/s10107-024-02074-3 ; https://standards.nasa.gov/node/263 ; https://doi.org/10.1097/MAT.0000000000000996

## 5. 모델 형식 오차와 보정의 함정: 데이터가 많아도 물성이 틀릴 수 있다

### 5.1 Kennedy–O'Hagan의 식별 불능은 단순 구현 문제가 아니다

$y_{\rm obs}(x)=M(x,\theta)+\delta(x)+e(x)$에서 $\theta$는 물성 매개변수, $\delta$는 model discrepancy, $e$는 관측오차이다. 모든 항은 관심량의 동일 단위(K, kg, Pa 등)를 사용한다.

임의의 $\theta'$에 대해 $\delta'(x)=\delta(x)+M(x,\theta)-M(x,\theta')$로 정의하면 관측모형이 동일하다. discrepancy에 충분한 자유가 있으면 관측자료만으로 물성과 오차항을 분리하지 못한다. 자체 대수적 반례이며 특정 prior를 적용한 결과는 아니다.

Tuo & Wu(2015), *Annals of Statistics* 43(6), 2331–2352, “Efficient Calibration for Imperfect Computer Models”은 KOH 계열 보정에서 불완전 모델의 매개변수 추정이 부적절해질 수 있다는 이론적 문제를 다루며 $L_2$ calibration을 제시했다. https://doi.org/10.1214/15-AOS1314 ; https://arxiv.org/abs/1507.07280

$$\theta^\ast=\arg\min_{\theta}\int_{\mathcal X}[f_{\rm real}(x)-M(x,\theta)]^2 w(x)\,dx.$$

여기서 $w$는 정규화한 설계분포 밀도, $\theta^\ast$는 해당 용도에 가장 잘 맞는 투영값이다. 원 논문의 $L_2$ 목적 개념에 가중 용도 분포를 도입한 본 보고서의 일반화다. 오차가 있는 축약모델에서 $\theta^\ast$가 독립 측정한 진짜 확산계수 [m²/s] 또는 접촉열저항 [m² K/W]와 일치할 이유는 없다. 보정값에 physical/material property 라벨을 자동으로 붙이지 말고 effective/calibrated parameter로 구분한다.

Plumlee(2017), *Journal of the American Statistical Association* 112(519), 1274–1285는 편향 prior를 모델 매개변수 gradient에 직교하도록 구성하는 보정 접근을 제안한다. https://doi.org/10.1080/01621459.2016.1211016 . 식별을 개선하는 가정이지 모든 외삽에서 물리적 진실을 증명하는 절차가 아니다.

**자체 열모델 반례:** $C\dot T=P-hA(T-T_a)$, $C$ [J/K], $P$ [W], $h$ [W/(m² K)], $A$ [m²], $T,T_a$ [K]. 관측이 정상상태 온도 $T_\infty=T_a+P/(hA)$뿐이면 열용량 $C$는 아예 식별되지 않는다. $A$도 모르면 $hA$ [W/K]라는 곱만 식별된다. 과도 응답이나 독립 형상·물성 측정 없이 C와 h를 각각 정확한 값으로 발표하면 안 된다. 이 예시는 에너지 balance 가정에서 직접 유도한 것이며 실제 계수 범위가 아니다.

### 5.2 모델 평균화가 '여러 모델의 틀림'을 가려주는 경우

Yao, Vehtari, Simpson & Gelman(2018), *Bayesian Analysis* 13(3), “Using Stacking to Average Bayesian Predictive Distributions (with Discussion)”은 M-open(참 생성모델이 목록에 없는 상황)에서 BMA가 목록 안의 가장 가까운 모델 하나로 집중할 수 있으며, 논문의 Gaussian mixture 등 예제에서 predictive stacking이 더 좋은 예측을 보이는 경우를 보였다. BMA가 참모델을 포함한 적절한 문제에서도 실패한다는 뜻은 아니다. https://doi.org/10.1214/17-BA1091 ; https://sites.stat.columbia.edu/gelman/research/published/stacking.pdf

BMA는 $\sum_k w_k p_k(y|D)$로 모델을 섞지만, 분산 분해는

$$\operatorname{Var}(Y)=\sum_k w_k\sigma_k^2+\sum_k w_k(\mu_k-\bar\mu)^2.$$

$\bar\mu=\sum_k w_k\mu_k$이다. 후보 모두 동일한 물리항을 누락하면 두 번째 항이 작더라도 공통 편향은 남는다. 자체 반례: 모델 두 개가 모두 일정하게 2 K 낮은 온도를 예측하고 다른 오차는 없으면 모델 간 분산은 0 K²여도 현실 편향은 -2 K다.

Stacking은 예를 들어

$$\max_{w_k\ge0,\ \sum_k w_k=1}\sum_{i=1}^n
\log\left(\sum_k w_k p_k(y_i|D_{-i})\right)$$

와 같은 교차검증 기반 log-score 조합을 사용한다. 출처: 위 Yao et al. 논문. 단, 인접 시간점 leave-one-out으로 미지 재료·형상 예측을 보장하지 못한다. TAKT에서는 배치·재료군·형상군·운전모드를 통째로 제외한 검증 분할을 우선 검토한다. 독립 비교자료가 거의 없는 현재 상황에서 BMA/stacking의 가중치를 정확도 증거로 승인하지 않는다.

### 5.3 독립 검증의 실제 부정 결과: FDA 블라인드 CFD

Ponnaluri, Hariharan, Herbertson, Manning, Malinauskas & Craven(2023; online 2022), *Annals of Biomedical Engineering* 51, 253–269, FDA benchmark blood pump. 참가자들은 측정자료를 보지 않고 제공받은 형상·물성·경계정보로 예측했다. 24개 CFD 제출 결과가 있었으나 모든 운전조건에서 모든 관심량을 정확히 예측한 참가자는 없었다. 용혈 결과를 제출한 8개 참가자 중 다수 조건에서 절대 유리혈색소 농도를 정확히 예측한 사람은 1명뿐이었다. 상대적인 용혈 비교에는 더 성공적이었지만 이는 절대 정확도와 다르다. https://pubmed.ncbi.nlm.nih.gov/36401112/ ; https://doi.org/10.1007/s10439-022-03105-w

공식 FDA 연구 포스터에 따르면 시험은 6개 운전조건, 관심량은 pressure head·velocity field·hemolysis이며, mesh cell 수는 0.53–76.5 million이었다. 압력 결과의 분산이 컸고 격자해상도 및 정상/비정상 방식과의 명확한 관계가 보이지 않은 결과가 보고되었다. FDA 포스터에서는 속도장 예측오차가 mesh size/난류모델과 강하게 상관되지 않은 결과도 확인된다. 이는 해당 실험의 부정 관측이지 수치해석 정밀도가 언제나 무의미하다는 뜻이 아니다. https://www.fda.gov/media/171092/download

특히 최종 생물학적 관심량이 맞는데 그 중간 유동장/압력이 부정확할 수도 있었다. TAKT의 잔류수분 최종값 하나가 맞는다고 온도 이력·물질 이동·잠열 교환이 맞았다고 볼 수 없다. 총 유량이 맞더라도 각 분기의 유량과 압력손실은 따로 확인할 필요가 있다. 이 적용은 FDA 결과를 이용한 유추이다.

### 5.4 실험 데이터 역시 기준점의 불확실성을 가진다

Hariharan et al.(2011), *Journal of Biomechanical Engineering* 133(4), 041002, FDA benchmark nozzle의 3개 독립 실험실 PIV 비교: throat Reynolds number 500–6500. 층류 Re=500 및 난류 Re≥3500에서 대부분 위치의 실험실 간 속도 불확실성이 약 10%였으나 전이조건 Re=2000에서는 출구 jet 크기 및 속도의 불확실성이 약 60%까지 증가했다. 유량·점도 등 시험매개변수 변동을 5% 미만으로 줄이고 입구 난류 수준을 맞추는 경우 약 15%까지 줄일 수 있다고 분석했다. 이 숫자들은 논문의 노즐/측정 조건에 해당하며 일반 공장 배관의 보정 오차가 아니다. https://pubmed.ncbi.nlm.nih.gov/21428676/ ; https://doi.org/10.1115/1.4003440

$$Re=\rho VD/\mu,$$

$\rho$ [kg/m³], $V$ [m/s], $D$ [m], $\mu$ [Pa·s], Re 무차원. 여기서는 노즐 throat 기준이다. 위 Re 경계를 3D 배관·인접 엘보·다상 공정의 보편 경계로 재사용하지 않는다.

**비교 실패의 판정:** $E_i=y_{\rm sim,i}-y_{\rm obs,i}$ [관심량 단위]와 RMSE $=\sqrt{n^{-1}\sum_i E_i^2}$는 보고할 수 있으나, 측정 불확실성과 수치오차, 사전 허용오차 $\tau$가 없으면 그 RMSE로 합격을 선언할 수 없다. 측정/수치 불확실성들이 독립이고 표준불확실성으로 주어졌다는 조건에서 $\sqrt{u_{\rm exp}^2+u_{\rm num}^2+u_{\rm inp}^2}$를 비교용 표준불확실성으로 정의할 수 있다. 상관되면 covariance 항을 추가한다. 이 값은 model discrepancy 전체의 상한이 아니다. 출처: https://www.bipm.org/en/doi/10.59161/jcgm100-2008 ; https://doi.org/10.2172/780290

석고 흡습 데이터에 대한 내부 보고 RMSE 0.832 g(첫 humidification endpoint)은 자체 실험 비교 값이며 여기서 재계산하지 않았다. 이 결과를 탈습·열결합·다른 다공재의 오차 범위로 외삽하는 근거는 not found. 37개 데이터와 1,202개 시계열 지점으로 실제 독립 반복 횟수, 수분 측정오차, 배치별 오차, 사전 허용오차를 산정하는 근거 또한 not found.

## 6. 신뢰도 등급과 외삽 경고의 실패: NASA, Sandia, ASME

### 6.1 Columbia 공식 사고 조사: 한 항목의 범위 초과도 결과를 무효화할 수 있다

Columbia Accident Investigation Board(2003), Report Volume I, p.145의 Crater equation parameter limits 표는 다음 사례를 기록한다. 모델의 d(충돌체 직경) 적용 범위는 0.4–2.0 inch였으나 STS-107 해석에서 6 inch였다(검증 상한의 3배, 표의 직접 계산). 조사보고서는 작은 물체에 대한 보수적 예측 경험을 큰 물체로 외삽한 판단 및 관련 불확실성·가정 전달 부족을 지적했다. 이는 사고 전체 원인을 단일 모델로 축소하는 설명이 아니다. https://www.nasa.gov/wp-content/uploads/static/history/columbia/reports/CAIBreportv1.pdf

공정 독립형 엔진에서는 이와 같은 잘못된 일반화가 직선 배관→임의 3D 배관, 단일 엘보→인접 엘보, 고정 유량→가변 유량, 일정 단면 반응→임의 표면 반응, 등온 흡습→열결합 탈습으로 나타날 수 있다. 이는 현재 열린 항목에 대한 반증 가설이며 실제 TAKT에서 그 실패가 발생했다는 주장은 아니다.

**검증 거리만으로 부족한 수학 반례:** 두 변수의 검증 영역이 $(0,0)$, $(1,1)$ 두 점의 연결선에 불과하면 $(0,1)$은 각각의 min/max 안이지만 joint support 밖이다. 반대로 검증점에 매우 가까워도 열원 종류·상변화·위상 연결이 바뀌면 스칼라 거리가 작다는 이유로 같은 검증범위를 부여할 수 없다.

자체 지표로 $d_j^{\rm outside}=\max(0,L_j-x_j,x_j-U_j)/s_j$를 사용하되, $s_j>0$은 해당 변수 단위로 기록한 사전 허용 스케일, 결과는 무차원이다. 범주형 topology/material/regime 및 QOI 일치 여부는 거리와 분리하고, joint validation support를 함께 표시한다. 보편적인 물리 외삽거리 또는 등급 전환 cutoff: not found. 적용성 개념의 근거: https://doi.org/10.2172/780290 ; https://www.nasa.gov/wp-content/uploads/static/history/columbia/reports/CAIBreportv1.pdf

### 6.2 세 표준의 의미를 뒤집지 말 것

| 제도 | 확인 가능한 공식 범위 | 금지해야 할 오독 |
|---|---|---|
| NASA-STD-7009B, 2024-03-05, NASA technical standards | 프로그램/프로젝트의 승인된 acceptance criteria와 모델 개발·사용 단계의 신뢰성 평가를 규정. https://standards.nasa.gov/node/263 | 7009 체크리스트 통과 = 모든 입력에서 실물 정확도 보장 |
| Sandia PCMM, Oberkampf, Pilch, Trucano, 2007, SAND2007-5948 | 형상·물리·코드검증·해 검증·모델 validation·UQ의 6축, 각 4단계. 원 보고서는 예측정확도나 공학 요구 충족을 직접 평가하지 않는다고 명시. https://doi.org/10.2172/976951 ; https://www.sandia.gov/research/publications/details/predictive-capability-maturity-model-for-computational-modeling-and-simulat-2007-10-01/ | 성숙도 65/100 = 정확도 65% 또는 PCMM 65% |
| ASME V&V 40-2018 | 의료기기 대상으로 모델 의존도와 잘못된 결정의 결과를 기준으로 V&V 근거의 적정성 판단. 공식 설명은 정량 신뢰도 계산법 자체를 제시하지 않는다고 명시. https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices | 모든 공정에 단일 수치 신뢰도를 자동 매김, 의료기기용 표준 준수 인증으로 홍보 |

Morrison, Hariharan, Funkhouser, Afshari, Goodin & Horner(2019), *ASAIO Journal* 65(4), 349–360은 동일한 centrifugal blood pump 모델을 두 개의 context of use에 적용하여 서로 다른 위험 수준이 요구하는 V&V 활동 및 증거의 차이를 설명했다. 따라서 한 모델의 성숙도가 높아졌다고 모든 사용목적에서 같은 등급을 받는 것은 아니다. https://doi.org/10.1097/MAT.0000000000000996

정량 모델 신뢰도의 공통 정확도 변환, NASA/Sandia/ASME 평가자의 일치율을 TAKT에 적용할 수 있는 독립 실증 결과, 세 제도를 동일 4단계로 치환했을 때의 오류율: **not found**. ASME 전체 유료 원문 세부 조항은 이번 조사에서 독립 확인되지 않았다. 공식 설명과 저자 적용 논문에 근거하여 범위를 제한한다.

### 6.3 E0–E3를 결과별 게이트로 운영

기존 P05의 자체 E0–E3를 유지하되, 이번 조사에서는 다음의 반증 우선 승격 조건을 추가한다. 공식 NASA/ASME/PCMM 등급과 1:1 동일하지 않다.

| 자체 등급 | 반증 기준 및 제한 |
|---|---|
| E0 근거 부족 / 추천 보류 | 주요 모델형식 또는 범주형 적용범위 불명, 필수 해석 불능, 자료 부족. 명목 계산을 보여줄 수 있으나 운전 권고 없음 |
| E1 탐색용 | 수치 검증·제한된 비교 결과는 존재하나 실물 독립 검증 부족. 조건부 UQ를 보여주며 현장 자동 적용 금지 |
| E2 의사결정 지원 | 적용 목적과 관심량에 대응하는 독립 비교, 사전 허용오차 및 중요 물리 검증, 후보 독립 확인, 수치/대리모델 오류 및 자료 품질 확인 |
| E3 한정 용도에서 강한 근거 | 위험에 맞춘 추가 실험과 독립 리뷰, 명시된 검증 영역의 작동 조건/제약별 기준 충족, 지속 피드백 및 변경 통제 |

안전/품질에 필수인 검증축은 평균점수로 보상하지 않는다. 모든 축이 무조건 동일하게 중요하다는 의미도 아니다. 해당 COU에 무관함을 문서화한 축은 N/A와 사유를 붙인다. 등급과 별도로 결정 상태(추천/조건부 후보/보류)를 저장한다. 현재 독립 실험 정확도 채택이 없다는 내부 전제에 따르면 실제 운전 설정값에 대한 E2/E3 자동 부여는 하지 않는다. 이 판정은 본 보고서의 보수적 자체 권고이며 표준 인증 판정이 아니다. 근거: https://standards.nasa.gov/node/263 ; https://doi.org/10.2172/976951 ; https://doi.org/10.1097/MAT.0000000000000996

## 7. 사용자 화면: 구간을 보여주면 오히려 더 잘못 결정할 수 있다

### 7.1 documented misinterpretation

Hofman, Goldstein & Hullman(2020), ACM CHI 2020 paper 327, “How Visualizing Inferential Uncertainty Can Mislead Readers About Treatment Effects in Scientific Results”는 95% CI와 95% PI를 비교하는 두 실험을 실시했다. 첫 실험은 2,400명을 모집했고 중복 제거 후 2,351명, 사전 등록한 attention check 제외 후 분석 1,743명이었다. CI를 본 참가자는 PI를 본 참가자보다 개별 결과 효과를 과대평가했고 더 높은 지불의사를 나타냈다. 두 번째 실험에서도 평균 추정 불확실성의 표시는 개별 결과의 변동을 과소평가하게 했다. 이는 온라인 일반 참가자 연구이지 TAKT 현장 엔지니어에 대한 직접 실험은 아니다. https://www.dangoldstein.com/papers/Hofman_Goldstein_Hullman_Visualizing_Uncertainty_Mislead_Scientific.pdf ; https://doi.org/10.1145/3313831.3376454

Matzen, Howell, Trumbo & Divis(2023), *IEEE Computer Graphics and Applications* 43(5), 72–82는 산불 대피 선택 과제에서 시각적인 위험표현과 수치적 자연빈도 표현이 서로 다른 의사결정 패턴을 만들었다고 보고한다. 화면의 표현 방식 자체가 중립적이지 않다는 근거다. 제조 현장에 대한 정량적 효과의 전용은 금지. https://pubmed.ncbi.nlm.nih.gov/37527307/ ; https://doi.org/10.1109/MCG.2023.3299875

**수학 예시:** 독립 정규변동, 알려진 표준편차 $\sigma=2$ K, $N=100$에서 표본평균의 표준오차 $\sigma/\sqrt N=0.2$ K, 정규 근사 95% 평균 신뢰구간 반폭 0.392 K이다. 모집단 평균을 안다고 가정한 개별 결과의 중앙 95% 반폭은 3.92 K이다. 실제 평균도 추정했다면 다음 관측 예측에는 평균 추정오차도 포함한다. 어떤 값도 TAKT 계측값이 아니다. 화면에 ±0.392 K만 보이면 사용자가 개별 제품이 그 범위에 든다고 착각할 수 있다. 출처: Hofman et al. 논문의 inferential vs outcome uncertainty 구분 및 https://itl.nist.gov/div898/handbook/pmd/section5/pmd512.htm

### 7.2 기술자가 필요로 하는 정보와 실제 현장 근거를 분리

NASA-STD-7009B의 의사결정용 credibility products, 적용 목적별 근거 및 한계의 전달 원칙은 결과 맥락에 필요한 근거를 함께 보여주는 설계에 적절하다. https://standards.nasa.gov/node/263 . 다만 TAKT 현장 작업자 또는 제조기술자에게 어떤 표·거리·색이 최선인지 직접 비교한 연구와 사용자 이해율: not found. 아래는 HCI 반례를 적용한 자체 UI 제안이며 실제 현장 평가가 필요하다.

| 보여줄 필드 | 반드시 구별할 의미 |
|---|---|
| 설정값과 적용 목적 | 후보와 승인된 권고, 모델/FMU 버전 및 공정·재료·형상 |
| 결과 범위 | 시뮬레이션 조건부 결과 분위수, 물리적 구간포락, 개별 공정 예측구간, 평균 추정 신뢰구간을 별도 표시 |
| 목표 만족 근거 | joint failure, 시간 경로 제약, 분모(전체 시도), 물리 실패와 미확인 수, 통계 상한 및 신뢰수준 |
| 주요 불확실성 원천 | 입력 분포에서의 총효과 및 순위 안정성, model-form uncertainty의 존재 여부; 미측정이면 미측정 |
| 검증 적합성 | 가장 가까운 실측 비교 사례, 시험 범위/경로/형상/QOI, 범위 초과량, 검증하지 않은 항목 |
| 수치 계산 증거 | 시간간격 정밀화, 잔차, 도달 종료시간, 해석불능, 대리모델 오류 |
| 등급 및 결정 상태 | E0–E3를 정확도 %로 읽지 않게 문장으로 표시, 설정값 적용 여부 별도 |

화면 예시(실제 숫자가 없는 현재 상태): **실운전 추천 보류 — 독립 검증 미채택.** 탐색용 설정값: 계산한 후보만 표시. 시뮬레이션 조건부 범위: 입력 분포 근거 및 계산이 확보된 경우에만 표시. 실물 개별 제품 예측구간: not found. 우세한 불확실성: 민감도 분석을 실제로 실행하기 전 미판정. 검증 거리: 테스트 조건의 원시 metadata가 확보되기 전 산출 불가. 사용자에게 빈칸을 그럴듯한 %로 채우지 않는다.

추천 버튼/내보내기에서도 목적 외 사용을 경고하고, 낮은 등급을 작은 주석으로만 숨기지 않는다. 이는 Columbia 조사에서 확인된 정보 전달 실패와 HCI 실험 결과를 고려한 제안이다. https://www.nasa.gov/wp-content/uploads/static/history/columbia/reports/CAIBreportv1.pdf ; https://doi.org/10.1145/3313831.3376454

## 8. TAKT용 최소 반증 시험 계획

**선행:** 검증 전에 관심량(최종 및 경로), 허용오차, 측정오차, 실패율 한계, 판단 신뢰수준, 계산 예산, 적합한 공정 COU, 승인자, 모델/데이터 버전을 고정한다. 사용자가 수치 허용치를 지정하지 않았으므로 임의의 보편 합격선을 설정하지 않는다. 공정별 허용오차: not found.

| 시험 ID | 반증 가설 / 실제 시험 | 실패하면 |
|---|---|---|
| C01 입력의존 | 동일 원천 오차 및 습도·유량 경로를 같이 바꾸기; OAT와 global ranking 비교 | 주요 입력 누락·순위 변동 기록, 추천 보류 |
| C02 PCE | 변화 경계 양측에서 학습과 독립인 full FMU 비교, false-safe/제약 최대 오차 | 전역 surrogate 승인 금지; 분할 또는 직접 계산 |
| C03 interval | 동일 변수 공유 및 상태 correlation 유지 여부, 포락이 너무 넓은 경우 witness 탐색 | 수학적 infeasible 선언 금지 |
| C04 p-box | 독립 가정과 가능한 공동변화의 확률상한 비교 | 분포근거 부족이면 확률 추천 보류 |
| C05 coupling | 내부 tolerance와 macro-step을 각각 변화시켜 에너지·질량 잔차 및 제약부호 비교 | 결합/수치 오차 먼저 해결 |
| C06 checkpoint | 동일 입력 replay와 변경 물성·경계조건 초기화 테스트를 분리 | 새 설정값에서 상태 재사용 금지 또는 재초기화 |
| C07 robust | 두 선언 경계 사이 및 시간변화의 내부 위반점 공격 탐색 | 발견된 후보 탈락, 미발견은 보장 아님 |
| C08 chance | 사전 고정한 최종 후보를 fresh i.i.d. 시나리오에서 확인, 실패 및 불능 모두 기록 | 실패상한 초과/미결정이면 보류 |
| C09 calibration | 보정 매개변수 prior 및 discrepancy 형식 변경, 독립 물성 및 과도 응답 대조 | effective parameter로 격하하고 외삽 사용 제한 |
| C10 independent | 배치·운전조건·형상별 블라인드 시험. 중간 물리와 최종 관심량 모두 사전 허용치로 평가 | 해당 COU E2/E3 승격 금지 |
| C11 communication | 기술자에게 CI/PI/포락, 표본 성공률, E등급 의미를 묻고 실제 설정 선택 평가 | 오독되는 표시 수정, 자동 적용 기능 보류 |

근거: C01 https://doi.org/10.1016/j.envsoft.2019.01.012 ; C02 https://doi.org/10.1016/j.jcp.2005.03.023 ; C03 https://doi.org/10.1137/050638448 ; C04 https://www.cs.utep.edu/vladik/2003/sandia03.pdf ; C05 https://doi.org/10.1007/s00366-016-0492-8 ; C06 https://fmi-standard.org/docs/3.0.2/ ; C07 https://doi.org/10.1287/opre.1030.0065 ; C08 https://doi.org/10.1001/jama.1983.03330370053031 ; C09 https://doi.org/10.1214/15-AOS1314 ; C10 https://doi.org/10.1007/s10439-022-03105-w ; C11 https://doi.org/10.1145/3313831.3376454 .

### 8.1 현재 확인 범위별 시험 예시(권고, 실행하지 않음)

| 현재 내부 확인 내용 | 우선 반증 시험 |
|---|---|
| 진공 pump-down 및 포트 | 압력 시간 이력/펌프 유량, 경계 누설·regime 전환에서 재검증; 목표 압력 도달시간과 최저압력 |
| 접촉 열회로 | 접촉조건 바꾼 열응답과 독립 재료물성; 온도 최대값과 공간별 온도 |
| 다공재 건조 | 초기 수분/습도 경로/온도 교차시험; 흡습·탈습, 질량수지와 잠열 |
| 고정 총유량 10 g/s 재순환 및 평면 배관(내부 브리프) | 3D 연결·인접 엘보·가변 물성/유량에 대해서는 신규 범주로 시험, 분기별 압력손실 |
| 표면 반응 및 일정 단면 blind channel | 형상 위상 및 반응열/공급을 추가한 외삽 시험, 국소 농도 및 열수지 |
| 정확 상태 복구 | 완전히 동일한 replay와 매개변수 변화 후 일관성 있는 재시작을 별도 평가 |

이 목록은 프로젝트 브리프의 열린 범위를 시험으로 바꾼 자체 설계이다. 일반 문헌 근거: https://doi.org/10.2172/780290 ; https://doi.org/10.1007/s10439-022-03105-w ; https://fmi-standard.org/docs/3.0.2/

## 9. 계수·정량 범위의 한계 및 조사 제약

| 요청된 수치 | 확인 결과 |
|---|---|
| DAE BDF 차수 | IDA 1–5(무차원 정수), 공식 문서 §5.2.2. https://sundials.readthedocs.io/en/latest/ida/Mathematics_link.html |
| 노즐 실험 Re 및 속도 관련 불확실성 | Re 500–6500, 특정 층류/난류에서 약 10%, 전이에서 약 60%, 제어 개선 후 약 15%. https://pubmed.ncbi.nlm.nih.gov/21428676/ |
| 결합오차 개선 | quarter-car의 특정 시험에서 최대 93% 개선. https://doi.org/10.1007/s00366-016-0492-8 |
| 실제 공정 확산계수 [m²/s], 접촉열저항 [m²·K/W], 열전달계수 [W/(m²·K)], 물성 간 covariance | 개별 재료·장비·온도와 측정법이 정해지지 않은 현재 맥락에 적용 가능한 보편 범위: not found |
| 실제 inlet humidity 시계열 상관시간 [s], 유량 변동 [kg/s], 센서 bias [K], model discrepancy [K 또는 kg] | TAKT용 독립 측정 근거 not found |
| FMI macro-step [s], solver tolerance, 공정별 허용온도 오차 [K] 및 허용수분 오차 [kg]의 공통 승인값 | not found |
| PCE/MC/interval/p-box의 TAKT 속도 비교 및 재현 실패 빈도 | not found |
| NASA/PCMM/ASME의 4단계 공통 점수변환, 등급별 예측성공률 | not found |
| 동일 공장 엔진 전체를 대상으로 한 독립 재현 및 실운전 설정값 비교시험 | not found |
| TAKT 제조 현장 기술자의 불확실성 UI 오독률과 최적 표시법 | not found |

원문 확인 방법: 일반 웹 검색으로 학술지·저자 공개본·공식 기관 페이지·표준 문서와 공식 PDF를 확인했다. Saltelli, Wan–Karniadakis, Neher 등은 출판사 접근 제한이 있어 공개 원문 또는 기술보고서의 텍스트 및 초록을 대조했고, 일부 PDF 페이지 렌더링은 캐시 오류로 확인하지 못했다. Columbia 보고서 p.145와 FDA 포스터, Hofman 논문 첫 페이지 및 Bertsimas–Sim 논문 첫 페이지는 페이지 이미지까지 확인했다. 일부 PubMed 원문 열기는 reCAPTCHA로 제한되어 FDA 논문의 공개 초록·공식 포스터 자료와 저자/DOI 정보를 사용했다. ASME V&V 40 유료 전문은 독립 확인하지 않았다. 전체 문헌의 체계적 메타분석이나 공정 모델 직접 실행은 수행하지 않았다. 따라서 부정 사례는 각 적용 조건의 반례이지 전체 기법의 평균 실패율로 해석하지 않는다.

## 10. 무엇이 바뀌어야 하는가 — 최종 권고표

| 이 시각으로 바뀌는 TAKT의 최소 설계 | 뒷받침 원문 URL |
|---|---|
| OAT 순위와 많은 MC 표본을 정확도의 증거로 보지 말고 결합 입력 및 누락 물리 탐색을 별도 시험 | https://doi.org/10.1016/j.envsoft.2019.01.012 ; https://doi.org/10.2172/780290 |
| 표본 0실패도 단측 실패확률 상한을 표시하고 불능·미확인을 분모에 남김 | https://doi.org/10.1001/jama.1983.03330370053031 ; https://fmi-standard.org/docs/3.0.2/ |
| PCE의 평균 정확도가 아닌 경계 false-safe 시험을 승격 조건으로 둠 | https://doi.org/10.1016/j.jcp.2005.03.023 |
| interval/p-box의 과대포락·결합 의존성 미확인을 별도로 기록; 과도한 보수성과 확률 과신 모두 거부 | https://doi.org/10.1137/050638448 ; https://www.cs.utep.edu/vladik/2003/sandia03.pdf ; https://doi.org/10.1016/j.probengmech.2017.04.001 |
| FMU 정상 종료/재생과 물리 정확도를 분리하고 초기화·통신간격·보존잔차 시험 추가 | https://fmi-standard.org/docs/3.0.2/ ; https://sundials.readthedocs.io/en/latest/ida/Mathematics_link.html ; https://doi.org/10.1007/s00366-016-0492-8 |
| 유한 시나리오 통과를 전역 강건성으로 발표하지 않고 집합·분포 변경에 따른 결과와 보류 이유 기록 | https://doi.org/10.1287/opre.1030.0065 ; https://doi.org/10.1007/s10107-024-02074-3 ; https://doi.org/10.1007/s10107-017-1172-1 |
| 보정 물성의 비식별성과 모델 공통 편향을 시험하며 독립 실험 없는 model averaging 범위를 실물 범위로 부르지 않음 | https://doi.org/10.1214/15-AOS1314 ; https://doi.org/10.1080/01621459.2016.1211016 ; https://doi.org/10.1214/17-BA1091 |
| 중간 물리와 최종 관심량 모두에 사전 허용기준을 둔 블라인드 검증; 전이조건 시험의 재현성 확인 | https://doi.org/10.1007/s10439-022-03105-w ; https://doi.org/10.1115/1.4003440 |
| 용도·위험별 E0–E3 증거 게이트를 쓰고 단일 성숙도 평균/정확도 퍼센트 금지 | https://standards.nasa.gov/node/263 ; https://doi.org/10.2172/976951 ; https://doi.org/10.1097/MAT.0000000000000996 |
| 검증 범위 초과를 항목별·형상별로 드러내고 중요한 외삽은 실운전 추천 차단 | https://www.nasa.gov/wp-content/uploads/static/history/columbia/reports/CAIBreportv1.pdf ; https://doi.org/10.2172/780290 |
| 개별 결과 예측범위·평균 신뢰구간·확률상한·모델 근거를 분리하고 기술자의 실제 이해를 시험 | https://doi.org/10.1145/3313831.3376454 ; https://doi.org/10.1109/MCG.2023.3299875 |
