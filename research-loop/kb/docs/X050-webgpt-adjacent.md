---
id: X050-webgpt-adjacent
question_id: X050
domain: quality-metrology-maintenance
source: webgpt-adjacent
title: 예방정비로 절단된 고장 데이터의 평가
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #27 — 정비 때문에 고장이 관측되지 않는 설비를 정상 표본으로 간주해 예지 모델을 과대평가하지 않도록 해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X050 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 예방정비로 고위험 설비의 고장 라벨이 사라질 때: 이웃 분야의 해법과 2021–2026년 연구 진전

조사 기준일: 2026-11-28. 대상: TAKT 제조 시뮬레이터의 예후(prognostics), 검사계획, 계측오차, 예방정비, 생산능력 검증 라이브러리.

## 0. 범위와 핵심 결론

기존 일반 조사 [webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X050/webgpt.md) (조회한 blob: ebabafe8bc3bc92a4a6940f52c0148064c345173)을 먼저 읽었다. 기존 보고서의 생존우도, Weibull/Cox, IPCW, NASA 데이터 명세, 인공 검열, 완전자료 순위 역전 예제, 정비비용 원장을 다시 나열하지 않는다. 질문을 성립시키는 최소 수식은 명시하되, 본문은 새로운 근거와 추가 판정 계약에 집중한다. 딥리서치는 사용하지 않았다.

**결론:** 예방정비가 개입 전 위험을 바꾸거나 그 결과를 감추는 문제는 예후 모델만의 문제가 아니다. 의료 경보, 신용심사, 온라인 추천, 인프라 유지보수, 데이터센터의 설비 교체에서 나타나는 **선택적 라벨과 정책 피드백** 문제다. 이번 시각에서 추가해야 할 것은 (i) 평가기간에 실제 사용된 검열정책의 별도 추정, (ii) 로그에 없는 원인에 의한 의존 검열 민감도, (iii) 참조계측을 선택적으로 수행하는 과정의 별도 검증, (iv) 중첩이 없을 때의 부분식별 범위, (v) 여러 정책으로 수집한 로그와 그 정책의 독립 평가, (vi) 고장과 선제교체가 섞인 실제 자료의 라벨 감사다. 근거: Prince 외(2025) https://doi.org/10.1371/journal.pone.0318349 ; Lillelund 외(2026) https://proceedings.mlr.press/v337/lillelund26a.html ; Kohn(2022) https://doi.org/10.1016/j.jclinepi.2022.01.022 ; Khan 외(2024) https://proceedings.mlr.press/v235/khan24b.html ; Saito 외(2021) https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; Backblaze(2024) https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2024/ .

구분 규약: **확립** = 명시된 가정 아래의 수학적 결과 또는 직접 확인한 자료 명세·발표 결과, **통상** = 해당 분야의 알려진 사용 방식 또는 해당 연구에서 보고한 실무, **조건부/논쟁** = 모형·식별 가정·실증 범위에 의존, **제안** = 이 보고서에서 설계하는 TAKT 적용 방안. not found = 이번 검색에서 요구되는 근거를 확인하지 못함(존재하지 않는다는 뜻이 아님). 논문 수치는 해당 실험의 값이지 제조 현장의 보편 상수가 아니다. 외부 연구와 TAKT 내부의 가정·수치 예제를 구별한다.

가정: 고장은 독립적으로 정의한 기능 또는 품질 한계 위반이며, 시간은 해당 자료에서 정의한 cycle, 운전 h 또는 tick으로 일관되게 처리한다. 예방교체가 없는 대상 부품의 첫 고장시간을 주요 예후 목표로 한다. 수리가 물리상태를 바꾸면 후속 episode를 분리한다. 안전상 필수인 정비를 현장에서 일부러 생략하는 실험은 권고하지 않는다.

## 1. 분야별로 같은 문제를 어떻게 바라보는가

| 이웃 분야 | 관측 선택의 원인 | 실제 해결 접근 | TAKT에 이전할 것 / 이전하지 못할 것 |
|---|---|---|---|
| 의료 조기경보 | 경보 후 치료로 악화가 회피됨 | 경보가 바꾸는 결과와 위험 상태의 구별 | 무정비 위험과 현행정책 위험을 별도 평가 / 잠재 건강상태를 독립 물리 참값으로 간주 금지 |
| 의료 진단 | 양성자 위주로 확진 검사 | 검사 음성자의 확률표본, 참조검사 선택가중 | 정상 판정 제품도 독립 재검사 / 참조검사 자체가 오염되면 단순 가중 불충분 |
| 금융 신용심사 | 거절 고객에게 대출 후 상환결과 없음 | reject inference, 인공 거절 실험 | 위험층별 미관측 결과와 가정 감사 / 대치한 상환·수명 라벨을 실측으로 격상 금지 |
| 온라인 추천·광고 | 기존 정책이 보여준 행동의 결과만 관측 | off-policy evaluation(OPE), 정책별 propensity 로그 | 행동 확률과 선택 후보·정책 버전 보존 / 즉시 보상 bandit을 순차 공장 모델로 단순 전용 금지 |
| 통계·ML | 사건과 검열이 숨은 위험요인을 공유 | 조건부 가중, 공동분포, 부분식별 | 가정별 oracle 복구와 비식별 판정 / copula 모형이 참이라는 단정 금지 |
| 사회기반시설 | 검사에 오류가 있고 보수는 미래 열화를 바꿈 | POMDP·MCTS·강화학습 | 관측/상태/행동/비용 분리 / 보상 최적화가 예후 평가를 대신하지 않음 |
| 데이터센터·풍력 | 상태 악화 또는 운영정책으로 부품 교체 | 사건 원인 분리, 현장 정비기록 및 노출시간 집계 | 정책 라벨 감사 및 반복고장 원장 / 집계된 고장률이 무정비 RUL은 아님 |

행별 근거 순서: Ellis 외 https://www.nature.com/articles/s41746-024-01408-x ; Kohn https://pubmed.ncbi.nlm.nih.gov/35124189/ ; Ehrhardt 외 https://pmc.ncbi.nlm.nih.gov/articles/PMC9041715/ ; Saito 외 https://openreview.net/forum?id=tyn3MYS_uDT ; Lillelund 외 https://proceedings.mlr.press/v337/lillelund26a.html 및 Khan 외 https://proceedings.mlr.press/v235/khan24b.html ; Koutas 외 https://link.springer.com/article/10.1186/s43065-024-00098-9 ; Backblaze https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2024/ 및 Walgern 외 https://doi.org/10.1002/we.70108 .

### 1.1 의료의 early warning paradox: 위험 자체와 실제 발생을 분리

Hugh Logan Ellis, Edward Palmer, James T. Teo, Martin Whyte, Kenneth Rockwood, Zina Ibrahim(2025), “The early warning paradox”, npj Digital Medicine 8:81 (Comment). https://www.nature.com/articles/s41746-024-01408-x .

[발표 결과/조건부] King's College Hospital 후향 자료를 이용한 설명용 비교에서 24시간 사망 예측에 저혈색소 단일 지표의 성능은 우연 수준이었으며 나이는 더 강한 예측인자였다. 저혈색소에 반응하는 기존 처치의 효과가 있다면 사망을 막은 고위험 환자가 음성 라벨로 들어갈 수 있다는 것이 저자들의 문제 제기다. 이 관찰 자체가 해당 경보의 개별 인과효과를 입증하는 것은 아니다. 저자들은 잠재적 위험 상태의 탐지를 제안한다. 정확한 개입별 회피 사망수와 무처치 참위험: not found. 출처 위 논문의 본문 및 부록 링크.

[이전] AMS가 감지한 진동 이상으로 정비가 승인되고 기능고장이 관측되지 않았다면 그 사실만으로 경보를 오탐으로 분류하지 않는다. 반대로 정비 승인을 곧바로 참양성으로 분류하면 기존 정비 담당자의 판단을 예측하는 평가가 된다. 확인 대상은 고장 위험, 그 위험을 바꾸는 조치의 효과, 실제 정책의 운영 결과 세 가지다.

Juan Carlos Perdomo(2025), “Revisiting the Predictability of Performative, Social Events”, ICML, PMLR 267:48948–48961. https://proceedings.mlr.press/v267/perdomo25a.html . 이론의 배경: Perdomo, Zrnic, Mendler-Dünner, Hardt(2020), ICML, https://proceedings.mlr.press/v119/perdomo20a.html .

[확립된 모형/조건부 적용] 모델 파라미터가 배포 이후의 데이터 분포에 영향을 주는 performative prediction의 위험함수를 다음처럼 나타낼 수 있다.

$$\mathcal R_{\mathrm{perf}}(\theta)=E_{Z\sim\mathcal D(\theta)}[\ell(\theta,Z)].$$

$\theta$는 모델·경보 정책의 파라미터, $Z$는 관측 상태와 결과, $\mathcal D(\theta)$는 모델에 반응하는 운영 분포, $\ell$은 평가 손실(확률제곱오차라면 무차원)이다. [제안] 위험을 잘 예측하는 모델 순위와 실제 배포하여 비용을 줄이는 정책 순위를 동일시하지 않는다. 고정된 기록정책에서 A/B의 예후 점수를 비교하고, 별도의 배포 모드에서 각 정책의 실제 고장·양품·정지시간을 비교한다. 사회적 결과의 효율적 예측에 관한 2025년 이론적 보장이 공장 설비 고장의 안전성이나 정비 효율을 보장하지 않는다.

### 1.2 최소 사건·시간 정의: 두 종류의 검열과 물리상태를 분리

[제안] 평가대상은 부품의 설치 episode $i$이다. $s$는 예측 발행시간, $u=s+h$는 평가 마감, $h>0$는 예측 horizon이다. $H_i(s)$는 그 순간 실제 이용 가능했던 관측치, 검사 결과, 정비이력, 알려진 계획과 승인, 부품·인력 여유다. $T_i^0$는 이후 지정한 예방개입을 하지 않는 경로의 기능고장 시간, $M_i$는 예방개입의 실제 실행시간, $D_i$는 행정 추적종료, $C_i=\min(M_i,D_i)$, $Y_i=\min(T_i^0,C_i)$, $\delta_i=I(T_i^0\le C_i)$이다. 동일 시간 사건은 실제 발생 순서로 판정한다. 잠재 위험은 $r_i(s,h)=P(T_i^0\le u\mid T_i^0>s,H_i(s))$이다. $I$는 지시함수. 각 시간의 단위는 일치하며 $r_i$는 무차원이다. 개입 고려 검증의 직접 선례(기존 조사와 공유): Keogh·van Geloven(2024), Epidemiology 35:329–339, https://doi.org/10.1097/EDE.0000000000001713 .

추가로 $V_i(k)$는 tick k의 독립 참조검사 실행 여부, $B_i(k)$는 고장/불량 여부를 판정하는 독립 기준값, $A_i(k)$는 선택한 조치(계속, 검사, 교정, 수리, 교체 등)이다. 계획, 결정, 실행, 결과 수집을 각각 타임스탬프로 구별한다.

- 예방교체 이전까지 생존이 확인되었으면 무정비 수명에 대한 우측 검열이다. 교체 후 새 부품의 기록을 원래 부품의 연속 수명으로 이어 붙이지 않는다.
- 검사하지 않았다는 사실은 정상 라벨이 아니다. 선택적 검사로 기준값 $B_i(k)$가 빠지는 문제는 수명 검열과 다른 관측선택이다.
- 검사가 생산을 멈추거나 시료를 파괴하는 경우 검사 자체도 행동이다. 이때 검사 전 상태의 검증과 검사 이후 물리상태 변화가 다른 평가 대상이다.
- 고장 확인이 마지막 정상검사와 다음 검사 사이에서만 가능하면 발생시간은 구간으로 기록한다. 정비 승인 시각을 물리 고장시각으로 대체하지 않는다.

근거: 선택적 검사 https://doi.org/10.1016/j.jclinepi.2022.01.022 ; 의사결정 및 오류 관측의 분리 https://link.springer.com/article/10.1186/s43065-024-00098-9 ; 실제 고장 분류 사례 https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2024/ ; 기본 구간검열 https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm . 위 필드 및 사건 순서 규칙은 제안이다.

## 2. 2021–2026 통계·ML 진전: 검열 평가기의 평가

### 2.1 2025년 연구: IPCW 검열모형은 어느 자료에서 적합해야 하는가

Thomas Prince, Andrea Bommert, Jörg Rahnenführer, Matthias Schmid(2025), “On the estimation of inverse-probability-of-censoring weights for the evaluation of survival prediction error”, PLOS ONE 20(1):e0318349. https://doi.org/10.1371/journal.pone.0318349 ; 전문 https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318349 .

[확립된 기본식] 조건부 독립 우측 검열의 생존모형 우도는

$$L_T(\theta)=\prod_i f_\theta(Y_i\mid H_i)^{\delta_i}S_\theta(Y_i\mid H_i)^{1-\delta_i}.$$

$f$는 사건시간 밀도(시간의 역수), $S$는 생존확률, $\theta$는 모수다. 예측시점에 생존·관측 중인 $n_s$개의 episode를 공통 분모로 하고, 시간가변 정책에서는 결정 직전 이력에 조건화하여 검열 생존확률을 계산한다.

$$G_i(v)=\prod_{k=s+1}^{v}P(\text{계속 관측}\mid H_i(k^-),\text{직전 위험집합}).$$

고장 시점 직전까지 관측되었음을 $G_i(Y_i^-)$로 표기한다. $r_i$를 고장 확률 예측으로 고정했을 때

$$\widehat{BS}_{IPCW}(s,h)=\frac1{n_s}\sum_i\left[\frac{\delta_i I(s<Y_i\le u)}{\widehat G_i(Y_i^-)}(1-r_i)^2+\frac{I(Y_i>u)}{\widehat G_i(u)}r_i^2\right].$$

경계 tick의 검사/고장/개입 순서에 따라 $>$ 및 좌극한을 명세한다. $G$와 Brier 점수는 무차원. 이 식은 조건부 검열독립성 및 양의 관측확률을 요구하며, 누락된 상태에 의한 의존성은 보정하지 못한다. 우도 근거 https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; 기본 Brier https://pubmed.ncbi.nlm.nih.gov/17240660/ ; 시변 정책 확장 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

[2025 실험 결과] Prince 외는 train/test/결합 데이터에 대한 검열모형 적합의 영향과 공변량 의존 검열을 연구했다. Fig. 5의 고잡음 조건은 총 1,000 사례(train 500, test 500), 유효 변수 10개·잡음 변수 50개, 약 50% 검열, 반복 1,000회다. 일반적으로 어떤 자료로 적합하느냐의 차이는 작았지만 조건부 검열, 적은 표본, 잡음 및 train/test 검열 과정 차이에서는 test 적합을 권할 수 있다고 결론 내렸다. 작은 표본/적은 사건 시나리오에서 IPCW Brier와 기대 비검열 Brier의 차이가 0.2–0.3에 이르는 사례를 보고했다. SEER 유방암 사례에서는 검열 ML 모형의 하이퍼파라미터 선택 문제도 확인했다. 출처: 같은 논문 Fig. 5 및 Discussion, https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318349 .

[제안] 기존 보고서의 교차적합 권고를 구체화한다. 예후 모델은 시험 전에 봉인하되 검열모형은 평가 대상 정책에 맞춰 별도 적합한다. 시험 데이터의 censoring model을 적합하는 것은 과거 예후 출력의 수정과 구별한다. 정책이 변경되는 경우 train-era KM 가중을 그대로 복사하지 않는다. 평가용 asset-level fold로 censor 모델을 교차적합하고 추정기·튜닝 방법을 미리 고정한다. 실험의 독립 로그에서 참 확률을 알면 그 값도 별도 비교한다. 다음 네 결과를 동일 예측으로 비교: old-policy G, target-policy marginal G, target-policy conditional G, oracle logging G. 가중의 정밀도 및 CI는 별도로 기록한다. 어떤 표본수부터 안전한가라는 공장 일반 기준: not found.

### 2.2 2026년 연구: 관측정보로 조건화한 뒤에도 검열이 의존하는 경우

Christian Marius Lillelund, Shi-ang Qi, Russell Greiner(2026), “Overcoming Dependent Censoring in the Evaluation of Survival Models”, UAI, PMLR 337:3841–3866. https://proceedings.mlr.press/v337/lillelund26a.html ; 학회 목록 https://auai.org/uai2026/accepted_papers ; 저자 공개 코드 https://github.com/thecml/DependentEVAL .

[발표 결과/조건부] 저자들은 Archimedean copula 및 Copula-Graphic estimator를 이용한 dependent Brier score를 제안하고 margin-time estimator의 일관성과 점근정규성을 분석했다. 원래 공변량과 알려진 사건시간을 보존한 반합성 검열 시험 12개 데이터셋에서 IPCW 대비 평가 오차 평균 12–16% 감소를 보고했다. 이것은 예후 모델 자체의 고장예측 정확도가 12–16% 향상되었다는 뜻이 아니다. 공식 학회 초록에서 확인한 집계값이고, 전체 PDF를 직접 열지 못했으므로 각 데이터셋별 점수, copula family별 정확한 수치 및 신뢰구간: not found. 실제 정비로 제거된 설비의 무정비 고장시각을 독립 관측한 fleet 실험도 아니다.

[방법 해설/제안] 다음은 특정 논문의 추정량을 그대로 복제한 식이 아니라 의존성이 어떻게 관측 생존우도를 바꾸는지 보여주는 일반 공동 생존함수 표기이다.

$$S_{TC}(t,c\mid x)=\mathcal C_\alpha\big(S_T(t\mid x),S_C(c\mid x)\big).$$

$t,c$는 사건/검열 시간, $\mathcal C_\alpha$는 생존 copula, $\alpha$는 의존 파라미터, $x$는 관측 공변량이다. 연속시간·tie 없음·미분 가능 조건에서 관측 사건 및 검열의 밀도 기여는

$$L_i=\left[f_T(y_i\mid x_i)\partial_1\mathcal C_\alpha(S_T(y_i),S_C(y_i))\right]^{\delta_i}
\left[f_C(y_i\mid x_i)\partial_2\mathcal C_\alpha(S_T(y_i),S_C(y_i))\right]^{1-\delta_i}.$$

두 편미분은 무차원이며 $f_C$ 역시 시간의 역수. 독립 copula $\mathcal C(a,b)=ab$이면 고장 기여는 $f_TS_C$, 검열 기여는 $f_CS_T$가 된다. 독립 검열의 인자분해가 왜 가능하고, 독립성이 깨지면 왜 일반 우도를 그대로 쓰면 안 되는지 설명하는 전개다. 공동분포를 지정해도 관측자료만으로 참 의존 파라미터를 결정할 수 있다는 보장은 없다. 관련 연구 https://proceedings.mlr.press/v337/lillelund26a.html .

[제안] 시뮬레이터의 봉인된 true degradation으로 검열을 추가 유도하는 adversarial arm을 만든다. 가시 센서만 사용한 검열모형이 실패하는 경우를 의도적으로 확보한다. copula 방식은 소스 및 가정을 재검토한 후 민감도 팔로 시험하고, 참 의존성을 알고 있는 oracle과 비교한다. 결과를 한 숫자로 통합하지 말고 가정별 순위 안정성을 표시한다. 관측자료만으로 숨은 작업자 판단을 완전히 복원했다거나 특정 copula가 공장에 적합하다고 주장하지 않는다.

### 2.3 2025년 인과 예측의 이중강건(DR) 평가

Christopher B. Boyer, Issa J. Dahabreh, Jon A. Steingrimsson(2025), “Estimating and Evaluating Counterfactual Prediction Models”, Statistics in Medicine 44:e70287. https://doi.org/10.1002/sim.70287 ; 저자 공개 원고 https://arxiv.org/abs/2308.13026 .

[확립/조건부] 논문의 정적 개입 loss 평가를 단순한 1회 결정 설비시험으로 옮긴다. $A=0$은 예방개입 없이 운전, $A=1$은 개입, $X$는 행동 전 공변량, $Z^0=I(T^0\le u)$, $r(X)$는 고정 예측, $\ell(Z^0,r)=(Z^0-r)^2$이다. 미개입 그룹의 horizon 결과가 모두 확인되는 단순화된 경우,

$$e_0(X)=P(A=0\mid X),\qquad m_0(X)=E[\ell(Z,r(X))\mid A=0,X],$$

$$\widehat\psi_{DR}=\frac1n\sum_i\left[\widehat m_0(X_i)+\frac{I(A_i=0)}{\widehat e_0(X_i)}\{\ell(Z_i,r(X_i))-\widehat m_0(X_i)\}\right].$$

$n$은 대상 전체 결정 단위 수, $e_0,m_0,\psi$는 무차원. 조건부 교환가능성, 일관성, positivity 등과 정규성 조건에서 nuisance 모형 둘 중 하나가 정확할 때 일관성을 얻을 수 있는 구조다. 미개입 결과가 추가 검열되면 이 단일식은 그대로 사용할 수 없고, 적합한 생존·종단 DR 확장을 별도로 검증해야 한다. 저자 공개 원고는 정적 개입의 loss에 대해 DR를 전개한다. 출처 https://arxiv.org/abs/2308.13026 .

[정량 실험] 저자 공개 원고의 simulation experiment 2는 10,000번 반복에서 naive MSE의 상대편향 -5.4%, naive AUC +2.1%를 제시한다. 모든 nuisance 모형이 정확할 때 대안 추정기의 절대 상대편향은 0.2–0.3%였고, 두 nuisance 모형이 모두 틀린 경우 DR 역시 편향되었다(원고 Table 2 및 설명). 상대편향의 분모는 참 성능값이다. 공개 원고 Table 3의 실제 심혈관 자료 사례는 다음과 같다. 이 값들은 무처치 환자를 전수 직접 관측한 참 성능값이 아니라 추정치다.

| 평가법 | 비가중 logistic MSE | 무투약 목표 가중 logistic MSE |
|---|---:|---:|
| 실제 관측 결과 naive | 0.069 | 0.072 |
| conditional loss | 0.086 | 0.085 |
| IPW | 0.109 | 0.099 |
| DR | 0.090 | 0.087 |

출처: https://arxiv.org/abs/2308.13026 (저자 원고 Table 2–3). 최종 출판본 서지는 https://pubmed.ncbi.nlm.nih.gov/41055572/ ; 출판사 본문 접근 403으로 원고 표와 최종판의 차이는 not found. MSE는 이진 사건확률의 제곱오차로 무차원이고 낮을수록 좋다. 이 사례의 순위 변화가 실제 공장에서도 발생한다고 단정할 수 없다.

[이전] X050의 fixed-model 평가 실험에 DR 정적 실험을 추가한다. 1회 유지보수 결정, 결정 후 추가 개입 없음, 독립 결과 확인 조건을 먼저 만든다. G/IPW와 결과모형을 독립 교차적합하고 일부러 둘 중 하나 또는 둘 모두를 틀리게 설정해 oracle 비교를 수행한다. 순차 개입·재수리·추적 손실·여러 경쟁위험에 이 단일 식을 적용하지 않는다. 제조 조건의 DR 성능 수치: not found.

## 3. 금융과 경제학: 라벨이 없는 영역은 점 추정 대신 범위를 남긴다

### 3.1 Reject inference의 교훈

Adrien Ehrhardt, Christophe Biernacki, Vincent Vandewalle, Philippe Heinrich, Sébastien Beben(2021), “Reject inference methods in credit scoring”, Journal of Applied Statistics 48(13–15):2734–2754. https://doi.org/10.1080/02664763.2021.1929090 ; 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC9041715/ .

[실증/조건부] 대출이 거절된 사람의 해당 대출 상환결과가 빠지는 문제를 결측 모형으로 정식화했다. 합성 및 실제 금융사 자료의 결과에서 특정 추론법이 보편적으로 우세하지 않았다. 실제 자료를 활용한 인공 거절 비교에서 세 포트폴리오의 불량 상환 비율은 약 2–6%였고 수락률 약 50% 이후에는 사건 및 범주 부족 등의 이유로 그림을 중단했다. 출처: 같은 논문 §4.2.3 및 §5. 실제 거절자에게 대출을 실행하지 않고 그 사람의 실제 상환값을 아는 것은 아니다.

Billie Anderson, Mark A. Newman, Philip A. Grim II, J. Michael Hardin(2023, 온라인 2022), “A Monte Carlo simulation framework for reject inference”, Journal of the Operational Research Society 74(4):1133–1149. https://doi.org/10.1080/01605682.2022.2057819 . 공개 초록에서 P2P 금융자료로 거절자를 모사하고 세 가지 reject inference 방법을 비교한 실험 틀을 확인했다. 논문의 정확한 개별 방법 성능 수치는 not found.

[제안] 정비 부품의 RUL을 추정해서 대치하는 것과 그 대치값으로 예후 정확도를 채점하는 것은 별개다. 학습용 의사라벨에는 provenance를 붙인다. 평가에서는 완전 참값 혹은 독립 관측, 또는 가정이 명시된 성능 추정치만 쓴다. 대치된 RUL로부터 계산한 낮은 RMSE를 독립 검증으로 승인하지 않는다. 인공 거절·검열 시험을 자료 영역별로 반복하여 성능의 외삽 가능성을 검토한다.

### 3.2 중첩이 없을 때 부분식별

Samir Khan, Martin Saveski, Johan Ugander(2024), “Off-policy Evaluation Beyond Overlap: Sharp Partial Identification Under Smoothness”, ICML, PMLR 235:23734–23757. https://proceedings.mlr.press/v235/khan24b.html .

[확립/조건부] 로그정책에 없는 행동은 일반 OPE로 점식별할 수 없지만 결과함수의 Lipschitz 연속성 등 추가 제약 아래 부분식별 경계를 구할 수 있다. 이 연구는 두 반합성 사례에서 비모수 가정을 이용한 경계를 제시한다. 공장 열화 위험의 연속성 상수나 비중첩 상태의 무정비 생존시간은 not found.

[제안/자체 수학 전개] X050에 먼저 외삽 가정 없는 가장 단순한 horizon별 순위 경계를 넣는다. $K$는 결과가 확인된 episode 집합, $U$는 마감 전 검열되어 결과가 불명인 집합, $n=|K|+|U|$이다. $z_i=I(T_i^0\le u)$, $r_{Ai},r_{Bi}$는 두 모델의 고장 확률. 같은 결과에 대한 제곱오차 차이를 정의한다.

$$d_i(z)=(z-r_{Ai})^2-(z-r_{Bi})^2.$$

$$\Delta^-=\frac{\sum_{i\in K}d_i(z_i)+\sum_{i\in U}\min(d_i(0),d_i(1))}{n},\quad
\Delta^+=\frac{\sum_{i\in K}d_i(z_i)+\sum_{i\in U}\max(d_i(0),d_i(1))}{n}.$$

$\Delta=BS_A-BS_B$는 무차원이며 낮을수록 A가 유리하다. 알려진 결과가 무정비 목표에 일치하고 각 미확인 결과가 0 또는 1이라는 사실만 사용했다. 다른 시간 제약이나 공통 상태를 활용하면 경계가 좁아질 수 있다. 이 식은 Khan 외의 논문 추정기 자체가 아니라 X050용 단순 최악/최선 경계의 직접 전개이다. 미관측 결과마다 두 가능한 값을 취하므로 이 정보만으로는 범위 밖의 값을 얻을 수 없다.

**새 단위시험**(자체 설계 수치, 실측 아님): 고정 horizon 10개 episode, 결과를 아는 6개의 모델별 손실 차이가 각각 -0.04라고 한다. 미확인 4개는 A의 확률 0.8, B의 확률 0.2이다. 이 경우 $d(0)=0.60$, $d(1)=-0.60$이다.

| 평가 | A−B 점수 차이 | 판정 |
|---|---:|---|
| 판명 6개만 | -0.040 | A가 더 좋다는 naive 결론 |
| 미확인 4개 모두 고장 | (-0.24-2.40)/10 = -0.264 | A가 우수 |
| 미확인 4개 모두 생존 | (-0.24+2.40)/10 = +0.216 | B가 우수 |
| 관측 자료만의 식별 범위 | [-0.264, +0.216] | 순위 식별 불가 |

완전 정답을 열기 전에는 A가 우수하다고 결정할 수 없다. 봉인 정답에서 미확인 4개가 모두 생존이면 complete-case 순위가 역전하므로 즉시 기각한다. 보정 없이도 순위가 우연히 일치한 반복에서는 무편향성까지 증명하지 않는다. $0$을 포함하면 미결, 실질차이 허용폭 $\epsilon$을 사전 정한 경우 $\Delta^+<-\epsilon$일 때만 A 우수 판정을 고려한다(샘플링 불확실성은 별도).

### 3.3 OPE: 실제 로그를 여러 정책으로 수집한 비교

Yuta Saito, Shunsuke Aihara, Megumi Matsutani, Yusuke Narita(2021), “Open Bandit Dataset and Pipeline: Towards Realistic and Reproducible Off-Policy Evaluation”, NeurIPS Datasets and Benchmarks. https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; https://openreview.net/forum?id=tyn3MYS_uDT .

[확립된 자료 설계] ZOZOTOWN 전자상거래에서 동일 플랫폼의 여러 정책이 수집한 logged bandit feedback과 Python 평가 도구를 공개했다. 하나의 로깅 정책에서 다른 정책의 값을 추정하는 평가를 현실 자료로 비교할 수 있는 선례다. 데이터별 상세 추정기 수치: not found(이번에는 학회 초록 및 서지 확인). 클릭 보상 환경의 숫자를 공장 비용에 이전하지 않는다.

[기본식/제안] 단일 결정의 행동 $a_i$, 행동전 상태 $x_i$, 관측된 비용 $c_i$, 로깅 정책 $\mu(a\mid x)$와 목표 정책 $\pi(a\mid x)$에 대해

$$\widehat J_{IS}(\pi)=\frac1n\sum_{i=1}^n\frac{\pi(a_i\mid x_i)}{\mu(a_i\mid x_i)}c_i.$$

순차 정책의 궤적 비율은

$$W_{i,t}=\prod_{k=0}^{t}\frac{\pi(a_{ik}\mid H_i(k^-))}{\mu(a_{ik}\mid H_i(k^-))},\quad
\widehat J_{PD}(\pi)=\frac1n\sum_i\sum_{t=0}^{H-1}W_{i,t}c_{it}.$$

$c_{it}$는 구간당 증분 비용(원 또는 시뮬레이션 비용단위), $H$는 평가 구간의 tick 수, $n$은 독립 궤적 수, $W$는 무차원. 정확한 선택확률, 정책의 일관성, 필요한 행동 중첩, 동일 환경 및 올바른 이력이 있어야 한다. 행정검열된 비용이나 자산 간 상호간섭이 있으면 이 식만으로는 부족하다. OPE와 중첩 조건 근거: https://proceedings.mlr.press/v235/khan24b.html ; 다중 로그 근거: 위 Saito 외.

Vitor Hadad, David A. Hirshberg, Ruohan Zhan, Stefan Wager, Susan Athey(2021), “Confidence intervals for policy evaluation in adaptive experiments”, PNAS 118(15):e2014602118. https://doi.org/10.1073/pnas.2014602118 ; https://pubmed.ncbi.nlm.nih.gov/33876748/ . 적응적 실험의 정책 가치 CI라는 연구 주제는 로깅정책이 학습 도중 바뀌는 경우 별도 추론이 필요함을 보여주는 참고다. 이번 조회에서는 원문 접근이 차단되어 세부 정량 개선과 적용 정리의 조건은 not found.

[제안] 점검 인력 또는 정비 슬롯의 공유 제약이 있는 경우 개별 자산이 독립적으로 결정된 것으로 가중하지 않는다. 실제 정책이 하나의 자원을 놓고 여러 자산 중 하나를 선정한다면 전체 후보집합과 선택의 조건부 확률을 로그에 저장한다. 불가능한 행동은 정책의 지원집합 밖에 표시한다. 소규모 시뮬레이터에서는 장시간 누적 OPE 가중의 불안정성을 실제 정책 재실행과 비교한다. 운영 안전이나 생산 상한을 위반하는 무작위 행동을 권하지 않는다.

## 4. 진단의 참조검사 편향: 수명 검열과 독립 계측을 결합하되 혼동하지 않는다

Michael A. Kohn(2022), “Studies of diagnostic test accuracy: Partial verification bias and test result-based sampling”, Journal of Clinical Epidemiology 145:179–182. https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://pubmed.ncbi.nlm.nih.gov/35124189/ .

[확립/통상] 진단의 양성 판정이 참조검사를 유발하면 확진된 사례만으로 민감도·특이도를 평가하는 것이 왜곡될 수 있다. 모든 양성 및 음성 중 무작위 표본에 참조검사를 시행하고 검사 확률을 보정하는 방식이 제시된다. 2026년의 참고 정리: Xiao-Hua Zhou, Jiarui Sun, Gene A. Pennello, Nancy A. Obuchowski, Donna K. McClish(2026), Statistical Methods in Diagnostic Medicine 3판, ch.10 “Methods for Correcting Verification Bias”, Wiley, https://doi.org/10.1002/9781394220243.ch10 . 이 장의 세부 정량 결과는 공개 초록에서 확인되지 않았다: not found.

[제안/계산 정의] $L$은 기존 검사/경보 이진 판정, $B$는 독립 참조검사에 따른 실제 현재 불량/열화 상태, $V=1$은 참조검사가 실행되어 $B$를 확인한 상태, $q_i=P(V_i=1\mid L_i,X_i)$이다. $X_i$에는 제품군·설비·운전상태·검사계획을 포함한다. 선택 확률이 양수이며 $L,X$에 조건화해 선택이 실제 미확인 참값과 독립일 때

$$\widehat{Se}=\frac{\sum_i (V_i/q_i)I(L_i=1,B_i=1)}{\sum_i (V_i/q_i)I(B_i=1)},\qquad
\widehat{Sp}=\frac{\sum_i (V_i/q_i)I(L_i=0,B_i=0)}{\sum_i (V_i/q_i)I(B_i=0)}.$$

$Se$는 참불량 중 경보 양성 비율, $Sp$는 참정상 중 경보 음성 비율이다. 분모는 각각 확률가중 참불량 및 참정상 수이며 분모 0이면 미정의. 두 비율은 무차원. 검증하지 않은 관측치는 합의 기여 0으로 처리하며 임의의 B값을 채워 넣지 않는다. 이 수식은 Kohn의 표본확률 보정 원리를 지시함수에 적용한 제안이다.

핵심 추가 검증은 아래와 같다.

| 시험 | 물리 열화 | 계측기 오프셋 | 검사계획 | 관측/정비 정책 | 독립 결과 |
|---|---|---|---|---|---|
| Q0 기준 | 동일 | 동일 | 동일 | 동일 | 봉인 참상태 및 실제 품질 |
| Q1 계측 오류 | 동일 | 변경 | 동일 | 영향 허용 | 참상태는 동일, 보고값만 변화 |
| Q2 검사 선택 | 동일 | 동일 | 위험층별 변경 | 영향 허용 | 참조검사의 누락과 실제 품질 구별 |
| Q3 물리 변화 | 변경 | 동일 | 동일 | 영향 허용 | 실제 품질/열화 변화 |
| Q4 교정·정비 | 교정/정비 행동별 모델 | 교정만 변경 | 별도 | 용량 비용 기록 | 전후 참조값 및 물리상태 변화 |

이는 새 실험의 구조로서 문헌의 검증 수치가 아니다. 물리·계측·표본선택 난수는 별도 키로 기록한다. 동일 시점의 $q_i$는 참조검사 선택에 대한 가중이고, 2장의 $G_i(u)$는 수명 관측에 대한 가중이다. 두 확률을 무조건 곱하지 않는다. 예를 들어 참조검사 결과가 다음 정비를 촉발하면 시간순으로 조건부 공동선택을 명세해야 한다. 참조검사 자체가 부정확하거나 검사로 부품이 제거된다면 별도의 측정오차/행동 모형이 필요하다. 참고: https://doi.org/10.1016/j.jclinepi.2022.01.022 ; 오류 관측과 정비의 순차 모델 https://link.springer.com/article/10.1186/s43065-024-00098-9 .

[제안] 보정/calibration의 평가도 참조검사 단계와 분리한다. 발행 시각 s, horizon h에서 사전 지정한 예측확률 구간 $B_j$의 평균 예측과 결과 판명 가중 위험을

$$\bar r_j=\frac{\sum_{i:r_i\in B_j}r_i}{n_j},\qquad
\widehat o_j=\frac{\sum_{i:r_i\in B_j} w_i^F(u)}{\sum_{i:r_i\in B_j}(w_i^F(u)+w_i^S(u))}$$

로 둔다. $n_j$는 구간에 속하는 전체 위험집합 수, $w_i^F=\delta_i I(Y_i\le u)/G_i(Y_i^-)$, $w_i^S=I(Y_i>u)/G_i(u)$, 확률은 무차원. 두 번째는 정규화 IPCW의 calibration 추정 제안이며 참값으로 단정할 수 없다. 분모 0인 구간은 미평가로 남긴다. 실제 참조값이 없어 확인된 $Y$ 자체가 오류인 경우 가중은 라벨 오류를 보정하지 않는다. 참고: https://doi.org/10.1371/journal.pone.0318349 ; https://doi.org/10.1097/EDE.0000000000001713 .

## 5. 인프라·제어·운영연구: 예측 정확도와 순차 의사결정의 가치

Daniel Koutas, Elizabeth Bismut, Daniel Straub(2024), “An investigation of belief-free DRL and MCTS for inspection and maintenance planning”, Journal of Infrastructure Preservation and Resilience 5:6. https://link.springer.com/article/10.1186/s43065-024-00098-9 .

[연구 결과의 범위] 오류 있는 관측을 처리하는 recurrent DRL 구조와 MCTS를 1개 열화 구성요소 검사·정비 문제에서 비교한다. 논문은 열화량 D와 열화율 K, 오류 있는 관측 O, 행동별 비용, 실패에 따른 반복 비용을 구별한다. 예제의 전이·비용 파라미터는 특정 모형의 값이며 실제 제조 장비에 적용할 일반 계수는 아니다. 본문/부록을 열었으나 제조 현장에서 검증된 비용 우위 및 각 사례별 수치: not found.

Pascal Leroy, Pablo G. Morato, Jonathan Pisane, Athanasios Kolios, Damien Ernst(2023), “IMP-MARL: a Suite of Environments for Large-scale Infrastructure Management Planning via MARL”, NeurIPS 36, Datasets and Benchmarks. https://proceedings.neurips.cc/paper_files/paper/2023/hash/a7a7c0c92f195cce85f99768621ac6c0-Abstract-Datasets_and_Benchmarks.html ; https://doi.org/10.52202/075280-2329 .

[발표 결과] 최대 100 agent를 포함한 인프라 검사·보수 benchmark에서 중앙집중 학습/분산 실행이 다른 학습구성에 비해 규모 확장에 유리하고 다수 환경에서 전문가 heuristic을 능가했다고 발표했다. 시뮬레이션 평가이며 현장 생산라인 경제성의 직접 실증은 아니다. 정확한 환경별 비용 절감액은 not found(공식 초록 확인 범위).

[제안] TAKT의 최소 상태 추정 및 제어 모델은 다음 형태로 분리한다.

$$p(x_{k+1}\mid x_k,a_k),\quad p(o_k\mid x_k,v_k),\quad
b_k(x)=P(x_k=x\mid o_{\le k},a_{<k},v_{\le k}).$$

$x$는 열화·물리 상태, $o$는 센서 관측, $v$는 검사 종류 및 교정 상태, $a$는 유지보수 행동, $b$는 상태 belief(확률 또는 확률밀도), 각 상태량의 물리 단위는 부품별 정의. 검사/교정과 수리의 물리 전이를 혼합하지 않는다. 다음은 사용자 공장 목표에 맞춘 유한 기간 비용 정의다.

$$J(\pi)=E_\pi\left[\sum_{k=0}^{H-1}(C_{PM,k}+C_{CM,k}+C_{I,k}+C_{\mathrm{capacity},k}+C_{\mathrm{quality},k}+C_{\mathrm{other},k})+C_{\mathrm{terminal}}\right].$$

각 $C$는 해당 tick에서 발생한 비용(원/게임단위), $H$는 판 길이(tick), $C_{\mathrm{terminal}}$은 사전 정의한 종료 시점 잔존 손실. 기대값은 초기상태 및 외생 난수에 대해 취한다. 생산능력 손실을 실제 생산 부족·정지와 중복 회계하지 않는다. 자원별 계획시간 $T_{\rm sched}$과 가용시간 $T_{\rm ready}$의 비율, 양품 수, 정비정지시간, 고장수, 계획 미충족량도 별도 기록한다. 정비 자원 공유 및 의무 안전조치는 feasibility constraint다. 근거 방향: https://link.springer.com/article/10.1186/s43065-024-00098-9 및 https://proceedings.neurips.cc/paper_files/paper/2023/hash/a7a7c0c92f195cce85f99768621ac6c0-Abstract-Datasets_and_Benchmarks.html ; 비용식과 제약 명세는 본 연구의 설계다.

예후 score와 정책 cost를 서로 대신하지 않는 비교표:

| 모듈 | 입력 제한 | 통과 기준 |
|---|---|---|
| Prognostics | 발행 시점까지의 센서 및 정비정보 | 봉인 무정비 사건을 기준으로 확률·순위·보정 성능 |
| Inspection | 검사 전 정보 | 독립 참조계측에 대한 선택 보정 정확도 |
| Decision policy | 당시에 가능한 상태 및 자원 | 실제 시뮬레이션 결과에서 안전·가동·경제조건 |
| Evaluator | 시험 후 로그 + 권한 분리 oracle | 추정값과 숨은 정답의 일치, 중첩 위반 검출 |

기존 프로젝트 브리프 01-FACTORY-SIM-BRIEF.md의 AMS 진단·레버·실물 해결·경제 판정 분리 방향과도 부합한다(내부 잠정 자료, 공개 문헌 결과가 아님). 가장 위험한 설비가 이미 정비 예약되어 레버가 없는 경우, 위험을 제대로 예측했는지와 추가 조치가 가능한지를 따로 판정한다.

## 6. 실운영 자료의 새 증거: 데이터센터와 풍력

### 6.1 Backblaze: 고장=1에 선제교체가 섞이는 직접 사례

Backblaze, “Backblaze Drive Stats for Q3 2024” (2024, 사업자 공식 원자료 설명). https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2024/ . 공개 데이터 및 스키마: https://www.backblaze.com/cloud-storage/resources/hard-drive-test-data .

[확립된 해당 데이터 정의] 운영 드라이브를 교체한 고장 사례를 reactive와 proactive로 분류한다. 전자는 작동 불능 등, 후자는 SMART/파일시스템 징후에 따라 임박한 고장을 판단한 선제 제거다. 공개 Drive Stats의 이진 failure 필드에는 두 유형이 함께 포함되었고 2024 Q3 보고서의 유형 통계는 내부 유지보수 ticket과 연계해 얻었다. 당시 자료에 개별 유형 필드가 없었다고 명시된다. 아래는 그 분기 공식 통계이며 분모는 모델별/전체의 고장으로 분류된 드라이브 수이지 설치된 전체 드라이브 수가 아니다.

| 구분 | reactive | proactive | 분모 | proactive 비율 |
|---|---:|---:|---:|---:|
| 전체 | 640 | 721 | 1,361 | 53.0% |
| HGST | 194 | 177 | 371 | 47.7% |
| Seagate | 258 | 272 | 530 | 51.3% |
| Toshiba | 124 | 221 | 345 | 64.1% |
| WDC | 64 | 51 | 115 | 44.3% |

출처: https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2024/ (Reactive vs. proactive drive failures). 수치의 의미는 해당 분기의 라벨 조성이지 전체 fleet의 검열률이 아니다. 사업자는 설치 불량을 교정한 뒤 오류가 사라진 경우 고장 라벨을 수정하는 사례도 설명했다. 데이터의 실제 row별 선제/사후 교체 라벨을 포함하는 최신 버전, 제거된 드라이브의 미개입 고장시간, 운영 정책 propensity, 이를 활용한 IPCW 순위복구 수치: not found.

[제안] 공개 fleet 자료를 넣을 때 endpoint_semantics 필드를 의무화한다. 예: physical_failure / risk_triggered_replacement / combined_removal / unrelated_retirement / unknown. Backblaze의 공개 failure만으로는 combined removal 기준의 모델을 평가할 수 있지만 무정비 물리 고장 위험의 독립 참답으로 사용할 수 없다. 집계 분리 비율을 각 자산에 임의 배분하는 것도 금지한다. 설치 불량·계측 오류·참 열화를 재확인할 때 독립 검사 결과를 원래 라벨과 별도로 저장한다.

### 6.2 풍력의 실제 정비보고: 첫 수명과 반복 고장 강도는 다르다

Julia Walgern, Fraser Anderson, Athanasios Kolios, Katharina Fischer(2026), “Field-Data-Based Wind Turbine Reliability Modelling: Quantifying Effects of Operating Age, Design and Technological Development”, Wind Energy 29(5):e70108. https://doi.org/10.1002/we.70108 ; 공개 원문 https://publica-rest.fraunhofer.de/server/api/core/bitstreams/1e563d8b-3969-49f5-80ff-4ea869acbc80/content .

[실운영] 정비보고를 기반으로 1,089기, 4,200 운전년 초과(해상 1,755년, 육상 2,489년), 2006–2024년 자료를 분석했다. RDS-PP와 ZEUS 분류체계를 이용했고, 단순 reset으로 해결되지 않고 부품 교체가 필요한 corrective maintenance를 이 연구의 고장으로 규정했다. 부분시스템의 연령에 따른 고장 강도와 설계 차이를 분석했다. 이 데이터는 공유하지 않는다고 논문이 명시한다. 출처 원문 §2.1–2.2 및 Data Availability, 위 DOI/PDF. PDF 텍스트는 열람했으나 페이지 화면 캡처는 cache miss로 실패했다.

[확립된 구별] 위험집합의 $n_j$와 사건수 $d_j$에 대한 Nelson–Aalen 누적 강도는

$$\widehat\Lambda(t)=\sum_{t_j\le t}d_j/n_j.$$

$n_j$는 해당 시점 추적·노출 중인 자산 수, $d_j$는 해당 사건 수, 누적 강도는 무차원이다. 수리 가능한 자산의 시간가변 반복고장 강도 $\nu(t)=dE[N(t)]/dt$의 단위는 건/자산시간이고, $N(t)$는 누적 고장 건수다. 첫 사건의 hazard와 반복 사건의 rate를 구별한다. 논문은 Nelson–Aalen 및 비동질 Poisson 과정 회귀를 활용하였다. 근거 https://doi.org/10.1002/we.70108 . 두 사례 간 고장률 비교도 운전연령, 설비설계, 정비 분류 및 노출 단위를 일치시켜야 한다.

[이전] 고장 후 reset·교체·부분수리의 이력을 보존한 fleet 원장과 단일 부품 수명 episode 원장을 분리한다. 공개 수명 자료가 없어 해당 1,089기에서 미개입 반사실 평가기를 재현하는 것은 not found. 설비별 고장 강도를 소모품 Weibull 수명 또는 제품 품질의 보편값으로 복사하지 않는다.

## 7. 합성 benchmark, 실험실 참조계측, 운영 fleet의 증거 등급

기존 일반 보고서가 NASA 자료의 상세 필드·수량을 다루었으므로 이번에는 서로 다른 검증 목적 및 추가 후보를 표로 정리한다. 시드 출처를 다시 확인했다. Arias Chao, Kulkarni, Goebel, Fink(2021), Data 6(1):5, https://www.mdpi.com/2306-5729/6/1/5 (직접 접근 429), DOI https://doi.org/10.3390/data6010005 ; NASA 서지 https://ntrs.nasa.gov/citations/20210020068 ; 데이터 생성의 NASA 설명 https://ntrs.nasa.gov/citations/20205001125 ; PHM 목록 https://data.phmsociety.org/nasa/ . NASA 설명과 PHM 17번 항목에서 실제 비행 조건을 사용한 합성 열화임을 확인했다.

| 자료/연구 | 증거 종류 | 채점에 실제로 활용할 수 있는 것 | 확인하지 못한 것 |
|---|---|---|---|
| N-CMAPSS, 2021, Data 6:5, https://doi.org/10.3390/data6010005 | 물리모델 합성 RTF | 검증된 EOL 정의의 완전 궤적을 인공 절단해 평가기 복원 시험 | 실제 예방정비 정책, 실제 제거 부품 무정비 고장시간, 종료사유 전체 파일 검증: not found |
| C-MAPSS, NASA https://data.phmsociety.org/nasa/ | 합성 RTF | 완전 학습 궤적 재분할 | 실제 정비 이유 및 물리적 참조계측: not found |
| NASA PHM #18 aluminum lap joint; Peng 외(2015), Journal of Intelligent Material Systems and Structures 26(8):965–979. https://data.phmsociety.org/nasa/ ; https://phm-datasets.s3.amazonaws.com/NASA/18.+Fatigue+Crack+Growth+in+Aluminum+Lap+Joint.zip | 실험실 피로시험 | Lamb wave 센서와 광학적 표면 균열길이 참조의 비교; 검사누락 인공시험 후보 | 모든 시편의 독립 기능고장 종료시점 및 정책별 정비 라벨: not found |
| NASA #11 randomized battery usage; Bole, Kulkarni, Daigle(2014), PHM Society, https://data.phmsociety.org/nasa/ | 실험실 무작위 부하와 기준 충방전 | 주기적 기준 상태계측 및 사용 조건 분리 | 실제 예방교체 결과 및 수명 검열 사유: not found |
| Backblaze Drive Stats, https://www.backblaze.com/cloud-storage/resources/hard-drive-test-data | 실제 운영 공개 자료 | 관측 고장/교체 사건, 시계열 입력, 자료 버전 및 라벨 감사 | 개별 예방·사후 유형의 공개 확인 및 무정비 oracle: not found |
| 풍력 Walgern 외(2026), https://doi.org/10.1002/we.70108 | 실제 운영 비공개 원자료의 공개 논문 | 사건 정의와 노출시간·반복고장 집계 참고 | 원자료 다운로드와 개인별 반사실 결과: not found |
| Open Bandit Dataset, https://openreview.net/forum?id=tyn3MYS_uDT | 실제 정책별 운영 로그(비제조) | 로깅 정책별 OPE 평가 설계 | 설비 열화시간·정비비·생산능력: not applicable |
| IMP-MARL, https://proceedings.neurips.cc/paper_files/paper/2023/hash/a7a7c0c92f195cce85f99768621ac6c0-Abstract-Datasets_and_Benchmarks.html | 인프라 의사결정 시뮬레이션 | 상태·오류관측·검사·보수·비용 분리 | 제조 현장 교정 계수 및 자연 고장시각: not found |

[기존 근거와의 연결] Jean-Pierre Noot, Mikaël Martin, Etienne Birmele(2025), International Journal of Prognostics and Health Management 16(2), https://doi.org/10.36001/ijphm.2025.v16i2.4260 ; https://papers.phmsociety.org/index.php/ijphm/article/view/4260 . 공식 초록을 다시 확인했다. C-MAPSS/N-CMAPSS에서 censor-aware LSTM/Transformer의 경쟁력, 높은 검열 및 충분한 데이터에서의 상대적 이점을 보고했다. 이는 학습 방법의 성능 민감도이지 관측된 운영 fleet에서 편향된 평가기 순위를 복구했다는 결과가 아니다. 구간별 N-CMAPSS 정확한 수치 전체와 실제 fleet 정보성 검열별 성능: not found(기존 일반 보고서와 동일한 제한).

### 7.1 정량 연구 결과를 같은 종류로 오인하지 않는 표

| 연도/저자·발표장 | 직접 확인한 민감도 또는 관측 수치 | 종류 | 이전 범위 |
|---|---|---|---|
| 2021 Ehrhardt 외, Journal of Applied Statistics | 실제 금융 포트폴리오 불량 약 2–6%; 인공 수락률 약 50%까지 분석 | 선택 편향 연구 | 희소 사건·중첩 감사, 수명값 전용 금지. https://pmc.ncbi.nlm.nih.gov/articles/PMC9041715/ |
| 2025 Prince 외, PLOS ONE | 소표본/저사건에서 Brier 추정 차이 0.2–0.3 사례 | 생존평가 모의시험 | 검열모형 적합 및 표본 정밀도 민감도. https://doi.org/10.1371/journal.pone.0318349 |
| 2025 Boyer 외, Statistics in Medicine | 원고 모의실험 naive MSE 상대편향 -5.4%; DR도 두 nuisance 오류 시 실패 | 정적 인과 평가 | 1회 개입 DR 진단. https://arxiv.org/abs/2308.13026 |
| 2025 Noot 외, IJPHM | 고검열 조건 및 충분한 자료에서 censor-aware 예후의 이점(정확한 N-CMAPSS 표 전체 not found) | 합성 RUL | 학습 민감도와 평가 편향 분리. https://papers.phmsociety.org/index.php/ijphm/article/view/4260 |
| 2026 Lillelund 외, UAI | 12개 반합성 자료, 평가오차 평균 12–16% 감소 | 의존 검열 평가 | copula 민감도 팔, 직접 현장 보장 없음. https://proceedings.mlr.press/v337/lillelund26a.html |
| 2024 Backblaze, 공식 운영 보고 | 721/1,361=53.0% 선제교체 | 실운영 라벨 구성 | 고장 정의 감사, 예측오차 개선값 아님. https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2024/ |
| 2026 Walgern 외, Wind Energy | 1,089기, 4,200 운전년 초과 | 운영 반복고장 분석 | 사건·노출 기준, 무정비 score 복원 아님. https://doi.org/10.1002/we.70108 |

## 8. X050의 추가 실험 계약: 완전 궤적을 이용한 검열·검증·정책 평가기 감사

다음은 새 설계이지 실제 NASA 파일로 실행해 얻은 결과가 아니다. 기존 일반 보고서의 P0–P6/E0–E6과 봉인·자산 분할을 유지한다. 이번에는 다른 정책 로그, 참조검사 선택, 부분식별, 추정량 실패 탐지에 관한 축을 추가한다. 참고: https://doi.org/10.1371/journal.pone.0318349 ; https://proceedings.mlr.press/v337/lillelund26a.html ; https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://proceedings.mlr.press/v235/khan24b.html ; https://openreview.net/forum?id=tyn3MYS_uDT .

### 8.1 고정할 것과 바꿀 것

1. C-MAPSS/N-CMAPSS의 검증된 완전 종료 궤적을 원본-버전-hash-종료정의와 함께 봉인한다. 완전 기능고장인지 benchmark EOL인지 별도 명시하고, 애매한 종료를 oracle에서 분리한다. 자산 단위 고정 split, 동일 예측 발행 시점, 동일 horizon, 동일 테스트 후보를 사용한다. 미래 RUL과 잠재 health는 scoring 프로세스에만 제공한다.
2. 먼저 정책 개입 이전의 동일 landmark 모집단을 고정한다. 여러 정책이 landmark 이전에 이미 자산을 제거했다면 공통 초기집단 목표와 정책별 살아남은 집단 목표를 구별한다. 각 모델에 다른 평가 모집단을 부여하지 않는다.
3. 정책은 당시 관측치 $z_{ik}$에 따라 실행하도록 정의한다. 예시 $p_{ik}=\operatorname{logit}^{-1}(\alpha+\beta z_{ik}+\gamma q_{ik}^{\rm queue})$에서 $p_{ik}$는 해당 기회의 개입 확률, $z_{ik}$와 표준화 대기지표 $q_{ik}^{\rm queue}$는 무차원. $\alpha,\beta,\gamma$는 무차원 설계계수. 자원 제약에서 실제 가능한 행동만 선택하고, 조건부 실제 선택확률을 기록한다. 훈련 자료로 목표 검열 강도를 조절하되 시험 정답으로 재튜닝하지 않는다.
4. $M_i$에서 관측 경로를 물리적으로 잘라 나머지 센서 및 라벨에 접근할 수 없도록 한다. 정답은 별도 채점자만 본다. 참조검사도 독립 난수에 따라 일부만 관측된다. 검열확률과 검사확률, 위험 예측에 쓰인 정보, 행동을 결정한 당시 정보 모두를 남긴다.
5. 별도 단계로 검증된 물리 시뮬레이터에서 실제로 정비를 실행해 용량과 고장 상태가 변하는 정책시험을 시행한다. 단순 궤적 마스킹을 정비효과의 물리 실험으로 간주하지 않는다.

### 8.2 추가 시험 행렬

| 팔 | 로깅/관측 변화 | 비교할 추정 또는 알고리즘 | 통과·기각 해석 |
|---|---|---|---|
| A0 | 완전 무개입 궤적 | oracle BS, IBS, calibration, RUL MAE | 채점 정답 |
| A1 | 독립 검열 | complete-case, marginal, conditional, oracle IPCW | 기본 구현 대조 |
| A2 | 위험 기반 확률 개입 | 동일 모델의 old/target policy G | 정책 변경에 맞는 보정 |
| A3 | 결정론적 강제 정비 | IPCW, 최악/최선 경계, overlap-only 결과 | 중첩 0은 전체 모집단 점 추정 기각 |
| A4 | 숨은 열화변수가 선택에 영향 | 관측 IPCW, oracle IPCW, copula 민감도 | 숨은 교란에서 무조건 성공하면 감사 |
| A5 | 참조검사 선택 편향만 변화 | naive Se/Sp, $q$-weighted Se/Sp, oracle | 선택적 검증 보정 |
| A6 | 실제 계측 편향과 정비정책이 동시에 변화 | 고정 물리 truth, 순차 조건부 검열/검사 보정 | 라벨 오류와 관측 선택을 분리 |
| A7 | 1회 개입만, 종료 상태 확인 | conditional loss, IPW, DR | nuisance 한쪽/양쪽 오류를 비교 |
| A8 | 여러 정책으로 로그 수집 | OPE와 동일 환경에서 직접 재실행 | 정책 가치 추정 오차 |
| A9 | 실제 수리·교정·교체 및 정비용량 | paired 물리·비용·품질 분기 | 예후 성능과 별개 운영 판정 |

검열 강도는 기존 보고서의 실험 그리드를 참조하되 실제 달성 검열률과 원인을 집계한다. 시험할 예시 수준 0, 20, 50, 70, 90%는 실험 조절값이지 공장 현장 표준이 아니다. 중요 사항은 높은 검열률 자체보다 관측 가능한 정보로 조건화한 의존성, 지원집합, 사건수, 검열정책 전환이다. 원문 근거 방향: https://doi.org/10.1371/journal.pone.0318349 ; https://proceedings.mlr.press/v337/lillelund26a.html ; https://papers.phmsociety.org/index.php/ijphm/article/view/4260 .

### 8.3 추정량을 독립 시험하는 수식과 판정

완전 자료의 사건 라벨을 $z_i^0=I(T_i^0\le s+h)$로 할 때

$$BS_m^0(s,h)=n_s^{-1}\sum_{i=1}^{n_s}(z_i^0-r_{mi})^2,\qquad
IBS_m=\frac{1}{h_b-h_a}\int_{h_a}^{h_b}BS_m(s,h)\,dh.$$

$m$은 고정된 후보 모델, $h_a,h_b$는 동일 시간 단위, 점수는 무차원. 이산 그리드에서는 동일 적분 규약을 사용한다. 아래 계산은 본 연구의 보고 정의다.

$$b_{m,e}=\widehat{BS}_{m,e}-BS_m^0,\qquad
\Delta_e=\widehat{BS}_{A,e}-\widehat{BS}_{B,e},\qquad
RR_e=B^{-1}\sum_{b=1}^{B}I(\Delta_{e,b}\Delta_{0,b}<0).$$

$e$는 평가기, $0$은 숨은 oracle, $B$는 독립 반복 수, $RR$은 순위 역전율(분모는 사전 정한 동일 비교 가능 반복, 미식별 및 동점 수는 별도 표기). $b_{m,e}$는 오차이지 예후모델 손실 그 자체가 아니다. 가중 합의 분모 및 effective sample size는 전체 위험집합과 분리해 기록한다. 구간별 sample support, 관측고장·관측생존·검열·불명사유, 추정기 버전, bootstrap 단위, 가중 절단 민감도도 출력한다. 동일 자산의 여러 landmark를 독립 episode 수처럼 계산하지 않는다.

**기각 원칙:**

- complete-case 순위가 완전 정답과 반대이면 해당 평가법을 공식 성능 지표로 즉시 기각한다. 순위가 일치하는 시드만 선택해 보고하지 않는다.
- 관측 가능한 상태에서조차 가중 보정이 oracle 수준을 사전 허용범위 내에서 복구하지 못하면 새 평가기를 채택하지 않는다. 허용오차는 용도·표본 정밀도와 함께 정해야 하며 모든 산업 공통 기준은 not found.
- 강제개입으로 $G=0$ 또는 미지원 행동이 있는 경우 점 추정 전체 성공으로 판정하지 않는다. 지원 영역 성능과 전체 부분식별 경계를 분리한다.
- copula나 결과모형을 이용하여 추정된 결과는 모형 의존 추정으로 표시한다. 그 가정을 바꿨을 때 순위가 바뀌면 결론 보류.
- 예후 score의 통과와 실제 정비정책의 경제·생산능력 게이트는 별도다. 정비로 고장 수가 줄어도 검사·정비로 인한 처리량 감소가 더 크면 자동 승격하지 않는다.

근거: https://doi.org/10.1371/journal.pone.0318349 ; https://proceedings.mlr.press/v337/lillelund26a.html ; https://proceedings.mlr.press/v235/khan24b.html ; https://arxiv.org/abs/2308.13026 ; https://link.springer.com/article/10.1186/s43065-024-00098-9 . 구체적인 판정 계약 및 산식은 제안이다.

### 8.4 추가 로그 필드(기존 스키마에 대한 증분)

| 그룹 | 추가 필드와 의미 |
|---|---|
| 정책 지원 | logging_policy_version, action_set, action_propensity, joint_selection_context, feasibility_reason, override_reason |
| 관측·검사 | reference_selection_probability, reference_protocol, test_result, reference_result, reference_uncertainty, calibration_version |
| 예측 | estimand_id, decision_time, policy_assumed, available_feature_cutoff, landmark_risk_set_id, horizon_unit |
| 사건 | physical_failure_confirmed, proactive_reason, reactive_reason, unrelated_removal, endpoint_semantics, decision/execution/detection timestamps |
| 평가 | censor_model_fit_policy, censor_model_fit_split, support_fraction, bound_lower/upper, weight_diagnostics, oracle_delta, not_identifiable_reason |
| 정비·경제 | inspection_capacity_time, actual_maintenance_start/end, resource_reserved, downstream lost output, terminal_rule, independent outcome ID |

필드 추가의 근거: 다중 로깅정책 https://openreview.net/forum?id=tyn3MYS_uDT ; 선택적 참조검사 https://doi.org/10.1016/j.jclinepi.2022.01.022 ; 정책별 검열모형 https://doi.org/10.1371/journal.pone.0318349 ; 실제 고장 라벨 https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2024/ ; 부분식별 https://proceedings.mlr.press/v235/khan24b.html . 위 필드명은 구현 명세의 제안이며 문헌의 공인 표준 스키마가 아니다.

## 9. 확인된 것, 조건부인 것, 공백

| 판단 | 등급 | 확인 범위 |
|---|---|---|
| 동일 시험 모집단에서도 검열모형 적합 자료와 정규화가 Brier 평가를 바꿀 수 있음 | 특정 모의실험/실자료에서 확립 | https://doi.org/10.1371/journal.pone.0318349 |
| 관측 공변량만으로 독립성이 성립하지 않을 때 copula 기반 평가가 후보가 됨 | 2026년 방법론 및 반합성 결과, 가정 의존 | https://proceedings.mlr.press/v337/lillelund26a.html |
| DR는 두 nuisance 오류에 모두 강건함 | 잘못된 주장; 두 모형이 함께 틀리면 편향 가능 | https://arxiv.org/abs/2308.13026 |
| 지원집합 외에는 가정 없는 유일한 점 추정 불가 | 확립된 식별 문제 | https://proceedings.mlr.press/v235/khan24b.html |
| 선제 교체와 실제 고장이 공개 fleet의 고장 필드에 함께 존재할 수 있음 | 사업자 직접 확인 | https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2024/ |
| 독립 참조검사, 다중 정책 로그가 무정비 반사실 고장을 항상 알려줌 | 성립하지 않음; 별도 식별 필요 | https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://openreview.net/forum?id=tyn3MYS_uDT |
| 실제 fleet에서 예방정비로 제거된 자산의 무정비 고장시각 전수 관측 및 IPCW 순위 복원 실증 | not found | 조사한 Backblaze·풍력·NASA 자료의 한계: https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2024/ ; https://doi.org/10.1002/we.70108 ; https://data.phmsociety.org/nasa/ |
| TAKT 현장 검증용 censoring copula 파라미터·Lipschitz 상수·정비 최적 임계값 | not found | 실험으로 검증할 가정 및 용도별 값 |

조사 제약: 2021–2026년 공개 학회·저널·사업자 원문을 중심으로 검색했다. Prince, Ellis, Ehrhardt, Koutas, Backblaze 및 PHM/NASA 페이지는 본문 또는 명세를 직접 열람했다. Boyer는 저자 공개 원고의 본문과 표 및 최종 서지를 확인했다. Walgern 원문 PDF 텍스트는 읽었으나 screenshot 요청이 cache miss였다. Lillelund 2026년은 학회 공식 색인 초록·서지로 확인했고 원문 PDF 열기는 실패했다. 따라서 해당 논문은 보고된 집계 결과 이상의 재현·세부 정리를 주장하지 않는다. MDPI 시드 URL 429, 일부 Wiley/PMC 본문 403·CAPTCHA, ETH 페이지 500으로 확인 불가한 곳은 저자 원고, 공식 초록 또는 NASA/PHM 원문 명세로 보완했다. 데이터 ZIP을 다운로드하여 실행하거나 현장 실측을 수행하지 않았다. 실험 행렬, 손계산 경계와 평가 계약은 독자적으로 제안한 것이며 검증 결과를 사칭하지 않는다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 우선순위·추가 권고 | 이웃 분야에서 가져오는 변화 | 직접 근거 |
|---|---|---|
| P0 · 고장/선제교체/검사 라벨 분리 | 실제 운영의 합성 endpoint를 물리 고장으로 오인하지 않음 | https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2024/ ; https://doi.org/10.1002/we.70108 |
| P0 · 평가대상 정책의 검열모형 적합 | 모델 봉인과 G 적합 분리, train/test 검열전환 시험 | https://doi.org/10.1371/journal.pone.0318349 |
| P0 · 의존 검열의 음성 대조와 민감도 | 숨은 열화·작업자 판단, copula 후보를 oracle과 비교 | https://proceedings.mlr.press/v337/lillelund26a.html |
| P0 · 부분식별 순위 판정 | positivity 실패 시 경계/미결로 처리, complete-case 역전 기각 | https://proceedings.mlr.press/v235/khan24b.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9041715/ |
| P0 · 독립 참조검사 확률 및 오류 기록 | 정상 판정에서도 확률표본, 물리 변화와 검사 선택 분리 | https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://doi.org/10.1002/9781394220243.ch10 |
| P0 · 봉인 완전 궤적과 마스킹 | 금융 인공 거절·반합성 검열 방법을 NASA 평가기로 이전 | https://doi.org/10.1080/01605682.2022.2057819 ; https://proceedings.mlr.press/v337/lillelund26a.html ; https://data.phmsociety.org/nasa/ ; https://doi.org/10.3390/data6010005 |
| P1 · DR 별도 팔 | 1회 결정부터 가중·결과모형의 실패를 각각 재현 | https://doi.org/10.1002/sim.70287 ; https://arxiv.org/abs/2308.13026 |
| P1 · 다중 정책 로그 및 OPE 검증 | 정책별 선택확률 및 자원제약, 직접 재실행 비교 | https://openreview.net/forum?id=tyn3MYS_uDT ; https://doi.org/10.1073/pnas.2014602118 |
| P1 · 실험실 독립 참조 자료 보강 | 균열 광학계측·배터리 기준 측정으로 계측 검증 | https://data.phmsociety.org/nasa/ |
| P1 · 예후와 제어 성능 분리 | 피드백 위험, 검사·수리·가용성·경제 별도 평가 | https://www.nature.com/articles/s41746-024-01408-x ; https://proceedings.mlr.press/v267/perdomo25a.html ; https://link.springer.com/article/10.1186/s43065-024-00098-9 ; https://proceedings.neurips.cc/paper_files/paper/2023/hash/a7a7c0c92f195cce85f99768621ac6c0-Abstract-Datasets_and_Benchmarks.html |
