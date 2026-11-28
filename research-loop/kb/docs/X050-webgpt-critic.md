---
id: X050-webgpt-critic
question_id: X050
domain: quality-metrology-maintenance
source: webgpt-critic
title: 예방정비로 절단된 고장 데이터의 평가
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #27 — 정비 때문에 고장이 관측되지 않는 설비를 정상 표본으로 간주해 예지 모델을 과대평가하지 않도록 해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X050 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X050 반증 보고서 — 예방정비가 관측 고장을 지워 버릴 때 예후 평가가 실패하는 조건

조사일: 2026-11-28. 대상: 생산라인 설비·소모품의 고장 예후, 예방정비, 검사/계측 변경 및 생산능력. GitHub master의 기존 일반 조사본을 열람했다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X050/webgpt.md, blob SHA ebabafe8bc3bc92a4a6940f52c0148064c345173). 기본 생존분석·NASA 목록·무작위 학습자료 검열·Scania/광산 사례를 반복하는 대신, 기존 권고가 실패하는 조건과 반대 결론의 성립 조건을 조사한다. Deep Research는 사용하지 않았다.

구분: **[확립]** 명시된 조건에서의 수학적 결과 또는 원자료에서 확인된 사실; **[통상]** 사용되는 방법이나 관례, 타당성 보증은 아님; **[실증·제한]** 특정 연구의 결과; **[논쟁/조건부]** 식별 가정·외삽·정의에 의존; **[제안/유도]** TAKT를 위한 실험 계약 및 산술·수학적 도출이며 실제 산업 측정값 아님. not found는 이번 검색에서 확인하지 못한 근거를 뜻하며 부존재를 뜻하지 않는다.

## 0. 결론: IPCW를 구현했다고 합격시키면 안 된다

예방정비에서 관측된 고장 수가 줄었다고 해서 무정비 고장 예측의 정확성이나 정비의 인과효과가 입증되지는 않는다. 제거한 부품의 무정비 고장시각은 관측되지 않는다. Tsiatis(1975, PNAS)의 경쟁위험 비식별성 정리 및 Bedford(2004, Quality and Reliability Engineering International)의 예방정비 적용 논의는 이것이 단순한 표본 부족 문제가 아님을 보여준다. https://doi.org/10.1073/pnas.72.1.20 ; https://doi.org/10.1002/qre.565

Kvamme·Borgan(2023, JMLR)은 종료시각이 공변량으로 예측 가능한 행정적 검열에서도 IPCW가 참 분포보다 잘못된 생존함수에 유리한 점수를 줄 수 있음을 모의실험으로 보였고, 실제 고객이탈 자료에서 평가 방식에 따른 순위 불일치를 보고했다. https://jmlr.org/papers/v24/19-1030.html

| 우선순위 | 실패 조건 | 기존 조사본에 추가할 검증 |
|---|---|---|
| P0 | 고위험층 전부 예방교체 | G=0이면 비식별 표시, 무가정 성능차 상·하한 |
| P0 | 정비를 고장 라벨로 대치 | 작업자 정책이 아니라 독립 기능고장과 비교 |
| P0 | 알려진 판 종료와 위험 기반 정비를 혼합 | 행정 Brier 대조, 정책확률별 IPCW |
| P0 | 가중치 오지정·폭발·절단 | 동일 평가 가중, 분포 이동 및 숨은 교란 스트레스 시험 |
| P1 | NASA 순위 우수성을 현장 정비 효과로 해석 | 합성 평가기 검증과 현장 라벨/생산능력 검증 분리 |

근거: https://doi.org/10.1073/pnas.72.1.20 ; https://jmlr.org/papers/v24/19-1030.html ; https://doi.org/10.1371/journal.pone.0318349 ; https://doi.org/10.36001/ijphm.2014.v5i2.2236 ; https://doi.org/10.1145/2018673.2018676 . 우선순위 및 검증 항목은 본 보고서의 제안이다.

## 1. 고장·개입을 구별해도 답이 나오지 않는 이유

### 1.1 사건 및 시각의 정의가 실패하는 경우

[제안] 검증 단위는 물리 부품 설치부터 기능고장·예방제거·추적 종료까지의 수명 episode다. 시간 단위는 운전시간(h), cycle 또는 tick으로 고정한다. 예측 발행시점 $s$, 미래 길이 $h>0$, 평가 마감 $u=s+h$; $T^0$는 예측시점 이후 지정된 예방정비를 하지 않았더라면의 기능고장 시각, $M$은 실제 수명을 바꾸는 첫 개입 시각, $D$는 추적 종료, $C=\min(M,D)$, $Y=\min(T^0,C)$, $\delta=I(T^0\le C)$이다. 동시사건은 실제 고장 확인이 개입보다 앞선 경우만 고장으로 분류하는 순서 규약을 둔다. 무정비 상태의 운전 부하·제품 계획까지 정의하지 않으면 $T^0$가 하나로 정해지지 않는다. 경쟁위험 및 개입별 예측 목표: https://doi.org/10.1002/qre.565 ; https://link.springer.com/article/10.1007/s10654-020-00636-1 .

| 사건 | 잘못된 처리 | 반증에 필요한 기록 |
|---|---|---|
| 기능고장 | 정비 완료시각을 고장시각으로 대체 | 기능 임계값, 독립 참조시험, 마지막 정상/최초 비정상 구간 |
| 예방 교체 | 교체시각을 고장시각으로 대치 또는 정상 확정 | 직전 기능상태, 제거 사유, 이후 원부품 추적 여부 |
| 정비 예약/승인 | 실행과 동일시 | 신청·승인·예약·실행·복귀 및 취소의 개별 시각 |
| 검사 빈도 변경 | 발견 건수 증가를 물리 고장 증가로 간주 | 검사 기회수, 계획, 참조시험 및 발견시각 |
| 교정 | 물리 열화가 회복됐다고 간주 | 동일 참조물, 교정 전후 계측기 버전·불확도 |
| 퇴역·통신 손실 | 모든 종료를 행정적 검열로 처리 | 사업상 퇴역, 식별 유실, 통신 장애 등 종료 이유 |

이 표는 제안이다. Ya Xue, David P. Williams, Hai Qiu(2011), “Classification with imperfect labels for fault prediction”, KDD4Service 2011, pp.12–17은 전문가 판단과 정비능력이 산업 데이터의 클래스 구분을 결정하므로 라벨의 불완전성이 발생함을 논의한다. https://doi.org/10.1145/2018673.2018676 ; https://pure.psu.edu/en/publications/classification-with-imperfect-labels-for-fault-prediction/ . 검사 간 구간검열의 우도: https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm .

예측 입력 $\mathcal H(s)$는 측정시각뿐 아니라 실제 데이터 가용시각이 $s$ 이하인 정보다. 당시 이미 승인된 정비계획은 입력할 수 있지만 이후 승인·분해검사·정비 결과는 불허한다. 반면 검열모형에는 개입 직전까지의 시간가변 판단 정보를 넣을 수 있다. 이것을 예후모형에 사후 입력하는 것과 구별한다. 개입 검증 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ . [제안] 두 정보집합을 별도 manifest로 감사한다.

### 1.2 비식별성: 고장 및 정비 시각을 모두 알아도 충분하지 않다

[확립] Anastassios Tsiatis(1975), “A nonidentifiability aspect of the problem of competing risks”, Proceedings of the National Academy of Sciences 72(1):20–22는 잠재 사건시간의 결합분포에 추가 가정이 없다면 관측 경쟁사건 분포만으로 특정 위험을 단독으로 남겼을 때의 분포를 식별할 수 없음을 보였다. https://doi.org/10.1073/pnas.72.1.20 ; https://pubmed.ncbi.nlm.nih.gov/1054494/ .

Tim Bedford(2004), “Assessing the Impact of Preventive Maintenance Based on Censored Data”, Quality and Reliability Engineering International 20(3):247–254는 예방정비와 고장의 경쟁위험에 이를 적용했다. 위험에 반응하는 PM에서는 KM의 잠재 고장시간·정비시간 독립성 가정이 타당하지 않을 수 있다. https://doi.org/10.1002/qre.565 . 세부 산업 데이터 표: not found(직접 원문 접근 실패, 출판사 초록 확인).

[유도] 다른 추적손실과 동시사건이 없는 연속형 모형을 생각하자. 관측 고장 및 정비의 부분밀도는 각각

$$
f_F^{obs}(t)=f_{T^0}(t)P(M>t\mid T^0=t),\qquad
f_M^{obs}(t)=f_M(t)P(T^0>t\mid M=t).
$$

밀도 단위는 시간의 역수(1/h, 1/cycle), 확률은 무차원. 우변의 선택확률과 원래 밀도의 곱만 알려져 있으므로 원래 고장밀도가 유일하게 결정되지 않는다. 경쟁위험 정의에서 유도했다. https://doi.org/10.1073/pnas.72.1.20 . Arthur V. Peterson Jr.(1976), “Bounds for a joint distribution function with fixed sub-distribution functions: Application to competing risks”, PNAS 73(1):11–13은 이 상황에서 허용되는 결합/주변 생존함수의 sharp bounds를 제시했다. https://pmc.ncbi.nlm.nih.gov/articles/PMC335828/

[유도] 현재 위험집합에서 최초 사건의 고장 hazard $\lambda_F$와 정비 hazard $\lambda_M$을 정의하면

$$
S_{\rm first}(t)=\exp[-\int_0^t(\lambda_F(v)+\lambda_M(v))dv],\qquad
F_F^{\rm first}(t)=\int_0^t S_{\rm first}(v)\lambda_F(v)dv.
$$

hazard는 사건/시간, $F_F^{\rm first}$는 첫 사건이 고장일 확률(0~1). 이 식은 **현재 정책하 최초 사건** 분포다. $\lambda_M$만 0으로 놓고 $\exp[-\int\lambda_F]$를 무정비 생존으로 읽으려면, 정비 제거가 위험집합이나 운전부하를 바꿔도 고장 hazard가 유지된다는 추가 가정이 필요하다. https://doi.org/10.1002/0470011815.b2a03035 ; https://doi.org/10.1002/qre.565 . 반대 결론: 현재 정책에서 정비보다 고장이 먼저 일어나는 확률 자체가 목표라면 무정비 반사실을 식별할 필요가 없다.

### 1.3 경보 정답이 정책 목표에 따라 반대로 바뀐다

무정비 위험 $r^0(s,h)=P(T^0\le u\mid T^0>s,\mathcal H(s))$와 현재 정책 $\pi$하의 위험 $r^\pi(s,h)$는 별개다. 경보를 듣고 예방정비하여 고장이 없었다면 무정비 위험이 높다는 경보를 무조건 오경보로 분류하면 안 된다. 반대로 정비 실시 여부를 잘 맞혀도 기능고장을 잘 예측했다고 할 수 없다. van Geloven 외(2020, European Journal of Epidemiology) https://link.springer.com/article/10.1007/s10654-020-00636-1 .

작업 대기로 정비되지 않은 고위험 설비가 존재한다고 무정비 대조군이 확보된 것은 아니다. 작업대기가 부하·병목·자재 품질에 관련되어 있으면 교환가능성이 깨질 수 있다. 실제 정비선택과 가상 독립 무작위 제거는 다르다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

## 2. 생존우도·IPCW·Brier의 실패를 수식으로 확인

### 2.1 우도 자체가 잘못된 목표를 추정할 수 있다

[통상/조건부] 우측 검열 생존우도는 조건부 비정보성 검열하에서

$$L(\theta)=\prod_i f_\theta(Y_i\mid X_i)^{\delta_i}S_\theta(Y_i\mid X_i)^{1-\delta_i}.$$

$f_\theta$는 고장 밀도(시간 역수), $S_\theta$는 생존확률, $\theta$ 모수, $X$ 공변량. 실제로는 고장 관측 기여가 $f_T(y\mid X)P(C\ge y\mid T=y,X)$, 검열 기여가 $f_C(y\mid X)P(T>y\mid C=y,X)$이다(연속형, tie 없음). 조건부 독립이면 검열 관련 인자를 분리할 수 있으나, 독립이 아니면 앞의 간단한 우도는 전체 관측자료 우도가 아니다. https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; https://doi.org/10.1073/pnas.72.1.20 .

tick 모델의 음의 로그우도:

$$-\ell=-\sum_i\sum_{k\in\mathcal R_i}[d_{ik}\log q_{ik}+(1-d_{ik})\log(1-q_{ik})].$$

$q_{ik}$는 직전 위험집합에서 tick당 조건부 고장확률(무차원), $d_{ik}$는 고장 여부 0/1, $\mathcal R_i$는 상태를 실제 판정한 tick 집합. 정비가 선행해 판명되지 않은 tick을 0으로 채우지 않는다. 이산식은 NIST 우도의 이산형 유도이며, 정보성 검열을 자동으로 해결하지 않는다.

### 2.2 IPCW 추정의 가정과 평가식

예측시점 $s$의 고정 위험집합 크기 $n_s$, 마감 $u=s+h$, 예측 고장확률 $r_i$, 미개입 참 결과 $Z_i=I(T_i^0\le u)$. $G_i(v)$는 관측 지속의 조건부 확률. Graf 외(1999, Statistics in Medicine) 및 Gerds·Schumacher(2006, Biometrical Journal)의 평가식:

$$
\widehat{BS}_{IPCW}=\frac{1}{n_s}\sum_i\left[
\frac{\delta_i I(s<Y_i\le u)(1-r_i)^2}{\widehat G_i(Y_i^-)}
+\frac{I(Y_i>u)r_i^2}{\widehat G_i(u)}
\right].
$$

분모는 관측된 고장 수가 아니라 최초 위험집합 전체다. 행정 종료가 마감 tick에 발생한 경우 마지막 tick 결과의 판명 규약에 맞추어 경계 부등식을 조정한다. 점수는 무차원이고 낮을수록 좋음. 비정규화 IPCW 유한표본 값은 완전자료 Brier의 0~1 범위를 벗어날 수도 있다. 출처: https://pubmed.ncbi.nlm.nih.gov/10474158/ ; https://pubmed.ncbi.nlm.nih.gov/17240660/ ; https://doi.org/10.1371/journal.pone.0318349 .

순차 정책의 경우 $G_i(v)=\prod_{k=s+1}^{v}a_{ik}$, $a_{ik}=P(\text{미개입 및 관측 지속}\mid \mathcal H_i(k^-),\text{직전 위험집합})$이다. 모두 무차원 조건부 확률. 실제 개입 이전 이력 및 tick 순서를 반영한다. 반사실 가중 근거: Keogh·van Geloven(2024, Epidemiology) https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

| 가정 위반 | 잘못된 접근 | 실패 검증 |
|---|---|---|
| 시간가변 경보에 반응하는 정책 | 기저 KM 하나로 보정 | 주변 G vs 시변 조건부 G vs 기록된 참 확률 |
| 미기록 열화·작업자 판단 | 센서가 많으니 충분하다고 주장 | 숨은 교란 강도별 민감도 |
| 고위험 모두 제거 | G=0을 epsilon으로 대체 | not estimable 반환, 식별구간 |
| 시험공장의 정책 변화 | 훈련 G 재사용 | 정책별 G 추정, nuisance fit 별도 버전 |
| 희귀 고장/높은 검열 | 가중 평균만 보고 | 가중 분포, ESS, 이벤트 수, 신뢰구간 |
| 모델별 다른 평가 가중 | 유리한 G를 골라 점수 비교 | 모든 모형에 공통 위험집합/마감/G/절단 |

근거: https://jmlr.org/papers/v24/19-1030.html ; https://doi.org/10.1371/journal.pone.0318349 ; https://proceedings.mlr.press/v337/lillelund26a.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ . 반증 방법은 본 보고서 제안.

### 2.3 G 추정에는 만능 정답이 없다: 오지정과 null 결과

Thomas Prince, Andrea Bommert, Jörg Rahnenführer, Matthias Schmid(2025), “On the estimation of inverse-probability-of-censoring weights for the evaluation of survival prediction error”, PLOS ONE 20(1):e0318349. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318349 ; 재현 코드 https://github.com/PrinceTh0/IPCW_Brier_estimation .

[실증·제한] 참 생존확률과 비검열 자료를 아는 시뮬레이션에서 평가 점수의 추정오차를 비교했다.

| 연구 조건/결과 | 회의론적 해석 |
|---|---|
| 주변 검열이 적절하고 표본이 충분하면 train/test/합친 자료 중 어떤 것으로 G를 fit했는지에 따라 차이가 크지 않았음 | 복잡한 G나 test G가 무조건 우수하다는 주장은 지지되지 않음 |
| Weibull 공변량 의존 검열에 KM을 오지정하면 편향; Fig.3에서는 특히 전체 n≥100에서 올바른 Cox가 우수 | 표본을 늘려도 오지정이 해결되지 않음 |
| 잡음 실험 n=1,000(훈련 500, 시험 500), 검열 약 50%; 10개 정보 변수에 50개 무관 변수 추가 | 많은 AMS 센서가 올바른 검열모형을 보증하지 않음 |
| 실험의 개별 역가중 상한은 5 | 무제한 oracle 가중의 고검열 강건성에 대한 증거로 읽지 말 것 |

수치와 조건: 해당 논문 Simulation study, Performance metrics, Figs. 3–5, https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318349 . 실제 SEER 응용의 참 비검열 Brier는 확인할 수 없었으며 제조 실측 수치가 아니다.

[제안] 예후 모형은 holdout 전에 고정하고, 검열 nuisance 모형의 훈련/시험/교차적합 여부를 별도 버전화한다. 시험 정책의 G를 시험자료에서 추정하는 것은 시험 결과로 예후모형을 재학습하는 것과 다른 문제다. 실제 정책이 다르면 평가 모집단의 G를 추정할 필요가 있다. 점수가 더 좋게 나왔다는 이유로 G를 고르지 않는다. 반대 결론: 비정보성 검열과 동일분포가 충분히 보장될 때는 단순 KM과 공통 가중으로도 충분할 수 있다. https://doi.org/10.1371/journal.pone.0318349 .

### 2.4 정확한 가중도 불안정할 수 있다

[유도] 단일 마감에서 판명 여부 $O_i$, 판명확률 $g_i>0$, 참 Brier 손실 $L_i=(Z_i-r_i)^2$라 하자. 고정 완전자료에 대해 독립 Bernoulli 선택을 가정하면

$$
E[O_iL_i/g_i\mid L_i,g_i]=L_i,\qquad
{\rm Var}(O_iL_i/g_i\mid L_i,g_i)=L_i^2(1-g_i)/g_i.
$$

따라서 평균 가중 손실의 분산은 독립 선택에서 $n_s^{-2}\sum_i L_i^2(1-g_i)/g_i$다. 공유 정비 자원처럼 선택이 상호의존하면 공분산도 필요하다. 이 식은 Bernoulli 분산의 산술 유도이며 실제 사건별 IPCW는 §2.2를 따른다. 역가중의 가정 근거: https://pubmed.ncbi.nlm.nih.gov/17240660/ .

가상 설정: 각 정비 기회에서 미개입 확률 0.8이 20번 연속이면 $G=0.8^{20}=0.0115292$, $1/G\approx86.74$. 한 번의 선택확률이 그리 극단적이지 않아도 누적 관측확률은 작아진다. 실제 장비에서 측정한 계수가 아니다.

$ESS=(\sum w_i)^2/\sum w_i^2$를 가중 집중도(episode 수 척도)로 정의한다. 이는 독립 표본수 또는 정밀도 보장이 아니다. 가중치 절단 $w'=\min(1/g,c)$는 분산을 낮출 수 있지만 이 단순 설정에서는 $E[O_iw'L_i]=\min(1,cg_i)L_i$가 된다. 가상 예 $g=0.01,c=5$이면 기대 기여는 참 손실의 0.05배에 불과하다. 작은 G의 epsilon 대체도 해결책이 아니다. 실제 가중절단의 참고 https://doi.org/10.1371/journal.pone.0318349 . 보편적인 산업 최소 ESS, 허용 가중 상한: not found.

### 2.5 생존 점수의 properness 논쟁

David Rindt, Robert Hu, David Steinsaltz, Dino Sejdinovic(2022), AISTATS, PMLR 151:1190–1205, “Survival regression with proper scoring rules and monotonic neural networks”는 연구에서 정의한 검열 생존 점수들의 properness 실패를 증명하고 해당 조건하의 우측검열 로그우도를 대안으로 보였다. https://proceedings.mlr.press/v151/rindt22a.html .

Hiroki Yanagisawa(2023), ICML, PMLR 202:39165–39182, “Proper Scoring Rules for Survival Analysis”는 이산화 등의 조건하에서 확장 점수의 properness를 증명했다. https://proceedings.mlr.press/v202/yanagisawa23a.html .

Sonabend·Zobolas·Kopper·Burk·Bender의 arXiv 연구(2022) 및 후속 저자기관의 2025년 개정 소개(R. Bin 추가)는 marginal properness라는 다른 정의에서 ISBS/RCLL이 이론상 improper일 수 있지만, 모의실험에서 RCLL의 위반이 없고 ISBS의 위반도 극히 작은 표본에서 미미했다고 기술한다. 정식 심사 게재 여부는 이번 조사에서 not found; preprint로 취급한다. https://arxiv.org/abs/2212.05260 ; https://mcml.ai/publications/szb%2B25/ . 즉 기존 평가를 전부 폐기할 근거도 없다.

[유도] 고정 마감의 완전자료에서 $Z\sim Bernoulli(p)$라면

$$E[(Z-r)^2]=p(1-p)+(r-p)^2.$$

$r=p$가 최적이다. 참 G가 고정되어 있고 독립성·양의 확률 조건에서 IPCW가 기대 완전자료 손실을 복원하는 경우 이 성질과 모순되지 않는다. 따라서 properness의 정의, 가중 추정, 유한표본 및 예측별 가중 차이를 구별해야 한다. 로그우도도 미측정 개입 교란을 저절로 해결하지 않는다. https://pubmed.ncbi.nlm.nih.gov/17240660/ ; https://proceedings.mlr.press/v151/rindt22a.html ; https://arxiv.org/abs/2212.05260 .

[제안] 동일 G로 고정 horizon Brier, 관측 로그우도, 시간별 calibration을 병기한다. 서로 다른 목표의 점수로 자동 우열을 변경하지 않는다.

## 3. 행정적 검열에서도 실패한다

Håvard Kvamme, Ørnulf Borgan(2023), “The Brier Score under Administrative Censoring: Problems and a Solution”, Journal of Machine Learning Research 24(2):1–26. https://jmlr.org/papers/v24/19-1030.html ; 원문 §7, Appendix A https://jmlr.org/papers/volume24/19-1030/19-1030.pdf .

[실증·제한] 공변량으로 행정 종료시각을 예상할 수 있는 경우 IPCW Brier가 검열 뒤 생존확률을 0으로 떨어뜨리는 잘못된 함수에 유리할 수 있음을 보였다. 실제 고객이탈 자료에서도 평가별 순위가 일치하지 않았다. 그러나 제안한 administrative Brier 역시 추적 불가능한 영역의 예측을 벌하지 못하므로 전체 참 분포를 유일하게 고르지는 못한다. 제조 예방정비의 직접 실증은 아니다.

[확립/조건부] 모든 대상의 잠재 행정 종료일 $D_i^*$가 (이미 고장한 대상에서도) 알려지고 다른 검열이 없다면

$$
n_A(u)=\sum_{i=1}^{n_s}I(D_i^*\ge u),\qquad
BS_{\rm admin}(u)=\frac{\sum_i I(D_i^*\ge u)(Z_i-r_i)^2}{n_A(u)}.
$$

분모 $n_A$는 원래 마감까지 관측할 수 있도록 설계된 episode 수이며 0이면 미정의. 이 집합의 $Z_i$는 관측자료로 판명 가능하다. Eq.(9), Appendix A: https://jmlr.org/papers/volume24/19-1030/19-1030.pdf .

**반대 결론:** 알려진 판 종료까지 모두 관측하고 예방개입이나 탈락이 없으면 마감 이전 horizon에서는 IPCW 없는 완전 위험집합 평가가 타당하다. 관측 가능 일자를 기준으로 일부를 제외하면 제한된 대상의 결과로 해석할 수 있다. 이는 실제 고장 관측 건만 남기는 complete-case와 다르며 위험 기반 정비에는 그대로 적용할 수 없다. https://jmlr.org/papers/v24/19-1030.html .

### 시간별 calibration의 반증

[제안/유도] 고정 horizon의 확률 bin $B$에 대해

$$
\bar r_B=\frac{1}{n_B}\sum_{i\in B}r_i,\qquad
\widehat p_B^{IPCW}=\frac{1}{n_B}\sum_{i\in B}
\frac{\delta_i I(s<Y_i\le u)}{\widehat G_i(Y_i^-)}.
$$

$n_B$는 최초 위험집합에서 해당 bin에 속하는 전체 episode 수. 모두 무차원. $\widehat p_B-\bar r_B$는 과소/과대예측의 방향을 나타낸다(양수는 과소). 유한표본 가중 추정값이 [0,1]을 벗어나면 조용히 잘라 넣지 않고 진단한다. Brier/반사실 calibration의 근거: https://pubmed.ncbi.nlm.nih.gov/17240660/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

C-index는 순위와 절대확률을 구분하지 못한다. 예컨대 $r$을 $r^2$로 바꾸면 0<r<1에서 순서는 유지되지만 확률은 달라진다(수학적 예). 관측 고장쌍의 순위만으로 calibration을 승인하지 않는다. https://proceedings.mlr.press/v151/rindt22a.html ; https://arxiv.org/abs/2212.05260 .

## 4. 합성/준합성 실험과 실제 운영 fleet: 반대 증거

### 4.1 의존 검열 평가를 직접 겨냥한 연구

Christian Marius Lillelund, Shi-ang Qi, Russell Greiner(2026), “Overcoming Dependent Censoring in the Evaluation of Survival Models”, 42nd Conference on Uncertainty in Artificial Intelligence, PMLR 337:3841–3866. https://proceedings.mlr.press/v337/lillelund26a.html ; 학회 https://www.auai.org/uai2026/accepted_papers ; 코드 https://github.com/thecml/DependentEVAL .

[실증·제한] 논문 초록에서 12개 데이터셋에 알려진 사건시간을 보존하며 의존 검열을 생성하는 semi-synthetic 설계를 사용했고, Archimedean copula/Copula-Graphic 기반 dependent Brier가 기존 IPCW 대비 평균 추정오차를 12–16% 감소시켰다고 보고한다. 이는 점수 추정오차의 상대 개선이며 실제 고장확률의 12~16%p 감소나 RUL RMSE 감소가 아니다. family별 절대오차, 검열률별 상세 표, 제조 설비의 성능: not found(직접 PDF 열기 cache miss; 출판사 색인 및 학회 초록 확인).

[논쟁/조건부] 의존 구조를 추가하더라도 관측하지 않은 의존성이 자동으로 확인되지는 않는다. 예를 들어 survival copula로

$$S_{T,C}(t,c)=\mathcal C_\alpha(S_T(t),S_C(c))$$

를 놓을 수 있다. $S_T,S_C$는 무차원 생존확률, $\mathcal C_\alpha$는 survival copula, $\alpha$는 family에 따른 의존 모수. 이 식은 구조적 가정의 예시이고 해당 논문의 구체 추정식 재현은 아니다. 관측 $(Y,\delta)$만으로 family와 모수의 참값을 보장하지 않는 비식별성은 여전히 남는다. https://doi.org/10.1073/pnas.72.1.20 . TAKT에서는 의존 구조 민감도 후보로만 사용한다.

### 4.2 C-MAPSS 문헌 자체가 비교 실패를 기록했다

Emmanuel Ramasso, Abhinav Saxena(2014), International Journal of Prognostics and Health Management 5(2), “Performance Benchmarking and Analysis of Prognostic Methods for CMAPSS Datasets”. https://doi.org/10.36001/ijphm.2014.v5i2.2236 ; 원문 https://papers.phmsociety.org/index.php/ijphm/article/download/2236/1223 . 학회 사이트의 게시일 2020-11-01과 원호 2014가 다르므로 원호 기준으로 인용했다.

[실증·제한] 70편 이상 연구의 C-MAPSS 계열 데이터 관계 혼동과 비교의 어려움을 지적했다. PHM08 test #5T와 final validation #5V는 각각 218개·435개이며 최종 검증 RUL 분포도 의도적으로 변경됐다. 비대칭 점수는 자산별 합으로 정규화되지 않으므로 두 자료의 점수 단순 비교가 부적절하다. test 상위 알고리즘이 final validation에서도 같은 우위를 보장하지 않았고, 동일 자료에서도 다른 평가지표를 사용하면 순위가 달랐다. 원문 p.3, Table 1 및 §2.2: https://papers.phmsociety.org/index.php/ijphm/article/download/2236/1223 .

[제안] 검열 스트레스 시험 전 split, RUL cap, 정규화 fit 범위, horizon, 센서, 시드, 점수 정규화를 봉인한다. Noot 외(2025, IJPHM)의 학습/검증 자료 무작위 절단 연구는 기존 일반 보고서에 상세 수치가 있다. https://papers.phmsociety.org/index.php/ijphm/article/view/4260 . 그 결과는 위험 기반 정비로 선택된 시험자료의 채점 편향을 IPCW로 복구한 증거가 아니다. N-CMAPSS의 위험 기반 정비검열 환경에서 모델 순위를 독립 재현·복원한 공개 실험: not found.

### 4.3 실제 fleet의 실패와 반대 결과를 함께 읽기

| 실운영 연구 | 보고된 결과 | 증명하지 않는 것 |
|---|---|---|
| Eduardo Pinheiro, Wolf-Dietrich Weber, Luiz André Barroso(2007), FAST'07, pp.17–28, Google | 디스크 10만 개 초과 연구; 관측 고장의 56% 초과에서 강한 SMART 지표 네 종류 카운트가 전부 0, 온도 제외 모든 SMART 지표도 36% 초과에서 카운트 0. 온도·활동량 관련성은 예상보다 작았음 | 모든 디스크·모든 모델의 최대 recall이 44%라는 의미가 아님. 특정 입력의 무신호 실패 |
| Moises Goldszmidt(2012), USENIX HotStorage'12, Microsoft Research | 운영 디스크 1,190개 중 고장 17개, 15개 탐지(88.2%), 오경보 30개(저자 FPR 2.56%) | 개입 이후 무정비 반사실이나 모든 자산의 정확도 아님 |
| Ao Ma, Fred Douglis, Guanlin Lu, Darren Sawyer, Surendar Chandra, Windsor Hsu(2015), FAST'15, RAIDShield | 약 100만 SATA 디스크/6개 모델/최대 5년 자료; 제품 도입에서 triple disk error 88% 제거 보고. RAID 수준 98% 커버리지는 시뮬레이션 결과 | 단일 부품의 자연고장 예측 검증, 랜덤화 정책효과 및 공장 경제성 아님 |

원문: Pinheiro 외 “Failure Trends in a Large Disk Drive Population” https://www.usenix.org/legacy/event/fast07/tech/full_papers/pinheiro/pinheiro_html/index.html (§2.2–2.3, §3.5.6) ; Goldszmidt “Finding Soon-to-Fail Disks in a Haystack” https://www.usenix.org/conference/hotstorage12/workshop-program/presentation/goldszmidt ; Ma 외 “RAIDShield: Characterizing, Monitoring, and Proactively Protecting Against Disk Failures” https://www.usenix.org/conference/fast15/technical-sessions/presentation/ma . 후자의 두 수치는 학회 소개/초록에서 확인했다. 서로 다른 센서·장비·시대이므로 직접 재현시험으로 간주하지 않는다.

Google 연구는 수리 과정의 교체를 고장으로 정의했으며 당시 연구 SMART 지표가 수리 진단에 사용되지 않았다고 명시한다. 따라서 연구 신호가 바로 정비 라벨을 유도하는 문제를 줄인 사례이지만 물리 고장시각의 독립적 완전 측정은 아니다. https://www.usenix.org/legacy/event/fast07/tech/full_papers/pinheiro/pinheiro_html/index.html (§2.3). [제안] X050에서는 가능하면 판단을 직접 유발하지 않는 shadow 예측 및 독립 참조검사를 사용한다.

[유도] Goldszmidt가 보고한 집계에서 자산당 판정으로 해석 가능한 경우 양성예측도 $PPV=TP/(TP+FP)=15/(15+30)=1/3$이다. 분모 경보 45개, 분자 확인 고장 15개. 탐지율 88.2%와 동시에 오경보 후보가 더 많을 수 있다. 수치 출처 https://www.usenix.org/conference/hotstorage12/workshop-program/presentation/goldszmidt . 예방정비가 실제 적용되어 원래 고장 여부를 모르는 경우 교체를 FP 또는 TP로 단정하지 않는다.

완전히 판명된 마감 고장 여부에서 고장률 $\rho$, TPR, FPR로부터

$$PPV=\frac{TPR\,\rho}{TPR\,\rho+FPR(1-\rho)}.$$

모두 무차원, $\rho$의 분모는 마감의 전체 위험집합. 조건부 확률의 항등식이다. [제안] 고장 base rate와 마감, PPV, 정비 후보 수를 함께 기록하여 장기 수명시험에서 현장 희귀고장으로 이전할 때 성능/비용이 얼마나 달라지는지 확인한다.

### 4.4 라벨 오류를 보정하지 않은 고장 예측의 실패

Xue·Williams·Qiu(2011, KDD4Service, pp.12–17)는 noisy-label 모형 및 label bootstrapping을 제안하고 산업자료 두 개에서 개선을 보고한다. https://doi.org/10.1145/2018673.2018676 ; https://pure.psu.edu/en/publications/classification-with-imperfect-labels-for-fault-prediction/ . 공개 원문의 정량표 및 예방정비 반사실 참값: not found.

[유도] 독립 참조검사상 기능고장 $Z$와 기존 검사판정 $L$에 대해 $Se=P(L=1\mid Z=1)$, $Sp=P(L=0\mid Z=0)$가 같은 운전층에서 일정하다면

$$P(L=1)=Se\,P(Z=1)+(1-Sp)[1-P(Z=1)],$$
$$P(Z=1)=\frac{P(L=1)+Sp-1}{Se+Sp-1}\quad(Se+Sp>1).$$

모두 무차원 확률. 분모가 0에 가까울 때 추정이 불안정하며 참조 표본이 기존 검사/정비 정책에 의해 선택되면 Se/Sp 자체도 편향될 수 있다. 이 식은 이진 라벨 모형의 직접 유도이지 Xue 외의 원식이라고 주장하지 않는다. 센서 오차 및 검사계획이 다르면 층별 Se/Sp를 독립 참조로 재평가한다. 반도체 설비의 예방정비별 실제 Se/Sp: not found.

### 4.5 근거 공백

- 제조·항공 fleet에서 제거 부품의 무정비 기능고장시간을 전수 관측하며 complete-case/조건부 IPCW 순위 복원을 독립 검증한 공개 실험: not found.
- 위험 기반 정비를 포함한 N-CMAPSS 순위 복원과 제조 생산능력 검증을 같은 프로토콜로 수행한 연구: not found.
- 특정 NASA RUL 논문의 독립 재현 실패율·철회 건수: not found. Ramasso·Saxena의 문제는 비교 프로토콜 실패이지 개별 연구의 재현 실패 증명이 아니다.
- 산업 공통 검열률 상한, 최소 G, ESS, 허용 Brier 복구오차: not found. 전체 검열률 하나로 타당성을 판정할 수 없다.

## 5. NASA/PHM: 완전자료라고 부르는 순간을 감사

### 5.1 지정 seed 검증

Manuel Arias Chao, Chetan Kulkarni, Kai Goebel, Olga Fink(2021), Data 6(1):5, “Aircraft Engine Run-to-Failure Dataset under Real Flight Conditions for Prognostics and Diagnostics”. https://www.mdpi.com/2306-5729/6/1/5 ; https://doi.org/10.3390/data6010005 . 직접 열기 HTTP 429였으나 출판사 검색 색인의 §2.3, §3.2, §3.4, §5와 NASA 논문 등록 https://ntrs.nasa.gov/citations/20210020068 및 데이터 설명 https://ntrs.nasa.gov/citations/20205001125 를 확인했다.

PHM Society NASA 미러 https://data.phmsociety.org/nasa/ 는 직접 열람했다. 정상에서 실패에 이르는 예후 시계열이 대부분이라고 설명하지만 현장 정비결정과 독립 기능고장 판정이 함께 제공된다는 보증은 없다.

| 데이터 | 정답의 범위 | 회의론적 제한 |
|---|---|---|
| C-MAPSS FD001–004 | 완전 훈련 궤적의 생성기 종결 및 시험 RUL | 시험의 절단 후 센서는 없음; RUL을 이용해 미래 센서 기반 정책을 실행할 수 없음 |
| N-CMAPSS | 생성기 HI/RUL·건강 파라미터 기반 benchmark truth | 실제 비행조건이 입력이나 열화·센서·수명은 합성. HI=0 또는 100 운전 cycle 초과 EOL 규칙 감사 필요 |
| PHM08 challenge | 훈련 궤적으로 내부 검증 | 미러에 test 참 RUL 비공개, 공식 평가 링크 unavailable 명시 |
| CFRP 피로 실험 | 주기적 X-ray 내부 손상 참조 | 검사 사이 실제 고장시각은 구간일 수 있음; 운영 정책 로그 not found |
| Randomized Battery Usage | 일정 간격 참조 충방전 건강상태 | 실제 예방정비 선택확률 및 반사실 결과 not found |
| IGBT accelerated aging | 열 과부하하 측정 | 미러의 장치 6개는 다양한 양산 fleet의 대표성을 의미하지 않음 |

근거: https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data ; https://data.phmsociety.org/nasa/ (dataset 2, 6–8, 11, 17) ; https://www.mdpi.com/2306-5729/6/1/5 . 사용 적합성은 본 보고서의 판단.

N-CMAPSS 논문 시점 8개 집합, 128개 엔진, 7개 고장 모드다(§2.3). 실제 엔진의 통상 수천 cycle 운용과 달리 가속열화를 적용했고 흐름/효율의 조절로 나타낼 수 있는 고장에 제한했다(§5). https://www.mdpi.com/2306-5729/6/1/5 . 원논문 버전의 수치이며 현 배포 압축파일의 실제 count는 확인하지 않았다.

[제안] 참 RUL·잠재 건강 파라미터·실제 미래 health state·full-life HI와 현장 가용성이 증명되지 않은 가상 센서를 예후 및 정책 입력에서 금지한다. 측정 가능 센서 $X_s$와 운전 W도 정규화 및 regime clustering은 훈련 자산으로만 fit한다. 잠재/측정 변수 구분: https://www.mdpi.com/2306-5729/6/1/5 .

### 5.2 문서끼리 충돌하는 FD004 수량

[확립·문서 비교] NASA Open Data 명세에는 FD004 훈련 248/시험 249로 적혀 있으나 Ramasso·Saxena(2014) Table 1에는 훈련 249/시험 248로 적혀 있다. https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data ; https://papers.phmsociety.org/index.php/ijphm/article/download/2236/1223 (p.3). 실제 파일을 확인하지 않고 어느 쪽이 옳다고 단정하지 않는다. 현 배포 ZIP 고유 ID 수: not found(다운로드·파싱 미수행).

[제안] source_url, release_version, archive SHA256, split 파일 목록, unique units, terminal label type, RUL unit, censor_reason_available, independent_reference_available을 manifest에 기록한다. 기능고장 또는 정책 로그 없는 자료를 현장 합격증으로 쓰지 않는다. 합성 평가기 검증, 현장 라벨 감사, 물리/계측 참조 중 근거가 지원하는 등급으로만 사용한다.

## 6. 비식별 조건의 산술 반례와 부분식별 점수

이 절은 기존 일반 보고서의 양의 확률하 complete-case 역전 반례를 반복하지 않고, 정확한 가중으로도 복구할 수 없는 **두 세계**를 구성한다. 이론적 선례 Tsiatis(1975) https://doi.org/10.1073/pnas.72.1.20 ; Peterson(1976) https://pmc.ncbi.nlm.nih.gov/articles/PMC335828/ . 구체 점수와 판정식은 본 보고서의 직접 유도이며 실제 NASA 성능이 아니다.

### 6.1 관측 로그는 동일하고 참 순위는 반대

고위험 센서층 20개는 마감 전에 모두 예방교체된다. 저위험층 80개는 마감까지 생존한다. 제거 직전까지의 이력, 정비시각, 정책은 동일하다.

| 층 | 전체 | 고장 관측 | 생존 판명 | 미판명 | 모델 A 확률 | 모델 B 확률 |
|---|---:|---:|---:|---:|---:|---:|
| 고위험 | 20 | 0 | 0 | 20 | 0.9 | 0.1 |
| 저위험 | 80 | 0 | 80 | 0 | 0.2 | 0.1 |

세계 W1에서는 고위험 20개 모두 무정비라면 마감 전 고장, W2에서는 모두 마감 후까지 생존이라고 한다. 제거 전 로그는 두 세계에서 같으므로 관측자료로 구분하지 못한다.

$$BS_A^{W1}=[20(1-.9)^2+80(.2)^2]/100=0.034,$$
$$BS_B^{W1}=[20(1-.1)^2+80(.1)^2]/100=0.170,$$
$$BS_A^{W2}=[20(.9)^2+80(.2)^2]/100=0.194,$$
$$BS_B^{W2}=[20(.1)^2+80(.1)^2]/100=0.010.$$

| 평가 | A | B | A-B | 우위 |
|---|---:|---:|---:|---|
| W1 완전자료 | 0.034 | 0.170 | -0.136 | A |
| W2 완전자료 | 0.194 | 0.010 | 0.184 | B |
| 판명 80개 complete-case | 0.040 | 0.010 | 0.030 | B |
| IPCW | not estimable | not estimable | not estimable | 고위험 G=0 |

관측자료가 동일한데 참 순위가 반대다. 정확한 정책확률을 알아도 G=0이므로 무정비 전체위험집합 점수 복구는 불가능하다. 위 설정은 비식별성의 산술 단위시험이고 실제 고위험 자산이 모두 고장난다는 예측이 아니다.

### 6.2 두 모델 차이의 sharp completion bounds

[유도/제안] $K$는 마감 상태가 판명된 집합, $U$는 미판명 집합, $n_s=|K|+|U|$. 예측확률 $r_{Ai},r_{Bi}$를 고정하면 개별 Brier 차이는

$$d_i(z)=(z-r_{Ai})^2-(z-r_{Bi})^2=(r_{Ai}-r_{Bi})(r_{Ai}+r_{Bi}-2z).$$

$z\in\{0,1\}$. 미관측 라벨에 추가 제약이 없다면 전체 차이 $\Delta=BS_A-BS_B$의 범위는

$$
\Delta_L=\frac{\sum_{i\in K}d_i(Z_i)+\sum_{i\in U}\min(d_i(0),d_i(1))}{n_s},\quad
\Delta_U=\frac{\sum_{i\in K}d_i(Z_i)+\sum_{i\in U}\max(d_i(0),d_i(1))}{n_s}.
$$

모두 무차원. 각 미판명 라벨을 독립적으로 자유 완성할 수 있다는 의미의 정확한 극값이며 확률적 독립성 가정은 필요하지 않다. 알려진 물리·시간 제약이 있으면 더 좁힐 수 있다. 샘플링 불확실성에 대한 신뢰구간과 별개의 식별구간이다. 선례 https://pmc.ncbi.nlm.nih.gov/articles/PMC335828/ ; 구체 Brier 차이 수식은 본 보고서 유도.

예시에서는 $[\Delta_L,\Delta_U]=[-0.136,0.184]$. [제안] 사전등록 허용차 $\epsilon\ge0$에 대해 $\Delta_U<-\epsilon$이면 A 우위, $\Delta_L>\epsilon$이면 B 우위, 그 외 보류. 일반 산업 공통 $\epsilon$: not found.

같은 원리로 calibration bin 전체 $n_B$, 판명 고장 $f_B$, 미판명 $m_B$이면

$$p_B\in[f_B/n_B,(f_B+m_B)/n_B].$$

이는 판명 라벨이 참이라는 전제의 무가정 마감 고장확률 범위다. 모두 제거된 고위험 bin은 [0,1]일 수 있다. 참조검사 오류도 별도로 고려한다.

### 6.3 complete-case가 성립하는 반대 조건

[유도] 단일 마감에서 손실 $L=(Z-r)^2$이고 판명 여부 $O$에 대해

$$E[L\mid O=1]-E[L]=\frac{{\rm Cov}(O,L)}{P(O=1)}.$$

분모 양수, 모두 무차원. 두 모델 비교는 $L$ 대신 $d=L_A-L_B$를 대입한다. 판명 여부와 손실차가 독립이면 complete-case 비교가 성립할 수 있다. 다만 **검열시간**이 고장시간과 독립이어도 마감의 판명 여부는 고장시각에 의존할 수 있다. 조기 고장은 늦은 고장보다 검열을 피할 기회가 많기 때문이다. 조건부 기대값 정의에서 유도했으며 행정 마감 대안 근거 https://jmlr.org/papers/v24/19-1030.html .

complete-case가 숨은 full truth 순위를 역전시키면 해당 조건의 공식 채점기로 즉시 기각한다. 역전이 없었다고 무편향을 증명한 것은 아니다. 알려진 행정 마감 또는 독립적으로 완전 관측된 표본의 분석은 별도 조건에서만 유지한다.

## 7. TAKT의 반증 실험 계약

### 7.1 학습 검열과 평가 검열을 분리

[제안] EVAL은 동결 예후모형을 대상으로 완전자료를 마스킹해 채점 편향을 검사한다. TRAIN은 검열된 학습자료 때문에 예측 자체가 악화되는지 별도로 검사한다. 두 효과의 선례가 서로 다르다: Noot 외 https://papers.phmsociety.org/index.php/ijphm/article/view/4260 ; Lillelund 외 https://proceedings.mlr.press/v337/lillelund26a.html .

1. C-MAPSS의 실제 완전 궤적과 종료 의미를 확인한 N-CMAPSS를 자산별로 분할하고 원본을 봉인한다.
2. 모델들의 매 landmark 예측을 정책 마스킹 전에 동결한다. 동일 자산 window를 train/test로 나누지 않는다.
3. 정책은 당시 가용 센서, 이력 및 정비계획만 보고 작동한다.
4. 관측 사본에서는 제거 이후 센서·라벨을 모두 삭제하고 독립 채점자만 원본 truth에 접근한다.
5. 동일 자산·시드·horizon에서 모든 채점기를 비교한다.
6. TRAIN은 마스킹된 학습셋에서 모델을 다시 학습하지만 동일 봉인 완전 test로 평가한다.

### 7.2 실패 가정별 로그 정책

정비 기회 $k$의 관측 위험 proxy $z_{ik}$, 센서 편향 proxy $b_{ik}$, 정비 슬롯 $B_k$, $\sigma(x)=1/(1+e^{-x})$. $p_{ik}$는 실제 실행 조건부 확률, $\alpha,\beta,\gamma$는 정규화한 변수의 무차원 선택계수, $z^*$는 임계값. 다음은 실험 설계다.

| 팔 | 정책 | 실패 여부 검증 |
|---|---|---|
| C0 | 조기 종료/정비 없음 | oracle 구현 대조 |
| C1 | 독립 랜덤 완전 관측 subset 또는 독립 시간 절단 | 두 종류의 독립 선택을 구별 |
| C2 | $\sigma(\alpha+\beta z_{ik})$, 양의 미개입 지지 | 조건부 참 G 복원, 주변 G 오지정 |
| C3 | C2에 관측 drift/검사 변화·슬롯 제약 추가 | 계측 변화와 정책의 결합 |
| C4 | $I(z_{ik}\ge z^*)$ 강제 정비 | G=0, 비식별 및 bounds |
| C5 | $\sigma(\alpha+\beta z_{ik}+\gamma U_{ik}^{hidden})$ | 숨은 열화·판단의 교란 |
| C6 | 알려진 자산별 행정 종료, 정비 없음 | administrative Brier 대조 |
| C7 | 학습/시험 공장 선택계수·검사 규약 이동 | 검열모형 분포 이동 |
| C8 | 공유 슬롯; 한 자산 정비가 다른 자산 기회를 차지 | 개별 선택 독립 가정 실패 |
| C9 | 종결 이유 오분류와 available_at 지연 삽입 | 라벨 감사 및 누수 탐지 |

지원: https://doi.org/10.1002/qre.565 ; https://jmlr.org/papers/v24/19-1030.html ; https://doi.org/10.1371/journal.pone.0318349 ; https://proceedings.mlr.press/v337/lillelund26a.html . 제안 탐색 목표 검열률 0%, 20%, 50%, 90%는 산업 권장값이 아니다. 전체 검열률이 같아도 위험층별 G를 변화시키고 실제 검열 episode/전체 위험집합 및 마감 미판명률을 보고한다. 정책계수를 시험 truth로 맞추지 않는다. 위험층은 실제 미래 고장이 아니라 당시 proxy로 정의한다.

C8에서는 개별 제안확률이 아니라 실제 슬롯 할당 뒤의 실행 확률이 logging propensity다. 후보집합, 용량, 우선순위, 난수, 선택확률을 기록한다. 계산 불가능한 정책은 oracle IPCW 지원 밖으로 표시한다. 실제 안전정비를 무작위로 보류하라는 제안이 아니다.

### 7.3 평가 팔, 사전등록 실패 규칙

| 채점 팔 | 정의 | 반증 예상 |
|---|---|---|
| E0 | 봉인 truth BS/보정/RUL MAE | endpoint 자체가 잘못되면 무효 |
| E1 | 마감 판명 complete-case, 고장 관측 MAE | 순위 역전 |
| E2 | 미판명을 정상 또는 교체=고장 | 잘못된 라벨 음성 대조 |
| E3 | 주변 KM IPCW | C2/C3/C7 오지정 |
| E4 | 공통 조건부 IPCW, 기록된 참 G oracle | C4 비식별, C5 누락 교란, C8 분산 |
| E5 | 행정 Brier | C6 지지 영역 전용; 위험정비에는 부적합 |
| E6 | 부분식별 bounds, 가중 절단 민감도 | 미결이면 보류해야 정상 |
| E7 | 의존 copula 후보, 고정 관측 로그우도 | 구조 가정·목표가 다르면 불일치 |

근거: https://jmlr.org/papers/v24/19-1030.html ; https://doi.org/10.1371/journal.pone.0318349 ; https://proceedings.mlr.press/v151/rindt22a.html ; https://proceedings.mlr.press/v337/lillelund26a.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC335828/ .

[제안] 모형 $m$, 반복 정책 시드 $b=1,\ldots,B$, 평가 팔 $e$의 복구오차 $E_{mb}^e=BS_{mb}^e-BS_{mb}^0$, bias $B^{-1}\sum_b E_{mb}^e$, RMSE $\sqrt{B^{-1}\sum_b(E_{mb}^e)^2}$, 두 모델의 순위역전율

$$R_{AB}^e=\frac{\sum_{b\in\mathcal V}I(\Delta_{AB,b}^e\Delta_{AB,b}^0<0)}{|\mathcal V|}.$$

$\Delta_{AB}=BS_A-BS_B$, $\mathcal V$는 양쪽 점수가 식별되고 동점이 아닌 유효 비교 시드 집합. 유효 수가 0이면 미정의이며 미식별률도 별도 보고하여 어려운 팔을 누락하는 평가가 좋은 결과를 얻지 못하게 한다. 모든 오차는 무차원, 역전율 분모는 유효 비교수. 시점별 BS/calibration 및 최악 위험층 편향을 공개한다. 전체 IBS 하나로 고위험 실패를 숨기지 않는다.

게이트(제안; 보편적 숫자 기준 not found):

- E1이 E0 순위를 뒤집으면 해당 조건의 complete-case 평가 기각.
- C2에서 oracle E4의 반복 bias/정밀도가 사전계약을 충족해야 한다. 한 시드의 완전한 복구를 요구하지 않는다.
- C4와 C6 미지지 영역에서는 반드시 비식별/지원 제외를 반환해야 한다. epsilon 대입으로 숫자를 산출해 합격하면 평가기 실패.
- C5의 가중 추정이 숨은 선택 강도에 민감하면 근거 등급을 낮춘다. 숨은 참값을 넣는 것은 oracle 진단 전용.
- C9의 의도적 잘못된 라벨 및 사후정보를 감지하지 못하면 점수와 무관하게 실패.
- 동일 자산·시드 paired 비교, 반복 landmark를 독립 표본으로 세지 않기, C8 공유자원은 fleet/판/정책 시드 단위 cluster. 허용오차 및 반복수는 사전 정밀도에 맞춰 확정.

### 7.4 독립 참조와 생산용량 negative control

[제안] 실제 물리상태 $x^*(t)$, 기존 센서 $z(t)=a(t)x^*(t)+b(t)+\varepsilon(t)$, 독립 참조 $y_{ref}(t)=x^*(t)+\varepsilon_{ref}(t)$를 분리한다. $a$ 무차원, 나머지는 해당 물리량 단위. 현실 참조계측도 불확도가 있으며 참 상태 직접 관측이 아니다. 동일 물리 궤적에 교정만 바꾸면 참 기능고장이 달라져서는 안 된다. 검사 빈도만 변경하면 발견율/시각은 달라질 수 있지만 이를 물리 열화의 변화로 판정하면 실패다. 검사 자체가 파괴적 또는 생산정지를 일으키면 물리 개입·용량 소모로 따로 모델링한다. 현장 라벨 불일치 https://doi.org/10.1145/2018673.2018676 ; 독립 X-ray/배터리 참조 데이터 https://data.phmsociety.org/nasa/ . 반도체 장비별 교정계수/불확도/검사비용: not found.

봉인 무정비 궤적의 마스킹은 예후 평가기 검증이지 수리 이후 실제 품질·생산량을 관측한 것이 아니다. 동일 초기상태와 외생 난수의 정비/미정비 분기를 별도 수행한다. 운영 연구에서 실제 시스템 수준 보호와 단일 부품 예후를 구별할 근거 https://www.usenix.org/conference/fast15/technical-sessions/presentation/ma ; 정책별 목표 https://link.springer.com/article/10.1007/s10654-020-00636-1 .

[제안] 비용 판정:

$$
\Delta J=(C_{PM}^{new}-C_{PM}^{base})+(C_{CM}^{new}-C_{CM}^{base})+
(C_{lost}^{new}-C_{lost}^{base})+(C_{quality}^{new}-C_{quality}^{base})+
(C_{inspection}^{new}-C_{inspection}^{base}).
$$

각 $C$는 동일 관측기간의 화폐 또는 게임비용 단위. PM은 예방정비, CM은 고장정비, lost는 생산 병목의 용량손실, quality는 품질 손실, inspection은 검사비용. 항목 중복 제거, 판 종료 이후 잔여위험과 backlog 처리 규약을 고정한다. $\Delta J<0$이 비용 감소이며 별도의 안전·품질 게이트 충족 필요. 양품수량, 정비 점유시간, 처리량도 함께 보고한다.

가상 산술 반례: 고장정지 비용 100 감소, 예방정비 직접비 30 증가, 추가 생산손실 90 증가이면 $\Delta J=-100+30+90=20$으로 비용이 오히려 증가한다. 여유 용량에서 생산손실이 0이면 동일 조건 $\Delta J=-70$. 완벽한 예후라도 비용 우위는 생산 제약에 의존한다. 실제 현장 단가 및 TAKT 실행 결과: not found.

## 8. 증거 등급과 조사 제약

| 판단 | 등급 | 근거 |
|---|---|---|
| 경쟁사건 관측만으로 잠재 단독 사건분포 식별 불가 | 확립 | https://doi.org/10.1073/pnas.72.1.20 |
| 위험 기반 예방정비의 독립 검열 가정 위험 | 공학 문제 제기 | https://doi.org/10.1002/qre.565 |
| 행정 검열에서도 IPCW가 참 분포에 불리할 수 있음 | 이론 및 특정 실험 | https://jmlr.org/papers/v24/19-1030.html |
| G를 train/test 중 어디서 추정하는지 일반적으로 차이가 작음 | 특정 모의시험의 null/작은 효과, 예외 있음 | https://doi.org/10.1371/journal.pone.0318349 |
| 의존 copula 평가가 IPCW보다 평균 오차 감소 | 2026 UAI 초록, 준합성 | https://proceedings.mlr.press/v337/lillelund26a.html |
| properness 실패 및 실무 영향 | 정의/조건에 의존, 실험 위반은 작을 수 있음 | https://proceedings.mlr.press/v151/rindt22a.html ; https://arxiv.org/abs/2212.05260 |
| 센서 상관성만으로 개별 고장 예측이 부족 | 실제 디스크 fleet | https://www.usenix.org/legacy/event/fast07/tech/full_papers/pinheiro/pinheiro_html/index.html |
| 정비 개입이 시스템 보호에 유익한 사례 | 실제 RAIDShield, 다른 자산/목표 | https://www.usenix.org/conference/fast15/technical-sessions/presentation/ma |
| N-CMAPSS 실운영 예방정비 라벨·개별 반사실 고장시각 | not found | https://www.mdpi.com/2306-5729/6/1/5 ; https://data.phmsociety.org/nasa/ |
| 실제 fleet 무정비 순위 복원 독립 검증 | not found | 본 조사 운영 연구는 실제 관측·개입 결과 또는 합성 정답에 제한 |
| 공통 G/ESS/허용오차/정비비용 계수 | not found | 용도별 사전계약 및 현장 계측 필요 |

검색어: preventive maintenance dependent censoring, competing risks nonidentifiability, administrative Brier, proper scoring survival, IPCW estimation train/test, prognostics benchmark comparison, operational disk failure prediction, imperfect fault labels, C-MAPSS/N-CMAPSS termination. 직접 확인한 자료는 PHM/NASA 목록, Prince 외 PLOS 본문, Kvamme·Borgan JMLR 원문(페이지 이미지 일부 성공/일부 cache miss), Ramasso·Saxena 원문 p.3 이미지, Google FAST 원문 HTML 등이다. Tsiatis·Bedford는 출판/서지 초록과 검색 색인에 의존했다. Lillelund UAI 2026은 출판사 초록 및 학회 목록을 확인했지만 PDF cache miss로 상세 표를 확인하지 못했다. N-CMAPSS MDPI 직접 열기는 429였으며 검색 색인 본문 및 NASA 등록으로 교차 확인했다. 기타 논문은 해당 초록/원문 소개가 지원하는 범위로 사용했다. ZIP 다운로드, 실제 모델 훈련, 현장/벤치마크 검열 실험은 수행하지 않았다. §6과 §7의 수치는 직접 유도한 산술 단위시험 또는 제안 설계값이다. 기존 보고서에 없는 출처를 우선했고 기초 방법 및 seed URL은 필요한 만큼 재인용했다.

## 9. 이 시각이 우리 사례에 바꾸는 것 → 출처

| ID | 변경 권고 | 지원 원문 URL |
|---|---|---|
| X050-C01 | P0. 기능고장·예방정비·검사·교정·정비 예약 별도 라벨, 당시 가용정보 감사 | https://doi.org/10.1002/qre.565 ; https://doi.org/10.1145/2018673.2018676 |
| X050-C02 | P0. 정책하 위험 vs 무정비 위험 분리; G=0이면 미식별, Brier 차이 bounds | https://doi.org/10.1073/pnas.72.1.20 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC335828/ |
| X050-C03 | P0. 행정 Brier 대조, 평가 정책별 G 고정/공통화, G 분포 이동 감사 | https://jmlr.org/papers/v24/19-1030.html ; https://doi.org/10.1371/journal.pone.0318349 |
| X050-C04 | P0. 가중 폭발/절단/숨은 교란 및 copula 민감도; 미지지 조건 보류 | https://doi.org/10.1371/journal.pone.0318349 ; https://proceedings.mlr.press/v337/lillelund26a.html |
| X050-C05 | P0. split·종결 규약 실파일 검증, N-CMAPSS HI/RUL 봉인, EVAL/TRAIN 분리, 순위 역전 시 complete-case 기각 | https://doi.org/10.36001/ijphm.2014.v5i2.2236 ; https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data ; https://www.mdpi.com/2306-5729/6/1/5 ; https://papers.phmsociety.org/index.php/ijphm/article/view/4260 |
| X050-C06 | P1. calibration/Brier/관측 로그우도 병기, 순위만으로 정확성 승인 금지 | https://proceedings.mlr.press/v151/rindt22a.html ; https://proceedings.mlr.press/v202/yanagisawa23a.html ; https://arxiv.org/abs/2212.05260 |
| X050-C07 | P1. 현장 shadow 예측, 독립 참조검사, 센서/검사 negative control 및 PPV·라벨 감사 | https://www.usenix.org/legacy/event/fast07/tech/full_papers/pinheiro/pinheiro_html/index.html ; https://www.usenix.org/conference/hotstorage12/workshop-program/presentation/goldszmidt ; https://data.phmsociety.org/nasa/ |
| X050-C08 | P1. 예후 점수와 정비의 생산용량·비용·실제 고장효과를 별도 paired 분기로 판정 | https://www.usenix.org/conference/fast15/technical-sessions/presentation/ma ; https://link.springer.com/article/10.1007/s10654-020-00636-1 |
