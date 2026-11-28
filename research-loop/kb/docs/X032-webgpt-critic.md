---
id: X032-webgpt-critic
question_id: X032
domain: simulation-evaluation
source: webgpt-critic
title: 희귀 연쇄 정지의 확률 추정
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #9 — 평균 비용이 좋아도 드물게 발생하는 대규모 정지 위험을 놓치지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X032 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X032 비판 보고서 — 유한 시간 연쇄 품절 확률의 과소평가와 가속 추정의 실패 조건

조사일: 2026-11-28. Deep Research 미사용. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md 를 GitHub master에서 직접 읽었다(blob 37dd1043b456440e0ea57a067c62a71953b82429). 일반 조사에서 이미 다룬 지지집합 누락 및 직렬 4단계 모형을 반복하는 대신, 완전 지지집합에서도 실패하는 IS, 숨은 상태를 잃은 분할, 의존성 오지정, 규모 증가 시 성능 역전과 신뢰구간의 실패를 중점 조사한다. 기본 식은 반례에 필요한 범위에서만 제시한다.

## 0. 핵심 결론

- [확립] 수학적으로 불편이고 유한 분산이며 실패 영역 전체에 양의 제안 확률이 있어도 실용적인 예산에서 거의 모든 추정값이 참값보다 작을 수 있다. Chatterjee & Diaconis (2018), Annals of Applied Probability 28(2), 1099–1135, https://doi.org/10.1214/17-AAP1326 ; Botev et al. (2016), ACM TOMACS 26(2), https://doi.org/10.1145/2775106 .
- [확립, 특정 모형] 고장률이 낮고 복구가 빠른 경우 중간 레벨을 둔 상태 분할 자체가 효과적이지 않을 수 있다. L’Ecuyer, Demers & Tuffin (2006), Winter Simulation Conference, Example 4, https://www.informs-sim.org/wsc06papers/014.pdf .
- [쟁점] 적중률, 경험 표준오차, ESS, 두 가속법의 일치를 각각 안전 인증으로 쓰면 안 된다. 미관측 경로 또는 공통 모형 오류를 드러내지 못할 수 있다. https://arxiv.org/pdf/1511.01437 ; https://www.jmlr.org/papers/v25/19-556.html ; https://iandobson.ece.iastate.edu/PAPERS/cfwgPS16.pdf .
- [자체 실험] 신규 2단계 망에서 숨은 공통 상태를 복제할 때 잃으면 참확률 0.000100098 대신 이론적으로 0.00000415404를 추정한다(95.85% 과소). 독립 평가 500회에서 잘못된 분할의 명목 95% 구간 포함률은 0%였다. 별도 모형에서 모든 실패 경로에 양의 확률을 주되 사건과 무관한 64개 입력을 가속한 IS는 포함률 14.8%, 상한 과소율 85.2%였다. §5–6에 수식, 전체 코드, 실제 실행 결과가 있다. 외부 공장 실측치나 논문 재현 결과가 아니다.
- [제안] 사건·기간·모집단을 먼저 고정하고 조건부 상태·확률비의 정확성을 검증한다. 다음으로 정확 소형망에서 구조적 편향과 과소 상한을 거부하고, 독립 보류 대형판에서 가속 여부를 판정한다. 실제 운영 자료로 모델을 타당화하지 못했으면 시뮬레이터 모형 내 확률만 보고한다.

증거 구분: [확립] 명시된 가정하의 정리·확인한 연구 결과; [관행] 사용되는 방식이나 일반 보증은 없음; [쟁점] 적용 조건·진단 한계·일반화; [제안] 프로젝트에 권하는 미승인 규칙; [자체 유도/실험] 명시한 가상 모형의 검산 또는 실행. not found는 이번 조사에서 확인하지 못했다는 뜻이며 부존재의 증명이 아니다.

### 0.1 지정 시드 및 접근 상태

| 문헌 | 확인 내용 | 접근 |
|---|---|---|
| Yuan-Lu Bai, Zhi-Yuan Huang, Henry Lam, Ding Zhao (2025), Black-Box Rare-Event Simulation for Safety Testing of AI Agents: An Overview, Journal of the Operations Research Society of China 13(3), 750–774 | 블랙박스 과소평가, 적응형 추정, 신뢰구간 제약에 관한 리뷰. https://www.jorsc.shu.edu.cn/EN/Y2025/V13/I3/750 ; https://doi.org/10.1007/s40305-025-00585-0 | 출판사 초록·참고문헌 확인. 전문 not found. 초록 이상의 수치 인용 없음. |
| James L. Beck, Konstantin M. Zuev (2015 저자 공개본), Rare-Event Simulation, Handbook of Uncertainty Quantification, Springer | §1 최초도달, 입력과 모형 불확실성의 구별 및 MC/IS/분할. https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; https://doi.org/10.1007/978-3-319-11259-6_24-1 | PDF 텍스트 확인. 기존 보고서의 Table 1은 재인용하지 않음. |

신규 중심 출처는 Chatterjee & Diaconis, Botev et al., Dobson & Newman, IEEE PES Working Group, Reijsbergen et al., Vehtari et al., Budde et al., Waudby-Smith & Ramdas이다. 아래 각 절에 서지와 URL을 붙인다.

## 1. 잘못 정의한 확률은 가속법으로 고칠 수 없다

### 1.1 희귀 기준, 기간, 사건, 시작 분포

[내부 전제] 00-PROJECT-BRIEF.md(2026-11-28, 내부 잠정 설명, 공개 URL not found)에 따르면 EU-LEIPZIG 판은 24,780틱, 30초/틱, 약 8.604일이며 BOM AND 제약 및 상태 저장·복원 기반이 있다. 실제 코드의 조건부 분기 정확성이나 원래 운용 분포를 이 조사에서 감사한 것은 아니다.

[제안] 기존 보고서의 기간 최초 도달 연쇄사건을 유지한다.

$$
p_{\pi,b}(T;\mu)=P_{\mu,P_b,\pi}(\tau_A\le T),\qquad
\tau_A=\inf\{t:\mathcal C(X_{0:t})=1\}.
$$

π: 정책, b: 판, T: 종료 틱, μ: 초기 상태 분포, P_b: 외생 입력·전이 확률법칙, C: 사전 고정한 연쇄 품절 판정 함수, τ_A: 최초 도달 틱, p: 전체 독립 경로 대비 사건 확률(무차원). 시작 시 이미 실패한 상태, 종료 틱 동점, 수요 없는 재고 0, 정비에 의한 정상 정지를 구별한다. 최초도달 개념 근거: Beck & Zuev (2015), §1, https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

희귀성의 예시 기준 10^-3은 이 자료의 규모 예시이며 강제 산업 표준이 아니다. [제안] 물리적 심각도 임계(예: 연결된 2개 이상의 생산 노드, 전파 깊이 1 이상, 노드별 누적 10분 이상 수요 대비 부족 정지)와 확률에 관한 가속 검토 플래그를 별개로 관리한다. 제시한 물리 임계는 가상 예시로 실제 승인값 not found.

[자체 유도] A를 관측 중 어느 시점에서든 연쇄가 발생하는 사건, B를 종료 시점에만 연쇄 상태인 사건이라 하면 B⊆A이다. 종료 시점의 플래그만 쓰면 P(A)-P(B)=P(A∖B), 즉 발생 후 복구된 경로만큼 과소평가한다. 고정 시작 상태의 8.604일 확률과 실제 운영 중 임의 시점에서 시작하는 기간 확률도 다르다. 독립적인 동일 초기분포 기간이라는 가정 없이는 기간값을 연간화하지 않는다.

Dobson, Ian & Newman, David E. (2017), Cascading blackout overall structure and some implications for sampling and mitigation, International Journal of Electrical Power & Energy Systems 86, 29–32, §3.1. 저자는 전력망의 초기 상태와 촉발 사건을 공동 표본추출하고 이후 전파의 불확실성을 고려할 필요성을 지적한다. 특정 사고의 재현은 빈도를 추정하는 표본이 아니다. https://iandobson.ece.iastate.edu/PAPERS/dobsonEPES17.pdf ; https://doi.org/10.1016/j.ijepes.2016.09.006 . 물류에 직접 검증된 메커니즘은 아니지만 초기 재고, 차량 위치, 도크 잔여 작업, 공통 교통 상태, 촉발 사건을 결합해야 한다는 경고로 적합하다.

### 1.2 주변 고장률을 알아도 연쇄 위험을 식별할 수 없다

[자체 유도] 두 공급 경로 각각의 기간 실패 사건 F1,F2, 한쪽만 살아도 조립 가능할 때 A=F1∩F2. 두 경로의 주변 실패확률 u=v=0.01만 알려져 있으면 사건 포함관계와 합집합 확률에서

$$
\max(0,u+v-1)\le P(A)\le \min(u,v)
$$

를 얻는다. 독립일 때 0.0001, 완전 공통원인이면 0.01, 서로 배타이면 0이다. 똑같은 주변율이 독립 가정의 값보다 100배 큰 위험 또는 0을 허용한다. 실제 TAKT 상관계수 not found.

Botev, Zdravko I.; L’Ecuyer, Pierre; Simard, Richard; Tuffin, Bruno (2016), Static Network Reliability Estimation under the Marshall-Olkin Copula, ACM Transactions on Modeling and Computer Simulation 26(2), https://doi.org/10.1145/2775106 ; 기술보고 https://www.gerad.ca/en/papers/G-2015-12 ; 저자 전문 https://www.iro.umontreal.ca/~lecuyer/myftp/papers/split-static-mo.pdf . 복수 링크를 함께 고장내는 지수시간 충격으로 정적 의존망을 모델링했다. 자동차 물류의 공동분포를 경험적으로 검증한 자료는 아니다.

[자체 유도] 원인 과표집으로 정책의 결론도 역전된다. H를 공통 충격 원인 층, θ=P_deploy(H), pπ=(1−θ)pπ,0+θpπ,1로 두고 다음 가상 값을 구성한다.

| 정책 | 정상층 위험 | H층 위험 | 균등 주입 θ=0.5 | 실제 혼합을 θ=0.001로 가정 |
|---|---:|---:|---:|---:|
| 기준 | 0.0001 | 0.02 | 0.01005 | 0.0001199 |
| 후보 | 0.0002 | 0.01 | 0.00510 | 0.0002098 |

위험 차이 Δ=0.0001−0.0101θ; 역전점 θ≈0.009901. 균등 과표집은 개선이라고 판단하지만 H가 드물면 후보가 더 나쁘다. 배치 비중을 모르면 각 조건부 결과와 가상 θ에 따른 부호 민감도만 제공한다. 실제 운영 확률 not found. 공동 초기 상태 및 촉발 위험의 중요성: https://iandobson.ece.iastate.edu/PAPERS/dobsonEPES17.pdf .

### 1.3 안내 정보의 부작용

[제안] 지도 점수 ξ_t는 현재까지의 정보 H_t(재고 여유, 다음 보충까지 시간, 도크 혼잡, 수리 잔여시간, BOM 부족 노드, 남은 관측시간 등)로 정의하며 실제 사건 판정 C와 별개로 잠근다. 이상적 시간 의존 committor:

$$
h_t(x)=P(\tau_A\le T\mid X_t=x,\tau_A>t).
$$

X_t가 Markov 충분 상태라는 가정 필요. 같은 재고 수량이라도 시작 시점과 종료 직전의 남은 시간이 달라 위험이 같지 않다. 미래를 미리 샘플링하고 살아남은 경로만 사후 선택하는 경우에는 별도 추정량 정당화가 필요하다. 이미 예약된 수리·도착시간은 현재 정보이므로 보존한다. Budde et al. (2020), International Journal on Software Tools for Technology Transfer 22, 759–780, §3, https://link.springer.com/article/10.1007/s10009-020-00563-2 : importance function 및 레벨 선택에 따라 분할 성능이 달라짐을 논의한다. TAKT 점수의 실제 효율 증거 not found.

## 2. IS: 불편성, 지지집합, 유한 분산은 충분 조건이 아니다

### 2.1 확률비 및 실제 분산

[확립] f,q는 같은 측도의 원래/제안 전체 경로 밀도 또는 질량함수, Y=1_A라 하자.

$$
W=f/q,\quad Z=WY,\quad \widehat p_{\rm IS}=\frac1n\sum_i Z_i,
\qquad E_QZ=p,\quad
V_{\rm IS}=(E_QZ^2-p^2)/n.
$$

n: 독립 경로 개수, W,Z,p: 무차원. 실패영역에서 P가 Q에 대해 절대연속이고 정확한 비율일 때 불편, 분산식에는 독립성과 유한 2차 모멘트가 필요하다. MC는 V_MC=p(1−p)/n이므로 IS의 분산 감소는 E_Q Z²<p일 때만 성립한다. Q(A)>P(A)는 이 조건을 보장하지 않는다. Chatterjee, Sourav & Diaconis, Persi (2018), The sample size required in importance sampling, Annals of Applied Probability 28(2), 1099–1135, 식 (1.2), https://arxiv.org/pdf/1511.01437 ; https://doi.org/10.1214/17-AAP1326 .

동적 경로에서 정확한 조건부 비율은

$$
W_T=\frac{f_0(X_0)}{q_0(X_0)}
\prod_{t=1}^T\frac{f_t(U_t\mid\mathcal H_{t-1})}{q_t(U_t\mid\mathcal H_{t-1})}.
$$

공통 날씨·교통·수리 상태를 변경했다면 주변분포 비율의 단순 곱으로 대체할 수 없다. 난수 이벤트가 발생하지 않은 항도 포함한다. 예를 들어 연속시간 점과정의 조건부 intensity λ_t와 ν_t가 원래와 변경 발생률일 때, 정확한 조건부 발생/생존 밀도를 나누면

$$
\log W=\sum_{j:t_j\le T}\log(\lambda_{t_j}/\nu_{t_j})-\int_0^T(\lambda_t-\nu_t)\,dt.
$$

t_j,T는 같은 시간 단위, λ,ν는 1/시간, 로그와 적분은 무차원. 조건부 intensity와 절대연속성이 전제다. 이산 틱에서는 Bernoulli 발생/미발생 비율을 쓴다. 미발생 생존항을 빠뜨리면 다른 확률법칙을 적분한다. 동적 IS 근거: Blanchet & Lam (2012), Surveys in Operations Research and Management Science 17(1), 38–59, https://doi.org/10.1016/j.sorms.2011.09.002 .

### 2.2 표본수 절벽

[확립] Chatterjee & Diaconis (2018), 위 논문 Theorem 1.3 및 §2. 실패 조건부 분포 P_A(B)=P(A∩B)/p, 밀도비 ρ_A=dP_A/dQ=Z/p라 두면

$$
L_A=D_{\rm KL}(P_A\|Q)=E_{P_A}[\log\rho_A].
$$

L_A는 자연로그 단위(nat)의 무차원 거리. 정리는 n=exp(L_A±s) 근방에서 log ρ_A의 집중 정도에 따라 상대 오차 상·하계를 제시한다. 즉 필요한 로그 표본수의 전환 규모가 L_A이며, 변동 항이 필요하고 exp(L_A)만으로 충분하다는 무조건 정리가 아니다. 실패 조건부 분포를 모르면 L_A도 알기 어렵다. §2의 핵심은 경험 분산이 작다는 사실이 수렴을 보장하지 않는다는 점이다. https://arxiv.org/pdf/1511.01437 .

Agapiou, Sergios; Papaspiliopoulos, Omiros; Sanz-Alonso, Daniel; Stuart, Andrew M. (2017), Importance Sampling: Intrinsic Dimension and Computational Cost, Statistical Science 32(3), 405–431, 또한 목표-제안 불일치와 계산 비용의 관계를 분석한다. https://arxiv.org/abs/1511.06196 ; https://doi.org/10.1214/17-STS611 . 주 적용은 역문제/필터링이다. [제안] 관련 없는 외생 난수까지 가속하면 전체 경로 비율의 불필요한 변동을 만든다. §6에서 검증한다.

### 2.3 높은 ESS와 충분 지지집합에도 실패하는 정확 반례

[관행] 가중치 집중도 ESS_W=(ΣW_i)^2/ΣW_i², 사건 기여 집중도 ESS_A=(ΣZ_i)^2/ΣZ_i², 최대 기여율 m_A=max Z_i/ΣZ_i. 무차원, ESS는 개수에 대응하는 진단, 분모 0이면 미정의. Elvira, Martino & Robert (2022), International Statistical Review 90(3), 525–550, https://doi.org/10.1111/insr.12500 은 일반 ESS 근사의 가정을 검토한다. 사건 ESS는 집중도 식을 적용한 진단으로 독립 표본수 그 자체가 아니다.

[자체 유도] 세 범주의 정확한 분포:

| 범주 | 원래 P | 제안 Q |
|---|---:|---:|
| 알려진 실패 A1 | 0.00005 | 0.5 |
| 별도 실패 A2 | 0.00005 | 10^-8 |
| 정상 | 0.9999 | 0.49999999 |

p=0.0001, Z(A1)=0.0001, Z(A2)=5000, 정상 Z=0. n=10000에서 A2를 한 번도 보지 못할 확률은 (1−10^-8)^10000≈0.999900. 그런 조건에서 적중과 ESS_A는 각각 약 5000이지만 추정값은 약 0.00005, 경험 SE는 약 5×10^-7이다. 실제 위험은 그 좁은 구간 밖에 있다. 정확 E_Q Z²=0.5×10^-8+10^-8×5000²≈0.25로, 실제 분산은 같은 n MC 대비 약 2500배. 불편이고 모든 지지집합이 충분해도 그렇다. 기존 보고서의 q=0 반례와 다르다. Chatterjee & Diaconis §2의 문제를 구현한 자체 분포, https://arxiv.org/pdf/1511.01437 .

[쟁점] Vehtari, Aki; Simpson, Daniel; Gelman, Andrew; Yao, Yuling; Gabry, Jonah (2024), Pareto Smoothed Importance Sampling, Journal of Machine Learning Research 25(72), 1–58, §3 및 Algorithm 1. 관측된 중요도 꼬리 형상 k̂에 대해 S개의 표본이면 min(1−1/log10(S),0.7)이라는 경고 기준을 제시한다. 주로 PSIS의 MCSE와 안정성에 대한 조건부 진단이며 미관측 모드까지 인증하는 정리가 아니다. PSIS는 큰 가중치를 변형하므로 원래 불편 IS와 다른 추정기이다. https://www.jmlr.org/papers/v25/19-556.html ; https://www.jmlr.org/papers/volume25/19-556/19-556.pdf ; 공식 코드 https://github.com/avehtari/psis . 위 이산 반례에서 A2가 관측되지 않았다면 꼬리 적합에 사용할 자료도 없다. [제안] ESS와 k̂를 경보용으로만 쓰고 보정된 점추정은 원래 가중 추정과 분리한다. 이 물류 문제의 보편 합격선 not found.

## 3. 분할과 부분집합의 반대 조건

### 3.1 복구가 빠르고 희귀 전이가 급격하면 분할이 무력하다

L’Ecuyer, Pierre; Demers, Valérie; Tuffin, Bruno (2006), Splitting for Rare-Event Simulation, Winter Simulation Conference, 137–148, Example 4. 매우 높은 신뢰도와 빠른 수리를 가진 다부품 시스템에서 다음 고장 상태로 도달할 조건부 확률이 낮아 상태 기반 분할을 효율적으로 설계하기 어려운 경우를 설명한다. 반면 다른 예제(ℓ=6)에서는 truncation/resplit의 계산비 정규화 분산 개선이 약 8–10배였다. 이는 특정 분할 변형 간 비교이지 모든 MC나 자동차 물류에 대한 보장이 아니다. https://www.informs-sim.org/wsc06papers/014.pdf ; https://doi.org/10.1109/WSC.2006.323046 .

[자체 유도] 첫 관문 통과확률 a, 다음 독립 전이 확률 b인 2단계 망에서 분기수 r, 독립 뿌리 n0, 뿌리 기여 Z_i=I_i B_i/r (I_i~Bernoulli(a), B_i|I_i=1~Binomial(r,b)).

$$
p=ab,\qquad V(\widehat p_{\rm split})=
\frac{a b(1-b)/r+a(1-a)b^2}{n_0}.
$$

분기수 r이 무한이어도 뿌리간 분산항은 없어지지 않는다. 첫 관문을 하나도 통과하지 못할 확률 (1−a)^n0도 변하지 않는다. [제안] 처음부터 급격한 공통 충격이나 짧은 잔여 시간에 실패하는 경로를 분할 레벨로 무리하게 설명하지 말고 원인별 층화 또는 IS를 검토한다.

### 3.2 분할 추정과 계보 의존

[확립, 조건부] 적절한 fixed-effort 순차 분할에서 각 레벨의 시작 N_j, 성공 K_j라면

$$
\widehat p_{\rm FE}=\prod_{j=1}^m K_j/N_j.
$$

고정 분기수 r_j인 방식에서 독립 뿌리 i의 자손 집합 L_i에 대해

$$
Z_i=\sum_{v\in\mathcal L_i}\mathbf1_A(v)
  \prod_{j\in{\rm branch}(v)}r_j^{-1},\qquad
\widehat p=\frac1{n_0}\sum_i Z_i.
$$

m: 레벨 수, n0: 독립 뿌리 수, Z_i: 무차원 뿌리 기여. 정확한 최초통과 상태, 원래 조건부 미래, 무편향 재표집, 올바른 중첩 사건 및 소멸시 0이 전제다. L’Ecuyer et al. (2006) 위 URL; Bréhier, Gazeau, Goudenège, Lelièvre & Rousset (2016), Annals of Applied Probability 26(6), 3559–3601, https://arxiv.org/pdf/1505.02674 ; https://doi.org/10.1214/16-AAP1185 . 이산시간 동점과 도약의 정리는 해당 알고리즘 조건을 지킬 때만 유효하다.

[자체 유도] 균형 군집 r에서 자손 동일 주변분산 σ² 및 동일 상관 ρ, 뿌리간 독립일 때 자손 평균 분산은 σ²[1+(r−1)ρ]/(n0r), 따라서 이 제한된 모형의 ESS_cluster=n0r/[1+(r−1)ρ]. r=100, ρ=1이면 자손 100개가 독립 정보 하나에 불과하다. 실제 분할 계보의 임의 ESS 정리가 아니다. fixed-effort처럼 뿌리가 섞이면 전체 독립 실행으로 불확실성을 평가한다. Reijsbergen, de Boer & Scheinhardt (2016), ISoLA 2016, LNCS 9952, 16–26, §1–2, https://www.pure.ed.ac.uk/ws/files/26657018/isola.pdf 는 분할 기여가 Bernoulli가 아님을 지적한다.

### 3.3 Subset Simulation의 끊어진 조건부 영역

[확립] SuS는 MCMC로 중첩 사건 내의 조건부 분포를 샘플링한다. Au & Beck (2001), Probabilistic Engineering Mechanics 16(4), 263–277, https://doi.org/10.1016/S0266-8920(01)00019-4 . Papaioannou, Betz, Zwirglmaier & Straub (2015), MCMC algorithms for Subset Simulation, Probabilistic Engineering Mechanics 41, 89–103, https://doi.org/10.1016/j.probengmech.2015.06.006 : 커널 및 적응 스케일의 비교를 출판사 초록에서 확인. 전문 수치 not found.

[자체 유도] 00,01,10,11이 각각 확률 1/4이고 중간 집합 B={00,11}, 최종 실패 A={11}. P(B)=1/2, P(A|B)=1/2, p=1/4. 한 번에 비트 하나만 바꾸고 B 밖의 제안을 거절하는 커널은 00과 11 사이의 이동이 불가능하다. 모든 초기 체인이 00인 조건에서는 아무리 길게 실행해도 최종 추정은 0이다. SuS 전체 알고리즘의 무조건 편향을 주장하는 예가 아니라 초기 모드 누락과 조건부 커널 비가약성의 결합을 보여준다. 블록 이동이나 독립 제안과 정확한 수락비가 필요한 이유다.

[관행] 정상 MCMC 평균의 ESS≈N/(1+2Σ_ℓ ρ_ℓ), N은 체인 표본 수, ρ_ℓ는 관측량 지연 자기상관; 정상성, 유한 자기상관합 필요. 한 모드에서 관측량이 상수라면 이 진단이 미정의이거나 오도한다. [제안] 커널 연결성, 두 방향 모드 이동, 초기화, 독립 반복 및 정확 기준을 검증한다. TAKT에 맞는 혼합 이산/연속 커널 not found.

## 4. 발표된 실패, 음의 결과 및 조건부 성공

### 4.1 정적 의존 망에서 규모가 커질 때 추정 결과의 붕괴

Botev, L’Ecuyer, Simard & Tuffin (2016), ACM TOMACS 26(2), 정식 DOI https://doi.org/10.1145/2775106 ; 저자 공개판 https://www.iro.umontreal.ca/~lecuyer/myftp/papers/split-static-mo.pdf ; GERAD 기술보고 https://www.gerad.ca/en/papers/G-2015-12 .

[확립, 특정 모형] PMC(permutation Monte Carlo)와 turnip은 망 고정·개별 고장확률 감소의 점근축에서 bounded relative error 정리가 있으나 GS(generalized splitting)는 동일 성질을 보장받지 못한다. 그러나 충격 수와 망 크기를 늘릴 때 수치 순위가 바뀐다. 저자 공개판 Tables III–V 중 일부. λ: 논문의 충격률 모수, n: 논문 독립 추정량 반복 수, RE: 추정 상대 표준오차(무차원).

| 망 | λ | n | PMC 추정값 (RE) | GS 추정값 (RE) |
|---|---:|---:|---:|---:|
| 3개 병렬 dodecahedron | 0.1 | 10^6 | 1.79e-5 (0.056) | 1.79e-5 (0.0056) |
| 같은 망 | 0.001 | 10^6 | 1.84e-35 (0.50) | 4.13e-24 (0.013) |
| 20×20 격자 | 1e-5 | 10^5 | 6.67e-10 (1.0) | 8.46e-10 (0.025) |
| 40×40 격자 | 1e-5 | 10^4 | 6.1e-27 (1.0) | 7.98e-10 (0.076) |

출처: 위 저자 PDF Tables III–V 및 §§8.2–8.4. 첫 행의 평균은 같고 추정 RE 비가 10이므로 같은 반복수 기준 추정 분산비 약 100(자체 계산, 동일 시간 아님). 정확한 대형 망 값은 not found. 저자는 대형 사례의 중요한 충격 순열 미관측을 지적한다. 30노드 완전 그래프에서는 10^5에서 10^7로 일부 실험을 늘리고도 PMC 계열 결과가 불안정했다고 보고한다(§8.4). 이는 동일 연구의 반복 증대 실패이며 독립 외부팀 replication failure라고 부르지 않는다.

[반대 조건] 고정 토폴로지에서 희귀성만 증가시키는 정리로 공장·품목·트럭·공통 충격 수가 모두 증가하는 경우를 인증하지 않는다. 위 모형은 정적 연결성이지 수리·재고·트럭 배차가 있는 유한 DES는 아니다.

### 4.2 시뮬레이션 도구 간에도 순위가 역전된다

Carlos E. Budde, Pedro R. D’Argenio, Arnd Hartmanns, Sean Sedwards (2020), An efficient statistical model checker for nondeterminism and rare events, International Journal on Software Tools for Technology Transfer 22, 759–780, §7.2. https://link.springer.com/article/10.1007/s10009-020-00563-2 .

[확립, 해당 비교] Fig와 modes를 breakdown, database, oilpipes, open-closed, tandem 모형군에서 비교. 설정마다 5회, 각 10분을 사용하고 적어도 한 반복에서 0 아닌 추정치를 못 얻은 경우를 timeout으로 분류했다. 대체로 Fig가 breakdown을 제외한 모형에서 더 좁은 구간을 냈으나 modes의 4-thread fixed effort가 oilpipes/database 일부에서 더 좋았다. 절대 구간폭을 성능 척도로 사용한 것이 모든 설정의 명목 포함률을 보장한 것은 아니다. TAKT 동일시간 성능·모형별 정확 포함률 not found. [제안] 시간 초과, 0 적중, 소멸을 삭제하지 않고 레벨/제안 학습, 복원 및 본 평가 시간을 모두 기록한다.

### 4.3 블랙박스 통계 검정의 제약

Daniël Reijsbergen, Pieter-Tjerk de Boer, Werner Scheinhardt (2016), Hypothesis testing for rare-event simulation: limitations and possibilities, ISoLA, LNCS 9952, 16–26, https://doi.org/10.1007/978-3-319-47166-2_2 ; https://www.pure.ed.ac.uk/ws/files/26657018/isola.pdf .

[확립, 제한] IS와 분할의 기여는 0/1 이항 결과가 아니므로 이항 검정을 일반화할 수 없다. 저자는 특정 모델의 유계 likelihood ratio 또는 분산을 잘 추정할 수 있다는 가정 아래의 정규 근사 검정 등을 논의했다.

[자체 유도] Z가 0 또는 M이고 P(Z=M)=p/M이면 E Z=p, n개에서 전부 0일 확률 (1−p/M)^n. 큰 M을 허용하면 거의 1이다. 즉 가중치 상계나 꼬리 조건이 없는 상황에서 0 기여만으로 유용한 범용 상한을 도출할 수 없다. [제안] 원래 법칙 P의 독립 실행만 제공하는 블랙박스라면 MC 이항 구간을 사용하고 자료 부족이면 불확정으로 기록. 비율을 알 수 없는 적대적 테스트는 원인 탐색으로만 분류한다.

## 5. 신규 정확 소형망 A — 숨은 공통 상태를 잃은 분할

[자체 구성/실행] 공급자→부품공장→조립의 추상 2단계 전파, T=2 추상 전이(30초 틱과 다름). 지속적 잠재 상태 H가 날씨/교통 혼잡을 흉내 낸다.

- P(H=1)=0.02, P(H=0)=0.98.
- 첫 전파 I1 성공확률은 H=1이면 0.5, H=0이면 0.01.
- 첫 전파 후 I2의 성공확률은 H=1이면 0.01, H=0이면 0.00001.
- A={I1=I2=1}. H가 주어지면 위 전이법칙에 따라 생성한다.

$$
p=0.02\cdot0.5\cdot0.01+0.98\cdot0.01\cdot0.00001=0.000100098.
$$

P(I1=1)=0.0198, Bayes로 P(H=1|I1=1)=0.01/0.0198≈0.50505. 그런데 첫 관문에서 물리 상태만 복제하고 H를 초기분포로 다시 추첨하면

$$
p_{\rm wrong}=0.0198(0.02\cdot0.01+0.98\cdot0.00001)
=0.00000415404.
$$

이론적 과소평가 약 95.85%. 반복 수 증가로 해결되지 않는다. 복원은 잠재 상태를 저장하거나 올바른 posterior를 생성해야 한다. 예정 수리완료·도착, 운전자 휴식 잔여, 정책 기억, 공통 날씨의 누락 여부를 동일 원리로 시험한다(실제 엔진 누락 증거 not found). 관련 이론: https://iandobson.ece.iastate.edu/PAPERS/dobsonEPES17.pdf ; https://www.informs-sim.org/wsc06papers/014.pdf .

### 5.1 실제 수치 실험

R=500 독립 외부 반복. MC: 반복당 n=8000; fixed-branch split: n0=5000, 첫 관문 통과 시 r=32. MC 평균 명목 전이비 8000(1+0.0198)=8158.4, split 5000(1+32×0.0198)=8168. IS: n=5000, Q(H=1)=0.5, 양쪽에서 Q(I1=1)=0.5, Q(I2=1)=0.1. 논리적 조기종료 기준 평균 7500 전이; 실패 기여는 H=1에서 0.004, H=0에서 0.00000392. 벡터화 코드에서는 일부 미사용 난수도 뽑으므로 명목 전이비와 실제 벽시계 비용은 다르다.

MC 구간은 고정 n Clopper–Pearson 양측 95%, IS/split은 독립 경로 또는 뿌리 기여의 Wald 95%(정확성을 가정하지 않고 실험). RB=(평균 추정/p)−1, SD는 R−1 분모의 외부 반복간 표준편차, coverage=Σ1(L≤p≤U)/R, under=Σ1(U<p)/R, zero=Σ1(추정=0)/R. 참확률과 반복 수가 고정된 시험이다.

| 방식 | 평균 추정 | RB | SD | 포함률 | 상한 과소율 | 0 추정률 |
|---|---:|---:|---:|---:|---:|---:|
| MC | 0.0001015 | +1.40% | 0.00011390 | 99.2% | 0% | 44.6% |
| 올바른 분할 | 0.000100575 | +0.48% | 0.000028686 | 93.6% | 5.4% | 0% |
| H 재추첨 오류 분할 | 0.0000046125 | −95.39% | 0.000005488 | 0% | 100% | 49.4% |
| 올바른 IS | 0.0000997569 | −0.34% | 0.000008896 | 94.8% | 3.0% | 0% |

[자체 계산] 잘못된 분할의 SD가 가장 작지만 즉시 거부한다. 올바른 분할도 Wald 상한의 관측 과소율 5.4%는 명목 양측 95%에서 한쪽 2.5%보다 크며, 별도 반복 검정이 필요하다. MC 대비 올바른 분할의 관측 분산비 약 15.8, IS 약 164는 이 추상 모형·예산의 비교이지 실제 벽시계 가속률이 아니다.

## 6. 신규 정확 소형망 B — 실패와 무관한 난수를 가속한 반례

[자체 구성/실행] 두 독립 공급 경로가 각각 0.01 확률로 실패하고 둘 다 실패할 때 조립 공급 부족. p=10^-4. 이 사건과 무관한 독립 Bernoulli(0.5) 배경 난수 d개를 추가한다. 제안 Q는 두 경로의 실패 사건 플래그 Y 확률을 q_A=0.1로 변경하며 사건 안/밖의 원래 조건부 법칙은 보존한다. 추가로 모든 배경 난수를 Bernoulli(0.8)로 변경한다. 모든 가능한 경로에 양의 확률을 주며 정확한 확률비를 사용한다. K~Binomial(d,0.8)은 배경 1의 수.

$$
W_{\rm nuisance}=(0.5/0.8)^K(0.5/0.2)^{d-K},\qquad
Z=0.001Y W_{\rm nuisance}.
$$

E_Q W_nuisance=1; E_Q W_nuisance²=(0.25/0.8+0.25/0.2)^d=1.5625^d. 따라서

$$
E_QZ=p,\qquad
\frac{V_{\rm IS}}{V_{\rm MC}}
=\frac{(p^2/q_A)1.5625^d-p^2}{p(1-p)}.
$$

[자체 유도] d의 모든 유한 값에서 불편, 완전 지지집합, 유한 분산. 분산 감소 조건 1.5625^d<q_A/p=1000, 즉 정수 d≤15에서만 성립. 16개부터 반대. Q(A)=0.1은 모든 d에서 원래보다 1000배 높지만 분산은 기하급수 증가. 이론적 관련성: https://arxiv.org/pdf/1511.01437 ; https://arxiv.org/abs/1511.06196 .

R=500, n=10000, CP/Wald는 §5와 동일. 중앙값은 500개 실행의 중앙값; ESS는 사건 기여 집중도이다.

| 방식 | 평균 추정 | 중앙값 | 정확 분산비 IS/MC | ESS 중앙값 | 포함률 | 상한 과소율 |
|---|---:|---:|---:|---:|---:|---:|
| MC | 0.0000962 | — | 1 | — | 98.2% | 0% |
| IS d=0 | 0.0000996592 | 0.0000997 | 0.0009001 | 997 | 94.2% | 4.0% |
| IS d=16 | 0.000105966 | 0.0000851622 | 1.262 | 16.66 | 72.4% | 27.6% |
| IS d=32 | 0.0000920181 | 0.0000469953 | 1593.25 | 6.56 | 45.4% | 54.6% |
| IS d=64 | 0.0000453657 | 0.00000399964 | 2.5382e9 | 3.16 | 14.8% | 85.2% |

모든 IS의 0 추정률은 0%. d=64에서 관측 RB는 −54.63%이고 중앙값은 참값의 약 4%. 이는 유한 실험의 관측 과소이고 이론적 기대값 편향은 0이다. 정확 분산비는 해석식으로 계산했다. 경험 분산만으로 실패 크기를 알아낼 수 없다는 §2의 반대 증거이다. 독립 뿌리·경로의 외부 반복 결과이지 TAKT 현장 실험은 아니다.

### 6.1 전체 재현 코드(두 모형 실제 실행)

Python NumPy 2.3.5, SciPy. 난수 시드 32027. 실제 실행과 동일한 난수 호출 순서. MC의 이항 CP 근거: Bai & Lam (2025), Journal of Applied Probability 62(1), 84–110, https://arxiv.org/abs/2305.02434 . 코드는 자체 산출물.

~~~python
import numpy as np
from scipy.stats import beta
rng = np.random.default_rng(32027)
R = 500
p = .02*.5*.01 + .98*.01*.00001

def stats(name, n, s, ss, exact=False):
    e = s/n
    se = np.sqrt(np.maximum(0,(ss-s*s/n)/(n*(n-1))))
    lo, hi = e-1.96*se, e+1.96*se
    if exact:
        lo = np.where(s==0,0,beta.ppf(.025,s,n-s+1))
        hi = np.where(s==n,1,beta.ppf(.975,s+1,n-s))
    print(name,'mean',e.mean(),'rb',e.mean()/p-1,
          'sd',e.std(ddof=1),'coverage',
          np.mean((lo<=p)&(hi>=p)),
          'under',np.mean(hi<p),'zero',np.mean(e==0))

print('hidden',p,'reset',
      (.02*.5+.98*.01)*(.02*.01+.98*.00001))
n = 8000
k = rng.binomial(n,p,R)
stats('MC',n,k,k,True)
n, r = 5000, 32
for reset in [False,True]:
    h = rng.random((R,n))<.02
    a = rng.random((R,n))<np.where(h,.5,.01)
    prob = (np.full((R,n),.02*.01+.98*.00001)
            if reset else np.where(h,.01,.00001))
    z = rng.binomial(r,prob)*a/r
    stats('split reset='+str(reset),n,z.sum(axis=1),
          (z*z).sum(axis=1))
h = rng.random((R,n))<.5
z = ((rng.random((R,n))<.5)*(rng.random((R,n))<.1)
     *np.where(h,.004,.00000392))
stats('IS',n,z.sum(axis=1),(z*z).sum(axis=1))

p, n = 1e-4, 10000
k = rng.binomial(n,p,R)
stats('B MC',n,k,k,True)
for d in [0,16,32,64]:
    hit = rng.random((R,n))<.1
    k = rng.binomial(d,.8,(R,n))
    w = (.5/.8)**k*(.5/.2)**(d-k)
    z = .001*hit*w
    stats('B IS d='+str(d),n,z.sum(axis=1),
          (z*z).sum(axis=1))
    print('median estimate',np.median(z.mean(axis=1)),
          'median event ESS',
          np.median(z.sum(axis=1)**2/(z*z).sum(axis=1)),
          'true var ratio vs MC',
          ((p*p/.1)*1.5625**d-p*p)/(p*(1-p)))
print('versions',np.__version__)
~~~

위 코드는 모형의 산술과 통계적 반례를 확인한다. 실제 DES fixture는 집약한 Bernoulli 변수가 아닌 실제 재고·차량·시계 상태 전이로 동일 정답을 내는지 별도 검증해야 한다.

## 7. 공개 검증 예제 및 독립 자료

| 자료 | 공개 URL | 부정 검증에 쓸 내용과 한계 |
|---|---|---|
| Botev et al. (2016), 의존 망 | https://www.gerad.ca/en/papers/G-2015-12 ; https://www.iro.umontreal.ca/~lecuyer/myftp/papers/split-static-mo.pdf | 망 규모 증가 시 추정 결과 붕괴, 충격 의존. 정확 대형값 및 원본 코드 not found. |
| Budde et al. (2020), modes/FIG | https://link.springer.com/article/10.1007/s10009-020-00563-2 ; https://www.modestchecker.net/ | 공개 도구·소스 링크 및 모형 비교, timeout. 이번 조사에서 다운로드·실행하지 않음. |
| Vehtari et al. (2024), PSIS | https://www.jmlr.org/papers/v25/19-556.html ; https://github.com/avehtari/psis | 공식 진단 코드. 본래 IS 불편성 또는 미관측 모드 인증 도구 아님. 실행 not found. |
| IEEE PES Working Group on Understanding, Prediction, Mitigation and Restoration of Cascading Failures (2016), Benchmarking and Validation of Cascading Failure Analysis Tools, IEEE Transactions on Power Systems | https://doi.org/10.1109/TPWRS.2016.2518660 ; https://iandobson.ece.iastate.edu/PAPERS/cfwgPS16.pdf | §II–VI 검증 방식과 역사 자료 및 공개·비공개 테스트 사례. 전력망 자료는 물류 위험 데이터로 전용 불가. |
| Reijsbergen et al. (2016), IS 검정 | https://www.pure.ed.ac.uk/ws/files/26657018/isola.pdf | 가중 출력의 검정 한계. |
| §5–6 자체 코드와 정답 | 본 커밋의 코드; 원리 https://arxiv.org/pdf/1511.01437 ; https://www.informs-sim.org/wsc06papers/014.pdf | 독립 외부 반복 실제 실행. 현장 자료 아님. |

[자체 유도] 추가로 기존 보고서의 정규·포아송·직렬 4단계 모형과 중복하지 않는 아래 정확 분포를 테스트한다.

| 해석 기준 | 정확 확률 및 목적 |
|---|---|
| 지수시간 공통 충격: T_i~Exp(λ_i), C~Exp(λ_c), 세 시간이 독립, F_i={min(T_i,C)≤T} | P(F1∩F2)=1−exp(−(λ1+λc)T)−exp(−(λ2+λc)T)+exp(−(λ1+λ2+λc)T). λ는 1/시간, T는 시간. 포함배제 유도. 의존성·미발생 확률비 시험. MO 모형 근거 https://www.iro.umontreal.ca/~lecuyer/myftp/papers/split-static-mo.pdf . |
| 숨은 상태 2단계 망 | §5, p=0.000100098; 잘못된 복원 0.00000415404. |
| 불필요한 입력 IS | §6, p=0.0001 및 d별 분산비. |
| 세 범주 완전 지지집합 | §2.3, p=0.0001; 높은 ESS의 허위 안심. |
| 끊어진 MCMC 조건부 집합 | §3.3, p=1/4, 조건부 커널의 비가약성. |
| 복구 후 종료 정상인 유한 DTMC | 첫 틱 고장확률 a, 다음 틱 추가 고장 없음 및 확률 r로 복구. 기간 최초 고장 a, 종료 고장 a(1−r). 최초 도달 및 종료의 오류 검출. |

모두 검증용 분포이며 실제 발생률 not found.

## 8. 판정 계약: 과소 상한과 현실 오차를 별도로 거부

IEEE PES Working Group (2016), IEEE Transactions on Power Systems, Benchmarking and Validation of Cascading Failure Analysis Tools, §II, https://iandobson.ece.iastate.edu/PAPERS/cfwgPS16.pdf 는 verification과 validation을 구별하고 역사 자료를 활용한 비교의 필요성을 설명한다. 작은 정확망 통과는 구현 일부의 정확성일 뿐 현실 적합성이 아니다. 세 추정기가 같은 모형을 공유하면 모두 잘못된 운영 확률을 추정할 수 있다. 실제 자동차 공장 초기 상태, 교통·수리의 조건부 법칙, 전파 길이/간격 및 공통 충격 관측 자료 not found.

### 8.1 단계별 반증 시험

[제안] 기존 보고서의 V0–V5에 다음 부정 대조를 추가한다.

| 단계 | 검증 | 실패 처리 |
|---|---|---|
| C0 | 전수열거, 지지집합, 조건부 likelihood ratio, 미발생 항, 가중치 로그 | 오류 즉시 거부 |
| C1 | restore-branch의 숨은 상태·절대시간·예약 이벤트·종료·동점·초기 실패 | 원래 조건부 법칙과 다르면 즉시 거부 |
| C2 | 정확 소형망의 RB, RMSE, coverage, 상한 과소율, 0/소멸, 모드별 기여 | 사전 허용선 위반 거부, 회색영역 불확정 |
| C3 | 학습과 보류 시드·판 분리; 동일 기준판으로 고른 승자를 독립 확인 | 보류판 재튜닝 자료의 재사용 거부 |
| C4 | 보류 대형판에서 의존성·망 규모·기간·원인 교차, MC/IS/split 비교 | MC 구간이 너무 넓어 일치 판단 불가하면 불확정 |
| C5 | 실제 운영 초기 상태/촉발/전파의 공동분포 검증 | 현실 확률 not found, 모형 확률만 |

[자체 유도/제안] 정확 참확률 p가 있을 때 J=Σ_{r=1}^R 1(U_r<p), û=J/R, J~Binomial(R,u) (같은 설정의 독립 외부 반복). u는 상한이 참값보다 작은 확률. 명목 양측 95%의 한쪽 오류 목표 0.025. 운영 허용선을 예시 u_max=0.05로 두고 단측 95% CP 상한이 0.05 이하일 때만 예비 통과, 하한이 0.05보다 크면 거부, 사이는 불확정. 500 반복은 이 실험의 선택이며 모든 셀의 보증에 충분하다는 주장은 아니다. 여러 셀에서 동시에 주장하면 가족오류를 제어한다. 근거: Bai & Lam (2025), https://arxiv.org/abs/2305.02434 ; Reijsbergen et al. (2016), https://www.pure.ed.ac.uk/ws/files/26657018/isola.pdf .

편향 또한 사전 상대 허용폭(예시 ±5%, 승인 전)의 동등성 시험으로 평가한다. 구조적 편향을 이미 계산할 수 있으면 무조건 거부한다. §5 H-reset은 그 경우다. §6 d≥16은 정확 분산비가 MC보다 커서 가속 목적에 실패한다. d=64는 구간 포함률도 거부 대상이다. 높은 분산 감소에도 구간이 틀리면 해당 구간/추정기 조합을 배포하지 않는다.

효율은 동일 estimand와 검증 통과 추정기에서 E_eff=(V_MC C_MC)/(V_alt C_alt), C는 전체 학습·복제·실패 탐색·본 평가의 벽시계 초 또는 동일 전이 비용, V는 추정량 분산. 편향군은 MSE와 편향을 별도로 판단하고 분산만으로 승인하지 않는다. 문헌 근거 https://www.informs-sim.org/wsc06papers/014.pdf ; https://link.springer.com/article/10.1007/s10009-020-00563-2 . 모든 수치 허용선은 프로젝트 제안이지 산업 규격이 아니다.

### 8.2 공유 기준판과 과표집 비교

[자체 유도] seed 묶음 i에서 후보 k, 기준 0의 올바른 가중 사건 기여 Z_ki,Z_0i를 이용하면 D_ki=Z_ki−Z_0i, Δ̂_k=Σ_i D_ki/n, n은 독립 seed 묶음 수. 두 후보의 비교 공분산은

$$
{\rm Cov}(D_k,D_l)={\rm Cov}(Z_k,Z_l)-{\rm Cov}(Z_k,Z_0)
-{\rm Cov}(Z_l,Z_0)+{\rm Var}(Z_0).
$$

각 팔이 독립이어도 공통 기준판으로 만든 차이는 Var(Z_0)만큼 상관된다. 공통난수의 효과는 공분산 부호에 의존하고 같은 seed가 반드시 같은 외생 이벤트 결합을 뜻하지 않는다. Ehrlichman & Henderson (2008), Comparing Two Systems: Beyond Common Random Numbers, WSC, https://informs-sim.org/wsc08papers/027.pdf ; 복수 속성에 같은 실행을 재사용한 경우 독립성을 희생한다는 도구 설명: Budde et al. (2020), Note 2, https://link.springer.com/article/10.1007/s10009-020-00563-2 .

[제안] 고장 빈도 자체를 정책이 바꾸는 경우 동일 고장을 강제로 넣은 시험은 조건부 대응 효과이지 운영 위험 총효과가 아니다. 원래 확률법칙에 정책 의존 hazard를 포함하고 각 팔의 올바른 가중치를 사용한다. 모집단 혼합비가 없다면 §1.2처럼 부호 역전 민감도를 보고한다. 훈련에 쓴 판·시드·기준판을 확인 평가에서 다시 사용하지 않는다.

### 8.3 유리한 결과에서 반복 정지

Waudby-Smith, Ian & Ramdas, Aaditya (2024), Estimating means of bounded random variables by betting, Journal of the Royal Statistical Society Series B 86(1), 1–27, https://doi.org/10.1093/jrsssb/qkad009 ; https://arxiv.org/abs/2010.09686 . 시간 균일 confidence sequence의 목표:

$$
P(\forall n\ge1:p\in C_n)\ge 1-\alpha .
$$

원문은 유계 관측 및 조건부 평균 등의 가정에서 betting 기반 추론을 연구한다. 고정 표본 구간을 매번 확인하다 유리할 때 중단하는 것과 다르다.

[자체 유도/제안] 방어 혼합 Q=εP+(1−ε)Q1이면 전체 밀도비가 정확할 때 0≤Z≤B=1/ε. 각 신규 경로의 조건부 기대값이 p라면 X_i=Z_i/B∈[0,1], 평균 p/B여서 유계 confidence sequence의 조건을 검토할 수 있다. 매우 작은 ε이면 상한이 지나치게 넓을 수 있다. 적응 Q_i도 정확한 조건부 비율, 공통 상계, 평균 성질을 입증해야 한다. TAKT에서의 실제 성능 not found. 고정 표본 또는 사전 지정한 M개 확인 시점 각각에 유효한 α/M 구간을 배정하는 보수적 방식부터 검토한다(합집합 상계).

### 8.4 실패 증거를 저장할 평가 레코드

[제안] 기존 스키마에 대한 구현 확인은 하지 않았다. 추가할 필드 예:

~~~yaml
critic_evidence:
  target_population_status: calibrated_or_assumed_or_unknown
  joint_hazard_law_id: ...
  hazard_exposure_unit: ...
  initial_state_joint_law_id: ...
  independent_unit: seed_group_or_root_or_campaign
  shared_baseline_cluster_id: ...
  conditional_restore_fixture_id: ...
  terminal_event_fixture_id: ...
  mode_contributions_and_zero_hits: ...
  known_support_holes: ...
  nuisance_dimension_test_id: ...
  raw_event_ess: ...
  pareto_tail_diagnostic: ...
  exact_oracle_id: ...
  outer_replications: ...
  upper_undercoverage_count: ...
  upper_undercoverage_denominator: ...
  upper_undercoverage_interval: ...
  declared_acceptance_thresholds: ...
  timeout_count: ...
  extinction_count: ...
  preprocessing_seconds: ...
  evaluation_seconds: ...
  deployment_weight_sensitivity: ...
  policy_sign_reversal_threshold: ...
  stop_rule_and_ci_contract: ...
  verification_status: pass_fail_inconclusive
  external_validation_status: not_found_or_documented
~~~

근거: https://arxiv.org/pdf/1511.01437 ; https://www.pure.ed.ac.uk/ws/files/26657018/isola.pdf ; https://iandobson.ece.iastate.edu/PAPERS/cfwgPS16.pdf . 원인 탐색에서 발견된 경로, 모형 내 위험 확률, 실제 운영 확률을 서로 다른 지식 주장으로 저장한다.

## 9. not found 및 조사 한계

- 실제 자동차 인바운드 공장 8.604일의 연쇄 품절 빈도, 원인별 배치 비중, 공통 충격 공동분포, 전파 검증 데이터 및 해당 DES의 외부 타당화: not found.
- 자동차 물류 DES에서 동일 모집단·관측기간·정책·독립 단위로 비교한 독립 연구팀의 replication failure, null result 및 포함률 전체 공개 벤치마크: not found. 인접 신뢰도·전력망 연구는 제한된 유추 근거로만 썼다.
- 지정 Bai et al. 2025 전문 not found. 주요 PDF(Chatterjee & Diaconis, Beck & Zuev, L’Ecuyer et al., Botev et al., Dobson & Newman, Reijsbergen et al., Vehtari et al., IEEE working group)의 텍스트 추출을 읽었고 페이지 이미지 요청은 cache miss로 실패했다. Botev 표는 저자 공개판의 텍스트 추출로 확인했다. Papaioannou et al. 및 Rolland & Simonnet의 전체 수치표 not found; 그 수치는 인용하지 않았다.
- 공식 PSIS 코드 및 Modest Toolset 공개 위치를 확인했지만 외부 패키지는 실행하지 않았다. 원 저자 실험의 독립 재현은 하지 않았다.
- 새 가상 정확망 2개의 500회 외부 반복은 실제 실행했다. 프로젝트 전체 DES, 보류 대형판, 실제 상태 복원 및 벽시계 비교는 실행하지 않았다. 내부 자료나 다른 파일을 변경하지 않았다.
- 희귀 기준, ESS 경고, 편향/포함률 허용선은 진단 또는 미승인 제안이다. 모델 안의 표본오차와 현실에 대한 모형오차를 구분한다.

## 10. 이 시각이 우리 경우에 바꾸는 것 — 최종 권고 및 출처

| ID | 우리 경우에 바꿀 사항 | 출처 URL |
|---|---|---|
| C01 | 실제 운영 시작·촉발·전파의 공동 모집단과 유한기간 최초도달 사건 고정. 강제 주입률을 운영 확률로 쓰지 않음. | https://iandobson.ece.iastate.edu/PAPERS/dobsonEPES17.pdf ; https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf |
| C02 | 주변 고장률만으로 연쇄를 추정하지 않음. 공통 충격·혼합비·정책 순위 역전 검증. | https://www.gerad.ca/en/papers/G-2015-12 ; https://doi.org/10.1145/2775106 |
| C03 | 지지집합뿐 아니라 실용적 예산에서 중요한 질량의 도달 가능성과 불필요 입력 변경 시험. | https://doi.org/10.1214/17-AAP1326 ; https://arxiv.org/abs/1511.06196 |
| C04 | ESS·꼬리 진단은 경보. 변형 가중 추정과 원래 불편 추정 분리. | https://doi.org/10.1111/insr.12500 ; https://www.jmlr.org/papers/v25/19-556.html |
| C05 | 첫 희귀 관문 및 강한 복구의 분할 비효율 시험. 숨은 H와 절대시계를 복원 상태에 보존. | https://www.informs-sim.org/wsc06papers/014.pdf ; https://arxiv.org/pdf/1505.02674 |
| C06 | SuS 조건부 영역 연결성 검사. 자손을 독립 Bernoulli로 계수하지 않음. | https://doi.org/10.1016/S0266-8920(01)00019-4 ; https://doi.org/10.1016/j.probengmech.2015.06.006 ; https://www.pure.ed.ac.uk/ws/files/26657018/isola.pdf |
| C07 | exact 소형망에서 편향·과소 상한 거부, 이후 보류 대형판. 시간 초과·소멸 포함 비용 비교. | https://www.iro.umontreal.ca/~lecuyer/myftp/papers/split-static-mo.pdf ; https://link.springer.com/article/10.1007/s10009-020-00563-2 ; https://arxiv.org/abs/2305.02434 |
| C08 | 정확 확률비/조건부 미래가 없는 블랙박스는 MC 또는 stress test. 유계 조건에서만 순차 구간 검토. | https://www.pure.ed.ac.uk/ws/files/26657018/isola.pdf ; https://doi.org/10.1093/jrsssb/qkad009 ; https://www.jorsc.shu.edu.cn/EN/Y2025/V13/I3/750 |
| C09 | 기준판 재사용 및 원인 과표집은 독립 seed 군집·배치 혼합으로 처리. 승자는 독립 확인. | https://informs-sim.org/wsc08papers/027.pdf ; https://link.springer.com/article/10.1007/s10009-020-00563-2 ; https://iandobson.ece.iastate.edu/PAPERS/dobsonEPES17.pdf |
| C10 | 모델 내 구현 검증과 실제 운영 타당화 분리. 현장 자료 없으면 운영 위험 not found. | https://doi.org/10.1109/TPWRS.2016.2518660 ; https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf |

