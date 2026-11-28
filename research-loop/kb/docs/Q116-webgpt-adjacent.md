---
id: Q116-webgpt-adjacent
question_id: Q116
domain: logistics
source: webgpt-adjacent
title: 부품 보완성이 있는 동적 배차의 근사 동적계획 — 결정 뒤 상태와 가치 함수
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q116 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q116 연구보고서 — 상보적 자원에 대한 동적 배차 ADP: 이웃 분야와 2021–2026년의 진전

- 조사일: 2026-11-29
- 범위: 생산·재고계획, 전력계통의 확률계획, 제어공학, 다중 에이전트 학습, 컴퓨팅 자원 스케줄링, 조합경매, 결정 중심 학습 및 통계적 검증. 자동차 배차 일반론을 다시 조사하는 것이 아니라, 이 분야들이 상보적 자원·공유 제약·미래 가치의 문제를 다루는 방법을 TAKT에 연결한다.
- 선행 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob SHA 0688da0921b85ff0d2560fc264de168c5f9b6065). 이미 고전 차량 ADP, PDS Bellman 식, ATO, 재고경로, BOM 결합 특징, 누적 지각 교정 및 A0–A3 시험을 다루므로, 이들을 전제하고 새로운 문헌과 추가 반증 방법에 집중한다.
- 근거 구분: **확립** = 명시된 가정 아래의 정의·정리 또는 대수적 도출, **보고됨** = 저자가 수행한 계산·사례 실험, **프리프린트** = 정식 심사 출판 여부를 확인하지 못한 연구, **제안** = 우리 시스템을 위한 아직 검증되지 않은 설계, **not found** = 조사 범위에서 직접 확인하지 못한 정보.
- 조사 방법: 일반 웹 검색으로 원저자 논문·출판사·학술대회 원문 페이지·공개 저장소·공식 기술 문서를 조사했다. 일부는 공개 초록/검색에 노출된 원문에 한정되었다. 특히 2026년 프리프린트는 버전별 숫자를 구분한다. 체계적 문헌고찰의 전수성, 논문 코드 재실행, TAKT 자체 실측은 주장하지 않는다. 외부 논문에서 가져온 성과율은 우리 판의 개선율이 아니다.

## 0. 요약: 이웃 분야를 보면 무엇을 바꾸어야 하는가

**권고는 학습 모델이 트럭마다 숫자를 주고 가장 높은 순서로 보내는 형태에서, 공장·BOM·공유 자원의 공동 상태를 평가하는 모델과 실행 가능한 묶음 최적화기를 결합하는 형태로 옮기는 것이다. 단, 강한 비학습 대조군을 먼저 만들어야 한다.**

이번 조사에서 특히 유용한 새로운 자료는 2025년 ASML 생산·재고계획 연구 챌린지이다. 자동차는 아니지만 일반형 다단계 BOM, 조립에 필요한 모든 부품, 공유 생산능력, 비정상 상관 수요, 결정과 외생 사건의 분리, 짝지은 평가까지 포함한다. 데이터는 ASML의 실제 업무를 동기로 만든 익명화 모형이며 실물 트럭의 경로·도크·휴식 문제는 없다. 공개 챌린지 설명: https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML .

2026년의 후속 연구 두 건은 같은 방향을 서로 다른 방식으로 지지한다. van Dijck 등은 예측에 따라 움직이는 구조화된 재고 목표와 공동 자원 배분이라는 비교적 간단한 정책을 보고했고, Helm 등은 학습 정책의 실행 가능 집합 투영을 연구했다. 양쪽 모두 유망하지만 프리프린트이고 TAKT와 동일한 목적함수를 쓰지 않는다. 첫 연구: https://doi.org/10.2139/ssrn.6735067 ; 둘째 연구: https://arxiv.org/abs/2608.02343 .

| 이번에 추가하는 관점 | 이미 있는 일반 조사에 대한 증분 | 판단 |
|---|---|---|
| 생산계획·전력계통 SDDP | VFA를 공동 상태에 대한 최적화 절단면으로 구축하여 하계를 얻는 방법 | 소형/완화 모형부터 채택 검토. https://doi.org/10.1287/ijoc.2022.1215 ; https://doi.org/10.1007/s10107-022-01875-8 |
| 대규모 컴퓨팅·조합경매 | 자원별 점수뿐 아니라 구성(configuration)·묶음(package) 자체를 선택 대상으로 하는 방법 | 후보 생성과 묶음 선택의 독립 검증. https://doi.org/10.1145/3600006.3613175 ; https://doi.org/10.1287/mnsc.2022.4465 |
| 다중 에이전트 ML | 지역 가치의 단순 합/단조 혼합에 내재하는 표현 한계와 협조 그래프 | 중앙 배차에서 굳이 독립 실행 제약을 둘 필요 없음. https://proceedings.neurips.cc/paper_files/paper/2022/hash/a48a6c9a03e87d6426b3f9bd18bbb86b-Abstract-Conference.html |
| 학습 기반 제어 | 짧은 예측 길이와 학습 말기 비용의 결합 | SLA와 말기 보정의 별도 검증. https://doi.org/10.1016/j.ifacol.2023.10.1320 |
| 결정 중심 학습 | 가치 RMSE가 아닌 후보 선택 후회값을 학습 및 평가 | 동일 후보의 회귀 vs 순위 학습 비교. https://doi.org/10.1287/mnsc.2020.3922 ; https://proceedings.mlr.press/v162/mandi22a.html |
| 통계·금융 최적화 | 완전정보 하계와 정보완화 듀얼, 학습 시드 변동까지 포함한 평가 | 비교 정책 자체의 한계와 최적성 격차를 분리. https://doi.org/10.1287/opre.2020.0464 ; https://agarwl.github.io/rliable/ |
| 2025–2026 ASML | 구조화된 공동 보충 정책과 실행 가능성을 보장하는 학습 정책의 대결, 공개 평가 프레임워크 | 외부 구조 검산의 첫 선택. https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML ; https://doi.org/10.2139/ssrn.6735067 ; https://arxiv.org/abs/2608.02343 |

**직접 근거의 공백:** 복수 자동차 부품공장-조립공장, 30초 틱, 유한 8.6일, 트럭·도크·운전규제 및 TAKT의 정지/지각 장부를 동일하게 구현하여 아래 방법을 비교한 2021–2026 공개 논문/데이터: **not found**. 최종 알고리즘 선택은 외부 자료가 아니라 사전등록한 내부 시험으로 판정한다.

## 1. (a) 다른 분야와 공통되는 의사결정의 정확한 정의

### 1.1 가치의 단위와 관측 경계

내부 프로젝트 설명(00-PROJECT-BRIEF.md, 2026-11-28, 공개 URL 없음)과 기존 Q116 보고서에 따르면 TAKT는 작업 지시(작지), 다단계 재료 흐름, 재사용되는 차량, 공유 적하역 자원 및 배치 시작 제약을 모사한다. Leipzig는 24,780틱 × 30초, 약 8.604일이다. 내부 잠정 수치와 외부 측정은 혼용하지 않는다. 기존 정의와 장부: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md .

(제안) 결정 단위를 **동일 결정 이벤트에서 실행 가능한 공동 운송계획**으로 정의한다. 배차기가 결정할 수 없는 생산 순서, 작지 납기, 실제 미래 교통, 숨겨진 난수는 행동 또는 관측에 포함시키지 않는다.

| 항목 | 정의와 단위 | 이웃 분야의 대응 개념 |
|---|---|---|
| \(\mathcal F_t\) | 틱 \(t\)에서 관측 가능한 정보의 집합: 현재 및 과거 재고, 공개 작지, BOM, 차량 가용·적재·예약, 도크, 알려진 생산 상태, 조건부 예측 | ASML의 재고·파이프라인·최근 수요 이력: https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML |
| \(x_{vr}\) | 차량 \(v\)가 합법적 후보 투어 \(r\)을 선택하는 이진 변수. 대기/보류 포함 | Sia의 작업-자원구성 배정: https://doi.org/10.1145/3600006.3613175 |
| \(X_t(S_t)\) | 모든 차량의 공동 실행 가능 행동 집합. 차량 중복, 재고·도크 중복, 법규 위반 금지 | 생산 물량의 공동 재료·생산능력 제약: https://arxiv.org/abs/2608.02343 |
| \(S_t^x\) | 확정적 예약·출발 효과만 적용한 사후결정 상태. 목적지의 실제 재고와 운송 중 물량을 구분 | 공개 ASML 프레임워크의 행동 적용 및 사건 적용 분리: 위 GitHub URL |
| \(W_{t+1}\) | 다음 결정 전 발생하는 실제 외생 정보. 조건부 분포를 사용할 수 있으나 실현값은 미래까지 비공개 | 확률계획의 정보 구조: https://doi.org/10.1287/ijoc.2022.1215 |
| \(\Delta Q_t(x;x_0)\) | 기준 행동 \(x_0\) 대비 전체 미래 기대 비용의 감소량, 비용단위/공동 결정 | 결정 중심 최적화의 비용 후회값: https://doi.org/10.1287/mnsc.2020.3922 |

기존의 PDS 정의를 보존하여

$$
S_t^x=f^x(S_t,x),\qquad S_{t'}=f^W(S_t^x,W_{t:t'}),\quad
Q^\pi_t(S_t,x)=c_t^d+\mathbb E[C_{t:t'}^W+V^\pi_{t'}(S_{t'})\mid S_t^x].
$$

\(t'\)는 다음 정책 호출 틱, \(c_t^d\)는 결정 순간 확정 비용, \(C^W_{t:t'}\)는 그 사이 실제 장부 증분, \(V^\pi\)는 같은 후속 정책 \(\pi\)의 미래 기대 비용이다. \(\Delta Q=Q^\pi_t(S_t,x_0)-Q^\pi_t(S_t,x)\)이고 양수가 유리하다. 할인하지 않는 유한기간 비교를 전제한다. 이 정의는 기존 보고서의 이벤트 기반 식을 유지한 것이며, 아래 연구들은 이 값을 어떻게 근사하고 행동을 고를지를 바꾼다.

### 1.2 이웃 분야가 닮은 정도와 닮지 않은 정도

| 분야 | 공동효과가 생기는 이유 | 직접 옮길 수 없는 것 |
|---|---|---|
| ASML 생산·재고 | 모든 조립 입력의 공동 확보, 공통 부품과 공유 생산능력 | 장기 기간별 생산량 결정은 이동시간·트럭 순회가 아님. https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML |
| 다단계 lot sizing | 미래 수요를 보며 재료·생산량 재계획 | 대체 부품과 동결 setup의 가정. https://doi.org/10.1287/ijoc.2022.1215 |
| Fork-join 대기행렬 | 여러 하위 작업 중 마지막 완료까지 기다림 | 저장 재고와 미래 소비·공유 트럭이 있는 다단계 네트워크 전체와 같지 않음. https://doi.org/10.1287/moor.2021.1171 |
| GPU 클러스터 | 작업은 GPU 수·유형·구성의 조합이 주는 성능으로 평가 | GPU는 재사용, 많은 작업은 탄력적 구성 변경 가능. 부품은 소비되며 BOM 요구량은 임의 축소 불가. https://doi.org/10.1145/3600006.3613175 |
| 주파수 경매 | 개별 면허보다 특정 면허 묶음의 결합 가치가 중요 | 전략적 입찰자, 지불액, 균형 이론은 중앙 통제 시뮬레이터의 비용 장부와 다름. https://doi.org/10.1287/mnsc.2022.4465 |
| 비선형 MPC | 현재 행동을 예측 비용과 말기 가치로 선택, 반복 재계산 | 연속 상태의 안정성/무한기간 정리를 정수·유한기간 생산 물류에 그대로 적용 불가. https://doi.org/10.1016/j.ifacol.2023.10.1320 |

## 2. (b) OR·전력·생산계획: 절단면으로 표현하는 공동 가치

### 2.1 확률적 이중 동적계획법(SDDP)의 구조

수력-화력의 전력계통 운영은 현재 물을 사용하면 지금의 화력 발전비를 절감하지만 미래 발전 여력이 감소하는 다단계 자원 배분 문제이다. SDDP.jl 공식 예제는 물 저장 상태 \(s_t\)와 수력 발전 \(g_h\), 유입 \(\omega_i\), 방류 \(u\)를 연결하는 다음 물 수지식을 사용한다.

$$s_{t+1}=s_t-g_h-u+\omega_i.$$

공식 예제에는 저수량 5–15단위, 초기 10단위, 3단계 순환과 할인 0.95가 쓰인다. 이는 알고리즘 설명용 설정이지 자동차 파라미터가 아니다. 원문 예제 및 실행 코드는 https://sddp.dev/latest/examples/Hydro_thermal/ 에 있다.

(확립, 볼록 재계획 가정) 비용 최소화에서 공동 사후 자원 벡터 \(z\)에 대한 미래 비용 함수 \(F(z)\)가 볼록이고 \(\pi_k\)가 \(z^k\)에서의 유효 부분기울기이면

$$
F(z)\ge F(z^k)+\pi_k^\top(z-z^k),
\qquad
\underline F_K(z)=\max_{k=1,\dots,K}\{\alpha_k+\pi_k^\top z\},
\quad
\alpha_k=F(z^k)-\pi_k^\top z^k .
$$

\(z\)는 재고(개), 운송/생산 파이프라인(개), 가용 자원(대 또는 자원-시간), 작지 부족량 등 완화 문제의 상태; \(\alpha_k\)와 \(F\)의 단위는 비용, \(\pi_{ki}\)는 비용/상태변수의 단위이다. 조건을 만족하는 선형 또는 볼록 후속 단계에서 자원 연결 제약의 쌍대해를 이용해 절단면(cut)을 생성할 수 있다. 정방향 표본 경로로 방문 상태를 찾고, 역방향에서 새로운 절단면을 추가한다. 유효한 절단면의 최대값은 하계가 되며 단순한 다변량 평균 회귀와 다르다.

SDDP의 일반화에 관한 원전: Shixuan Zhang, Xu Andy Sun (2022), *Mathematical Programming* 196, 935–985, “Stochastic dual dynamic programming for multistage stochastic mixed-integer nonlinear optimization”, https://doi.org/10.1007/s10107-022-01875-8 . 위 식은 볼록 부분기울기 항등식이며 해당 연구는 더 일반적인 절단면과 조건을 다룬다. SDDP 구현 설명: https://sddp.dev/ .

### 2.2 2022–2026년의 생산·재고계획 연구

- Simon Thevenin, Yossiri Adulyasak, Jean-François Cordeau (2022), *INFORMS Journal on Computing* 34(6), 3151–3169, “Stochastic Dual Dynamic Programming for Multiechelon Lot Sizing with Component Substitution”. 수요 불확실성을 반영하며 setup은 미리 동결하고 물량은 동적으로 조정하는 static–dynamic 모형이다. 강한 절단면, 선형 완화를 이용한 빠른 cut, progressive hedging과의 결합, 휴리스틱을 비교했다. 최대 10단계 × 단계별 20시나리오(경로 20^10)를 다루며 휴리스틱 재계획이 1초 미만이라고 보고한다. https://doi.org/10.1287/ijoc.2022.1215 . 공개 코드와 인스턴스: https://github.com/Simon-Thevenin/IJOC_SDDP_for_Multi-Echelon_Lot-Sizing_with_Component_Substitution .
- Zhang & Sun (2022)은 특정 혼합정수 비선형 다단계 문제에 대해 고전적 SDDP보다 일반적인 전역 최적화와 반복 복잡도 결과를 제시했다. 예를 들어 \(T+1\)단계, \(d\)차원 상태, \(L\)-exact Lipschitz 정규화 조건, 루트 \(\varepsilon\)-최적 해에 대한 결정론적 샘플링 알고리즘의 반복 상계 차수는 \(O((2LT/\varepsilon)^d)\)이다. 이는 보편적인 계산시간 보장과 다르며 상태 차원 증가가 여전히 문제임을 보여 준다. https://doi.org/10.1007/s10107-022-01875-8 .
- Kefei Liu, Liping Zhou, Zhibin Jiang (2026; 온라인 2025-11-05), *International Journal of Production Research* 64(7), 2683–2711, “Multi-period stochastic optimisation of the integrated production-inventory-distribution problem”. 음료 제조 사례 기반 공장-DC-소매점 모형에서 생산·재고·운송·백로그 비용을 함께 최소화하고 SDDP를 두 기준법 및 완전정보 하계와 비교하였다. 새 정보에 반응하는 계산시간을 1초 이내라고 보고한다. 출판사 공개 초록: https://doi.org/10.1080/00207543.2025.2581858 . 논문이 명시하는 데이터: https://zenodo.org/records/15743005 . 비용 개선율의 원문 표 및 세부 하드웨어: **not found**(본문 페이지 재열기 실패).

### 2.3 TAKT로 전이: 전체 엔진 대체가 아닌 제한된 완화 정책

(제안) 먼저 운송로 후보 \(r\), 시각 버킷 \(h\), 생산 가능한 품목, 공유 능력 등의 선형 완화 모형을 구축한다. 공장 \(p\), 품목 \(i\), 기간 \(h\)에 대해 재고 흐름을 다음과 같이 쓴다.

$$
I_{pi,h+1}=I_{pih}+A_{pih}(x)+P_{pih}-C_{pih}-D_{pih}(x).
$$

\(I\)는 현재 물리 재고, \(A\)는 해당 기간의 실제 입고, \(P\)는 생산 완료, \(C\)는 BOM 소비, \(D\)는 출고로 모두 수량 단위이다. 예정 도착을 현재 물리 재고에 넣지 않으며 운송 중 상태는 별도 연결한다. 각 공장/라인의 생산량에 BOM 및 능력 제약을 둔다. 보류/대기, 파이프라인, 법규, 도크를 완화 모형에서 생략한 경우에는 어떤 방향으로 feasible set이 변했는지 기록한다.

온라인 선택은 예를 들어

$$
\min_{x,\eta}\ c^d_t(x)+\widehat C_{\rm short}(S_t,x)+\eta,\quad
\eta\ge\alpha_k+\pi_k^\top z^x(S_t,x)\ \ \forall k,\quad x\in X_t(S_t)
$$

로 표현할 수 있다. \(\eta\)는 절단면의 최대값을 나타내는 비용 변수이며 \(\widehat C_{\rm short}\)는 결정비용과 중복하지 않는 짧은 구간의 비용이다. \(z^x\)가 선형이면 공동 투어 MILP에 붙이기 쉬운 형태이다. 절단면 학습 모형은 완화된 생산·운송 문제이고, 최종 행동은 반드시 원 엔진의 실행 가능 집합을 통과해야 한다.

여기서 중요한 차이:

1. 일반 SDDP의 LP 쌍대값은 정수형 배치의 실제 한계효과와 동일하지 않다. 예를 들어 부품이 한 개 부족해 정지 중인 라인은 한 단위 도착에서 비용이 불연속적으로 변할 수 있다. 연속화로 그 점프를 없앤 결과는 학습의 보조값 또는 하계 후보에 한정한다.
2. 완화 문제의 하계가 원 문제의 하계가 되려면 모든 원 행동을 완화 문제에서 허용하고, 각 경로의 완화 비용이 대응 원 비용을 초과하지 않는 등 올바른 완화가 필요하다. 제약만 일부 완화했다고 해서 임의의 집계 비용 함수까지 유효한 하계인 것은 아니다.
3. 공통 부품의 대체 가능성과 필수 부품 상보성은 반대 방향의 구조일 수 있다. Thevenin 등의 대체 허용은 우리 BOM에서 실제 허용된 대체재가 있을 때만 적용한다. 규정 없이 부품 A로 B를 대신할 수 있게 만들면 안 된다.
4. 10단계 생산계획의 1초 미만 재계획 성과를 24,780틱·이벤트 배차에 적용한 지연시간: **not found**. 시간 버킷 집계와 최대 예산을 별도 실험한다.

위의 제안은 Thevenin et al. https://doi.org/10.1287/ijoc.2022.1215 및 Zhang & Sun https://doi.org/10.1007/s10107-022-01875-8 의 방법을 참조한 것이며, 두 논문이 TAKT의 정확한 하계를 보장한다는 뜻이 아니다.

## 3. (a,b) 대기행렬과 조합경제학: 낱개 가치와 묶음 가치의 차이를 검증

### 3.1 Fork-join: 평균 ETA만 맞추면 실패할 수 있다

Dennis Schol, Maria Vlasiou, Bert Zwart (2022; 온라인 2021), *Mathematics of Operations Research* 47(2), 1335–1364, “Large Fork-Join Queues with Nearly Deterministic Arrival and Service Times”는 다수 서버에 분리된 작업이 합류하는 모형에서 최대 대기열에 관한 유체 극한을 연구했다. 거의 결정론적인 도착 및 서비스시간과 큰 서버 수 조건이 붙는다. https://doi.org/10.1287/moor.2021.1171 . 그 정량 극한식을 TAKT의 대기시간으로 가져오는 것은 부적절하나, 완료의 극값과 공동 지연을 직접 다루는 발상이 맞닿아 있다.

(확립, 단일 배치의 단순화된 조건에서 직접 도출) 다른 소비가 없고 부품별 최초 가용 시각 이후 재고가 유지될 때, 필수 부품 \(i\)의 가용 시각 \(T_i\)[틱], 배치 준비 시각 \(T_{\rm line}\)[틱]를 놓으면

$$
T_{\rm join}=\max(T_{\rm line},T_1,\dots,T_m).
$$

납기 또는 시작 마감 \(d\)[틱]까지 재료가 완성되는 사건은

$$
P(T_{\rm join}\le d\mid\mathcal F_t,x)=P\left(\bigcap_i\{T_i\le d\},T_{\rm line}\le d\mid\mathcal F_t,x\right).
$$

라인이 확실히 준비됐다는 조건에서 \(p_i=P(T_i\le d)\)라 하면 독립을 가정하지 않고

$$
\max\{0,\,\sum_{i=1}^m p_i-(m-1)\}\le P(\cap_i\{T_i\le d\})\le\min_i p_i .
$$

왼쪽은 여사건 합집합의 합 상계에서, 오른쪽은 교집합이 각 사건의 부분집합이라는 사실에서 도출된다. 독립일 때만 \(\prod_i p_i\)가 정확하다. 일반 TAKT의 경쟁 재고와 공유 라인에서는 단순 max를 실제 조립 시작으로 대체하지 않고 엔진에서 공동 가용 상태를 확인해야 한다. 위 수식은 fork-join 유사성을 설명하는 자체 도출이며, 해당 논문에서 같은 BOM 도착확률을 측정한 결과는 아니다.

**새로운 합성 반례 1: 동일한 개별 ETA 분포, 다른 최적 배차.** 단일 작지에 A+B가 마감 전에 모두 필요하고, 이를 충족하면 정지 비용 10을 회피한다고 하자. 두 트럭을 공동 발송하는 비용은 2, 보류의 비용은 10으로 정의한다. 실패한 배송의 종료 후 가치, 다른 작지, 보유비는 이 단위 테스트에서만 0으로 둔다. \(Y_i=1\)은 부품 \(i\)가 마감 전에 입고되는 사건이다.

| 시나리오 | \(P(Y_A=1)=P(Y_B=1)\) | \(P(Y_A=Y_B=1)\) | 공동 발송 기대 비용 \(2+10(1-P_{\rm both})\) | 최적 행동 |
|---|---:|---:|---:|---|
| 동조 지연: (0,0), (1,1) 각각 1/2 | 0.5 | 0.5 | 7 | 발송 |
| 독립: 네 상태 각각 1/4 | 0.5 | 0.25 | 9.5 | 발송 |
| 반대 지연: (0,1), (1,0) 각각 1/2 | 0.5 | 0 | 12 | 보류 |

발송을 하나만 하면 이 사례에서는 절감이 0이고 비용이 양수이므로 보류보다 불리하다. 위 수치는 문헌 측정값이 아니라 우리가 완전열거할 테스트 정의이다. 이 예에서 품목별 평균 ETA와 정시 도착 확률을 완벽히 예측하는 모델도 공동 확률을 구별하지 못하면 최적 행동을 틀린다. 실제 테스트에서는 세 확률 모형이 결정 당시 이미 알려져 있거나 과거 관측으로 식별 가능해야 한다. 미래의 어느 결과가 일어날지 정책에 알려주는 것이 아니다.

**새로운 합성 반례 2: 모든 1차·2차 주변분포가 같아도 3부품 공동가치가 다르다.** A+B+C를 필요로 하는 배치, 마감 충족 절감 20, 세 차량을 발송하는 합계 비용 3으로 정의한다. 두 분포에서 각각 다음 네 사건은 확률 1/4이다.

- 짝수 패리티: 000, 011, 101, 110. 세 부품 모두 제때 도착할 확률 0.
- 홀수 패리티: 111, 100, 010, 001. 세 부품 모두 제때 도착할 확률 1/4.

각 부품의 성공 확률은 두 모형에서 1/2, 각 두 부품의 공동 성공 확률은 1/4로 같다. 모든 쌍별 상관도 같다. 그런데 공동 발송 기대 비용은 각각 23과 18이고 보류 비용은 20이다. 최적 행동이 반대이다. 단지 쌍별 상관을 추가한다고 일반적인 다부품 확률 문제가 해결된다는 주장을 반증한다. 실제 모델에서 사용 가능한 BOM 공동시나리오, 조건부 공통 지연 요인, 직접 공동확률 예측 중 하나를 추가해 이 구분을 복원하는 것이 제안이다. 이 숫자들은 자체 생성된 정확 반례이며 외부 실측 URL은 없다. 조정된 국소 가치 함수 및 비선형 협조 그래프의 관련 문헌은 https://proceedings.neurips.cc/paper_files/paper/2022/hash/a48a6c9a03e87d6426b3f9bd18bbb86b-Abstract-Conference.html 이다.

### 3.2 조합경매에서의 노출 위험(exposure problem)

Martin Bichler, Paul Milgrom, Gregor Schwarz (2023; 온라인 2022), *Management Science* 69(4), 2217–2238, “Taming the Communication and Computation Complexity of Combinatorial Auctions: The FUEL Bid Language”. 여러 면허의 결합 선호 때문에 부분 묶음만 낙찰되면 가치보다 비용이 커지는 문제가 발생한다. 저자들은 가능한 패키지를 모두 열거하는 XOR 입찰 언어와 비교하여 압축된 FUEL 입찰 표현과 정수 최적화를 연구했다. 현실적 대규모 인스턴스에서 평균 30분 미만으로 승자결정 문제를 푼다고 보고했으며, 열거형 XOR과 개별 동시 시계경매의 한계를 비교했다. https://doi.org/10.1287/mnsc.2022.4465 ; 저자의 대학 공개 설명 https://gsbpreserve.stanford.edu/view/58239 .

우리 문제에서 입찰 가격이나 진짜 시장을 만드는 것은 권하지 않는다. 대신 조립 요구 묶음을 압축하여 표현하고, 동일한 차량 또는 재고를 두 묶음에 이중 배정하지 않는 중앙 선택기를 설계한다.

(제안: 단순 package set-packing의 표현) 묶음 \(b\in\mathcal B_t\)는 동일 마감 또는 연계 공장에 필요한 복수 투어를 포함하는 하나의 후보 구성이다. 선택 \(y_b\in\{0,1\}\), 자원 \(r\)에 대한 점유량 \(a_{rb}\), 가용량 \(u_r\), 해당 묶음의 추정 순절감 \(\widehat w_b\)[비용]에 대해

$$
\max_{y}\ \sum_b\widehat w_b y_b,\qquad
\sum_b a_{rb}y_b\le u_r\quad(\forall r).
$$

예를 들어 트럭 \(r\)의 \(u_r=1\)이며, 공장·품목별 출고 가능 재고의 \(u_r\)는 수량이고, 도크 슬롯의 \(u_r\)는 허용 동시 점유량이다. 같은 차량을 사용하는 패키지는 양립하지 않는다. 한 조립 배치의 정지 회피가 두 묶음에 중복 귀속되는 경우, \(\sum_b w_b y_b\) 자체가 부정확하므로 공유 BOM 사건을 한 번만 계산하는 결합 목적이나 전체 PDS의 재평가가 필요하다.

압축 후보 구성은 다음처럼 시행한다. 현재/계획 공급으로 부족한 BOM 그룹을 찾고, 해당 마감까지 완성할 수 있는 합법 투어 조합을 생성한다. 동시에 단일 투어, 보류, 기존 운송 확정 계획도 포함하여 비교한다. 묶음 생성 수, 최대 크기, 가지치기 전후 최적 행동 유실률을 기록한다. 개별 운송의 순편익이 0 이하라는 이유만으로 묶음에서 없애지 않는다.

FUEL 자체는 주파수 면허 입찰에 특화된 표현이며, 그 정리와 30분이라는 계산시간은 자동차 온라인 배차의 직접적 성능 근거가 아니다. **not found**: TAKT용 압축 package 언어의 최적 크기 및 검색 상계. 위 설계는 https://doi.org/10.1287/mnsc.2022.4465 에서 얻은 표현상의 교훈이다.

## 4. (b) 컴퓨팅과 다중 에이전트 ML: 함께 선택하는 가치함수

### 4.1 GPU의 개별 가용량이 아니라 실행 가능한 작업 구성

Suhas Jayaram Subramanya, Daiyaan Arfeen, Shouxu Lin, Aurick Qiao, Zhihao Jia, Gregory R. Ganger (2023), SOSP ’23, pp. 642–657, “Sia: Heterogeneity-aware, goodput-optimized ML-cluster scheduling”. 작업에 GPU 유형과 개수의 조합을 배정하고, 작업의 유효 처리량 추정 모델을 이용하여 서로 다른 구성을 선택한다. 44–64 GPU와 세 가지 GPU 유형을 가진 클러스터, 세 실제 환경 유래 워크로드에서 평균 작업 완료시간 30–93%, 99백분위 완료시간 및 makespan 28–95%, GPU 사용시간 12–55% 감소를 보고했다. 2,000 GPU 이상 규모에 대한 확장 실험도 있다. https://doi.org/10.1145/3600006.3613175 .

동일한 원리를 자동차 물류에 가져오면, 한 차량 운송의 단위 가치는 차량 자체에 내재한 것이 아니라 그것을 포함하는 생산 가능 구성에 의존한다. (제안) 후보 생성기에서 부품 A만, 부품 B만, 둘 다 도착시키는 구성, 또는 기존 파이프라인이 이미 B를 제공하는 구성의 조건부 미래 비용을 모두 평가한다. 이 구성은 부품들이 꼭 같은 트럭에 실려야 한다는 의미가 아니라 **공동 조립 조건을 만족하는 복수 운송 계획**이다.

Sia는 재사용 GPU의 탄력적 재구성, 처리량 및 완료시간을 다룬다. TAKT는 재료 소모, 수량 예약, 실제 도착·하역, 차량의 운행과 휴식, 작지 정시율까지 다룬다. Sia의 개선율을 예상 비용 감소율로 사용하면 안 된다. 그러나 공개 artifact에 시뮬레이터와 실제 클러스터 실험이 분리되어 있고, SOSP artifact 평가자들이 시뮬레이션의 주요 결과를 재현했다고 보고한 사실은 실험 자산 분리에 참고할 수 있다. https://github.com/siasosp23/artifacts ; https://sysartifacts.github.io/sosp2023/summaries/sia .

### 4.2 단조 혼합 및 지역별 최적화의 제한

Jianhao Wang, Zhizhou Ren, Terry Liu, Yang Yu, Chongjie Zhang (2021), ICLR, “QPLEX: Duplex Dueling Multi-Agent Q-Learning”. 중앙 학습·분산 실행에서 공동 최적 행동이 각 에이전트 지역 최적 행동과 일치하도록 하는 IGM(Individual-Global-Max) 클래스의 표현력을 연구했다. QPLEX의 완전성은 **IGM 클래스 내**에서의 결과이지 모든 비분리 공동 최적화나 공유 제약을 나타낸다는 뜻이 아니다. https://arxiv.org/abs/2008.01062 .

Yipeng Kang, Tonghan Wang, Qianlan Yang, Xiaoran Wu, Chongjie Zhang (2022), NeurIPS 35, “Non-Linear Coordination Graphs”는 에이전트별 가치와 쌍별 상호작용을 선형적으로 합하는 협조 그래프의 한계를 지적하고 비선형 혼합을 연구했다. LeakyReLU 혼합 네트워크에서 전역 최적 행동을 찾는 열거법과 국소 보장의 반복법을 제시했다. 실험의 주 대상은 다중 에이전트 협조 과제이며 차량-조립-장부는 아니다. https://proceedings.neurips.cc/paper_files/paper/2022/hash/a48a6c9a03e87d6426b3f9bd18bbb86b-Abstract-Conference.html .

(제안) TAKT는 원래 중앙 배차가 가능하므로 IGM 분산 실행을 반드시 강제할 이유가 없다. 비용 목적의 공동 행동가치를 예를 들어

$$
\widehat Q_\theta(S,x)=
\sum_v q_{\theta,v}(S,x_v)+
\sum_{(u,v)\in E_t} q_{\theta,uv}(S,x_u,x_v)+
\sum_{g\in G_t}q_{\theta,g}(S,x_g)
$$

로 둔다. \(x_v\)는 차량 \(v\)의 행동, \(E_t\)는 도크 또는 동일 재료·BOM·시점의 실제 연계가 있는 차량 쌍, \(G_t\)는 3개 이상의 구성원을 필요로 하는 BOM 및 상류-하류 결합 그룹, 각 \(q\)의 출력은 비용이다. 모든 값은 같은 전역 장부를 목표로 공동 적합한다. 원래 ADP의 PDS 접근을 지키려면 \(q\)에 결정 후 재고·예약·차량 가용량 등 결정적 변화 특징을 넣고, 실제 미래 실현은 넣지 않는다.

쌍별 구조가 충분하지 않음을 또 하나의 직접 대수적 테스트로 보일 수 있다. 이진 발송 \(a,b,c\in\{0,1\}\)에 대한 단순 조립 혜택 \(F(a,b,c)=Pabc\), \(P>0\)에서 3차 유한차분은

$$
\Delta_{ABC}F=F(1,1,1)-F(1,1,0)-F(1,0,1)-F(0,1,1)
+F(1,0,0)+F(0,1,0)+F(0,0,1)-F(0,0,0)=P .
$$

상수·단독·쌍별 항만의 합은 3차 유한차분이 0이다. 따라서 이 함수를 정확히 표현할 수 없다. 명시적인 BOM 그룹 항 또는 그와 동등한 비선형 특징이 필요한 상태가 존재한다. 반대로 공유 부품과 차량을 두 배치가 경쟁하는 상태에서는 음의 상호작용이 나타날 수 있으므로 모든 쌍에 양의 결합 계수를 강제하는 것도 부적절하다. 위 수식은 TAKT 모형 구조에서 도출한 정확 반례로, 해당 논문의 계산실험 수치가 아니다.

**전이 결론:** 복잡한 신경망보다 먼저 실제 BOM 하이퍼그래프와 공동 후보를 넣은 소형 모델을 시험한다. 차량별 가치 분해는 차량 재배치 기회비용에 유지할 수 있지만, 최종 공동 결정에서 독립 argmin을 수행하지 않는다. 공유 제약을 지키는 중앙 solver와 공동 PDS를 사용한다. 대규모 TAKT의 최대 협조 그룹 크기나 신경망 레이어 수에 대한 외부 검증값은 **not found**.

### 4.3 2025년 동적 조립 작업장과 이기종 운송 자원

Hao Wang, Wenzheng Lin, Tao Peng, Qinge Xiao, Renzhong Tang (2025), *Expert Systems with Applications*, article 126441, “Multi-agent deep reinforcement learning-based approach for dynamic flexible assembly job shop scheduling with uncertain processing and transport times”. 유한 운송 자원, 확률적인 가공·운송시간, 작업·기계·운송·조립 에이전트를 함께 다루며 makespan을 최소화한다. 비동기 의사결정을 위해 결정/비결정 단계와 중간 상태를 도입하고, 지연된 보상에 대한 형상화된 신호를 제안했다. 벤치마크와 실제 사례에 적용했다고 보고한다. https://doi.org/10.1016/j.eswa.2025.126441 . 본문 직접 접근이 403으로 실패하여 정확한 개선율·실행시간·독립 코드 라이선스는 **not found**.

전이 가능한 부분은 공장·운송 의사결정이 서로 다른 이벤트 빈도에서 발생한다는 점이다. (제안) 현재 엔진이 결정을 요구하지 않는 틱에서 가상의 행동과 가상의 보상을 반복 생성하지 말고, 실제 배차 호출 사이의 장부 증분을 모아서 학습시킨다. 다만 Wang 등의 보상 형상화를 그대로 복사하지 않는다. 만일 잠재함수 기반 보정으로 사용한다면 비용형에서 \(c'_k=c_k+\Phi(S_{k+1})-\Phi(S_k)\)의 합은 원 비용합에 \(\Phi(S_{\rm end})-\Phi(S_{\rm start})\)만큼 더해진다. 따라서 시작이 같고 말기 잠재값이 모든 경로에서 같거나 정확히 보정될 때만 유한기간 최적 행동의 순위가 보존된다(망원합에 의한 대수적 도출). 그렇지 않으면 실제 장부와 다른 문제를 최적화한다. 특히 미완료 작지를 비용 없이 남기는 유인을 보상 shaping으로 숨겨서는 안 된다.

## 5. (b) 제어공학: 짧은 모사 + 학습 말기 가치의 계층적 결합

Francisco Moreno-Mora, Lukas Beckenbach, Stefan Streif (2023), *IFAC-PapersOnLine* 56(2), 3874–3879, 22nd IFAC World Congress, “Predictive Control with Learning-Based Terminal Costs Using Approximate Value Iteration”. 비선형 MPC의 말기 비용을 근사 가치 반복으로 학습하며, 근사 오차와 필요한 예측 길이의 관계 및 해당 모형의 안정성·준최적성을 분석하고 시뮬레이션으로 비교했다. https://doi.org/10.1016/j.ifacol.2023.10.1320 ; 저자 원고 https://arxiv.org/abs/2212.00361 . 정량적 예측 길이 감소 폭과 우리 정수 모형으로 적용 가능한 안정성 조건: **not found**(출판사 본문 접근 실패).

(제안) TAKT의 저장·복구 기능으로 일부 후보를 짧게 모사하고 말기 가치 모델로 이후 결과를 근사한다. 이 기본 방법은 기존 Q116에도 있으므로, 여기서는 **예측 말기와 시뮬레이터 자체의 종료 말기를 분리**하는 제어 관점의 계약을 추가한다.

$$
\widehat Q_{t,h}(S,x)=
\mathbb E\left[\sum_{u=t}^{t+h-1} c_u+\widehat V_{t+h}(S_{t+h})\mid \mathcal F_t,x,\pi_{\rm continuation}\right],
\quad t+h\le H .
$$

- \(h\): 온라인 예측 길이[틱], 30초/틱. \(H\): 고정된 실행 종료 틱.
- \(t+h<H\)이면 \(\widehat V\)는 그 시점 이후 \(H\)까지의 비용을 근사한다. 종료 후 계속 운영 비용을 슬쩍 더하지 않는다.
- \(t+h=H\)이면 사전에 동결한 실제 종료 평가 \(g\)를 적용한다. 누적 지각을 이미 매 틱 과금했다면 같은 비용을 다시 \(g\)에 넣지 않는다.
- 예측 구간의 후속 행동을 기준 정책으로 정한 경우 학습 타깃은 그 기준 정책의 가치이다. 미래의 모든 행동을 확률최적화한다면 비선견성 제약과 별도 solver가 필요하다.

실행 예산과 예측 길이의 관계에 대한 새 시험: 개발판에서 \(h\)를 실제 운송-상류 생산-재운송의 경로 시간과 비교한다. 고정 짧은 \(h\), 긴 \(h\) (같은 예산에서 후보/시나리오 수를 줄임), 짧은 \(h\)+말기 VFA (같은 예산) 세 팔을 비교한다. 물리 시간과 실제 연산시간은 다르다. p95/p99 의사결정 지연시간과 후보 누락률, fallback 포함 성과를 함께 평가한다. \(h\)에 의한 상보성 신호가 약해지면 VFA가 보충할 수 있는지 검증한다.

(확립, 한 상태의 유한 후보에 대한 자체 도출) 모든 후보 \(x\in X\)의 실제 비용 \(Q(x)\)과 근사 \(\widehat Q(x)\)의 오차가 균일하게 \(\varepsilon\) 이하일 때, \(\hat x=\arg\min\widehat Q\), \(x^*=\arg\min Q\)에 대하여

$$
Q(\hat x)-Q(x^*)\le 2\varepsilon.
$$

왜냐하면 \(Q(\hat x)\le\widehat Q(\hat x)+\varepsilon\le\widehat Q(x^*)+\varepsilon\le Q(x^*)+2\varepsilon\)이기 때문이다. 이는 검증된 균일 오차와 동일 후보 집합이 있을 때만 성립한다. RMSE가 작거나 짧은 모사의 평균 오차가 작다는 사실만으로 균일 오차, 전 실행 최적성, MPC 안정성을 보장하지 않는다. 참고 연구의 핵심은 근사 오차를 고려한 예측 길이 설정이다: https://doi.org/10.1016/j.ifacol.2023.10.1320 .

## 6. (b) ML과 결정 중심 학습: 맞춘 값보다 맞춘 선택

### 6.1 SPO와 순위 학습

Adam N. Elmachtoub, Paul Grigas (2022; 온라인 2021), *Management Science* 68(1), 9–26, “Smart ‘Predict, then Optimize’”는 예측 오차 대신 예측된 비용으로 선택한 결정이 실제 비용에서 얼마나 손해인지 측정하는 SPO 및 SPO+ 손실을 제안했다. 선형 목적의 실행 가능 집합 \(X\), 실제 비용 벡터 \(c\), 예측 벡터 \(\hat c\), \(x^*(c)=\arg\min_{x\in X}c^\top x\)에 대해

$$
\ell_{\rm SPO}(\hat c,c)
=c^\top x^*(\hat c)-c^\top x^*(c)\ge0,
$$

$$
\ell_{\rm SPO+}(\hat c,c)
=\max_{x\in X}(c-2\hat c)^\top x+2\hat c^\top x^*(c)-c^\top x^*(c).
$$

두 손실은 비용단위이고, SPO+는 다루기 쉬운 볼록 대리 손실로 설계되었다. 논문의 일관성 결과는 가정 아래에서 성립한다. https://doi.org/10.1287/mnsc.2020.3922 . Heyuan Liu, Paul Grigas (2021), NeurIPS 34는 위험 경계와 보정 이론을 발전시켰다. https://papers.nips.cc/paper_files/paper/2021/hash/b943325cc7b7422d2871b345bf9b067f-Abstract.html .

Jayanta Mandi, Víctor Bucarey, Maxime Mulamba Ke Tchomba, Tias Guns (2022), ICML, PMLR 162:14935–14947, “Decision-Focused Learning: Through the Lens of Learning to Rank”. 실행 가능한 해의 순위를 맞추는 pointwise/pairwise/listwise 학습을 연구하고 후보 부분집합을 이용한 학습시간과 후회값의 관계를 시험했다. https://proceedings.mlr.press/v162/mandi22a.html . Bo Tang, Elias B. Khalil (2024), *Mathematical Programming Computation*, PyEPO 논문 및 MIT 구현은 선형/정수 최적화와 학습 손실 연결에 대한 재사용 가능한 도구이다. https://doi.org/10.1007/s12532-024-00255-x ; https://github.com/khalil-research/PyEPO .

### 6.2 우리 문제에 맞춘 학습 타깃과 순위 손실

(제안) 관측 상태 \(s\)에서 합법 후보 묶음 \(x_i\) 각각을 같은 조건부 외생 시나리오 집합 \(\{\omega_m\}_{m=1}^M\)과 동일 후속 정책 \(\pi\)로 평가한다. 미래 전체를 알고 정한 clairvoyant 행동은 정답 후보로 쓰지 않는다.

$$
\widehat Q^{\pi,M}(s,x_i)=M^{-1}\sum_{m=1}^M C(s,x_i,\pi,\omega_m),
\qquad
\delta_{ij}=\widehat Q^{\pi,M}(s,x_j)-\widehat Q^{\pi,M}(s,x_i).
$$

\(C\)는 결정부터 종료까지 실제 장부(비용)이며, \(\delta_{ij}>0\)이면 \(i\)가 \(j\)보다 좋다. 전체 모사가 비싸면 단기 비용+검증된 말기 모델로 근사할 수 있으나 타깃 편향을 기록한다. Monte Carlo 추정의 오차보다 작은 차이는 순위 라벨이 불안정할 수 있으므로 확실한 차이를 별도로 표기한다.

PDS 가치근사와 결정비용으로 계산한 예측값 \(\hat q_i\)를 쓰고, 순위가 확실한 \(i,j\)에서 예시 손실을

$$
\ell_{\rm rank}(s,i,j)=w_{ij}\log(1+\exp[-{\rm sign}(\delta_{ij})(\hat q_j-\hat q_i)/\tau])
$$

로 둘 수 있다. \(\tau>0\)는 비용 스케일, \(w_{ij}\)는 무차원 가중치이다. 예를 들어 \(w_{ij}=\min(|\delta_{ij}|/s_{\rm cost},w_{\max})\)로 경제적으로 큰 오순위를 강조한다. \(s_{\rm cost}\)는 학습 집합에서 정한 양의 비용 척도이며 0 차이는 제외하거나 동률로 처리한다. 위 손실은 Mandi 등의 순위 학습 발상을 차용한 자체 설계로, 동일 수식이 그 논문의 유일한 방법이라는 뜻은 아니다.

최종 학습 목적 예:

$$
\min_\theta\ \lambda_1\,{\rm MSE}(G/s_{\rm cost},\widehat V^x_\theta/s_{\rm cost})
+\lambda_2\,{\rm mean}(\ell_{\rm rank})+\lambda_3\|\theta\|^2 .
$$

\(G\)는 동일 장부의 실제 미래 비용합, \(\lambda_i\)는 개발 집합에서 선택할 비음수 규제·혼합계수이다. MSE만 쓰는 팔과 데이터·후보·파라미터 수·추론 예산이 같은 순위 손실 팔을 비교한다. 외표본 의사결정 후회값:

$$
{\rm Regret}(s)=Q^{\pi}(s,\arg\min_{x\in X_s}\widehat Q(s,x))
-\min_{x\in X_s}Q^\pi(s,x).
$$

정확한 \(Q^\pi\)가 없으면 충분히 많은 독립 검증 시나리오로 재추정하되, 최솟값 후보 선정의 표본 편향과 불확실성을 표시한다. 후보 집합 자체의 손실은 별도 전체탐색 소형판으로 계산한다. 순위 정확도가 높아도 실제로 선택되는 최상위 행동에서 큰 오차가 날 수 있으므로 top-1 regret을 함께 본다.

**전이하지 말아야 할 부분:** SPO+의 이론은 실제 목적이 고정된 실행 가능 집합에서 선형 비용 계수로 표현되는 조건 등을 필요로 한다. 우리의 임의의 비선형 PDS, 경합·시뮬레이션, 다기간 정책 개선에 자동 적용되는 것은 아니다. 실제 유한 묶음 후보들의 평가값을 별개 좌표로 정의하는 one-hot 선택에서는 사용할 수 있지만, 차량별 선형 계수가 상보성을 못 담는 문제가 먼저 해결되어야 한다. PyEPO는 전체 물류 엔진도, ADP 학습 데이터 생성기도 아니다. 관련 원전: https://doi.org/10.1287/mnsc.2020.3922 ; https://proceedings.mlr.press/v162/mandi22a.html .

## 7. (c,d) 최근 실험 근거: 구조화된 정책과 학습 정책의 경쟁

### 7.1 2022–2025년 재고관리 DRL은 항상 정답이 아니다

Joren Gijsbrechts, Robert N. Boute, Jan A. Van Mieghem, Dennis J. Zhang (2022), *Manufacturing & Service Operations Management* 24(3), 1349–1368, “Can Deep Reinforcement Learning Improve Inventory Management? Performance on Lost Sales, Dual-Sourcing, and Multi-Echelon Problems”. A3C가 여러 난해한 재고관리 문제에서 강한 기존 휴리스틱 및 ADP에 필적함을 보고하지만 최초 튜닝의 상당한 계산비용도 지적한다. 대상은 정상적인 재고관리 문제이다. https://doi.org/10.1287/msom.2021.1064 . 구체적인 실험별 비용 격차 수치는 공개 본문 범위에서 **not found**.

Kevin Geevers, Lotte van Hezewijk, Martijn R. K. Mes (2024; 온라인 2023), *Central European Journal of Operations Research* 32, 653–683, “Multi-echelon inventory optimization using deep reinforcement learning”. PPO 연속 행동으로 보유 및 백로그 비용을 최적화하고 선형, 분기형, 일반형 네트워크에서 기준 대비 평균 개선율 16.4%, 11.3%, 6.6%를 보고했다. 일반형은 실제 제조업체에 기반한 사례다. https://doi.org/10.1007/s10100-023-00872-2 . 이를 일반형의 비용 개선율이 반드시 더 낮다는 보편 법칙으로 해석하지 않는다.

Francesco Stranieri, Edoardo Fadda, Fabio Stella (2024), *International Journal of Production Economics* 268, 109099, “Combining deep reinforcement learning and multi-stage stochastic programming to address the supply chain inventory management problem”. 분기형 2단계 공급망에서 DRL이 생산 배치 수량을, 다단계 확률계획이 배송 의사결정을 맡는 혼합 정책을 제안했다. https://doi.org/10.1016/j.ijpe.2023.109099 . 정량 개선 범위: **not found**. 우리 시스템은 배차가 주된 레버이므로 생산 정책까지 자동으로 바꾸지 않고, 학습 모듈이 미래 가치를 평가하고 기존 제약 solver가 차량을 선택하는 역할 분담만 참고한다.

Alvaro Maggiar, Sohrab Andaz, Akhil Bagaria, Carson Eisenach, Dean Foster, Omer Gottesman, Dominique Perrault-Joncas (2025), arXiv 프리프린트, “Structure-Informed Deep Reinforcement Learning for Inventory Management”. 현실적으로 관측 가능한 역사 데이터에 기반하여 여러 고전 재고 문제를 학습하고, 해석 가능한 정책 구조를 네트워크에 내장하는 방향을 제시했다. https://arxiv.org/abs/2507.22040 . 심사 확정판 및 TAKT와 같은 공동 배차에서의 정량 효과는 **not found**. 배차에서 이미 알려진 BOM·가용량·물리 제약을 신경망이 데이터만 보고 다시 학습하도록 강제하는 대신 구조로 보존한다는 제안에 관련된다.

### 7.2 2025 ASML Research Challenge: 공개 외부 구조 검증

Tjum van Dijck, Tijn Fleuren, Maarten Hendriks, Tarkan Temizöz, Willem van Jaarsveld (2025), ASML supply chain planning challenge, ASML/ISIR 연구 챌린지 공식 저장소: https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML .

공식 문제 정의와 README를 확인한 결과:

- 9개 자원/생산 노드, 14개 품목, 최종제품 C12·C13·C14 3개를 포함하는 다단계 일반형 네트워크.
- 모든 조립 부품을 갖추어야 생산 가능, 여러 품목이 생산능력을 공유, 정수 생산량, 결정론적 리드타임.
- 시계열 상관이 있는 총수요를 AR(8)로 모사하고 이를 품목별로 확률 배분. 5년 계획기간의 보유/기간별 백로그 비용 최소화.
- 실제 ASML 운영 데이터의 그대로 공개가 아니라 비밀 보호를 위한 변형·익명화 문제.
- README가 설명하는 개편된 구현은 상태에 현재 재고와 도착 파이프라인, 최근 수요 이력을 두고 행동 적용과 사건 적용을 분리한다. 수요 RNG와 정책 RNG를 구분하며 궤적별로 정책들을 짝지어 평가한다.
- 챌린지 종료 후 코드 개편 및 구현 세부 수정이 있었다고 명시되어 있고, 기존 대회 코드가 별도로 남아 있다. 구 버전 대회 성적과 현재 코드 점수를 같은 기준으로 취급하면 안 된다.

**새로운 제안:** TAKT의 물류 판 성능을 보기 전에 이 공개 문제의 입력-행동-상태-장부 분리와 공유 제약이 우리 PDS/BOM 모듈에서 재현되는지 검증한다. 독립적 외부 구조 테스트로는 가치가 높지만 이 벤치마크의 비용 단가를 자동차에 복사하지 않는다. 운송 경로·도크·휴식 규칙·작지 마감/종료 지각은 별도이기 때문이다. 명시적 재사용 라이선스 파일 확인은 실패했다(저장소 README의 공개 벤치마크 선언과 코드의 모든 재사용 권한은 다름). 통합·재배포 허가: **not found**.

### 7.3 2026년 ASML 후속 연구: 강한 기준 정책과 hard constraints

Tjum van Dijck, Patrick Helm, Tijn Fleuren, Tarkan Temizoz, Willem van Jaarsveld (2026), SSRN working paper, “Production-Inventory Planning in High-Tech Supply Chains: One Policy to Rule Them All?”. 최초 공개 5월, 후속 개정본 10월 12일 표시 자료를 확인했다. 예측 기반 동적 echelon 목표와 시뮬레이션 최적화로 조정한 품목별 안전재고 계수, 부족 최소화 공동할당 규칙을 결합한다. 10월 12일 표시 개정본 초록에서는 ASML 벤치마크에서 다단계 확률 롤링호라이즌 MILP 대비 평균 비용 3.00% 감소, 실행 계산량은 훨씬 작았다고 보고한다. 5월 개정본의 공개 초록에는 1.05%로 쓰여 있으므로 두 값을 같은 결과처럼 합치지 않는다. https://doi.org/10.2139/ssrn.6735067 ; 5월 공개 초록 https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6735067 ; 10월 개정 표시 출처 https://papers.ssrn.com/sol3/Delivery.cfm/6735067.pdf?abstractid=6735067&mirid=1 (검색에 노출된 저자 초록만 확인, PDF 본문 분석은 하지 않음). 동료심사 확정 출판: **not found**.

(제안) 기존 보충 우선순위와 ADP 사이에 강한 비학습 비교군을 추가한다. 미래 작지와 ETA에 근거한 재고 목표 \(B_i(t)\), 도착 예정·예약을 고려한 계획 재고 \(IP_i(t)\)로 부족 목표 \(d_i=[B_i-IP_i]_+\)를 계산하고, 가능한 공동 배송량 \(\delta_i(x)\)을 결정한다. 간단한 구성은

$$
\min_{x\in X_t(S_t)}
\sum_i w_i(t)[d_i(t)-\delta_i(x)]_+ + \lambda\, c_{\rm transport}(x)+P_{\rm kit}(S_t^x).
$$

\(w_i\)는 부족 수량당 비용 척도, \(P_{\rm kit}\)는 공동 배치 미충족 또는 시점 위험에 대한 비용단위 휴리스틱, \(\lambda\)는 무차원 가중치이다. 목적의 모든 항이 비용단위를 갖도록 만든다. 학습 VFA는 사용하지 않고, 공통 재고를 독립 제품에 중복 배정하지 않으며 동일 후보 최적화기를 쓴다. 이는 해당 논문의 DBS 정책을 정확히 재현한 것이 아니라 그 구조적 교훈을 자동차 배차로 옮긴 비교군이다. 이 기준이 ADP와 동급이면 복잡성을 늘릴 근거가 약해진다.

Patrick Helm, Jan-Niklas Doerr, Joren Gijsbrechts, Stefan Minner (2026), arXiv:2608.02343, “Hard Constraints, Smooth Gradients: Learning Feasible Inventory Policies via Differentiable Projection”. 연속 제안 행동을 이차계획으로 실행 가능 완화 집합에 투영한 후, 쌍대정보를 반영하여 정수 실행 행동으로 복구하는 학습 정책을 연구한다. 공유 재료·능력 제약을 가진 생산·재고 모형에 적용했다. https://arxiv.org/abs/2608.02343 .

2026-08-03 초기 원고에서 직접 확인한 수치: 작은 문제 평균 최적성 격차 1% 미만, 규모가 커진 실험에서 echelon base-stock 대비 최대 9.75%, 다단계 확률 롤링호라이즌 대비 최소 7.7%, ASML 기반 사례에서 당시 최선 비교 정책 대비 최대 3.22% 비용 절감. 초기 원고 §6.4는 14품목, 시나리오 설정별 동일 초기조건·수요 궤적 1,000개, 30기간 warmup, 기본 사례 DBS 대비 0.9% ±0.3%p(저자 표기 99% 짝별 구간), 용량 축소 케이스 1.8% ±0.6%p를 보고한다. 수치 출처: https://arxiv.org/abs/2608.02343 (이번 검색에서 접근된 초기 원고 본문).

주의: 2026-10-27 v2의 메타데이터/초록 사본에는 3품목 평균 격차 1%, 10품목 네트워크 다단계 계획 대비 최소 5.6%, 40품목 base-stock 대비 최대 15.3%, ASML 사례 최대 1.8%라는 서로 다른 버전의 수치가 나온다. arXiv 공식 버전 지정 URL https://arxiv.org/abs/2608.02343v2 및 HTML https://arxiv.org/html/2608.02343v2 재열기에는 실패했다. 버전 확인용 보조 사본 https://arxiv.cnoctave.top/abs/2608.02343 ; 원문 v2의 수치표 직접 검증은 **not found**. 따라서 최신 수치를 확정된 정식판 결과로 인용하지 않고, 아래 정량 표는 직접 열람한 초기 원고의 수치를 명시한다. 최신 개정본의 직접 확인과 재현이 필요하다. 정식 동료심사 출판 및 전체 구현 공개 라이선스도 **not found**.

(제안) 학습기가 임의 점수를 내더라도 물리 제약을 준수하게 하는 방식을 다음처럼 분리한다.

$$
u_\theta=f_\theta(S_t),\quad
z=\arg\min_{z\in X_t^{\rm relax}(S_t)}\|z-u_\theta\|_D^2,\quad
x=\mathcal R(z,S_t)\in X_t(S_t).
$$

\(u_\theta\)는 연속 행동 제안(정규화된 좌표), \(D\)는 양의 준정부호 스케일 행렬, \(X^{\rm relax}\)는 연속 완화 집합, \(\mathcal R\)은 차량·도크·재고·법규를 보존하는 정수 복구기이다. 이 식은 논문의 투영 발상을 단순화한 TAKT 설계 후보이다. 임의 반올림은 실행 가능성을 보장하지 않으며 논문의 수학적 결과는 그 특정 투영·복구 알고리즘과 모형에 의존한다. 실제 배차에서는 미분가능 시뮬레이터를 구축하기보다 이미 있는 합법 투어 생성기와 정수 선택기를 먼저 사용하는 것이 합리적이다. 미분가능 근사는 나중에 학습비용이 병목일 때만 별도 검증한다.

### 7.4 (c) 보고된 수치의 비교표

아래의 분모는 모두 해당 연구의 원래 비교 기준이다. 비용 격차, 처리시간, 서비스 성과, 온라인 재계획 지연을 평균내거나 TAKT 예상 절감률로 사용하지 않는다.

| 저자·연도·venue | 보고된 수치(분모/조건) | 이전 가능성과 제한 | 원문 URL |
|---|---|---|---|
| Thevenin, Adulyasak & Cordeau, 2022, IJOC | 10단계, 단계당 20시나리오; 휴리스틱 재계획 <1초 | BOM 생산계획의 cut; setup 동결/대체 부품, 전체 트럭 모형 아님. 구체적 비용 개선율 not found | https://doi.org/10.1287/ijoc.2022.1215 |
| Zhang & Sun, 2022, Mathematical Programming | 특정 조건에서 반복수 상계 \(O((2LT/\varepsilon)^d)\) | 혼합정수 비선형 확장. 초 단위 실행시간 아님 | https://doi.org/10.1007/s10107-022-01875-8 |
| Gijsbrechts et al., 2022, MSOM | A3C가 비교 방법에 필적. 세부 수치 not found | 강한 휴리스틱과 튜닝 비용 비교 필요 | https://doi.org/10.1287/msom.2021.1064 |
| Bichler, Milgrom & Schwarz, 2023, Management Science | FUEL 승자결정 현실 규모 평균 <30분 | 묶음 표현/제약; 온라인 30초 물리 틱 SLA와 직접 관계없음 | https://doi.org/10.1287/mnsc.2022.4465 |
| Subramanya et al., 2023, SOSP | 평균 JCT -30~93%, p99 JCT 및 makespan -28~95%, GPU시간 -12~55%; 44~64 GPU, 3종 유형, 3개 환경 | 자원 구성 선택·프로파일링 참고, 물류 비용 환산 불가 | https://doi.org/10.1145/3600006.3613175 |
| Geevers et al., 2024, CEJOR | 기준 대비 평균 비용 개선 16.4%, 11.3%, 6.6% (선형/분기/일반) | 일반형 제조 네트워크도 다룸. 연속 물량, 보유/백로그 비용 | https://doi.org/10.1007/s10100-023-00872-2 |
| Wang et al., 2025, ESWA | 비동기 조립-운송 실험 우위 보고, 정확한 개선율 not found | 운송 자원·불확실성은 유사, makespan 목표는 다름 | https://doi.org/10.1016/j.eswa.2025.126441 |
| Liu, Zhou & Jiang, 2026(온라인 2025), IJPR | 음료 제조 사례 기반, SDDP 재계획 1초 이내 | 생산·수송·재고 공동계획. 자동차 차량 제약 불포함 | https://doi.org/10.1080/00207543.2025.2581858 |
| van Dijck et al., 2026, SSRN working paper | 5월 초록 1.05%, 10월 표시 개정 초록 3.00% 비용 감소 (다단계 확률계획 비교) | 구조화된 기준의 강점. 프리프린트, 버전 상이 | https://doi.org/10.2139/ssrn.6735067 ; https://papers.ssrn.com/sol3/Delivery.cfm/6735067.pdf?abstractid=6735067&mirid=1 |
| Helm et al., 2026, arXiv 초기 원고 | 소형 최적성 격차 <1%, 큰 사례 최대 9.75%/최소 7.7% 비용 개선(비교군 각각 base-stock/MSP); ASML 최대 3.22% | 재료·자원 동시 제약. 초기 버전 수치, v2 직접 검증 not found, 심사 및 독립 재현 미확인 | https://arxiv.org/abs/2608.02343 |

**공개 자동차 배차 VFA의 동등 조건 개선율, PDS 추론 p95 지연시간, 적정 시드 수, 최적 차량 수/상호작용 가중치: not found.** 프로젝트 내부 잠정 관측값을 외부의 정량 근거로 대체하거나 외부 타 분야 개선률을 곱하지 않는다.

## 8. (d) 공개 자료와 재사용 조건

| 공개 자산 | 확보 가능한 내용·실행 방식 | 확인한 접근 및 조건 | 사용할 검증 | URL |
|---|---|---|---|---|
| ASML Research Challenge (2025) | BOM/재고/파이프라인/공유 능력, 수요 모형, 기준 정책, 짝별 비교, 과거 대회 코드 | 공개 저장소 및 README의 공개 벤치마크 사용 안내. LICENSE 직접 확인 404, 명시적 재배포 조건 not found | 공동 재료 소비, 관측/외생 분리, 짝별 평가를 외부 사례로 검산 | https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML |
| Thevenin et al. 코드 | SDDP.py, SDDPStage.py, SDDPCut.py, Instances, EvaluationSimulator.py 및 실패한 접근 일부 | 공개. Python 2, CPLEX, LatBuilder 등 필요(README 기준). LICENSE 확인 404, 별도 코드/데이터 재사용 조건 not found | 절단면과 다단계 재계획 구조 검토, 독립 구현 비교 | https://github.com/Simon-Thevenin/IJOC_SDDP_for_Multi-Echelon_Lot-Sizing_with_Component_Substitution |
| SDDP.jl | 정책 그래프, 확률계획, 시뮬레이션, 수력-화력 튜토리얼 | 공식 문서 MPL-2.0. 사용 solver별 조건 별도. 혼합정수 지원과 모든 비볼록 문제에 대한 최적성 보장은 다름 | 제한된 볼록 생산-운송 완화 문제에서 cut 및 bound 검산 | https://sddp.dev/ ; https://sddp.dev/latest/examples/Hydro_thermal/ |
| Sia SOSP ’23 artifact | GPU 작업 구성 선택 시뮬레이터와 물리 클러스터 실험 스크립트 | 공개; artifact 평가 보고서 존재, 전체 LICENSE 확인 404, 하위 구성요소별 이용 조건 별도 확인 필요 | 구성 후보 생성/선택 및 실험 재현 프로토콜 참고 | https://github.com/siasosp23/artifacts ; https://sysartifacts.github.io/sosp2023/summaries/sia |
| PyEPO | 결정 중심 학습, 선형/정수 최적화 연결, 경로/에너지 등 예제 | MIT 라이선스; solver와 별도 데이터 사용 조건은 따로 확인 | SPO+/순위 학습과 회귀 대조군, 작은 공동 행동 문제 | https://github.com/khalil-research/PyEPO ; https://github.com/khalil-research/PyEPO/blob/main/LICENSE |
| rliable | RL 성과 평가, 구간 추정, 성능 프로파일, IQM | Apache-2.0; 원 저장소는 2025-10-15 보관(read-only) 전환. 버전 고정 권장 | 학습 시드 변동 및 강건한 요약 통계 구현 참조. TAKT 짝별 재표집은 별도 확인 | https://github.com/google-research/rliable ; https://github.com/google-research/rliable/blob/master/LICENSE |
| Liu et al. 2025 온라인 논문의 Zenodo | 저자가 명시한 음료 제조 사례 기반 데이터 링크 | 직접 페이지 캐시 오류. 다운로드 파일 목록, 라이선스, 데이터 재현 여부 not found | 공개 접근이 확인되면 생산-재고-운송 완화 모형 비교 | https://zenodo.org/records/15743005 ; https://doi.org/10.1080/00207543.2025.2581858 |

공개 읽기, 논문용 재현, 코드 수정·상업적 재배포는 같은 권한이 아니다. GitHub 공식 라이선스 안내: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository . 이번에는 외부 소스 코드나 데이터 자체를 복사하여 우리 저장소에 넣지 않았다. 실행 검산도 하지 않았다.

## 9. (b,e) 통계와 금융공학: 정보완화로 기준 정책 너머의 성능 경계 확인

Nan Chen, Xiang Ma, Yanchu Liu, Wei Yu (2024), *Operations Research* 72(6), 2302–2320, “Information Relaxation and a Duality-Driven Algorithm for Stochastic Dynamic Programs”. 금융의 최적 주문 실행 문제에서 정보완화와 듀얼 반복을 이용하여 유한기간 확률 DP의 가치 추정 및 경계를 개선하는 방법을 연구했다. 해당 이론의 조건에서 듀얼 가치 추정의 단조 수렴을 보이며, 회귀 기반 Monte Carlo를 제시한다. https://doi.org/10.1287/opre.2020.0464 .

(확립: 정보완화 원리의 비용형 표기) 같은 물리 제약·장부에서 완전정보 최적 비용과 현재 정보로만 행동하는 최적 비용은

$$
L_{\rm PI}=\mathbb E_\omega[\min_{x_{0:H-1}\in X(\omega)}C(x,\omega)]\le J^*\le J^\pi
$$

이다. \(X(\omega)\)는 미래 실현을 보더라도 원 물리 제약을 만족하는 행동 경로 집합, \(J^*\)는 비선견 최적 정책의 기대 비용, \(J^\pi\)는 실행 가능한 정책의 기대 비용이다. 완전정보 하계가 지나치게 낙관적이면 실제로 달성 가능한 성능과 멀 수 있다.

정보를 미리 보는 데 대한 유효한 마팅게일 벌점(비용형에서는 완화 목적에 더하는 항)을 사용하면

$$
L_M=\mathbb E_\omega[\min_{x\in X(\omega)}(C(x,\omega)+M(x,\omega))]\le J^* .
$$

예를 들어 단계별 확정 상태에서 조건부 기대를 정확히 알고 있는 후보 함수 \(f_{k+1}\)[비용]로

$$
M=\sum_k\left[f_{k+1}(S_{k+1})-
\mathbb E(f_{k+1}(S_{k+1})\mid S_k^x)\right]
$$

를 구성하면, 적법한 비선견 정책 아래 각 항의 기대값이 0이라는 것이 경계의 충분 조건이다. 이는 해당 논문의 기법을 비용 최소화에 맞춘 원리 설명이다. 실제 조건부 기대를 잘못 계산하거나 편향된 표본을 사용하면 벌점의 유효성이 없어질 수 있다. 경로별 최소화를 정확히 풀지 않고 단순 휴리스틱 해의 비용을 쓰면 그 값은 경로별 최소의 상계일 수 있으므로 이를 전체의 엄밀한 하계라고 주장할 수 없다. 근사한 모델의 하계와 원 엔진의 하계도 구별해야 한다.

(제안) 작은 판에서는 완전정보 하계 \(L_{\rm PI}\), 비선견 정확 최적 \(J^*\), A0 및 각 실험 팔의 실제 기대 비용을 모두 얻는다. 중간 크기에서는 유효성이 확인된 완화 모델이나 정보완화 하계를 추가한다. 기준 \(B\)와 후보 \(A\)의 개선률만 보면 모두 최적값에서 얼마나 떨어졌는지 알 수 없으므로, 양의 기준 비용에서

$$
{\rm gap}_{\rm bound}(\pi)=(J^\pi-L)/J^\pi
$$

를 같이 보고한다. 이 비율은 정책 비용을 분모로 한 비용 절감 여지의 상계이며, 최적 비용을 분모로 쓰는 문헌의 optimality gap과 다르다. \(L\)이 너무 낮으면 단순한 큰 상계일 뿐이다. 표본 경계에도 불확실성을 붙인다. 대형 TAKT에서 유효한 듀얼 하계의 계산시간과 간격은 **not found**.

## 10. (e) 기존 Q116 시험에 추가할 재현 가능한 비교 및 반증

기존 보고서의 A0(현재 투어 정책), A1(짧은 직접 모사), A2(분리형 VFA), A3(BOM 결합 VFA), 원래/교정 장부 병기, 동일 시드, held-out Asan과 Spartanburg, 판정 계약을 유지한다. 원래 시험 전체를 되풀이하지 않는다. 기존 명세: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md .

아래 새 설정값은 **제안**이며 실제로 실행하거나 최적값으로 보정한 것이 아니다. 코드 감사 및 현재 CLI/스키마/학습 시간의 확인: **not found**.

### 10.1 장부 및 공정 상태를 그대로 유지하는 공통 평가 계약

작지 \(o\)의 수량 \(q_o\), 납기 \(d_o\)[틱], 완료 \(C_o\)[틱; 미완료 \(\infty\)], 지각단가 \(r_o\)[비용/(개·틱)], 종료 \(H\)[틱]에 대해 기존 지각 비용과 교정 평가를 모두 기록한다.

$$
L_{\rm close}=\sum_{o:C_o\le H}r_oq_o[C_o-d_o]_+,\quad
L_{\rm accrued}=\sum_{o:{\rm release}_o\le H}r_oq_o[\min(C_o,H)-d_o]_+.
$$

원래 비용 장부를 변경하는 실험과 정책 비교를 혼합하지 않는다. 위 식의 경계 convention 및 중복계상 금지는 기존 보고서를 따른다. 주 경제성 지표는 교정 지각을 포함한 정지·운송·재고 등의 전체 비용 \(J\)이고, 사용자가 제공한 작지 개수 기반 정시율

$$
{\rm OTIF}=\frac{\#\{o:d_o\in[0,H],\,C_o\le d_o,\,o\ {\rm closed}\}}{\#\{o:d_o\in[0,H]\}}
$$

을 별도 판정한다(분모 0이면 NA). 비용 최소화로 OTIF 조건이 저절로 충족된다고 가정하지 않는다. 교정은 승인된 물리 운영 변경이 아니라 공정한 정책 평가를 위한 제안이며, 현재 엔진 장부 변경은 수행하지 않는다. ASML의 기간별 백로그 비용과 독립 RNG 설계는 관련 비교 사례: https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML . 사용자 장부에서의 직접 도출 및 기존 정의: 위 Q116 URL.

### 10.2 추가 실험 팔 및 단계적 수행

| 팔 | 추가하는 것 | 무엇을 고정해 비교하는가 | 지지 문헌 |
|---|---|---|---|
| B0 | A0 원래 활성 정책 | 원래 정책 손대지 않음 | 기존 Q116 |
| B1 | 강한 비학습 공동 보충/부족 목표, 동일 합법 묶음 선택 | A3와 후보, 제약, 비용 기준, 계산 예산 동일 | https://doi.org/10.2139/ssrn.6735067 |
| B2 | A3의 회귀 VFA + 공동 후보 | B3/B4의 기준, 학습 데이터 동일 | 기존 Q116 |
| B3 | B2 + BOM별 공동 도착 분포와 3개 이상 그룹 특징 | 동일 후보 및 예산에서 확률 표현 추가의 효과 | https://doi.org/10.1287/moor.2021.1171 ; https://proceedings.neurips.cc/paper_files/paper/2022/hash/a48a6c9a03e87d6426b3f9bd18bbb86b-Abstract-Conference.html |
| B4 | B3 + 순위/결정 중심 손실 | B3와 학습 표본, 특징 및 추론 구조 동일 | https://proceedings.mlr.press/v162/mandi22a.html |
| B5(선택) | 짧은 직접 모사 + 공동 VFA/검증된 cut 말기값 | B1/B3과 동일 총 온라인 예산; A1과 비교 | https://doi.org/10.1016/j.ifacol.2023.10.1320 ; https://doi.org/10.1287/ijoc.2022.1215 |

전부 한 번에 구현하지 않는다. 1단계: A3 대 B1, 합성 반례와 외부 ASML 구조 검산. 2단계: B2 대 B3, 조건부 공동 확률과 3차 결합 표현 검증. 3단계: B3 대 B4, 비용회귀보다 순위 학습이 실제 행동을 개선하는지. 4단계: 개선이 남을 때만 B5와 고비용 학습 모델을 추가한다. 동일 후보 생성기에서는 묶음의 크기를 한 팔만 늘리지 않는다. 실운영 A0가 원래 후보 생성기를 그대로 쓰는 비교와, 동일 후보를 쓰는 통제 비교를 분리한다.

### 10.3 정확한 소형 반증 판과 음성 대조군

| ID | 조작 | 정확 기대 결과 또는 측정 | 실패가 뜻하는 것 |
|---|---|---|---|
| C01 | §3.1의 2부품 세 도착 분포, 비용 10/2 | 기대비용 7, 9.5, 12; 각각 발송/발송/보류 | 개별 ETA만으로 충분하다는 가설 반증 |
| C02 | §3.1의 3부품 패리티, 비용 20/3 | 23 vs 18; 각각 보류/발송 | 쌍별 통계만으로 항상 충분하다는 가설 반증 |
| C03 | 고정 A+B+C의 결정론적 순수 조립 | §4.2의 3차 차분 \(P\), additive/pairwise-only는 0 | 삼중 공동 효과 표현력의 구조적 결여 |
| C04 | 두 작지가 동일 부품과 도크 슬롯을 동시에 요구 | 공동 선택은 재고/도크 한도를 한 번만 소비 | 순위가 좋아도 물리 제약이 틀린 구현은 무효 |
| C05 | 필수 부품 하나만 있는 단일 상품과, 차량이 충분한 판 | 결합 특징의 추가 효과가 사라지는지; 정확 소형에서는 불필요 결합 항 없어야 함 | 불필요한 상호작용이 비용을 악화시키면 과적합 |
| C06 | 동일 관측·동일 정책 RNG에 미래 교통 실현만 변경 | 결정, PDS 특징, 모델 점수 일치 | 미래 정보 누출, 실험 즉시 무효 |
| C07 | 짧은 모사의 경계 바로 뒤에 상류 생산 완료 및 하류 입고 | 긴 모사와 짧은 모사+VFA의 비용후회값을 비교 | 말기 값이 상류→하류 가치를 회복하지 못함 |
| C08 | 종료 직전 미완료 vs 작지 닫기 | 누적 지각·원래 장부를 동시에 확인 | 장부 취약점 활용 여부 |
| C09 | 독립 외부 ASML 문제에서 단위별 재료와 공유 능력의 공동 제약 | 공개 기준 정책 및 고정 seed/버전에서 재료 수지·비용 회계 검산 | 공통 상태/제약 어댑터 오류. ASML 비용 재현과 TAKT 우월성은 별개 |

C01–C03은 이 보고서에서 완전열거 가능한 수학적 합성 판을 제시한 것이다. 실제 엔진 단위 테스트를 작성·실행한 결과는 아니다. C04–C09는 엔진 및 어댑터에 대한 시험 명세이다. C01/C02에서 정책에는 시나리오 분포(또는 그것을 식별할 관측)만 공개하고 미래 사건 ID는 숨긴다. C05에서 학습 모델의 성능이 반드시 정확히 동일하다는 가설을 대형 판에 강제하지 않는다.

### 10.4 재현 가능한 시드·모델 분리 및 평가

기존 Q116의 환경 시드 매니페스트를 보존한다. 같은 외생 사건을 같은 의미로 공유할 수 있도록 정책 RNG와 환경 RNG를 분리한다. ASML 공개 프레임워크의 사례: https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML .

추가 제안:

| 층 | 설정 | 용도 |
|---|---|---|
| 학습 모델 난수 | 70000–70004, 5개 독립 학습 초기화 | 같은 학습 환경 집합에서 모델 초기화/탐색 변동 측정 |
| 개발 검증 | 기존 Q116 개발 시드, 별도 조건부 분포 실험 | 후보 수, \(h\), 모델 규제, \(\tau\), 절단면 수 선택 |
| 동일 판 held-out | Leipzig 기존 시험 시드 30000–30029 | 새 외생 실현 |
| 미학습 판 held-out | Asan, Spartanburg 각각 기존 40000–40029 | 판을 보고 모델 재튜닝 금지 |
| 조건 이동 | 50000–50029의 독립 스트레스 조건 | 공동 교통 지연/도크 병목/차량 여유/상보성 제거 |
| 소형 정확 판 | C01–C03 모든 확률 원자 완전열거 | 모형 구조 검증 |
| 외부 구조 | ASML 저장소의 특정 커밋, 고정 시드 및 해당 버전의 기준 정책 | BOM/공유 제약 어댑터 검산; 차량 성능 아님 |

5개 모델 초기화와 30개 환경 시드는 시작 제안이며 충분한 검정력을 보장하지 않는다. 시험판별 최종 배포 모델은 개발 집합에서 선택·동결한 하나를 주평가하고, 학습 절차의 강건성은 다른 초기화 모델까지 별도 결과로 보여 준다. 환경 시드나 학습 초기화를 고른 후 결과가 좋았던 것만 보고하지 않는다.

Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron C. Courville, Marc G. Bellemare (2021), NeurIPS 34, “Deep Reinforcement Learning at the Edge of the Statistical Precipice”는 적은 학습 반복에서 점추정만으로 알고리즘을 비교할 때 결론이 달라질 수 있음을 보였으며, 성능 프로파일, 구간 추정, interquartile mean(IQM) 등을 제시했다. https://agarwl.github.io/rliable/ ; 학술대회 페이지 https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html .

(제안) 모델 \(m\), 환경 시드 \(i\), 판 \(b\)의 비용을 \(J_{bim}^{A}\), 기준을 \(J_{bi}^{B}\)라고 한다. 양수 기준 비용에서

$$
D_{bim}=100(J_{bim}^{A}-J_{bi}^{B})/J_{bi}^{B},\quad
O_{bim}=100({\rm OTIF}_{bim}^{A}-{\rm OTIF}_{bi}^{B}).
$$

\(D\)는 상대 비용 %, \(O\)는 %p이다. 비용과 OTIF 모두 원래 장부 및 판정 계약에 맞추어 계산한다. 각 모델과 판의 시드 짝 전체를 보존하고, 최종 주평가에서는 독립 시드 짝 단위로 기존 Q116의 짝별 신뢰구간을 산출한다. 여러 모델을 같은 환경 시드에서 돌린 \(5\times30\) 결과는 150개의 완전히 독립 표본이 아니다. 학습 초기화와 환경 시드의 교차 구조를 고려해 필요하면 두 축을 독립 재표집하고 각 짝 전체를 함께 추출하는 bootstrap을 보조로 사용한다. 판은 고정 효과 층으로 분리하며, 다른 판 평균을 쓸 때는 사전에 판 가중치를 결정한다. 구체적인 교차 bootstrap의 커버리지와 필요한 반복 수는 **not found**(실제 TAKT 데이터로 별도 검증).

IQM은 정렬한 성과 분포의 중앙 50%의 평균, 즉 분위수 함수 \(F^{-1}\)에 대해

$$
{\rm IQM}(F)=2\int_{0.25}^{0.75}F^{-1}(p)\,dp .
$$

학습 안정성의 보조 요약이지, 비용이 큰 극단 실패나 안전 위반을 제외하는 승격 지표로 사용하지 않는다. 성능 프로파일 \(P(D\le d)\) 및 원시 짝별 결과와 함께 보고한다. 실험 주지표는 평균 비용과 정시율이며 안전 조건은 모든 시험 실행에 적용한다. 위 적용은 Agarwal 등의 통계적 교훈을 TAKT 짝별 설계로 변형한 제안이다.

### 10.5 구체적인 결과 판정과 반증

기존 프로젝트 판정 계약이 우선이며, 기존 Q116의 예시 비용 1% 개선/OTIF -0.5%p 비열등 허용치도 승인된 계약으로 취급하지 않는다. 다음은 증분 가설별 결과 해석이다.

| 주장 | 통과를 뒷받침할 결과 | 무효/반증 또는 채택 보류 |
|---|---|---|
| 공동 분포가 필요 | B3가 C01/C02의 정확 최적 선택을 복원, 고정 후보 B2 대비 held-out 후회값 및 비용 개선 | C01/C02 실패 → 표현·추정 모형 반증; 실제 판 이득 불명확 → 승격 보류 |
| 높은 표현력이 비용에 도움이 된다 | B3가 B1과 B2를 동일 예산에서 능가, OTIF 비열등 | B1이 동급/우수 → 복잡한 학습 VFA의 추가 실용 가치 미입증 |
| 결정 중심 손실이 중요하다 | B4가 B3보다 실제 top-1 regret과 교정 전체 비용을 감소 | RMSE/순위만 좋아지고 실제 비용이 좋아지지 않음 → 목적 학습 추가 도입 보류 |
| cut/말기값이 예산을 절감 | B5의 지연시간 또는 모사 호출 감소와 동시에 비용/OTIF 비열등 | 비유효 cut을 하계로 사용하거나 짧은 창의 편향이 증가 → 해당 방법 반증 |
| 일반화된다 | Asan과 Spartanburg 각각의 계약 통과, 동일 판 새 시드에서도 개선 | 미학습 특정 판 비용 유의 악화 또는 계약 실패 → 전이 우월성 주장 반증 |
| 실제 배포할 수 있다 | 정책 행동의 재고/도크/운행 규칙 준수 및 fallback 포함 SLA 충족 | 새로운 법규 위반·중복 예약·차단 작지 또는 시간 예산 위반 → 승격 실패 |
| 실제 경제성 개선이다 | 원래 장부뿐 아니라 누적 지각 교정 장부에서도 성과가 유지 | 원래 장부에서만 이득, 열린 지각 작지 증가 → 장부 취약점 이용 의심 및 승격 금지 |

신뢰구간이 0을 포함한다고 해서 성능이 같음이 증명된 것은 아니다. 실용 최소 개선 및 비열등 마진은 판정 전 등록한다. 선택한 최종 B4/B5가 고정된 A0 및 B1과 비교될 때는 해당 주장 범위를 명시하고 여러 번 비교한 개발 성적을 확인적 시험으로 부풀리지 않는다. 데이터 누출, 물리 불가능 행동, 비용 이중계상은 우열 판단보다 먼저 무효 처리한다.

### 10.6 구현 의사코드 및 기록 계약

아래는 기존 TS 엔진과 저장·복구를 유지하는 연구용 인터페이스 제안이다. 실제 파일이나 구현이 존재한다는 뜻이 아니다.

~~~text
freeze simulator_sha, board_hashes, ledger_rules, actual_baseline
freeze decision_observer, feasible_tour_generator, solver_budget
record public benchmark commit, versions, license status

run C01-C03 by enumerating joint actions and all uncertainty atoms
check exact costs, joint success probabilities, and regret
run C04-C09 structural checks

for observed training state:
    X = build legal joint configurations (including hold)
    sample conditionally valid future scenarios, not hidden real future
    for x in selected training configurations:
        pds = apply only deterministic decision effects
        target = simulate with same continuation policy and scenario set
        store joint BOM group, committed ETA distribution, cost, x, pds
    fit same-target regression VFA and ranking-augmented VFA
    learn optional cuts on a separately validated relaxation

on development boards only:
    choose common model and candidate budgets
    compare strong non-learning rule, PDS regression, joint uncertainty
    choose whether ranking or terminal approximation adds value
    freeze candidate pruning, parameters, random seeds, fallback

on held-out boards and fixed test seeds:
    for each frozen policy:
        solve joint feasible action (no future event realization in policy)
        validate with original engine, use fixed fallback if needed
        accumulate original and accrued-tardiness ledgers, OTIF, legal flags
    pair outcomes by board and environment seed
    report whole-run differences, per-model robustness, and timings
    assess pre-registered contract and record failures, no tuning on test
~~~

추가 로그: joint_candidate_id, member_tour_ids, BOM_group_id, shared_resource_ids, predicted_joint_success, scenario_condition_id, conditional_forecast_version, exact_small_case_Q, candidate_pruned_reason, post_decision_feature_hash, training_model_seed, environment_seed, candidate_selection_regret, solver_status, lower_bound_validity_flag, inference_time_ms, fallback_reason. 같은 장부를 서로 다른 모듈이 중복 귀속하지 않는지 확인한다. 공개 소형 외부 자료와 실제 판의 엔진 버전, 실험 계약, 결과는 구분해서 저장한다.

## 11. 종합 판단 및 남은 공백

- **확립:** 공동필수 조건에서 독립 한계가치가 모든 상황을 표현하지 못한다는 정확 반례, 비독립 교집합 확률의 경계, 조건을 만족하는 볼록 절단면의 하계, 유효한 정보완화의 비용 경계, 동일 후보에서 균일 오차가 제한된 선택 후회값. 이는 명시한 조건의 수학적 결과이지 성능의 실측은 아니다. 관련 원전: https://doi.org/10.1287/moor.2021.1171 ; https://doi.org/10.1007/s10107-022-01875-8 ; https://doi.org/10.1287/opre.2020.0464 ; https://doi.org/10.1287/mnsc.2020.3922 .
- **보고됨:** 2021–2026 연구는 압축 묶음·협조 그래프·생산계획 SDDP·결정 중심 학습·공유 제약 투영·강한 구조화 정책 등의 방향을 각기 지지한다. 그러나 목표, 자원, 시간 간격, 비교 기준이 달라 외부 절감률을 합칠 수 없다. 위 정량 표 참조.
- **아직 미검증:** TAKT의 적정 상태 압축, 군집 크기, 학습량, SLA, 잘못된 후보 가지치기의 손실, 비선형 상호작용의 실제 빈도, 교정 비용의 개선 폭, 정보완화 하계의 품질, 미학습 판 전이, 실제 코드의 현재 실행 가능성. 모두 **not found**.
- **조사 한계:** 일부 출판사 본문 403 또는 캐시 오류, ASML/lot sizing/Sia 라이선스 직접 확인 실패, Zenodo 직접 접근 실패, 2026년 arXiv v2 원문 재열기 실패 및 프리프린트 수치 버전 차이를 명시했다. 조사 시점까지 확인 가능한 초록·원문 페이지·저자 공개 자료만 근거로 사용했다. 코드와 자료를 독립 실행하거나 외부 OEM 실측에 대한 검증을 수행하지 않았다.
- **독자적 설계 결정:** 외부 ASML 구조 검증 우선, C01–C03 합성 분포와 비용, B1 강한 공동 보충 대조군, B2–B5 추가 실험 팔, 5개 학습 초기화, 공동확률·순위학습·말기 cut의 단계별 비교는 이 보고서의 제안이다. 기존 사용자 판정 계약을 대체하지 않으며 코드 변경이나 실제 정책 채택을 수행한 것이 아니다.

## 12. 이 시각이 우리 시스템을 바꾸는 점 → 근거

| 이웃 분야에서 가져올 변경 사항 | 근거 원문 URL |
|---|---|
| 개별 부품 ETA 평균뿐 아니라 BOM의 공동 도착 분포를 모델링하고 3부품 패리티 반례를 추가 | https://doi.org/10.1287/moor.2021.1171 ; https://proceedings.neurips.cc/paper_files/paper/2022/hash/a48a6c9a03e87d6426b3f9bd18bbb86b-Abstract-Conference.html |
| 독립 차량 점수보다 실행 가능한 공동 구성·묶음의 생성과 최적화를 분리하여 검증 | https://doi.org/10.1145/3600006.3613175 ; https://doi.org/10.1287/mnsc.2022.4465 |
| ASML 외부 벤치마크를 먼저 사용하고, 강한 비학습 공동 보충 정책을 추가 | https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML ; https://doi.org/10.2139/ssrn.6735067 |
| PDS 공동 상태에 대한 cut/VFA를 제한된 완화 모형에서 학습하고 하계 유효성을 별도 검증 | https://doi.org/10.1287/ijoc.2022.1215 ; https://doi.org/10.1007/s10107-022-01875-8 ; https://sddp.dev/ |
| 학습 점수에 관계없이 물리 제약을 지키는 공동 선택기 및 fallback을 유지 | https://arxiv.org/abs/2608.02343 ; https://doi.org/10.1145/3600006.3613175 |
| 짧은 모사 말기와 실제 실행 종료를 구별하고 고정 계산 예산에서 길이/VFA 비교 | https://doi.org/10.1016/j.ifacol.2023.10.1320 |
| 비용합 회귀뿐 아니라 후보 선택 regret·순위 손실을 비교하고 합법 후보 손실을 기록 | https://doi.org/10.1287/mnsc.2020.3922 ; https://proceedings.mlr.press/v162/mandi22a.html ; https://github.com/khalil-research/PyEPO |
| 정확 소형판·정보완화 하계·다수 학습 초기화·짝별 미학습판 평가로 반증 | https://doi.org/10.1287/opre.2020.0464 ; https://agarwl.github.io/rliable/ ; https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML |
