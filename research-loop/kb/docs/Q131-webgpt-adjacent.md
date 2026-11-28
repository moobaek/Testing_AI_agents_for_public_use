---
id: Q131-webgpt-adjacent
question_id: Q131
domain: logistics
source: webgpt-adjacent
title: MMOG/LE 의 용량 계획 · 위기 관리 문항과 보고된 효과의 근거 수준
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q131 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q131 이웃 분야 · 최근 동향: 용량을 미리 확보할 것인가, 위기에 대응할 것인가, 그리고 절감 효과를 어떻게 증명할 것인가

조사일: 2026-11-29. 대상 기간: 2021–2026년(조사일까지 공개된 자료). Deep Research 미사용. 기존 일반 조사와 달리 운영과학(OR), 공급망 제어, 소비재·유통, 항공, 전력, 경제학·통계학 및 최근 기계학습 연구에서 같은 의사결정 구조를 찾는다. 수식은 원전의 정리·정의와 TAKT에 맞춘 제안식을 구별한다.

## 0. 요약과 기존 연구와의 경계

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q131/webgpt.md 를 GitHub에서 읽었다(529줄, blob be2ab7f3ffc82c54e819ee43fe37188faccd8a0a). 기존 보고서는 V6 조항, LG11 생산능력, TTS/TTR, KPI, AIAG·공급사 사례, 기존 학술자료 및 기본 2×2 시뮬레이션 검증을 이미 다룬다. 이 보고서는 그 자료를 다시 조사하는 대신 신규 방법과 반증 가능한 추가 실험을 제시한다.

**핵심 결론: MMOG/LE가 요구하는 용량 확인·위기 대응 절차는 운영의 최소 설계 계약이고, 85% 긴급운송비 감소·60% 재고 감소는 그 계약으로부터 수학적으로 도출되지 않는다.** 일반 조사에서 찾아낸 수치의 출처는 AIAG의 소개/사례 자료였다. 본 시각에서 중요한 것은 다른 산업에서 실제로 비용과 안정성의 상충을 해결하는 구조가 무엇인지와, 절감률을 비교 가능한 반사실 효과로 식별할 수 있는지다. MMOG 기준의 직접 근거(기존 보고서와 겹치는 필수 연결점): https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline .

| 이웃 분야의 결과 | 근거의 성격 | TAKT에서 바뀌는 점 |
|---|---|---|
| 소비재 제조업의 정규 계약 운송과 할증 운송을 함께 고려한 선제 피크 분산 | 단순 모형의 강건 최적성 정리 + 869 SKU 과거 데이터 평가, 2023 | 현재 여유 차량/도크로 미래 수요를 선행 충족하는 후보를 추가. 모든 재고를 줄이지 않는다. https://doi.org/10.1111/poms.14069 |
| 정규·신속 이중 공급에서 간단한 고정 기본량 정책과 동적 이중 목표 정책 비교 | 2계층 모형 실험 + 51개 제조기업 인터뷰, 2023 | 투어와 긴급운송의 복잡한 재최적화에 앞서 단순하고 강한 기준팔을 만든다. https://doi.org/10.1007/s00291-023-00720-4 |
| 전력 자원적정성 평가의 확률적 부족 지속시간·미공급량·한계 용량가치 | 국가 연구기관의 방법 및 공개 시뮬레이터 | 평균 차량 가동률보다 위험 발생의 시간·규모·자원별 기여를 측정한다. https://natlabrockies.github.io/PRAS/stable/resourceadequacy/ |
| 항공기 회전과 지상 처리의 통합 복구 | 모델 및 사례, 2022 | 트럭 도착이 아닌 도크 처리 이후의 다음 작업까지 연쇄적으로 평가한다. https://doi.org/10.1016/j.cor.2021.105602 |
| 공급망 상류 재고의 간접 보호효과 | 실제 재해 자료 기반 매칭 연구, 2024 | 조립 공장의 재고 감소를 상류 전가와 구분한다. https://doi.org/10.1002/joom.1332 |
| 시차를 두고 도입하는 정책의 인과추정 | 식별 조건과 추정법, 2021 | 공급사별 도입 전후 비교를 개선하되 시뮬레이터에서는 직접 무작위/짝 비교 우선. https://doi.org/10.1016/j.jeconom.2020.12.001 |
| 미분가능 재고 네트워크와 구조 반영 학습 | 공개 코드와 벤치마크가 있는 연구 초고, 2023–2025 | 학습은 소형 참조 환경과 후보 생성에만 먼저 적용. 실제 법규·BOM 제약은 기존 실행기에서 검증. https://arxiv.org/abs/2306.11246 |

판정 분류: [규범] 발행기관의 요구, [정리/정의] 가정이 명시된 수학적 결과, [모형실험] 합성 또는 실측 입력을 사용하는 계산 실험, [실증] 관측/준실험 자료, [개념] 논설·프레임워크, [제안] 본 보고서의 전이 설계, [미확인] not found. 실증도 자동으로 인과효과가 되는 것은 아니다.

검색·접근: 공급망 스트레스 테스트와 viability, volume flexibility/peak shaving, multisource inventory/order tracking, airline recovery, electricity resource adequacy, inventory slack earthquake, staggered adoption, deep inventory learning 등을 검색했다. Springer의 Hamdouch 등 및 Ivanov·Dolgui 본문, SAGE의 피크 분산 본문, PRAS 결과 명세, RIETI 기관 초록, EC/OECD/IMF 기관 게시물, arXiv 원문, 코드 README 및 CRAN 메타데이터를 확인했다. INFORMS 일부는 공개 초록, Elsevier/Wiley/Taylor & Francis 일부는 직접 열기에서 403 또는 타임아웃으로 발행사 검색 색인/초록과 공개 서지정보를 확인하는 데 그쳤다. 숫자가 초록 수준에서만 확인된 경우 표시한다. 유료 MMOG 전문 및 비공개 기업 데이터 구매, 코드 실행, 실제 판 실험은 하지 않았다. 이는 선택된 문헌에 대한 전이 연구이지 체계적 전수 문헌고찰은 아니다.

## 1. (a) 이웃 분야의 공통 의사결정 구조

### 1.1 MMOG의 요구를 제어 문제로 번역하기

[규범] 기존 보고서의 V6 대조표에 따라 3.2.2.1–2는 고객 수요 및 공급망 자원을 검토하고 제약을 전달하는 F3 기준, 2.5는 위기 시 계획·고객 및 공급사 통보·회복 협조·사후 개선을 요구하는 F2 기준이다. 1.7 및 6.9의 비상 계획·하위 공급망 리스크 관리와 함께 해석해야 한다. 기준은 특정 최적화 기법 또는 절감률을 강제하지 않는다. 출처: AIAG/Odette V5/V6 비교표(2023), https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf .

[제안] 이웃 산업의 관점에서 위 기준은 예측 가능한 정상 용량, 불확실할 때 확보하는 선택권, 실제 사건 후의 복구 행동이라는 서로 다른 경제적 계약으로 구현할 수 있다. 비용을 일으키는 결정은 아래처럼 시점을 분리한다.

| 결정 단계 | 당시에 알 수 있는 정보 | 결정값 | 나중에야 알게 되는 값 |
|---|---|---|---|
| 계획·예약 | 주문/예측 버전, 달력, 계약 기본용량, 위험 시나리오와 과거 오차 | 정규 투어 슬롯, 도크 예약, 예비차 예약, 허용 완충재고 | 실제 중단 여부와 수요 오차 |
| 선제 배차 | 현재 재고, 이미 약속한 차량, 도크 시간표, 예측 위험 | 선행 공급량, 정규 슬롯 이동, 예비 자원 보유 | 정확한 도착시간, 후속 주문 변경 |
| 사건 후 대응 | 관측된 중단, 실제 재고, 확정된 대체로, 현재 예상 복구시간 | 긴급차 호출, 공급 우선순위, 보류 및 재경로 | 아직 관측하지 못한 다음 고장 및 진짜 복구시각 |
| 정상화 | 공급·도크·운행의 실제 복구 확인, 밀린 작지와 남은 예약 | 해제, 정상 투어 재동기화, 예비자원 재예약 | 장기 안정성 |
| 도입효과 평가 | 사전 고정한 비용 정의와 양쪽 정책, 실행 후 동일 외생 테이프 | 효과 크기·불확실성·기각 여부 | 현장으로의 외적 타당성 |

정규/긴급 공급과 미래 부하 분산의 근거: https://doi.org/10.1111/poms.14069 ; 용량 예약/사후 조달 구분: Federgruen, Liu, Lu (2022), Production and Operations Management 31(7), 2789–2805, https://doi.org/10.1111/poms.13715 ; 운영 중 네트워크 복구: https://doi.org/10.1016/j.cor.2021.105602 .

### 1.2 관측 가능한 상태와 불확실성

[제안] t는 30초 틱, H는 계획창의 길이(틱), T는 판 종료 틱이다. Leipzig T=24,780은 내부 brief의 잠정값이며 다른 판에 동일값을 강제하지 않는다. 프로젝트 brief 및 기존 Q131 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q131/webgpt.md 에 근거한다.

정책 입력은 다음 정보 집합으로 제한한다.

$$
\mathcal F_t=\sigma\{I_{\le t},P_{\le t},D^{rev}_{\le t},
K^{obs}_{\le t},V_{\le t},Z^{obs}_{\le t}\}.
$$

I는 품목·노드별 현재 가용 재고(개/운반구), P는 출고 확정 및 수송 중 파이프라인(개, 예정 도착 틱, 예약 상태), D^{rev}는 당시 알려진 일정/수요 예측, K^{obs}는 당시 알려진 생산·도크·운송의 가용 용량, V는 차량 위치·적재량·법적 잔여 운행시간, Z^{obs}는 관측된 중단·통보 상태다. 외생 사건을 W, 물리 상태를 X, 결정 u라 하면

$$
X_{t+1}=f(X_t,u_t,W_{t+1}),\qquad
u_t=\pi(\mathcal F_t),\quad u_t\in\mathcal A(X_t).
$$

f는 기존 엔진의 이벤트 전이, A는 물리·운전 법규·자원·승인 조건을 모두 만족하는 결정집합이다. 예측과 실제 수요는 다른 데이터 객체다. 미래 W를 평가기가 알고 있더라도 정책에는 제공하지 않는다. 사후 완전정보 최적화는 하한/오라클 비교용으로만 별도 표기한다. 구조의 참고: Alvo, Russo, Kanoria, 2023 arXiv 연구 초고 https://arxiv.org/abs/2306.11246 ; Ivanov·Dolgui의 2021/2022 스트레스 테스트 프레임워크 https://doi.org/10.1007/s12063-021-00194-z .

## 2. (b) 운영과학·제어: 정상 용량과 긴급 옵션을 경제적으로 분리

### 2.1 유한 기간 계약 용량과 비상 용량

[방법/모형] Awi Federgruen, Zhe Liu, Lijian Lu (2022), Dual sourcing: Creating and utilizing flexible capacities with a second supply source, Production and Operations Management 31(7), 2789–2805. https://doi.org/10.1111/poms.13715 . 두 공급원의 조달 시간, 고정·변동 비용, 용량 제한과 용량 계약을 고려하는 유한기간 단일품목 모형이다. 전략적 확보와 전술적 사용을 분리하며, 일부 리드타임 조합에서 정책 구조를 규명하고 일반 조합에서는 휴리스틱과 경계를 제시한다. 이번 조사에서는 발행사 초록을 확인했다. 일반 네트워크의 최적성은 주장하지 않는다.

[제안] TAKT에서는 기존 차량 비용을 그대로 보존하되, 추가적인 긴급 운송 선택권을 다음처럼 독립 객체로 표현한다.

$$
0\le x_{r,b}\le k_{r,b},\quad
0\le y_{r,b}\le z_{r,b}\bar k^e_{r,b},\quad z_{r,b}\in\{0,1\}.
$$

$$
C^{reserve}=\sum_{r,b} a_{r,b}v_{r,b},\qquad
C^{call}=\sum_{r,b}(f_{r,b}z_{r,b}+c^e_{r,b}y_{r,b}).
$$

r은 차량군·도크 등 구분 가능한 자원, b는 계획 버킷, x/y는 정규/긴급 사용량(동일 자원단위, 예: 차량-시간 또는 운반구), k는 정규 가용량, \bar k^e는 예약·계약 및 물리 상태가 허용하는 추가 가용량, v는 사전 확보량, a는 예약 단가, z는 발동 여부, f는 호출 고정비, c^e는 긴급 변동비다. 예약하면 항상 쓸 수 있다는 가정은 금지하며 리드타임과 실제 차량·기사 가용을 따로 둔다. 자사 보유차를 긴급 상태로 재할당하는 경우 실제 추가 비용이 없을 수 있으므로 모든 긴급 운송을 자동 할증 처리하지 않는다. 이미 운송 원장에 포함된 금액은 재합산 금지.

이 식은 계약 계측을 위한 제안이다. 실제 자동차 공급사 계약의 예약비·호출비·추가 운임 범위: not found. 구매한 운송 용량이 없는 현 버전이라면 먼저 합성 계약으로 별도 실험한다.

### 2.2 FMCG의 Lookahead Peak-Shaving: 급한 운송을 사전에 피하는 방법

[정리/모형실험] Joren Gijsbrechts, Christina Imdahl, Robert N. Boute, Jan A. Van Mieghem (2023), Optimal robust inventory management with volume flexibility: Matching capacity and demand with the lookahead peak-shaving policy, Production and Operations Management 32(11), 3357–3373. https://doi.org/10.1111/poms.14069 ; 본문 https://journals.sagepub.com/doi/10.1111/poms.14069 .

핵심은 미래의 높은 부하를 예견할 때 현재의 남는 정규 계약용량으로 물량 일부를 미리 당겨오는 것이다. 일반적인 사후 평활화는 수요 피크가 지난 뒤 부족분을 회복하지만, 선제 피크 분산은 피크 이전으로 주문을 이동한다. 논문은 기본용량 k_t를 초과할 때 추가 단가 c_p가 붙는 단일 조달·backlogging·볼록 비용 모형에서 강건 최적 정책 구조를 구한다. Theorem 1의 최적 lookahead 기간은

$$
s^*=\left\lfloor\frac{c_p}{h}\right\rfloor.
$$

c_p: 기본 비용에 추가되는 단위 프리미엄(화폐/개), h: 단위·기간당 보유비(화폐/개/기간), s*: 기간 수. 논문 Assumption 2에는 전체 계획창이 floor(c_p/h) 및 floor(c/b)를 초과한다는 조건이 포함된다(c는 기본 단위 조달비, b는 단위·기간당 부족 비용). 이 정리는 원문의 단일 조달 및 불확실성 집합·비용 가정 하에서만 성립한다. 30초 틱으로 바로 옮기면 보유비와 조달량의 단위가 달라지므로 틱당 환산이 필요하다.

[제안, 단순 유도] 차량 1회로 q개를 미리 보내는 후보가 있고, δ기간 이후 예상 정규용량 부족 q개를 해소한다고 하자. 일반 이동비가 동일하고 미래 긴급 호출을 실제로 대체한다면

$$
B(q,\delta)=q c_p - q h\delta - \Delta C^{handling}
-\Delta C^{opportunity}.
$$

B는 비용절감(화폐), ΔC^{handling}은 조기 입고·추가 보관 처리 비용, ΔC^{opportunity}는 선행 공급을 위해 지금 다른 품목 운송을 포기하는 비용이다. B>0이어야 경제적으로 후보가 된다. q와 δ는 이미 알고 있는 예측 및 실제 가능 슬롯으로 산정한다. 이것은 원 논문의 정리 자체가 아닌 직관을 옮긴 식이다. 다품목 BOM, 한 번에 여러 부품을 실어 가는 트럭, 도크 혼잡·운전시간·선행 제조 완료 제약이 있는 TAKT에서는 B 하나로 최적성 주장 금지. 경쟁하는 후보를 동시에 시뮬레이터로 검증한다.

[제안, 소형 기준 모형] 단일품목·일정 시간 버킷에서 다음 선형 계획으로 구현을 먼저 대조한다.

$$
\min_{r_b,e_b,I_b,B_b}\sum_b
[c(r_b+e_b)+c_pe_b+hI_b+pB_b]
$$

$$
I_{b+1}-B_{b+1}=I_b-B_b+r_b+e_b-d_b,\quad
0\le r_b\le k_b,\quad 0\le e_b\le k_b^e,\quad I_b,B_b\ge0.
$$

d_b는 해당 버킷 수요(개), r_b/e_b는 해당 버킷 내 도착 가능한 정규/긴급 공급(개), I/B는 버킷 경계 보유량/미충족량(개), c,c_p는 화폐/개, h,p는 화폐/개/버킷이다. 리드타임이 0보다 크면 r_b/e_b를 주문 시점에서 도착 시점으로 이동하여 쓰고, 미도착 파이프라인을 따로 저장한다. 위 LP는 결정 시점 알려진 수요에 대한 완전정보 예제의 하한 또는 소형 참조용이다. 실제 정책은 관측된 예측에 대해 매번 재계산하고 첫 실행만 적용한다. 기본용량 및 추가 운송의 실제 총비용을 한꺼번에 계산하므로 프리미엄 비중만 낮추는 잘못된 목적함수를 방지한다.

[모형실험 수치의 주의점] 소비재 제조기업 869 SKU, 2019년 4분기 약 3개월 자료, 매일 향후 40일 예측이 사용되었다. 앞 1.5개월에서 매개변수 조정, 뒤 1.5개월 평가; 기본용량은 SKU별 학습기간 평균으로 설정하였다. 실험은 h=1, c=0, b=9(모형 서비스 수준 90% 대응), c_p=2를 사용한다. 본문은 제안 비용을 1로 정규화했을 때 z-score 기준이 6.7% 높고 days-of-sales 기준이 40% 초과 높다고 기술하며, 초록은 6.7% 절감이라고 표현한다. 엄밀히 본문 비율 C_old/C_new=1.067이면 기존 기준 감소율은 1-1/1.067, 약 6.28%이다(본 보고서 계산). 따라서 분모를 반드시 명시한다. 고정 h=1, b=9 등이 실제 자동차 공장의 화폐단가라는 근거는 not found. 산업에서 6.7%를 실제 구현 후 실현한 독립 감사 결과도 not found. 출처: 같은 논문 Performance on a real data set, Figure 8, https://journals.sagepub.com/doi/10.1111/poms.14069 .

### 2.3 이중 공급과 TBS/DIP: 복잡한 배차를 이겨야 할 강한 기준팔

[모형실험/실증 입력] Younes Hamdouch, Youssef Boulaksil, Kilani Ghoudi (2023), Dual sourcing inventory management with nonconsecutive lead times from a supply chain perspective: a numerical study, OR Spectrum 45, 1013–1041, https://doi.org/10.1007/s00291-023-00720-4 ; 공개 본문 https://link.springer.com/article/10.1007/s00291-023-00720-4 . 단일품목·2계층에서 느린 정규 공급과 빠른 신속 공급을 비교한다. 구매자 비용만이 아니라 공급자 비용과 이익까지 고려한다. Tailored Base-Surge(TBS)는 정규 공급원에 일정량을 요청하고 신속 공급은 재고 상황에 맞추며, Dual-Index Policy(DIP)는 두 공급원별 목표 재고위치에 따라 물량을 결정한다.

[제안, 정책 구조를 단순 구현] 기간 t에서 재고위치 IP^e_t는 순재고(보유-백로그)와 현재까지 발주된 물량 중 빠른 리드타임 L_e 이내에 도착할 물량의 합(개), IP^r_t는 순재고와 정규 계획기간에 해당하는 확정 미도착 물량의 합(개)이다. L_r≥L_e. 도착 이벤트의 경계(발주 전후)는 테스트에 고정한다. 목표 S_e, S_r 및 기본량 q_0는 개발판에서 정한다.

$$
q^r_t=q_0,\quad q^e_t=[S_e-IP^e_t]^+\quad(\mathrm{TBS})
$$

$$
q^e_t=[S_e-IP^e_t]^+,\quad
q^r_t=[S_r-IP^r_t-q^e_t]^+\quad(\mathrm{DIP}).
$$

여기서 [x]^+=max(x,0). 위 식은 주문량(개/검토기간) 후보를 만드는 전이용 근사이다. q_0의 정규 주문이 같은 빠른 리드타임 경계 안에 도착한다면 IP^e_t에 해당분을 포함해야 한다. 정규 리드타임이 더 길다고 가정한 단순 버전에서는 포함하지 않는다. 각 후보는 용량·MOQ·트럭 경로·도크의 실현 가능량으로 투영하며, 투영된 주문량과 원래 목표를 모두 기록한다. 정확한 원 모형은 논문 §3을 따로 재현한다. 이 식만으로 다품목 네트워크 최적성을 보장하지 않는다.

실제 판에서는 정규 투어의 기본 흐름을 변동 없이 유지하되 긴급 운송 후보만 shortage projection으로 만든 간단한 TBS형과, 정규까지 재계산하는 DIP형을 대조한다. 정규 공급원과 긴급 공급원이 물리적으로 같은 도로·도크·공장에 의존하면 둘은 독립적인 백업이 아니다. 동일 고장 이벤트로 둘을 함께 막는 시험이 필요하다.

[수치] 저자들의 UAE 제조기업 51곳 인터뷰에서 신속·정규 공급원의 리드타임 차이는 평균 약 2주, 상대 구매비 차이는 평균 약 8%였다. 계산 실험에서 TBS가 유리해지는 평균 교차점은 3.84기간, 일반적으로 약 4기간; 인터뷰의 리드타임 차이 중 66%가 적어도 4기간이었다. 교차점은 수요 불확실성, 신속 조달비, 정규 조달비 및 보유비에 따라 변했다. 인터뷰에서 TBS를 이미 시행했다고 답한 관리자는 없었다. 따라서 정책 도입 전후 실현 절감률을 측정한 자료가 아니다. 업체 이름은 비공개. 기간을 TAKT의 30초 틱으로 임의 대응시키지 않는다. 2주 리드타임 차이는 8.6일 판의 바깥까지 갈 수 있으므로 현 판에서 해당 해외 조달 모델을 재현했다고 할 수 없다. 직접 이전할 것은 정규 기반량+동적 추가 대응의 구조와 비용 검증이지 위 숫자가 아니다. 출처: 같은 논문 §5, Fig. 6, §5.1, https://link.springer.com/article/10.1007/s00291-023-00720-4 .

### 2.4 대기행렬·위치 기반 긴급조달: 모든 정보를 다 사용해야 하는가

[정리/모형실험] Jing-Sheng Song, Li Xiao, Hanqin Zhang, Paul Zipkin (온라인 2021, 권호 2022), Smart Policies for Multisource Inventory Systems and General Tandem Queues with Order Tracking and Expediting, Operations Research 70(4), 2421–2438. https://doi.org/10.1287/opre.2021.2124 . 다수 공급원과 확률적 리드타임을 대기행렬로 모델링하고 실시간 추적을 이용하는 정책을 제시했다. Policy-M은 다양한 공급원 선택을 허용하되 신속화 결정에서 상류 혼잡 정보를 생략하고, Policy-E는 일반 공급원에서 주문하되 긴급화에 더 넓은 정보를 활용한다. 논문 공개 초록에 따르면 계산 실험에서 최선의 M이 대부분 E보다 저비용이며 일반 정책의 추가 개선은 작았다. 구체적 백분율: not found(본문 전문 미확인). 이는 상류 혼잡 정보가 불필요하다는 보편적 정리가 아니며, 곱형 정상상태 해를 얻는 특수 정책에서의 결과다.

[제안] 세 가지 후보를 계산비용까지 비교한다: (1) shortage까지 남은 시간과 도착 ETA만 보는 정책, (2) 도크·상류 혼잡 및 복구 분포를 추가하는 정책, (3) 완전한 모형 기반 재계산. 제약이 없는 정확한 신호와 그 신호에 대해 허용되는 행동을 구분한다. 의사결정에 영향을 주지 않는 정보까지 비용을 지불해 추적할 이유가 있는지 ablation으로 검정한다. 통제기법의 핵심은 최신 정보를 항상 최대한 수집하는 것이 아니라 정보의 한계 가치이다. 일반화된 대기행렬의 정상상태 공식 자체는 유한기간·공유 트럭·BOM 결합 시스템에 전용하지 않는다.

## 3. (b) 전력·항공·의료: 위기 대비와 복구를 평가하는 독립 시각

### 3.1 전력 자원적정성: 공급 부족을 빈도, 지속시간, 규모로 나눠 본다

[정의/권위 자료] National Laboratory of the Rockies, Probabilistic Resource Adequacy Suite(PRAS), Resource Adequacy Background 및 Result Specifications(열람 시 문서 생성일 2026-02-24). https://natlabrockies.github.io/PRAS/stable/resourceadequacy/ ; https://natlabrockies.github.io/PRAS/stable/PRAS/results/ . 전력 분야는 발전 및 전달 가능한 전력, 고장, 수요 변동을 시간순 모의실험해 EUE(기대 미공급 에너지), LOLE(기대 부족 발생 기간 수) 등의 위험을 평가한다. 단순 정격 용량만으로 적정성을 판단하지 않으며, 자원 추가/제거로 부족 위험의 변화를 측정하는 용량기여도도 별도 계산한다. 2022년 EPRI의 관련 지표 보고서: de Mijolla, Bello, Danti Lopez, Entriken, Hytowitz, Lannoye, Ranola, Roark, Tuohy, Wang, Resource adequacy for a decarbonized future: A summary of existing and proposed resource adequacy metrics, Tech. Rep. 3002023230, https://www.epri.com/research/products/000000003002023230 (PRAS 문헌목록 확인; 보고서 전문 직접 검증하지 않음).

[제안] 전력망의 EUE/LOLE의 대응물을 TAKT에서 아래와 같이 정의한다. 정지비에만 의존하지 않고 병목이 발생할 때의 물리적인 서비스 결손을 계측한다.

$$
L_{p,t,s}=\mathbf1\{\text{p가 수요 및 시작 가능 공정조건을 갖고 있지만 재료 부족으로 시작 불가}\}
$$

$$
\widehat{\mathrm{MLOH}}_p=\frac{\Delta t}{n}
\sum_{s=1}^n\sum_{t=0}^{T-1} L_{p,t,s}.
$$

$$
\widehat P_{\mathrm{any}}=\frac1n\sum_s
\mathbf1\{\exists(p,t):L_{p,t,s}=1\}.
$$

Δt=1/120 h/틱, n은 독립 시드 수, MLOH는 material-loss-of-hours에 해당하는 본 보고서의 임시 명칭(h/판/공장)이다. 네트워크 전체 시간이 필요할 때 공장 합계 plant-hours와 어느 한 공장이라도 멈춘 시계시간을 구분한다. P_any는 판 중 최소 한 번이라도 발생한 재료 부족의 확률 추정치다. 기존 idle 비용과 L은 정의 및 이벤트 경계를 대조해 동일 여부를 확인한다.

$$
U_s(T)=\sum_{o:d_o\le T} q_o^{unfulfilled}(T),\qquad
\widehat U=\frac1n\sum_s U_s(T).
$$

q_o^{unfulfilled}(T)는 T에 아직 완료되지 않은 납기 내 작지 잔여 완성품 수량(개)이다. 부분완료를 엔진이 관측하지 못하면 잔여값 대신 미완결 작지 전체량을 별도 명칭으로 사용한다. U는 마감시점 부족의 스냅숏이며 EUE의 정확한 물리적 등가물이 아니다. 틱별 동일 미결량을 더한 backlog-area는 개·틱으로서 U와 다른 지표이다. 서로 다른 완성품을 무가중 합산하기 어렵다면 제품군별로 분리한다.

[제안] 자원 여유의 가치:

$$
\Delta R_r=R(k)-R(k+\delta k_r),\qquad
v_r=\frac{\Delta R_r}{\delta k_r}.
$$

R은 동일 시드에서 추정한 MLOH, U 또는 꼬리 비용 위험, δk_r는 추가 가능한 자원 단위(차량 1대·도크 1개·운반구 여유 1개 등). v_r는 위험 감소량/자원단위이고 비용 차이를 쓰면 화폐/자원단위. 서로 다른 자원은 단위가 다르므로 추가 자원 확보비를 함께 표시한다. 동일 차량을 더 투입해도 도크가 포화되면 한계가치가 낮거나 음수가 될 수 있다는 것은 TAKT의 검증 가설이지 이미 측정한 결과가 아니다. 전력산업의 허용 LOLE 수치 또는 신뢰도 기준을 자동차 공급망에 그대로 적용할 근거: not found.

### 3.2 금융 꼬리 위험과 물류 위기 스트레스

[정의] R. Tyrrell Rockafellar, Stanislav Uryasev (2000), Optimization of conditional value-at-risk, Journal of Risk 2(3), 21–41, https://doi.org/10.21314/jor.2000.038 ; 일반 손실 분포에 대한 후속 연구(2001 working paper, 2002 Journal of Banking & Finance 26, 1443–1471), https://ssrn.com/abstract=267256 . CVaR는 평균 성과뿐 아니라 큰 손실이 발생하는 꼬리 영역을 평가할 수 있게 한다. 이 개념은 2021년 이후 발명된 것은 아니며, 최근 공급망 스트레스 및 전력 부족 위험 연구에 전이 가능한 기초 방법이다.

[정의/제안] C_s는 해당 시드의 보정 전체 비용(화폐), ω_s는 사전에 설정된 시나리오 가중치(합 1), α는 신뢰수준. 유한 표본의 경험적 정의는

$$
\widehat{\operatorname{CVaR}}_\alpha(C)=
\min_{\eta\in\mathbb R}\left[
\eta+\frac1{1-\alpha}\sum_s\omega_s(C_s-\eta)^+
\right].
$$

η는 화폐 단위의 보조 임계값이다. 이 정의는 이산 손실의 분위수에 점질량이 있을 때도 단순한 '분위수 초과값의 평균'보다 명확하다. 제안 위험 목적:

$$
J_\lambda(\pi)=(1-\lambda)E[C(\pi)]
+\lambda\operatorname{CVaR}_\alpha(C(\pi)),\quad 0\le\lambda\le1.
$$

λ와 α는 사용자가 승인할 위험 선호값이지 MMOG 요구 수치가 아니다. 현실적 사건 확률을 모르면서 인위적 극단 스트레스 빈도를 곧 실제 발생확률이라 부르지 않는다. 확률가중 경험적 CVaR와 시나리오별 worst-case 결과는 따로 표시한다. 예를 들어 15개 동일 가중 시드에서 α=.95라면 유효 꼬리 질량이 0.75개 표본뿐이어서 추정치가 극단 한 점에 좌우된다. 그런 소규모 자료에서는 시드별 최대값·상위 사례 및 차분을 제시하고 꼬리 신뢰구간을 확정적으로 주장하지 않는다(표본수 산술에 따른 판단). 평균 비용이 절감되어도 서비스 꼬리 위험이 악화되면 위기 대응 기능의 채택을 보류할 근거가 된다.

[개념/기관 연구] Dmitry Ivanov, Alexandre Dolgui (온라인 2021, 권호 2022), Stress testing supply chains and creating viable ecosystems, Operations Management Research 15, 475–486, https://doi.org/10.1007/s12063-021-00194-z . 장기 위기를 단일 공급사 중단의 복구만으로 설명하지 않고 상호 연결된 공급망 생태계의 적응·존속까지 고려하며 디지털 트윈 스트레스 테스트 지침을 제시한다. 개념 논문으로서 특정 절감률의 직접 검정은 아니다. Béatrice Dumont, Xosé-Luís Varela-Irimia (2024), European Commission, Single Market Economics Papers, Supply Chain Stress Tests for Critical Inputs: A Proof-of-Concept, https://single-market-economy.ec.europa.eu/publications/supply-chain-stress-tests-critical-inputs-proof-concept_en ; DOI https://doi.org/10.2873/1355245 . 기업 단위 부문별 공급망을 대상으로 중요 투입재 외생 충격의 스트레스 테스트를 제안한다. 본 조사에서는 기관 게시문을 확인했다. 원 보고서의 특정 기업별 매개변수·효과 크기: not found.

[제안] 스트레스 종류를 분리한다. 단일 시설·간선 고장(N-1형), 공동 원인으로 다수 시설/간선 저하, 수요와 공급의 동시 변동, 수송정보 지연, 예비자원 미가용, 복구 후 지연의 전파. 발생확률을 확보하기 전에는 강도를 합성 입력으로 정의하고, 위기를 예측한 것이 아니라 조건부 성능을 측정했다고 말한다. 8.6일 판 밖으로 이어지는 사건은 복구 미관측으로 표시하고 고정 연장 평가 또는 상·하한을 별도로 제시한다.

### 3.3 항공의 통합 복구: 지상 조업과 다음 운항까지 본다

[모형실험] Jan Evler, Martin Lindner, Hartmut Fricke, Michael Schultz (2022), Integration of turnaround and aircraft recovery to mitigate delay propagation in airline networks, Computers & Operations Research 138, 105602. https://doi.org/10.1016/j.cor.2021.105602 ; 발행사 https://www.sciencedirect.com/science/article/pii/S0305054821003221 . 항공기의 회전 일정·공항 처리 자원의 제약을 결합하고 rolling horizon으로 하루 운항 복구를 평가한다. 프랑크푸르트 허브 주변 17개 aircraft rotations 사례. 발행사 검색 색인 및 초록 확인, 직접 본문 열기 403. 정확한 비용/지연 개선 범위: not found.

[제안] 유사점은 트럭을 목적지에 도착시키는 것만으로 작지가 해결되지 않는다는 사실이다(사용자 제공 엔진 정의에서 도출). 도착 후 도크 대기, 적하, 재고 반영, 조립의 다른 부품 확보, 다음 투어 가능시간까지 고려한다.

$$
S_j\ge A_j,\quad F_j=S_j+u_j,\quad
S_{j'}\ge F_j+\tau_{j,j'}\quad\text{(같은 자원으로 연속 처리할 때)}.
$$

A_j는 도착 또는 준비시각(틱), S_j/F_j는 작업 시작/완료시각(틱), u_j는 작업 소요(틱), τ는 다음 작업으로의 이동 및 설정시간(틱)이다. 여러 도크/기사에서 같은 시간대에 할당될 수 있는 작업량을 가용량 이하로 제약한다. 조립 배치 j는 추가로 모든 b_{ij} 부품이 실제로 가용해야 한다. 아래 스코어는 제안식이다.

$$
\Delta J(a\mid\mathcal F_t)=
E[C_H(\text{hold})-C_H(a)\mid\mathcal F_t]
-\Delta V_H(a).
$$

C_H는 동일 예측 시나리오로 H기간 평가한 비용, ΔV_H는 후보 a로 늘어난 말기 비용 대용값(예: H 이후 밀린 작지·자원 부족). V의 부호는 비용 증가가 양수. 추가운송비가 C_H에 포함되어 있다면 다시 차감하지 않는다. 기존 프로젝트의 do-it vs hold 축약 장부를 시간·제약·기말 영향까지 확장한다. 항공 모형의 지연 배수나 승객 환불단가 자체를 부품공장에 적용하지 않는다.

[모형실험] 의료의 급증 용량 배치도 같은 시간·공간적 제약 문제의 예다. 2026년 공개된 Optimal hospital capacity management during demand surges 연구는 강건 MILP로 급증 환자용 병상과 환자 이송을 최적화하고 과거 병원 자료에서 63일 동안 32회 환자 이동으로 추가 급증 용량 필요를 약 90% 감소시킬 수 있었다고 보고한다. 이는 실제 시행 후 관측한 절감률이 아니라 후향 모형의 조건부 결과다. 출처: PubMed PMID 42340506 https://pubmed.ncbi.nlm.nih.gov/42340506/ (초록 확인; 본 연구의 전체 저자/권호와 비용 계수는 not found로 두며 이 수치를 핵심 근거로 사용하지 않는다). 환자의 임상 우선도나 안전 기준은 부품 물류의 비용·작지 우선순위와 등치할 수 없다.

### 3.4 롤링 호라이즌은 일정표가 아니라 피드백 제어 계약이다

[제안] 실제 제어 알고리즘의 공통 구조로 다음을 권한다. 해당 구조의 최근 전이 근거는 위 항공 복구 및 피크 분산 연구다: https://doi.org/10.1016/j.cor.2021.105602 ; https://doi.org/10.1111/poms.14069 .

$$
\min_{u_{t:t+H-1}\in\mathcal A}
\sum_{\omega\in\Omega_t}p_\omega
\left[\sum_{\tau=t}^{t+H-1}c(X^\omega_\tau,u^\omega_\tau)
+V(X^\omega_{t+H})\right].
$$

u_t는 모든 시나리오에서 공통(현재 정보에만 의존)이어야 하며 향후 조치의 차이는 그 차이를 알게 되는 관측 시점 이후 허용한다(nonanticipativity). X는 상태, Ω_t는 현재 관측으로 생성한 미래 시나리오, p는 가중치, c는 비용/틱, V는 말기 비용(화폐)이다. 첫 결정만 실행하고 새로운 수요·ETA·가용용량이 관측되면 재계획한다. 실제 실행까지 걸린 계산시간도 정책이 의사결정할 수 있는 시간 예산에 포함한다. 모든 30초 틱에서 전역 MILP를 실행해야 한다는 요구는 not found. 실시간 계산기한을 초과하면 합법적 기본팔로 되돌아가고 그 횟수도 실패율로 기록한다. 계획창 말기에 모든 문제를 미루는 현상을 줄이기 위해 명시적인 말기 잔여 작업 비용, 공통 drain, 확정 서비스 지표를 사용한다.

## 4. (c) 경제·통계: 실제 위기 자료와 절감률의 증거 수준

### 4.1 상류 재고의 가치는 어디에 존재하는가

[실증] Christian F. Durach, Yves Peers, Y. Wang, T. Repasky (2024), Mitigating upstream disruptions: Effects of extended inventories in first- and second-tier suppliers, Journal of Operations Management 70(8), 1261–1285. https://doi.org/10.1002/joom.1332 ; 발행사 https://onlinelibrary.wiley.com/doi/full/10.1002/joom.1332 . 2011년 일본 대지진 영향을 받은 구매자–1차–2차 공급자 관계를 덜 영향을 받은 유사 기업과 비교한다. 발행사 초록에서 1·2차 공급자 재고 여유와 재해 이후 구매자 성과 사이의 보호효과, 직접 공급자의 역할, 공급자를 둘러싼 경쟁에 따른 보호효과 약화가 보고됐다. 상세 표본수·회귀 계수·재고 절감률: not found(직접 본문 403).

[제안] TAKT의 재고 목표는 공장 개별 재고가 아니라 완충재고 위치 및 실제 도달 가능성이다. 단순 비율 대신 동일한 서비스 조건에서 재고의 네트워크 총량과 위치별 한계 효과를 비교한다.

$$
\bar I^{value}=\frac1T\sum_{t=0}^{T-1}\sum_{p,i}v_i I_{p,i,t},
\qquad
\Delta R_{p,i}(q)=R(I)-R(I+q e_{p,i}).
$$

v_i는 동일한 기준의 품목단가(화폐/개), I는 가용 재고(개), q는 추가한 수량, e_{p,i}는 해당 품목-노드 좌표의 단위 벡터. R은 부족 위험/비용이다. 파이프라인 재고 및 공장 내 WIP는 별도 층으로 보고 중복 합산하지 않는다. 총량을 고정한 채 다른 곳으로 옮기는 실험에서는 추가분과 제거분의 품목·수량 및 초기 투자액을 명시한다. 같은 품목이라도 운송 및 공급 변환을 통해 필요한 시간 안에 도달하지 못하면 실제 보호 재고가 아닐 수 있다.

[실증] Hongyong Zhang, Ha Thi Thanh Doan (RIETI Discussion Paper 23-E-018, 2023; 2025 온라인, Emerging Markets Finance and Trade 62(2), 2026, 487–506), Global Sourcing and Firm Inventory during the Pandemic. https://www.rieti.go.jp/en/publications/summary/23030012.html ; https://doi.org/10.1080/1540496X.2025.2536689 . 2015년 1분기–2021년 2분기 일본 제조기업 분기 조사자료에서 수입기업의 중간 투입재 재고가 팬데믹 이후 지속적으로 증가하는 양상을 보고한다. 재고가 판매 대비 지표라는 점에 주의한다. 코로나 이전에 수입기업의 재고가 더 큰 경향도 관측된다. 인과 식별 및 정확한 계수는 기관 초록만으로 단정하지 않으며, 실제 감소율/TAKT의 보유비 탄력성은 not found. 이 자료는 일률적 재고 축소가 모든 위기에서 개선이라는 가설에 반대되는 실증 동향을 제공하지만, JIT 자체가 실패했다는 실험은 아니다.

### 4.2 다양화도 비용이 있다: 평균 손실과 극단 안정성은 다르다

[기관 모형/실증] JaeBin Ahn, Brandon Joel Tan (2025), Supply Chain Diversification and Resilience, IMF Working Paper WP/25/102, https://www.imf.org/en/publications/wp/issues/2025/05/23/supply-chain-diversification-and-resilience-567065 ; DOI https://doi.org/10.5089/9798229011419.001 . 다국가·다부문 일반균형 모형에서 거래·노동 등 마찰과 공급 전환의 어려움을 고려한다. 대규모 충격 가능성이 충분할 때 특정 수입재의 다변화가 편익을 낼 수 있지만 효율 비용이 따른다는 연구 결과다. 자동차 개별 품목용 임계확률은 not found.

Antoine Berthou, Chiara Criscuolo, Antton Haramboure, Lea Samek, Jayen Chua (2025), Tracking the risks in production networks: A focus on natural disasters, OECD Science, Technology and Industry Working Papers, https://doi.org/10.1787/b403cf47-en . 큰 자연재해의 직접 피해 국가 연간 수출 성장에 약 6% 감소가 보고되며, 모형에서 해외 재해가 OECD 제조산출을 연평균 0.12% 감소시키는 결과가 제시된다. 공급 지역을 재배치하는 전략에서 평균 손실과 극단적 변동에 대한 목표가 달라질 수 있다. 이는 국가·산업 수준 자료이며 개별 트럭 운행과 조립 정지율에 대한 관측이 아니다. 6%의 정확한 경제계량 단위는 기관 요약의 표현을 유지한다(백분율과 퍼센트포인트로 임의 변환하지 않음). 개별 원자재와 본 판의 8.6일 충격 확률로 환산하지 않는다. 기관 페이지 https://www.oecd.org/en/publications/tracking-the-risks-in-production-networks_b403cf47-en.html .

[제안] 하나의 비상 공급 옵션을 추가하는 경제적 조건을 간단히 표현하면

$$
p\,(L_0-L_1)>K+(1-p)(O_1-O_0).
$$

p는 해당 기간의 충격 확률, L_0/L_1은 충격 조건부 운영비 및 서비스 손실의 기대비용(미리 지불하는 계약 비용 K 제외), O_0/O_1은 정상 조건부 비용, K는 추가 확정 예약비(모두 화폐/기간). 비용 차의 부호를 허용한다. p를 알 수 없다면 p의 여러 합성 값에서 손익분기 곡선을 그린다. 모든 판에 같은 확률을 부여하지 않는다. 공통원인 고장에 노출된 대체 공급은 L_1의 감소를 보장하지 않는다. 비용 정의와 위험 확률이 미측정이면 임계값에 실제 수치 입력: not found.

### 4.3 MMOG 효과를 식별하는 연구 설계: 전후 비교는 충분한가

[정의/식별법] Brantly Callaway, Pedro H. C. Sant'Anna (2021), Difference-in-Differences with multiple time periods, Journal of Econometrics 225(2), 200–230. https://doi.org/10.1016/j.jeconom.2020.12.001 . 여러 시점에 처리(정책 도입)가 시작될 때 코호트-시점별 평균 처리효과를 식별하는 방법을 제시한다. 조건부 평행추세를 허용하며, 이질적 효과 집계와 동시 추론을 다룬다. 본 조사에서는 발행사 초록 및 공식 R 구현 문서를 확인했다. 공식 구현 https://cran.r-project.org/web/packages/did/index.html .

$$
ATT(g,t)=E[Y_t(1)-Y_t(0)\mid G=g],\quad t\ge g.
$$

G는 최초 도입 시점, Y_t(1), Y_t(0)는 처리/비처리 잠재 결과(예: PF 추가비/실제 주문량). 동일 공장의 실제 두 결과를 동시에 관측할 수 없으므로 비교집단을 이용한다. 설명용 2시점·2집단 DiD는

$$
\widehat\tau=
(\bar Y_{treated,post}-\bar Y_{treated,pre})-
(\bar Y_{control,post}-\bar Y_{control,pre}).
$$

효과 단위는 Y와 동일하다. 도입 전 수준과 분모, 도입일, 선행 효과(도입 준비), 정책 외 변경(EDI, ERP, 수요, 운임, 공장 증설 등), 비교집단 공통충격을 확인해야 한다. 일반화된 DiD에는 비교할 수 있는 미도입/아직 미도입 집단, 도입 전 추세, 충분한 공변량 겹침, 영향의 전이 여부, 도입시점의 정의가 필요하다. 공장이 공통 공급자·트럭을 공유해 타사의 정책이 미도입 집단에 영향을 주면 비교집단이 오염될 수 있다. 이는 TAKT 적용에서 특별히 검사할 가정이다. 사전 평행추세 검정 통과만으로 사후 평행추세가 참이라고 입증할 수는 없다.

[제안] AIAG 사례 숫자를 검증할 최소 실제 연구 데이터는 공급자·품목·월별 패널이며 아래 레코드가 필요하다.

| 데이터 | 관찰 단위·필드 | 필요한 이유 |
|---|---|---|
| 처리 | 공급자 ID, MMOG 평가/도입/개선조치 실제일, 프로파일, 용량/위기 기능 여부 | 표준 점수와 실제 운영 변화 분리 |
| 결과 | 정상 운임, 긴급 추가비, 긴급 사유, 수송량, 재고 장부 가치 및 수량, OTIF | PF·재고 정의와 분모 일치 |
| 교란 | OEM별 수요, 부품군, 운송 단가, 시스템 변경, 계약 조건, 공급자/운송망 공통 사건 | 동시 발생한 다른 원인 식별 |
| 비교 | 동일 정의로 계측한 아직 미도입 공급자·도입 이전의 기간 | 반사실 추세 |
| 검정 | 실제 분석 계획, 추정량, 표본수, 신뢰구간, 이탈/결측 | 결과 선택 및 생존편향 점검 |

이 자료를 갖춘 공개 MMOG 공급사별 패널·도입 시점·85%/60%의 인과적 재현 연구: not found. 따라서 기존 보고서의 결론을 바꾸지 않는다. 소개 자료에서 큰 절감이 보고됐다는 사실은 인정하되, 그 결과의 대표성이나 MMOG 특정 조항의 한계 효과로의 전용은 기각한다. 공식 수치 출처는 기존 조사와 겹치는 불가피한 연결점: https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline .

[제안] 반면 TAKT에서는 동일 외생 입력으로 두 정책을 실행할 수 있다. 관찰연구용 DiD를 억지로 적용할 필요가 없다. 시드별 정책 효과 C_s(1)-C_s(0)를 직접 계산한다. 외생 테이프가 같고 엔진의 행동 차이만 있다면 해당 모형 안의 반사실 비교가 가능하다. 시뮬레이터 모델 오류 및 현실로의 전이는 별도의 문제다. 기준팔과 개선팔의 행동집합·가격·정보까지 같게 통제할 때만 알고리즘의 효과를 분리한다. 백업 자원을 개선팔에만 추가했다면 이는 운영 자원의 패키지 개입이다.

## 5. (b–d) ML의 최근 발전: 최적화 구조를 학습에 가져오기

### 5.1 재고 제어에서 DRL의 근거와 한계

[모형실험] Joren Gijsbrechts, Robert N. Boute, Jan A. Van Mieghem, Dennis J. Zhang (2022), Can Deep Reinforcement Learning Improve Inventory Management? Performance on Lost Sales, Dual-Sourcing, and Multi-Echelon Problems, Manufacturing & Service Operations Management 24(3), 1349–1368. https://doi.org/10.1287/msom.2021.1064 . A3C를 세 고전 재고 문제에 적용하여 기존 강한 휴리스틱 및 근사 동적계획에 필적하는 결과를 얻었다고 보고한다. 공개 초록의 결과는 정상적(stationary) 재고 환경에 대한 근거다. 초기 튜닝의 비용이 크며 일반 자동차 다품목 운행·위기 모형에 대한 직접 실증은 not found. 단순히 강화학습을 붙이면 더 나은 정책이 된다는 결론은 아니다.

Robert N. Boute, Joren Gijsbrechts, Willem van Jaarsveld, Nathalie Vanvuchelen (2022), Deep reinforcement learning for inventory control: A roadmap, European Journal of Operational Research 298(2), 401–412, https://doi.org/10.1016/j.ejor.2021.07.016 . 연구의 설계 선택과 계산·튜닝 부담을 정리한 리뷰로, 현장 도입 성과의 독립 실험은 아니다.

[제안] 보상은 기존 장부의 실제 증가분을 음수로 사용하고, 미결 작지의 경과 지각을 보정한다. 보상 변경과 정책 변경의 효과를 혼동하지 않도록 모든 팔을 동일 평가기로 채점한다.

$$
r_t=-\Delta C_{\mathrm{physical},t}
-\sum_o q_o w_o\mathbf1\{t\ge d_o,\ C_o>t\}.
$$

여기서 C_o는 완료 틱(미완료는 +∞), w_o는 지각 단가(화폐/개/틱), q_o는 작지 수량, ΔC_physical,t는 지각비를 제외한 해당 틱 비용 증가분이다. 작업 완료와 비용 발생의 경계는 t에서 t+1 사이 적분이라는 동일 규약을 사용한다. 이 식을 완료시 지각 일괄부과와 동시에 적용하면 중복 계상한다. 무할인 유한기간 평가를 유지하고 보상을 위해 임의 할인율로 말기 비용을 작게 만들지 않는다. 합법성은 벌점보다 먼저 행동 차단으로 적용한다.

### 5.2 HDPO와 구조 인식: 시뮬레이터를 학습 자료 생성기로

[모형실험/초고] Matias Alvo, Daniel Russo, Yash Kanoria (2023, arXiv:2306.11246), Neural Inventory Control in Networks via Hindsight Differentiable Policy Optimization, https://arxiv.org/abs/2306.11246 . 2025년 Columbia Business School working paper 항목 https://business.columbia.edu/faculty/research/neural-inventory-control-networks-hindsight-differentiable-policy-optimization ; 코드 https://github.com/MatiasAlvo/Neural_inventory_control . 본 보고서는 열람한 2023 초고의 결과를 기준으로 한다. 후속 판본의 저자 추가 및 제목 변경 가능성이 있으므로 재현 시 버전을 고정한다. 하나의 물류창고에서 많은 점포로 공급하는 구조를 대상으로, 과거 외생 경로를 사용하여 미분 가능한 재고 전이를 통해 정책을 학습하는 HDPO와 구조적 대칭성을 반영한 정책 네트워크를 제안했다. 알려진 최적값/경계가 있는 네 가지 문제에서 근사 최적을 보고했고 최대 60차원 상태 예제가 포함됐다. 최적해가 불명확한 대형 소매 자료에서도 휴리스틱과 비교했다. 논문은 실제 소매 네트워크에서의 무작위 도입효과 검정이나 자동차 규제 경로의 최적성 근거가 아니다.

[방법, 핵심 개념의 표기] 외생 경로 w_s, 정책 θ, 모의 장부 J라 하면

$$
\widehat J(\theta)=\frac1n\sum_s J(\theta;w_s),\qquad
\theta_{k+1}=\theta_k-\gamma_k\nabla_\theta\widehat J(\theta_k).
$$

γ는 학습률. 미래 외생 경로는 학습용 손실 계산에 사용할 수 있지만 정책의 현재 입력에는 숨겨야 한다. 본 식은 HDPO의 구조를 설명하는 일반 표기다. TAKT의 이산 배치 개시, 차량 경로 선택, 불연속 대기 및 운전시간 규칙이 미분가능하다는 보장은 없으므로 그대로 역전파하지 않는다. 부드러운 축약 모형, 휴리스틱의 가중치 탐색 또는 후보 점수 학습을 먼저 적용하고 원 엔진에서 정확히 검증한다. 서로 다른 판의 그래프 구조를 사용하되 BOM의 AND 결합과 경로 제약을 학습에서 생략하면 최종 판정에서 탈락시킨다. 2025 초고는 그래프 신경망 구조와 학습 자료 효율을 강조한다. https://business.columbia.edu/faculty/research/neural-inventory-control-networks-hindsight-differentiable-policy-optimization .

[산업 연구] Feng Liu, Ying (Bellevue) Liu, Carson Eisenach (2025), Deep inventory management with supply and capacity risk awareness, ICML 2025로 분류된 Amazon Science 연구 페이지. https://www.amazon.science/publications/deep-inventory-management-with-supply-and-capacity-risk-awareness . 실제 대규모 유통 자료를 대상으로 공급 위험, 이중 조달, 여러 제품이 공유하는 용량의 그림자가격 예측 등을 모듈별로 처리하는 접근을 소개한다. 이번에는 기관 공개 요약만 확인했으므로 ICML 본회의 정규논문/워크숍 구분, 코드 및 구체적인 개선 수치는 not found. 이 연구를 TAKT의 자동 최적화 정확도 증거로 사용하지 않는다.

[제안] 용량 희소성 가격을 계측값으로 쓰는 저비용 후보 생성법:

$$
\mathrm{score}(a)=\widehat{\Delta C}_{idle+late}(a)
-C^{inc}_{transport}(a)-\sum_r\mu_r g_r(a).
$$

g_r(a)는 후보의 추가 자원 점유량(자원-시간 등), μ_r는 해당 자원 제약의 추정 한계비용(화폐/자원단위). C^{inc}는 실제 추가 운송비다. μ는 후보를 좁히기 위한 기회비용 대용값이며 실제 원장에 새로운 지출로 더하지 않는다. 동일 자원 기회비용이 이미 예상 지각/정지비에 반영됐다면 중복 차감이 생길 수 있으므로 score와 완전 시뮬레이션 순위의 일치도를 검정한다. 비싸고 복잡한 학습은 강한 TBS/DIP·피크 분산 기준을 넘어설 때만 채택한다.

### 5.3 2026년: 제품 변경을 포함한 회복은 범위를 확장하지만 즉시 도입하면 안 된다

[모형실험] Yi Yang, En-Zhi Cao, Chen Peng (2026), Product change-driven stress tests for supply chains: towards resilience and viability, International Journal of Production Research 64(20), 8801–8824, 온라인 2026-05-03. https://doi.org/10.1080/00207543.2026.2666351 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2026.2666351 . 장기 부품 부족에 대응하는 제품 변경의 연쇄효과를 supplier-component-supplier 구조와 시뮬레이션 포함 MIP로 평가한다. 발행사 검색에 노출된 초록은 심각한 충격 조건에서 주문 충족률 최대 60.28 percentage points 개선 및 이익 손실 최대 4.88 percentage points 감소를 보고한다. 본문 직접 접근은 403, 상세 실험 조건·단위·원자료 독립 검증은 not found; 데이터 제공은 요청 방식으로 표시된다. 이 결과는 부품 변경 전략을 포함한 계산 실험이며 MMOG 도입의 재고 또는 긴급 운임 감소율이 아니다.

[제안] 자동차 조립에서 승인 없는 대체 부품 사용으로 정지비를 줄이는 것은 허용할 수 없다. TAKT가 이미 가진 고정 BOM, 자재 총량 및 제품 변경 미검증 범위에서는 (i) 동일하게 승인된 대체 공급원/운송수단의 변경만 허용, (ii) 다른 부품번호·설계 변경은 별도 연구 범위, (iii) 변경 자격/검증 비용과 유효일이 모델에 추가되기 전에는 제품 변경 후보 금지. 이 제한의 MMOG 연결은 기존 보고서의 PPAP 및 제품 전환 기준 https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf 이다.

## 6. (c) 최근 수치와 전이 판정: 서로 다른 분모의 비교를 금지한다

| 출처·연도 | 보고 수치/범위 | 설계와 분모 | TAKT에 쓸 수 있는 것 | 쓰지 말아야 할 것 |
|---|---|---|---|---|
| Song 등, 2021/22 OR | M이 대부분 E보다 낮은 비용, 수치 범위 not found | 정상상태 모형 계산 | 단순 정책과 정보 ablation | 비용 감소 고정률 https://doi.org/10.1287/opre.2021.2124 |
| Evler 등, 2022 COR | 17개 항공기 회전 사례, 개선 범위 not found | 항공 일정 복구 사례 | 도크·다음 투어 결합 | 항공편 지연 비용을 자동차 비용으로 환산 https://doi.org/10.1016/j.cor.2021.105602 |
| Gijsbrechts 등, 2023 POM | 869 SKU; 본문 z-score가 새 정책보다 6.7% 고비용, days-of-sales >40% 고비용 | 과거 데이터 시간 분할 + 가정한 비용계수; 분모는 새 정책 비용 | 정규 여유를 이용한 선제 이동, 비용 대비 보유기간 | 6.7% PF 절감 또는 재고 수량 감소라는 해석 https://doi.org/10.1111/poms.14069 |
| Hamdouch 등, 2023 OR Spectrum | 51개 기업; 평균 리드타임 차 약 2주; 평균 구매비 차 약 8%; 교차점 평균 3.84기간 | 인터뷰와 수치 모형의 서로 다른 통계 | 비용·리드타임별 정책 전환 실험 | 3.84틱, 8% 긴급운송비 단가로 대입 https://doi.org/10.1007/s00291-023-00720-4 |
| Durach 등, 2024 JOM | 상류 완충 효과, 정확한 효과 크기 not found | 재해·기업 관측 매칭 | 1·2차 완충 위치와 접근성 실험 | 재고 일률 감축 근거 https://doi.org/10.1002/joom.1332 |
| Berthou 등, 2025 OECD | 큰 재해 직접피해국 수출 성장 약 6% 감소, 해외 재해로 OECD 제조산출 연평균 0.12% 감소 | 경제계량/거시 모형 | 공통원인 및 다각화 민감도 | 작지별 손실률이나 비용계수 https://doi.org/10.1787/b403cf47-en |
| Zhang·Doan, 2025/26 | 중간 투입재 재고 지속 증가, 정확한 증가율 not found | 일본 제조업 분기 자료, 재고/판매 | 재고 위치·변화의 방향 자체를 검증 | 재고 60% 감소의 일률 목표 https://doi.org/10.1080/1540496X.2025.2536689 |
| Yang 등, 2026 IJPR | 최대 +60.28pp 주문 충족, 최대 -4.88pp 이익 손실 | 제품 설계 변경 포함 시뮬레이션, 초록 | 상호 연결된 위험 시나리오 구조 | 무승인 BOM 변경 및 PF 60% 절감으로 해석 https://doi.org/10.1080/00207543.2026.2666351 |

위 표는 서로 다른 연구가 보고한 값의 모음이지 동일 지표의 메타분석 또는 효과 범위가 아니다. 숫자를 합산하거나 가중평균할 수 없다. 새로운 연구를 통해 밝혀진 것은 특정 조건에서 정상 비용·예비 용량·보유 비용·부족 비용의 균형점을 개선할 가능성이다. AIAG/Odette의 85%/60%를 뒷받침하는 동일 KPI 정의와 기업 단위 대조군 연구: not found. 따라서 실험은 표준 준수 도달률, 총비용 변화, 서비스 위험의 변화라는 별개의 결과를 공개해야 한다.

## 7. (d) 재현 가능한 공개 코드·데이터

| 리소스 | 공개 범위·접근 조건 | 가져올 부분 | 가져오지 않을 부분 |
|---|---|---|---|
| Alvo 등의 Neural_inventory_control | GitHub 공개, README에 MIT(저작권 및 라이선스 표시 조건). 코드 https://github.com/MatiasAlvo/Neural_inventory_control ; 논문 https://arxiv.org/abs/2306.11246 | 환경 설정·baseline, 학습/평가 데이터 분리, 소형 최적성 비교 | 포함된 제3자 데이터가 MIT로 전부 재배포 가능한지: not found. 데이터별 조건 재확인 |
| PRAS (Julia) | 공개 연구용 오픈소스, 문서 https://natlabrockies.github.io/PRAS/stable/ , 코드 https://github.com/NatLabRockies/PRAS . 조회한 문서에서 2025-10 v0.8.0 확인; 정확한 현재 배포 버전의 LICENSE 전문은 not found | SequentialMonteCarlo, 시드 고정, ShortfallSamples/SurplusSamples, 시각·지역별 위험 결과 계측 | 전력 조류/발전 제약 자체, 전력 신뢰도 기준값. 소프트웨어 재배포 전에 라이선스 확인 |
| R did | CRAN 2.5.1, 2026-07-08, GPL-3, R≥4.1.0; https://cran.r-project.org/web/packages/did/index.html ; https://bcallaway11.github.io/did/ | 공급사별 다기간 도입효과 추정, 그룹-시점 ATT, 집계 및 사전 추세 검정 | MMOG 데이터 자체를 포함한다는 근거 없음. GPL 조건을 검토하고 별도 분석 도구로 사용 |
| BTS Airline Service Quality Performance 234 | 미국 교통통계국, 공개 월별 파일 및 필드 선택 다운로드, 1987년 이후; https://www.bts.gov/browse-statistical-products-and-data/bts-publications/airline-service-quality-performance-234-time ; https://www.transtats.bts.gov/DL_SelectFields.aspx?QO_fu146_anzr=b0-gvzr&gnoyr_VQ=FGJ | 예정/실제 출도착과 지연 차이를 이용한 전파 및 holdout 분석 절차 | 항공 지연 분포를 트럭 지연 분포로 사용하지 않음. 세부 재배포 라이선스 명문은 not found |
| EC 중요 투입재 stress-test proof of concept | 공개 보고서 다운로드, https://single-market-economy.ec.europa.eu/publications/supply-chain-stress-tests-critical-inputs-proof-concept_en ; 사용 데이터 및 재배포 조건 세부 not found | 시나리오·보고서 구조 | OEM별 정확한 시설-부품 네트워크 |
| Hamdouch 등의 2계층 논문 | Springer open access https://link.springer.com/article/10.1007/s00291-023-00720-4 ; 기업 이름 비공개, 인터뷰 기업별 원자료 공개 여부 not found | 단일품목 정책의 재현, 교차점 민감도 | 실현된 현장 개선률로 해석 |
| Yang 등의 제품 변경 연구 | 발행사 페이지 data available on request, https://www.tandfonline.com/doi/full/10.1080/00207543.2026.2666351 | 변경 전파의 분류와 스트레스 설계 | 고정 BOM을 깨는 코드. 무조건 공개 다운로드 가능하다는 주장 불가 |

공개 코드는 별도 환경에 고정 SHA/버전으로 복제 후 최소 예제로 실행하고, 데이터 이용 조건·스키마·비용 정의를 기록한다. 본 조사에서는 코드와 공개 설명을 확인했지만 실제 설치/실행은 하지 않았다. 현재 자동차 판별 정규/긴급 운임 계약, 실제 OEM 예측 변경 테이프, 공유 도크 및 공급사별 재고·비상조치 원장, MMOG 등급과 월별 KPI가 결합된 공개 데이터: not found. 따라서 외부 자료는 독립 모델·검정 절차의 근거이며 현장 계수 보정에 대한 근거는 아니다.

## 8. (e) TAKT 실험: 기존 2×2 계획에 이웃 분야에서 가져온 강한 비교와 반증을 추가

### 8.1 실험 계약 및 기준팔

[제안] 기존 일반 조사의 A00/A10/A01/A11 용량·위기 2×2 구조는 존중한다. 그 위에 아래 비교를 추가하되 A00 현행 실행을 기준으로 고정하고 정규/긴급 운송수단과 초기 비용계약을 가능한 한 동일하게 제공한다. 새 기능이 필요한 경우 기능 도입 효과와 정책 효과를 따로 비교한다.

| 비교팔 | 레버 | 근거 및 목표 |
|---|---|---|
| B0 | 현행 투어 번들/보충 정책, 고정 비용 계약 | 실제 배포판 기준, 기준 원장 및 보정 원장 함께 계측 |
| B1 | TBS형 정규 기본량+관측 부족 대응 | https://doi.org/10.1007/s00291-023-00720-4 |
| B2 | DIP형 정규·신속 두 재고목표 | 같은 출처. B1보다 복잡한 정책이 실질 이점을 갖는지 검정 |
| B3 | B2에 정규 용량의 선제 피크 분산 후보 추가 | https://doi.org/10.1111/poms.14069 |
| B4 | B3에 도크·다음 투어·공급 노드의 통합 복구 추가 | https://doi.org/10.1016/j.cor.2021.105602 |
| B5 (후순위) | B4 후보 생성에 학습/그림자가격 또는 더 긴 예측창 사용 | https://arxiv.org/abs/2306.11246 ; https://www.amazon.science/publications/deep-inventory-management-with-supply-and-capacity-risk-awareness |

B1/B2는 각각 독립 대조이며 B3/B4는 순차 ablation이다. B3가 B2를 기본으로 한다는 것은 단지 사전 등록 설계 선택이다. B1이 더 낫다면 개발판에서 B1에 피크 분산을 적용한 다른 팔을 정의할 수 있지만 홀드아웃 평가 뒤에 선택을 바꾸지는 않는다. 각 팔의 예비차·긴급 계약이 같지 않으면 주 비교에서는 제외하고 별도 resource intervention 팔로 공개한다. 필수 hard constraints: 비음수 재고, 승인된 부품, 실제 가용 도크와 차량, 운전 법규, 의사결정 정보 경계.

### 8.2 스트레스 설계: 비용과 위험의 관계를 뒤집어 보는 시험

[제안] 아래 수치는 모두 합성 시험값이다. 실제 산업 분포라는 뜻이 아니다. 기존 연구의 Mikawa 완전 홀드아웃을 유지한다. 개발판은 EU-LEIPZIG, 추가 일반화 판은 Škoda/Asan/Spartanburg로 표시한다. 실제 판 ID는 레지스트리에서 확인해야 하며 Leipzig 외 정확한 코드 ID는 not found.

| 시나리오 | 실험 개입 | 중요한 반증 |
|---|---|---|
| P0 정상 안정 | 기존 수요/용량, 긴급 비용 없음 또는 계약 기본값 | 피크 분산의 불필요한 선행 보충이 보유비·다른 품목 정지를 늘림 |
| P1 예견된 피크 | 사전 통보한 수요를 특정 버킷에서 25% 증가; 직전 버킷 여유 유무를 분리 | B3가 실제 비상 호출을 줄이는가, 단순히 현재 재고를 쌓는가 |
| P2 불확실 피크 | P1과 같은 실제 수요이나 예측 공개 지연·오차를 추가 | 선제 이동이 오탐으로 변하고 비용 악화하는가 |
| P3 독립 단절 | 정상 간선/공급노드 2h 또는 8h 중단, 신속 대안은 가용하다고 설정 | B1/B2가 가격·도착시간 조건에 따라 적절한 전환을 하는가 |
| P4 공통원인 | 두 대안이 공유하는 도크 또는 간선 8h 중단 | 이중 공급을 독립으로 취급하여 도달 불가능한 물량을 가용으로 계산하는가 |
| P5 병목 이동 | 트럭 여유가 있어도 도크 처리시간을 2배로 함 | 국소 차량 개선이 공장 정지·도크 대기로 전가되는가 |
| P6 말기 사건 | T에 가까운 중단·늦은 작지 | 마감 직전 공급 포기 정책이 유리해지는가 |
| P7 홀드아웃 | Mikawa에서 P2/P4/P5의 사전 고정 조합 | 개발에서 보지 못한 복합 제약에도 개선이 유지되는가 |

2h=240틱, 8h=960틱은 사용자 제공 Δt 기준이다. 품목/자원 선택은 사전 정한 관측 부하 순위 또는 독립 외생 난수로 정하고 정책에 따라 바꾸지 않는다. P6의 구체적 발생창과 drain 기간은 시험 시작 전에 확정한다. 위험 확률은 not found이므로 결과를 시나리오별로 먼저 공개한다. 임의 균등 가중 평균을 현실 기대비용으로 표현하지 않는다.

### 8.3 소형 분석해와 고정 테스트: 알고리즘 오류를 먼저 잡는다

[제안] 2버킷 예제: 초기 재고 0, 수요 (4,8), 정규 가용량 (8,4), 즉시 도착, 단위 정규비 c=1, 단위 추가 프리미엄 c_p=3, 단위·버킷 보유비 h=1, 긴급 추가 가능량 최소 4개. 납기 미충족 금지, 기타 비용 0. 기준은 첫 버킷 4개 정규 공급, 두 번째 버킷 4개 정규+4개 긴급 공급. C_base=12+12=24. 선행 공급은 첫 버킷 8개 정규, 4개 재고로 보유 후 두 번째 버킷 4개 정규, C_peak=12+4=16. 양쪽 서비스는 100%이고 비용절감은 (24-16)/24=1/3. 두 번째 버킷 종료 후 재고 0. 제안 모델의 산술 단위시험이며 현실 33.3% 감소의 근거가 아니다.

경계 반전: h=4로 바꾸면 선행 보유비 16이 프리미엄 12보다 크므로 선행하는 후보는 비용 28, 기준 24에 비해 불리하다. 최적화가 선행을 강제하면 실패다. c_p=0인 경우 비용 절감만을 위해 불필요한 선행 공급을 할 이유가 없다(이 예제의 다른 비용 동일 조건에서). 2번째 시점의 수요가 예상보다 작아질 때 잉여 재고와 그 가치를 따로 기록한다. 이 검정은 피크 분산 논문의 경제적 구조에 기반한다: https://doi.org/10.1111/poms.14069 .

[제안] 추가 독립 테스트:

- 자원 적정성: 1개 공장이 동일 수요 상태에서 120틱 재료 부족이면 MLOH=1h; 다른 공장이 동시에 120틱 멈추면 합계 2 plant-hours, 네트워크 시계시간 1h. 전체 공장 동시 계측의 중복을 검사한다.
- 유한기간 말기: T=100, d=80, q=10, w=2. 정책 A는 90 완료: 지각비 200; B는 T 미완료: 기존 0, 경과 지각 보정 400. 이미 지난 비용만 계상하고 T 이후 실제 비용은 not found로 남긴다. 완료/미완료 간 비용 역전을 확인한다.
- 공통원인: 정규·긴급 경로가 동일한 중단 도크를 공유하면 양쪽의 도착 가능 수량은 해당 시간창에서 모두 0. 예약비를 냈다는 이유로 양수로 계산하면 실패.
- 초기 재고 이동: 같은 부품을 조립에서 상류로 옮긴 후 총 가치 재고는 동일하나 즉시 생산 가능량은 감소할 수 있다. 즉시 생산의 재료 제약과 이동 후 입고를 별도로 검사.
- 위험분포: 동일 가중 손실 표본 (0,0,0,100), α=.75이면 경험적 CVaR=100, 평균=25. 단순 평균으로 위험을 제거하면 안 된다(경험적 정의의 단위시험).

### 8.4 로그와 실행 절차

[제안] 기존 Q131의 사건·작지 로그를 보존하고 다음 항목을 추가한다.

| 추가 레코드 | 필수 필드 |
|---|---|
| plan_snapshot | board_id, seed, policy, t, observed_forecast_revision, horizon, capacity_bucket, regular_slack, reserve_status, info_hash |
| candidate_shift | item, origin_bucket, destination_bucket, shifted_qty, predicted_premium_avoided, holding_increment, opportunity_cost_proxy, feasible |
| emergency_option | contract_id, reservation_time, call_time, min_arrival, capacity_available, common_failure_group, extra_charge, activation_outcome |
| recovery_chain | event_id, affected_resource, planned_restore, observed_restore, delayed_successors, dock_start/end, next_departure, approval |
| risk_trace | plant, tick, material_starved, scheduled_batch_eligible, missing_items, unfulfilled_units, spare_resource |
| evaluation | run_hash, old_cost, corrected_cost, pf_gross, pf_increment, reserve_cost, OTIF, terminal_open_qty, inventory_by_tier, MLOH, computation_fallback_count, legality |

동일 시드의 외생 사건을 개별 stream/테이프로 고정하고 내생 혼잡은 각 팔에서 독립적으로 발생하도록 둔다. 동일한 seed 숫자만으로 난수의 외생 동기화가 보장된다고 가정하지 않는다. 실행 전 정책 코드 버전·파라미터·시나리오·계약·초기 상태 및 해시를 보존한다.

    for board, scenario, seed in locked_manifest:
        tape = make_frozen_exogenous_tape(board, scenario, seed)
        init = snapshot_initial_state(board, seed)
        for arm in fixed_arms:
            restore(init)
            for t in ticks:
                reveal_events_as_of(tape, t)
                obs = snapshot_observable_state(t)
                candidates = arm.generate(obs)
                feasible = filter_bom_dock_route_legal(candidates, obs)
                choice = arm.select(feasible, obs)
                execute_or_fallback(choice)
                record_shift_capacity_risk_and_ledger()
            export_terminal_adjusted_metrics()
        assert all_exogenous_tape_hashes_equal()

위 코드는 실제 저장소 API를 확인한 코드가 아닌 실행 계약 의사코드다. 정책 변경에 따라 작업 발생 자체가 달라지는 내생 사건은 공통 테이프에 넣지 않는다. 시간순 예측 공개와 실제 발생을 분리한다. 실행기 설치·코드 작성·시드 실행은 이 조사에서 수행하지 않았다.

### 8.5 평가식: 85%와 60%를 검정 대상 숫자로 강제하지 않는다

[제안] 지각비의 공정한 유한기간 평가:

$$
C_{late}^{accrued}(T)=
\sum_o q_o w_o[\min(C_o,T)-d_o]^+.
$$

완료하지 않은 작지는 C_o=+∞, 관측구간 이전에 이미 지각 중인 작지는 시작 시 누적분을 빼야 한다. 이 식은 틱당 지각 누적이며 기존 장부의 완료시에만 부과하는 부분을 대체하는 평가식이다. 완료시 비용과 동시에 더하지 않는다. 프로젝트 기존 정시율은 납기가 판 안인 작지가 분모, 그중 납기 내 완료가 분자. 분모가 정책에 의해 선택적으로 변하지 않도록 사전에 확정한 외생 작지 코호트로 비교하고 내생 작지는 별도 보고한다. 근거는 사용자 제공 원장 정의 및 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q131/webgpt.md .

경제적 절감은 시드별 차이와 동일한 분모로 계산한다.

$$
D_s=C_{B3,s}-C_{B2,s},\quad
\widehat{\Delta C}=\frac1n\sum_sD_s,\quad
CI=\bar D\pm t_{1-\alpha/2,n-1}\frac{s_D}{\sqrt n}.
$$

$$
R_{\mathrm{portfolio}}=
1-\frac{\sum_s C_{new,s}}{\sum_s C_{base,s}}.
$$

첫 식은 독립 시드쌍의 평균 차분 및 통상적인 t 구간(근사 가정), 두 번째는 기준 비용 총합 대비 감소율이다. 시드마다 상대차의 평균은 R_portfolio와 다를 수 있으므로 추정량을 사전 고정한다. PF 추가비 또는 재고 가치에 대해서도 같은 식을 쓰되 기준 총액이 0이면 비율은 정의 불가(not found/NA), 절대차만 보고한다. PF 실제 비용은 정규 운송비와 중복 차감하지 않는다. 새로운 비용함수로 기존 정책까지 다시 채점한다. 짝 비교의 세부 표본수/오차 규칙은 기존 보고서와 동일 원칙을 사용한다.

[제안] 통계 계획 예시: 기존 개발/검정/홀드아웃 시드를 분리하고 확인용 최소 30쌍 후보를 파일럿 분산으로 검토한다. 이 숫자는 보장된 검정력이 아니다. 소수 극단 시드가 위기효과를 좌우하면 시드쌍 단위 재표집으로 민감도 검정을 하고 개별 시드 결과도 공개한다. 최초 1차 가설은 B3 vs B2 (피크 분산 추가효과), B4 vs B3 (복구 통합의 추가효과)는 별도 등록한다. B0와 최종 정책 비교는 최종 배포 검정. 여러 비교를 성공한 것만 선택하지 않는다. 전체 비용과 서비스 마진은 기존 사용자 승인 판정 계약을 우선한다. 숫자 미제공 상태에서 새 절대 임계값을 승인값으로 정하지 않는다.

### 8.6 무엇이 이웃 분야의 적용을 무효화하는가

| 반증 조건 | 판정 |
|---|---|
| B1/B2가 비상 가용량이 있는 적합한 소형 모형에서도 수량 또는 비용 해를 재현하지 못함 | 정책 구현 실패; 전이 평가 중단 |
| P1의 충분한 정규 여유·정확한 예측·낮은 보유비에서 B3가 기준보다 높은 비용 | 선제 이동 후보 계산/연결의 실패, 원 정리 적용 조건을 먼저 확인 |
| P2에서 B3가 심각한 초과 재고·정지비 증가를 초래하고 합의된 서비스·비용 한계를 초과 | 불확실한 판에서의 전이 실패; 강건한 후보 필터 재설계 |
| P4/P5에서 B4가 공통원인·도크 병목을 누락하거나 불가능한 대응 선택 | 위기 제어 계약 실패 |
| 보정 장부에서 개선이 사라지거나, PF 감소가 미발송 증가로 설명됨 | 절감 주장 기각; 정책의 진짜 개선 여부 재검정 |
| 조립 재고 감소와 동시에 상류 총재고·정지 위험 증가 | 전체 네트워크 재고 절감 주장 기각 |
| 홀드아웃에서 신뢰구간이 경제적/서비스 허용범위를 명백히 위반하거나 위험 꼬리가 사전 계약을 넘음 | 해당 일반화 가설 기각 |
| 효과가 불확실하여 신뢰구간이 비용·서비스 경계와 교차 | 미확정/보류; 성공으로 처리 금지 |
| 학습의 개선이 작은 단순 기준팔을 이기지 못하거나 시간 예산 초과·합법성 실패 | ML 채택 보류; 모형 복잡도 자체에 보상하지 않음 |

공통 실패 사례에 대한 기록은 위기관리 사후 교훈 증적이 된다. 시뮬레이터 안에서 어떤 정책이 나은지를 보여줄 뿐 현실 기업이 MMOG로 얼마를 절감하는지를 입증하지 않는다.

## 9. 연구 범위의 최종 정리

확립된 규범은 용량 확인, 파트너 통보, 위기 계획/복구/교훈 검증이고, 확립된 방법은 조건부 정책 구조, 비용·위험 정의 및 인과식별 가정이다. 실제 수치의 근거는 다양하다: 869 SKU의 피크 분산은 실측 자료를 이용한 모형 비교이고, 51개 기업의 이중 공급 자료는 조사 및 계산 실험이며, 대지진 재고 연구와 일본 제조기업 재고 연구는 관측 기반 근거다. 장기 생태계 viability 논의는 개념 및 설계 근거이다. 2026년 제품 변경 연구의 성과는 승인된 대체 부품이라는 추가 행동집합을 수반한다. 이 구분 없이는 결과 크기를 혼용하게 된다.

이번 조사에서는 MMOG V6의 모든 조항을 재번역하거나 공식 점수 체계를 다시 서술하지 않았다. 원래 보고서를 전제로 하며 위 이웃 분야 자료는 거의 모두 신규 출처다. 직접 원문 접근 실패한 연구는 요약 수준으로만 사용하였다. 실제 MMOG 도입의 기업별 반사실 데이터, 현지 OEM별 PF 계약 단가, 실제 사건 확률, 긴급 운송 발생률의 보편적 수치, 실제 자동차 네트워크에서 최근 ML 방법의 독립 성과, 조사된 2026년 모델의 모든 원자료: not found. 구현 및 실험은 제안 단계이며 실행하지 않았다.

가장 먼저 할 일은 단순 참조 모형과 원장·예비용량을 계측하는 것이다. 그다음 TBS/DIP 및 선제 피크 분산을 비교하고, 도크·공급망 복구와 위험 지표를 추가한다. 학습 또는 제품 변경은 기존 기능을 대체하기 전에 독립 시험을 통과해야 한다. 85%·60%는 목표나 단가가 아닌 검증되지 않은 외부 성과 주장으로 기록한다.

## 10. 이 시각이 바꾸는 것 → 출처 (최종 대응표)

| TAKT 추천 | 지지하는 출처 URL |
|---|---|
| 정규 예약·실제 사용·비상 옵션 발동을 구분하고 비용을 명시 | https://doi.org/10.1111/poms.13715 |
| 미래 피크를 현재 정규 여유로 이동하되 보유비와 기회비용까지 검정 | https://doi.org/10.1111/poms.14069 |
| TBS형·DIP형을 복잡한 정책의 강한 기준팔로 고정 | https://doi.org/10.1007/s00291-023-00720-4 ; https://doi.org/10.1287/opre.2021.2124 |
| 도크·다음 투어·후속 생산까지 통합 복구, 첫 행동 실행 후 재계획 | https://doi.org/10.1016/j.cor.2021.105602 |
| 평균 비용 외 부족시간·미완료량·꼬리 위험·한계 용량가치 계측 | https://natlabrockies.github.io/PRAS/stable/resourceadequacy/ ; https://natlabrockies.github.io/PRAS/stable/PRAS/results/ ; https://doi.org/10.21314/jor.2000.038 |
| 상류 및 공급망 전체의 완충 위치와 공통원인 스트레스를 검정 | https://doi.org/10.1002/joom.1332 ; https://www.rieti.go.jp/en/publications/summary/23030012.html ; https://doi.org/10.1787/b403cf47-en ; https://doi.org/10.1007/s12063-021-00194-z |
| 실제 MMOG 도입률의 효과는 대조집단·도입시점·공통 KPI를 갖춘 인과추정 전에는 단정하지 않음 | https://doi.org/10.1016/j.jeconom.2020.12.001 ; https://cran.r-project.org/web/packages/did/index.html |
| ML은 구조화된 후보 생성 및 독립 벤치마크에 먼저 적용 | https://doi.org/10.1287/msom.2021.1064 ; https://arxiv.org/abs/2306.11246 ; https://github.com/MatiasAlvo/Neural_inventory_control |
| 제품 변경은 장기 위기 연구로 분리하고 승인되지 않은 BOM 대체 금지 | https://doi.org/10.1080/00207543.2026.2666351 ; https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf |
