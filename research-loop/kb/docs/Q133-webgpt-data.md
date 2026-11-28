---
id: Q133-webgpt-data
question_id: Q133
domain: logistics
source: webgpt-data
title: 백프레셔 · MaxWeight 스케줄링 — 조립(동기화) 제약과 공용 차량이 있는 망에서
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q133 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 조립 동기화와 공유 트럭이 있는 처리망의 Backpressure / MaxWeight: 재사용 가능한 증거 지도

조사일: 2026-11-29 (KST). 범위: 공개 논문과 저자·대회·데이터 저장소·공개 소스의 문서 및 재현 가능한 시험 입력. Deep Research 미사용.

## 1. 기존 조사와의 관계 및 결론

기존 일반론 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q133/webgpt.md 를 master에서 읽었다(읽은 blob SHA: 6a29e27ec37d75e73957008b719ad7412a42d4b7). 기존 보고서의 Dai–Lin 최대압력 정리와 EAA 반례, Huang–Neely PMW, Bramson의 다중 홉 반례, 매칭 큐, BPLS 화물 응용, SNC 라이브러리 및 제안된 TAKT 정책을 전제로 한다. 이 보고서는 이론 리뷰를 반복하는 대신, 실제 비교 입력·실행 환경·해 검증기를 확보할 수 있는지와 그 증거의 한계를 다룬다. SNC 등 이미 다룬 자원은 연결점으로만 남긴다.

**결론: 단일 외부 벤치마크로 TAKT 배차 알고리즘의 타당성을 판정할 수 없다.** 공개 자료를 네 종류의 상호 보완적인 시험으로 나누는 것이 적절하다.

| 계층 | 가장 유용한 새 증거 | 검증하는 것 | 검증하지 못하는 것 |
|---|---|---|---|
| 동기화·안정성 | stochastic_matching의 HyperPaddle(candy), 재현 노트북 | 다자 매칭, 실재하는 불안정 영역, virtual queue와 실제 큐의 구별 | 이동시간·차량·공장 장부 |
| 공유 서버 | QGym, 공개 환경 설정 | MaxWeight와 MaxPressure의 구현 및 동일 문제에서의 성능 차이 | BOM 전량 동시 소비, 물류 투어 |
| 재고·물류 제약 | Stockpyl, DIMACS IRP, Coelho–Laporte 다품목 IRP, 2E 생산-운송, EURO-NeurIPS VRP | 재고 보존·공유 적재량·실행 가능 해·정보 공개 시점 | 자동차 공장별 동적 조립 기여 |
| 외부 입력 현실성 | ALFP, TABLETS_MANUFACTURING, DT-DISPO, DT-CARGO | 조립공급 문제 규모, BOM·생산 자원 구조, 실운송의 시간·거리·차량 다양성 | 실제 BMW·Škoda·Toyota·현대의 결합된 비용/정지/납기 성과 |

근거(각 행 순서대로): https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html ; https://github.com/namkoong-lab/QGym ; https://github.com/LarrySnyder/stockpyl ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; https://www.leandro-coelho.com/two-echelon-production-routing-problem/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://doi.org/10.17632/tjfdttxvd5.1 ; https://doi.org/10.17632/mm7yr6t7pp.1 ; https://doi.org/10.5281/zenodo.19052657 ; https://zenodo.org/records/7599687

실제 OEM의 부품별 재고, BOM, 작지 발행·기한·완료, 정지 원인, 배차 및 운행 이력을 동일 식별자로 연결한 공개 데이터: **not found**. 외부 자료로 우리 판의 절대 경제 효과나 OTIF 개선률을 입증한 연구: **not found**. 따라서 아래 외부 검증에 합격하는 것을 실공장 효과 검증과 동일시하지 않는다.

판정 용어: [확립] 원문 정리·정의 또는 자료 명세; [보고] 저자 또는 대회가 산출한 특정 조건의 수치(독립 재실행은 하지 않음); [결함] 원문 또는 저장소에서 확인한 문제; [제약] 모델·데이터 범위의 한계; [제안] TAKT용으로 본 연구가 정하는 시험·변환 계약. 공개 접근 가능과 자유롭게 수정·상업 이용·재배포 가능은 서로 다르다.

## 2. (a) 외부 자료와 공통으로 검증할 운영상의 결정 및 관측량

[제안] 의사결정 사건 t에서 현재 가용 트럭과 실행 가능한 투어 집합을 구성하고, 그 집합 중 동시에 선택 가능한 계획을 비교한다. 조립은 생산 서비스 활동으로 별도 처리한다. 30초 틱의 시간 단위는 내부 계약이며, Leipzig 판은 24,780틱 = 206.5시간 ≈ 8.60417일이다. 외부 데이터의 1 period 또는 1 event를 곧바로 1틱으로 대응하지 않는다.

| 기호 | 단위 | 결정 시점에 이용 가능한 정보 | 외부 검증 자원 |
|---|---|---|---|
| Q_i(t) | 작업/고객/부품 개 | 이미 도착했지만 아직 소비·서비스되지 않은 물량 | stochastic_matching, QGym |
| I_{pi}(t), R_{pi}(t) | 부품 개 | 실제 재고, 별도 예약 | Stockpyl, IRP |
| b_{ri} | 부품 개/배치 | 제품·작지 r의 명시적 BOM | Stockpyl, TABLETS_MANUFACTURING |
| U_o(t),d_o | 제품 개, tick | 이미 발행된 작지의 잔여량 및 기한 | 내부 판; 전체 외부 데이터 not found |
| Y_{pi}(t,h) | 부품 개 | 확약된 입고 및 현재 알려진 ETA로 계산한 예정 입고 | 내부 판; IRP의 계획량과 구별 |
| s_v(t) | 위치·시간·적재·상태 | 트럭 현재 위치, 점유 여부, 적재·휴식 정보 | DT-DISPO, DT-CARGO는 일부 속성만 제공 |
| x_a | 0 또는 1 | 후보 투어 a를 지금 시작·예약하는지 | EURO-NeurIPS 및 IRP의 실행 가능성 검증 |
| C_o | tick | 종료 전에는 미래 실제 완료시각을 알 수 없음 | 내부 이벤트 로그 |

이 분류의 외부 모형 원천: https://arxiv.org/html/2410.06170v1 ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/

[제안] 공개 입력 원본의 물리 단위를 명시한다. 소수 시간은 초 단위 정밀도로 보존하고 틱으로 양자화할 때 올림/내림 및 동시 사건 순서를 고정한다. 두 번 반올림하지 않는다. 차압의 수량 단위는 서로 다른 품목에서 그대로 합치지 말고 기준 배치량 등 고정 단위로 정규화한 팔도 둔다. 원시 입력과 변환 입력을 모두 남긴다. 데이터에 실현된 도착·처리시간이 들어 있다고 해서 정책에 미래 실현값을 공개해서는 안 된다.

정책이 보는 정보집합을 \(\mathcal F_t\)라 쓰고, 원래 공개된 주문 및 당시의 예측량만 포함한다. 결정 이후에 발생하는 외생 이벤트는 평가 실행기만 보유한다. 이 계약을 실제 구현으로 확인할 수 있는 좋은 외부 예는 아래 EURO-NeurIPS의 동적 controller다: https://github.com/ortec/euro-neurips-vrp-2022-quickstart

## 3. (b) 재현 패키지에서 시험할 표준 방법

기존 보고서의 수학적 논의를 독립적으로 확인하기 위한 최소 대응표다. 논문이 사용한 명칭은 소프트웨어의 정책 이름과 다를 수 있으므로 이름 대신 실제 목적함수를 고정한다.

### 3.1 단일·다중 큐의 MaxWeight와 MaxPressure: QGym

서버 j가 큐 i에 투입될 때 평균 서비스율 \(\mu_{ij}\) (작업/시간), holding weight \(c_i\), \(a_{ij}\in\{0,1\}\), 라우팅 확률 \(p_{ik}\)라 두면, 세 정책의 비교 점수는 다음과 같다.

\[
W^{c\mu}_{ij}=c_i\mu_{ij},\qquad
W^{MW}_{ij}=c_i Q_i\mu_{ij},\qquad
W^{MP}_{ij}=\mu_{ij}\big(c_i Q_i-\sum_k p_{ik}c_k Q_k\big).
\]

\[
a^*(t)\in \arg\max_{a\in\mathcal S(t)}\sum_{ij}a_{ij}W_{ij}(t).
\]

\(\mathcal S(t)\)는 서버 중복·큐 가용성·서버-클래스 호환 등을 반영한 실행 가능 매칭 집합이다. 출구로 나가는 작업의 후속 큐 가중치는 0이다. 구체 설정의 서비스·선점·매칭 제약을 읽어서 동일 조건에서만 비교한다. QGym의 목적함수에 대응하는 시간평균 큐 비용은 사건 간격 \(\Delta t_k\)를 이용한다.

\[
\widehat L=\frac{\sum_k \Delta t_k\sum_i c_iQ_i(t_k)}{\sum_k\Delta t_k}.
\]

이것을 사건별 단순 평균으로 대체하면 사건 빈도가 높은 구간의 가중치가 달라진다. TAKT의 균등 틱 적분과 비교할 때 시간 평균을 맞춘다.

출처: Chen, Li, Che, Peng, Dong, Namkoong (2024), QGym: A Toolkit for Learning and Optimizing Scheduling Policies in Queueing Networks, NeurIPS 37 Datasets and Benchmarks Track. https://proceedings.neurips.cc/paper_files/paper/2024/hash/a7f67788f7b4d77fa7cd6887de3dcbe7-Abstract-Datasets_and_Benchmarks_Track.html ; 공개 원고 https://arxiv.org/html/2410.06170v1 ; 구현 https://github.com/namkoong-lab/QGym

[제약] 여기서 서비스는 보통 단일 고객의 큐 간 이동으로 표시된다. 여러 투입물이 동시에 소모되는 생산 BOM과, 몇 시간 동안 점유되는 트럭의 이동·예약을 일반적인 서버-큐 매칭 문제와 동일하게 취급하면 안 된다. 기존 보고서의 최대압력 정리의 전제와도 구별한다. Dai, Lin (2005), Operations Research 53(2), 197–218: https://doi.org/10.1287/opre.1040.0170

### 3.2 다자 매칭: 활동(하이퍼에지) 단위와 불균형의 보존

하이퍼그래프 \(G=(V,E)\), incidence 행렬 \(A_{ie}\) (매칭 한 번에 소비하는 i형 고객 수), 타입별 외부 누적 도착 \(N_i(t)\), 활동별 누적 매칭 \(M_e(t)\)에 대해 소실이 없으면

\[
Q(t)=Q(0)+N(t)-AM(t),\qquad A\mu=\lambda,\qquad \mu\ge0.
\]

\(\lambda\)는 고객 도착률, \(\mu\)는 활동별 매칭률이다. 원래 매칭 모델의 \(A\)는 0/1 incidence다. 여러 개가 들어가는 BOM의 정수 계수로 이를 일반화하는 것은 TAKT용 확장이며 원래 정리를 그대로 확장한 것이 아니다.

특히 \(u^\top A=0\)이면 \(u^\top Q(t)=u^\top Q(0)+u^\top N(t)\). 단순한 물량 수지 해가 있어도 제어가 그 방향의 불균형을 제거할 수 없음을 보여준다. 예를 들어 A,B,C 각각 독립 평균 도착률 \(\lambda\)의 Poisson 입력, 유일한 매칭이 A+B+C일 때 \(Q_A-Q_B\)는 초기차이+독립 도착수 차이이고, 그 분산은 \(2\lambda t\) (도출). 양쪽 장기 평균이 같아도 결합 큐의 안정성을 자동으로 결론 내릴 수 없다. 자동차 주문에 맞춘 부품 동시 보충은 이 독립 도착 예와 다를 수 있다.

Mathieu (2026), 공개 preprint, 하이퍼그래프 stochastic matching 연구(심사 게재 여부 not found): https://arxiv.org/abs/2607.18935 ; Comte, Mathieu, Varma, Bušić, Online Stochastic Matching: A Polytope Perspective, 공개 preprint 및 2024 연구 발표: https://arxiv.org/abs/2112.14457 ; https://indico.math.cnrs.fr/event/10544/contributions/11693/ ; 실제 companion code https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html

[확립·조건부] 해당 하이퍼그래프 모델에서 양의 매칭률 해 및 행렬의 full row rank 조건이 안정 가능성 판정에 관계한다. Greedy(실행 가능 매칭을 즉시 수행)와 virtual queue를 사용한 대기는 같지 않으며, 안정 가능한 입력 중에서도 모든 greedy 정책이 실패하는 영역이 존재한다. 이 결과는 해당 도착 및 즉시 매칭 모형에 대한 것이다. 공유 트럭·제한 버퍼·정해진 생산작지의 전체 안정성 정리가 아니다. 출처: https://arxiv.org/abs/2607.18935 ; https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html

### 3.3 다품목 수지와 배치 완결: Stockpyl 및 IRP에 대응시키기

\[
I_{pi}(t+1)=I_{pi}(t)+D^{in}_{pi}(t)-D^{out}_{pi}(t)-\sum_r b_{ri}y_{pr}(t)+P_{pi}(t).
\]

입고 \(D^{in}\), 출고 \(D^{out}\), 산출 \(P\)는 각 틱의 실제 물량(개), \(y_{pr}\)는 시작 시 재료를 소모한 배치 수, \(b_{ri}\)는 배치당 부품 수다. 운송 중 물량은 위치 사이의 별도 상태로 관리한다. 이 식은 프로젝트용 제안이고 Stockpyl의 period 이벤트 순서와 일치하는 경우에만 직접 대조한다.

한 제품만 볼 때 \(K_r(I)=\min_{i:b_{ri}>0}\lfloor I_i/b_{ri}\rfloor\). 여러 제품이 부품을 공유할 때 각 \(K_r\)의 합은 상한일 뿐이며, 공동 실행 가능성은

\[
\sum_r b_{ri}y_r\le I_i^{free},\quad 0\le y_r\le U_r^{batch},\quad y_r\in\mathbb Z_+
\]

로 검사한다. \(U_r^{batch}\)는 남은 수요를 배치 단위로 나타낸 것이다. 순압력 \(\sum_i z_i(B^-_{ia}-B^+_{ia})\)가 양수라도 이 실행 조건을 위반한 후보는 금지한다. 기존 PMW의 보정 큐를 참고할 때도 음수 재고를 가상 큐와 혼동하지 않는다. 재고 관련 명세 및 이론 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html ; https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; https://doi.org/10.1016/j.peva.2011.07.009

## 4. 직접적인 동기화·큐잉 재현 자원

### D01. stochastic_matching — 다자 매칭의 불안정 반례를 재현할 첫 번째 자원

Fabien Mathieu 및 공동 연구자들의 Python 라이브러리. 접근: https://github.com/balouf/stochastic_matching ; 설치 https://pypi.org/project/stochastic-matching/ ; MIT 라이선스(코드). Companion 문서: https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html ; https://balouf.github.io/stochastic_matching/companion/simulations.html . 문서에서 확인된 버전은 0.4.0이며 설치 가능한 현재 wheel과의 정확한 대응 및 파일 크기: not found. 코드 라이선스와 별도로 노트북 산출물의 개별 권리 표기: not found. 설치 및 재현 실행은 본 조사에서 수행하지 않았다.

**실제로 옮길 수 있는 입력.** candy(HyperPaddle) 사례는 7 타입, 7 매칭 활동이다. 행은 고객 타입, 열은 매칭 활동:

\[
A=\begin{pmatrix}
1&1&0&0&0&0&0\\
1&0&1&0&0&0&0\\
0&1&1&0&0&0&1\\
0&0&0&0&0&0&1\\
0&0&0&1&1&0&1\\
0&0&0&1&0&1&0\\
0&0&0&0&1&1&0
\end{pmatrix},
\quad \lambda=(1,1,3\alpha,\alpha,3\alpha,1,1)^\top.
\]

\[
\mu=(1-\alpha,\alpha,\alpha,\alpha,\alpha,1-\alpha,\alpha)^\top,\quad 0<\alpha<1.
\]

직접 곱하면 \(A\mu=\lambda\); \(\alpha=0.3\)이면 \(\mu=(0.7,0.3,0.3,0.3,0.3,0.7,0.3)\). 원문 노트북의 모형 파라미터와 동일하다. 코드 및 수치 원천: https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html ; 이론: https://arxiv.org/abs/2607.18935

| [보고/확립] 수치 | 원래 조건 | 전이 제한 |
|---|---|---|
| \(0<\alpha<1\) | candy의 안정 가능 영역; 양의 매칭률, 원래 확률 모형 | TAKT 실제 부하 0~100%가 아님 |
| \(\alpha<2/21\approx0.095238\) | 해당 사례에서 greedy 안정 정책이 존재하지 않는 영역(논문 및 companion) | 모든 네트워크의 임계점이 아님 |
| 0.4456543863220029 | companion에서 ML(멀티큐 longest 계열)의 수치적 임계 추정값; seed 12, \(10^7\) 도착, 큐 한도 \(10^4\) | 정리로 확정한 경계가 아니고 단일 수치 실험, 반올림해도 증거 등급은 그대로 |
| \(10^7\) events | 위 companion의 장기 실험 길이 | 30초 틱 10^7개나 8.6일 실제 수송과 같지 않음 |
| 100 노드 / 1,006 에지 | 별도 랜덤 그래프 companion의 예 | 그래프 구조와 도착률이 별도이고 자동차 네트워크 규모 권고가 아님 |

출처: https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html ; https://balouf.github.io/stochastic_matching/companion/simulations.html ; https://arxiv.org/abs/2607.18935

설치와 실행 진입점(문서를 참고한 시험 명령, 여기서 실행하지 않음):

    pip install stochastic_matching
    # Python:
    import stochastic_matching as sm
    alpha = 0.3
    model = sm.HyperPaddle(rates=[1,1,3*alpha,alpha,3*alpha,1,1])
    model.run("longest", n_steps=100000, seed=12, max_queue=10000)

정확한 API 및 동일 실행에서 virtual_queue 등의 정책 설정은 고정 설치 버전의 companion에서 복사한다. 문서의 XP 실험 도우미와 simulator 이름을 이용할 수 있다: https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html

[결함/재현 위험] 문서에 따르면 동일 seed라도 정책 내부 무작위 선택이 입력 난수 사용을 바꿀 수 있다. 단순히 두 정책 seed만 같게 해서 동일 입력이라고 주장하지 않는다. 또 max_queue 도달 시 중단되는 실험에서 실제 완료 단계(steps_done)를 보존해야 한다. 중단을 성공한 장기 평균으로 취급하면 불안정 정책이 잘못 통과한다. 노트북 캐시 및 cache_overwrite 여부, 버전, tie-breaking, 난수 스트림을 기록해야 한다. 관련 코드·문서: https://balouf.github.io/stochastic_matching/companion/simulations.html ; https://github.com/balouf/stochastic_matching

이 자원은 조립 보완성이 있는 매칭 규칙의 반례를 독립 구현해 검증하기에 가장 가깝다. 하지만 instant matching에서 대기하는 것과 이미 출발한 트럭의 비선점 의무가 같지 않다. 트럭 동시 공유·도크·수송 비용·작지 납기 및 BOM별 생산량은 이 자원의 기본 입력에 없다. 데이터로 실제 공장 개선을 검증할 수 없다.

### D02. QGym — 공유 서버의 정책 비교 및 공개 수치 체크섬

Chen, Li, Che, Peng, Dong, Namkoong (2024), NeurIPS 37 Datasets and Benchmarks Track, https://proceedings.neurips.cc/paper_files/paper/2024/hash/a7f67788f7b4d77fa7cd6887de3dcbe7-Abstract-Datasets_and_Benchmarks_Track.html . 원고와 표: https://arxiv.org/html/2410.06170v1 . 코드 MIT: https://github.com/namkoong-lab/QGym . 저장소 clone 후 README에 따라 설치하고 환경 설정(/configs/env), 시뮬레이터 및 policy config를 고정한다. 코드와 설정이 데이터 역할을 하는 합성 benchmark이고 저장소의 정확한 압축 용량·본 논문 결과와 매칭된 commit: not found.

논문은 20개 고유 problem instance를 보고한다. 예제 범위에는 2~10개 재진입 단계의 계열(\(M=3L,N=L\)의 논문 표기), CrissCross 3큐 2서버, 6큐 3서버 스위치, 8개 고객 클래스·11개 병동·497개 서버의 병원 모델, 시간가변 도착 5×5 설정 등이 있다. 이 수들은 개별 구성의 규모이지 자동차 부품의 종류·트럭 수 권고가 아니다. 각 구성의 정확한 호환·routing·서비스 분포는 config와 논문을 함께 읽는다. https://arxiv.org/html/2410.06170v1

[보고] 논문 Table 1의 일부 수치. 목적량은 저자 실험의 평균 큐 비용이며 ±는 100 trajectories 기반 표준오차로 보고된 값이다. 원래 구성의 시간 단위와 계수를 사용해야 한다.

| 환경 | cμ | MaxWeight | MaxPressure | FP |
|---|---:|---:|---:|---:|
| CrissCross | 16.1 ± 0.3 | 15.3 ± 0.3 | 19.0 ± 0.3 | 18.2 ± 2.7 |
| reentrant L=2 | — | 14.8 ± 0.4 | 18.9 ± 0.5 | — |
| reentrant L=3 | — | 24.8 ± 0.7 | 30.9 ± 1.0 | — |
| reentrant L=5 | 51.3 (불확실성 여기서 미전사) | 50.0 ± 1.5 | 52.2 ± 1.6 | — |

출처: https://arxiv.org/html/2410.06170v1 . —는 표에서 일부 값을 이 보고서로 옮기지 않은 것이며 성능 0이 아니다.

[결함/불일치] 확인한 GitHub README의 CrissCross 표는 MW 15.3±0, MP 8.3E+3±0, FP 29.3±0을 보여주어 논문과 차이가 있다. reentrant L=6 exponential의 PPO-WC도 원고 48.5±0.5, README 4.85±0.5로 읽힌다. 원인은 not found(버전·설정·오타 여부를 확인하지 못함). 어느 쪽을 정답으로 고쳐 쓰지 말고 정확한 commit·환경·horizon·집계법을 확보한 후 불일치를 별도 시험으로 관리한다. https://github.com/namkoong-lab/QGym ; https://arxiv.org/html/2410.06170v1

[제약] QGym의 관측 가능한 현재 큐 및 시간, 서버 배치·routing은 pressure 구현을 점검할 수 있다. 논문 버전의 시간가변 서비스율 지원에는 제한이 있으며, 여러 고객 클래스를 동시에 소모하는 다투입 BOM의 검증을 대신하지 못한다. 실공장 라인 정지 비용이나 legal driving constraints는 제공하지 않는다. 문서에 맞춘 코드 실행 결과·정확한 버전 호환성: not found. 설치 및 테스트를 직접 수행하지 않았다.

### D03. 기존 자원 SNC의 연결 역할

기존 보고서에서 이미 다룬 Stochastic Network Control toolbox는 Apache-2.0 공개 구현으로 재진입·처리망의 정책을 비교한다. https://github.com/stochasticnetworkcontrol/snc . 중복 조사는 하지 않았다. 권고: 새 QGym 결과와 SNC 결과의 정책명이 같더라도 \(\mu\)의 단위·라우팅·가용 행동·tie-breaking·초기 상태를 일치시킨 결정 수준의 점수만 비교한다. 서로 다른 모형의 평균 큐 비용을 합산하지 않는다. exact commit, installation result, byte size: not found. Dai–Lin 및 Bramson의 논문 자체 합성 반례도 기존 보고서에서 이미 정의했으므로 그대로 재현 입력으로 유지한다.

## 5. 다품목 재고, 생산 및 차량공유 벤치마크

### D04. Stockpyl — BOM과 재고 원장 교차검증

Lawrence V. Snyder (2023), Stockpyl: A Python Package for Inventory Optimization and Simulation, INFORMS TutORials in Operations Research, 156–197. 공개 저장소 https://github.com/LarrySnyder/stockpyl ; PyPI https://pypi.org/project/stockpyl/ (MIT); 설명 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html ; API https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html . 설치: pip install stockpyl. 내장 named instances는 https://stockpyl.readthedocs.io/en/stable/_modules/stockpyl/instances.html 에서 이름과 호출을 확인할 수 있다. 전체 인스턴스의 정확한 개수, byte size, 논문에 고정된 release hash: not found.

**검증 입력 1** [보고]: tutorial의 단일 제품 Poisson 평균 수요 10/period, base stock 13, 주문 lead time 0, 배송 lead time 1, seed 42, 네 기간 수요 [12,6,11,14], 기말 net inventory [1,7,2,-1] 예. 여기서 음수 net inventory는 백오더 표현이지 음수 물리 재고를 허용한다는 의미가 아니다. 비교하는 엔진에는 동일한 수요 벡터를 직접 입력하고 period의 사건 순서를 명시한다. 같은 정수 seed만 넣어서 같은 난수열을 보장하지 않는다. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

**검증 입력 2**: multiproduct tutorial은 부품 20·30을 제품 10에 사용하는 BOM을 예시한다. 코드의 set_bill_of_materials에서 20=5, 30=3을 설정하고 그림도 3을 표시하지만 설명 문장 일부는 30을 2로 기술한다. [결함] 코드·그림과 prose 불일치. 어느 값을 쓸지 임의로 추정하지 않고 프로그램에서 실제 BOM 계수를 추출해 명시적인 fixture로 봉인한다. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html

[제약/재현 위험] 해당 문서의 network BOM(NBOM)은 명시 관계가 없을 때 선행 노드의 제품을 1 단위씩 필요로 하는 암묵적 기본값을 만들 수 있고 dummy product도 사용한다. 제품-level BOM과 노드별 관계를 분리해서 확인하지 않으면 존재하지 않는 부품 필요량을 도입할 위험이 있다. 또한 inbound 주문 처리 → 발주 → 입고 → 출고 등의 period 내 순서 및 노드 방문 순서가 일반적인 다른 교재의 순서와 다를 수 있음을 문서가 설명한다. 코드 기준 BOM 및 실제 이벤트 순서를 검사한다. 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

Stockpyl로 가능한 검증: 부품별 보존, 리드타임의 시차, backlog와 inventory의 구분, 원장 전기 순서, 기말 재고와 비용 정의의 체크. 불가능: 개별 차량 투어·운행 법규·다수 차량 경합·작지별 line-stoppage 및 OTIF. 따라서 독립적인 재고 회계 oracle로 제한한다.

### D05. DIMACS 12th Implementation Challenge — Inventory Routing Problem(IRP)

Rutgers DIMACS 대회(2020–2022), IRP 공식 문제 페이지 및 다운로드: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing . 주최 기관이 제공하는 instance archive, solution/BKS spreadsheet, Stephan Beyer의 Python checker를 이 페이지에서 확보한다. 명시적 데이터·checker 라이선스 및 zip 크기: not found. 공개 다운로드를 상업적 재배포 허가로 간주하지 않는다.

| 공개 명세 | 범위 |
|---|---|
| small instance | 800개, 기간 3 또는 6 |
| large instance | 240개, 기간 6 |
| 합계 | 1,040개 |
| 공개 BKS coverage | small 600/800 및 large 전체(공식 페이지의 안내) |
| 재고 비용 | low/high 그룹 |
| 라우팅 | Euclidean 거리, depot 출발·복귀, 1 period 안의 고객 방문 및 배달 |
| 수요와 공급 | 고정 수요/생산, 단일 상품 |

출처: 위 공식 페이지. 동일하게 보이는 이름의 사례라도 원래 문헌과 대회 파일의 차량 용량·거리 반올림 규칙 차이를 확인할 필요가 있다.

기호: period p, 고객 i, 공급 depot 0, \(q_{ip}\) 배송량(개), \(d_{ip}\) 소비량(개), \(r_p\) 공급 생산량, \(U_i\) 저장상한, \(h_i\) 기말 단위 보유 비용, \(x_{ijp}\) 간선 사용 횟수(차량별 변수를 합친 것).

\[
I_{ip}=I_{i,p-1}+q_{ip}-d_{ip}\ge0,\quad
I_{i,p-1}+q_{ip}\le U_i,
\quad I_{0p}=I_{0,p-1}+r_p-\sum_i q_{ip}\ge0.
\]

\[
d_{ij}^{dist}=\left\lfloor\sqrt{(X_i-X_j)^2+(Y_i-Y_j)^2}+0.5\right\rfloor,\quad
C=\sum_{ijp}d_{ij}^{dist}x_{ijp}+\sum_{i,p\ge1}h_i I_{ip}.
\]

각 차량의 배송량은 차량 용량 이하이고 동일 period의 고객 방문·depot 회귀 제약을 원본 checker 규칙대로 적용한다. 원본 사이트의 q 설명과 식의 역할을 혼동하지 않도록 위와 같이 배송량과 소비량을 분리했다. 출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

[결함] 주최측은 small 사례 Sabs5n5_5_L6, Sabs5n5_5_H6가 infeasible임을 표시한다. 이 두 사례의 무해(no solution)는 알고리즘 실패로 집계하지 말고 별도 negative control로 둔다. 또 rounding을 다르게 하면 원래 문헌의 해와 대회 checker의 비용 및 용량 판정이 달라질 수 있으므로 원본 검사기를 먼저 실행한다. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

[보고] 대회 결과 공식 페이지 https://dimacs.rutgers.edu/news/news-details/the-12th-dimacs-implementation-challenge-vrp 에서 NTNU AXIOM MrOptimal의 결과를 확인할 수 있다. Skålnes, Vadseth, Andersson, Stålhane (2023), Computers & Operations Research 159, 106353: https://doi.org/10.1016/j.cor.2023.106353 는 878개 사례에서 741개 best-known, 247개 개선, 458개 optimal을 보고한다. 이 논문의 878개를 DIMACS 전체 1,040개와 자동 동일시하지 않는다. 저자 프로젝트 결과 사이트의 다운로드는 이번 확인에서 성공하지 못했다. 코드·라이선스 및 정확한 실행파일: not found.

[제약] hard no-stockout 때문에 TAKT의 정지 비용과 지각 비용을 직접 최적화하는 benchmark가 아니다. Depot 귀환이 필수인 점도 빈 복귀를 없애는 정책과 다르다. 따라서 hard-constraint 및 cost evaluator 검증용이다. 원본 BKS를 우리 장부 비용과 비교하지 않는다.

### D06. Coelho–Laporte 다품목·다차량 IRP — 공유 적재량 검증

Leandro C. Coelho, Gilbert Laporte (2013), A branch-and-cut algorithm for the multi-product multi-vehicle inventory-routing problem, International Journal of Production Research 51, 7156–7169. https://doi.org/10.1080/00207543.2012.757668 ; 공개 기술 보고서 CIRRELT-2012-53: https://www.cirrelt.ca/documentstravail/cirrelt-2012-53.pdf ; 저자 인스턴스, 결과 XLS, 설명 접근: https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ .

[보고] 생성 격자: 고객 10·20·30·40·50, 품목 1·3·5, 차량 1·3·5, period 3·5·7, 조합당 5개 → \(5\cdot3\cdot3\cdot3\cdot5=675\) 사례. 수요는 균등 10~100, 공급 생산량은 고객 수에 비례한 50~140의 균등 수치로 생성, 공급지 보유 비용 0.01, 고객 보유 비용 0.02~0.20, 초기 고객 재고 100~150 등 명시된 합성 범위. 단위는 원래 benchmark 단위이고 OEM 실제 수량·화폐·시간으로 이전하지 않는다. 출처: 기술보고서 §5.1, https://www.cirrelt.ca/documentstravail/cirrelt-2012-53.pdf

[결함/불일치] 기술보고서 §5.2.1의 p=1,3,5 표기는 §5.1 생성 격자 및 결과 표의 period 3,5,7과 혼동을 일으킬 수 있다. 실제 입력 헤더를 읽어 확인할 때까지 파일명에서 추정하지 않는다. 저자 데이터 페이지는 원본과 공급지 무한 재고/보유비 없음 변형을 제공하는데, 두 문제를 같은 조건으로 섞지 않는다. 기술보고서가 사용한 C++/CPLEX 12.4 구현의 공개 소스: not found. 데이터/reader 라이선스·다운로드 byte size: not found. README 다운로드 일부가 이번 확인에서 실패했다. https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; https://www.cirrelt.ca/documentstravail/cirrelt-2012-53.pdf

공유 자원 체크의 최소 모델(보고서의 IRP 제약을 TAKT에 맞게 표기):

\[
I_{ipt}=I_{ip,t-1}+q_{ipt}-d_{ipt},\quad
\sum_p v_p I_{ipt}^{before\ consumption}\le U_i,
\quad \sum_{i,p}v_p q_{ivpt}\le K_v .
\]

p는 상품, v는 차량, t는 원 period, \(v_p\)는 상품 개당 용량 환산량(동일 단위면 1), \(K_v,U_i\)는 차량·저장 용량이다. q의 차량별 수량 합을 재고 식에 넣는다. 상품별 개별 차량 용량을 따로 제공하면 안 된다. 원래 문제의 재고 상한·수요·한 period 한 route와 depot 귀환 제약을 유지한 뒤 소형 사례의 해를 원래 비용으로 검산한다. 출처: 위 기술보고서.

[제약] 다품목은 각각의 독립 소비 수요를 갖는다는 모형으로, 품목이 여러 개라고 곧바로 조립 BOM의 AND 조건이 생기지 않는다. 미래 수요가 알려진 계획 문제이다. 동일 차량과 저장고를 여러 품목이 나누는 부분만 가져온다. 실운영 dispatch에 미래 realized demand를 제공하지 않는다.

### D07. 2-echelon 생산·재고·운송 및 현대 IRP 확장

Schenekemberg, Scarpin, Pécora Jr., Guimarães, Coelho (2021), European Journal of Operational Research 288(2), 436–449: https://doi.org/10.1016/j.ejor.2020.05.054 . 저자 제공 인스턴스 및 detailed results: https://www.leandro-coelho.com/two-echelon-production-routing-problem/ . 석유화학 관련 문제에서 생산, 재고, 복수 계층 라우팅을 연계한 최적화 자료다. 보고된 비교에는 512개 2E-MDIRP 실험 중 412 optimal 및 111 new BKS, MV-PRP 비교 336개 중 242개 optimal 등이 포함되고, 큰 문제는 고객 50, 20기간, 차량 5까지 다룬다. 정확한 공개 native instance 수는 비교 실험 수와 구분해야 하며 not found. ZIP 크기, 라이선스, 실행 solver 소스: not found. 수치·문제의 범위는 https://doi.org/10.1016/j.ejor.2020.05.054 에 따른다.

비슷한 접근의 2E inventory routing with fleet management (2020), Computers & Operations Research: https://doi.org/10.1016/j.cor.2020.104944 ; https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ . 입력 회수/출력 배송, 차량 배정 및 임차·세척·반환 같은 제약을 고려하는 문제에 대응한다. 공개 데이터·표 링크가 있으나 정확한 다운로드 크기·라이선스와 native instance 수는 not found.

두 자원은 단순 1-echelon 배송 문제에서 upstream→중간 생산/재고→하류 배송을 연계할 때 비용의 간접 효과 및 차량 경합을 검산할 추가 후보다. 실제 자동차 AND-BOM, 무작위 생산지연, 휴식시간 및 작업별 지각 원장과 동일하지 않다.

추가 탐색 후보: Skålnes 외 (2024), EJOR 313, 992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 , 270개 현실적 특징의 합성 사례, 고객 10~200, 최대 12기간 등. 원문 접근 제한이 있었으며 정확한 입력 archive 위치·라이선스·byte size는 not found. 또한 Bertazzi, Chagas, Coelho, Laganà, Vocaturo (2025), Transportation Research Part C 170, 104892, https://doi.org/10.1016/j.trc.2024.104892 의 online IRP와 공개 결과 링크 https://www.leandro-coelho.com/online-irp-algorithms/ 를 참고할 수 있으나, 온라인 입력 원본과 독립 replay code의 완전한 공개 패키지는 not found. 이 두 자원은 현재 재현 합격을 주장하는 자원이 아니라 후속 확보 후 후보에 포함한다.

## 6. 온라인 차량 배차 대회 및 공개 정보 계약

### D08. EURO Meets NeurIPS 2022 Vehicle Routing Problem Competition

공식 대회 https://ortec.github.io/euro-neurips-vrp-2022/ ; 공식 quickstart 및 controller https://github.com/ortec/euro-neurips-vrp-2022-quickstart . 코드 저장소의 저자 표기: Wouter Kool, Danilo Numeroso, Abdo Abouelrous, Robbert Reijnen 등. 코드 MIT, 인스턴스 **CC BY-NC 4.0**. 연구 시험에 활용하더라도 상업 이용 및 게임 제품에의 데이터 번들링은 별도 권리 확인이 필요하다. 인스턴스 총 크기·봉인 test 개수: not found.

README의 진입점: Python 3.8 이상, C++ HGS 참조 solver, install.sh, controller.py. 예시 실행(원본 README 경로, 미실행):

    git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart
    cd euro-neurips-vrp-2022-quickstart
    ./install.sh
    python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh

instance_seed로 동적 요청 생성 조건을 지정하고 static 모드와 구분한다. 정확한 플래그는 봉인한 버전 README를 따른다. 코드 및 대회 설명: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/

[확립·대회 계약] 동적 버전은 시간에 따라 요청을 공개하고 각 epoch에 이미 알려진 요청을 처리하도록 controller가 관측/행동을 제어한다. 미공개 미래 요청이 들어 있는 정적 hindsight 문제를 온라인 기준 알고리즘과 직접 동일시하지 않는다. lazy, greedy 및 HGS 계열의 참조 실행은 이러한 정보 경계를 검증할 수 있다. 다른 참가자의 코드 예: https://github.com/N-Wouda/Euro-NeurIPS-2022 (개별 코드 권리 재확인 전에는 단순 참조). 대회 원천: 위 공식 quickstart.

[보고] 공식 리더보드에서 dynamic Kleopatra 348831.56, OptiML 359270.1; static Kleopatra 157200.61, OptiML 157188.7을 보고한다. 원래 대회 집계 단위로만 읽는다. static과 dynamic의 수치를 나누어 우리 예측 가치나 비용 절감률로 바꾸지 않는다. https://ortec.github.io/euro-neurips-vrp-2022/

[제약] BOM, 조립 소비, 물류 정지 원인, 부품별 재고 및 실제 EU 근무/휴식 이력은 이 benchmark의 타당성 근거가 아니다. 공개 quickstart 및 대회 당시 정확한 실행환경이 현재 재현되는지 독립 검증하지 않았다. 목적함수와 출력 형식을 먼저 검사한다.

**TAKT에 가져올 구체 설계** [제안]: controller를 별도 프로세스 또는 권한 경계로 두고 관측 snapshot → 후보 요청 → 선택 → 실제 전이의 단방향 프로토콜을 만든다. 정책 프로세스에는 전체 seed와 future event 파일을 전달하지 않는다. offline oracle은 별도 실행 결과로 표기한다. 정확한 운행법규 및 조립 비용은 내부 simulator에서 별도 검사한다.

## 7. 조립공급·BOM·실운송의 외부 입력 데이터

### D09. Assembly line feeding problem(ALFP) 공개 데이터

Adenipekun, Limère, Nico André Schmid (2026), International Journal of Production Research 64(21), 9539–9561. 저자 기관 기록 https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY ; Mendeley Data version 1: https://data.mendeley.com/datasets/tjfdttxvd5/1 ; DOI https://doi.org/10.17632/tjfdttxvd5.1 . CC BY 4.0.

[보고] 36개 합성 instance, 7개 조립 스테이션, 49~74 parts, 19~35 families. 조립 공급 정책(line stocking, kitting, sequencing 등), 스테이션/저장 위치, 공급 빈도, 거리 및 준비·수송·사용 비용 관련 입력을 제공한다. Input, Output-Gurobi, Output-VISBC(기준 비교), Output-Heuristic 및 Output-Case1~5로 구성된 결과를 이용할 수 있다. 기관 메타데이터와 데이터 설명: https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY ; https://data.mendeley.com/datasets/tjfdttxvd5/1

접근: Mendeley Data에서 version 1 파일을 받는다. 정확한 archive 크기, solver 소스, Gurobi 실행 코드: not found. Gurobi 결과표가 존재한다고 solver 자체가 오픈소스라는 뜻은 아니다. 파일 자체를 내려받아 계산을 재실행하지는 않았다.

활용: BOM 자체라기보다 조립 현장에 어떤 품목이 어떻게 공급되는가를 나타내는 구조, line-side feeding 방식 및 비용 성분의 tradeoff를 점검할 수 있다. [제약] 합성 instance이며 실제 BMW/Hyundai 등의 작지 이벤트·부품별 동시 부족·동적 truck 투어·정지 발생 시간은 not found. ALFP 비용을 공장 간 수송 시간당 비용으로 바로 대입하지 않는다. 동적 BOM과 완결 부족 시나리오는 내부에서 별도 생성하고 synthetic 표시를 한다.

### D10. TABLETS_MANUFACTURING — 다단 실제 생산구조의 검증 데이터

Simonis & Nickel (2023), Data in Brief 49, 109440, https://doi.org/10.1016/j.dib.2023.109440 ; Simonis, TABLETS_MANUFACTURING, Mendeley Data v1 https://data.mendeley.com/datasets/mm7yr6t7pp/1 ; DOI https://doi.org/10.17632/mm7yr6t7pp.1 . CC BY 4.0. XLSX 약 165 KB, 11 tabs, 다단 생산구조의 5개 익명화된 실제 사례. 논문에서 다루는 전체 사례(4 single-level 및 5 multi-level)는 이 파일의 5개 사례 및 11탭과 숫자를 혼동하지 않는다.

[보고] 데이터 설명의 다단 사례에는 API, bulk, packaging의 선후관계 및 다양한 기계 수 설정이 있다. 사례별 보고된 기계 수는 1, 5, 2, 6, 14 등이다. 생산단계·lot-sizing·capacity 관련 입력을 외부에서 확인할 수 있다. 출처: https://doi.org/10.1016/j.dib.2023.109440 ; https://data.mendeley.com/datasets/mm7yr6t7pp/1 .

접근: Mendeley의 XLSX를 받아 열·단위·키를 명세로 추출한다. 본 조사에서는 파일 바이트/셀까지 직접 검사하지 않았고, 차량/도크 이벤트, 자동차 조립 BOM의 실제 동시 충족, 라인 정지·납기 완료 로그: not found. 원래 제약이 여러 단계를 시간상 선후로 연결하는 것과 한 배치에서 여러 부품을 동시 소모하는 것을 구분한다. 생산 단계의 정수 계수·자원 제약·backorder를 해석하는 보조 입력으로만 활용한다. 실제 데이터라는 이유로 자동차 공장과 동일한 비용률을 추정하지 않는다.

### D11. DT-DISPO — 독일의 실제 HDV 배차·운송 주문 자료

Winkler, Brödel, Heindl, Klein, Paper (2026), Data in Brief 67, 113019, https://doi.org/10.1016/j.dib.2026.113019 ; 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; Winkler & Heindl (2026) 데이터 Zenodo https://zenodo.org/records/19052657 ; DOI https://doi.org/10.5281/zenodo.19052657 .

| 데이터 항목 | 확인된 범위 |
|---|---|
| 파일 | dataset_hdv_order_data.csv |
| 크기 | 약 2.5 MB |
| 공개 메타데이터 MD5 | fd00233fe87b9f84cbac6245904b7bd8 |
| 운송 기록 | 31,352 |
| 고유 일수 | 285 |
| 차량 | 120(두 독일 fleet, 37 및 83대) |
| 기간 | 논문 설명의 2024년 서로 다른 관측 기간(5개월·10개월 기술과 전체 기간 요약 표기가 일치하지 않아 단순 합산하지 않음) |
| 속성 | 가명 처리된 차량/기사/지점, 주문/여정 계획 시간, 거리, 시간 창 등 데이터 명세에 따른 속성 |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://zenodo.org/records/19052657 .

접근: Zenodo record의 CSV를 다운로드하고 MD5 및 자체 SHA-256을 기록한다. 이 조사에서 Zenodo 세부 이용 조건 조회는 HTTP 429 등으로 완전히 확인하지 못했다. 논문 공개 라이선스와 데이터 라이선스가 동일하다고 단정하지 않는다. **데이터 개별 라이선스 not found**; 사용·재배포·상업 이용 전에 확인한다. 다운로드 및 파일 무결성 검증은 아직 시행하지 않았다.

[결함/제약] 좌표·날짜·식별자가 익명화되고 시작/종료나 시간창 정보가 불완전한 행은 전처리에서 제외된다. 좌표 변환은 cluster 단위 보존/이동 등 개인정보 보호 절차에 따른다. 실제 OEM 도시 사이 거리, 물류단지 도크 위치, 요일별 교통의 절대 지리·달력 값을 복원할 자료가 아니다. 계획 배차 시각은 실현한 시각과 동일하다고 볼 수 없고 시간 창은 주문 발행 시각이 아닐 수 있다. 제거된 행에 의해 결측 선택 편향이 생길 수 있으므로 원 논문의 전처리 범위 밖으로 일반화하지 않는다. 원始 계획과 실제 수송 결과, 부품 종류/BOM, 정지 원인, OTIF에 필요한 생산작지 완료시각, full duty/rest logs: not found. https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/

[제안] 두 fleet을 분리하고 fleet 단위로 held-out한다. 한 fleet 내 시간 분할은 해당 가명 날짜의 상대적 순서가 보존된 경우만 사용한다. 차량 수와 일별 작업 밀도, 거리·계획 서비스시간·시간창의 분포, 노선 중복/재사용을 검증한다. 과거 실제 차량 배정은 관측된 historical decision이며 optimal label이 아니다. 온라인 시험의 release time이 데이터에 없으면 별도의 명시적 합성 규칙으로 생성하고 결과도 그렇게 표기한다. 외부 이력 재생에서는 실제 관측된 행동의 기록을 새 정책의 반사실 결과로 혼동하지 않는다.

### D12. DT-CARGO — 실측 주행 프로파일과 차속·시간 검증

Balke, Adenaw (2023), Data in Brief 48, 109246, https://doi.org/10.1016/j.dib.2023.109246 ; 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; 원래 Zenodo version https://zenodo.org/records/7599687 ; 후속 record https://zenodo.org/records/16411298 ; 분석 코드 https://github.com/TUMFTM/dt-cargo .

[보고] 원 논문의 자료는 독일 4 fleets, 54대 N3 중대형 차량, 총 약 126만 km이다. 기록 기간에 대한 논문과 repository 메타데이터 설명의 차이(7개월 vs 12개월)가 있으므로 동일 분석기간으로 가정하지 않는다. 원래 record의 dt_cargo.zip 5.7 GB, MD5 6d04f09dd018e802b85f04e1b324959b. 후속 record의 dt-cargo.zip 9.7 GB(후속 저자 표기 포함)와 동일 버전으로 섞지 않는다. https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; https://zenodo.org/records/7599687 ; https://zenodo.org/records/16411298

접근: 데이터 ZIP과 GitHub 분석 코드(environment.yml, main.ipynb), fleet.csv/tracks.csv 및 example speed를 이용한다. 공개 소스에서 버전 및 LICENSE 존재를 확인했으나 정확한 코드 라이선스 내용, Zenodo 데이터 개별 권리 확인은 이번 조사에서 완료하지 못했다: **not found**. 논문의 공개 이용 조건을 데이터·코드에 자동 적용하지 않는다. 다운로드와 노트북 실행은 수행하지 않았다.

[보고] 차량과 tour/track ID, track 시간·거리, 평균 속도 등 주행 관련 메타데이터, 고빈도 speed(원 자료 설명 10 Hz), HDOP/신호 손실 및 지점 유형 등 데이터 설명이 있다. 원시 GPS 좌표 공개에는 제한이 있고 track endpoint의 유형이 개별 도크 작업·휴식 상태의 확정 라벨은 아니다. https://github.com/TUMFTM/dt-cargo ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/

[제약] speed=0을 도크 대기나 운전자의 법정 휴게로 바로 분류할 수 없다. 결측·tracking gaps·GPS 신호 품질·fleet 편중 때문에 전체 근무기록을 복원하지 않는다. 코드의 schema 설명과 실제 기록에서 속도 단위와 10 Hz timestamp 정밀도를 확인해야 한다. full duty time, OEM BOM, 물류 주문과 작업지시를 연결할 키, 연료·감가·정지·지각 장부의 직접 비용 데이터: not found.

[제안] 30초 구간 b에 원시 \(v_k\)가 m/s, 시간 간격 \(\Delta s_k\)가 s이면

\[
d_b=\sum_{k\in b}v_k\Delta s_k\quad[m],\qquad
\bar v_b=d_b/\sum_{k\in b}\Delta s_k.
\]

구간 경계 샘플은 겹치는 시간만 반영하고, gap을 무조건 0속도로 채우지 않는다. \(d_b\)의 합 및 track 메타데이터 거리를 대조한다. 30초 집계와 원본 통계의 편차를 데이터 품질 지표로 남긴다. fleet 단위로 다른 운행 특성에 대한 held-out을 한다. 원래 5.7GB 전부를 쓰기 전에 소형 공개 예제로 파서와 단위부터 검증한다.

## 8. (c)(d) 수치 범위와 접근·권리·결함을 한눈에 보는 조달표

아래 표는 실측 입력의 규모, 알고리즘 성능 수치, 합성 인스턴스 규모를 구분한다. 수치가 작거나 커 보이는 것만으로 TAKT의 6~20개 공장이나 트럭 규모에서의 성능을 예상하지 않는다.

| ID | 확보 대상 / 크기 | 권리·접근 | 외부 증거의 한계 및 확인된 문제 |
|---|---|---|---|
| D01 | 7×7 반례, 100 노드 예; zip not found | MIT 코드, PyPI/GitHub: https://pypi.org/project/stochastic-matching/ | cap censoring, 정책 난수와 도착 난수 분리 필요 |
| D02 | 논문 20 instances | MIT 코드: https://github.com/namkoong-lab/QGym | README/논문 결과 불일치, BOM 동시 소비 아님 |
| D03 | SNC 합성 환경, 수/크기 not found | Apache-2.0: https://github.com/stochasticnetworkcontrol/snc | 기존 조사 자원; 정책 정의 확인 |
| D04 | tutorial/내장 instance; 전체 수 not found | MIT: https://github.com/LarrySnyder/stockpyl | BOM 2 vs 3, implicit NBOM, period 순서 |
| D05 | IRP 1,040건 | 인스턴스·checker 공개 링크, 라이선스 not found: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing | rounding 차이, 2 infeasible cases, hard stockout 금지 |
| D06 | 다품목·다차량 675 생성 사례 | 입력/결과 페이지, 라이선스 not found: https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ | period 표기 불일치, 원본/변형 혼용 금지 |
| D07 | 2E 생산-운송 및 결과; native 개수 not found | 저자 페이지, 라이선스 not found: https://www.leandro-coelho.com/two-echelon-production-routing-problem/ | petrochemical 비교, 자동차 동시 BOM 아님 |
| D08 | 온라인 VRP 대회; 정확한 개수 not found | MIT code / CC BY-NC 4.0 instances: https://github.com/ortec/euro-neurips-vrp-2022-quickstart | 비상업 제한, 동적 vs static, BOM 없음 |
| D09 | 36건, 49~74 parts | CC BY 4.0: https://doi.org/10.17632/tjfdttxvd5.1 | 합성 line feeding, 정지 이벤트 없음 |
| D10 | 165 KB, 5개 multi-level 사례 | CC BY 4.0: https://doi.org/10.17632/mm7yr6t7pp.1 | 제약 입력, 실제 OEM 또는 차량 이력 아님 |
| D11 | 2.5 MB, 31,352행 규모, 120대 | 공개 record, 데이터 license not found: https://doi.org/10.5281/zenodo.19052657 | 계획시간과 실제시간 구분, 좌표/날짜 가명화 |
| D12 | 5.7GB v1, 9.7GB 후속, 원 논문 54대 | 공개 record, 데이터/코드 license not found: https://zenodo.org/records/7599687 ; https://zenodo.org/records/16411298 | 신호 결측, 주행 상태 ≠ 전체 근무, fleet/version 차이 |

추천 조달 순서 [제안]: D01·D04·D02를 먼저 확보(정책/보완성/원장 단위시험), 이후 D05·D06의 해 checker 및 exact offline oracle, D08의 정보 공개 controller, 마지막에 D09~D12의 외부 입력 현실성 시험. 라이선스 미확인 자료는 링크·메타데이터만 연구 원장에 등록하고 허가 확인 전 제품 포함/재배포 금지. CC BY-NC 자료는 특히 제품과 분리된 연구 환경에서만 허용되는지 확인한다.

우리 사례의 실질적인 성능 범위(정지 비용 감소율·OTIF 개선폭·트럭 이용률·계산시간·PMW 목표값): 위 벤치마크로부터 **not found**. 문헌의 queue cost·VRP 거리·IRP BKS·합성 ALFP 결과를 장부 비용 개선률로 환산하지 않는다.

## 9. (e) 외부 benchmark와 내부 판을 결합한 재현·반증 시험 계약

이 절의 시험 값과 순서는 실제로 수행한 결과가 아닌 제안이다. 기존 일반론 보고서의 P0~P4와 T0~T2를 유지하면서 새로운 외부 oracle을 추가한다. 정책 코드·TAKT CLI·기준판 원시 로그는 이번 조사에서 접근하여 실행하지 않았다: not found. 명령을 추정해 쓰지 않는다.

### 9.1 연구 자원 고정과 원천 추적

각 source마다 다음 최소 manifest를 남긴다(제안).

    source_id, title, authors, year, venue, source_url
    access_date, version, release_or_commit, artifact_path
    raw_sha256, advertised_checksum, byte_count, data_license
    code_license, terms_url, redistribution_status
    schema_version, units, transform_git_sha, transformed_sha256
    train_or_holdout, provenance, defects, expected_infeasible_ids
    expected_result_type, run_command, config_hash, rng_stream_ids

not found를 빈 문자열이나 permissive license로 대체하지 않는다. 외부 파일에서 파생된 테스트 입력의 계보와 권리 조건을 유지한다. 공개 논문의 그림과 실제 데이터는 구별한다. 모든 시험의 code/engine commit과 input hash, 그리고 실패/중단·실행시간까지 저장한다.

### 9.2 Gate A: 동기화·공유 서버 반례

A1. HyperPaddle를 두 구현(원 패키지, 우리 독립 구현)으로 비교한다. incidence 및 \(\lambda\)를 고정하고, \(\alpha=0.05,0.3,0.5,0.8\) (제안한 stress points; 경계값은 논문에 따름), \(H=10^4,10^5,10^6\) arrivals 및 필요시 \(10^7\) arrivals의 여러 horizon을 사용한다. RNG는 입력 타입 배열과 정책 tie RNG로 나눈다. 외부 패키지가 입력 배열 주입을 지원하지 않는 버전이면 adapter의 동일 스트림 지원부터 구현·검증한다. same-seed만으로 paired라고 하지 않는다.

비교 arm: greedy longest 및 실제 virtual-queue 정책(원문 정의를 그대로); 프로젝트에서 greedy joint-BOM을 변형하면 별도 arm. 모든 시점에 \(Q(0)+N-AM=Q(t)\), \(Q_i(t)\ge0\), 가능한 매칭만 실제 소비, 실제와 virtual queue 구분을 assert한다. 종료 cap 도달은 right censoring/실패 이벤트로 기록하고 포함한다.

\[
g_H=\frac{\|Q(H)-Q(0)\|_1}{H},\qquad
r_H=\frac{\|N(H)-AM(H)\|_1}{H},\qquad
\widehat\mu_e=M_e(H)/H.
\]

노름은 고객 수, H는 도착 사건 수로 정규화한 길이이다. 연속 시간 비교라면 분모를 실현된 경과 시간으로 바꾼다. 부하 여유가 있는 경우 \(g_H\)만 작다고 강한 안정성이라고 부르지 않는다. 시간평균 큐, 증가 slope, cap 도달율 및 \(\widehat\mu\)도 비교한다. 이론상 가능한 구간에서 virtual 정책의 수지·가용성 invariant 위반, greedy 실패 영역을 안정적으로 처리한다고 가정하는 구현, 조기 중단 누락은 반증 대상이다. 유한 반복의 작은 큐는 정리의 독립 증명이 아니다. 출처: https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html ; https://balouf.github.io/stochastic_matching/companion/simulations.html ; https://arxiv.org/abs/2607.18935

A2. QGym CrissCross 및 reentrant L=2와 3을 개발 체크로 삼고 L=5 이상의 원본 환경을 미조정 hold-out으로 둔다. MW/MP/cμ를 각각 정확한 수식 및 서버 가용 제약으로 구현한다. 일정한 초기 상태와 짧은 결정 trace를 두 구현에 제공해 각 candidate pressure와 tie의 선택 결과를 비교한다. 둘째 단계에서 원래 논문 horizon/config를 확인한 뒤 100개 trajectories 등 동일한 설정을 재실행한다. 논문과 README 불일치의 원인이 밝혀지기 전에는 두 숫자 중 유리한 것을 선택하지 않는다. 성능 재현이 실패하면 환경 매핑·단위·시드·평균분모를 먼저 점검한다. 출처: https://arxiv.org/html/2410.06170v1 ; https://github.com/namkoong-lab/QGym

A3. **새 공유 BOM fixture** (본 보고서의 합성 입력): 제품 r은 2X+1Y, s는 2X+1Z, 재고 X=2,Y=1,Z=1, 수요 각각 1배치. 두 라인이 유휴여도 r과 s의 개별 완결 수 합은 2이나 실제 동시 시작 가능한 최대 배치 수는 1. X 2개가 추가 도착하면 2. 두 차량이 동일 출발지의 잔여 X 2개를 동시에 약속하는 후보가 있으면 공동 선택이 이를 차단해야 한다. 출발지·운송 중·도착지의 X 수지를 구분하고, 하나의 도크와 겹치는 하역 시간을 가진 후보도 추가한다.

후보가 적은 이 시험은 모든 실행 가능 \(x\)와 정수 \(y\)를 전수 열거하여 최적 pressure와 생산 시작 수를 확인한다.

\[
\sum_a l_{api}x_a\le I_{pi}^{free},\quad
\sum_{a\text{ occupying }v,k}x_a\le1,\quad
\sum_{a\text{ occupying }d,k}x_a\le m_d(k).
\]

\(l_{api}\): 확약 출고량(개), \(v\): 차량, \(k\): 예약 슬롯, \(d\): 도크, \(m_d(k)\): 가용 도크 수. 후보의 ETA를 과거 결정에서 알 수 있는 예측값으로 설정하고 실제 입고 이벤트 전에는 소비를 허용하지 않는다. 이 합성 시험은 solver의 정확성을 검증하며 실제 공장 비용 효과를 주장하지 않는다. 이 fixture의 외부 설계 동기: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html ; https://arxiv.org/abs/2607.18935 ; https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/

### 9.3 Gate B: 원장·경로 oracle 및 온라인 정보 감사

B1. Stockpyl 네 기간 예제를 각 event 순서까지 일치시킨 adapter로 실행한다. BOM 예는 실행 코드에서 계수 5,3을 확인한 독립 fixture와 prose 5,2를 별도 잘못된 입력 negative control로 둔다. 원장과 backlog를 분리한다. 같은 입출고 trace에 대한 보존식과 재고가 정확히 맞지 않으면 이후 경제성 시험은 무효다. 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html

B2. DIMACS 원본 checker로 feasible/BKS 비용을 재계산하고, 두 known infeasible 사례를 정확하게 격리한다. 소형 IRP는 독립 열거·정수 계획으로 확인하며 차이 지표는 다음과 같다.

\[
gap_{ref}=(C_{alg}-C_{ref})/C_{ref}\times100\%,\quad C_{ref}>0.
\]

비용 \(C_{ref}\)가 proven optimum인지 BKS인지 구분한다. BKS보다 낮더라도 checker를 통과하기 전에는 개선으로 선언하지 않는다. 원래 파일의 raw distance/rounding·capacity 규칙을 유지한다. Coelho–Laporte에서 다품목 동시 적재를 추가한다. 개발용 1·3품목/1·3대 차량과 분리된 5품목·5대·7기간의 원본 조합을 held-out 후보로 쓰되, 실제 파일 헤더를 먼저 검증한다. 같은 생성 가족을 무작위 행 분할하여 중복 학습시키지 않는다. 출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/

B3. EURO-NeurIPS controller 구조를 차용해 미래 이벤트 접근을 차단한다. 동일 공개 입력 prefix지만 미래 수요·운행시간만 다른 두 trace에서 deterministic policy의 현재 행동과 observation hash가 동일해야 한다(동일 policy RNG 조건). 다르면 정보 누출 또는 잘못된 상태 계산이다. offline solver의 완전 미래 해는 bound 역할로만 둔다. 출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart

### 9.4 Gate C: 공개 자료의 외부 입력 전이 시험

[제안] 원 데이터 문제의 목적함수를 먼저 그대로 검증하고 이후 별도 변환판을 만든다. 아래 변환판은 synthetic hybrid이며 원본 자료의 실제 관측이라는 이름을 붙이지 않는다.

| 자료 | 변환판에서 유지할 정보 | 우리가 합성하는 정보 | hold-out |
|---|---|---|---|
| ALFP | station/part/family 및 공급 빈도·거리·비용 범위 | 시간별 발행 작지, BOM 동시 부족, truck constraint | 입력 구조별 분리된 instance |
| TABLETS | 생산단계·자원·재료 관계 | 자동차 제품 및 물류망 | 별도 익명 사례 |
| DT-DISPO | 계획 거리/시간창/일별 차량 작업량 | release rule(원본에 없는 경우), BOM, 정지비 | 1개 fleet 전부 |
| DT-CARGO | speed·track duration·거리 분포 | 운전자의 실제 duty, 도크 대기, 공장 주문, 비용 | 별도 fleet 전체 |

자료 원천: https://doi.org/10.17632/tjfdttxvd5.1 ; https://doi.org/10.17632/mm7yr6t7pp.1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/

train 쪽의 분포에서 parameter fitting을 마친 뒤 held-out에서는 원자료→시뮬레이터 변환 규칙을 고정한다. 원자료가 갖지 않는 조립 관계나 비용을 합성했다는 표시를 결과 표마다 유지한다. 실제 data license 확인 전 변환 데이터 재배포 금지. 예측 오차를 관측된 시간/거리 분포에 대해 측정할 수 있지만, 관측되지 않은 정지 비용의 오차는 not found로 남긴다.

### 9.5 Gate D: 실제 TAKT 비교, 기준판과 봉인판

기존 보고서의 P0(현행 tour bundle + replenishment ranking), P1(raw differential), P2(perturbed target-stock), P3(joint assembly-aware pressure), P4(do-vs-hold ledger)를 유지한다. A~C는 각각의 핵심 구현 성질을 검증하는 사전 시험이며 실제 P3/P4 채택 근거를 대신하지 못한다.

| 구분 | 제안 |
|---|---|
| 기준 팔 | 기존 봉인 P0, 같은 candidate generator를 쓰는 P1/P2. P3/P4 변경 사항과 fallback 분리 |
| 개발 | 기존 제안의 Leipzig seed 1001~1015, QGym 소형 및 외부 train fixture만 이용 |
| 봉인 | Leipzig seed 2001~2030, 구조 hold-out Hyundai Asan seed 3001~3030(기존 제안 유지) |
| 외부 추가 hold-out | D06 미사용 품목/차량 조합, D11/D12 독립 fleet, 별도 ALFP instance |
| 비교 조건 | 30초, 24,780틱 등 판별 계약 고정, 초기 상태 동일, 외생 이벤트 스트림 키 고정, 동일 법규/비용, 후보 평가 시간 및 fallback 공개 |

seed 번호 및 표본수는 프로젝트 소유자가 승인한 실제 계약이 아니라 이전 보고서의 제안이다. 필요한 표본수는 개발 짝의 분산과 효과 크기로 산정한다. 실제 계약 수치 not found. 개발에서 한 정책 및 설정을 고르고 봉인에서 수정하지 않는다. 장기 안정성 시험은 반복 가능한 정상 외생 수요를 사용해 별도 horizon을 설정하며, 8.6일 수익성과 구분한다. 근거: 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q133/webgpt.md ; Glasserman, Yao (1992), Management Science 38(6), 884–908, 공통 난수 원칙 https://doi.org/10.1287/mnsc.38.6.884

### 9.6 총비용과 종료 효과: 공개 benchmark 성능을 옮기지 말아야 하는 이유

아래는 제공된 내부 장부 계약에서 도출한 제안이며 외부 dataset의 비용 정의가 아니다. q_o(작지 원수량, 개), k_o(비용/(개·tick)), r_o(발행 tick), d_o(기한 tick), C_o(완료 tick, 미완료는 \(\infty\)), T(봉인 종료 tick).

\[
C_{late}^{old}(T)=\sum_{o:C_o\le T}k_oq_o[C_o-d_o]_+,
\]

\[
C_{late}^{accrued}(T)=\sum_{o:r_o\le T}k_oq_o[\min(C_o,T)-\max(d_o,r_o)]_+.
\]

정상적으로 \(r_o\le d_o\)인 입력에서는 두 번째 식의 max가 d_o가 된다. 미완료 지각 비용의 종료 보정을 기존 장부와 나란히 기록한다. 잔여수량 과금 방식으로 몰래 바꾸지 않는다. 실제 engine의 tick inclusivity 및 원장 중복 과금 여부는 단위시험한다.

\[
C_{idle}(T)=\sum_{t<T}\sum_p\kappa_p(t)1_{\{\text{수요가 있고 BOM 부족으로 정지}\}},
\quad
OTIF=\frac{\#\{o:0\le d_o\le T,\ C_o\le d_o\}}{\#\{o:0\le d_o\le T\}}.
\]

\(\kappa_p(t)\)는 비용/tick. 기존 정지 판정기의 라인 가용·자재 미충족 경계를 유지한다. OTIF는 내부 작지 기준이며 분모가 0이면 N/A, 미완료는 분자에서 제외한다. 공개 IRP에서의 hard no-stockout, QGym의 시간평균 큐 비용, VRP 거리 등과 같지 않다. 외부 자원의 정의: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://arxiv.org/html/2410.06170v1 ; https://ortec.github.io/euro-neurips-vrp-2022/

짝 s의 수정 총비용 비교 \(D_s=(C^{new}_s-C^{base}_s)/C^{base}_s\) (기준 비용 양수), \(O_s=OTIF^{new}_s-OTIF^{base}_s\), \(n\)은 짝 수.

\[
\bar D=n^{-1}\sum_s D_s,\quad
s_D^2=(n-1)^{-1}\sum_s(D_s-\bar D)^2,\quad
CI_{95}=\bar D\pm t_{0.975,n-1}s_D/\sqrt n .
\]

OTIF는 같은 계산을 하고 percentage point로 표시한다. 표본의 정규근사 가정이 문제가 되면 개발에서 paired bootstrap 등 대안을 고정한다. \(\mathrm{Var}(X-Y)=\mathrm{Var}(X)+\mathrm{Var}(Y)-2\mathrm{Cov}(X,Y)\); 동일 seed가 같은 외생 도착·지연을 보장하지 않으므로 사건 키 및 order manifest hash를 확인한다. 원천: https://doi.org/10.1287/mnsc.38.6.884 ; 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q133/webgpt.md

### 9.7 이 방법을 무효화할 결과

| 관찰 | 판정 |
|---|---|
| D01 수지·매칭 invariant 실패, cap 중단을 성공으로 처리 | 구현/실험기 무효 |
| D01에서 greedy의 알려진 실패를 처리한 것으로 잘못 보고, 또는 정책 내부 RNG가 달라 도착 배열까지 달라진 시험 | 안정성 주장/paired 비교 무효 |
| QGym의 동일 명시적 상태와 feasible set에서 점수의 계산값이 원 정의와 불일치 | MW/MP 구현 오류 |
| QGym의 출판 수치와 README 불일치를 버전·설정 검증 없이 임의 선택 | 재현 성능 주장 보류 |
| Stockpyl과 맞춘 사건 순서에서 재고 수지 불일치 또는 암묵 BOM 적용으로 잘못된 배치 가능 | 재고 adapter/원장 무효 |
| 소형 공동 BOM fixture의 공동 생산 수가 2를 잘못 허용하거나 재고 예약 이중 소비 | 조립 완결/차량 공동선택 무효 |
| IRP checker 실패, rounding으로 의도치 않은 제약 변경, known infeasible을 알고리즘 오류로 합산 | 경로·검증 adapter 무효 |
| 동일 관측 prefix와 policy RNG인데 미래에 따라 현재 행동이 달라짐 | 온라인 평가 무효 |
| 원자료 라이선스 not found인데 상업 이용 허용으로 표시, 실제 OEM이 아닌 합성자료를 실제라고 표시 | 증거·권리 판정 무효 |
| held-out에서 프로젝트 승인 비용·정시율 마진을 만족하지 못하거나 새 법규 위반·blocked order 증가 | 정책 채택 불가 또는 계약에 따른 재시험 |
| 종료 보정 장부에서만 나빠지고 원장부의 개선이 미완료 주문 증가에 의존 | 경제성 주장 보류 |
| paired CI가 개선·악화 판정을 모두 지지하지 못함 | 불충분한 증거; 성공으로 처리하지 않음 |

마지막 두 경제 조건에서 실제 허용 마진은 not found. 예를 들어 승인 마진 \(m_C,m_O\)가 주어지면 \(U_{95}(\bar D)\le m_C,\ L_{95}(\bar O)\ge-m_O\) 및 hard constraints 위반 0을 사전 계약으로 지정할 수 있다. 이는 제안이지 외부 논문의 보편적인 임계치가 아니다. 각 hold-out 판의 실패를 여러 판 전체 평균으로 숨기지 않는다.

## 10. 조사 한계 및 다음 결정

- 실제 데이터, 소스 및 solver를 내려받아 실행한 것이 아니라 웹에서 논문·원문 HTML·저자 companion·공식 대회·저장소와 데이터 메타데이터를 확인한 문헌/재현 자원 조사다. 직접 실행 결과 및 실제 checksum 검증: not found. 일부 PDF 화면 요청, Zenodo의 세부 라이선스 조회(429), 저자 페이지의 첨부 다운로드 및 일부 원문(403/cache miss)이 실패했다. 접근 실패와 공개자료 부존재는 구별했다.
- 기존 일반론의 SNC, Dai–Lin, Bramson, PMW 및 BPLS를 반복하지 않았다. BPLS와 일치하는 원본 실행 코드/실제 화물 로그 및 비교 대상 자동차 OEM의 재현 패키지는 이번 시각에서도 not found.
- 공개 코드는 실행 환경 및 버전을 고정하기 전에는 재현 합격을 선언하지 않았다. QGym, Stockpyl, DIMACS에서 발견한 문서 불일치·infeasible 사례를 수정하여 숨기지 않았다.
- DT-DISPO/DT-CARGO의 전체적인 이동 규모는 참고할 수 있으나 자료 가명화와 운영 모형 차이 때문에 우리 보드의 실제 공장 위치·운행 규제·비용률을 추정하지 않았다. 데이터 및 코드 라이선스를 미확인인 경우 not found로 유지했다.
- 외부 자료의 고유 규모, 논문에서의 비교 사례 수, 파일 수·용량을 구별했다. 공개 검색에서 알 수 없는 수치는 추정하지 않았다. 논문 저자·연도·venue 및 URL이 확인된 경우 적었고 심사 여부 등 불명확한 것은 표시했다.
- 이 보고서는 새로운 정책의 안정성 증명이나 경제성 실험 결과가 아니다. 각 수식 중 TAKT용 변환과 시험 수치, hold-out split, 불합격 규칙은 명시한 설계안이다. 특히 장기 안정성에서의 매칭 대기와 유한 기간 내 조립 라인 정지의 비용을 같은 지표로 해석하지 않았다.
- 실행 우선순위: D01의 부정 사례와 D04의 재고 원장을 먼저 고정하고, D02의 정책 점수 구현을 교차 검증한 뒤 D05/D06 및 D08의 실행 가능/정보 계약을 적용한다. 그 다음에 외부 입력 D09~D12의 권리를 확인하여 도입한다. 외부 입력 데이터가 없어도 내부 봉인판의 정책 검증은 별도로 해야 한다.

## 11. 최종 권고: 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 우리 사례에서 바꿀 것 | 지지하는 원문·데이터·코드 URL |
|---|---|
| 이론 반례만 읽지 말고 7×7 하이퍼그래프를 독립 실행하고 cap/RNG까지 검증 | https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html ; https://balouf.github.io/stochastic_matching/companion/simulations.html |
| MW/MP 정책명을 믿지 말고 QGym의 수식·결정 trace 및 논문/README 불일치를 검산 | https://arxiv.org/html/2410.06170v1 ; https://github.com/namkoong-lab/QGym |
| 재고/BOM 원장 교차검증에 Stockpyl을 쓰되 event ordering과 암묵 BOM을 고정 | https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html |
| 공동 차량 적재 및 경로 제약을 원본 IRP checker와 다품목 instance로 확인 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ |
| 상류 생산과 하류 배송의 연결 효과는 2E 공개 instance로 별도 시험 | https://www.leandro-coelho.com/two-echelon-production-routing-problem/ |
| 정책에 미래 정보가 노출되지 않는 controller를 만들고 offline oracle을 분리; 대회 인스턴스 비상업 제한 준수 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ |
| 조립공급·생산구조 외부 입력을 확보하되 실제 동적 OEM 로그로 오인하지 않음 | https://doi.org/10.17632/tjfdttxvd5.1 ; https://doi.org/10.17632/mm7yr6t7pp.1 |
| 독일 실운송 자료로 계획시간·거리·속도 분포를 점검하고 별도 fleet held-out; 가명화·license 점검 | https://doi.org/10.5281/zenodo.19052657 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://zenodo.org/records/7599687 ; https://github.com/TUMFTM/dt-cargo |
| 외부 검증 합격 후에도 보정 장부와 공통 외생 스트림으로 Leipzig/Asan 봉인판에서 재판정 | https://doi.org/10.1287/mnsc.38.6.884 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q133/webgpt.md |
