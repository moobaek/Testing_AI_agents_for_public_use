---
id: X006-webgpt-adjacent
question_id: X006
domain: dispatch-loading
source: webgpt-adjacent
title: 재사용 자원의 온라인 매칭 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #6 — 트럭을 일회성 자원으로 보는 점수 대신 재사용 가능성이 실제 선택 순위를 바꿀 근거가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X006 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X006 심화 연구 — 희소한 순회 트럭의 미래 선택권: 택시·응급차·클라우드·동적 최적화의 교차 검증

조사 기준일: 2026-11-28. 범위: 2021–2026년의 이웃 분야 연구 및 공개 구현, 이론의 적용 조건, 독립 반증 시험. 일반 웹 검색 및 GitHub 조회, 독립 Python 계산. Deep Research 미사용.

## 0. 결론 및 기존 조사와의 차이

**판정: 차량의 미래 선택권을 계측하는 것은 채택 후보이나, 특정 경쟁비율 또는 미래 수요 보존 점수의 직접 도입은 기각한다. 이웃 분야에서 더 중요한 변화는 (i) 현재 공개된 요청들의 공동 의사결정, (ii) 자원·위치별 조건부 반환분포, (iii) 불확실성을 다루는 최적화와 실행가능성 검사 분리, (iv) 작은 완전정보 정답지를 훈련 라벨로만 활용하는 방식이다.**

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md (조회 blob SHA 121da7c037218961cbc10cee6f46f7c9f4af5423)는 주기 순위, 상관 선택, 대량 재고, KAD, 16,640개 작은 매칭 사례 및 45개 29대 합성 재생을 이미 분석했다. 이를 다시 쓰지 않고 아래에서는 다른 분야의 동적 가치함수·네트워크 다중 자원·비정상 수요·검열 자료·조합최적화 결합 학습을 다룬다. 세 시드 문헌은 출판사/기관 페이지에서 재확인했으며, 원래 수치를 확대 해석하지 않는다.

이번 독립 시험에서는 8,192개 작은 네트워크와 29대×45개 합성 시나리오에 대해 새로운 목적함수(두 화물의 동시 충족에 보너스)를 명시하고, 총 90개 정수 오프라인 최적화를 실행했다. 고정 훈련분포에서 얻은 미래 수요 가치만으로 배차를 보존하는 정책 V는 세 시나리오 모두에서 평균 성능이 낮았다. 이미 공개된 짝을 공동 선택하는 J는 세 조건에서 평균적으로 나았지만, J에 미래 가치항을 결합한 JV는 훈련분포와 같은 조건에서만 추가 개선했다. **그러므로 보존 점수의 일반적인 우월성은 이 시험에서 반증된다.** 실제 TAKT의 비용 또는 OTIF가 개선됐다는 결과는 아니다(8~10절, 자체 실행).

| 판단 | 이웃 분야에서 가져올 것 | 가져오지 않을 것 |
|---|---|---|
| 확립된 이론의 제한적 사용 | 실제 점유구간, 가능한 선택 집합, 분모가 명확한 비교 | 0.589/0.632를 실제 비용·OTIF 개선율로 변환 |
| 시험 우선 | 공개 화물의 묶음 선택, 위치·차종별 가용성 예측, 예측 실패 감지 | 일정한 트럭틱 가격, 미래 실제 종료시간을 사용한 점수 |
| 검증 도구 후보 | 응급차 커버리지 지도, 구조화 학습+hard feasibility, 시나리오와 시드 분리 | 응급차·택시·GPU 성능 숫자를 공장 목표로 사용 |
| 보류 | 실제 29대 봉인 기준판 동일 장부 재생 | 엔진 및 시드 없이 실제 29대 결과 인증 |

근거: https://doi.org/10.1287/moor.2022.0242 ; https://doi.org/10.1287/opre.2021.0695 ; https://doi.org/10.1145/3534678.3539095 ; https://doi.org/10.1287/trsc.2023.0107 ; https://doi.org/10.1016/j.ejor.2026.08.007 ; 자체 시험 8~10절.

근거 상태 표기: [확립] 동료심사 이론/정의(명시한 모형 안에서만), [실증] 논문 저자의 해당 데이터·실험 결과, [공개 실무] 공식 데이터/공개 코드, [잠정] 프리프린트 또는 내부 측정, [제안] 자체 유도·설계, [not found] 해당 검색·접근 범위에서 확인하지 못함. 공개 논문과 코드의 성능을 이 조사에서 독립 재실행한 것은 아니다. 일부 출판사 본문과 SSRN 전문 및 PDF 화면은 접근 오류가 있어 공개 본문/초록과 별도 원문을 구별한다. 아래의 모형·실험 수치는 자체 가정이며 외부 실증값으로 인용하지 않는다.

## 1. 무엇을 동일하게 비교할 것인가 — 정보, 자원, 경제적 경계

내부 브리프에 따르면 Leipzig는 24,780틱, 1틱=30초(8.604일), 29대 희소 조건에서 빈 복귀 제거 시험이 진행되었다. 빈 복귀 제거 전후 OTIF 차이는 +3.06%p, 총비용 차이 +3.27%로 방향 불확실, 유휴 트럭 0대인 틱 비율은 약 90%였다. 이는 내부 잠정 보고이며 외부 산업 수치가 아니다. 특히 29→40대에서 얻은 2.16 비용단위/트럭틱 평균을 모든 시각과 위치에 적용하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 1.1 재사용 자원은 위치가 있는 상태이고 화물은 재사용 자원이 아니다

[제안] 상태 S_t=(I_t,W_t,L_t,B_t,H_t,Q_t), I=공장 품목별 재고, W=작지·생산, L=자산 위치, B=결합·점유 상태, H=운전·휴식 등 법적 상태, Q=도크/대기. 개체 식별자를 잃지 않는다. 아래 스키마와 식은 설계이며 실제 엔진 필드명은 not found.

| 개체 | 상태와 반환 사건 | 다른 분야 대응 |
|---|---|---|
| tractor i, driver e | 실제 노드, 운행·휴식·정비 상태, 연결 h, 다음 합법적 dispatchable event | 응급차의 승무원/차량 |
| trailer h | 정차별 적재, 질량 kg, 부피 m³, 길이 m, 축군·킹핀 하중, 실제 결합/분리 시각과 위치 | 다중 자원 예약, GPU 유형 |
| freight f | 출발/목적지, release a_f, due d_f, 품목·수량 q_f, 실제 상하역 | 소비되는 주문, BOM 구성품 |
| stop k | 도착, 대기, dock service, unload/load, 출발의 각각의 틱 | 서비스 진행 상태 |
| tour P | 이미 공개된 화물·정차의 순서 및 확정된 부분 | 동적 VRPTW의 route |
| D_{iP},D_{hP} | 배정부터 각 자산의 실제 재배정 가능 사건까지의 틱 | 서비스 시간, rental duration |

정차 후 적재집합 M_k=(M_{k-1}\setminus U_k)\cup A_k, U_k 하역 집합, A_k 상차 집합. 질량 \sum_{f\in M_k}m_f≤W_h^{max}, 체적 \sum v_f≤V_h^{max}; 실제 배치, 접근가능성, 축하중, 연결 제약까지 기존 Legal로 검사한다. 정차 시작 s_{k+1}≥s_k+service_k+travel_{k,k+1}; 대기는 별도 사건 또는 service 구성으로 한 번만 계산. 픽업 이전 배송, release 이전 시작 금지. 트레일러가 도크에 남으면 트랙터 반환을 트레일러 반환으로 기록하지 않는다. 실제 법정 중량 수치나 적재 방식의 판별은 이 보고서의 범위 밖이다. 기존 법규 제약 호출을 유지하며 EU 규칙의 공식 참고 https://eur-lex.europa.eu/eli/reg/2006/561/oj ; OR 도구의 pickup-delivery 예 https://developers.google.com/optimization/routing/pickup_delivery ; 다중 자원 연구의 비교 출처 https://doi.org/10.1287/mnsc.2023.02588 . 입고 후 물리 lot ID는 내부 브리프에서 지원되지 않으므로 운송 화물 ID와 이후 수량 귀속을 구분한다(내부 브리프 URL 위).

정보 집합 F_t는 t까지 공개된 외부 주문, 실제 위치/완료/고장 관측, 이미 확정한 계획, 사전에 동결한 모델, 정책 난수만 포함한다. 후보 집합

$$
\mathcal A(S_t)=\{(i,h,e,P): P\subseteq J_t,\quad Legal(S_t,i,h,e,P)=1\}\cup\{hold\}.
$$

여기서 J_t는 이미 공개된 미처리/미예약 요청. 현재 시각에 합법적으로 출발할 수 있는 자원만 포함. 배정은 확정된 구간에서 취소 불가; 이후 경로 수정이 기존 게임에서 허용되는 경우에만 동일 규칙으로 별도 팔. 즉시 매칭에서 거절은 영구 미수락인데, 공장의 보류는 대기 요청을 보존한다. 이 차이는 핵심이며 실제 외부 수요를 삭제해 성능을 높이지 않는다. 주어진 문제의 비선견 규칙과 반환 개념 및 관련 문헌: https://arxiv.org/pdf/2002.02430 ; https://doi.org/10.1287/trsc.2023.0107 .

### 1.2 목적함수와 비교 분모

[제안, 내부 장부 보존] 기본 평가지표는 기존 코드가 실제로 집계하는 C=정지+지각+임금/감가/연료/마모+재고+기타. 내부 브리프의 지각 정의는

$$C_{late}=\sum_{j:close_j\le H}q_j c_j^{late}(close_j-due_j)_+.$$

q_j 개, c_j 비용단위/(개·틱), 시각 틱. 미완료 작지가 0을 기록하는 결함 의심은 원 비교에서 고치지 않는다. 별도 진단으로 C_accrued=C_late+\sum_{j:open\ at\ H}q_jc_j^{late}(H-due_j)_+를 같은 행동 로그에 표시. 정시율 분모는 due가 평가구간 안인 모든 작지(열린 작지 포함), 분자는 납기까지 닫힌 작지. 분모가 0이면 NA. 정지 비용 상세 판정, blocked의 정의, 계약 마진은 엔진 원문 not found. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

논문의 비음수 가산 보상 R에 대해

$$
\rho=\inf_{I:E R_{off}(I)>0}\frac{E[R_{online}(I)]}{E[R_{off}(I)]}.
$$

I는 요청 환경, 기대값은 논문별 난수/점유 실현의 정보 모델에 맞춘다. 비용 최소화에서는 gap=C_online−C_off≥0(정확 오프라인에 대해서만), 또는 (C_online−C_off)/C_off (C_off>0). 임의의 비용 절감액을 R로 바꾸면 음수 및 비가산이 가능하므로 정리를 적용하지 않는다.

| 비교기 | 미래 요청 | 미래 점유시간 | 보장 해석 |
|---|---|---|---|
| ONLINE | 미공개는 모름 | 실제 반환까지 모름 | 운영 가능한 정책 |
| OPT-SEQ | 미래 요청 순서를 앎 | 미실현 점유의 선견 없음, 공개 시점은 원 논문 | 확률시간 재사용 연구의 분모 |
| OPT-PATH | 미래 요청·외생 실현을 앎 | 동일 외생 경로를 미리 앎 | 본 합성 시험의 정수 정답지; 실제 운영 불가 |
| LP-UB | 완화에 따라 다름 | 평균 점유 등 | 최대화 상계일 뿐 차량별 스케줄이 아닐 수 있음 |
| anticipative heuristic | 미래 정보를 앎 | 모형별 | 최적 인증 없는 feasible 기준; 최댓값/최솟값과 다름 |

Goyal 등의 정보 모형 및 benchmark 차이: https://arxiv.org/pdf/2002.02430 (특히 Appendix H); 동적 VRPTW에서 anticipative HGS가 휴리스틱이라 다른 해가 능가할 수 있다는 명시: https://arxiv.org/pdf/2304.00789 §6.2.

## 2. 시드 이론의 적용 경계 및 최근 이론 확장

### 2.1 이미 확인된 이론은 회귀 시험에만 사용

세 시드 원문 재확인(상세 유도는 일반 보고서 3~4절에 있음). 새로운 시각에서는 각 정보·보상 구조가 어떤 산업의 가정을 대표하는지 비교한다.

| 출처(저자, 연도, 저널) | 결과, 경쟁비율 분모 | 이식 한계 |
|---|---|---|
| Delong, Farhadi, Niazadeh, Sivan, Udwani, 2024 Mathematics of Operations Research 49(3):1825–1854 (2023 온라인) | 단위재고, 동일 확정 반환 d, 정점 가중. greedy 0.5, periodic reranking 0.589, 재사용 OCR 기반 primal-dual 0.505 | 위치변화, 불확실하고 서로 다른 D, 가산 불가능한 BOM은 정리 외. https://pubsonline.informs.org/doi/10.1287/moor.2022.0242 |
| Goyal, Iyengar, Udwani, 2025 Operations Research 73(4) | 자원별 독립 확률 점유, 알려진 분포, 모든 자원유형 재고 대량: 1−1/e ≈0.632, OPT-SEQ 비교. | 전체 29대가 아니라 c_min→∞. 같은 도크·차량 재사용에 의한 내생 D 및 위치 변화는 별도. https://pubsonline.informs.org/doi/10.1287/opre.2021.0695 |
| Dickerson, Sankararaman, Srinivasan, Xu, 2021 ACM Transactions on Economics and Computation 9(3) | KAD(알려진 도착 분포열), LP 기반 nonadaptive 1/2−μ(임의 상수 μ>0), 동일 LP 상대 상한 1/2+o(1) | 분포를 안다는 가정, 택시 수락·보상; 공장 장부와 다른 문제. https://digitalcommons.njit.edu/fac_pubs/3835/ ; https://doi.org/10.1145/3456756 |

가산 보상 r_i를 사용하는 기본 탐욕은 공개 요청 j에서 가용 호환집합 A_j의 argmax r_i를 선택. 공통 d일 때 오프라인의 요청 충돌과 한 자원의 점유구간 충돌을 각각 온라인 매칭 하나에 최대 한 번 귀속할 수 있어 OPT≤2ALG라는 충전 논리를 얻는다. 위치에 따라 미래 가능한 간선이 달라지면 이 충전 관계는 성립하지 않는다.

주기 순위는 b(j)=floor((a_j−a_0)/d), 각 주기마다 독립 U_{ib}~Unif[0,1], score_i=r_i[1−exp(β(U_{ib}−1))], β=0.89(원 논문의 파라미터). 한 주기에 동일 자원에 고정 점수를 부여해 매 요청마다 독립 순위를 다시 뽑는 것과 구분한다. 공통 d가 없으면 기간을 훈련 데이터에서 선택하는 공학적 변형은 가능하지만 0.589 정리는 없다. 원문 https://arxiv.org/pdf/2110.07084 ; 일반 보고서 위 URL.

상관 선택의 핵심을 간단히 유도하면, 두 후보의 선택 확률이 각각 1/2인 두 라운드에서 독립이면 같은 후보를 두 번 놓칠 확률 1/4이다. 두 라운드 후보가 같고 둘 다 항상 가능하다는 특수 예에서 두 번째 선택을 첫 번째의 반대로 강제하면 이 확률은 0이다. 이는 음의 상관을 이용하는 직관이지 논문의 OCR/OPD 구현이나 보장 자체가 아니다. 실제 OCR은 후보 생성·상관 선택·가용성 처리를 포함하는 primal-dual 구조이며 0.505는 그 전체 알고리즘에 대한 결과다. 단순 순환/최근 미선택 우선은 다른 실험 팔로 둔다. 출처 https://arxiv.org/pdf/2110.07084 ; https://pubsonline.informs.org/doi/10.1287/moor.2022.0242 .

### 2.2 네트워크 자원과 시한 보상: 네트워크 예약/운송/서비스

[확립: 논문 모형] David Simchi-Levi, Zeyu Zheng, Feng Zhu, 2025, Management Science 71(10):8908–8926, On Greedy-Like Policies in Online Matching with Reusable Network Resources and Decaying Rewards, https://doi.org/10.1287/mnsc.2023.02588 ; 저자 공개 서지 https://ssrn.com/abstract=3981123 . 재사용 자원, 여러 자원의 묶음, 시간 감소 보상을 함께 고려하며 singleton decay, network accept/reject, interval bundle의 특수 구조에서 탐욕 변형을 분석한다. 출판사 초록과 SSRN 서지 확인; 상세 정리의 수치·세부 파라미터 전문 접근은 not found이므로 임의 수치를 쓰지 않는다.

[제안: 이식] 배차 a가 점유하는 자원 종류 k∈{tractor, trailer, dock, driver}의 시각 τ별 사용량 b_{akτ}(대 또는 슬롯)에 대해

$$
\sum_a b_{ak\tau}x_a\le c_{k\tau},\qquad x_a\in\{0,1\}.
$$

위 제약은 예약형 네트워크 자원에 대한 기본 선형 표현이다. 가능한 공동 행동의 근사 가치는

$$
\hat r_a-\sum_{k,\tau\ge t}\lambda_{k\tau}E[b_{ak\tau}\mid F_t].
$$

λ는 비용단위/(자원·틱), r은 비용단위, 점유 기대치는 사용 자원 수. 동일 자원 동시 점유 금지는 기대값이 아니라 실제 hard constraint로 집행. 유의미한 decay의 예는 현재 공개 납기가 다가올수록 남은 서비스 시간 감소이다. 그러나 BOM은 보상 감소만의 문제가 아니다. A와 B 중 A만, B만 배송한 가치는 각각 0이나 둘 다 있으면 가치 K라면 R(A)+R(B)=0≠R(A∪B)=K. 이는 직접 구성한 반례. 임의로 각 화물에 K/2를 배분하면 홀로 도착한 화물의 보상을 과대평가한다. 따라서 묶음 점유 제약의 이전과 가산 보상 정리의 이전을 구별한다.

### 2.3 도착 분포의 드리프트: 2025 온라인 학습+변화 검정

[확립: 출판 논문] Xilin Zhang, Wang Chi Cheung, Online Allocation of Reusable Resources in Nonstationary Environments, Mathematics of Operations Research, 온라인 2025-06-27, 2026 권호 51(3):1853–1883. https://doi.org/10.1287/moor.2023.0250 ; 권호 확인 https://ideas.repec.org/a/inm/ormoor/v51y2026i3p1853-1883.html . 고객 유형분포가 미지이고 시간에 따라 변하며, 보상·점유 수량은 확률적, 사용기간은 유계, 실제 용량은 확실히 지킨다. 듀얼 학습과 비정상성 검정을 결합해 각 자원 재고가 적어도 기간의 로그 크기라는 조건 아래 재고와 기간이 증가함에 따라 최적 보상에 접근한다. 세부 수렴 상수 및 Leipzig 29대에 대응하는 유한 표본 보장은 not found.

동일 저자의 2023 공개 초안 Online Stochastic Allocation of Reusable Resources, https://arxiv.org/pdf/2308.00281 은 i.i.d. 미지 고객분포와 알려진 자원 사용기간 분포, 기간에 비해 짧은 점유 및 대량 재고 하에서 1−O(ε) 보상을 다룬다. 이를 2025 비정상 확장의 정리와 동일시하지 않는다.

[제안] 교대·요일·현재 공장 상태에 따라 예측한 공개 주문 도착수 λ_{zg}(t)와 반환분포를 별도 관리한다. 기간별 훈련/검증, 변화 검정으로 모델이 빗나갈 때 고정 랭킹보다 먼저 예측 가치항을 끈다. 간단한 감지기로 공개 요청 수의 최근 구간 평균 μ_new와 훈련 평균 μ_ref 차이, 또는 반환 확률의 calibration error를 모니터링한다. 통계적 임계값은 훈련 자료로 사전 결정, 여기서는 not found. 29대 전체보다 각 위치·특수 트레일러·시각에 대한 c_min이 작을 수 있으므로 수렴 정리의 직접 사용 금지.

### 2.4 2026년 비정상 보상과 시간별 blocking loss

[잠정: 프리프린트] Xi Chen, Shixin Wang, Bingkun Zhou, Yuan Zhou, Online Bipartite Matching with Reusable Capacity under Non-Stationary Rewards, 2026, arXiv:2608.18130, https://arxiv.org/abs/2608.18130 ; https://ssrn.com/abstract=7236621 . 3절의 Assumption 3 및 Definition 3.1, 4절 Theorems 4.7–4.9 확인. 동료심사 게재 정보 not found.

요청 j가 도착하면 호환 서버, 보상률 r_{ij} (보상단위/시간), 실제 확정 처리시간 d_{ij}(시간)를 공개한다. 최단을 1로 정규화, 1≤d_{ij}≤D. 같은 서버에 호환되고 도착시각 차가 D 이내인 요청의 보상률 비는 1/δ 이상 δ 이하. D,δ는 알고리즘에 알려져 있다. 총보상 r_{ij}d_{ij}. 두 알고리즘은 공통적으로 양수 조정 보상

$$i^*=\arg\max_i\{r_{ij}d_{ij}-\mathcal L_{ij}\}$$

을 사용한다. TS-BAL은 가능한 재사용 일정에 대한 누적 blocking loss, GR-BAL은 그 탐욕 완화를 사용한다. 논문은 분모 방향을 반대로 쓴다:

$$\Gamma=\limsup_{c_{\min}\to\infty}\sup_I\frac{OPT(I)}{E[ALG(I)]}.$$

| 정리 | 논문 Γ(작을수록 좋음) | 조건 |
|---|---|---|
| Thm 4.7 | 2 ln(δD)+2 ln ln(max(δ,D))+O(1) | large c_min |
| Thm 4.8 | 모든 알고리즘 하한 H_D+lnδ≥ln(δD), H_D=\sum_{k=1}^{floor D}1/k | 해당 문제족, 분수 매칭 허용해도 |
| Thm 4.9 | ln(δD)+ln ln(max(δ,D))+O(1) | 정수 처리시간, large c_min |

출처: https://arxiv.org/abs/2608.18130 . ρ는 같은 분모·가정에서 1/Γ 방향이며, 위 점근식의 O(1)을 없애 유한 D의 수치 보장으로 계산하지 않는다. 저자 합성 결과는 비정상 보상에서 견고함을 보고하지만 비교표 전체 원시 실행 자료 및 독립 재현 not found.

**전이 기각 조건:** 이 논문에서는 배차할 순간 실제 d_{ij}를 안다. TAKT에서 미래 도크 대기·실제 고장까지 포함한 점유 종료시각은 미래 정보다. 알려진 분포의 평균으로 대체하면 다른 알고리즘이며 정리가 자동 유지되지 않는다. 더구나 BOM을 완성하는 마지막 품목의 한계가치가 0에 가까운 다른 품목에 비해 극단적으로 크면 δ의 양수 유계 조건 자체가 깨진다. 차량 사용시간의 기회비용을 시각별로 측정한다는 생각만 채택 후보로 둔다.

### 2.5 2026년 Bayesian 재사용 용량: 클라우드·렌탈의 확률적 admission

[잠정] Mohammad Reza Aminian, Rad Niazadeh, Pranav Nuti, 2026, Optimal Bayesian Online Allocation of Reusable Resources, Chicago Booth research paper forthcoming, SSRN 6384158, https://papers.ssrn.com/sol3/Delivery.cfm/6384158.pdf?abstractid=6384158 ; https://doi.org/10.2139/ssrn.6384158 . 초록은 시간가변 Poisson 도착과 이질적 보상/점유, 각 자원 k개를 전제로, 가상 요청을 더해 부하를 보정하고 실제 및 가상 요청을 상태에 따라 수락하는 방법을 소개한다. 조건부 요청 수락확률은

$$
p_k=\Pr[N\le k-1\mid N\le k],\quad N\sim Poisson(k)
=\frac{\sum_{n=0}^{k-1}k^n/n!}{\sum_{n=0}^{k}k^n/n!}.
$$

이는 초록의 식을 Poisson 확률 정의로 전개한 것. 예컨대 k=1은 1/2, k=2는 (1+2)/(1+2+2)=3/5. 각각 제안에 대한 조건부 확률이며 실제 전체 수요 충족률·TAKT OTIF가 아니다. 논문 전문 확인은 접근 오류, 최종 정리 분모 및 세부 조건은 not found로 남긴다. 별도 프리프린트 같은 저자 Stationary Online Contention Resolution Schemes, 2026 arXiv:2603.21532, https://arxiv.org/abs/2603.21532 (조회된 2026-07-15 v2)은 도착 순서와 독립인 선택집합 분포를 구성하는 S-OCRS를 연구한다. 최신 개정판 전체 정리 수치 및 실제 산업 배포는 not found.

공장에 가져올 것은 부하 수준에 따라 예약 확률을 보정하거나 빈 용량을 보호한다는 실험적 아이디어다. 가져오지 않을 것은 Poisson 독립 도착 및 가상 주문 자체: 외부 생산 작지를 추가하거나 삭제하면 동일 수요 비교가 깨진다. 가상 요청은 알고리즘 내부 훈련 시나리오에서만 사용하고 실제 엔진에는 생성하지 않는다.

## 3. 산업 사례 A — 택시와 이동하는 자산: 미래 위치 가치의 정량화

### 3.1 DiDi 실서비스 강화학습: 가치 추정과 매칭 분리

[실증] Soheil Sadeghi Eshkevari, Xiaocheng Tang, Zhiwei Qin, Jinhan Mei, Cheng Zhang, Qianying Meng, Jia Xu, Reinforcement Learning in the Wild: Scalable RL Dispatching Algorithm Deployed in Ridehailing Marketplace, ACM KDD 2022 pp.3838–3848. https://doi.org/10.1145/3534678.3539095 ; 저자 원문 https://arxiv.org/pdf/2202.05118 (Fig.1, §6, Table 4). 실시간 후보 그래프, 예상 완료확률, 미래 가치 보정 및 bipartite matching, TD 기반 갱신을 결합한다. 원문의 다중 항·표준화·취소모형을 단순 가치함수와 동일시하지 않는다.

공장용으로 단순화한 semi-Markov 가치식(직접 유도):

$$
Q(S_t,a)=E\left[R_t(a)+\gamma^{D_a}V(S_{t+D_a})\mid F_t,a\right].
$$

R_t(a)는 점유구간 동안의 할인 누적 순편익(비용단위), γ는 틱당 할인계수(0<γ≤1), D는 틱, V는 같은 보상단위. 최종 위치별 기대 V의 차이를 즉시 비용 절감과 합한다. 여러 차량이 동시에 움직이는 사건 모형은 다음 의사결정 사건까지의 Δ를 사용하고 다른 차량의 행동과 BOM을 포함한다. 한 차량의 D 동안 모든 공장이 멈춘다는 가정은 금지.

| 문헌 실제 보고 | 수치 및 분모/한계 |
|---|---|
| A/B 테스트 Table 4 | 호출수 가중 평균 운전자 수입 +1.342%, CR +0.422%, AR +0.296%; 처리군 대 대조군 상대 지표, 퍼센트포인트로 변환하지 않음 |
| 도시별 수입 | I +1.977%, II +1.255%, IV +0.279%, V −0.739%, VI +0.145%. 원문의 표 제목은 four cities이나 행은 5개; 임의 정정하지 않음 |
| 완전 배포 | 2021년 12월 말부터 적용된 한 도시에서 synthetic difference-in-differences 분석상 익명 혼합 성과 약 +5.3%; 개별 비용항이나 A/B 결과와 다름 |
| 계산 주기 | 해당 배포에서 매칭 2초, 가치 갱신 10초; 인프라 조건부 결과이지 TAKT 시간 제한의 근거 아님 |

모든 수치: https://arxiv.org/pdf/2202.05118 pp.8–9 Table 4 및 §6.3; https://doi.org/10.1145/3534678.3539095 . 원본 운행별 로그, 도시 식별자, 분산·공장 장부 비교, 독립 공개 구현은 not found. 저자 설명 중 혼합 성과의 장기 인과 해석은 조건부(합성대조 가정)이며 도시 V/VI의 하락을 평균으로 숨기지 않는다.

[제안] 첫 단계는 학습을 넣기보다 z=현재 위치, g=차량능력, e=잔여 운전상태, h=트레일러 결합 형태를 인덱스로 미래 가치 표를 계측하는 것이다. 가능한 모든 간선은 기존 Legal로부터 얻고, 가치 추정은 그 안에서만 동작. 이미 공개된 두 화물이 같은 생산 배치를 완성하는 경우는 공동 후보로 표현해야 하며 매칭 행렬의 간선마다 같은 생산 효과를 더하면 이중 집계가 된다.

### 3.2 배차 파동과 기다림은 언제 가치 있는가

[실증/모형] Guoyang Qin, Qi Luo, Yafeng Yin, Jian Sun, Jieping Ye, 2021, Transportation Research Part C 129:103239, Optimizing matching time intervals for ride-hailing services using reinforcement learning. https://doi.org/10.1016/j.trc.2021.103239 ; https://www.sciencedirect.com/science/article/pii/S0968090X21002527 . 잠깐 기다리면서 후보를 모을 때 매칭의 이동시간은 줄지만 매칭 자체의 대기가 늘어나는 trade-off를 분석한다. 공급과 수요가 균형에 가까운 상황에서 지연 매칭이 우수하다는 저자 결과. 구체 수치와 전체 원문은 not found.

[제안] 공장용 배차 시각 Δ는 고정 30초 틱을 바꾸지 않고 몇 틱마다 후보를 새로 평가할지 정하는 레버다. 이미 알려진 deadline slack L_j=d_j−t−\widehat T_j(틱)가 최소 안전여유 이하이면 추가 대기하지 않는 후보와 비교. 모든 작지와 경로의 대기 비용을 실제 장부로 지불한다. 스냅샷 배치를 사용해도 이후 미공개 요청이 같은 틱의 후보로 새어 들어가면 안 된다. 29대 희소 및 정지비용 큰 상태에서는 기다림이 오히려 해로울 수 있으므로 실험 없이 채택하지 않는다.

### 3.3 공간과 시간 예측의 또 다른 방법

[실증/모형] Yunping Huang, Nan Zheng, Zheng Huang, Enming Liang, Shu-Chien Hsu, Renxin Zhong, 2025, Transportation Research Part C 178:105217, Data-driven optimization for ride-sourcing vehicle dispatching and relocation under demand and travel time uncertainty. https://doi.org/10.1016/j.trc.2025.105217 ; https://www.sciencedirect.com/science/article/pii/S0968090X25002219 . 네트워크 혼잡 및 시간별 이동시간 추정과 approximate dynamic programming을 결합. 이 조사에서 출판사 초록만 확인했으며 저자 결과 수치와 코드 not found. 공장에서는 도로 혼잡과 도크 대기를 별도의 입력/내생 상태로 구분하자는 설계 근거이지 불확실성 해결의 실증 근거가 아니다.

[실증/모형] Yiding Feng, Rad Niazadeh, Amin Saberi, Two-Stage Stochastic Matching and Pricing with Applications to Ride Hailing, Operations Research 72(4):1574–1594 (2024 권호, 2023 온라인), https://doi.org/10.1287/opre.2022.2398 . 두 단계 매칭·가격 결정 및 batching을 연구. 원문 전체 정리 수치 not found. 공장에 이전할 것은 지금 확정해야 하는 자원과 이후 공개된 요청에 대한 선택권을 분리하는 경제적 모델링이다. 가격으로 수요를 바꿀 수 있는 플랫폼 실험을 공장에 적용하면 외부 작지 불변 조건을 위반한다.

## 4. 산업 사례 B — 응급차: 빈 차량이 많다는 것과 필요한 위치에 있다는 것은 다르다

[공개 실무] Samuel Ridler, Andrew J. Mason, Andrea Raith, A simulation and optimisation package for emergency medical services, European Journal of Operational Research 298(3):1101–1113, 2022, https://doi.org/10.1016/j.ejor.2021.07.038 . Julia 기반 공개 응급차 시뮬레이션/최적화 및 도시 비교 모델. 이 조사에서 정확한 공식 구현 주소 및 실행 결과 확인은 not found.

[실증/공개 코드] Niklas Strauß, Max Berrendorf, Tom Haider, Matthias Schubert, A Comparison of Ambulance Redeployment Systems on Real-World Data, IEEE ICDM Workshops 2022 pp.1–8, https://doi.org/10.1109/ICDMW58026.2022.00010 ; 기관 원문 서지 https://epub.ub.uni-muenchen.de/110129/ ; 구현 https://github.com/niklasdbs/ambusim . San Francisco 응급 자료 기반 비교에서 단순 기준도 강할 수 있다는 저자 결론. 정량 비교표 전체 not found; 코드 저장소는 확인했으나 실행하지 않았다.

[제안] 커버리지의 개념을 공장에 옮겨 다음처럼 측정한다.

$$
cover(z,g,t;\ell)=1\{\exists i: i\text{ 가 }g\text{에 호환되고 } ETA(i,z)\le\ell \text{ 인 현재 가용/예상 반환 차량}\}
$$

$\ell$ 허용 틱, z 공장/노드, g 화물·차량 능력 유형. 기대 커버리지 확률 \hat p_{zg}는 미래 가용성을 사용할 경우 예측치로만 표시. 가중 미커버리지 U_t=\sum_{zg}w_{zg}(1-cover_{zg}), w는 비교용 생산 위험 가중치, 장부 비용과 같지 않음. 예를 들어 유휴 트럭 3대 모두 비호환 노드/차종이면 해당 조립공장 coverage=0. 실제 커버리지 지표는 정책의 법적 실행가능성을 대체하지 않는다.

2026년 최신 직접 유사 문헌 [실증, 2026 in press, 2027 권호]: Maximiliane Rautenstrauß, Maximilian Schiffer, Optimization-augmented machine learning for vehicle operations in emergency medical services, EJOR 336(3):1103–1126, DOI 2026.08.007, 출판 예정 2027-02-01. https://doi.org/10.1016/j.ejor.2026.08.007 ; 2026 accepted/in press 확인 https://portal.fis.tum.de/en/publications/optimization-augmented-machine-learning-for-vehicle-operations-in/ ; 본문 https://www.sciencedirect.com/science/article/pii/S0377221726006880 . 조사 기준일에 미래 권호이므로 2027 출판 완료로 기록하지 않는다.

논문은 응급콜 수신 시 배차, 서비스 완료 시 재배치의 MDP와 오프라인 MILP 훈련라벨을 이용한다. 다른 기준 정책이 방문하는 상태를 훈련자료에 추가해 분포 불일치를 줄인다. San Francisco 911 콜 기반 수치 실험에서 평균 응답시간 감소 최대 28%, 학습 중 DAGGER 방식과 비교한 증강 runtime 절감 최대 87.9% 보고. 저자 본문 §5–7: 저수요 6시간 평균 36.7건, 고수요 6시간 평균 71.6건; 실험에서는 30 km/h 및 Haversine 거리로 이동시간을 구성한다. 최대 개선은 특정 비교·조건의 수치이며 평균 전체 개선 또는 실제 환자 생존 결과가 아니다. 출처 https://doi.org/10.1016/j.ejor.2026.08.007 . 구현 코드 및 원시 시드 결과는 not found.

전이 가능한 것은 훈련 상태 다양화와 실제 배차 후 재배치의 별도 평가. 전이 불가능한 것은 nearest ER 가정, 응답시간 단일 목표, 고정 차량 속도, 콜에 대한 즉시 또는 예약 배정 규칙. 공장은 픽업/납품 선행관계, 트레일러 결합, BOM 및 원 장부의 실제 생산 효과가 있어야 한다.

## 5. 산업 사례 C — 클라우드·제조 조합최적화: 자원 종류와 유용한 산출

### 5.1 GPU 스케줄링에서 배우는 단위와 보완성

[실증/공개] Aurick Qiao, Sang Keun Choe, Suhas Jayaram Subramanya, Willie Neiswanger, Qirong Ho, Hao Zhang, Gregory R. Ganger, Eric P. Xing, Pollux: Co-adaptive Cluster Scheduling for Goodput-Optimized Deep Learning, USENIX OSDI 2021 pp.1–18. https://www.usenix.org/conference/osdi21/presentation/qiao ; https://github.com/petuum/adaptdl . 시스템 처리량과 통계 효율을 결합한 goodput을 사용해 실제 학습 진행을 최적화한다. 실 작업과 trace-driven 실험에서 당시 비교 스케줄러보다 평균 job completion time 37–50% 감소(저자 발표).

[실증/공개] Suhas Jayaram Subramanya, Daiyaan Arfeen, Shouxu Lin, Aurick Qiao, Zhihao Jia, Gregory R. Ganger, Sia: Heterogeneity-aware, goodput-optimized ML-cluster scheduling, ACM SOSP 2023 pp.642–657, https://doi.org/10.1145/3600006.3613175 ; 저자 목록 https://suhasjs.github.io/publications/ ; 실험 artifact https://github.com/siasosp23/artifacts . 3종 GPU가 섞인 44–64 GPU 실험 및 3개 실환경 유래 workloads에서 평균 JCT 30–93%, 99백분위 JCT 및 makespan 28–95%, GPU 시간 12–55% 감소를 보고, 2000 GPU 이상 규모도 실험. 범위는 해당 비교의 여러 설정이며 구간추정이 아니다. 공식 초록 확인, 이 조사에서 저자 artifact 실행/전체 수치표 검증은 not found.

[제안] TAKT의 유용한 산출은 적재톤이나 수락 화물수 자체가 아니라 해당 배송이 생산을 가능하게 한 효과. BOM 계수 b_{pk}>0 (부품 개/배치), 가용 재고 I_{pk} (개)에 대해 시각 t에 재료만으로 가능한 배치수의 상계

$$
B_p(t)=\min_{k:b_{pk}>0}\left\lfloor I_{pk}(t)/b_{pk}\right\rfloor.
$$

라인·작지·설비 및 시간 조건을 추가로 충족해야 실제 생산한다. 위 식은 직접 유도한 재료 상계로 내부 브리프의 all-components 조건을 반영. 공장에 재료가 이미 충분한 A를 더 보내면 B_p 변화가 없을 수 있다. GPU goodput이 물류의 생산효과와 수학적으로 같은 것은 아니며 GPU의 elastic scaling·선점·재배분은 확정된 순회 트럭에 직접 적용하면 불법 재배차가 된다. 이전할 것은 자원유형별 성능 모델과 유용한 산출 기준, 이전하지 않을 것은 GPU 성능 개선율과 preemption. 출처: https://www.usenix.org/conference/osdi21/presentation/qiao ; https://doi.org/10.1145/3600006.3613175 ; 내부 브리프 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 5.2 동적 배송파동의 조합최적화 결합 ML

[실증/공개] Léo Baty, Kai Jungel, Patrick S. Klein, Axel Parmentier, Maximilian Schiffer, Combinatorial Optimization-Enriched Machine Learning to Solve the Dynamic Vehicle Routing Problem with Time Windows, Transportation Science 58(4):708–725 (2024). https://doi.org/10.1287/trsc.2023.0107 ; 공개 원문 https://arxiv.org/pdf/2304.00789 ; 구현 및 인스턴스 https://github.com/tumBAIS/euro-meets-neurips-2022 (MIT 표기, training/evaluation/features/instances 및 anticipative 결과 디렉터리 확인).

[공개 실무] EURO Meets NeurIPS 2022 dynamic VRPTW 대회는 공개 baseline/controller와 숨겨진 테스트 인스턴스를 사용했다. https://euro-neurips-vrp-2022.challenges.ortec.com/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart . 대회에서 Kleopatra 동적 순위 1위(비용 348831.56), OptiML 2위(359270.1); 같은 대회의 합산 비용이며 TAKT 단위가 아니다.

원 논문 §6의 동적 평가: 25개 테스트 인스턴스×각 20개 seed, 100 requests/epoch 샘플 설정. 모든 요청을 서비스하는 동적 VRPTW, 중앙 depot 복귀 및 동질 용량의 제약이 있으며 유한 대수의 위치별 개체 재사용을 TAKT와 동일하게 구현한 것은 아니다. 저자의 완전정보 HGS는 3600초 예산의 휴리스틱으로 최적 인증 없음.

| 정책 | anticipative HGS 대비 상대 목적함수 gap | 의사결정 계산 예산 |
|---|---:|---|
| greedy | 20.99% | 기본 90 s/epoch |
| random | 36.29% | 기본 90 s/epoch |
| lazy | 74.05% | 기본 90 s/epoch |
| rolling horizon (1 future scenario) | 7.12% | 600 s |
| Monte Carlo (9 scenarios) | 6.97% | 5400 s |
| ML-CO | 5.15% | 90 s |

수치는 저자 보고: https://arxiv.org/pdf/2304.00789 §6.2–6.3 Fig.4; 해당 비용 gap = 완전정보 휴리스틱 대비 상대 차이, 엄밀한 경쟁비율이 아님. 서로 다른 계산예산임을 고려. Table 2에서 ML-CO 30s=5.66%, 60s=5.18%, 90s=5.15%, 240s=4.87%. Table 3 complete=5.15%, model-aware only=13.83%, model-free=6.78%; 모델이 과거로부터 얻지 못할 분포 특성을 제한한 상태 중심 입력도 유망하다는 저자 결과. 이는 해당 벤치마크에 대한 결과이지 공장 데이터 누출 부재의 증거가 아니다.

[제안] 미래 예측 ML과 조합최적화 CO를 분리한다.

$$
\theta_t=f_w(\phi(S_t,F_t)),\quad a_t=\arg\max_{a\in\mathcal A(S_t)} U_{\theta_t}(S_t,a).
$$

φ는 현재 관측 가능한 특징, θ는 비용/보상 가중치 또는 가치 예측, A는 기존 Legal 가능한 후보. 오프라인 label a*를 학습할 때는 미래 정보를 쓸 수 있지만 추론 features에는 없어야 한다. 하나의 oracle 최적해를 정답 행동으로만 쓰면 동률 최적해나 다른 정책이 방문하는 상태를 놓친다. 따라서 작은 상태별 oracle action regret, 여러 최적 후보 집합, 비최적 정책이 생성한 상태까지 훈련라벨에 넣는다. 이는 2024 논문과 2026 응급차의 상태 증강 방법에서 가져온 설계이며, 학습형 모델보다 공개 요청들의 작은 묶음 공동 선택이 먼저라는 결론은 본 조사 시험 결과이다.

## 6. 통계·제어의 이전: 미래 반환을 실제 사건으로 착각하지 않기

### 6.1 조건부 잔여 점유: 검열을 포함한 생존 분석

[확립/실무 참고] Emmanuel Candès, Lihua Lei, Zhimei Ren, Conformalized survival analysis, JRSS Series B 85(1):24–45, 2023, https://doi.org/10.1093/jrsssb/qkac004 ; https://academic.oup.com/jrsssb/article/85/1/24/7008653 . 우측 검열된 생존시간의 공변량별 하측 예측한계를 보정하는 방법. 외생 Type-I 검열 및 iid 조건의 유한 표본 coverage, 조건부 독립 검열 하의 근사 marginal coverage를 구분한다. 이는 상측 ETA 보장이나 각 차량 조건부 보장을 직접 제공하지 않는다.

Håvard Kvamme, Ørnulf Borgan, The Brier Score under Administrative Censoring: Problems and a Solution, JMLR 24(2):1–26 (2023), https://jmlr.org/beta/papers/v24/19-1030.html . 종료 시점 검열과 달력시간 공변량이 관련될 때 일반 IPCW Brier 평가가 문제가 될 수 있어 행정 검열에 적합한 대안을 제안한다.

[제안] 배차 시작 s부터 실제 재가용 시각까지 D(틱), 관측된 경과 a=t−s, 현재까지의 조건 X. S(d|X)=Pr(D>d|X). X를 고정한 생존 모형에서 조건부 잔여시간

$$
\Pr(D-a>u\mid D>a,X)=\frac{S(a+u\mid X)}{S(a\mid X)}
$$

(S(a|X)>0). 평균 잔여는 정수틱에서는 \sum_{u=0}^{\infty}S(a+u|X)/S(a|X). 관측 상태가 시간에 따라 달라지면 landmark t에서 현재까지의 이력을 특징으로 한 조건부 모형을 사용한다. 두 차량이 한 도크에 몰리면 독립 점유로 곱을 계산하는 것이 일반적으로 적절하지 않다. 실제 판에서는 공통 도크 큐로 공동 반환을 재현한다.

종료 H에서 Y_i=min(D_i,H−s_i), δ_i=1{D_i≤H−s_i}; δ=0인 차량은 아직 점유중인 우측 검열 관측이다. 완료차량만 사용하면 긴 순회의 추정이 누락된다. 검열과 정책선택이 관련되면 독립 검열 가정을 별도로 검사한다. 단순 경험적 반환분포는 동일 경로·차종·시각 그룹에서 at-risk n_u, 반환 e_u로

$$\widehat S(u)=\prod_{v\le u:n_v>0}(1-e_v/n_v).$$

n_u=직전까지 관측중이며 미반환인 순회 수, e_u=해당 틱에 실제 반환된 순회 수, 단위 무차원. 동시 반환/검열은 사건 순서 명시. 생산 작지 미완료의 비용 문제와 반환시간 검열 문제는 서로 다른 기록이다.

검증 데이터에 H 이상의 실제 반환을 별도 follow-up으로 얻을 수 있으면 확률 p_i(u)=Pr(잔여≤u|F_t)의 horizon별 Brier score BS(u)=n^{-1}\sum_i(p_i(u)−1{D_i−a_i≤u})². 단위 무차원, 작을수록 좋음. 실제 관측이 중단된 건의 정답을 0으로 대체하지 않고 위 JMLR의 검열 평가 또는 추가 관측 사용. 함께 제시할 것은 예측 구간 coverage 및 폭(틱), 10/50/90% quantile(설계 예시, 공개 계수 아님), 그룹별 표본 수와 out-of-distribution 탐지. [not found] 실제 Leipzig 노드별 반환 분포, 검열 패턴, 독립성 검정 결과, 보정된 추정 계수.

### 6.2 모델 예측 제어(MPC) 관점: 약속된 부분과 이후의 재최적화

[제안] 동적 VRPTW의 rolling-horizon 사례를 상태 복원에 연결한다(문헌 https://arxiv.org/pdf/2304.00789 ). 현재 가능한 a를 결정할 때, 이미 공개된 요청은 확정, 이후의 외부 사건은 독립 훈련분포에서 m=1..M 시나리오 샘플링. 아래는 공장용 설계식이다.

$$
a_t^*=\arg\min_{a\in\mathcal A(S_t)}
  \frac1M\sum_{m=1}^M\big(C^{(m)}_{t:t+K}(a)+\hat V(S^{(m)}_{t+K})\big).
$$

K는 예측기간 틱, C와 V 비용단위, M 시나리오 개수. 현재 a는 모든 샘플에 공통이어야 한다. 이후 분기는 미래 정보가 실제로 공개된 시점에서만 달라질 수 있다. 미래 외생 난수의 실제 테스트 스트림을 샘플로 쓰지 않는다. 예측이 틀려도 법규를 어기는 해를 허용하지 않는다. 비용 V를 근사하는 경우 이미 시뮬레이션에 포함된 future idle·late 비용의 중복 계상 금지.

시간 제한 내에 가능한 해를 반환하지 못하면 기준정책으로 복귀. 계산시간의 중앙값·95백분위·timeout률(결정 수 분모), 가능한 후보 수를 기록한다. 계획 전체 실행이 아니라 확정 가능한 다음 행동만 수행한다. 순회를 불법으로 중단시키는 방식은 제외. [not found] TAKT 현행 후보 평가 비용·허용 latency·상태 복원 오차 및 최적 K/M. 기존 브리프의 state save/restore 및 결합 변화 조기 분기 관찰: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 7. 공개 데이터/코드와 작은 정답지 생성

| 자료/코드 | 사용할 수 있는 것 | 전이/접근 한계 |
|---|---|---|
| NYC TLC 2025 High Volume FHV 공개 표 https://data.cityofnewyork.us/d/nt46-nv3c ; 공식 다운로드 https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page | request_datetime, pickup_datetime, dropoff_datetime, PU/DO zone, trip_time 등. 요청 공개와 픽업을 구분 | 공개 trip 행은 전체 미매칭 요청 또는 차량별 상태를 복원하지 못함. 취소/거절 전수 로그, 지속적 차량 ID not found |
| 일반 FHV 2025 https://data.cityofnewyork.us/d/uigt-hi2k | pickup/dropoff 및 zone | request_datetime 없음. pickup을 release로 두면 이미 체결된 수요의 대리값일 뿐 |
| 제출 요구 안내 https://www.nyc.gov/site/tlc/businesses/high-volume-for-hire-services.page | 제출되는 trips, 일부 요청·공유·시간 등 파일의 유형 확인 | 공개 여부 및 접근권한과 다름 |
| EURO-NeurIPS controller https://github.com/ortec/euro-neurips-vrp-2022-quickstart | 동적/정적 인스턴스, baseline/controller, 숨겨진 시험 구조 | 유한 희소 차량·부품 BOM·법규는 별도 |
| Baty 등의 구조화 학습 https://github.com/tumBAIS/euro-meets-neurips-2022 | 훈련/평가, 비용 정답지·특징, 실제 인스턴스 | 구현의 의존성과 C++/SLURM 예제; 실행하지 않음 |
| EMS ambusim https://github.com/niklasdbs/ambusim | 다른 정책을 같은 응급 시뮬레이터에서 비교 | 택시/공장 모델로 직접 사용 아님 |
| Pollux https://github.com/petuum/adaptdl ; Sia https://github.com/siasosp23/artifacts | 유형별 자원, trace-driven 실험 구조 및 공개 재현 스크립트 | 탄력/선점 자원, 공장의 비선점 제한과 다름 |
| SciPy MILP https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html | 29대 제한 모형의 정수 최적화 및 MIP gap 확인 | 실제 도크·운전법규·BOM 재고 시스템을 포함해야 실제 정답지 |
| 세 시드 저자의 알고리즘 원본 실행 소스 | not found | 논문 유도와 자체 구현을 구분 |

TLC의 데이터 처리 계약(제안): 요청시각 a=request_datetime, w=pickup−request (초), D_trip=dropoff−pickup (초). 요청 시간과 실제 탑승시간 차이는 원래 서비스 결과의 일부라서 새 정책에서 고정 점유로 복제하지 않는다. 공개 데이터로 빈 차의 이동·배차 시점·미수락 요청·차량 ID를 완전히 복원할 수 없으므로, 29대 합성 차량을 시작 노드에 배치하고 공개 출발지/목적지와 과거 훈련 기간에서 얻은 조건부 이동시간을 사용하는 별도 실험이다. 선택되지 않은 실제 요청의 존재를 모르는 데이터는 전체 서비스율 평가에 한계. 결측/음수 시각, 공유 승차, 중복, 시간대·DST를 처리하고 필터 분모를 함께 공개한다. 이번 조사에서 TLC 원본 Parquet 다운로드 및 독립 택시 재생 결과는 not found(데이터 스키마 확인에 한정). 이미 일반 보고서에 있는 taxi 논문 수치를 반복하지 않는다.

정답지 생성은 작은 네트워크에서 모든 선택/hold를 열거한 DP로, 더 큰 고정-duration 경로 집합에서 시간-공간 정수흐름으로 시작한다. 작은 규모에서 두 solver 교차 검증을 실제 엔진으로 확장할 것을 권고. 완전정보 HGS나 기대 용량 LP만을 exact OPT로 표시하지 않는다. 별도 다중 자원 회귀: 트랙터/트레일러 결합과 물리 적재가 다르면 후보를 없애고, 정차 완료 시각에서만 resource release. 두 작업이 각각 트랙터만 또는 트레일러만 free이면 둘 모두 필요한 작업은 불가.

## 8. 독립 반증 실험 A — 작은 네트워크 전수 열거

[자체 실행/제안] 목적: 일반 보고서의 PR/상관 순위 재검사를 반복하지 않고, 2021–2026의 미래 위치 가치 및 joint dispatch 관점을 반증. 아래 두 시험은 원래 TAKT 장부가 아닌 **명시적인 별도 합성 보상 모델**이다. 출처: 이 보고서 10절 실행 코드 및 결과, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt-adjacent.md . 실제 판의 비용·법규·외부 수요에는 변경을 가하지 않았다.

### 8.1 모형

두 노드 {0,1}, 두 트랙터와 두 전용 트레일러의 고정 1:1 조합, 능력 유형 c=0,1, 요청 k≤c일 때만 가능. 출발·도착 노드는 다를 수 있음. 차량 i가 실제 위치 o에 있을 때만 배정, 시간 t에 배정한 요청 j는 실제 숨은 d 후 b로 이동. d∈{1,2} 틱(합성 단위), [t,t+d) 점유. 트레일러 분리, multi-stop, rest, 실제 생산/도크 혼잡은 이 시험에서 제외했다. 따라서 이 시험은 실제 트랙터/트레일러 분리 엔진 검증이 아니다. 각각 자원으로 기록하되 고정 결합의 등가 타입으로 최적화했다.

t=0에 동일 목적지로 가는 BOM 짝 A,B 두 요청이 모두 공개, t=1에 단독 높은 보상 요청 C 공개. 보상 r_A=r_B=1,r_C=5(임의 점수). A,B의 각 o,b,k,d와 C의 각 o,b,k,d를 전수 생성. 목적지 일치 필터와 초기 위치 4개를 조합. 각 요청 기본 16가지, 총 4×16³/2=8,192개. 양의 OPT 7,616개, 나머지 576개는 비율에서 제외.

두 목적함수:

$$R_A(x)=\sum_j r_jx_j,\quad R_B(x)=R_A(x)+6\sum_p y_p,$$
$$y_p= x_{pA}x_{pB},\quad y_p\le x_{pA},\quad y_p\le x_{pB},\quad y_p\ge x_{pA}+x_{pB}-1.$$

x∈{0,1} 수락, y∈{0,1} pair 충족. 모든 수락 작업은 평가용 요청 도착기간 이후라도 정해진 d 내에 완료한다고 가정, 별도 close late나 납기는 없다. 6점은 실제 정지비용이 아닌 직접 선택한 합성 보완성. 최대화는 가산 및 AND를 각각 같은 feasible set에서 비교.

### 8.2 정책

각 틱의 batch 전체는 이미 공개. 현재 idle (z,c) 수 n_{zc}를 관측. 모든 가능한 미수락 또는 능력 타입 할당을 열거하고 즉시 목적점수 최대화한다. 동일 점수에서 순서를 고정(거절 먼저 열거, 타입 작은 순서, 미세한 0.00001*c 차감). 이는 약한 ID 탐욕이 아니라 현재 공개 batch의 최적 가산 보상 G이다.

| 정책 | 현재 최적화 대상 |
|---|---|
| G | \sum r_j |
| V | G−\sum [v(o,c,t)−0.5v(b,c,t+2)] |
| J | G+6\sum y_p |
| JV | J−\sum [v(o,c,t)−0.5v(b,c,t+2)] |

v(z,c,t)=0.8 m(z,c,t)/(1+n_{zc}(t)), m은 미래 두 틱 수요 보상 합의 훈련 추정(점수), 0.8 및 0.5는 실험용 무차원 상수, 예상 D=2틱 고정. tiny에서는 미리 m(z=0)=4, m(z=1)=1로 고정하고 실제 테스트 순서를 읽지 않는다. 비선견 정책은 d 필드가 None인 관측만 받는다. 반환시간은 simulator 상태에만 저장. 오프라인은 실제 d 전체를 알되 동일 release 및 호환 제약으로 accept/reject와 차량별 선택을 모두 탐색한다. policy는 현재 batch 전체를 알 수 있으므로 같은 틱 순서에 의한 정보 불공평은 없음.

### 8.3 전수 결과(실제 실행)

| 정책 | 가산 R_A 총합 | 보완 R_B 총합 | R_B 합계/OPT_B 합계 | R_B 최악 사례 비율 | G 대비 B 승/무/패 |
|---|---:|---:|---:|---:|---|
| OPT-PATH | 35,808 | 43,424 | 100% | 100% | — |
| G | 27,344 | 38,096 | 87.73% | 1/6 | — |
| V | 27,028 | 33,556 | 77.28% | 0 | 384/5632/1600 |
| J | 27,344 | 38,096 | 87.73% | 1/6 | 0/7616/0 |
| JV | 27,104 | 37,856 | 87.18% | 0 | 384/6336/896 |

OPT_A와 OPT_B는 서로 다른 목적의 정확 최적값이며 같은 최적 스케줄이라는 뜻 아님. 표의 비율은 합계의 비이며 모든 시나리오에 대한 보장이 아니다. 최악 비율은 이 유한 문제족에 한정. J=G인 이유: t0에 두 저보상 짝만 있고 동시에 가능하면 이미 G도 둘 다 수락; 공동 선택의 이점은 배치 안에서 다른 화물과 경쟁할 때 나타날 수 있다. V/JV는 실제 가능한 요청이 있어도 과도한 미래 보존 점수로 거절해 0을 얻는 반례가 발견되었다. 직접적 반증: 미래 가치항이 독립적으로 도움이 된다는 가설은 기각.

정차별 물리 검증 확장용 직접 설계 fixture(미실행): 트레일러 최대 질량 10 단위, 초기 A=6; 하역 A 후 B=7 상차는 7로 합법, 하역 없이 추가는 13으로 불법. 트랙터 2·트레일러 1인 drop case에서는 tractor release=t2, trailer release=t5이면 t3의 트랙터 단독 사용 가능성과 동일 트레일러 재결합 불가를 따로 판정. 이 수치는 예제용 단위이지 실차 제한이 아니다. 실제 적재축/형상/법정 검증 시험 결과 not found.

## 9. 독립 반증 실험 B — 29대, 3개 위치, 미래 가치와 BOM 짝

### 9.1 사양 및 공정 비교 원칙

[자체 실행] 29개 고정 결합 차량, 초기 위치 i mod 3, 10대 유형1, 19대 유형0; 타입1은 두 능력, 타입0은 k=0만. 18틱에 각 6요청(108개): 동일 목적지인 짝 2개(보상 각1, k는 균등 0/1), 일반 4개(보상5 확률 0.3, 아니면1, k=1 확률0.35). 목적지는 3곳 균등. 모든 요청은 release에만 수락 가능, 미수락은 합성 admission 거절(실제 공장에서는 보류/미완료). 점유시간은 선택 전 감춤. 29는 프로젝트 규모를 맞춘 숫자이지 실제 8.6일 판의 재현이 아니다.

| 조건 | 출발지/점유 | 예측 학습과 관계 |
|---|---|---|
| stable | 0.7 확률로 floor(t/6) mod 3의 hot 위치, 나머지 균등. d=1 또는3 균등 | 학습 환경과 같지만 별도 시드 |
| flat | 출발 균등, d=1 또는3 | 공간 수요 드리프트 |
| shift | hot 위치를 (hot+1) mod3으로 이동, d=2 또는5 균등 | 공간과 점유시간 동시 드리프트; 둘의 단독 효과는 분리되지 않음 |

훈련 seed 1000..1049 (50개 stable 시나리오)에서 현재 이후 2틱의 능력 호환 요청 보상합 평균 m_{zct}. 테스트는 각 조건 seed 0..14(15짝), 동일 외생 요청·실제 점유·초기 차량을 정책 및 oracle에 전달. 별개 조건의 같은 seed 번호가 완전히 같은 요청을 뜻하지는 않음(난수 호출 순서가 다름); 비교는 조건 내부. 하이퍼파라미터는 위 식처럼 고정, 추가 튜닝 안 함. 사전 등록된 실제 프로젝트 계약이 아니라 이번 조사에서 직접 정한 테스트 설계다.

### 9.2 정확한 feasible 오프라인 정답지

시간-공간 노드 (c,t,z), 대기 arc (c,t,z)→(c,t+1,z), 수락 arc j: (c,t_j,o_j)→(c,t_j+d_j,b_j), 호환 c≥k_j. 각 arc의 정수 흐름 f_a (대수), 대기 arc cap=29, 작업 arc cap=1. 소스 공급은 초기 위치 및 유형별 대수, 마지막 sink 수요 −29. 모든 노드 \sum outgoing f−\sum incoming f=b_node, 작업 j에 걸친 타입 arc 합 x_j≤1. 두 목적함수 모두 같은 arc와 flow constraint 사용. y_p≤x_{pA}, y_p≤x_{pB}; bonus가 양수인 최대화에서 y_p는 최적해에서 AND가 된다. 가산 목적에서 y 변수는 보상0으로 두어도 x의 가능한 영역은 동일. 원래 MILP 코드에서는 마지막 하한은 필요하지 않아 생략했다.

SciPy 1.17.0, milp 정수제약, 시간 제한 각 10s, mip_rel_gap=0. 실제 모든 90개 solver 결과 status=0, mip_gap<1e−8 검사 통과. 모든 온라인 결과가 해당 정확 최적값 이하인지 assert. 이는 모형 내의 수학적 최적 인증이며 solver 정수 허용오차 조건부, 실제 TAKT 인증이 아니다. 자료: 자체 코드 10절, API https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html .

추가 비선견성 검사: t≥8에서 실제 D만 +7로 바꿔도 각 정책의 t=0..8 batch 선택은 동일해야 한다. 45×4=180 prefix 검사 모두 통과. 이는 숨은 D 직접 접근에 대한 특정 검사이며 미래 요청 변경, 모델 파일 접근, 전체 엔진의 비선견성 인증은 아니다. 목적지·요청 속성은 release 시각에 공개.

### 9.3 결과 — 45회, 정책별 동일 oracle

각 셀은 15개 시드 합계(임의 점수), A와 B의 분모를 섞지 않는다. 아래와 raw 출력 코드는 실제 실행 자료.

| 조건 | OPT_A | OPT_B | G_A | G_B | V_A | V_B | J_A | J_B | JV_A | JV_B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| stable | 2559 | 4030 | 2237 | 3083 | 2174 | 2756 | 2220 | 3366 | 2275 | 3679 |
| flat | 2836 | 4452 | 2670 | 3972 | 2392 | 3148 | 2653 | 4069 | 2464 | 3850 |
| shift | 2379 | 3646 | 1987 | 2593 | 1774 | 2224 | 1888 | 2800 | 1769 | 2525 |

평균 비율은 시드별 R/OPT의 산술평균(합계 비율과 다름). ρ의 worst-case infimum이 아니라 표본 평균.

| 조건 | G_A/OPT_A | V_A/OPT_A | J_A/OPT_A | JV_A/OPT_A | G_B/OPT_B | V_B/OPT_B | J_B/OPT_B | JV_B/OPT_B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| stable | .8752 | .8494 | .8687 | .8885 | .7645 | .6837 | .8360 | .9123 |
| flat | .9424 | .8409 | .9368 | .8673 | .8929 | .7056 | .9147 | .8636 |
| shift | .8346 | .7463 | .7940 | .7435 | .7105 | .6097 | .7673 | .6908 |

짝 차이 Δ=R_B(후보)−R_B(비교), 단위 점수/시나리오. exploratory 95% percentile bootstrap (10,000회, seed13, 15개 paired difference resample), 다중 비교 조정 없음, 일반화 보장 없음. 승무패 분모=각 조건 15시드.

| 조건 | 비교 | 평균 Δ | 95% bootstrap 구간 | 승/무/패 |
|---|---|---:|---|---|
| stable | V−G | −21.80 | [−29.47, −14.53] | 1/0/14 |
| stable | J−G | +18.87 | [12.13, 26.07] | 13/2/0 |
| stable | JV−J | +20.87 | [13.40, 29.00] | 15/0/0 |
| flat | V−G | −54.93 | [−64.40, −45.20] | 0/0/15 |
| flat | J−G | +6.47 | [3.67, 9.47] | 12/3/0 |
| flat | JV−J | −14.60 | [−23.13, −4.53] | 2/0/13 |
| shift | V−G | −24.60 | [−29.27, −20.40] | 0/0/15 |
| shift | J−G | +13.80 | [9.53, 17.53] | 14/0/1 |
| shift | JV−J | −18.33 | [−23.80, −13.40] | 0/0/15 |

자체 시험 출처: 10절 실행 코드 및 결과, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt-adjacent.md .

판정: V 단독은 세 조건에서 실패. J는 동일 15시드 기준 세 조건에서 양의 평균을 보이나 shift에서 패배 시드 1개가 존재하고 일부 가산 점수 감소도 있다. JV는 stable 조건에서 J보다 개선했으나 flat/shift에서 성능이 역전. 미래 가치항과 BOM 인식의 상호작용이 있고 예측 모델의 효과가 조건에 민감하다는 증거. **합성 R_B는 J에게 알려진 보완 점수를 정확히 포함하므로, J의 개선을 실제 BOM 경제 효과에 대한 독립 입증이라고 주장할 수 없다.** 오히려 additive 단독 목표 최적화가 비가산 목적을 놓칠 수 있다는 구성적 실증이다.

실험 결함/가정: 실제 차량의 도크 혼잡·운전시간·휴식·축하중·다중정차·트레일러 분리, 재고 차감, 생산 및 지각 장부가 없는 18틱 요청 생성 모델이다. 미래 수요 보존의 근사값은 다른 미래 가치함수에 대한 보편적인 반증이 아니다. 보존 방식의 coefficient sensitivity, 실제 판 튜닝, 위치/점유 drift 단독 효과, 미래 요청 변경 prefix test는 not found. 본 합성 모델에서만 원인이 분리된다.

## 10. 재현 코드 및 실제 판 실험 계약

### 10.1 실행 코드

아래는 위 결과를 생성한 독립 Python 핵심 코드 전체. 본 연구가 새로 작성했으며 저자 구현을 복사하지 않았다. SciPy 1.17.0, NumPy, Python 표준 random. 별도 파일은 커밋하지 않는다. 출력은 tiny 집계, large 시드별 raw 행, 합계, 평균 비율, paired bootstrap을 재생한다. 코드 출처 자체 작성, MILP API https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html .

~~~python
import itertools as it, random, collections
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix

# tuple: t,o,b,k,d,r,pair; -1 means no pair.
def choose(batch,avail,t,forecast,mode):
    caps=collections.Counter(avail); best=(-1e100,None)
    def v(z,k,s):
        return 0.8*forecast.get((s,z,k),0.)/(1+caps[z,k])
    def rec(j,left,sel,score,pairs):
        nonlocal best
        if j==len(batch):
            if score>best[0]+1e-9:
                best=(score,tuple(sel))
            return
        _,o,b,k,_,r,p=batch[j]
        rec(j+1,left,sel+[-1],score,pairs)
        for c in range(k,2):
            if left[o,c]<=0:continue
            left[o,c]-=1
            extra=6 if mode in ('J','JV') and p>=0 and p in pairs else 0
            penalty=(v(o,c,t)-.5*v(b,c,t+2)) if mode in ('V','JV') else 0
            rec(j+1,left,sel+[c],score+r+extra-penalty-.00001*c,
                pairs|({p} if p>=0 else set()))
            left[o,c]+=1
    rec(0,caps.copy(),[],0.,set())
    return best[1]

def reward(jobs,sel):
    p=collections.Counter(jobs[j][6] for j in sel if jobs[j][6]>=0)
    a=sum(jobs[j][5] for j in sel)
    return a,a+6*sum(x==2 for x in p.values())

def replay(jobs,initial,mode,forecast):
    st=[(0,z,k) for z,k in initial]; selected=[]; trace=[]
    for t,g in it.groupby(range(len(jobs)),key=lambda j:jobs[j][0]):
        ids=list(g); batch=[jobs[j] for j in ids]
        av=[(z,k) for a,z,k in st if a<=t]
        obs=[(a,o,b,k,None,r,p) for a,o,b,k,d,r,p in batch]
        cs=choose(obs,av,t,forecast,mode);trace.append(cs)
        for j,c in zip(ids,cs):
            if c<0:continue
            a,o,b,k,d,r,p=jobs[j]
            i=next(i for i,(u,z,cc) in enumerate(st)
                   if u<=t and z==o and cc==c)
            st[i]=(t+d,b,c);selected.append(j)
    return reward(jobs,selected),trace

def smallopt(jobs,initial):
    def rec(j,st,sel):
        if j==len(jobs):return reward(jobs,sel)
        t,o,b,k,d,r,p=jobs[j];best=rec(j+1,st,sel)
        for i,(a,z,c) in enumerate(st):
            if a<=t and o==z and c>=k:
                ss=list(st);ss[i]=(t+d,b,c)
                q=rec(j+1,ss,sel+[j])
                best=tuple(max(a,b) for a,b in zip(best,q))
        return best
    return rec(0,[(0,z,k) for z,k in initial],[])

def tiny():
    vals=list(it.product(range(2),range(2),range(2),[1,2]))
    F={(t,z,k):(4. if z==0 else 1.) for t in range(4)
       for z in range(2) for k in range(2)}
    tot=collections.Counter()
    worst={m:1 for m in ('G','V','J','JV')}
    wlt={m:[0,0,0] for m in ('V','J','JV')}
    n=0; npos=0
    for z0,z1 in it.product(range(2),repeat=2):
        ini=[(z0,0),(z1,1)]
        for x,y,z in it.product(vals,repeat=3):
            if x[1]!=y[1]:continue
            jobs=[(0,*x,1,0),(0,*y,1,0),(1,*z,5,-1)]
            n+=1; opt=smallopt(jobs,ini)
            if not opt[1]:continue
            npos+=1;tot['oa']+=opt[0];tot['ob']+=opt[1]
            got={m:replay(jobs,ini,m,F)[0] for m in worst}
            for m,(a,b) in got.items():
                tot[m+'a']+=a;tot[m+'b']+=b
                worst[m]=min(worst[m],b/opt[1])
                assert a<=opt[0] and b<=opt[1]
                if m!='G':
                    wlt[m][0 if b>got['G'][1] else 1 if b==got['G'][1] else 2]+=1
    print('TINY',n,npos,dict(tot),worst,wlt,flush=True)

def generate(seed,regime,T=18):
    rng=random.Random(seed); jobs=[]
    for t in range(T):
        hot=(t//6)%3
        if regime=='shift':hot=(hot+1)%3
        def origin():
            return rng.randrange(3) if regime=='flat' or rng.random()>.7 else hot
        def d():
            return rng.choice([1,3] if regime!='shift' else [2,5])
        dest=rng.randrange(3)
        for j in range(2):
            jobs.append((t,origin(),dest,rng.randrange(2),d(),1,t))
        for j in range(4):
            jobs.append((t,origin(),rng.randrange(3),int(rng.random()<.35),
                         d(),5 if rng.random()<.3 else 1,-1))
    return jobs

def train():
    f=collections.Counter()
    for seed in range(1000,1050):
        jobs=generate(seed,'stable')
        for t in range(20):
            for s,o,b,k,d,r,p in jobs:
                if t<s<=t+2:
                    for c in range(k,2):f[t,o,c]+=r/50
    return f

def exact(jobs,ini,bom):
    H=max(t+d for t,o,b,k,d,r,p in jobs)
    nodes={v:i for i,v in enumerate(it.product(range(2),range(H+1),range(3)))}
    n=len(nodes); sink=n
    pairs=sorted({p for t,o,b,k,d,r,p in jobs if p>=0})
    base=n+1; N=base+2*len(jobs)
    rows=[];cols=[];vs=[];cost=[];cap=[]
    def add(entries,c,u):
        j=len(cost);cost.append(c);cap.append(u)
        for a,b in entries:
            rows.append(a);cols.append(j);vs.append(b)
    for k,t,z in nodes:
        add([(nodes[k,t,z],1),
             (nodes[k,t+1,z] if t<H else sink,-1)],0,len(ini))
    for j,(t,o,b,k,d,r,p) in enumerate(jobs):
        for c in range(k,2):
            add([(nodes[c,t,o],1),(nodes[c,t+d,b],-1),
                 (base+j,1),(base+len(jobs)+j,-1)],-r,1)
    for p in pairs:
        add([(base+len(jobs)+j,1) for j,x in enumerate(jobs) if x[6]==p],
            -6 if bom else 0,1)
    bal=np.zeros(base);bal[sink]=-len(ini)
    for z,k in ini:bal[nodes[k,0,z]]+=1
    res=milp(cost,integrality=np.ones(len(cost)),bounds=Bounds(0,cap),
        constraints=LinearConstraint(
            coo_matrix((vs,(rows,cols)),shape=(N,len(cost))).tocsr(),
            np.r_[bal,np.full(2*len(jobs),-np.inf)],
            np.r_[bal,np.ones(len(jobs)),np.zeros(len(jobs))]),
        options={'time_limit':10,'mip_rel_gap':0})
    assert res.status==0 and res.mip_gap<1e-8,(res.status,res.message,res.mip_gap)
    return round(-res.fun)

def big():
    ini=[(i%3,int(i<10)) for i in range(29)]
    f=train(); print('TRAIN',len(f),flush=True)
    for regime in ['stable','flat','shift']:
        dat=[]
        for seed in range(15):
            jobs=generate(seed,regime)
            oa,ob=exact(jobs,ini,False),exact(jobs,ini,True)
            got=[replay(jobs,ini,m,f)[0] for m in ['G','V','J','JV']]
            assert all(a<=oa and b<=ob for a,b in got)
            jj=[(t,o,b,k,d if t<8 else d+7,r,p) for t,o,b,k,d,r,p in jobs]
            for m in ['G','V','J','JV']:
                assert replay(jobs,ini,m,f)[1][:9]==replay(jj,ini,m,f)[1][:9]
            dat.append([oa,ob,*[v for ab in got for v in ab]])
        a=np.array(dat)
        print('BIG',regime,'ROWS',dat,flush=True)
        print('SUM',a.sum(0),'MEANR',
              (a[:,2:]/np.tile(a[:,:2],(1,4))).mean(0),flush=True)
        for name,i,j in [('V-G',5,3),('J-G',7,3),('JV-J',9,7)]:
            x=a[:,i]-a[:,j]
            ci=np.quantile(np.random.default_rng(13)
                .choice(x,(10000,len(x)),replace=True).mean(1),[.025,.975])
            print(name,x.mean(),ci,[(x>0).sum(),(x==0).sum(),(x<0).sum()],flush=True)

if __name__=='__main__':
    tiny()
    big()
~~~

### 10.2 실제 29대 판의 승인 전 실험 계획(아직 미실행)

실제 실행본·봉인 state, 전체 시드/이벤트/법규 검사·현행 장부 원본 및 결과 CSV를 확보하지 못했다. 기존 조사도 같은 제한을 기록. GitHub master 루트 조회에서 platform_all은 일반 파일/포인터로 반환되며 .gitmodules에는 Ontology_Agent_Soloution만 등록. 내부 소스 경로 선언은 ../platform_all/factory_automation_mvp_web/claude이다. 실제 29대 기존 장부 재생 및 OPT 인증 **not found**. 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/tree/master ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/.gitmodules ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/sources.json . 원본 판에 대해 성능을 주장하지 않는다.

| 팔 | 동일 조건 | 유일한 변화 |
|---|---|---|
| B0 | 봉인된 29대, 기존 물리/법규/외부 demand/장부/빈 복귀 규칙, 시드 | 가동 중 현행 배차 |
| P0 | 동일 | 일반 보고서 PR/상관 선택 후보(순위·동점), 독립 팔 |
| GJ | 동일 | 같은 시각에 공개된 후보들의 공동 가치(실제 do/hold 장부) 평가; J형 보완성 가설 |
| V | 동일 | 훈련 자료의 위치·타입·조건부 반환 가치항만 추가 |
| GJV | 동일 | GJ와 가치항 결합(두 효과 분리) |
| GJV-F | 동일 | drift 감지 시 미래 가치항만 끄는 fallback |
| MPC | 동일 | 고정 시간예산 아래 독립 샘플, 첫 행동만 확정 |
| Hdiag | 동일 행동 로그 | 별도 accrued late 진단만 추가, 기본 평가 장부는 유지 |

GJ가 단순 A+B 점수 대신 현재 공개 상태로 가능한 묶음의 축약 장부 차이를 재생한다. 가산·비가산 점수를 동시에 더해 같은 생산 편익을 두 번 청구하지 않는다. 현행 빈 복귀를 없애는 팔, 추가 대수, 새로운 주문 생성·삭제, 종료 장부 수정은 모두 별도 실험이다.

[제안] 작은 정확 정답지: 실제 엔진 상태 복제, 현재 가능한 기존 Legal 후보+hold를 분기. 상태의 생산재고·작지·도크·트랙터/트레일러/운전자/화물 상태 및 시각 전부 포함. 모든 외생 경로 고정, 오프라인은 미래를 읽되 공개 전 실행 금지. 실제 29대 전체는 exact OPT가 불가능하면 feasible incumbent 및 lower bound를 분리하고 최적 gap을 보고. 미래 난수를 실제 테스트 시드로 읽는 기능은 oracle에서만 허용. 8–9절의 단순 arc 모델로 전체 장부의 OPT라고 하지 않는다.

난수 결합: 요청 ID/종류/구간/시간 및 외생 사건 ID로 난수 키를 독립 지정. 정책별 상이한 RNG 호출 순서의 영향을 피하고 도크 혼잡 같은 내생 상태는 다시 계산. 온라인 정책의 미래 요청·실제 D·oracle 상태 누출을 차단. 동일 공개 prefix, 바뀐 미래 주문/고장/점유시간을 갖는 두 입력에서 온라인 행동이 같은지 검증. 훈련·검증·테스트 시드 분리 및 holdout 지역별 판, 유한 예산의 fallback 검사.

기존 판정 계약의 상대 비용 bound, OTIF margin, 새로운 법규 위반/blocked 없음 요구를 변경하지 않는다. 실제 마진 수치와 승인된 시드 목록 not found. 각 시드 s에 d_C=(C_A−C_B)/C_B (C_B>0), d_O=OTIF_A−OTIF_B, 원 장부 성분, 실제 종료 미완료 작지, 위반 건수, 불가능 후보 제외 원인, 물리·정차·차량별 점유·커버리지, CPU 시간 및 timeout 기록. 평균과 paired 구간 및 전체 시드 raw 결과, 최악 판을 함께 표시. 적어도 기존 Leipzig 기준 외 Skoda, Mikawa, Asan, Spartanburg holdout에 적용. 출처 내부 브리프 위 URL, 구조화 최적화/평가 https://doi.org/10.1287/trsc.2023.0107 ; 공개 데이터 시뮬레이터 비교 https://doi.org/10.1109/ICDMW58026.2022.00010 ; 자체 반증 8~9절.

### 10.3 판정: 무엇을 반증할 것인가

- [즉시 기각] 미래 실제 종료시간, 미공개 주문 또는 실제 oracle 특징을 온라인 점수에 사용. hard feasibility 또는 외부 demand 변경. 신규 위반 발생.
- [보류/기각] 현행 강한 기준 B0 및 현재 공동 선택 GJ에 비해 비용/OTIF 계약이 안정적으로 낫지 않음. 실제 마진은 사용자 계약으로 설정. 약한 ID 탐욕에 이겼다는 이유로 승인 금지.
- [별도 진단] 장부상의 개선이 종료 미완료 작지 증가로만 생김. 기본 비용과 accrued 진단 둘 다 표시하되 채점규칙 몰래 변경 금지.
- [예측 이전 반증] 예측 분포가 훈련 환경에서만 유효하거나 지연 분포 변화에 취약. 29대 합성 실험에서 V·JV가 보여준 문제. 실제 데이터에서 drift fallback이 손실을 방지하는지는 not found.
- [BOM 이전 검증] 두 화물의 짝을 따로 채점할 때보다 실제 생산 시작/정지 장부를 개선하는가? J형 합성 점수에 유리하도록 설계했으므로 실제 원장 확인 전에는 승인하지 않는다.

## 11. 최종 변경점과 근거 매핑

이웃 분야의 2021–2026년 추세는 단순한 무작위 순위 교체보다 시간/공간별 미래 선택권, 다중 자원, 비정상성, 학습과 제약 최적화의 분리로 문제를 재구성하는 데 있다(아래 문헌의 비교에 근거한 연구자 판단). 다만 본 연구의 반증 시험이 보여주듯 미래 선택권을 잘못 평가하면 배차를 보존하는 것 자체가 손해다. 따라서 **먼저 공동 가치/물리·시간 제약, 다음에 반환 예측 및 drift 안전장치, 마지막에 ML 가치함수** 순으로 검증한다. 채택은 검증된 기능/계측에 한정하며 기존 정책 교체의 승인으로 해석하지 않는다.

| 이 시각이 TAKT에서 바꾸는 것 | 근거 URL |
|---|---|
| X006-A01. tractor/trailer/driver/dock의 독립 점유, 정차별 Legal 및 공동 자원 제약을 우선 검증 | https://doi.org/10.1287/mnsc.2023.02588 ; https://developers.google.com/optimization/routing/pickup_delivery ; https://eur-lex.europa.eu/eli/reg/2006/561/oj |
| X006-A02. 위치·능력별 미래 가용성의 가치와 실제 반환시각 구분; PR/OCR는 원 가정의 회귀 시험에 한정 | https://pubsonline.informs.org/doi/10.1287/moor.2022.0242 ; https://pubsonline.informs.org/doi/10.1287/opre.2021.0695 ; https://doi.org/10.1145/3534678.3539095 |
| X006-A03. 실제 처리시간을 선견하는 2026 blocking-loss 정리를 직접 이식하지 않음 | https://arxiv.org/abs/2608.18130 |
| X006-A04. 분포 드리프트 검정, 위치/능력별 작은 재고 분리 및 fallback | https://doi.org/10.1287/moor.2023.0250 ; https://doi.org/10.2139/ssrn.6384158 ; https://arxiv.org/abs/2603.21532 ; 자체 9절 |
| X006-A05. 대기·커버리지·이동 선택권의 별도 계측, 가격에 의한 수요 변경 제외 | https://doi.org/10.1016/j.trc.2021.103239 ; https://doi.org/10.1287/opre.2022.2398 ; https://doi.org/10.1016/j.ejor.2026.08.007 |
| X006-A06. 구조화 학습은 과거/훈련 oracle 라벨만 사용하고 실행가능성은 CO/Legal에서 확정 | https://doi.org/10.1287/trsc.2023.0107 ; https://github.com/tumBAIS/euro-meets-neurips-2022 ; https://doi.org/10.1016/j.ejor.2026.08.007 |
| X006-A07. 유용한 생산 산출을 기준으로 BOM 보완성 평가, GPU의 선점/탄력성은 제외 | https://www.usenix.org/conference/osdi21/presentation/qiao ; https://doi.org/10.1145/3600006.3613175 ; 내부 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| X006-A08. 종료 미반환을 우측 검열로 보존하고 ETA calibration 및 실제 반환 사건 분리 | https://doi.org/10.1093/jrsssb/qkac004 ; https://jmlr.org/beta/papers/v24/19-1030.html |
| X006-A09. taxi 요청시각/픽업시각 구별, 공개 완료 trip 자료의 누락 수요 한계 | https://data.cityofnewyork.us/d/nt46-nv3c ; https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://digitalcommons.njit.edu/fac_pubs/3835/ |
| X006-A10. 전수/29대 정수 oracle 비교에서 V·JV 보존 규칙의 무조건 이전을 기각하고 공동 BOM 가치를 검증 | 자체 8~10절 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt-adjacent.md ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html |
| X006-A11. 실제 29대 동일 장부·법규·외부 demand 및 봉인 기준의 재생은 아직 not found; 대체 장부와 합성 목적을 분리 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/sources.json ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md |
