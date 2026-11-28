---
id: X032-webgpt-adjacent
question_id: X032
domain: simulation-evaluation
source: webgpt-adjacent
title: 희귀 연쇄 정지의 확률 추정
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #9 — 평균 비용이 좋아도 드물게 발생하는 대규모 정지 위험을 놓치지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X032 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X032 보완 연구 — 전력망·기후·자율주행·금융·분자 시뮬레이션에서 배우는 유한 지평 연쇄 품절 확률 추정

조사일: 2026-11-28. Deep Research 미사용. 조사 범위: 2021~2026년 인접 분야의 방법론 및 적용 연구, 필요한 경우 그 이전의 직접적인 수학적 선행 연구. 일반 보고서의 대체물이 아니라 보완편이다.

## 0. 결론과 조사 경계

기존 일반 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md , 읽은 blob SHA 37dd1043b456440e0ea57a067c62a71953b82429)는 이미 사건 정의·일반 MC·IS·분할·SuS·ESS·짝 비교·두 소형망 실험을 다루었다. 이 글은 그 내용을 반복 설명하기보다 아래의 **새로운 이전 가능성**에 집중한다.

1. 전력망에서의 통계적 영향 그래프: 물리적 공급 간선 외에 공용 트럭·도크·운영 규칙이 만드는 비국소 의존 관계를 학습하되, 그래프 예측을 확률 장부로 사용하지 않는다.
2. 기후 극값의 TEAMS: 급격한 사건에서는 실패 직전 스냅샷을 복제해도 미래가 거의 같을 수 있다. 분기 이후의 다양화 시간을 먼저 측정하고, 조건부 경로법칙을 보존하는 조기 분기를 연구한다.
3. 금융 신용위험: 공통 환경의 꼬리 의존성을 별도 확률모형으로 검산하고, 계산 가능한 조건부 확률은 직접 적분하는 조건부 MC를 이용한다.
4. 자율주행: 관측된 자연 운용 분포와 적대적 평가 환경을 엄격히 분리한다. 안전상태 압축은 생략한 시간·확률을 보존할 수 있을 때만 추정에 사용한다.
5. 통계·기계학습: 고정 표본에서의 정확성 외에 중간 결과를 보며 중단하는 절차까지 검증한다. 대용 모형의 안전 판정에는 무작위 원본 감사와 보정항을 둔다.
6. 분자 동역학: 가중 앙상블의 복제·병합·계보 장부와 학습된 도달확률 점수의 역할을 채택하되 정상상태 반응률을 8.6일 최초도달 확률로 대체하지 않는다.

핵심 출처: Gorka et al. (2024) https://arxiv.org/abs/2403.15363 ; Finkel & O'Gorman (2026) https://doi.org/10.1029/2025MS005456 ; Cui, Tan & Yang (2024) https://doi.org/10.1007/s10479-022-04717-0 ; Feng et al. (2023) https://doi.org/10.1038/s41586-023-05732-2 ; Howard et al. (2021) https://doi.org/10.1214/20-AOS1991 ; Angelopoulos et al. (2023) https://doi.org/10.1126/science.adi6000 ; Russo et al. (2022) https://doi.org/10.1021/acs.jctc.1C01154 .

증거 구분: [확립] 명시 조건하의 정리 또는 수학적 항등식, [발표 결과] 논문 자체 실험의 보고 수치, [관행] 사례에서 채택된 절차이지 보편 표준은 아님, [쟁점] 다른 모델로 일반화할 때 확인해야 하는 사항, [제안] TAKT에 적용할 설계·판정 계약 초안, [자체 계산/실험] 이 보고서에서 구성·실행한 모형. not found는 이번 조사에서 찾지 못했거나 접근 불가였음을 뜻하며 부존재 증명이 아니다.

프로젝트 전제: 내부 00-PROJECT-BRIEF.md(2026-11-28, 공개 URL not found)에서 Leipzig 판 24,780틱, 30초/틱, 공급·부품·조립공장 및 트럭을 모의하고 조립은 모든 BOM을 필요로 한다고 설명한다. 상태 저장/복원 기반도 있다고 한다. 내부 측정은 잠정적이며 코드 감사를 하지 않았다. 따라서 T=24,780틱=8.6041667일로 예시를 들되, 다른 판에 동일한 T를 강제하지 않는다. 현장 운용 판 비중, 공통 충격의 발생률과 상관구조, 실제 품절 확률은 not found. 본문은 현장 위험이 아니라 지정한 시뮬레이션 법칙에서의 위험을 어떻게 평가할지에 대한 연구다.

### 0.1 지정 씨앗 출처 재확인

| 출처 | 확인 내용 및 이 글의 사용 범위 |
|---|---|
| Bai, Huang, Lam, Zhao (2025), Black-Box Rare-Event Simulation for Safety Testing of AI Agents: An Overview, Journal of the Operations Research Society of China 13(3), 750–774. https://www.jorsc.shu.edu.cn/EN/Y2025/V13/I3/750 ; https://doi.org/10.1007/s40305-025-00585-0 | 출판사 초록 및 참고문헌 확인. 적응적 IS/AMS 및 과소추정의 문제를 다룬다. 전문 확인 not found. 기존 보고서의 출발점이므로 여기서는 수치 재인용하지 않는다. |
| Beck, Zuev (2015 저자 공개판), Rare-Event Simulation, Handbook of Uncertainty Quantification, Springer. https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; https://doi.org/10.1007/978-3-319-11259-6_24-1 | PDF 본문 및 첫 페이지 이미지 확인. 동적 신뢰도, 최초도달, MC/IS/SuS/분할의 고전적 배경. 10^-3 정도는 예시이지 분야 공통 안전 한계가 아니다. |

## 1. 분야별로 서로 다른 '희귀'와 모집단을 어떻게 연결할 것인가

[제안] 먼저 배치 모집단의 단위를 고정한다. 판 b, 초기 운용 상태 x, 외생 환경 z, 운영 정책 π, 관측 틱 T, 실패 유형 A를 각각 버전 관리한다. 실제 배치 입력의 공동법칙 P와 고장 강제 재현·적대적 테스트용 Q는 별도 객체다.

| 인접 분야 | 실패와 노출량의 예 | 우리에게 이전할 것 | 이전 금지 |
|---|---|---|---|
| 전력망 | 공급하지 못한 부하·정전 규모, 일정 운용조건의 고장 조합 | 공통 환경과 초기 부하, 전파 그래프, 피해 크기·발생 여부 분리 | 특정 N-2 고장조합을 균등하게 열거한 횟수를 실제 발생확률로 간주 |
| 자율주행 | 자연 운전 환경 대비 사고 발생, 이동거리 등의 노출 | 실측 기반 정상 환경과 가속 환경의 확률비 분리 | 적대적 사고 발생률 또는 논문의 마일당 지표를 판당 품절확률로 변환 |
| 기후 | 일정 시간창 극값 초과, 재현기간 | 시간창·초기상태·빠른 연쇄의 다양화 시간 | 기후의 재현기간 또는 정상 Poisson 근사를 공장에 자동 적용 |
| 금융 | 포트폴리오 총손실의 임계 초과 | 공통 충격의 꼬리 의존성·조건부 적분 | 정적 채무불이행 copula를 동적 보충에 그대로 적용 |
| 분자 동역학 | 상태 A에서 B로 전이, 반응률·경로 | 가중 복제와 병합, 조건부 도달확률 점수 | 정상상태 플럭스를 유한 지평 위험과 동일시 |

각 행의 원 연구: Gorka et al. (2024), Electric Power Systems Research 234, 110738, https://doi.org/10.1016/j.epsr.2024.110738 ; Feng et al. (2023), Nature 615, 620–627, https://doi.org/10.1038/s41586-023-05732-2 ; Finkel & O'Gorman (2026), Journal of Advances in Modeling Earth Systems 18, e2025MS005456, https://doi.org/10.1029/2025MS005456 ; Cui et al. (2024), Annals of Operations Research 332, 55–84, https://doi.org/10.1007/s10479-022-04717-0 ; Russo et al. (2022), Journal of Chemical Theory and Computation 18(2), 638–649, https://doi.org/10.1021/acs.jctc.1C01154 . 이전 여부는 본 보고서의 판단이다.

### 1.1 희귀 임계의 운영 계약

기존 보고서의 최초도달 정의를 유지한다. A_T={τ_A≤T}, τ_A는 지정한 전파성 품절 조건을 최초 충족한 틱. 여기서 희귀의 확률 기준 ε와 물리적 손실 임계 L*는 다른 값이다. [제안] ε=10^-3를 가속 추정 검토 표지로만 사용하고, 예를 들어 연결된 2개 노드 이상·전파 깊이 1 이상·최소 정지시간이라는 A 정의는 소유자 승인을 기다린다. 20틱 같은 값은 시나리오 예시일 뿐 실제 공장 허용 임계 not found. 어떤 시간창에서 시작하는지와 마지막 틱의 사건 포함 여부도 고정한다. 근거: Beck & Zuev, https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md .

**동시 실패와 인과 전파는 구분:** 공용 트럭 장애 때문에 두 공장이 동시에 멈추는 것과 첫 공장이 생산을 못해 하류가 이후 멈추는 것은 서로 다른 경로 코드로 남긴다. 하나의 원인으로 분류하더라도 복합 원인 태그를 보존한다. 원인별 과표집은 원래 배치 비중이 알려졌을 때만 전체 위험으로 통합한다.

$$p_{\pi,T}=\sum_b w_b\int P_\pi(A_T\mid b,x,z)\,dP_b(x,z).$$

w_b는 배치판의 확률(합 1), x와 z는 초기 상태 및 공유 환경, P_b는 해당 판의 공동법칙, p는 전체 판-경로당 무차원 확률. 6개 판 균등 평균은 실제 배치 가중치가 균등하다는 근거가 없으면 별도 estimand이다. (전확률법칙으로 직접 유도, 분야적 근거: Cui et al., https://arxiv.org/abs/2411.06640 ; Feng et al., https://doi.org/10.1038/s41586-023-05732-2 .)

## 2. 전력망: 물리적 연결과 통계적 전파를 분리하고 안전 판정을 감사하라

### 2.1 영향 그래프와 공개 스트레스 데이터

Gorka, Hsu, Li, Maximov, Roald (2024), Cascading Blackout Severity Prediction with Statistically-Augmented Graph Neural Networks, Electric Power Systems Research 234, 110738; 출판사 https://doi.org/10.1016/j.epsr.2024.110738 ; 저자 원문 https://arxiv.org/html/2403.15363 . 논문은 물리적 망에 통계적 영향 간선을 추가하고 정전 여부 분류기를 피해 규모 회귀 앞에 배치하는 방법을 비교한다.

공개 저장소 https://github.com/j-gorka/RG_Cascade_Data 는 RTS-GMLC의 1년 시간별 운용 조건 및 N-2 초기 정전 조합을 DCSIMSEP로 실행한 6,200만 개 초과 샘플이라고 설명한다. DCSIMSEP 소스 https://github.com/phines/dcsimsep . 데이터의 N-2는 두 초기 요소 고장 조합이며 실제 두 요소 동시 고장 빈도를 나타내지 않는다. 저자의 원본 코드는 이번에 실행하지 않았다.

[발표 결과] 저자 원문 Table V의 심각한 과소예측 발생률(논문 시험집합 기준, 작은 예측과 큰 참 피해 간 기준 10MW/50MW): 회귀 R+10 0.39%, 분류 후 회귀 CR+5 5.56%, 검증단계를 추가한 CVR+5 1.07%. 이 수치는 가속 확률 추정기의 상대편향이나 신뢰구간 포함률이 아니라 예측오류 빈도다. 출처: https://arxiv.org/html/2403.15363 (VII-D). PDF가 아니라 저자 HTML 표에서 확인했다.

[제안] TAKT의 공급 그래프 G_phys와 영향 그래프 G_infl를 나눈다. 전자는 BOM·물류 공급관계, 후자는 과거 분기 실험 또는 훈련 경로로 얻은 동시 위험 증가 관계. 후보 특성 예:

$$g_{ij}(\ell)=P(S_j(t+\ell)=1\mid S_i(t)=1,Z_t=z)-P(S_j(t+\ell)=1\mid Z_t=z).$$

S_i(t)는 공장 i의 BOM 부족으로 인한 수요 충족 불가 지표(0/1), ℓ은 지연 틱, Z_t는 공용 자원·환경·시간대 등의 교란변수, g는 확률차(무차원). 단순 관측 연관은 인과 효과가 아니다. 원인별 개입·시점 조건을 보존한 검증에서만 인과 간선으로 승격한다. 기존 보고서의 정확한 최초도달 사건은 G_infl 예측으로 바꾸지 않는다. 참 사건 Y는 DES 원본으로 계산한다.

### 2.2 전력 신뢰도 평가의 새 방법들

Bjerkebæk & Toftaker (2024), Reliability assessment combining importance resampling and the cross entropy method, Electric Power Systems Research 234, 110722 (PSCC 2024), https://doi.org/10.1016/j.epsr.2024.110722 ; 저자 기관 https://www.sintef.no/en/publications/publication/2275359/ . 순차 MC에서 중요도 재표집과 CE를 결합한 합성계통 연구는 약 10배 가속을 보고한다. 전문 저장소 https://hdl.handle.net/11250/3141824 접근 실패, 정확한 분산·시간 비교 조건과 원시자료 not found; 공개 초록 이상의 수치는 사용하지 않는다.

Tan, Zhao, Chen (2025 권호, 2024 DOI), Scalable Risk Assessment of Rare Events in Power Systems with Uncertain Wind Generation and Loads, IEEE Transactions on Power Systems 40(2), 1374–1388, https://doi.org/10.1109/TPWRS.2024.3435490 ; PNNL 설명 https://www.pnnl.gov/publications/scalable-risk-assessment-rare-events-power-systems-uncertain-wind-generation-and-loads . 저차수 고장에는 대용 모형, 고차수 고장에는 원래 전력망 해석기를 사용하고 SVM으로 꼬리 재표집을 한다. 24·118·1354 bus 사례를 기관 초록에서 확인했다. 수치표 전문 not found. 구조적 교훈은 고위험 경로에서 원본 해석기를 유지하는 것이다.

Kamyab, Labeau, Henneaux (2024), Modeling manual corrective actions in probabilistic risk assessment of cascading outages, Electric Power Systems Research, 110831, https://doi.org/10.1016/j.epsr.2024.110831 . 운영자의 완전/불완전/부재 개입을 비교한다(출판사 초록 확인). [제안] TAKT의 자동 배차와 수동 긴급개입 정책을 구별해 p를 산출한다. 복구가 실제로 가능한지 모형에 없는 상태에서 관측된 위험을 실제 운용 위험으로 선언하지 않는다.

2026년 PES General Meeting의 Towards Efficient Probabilistic Simulations of Cascading Outages in Power Systems, https://doi.org/10.1109/PESGM58988.2026.11693789 , 공개 검색 초록은 불확실한 초기 발전·부하를 함께 고려한 subset simulation을 소개한다. 본문·저자명·정량 효과 not found(IEEE 링크 직접 접근 실패). 정량 채택 근거에서는 제외한다.

### 2.3 예측이 '안전'이라고 말한 샘플을 무작정 버리지 않는 방법

전력망의 사례를 통계적 보정과 결합한다. Angelopoulos, Bates, Fannjiang, Jordan, Zrnic (2023), Prediction-powered inference, Science 382(6671), 669–674, https://doi.org/10.1126/science.adi6000 ; https://pubmed.ncbi.nlm.nih.gov/37943906 . 원본 라벨과 기계학습 예측의 차이로 추론을 보정한다. 선행 multifidelity MC 연구 Peherstorfer, Willcox, Gunzburger (2016), SIAM J. Sci. Comput. 38(5), A3163–A3194, https://doi.org/10.1137/15M1046472 는 저정밀도와 고정밀도 모형의 비용·오차를 조합한다.

[확립/직접 유도] 고정 Q에서 ω_i~Q, W_i=dP/dQ(ω_i), Y_i=1_{A_T}, H_i는 저비용 대용 모형의 사건 예측(0~1)이라고 하자. 원본 시뮬레이션을 실행할 감사 지표 J_i를 확률 r_i=r(ω_i,H_i)>0의 Bernoulli로 독립 선택한다(조건부 무작위). 다음은 PPI와 같은 보정 아이디어를 이용한 본 보고서의 2단계 추정기이며 해당 논문 정리를 그대로 인용한 것이 아니다.

$$Z_i=W_i\left[H_i+\frac{J_i}{r_i}(Y_i-H_i)\right],\qquad \widehat p=\frac1n\sum_iZ_i.$$

J_i=0이면 Y_i를 계산하지 않고 보정항을 0으로 둔다. 조건부 기대값 E[J_i/r_i|ω_i]=1이므로 E[Z_i]=E_Q[WY]=p. 무차원. 원본 실행을 위해 난수 전체를 고정해 동일 ω에 대한 H,Y를 매칭해야 한다. 감사가 독립이고 모델이 고정이며 iid 경로라면

$$\operatorname{Var}(Z)=\operatorname{Var}_Q(WY)+E_Q[W^2(1-r)/r\,(Y-H)^2].$$

즉 동일한 n에서 감사 추정기 자체는 전부 원본 실행보다 분산이 작지 않지만 원본 비용을 절감하여 총비용당 효율을 높일 수 있다. 확률이 음수 또는 1 초과인 실현값도 나올 수 있으며 값을 잘라내면 일반적으로 편향된다. r=0인 층에 오류가 있을 수 있으면 불편성 보장이 사라진다. 안전 판정 H=0인 층의 감사율은 0으로 두지 않는다. 확률비 W 및 r, 원본과 대용 모형 차이의 로그를 보존하고 유한 분산을 검사한다. 비용을 무시한 정확도 99%는 희귀사건 거부 기준이 될 수 없다.

대안인 독립 표본 두 집합에 대한 보정은

$$\widehat p_{\rm diff}=N^{-1}\sum_{j=1}^NH(\omega'_j)+n^{-1}\sum_{i=1}^n[Y(\omega_i)-H(\omega_i)]$$

(두 집합 모두 P에서 iid, 고정 H)이다. 독립이면 분산은 Var(H)/N+Var(Y−H)/n. IS를 섞는 경우 각 항을 동일 목표법칙으로 정확히 재가중해야 한다. 원본과 대용 모델의 공분산이 낮으면 절감 효과가 작고 희귀 false negative가 보정 표본에서 발견되지 않을 수 있다. 관련 근거: https://doi.org/10.1126/science.adi6000 ; https://doi.org/10.1137/15M1046472 ; Gorka et al.의 실패 사례 https://arxiv.org/html/2403.15363 .

## 3. 기후 극값: 조기 분기의 시간척도와 선택 편향

Finkel & O'Gorman (2024), Bringing Statistics to Storylines: Rare Event Sampling for Sudden, Transient Extreme Events, Journal of Advances in Modeling Earth Systems, https://doi.org/10.1029/2024MS004264 ; MIT 기관 기록 https://dspace.mit.edu/handle/1721.1/166559 . Lorenz-96 모형에서 극단 국소 에너지의 표본화를 직접 샘플링보다 약 10배 향상했다고 보고한다. 전문 PDF 접근 실패(크기 제한), 초록의 범위를 넘는 결과는 not found.

Finkel & O'Gorman (2026), Rare Event Sampling for Moving Targets: Extremes of Temperature and Daily Precipitation in a General Circulation Model, JAMES 18, e2025MS005456, https://doi.org/10.1029/2025MS005456 ; 저자 공개 원문 https://arxiv.org/html/2508.13120 . 2026-03-06 출판, 2025년 프리프린트. TEAMS(Trying-Early Adaptive Multilevel Splitting)는 빠르게 나타났다 사라지는 극값을 위해 분기 시점을 앞당기며 수락/거절 단계와 가중 처리를 함께 사용한다. 이상화 대기모형에서 재현기간 추정 5~10배 개선(예: 20년 계산으로 150년 재현기간)을 보고한다. 재현기간은 확률 자체와 다르고 기후 실측 검증도 아니므로 공장 수치로 이전하지 않는다. 공개 알고리즘 https://doi.org/10.5281/zenodo.16878339 ; 모형 https://doi.org/10.5281/zenodo.16878347 (논문 Data Availability의 기록 확인, 파일 직접 다운로드/실행 not found).

### 3.1 TAKT에 필요한 분기 다양화 실험

[제안] 원래 상태를 저장한 시점 s에서 m개 조건부 독립 미래를 발생시켜, 품목별 재고·운송 예정·BOM 여유·정지의 차이가 실제로 갈라지는 데 필요한 틱 수를 추정한다. j번째 자손의 무차원화 상태벡터 V_j(s+k)와 기준 가지 V_ref를 사용하면

$$D(k)=\sqrt{\frac1{m d}\sum_{j=1}^{m}\sum_{u=1}^{d}[V_{j,u}(s+k)-V_{\rm ref,u}(s+k)]^2}.$$

d는 특성 수, m은 자손 수, k는 분기 이후 틱, D는 무차원 RMSE. 재고는 공장별 수요나 목표재고의 양수 척도로, 시간은 사전에 정한 분/틱 척도로 나눈다. 한 공장의 무관한 진동이 큰 D를 만들 수 있으므로 목표 BOM·전파 성분을 별도 측정한다. 실패 사건까지 남은 시간 δ=τ_A−s(틱)보다 다양화 시간 k_div가 길면 늦은 분기에서 효과가 약할 가능성이 있다. 훈련용 스냅샷 여러 개에서 D(k)의 분포와 최초도달 여부의 다양성도 계산한다. TEAMS 논문의 ensemble dispersion 진단에서 착안한 제안이며 위 식은 TAKT용 자체 정의다. 기후의 최적 분기시간 수치를 그대로 사용하지 않는다.

**주의:** 나중에 극단 이벤트를 발견한 경로를 과거 s로 돌린 뒤 조건 없이 복제하면 s 이후 미래가 이미 선택된 효과를 무시한다. TEAMS의 조건부 수락/거절과 가중 규칙을 구현하지 않은 소급 분기 방식은 확률 추정에 금지한다. 처음에는 미래를 보지 않는 예측 점수에서 정방향 조기 분기하고, TEAMS는 소형망에서 별도로 유효성을 검증한다. 고장과 수리의 예정 이벤트, 운전자 의무 휴식, 차량 경로 예약 등이 분기 상태에 이미 확정되어 있다면 임의로 다시 샘플링하지 않는다. 근거: https://arxiv.org/html/2508.13120 ; 기본 이산시간 분할의 불편성 조건은 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md .

## 4. 자율주행 안전검증과 제어: 중요 상태에 계산을 집중하되 원래 확률을 유지

Feng, Sun, Yan, Zhu, Zou, Shen, Liu (2023), Dense reinforcement learning for safety validation of autonomous vehicles, Nature 615, 620–627, https://doi.org/10.1038/s41586-023-05732-2 ; 저자 논문 PDF https://agents4ad.github.io/assets/cvpr2024/papers/5.pdf ; 코드·가공자료 https://github.com/michigan-traffic-lab/Dense-Deep-Reinforcement-Learning . Nature 직접 접근 제한 때문에 저자 논문 복사본 본문과 Data/Code availability를 확인했다(PDF 이미지 요청 실패). D2RL은 자연 운전 데이터에서 만든 환경을 바탕으로 중요 상태에 학습을 집중하고, 시뮬레이션과 실제 시험 차량을 결합한 고속도로·도시 트랙 사례에서 10^3~10^5배 평가 가속을 보고한다. 이는 해당 시험의 평가 가속 범위이며 TAKT의 분산감소·실행시간 배수로 이전할 수 없다. 훈련비용을 포함한 우리와 동일한 비교조건 not found.

Feng et al. (2026), Breaking through safety performance stagnation in autonomous vehicles with dense learning, Nature Communications 17, 3163, https://www.nature.com/articles/s41467-026-69761-x . 2026-02-25 출판. 희귀 실패뿐 아니라 정보량이 큰 성공을 노출 빈도와 정책 그래디언트 기여도에 따라 학습에 사용한다. [쟁점] 학습 손실/정책 그래디언트의 분산 감소는 새로운 정책의 위험추정량이 불편함을 의미하지 않는다. 본문의 목표는 평가이며 학습의 개선 수치와 섞지 않는다.

### 4.1 블랙박스 경로의 중요도 보정 및 조건부 제어

[확립] 고정 정책 π 아래의 전이 외생입력 U_t와 관측 가능한 이력 H_{t-1}, 원래 조건부 확률 p_t 및 변경 조건부 확률 q_t, 초기조건 확률비 W_0에 대해

$$W_T=W_0\prod_{t=1}^{T}\frac{p_t(U_t\mid H_{t-1})}{q_t(U_t\mid H_{t-1})},\quad \hat p=n^{-1}\sum_i W_{T,i}1_{A_T,i}.$$

모든 비율은 무차원이고 동일 측도의 질량/밀도를 비교한다. 실패 경로에 원래 양의 질량이 있으면 Q에도 양의 질량이 있어야 한다. 계획된 사건에 영향을 주지 않은 확률 항만 1로 생략할 수 있다. 근거: Feng et al. (2023) https://agents4ad.github.io/assets/cvpr2024/papers/5.pdf ; Beck & Zuev https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

[제안] 긴급 시나리오를 많이 내는 강화학습 에이전트는 배차 정책 π와 분리된 샘플러 Q_η로 취급한다. 샘플러가 도크 고장, 수요 급증, 휴게에 따른 공급 지연을 바꿀 때마다 조건부 로그확률을 남긴다. 배차정책을 바꾸면서 그 결과를 원래 정책의 실패확률이라고 표시하면 안 된다. 환경이 블랙박스이고 변경한 난수의 확률비를 모르면 가속된 실패 재현율은 stress coverage에만 쓰고 p는 not found로 한다.

[제안] 상태 압축으로 불필요한 계산을 줄일 수는 있지만 경과 시간, 중간 위험, 예정 이벤트를 보존해야 한다. 예를 들어 비위험 시간 동안에도 주문 방출·수요·운전시간이 변한다면 시간 구간을 통째로 제거할 수 없다. 안전시간을 생략한 압축 전이의 정확한 전이법칙과 흡수확률을 소형 DP로 비교해 검증한다. 확률분포와 시간지평이 보존되지 않은 압축은 탐색 단계에만 사용한다. 근거: https://doi.org/10.1038/s41586-023-05732-2 .

## 5. 금융·보험 계열: 같은 주변확률이라도 연쇄 위험은 다르다

Cui, Tan & Yang (2024), Portfolio Credit Risk with Archimedean Copulas: Asymptotic Analysis and Efficient Simulation, Annals of Operations Research 332(1), 55–84, https://doi.org/10.1007/s10479-022-04717-0 ; 저자 전문 https://arxiv.org/pdf/2411.06640 . 논문 원고 표기 2022-04-20, 2024 권호. 공동불이행의 꼬리 의존성, 2단계 IS와 조건부 MC를 연구한다. 정리의 점근적 효율은 해당 Archimedean copula와 포트폴리오 점근 조건 아래의 결과다.

[발표 결과] 저자 PDF Table 1(16페이지 인덱스), Gumbel copula, n=500 채무자, f_n=1/n, b=0.8, l_i=0.5, c_i=1, 각 가속 추정기 50,000표본:

| Gumbel 모수 α | IS 추정확률 | CondMC 추정확률 | IS 상대오차(%) | CondMC 상대오차(%) | IS 분산비 | CondMC 분산비 |
|---:|---:|---:|---:|---:|---:|---:|
| 1.1 | 6.112e-5 | 6.208e-5 | 1.468 | 0.023 | 1,519 | 6,248,304 |
| 1.5 | 2.652e-4 | 2.726e-4 | 1.554 | 0.017 | 312 | 2,658,936 |

출처: https://arxiv.org/pdf/2411.06640 §7 Table 1, PDF 텍스트 추출본 확인(스크린샷 요청 실패). n은 포트폴리오의 구성원 수이고 표본 수와 다르다. 원문의 상대오차는 추정기 표준편차/추정확률. 원래 MC 분산은 희귀성 때문에 Bernoulli 분산 p(1−p)를 이용하여 간접 평가한 값이며 실제 같은 벽시계의 실행비용·포함률 비교가 아니다. 이 보고서의 표는 일부 행만 비교한 것이다. 숫자를 자동차 물류의 예상 가속 배수로 이전할 수 없다.

### 5.1 조건부 MC(라오-블랙웰 방식)의 추가 채택

Z는 공유 환경(날씨, 도로 접근성, 공용 부품·인력 등), Y는 전체 기간 연쇄 실패 지표, g(Z)=P(A_T|Z). 정확히 계산할 수 있을 때

$$p=E[g(Z)],\quad \hat p_{\rm CMC}=\frac1n\sum_i g(Z_i),\quad
\operatorname{Var}(Y)=E[g(Z)(1-g(Z))]+\operatorname{Var}(g(Z)).$$

[확립] 전체분산법칙에서 Var(g(Z))≤Var(Y) (같은 독립 근원 표본 수)이며, Q_Z에서 뽑으면 g(Z)P_Z(Z)/Q_Z(Z)로도 추정 가능하다. 조건부 확률이 근사치라면 불편성을 자동으로 보장하지 않는다. 실제 계산비가 증가할 수 있으므로 분산비와 시간비를 따로 비교한다. 위 조건부 적분 원리는 https://arxiv.org/pdf/2411.06640 에서 금융 사례로 뒷받침되며, 식은 직접 유도했다.

[제안] 외생 충격 Z를 뽑고, 소형 공급망의 조건부 실패는 정확 DP/유한 열거로 적분할 수 있는 부분만 통합한다. 예를 들어 재고가 이미 바닥난 한 지점의 특정 이산 고장확률, 소형 직렬 하류 경로의 복구 여부를 적분한다. 여러 공장과 공유 차량의 피드백을 독립으로 가정해 곱셈하는 것은 금지한다. 공통환경 아래 조건부 독립성이 실제로 성립하는 경우에만 곱을 쓴다. 금융 copula의 주변·의존 모수를 우리 판에 맞추는 데 필요한 현장 자료 not found. 분포 적합·꼬리 의존성의 외부 검증이 없으면 민감도 시나리오로만 발표한다.

### 5.2 희귀 원인 비중 자체가 불확실한 경우

조건부 위험 p_h는 강제 주입으로도 식별할 수 있지만 실제 원인 비중 w_h가 없으면 배치 위험은 식별되지 않는다. [제안/직접 유도] 적절한 집합 W of possible weights, 각 조건부 확률의 동시 유효 구간 [l_h,u_h]가 있을 때

$$p_{\rm low}=\min_{w\in\mathcal W}\sum_h w_h l_h,\qquad
p_{\rm high}=\max_{w\in\mathcal W}\sum_h w_h u_h,\quad w_h\ge0,\ \sum_hw_h=1.$$

조건부 확률의 동시 포함 사건 및 실제 w∈W 조건 아래에서만 유효한 경계다. W가 단체 전체이면 최소 l_h와 최대 u_h에 불과하다. 이 구간과 MC 표본오차 구간을 구별한다. 원인 과표집 결과와 가중치 불확실성은 통합 전 별도 버전으로 남긴다. 근거의 범위: 금융 의존성 연구 https://doi.org/10.1007/s10479-022-04717-0 ; 입력·모형 불확실성의 구별 https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf . 위 최적화 경계는 우리 설계의 수학적 구성이지 논문 실험 결과가 아니다.

## 6. 분자 시뮬레이션: 가중 앙상블과 도달확률 학습

Russo et al. (2022), WESTPA 2.0: High-Performance Upgrades for Weighted Ensemble Simulations and Analysis of Longer-Timescale Applications, J. Chem. Theory Comput. 18(2), 638–649, https://doi.org/10.1021/acs.jctc.1C01154 ; 공식 코드 문서 https://westpa.readthedocs.io/en/stable/index.html ; 프로젝트 https://westpa.github.io/westpa/ . WE는 여러 경로를 원래 동역학으로 진행시키면서 간헐적으로 재표집한다. 2.0은 적응형 binning, 재표집·분석 도구 및 확장 가능한 엔진 연결을 제공한다. 특정 물류망 효율 수치 not found.

[확립/직접 유도] 질량 w인 경로를 m개로 분할할 때 각각 w/m을 부여한다. 두 경로 x_1,x_2를 병합할 때 하나를 선택할 확률은 w_i/(w_1+w_2), 선택된 경로의 질량은 w_1+w_2이다. 임의 함수 f에 대해 병합 후 가중 함수의 조건부 기댓값은 w_1 f(x_1)+w_2 f(x_2). 따라서 원래 동역학에서 조건부 재표집이 정확하면 기대값을 보존한다. 유한 시간 최초도달 위험은 흡수된 경로의 가중치 합으로

$$\hat p_{\rm WE}(T)=\sum_{i\in{\rm absorbed\ by}\ T}w_i,\quad \sum_{\rm active}w_i+\sum_{\rm absorbed}w_i=1.$$

w는 확률 질량, 마지막 식은 각 독립 실행의 보존 불변식(수치 반올림 허용). 사건을 이미 충족한 경로는 같은 최초도달 질량에 다시 합산하지 않는다. 병합할 때 실패한 경로와 아직 실패하지 않은 경로의 과거 표시를 섞어 없애지 않는다. 독립 반복의 단위는 전체 WE 캠페인이다. 한 조상에서 갈라진 경로 수를 이항 표본 수로 세지 않는다. WE 원리 https://westpa.github.io/westpa/ ; https://doi.org/10.1021/acs.jctc.1C01154 . 분자 분야의 정상상태 재순환 플럭스는 위 최초도달 흡수 규칙과 다르다.

### 6.1 점수는 위험의 대리값이지 위험 그 자체가 아니다

Lin & Ren (2025), A Deep Learning Method for Computing Committor Functions with Adaptive Sampling, SIAM Journal on Scientific Computing 47(5), C1091–C1114, https://doi.org/10.1137/24M1654750 ; 재현 코드 https://github.com/LinBoNUS/DLCommittor . 논문 초록 및 재현성 자료 기록 확인(전문 접근 제한). Trizio, Kang & Parrinello (2025), Everything everywhere all at once: a probability-based enhanced sampling approach to rare events, Nature Computational Science 5, 582–591, https://www.nature.com/articles/s43588-025-00799-5 ; 신경망 기반 committor와 샘플링 연구. 공개 코드가 있다는 논문의 기록을 확인했으며 실행하지 않았다.

[제안] 유한 시간에서의 이상 점수는 h_t(x)=P(τ_A≤T|X_t=x, τ_A>t)이다. 실패 표시를 포함하는 Markov 상태에서 정확한 역방향 식은 다음과 같다.

$$h_T(x)=1_A(x),\quad h_t(x)=1_A(x)+(1-1_A(x))\sum_y P_\pi(X_{t+1}=y|X_t=x)h_{t+1}(y).$$

x,y는 상태, t,T는 틱, h는 무차원. 연속 상태는 적분. 비Markov라면 필요한 이력까지 상태 확장. 실패 누적 조건이라면 현재 재고만이 아니라 누적 정지·전파 표시도 포함한다. 이 식에서 h는 이미 실패한 상태에서 1로 확장한 정의이다.

조건부 전이 P와 h_t(x)>0가 정확히 알려졌다면 실패로 조건화한 이상적인 전이는

$$q_t(y|x)=P_t(y|x)h_{t+1}(y)/h_t(x)\qquad (x\notin A),$$

(Doob h 변환의 유한 지평 형태, 식은 조건부 확률법칙에서 유도.) 최초 도달로 멈추는 경우 경로 비율은 h_0(x_0)로 망원곱이 된다. 이는 이상적인 참 h가 알려진 경우의 설명이지 실제 계산법이 아니다. 학습된 h가 0이라고 판단한 경로를 삭제하면 실제 h>0인 모드를 잃을 수 있으므로, 양의 방어 혼합으로 원래 분포를 보존한다. 기계학습을 훈련용 소형 정확망의 도달확률, 기준판의 재고 여유, 공용 차량·도크 자원 상태, 잔여 T−t에 적용할 수 있으나 큰 판에서 일반화 검증 필요. 수학적 관련 근거: https://doi.org/10.1137/24M1654750 ; https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

## 7. 순차 통계와 온라인 평가: 중간 성적을 보고 중단하더라도 판정이 유효하도록

Howard, Ramdas, McAuliffe, Sekhon (2021), Time-uniform, nonparametric, nonasymptotic confidence sequences, Annals of Statistics 49(2), 1055–1080, https://doi.org/10.1214/20-AOS1991 ; 저자 원문 https://arxiv.org/abs/1810.08240 . 시간에 대해 균일한 포함률의 confidence sequence(CS)를 제시한다. Karampatziakis, Mineiro, Ramdas (2021), Off-Policy Confidence Sequences, ICML, PMLR 139, 5301–5310, https://proceedings.mlr.press/v139/karampatziakis21a.html ; 적응적 평가의 gated deployment에 적용. Waudby-Smith, Wu, Ramdas, Karampatziakis, Mineiro (2024), Anytime-valid off-policy inference for contextual bandits, ACM/IMS Journal of Data Science 1(3), https://doi.org/10.1145/3643693 ; 공개 논문 https://jds.acm.org/files/JDS_Issue3_Paper1.pdf . 여기서는 원문/공개 초록에서 적응적 로깅 정책과 순차적 추론의 범위를 확인했다. contextual bandit의 보상·로깅 조건을 동적 DES에 그대로 적용하지 않는다.

### 7.1 실용적인 초도 구현

[확립] 다음과 같은 순차 보장은 일반적인 고정 n 95% 구간과 다르다.

$$P(\forall k\ge1:\ p\in [L_k,U_k])\ge 1-\alpha.$$

k는 시뮬레이터 틱이 아니라 독립 평가 단위의 배치 확인 횟수이다. [제안/직접 유도] 초도 구현에서는 사전 정한 확인 시점 n_k를 사용하고 α_k=α/[k(k+1)]로 분배한다. 각 확인 시점의 고정 표본 이항 CP 구간을 1−α_k 수준으로 계산하면 합집합 부등식과 Σα_k=α에 의해 모든 확인에서 동시에 유효하다. 0건 적중도 단측 상한 1−α_k^(1/n_k)을 기록한다(양측이면 각 꼬리 α_k/2). 다소 보수적이지만 구현·감사하기 쉽다. 더 효율적인 CS는 별도 검증한다. 근거: Howard et al. https://arxiv.org/abs/1810.08240 ; 기존 일반 보고서의 정확 이항 구간 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md .

적응적 IS는 매 근원 경로 i에서 과거 평가 정보 F_{i−1}에만 의존해 Q_i를 고르고 조건부 확률비를 보존하면 E[W_iY_i|F_{i−1}]=p. 원래 P를 ε만큼 섞는 전체 경로 혼합 Q_i=εP+(1−ε)R_i로 W_i≤1/ε=M이 실제로 증명되는 경우, 마팅게일 Hoeffding과 동일 오류 분배를 통해 보수적인 확인 시점 구간을 직접 구성할 수 있다.

$$\bar Z_n=n^{-1}\sum_iW_iY_i,\quad
r_k=M\sqrt{\log(2/\alpha_k)/(2n_k)},\quad
[L_k,U_k]=[\max(0,\bar Z_{n_k}-r_k),\min(1,\bar Z_{n_k}+r_k)].$$

Z_i∈[0,M]와 일정 조건부 평균이 전제다. 이 경계는 작은 p에 대해 너무 넓을 수 있다. 경로 전체를 섞는 것이 아니라 매 틱 ε 혼합을 하는 경우 전체 W 상한이 1/ε라고 잘못 사용하지 않는다. 미지 또는 무한 가중치 범위에서 위 수식을 그대로 적용하지 않는다. 분할은 독립 캠페인별 추정값이 [0,1]에 들어오는 방식인지 확인한 뒤 캠페인 단위에 동일 유계 평균 논리를 적용할 수 있다. 근거: https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1145/3643693 . 특정 IS/WE 조합에 최적화된 TAKT용 순차 구간은 not found.

### 7.2 공유 기준판과 대량 정책 비교

[제안] 같은 외생 경로 U를 두 정책으로 실행하고 사건 표시 차이를 D=Y_1−Y_0으로 기록한다. 독립 근원 경로 i에 공통 제안 Q_i를 쓰면

$$\widehat\Delta=n^{-1}\sum_iW_i(Y_{1i}-Y_{0i}),\quad
\Delta=p_1-p_0.$$

이것은 두 정책이 동일한 확률법칙 P의 충분한 외생 입력을 공유하고 W가 해당 공동 입력의 정확한 비율일 때의 식이다. 정책별로 가속 분포가 다르면 각자 정확한 비율을 사용하고 차이의 공분산을 직접 계산한다. 여러 후보가 같은 기준판을 공유하면 차이들이 서로 독립이 아니므로 독립 근원 경로 단위의 다변량 결과를 저장한다. 여러 개선 주장의 동시 판정은 사전 오류 예산 α_j를 배분하고 각 정책별 순차 오류 예산을 다시 α_j/[k(k+1)]로 쪼갤 수 있다. 탐색 과정에서 후보를 생성한 데이터를 최종 홀드아웃 평가로 재사용하지 않는다. 출처의 적용 범위: https://proceedings.mlr.press/v139/karampatziakis21a.html ; https://doi.org/10.1214/20-AOS1991 ; 일반 보고서의 CRN 짝 비교 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md .

## 8. 가속 추정기의 공통 진단: 독립 단위·ESS·분산의 분모

아래는 기존 공식의 재설명이 아니라 위 분야들에서 실제로 서로 다른 표본 단위를 통합할 때 필요한 인터페이스다. [제안/직접 유도] 모든 실험은 추정기 값, 계산비, 독립 단위, 모드별 기여를 함께 기록한다.

| 방법 | 추정 값 | 분산/ESS/주의점 |
|---|---|---|
| 독립 MC | ΣY_i/n | Bernoulli 분산 p(1−p)/n; n은 전체 경로 |
| 독립 IS | ΣW_iY_i/n | s²(WY)/n; ESS_w=(ΣW)²/ΣW², ESS_A=(ΣWY)²/Σ(WY)² |
| 독립 근원마다 m개 고정 자손 | Σ_i [I_i Σ_jY_ij/m]/n | 근원별 기여 Z_i의 표본분산/n. 분모는 n, n×m 아님 |
| 적응적 WE/분할 캠페인 | 캠페인별 최초도달 질량의 평균 | 독립 캠페인 수 G에 대한 표본분산/G; 자손은 독립 아님 |
| 조건부 MC | Σg(Z_i)/n | Var(g)/n; 조건부 확률을 정확히 적분한 경우 |
| 대용모형 감사 | ΣW[H+J(Y−H)/r]/n | 독립 경로 또는 근원 군집의 분산, 감사율과 오분류 기여 진단 |

s²는 n−1 분모의 표본분산. ESS는 무차원 지표, 가중치 제곱합이 0이면 미정의라고 기록한다. ESS_A는 관측된 실패 질량의 집중 정도이지 미탐지 모드의 존재나 정확 구간을 보장하지 않는다. 분할의 대표 근원별 질량 A_j에 대해서도 (Σ A_j)²/Σ A_j²를 계보 집중 진단으로만 저장한다. ESS를 독립 표본 수로 치환해 이항 구간을 만들지 않는다. 출처: WE https://doi.org/10.1021/acs.jctc.1C01154 ; CMC https://arxiv.org/pdf/2411.06640 ; MF 보정 관련 https://doi.org/10.1126/science.adi6000 ; 일반 보고서의 ESS 및 분할 검토 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md .

[제안] 가속 성능은 동일 벽시계(훈련 포함) 또는 명시한 동일 비용 예산에서 비교한다. V=독립 반복 추정치 분산, C=반복당 계산비(초 또는 전이 수), 상대 효율 E=(V_MC C_MC)/(V_alt C_alt). 분산 감소만 보고 비용 절감이라고 주장하지 않는다. 발표된 연구별 10배, 10^3배, 수백만 분산비는 측정량과 기준 모형이 각각 다르므로 평균·곱셈하지 않는다.

## 9. 추가 소형 정확망 실험 — 주변확률 동일, 의존 구조만 변경

기존 일반 보고서의 직렬 4단계+공통 충격 모형과 다른 시험이다. 금융 공통요인, 전력망 분기, 조건부 MC의 교훈을 묶어 새로운 두 네트워크를 만들었다. [자체 모형] 실제 공장 확률 아님. 이론적 동기 https://arxiv.org/pdf/2411.06640 ; https://arxiv.org/html/2403.15363 . 아래 수치는 직접 정의한 분포와 자체 코드에서 나온 것이며 외부 논문 수치가 아니다.

### 9.1 정확 확률과 사건 정의

3시점 유한 경로: t=0 공유 환경 Z∈{0,1}, t=1 상류 생산·공급 정지 A∈{0,1}, t=2 두 하류 공장이 그 공급에 의존한 채 보충 마감까지 대체 공급을 받지 못함 B_1,B_2∈{0,1}. T=2 전이(실제 판의 30초 틱과 연결하지 않은 축약 시험). 연쇄 실패 Y=A B_1 B_2. 이 모형에서 B_i는 A 이후의 조건부 하류 실패를 뜻하므로 상류에서 두 하류로 이어지는 전파성 사건으로 구성했다. 모형의 규칙이지 실제 공급망의 인과 관계를 발견한 것이 아니다.

P(Z=0)=0.99, P(Z=1)=0.01; a_z=P(A=1|Z=z)=(0.02,0.10), b_z=P(B_i=1|Z=z,A=1)=(0.04,0.20) (각 하류 동일 주변확률). 두 시나리오의 a,b,w를 동일하게 유지한다.

- I: Z,A가 주어진 조건에서 B_1,B_2 독립, d_z=P(B_1=B_2=1|Z=z,A=1)=b_z².
- II: 조건부 공통 장애 C~Bernoulli(c_z), c=(0.002,0.02). C=1이면 둘 다 실패, C=0이면 각각 독립 확률 b'_z=(b_z−c_z)/(1−c_z)로 실패한다. 그러면 각 B_i의 주변확률 b_z는 정확히 보존된다. d_z=c_z+(1−c_z)(b'_z)²=c_z+(b_z−c_z)²/(1−c_z).

$$p=\sum_{z=0}^1w_z a_z d_z.$$

| 모형 | d_0 | d_1 | 정확 p | 정상 환경 기여 / 전체 | 스트레스 환경 기여 / 전체 |
|---|---:|---:|---:|---:|---:|
| I | 0.0016 | 0.04 | 0.00007168 | 44.20% | 55.80% |
| II | 0.00344689 | 0.05306122 | 0.0001213097214837839 | 56.26% | 43.74% |

[자체 계산] 동일한 개별 하류 실패확률에서 II/I=약 1.69238. 독립 가정을 잘못 적용하여 II를 I로 계산하면 약 40.91% 과소평가한다. 스트레스 환경만 가속하되 정상 모드의 확률을 버리면 II의 참확률에서 약 56.26%가 사라진다. 이 차이는 표본오차로 해결할 수 없는 모형/지지집합 편향이다. 근거는 위 전확률 유도. 실제 공장 c의 수치 not found.

### 9.2 동일 기대 난수 비용의 반복 실험

[자체 실행] Python/NumPy/SciPy를 사용하여 고정 RNG seed 32026, 독립 외부 반복 1,000회씩 실시했다. 모형별 참확률을 알고 있으므로 RSE와 신뢰구간 포함률을 검증했다. 공통 요인을 먼저 뽑고 A=1일 때만 하류 결합사건 D=B_1B_2를 Bernoulli(d_z)로 축약 샘플링할 수 있다. 비용 비교는 이 논리적 생성과정의 기대 scalar 난수 개수 40,000으로 맞췄다. 실행 코드 자체는 이 과정의 동등한 binomial/multinomial 집계표본화를 이용하므로 벽시계 실측 가속은 아니다.

- MC: n=floor(40000/(2+E[a_Z]))=19,794. 일반 이항 표본 및 정확 양측 95% CP 구간.
- IS: Q(Z=1)=0.5, Q(A=1|Z)=0.5, Q(D=1|A,Z)=0.25. 양쪽 z에서 사건 확률 Q=0.0625. 사건의 기여 W=16w_z a_z d_z; 그 외 0. n=16,000, 평균과 표본분산 기반 95% 정규 구간.
- 분할: n=15,006 독립 근원에서 A=1이면 m=32 독립 자손의 D를 뽑음. 근원 기여 Z_i=I(A_i=1)K_i/32. 비용 2+32E[a_Z]. n 근원에 대한 95% 정규 구간.
- CMC: n=20,000, Z,A를 뽑고 하류 두 실패의 조건부 정확확률 d_z를 대입. 근원 기여 I(A=1)d_z. 95% 정규 구간.

E[a_Z]=0.0208. 모두 고정 표본, 이항·정규 구간을 사용했다. RSE=SD(1000개 반복 추정치)/p, 상대편향=(평균 추정치/p−1)×100%, 포함률=참 p를 포함한 반복 수/1000, 과소 상한율=상한 U<p인 반복 수/1000, VR=MC 추정치 경험 분산/각 방법 경험 분산. 단위는 확률 또는 %, VR 무차원.

| 모형 | 추정기 | 평균 추정확률 | 상대편향 % | RSE % | 95% 포함률 % | 과소 상한율 % | 0 추정 % | VR |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| I | MC | 7.4972214e-5 | 4.59 | 86.82 | 98.1 | 0.0 | 22.5 | 1 |
| I | IS | 7.1812711e-5 | 0.185 | 2.17 | 94.3 | 2.6 | 0 | 1599.80 |
| I | 분할 | 7.1106974e-5 | -0.799 | 21.10 | 94.3 | 5.2 | 0 | 16.93 |
| I | CMC | 7.1877200e-5 | 0.275 | 12.94 | 93.7 | 4.9 | 0 | 44.99 |
| II | MC | 1.1993533e-4 | -1.133 | 64.20 | 99.1 | 0.0 | 9.0 | 1 |
| II | IS | 1.2132958e-4 | 0.0164 | 2.06 | 95.5 | 2.3 | 0 | 969.16 |
| II | 분할 | 1.2144517e-4 | 0.112 | 17.36 | 94.2 | 4.9 | 0 | 13.67 |
| II | CMC | 1.2022270e-4 | -0.896 | 10.19 | 93.1 | 6.2 | 0 | 39.71 |

[해석] 이 장난감은 IS 제안분포를 설계하기 쉬워 분산비가 매우 높다. 실제 판에 그대로 적용할 수 없다. MC의 경험 편향은 정확한 불편성에도 유한 외부 반복의 잡음으로 생길 수 있다. CMC와 분할은 이론상 평균이 올바르더라도 정규 근사 구간의 실제 포함률이 95%를 밑돌 수 있다. 특히 II의 CMC 상한 누락이 6.2%로, 상측 오류 2.5%의 양측 명목 수준에 비해 높다. [제안] 아래 검증 계약에서는 이 구간 구성은 채택하지 않고, 더 좋은 구간·더 많은 독립 단위·검증된 순차법으로 재시험한다. 유효한 평균 추정기 자체를 편향됐다고 단정하지 않는다.

추가 계산: 각 모형에 대해 스트레스 환경만 남기는 지지집합 절단은 위 표의 모드 기여를 정확하게 잃는다. 또 귀무가정에 맞게 개별 주변확률을 검산해도 의존성 오류는 검출되지 않는다. 따라서 두 네트워크 모두 시험해야 한다. 원본 실험보다 확대된 모델의 실제 DES 실행 결과는 not found.

### 9.3 재현 코드(직접 실행한 전체 비교)

~~~python
import numpy as np
from scipy.stats import beta

rng = np.random.default_rng(32026)
R, budget, m = 1000, 40000, 32
w = np.array([.99,.01])
a = np.array([.02,.1])
b = np.array([.04,.2])
ea = w@a

for tag,c in [('independent',np.array([0.,0.])),
              ('common',np.array([.002,.02]))]:
    d = c+(b-c)**2/(1-c)
    p = w@(a*d)
    print(tag,'d=',d,'p=',p,'mode',w*a*d/p)
    out = {}
    for method,cost in [('MC',2+ea),('IS',2+.5),
                        ('split',2+m*ea),('CMC',2)]:
        n = int(budget/cost)
        e,covers,unders,zero = [],[],[],[]
        for _ in range(R):
            if method=='MC':
                k = rng.binomial(n,p)
                mu = k/n
                lo = 0 if k==0 else beta.ppf(.025,k,n-k+1)
                hi = 1 if k==n else beta.ppf(.975,k+1,n-k)
            else:
                if method=='IS':
                    hit = rng.multinomial(n,[.0625,.0625,.875])[:2]
                    v = 16*w*a*d
                    s,ss = hit@v,hit@(v*v)
                else:
                    z1 = rng.binomial(n,w[1])
                    z = np.array([n-z1,z1])
                    hit = rng.binomial(z,a)
                    if method=='CMC':
                        s,ss = hit@d,hit@(d*d)
                    else:
                        v = np.concatenate([
                            rng.binomial(m,d[j],hit[j])/m
                            for j in range(2)])
                        s,ss = v.sum(),v@v
                mu = s/n
                se = np.sqrt(max(0,(ss-s*s/n)/(n*(n-1))))
                lo,hi = max(0,mu-1.96*se),min(1,mu+1.96*se)
            e.append(mu)
            covers.append(lo<=p<=hi)
            unders.append(hi<p)
            zero.append(mu==0)
        e = np.array(e)
        out[method] = (n,e.mean(),(e.mean()/p-1)*100,
                       e.std(ddof=1)/p*100,
                       np.mean(covers)*100,np.mean(unders)*100,
                       np.mean(zero)*100,e.var(ddof=1))
    for key,val in out.items():
        print(key,val[:-1], 'VR=',out['MC'][-1]/val[-1])
~~~

코드는 수학적 축약 사건의 평가 시험으로, 엔진 전체의 상태복원·실제 난수 스트림·사건 장부 보존을 검증하지 않는다. 실행 환경의 라이브러리 버전은 이번 기록에서 별도 캡처하지 않았으므로 버전별 동일 난수 재현 보장은 not found.

## 10. 공개 연구·코드의 채택 목록 및 최근 동향 비교

| 공개 자료 / 연도 | 확인한 범위 | TAKT에 쓸 검증 |
|---|---|---|
| D2RL (2023), https://github.com/michigan-traffic-lab/Dense-Deep-Reinforcement-Learning ; https://doi.org/10.1038/s41586-023-05732-2 | 공개 README 및 논문의 코드/가공 데이터 제공 기록 | 환경 모델 vs 평가 샘플러 구분, 확률비 보존 |
| Gorka et al. (2024), https://github.com/j-gorka/RG_Cascade_Data ; https://github.com/phines/dcsimsep | README, 공개 N-2 합성 정전 자료 및 시뮬레이터 | 영향 그래프, 희귀 분류 오류, 조합별 가중 |
| TEAMS (2024/2026), https://doi.org/10.5281/zenodo.16878339 ; https://arxiv.org/html/2508.13120 | 논문 알고리즘과 공개 코드 선언, 실제 다운로드 not found | 분기 시점에 따른 자손 다양화, 수락/거절 구현 검증 |
| WESTPA 2.0 (2022), https://westpa.readthedocs.io/en/stable/index.html ; https://doi.org/10.1021/acs.jctc.1C01154 | 공식 문서와 논문 초록, 코드 실행 not found | 질량 보존, 흡수, 계보 및 독립 캠페인 |
| DLCommittor (2025), https://github.com/LinBoNUS/DLCommittor ; https://doi.org/10.1137/24M1654750 | SIAM 재현성 배지 및 코드 링크 | 고차원 도달확률 점수, 훈련/평가 분리 |
| PPI (2023), https://doi.org/10.1126/science.adi6000 | 논문 초록, 통계적 보정 방식 | 원본 감사, 예측 누락 탐지 |
| Off-policy CS (2021/2024), https://proceedings.mlr.press/v139/karampatziakis21a.html ; https://doi.org/10.1145/3643693 | 출판사 원문 페이지·공개 논문 기록 | 순차적 중단과 배치 판정 |

공개 코드를 실행해 서로 성능을 비교한 것은 아니다. 시뮬레이터의 입력 확률법칙까지 공개된 자동차 부품망 희귀 연쇄품절 벤치마크 및 실제 발생률과 검산 가능한 동일 데이터셋: not found. 해석적으로 확률이 알려진 추가 검증 분포로는 §9의 Bernoulli 혼합, 또는 다음 자체 유도 사례를 채택할 수 있다.

| 분포·실패 사건 | 정확 기준식 | 검출하려는 오류 |
|---|---|---|
| 공통환경 혼합 이항 K|Z=z~Binomial(m,b_z), K≥r | Σ_z w_z Σ_{k=r}^m C(m,k)b_z^k(1−b_z)^{m−k} | 주변 확률만 맞춘 독립 가정, 원인 과표집 |
| 이산시점 독립 충격 Bernoulli(a), T회 중 한 번 이상 | 1−(1−a)^T | 유한 지평, 종료 틱 누락 |
| 두 조건부 경로의 합집합 | p_1+p_2−p_{12} | 겹치는 모드 이중 계산 |
| §9 II에서 상류 사건 후 하류 모두 실패 | Σ_z w_z a_z[c_z+(b_z−c_z)^2/(1−c_z)] | 공동 장애, CMC/IS/분할, 지지집합 절단 |

m은 경로/구성원 수, r은 개수 임계, T는 이산 기회 횟수(틱 또는 이벤트, 사전 명시), a,b_z,c_z는 무차원 확률, p_{12}는 교집합 확률. 모두 시험용 가정의 정확식이지 현장 분포가 아니다. 이산 혼합의 배경 https://arxiv.org/pdf/2411.06640 ; 최초도달 배경 https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

## 11. 검증 계약: 정확 작은 판부터 보류 큰 판까지

[제안] 기존 보고서의 검증 V0~V5에 아래 인접 분야에서 드러난 실패 유형을 추가한다. 수치 기준은 소유자 승인 전 초안으로 외부 공통 표준 not found.

| 단계 | 독립 표본 / 검사 항목 | 승격 조건 |
|---|---|---|
| A0 정확식 | §9 I/II 및 별도의 소형 DES 전수열거, 서로 다른 모드의 정확 확률 | 동일 사건 및 T, 공동 분포의 질량 합 1, 모든 모드 확률 검산 |
| A1 경로 보존 | 같은 상태 복원, 이미 예약된 이벤트·공용 환경·흡수 질량 및 RNG 기록 | 가중합 질량 보존, 정확한 조건부 미래 및 지원 집합, 이벤트 순서·종료 틱 일치 |
| A2 추정기 독립 반복 | 독립 근원/캠페인, 동일 기대 연산 및 벽시계 비교, R≥1000 예시 | 편향 동등성(예: 상대 ±5%), 실제 포함률 및 상측 오류 확인, 모든 정확 시험 셀 통과 |
| A3 반례 | 공동 충격 제거, 늦은 분기, 과거로 부당 분기, H=0층 감사 0, ESS 높아도 모드 누락, 기준판 중복 | 오류 삽입 시 자동 탐지 및 확률 주장 차단 |
| A4 훈련 전용 판 | 점수·분기 시점·CE 및 감사율 최적화, 조건부 모형 학습 | 원인별 모드 보존, 훈련비용 기록, 평가용 시드·판 분리 |
| A5 보류 큰 판 | 고정 계약으로 MC·IS·WE/분할 및 가능 시 CMC, 정책 짝 비교, 원인과 초기 상태 층별 기록 | 신뢰구간/정확 모형 테스트 통과, MC와 가속 추정의 차이를 공동 공분산과 함께 비교; MC가 너무 부정확하면 불확정 |
| A6 배치 외부검증 | 실측 입력·판 가중치·공통원인·초기 상태 분포 추정 | 입력 불확실성 구간 별도 보고, 불명확하면 실제 배치 확률 not found |

핵심 근거: https://arxiv.org/html/2508.13120 ; https://arxiv.org/html/2403.15363 ; https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1126/science.adi6000 ; https://doi.org/10.1021/acs.jctc.1C01154 ; 기존 기본 계약 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md .

A2에서는 다음을 별도로 정의한다. 반복 r의 추정치 e_r, 구간 [L_r,U_r], 정확값 p*에 대해 B=(mean(e_r)−p*)/p*, V=Σ(e_r−mean(e))²/(R−1), coverage=Σ1{L_r≤p*≤U_r}/R, under=Σ1{U_r<p*}/R, over=Σ1{L_r>p*}/R. p*=0이면 상대편향 미정의, 절대편향으로 검사한다. 불편성의 수학적 조건과 반복 실험의 평균차는 서로 다른 증거다.

[제안] 명목 양측 95%의 상한 오차 목표 0.025와 하한 오차 목표 0.025를 기록한다. 운영상 허용차를 별도 사전 지정(예: 상한 누락 최대 0.05, 전체 coverage 최소 0.90), CP 단측 구간으로 실제 오류율/포함률의 불확실성을 판정한다. 예를 들어 under의 단측 상한≤허용치일 때만 해당 기준을 통과, 단측 하한>허용치면 거부, 그 사이는 불확정. 전체 셀 및 여러 후보를 동시에 승인한다면 오류 예산을 분배한다. §9의 II CMC와 I/II 분할은 경험적 상한누락이 4.9~6.2% 범위로 이 초안에서 즉시 승인할 수 없다(개별 구간에 대한 엄격한 통계 판정은 아직 하지 않음). IS 역시 다른 큰 판 및 모형들에서 시험하기 전에는 예비 결과일 뿐이다. 근거: Howard et al. https://doi.org/10.1214/20-AOS1991 ; 기존 보고서의 구간 검증 및 반례 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md . 실제 합격 수치는 본 연구의 선택사항이다.

### 11.1 지식베이스에 추가할 필드

일반 보고서의 evaluation_id, estimand_id, root_seed, split_genealogy, logP/logQ, paired_delta를 보존하면서 다음을 추가한다.

~~~yaml
adjacent_extension:
  deployment_joint_law:
    common_regime_version: ...
    marginal_law_version: ...
    conditional_dependence_contract: ...
    weight_uncertainty_set: ...
  fork_diagnostics:
    forward_or_retrospective: ...
    conditional_acceptance_rule_version: ...
    dispersion_metric: ...
    lead_time_ticks: ...
    diversity_by_failure_mode: ...
    active_absorbed_mass_balance: ...
  surrogate_audit:
    surrogate_hash: ...
    audit_probabilities_by_stratum: ...
    original_solver_hash: ...
    false_negative_weighted_mass: ...
    correction_estimate_and_interval: ...
  conditional_mc:
    integrated_variables: ...
    exact_conditional_probability_proof: ...
  sequential_inference:
    independent_unit: ...
    confidence_sequence_method: ...
    alpha_budget_by_policy: ...
    checkpoints: ...
    stopping_rule: ...
    shared_baseline_cluster_id: ...
  exact_dependence_test:
    oracle_id: ...
    same_marginals_different_dependence: ...
    mode_contributions: ...
    upper_miss_rate_and_interval: ...
  transfer_limit:
    target_population: ...
    evidence_urls: []
    external_calibration_status: not_found
~~~

[제안] 원인 비중·초기 상태·시간창·사건 정의·추정기·독립 단위·정책 버전이 모두 식별되는 평가만 개선 근거로 승격한다. 단순 발견된 시나리오, 위험 점수, 물리적 재현, 배치 확률을 서로 다른 주장 종류로 저장한다. 근거: 분야별 원문들 https://doi.org/10.1038/s41586-023-05732-2 ; https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1021/acs.jctc.1C01154 ; https://doi.org/10.1007/s10479-022-04717-0 .

## 12. 한계와 구현 우선순위

2021~2026 자료 중심으로 선별했으며 모든 관련 학술 연구의 체계적 전수 검색은 아니다. 씨앗 2025 리뷰의 전문, 2024 전력망 CE 논문의 전문 및 세부 분산표, 2026 IEEE PES 논문의 저자·전문·수치, 2025 SIAM committor 전문 일부는 접근하지 못해 not found로 표시했다. 일부 PDF 스크린샷 요청 실패로 저자 PDF 텍스트 및 HTML 표에서 수치를 읽었다. TEAMS 2026은 저자 프리프린트 본문과 출판사 공개 초록·서지·자료 제공 선언을 조합했다. 발표된 분산감소·속도는 별도로 재현하지 않았고 공개 외부 코드 실행도 하지 않았다.

현재 프로젝트의 실제 연쇄 발생률, 운영 배치 가중치, 상관 구조, 현재 코드의 난수 접근 및 재시작 검증은 not found. §9는 직접 계산한 두 소형 축약망의 독립 반복이지 실제 Leipzig 또는 다른 대형판의 검증 결과가 아니다. 모델 오차와 Monte Carlo 오차를 분리한다. 2026년 논문의 특정 방법을 채택하는 것은 프로젝트 소유자 승인이 필요한 제안이다.

우선순위 제안: (1) 공통환경 조건부 법칙의 기록과 정확 소형망 두 종류의 테스트, (2) 원본 감사로 보정하는 단순 대용 모형 및 조건부 MC, (3) 질량·계보를 보존한 정방향 분할과 분기 다양화 측정, (4) 독립 캠페인/짝 단위의 순차 구간과 보류 대형판 평가, (5) 조기 소급 분기·학습된 강화학습 샘플러는 앞 단계가 통과한 뒤 연구한다. 이 순서는 프로젝트 제안이며 문헌의 효율 숫자를 보장하는 계획이 아니다.

## 13. 최종 표 — 이웃 분야·최근 동향 시각이 우리 사례에서 바꾸는 것

| 무엇을 바꾸는가 | 적용 조건 / 이전하지 않을 것 | 근거 URL |
|---|---|---|
| 공통 충격·비국소 영향 관계를 명시한 별도 정확망 | 동일 주변확률·상이한 의존성; 영향 그래프는 인과/확률의 증명이 아님 | https://arxiv.org/pdf/2411.06640 ; https://arxiv.org/html/2403.15363 |
| 위험 분류기가 안전이라도 원본 무작위 감사 및 보정 | 감사확률>0, 확률비·원본 대응 보존; 단순 안전 분류 폐기 금지 | https://doi.org/10.1126/science.adi6000 ; https://doi.org/10.1137/15M1046472 ; https://arxiv.org/html/2403.15363 |
| 분기 시점·자손 다양화 시간을 측정 | 정방향부터; 조기 소급 분기는 정확 조건부 수락 필요, 기후의 재현기간·속도 이전 금지 | https://doi.org/10.1029/2024MS004264 ; https://doi.org/10.1029/2025MS005456 ; https://arxiv.org/html/2508.13120 |
| 학습 샘플러와 평가 정책의 역할 분리 | 원래 운용 분포·변경 확률비 필요, 안전상태 압축의 시간/확률 보존 | https://doi.org/10.1038/s41586-023-05732-2 ; https://www.nature.com/articles/s41467-026-69761-x |
| 조건부 정확 적분을 네 번째 비교 추정기로 추가 | 조건부 확률을 알 때만; 정적 금융 모형·수백만 분산비 직접 이전 금지 | https://doi.org/10.1007/s10479-022-04717-0 ; https://arxiv.org/pdf/2411.06640 |
| 분할을 가중치/흡수/계보 장부로 구현 | 자손을 독립 n으로 세지 않음; 정상상태 반응률을 최초도달 확률로 대체 금지 | https://doi.org/10.1021/acs.jctc.1C01154 ; https://westpa.readthedocs.io/en/stable/index.html |
| 학습된 도달확률 점수를 샘플러 안내로 제한 | 소형 DP 검증과 모드 보존, 점수 자체는 p 아님 | https://doi.org/10.1137/24M1654750 ; https://www.nature.com/articles/s43588-025-00799-5 |
| 순차 중단·공유 기준판·다수 후보의 오류 예산 명문화 | 독립 전체 경로/짝/캠페인 단위; contextual bandit 정리를 무조건 이식 금지 | https://doi.org/10.1214/20-AOS1991 ; https://proceedings.mlr.press/v139/karampatziakis21a.html ; https://doi.org/10.1145/3643693 |
| 원본과 가속의 검증은 참확률 소형망→보류 대형판 | 편향·상한 누락·비용을 별도 판정; 미확인 배치 확률은 not found | https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; https://arxiv.org/html/2403.15363 ; https://doi.org/10.1214/20-AOS1991 |

