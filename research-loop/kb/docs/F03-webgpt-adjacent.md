---
id: F03-webgpt-adjacent
question_id: F03
domain: factory-sim
source: webgpt-adjacent
title: 소모품 — 진짜 수명은 숨어 있고 증상만 보일 때 교체 정책
origin: AMS 소모품 사건 — 5건 중 4건은 이미 승인된 정비 주문이 있어 걸 조치가 없음 · 수명 Weibull β≈3 으로 현실화
---
# F03 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 소모품 수명은 숨겨져 있고, 정비 기회는 이미 존재한다: 타 산업에서 배운 2021–2026년 교체·진단 정책

조사 기준일: 2026-11-29. 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F03/webgpt.md (GitHub 플러그인으로 읽음). 이번 보고서는 동일한 고전적 정책과 기존 반도체 실험 사례를 다시 나열하기보다, 철도·항공·기계절삭·발전·의학통계·경영과학에서 최근 발전한 방법과 새 반도체 증거를 연결한다. 기존 보고서의 고전 문헌은 기준선 정의에 필요한 경우만 인용했다. Deep Research는 사용하지 않았다.

**증거 표기:** [이론] 명시된 가정 하 수학적 결과 또는 정의; [실측] 실제 부품/공정/센서에 대한 측정 연구; [모형] 실제 데이터를 일부 이용하더라도 정책 성과는 모형·수치 실험에서 나온 것; [공개자료] 데이터 문서와 저장소; [제안] TAKT용 설계/검증안; [not found] 이번 조사에서 요구한 형태의 증거를 찾지 못함. 논문 초록만 접근 가능한 경우 명시한다. 공개 데이터셋의 실제 파일을 다운로드·재분석하지 않았으며, 최신 검색에 나타난 미래 권호의 연구는 이번 근거에서 제외했다.

## 1. 결론과 기존 보고서에서 달라지는 것

1. **소모품 개체의 고유 열화율과 운전조건의 영향을 분리해 추정한다.** 2022년 모집단 이질성을 고려한 연령 교체 연구, 2025년 개체마다 다른 열화율과 부분 관측을 동시에 고려한 연구가 특히 직접적이다. 단일 Weibull 모수와 카운터만으로 모든 제품·개체를 묶지 말고, 동일 나이에서 다른 posterior를 허용한다. [모형] Dursun, Akçay & van Houtum, *European Journal of Operational Research*, 2022, https://doi.org/10.1016/j.ejor.2021.11.038 ; Kasuya & Jin, *Reliability Engineering & System Safety* 262, 111137 (2025), https://doi.org/10.1016/j.ress.2025.111137 .
2. **센서가 잘 보이는 운전 상태와 잘 안 보이는 상태를 구분한다.** 네덜란드 철도 HVAC 연구에서는 계절에 따라 온도 관측의 정보량이 달라진다. TAKT의 off/idle/full/ramp-up 구분을 단순 분류가 아니라 관측 우도 선택에 사용한다. [이론·모형] Eggertsson, Basten & van Houtum, *IISE Transactions* 56(11), 1146–1161 (2024, online 2023), https://doi.org/10.1080/24725854.2023.2257245 .
3. **품질 예측, 숨은 소모품 열화 추정, 고장 예측, 조치의 인과 효과를 네 가지로 분리한다.** 절삭공구의 마모 실측 데이터와 항공 엔진의 합성 고장 궤적을 모델 검증에 서로 다른 방식으로 사용한다. [공개자료] Denkena, Klemme & Stiehl, *Data in Brief* 50, 109574 (2023), https://doi.org/10.1016/j.dib.2023.109574 ; Arias Chao, Kulkarni, Goebel & Fink, *Data* 6(1), 5 (2021), https://doi.org/10.3390/data6010005 .
4. **계획 정비에 무임승차한 성과와 새 진단의 실제 기여를 구분한다.** 승인된 작지가 없었다면 효과가 있었을 것이라는 oracle 결과는 실제 성과가 아니다. 의학의 target-trial emulation처럼 시점·기존 정비 전략·비교 정책·결과의 분모를 먼저 고정한다. [제안, 방법 근거] Hernán, Wang & Leaf, *JAMA* 328(24), 2446–2447 (2022), https://doi.org/10.1001/jama.2022.21383 .
5. **최근 실측이 추가되었지만 범용 Weibull 모수는 여전히 확인되지 않는다.** 포커스 링 비침습 두께 추정(2026), CMP 조건별 pad cut rate(2026), pogo-pin 10만 회 접촉 시험(2026)은 새로운 관측모형을 설계하는 근거다. 이 숫자가 고장수명 분포나 모든 장비의 안전 교체 한도를 뜻하지 않는다. [실측/방법] https://doi.org/10.1116/6.0005528 ; https://doi.org/10.7736/JKSPE.026.00020 ; https://doi.org/10.5781/JWJ.2026.44.2.5 .

프로젝트 수치(사용자 제공 및 2026-11-28 factory brief, 외부 산업 통계 아님): 62개 고정 시점/81개 채점 가능 사건, 검출 59/65, 장비 정답 14/71(복수 42/71), 원인 8/71, 레버 7/71, 해결 0/81. 별도 targeted test에서 소모품 5개 중 후보 있음 1개, 물리 해결 0개; 4개는 승인 정비가 이미 있었다. 장비 상위 의심 정답 16/92, 직접 정비 5/5 성공, what-if 약 79초/총 120초. 분모가 다르므로 이 수치들을 동일 모수의 연속 조건부 확률로 곱하면 안 된다. 내부 수치는 사용자 설명과 project brief에서 가져왔으며 외부 URL은 해당 없음.

핵심 설계 결론은 'RUL 숫자를 더 정확히 만드는 것'보다 '개체별 증거를 축적하고, 가능한 행동을 생성하고, 기존 정비 대비 실제 비용/위험 감소를 최대화하는 것'이다. 이하 정책과 실험 설계는 이 관점의 제안이다.

## 2. 운영연구: 나이, 열화, 정비 시점을 결합하되 이질성을 학습한다

### 2.1 최적화된 고정 사용한도가 공정한 비교 기준이다

[이론] 고전 기준선 Barlow & Hunter (1960), *Operations Research* 8(1), 90–100, https://doi.org/10.1287/opre.8.1.90 . 사용량 수명 $T$의 생존함수 $S(u)$, 예방교체비 $C_P$, 고장교체비 $C_F$이면 매번 신품 상태로 복귀하고 동일 분포의 독립 갱신이라는 가정에서

$$g(\tau)=\frac{C_P S(\tau)+C_F[1-S(\tau)]}{\int_0^\tau S(u)\,du}.$$

$\tau,u,T$는 해당 부품의 사용량 단위(시간, bond, touchdown, 길이 등), $g$는 비용/사용량. $\tau^*=\arg\min_\tau g(\tau)$가 age-only 기준선이다. 지속적 품질 비용, 계획 정비 공유비, 불완전 정비가 존재하면 이 식 그대로가 최적이라고 할 수 없다. 위 식에 비용항을 일관되게 확장하거나 유한 기간 최적화한다.

[제안, 수학적 귀결] TAKT의 Weibull 가정 $\beta=3$, scale $\eta$에서 살아 있는 개체의 다음 $\Delta u$ 내 고장 확률은

$$S(u)=e^{-(u/\eta)^3},\qquad p(u,\Delta u)=1-\frac{S(u+\Delta u)}{S(u)}=1-e^{-[(u+\Delta u)^3-u^3]/\eta^3}.$$

단, 이 식은 '현재까지 해당 고장이 발생하지 않았다'는 생존 관측을 전제한다. 이미 품질고장이 발생했는지조차 모호하면 잠재상태의 posterior에 대해 적분해야 한다. $\eta$는 평균이 아니라 63.2% 누적 고장분위수이다. 평균 $E[T]=\eta\Gamma(1+1/\beta)$, 변동계수 $\sqrt{\Gamma(1+2/\beta)/\Gamma(1+1/\beta)^2-1}$. 이는 Weibull 가정에서 유도한 값이지 반도체 측정값이 아니다. 분포 정의 근거: NIST Engineering Statistics Handbook, https://www.itl.nist.gov/div898/handbook/eda/section3/eda3668.htm .

### 2.2 고정한도 자체도 개체 모집단을 학습할 수 있다 — 2022

Dursun, Akçay, van Houtum, “Age-based maintenance under population heterogeneity: Optimal exploration and exploitation,” *European Journal of Operational Research* (2022), https://doi.org/10.1016/j.ejor.2021.11.038 ; 출판사 초록과 모형 설명 https://www.sciencedirect.com/science/article/pii/S0377221721009899 .

[이론·모형] 한정된 시스템 수명 동안 부품이 속한 모집단의 유형이 알려지지 않은 상황에서 예방교체 시점과 Bayesian learning의 trade-off를 함께 다룬다. 저자 모형에서 belief와 시스템의 남은 수명이 의사결정 상태다. 위험한 부품을 오래 가동하면 정보를 더 얻을 수 있지만 고장비용을 부담한다.

[제안] 공급사·재료·품번·제조 lot 단위 약한 모집단과 강한 모집단을 구분한다. 두 유형 $j\in\{w,s\}$의 prior $\pi_j$ 및 생존함수 $S_j$가 있으면 증상 없이 사용량 $u$까지 고장 없이 생존했다는 사실 자체로

$$P(j\mid T>u)=\frac{\pi_j S_j(u)}{\sum_k\pi_k S_k(u)}.$$

반대로 동일 사용량에서도 예상보다 이른 edge drift가 나타난 개체라면 증상 우도로 weak-type 확률을 올린다. 새 개체로 교체할 때 동일 부품의 posterior를 그대로 복사하지 말고 공급 lot 수준의 학습만 전달한다. 개체 효과와 lot 효과를 구분해야 여러 장비에 같은 공급 lot가 투입되었을 때의 위험을 집계할 수 있다.

전이 한계: 원 논문의 모집단 유형과 교체 주기 가정이 TAKT와 동일하지 않다. 재료별 분포나 공급 lot별 차이의 실측값, 탐색 교체에 허용할 실제 품질 위험은 not found. 실제 공장에서는 검증을 위해 고장까지 위험하게 운전하라고 권하지 않는다.

### 2.3 2025: 부분관측 + 부품마다 다른 열화율

Kasuya & Jin (2025), “Condition-based maintenance policy for deteriorating systems based on Wiener process with heterogeneous spare unit population and partial observation,” *Reliability Engineering & System Safety* 262, 111137, https://doi.org/10.1016/j.ress.2025.111137 .

[모형, 출판사 초록] 일정 간격의 불완전한 관측과 개체별 확률적 열화율을 함께 고려하는 단일 유닛 교체/계속운전 모형이다. TAKT 문제와 가까운 점은 '측정 오차'와 '새 소모품끼리의 차이'를 서로 다른 불확실성으로 다루는 것이다.

[제안] 최소 구현으로

$$X_{i,k+1}=X_{i,k}+v_i\,w(r_k)\Delta u_k+\sigma_X\sqrt{\Delta u_k}\epsilon_k,\qquad y_k=h(X_{i,k},r_k)+\epsilon^y_k.$$

$X$는 마모량(예: µm) 또는 무차원 열화지수, $v_i$는 개체 열화율(마모량/사용량), $w(r_k)$는 recipe·부하별 무차원 노출계수, $\Delta u_k$는 사용량 증가, $\epsilon_k$는 표준정규 잡음, $\sigma_X$는 마모량/사용량의 제곱근, $y$는 관측 벡터, $\epsilon^y$는 계측오차. 실제 마모가 단조인 경우에는 음의 증가가 발생할 수 있는 Wiener 대신 비음수 gamma increment나 결정론적 누적 손상 + 센서 잡음을 비교한다. cleaning으로 회복되는 오염과 영구 마모는 별개의 상태로 둔다.

중요: 이미 Weibull 수명을 샘플링한 시뮬레이터에서 별도의 독립 고장시간을 또 생성하면 hazard가 중복될 수 있다. 기존 잠재 수명 $L_i$를 보존하는 구현은 $X_i=u_{\rm eff}/L_i$로 두고 그 상태에서 품질·센서 신호를 생성한다. 또는 상태의 first-passage time이 목표 수명분포와 맞도록 모형을 새로 보정한다. 두 방법을 동시에 고장 트리거로 사용하지 않는다.

### 2.4 Delay time은 '품질에 보이는 결함'과 '교체해야 하는 종점'을 구별하는 도구

[이론] 고전 Christer & Waller (1984), *Journal of the Operational Research Society*, https://doi.org/10.1057/jors.1984.80 . 최근 Ulansky & Raza (2025), *Reliability Engineering & System Safety* 254, 110544, https://doi.org/10.1016/j.ress.2024.110544 는 검사 오판 확률이 일정한 경우와 변하는 경우를 구분하는 문헌 조사다.

[제안] 정상 G → 감지가능 열화 D → 품질규격 이탈 Q 또는 설비 고장 F의 상태를 둔다. 잠복기간 $H=T_F-T_D$는 반드시 사용량 또는 시간의 단위를 선언한다. 간격 $\Delta$의 완전 정기 검사에서 defect 발생 위상이 균일하고 $H$와 독립이라는 단순 근사이면 발견 전 고장확률은 $\Delta^{-1}\int_0^\Delta F_H(s)ds$. 하지만 false negative가 있고 센서 상태별로 탐지력이 다르면 단일 검사 주기 최적화가 부족하다. $P(o\mid D,r)$ 및 $P(o\mid G,r)$를 상태별 추정해야 한다.

2026년의 adaptive inspection 연구(출판사 초록) “An adaptive maintenance policy for degrading units with an imperfect and a perfect inspection,” *European Journal of Operational Research*, https://doi.org/10.1016/j.ejor.2025.10.014 는 비용이 낮은 불완전 검사로 먼저 평가하고 필요한 경우 정확한 검사를 하며 개체별 교체시점을 정하는 정책을 다룬다. 저자·권호 세부 정보는 이번 접근에서 not found이므로 주된 정량 근거로 삼지 않는다. 이 논문은 수명 중 검사 기회가 제한되는 모형이라 매 lot 관측하는 TAKT에 그대로 적용할 수는 없다.

## 3. 철도·항공·발전 분야: 상태별 관측과 믿음 상태를 추정하는 방법

### 3.1 철도 HVAC의 계절 의존 관측 — AMS 운전 상태에 직접 대응

Eggertsson, Basten, van Houtum (2024), “Maintenance optimization for capital goods when information is incomplete and environment-dependent,” *IISE Transactions* 56(11), 1146–1161, https://doi.org/10.1080/24725854.2023.2257245 ; 기관 서지/초록 https://research.tue.nl/en/publications/maintenance-optimization-for-capital-goods-when-information-is-in/ .

[이론·모형] 냉방장치의 고장이 여름 실내온도로는 잘 드러나지만 겨울에는 잘 드러나지 않는 사례. 환경이 완전히 관측되는 POMDP에서 조건하 최대 네 영역의 단조 정책 구조를 얻고, 네덜란드 철도에 동기를 둔 수치 실험의 많은 경우 환경을 포함하면 10% 초과 비용 절감이 나타난다. 실운영에서 10%가 실현되었다는 보고가 아니다.

[제안] AMS가 이미 분리한 operating state $r$와 recipe를 사용해

$$b_{k+1}(x')=\frac{O_r(y_{k+1}\mid x',a_k)\sum_x P_r(x'\mid x,a_k)b_k(x)}{\sum_z O_r(y_{k+1}\mid z,a_k)\sum_x P_r(z\mid x,a_k)b_k(x)}.$$

$b$는 상태 확률, $O_r$은 관측 우도, $P_r$은 전이확률, $a$는 행동. 센서가 꺼진 idle에서 정상값이 나왔다고 열화 posterior를 건강 방향으로 갱신하지 않는다. 예컨대 식각 중에만 edge 지표가 관측되고 idle에서는 likelihood를 1(비정보적)로 처리하는 것이 적절할 수 있다. idle 중 calendar ageing이 있다면 전이는 유지한다.

PCA는 변동을 잘 설명하는 축을 찾는 단계이지 $O_r$의 진단 민감도를 보장하지 않는다. AMS의 PCA/순위 점수를 원인 확률로 읽기 전에 실측 교정한다. 교체 부품별로 residue·drift·spatial signature·recipe를 포함한 likelihood를 학습하고, 상태별 관측 신뢰도를 명시한다. 원 논문의 정책 구조를 모든 다중 소모품에 그대로 일반화하는 것은 불가.

### 3.2 철도 궤도: 데이터로 POMDP를 만들고 모수 불확실성을 반영

Arcieri, Hoelzl, Schwery, Straub, Papakonstantinou & Chatzi (2023), “Bridging POMDPs and Bayesian decision making for robust maintenance planning under model uncertainty: An application to railway systems,” *Reliability Engineering & System Safety* 239, 109496, https://doi.org/10.1016/j.ress.2023.109496 ; 같은 팀 (2024), “POMDP inference and robust solution via deep reinforcement learning: an application to railway optimal maintenance,” *Machine Learning* 113, 7967–7995, https://doi.org/10.1007/s10994-024-06559-2 ; 공개 원문 https://link.springer.com/article/10.1007/s10994-024-06559-2 .

[실측 입력·모형 평가] 철도 상태 지표의 실제 모니터링 자료를 바탕으로 행동 조건부 HMM을 MCMC로 추정하고, 모수 사후분포를 이용해 정책을 구한다. 후속 연구는 belief-input RL과 직접 관측 기반 신경망을 비교하며 모수 분포에 대한 domain randomization을 사용한다. 기준 현행 정책과의 비교에서 모형상 생애비용 감소를 보고했다. 2023 논문 데이터는 공유 권한이 없다고 밝힌다(https://www.sciencedirect.com/science/article/pii/S0951832023004106). 독립 현장 대조시험으로 같은 절감효과가 확인되었는지는 not found.

[제안] 단일 $\hat\theta$로 전이·관측을 고정하는 대신 오프라인에서 가능한 $\theta^{(m)}\sim p(\theta\mid D)$를 추출한다. 현재 정보로부터 각 모형의 결과를 계산한 뒤

$$Q_{\rm avg}(a)=\frac1M\sum_{m=1}^M Q_{\theta^{(m)}}(b^{(m)},a),\qquad
a^*=\arg\min_{a\in A_{\rm feasible}} Q_{\rm avg}(a).$$

모수 샘플에 대응하는 belief를 따로 유지하거나 결합 belief를 쓰는 것은 구현 선택이다. 평균과 별도로 tail risk/품질 안전제약을 점검한다. posterior sample 수나 RL 네트워크 크기는 실험으로 정하며 not found. 지금은 소모품당 소수 상태의 HMM/particle filter + 표 형태의 가치함수를 먼저 시험하고, 전체 공장 end-to-end RL은 데이터·검증이 충분해질 때 비교할 후보로 둔다.

### 3.3 항공 N-CMAPSS: 사용조건은 실측, 고장 궤적은 합성이라는 엄격한 구별

Arias Chao, Kulkarni, Goebel & Fink (2021), “Aircraft Engine Run-to-Failure Dataset under Real Flight Conditions for Prognostics and Diagnostics,” *Data* 6(1), 5, https://doi.org/10.3390/data6010005 ; 원문 https://www.mdpi.com/2306-5729/6/1/5 ; NASA https://ntrs.nasa.gov/citations/20210020068 .

[공개자료] 128개 엔진 유닛, 8개 데이터 세트, 7개 고장모드, RUL 단위 flight cycles. 실제 비행 조건을 입력으로 쓰지만 degradation trajectories는 C-MAPSS에서 합성되었고 accelerated aging 등 제한이 있다. 항공 실제 교체수명 분포가 아니다.

[제안] TAKT도 실제 공정 recipe와 물리적으로 타당한 센서 범위를 먼저 수집하고, 개체별 잠재 수명 및 fault label은 합성임을 태그한다. 이 자료는 다중 운전조건 하 추정 알고리즘을 시험하기 위한 외부 벤치마크이지 etch ring의 Weibull 보정용 자료가 아니다. 실측 궤적과 합성 궤적을 섞어 '실측 정확도'를 보고하지 않는다.

### 3.4 가스터빈·풍력: 검사 임계와 부분 수리, 여러 부품의 공유 정비 기회

Kim, D.-N. Kim & D. Lee (2025; 저자 Hongseok Kim, Do-Nyun Kim, Dooyoul Lee), “Maintenance decision-making model for gas turbine engine component considering the inspection threshold and partial repair,” *Engineering Applications of Artificial Intelligence*, 111269, https://doi.org/10.1016/j.engappai.2025.111269 . [모형] DBN으로 시간 의존 손상 및 관측을 구성하고 POMDP 정비 결정을 다루며, 검사 검출한계와 부분 수리의 반영이 핵심이다(출판사 초록/본문 일부). 부품 교체와 세척·연마·드레싱의 회복 정도를 분리하는 근거로 적합하다. 피로균열 법칙이나 항공 검사 임계값의 수치 전이는 불가.

Zhang, X. Zhang, He, Zhao & Z. He (2024; Wenyu Zhang, Xiaohong Zhang, Shuguang He, Xing Zhao, Zhen He), “Optimal condition-based maintenance policy for multi-component repairable systems with economic dependence in a finite-horizon,” *Reliability Engineering & System Safety* 241, 109612, https://doi.org/10.1016/j.ress.2023.109612 . [모형] 불완전 정비와 기회 정비의 경제 의존성을 유한 기간에 고려한다(출판사 초록). TAKT의 판 종료 및 이미 예약된 정비에 특히 관련되지만 그 논문의 수명·비용 숫자를 반도체에 대입하지 않는다.

[제안] 상태 $X=(X_{\rm wear},X_{\rm contamination})$에서 cleaning/dressing은 후자 또는 일부 유효상태만 회복시키고, 신품 교체는 새 개체를 설치한다. cleaning 뒤 관측 신호가 정상화되어도 재료 두께 마모가 복구된다고 처리하지 않는다. 부품에 따라 dressing이 재료 자체를 소비할 수도 있으므로 공정 어댑터에 작용을 명시한다.

## 4. 통계·경제학·머신러닝: 예측을 올바른 표적으로 학습시키기

### 4.1 교체 기록은 실제 자연수명의 관측이 아닐 수 있다

[제안, 통계적 기본식] $T_i$는 정해진 고장 기준에 최초 도달하는 자연수명, $C_i$는 예방교체/관측종료 사용량, $u_i=\min(T_i,C_i)$, $\delta_i=I(T_i\le C_i)$이다. 독립 또는 조건부 독립 검열 및 정확한 고장 분류 가정에서

$$\ell(\theta)=\sum_i[\delta_i\log f_\theta(u_i\mid z_i)+(1-\delta_i)\log S_\theta(u_i\mid z_i)].$$

$f$는 사용량당 밀도, $S$는 무차원 생존확률, $z$는 recipe·재료·장비·lot 등. 실제 수명을 아직 관측하지 않은 부품은 $\delta=0$으로 처리한다. 두 검사 사이에서 최초 품질고장이 발생한 것으로만 알려졌다면 interval-censoring 항 $\log[S(l)-S(r)]$을 사용한다. 기존 정책이 센서 증상에 따라 교체한다면 관측된 공변량을 조건화하거나 joint model/IPCW 및 민감도 분석을 검토한다. 미관측 열화 때문에 교체한 경우 자연수명은 단순 KM/Weibull 적합으로 식별된다고 할 수 없다.

직접 연결되는 한국 반도체 사례: 강동우·김선웅·김은효·노상균·이강욱·류홍서·정윤식 (2025), 「제한된 데이터 환경에서의 반도체 설비 유지보수 전략:생존 분석 기반 정비 데이터 분석」, *경영과학* 42(2), 33–45, https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003223334 . [모형, KCI 초록] 과거 교체 간격에 모수 분포를 적합하고 KS 검정과 이봉형에 Gaussian mixture 근사를 사용하여 생존확률 임계 교체 기준 3종을 제안한다. 시나리오 분석에서 기존 대비 최대 40% 정비 비용 감소를 보고한다. 이는 실공장 시행 전후의 인과 비용효과가 아니다. 공개 초록에서 개별 부품명, 검열 처리, 수명 모수, 표본수와 raw data는 not found. 관측 교체 간격이 정책에 종속되는 문제에 유의하며, 데이터 부족 때 age-based baseline 개선 후보로 사용한다.

### 4.2 의학 생존분석: RUL 하한을 보정하고 검열 가정을 공개한다

Candès, Lei & Ren (2023), “Conformalized survival analysis,” *Journal of the Royal Statistical Society Series B* 85(1), 24–45, https://doi.org/10.1093/jrsssb/qkac004 ; 원문 https://academic.oup.com/jrsssb/article/85/1/24/7008653 .

[이론·실측 예시] 독립 동일 분포와 외생적 Type-I right censoring 등의 명시된 조건에서 finite-sample coverage를 가지는 공변량 의존 생존시간의 lower prediction bound를 제시한다. 조건부 독립 검열의 더 일반적 상황에서는 검열모형 또는 생존모형이 잘 추정되면 근사적 주변 coverage를 확보하는 이중 강건 성질을 연구한다. 실제 UK Biobank COVID-19 자료와 합성자료로 예시한다.

[제안] 교체 전 RUL의 $\hat L_\alpha(z)$에 대해

$$P(R\ge \hat L_\alpha(Z))\ge1-\alpha$$

를 목표로 한다. 현재 장비가 다음 PM까지 $d$ 사용량을 소비한다면 $\hat L_\alpha<d$일 때 검토 대상으로 표시한다. 단 이 하한은 각 개체의 조건부 위험확률에 대한 보장과 다르며, 보정 데이터와 다른 recipe 또는 부품에서 자동 유효하지 않다. 반복 wafer 관측을 i.i.d. 부품으로 취급하면 안 된다. 독립 소모품 ID 또는 장비/lot 단위 분할 및 해당 단위의 보정이 필요하다. 일반 conformal 기법을 붙였다고 기존 예방정비 때문에 발생한 정보성 검열이 해결되는 것은 아니다.

### 4.3 경제학: 무엇을 더 관측해야 하는가 — Value of sample information

[이론·제안] $b$에서 행동별 기대비용 $Q(b,a)$, 검사결과 $Y$, 검사 후 belief $b_Y$라고 하면 검사를 통해 얻는 기대 정보가치(동일 행동집합, 동일 의사결정시점의 이상화)는

$$EVSI(b)=\min_a Q(b,a)-E_Y[\min_a Q(b_Y,a)].$$

검사 자체의 비용 $C_I$ 및 검사로 인한 시간 손실·품질노출의 기대 비용 $C_{\rm delay}$를 포함해 $EVSI>C_I+C_{\rm delay}$이면 검사한다는 단순화된 규칙을 시험한다. 원래 의사결정자와 달리 이후의 실제 행동을 바꿀 수 없다면 정보의 경제적 가치는 0일 수 있다. 위 식은 정보 없는 최적 행동 비용과 정보 후 조건부 최적 행동 비용의 차이를 취한 정의이다. 유지보수 적용의 근거: Eggertsson 등 (2024), https://doi.org/10.1080/24725854.2023.2257245 ; Arcieri 등 (2023), https://doi.org/10.1016/j.ress.2023.109496 .

[제안] 승인된 PM에서 같은 부품을 교체할 것이 확정이고, 그 전 생산·검사·격리·시점을 바꿀 수도 없는 경우 추가 센서 검사는 단기 action EVSI가 없을 수 있다. 그러나 장기 모델 개선용 데이터 수집의 가치는 별개로 기록한다. 반대로 wafer 추가 손실을 막기 위해 hold하거나 미리 부품을 확보할 수 있다면 새 진단의 가치는 여전히 존재한다.

### 4.4 Decision-focused learning: RMSE를 낮추는 모델과 비용을 낮추는 모델은 구별

Elmachtoub & Grigas (2022, online 2021), “Smart ‘Predict, then Optimize’,” *Management Science* 68(1), 9–26, https://doi.org/10.1287/mnsc.2020.3922 . [이론] 예측한 목적함수 계수로 최적화하는 문제에서 예측오차 대신 결과 결정에 대한 손실을 정의한다. 원 논문은 선형 목적함수의 최적화 구조에 관한 방법이며 TAKT의 비선형 DES에 대한 보편적인 정리로 옮기지 않는다.

[제안] 실제 비용 벡터 $\mathbf c$에 대해 $\mathbf w^*(\hat{\mathbf c})$는 예측비용으로 최적화한 실행가능 결정, $\mathbf w^*(\mathbf c)$는 실제 비용 oracle의 결정이면

$$L_{\rm decision}(\hat{\mathbf c},\mathbf c)=\mathbf c^\top\mathbf w^*(\hat{\mathbf c})-\mathbf c^\top\mathbf w^*(\mathbf c).$$

DES의 직접 대응은 동일 외생 난수 $\omega$ 하 $J_\omega(a_{\rm chosen})-\min_{a\in A}J_\omega(a)$로 사후 regret을 계산하는 것이다. oracle은 평가 전용이며 운영 모델에 실제 잠재 수명을 누설하지 않는다. RUL MAE와 Brier score, 품질 피해, 대기·교체 비용, regret을 각각 보고한다. ML 예측으로 비용최적 block replacement를 연결한 최근 사례는 Choo & Shin (2025), *International Journal of Prognostics and Health Management* 16(1), https://doi.org/10.36001/ijphm.2025.v16i1.4242 . [모형, 초록] Weibull 및 minimal-repair block replacement와 RUL 예측을 결합한다. 우리의 개별 교체나 PM 기회 공유의 경제모형과 동일하지 않다.

## 5. 진짜 데이터: 절삭공구·반도체 공개 벤치마크를 무엇에 쓸 수 있는가

| 자료·저자/연도/venue | 원자료 및 단위 | TAKT 전이 | 사용하면 안 되는 것 |
|---|---|---|---|
| Denkena, Klemme, Stiehl (2023), *Data in Brief* 50:109574, https://doi.org/10.1016/j.dib.2023.109574 | 실제 동일 모델 carbide end mill 9개, 서로 다른 batch, 3개 공작기계, flank wear $VB\approx150$ µm까지, 절삭력 25 kHz, 기계 제어 신호 500 Hz, 파일 6,418개. 데이터 https://doi.org/10.17632/zpxs87bjt8.2 | 날 마모+부하신호의 관측모형, leave-one-tool/machine-out, 남은 절삭접촉시간 | wafer dicing blade의 수명 모수; 6,418개 파일을 6,418개 독립 부품으로 간주 |
| Arias Chao 등 (2021), *Data*, https://doi.org/10.3390/data6010005 ; https://ntrs.nasa.gov/citations/20210020068 | 실제 비행 조건에 기반한 합성 엔진 128개, 7 fault modes; cycles | 상황 의존 degradation, 여러 운전 모드에서의 blind RUL 추정 | 실제 엔진 또는 반도체 자연수명 분포라고 주장 |
| PHM Society/Seagate (2018) ion mill challenge, https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/ ; NASA https://c3.ndc.nasa.gov/dashlink/resources/1009/ | 실제 장비 time series, 익명화되어 물리 단위 미공개. ETCHSOURCEUSAGE는 grid assembly, ETCHAUXSOURCETIMER와 ETCHAUX2SOURCETIMER는 chamber shield 사용 카운터 | 카운터와 증상 동시 사용, 장비별 분리, label 시점과 실제 발생 시점의 차이 | target label 세 종류는 flowcool 압력/누설 고장; grid/shield 수명 정답이 아님 |
| Han, Miller, Moyne, Vogl, Penkova, Jia (2025), *IEEE Transactions on Semiconductor Manufacturing* 38(2), https://doi.org/10.1109/TSM.2025.3531920 ; https://www.nist.gov/publications/comparative-study-semiconductor-virtual-metrology-methods-and-novel-algorithmic | 공개 CMP 자료로 online GP 및 불확실성 기반 동적 sampling 검증 | VM 잔차와 불확실성, 적은 metrology로 모델 갱신 | pad/conditioner 실측 RUL, 공정 전체의 비용절감 증명 |

[공개자료] PHM18에서 label인 failure time은 작업자가 장비를 정비하기 위해 중단시킨 시각이며 실제 결함 시작은 그보다 이를 수 있지만 제공되지 않는다. 주최 측은 현재·과거 신호만으로 예측하라고 명시한다. https://c3.ndc.nasa.gov/dashlink/resources/1009/ ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/ . 이는 TAKT의 '최초 증상/고장/작지 승인/정비 실행'을 하나의 시각으로 처리하면 안 된다는 직접적인 데이터 설계 근거다. 공개 데이터 경로는 확인했지만 ZIP의 실제 다운로드, 행수, 현재 접근 권한은 검증하지 않았다.

## 6. 반도체 소모품: 2021–2026년에 추가로 얻은 실측과 전이할 수 없는 것

기존 보고서는 500 h ring 권고, CMP 16–20 h endurance, capillary 수십만–백만 bond 등의 사례를 이미 조사했다. 아래 표는 새로운 근거에 우선한다. 수명 모집단의 평균·분산·분포형·고장 검열을 포함한 raw data와 단일 실험의 관측량을 구분한다. 각 '사용량 단위'는 TAKT가 기록할 후보 단위이지 모든 업체의 표준이 아니다.

| 대상 | 새로운 근거·조건·단위 | 사용할 신호/실패 기준 후보 | 모집단 수명분포·변동성 |
|---|---|---|---|
| Etch focus/edge ring | Seo, Jung, Choi, Ahn, Kim, Chung (2026), *J. Vac. Sci. Technol. A* 44, 043006, https://doi.org/10.1116/6.0005528 . 두 주파수 전기 측정으로 plasma 영향과 dielectric thickness를 분리, 프린징을 고려한 등가회로 기반 방법. 출판사 초록 확인 | 누적 RF/plasma-on h 및 recipe dose, ring 두께 µm/mm, edge CD/profile·etch-rate residual | 실제 복수 링의 수명 $n,\beta,\eta$, 오차 정량 범위와 fab별 교체 임계: not found |
| CMP pad | 박병훈·황해성·이현섭 (2024), *한국트라이볼로지학회지* 40(2), 67–70, https://doi.org/10.9725/kts.2024.40.2.67 . 8개 radial swing zone, 6개 swing 조건으로 실측 pad wear profile을 학습. 초록의 0.01%는 학습결과와 실험값 평균오차율로 보고한 숫자 | pad groove/profile(µm), MRR(nm/min), WIWNU(%), conditioning h 또는 wafers/pad | 독립 개체 수명 Weibull 및 원시 RUL cohort: not found. 0.01%를 현장 RUL 오차로 해석 불가 |
| CMP conditioner | 신지호·정종민·신영일·정해도 (2026), *한국정밀공학회지* 43(7), 671–677, https://doi.org/10.7736/JKSPE.026.00020 ; https://jkspe.or.kr/journal/view.php?number=7280 . 4 kgf conditioning load에서 disk A/B/C 평균 PCR 각각 63.9/56.5/18.0 µm/h | pad cut rate와 실제 conditioner disk 마모를 구분; 조건별 하중과 active cutting edges, conditioning h | conditioner 자체 수명분포: not found. PCR 차이는 pad 제거율의 조건 차이이지 conditioner TTF가 아님 |
| Dicing blade | “Optimization and Predictive Modeling of SiC Wafer Dicing Using a Thin Diamond Grinding Wheel via RSM and NSGA-II,” *Micromachines* 17(6), 686 (2026), https://www.mdpi.com/2072-666X/17/6/686 . 공개 검색 본문은 일정 절단 후 장비가 높이를 측정해 blade wear를 계산한다고 설명. 저자 세부와 원문 수치 접근 제한(not found). 별도 선행 조사 수록 2026 SiC 실험 https://doi.org/10.3390/mi17020187 는 progressive wear를 독립변수로 하지 않음 | blade radius loss (µm), 절단 길이 m, depth/속도 보정한 spindle current 및 chipping µm | wafer 재질·blade별 복수 TTF와 Weibull: not found. 일반 milling 공구 9개 데이터는 검증 대용이지 수명 보정 불가 |
| Wire bonding capillary | 2025년 등록 특허 US12334467, “Copper bonding wire,” https://patents.justia.com/patent/12334467 . 25 µm hole, wire length 1.5 mm, 150°C, scrub 2회, 50,000 loop 가속 시험에서 3 µm 이상 오염/부착 등을 검사. 특허의 시험 기술이지 독립 검증이나 정상 사용수명 아님 | bonds, 오염/형상(µm), bond shear/pull(N), 1·2차 bond 불량 구분. 오염 청소와 영구 마모를 분리 | 2021–26 독립 capillary fleet 분포와 형상별 수명 모수: not found |
| Probe card | 반복 접촉·접촉저항 메커니즘의 기존 근거는 일반 조사 참조. 최근 별도 population cohort를 찾지 못함. probe tip의 물리와 socket pogo pin을 같은 부품으로 취급하지 않는다 | wafer touchdowns, pin/site별 contact resistance(Ω), overdrive(µm), 청소 횟수 | 새 probe card 실측 모집단 수명분포 not found |
| Test socket/pogo pin | 김미송·홍원식·김용준·인치훈·문정탁 (2026), *대한용접접합학회지* 44(2), 187–195, https://doi.org/10.5781/JWJ.2026.44.2.5 ; https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleId=ART003328914 (KCI 직접 레코드 https://kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003328914). 5 tip 형상, 200 µm overdrive, 3 Hz, 100,000 cycles. crown형(특히 70°) 저항 증가, round 안정, 접촉력 거의 불변 | insertions/touchdowns, contact resistance(Ω), force(N), tip microscopy | 100k는 시험 종료점이지 평균수명 아님. socket별 자연 TTF, β/η not found |
| Resist filter | Entegris 기술 FAQ https://www.entegris.com/en/home/resources/technical-information/faq/contamination-control-in-ultrapure-chemicals-and-water.html : photoresist에 membrane filter 사용 및 photochemical의 particles/metals/gels 제거 설명. 제조사 자료, 날짜 및 독립 수명시험 not found | 처리량 L, $\Delta p$ Pa, flow L/min, downstream particle/gel 및 defectivity. 점도/온도/유량 보정, 필터의 오염 제거와 막힘을 별도 상태로 | photoresist filter의 복수 개체 life distribution 및 교체 Δp 한도 not found |

추가로 Tseng, Lee, Chen & Tsai (2024), *Surface and Coatings Technology*, 130585, https://doi.org/10.1016/j.surfcoat.2024.130585 의 pogo-pin 표면처리 연구는 특정 70 nm Ti coating 시편에서 200K test의 마모가 무처리 대비 약 9% 감소했다고 보고한다(출판사 초록). 이 역시 수명 200,000회의 보장이 아니다. 형상·코팅을 별도 cohort로 구분할 근거다.

Capillary의 bond 품질 표적은 ASTM/JEDEC 등에서 규정한 제품별 검사에 맞춰야 한다. 예로 Automotive Electronics Council AEC-Q100-001 wire bond shear test를 이용한 2023 자동차 센서 연구 “Failure Analysis for Gold Wire Bonding of Sensor Packaging Based on Experimental and Numerical Methods,” 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10535198/ 는 70개 pull sample 및 4개 shear sensor 시험을 기술한다. 저자/권호는 이번 추출에서 not found. 원 연구는 제품 접합부의 강도 시험이지 capillary wear 연구가 아니므로 수명과 직접 연결해서는 안 된다. 기존 2014 IEMT capillary cleaning 사례(기존 보고서가 인용) https://ewh.ieee.org/r10/malaysia/cpmt/IEMT2014/Technical%20Paper/oral%20paper/IEMT2014-P044.pdf 는 오염 회복과 교체가 다른 행동이라는 점에 한해 보조근거로 유지한다.

**종합:** 이번 검색에서 요청한 반도체 6종과 resist filter 모두의 개체별 자연고장수명 원자료(설치 시점, 실제 고장 또는 검열 이유, 노출, 표본수, 신뢰구간까지)를 찾지 못했다(not found). 개별 기술자료가 존재한다는 사실과 범용 수명분포를 확립했다는 사실은 다르다. Weibull shape 약 3은 프로젝트 가정이며 공개 산업 계측으로 검증되지 않았다.

## 7. 공정 제어·가상계측: 상태 관측을 능동적으로 선택한다

### 7.1 최근 NIST의 동적 샘플링을 AMS information interval과 연결

Han, Miller, Moyne, Vogl, Penkova & Jia (2025), “A Comparative Study of Semiconductor Virtual Metrology Methods and Novel Algorithmic Framework for Dynamic Sampling,” *IEEE Transactions on Semiconductor Manufacturing* 38(2), https://doi.org/10.1109/TSM.2025.3531920 ; NIST 공식 논문 소개 https://www.nist.gov/publications/comparative-study-semiconductor-virtual-metrology-methods-and-novel-algorithmic .

[모형·공개 데이터 평가] 온라인 Gaussian process의 예측 불확실성을 이용하여 실제 metrology 시점을 동적으로 선택한다. 공개 CMP 데이터로 drift/shift 대응과 샘플 축소를 시험했다. 자료에서 성능 유지와 계측 감소를 보고하지만 여기서는 논문 수치표를 확인하지 못했으므로 정확한 절감률은 not found. RUL·고장원인 검증은 아니다.

[제안] 센서 시간 간격과 실제 metrology 요청 간격은 별개다. AMS의 information interval은 데이터 중복과 패턴 길이만 보는 것에서, 새 관측이 교체/품질 hold 결정에 미치는 영향도 보도록 확장한다. 일반 GP 예측 평균 $\mu(z)$와 분산 $s^2(z)$를 얻으면 관측 $y$의 표준화 잔차 후보는

$$e=\frac{y-\mu(z)}{\sqrt{s^2(z)+\sigma_{\rm measurement}^2}}.$$

단, $s^2$가 latent predictive variance일 때만 계측 잡음을 별도 합산한다. 예측 분산에 이미 계측오차가 포함된 경우 두 번 더하지 않는다. $y$의 단위는 MRR, CD, 접촉저항 등이며 $e$는 무차원이다. 정상기 분포 및 recipe 조건으로 likelihood를 교정한다. 잔차 자체를 posterior 원인확률로 부르지 않는다.

[제안] 직접 계측이 지연된 경우 예측치, 실제 측정치, 도착 시간, 사용 가능한 시간과 교정 이력을 저장한다. metrology 자체를 선택할 때 EVSI와 품질 안전 한도를 함께 적용한다. off/idle에서 고장 발견 능력이 낮다는 철도 연구 결과를 이 설계에 결합할 수 있다.

### 7.2 증상별 정의와 혼동 원인

| 후보 관측 | 명시할 계산·단위(설계 정의) | 다른 원인과 구분할 추가 관측·검사 | 근거/한계 |
|---|---|---|---|
| Etch ring edge/center | $e_{EC}=r_{\rm edge}/r_{\rm center}-1$ (무차원, 분모 0 제외); profile tilt(°), CD(nm) | ring thickness, 동일 recipe 비교, chamber contamination, RF | Seo 2026 https://doi.org/10.1116/6.0005528 ; 별도 polymer 축적이 plasma impedance를 바꾸는 센싱 연구 https://pmc.ncbi.nlm.nih.gov/articles/PMC11723226/ (ring 단독 분류의 sensitivity not found) |
| CMP pad/conditioner | $MRR=(h_{\rm pre}-h_{\rm post})/\Delta t$ [nm/min]; $PCR=(d_{\rm pre}-d_{\rm post})/\Delta t_c$ [µm/h]; WIWNU는 공장 정의 명시 | pad groove radial profile, disk condition, load/swing, slurry, 온도 | https://doi.org/10.7736/JKSPE.026.00020 ; 기존 Son & Lee (2021) https://doi.org/10.3390/app11083521 |
| Dicing | 최대 chipping(µm, nominal kerf edge부터 파손 끝까지), blade height change(µm), spindle current(A 또는 장비 scale) | dressing 전후, 절단 속도·depth·재질, 동일 부하의 baseline | https://doi.org/10.3390/mi17020187 ; https://www.mdpi.com/2072-666X/17/6/686 . blade 수명 검출률 not found |
| Capillary | shear/pull force(N), 불량률=불량 bonds/검사 bonds, contamination size(µm) | ball geometry, ultrasonic/force setting, wire material, cleaning 전후 | https://patents.justia.com/patent/12334467 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10535198/ . 원인별 오탐률 not found |
| Probe/socket | Kelvin 4-wire에서 $R=V/I$ [Ω], pin/site별 drift 및 intermittent continuity | 온도, overdrive, cleaning 전후, known-good reference DUT | https://doi.org/10.5781/JWJ.2026.44.2.5 . contact force만으로 wear를 충분히 구분 못 할 수 있음 |
| Resist filter | $\Delta p=p_{up}-p_{down}$ [Pa], $R_f=\Delta p/(\mu Q)$ [m⁻³] (선형 유동 근사, $\mu$ [Pa·s], $Q$ [m³/s]); downstream counts/L | 점도·온도·유량·새 필터 baseline, wafer defectivity, batch change | https://www.entegris.com/en/home/resources/technical-information/faq/contamination-control-in-ultrapure-chemicals-and-water.html . 저항식은 제안이며 실제 filter threshold/유동식 보정자료 not found |

모든 수식은 관측을 저장하는 규약의 예이며 공정별 표준 임계값으로 주장하지 않는다. 특히 여러 원인이 동일 증상을 유발할 때에는 원인별 likelihood와 행동 후 예상 반응을 검증해야 한다. 유지보수로 회복이 일어나도 동시에 세척·recipe 변경 등이 수행되었다면 특정 소모품 원인으로 단정할 수 없다.

## 8. 정비 작지가 이미 존재할 때 — 기회 정비와 인과 기여

### 8.1 시간 의존 정책: PM 창에서 '부품 추가', '앞당김', '확인', '기다림'을 구별

[제안] 상태는 $s=(b,u,d,z,w)$: posterior, usage, 다음 PM까지 남은 시간/노출 $d$, recipe 및 생산계획 $z$, 승인된 작업 $w$. 가능한 행동은 continue, inspect, clean/dress(허용 부품만), replace now, attach to planned PM, expedite PM, 품질 hold, no incremental action. 기존 승인·부품·작업자·설비 interlock·qualification·품질 안전·lead time을 고려해 $A_{\rm feasible}(s)$를 생성한다. 동일 작지를 중복 생성하지 않는다.

유한 horizon $K$에서

$$V_k(s)=\min_{a\in A_{\rm feasible}(s)}\left[c_k(s,a)+E(V_{k+1}(S')\mid s,a)\right],\qquad V_K(s)=\Phi(s).$$

$\Phi$는 종료시점 잔존부품 가치, 승인됐으나 미실행 정비, 미처리 품질 손실 등 판 종료 정책의 정의에 따른 terminal cost. 이 항을 0으로 두는 경우 장기 위험을 종료 뒤로 미루는 정책에 유리할 수 있으므로 명시적 민감도 실험을 한다. 유한 기간 및 shared setup 근거: Zhang 등 (2024), https://doi.org/10.1016/j.ress.2023.109612 . 기존 scheduled opportunity 근거는 일반 조사의 https://doi.org/10.1007/s11134-019-09627-w .

공유 정비 비용을 계산할 때 이미 확정된 정비의 기본 정지비는 양쪽 전략에 동일하다. 후보를 추가해 정비 창을 연장하는 시간, 새 부품·폐기, 재 qualification, 인력, 재고 부족, 품질 손실의 변화만 증분으로 반영한다. 만약 같은 window에 병렬 작업이 가능하다면 전체 downtime이 개별 시간의 단순 합과 다를 수 있다. 이 정책은 설계 제안이며 TAKT 정비의 실측 작업비와 공장별 경제 단가는 not found.

### 8.2 의학의 target trial에서 가져온 사전 확정된 대조 정책

Hernán, Wang & Leaf (2022), “Target Trial Emulation: A Framework for Causal Inference From Observational Data,” *JAMA* 328(24), 2446–2447, https://doi.org/10.1001/jama.2022.21383 ; 권위 있는 추가 지침 *BMJ* 378:e071108 (2022), https://www.bmj.com/content/378/bmj-2022-071108 .

[제안] 시점 $t$에 당시 알 수 있었던 정보 $I_t$와 승인 스케줄 $w_t$를 동결한다. 기준 정책 $\pi_0$는 실제 현재 켜져 있는 정책 및 기존 PM을 포함하고, $\pi_1$은 새 AMS가 할 수 있는 조치만 추가한 정책이다. oracle $\pi_*$는 진짜 소모품 및 물리적으로 가능한 조치를 아는 평가 전용 정책으로 별도 실행한다.

동일 시드/외생 충격의 counterfactual 비용 차이는

$$\Delta J_\omega=J_\omega(\pi_0\mid I_t,w_t)-J_\omega(\pi_1\mid I_t,w_t).$$

관측 자료에서 의사결정과 예후가 서로 영향을 미칠 때는 임의 배정이 아니므로 인과 효과 추정에 일관성, 교환가능성 및 positivity 등 가정이 필요하다. 실제 공장 안전 규칙이 특정 행동을 금지하여 비교군이 없는 구간의 효과는 관측 데이터로 식별되지 않을 수 있다. 시뮬레이션에서는 같은 시점 상태를 복제할 수 있지만 모형 오류는 여전히 남는다. 이 방식은 JAMA/BMJ 연구 설계 원칙을 옮긴 것으로 반도체 표준 채점제라는 근거는 not found.

[제안] 채점표는 다음과 같이 분리한다. 기존 0/81 end-to-end 점수는 기존 계약대로 유지하고 진단 및 증분 조치의 보조지표를 새로 둔다.

| 지표 | 분자/분모 또는 계산 | 이미 같은 PM 승인된 경우 |
|---|---|---|
| D: 소모품 원인 진단 | 정답 장비+부품+고장모드가 기준에 부합한 사건/진단 가능한 라벨 사건; top-1 및 허용된 복수 답 분리 | 새 진단이 스스로 맞았다면 D credit |
| F: 조치 가능성 | 기존 승인 상태에서 실제 실행 가능하고 기준 정책과 다른 조치가 있는 사건/전체 소모품 사건 | 같은 시간 같은 교체뿐이면 F=0, 이유 코드 already-planned |
| P: 물리 회복 | 실행 후 물리 상태 및 품질 정상화; 기준 정책에서도 자연/계획 회복했는지 별도 표시 | 기존 PM이 회복시키면 P는 PM의 실제 물리효과, AMS 독점 성과 아님 |
| A: 증분 개선 | 쌍별 $\Delta J_\omega$ 및 고장/규격이탈 노출시간 차이 | 기존과 동일 시점·조치이면 동일 경로에서 증분 0 |
| Lead time | $t_{\rm PM\,approved}-t_{\rm diagnosis}$, $t_{\rm intervention}-t_{\rm diagnosis}$를 따로 기록 | 승인 후 맞힌 경우 첫 수치는 음수 가능; 승인 자체를 성과로 계산 금지 |
| Oracle gap | $J(\pi_1)-J(\pi_*)$ | oracle도 기존 PM을 유지한다면 action gap은 작고, 새로운 기회가 있다면 aiming gap 분리 |

진단 시점 이전부터 승인된 작업이 원인 라벨을 사실상 노출하는 경우, work-order metadata를 증상기반 모델에 입력한 점수와 사용하지 않은 점수를 별도로 기록한다. 진단에 실제 작업 정보를 쓸 수는 있지만 증상으로부터 독립 진단했다고 주장해서는 안 된다.

## 9. 경제 정책: 품질규격과 수명 가치가 동시에 존재하는 경우

[제안] 현 시점부터 horizon $H$까지 후보별 비용을 동일한 장부로 계산한다.

$$J_H(a)=E\left[C_{\rm part}+C_{\rm labor}+C_{\rm inc.down}+C_{\rm requal}+C_{\rm inspect}+C_{\rm scrap}+C_{\rm rework}+C_{\rm failure}+C_{\rm tardy}+C_{\rm terminal}\mid I_t,a\right].$$

각 항은 동일 화폐/시뮬레이션 비용 단위. 이미 생산중단 비용에 손실 산출액이 포함되면 scrap 또는 lost throughput과 중복 산입되는지 확인한다. 조기교체 손실은 새 부품 구매 및 종료의 잔존 가치·장기 재교체 빈도로 모델링할 수 있으므로 현재 부품의 sunk cost 전체를 다시 청구하지 않는다. 품질 고장 전에 물리 장비는 계속 돌아갈 수 있으므로 $C_{\rm scrap}$은 고장 여부와 별도로 계산한다.

예를 들어 수율 손실은 lot $l$마다 노출수량 $n_l$ [wafer 또는 die], defect probability $p_l$, 증분 단위 손실 $c_l$ [비용/wafer 또는 die]가 있을 때 $E[C_Q]=\sum_l n_l p_l c_l$로 모델링할 수 있다. wafer와 die 분모를 혼용하지 않는다. 품질 규격이나 안전 제약은 비용으로만 환산하지 않고 $P(Q_{\rm out}>q_{\max}\mid I_t,a)\le\epsilon$ 같은 승인된 제약으로 처리한다. 실제 $\epsilon$, 부품 단가, 품질규격은 not found.

단순 이진 근사에서 기다릴 때 실패확률 $p$, 실패시 추가 비용 $B$, 기다림 중 품질비 $E[C_Q]$, 교체로 피할 수 없는 위험·비용을 제외한 즉시교체의 순증분비용 $K$라 하면

$$\text{replace if }pB+E[C_Q]>K.$$

$B>0$이면 $p>(K-E[C_Q])/B$라는 해석 가능한 위험 임계가 된다. 다만 교체 후에도 실패 가능성이 있거나 여러 PM 선택이 존재하면 각 행동의 $J_H$를 비교해야 하고, 이 근사는 $B$가 고장시 비용을 대표하며 교체로 해당 손실을 제거한다는 가정에서만 성립한다. 비용률 기반 age replacement의 이론 근거 https://doi.org/10.1287/opre.8.1.90 ; 유한 기간 기회 정비 https://doi.org/10.1016/j.ress.2023.109612 ; 의사결정 손실 근거 https://doi.org/10.1287/mnsc.2020.3922 .

### 언제 고정한도를 이기는가? 명시적으로 검증할 조건

[이론적 논리·제안] 같은 행동집합/비용/정확한 확률모형 아래 상태 정책은 age-only를 무시하고 재현할 수 있으므로 관측이 무료라면 최적 정보 정책의 기대비용이 더 높을 필요는 없다. 그러나 센서·검사 비용, 모형 오차, 지연, 보수적 안전 조건을 반영하면 실제 구현이 더 좋은지는 실험문제다. 특히 $O(y\mid X,r)$가 건강/열화를 분리하고 조치를 바꿀 정도의 lead time이 있고 조기 교체 및 품질손실의 trade-off가 큰 경우에 이득을 기대한다. 신호가 비정보적이거나 동일 정비가 이미 확정되면 이득이 작아진다. 근거: Eggertsson 등 https://doi.org/10.1080/24725854.2023.2257245 ; Kasuya & Jin https://doi.org/10.1016/j.ress.2025.111137 ; Ulansky & Raza https://doi.org/10.1016/j.ress.2024.110544 . 모든 semiconductor consumable에 공통되는 정확한 sensitivity, cost ratio, lead-time 임계는 not found.

## 10. 권장 구현: belief-first + 기회 정비 + 비용 기반 후보 선별

[제안] 다음 6개 팔을 동일 외생 조건에서 비교한다. 기존 프로젝트의 'hard-coded top 5' 금지 원칙을 따른다.

| 실험 팔 | 사용 정보/정책 | 검증 질문 |
|---|---|---|
| A0 | 현재 켜진 정책과 기존 승인 정비 | 실제 기준 |
| A1 | 최적화된 age/usage cap, 동일 안전 제약 | 단순 baseline 개선만으로 얻는 이익 |
| A2 | age + 부품별 증상 threshold 또는 delay-time 검사 | 단순 상태관측의 순증분 |
| A3 | recipe/운전 상태 의존 belief, 개체 열화율 posterior, PM timing | 핵심 제안 |
| A4 | A3 + VOI 기반 추가 계측 및 가능한 clean/hold/expedite/attach | 정보와 기회 정비의 추가 가치 |
| A* | 실제 latent fault/수명 또는 진짜 부품을 알고 선택 가능한 행동을 계산하는 oracle | 물리 레버·정보 병목의 상한, 실제 제품성과 아님 |

### 10.1 입력 계약과 AMS 연결

[제안] 공통 스키마: consumable_instance_id, part_type, supplier_lot, machine/chamber/site, install_time, recipe_history, nominal_limit 및 단위, exposure_increment, cumulative exposure, sensor/VM measurements 및 unit, 측정 가능 시각, observation state, quality endpoint, first_symptom_time, confirmed_fault_time, last_known_good_time, PM order id, approval time, execution time, action, removal reason, censor flag, replaced-part measurements, quality requalification 및 비용. 자연 고장, 예방교체, 다른 PM에 편승한 교체, 관측종료, 부품 재설치와 상태 회복을 구별한다.

숨은 상태를 정의하는 물리 엔진의 sampled true life 및 주입 라벨은 평가 전용 영역에 둔다. AMS는 당시 이용 가능한 관측만 접근한다. 공정 상태와 information interval → recipe-conditioned residual → likelihood/부품 belief → 가능한 정비 행동 → 비용 비교 → what-if 평가 → 결과/신규 데이터 축적의 순서다. fishbone의 군집은 후보 원인 관계를 제안할 수 있으나 PCA와 상관만으로 인과 동등 레버를 확정하지 않는다.

### 10.2 79초 제약: cheap screening은 실제 선택 가능성을 먼저 확인한다

[제안] 매 의사결정에서 모든 feasible action에 대해 저비용 모형으로 $\widehat{\Delta J}(a)=\widehat J(\pi_0)-\widehat J(\pi_0+a)$와 uncertainty를 계산하고, 예산 내 실제 what-if의 의사결정 개선 가치가 가장 높은 행동을 선택한다. 단순 기대 개선이 큰 행동과 정보가치가 큰 행동은 다를 수 있다. 정확한 평가가 결과 결정을 바꿀 가능성과 가능한 개선폭도 고려한다. 위험 제약을 만족하지 못한 행동은 제외하고, 저비용 모델의 불확실성 때문에 실제 좋은 후보를 탈락시키지 않도록 오프라인에서 false pruning rate를 추정한다. simulation이 79초/회라는 내부 관측에서, 직렬 120초 예산으로는 보통 한 번뿐이므로 현 시스템에서 여러 후보의 완전 what-if를 보장하지 않는다. 고정 top-K 의심 장비에 제한하지 않고 후보 생성 근거·삭제 이유를 추적한다.

오프라인에는 후보 전체를 계산할 수 있는 별도 연구 판을 만들어 action oracle과 cheap ranking을 비교한다. 실제 제품에는 현재 정보로 결정 가능한 후보만 제공한다. 소모품 4/5건처럼 작지가 이미 승인되었다면 no-op/attach/expedite/hold의 feasibility를 먼저 판정하고, 아무 변화가 불가능할 때는 진단만 제공한다. 무리하게 실행 레버를 만들어 end-to-end 해결 점수를 올리지 않는다.

### 10.3 평가 계약

- 데이터 누출 방지: 부품 ID·공급 lot·시간·장비로 분리하고, 한 부품에서 발생한 많은 wafer 관측을 독립 생존 표본으로 간주하지 않는다. 특히 미관측 recipe와 부품 타입 holdout으로 전이를 평가한다. 절삭 데이터의 실측 구조 근거 https://doi.org/10.1016/j.dib.2023.109574 .
- 고장 위험 보정: horizon $h$ 내 고장 확률 $\hat p_{ih}$, 실제 label $d_{ih}\in\{0,1\}$을 모두 관측한 평가집합에서 $BS(h)=n^{-1}\sum_i(\hat p_{ih}-d_{ih})^2$를 사용한다. 검열로 label을 알 수 없는 표본은 0으로 채우지 않으며 별도의 검열 보정 평가를 한다. RUL 하한 coverage를 보고하고 recipe별 편차도 확인한다. 근거 https://doi.org/10.1093/jrsssb/qkac004 .
- 물리·경제 분리: detection, 원인, 후보 가능, 물리회복, 증분 비용, 기존 경제계약을 각각 기록. 장비와 원인 지표의 분모를 고정하고, candidate 없음과 target miss를 분리한다. 근거 https://doi.org/10.1001/jama.2022.21383 (전이한 평가 원칙).
- 스트레스 검증: 센서 노이즈, recipe 변동, 개체 편차, 공급 lot shift, PM 접근성, 품질 비용, label 지연, 정책 검열을 바꾸어 정책을 재시험한다. Weibull β는 내부 설정값 주변의 sensitivity 시나리오로만 변화시킨다. parameter posterior 및 robust policy의 근거 https://doi.org/10.1016/j.ress.2023.109496 .
- 쌍별 실험: 동일 외생 사건과 부품 공급 draw를 가능한 범위에서 정렬하고, 정책에 따라 교체 횟수가 달라져 무작위 스트림이 엇갈리지 않도록 개체/외생 사건 ID별 난수를 관리한다. $\widehat{\Delta J}=n^{-1}\sum_\omega \Delta J_\omega$ 및 쌍별 분포, 신뢰구간, 품질 안전 위반을 보고한다. 공정별 충분한 n은 사전 power/정밀도 목표로 정한다. 이번 보고서에서 그 n이나 TAKT의 예상 절감률은 추정하지 않았다(not found).

## 11. 전이 우선순위와 2021–2026년의 변화

| 시기 | 새로운 기여 | 도입 판정 |
|---|---|---|
| 2021 | 실제 운전조건과 합성 수명 궤적을 분리한 N-CMAPSS | 합성 정답 데이터 설계에 채택, 수명 숫자는 전이 금지. https://doi.org/10.3390/data6010005 |
| 2022 | 모집단 이질성의 탐색/활용, decision-focused loss, target trial | age baseline부터 cohort 학습; 비용·인과 비교 계약을 추가. https://doi.org/10.1016/j.ejor.2021.11.038 ; https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1001/jama.2022.21383 |
| 2023 | 철도 POMDP 모수 추론, 검열 survival 보정, 여러 기계에 걸친 실측 공구 데이터 | 우선 채택: 모델 uncertainty, 장비/개체 분할, 공개 calibration. https://doi.org/10.1016/j.ress.2023.109496 ; https://doi.org/10.1093/jrsssb/qkac004 ; https://doi.org/10.1016/j.dib.2023.109574 |
| 2024 | 환경 의존 관측, robust belief-input RL, 유한 기간 기회 정비 | 환경/정비창 모델 먼저, RL은 나중 비교. https://doi.org/10.1080/24725854.2023.2257245 ; https://doi.org/10.1007/s10994-024-06559-2 ; https://doi.org/10.1016/j.ress.2023.109612 |
| 2025 | 부분관측+개체별 열화율, 반도체 제한 데이터 생존분석, 동적 VM 샘플링 | 핵심 모델 후보, censor-aware 보완. https://doi.org/10.1016/j.ress.2025.111137 ; https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003223334 ; https://doi.org/10.1109/TSM.2025.3531920 |
| 2026 | focus ring 직접 두께 계측 개념, CMP 조건별 pad 절삭, pogo-pin 반복 접촉 실측 | 공정별 관측모형·계측 레버 확장, 모집단 수명 모수 전이 금지. https://doi.org/10.1116/6.0005528 ; https://doi.org/10.7736/JKSPE.026.00020 ; https://doi.org/10.5781/JWJ.2026.44.2.5 |

조사의 한계: 웹 일반 검색과 접근 가능한 원문 HTML·기관 초록을 바탕으로 했으며 체계적 문헌고찰의 완전성을 주장하지 않는다. 일부 DOI/출판사 원문은 접근제한(403/429 등)이 있었고, 그러한 논문에서 확인되지 않은 저자 세부나 수치는 not found로 표시했다. 2021–2026년의 추가 독립 반도체 capillary 및 probe-card fleet 자료, resist filter TTF 자료, 제안 정책의 반도체 실공장 무작위 비교시험은 not found. 위에 명시한 공정별 제안, 비용식의 구체화, 상태/실험 팔/평가 항목은 TAKT 구현을 위한 판단이며 표준의 요구사항이 아니다. 기존 보고서의 중복은 baseline과 증상 물리 근거에 한정했다.

## 12. 최종 매핑: 이웃 분야 관점이 우리 경우에 바꾸는 것 → 근거

| 우리 경우의 변화 | 근거 URL |
|---|---|
| 카운터를 개체 수명의 정답이 아닌 prior로 사용; lot/개체의 열화율과 검열된 수명 분리 | https://doi.org/10.1016/j.ejor.2021.11.038 ; https://doi.org/10.1016/j.ress.2025.111137 ; https://doi.org/10.1093/jrsssb/qkac004 |
| off/idle/full/ramp-up 및 recipe별 관측 우도를 따로 보정 | https://doi.org/10.1080/24725854.2023.2257245 |
| 정확한 수명 점예측 대신 posterior risk·보정 하한과 비용을 결합; 모수 불확실성 검증 | https://doi.org/10.1093/jrsssb/qkac004 ; https://doi.org/10.1016/j.ress.2023.109496 |
| 절삭공구 실측과 N-CMAPSS 합성을 별개 검증판으로 사용; PHM18 label을 자연고장으로 오인 금지 | https://doi.org/10.17632/zpxs87bjt8.2 ; https://doi.org/10.3390/data6010005 ; https://c3.ndc.nasa.gov/dashlink/resources/1009/ |
| VM uncertainty로 추가 계측 여부를 결정하고 ring 두께·pad profile·contact resistance를 관측 후보로 추가 | https://doi.org/10.1109/TSM.2025.3531920 ; https://doi.org/10.1116/6.0005528 ; https://doi.org/10.7736/JKSPE.026.00020 ; https://doi.org/10.5781/JWJ.2026.44.2.5 |
| 이미 승인된 PM을 기준에 포함; 새 부품 추가/앞당김/hold 및 부분 회복만 별도 후보화 | https://doi.org/10.1016/j.ress.2023.109612 ; https://doi.org/10.1016/j.engappai.2025.111269 |
| 진단 정답과 실제 증분 개선을 분리하고 oracle로 aiming gap을 평가 | https://doi.org/10.1001/jama.2022.21383 ; https://doi.org/10.1287/mnsc.2020.3922 |
| β≈3은 시뮬레이션 가정 유지, 실제 장비의 범용 모수·임계·절감률은 not found로 보존 | https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003223334 ; https://doi.org/10.5781/JWJ.2026.44.2.5 ; https://doi.org/10.1116/6.0005528 |
