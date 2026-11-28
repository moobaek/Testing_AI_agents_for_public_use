---
id: X032-webgpt
question_id: X032
domain: simulation-evaluation
source: webgpt
title: 희귀 연쇄 정지의 확률 추정
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #9 — 평균 비용이 좋아도 드물게 발생하는 대규모 정지 위험을 놓치지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X032 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X032 연구 보고서 — 유한 시간 물류망의 희귀 연쇄 품절 확률을 왜곡하지 않고 추정하는 방법

조사일: 2026-11-28. 방법: 일반 웹 검색, 출판사·저자 원문 및 공개 구현 문서 확인, 소형 모형의 독립 반복 수치 실험. Deep Research 미사용.

## 0. 요약 및 적용 범위

**결론:** 연쇄 품절을 많이 재현하는 것과 실제 운용 분포에서 연쇄 품절이 일어날 확률을 정확하게 추정하는 것은 다른 문제다. 먼저 사건·관측기간·초기조건·운용 모집단을 고정하고, 일반 Monte Carlo(MC)를 기준으로 유지한다. 변경한 난수 분포의 확률비를 알면 중요도 표본추출(importance sampling, IS), 중간 상태에서 원래 분포의 조건부 미래를 다시 생성할 수 있으면 분할(splitting)을 적용한다. 두 방식 모두 분산 감소가 자동 보장되지는 않는다. 특히 여러 실패 경로 가운데 하나만 가속하면 관측된 표준오차가 작아도 과소평가할 수 있다. 근거: Glasserman & Wang (1997), Annals of Applied Probability 7(3), 731–746, https://drupalgsb-dev.cc.columbia.edu/sites/default/files-efs/pubfiles/4272/glasserman_wang.pdf ; Bréhier et al. (2016), Annals of Applied Probability 26(6), 3559–3601, https://doi.org/10.1214/16-AAP1185 .

이 보고서의 **자체 실행 예제**는 정확한 확률을 아는 두 네트워크에서 독립 실험 500회씩 비교했다. 공통 충격 경로를 금지한 잘못된 IS는 확률을 약 33.4% 낮게 추정했고 95% 명목 신뢰구간의 실제 포함률은 0%였다. 공통 충격의 확률을 건드리지 않는 단순 분할은 평균적으로는 정확하지만 실제 포함률 39.4%에 그쳤다. 반면 모든 실패 경로를 포함하는 IS는 두 예제에서 각각 95.0%, 94.6% 포함률을 보였다. 이는 아래 §6의 자체 구성 모형·코드·실측 결과이지 실제 자동차 공장의 실측치 또는 논문 수치를 재현한 것이 아니다.

### 0.1 전제 및 증거 표기

- [확립] 명시된 조건 아래 수학적 항등식·증명 또는 1차 연구로 뒷받침되는 결과.
- [관행] 문헌에서 쓰이는 실무 방식으로서 개별 문제에서 성능이 보장되지 않는 것.
- [쟁점] 적용 조건, 진단 한계, 일반화가 문제인 것.
- [제안] 본 연구가 TAKT에 권하는 설계 또는 합격 기준; 채택된 프로젝트 규칙이나 외부 표준이 아니다.
- [자체 계산/실험] 명시한 가상 분포에서 직접 도출 또는 실행한 결과. 외부 현장 수치가 아니다.
- not found: 이번 검색·접근에서 요구한 근거를 발견하지 못했거나 원문 확인을 못한 것. 부존재를 증명하지 않는다.

프로젝트 내부 자료 00-PROJECT-BRIEF.md(2026-11-28)의 설명에 따르면 EU-LEIPZIG 판은 24,780틱, 1틱=30초이고 공급·부품·조립공장 및 트럭의 유한 기간 운행을 모의한다. 조립은 모든 BOM 부품이 있어야 시작할 수 있고 상태 저장·복원 및 분기 재실행 기반이 있다고 보고되어 있다. 따라서 정확히 24,780×30/86,400=8.6041667일이다. 내부 자료는 공개 URL not found; 이 기술적 배경은 내부 잠정 설명이며 구현 소스 감사 결과가 아니다. 기존 판들의 실제 사건 분포, 고장 발생률, 공통 충격 및 상관계수, 현장 관측 확률은 not found. 아래는 현재 코드가 이를 보장한다고 가정하지 않는다. 정책의 의미는 배차·보충·재고·공장 운영의 고정된 규칙으로 한정한다.

### 0.2 지정 시드 문헌 검증

| 문헌 | 서지 및 확인 내용 | 접근 상태 |
|---|---|---|
| S1 | Yuan-Lu Bai, Zhi-Yuan Huang, Henry Lam, Ding Zhao (2025), Black-Box Rare-Event Simulation for Safety Testing of AI Agents: An Overview, Journal of the Operations Research Society of China 13(3), 750–774. DOI https://doi.org/10.1007/s40305-025-00585-0 ; https://www.jorsc.shu.edu.cn/EN/Y2025/V13/I3/750 | 출판사 원문 페이지의 초록·서지·참고문헌 확인. 공유 PDF 및 DOI 전체 본문 접근 실패: full text not found. 초록 이상의 세부 수치는 이 논문에서 인용하지 않음. |
| S2 | James L. Beck, Konstantin M. Zuev (2015 저자 공개판), Rare-Event Simulation, Handbook of Uncertainty Quantification, Springer. https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; https://doi.org/10.1007/978-3-319-11259-6_24-1 | PDF 본문, MC/IS/부분집합/분할 및 Table 1 확인. PDF 페이지 이미지 요청 실패, 텍스트 추출본으로 수치 확인. 저자 공개판의 표기 연도 사용. |

추가로 생산재고, 유통망, 다중 실패 경로, 이산시간 분할의 불편성, 신뢰구간, ESS, 공개 코드와 정확 모형 검증 도구를 검색했다. 2025 리뷰만으로 결론을 내리지 않고 각각 원저자 논문·출판사 페이지에 연결했다.

## 1. 무엇의 확률인가: 모집단·기간·실패사건

### 1.1 유한 시간 경로의 확률

[확립] 동적 시스템의 기간 내 임계 초과는 최초 도달(first passage) 문제로 정의할 수 있다. 근거: Beck & Zuev (2015), Handbook of Uncertainty Quantification, §1, https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

[제안] 고정 정책 \(\pi\), 판 \(b\), 초기조건 \(X_0\), 원래의 운용 확률법칙 \(P_b\)를 지정한다. 이산시간 경로는 다음과 같이 표현한다.

$$
X_{t+1}=F_{b,\pi,t}(X_t,U_{t+1}),\qquad t=0,\ldots,T-1.
$$

\(t,T\): 틱 인덱스와 관측 종료 틱(정수); \(\Delta t=30\)초/틱; \(X_t\): 재고(품목별 수량), 공장·차량·도크·작지·운전시간·고장·날씨 상태 및 예정 이벤트 등; \(U_t\): 외생 확률입력; \(F\): 시뮬레이터 전이 함수. 종료 틱에서 발생한 사건까지 포함할지, 이벤트 순서를 어떻게 판정할지 사전 선언한다. 여기서는 상태 \(t=0,\ldots,T\) 및 구간 \(t=0,\ldots,T-1\)의 비용·정지를 구별하고 종료 상태의 최초 도달은 포함한다.

품절을 재고 0 자체로 정의하지 않는다. 필요한 부품이 부족하여 실제로 생산 가능한 수요를 충족하지 못한 경우를 구별한다.

$$
S_i(t)=\mathbf1\{\text{작지 수요 있음, 라인 시작 가능, 필요한 BOM 중 적어도 하나 부족}\}.
$$

\(i\): 생산 노드, \(S_i\): 무차원 0/1. 공장 \(i\)가 시간구간 \([t,t+1)\)에서 품절로 정지하는지 표시한다. 설비 고장/정상 휴식/수요 없음은 별도 코드로 처리한다.

[제안] 연쇄성은 단순 동시 품절과 별도로 판정한다. 재고 소진, 공급 미이행, 예정 운송 실패, 하류 배치 미개시의 사건 연결을 그래프에 기록한다. 동일한 원인에 노출된 두 공장은 공통원인 동시 품절이지 자동으로 전파된 연쇄라고 간주하지 않는다. 공통 충격에서 시작해 이후 하류 전파가 관찰된 경우는 공통원인과 전파를 모두 기록한다. 현재 수량 재고에 물리적 로트 ID가 없다면 장부상의 수량 귀속은 물리 추적이 아님을 명시한다.

$$
D_i(t)=\sum_{s=0}^{t-1}S_i(s),\quad
L(t)=\sum_iD_i(t),\quad
C(t)=\text{관측 시점까지 연결된 전파 사건의 최대 깊이}.
$$

\(D_i\): 공장별 누적 정지틱, \(L\): 공장·틱, \(C\): 경로의 전파 간선 수(정수). \(B(t)\)는 연결된 연쇄에서 기준 이상 정지한 공장 수라고 하자. \(d_*,b_*,c_*,\ell_*\)는 사전 선택한 운영상 임계다.

$$
A_T=\{\exists t\le T:\ B(t)\ge b_*,\ C(t)\ge c_*,\ L(t)\ge\ell_*\},\quad
\tau_A=\inf\{t:A_t\},\quad p_{b,\pi,T}=P_b(\tau_A\le T).
$$

예시 계약(임의값, 보편 기준 아님): 2개 이상의 연결된 생산노드, 전파 간선 1개 이상, 연결 노드마다 20틱 이상의 누적 품절 정지, 전체 40공장·틱 이상. 20틱=10분. 실제 승인 임계 not found. \(B\)는 \(D_i\ge d_*\)인 동일 전파 성분의 노드만 세고, 필요하면 \(L\)도 해당 성분으로 제한한다. 하나의 경로에서 여러 번 연쇄가 발생해도 \(A_T\)는 1회로 센다. 심각도(공장·틱, 미생산 수량, 지각 비용)는 별도 연속 결과다.

| 값 | 정의 | 단위/분모 |
|---|---|---|
| 기간 내 연쇄 품절 확률 | \(P(\tau_A\le T)\) | 무차원; 해당 모집단의 전체 경로 |
| 최초 도달시간 | \(\tau_A\) | 틱 또는 분; 사건 발생 경로 조건부 또는 검열 포함 생존곡선 |
| 공장별 품절 시간율 | \(D_i(T)/T\) | 전체 관측 틱 대비 비율 |
| 수요 있는 시간의 품절율 | \(D_i(T)/\sum_t\mathbf1\{\text{라인 시작 가능 수요}\}\) | 해당 조건 틱, 분모 0이면 미정의 |
| 조건부 심각도 | \(E[L(T)\mid A_T]\) | 공장·틱/발생 경로 |
| 기대 손실 | \(E[L(T)\mathbf1_{A_T}]\) | 공장·틱/전체 경로 |
| stress test 재현율 | \(Q(A_T)\) | 가속 분포 경로; 실제 운용 확률이 아님 |

각 metric은 [제안]이며 수학적 확률 구성의 근거는 S2 https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf 및 생산재고 서비스 지표의 구별에 관한 Glasserman & Liu (1996), Management Science 42(9), 1292–1307, https://business.columbia.edu/sites/default/files-efs/pubfiles/4290/glasserman_liu_simulation.pdf .

### 1.2 희귀의 기준과 관측기간

[관행] Beck & Zuev는 확률 약 \(10^{-3}\) 이하를 희귀사건의 예로 제시한다. Au & Beck (2001), Probabilistic Engineering Mechanics 16(4), 263–277, 또한 이 규모에서 MC 부담을 논의한다. 이는 산업 규격의 절대 경계가 아니다. https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; https://doi.org/10.1016/S0266-8920(01)00019-4 .

[제안] 계약상 \(p_*=10^{-3}\)은 우선 가속법 검토 플래그, \(10^{-4},10^{-5}\)는 검증 목표 격자로 사용한다. 실제 허용 품절 위험의 외부 기준: not found. 사건의 물리적 심각도 임계와 희귀 확률 기준은 다른 변수다. 같은 판에서 \(T_1<T_2\)이면 같은 경로 정의에 대해 \(p(T_1)\le p(T_2)\)다(사건의 포함관계에서 도출). 8.604일 확률을 일별·연간 확률로 선형 환산하지 않는다. 독립이고 동일한 비중첩 기간, 동일한 초기분포라는 별도 가정이 성립할 때만 \(P(\text{적어도 한 번, }m\text{ 기간})=1-(1-p)^m\)이다. 연속 공장 운영에서 이 독립성 근거: not found.

초기 상태를 고정한 기준판 확률, 운영 중 임의 시점 상태를 추출한 확률, 특정 고장 주입 후의 조건부 확률을 서로 다른 estimand ID로 저장한다. 종료 뒤 복구 여부를 보지 못했다고 해서 기간 내 이미 발생한 품절을 0으로 코딩하지 않는다. 반대로 종료 뒤 발생할 품절은 정의상 본 기간의 사건이 아니다.

### 1.3 배치 모집단과 희귀 원인의 과표집

[제안] 판 \(b\), 원인 층 \(h\), 초기 조건 층 \(j\)를 상호배타·완전포괄 층 \(s=(b,h,j)\)로 설계한다. 여러 원인이 동시에 발생할 경우 복합 원인 층을 만들거나 사전 고정한 우선순위 분류를 쓴다. \(w_s=P_{\rm deploy}(s)\), \(\sum_s w_s=1\), \(p_s=P(A_T\mid s)\).

$$
p_{\rm deploy}=\sum_s w_s p_s,\qquad
\widehat p_{\rm strat}=\sum_s w_s\widehat p_s.
$$

층별 표본이 독립이며 가중치가 고정·알려져 있으면

$$
\widehat{\operatorname{Var}}(\widehat p_{\rm strat})=\sum_s w_s^2\widehat{\operatorname{Var}}(\widehat p_s).
$$

독립이 아니면 \(2\sum_{s<r}w_sw_r\operatorname{Cov}(\widehat p_s,\widehat p_r)\)를 추가한다. 위 식은 전확률법칙 및 분산의 직접 전개. 원래 분포 대신 제안 분포를 가중하는 원리는 Hesterberg (1995), Technometrics 37(2), 185–194, https://doi.org/10.1080/00401706.1995.10484303 ; Glasserman & Wang (1997), https://drupalgsb-dev.cc.columbia.edu/sites/default/files-efs/pubfiles/4272/glasserman_wang.pdf .

원인별 100회씩 강제 주입한 경우 그 단순 평균은 균등 원인 혼합에서의 위험일 뿐이다. 실제 원인 비중·노출 분모가 없으면 조건부 확률 \(p_s\)와 명시한 가상 혼합의 민감도만 발표하고 배치 위험은 not found로 표기한다. 배치 비중에 불확실성이 있다면 추정 오차와 가중치 추정 불확실성을 분리해 시나리오 구간 또는 외부 자료 재표집을 설계한다. 판을 편의 표본으로 선정했다면 해당 판 집합에만 결론을 한정한다.

### 1.4 샘플링을 안내하는 정보

[제안] 지도 점수 \(\xi(X_t)\)는 관측 시점 정보로 계산한다. 예: 품목별 BOM 재고 여유, 다음 확정 보충까지의 시간, 수요로 나눈 재고 커버리지(시간), 트럭/도크 대기, 조립 AND 제약, 상류 생산 가능률, 임박한 동시 부족 노드 수, 공통 원인 신호, 남은 기간 \(T-t\). 점수는 확률 자체가 아니며 단위 있는 변수를 그대로 합산하지 말고 무차원 표준화 또는 학습 모형을 이용한다.

이상적인 도달 확률 점수는 \(h_t(x)=P(\tau_A\le T\mid X_t=x,\tau_A>t)\)이다. 실제 \(h_t\)는 알기 어려우므로 소형 정확 모형 또는 훈련판에서 추정한 대용 점수로 시작한다. 적응적 점수·교차엔트로피는 탐색 도구로 이용하되 본 평가 시 고정하거나 이론이 보장하는 적응형 추정기를 사용한다. 근거: Blanchet & Lam (2012), Surveys in Operations Research and Management Science 17(1), 38–59, https://doi.org/10.1016/j.sorms.2011.09.002 ; de Boer, Kroese, Mannor & Rubinstein (2005), Annals of Operations Research 134, 19–67, https://doi.org/10.1007/s10479-005-5724-z ; Bréhier et al. (2016), https://arxiv.org/pdf/1505.02674 .

## 2. 기준 방법: 일반 Monte Carlo와 불확실성

[확립] 독립된 전체 경로 \(Y_i=\mathbf1_{A_T}(\omega_i)\), \(\omega_i\sim P\)를 \(n\)개 얻으면

$$
\widehat p_{\rm MC}=\frac{K}{n},\quad K=\sum_{i=1}^nY_i,\quad K\sim{\rm Binomial}(n,p),
$$
$$
E[\widehat p_{\rm MC}]=p,\qquad
\operatorname{Var}(\widehat p_{\rm MC})=\frac{p(1-p)}{n},\qquad
{\rm RSE}=\frac{\sqrt{\operatorname{Var}(\widehat p)}}p
=\sqrt{\frac{1-p}{np}}.
$$

\(K\): 사건 경로 수; \(n\): 독립 전체 경로 수, 트럭·공장·틱 수가 아니다. RSE는 상대 표준오차(무차원). \(n\ge(1-p)/(p r^2)\)이면 목표 RSE \(r\)를 달성한다. 근거: S2 §2 https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

| 가정한 참확률 p | RSE 10%에 필요한 n | 0회 관측 확률을 5% 이하로 하는 최소 n |
|---:|---:|---:|
| 0.001 | 99,900 | 2,995 |
| 0.0001 | 999,900 | 29,956 |
| 0.00001 | 9,999,900 | 299,572 |

[자체 계산] 마지막 열은 \(\lceil \log(0.05)/\log(1-p)\rceil\), 가운데 열은 위 RSE 식. 95% 정규 근사 상대 반폭을 10%로 하는 경우 RSE 10% 목표보다 약 \(1.96^2\)배 표본이 더 필요하다. 이는 표본 수 계획 근사이며 정확 포함률을 보장하지 않는다.

[확립] 이항 신뢰구간에서는 정확 Clopper–Pearson(CP) 구간이 보수적 포함률을 제공한다. Bai & Lam (2025), Journal of Applied Probability 62(1), 84–110, online 2024-09-02, 는 정규 및 Wilson 구간의 희귀 확률 포함률 문제와 고정 표본·목표 적중 수 정지 설계를 분석했다. https://www.cambridge.org/core/journals/journal-of-applied-probability/article/uncertainty-quantification-and-confidence-intervals-for-naive-rareevent-estimators/04984A20A7577FB1B99BB3F6F575AC77 ; https://arxiv.org/abs/2305.02434 .

고정 \(n\)의 양측 \(1-\alpha\) CP:

$$
L=B^{-1}_{K,n-K+1}(\alpha/2),\qquad
U=B^{-1}_{K+1,n-K}(1-\alpha/2),
$$

여기서 \(B^{-1}_{a,b}\)는 Beta(a,b) 분위수, \(K=0\)이면 \(L=0\), \(K=n\)이면 \(U=1\). 단측 \(1-\alpha\) 상한은 \(K=0\)일 때

$$
U_{0}=1-\alpha^{1/n},
$$

이다. [자체 계산] 독립 경로 15개에서 0회이면 단측 95% 상한은 약 0.1810이다. 따라서 15쌍에서 사건이 없었다는 결과는 \(10^{-3}\) 수준 위험의 부재를 증명하지 않는다. \(K=0\)에서도 추정값과 상한을 함께 기록한다. 가중 IS, 분할 자손, 시간 내 반복 사건에는 이 이항 구간을 직접 적용하지 않는다. 반복 중간 확인 후 유리한 결과에서 정지하거나 목표 적중 개수로 정지할 때 고정 표본 구간을 그대로 쓰지 않는다(위 Bai & Lam).

## 3. 가속 추정기와 수식

### 3.1 중요도 표본추출: 경로 확률비

[확립] 원래 확률분포 \(P\)의 경로밀도/질량함수 \(f(\omega)\), 가속 분포 \(Q\)의 \(q(\omega)\). 실패 영역에서 \(f>0\Rightarrow q>0\)인 지지집합 조건(보다 일반적으로 실패에 제한한 \(P\ll Q\))과 정확한 비율을 전제로,

$$
W(\omega)=\frac{f(\omega)}{q(\omega)},\quad
p=E_Q[W\mathbf1_{A_T}],\quad
\widehat p_{\rm IS}=\frac1n\sum_{i=1}^nW_iY_i.
$$

\(W\)는 무차원 확률비, \(Q\) 하에서 독립 전체 경로가 표본 단위다. 연속밀도라도 분자·분모가 같은 측도의 밀도라야 단위가 소거된다. 실패가 아닌 영역까지 \(P\ll Q\)면 \(E_Q W=1\). 비율이 알려져 있으므로 일반 IS를 기본으로 하고, 자기정규화 \(\sum W_iY_i/\sum W_i\)를 다른 추정기로 식별한다. 후자는 일반적으로 유한 표본 편향이 있을 수 있으므로 불편 추정기라 선언하지 않는다. 근거: Glasserman & Wang (1997), §2, https://drupalgsb-dev.cc.columbia.edu/sites/default/files-efs/pubfiles/4272/glasserman_wang.pdf ; Hesterberg (1995), https://doi.org/10.1080/00401706.1995.10484303 .

초기분포 \(f_0/q_0\), 시점까지의 정보 \(\mathcal H_{t-1}\)에서 난수를 뽑는 조건부 분포를 기록한다.

$$
W_T=\frac{f_0(X_0)}{q_0(X_0)}
\prod_{t=1}^{T}\frac{f_t(U_t\mid\mathcal H_{t-1})}{q_t(U_t\mid\mathcal H_{t-1})},\quad
\log W_T=\log(f_0/q_0)+\sum_t(\log f_t-\log q_t).
$$

\(t\)는 틱 또는 실제 난수 이벤트의 순서로 구현 가능하되 모든 변경 확률요인을 포함한다. 변경하지 않은 항은 1이다. 특정 고장 주입 뒤 이미 뽑힌 수리 완료시각을 다시 원래 분포로 샘플링하는 것은 다른 경로 법칙이므로 금지. 첫 도달에서 평가 종료하는 경우 사건이 그 시점 정보로 확정되고 제한된 경로의 확률비가 정확할 때 \(W_{\tau_A\wedge T}\)를 사용 가능하다. 종료 후 비용 등 미래 결과에는 전체 관련 확률비가 필요하다. 근거: Blanchet & Lam (2012), https://www.columbia.edu/~khl2114/files/1-s2.0-S1876735411000250-main.pdf ; S2 https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

| 예시 [자체 유도] | 원래 분포 → 가속 분포 | 로그 확률비 항 |
|---|---|---|
| 베르누이 고장/도로 폐쇄 \(z\in\{0,1\}\) | \(a\to b\), \(0<a,b<1\) | \(z\log(a/b)+(1-z)\log((1-a)/(1-b))\) |
| 포아송 수요 횟수 \(k\) | \(\lambda\to\mu\), 동일 기간의 평균 횟수 | \(k\log(\lambda/\mu)+\mu-\lambda\) |
| 지수 수리시간 \(x\) | 원래 rate \(a\), 가속 rate \(b\) (1/시간) | \(\log(a/b)+(b-a)x\) |
| 정규 부하 벡터 \(x\) | \(N(m,\Sigma)\to N(m+\delta,\Sigma)\), \(\Sigma\) 양의 정부호 | \(-\delta^\top\Sigma^{-1}(x-m)+\frac12\delta^\top\Sigma^{-1}\delta\) |
| 원인 층 \(s\) | 배치 비중 \(w_s\to q_s\) | \(\log(w_s/q_s)\) |

식은 각 확률질량/밀도를 나누어 유도한 것으로 특정 공장 분포의 근거가 아니다. 적용 원리 출처: Blanchet & Lam (2012), 위 URL; 정규밀도 https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html . 포아송 강도는 기간당 평균으로 변환한 뒤 사용한다. 사건 발생 시각만 기록하고 미발생 확률(또는 종료 시 검열 생존확률)을 누락하면 안 된다. 공통 잠재 변수(날씨, 공유 노선, 전력, 공급자)로 여러 고장이 조건부 의존하면 공통 변수의 분포 및 조건부 공동법칙을 가중해야 한다. 주변확률을 독립으로 곱하면 일반적으로 다른 분포를 추정한다.

### 3.2 분산, 효율, 방어 혼합, ESS

\(Z_i=W_iY_i\)에 대해 독립 경로·유한 2차 모멘트 조건에서,

$$
\widehat{\operatorname{Var}}(\widehat p_{\rm IS})
=\frac{\sum_i(Z_i-\overline Z)^2}{n(n-1)},\qquad
\widehat{\rm RSE}=\frac{\widehat{\rm SE}}{\overline Z}.
$$

\(p>0\)일 때의 상대 2차 모멘트는 \(E_Q[Z^2]/p^2\), bounded relative error는 희귀성 모수에 대해 이 양이 유계인 성질이다. 표본 RSE는 신뢰성 보증이 아니며 관찰하지 못한 경로의 기여를 알려주지 않는다. 이상적인 zero-variance 제안은 \(q^*(\omega)=f(\omega)\mathbf1_A/p\)로서 사건 조건부 분포이다. \(p\)를 이미 알아야 하는 순환성 때문에 설계의 이론적 목표이지 일반 구현법이 아니다. 근거: Glasserman & Wang (1997), https://drupalgsb-dev.cc.columbia.edu/sites/default/files-efs/pubfiles/4272/glasserman_wang.pdf .

[관행] 여러 실패 경로별 제안과 원래 분포를 혼합하는 방어 설계:

$$
q_{\rm mix}(\omega)=\epsilon f(\omega)+
(1-\epsilon)\sum_{k=1}^{M}a_kq_k(\omega),\quad
a_k\ge0,\quad\sum_ka_k=1,\quad 0<\epsilon\le1.
$$

이때 \(W=f/q_{\rm mix}\le1/\epsilon\). 혼합 성분 \(k\)를 먼저 선택해 경로 전체를 생성했다면 분모는 전체 경로 혼합밀도다. 선택된 성분 밀도만 분모로 쓰는 방식과 혼동하지 않는다. 전이별 혼합을 선택한 경우에는 전이별 혼합 조건부 확률의 곱으로 계산한다. 지지집합 보장은 유한 예산에서 모든 모드를 관찰한다는 보장이 아니다. Hesterberg (1995), https://doi.org/10.1080/00401706.1995.10484303 .

[관행/쟁점] 가중치 집중도의 통상적 진단량:

$$
{\rm ESS}_W=\frac{(\sum_iW_i)^2}{\sum_iW_i^2}
=\frac{1}{\sum_i\widetilde W_i^2},\quad
\widetilde W_i=\frac{W_i}{\sum_jW_j}.
$$

[제안] 사건 기여 집중도도 별도로 저장한다.

$$
{\rm ESS}_A=\frac{(\sum_iZ_i)^2}{\sum_iZ_i^2},\quad
m_A=\frac{\max_iZ_i}{\sum_iZ_i}.
$$

모두 무차원; ESS 단위는 유효 표본에 대응하는 개수, 분모가 0이면 미정의로 저장. \(m_A\)는 최대 기여 비중. 음수가 있는 정책 차이에는 이를 그대로 사용하지 않고 양·음 기여 및 분산을 따로 기록한다. Elvira, Martino & Robert (2022), International Statistical Review 90(3), 525–550, 은 통상 ESS 근사의 이론적 한계를 지적한다. https://doi.org/10.1111/insr.12500 ; https://arxiv.org/abs/1809.04129 . 사건 ESS는 본 연구의 동일 집중도 식을 \(Z\)에 적용한 진단이며 독립 사건 개수가 아니다. 보편 합격 ESS 기준: not found.

[제안] 추가 진단: 원인·경로별 가중 합과 최대 가중치, \(\overline W\), 로그 가중치 분위수, 가속 적중률과 추정 원래 확률을 분리, 독립 배치별 추정값, 정책별 중첩 및 실패 모드 탐색. \(W\) 절단·윈저화·극단 가중 경로 삭제는 별도 편향 추정기가 되므로 운영 확률 본 추정치에서 금지. 로그 합산(logsumexp)으로 수치 언더플로를 줄이고 0/0, 양의 분자와 0 분모를 오류로 보고한다.

방어 혼합에서 \(0\le Z\le B=1/\epsilon\)이면 독립 표본에 대해 Hoeffding 상한 \(U=\min(1,\overline Z+B\sqrt{\log(1/\alpha)/(2n)})\) 같은 보수적 구간을 고려할 수 있다(유계 평균 부등식의 적용; 실용적으로 너무 넓을 수 있음). Hoeffding (1963), Journal of the American Statistical Association 58(301), 13–30, https://doi.org/10.1080/01621459.1963.10500830 . 이 상한을 실제로 검증했거나 TAKT에서 유용한 폭이라는 증거는 not found.

### 3.3 분할: 희귀사건으로 가는 경로를 복제

[확립] 중첩 사건 \(A_0=\Omega\supset A_1\supset\cdots\supset A_m=A_T\)를 정의하면

$$
p=P(A_T)=\prod_{j=1}^mP(A_j\mid A_{j-1}).
$$

임계 통과의 최초 시점에서 상태를 복제하는 fixed-effort splitting을 사용한다. 각 레벨 \(j\)의 입장 경로/입자 \(N_j\), 성공 수 \(K_j\), 성공률 \(\widehat c_j=K_j/N_j\).

$$
\widehat p_{\rm FE}=\prod_{j=1}^m\frac{K_j}{N_j}.
$$

이 식의 불편성은 임의 조건부 표본을 생성한다는 말만으로 성립하지 않는다. 적절한 순차 몬테카를로 분할의 조건(정확한 최초 통과 상태, 원래 미래 전이, 무편향 재표집, 사건의 중첩과 실제 실패 판정, 소멸시 0)에 따라 성립한다. 출처: L’Ecuyer, Demers & Tuffin (2006), Winter Simulation Conference, 137–148, https://doi.org/10.1109/WSC.2006.323046 ; Bréhier et al. (2016), https://arxiv.org/pdf/1505.02674 ; Beck & Zuev (2015), §5, https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

고정 분기수 \(r_j\)를 쓰는 대안: 독립 뿌리 \(i\)마다 시작 가중치 1, 분기 때 부모 가중치를 \(r_j\)명의 자손에 각각 \(1/r_j\)로 나눈다. 실패 최종 자손 \(v\)의 가중치 \(w_{iv}=\prod_{j\in{\rm branch}(v)}1/r_j\), \(n_0\) 뿌리일 때

$$
\widehat p_{\rm FB}=\frac1{n_0}\sum_{i=1}^{n_0}\sum_{v\in{\cal L}_i}w_{iv}\mathbf1_A(v).
$$

같은 뿌리에서 나온 자손은 독립이 아니므로 뿌리 총 기여 \(Z_i=\sum_vw_{iv}\mathbf1_A(v)\)의 표본분산을 사용한다. fixed-effort에서 서로 다른 뿌리들이 섞이는 경우 전체 독립 분할 실행 단위로 분산을 구한다.

[확립, 조건부] 적응 다단계 분할(Adaptive Multilevel Splitting, 여기서 AMS-split로 표기; 프로젝트의 고장 분석 AMS와 별개)은 점수의 순위로 낮은 궤적을 제거하고 조건부 미래를 복제한다. \(N\) 입자 중 실제 제거 수가 매 반복 \(k_j\), 종료 때 실제 실패 입자 수 \(K_{\rm final}\)이면 해당 방식의 추정량은

$$
\widehat p_{\rm AMS}=
\left(\prod_{j=1}^{J}(1-k_j/N)\right)K_{\rm final}/N.
$$

고정 \(k\)의 이상적 정확 재표집 및 적절한 이산시간 일반화에서 불편성 결과가 존재한다. Bréhier, Lelièvre & Rousset (2015), ESAIM: Probability and Statistics 19, 361–394, https://www.numdam.org/articles/10.1051/ps/2014029/ ; Bréhier, Gazeau, Goudenège, Lelièvre & Rousset (2016), Annals of Applied Probability 26(6), 3559–3601, https://doi.org/10.1214/16-AAP1185 ; 공개 본문 https://arxiv.org/pdf/1505.02674 . 이산시간의 동일 점수, 임계 초과 점프, 전체 소멸은 구현의 핵심이다. 제거 수를 임의로 고정하거나 원문이 요구하는 엄격한 최초 초과 대신 임계 이전 상태를 무심코 복제하면 위 정리가 적용되지 않는다. 중간 수준에서 이미 최종 실패한 경로는 흡수 성공으로 유지하며 점수를 못 올리는 경로도 정확한 최종 사건으로 판정한다.

[제안] TAKT에서는 첫 구현을 사전 고정 레벨의 분할로 한정한다. 복제 스냅샷은 틱, 재고/예약량, 모든 차량·도크·휴식 타이머, 작업지시·누적 실패 기록, 예약된 도착/수리, 외생 공통 잠재상태, 이벤트 큐와 tie-break, 정책 내부 기억을 보존한다. 미래에 아직 뽑지 않은 난수만 독립 자식 스트림에서 생성한다. 저장한 PRNG 전체를 동일하게 복원한 뒤 같은 미래를 복제하면 표본 정보가 늘지 않는다. 반대로 공유 날씨를 독립 재추첨하면 원래 조건부 법칙을 바꾼다. 최초 통과 상태에서 시작해 남은 시간 \(T-t\)만 진행하며 절대 시간을 리셋하지 않는다. 상태 저장/복원 기능이 있다는 프로젝트 설명만으로 조건부 분기 정확성이 증명되지 않는다.

### 3.4 부분집합 시뮬레이션(Subset Simulation; SuS)

[확립] Au & Beck (2001), Probabilistic Engineering Mechanics 16(4), 263–277, 은 중첩 사건의 조건부 표본을 MCMC로 얻는 SuS를 제안했다. https://doi.org/10.1016/S0266-8920(01)00019-4 . 상태 복제가 불가하더라도 모든 외생 입력 벡터 \(u\)를 지정해 전체 재실행하고 \(f(u)\) 또는 올바른 조건부 표본 생성법을 알면 검토할 수 있다.

대칭 여부에 상관없이 제안 커널 \(q(v\mid u)\)를 쓰는 Metropolis–Hastings의 수락 확률은

$$
\alpha(u,v)=\min\left(1,\frac{f(v)q(u\mid v)}{f(u)q(v\mid u)}\right)\mathbf1_{A_j}(v)
$$

(\(u\in A_j\)일 때)이다. MCMC 표본은 상관되며 적응 레벨과 유한 혼합에서 일반 IS와 동일한 불편성·분산 공식을 보장받지 않는다. 출처: Au & Beck 위 DOI; UQpy 공식 문서 https://uqpyproject.readthedocs.io/en/latest/reliability/subset.html .

참고용 정상 MCMC 평균의 자기상관 기반 ESS(실제 샘플링 조건을 만족할 때):

$$
{\rm ESS}_{\rm MCMC}\approx\frac{N}{1+2\sum_{\ell\ge1}\rho_\ell}.
$$

\(\rho_\ell\)는 대상 관측량의 지연 \(\ell\) 자기상관. 정상성·유한 자기상관합 등 조건 필요. SuS의 레벨 간 공분산 또는 분할 계보를 이 식 하나로 보정할 수 없다. 위 Au & Beck 논문의 통계 특성 및 UQpy 문서의 CoV 진단 참조. 서로 떨어진 실패 영역에 체인이 갇히는 위험을 별도 검증한다. 조건부 법칙을 보존하는 이산·연속 혼합 입력 커널의 TAKT 구현: not found.

## 4. 독립 단위와 공유 기준판을 고려한 정책 비교

[확립] 공통 난수(common random numbers, CRN)는 동일한 확률입력에서 정책 차이를 평가한다. 독립 단위는 짝 전체다. Ehrlichman & Henderson (2008), Comparing Two Systems: Beyond Common Random Numbers, Winter Simulation Conference, https://informs-sim.org/wsc08papers/027.pdf ; Gordon M. Clark (1990), Winter Simulation Conference, https://doi.org/10.1109/WSC.1990.129543 .

같은 외생 입력 \(\omega_i\)로 \(\pi_0,\pi_1\)을 각각 평가하고,

$$
D_i=Y_{1i}-Y_{0i}\in\{-1,0,1\},\quad
\Delta=p_1-p_0,\quad
\widehat\Delta=\frac1n\sum_iD_i,\quad
\widehat{\rm SE}_\Delta=\frac{s_D}{\sqrt n}.
$$

$$
\operatorname{Var}(D_i)=\operatorname{Var}(Y_{1i})+\operatorname{Var}(Y_{0i})-2\operatorname{Cov}(Y_{1i},Y_{0i}).
$$

양수면 위험 증가. 쌍별 불일치 \(n_{10},n_{01}\)도 공개한다. 두 정책을 같은 제안 분포와 외생 경로 벡터로 샘플링하고 공통 비율이 타당하다면 \(D_i=W_i(Y_{1i}-Y_{0i})\)를 사용한다. 정책별 상태 의존 가속 분포가 다르면 각 팔의 올바른 비율과 명시한 결합 분포를 써서 \(D_i=W_{1i}Y_{1i}-W_{0i}Y_{0i}\)로 계산한다. 동일 시드라는 사실만으로 난수 이벤트 대응이 보장되는 것은 아니므로 이벤트 ID별 스트림, 외생 캘린더 등으로 결합을 검증한다.

공유 기준판 하나를 여러 후보와 비교했다면 \(D_{ki}=Y_{ki}-Y_{0i}\). 두 비교 \(D_{ki},D_{\ell i}\)의 공분산은

$$
\operatorname{Cov}(Y_k,Y_\ell)-\operatorname{Cov}(Y_k,Y_0)-\operatorname{Cov}(Y_0,Y_\ell)+\operatorname{Var}(Y_0).
$$

이는 공분산의 직접 전개다. 기준판 재사용 횟수만큼 독립 관측이 늘지 않는다. 여러 판·원인에서 같은 시드 군집을 재사용했다면 시드 군집 단위의 벡터로 추론한다. 무작위 판 표본이 아닌 고정 판은 판별 결과 및 사전 고정한 가중 혼합으로 보고한다. 원인별 독립 주입 반복이 실제 운영에서의 발생 빈도를 뜻하지 않는다는 원칙은 §1.3과 같다.

[제안] 정책 여러 개 중 최적 후보를 고르는 탐색과 최종 확인을 분리한다. 동일 평가표에서 \(m\)개의 비교를 동시에 보장해야 하면 개별 유효 구간의 오류수준을 \(\alpha/m\)으로 줄이는 Bonferroni(합집합 확률 상계의 직접 적용) 또는 사전 지정 다중비교 방법을 쓴다. 비교군을 선택한 뒤 같은 결과를 확인 결과로 쓰지 않는다. 단순 t 구간은 희귀한 불일치나 심한 비대칭이 있을 때 부적합할 수 있으므로 짝/군집 단위 독립 배치, 소형 정확 검증에서 포함률 시험을 수행한다. 상대 개선률 \(1-p_1/p_0\)은 \(p_0=0\) 추정 또는 분모가 매우 불확실할 때 발표하지 말고 절대 위험 차이와 구간을 우선한다.

## 5. 발표된 효과와 실패 사례

### 5.1 생산재고 계열의 직접 근거

Glasserman, Paul & Liu, Tai-Wen (1996), Rare-Event Simulation for Multistage Production-Inventory Systems, Management Science 42(9), 1292–1307. 공개 원문 https://business.columbia.edu/sites/default/files-efs/pubfiles/4290/glasserman_liu_simulation.pdf .

[확립, 해당 모형] 용량 제한 직렬 생산재고·echelon base-stock 정책, 정상상태의 품절·backlog·fill-rate 측정에 수요 분포의 IS를 사용했다. 저자들의 모델과 조건에서 불편성과 유계 상대오차를 증명했다. 아래 Table 1 일부는 2단계, 생산용량 2 및 1, 두 base-stock 수준 차이 3, 지수 수요에서의 동일 계산시간 비교다. \(\rho=E[D]/c^*\)는 이용률, \(s^1\)은 논문 base-stock 수준; SE는 논문이 보고한 추정 표준오차. 비율은 본 보고서가 \((SE_{\rm standard}/SE_{\rm IS})^2\)로 계산했다.

| \(\rho\) | \(s^1\) | 정확 품절 확률 | IS 추정값 ± SE | 표준 재생 추정값 ± SE | 추정 분산비 |
|---:|---:|---:|---|---|---:|
| 0.60 | 1 | 0.01561 | 0.01663 ± 0.000642 | 0.00848 ± 0.00416 | 약 42 |
| 0.60 | 3 | 0.00132 | 0.00135 ± 0.0000453 | N/A | 미정의 |
| 0.60 | 5 | 0.000128 | 0.000127 ± 0.00000387 | N/A | 미정의 |
| 0.80 | 7 | 0.00964 | 0.00955 ± 0.000126 | 0.01274 ± 0.0101 | 약 6,425 |
| 0.98 | 60 | 0.0777 | 0.07564 ± 0.00162 | 0.07052 ± 0.0590 | 약 1,326 |

원문 Table 1: 위 PDF, p.1300. N/A는 재생 주기에서 전부 0이라는 원문 표기이며 무한 분산감소로 해석하지 않는다. 저자의 결과는 정상상태 직렬계에 대한 것으로 유한기간 트럭 배차와 AND 조립이 포함된 망의 동일 배율이라는 주장은 not found.

### 5.2 동적 유통망에 가까운 근거

Jose Blanchet, Juan Li, Marvin K. Nakayama (2019), Rare-Event Simulation for Distribution Networks, Operations Research 67(5), 1383–1396, https://doi.org/10.1287/opre.2019.1852 ; https://digitalcommons.njit.edu/fac_pubs/8116/ .

[확립, 해당 모형] 재고가 소진된 노드의 미충족 수요를 이웃 노드에 재분배하는 LP 기반 모형에서 공동 정규 수요 및 큰 미충족 수요 비용 임계의 초과 확률을 IS와 conditional MC로 분석하고 점근적 효율성을 보였다(출판사 초록 확인). PDF 접근 실패, 구체적 수치 분산비·모든 조건의 상세 검증 not found. 재고 소진의 망 효과와 공동 수요 분포 측면에서 관련성이 높으나 시간표·트럭·BOM 전파를 포함한 TAKT와 같은 모형은 아니다.

### 5.3 낮은 표준오차가 과소평가를 감추는 경우

Beck & Zuev (2015), Handbook of Uncertainty Quantification, Table 1, p.21, https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

[확립, 공개 수치 예제] 동적 시스템의 두 성분을 가진 실패영역 예제, \(T=1\), \(\alpha=20\), 확률 입력 차원 10, 각 방법 100회 독립 실행 기준:

| 방법 | 평균 추정값 | 실행 간 변동계수 |
|---|---:|---:|
| 표준 MC | 0.0034 | 17% |
| IS \(q_1\) | 0.0032 | 132.4% |
| IS \(q_2\) | 0.0034 | 8.3% |
| IS \(q_3\) | 0.0018 | 5.5% |

\(q_3\)는 한 실패 영역을 사실상 방문하지 못했다. 따라서 낮은 변동계수에도 표준 MC와 비교해 약 47% 작은 평균 추정이다(자체 계산). \(q_2\)는 MC와 평균이 비슷하고 변동계수 비의 제곱은 약 4.2(평균이 같다는 조건의 분산비). 논문 그림 4에서는 차원 10에서 100으로 증가할 때 같은 설계의 IS 정확도가 떨어지는 사례도 보고된다. 정규 제안은 전 공간 지지를 갖더라도 유한 표본에서 과소평가할 수 있음을 보여준다. TAKT의 희귀 원인 단일 모드 학습에 직접 경고가 된다.

Glasserman & Wang (1997), Counterexamples in Importance Sampling for Large Deviations Probabilities, Annals of Applied Probability 7(3), 731–746, https://drupalgsb-dev.cc.columbia.edu/sites/default/files-efs/pubfiles/4272/glasserman_wang.pdf .

[확립] 가장 가능성 큰 실패 경로 중심의 변경분포가 표준 추정기보다 나쁘거나 분산이 무한한 반례가 있다. 지지집합을 완전히 없애 생기는 구조적 편향과, 수학적으로 불편하지만 드문 큰 가중치가 관측되지 않는 유한 표본 과소평가를 구별한다.

[쟁점] Bai, Huang, Lam & Zhao (2024), Management Science 70(10), 6852–6873, 온라인 2023, https://doi.org/10.1287/mnsc.2023.4973 ; https://arxiv.org/abs/2110.12573 은 분산 기반 효율성 요구가 지나치게 보수적일 수 있다고 주장하며 Gartner–Ellis 대편차 조건에서 probabilistic efficiency를 제안한다. 이는 임의의 블랙박스에 실패 모드 누락을 허용한다는 정리가 아니다. 표준 분산 기준과 고확률 오차 기준의 목표를 분리하고 어떤 정리의 가정을 확인했는지 기록해야 한다.

### 5.4 블랙박스 시스템 및 분할의 적용 한계

Arief, Huang, Koushik Senthil Kumar, Bai, He, Ding, Lam & Zhao (2021), Deep Probabilistic Accelerated Evaluation: A Robust Certifiable Rare-Event Simulation Methodology for Black-Box Safety-Critical Systems, AISTATS, PMLR 130, 595–603, https://proceedings.mlr.press/v130/arief21a.html ; https://proceedings.mlr.press/v130/arief21a/arief21a.pdf .

[확립/쟁점] Deep-PrAE는 실패영역 학습과 지배점 개념을 이용해 특정 가정 아래 보수적 위험 경계의 효율 인증을 연구한다. 신경망 분류기의 경험 정확도가 높다는 것만으로 위험 상한이 된다고 할 수 없다. \(A\subset A^+\)가 실제로 증명되면 \(P(A)\le P(A^+)\)이고, 반대로 \(A^-\subset A\)면 \(P(A^-)\le P(A)\)라는 집합 포함관계가 성립한다. 해당 포함관계가 검증되지 않으면 인증 상·하한으로 부르지 않는다. 연구 방법의 TAKT 임의 네트워크 이전 보증 및 실제 분산비: not found. 지정 2025 리뷰 또한 과소평가 제어의 중요성을 다룬다: https://www.jorsc.shu.edu.cn/EN/Y2025/V13/I3/750 .

Bréhier et al. (2016), https://arxiv.org/pdf/1505.02674 , §2 및 §5에서는 이산시간 동일 최대점수와 소멸, 점수 선택에 따른 분산 문제를 분석한다. 불편성을 입증한 분할조차 분산 및 유한 표본 신뢰구간은 별개다. TAKT와 동일한 대형 트럭·공장망에서 발표된 분할 분산감소율은 not found.

## 6. 정확한 소형 네트워크에 대한 실제 비교 실험

### 6.1 두 모형, 진짜 확률 및 조건

[자체 구성; 실제 회사 데이터가 아님] 네트워크 A는 공급자 → 부품공장 → 운송 → 조립의 네 단계 전파를 나타내는 4단계 유한 DTMC이다. 각 단계에서 조건부로 전파될 확률 \(a=0.1\), 회복·차단 확률 \(1-a=0.9\); 한 번 차단되면 그 실행에서 실패하지 않는다. 네 단계 모두 전파되면 조립 연쇄 실패. \(T=4\) 추상 단계(실제 30초 틱 아님). B는 A에 초기 공통 충격 경로 C를 추가한다. 확률 \(c=0.00005\)로 조립 연쇄 실패의 별도 직접 경로에 들어가고 나머지 \(1-c\)에서 A와 같은 조건부 연쇄가 작동한다. 여기서 C는 두 공통원인 노드 이후의 연쇄가 확정되는 추상 흡수 상태이다. 이 모형은 실제 동시 품절과 인과 전파를 혼동하지 않기 위한 회귀시험용 사전 정의이다.

$$
p_A=a^4=10^{-4},\qquad
p_B=c+(1-c)a^4=0.000149995.
$$

별도 일반 DP 기준: 유한 상태 전이행렬 \(P_t(x,x')\) 및 실패 흡수 상태 \(\mathcal F\)에서

$$
v_T(x)=\mathbf1_{\cal F}(x),\qquad
v_t(x)=\begin{cases}1&x\in{\cal F}\\
\sum_{x'}P_t(x,x')v_{t+1}(x')&x\notin{\cal F},
\end{cases}\qquad
p=\sum_x f_0(x)v_0(x).
$$

이 식은 조건부 전확률법칙에서 유도했다. 외부 도구 검증 방법: PRISM benchmark suite https://www.prismmodelchecker.org/benchmarks/ 및 https://github.com/prismmodelchecker/prism-benchmarks/ . 작은 수량·차량·대기 상태를 전수 열거해 정답을 만든다. 이 장의 두 모형은 해석식과 전이 재귀가 일치한다.

A에서 IS는 각 단계 \(q=0.5\)로 변경한다. 실패 경로 가중치 \((0.1/0.5)^4=0.0016\). B에서는 \(q_C=0.05\), 나머지 경로에서 단계별 \(q=0.5\). 두 성공 종류의 가중치는 각각

$$
W_C=c/q_C,\qquad W_A=\frac{1-c}{1-q_C}(0.1/0.5)^4.
$$

음성 대조군 IS-missing은 B에서 \(q_C=0\)으로 C를 제거한다. 이는 잘못된 지지집합으로 \(E[\hat p]=(1-c)a^4\), 구조적 누락 \(c\)이다. 이 대조군은 도입 후보가 아니다.

분할은 고정 노력, 레벨=단계 진행, 성공 노드 C는 흡수 상태로 모든 레벨 통과. 각 독립 분할 실행에서 500입자로 시작하여 다음 단계마다 성공 상태 중 균등 복원추출 후 원래 확률로 전이. 전체 소멸 시 0. 독립 분할 실행 20개 평균을 한 추정치로 사용한다. 이처럼 C가 초기 한 번도 나타나지 않으면 복제할 수 없도록 올바른 조건부 법칙을 유지한다.

### 6.2 실행 및 결과

[자체 실험] 이 채팅에서 Python NumPy/SciPy로 실제 실행했다. 독립 외부 반복 \(R=500\); MC/IS는 매 반복 \(n=10,000\) 경로, splitting은 20개×500입자×4레벨. 모두 최대 명목 40,000 전이 슬롯이나 분할은 추가 재표집 및 스냅샷 비용이 있고 조기 차단 경로의 실제 전이 수는 더 적다. 아래는 추정량 정확도 비교이지 벽시계 기준 가속 배율이 아니다. 동일 계산시간 비교는 §7에서 별도 요구한다. 시드는 32026; 독립 배치를 순차 난수로 생성하며 정책 쌍 비교가 아닌 추정기별 실험이다. 독립 Bernoulli 경로를 이항 카운트로 합쳐 생성하는 것은 이 작은 모형에서 분포상 정확하다.

$$
\mathrm{RB}=(\overline{\widehat p}-p)/p,\quad
\mathrm{RRMSE}=\frac{\sqrt{R^{-1}\sum_{r=1}^R(\widehat p_r-p)^2}}{p},
$$
$$
\widehat{\mathrm{coverage}}=R^{-1}\sum_r\mathbf1\{L_r\le p\le U_r\},\quad
\widehat{\mathrm{under}}=R^{-1}\sum_r\mathbf1\{U_r<p\}.
$$

SE가 아닌 실행간 SD는 \(R-1\) 분모의 표준편차. coverage와 under의 분모는 외부 반복 500회다. MC는 95% CP, IS는 iid 가중 평균의 1.96 SE Wald, split은 독립 20개 실행 평균의 \(t_{19,0.975}\) 구간(후자 두 구간이 정확하다고 가정하지 않고 시험).

| 모형 | 추정기 | 평균 추정값 | 상대 편향 RB | 실행 간 SD | RRMSE | 실제 포함률 | 상한도 낮은 비율 | 0 추정 비율 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| A | MC | 0.000102800 | +2.80% | 0.000103216 | 103.15% | 97.2% | 0.0% | 35.2% |
| A | IS | 0.000100273 | +0.27% | 0.000003906 | 3.91% | 95.0% | 2.0% | 0% |
| A | split | 0.000100131 | +0.13% | 0.000006090 | 6.09% | 94.0% | 4.8% | 0% |
| B | MC | 0.000150600 | +0.40% | 0.000129046 | 85.95% | 97.6% | 0.0% | 24.6% |
| B | IS | 0.000149645 | −0.23% | 0.000004470 | 2.99% | 94.6% | 3.2% | 0% |
| B | IS-missing | 0.000099851 | −33.43% | 0.000003617 | 33.52% | 0% | 100% | 0% |
| B | split | 0.000150372 | +0.25% | 0.000074785 | 49.81% | 39.4% | 60.6% | 0% |

[자체 계산] 명목 슬롯 기준 실행 간 분산비 MC/IS는 A 약 699, B 약 833; MC/split은 A 약 287, B 약 3.0. B split의 평균이 참값과 잘 맞아도 대다수 구간은 공통 충격 미관찰에 의해 너무 낮다. 공통 충격이 한 반복의 전체 뿌리 10,000개 중 한 번도 나오지 않을 확률은 \((1-0.00005)^{10000}\approx0.6065\)이다. 관측 under 60.6%와 거의 일치한다. 정확한 추정량 평균과 신뢰구간의 타당성은 별개의 통과 조건이다. IS-missing의 SD는 오히려 올바른 IS보다 작다. 결과의 일반화 금지: 이 예제는 경로 전이가 단순하고 실제 차량망의 복잡한 상태를 반영하지 않는다.

### 6.3 완전 재현 코드

아래 코드는 실제 실행한 계산과 동일한 난수 호출 순서와 수식이다. NumPy/SciPy 사용. 표의 값은 반올림되었다. CP 출처 Bai & Lam (2025) https://arxiv.org/abs/2305.02434 ; IS·분할 원리 출처 https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf . 코드와 숫자는 본 연구의 자체 산출물이다.

~~~python
import numpy as np
from scipy.stats import beta, t

R, n, G, m = 500, 10000, 20, 500
rng = np.random.default_rng(32026)

def run_case(c):
    p = c + (1-c)*.1**4
    result = {}
    def stats(est, lo, hi):
        return (np.mean(est), np.mean(est)/p-1,
                np.std(est, ddof=1),
                np.sqrt(np.mean((est-p)**2))/p,
                np.mean((lo<=p)&(hi>=p)),
                np.mean(hi<p), np.mean(est==0))

    C = rng.binomial(n, c, R)
    A = rng.binomial(n-C, .1)
    for _ in range(3):
        A = rng.binomial(A, .1)
    K = C+A
    e = K/n
    lo = np.where(K==0, 0, beta.ppf(.025, K, n-K+1))
    hi = np.where(K==n, 1, beta.ppf(.975, K+1, n-K))
    result['MC'] = stats(e, lo, hi)

    for label, qc in [('IS', .05 if c else 0),
                      ('IS missing', 0)]:
        if label == 'IS missing' and c == 0:
            continue
        C = rng.binomial(n, qc, R)
        A = rng.binomial(n-C, .5)
        for _ in range(3):
            A = rng.binomial(A, .5)
        wc = c/qc if qc else 0
        wa = (1-c)/(1-qc)*(.1/.5)**4
        e = (wc*C + wa*A)/n
        se = np.sqrt(np.maximum(0,
            (wc**2*C + wa**2*A - n*e**2)/(n*(n-1))))
        result[label] = stats(e, e-1.96*se, e+1.96*se)

    # Fixed-effort: each row is an independent 20-run experiment.
    C = rng.binomial(m, c, (R, G))
    A = rng.binomial(m-C, .1)
    w = (C+A)/m
    for _ in range(3):
        total = C+A
        pc = np.divide(C, total, out=np.zeros_like(w),
                       where=total>0)
        Cnew = rng.binomial(m, pc)
        Anew = rng.binomial(m-Cnew,
                          np.where((total-C)>0, .1, 0))
        C, A = Cnew, Anew
        w *= (C+A)/m
    e = w.mean(axis=1)
    se = w.std(axis=1, ddof=1)/np.sqrt(G)
    critical = t.ppf(.975, G-1)
    result['split'] = stats(e, e-critical*se, e+critical*se)
    return p, result

for c in [0, 5e-5]:
    print(run_case(c))
~~~

주의: NumPy 버전별 난수 구현 변경 가능성 때문에 환경 버전도 실제 프로젝트에 저장할 것. 위 반복은 계산 프로토타입이지 실제 DES 엔진의 보존·가중치 경로 로그에 대한 테스트가 아니다.

## 7. 공개 검증 예제, 코드 및 해석 확률 분포

| 자료 | 공개 위치 | 활용 및 한계 |
|---|---|---|
| Glasserman & Liu (1996), 2단계 생산재고 | https://business.columbia.edu/sites/default/files-efs/pubfiles/4290/glasserman_liu_simulation.pdf | Table 1 정확값과 IS 비교, 정상상태 단위. 저자의 원래 SIMAN 코드 not found. |
| Beck & Zuev (2015), 동적 시스템 희귀 실패 | https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf | 단일/다중 실패 영역, IS·SuS·분할. 동일 원본 실행코드 not found. |
| Bréhier et al. (2016), 이산 Markov chain AMS-split | https://arxiv.org/pdf/1505.02674 | 동일 점수와 임계 도약·소멸 시험 및 반례 재구성. 저자 공식 코드 not found. |
| UQpy v4.2.0 공식 문서 및 예제 | https://uqpyproject.readthedocs.io/en/latest/reliability/subset.html ; https://uqpyproject.readthedocs.io/en/latest/auto_examples/reliability/subset_simulation/index.html | MCMC SuS, Rosenbrock 및 SDOF resonance 예제의 Python/Jupyter 다운로드. TAKT 지원이나 정확도는 미검증. |
| furibec/rare_event_simulation | https://github.com/furibec/rare_event_simulation | README에서 improved CE, sequential IS, SuS, iCEred 및 1D diffusion 예제 확인. 코드 실행·라이선스 전문·버전 호환 확인 not found. |
| PRISM probabilistic model checker / benchmark suite | https://www.prismmodelchecker.org/benchmarks/ ; https://github.com/prismmodelchecker/prism-benchmarks/ | DTMC/CTMC/MDP 및 속성 파일, 소형망의 도달 확률 독립 검증. 이번 조사에서 PRISM 실행하지 않음. |
| SciPy 분포 참조 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html | 정규 tail 계산; 분포의 survival function을 수치 기준으로 사용. |

[제안] 아래 해석 기준은 모두 자체 수학 유도로서 외부 현장 확률이 아니다. 기본 IS/MC 원리는 S2 https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; 서로 다른 실패 경로의 필요성은 Glasserman & Wang https://drupalgsb-dev.cc.columbia.edu/sites/default/files-efs/pubfiles/4272/glasserman_wang.pdf .

| 해석 시험 | 정확한 확률 / 방법 | 시험 의도 |
|---|---|---|
| \(X\sim N(0,1), A=\{X>a\}\) | \(1-\Phi(a)\), \(\Phi\)는 표준정규 CDF. 예: \(a=4\)이면 약 \(3.1671\times10^{-5}\). SciPy norm.sf(4). | 로그밀도·가중치 단위 시험 |
| 같은 정규분포, \(A=\{|X|>4\}\) | \(2[1-\Phi(4)]\approx6.3342\times10^{-5}\) | 한쪽 꼬리만 가속하는 유한 표본 실패 시험 |
| \(M\) 독립 Bernoulli(a), 성공수 \(K\) | \(P(K\ge r)=\sum_{k=r}^M{M\choose k}a^k(1-a)^{M-k}\) | 이산 동점, 극단 사건 |
| 직렬 4단계 A 및 공통 충격 B | §6, \(a^4\), \(c+(1-c)a^4\) | 중첩, 모드 누락, 상한 포함률 |
| 두 조립 공급경로 모두 실패해야 시스템 실패 | 독립 실패확률 \(p_1p_2\); 공유 충격 C면 \(c+(1-c)p_1p_2\) | 독립 가정 오류 검출 |
| 공급·수리 이벤트가 있는 소형 유한 DTMC | 흡수 도달 확률 DP §6.1 또는 PRISM | 시간 종료, 이벤트 동점·회복, 복원 |
| 포아송 기간 수요 \(K\sim\mathrm{Poisson}(\lambda T)\), 재고 \(s\) | \(P(K>s)=1-e^{-\lambda T}\sum_{k=0}^s(\lambda T)^k/k!\) | 수요 미발생 항·노출시간 검증 |

여기서 정규·Bernoulli·포아송은 테스트용 생성 분포이고 자동차 부품 수요에 실증적으로 적합하다는 주장은 not found. 정확한 소형망 확률을 비교할 때 독립성·공통충격을 명시하고, 확률 0/1, \(T=0\), 마지막 틱 임계 도달, 이미 실패한 초기상태, 임계 건너뜀, 재고 복구, 동시 이벤트, 분할 소멸, 0개 사건 등 경계조건을 함께 포함한다.

## 8. 검증 설계 및 판정 계약

### 8.1 단계별 검증

[제안] 평가 순서:

| 단계 | 평가 자료 | 검증 내용 | 실패 시 |
|---|---|---|---|
| V0 | 해석 분포·전수열거 | MC, IS, 분할의 산술·난수·경로 가중치 | 계산 오류 수정 |
| V1 | §6 A, B 및 추가 소형 DES | 실제 물류망 전이·BOM·공통충격·도약·소멸·시간 종료 | 편향·포함률 실패 추정기 거부 |
| V2 | 학습 전용 판 및 시드 | 점수·IS 혼합·레벨 탐색, 모드별 커버리지 | 재설계 후 V0/V1 재시험 |
| V3 | 보류 소형망, 보류 시드 | 고정 설정으로 사전 판정·독립 신뢰구간 포함률 | 승인하지 않음 |
| V4 | 보류 대형 판(EU-LEIPZIG 외 복수 유형) | 원래 분포 MC, IS, 분할의 일치·시간 효율·가중치 진단 | 불확정 또는 상한만 보고 |
| V5 | 운용 모집단 | 실제 발생률·초기분포·판 비중·모형 불확실성 | 배치 확률 주장 보류 |

출처: 반례 https://drupalgsb-dev.cc.columbia.edu/sites/default/files-efs/pubfiles/4272/glasserman_wang.pdf ; 이산 분할 정리 https://arxiv.org/pdf/1505.02674 ; 정확 신뢰구간 https://arxiv.org/abs/2305.02434 ; PRISM benchmark https://www.prismmodelchecker.org/benchmarks/ . 표의 구체적인 단계는 본 연구의 권고다.

정확 소형망의 독립 외부 반복에서 각 기법의 편향, 분산, 평균제곱오차, coverage, 하측 실패/상측 실패, 사건 원인별 확률, 0 추정 빈도, 계산량을 보고한다. 대형 판은 참확률을 모르므로 방법 간 일치가 진실의 증거 전부가 될 수 없다. MC의 구간이 너무 넓으면 일치하더라도 판정은 미정이다. 대형판에서 가속 추정치와 MC 추정치가 독립이면 차이의 분산은 각각 분산의 합이고 공유 입력이면 공분산을 빼야 한다.

### 8.2 합격·거부 규칙 예시(프로젝트 제안이며 보편 표준 아님)

- 사전 설정한 정확 검증 격자: \(p\)가 \(10^{-2},10^{-3},10^{-4},10^{-5}\) 부근인 여러 토폴로지, 각각 공통 충격, 실패 모드 복수, 이산 동점, 수리·종료를 교차 설계. exact oracle과 다른 사건을 추정하면 즉시 실패.
- 지지집합 불충분, 누락된 확률비, 재표집법 오류, 사후 가지 삭제, 상태 누락, 가중치 임의 절단은 표본 수와 무관한 하드 실패. B IS-missing은 해당.
- 명목 95% 신뢰구간에서 허용 최소 coverage 0.90을 예시 비열등 한계로 사전 설정. 독립 평가 반복 \(R=500\) 이상에서 실제 coverage의 단측 95% CP 하한이 0.90 이상이어야 예비 채택. 단측 상한이 0.90 미만이면 거부. 그 사이면 불확정/추가 평가. 상한 과소평가율 \(P(U<p)\)에 대해서도 단측 95% CP 상한이 예시 0.05 이하인지 별도 시험. 이 기준을 다중 셀 전체에 보장할 경우 오류수준 보정 및 더 큰 반복 수를 사전 계획. 0.90은 95%의 정확 보증이 아니라 검증의 운영 허용 한계이며 사용자 승인 전 미채택.
- 편향: \(B=\overline{\hat p}-p\)의 독립 실행 SE \(s_{\hat p}/\sqrt R\)를 이용해 사전 선언한 허용 상대편향(예: ±5%)에 대한 동등성 검증. 편향이 작다는 점추정만으로 승인하지 않는다. heavy tail이면 t 근사 자체의 정확성을 점검하고 반복 증대 또는 검증 가능한 유계 구간 사용. 상대편향 ±5%는 예시로 외부 표준 not found.
- 가속의 경제성: 동일 벽시계 또는 전체 시뮬레이터 전이 예산을 비교. 기준 MC와의 \({\rm VR}=\operatorname{Var}(\hat p_{\rm MC})/\operatorname{Var}(\hat p_{\rm alt})\); 비용 정규화 효율비 \(E=(V_{\rm MC}C_{\rm MC})/(V_{\rm alt}C_{\rm alt})\), \(C\)는 초 또는 동일 연산비용. 훈련·체크포인트·복제·실패한 탐색비용을 포함. 예시 목표 2배 이상 효율은 채택 논의용이지 문헌의 일반 보장 아님. 편향 추정기는 VR가 커도 거부.
- 배치 단위 불확실성: 반복은 독립 전체 경로 또는 독립 분할 실행/뿌리, 공유 기준판의 비교는 짝/군집. MC의 0회 적중에 대한 상한, IS의 모드별 가중 기여와 ESS, 분할 계보와 소멸율은 필수.
- 본 평가는 사전에 고정한 표본 수로 진행한다. 더 실행할지 판단하는 시점과 중단 규칙에 따라 별도 유효한 구간을 설계한다.

근거의 범위: Bai & Lam (2025), https://arxiv.org/abs/2305.02434 ; ESS 한계 https://doi.org/10.1111/insr.12500 ; 분산 비용 비교 https://business.columbia.edu/sites/default/files-efs/pubfiles/4290/glasserman_liu_simulation.pdf ; paired CRN https://informs-sim.org/wsc08papers/027.pdf . 수치 허용 기준은 본 연구의 선택 사항.

§6의 결과에 이 기준을 적용하면 IS-missing과 B의 단순 split 신뢰구간은 명백한 거부다. A split 및 정상 IS는 예비 성능이 좋아도 모든 셀·동등성·하측 오차의 신뢰상한을 평가하기 전 최종 채택은 보류한다. B split은 추정기의 불편성 자체를 반박한 것이 아니라 현 예산·레벨·구간 구성의 배포 거부다. 보완 방법으로 초기 공통 충격을 분리 층화하거나 알려진 확률로 혼합하고 각 조건부 경로를 추정하며, 모드별 불확실성을 합성한다. 조건부 독립성을 정확히 유지해야 한다.

### 8.3 엔진별 적용 선택

| 엔진의 능력 | 우선 권고 | 금지 또는 조건 |
|---|---|---|
| 입력 분포 및 모든 변경 난수 확률 접근 가능 | 고정 제안, 모드별 혼합 IS/층화; 기준 MC | 확률비 없는 강제 주입 금지 |
| 정확한 중간 상태와 원래 미래 재생 가능 | fixed-effort 분할, 독립 실행의 불확실성 | 불완전 상태 복제, 동일 미래 복제 금지 |
| 전체 입력 벡터 제어·확률밀도 가능, 스냅샷 불가 | 입력 IS 또는 SuS | MCMC 조건부 목표·혼합 검증 필요 |
| 단순 API로 원래 표본만 실행 가능 | 일반 MC 및 정확 이항 구간 | 실패 탐색률을 운용 확률로 해석 금지 |
| 원래 확률법칙조차 없음 | 고장별 조건부 stress test, 가정별 민감도 | 실제 배치 확률 not found |
| 학습 대용 모형만 있음 | 원래 시뮬레이터로 최종 평가, 검증된 경계만 사용 | 분류 점수를 사건 확률로 대체 금지 |

방법의 근거: S1 https://www.jorsc.shu.edu.cn/EN/Y2025/V13/I3/750 ; S2 https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; discrete GAMS https://arxiv.org/pdf/1505.02674 ; Deep-PrAE https://proceedings.mlr.press/v130/arief21a.html .

## 9. 지식베이스에 남길 평가 레코드

[제안] 각 개선 주장에 아래 필드를 남긴다. 포맷은 기존 구현을 조사해 확인한 스키마가 아니라 새 연구 권고이다.

~~~yaml
evaluation_id: X032-...
estimand_id: cascade_first_hit_v1
board_id: ...
board_revision: ...
policy_baseline_hash: ...
policy_candidate_hash: ...
population:
  initial_state_law_id: ...
  deployment_mixture_version: ...
  strata_probabilities: ...
  joint_exogenous_law_hash: ...
  calibration_source_urls: []
horizon:
  tick_seconds: 30
  horizon_ticks: 24780
  terminal_event_inclusive: true
event:
  definition_hash: ...
  stockout_reason_codes: ...
  causal_edge_rule: ...
  threshold_contract: ...
sampling:
  method: crude_mc_or_is_or_fixed_effort
  independent_unit: full_path_or_seed_pair_or_split_campaign
  root_seed_manifest: ...
  training_seed_manifest: ...
  heldout_seed_manifest: ...
  reused_baseline_id: ...
  target_density_version: ...
  proposal_density_version: ...
  likelihood_ratio_log: ...
  level_score_hash: ...
  split_genealogy: ...
  conditional_resampling_contract: ...
  sample_size_or_stop_rule: ...
result:
  n_independent: ...
  n_paths_or_particles: ...
  event_hits_unweighted: ...
  estimate: ...
  confidence_interval: ...
  confidence_method: ...
  confidence_level: 0.95
  standard_error: ...
  ess_weights: ...
  ess_event_contribution: ...
  mode_contributions: ...
  zero_hit_or_extinction: ...
  paired_risk_difference: ...
  wall_seconds_including_training: ...
  coverage_test_id: ...
  exact_oracle_test_id: ...
  verdict: pass_fail_inconclusive_not_found
~~~

每 경로의 로그는 최소한 (board, policy, root, path, parent, fork_tick, mode, changed_random_event_ids, logP, logQ, event flag, failure_tick, cost)로 한다. 동시 이벤트 순서 및 실행 버전을 포함한다. 추정기 버전과 실패 정의 버전을 함께 잠근다. 기존 기준판과 후보의 원래 확률법칙이 동일한지 확인한 후 비교한다. 근거: 조건부 경로 확률과 분할 https://arxiv.org/pdf/1505.02674 ; IS 반례 https://drupalgsb-dev.cc.columbia.edu/sites/default/files-efs/pubfiles/4272/glasserman_wang.pdf ; 짝 비교 https://informs-sim.org/wsc08papers/027.pdf .

## 10. 확인되지 않은 증거와 한계

- 실제 자동차 인바운드 공장의 8.604일 연쇄 품절 빈도 및 원인별 배치 비중: not found.
- 해당 판의 수요·교통·수리·공통원인 공동분포와 독립 외부 검증 데이터: not found.
- 자동차 산업 전반에 강제되는 단일 희귀사건 임계·허용 ESS·분할 단계 수: not found.
- 현재 프로젝트 엔진의 원래 난수분포 로그, 조건부 상태 복제 및 실제 가중치 보존 코드 감사: not found. 이 보고서에서는 저장소의 다른 파일이나 기존 실험을 수정·실행하지 않았다.
- 지정 2025 리뷰의 전문 및 2019 유통망 연구의 수치표는 접근 실패: not found. 두 연구는 출판사 초록에서 확인되는 범위로 한정. 일부 PDF 스크린샷 생성이 실패했으므로 텍스트 추출에서 읽은 표를 인용했다. Glasserman & Liu의 PDF 표와 Caltech 자료의 PDF 표는 텍스트로 확인했다.
- 제안된 대형판 보류 시험은 실제 실행하지 않았다. 소형 네트워크 2개에서만 Python 통계 실험을 수행했다. 전체 DES와 외부 공개 코드를 실행한 것은 아니다.
- 샘플링 가속이 모델의 현실 오차를 보정하지 않는다. 위 구간은 가정한 확률법칙에서의 Monte Carlo 불확실성만 다루며 실제 분포 추정·모델 형식·측정 오차는 별도다. S2 §1 https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

## 11. 최종 권고와 출처 매핑

| ID | 권고 | 구분 및 적용 조건 | 근거 URL |
|---|---|---|---|
| X032-R01 | 기간 최초 도달 연쇄사건, 전파와 공통원인 구별, 모집단·초기상태 고정 | 확립된 최초도달 개념 + 프로젝트 제안 | https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; https://business.columbia.edu/sites/default/files-efs/pubfiles/4290/glasserman_liu_simulation.pdf |
| X032-R02 | 희귀 검토 기준 \(10^{-3}\), 보편 규격 아님; 0회도 정확 상한 보고 | 관행 및 확립된 이항 추론 | https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; https://arxiv.org/abs/2305.02434 |
| X032-R03 | 원인 과표집은 원래 배치 비중으로 층화 가중, 비중 없으면 조건부 결과만 | 전확률 항등식 + 제안 | https://doi.org/10.1080/00401706.1995.10484303 ; https://drupalgsb-dev.cc.columbia.edu/sites/default/files-efs/pubfiles/4272/glasserman_wang.pdf |
| X032-R04 | 실제 경로의 조건부 확률비 및 지지집합 감사, 모드 혼합 | 확립된 IS 조건 | https://www.columbia.edu/~khl2114/files/1-s2.0-S1876735411000250-main.pdf ; https://drupalgsb-dev.cc.columbia.edu/sites/default/files-efs/pubfiles/4272/glasserman_wang.pdf ; https://doi.org/10.1080/00401706.1995.10484303 |
| X032-R05 | ESS와 사건 가중치 집중도를 진단으로만 사용 | 관행의 한계 및 제안 | https://doi.org/10.1111/insr.12500 ; https://arxiv.org/abs/1809.04129 |
| X032-R06 | 최초 통과의 정확 상태 복제, 원래 조건부 미래, 동점·소멸 처리 | 해당 분할 정리의 조건 | https://doi.org/10.1109/WSC.2006.323046 ; https://doi.org/10.1214/16-AAP1185 ; https://arxiv.org/pdf/1505.02674 |
| X032-R07 | SuS MCMC의 조건부 목표와 의존성 별도 검증 | 확립된 방법 + 적용 조건 | https://doi.org/10.1016/S0266-8920(01)00019-4 ; https://uqpyproject.readthedocs.io/en/latest/reliability/subset.html |
| X032-R08 | 여러 실패 모드 및 high-dimensional 경로에서 과소평가 방지 | 문헌 반례, 연구 쟁점 | https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; https://drupalgsb-dev.cc.columbia.edu/sites/default/files-efs/pubfiles/4272/glasserman_wang.pdf ; https://doi.org/10.1287/mnsc.2023.4973 |
| X032-R09 | 블랙박스 확률 인증은 검증된 포함관계·가정 아래만 | 연구 결과의 적용 한계 | https://www.jorsc.shu.edu.cn/EN/Y2025/V13/I3/750 ; https://proceedings.mlr.press/v130/arief21a.html |
| X032-R10 | 기준판 재사용 및 동일 시드를 짝/군집으로 기록하고 공분산 반영 | 확립된 짝 분산 + 제안 | https://informs-sim.org/wsc08papers/027.pdf ; https://doi.org/10.1109/WSC.1990.129543 |
| X032-R11 | 소형 exact DP·공개 분포·PRISM 검증 후 보류 대형판 | 프로젝트 제안; §6 자체 코드·실행 | https://www.prismmodelchecker.org/benchmarks/ ; https://github.com/prismmodelchecker/prism-benchmarks/ ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html ; https://business.columbia.edu/sites/default/files-efs/pubfiles/4290/glasserman_liu_simulation.pdf |
| X032-R12 | 편향·포함률·과소 상한의 독립 반복 시험, 실패 추정기 배제 | 제안한 판정 계약; 문헌의 근거 | https://arxiv.org/abs/2305.02434 ; https://arxiv.org/pdf/1505.02674 ; https://drupalgsb-dev.cc.columbia.edu/sites/default/files-efs/pubfiles/4272/glasserman_wang.pdf |
| X032-R13 | 동일 계산시간의 분산·비용 효율 비교, 생산재고 결과를 그대로 이전하지 않음 | 발표된 실험 + 제안 | https://business.columbia.edu/sites/default/files-efs/pubfiles/4290/glasserman_liu_simulation.pdf ; https://doi.org/10.1287/opre.2019.1852 |
| X032-R14 | 학습·탐색과 본 평가를 분리하고 점수·가중치·계보·모집단의 버전을 보존 | 프로젝트 제안 | https://doi.org/10.1007/s10479-005-5724-z ; https://arxiv.org/pdf/1505.02674 ; https://proceedings.mlr.press/v130/arief21a.html |
