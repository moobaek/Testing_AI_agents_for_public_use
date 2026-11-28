---
id: Q112-webgpt-adjacent
question_id: Q112
domain: logistics
source: webgpt-adjacent
title: 지각 비용이 있는 확률적 차량 대수 결정과 한계 이득이 꺾이는 곳
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q112 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q112 보완 연구 — 공간적으로 이동하는 용량, 병목의 이동, 한계 신뢰도, 다중 무릎점 및 순차 실험

조사 기준일: 2026-11-29. 대상: TAKT 자동차 인바운드 물류 판의 차량 대수 선정. 이 보고서는 일반 채팅과 웹 검색으로 작성했다. Deep Research는 사용하지 않았다.

## 0. 범위와 핵심 결론

기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md (master에서 확인한 blob SHA b9939e6a2687981ec95d43a8a1d4116c9f9a632e)는 비용 장부, 인접 차분, CRN, Kneedle, 구간 회귀, SAA, 확률 제약, DRO/CVaR, 순위선택 및 전수 실험을 이미 다룬다. 여기서는 그 결과를 다시 설명하지 않고, 2021~2026년의 인접 분야 연구에서 추가로 가져올 관점을 조사한다. 최신성은 발표일/권호를 구분하며, 사전논문과 동료심사 출판물을 구분한다. 이 조사는 체계적 문헌고찰이나 모든 출판물의 전수 검토는 아니다.

**핵심은 대수 자체보다 '필요한 순간과 위치에서 쓸 수 있는 한계 용량'이다.** 차량 한 대의 효용은 차량이 어디서 대기하는지, 도크와 운전자의 제약이 무엇인지, 추가 차량이 정지와 지각을 실제로 해소하는지에 따라 달라진다. 차량·도크·재배치·예비 계약을 별개 자원으로 보아 상호작용을 검정해야 한다. 무릎점은 여러 병목 후보를 찾는 데 이용하고, 돈과 신뢰도의 판단은 각각 독립적으로 내린다. 이 제안의 근거는 차량 공유망의 공간적 유동 용량, 다단계 클라우드/캐시의 자원 상호작용 및 전력계통의 한계 공급능력 평가이다.

| 분야 | 이웃 분야에서 얻는 새로운 질문 | 근거 |
|---|---|---|
| 공유차량·대기행렬 | 총 유휴차가 있어도 필요한 위치에서 쓸 수 없는가? | Benjaafar, Wu, Liu, Gunnarsson (2022), Management Science, https://doi.org/10.1287/mnsc.2021.3957 |
| 클라우드·제어 | 평균 이용률이 아닌 최종 서비스의 연쇄 지연을 보고 어떤 자원을 추가할지 정하는가? | Zhang, Hua, Zhou, Suh, Delimitrou (2021), ASPLOS, https://doi.org/10.1145/3445814.3446693 |
| 전력·경제 | 평균 용량 가치와 한계 신뢰도 기여를 따로 평가하는가? | Pham, Cole, Gagnon (2024), NREL 기술보고서, https://doi.org/10.2172/2478444 ; PJM 2026 설명자료 https://learn.pjm.com/-/media/DotCom/about-pjm/newsroom/fact-sheets/elcc-measures-capacity-contribution-of-renewable-and-storage-resources.ashx |
| 컴퓨터 저장장치 | 복수 무릎점과 급변 후 평탄 구간을 구분하는가? | Estro et al. (2024), Performance Evaluation, https://doi.org/10.1016/j.peva.2024.102410 ; Antunes et al. (2025), SoftwareX, https://doi.org/10.1016/j.softx.2025.102161 |
| 통계·ML | 다음 실험을 어디서 어떤 시드로 실행하며, 언제 멈출 것인가? | Howard et al. (2021), Annals of Statistics, https://doi.org/10.1214/20-AOS1991 ; Pearce et al. (2022), Operations Research, https://doi.org/10.1287/opre.2021.2208 |
| 소매·수송 경제학 | 확률적 수요를 평균으로 축약하면 얼마나 잘못된 용량을 확보하는가? | Rojas, Larrain, Klapp, Banerjee (2026), Optimization Online 사전논문, https://optimization-online.org/2026/03/a-newsvendor-model-for-last-mile-fleet-sizing/ |

증거 구분: (i) 특정 가정 아래 수학적으로 증명된 결과는 [확립·조건부], (ii) 저자들의 사례 실험 수치는 [사례], (iii) 이 보고서가 설계한 TAKT 적용은 [제안], (iv) 실증 자료/전이 근거가 없는 곳은 not found로 표시한다. 외부 사례의 개선율은 우리 판의 목표값이나 성공 확률이 아니다.

## 1. (a) 운영적 정의: 대수, 배치, 가동 가능 용량의 구별

[내부 전제] 00-PROJECT-BRIEF.md (2026-11-28)에는 Leipzig 기준 29대, 종료 H=24,780틱, 30초/틱, 29→40대의 평균 가치 2.16 비용단위/(추가 차량·틱), 40대 순절감 방향 불확실, 빈 복귀 제거 후 도크 대기 약 1.7배라는 잠정 요약이 있다. 외부 URL 및 이 보고서에서 직접 확인한 시드별 원자료: not found. 이는 현행 사업장 실측치가 아니다. 기존 보고서와 마찬가지로 미완료 작지의 발생 지각비 누락을 보정한 평가 장부를 전제로 한다. 보정 여부 자체가 연구의 독립 변수는 아니며, 원장 검증 이전에는 경제적 규모를 판정하지 않는다. 관련 내부 일반 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md .

[제안] 두 시간尺度의 결정을 분리한다.

| 기호 | 정의 | 단위 / 정보 |
|---|---|---|
| $n$ | 사전 확보한 차량 총수 | 대, 실행 전에 고정 |
| $x_g$ | 최초 거점 $g$에 할당한 차량 수 | 대, $\sum_g x_g=n$ |
| $d_g$ | 거점의 동시 도크 서비스 슬롯 수 | 슬롯 |
| $u_t$ | 실제로 활성화한 예비 차량/외주 계약 | 대 또는 계약 건, 관측 후 결정 |
| $a_{g,t}(w)$ | 시각 t에 거점 g에서 앞으로 w틱 안에 합법적으로 특정 유형의 운반을 시작할 수 있는 차량 수 | 대, 의사결정 시점의 추정 |
| $q_{g,t}$ | 보충 요청 대기열 | 건; 실제 적재 필요량과 별도 |
| $\pi$ | 배차·빈 복귀·재배치·예비 호출 정책 | 관측 기반 규칙 |
| $\xi_s$ | s번째 외생 시나리오 | 확률 표본 |
| $C(n,d,\pi,\xi_s)$ | 동일 H 동안의 보정 총비용 | CU/실행 |
| $L(n,d,\pi,\xi_s)$ | 정지 및 발생 지각 비용의 합 | CU/실행 |

$a_{g,t}(w)$의 계산은 관측된 위치·적재·현재 운전시간·확정 도크 예약·계약 리드타임으로 한다. 완전한 미래 교통 실현값을 사용하면 운영상 가용성이 아닌 사후 오라클 지표다. 같은 차량이 여러 거점의 가용 후보에 동시에 포함될 수 있으므로 거점별 $a$를 합산해 전체 가용 차량이라고 부르지 않는다. 필요하면 차량–요청 이분 매칭을 계산한다. 초기 재고, 작지 발행과 납기, BOM, 차량 유형, 법규 및 평가 코호트를 동일하게 유지한다. 차량 구입이나 임대 결정을 실행 중 즉시 내리는 것으로 가정하지 않는다. 공간과 운영 시점 분리의 근거: https://doi.org/10.1287/mnsc.2021.3957 ; https://optimization-online.org/2026/03/a-newsvendor-model-for-last-mile-fleet-sizing/ .

대수 비교의 최소 인터페이스는 다음과 같다. $D_s(n)=C(n,\xi_s)-C(n+1,\xi_s)$이면 양수는 추가 1대의 순절감이다. $R$개의 독립 외생 시나리오를 쓰되 동일 시나리오 안에서는 짝을 유지한다. 정의에 의한 항등식이며 단순 평균값을 새로운 배차의 점수로 사용하는 것은 아니다. 기존 보고서의 장부 및 통계 정의를 유지하고, 다음 절의 설명 변수와 실험을 추가한다.

## 2. (b) 공유차량·모빌리티: 위치 유동과 닫힌 대기행렬

### 2.1 위치 불균형을 용량으로 계산하는 2021~2022년 연구

Benjaafar, Wu, Liu, Gunnarsson, 'Dimensioning On-Demand Vehicle Sharing Systems', Management Science 68(2), 1218–1232, 2022 (온라인 공개 2021-03-15). 출판사 https://doi.org/10.1287/mnsc.2021.3957 ; 대학 공개 저자 수락 원고 https://ira.lib.polyu.edu.hk/bitstream/10397/89691/1/Benjaafar_Dimensioning_On-Demand_Vehicle.pdf ; 메타데이터 https://ira.lib.polyu.edu.hk/handle/10397/89691?mode=simple .

[확립·조건부] 연구는 차량 수가 보존되는 닫힌 네트워크를 분석한다. 저자 원고 §3에서 $K$는 전체 차량, $N$은 거점 수, $\lambda_i$는 i 거점의 포아송 대여 요청률(건/시간), $p_{ij}$는 i에서 출발한 차량이 j로 돌아오는 확률, $1/\mu_{ij}$는 평균 대여시간(시간), $X_i$는 거점 유휴차, $Y_{ij}$는 이동 중 차량이다. 균형 조건은

$$
\lambda_i=\sum_j\lambda_jp_{ji},\qquad
\sum_jp_{ij}=1,\qquad
\sum_i X_i+\sum_{i,j}Y_{ij}=K .
$$

고정 전이확률, 가정된 서비스 분포·서비스 규율 및 정상상태 아래 BCMP 네트워크의 상태 확률을 다음과 같이 표현한다(원문 식 1).

$$
P(X=x,Y=y)=G^{-1}
\prod_i(\nu_i/\lambda_i)^{x_i}
\prod_{i,j}(\nu_{ij}/\mu_{ij})^{y_{ij}}/y_{ij}!.
$$

여기서 $G$는 정규화 상수, $\nu_i,\nu_{ij}$는 트래픽 방정식의 상대 방문률(동일한 시간 단위 기준으로 스케일된 양)이다. 거점 서비스율은 해당 거점에 요청이 왔을 때 차량이 있는 확률이며, 원모형의 포아송 도착에서는 $1-P(X_i=0)$로 해석할 수 있다. 원모형은 차량이 없으면 고객이 즉시 떠나는 손실 시스템이지 작지 대기·재고 네트워크가 아니다. 저자들은 목표 서비스율 $\alpha$를 달성하는 대수의 상하한과 근사식을 제시한다. 균형·기약 네트워크의 근사식에서 공간 유동에 대응하는 별도 항 $(N-1)\alpha/(1-\alpha)$가 나타난다(원문 §6, 식 15 및 예제). 불균형이면 특정 서비스 목표가 차량 추가만으로 달성 불가능할 수도 있다(§7). 이 결과는 원모형에 대한 것만 확립되어 있다.

[제안] 우리 시뮬레이션에서는 공급자/허브/부품공장/조립공장의 차량 위치와 실제 보충 요청을 함께 계측한다.

$$
Z_{g,s}(n)=
\frac{\sum_{r\in \mathcal R_{g,s}}1\{a_{g,t_r}(w_r)=0\}}
{|\mathcal R_{g,s}|}.
$$

$\mathcal R_{g,s}$는 거점 g의 운반 요청 집합, $t_r$는 요청 발생 틱, $w_r$는 그 요청의 허용 준비 시간(틱); $Z$는 요청 기반 무가용 비율. 빈 집합은 NA로 표시한다. 요청 생성 자체가 정책별로 다르면 외생 수요 기반 공통 요청 코호트와 내생 배차 요청 코호트를 따로 제시한다. 총 유휴차가 있는 상태에서도 $Z$가 높으면 단순 증차 이외에 배치·재배치 개선을 우선 시험할 가치가 있다. 총 유휴차가 없고 $Z$가 낮다면 높은 이용률 자체가 반드시 결함은 아니다.

차량 보존식의 각 상태를 운전·적재·도크 대기·휴식·정비·가용 대기로 확장하여 분할하고, 재배치로 인한 공차 이동은 따로 기록한다. 추가 가용 차량 수와 차량-시간 손실 중복 집계를 금지한다. 원문에서 얻은 공간 완충의 개념은 전이할 수 있지만 포아송/즉시 손실/정상상태에 기반한 대수 근사식이나 $(N-1)\alpha/(1-\alpha)$를 TAKT에 직접 대입할 근거는 not found. BOM 상보성, 운전시간 제한, 유한 종료, 도크 경합을 기존 DES에서 보존해야 한다.

### 2.2 공유차량 수요 밀도와 혼잡 피드백

- Ihab Kaddoura, Tilmann Schlenther (2021), Procedia Computer Science 184, 674–679, 'The impact of trip density on the fleet size and pooling rate of ride-hailing services: A simulation study'. https://doi.org/10.1016/j.procs.2021.03.084 ; 대학 공개 저장소 https://depositonce.tu-berlin.de/items/876d27f1-58ca-4f94-a251-78a090241015 . [사례] 베를린과 독일 농촌 Vulkaneifel의 모의실험에서 대기시간의 90%를 10분 미만으로 유지하도록 차량 수를 조절했다. 연구의 결론은 밀도와 필요 대수/합승 편익이 비선형적으로 관계되므로 작은 인구 표본의 결과를 단순 비례 확대하면 왜곡될 수 있다는 것이다. 이 수치는 서비스 목표이지 보편적 최적 이용률이 아니다.
- Jie Yang, Michael W. Levin, Lu Hu, Haobin Li, Yangsheng Jiang (2023), Transportation Research Part C 152, 104172. https://doi.org/10.1016/j.trc.2023.104172 ; 출판사 초록/하이라이트 https://www.sciencedirect.com/science/article/pii/S0968090X23001614 . [사례·초록 수준] 전기 자율 모빌리티와 충전 인프라 설계에서 혼잡을 무시하면 해당 연구의 사례에서 긴 배정 대기로 일일 수요 최대 14%가 미충족될 수 있다고 보고한다. 완전한 원문 접근은 제한되었으므로 분모의 세부 계산/신뢰구간은 not found.
- Qiaochu Fan, J. Theresia van Essen, Gonçalo H. A. Correia (2024), European Journal of Operational Research 315(3), 879–898. https://doi.org/10.1016/j.ejor.2024.01.017 ; https://www.sciencedirect.com/science/article/pii/S0377221724000365 . [사례·초록 수준] 상위 문제는 차량 구성과 이익, 하위 문제는 경로·내생 혼잡을 다루며, Delft 사례에서 최적 혼합 차량 수가 비용 구조와 주차 거점 위치에 민감했다.

[제안] 우리 판의 고객 밀도 대용량은 단순 공장 개수가 아니라 시간창 내 보충 수요의 공간 밀도, 평균 왕복 운행시간, 운전 가능한 창의 중첩, 도크 슬롯 및 공동 배송 가능성으로 구성한다. Leipzig의 대수/공장 수 비율을 Asan이나 Mikawa에 곱하지 않는다. 실험에서는 동일 대수의 허브 귀환/머무름 정책과 함께 각 거점 $Z_g$, 빈 이동, 운전 가능성, 도크 대기 및 하류 정지비를 보고한다. 도로 용량이 모델에 내생적으로 구현되지 않았다면 도로 혼잡의 결과를 주장할 수 없다. 차량 추가로 수요가 변하는 공유 모빌리티 시장 모형은 외생 작지 수요가 고정된 제조 물류에 그대로 전이하지 않는다.

## 3. (b) 클라우드·제어·병원: 평균 이용률보다 병목 상호작용과 실제 서비스

### 3.1 연쇄 지연을 예측해 자원을 조절하는 클라우드

Yanqi Zhang, Weizhe Hua, Zhuangzhuang Zhou, G. Edward Suh, Christina Delimitrou (2021), 'Sinan: ML-Based and QoS-Aware Resource Management for Cloud Microservices', ASPLOS, 167–181. https://doi.org/10.1145/3445814.3446693 ; 저자 공개 원문 https://people.csail.mit.edu/delimitrou/papers/2021.asplos.sinan.pdf .

[사례] 호출 그래프의 연쇄 지연을 고려해 CPU를 할당한다. 단기 성능을 CNN으로, 대기열이 쌓이며 나타나는 장기 QoS 위반을 boosted trees로 예측한다. DeathStarBench 호텔 예약 및 소셜 네트워크를 실험했으며 저자들은 QoS를 지키는 대안과 비교한 자원 절감의 평균/최댓값을 호텔 예약 25.9%/46.0%, 소셜 네트워크 59.0%/68.1%로 보고한다(논문 §1, §5). 이는 실험 워크로드와 비교 기준에 종속된 CPU 할당 절감이며 트럭 절감률은 아니다. §5의 1초 의사결정 주기 및 5초 예측 문제 역시 우리 차량의 운행 리드타임에 적용할 수 없다. 원장 결과의 예측이 실제로 잘 맞는지 따로 검사해야 한다.

[제안] 동일한 정지·지각 장부를 기준으로 차량 수와 도크의 상호작용을 2×2 요인 실험으로 직접 계측한다. 도크 확장 비용을 포함한 경제용 $C$와 성능용 $L$ 모두에서 계산하되 성능용 다음 식을 우선 진단한다.

$$
I_s(n,d)=
[L(n,d,s)-L(n+1,d,s)]
-
[L(n,d+1,s)-L(n+1,d+1,s)].
$$

$d$는 변경 대상으로 사전 선정한 한 거점의 동시 처리 슬롯 수(다른 슬롯 고정), 단위는 CU/실행이다. $I_s<0$이면 이 실험점에서 슬롯을 늘린 뒤 차량 한 대의 편익이 더 커졌다(상보성 방향). $I_s>0$이면 슬롯을 늘린 뒤 차량의 추가 편익이 작아졌다(대체성 방향). 추론 단위는 네 팔을 한데 묶은 시드다. 이산 혼합차분의 부호 해석은 자체 유도이며, Sinan의 결과를 재현한 식은 아니다. 해당 증거가 있는 지점에 한하여 도크/트럭의 동시 조정을 검토한다. 대수 변화와 함께 배차 정책이 다른 결과를 내는 것은 정상이나, 배차 규칙 자체를 바꾸는 팔은 따로 둔다.

[제안] 재고가 부족한 공장-품목에서 최초 소비까지 남은 시간, 공급 임무의 합법 도착 가능 시간, 상위 공장의 BOM 결품 조합, 차량 및 도크 대기 시간의 그래프를 관측 입력으로 삼는 대리모형도 시험할 수 있다. 예측 모델은 차량 수·도크 수의 후보 압축에만 쓰고 봉인 DES에서 최종 장부를 검증한다. 수치 회귀 오차뿐 아니라 최적 후보 누락률, 한계차분 부호 오류, OTIF 위반을 통과시킨 비율을 측정한다. 실제 학습 데이터와 GNN/CNN의 개선율: not found.

### 3.2 자동 규모 제어의 히스테리시스와 예비차

Kubernetes 공식 Horizontal Pod Autoscaler(HPA) 문서는 현재 복제 수 $r$, 관측 지표 $m$, 목표 지표 $m^*$에 대한 기본 제어식을

$$
r_{\rm desired}=\left\lceil r m/m^*\right\rceil
$$

로 정의한다. 최신 공식 문서에는 0.1의 기본 허용오차, 축소 시 300초의 안정화 창 등과 준비되지 않은 Pod/누락 지표의 보수적 처리도 설명되어 있다. 출처: https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/ ; v1.36 API https://v1-36.docs.kubernetes.io/docs/reference/kubernetes-api/autoscaling/horizontal-pod-autoscaler-v2/ . [공식 실무] 이는 특정 자원의 관측 지표에 기반한 제어이며, 규모가 커지면 지표가 개선되는 적절한 관계를 전제로 한다. CPU 80% 등의 기본값이나 300초 창을 차량에 복사하지 않는다.

[제안] 상시 보유 차량 $n$은 연구 기간 중 고정하고, 예비 차량 계약 상한 $U$와 호출 $u_t$만 움직이는 별도 실험을 둔다. 예비차는 호출 시점 이후 $\ell$틱 후 가용하며 실제 계약비·운전자·거점 및 최소 계약 기간을 적용한다.

$$
0\le u_t\le U,\quad
u_t=\pi_{\rm reserve}(\mathcal I_t),\quad
\text{가용 시각}\ge t+\ell .
$$

$\ell$은 도착 리드타임(틱)이며 확률 변수일 수도 있다. 실제 계약비와 $\ell$의 공개 범위는 not found. 호출 조건은 향후 결품 위험 예측치 $r_t$가 상한 $r_{\rm up}$을 넘는 경우, 해제는 $r_t<r_{\rm down}$인 상태가 사전 결정한 $h$틱 지속되고 현재 운반이 종료된 경우로 설계한다($r_{\rm down}<r_{\rm up}$). 임계값은 파일럿에서만 조정한다. 동적 운용이 불가능하면 실험을 제외한다. 근거는 공식 HPA의 서로 다른 확대/축소 안정화 관례와 Sinan의 서비스 제약 기반 제어이지 물류에 대해 검증된 특정 임계값은 아니다.

### 3.3 다른 서비스 부문의 자원 묶음

병원 자원 계획에서도 대기열의 한 자원만 늘리는 대신 의료진 및 병상을 함께 선택하고 스케줄 규칙별로 DES 검증하는 설계가 보고되었다. 'Simulation-based optimisation approach to improve emergency department resource planning: A case study of Tunisian hospital' (2022), International Journal of Health Planning and Management 37(5), 2727–2751, https://doi.org/10.1002/hpm.3499 ; https://onlinelibrary.wiley.com/doi/full/10.1002/hpm.3499 . [사례·출판사 초록] 확률적 혼합정수 모형의 SAA 결과를 환자 스케줄링 DES로 평가했다. 이 검색에서 전체 저자명 및 상세 자원별 수치의 검증은 not found. 저자 데이터는 프라이버시·윤리 제한으로 비공개다. 환자 중증도나 안전 의사결정을 제조의 금전 비용으로 대체할 수 없다. 이 출처는 여러 자원을 조합하여 서비스를 평가하는 설계의 보조 근거로만 쓴다.

## 4. (b) 전력계통·경제학: 평균 가치 대신 한계 신뢰도 기여

### 4.1 ELCC의 운영적 의미와 2024~2026년 변화

EPRI의 공식 자원 적정성 설명은 ELCC(Effective Load Carrying Capability)를 자원을 추가했을 때 이전 신뢰도 수준을 유지하면서 감당할 수 있는 추가 부하로 정의한다. https://msites.epri.com/resource-adequacy/resource-acredidation/resource-accreditation-methods .

An Pham, Wesley Cole, Pieter Gagnon (2024), 'Average and Marginal Capacity Credit Values of Renewable Energy and Battery Storage in the United States Power System', NREL/TP-7A40-89587, https://doi.org/10.2172/2478444 ; 공식 연구 요약 https://research-hub.nlr.gov/en/publications/average-and-marginal-capacity-credit-values-of-renewable-energy-a/ . [사례·공식 연구 요약] 미국 전력망의 2026~2050년 모형 시나리오에서 태양광 등 자원의 평균 및 한계 용량 기여가 지역·자원 구성에 따라 다르고, 해상풍력을 제외한 다른 재생 자원들은 평균 기여가 한계 기여보다 높은 경향을 보고했다. 배터리의 중요 시간대 방전 능력도 평가했다. 이는 미래 시나리오 연구이지 2050년 실측 자료가 아니다.

PJM의 2026-04-20 설명자료에 따르면 FERC가 2024년 1월 모든 자원에 대한 PJM 한계 ELCC 방식을 수용했고, 2025/26 공급연도에 적용했다. 중요한 시간대의 자원 가용성과 상관된 고장, 자원 조합에 따른 상보·상쇄를 고려한다. https://learn.pjm.com/-/media/DotCom/about-pjm/newsroom/fact-sheets/elcc-measures-capacity-contribution-of-renewable-and-storage-resources.ashx . [산업 적용 사례] 이것은 PJM의 시장 제도이지 제조업 표준이 아니다. Todd Aagaard, Andrew N. Kleit (2023), Utilities Policy, article 101654, https://doi.org/10.1016/j.jup.2023.101654 ; https://www.sciencedirect.com/science/article/pii/S0957178723001662 의 공개 초록은 평균/한계 방식에 경제 효율성 및 이해관계상 논쟁이 있음을 설명한다. 정책상 공정한 보상 기준과 시스템의 최적 신규 투자 기준은 서로 다를 수 있다. 원문 전체 접근이 제한되었으므로 세부 모형의 정량 결과는 not found.

### 4.2 TAKT의 신뢰도 지표와 수요 여유 (자체 제안)

현재 평가 장부의 정지비는 위험의 금전적 합이며, 다음 보조 지표로 물리적 위험을 별도로 볼 수 있다.

$$
R_{\rm duration}(n)=E\left[\Delta t\sum_{t=0}^{H-1}\sum_p I_{p,t}(n,\xi)\right],\quad
R_{\rm any}(n)=P\left(\sum_{t,p} I_{p,t}>0\right).
$$

$I_{p,t}$는 수요가 있고 라인이 생산 시작 가능한데 자재가 부족한 경우 1, $\Delta t=0.5$분/틱, 첫 값은 공장·분/실행, 둘째는 무차원 확률이다. 서로 다른 공장의 동시 정지를 합하므로 전체 시스템 정지의 달력 시간과는 다르다. 추가로 미완료 납기 도래 수량 및 정시율을 분리한다. 시간별 수량 부족을 계산하려면 부족 수량과 분모의 정의부터 확정해야 하므로 그 실측 자료는 not found.

ELCC를 참고해 추가 차량의 '등신뢰 수요 여유'를 정의할 수 있다. 기존 외생 최종 수요 벡터를 시간/품목별 공통 규칙에 따라 배수 $\gamma$로 조정하는 시나리오 가족을 사전에 정의한다. 수량의 정수화도 규칙에 포함하며 같은 시드의 외생 충격을 유지한다. 위험 측도 $R(n,\gamma)$는 예컨대 정지 공장·분/실행이다. 기준 $R_0=R(n,1)$.

$$
E_n=\sup\{\gamma-1:\gamma\in[1,\gamma_{\max}],\
R(n+1,\gamma)\le R_0\}.
$$

$E_n$은 기준 수요 대비 추가 수요 비율이며 CU가 아니다. 집합이 비면 '미충족', 상한까지 충족하면 '상한 이상 후보'로 표시한다. 위험이 단조적이라는 근거가 없다면 최초 위반점이나 전 구간 검사를 정의하고 중간에 생기는 불가능 구간을 건너뛰지 않는다. 시험에서 추정할 때는 동일 시드의 $R(n+1,\gamma)-R(n,1)$에 대한 불확실성을 함께 계산한다. 추정된 $E_n$은 실제 수요 증가를 승인하는 결정과 구분한다.

이 지표는 경제적 최적 대수와 별개다. 기존 대수의 평균 CU/차량·틱이 신규 차량의 국소 절감이나 고위험 시간의 신뢰도 개선을 뜻하지 않는다. 차량의 최대 적재량과 실제 고위험 시점의 운반능력도 다르다. 기후/부하와 발전량 상관관계의 개념을 공장들의 동시 소비 증가, 공통 교통 지연 및 도크 정체로 전이할 수 있으나, 전력의 LOLE 기준(예: 0.1일/년)이나 전력 MW를 차량 수로 환산하는 근거는 not found. 우리 판에서 ELCC형 시험의 성공 사례 역시 not found.

## 5. (b) 저장장치 캐시: 한 개가 아닌 복수 무릎점과 '절벽' 구분

### 5.1 2023~2025년의 직접적으로 유사한 최근 동향

Tyler Estro, Mário Antunes, Pranav Bhandari, Anshul Gandhi, Geoff Kuenning, Yifei Liu, Carl Waldspurger, Avani Wildani, Erez Zadok (2023), IEEE MASCOTS, 'Guiding Simulations of Multi-Tier Storage Caches Using Knee Detection', 저자 원문 https://www.fsl.cs.sunysb.edu/docs/mtcache/mascots23-mtc.pdf ; 확장 저널 논문 동일 저자 (2024), Performance Evaluation 164, 102410, 'Accelerating multi-tier storage cache simulations using knee detection', https://doi.org/10.1016/j.peva.2024.102410 ; 저자 원문 https://yifei-liu.github.io/files/MTCache-PEVA2024.pdf .

[사례] 캐시 크기와 miss ratio 곡선의 관계는 차량 수와 미충족 비용의 관계에 유사하다. 다단계 캐시는 상위 캐시의 miss가 하위 캐시의 요청 흐름을 바꾸기 때문에 후보 조합의 평가가 비싸다. 저자들은 곡선 간소화, Z-Method 다중 무릎 검출, 후처리 필터를 묶어 유용 후보를 찾았다. 2024 저널 논문은 106개 실제 워크로드에 대해 naïve 방식 대비 평가점 수가 ARC에서 평균 약 5.5배, LRU에서 7.7배 줄었다고 보고했다. 별도 진화 알고리즘 초기화 연구에서 151개 표본, 32,616개 실험과 300만 회 이상의 캐시 시뮬레이션을 평가했고 전체 가속률 34%를 보고했다. 이 개선은 저자들이 정의한 캐시 최적화 실험에 관한 것으로, 차량 시뮬레이션에서 필요한 시드 수 절감의 증거는 아니다. 특히 ARC는 LRU와 달리 반드시 단조 곡선을 갖지 않는다고 설명한다. 우리의 배차 휴리스틱도 이와 유사하게 단조 가정이 깨질 수 있다는 가설을 검사한다.

Mário Antunes, Tyler Estro, Pranav Bhandari, Anshul Gandhi, Geoff Kuenning, Yifei Liu, Carl Waldspurger, Avani Wildani, Erez Zadok (2025), SoftwareX 30, 102161, 'Kneeliverse: A universal knee-detection library for performance curves'. https://doi.org/10.1016/j.softx.2025.102161 ; 원문 https://www.fsl.cs.stonybrook.edu/docs/mtcache/antunes2025softwarex.pdf ; 구현 https://github.com/mariolpantunes/knee . [오픈소스] 단일 무릎 검출기뿐 아니라 Z-Method, 재귀 분할, RDP 전처리 및 후보 필터를 제공한다. 논문에 고정된 버전 1.0의 MIT 라이선스와 캡슐 링크 https://github.com/mariolpantunes/knee/releases/tag/1.0 및 https://github.com/ElsevierSoftwareX/SOFTX-D-24-00437 이 있다. 실제 도입은 해당 버전의 의존성 및 라이선스를 다시 확인하고 진행한다.

### 5.2 이산 Z 점수의 의미와 짝지은 불확실성

[제안] 1대 간격의 $n$에 대해 $\widehat\ell_n=R^{-1}\sum_s L(n,s)$이고,

$$
k_{n,s}=L(n-1,s)-2L(n,s)+L(n+1,s),\qquad
\bar k_n=R^{-1}\sum_s k_{n,s}.
$$

정지·지각 비용이 감소하면서 평탄해지는 지점에서는 $\bar k_n$이 양의 방향으로 커질 수 있다. 단위는 CU/(실행·대²)로 해석한다(대수 간격 1). Z-Method의 핵심 아이디어와 유사하게 곡선 전체의 $\bar k_n$을 표준화한다.

$$
z_n=(\bar k_n-\operatorname{mean}_{j\in J}\bar k_j)/
\operatorname{sd}_{j\in J}(\bar k_j).
$$

$J$는 양 끝점을 제외한 대수 인덱스. 표준편차가 0이면 z는 정의하지 않는다. 원래 Z-Method는 2차 미분값의 이상치 점수와 x/y 간격 필터 및 후처리로 후보를 선택한다(2023 논문 알고리즘 1, 2024 확장 논문). 위 식은 1대 격자에 맞춘 간소화 제안이다. 이 z는 **시드 기반 유의확률이 아니다**. 곡선상 차분들은 서로 종속되며 표준정규 표본이라고 가정할 수 없다.

대수 n을 진짜 무릎이라고 선언하기 전에 $k_{n,s}$의 시드 평균·구간을 보며, 동일 시드의 전체 대수 벡터를 재표집하는 부트스트랩으로 후보 재현율을 계산한다. $\hat P(k)=B^{-1}\sum_{b=1}^B1\{k\in\widehat{\mathcal K}^{(b)}\}$는 B개의 재표집에서 후보 대수 k가 다시 검출된 비율(정식 모수의 신뢰수준이 아님)이다. 동일 데이터에서 검출기와 필터를 사후 선택하지 않는다. 사전 설정한 무릎 허용 오차 ±1대, 최소 점 간격, 정규화 범위, 후보 없음 조건을 사용한다. ±1대는 자체 예시이며 비용상 허용 가능한지는 별도 결정한다.

[제안] 정지비, 발생 지각비, 도크 대기, 거점별 $Z_g$, 순비용의 곡선을 서로 다른 색이나 표로 함께 제시한다. 총 손실 무릎과 개별 공장의 비용 무릎이 일치하지 않을 수 있다. 여러 무릎이 검출되면 차분이 큰 곳과 바로 전후를 전수 평가 후보로 보존한다. 물리적 병목 전환과 노이즈, 원장 절벽, 정책 전환을 구분한다. 무릎 이후에 큰 순절감이 재등장하거나 독립 시험에서 후보가 비용상 열등하면 무릎 기반 가지치기를 폐기한다. 17개 정도의 정수 대수 후보를 전수 검사할 수 있다면 다중 무릎은 우선 설명/진단 도구다. 캐시의 5.5배/7.7배를 TAKT 계산 예산으로 전용할 근거는 not found.

## 6. (b) 통계와 ML: 같은 시드로 어떤 실험을 다음에 수행할 것인가

### 6.1 반복 관측하면서 중단할 때의 통계적 오류

Steven R. Howard, Aaditya Ramdas, Jon McAuliffe, Jasjeet Sekhon (2021), 'Time-uniform, nonparametric, nonasymptotic confidence sequences', Annals of Statistics 49(2), 1055–1080. https://doi.org/10.1214/20-AOS1991 ; 공개 저자 원고 https://arxiv.org/abs/1810.08240 .

[확립·조건부] 신뢰수열(confidence sequence)은 관측 횟수 $r=1,2,\ldots$마다 계산되는 구간 $[L_r,U_r]$에 대해

$$
P(\forall r\ge1:\ \theta\in[L_r,U_r])\ge1-\alpha
$$

가 성립하는 절차다(평균이 고정된 문제의 특수화). 따라서 이론의 가정이 충족되면 원하는 시점에 멈추어도 시간에 대한 동시 보장을 유지한다. 저자들은 여러 비모수적 조건과 경험적 Bernstein 경계 등을 개발했다. 일반 고정 표본 t구간을 매번 계산해 유리해지면 멈추는 방식과 다르다.

[제안·단순 자체 유도] 비용 차이가 사전에 확정된 유계 구간 $D_s(n)\in[a,b]$에 있고 서로 다른 시드의 짝차이가 IID라고 가정하면, 간단한 보수적 대안으로 Hoeffding 부등식과 합집합 상계를 결합한다. $m$개의 사전 고정 인접 차분에 대해 시점 r 및 비교당 오류예산을

$$
\alpha_{j,r}=\frac{\alpha}{m r(r+1)},\quad
h_{j,r}=(b_j-a_j)
\sqrt{\frac{\log(2/\alpha_{j,r})}{2r}}
$$

로 설정한다. $\bar D_{j,r}\pm h_{j,r}$를 쓴다. $\sum_{r\ge1}1/(r(r+1))=1$이므로 전체 시간과 비교에 걸친 실패확률 상계는 $\alpha$이다. $a_j,b_j$는 CU/실행의 물리적/계약상 참 경계이고 관측 최솟값/최댓값을 사후에 끼워 넣으면 보장이 깨진다. 이 식은 Howard 논문의 최적화된 경계를 그대로 복제한 것이 아니라 시간 전체 보장 개념에 대한 단순 보수적 구성이다. 비용 상한의 검증이 불가능하면 이 방법을 적용하지 말고 기존 보고서의 독립 고정 표본 본시험을 사용한다. 유효한 비용 상한, 실제 표본 수 절감: not found.

추가 차량의 최소 의미 절감액 $\delta_C$에 대하여 하한이 $\delta_C$보다 높으면 경제적 이득의 증거, 상한이 $\delta_C$보다 낮으면 요구 이득을 충족하지 못한다는 증거로 기록할 수 있다. 구간이 기준을 포함하면 추가 표본 또는 보류다. 서비스 조건은 별도 동시 오류 예산을 둔다. 적응적으로 탐색한 시드 자료는 탐색에 쓰고 독립 봉인 표본으로 최종 확인한다.

### 6.2 CRN을 입력으로 포함하는 베이지안 최적화

Michael Arthur Leopold Pearce, Matthias Poloczek, Juergen Branke (2022), 'Bayesian Optimization Allowing for Common Random Numbers', Operations Research 70(6), 3457–3472. https://doi.org/10.1287/opre.2021.2208 ; 공개 사전원고 https://arxiv.org/abs/1910.09259 ; 수락 원고 저장소 https://wrap.warwick.ac.uk/id/eprint/157808/ ; 저자 연구 페이지 https://bayesianblog.com/BO-CRN/ .

[방법] 일반 베이지안 최적화가 개별 시뮬레이션 출력을 독립 관측 잡음처럼 취급하면, 같은 시드에서의 공통 충격을 잃을 수 있다. 저자들의 KG-CRN은 시드별 함수와 시드 평균을 Gaussian process로 공동 모델링하여 다음 평가 위치와 시드를 함께 선택한다. 기존 시드를 재사용할지 신규 시드를 뽑을지 선택하는 것이 기여점이다. 저자들은 수치 실험에서 개선을 보고했다. 우리 문제에 대응되는 신뢰 가능한 보편적 개선 비율은 not found.

[제안] 논문 아이디어를 다음의 간소화된 대리모형으로 표현할 수 있다(원문의 전체 커널을 그대로 옮긴 것이 아님).

$$
Y(n,s)=f(n)+e_s(n),\qquad E[e_s(n)\mid n]=0,
$$

$$
\operatorname{Cov}(Y(n,s),Y(n',s'))=
k_f(n,n')+1\{s=s'\}k_e(n,n').
$$

$Y$는 CU/실행, $f$는 모든 외생 시나리오에 대한 기대비용, $k_f,k_e$는 CU² 단위의 양의 준정부호 커널이다. 설명용 모형은 시드 간 독립과 평균화 가능한 시드 효과를 가정하며 실제 공분산 및 정책별 불연속의 적합성은 검사해야 한다. 최소화에 대한 knowledge gradient 개념은 현재 자료 $\mathcal D$에서 posterior mean $m_{\mathcal D}(n)$의 최솟값을 새 관측 후 예상 최솟값과 비교하는 것이다.

$$
KG(n,s)=\min_x m_{\mathcal D}(x)-
E[\min_x m_{\mathcal D\cup\{(n,s,Y)\}}(x)\mid\mathcal D].
$$

$KG$는 CU 단위의 모형 기반 정보가치이며 트럭 한 대의 물리적 절감액과 다르다. 실행 시간이 대수/판에 따라 크게 다르면 평가당 KG를 실행 예상 초로 나누는 별도 휴리스틱을 시험할 수 있다(확립된 TAKT 최적 규칙은 아님). 기존 시드만 끝없이 반복해 시드 편향을 학습하지 않도록 새로운 독립 시나리오를 지속 투입하고, posterior uncertainty와 실제 봉인 시험의 오류를 구분한다.

차량 대수 하나뿐인 좁은 후보 범위에서는 GP 도입이 전수 열거보다 복잡할 수 있다. 차종, 거점 배치, 도크, 예비차, 정책까지 조합이 늘었을 때만 우선 후보 압축기와 계산 예산 배분기로 비교한다. 논문에서의 수학적 성질은 특정 모형 가정 아래 성립하며, GP의 사후구간을 자동으로 실제 빈도주의적 성능 보장이라고 간주하지 않는다.

## 7. (b, c) 경제학의 뉴스벤더와 2026년 연속 근사 연구

### 7.1 확률적 수요가 주는 용량의 비대칭 비용

Benjamín Rojas, Homero Larrain, Mathias A. Klapp, Dipayan Banerjee (2026-03-18), 'A Newsvendor Model for Last-Mile Fleet Sizing', Optimization Online 사전논문(동료심사 저널 게재 확인: not found), https://optimization-online.org/2026/03/a-newsvendor-model-for-last-mile-fleet-sizing/ ; PDF https://optimization-online.org/wp-content/uploads/2026/03/A-Newsvendor-Model-for-Last-Mile-Fleet-Sizing.pdf .

[확립·조건부/사전논문] 이 연구는 무작위 고객 수 $N$과 위치를 고려해 기간당 계약 차량 수 $x$와 미서비스 고객의 페널티를 절충한다. 원문 식 (5), (6), Proposition 1에서 연속 근사된 서비스 수 $\hat Q_N(x)$가 오목·비감소하며 $N$을 넘지 않는 조건 아래 목적식은 볼록하다.

$$
\hat J(x)=cx+pE[(N-\hat Q_N(x))_+]
=cx+pE[N]-pE[\hat Q_N(x)] .
$$

$c$: 차량 1대 계약비(화폐/대·기간), $p$: 미서비스 고객당 페널티(화폐/건), $N$: 고객 요청 수/기간, $\hat Q_N(x)$: 수용되는 요청 수/기간. 내부해에서 미분 가능할 경우 $p E[\hat Q'_N(x)]=c$; 비미분점에서는 목적함수의 부분미분에 0이 포함되는 조건을 사용한다(경계에서는 제약을 별도로 처리). 저자들이 증명한 구조는 제안한 두 연속 근사에 해당하고, 실제 조합 경로 문제나 TAKT의 전체 비용곡선에 대한 증명은 아니다.

특별히 고정 처리량 $q$건/(대·기간), $X$라는 요청 수의 확률 변수, $Q_X(n)=\min(X,qn)$이면 자체 유도로

$$
J(n)=cn+pE[(X-qn)_+],\quad
J(n)-J(n+1)
=pE[\min(q,(X-qn)_+)]-c .
$$

연속화하고 $X$의 분포에 밀도가 있으면 $J'(n)=c-pqP(X>qn)$, 내부해의 분위수 식은 $F_X(qn)=1-c/(pq)$이다($0<c<pq$ 및 적절한 분위수 존재). 정수 대수에서는 이웃을 확인해야 한다. 이 단순식은 다른 변수와 수요 손실이 일정한 경우만 유효하다. TAKT에서는 정지 비용의 차등, 지각 지속시간, 다수 BOM의 상보성, 도크, 차량 휴식, 재고가 있어 $q,p$ 상수 모형이 직접 맞지 않는다. 현행 비용을 고객 1건 미서비스 페널티 하나로 바꾸지 않는다. 뉴스벤더는 빠른 범위 제안과 반증 가능한 근사에만 이용한다.

### 7.2 보고된 수치와 전이 조건

[사례·사전논문] Rojas et al. (2026), §6.1 Table 3, 합성 수요 250·500·1,000건, 차량 작업 시간 3·5·7시간, 서비스 지역 위치 접근시간 0 또는 2.3시간에서 평균 서비스 건수의 연속 근사값을 시뮬레이션과 비교했다. 원문 https://optimization-online.org/wp-content/uploads/2026/03/A-Newsvendor-Model-for-Last-Mile-Fleet-Sizing.pdf .

| 조건 | 위치별 접근시간 가변 모형 MAPE | 접근시간 고정 모형 MAPE |
|---|---:|---:|
| 250건, 3시간, 접근 2.3시간 | 5.50% | 12.98% |
| 500건, 3시간, 접근 2.3시간 | 4.24% | 17.11% |
| 1,000건, 3시간, 접근 2.3시간 | 3.58% | 26.83% |
| 500건, 5시간, 접근 0시간 | 0.44% | 0.44% |
| 500건, 5시간, 접근 2.3시간 | 0.32% | 3.62% |

MAPE의 일반적 정의는 비교 대수 집합 $\mathcal A$에서 $100|\mathcal A|^{-1}\sum_{x\in\mathcal A}|\hat Q(x)-\bar Q_{\rm sim}(x)|/|\bar Q_{\rm sim}(x)|$ (%; 분모가 양수인 점들)이다. 원문의 정확한 0 처리와 비교 대수별 가중치는 이 조사에서 확인되지 않아 not found. 표는 보고된 MAPE를 옮긴 것으로 직접 계산한 것이 아니다. 위치/시간 제약을 무시한 평균 근사가 급격히 부정확해질 수 있다는 사례이며 TAKT의 비용 예측 오차율은 아니다.

이 연구는 평균 수요만으로 풀고 실제 확률 분포에서 재평가하는 결정론적 벤치마크와, 완전정보 및 기간별 사전 정보를 이용하는 벤치마크를 구분한다(§5). 이 구분을 이전 연구의 SAA 실험에 추가한다.

[제안] $n_{\rm EV}$는 미래 수요를 평균으로 대체한 단순 모형에서 선택한 고정 대수, $n_{\rm SP}$는 확률적 모형의 사전 고정 대수, $n_s^{\rm PI}$는 개별 시드의 미래를 모두 본 뒤 선택한 대수라 할 때 동일 평가 분포에서

$$
VSS=E[C(n_{\rm EV},\xi)]-E[C(n_{\rm SP},\xi)],
$$

$$
EVPI=\min_{n\in\mathcal N}E[C(n,\xi)]
-E[\min_{n\in\mathcal N}C(n,\xi)].
$$

단위는 CU/실행. 동일 가능집합에서 정확히 기대비용을 최적화했다면 $VSS\ge0$, $EVPI\ge0$이다. 학습/근사 오차가 있는 선택에서는 추정 VSS가 음수일 수 있다. 유한 표본 안에서 매 시드 최솟값을 취한 낙관적 하한은 운영 가능한 정책이 아니다. 확률계획에서 미래 수요의 불확실성을 모델링하는 가치와, 적시 정보를 추가로 구매하는 가치의 범위를 별도로 알려준다. 실제 VSS/EVPI: not found.

## 8. (c) 수치 비교 요약 및 일반화 금지

| 출처, 연도 | 보고된 수치 또는 설정 | 우리 판에 전이 가능한 것 / 불가능한 것 |
|---|---|---|
| Kaddoura & Schlenther, 2021, Procedia Computer Science https://doi.org/10.1016/j.procs.2021.03.084 | 대기시간의 90%가 10분 미만인 목표로 독일 도시·농촌 비교 | 목표 기반 용량 탐색, 밀도 효과 / 10분과 90% 목표를 OTIF에 복사 금지 |
| Zhang et al., 2021, ASPLOS https://people.csail.mit.edu/delimitrou/papers/2021.asplos.sinan.pdf | CPU 할당 절감 평균 25.9%, 59.0% (두 앱별 QoS 충족 비교) | 하류 최종 서비스 중심 자원 검증 / 트럭 25.9~59% 절감 예측 금지 |
| Benjaafar et al., 2022, Management Science https://doi.org/10.1287/mnsc.2021.3957 | 공간 유동 완충 항 $(N-1)\alpha/(1-\alpha)$ (특정 수학 모형) | 거점별 부족과 평균 용량 차이 / 이론 항을 우리 대수 산출값으로 사용 금지 |
| Yang et al., 2023, TR-C https://doi.org/10.1016/j.trc.2023.104172 | 혼잡 무시 설계의 일일 미충족 수요 최대 14% (초록·하이라이트) | 도크·경로 병목 피드백 / 실제 우리 판 수요 미충족률로 적용 금지 |
| Estro et al., 2024, Performance Evaluation https://doi.org/10.1016/j.peva.2024.102410 | ARC 5.5배·LRU 7.7배 평가점 감소; 별도 실험 34% 가속 | 다중 무릎으로 조합 후보 압축 / 시드 수와 계산시간 절감률 동일하다고 주장 금지 |
| Antunes et al., 2025, SoftwareX https://doi.org/10.1016/j.softx.2025.102161 | 공개 버전 1.0, 여러 검출기와 다중 무릎 | 검출기 교차 점검 / 특정 방법의 보편적 우월성 not found |
| Rojas et al., 2026, Optimization Online https://optimization-online.org/2026/03/a-newsvendor-model-for-last-mile-fleet-sizing/ | 표 3의 가변 모형 최대 5.50%, 고정 모형 최대 26.83% MAPE | 위치·시간 민감도의 범위 / 우리 원장 오차의 보장으로 전용 금지 |
| PJM, 2026 설명자료 https://learn.pjm.com/-/media/DotCom/about-pjm/newsroom/fact-sheets/elcc-measures-capacity-contribution-of-renewable-and-storage-resources.ashx | 2025/26 공급연도부터 한계 ELCC 적용(제도 사실) | 평균/한계 용량 기여를 분리 / 전력 신뢰도 수치, 시장 단가 전용 금지 |

우리 다섯 OEM의 실제 최적 대수, 차량 한 대의 물리적 가용시간, 계약 여유율 및 검증된 비용 단가, 다중 무릎 검출기의 자동차 인바운드 DES 외부 검증값, 권장 대수 범위의 정량 전이 계수: **not found**. 서로 다른 사례의 상대 개선율을 범위처럼 묶어서 새로운 사업장 개선율을 예측하지 않는다.

## 9. (d) 공개 자료·벤치마크·구현

| 자원 | 접근 조건 및 확인 위치 | 독립 시험에 쓸 수 있는 범위 |
|---|---|---|
| Kneeliverse 1.0 | 코드 MIT, 논문 SoftwareX 2025의 고정판 https://github.com/mariolpantunes/knee/releases/tag/1.0 ; 보존 복사 https://github.com/ElsevierSoftwareX/SOFTX-D-24-00437 ; 문서 https://mariolpantunes.github.io/knee/kneeliverse.html ; 패키지 https://pypi.org/project/kneeliverse/ | 다중 무릎, 평탄/선형/절벽 합성 시험, 여러 알고리즘의 재현성. 패키지 최신판의 Python 요구조건은 설치 전에 버전별 확인; repo의 외부 trace 개별 재배포 조건은 not found. |
| DeathStarBench | 공개 코드, README의 GPL v2 조건 https://github.com/delimitrou/DeathStarBench ; Gan et al. ASPLOS 2019(벤치마크의 원 논문을 README가 안내) | 연쇄 지연·상하류 자원 요인 실험의 별도 환경. GPL 조건을 검토하고 원본과 우리 엔진의 코드 결합/재배포를 자동 가정하지 않음. |
| Sinan | 저자 원문 공개, ACM artifact 평가 표시 https://people.csail.mit.edu/delimitrou/papers/2021.asplos.sinan.pdf ; https://doi.org/10.1145/3445814.3446693 ; 이번 조사에서는 별도 코드 라이선스 not found | 단기/장기 성능 예측과 장애 전파의 참고. 코드를 가져오지 않고 재현 개념만 활용. |
| 미국 발전 자원의 평균·한계 capacity credit 데이터 | 공식 데이터 카탈로그 https://data.nlr.gov/submissions/250 , DOI https://doi.org/10.7799/2466151 , 2026-03-12 갱신, Public 상태. 라이선스 링크 https://data.nlr.gov/node/250/license 는 접근 실패하여 정확한 이용·재배포 조건 not found. | 평균과 한계 용량 가치가 분리된 데이터 처리, 시나리오·지역별 이질성 분석. 모형 출력값이지 트럭 실측 자료는 아님. |
| KG-CRN | 저자 페이지에서 source code 링크 안내 https://bayesianblog.com/BO-CRN/ ; https://arxiv.org/abs/1910.09259 ; 별도 구현 저장소 및 코드 라이선스의 검증은 not found. | 시드 선택과 후보 선택의 학술적 참고. 본 연구에서는 복제하지 않고 자체 baseline 실험 설계만 제시. |
| 뉴스벤더 차량 규모 2026 | 사전논문 무료 열람 https://optimization-online.org/2026/03/a-newsvendor-model-for-last-mile-fleet-sizing/ ; 합성/산티아고 사례 원자료의 코드·라이선스 not found. | 위치별 운행시간을 반영한 연속 근사 검증 설계. 실제 표의 재현은 원자료/코드 확보 전에는 주장하지 않음. |
| 공유차량 대기행렬 연구 | 저자 수락 원고 공개, INFORMS 저작권 표기 https://ira.lib.polyu.edu.hk/handle/10397/89691?mode=simple ; 원시 수치 실험 코드 및 재배포 라이선스 not found. | 균형/불균형 거점의 단순 모형을 자체 합성 시험할 수 있음. |
| Kubernetes HPA | 공식 알고리즘 https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/ ; API https://v1-36.docs.kubernetes.io/docs/reference/kubernetes-api/autoscaling/horizontal-pod-autoscaler-v2/ | 히스테리시스, 리드타임, 준비되지 않은 용량의 제어 단위시험. 실제 물류 계약이나 운행 법규를 대체하지 않음. |

코드와 데이터의 열람 가능성, 연구 재현 가능성, 상업 제품 재배포 가능성은 서로 다르다. 이 보고서는 외부 코드/자료를 저장소에 복제하지 않았고 설치·실행, 데이터 다운로드 및 해시 검증은 수행하지 않았다.

## 10. (e) TAKT 재현 시험 — 이웃 분야 제안의 추가 가치를 독립 검증

이하 수치, 테스트 범위, 검증판 선택, 허용오차는 실험 설계 예시이며 프로젝트 소유자가 채택한 확정값이 아니다. 기존 보고서의 원장/CRN/시드 분리 시험에 아래 실험을 추가한다. 연구 제안에 사용된 근거: 공유차량 https://doi.org/10.1287/mnsc.2021.3957 ; Sinan https://doi.org/10.1145/3445814.3446693 ; 캐시 https://doi.org/10.1016/j.peva.2024.102410 ; confidence sequence https://doi.org/10.1214/20-AOS1991 ; KG-CRN https://doi.org/10.1287/opre.2021.2208 ; 뉴스벤더 https://optimization-online.org/2026/03/a-newsvendor-model-for-last-mile-fleet-sizing/ ; ELCC https://msites.epri.com/resource-adequacy/resource-acredidation/resource-accreditation-methods .

### 10.1 공통 기준 및 봉인

- 기준판 EU-LEIPZIG, 기존 29대 및 기존 배차를 고정. 24~40대를 기존 보고서와의 비교 가능한 예시 정수 격자로 선택한다(가능 범위 확인 전 확정 아님). 원장 보정·작지 코호트·트럭 규격·초기 상태·H·비용 단가 및 법규 검사기를 동결한다.
- 파일럿 시드 A(예시 15개), 검증 시드 B, 봉인 시드 C를 완전히 분리한다. 외생 사건 ID/충격 해시가 팔별로 동일해야 한다. 비교 수, 허용 비용 차이 $\delta_C$, OTIF 하한/비열등성, 신규 법규 위반 및 blocked 작지, 허용 후회 $\delta_R$, 최대 실행 예산을 사전에 등록한다. B/C 시드 수는 파일럿 분산 및 목표 검정력/반폭으로 정한다. 실제 확정 반복 수와 $\delta$는 not found.
- 미사용 판은 Mikawa를 예시로 선정한다. 기존 일반 보고서의 Asan과 다른 검증판을 택한 자체 설계 선택이다. Mikawa가 실제로 이미 방법 튜닝에 사용되었다면 다른 판으로 교체한다. 미사용 이력의 검증은 not found. 외부 검증에서는 Leipzig의 특정 대수가 아니라 고정된 선택 규칙을 적용한다.
- 기존 정책·차량 수만 변화시키는 전수 짝비교를 기준 방법으로 한다. 추가 방법에 의해 고른 후보는 독립 시드로 다시 평가한다. 전수 열거 자체도 유한 표본 추정이므로 모수의 절대 정답으로 간주하지 않는다.

### 10.2 비교할 연구 팔 및 무효화 조건

| ID | 조작 / 기준 | 측정값 | 무효화 또는 보류 조건 |
|---|---|---|---|
| T0 기준 | 기존 전수 SAA, 모든 후보·동일 시드. | 보정 총비용·OTIF·제약 및 인접 짝차이 | 원장/외생 난수 대응 불일치면 전체 중단 |
| T1 공간 가용성 | 동일 n에서 기존 귀환/머무름 등 사전 규정된 두 배차 규칙; 초기 배치 분리 | $Z_g$, 빈 이동, 도크 대기, 하류 정지비 및 D_s | $Z_g$ 예측은 개선되나 실제 정지비/OTIF가 악화; 독립 검증 실패면 공간 가용 지표의 정책 사용 보류 |
| T2 상호작용 | 차량 n,n+1 × 도크 d,d+1 (4팔); 파일럿에서 도크 대기가 크고 물리적으로 증설 가능한 거점 선정 후 고정 | $I_s$, 도크 투자비 포함 총비용, 법규 | 혼합차분이 판별·시드별 불안정하거나, 도크 증설 비용 포함 시 대안 열등. 도크 추가 불가능하면 실험 자체 제외 |
| T3 다중 무릎 | 단일 Kneedle 대비 Kneeliverse 고정판의 다중 후보 + 이웃 검사 | 정답 후보 포함률, 후보 평가 수, 비용 후회 | 비용 최적/허용 후회 대수가 누락되거나 신뢰할 수 있는 무릎이 없음. 전수 열거가 더 경제적이면 채택하지 않음 |
| T4 적응 표본 | 같은 실행 수/벽시계 예산에서 균등 짝실험 대비 고정 후보 순차 경계 또는 KG-CRN | 후보 후회, 평가 예산, 시드 재사용, 부호 오류 | 고정 표본보다 후회가 커짐, 검증에서 허위 채택, 경계 가정 불충족. 순차 경계의 이론적 조건이 깨지면 중단 |
| T5 수요 여유 | 기준 n의 위험과 n+1의 수요 배수별 위험 비교 | 등신뢰 수요 여유 $E_n$, 높은 위험 시간대의 편익 | 수요 배수에서 비단조/비교 기준 위반 또는 위험 감소 없이 비용 증가. ELCC형 지표는 진단으로만 유지 |
| T6 확률 정보의 가치 | 평균 수요 근사 vs. SAA vs. 완전정보 하한 | VSS, EVPI, 규칙 전이 비용 | 평균 수요 근사에서 선택된 대수가 봉인 시드의 총비용/서비스 계약 실패; 확률모형도 우월하지 않으면 추가 복잡성 보류 |
| T7 예비차 제어(선택) | 상시 보유만 vs. 계약 예비차+비대칭 호출/해제 | 총계약비, 호출 대기, 결품, 호출 횟수, 초과 규칙 | 실제 리드타임에서 서비스 이득 소실, 실행 불가능한 계약/휴식, 불필요한 잦은 호출 |

T1과 T2는 상호작용을 읽기 위한 연구이지 법규나 안전을 임의 완화하는 시험이 아니다. T3/T4에서는 가능한 대수 집합과 목표 비용 및 제약을 동일하게 한다. 후보 생성기에게 봉인된 전수 비용표를 보여주지 않는다. 이미 전체 곡선을 값싸게 얻을 수 있는 1차원 문제와, 대수×도크×배치처럼 고비용 조합 문제를 구분해서 비교한다.

### 10.3 구체 계측 형식

기존 실행 원장 필드에 다음을 추가한다.

    experiment_id, arm_id, board_id, seed, exogenous_hash,
    fleet_n, depot_allocation, dock_slots, reserve_limit,
    dispatch_policy_id, legal_policy_id, horizon_ticks,
    request_id, request_release_tick, origin, destination,
    load_required, latest_start_tick, eligibility_definition_version,
    eligible_vehicle_count_at_request, global_idle_count_at_request,
    first_eligible_tick, actual_start_tick, no_vehicle_reason,
    dock_queue_ticks, legal_rest_ticks, empty_reposition_ticks,
    shortage_plant_id, shortage_item_ids, bom_id,
    reserve_request_tick, reserve_ready_tick, reserve_contract_cost,
    demand_multiplier, risk_metric_version,
    evaluation_index, sample_seed_reused, wallclock_seconds,
    knee_method_version, knee_candidate_n, training_manifest_sha

요청별 자료와 실행별 자료를 서로 다른 테이블에 저장하며 기본키는 각각 (experiment_id, arm_id, board_id, seed, request_id), (experiment_id, arm_id, board_id, seed)로 한다. 수요 배수 등 설정이 다른 팔은 별도 arm_id. 차량 상태는 차량별·틱별 상호배타적으로 기록한다. 법규와 비용 이벤트가 없는 상태를 null 및 실제 0으로 분리한다. 원장 재합산, 동일 시드 외생 해시 및 물리적으로 불가능한 할당을 먼저 검증한다.

### 10.4 재현 계산 순서

    freeze board, simulator, cost ledger, policy, legal checker, seed manifests
    assert pilot, validation and final seed sets are disjoint
    validate accrued tardiness and external-demand cohort before any comparison
    for seed in pilot:
        scenario = generate_external_events(seed)
        for n in feasible_integer_sizes:
            store full run and local eligibility metrics
        at registered n, d and location:
            run all four n-by-dock arms using scenario
    compute paired costs, local availability and four-arm interaction
    compare single and multi-knee algorithms using pilot data only
    freeze candidate rules, stress ranges, decision margins and budget
    evaluate candidate-search algorithms on equal simulated-call and wall-time budgets
    evaluate frozen selected designs on validation and final seed blocks
    for new held-out board:
        repeat the frozen selection procedure without changing it
        evaluate selected design against an independent exhaustive feasible baseline
    report uncertainty, constraints, cost regret, worst stress and computation cost
    reject or mark inconclusive when predefined criteria are not met

합성 사전 테스트: 비용곡선 평탄/직선(무릎 없음), 단일 체감, 2개 급변/평탄 영역, 이후 재하락, 시드 공통 충격, 시드별 독립 노이즈, 도크 병목 전환의 케이스를 만든다. 예를 들어 4팔 손실 CU가 $L(n,d)=100,L(n+1,d)=90,L(n,d+1)=80,L(n+1,d+1)=50$이면 $I=10-30=-20$ CU/실행이다(인위적인 산술 단위테스트, 실측치 아님). 양/음의 상호작용 및 동일 시드 원장 차분의 부호가 예상대로 나오는지 확인한다.

후회는 최종 봉인 표본에서 고정 후보와 별도의 실행가능 비교 대수에 대한 짝차이로 정의한다.

$$
r(n,m)=E[C(n,\xi)-C(m,\xi)] .
$$

비교 대상의 실행가능성이 먼저 확인되어야 한다. 사전 정한 다중 비교 절차에서 어떤 $m$에 대한 $r(n,m)$의 하한이 $\delta_R$보다 크면 근최적이라는 주장 기각. 반대로 모든 실행가능 비교 대수에 대한 상한이 $\delta_R$ 이하일 때만 해당 유한 격자의 허용 후회 기준을 통과했다고 주장한다. 상하한이 넓으면 보류하며 무효화와 증거 부족을 구분한다. 안전 및 서비스 계약이 실패하면 낮은 기대비용이나 우수한 대리모형 점수만으로 채택하지 않는다.

## 11. 우선순위, 남은 불확실성 및 조사 한계

[제안] 우선순위는 (1) 위치별 실질 가용성과 도크 계측, (2) 차량×도크의 4팔 실험, (3) 다중 무릎점 후보와 기존 전수 열거의 비교, (4) 평균 수요 모형 vs 확률 모형의 정보 가치, (5) 조합 공간이 커졌을 때 KG-CRN 및 순차 신뢰수열, (6) 실제 예비 계약이 가능할 때만 제어 규칙이다. 전력 ELCC형 수요 여유는 의사결정 화면의 보조 신뢰도 지표로 둔다.

이번 조사에서 기존 보고서 원문을 GitHub 플러그인으로 읽고 출처 목록을 비교했으며, 위의 주요 외부 출처는 기존 보고서에 포함되지 않았던 자료를 중심으로 선별했다. Rojas et al., Benjaafar et al., Sinan, 캐시 관련 저자 원고 및 공식 기관 설명을 열어 확인했다. 일부 PDF 페이지 스크린샷은 cache miss로 실패했으며 그 경우 접근한 원문 텍스트를 사용했다. 일부 ScienceDirect·PMC 등의 원문 페이지 접근이 제한되어 해당 인용을 초록 또는 공식 요약 수준으로 표시했다. 2026 뉴스벤더 연구는 사전논문이며 동료심사 완료 여부는 not found. 병원 논문의 전 저자 목록 및 세부 수치는 not found. 모든 외부 코드를 실행하거나 데이터를 복제해 재계산하지 않았다. 우리 시뮬레이션의 실행 결과, 실제 OEM 데이터, 최적 차량 대수와 실제 비용 및 계약 허용폭은 not found. 제시한 도크 선정 규칙, Mikawa 검증판, 반복 수와 후보 범위는 자체 제안이며 소유자의 승인이나 검증된 미사용 이력을 뜻하지 않는다. 실제 성능 검증과 구현은 별도 작업이다.

## 12. 이 시각으로 우리 사례에서 달라지는 것 → 근거 URL

| 변경할 판단 / 계측 | 뒷받침하는 근거 |
|---|---|
| 총 유휴차뿐 아니라 거점별 요청 시점의 합법적 차량 가용성 측정 | Benjaafar et al. (2022) https://doi.org/10.1287/mnsc.2021.3957 |
| 차량 증차와 도크 슬롯 증설의 4팔 짝차이, 배치·재배치 분리 | Zhang et al. (2021) https://doi.org/10.1145/3445814.3446693 ; Yang et al. (2023) https://doi.org/10.1016/j.trc.2023.104172 |
| 동적 예비차가 가능할 때만 호출/해제 및 리드타임 제어 | Kubernetes 공식 https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/ |
| 평균 차량 가치 대신 한계 신뢰도와 등신뢰 수요 여유를 별도 보고 | EPRI https://msites.epri.com/resource-adequacy/resource-acredidation/resource-accreditation-methods ; PJM https://learn.pjm.com/-/media/DotCom/about-pjm/newsroom/fact-sheets/elcc-measures-capacity-contribution-of-renewable-and-storage-resources.ashx ; Pham et al. (2024) https://doi.org/10.2172/2478444 |
| 다중 무릎을 검출하고 비용/서비스로 후보를 다시 평가 | Estro et al. (2024) https://doi.org/10.1016/j.peva.2024.102410 ; Antunes et al. (2025) https://doi.org/10.1016/j.softx.2025.102161 ; https://github.com/mariolpantunes/knee |
| 반복 중 임의 정지 대신 조건이 명시된 동시 신뢰수열 | Howard et al. (2021) https://doi.org/10.1214/20-AOS1991 |
| 많은 조합을 탐색할 때 후보와 시드 재사용을 함께 선택하는 대리모형 비교 | Pearce et al. (2022) https://doi.org/10.1287/opre.2021.2208 |
| 평균 수요/고정 처리량 근사의 실패를 독립 시드에서 검정하고 정보 가치를 보고 | Rojas et al. (2026, 사전논문) https://optimization-online.org/2026/03/a-newsvendor-model-for-last-mile-fleet-sizing/ ; 원문 https://optimization-online.org/wp-content/uploads/2026/03/A-Newsvendor-Model-for-Last-Mile-Fleet-Sizing.pdf |
| Leipzig의 대수 비율을 타 판에 비례 확대하지 않고 동일 선택 규칙을 봉인 판에서 검증 | Kaddoura & Schlenther (2021) https://doi.org/10.1016/j.procs.2021.03.084 ; Fan et al. (2024) https://doi.org/10.1016/j.ejor.2024.01.017 |
