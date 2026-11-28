---
id: E103-webgpt-critic
question_id: E103
domain: simulation-evaluation
source: webgpt-critic
title: 지배 비용 항이 다른 시나리오로 정책 효과를 일반화하는 조건
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-boards-20261128.md — 판별 지배 항과 변동성이 달라 한 판의 식을 옮기기 어려움
---
# E103 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E103 비판적 연구보고서 — 구조가 다른 시뮬레이션 사이의 스케줄링 정책 전이: 무엇이 일반화 주장을 무너뜨리는가

작성일: 2026-11-29. 관점: 반대 증거, 무효·열등 결과, 평가 설계의 실패, 숨은 가정, 재현 가능한 반례.

## 0. 판정 요약: 더 많은 시드가 아니라 더 강한 반증이 필요하다

**권고: 특정 판에서 우수한 정책을 범용 정책으로 승격하는 기본값을 폐기한다. 새 구조에서 효과의 부호가 뒤집힐 가능성을 명시하고, 적용 가능 영역과 기각 기준을 별도로 등록한다.**

1. [직접 반대 증거] 제조 job-shop에서 준비시간과 부하, 경로, 목적함수가 바뀌면 우수한 dispatching rule도 달라진다. Sharma & Jain (2014), Frontiers of Mechanical Engineering 9, 380–389, https://doi.org/10.1007/s11465-014-0315-9 ; Sharma & Jain (2015), CIRP Journal of Manufacturing Science and Technology 10, 110–119, https://doi.org/10.1016/j.cirpj.2015.03.003 .
2. [직접 반대 증거] 신경망 운송 경로 정책을 최신 OR 휴리스틱과 동일한 시간 예산에서 비교하면, 속도와 품질의 우위가 사라지는 경우가 있다. Thyssens et al. (2023), Routing Arena, arXiv 사전공개, https://arxiv.org/html/2310.04140 .
3. [직접 반대 증거] 더 큰 문제로 훈련한다고 해서 더 좋은 규모 전이가 보장되지 않는다. Iklassov et al. (2022), arXiv 사전공개, https://arxiv.org/abs/2206.04423 . 오프라인 학습에서도 알고리즘과 처리시간 분포에 따라 일반화가 약해진다. van Remmerden, Bukhsh & Zhang (2025), Machine Learning 114, 191, https://doi.org/10.1007/s10994-025-06826-w .
4. [확립된 한계] LOSO의 훈련 집합은 중첩되고, 소수의 독립 판에 대한 일반적인 CV 분산 추정은 어렵다. Bengio & Grandvalet (2004), JMLR 5, 1089–1105, https://jmlr.org/papers/v5/grandvalet04a.html . 소수·불균형 연구에서는 random-effects 예측구간의 명목 커버리지 자체가 실패할 수 있다. Partlett & Riley (2017), Statistics in Medicine 36, 301–317, https://doi.org/10.1002/sim.7140 .
5. [직접 실행한 합성 반례] 본 보고서의 독립적인 작은 DES에서 준비시간이 없는 세 개발판의 SPT 대 FIFO 평균 개선은 +11.881 TU/job이었으나 준비시간이 있는 스트레스판과 구조 홀드아웃은 각각 −34.636, −30.650 TU/job으로 역전됐다. 이 수치는 실제 공장 결과가 아니라 §5의 공개 코드로 이 채팅에서 계산한 예시다.

핵심은 전이 검증을 포기하는 것이 아니다. **전이가 성립하지 않는 조건을 발견하는 것이 전이 검증의 목적 중 하나**라는 판정 계약으로 바꾸자는 것이다.

### 0.1 기존 보고서와의 분업 및 조사 방법

GitHub 플러그인으로 master의 기존 E103 원문을 읽었다. 원문 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E103/webgpt.md ; 확인한 파일 blob SHA: 0ded2e2f8d0367e1eeadeab5aa0232d792cd3902. 원문의 긍정 사례(Zhang et al., Zhou et al.), SMT2020/TU/e/ORTEC/CVRPLIB/BonnTour 데이터 소개, 일반 CRN·표준화·LOSO·random-effects 공식과 합성 성공 사례를 다시 조사하는 대신, 원문에 없는 조건별 열등 결과와 평가의 실패를 중심으로 검색했다. 기존 보고서의 합성 결과를 실제 재현 실패로 오해하지 않는다.

일반 채팅 웹 검색만 사용했다. 검색 축: dynamic job shop dispatching rule sequence-dependent setup; neural routing benchmark strong OR baseline; job shop curriculum generalization; offline learned dispatching OOD; cross-validation correlated folds and adaptive holdout; random-effects prediction interval coverage; unmeasured effect modifiers; independently authored manufacturing and freight data. 논문 원문 HTML, 저자 공개 원문, 출판사 초록·표, 데이터 관리기관의 라이선스 페이지를 확인했다. 일부 출판사/PMC 재접속이 403, CAPTCHA 또는 cache miss를 반환하여 공개 색인에서 확인되는 범위만 인용했다. 접근 실패는 결과가 없다는 의미가 아니다. 체계적 고찰이나 출판된 독립 재현 연구를 새로 수행한 것은 아니다.

가정: A는 배포 후보, B는 현재 실제 적용 중인 기준 정책, s는 구조와 환경 법칙을 고정한 판, r은 외생 시드 짝이다. 비용·지각은 작을수록 좋고 개선은 B−A로 양의 값이 좋다. 동일 기능을 비교할 수 없는 두 산업의 정책은 공통 알고리즘 원리만 비교하고 수치 KPI를 그대로 합치지 않는다. 내부 TAKT 원자료, 산업 배포 빈도, 독립 현장 계측은 이번에 제공되지 않았다. 실제 정책 효과·현장 재현은 not found. 이하 [확립]은 수학 또는 문헌상 조건부 방법, [직접 실험]은 해당 논문/합성 코드의 조건 내 관찰, [일반 실무/제안]은 우리 실험 계약, [논쟁/미확립]은 가정과 범위에 종속되는 주장이다.

## 1. (a) 전이의 대상 자체가 틀릴 때 — 관측 단위, 정보, 목적

### 1.1 행동이 실행 가능하다는 것과 정책이 전이한다는 것은 다르다

[제안] 정책은 결정 직전 정보 I를 받아 실행 가능한 행동을 반환하는 함수로 동결한다. 상태·행동 이름이 같아도 의미나 전이 법칙이 다르면 별도 판이다.

$$
a_t=\pi_\theta(I_{s,t}),\quad a_t\in\mathcal A_s(I_{s,t}),\quad
D_{sr}=Y_{sr}(B)-Y_{sr}(A).
$$

I: 시각 t까지 관측한 정보(센서·재고·작지·현재 설비/차량 상태·알려진 제약); A_s: 가용 행동의 집합; θ: 동결 파라미터; Y: 한 실행의 동일 장부 비용[비용/run] 또는 평균 지각[시간/job]; D: 같은 단위의 차이. t와 종료 H는 물리시간 또는 tick으로 기록한다. 미래 실제 도착·고장·운송 난수, 사후 고장 원인 라벨과 사후 계산된 최적 행동은 금지한다. 정적 문제에서 모든 작업/처리시간이 알려지는 조건과 실제 온라인 관측 조건을 구별해야 한다. 근거: Iklassov et al. (2022), JSP 문제 정의 https://arxiv.org/abs/2206.04423 ; van Remmerden et al. (2025), offline RL의 상태-행동 분포 문제 https://link.springer.com/article/10.1007/s10994-025-06826-w .

| 전이 시험이 잘못 답하는 질문 | 관측 단위와 잘못된 분모 | 반증용 변경 |
|---|---|---|
| 작은 판에서 큰 판으로 그래프 입력이 가능함 | 인스턴스 크기만 변화 | 조립 동시충족, 순서의존 준비, 재진입, 도크·운전 제약을 바꾼 판을 분리 |
| 매 결정마다 정답 후보와 비교 | 결정/작지 행 수를 독립 표본 수로 계산 | 외생 세계 하나에 대한 전 실행 A/B 짝을 1개 단위로 |
| 고장 제거 후 결과를 비교 | 실제 제거 가능한 사건만 분모로 사용 | 사전 주입한 사건과 전체 실행을 분모로 보존, 불가 행동 포함 |
| 전이 후 정책을 다시 튜닝 | 홀드아웃 성능을 반복 열람 | zero-shot, 사전 명세 적응, oracle 선택을 별도 결과로 저장 |
| 정적 최적화 알고리즘보다 빠름 | GPU 배치 처리량과 CPU 단일 결정시간을 비교 | 동일한 벽시계 결정 예산과 동일 정보, timeout 및 fallback 포함 |

위 표는 E103 검증 계약 제안. 근거: Roberts et al. (2017), Ecography 40, 913–929, https://doi.org/10.1111/ecog.02881 ; Gulrajani & Lopez-Paz (2021), ICLR, https://arxiv.org/abs/2007.01434 ; Thyssens et al. (2023), https://arxiv.org/html/2310.04140 .

### 1.2 한 목적함수의 성공은 다른 목적함수에서 실패할 수 있다

[직접 실험] Sharma & Jain (2014)은 순서의존 준비시간이 있는 동적 job-shop에서 9개 규칙과 여러 성과척도를 비교했다. 납기 tightness factor 3, 명목 가동률 90%, 준비시간이 처리시간보다 짧은 조건에서 SIMSET(준비시간 중심)이 평균 flow time 및 지각 작업 수에, JMEDD(유사 준비+수정 EDD)가 makespan, 평균/최대 지각 등 다른 척도에 가장 우수했다. 동일 환경에서도 척도에 따라 최선이 달랐다. https://journal.hep.com.cn/fme/EN/10.1007/s11465-014-0315-9 . 이 논문 수치에서 실제 TAKT의 최적 가동률, 납기 여유 또는 전환비용을 도출할 수 없다.

[제안] 기존 비용 원장만 최적화하는 후보와 정시율·완료량·대기·법규를 동시에 보호하는 후보의 성능을 구분한다. 종료 H에서 미완료 주문의 지각 비용을 누락하면 비용 개선의 의미가 달라진다. 예를 들어 q=10개, 단가 c=2 비용/(개·tick), 납기 d=90 tick, H=100 tick인 가상 주문을 A는 95 tick에 완료, B는 H까지 미완료라고 하자. 종료 시점까지 발생한 지각 비용 q c [min(C,H)−d]_+는 A=100, B=200 비용 단위이다. 종료된 주문에만 부과하는 장부는 A=100, B=0이 되어 반대 순위를 준다. 이는 문헌 실측이 아니라 정의에 따른 산술 반례다. 프로젝트 장부의 잠재 결함은 내부 첨부 00-PROJECT-BRIEF.md 및 기존 보고서 §1.3에 기재되어 있으며 외부 공개 측정은 not found. 기존 보고서 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E103/webgpt.md .

또한 지각 평균의 분모를 완료된 주문으로 제한하지 말고 공통 외생 주문 코호트 N을 고정한다. 미완료를 처리하는 방법(발생비용, 공통 drain 또는 별도 잔여 손실)을 먼저 정하고 별도 KPI를 보고한다. 정확한 업종 공통 종료 비용 계수: not found.

## 2. (b) 표준 방법이 실패하는 조건과 진단

### 2.1 설명자 회귀의 숨은 구조: 식별 가능성이 없으면 기울기는 증거가 아니다

[확립/응용] 관측된 판 효과를 회귀하는 일반 형태:

$$
\hat\Delta_s=\beta_0+x_s^\top\beta+u_s+e_s,\qquad
E[e_s\mid s]=0,\quad Var(e_s\mid s)=v_s.
$$

x_s: 사전 구조 설명자 벡터(조립 fan-in [부품종류 수], 재진입률 [무차원], 준비/처리 시간비 [무차원], 명목 부하 [무차원], 도크 용량 [개], 고장률 [1/시간] 등), β: 각 설명자 단위당 효과 변화, u_s: 모형이 설명하지 못한 판 차이[효과 단위], e_s: 시드 표본 오차, v_s: 판내 평균 추정분산[효과 단위²]. 가중 회귀라면 W=diag(1/v_s) 또는 random-effects W=diag(1/(v_s+τ²))를 쓸 수 있으나 정밀도 가중은 배포 빈도 가중이 아니다.

K개의 구조 판, 절편 포함 p개 회귀계수에서 디자인 행렬 X의 rank가 p 미만이면 β가 유일하게 식별되지 않는다. rank=p라도 K−p=0이면 일반적인 잔차 분산 추정의 자유도가 없다. 특히 K=5에서 절편과 서로 다른 설명자 5개를 넣으면 p=6>K라서 유일한 비정규화 추정이 불가능하다. 시드를 천 개 추가해도 X의 구조 행은 5개다. 이는 선형대수의 직접 귀결이지 특정 업종 표본수 기준이 아니다. 판 단위 군집을 고려하는 이유: Cameron & Miller (2015), Journal of Human Resources 50, 317–372, https://doi.org/10.3368/jhr.50.2.317 ; 공개 원문 https://escholarship.org/uc/item/1jq5d0pq .

[논쟁/한계] regularization은 수치적 해를 제공해도 새 구조에 대한 식별 근거를 생성하지 않는다. 설명자가 판 ID·지역명과 완전하게 겹치면 효과 수정 원인을 구분하기 어렵다. 실제 이용률/WIP처럼 정책이 바꾼 결과를 사전 조절변수로 쓰는 것도 정책 총효과와 다른 양을 추정할 수 있다. 따라서 정책 이전의 외생 부하와 준비시간 법칙을 쓰고, 정책 후 WIP 등은 메커니즘 진단으로 따로 저장한다. 근거(효과 수정 및 불확실한 조건부 교환가능성에 대한 민감도): Dahabreh, Robins, Haneuse, Saeed, Robertson, Stuart & Hernán (2023), Statistics in Medicine 42, 2029–2043, https://doi.org/10.1002/sim.9550 .

[제안] 효과 수정 후보의 검증은 동일 원천 판을 복제하면서 한 기제를 통제한 요인 실험과 독립 원천 판에 대한 외부 시험을 구분한다. 준비시간 S/명목 처리 P 비율을 바꾼 경우의 상호작용:

$$
\gamma=[\Delta(x_1)-\Delta(x_0)]/(x_1-x_0),\quad x=S/P.
$$

γ 단위는 결과 단위/무차원 비율. 같은 시드로 x_0, x_1을 짝지으면 이 차이에도 공분산을 사용한다. 이 기울기는 두 시험값 사이의 유한 차분이지 모든 구조에 적용되는 미분계수는 아니다. 준비시간과 부하가 실제로 규칙 성능에 영향을 주는 근거: Sharma & Jain (2015), https://doi.org/10.1016/j.cirpj.2015.03.003 .

### 2.2 같은 설명자에서도 효과 전이가 깨질 때: 누락 변수와 지지범위

[확립된 민감도 분석의 응용] 시험 Q와 배포 P*의 X 분포가 다르더라도 m_Q(x)=E_Q[D|X=x]가 m_P(x)와 같다고 가정할 때만 재가중으로 효과를 운반할 수 있다. 두 조건부 효과의 차이를 b(x)=m_P(x)−m_Q(x)로 정의하면,

$$
\Delta_P=E_{P^*}[m_Q(X)]+E_{P^*}[b(X)].
$$

D와 b의 단위는 비용/run 또는 시간/job. 첫 항을 데이터로 추정했다 하더라도 두 번째 항은 새 구조에서 미관측 효과 수정의 결과다. Dahabreh et al. (2023)은 임상시험 전이에서 이 종류의 가정 위반을 bias function으로 민감도 분석한다. https://doi.org/10.1002/sim.9550 . 위 식은 시뮬레이션 정책용으로 단순화한 항등식이며 해당 논문이 제조 전이를 검증했다는 뜻은 아니다.

[제안] 예측 개선이 +3 비용/run인데 미관측 구조로 인한 평균 편향 b가 −4 비용/run이라면 실제 개선은 −1이다. 얼마의 부정적 편향에서 채택 판단이 뒤집히는지 tipping point를 보고한다. 지지범위가 완전히 없는 구조라면 재가중으로 해결할 수 없다. 목표 모집단 중 미지원 영역의 비율을 m으로 두고, 그 영역의 효과가 외부 근거에 의해 [a,b]에 제한된다고 가정할 경우만 다음 범위를 제공한다.

$$
(1-m)\Delta_{\mathrm{supported}}+ma\ \le\ \Delta_P\ \le\
(1-m)\Delta_{\mathrm{supported}}+mb.
$$

m은 목표 배포 질량 비율[0,1], a,b는 효과 단위, Δ_supported는 지원 영역에 조건부인 목표 평균. a,b에 신뢰할 외부 제한이 없으면 유한 부분식별 범위는 not found. 안전성이나 비용의 합리적 최대 손실이 명시되지 않았는데 0으로 대체하지 않는다. 실무에서는 표준화·가중치 민감도와 별도로 UNKNOWN/NO SUPPORT를 기록한다.

[산술 반례] x=(자원 수, 평균 부하)가 같은 두 판 중 하나에만 순서의존 준비시간이 있다면 x만 보고 만든 효과 예측기는 두 판을 구분할 수 없다. 더 많은 시드가 해결하는 것은 각 판의 효과 추정 오차이지 누락된 설명자 문제가 아니다. §5의 합성 실행은 이 기제를 직접 보여준다.

### 2.3 희귀 원인 과표집과 공유 기준: 더 정밀해 보이는 착각

[확립/직접 산술] 희귀 고장을 의도적으로 50% 주입한 시험에서 정상층 Δ_N=+2, 희귀층 Δ_F=−10(비용/run)이라고 가정하면 균등 스트레스 평균은 −4다. 실제 배포 희귀 비율을 f라고 두면

$$
\Delta_P=(1-f)2+f(-10)=2-12f.
$$

f가 1/6 미만이면 양, 초과하면 음이다. f=1%라면 +1.88, f=50%라면 −4. 수치는 가상 예시이며 실제 고장 빈도 not found. 이처럼 배포 가중 평균이 좋아도 해당 희귀 안전층의 실패는 사라지지 않는다. 반대 방향으로, 희귀층을 과표집한 나쁜 평균만 보고 실제 배포 평균이 나쁘다고 주장하는 것도 무효다. 근거(목표 집단의 효과 수정 분포 차이): https://doi.org/10.1002/sim.9550 .

[확립] 공유 B의 두 후보 효과 D_A=B−A, D_C=B−C는 종속될 수 있다. 후보 A가 C보다 나은지에 필요한 대조는 D_A−D_C=C−A이며 공통 B는 정확히 상쇄된다. 독립 실험처럼 처리하면 분산을 과대 또는 과소 추정할 수 있다. 또 후보 여러 개 중 가장 좋아 보인 값을 택해 같은 기록으로 확증하면 selection 문제가 추가된다.

$$
Var(\bar D_A-\bar D_C)=Var(\bar D_A)+Var(\bar D_C)-2Cov(\bar D_A,\bar D_C).
$$

[산술 예] B,A,C가 서로 독립이고 각각 분산 1이라면 한 짝의 D_A,D_C 분산은 각각 2, 공분산은 1, 차이 분산은 2이다. 독립이라고 잘못 처리하면 4다. 반대로 공분산이 음수일 때 무시는 분산을 작게 추정한다. 단위는 비용²/run². 따라서 같은 기준을 재사용하는 것 자체를 금지할 필요는 없다. 기준 실행 ID, 시드, 원천 판, 정책 벡터 전체를 보존하고 대조별 분산을 계산해야 한다. 군집 공분산 일반 근거: Cameron & Miller (2015), https://doi.org/10.3368/jhr.50.2.317 . 적응적 선택 문제: Dwork et al. (2015), Science 349, 636–638, https://doi.org/10.1126/science.aaa9375 .

[제안] 같은 숫자의 시드로 CRN을 구현했어도 정책에 따라 RNG 호출 순서가 달라지면 공통 외생 사건이 같은지 검사한다. 또한 공통 난수의 장점은 Cov(B,A)>0일 때 차이의 분산을 감소시키는 것뿐이다. Cov<0이면 오히려 분산이 증가한다(분산 항등식). 시드 독립성·marginal law·상관을 확인한다. 이 프로젝트의 CRN 호출 ID 수준 검증 자료: not found.

### 2.4 LOSO가 누출을 막아도 독립 표본을 만들지는 않는다

[직접 방법 연구] Roberts et al. (2017)은 생태학의 시간·공간·계층 의존 자료에서 무작위 CV가 오차를 지나치게 작게 추정할 수 있음을 논하고 블록 CV를 권고했다. 동시에 어떤 블록을 빼는 방식은 훈련 설명자 지지범위 바깥으로 시험을 밀어낼 수 있다. 따라서 블록 크기와 설계는 실제 예측 대상(보간 또는 외삽)에 맞춰야 한다. https://doi.org/10.1111/ecog.02881 . 이는 스케줄러 자체 실험이 아니라 평가 설계에 대한 응용이다.

[확립] Bengio & Grandvalet (2004)의 일반적인 K-fold CV 분산에 대한 불편추정량 부존재 정리는 분포 전체에 걸친 결과이지 모든 CV 분산 추정이 불가능하다는 뜻은 아니다. 겹치는 훈련·시험 데이터로 생기는 상관을 무시하면 불확실성을 심각하게 과소평가할 수 있다. https://jmlr.org/papers/v5/grandvalet04a.html .

[제안] K개 원천 구조 계열 g의 각 fold에 대하여:

$$
\pi_{-g}=\operatorname{TrainAndSelect}(\{M_h:h\ne g\}),\quad
Z_g=\bar Y_g(B)-\bar Y_g(\pi_{-g}).
$$

Z_g는 그 fold에서 제외된 계열의 효과(결과 단위). 전처리, 정상화, 설명자 선택, 하이퍼파라미터, 정책 선택 및 정지 조건도 모두 안쪽 훈련에서 정한다. 같은 B 실행을 fold 밖에서 참조할 때 B의 성능이 후보 선택을 통해 새 정책에 누출되지 않아야 한다. LOSO 평균의 분산은

$$
Var(K^{-1}\textstyle\sum_g Z_g)
=K^{-2}\left[\sum_g Var(Z_g)+2\sum_{g<h}Cov(Z_g,Z_h)\right].
$$

따라서 K개의 fold를 독립 표본으로 간주해 SD(Z)/sqrt(K)를 기계적으로 사용하지 않는다. 고정 정책 하나를 K개의 독립 시험판에서 평가하는 상황과 K개의 겹치는 데이터로 훈련한 정책을 평가하는 상황은 다른 estimand다. 실제 배포할 재훈련된 하나의 정책은 독립 최종판에서 별도로 시험한다.

[직접 유관 부정 결과] Gulrajani & Lopez-Paz (2021), ICLR의 DomainBed는 7개 분류 벤치마크 및 3가지 모델 선택 전략을 비교하고, 공정하게 튜닝한 기본 ERM이 복잡한 일반화 방법보다 평균적으로 경쟁력 있음을 보였다. 정식 학회 버전은 어느 비교 방법도 ERM 평균을 1 accuracy point 넘게 개선하지 않았다고 보고한다. https://openreview.net/forum?id=lQdXeXDoWtI ; 저자 원문 https://arxiv.org/abs/2007.01434 . 분류 결과이므로 제조의 비용 개선률로 해석하지 않는다. 시사점은 복잡한 효과수정 정책과 범용 일반화 학습기가 동일 튜닝 예산의 단순한 정책을 이기지 못할 수 있다는 것이다.

[실패 사례/실무] 이전 보고서와 같은 판을 여러 연구 루프가 반복 검토하고 사람이 정책 수정에 그 결과를 이용하면, 단순히 새 보고서에서 'holdout'으로 선언해도 독립 검증이 아니다. Dwork, Feldman, Hardt, Pitassi, Reingold & Roth (2015)는 적응적 검정의 허위 발견 위험을 다루고 특수한 정보 제한으로 재사용하는 방법을 제안했다. https://doi.org/10.1126/science.aaa9375 . 우리에게 해당 메커니즘이 구현돼 있는지 not found. 보수적으로 판 공개일·조회 횟수·시험 결과가 들어간 커밋 이력을 등록하고, 확인용 판을 새로 봉인한다.

### 2.5 random-effects가 안전 보증이 될 수 없는 이유

[직접 통계 모의실험] Partlett & Riley (2017), Statistics in Medicine 36(2), 301–317는 REML 이질성 추정 뒤 95% CI와 PI의 커버리지를 비교했다. 해당 연구에서 통상적인 PI는 이질성이 충분하고(예: I²>30%) 연구 규모가 비슷할 때 적합했지만, 낮은 이질성과 불균형 연구 크기에서는 커버리지가 심각하게 낮아졌다. 연구 규모가 섞이면 I²=60%인 사례도 특히 연구 수 10개 미만에서 나쁜 성능을 보일 수 있다고 보고했다. 균형·불균형 등의 조건에 대한 10,000회 모의실험 표가 존재한다. https://doi.org/10.1002/sim.7140 ; 출판사 표 https://onlinelibrary.wiley.com/doi/10.1002/sim.7140/full ; 저자 공개 원문 https://pure-oai.bham.ac.uk/ws/files/37963332/Partlett_Riley_Random_effects_meta_analysis_Statistics_Medicine.pdf . 상세 원문 재접속 실패로 개별 PI 커버리지 표 수치는 여기서 단정하지 않는다(not found in accessible text used for this report).

I²는 이질성 대비 표본 오차의 상대적 척도다. 간단한 균형 모형에서는 I²=τ²/(τ²+v)로 쓸 수 있다(무차원; τ²는 판간 진짜 효과 분산, v는 판내 평균 효과 추정분산). 동일한 τ²라도 각 판의 시드 수를 늘려 v를 줄이면 I²가 커진다. 30%를 우리 정책의 보편적인 통과 문턱으로 쓰는 것은 오용이다. K와 τ², 판내 정밀도, 독립 원천 여부, 절대 단위 효과를 함께 공개한다.

[확립/논쟁] 대안 PI로 Nagashima, Noma & Furukawa (2019), Statistical Methods in Medical Research, confidence-distribution bootstrap 방법은 추정된 이질성을 고정하는 단순 근사의 문제를 완화한다. https://pubmed.ncbi.nlm.nih.gov/29745296/ . 그러나 bootstrap도 관측하지 못한 구조 계열을 생성하지 못한다. 분포 모형 또는 재표집 설계의 가정이 필요하다. 새 판 모집단의 확률표집이 아닌 선정된 사례 목록에서는 추정된 PI를 교환가능성 가정 아래의 모형 기술값으로 표시한다. Partlett & Riley의 논문은 제조 정책 PI를 직접 검증한 것이 아니다.

[확립된 한계] Cameron & Miller (2015)은 군집-robust SE 역시 독립 군집 수가 충분해야 한다고 논한다. 균형 자료의 맥락에서 '적은 군집'은 상황에 따라 20 미만부터 50 미만까지일 수 있다고 설명한다. https://escholarship.org/uc/item/1jq5d0pq . 이는 최소 판 수 규칙이 아니다. 5개 판에서 수천 개 작업 행을 모아 cluster-robust 옵션을 켜는 행위만으로 모집단 추론을 보장하지 못한다.

### 2.6 최악의 판, 최악의 시드, 새 판 실패 확률은 서로 다른 양이다

[확립/제안] 고정 시험판 집합 S에서

$$
\Delta_{\min}=\min_{s\in S}E_r[D_{sr}],\qquad
\hat\Delta_{\min}=\min_{s\in S}\bar D_s.
$$

최소의 단위는 효과 단위. 점추정 최소를 선택하는 과정은 선택 편향을 갖는다: E[min_s \bar D_s]≤min_s E[\bar D_s] (min의 오목성으로부터). 그렇다고 가장 나쁜 판을 제거해서도 안 된다. 각 판에 대한 동시 구간 [L_s,U_s]가 있으면 같은 사건에서 [min_s L_s,min_s U_s]가 시험 집합의 최소를 포함한다. 이 구간은 미시험판의 최소를 의미하지 않는다. §5는 정규 근사 paired t와 Bonferroni를 사용한다.

[확립] 독립·동일 분포의 미래 배포판에 대한 실패 확률 p를 관찰하고 K개의 독립 판에서 실패가 0회였다면, 이항모형의 단측 95% 정확 상한은

$$
(1-p_U)^K=0.05,\qquad p_U=1-0.05^{1/K}.
$$

Hanley & Lippman-Hand (1983), JAMA 249, 1743–1745, https://doi.org/10.1001/jama.1983.03330370053031 ; 저자 원문 https://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf .

| 독립 배포판 K (개) | 관찰 실패 (개) | p의 단측 95% 정확 상한 |
|---:|---:|---:|
| 5 | 0 | 45.07% |
| 20 | 0 | 13.91% |
| 59 | 0 | 4.95% |

표는 공식으로 직접 계산했다. 단위는 판 실패 확률. 판별 성공/실패 자체가 정확히 관측되고 각 판이 목표 모집단에서 독립·동일 분포로 뽑혔을 때만 이 상한이 성립한다. 우리의 의도적 선정 5개 판, 다수 seed, 불확실한 판정에는 그대로 적용 불가능하다. 배포판 개수와 별개로 시드 내 피해 발생 확률도 보고하되 분모를 혼합하지 않는다.

## 3. (c) 실제 부정·무효 결과의 수치와 적용 조건

| 연구(저자/연도/venue) | 무엇이 실패했는가 | 수치·분모·조건 | 어디까지 해석 가능한가 / 원문 URL |
|---|---|---|---|
| Rajendran & Holthaus, 1999, European Journal of Operational Research 116, 156–170 | flow-shop과 job-shop에 같은 규칙 순위를 당연시할 수 없음 | 13개 규칙, 일부 표는 20회 복제 평균, flow time 및 지각 등 여러 목적. 순위별 개별 표 수치는 not found(접근 범위) | 동적 routing 구조 비교; 실제 제약 전체 아님. https://doi.org/10.1016/S0377-2217(98)00023-X |
| Sharma & Jain, 2014, Frontiers of Mechanical Engineering 9, 380–389 | SIMSET와 JMEDD의 최선 척도가 다름 | 9개 규칙; 90% 가동률, tightness 3, 준비시간<처리시간 | 수치는 실험 설정값이지 산업 허용 범위 아님. https://doi.org/10.1007/s11465-014-0315-9 |
| Sharma & Jain, 2015, CIRP JMST 10, 110–119 | 모든 조건에서 최선인 단일 규칙이 없었음 | 부하·준비시간 각각 2수준; 각 효과·CI 수치 not found(확인 가능한 출판사 초록) | 준비시간/부하를 무시하는 전이 가설의 반대 근거. https://doi.org/10.1016/j.cirpj.2015.03.003 |
| Iklassov, Medvedev, Solozabal & Takac, 2022, arXiv preprint | 큰 인스턴스로 훈련한 기본 모델이 더 낫지 않음 | Taillard 시험 30×20에서 15×15 훈련 모델 21.92% gap, 30×20 훈련 모델 30.40%; 100×20 시험 9.58% vs 14.52% | Table 1의 makespan 기준 평균 gap(%), 작업 수×설비 수. 더 큰 문제 훈련이 항상 유리하다는 주장의 반례, 실제 동적 공장 전이 아님. https://arxiv.org/abs/2206.04423 |
| van Remmerden, Bukhsh & Zhang, 2025, Machine Learning 114, 191 | behavior cloning은 학습 방법 중 일관되게 열등; Offline-LD는 Demirkol과 30×20에서 약화; d-mSAC의 큰 크기 전이 불량 | 생성판 5개 크기 중 4개에서 저자 보고 유의한 개선이나 벤치마크 5개 크기 중 3개 우수. mQRDQN noisy data 6×6 학습→50×20 gap 21.7%±2.3%; 30×20 학습→50×20 21.2%±1.4%(원문의 ± 표기, 신뢰구간으로 재해석하지 않음). | 100개 instance 전문가 데이터 설정, 기준 makespan gap; 처리시간 분포 차이 및 미관측 행동 문제가 중요. https://link.springer.com/article/10.1007/s10994-025-06826-w |
| Thyssens, Dernedde, Falkner & Schmidt-Thieme, 2023, Routing Arena arXiv preprint | 빠르다는 신경망 방법이 강한 OR 기준을 이기지 못함 | Table 4, XML에서 NeuroLKH 0.23%, HGS 0.0258%; Unif100에서 SGBS+EAS 0.22%, HGS 0.0058%; 3회 실행 평균, 최대 시간 예산 | 정적 CVRP, BKS에 대한 상대 gap. 시간 예산 조정 조건; 온라인 자동차 공급망 효과는 아님. https://arxiv.org/html/2310.04140 |
| Gulrajani & Lopez-Paz, 2021, ICLR | 복잡한 domain generalization 방법의 평균 이득이 공정한 ERM 기준에서 거의 사라짐 | 7개 benchmark, 3가지 model selection, 평균 정확도 차이 1 point 이하(학회 버전) | 분류 연구의 평가 설계 유추, 스케줄링 효과 크기로 변환 금지. https://openreview.net/forum?id=lQdXeXDoWtI |
| Partlett & Riley, 2017, Statistics in Medicine 36, 301–317 | 작은 수·불균형에서 95% PI의 실제 커버리지 실패 | I²<30% 저이질성 등 위험; I²=60%라도 불균형과 K<10이면 문제 가능; 논문 설정 조건 | 통계 절차의 직접 모의실험, 우리 산업에 대한 커버리지 실측은 not found. https://doi.org/10.1002/sim.7140 |

gap의 의미를 통일하지 않는다. CVRP에서 BKS가 양수인 인스턴스 i에 대해 g_i=100(C_i−BKS_i)/BKS_i, 단위 %, 분모 BKS(거리 또는 해당 비용), 작은 값이 좋다. 이는 BKS 대비 gap이지 B 대비 실제 배포 비용 감소율이 아니다. JSSP의 makespan gap은 해당 논문이 사용한 최적값/알려진 기준값을 분모로 한다. 실제 최적값이 아닌 BKS에 대한 0 gap은 최적성 증명과 다르다. Thyssens et al., §5–6 https://arxiv.org/html/2310.04140 ; Iklassov et al., Table 1 https://arxiv.org/abs/2206.04423 .

### 3.1 전이 정책의 계산 예산을 공정하게 시험하지 않으면 빠르다는 주장도 실패한다

Routing Arena는 GPU에서 여러 인스턴스를 배치 처리한 총시간과 CPU에서 개별 문제를 해결하는 시간을 바로 비교하는 관행 및 강한 OR baseline 누락을 지적한다. 또한 최종 실행시간만 보지 않고 시간에 따른 best-so-far solution을 비교했다. https://arxiv.org/html/2310.04140 . 우리 경우의 적용: 실시간 결정 t에 사용 가능한 벽시계 예산 T_wall 내 실제 실행 가능한 행동만 평가한다. 계산 종료가 늦어 기회를 놓친 경우 그 결과를 포함한다. 다음은 제안한 metric이다.

$$
q_i(t)=100[J_i(t)-J_i^{ref}]/J_i^{ref},\quad
AUC_i(T)=T^{-1}\int_0^T q_i(t)\,dt.
$$

t,T: 벽시계 초, J_i(t): 시간 t까지 얻은 실행 가능 해의 최선 목적값[비용], J_i^ref>0: 고정 참조 비용. AUC 단위 %. 초기 해가 없으면 별도 infeasible/time-to-first 기록 또는 미리 정한 동일 penalty가 필요하다. 이 단순 AUC는 Routing Arena의 WRAP 전체 정의와 같지 않다. 공통 fallback, CPU/GPU, batch 크기, warm-up, 초기화, 모델 로딩, timeout을 포함한 실제 per-decision latency를 보고한다. 비용 개선이 timeout을 제외했을 때만 관찰되면 배포 정책 우수성은 반증 또는 미확립이다. TAKT에 이 비교를 실행한 실제 수치: not found.

### 3.2 확인하지 못한 반대 증거

동일 자동차 부품 inbound DES 정책을 독립적인 반도체 공장 DES로 직접 옮겼다가 실패한 공개 재현 논문: not found. 논문 저자가 보고한 알고리즘 간 열등 사례와 독립 연구팀의 재현 실패는 다르다. 위 문헌을 Zhang/Zhou의 원래 논문 재현 실패라고 칭하지 않는다. 통계 방법 연구의 실패와 스케줄링 성능 실패도 구별한다. 전이 효과를 특정 퍼센트만큼 감액해야 한다는 보편 계수: not found. 실제로 모든 환경에서 전이가 실패한다는 주장도 근거 없음.

## 4. (d) 외부 공개 검증 자료 — 독립적인 명세의 장점보다 부족한 조건을 먼저 기록한다

기존 원문이 이미 조사한 SMT2020, TU/e, ORTEC, CVRPLIB와 다른 원천을 추가한다. 아래는 외부 저자가 만든 독립 자료이며, 그 자체가 검증된 종단간 확률 DES라는 의미는 아니다. 데이터·환경·실측 대조를 구별한다.

| 독립 원천(저자/연도/venue) | 구조 변화·관측 자료 | 접근 및 사용조건 | 전이 검증의 한계 / 직접 원문 |
|---|---|---|---|
| Deliktaş, Özcan, Ustun & Torkul, 2023 데이터 / 2024 Data in Brief 52, 109946 | 43개 flexible job-shop cell scheduling 인스턴스, 순서의존 family setup, 셀간 운반, 재진입 등. 데이터 논문은 터키 기관차·화차 생산 공장 기반 큰 문제 1개를 포함한다고 설명 | Mendeley Data v1 공개; CC BY 4.0. https://data.mendeley.com/datasets/rtzby7pv7m/1 | 정적 instance/해 데이터; 독립 고장·도착 난수의 측정 및 실제 온라인 정책 효과는 not found. 대부분 합성, 43개를 43개 실제 독립 공장으로 세지 않는다. 논문 https://doi.org/10.1016/j.dib.2023.109946 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10751839/ |
| Masmur Tarigan, 2025, Mendeley Data, Data for Flexible Packaging Scheduling | 유연 포장 제조업, 설비 능력·공정·경로·재료·제품 및 동적 주문 6개 XLSX; 긴급 우선순위, 설비 제약, 다운타임 고려의 기초 | v1, CC BY 4.0, https://data.mendeley.com/datasets/h66hb89k6z/1 | 단일 산업 원천의 데이터이며 실제 다운타임 시계열 및 인과적 정책 대조의 완전성은 파일 실사 전 not found. 관련 2025 IEEE Access 논문 https://doi.org/10.1109/ACCESS.2025.3630184 은 데이터 기반 적응법을 설명하지만 타 공장 전이를 독립 검증한 근거가 아님. |
| Merchán, Arora, Pachon, Konduri, Winkenbach, Parks & Noszek, 2022, Transportation Science | 2018년 미국 5개 대도시 실제 last-mile 9,184개 route, 학습 6,112개·평가 3,072개. 정류장 순서·패키지·시간창·통행시간 | AWS 공개 S3, 계정 불필요; CC BY-NC 4.0, 비상업적 조건. https://registry.opendata.aws/amazon-last-mile-challenges/ | 고객 last-mile이지 공급망 조립 중단이 아님. 좌표 익명화, 과거 이동 시간 행렬, 실제 정책의 counterfactual 공급망 효과는 없음. 동일한 도시·배송소를 무작위 route로 나누면 새 도시 전이와 다름. 논문 https://doi.org/10.1287/trsc.2022.1173 ; 저자 페이지 https://www.amazon.science/publications/2021-amazon-last-mile-routing-research-challenge-data-set |
| Loggi, 2021, GitHub LoggiBUD | 브라질 도시의 지리·도로 이동거리 및 도시별 불균형 수요를 공공자료 기반으로 합성 | 확인한 공개 mirror README는 MIT 사용조건을 명시: https://github.com/thnery/loggibud ; 원래 loggi 저장소 직접 접속은 404, 원본 데이터 라이선스 별도 확인 필요 | 실물 배송 기록이 아니라 합성, 원천 도시에 따른 생성 법칙의 상관 및 도로망 외 제약의 생략. 원래 저장소 현재 상태·데이터 독립 재배포 허가: not found. 채택 우선순위는 앞 3개보다 낮음. |
| Thyssens et al., 2023, Routing Arena arXiv | 여러 CVRP 데이터셋 및 OR/ML 구현·시간 예산의 비교, 고정 크기 외 분포/크기 변화 | 논문 공개 https://arxiv.org/html/2310.04140 ; 각 포함 데이터 및 솔버의 개별 라이선스 확인 필요 | 정적 최적화 비교이며 동적 결품·고장·도크 제약은 포함되지 않는다. 우리 배포 적합성 및 모든 재배포 권리는 not found. |

제조의 첫 두 데이터셋은 별개 연구자가 다른 제약 및 산업에 대해 제공한 자료이므로 서로 다른 외부 파라미터화에 활용할 수 있다. 단 실제 stochastic DES를 구성하는 추가 분포·시계열·초기 상태가 충분한지는 다운로드/스키마 실사를 하기 전 확정하지 않는다. 운송 자료는 독립 현실 제약 및 거리·수요 구조를 반영하는 시험 입력 후보이지 대체 정책을 현실에서 실행한 검증 결과가 아니다.

[제안] 공개 자료의 반증용 도입 절차:

- 자료 원본 버전/DOI/hash 및 라이선스 원문을 기록하고 스키마·단위의 누락을 기록한다. 현장 공장으로부터 새로 측정한 변수를 합성 파라미터로 대체할 때 표시한다.
- 제조는 setup-heavy cell과 포장 동적 주문을 각각 별개 원천으로 삼는다. 가용 행동과 관측을 맞춘 후 FIFO뿐 아니라 setup-aware rule, 현재 산업 기준을 동등 계산 예산에서 평가한다. 제조 목표는 고정 주문 코호트에 대한 평균 지각과 총량.
- 운송은 Amazon의 도시/배송소 단위 holdout을 구성하되 역사적 평균 시간행렬과 실제 미래 통행시간 관측을 혼동하지 않는다. 공개 history를 당시 알고 있던 정보로 재구성할 수 없는 항목은 사용하지 않는다. 비용/OTIF의 반사실 효과는 별도 명시적 DES 가정 없이 추정할 수 없다.
- AWS 자료의 다운로드 경로 확인 명령은 공식 안내의 'aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/'이다. https://registry.opendata.aws/amazon-last-mile-challenges/ . 이번에는 파일을 내려받거나 외부 benchmark를 실행하지 않았다. CC BY-NC를 산업용 제품에서 활용할 수 있는지 자동으로 허용으로 간주하지 않는다.

공개 자료 중 자동차 공장의 전체 부품 구조, 운전자 시간제약, 도크 서비스·트럭 장부, 독립 고장 과정, 실제 A/B 결과를 모두 포함한 독립 확률 DES: not found. 반도체와 자동차를 한 정책 계약으로 직접 검증할 완성된 공개 artifact: not found.

## 5. (e) 재현 가능한 반증 — 순서의존 준비시간을 포함한 동적 DES를 직접 실행

### 5.1 목표와 사전 정의한 구조(합성)

기존 보고서의 합성 DES는 FIFO와 SPT의 양의 전이 사례를 제시했다. 여기서는 별도의 코드와 생성법으로 반대 기제를 구성한다. 단순 SPT가 명목 현재 공정시간이 짧은 작업을 먼저 처리할 때, 작업 family 전환의 준비시간을 무시하면 지각이 늘어날 수 있다는 가설이다. 기준 B=FIFO, A=SPT, 진단 비교 C=FAMILY(현재 설비 family와 동일한 작업을 우선하고 나머지는 FIFO). 각 정책은 도착 이후 현재 ready queue만 관측하고 실제 처리시간 난수를 보지 않는다. FAMILY도 미래 도착을 보지 않는다. 동일 시드의 세 팔은 실제 작업 도착·경로·명목 및 실제 처리시간을 공유한다.

| 판 | 가능한 경로(설비 ID) | 평균 도착간격(TU) | family 변경 준비시간(TU) | 같은 family 연속 도착 수(개) | 역할 |
|---|---|---:|---:|---:|---|
| 1 | 0 | 5 | 0 | 1 | 개발 단일설비 |
| 2 | 0→1 또는 1→0 | 7 | 0 | 1 | 개발 교차경로 |
| 3 | 0→1 또는 0→1→0 | 9 | 0 | 1 | 개발 재진입 |
| 4 | 0 | 5 | 8 | 8 | 전환시간 스트레스 |
| 5 | 0→1→0 또는 0→1 | 9 | 12 | 8 | 구조+전환시간 홀드아웃 |

모든 값은 연구자가 만든 합성 값(TU=임의 시간 단위)이며 현장 수치나 외부 분포가 아니다. 도착간격은 평균이 표 값인 지수분포, 경로는 균등 선택, 작업의 각 공정 명목시간은 {2,4,10} TU 중 균등 선택, 실제 시간은 명목×Uniform(0.8,1.2). 납기는 도착+2×명목 총시간(TU). 설비의 초기 family는 미정(첫 작업 준비 없음), 무한 버퍼·비선점·유한 120개 작업을 모두 완료할 때까지 drain. 총 40개 시드 짝/판, 200개 독립 의사난수 세계, 세 정책 실행 600회. 세 팔과 동일 작지 목록에서 평균 지각을 계산한다.

$$
Y_{sr}(a)=120^{-1}\sum_{j=1}^{120}(C_j(a)-d_j)_+,\quad
D_{sr}=Y_{sr}(\mathrm{FIFO})-Y_{sr}(\mathrm{SPT}).
$$

C_j,d_j는 완료·납기(TU), Y,D는 TU/job. 전환 횟수는 첫 처리 family를 제외하고 연속 작업의 family가 달라진 횟수/전체 run, 설비별 합이다. 비용이나 OTIF, 고장, 차량 운전 법규는 구현하지 않았다. 이 합성 홀드아웃은 실험 스크립트 내 미학습 판으로서 설명용이며 독립 담당자가 사전에 봉인한 실제 블라인드 시험은 아니다.

### 5.2 실제 계산한 결과

아래 값은 이 채팅에서 Python/SciPy로 실행한 §5.5의 합성 코드 결과다. 반올림 3자리. 주대조는 FIFO−SPT, 5개 판을 하나의 family로 한 양측 95% 동시 Bonferroni t 구간. R=40, df=39, c=t_(1−0.05/(2×5),39), SE=표본 SD(D)/sqrt(40). t 근사의 분포 진단 및 비모수 민감도는 미실시. FAMILY는 탐색적 강한 기준으로서 점추정만 제공하며 그 대조에 대한 동시 유의성을 주장하지 않는다.

| 판 | FIFO 평균 | SPT 평균 | FAMILY 평균 | 개선 FIFO−SPT | SE | 동시 L | 동시 U | FAMILY−SPT(탐색) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 40.784 | 21.563 | 41.224 | 19.221 | 1.742 | 14.505 | 23.938 | 19.661 |
| 2 | 12.383 | 6.998 | 12.517 | 5.386 | 0.699 | 3.494 | 7.277 | 5.519 |
| 3 | 27.003 | 15.968 | 26.500 | 11.035 | 1.369 | 7.328 | 14.742 | 10.533 |
| 4 (stress) | 89.229 | 123.866 | 66.270 | −34.636 | 3.442 | −43.956 | −25.316 | −57.595 |
| 5 (held-out) | 274.579 | 305.230 | 65.141 | −30.650 | 10.425 | −58.879 | −2.422 | −240.088 |

단위: 모두 TU/job. 4번의 음의 효과는 단순한 불확실성 미통과가 아니라 이 모형에서 후보 열등성에 대한 직접 반례다. 5번에서도 동시 구간 상한이 음수다. 전체 5개 고정 판의 최소 효과 구간은 [min L,min U]=[−58.879,−25.316] TU/job이다. 이 구간은 표의 동시 커버리지 사건에 조건부인 최소의 구간이며 미시험판의 worst-case가 아니다.

| 판 | FIFO family 변경 횟수/run | SPT | FAMILY |
|---|---:|---:|---:|
| 1 | 119.000 | 75.475 | 20.625 |
| 2 | 166.275 | 154.800 | 101.100 |
| 3 | 252.550 | 194.375 | 96.775 |
| 4 | 14.000 | 39.800 | 7.125 |
| 5 | 62.050 | 109.800 | 26.100 |

4번은 FIFO 대비 SPT의 평균 family 전환이 25.8회/run 증가, 전환당 8 TU이므로 준비 점유 총량 차이는 206.4 TU/run이다. 지각 차이와 그 총량을 같은 단위로 오해하지 않는다. 5번은 준비시간, routing 및 도착 구조가 함께 달라지므로 이질성의 단일 인과 설명자가 setup이라고 확정할 수는 없다. 부하와 family 군집을 따로 교차한 요인 실험이 다음 단계다. 근거가 된 문헌상의 메커니즘: https://doi.org/10.1016/j.cirpj.2015.03.003 . 합성 수치는 문헌 수치가 아니다.

### 5.3 이질성 및 새 판 불확실성

아래는 고정 시험 결과와, 교환가능한 정규 판 모집단이라는 별도 가정을 놓은 모멘트 추정의 비교다. K개의 판 효과 y_s와 분산 v_s=SE_s²에 대해

$$
\hat\mu=K^{-1}\sum_s y_s,\quad
\hat\tau^2=\max(0,\operatorname{Var}_{s,\mathrm{sample}}(y_s)-K^{-1}\sum_s v_s).
$$

$$
SE_{RE}=\sqrt{(\hat\tau^2+\bar v)/K},\quad
PI=\hat\mu\pm t_{0.975,K-1}\sqrt{\hat\tau^2+SE_{RE}^2}.
$$

μ, τ, SE, PI 단위 TU/job, τ² 단위 (TU/job)², K는 구조 판 개수. 이 간단한 모멘트 추정과 t 구간은 REML/정확 prediction interval이 아니다. Partlett & Riley (2017)에서 드러난 문제 때문에 아래 값의 95% 커버리지를 주장하지 않는다. https://doi.org/10.1002/sim.7140 .

| 포함한 판 | 균등 평균 | τ² | τ | 가상 RE 평균 근사 CI | 가상 새 판 근사 PI |
|---|---:|---:|---:|---|---|
| 개발 1–3 | 11.881 | 46.594 | 6.826 | [−5.400,29.161] | [−22.196,45.957] |
| 개발+stress 1–4 | 0.251 | 568.908 | 23.852 | [−37.846,38.348] | [−84.680,85.182] |
| 전체 1–5 (사후 기술) | −5.929 | 595.717 | 24.407 | [−36.869,25.011] | [−80.423,68.566] |

개발 3개 판 각각의 동시 하한은 양수인데 그들의 가상 모집단 평균 구간은 0을 포함한다. 또 개발판의 교환가능성 PI보다 4번과 5번 효과 점추정이 더 낮다. 이것은 미지원 기제에 기존 분포를 외삽했을 때 생기는 문제를 설명하는 예시다. PI의 장기 커버리지 실패를 한 개의 합성 관측으로 통계적으로 입증한 것이 아니다. PI는 진짜 새 판 효과에 대한 것이고 홀드아웃 점추정에는 시드 오차도 있어 이를 직접 동등 비교하는 것도 부정확하다.

설명자 없는 효과예측기(나머지 판의 단순 평균)를 개발+stress 4개에서 LOSO한 결과:

| 제외판 | 나머지 3판의 평균 예측 (TU/job) | 제외판 추정 효과 (TU/job) |
|---|---:|---:|
| 1 | −6.072 | 19.221 |
| 2 | −1.460 | 5.386 |
| 3 | −3.343 | 11.035 |
| 4 | 11.881 | −34.636 |

부호가 네 번 모두 반대다. 이는 학습된 정책의 LOSO가 아니라 고정 SPT의 효과를 예측하는 매우 단순한 모형의 반증이다. 구조 설명자가 필요하다는 단서이지, 4개 판으로 안정적인 효과 수정 회귀를 적합할 수 있다는 뜻은 아니다. 판 4와 5를 본 뒤 준비시간 규칙을 새로 선택하면 그 두 판은 더 이상 새로운 확증 자료가 아니다.

### 5.4 재현 코드(전체)

Python 3, SciPy 필요. 외부 데이터·네트워크 불필요. 아래와 같은 코드를 실행하여 표를 산출했다. 의사난수 seed 고정, 튜닝이나 결과 선택 없음(합성 상수와 비교법은 본 조사자가 정함). 세부 라이브러리 버전에 따라 끝자리 차이는 있을 수 있다.

~~~python
import heapq, random, math, statistics as st
from scipy.stats import t
# routes, mean interarrival, family switch setup (TU), block size, due factor
S = [
    ([(0,)], 5, 0, 1, 2.0),
    ([(0,1),(1,0)], 7, 0, 1, 2.0),
    ([(0,1),(0,1,0)], 9, 0, 1, 2.0),
    ([(0,)], 5, 8, 8, 2.0),
    ([(0,1,0),(0,1)], 9, 12, 8, 2.0),
]
N,R = 120,40

def make(s,r):
    routes,ia,setup,block,k = S[s]
    g = random.Random(20260000+s*10000+r)
    jobs=[]; now=0
    for j in range(N):
        now += g.expovariate(1/ia)
        route=g.choice(routes); family=(j//block)%2
        p=[g.choice((2,4,10)) for _ in route]
        actual=[x*g.uniform(.8,1.2) for x in p]
        jobs.append((now,route,family,p,actual,now+k*sum(p)))
    return jobs

def run(jobs,setup,policy):
    m=1+max(x for _,rt,*_ in jobs for x in rt)
    q=[[] for _ in range(m)]
    busy=[False]*m; last=[None]*m
    done=[None]*len(jobs); switches=0
    ev=[(a,0,j,0) for j,(a,*_) in enumerate(jobs)]
    heapq.heapify(ev)
    while ev:
        now=ev[0][0]
        while ev and ev[0][0]==now:
            _,typ,j,i=heapq.heappop(ev)
            a,rt,f,p,act,d=jobs[j]
            if typ:
                busy[rt[i]]=False; i+=1
                if i==len(rt):
                    done[j]=now
                    continue
            q[rt[i]].append((now,j,i))
        for h in range(m):
            if busy[h] or not q[h]: continue
            def key(x):
                ready,j,i=x
                a,rt,f,p,act,d=jobs[j]
                if policy=='SPT': return (p[i],ready,j,i)
                if policy=='FAMILY':
                    return (last[h] is not None and last[h]!=f,ready,j,i)
                return (ready,j,i)
            x=min(q[h],key=key)
            q[h].remove(x); _,j,i=x
            a,rt,f,p,act,d=jobs[j]
            sw=last[h] is not None and last[h]!=f
            switches+=sw; last[h]=f; busy[h]=True
            heapq.heappush(ev,(now+act[i]+setup*sw,1,j,i))
    assert all(c is not None for c in done)
    return st.mean(max(0,c-job[-1]) for c,job in zip(done,jobs)),switches

rows=[]
for s,(_,_,setup,_,_) in enumerate(S):
    vals=[
        [run(j,setup,p) for p in ('FIFO','SPT','FAMILY')]
        for r in range(R) for j in [make(s,r)]
    ]
    d=[a[0]-b[0] for a,b,c in vals]
    d2=[c[0]-b[0] for a,b,c in vals]
    mu,se=st.mean(d),st.stdev(d)/math.sqrt(R)
    crit=t.ppf(1-.05/(2*5),R-1)
    rows.append((mu,se))
    print(s+1,*[round(x,3) for x in [
        *(st.mean(v[i][0] for v in vals) for i in range(3)),
        mu,se,mu-crit*se,mu+crit*se,st.mean(d2),
        *(st.mean(v[i][1] for v in vals) for i in range(3))
    ]])
for rr in (rows[:3],rows[:4],rows):
    y=[d for d,se in rr]; v=[se**2 for d,se in rr]
    k=len(rr); mu=st.mean(y)
    tau2=max(0,st.variance(y)-st.mean(v))
    se=math.sqrt((tau2+st.mean(v))/k)
    c=t.ppf(.975,k-1)
    pi=c*math.sqrt(tau2+se**2)
    print(k,mu,tau2,math.sqrt(tau2),mu-c*se,mu+c*se,mu-pi,mu+pi)
print('LOSO',[(i+1,
    round(st.mean([d for j,(d,se) in enumerate(rows[:4]) if j!=i]),3),
    round(rows[i][0],3)) for i in range(4)])
~~~

### 5.5 무엇이 정책 및 평가 방법을 각각 반증하는가

[제안] 정책이 아니라 평가법을 고쳐야 할 때를 분명히 한다.

| 시험 결과 | 정책 판정 | 평가 방법 판정 |
|---|---|---|
| 구조 holdout에서 비용 개선의 동시 U<0 또는 사전 허용 손실 경계 미만 | 범용 우월성 반증 | 반증을 검출했으므로 설계의 목적 수행 |
| L이 허용 손실 경계 이하, U는 그 이상 | 채택 근거 부족, 열등성 확증 아님 | 시드·독립 판 추가 또는 적용 범위 제한 |
| 여러 번의 새 독립 판에서 예측 효과의 오차·부호 실패 및 사전 허용치보다 낮은 커버리지 | 정책별 재판정 | 효과 예측/이질성 모형 기각; 지지범위 또는 설명자 수정 |
| 같은 현장 규칙인데 엔진마다 행동 의미·종료 장부·정보가 다름 | 판단 보류 | 비교의 측정 타당성 실패 |
| 최악 판을 보고 제외, 홀드아웃 이후 재튜닝, 공통 baseline 복제를 독립 실험으로 계산 | 우월성 미확립 | 확증 실험 무효, 새로운 독립 검증 필요 |
| 비지원 구조에서 예측기가 자신있게 적용 추천 | 전이 정책 보류 또는 fallback | abstention/지원 판정 계약 실패 |
| 강한 비교 기준 및 실제 wall-time을 포함하자 기존 개선이 소멸 | 기존 약한 기준 대비 개선으로 범위 축소 | 초기 비교 설계의 실용적 우위 주장 실패 |
| 비용은 개선되나 법규·안전·중요 고장층이 사전 계약 위반 | 배포 기각 | 평균으로 안전성 덮는 방식 기각 |

근거: Roberts et al. https://doi.org/10.1111/ecog.02881 ; Bengio & Grandvalet https://jmlr.org/papers/v5/grandvalet04a.html ; Partlett & Riley https://doi.org/10.1002/sim.7140 ; Dwork et al. https://doi.org/10.1126/science.aaa9375 ; Thyssens et al. https://arxiv.org/html/2310.04140 .

## 6. 우리 지식베이스에 필요한 실패 증거의 구조

[제안] 성공 결과 중심의 지식베이스 대신 조건부 효과와 반증의 등록 단위를 아래처럼 변경한다. 모든 필드는 제안된 구현 설계이며 산업 표준 규격이 아니다.

| 개체 | 반드시 기록할 정보 | 누락 시 판정 |
|---|---|---|
| claim | 정책 버전, 기준 버전, 개선 방향, estimand, 결과 단위·분모, 적용 구조 범위, 사전 허용 손실·안전조건 | 주장 미정의 |
| scenario | 원천 계열 ID/hash, 그래프 구조, setup·부하·고장 법칙, 초기화·종료, 관측·행동 계약, 실측/합성 구분 | 구조 전이 미검증 |
| replication | scenario ID, seed/외생 event tape ID, baseline run ID, 후보 run ID, 종료 상태 및 모든 정책 팔 결과 | 공유 기준 종속성 미해결 |
| selection | train/validation/holdout 계열, checkpoint/튜닝 규칙, 결과 조회 횟수, 선택 시각 | 확증 자격 불명 |
| population | 배포 단위, 표집설계, 빈도, 지원범위, oversampling 비중, 민감도 가정 | 배포 평균 not found |
| evidence | 판별 효과 및 SE·CI, K와 판내 n, 이질성, 모집단 가정, worst known, held-out 결과, timeout·fallback | 범용 주장 금지 |
| falsifier | 사전 기각 조건, 발견된 음성·무효·무지원 결과, 발생일, 후속 결정, 원본 링크 | 재판정 필요 |

예시: 지식베이스에서 정책 SPT의 위 합성 결과에 '개발판 3/3 통과'만 저장하지 말고 stress 4와 held-out 5의 열등, 모집단 미식별, 새 판 PI 불확실성, FAMILY 탐색 결과까지 동일 claim에 연결한다. 가장 효과적인 레버/규칙의 후보를 찾은 실험과 범용 전이를 확증한 실험의 상태를 분리한다. 근거: Gulrajani & Lopez-Paz https://arxiv.org/abs/2007.01434 ; Dwork et al. https://doi.org/10.1126/science.aaa9375 ; Cameron & Miller https://doi.org/10.3368/jhr.50.2.317 .

### 6.1 확립, 일반 실무, 논쟁 및 미확립의 경계

- [확립] 공유 표본의 공분산은 분산 계산에 필요하다. K-fold CV 일반 불편분산 추정 부존재는 정리이며 그 적용 범위가 있다. https://jmlr.org/papers/v5/grandvalet04a.html .
- [직접 연구 결과] 조건별 dispatching rule 성능 차이, 대규모 학습의 불충분성, 최신 OR 기준 대비 ML 열등성은 해당 연구 조건에서 관찰되었다. https://doi.org/10.1016/j.cirpj.2015.03.003 ; https://arxiv.org/abs/2206.04423 ; https://arxiv.org/html/2310.04140 .
- [일반 실무/제안] 원천 계열 봉인, 정보 누출 통제, 동일 wall-time 비교, 강한 기준, 미지원 영역의 abstention, 반대 증거 ledger. 제조와 물류 통합 정책에서의 이 계약의 실측 효능: not found.
- [논쟁] 어떤 구조 설명자가 전이 가능성을 충분히 포착하는가, 어느 모형으로 소수 판 이질성을 추정하는가, 목표 모집단의 빈도는 어떻게 얻는가. 임의의 판 개수나 I² 문턱은 답이 아니다. https://doi.org/10.1002/sim.7140 ; https://doi.org/10.1002/sim.9550 .
- [미확립] 모든 구조에서 이기는 범용 정책, 95% PI로 미관측 공장 안전성 보증, 실제 고장 빈도 및 경제 손실, 실제 장부와 외부 데이터의 동등성: not found.

### 6.2 조사 및 실행 한계

이 조사는 기존 E103 원문에 없는 직접 반대 근거를 찾는 비체계적 문헌 조사다. 일부 논문은 초록/표까지 확인했으나 출판사 전체 원문에 다시 접속하지 못했다(Sharma & Jain 2015 등, Partlett & Riley의 Wiley/PMC). 공개 데이터의 파일을 내려받아 스키마와 실제 사건을 실사하지 않았고 Loggi 원본 저장소 직접 접근 실패로 미러만 확인했다. GASS 관련 IEEE 원문 직접 접속에 로봇 확인이 걸려 저장소의 공개 설명과 데이터 라이선스를 우선했다. Routing Arena 및 Iklassov는 확인한 사전공개 버전을 인용했다. 독립 재현 실패가 아닌 저자 자신의 음성 비교 결과를 독립 재현 실패로 분류하지 않았다.

실제로 실행한 것은 §5의 독립 합성 DES뿐이다. 명목시간 3값, 준비시간, 연속 family, 40 seeds, 5판, FIFO/SPT/FAMILY, 120 jobs 및 drain, 동시구간 방법은 이 보고서에서 정한 실험 설계이며 사용자가 확정한 제품 판정 계약이 아니다. 데이터에서 준비시간 원인의 효과만 분리하지 않았고 실제 제조/운송 장부 및 강한 현실 운영 기준과 비교하지 않았다. 실제 외부 데이터셋에 대한 A/B 효과와 최악 판 CI, 희귀 원인별 배포 빈도, 최소 독립 판 수 표준, 실제 코드의 RNG 무결성 검증: not found. 앞으로 실제 후보 정책의 채택 여부는 이 합성 반례만으로 판정할 수 없다.

## 7. 최종 대응표 — 이 반대 증거 관점이 우리에게 바꾸는 것

| ID | 기존 평가에 추가·변경할 사항 | 근거 URL |
|---|---|---|
| C01 | 규모 전이와 구조·동역학 전이를 분리하고 준비시간/재진입/부하/조립 제약이 다른 판에서 부호 역전을 시험 | https://doi.org/10.1016/j.cirpj.2015.03.003 ; https://doi.org/10.1016/S0377-2217(98)00023-X ; https://arxiv.org/abs/2206.04423 |
| C02 | 비용·정시율·완료량·안전 목적을 고정하고 지표 바뀜에 따른 순위 역전을 보고 | https://doi.org/10.1007/s11465-014-0315-9 |
| C03 | 약한 기준만 쓰지 말고 현행+강한 단순/OR 기준을 동등 실제 결정시간에서 비교 | https://arxiv.org/html/2310.04140 ; https://doi.org/10.1007/s10994-025-06826-w |
| C04 | 원천 단위 LOSO와 최종 봉인판을 분리, 설명자/모델 선택까지 내부 fold에서 실시 | https://doi.org/10.1111/ecog.02881 ; https://arxiv.org/abs/2007.01434 |
| C05 | fold 및 공유 baseline의 종속성을 보존, 작업 수/시드 수를 독립 구조 수로 둔갑시키지 않음 | https://jmlr.org/papers/v5/grandvalet04a.html ; https://doi.org/10.3368/jhr.50.2.317 |
| C06 | 홀드아웃 반복 조회를 기록하고 사용한 판은 다시 확증 판으로 부르지 않음 | https://doi.org/10.1126/science.aaa9375 |
| C07 | 희귀층 균등평균과 배포 평균을 분리, 누락 효과수정의 tipping point 및 지지범위 밖 질량을 공개 | https://doi.org/10.1002/sim.9550 |
| C08 | 소수 판 PI를 모델 조건부 기술값으로 표시, 군집 수와 이질성 불확실성을 별도 관리 | https://doi.org/10.1002/sim.7140 ; https://pubmed.ncbi.nlm.nih.gov/29745296/ |
| C09 | 최악 시험판과 새 판 실패 확률을 구별; 0회 실패를 안전 보장으로 사용하지 않음 | https://doi.org/10.1001/jama.1983.03330370053031 |
| C10 | 독립 제조 외부 자료에 cell setup 및 포장 동적 주문을 추가하고 라이선스·누락 변수 확인 | https://data.mendeley.com/datasets/rtzby7pv7m/1 ; https://data.mendeley.com/datasets/h66hb89k6z/1 |
| C11 | 현실 기반 last-mile의 도시/배송소 holdout을 검토하되 inbound DES 효과와 동일시하지 않음; 비상업 조건 준수 | https://doi.org/10.1287/trsc.2022.1173 ; https://registry.opendata.aws/amazon-last-mile-challenges/ |
| C12 | 양의 평균이라도 음의 동시 상한인 판이 나오면 범용 주장 기각, 실제 정책 기각과 추론 모형 기각을 분리하여 저장 | 본 보고서 §5 직접 실행 코드; 방법적 배경 https://doi.org/10.1002/sim.7140 ; https://doi.org/10.1016/j.cirpj.2015.03.003 |
