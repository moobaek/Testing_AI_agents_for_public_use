---
id: X002-webgpt-critic
question_id: X002
domain: logistics
source: webgpt-critic
title: 초그래프 매칭의 안정성 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #2 — 부족 품목이 균등해졌는데도 생산 기아가 남는 현상이 매칭 구조 자체의 제약인지 구분해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X002 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X002 비판적 연구보고서 — 5종 보완 입력을 균형화해도 재고·납기·비용이 안정되지 않는 조건

조사일: 2026-11-28 KST. 조사 방식: 지정 GitHub 원문 선행 검토, 일반 채팅에서 직접 공개 문헌 검색·원문 열람, 독립 합성 수치 실험(Python 3, NumPy 2.3.5, Numba 0.65.1), 내부 보고서 확인. Deep Research 미사용. 본 보고서는 일반 조사의 반복이 아니라 반증 및 적용 한계에 한정한 후속 문서다.

## 0. 요약 — 어떤 주장을 폐기해야 하는가

**판정: 평균 유입 균형을 달성하면 실제 29대 판의 재고가 안정화된다는 주장은 아직 채택할 수 없다. 다만 평균 불균형의 보존식은 반증 가능한 진단 도구로 채택할 가치가 있다.**

1. 1973년 Harrison의 조립형 대기열 연구부터, 입력률과 서버 능력을 균형화하는 것만으로 동기화 대기가 해결되지 않는다는 부정적 결과가 있다. 2026년 하이퍼그래프 정리는 이 문제의 중요한 일반화이지, 트럭·납기·보유비를 포함한 해법의 실증은 아니다. https://doi.org/10.2307/3212352 ; https://arxiv.org/abs/2607.18935
2. 안정화 가능한 네트워크에서도 특정 즉시 우선순위가 발산한다. Moyal–Perry(2017)의 5-cycle 반례를 이번에 독립 재생했다. 양의 흐름 해 및 rank 5, NCOND 여유 .05인 입력에서 우선순위 정책의 클래스 5 기말 재고가 24,780 도착 epoch에 평균 510.7, 99,120 epoch에 1,947.8이었다. 동일 도착열의 longest-queue는 6.2, 5.9였다. 이 수치는 본 보고서 §3 및 부록의 직접 계산이다. 원 정리: https://doi.org/10.1214/17-AAP1283 ; https://arxiv.org/pdf/1511.04282
3. 반대 방향도 성립한다. 동일한 5종 평균률에 완전 동기 도착을 주면, 단일 BOM의 rank 부족에도 균형 초기 상태에서 실제 재고는 경로별 0이다. 단, 임의 초기 상태에서 동일한 고정 유한 집합으로 돌아오는 강한 안정성은 별개다. 반대로 평균률 자체가 어긋나면 완전 상관 도착으로도 선형 누적을 없앨 수 없다. 이번 합성 스윕 §4 참조. 이론의 독립 도착·안정성 정의에 주의: https://arxiv.org/abs/2607.18935 ; https://arxiv.org/abs/2607.26894
4. 새 호환 간선이 추가된 뒤 탐욕 정책의 평균 재고가 더 커지는 역설도 입증되어 있다. 따라서 배차 후보를 늘리는 것, 트럭 기회를 늘리는 것, BOM을 변경하는 것은 각각 별개의 실험이다. https://doi.org/10.1007/s11134-024-09924-z
5. 이번 29대 추상 모형에서 동일 주기·동일 배송 기회 수라도 차량 출발 위상을 집중시키면 분산시킬 때보다 정시율이 하락했다(9개 비교 모두 평균 차이 음수). 평균 용량만의 LP로는 설명할 수 없는 유한시간 차이다. 그러나 더 적은 실제 운송 회수가 비용 절감을 가져올 수도 있으므로 실제 전체 장부의 열위는 입증되지 않았다. §6 및 부록.
6. 실제 Leipzig에서는 이미 보충 가치 순위+공통 예측 켜기, 정지 배점 도입이 각각 총비용을 +24.3%, +26.8% 높인 내부 실패 결과가 있다. 29대 머무름은 정시율을 높였지만 비용 방향은 미상이고 판정 계약 v2를 통과하지 못했다. 이 자료는 독립 외부 검증이 아니며, 하이퍼그래프 정책 자체의 실험도 아니다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md

실제 29대 엔진·원시 상태·BOM·새 정책 실행 결과: **not found / 미실행**. 따라서 수학적 불가능성 검사와 실판 채택 판정을 분리한다. 코드·기본값·장부 변경은 이번 조사에서 하지 않는다.

## 1. 자료 확인 및 증거 등급

기존 일반 보고서(직접 GitHub fetch, master): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X002/webgpt.md (읽은 blob SHA b8eafa884c5fccefed133b36511e7c8311457a59). 그 문서가 이미 정리한 S1–S12, candy 7노드 모형, 순환/부족순위/상한 29대 모형을 가능한 한 반복하지 않았다. 새로운 문헌은 C1–C9 중심이다. 아래 C10–C14는 질문의 출발점 및 해석 대조에 필요한 기존 자료다.

| ID | 저자, 연도, 출판처 | 본 조사에서 찾은 반대 증거 또는 한계 | 원문 URL / 직접 확인 범위 |
|---|---|---|---|
| C1 | J. Michael Harrison (1973), Journal of Applied Probability 10(2), 354–367 | 다중 입력 조립 서버의 동기화 대기 불안정 | https://doi.org/10.2307/3212352 ; https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/assemblylike-queues/F8B1B2365D222B6A8DB8EE95D54F8D5E (공식 초록·서지; 전체 증명 not found) |
| C2 | Pascal Moyal, Ohad Perry (2017), Annals of Applied Probability 27(6), 3385–3434 | NCOND가 특정 정책에서 충분하지 않음, 5-cycle 및 pendant 반례 | https://doi.org/10.1214/17-AAP1283 ; https://arxiv.org/pdf/1511.04282 (공개 v2, §5, Props. 4–6 직접 열람) |
| C3 | Ana Bušić, Arnaud Cadas, Josu Doncel, Jean-Michel Fourneau (2024), Queueing Systems 107, 257–293 | 간선 추가로 평균 대기 재고 악화, FCFM 및 greedy 계열 | https://link.springer.com/article/10.1007/s11134-024-09924-z (공개 본문 §2.3–2.4, §4) |
| C4 | Varun Gupta (2024, online 2022), Operations Research 72(3), 1139–1155 | 즉시 소멸 자원과 보관 자원이 혼재하면 일반적 상수 regret 불가; 무료 discard 및 GPG 가정 | https://doi.org/10.1287/opre.2022.2400 ; https://arxiv.org/pdf/2112.04622 (v3 서론, §6.2) |
| C5 | Süleyman Kerimov, Itai Ashlagi, Itai Gurvich (2025, online 2023), Operations Research 73(1), 560–582 | 반대 방향: 정리된 2자 매칭 잔여망에서는 적절한 greedy가 충분; slack 역수의 큐 하한 | https://doi.org/10.1287/opre.2021.0596 ; https://kerimovsuleyman.github.io/greedyKAG.pdf (공식 초록/저자 원고 첫 부분) |
| C6 | Doan Dai Nguyen, Ana Bušić (2026), arXiv:2607.26894 | 가중·생성·배치 유입을 허용할 때 기존 온라인 배정의 구조적 실패; 일반화된 매칭과 초기 재고 조건 | https://arxiv.org/abs/2607.26894 (웹에서 본문 §2–8 제공, §6–7 직접 열람) ; https://arxiv.org/pdf/2607.26894 (7월 원고, 웹 HTML과 버전 차 있음) |
| C7 | Doan Dai Nguyen, Ana Bušić (2026), arXiv:2609.15532 | 이탈의 평균률만으로는 충분하지 않음, 안정화 매개변수 유효 상한 미제시 | https://arxiv.org/abs/2609.15532 (웹 본문 §3.2, §6.2); PDF 직접 열기 실패 |
| C8 | Xue-Ming Yuan, Liming Liu (2005), European Journal of Operational Research 161(3), 854–871 | 유한 버퍼, 고장, 두 입력 조립에서 차단·기아가 병존 | https://doi.org/10.1016/j.ejor.2003.09.011 ; https://www.sciencedirect.com/science/article/abs/pii/S0377221703006763 (공식 초록, 상세 수치 not found) |
| C9 | Paul Glasserman, David D. Yao (1992), Management Science 38(6), 884–908 | 공통 난수의 분산 감소가 일반적 보장은 아님 | https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf (저자 기관 원고 검색 추출, 공식 초록) |
| C10 | Youssef Rahmé, Pascal Moyal (2021), Advances in Applied Probability 53(4), 951–980 | 단일 아이템 입력, 즉시 그룹 매칭이라는 모형의 적용 경계 | https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/stochastic-matching-model-on-hypergraphs/4224343660486E48DE9489C729134439 ; https://arxiv.org/abs/1907.12711 |
| C11 | Mohammadreza Nazari, Alexander L. Stolyar (2019), Queueing Systems 91(1), 143–170 | 음수 가상 큐와 실제 완료 분리, 장기 평균 보상 목적 | https://ideas.repec.org/a/spr/queues/v91y2019i1d10.1007_s11134-018-9593-y.html ; https://arxiv.org/abs/1608.01646 |
| C12 | Fabien Mathieu (2026), arXiv:2607.18935 | 모든 greedy 실패 구간, 정확한 외생 모형 안정 영역; 최신 초록의 큐 하한 주장 | https://arxiv.org/abs/2607.18935 ; https://arxiv.org/pdf/2607.18935 (v2); https://searcharxiv.org/abs/2607.18935 (v3 초록 보조 확인, 원문 not found) |
| C13 | Doan Dai Nguyen, Ana Bušić (2026), arXiv:2607.23778 | online assignment와 고전 모델의 정확한 조건 | https://arxiv.org/abs/2607.23778 (웹 본문) |
| C14 | Süleyman Kerimov, Itai Ashlagi, Itai Gurvich (2024), Management Science 70(5), 2799–2822 | 일반위치 여유가 작을 때 상수 regret도 크게 증가 | https://doi.org/10.1287/mnsc.2021.01215 |

추가 내부 1차 출처:
- P1 프로젝트 브리프, 잠정 수치: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md
- P2 거꾸로 그래프, 코드 설명 및 시드별 실험 요약: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md
- P3 복귀 선택 결과, 판정 대기: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md

증거 분류: (E) 심사 출판 연구의 명시 조건하 정리·반례, (P) 2026년 공개 프리프린트의 명시된 모형·증명, (D) 이 보고서의 직접 대수·경로별 반례, (S) 독립 합성 계산, (I) 잠정 내부 자료, (H) 제안 및 미검증 가설. C6/C7/C12/C13의 동료심사 확정 출판: not found. C12의 v3(2026-11-19)는 검색 보조 색인에서 확인되지만 arXiv v3 직접 HTML/abs 접근은 실패했고 웹이 반환한 원 PDF는 v2였다. 최신 v3의 정리 번호·정확한 상수·증명은 not found. PDF 페이지 화면 캡처는 C2, C4, C6, C12에서 요청했으나 캐시 오류; 추출 텍스트와 HTML로 검토했다. 수학 정리의 철회, 정식 반박 논문, 독립 연구팀의 해당 최신 정리 재현 실패 보고서: 이번 검색에서 not found. 아래는 이미 발표된 음성 결과와 독립 반례이지 존재하지 않는 재현 실패를 꾸민 것이 아니다.

## 2. 숨은 가정 감사: 접속행렬이 맞아도 현실 매칭이 아니다

### 2.1 경계와 수량

클래스 i=(공장, SKU, 실제 호환 변형), e=실제로 허용된 생산 배치 종류. A_{ie}는 배치 e 1회에 소비되는 클래스 i 부품 수(개/배치). 공급/하차/착수를 구분한다. 현재 프로젝트는 입고 후 (공장,품목) 단위 합계 재고이며 로트 ID가 없다는 P1 설명을 따른다. 가상의 예약과 실제 로트 식별을 혼동하지 않는다. 출처: P1 위 URL, C10 https://arxiv.org/abs/1907.12711 ; C12 https://arxiv.org/abs/2607.18935 .

| 기호 | 의미 | 단위 |
|---|---|---|
| X_i(t) | 하차·검수 후 사용 가능 실물 재고 | 개 |
| S_i,L_i | 공급사 가용 재고 및 운송 중 재고 | 개 |
| N_i(t) | t까지 실제 사용 가능해진 누적 유입 | 개 |
| M_e(t) | 실제 배치 착수 누계(소비 시점에 맞추어 정의) | 배치 |
| a_i(t), g_i(t) | 틱별 외생 입고, 외부 공급 생산(경계에 따라 정의) | 개/틱 |
| \lambda,\mu | 각각 장기 도착률, 장기 매칭률 | 개/틱, 배치/틱 |
| D_e(t), B_e(t) | 외부 주문 누계, 미완료 잔량 | 배치 환산량 |
| q_i(t) | 부호 있는 가상 예약·미배정 큐 | 개 |
| U_{29}(s,t) | 현 상태 s, 시각 t에서 합법적인 배차/운행의 행동 집합 | 행동 집합 |

보존식(D; 입력 경계가 닫혀 있고 손실·반송·다른 소비 없음):
$$X(T)-X(0)=N(T)-AM(T).$$
따라서 X(T)/T가 0으로 수렴하고 도착/착수 장기률이 존재할 때만
$$A\mu=\lambda,\quad\mu\ge0.$$
평균식은 경로별 재고가 작다는 주장이 아니며, 측정값은
$$A\widehat\mu=\widehat\lambda-[X(T)-X(0)]/T$$
가 정확하다. 유한판의 오른쪽 재고 항을 생략한 뒤 정책을 비난하거나, 실측 도착률이 정책과 무관한 외생률이라고 해석하는 것은 잘못이다. 근거: https://arxiv.org/pdf/2607.18935 ; https://arxiv.org/abs/2607.23778 및 위 항등식 직접 계산.

공급 생산 g와 물리 이동 u(상차), v(하차)를 구분하면, 같은 단위가 보존되는 단순 경계에서
$$\Delta S=g-u,\quad\Delta L=u-v,\quad\Delta X=v-Am,\quad \Delta(S+L+X)=g-Am.$$
부품 생산 과정에서 다른 SKU로 바뀌면 전체 제조 변환행렬을 넣어야 한다. 예: 공장 H에서 원료 1개를 소비하여 반제품 1개를 만들고, A에서 그 반제품을 소비하면 순소비 행렬 열은 (1,-1) 및 (0,1)이다. 두 작업의 순소비 벡터 합은 (1,0)이지만 그 합을 즉시 실행할 수 있다는 뜻은 아니다. 상류 처리시간, 완성 전 WIP, 초기 원료, 운송시간을 각각 기록해야 한다. C6 §6–7, https://arxiv.org/abs/2607.26894 및 직접 도출.

C6의 음수 가중치 모형에서 기존 온라인 배정은 생성된 중간재를 생성한 매칭 유형에 묶으면 그것을 사용할 수 없게 되어 축적될 수 있다고 설명한다. 일반화된 순소비 매칭의 정수 조합으로 이를 다루지만 외부 유입이 없는 내부 품목의 초기 재고가 충분하다는 가정을 둔다. 전환된 단일 배치의 용량 및 소요 시간까지 보장하지 않는다. 실제 조립·상류 가공을 같은 원자적 하이퍼에지로 압축하는 것은 이 가정을 은닉할 수 있다. https://arxiv.org/abs/2607.26894 (§6.1, §7)

### 2.2 수요·부품·차량 간 범주 오류

C12 v2에서 독립 Poisson 도착, 실물 재고 비음수, 대기 가능 및 원문 정책 허용 조건하에 양의 재귀 가능한 영역은
$$\lambda\in\operatorname{int}_{\mathbb R^n}\operatorname{cone}(A).$$
동치로 Aμ=λ를 만족하는 양의 흐름과 full row rank를 검사한다. 반면 고정 수요로 조립이 진행되면 평균 소모 μ는 주문량·생산능력에 의해 제한되고, truck의 입고 λ는 배차의 종속 변수이다. 단일 BOM A=1_5는 rank 1이지만 물리적인 동기 보충으로 재고를 낮게 유지할 수 있는 특수 경로는 있다(§4). C12 https://arxiv.org/pdf/2607.18935 ; C13 https://arxiv.org/abs/2607.23778 .

가상 큐 정책의 요지는 가상 매칭 s를 물리 제약과 분리하는 것이다. C12 v2 §5.3의 단일 도착 epoch 예에서
$$q(t+1)=q(t)+a(t)-As(t),\qquad s(t)\in\arg\max_{s\ge0,\ s\in\mathbb Z^m,\ \|s\|_1\le2}q(t)^\top As.$$
최대 점수 비양수면 idle. 실제 배치는 예약된 실물이 모두 확보된 뒤에만 완료한다. 내부점과 유한 증가량 조건으로 이차 Lyapunov drift를 음으로 만드는 방법은 평균 안정화 논리다. 실제 운전 가능 횟수가 2라는 의미가 아니다. C11의 EGPD 또한 장기 보상 목적이지 유한 8.6일의 고정 장부를 직접 최적화하는 정리가 아니다. 출처: https://arxiv.org/pdf/2607.18935 ; https://doi.org/10.1007/s11134-018-9593-y . 가상 큐의 증가가 물리 재고·미완료 작지·준비 안 된 차량의 부족을 제거했다고 해석하면 안 된다.

**실무 감사표(H):**

| 잘못된 적용 | 실패 조건 | 대응 |
|---|---|---|
| 5종 전부 쓰는 하나의 BOM을 모든 5종 조합이 허용되는 완전 하이퍼그래프로 처리 | 허용된 배치가 1개뿐인데 가짜 소비처 추가 | 실제 A만 사용 |
| 기말 재고를 음수 가상 큐와 상계 | 예약 부족을 재고에서 지워버림 | X, q, 예약, 미완료 별도 기록 |
| 완성품 수요가 있을 때만 조립하는 판에서 임의 매칭 허용 | 주문 미발행, 라인 점유, 미래 수요 당겨 생산 | 수요·라인 gate 보존 |
| 트럭 투어를 생산 하이퍼에지로 사용 | 운송은 재고 장소 이동이지 소비가 아님 | 물질·차량 시간 보존식 별도 |
| λ의 양의 slack을 바로 29대 여유로 간주 | 도크·운전·화물 시간창과 적재 한도 누락 | 합법 시간표에서 가능한 행동만 |
| 임의 폐기/대체 BOM을 추가해 rank 충족 | 외부 공급·실수요 또는 품질 규칙을 바꿈 | 원 비교에서 금지, 별도 대안 |

근거: C6 https://arxiv.org/abs/2607.26894 ; C11 https://arxiv.org/abs/1608.01646 ; C12 https://arxiv.org/abs/2607.18935 ; P1 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 3. 실패의 구조: 탐욕은 필요조건을 만족해도 발산하고 유연성이 더 나쁠 수 있다

### 3.1 조립 불안정성은 최근에 처음 발견된 것이 아니다(E)

Harrison (1973), Assembly-like queues, J. Applied Probability: K≥2 renewal 입력, 한 번 서비스할 때 각 입력 하나가 필요한 단일 서버의 모델에서 입력별 대기시간 벡터가 적절한 유한 분포로 수렴하지 않는 상황을 연구했다. 각 입력률과 서버율을 균형화하는 통상의 단일 서버 논리가 동기화 대기에 그대로 적용되지 않는다는 결과다. 원문 공식 초록에서 확인, 정규화된 대기시간 극한의 상수·특수 결정론적 경우의 상세 전제는 not found. https://doi.org/10.2307/3212352 . 따라서 논문을 모든 상관 도착·결정론적 입고에 대한 절대 불가능성으로 확대하지 않는다.

Yuan–Liu (2005)는 유한 버퍼 및 고장이 있는 2종 입력 조립 시스템에서 상류 blocking, 조립 starvation, stockout을 별도로 분석한다. 버퍼 유한성으로 물리 큐의 상한이 생겨도 서비스 실패는 여전히 측정 대상이다. 5종 자동차 물류 적용 수치는 not found. https://doi.org/10.1016/j.ejor.2003.09.011 .

### 3.2 5노드 문헌 반례 — 안정 가능하지만 잘못된 우선순위는 불안정(E+D)

Moyal–Perry(2017), §5.2, Props. 4–6. 호환 간선 E={(1,2),(1,3),(2,4),(3,5),(4,5)}인 5-cycle(실제 5종 동시 조립이 아니라 대체 가능한 2자 매칭의 테스트 인스턴스). 각 클래스의 독립 Poisson 도착률을 총합 1로 정규화한다. 즉시 매칭 우선순위는 1↔2 상호 우선, 3→1, 4→2, 5→4이고 그 상대 큐가 없으면 다른 이웃을 고른다. https://arxiv.org/pdf/1511.04282 .

논문이 제시한 도착 벡터:
$$\lambda^\epsilon=(\epsilon/2,\epsilon/2,1/4-\epsilon/8,1/4-\epsilon/8,1/2-3\epsilon/4),\qquad0<\epsilon<2/9.$$
독립집합 I의 이웃 Γ(I)에 대하여 NCOND는
$$\lambda(I)<\lambda(\Gamma(I))$$
이다. 접속행렬 A(열 E 순서)는
$$A=\begin{pmatrix}1&1&0&0&0\\1&0&1&0&0\\0&1&0&1&0\\0&0&1&0&1\\0&0&0&1&1\end{pmatrix}.$$
rank=5, 흐름 해
$$\mu^\epsilon=(\epsilon/4,\epsilon/4,\epsilon/4,1/4-3\epsilon/8,1/4-3\epsilon/8).$$
각 성분은 0<ε<2/9에서 양수이다. 하지만 클래스5의 큐가 양의 거시적 크기인 동안 원문 fluid 기울기는
$$b=\lambda_5-a\widetilde\alpha,\qquad a=\frac{\lambda_3(\lambda_1+\lambda_4)}{\lambda_1+\lambda_4-\lambda_2}+\frac{\lambda_4(\lambda_2+\lambda_3)}{\lambda_2+\lambda_3-\lambda_1},$$
$$\widetilde\alpha=\left[1+\frac{\lambda_1}{\lambda_2+\lambda_3-\lambda_1}+\frac{\lambda_2}{\lambda_1+\lambda_4-\lambda_2}\right]^{-1}.$$
대칭 입력의 경우 a=2(λ_1+λ_3)이고 b>0이면 해당 우선순위는 안정화에 실패한다. ε=.1이면 b=.02037037, ε=.2이면 b=.00588235이다(직접 대입). 논문은 이 구조를 포함하는 더 큰 망에도 불안정한 정책의 존재를 확장한다. https://doi.org/10.1214/17-AAP1283 ; https://arxiv.org/pdf/1511.04282 . 위 행렬/흐름 해/수치 대입은 본 보고서의 직접 계산.

### 3.3 독립 재현(S): 고정 seed 15쌍, 반례 및 반대 방향

Poisson의 도착 순서는 위 확률로 클래스가 독립 샘플링되는 embedded chain이다. 따라서 도착 epoch 단위로 시험한다(실판 30초 틱과 동일하지 않음). 동일 arrival tape에서 논문 우선순위(P)와 가능한 이웃 중 가장 긴 큐를 선택하는 ML(M)을 비교. ε=.3은 원 불안정 가족의 구간 밖 비교점으로 명시. 빈 초기와 Q5(0)=1000 초기 모두 확인. 24,780 epoch와 4배 99,120 epoch의 값은 15개 seed 평균이다. 다음 표는 부록 A 직접 실행 결과(모든 수치는 개, b는 개/epoch, gap은 독립집합 여유/epoch). 초기값 1000은 fluid 조건의 방향을 확인하기 위한 별도 초기상태 실험이다.

| ε | 최소 NCOND gap | b | 초기 Q5 | P: Q5(T), Q5(4T) | M: Q5(T), Q5(4T) |
|---:|---:|---:|---:|---|---|
| .1 | .05 | .02037037 | 0 | 510.7, 1947.8 | 6.2, 5.9 |
| .1 | .05 | .02037037 | 1000 | 1492.8, 2929.9 | 14.9, 5.9 |
| .2 | .10 | .00588235 | 0 | 124.9, 551.3 | 3.2, 2.2 |
| .2 | .10 | .00588235 | 1000 | 1065.3, 1476.9 | 3.2, 2.2 |
| .3 | .15 | -.02560976 | 0 | 8.5, 8.2 | 1.7, 1.5 |
| .3 | .15 | -.02560976 | 1000 | 296.6, 8.2 | 1.7, 1.5 |

ε=.1의 4T 총재고는 P 1948.1, M 9.7(초기 0). ε=.2에서는 P 551.9, M 4.9. 초기 1000인 경우에도 P의 Q5 증가 방향이 이론과 일치한다. ε=.3은 클래스5 fluid 기울기가 음수이고 유한 샘플에서는 초기 적체가 사라졌다. 이 결과로 그 입력의 모든 큐에 대한 필요충분 안정성 조건을 새로 증명했다고 말하지 않는다. 정확한 fluid 기울기와 비교한 개별 시드별 오차·유한 샘플 편향은 부록 코드를 이용해 추가 계산할 수 있다. S의 원천은 부록 A, 이론의 원천은 https://arxiv.org/pdf/1511.04282 .

이 실험은 일반 보고서의 candy와 다른 5노드 반례다. 그래프에서는 ML이 최대 안정성을 갖는 경우가 있지만 그 사실을 크기 5의 단일 BOM으로 확대할 수 없다. 반대로 어떤 우선순위가 실패했다고 모든 즉시 매칭을 금지할 이유도 없다. C2 https://doi.org/10.1214/17-AAP1283 ; C12 https://arxiv.org/abs/2607.18935 .

### 3.4 하이퍼그래프에서는 모든 greedy가 실패할 수 있지만 단일 BOM에는 반대로 기다릴 이유가 없다

이미 읽은 일반 보고서 §4.2의 candy 모델(7종, 두 삼각형+가운데 3종 간선)은 C12의 핵심 반례다. 입력 λ^α=(1,1,3α,α,3α,1,1), 0<α<1에서 안정화 가능하나 0<α<2/21이면 모든 greedy가 불안정. 원문 Proposition 4.2와 Remark 4.1의 클래스4 성장 하한 α−21α²/2>0(α=.05이면 .02375개/시간). 공개 노트의 약 .45 ML 임계는 수치 관측으로 엄밀한 경계 증명은 not found. https://arxiv.org/pdf/2607.18935 ; https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html ; 기존 결과 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X002/webgpt.md . 10^7 도착 candy 수치를 이번에는 재실행하지 않았다.

우리의 반대 방향(D): 한 개의 5종 고정 BOM, 외생 도착 경로 고정, 항상 수요 존재, 즉시·무제한 착수, 다른 배치와 자원 경쟁 없음이라면 시점 t까지 즉시 매칭의 누적 M(t)=min_i[X_i(0)+N_i(t)]이다. 다른 정책은 이 이상 소비할 수 없다. 따라서 모든 시점 총재고는 즉시 매칭에서 최소다. 해당 조건에서는 일부러 기다리는 VQML식 예약의 실물 실행 지연은 보유비나 즉시 서비스 개선에 도움이 되지 않는다. 서로 경쟁하는 대체 배치 또는 라인/납기 제약이 있어야 결과가 달라질 수 있다. 근거: C12의 보존식, https://arxiv.org/abs/2607.18935 및 위 직접 도출. 실제 EDD 변경을 이 단순 모형의 결론만으로 권하지 않는다.

또한 Kerimov–Ashlagi–Gurvich(2025), Operations Research는 2자 매칭에서 정적 최적 흐름에 비중복인 잔여망을 대상으로 수정된 longest-queue 및 비순환 잔여망의 우선순위 정책이 hindsight-optimal일 수 있음을 보인다. 이는 임의 greedy 또는 5자 매칭의 보장이 아니라, 반대로 어떤 조건에서 대기 전략이 불필요한지를 보여주는 결과다. 평균 큐는 일반위치 gap ε의 역수 차수 하한을 가진다. https://doi.org/10.1287/opre.2021.0596 .

### 3.5 유연성 역설 — 간선을 더 주어도 성능 악화(E)

Bušić 등(2024), Queueing Systems, §2.3: K4에서 (3,4)만 제거한 그래프와 K4를 비교. FCFM, 클래스 확률
$$\alpha^\delta=(.5-\delta/2,.1+\delta/10,.2+\delta/5,.2+\delta/5),\qquad0<\delta\le.1.$$
그래프에 (3,4)를 추가하면 오히려 정상 평균 전체 재고가 늘어나는 범위는 논문 계산상 δ<0.0818369이다. §2.4의 다른 입력에서는 두 개의 포화 독립집합이 있으며 δ∈(0,0.0563)에서 역설이 성립한다고 보고한다. §4는 더 큰 그래프와 greedy 계열로 결과를 확장한다. https://link.springer.com/article/10.1007/s11134-024-09924-z . 여기의 임계값은 해당 논문 인스턴스 값이지 차량 적재율이나 공급률 경계가 아니다.

해석: 원래 선택을 그대로 할 수 있는 행동 집합이 넓어지면 정확한 최적화의 최적값은 나빠지지 않는다(D: 기존 최적해도 여전히 가능). 하지만 greedy의 자동 선택은 새로운 행동을 취하므로 기존의 평균 비용을 보장하지 못한다. 호환 간선 역설은 이러한 정책적 차이의 실증적 수학 반례다. 실제 운송에서 동일 현상이 발생할지 여부는 not found. 후보 확대 실험에서는 기존 후보만 선택하도록 고정한 control arm을 반드시 둔다.

## 4. 안정 판정을 뒤집는 입력 의존성과 경계 조건

### 4.1 동일 평균, 다른 차이 분산(D)

단일 BOM A=1_5에서 임의 i,j에 대한 보존량은
$$W_{ij}(T)=X_i(T)-X_j(T)=W_{ij}(0)+N_i(T)-N_j(T).$$
틱별 공급 a_i(t), 분산 σ_i², 공분산 σ_ij를 가진 시간 방향 i.i.d. 벡터라면
$$\operatorname{Var}(W_{ij}(T)-W_{ij}(0))=T(\sigma_i^2+\sigma_j^2-2\sigma_{ij}).$$
시계열 의존까지 있다면 z_t=a_i(t)-a_j(t), 정상 공분산 γ_z(k)=Cov(z_t,z_{t+k})로
$$\operatorname{Var}\left(\sum_{t=1}^T z_t\right)=T\gamma_z(0)+2\sum_{k=1}^{T-1}(T-k)\gamma_z(k).$$
동일률은 평균 drift를 0으로 만들 뿐이며, 동기 배송·주기 보충·부품별 시차가 있으면 확산 계수가 크게 달라진다. 이 식은 공분산 합을 전개한 직접 계산이고, 단일 BOM 보존식은 https://arxiv.org/pdf/2607.18935 의 특수화다. 실제 29대의 γ_z 또는 해당 장기분산: not found.

균등 Bernoulli p의 경우 공통 난수 사용 확률 ρ인 혼합 모형을 직접 정의한다. 각 틱에 B~Bernoulli(ρ), U~Uniform(0,1), U_i~iid Uniform(0,1). B=1이면 a_i=1[U<p_i], 아니면 a_i=1[U_i<p_i]. 균등 p에서 Cov(a_i,a_j)=ρp(1−p), 따라서
$$\operatorname{Var}(W_{ij}(T))=2p(1-p)(1-\rho)T.$$
ρ=1, 초기 W=0, 수요/라인 무제약이면 모든 틱의 재고가 정확히 0이다. ρ=1이라도 p_i가 다르면 같은 U를 threshold에 사용하므로 평균 불균형 λ_i−λ_j가 그대로 유지된다. ρ는 균등 경우의 상관계수이고 불균등일 때는 공통 도착 모드 선택 확률이다. 이는 합성 입력 설계이지 실제 트럭 상관계수 추정이 아니다.

중요한 정의상의 제한: C6의 더 일반적인 배치 모형은 시간 방향 i.i.d. 유입 및 compact set으로의 유한 기대 복귀로 안정성을 정의하고, §3.2 필요성 논증 마지막에 모든 초기 상태에서 조건이 성립해야 함을 사용한다. 완전 동기 공급에서는 임의 초기 W≠0가 영구히 남아 고정된 하나의 compact 집합으로 모든 초기 상태가 돌아올 수 없을 수도 있다. 따라서 특정 균형 초기 상태에서 0 재고라는 반례를 C6/C12의 전역 안정화 정리 반박이라고 주장하지 않는다. 배치 벡터의 상관 및 초기 invariant class를 명시하라는 적용상 경고다. https://arxiv.org/abs/2607.26894 (§2.3, §3.2, §8); https://arxiv.org/abs/2607.18935 .

### 4.2 직접 스윕(S): 독립→완전 동기, 균등→불균등

T=24,780틱, 4T=99,120틱, 15 seed(1200–1214), 동일 seed별 배열 prefix, 초기 0, 외부 수요 무제한 및 조립 즉시, 실물 폐기 금지. 기말 재고 합 = ΣN_i−5min_i N_i. 아래는 부록 A의 실제 실행 평균(개). 공급량 p_i는 개/틱.

| 공급률 벡터 | ρ | 기말 T | 기말 4T |
|---|---:|---:|---:|
| (.02,.02,.02,.02,.02) | 0 | 112.60 | 287.07 |
| 동일 | .5 | 88.73 | 193.13 |
| 동일 | .9 | 40.80 | 82.27 |
| 동일 | 1 | 0.00 | 0.00 |
| (.02,.02,.02,.02,.018) | 0 | 216.47 | 809.80 |
| 동일 | .5 | 205.00 | 813.53 |
| 동일 | .9 | 195.13 | 786.87 |
| 동일 | 1 | 202.40 | 797.33 |

균등 입력의 경우 상관이 강할수록 차이 확산이 작아진다. 완전 동기이면 경로별 불균형이 사라진다. 반면 한 품목이 .002/틱 부족한 경우, 4개 잉여 품목의 장기 재고 증가 하한은 .008/틱이다. T와 4T에서 선형 항은 각각 198.24, 792.96개이며 표의 마지막 행은 기대 근처다. 상관만으로 평균 불균형을 제거할 수 없다는 결과다. 15개 시드의 관측은 단조성 정리의 증명이 아니며, ρ 변화는 각 셀의 공급 생성 과정을 바꾼 대안 실험이다. 각 스윕 내에서는 임의 소모/폐기/공급 차단을 하지 않았다. 근거: §4.1, 부록 A. 관련 원문 https://arxiv.org/abs/2607.26894 .

### 4.3 유한 창에서 불안정이 가려질 수 있음

예를 들어 W(0)=-100, 순평균 증가가 .002개/틱이면 평균적으로 50,000틱까지 초기 음의 차이가 메워지는 동안에는 |W|가 작아질 수 있다. 이는 24,780틱 판에서 개선처럼 보일 수 있다는 직접 구성(D)이며 실제 초기 재고 추정은 아니다. 초기 차이, 교대 시작 시각, 입고의 phase가 판마다 다르면 안정/불안정 분류의 유한시간 통계량은 편향될 수 있다. 장기 증명과 별개로 X(T)−X(0), 1T/2T/4T 기울기, 동일 주문 서비스 및 총 경계 재고를 확인한다. https://arxiv.org/abs/2607.18935 ; https://doi.org/10.2307/3212352 .

## 5. 안정성을 쉽게 만들지만 문제를 바꾸는 가정

### 5.1 폐기, 수요 손실, 유한 버퍼

폐기 D_i(t)가 허용된 모형의 보존식은 X(T)=X(0)+N(T)−AM(T)−D(T)이다. 따라서 필요한 장기 흐름 조건이 Aμ+d=λ로 변한다. (D) 단일 BOM에서 모든 잉여를 버리면 조립 재고는 작아질 수 있으나 처리량은 여전히 병목 입력을 초과하지 못한다. 수요 취소도 B(t)를 줄이지만 고정된 외부 주문을 모두 서비스한 것이 아니다. 그 행동이 실제 허가된 경우에만 본래 장부에 포함하고, 그렇지 않으면 대안 실험으로 표시한다.

Nguyen–Bušić(2026), III 일반 reneging의 반대 증거(P): Y topology 사례에서 평균 이탈률이 같더라도 개별 독립 이탈과 전체 클래스 일괄 이탈은 매칭 가능한 이탈 자원의 결합률을 달리한다. §3.2에서는 정확한 이탈 법칙을 알 필요가 있으며 단순 평균으로 안정 여부를 판단할 수 없음을 보여준다. §6.2의 MaxWeight 계열은 충분히 작은 ε가 필요하지만 유효한 사전 상한은 제공하지 않고 관측을 통한 조정 방식을 제안한다. ε를 너무 작게 하면 안정화에 유리한 대신 큐 복귀 시간 경계가 커질 수 있다. https://arxiv.org/abs/2609.15532 . 실판에서 폐기율/이탈 분포 및 이 모형의 보정: not found.

유한 버퍼에는 별도 진실이 있다. 재고 상한이 자동 생산 중단 또는 상류 차단을 유발하면 관측 큐가 bounded이지만 외생 공급 고정 조건이 깨진다. 부품 생산 손실, 대기 시간, 주문 backlog를 숨기면 안 된다. C8의 두 입력 조립 모형은 차단과 기아를 명시한다. https://doi.org/10.1016/j.ejor.2003.09.011 . 따라서 물리 재고 상한에 의한 안정화라고 부르려면 차단된 공급과 주문 서비스 손실까지 별도로 보고해야 한다.

### 5.2 보상 regret가 작다는 결과는 TAKT 장부의 작은 손실을 뜻하지 않는다

Gupta(2024), Operations Research, §1과 §6.2: 각 자원에 보상 0인 단독 폐기 구성, 정적 LP의 GPG 비퇴화 가정, 저장 가능/불가능 자원 구분이 있는 유한지평 모델이다. 정해진 선형 매칭 보상에 대한 오프라인 최적 benchmark 대비
$$\operatorname{Reg}(t)=E[\operatorname{OPT}(A_t)-r^\top M_t].$$
여기서 A_t는 t까지의 외생 자원 도착 누계, M_t는 실제 매칭 수, r은 구성별 보상이다. 저장 가능한 자원과 즉시 소멸 자원이 한 구성에 섞이지 않을 때 O(1/ε0) anytime regret를 보이지만 혼재하면 O(log t)이며 어떤 인스턴스에서 Ω(log t) 하한도 증명한다. 이 하한은 논문의 보상 목적과 비교 benchmark에 관한 것이다. https://arxiv.org/pdf/2112.04622 ; https://doi.org/10.1287/opre.2022.2400 . 29대에서 소멸하는 운송 시간 슬롯을 이 모델과 동일한 자원으로 취급할 수 있는지는 미검증이며, 실판 장부 regret로 바꾸는 정리는 not found.

Kerimov 등(2024)의 ε 일반위치 gap이 작아지면 불가피한 regret 및 재최적화 간격의 차수가 1/ε인 결과도 같은 경고를 준다. https://doi.org/10.1287/mnsc.2021.01215 . Mathieu 최신 v3 초록은 비전사 support의 흐름에 ε 근접하면 큐가 Ω(1/ε) 이상이라고 보고한다. 원문 v3 직접 열람 실패로 상수와 정리 번호는 not found; https://searcharxiv.org/abs/2607.18935 ; 원문 v2 https://arxiv.org/abs/2607.18935 . slack=0에 근접한 실판에서는 아주 작은 평균 잔차가 있더라도 빠른 회복을 가정하지 않는다.

### 5.3 지평과 원래 장부가 다르다

실판 J의 일부는
$$J=\sum_p c_p^{idle}\sum_{t=0}^{T-1}1[\text{수요 있음, 자재 부족으로 착수 불가}]+\sum_{w:c_w<T}c_w^{late}q_w(c_w-d_w)^++J_{truck}+J_{holding}+\cdots.$$
c_w는 완료 틱, d_w는 납기 틱, q_w는 제품 수량, c^{late}는 비용/(제품·틱). 완료 전인 작지는 현재 장부의 해당 지각 항에 0으로 들어간다. 정확한 포함 경계와 다른 항은 엔진의 원래 규칙을 그대로 사용. OTIF 분모는 d_w∈[0,T)인 작지 수, 분자는 그중 납기 이내 실제 완료한 작지 수이다. 근거: P1 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; P2 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md .

직접 반례(D): 수량 1이고 납기 T−10인 한 작지가 팔 A에서는 T−1에 완료되고 팔 B에서는 열려 있다고 가정. A의 지각 비용은 9c^{late}, B는 0이고 둘 다 이 주문의 OTIF 분자 기여는 0이다. 따라서 B가 재고를 일부 적게 소비하거나 마감 후로 늦추는 것이 이 장부 항에 유리하게 보일 수 있다. 전체 J의 순위는 다른 항에 달렸다. 열린 주문의 누적 지연은 별도 진단으로 출력하되 원래 J에 더하지 않는다. 별도 terminal charge를 시험할 경우 명시된 대안 장부이지 이번 비교가 아니다.

## 6. 29대 용량 실험 — 평균이 같아도 출발 위상이 다르면 서비스가 달라진다

### 6.1 실판이 아닌 독립 추상화(S)

일반 보고서의 R=200/290/360 부족 우선순위/상한 비교를 반복하지 않고, **용량이 같은데 배송 시각만 달라지는 반례**를 추가한다. 29개 차량 각각이 R틱마다 하나의 1부품 운송 기회를 얻는 가상 슬롯 모델, lead 120틱, 초기 조립 재고 각 품목 4, 상류/이동 중 0. 주기는 240, 290, 480틱. 동일 29대를 고정하고 완전한 주기만 사용하여 양팔의 총 슬롯 수 29 floor(T/R)를 맞춘다. 분산 팔에서는 각 주기의 29개 슬롯이 floor(jR/29) 시각에, 집중 팔에서는 주기 시작 시점에 29개가 같이 열린다. 출발한 화물은 120틱 뒤에 도착한다. R≥120이라 한 차량이 같은 주기 내 중복 운송하지 않는다. 이 슬롯은 합성 가정이며 법정 운전·휴식/도로·도크·적재가 구현된 실차 스케줄이 아니다.

수요: 매 틱 독립 Bernoulli .02 작지, 각 작지는 1키트, 공개+120틱 납기, FIFO 및 한 틱 최대 한 배치 즉시 완료. 두 팔의 외부 공급·수요 tape 동일. 공급은 (iid) 독립 .02씩, (joint) 다섯 품목 완전 공통 Bernoulli .02, (skew) 공통 U에 처음 네 품목 .02, 마지막 .018 threshold. 공급 시나리오 간 차이는 명시적 대안으로 분리한다. 슬롯마다 조립재고+운송 중 재고가 최소인 공급 가능한 품목 선택, tie는 슬롯 순환. 두 팔의 이 규칙은 동일하다. 상류 생산을 정지·삭제하지 않고, 폐기·수요 취소 없음. 본 조사는 이 임의 수치들을 실제 보정치로 선택하지 않았다. 원래 판의 법/장부는 건드리지 않는다.

최대 배송 기회율 C=29/R(부품/틱), 이상적 키트율 C/5. 수요 .02에 대하여 R=240은 .120833> .10 부품/틱, R=290은 .10으로 경계, R=480은 .0604167<.10으로 불가능한 영역이다(D). skew에서는 공급5=.018 때문에 용량이 충분해도 서비스율≤.018이다. 유한판 초기재고 4 및 배송 지연과 마지막 주기의 끝 효과가 있으므로 평균 용량을 정확한 T의 처리량으로 등치하지 않는다. 유사한 장기 용량 논리의 근거 C12 https://arxiv.org/abs/2607.18935 ; C6 https://arxiv.org/abs/2607.26894 . 이 모형 수치의 원천: 부록 B.

### 6.2 스윕 결과: 270회, 15짝×9 조건×2팔, 물질수지 확인

각 셀 15개 시드 평균, 분산/집중 순서. idle=수요가 있는데 자재가 없어 착수 못 한 틱 수, late=닫힌 작지 지각 주문-틱 합, OTIF=시드별 분모의 비율 평균 %, H=상류+조립+운송 중 재고의 시간평균(개), trips=실제 운송 시작 회수, B=기말 미완료 작지 수. T=24,780. 수치 반올림은 소수 첫째 자리. 고정 장부의 단위에 맞추기 위한 측정량이지 합성 모형의 전체 화폐 비용이 아니다.

| 공급 | R | 팔 | 완료 | B | idle | late | OTIF % | H | trips |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| iid | 240 | 분산 | 473.0 | 17.7 | 18610.5 | 284788.7 | 28.6 | 100.3 | 2470.5 |
| iid | 240 | 집중 | 470.0 | 20.7 | 20089.9 | 323199.9 | 22.1 | 109.4 | 2447.5 |
| iid | 290 | 분산 | 472.7 | 18.1 | 18722.8 | 286264.6 | 28.1 | 100.7 | 2426.6 |
| iid | 290 | 집중 | 468.3 | 22.4 | 20370.6 | 332133.1 | 20.9 | 111.8 | 2401.4 |
| iid | 480 | 분산 | 299.0 | 191.7 | 24080.9 | 1370502.9 | 1.8 | 502.9 | 1477.3 |
| iid | 480 | 집중 | 294.0 | 196.7 | 24195.7 | 1388093.5 | 1.1 | 516.3 | 1450.0 |
| joint | 240 | 분산 | 479.9 | 10.9 | 9103.9 | 123072.7 | 66.7 | 76.5 | 2457.7 |
| joint | 240 | 집중 | 478.9 | 11.9 | 9977.3 | 135261.0 | 63.2 | 79.6 | 2438.1 |
| joint | 290 | 분산 | 476.1 | 14.6 | 15555.2 | 188868.7 | 42.3 | 93.5 | 2395.1 |
| joint | 290 | 집중 | 473.2 | 17.5 | 16850.1 | 214958.7 | 35.7 | 100.1 | 2373.1 |
| joint | 480 | 분산 | 298.7 | 192.0 | 24066.3 | 1376238.7 | 1.8 | 519.4 | 1475.6 |
| joint | 480 | 집중 | 293.9 | 196.8 | 24194.3 | 1388686.7 | 1.1 | 531.4 | 1449.7 |
| skew | 240 | 분산 | 444.9 | 45.8 | 18685.9 | 414759.8 | 26.8 | 126.8 | 2408.7 |
| skew | 240 | 집중 | 442.0 | 48.7 | 19736.2 | 446700.9 | 22.0 | 135.1 | 2389.8 |
| skew | 290 | 분산 | 444.8 | 45.9 | 19611.0 | 423710.1 | 23.1 | 129.1 | 2370.7 |
| skew | 290 | 집중 | 440.1 | 50.7 | 20732.3 | 461306.7 | 17.7 | 139.4 | 2349.9 |
| skew | 480 | 분산 | 298.7 | 192.0 | 24066.3 | 1376255.2 | 1.8 | 493.7 | 1475.6 |
| skew | 480 | 집중 | 293.9 | 196.8 | 24194.3 | 1388686.7 | 1.1 | 505.7 | 1449.7 |

기말 전체 재고 Z_T 및 위치별 재고(조립/상류/이동 중):

| 공급 | R | 분산 Z_T (조립/상류/이동) | 집중 Z_T (조립/상류/이동) |
|---|---:|---|---|
| iid | 240 | 134.6 (119.9/9.1/5.6) | 149.6 (117.5/32.1/0) |
| iid | 290 | 136.3 (83.3/53.0/0) | 157.9 (79.7/78.2/0) |
| iid | 480 | 1004.6 (2.3/1002.3/0) | 1029.6 (0/1029.6/0) |
| joint | 240 | 95.7 (72.1/17.3/6.3) | 100.7 (63.7/36.9/0) |
| joint | 290 | 114.3 (34.5/79.9/0) | 129.0 (27.1/101.9/0) |
| joint | 480 | 1001.3 (1.9/999.4/0) | 1025.3 (0.1/1025.3/0) |
| skew | 240 | 220.0 (198.1/15.9/6.0) | 234.7 (199.8/34.9/0) |
| skew | 290 | 220.7 (166.7/53.9/0) | 244.3 (169.6/74.7/0) |
| skew | 480 | 951.0 (1.9/949.1/0) | 975.0 (0.1/974.9/0) |

모든 270회에서 품목별 기말 보존식 Z_i(T)=4+Σg_i−M을 assert로 검증했다. 각 비교의 집중−분산 차이와 15짝 Student t 95% 평균차 구간 반폭(탐색적, 다중 비교 보정 없음)은 다음과 같다.

| 공급 | R | Δidle 틱 | Δlate 주문·틱 | ΔOTIF %p | ΔH 개 | Δtrips 회 |
|---|---:|---:|---:|---:|---:|---:|
| iid | 240 | 1479.4±872.8 | 38411.2±7648.3 | −6.5±3.2 | 9.1±1.4 | −23.0±1.9 |
| iid | 290 | 1647.8±992.2 | 45868.5±8689.1 | −7.2±3.5 | 11.1±1.6 | −25.2±0.9 |
| iid | 480 | 114.8±79.4 | 17590.7±2258.6 | −0.8±0.4 | 13.4±0.4 | −27.3±0.5 |
| joint | 240 | 873.4±360.7 | 12188.3±6524.2 | −3.5±1.7 | 3.1±1.5 | −19.6±4.0 |
| joint | 290 | 1294.9±533.5 | 26090.0±9453.5 | −6.6±2.7 | 6.6±2.0 | −22.0±1.9 |
| joint | 480 | 128.0±82.3 | 12448.1±5143.8 | −0.7±0.3 | 12.0±1.2 | −25.9±1.2 |
| skew | 240 | 1050.3±497.2 | 31941.1±6517.3 | −4.8±2.0 | 8.3±1.4 | −18.9±4.0 |
| skew | 290 | 1121.3±590.7 | 37596.5±7724.7 | −5.4±2.1 | 10.4±1.6 | −20.8±2.4 |
| skew | 480 | 128.0±82.3 | 12431.5±5145.9 | −0.7±0.3 | 12.0±1.2 | −25.9±1.2 |

해석(S/D):
- iid 240, 집중 팔은 조립 기말 재고가 오히려 작아지지만 정시율 및 전체 재고가 더 나쁘다. 이는 조립 재고 하나로 안정성을 판정하는 기준의 직접 반례다.
- joint 240은 iid 240과 평균 공급률이 같다. 공급 상관을 바꿨을 때 분산 팔 OTIF가 28.6→66.7%인 것은 동일한 평균 λ로는 유한 서비스 성과를 설명할 수 없음을 보여준다. 시나리오 간 비교는 동일 외부 공급 tape가 아니므로 정책 승리로 판정하지 않는다.
- R=480, joint와 skew의 서비스가 거의 같아지는 현상은 공급5 부족이 사라진 것이 아니라 차량 용량이 더 낮은 상한으로 병목을 덮는 경우다. 이는 capacity-limited regime의 null contrast로 기록한다. 동일한 1T 결과만으로 공급 불균형의 장기 영향이 없다고 결론 내리면 안 된다.
- 집중 팔은 같은 슬롯 수를 가지고 있어도 공급이 준비되지 않은 슬롯이 많아 실제 운송 회수가 줄어든다. 기회 수가 같다는 것과 실제 운송량이 같다는 것은 별개다. 두 팔의 실제 운송량을 의도적으로 동일하게 만든 별도 시험은 이번에 실행하지 않았다(not found).
- 이 합성 모형의 실제 출발 위상은 프로젝트에서 승인된 레버가 아니며 차량을 한꺼번에 보내는 행위가 합법인지·도크가 감당할지는 not found. 실제 29대 배차에는 원래 가능 행동만 허용.

모든 수치 근거는 부록 B의 직접 실행. 외부 문헌과의 관련성은 C3의 정책/네트워크 역설 https://doi.org/10.1007/s11134-024-09924-z 와 C6의 배치 입력 https://arxiv.org/abs/2607.26894 이며, 어느 쪽도 이 수치를 발표한 것은 아니다.

### 6.3 기존 장부에 대한 반증은 조건부로만 가능

P2의 Leipzig 예시 정지 100 G/공장·틱과 지각 5 G/(제품·틱)을 합성 iid R=240, 집중−분산의 차이에 곱하면 축약 장부는
$$\Delta J_{red}=100(1479.4)+5(38411.2)=339996\ \text{G}$$
악화(반올림 표에 기반한 계산). 이는 실제 29대 판의 금액이 아니다. 실제 전체 장부는
$$\Delta J=\Delta J_{red}+\Delta J_{wage}+\Delta J_{fuel}+\Delta J_{depr}+\Delta J_{holding}+\cdots.$$
합성 팔에 동일 임금/감가를 가정하고, 위치와 무관한 비음수 holding 단가 h G/(부품·틱), 운송 회당 추가 변동비 f G/회만 가정하는 별도 단순 장부라면
$$\Delta J\approx339996+9.1(24780)h-23f.$$
이 경우 f>(339996+225498h)/23일 때만 집중 팔의 전체 비용이 낮아질 수 있다. h=0의 산술 분기점은 약 14,782.4 G/회이다. 이것은 원래 장부가 아니라 명시적 가정으로 계산한 임계 민감도, 실제 f·h는 not found. 위치별 보관비가 다르거나 투어별 변동비가 달라지면 이 식도 바뀐다. 정시율 계약은 별개라 비용이 낮아져도 정책 채택이 보장되지 않는다. P2 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md 및 본 보고서 직접 도출.

실판의 전체 비용 개선 또는 악화 입증: **not found**. 표의 축약 계산을 전체 장부로 바꾸지 않는다.

## 7. 실제 29대 판: 이미 존재하는 내부 실패 및 미확인 사항

GitHub master의 전체 재귀 tree를 connector로 확인했다(응답 truncated=false, 1,358 entries; 상위 gitlink 3개: Ontology_Agent_Soloution, Testing_AI_agents_for_public_use, platform_all). Leipzig 관련 파일명·factory_automation·board_facts·summary.json·v1305·logistics805 검색의 대상 결과는 P2/P3 두 내부 보고서뿐이었다. 엔진, 실제 BOM 수량, 실행 가능한 board, 원시 event 및 paired summary.json은 찾지 못했다. 이는 해당 master 추적 경로에서의 조사 한계이지 엔진이 어디에도 없다는 주장이 아니다. 별도 저장소/gitlink/SSD는 이번에 접근 및 실행하지 않았다. 조사한 저장소: https://github.com/moobaek/Testing_AI_agents_for_public_use/tree/master . 실제 법 준수와 새 정책의 실판 결과 역시 not found.

P2/P3는 직접 읽은 내부 잠정 측정이다. 실패 수치를 별도 출처로 분리한다.

| 이미 시험한 변경 | 부정적 또는 null 증거 | 출처 |
|---|---|---|
| 보충 가치 순위+공통 예측 켬 | 총비용 +24.3% [16.6,32.3], 정시율 −4.2%p, 상류 C/D/F 하차 2935→50 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md |
| 정지 배점 0→1 | 총비용 +26.8% [18.3,36.5], 정시율 −13.7%p, 남부 A 필수 4자재 하차 6965→352 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md |
| 점수의 예측창 | 960틱인데 HE→F→A 하차 시작 최소 1066틱; 상류 투입 가치도 조립으로 전달되지 않는 간선이 있음 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md |
| 29대 복귀→머무름, 15짝 | OTIF +3.06%p [2.07,4.11], 총비용 +3.27% [−2.31,8.82], 비용 개선 미확인; 도크 대기 277868→480479틱, 가용 0대 틱 90.35%→90.16%; 계약 v2 비용 상한 및 새 막힘 미충족 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
| 29→30대 복귀, 같은 15짝 | 총비용 +2.09% [−.14,4.47], 비용 방향 미상; 원래 축약 비용 예측 −31672 G에 실제 평균 +118287 G로 방향 불일치, 계약 미충족 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |

공장간 하차 증가가 최종 조립 키트 완료로 얼마나 연결되었는지 P3도 미확인이라고 기록한다. 따라서 상류/조립 부족 이동 여부를 계측할 실증 필요성이 있다. P2/P3가 보고한 비용 예측 실패는 우리 질문의 중요한 선행 부정 결과이지만, VQML을 구현한 뒤의 실패나 논문 자체의 재현 실패라고 과장하지 않는다.

### 7.1 합법 용량의 검사

29×24780=718620 트럭-틱 총 예산(D). 실제 가능한 운송 벡터의 집합 R_29는 가용 차량, 노선, 적재, 이미 예약된 화물, 상하차·도크, EU 운전/휴게/휴식 및 다른 법 감사에 의해 달라진다. 평균 후보 LP 완화:
$$\sum_b\tau_b z_b\le29,\quad v=\sum_b \ell_b z_b,\quad z_b\ge0$$
에서 τ_b=실제 트럭-틱/투어, ℓ_b=하차 품목 벡터(개/투어), z_b=투어/틱, v=개/틱. 겹친 상태를 중복 시간으로 더하지 않는다. 단일 BOM 수요율 d이면 v_i≥A_i d가 필요하고, 상류 공급 g_i≥A_i d 및 생산 가능률≥d도 필요하다. 전 경계에서 외생 공급이 계속 누적되는 경우 단순 배송 보류만으로 보존식을 해결할 수 없다. LP 해가 불가능하면 해당 평균 목표가 불가능하다는 상한 검사로 쓸 수 있으나, 해가 존재해도 시간창 feasible인지는 별개다. 29대 합법적 전체 capacity polytope 수치: not found. 참고: C12 https://arxiv.org/abs/2607.18935 ; P2 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md .

EU 법 근거: Regulation (EC) 561/2006 통합본, Arts. 6–8, https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 . 기존 판의 구현된 8종 법 위반 검사와 도로 감사 및 모든 기존 제한을 그대로 유지한다. 프로젝트의 연속 운전 540틱, 일일 운전 1080틱, 휴게 90틱, 일일 휴식 1320틱(P1)은 이 구현의 예시이며 법 전체의 완전한 요약이 아니다. 용량 스윕에서 위반을 허용해 얻은 개선은 정책 실패로 표시한다.

## 8. 유한 기간의 적용 반증: 실판 실행 전 등록할 실험

### 8.1 고정 조건과 공통 난수의 실패 가능성

기준팔: 현행 29대, EDD 및 모든 기본 정책, 시작 상태·외부 주문·공급 생성 규칙·법/도로/도크 제약·고정 장부·판정 계약 v2 유지. 비용 허용 상한·정시율 마진·새 막힘의 정확 수치는 이 자료 범위에서 not found, 임의로 완화하지 않는다. 계측만 먼저 붙여 기준판 물리 상태 hash가 동일한지 검사한다. 근거 P1/P3 위 URL. 각 정책 비교에서 외부 주문 수·수량·release/due 및 외부 공급 tape 해시가 동일해야 한다.

Glasserman–Yao(1992)의 CRN 분산식:
$$\operatorname{Var}(J_B-J_A)=\operatorname{Var}(J_B)+\operatorname{Var}(J_A)-2\operatorname{Cov}(J_A,J_B).$$
공통 난수는 Cov>0일 때 독립 짝보다 분산 감소 효과가 있고, Cov<0이면 반대다. 같은 seed만 넣었는데 배차 이벤트 순서가 달라지면서 외부 주문 난수까지 다른 호출에 배정되는 경우도 있다. CRN 보장에는 사건 시각의 단조성·연속성 등의 조건이 중요하다. https://doi.org/10.1287/mnsc.38.6.884 . 따라서 난수 스트림을 주문/공급/공장 고장/도로 등 외생원 및 안정적 사건 키 기준으로 분리해 실제 동일 외생 사건을 검사하라는 것은 본 조사 제안이다. 정책에 의해 생성되는 내부 사건은 외부 tape와 분리하여 기록한다.

짝 차이 d_s=J_B(s)−J_A(s), 표본 평균과 t구간
$$\bar d=n^{-1}\sum_s d_s,\quad \bar d\pm t_{n-1,.975}s_d/\sqrt n.$$
기존 계약이 부트스트랩 등 다른 방식을 정했다면 계약 방식을 그대로 사용한다. 부록의 t구간은 탐색적 요약일 뿐 실제 판정 계약의 대체가 아니다. seed 선택·여러 레버의 반복 탐색이 같은 검증 시드를 오염시키지 않도록 탐색과 최종 검증을 분리한다. 일반적인 통계 산술 및 CRN 근거: https://doi.org/10.1287/mnsc.38.6.884 .

### 8.2 반증 팔(H): 원본 기준과 대안 입력을 섞지 않기

| 팔 | 시험할 반증 | 원본에서 유지할 것 |
|---|---|---|
| A0 | 계측만; 재고 보존, 공급·소비·운송 위치·주문 closure의 hash 점검 | 모든 정책/수요/공급·법 |
| B | 실제 5종 BOM 환산 후 부족 우선순위, 현재 합법 후보 집합 안에서만 변경 | EDD·주문·생산·차량 규칙 |
| C | B에 운송 시점/도크 분산 후보를 추가; 원래 후보만 선택 가능한 팔도 둠 | 합법성이 유지된 기존 후보, 29대 |
| D | 실측되는 공유 BOM 경쟁이 있을 때에만 가상 예약 vs 즉시 착수 | 허용 BOM/수량/수요, 임의 실물 지연 금지 |
| E | 29대 배송 용량 민감도: 실제 허용되는 시간·도크 기회의 하한/기준/상한 | 외부 수요와 공급 tape, 장부, 법; 물리 제약을 바꾸면 별도 대안 |
| F | 외생 유입의 균형/불균형 및 교대·상관 replay: BOM 환산율 1, .9, 1.1 등 합성 격자는 명시된 대안으로만 | 동일 replay 입력 내 팔끼리 비교, 본래 판의 외부 주문·공급은 바꾸지 않음 |
| G | 1T 판정 유지, 2T/4T 연장 진단 및 초기상태 민감도 | 연장 기간 생성 규칙 사전 선언, 원판 1T 결과는 그대로 |

측정할 반증 통계량:
- 공급사·운송 중·조립·WIP별 X(t), Z(t), 공급 중단/거절/폐기/반송과 실제 물질수지 residual. 제조 변환은 실제 순소비 행렬로 검증.
- 각 작지 및 공장에 대해 부족 집합 K_w(t)={i: X_i(t)<BOM_{iw}} (예약의 이중 계상 방지). 부족 품목 수가 아니라 동일 작지가 부족한 품목만 바뀌었는지 기록한다. 이전/현재 부족 집합 전이 행렬과 각 막힘의 지속시간을 추가.
- rank, 좌영공간 W, N_i−N_j의 평균과 장기분산/교대별 공분산, 계획 도착과 실제 도착, 실제 합법 선택 후보 개수와 미선택 사유.
- 미완료 due-in-horizon 수량·시간, 생산 착수 및 완료, OTIF 분모·분자, 기존 장부 항별/전체, 법 위반 및 새 막힘. 총 재고가 준 만큼 완료량이 늘어났는지 확인.
- 1T 끝의 개선이 초기 재고 소비나 마감 후로 밀어낸 주문 때문인지 보기 위한 같은 초기 상태와 2T/4T 연장. 이것은 판정 장부를 변경하지 않는 추가 진단이다.

위 설계는 보존식(C12), 배치/생성 모델(C6), 기존 장부(P1–P3), CRN(C9)의 결합 제안이다. 출처: https://arxiv.org/abs/2607.18935 ; https://arxiv.org/abs/2607.26894 ; https://doi.org/10.1287/mnsc.38.6.884 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

### 8.3 가설을 반증하는 기준

| 주장 | 반증/보류 조건 |
|---|---|
| H1: 외생 독립 불균형이 누적 | N_i−N_j와 관측 X_i−X_j 보존이 맞는데도 독립·평균 drift 예측과 불일치하면 외생 모델 적용을 기각/수정. 추가 유출/상관/공급 차단을 검사. 독립성 및 장기 평균을 확인하지 않고 1T 잔량만으로 정리를 기각하지 않는다. |
| H2: 부족 순위로 실제 전체 안정화 | 조립 재고만 줄고 S+L+X+WIP의 적절한 단위별 총량 또는 미완료 수요가 증가하면 전체 안정화 주장을 기각. 서비스 개선은 별도 판단. |
| H3: 가상 큐는 실제 실행 가능 | 존재하지 않는 BOM·미공개 작지·음수 실물·미준비 화물·불법 운전·도크 초과·29대 초과가 필요하면 해당 정책 기각. |
| H4: 밸런싱이 경제적 이익 | 고정 전체 장부, 정시율 마진, 법 및 새 막힘을 기존 계약 그대로 평가. 위반하면 채택 실패. 비용 방향 불명은 보류. 합성 축약 장부로 실제 승리라고 하지 않는다. |
| H5: 안정성이 유한 지평의 이익을 설명 | 1T 서비스 개선과 2T/4T 선형 재고·backlog 성장 병존이면 유한 이익만 인정, 장기 안정 주장 기각. 용량 포화가 이론적 불균형을 덮는 경우 별도 원인 기록. |
| H6: 동일 λ와 C면 정책 효과도 동일 | 출발 위상·동시 도착·상관 변경에서 유의한 서비스 차이가 나타나면 λ,C만으로 예측하는 실판 적용 모형 기각. §6의 합성 반례는 이미 해당 단순 가설을 반증. |

이것은 모델의 적용 범위를 반증하는 기준이지 가정을 만족하는 수학 정리 자체의 반증 실험이 아니다.

## 9. 공개 자료, 재현 가능한 최소 인스턴스 및 미발견 항목

| 항목 | URL 또는 생성 방법 | 상태 |
|---|---|---|
| 5-cycle fluid 증명 | https://arxiv.org/pdf/1511.04282 ; E={12,13,24,35,45}, §3.2 λ(ε), 우선순위 배열은 부록 A | 원문 및 독립 실행 |
| 유연성 역설 정확 계산 | https://link.springer.com/article/10.1007/s11134-024-09924-z ; K4-(3,4), K4, §3.5 확률 벡터 δ=.01,.05,.081,.09 등, 동일 도착열 FCFM | 공개 원문 확인; 이번에 별도 수치 실행 안 함 |
| 2026 candy | https://arxiv.org/pdf/2607.18935 ; https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html ; https://github.com/balouf/stochastic_matching | 공개 증명/코드 위치, 기존 일반 보고서에 수치 포함 |
| 보상·혼재자원 lower bound | https://arxiv.org/pdf/2112.04622 (§6.2와 부록); 구성 (1,2),(1,3), 보상 5,1, 클래스1 저장, 2·3 즉시 소멸 | 공개 증명; 별도 저자 시뮬레이션 소스 not found |
| 생성/배치 및 reneging | https://arxiv.org/abs/2607.26894 ; https://arxiv.org/abs/2609.15532 | 웹 본문 확인, III 저자 재현 코드 not found |
| 2026 최신 v3 세부 정리 재현 | https://arxiv.org/abs/2607.18935v3 ; https://searcharxiv.org/abs/2607.18935 | 직접 원문 not found, 보조 초록만 |
| 동기·불균형 5종 스윕 및 추상 29대 | 이 파일의 부록 A/B | 직접 실행, 공개 독립 수치 생성기 |
| 실제 29대의 새 배차 팔과 전체 비용/계약 | https://github.com/moobaek/Testing_AI_agents_for_public_use/tree/master | not found / 미실행 |
| 실제 자동차 각 공장의 독립·상관 도착률과 5종 BOM 안정성 재현 연구 | 이번 공개 문헌 검색 범위 | not found |
| 최신 일반 정리의 정식 오류·철회·독립 재현 실패 보고 | 이번 공개 문헌 검색 범위 | not found |

최소 인스턴스 생성 시 반드시 기대 실패를 포함한다. 5-cycle은 위 배열로, 5종 단일 BOM은 5×1 all-ones로, 공급 상관은 부록 A의 Bernoulli mixture로 만든다. LP positivity/rank 검사는 소비 가능한 간선에만 하고 no-op·폐기·가상 수량 열을 몰래 추가하지 않는다. FCFM 역설을 재생할 때는 큐의 총량뿐 아니라 클래스 도착 순서를 저장하는 FIFO word 구현을 사용하며, warm-up·종료 절단 민감도와 여러 시드를 기록한다. 공개 소프트웨어에서 정확한 policy API, tie-break, 버전은 먼저 확인할 것(이번에 설치/실행하지 않음). https://github.com/balouf/stochastic_matching .

## 부록 A. 5-cycle 및 5종 상관 스윕 — 이번에 실행한 핵심 코드

다음 코드와 부록 B가 수치표의 1차 출처이다. 별도 GitHub 파일은 생성하지 않는다. Python/NumPy/Numba, 각 블록 독립 실행 가능. T, seed, 초기 상태, epsilon, tie-break를 공개한다. 실제 시뮬레이터와 코드 공유 없음.

~~~python
import numpy as np
from numba import njit
from itertools import combinations
T=24780
seeds=range(1200,1215)

@njit
def cycle(a,pol,init):
    pref=np.array([[1,2],[0,3],[0,4],[1,4],[3,2]])
    q=np.zeros(5,np.int64); q[4]=init
    out=np.zeros(4)
    for t,i in enumerate(a):
        x,y=pref[i]
        if pol==1 and q[y]>q[x]: x,y=y,x
        if q[x]>0: q[x]-=1
        elif q[y]>0: q[y]-=1
        else: q[i]+=1
        if t==T-1: out[0]=q[4];out[1]=q.sum()
    out[2]=q[4];out[3]=q.sum()
    return out

E=[(0,1),(0,2),(1,3),(2,4),(3,4)]
A=np.zeros((5,5))
for j,edge in enumerate(E):
    A[list(edge),j]=1
for e in [.1,.2,.3]:
    p=np.array([e/2,e/2,.25-e/8,.25-e/8,.5-.75*e])
    gaps=[]
    for n in range(1,6):
        for ss in combinations(range(5),n):
            I=set(ss)
            if any(set(edge)<=I for edge in E): continue
            N={j for i,j in E if i in I}|{i for i,j in E if j in I}
            gaps.append(sum(p[list(N)])-sum(p[list(I)]))
    a=2*(e/2+.25-e/8)
    alpha=1/(1+2*p[0]/p[2])
    print('cycle',e,'drift',p[4]-a*alpha,
          'rank',np.linalg.matrix_rank(A),
          'flow',np.linalg.solve(A,p),'gap',min(gaps))
    for init in [0,1000]:
        vals=[]
        for s in seeds:
            x=np.random.default_rng(s).choice(5,4*T,p=p)
            vals.append([cycle(x,pol,init) for pol in [0,1]])
        print(init,np.round(np.mean(vals,axis=0),1))

for p in [[.02]*5,[.02,.02,.02,.02,.018]]:
    for rho in [0,.5,.9,1]:
        vals=[]
        for s in seeds:
            r=np.random.default_rng(s)
            u=r.random((4*T,5));c=r.random(4*T);b=r.random(4*T)<rho
            a=np.where(b[:,None],c[:,None],u)<p
            ns=np.array([a[:h].sum(0) for h in [T,4*T]])
            vals.append(np.sum(ns-ns.min(1)[:,None],1))
        print('corr',p[-1],rho,np.round(np.mean(vals,axis=0),2))
~~~

## 부록 B. 추상 29대 위상 스윕 — 이번에 실행한 코드

완전한 주기 수만큼 양팔 슬롯 수 동일, slot별 tie 고정, 공급과 수요 배열 재사용. 출발 후 120틱 뒤 도착. FIFO 및 수요 존재 시 1작지/틱 최대 처리. 재고합 H는 모든 틱에서 상류+조립+운송 중의 샘플 평균. 기말 보존 assert는 전체 270회 통과. 정책별 차이 구간은 반폭 2.1447867 × 짝 표준편차/√15. 실제 차량 법/도로, 실물 배치 시간, 원래 완전 장부는 이 코드에 없음.

~~~python
import numpy as np
from numba import njit
T=24780
seeds=range(1200,1215)

@njit
def transport(g,d,R,burst):
    T=len(d);L=120
    src=np.zeros(5,np.int64)
    dest=np.full(5,4,np.int64)
    flight=np.zeros(5,np.int64)
    a=np.zeros((T+L+1,5),np.int64)
    due=np.zeros(T,np.int64)
    slots=np.zeros(T,np.int64)
    for k in range(T//R):
        for j in range(29):
            slots[k*R+(0 if burst else j*R//29)]+=1
    nD=nC=on=den=idle=late=trips=hold=slot=0
    for t in range(T):
        src+=g[t];dest+=a[t];flight-=a[t]
        if d[t]:
            due[nD]=t+120;nD+=1;den+=int(t+120<T)
        if nC<nD:
            if dest.min()>0:
                dest-=1
                late+=max(0,t-due[nC])
                on+=int(due[nC]<T and t<=due[nC])
                nC+=1
            else: idle+=1
        for j in range(slots[t]):
            k=-1;best=10**9
            for i in range(5):
                v=(slot+i)%5;pos=dest[v]+flight[v]
                if src[v]>0 and pos<best:best=pos;k=v
            slot+=1
            if k>=0:
                src[k]-=1;flight[k]+=1;a[t+L,k]+=1;trips+=1
        hold+=src.sum()+dest.sum()+flight.sum()
    total=src+dest+flight
    assert np.all(total==4+g.sum(0)-nC)
    return np.array([nC,nD-nC,idle,late,100*on/den,
                     hold/T,trips,total.sum(),
                     dest.sum(),src.sum(),flight.sum()])

for name,p,rho in [('iid',[.02]*5,0),
                   ('joint',[.02]*5,1),
                   ('skew',[.02,.02,.02,.02,.018],1)]:
    for R in [240,290,480]:
        vals=[]
        for s in seeds:
            r=np.random.default_rng(s)
            u=r.random((T,5));c=r.random(T);d=r.random(T)<.02
            g=(np.where(rho==1,c[:,None],u)<p).astype(np.int64)
            vals.append([transport(g,d,R,b) for b in [False,True]])
        v=np.array(vals);m=v.mean(0)
        delta=v[:,1]-v[:,0]
        half=2.1447867*delta.std(0,ddof=1)/np.sqrt(15)
        print('29',name,R,'spread',np.round(m[0],1),
              'burst',np.round(m[1],1),
              'D',np.round(delta.mean(0),1),'CI',np.round(half,1))
~~~

## 10. 결론 및 한계

본 보고서는 일반 보고서와 달리 1973년 조립 대기 불안정, 2017년 5-cycle 우선순위 반례, 2024년 유연성 역설과 mixed-resource regret 하한, 2026년 가중 생성 및 이탈 모델의 제한을 중점적으로 사용했다. 5-cycle의 특정 실패를 독립 수치 재생했고, 5종의 균등/불균등·상관과 29대 배송 기회 위상을 직접 스윕했다. 새 실험은 모두 명시적 합성 가정으로 진행했으며 실제 공급률·차량 lead time·초기 재고·운행 주기는 사용자 승인이나 실측으로 보정되지 않았다. 실제 29대의 비용·정시율·법 준수 및 원래 계약을 동시에 통과하는 새 밸런싱 정책은 미검증이다. 실제 엔진에 변경하지 않았다.

**채택 전 결론**: 안정화를 주장하려면 (1) 보존식과 실제 BOM의 선택 가능성, (2) 공급/입고 상관과 초기 상태, (3) 합법적인 시간적 용량, (4) 공급사·운송·조립·미완료 작지 전체 경계, (5) 기존 유한기간 장부 및 판정 계약을 모두 통과해야 한다. 어느 한 항에서만 좋아진 결과는 그 항의 효과로 제한해 보고한다. 프로젝트가 이미 보유한 실패 사례는 이러한 제약의 중요성을 보여주며, 새로운 하이퍼그래프 정책의 실판 적용은 보류해야 한다.

## 11. 이 시각이 우리 사례에서 바꾸는 것 → 지원 출처

| 반대 증거 관점의 변경 권고 | 근거 URL |
|---|---|
| 균등 평균·rank·cone 판정을 실제 독립성/초기 상태/배치 동시성 검사와 분리 | https://doi.org/10.2307/3212352 ; https://arxiv.org/abs/2607.18935 ; https://arxiv.org/abs/2607.26894 |
| 5-cycle 회귀시험으로 안정가능 영역에서도 특정 greedy의 발산을 검사; 단일 BOM에 고의 대기를 일반화 금지 | https://doi.org/10.1214/17-AAP1283 ; https://doi.org/10.1287/opre.2021.0596 ; https://arxiv.org/abs/2607.18935 |
| 호환·배차 후보 추가의 성능 단조성 가정 폐기; 기존 선택을 유지할 수 있는 통제팔 추가 | https://doi.org/10.1007/s11134-024-09924-z |
| 생성·운송·폐기·수요 손실을 가상 매칭과 분리; 잉여를 상류로 옮긴 결과나 주문 삭제를 안정화로 인정하지 않음 | https://arxiv.org/abs/2607.26894 ; https://arxiv.org/abs/2609.15532 ; https://doi.org/10.1016/j.ejor.2003.09.011 |
| 보상 regret와 실판 비용을 동일시하지 말고 slack 경계, 지평 및 열린 작지 진단 | https://doi.org/10.1287/opre.2022.2400 ; https://doi.org/10.1287/mnsc.2021.01215 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 29대에서는 평균 용량뿐 아니라 실제 시간창/도크/법 및 도착 위상으로 반증; 원래 장부 계약 보존 | https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; 이 보고서 부록 B |
| 같은 시드가 외부 사건의 동일성을 보장하는지 확인하고 paired 차이 및 원계약으로 채점 | https://doi.org/10.1287/mnsc.38.6.884 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
| 실제 29대 새 정책 실행 전까지 적용성·경제성 보류 | https://github.com/moobaek/Testing_AI_agents_for_public_use/tree/master ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X002/webgpt.md ; 본 보고서 §7–9 |
