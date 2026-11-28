---
id: E102-webgpt-critic
question_id: E102
domain: simulation-evaluation
source: webgpt-critic
title: 같은 기준 시드를 공유한 효과 예측에서 평가 누출 막기
origin: platform_all/factory_automation_mvp_web/claude/math-third-batch-review-20261128.md — 다른 팔도 같은 기준 시드를 써서 새 시드 성능 미상
---
# E102 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E102 비판 보고서 — 공유 기준판 대비 학습의 높은 정확도를 왜 믿으면 안 되는가

조사일: 2026-11-29. 범위: 정책 효과 대리모형의 검증 실패, 재현 실패, 무효 결과, 불확실성의 과소 추정, 조합 외삽, 과대표집, 최적화 후 선택 편향. 비용이 작을수록 좋은 유한구간 시뮬레이션을 가정한다.

## 0. 판정 요약

**공유 기준판을 사용한 학습 자체를 반대하지 않는다. 반대하는 것은 공유 기준판에 관한 조건부 예측 성능을 신규 기준판의 일반화 증거로 승격하는 일이다.** 공분산을 정확히 계산했다고 해서 새 정책 조합의 효과가 식별되는 것은 아니다. 그룹 분할을 수행했다고 해서 서로 다른 모집단에 대한 정확도가 보장되는 것도 아니다. 본 보고서의 합성 반례에서는 기준판을 암기하는 모델의 부호 정확도가 공유 기준판 시험에서 92.5%였으나, 모든 기준판·시드·시나리오·절대 정책 값이 미관측인 시험에서 55.0%, 구조가 바뀐 스트레스 시험에서는 40.625%였다. 이 숫자는 아래 §7의 실행 결과이지 실공장 관측이나 보편적 성능 한계가 아니다.

| 판정 | 반대 증거 또는 제한 | 프로젝트에 적용할 판단 |
|---|---|---|
| 확립: 대수적 결과 | 동일 기준판의 실현 잡음은 여러 대비에 재등장한다. 공유된 실행의 식별자가 특징으로 노출되면 다른 행의 레이블을 통해 이를 추정할 수 있다. | 랜덤 행 분할은 cold-start 검증으로 사용 금지. 단, 이미 알려진 기준판의 추가 후보 보간은 별도 용도. |
| 실증: 재현 실패 | Kapoor & Narayanan의 누수 수정 후 내전 예측에서 복잡한 모델의 기존 회귀 대비 우위가 사라짐. https://doi.org/10.1016/j.patter.2023.100804 | 기존 시험 점수가 높다는 이유만으로 surrogate 채택 금지. |
| 실증: 무효 결과 | Ahlmann-Eltze, Huber & Anders의 신규 유전자 교란 조합 벤치마크에서 단순 가산 예측기가 복잡한 모델보다 강했다. https://doi.org/10.1038/s41592-025-02772-6 | 평균·무효과·단일 레버 효과 합을 모두 대조군에 포함. |
| 확립된 제한 및 실증 | CV fold 평균을 독립으로 취급한 오차 CI는 과소 포함될 수 있고, 조건부 분포무관 보정은 추가 가정 없이 보장되지 않는다. https://doi.org/10.1080/01621459.2023.2197686 ; https://doi.org/10.1093/imaiai/iaaa017 | 독립 외부 블록, 적절한 추정 대상, 실제 포함률이 필요. |
| 조건부·반례 | 과대표집은 분류 순위를 개선하지 않고 확률 보정을 악화시킬 수 있다. https://doi.org/10.1093/jamia/ocac093 | 희귀 고장 학습용 균형과 실제 발생 확률 평가를 분리. |
| 조건부·반대 방향 | 공통 난수와 동일 기준판은 적절히 사용하면 비교 분산을 줄인다. 최적화에 사용한 표본과 판정 표본을 분리하는 것이 핵심이다. https://doi.org/10.1016/S0167-6377(98)00054-6 | CRN 폐기 대신 실행 계보를 보존하고 봉인된 새 블록에서 확인. |
| 미확인 | 자동차 물류·TAKT AMS와 동형인 공유 기준판 데이터 및 신규 기준판·시나리오·정책 조합을 동시에 봉인한 공개 산업 benchmark: **not found**. | 실데이터 검증 완료 또는 범용 합격률을 주장하지 말 것. |

### 0.1 선행 보고서와 차별화, 조사 방법과 한계

GitHub master의 일반 조사 보고서 E102를 확인했다. 원본: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E102/webgpt.md (확인한 blob SHA 8c47c917563fb60f986e957739070cc0c65b6c57). 원 보고서는 공유 대조군 공분산, CRN, 그룹 분할, stochastic kriging, GLS, 중요도 가중, 그룹 conformal과 SimOpt 기반 재고 예제를 다룬다. 이를 다시 일반론으로 정리하지 않고, 본문에서는 그 방법도 실패하는 조건, 음성 대조군과 비교 기준의 강화, 보정 및 배포의 반례를 조사했다. 원 보고서 자체의 GLS 대 평균 부호 정확도 차이 +1.11%p, 95% bootstrap 구간 [-6.67,+8.89]%p와 그룹 포함률 49/60(81.67%)은 유용한 미확증 증거다. 원 보고서 자체 계산이며 독립적으로 재실행하지 않았다. 이 수치만으로 GLS 자체를 일반적으로 반증할 수 없다.

일반 웹 검색어: data leakage reproducibility, unseen perturbation combinations additive baseline, drug synergy cold split, few clusters wild bootstrap, cross validation confidence interval failure, calibration under dataset shift, imbalance correction calibration, optimizer's curse stochastic programming, simulation benchmark unseen baseline policy. Deep Research는 사용하지 않았다. 저자·출판사 원문 HTML, arXiv 저자본, 공식 데이터·코드 문서를 확인했다. Kapoor & Narayanan은 최종 저널 검색 결과 및 저자 arXiv 본문을 확인(초판과 저널 집계가 다르므로 저널 수치만 사용). Bates 등은 출판 기록 및 arXiv 원문을 열람했다. van den Goorbergh 등과 Ahlmann-Eltze 등은 본문·방법 및 수치 확인. MacKinnon & Webb, Mak 등, Smith & Winkler는 서지와 출판사 초록 수준의 증거이며 세부 수치 표의 직접 원문 재현은 **not found**. Ovadia와 D'Amour, WILDS는 공식 논문 초록에서 확인되는 결론에 한정했다. 일부 출판사 접근이 403/reCAPTCHA를 반환했다. 원시 공개 생물학 데이터 전체 다운로드/실행은 하지 않았다. 이는 반대 사례를 찾는 목적 지향 검색이지 체계적 문헌고찰이나 메타분석이 아니다.

프로젝트 배경: 내부 요약 00-PROJECT-BRIEF.md 및 01-FACTORY-SIM-BRIEF.md의 잠정 수치. 파일의 공개 URL 및 원시 실행 행: **not found**. 기존 프로젝트 대리모형의 실제 누수 여부, 독립 난수 스트림 계보, 모집단 고장 빈도, 실제 합격 기준: **not found**. 따라서 아래의 실패 가설은 실제로 이미 발생했다고 단정하지 않는다. 비용 단위, 레버 단위, 90% 명목 포함률 등 합성 예제의 수치는 이 연구에서 정한 시험 조건이며 운영 계약이 아니다.

## 1. (a) 의사결정 대상부터 잘못 정의할 수 있다

### 1.1 같은 '효과 예측'의 네 가지 서로 다른 문제

기준 팔 b, 후보 팔 a, 시나리오 s, 독립 외생 경로 r, 결정 시점 t, 예측 구간 H를 정의한다. Y(s,r,t,a)는 그 구간의 비용(비용 단위/실행), D=Y(b)-Y(a)는 절감량(같은 단위)이다. 양수이면 후보가 좋다. OTIF 차이는 반대로 후보-기준으로 정의하고 퍼센트포인트를 사용한다. 이 정의는 프로젝트에 대한 제안이다.

$$
m(x,a,b)=E_R[D\mid X_t=x],\quad
p_\delta(x,a,b)=P_R(D>\delta\mid X_t=x).
$$

X_t는 결정 당시 관측된 상태, δ는 의미 있는 최소 절감량이다. m은 새 외생 경로의 평균 효과이고 p는 실제 개선 확률(0~1)이다. 실제 D 한 건과 m의 부호를 같다고 가정할 수 없다. 예를 들어 가상의 효과 분포에서 D=+1일 확률 0.9, D=-20일 확률 0.1이면 p_0=0.9이지만 평균 m=-1.1 비용/실행이다. 부호 분류 90%에 성공해도 경제적으로 최악의 선택일 수 있다. 이는 확률 기대값에서 직접 도출한 반례이며 프로젝트 실측이 아니다.

| 예측 대상 | 배포 시 가용 정보 | 성능 주장에 필요한 외부 표본 | 실패 사례 |
|---|---|---|---|
| 같은 기준판 내 추가 팔 | 그 기준판에서 이미 계산한 다른 대비 혹은 실행 장부가 실제로 존재 | 동일 기준판 내 미실행 팔; 배포와 동일한 관측 예산 | 알려진 기준판 암기가 합법일 수 있음. 새 기준판 일반화 주장은 불가 |
| 신규 기준판의 첫 후보 | 현재까지 상태, 팔 설정, 외생 입력의 분포만 | 새 기준판 원시 실행, 새 난수 계보 | 사후 기준 비용·미래 장부·실현 시드 ID를 특징에 쓰면 누수 |
| 기준판을 선실행한 뒤 후보 평가 | 위 정보 + 실제로 한 번 계산한 기준판 장부 | 독립 기준판 선실행과 후보 측정 | 무실행 surrogate와 평가 시간을 동일하다고 주장하면 안 됨 |
| 새 환경에서 정책 추천 | 결정 시 가용한 시나리오 설명, 레버의 허용 범위 및 제약 | 새 시나리오·팔·원인군, 실제 후보 선택 결과 | 좋은 평균 MAE가 최선 후보 선택이나 안전 제약을 보장하지 않음 |

근거: Kaufman, Rosset, Perlich & Stitelman (2012), ACM Transactions on Knowledge Discovery from Data 6(4), Article 15, https://doi.org/10.1145/2382577.2382579 (정보의 정당한 가용 시점과 누수 정의); Smith & Winkler (2006), Management Science 52(3), 311–322, https://doi.org/10.1287/mnsc.1050.0451 (선택 후 편향). 표는 이를 TAKT에 적용한 설계안이다.

### 1.2 분모 오류와 지표 자체의 불량

관측 행은 (기준 run_id, 후보 run_id, decision_id)의 대비, 독립 표집 단위는 실제 독립 생성된 외생 경로·초기 상태의 묶음이다. 한 고장 주입 사건에서 10개 레버를 평가한다고 독립 고장 10개가 생기지 않는다. 체크포인트 분기, 공통 수요, 고장 발생 계획이 공유되는 경우를 동일 계보로 기록한다. 다른 seed 숫자가 실제 난수 독립성을 보장한다는 증거: **not found** (프로젝트 실행 원장 필요). 같은 seed 값이어도 독립 스트림 계보가 증명되면 다른 표본일 수 있다. 이는 프로젝트용 관측 계약이며 구조적 종속 누수의 문헌 근거는 https://doi.org/10.1016/j.patter.2023.100804 이다.

내부 물류 요약에는 종료 시점에 미완료인 늦은 작지에 지각비가 0일 가능성이 보고되어 있다(잠정 내부 주장; 공개 URL: not found). 이를 그대로 목표로 사용하면 학습·시험 모두 같은 잘못된 장부에 대해 정확해질 수 있다. 예를 들어 가정상 지각비가 완료 시만 청구되면 마감 전 일부러 완료하지 않는 팔이 비용상 유리하게 레이블링될 수 있다. **레이블 정의의 오류는 split으로 치료되지 않는다.** 미완료 작지·OTIF·법규·품질을 별도 판정하고 장부 변경 시 모든 모델 레이블 및 증거 계약을 버전 변경하여 재평가할 것을 제안한다. 실제 장부 수정 후 효과 크기: **not found**.

AMS 내부 요약의 81개 평가 가능 이벤트, 실제 해결 0/81, 표적 시험의 장비 고장 6건 중 직접 유지보수 5건 물리적 해소(경제 조건까지 통과 1건)는 근거 단계가 다름을 보여주는 잠정 수치다(내부 자료, 공개 URL: not found). 후보 레버가 존재하지 않는 사례를 제외하면 성능 모집단을 좁히게 된다. 따라서 예측 부호 정확도, 후보 존재율, 실제 실행 가능률, 경제·품질 포함 해결율의 분모를 분리한다. 수치 성능을 AMS 전체 실제 해결률로 승격하는 근거: **not found**.

## 2. (b) 공분산을 고려해도 실패하는 이유

### 2.1 기준판 공유가 무조건 해롭다는 주장에 대한 반례

동일 블록 g의 원시 결과 벡터 Y_g를 대비 행렬 L_g로 변환한다. 행 j는 기준에 +1, 후보에 -1을 갖는다. 다음은 공분산의 정의에서 도출된다.

$$
D_g=L_gY_g,\quad \Sigma_D=L_g\Sigma_YL_g^T.
$$

$$
\operatorname{Cov}(D_j,D_k)=\operatorname{Var}(Y_b)-\operatorname{Cov}(Y_b,Y_k)-\operatorname{Cov}(Y_j,Y_b)+\operatorname{Cov}(Y_j,Y_k).
$$

Y와 D의 단위가 비용/실행일 때 공분산 단위는 (비용/실행)^2이다. CRN에서 단일 차이의 분산은 다음과 같다.

$$
\operatorname{Var}(D)=\sigma_b^2+\sigma_a^2-2\rho_{ba}\sigma_b\sigma_a.
$$

동일 분산 σ²이고 ρ=0.9라면 0.2σ², 독립이면 2σ², ρ=-0.9라면 3.8σ²다. 가정으로부터의 계산으로 문헌 실측 범위가 아니다. 완전히 공유된 외생 잡음 U가 두 팔에 같은 가산항으로 들어가면 차이에서 정확히 소거된다. 따라서 공유 기준판을 제거하면 오히려 비교가 불안정해질 수 있다. 반대로 정책이 충돌 이벤트나 시간 순서를 반대로 움직여 음의 공분산이 생기면 CRN 분산 감소 주장은 실패한다. 일반 조사와 중복되는 수학적 전제의 원전: Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 . 추가적인 긍정 반례: Mak, Morton & Wood (1999), Operations Research Letters 24(1–2), 47–56, https://doi.org/10.1016/S0167-6377(98)00054-6 은 확률계획의 네 시험 문제에서 공통 난수로 최적성 격차 추정 분산을 줄인 사례를 보고한다(초록 수준). 분산 감소의 정확한 비율 및 TAKT 전이: **not found**.

### 2.2 공분산 추정과 미관측 정책 효과의 식별은 다르다

모형 D=Xβ+u에서 GLS의 추정식과 가정:

$$
\hat\beta=(X^TWX)^{-1}X^TWD,\quad W=\hat\Sigma_D^{-1}.
$$

X는 행별 결정 정보의 특징행렬, β는 효과 계수, W는 역공분산 가중(비용 단위의 역제곱), u는 오차다. 참 공분산을 알고 X가 충분한 rank를 가지며 E[u|X]=0이어야 조건부 선형 평균을 적절히 추정한다. 공유 기준판 수가 적어 공분산 역행렬이 불안정하거나 평균 함수가 잘못되면 GLS가 새 팔을 잘 예측한다는 결론은 나오지 않는다. 공분산이 완전히 정확해도 훈련에서 한 번도 관측하지 않은 레버 조합에만 작용하는 상호작용 I(a_1=a_2=1)가 있다면 그 계수를 알 수 없다.

$$
D_1(x)=\beta x,\quad D_2(x)=\beta x+M\,1[\text{미관측 조합}].
$$

훈련에 해당 조합이 없으면 두 함수는 훈련상 동일하며 M은 임의의 비용/실행 값이다. 어떤 공분산 보정도 이 정보 부재를 제거하지 못한다. 위 식은 구성한 식별 불가능성 반례다. D'Amour 등(2022), JMLR 23(226), 1–61은 여러 모델이 훈련 도메인의 비슷한 검증 성능을 보이지만 실제 배포 스트레스 조건에서 다르게 작동하는 underspecification을 보고한다. https://jmlr.org/papers/v23/20-1335.html . 이는 GLS 실패에 대한 직접 실험이 아니며 여기서는 외삽의 비식별성 근거로 적용한다.

제안: 훈련 폴드별 상관행렬의 고유값·조건수, 원시 실행 수, 각 계수 지지 팔 수, shrinkage 강도, OLS 대 GLS 외부 성능을 보고한다. ridge 또는 random effect도 신규 그룹에서 관측되지 않은 랜덤효과를 평균 0 등 모집단 가정으로 예측해야 한다. 훈련 잔차 공분산과 실제 미래 잡음 공분산이 일치하는지 프로젝트 실측: **not found**.

### 2.3 한 축 그룹 분할이 다른 축 누수를 제거하지 않는다

| 시험 | 봉인 축 | 남을 수 있는 착시 | 반대 결론이 성립하는 조건 |
|---|---|---|---|
| 행 무작위 분할 | 대비 ID | 같은 원시 기준판과 후보 실행, 역방향 대비 중복 | 알려진 기준판 추가 예측이 배포 목표이고 동일 정보가 주어지면 타당한 조건부 검증 |
| leave-seed-out | RNG 계보 | 같은 시나리오·팔에서 이미 학습한 구조 | 고정 판/기존 팔의 새 난수 실현이 목표라면 적절 |
| leave-scenario-out | 시나리오 가족 | 팔 재사용, 체크포인트 복제, 고장 발생 프로필 유사 | 실제 배포가 알려진 판만 대상으로 하면 극단 외삽 시험은 주목적보다 비관적 |
| leave-combination-out | 정규화한 전체 정책 조합 및 기준 정책 | 단일 레버 구성요소는 학습에 존재 가능; 기준 실행 공유 | 알려진 레버의 새 조합 보간과 신규 레버의 cold start는 별도 |
| strict joint | 기준/후보 원시 ID, 체크포인트 계보, RNG family, 판 가족, 팔 조합 모두 | 시나리오/팔 관계 구조가 훈련에 없는 외삽; 표본 부족 | 배포 목표가 진짜 신규 판·팔의 조합인 경우 적절한 스트레스 시험이지 언제나 주배포 평균은 아님 |

근거: Kapoor & Narayanan (2023), Patterns 4(9), 100804, https://doi.org/10.1016/j.patter.2023.100804 ; Koh et al. (2021), ICML, PMLR 139, 5637–5664, https://proceedings.mlr.press/v139/koh21a.html . 표의 구체적 축은 프로젝트용 설계다.

실행 원장을 그래프로 취급한다. 대비의 양 끝은 raw run ID, 공유 초기 상태·난수 경로·공통 데이터 생성기 계보 간선을 추가한다. 금지된 공유 계보의 연결 성분을 분할 원자로 사용한다. 단, scenario family나 arm family까지 모두 하나의 그래프에 무조건 합치면 거대 연결 성분만 남을 수 있다. 그 경우 사전 지정한 holdout 축의 교집합에 있는 교차 행을 purge하거나 분할 후 새 실행을 생성한다. 가능한 정당한 독립 분할이 없으면 **검증 불가**이지 임의 랜덤 분할로 대체한 성공이 아니다. 삭제된 행/팔/고장 유형과 사유를 원장에 기록한다. 결론 전이의 정량 수치: **not found**.

### 2.4 CV 표준오차도 누수와 별개의 실패 원인이다

폴드 손실 L_k를 비교하여 K개 폴드 평균 Lbar의 불확실성을 계산할 때:

$$
\operatorname{Var}(\bar L)=K^{-2}\left(\sum_k\operatorname{Var}(L_k)+2\sum_{k<l}\operatorname{Cov}(L_k,L_l)\right).
$$

L은 예측 손실(비용/실행 또는 무차원 정확도), K는 폴드 수다. 단순한 SD/√K는 공분산 항을 누락한다. 그룹을 제대로 나눠도 서로 겹치는 훈련 집합 때문에 폴드 손실이 독립이 아닐 수 있다. Bates, Hastie & Tibshirani (2024), JASA 119(546), 1434–1445, https://doi.org/10.1080/01621459.2023.2197686 ; 저자 원문 https://arxiv.org/abs/2104.00673 §1.1은 n=90, p=1000, 실제 비영 계수 4개, Bayes 오류 20%인 희소 로지스틱 모의실험 1,000반복에서 명목 미포함 10%인 CV CI의 실제 미포함이 31%였고 폭을 약 1.6배 늘려야 했다고 보고한다. 이는 **예측오차 추정의 신뢰구간**이지 개별 예측구간 포함률이 아니다. OLS에서 CV가 특정 고정 모델보다 재훈련되는 모델들의 평균적 예측오차를 추정한다는 결과도 구별해야 한다. 31% 및 1.6배를 프로젝트 보정 계수로 사용하지 않는다.

작은 군집에서는 군집강건 표준오차나 wild bootstrap도 자동 해결책이 아니다. MacKinnon & Webb (2017), Journal of Applied Econometrics 32(2), 233–254, https://doi.org/10.1002/jae.2508 은 50개 군집이어도 미국 주 인구에 비례한 불균형 크기에서 균형 군집보다 검정 기각률이 높고, 처치 군집이 매우 적으면 wild bootstrap도 실패한다고 보고했다. 같은 저자 (2018), Econometrics Journal 21(2), 114–135, https://doi.org/10.1111/ectj.12107 의 subcluster 방법도 순수 군집 처치 등의 조건을 갖는다. 특정 실제 TAKT 군집 수의 최소 안전선: **not found**. 50개가 안전선이라는 뜻이 아니다.

제안: 고정 모델을 봉인하여 동일 시험 블록의 두 모델 손실 차이를 계산하고 독립 블록 단위 paired CI를 산출한다. 시나리오가 표집된 모집단인 경우 시나리오 자체의 반복도 필요하다. 고정 판 두 개에서 seed를 수백 개 생성해도 새 판의 분산을 측정한 것은 아니다. 최종 시험 후 재학습하면 그 CI가 바로 새 모델의 오차를 보장한다고 기록하지 않는다(Bates 등 위 원문).

## 3. 희귀 원인 과대표집과 보정의 반례

희귀 고장 f를 q_f 비율로 학습 또는 시험하고 실제 결정 기회에서의 비율을 π_f라고 하자. 둘 모두 합 1의 무차원 비율이다. 각 고장군의 조건부 손실 μ_f=E[loss|f]가 배포에서도 유지된다면

$$
R_{\pi}=\sum_f \pi_f\mu_f,\quad R_q=\sum_f q_f\mu_f.
$$

고장군 내부 조건부 분포가 이동하면 위의 학습 추정치 μ_f를 그대로 대입할 근거가 사라진다. 가상 예: 정상 95%, 희귀 5%인 배포에서 모델 A의 정확도는 정상 99%, 희귀 20%, 모델 B는 90%, 70%라고 하자. 균형 시험에서 A=59.5%, B=80%; 실제 비율을 적용하면 A=95.05%, B=89%. 반대로 안전 중요 희귀 고장에서는 B가 더 낫다. 이 수치는 가정의 산술 결과이며 실제 고장률이 아니다. 배포 평균과 최악층/안전층 판단은 어느 하나로 대체할 수 없다.

확률 보정의 단순 prior-shift 반례: 이진 사건 z=1의 훈련 비율 q, 실제 비율 π를 정의한다. 조건부 특징 분포 P(X|z)가 변하지 않고 양 클래스에 지원집합 겹침이 있을 때 Bayes odds로부터

$$
\operatorname{logit}p_{\pi}(x)=\operatorname{logit}p_q(x)+\log\frac{\pi/(1-\pi)}{q/(1-q)}.
$$

p는 사건 확률, logit=log(p/(1-p))로 무차원이다. q=0.5, π=0.01이면 절편 교정량은 약 -4.595; 훈련 모델 p_q=0.5인 사건의 실제 확률은 0.01이다. 단순 예시이며 일반적인 고장 유형 과대표집이 곧 이진 label shift라는 뜻은 아니다. 고장군 조건부 개선 확률까지 바뀌면 prior 교정만으로 해결하지 못한다.

van den Goorbergh, van Smeden, Timmerman & Van Calster (2022), JAMIA 29(9), 1525–1534, https://doi.org/10.1093/jamia/ocac093 ; 본문 https://academic.oup.com/jamia/article/29/9/1525/6605096 . 원문 simulation study 및 Fig.5에서 logistic 및 ridge 모델에 무작위 과소·과대표집과 SMOTE를 적용했으나 AUROC의 체계적 향상이 확인되지 않았다. 불균형을 보존한 모델의 중위 calibration intercept는 -0.05~0.03인 반면, 보정 표집에서는 실제 사건 분율 1%에서 -4.5 이하, 10%에서 -2.1 이하, 30%에서 -0.7 이하였다고 보고한다. 보정 후 원래 불균형 자료로 재보정하면 중위 절편 -0.07~0.03(일부 예외). 절편은 log odds 단위 없는 값이며, 의료 이진 로지스틱 모형의 조건에서 관측된 수치이지 정책 대리모형의 calibration range가 아니다.

검증식:

$$
\operatorname{logit}P(Z=1)=c+d\,\operatorname{logit}\hat p.
$$

Z=1[D>δ], c는 보정 절편, d는 기울기, 이상적인 값은 c=0,d=1이다. calibration-in-the-large는 d=1을 고정하여 별도 계산한다. c<0은 절편 단독 보정에서 과대확률을 시사한다. 기울기 d<1은 확률의 극단화를 시사한다(같은 원문). 실제 평가에서는 희귀 원인별 독립 블록 CI, 분모, Brier 및 calibration curve를 함께 사용한다. 단순 정확도의 분자/분모와 threshold만 조절한 대조군을 별도로 기록한다. 희귀 유형 과대표집으로 surrogate 부호가 개선되는 보편 수치: **not found**.

## 4. (c) 추가 반대 증거의 정량적 조사

| 연구 / 발행처 | 실패 또는 무효 결과, 수치의 단위와 분모 | 전이 조건과 한계 |
|---|---|---|
| Sayash Kapoor, Arvind Narayanan, 2023, Patterns 4(9), 100804 | 최종 논문 집계: 기존 검토 논문 22편에서 17개 분야, 적어도 294개 연구의 누수 문제를 확인. 내전 예측의 오류 수정 후 복잡 ML은 전통적 logistic regression보다 실질적으로 우월하지 않음. https://doi.org/10.1016/j.patter.2023.100804 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10499856/ | 294는 논문 수이지 실패율의 모집단 분모가 아니며 초기 arXiv 수치와 다르다. 모든 ML의 실패 확률로 해석 불가. |
| Constantin Ahlmann-Eltze, Wolfgang Huber, Simon Anders, 2025, Nature Methods 22, 1657–1661 | 5개 foundation model과 2개 다른 DL 모델 비교. Norman 데이터의 100개 단일 교란, 124개 이중 교란 중 62개 훈련/62개 시험, 5회 분할 반복. 주요 오차는 발현량 상위 1,000개 유전자의 L2 거리. 이중 교란에서 단순 가산 모델보다 조사한 복잡 모델의 오차가 컸다. https://doi.org/10.1038/s41592-025-02772-6 | 기준 대조와 단일 구성요소를 알려준 새 조합 검증에 해당. 새 기준판/세포주까지 격리한 시험은 아님. 4개 암 세포주 관련 데이터에 국한. |
| Stephen Bates, Trevor Hastie, Robert Tibshirani, 2024, JASA 119(546), 1434–1445 | n=90, p=1000, 1,000 모의 반복의 90% CI 목표에서 실제 미포함 31%; 약 1.6배 폭 필요. https://arxiv.org/abs/2104.00673 ; https://doi.org/10.1080/01621459.2023.2197686 | 예측오차의 CI이지 미래 개별 대비의 PI가 아님. 모형별 필요한 배수는 일반화 불가. |
| Ruben van den Goorbergh et al., 2022, JAMIA 29(9), 1525–1534 | 사건 비율 1/10/30%의 logistic 모의실험에서 표집 교정의 중위 calibration intercept 각각 -4.5/-2.1/-0.7 이하. https://academic.oup.com/jamia/article/29/9/1525/6605096 | class imbalance 교정의 사례. 실제 고장군 비중/효과 및 모형 구조가 다르면 계수 전용 불가. |
| James G. MacKinnon, Matthew D. Webb, 2017, Journal of Applied Econometrics 32(2), 233–254 | 군집 50개가 있어도 불균형 크기에서 과도 기각, 극소 처치 군집에서 wild bootstrap 실패. https://doi.org/10.1002/jae.2508 | 수치 기각률 표 확인 not found. 정책 대리모형에 대한 직접 벤치마크 아님. |
| Pang Wei Koh et al., 2021, ICML, PMLR 139, 5637–5664 | 10개 실제 분포 이동 데이터셋 모두에서 표준 학습의 OOD 성능이 ID보다 낮고 기존 강건 학습 기법에서도 격차 잔존. https://proceedings.mlr.press/v139/koh21a.html | 데이터셋별 숫자는 별도 지표여서 물류 정확도 범위로 합칠 수 없음. |
| Yaniv Ovadia et al., 2019, NeurIPS 32 | 분포 이동에서 사후 확률 보정 및 여러 불확실성 방법이 실패할 수 있고 모델 평균화 일부는 비교적 강건. https://research.google/pubs/can-you-trust-your-models-uncertainty-evaluating-predictive-uncertainty-under-dataset-shift/ | 분류 실험. 특정 시프트 강도에서 TAKT 대비 예측구간의 수치 범위 not found. |
| Alexander D'Amour et al., 2022, JMLR 23(226), 1–61 | 동등한 ID 검증 성능의 모델도 배포 스트레스에서 서로 다른 행동. https://jmlr.org/papers/v23/20-1335.html | 학습 초기화/모형 선택을 여러 번 바꿔 스트레스 시험을 하라는 근거. 직접 CRN 실험은 아님. |

위 표는 관측된 논문 결과의 범위를 명시한 것이며 수치들을 하나의 메타분석으로 합성하지 않는다. 특히 신규 기준판 대비 학습의 산업 부호 정확도 기준, 유효 기준판 최소 수, 희귀 고장별 전이 성능 및 예측오차 허용 범위: **not found**.

### 4.1 단순 가산 기준을 반드시 이겨야 하는 이유

복수 레버 a=(a_1,a_2)를 동시에 적용할 때 기준 비용 b에서 각 단일 레버의 절감 효과를 독립 학습 블록으로 추정한다.

$$
\hat D_{\rm add}(a_1,a_2)=\hat D(a_1,0)+\hat D(0,a_2),\quad I=D(a_1,a_2)-D_{\rm add}.
$$

I는 상호작용 절감액(비용/실행)이다. 같은 기준판에서 단일 레버의 실제 효과를 선실행하여 구하는 방법은 추가 실행 예산을 소모하므로 동일 정보 모형과 분리한다. 가산 기준 대비 개선이 없으면 복잡 모델이 상호작용을 포착한다는 증거가 부족하다. 반대로 동시 부품 부족, 자원 경합, 병목 이동 때문에 I가 크고 예측 가능하다면 가산 기준이 실패할 수 있다. 그 경우에만 복잡 모델의 추가 정보와 비용을 검증할 이유가 강해진다. Ahlmann-Eltze 등(2025) 본문·Methods의 가산 대조군은 이 설계에 직접적인 유사 사례다: https://www.nature.com/articles/s41592-025-02772-6 . 해당 논문에서 일부 모델은 의도적으로 유리한 설정에서 평가했고 일부는 원래 미관측 교란 예측용이 아니었다. 저자의 구현·적용 한계도 고려해야 하며 모든 foundation model이 모든 문제에서 무효라는 결론은 아니다.

## 5. (d) 공개 검증 재료 — 엄격한 신규 기준판 분할의 증거 부족

| 자료 | 접근/이용 조건 | 시험 분할과 취약점 | 본 질문에 쓸 수 있는 범위 |
|---|---|---|---|
| Ahlmann-Eltze 등 2025 저자 재현 저장소: https://github.com/const-ae/linear_perturbation_prediction-Paper ; 보존본 https://doi.org/10.5281/zenodo.14832393 | 공개 저장소, 코드 MIT. 논문의 데이터 링크 및 중간 계산 자료 제공. 원천 데이터별 별도 이용 조건 전수 확인 not found. | 단일 교란과 일부 이중 교란 학습, 나머지 이중 교란 시험. 공통 무교란 control 및 단일 구성요소 공유. 완전히 미관측 기준판 분할 아님. | 단순 가산 대조군의 중요성을 실제 데이터에서 재검증. 정책별 비용·독립 시드 데이터 없음. |
| Norman 데이터 다운로드(저자 논문 제공 경로): https://figshare.com/ndownloader/files/44477939 ; Adamson: https://dataverse.harvard.edu/api/access/datafile/6154417 ; Replogle: https://dataverse.harvard.edu/api/access/datafile/7458695 및 https://dataverse.harvard.edu/api/access/datafile/7458694 | 저자 Data availability에 공개 데이터로 명시. 원본 데이터별 재배포 조건 not found. | 교란 연구의 관측값. 공유 대조군 재실행 계보·물류 시드 없음. | 동시 레버 조합의 약한 대조군을 찾는 유사 자료; 신규 기준판 검증 대체 불가. |
| DrugComb / PyTDC: Zagidullin et al. (2019), Nucleic Acids Research 47(W1), W43–W51, 공식 데이터 카드 https://pytdc.arcell.ai/datasets/drugsyn/DrugComb ; 벤치마크 https://tdcommons.ai/benchmark/drugcombo_group/overview/ | 공식 데이터 카드 CC BY 4.0: https://creativecommons.org/licenses/by/4.0/ | 카드상 129개 약물, 59개 세포주, 약물 조합-세포주 297,098개. Random Split 및 Cold Cell Line Split 제공. 조합과 세포주·대조군 원시 측정까지 동시에 신규인 고정 split: not found. | 단일 축 cold start가 다른 축의 신규성을 보장하지 않는 사례. 생물학 synergy는 원시 대비 비용과 다름. |
| WILDS: Koh et al. (2021), https://wilds.stanford.edu/ ; https://proceedings.mlr.press/v139/koh21a.html | 공개 코드/벤치마크. 개별 데이터셋 라이선스·다운로드 조건 별도, 전수 확인 not found. | 10개 분포 이동 데이터셋; 환경 OOD 시험. 공유 기준판 및 정책 팔 조합 데이터 아님. | 시나리오 이동을 별도로 평가하고 worst-group 성능 보고하는 설계 참고. |
| E102 기존 SimOpt 예제: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E102/webgpt.md ; 공개 모형 https://simopt.readthedocs.io/en/development/models/sscont.html | 기존 보고서의 코드 및 MIT SimOpt 연구 코드 https://github.com/INFORMSJoC/2022.0011 | 원 보고서가 자체 고정한 분할은 신규 원시 기준판·시드·정확한 팔 조합. 실제 외부 산업 표준이 아닌 공개 모형 재구현. | 기존 일반 보고서에 없는 실패 스트레스(암기, 계수 역전, 보정 이동)를 아래 추가. |

**질문의 엄격한 (d) 요구**: 공개된 실제 산업 연구 데이터가 원시 기준판과 후보 실행 ID, 독립 seed 경로, 완전히 신규 시나리오와 기준/후보 정책 조합의 고정 split을 함께 포함하는 검증 재료는 **not found**. 유사 공개 재료를 이 요구에 부합한다고 표시하지 않는다. 아래 완전히 명시된 합성 benchmark는 이 보고서 안에 코드와 결과를 포함하여 별도 데이터 다운로드 없이 재생성할 수 있다. 제3자 데이터는 포함하지 않는다. 자체 코드 예제는 연구 및 재현에 사용할 수 있도록 제공하지만 저장소 전체 라이선스를 변경하지 않는다. 공개된 고정 시드와 분할은 이후 반복 튜닝에 노출되므로 확증 시험은 다른 미공개 시드로 다시 봉인해야 한다.

## 6. (e) 반증 가능하게 평가 지표를 정의한다

비용 대비 d_gj, 예측 pnt_gj, 잔차 e_gj=d_gj-pnt_gj, 그룹 g=1,...,G, 각 후보 j=1,...,m_g, 배포 또는 설계 가중 w_gj≥0, W=sum w_gj. 아래 식은 비교를 위한 프로젝트 정의다.

$$
SA_\delta=\frac{\sum_{gj}w_{gj}1[(d_{gj}>\delta)=(pnt_{gj}>\delta)]}{W},\quad
MAE=\frac{\sum w_{gj}|e_{gj}|}{W},\quad
RMSE=\sqrt{\frac{\sum w_{gj}e_{gj}^2}{W}}.
$$

이진 SA는 개선 여부에 관한 정확도(0~1)이며 δ는 비용/실행이다. 중립/불확정 범위를 별도 클래스 또는 abstain으로 세면 분모를 별도로 명시해야 한다. MAE와 RMSE는 비용/실행이다. 단순히 SA가 높다고 선택 정책의 손실이 작다는 보장이 없다. 위험한 잘못된 개선 예측은

$$
FIR=\frac{\sum 1[pnt>\delta,\ d\le\delta]}{\sum 1[pnt>\delta]}.
$$

FIR은 개선으로 추천한 후보 중 실제로 최소 개선을 충족하지 못한 비율이다. 추천 0건이면 정의되지 않아 not found로 남긴다. 추천을 전혀 하지 않아 위험률을 좋게 보이는 문제를 막기 위해 추천율 및 실제 효과의 regret를 함께 보고한다.

$$
Regret_g=\max(0,\max_j d_{gj})-d_{g,\hat a}
$$

hold의 효과는 0, 제약 통과 후보 집합에서만 oracle 최대를 계산한다. 미실행 후보의 참값이 없으면 정확한 oracle regret: not found. 제약 위반 추천을 비용 regret으로 상쇄하지 않는다. 이 선택 편향의 배경: Smith & Winkler (2006), Management Science, https://doi.org/10.1287/mnsc.1050.0451 .

### 6.1 모델 선택 과정의 최적화 편향

후보가 모두 동일한 평균 효과 μ이고 불편 추정 오차 ε_j가 있어 \hat m_j=μ+ε_j라고 하자. 최고 추정치를 고르면

$$
E[\max_j\hat m_j]-\mu=E[\max_j\epsilon_j]\ge0.
$$

비용/실행 단위. 부등식은 최대값이 각 성분보다 크다는 사실 및 E[ε_j]=0에서 성립한다. 오차들이 동일한 공통 잡음이면 편향은 0일 수 있고, 후보별로 독립적인 변동이 있으면 일반적으로 양수다. 두 후보의 오차가 독립 N(0,σ²)이면 E[max ε]=σ/√π (max(x,y)=(x+y+|x-y|)/2에서 도출). 독립 오차를 가정한 예이며 CRN에서 유효 후보 수가 줄면 크기는 달라진다. 수많은 후보를 빠르게 시험하는 surrogate는 이 편향을 증폭할 수 있다. 기대효과가 큰 후보를 찾았다는 증거는 선택에 쓰지 않은 독립 실행에서 확인한다. Smith & Winkler 위 연구; Mak, Morton & Wood (1999), Operations Research Letters, https://doi.org/10.1016/S0167-6377(98)00054-6 (표본 최적값의 낙관 편향과 독립 격차 평가).

### 6.2 보정이 모든 조건에서 성립한다는 주장에 반대한다

모형 고정 후 독립 보정 그룹의 최대 절대오차 A_g=max_j |e_gj|를 계산하고 G_c개 점수의 k=ceil((G_c+1)(1-α)) 순서통계량 q를 사용한다. k>G_c이면 q=∞. 구간은 [pnt-q,pnt+q], q와 폭은 비용/실행. 교환가능한 그룹과 동일한 점수 정의를 전제로 하는 순위 논리다. 그룹 크기나 시나리오 조성, 팔 생성 방식 또는 모델 선택 과정이 달라지면 정리의 가정이 성립하지 않는다. 전반적으로 높은 포함률을 개별 희귀층의 보장으로 해석할 수도 없다.

Barber, Candès, Ramdas & Tibshirani (2021), Information and Inference 10(2), 455–482, https://doi.org/10.1093/imaiai/iaaa017 은 분포무관 조건부 예측보장의 근본적인 한계를 설명한다. 분포 이동하에서 일반적인 사후 보정이 실패할 수 있다는 경험적 근거는 Ovadia et al. (2019), NeurIPS 32, https://arxiv.org/abs/1906.02530 . 보정이 유효한 조건과 보장 대상(개별 행·전체 그룹·특정 고장군)을 따로 적는다.

$$
C_{\rm row}=\frac{\sum_{gj}1[|e_{gj}|\le q]}{\sum_g m_g},\quad
C_{\rm group}=\frac{\sum_g1[\max_j|e_{gj}|\le q]}G.
$$

$$
IS_\alpha=2q+\frac2\alpha\max(|e|-q,0).
$$

IS는 대칭구간의 interval score(비용/실행, 낮을수록 좋음); 과도하게 넓은 구간의 벌점과 미포함 오차의 벌점을 함께 계산한다. 원전 Gneiting & Raftery (2007), JASA 102(477), 359–378, https://doi.org/10.1198/016214506000001437 . 본 연구 예제의 그룹 최대값 구간은 행별 중앙 분위수 구간이 아니므로 IS는 비교 진단으로 해석한다. 확률형 모델은 Brier score BS=Σw(p_i-1[d_i>δ])²/W를 추가 보고한다(p_i는 확률이고 pnt는 비용 점 예측으로 다른 기호). 아래 합성 모델은 확률 출력 없이 구간을 보정했으므로 Brier의 실제 산출값은 **not found**.

## 7. 실제 재현 실험 — 잘못된 성공과 정당한 실패를 함께 만들기

### 7.1 설정 및 공개 benchmark manifest

목적은 모델 성능을 자랑하는 것이 아니라 공유 기준판 암기가 왜 강한 가짜 신호인지를 검증하는 것이다. 단일 외생 잡음 U_g를 기준 비용에만 넣고 후보 팔의 효과에는 독립 잡음을 넣는다.

$$
Y_{g0}=100+U_g,\quad Y_{gj}=100-\beta_s x_j-E_{gj},\quad
D_{gj}=\beta_s x_j+U_g+E_{gj}.
$$

x_j=a_j-b_g∈{-2,-1,1,2}는 무차원 레버 차이. U_g~N(0,8²), E_gj~N(0,1²)는 비용/실행 단위, 서로 독립으로 생성한다고 가정. 정상 β_s=2 비용/실행/레버 단위; 스트레스 환경 β_s=-2, U_g의 표준편차=16. 기준판을 한 번 만들고 4개 후보에 재사용한다. 정상 대비의 분산=65, 서로 다른 팔 공분산=64, 상관=64/65≈0.9846. 스트레스 분산 257, 공분산 256. 모형의 선택된 값에서 도출한 계산이며 실제 산업 공분산으로 전용 금지.

| 집합 | 시나리오 s | seed | 기준 정책 b (첫/둘째 시나리오) | 후보 팔 | 고유 기준판 / 잠재 대비 |
|---|---|---|---|---|---:|
| Train/Warm | 0,1 | 1000–1039 | 0,5 | b+{-2,-1,1,2} | 40 / 160 |
| Strict calibration | 2,3 | 2000–2039 | 20,25 | 동일 상대 레버, 새로운 절대 팔 | 40 / 160 |
| Strict test | 4,5 | 3000–3039 | 40,45 | 동일 상대 레버, 새로운 절대 팔 | 40 / 160 |
| Shift test | 6,7 | 4000–4039 | 60,65 | 동일 상대 레버, 새로운 절대 팔 | 40 / 160 |

각 집합의 두 시나리오당 20개 독립 seed. 총 원시 기준 160개, 후보 640개, 원시 실행에 해당하는 값 800개, 대비 640개. 모든 시나리오 ID, seed, 절대 팔(기준 포함)이 집합 간 서로 다름을 코드에서 assert한다. 한 차원의 팔을 사용하므로 다중 레버 조합 상호작용을 직접 검증하지는 않는다. 신규 절대 정책은 검증하되 상대 레버값의 지지집합은 동일하다. Strict에서는 조건부 생성 법칙을 그대로 두고 새로운 ID를 부여했으므로 보간의 양호한 조건이고, Shift는 생성 법칙의 구조 변화라는 더 강한 반례다.

Warm에서 각 기준판의 4행을 무작위 순열로 2행 학습, 1행 보정, 1행 시험에 사용한다. 이 설정은 무작위 row split의 누수를 의도적으로 강제한 양성 대조군이다. 같은 기준판 정보를 실제 배포에서 사전 계산한 경우에만 합법적인 평가다. Strict 및 Shift의 기준판 레이블은 예측에 쓰지 않는다. 모델은 M0(훈련 평균), M1(선형 OLS), M2(선형 OLS+학습 기준판 잔차 평균 암기, 미관측 그룹에는 0). M2는 의도적인 누수 탐지기이지 배포 권고 모형이 아니다. 모델 간 훈련 데이터는 동일한 80행(40개 기준판 × 2행)이다. 상대 레버 x와 훈련 그룹 ID만 특징/캐시로 사용한다. 미관측 그룹에서 M2=M1이라는 점을 숨기지 않는다.

### 7.2 재생성 코드 (실행 확인: Python, NumPy 2.3.5)

~~~python
import numpy as np
from math import ceil

X=np.array([-2.,-1.,1.,2.])
def make(s0,b0,seed0,shift=False):
    rows=[]
    for j in range(40):
        s=s0+j//20; b=b0+5*(j//20); g=seed0+j
        rng=np.random.default_rng(g)
        u=rng.normal(0,16 if shift else 8)
        e=rng.normal(0,1,4)
        y0=100+u; a=b+X
        ya=100-(-2 if shift else 2)*X-e
        rows.append((s,b,g,a,y0,ya,y0-ya,rng.permutation(4)))
    return rows

tr=make(0,0,1000)
ca=make(2,20,2000)
te=make(4,40,3000)
st=make(6,60,4000,True)
sets=lambda rs:(set(r[0] for r in rs),
                set(r[2] for r in rs),
                set(float(a) for r in rs for a in [r[1],*r[3]]))
for i,rs in enumerate([tr,ca,te,st]):
    for prev in [tr,ca,te,st][:i]:
        assert all(not(a&b) for a,b in zip(sets(rs),sets(prev)))

x=np.concatenate([X[r[7][:2]] for r in tr])
y=np.concatenate([r[6][r[7][:2]] for r in tr])
m=y.mean()
beta=np.linalg.lstsq(np.c_[np.ones(len(x)),x],y,rcond=None)[0]
cache={r[2]:np.mean(r[6][r[7][:2]]-beta[0]-beta[1]*X[r[7][:2]])
       for r in tr}

def pred(r,idx,model):
    if model=='mean':
        return np.full(len(idx),m)
    return beta[0]+beta[1]*X[idx]+(
        cache.get(r[2],0) if model=='memorizer' else 0)

def arrays(rs,which,model):
    idx=lambda r:r[7][2:3] if which=='rowcal' else (
        r[7][3:] if which=='rowtest' else np.arange(4))
    return (np.array([r[6][idx(r)] for r in rs]),
            np.array([pred(r,idx(r),model) for r in rs]))

def q90(y,p):
    v=np.max(abs(y-p),axis=1)
    k=ceil((len(v)+1)*.9)
    return np.sort(v)[k-1]

def score(y,p,q):
    e=y-p; ok=abs(e)<=q
    return (((y>0)==(p>0)).sum(),y.size,
            np.mean(abs(e)),np.sqrt(np.mean(e**2)),
            q,ok.sum(),ok.all(axis=1).sum(),len(y),
            np.mean(2*q+20*np.maximum(abs(e)-q,0)))

print('numpy',np.__version__,'mean',m,'beta',beta)
for model in ['mean','linear','memorizer']:
    y,p=arrays(tr,'rowcal',model)
    q=q90(y,p)
    print(model,'warm',score(*arrays(tr,'rowtest',model),q))
    y,p=arrays(ca,'all',model)
    qc=q90(y,p)
    for name,rs in [('strict',te),('shift',st)]:
        y,p=arrays(rs,'all',model)
        print(model,name,score(y,p,qc),'wrong q',q,
              'coverage',np.mean(abs(y-p)<=q),
              'case',y[0],p[0])
print('test row',te[0][:7], 'shift row',st[0][:7])

# Paired resampling of independent seeds within each fixed scenario
for name,rs in [('strict',te),('shift',st)]:
    y,p=arrays(rs,'all','memorizer')
    _,p0=arrays(rs,'all','mean')
    a=(((y>0)==(p>0)).astype(float)-((y>0)==(p0>0))).mean(1)
    d=(abs(y-p)-abs(y-p0)).mean(1)
    rng=np.random.default_rng(9090)
    ix=np.c_[rng.integers(0,20,(9999,20)),
             rng.integers(20,40,(9999,20))]
    print(name,'delta acc',a.mean(),
          np.quantile(a[ix].mean(1),[.025,.975]),
          'delta MAE',d.mean(),
          np.quantile(d[ix].mean(1),[.025,.975]))
~~~

### 7.3 실행 결과 및 반례 해석

훈련 평균 -1.99161, 선형 회귀 계수 [절편 -1.73627, 기울기 2.26973]. 아래 수치는 위 코드 실제 실행 결과를 반올림한 것이다. 모든 비용 수치의 단위는 비용/실행이다. 부호 정확도의 분모는 Warm 40행(40개 기준판), Strict/Shift 각각 160행(40개 기준판), 그룹 포함률 분모는 40개 기준판. 모든 집합 내 그룹 크기는 일정하고 가중 균등이다.

| 시험 | 모델 | 부호 정확도 | MAE | RMSE | 보정 q | 행 포함 | 그룹 동시 포함 | 평균 IS |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Warm | M0 평균 | 21/40 = 52.50% | 7.037 | 8.425 | 13.847 | 37/40 | 37/40 | 32.734 |
| Warm | M1 선형 | 23/40 = 57.50% | 6.488 | 7.654 | 12.907 | 35/40 | 35/40 | 27.801 |
| Warm | M2 암기 | 37/40 = 92.50% | 1.050 | 1.376 | 2.131 | 33/40 | 33/40 | 6.012 |
| Strict | M0 평균 | 64/160 = 40.00% | 8.784 | 10.162 | 16.457 | 146/160 | 31/40 | 37.113 |
| Strict | M1 선형 | 88/160 = 55.00% | 8.625 | 9.586 | 14.170 | 145/160 | 35/40 | 33.535 |
| Strict | M2 암기 | 88/160 = 55.00% | 8.625 | 9.586 | 14.170 | 145/160 | 35/40 | 33.535 |
| Shift | M0 평균 | 89/160 = 55.625% | 10.161 | 12.506 | 16.457 | 130/160 | 27/40 | 54.060 |
| Shift | M1 선형 | 65/160 = 40.625% | 11.141 | 13.848 | 14.170 | 110/160 | 14/40 | 72.205 |
| Shift | M2 암기 | 65/160 = 40.625% | 11.141 | 13.848 | 14.170 | 110/160 | 14/40 | 72.205 |

명목 90% 보정이 사용되었으나 Warm의 그룹은 한 개 행씩이고 Strict/Shift는 네 개 팔의 동시 포함이다. Warm과 Strict/Shift는 시험 행 집합도 다르므로 정확도 차이 전체를 누수에 의한 순수 인과효과로 간주하지 않는다. 동일 DGP의 Strict에서 M2가 M1과 정확히 같아졌다는 것이 핵심이다. M2의 Warm q=2.1307을 Strict에서 부적절하게 재사용하면 행 포함률 7/160=4.375%에 불과했다. 반면 Strict calibration을 새 그룹으로 수행하면 145/160=90.625%, 그룹 35/40=87.5%이다. 엄격한 분할의 calibration/test는 시나리오와 절대 팔은 다르나 이 합성 DGP에서는 정상 조건의 동일 분포를 공유하도록 설계되었다. Shift에서는 그룹 포함률 14/40=35%로 하락한다. 이는 구조가 바뀌면 보정도 무력해질 수 있다는 반례이며 conformal 순위 정리 자체가 틀렸다는 증거는 아니다. Warm q는 그룹 크기 및 정보 가용 조건 모두 달라서 cold-start에 적용할 수 없다.

독립 블록의 paired stratified bootstrap(각 시험 시나리오 20개 기준판을 복원추출; 9,999회, RNG 9090)의 비교:

| M2-M0 | 부호 정확도 차이 (%p), 95% percentile 구간 | MAE 차이 (비용/실행), 95% 구간 |
|---|---:|---:|
| Strict | +15.0 [0.0,30.0] | -0.15853 [-0.26784,-0.05637] |
| Shift | -15.0 [-28.75,0.0] | +0.98003 [0.61926,1.35964] |

Strict에서 크기 예측은 평균보다 개선되었으나 부호 정확도 개선 하한은 0이다. Shift에서는 MAE가 명백히 악화되며, 방향도 반대이나 정확도 차이 CI의 끝이 0이다. 훈련 모델·보정 집합 및 두 시나리오는 고정했으며 CI는 해당 고정 시나리오의 seed 반복 변동만 표현한다. 이 구간을 새로운 시나리오 모집단 전체로 해석하지 않는다. 9,999번의 bootstrap은 독립 9,999개 기준판이 아니다.

### 7.4 실제 held-out 사례

Strict: 시나리오 4, seed 3000, 기준 팔 b=40, 기준 비용 103.51122. 다음 네 후보는 전부 훈련 및 보정에서 처음 보는 절대 팔이다.

| 후보 a | 실제 후보 비용 | 참 절감 D | M2 예측 | 부호 적중 |
|---|---:|---:|---:|---|
| 38 | 104.65140 | -1.14018 | -6.27572 | 예 |
| 39 | 102.58942 | +0.92180 | -4.00599 | 아니오 |
| 41 | 98.93118 | +4.58004 | +0.53346 | 예 |
| 42 | 96.73645 | +6.77478 | +2.80319 | 예 |

Shift: 시나리오 6, seed 4000, b=60, 기준 비용 92.48584.

| 후보 a | 실제 후보 비용 | 참 절감 D | M2 예측 | 부호 적중 |
|---|---:|---:|---:|---|
| 58 | 96.34941 | -3.86358 | -6.27572 | 예 |
| 59 | 99.40465 | -6.91881 | -4.00599 | 예 |
| 61 | 101.96237 | -9.47654 | +0.53346 | 아니오 |
| 62 | 102.70236 | -10.21652 | +2.80319 | 아니오 |

모두 같은 비용 단위/실행. 두 번째 그룹에서 M2의 최고 점 예측 a=62는 hold 대비 10.21652 비용/실행의 손해다. hold를 포함해 실제 regret=10.21652. Strict의 q=14.17043 구간은 최고 점 예측에서도 0을 포함하므로 구간 기반 보수적 승인 규칙이면 두 사례의 개선을 확증하지 않는다. 합성 예제에서 비용만 모델링했고 OTIF·안전·품질은 계산하지 않았다. 그러한 제약의 검증은 **not found**.

### 7.5 반증 기준 및 지식베이스에 반영할 계약

다음은 이 비판 보고서의 제안이며 프로젝트가 정해야 하는 경제·안전 수치의 대체물이 아니다.

| 가설 | 실패/무효 조건 | 후속 조치 |
|---|---|---|
| 신규 기준판에서 대리모형이 유효하다 | 금지된 원시 run, checkpoint, RNG, scenario 또는 arm 교집합 존재 | 해당 신규성 주장 무효. 재분할/새 실행 |
| 단순 방법보다 방향 예측 우위가 있다 | 사전 고정한 개선폭의 paired CI 하한 미충족 | 채택 보류. 현재 점수 및 단순 가산/평균과 비교 |
| 공분산 인식이 성능에 필요하다 | 같은 정보·같은 분할에서 OLS 대비 MAE/SA/선택 regret 개선 근거 없음 | 공분산은 통계 추론에 유지하되 복잡 예측기 선택은 보류 |
| 보정으로 불확실성을 통제했다 | 목표 그룹 포함률/폭/위험 허용 한도 미충족, 또는 교환가능성 위배 | 보장 표기 금지, 새 보정·보류·full simulation |
| 희귀 원인을 잘 다룬다 | 균형 시험 외에 실제 배포 가중/층별 독립 블록 근거가 없거나 필수층에서 실패 | 실제 발생 원장 수집, 별도 안전층 계약 |
| 모형이 정책을 개선한다 | 모형이 고른 후보의 독립 재실행에서 hold/기존 정책 대비 경제·OTIF·품질 계약 위반 | surrogate는 screening에만 유지 또는 되돌림 |

권고할 음성 대조군: 기준판별 그룹 내 레이블을 블록 단위로 재배정해 진짜 특징-효과 관계를 파괴한 후 점수가 여전히 높으면 ID/전처리 누수를 의심한다(원래 교환가능한 층 내에서만 permutation). 기준판 ID만 사용하는 모형, 기준판 장부가 없는 모형, 알려진 그룹 효과를 제거한 모형을 나란히 평가한다. 대조군의 성능이 높다고 누수가 확정되는 것은 아니며 실제 정보 계약을 검토한다. 이 실험은 위 보고서의 합성 암기 대조군과 구별되는 향후 권고이며 실제 TAKT 음성 대조군 실행값은 **not found**.

지식베이스의 주장별 필수 필드 제안:

~~~yaml
claim: E102-critic-synthetic
status: not_validated_for_promotion
target: single_realization_cost_savings
unit: cost_per_run
information_mode: cold_start_without_baseline_outcome
sampling_unit: independent_generated_seed_baseline_block
train_labeled_contrasts: 80
train_baseline_count: 40
calibration_baseline_count: 40
strict_test_baseline_count: 40
strict_test_contrasts: 160
strict_test_scenarios: 2
strict_arm_overlap: 0
strict_seed_overlap: 0
strict_scenario_overlap: 0
strict_sign_accuracy: 0.55
strict_sign_accuracy_baseline: 0.40
strict_accuracy_difference_CI95_pp: [0.0, 30.0]
strict_mae: 8.62549857
strict_mae_difference_CI95: [-0.26784, -0.05637]
strict_group_coverage: 0.875
shift_group_coverage: 0.35
warm_group_memorizer_sign_accuracy: 0.925
nominal_coverage: 0.90
shift_mean_function_changed: true
uncertainty_scope: fixed_trained_model_fixed_scenario_seed_variation
rare_fault_deployment_weights: not_found
industrial_external_validation: not_found
~~~

추가로 실제 프로젝트에서 ledger_version, simulator_version, 원시 실행 해시, 정책 조합의 정규화 해시, 최초 결정시각, 특징 생성시각, raw arm 별 실행 성공 여부, 실패/중단/미실행 팔 수, 희귀 고장 노출 횟수 및 모든 제외 사유, 선택된 정책과 독립 확인 결과를 남긴다. 테스트를 본 다음 어떤 특징을 선택했다면 해당 결과는 exploratory로 되돌린다. 이 필드는 제안 규격이며 국제 표준 스키마는 아니다.

## 8. 최종 결론 — 이 관점이 우리 경우에 바꾸는 것

**검증 실패를 증거로 저장해야 한다.** 단순 모델과 차이가 없거나 보정이 옮겨가지 못한 결과도 폐기할 데이터가 아니라 적용 가능 범위를 알려주는 증거다. 공유 기준판의 학습 효율을 유지하되, 새 기준판에 대한 성능과 신규 조합에 대한 효과 식별은 별도의 실험으로 입증한다. 원래 연구와 이 비판 연구 모두 모형 예측이 실제 정책 해결로 연결된 외부 산업 증거는 not found. 본 합성 반례는 실제 프로젝트의 모델이 실패했다는 판정이 아니라, 높은 행 단위 점수로는 일반화 주장을 정당화할 수 없다는 재현 가능한 반례다.

| 이 시각에서 바꾸는 사항 | 지지하는 근거 URL |
|---|---|
| 기존 기준판의 추가 팔과 신규 기준판 첫 팔을 서로 다른 주장으로 기록하고, 사후 정보를 차단 | Kaufman et al., 2012, ACM TKDD https://doi.org/10.1145/2382577.2382579 ; Kapoor & Narayanan, 2023, Patterns https://doi.org/10.1016/j.patter.2023.100804 |
| 기준판 암기 대조군·새 시나리오/팔 joint holdout·구조 이동 스트레스 시험을 의무화 | Koh et al., 2021, ICML https://proceedings.mlr.press/v139/koh21a.html ; D'Amour et al., 2022, JMLR https://jmlr.org/papers/v23/20-1335.html ; 본 보고서 §7의 자체 재현 |
| 평균·무효과·가산 효과 및 현재 점수법을 복잡 surrogate의 대조군으로 추가 | Ahlmann-Eltze et al., 2025, Nature Methods https://doi.org/10.1038/s41592-025-02772-6 ; MIT 재현 코드 https://github.com/const-ae/linear_perturbation_prediction-Paper |
| CRN은 조건부로 유지; 대비 공분산과 신규 팔의 예측 성능을 별도 검증 | Mak et al., 1999, Operations Research Letters https://doi.org/10.1016/S0167-6377(98)00054-6 ; Glasserman & Yao, 1992, Management Science https://doi.org/10.1287/mnsc.38.6.884 |
| 폴드 SD/√K 및 소수 군집 bootstrap에 대한 무조건 신뢰를 폐기; 고정 모델의 독립 블록 손실 차이와 모집단 범위를 명시 | Bates et al., 2024, JASA https://doi.org/10.1080/01621459.2023.2197686 ; MacKinnon & Webb, 2017, JAE https://doi.org/10.1002/jae.2508 ; 2018, Econometrics Journal https://doi.org/10.1111/ectj.12107 |
| 희귀 원인 균형 학습과 실제 결정 기회별 확률 보정을 분리하고 층별 실패를 숨기지 않음 | van den Goorbergh et al., 2022, JAMIA https://doi.org/10.1093/jamia/ocac093 |
| 새 기준판/조합에서 행 포함률과 그룹 동시 포함률을 모두 측정하고 미보정 시 abstain | Barber et al., 2021, Information and Inference https://doi.org/10.1093/imaiai/iaaa017 ; Ovadia et al., 2019, NeurIPS https://arxiv.org/abs/1906.02530 |
| 부호 정확도와 실제 최선 정책 선택·경제적 개선을 분리하며 선택 이후 독립 시뮬레이션으로 최종 판정 | Smith & Winkler, 2006, Management Science https://doi.org/10.1287/mnsc.1050.0451 ; Mak et al., 1999 https://doi.org/10.1016/S0167-6377(98)00054-6 |
| 외부 공개 유사 benchmark의 접근 조건·한계를 기록하고 실제 산업 strict split이 없으면 not found, 직접 생성한 시험으로 명시 | DrugComb 공식 데이터 카드 https://pytdc.arcell.ai/datasets/drugsyn/DrugComb ; Ahlmann-Eltze et al. 보존본 https://doi.org/10.5281/zenodo.14832393 ; 기존 일반 E102 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E102/webgpt.md |
