방식: 심층 리서치(6.2 Extra High)
질문 id: MS6

# TAKT 물류 디스패치에서 “공정성”을 비용 최소화의 도구로 쓰는 법

## 핵심 결론

TAKT에서 A를 살리고 B를 굶긴 value-density 결과는 “공정성이 부족해서 생긴 우연한 이상 현상”이라기보다, **단기 효율 지표가 갖는 구조적 양의 피드백**으로 해석하는 편이 더 정확하다. 이미 잘 풀리는 플랜트는 다음 한 단위 서비스의 즉시 가치도 높게 보이고, 그 때문에 더 많은 트럭을 받아 더 잘 풀리는 반면, 부품 조합이 깨진 플랜트는 같은 운송량을 보내도 당장 조립을 열지 못해 점수가 더 낮아질 수 있다. 고전적 \(c\mu\) 규칙도 선형 지연비용 아래에서는 바로 이런 종류의 고정 우선순위를 최적이라고 만들 수 있다. 즉, **비용 최소화 자체가 starvation을 자동으로 금지하지 않는다.** \(c\mu\) 규칙은 클래스별 대기비용률 \(c_i\)와 서비스율 \(\mu_i\)의 곱이 큰 큐를 우선하며, 특정 조건에서는 이것이 정확히 최적이다. ([출처 1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4208A5791793438658BF774D4D9DF013/S0001867800014774a.pdf/the-c-rule-revisited.pdf) · [출처 2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4208A5791793438658BF774D4D9DF013/S0001867800014774a.pdf/the-c-rule-revisited.pdf#page=1))

반대로 proportional fairness, max-min fairness, \(\alpha\)-fairness, priority aging은 **굶는 쪽의 한계가치를 인위적으로 상승시키는 장치**다. 특히 Mo–Walrand의 \(\alpha\)-fair 계열에서 목적함수의 기울기는 대략 \(w_p/x_p^\alpha\) 꼴이므로, 서비스율 \(x_p\)가 작아질수록 해당 플랜트의 보정항이 커진다. \(\alpha=1\)이 proportional fairness이고 \(\alpha\to\infty\)가 max-min에 접근한다. 이 계열은 TAKT에 매우 단순한 “플랜트별 correction term”으로 이식할 수 있다. 다만 이것들은 **금전비용 최소화 정리 자체가 아니라 별도의 공정 효용 목적함수**를 최적화한다. 따라서 저는 max-min을 정책 그 자체로 쓰기보다 진단 또는 제한조건으로, \(\alpha\)-fair를 작은 정규화항으로 쓰는 쪽을 권한다. ([출처 1](https://sites.ecse.rpi.edu/~koushik/shivkuma-teaching/sp2001/readings/mo-walrand.pdf#page=1))

가장 중요한 문헌 이식은 오히려 generalized \(c\mu\)이다. Van Mieghem과 Mandelbaum–Stolyar의 결과에서 convex delay cost가 있을 때 우선순위는 단순 “가장 오래 기다린 것”이 아니라 **현재 지연의 한계비용 \(C'_i(D)\) × 서비스 생산성 \(\mu_i\)** 이다. heavy-traffic 등 강한 가정 아래 이 규칙이 점근적으로 비용 최적이다. TAKT에 옮길 핵심 문장은 “A와 B에 같은 서비스를 주라”가 아니라 **두 플랜트의 ‘추가 트럭 1단위가 줄이는 미래 비용의 한계값’을 비교하라**이다. 이것은 backlog-value가 이미 잘하고 있는 사고방식과 매우 가깝다. ([출처 1](https://stolyar.ise.illinois.edu/sbr_or.pdf) · [출처 2](https://stolyar.ise.illinois.edu/sbr_or.pdf#page=1) · [출처 3](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf#page=2))

따라서 “convex lateness 비용이면 불공정해 보이는 정책은 절대 최적일 수 없다”는 주장은 **거짓**이다. Convexity는 극단적 지연을 비싸게 만들어 balancing 압력을 만들지만, 최적 조건은 서비스량의 평등이 아니라 대개 **한계비용 × 서비스효율의 균형**이다. 비용 계수, 트럭 이동시간, 부품 보완성, 생산성, finite horizon, 이미 발생해 되돌릴 수 없는 지연비용이 다르면 매우 불균등한 서비스가 최적일 수 있다. generalized \(c\mu\) 문헌 자체가 서비스율 \(\mu_i\)를 곱하는 이유가 바로 이것이다. ([출처 1](https://stolyar.ise.illinois.edu/sbr_or.pdf#page=1) · [출처 2](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf#page=2))

TAKT에 대한 제 1순위 실험은 **공정성을 목적함수로 추가하는 것**이 아니라, “실제로 서비스할 기회가 있었는데 계속 선택되지 않은 플랜트”에만 작동하는 **opportunity-normalized \(\alpha\)-fair shadow price**를 기존 빠른 bundle score에 얹는 것이다. clock age나 overdue age를 쓰면 이미 실패한 overdue-first와 같은 오류를 반복할 수 있다. “서비스할 수 있었는데 안 했다”를 세어야 한다.

## 문헌에서 확립된 것과 TAKT에 직접 옮기면 안 되는 것

### Proportional fairness, max-min, \(\alpha\)-fairness

Kelly의 proportional-fair network allocation은 제한된 네트워크 용량을 여러 flow가 공유할 때 concave utility 최대화로 공정한 배분을 얻는 구조를 제시했다. Mo–Walrand는 이를 일반화하여 \((p,\alpha)\)-fairness를 정의했고,

\[
U_\alpha(x)=
\begin{cases}
\log x,&\alpha=1\\
\dfrac{x^{1-\alpha}}{1-\alpha},&\alpha\neq1
\end{cases}
\]

를 사용하면 \(\alpha=1\)이 proportional fairness, 큰 \(\alpha\)가 max-min 방향으로 간다는 관계를 보였다. Concavity가 작은 allocation에 더 큰 한계효용을 주므로 starvation 억제 메커니즘이 생긴다. ([출처 1](https://sites.ecse.rpi.edu/~koushik/shivkuma-teaching/sp2001/readings/mo-walrand.pdf) · [출처 2](https://sites.ecse.rpi.edu/~koushik/shivkuma-teaching/sp2001/readings/mo-walrand.pdf#page=1) · [출처 3](https://www.statslab.cam.ac.uk/~fpk1/rate.html) · [출처 4](https://www.statslab.cam.ac.uk/~fpk1/rate.html?utm_source=chatgpt.com))

그러나 이 이론에서 \(x_i\)는 본질적으로 **연속적인 rate**이고 feasible region도 네트워크 용량 제약으로 표현된다. TAKT의 트럭 tour는 이산적이고, 한 bundle이 여러 노드를 방문하며, 조립은 모든 필요한 부품이 동시에 있어야 시작한다. 따라서 “A가 전체 트럭 시간의 50%, B가 50%를 가져야 공정하다”는 식의 직접 번역은 잘못이다. 더구나 Mo–Walrand도 max-min을 fairness에 “절대적 우선”을 주는 극단으로 설명하며 fairness와 resource utilization 사이의 trade-off를 명시한다. ([출처 1](https://sites.ecse.rpi.edu/~koushik/shivkuma-teaching/sp2001/readings/mo-walrand.pdf#page=1))

그럼에도 **기울기만 빌리는 것**은 매우 유용하다. 플랜트 \(p\)의 최근 정규화 서비스 수준을 \(x_p\)라 하면

\[
F_p^{(\alpha)}=\frac{w_p}{(x_p+\varepsilon)^\alpha}
\]

를 plant shadow price로 쓰면 된다. TAKT에서 이것은 독립 objective라기보다 base bundle score의 작은 correction이어야 한다.

### Starvation-free aging

Kleinrock의 delay-dependent priority는 대기시간에 비례해 priority를 증가시키는 구조다. 이후 accumulating-priority queue 문헌에서도 클래스별 accumulation rate를 조정해 stable queue에서 클래스별 평균 대기시간 비율을 조절할 수 있음이 정리되었다. 핵심은 fixed priority와 달리 오래 기다린 작업의 우선순위가 계속 상승한다는 점이다. ([출처 1](https://ideas.repec.org/a/wly/navlog/v11y1964i3-4p329-341.html) · [출처 2](https://link.springer.com/article/10.1007/s11134-013-9382-6) · [출처 3](https://pubsonline.informs.org/doi/10.1287/opre.2017.1613))

하지만 TAKT에서는 **raw waiting-time aging은 위험하다.** 사용자 측 실험에서 overdue-first guard가 이미 “구제 가능성이 거의 없는 늦은 주문”을 쫓아 비용을 올렸다. 따라서 aging 시계는 실제 시간 \(t-r_p\)가 아니라 **eligible feasible opportunity age**여야 한다. 즉 “그 플랜트용 유효 bundle이 있었고, 법적·route·cargo 제약상 실현 가능했는데, 다른 쪽을 골랐다”는 사건만 age를 증가시켜야 한다. 이 부분은 기존 문헌의 정리가 아니라 TAKT 구조에 대한 제안이다.

### \(c\mu\)와 generalized \(c\mu\)

선형 holding/waiting cost에서는 \(c_i\mu_i\)가 큰 클래스를 우선하는 규칙이 고전적이다. Buyukkoc–Varaiya–Walrand는 geometric service, preemption 등의 조건에서 \(c\mu\) 규칙의 최적성을 증명한다. 이 규칙은 fairness를 목표로 하지 않는다. 따라서 한 클래스가 다른 클래스보다 항상 큰 \(c\mu\)를 가지면, 후자는 장기간 밀릴 수 있다. **value density가 A를 계속 선택하고 B를 굶긴 현상과 가장 비슷한 문헌적 선조는 max-min이 아니라 오히려 \(c\mu\)** 쪽이다. ([출처 1](https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/two-competing-queues-with-linear-costs-the-crule-is-often-optimal/6FD49CFC0F8D7B1AF68C730D756BC604) · [출처 2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4208A5791793438658BF774D4D9DF013/S0001867800014774a.pdf/the-c-rule-revisited.pdf#page=1))

Convex delay cost에서는 상황이 달라진다. Van Mieghem은 각 클래스의 oldest-job age \(a_i\)에 대해

\[
I_i=\mu_i C_i'(a_i)
\]

가 큰 클래스를 고르는 generalized \(c\mu\) 규칙을 제시했고, heavy traffic에서 cumulative convex delay cost에 대한 점근적 최적성을 보였다. Mandelbaum–Stolyar는 flexible server setting에서 queue cost의 경우 \(C'_i(Q_i)\mu_{ij}\), delay cost의 경우 \(C'_i(D_i)\mu_{ij}\)를 사용하는 형태를 확장했다. ([출처 1](https://stolyar.ise.illinois.edu/sbr_or.pdf) · [출처 2](https://stolyar.ise.illinois.edu/sbr_or.pdf#page=1) · [출처 3](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf))

여기서 중요한 제한은 TAKT의 현재 tardiness가 **linear**라는 점이다. 즉 현 ledger의 work-order late cost만 놓고 보면 \(C'(L)\)이 lateness에 따라 증가하지 않는다. “convex lateness가 B를 자동 구조한다”는 주장은 현재 시스템에 적용할 수 없다. TAKT에서 convexity가 생길 수 있다면 그것은 가상의 목적함수 변경 또는 실제 운영상 assembly complementarity·queue buildup·line stoppage가 만들어내는 **effective convexity**여야 한다.

### Whittle index

Whittle의 restless bandit은 각 project가 active하지 않아도 상태가 변화하고, 제한된 수의 project만 active할 수 있을 때 Lagrangian relaxation을 통해 “passivity subsidy” index를 만든다. indexability란 subsidy를 높일수록 passive가 최적인 상태집합이 단조롭게 늘어야 한다는 조건이다. ([출처 1](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/restless-bandits-activity-allocation-in-a-changing-world/DDEB5E22AFFEFF50AA97ADC96B71AE35) · [출처 2](https://www.statslab.cam.ac.uk/~rrw1/publications/Weber%20-%20Weiss%201990%20On%20an%20index%20policy%20for%20restless%20bandits.pdf#page=6))

이 조건은 자동이 아니다. Weber–Weiss는 Whittle index policy의 large-system asymptotic optimality가 추가 stability 조건 아래 성립함을 보였고, indexable인데도 index policy가 점근 최적이 아닌 반례를 제시했다. 즉 “각 플랜트에 숫자 하나를 계산해서 큰 쪽을 보내면 된다”는 주장이 이론적으로도 일반적으로 참이 아니다. ([출처 1](https://www.statslab.cam.ac.uk/~rrw1/publications/Weber%20-%20Weiss%201990%20On%20an%20index%20policy%20for%20restless%20bandits.pdf#page=6))

TAKT에서는 separability 문제가 더 심하다. A와 B는 독립 arm이 아니다. 한 truck tour가 여러 plant를 건드릴 수 있고, upstream delivery의 가치는 downstream 조립 상태에 의존하며, 한 부품의 서비스효과는 다른 부품 재고와 강하게 결합되어 있다. 따라서 **plant-level Whittle index를 곧바로 구현하는 것은 위험하고, indexability를 먼저 falsify하려는 실험이 맞다.**

## A가 살고 B가 굶은 현상을 각 이론은 어떻게 읽는가

| 이론 | B starvation을 예측하는가 | 간단한 plant correction 가능? | TAKT에 대한 판단 |
|---|---:|---:|---|
| \(c\mu\), 고정 효율 index | **예** | 예 | value-density 실패와 가장 유사 |
| Whittle index | 가능 | 조건부 | fairness 보장 없음; separability/indexability가 문제 |
| proportional fairness | 억제 | **매우 쉬움** | 작은 regularizer로 적합 |
| \(\alpha\)-fairness | \(\alpha>0\)이면 강하게 억제 | **매우 쉬움** | 가장 좋은 실용적 correction 후보 |
| max-min | 거의 금지 | 쉬움 | hard policy로는 너무 비쌀 가능성 |
| priority aging | 억제 | **매우 쉬움** | clock-age가 아니라 opportunity-age 필요 |
| generalized \(c\mu\) + convex cost | marginal cost가 자라면 억제 | **매우 쉬움** | 실제 현 ledger는 linear이므로 surrogate 필요 |

value-density 현상은 전형적인 **winner-reinforcement**다. A는 어느 순간부터 부품 구성이 잘 맞아 assembly를 자주 열고, 그러면 추가 물량이 즉시 높은 가치로 보인다. B는 한두 bottleneck component가 끊겨 assembly가 닫힌 상태가 되면 다른 B 물량의 단기 가치도 낮게 평가될 수 있고, 그 결과 truck wait가 길어지고 assembly state가 더 나빠진다. 이것은 “더 높은 현재 생산성을 가진 큐를 계속 고르는” 정적 index policy가 만드는 path dependence와 일치한다. \(c\mu\) 규칙은 이러한 불균등을 원천적으로 금지하지 않는다. ([출처 1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4208A5791793438658BF774D4D9DF013/S0001867800014774a.pdf/the-c-rule-revisited.pdf#page=1))

반대로 \(\alpha\)-fairness는 \(x_B\)가 떨어질수록 \(1/x_B^\alpha\)를 크게 만들어 자동으로 반대 방향의 feedback을 건다. max-min은 이 힘을 극단까지 밀어붙이고, aging은 시간이 지나면 priority를 강제로 올린다. Mo–Walrand의 framework에서도 작은 allocation일수록 concave utility의 marginal value가 커지는 것이 fairness를 만드는 핵심이다. ([출처 1](https://sites.ecse.rpi.edu/~koushik/shivkuma-teaching/sp2001/readings/mo-walrand.pdf#page=1))

generalized \(c\mu\)는 이보다 더 흥미롭다. 그것은 “공평하게 나눠라”가 아니라 **굶은 쪽의 marginal cost가 충분히 커지면 그때 뒤집어라**고 말한다. 이 원리가 TAKT의 15/15 backlog-value 승리와 가장 정합적이다. backlog-value는 비싼 lookahead를 통해 사실상 “지금 이 bundle을 안 보내면 앞으로 얼마의 비용이 추가되는가”를 근사한다. generalized \(c\mu\)는 이를 훨씬 저렴한 local marginal-price 형태로 압축할 가능성을 시사한다. 이는 문헌의 theorem을 TAKT에 적용한다는 뜻이 아니라, 구조적 힌트를 가져온다는 뜻이다. ([출처 1](https://stolyar.ise.illinois.edu/sbr_or.pdf#page=1) · [출처 2](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf#page=2))

## Convex lateness와 “불공정해 보이는 정책은 절대 최적이 아니다”라는 주장

이 주장은 반례 하나로 무너진다. 다음은 제가 구성한 결정론적 counterexample이다.

한 서버가 있고 모든 작업은 \(t=0\)에 준비되며 service time은 모두 1이다. A 작업이 10개, B 작업이 1개 있다. due time은 모두 0이고 lateness는 completion time이라고 하자.

\[
C_A(L)=100L^2,\qquad C_B(L)=L^2.
\]

둘 다 **엄격히 convex**하다. B와 A가 연속된 두 위치 \(k,k+1\)에 있다고 하자. B→A 순서의 비용과 A→B 순서의 차이는

\[
[k^2+100(k+1)^2]-[100k^2+(k+1)^2]
=99[(k+1)^2-k^2]>0.
\]

그러므로 어떤 위치에서도 B가 A보다 앞에 있으면 A와 swap하는 것이 비용을 줄인다. 따라서 유일한 최적 순서는 **A 10개를 모두 처리한 뒤 B를 마지막에 처리하는 것**이다. B는 10 service periods 동안 밀린다. 비용은 모두 convex인데도 극도로 “불공정해 보이는” 순서가 정확한 비용 최적이다.

이 반례의 이유는 convexity가 “모두에게 같은 service”를 요구하지 않고 **서로 다른 marginal-cost coefficients를 고려한 allocation**을 요구하기 때문이다. Van Mieghem의 heavy-traffic analysis에서도 interior optimum의 조건은 대략 클래스 간 \( \mu_i C_i'(\cdot)\)를 맞추는 형태이지, queue length나 service share를 맞추는 형태가 아니다. ([출처 1](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf#page=2))

따라서 두 플랜트에 대한 올바른 문장은 다음이다.

> “Convex cost이면 A와 B를 비슷하게 서비스해야 한다”가 아니라, “충분히 매끄럽고 분할 가능한 이상화에서는 **추가 트럭 1틱이 줄이는 marginal avoidable cost**가 비슷해질 때까지 자원을 배분하는 경향이 있다.”

그마저도 몇 가지 조건에서 깨진다. 첫째, \(\mu_A\neq\mu_B\)이면 동일 marginal delay cost여도 생산성이 높은 쪽을 더 밀 수 있다. 둘째, batch complementarity 때문에 marginal benefit이 불연속이다. 셋째, finite horizon에서는 끝나지 못할 work의 reward/cost가 ledger 정의에 민감하다. 넷째, 이미 발생한 lateness는 sunk cost여서 “가장 늦은 것”과 “지금 추가 트럭으로 가장 많은 미래비용을 막는 것”이 다르다. 다섯째, legal/rest/time-window feasibility 때문에 일부 allocation은 처음부터 feasible set에 없다. generalized \(c\mu\)의 정리는 이런 TAKT 전체 결합을 그대로 포괄하지 않는다. ([출처 1](https://stolyar.ise.illinois.edu/sbr_or.pdf#page=1) · [출처 2](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf#page=2) · [출처 3](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf?utm_source=chatgpt.com#page=2))

이것이 overdue-first 실패와도 연결된다. 늦은 주문의 **누적 lateness 총량**은 크지만, 그중 과거에 이미 생긴 부분은 현재 decision으로 되돌릴 수 없다. dispatch score가 읽어야 하는 것은

\[
\text{avoidable future cost if deferred}
\]

이지

\[
\text{already accrued lateness}
\]

가 아니다. backlog-value는 전자에 가깝고, due-date guard는 후자에 가깝다는 해석이 자연스럽다. 이것은 내부 결과를 바탕으로 한 추론이며 문헌 정리 자체는 아니다.

## 가장 싼 실험부터: 기대이득 대비 비용 순위

아래 숫자는 **문헌의 실증치가 아니라 명시적 사전예측**이다. 비교 기준은 29-truck fast baseline의 accrued total cost이며, “시험비용”은 상대 구현·분석 비용을 \(C=1\) log-only, \(C=2\) 단일 score switch, \(C=4\) 짧은 branch/local-model, \(C=6\) 상태 MDP 구축으로 둔 임의 단위다. 순위는 예측 절감률 범위의 중간값 ÷ \(C\)로 정했다. 런타임은 현재 1분급 fast rule을 기준으로 한다.

### Opportunity-normalized \(\alpha\)-fair shadow price — 순위 1

**가설 한 문장:** A/B starvation은 수요량 차이가 아니라 “서비스 가능한 기회 중 한쪽이 계속 패배하는 것”에서 생겼으며, 이 비율의 inverse-power를 bundle score에 더하면 대부분의 B starvation을 작은 비용으로 제거할 수 있다.

플랜트 \(p\)에 대해 rolling window 동안

\[
x_p=
\frac{\text{effective service captured}_p+\epsilon}
     {\text{feasible service opportunities}_p+\epsilon}
\]

를 계산한다. 여기서 opportunity는 “그 의사결정 시점에 p에 유효한 feasible bundle이 최소 하나 존재했다”는 사건이다. 실제 물량 ton 수가 아니라, 예를 들어 `bottleneck shortage reduction` 또는 `batch-unlocking credit`를 effective service로 쓴다. bundle \(b\)의 보정은

\[
\Delta S_{\alpha}(b)
=
\lambda\sum_{p\in\{A,B\}}
e_{pb}
\frac{w_p}{(x_p+\epsilon)^\alpha}.
\]

\(e_{pb}\in[0,1]\)은 해당 bundle이 p의 bottleneck을 실제로 완화하는 정도다. \(\lambda\)는 기존 bundle score와 동일한 단위를 주는 scale factor다. 이 식은 \(\alpha\)-fair utility의 marginal gradient를 그대로 빌린 것이다. ([출처 1](https://sites.ecse.rpi.edu/~koushik/shivkuma-teaching/sp2001/readings/mo-walrand.pdf#page=1))

왜 이 설정에서 이길 수 있는가: value-density는 A를 rescue한 뒤 A의 즉시 value가 계속 높아지는 positive feedback을 만들었다. 이 항은 **B가 실제 선택 가능한 기회를 연속적으로 놓친 경우에만** B의 score를 비선형으로 올린다. due-date와 달리 hopeless order를 직접 쫓지 않는다.

가장 싼 첫 테스트는 기존 log만으로 A/B의 `chosen effective service / feasible opportunity` 시계열을 복원해, B open-order 폭증 전에 \(x_B/x_A\)가 붕괴하는지 보는 것이다. 로그에 당시 candidate-feasibility가 없다면 이 분석은 불가능하며 instrumentation이 필요하다.

**수치 예측, 순수 speculation:** \(\alpha=1\), correction이 base score median absolute spread의 5–15%가 되도록 \(\lambda\)를 맞추면 accrued cost가 baseline 대비 **5–12% 감소**, B 종료 open orders가 272에서 **80–170**, A는 1에서 **20 미만**으로 유지될 가능성을 본다. 런타임 증가는 5% 미만을 예상한다.

**kill criterion:** 15 paired seeds에서 accrued cost median 개선이 2% 미만이거나, 3개 이상 seed에서 새 blocked order가 생기거나, B wait는 줄지만 A stoppage 상승으로 총비용이 3% 이상 악화되면 폐기한다.

### Feasible-opportunity aging — 순위 2

**가설:** clock time이 아니라 “서비스할 수 있었는데 패배한 횟수”만 aging하면 starvation은 줄이고 overdue-first의 hopeless chasing은 피할 수 있다.

플랜트별 \(A_p\)를 두고, dispatcher decision에서 p에 feasible effective bundle이 있었으나 다른 쪽을 선택했을 때만

\[
A_p\leftarrow A_p+1
\]

또는 해당 기회가 지속된 tick 수만큼 증가시킨다. p를 실제 효과적으로 서비스하면 일부 또는 전부 reset한다. bundle score에는

\[
\Delta S_{\text{age}}(b)
=\beta\sum_p e_{pb}\min(A_p,A_{\max})
\]

를 더한다. Kleinrock식 accumulating priority에서 “기다릴수록 priority가 상승”하는 구조를 가져오되, TAKT에서는 대기시간 정의를 opportunity age로 바꾼 것이다. ([출처 1](https://ideas.repec.org/a/wly/navlog/v11y1964i3-4p329-341.html) · [출처 2](https://link.springer.com/article/10.1007/s11134-013-9382-6))

이 설정에서는 단순 due-date age보다 훨씬 적합하다. supplier가 아직 release하지 않았거나 route가 legal-infeasible하거나 truck cargo 때문에 실현 불가능한 동안은 age를 먹지 않는다.

**수치 예측:** B raw-material truck wait의 value-density 대비 증가분 중 **30–60%를 회수**, accrued cost baseline 대비 **3–8% 감소**, runtime +2% 이내.

**kill criterion:** opportunity aging과 미래 accrued-cost 증가 사이의 log-only rank correlation이 사실상 0에 가깝거나, aging intervention이 overdue material 비율만 높이고 batch-unlocking delivery 비율을 높이지 못하면 중단한다.

### Generalized-\(c\mu\) “marginal damage × effective service rate” proxy — 순위 3

**가설:** 23%를 얻은 backlog-value lookahead의 핵심 정보를 단 하나의 plant marginal-price로 압축할 수 있다.

플랜트 상태 \(z_p\)에 대해 향후 비용 압력의 convex surrogate \(\tilde C_p(z_p)\)를 만들고,

\[
M_p=\tilde C'_p(z_p)
\]

를 계산한다. candidate \(b\)가 p의 압력을 truck-time 1단위당 얼마나 낮추는지

\[
\hat\mu_{pb}
=
\frac{\Delta z_p(b)}{\text{incremental truck ticks}(b)}
\]

로 잡으면,

\[
S_{\text{Gc}\mu}(b)
=
S_{\text{base}}(b)+
\eta\sum_p M_p\hat\mu_{pb}.
\]

이것이 generalized \(c\mu\)의 \(C'(state)\mu\) 형태를 가장 직접적으로 이식한 식이다. 문헌상 convex queue/delay cost에서는 바로 이 marginal-cost-times-service-rate 구조가 핵심이다. ([출처 1](https://stolyar.ise.illinois.edu/sbr_or.pdf) · [출처 2](https://stolyar.ise.illinois.edu/sbr_or.pdf#page=1))

중요하게도 \(\tilde C\)를 현 linear tardiness 함수라고 부르면 안 된다. 실제 tardiness는 linear이므로 그 derivative는 age에 따라 증가하지 않는다. \(\tilde C\)는 stoppage, blocked batch, open-order accumulation이 만드는 **effective future damage**의 surrogate다.

가장 싼 첫 테스트는 기존 로그에서 각 decision 시점의 간단한 state 변수—BOM bottleneck deficit, waiting feasible lots, open orders, imminent assembly batch count—와 다음 1–6시간의 incremental accrued cost를 연결해 piecewise convex monotone regression을 하는 것이다. 이것은 인과효과를 증명하지 않고 proxy의 예측력만 본다.

**수치 예측:** fast baseline 대비 accrued cost **10–18% 감소**, runtime **1.1–1.5배**, 그리고 backlog-value의 23% 평균 개선 중 절반 이상을 회수.

**kill criterion:** out-of-sample paired-state ranking에서 \(\tilde C'\hat\mu\)가 backlog-value candidate ordering과 Kendall \(\tau<0.25\), 또는 15-seed 개선이 5% 미만이면 이 surrogate는 버린다.

### Soft max-min floor as virtual deficit queue — 순위 4

**가설:** max-min 자체를 최적화하지 말고, “너무 심하게 뒤처진 플랜트만” score에 개입시키면 B starvation tail만 잘라낼 수 있다.

target opportunity capture rate를 \(\rho_p\)라 두고 virtual deficit

\[
V_p(t+1)=
\Big[V_p(t)+\rho_p O_p(t)-S_p(t)\Big]^+
\]

를 유지한다. \(O_p\)는 feasible opportunity, \(S_p\)는 effective service다. score에는

\[
\Delta S_V(b)=\gamma\sum_p V_p e_{pb}
\]

를 더한다. 이것은 hard “B도 최소 50% 받아야 한다”가 아니라 deficit이 클 때만 개입하는 soft floor다. max-min이 fairness를 강하게 우선시한다는 문헌상 성격 때문에, hard max-min보다 이런 regularized 사용이 TAKT에는 더 타당하다. ([출처 1](https://sites.ecse.rpi.edu/~koushik/shivkuma-teaching/sp2001/readings/mo-walrand.pdf#page=1))

**수치 예측:** B open-order 272를 **100 이하**로 내릴 확률은 \(\alpha\)-fair보다 높지만, 총 accrued cost 개선은 **2–7%**로 더 작을 것으로 본다.

**kill criterion:** B starvation은 사라지지만 total accrued cost가 baseline과 차이가 없거나, A stoppage가 10% 이상 증가하면 max-min 성향이 너무 강한 것으로 보고 폐기한다.

### Plant-level Whittle falsification test — 순위 5

**가설:** A와 B의 local state가 충분히 separable하다면 각각의 “트럭을 지금 한 대 더 보내는 가치”를 passivity subsidy index로 압축할 수 있지만, TAKT에서는 오히려 indexability 실패를 빨리 확인하는 것이 더 가치 있을 수 있다.

Whittle index는 single project의 active/passive 결정에 passivity subsidy \(\nu\)를 넣고, 두 행동이 indifferent해지는 값을 index로 만든다. indexability는 \(\nu\)가 증가할수록 passive-optimal state set이 단조롭게 확대되는 성질이다. ([출처 1](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/restless-bandits-activity-allocation-in-a-changing-world/DDEB5E22AFFEFF50AA97ADC96B71AE35) · [출처 2](https://www.statslab.cam.ac.uk/~rrw1/publications/Weber%20-%20Weiss%201990%20On%20an%20index%20policy%20for%20restless%20bandits.pdf#page=6))

TAKT에서는 state save/restore가 있으므로 전체 Whittle implementation 전에 50–200개 의사결정 상태를 골라 A 또는 B를 “active”시키는 짧은 branch와 passive branch를 비교할 수 있다. 여러 subsidy 값을 가정해 local action preference가 단조롭게 뒤집히는지 본다. 이 검정은 RMAB를 정당화하기 위한 필요조건의 일부를 empirically probe하는 것이다.

**수치 예측:** 제 사전예측은 오히려 부정적이다. sampled states의 **20–40%에서 plant-only index ordering이 route/BOM interaction 때문에 불안정**할 것으로 본다. 만약 예상과 달리 90% 이상에서 단조성과 cross-state consistency가 나오면, Whittle-like fast index는 매우 높은 가치가 있다. 성공 시 accrued cost **10–20% 감소**에 runtime 1–2분급을 목표로 할 수 있다.

**kill criterion:** sampled branch의 10% 이상에서 A/B local action value sign이 “다른 plant 상태를 고정하는 방식”에 따라 뒤집히거나, passive set이 subsidy에 대해 명백히 non-monotone하면 plant-level Whittle은 중단한다. Weber–Weiss 결과도 indexability와 index-policy optimality가 같은 말이 아님을 경고한다. ([출처 1](https://www.statslab.cam.ac.uk/~rrw1/publications/Weber%20-%20Weiss%201990%20On%20an%20index%20policy%20for%20restless%20bandits.pdf#page=6))

### “부품이 아니라 결핍 벡터”에 fairness를 거는 complementarity correction — 순위 6

**가설:** A/B 공정성보다 더 근본적인 문제는 플랜트 내부에서 bottleneck component 하나가 starvation되는 것이며, fairness 단위를 plant가 아니라 assembly-enabling deficit로 바꾸면 plant-level 보정의 부작용을 줄일 수 있다.

플랜트 p의 다음 \(K\)개 assembly batch에 필요한 component별 shortage를 \(d_{pi}\)라 두고, 각 bundle이 줄이는 **최대 병목 또는 soft-min completion deficit**만 credit한다. 예를 들어

\[
e_{pb}
=
\Delta\left[
-\tau\log\sum_i \exp(d_{pi}/\tau)
\right]
\]

처럼 bottleneck shortage가 줄 때만 큰 점수를 준다. 그 \(e_{pb}\)에 앞선 \(\alpha\)-fair 또는 aging correction을 곱한다.

이는 특정 published theorem의 직접 적용이 아니라, 사용자 시스템의 “assembly requires all components simultaneously”라는 구조에서 나온 speculative transplant다. value-density의 가장 큰 오류—쓸모 있는 양을 많이 보내는 것과 **다음 batch를 실제로 여는 것**을 혼동하는 것—를 직접 공격한다.

**수치 예측:** 단독 적용 baseline 대비 **6–14%**, \(\alpha\)-fair와 결합 시 **10–18%** accrued cost 감소; B open-order tail은 절반 이상 감소.

**kill criterion:** delivered quantity 대비 batch-unlocking credit가 subsequent stoppage와 거의 관계없거나, correction을 넣은 뒤 inventory holding cost가 15% 이상 늘면 이 표현은 잘못된 것이다.

## 검증 설계, 인과 한계, 그리고 추천 정책

기존 로그만으로 강하게 말할 수 있는 것은 “어떤 plant가 feasible opportunity를 얼마나 자주 놓쳤는가”, “그때 score gap이 어떻게 변했는가”, “truck wait·open orders·component deficit이 starvation 전에 어떻게 움직였는가” 같은 **진단적 패턴**이다. 로그만으로는 “그때 B를 골랐다면 총비용이 실제로 얼마나 낮아졌는가”를 알 수 없다. 사용자 시스템은 globally coupled change가 일찍 divergence한다고 했으므로, causal claim은 paired seed full run 또는 state-restore branch가 필요하다.

모든 candidate는 먼저 29-truck 15 paired seeds에서 현재 judging contract를 그대로 적용해야 한다. 1차 목적은 accrued ledger total cost, 함께 볼 guard는 current ledger, OTIF, blocked orders, legal/rest violations다. current와 accrued가 엇갈리면 “좋아진 정책”이라고 바로 결론 내리지 말고, 동일 order cohort를 drain-to-empty시켜 두 ledger가 다시 일치하는 지점에서 확인해야 한다. 내부에서 이미 backlog-value가 drain-to-empty에서도 이겼다는 사실 때문에 이 검증은 특히 중요한 sanity check다.

또한 44 trucks를 반드시 다시 봐야 한다. 내부 예비결과에서 29→44와 backlog-value가 대체 관계가 아니라 compound 관계였으므로, fairness correction도 congestion relief와 상호작용할 수 있다. 저의 예상은 opportunity-normalized correction은 **29 trucks에서 starvation tail을 줄이는 효과가 크고, 44 trucks에서는 총비용 개선율이 줄어도 절대 비용 감소는 유지**될 가능성이 높다는 것이다. 반대로 correction이 44 trucks에서 더 강하게 이긴다면, 이는 단순 scarcity fairness가 아니라 route/assembly synchronization 문제를 해결하고 있다는 증거가 된다.

실제 구현 순서는 `log-only starvation audit → opportunity-aging switch → α-fair gradient switch → Gcμ marginal-price proxy → Whittle falsification`이 적합하다. max-min은 주 정책보다 **경보 장치**로 남기는 편이 낫다. 예컨대 “최근 400 decisions에서 B feasible-opportunity capture가 10% 미만” 같은 상태를 감지해 \(\alpha\) 또는 \(\lambda\)를 일시 상승시키는 식이다. 이 방식이면 평상시에는 비용 최적 score가 지배하고, starvation regime에서만 fairness가 개입한다.

제가 가장 추천하는 최종 형태는 순수 fairness rule이 아니라 다음의 3항 score다.

\[
\boxed{
S(b)=
S_{\text{fast-cost}}(b)
+
\lambda
\sum_p
e_{pb}
\frac{w_p}{(x_p+\epsilon)^\alpha}
+
\eta
\sum_p
\hat\mu_{pb}\tilde C'_p(z_p)
}
\]

첫 항은 현재 비용효율, 둘째는 starvation 방지 shadow price, 셋째는 backlog-value가 비싸게 계산하던 미래 한계손실의 값싼 generalized-\(c\mu\) 근사다. 중요한 것은 \(x_p\)를 raw tonnage가 아니라 **feasible effective service share**로, \(e_{pb}\)를 delivered quantity가 아니라 **bottleneck/assembly-enabling credit**으로 정의하는 것이다. 이렇게 해야 demand가 큰 plant를 “불공정하게 덜 서비스했다”고 오판하지 않고, component complementarity를 두 번 세지 않으며, impossible 또는 hopeless overdue work를 추격하지 않는다.

이 보고서에서 가장 강하게 주장할 부분은 하나다. **A와 B를 공평하게 만들려고 하지 말고, starvation이 비용을 왜곡하는 순간에만 공정성의 marginal price를 넣어라.** published theory가 지지하는 것은 equal service가 아니다. proportional/\(\alpha\)-fairness는 underservice에 exploding marginal utility를 주고, generalized \(c\mu\)는 marginal cost와 productivity를 곱하며, Whittle은 resource shadow price를 index화한다. 세 전통의 공통분모는 “정적인 priority”가 아니라 **상태에 따라 변하는 shadow price**다. TAKT의 다음 도약은 그 shadow price를 backlog-value의 4–51분짜리 lookahead 대신 수 밀리초짜리 plant state로 압축하는 데 있을 가능성이 가장 높다. ([출처 1](https://sites.ecse.rpi.edu/~koushik/shivkuma-teaching/sp2001/readings/mo-walrand.pdf#page=1) · [출처 2](https://stolyar.ise.illinois.edu/sbr_or.pdf#page=1) · [출처 3](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/restless-bandits-activity-allocation-in-a-changing-world/DDEB5E22AFFEFF50AA97ADC96B71AE35))

## 한계와 1차 문헌

이 분석은 사용자가 제공한 2026-11-28 내부 브리프와 요약 측정치를 **provisional internal evidence**로 취급했다. raw event log, candidate list, dispatcher code, route feasibility traces를 직접 검사하지 않았으므로 A/B starvation의 미시적 인과경로, 정확한 score 단위, candidate-feasibility 기록 여부는 확인하지 못했다. 위의 퍼센트 예측은 모두 실험 우선순위를 정하기 위한 사전추정이며 관측된 증거가 아니다. 또한 generalized \(c\mu\)의 정리는 single/flexible-server queue, heavy traffic, 특정 cost regularity 등의 가정을 두며 TAKT의 multi-stop routing·BOM complementarity·EU driver-rest constraints에 그대로 적용되지 않는다. ([출처 1](https://stolyar.ise.illinois.edu/sbr_or.pdf#page=1) · [출처 2](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf#page=2) · [출처 3](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf?utm_source=chatgpt.com#page=2))

주요 1차 문헌은 다음과 같다.

- Kelly, Maulloo & Tan, *Rate control in communication networks: shadow prices, proportional fairness and stability* (1998): [Cambridge Statistical Laboratory](https://www.statslab.cam.ac.uk/~fpk1/rate.html). proportional fairness와 shadow-price network optimization의 출발점이다. ([출처 1](https://www.statslab.cam.ac.uk/~fpk1/rate.html) · [출처 2](https://www.statslab.cam.ac.uk/~fpk1/rate.html?utm_source=chatgpt.com))
- Mo & Walrand, *Fair End-to-End Window-Based Congestion Control* (2000), DOI [10.1109/90.879343](https://doi.org/10.1109/90.879343). \((p,\alpha)\)-fairness와 \(\alpha=1\) proportional fairness, \(\alpha\to\infty\) max-min 관계를 명시한다. ([출처 1](https://ieeexplore.ieee.org/document/879343/) · [출처 2](https://ieeexplore.ieee.org/document/879343/?utm_source=chatgpt.com) · [출처 3](https://sites.ecse.rpi.edu/~koushik/shivkuma-teaching/sp2001/readings/mo-walrand.pdf#page=1))
- Kleinrock, *A Delay Dependent Queue Discipline* (1964), DOI [10.1002/nav.3800110306](https://doi.org/10.1002/nav.3800110306). waiting-time accumulating priority의 고전적 출발점이다. ([출처 1](https://ideas.repec.org/a/wly/navlog/v11y1964i3-4p329-341.html))
- Buyukkoc, Varaiya & Walrand, *The cμ Rule Revisited* (1985), DOI [10.2307/1427064](https://doi.org/10.2307/1427064). 특정 multiclass queue 조건에서 \(c\mu\) 규칙의 최적성을 보인다. ([출처 1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4208A5791793438658BF774D4D9DF013/S0001867800014774a.pdf/the-c-rule-revisited.pdf#page=1))
- Van Mieghem, *Dynamic Scheduling with Convex Delay Costs: The Generalized cμ Rule* (1995): [Northwestern PDF](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf). convex delay marginal cost와 서비스율의 곱을 사용하는 핵심 정리다. ([출처 1](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf) · [출처 2](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf#page=2) · [출처 3](https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/gcmu_aap1995.pdf?utm_source=chatgpt.com#page=2))
- Mandelbaum & Stolyar, *Scheduling Flexible Servers with Convex Delay Costs: Heavy-Traffic Optimality of the Generalized cμ-Rule* (2004), DOI [10.1287/opre.1040.0152](https://doi.org/10.1287/opre.1040.0152). flexible servers에서 \(C'_i(Q_i)\mu_{ij}\) 및 \(C'_i(D_i)\mu_{ij}\) 구조를 확장한다. ([출처 1](https://pubsonline.informs.org/doi/10.1287/opre.1040.0152) · [출처 2](https://pubsonline.informs.org/doi/10.1287/opre.1040.0152?utm_source=chatgpt.com) · [출처 3](https://stolyar.ise.illinois.edu/sbr_or.pdf#page=1))
- Whittle, *Restless Bandits: Activity Allocation in a Changing World* (1988), DOI [10.2307/3214163](https://doi.org/10.2307/3214163). passivity subsidy와 restless-bandit index의 원전이다. ([출처 1](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/restless-bandits-activity-allocation-in-a-changing-world/DDEB5E22AFFEFF50AA97ADC96B71AE35))
- Weber & Weiss, *On an Index Policy for Restless Bandits* (1990): [Cambridge PDF](https://www.statslab.cam.ac.uk/~rrw1/publications/Weber%20-%20Weiss%201990%20On%20an%20index%20policy%20for%20restless%20bandits.pdf). indexability만으로 충분하지 않으며 index policy의 asymptotic optimality에 추가 안정성 조건이 필요하고 반례도 존재함을 보여준다. ([출처 1](https://www.statslab.cam.ac.uk/~rrw1/publications/Weber%20-%20Weiss%201990%20On%20an%20index%20policy%20for%20restless%20bandits.pdf) · [출처 2](https://www.statslab.cam.ac.uk/~rrw1/publications/Weber%20-%20Weiss%201990%20On%20an%20index%20policy%20for%20restless%20bandits.pdf#page=6))
