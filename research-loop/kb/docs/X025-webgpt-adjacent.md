---
id: X025-webgpt-adjacent
question_id: X025
domain: logistics
source: webgpt-adjacent
title: 광역 운송시간의 상관과 꼬리 위험
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #1 — 같은 도로망을 쓰는 차량들이 동시에 늦어지는 위험을 과소평가하지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X025 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X025 보완 연구 — 밀크런의 공동 교통충격: 기상·전력·항공·확률 제어에서 배울 것

- 조사 기준일: 2026-11-28
- 대상: TAKT 자동차 부품 조달 물류 이산사건 시뮬레이터. Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg 판.
- 범위: 2021~2026년의 인접 분야 연구 및 운영 사례 중심. 필요한 정의와 비교 기준에 한해서 이전의 기초 문헌을 인용한다.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X025/webgpt.md (master, 읽기 확인한 blob 9ff0402ad684e90a000cf733a0174918b61e4a21). 이미 조사한 FHWA 정의, ATAP 퍼스 상관, 중국/미국 도로 속도, Gaussian/t-copula, AR 공통인자, NPMRDS/OSRM/Amazon, 일반 보류일 검증을 다시 길게 설명하지 않는다. 아래는 그 위에 추가할 대안·비교 기준이다.
- 근거 표시: [정의] 수학 또는 공식 측정 규약, [관측] 해당 표본에서 보고된 결과, [연구] 논문에서 비교한 방법 및 결과(실측 보편성 미확정), [운영] 기관이 실제 운영한다고 밝힌 내용, [제안] TAKT에 대한 설계 선택/수학적 유도, [한계] 적용하지 못하는 부분. not found는 이번 조사에서 확인할 수 없었다는 의미이며 존재하지 않는다는 뜻이 아니다.
- 방법: Deep Research 미사용. 일반 웹 검색, 논문 HTML 본문, 저자/기관 공개 사본 또는 공식 초록, 운영 문서, 데이터 스키마 확인. 현지 운행 데이터 다운로드·시뮬레이터 실행·모수 적합은 하지 않았다. 일부 출판사 원문 접근 제한은 마지막 한계 절에 명시한다.

## 0. 핵심 결론: 상관계수 추가에서 공동 시나리오의 품질 관리로

기존 보고서는 시간대 조건부 주변분포와 지속적인 지역/회랑 공통인자를 설계했다. 이번 시각에서 가장 중요한 추가는 **그 공통인자 모델을 유일한 정답으로 삼지 않고, 과거 동시 관측 순위를 결합한 저비용 비모수 비교군을 함께 시험하는 것**이다. 기상 예보의 ensemble copula coupling(ECC)/Schaake shuffle, 전력망의 발전량 공동 시나리오, 항공의 연쇄 지연 기록과 제어의 조건부 시나리오가 이 설계를 지지한다. 문헌은 각각 자기 산업의 결과이고 TAKT 실증 결과는 아니다.

| 인접 분야 | 2021~2026년에 확인한 변화 | TAKT에서 바뀌는 것 | 원문 |
|---|---|---|---|
| 운영연구/항만 운송 | 시간대 및 상관을 고려한 확률적 경로 가능성 판정 | 평균 ETA가 아니라 납품 묶음의 확률적 가능성 검증 | https://doi.org/10.1007/s10288-021-00476-z |
| 기상 통계 | 주변분포 보정 후 순위 재결합의 단순 기준선도 경쟁력 | 공통인자와 동일 Q를 쓰는 경험 copula 팔 추가 | https://doi.org/10.1002/qj.4436 |
| 전력망 | 풍력 발전 변동 상태별 비분리형 시공간 공분산 | 거리뿐 아니라 지연 전파 시차·혼잡 상태에 따라 회랑 관계 변화 | https://doi.org/10.1016/j.ijepes.2021.106955 |
| 항공 | 선행 운항 지연과 당일 외부 사건을 나누고 계획/실현시각 계측 | 도로 공동충격과 차량·도크·재고 전파를 중복 계상하지 않음 | https://www.eurocontrol.int/publication/eurocontrol-data-snapshot-44-causes-flight-delays ; https://www.bts.gov/explore-topics-and-geography/modes/aviation/number-40-technical-directive-reporting-time |
| 통계/금융 | 시간 변화에 적응하는 conformal 구간 보정 | 납품 ETA 구간의 보정 감시; 공동 지연에 대한 별도 검증 유지 | https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://www.jmlr.org/papers/v25/22-1218.html |
| 기상 AI/교통 ML | 공동 궤적 생성형 예측이 연구 및 운영으로 확대 | 데이터가 쌓이면 그래프 확산모델 비교; 지금 바로 전환하지 않음 | https://doi.org/10.1038/s41586-024-08252-9 ; https://doi.org/10.1007/s40747-025-01949-y ; https://www.ecmwf.int/en/forecasts/datasets/aifs-machine-learning-data |
| 경제학/생산망 | 국소 교란의 직접·간접 생산 연결을 통한 전달 실증 | 교통 공통원인과 BOM/재고 전파를 분리한 장부 평가 | https://doi.org/10.1093/qje/qjaa044 |

**권고 순서:** 고정된 현지 동시 관측 재생 R → 독립 I(대조군) → 기존 보고서의 요인 F → 경험 순위 결합 E(신규 저비용 후보) → 혼잡상태 조건부 요인 F+ → 데이터가 충분할 경우 생성모델 G. 보류 혼잡일의 공동 지각 오차가 허용범위를 벗어나는 I를 폐기하되, 통계적 증거가 부족하면 미판정으로 두고 추가 데이터 확보를 요청한다. 복잡도보다 보류 성능, 재현성, 실제 의사결정 비용을 기준으로 택한다. 이 순서는 위 문헌들에 근거한 본 보고서 제안이다.

## 1. 운영연구: 시간창, 출발 당시의 정보와 여러 납품의 결합 위험

### 1.1 독일 뒤스부르크 사례 — 새로운 근접 산업 자료

Federica Bomboi, Christoph Buchheim, Jonas Pruente, “On the stochastic vehicle routing problem with time windows, correlated travel times, and time dependency,” 4OR 20(2), 217–239 (2022; 2021-03-12 온라인 출판). 공개 본문 https://link.springer.com/article/10.1007/s10288-021-00476-z ; DOI https://doi.org/10.1007/s10288-021-00476-z .

[연구/관측] §4.1.2에서 뒤스부르크 항만을 출발점으로 주변 고객 위치 19개를 선정, 연속 25일 오후 3시 Google Maps 통행시간 표본을 사용했다. 이들은 시각별 최단 경로를 나타내는 방향 OD 간선이며 고정된 물리 도로 링크가 아니다. 관측 기반 경로 추정값이며 트럭의 GPS 실현시간은 아니다. 실험의 시간창은 무작위로 구성하였다.

| 표본 통계 | 논문 값 |
|---|---:|
| OD 간선 통행시간 범위 | 5–167분 |
| 평균 OD 간선 통행시간 | 60분 |
| 인접 OD 간선 상관 평균 / 최소 / 최대 | 0.64 / -0.79 / 1.00 |
| 비인접 OD 간선 상관 평균 / 최소 / 최대 | 0.60 / -0.81 / 1.00 |

출처: 위 논문 §4.1.2. 논문의 인접 OD 정의 및 경로 변화가 반영된 결과로, Leipzig의 도로 링크 적재량이나 오전 고속도로 트럭 계수로 복사할 수 없다. 특히 25일 표본에서 긴 꼬리나 99분위 신뢰도를 정밀하게 식별했다고 볼 수 없다.

[연구] 단일 확률 제약 실험 30개 설정에서 공분산 포함 방법은 무공분산 방법보다 4개 설정에서 가능성 판정 결과가 나았고, 논문이 비교한 적응형 샘플링은 일반 샘플링 대비 평균 약 90%의 실행시간을 절약했다고 보고한다. 평가용 100,000회 표본은 추정된 공분산 모형에서 생성한 것이지 100,000회 실제 운행이 아니다. https://link.springer.com/article/10.1007/s10288-021-00476-z .

[이전할 점] 단일 납품의 시간창 위반을 허용하더라도 이후 고객의 납품이 가능한 경우와, 선행 픽업 누락으로 이후 납품 자체가 불가능해지는 경우를 구분한다. 후자는 부품 조달/생산의 선행 관계와 특히 관련 있다. 공동 정규 통행시간 및 항만의 시간창을 TAKT의 실제 자료로 가정하거나 논문의 속도 개선을 프로젝트 성능 목표로 이식하지 않는다.

### 1.2 세 가지 확률 사건은 서로 다른 목적이다

[정의/제안] 경로의 실제 출발시각을 t, 그때 알려진 자료를 I_t, i번째 납품의 수령완료시각을 A_i, 약속시각을 d_i(둘 다 초 또는 틱)라고 하자. 납품이 게이트 도착 기준일 경우 A_i 정의를 게이트 도착으로 고정한다.

$$
L_i = \mathbf{1}\{A_i>d_i\},\qquad
K_g=\sum_{i\in g} L_i.
$$

g는 동일 조립공장·생산 요구시간창·필수부품 묶음 등 사전에 지정한 위험 그룹이다. K_g는 지각 납품 수이며 단위는 건.

$$
\begin{aligned}
&\text{개별:}\quad P(L_i=1\mid I_t)\le\epsilon_i,\\
&\text{어느 하나라도 지각:}\quad P(K_g\ge 1\mid I_t)\le\epsilon_g,\\
&\text{동시 다발:}\quad P(K_g\ge m_g\mid I_t)\le\epsilon^{(m)}_g .
\end{aligned}
$$

epsilon들은 무차원 허용 확률, m_g는 사전등록한 정수 임계치다. 첫 두 종류의 운영연구 배경은 Bomboi 등(2022) https://doi.org/10.1007/s10288-021-00476-z ; 세 번째는 TAKT 확장 제안이다. 한 부품이 부족하면 배치를 시작할 수 없는 구조에서는 K≥1도 중요하며, 여러 부품을 동시에 잃는 사건과 별도로 측정한다. 공동충격이 모든 사건의 확률을 동일 방향으로 바꾸지는 않는다.

[수학적 예시, 실측 아님] 10개 납품 각각의 지각 확률이 0.1이라면 완전 독립에서 모두 정시일 확률은 0.9^10 ≈ 0.349, 완전 공유에서 0.9이다. 반면 모두 지각할 확률은 각각 0.1^10 및 0.1이다. 개별 확률이 같아도 그룹의 꼬리가 달라진다는 예다. 확률 제약을 채택할 때 어떤 사건을 줄이는지 명시해야 한다.

어떤 결합에서도 합집합 상계는 다음을 만족한다.

$$
P(K_g\ge 1\mid I_t)\le\min\left(1,\sum_{i\in g}P(L_i=1\mid I_t)\right).
$$

[제안] 이 union bound는 상관을 몰라도 사용할 수 있는 보수적 후보 탈락/안전 스크리닝 규칙이다. 정확한 확률이나 다발 지각 모델이 아니다. 배차 후보가 너무 많을 때 위 상계와 소수의 공통 시나리오로 후보를 정리하고 임계 근처는 더 많은 시나리오로 평가한다. 근거는 확률의 합집합 부등식 및 위 운영연구의 순차 평가 방식이며 TAKT 실측 최적 허용 확률은 not found.

### 1.3 상태와 도로 링크를 구별한다

[제안] 세 종류의 시간이 따로 기록되어야 한다.

| 시간/정보 | 정의 |
|---|---|
| 계획 시간 M_ij(t_asof, t_dep) | 조회 시각 t_asof에 알 수 있었던 출발 예정시각 t_dep의 OD 예측; 단위 초 |
| 도로 링크 시간 T_e^s(t) | 시나리오 s에서 실제 진입시각 t에 방향 링크 e를 통과하는 데 걸린 초 |
| 회랑 지연 D_c^s(t) | 동일 회랑을 통과하는 여러 운행에 영향을 주는 교통장; 관측량은 초/km 등으로 정의, 잠재 인자는 별도 무차원 변수 |
| 공장 내부 시간 | 게이트 도착, 도크 시작, 하역완료, 재고 가용시각; 대기 및 휴식은 엔진이 계산 |
| 정보집합 I_t | 발행/수신/관측시각이 t 이전인 자료 및 차량·공장 현재 상태 |

경로 P=(e_1,...,e_k)의 시간 재귀는 t_j=t_(j-1)+T_ej^s(t_(j-1))이다. 뒤 링크의 진입시간은 앞 링크 지연의 결과다. 같은 시나리오에서 두 차량의 현재 물리시각에 해당하는 도로 상태를 조회한다. 도로 지연이 난수 호출 순서나 정책이 방문한 순서에 따라 새로 생겨서는 안 된다. 제안의 배경: Bomboi 등의 시간 의존 경로 모형 https://doi.org/10.1007/s10288-021-00476-z 및 후술하는 ECMWF의 궤적 앙상블.

## 2. 기상 통계: 주변분포가 같고 공동 궤적만 다른 경험 copula

Mária Lakatos, Sebastian Lerch, Stephan Hemri, Sándor Baran (2023), “Comparison of multivariate post-processing methods using global ECMWF ensemble forecasts,” Quarterly Journal of the Royal Meteorological Society 149(752), 856–877. https://doi.org/10.1002/qj.4436 ; 저자 공개 본문 https://arxiv.org/abs/2206.10237 .

[연구] 2002~2014년 ECMWF의 온도·풍속·강수 자료를 대상으로 단변량 보정 후 경험 copula로 시간 의존을 재구성하는 ECC와 Schaake shuffle의 여러 형태를 비교했다. 해당 표본에서 다변량 보정은 독립 보정보다 유리했고, 단순 ECC/Schaake 기준선의 고급 변형이 항상 유의하게 낫지는 않았다. 이 비교는 주로 시간 의존에 초점이 있으므로 전 세계 도로망의 공간 의존에 대한 실증으로 읽으면 안 된다. https://arxiv.org/abs/2206.10237 .

### 2.1 E 팔: 조건부 분위수 격자 + 과거 동시 순위

[제안] 기존 F 팔을 대체하지 않고 E 팔을 추가한다. 학습 자료에서 날짜/시간에 따라 방향 링크의 통행시간을 조건화하고, 공통 날짜 블록의 순위 템플릿을 뽑는다. p 분위수 값은 기존 I/F 팔과 같은 Q를 사용한다.

a=(e,b)는 링크 e와 미래 시간 슬롯 b를 결합한 차원. M은 시나리오 수, X_a는 출발/관측 당시 정보, Q_a(p|X_a)는 조건부 통행시간 분위수[초], z_ma는 m번째 학습 템플릿에서 관측한 조건부 잔차 순위의 기초값(무차원)이다. 템플릿의 날짜 선택은 학습/검증 범위에서만 한다.

$$
u_{j}=\frac{j-0.5}{M},\quad
q_{j,a}=Q_a(u_j\mid X_a),\quad j=1,\ldots,M.
$$

$$
r_{m,a}=\operatorname{rank}_{m=1:M}(z_{m,a}),\quad
T^{(m)}_a=q_{r_{m,a},a}.
$$

동률은 사전등록된 안정적 난수 또는 순위 규약으로 해결한다. q_{j,a}의 순서는 차원마다 같지만, 어떤 시나리오에 어느 분위수를 배정할지는 과거 동시 관측의 순위가 결정한다. 각 열의 M개 값은 단순 순열이므로 같은 주변 분위수 표본을 정확히 보존한다. 단, 경험 CDF의 유한 M 근사이며 조건부 연속분포와 완전 동일하다고 주장할 수 없다.

- 현재 보정된 Q와 과거 실제 잔차 순위 템플릿을 사용: Schaake shuffle 계열.
- 기존 F가 생성한 궤적의 순위 템플릿과 현재 보정된 Q를 사용: ECC 계열.
- 모든 열을 독립적으로 순열: 정확히 동일한 유한 주변 표본을 쓰는 I-perm 진단팔. 같은 물리 링크·슬롯은 하나의 열로 저장하여 같은 교통장을 참조한다.

원리 및 방법 출처: Lakatos 등(2023), https://doi.org/10.1002/qj.4436 ; https://arxiv.org/abs/2206.10237 . 위 j-0.5 분위수 격자와 링크/슬롯 정의는 프로젝트 제안이다.

### 2.2 순위를 결합하면 무엇이 보존되는가?

[수학적 예시] 세 시나리오에 대해 e1의 분위수 값이 (10, 20, 40)분, e2가 (5, 15, 30)분이라고 가정한다. 두 값의 표본 평균은 어떤 결합에서도 동일하다.

| 결합 | 세 가지 (e1,e2) | 경로 합[분] | 둘 다 각 최대값일 표본 빈도 |
|---|---|---|---:|
| 공동 순위 | (10,5), (20,15), (40,30) | 15,35,70 | 1/3 |
| 반대 순위 | (10,30), (20,15), (40,5) | 40,35,45 | 0 |
| 독립 추출의 이론적 기대 | 9개 조합이 동등하게 가능 | 15~70 | 1/9 |

이는 실제 교통 수치가 아니라 순위만 바꾸어 공동위험을 시험하는 단위 테스트다. 세 멤버의 한 번의 무작위 순열이 정확히 1/9를 낸다는 뜻은 아니다. 동시 지연과 경로 합이 주변 평균이나 Q95/Q50만으로 식별되지 않는다는 수학적 예다.

### 2.3 실제 구현에서 중요한 차이

[제안] E 팔의 템플릿은 해당 시간대의 원 통행시간이 아니라 훈련 Q를 제거한 조건부 PIT 잔차의 동시 패턴을 사용한다. 그렇지 않으면 아침 첨두 평균 패턴이 공통인자 변동으로 중복 집계될 수 있다. 전체 하루를 각각 재표본화하는 것보다 연속 8.6일에 대응하는 블록 또는 날짜 간 연결 규칙을 우선한다. 보류일을 템플릿에 포함시키지 않는다. 휴일, 강우, 사고는 출발 전에 알 수 있었던 상태인지 미래 실현값인지 구분한다.

| 장점 | 한계/보완 |
|---|---|
| 고차원 공분산 전체를 추정하지 않아도 관측된 순위 관계를 보존 | 새로운 사고 패턴이나 미관측 링크에 대한 일반화는 자동으로 되지 않음 |
| 같은 Q로 만든 정확한 I-perm 대조군 가능 | M이 작으면 상위 꼬리의 해상도와 가능한 공동 패턴이 제한 |
| 비대칭 및 지연 꼬리의 일부를 관측 템플릿 그대로 반영 가능 | 과거 동시 관측이 결측이면 해당 관계를 학습할 수 없음 |
| 실행기의 한 멤버가 전체 교통장이라는 계약을 쉽게 유지 | 기존 F의 외삽/압축 장점은 그대로 남음 |

근거: Lakatos 등(2023), https://arxiv.org/abs/2206.10237 . 적용 효과, 최적 M, 필요한 현지 데이터 일수는 not found. E/F 중 하나가 더 낫다는 주장은 보류일 실험 이후에만 가능하다.

## 3. 전력계통: 풍력발전 시공간 공분산과 혼잡 상태별 분리

Jin Tan, Qiwei Wu, Menglin Zhang, Wei Wei, Nikos Hatziargyriou, Feng Liu, Theodoros Konstantinou (2021), “Wind power scenario generation with non-separable spatio-temporal covariance function and fluctuation-based clustering,” International Journal of Electrical Power & Energy Systems 130, 106955. https://doi.org/10.1016/j.ijepes.2021.106955 ; 기관 원문 레코드 https://orbit.dtu.dk/en/publications/wind-power-scenario-generation-with-non-separable-spatio-temporal/ .

[연구] 풍력 발전 시나리오에서 주변분포를 보정하고, 공간 및 시간의 상호작용을 비분리 공분산으로 표현하며, 변동 형태를 군집화하여 공분산 추정을 개선하는 방법을 제안했다. 변형 IEEE-118 계통과 네 풍력단지에서 검증하였다. 실제 TAKT 회랑의 수치 자료는 아니다.

[추가 연구] Jaehyun Yoo, Yongju Son, Myungseok Yoon, Sungyun Choi (2023), “A Wind Power Scenario Generation Method Based on Copula Functions and Forecast Errors,” Sustainability 15(23), 16536, https://doi.org/10.3390/su152316536 ; https://www.mdpi.com/2071-1050/15/23/16536 . 예측오차의 CDF 역변환과 시공간 관계를 반영하는 시나리오 생성 방법을 제안하였다. 전력의 바람이라는 공통 외생원인과 도로의 회랑 혼잡이라는 공통 외생원인은 역할이 비슷하지만 물리적 전달계수는 다르다.

### 3.1 분리형의 제약과 비분리형으로 확장할 조건

[정의/제안] 표준화된 교통 잔차 Z_e,b의 공분산을 K(e,f,b,b')라고 하자. 단순 분리형은 다음과 같다.

$$
K(e,f,b,b')=K_S(e,f)K_T(b,b').
$$

이 경우 시간상관이 공간 쌍에 따라 달라지는 효과가 제한된다. 상류 병목이 일정 시간이 지난 후 하류에 도달하는 형태, 사고 때만 지연 전파 거리가 늘어나는 형태는 별도 검증이 필요하다. 앞의 전력 연구에서 비분리형을 검토한 취지가 전용 가능한 근거다. https://doi.org/10.1016/j.ijepes.2021.106955 .

[제안] 전체 도로를 미세 교통모형으로 바꾸기 전에 최소 구조 확장을 검토한다. 회랑 c의 상태 R_c,b∈{평상, 반복 혼잡, 비반복 사건}를 두되 세 상태라는 선택은 검증 전 시작안이다. 상태가 주어진 Q 및 적재량을 아래와 같이 사용한다.

$$
R_{c,b+1}\sim P_c(\,\cdot\mid R_{c,b},X_b),\quad
F_{c,b+1}=\phi_{c,R}F_{c,b}+\sigma_{c,R}\eta_{c,b}.
$$

$$
\tilde Z_{e,b}=\sum_c\lambda_{ec,R}F_{c,b-\ell_{ec}}+\epsilon_{e,b},
\quad
T_{e,b}=Q_e(U_{e,b}\mid X_b,R).
$$

기호: b는 시간 슬롯, R은 이산 상태, P_c는 상태 전이 확률, F와 Z는 무차원 인자, phi는 지속 계수, sigma는 혁신의 스케일, eta와 epsilon은 잔차, ell_ec는 회랑에서 링크까지의 시간 지연(슬롯 수), U는 해당 상태 내에서 균일하도록 보정한 PIT/분위수 입력, T는 초. 상태 변경이 있을 때 정규화되지 않은 F에 단순 Φ를 적용하여 U가 균일하다고 주장할 수 없으므로 상태별 CDF 보정 및 보류 주변분포 검사가 필요하다.

상태 R이 출발 당시 알려진 경우만 예측기에 제공한다. 미래 실현 상태는 실행기만 읽는다. 관측되지 않은 상태는 현재 관측으로부터 상태 확률을 추정해 조건부 혼합분포로 사용한다. 적재량과 지연을 무제한 늘리지 않고 도로 연결 구조를 이용해 후보를 제한하고, 각 상태의 표본수·교차검증·양의 준정부호(PSD)를 확인한다. 지연된 동일 인자의 합으로 공분산을 구성하면 공분산 행렬의 PSD가 보장되는 구조를 만들 수 있다(유한 분산 확률벡터의 공분산 정의). 정규화되지 않은 임의의 거리/시차 행렬을 그대로 사용하면 안 된다.

[한계] 각 판의 상태 전이확률, 시차 ell, 적재량 lambda, 사고 지속시간 및 공간 커버리지 실측 수치: not found. 위 모형은 Tan 등의 산업 원리를 번역한 제안이지 논문의 풍력 방정식을 도로에 그대로 사용한 것이 아니다.

### 3.2 조건부 시나리오와 전체 발생확률

[제안] 실제 운용의 사건확률과 혼잡일 스트레스 조건부 확률은 나눠 보고한다.

$$
p_{\mathrm{all}}(J)=\sum_r \pi_r p(J\mid R=r)
$$

pi_r는 운영 모집단에서 상태 r의 비중이며 합은 1, J는 미리 정의한 공동 지각 사건. 혼잡일을 의도적으로 과표집하면 보류 혼잡일의 p(J|혼잡)만 직접 추정된다. 운영 전체 p를 구하려면 실제 상태 비중 pi가 별도로 있어야 한다. 모수도 검증자료를 보고 선택하지 않는다. 이것은 전확률 공식과 전력망 시나리오 방법에 근거한 설계다. https://doi.org/10.1016/j.ijepes.2021.106955 .

## 4. 항공: 공동 외생지연과 내생 지연의 전파를 분리

EUROCONTROL (2024-05-28), Data Snapshot #44, https://www.eurocontrol.int/publication/eurocontrol-data-snapshot-44-causes-flight-delays .

[관측] 해당 기관의 2023년 운항 자료에서 항공편당 평균 출발 일정 지연은 17.8분, 도착은 16.2분, 선행 항공편 영향인 reactionary delay는 8.2분/편이었다. Reactionary delay는 오후/저녁에 정점이 나타났다. 항공사 원인의 평균 4.5분/편, 항로 ATFM(항공교통흐름관리) 지연 1.9분/편도 구분하여 보고한다. 이들은 항공편당 평균이지 밀크런 트럭의 분포/상관/사고 발생률이 아니다.

[제안] 동일 회랑을 지나 여러 트럭이 늦는 외생 충격과, 한 트럭의 첫 운행 지연이 다음 방문 및 다음 운행까지 밀어내는 내생 전파를 따로 표현한다. 도크 도착 집중이 자원 대기를 만들거나 부품 공급이 늦어져 다음 생산을 지연시키는 것은 이산사건 엔진이 계산할 현상이다. 기상/사고 공통인자에 도크와 차량 연쇄 지연까지 모두 포함시키면 이중계상 위험이 있다.

간단한 연쇄 지연 모델(설명용, 현행 코드의 실제 명세는 아님):

$$
\begin{aligned}
A_k &= D_k + T_k^s,\\
B_k &= \max(A_k,g_k),\\
E_k &= B_k + S_k,\\
D_{k+1} &= \max(E_k,\bar D_{k+1},a_{k+1}).
\end{aligned}
$$

D_k는 실제 출발시각, A_k는 도착, g_k는 도크/자원 이용 가능시각, B_k 서비스 시작, E_k 완료, S_k 서비스 기간, bar D는 계획상 다음 출발시각, a는 휴식/차량/재고 등 다음 출발의 다른 제약에서 산출한 가장 이른 시각. 모두 초 또는 틱으로 통일. 대기·휴식이 겹치는 경우 이를 별도로 합산하지 않는다. T_k^s는 도로 공동 세계의 결과다. 도로만으로 생긴 지연과 D_(k+1)에서 나타난 추가 지연을 분석용으로 분리한다. 실제 TAKT의 엔진 제약을 위 식으로 단순화하여 대체하지 않는다.

### 4.1 항공 공개 데이터의 계측 표준을 차용

[운영] 미국 Bureau of Transportation Statistics의 2026 Technical Reporting Directive #40 (2025-11-17 발행, 2026-01-01 시행) Form 1은 계획 출발/도착, 실제 게이트 출발/도착, 실제 이륙/착륙, 기체 식별자, 취소 코드, 지연원인 등을 분리 기록한다. 개별 운항 데이터 다운로드: https://www.transtats.bts.gov/TableInfo.asp?QO_fu146_anzr=b0-gvzr&gnoyr_VQ=FGJ ; 공식 지침 https://www.bts.gov/explore-topics-and-geography/modes/aviation/number-40-technical-directive-reporting-time .

| 항공의 필드 | TAKT에서 권고하는 대응 필드 | 무엇을 식별하나 |
|---|---|---|
| scheduled/actual gate out/in | planned_departure, actual_departure, planned_gate_arrival, actual_gate_arrival | 계획 오차와 실제 여행 |
| wheels off/on | road_entry, road_exit; path/link ID | 도로 이동과 터미널 대기 분리 |
| aircraft tail number | 안정적 truck_id, tour_id, predecessor_trip_id | 같은 자원의 다음 순번 지연 |
| late arriving flight, weather, carrier cause | traffic_event_id, predecessor_delay, dock/service event ID | 외생과 내생의 구별 |
| cancellation/diversion | unserved, cancelled, rerouted, censored, reason | 완료된 운행만 남기는 선택 편향 방지 |

이는 BTS의 데이터 구조에서 착안한 스키마 제안이다. BTS의 항공 지연 15분 규약을 TAKT의 약속시각이나 작지 납기로 복사하지 않는다. BTS 데이터는 공동 사건 판정 코드의 별도 분야 벤치마크로 사용할 수 있으나 현지 트럭 교통장 보정에는 사용할 수 없다. 항공 원시 데이터의 직접 다운로드와 분석은 수행하지 않았다.

## 5. 확률 제어: 비예견성(non-anticipativity)과 조건부 의사결정

Edwin González, Javier Sanchis, José Vicente Salcedo, Miguel Andrés Martínez (2023), “Conditional scenario-based model predictive control,” Journal of the Franklin Institute 360(10), 6880–6905, https://doi.org/10.1016/j.jfranklin.2023.05.012 ; 출판사 초록 https://www.sciencedirect.com/science/article/pii/S0016003223003034 .

[연구] 상관된 매개변수/가산 불확실성을 갖는 선형계에서 조건부 시나리오 축소를 MPC에 적용하는 방법이다. 두 수치 예제로 제약 만족 확률과 계산량의 관계를 분석했다. 본 조사에서는 초록·주요 결과 범위만 확인했으며, 그 결과를 비선형 DES의 보장으로 인용하지 않는다.

[제안] TAKT에서 중요한 것은 모델의 미래 시나리오를 아는 실행기와 현재 정보로 결정하는 배차 정책을 분리하는 것이다.

$$
\begin{aligned}
\min_{\pi}\quad &\sum_s w_s C(\pi,s)\\
\text{subject to}\quad&
x_{k+1}^s=f(x_k^s,u_k^s,\omega_k^s),\\
&u_k^s=\pi(I_k^s),\\
&I_k^s=I_k^{s'}\Rightarrow u_k^s=u_k^{s'}.
\end{aligned}
$$

s는 시나리오 인덱스, w_s≥0이며 합은 1, C는 판별 비용[비용 단위], x는 차량·재고·도크 등 상태, omega는 외생 교통 및 다른 입력, u는 실제로 조절 가능한 배차 레버, I_k는 해당 시각까지의 정보다. 마지막 줄은 동일 정보에서 동일 의사결정을 한다는 비예견성 규칙이다. 확률적 정책이면 사전에 공유한 정책 난수까지 정보 계약에 포함한다.

시나리오마다 별개 최적 배차를 계산하고 평균 성과를 내면 미래 정보의 가치를 포함한 oracle 성능이다. 일반 배차 정책과 직접 비교하지 않는다. 롤링 계획은 현재 시각까지 실제로 관측한 교통을 반영하여 미래 멤버의 분포를 업데이트하되, 이미 실행된 과거 세계는 바꾸지 않는다. 30초 틱은 실행 분해능이고, 배차 재계획 주기와 교통 관측 갱신 주기는 별도의 데이터·운용 설계다.

[제안] 후보마다 시나리오 수를 무한히 늘릴 수 없을 때 동일 멤버 집합으로 스크리닝하고, 후보가 제약 또는 비용 경계에 근접하면 추가 시나리오를 사용한다. 최종 보류 시험에서는 정책과 시나리오 수 결정 규칙을 동결한다. 계산시간 절약이 모델 검증의 면제가 되는 것은 아니다. 방법 배경 https://doi.org/10.1016/j.jfranklin.2023.05.012 ; https://doi.org/10.1007/s10288-021-00476-z .

## 6. 통계·금융: 주변 구간을 보정하고도 공동 위험은 남는다

Isaac Gibbs, Emmanuel Candès (2021), “Adaptive Conformal Inference Under Distribution Shift,” NeurIPS 34, https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; Isaac Gibbs, Emmanuel J. Candès (2024), “Conformal Inference for Online Prediction with Arbitrary Distribution Shifts,” Journal of Machine Learning Research 25(162), 1–36, https://www.jmlr.org/papers/v25/22-1218.html (공식 초록 미러 https://www.jmlr.org/beta/papers/v25/22-1218.html ).

[연구] 시간 변화에 따라 예측구간을 적응시키는 방식이며 2024년 연구는 주식시장 변동성과 COVID-19 건수 예측에서 적응성을 시험했다. 장기간의 커버리지 빈도/국소 regret에 대한 수학적 결과가 개별 조건에서 정확한 공동분포나 당장 다음 사고일의 조건부 커버리지를 보장한다는 의미는 아니다.

[제안] Q50/Q90/Q95를 모형이 예측한 뒤 실제로 관측된 통행시간이 구간에 들어왔는지를 별도 로그에 적는다. 다음 식은 ACI의 기본 적응 갱신 원리를 링크/회랑 ETA 감시로 옮긴 것이다.

$$
\alpha_{n+1}=\alpha_n+\gamma(\alpha^\star-E_n),
\qquad
E_n=\mathbf 1\{Y_n\notin C_n(\alpha_n)\}.
$$

alpha*는 목표 오차율, alpha_n은 현 시점 보정 매개변수, gamma는 양의 학습률, C_n은 해당 시점 예측구간[초], Y_n은 실제 관측[초], E_n은 구간 밖 지시값. 경계 alpha에서의 구간 규칙, 지연되어 관측되는 정답의 갱신 순서, 자료 결측 처리, 학습률은 별도로 고정한다. 해당 출처는 보정 갱신의 근거이며 TAKT의 최적 gamma 및 창 길이는 not found.

비교 지표:

$$
\widehat{\mathrm{coverage}}_h=
\frac{1}{n_h}\sum_{j\in h}\mathbf1\{Y_j\in C_j\},
\qquad
\widehat{\mathrm{width}}_h=
\frac{1}{n_h}\sum_{j\in h}(C_j^{upper}-C_j^{lower}).
$$

h는 시간대·도로 등급·회랑·차종/상태별 그룹, n_h는 정답 관측이 있는 기회 수, 커버리지는 무차원, 폭은 초. 보정구간이 무한히 넓어져 커버리지만 좋아지는 경우를 방지하기 위해 폭도 보고한다. 정답이 나중에 도착하면 해당 정답의 실제 사용 가능시각 이전에 보정하지 않는다.

[한계] 이 보정은 주변 ETA 구간의 감시/적응으로 사용하고, 공동 시나리오 자체는 그대로 별도 검증한다. 다차원 위험을 제어하려면 예를 들어 max_i[(A_i-d_i)/scale_i]의 단일 그룹 스코어를 사전에 정하고 별도의 보정을 검증할 수 있다. 그러나 관측 기회가 중첩된 그룹이나 비정상 혼잡일에서는 무조건적인 유한 표본 조건부 보장으로 설명하지 않는다. 정확한 시공간 그룹의 운영상 보장: not found.

## 7. 경제학: 공급망 연결을 통한 충격 전달과 부품 보완성

Vasco M. Carvalho, Makoto Nirei, Yukiko U. Saito, Alireza Tahbaz-Salehi (2021; 2020-12 온라인), “Supply Chain Disruptions: Evidence from the Great East Japan Earthquake,” Quarterly Journal of Economics 136(2), 1255–1321. https://doi.org/10.1093/qje/qjaa044 ; 최종 수락본 기관 페이지 https://www.repository.cam.ac.uk/items/abbc0ebd-b7cc-47bc-af72-b08d9b82f06c ; 복제자료 https://doi.org/10.7910/DVN/9ACLSO .

[관측/연구] 2011년 동일 지역 재난이 거래 연결을 따라 직접·간접 공급자와 고객에게 전달되었음을 분석했다. 최종 논문의 거시 모형 추정은 이후 1년의 일본 실질 GDP 성장률 0.47%p 감소를 보고한다. 이는 재난·거시 네트워크의 결과이며 교통 지연에 대한 자동차 공장의 정지 비용 단가나 인과효과가 아니다. 연구의 이전 초안은 다른 종속변수/추정치(총산출)를 보고하므로 최종판과 혼용하지 않는다.

[제안] TAKT에서 물리 도로망 G_road와 생산 공급망 G_supply 및 자원 회전 관계 G_resource는 분리한다. 도로 공통충격은 외생 입력이다. 그 입력이 재고 부족, 필요한 자재의 보완성, 공정 선행 관계, 차량과 도크 자원 제약을 통해 비용으로 변환된다.

예를 들어 생산 배치당 부품 a_i 단위가 필요하고 S_i(t) 단위가 가용한 한 공장에서 자재가 허용하는 최대 배치 수는 단순화하여

$$
n_{\rm material}(t)=\min_{i:a_i>0}\left\lfloor\frac{S_i(t)}{a_i}\right\rfloor.
$$

이는 부품 보완성에 대한 물량 균형 항등식이며 프로젝트의 모든 물리 제약을 포함한 생산식이 아니다. 실제 시작은 수요와 설비 상태도 만족해야 한다. 도로 공동충격을 재고의 독립 잡음으로 다시 주입하지 않는다. 한 납품에 담긴 수량이나 여러 작지에 공유되는 부품의 영향을 실제 재고 상태로 계산한다.

[제안] 기존 비용 장부 C_stop, C_late, C_truck, C_hold는 그대로 유지한다. 동시에 도로 그룹 공동 지각과 공장 정지, 최대 동시 부족, 지연된 작지 및 종료 미결 작지를 별도 지표로 보고한다. 현재 장부가 종료 미결 작지에 지각 비용을 부과하지 않는다는 내부 의심 문제는 공통충격 연구와 분리해서 진단한다. 공통충격에 따른 미결 증가로 비용이 겉보기 개선되는지 확인할 필요가 있다. 프로젝트 설정의 공개 URL: not found; 내부 프로젝트 브리프 00-PROJECT-BRIEF.md와 기존 X025 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X025/webgpt.md . 경제 네트워크 전파의 배경 출처는 Carvalho 등(2021) 위 논문이다.

## 8. 2024~2026년 생성형 예측의 진전: 전체 세계를 생성하는 ML

### 8.1 기상 분야 운영 사례

Ilan Price, Alvaro Sanchez-Gonzalez, Ferran Alet, Tom R. Andersson, Andrew El-Kadi, Dominic Masters, Timo Ewalds, Jacklynn Stott, Shakir Mohamed, Peter Battaglia, Remi Lam, Matthew Willson (2025; 2024-12-04 온라인), “Probabilistic weather forecasting with machine learning,” Nature 637, 84–90, https://doi.org/10.1038/s41586-024-08252-9 .

[연구] GenCast는 이전 두 상태에 조건부인 다음 공간장 분포를 순차 샘플링한다. 논문은 12시간 간격, 0.25° 격자, 15일 전 지구 시나리오를 생성하며, 평가한 1,320개 대상 중 97.2%에서 비교한 ECMWF ENS 대비 더 높은 CRPS 기준 예보 성능을 보고한다. 이 비율은 교통 지각 정확도나 모든 미래 기상 성능을 의미하지 않는다.

[운영] ECMWF 자체의 AIFS ENS는 GenCast와 다른 시스템이다. ECMWF는 2025-07-01에 51멤버 앙상블을 운영에 투입했고, 2026-05-12 v2로 갱신했다고 공지한다. AIFS 데이터 안내의 시간 분해능은 6시간, 예보 길이는 15일, 공간 격자는 약 0.25°. 실시간 공개 자료와 등록이 필요한 역사 아카이브가 구분된다. https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ensemble-ai-forecasts-become-operational ; https://www.ecmwf.int/en/forecasts/datasets/aifs-machine-learning-data .

[이전할 점] 단일 최적 ETA를 각 링크에 찍고 주변 잡음을 더하는 대신 미래 도로 네트워크의 전체 가능한 시간장을 멤버별로 생성한다. 조건부 순차 생성의 일반식은 다음과 같다.

$$
p(W_{1:B}\mid I_0)=\prod_{b=1}^{B}p(W_b\mid W_{1:b-1},I_0).
$$

W_b는 시점 b의 모든 링크/회랑 교통 상태 벡터, B는 슬롯 수, I_0는 초기 정보. GenCast의 두 시점 조건은 이 식의 특정 모형 선택에 해당하며 TAKT가 두 시점만 사용해야 한다는 뜻은 아니다. 날씨 앙상블 멤버를 지역 공통 강수·바람 상태 등의 외생 공변량으로 연결하는 것은 가능하나 기상→도로 지연의 반응함수는 별도로 보정해야 한다. 현지 반응계수: not found. 기상 예보의 격자·시간 해상도가 공장 진입로·사고 수준 교통을 직접 설명하지 못한다.

### 8.2 도로 그래프의 확률 생성

Wenyu Zhang, Kaidong Zheng (2025), “Disentangled diffusion models for probabilistic spatio-temporal traffic forecasting,” Complex & Intelligent Systems 11, article 322, https://doi.org/10.1007/s40747-025-01949-y ; https://link.springer.com/article/10.1007/s40747-025-01949-y (2025-09 정정 표시가 있는 본문).

[연구] 비자기회귀 확산모형, 그래프 시공간 모델, 웨이블릿 분해를 결합하여 고·저주파의 불확실성을 분리하는 교통 예측을 제안했다. 논문이 사용한 자료에서 기존 확률 모델과 성능을 비교했다. 대상 판의 장기간 공동 지각을 검증한 것은 아니다. 도로 네트워크가 다르면 그래프와 관측 변수 및 학습 범위가 달라진다.

[제안] 엔진의 30초 이벤트는 유지하고 교통장 생성기는 독립 모듈로 둔다. 먼저 E/F가 만족하지 못하는 관측 특징(예: 특정 회랑의 고지연 전파, 상위 꼬리 동시 지속시간)을 명확히 정의하고, 충분한 현지 데이터가 확보될 때에만 그래프/확산 모델을 G 팔로 도입한다. 점예측 MAE 또는 단일 센서 CRPS가 좋아졌다는 이유만으로 채택하지 않는다. 복잡한 모델의 학습 비용, CPU 실행시간, 메모리, save/restore, 외삽과 재현성까지 비교한다. TAKT에서의 모델별 계산량/성능: not found.

## 9. 실제 도로 신뢰도 — 최근 공식 자료와 국제 이전의 한계

### 9.1 TTTR의 정의는 유지하되 산출 계층을 분리한다

[정의] 미국 공식 TTTR의 요점은 방향 보고 구간별 연간 15분 평균 트럭 통행시간 관측을 5개의 시간대(평일 06–10, 10–16, 16–20, 주말 06–20, 매일 20–06)에 분류하여 중앙값과 95분위를 비교한다는 점이다.

$$
R_{s,h}=\frac{Q_{0.95}(Y_{s,h})}{Q_{0.50}(Y_{s,h})},
\quad
TTTR_s=\max_h R_{s,h},
\quad
TTTR_{\rm Index}=\frac{\sum_s l_sTTTR_s}{\sum_s l_s}.
$$

s는 보고 구간, h는 현지 시간 그룹, Y는 해당 연간 15분 평균 트럭 통행시간[초], l_s는 구간 길이(동일 단위), R과 지수는 무차원. FHWA 법정 집계의 대체자료/반올림 등 세부 규칙은 원문 및 기존 보고서를 참조한다. https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-F ; https://www.fhwa.dot.gov/policyinformation/pubs/traffic-data-applications-highlights/traffic-data-for-performance-management.cfm . Freight Performance Measure Primer https://ops.fhwa.dot.gov/Publications/fhwahop16089/chp4.htm 역시 교통시간 신뢰도 자료 및 지표를 다룬다.

[제안] 8.6일 한 판에서 계산하는 표본 Q95/Q50을 연간 법정 TTTR이라고 부르지 말고 run-level ratio로 표기한다. 관측자료와 비교할 때 동일 집계 분해능, 시간대, 차종, 기간, 도로 등급을 적용한다. TTTR은 공동 지각, 공간 상관, 작지 OTIF를 식별하지 못한다. PTI는 자유류 기준을 분모로 하는 별도 지표이고, 영국식 초/차량마일 평균 지연도 다른 지표다. FHWA FMT 공식 정의 https://ops-dr.fhwa.dot.gov/freight/freight_analysis/mobility_trends/instructions.htm .

### 9.2 2021~2024년 미국 Interstate 신뢰도 측정

[관측] Washington State DOT, Multimodal Mobility Dashboard, Freight performance 표. https://wsdot.wa.gov/about/data/multimodal-mobility-dashboard/default.htm (공식 별칭 https://apps.wsdot.wa.gov/about/data/Multimodal-mobility-dashboard/default.htm ).

| 관측연도 | Washington 주 Interstate TTTR Index |
|---|---:|
| 2020 (비교 기준) | 1.43 |
| 2021 | 1.49 |
| 2022 | 1.50 |
| 2023 | 1.49 |
| 2024 | 1.53 |

[한계] 이는 Washington 전체 주간고속도로 길이 가중 집계값이지 Spokane/Seattle 특정 구간의 실제 개별 트럭 95분위, South Carolina 값, 회랑 상관 또는 자동차 공장 납품 지각률이 아니다. 주의 정책 목표 1.75도 적합한 모형 상관값이 아니다. 위 공식 표에서 확인한 값만 사용했다.

[운영] FHWA State Performance Dashboard는 52개 주 DOT의 17개 지표와 목표를 공개하며 수집연도와 보고연도를 구분한다. 페이지는 2026-06-22 갱신으로 표시되어 있었다. https://www.fhwa.dot.gov/tpm/reporting/state/index.cfm ; 국가 성과 대시보드 https://www.fhwa.dot.gov/tpm/reporting/national/ . Spartanburg에 적용할 때 South Carolina의 동 기간 지표를 추출해 외부 검증으로 이용할 수 있지만 이번 정적 웹 열람에서 해당 회랑별·시간대별 수치표는 not found. FMT 화면은 기능별 도로 분류, 도시/농촌, 시간대·방향 필터 및 결과 내보내기를 문서화한다. https://ops-dr.fhwa.dot.gov/freight/freight_analysis/mobility_trends/instructions.htm . 실제 다운로드하여 숫자를 검증하지 않았으므로 최근 기능별 정확한 수치: not found.

### 9.3 영국 2026년 발표와 도로 등급의 비교 제한

Department for Transport, England, 2025 calendar year SRN statistics (2026-05-14 발표), https://www.gov.uk/government/statistics/travel-time-measures-for-the-strategic-road-network-and-local-a-roads-january-to-december-2025/travel-time-measures-for-the-strategic-road-network-january-to-december-2025-report .

| 관측연도 | 전략도로망(SRN) 평균 속도 mph | 자유류 대비 평균 지연 초/차량·mile |
|---|---:|---:|
| 2021 | 58.9 | 8.5 |
| 2022 | 58.1 | 9.3 |
| 2023 | 57.0 | 10.5 |
| 2024 | 55.9 | 11.7 |
| 2025 | 56.6 | 11.0 |

2024년 local A roads의 평균 속도 23.0 mph, 평균 지연 48.3초/차량·mile. 출처: DfT 2025-03-06 발표, https://www.gov.uk/government/statistics/travel-time-measures-for-the-strategic-road-network-and-local-a-roads-january-to-december-2024 . SRN은 National Highways 관리 motorway와 A roads. 해당 기관은 SRN과 지방 A 도로의 집계 방법이 달라 직접 비교가 안 된다고 명시한다. https://www.gov.uk/government/statistics/travel-time-measures-for-the-strategic-road-network-and-local-a-roads-january-to-december-2024/travel-time-measures-for-the-strategic-road-network-january-to-december-2024-report .

[해석] 이 자료는 연도 변화 및 도로 종류별 자료를 분리할 필요성을 보여주는 사례다. 평균 지연이나 속도를 TTTR 또는 상관계수로 역산하지 않는다. 2026-09-30에는 2026년 6월까지의 기간을 포함한 자료도 공개되었다. https://www.gov.uk/government/statistics/travel-time-measures-for-the-strategic-road-network-england-and-local-a-roads-great-britain-july-2025-to-june-2026 . 그 자료의 zip을 내려받아 정확한 도로별 통계를 계산하지는 않았다.

### 9.4 실측 의존성의 보수적 해석

기존 보고서의 호주 ATAP(2022) 퍼스 표본은 일부 간선도로 사례에서 상관 약 0.4, freeway 사례에서는 1에 가까운 값, 일부 방향에서 AM/PM 차이를 보고했다. https://www.atap.gov.au/sites/default/files/documents/november-2022-atap-road-reliability-measurment-research-report_arrb-correction.pdf . 이 절은 기존 보고서의 관측 요약을 참조하는 것이며 본 시각에서 해당 PDF를 새로 재분석하지 않았다. 새 근거는 §1의 뒤스부르크 OD 표본으로, 인접 0.64, 비인접 0.60 등의 오후 3시 경로 상관을 보고한다. https://doi.org/10.1007/s10288-021-00476-z . 두 연구는 도로 링크와 OD, 자료 집계, 차종, 지역이 다르므로 수치 평균을 내거나 한쪽을 다른 쪽의 보정계수로 사용하지 않는다.

| 대상 지역 | 추가 증거의 이전 가능 부분 | 이전 불가 / 확인 못한 값 |
|---|---|---|
| Leipzig/Regensburg | 독일 뒤스부르크 사례는 항만 OD에서 상관 모델 검토 동기 | Leipzig/Regensburg 실제 트럭 Q50/Q95·시간대별 도로등급별 상관·지연 지속시간: not found |
| Mladá Boleslav | 동일 데이터/검증 구조 | 체코 현지 회랑별·차종별 실측 계수: not found |
| Mikawa | 생산망 충격 전달의 경제학 원리, 현지 교통 데이터 계약 | 일본 재난 연구의 GDP 추정치는 지연계수가 아님. Mikawa 실측 계수: not found |
| Asan | 동일 차종·도로·시간대별 관측 계약 | 한국 현지 회랑의 시간대별 공동 지연·현지 트럭 TTTR: not found |
| Spartanburg | FHWA TTTR 정의와 주 단위 공공 성과자료 | Washington 주 수치의 이전 불가. Spartanburg 공급경로의 해당 조건별 실제 상관: not found |

시간대와 도로 종류별 상관을 동일 방법으로 측정한 2021~2026년 다섯 대상 지역 비교 연구: not found. 이 때문에 국제 이전의 기본 단위는 모형 구조, 데이터 정의, 검증 프로토콜이지 수치가 아니다.

## 10. 새로운 데이터 자원 — 계획 행렬, 집계 속도장, 실제 궤적

### 10.1 Valhalla: 출발시각을 넣는 계획 행렬

[운영 문서] Valhalla Matrix API의 sources_to_targets는 출발 또는 도착 예정 일시를 ISO 8601 현지 시간으로 지정할 수 있고, 시각 고정 경로와 통과시각에 따라 속도가 달라지는 계산을 구분한다. 시간 의존 행렬의 요청 조합 및 알고리즘 제약이 있으며 경로 없음은 null로 반환할 수 있다. https://valhalla.github.io/valhalla/api/matrix/ ; https://valhalla.github.io/valhalla/api/matrix/api-reference/ .

[제안] 기존 OSRM 외에 시간 의존 계획 행렬 후보로 비교한다. 다만 설치된 그래프가 과거/현재 교통 속도를 실제로 보유하는지, 트럭 비용 프로파일과 차종 제약을 지원하는지, 특정 행렬 호출에 시간 의존 계산이 적용되었는지를 확인해야 한다. 시간 파라미터가 있다는 사실은 실제 관측 교통장이 포함됐다는 증거가 아니다.

행렬을 저장할 때 query_asof_utc, departure_local, map_version, traffic_layer_version, costing_profile, source/target, null_mask, path/shape availability를 포함한다. 역사적으로 기록하지 않은 예측값을 현재 라우터로 역조회해 실제 당시 이용 가능했던 예보라고 라벨링하지 않는다. 밀크런 대상 지역에서 Valhalla 실제 호출 및 주행 검증: not found.

### 10.2 Traffic4cast: 날짜 및 도시를 보류하는 공동 관측장

[데이터/운영 문서] IARAI, NeurIPS 2021 Traffic4cast: 공간/시간 이동을 다루는 연구 챌린지. 공식 데이터 설명 https://github.com/iarai/NeurIPS2021-traffic4cast/blob/master/data/README.md ; https://github.com/iarai/NeurIPS2021-traffic4cast . 2019 및 2020 교통자료를 사용하여 코로나 전후 시간 이동과 보지 않은 도시로의 공간 이동을 구분한다.

NeurIPS 2022 Traffic4cast의 코드·데이터 설명 https://github.com/iarai/NeurIPS2022-traffic4cast . London, Madrid, Melbourne을 대상으로 OSM 기반 방향 도로 그래프, 차량 검지기 카운트, GPS 기반 집계 속도/속도 등급 등을 연결하며, 문서상 약 6개월 자료를 주 단위로 학습과 시험에 나눈다. 15분 속도 등급, 5분 교통 영상 자료가 설명된다. 해당 도시는 대상 밀크런 판이 아니며 자료가 개별 자동차 부품 트럭 궤적이라는 근거는 없다.

[제안] 이 자료는 여러 링크·시각을 묶은 학습/보류 처리 및 E/F/G의 일반적인 시공간 구조 검증 후보로 유용하다. 다만 실제 제품에서 정답으로 쓰려면 HERE의 데이터 접근조건과 재사용 라이선스, 결측, 차량 구분, 전체 링크 시간장인지 등 확인해야 한다. 코드는 공개되어도 데이터가 상용 활용까지 자유롭다는 뜻은 아니다. 8.6일 연속 목표 보류일을 얻으려면 챌린지의 주간 분할을 그대로 복사하지 말고 데이터 이용권한 하에서 겹치지 않는 더 긴 연속 블록을 별도로 구성한다. 이번 다운로드 미실시.

### 10.3 각 자료가 증명하는 범위

| 자료 | 자료 유형 / 이용 경계 | 적합한 검증 | 출처 |
|---|---|---|---|
| FHWA TPM/FMT | 공개 집계 성과; NPMRDS 원자료는 별도 접근조건 | TTTR·도로 등급별 외부 주변분포 비교 | https://www.fhwa.dot.gov/tpm/reporting/state/index.cfm ; https://ops-dr.fhwa.dot.gov/freight/freight_analysis/mobility_trends/instructions.htm |
| Amazon Last Mile | 9,184개 2018년 역사 경로, 계획용 역사 평균 OD, 실제 방문순서. CC BY-NC 4.0 | 노선·시간창·행렬 스키마 비교; 실현 링크 공동충격 정답으로 사용 불가 | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md |
| Valhalla | 계산된 계획/예측 행렬, 시각 옵션 | 지도/시간 의존 경로 예측 | https://valhalla.github.io/valhalla/api/matrix/ |
| Traffic4cast | 집계된 교통장/방향 그래프, 다수 날짜 및 도시 | 공동 교통장과 시간 분할 | https://github.com/iarai/NeurIPS2022-traffic4cast |
| BTS | 실제 항공편 게이트/이착륙 기록 및 일정 | 연쇄 지연/계획과 실현 이벤트 판정 테스트 | https://www.transtats.bts.gov/TableInfo.asp?QO_fu146_anzr=b0-gvzr&gnoyr_VQ=FGJ |
| ECMWF AIFS ENS | 발행시각별 기상 예측 앙상블; 역사 자료 등록 필요 | 지역적 날씨 공변량의 일관된 예측 시나리오 | https://www.ecmwf.int/en/forecasts/datasets/aifs-machine-learning-data |
| 현지 트럭 동기화 GPS·납품 기록 | 이번 조사에서 미확보 | 실제 공동 지각 판정, 차량 연쇄 및 공장 수령까지 | not found |

[종합] 계획 행렬에서 실현 시각을 복원할 수 있다는 가정은 기각한다. Amazon은 기존 보고서의 결론을 재확인하기 위한 seed이며, 새 데이터는 Valhalla/Traffic4cast/BTS/ECMWF의 목적별 보완이다. 원자료가 없으면 실제 현지 교통 검증 단계가 막혀 있다고 표시한다.

## 11. 보류 혼잡일 재생 — 공동 지각 위험 과소추정 기각 계약

### 11.1 세 종류의 검증을 구분

[제안] 기상·전력 분야의 공동 시나리오 검증을 바탕으로, (a) 개별 분포, (b) 의존 구조, (c) 목적 사건/엔진 성과를 따로 검증한다. 특히 E 팔과 F 팔이 같은 주변 Q를 사용하게 하여 (b)의 효과를 식별한다.

| 팔 | 동일하게 고정하는 것 | 바뀌는 것 |
|---|---|---|
| R | 지도, 관측 날짜, 초기 상태, 출발 및 정책 정보 계약 | 보류 실제 관측 교통장 |
| I | Q, 지도, 정책 | 링크·슬롯 간 독립, 동일 물리 슬롯 공유 규칙은 유지 |
| I-perm | E와 동일한 유한 분위수 표본 | 열별 독립 순열 |
| F | Q, 지도, 정책 | 기존 공통인자/지속성 |
| E | Q, 지도, 정책 | 학습 데이터의 동시 잔차 순위 |
| F+ | Q의 조건 및 비교 계약 | 검증에서 결정한 상태별·시차별 공통 구조 |
| G (선택) | 평가 날짜, 정보 계약 | 학습된 그래프·확산 기반 교통장 |

R이 도로 센서의 구간 평균 replay일 때는 실제 트럭 개별 이동의 참값이 아니라 관측 기반 proxy라고 표기한다. 실제 실현 궤적, 출발과 수령의 정답 시계열이 있는 경우에는 별도 actual cohort로 검증한다. 근거: https://doi.org/10.1002/qj.4436 ; https://doi.org/10.1016/j.ijepes.2021.106955 ; https://www.bts.gov/explore-topics-and-geography/modes/aviation/number-40-technical-directive-reporting-time .

### 11.2 주변 및 다변량 스코어

[정의] 주변 점수의 예로 분위수 pinball loss를 쓴다(초).

$$
\ell_\tau(y,q)=(y-q)(\tau-\mathbf1\{y<q\}).
$$

y는 관측 통행시간, q는 τ 분위수 예측, τ는 무차원. 점수가 낮을수록 좋다. 기반: Koenker & Bassett(1978), Econometrica 46(1), 33–50, https://doi.org/10.2307/1913643 (기존 보고서 기초 정의).

[정의] 벡터 관측 y=(y_1,...,y_D), 앙상블 x^(m), m=1,...,M에 대한 energy score의 유한 경험분포 계산식:

$$
ES=\frac1M\sum_m\Vert x^{(m)}-y\Vert_2
-\frac{1}{2M^2}\sum_{m,n}\Vert x^{(m)}-x^{(n)}\Vert_2 .
$$

측정하는 차원의 스케일이 같으면 초, 표준화하면 무차원이다. 고차원에서 상관의 오지정을 잘 구별하지 못할 수 있다. Michael Scheuerer & Thomas M. Hamill(2015), “Variogram-Based Proper Scoring Rules for Probabilistic Forecasts of Multivariate Quantities,” Monthly Weather Review 143(4), 1321–1334, https://doi.org/10.1175/MWR-D-14-00269.1 ; NOAA 원문 레코드 https://repository.library.noaa.gov/view/noaa/22327 . 이 논문은 해당 상관 진단의 약점을 보여 주고 variogram 점수를 제안하였다. Lakatos 등(2023)도 다변량 평가를 사용한다. https://arxiv.org/abs/2206.10237 .

$$
VS_p=\sum_{i<j} w_{ij}
\left(|y_i-y_j|^p-\frac1M\sum_m|x_i^{(m)}-x_j^{(m)}|^p\right)^2 .
$$

p>0, w_ij≥0은 사전에 고정한 무차원 가중치, 비교 차원 i,j는 링크 및 시차 조합이다. 단위는 초^(2p), 표준화하면 무차원. 위 식은 중복을 피하기 위해 i<j만 합한다(대칭 합의 상수배). ES/VS 모두 작을수록 좋다. VS는 모든 종류의 결합 위험을 유일하게 식별하는 점수는 아니다.

[제안] 링크 길이 효과 때문에 원초 단위와 훈련 중앙값/스케일로 표준화한 점수를 분리한다. 훈련 기반 가중치만 허용하고, 동일 회랑 방향 링크·시차쌍·조립 납품 공동위험을 사전 지정하여 VS를 계산한다. p=0.5 또는 1은 시작 후보이지 보편적 최적 값이 아니다. 보류일을 보고 쌍이나 가중치를 조정하지 않는다. 동일 분해능과 동일 관측 마스크에서 I/E/F의 점수를 비교한다.

### 11.3 공동 초과 및 지각 확률

[제안] 주변 Q에 대한 보류 초과의 공동 발생을 두 종류로 측정한다.

$$
U_{e,b}=\widehat F_{e,b}(Y_{e,b}\mid X_{e,b}),\quad
\chi_{ef}(q,\ell)=P(U_{f,b+\ell}>q\mid U_{e,b}>q).
$$

q는 유한 분위수 임계, ell은 시간 간격(슬롯), U는 훈련된 CDF의 PIT. 경험 chi의 분모는 e의 초과와 f의 대응 관측이 모두 확인된 기회 수다. 진정한 연속 균일 PIT가 서로 독립이라면 chi=1-q. 0.90, 0.95 같은 유한 임계에서의 관측 초과는 극한 tail dependence coefficient와 구분한다. 두 링크의 주변 분포가 보정되지 않았다면 이 독립 기준도 조정하여 해석한다. 기초 copula 관점 및 비교 방법: https://arxiv.org/abs/2206.10237 ; https://doi.org/10.1002/qj.4436 .

운영상 일차 사건 J는 사전 정의한 필수 부품 납품 묶음 g에서의 m_g 이상 지각으로 고정한다.

$$
J_g=\mathbf1\{K_g\ge m_g\},\qquad
\hat p_R=\frac{\sum_g w_g J_g^R}{\sum_g w_g},
\qquad
\hat p_M=\frac{\sum_g w_g\left(\sum_s v_s J_{g,s}^M\right)}{\sum_g w_g}.
$$

w_g는 모집단 기회 또는 사전 합의된 운영 가중치, v_s는 시나리오 가중치(합 1), R은 보류 관측 replay/실제 cohort, M은 I/F/E 등의 모형이다. 모형의 기회 g는 R과 동일한 기준 노선/약속/초기조건에서 구성한다. 고정 정책 교통 검증 단계에서 먼저 비교하고, 배차를 변경한 정책 비교는 다음 단계로 둔다. 모형과 관측의 평가모집단이 다르면 이를 절대 확률 오차로 읽지 않는다.

도로 지연은 출발/도로 도착 사건 기준, 작지 OTIF는 작업 종료 기준의 별도 지표. 납품 약속이 지평 안에 있고 도착하지 않은 경우, 지각 여부가 이미 확정되면 지각으로 기록하며 로그 단절 등으로 여부를 판정할 수 없다면 unknown으로 별도 보고한다. 완료된 차량 이동만 분모에 넣지 않는다.

$$
BS=\frac{1}{N}\sum_g(\hat p_g-J_g)^2 .
$$

Brier score의 이진 사건 적용(무차원, 작을수록 좋음). J_g는 실현 여부, p_g는 사전에 발행된 예측. N은 확인 가능한 동일 기회 수. 점수는 보정과 분해능을 함께 평가하는 지표이며 위험 과소추정 방향을 단독으로 알려주지 않는다. 배경: T. Gneiting & A. E. Raftery(2007), JASA 102(477), 359–378, https://doi.org/10.1198/016214506000001437 ; 새 공동 스코어 배경 https://doi.org/10.1175/MWR-D-14-00269.1 .

### 11.4 독립의 사전 허용오차 판정

[제안] 허용오차 δ_abs(확률 또는 %p), 필요시 상대 오차 δ_rel, 유의수준 α, 그룹·혼잡 정의 및 블록 길이를 최종 보류 개봉 전에 고정한다. 실제 수치 허용오차는 사용자 판정 계약과 물류 비용이 요구하는 결정 민감도에 따라 정해야 하며 문헌에서 TAKT에 직접 적용할 수 있는 값: not found.

$$
\Delta_I=p_R-p_I,\qquad H_0:\Delta_I\le\delta_{\rm abs},\qquad H_1:\Delta_I>\delta_{\rm abs}.
$$

날짜 또는 연속 날짜 블록으로 짝 재표본화한다. 차량이나 서로 중첩되는 납품쌍을 독립 관측으로 취급하지 않는다. 동일 보류 블록에서 관측과 시뮬레이션의 차이를 함께 재표본화하고, 반복 시뮬레이션 표본오차도 필요시 내부 층으로 포함한다. 블록 부트스트랩의 기반: H. R. Künsch(1989), Annals of Statistics 17(3), 1217–1241, https://doi.org/10.1214/aos/1176347265 (기존 보고서에서 사용한 통계 기반).

| 판정 | 규칙 |
|---|---|
| 독립 기각 | Δ_I의 단측 1-α 하한이 δ_abs보다 큼 |
| 허용오차 내 과소추정으로 확인 | Δ_I의 단측 1-α 상한이 δ_abs 이하. 단 과대추정·다른 지표는 별도 |
| 미판정 | 신뢰구간이 허용오차를 걸치거나 관측 블록 부족, 결측 민감도가 큼 |
| E/F 채택 후보 | 공동 사건 오차 허용범위 내, 주변 보정 및 VS/지연 지속·재현성 통과, 충분한 독립 보류 블록 |

양측 적합까지 요구하면 |p_R-p_M|≤δ_abs에 대한 양측 동등성 판정을 별도로 정의한다. 독립을 기각하지 못했다는 사실만으로 적합성 승인을 하지 않는다. 복수 도로/시간대·공동 그룹을 평가하면 일차 그룹을 고정하고 나머지는 탐색적이거나 사전 다중검정 보정 대상이라고 명시한다.

[수학적 예시, 실측 아님] 독립 모형 추정 0.02, 보류 0.06, δ=0.01일 경우 차이는 0.04다. 짝 블록 단측 하한이 0.02이면 기각, 하한 0.005이고 상한 0.07이면 미판정이다. 숫자는 판정 규칙을 설명하기 위한 가상 값이다.

희귀사건은 충분한 날짜를 요구한다. 서로 독립인 N개의 Bernoulli 기회에서 0건이면 단측 1-α 상한은 1−α^(1/N) (정확한 0건 확률 (1−p)^N에서 유도). 예를 들어 α=0.05이면 N=100에서도 상한 약 2.95%다. 날짜/차량 의존이 있으면 이 단순 계산의 N을 납품쌍 개수로 사용할 수 없다. 혼잡일 유효 표본수와 TAKT 목표 δ에 대한 요구 일수: not found; 사전 검정력 설계가 필요하다.

### 11.5 보류일 개봉 순서

[제안] 다음 단계는 기존 보고서를 대체하는 것이 아니라 경험 결합과 스코어/정보 규칙을 추가한 계약이다.

1. 날짜·연속 주간 이상의 블록을 먼저 훈련/검증/최종 보류로 분리. 겹치는 8.6일 판이 train과 holdout에 동시에 들어가지 않도록 한다. 시간대별 관측마스크 및 날짜 해시 보존.
2. 훈련에서 Q, 인자, 템플릿, 혼잡 정의, 차종과 도로 계층을 적합. 검증에서 모델 복잡도, 갱신주기, 보정, δ·표본수 계획 결정. 사건 발생을 전체 날짜에서 대표하는 표본과 의도적으로 혼잡한 스트레스 표본을 구분.
3. 최종 보류 R: 당시 교통장을 재생하고 출발시각은 실제 시나리오 재귀로 이동. 실제 GPS가 있으면 도로 링크·게이트와 수령 완료를 먼저 정합. 센서 평균과 실제 궤적은 구분.
4. 고정 dispatch에서 I/E/F를 동일 주변모형·기회·조건·세계 키로 비교. 관측된 전체 벡터의 주변 분위수/TTTR, lagged co-exceedance, ES/VS, 공동 지각의 단측 기각 규칙을 적용.
5. 교통 모형 판정 후 정책 A/B를 각 모형에서 같은 외생 세계로 짝비교. 기존 비용/OTIF/법적 제약 계약을 유지하고 종료 미결·누적 지각을 진단. 새로운 정책을 보류일 점수에 맞춰 반복 조정하면 새 보류일 필요.
6. 다른 국가 판으로 이동 시 모수 검증은 재수행. 자료 부족 시 synthetic stress 또는 외부 벤치마크 단계로 표시.

출처/원리: https://doi.org/10.1002/qj.4436 ; https://doi.org/10.1175/MWR-D-14-00269.1 ; https://doi.org/10.1007/s10288-021-00476-z ; https://github.com/iarai/NeurIPS2022-traffic4cast ; https://doi.org/10.1214/aos/1176347265 . 이 절의 구체 판정 계약은 TAKT에 맞춘 제안이며 실제 보류일 실험 완료 결과는 아니다.

## 12. 구현 선택 및 미해결 사항

### 12.1 최소 모듈 계약

[제안] TrafficWorld는 실제 교통장을, ForecastView는 발행시각에 따라 잘린 관측/예측을, RoutePlan은 계획 행렬/경로를, DES는 물자와 자원 전파를 책임진다. 모델별로 아래 필드를 동일 인터페이스에 연결한다.

| 모듈 | 추가 필드/기능 |
|---|---|
| ScenarioManifest | fit_split_hash, scenario_id, template_block_ids, member_weight, model_version, calibration_version, regime_model_version, calendar_anchor |
| TrafficWorld | link/time→realized state, observed_mask, common shock ID, reset/checkpoint semantics |
| ForecastView | as_of, issue_time, lead_time, ensemble_id, observed_to, Q version, data availability lag |
| TripEvent | planned vs actual entry/exit, predecessor_trip_id, road event ID, gate/dock/unload timestamp, cancellation/unknown |
| Validation | group/denominator, joint_threshold, congestion strata, ES/VS pair definitions, delta_abs, alpha, block ID, reject rule |

개략 실행:

    fit_train_only_margins_and_templates()
    freeze_validation_contract()
    worlds = load_or_generate_whole_traffic_fields(model, paired_seed)
    for world in worlds:
        state = restore_initial_state()
        while physical_time < horizon:
            view = public_observations_as_of(physical_time)
            action = dispatch(state, view)
            execute_action_and_read_world_at_actual_link_entry_time()
            update_vehicles_docks_inventory_and_costs()
        record_joint_delivery_events_and_end_state()
    compare_fixed_policy_against_held_out_replay()
    compare_candidate_policies_only_after_traffic_model_verdict()

교통장 난수는 seed + 세계ID + 시간/링크/회랑 ID를 안정적으로 키로 사용한다. E는 날짜 블록/멤버의 순위를 일괄 저장한다. 상태 스냅숏에서 교통 상태 또는 manifest로부터의 완전 복원 여부를 시험한다. 이는 본 보고서 설계이며 저장소 코드가 이미 이 인터페이스를 갖추었다는 주장은 아니다. 근거: 기상 공동 세계 및 순위 결합 https://doi.org/10.1038/s41586-024-08252-9 ; https://doi.org/10.1002/qj.4436 ; 항공 계측 https://www.bts.gov/explore-topics-and-geography/modes/aviation/number-40-technical-directive-reporting-time .

### 12.2 채택/보류/비채택

| 항목 | 판정 |
|---|---|
| 경험 순위 E 및 동일 주변 I-perm 대조군 | 즉시 연구 설계에 추가. 현지 실측 없이는 성능 채택 보류 |
| F의 상태/지연 확장 | 단순 F/E의 보류 실패 양상이 있는 경우에 한하여 검증 |
| 출발 정보 계약, 계획/실현 분리 및 전파 로그 | 즉시 계측 명세에 추가 |
| VS·공동 초과·사전 허용오차 기각 | 보류 실험 계약에 추가 |
| ACI | 예측구간 적응 감시 후보. 공동 위험 정답 대체 불가 |
| 기상/교통 확산모형 | 장기 연구 후보. 복잡한 모델이 기본값일 필요 없음 |
| 외국 TTTR/상관/기상 또는 항공 지연 값 이식 | 금지. 외부 비교와 구조 검증만 |
| 현행 장부를 바꾸면서 교통모형 성능 판단 | 금지. 별도 진단 장부/후속 연구 |

### 12.3 not found 및 조사 한계

- 5개 대상 지역의 동일 기준 장기간 트럭 실현 GPS·납품 약속·수령 완료 자료: not found.
- 각 지역 시간대/도로 종류별 동일 해상도의 트럭 TTTR 및 조건부 상관, 사고 지속시간/상위 꼬리 공동 확률: not found. 뒤스부르크 연구는 지도 OD 추정, Washington TTTR은 주 전체, 영국은 주로 평균 속도/지연으로 목적이 다름.
- 최근 FHWA FMT 시각화의 정확한 시간대×도로등급×회랑 수치표와 Spartanburg 대상 값: not found(대시보드/필터 설명 확인, 원자료 추출 미수행).
- 데이터가 충분한 TAKT에서 E/F/F+ 중 가장 좋은 모형, 적정 멤버 수, 검정력에 필요한 현지 일수, δ_abs와 δ_rel, 최적 슬롯 폭, gamma, phi/lambda/ell: not found.
- 기상 자료에서 자동차 물류 도로 지연을 환산하는 보편적인 반응함수: not found.
- 검증된 현행 TAKT 구현/보류일 재생 성과 및 실제 비용 개선율: not found.
- 원문 열람: Bomboi 등(2022), Lakatos 등(2023)의 공개 본문, GenCast Nature 본문, Zhang/Zheng(2025) 공개 본문, FHWA seed 2개와 Amazon seed, FHWA/ECMWF/영국/BTS/EUROCONTROL/Valhalla HTML 문서를 확인했다. Tan 등 전력 연구 및 González 등 제어 연구는 출판사 본문 열기 제한 때문에 공식 기관 기록·저자 초록 및 공개 서지 범위에 의존했다. Carvalho 등은 최종판 초록 및 수락본 기관 레코드를 확인했으나 전체 본문을 재분석하지 않았다. ATAP 수치와 CFR 세부 규칙은 기존 보고서의 근거를 교차 참조했다. Traffic4cast README와 관련 연구 소개는 웹 검색에서 반환된 공개 설명 범위를 사용했다. 다운로드, PDF 표 눈금 추정 및 자료 재계산은 하지 않았다.
- 설계 선택의 공개: E 팔의 동일 분위수 격자, 공통 위험 그룹의 제안, 단계 순서, 상태 확장, ES/VS 비교 및 신뢰구간 기각 규칙은 사용자 확정이 아니라 이번 보고서의 연구 제안. 실측 수치를 임의로 보충하지 않았다.

## 13. 최종 요약: 이 시각에서 TAKT에 추가하는 것 → 근거

| 추가/변경 권고 | 직접 지원 원문 |
|---|---|
| 상관을 무시하는 경로 가능성 평가 대신 개별·묶음·다발 지각 사건을 구분 | https://doi.org/10.1007/s10288-021-00476-z |
| 기존 F 외에 경험 순위 결합 E, 주변분포 동일 I-perm 기준선 | https://doi.org/10.1002/qj.4436 ; https://arxiv.org/abs/2206.10237 |
| 상태/전파 시차별 공통 충격은 F 실패 시 검증 | https://doi.org/10.1016/j.ijepes.2021.106955 ; https://doi.org/10.3390/su152316536 |
| 도로 외생 충격과 차량·도크·BOM 연쇄 지연을 분리, 계획/실현/미결 기록 | https://www.eurocontrol.int/publication/eurocontrol-data-snapshot-44-causes-flight-delays ; https://www.bts.gov/explore-topics-and-geography/modes/aviation/number-40-technical-directive-reporting-time ; https://doi.org/10.1093/qje/qjaa044 |
| 발행시각 기반 비예견성 및 구간 보정 감시 | https://doi.org/10.1016/j.jfranklin.2023.05.012 ; https://www.jmlr.org/papers/v25/22-1218.html |
| TTTR/도로 등급 자료는 외부 점검, 행렬과 실현 궤적은 별도 | https://www.fhwa.dot.gov/tpm/reporting/state/index.cfm ; https://ops-dr.fhwa.dot.gov/freight/freight_analysis/mobility_trends/instructions.htm ; https://valhalla.github.io/valhalla/api/matrix/ ; https://registry.opendata.aws/amazon-last-mile-challenges/ |
| 공동장 생성 ML은 데이터 확보 후 비교; 2025~2026 운영 기상 사례에서 교훈 | https://doi.org/10.1038/s41586-024-08252-9 ; https://doi.org/10.1007/s40747-025-01949-y ; https://www.ecmwf.int/en/forecasts/datasets/aifs-machine-learning-data |
| 보류일 공동 위험 단측 기각 + ES/VS 및 날짜 블록 불확실성, 미판정 허용 | https://doi.org/10.1175/MWR-D-14-00269.1 ; https://doi.org/10.1002/qj.4436 ; https://doi.org/10.1214/aos/1176347265 |
