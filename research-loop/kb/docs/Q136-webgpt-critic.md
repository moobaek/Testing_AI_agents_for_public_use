---
id: Q136-webgpt-critic
question_id: Q136
domain: logistics
source: webgpt-critic
title: 보완성이 있는 온라인 자원 배분 — 원쌍대 알고리즘과 공정성
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q136 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q136 반대 증거 · 실패 사례 — 상호보완적 온라인 자원 배분과 공정성 제약을 트럭 배차에 적용할 때의 한계

조사일: 2026-11-29. Deep Research 미사용. 기존 일반 조사 webgpt.md를 GitHub에서 읽었다(원본 blob fcb51500327cbd16acea368fbe7a35805ee1fe70, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q136/webgpt.md). 여기서는 일반 조사에 이미 있는 방법·문헌 목록을 반복하지 않고, 별도의 반대 증거와 반증 시험을 추가한다. 원문이 이미 지적한 지각 장부 문제, 조립 보완성, 동일 시드 비교 등의 결론은 전제로만 사용한다.

## 0. 결론 — 배차 그림자가격의 적용 자체를 반증 가능하게 만들 것

**판정: 연구용 후보로 제한. 경쟁비를 보장하는 배차기라고 부르지 않는다.** 묶음 가치를 계산하는 개선과 primal-dual 가격을 추가하는 개선은 별개의 가설이다. 묶음 가치가 좋은 결과를 낸다고 가격까지 필요하다는 뜻이 아니며, 가격 알고리즘의 수학적 성질이 실제 원가 장부에 대한 성능을 보장하지 않는다.

이번 조사에서 확인한 강한 반대 근거:

1. 네트워크 수익관리에서도 LP를 매번 다시 풀면 퇴화점에서 기대 손실이 여전히 $\Theta(\sqrt T)$ 규모가 될 수 있다. 충분히 드물게 재계산하고 수락확률을 절단하는 별도의 방법에서는 상수 손실이 성립한다. 즉 재계산 빈도를 높이는 것 자체가 개선의 근거가 아니다. Bumpensanti & Wang(2020), Management Science, https://doi.org/10.1287/mnsc.2019.3365.
2. 불가분 묶음의 정수 최적값과 LP 최적값이 다르면 선형 품목가격으로 시장청산을 지원할 수 없는 경우가 있다. Bikhchandani & Mamer(1997), Journal of Economic Theory, https://doi.org/10.1006/jeth.1996.2269. 이는 중앙 조정 없는 순수 가격 기반 배차를 경계하게 하는 근거다.
3. 미래 수요에 대한 사전 추정의 누적 오류가 큰 경우, 보다 정교한 온라인 gradient 방식도 모든 입력에 대해 sublinear regret를 약속할 수 없다. Jiang, Li & Zhang(2025), Management Science, https://doi.org/10.1287/mnsc.2020.03850.
4. 미래 수요가 확정되지 않은 배분에서 효율과 공정성은 일반적으로 동시에 완벽히 달성되지 않는다. Sinclair et al.(2023), Operations Research, https://doi.org/10.1287/opre.2022.2397.
5. **공장 간 실제 운송과 가장 가까운 재현 실패 사례:** Horváth & Kis(2025)는 Huawei ICAPS-DPDP의 유한 도크를 사실상 무한으로 바꾸면 두 기존 배차 알고리즘의 평균 점수가 각각 약 95%, 88% 개선되는 현상을 확인했다. 기존 비교 논문의 보고 수치가 그 완화 문제와 거의 일치했다. 도크 제한을 반영하는지 여부가 알고리즘보다 더 큰 효과를 만들 수 있다. https://doi.org/10.1007/s12293-025-00462-6.
6. 트럭 load matching 실험에서는 불확실성이 높을 때 순간 최적해가 greedy보다 조금만 나았고, 특정 준최적 정책이 더 나은 경우도 보고됐다. Powell, Towns & Marar(2000), Transportation Science, https://doi.org/10.1287/trsc.34.1.67.12283.

[확립]은 해당 문헌의 모형과 조건에 한정한 정리 또는 대수적 반례, [문헌 실험]은 저자의 실험 결과, [논쟁/한계]는 전이 가능성이 확인되지 않은 해석, [제안]은 이번 보고서에서 구성한 시험·판정이다. 내부 사실은 사용자 설명과 프로젝트 00-PROJECT-BRIEF.md(2026-11-28, 6–24행)에 근거하며, 비공개 자료의 외부 공개 URL은 not found. 기존 정책 코드와 원시 시드 로그, OEM의 실제 운송 데이터는 이번 조사에서 실행하거나 독립 검증하지 않았다.

## 1. (a) 의사결정의 정보 경계와 숨은 가정

### 1.1 우리가 실제로 결정하는 것

[내부 정의] TAKT의 EU-LEIPZIG 판은 24,780틱, 틱당 30초, 약 8.6일이며 상류 부품 생산 및 하류 조립은 모든 필요 재고가 있어야 진행한다. 내부 잠정 자료의 비용 구성은 정지 약 54%, 지각 약 32%이나 이는 해당 판의 측정치이며 외부 산업 평균이 아니다. 출처: 사용자 질문, 00-PROJECT-BRIEF.md 6–15행. 공개 URL not found.

[제안] 의사결정 이벤트 $e$의 물리 시각을 $t_e$로 둔다. $S_e$는 관측된 재고, BOM, 작지 release·due·수량, 트럭 위치·적재·휴식 시계, 도크 대기열, 예약, 생산 상태다. $a_e$는 보류 또는 한 대 이상 트럭의 실행 가능한 운송 묶음이다. 정책은 공개된 계획 및 현재까지 관측된 정보 $\mathcal F_e$에만 의존한다.

$$
a_e=\pi(S_e,\mathcal F_e),\quad
a_e\in\mathcal A_{\rm feasible}(S_e),\quad
S_{e+1}=F(S_e,a_e,\xi_{e+1}).
$$

여기서 $\xi$는 다음 외생 입력(미공개 주문, 교통, 고장 등)이며, 실제 미래 난수는 사후 oracle에만 공개한다. 계산 중 새로운 정보가 도착하면 최초 의사결정의 정보 시각과 실행 시각을 구분한다. 같은 데이터 접근 규칙 및 실행 시점의 제약 검사 규칙을 모든 팔에 적용한다.

핵심 차이: 전형적인 온라인 수익관리에서는 들어온 요청을 즉시 수락/거절하고 자원을 소모하며 보상이 해당 결정에 귀속된다. 우리 문제는 요청을 보류할 수 있고, 트럭은 재사용되지만 위치와 휴식 의무가 바뀌며, 실제 생산 비용 절감은 미래 다른 결정과 함께 발생한다. Bumpensanti & Wang의 문제 정의(원고 §1–2, https://arxiv.org/pdf/1802.06192), Sun et al.의 출발·종료 시간 공개 가정(https://arxiv.org/pdf/2209.11934, §1)과 비교하면 차이가 명확하다. 같은 이름의 자원 배분이라고 하여 동일 정리가 되지 않는다.

### 1.2 가정 감사표

| 이론에서 흔히 고정하는 것 | TAKT에서 확인해야 할 반대 조건 | 근거 |
|---|---|---|
| 요청과 보상은 외생적이고 도착 때 알려짐 | 생산 재고/위치에 따라 다음 요청·보상의 가치가 내생적으로 달라짐 | https://arxiv.org/pdf/1802.06192 ; https://arxiv.org/pdf/2012.06961 |
| 남은 자원의 총량만 알면 충분 | 특정 도크·시간·위치에 적합한 차량만 가능. 총 차량 수가 커도 국소 용량은 작음 | https://arxiv.org/pdf/2209.11934 ; https://doi.org/10.1007/s12293-025-00462-6 |
| 수요의 분포 또는 예측 오차 한계 | 일시적 동시 생산 중단, 교대·품목 변경, 수요 집중으로 비정상성 발생 가능 | https://arxiv.org/pdf/2012.06961 |
| 가격의 변화량이 자원 희소성을 나타냄 | 퇴화점·정수 배정·동률에서 가격이 급변하거나 여러 최적 쌍대해 존재 | https://doi.org/10.1287/mnsc.2019.3365 ; https://doi.org/10.1006/jeth.1996.2269 |
| 공정한 비율은 동시에 실현 가능 | 유한 시간, 하나의 트럭, 상충 due를 가진 작지에 대해 불가능할 수 있음 | https://doi.org/10.1287/opre.2022.2397 ; 아래 구성 반례 |
| 근사 최적화가 순간 내 끝남 | 계산 시간, 취소 및 기존 예약 재조정 비용이 정책 효과를 바꿈 | https://doi.org/10.1287/trsc.34.1.67.12283 ; https://doi.org/10.1287/trsc.1110.0374 |

가정이 관측되지 않았다는 것은 가정이 거짓임을 입증한 것이 아니다. 하지만 해당 정리를 적용하기에는 증거 부족이다. 우리 판별 도착 독립성, 보상 상·하한, 자원별 최소 유효 용량, 예측분포 오차의 실측 분포: not found.

## 2. (b) 표준 bid-price / primal-dual이 실패하는 수학적 이유

### 2.1 가격이 존재하지 않는 정수 묶음

[확립: 문헌] Sushil Bikhchandani, John W. Mamer(1997), Competitive Equilibrium in an Exchange Economy with Indivisibilities, Journal of Economic Theory 74(2):385–413. 논문 Lemma 4는 불가분 물품과 화폐, 가격 수용자, 묶음별 유보가치로 구성한 시장에서 정수 문제와 선형 완화의 최적값이 같을 때에 한해 시장청산 가격이 존재함을 보인다. DOI https://doi.org/10.1006/jeth.1996.2269 ; 공개 원문 https://citeseerx.ist.psu.edu/document?doi=fe196573ad51f66ddf381a9d03d3e53751f30749&repid=rep1&type=pdf.

[제안: 자체 반례] 자원 $r\in\{A,B,C\}$는 각각 1단위이며 조립을 만족하는 세 후보 $AB,BC,AC$의 값은 각각 1 CU(가상의 비용 단위)라고 하자. 서로 겹치는 자원은 중복 사용 불가다. 후보 선택 변수 $x_{AB},x_{BC},x_{AC}$의 단위는 실행 계획 수다.

$$
\begin{aligned}
\max\quad &x_{AB}+x_{BC}+x_{AC}\\
\text{s.t.}\quad &x_{AB}+x_{AC}\le1,\\
&x_{AB}+x_{BC}\le1,\\
&x_{AC}+x_{BC}\le1,\\
&x\in\{0,1\}^3 .
\end{aligned}
$$

정수 최적값은 1 CU. LP 완화에서 각 후보를 1/2씩 택하면 1.5 CU이고, 세 제약을 더하면 1.5 CU가 상계이므로 정확한 LP 최적값이다. 자원 제약의 쌍대가격 $p_A=p_B=p_C=0.5$ CU/단위가 이 완화의 최적해다.

$$
D=\min_{p\ge0}p_A+p_B+p_C,\qquad
p_A+p_B\ge1,\ p_B+p_C\ge1,\ p_A+p_C\ge1.
$$

가격을 보고 독립적으로 각 요청의 구매 여부를 정한다고 하자. 정수 해에서 AB를 실행하면 C가 남으므로 시장청산 조건상 $p_C=0$이어야 한다. 미실행 BC, AC가 적극적으로 원하는 상태를 피하려면 $p_B\ge1$, $p_A\ge1$이어야 하는데 AB의 총가격이 2 이상이면 AB는 가치 1로 구매하려 하지 않는다. 따라서 이 조건의 청산 가격은 없다. 이 예의 50% LP 상향 차이는 실제 TAKT 측정치가 아니라 정확한 구성 반례다.

중앙에서 정수 충돌을 해결하면 값 1을 달성할 수 있다. 그러므로 이 반례는 모든 가격 보조 알고리즘이 무능함을 뜻하지 않는다. **가격만으로 정수 실행가능 해가 나오며, LP 가격이 정확한 미래 기회비용이라는 주장**을 기각한다. 순수 가격 방식과 정수 공동 선택을 분리해서 시험해야 한다. 예에서 자원은 부품 그 자체일 수도, 동일 시간대의 도크·차량 예약일 수도 있지만 서로 다른 시간대 자원을 하나로 섞으면 안 된다.

### 2.2 새 묶음가격 연구에서도 작은 유효 용량은 한계

[문헌: preprint] Dimitris Fotakis, Charalampos Platanos, Thanos Tolias(2025), Online Resource Allocation via Static Bundle Pricing, arXiv:2512.16570, https://arxiv.org/abs/2512.16570. 동료심사 학술지 출판 venue: not found. 보완적인 single-minded 요청이 순차 도착하고 가치분포를 알고 있는 prophet-inequality 모형에서, 기존 품목가격이 복수의 공급량을 충분히 이용하지 못하는 한계를 다룬다. 최소 자원 용량 $B$, 최대 요구 묶음 크기 $d$, 자원 유형 수 $m$을 기준으로, 논문 초록은 $O(d^{1/B})$ 경쟁비 및 일반 single-minded/경로 모형의 $O(m^{1/(B+1)})$ 경쟁비와 각각 $\Omega((d/\ln d)^{1/(B+1)})$, $\Omega((m/\ln m)^{1/(B+2)})$ 하한을 보고한다. 방향은 OPT/ALG(작을수록 좋음)이다. 해당 원고의 입력분포 및 하한 조건에 한정하며 모든 primal-dual 알고리즘의 TAKT 하한이라는 주장이 아니다.

[전이 경계] $B$를 전체 트럭 29대나 40대로 두면 안 된다. 특정 시간대에 가능한 운행, 도크, 상차 수량의 병목에서 동일하게 대체 가능한 단위만 용량으로 볼 수 있다. 예를 들어 차량이 여럿이어도 1개의 적합 도크만 있고 순서를 지켜야 하는 경우에는 큰 용량 가정이 성립하지 않을 수 있다. 새로운 연구 역시 고정 자원과 알려진 가치분포를 다루므로, 비가환 생산 동역학과 트럭 회차까지 보장하는 것은 아니다. 이러한 실시간 자동차 물류의 $B,d$ 실측 및 경쟁비: not found.

### 2.3 자원이 돌아온다는 사실만으로 높은 경쟁비는 성립하지 않는다

[확립: 정리] Bo Sun, Lin Yang, Mohammad Hajiesmaili, Adam Wierman, John C. S. Lui, Don Towsley, Danny H. K. Tsang(2022), The Online Knapsack Problem with Departures, Proceedings of the ACM on Measurement and Analysis of Computing Systems 6(3), Article 57, https://doi.org/10.1145/3570618 ; 2023 SIGMETRICS 요약 원문 https://arxiv.org/pdf/2209.11934, 정리 1–2.

원문의 슬롯 모형을 요약하면 요청 $n$은 배정 자원 $k$에 대해 크기 $w_{nk}$ [용량 단위], 가치 $v_{nk}$ [보상 단위], 점유 슬롯 집합 $\mathcal T_{nk}$, 기간 $d_{nk}$ [slot]을 도착 즉시 공개한다. $C_k$는 자원 총용량, $z_{ks}$는 예약된 슬롯 $s$의 용량이다.

$$
\begin{aligned}
\max\ &\sum_{n,k}v_{nk}x_{nk},\\
&\sum_{n:s\in\mathcal T_{nk}}w_{nk}x_{nk}\le C_k\quad\forall k,s,\\
&\sum_k x_{nk}\le1,\quad x_{nk}\in\{0,1\}.
\end{aligned}
$$

가격을 사용하는 수락 임계값(원문의 정규화 단위):

$$
\Phi_{nk}=\sum_{s\in\mathcal T_{nk}}w_{nk}\phi_k(z_{ks}),\qquad
\phi_k(z)=\exp(\gamma_k z/C_k)-1.
$$

$v_{nk}\ge\Phi_{nk}$이고 모든 슬롯에서 실제 제약을 만족하는 경우만 수락 대상으로 한다. 단위시간·단위자원당 가치 $v/(wd)$를 정규화한 범위를 $[1,\theta_k]$로 놓고 기간을 $[D_k^{\min},D_k^{\max}]$, 기간 비율을 $\alpha_k=D_k^{\max}/D_k^{\min}$로 둔다. 정리 1은 작은 요청 조건 $w_{nk}\le\epsilon_k\le C_k\ln2/\gamma_k$ 등을 요구한다. $\alpha=\max_k\alpha_k$, $\theta=\max_k\theta_k$일 때 문헌의 점근 경쟁비는 $O(\ln(\alpha\theta))$, 정리 2는 복수의 1차원 knapsack-with-departures에서 $\Omega(\ln(\alpha\theta))$ 하한을 제시한다(상수 및 로그가 유효한 비율 범위는 원문 참조).

[전이 경계] 1대 단위 차량 예약은 $w=C$인 국소 자원에서 작은 요청이 아니다. 부품 묶음의 실제 절감이 0일 때 양의 가치밀도 하한 자체도 실패한다. 도크 지연은 예약 기간 $d$를 상태에 따라 바꾸며 차량은 다른 장소에서 재등장한다. 미래 기간을 실제 값으로 알고 수락하는 실험과 도착시간 예측만으로 수락하는 실험을 분리한다. 이 논문이 고려한 cloud scheduling의 실험 효과를 트럭 배차 절감률로 가져올 수 없다. TAKT에서 $\alpha,\theta,\epsilon/C$의 실측 범위: not found. 0 값이 있는 요청을 조용히 제거해 유리한 비율만 구하지 않는다.

### 2.4 더 자주 LP를 풀어도 손실 차수가 줄지 않는 실험과 정리

[확립/문헌 실험] Pornpawee Bumpensanti, He Wang(2020), A Re-Solving Heuristic with Uniformly Bounded Loss for Network Revenue Management, Management Science 66(7):2993–3009, https://doi.org/10.1287/mnsc.2019.3365 ; 공개 원고 §3.1, 4.3, 5, Fig.6, https://arxiv.org/pdf/1802.06192.

단일 소모성 자원, 서로 독립인 두 Poisson 수요 클래스의 도착률 1, 초기 용량 $C=T$, 요청당 소모량 1, 보상 $r_1>r_2$인 사례에서 빈번 재계산 FR의 사후 최적 기대보상과의 차이가 $\Omega(\sqrt T)$인 예를 Proposition 2가 제시한다. 이유는 미래에 높은 보상의 요청이 용량을 다 소진할 만큼 오더라도, FR이 먼저 낮은 보상의 요청을 상당량 받아버리는 사건이 존재하기 때문이다. Proposition 3은 해당 모형에서 FR의 손실 상계 $O(\sqrt T)$를 보여준다. 논문이 다루는 비퇴화 조건이 만족되면 기존 연구의 더 강한 결과와 모순되지 않는다.

원문의 결정론적 LP를 현재 시각 $t$ 기준으로 표현하면 다음과 같다.

$$
\max_{0\le y_j\le\lambda_j}\sum_j r_jy_j,\qquad
\sum_j a_{ij}y_j\le b_i(t)=C_i(t)/(T-t).
$$

$\lambda_j$: 클래스 도착률 [요청/시간], $y_j$: 수락률 [요청/시간], $a_{ij}$: 자원 $i$ 소모량 [자원/요청], $C_i(t)$: 남은 자원, $r_j$: 보상/요청. FR은 이 문제를 반복해서 풀고 수락 확률을 $y_j/\lambda_j$로 설정하는 방식이다. 이는 TAKT의 결정에 그대로 대응하지 않는 소모 자원 모형이다.

논문 Fig.6의 실험: $T=5000$, $r_1=2,r_2=1$, 평균 시간당 용량 $b$를 0.5–2로 변화, 1,000개 sample path. $b=1,2$ 부근에서 FR의 손실에 뾰족한 증가가 나타나고, 비빈번 재계산 및 thresholding(IRT)은 훨씬 안정적이었다. Fig.6을 화면으로 확인했으며 그림에서 정확한 손실 수치를 추측하지 않았다(원시 수치표 not found). IRT의 상수 손실 $O(1)$은 이 모형의 결과이며 TAKT 시간 단위나 금액으로 환산하지 않는다.

[제안] 트럭을 1대씩 증감시키거나 도크 수를 1개씩 바꾸는 병목 경계 sweep을 추가한다. 일정 틱마다 갱신, 이벤트마다 갱신, 히스테리시스/임계값 있는 드문 갱신을 같은 정보로 비교한다. 가까운 용량에서 가격이 불연속적으로 크게 바뀌고 성과가 악화될 수 있으므로 평균값 한 점만 보고 채택하지 않는다. 정지 위험이 갑자기 바뀌어 즉시 갱신이 유리한 경우도 있으므로 IRT를 그대로 적용하자는 뜻은 아니다.

### 2.5 비정상성과 예측오차는 dual update가 없애 주지 않는다

[확립: 문헌 모형] Jiashuo Jiang, Xiaocheng Li, Jiawei Zhang(2025), Online Stochastic Optimization with Wasserstein-Based Nonstationarity, Management Science 71(11):9104–9122, https://doi.org/10.1287/mnsc.2020.03850 ; 공개 원고 §4.1–4.3 https://arxiv.org/pdf/2012.06961.

각 시점의 보상 및 비용함수의 분포 $P_t$는 시점마다 다르며 독립 추출되고, 의사결정 집합은 원문에서 compact convex라는 가정을 둔다. 사전 추정분포를 $\widehat P_t$라 하면 원문의 Wasserstein 기반 누적 오차는

$$
W_T(P,\widehat P)=\sum_{t=1}^T W(P_t,\widehat P_t),\qquad
W(P,Q)=\inf_{\zeta\in\Gamma(P,Q)}\mathbb E_\zeta[\rho(\theta,\theta')].
$$

$\rho$는 논문에서 정의한 입력 파라미터 공간의 거리, $\Gamma$는 두 주변분포를 갖는 결합분포 집합이다. 논문 원고 Theorem 2는 사전 추정 오차 budget $W_T$로 정의한 분포 집합에서 어떠한 정책도 $\Omega(\max\{\sqrt T,W_T\})$보다 좋은 worst-case regret 차수를 보장할 수 없다고 제시한다(원고의 가정 1 및 세부 점근 조건). Regret는 사후 최적 보상과 온라인 보상의 기대 차이다. 개선법의 존재를 부정하지 않지만, 예측 오차가 $T$에 비례하는 입력 집합에서는 항상 sublinear라고 주장할 수 없다는 의미다.

[제안] 실제 교대별 주문수, 부품 조합, 주행시간, 도크 서비스시간의 예측 오차를 입력별로 따로 계측한다. 예측분포가 정상인 팔, 평균은 같지만 시점 집중도가 다른 팔, 독립 가정이 깨지는 공장 동시 수요 팔을 구분한다. Wasserstein 거리를 직접 쓰려면 혼합 단위의 거리 $\rho$를 사전에 지정해야 한다. 수요 건수와 분 단위 주행시간을 무단 합산한 숫자는 논문의 $W_T$가 아니다. 본 프로젝트의 $\rho$ 및 실측 임계 $W_T$: not found.

### 2.6 어떤 온라인 알고리즘도 해결할 수 없는 접두부

[제안: 자체 구성 반례] 알려진 미래 수요와 자유로운 보류가 없는 조건에서, 오늘의 출발을 지금 확정하지 않으면 첫 주문을 놓치고, 수락하면 남은 1개의 필수 슬롯을 차지한다고 하자. 시퀀스 X에는 보상 1 CU의 첫 요청만 있고, Y에는 같은 첫 요청 뒤 동일 자원에 $M>1$ CU의 요청이 추가된다. 두 시퀀스는 결정 시점에 구별할 수 없다.

결정론적 즉시 수락 알고리즘이 거절하면 X에서 $ALG/OPT=0$, 수락하면 Y에서 $ALG/OPT=1/M$. $M$을 크게 하면 임의의 양의 결정론적 보장이 깨진다. 이는 특정 프로젝트에서 $M$이 무한하다는 주장이 아니라 **알 수 없는 상한을 가진 일반 문제에 상수 경쟁비를 선언할 수 없다는 반례**다. 무작위 정책의 정교한 일반 하한은 이 두 시퀀스만으로 도출하지 않는다. 관련 문헌: Böckenhauer et al.(2025), Online Unbounded Knapsack, Theory of Computing Systems 69, 14, §5 Theorem 8, https://doi.org/10.1007/s00224-025-10215-0 (일반 unbounded knapsack의 무작위 온라인 경쟁비도 제한되지 않는 모형; 0-1 크기 1 사례와 연결).

TAKT에서는 미래 작지 release가 미리 공개되거나 첫 요청이 재배차 가능한 경우 위 반례의 전제가 깨진다. 따라서 원래 시뮬레이터에서 실제로 허용되는 두 접두부를 만들어 확인한다. 모든 생산계획이 알려져 있다면 Jaillet & Wagner(2006), Transportation Science 40(2):200–210의 disclosure date에 관한 연구처럼 사전정보를 이용하는 조건이 달라진다(https://doi.org/10.1287/trsc.1060.0147). 그 결과를 본 비용 장부의 수치 경쟁비로 전이하지 않는다.

## 3. 공정성: 제약을 넣으면 자동으로 효율적인 공정 배차가 되는가?

### 3.1 효율–공정성의 불가능성 정리

[확립: 제한된 문헌 모형] Sean R. Sinclair, Gauri Jain, Siddhartha Banerjee, Christina Lee Yu(2022 온라인 / 2023 권호), Sequential Fair Allocation: Achieving the Optimal Envy-Efficiency Trade-off Curve, Operations Research 71(5):1689–1705, https://doi.org/10.1287/opre.2022.2397 ; 저자 원고 초록 https://arxiv.org/abs/2105.05308.

유형별 선호 및 유한 자원이 주어져도 앞으로 도착할 인원수가 확정되지 않으면 사후 질투 없음과 자원을 모두 효율적으로 쓰는 것을 모두 보장할 수 없다. 논문은 additive counterfactual envy-freeness 허용량 $L_T$와 효율 손실 사이에 역비례 차수의 불가피한 trade-off를 보이며 Guarded-Hope라는 임계값 방법을 제안한다. 문헌의 $L_T$는 반사실적 envy 허용량이지 우리 공장 OTIF의 pp가 아니다. 저자의 수학적 정의 전체 및 유한 표본 상수를 이 조사에서 확보하지 못해, 이를 TAKT의 숫자 fairness 허용치로 옮기지 않는다(not found).

[확립: 불가분 배분에서도] Gerdus Benadè, Aleksandr M. Kazachkov, Ariel D. Procaccia, Alexandros Psomas, David Zeng(2024), Fair and Efficient Online Allocations, Operations Research 72(4):1438–1452, https://doi.org/10.1287/opre.2022.0332. 저자의 출판사 초록은 최악 입력 adversary 아래 비자명한 공정성과 비자명한 효율 보장을 함께 달성할 수 없는 trade-off를 보고한다. 더 약한 확률 입력에서는 ex-post Pareto 효율과 EF1(한 물품까지 제외하는 질투 없음) 또는 고확률 envy-freeness가 가능하다. 이는 정수 물품을 분배하는 효용 모형이며 조립용 투입재의 생산 결과나 service-floor 보장 자체에 대한 정리는 아니다.

### 3.2 공장별 최소 정시율 제약이 실현 불가능한 접두부

[제안: 정확한 구성 반례] 동일한 2개의 연속 서비스 기회, 각 기회에 1대 차량만 가용. 시점 0에서 A와 B 공장의 주문 각각 하나가 즉시 만기이고, 시점 1에 추가 주문이 A 또는 B 한 곳에만 발생하며 즉시 만기이다. 주문마다 1회 운송으로 완성된다고 가정한다. 공장별 정시율 목표 $\tau_A=\tau_B=0.5$.

| 시퀀스 | t=0 관측 | t=1 추가 주문 | 사후 가능한 정시 선택 |
|---|---|---|---|
| FA | A1, B1 | A2 | B1, A2 |
| FB | A1, B1 | B2 | A1, B2 |

정시율은 $O_p=N_p^{on}/N_p^{due}$. 두 시퀀스 모두 clairvoyant 해는 공장별 0.5 이상이다. 그러나 t=0에서 A를 택한 경우 FA에서 B는 0/1이며, B를 택한 경우 FB에서 A는 0/1이다. 보류하면 시점 0의 둘 모두를 놓친다. 무작위화도 모든 시퀀스에서 확률 1 보장을 하지 못한다. 두 시퀀스를 동일 확률로 제시할 때 어떤 정책도 목표를 모두 충족할 확률이 1/2를 넘지 못한다.

[결론] 온라인 불가능성과 offline 불가능성을 구분한다. 위 사례는 offline feasible이나 online robust infeasible이다. 다른 경우 총 물리 용량 자체가 부족해 offline도 infeasible일 수 있다. 사용자가 이미 공개한 생산 일정에서 두 미래를 구별할 수 있으면 반례는 적용되지 않는다. 출처: 자체 수학적 구성; 문헌 배경 https://doi.org/10.1287/opre.2022.2397.

### 3.3 공정성의 비용과 승수의 한계

[문헌 정의] Dimitris Bertsimas, Vivek F. Farias, Nikolaos Trichakis(2011), The Price of Fairness, Operations Research 59(1):17–31, https://doi.org/10.1287/opre.1100.0865 ; 저자 기관 원고 https://hdl.handle.net/1721.1/69093. 효용 합을 최대로 하는 효율 해 $U^*>0$와 정의된 공정 해 $U^F$를 비교하는 상대 손실:

$$
{\rm PoF}=(U^*-U^F)/U^*.
$$

이는 비용 최소화 비율과 다른 정의다. 해당 문헌의 효용/실행가능 집합 가정을 TAKT에 확인하지 않고 상계를 전이하지 않는다.

[제안: 구성 예] 차량 슬롯 2개, A는 두 개의 독립 주문을 각각 서비스할 때 정지 절감 $M$ CU, B는 슬롯 1개로 1 CU 절감. 공정성 없이 A 두 주문을 서비스하면 $U^*=2M$이고, 두 공장에 각각 1개씩 서비스하도록 강제하면 $U^F=M+1$이다($M>1$). 따라서 PoF=$(M-1)/(2M)$이고 $M$이 증가할수록 1/2에 접근한다. 이는 공정성 자체가 나쁘다는 뜻이 아니라 사용자가 무엇을 우선할지 명시해야 한다는 뜻이다. 반대로 B가 상류 병목이고 그 주문의 납품이 A의 장기 생산을 가능하게 한다면 B의 실제 $U^F$ 기여가 1이라는 가정이 깨진다.

서비스 최소 제약의 정수 모형을 사용한다.

$$
g_p(x)=\lceil\tau_p N_p^{due}\rceil-N_p^{on}(x)\le0,
\qquad
s_p(x)=[g_p(x)]_+ .
$$

$N_p^{due}$는 고정 주문 코호트, $N_p^{on}$은 정시 완료 수, $s_p$는 최소 정시 목표 부족 주문 수다. $C$를 CU 단위의 보정 비용이라고 하면 완화 문제의 한 형태는

$$
L(x,\mu)=C(x)+\sum_p\mu_p g_p(x),\qquad
\mu_p^{+}=[\mu_p+\eta_p g_p(x)]_+.
$$

$\mu_p$는 CU/주문, $\eta_p$는 CU/주문²이다. 이 식은 종단 결과를 평가하는 완화의 예다. 실제 온라인 update에는 미래 완료수를 넣을 수 없다. 현재까지 만기가 지난 고정 코호트 및 보이는 주문만 사용한 서비스 부채로 대체한다. 예를 들어 현재까지 만기 도래 수를 $D_p(t)$, 그중 정시 완료수를 $Y_p(t)$라 할 때 $[\tau_pD_p(t)-Y_p(t)]_+$를 별도 기록한다. 만기 전 주문을 다루는 위험 예측은 명시적 보조 모델이어야 한다. 종단 최소율 제약은 매 틱 현재 비율을 반드시 충족시키라는 제약과 다르다.

[논쟁/한계] 승수 갱신은 일반적으로 soft penalty/쌍대 완화이지 정수 실행 해에 대한 제약 충족 인증서가 아니다. 실현 불가능한 $g_p$가 계속 양수이면 일정 양의 step에서 $\mu_p$는 계속 증가할 수 있다(식에서 직접 도출). clipping을 한다면 발산을 막을 수 있으나 hard floor 보장이 새로 생기지는 않는다. 정지로 인해 이미 due를 놓친 작지는 가격을 올려도 과거의 OTIF를 되돌릴 수 없다. terminal debt 및 infeasibility를 로그로 남겨야 한다.

## 4. (c) 실물에 가까운 재현 실패 및 음성 결과

### 4.1 도크 제약 제거로 다른 문제를 푼 사례 — 가장 중요한 외부 증거

[문헌 재현] Markó Horváth, Tamás Kis(2025), On recent computational results for a dynamic pickup and delivery problem, Memetic Computing 17, Article 27, https://doi.org/10.1007/s12293-025-00462-6 ; 공개 출판본 https://real.mtak.hu/223164/1/03_horvath2025recent_offprint.pdf. 비판 대상: Ying Zhou, Lingjing Kong, Lijun Yan, Yunxia Liu, Hui Wang(2024), A memetic algorithm for a real-world dynamic pickup and delivery problem, Memetic Computing 16:203–217, https://doi.org/10.1007/s12293-024-00407-5.

Horváth와 Kis는 ICAPS 2021 DPDP의 64개 문제에서 공개된 은·동상 알고리즘을 다시 실행했다. 공장당 도크 6개인 원래 문제와 100개로 늘린 문제(차량은 최대 100대로 사실상 무한)를 비교했다. 두 알고리즘의 완화 문제 성과는 Zhou 등의 보고치와 반올림 수준으로 일치했다. 비교 논문의 제약식에서는 유한 도크 제약이 누락되어 있었다. 공개 데이터와 코드로 동일 원래 문제를 풀었다는 해석을 경계해야 하는 구체적 사례다. 인용 논문의 설명과 재현을 요약한 것이며 저자의 의도를 단정하지 않는다.

아래 수치는 Horváth & Kis의 Table 2에서 필요한 일부 행만 옮긴 것이다. 점수는 원래 벤치마크의 거리와 지각 가중 합이며 낮을수록 좋다. TAKT의 CU나 OTIF가 아니다.

| 사례 | 은상 IM: 원본 6 도크 | IM: 변경 100 도크 | 동상 LS: 원본 6 도크 | LS: 변경 100 도크 |
|---|---:|---:|---:|---:|
| Set 1 | 13,676.25 | 13,676.25 | 1,763.83 | 1,763.83 |
| Set 7 | 904,586.31 | 40,785.66 | 1,941,385.33 | 596,060.01 |
| Set 8 | 18,678,529.15 | 75,814.69 | 15,122,816.25 | 1,091,696.33 |
| 8개 set 평균 | 2,559,348.50 | 124,083.14 | 2,238,849.17 | 276,681.76 |

출처: https://link.springer.com/article/10.1007/s12293-025-00462-6, §4 Table 2. 원문은 평균 개선을 약 95%와 88%로 기술한다. 이는 방법을 개선한 효과가 아니라 다른 용량 조건에 대한 같은 알고리즘의 효과다. 작은 Set 1처럼 도크가 병목이 아닐 때 차이가 없으며, 일부 집합에서는 도크를 늘린 휴리스틱 결과가 오히려 나빠진다(예: Table 2 Set 3의 LS). 따라서 완화 문제 최적값은 나빠질 수 없더라도 실제 휴리스틱 성과가 단조 개선된다는 보장은 없다.

재현 자체의 한계도 있다. 저자는 원 논문의 자체 memetic 코드를 공개 확보하지 못했고, 금상 알고리즘은 시간제한 때문에 정확한 동일 결과를 재현하기 어려워 비교하지 않았다. 또한 Set 2의 8개 중 7개 인스턴스에서 은상 코드가 시뮬레이터 기술적 제약으로 실패해 simulate_environment.py 일부 검사를 제거했다고 Remark 2에 밝혔다. 그래서 이 재현 연구까지 완전히 변경 없는 원본 벤치마크 실험이라고 부르면 안 된다. 일부 아주 작은 수치 차이도 Table 2에 있다. 전체 새로운 방법의 무효 또는 논문의 철회가 입증됐다는 의미가 아니다.

[TAKT 직접 적용] 같은 정책에 6→100 도크 대조를 주는 실험과 실제 도크를 유지한 정책 비교를 명시적으로 분리한다. 내부 잠정 결과에서 빈 복귀 제거의 도크 대기는 약 1.7배, OTIF 변화 +3.06pp, 전체 비용 변화 +3.27%의 신뢰구간 [-2.31%,+8.82%]로 방향이 확정되지 않았다(00-PROJECT-BRIEF.md 21행; 15쌍; 공개 URL not found). 이 숫자는 외부 연구의 재현값이 아니지만 도크 경계 검증이 우선이라는 근거다. 전환 전·후 도크 엔진, 정지 장부, 배치 시작 조건이 동일함을 해시와 이벤트 재생으로 확인한다. 위 연구처럼 완화된 제약의 결과를 실제 판 비용으로 표시하지 않는다.

### 4.2 순간 최적해가 단순 배차에 지는 실험

[문헌 실험] Warren B. Powell, Michael T. Towns, Arun Marar(2000), On the Value of Optimal Myopic Solutions for Dynamic Routing and Scheduling Problems in the Presence of User Noncompliance, Transportation Science 34(1):67–85, https://doi.org/10.1287/trsc.34.1.67.12283 ; 저자 기관 레코드 https://collaborate.princeton.edu/en/publications/on-the-value-of-optimal-myopic-solutions-for-dynamic-routing-and-/.

트럭로드 매칭의 동적 수요, 불확실한 이동시간, 모델 추천을 모두 따르지 않는 상황에서 정확한 순간 최적화와 여러 준최적 greedy를 비교했다. 출판사 초록에 따르면 높은 불확실성에서는 순간 최적해의 이점이 작았고, 특정 준최적 방식이 여러 조건에서 더 나은 결과를 보였다. 공개 전문과 정확한 실험 수치표는 이번 조사에서 확보하지 못했다(not found). 이는 primal-dual과 동일 알고리즘에 대한 직접 반증은 아니며, 매 순간 더 잘 푼 대리목적함수가 시스템 전체를 개선한다는 일반화에 대한 반례다.

[문헌 실험] Gianpaolo Ghiani, Emanuele Manni, Barrett W. Thomas(2011 온라인 / 2012 권호), A Comparison of Anticipatory Algorithms for the Dynamic and Stochastic Traveling Salesman Problem, Transportation Science 46(3):374–387, https://doi.org/10.1287/trsc.1110.0374. 단일 무용량 제한 차량의 알려진 고객 위치에 대해 sample-scenario planning과 anticipatory insertion을 비교한 결과, 낮은 dynamism에서 더 계산이 적은 insertion이 시나리오 계획의 성과를 자주 따라잡았다. 정확한 percent 및 계산 시간 표: not found. 이 null/근소효과의 조건은 우리 다차량·조립 판과 다르다.

[제안] 가격 기반 후보는 기존 최적화보다 빠르다는 가정과, 실행 중 불확실성이 크더라도 재계산하면 이득이라는 가정을 분리한다. 후보가 최적화 완료 후에는 더 이상 실행 불가능할 수도 있다. 순수 시뮬레이션 논리 시간 정지형 실험과 실제 wall-clock deadline을 강제하는 실험의 결과를 별도 표기한다.

### 4.3 중앙 최적화 vs 분산/경매 방식의 성능 역전

[문헌 실험] Rinde R. S. van Lon, Tom Holvoet(2017), When do agents outperform centralized algorithms? A systematic empirical evaluation in logistics, Autonomous Agents and Multi-Agent Systems 31(6):1578–1609. 저자 기관 공개 설명: https://set.kuleuven.be/en/about-us/staff/00011946/view?pubsonpage=10&pubtype=journal-article&sortby=popularity ; 선행 저자 기술보고서 목록 CW700(2016): https://www2.cs.kuleuven.be/publicaties/rapporten/CW/2016/ ; 결과 수치 확인: https://set.kuleuven.be/over-ons/personeel/00011946/view?pubsonpage=20&pubtype=thesis-dissertation&sortby=stitle. DOI는 이번 검색에서 확실한 값을 확보하지 못해 not found.

같은 컴퓨팅 제약 아래 centralized OptaPlanner와 dynamic contract-net agent 방식을 동적 PDPTW에서 비교했다. 저자 학위 연구 요약에서 전체 시나리오 평균의 중앙집중 운영비는 분산 방식의 94.2%였지만, medium-to-high dynamism, 높은 urgency, 중간 이상 규모가 함께 있는 경우 112.3%였다. 즉 평균적으로는 중앙 방식이 낮지만 특정 조건에서는 분산 방식이 낫다. 94.2%와 112.3%는 해당 연구의 상대 운영비이며 TAKT에 보장된 개선 폭이 아니다. 분산 경매와 중앙 primal-dual을 같은 방법이라 부르지 않는다.

[조건부 반대 결론] 우리가 모든 생산계획을 미리 알고 있고, 실제 차량 수 및 도크 경쟁이 낮고, 후보 수도 적으며 계산 예산이 넉넉하다면 단순한 중앙 공동 계획을 이길 이유가 없다. 반대로 납기 여유가 짧고 급변 이벤트가 잦으면 빠른 온라인 보정의 가치가 커질 수 있다. 이러한 전이 조건은 연구 가설이며 각각 별도 시험해야 한다.

## 5. 경쟁비, 비용 절감 및 공정성 수치의 오용 방지

[정의] 보상 최대화 문제의 경쟁비 방향은 논문마다 다르다. 여기서는 보상 $V\ge0$일 때

$$
\rho_\pi=\inf_{I:OPT(I)>0}\frac{\mathbb E[V_\pi(I)]}{OPT(I)}
$$

를 ALG/OPT 방향(클수록 좋음)으로 정의한다. 확률 입력의 prophet inequality에서는 기대값 비율 등 별도의 정의를 사용하므로 원문에 맞춘다. Sun 등의 $CR=\sup_I OPT/ALG$는 반대 방향이다. 비용 최소화에서 $C_\pi/C^*$는 또 다른 양이며 $C^*>0$이어야 한다. 근거: https://arxiv.org/pdf/2209.11934 ; https://doi.org/10.1007/s00224-025-10215-0.

[자체 대수] 기준 비용 $C_0=1000$ CU, 최적 비용 $C^*=900$ CU라고 두자. 기준에서의 회피 가능 비용을 $V^*=C_0-C^*=100$ CU, 어떤 알고리즘의 회피 비용을 $V_\pi=0.632V^*=63.2$ CU라 하면 $C_\pi=936.8$ CU, 전체 비용 절감률은 6.32%, 최적 대비 비용 비율은 $936.8/900$이다. 같은 보상 경쟁비가 36.8% 비용 절감이나 63.2% OTIF를 뜻하지 않는다. 이 수치는 문헌 측정값이 아니라 산술 예시다. hold를 매번 새로운 기준으로 잡아 국소 절감을 합하면 $C_0-C_\pi$와 일치하지 않을 수도 있다. 동일 시작 상태와 같은 이후 정책으로 전체 run의 실제 장부를 비교해야 한다.

### 5.1 정량 근거와 전이 금지 목록

| 연구 | 확인된 범위/결과 | 어떤 주장에 대한 반대인가 | 전이 금지 |
|---|---|---|---|
| Bumpensanti & Wang(2020) | FR $\Theta(\sqrt T)$ worst case; IRT $O(1)$; 5,000 시간 단위, 1,000 경로, b 0.5–2 | 자주 재계산하면 보편적으로 손실이 줄어든다 | 점근 regret 차수→트럭 비용률 변환 금지; https://arxiv.org/pdf/1802.06192 |
| Sun et al.(2022/2023) | $O(\ln(\alpha\theta))$ 상계, 해당 모형 $\Omega(\ln(\alpha\theta))$ 하한 | 재사용만 하면 일정한 우수한 경쟁비 | 확정 점유기간과 작은 요청 가정; https://arxiv.org/pdf/2209.11934 |
| Jiang et al.(2025) | 누적 오차 budget에 의한 regret 하한 | 예측 오류가 커도 online dual로 회복 | 독립 입력·convex compact 등 가정; https://arxiv.org/pdf/2012.06961 |
| Sinclair et al.(2023) | 공정성 허용 $L_T$와 효율 손실의 trade-off | 미래 수요 몰라도 완벽한 공정/효율 동시 보장 | envy→OTIF 변환 금지; https://doi.org/10.1287/opre.2022.2397 |
| Horváth & Kis(2025) | 6 vs 100 도크, 64개 instance, 평균 약 95/88% 차이 | 비교 벤치마크의 제약이 같다는 전제 | 완화된 문제→실제 제조 물류 금지; https://doi.org/10.1007/s12293-025-00462-6 |
| van Lon & Holvoet(2017) | 중앙/분산 평균비 94.2%와 특정 조건 112.3% | 단일 알고리즘 유형의 우월성 | 비용 항목 및 규모 다름; https://set.kuleuven.be/over-ons/personeel/00011946/view?pubsonpage=20&pubtype=thesis-dissertation&sortby=stitle |
| Powell et al.(2000), Ghiani et al.(2012) | 높은 불확실성에서 준최적 역전, 낮은 dynamism에서 단순법이 종종 유사; 정확한 수치 not found | 복잡성과 순간 최적화가 항상 유리 | 운송 모형/계산 예산 다름; https://doi.org/10.1287/trsc.34.1.67.12283 ; https://doi.org/10.1287/trsc.1110.0374 |

### 5.2 평가 장부가 좋아졌다는 착시를 제거

[내부 잠정 및 대수적 감사] 기존 Q136 일반 조사 및 내부 brief에서 확인한 문제는, 작지 완료 시에만 지각이 부과되므로 미완료를 늘린 정책이 지각 비용에서 유리해질 수 있다는 것이다. 사용자 정의의 비용 보정 보조지표를 유지한다. 원본 장부는 수정하지 않고 독립 재집계한다.

$$
C_{\rm late,exposure}=\sum_{j:r_j\le H}u_jq_j[\min(C_j,H)-d_j]_+.
$$

$H$는 종료 틱, $r_j,d_j,C_j$는 release, due, 완료 틱(미완료는 $+\infty$), $q_j$는 주문 수량 [개], $u_j$는 CU/(개·틱)이다. release≤due 및 전량 작지 완료 비용 가정. 이 보조 비용에는 종료 뒤의 미래 손실이 포함되지 않는다.

[제안: 이번 관점에서 추가되는 공격 시험] 정책의 평가 창을 $W$로 잡고 실제 효과가 $W+1$틱에 처음 나타나는 납품을 만든다. 현재 가치가 0이라서 배차가 기각되고 이후 정지 손실이 발생하면 이는 terminal/짧은 lookahead의 실패다. 같은 후보의 실제 비용 차이와, 평가 창을 변경한 값의 순위 변동을 기록한다. 반대로 너무 긴 예측 창의 추정오차로 불필요한 운송이 증가하는지도 시험한다. 정지/지각 단위를 바꾸거나 분모의 작지 코호트를 정책별로 변경하지 않는다. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q136/webgpt.md 및 사용자 정의; 외부 실측 terminal value not found.

## 6. (d) 공개 자료, 코드와 라이선스 — 무엇을 재현할 수 없는가

기존 일반 조사의 ORTEC 및 OR-Tools와 다른 자료 위주로 선택했다. 공개라는 사실과 데이터 재배포·상업 이용 권리는 다르므로 코드와 데이터 라이선스를 구별한다.

| 자료와 출처 | 확인한 접근 조건 | 재현 가능한 부분 | 재현 불가능하거나 주의할 부분 |
|---|---|---|---|
| Huawei ICAPS 2021 DPDP 공식 시뮬레이터 https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition | README에 MIT 명시; 실제 원본 주문 데이터에 대한 별도 권리 및 모든 대회 제출 코드의 권리는 not found | 공장, 주문, 도크, 트럭 경로 상태; 원본 vs 도크 완화 | 조립 BOM, 내부 생산 정지 원가, TAKT 공정성 SLA는 없음/확인 not found |
| Horváth & Kis(2025) 공개 비교 https://doi.org/10.1007/s12293-025-00462-6 ; https://competition.huaweicloud.com/information/1000041411/Winning | 논문 공개, 기관 사본 CC BY 표시 https://real.mtak.hu/223164/ ; 수상 코드 링크는 논문이 제시, 개별 사용조건 not found | Table 2 도크 차이 및 비교 논문의 제약 누락 검증 | Set 2 기술 예외, 금상 실행 시간 및 비공개 MA 재현 불가 |
| Sinclair 등 저자 코드 https://github.com/seanrsinclair/Online-Resource-Allocation | README에 MIT 명시, 공개 소스; 별도 의존성 및 실제 식품은행 원시 데이터 권리 not found | Guarded-Hope 계열, 선형·비선형 효용, perishing, fairness trade-off | 자동차 조립 정지/트럭 운행 및 법규 미포함 |
| RinSim, van Lon & Holvoet(2012), IEEE SASO pp.231–232 https://rinsim.rinde.nl/about/ ; https://rinsim.rinde.nl/ | Apache-2.0; 공개 소프트웨어 | 이산시간 및 실제시간 실험, 동적 event 시나리오, pickup-delivery 제약 | TAKT 생산 모델이 아니라 별도 routing 검증; 벤치마크 데이터 권리 별도 |
| Dongjin Jeong, Junjae Chae(2024), Mendeley Data v1 https://doi.org/10.17632/5h526jk8j9.1 ; https://data.mendeley.com/datasets/5h526jk8j9/1 | CC BY 4.0 명시 | replication별 360 주문; timely/within ratio 및 dynamism, JSON 현재 주문 정보 | 기존 차량 스케줄과 위치는 기존 정책의 결과일 수 있음. 새 정책은 currOrder 중심으로 입력을 구축하고 차량 상태는 자체 재생성 |
| Routific routing quality benchmark https://github.com/routific/route-quality-benchmark | 코드 Apache-2.0, public-benchmark 데이터 CC BY-NC 4.0, OSM 귀속 조건 명시. Routific v3 엔진 자체는 저장소에서 실행 불가 | 같은 여행시간 행렬로 공개 solver의 거리·workload 등 비교 | 비상업 조건; 정적 routing 데이터가 온라인 생산 장부를 검증하는 것은 아님; proprietary 엔진 재현 불가 |

[제안] 각 자료를 실제 사용하기 전에 정확한 commit/version, LICENSE, 원본 입력 sha256, 데이터 변경 patch, solver/시뮬레이터 시간제한을 기록한다. 논문 결과를 다시 실행하는 일과 TAKT에서 적용 가능성을 검증하는 일은 분리한다. 이번 조사에서는 다운로드 안내 및 공개 코드 README·논문을 확인했지만, 코드를 설치하거나 64개 실험을 직접 재실행하지 않았다. OEM별 실제 부품 BOM, 납품·도크 상태, 작지 만기 및 라인정지를 연결한 공개 benchmark와 사용조건: not found.

## 7. (e) 반증 중심의 TAKT 시험 — 일반 보고서의 실험에 추가할 것

### 7.1 우월성 주장을 먼저 쪼갠다

이 보고서는 기존 일반 조사 A0–A5 팔을 대체하지 않는다. 아래 부가 실험은 가격 알고리즘에 좋은 결과가 나오지 않을 조건을 의도적으로 찾는 것이다. 외부 이론을 직접 반증하는 실험은 아니다.

| 팔 | 내용 | 확인하려는 가설 |
|---|---|---|
| C0 | 동결 현행 dispatch(기준판 A0) | 실제 개선 상대 기준 |
| C1 | 동일 후보와 joint cost 평가, $\lambda=\mu=0$(A1 대응) | 가격을 빼도 조립 묶음 개선이 충분한가 |
| C2 | C1 + 고정/rolling 자원 가격만 | bid-price 자체의 추가 가치 |
| C3 | C2와 동일 기능, 매 결정 갱신 vs 드문 갱신+히스테리시스 | 빠른 업데이트가 과잉반응하는가 |
| C4 | C2 또는 검증에서 고른 C3 + 공정성 승수 | 최소 서비스가 실제로 좋아지는가 |
| C5 | 동일 후보집합에 대한 정수 공동 선택, 하드 물리 검증 | 가격만으로 공동 선택을 대체할 수 있는가 |
| O | 소형판만 exhaustive/MILP oracle, 실제 미래 입력 허용 | 구현 검증용 하한/상계; 온라인 정책에 사용 금지 |

C2–C4의 가치 평가, 후보 생성 수와 wall-time budget은 C1과 동일하게 설정하고 실제 사용 자원 차이도 기록한다. C5가 시간제한을 초과하면 incumbent 및 fallback을 기록한다. C0에 더 적은 CPU를 주거나 실제 상태를 다르게 제공하지 않는다. C1에 C2와 같은 후보 수를 주는 비교와, 같은 wall-time을 제공하고 남는 계산으로 후보를 더 볼 수 있게 하는 비교를 각각 실시한다. 모든 팔에서 현행 물리/법규 및 기존 예약 제약은 동일하다.

### 7.2 소형 결정론적 반례 세트

아래 값은 문헌에서 측정된 자동차 수치가 아닌, 계산 가능한 구성 입력이다. 각 시험은 정책의 검증 가능한 구체적 결과와 실패 분류를 가진다.

| ID | 구성/실행 규칙 | 기대값 또는 관측 | 실패 시 기각할 주장 |
|---|---|---|---|
| K1 | §2.1 AB, BC, AC 묶음, 단위 자원 | LP 1.5, 정수 1; fractional 0.5 계획 실행 금지 | LP=정수 실행 가능한 해 |
| K2 | §2.6 동일 접두부 후 가치 1/M 요청; 첫 due를 놓치면 회복 불가 | 동일 접두부의 첫 결정 동일; 결정론적 불리한 시퀀스 존재 | 미래정보 없이 항상 일정 보상률 |
| K3 | §3.2 FA/FB, 공장별 floor 0.5 | 두 사후 해 feasible; 온라인의 강한 보장 불가; 위반은 감지 | 모든 floor 달성 보장 |
| K4 | 두 투어가 각각 같은 도크 1개를 같은 슬롯에 예약 | 적법한 순차 입고, 대기 후 실제 납품시간으로 조립 시작 | 가격이 높으면 하드 충돌도 해결 |
| K5 | 가용 트럭 2대, 하나는 먼 위치/의무 휴식, 현재 수락은 근거리만 가능 | 동일 총량이 다른 상태에서 가격/실행가능성이 달라짐 | 전체 truck-tick 수가 충분한 상태 |
| K6 | 낮은 순가치 후보가 조립 필수품 한 개를 먼저 운송, 다음 운송으로만 완성; 창 W와 W+1 | 실제 전체 run의 joint 가치와 창별 예측 순위를 기록 | 짧은 rollout 항상 올바름 |
| K7 | 동일 평균 요청수, 고가치/저가치의 순서만 뒤집은 두 tape | 예측 동일 시 접두부 결정 동일; 순서로 성과 역전 가능 | i.i.d./random-order 결과의 무조건 전이 |
| K8 | 원본 도크 수와 사실상 무한 도크, 기준 정책 그대로 | 동일 도크 설정 내 재현성, 변경 설정의 차이는 별도 | 다른 제약의 결과를 직접 비교 |
| K9 | 동일 due, 한 작지는 종료 전 늦게 완료, 다른 것은 미완료 | 현행 close-only와 exposure의 방향이 다를 수 있음 | 현행 지각 비용 단독으로 우수성 판단 |
| K10 | 수요량/장부 동일, 후보 평가 계산비용을 wall-clock으로 지연, 지연 후 도크 상태 변화 | 재검증 또는 적법한 fallback, 불가능 계획 실행 0 | 논리 시간에서의 최적화가 곧 실시간 가능 |
| K11 | 서비스 하한 infeasible(예: 1슬롯·2공장 각 1 due, 둘 모두 100% 요구) | offline 정수 infeasible, 양의 서비스 부족 및 설명; 승수 overflow 없음 | dual update 자체가 실행가능성을 만듦 |

K1–K3은 자체 구성 수학 반례, K4/K8은 https://doi.org/10.1007/s12293-025-00462-6, K5는 https://arxiv.org/pdf/2209.11934, K6–K7은 https://arxiv.org/pdf/2012.06961 및 사용자 장부, K9는 사용자 정의, K10은 https://doi.org/10.1287/trsc.34.1.67.12283 ; https://doi.org/10.1287/trsc.1110.0374, K11은 https://doi.org/10.1287/opre.2022.2397 에서 착안했다. K4–K11의 실제 수치 결과는 아직 not found(미실행).

### 7.3 동적 스트레스와 held-out

[제안] 기존 조사에서 Spartanburg를 최종 hold-out 후보로 잡았으나 과거 정책 개발에서 이미 사용했을 수 있다. 독립성 확인 없이 새 사례라고 부르지 않는다. 이번 비판 시험은 별도의 봉인된 구조 변형을 추가한다. 기존 설계보다 많은 시나리오를 전부 탐색하지 말고, 아래의 변수를 학습에서 범위 결정 후 단일 검증에서 동결한다.

- 국소 도크 용량: 기준 실제 도크 수, 가능한 경우 기준-1(최소 1), 기준+1 및 진단용 충분히 큰 도크(원래 문제와 혼합 금지).
- 동시 부품 shortage: 단일 부족 vs 동일 공장에 두 부족 vs 두 공장의 공동 부품 경쟁.
- $q_{\rm local}=\max_{a,r}(w_{ar}/C_r)$: 후보가 차지하는 특정 시간/공간 용량 최대 비율. $q_{\rm local}$이 1에 가까운 케이스와 작은 케이스를 구분한다.
- disclosure: 현재 알려진 production schedule 그대로, 허용되는 미래 release 은폐 스트레스, 사후 oracle(평가만).
- 예측: 정확한 합성 분포 vs 수요가 교대 끝에 몰리는 동시 요청 vs 주행/도크 지연의 동시 변동. 외생 이벤트의 총량 및 수요 코호트는 가능한 한 유지한다.
- 기간: 현재 8.6일 기준과 진단용 종료 시점 변경·고정 drain rule. 목적함수 변경을 정책 효과로 혼동하지 않는다.
- urgency: 요청 공개~마지막 출발 가능 시간 사이 여유를 사용한다. $slack_j=d_j-t_{\rm disclosed}-\widehat \ell_j$ [tick]; $\widehat\ell_j$는 추정 운송+필요한 생산시간. 음수는 추정상 이미 어려움을 의미하지 실제 불가능성 인증이 아니다.

기준 Leipzig와 다른 기존 판을 학습/검증에 사용하되, 정말 미사용인 경우 Spartanburg 또는 신규 변형판을 hold-out으로 사용한다. 예시 신규 변형은 특정 핵심 조립 노드에 2개 상호보완 상류 경로, 도크 용량 1 감소 및 비동기 release burst가 공존하는 구조다. 구체적 변경 가능한 설정은 실제 엔진을 확인 후 사전등록한다(이 변형의 실행 가능성과 과거 사용 여부 not found). 기존 훈련/검증 시드 범위(일반 조사)를 재사용해 동일한 기준을 유지하되 새 hold-out 시드는 과거와 중복되지 않는지 검사한다. 예시로 학습 30쌍/검증 30쌍과 봉인한 독립 신규 30쌍에서 시작하고, 검정력은 학습 분산과 사전 승인 효과폭에 맞춰 정한다. 30쌍은 임의 제안이지 충분성 보장이 아니다.

같은 시드 정수만으로 같은 외생 과정임을 선언하지 않는다. 기존 일반 조사에서 제시한 외생 tape를 그대로 쓰고 미공개 미래 tape는 별도의 oracle 권한에 둔다. 정책마다 다르게 발생하는 내생 상태는 정상적인 정책 결과다. 테스트 중 허용 조건을 바꾼 경우 새로운 연구 번호 또는 변형판으로 기록한다.

### 7.4 별도의 실패 원인 로그

[제안] 원본 일반 보고서 로그에 아래 필드를 더한다. 소형판은 각 이벤트마다 정수 oracle의 결과를 보관한다.

- input_config_hash, dock_capacity_hash, ledger_version, legal_rule_hash, candidate_generator_hash, external_tape_hash, wall_clock_budget, solver_version
- state_tick, observation_cutoff_tick, dispatch_commit_tick, deadline_ms, calculation_ms, fallback_reason, reservation_invalidated
- candidate_id, bundle_member_ids, estimated_value_CU, price_sum_CU, joint_realized_delta_CU (사후 분기만), local_resource_key, local_capacity, utilization, remaining_slot, value_density_est
- lp_objective, integer_incumbent, valid_bound, gap, tie_count, price_vector_delta, binding_constraints
- floor_target, frozen_due_count, timely_count, due_missed_count, unmet_floor_orders, shadow_price_clipped, offline_floor_feasible (사후), hard_violation_count

$g_{\rm LP}=(V_{\rm LP}-V_{\rm IP})/V_{\rm IP}$는 두 값이 동일한 정적 최대화 모형에서 $V_{\rm IP}>0$일 때만 integrality gap의 진단값이다. MIP solver가 미증명 incumbent를 내놓으면 그것을 최적값으로 표시하지 않는다. 시간제한으로 gap이 남은 offline optimum은 상/하한 구간으로 기록한다. 다른 목적·제약의 LP objective를 실제 전체 장부 하계로 보고하는 것은 금지한다.

가격 변화 진단 $J_e=\|\lambda_{e+1}-\lambda_e\|_1$은 서로 다른 단위의 가격을 그대로 합산하지 않고 자원별 고정 정규화 후 계산한다. 가격이 커졌는데 실제 다음 기간의 부족이나 비용 차이를 예측하지 못하면 모델 설명이 실패한 것이다. 동률이 많아지는지, 반복 재계산 후 후보가 번갈아 선택되는지, 어느 공장이 한계 효과를 독점하는지 기록한다.

### 7.5 판정: 불확실과 명백한 실패를 구분

동일 판·시드에서 가격 추가의 가치와 공정성 추가의 가치를 별도 평가한다. $C$는 동일 장부(현행/보조 exposure 둘 다), $O$는 고정 코호트 정시율, $s_p$는 부족 주문 수. 각 seed $i$에 대해 다음 짝 차이를 계산한다.

$$
\begin{aligned}
d_i^{price}&=C_i(C2)-C_i(C1),\\
d_i^{fair}&=C_i(C4)-C_i(C2),\\
d_i^{short}&=\sum_p s_{pi}(C4)-\sum_p s_{pi}(C2),\\
d_i^{O}&=100[O_i(C4)-O_i(C2)]\quad{\rm pp}.
\end{aligned}
$$

C4의 부모 팔이 C3로 선정되면 식의 C2를 해당 동결 팔로 대체한다. 비용 단위 차이의 효과도 공개하되 기존 판정 계약이 상대 비용 bound라면 그 사전 정의를 주 판정으로 유지한다. 독립 시드 짝을 표본 단위로 하고, 틱/작지/공장을 독립 반복으로 세지 않는다. 짝 평균 신뢰구간, 효과 크기와 원시 짝 분포를 공개한다. 사전등록한 주 비교에만 확인적 판단을 내리고 여러 스트레스에서 찾은 부정적 결과는 입력 조건과 함께 탐색적 반례로 기록한다.

[제안 판정표] 수치 bound/margin은 기존 프로젝트의 판정 계약을 우선한다. 계약의 구체 값은 이번에 확인되지 않았다(not found). 일반 조사의 임의 +1%, -0.5pp 등을 승인된 기준처럼 취급하지 않는다.

| 관측 | 결정 |
|---|---|
| C2의 짝 비용 차이 CI 하한이 승인된 악화 허용치보다 높음 | 가격의 추가 가치/비열등 주장 반증. 가격 제거 또는 재설계 |
| C2가 C1보다 나은 점추정이나 CI가 넓고 계약의 비열등 기준도 미충족 | 판정 보류. 효과 없음이 증명된 것은 아님 |
| C3의 빈번 갱신이 드문 갱신보다 확실히 나쁘고 가격 변동/동률이 집중 | 과잉 갱신 가설 채택; 해당 조건에서 갱신 빈도 축소 |
| C4가 서비스 부족을 줄이지 않고 비용 증가 또는 다른 공장 악화 | 공정성 승수의 해당 설계 채택 금지 |
| C4가 평균 floor는 개선하나 단일 판에서 hard floor를 위반 | hard 보장 주장 반증. soft 개선과 구분 |
| offline floor가 불가능 | 정책간 fairness 승수 비교의 실패와 물리 infeasible을 구분; 목표/공급 조건 재검토 |
| C5만 소형 정수 oracle에 접근, 가격 방식은 실패 | 중앙 공동 선택이 필요한 조건 발견 |
| hold-out에서 기존 방법 또는 C1만 우수 | 전체 BPD의 일반화 가설 기각; 유효한 단순 부분만 채택 가능 |
| 계산 시간 제한을 넘기거나 대부분 fallback, 예약 재검증 누락 | 실시간 가능 주장 기각; 원가 개선이 있어도 배포 금지 |
| 도크/작지/법규 hash 불일치 또는 미래 난수 유출 | 해당 비교 전체 무효. 좋은 결과도 폐기 |

법규 위반, 음수 재고, 도크 과예약, 새로운 blocked work order의 판정은 기존 프로젝트 계약과 동등하게 hard gate로 둔다. 종료 미완료를 누락하는 장부에서만 개선된다면 별도 실패 유형으로 분류한다. paired 검정의 배경은 기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q136/webgpt.md)의 CRN 방법이며, 위 수치와 판정 구조는 문헌의 산업 규격이 아닌 반증 시험 설계다.

## 8. 조사 한계와 반대 결론의 경계

| 확인하려고 한 항목 | 확인 결과 |
|---|---|
| 동일 30초 틱, 8.6일, 자동차 조립·재사용 차량·공정성 통합 문제에서 primal-dual의 보편 경쟁비 | not found |
| 위 통합 알고리즘이 현업에서 실패한 OEM별 독립 재현 및 원시 로그 | not found. Huawei DPDP 재현은 인접 문제에 대한 직접 증거이지 TAKT 자체의 재현은 아님 |
| 독립적인 대규모 null-result 메타분석 | not found. 개별 실험의 근소 효과·역전 및 반례를 보고함 |
| TAKT에 맞는 신뢰 가능한 실제 가치밀도 및 duration ratio, fair SLA, $\eta$ step의 범위 | not found |
| 후속 생산이 포함된 진짜 장부의 terminal value와 도크 용량별 비용 효과 | not found |
| 기존 webgpt.md | GitHub master에서 열람 완료, 출처 목록과 방법을 확인하고 새로운 문헌 위주로 구성 |
| 출판된 전문 열람 범위 | Horváth & Kis 및 Zhou 출판사 전문, Bumpensanti & Wang, Jiang et al., Bikhchandani & Mamer 공개 원문 텍스트, Sun 등 공개 학회 요약 원문, Fotakis 등 preprint 본문 확인. 일부 PDF 화면 호출은 cache miss였으며 해당 부분은 텍스트와 출판사 HTML을 근거로 했다. Sinclair, Benadè, Powell, Ghiani 등은 공개 초록/기관 설명 중심이므로 확인 못 한 수치·정리 조건을 추정하지 않았다 |
| 공개 코드 재실행, 독립 검증 | not found / 이번 조사에서 미실행 |
| 실제 기존 파일의 실험 실행 여부나 코드 변경 | 하지 않음. 신규 보고서 외 변경 없음 |

반대 결과는 조건에 한정한다. 충분한 사전정보, 작은 단위 요청, 국소 자원 여유, 안정된 수요, 신뢰 가능한 계산 시간, 정수 해를 검사하는 중앙 조정, 실현 가능한 서비스 목표가 있다면 가격 방식이 도움이 될 수 있다. 그러나 조건이 있다고 가정만 하는 것과 실험으로 확인하는 것은 다르다. 이번 보고서의 선택 사항은 신규 hold-out 구조, 공정성을 주문 코호트별 service-floor로 평가하는 구성, 소형 반례 값, 팔 정의다. 사용자 승인된 운영 목표나 실측값으로 취급하지 않는다. 본 조사에서 시뮬레이션 실험을 새로 수행한 것은 아니므로 실제 비용 절감, 정시율 개선, 실행시간에 대한 결과는 not found.

## 9. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것

| TAKT에서 바꿀 것 | 반대 증거 원문 URL |
|---|---|
| 가격만으로 정수 묶음을 확정하지 말고, 최소 AB/BC/AC 반례와 공동 정수 선택 검사 | https://doi.org/10.1006/jeth.1996.2269 ; https://arxiv.org/abs/2512.16570 |
| 총 fleet가 아니라 위치·도크·시간별 유효 용량과 기간/가치밀도 범위 확인 | https://doi.org/10.1145/3570618 ; https://arxiv.org/pdf/2209.11934 |
| 빈번한 가격/LP 갱신을 자동 채택하지 말고 퇴화 근처 sweep과 드문 갱신 비교 | https://doi.org/10.1287/mnsc.2019.3365 |
| 접두부가 같은 예측오류·동시 수요를 별도 봉인하고 사후 oracle 접근 차단 | https://doi.org/10.1287/mnsc.2020.03850 ; https://doi.org/10.1287/trsc.1060.0147 |
| 공정성 하한의 offline/online 불가능성을 구분하고 부족 주문, 비용 손실을 동시에 보고 | https://doi.org/10.1287/opre.2022.2397 ; https://doi.org/10.1287/opre.2022.0332 ; https://doi.org/10.1287/opre.1100.0865 |
| 도크/시간/장부/법규 제약 해시 봉인; 원본 대 완화 판을 혼합하지 않음 | https://doi.org/10.1007/s12293-025-00462-6 |
| 가격 없는 묶음 정책을 강한 기준으로 유지하고 동일 wall-time 비교 및 fallback 측정 | https://doi.org/10.1287/trsc.34.1.67.12283 ; https://doi.org/10.1287/trsc.1110.0374 |
| 평균 성과만 보지 않고 urgency·dynamism·규모에 따른 역전 조건 공개 | https://set.kuleuven.be/over-ons/personeel/00011946/view?pubsonpage=20&pubtype=thesis-dissertation&sortby=stitle |
| 공개 데이터는 제약·라이선스 확인 후 부분 검증에만 사용 | https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://github.com/seanrsinclair/Online-Resource-Allocation ; https://rinsim.rinde.nl/about/ ; https://doi.org/10.17632/5h526jk8j9.1 |
