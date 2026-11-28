---
id: Q110-webgpt-adjacent
question_id: Q110
domain: logistics
source: webgpt-adjacent
title: 트럭 시간 · 단계별 재고의 쌍대가격(유량 LP)으로 배차 점수 만들기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q110 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q110 이웃 분야 · 최근 동향 연구 보고서 — 재사용 용량, 시간 연결 가치, 상보 묶음 가격 및 의사결정 학습

- 조사일: 2026-11-29
- 범위: 2021–2026년의 운영과학, 온라인 자원 배분, 전력망/저장 제어, 경제학의 조합 경매, 통계적 시뮬레이션 최적화 및 기계학습. 필요한 비교 기준에 한하여 2020년 연구와 기초 이론 포함.
- 비교 대상: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q110/webgpt.md (읽은 내용의 blob SHA: a2b36b182676072a6fe273808282ab50f133132d).
- 기존 보고서: GitHub 플러그인으로 읽고 목차 및 인용 URL을 확인하였다. 시공간 차량 ADP, 고전적 수익관리 bid price, ATO, 자동차 인바운드 IRP, 통합 LP 작성법 및 일반 실험 설계는 이미 상세하다. 이 보고서는 그 모형을 다시 설계하지 않고, 그 모형이 **어떤 가격을 추가로 표현하고 언제 신뢰하지 말아야 하는지**에 집중한다. 아래의 외부 연구 출처는 기존 보고서의 URL 목록과 대조하여 새 출처를 우선 선택하였다.
- 증거 수준: [정리] 명시된 가정에서 성립하는 수학적 결과, [보고] 원저자의 실험/예제 결과, [방법] 연구에서 확인된 방법, [제안] TAKT에 전이하기 위한 가설 또는 직접 유도, [미확인] not found. 원저자 실험 수치와 본 프로젝트에 대한 예측치를 혼동하지 않는다.
- 검색 방법: 일반 웹 검색만 사용. 영문 검색어로 reusable resource online allocation, two-price policy, dynamic pricing nonstationary, temporal locational marginal pricing, water values rolling horizon, adaptive combinatorial auction pricing, deadline scheduling Lagrangian priority, decision-focused learning, Bayesian optimization common random numbers 등을 교차 검색하였다. 출판사 본문/초록, 저자 원고, 대학 연구 기록 및 도구 공식 문서를 열었다. 일부 DOI·PDF 페이지는 접근 제한 또는 캐시 오류가 있었다. 모든 논문의 전체 본문·실험 코드까지 검증한 것은 아니다. Balseiro–Ma–Zhang 저자 PDF는 텍스트를 읽었고 페이지 스크린샷도 시도했으나 캐시 오류로 실패했다. 따라서 해당 수치는 그래프 판독이 아니라 §7.2의 명시적 본문 수치만 채택한다. 체계적 전수 문헌고찰이나 실제 엔진 실행 보고서가 아니다.

## 0. 결론: 그림자가격을 '자원에 붙인 상수'에서 '상태·미래·묶음에 대한 의사결정 가격'으로 바꾼다

기존 Q110은 시간·위치별 LP 가격과 BOM 수지 및 묶음 do/hold 검증을 제안했다. 이웃 분야의 2021–2026년 연구는 다음과 같은 구체적 변경을 뒷받침한다. 직접적인 TAKT 적용 실증은 아직 없다.

| 이웃 분야 | 최근 발견/방법 | Q110에 추가하는 판단 | 전이 우선순위 |
|---|---|---|---|
| 클라우드·임대·온라인 배분 | 사용 후 반환되는 자원은 고정 가격보다 재고 상태별 두 가격으로도 성능 개선 가능 | 트럭 가용시간을 단순히 총량으로 소모시키지 말고, 향후 복귀 시간 및 희소 상태별 가격으로 표현 | 높음; Balseiro, Ma, Zhang, 2026년호, https://doi.org/10.1287/opre.2023.0475 |
| 전력망·저장장치 | 현재 에너지 단가와 시점 연결 제약의 가격을 구별 | 지금 운송으로 절약할 비용과 이후 차량 위치·가용 상태 변화의 비용을 분리 | 높음; Chen, Tong, Guo, 2021, https://arxiv.org/abs/2101.10151 |
| 수력·수소 저장 | 짧은 계획창의 밖에 남은 저장량의 가치를 장기 모형으로 계산 | 계획창 종료 재고뿐 아니라 운송 중 화물, 트럭 복귀, 보완 부품 가용성의 미래비용 추정 | 높음; https://docs.pypsa.org/latest/examples/water-value/ ; https://sddp.dev/latest/examples/Hydro_thermal/ |
| 경제학·조합 경매 | 개별 품목 선형 가격으로 표현 불가능한 묶음에 필요한 가격 항만 추가 | 공동 결핍 상호작용이 확인되면 선택적으로 묶음 가격을 증설 | 높음; Lahaie, Lubin, 2025, https://doi.org/10.1287/mnsc.2024.4993 |
| 전기차 충전·기한 스케줄링 | 시간별 처리량 제약과 기한의 관계를 라그랑지 우선순위로 표현 | 향후 도크·조립 능력을 고려한 긴급도 및 한계값, 단독 작지 우선순위의 한계 검증 | 중간; Hao, Xu, Tong, 2022, https://doi.org/10.1109/TAC.2021.3049340 |
| 온라인 광고·배분 | 재계획 이외에 dual mirror descent와 비정상성 검정 | 가격을 언제 다시 풀지, 언제 보정할지를 상태 변화와 연동 | 중간; https://doi.org/10.1287/opre.2021.2242 ; https://doi.org/10.1287/moor.2023.0250 |
| 머신러닝·시뮬레이션 통계 | 가격 자체의 예측 오차보다 실제 행동 regret, 공통 난수와 계산 예산 관리 | 학습/가격 근사는 최후 단계로, 반사실 비용과 held-out 전체 판 성능으로 채점 | 중간; https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1287/opre.2021.2208 |

**우선 실행할 추가 실험은 ① 복귀를 포함한 가격 대 전역 평균가격, ② 학습하지 않은 물리적 말단가치 대 0 말단가치, ③ 희소한 묶음 보정 대 독립 품목 가격, ④ 상태 변화 시 가격 갱신 대 매번 재계획이다.** 이 네 요소의 효과를 분리해야 한다. 외부 논문의 경쟁비율, 비용 감소율, 경매 효율을 TAKT의 OTIF 상승률로 변환할 근거는 not found.

## 1. (a) 이웃 분야를 연결하는 운영 정의와 정보 경계

### 1.1 무엇을 '가격'이라 부르는가

[과제 조건] 30초 단위 이산사건 엔진의 약 8.6일짜리 운행 판. 공급사–부품공장–조립공장에 걸친 배차, 재고, 생산. 정지 비용과 작지 종료 시 지각 비용, 트럭 직접비 및 보유비로 평가한다. 조립은 필요한 부품을 모두 갖추어야 시작할 수 있다. OTIF는 판 안에 납기가 있는 작지 중 제때 완결한 작지의 비율이다.

[제안] 의사결정 시각 t에서 상태 s, 예측 정보 F_t, 가능한 투어 집합 A(s), 미래비용 함수 V_t(s)를 둔다. 가격은 최적화기의 계측치이지 실제 지급비나 평가 장부의 새로운 비용 항목이 아니다. 동일한 LP에서 RHS b를 늘릴 수 있는 경우와 실제 정수 차량·부품을 추가할 수 있는 경우를 구별한다.

$$
p_j(s,t;\epsilon)=\frac{V_t(s)-V_t(s+\epsilon e_j)}{\epsilon}.
$$

e_j는 특정 상태 성분의 단위 방향, epsilon은 해당 물리량의 변화, V는 비용단위 CU의 예상 미래비용이다. p_j는 CU/부품, CU/차량, CU/차량시간 등 개입 정의에 따라 달라진다. LP 연속 국소가격, 모델 강제 재최적화 차분 및 실제 시뮬레이터의 짝 차분을 서로 다른 열로 저장한다. 이 정의는 수력 저장의 상태 가치 추출(https://sddp.dev/latest/examples/Hydro_thermal/) 및 재사용 자원 기회비용(https://doi.org/10.1287/opre.2021.0695)의 TAKT용 확장이다.

| 상태/정보 | 관측 및 단위 | 의사결정 시 필요한 이유 |
|---|---|---|
| free vehicles, 그룹 g·노드 i별 | 지금 가용 차량 대수 | 반환 전까지 다른 작업을 받지 못하는 reusable stock |
| busy vehicle return pipeline | 차별 목적지, ETA, 작업·휴식 잔여시간 및 종료 후 가용 상태 | 현재 트럭시간과 실제 향후 공급의 연결 |
| installed inventory 및 pipeline | 공장·SKU·도착 시각별 개수 | 저장의 물리적 상태, 구매가격과 한계가치 분리 |
| BOM 공동 가용량 | 제품 r에 대한 부품소요량 a_kr [개/배치], 지금 완성 가능한 배치수 | 부품 단독 부족과 공동 부족의 구별 |
| 도크 및 생산 제약 | 도크·설비 상태, 처리율·가용시간·배치 잔여시간 | 차량이 한 대 더 있어도 처리할 수 없는 경우의 분리 |
| 작지·예측 | 관측된 release/due/quantity/status, 발표 시각이 있는 예측 및 오차분포 | 납기 기반 미래 기회비용; 사후 정답 사용 금지 |
| 최적화 계측 | 창 시작/끝, 행별 dual, bound/잔차, solve time, 후보 실행 가능성 | 잘못된 가격과 근사 오차의 진단 |

위 정보 계약은 설계 제안이다. 실제 TAKT 스키마 존재 여부는 not found. 출처: 시간 연결 제약과 미래정보가 있는 전력 dispatch https://doi.org/10.1109/TPWRS.2021.3055730 ; 가용량과 확률적 사용기간을 구분한 온라인 모형 https://doi.org/10.1287/opre.2021.0695 ; 공동 가격의 표현력 https://doi.org/10.1287/mnsc.2024.4993.

### 1.2 비용 평가 장부와 가격 학습의 정보 분리

[제안/과제 식에서 직접 유도] 작지 o의 납기 d_o, 원수량 q_o, 지각 단가 r_o [CU/(개·틱)], 완료 시각 C_o(미완료면 무한대), 실제 판 종료 T에 대하여:

$$
L^{close}_o(T)=q_or_o(C_o-d_o)_+1\{C_o\le T\},
$$

(미완료인 경우는 곱으로 계산하지 않고 0으로 별도 정의한다.)

$$
L^{accr}_o(T)=q_or_o(\min(C_o,T)-d_o)_+.
$$

작지가 납기 전에 릴리스되고 전체 작지에 원수량 요금을 부과하는 현재 계약을 가정한 정의다. 완료 작지는 두 식이 일치하고, 미결 작지는 종료일까지 이미 발생한 지각을 두 번째 식에서 기록한다. 실제 단가 변경, 부분 완료 및 납기 뒤 릴리스의 공식 처리 규칙은 not found. 이 식을 적용할 경우 원 장부는 감사용으로 보존하고, 정책 간 비교에는 공통 누적 발생 지각을 별도 주지표로 두도록 제안한다. 평가창의 추가 발생 비용은 말단의 미결 작업을 삭제하는 인센티브를 없애기 위한 것이며, 짧은 LP 계획창의 terminal value와 서로 다르다. 두 비용을 중복 청구하지 않는다.

온라인 정책은 F_t만 사용한다. 사후 완전 예견 LP와 실제 난수 경로 replay는 분석 참조값일 뿐 온라인 배차에 들어가면 안 된다. 유사 비교 경계는 Vera, Banerjee, Gurvich (2021), https://doi.org/10.1287/opre.2020.2061 및 Pearce, Poloczek, Branke (2022), https://doi.org/10.1287/opre.2021.2208 에서 확인된다.

## 2. (b) 방법 I: 재사용 자원 가격 — 클라우드 컴퓨팅, 임대, 온라인 매칭

### 2.1 트럭은 소모성 항공권이 아니다

Goyal, Iyengar, Udwani (2025), *Asymptotically Optimal Competitive Ratio for Online Allocation of Reusable Resources*, Operations Research 73(4), 1897–1915. https://doi.org/10.1287/opre.2021.0695

[정리] 고객 요청은 순차적으로 알려지고 사용기간은 자원별 확률분포에서 독립적으로 추출된다. 높은 초기 용량 및 알려진 사용기간 분포 등 논문의 조건에서 온라인 알고리즘은 미래 요청열을 아는 비교 정책에 대해 점근적으로 1-1/e 경쟁비율을 달성한다. 이전 greedy 보장은 1/2였으며 논문은 이 설정의 점근적 최선 경쟁비율을 제시한다. 이는 기대 수익을 offline 수익으로 나눈 보장이지 비용 최소화의 절감률이 아니다. 유한한 소규모의 보완재 네트워크에 그대로 적용할 수 없다.

[제안] 차량 그룹 g의 구간 u별 점유수에 대해 시간창 LP에서:

$$
\sum_{a:\tau_a\le u} n_{ga}S_{ga}(u-\tau_a)\,x_a\le K_{gu}-B^{busy}_{gu}.
$$

- a: 후보 투어; tau_a: 출발 구간.
- n_ga: 후보 1회에 점유하는 해당 그룹 차량 대수 [대/투어].
- x_a: 완화된 투어 시행 횟수 [투어].
- S_ga(v)=Pr(D_ga>v|F_t): 투어의 가용불능 지속기간 D_ga [구간]의 생존확률, 무차원. 결정론적 ETA라면 0/1.
- K_gu: 구간의 차량 총가용 공급 [대], B_busy: 기존 확정/예상 점유 [대]. 동일 차량을 중복 차감하지 않도록 수지와 정의를 맞춘다.
- 이 상한의 양의 희소가격 lambda_gu [CU/대]는 그 구간에 차량 하나의 동시점유 허용량을 늘리는 가격이다. 차량시간 통합 제약의 CU/truck-hour와 동일하지 않다.

후보의 예상 동시점유 기회비용을

$$
O_a^{occ}=\sum_{g,u}\lambda_{gu}n_{ga}S_{ga}(u-\tau_a)
$$

로 계산한다. 단위 CU/투어. 별도의 시간 예산 상한을 실제로 사용한다면 그 독립 제약의 승수만 더한다. 시간구간당 동시점유 대수를 이미 값으로 환산했는데 구간길이를 다시 곱하거나, 같은 수지를 나타내는 시공간 차량 상태 가격까지 더하면 잘못된 가격이다.

이 식은 재사용 자원 모형에서 착안한 제안이지 Goyal 등의 알고리즘을 그대로 옮긴 것이 아니다. 생존확률 평균 제약은 분수 차량/확률 평균의 fluid 제약이므로, 개별 시나리오의 실제 차량 배정 가능성을 보장하지 않는다. 위치 변화가 있는 TAKT에서는 목적지별 차량 보존, 휴식 및 실물 가용성 검사를 반드시 유지한다. 동일 자원이 동일 장소로 되돌아오는 임대 모형만으로는 이 조건을 처리할 수 없다.

### 2.2 2026년호 연구: 두 개의 가격만으로 얼마나 달라지는가

Santiago R. Balseiro, Will Ma, Wenxin Zhang (온라인 2025-08-21, 2026년호), *Dynamic Pricing for Reusable Resources: The Power of Two Prices*, Operations Research 74(3), 1476–1495. https://doi.org/10.1287/opre.2023.0475 ; 저자 원고 https://www.columbia.edu/~wm2428/papers/dynamic_pricing_reusable.pdf ; 초록 https://arxiv.org/abs/2308.13822

[방법/정리] c개의 동일 재사용 자원, 고객 도착률과 자원의 평균 사용기간, 고객 지불의향(WTP)에 따른 보상함수 g를 가진 장기 정상상태의 loss system에서, 가용 재고가 낮으면 높은 가격, 여유가 많으면 낮은 가격을 제시한다. 논문은 재고와 도착률을 비례 확대할 때 고정 가격의 손실 O(sqrt(c))에 비해 조건부로 더 작은 차수의 손실을 분석한다. 특히 fluid 최적 승인확률 부근에서 보상이 충분히 평탄/선형인 경우의 특정 조건에서는 O((log c)^2) 상한을 보인다. 모든 WTP 형태에서 엄격한 차수 개선이 보장되는 것은 아니다(저자 원고 Table 1, §5).

[직접 확인한 보고 수치] 저자 원고 §7.2/Figure 7 설명문에서 작은 재고 20–100개, 최적 fluid 승인확률 x*=1/2, 비미분 가능 보상(α=1, 여섯 고객 유형, 무작위 WTP 1–10, 동등 도착률), 무작위로 생성한 100개 문제의 평균. 아래 분모는 fluid benchmark FLU의 보상, 분자는 해당 정책의 보상이다.

| c | Fluid policy | 최적 고정가격 | 최적 두 가격 | 최적 상태별 가격 |
|---:|---:|---:|---:|---:|
| 20 | 84.1% | 84.3% | 85.2% | 85.6% |
| 100 | 92.4% | 92.5% | 93.2% | 93.7% |

두 가격 대 고정가격의 차이는 이 두 지점에서 각각 0.9 pp 및 0.7 pp(표 수치의 직접 뺄셈)이다. 이 조건에서는 상태별 최적정책의 개선도 제한적이며, 작은 차량 대수라고 큰 개선을 보장하지 않는다. §7.2의 다른 보상형태 그래프에서 정확한 수치 전체를 추출하지 않았다: not found. 이미지 조회 오류로 그래프 수치 추정은 하지 않았다.

[제안] 실제 차량가격 정책을 단순화하는 대조팔:

$$
\widetilde p_g(s)=
\begin{cases}
p_g^{high},& f_g(s)\le q_g^*,\\
p_g^{low},& f_g(s)>q_g^*.
\end{cases}
$$

f_g(s)는 실제 가용 트럭 수 또는 별도로 정의한 향후 결정 시점의 가용예상 대수이며 단위 [대], q_g*는 문턱 [대], p는 CU/점유구간 또는 명시적으로 정의한 CU/truck-hour. 둘을 섞지 않는다. 높은/낮은 가격은 개발 데이터에서 동일 LP의 국소가격 또는 실제 짝개입 비용으로 추정한다. 문턱과 두 가격의 최적 실측값은 not found. 전역 차량시간 한 가격과 시간·위치별 LP 가격 사이의 간결한 절충을 테스트하는 것이지, 조립 상보성을 버리는 정책은 아니다. 위치별 표본이 부족하면 그룹을 사전에 병합하되 실제 반환 장소는 유지한다.

### 2.3 비정상 수요 및 급변: 가격 갱신의 조건

Xilin Zhang, Wang Chi Cheung (온라인 2025-06-27, Mathematics of Operations Research 51(3), 2026, 1853–1883), *Online Allocation of Reusable Resources in Nonstationary Environments*. https://doi.org/10.1287/moor.2023.0250 ; 최종 호수 확인 https://ideas.repec.org/a/inm/ormoor/v51y2026i3p1853-1883.html

[정리/방법] 유형별 고객분포가 시간에 따라 달라지고 자원이 일정 확률적 기간 후 반환되는 모델에서 dual learning과 비정상성 검정을 결합한다. 자원별 용량이 시간창 길이의 로그 규모 이상이라는 가정 등을 두고 용량·기간이 증가할 때 최적 보상에 접근하는 결과를 제시한다. 이 논문의 구체적 가격 범위, 드리프트 검정 문턱을 TAKT로 가져올 수 있는 실험적 근거는 not found.

[제안] 재계획 트리거를 관측된 도착 오차, 트럭 가용상태 변화, BOM 공동 결핍 또는 도크 상한 변동으로 설계한다. 가격 캐시 유효성을 창 시작 시각 및 상태 해시로 검사하며, 합법적 실행 가능성이 사라지면 트리거 대기 없이 다시 평가한다. 문턱 선정은 개발 판에 한정하고 holdout에서는 변경 금지. 시간 경과만으로 가격을 갱신하는 것과 상태 기반 갱신의 효과를 분리한다.

## 3. (b) 방법 II: 온라인 최적화·제어에서 재계획 빈도와 기한을 다루는 법

### 3.1 dual mirror descent: 매번 LP를 풀지 않는 값싼 제어기

Balseiro, Lu, Mirrokni (온라인 2022, 2023년호), *The Best of Many Worlds: Dual Mirror Descent for Online Allocation Problems*, Operations Research 71(1), 101–119. https://doi.org/10.1287/opre.2021.2242 ; 저자 원고 알고리즘 1 https://arxiv.org/abs/2011.10124

[방법] 기간 t에 요청의 보상 f_t(x), 자원 소비 벡터 b_t(x) 및 선택집합 X_t가 공개된다. 초기 소모성 자원 B, 기간 수 N, 기준 기간당 사용량 rho=B/N을 정의한다. 선택은:

$$
\widetilde x_t\in\arg\max_{x\in X_t}\{f_t(x)-\mu_t^\top b_t(x)\},
$$

잔여 B_t에서 실행 가능한 경우에만 채택하고 아니면 0을 선택한다. 이 논문의 dual update는 실행 채택 여부와 구별하여 후보의 b_t(tilde x_t)를 이용한다.

$$
g_t=\rho-b_t(\widetilde x_t),\qquad
\mu_{t+1}=\arg\min_{\mu\ge0}\{g_t^\top\mu+\eta^{-1}D_h(\mu,\mu_t)\},
$$

$$
D_h(u,v)=h(u)-h(v)-\nabla h(v)^\top(u-v).
$$

mu는 자원 단위당 보상 가격, eta는 단계 크기(가격 및 자원량 스케일에 맞춤), h는 강볼록 mirror 함수, D_h는 Bregman divergence. 유클리드 h=||mu||²/2일 때 갱신은 [mu_t+eta(b_t-rho)]_+로 정리된다.

[정리/한계] 입력이 IID 또는 논문에서 정의한 여러 비정상 확률 과정일 때 점근 성능을 분석하고 adversarial 입력에는 경쟁비율을 분석한다. 자원소비가 비음수이며 총량 예산을 소모한다는 모형과 TAKT의 반복 복귀 차량은 다르다. 따라서 전체 트럭 보유대수에 rho=B/N을 직접 적용하는 것은 잘못이다.

[제안] 독립 도크 시간 예산, 계약 외주시간 상한 등 실제 소모성 예산이나 계획창 내 구간별 사용 목표에 한해 저렴한 보정 계층으로 사용한다. 재사용 차량은 §2의 반환 수지로 관리하고 보정된 가격을 별도 기록한다. 정확한 LP dual과 온라인 추정 승수를 동일한 데이터 필드로 덮어쓰지 않는다. 가격을 보정한다고 실행 가능성이나 LP 최적성을 보장하지 않는다.

### 3.2 LP를 더 자주 푸는 것 자체가 보장은 아니다

Vera, Banerjee, Gurvich (2021), *Online Allocation and Pricing: Constant Regret via Bellman Inequalities*, Operations Research 69(3), 821–840. https://doi.org/10.1287/opre.2020.2061

[정리] 여러 온라인 packing/pricing 문제에 대해 정보가 더 많은 offline controller를 기준으로 regret을 분해하고, 해당 예제의 조건에서 LP 재풀이와 단순 행동 규칙으로 일정 regret을 달성한다. 오차를 계산 근사 오차와 확률 궤적 예측 오차로 구별하는 것이 핵심이다. 단순히 rolling LP가 언제나 일정 regret을 보장한다는 정리가 아니다.

비교 기준(2020년): Pornpawee Bumpensanti, He Wang, *A Re-Solving Heuristic with Uniformly Bounded Loss for Network Revenue Management*, Management Science 66(7), 2993–3009. https://doi.org/10.1287/mnsc.2019.3365. [정리] 그들이 다룬 수익관리의 DLP에서는 자주 재풀이하는 것만으로 sqrt(기간) 차수 손실이 사라지지 않는 경우가 있다. 선택된 시점과 승인확률 문턱을 이용한 알고리즘은 일정한 손실 상한을 얻는다. 소모성 자원/불가역 승인 환경이므로 TAKT의 운송을 같은 수학적 문제로 볼 수 없다.

[제안] 재계획 빈도 비교는 가격 추정 오차, 창 예측오차, 실행 가능한 후보 누락, wall time을 모두 분리한다. LP 갱신마다 첫 행동만 실행하고, 그 이전에 약속된 배차와 재고 예약은 취소 가능 여부를 엄격히 반영한다. 갱신 주기가 짧다고 향후 불확실성이 줄어드는 것은 아니다.

### 3.3 시간별 처리율과 납기: 전기차 충전의 우선순위

Liangliang Hao, Yunjian Xu, Lang Tong (2022), *Asymptotically Optimal Lagrangian Priority Policy for Deadline Scheduling with Processing Rate Limits*, IEEE Transactions on Automatic Control 67(1), 236–250. https://doi.org/10.1109/TAC.2021.3049340 ; 대학 연구 기록 https://research.cuhk.edu.hk/en/publications/asymptotically-optimal-lagrangian-priority-policy-for-deadline-sc-2/

[방법/정리] 도착한 작업들을 각자 납기까지 처리할 때 시간마다 다른 공용 처리율 제한을 완화하여 단일 작업의 독립 문제로 분해한다. 작업을 활성화하는 것이 최적인 최대 tax를 라그랑지 우선순위로 정의하고 이를 기반으로 스케줄링한다. 해당 확장 체제에서 점근 최적성을 제시한다. [보고] 고전적 Whittle index(해당 처리율 제한을 고려하지 않는 비교정책) 대비 평균 reward가 22–49% 높았다고 원저자 소속 대학의 초록에 명시되어 있다. 실험별 정확한 처리율 프로파일 및 표본 수: not found(여기서는 공개 초록으로 확인 가능한 범위만 인용).

[TAKT 전이식, 원 논문 수식의 단순화가 아닌 제안] 작지 또는 공급 묶음 j의 상태 s_j, 처리 여부 a∈{0,1}, 가격 tax θ [CU/활성화]가 포함된 한계 행동가치를 Q_j(s_j,a;θ) [CU]라 하면 비용 최소 관점의 비교 지표:

$$
W_j(s_j)=\sup\{\theta: Q_j(s_j,1;\theta)\le Q_j(s_j,0;\theta)\}.
$$

활성화 행동에 θ를 비용으로 넣은 단일 작업 문제의 임계 tax이다. 실제 공장 제어에서는 차량 운행과 도크 점유가 여러 기간에 걸치고, 작업 하나의 부품을 조달해도 다른 작업/조립의 가치가 바뀐다. 따라서 작업별 독립성·단조 임계값·indexability는 별도 확인이 필요하다. 활성화 우선순위는 기한이 가까운 작지 정렬과 달리 시간별 후속 처리 능력을 반영하지만 공동 결핍에는 그대로 쓰지 않는다. 복수 임계값이 관찰되면 단일 W_j의 의미가 약해진다.

## 4. (b) 방법 III: 전력시장의 시간 연결 가격과 저장의 water value

### 4.1 시간과 위치의 가격 외에 상태 제약의 가격을 분리

Ye Guo, Cong Chen, Lang Tong (2021), *Pricing Multi-Interval Dispatch Under Uncertainty Part I: Dispatch-Following Incentives*, IEEE Transactions on Power Systems 36(5), 3865–3877. https://doi.org/10.1109/TPWRS.2021.3055730 ; 저자 원고 https://arxiv.org/abs/1911.05784

Cong Chen, Lang Tong, Ye Guo (2021), *Pricing Energy Storage in Real-time Market*, IEEE PES General Meeting 2021, https://doi.org/10.1109/PESGM46819.2021.9638013 ; 공개 원고 §V https://arxiv.org/abs/2101.10151

Cong Chen, Lang Tong (2022), *Pricing real-time stochastic storage operations*, Electric Power Systems Research, 108606, https://doi.org/10.1016/j.epsr.2022.108606

[방법] 다음은 저장량의 물리수지 표현이다. 단위 구간의 충·방전 에너지 E^C, E^D [MWh], 효율 xi_C, xi_D [무차원]를 사용하면

$$
e_{t+1}=e_t+\xi_C E^C_t-E^D_t/\xi_D,\quad 0\le e_t\le \overline e.
$$

2021년 저장 연구 식(6)의 가격은 논문 부호 관례에 따라:

$$
\pi^{TLMP-D}_{it}=\lambda_t-\phi_{it}/\xi_D,\qquad
\pi^{TLMP-C}_{it}=\lambda_t-\xi_C\phi_{it}.
$$

lambda는 해당 구간 시스템 에너지 균형 가격, phi는 저장상태 연결 제약의 가격, xi는 해당 충·방전 효율. 시간 슬롯을 단위 에너지로 환산했을 때 가격 단위는 통화/MWh이며 MW 기반 입력이면 슬롯 길이 보정이 필요하다. 방전·충전의 비용/수익 방향과 Lagrangian 부호를 논문 관례에 맞추어 사용한다. [정리] 가정에 맞는 convex dispatch 및 가격수용적 참여자에서는 TLMP가 rolling window의 dispatch-following lost opportunity cost(LOC)를 제거함을 증명한다. [보고] 단일 bus의 발전기 3대와 저장자원 1개 사례에서 TLMP의 LOC는 0, LMP의 LOC는 양수였다(공개 원고 §VI). 2022년 논문은 시나리오 기반 stochastic dispatch로 이 논의를 확장한다.

[전이 제안] 차량이 운송을 수행하면 시작 위치에서 차량 서비스권이 감소하고 도착 위치의 미래 서비스권이 생긴다. 트럭 소유자의 수익이 아니라 시스템 비용을 최소화한다면, 시작상태와 종료상태의 미래가치 차이를 이용한다.

$$
O_a^{state}=\pi^V(i,t,h)-E[\pi^V(j,t+D_a,h')\mid F_t],
$$

$$
G_a^{I}=\sum_k q_{ka} (E[\pi^I(j,k,t+D_a)\mid F_t]-\pi^I(i,k,t)).
$$

h,h'는 운전자 잔여 운전·근무·휴식 등 가용상태, D_a는 주행·대기·작업을 포함한 투어시간 [틱], q_ka는 이동 수량 [개]. pi^V 단위 CU/대, pi^I 단위 CU/개. G는 재고 이동의 한계 이익, O는 차량 상태 이동의 기회비용. 계산하는 dual들이 같은 수지와 행을 나타내면 중복 합산 금지. 이미 LP reduced cost 또는 직접 do/hold 목적차에 반영한 미래가치를 다시 더하지 않는다.

[전이 금지] 전력 흐름의 Kirchhoff 제약, 에너지 단위, 발전사 입찰 정산 및 가격수용자 인센티브는 자동차의 중앙 배차에서 그 자체로 필요하지 않다. TLMP를 실제 운송 계약 요율로 간주할 근거는 not found. 여기서는 장래 연결 상태에 따른 **의사결정 기회비용**이라는 구조만 차용한다.

### 4.2 수력·수소: 창 밖의 재고가치를 명시

[방법] 저장 제어에서는 짧은 dispatch 창이 보지 못하는 미래 부족을 저장의 marginal storage value(MSV, water value)로 내부화한다. PyPSA 공식 예제는 연간 모형과 짧은 창, 짧은 창+장기 그림자가격을 직접 비교한다. https://docs.pypsa.org/latest/examples/water-value/ ; 저장 수지의 dual 문서 https://docs.pypsa.org/latest/user-guide/optimization/storage/

[제안] 계획창 H의 시작 시각 t, 실제 평가 종료 T에서 H≤T-t인 경우:

$$
\min_{x\in X(s_t)}\left[\sum_{u=t}^{t+H-1}\widehat c_u(x)+\widehat V_{t+H}(z)\right],
$$

z는 창 종료의 상태(공장별 재고, 확정 pipeline, 조립 backlog, 차량 위치·ETA·운전자상태)이다. 말단가치의 선형 근사:

$$
\widehat V_{t+H}(z)\approx V(z_0)+g^\top(z-z_0),\qquad p=-g,
$$

g는 해당 상태 단위당 미래비용 기울기, p는 그 상태의 양의 가치 관례. 실제 판 종료에 해당하면 평가 계약에 없는 미래 수요/재고가치를 추가하지 않는다. 당일까지 발생한 미결 지각은 §1.2와 같이 따로 센다. 창 끝 차량 복귀/화물 도착이 실제 판 안에 있다면 버리지 않는다.

[보고] PyPSA 공식 실행 예제(2026년 문서, 페이지 하단 날짜 2026-02-05/2026-08-05): 단일 전력 계통, 수소 저장 및 가스·풍력·태양광, 8760시간을 2920개 3시간 슬롯으로 표현, 15일/120슬롯 look-ahead, 설비용량 고정. 아래 수치는 공식 페이지 Summary의 발전기 운전비(예제에서 fuel costs), 단위 백만 EUR/년이다.

| 예제 정책 | 비용 M€/a |
|---|---:|
| 완전 예견 | 1160.081 |
| 15일 rolling horizon | 1337.419 |
| rolling horizon + 완전 예견에서 추출한 시점별 water value | 1160.081 |
| rolling horizon + 완전 예견 water value의 연평균 | 1179.384 |

분모가 rolling 비용이면 마지막 두 행의 비용 감소율은 각각 약 13.3%, 11.8% (표에서 계산한 비율). 숫자가 자동차의 기대 개선율이 아닌 이유: 에너지는 대체·연속 자원이고, 실험의 시간범위 및 물리·비용 제약이 다르며, 특히 시점별 값과 연평균 모두 전체 미래 정답을 이용한다. 연평균조차 해당 예제에서는 운영 시점에 알려졌다고 가정할 수 없다. 실제 TAKT에는 개발 시드의 장기 예측과 과거 경험에서만 말단가치를 추정하고 미사용 시드의 정답 가격은 oracle 진단으로만 쓴다.

출처는 재현용 소프트웨어 예제이지 제조 물류의 현장 실증 논문이 아니다. PyPSA 원 논문: Tom Brown, Jonas Hörsch, David Schlachtberger (2018), Journal of Open Research Software 6(1), 4, https://doi.org/10.5334/jors.188 . 도구의 최근 예제가 보여주는 구조적 가설을 전이한다.

### 4.3 다단계 불확실성: SDDP의 여러 개 가치 절단면

Oscar Dowson, Lea Kapelevich (온라인 2020, 2021년호), *SDDP.jl: A Julia Package for Stochastic Dual Dynamic Programming*, INFORMS Journal on Computing 33(1), 27–33. https://doi.org/10.1287/ijoc.2020.0987 ; https://sddp.dev/latest/tutorial/first_steps/ ; https://sddp.dev/latest/examples/Hydro_thermal/

[방법] 다단계 연속 convex 비용 모형에서 다음 상태 z에 대한 미래비용 함수의 하한 근사를 여러 Benders 절단면으로 저장하는 방식:

$$
\widehat V_u(z)=\max_{m\in\mathcal M_u}(\alpha_{um}+\beta_{um}^\top z),
$$

$$
\alpha_{um}=v_{um}-\beta_{um}^\top z_{um}.
$$

z_um은 절단면을 생성한 상태, v_um은 해당 연속 recourse 모형의 값 또는 유효 하한, beta_um은 그 하한 함수의 subgradient [CU/상태단위]. 유효한 convex recourse 하한에서 생성한 절단면일 때 위 하한 성질이 성립하며, 임의로 학습한 값에는 보장되지 않는다. LP에 변수 theta를 두고 theta ≥ alpha_um+beta_um^T z를 추가하면 목적함수에 미래비용 근사를 포함할 수 있다.

[보고] SDDP 공식 hydro-thermal 예제는 저수량 초기 10, 허용범위 5–15, 세 계절 단계, 할인계수 0.95, 등확률 3개 유입/수요 시나리오를 둔다. 100회 학습 iteration 후 상태 10에서 ValueFunction.evaluate의 비용 값 233.5519767, 기울기 -0.6602686 [예제 비용/예제 물 단위]가 출력된다. 이는 근사값이며 모형의 정확한 최적해 수치라고 주장하지 않는다. https://sddp.dev/latest/examples/Hydro_thermal/

[TAKT 전이] 1개의 고정 말단가격, 구간별/상태별 기울기, 소수의 다변량 convex 절단면을 순서대로 비교한다. 복귀하지 않은 차량과 상류 재고를 같은 z에 넣는 구조는 전이 가능하다. 반면 실제 정수 배치, 차량 휴식 스케줄, 상보 부품의 비볼록 비용함수에서는 표준 convex SDDP의 최적성/하한을 실물 비용에 보장하지 않는다. LP 완화 상태에 대한 하한으로만 해석하고 실제 DES를 별도로 검증한다. 원 엔진에서의 cut 개수, 시간, 훈련 표본 필요량: not found.

## 5. (b) 방법 IV: 경제학의 묶음 가격 — 상보 부품을 단독 한계가치로 버리지 않기

### 5.1 2025년 연구: 가격 표현력을 필요할 때만 확장

Sébastien Lahaie, Benjamin Lubin (2025), *Adaptive Pricing in Combinatorial Auctions*, Management Science 71(10), 8967–8993. https://doi.org/10.1287/mnsc.2024.4993 ; 출판사 공개 본문 §4–7 https://pubsonline.informs.org/doi/10.1287/mnsc.2024.4993

[방법] 품목 선형 가격으로 시작하되 시장 균형을 표현할 수 없다는 조건을 찾으면 필요한 polynomial monomial(품목 조합)을 추가한다. 완전한 모든 묶음 가격을 사전에 나열하는 계산비용을 피하는 것이 목적이다. 논문이 다룬 auction과 종료 조건에서 표현력을 확장하는 이론을 제시한다. 스펙트럼·광고·산업 조달이 동기인 연구이지 자동차 내부 배차 알고리즘은 아니다.

이 보고서의 이진 묶음 표기에서, S가 후보에 포함된 품목의 집합, z_k=1{k∈S}이고 M은 선택된 비어 있지 않은 품목조합 집합일 때:

$$
P(S)=\sum_{m\in\mathcal M}w_m\prod_{k\in m}z_k .
$$

w_m [CU/묶음]은 각 항의 가격, z_k는 무차원이다. 단품항만 있는 경우 선형 개별 가격, 두 품목 항은 pair synergy, 세 품목 항은 삼중 상호작용이다. 원문 Table 1의 예시는 세 품목 a,b,c에 대해 ab/ac/bc 각각의 가치가 3이고 abc의 가치가 4인 네 참가자 문제다. 단순 개별 가격으로 해결되지 않고 예시에서 5회 반복 뒤 abc 항을 추가하여 10회차에 균형에 이른다. 이는 설계 원리를 보여주는 합성 사례다.

[보고] 원문 Table 3, 30품목, epsilon=0.05 설정, 영역당 100회 실험. 효율의 분모는 최적 배분의 가치이다. 아래는 네 영역의 평균 효율 및 adaptive 정책의 영역별 범위로 원문에서 직접 확인한 수치다.

| 정책 | 네 영역 평균 효율 |
|---|---:|
| iBundle | 93.3% |
| Linear clock | 60.1% |
| Linear exact | 75.2% |
| Linear packing | 90.6% |
| Adaptive | 97.1% |

Adaptive의 영역별 값은 93.2–99.9%; 선형 exact는 quadratic 영역에서 96.7%로 adaptive의 93.2%를 앞섰다. 일부 선형/묶음 비교 방법은 종료 시점까지 절반의 문제도 시장청산을 못한 영역이 있으므로 이 표는 해당 계산 한도를 포함한 비교이다. Adaptive의 평균 청산률 98%, 네 영역 모두 최소 97%, 평균 123.3회 반복을 보고한다(§7.1–7.3). 효율 숫자를 실제 생산완료율 또는 트럭 절감량으로 바꿀 수 없다.

### 5.2 상보성의 진단: 단독 가격의 합과 실제 묶음 차이

[직접 유도/합성 예제] 1배치에 A,B 각각 1개가 필요하고, 당장 완성 가능 배치수 y=min(I_A,I_B,1), 실패 비용 K=100 CU, V(I)=100(1-y)라고 하자. 이동비는 일단 0으로 둔다.

| 개입 | 재고 상태 (A,B) | V [CU] | 기준 (0,0) 대비 이익 [CU] |
|---|---|---:|---:|
| 없음 | (0,0) | 100 | 0 |
| A 한 개 | (1,0) | 100 | 0 |
| B 한 개 | (0,1) | 100 | 0 |
| A와 B | (1,1) | 0 | 100 |

상호작용을

$$
\Gamma_{AB}(s)=G(A+B;s)-G(A;s)-G(B;s),\quad
G(d;s)=V(s)-V(s+d)
$$

로 정의하면 Gamma_AB=100 CU다. 이 값은 실측 산업 계수가 아니라 예시에서 수학적으로 정확히 계산한 값이다. LP의 joint direction에서도 같은 문제가 나타난다. 비용값 V=100-100min(I_A,I_B,1)은 convex piecewise linear이므로 (0,0)의 독립 증가 방향의 절감값은 각각 0이지만 동시 증가 방향의 절감값은 100이다. (0,0)에서 재고량을 RHS로 잡은 LP의 유효한 dual 기울기 한 가지를 독립 유한차분과 동일시하면 안 된다. 예를 들어 해당 선형화에서 A,B 제약 승수는 합이 100인 여러 조합이 가능하며, 한 조합은 A에 모든 가격을 부과한다. 이 승수의 합이 공동 개입을 올바르게 평가할 수 있어도 한 부품만 추가했을 때의 실제 이익을 올바르게 평가한다고 보장되지 않는다.

[제안] 실제로는 V를 현재 상태에서 강제 행동/hold 후 같은 후속 제어로 얻는 누적 비용으로 정의하고 A,B는 물리적으로 함께 가능한 배송/예약 계획이다. 각각과 동시 개입을 실행해 Gamma를 비교하며, 실제 단가·차량 점유·출발 재고 감소를 포함해 이익을 정의한다. 동일 차량을 두 곳에 배치해야 하는 불가능한 공동 행동은 측정하지 않는다.

정확한 Gamma를 매 후보 쌍마다 계산할 필요는 없다. 먼저 BOM 구조에서 공통 조립 배치, 공통 상류 부품, 도착 시간 일치가 의미 있는 조합만 구성한다. 그중 선형 가격과 실제 do/hold 값의 차이로 후보 탈락이 발생하는 조합에 한해 보정 항을 제안한다.

$$
\widehat G(a;s)=\sum_k p_k(s)\Delta I_k(a)
-O^{V}_a-c_a+\sum_{m\in\mathcal M_{active}}\gamma_m(s)\prod_{k\in m}z_k(a).
$$

여기서 p_k는 기준 부품당 가격, Delta I는 부품 이동/공급의 순 상태변화(실제 노드·도착 시각별 성분으로 확장), O^V는 선택한 차량 상태 또는 독립 용량 비용, c_a는 증가 직접비 [CU], gamma_m는 기초 선형 예측에서 설명하지 못한 묶음 차이 [CU/후보]이다. 다품목 보정에서 단순 배송 포함 여부가 아니라 기존 재고·BOM·동일 도착창 내 배치 충족 여부를 z의 조건으로 넣는 대안도 시험한다. 이미 LP의 공동 방향 재최적화가 그 이익을 포함하는 경우 보정 항을 더하면 이중계산이다. 그러므로 이 식은 **선형 가격 후보 선별의 보조 근사**에만 쓰고 최종 forced LP/do-hold 검증과 중복하지 않는다. gamma_m가 모든 상황에서 양수일 필요도 없다(같은 차량 점유 충돌과 용량 경쟁).

[한계] 경매 연구의 market clearing 또는 재원분배 공정성은 내부 중앙 제어의 필수 조건이 아니다. 전체 polynomial 가격을 학습할 필요는 없으며, 세 부품 이상이 필요한 경우 pairwise 항만으로도 충분하다고 가정하지 않는다. 위 논문의 적응적 표현력 확장 원리만 가져온다. 실제 공급망에서 비선형 묶음 dual 가격을 사용해 OTIF와 총비용을 개선한 2021–2026년 공개 비교시험: not found.

### 5.3 전력의 비볼록성 처리와 연결

Nicolas Stevens, Anthony Papavasiliou (2022), *Application of the Level Method for Computing Locational Convex Hull Prices*, IEEE Transactions on Power Systems 37(5), 3958–3968. https://doi.org/10.1109/TPWRS.2022.3142567 ; 대학 연구 기록 https://research.dial.uclouvain.be/entities/publication/1d821099-adac-4799-a213-9dc5d68af0f4

[방법] 비볼록 발전비용·제약에서 uniform clearing price가 존재하지 않을 때 convex hull pricing을 연구한다. 저자들은 level method라는 dual decomposition을 열 생성과 비교하고 PJM 및 중부 유럽 기반 테스트에서 계산 성능을 조사한다. 확인한 대학 초록 범위에서 정확한 실행시간 개선율: not found.

[직접 유도/TAKT용 진단] A(s)는 실제 정수 배차/작업 가능 행동 집합, J(a)는 총 비용, R(a)≤b는 공용 제약일 때 라그랑지 dual bound:

$$
D^*=\sup_{\lambda\ge0}\inf_{a\in A(s)}[J(a)+\lambda^\top(R(a)-b)].
$$

실제 최적 정수 비용 J*에 대해 D*≤J*. 격차 J*-D*≥0 [CU]는 이 분해에서 가격으로 표현한 하한과 실물 결정 사이의 차이다. 이것은 비볼록 가격만으로 정수 최적 행동을 복원하지 못할 수 있다는 점검법이다. 전력에서의 지급보상(uplift)을 TAKT 장부에 추가하는 대신 소형 완전탐색에서 최적 행동 regret 및 dual bound gap을 측정한다.

## 6. (b) 방법 V: 기계학습과 통계 — 가격의 예측 오차보다 결정의 품질

### 6.1 Decision-focused learning

Adam N. Elmachtoub, Paul Grigas (온라인 2021, 2022년호), *Smart “Predict, then Optimize”*, Management Science 68(1), 9–26. https://doi.org/10.1287/mnsc.2020.3922 ; 저자 초록 https://arxiv.org/abs/1710.08005

[방법] 고정 실행 가능 집합 X, 실제 선형 비용벡터 c, 특징 v로부터 예측한 비용 chat=f(v)일 때:

$$
w^*(c)\in\arg\min_{w\in X}c^\top w,
$$

$$
\ell_{SPO}(\widehat c,c)=c^\top w^*(\widehat c)-c^\top w^*(c)\ge0.
$$

비용단위 CU. c_j는 행동 변수 단위당 실제 비용, w_j는 그 수량. tie 처리 규칙은 고정한다. SPO+는 duality를 이용한 convex surrogate로 선형 목적의 혼합정수 문제에도 적용할 수 있으며 논문은 특정 조건의 통계적 일관성을 분석한다. 원 논문에서 shortest path와 portfolio에 대한 실험을 제시하지만 TAKT의 최적 개선율이나 정수 제약 변동 시 성능: not found.

[방법/보고] Jayanta Mandi, James Kotary, Senne Berden, Maxime Mulamba, Victor Bucarey, Tias Guns, Ferdinando Fioretto (2024), *Decision-Focused Learning: Foundations, State of the Art, Benchmark and Future Opportunities*, Journal of Artificial Intelligence Research, 1623–1701. https://doi.org/10.1613/jair.1.15320 ; 공개 원고 https://arxiv.org/html/2307.13565 ; 공개 재현 데이터 https://doi.org/10.48804/KT2P3Z. 저자들의 비교는 11개 방법과 7개 문제를 다룬다. §5.2.3에서 하나의 학습방법이 모든 실험에서 최고는 아니었다고 명시한다. LP 완화가 정수문제와 많이 다를 때 완화 기반 방법의 성능이 나빠질 수 있다는 설명을 제시한다. 저자들이 지적한 완화와 실제 일정계획의 차이는 조립 배치와 차량 정수성을 가진 본 문제에도 중요한 반증 가설이다.

Bo Tang, Elias B. Khalil (2024), *PyEPO: a PyTorch-based end-to-end predict-then-optimize library for linear and integer programming*, Mathematical Programming Computation 16(3), 297–335. https://doi.org/10.1007/s12532-024-00255-x ; 구현 https://github.com/khalil-research/PyEPO ; 문서 https://khalil-research.github.io/PyEPO/ .

[TAKT용 제안] 가격 학습의 입력은 과거 데이터로부터 추정한 F_t 상태이다. 실제 정답 레이블은 raw dual이 아니라 같은 스냅샷에서 실행 가능한 행동들의 짝개입 값으로 보완한다. 일정 후보 집합 A(s)에 대해 후속정책 pi와 공통 난수 경로 omega를 고정하고:

$$
\widehat a(s)=\arg\min_{a\in A(s)}\widehat Q(a,s),\qquad
\operatorname{Regret}(s)= E_\omega[Q(\widehat a(s),s,\omega)]-\min_{a\in A(s)}E_\omega[Q(a,s,\omega)].
$$

Q는 후보 행동 이후 동일 후속정책의 누적 비용, 단위 CU. hold 포함, 물리적으로 가능한 후보만 사용한다. 이 식은 같은 후보집합의 regret이지 전체 네트워크의 최적값과 비교한 regret이 아니다. 사후 실제 난수로 각각 최적 행동을 고르는 oracle은 E[min Q]이므로 위 min E[Q]와 구별한다. 실제 simulation Q가 비선형이거나 X(s)가 바뀌는 경우 원래 SPO+ 정리가 직접 적용되지 않는다. 후보 점수 순위학습이나 다른 surrogate를 사용해도 별도 경험적 검증이 필요하다.

권고 학습 비교: (L0) raw LP dual, (L1) 단순 회귀로 가격/말단 비용 예측(MSE), (L2) 후보 regret 또는 실제 비용 기반 학습. 동일 정보, 동일 후보, 동일 학습 표본과 계산 한도로 비교한다. 단위 오차가 작아도 병목 행동을 잘못 고르면 실패, 반대로 가격 오차가 커도 행동을 안정적으로 선택하면 가격 모형의 정책상 유용성은 남는다. LP 구조·비용 장부가 아직 잘못된 상태에서 ML로 보정하는 것은 금지한다.

### 6.2 통계: 시드와 계산 예산을 같이 선택하되 최종 평가는 분리

Michael A. L. Pearce, Matthias Poloczek, Juergen Branke (2022), *Bayesian Optimization Allowing for Common Random Numbers*, Operations Research 70(6), 3457–3472. https://doi.org/10.1287/opre.2021.2208 ; 저자 소속기관 공개 원고 기록 https://wrap.warwick.ac.uk/id/eprint/157808/

[방법] 시뮬레이션 결과를 x(설계 변수)뿐 아니라 random seed와 함께 GP로 모델링하고 기존 시드 재사용 및 새 시드 표본 추출 중 어떤 것이 학습에 유용할지 Knowledge Gradient로 결정한다. 원저자들은 비용이 큰 stochastic black-box optimization에서 개선을 보고한다. 공개 초록에서 본 문제에 대응하는 정확한 백분율 개선, 필요한 시드 수, 분기 실행시간의 최적 임계값: not found.

[제안] 예를 들어 가격 갱신 주기·문턱·말단 가격 보정 변수를 theta라고 하고 Y(theta,omega)=실제 누적 평가비용 [CU]라 하면 목표는 새 외생 시드에 대한

$$
m(\theta)=E_\omega[Y(\theta,\omega)]
$$

이다. 개발 단계에서만 시드 선택을 적응적으로 할 수 있다. 최종 팔 간 신뢰구간은 그런 적응적 시드 표본에서 바로 만들지 않고 미사용 고정 시드에서 짝으로 평가한다. 시드별 비용 편차가 공유되는 경우 동일 시드 비교가 유용하지만, 사건별 난수 소비 순서가 변하는 경우 시드가 같다는 것만으로 외생 이벤트 동일성이 보장되는 것은 아니다. 실제 외생 수요·고장·교통 시나리오를 공통 ID로 관리하고 분기별 동작 난수와 구별한다. 기존 보고서의 짝 검정 계약을 유지하면서 개발 연산량 배분만 새롭게 검토하는 것이다.

## 7. (c) 수치 범위 — 근거가 있는 값, 이전하면 안 되는 값

| 수치 | 분모·조건 | 원저자/원문 | TAKT에 사용 |
|---|---|---|---|
| 경쟁비율 1/2 → 점근적 1-1/e | 알려진 사용기간 분포, 큰 자원별 공급, offline 정보와 비교한 기대 수익의 하한 | Goyal et al. 2025, https://doi.org/10.1287/opre.2021.0695 | 정량 목표로 사용 금지 |
| 고정 84.3% vs 두 가격 85.2%; c=100에서는 92.5% vs 93.2% | c=20/100, α=1 합성 사례 100개, FLU 수익 대비 | Balseiro et al. 2026, §7.2 https://www.columbia.edu/~wm2428/papers/dynamic_pricing_reusable.pdf | 두 가격 ablation 근거만 |
| 22–49% 높은 평균 reward | 해당 deadline scheduling에서 처리율 제한 무시 Whittle index와 비교 | Hao et al. 2022, https://doi.org/10.1109/TAC.2021.3049340 | 기한과 처리율 동시 고려의 가설만 |
| LOC=0 vs 양수 | convex rolling power/storage dispatch의 논문 모형 및 단일 bus 사례 | Chen et al. 2021, https://arxiv.org/abs/2101.10151 | 상태연결 기회비용의 구조만 |
| 연간 1337.419 → 1179.384 M€/a | 15일 예측창, 연간 정답 기반 평균 MSV, 발전기 운전비 | PyPSA 공식 예제 https://docs.pypsa.org/latest/examples/water-value/ | 미래가치 유무 비교; 예측치로 사용 금지 |
| -0.6602686 예제 비용/물 단위 | 3단계 확률적 저수지, x=10, 100학습 iteration | SDDP 문서 https://sddp.dev/latest/examples/Hydro_thermal/ | 상태가격 추출 검증용 |
| 93.2–99.9% adaptive 영역별 효율; 평균 97.1% | 30품목/영역당 100회, 최적 조합 경매 배분가치 대비 | Lahaie & Lubin 2025, Table 3 https://doi.org/10.1287/mnsc.2024.4993 | 선택적 묶음 표현력만 |
| 11방법 × 7문제 | DFL 비교 설계 범위, 성능 숫자 아님 | Mandi et al. 2024 https://doi.org/10.1613/jair.1.15320 | 모델별 실제 decision loss 비교 |
| CU/truck-hour, CU/part, CU/dock-hour의 공개 실측 분포 | 다단계 자동차 BOM, 차량 반환, 실제 정지 및 지각 장부가 일치해야 함 | not found | 우리 엔진에서 독립 개입으로 산정 |
| 2026년 11월까지 공개된 동일 과제 end-to-end 결과 | 동일한 cost ledger·보드·시드 정책 비교 | not found | 근거 없는 기대 개선율 금지 |

이 수치의 전제는 서로 다르다. 특히 경쟁비율은 이론적 worst-case/점근 보장, 평균 reward는 특정 분포에서의 실험 결과, 효율은 경매 최적 배분과의 비율, water value 비용은 에너지 예제이다. 한 표에 둔 이유는 전이 조건을 비교하기 위해서이지 수치 평균을 만들기 위해서가 아니다. 연구에 필요한 실제 트럭 증차 및 부품 재고 가격을 이 값으로 설정하지 않는다.

## 8. (d) 공개 벤치마크·구현·이용 조건

기존 일반 보고서의 자동차 IRP, HiGHS, Stockpyl 목록을 반복하지 않는다. 새 자원은 아래와 같다. 접근 확인은 웹 공개 페이지 기준이며 다운로드 후 실제 실행은 하지 않았다.

| 자원 | 공개 범위 및 재현 항목 | 이용 조건/제약 | URL |
|---|---|---|---|
| PyPSA water value / rolling horizon | notebook 형태 예제: 말단가치 유무, 전체 예견 비교, dual 시계열 | 코드 MIT, 문서 CC BY 4.0; 예제가 선택한 solver의 별도 조건 확인. 최신 문서는 바뀌므로 버전/커밋 고정 | https://docs.pypsa.org/latest/examples/water-value/ ; https://docs.pypsa.org/latest/examples/rolling-horizon/ ; https://github.com/PyPSA/PyPSA ; https://docs.pypsa.org/stable/home/license/ |
| SDDP.jl hydro-thermal | Julia 예제 .jl/.ipynb, 수지·확률 시나리오·가치함수 평가 | 2020년 논문 복제 아카이브 MPL 2.0; 현재 패키지와 아카이브 구분, 수정 배포 전 LICENSE 확인 | https://sddp.dev/latest/examples/Hydro_thermal/ ; https://github.com/INFORMSJoC/2020.0987 ; https://doi.org/10.1287/ijoc.2020.0987.cd |
| Balseiro–Ma–Zhang 재사용 자원 | 저자 원고 및 출판사에서 code/data 보충자료 제공 명시, 20–100 재고 합성 비교 | 원고 무료 열람; 보충자료의 실제 코드 라이선스·개별 파일 접근 조건은 not found | https://www.columbia.edu/~wm2428/papers/dynamic_pricing_reusable.pdf ; https://doi.org/10.1287/opre.2023.0475 |
| Lahaie–Lubin 조합 가격 | 출판사 공개 본문 worked example 및 CATS/Quadratic 실험, data supplement | 논문 공개 열람; 데이터 파일 별도 재사용 라이선스는 not found. 3품목 worked example은 숫자를 바탕으로 독립 구현 가능 | https://pubsonline.informs.org/doi/10.1287/mnsc.2024.4993 |
| PyEPO | 선형/정수 목적 최적화 모형과 DFL 연결, 공식 구현 및 tutorial | MIT 코드; 사용 solver의 라이선스는 독립 | https://github.com/khalil-research/PyEPO ; https://khalil-research.github.io/PyEPO/ ; https://doi.org/10.1007/s12532-024-00255-x |
| PredOpt benchmark | 에너지, 매칭, 최단경로, 배낭 등 비교 코드 | MIT 코드, 의존성/solver 별도 조건 확인 | https://github.com/PredOpt/predopt-benchmarks ; https://github.com/PredOpt/predopt-benchmarks/blob/main/LICENSE |
| KU Leuven DFL replication | 2024년 공개 V1, 5개 파일, 페이지의 ZIP 표기 1.7GB | CC BY 4.0 데이터, 출처 표시 필요; 데이터 라이선스와 코드 라이선스 구별 | https://rdr.kuleuven.be/dataset.xhtml?persistentId=doi%3A10.48804%2FKT2P3Z ; https://doi.org/10.48804/KT2P3Z |
| Pearce et al. KG-CRN | 출판사 e-companion과 Warwick accepted manuscript 기록 | 논문 열람 가능 기록; 재사용 코드 라이선스 및 완성 구현은 not found | https://doi.org/10.1287/opre.2021.2208 ; https://wrap.warwick.ac.uk/id/eprint/157808/ |

외부 데이터로 바로 자동차 원가 계수를 만드는 것이 목적이 아니다. PyPSA는 시간창 경계의 가치 전달, SDDP는 상태별 미래비용 곡선, 조합 경매는 희소한 상보 가격 확장, DFL은 예측 정확도와 결정 정확도의 구분을 각각 검증하는 독립 소형 시험에 사용한다. 실제 제조 원가·차량 법규·공장별 BOM·배차 이벤트까지 공개하는 동등 벤치마크: not found.

## 9. (e) 재현 실험: 이웃 분야에서 새롭게 얻은 가설만 추가 검증

### 9.1 선행 보고서와 차이 및 비교팔

[제안] 먼저 기존 정책 B0(현재 스위치와 설정을 그대로 사용)와 기존 보고서가 제안한 위치/시점·BOM·forced do/hold를 포함한 기본 LP 정책 R을 구현할 수 있다고 가정한다. R 자체가 기존 정책보다 좋다는 증거는 not found이며, R이 통과하지 않으면 본 확장들을 바로 실물 운영에 적용하지 않는다. 본 보고서의 각 팔은 후보 생성기·물량 수지·비용 장부·법규 필터·컴퓨팅 예산을 공통으로 둔다. 상태 가격을 변경해도 같은 후보 검증 계약을 유지한다.

| 팔 | R 대비 단일 변화 | 이웃 분야의 근거 |
|---|---|---|
| B0 | 현재 동작 그대로 | 프로젝트 계약 |
| R | 기존 보고서 LP+공동 결핍 forced 평가; 0 말단가치 팔을 참조용으로 고정 | 기존 Q110 |
| O | 차량시간 전역 한 가격을 쓰는 비교군; 실제 차량 위치·법규 제약은 보존 | reusable capacity https://doi.org/10.1287/opre.2021.0695 |
| P | 위치/그룹별 두 가격 캐시, 가용상태 문턱만 추가; 실제 위치/복귀 수지 유지 | https://doi.org/10.1287/opre.2023.0475 |
| W1 | 개발 단계에서 고정한 하나의 선형 말단가격 추가 | https://docs.pypsa.org/latest/examples/water-value/ |
| W2 | 여러 상태별 유효 cut으로 LP의 미래비용 근사 | https://doi.org/10.1287/ijoc.2020.0987 |
| K | 후보 선별에 필요한 희소 BOM 묶음 항만 추가; 최종 forced LP와 중복 계산 금지 | https://doi.org/10.1287/mnsc.2024.4993 |
| U | 변경 상태 감지에 따른 갱신 및 필요시 독립 소모 예산의 mirror 보정 | https://doi.org/10.1287/moor.2023.0250 ; https://doi.org/10.1287/opre.2021.2242 |
| M | 나머지 구조를 잠근 뒤 의사결정 손실 기반 가격/말단 근사 | https://doi.org/10.1287/mnsc.2020.3922 |

팔 수를 무작정 늘려 같은 예산에서 한 팔의 표본을 줄이지 않는다. 먼저 소형 deterministic case에서 O/P, W1/W2, K, U를 독립 검증하고 R 대비 추가 이익이 있는 구성만 개발 단계의 결합 후보로 선정한다. 결합 정책도 잠그고 B0 및 R 각각에 대한 사전등록 비교를 수행한다. M은 저렴한 방법이 계산 또는 regret 계약을 충족하지 못할 때에만 진입한다.

### 9.2 합성 시험: 입력과 정답을 코드 독립적으로 제공

다음 값은 모두 문헌에서 보고된 운영수치가 아닌 **본 보고서가 정의한 인공 테스트**이다. CU는 임의 비용 단위이며 현재 게임의 실제 단가를 의미하지 않는다.

**T1. 반환 후 위치가 달라지는 트럭.** 1시간=120틱. 트럭 1대, 허브 H에서 출발 가능, 구간 0·1·2. 후보 A와 B의 직접 비용은 동일, 당장 절약하는 비용은 각 20 CU. A는 1시간 후 H에 복귀, B는 1시간 후 공장 J에 가용. 다음 시간 H에서만 수행 가능한 작업의 회피 가능 손실 100 CU, J→H의 반환은 그 작업에 늦음. hold는 0기회이익이지만 H에 차량이 남음. 다른 비용은 0. 정답: A를 택해 전체 120 CU의 회피 손실을 얻고 B의 전체 회피 손실은 20 CU. 당장 절약액과 점유시간만 비교하면 A/B는 tie. 차량상태 말단 가치가 없으면 실패. T1의 역조건으로 J에서만 다음 작업이 가능하도록 바꾸어 B가 우위가 되는지 검사한다.

**T2. 공동 결핍.** §5.2의 A/B 모두 0, 공동 배송시 100 CU, 단독 각각 0. 단독 가격 0을 이유로 공동 후보를 생성하지 않으면 실패. 제약을 추가해 B는 납기 전에 도착 불가능하게 만들면 공동 배송의 이익이 사라져야 한다. 공동 조달 직접비 101 CU라면 hold가 더 좋다. 실제 가격이 이를 지나치게 낙관적으로 계산하면 실패.

**T3. 말단가치.** 한 차량을 지금 1 CU 직접비로 부품을 운송하여 계획창 경계 직전에 놓을 수 있고 창 다음 한 구간에 해당 부품이 없으면 조립정지 10 CU 발생. 별도 도착은 없음. 현재 계획창만 평가하면 hold(0 CU), 실제 두 구간을 모두 평가하면 선조달(1 CU)이 최적이다. 말단 1개 재고의 추가가치 10 CU를 주어 선택이 바뀌는지 검사한다. 경계가 실제 평가 종료이고 그 뒤 수요가 없다면 동일 말단가치를 쓰지 말아야 한다.

**T4. 시간별 도크 병목.** 동일 납기, 동일 물량, 동일 차량 점유 시간인 두 작지. 하나는 도착 구간의 도크 가용량이 0이고 다음 가능한 하역이 납기 뒤이며, 다른 하나는 도크가 가용하고 납기 전 완결 가능. 도크 시간 제약을 추가한 가격 정책은 후자를 선택해야 한다(다른 비용/편익이 같다는 합성 조건). 도크가 0인데 추가 차량시간만 구매하면 처리량이 증가한다고 계산하는 구현은 무효.

**T5. 비정상성.** 기존 관측은 H행 요청만, 변경점 이후 J행 요청만 생기게 하되 미래 변경시점은 정책에 공개하지 않는다. 고정 가격, 주기적 갱신, 상태 변화 감지 갱신의 차이를 기록한다. 변경 감지율 자체보다 실제 이동/회피 비용과 false alarm으로 인한 연산 및 전환을 평가한다. 특정 문턱의 정답은 없으며, 미래 변경시점 사용은 정보누출로 즉시 실패.

T1–T5는 별도 synthetic harness에서 소형 정수 완전탐색으로 정답을 확인하고, 실제 이벤트 엔진에서는 동일 물리 조건과 비용 이벤트를 구성하여 회귀 테스트로 삼는다. 이웃 분야 출처: https://doi.org/10.1287/opre.2021.0695 ; https://doi.org/10.1287/mnsc.2024.4993 ; https://docs.pypsa.org/latest/examples/water-value/ ; https://doi.org/10.1109/TAC.2021.3049340 ; https://doi.org/10.1287/moor.2023.0250 .

### 9.3 실물 판 분할 및 사전등록

[제안] 기존 보고서의 split과 충돌하지 않게 별도의 미사용 시드를 아래처럼 제시한다. 숫자는 연구 계획 예시이며 기존 실험 seed와 겹치는지 확인한 뒤 실행 전에 봉인한다.

| 단계 | 판 | 예시 seed 및 조건 |
|---|---|---|
| 개발 | Leipzig/Regensburg | 110401–110420; 기준 R, 각 ablation, 시간 한도 및 문턱 선정 |
| 내부 확인 | 같은 판 | 110501–110530; 설정 동결 후 B0/R 및 선정한 결합 정책 |
| 지리 홀드아웃 | Mikawa 모사판 | 110601–110630; 가격 함수 구조·문턱·모델 고정, 공개 운영 상태 입력만 허용 |
| 스트레스 홀드아웃 | 미사용 Spartanburg 또는 Asan 모사판 중 한 판을 사전 선택 | 110701–110730; 공동 결핍, 상류 지연, 도크 포화, 차량 복귀 분포 변화의 별도 또는 교차 상태를 사전 명세 |

실험에 맞는 N의 실제 검정력은 not found. 개발 짝 차이 분산과 공식 비열등성/비용 마진에서 표본 수를 사전에 산출하고 상기 예시 수를 조정할 수 있다. 효과를 보고 홀드아웃 시드를 늘리거나 좋은 지도만 고르지 않는다.

공통 외생 시나리오, 첫 행동 강제, 이후 동일 정책 규칙, 동일 관찰창, 동일 장부 정의. 계산 비용은 모델 재풀이·후보 보정·엔진 실행 및 timeout까지 포함한다. 실제 비교 지표 및 seed 운용의 참고: https://doi.org/10.1287/opre.2020.2061 ; https://doi.org/10.1287/opre.2021.2208 .

### 9.4 가격 및 정책의 검증 계측

[제안] 가격별 계측 레코드 최소 필드: decision_id, state_hash, as_of_tick, LP_window_end, forecast_version, physical_unit, constraint_id, location, group, SKU, raw_dual, dual_status, finite_difference, model_objective, incumbent_action, candidate_action, estimated_gain, simulated_gain, bundle_interaction, terminal_value, price_age, price_source, fallback_reason, solve_wall_ms. 외부 코드는 실제 프로젝트 스키마에 대한 사실이 아니라 구현용 데이터 계약 제안이다.

**가격 성능:** 작은 RHS 변화의 일치 여부와 실물 행동의 손익 방향을 따로 측정한다. 무작위 LP 최적해 중 어느 dual을 택하는지에 따라 행동이 바뀌는지, 같은 관측 상태의 퇴화된 dual 범위를 테스트한다. 원 가격의 노이즈와 가격 노화 문제를 구별한다. 묶음 상호작용 오차는 다음처럼 정의한다:

$$
E_m=\widehat G(m)-G^{sim}(m),\quad
E_{\Gamma}=\widehat\Gamma_m-\Gamma^{sim}_m.
$$

각 CU 단위. 비용이 큰 묶음을 선별 단계에서 누락한 비율:

$$
FNR=\frac{\#\{m:G^{sim}(m)>0,\ m\notin A_{kept}\}}{\#\{m:G^{sim}(m)>0\}}.
$$

m은 사전에 생성한 실물 실행 가능 평가용 묶음. 분모 0이면 NA. 유한차분 자체와 실제 결정 regret은 동일한 지표가 아니다. 결정 regret은 §6.1로 채점한다.

**전체 판 성능:** seed s별 비용 C^R_s, C^X_s에서 D_s=C^X_s-C^R_s [CU], 상대비용 차이 d_s=100D_s/C^R_s [%] (분모 양수인 경우), OTIF 차이 Δ_s=100(OTIF^X_s-OTIF^R_s) [pp]. 공식 기준팔 B0에 대해서도 동일한 계산을 별도로 한다. OTIF는 고정된 due cohort O_T에서

$$
OTIF=\frac{\sum_{o\in O_T}1\{C_o\le d_o\}}{|O_T|},\quad O_T=\{o:d_o\in[0,T]\}.
$$

분모가 0이면 NA. 정지시간/미결작지 수량·누적지각·법규·불가능 배차·도크와 차량별 점유시간·fallback을 함께 기록한다. 트럭시간은 [틱]/120=[시간]이며 그림자가격과 실제 트럭 임금·유류비의 중복 합산 금지. paired 평균의 불확실성은 독립 seed pair 단위로 평가한다. 예시 t 구간은 D 평균 ± t_{n-1,0.975} s_D/sqrt(n); 비정규성/표본 특성에 따른 사전 지정 방법 사용. 제안의 근거는 decision loss와 독립 test https://doi.org/10.1287/mnsc.2020.3922 ; CRN 기반 simulation optimization https://doi.org/10.1287/opre.2021.2208 이다.

### 9.5 어떤 결과가 방법을 무효화하는가

| 가설 | 실패/기각 조건 |
|---|---|
| 재사용 자원 가격 | T1의 복귀 위치가 뒤바뀌어도 가격/행동이 안 바뀌거나, 실제 차량 부재 상태에 중복 배정. O/P가 R 대비 held-out regret을 개선하지 못하면 간결한 가격의 우월성 미입증 |
| 두 가격 | 동일 계산 예산에서 실제 비용 또는 서비스가 악화되고 가격 캐싱으로 얻은 속도 이익이 의미 있는 후보 손실을 상쇄하지 못함 |
| 미래가치 | T3에서 선조달 이익을 놓침, 실제 평가 종료 뒤 가상의 수요로 장부를 왜곡, 혹은 held-out W1/W2가 R 대비 비용 악화를 유발. 정답 기반 oracle에만 이득이 있다면 온라인 가치 추정 실패 |
| 묶음 가격 | T2에서 불가능한 묶음을 좋다고 평가하거나 실제 이익이 양수인 공동 후보를 누락. K가 forced 재최적화 대비 FNR/regret을 줄이지 못하거나 추가 연산으로 정책 비용이 악화 |
| 상태 기반 갱신 | 급변 상황의 가격 만료를 처리하지 못하거나 계산시간/fallback 증가로 경제성 악화. 미래 상태를 참조했으면 실험 무효 |
| ML | MSE 감소에도 동일 held-out 후보 집합의 실제 regret 증가 또는 전체 판 비용/서비스 개선 실패. 학습의 우월성 주장 기각 |
| 통계적 채택 | 사전등록한 비용 우월성 및 OTIF 비열등성 계약 미충족, 독립 시드에서 재현 안 됨, 새로운 법규 위반/차단작지 발생 |
| 장부 | 원 장부만 좋아지고 공통 누적 발생 지각을 포함하면 악화. 종료 미결을 활용한 최적화는 우월성으로 인정하지 않음 |
| 전이성 | 개발 지도에 맞추어 잠근 방법이 다른 지도/복귀·공동 결핍 스트레스에서 확실히 악화하면 범용 가격 주장 기각; 적용 가능 조건만 좁혀 기록 |

공식 TAKT 비용 허용 경계, OTIF pp 허용 경계 및 연산 시간 한도는 이 조사에서 not found. 임의 채택 문턱을 현재 계약인 것처럼 만들지 않는다. 계약 부재 시 보수적 연구 판정 예시: 사전 지정한 주비용 짝 CI 상한 <0, OTIF CI 하한 ≥0 pp, 신규 법규 위반 및 신규 불가능/차단 작지 0건. CI가 0을 포함하는 것은 우월성 미입증이며 반드시 열등하다는 뜻은 아니다. 다중 팔에서 사후 유리한 비교만 선택하지 않는다.

## 10. 증거 수준과 구현 순서

[확립] 해당 LP의 쌍대값은 그 LP의 제약에 대한 민감도이며, 사용기간과 반환을 고려한 online allocation, convex storage의 시간 연결 가격, 제한된 가격 표현력을 확장하는 조합 경매, 특정 문제에서의 DFL과 CRN 기반 통계적 최적화는 각각 논문에서 명시한 가정 아래 이론적·실험적 근거가 있다.

[조건부/논쟁적] 여러 연구가 적은 가격 매개변수나 근사 값만으로 개선이 가능함을 보여주지만, 개별 위치·시간·부품 가격으로 모든 정수 차량 배차 및 보완재 작지를 최적으로 고르는 것은 증명되지 않았다. 경매의 가격 표현력 확장, 재사용 자원의 두 가격, SDDP 절단면은 서로 다른 문제이고 동시에 사용하면 추가 계산 및 이중계산 위험이 있다. 데이터가 부족한 상태의 가격 학습, 최적 레벨의 보정, 수요 변화 검정 및 작은 차량군에 대한 점근 결과 전이는 특히 검증이 필요하다.

[제안] 기존 Q110의 R 구현이 준비되면 먼저 T1–T4의 단위검증 및 간결한 O/P ablation을 하고, W1 말단가치와 K의 희소 묶음 항을 독립 검증한다. W2와 U, M은 독립 효과가 있는 것으로 판정된 후에만 도입한다. 목표는 복잡한 가격체계를 전부 구축하는 것이 아니라, 같은 계산 예산에서 실제 누적 비용과 서비스가 개선되는 데 필요한 최소 가격 표현력을 찾는 것이다.

[미확인] 실제 차량시간 가격 범위, 재고별 가격 표준, 최근 완전한 자동차 인바운드 비교 데이터, 모델별 CPU 시간, 실제 시뮬레이터 실행결과, 승인된 정책판정 수치 및 실제 데이터 스키마는 not found. 출판사 접근 제한이 있는 연구는 공개 초록/저자 원고·대학 기록에서 확인 가능한 내용만 인용하였다. 특히 두 가격 논문의 PDF 페이지 이미지 조회에 실패하였고 수치는 본문 텍스트 기준이다. DFL, SDDP, PyPSA 등의 실행 결과는 문서나 연구에서 보고된 결과이지 이번에 재실행해 검증한 것이 아니다.

## 11. 최종 대응표 — 이웃 분야 시각으로 우리 사례에서 무엇을 바꾸나

| 우리 사례의 변경 권고 | 근거 원문 URL |
|---|---|
| 차량을 일회성 시간 쿠폰이 아니라 반환 위치·가용 시각을 가진 재사용 자원으로 평가; 두 가격을 저렴한 대조팔로 | https://doi.org/10.1287/opre.2021.0695 ; https://doi.org/10.1287/opre.2023.0475 |
| 차량 및 부품의 시점 연결 가격을 현재 직접비와 분리, 중복 청구 금지 | https://doi.org/10.1109/TPWRS.2021.3055730 ; https://arxiv.org/abs/2101.10151 |
| 계획창 밖 재고·차량·운송 중 상태의 미래가치 실험, oracle와 온라인 추정 분리 | https://docs.pypsa.org/latest/examples/water-value/ ; https://doi.org/10.1287/ijoc.2020.0987 |
| 독립 품목 가격이 공동 결핍 후보를 버릴 때 필요한 묶음 항만 추가하고 실제 행동으로 확인 | https://doi.org/10.1287/mnsc.2024.4993 ; https://doi.org/10.1109/TPWRS.2022.3142567 |
| 시간별 도크·조립 처리율과 납기를 함께 반영; 독립 작지 index는 상보성 조건에서 제한 | https://doi.org/10.1109/TAC.2021.3049340 |
| 모든 결정에 재풀이보다 상태 변화 기반 갱신 및 독립 소모성 예산의 온라인 dual 보정 비교 | https://doi.org/10.1287/opre.2021.2242 ; https://doi.org/10.1287/moor.2023.0250 ; https://doi.org/10.1287/mnsc.2019.3365 |
| 예측 MSE보다 같은 후보집합의 실제 regret 및 held-out 전체 판 비용·OTIF로 학습 채택 | https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1613/jair.1.15320 ; https://doi.org/10.1007/s12532-024-00255-x |
| 개발 중 공통 난수로 계산 예산 배분, 최종 판정은 별도 미사용 seed pairs로 봉인 | https://doi.org/10.1287/opre.2021.2208 ; https://doi.org/10.1287/opre.2020.2061 |
