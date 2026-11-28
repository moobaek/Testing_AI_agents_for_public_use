---
id: X002-webgpt
question_id: X002
domain: logistics
source: webgpt
title: 초그래프 매칭의 안정성 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #2 — 부족 품목이 균등해졌는데도 생산 기아가 남는 현상이 매칭 구조 자체의 제약인지 구분해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X002 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X002 연구보고서 — 보완적 5개 입력의 확률적 하이퍼그래프 매칭, 재고 안정성 및 29대 물류 제약

조사일: 2026-11-28 (KST). 방법: 일반 채팅에서 직접 웹 검색, 논문 원문 텍스트·저널 서지·저자 공개 재현 노트 확인, 지정 GitHub 저장소 읽기, Python/NumPy/Numba 독립 수치 실험. Deep Research 미사용.

## 0. 결론 및 판정

**채택 권고: 하이퍼그래프 매칭은 배차 정책 자체보다 먼저, 보존식과 불가능성 증명서를 만드는 진단 도구로 도입한다. VQML은 대안 BOM 간 자원 배분의 후보이지 29대 배차의 검증된 해결법이 아니다.**

1. 단일 조립 BOM이 5종을 동시에 소모한다면, 5개 평균 유입률이 같다는 것은 흐름 균형의 필요조건에 불과하다. 외생 독립 Poisson 도착, 폐기·다른 소비처 없음이라는 모형에서는 그 BOM의 접속행렬 계수가 1이므로 어떠한 매칭 정책도 전체 재고를 양의 재귀(positive recurrence)로 만들 수 없다. 서로 다른 유입률이면 차이는 선형으로 누적되고, 같은 유입률이어도 독립적인 변동은 사라지지 않는다. 근거: https://arxiv.org/pdf/2607.18935 ; https://doi.org/10.1287/13-SSY097 .
2. 2026년 Mathieu의 프리프린트는 일반 하이퍼그래프에서 정확한 안정화 가능 영역과 가상 대기열 정책을 제시한다. Nguyen–Bušić의 별도 프리프린트도 온라인 배정 방식으로 같은 종류의 대수적 조건을 얻는다. 두 결과는 최신 이론 근거이며, 심사 완료 또는 TAKT 적용 검증으로 분류하지 않는다. https://arxiv.org/abs/2607.18935 ; https://arxiv.org/abs/2607.23778 .
3. 트럭 배차는 유입을 바꿀 수 있으므로 외생 도착 정리를 그대로 적용하면 안 된다. 조립 재고가 작아져도 공급사 재고, 운송 중 재고, 미완료 작지가 증가하면 단순한 부족 이동일 수 있다. 공급 생산과 외부 수요를 바꾸지 않는 한, 전체 시스템 경계의 보존식은 배차로 제거할 수 없다. 본문 §2, §5의 도출; https://doi.org/10.1287/moor.1060.0196 .
4. 직접 시행한 5종 모형에서는 균등 유입의 종료 잔량 평균이 24,780틱에서 128.53개, 4배 기간에서 252.13개였고, 불균형의 예에서는 624.13개에서 2,527.47개로 증가했다. 29대 추상 운송 모형의 잉여 공급 사례에서 조립 평균 재고가 320.8→40.9개가 되어도 상류 평균 재고는 2.9→285.8개로 증가했다. 이는 본 조사 자체의 합성 실험값이며 실제 Leipzig 수치가 아니다(§6의 완전 재현 코드).
5. 실제 29대 판의 새 매칭·용량 스윕: **not found / 미실행**. 지정 저장소 master의 재귀 트리 및 관련 보고서를 조사했으나 시뮬레이션 소스, 원시 배송·BOM·시드별 상태, 실행 가능한 판을 찾지 못했다. 일부 최상위 디렉터리는 gitlink이며 별도 엔진 저장소를 탐색하거나 실행할 권한·위치가 주어지지 않았다. 기존 원문에는 29대 머무름 정책의 정시율 개선과 비용 방향 불명, 판정 계약 미충족이 기록돼 있다. 따라서 새 정책 채택은 보류한다. 내부 자료: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

### 증거 수준

- 확립: 기존 동료심사 연구 및 명시한 가정 아래 보존식·선형대수·확률 계산의 직접 도출.
- 신규 이론: 2026년 프리프린트의 명시된 모형·정리·증명. 저널 게재 확인은 not found.
- 수치 관찰: 저자 공개 시뮬레이션 또는 본 조사 독립 합성 실험. 정리나 실차 결과가 아니다.
- 설계 제안: TAKT 계측 및 배차 정책. 검증 전에는 성능을 보장하지 않는다.
- 내부 사실: 프로젝트 문서에 기록된 잠정 실측·코드 설명. 외부 독립 검증이 아니다.

## 1. 조사 범위와 원문 확인

| ID | 저자·연도·venue | 확인한 내용 | 원문 URL |
|---|---|---|---|
| S1 | Jean Mairesse, Pascal Moyal (2016), Journal of Applied Probability 53(4), 1064–1077 | 일반 그래프의 안정 조건, 비이분성, ML | https://arxiv.org/abs/1404.6677 ; https://doi.org/10.1017/jpr.2016.65 |
| S2 | Youssef Rahme, Pascal Moyal (2021), Advances in Applied Probability 53(4), 951–980 | 초기 하이퍼그래프 일반화, 불안정 구조 및 완전 3-균일 정리 | https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/stochastic-matching-model-on-hypergraphs/4224343660486E48DE9489C729134439 ; https://arxiv.org/pdf/1907.12711 ; https://doi.org/10.1017/apr.2021.8 |
| S3 | Mohammadreza Nazari, Alexander L. Stolyar (2019), Queueing Systems 91, 143–170 | EGPD, 부호 있는 가상 큐, 보상 최적화와 실제 매칭 | https://ideas.repec.org/a/spr/queues/v91y2019i1d10.1007_s11134-018-9593-y.html ; https://arxiv.org/pdf/1608.01646 ; https://doi.org/10.1007/s11134-018-9593-y |
| S4 | Fabien Mathieu (2026), arXiv cs.NI, 2607.18935 | 일반 하이퍼그래프 정리 3.1, candy 반례, VQML 증명 | https://arxiv.org/abs/2607.18935 ; https://arxiv.org/pdf/2607.18935 ; https://doi.org/10.48550/arXiv.2607.18935 |
| S5 | Doan Dai Nguyen, Ana Bušić (2026), arXiv cs.DM, 2607.23778 | 온라인 배정, L+-MaxWeight, 정리 3.1·4.1·5.1 | https://arxiv.org/abs/2607.23778 ; https://arxiv.org/pdf/2607.23778 |
| S6 | Céline Comte, Fabien Mathieu, Sushil Mahavir Varma, Ana Bušić (2024), Online Stochastic Matching: A Polytope Perspective, arXiv 원문 서지 | 그래프 보존 다면체, 안정 정책과 흐름 기하 | https://arxiv.org/abs/2112.14457 ; https://github.com/balouf/stochastic_matching |
| S7 | Itai Gurvich, Amy Ward (2014), Stochastic Systems 4(2), 479–523 | 유한기간 보관비, imbalance process, 이산 검토 | https://pubsonline.informs.org/doi/10.1287/13-SSY097 ; https://doi.org/10.1287/13-SSY097 |
| S8 | Süleyman Kerimov, Itai Ashlagi, Itai Gurvich (2024), Management Science 70(5), 2799–2822 | 일반위치 조건의 상수 regret, 주기적 clearing | https://pubsonline.informs.org/doi/10.1287/mnsc.2021.01215 |
| S9 | Erica L. Plambeck, Amy R. Ward (2006), Mathematics of Operations Research 31(3), 453–477 | ATO에서 생산 용량·가격·조립 순서 공동제어 | https://pubsonline.informs.org/doi/10.1287/moor.1060.0196 |
| S10 | Leandros Tassiulas, Anthony Ephremides (1992), IEEE Transactions on Automatic Control 37(12), 1936–1948 | 제약된 서비스 일정과 최대 처리량 안정 영역 | https://drum.lib.umd.edu/items/571fda52-aefb-4497-9a2d-69d8c7c907b9 ; https://doi.org/10.1109/9.182479 |
| S11 | European Parliament and Council (2006, 통합본 2024-12-31), Regulation (EC) 561/2006 Arts. 6–8 | 운전·휴게·휴식 제약 | https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 |
| S12 | Mathieu 등의 Stochastic Matching 공개 동반 노트·소프트웨어 | candy 입력, LP, 시뮬레이션, 수치 반례 | https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html ; https://github.com/balouf/stochastic_matching ; https://pypi.org/project/stochastic-matching/ |

원문 확인 한계: S2의 출판 서지와 2019 공개 원고, S3의 2019 서지와 2018 공개 원고, S4의 PDF v2(2026-07-29), S5의 PDF v1(2026-07-26)을 열어 해당 절을 확인했다. S4의 2026-11-19 v3 및 S5의 2026-09-30 v2는 검색에 나타나지만 명시 버전 PDF/HTML 직접 열기는 실패했다. S4 v3의 새로운 대기열 경계 정리 전체 증명 및 상수: not found(이번 직접 열람 범위). 초록 사본 https://searcharxiv.org/abs/2607.18935 에서는 비전사 support 흐름에 ε-근접하면 평균 큐가 Ω(1/ε)라고 보고하나, v2와 섞어 정리 번호·상수를 단정하지 않는다. PDF 화면 스크린샷 요청도 실패하여 PDF의 추출 텍스트를 사용했다. S6–S11의 일부는 저자/저널 공식 초록·서지 범위로 확인했으며 세부 증명 검토로 표시하지 않는다. S12 동반 노트는 검색에서 노트 본문 및 수치를 확인했으나 직접 재열기 실패; 저장소 공개 페이지 및 PyPI 확인. 최신 소프트웨어 특정 커밋·버전별 API 일치 여부는 not found. 조사 범위 밖 결과가 존재하지 않는다는 뜻은 아니다.

내부 출처:
- P1 프로젝트 브리프: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md
- P2 Leipzig 거꾸로 그래프: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md
- P3 복귀 선택 결과: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md
- P4 X002 발주 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/prompts/X002.md

## 2. 모델 정의: 부품·배치·트럭을 같은 행렬로 혼동하지 않는다

### 2.1 조립 경계

클래스 $i=(p,\mathrm{SKU},\mathrm{variant})$는 공장·품목·호환 변형이 같은 재고의 단위다. 품질/서열/시간창 때문에 호환되지 않는 품목은 별도 클래스다. 동일 재고의 로트 ID는 현재 저장하지 않는다는 P1 설명을 따른다. 작지나 예약에 필요한 추적은 수량 배분으로 구현하되 실물 로트 식별이라고 주장하지 않는다.

| 기호 | 정의 | 단위 |
|---|---|---|
| $n,m$ | 클래스, 합법적인 배치 유형의 수 | 개 |
| $A\in\mathbb Z_+^{n\times m}$ | 접속행렬, $A_{ie}$는 배치 e의 클래스 i 소모량 | 부품/배치 |
| $X_i(t)$ | 시점 t의 사용 가능한 물리 재고 | 부품 |
| $N_i(t)$ | 시작 후 t까지 실제 도착(하차·검수·사용 가능 반영) 누계 | 부품 |
| $M_e(t)$ | e 배치의 실제 시작 누계; 소비가 시작 때 일어난다는 가정 | 배치 |
| $\lambda_i$ | 외생 모형 장기 평균 도착률 또는 관측 기간 $\hat\lambda_i=N_i(T)/T$ | 부품/틱 |
| $\mu_e$ | 장기 매칭/시작률 또는 $\hat\mu_e=M_e(T)/T$ | 배치/틱 |
| $D_w,r_w,d_w,c_w,q_w$ | 작지, 공개·납기·종료 틱 및 주문량 | 틱, 제품 수량 |
| $L_i(t),S_i(t)$ | 수송 중, 공급사 또는 상류의 가용 재고 | 부품 |
| $B_w(t)$ | 미완료 작지의 잔량 | 제품 |

출처 및 범위: 접속행렬과 외생 도착 모형은 S2–S4, https://arxiv.org/pdf/2607.18935 ; https://arxiv.org/pdf/1608.01646 . TAKT에서 배치가 수요·라인 가용성·모든 BOM 재고를 요구한다는 사실은 P1, P2. 위 클래스 세분화와 계측 필드는 본 조사 설계 제안이다.

하이퍼에지 $e$는 실제 생산 가능한 BOM이며 단순 운송 투어가 아니다. 반복 수량은 $A_{ie}>1$로 표현한다. 예: 5종 모두 1개 소모하는 조립품 $A=\mathbf1_5$ (5×1). 서로 다른 조립품의 BOM이 실제로 다르고 수요가 허용하는 경우에만 열을 추가한다. 품목 하나의 폐기/외부 판매를 열 $e_i$로 추가할 수 있다는 수학과, 실제 그 행동을 허가받았다는 운영 사실을 분리한다.

공장 내 매칭 순간 제약:
$$A\,m(t)\le X(t)+a(t),\quad m(t)\in\mathbb Z_+^m,\quad m(t)\in\mathcal U_{\rm demand,line}(t).$$

입고와 착수 이벤트의 순서가 같은 틱에서 중요하므로 기준판 엔진 순서를 고정한다. 위 식은 입고가 먼저인 예이며 실제 엔진과 대조해야 한다.

### 2.2 외생 매칭과 제어 가능한 유입

외생 실험은 각 클래스가 독립 Poisson으로 도착하며 주문·라인 제약 없이 즉시 소비 가능한 매칭 시스템(S4 §3). TAKT에서는 차량의 출발, 상차, 운전, 휴게, 도크, 하차가 유입을 결정하므로 $N_i^\pi$ 자체가 정책 $\pi$의 결과다. 따라서 배차 이후의 $\hat\lambda^\pi$를 외생 정리의 입력으로 역인과적으로 사용하지 않는다.

공급사–운송–조립의 간단한 재고식:
$$
\begin{aligned}
S_i(t+1)&=S_i(t)+g_i(t)-u_i(t),\\
L_i(t+1)&=L_i(t)+u_i(t)-v_i(t),\\
X_i(t+1)&=X_i(t)+v_i(t)-(Am(t))_i .
\end{aligned}
$$
$g$: 공급 생산/외부 입고, $u$: 상차, $v$: 하차 사용 가능, 각각 부품/틱. 합하면 $Z_i=S_i+L_i+X_i$에 대해
$$Z(t+1)-Z(t)=g(t)-Am(t).$$
이것은 물류 이동이 내부 이동이면 서로 상쇄되는 직접 유도이다. 공장 간 제조 변환이 있으면 전 공장 물질수지 행렬에 투입·산출·스크랩을 별도 기입해야 한다. 단순 합산은 동일 클래스 단위가 보존되는 경계에서만 적용한다. 관련 ATO 제어 연구: https://doi.org/10.1287/moor.1060.0196 ; https://www.gsb.stanford.edu/faculty-research/working-papers/asymptotically-optimal-control-assemble-order-system-capacitated .

관측 권고: 틱·이벤트별 공급 생산, 상차/하차/도착 예정, 사용 가능 수량, 소비, 폐기·반송, WIP, 재고 상한에서 거절된 수량, 각 작지의 release/due/close, 남은 수량, 모든 후보 투어의 합법성, 차량·도크 자원 상태를 기록한다. 계획과 실제 도착을 섞지 않는다. 닫힌 경계에서 항별 보존 잔차가 0이 아닌 경우 모델 식이 아니라 계측부터 수정한다(P1, P2 및 위 직접 유도).

## 3. 흐름 보존, 정확한 안정화 영역, 5종의 불가능성

### 3.1 필요조건의 도출

폐기·유실·외부 방출이 없는 경계에서 경로별 정확한 항등식:
$$X(T)=X(0)+N(T)-AM(T).$$
$T$로 나누면
$$\frac{X(T)-X(0)}{T}=\frac{N(T)}{T}-A\frac{M(T)}{T}.$$
도착 대수의 법칙과 매칭 장기률의 존재 및 재고의 rate stability $X(T)/T\to0$를 가정하면
$$A\mu=\lambda,\qquad \mu\ge0.$$
정상상태에서 유입·유출이 균형이어야 한다는 필요조건이며, 역은 일반적으로 거짓이다. S4 Proposition 5.1은 독립 Poisson 모형에서 엄밀한 필요조건을 증명한다. https://arxiv.org/pdf/2607.18935 ; S6 https://arxiv.org/abs/2112.14457 .

### 3.2 정확한 영역

S4 v2 정리 3.1의 전제: 유한 개 클래스, $\lambda_i>0$ 독립 Poisson, 비어 있지 않은 정수 소비 벡터, 도착 epoch 의사결정(여러 가상 활성 허용), 가산 상태 Markov 정책, 실물 비음수, 임의 대기 허용, 원문에 명시된 활성 횟수 조건. 양의 재귀는 정상분포를 갖는 재귀류의 안정성이지 모든 시점에서 재고가 작다는 뜻이 아니다.

$$\mathcal C=\operatorname{cone}(A)=\{A\mu:\mu\ge0\}.$$
다음은 동치이다.
- 안정 정책이 존재한다.
- $\lambda\in\operatorname{int}_{\mathbb R^n}\mathcal C$ (상대 내부가 아닌 전체 공간 내부).
- $\operatorname{rank}(A)=n$이고 모든 열에 양의 흐름을 주는 $A\mu=\lambda,\ \mu>0$가 존재한다.
- 비음수 해 중 양의 성분에 해당하는 열들이 전체 클래스 공간을 span하는 해가 존재한다.
- $A^\top y\ge0$를 만족하는 모든 $y\ne0$에 대해 $y^\top\lambda>0$이다.

출처: S4 §3, Thm 3.1, https://arxiv.org/pdf/2607.18935 . S5는 표기가 반대($A\lambda=\mu$)이며 양의 해와 전사성 조건을 Thm 5.1로 연결, 온라인 배정 L+-MaxWeight가 최대 안정 영역을 달성한다고 증명한다. https://arxiv.org/pdf/2607.23778 . 두 연구의 정책·도착 모델 정의가 동일하다고 가정하지 않는다.

실행용 판별: rank를 구하고 LP
$$\max_{\mu,\eta}\ \eta \quad {\rm s.t.}\quad A\mu=\hat\lambda,\quad \mu_e\ge\eta\ \forall e,\quad \eta\ge0.$$
rank=n 및 $\eta^*>0$이면 해당 외생 모형의 내부점이다. 불가능하면 cone 밖, $\eta^*=0$이면 경계(또는 rank 부족), rank<n이면 전체공간 내부 없음이다. $\eta$는 배치/틱이고 열 스케일에 민감하므로 물리적 용량 slack과 동일시하지 않는다. rate 추정 오차를 별도로 전파한다. 대안으로 $A^\top y\ge0,\ y^\top\lambda\le0,\ \|y\|_1=1$인 증명서를 부호 경우별 LP로 구한다. cone 외부의 엄격한 음수 증명서이면 $y^\top X(T)\le y^\top X(0)+y^\top N(T)$이므로 재고 크기의 선형 성장 하한을 얻는다. 도출 및 근거 S4 §5.

### 3.3 한 개의 5종 BOM

$A=(1,1,1,1,1)^\top$는 rank 1이다. $A\mu=\lambda$는 $\lambda_1=\cdots=\lambda_5$일 때만 가능하다. 따라서 독립 도착 가정 하의 양의 재귀 가능 영역은 빈 집합이다(모든 양의 도착률에 대해). $\mathbf e_i-\mathbf e_j$는 좌영공간에 있으므로
$$X_i(T)-X_j(T)=X_i(0)-X_j(0)+N_i(T)-N_j(T).$$
매칭 시각, 우선순위, VQML은 이 차이를 바꾸지 못한다.

- $\lambda_i\ne\lambda_j$: 장기 차이/T는 $\lambda_i-\lambda_j$. 빈 초기 재고의 경우 $M(T)\le\min_i N_i(T)$, 따라서
$$\sum_i X_i(T)\ge\sum_i N_i(T)-5\min_iN_i(T).$$
장기 단위시간 하한은 $\sum_i\lambda_i-5\min_i\lambda_i$. 모든 재고가 작아질 수 없다는 정책 독립 증명이다.
- 독립 Poisson 동일률 r: $N_i-N_j$는 평균 0, 분산 $2rT$의 차분이다. 중심극한 근사에 의해 $E|N_i-N_j|\sim 2\sqrt{rT/\pi}$; 평균이 같아도 큐 차이의 스케일이 $\sqrt T$로 커진다. Bernoulli 동시 틱 모형의 대응 분산은 $2r(1-r)T$. 이는 단순 확률 계산으로, 정리와 별개로 확인 가능한 결과다.
- 반대로 다섯 클래스가 항상 동일 수량으로 동시에 들어오는 상관 도착이면 $N_i=N_j$이고, 수요·라인이 충분하면 그날의 키트를 즉시 소비하여 0 재고 유지가 가능하다. 이는 독립 도착 가정 위반의 명시적 반례이지 S4의 반박이 아니다.
- 실제 단일 BOM에서 조립을 일부러 기다리는 정책은, 주어진 유입·무제한 수요·라인 제약 없음일 때 매 순간 가능한 최대 매칭 횟수 $\min_i (X_i(0)+N_i(t))$를 달성하는 즉시 매칭보다 총 잔량을 줄일 수 없다. candy의 대안 에지 결과를 단일 BOM의 고의 정지 허가로 해석하면 안 된다.

출처: https://arxiv.org/pdf/2607.18935 (단일 하이퍼에지 예와 Thm 3.1); https://doi.org/10.1287/13-SSY097 (imbalance process). 위 5종 식은 그 모델의 직접 특수화 및 직접 계산이다.

### 3.4 좌영공간 계측과 완전 하이퍼그래프

$Y$를 $\ker A^\top$의 기저 행렬로 놓으면 $Y^\top A=0$, 
$$W(t)=Y^\top X(t)=Y^\top(X(0)+N(t)).$$
Gurvich–Ward(2014)는 이 종류의 imbalance로 순간 보관비의 완화 하한
$$\underline H(t)=\min_{x\ge0}\{h(x):Y^\top x=W(t)\}$$
및 유한기간 $\int_0^T \underline H(t)dt$를 다룬다. dedicated-item 조건 등의 가정과 고도착률 극한에서 이산 검토 정책이 하한에 접근한다. 임의의 유한 TAKT 판, 고정된 작지 납기·운송 장부의 최적성 정리는 아니다. https://pubsonline.informs.org/doi/10.1287/13-SSY097 .

S1의 단순 연결 그래프에는 독립집합 $I$와 이웃 $\Gamma(I)$에 대해 $\lambda(I)<\lambda(\Gamma(I))$ 및 비이분성 조건, ML 안정화 결과가 있다. S2의 완전 3-균일 하이퍼그래프(클래스 수 ≥4)에서는 $\lambda_i/\sum_j\lambda_j<1/3$가 필요충분이다. S4 v3 초록은 완전 k-균일까지의 일반화를 보고한다. 예를 들어 n>k인 모든 k-부분집합이 실제 허용되는 경우 조건은 $\lambda_i<(\sum_j\lambda_j)/k$이다(정규화한 열의 convex hull은 hypersimplex라는 직접 기하 도출). n=k=5에서는 등률 1/5가 경계이고 rank=1이라 불가능하다. 5개의 대체 불가 입력을 한 번에 쓰는 BOM은 완전 k-균일 대체망과 같지 않다. https://arxiv.org/abs/1404.6677 ; https://arxiv.org/pdf/1907.12711 (Theorem 1); https://arxiv.org/pdf/2607.18935 ; https://searcharxiv.org/abs/2607.18935 .

## 4. 가상 큐와 즉시 매칭 반례

### 4.1 VQML의 실제 알고리즘과 안정성 논리

S4 v2 §5.3.1에서 $q(t)\in\mathbb Z^n$는 음수 허용 가상 대기열, $a(t)$는 epoch별 단일 도착 벡터. 실물 가능 여부를 무시한 가상 선택:
$$s(t)\in\arg\max_{s\in\mathbb Z_+^m,\ \|s\|_1\le2}q(t)^\top As,\quad q(t+1)=q(t)+a(t)-As(t).$$
모든 에지 점수 최대가 0 이하이면 idle $s=0$; 그 밖에 원문 결정적 tie break. v2의 budget 2는 단일 품목 에지도 포함하는 증명에 필요한 여유이며, 한 틱에 트럭 두 대를 항상 사용할 수 있다는 뜻이 아니다.

실물 계층: 가상 에지를 미완료 매칭 목록에 추가, 실물 도착 후 오래된 목록부터 각 클래스의 미할당 재고를 부족 수량만큼 예약, 채워진 에지만 실물에서 제거. 예약 부족 $D$와 미할당 $U$에 대해 $q=U-D$, $U_iD_i=0$, 미완료 목록 길이 $\le\sum q_i^-$, 실제 재고합 $\le\sum q_i^++(a_{\max}-1)\sum q_i^-$ ($a_{\max}=\max_e\sum_i A_{ie}$). 논문의 부등식은 무제한 실물 큐와 이 할당 절차의 결과이지 임의 ERP의 재고식이 아니다.

증명 개요: 내부점이면 정규화된 도착률 $\bar\lambda$의 모든 부호 방향에 대해 작은 $\epsilon>0$만큼 이동한 흐름도 예산 2인 가상 행동의 convex hull에서 가능하다. 이를 MaxWeight 선택과 비교하면 제곱 노름에 대해 일정 상수 C와 $-2\epsilon\|q\|_1$ 형태의 조건부 드리프트 상한을 얻는다. bounded increments, 0 접근 가능성, Foster–Lyapunov, 실제 할당의 bound를 차례로 사용한다. 직접 확인 범위 S4 Lemma 5.2–5.5; https://arxiv.org/pdf/2607.18935 . S3에서 보상 $r_e$를 포함한 EGPD는 장기 보상/효용 최대화를 목표로 하며 부호 있는 큐 및 실제 완료 절차를 제공한다. 가상 안정과 보상 최적화 가정, 소규모 조정 파라미터에 대한 극한이 있으며 현재의 고정 장부와 동일한 목적함수가 아니다. https://arxiv.org/pdf/1608.01646 ; https://doi.org/10.1007/s11134-018-9593-y .

### 4.2 최근 논문의 candy 반례(정리 및 수치)

S4 §4의 7클래스 7에지: 두 삼각형과 연결 3에지. 열 순서 (12,13,23,56,57,67,345)로
$$A=\begin{pmatrix}
1&1&0&0&0&0&0\\
1&0&1&0&0&0&0\\
0&1&1&0&0&0&1\\
0&0&0&0&0&0&1\\
0&0&0&1&1&0&1\\
0&0&0&1&0&1&0\\
0&0&0&0&1&1&0
\end{pmatrix}.$$
실제 해는 유일하며 중앙 에지 흐름 $\mu_{345}=\lambda_4$.
$$|\lambda_1-\lambda_2|<\lambda_3-\lambda_4<\lambda_1+\lambda_2,$$
$$|\lambda_7-\lambda_6|<\lambda_5-\lambda_4<\lambda_6+\lambda_7.$$
엄격 양의 $\lambda$ 전제에서 두 부등식이 안정 영역이다. 
$$\lambda^\alpha=(1,1,3\alpha,\alpha,3\alpha,1,1),\qquad
\mu^\alpha=(1-\alpha,\alpha,\alpha,\alpha,\alpha,1-\alpha,\alpha).$$
$0<\alpha<1$이면 VQML로 안정 가능. 그러나 모든 즉시 매칭 정책(greedy, non-idling)은 $\alpha<2/21\approx0.095238$에서 불안정하다. 이유: bridge 큐 존재 확률 상한 $3\alpha/2$, 중앙 에지 처리률 $r_h\le21\alpha^2/2$인데 안정 시 필요한 $r_h=\alpha$. Remark 4.1의 경로별 하한은
$$\liminf_{T\to\infty}Q_4(T)/T\ge\alpha-21\alpha^2/2>0.$$
예: $\alpha=.05$에서 하한 0.02375 클래스4/시간(원문 Poisson rate 단위). $\lambda=(1.5,1,1.1,1,1.1,1,1.5)$에서는 $\mu_{23}=\mu_{56}=-.2$, cone 밖. 출처: https://arxiv.org/pdf/2607.18935 (Props. 4.1–4.2, Remark 4.1).

저자 Figure 2 및 동반 노트 관찰:

| 수치 사례 | 결과 | 증거 구분 |
|---|---|---|
| $\alpha<2/21$ | 모든 greedy 정책 양의 재귀 불가 | 원문 증명 |
| greedy ML 임계값 약 0.45 | ML의 수치 추정 경계, 정확한 경계 증명 아님 | Figure 2, 조건별 10^7 도착 |
| VQML, $\alpha\in(0,1)$ | 안정 영역 전부 | 정리; 저자 수치 관찰은 보조 |
| 랜덤 rate 20,000개 | 닫힌형 부등식과 소프트웨어 LP 판별 불일치 0 | 공개 노트의 결과 |
| $\alpha=.50,.60,.70,.80$ | 관측 중앙 처리률 .4960,.5949,.696 또는 .6947? 정정: 노트 원문 .6947,.7928; 목표 .5,.6,.7,.8 | 노트 10^6 도착, seed=1 |

마지막 행의 관측값은 반올림된 노트 출력이다. 출처: https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html ; https://arxiv.org/pdf/2607.18935 . 이번 조사에서 10^7회 candy 실험을 독립 재실행하지 않았다. 더 정확한 ML 임계값·유한 판에서 최적 대기 길이: not found.

### 4.3 더 작은 5클래스 유한 반례(직접 구성)

가정적 합법 BOM {1,2}, {1,3,4}, {2,5}, 각 1개 주문 대기, 초기 재고 0, 순서 1,2,3,4,5가 한 개씩 도착, 모두 납기 여유. 즉시 탐욕은 2 도착 때 {1,2}를 소비하여 종료까지 1키트, 남은 {3,4,5}는 매칭 불가. 대기 정책은 4 도착 때 {1,3,4}, 5 도착 때 {2,5}를 소비하여 2키트·잔량 0. 단일 BOM이 아니라 공유 입력이 있는 여러 BOM의 반례이다. {1,2}의 작지가 끝까지 남으므로 그 자체로 고정 장부 우월성을 증명하지 않는다. 구조적 근거 S4 candy 및 S7의 비가역 매칭: https://arxiv.org/pdf/2607.18935 ; https://doi.org/10.1287/13-SSY097 . 이 사례 자체는 본 조사 구성.

## 5. 29대 적용 전: 실제 용량 영역, 수요, 시간 지평

### 5.1 제어되는 배차의 필요조건

외부 수요 발생률 $d_e$[배치/틱], 평균 생산 능력 $\bar b_e$, 공급사 가용률 $g_i$, 실제 합법적으로 가능한 배송률 집합 $\mathcal R_{29}$을 구별한다. 모든 외부 수요를 장기 서비스하려면, 손실/폐기 없는 단일 조립 경계에서
$$\exists v\in\mathcal R_{29}: v=Ad,\quad d_e\le\bar b_e,\quad v_i\le g_i.$$
이는 공급사에 입고를 보류할 수 있는 경우의 필요조건이며, 전체 공급 재고까지 안정화하고 공급 유입이 외생 고정이면 $g=Ad$ 등 전체 물질수지도 요구된다. 용량 여유를 가질 수 없거나 지연/상관 구조가 나쁘면 필요한 평균식만으로 충분하지 않다. 예를 들어 배송 후보 b가 품목별 $v_b$를 내리고 실제 점유 시간 $\tau_b$를 소모한다면 완화 모델의 배송률 $\sum_b v_b z_b$, 차량 제약 $\sum_b\tau_b z_b\le29$ ($z_b$는 투어/틱, $\tau_b$는 트럭-틱/투어)로 표현할 수 있다. 도크 시간창, 용량, 경로, 휴게 및 준비시각을 무시한 convex relaxation은 상한일 뿐이다. 시간이 겹치는 상태 라벨(휴게 중 복귀 등)을 두 번 세지 않는다.

관련 이론 S10의 제약 서비스 영역 및 MaxWeight: https://drum.lib.umd.edu/items/571fda52-aefb-4497-9a2d-69d8c7c907b9 . S9는 생산·가격·조립을 공동제어하는 ATO 극한 최적화: https://doi.org/10.1287/moor.1060.0196 . 위 식과 실제 경로 적용은 본 조사 제안.

29대 × 24,780틱 = 718,620 트럭-틱은 총 시간 예산의 물리 상한일 뿐, 그만큼 자유 운송 가능하다는 뜻이 아니다. P1에 명시된 연속운전 540틱, 일일운전 1,080틱, 휴게 90틱, 일일휴식 1,320틱의 기존 구현 및 모든 다른 법 감사 항목을 유지한다. 실제 법률에는 예외·주간·2주 제한 등이 있으므로 해당 네 수치만으로 법 준수를 주장하지 않는다. 근거: https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 ; P1.

배차 후보 제안: 실제 주문에 필요한 BOM 잔량을 수요 누계에서 정의하고,
$$P_i(t,\tau)=X_i(t)+\text{이미 확정되어 }\tau\text{까지 도착할 수량}-\text{확정 예약량},$$
$$K_p(t,\tau)=\min_{i:A_{ie}>0}\left\lfloor\frac{P_i(t,\tau)}{A_{ie}}\right\rfloor$$
(단일 해당 BOM e, 동일 수량 단위, 비음수 가용량의 경우). 개별 재고 증가량이 아니라 완성 가능 키트 증가 및 모든 작지의 납기·상류 후속 효과를 우선 비교한다. 가상 부족 $z_i$는 예약/예측 수단으로만 사용, 실제 재고 음수나 가상의 운전 가능 시간은 금지한다. 최종 후보는 합법 투어와 비교 가능한 원래 장부의 do/hold 효과로 검증한다. $K$를 다품종에서 단순 합하면 공통 부품 중복 계상되므로 실제 수요 제약 하의 정수 배정으로 변경해야 한다. 근거: S3, S4, S7, P2.

### 5.2 유한기간과 장기 안정의 구별

- 양의 재귀, $E_\pi \sum X_i$ 유한, $X(t)/t\to0$, 유한 T에서 작은 재고는 서로 다른 기준이다. 단일 BOM의 균등 독립 도착처럼 rate stability를 보이더라도 양의 재귀가 아닐 수 있다.
- 정상상태 조건은 초기 상태, 운송 lead time, 8.6일의 transient 및 마감 작지의 완결 성과를 보장하지 않는다. S7의 유한기간 보관비 모델이 더 가까운 기준이나 여전히 TAKT의 장부·운전·수요가 다르다. S8의 상수 regret는 정해진 보상과 일반위치, 용량 여유 가정하의 결과이며 $\epsilon$ 작을수록 지연/손실의 스케일이 커진다. 본 판에 그대로 적용할 상수: not found. https://doi.org/10.1287/13-SSY097 ; https://pubsonline.informs.org/doi/10.1287/mnsc.2021.01215 .
- 종료 상태를 자르거나 재고 상한으로 막으면 물리 큐의 증가가 보이지 않을 수 있다. 그 경우 거절·공급사 적체·운송 중·미완료 수요 등 전체 경계로 확장한다. 동시에 유입되거나 생산이 재고에 따라 정지하는 실제 모형에서는 독립 도착 성장 예측 자체가 틀릴 수 있다. 이는 조건 적용에 대한 반증이며 수학 정리의 반례가 아니다(§3 경로 항등식).

## 6. 독립 합성 실험: 실제 실행 결과 및 재현 코드

모든 숫자는 이 조사에서 직접 실행한 Python NumPy/Numba 모형으로 얻었다. 외부 자료에서 추정한 실제 물동량이 아니다. 사용자에게 별도 숫자 가정 승인을 받지 않았으므로 합성 가정으로 격리한다. 실험 시드 9256–9270(15짝), 빈 초기 상태. 동일 실험 내 정책 간 난수 배열 공통. 외생 실험과 제어 실험은 별도 모형이다. 24,780틱을 기준으로 사용(P1). 4T는 장기 경향 검증 전용 대안, 원래 채점 지평 변경이 아니다.

### 6.1 외생 5종, 수요 무한 및 즉시 매칭

클래스별/틱별 독립 Bernoulli $p_i$ (Poisson이 아닌 단순한 독립 도착 실험; §3 경로별 보존은 그대로 성립). 한 틱 동시 도착 허용, 소비 벡터 1, 배송 제어 없음. $M=\min_i N_i,\ X=N-M\mathbf1$. 수치는 15개 seed 평균이며, 기간별 동일 seed의 길이 4T 배열 prefix를 사용.

| p (부품/틱) | T | 종료 총재고 | 종료 최대-최소 재고 | 완성 키트 |
|---|---:|---:|---:|---:|
| (.02,.02,.02,.02,.02) | 24,780 | 128.53 | 46.60 | 471.33 |
| 동일 | 99,120 | 252.13 | 105.67 | 1,933.73 |
| (.02,.02,.02,.02,.018) | 24,780 | 211.47 | 71.33 | 444.73 |
| 동일 | 99,120 | 833.00 | 252.27 | 1,776.87 |
| (.025,.02,.02,.02,.015) | 24,780 | 624.13 | 244.40 | 370.80 |
| 동일 | 99,120 | 2,527.47 | 1,007.47 | 1,477.47 |

이론적 잔량/T 하한은 각각 0, .008, .025 (부품/틱). 마지막 두 경우 4T 기대 선형 항은 792.96 및 2,478개; 유한표본 잡음이 있으며 이론값은 경로별 기대 최소항이 아니라 장기 기울기이다. 균등 경우 잔량 약 1.96배, mild 3.94배, skew 4.05배. 실험은 이론과 합치하나 15짝으로 극한 정리를 실증했다고 주장하지 않는다. 동시 완전 상관 도착의 결정적 대조에서는 매 틱 5종 동일 도착, 즉시 매칭 시 경로별 X=0(수식 직접 확인; 별도 난수 실행하지 않음). 근거: §3 및 https://arxiv.org/pdf/2607.18935 .

### 6.2 제어 모형: 29개 추상 차량, 3단계 배송 용량

가정: 각 차량은 고정 주기 R틱마다 1부품 운송 기회를 얻고 서로 위상 분산, 도착 lead time 120틱. 차량은 모두 29개이며 R=200,290,360에 대해 최대 배송률 C=29/R=.145,.1,.08056 부품/틱이다. 차량 자원 추상화이지 실차 도로·운전자·도크·적재 모델이 아니다. 실제 법 제약을 풀어서 실판을 개선한 것이 아니며 추상 실험에서 법 준수 주장 없음.

외부 수요는 모든 팔에서 독립 Bernoulli .02 작지/틱, 각 작지 1키트, 납기 공개+120틱, 한 틱 한 작지 즉시 생산·완료(실제 생산시간을 대체한 가정), FIFO(공개·납기 오프셋 고정이므로 EDD 동일). 5개 부품 공급사의 외생 생산은 3종 시나리오: equal(.02씩), surplus(.025씩), scarce(.025,.025,.025,.025,.015). 공급 시나리오 사이의 변화는 명시적 민감도 실험이며 동일 시나리오 안에서 외부 수요와 공급 생산이 같고 폐기 없다. 초기 재고 0. 공급 생산의 총량 및 수요를 정책이 낮추거나 높이지 않는다.

정책 B: 고정 순환 부품 배정, 해당 공급사 재고 없으면 빈 기회. Rk: 공급 가능 후보 중 조립 on-hand+in-transit가 최소인 부품 우선, 동률은 순환. Cap: Rk에 품목별 projected stock 상한 12개만 추가(정책적으로 배송을 보류하되 공급사 생산은 유지). Rk/Cap은 직접 설계한 비교 휴리스틱이지 VQML 자체가 아니다. 세 정책에서 주문 지연 비용을 주문 종료 때만 기록, 미완료 작지의 지각 비용 0을 그대로 둔다.

아래는 각 15짝의 평균. 단위: 완료/미완료 작지 개, idle 틱, late 주문-틱(주문량 1), OTIF %, 재고 부품 개(기간평균), trips 회. 정시율 분모는 납기<T인 작지, 분자는 종료≤납기; 지각 합은 종료된 작지 전체. 표의 평균 OTIF는 seed별 비율 평균이며 분모 합산 비율과 구별한다. 공급·조립 기말 및 이동 중 기말은 별도 표에 있다.

| 공급 | R | 정책 | 완료 | 미완료 | idle | late | OTIF | 상류 평균 | 조립 평균 | trips |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| equal | 200 | B |466.3|19.3|19992.2|302066.9|20.4|5.5|88.8|2480.3|
| equal | 200 | Rk |466.7|18.9|19680.3|287017.5|22.2|1.1|89.8|2484.1|
| equal | 200 | Cap |466.7|18.9|19680.3|287019.7|22.2|59.3|32.1|2382.7|
| equal | 290 | B |461.7|23.9|21863.1|397962.1|11.7|63.1|52.9|2396.7|
| equal | 290 | Rk |466.7|18.9|19903.9|292090.7|21.0|33.3|58.9|2443.2|
| equal | 290 | Cap |465.3|20.3|20913.9|311547.1|16.8|80.8|16.6|2357.3|
| equal | 360 | B |392.5|93.1|24302.4|960494.5|0.4|259.5|12.6|1986.0|
| equal | 360 | Rk |396.7|88.9|24169.1|890901.1|1.2|251.2|2.8|1994.7|
| equal | 360 | Cap |396.5|89.1|24169.3|892753.1|1.2|251.9|2.8|1993.9|
| surplus | 200 | B |485.6|0.0|2652.7|12295.5|91.0|15.2|309.1|3082.7|
| surplus | 200 | Rk |485.6|0.0|2373.2|10515.5|92.0|2.9|320.8|3094.3|
| surplus | 200 | Cap |485.6|0.0|2380.1|10515.5|92.0|285.8|40.9|2481.8|
| surplus | 290 | B |480.9|4.7|14977.7|102392.5|44.6|320.3|31.1|2468.1|
| surplus | 290 | Rk |482.3|3.3|12178.9|65417.1|57.1|313.1|29.3|2475.5|
| surplus | 290 | Cap |481.6|4.0|14109.9|77130.5|49.8|333.8|12.2|2430.7|
| surplus | 360 | B |395.1|90.5|24259.9|915052.7|0.6|556.8|6.3|1991.7|
| surplus | 360 | Rk |396.9|88.7|24122.9|883797.1|1.5|553.0|2.1|1995.5|
| surplus | 360 | Cap |396.9|88.7|24122.9|883797.1|1.5|553.0|2.1|1995.5|
| scarce | 200 | B |368.7|116.9|24038.9|1047904.0|2.1|12.2|476.9|2834.9|
| scarce | 200 | Rk |369.0|116.6|23973.9|1038271.7|2.5|1.8|485.0|2845.0|
| scarce | 200 | Cap |369.0|116.6|23973.9|1038271.7|2.5|453.5|37.9|1893.7|
| scarce | 290 | B |367.8|117.8|24211.9|1066434.4|1.1|254.8|241.5|2344.1|
| scarce | 290 | Rk |369.0|116.6|24095.9|1039332.5|1.8|187.4|301.5|2475.0|
| scarce | 290 | Cap |369.0|116.6|24095.9|1039845.1|1.8|458.2|33.6|1889.4|
| scarce | 360 | B |362.9|122.7|24304.0|1140514.7|0.4|448.3|70.7|1958.1|
| scarce | 360 | Rk |368.9|116.7|24223.7|1066601.9|1.0|426.8|70.1|1995.5|
| scarce | 360 | Cap |366.7|118.9|24225.9|1083012.2|1.0|484.3|18.9|1865.9|

기말 재고(상류/조립/운송 중), 같은 27조건:

| 공급 | R | B | Rk | Cap |
|---|---:|---|---|---|
| equal|200|4.9/136.7/12.2|1.1/138.9/11.5|102.5/36.9/12.1|
| equal|290|88.5/76.7/11.6|42.0/97.5/12.0|127.9/19.0/11.6|
| equal|360|499.2/13.3/10.0|490.5/1.0/10.0|491.3/1.3/10.0|
| surplus|200|14.1/639.3/15.3|2.5/651.5/14.7|615.0/41.0/12.8|
| surplus|290|628.7/51.8/12.0|621.3/51.9/12.0|666.1/10.7/12.0|
| surplus|360|1105.1/6.0/10.0|1101.3/0.9/10.0|1101.3/0.9/10.0|
| scarce|200|12.1/976.7/14.5|2.0/986.8/13.2|953.3/39.6/9.1|
| scarce|290|502.9/493.7/11.4|372.0/618.0/12.0|957.6/35.9/8.5|
| scarce|360|888.9/133.9/9.9|851.5/140.9/10.0|981.1/23.5/9.0|

해석:
- C/5가 .02 미만이면 수요를 전부 충족할 수 없다. R=360에서 .01611 키트/틱 상한, 24,780틱에서 장기 평균 상한 환산 약 399.2키트(경계 위상 및 lead time 때문에 유한기간 정확값은 아님). Rk도 평균 396~397 완료. 이론상 불가능한 배송이 없이는 안정적 수요 서비스 불가.
- scarce의 부품5 공급 .015가 수요 .02에 못 미치므로 용량을 올려도 $M\le N_5$; 장기 미완료 수요 증가율 하한 .005/틱. 잉여가 조립→공급사로 이동한다. 200의 Rk→Cap에서 조립 평균 485→37.9, 상류 평균 1.8→453.5, 완료 369, 미완료 116.6, OTIF 2.5% 불변. 재고 지역화와 안정화는 다른 결과다.
- surplus R=200에서 모든 주문 완료가 평균상 가능하나 외생 공급 .125와 실제 수요 소비 .10의 차이는 총 재고로 남는다. Rk→Cap의 조립 평균 320.8→40.9, 상류 2.9→285.8; 기말 합 669.0과 668.8은 반올림 오차 범위에서 동일하다. 수요량이나 총 소모량을 바꾸지 않은 결과다.
- equal R=290에서 Cap은 조립 평균을 크게 낮추지만 idle·late 증가, OTIF 하락. 즉 재고 상한을 강화한 정책은 서비스와 교환관계가 있다. 조립에 필요한 부족 부품만 쫓으면 다른 지역·미래 작지가 불리해질 수 있다.

선택 대비(사후 탐색, 15짝 Student t 95% 평균 차이 구간, 다중비교 보정 없음, ±는 반폭). 원본 값이 아닌 독립 모형 값:
| 공급·R | 비교 | OTIF %p | idle | late | 조립 평균 | 상류 평균 | trips |
|---|---|---:|---:|---:|---:|---:|---:|
| equal 290|Rk−B|9.2±5.3|−1959.2±1155.4|−105871.4±28146.3|6.0±5.2|−29.8±4.4|46.5±6.8|
| equal 290|Cap−Rk|−4.2±2.4|1010.0±604.6|19456.4±11246.9|−42.3±13.6|47.4±13.8|−85.9±20.4|
| surplus 200|Rk−B|1.0±0.6|−279.5±94.9|−1780.0±1066.7|11.7±1.4|−12.2±1.3|11.6±3.0|
| surplus 200|Cap−Rk|0±0|6.9±12.9|0±0|−279.9±33.5|282.9±33.7|−612.5±55.6|
| scarce 200|Cap−Rk|0±0|0±0|0±0|−447.1±25.8|451.7±26.0|−951.3±44.0|

### 6.3 장부를 바꾸지 않는 비용 판정

실판 고정 장부:
$$
J(\pi)=\sum_p c_p^{idle}\sum_{t=0}^{T-1}{\bf1}[\text{수요 존재, 자재 부족으로 착수 불가}]
+\sum_{w:c_w<T}c_w^{late}q_w(c_w-d_w)^+
+J_{\rm wage}+J_{\rm fuel}+J_{\rm depreciation}+J_{\rm holding}+\cdots .
$$
여기서 $c_w$ 종료 틱과 $c_w^{late}$ 단가를 구별하고, 실제 코드의 포함 항·경계·정지 조건을 그대로 사용한다. 내부 P2의 Leipzig 예는 정지 100 G/공장·틱, 지각 5 G/(제품·틱). 출처: P1, P2. 
$$OTIF=\frac{\#\{w:d_w\in[0,T),\ c_w\le d_w\}}{\#\{w:d_w\in[0,T)\}}.$$
열린 작지 비용 0 문제는 유지(지각 누락 진단만 추가); 종료 후 비용 보정 실험을 한다면 별도 명시된 대안 장부로 분리하고 기존 판정에 섞지 않는다.

합성 equal R=290, Cap−Rk의 정지·종료 지각 차이에 내부 P2 예시 단가를 조건부로 곱하면 $100(1010.0)+5(19456.4)=198282$ G의 축약 장부 악화(평균 반올림 값의 계산). 전체 장부 차이는 보관 단가, 차량 임금·연료·감가·실운송 거리 등의 정보가 없어 **not found**. 합성 1부품/투어를 실제 비용으로 환산하지 않는다. 실제 총비용을 이 추상값으로 대체하거나 우승 정책을 단정하지 않는다. 일반적인 비교식은 동일 고정 단가로
$$\Delta J=c^{idle}\Delta I+c^{late}\Delta L+\Delta J_{\rm transport}+\Delta J_{\rm holding}+\cdots$$
이며, 어느 재고 위치의 보관 단가를 포함하는지는 원본 코드와 계약을 따른다. 이동 중 재고 포함 여부 역시 임의로 변경하지 않는다.

### 6.4 완전 재현 코드(단일 파일 안의 부록, 실행 환경 Python/NumPy/Numba)

아래는 이 조사에서 실행한 핵심 코드와 선택 대비 출력이며 외부 라이브러리의 candy 코드와 별개다. 계산값은 이 부록이 1차 출처다. 별도 파일을 저장소에 만들지 않았다.

~~~python
import numpy as np
from numba import njit
T = 24780
seeds = range(9256, 9271)

for name,p in [('equal',[.02]*5),
               ('mild',[.02,.02,.02,.02,.018]),
               ('skew',[.025,.02,.02,.02,.015])]:
    for n in [T,4*T]:
        vals=[]
        for s in seeds:
            u=np.random.default_rng(s).random((4*T,5))
            a=(u[:n]<p).sum(0)
            m=a.min()
            vals.append([sum(a-m),a.max()-m,m])
        print(name,n,np.round(np.mean(vals,axis=0),2))

@njit
def run(u,d,T,R,policy):
    src=np.zeros(5,np.int64)
    dest=np.zeros(5,np.int64)
    flight=np.zeros(5,np.int64)
    arrivals=np.zeros((T+120,5),np.int64)
    demand=np.zeros(T,np.int64)
    nD=0; nC=0; on=0; denom=0; idle=0; late=0
    hsrc=0; hdest=0; trips=0; slot=0
    for t in range(T):
        for i in range(5):
            src[i]+=u[t,i]
            dest[i]+=arrivals[t,i]
            flight[i]-=arrivals[t,i]
        if d[t]:
            demand[nD]=t+120
            nD+=1
            if t+120<T: denom+=1
        if nC<nD:
            if dest.min()>0:
                dest-=1
                if demand[nC]<T and t<=demand[nC]:
                    on+=1
                late+=max(0,t-demand[nC])
                nC+=1
            else:
                idle+=1
        for j in range(29):
            if t%R!=(j*R)//29: continue
            k=-1
            if policy==0:
                i=slot%5
                if src[i]>0: k=i
            else:
                best=10**9
                for off in range(5):
                    i=(slot+off)%5
                    pos=dest[i]+flight[i]
                    if (src[i]>0 and pos<best
                        and (policy!=2 or pos<12)):
                        best=pos; k=i
            slot+=1
            if k>=0:
                src[k]-=1
                flight[k]+=1
                arrivals[t+120,k]+=1
                trips+=1
        hsrc+=src.sum()
        hdest+=dest.sum()
    return np.array([nC,nD-nC,idle,late,100*on/denom,
                     src.sum(),dest.sum(),flight.sum(),
                     trips,hsrc/T,hdest/T])

for name,p in [('equal',[.02]*5),
               ('surplus',[.025]*5),
               ('scarce',[.025,.025,.025,.025,.015])]:
    for R in [200,290,360]:
        results=[[],[],[]]
        for s in seeds:
            rng=np.random.default_rng(s)
            U=rng.random((T,5))
            D=rng.random(T)<.02
            U=(U<np.array(p)).astype(np.int64)
            for pol in range(3):
                results[pol].append(run(U,D,T,R,pol))
        print(name,R,*[','.join(f'{x:.1f}' for x in np.mean(a,axis=0))
                        for a in results],sep=' | ')

for name,p,R in [('equal',[.02]*5,290),
                 ('surplus',[.025]*5,200),
                 ('scarce',[.025,.025,.025,.025,.015],200)]:
    vals=[]
    for s in seeds:
        rng=np.random.default_rng(s)
        U=(rng.random((T,5))<p).astype(np.int64)
        D=rng.random(T)<.02
        b=run(U,D,T,R,0)
        a=run(U,D,T,R,1)
        c=run(U,D,T,R,2)
        vals.append([a-b,c-a])
    for k in range(2):
        ar=np.array(vals)[:,k,:]
        mu=ar.mean(0)
        half=2.1447867*ar.std(0,ddof=1)/np.sqrt(15)
        print(name,R,k,[(round(mu[j],1),round(half[j],1))
                         for j in [0,4,2,3,10,9,8]])
~~~

주의: 기간 평균 재고는 해당 틱의 배송 출발 후 상류와 조립 재고를 샘플링한다. 운송 중 기간 평균은 별도 출력하지 않았다(not found); 기말 값은 출력한다. 차량 운행 기회가 매 주기 일정하고 실제 선박/트럭 운전·상하차·휴식 시간창은 없다. 이 실험의 정책별 차이가 실제 게임의 수치라는 결론 금지.

## 7. 오픈 증명·코드·최소 인스턴스

| 목적 | 공개 자료/실행 방법 | 상태 |
|---|---|---|
| 2021 안정/불안정 구조 증명 | https://arxiv.org/pdf/1907.12711 | 원문 열람 |
| EGPD 가상 큐 및 실제 완료 | https://arxiv.org/pdf/1608.01646 | 원문 열람, §3.3–3.5 및 §4 |
| 2026 정확 조건, VQML, candy | https://arxiv.org/pdf/2607.18935 | v2 원문 열람, v3 명시 PDF 직접 열람 실패 |
| 2026 별도 online assignment 증명 | https://arxiv.org/pdf/2607.23778 | v1 원문 열람 |
| 소프트웨어 설치 | https://github.com/balouf/stochastic_matching ; https://pypi.org/project/stochastic-matching/ (MIT 라이선스 표기) | 공개 레포/패키지 |
| 저자 동반 노트 | https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html | 검색 본문에서 HyperPaddle, stabilizable, maximin, incidence, longest, virtual_queue 확인 |
| TAKT 실제 하이퍼그래프 원시 입력 및 29대 실행기 | 지정 저장소의 공개 접근 범위 | not found |

저자 노트의 실행 패턴: pip install stochastic_matching, import stochastic_matching as sm, sm.HyperPaddle(rates=[1,1,3*a,a,3*a,1,1]); model.stabilizable, model.maximin, model.incidence. longest 및 virtual_queue로 같은 arrival tape/seed, 여러 $\alpha$를 비교하되 release 버전에서 API 일치 확인 후 실행. 안정 경계 근처에서 최대큐 절단 시 stopping time 및 censored 여부를 기록한다. 이번 세션에서 외부 패키지를 설치·실행하지 않았다.

패키지가 없다면 최소 생성법: 5×1 all-ones; 5노드에 열 (12,134,25)의 유한 반례; 7×7 candy 위 행렬; 5노드 완전 3-uniform의 모든 10개 3-부분집합(비교용, 실제 BOM 아님); 임의 k와 n>k에서 combinations(range(n), k)로 각 열 생성. LP rank/양의 흐름 검사 및 증명서 생성. 7×7의 내부점 $\alpha=.05,.2,.5,.9$, cone 밖 예, 경계 1을 생성해 논문 정리와 비교할 수 있다. 대안 edge 및 mono-edge는 실제로 허용되거나 명시된 반사실 실험일 때만 사용한다.

코드가 없을 때 VQML 재현: 도착 클래스를 $\lambda/\sum\lambda$에서 샘플링; 각 epoch에서 q와 A 열 내적; max≤0이면 idle, 아니면 원문 budget2·tie 조건대로 가상 예약; 도착 반영 후 FIFO 미할당 재고 배정; 완성 예약 제거; 매 epoch 보존과 비음수 assert. ML의 경우 매 도착 직후 실제 가능한 에지 중 도착 품목 포함, 다른 재고/동률 규칙을 원문/공개 구현과 동일하게 설정. 동일 도착 tape에서 $Q_4(t),\sum_iQ_i(t),M_e(t)$를 기록하고 처리률 및 backlog growth를 비교. 원문 알고리즘은 https://arxiv.org/pdf/2607.18935 §5.3.1–5.3.3; 공개 노트 주소는 위 표. 이 절의 재현 계획과 §6의 실제 실행을 구별한다.

## 8. 실제 Leipzig 29대 판의 검증 및 반증 설계

### 8.1 현재 증거

P2에서는 조립 5종 동시, 29대 기준의 두 지배 비용이 정지 53.7%와 지각 32.3%(특정 기준 시드). 보충 가치 순위+공통 예측 켜기에서 총비용 +24.3% [+16.6,+32.3], OTIF −4.2%p, 상류 C/D/F 하차 2,935→50; 정지 배점 0→1에서는 비용 +26.8% [+18.3,+36.5], OTIF −13.7%p. 같은 P2는 29→40대 구간 평균 트럭-틱 가치 2.16 G [0.23,4.10]를 보고하지만 29대 국소 한계로 볼 수 없음을 명시한다. 이 자료는 새로운 밸런싱 정책 결과가 아닌 내부 잠정 측정이다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md .

P3의 동일 15시드 29대 복귀→머무름 비교는 OTIF +3.06%p [2.07,4.11], 총비용 +3.27% [−2.31,+8.82], 빈 복귀 시간 24.56%→거의 0, 가용 0대 틱 90.35%→90.16%, 도크 대기 277,868→480,479틱; 신규 법 위반 없음이나 비용/새 막힘 계약 미충족. 30대 복귀는 OTIF +0.76%p, 비용 +2.09% [−0.14,+4.47]. 이것은 29대 배차 정책에 새로운 용량을 만들 수 있다고 가정하면 안 된다는 내부 증거이지 하이퍼그래프 안정 판별의 직접 시험은 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

### 8.2 실행 전에 봉인할 계측 및 스윕

실제 엔진과 29대 원시 로그가 확보되면, 아래를 그대로 수행한다. 정확한 BOM 수량, 독립 유입 여부, 각 공급사 및 도크 능력, 초기 재고, 원래 판정 계약 수치, 실행 명령, 새 정책의 실제 판 결과는 이번에 not found이므로 추정하지 않는다. P2의 축약 점수나 논문의 toy rate를 게임 입력으로 무단 대체하지 않는다.

| 팔/실험 | 변경 | 유지할 조건/기록 |
|---|---|---|
| A 기준 | 현재 활성 배차·복귀·조립 규칙 그대로, 29대 | seed, 외부 주문, 시작 상태, 고정 장부, 모든 법·도로 감사, 원래 계약 |
| A0 관측 | 계측만, 정책 변화 없음 | 기준판 물리 결과 hash 동일 여부, BOM 소비·상하차·예약·공급 생산·거절 |
| B deficit rank | 현재 합법 후보 투어 안에서 부족/완성키트 점수만 비교 | 법 제약, 가용 트럭, 재고 및 준비, 실제 시간창, 원래 조립 순서 |
| C projected target | B의 1개 정책 파라미터로 과잉 배송 보류 | 상류·운송 중·조립·미완료 작지 총량 및 모든 비용 |
| D 가상 예약 | 실제로 여러 합법 BOM/작지가 공유 부품을 다투는 경우에만 배정 비교 | 단일 BOM이면 별도 강제 대기 도입 금지, 배치 허용 시점·원래 법 제약 |
| E 용량 민감도 | 29대 고정, 기존 허용 범위 내의 배송 기회/운행 시간 제약 또는 도크 능력 변화 | 법 준수, 외부 주문 유지, 물리 제약 변경은 별도 대안으로 명시 |
| F 공급 민감도 | BOM 환산 균형과 병목 입력 1개의 부족·과잉을 시나리오로 명시 | 동일 공급·수요 시나리오 내 팔끼리 짝, 원래 기준판과 섞지 않음 |
| G 지평 진단 | 1T,2T,4T, 가능하면 추가 기간 | 원래 1T 판정은 그대로, 연장에 필요한 외부 주문/공급 생성 규칙 명시 |

구체적인 스윕 격자 제안(실측값이 아닌 실험 설계): $g_i/(Ad)_i$가 1인 균형 시나리오, 한 클래스가 .9 또는 1.1인 불균형, 관측된 원본 시나리오; 실측 가능한 배송 능력의 완화 상한에서 필요량 대비 여유 0, 양수, 음수를 구분. 실제 29대 합법 능력 내에서만 구현하고 만들 수 없는 시나리오는 infeasible로 표시한다. 실제 도착량은 정책의 결과이므로 동일 도착률 재생은 외생 replay 대안으로 따로 시험한다. 공급과 수요 설정 변경은 기준 비교가 아니라 대안이다.

필수 산출: $N_i,M_e,X_i,Y^\top X$, 공급·운송·조립 재고, 부족의 원인이 바뀐 횟수, 모든 재고의 시간 적분, 완성 가능 키트, 미완료 due-in-horizon 수량 및 수명, 법·막힘 감사, 장부 항별/전체, OTIF 분모, seed별 차이. 부족 이동을 보기 위해 작지·공장별 부족 집합을 time series로 기록하고 동일 작지의 막힘 원인이 A에서 B로 바뀐 전이 행렬을 구성한다. 원시 event 로그에서 재고 보존 residual=0을 검사한다. 실제 seed별 차이의 평균과 CI(현재 계약에 맞는 방식), 모든 팔별 충분한 표본을 잡음 측정으로 선정하고 다중 후보 선택 이후 독립 검증 시드를 사용한다. 기존 계약 수치가 없으므로 임의의 개선 기준을 도입하지 않는다.

### 8.3 반증 기준(정리 자체가 아닌 프로젝트 적용 가설)

| 가설 | 실패·보류 판정 |
|---|---|
| H1 외생 독립 불균형이 누적되는가 | 물질수지·고정 경계 확인 후에도 독립 도착·양의 성장 예측이 관측되지 않으면 외생 모형 적용 기각. 배차/상류 차단·공통 충격·상관 도착·추가 소비처가 이유인지 확인. 작은 1T 잔량만으로 장기 불안정 기각 금지. |
| H2 밸런싱이 전체 재고를 개선하는가 | 조립만 줄고 상류/운송/미완료 수요가 증가하거나 총재고·부족 전이가 그대로이면 안정화 주장 기각; 서비스 개선만 별도 판단. |
| H3 이론 정책이 실제로 실행 가능한가 | 추가 트럭/가상 부품/미허용 BOM/불법 운행/미공개 작지·미준비 물품/용량 초과 필요 시 해당 정책 구현 기각. |
| H4 경제적 효과가 있는가 | 기존 장부와 계약에서 비용 증가 또는 OTIF·새 막힘·법 조건 미충족이면 채택 실패. 방향 불명/불충분한 짝은 보류. 대안 장부는 별도. |
| H5 장기·유한기간 근거가 연결되는가 | 1T 개선과 2T/4T 재고 성장·backlog 악화가 함께 나타나면 유한기간 성과만 인정, 안정성 주장 기각. |

이 판정은 프로젝트 조건에 대한 연구 제안이며 S4의 수학 정리를 검증하거나 반증하는 것과 다르다. 29대 실제 적용성 판정은 아직 미완료다. 근거: S4, S7, S10, P1–P3.

## 9. 무엇이 아직 없는가 / 비판적 한계

| 항목 | 상태 |
|---|---|
| 5종 단일 BOM과 독립 외생률의 구조적 불안정성 | 원문 정리 및 직접 특수화, 합성 실험과 합치 |
| 모든 하이퍼그래프 greedy 안정이라는 가설 | S4 candy에 의해 반증 |
| 2026년 프리프린트 v3 세부 정리 및 S5 v2 증명 원문 직접 검증 | not found (접근 오류); 구버전 본문 확인 |
| candy 실제 임계값 .45의 엄밀한 증명 | not found; 수치 관측 |
| 실제 29대 판의 클래스별 유입 분포, BOM 행렬, 장기독립성, 실제 용량 영역 | not found |
| 실제 29대 판 새 정책의 paired 비용·OTIF·법 준수·막힘 결과 | not found / 실행하지 않음 |
| 합성 29대의 실제 전체 고정 장부 환산 | not found; 실제 단가·운송 모델 부재 |
| BMW/Škoda/Toyota/Hyundai 실제 공장의 5종 재고 확률 안정성 공개 입증 | not found; 해당 판들의 실데이터로 일반화하지 않음 |

본 보고서는 프로젝트 노트와 공개 문헌을 병행하며, 실제 게임 엔진에 손대지 않았다. 독립 실험은 장기 예측을 확인하기 위한 단순한 Bernoulli 도착, 추상 차량, 즉시 조립 가정이다. 판정 계약은 원본 그대로 유지해야 한다. 이 조사에서 정한 120틱 lead/due, 200/290/360틱 배송 주기, 12개 상한과 공급률은 설계 예시일 뿐 실제 보정치가 아니다.

## 10. 최종 권고 → 근거 URL

| 우리 사례에 대한 권고 | 지원 근거 |
|---|---|
| 배치 BOM에서 A를 생성하고 rank·cone·양의 흐름·좌영공간을 먼저 검사 | https://arxiv.org/pdf/2607.18935 ; https://arxiv.org/pdf/2607.23778 |
| 5종 단일 BOM에서는 균형 평균과 확률 안정성을 구분, 공급사까지 전체 보존 추적 | https://arxiv.org/pdf/1907.12711 ; https://pubsonline.informs.org/doi/10.1287/13-SSY097 |
| 실제 대안 BOM의 공유 자원 경쟁에서만 가상 예약/온라인 배정 비교, 무단 대기 금지 | https://arxiv.org/pdf/1608.01646 ; https://arxiv.org/pdf/2607.18935 ; https://arxiv.org/pdf/2607.23778 |
| candy의 공개 노트와 최소 단일 BOM으로 회귀 시험 구성 | https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html ; https://github.com/balouf/stochastic_matching |
| 29대 배송 가능 영역·공급 제약을 따로 확인하고 합법 후보에서만 부족 균형 점수 사용 | https://drum.lib.umd.edu/items/571fda52-aefb-4497-9a2d-69d8c7c907b9 ; https://doi.org/10.1287/moor.1060.0196 ; https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 |
| 1T 원장·OTIF·법·막힘 계약 보존, 2T/4T 진단과 비용 악화 반증을 분리 | https://doi.org/10.1287/13-SSY097 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
| 실제 실행 전까지 적용성은 미검증으로 유지 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md ; 본 보고서 §6–9 |
