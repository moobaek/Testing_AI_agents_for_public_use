---
id: E103-webgpt-adjacent
question_id: E103
domain: simulation-evaluation
source: webgpt-adjacent
title: 지배 비용 항이 다른 시나리오로 정책 효과를 일반화하는 조건
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-boards-20261128.md — 판별 지배 항과 변동성이 달라 한 판의 식을 옮기기 어려움
---
# E103 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E103 연구보고서 — 구조가 다른 시뮬레이션에서 스케줄링 정책의 전이 검증: 이웃 분야와 2021~2026년 동향

작성일: 2026-11-29. 대상: 자동차 인바운드 물류, 제조 스케줄링 및 고장 조건에서의 정책 비교. 본문은 기존 E103 일반 조사에 대한 추가 조사이며 별도의 체계적 문헌고찰이나 메타분석은 아니다.

## 0. 요약 및 조사 범위

**핵심 결론: 전이 검증의 대상을 단일 정책에서 '상황에 맞는 정책 선택기 + 공통 실행 가능성 검사 + 기준 정책 복귀'까지 확장하되, 선택기 자체를 새로운 구조에서 다시 검증해야 한다.** 새로운 판에 대해 동일한 알고리즘이 작동한다는 것과 동일한 효과가 재현된다는 것, 실제 배포 위험이 허용된다는 것은 서로 다른 주장이다.

기존 보고서 확인: GitHub master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E103/webgpt.md (blob 0ded2e2f8d0367e1eeadeab5aa0232d792cd3902). 원문을 읽고 기존의 CRN, 공유 기준판, 가중 평균, 메타회귀, 예측구간, LOSO, SMT2020/TU/e/ORTEC 및 FIFO-SPT 합성 예제는 되풀이하지 않는 방향으로 구성했다. 필요한 연결 수식만 다시 명시한다. 아래 조사에서 그 파일에 없던 원천을 우선했다.

| 이웃 분야 | 추가 발견 | 우리 프로젝트에서 새로 결정할 것 |
|---|---|---|
| 다중 도메인 ML | 모델 선택 절차 자체가 일반화 방법의 일부 | 동일 계산 예산의 단순 기준, 외부 판을 선택/튜닝에서 제외 |
| 강화학습 실험과 강건 최적화 | 성능분포, IQM, 위험 가중치 불확실성과 그룹 꼬리 | 판별 효과와 최악의 동시 하한, 가중치 민감도, 실패층을 별도로 저장 |
| 임상 예측 및 경제학 | 기관별 외부 검증과 결과 분포의 이질성 | 효과 예측의 교정, 판별 효과의 예측 실패와 하위 분위수 |
| 물류 조합 최적화 | 규모 외에 알려진 제약의 새 조합, 완전히 새 제약을 구별 | 제약 조합별 holdout과 신규 제약 적응 비용을 별도 검증 |
| 로봇 안전 제어 | 성능 정책과 안전 백업 정책의 분리 | 실행 가능성 shield, fallback 발생률과 비용을 통합 평가 |
| 통계적 예측 | conformal의 보장 대상과 교환가능성 구별 | 충분한 독립 원천이 있는 경우에만 새 판 예측 보장 검토 |

근거: Gulrajani & Lopez-Paz (2021), ICLR, https://arxiv.org/abs/2007.01434 ; Koh et al. (2021), ICML, https://proceedings.mlr.press/v139/koh21a.html ; Agarwal et al. (2021), NeurIPS, https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; Duchi, Glynn & Namkoong (2021), Mathematics of Operations Research, https://doi.org/10.1287/moor.2020.1085 ; Collins et al. (2024), BMJ, https://doi.org/10.1136/bmj-2023-074819 ; Meager (2022), AER, https://doi.org/10.1257/aer.20181811 ; Zhou et al. (2024), ICML, https://proceedings.mlr.press/v235/zhou24c.html ; Yu et al. (2026), ICLR, https://proceedings.iclr.cc/paper_files/paper/2026/hash/4572bc2f514e627914cbe60d0398a2d1-Abstract-Conference.html ; Hsu et al. (2023), Artificial Intelligence, https://doi.org/10.1016/j.artint.2022.103811 ; Angelopoulos & Bates (2021~2022 저자 원문), https://arxiv.org/html/2107.07511 .

가정: 기존 기준 B가 유효하며 후보 A와 동일한 외생 수요, 제약, 실행 기간, 정보 공개 규약을 적용할 수 있다. 물류의 판과 공장의 판은 독립 배포 원천이거나 같은 원천의 파생판으로 명시한다. 내부 프로젝트 브리프(2026-11-28)는 잠정 상황 설명으로만 사용했다. 실제 정책의 A/B 로그, 배포 빈도, 독립 제조 현장 검증 결과는 제공되지 않았다. 본문에서 [확립]은 수학·통계 방법과 명시된 조건, [문헌 실험]은 논문 데이터에서의 관찰, [실무/제안]은 E103 설계 권고, [한계/논쟁]은 보장되지 않는 외삽이다. 외부 출처는 URL 전체를 썼으며 합성 수치는 아래에 있는 코드의 직접 실행 결과이다.

## 1. (a) 정책 전이의 조작적 정의를 바꾸기: 맥락·행동·제약·선택기

### 1.1 규모 일반화와 구조 일반화는 같은 문제가 아니다

[문헌 실험] 2024년 MVMoE 연구는 차량 경로 문제(VRP)의 제약 조합을 학습 대상으로 삼았다. 2026년 ICLR의 CoEKS와 CCL은 이를 더 세분화해 보지 못한 제약 조합과 새로운 기본 제약 또는 결정 중 변하는 제약 맥락을 대상으로 삼았다. 따라서 같은 크기의 다른 시드에서 검증하는 것만으로 구조 전이를 논증할 수 없다. 이 결론은 해당 논문을 우리 상황에 적용한 판단이다. 출처: Zhou, Cao, Wu, Song, Ma, Zhang & Chi (2024), ICML, PMLR 235:61804–61824, https://proceedings.mlr.press/v235/zhou24c.html ; Yu, Chen & Wang (2026), ICLR, https://proceedings.iclr.cc/paper_files/paper/2026/hash/4572bc2f514e627914cbe60d0398a2d1-Abstract-Conference.html ; Gui, Liu, Wang & Cao (2026), ICLR, https://proceedings.iclr.cc/paper_files/paper/2026/hash/1a7a22152cd21f0ca3c0f8139bb32905-Abstract-Conference.html .

[실무/제안] 판의 배포 명세를 X_s=(G_s,c_s,p_s,o_s,b_s)로 둔다. G_s는 공정·운송 연결 그래프, c_s는 기본 제약 목록 및 조합, p_s는 외생 입력 법칙 및 물리·비용 파라미터, o_s는 관측 계약, b_s는 계산 예산(벽시계 초/결정). 다음 시험군은 별도 저장한다.

| 전이 유형 | 개발 → 봉인 시험 예 | 독립 관측 단위와 적용 경계 |
|---|---|---|
| T0 확률 반복 | 같은 판, 새 외생 시드 | 독립 시드 짝; 구조 전이 아님 |
| T1 규모 | 차량 수·설비 수·작지 수 변경 | 구조 원천 내 파생판; 상위 원천 공유 |
| T2 조합 | 개별적으로 본 도크 제한과 시간창이 동시에 나타남 | 제약 조합 전체; 학습 중 동일 조합 금지 |
| T3 구조 | 허브-상류-조립 그래프와 새로운 재진입/병렬 공정 | 독립 구성 또는 원천 계열 |
| T4 새 메커니즘 | 처음 나타나는 배치 동시 충족, 신규 자원/고장 법칙 | 제약/동역학 계열; 어댑터 개발은 적응으로 분류 |
| T5 관측/배포 변경 | 센서 지연, 정보 누락, 다른 규칙의 법적 시간 제한 | 독립 운용 설정; 가용 정보와 제약의 의미 검증 |

근거 개념: WILDS의 자연적인 환경 이동 https://proceedings.mlr.press/v139/koh21a.html ; 조합 일반화 https://arxiv.org/html/2405.01029 ; 신규 제약의 적응 https://proceedings.iclr.cc/paper_files/paper/2026/hash/4572bc2f514e627914cbe60d0398a2d1-Abstract-Conference.html . 표의 분류 및 예시는 E103의 제안이며 문헌에서 정한 범용 표준은 아니다.

### 1.2 결정 단위와 정책 선택기

[제안] 기존 정책 π_B와 후보 π_A에 맥락 선택기 g를 추가한다. I_{s,t}는 판 s의 시각 t까지 실제 공개된 관측/행동 이력과 사전 등록 X_s이며, A_s(I)는 실행 가능 행동 집합이다.

$$
g(X_s)\in\{B,A\},\quad a_t^*=\pi_{g(X_s)}(I_{s,t}),\quad a_t=\operatorname{Shield}_s(I_{s,t},a_t^*,\pi_B).
$$

g는 예를 들어 출발 전 판의 알려진 도크 구조·수요 분포만 보고 후보 또는 기준 정책을 선택한다. 온라인 선택을 허용할 때는 g(X_s,I_{s,t})로 별도 버전 관리한다. Shield는 제안 행동이 허용 집합에 있고 안전 여유 조건을 만족하면 사용하며, 아니면 검증된 가능한 기준 행동 또는 안전 정지/대기 행동을 고른다. 기준 정책 자체가 항상 가능한지는 독립 검증 대상이다. Shield를 사용한 전체 정책 G가 실제 배포 비교 대상이다. 참고: Hsu, Ren, Nguyen, Majumdar & Fisac (2023), Artificial Intelligence 314:103811, https://doi.org/10.1016/j.artint.2022.103811 ; 저자 연구실 https://saferobotics.princeton.edu/research/sim-to-lab-to-real/ .

| 시점 | 볼 수 있는 정보 | 금지 또는 별도 oracle 정보 |
|---|---|---|
| 판 로드 | 구조, 공통 의미의 제약, 사전 추정 도착률/고장 위험, 계획 처리시간 | 시험판 A/B 효과·시드별 실제 사건 전체 |
| 온라인 배차/배정 | 현재 작지·재고·잔여 시간·차량·도크/설비·공개된 미래 계획 | 실제 미래 수요, 미발생 고장, 미래 처리시간 난수 |
| 실행 후 | 비용·정시율·실제 실패 및 정책 제안/거절 이력 | 이 정보를 해당 실행의 정책 선택에 역으로 투입 금지 |

평가 단위: 결정 행은 설명·감사를 위한 단위, 주문/고장/공정은 실행 내부 결과, 시드 짝은 판 내부 독립 표본, 새로운 원천 계열은 외적 타당성 단위이다. 학습 seed가 별도로 있다면 학습된 정책 간 변동과 동일 학습 정책의 실행 seed 변동을 분리한다. 한 정책을 100회 실행한 것이 독립 학습 100회는 아니다. 근거 유추: Agarwal et al. (2021), NeurIPS, https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; 저자 실험 해설 https://psc-g.github.io/posts/research/rl/precipice/ .

### 1.3 새로 저장할 결과량

고정 비용 장부 Y_s(π,ω) [비용 단위/run]에서 ω는 한 외생 세계이며 D_s=Y_s(B,ω)-Y_s(A,ω)로 양수가 개선이다. 공통 결과 함수가 다르면 비교 이전에 어댑터/단위를 맞춘다. 정책 G의 효과도 동일 기준으로 D_s^G=Y_s(B,ω)-Y_s(G,ω)로 측정한다. 기준판 재사용 시 동일 seed 내 (Y_B,Y_A,Y_G)를 한 묶음으로 취급한다. 공유 기준을 독립 행 두 개로 늘리지 않는다(기존 E103 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E103/webgpt.md).

$$
F_s=\frac{\sum_t 1\{a_t\ne a_t^*\}}{\sum_t1\{\text{후보 제안 기회}\}},\qquad
U_s=\frac{\sum_t1\{g \text{가 후보를 선택}\}}{\sum_t1\{\text{선택 기회}\}}.
$$

F_s는 보호 정책의 변경 비율, U_s는 후보 사용률(둘 다 무차원, 백분율로 표시 시 ×100); 분모는 각각 사전 정의한 제안/선택 기회 수이다. 분모 0은 미정의이며 로그에 남긴다. 판 단위 선택기라면 U는 실행당 0 또는 1이다. 계산 실패, fallback, 법규 위반, 미완료 및 안전 위반을 별도 지표로 둔다. 계산 실패를 제외한 비용 평균만 제시하면 배포 정책 G의 효과가 아니다. 원리의 출처: Hsu et al. (2023), https://www.sciencedirect.com/science/article/pii/S0004370222001515 . 위 비율 정의는 프로젝트용 제안이다.

## 2. (b) 이웃 분야의 검증 방법과 전이 가능성

### 2.1 DomainBed/WILDS: 환경 자체를 holdout하고 모델 선택의 공정성을 비교

[문헌 실험] Gulrajani & Lopez-Paz (2021), In Search of Lost Domain Generalization, ICLR, https://arxiv.org/abs/2007.01434 ; 구현 https://github.com/facebookresearch/DomainBed . 여러 일반화 방법을 같은 선택 절차와 조건으로 비교하면서 단순 경험적 위험 최소화(ERM)의 경쟁력을 확인했다. 방법 이름만 비교하고 하이퍼파라미터 선택을 달리하면 일반화 주장이 불공정해질 수 있다는 교훈이다.

[문헌 실험] Koh et al. (2021), WILDS, ICML, PMLR 139:5637–5664, https://proceedings.mlr.press/v139/koh21a.html ; https://wilds.stanford.edu . 병원·촬영 위치·지역·시간에 따른 현실적 분포 이동을 포함한 10개 데이터셋에서 표준 학습의 OOD 성능 저하를 보고했고, 기존 강건화 방법으로도 격차가 남았다. 분류 정확도를 납기·비용 개선률로 옮길 수는 없다.

[실무/제안] 도메인 s를 통째로 빼는 leave-one-scenario-out에서 후보 자체뿐 아니라 g의 설명자 전처리, 손실 가중치, threshold, 정상/교란 분류 규약을 내부 fold에서만 결정한다.

$$
\hat g^{(-s)}=\mathcal T(\{X_j,\boldsymbol D_j:j\ne s,\ j\in\mathcal D\}),\qquad
\hat\Delta_s^{\,LOSO}=\frac1{n_s}\sum_{r=1}^{n_s}D_{sr}^{\hat g^{(-s)}}.
$$

\mathcal D는 개발 판 집합, \mathcal T는 모델 선택까지 포함한 훈련 알고리즘, \boldsymbol D_j는 독립 seed 짝 효과 벡터, n_s는 판 s의 독립 짝 수(개). 결과는 비용 단위/run 또는 합의한 정규화 단위. 같은 원천의 파생판은 함께 제외한다(leave-one-family-out). 동일한 학습·실행 벽시계 예산의 B, A, G를 비교한다. 개발 LOSO 결과를 보고 방법을 고쳤으면 최종 독립 H에서만 확증한다. 자료가 이미 공개된 외부 benchmark라도 프로젝트 평가자가 H의 원자료 효과를 사용하지 않도록 보관 담당자를 분리한다. ML에서의 domain holdout과 예측 모델의 기관 holdout을 유추한 설계이다. 출처: https://arxiv.org/abs/2007.01434 ; Collins et al. (2024), https://doi.org/10.1136/bmj-2023-074819 .

### 2.2 강화학습: 하나의 평균 대신 성능분포, IQM 및 개선 확률

[문헌 실험] Agarwal, Schwarzer, Castro, Courville & Bellemare (2021), Deep Reinforcement Learning at the Edge of the Statistical Precipice, NeurIPS 34, https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html . 저자의 실험 설명(https://psc-g.github.io/posts/research/rl/precipice/)에 따르면 Atari 100k의 26개 게임을 대상으로 알고리즘당 게임별 100개 독립 학습 실행을 평가하고, 각 학습 실행 점수는 100개 평가 에피소드의 평균으로 계산했다. 적은 학습 반복에서 점수 순위가 불안정했다. 저자들은 stratified bootstrap, 성능 프로파일과 interquartile mean(IQM)을 제안한다. 구현: https://github.com/google-research/rliable .

[제안] 우리 사례에서는 게임 간 정규화 대신 결과 장부에 사전 정의된 비교 가능한 단위를 쓴다. 상대 개선율을 쓸 때 기준 분모가 0 또는 정책에 의해 바뀌면 별도 절대 결과를 보존한다. 각 판에 고정한 가중치 w_s, Σw_s=1을 적용한 실행 효과 분포:

$$
\hat F_D(d)=\sum_s w_s\frac1{n_s}\sum_r1\{D_{sr}\le d\},\qquad
\widehat P(D>m)=1-\hat F_D(m).
$$

d,m은 개선량과 같은 단위이고 두 확률은 무차원이다. 여기서 P(D>m)은 배포 가중치가 정당할 때 새로운 실행이 기준보다 m 이상(엄밀히 초과) 개선될 비율을 뜻하며, 판 평균 효과가 양수일 확률이 아니다. 시드 동일 조건에서의 짝 개선 확률을 사용하므로 서로 독립적으로 뽑은 A와 B의 score superiority와는 다른 estimand이다.

$$
IQM(D)=2\int_{0.25}^{0.75} F_D^{-1}(p)\,dp.
$$

F_D^{-1}은 효과의 분위수 함수, p는 누적확률. IQM은 가운데 절반의 평균이며 효과와 같은 단위이다. 평균, 중앙값, IQM, P(D>0), 하위 5% 분위수 및 최악 판 CI는 서로 대체하지 않는다. IQM은 큰 비용 손실이 있는 꼬리를 잘라낼 수 있으므로 안전 판정에는 쓰지 않고 강건한 기술 통계로만 보조한다. 위 효과 분포 정의는 기존 RL 방법의 짝 비교 버전으로 만든 것이다. 출처: https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://psc-g.github.io/posts/research/rl/precipice/ .

부트스트랩: 고정 판 성능은 판별로 seed 짝 전체를 함께 재표집한다. 같은 기준을 재사용하는 A/G 차이의 공동분포를 유지한다. 새 판 모집단에 대한 주장에는 원천 계열 수준 재표집이 별도로 필요하며, 판 수가 매우 적으면 표본 재표집이 새로운 구조 다양성을 만들어내지 못한다. 학습을 반복했으면 학습 단위에 군집화한다. E103에 필요한 평균 효과·IQM·최악 판 동시 추정이 모두 보장된 rliable 기본 함수 설정은 not found; 프로젝트의 paired/hierarchical wrapper 필요.

### 2.3 경제학: 효과의 분포가 바뀌면 평균 효과가 비슷해도 정책을 바꿔야 한다

[문헌 실험] Rachael Meager (2022), Aggregating Distributional Treatment Effects: A Bayesian Hierarchical Analysis of the Microcredit Literature, American Economic Review 112(6):1818–1847, https://doi.org/10.1257/aer.20181811 ; 저자/출판사 https://www.aeaweb.org/articles?id=10.1257/aer.20181811 ; 복제 자료 https://doi.org/10.3886/E155821V1 . 소액금융 실험의 이윤 분포에서 5~75번째 분위수 효과는 0 근처로 정밀하게 추정되지만 상단 꼬리에서는 크고 불확실한 효과를 발견했다. 이것은 경제학 해당 결과의 예시이지 스케줄링 효과의 수치가 아니다.

[제안] 동일 외생 시드 짝의 효과 분포에서 두 개의 다른 질문을 구별한다.

$$
QTE_s(p)=Q_{Y_s(B)}(p)-Q_{Y_s(A)}(p),\quad
QPD_s(p)=Q_{D_s}(p).
$$

QTE는 비용 주변분포의 같은 분위수 차이, QPD는 같은 세계에서의 짝 차이 분위수이며 비용 단위/run. 두 값은 일반적으로 같지 않다. QTE(0.95)는 고비용 꼬리의 주변분포 차이, QPD(0.05)는 실행별 개선의 하위 꼬리이다. 조립 정지·장시간 장애처럼 꼬리 지표가 중요한 경우 고장층별 QPD와 고정 시드 실현의 사건 로그를 함께 검토한다. 희귀 고장의 인위적 과표집을 실제 빈도라고 간주하지 않는다.

[한계] 이질성에 대한 계층적 수축은 극히 작은 표본의 추정값을 안정화할 수 있지만 새 판에서 공통 효과분포를 가정할 수 있어야 한다. 물류와 반도체에서 동일 수축 사전분포를 쓸 근거: not found. 경제학의 무작위 대조실험 효과가 우리 시뮬레이터의 현장 효과라는 주장도 성립하지 않는다. 참고: Meager (2022), 위 URL. 기존 E103의 random-effects 모델을 그대로 반복하지 않고 효과 분포 및 분모의 차이를 추가한다.

### 2.4 의료 통계: 설명자 기반 효과 예측도 외부 교정이 필요

[실무/문헌] Collins et al. (2024), Evaluation of clinical prediction models (part 1): from development to external validation, BMJ 384:e074819, https://doi.org/10.1136/bmj-2023-074819 ; https://www.bmj.com/content/384/bmj-2023-074819 . Riley, Archer, Snell, Ensor, Dhiman, Martin, Bonnett & Collins (2024), part 2, BMJ 384:e074820, https://doi.org/10.1136/bmj-2023-074820 ; https://www.bmj.com/content/384/bmj-2023-074820 . 연구는 기관/지역 군집에 대한 internal-external validation, 목표 환경을 대표하는 독립 자료, 예측 정확성 및 의사결정 유용성의 검토를 권고한다. 진단 확률의 교정과 정책의 실제 개선 예측은 다른 대상이다.

[제안] 단순 선형 효과 수정 모형과 수축 모형을 비교할 때 입력 X에는 배포 전 알려진 도크 수, 연결 깊이, 제약 flags, 명목 이용률, 세팅/처리시간 비, 긴급 주문 비율 등을 사용한다. 새 제약을 본 적 없으면 '범위 밖'으로 표시한다. 실행의 결과인 실제 이용률/실제 WIP를 사전 설명자로 넣지 않는다.

$$
D_{sr}=\beta_0+X_s^\top\beta+u_s+\epsilon_{sr},\quad
E[u_s\mid X_s]=0,\quad Var(u_s)=\tau^2,\quad
Var(\epsilon_{sr}\mid s)=\sigma_s^2.
$$

D, β_0, u, ε는 비용 단위, 각 β_j는 비용/해당 설명자 단위, τ²는 판 사이 잔차 분산, σ_s²는 판내 분산. 평균 효과의 설명자 계수는 독립 판의 변동으로 식별하며 seed 수만 늘려 설명자 차원의 표본을 늘릴 수 없다. 이 모형은 효과 수정의 예측 가설이며 효과 원인의 인과 식별 자체는 아니다.

$$
e_s=\bar D_s-\hat m^{(-s)}(X_s),\quad
MAE_{LOSO}=K^{-1}\sum_s|e_s|,\quad
RMSE_{LOSO}=\sqrt{K^{-1}\sum_s e_s^2}.
$$

K는 개발 판 수; e, MAE, RMSE는 개선량과 같은 단위. 판내 오차 \bar D_s의 불확실성을 고려해 잔차를 해석한다. 관측 효과와 예측 효과의 교정 그림, 잘못된 부호 판의 수/K, 선택기에 의한 실제 개선량과 순위 변화가 필요한 이유이다. 관측 효과의 부호가 CI에서 불명확하면 확정적 sign error로 분류하지 않는다. 학습 판 내 교정은 외부 예측 검증이 아니다. 출처의 유추: Collins et al. (2024), https://doi.org/10.1136/bmj-2023-074819 ; Riley et al. (2024), https://doi.org/10.1136/bmj-2023-074820 .

### 2.5 최적화/통계: 배포 비중이 틀릴 수 있다면 강건 평가를 한다

[확립/조건부] Duchi, Glynn & Namkoong (2021), Statistics of Robust Optimization: A Generalized Empirical Likelihood Approach, Mathematics of Operations Research 46(3):946–969, https://doi.org/10.1287/moor.2020.1085 ; 저자 설명 https://web.stanford.edu/~glynn/papers/2021/DuchiGNamkoong2021.html . f-divergence 불확실성 집합과 확률 최적화의 통계적 추론을 연결하며 특정 정칙성·혼합성 조건에서 점근적 구간을 제시한다. 이 정리를 유한 개의 의도적으로 선택한 공장에 자동 적용할 수는 없다.

[실무/제안] 배포 비중 p_s를 정확히 모르면 시나리오 집합의 모든 분포를 허용하거나, 합리적으로 제한한 비중을 민감도 분석에 사용한다.

$$
\mathcal P_\rho=\{q:q_s\ge0,\sum_s q_s=1,\tfrac12\sum_s|q_s-p_s|\le\rho\},\qquad
R_\rho=\min_{q\in\mathcal P_\rho}\sum_s q_s\Delta_s.
$$

p,q,ρ는 무차원; ρ는 total variation 반경, R은 효과 단위. ρ=0이면 명목 가중평균이고 ρ=1이면 모든 판에 모든 비중을 집중할 수 있어 최악 판 평균과 같다. 이는 유한 simplex에서 직접 성립한다. p와 ρ를 독립 배포 자료로 추정하지 않았다면 신뢰수준과 연결하지 말고 가정별 곡선으로 제시한다. 시험에 없는 구조에는 질량을 줄 수 없는 모델이므로 새로운 공장을 이 집합으로 포괄한다고 주장하지 않는다.

동시에 모든 판에 대해 \Delta_s≥L_s가 성립하는 사건에서는

$$
R_\rho\ge\min_{q\in\mathcal P_\rho}\sum_s q_s L_s.
$$

즉 판의 샘플 오차와 배포 비중 불확실성을 구별하여 보수적으로 합칠 수 있다. 이 식은 q≥0에 따른 직접 유도이며 Duchi et al.의 특수 정리를 그대로 인용한 것이 아니다. 기존 보고서의 동시구간을 이용한다. 희귀층을 매우 많이 시뮬레이션했더라도 실제 배포 q는 별개이고, 위험 중요 층은 최소 안전 계약으로 따로 관리한다. 배포의 실제 시나리오 비중/허용 반경: not found.

### 2.6 통계: conformal 예측은 시드가 아니라 구조 표본을 요구한다

[확립/조건부] Angelopoulos & Bates (2021 공개, 2022 v6), A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification, https://arxiv.org/abs/2107.07511 ; 원문 https://arxiv.org/html/2107.07511 . 독립 calibration 자료를 사용한 conformal의 핵심은 교환가능한 calibration/test 쌍에 대해 marginal coverage를 얻는 것이다. 조건부 모든 하위집단 보장과 같지 않다.

[제안] 개발 데이터에서 동결한 효과 예측기 m을 사용하고 별도의 n_cal개 독립 구조 판으로 E_i=|\bar D_i-\hat m(X_i)|를 산출한다. 모든 판의 \bar D가 같은 사전 정한 seed 표본 설계에서 나온 값이라고 가정한다.

$$
k=\lceil(n_{cal}+1)(1-\alpha)\rceil,\quad
C(X_{new})=[\hat m(X_{new})-E_{(k)},\ \hat m(X_{new})+E_{(k)}].
$$

E_(k)는 오름차순 잔차의 k번째(비용 단위), α는 허용 오차확률; k>n_cal이면 유한 자료 기반 상한 대신 +∞로 처리한다. 교환가능성 아래 새로운 판의 같은 프로토콜에 따른 관측 평균에 대한 주변적 커버리지이다. 실제 잠재 \Delta_new에 대한 커버리지는 별도 판내 추정 오차의 통제 없이는 주장하지 못한다. 95% nominal일 때 n_cal=5이면 k=ceil(6×0.95)=6>5; n_cal=19이면 k=19로 비로소 유한 order statistic이다. 이것은 공식 산술이지 필요한 충분한 판 수의 일반 법칙이 아니다. LOSO 잔차를 독립 calibration처럼 사용하는 것도 일반 split-conformal 정리와 다르다. 신규 구조가 개발·calibration의 지지 범위 밖이면 교환가능성 근거가 없다.

결론: 현재 작은 구조 집합에서는 도입 보류. 독립 보정판을 충분히 확보한 뒤 일반화 예측의 보조 수단으로 검토한다. 출처: https://arxiv.org/html/2107.07511 (특히 §1, §3, §4.5, §6). TAKT 전이 검증에서 이를 검증한 공개 연구: not found.

### 2.7 제어: 법규·안전·물리 제약을 평균 보상과 분리

[문헌 실험] Hsu et al. (2023), Sim-to-Lab-to-Real: Safe reinforcement learning with shielding and generalization guarantees, Artificial Intelligence 314:103811, https://doi.org/10.1016/j.artint.2022.103811 . 연구는 성능과 backup 정책을 분리하고, 도달가능성 분석과 PAC-Bayes 보장을 사용하여 환경 이동에서의 안전을 다뤘다. 실내 이동 로봇의 시뮬레이션과 실제 로봇 실험이 대상이다. 일반적인 안전 보장을 우리 물류·공정에 그대로 옮길 수 없다.

[제안] 모든 정책 비교에 동일한 물리/법규 허용 집합을 먼저 적용한다. 순간적 규칙 검사만으로 장기 안전을 보장하지 못할 경우 앞으로의 실행 가능성(예: 남은 운전 시간과 휴식 가능 위치, 설비 인터록, 자재 동시 충족)을 검토한다. 계산 제한을 넘기면 baseline 복귀/안전 대기를 명시한다. 판별 위반률을 다음처럼 분리한다.

$$
P_{\text{violate},s}=\Pr_\omega(\exists t\le H_s:\ a_t\notin\mathcal A_s(I_{s,t})\ \text{또는 안전 계약 실패}).
$$

분모는 독립 실행 수, 분자는 하나 이상의 위반이 있는 실행 수. 결정별 위반 횟수/결정 기회 수와 혼용하지 않는다. 0건은 위험 0의 증명이 아니다. 실제 위반 횟수, 발생 여부, 법적 계약, 실패 시 기준으로 복귀한 시점까지 기록한다. 우리 상황에 대한 수학적 안전 집합과 PAC-Bayes의 독립 환경 표본 정당화는 not found. 따라서 HJ/PAC-Bayes 로봇 논문의 보장 수치는 가져오지 않고 설계 원리만 적용한다.

## 3. (c) 2021~2026년 수치 증거 및 조건: 서로 다른 분모를 섞지 않는다

| 출처(연도/venue) | 보고 수치와 분모 | 전이되는 교훈 / 그대로 전이되지 않는 수치 |
|---|---|---|
| Koh et al., 2021, ICML | 자연적 분포 이동 10개 데이터셋, 각 데이터셋에서 ID 대비 OOD 저하 | 실제 환경 그룹을 정의해야 함; 분류 정확도 → 납기 비용 변환 불가. https://proceedings.mlr.press/v139/koh21a.html |
| Agarwal et al., 2021, NeurIPS | Atari 100k: 26개 게임, 게임별 알고리즘 독립 학습 100회, 각 점수는 평가 에피소드 100개의 평균; 저자 해설에서 3~100회 재표집 | 학습 seed와 실행 seed 구별. 100회를 제조 실험의 보편 최소값으로 주장 금지. https://psc-g.github.io/posts/research/rl/precipice/ ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html |
| Meager, 2022, AER | 이윤의 5~75번째 분위수에서 0에 가까운 효과, 상위 꼬리 불확실 | 평균이 아닌 분포 이질성을 검토. 금액/이윤 효과를 제조비용으로 이동 불가. https://doi.org/10.1257/aer.20181811 |
| Zhou et al., 2024, ICML | 16개 VRP 변형, 5개 제약, 미학습 변형 10개; Table 2는 변형·규모마다 1,000개 시험 인스턴스 | 조합 holdout 근거; 정적 routing gap은 동적 DES 총비용이 아님. https://arxiv.org/html/2405.01029 |
| Gui et al., 2026, ICLR | 48개 VRP 변형(16 ID, 32 OOD); ID 전부 및 OOD 다수에서 비교 방법보다 우수하다는 저자 보고 | 큰 조합 시험 행렬을 만들되 원천 계열 독립성을 별도 판단; 32개 독립 실제 물류망이라는 뜻 아님. https://proceedings.iclr.cc/paper_files/paper/2026/hash/1a7a22152cd21f0ca3c0f8139bb32905-Abstract-Conference.html |
| Yu et al., 2026, ICLR | 초록의 SOTA 대비 OOD 상대 개선 12%(미학습 제약 조합), 25%(신규 제약) | 조합 전이와 새 기본 제약 적응을 분리할 필요. 수치의 정확한 가중 평균 및 세부 비교 분모를 본 조사에서 확인한 원문 초록은 제공하지 않음: not found; 제품 수치로 채택하지 않음. https://proceedings.iclr.cc/paper_files/paper/2026/hash/4572bc2f514e627914cbe60d0398a2d1-Abstract-Conference.html |

### 3.1 2024년 MVMoE의 정량 비교를 우리 판정 방식으로 읽기

[문헌 실험] Zhou et al. (2024), ICML, Table 2, https://arxiv.org/html/2405.01029 . 제약 조합에 대한 zero-shot 테스트에서 아래 수치는 동일 100-node 조건의 상대 거리 목적값 gap이다. 논문의 OR-Tools(x10) 기준을 0으로 표시한다. 단위 %; 정규화는 각 비교 기준의 목적함수 대비 초과 비용이라는 의미이고 세부 평균 순서는 원문 표를 따른다. OR-Tools를 참 최적해로 간주하지 않는다.

| 미학습 VRP 변형 | POMO-MTL gap % | MVMoE/4E gap % | MVMoE/4E-L gap % |
|---|---:|---:|---:|
| OVRPB | 7.335 | 7.088 | 7.243 |
| VRPBL | 1.793 | 1.346 | 1.473 |
| OVRPBTW | 10.453 | 9.948 | 10.188 |
| OVRPBLTW | 10.498 | 10.009 | not found |

마지막 MVMoE/4E-L 수치는 본 조사에서 펼친 원문 구간에서 확인되지 않아 확정하지 않는다: not found. 나머지는 원문 Table 2의 100-node 열에서 확인했다. 이 표의 목적은 동일 연구 안에서 변형마다 기준 대비 gap이 상당히 다르다는 사실을 보여주는 것이다. 정확한 paired seed 간 차이의 CI 및 최악 변형 동시 CI는 공개 표에서 not found. 원문 https://arxiv.org/html/2405.01029 ; 공식 논문 https://proceedings.mlr.press/v235/zhou24c.html .

문헌의 gap이 감소한 것과 새로운 환경에서 기준보다 실제 비용이 감소하는 것은 구별한다. MVMoE의 제약 기반 전문가 모듈은 모듈화 힌트지만 TAKT의 전체 상태, 관측 제한, 트럭-재고-조립의 피드백, 안전 제약을 해결한 실증은 아니다. 2026년 CoEKS는 신규 제약 전문가를 추가하는 접근을 제안하지만 전문가 추가/적응과 완전 무수정 제로샷을 동일 성적으로 묶으면 안 된다. 출처: https://proceedings.iclr.cc/paper_files/paper/2026/hash/4572bc2f514e627914cbe60d0398a2d1-Abstract-Conference.html .

### 3.2 2025~2026년 제조 영역

[문헌 실험/제한] 2025년 IEEE Access의 Advancing Dynamic Flexible Job Shop Scheduling With a Real-World Dataset and Genetic Adaptive Scheduling System은 ERP 유래 데이터 및 rolling horizon을 활용한다는 초록과 18.7%(total penalty), 24.3%(makespan), 21.5%(workload imbalance) 감소를 보고한다. 이 수치는 저자의 비교 결과이며 상세한 지표 산식/실험별 분모, 독립 공장별 효과, CI와 비교별 세부 baseline을 이번 조사에서 독립 검증하지 못했다: not found. 저널: IEEE Access 13:193020–193031, DOI https://doi.org/10.1109/ACCESS.2025.3630184 ; https://ieeexplore.ieee.org/document/11231322/ . 논문 본문 재접속은 JS 접근 제한이었다. 저자 전체 목록 확인: not found. 관련 공개 데이터는 Masmur Tarigan (2025), Mendeley Data, https://data.mendeley.com/datasets/h66hb89k6z/1 . 제조업용 최신 후보의 데이터 스키마 참고에 한정하고 위 개선율은 채택 기준에서 제외한다.

[문헌 동향] Lin & Yang (2026), An incumbent-aware selective-repair framework for dynamic flexible job shop scheduling, Computers & Industrial Engineering, article 112299, https://doi.org/10.1016/j.cie.2026.112299 ; https://www.sciencedirect.com/science/article/pii/S0360835226005000 . 초록/하이라이트는 기존 스케줄 일부만 CP-SAT로 수리하는 방식, 5배 규모의 OOD 인스턴스에 대한 동결 정책 zero-shot, 전체 재최적화보다 설비 재배정 50% 감소를 보고한다. 배포 단계의 기존 계획 변경 횟수와 안정성을 따로 평가하자는 발상은 참고할 만하다. 본문은 캐시 접근 실패했고 5배·50%의 실험별 세부 분모 및 CI는 not found. 근거 수준은 초록/하이라이트이며 승인 근거로 쓰지 않는다.

## 4. (d) 새 공개 외부 검증 자료: 원천과 접근 조건 중심

다음 자료는 기존 E103에서 조사한 SMT2020, TU/e, ORTEC, CVRPLIB, BonnTour의 대체라기보다, 별도 생성기·산업·관측 원천을 추가하기 위한 후보이다. 공개 자료의 행을 모두 독립 구조라고 부르지 않는다. 데이터 다운로드 및 실행은 이번 조사에서 하지 않았다.

| 데이터(저자/연도) | 구조와 수치 | 접근/라이선스 | 검증 가능 범위 및 한계 |
|---|---|---|---|
| Deliktaş, Özcan, Ustun, Torkul, Mendeley Data 2023; Data in Brief 52:109946 (2024) | 셀 간 이동, 순서 의존 family setup, 재진입, 납기 및 makespan; 43 인스턴스, 그중 논문 설명상 터키 기관차·화차 공장 실제 문제 기반 1개 포함 | https://data.mendeley.com/datasets/rtzby7pv7m/1 ; CC BY 4.0; https://doi.org/10.1016/j.dib.2023.109946 | 정적 스케줄링 목적 및 제약 어댑터, 복합 제약 전이. 자료가 대부분 같은 합성 생성 원천이므로 43 독립 현장 아님. 외생 고장/도착 분포와 운영비 실측 not found. |
| Tarigan, Mendeley Data 2025 | flexible packaging 산업의 기계·공정·routing·width·제품 종류·동적 주문 6개 xlsx | https://data.mendeley.com/datasets/h66hb89k6z/1 ; CC BY 4.0 | 순서/재질 및 자원 적합성·동적 주문 모델링. 독립 공장 여러 곳의 표본과 완전한 실시간 고장 로그, 실측 비용 장부 not found. |
| Li, Li & Gao, Zenodo 2024 | FJSP-F의 fixture를 추가한 20 인스턴스; 규모 범위 3 job/4 machine/2 fixture ~ 20 job/10 machine/12 fixture | https://zenodo.org/records/11526695 ; 공개 레코드의 zip 안내. 라이선스 확인은 재접속 429로 실패: not found. | 치공구 자원·작업 제약/재고 동시 확보. 실제 고장률·공장 간 전이 증명 불가. 연구: Li, Li, Gao & Liu (2024 online), IEEE Transactions on Automation Science and Engineering, https://doi.org/10.1109/TASE.2024.3485810 . |
| Merchán, Arora, Pachon, Konduri, Winkenbach, Parks & Noszek (2022 online; 2024 정식 권호), Transportation Science 58(1):8–11 | 2018 미국 5개 대도시권의 실제 배송 경로 9,184개; 학습 6,112, 평가 3,072; station·날짜·차량 용적·시간창·예상 통과시간 | https://doi.org/10.1287/trsc.2022.1173 ; https://registry.opendata.aws/amazon-last-mile-challenges/ ; CC BY-NC 4.0, AWS 계정 없이 접근 | 지역/거점 및 비대칭 이동의 외부 입력. 차량 경로 단위 실제 자료지만 조립 공장 공급망·도크 대기·다중 차량 상호작용을 직접 제공하지 않음. 평가 집합은 high-quality route만 포함, 분포 대표성 제한. 실제 지리 좌표 익명화 및 교란. |

제조 두 데이터의 라이선스 공식 레코드 확인, Amazon 데이터는 AWS 공식 레지스트리 확인. Amazon 라이선스 원문 https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt . 상업용 게임/기업 제품 학습이나 재배포는 CC BY-NC를 자동 허용으로 해석하지 말고 별도 권한 검토. Zenodo fixture는 라이선스 확인 이전에 통합 금지.

### 4.1 Amazon 자료: 경로 입력 범위(직접 논문 표 2, 3)

Merchán et al. (2022 online/2024 volume), https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 . 분모는 각각 training 6,112 route, evaluation 3,072 route; P10–P90은 최소/최대 범위나 신뢰구간이 아니다.

| 변수 | 학습 P10–P90 (평균) | 평가 P10–P90 (평균) | 단위 |
|---|---:|---:|---|
| 방문 stop | 105–186 (148.0) | 96–183 (141.9) | 개/route |
| 전체 소포 | 197–278 (238.5) | 193–279 (237.5) | 개/route |
| 시간창 있는 소포 | 2–40 (18.6) | 1–41 (17.7) | 개/route |
| 전체 경로 시간 | 7.1–9.1 (8.1) | 6.9–8.9 (8.0) | h/route |
| 이동 시간 | 2.6–4.6 (3.6) | 2.3–4.4 (3.4) | h/route |
| 서비스 시간 | 3.4–5.6 (4.5) | 3.4–5.8 (4.6) | h/route |

출처: 위 원문 Table 2/3. 원문 Table 1의 이동 시간·계획 서비스시간은 초, 용적은 cm³이다. 이동 행렬은 과거 이동시간에 기초한 값이므로 미래 실제 정체 실현을 의미하지 않는다. 소포 scan status와 actual sequence/quality는 해당 운행의 사후 정보이므로 온라인 정책 입력에서 분리한다. 데이터의 route 분포를 자동차 부품 공장 간 운송거리나 조립 납기 분포라고 가정하지 않는다.

### 4.2 새로운 외부 판의 독립성 및 정보 계약

[제안] 다음과 같이 실행 계획을 등록한다.

- 개발: Deliktaş 데이터의 합성 일부를 사용하여 fixture 없는 기본 제약·셀 운송·세팅의 모델 의미를 검증한다. 계열 내 새 제약 조합을 평가한다. 단순 데이터 split으로 외적 타당성을 주장하지 않는다.
- 별도 제조 holdout: Tarigan 포장재 제조를 별도 원천으로 봉인하고, 동일 관측 계약이 구현 가능한지 확인 후 G를 평가한다. fixture 계열은 접근 조건이 확인된 경우에만 외부 스트레스 판으로 활용한다.
- 운송: Amazon AWS 데이터를 지역/거점 단위로 분할한다. 원천상 같은 배송사의 여러 지역이므로 독립 배송사라는 주장은 금지. 한 station·날짜의 여러 route의 군집을 보존한다. 자료상 계획된 경로 입력에 대한 정적 비교와 별도 생성한 외생 도착/교란의 DES 비교를 구별한다. 평가 route의 high quality selection 편향과 지역 차이를 기록한다.
- 마지막 독립 검증: 위 외부 구성의 모델 보정과 정책 선택에 전혀 사용하지 않은 새 원천(예: 독립 산업 공장 또는 공급망)에서 확인한다. 공개 자료에 없는 실측 처리시간/고장법칙을 새 seed로 생성하는 경우 합성 부분과 측정 부분을 명시한다.

자료 출처 및 제약: https://data.mendeley.com/datasets/rtzby7pv7m/1 ; https://data.mendeley.com/datasets/h66hb89k6z/1 ; https://zenodo.org/records/11526695 ; https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 .

Amazon 접근 예(공식 레지스트리 및 원문; 실제 다운로드 미수행):

~~~sh
aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/
aws s3 sync --no-sign-request s3://amazon-last-mile-challenges/almrrc2021/ ./almrrc2021/
~~~

출처 https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 . 실제 공급망 구조·동역학·안전·원가를 모두 독립적으로 측정한 다수 현장의 동일 정책 A/B DES와 현장 실험 원자료는 not found.

## 5. (e) 재현 가능한 새 비교 — 효과 수정에 기반한 선택 정책이 고정 후보보다 안전한가

### 5.1 설계 및 실험 조건

이번 조사에서는 일반 보고서에 있는 다단계 FIFO/SPT 예제를 다시 실행하지 않고, 순서 의존 준비(setup)와 긴급 주문에 따른 효과 반전을 보이는 합성 온라인 제조 스케줄러를 새로 구현·실행했다. 아래 실험은 평가 구조 검증이며 자동차/반도체 실측 결과가 아니다. 장부·기간·설비/고장·운송 물리 모두 단순화했다. 시작 전 알려진 X로 전체 실행 정책을 선택한다. 정책 G의 기준 복귀는 비용 효과에 대한 gate이지 안전 shield의 증명은 아니다.

- B: EDD(공개된 납기 시각이 가장 이른 대기 작업).
- A: 명목 처리시간 + 직전 생산 family와 다른 경우의 setup 시간 합이 가장 짧은 작업(동점 EDD).
- G: 개발 판의 평균 A/B 효과를 setup/명목 평균처리시간 및 긴급 비율로 선형 예측; 예측이 양수면 A, 아니면 B. LOSO에서는 해당 판의 관측 효과를 학습에서 제외하고, 최종 H에서는 개발 6개 판의 평균만 사용.
- 작업 도착, family, 명목 처리시간, 실제 처리시간, 긴급 여부 및 납기는 시드마다 한 번 생성한다. 정책에는 실제 처리시간 난수 및 미래 도착을 공개하지 않는다. 동일 외생 세계에서 B와 A를 실행한다. G는 판 단위로 둘 중 하나를 선택하므로 해당 실행 결과를 재사용할 수 있다.
- 총 7개 구성, 각 40 seed pair, 각 실행 100개 작업을 모두 완료할 때까지 평가한다. 280개 짝, B/A 560개 실제 합성 실행; G는 추가 실행 없이 판 단위로 기존 팔을 선택한 결과. 독립 원천 7개라고 주장하지 않는다. 모두 같은 사람이 설계한 한 합성 생성기이다. H는 시뮬레이션 파라미터를 설계한 조사자가 알고 있으며 독립 담당자의 blind test가 아니다. 모든 수치는 연구자 선택 상수이다.

| 판 | 병렬 기계 수 | family 수 | family 변경 setup h (TU) | 평균 도착 간격 (TU/job) | 긴급 확률 u |
|---|---:|---:|---:|---:|---:|
| S1 | 1 | 2 | 0 | 6.0 | 0.02 |
| S2 | 1 | 3 | 3 | 6.0 | 0.02 |
| S3 | 1 | 3 | 6 | 6.0 | 0.02 |
| S4 | 2 | 2 | 0 | 3.0 | 0.35 |
| S5 | 2 | 3 | 3 | 3.0 | 0.35 |
| S6 | 2 | 4 | 9 | 3.0 | 0.35 |
| H (held-out) | 3 | 4 | 6 | 2.0 | 0.20 |

TU는 합성 시간 단위. 평균 명목 처리시간 5 TU; 각 명목 시간 2, 5, 8 TU를 동일 확률로 생성한다. 실제 처리시간은 명목의 균등 0.8~1.2배. 긴급 작업의 납기는 도착 후 6 TU + U(0,4) TU, 기타 작업은 30 TU + U(0,4) TU. 긴급 지각 가중치 20, 기타 1 (비용 단위/TU), 세팅 가중치 0.25 (비용 단위/TU). 모두 제안 예제 상수, 산업 범위 아님.

$$
Y_{sr}(\pi)=\frac{\sum_{j=1}^{100}w_j(C_j-d_j)_++0.25\sum_k h_k}{100},\quad
D_{sr}=Y_{sr}(B)-Y_{sr}(A).
$$

C_j, d_j는 TU, h_k는 실행된 각 setup의 TU, w_j는 비용/TU, Y,D는 비용 단위/job. 고정 100개 작업이 분모. 실제 프로젝트의 유한 시간 내 미완료 장부·OTIF와 다른 설계임을 명시한다. 평균 비용이 높아지는 과부하형 스트레스 판에서 전이 실패가 숨겨지지 않도록 절대 비용 차이를 사용한다.

$$
\hat m^{(-s)}(X_s)=\hat\beta_0+\hat\beta_1(h_s/5)+\hat\beta_2u_s,\quad
g_s=1\{\hat m^{(-s)}(X_s)>0\}.
$$

각 판 동일 가중 OLS; 입력 h/5, u는 무차원. G의 paired effect는 g_sD_{sr}. 실제 모형은 family 수, 병렬 기계 수, 도착 법칙, 과부하 등 생략 변수가 많다. 이 예제에서 β는 설명자에 따른 예측 상관관계이며 원인 계수가 아니다.

방법의 인접 근거: https://arxiv.org/abs/2007.01434 ; https://doi.org/10.1136/bmj-2023-074819 ; https://proceedings.mlr.press/v235/zhou24c.html ; https://doi.org/10.1016/j.artint.2022.103811 .

### 5.2 직접 실행 결과 (2026-11-29)

| 판 | B 비용 | A 비용 | A 개선 평균 | A 개선 SE | LOSO/H 예측 A 개선 | G 선택 | G 개선 평균 |
|---|---:|---:|---:|---:|---:|---|---:|
| S1 | 2.786 | 4.229 | -1.442 | 0.492 | -276.722 | B | 0 |
| S2 | 56.972 | 19.948 | 37.024 | 4.477 | 70.971 | A | 37.024 |
| S3 | 174.531 | 31.148 | 143.383 | 7.178 | 374.861 | A | 143.383 |
| S4 | 7.346 | 14.029 | -6.683 | 0.813 | -11.830 | B | 0 |
| S5 | 129.780 | 69.198 | 60.582 | 9.195 | 266.737 | A | 60.582 |
| S6 | 897.966 | 164.790 | 733.175 | 29.120 | 205.408 | A | 733.175 |
| H | 163.906 | 38.793 | 125.113 | 6.945 | 336.577 | A | 125.113 |

모든 비용/효과/SE/예측은 비용 단위/job. 반올림 3자리. 출처: 아래 Python 코드 실제 실행. 전이 방향은 이 합성 예제에서 모두 올바르게 선택했지만 효과 크기 예측은 매우 부정확하다(예: H 336.577 대 실제 125.113). 따라서 후보 선택 성공을 효과 예측 정확성으로 오해하면 안 된다. S6에서 큰 평균 이득이 전체 균등 평균을 지배한다. 작은 비용 판에서 A의 손실을 전체 평균으로 덮을 수 없다.

### 5.3 판 사이 이질성 및 worst-scenario uncertainty

[제안/계산] 판별 독립 짝의 분산 v_s=SD(D_s)^2/n_s를 산출하고, 모멘트 기반 이질성 기술량을 사용했다.

$$
\hat\tau_{desc}=\sqrt{\max\{0,\operatorname{Var}_{s}(\bar D_s)-K^{-1}\sum_s v_s\}}.
$$

K=7 판, s 간 표본분산의 분모 K−1; 단위는 비용/job. 판이 독립 교환가능 원천에서 온 것이 아니므로 \tau_desc는 관측 판 사이의 차이를 판내 추정오차로 조정한 기술량이지 새 산업 모집단의 확정적 SD가 아니다. G의 개발 fold는 다른 판의 데이터를 공유하므로 G 효과의 판 사이 공분산도 가능하다. G의 tau는 엄밀한 random-effects 잔차 추정량이 아니라 같은 공식으로 산출한 기술적 비교치로만 제시한다.

A와 G의 총 14개 판별 효과를 하나의 family로 놓고 Bonferroni 양측 구간을 사용했다.

$$
L_s^{(p)},U_s^{(p)}=\bar D_s^{(p)}\mp t_{1-0.05/(2\cdot14),39}\sqrt{v_s^{(p)}}.
$$

p는 A 또는 G, 39는 n_s−1 자유도. 독립 시드 및 t 근사 타당성이 전제된다. 각 G fold에서 g는 해당 판의 평가 seed를 쓰지 않으므로 선택을 고정한 조건부 paired inference로 해석한다. 다른 fold의 선택/학습 상관 때문에 모든 fold를 독립이라 가정하지 않으며 Bonferroni는 개별 구간 타당성을 전제로 결합한다. 외부 원천 모집단 불확실성까지 포함한 구간은 아니다. 공식 출처 https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm (기존 E103에서 사용한 방법을 결과의 연결을 위해 재사용).

| 판 | A 동시 95% 구간 | G 동시 95% 구간 |
|---|---:|---:|
| S1 | [-2.967, 0.082] | [0, 0] |
| S2 | [23.141, 50.908] | [23.141, 50.908] |
| S3 | [121.122, 165.644] | [121.122, 165.644] |
| S4 | [-9.206, -4.161] | [0, 0] |
| S5 | [32.064, 89.101] | [32.064, 89.101] |
| S6 | [642.862, 823.489] | [642.862, 823.489] |
| H | [103.573, 146.653] | [103.573, 146.653] |

G의 [0,0]은 B로 복귀한 해당 판의 정책이 기준과 정의상 동일하기 때문이다. 새로운 판에서 복귀를 올바르게 선택할 확률이 100%라는 뜻은 아니다.

| 지표 | A (항상 후보) | G (LOSO 및 H 선택기) |
|---|---:|---:|
| 개발 6판 균등 효과 | 161.007 | 162.361 |
| H 제외 없이 사후 7판 균등 효과 | 155.879 | 157.040 |
| 7판 조정 SD 기술량 | 260.721 | 259.893 |
| 최악 판 평균의 동시 구간 [min L,min U] | [-9.206,-4.161] | [0,0] |
| 최종 H 평균 효과 및 구간 | 125.113 [103.573,146.653] | 125.113 [103.573,146.653] |

출처: 직접 실행 코드. min의 구간은 모든 판별 구간이 동시에 포함하는 사건에 기초한 구간이다. 판 균등 가중치가 실제 산업 비중은 아니다. 최악 판 계약을 개선했으나 새 판 성능의 예측구간이나 외부 현장 안전성은 계산하지 않았다. G의 개발 효과는 서로 다른 fold의 선택 정책을 평균한 값이며 개발 6판 전부로 학습한 최종 G의 훈련판 성능으로 해석하면 안 된다. H는 마지막에 개발 6판으로 적합한 선택기를 평가했다.

**판정:** A를 범용 우월이라고 하는 가설은 S4의 상한이 0보다 낮으므로 이 합성 시험에서 반증된다. G가 테스트한 일곱 구성에서 비열등하다는 기술적 근거는 생겼지만 독립 원천에서의 일반적인 비열등성을 입증하지 못했다. H의 개선 예측은 과대이며 효과 수정 모형 자체를 정량 예측에 채택하는 것은 보류한다. \hat\tau_desc는 평균에 비해 크다. 실제 배포 가중치 불확실성이 남아 있으면 §2.5의 worst-weight 분석을 추가한다.

### 5.4 전체 재현 코드

Python 3, NumPy, SciPy. 외부 네트워크·자료 불필요. 이 코드의 핵심을 실행하여 위 표를 얻었다. 운영 체제 및 라이브러리 버전 차이로 마지막 소수 자리가 달라질 수 있다. 모든 확률·비용은 합성 설정이며 실제 물류 수치가 아니다.

~~~python
import numpy as np
from scipy.stats import t

# (parallel machines, families, setup TU, mean interarrival TU, urgent prob)
S = [(1,2,0,6.0,0.02), (1,3,3,6.0,0.02),
     (1,3,6,6.0,0.02), (2,2,0,3.0,0.35),
     (2,3,3,3.0,0.35), (2,4,9,3.0,0.35),
     (3,4,6,2.0,0.20)]
R, N = 40, 100

def make(s, r):
    m,f,h,ia,u = S[s]
    g = np.random.default_rng(np.random.SeedSequence([103,s,r]))
    a = np.cumsum(g.exponential(ia,N))
    family = g.integers(f,size=N)
    p = g.choice([2.,5.,8.],N)
    actual = p*g.uniform(.8,1.2,N)
    urgent = g.random(N)<u
    due = a+np.where(urgent,6.,30.)+g.uniform(0,4,N)
    w = np.where(urgent,20.,1.)
    return list(zip(a,family,p,actual,due,w))

def run(s,jobs,rule):
    m,f,h,ia,u = S[s]
    end = [0.]*m
    last = [-1]*m
    q = []
    j = 0
    T = setups = clock = 0.
    while j<N or q:
        machine = min(range(m),key=lambda x:(end[x],x))
        now = max(clock,end[machine])
        if not q and j<N:
            now = max(now,jobs[j][0])
        clock = now
        while j<N and jobs[j][0]<=now:
            q.append(j)
            j += 1
        if not q:
            continue
        def su(i):
            return h*int(last[machine]>=0 and jobs[i][1]!=last[machine])
        def key(i):
            a,f,p,actual,due,w = jobs[i]
            # only known p, due and family, not actual future duration
            if rule=='B':
                return (due,i)
            return (p+su(i),due,i)
        i = min(q,key=key)
        q.remove(i)
        a,f,p,actual,due,w = jobs[i]
        setup = su(i)
        assert now>=a and now>=end[machine]
        end[machine] = now+setup+actual
        last[machine] = f
        T += w*max(0,end[machine]-due)
        setups += setup
    return (T+.25*setups)/N

V = np.array([[(run(s,j,'B'),run(s,j,'A'))
               for r in range(R) for j in [make(s,r)]]
              for s in range(len(S))])
D = V[:,:,0]-V[:,:,1]
y = D.mean(axis=1)
se = D.std(axis=1,ddof=1)/np.sqrt(R)
X = np.array([[1,h/5,u] for m,f,h,ia,u in S])
dev = list(range(6))
H = 6

def pred(train,i):
    return X[i]@np.linalg.lstsq(X[train],y[train],rcond=None)[0]

P = np.array([pred([j for j in dev if j!=i],i)
              for i in dev]+[pred(dev,H)])
G = D*(P[:,None]>0)

for s in range(7):
    print(s+1,*np.round([*V[s].mean(axis=0),y[s],se[s],P[s],
         G[s].mean(),G[s].std(ddof=1)/np.sqrt(R)],3))

for d in [D,G]:
    ym = d.mean(axis=1)
    v = d.var(axis=1,ddof=1)/R
    K = len(ym)
    c = t.ppf(1-.05/(2*2*K),R-1)  # 2 policies x 7 scenarios
    L = ym-c*np.sqrt(v)
    U = ym+c*np.sqrt(v)
    print('all',ym.mean(),np.sqrt(max(0,ym.var(ddof=1)-v.mean())),
          L.min(),U.min(),'dev',ym[:6].mean(),
          'held',ym[6],L[6],U[6])
    print('lo',L,'up',U)
print('coef',np.linalg.lstsq(X[dev],y[dev],rcond=None)[0])
~~~

실행 환경의 제약: 이 모델은 병렬 기계가 동일한 처리 가능성을 갖는 단순 동적 큐이다. family 준비, 긴급 납기, 처리시간 변동은 있으나 전송·동기 조립·다단계·고장·자재 제약을 구현하지 않았다. 예제는 gate의 통계적 검증 절차용이다. 개발/holdout 구성은 연구자가 만든 것이며 사전 등록된 별도 파일로 봉인한 것이 아니다. 실제 제품에 대한 승인 실험으로 간주 금지.

### 5.5 외부 자료 및 제품 실험에서 무엇이 방법을 무효화하는가

| 판정 항목 | 방법 또는 후보가 실패하는 조건 | 조치 |
|---|---|---|
| 단순 기준과의 비교 | 동일 계산 예산의 B 또는 단순 A가 더 우수하고 G는 유의미한 위험 개선도 없음 | G의 복잡성 채택 보류. |
| LOSO 교정 | 유의하게 손실인 판을 지속적으로 후보로 선택, 또는 예측한 개선량이 반복적으로 실제 효과와 어긋남 | 설명자·게이트·학습 절차를 폐기/수정하고 새 외부 판을 봉인. |
| 새 제약/구조 | 행동 어댑터가 없거나 관측 의미가 다름, 기준 자체가 실행 불가 | 그 전이 주장을 평가 불가로 분류; 적응 전이로 별도 시험. |
| 배포 비중 | 스트레스 평균은 양수지만 허용 가능한 q에서 강건 하한이 경제 경계 이하 | 전역 채택 보류; 비중 민감도와 실제 운영 빈도 수집. |
| 최악의 동시 구간 | 중요 판/층의 상한이 손실 허용 경계 미만 | 해당 범용 우월/비열등 가설 반증. 하한만 경계를 못 넘으면 근거 부족이지 반증과 동일하지 않음. |
| 안전 및 시간 | 새 법규 위반/물리 제약 위반, fallback 실패 또는 실시간 계산 예산 초과 | 평균 비용 성과와 관계없이 승인 보류. |
| 독립성·누출 | H의 결과를 보고 후보를 선택, 공유 기준을 독립 반복으로 계산, 미래 실현 정보 사용 | 통계 판정 무효; 재등록·재실행. |
| 측정 타당성 | 원천 자료의 실제 제약과 물리 계량 단위를 구현 못함 | 정책 평가보다 시뮬레이터 V&V 우선. |
| 예측구간 | 충분한 교환가능 외부 판에서 보장 대상의 실제 커버리지가 지속적으로 미달 | 예측 모델 및 calibration 전제 재평가. |

기준은 E103용 사전 판정 계약 제안이다. 근거: https://arxiv.org/abs/2007.01434 ; https://doi.org/10.1136/bmj-2023-074820 ; https://doi.org/10.1287/moor.2020.1085 ; https://doi.org/10.1016/j.artint.2022.103811 ; https://arxiv.org/html/2107.07511 .

## 6. 지식베이스에 추가할 판정 계약과 필드

[실무/제안] 기존 실험 원장에 다음을 추가한다. 한 claim이 어느 배포 단위·전이 유형·조건부 범위에 대한 것인지 기계가 판별할 수 있도록 하며, 승인 단계를 섞지 않는다.

| 새 필드 | 의미 |
|---|---|
| transfer_type, source_family, heldout_family_id | T0–T5, 동일 생성기/공장 계열, 봉인 단위 |
| constraint_signature, known_at_decision, action_adapter_version | 제약 조합·정보 계약·공통 행동 의미 |
| policy_selector_version, training_source_ids, adaptation_budget | 게이트 포함 학습 방법, 출처 목록, 적응 비용 |
| baseline_run_id, seed_pair_id, training_seed_id | 공유 기준, 독립 실행 및 독립 학습 구별 |
| deployment_weight_version, rare_fault_stratum, stress_weight | 실제 비중 추정 출처 및 별도 스트레스 비중 |
| cost_unit, denominator, horizon_rule, metric_version | 비용 단위/작지·실행 분모/종료 장부 |
| effect_mean, effect_ci, effect_prediction, effect_prediction_target | 직접 효과·구간·예측값 및 실제 평균 vs 관측 평균 |
| scenario_heterogeneity, worst_lcb, robust_weight_lcb, risk_profile | 판간 이질성/최악 하한/가중 불확실성/꼬리 |
| fallback_count, fallback_denominator, violation_run_count, runtime | 실행 가능성·복귀·위반 실행 수·벽시계 비용 |
| verdict_scope, source_url, evidence_level | 시험 판만/새 원천/현장; 직접 근거/유추/제안 |

추가 근거의 연결: https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://doi.org/10.1136/bmj-2023-074819 ; https://doi.org/10.1287/moor.2020.1085 ; https://proceedings.iclr.cc/paper_files/paper/2026/hash/4572bc2f514e627914cbe60d0398a2d1-Abstract-Conference.html ; https://doi.org/10.1016/j.artint.2022.103811 .

추천 실행 순서: (1) 동일 baseline과 고정 후보를 독립 외부 원천에서 평가, (2) 제약 조합을 분리하고 조건 설명자별 효과를 확인, (3) 단순 gate를 LOSO 검증, (4) fallback과 시간·법규 계약 포함한 배포 정책 동결, (5) 별도 봉인 원천 및 실제 현장 확인. 소수 판에서 신경망 전문가 모델을 먼저 채택하는 것이 아니라 단순 기준을 이겨야 한다. 복잡한 모델의 필요성을 실험으로 판단한다.

## 7. 근거 수준, 조사 한계, not found 장부

| 판정 | 무엇이 확립/관찰/미확립인가 |
|---|---|
| 확립(조건부) | 교환가능 calibration/test의 marginal conformal coverage, 고정 유한 판 simplex의 가중치 민감도 항등식, 유효한 개별 구간 기반 Bonferroni. 출처 https://arxiv.org/html/2107.07511 ; https://doi.org/10.1287/moor.2020.1085 ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm . |
| 문헌 실험 | WILDS의 현실 분포 이동, Atari의 작은 반복수 불확실성, VRP 조합 일반화, 소액금융의 분포 효과. 각 결과는 해당 연구의 문제·지표 범위에 한정. 출처 https://proceedings.mlr.press/v139/koh21a.html ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://arxiv.org/html/2405.01029 ; https://doi.org/10.1257/aer.20181811 . |
| 일반적 실무의 응용 | 기관/원천 단위 외부 검증과 실제 의사결정 유용성 평가, 제약별 안전 보호 및 기준 복귀. 출처 https://doi.org/10.1136/bmj-2023-074819 ; https://doi.org/10.1136/bmj-2023-074820 ; https://doi.org/10.1016/j.artint.2022.103811 . |
| 제안 | E103의 T0–T5, 설명자 gate, paired 성능 프로파일, 강건 weight 하한, KB 필드, synthetic test. 실제로 구현된 제품 평가 또는 산업 표준이 아님. |
| 논쟁/한계 | 새 메커니즘·새 업종에 대한 무수정 일반화, 적은 수의 구조에서 효과 회귀 및 수축, calibration/test 교환가능성, 시뮬레이션-현장 보정. 직접 산업 수치: not found. |

검색: 2021~2026 domain generalization, statistical precipice, hierarchical treatment effect, conformal, robust optimization, constraint-combination VRP, sim-to-real shielding, 제조 setup/fixture/cell scheduling 공개 데이터, Amazon freight-adjacent routes 등을 일반 웹에서 검색했다. ICML 공식 논문 페이지, 저자 HTML 원문(특히 MVMoE 수치표), NeurIPS 공식 초록, AEA 공식 초록, 의료 출판사 검색 색인, 저자 연구실, 데이터 저장소 라이선스 및 Transportation Science 전체 HTML 표를 교차 확인했다. BMJ/PMC, IEEE, OpenReview 및 일부 ScienceDirect·Zenodo 원문 재접속은 접근 차단 또는 캐시 실패였다. 이들 문헌의 세부 결과/범위는 확인 가능한 출판사 초록·색인 범위에 한정하였다. 2026년 연구 동향은 위 확인된 논문에 대한 선택적 조사이지 모든 2026년 연구의 완전한 목록이 아니다.

미확인 사항: 실제 신규 자동차 공급망·반도체 현장 간 동일 정책의 독립 검증 및 공동 seed 결과, 효과 수정 계수의 산업 범위, 실제 배포 모집단 빈도, 정책별 안전 실패의 허용 한계 및 원장 원자료: not found. 현실 고장 원인별 빈도와 측정값: not found. 공개 제조 자료의 모든 시뮬레이션 입력·출력 및 독립적으로 측정된 생산비/운송비: not found. 2026 ICLR 논문의 상세 12%/25% 분모, 2025 IEEE 제조 연구의 비교별 원자료, 최근 2026 제조 연구의 CI: not found. 외부 데이터 실다운로드·실행은 하지 않았고 합성 비교만 실행했다. 독립 판 수·seed 수의 보편 표준: not found. 정확한 표본 규모와 효과 허용 문턱은 배포 목적 및 위험 계약이 결정해야 한다.

## 8. 이 시각이 우리 사례에 바꾸는 것 → 근거 URL (최종)

| ID | 변경 권고 | 근거 URL(전체) |
|---|---|---|
| A01 | 단일 '다른 판' 대신 규모·제약 조합·새 제약·동역학·관측 전이 분리 | https://proceedings.mlr.press/v139/koh21a.html ; https://proceedings.mlr.press/v235/zhou24c.html ; https://proceedings.iclr.cc/paper_files/paper/2026/hash/4572bc2f514e627914cbe60d0398a2d1-Abstract-Conference.html ; https://proceedings.iclr.cc/paper_files/paper/2026/hash/1a7a22152cd21f0ca3c0f8139bb32905-Abstract-Conference.html |
| A02 | 단순 기준과 동등한 선택/계산 예산, 원천 계열 단위 LOSO 및 별도 최종 봉인판 | https://arxiv.org/abs/2007.01434 ; https://github.com/facebookresearch/DomainBed ; https://doi.org/10.1136/bmj-2023-074819 |
| A03 | seed 짝 성능분포·IQM·개선확률 및 학습 seed 구분 | https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://psc-g.github.io/posts/research/rl/precipice/ |
| A04 | 평균 외에 주변분포 분위수 차이와 짝 차이 꼬리를 구분 | https://doi.org/10.1257/aer.20181811 |
| A05 | 설명자 효과 예측의 외부 교정과 실제 정책 유용성을 별도 측정 | https://doi.org/10.1136/bmj-2023-074819 ; https://doi.org/10.1136/bmj-2023-074820 |
| A06 | 배포 빈도 미확정이면 허용 비중 범위의 강건 하한을 보고 | https://doi.org/10.1287/moor.2020.1085 ; https://web.stanford.edu/~glynn/papers/2021/DuchiGNamkoong2021.html |
| A07 | 독립 교환가능 판을 충분히 확보한 경우에만 새 판 conformal 예측 검토 | https://arxiv.org/html/2107.07511 |
| A08 | 성능과 실행 가능성 보호·fallback을 분리해 개발하고 전체 배포 정책으로 재시험 | https://doi.org/10.1016/j.artint.2022.103811 ; https://saferobotics.princeton.edu/research/sim-to-lab-to-real/ |
| A09 | 신규 제조 원천으로 셀 제조·포장재·fixture 자료 추가, 공개 및 라이선스 제한 준수 | https://data.mendeley.com/datasets/rtzby7pv7m/1 ; https://doi.org/10.1016/j.dib.2023.109946 ; https://data.mendeley.com/datasets/h66hb89k6z/1 ; https://zenodo.org/records/11526695 |
| A10 | 실제 배송 기록의 지역/거점 홀드아웃, 사후 정보 제거 및 비상업 라이선스 검토 | https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 ; https://registry.opendata.aws/amazon-last-mile-challenges/ |
| A11 | 고정 후보·맥락 선택기·기준의 공통 짝 비교 및 최악 동시 구간, 새 원천에서 반증 | https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://doi.org/10.1136/bmj-2023-074819 ; https://arxiv.org/abs/2007.01434 |
