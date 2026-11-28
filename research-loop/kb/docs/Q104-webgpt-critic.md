---
id: Q104-webgpt-critic
question_id: Q104
domain: logistics
source: webgpt-critic
title: 순회 검토와 연속 검토의 재고 기준
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 주기 검토 정책 선택지 없음
---
# Q104 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 주기적 주문 수락과 재주문 규칙: 반증, 실패 사례 및 채택을 기각하는 실험

조사일: 2026-11-29. 이 문서는 Q104의 일반론 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q104/webgpt.md)를 GitHub에서 읽은 후, 그 보고서에 없는 반대 증거를 우선 탐색한 별도 시각의 조사다. 일반론의 보호기간, 재고포지션, 주문배수 정의는 검증에 필요한 만큼만 사용한다. Deep Research는 사용하지 않았다.

## 1. 결론: 보호기간은 필요한 시간 구조이지 충분한 정책 검증이 아니다

주문이 정해진 시점에만 수락되는 환경에서 다음 주문의 입고까지 걸리는 시간을 무시하는 것은 물리적인 위험을 누락하는 것이다. 그러나 그것을 반영해 재고 목표를 높이면 항상 결품·총비용이 내려간다는 결론은 성립하지 않는다. 다음과 같이 반대 증거가 서로 다른 방향을 가리킨다.

| 반대 증거 | 증거 성격 | TAKT에서 의심해야 할 것 |
|---|---|---|
| 잠비아 월별 max-min 보충에서 공급센터에 재고가 충분해도 계절적 결품 재발; 일부 권장 보정은 거의 효과가 없거나 악화 | 실제 재고기록 + 검증된 모형에 의한 후속 분석 | 과거 소비량 기반 목표 및 평균 리드타임의 계절적 편향. Leung et al. (2016) https://doi.org/10.1371/journal.pone.0156026 |
| 예측값의 오차가 여러 기간에서 상관되면 안전재고 계산이 과소 | 수학적 결과와 수치 실험 | 30초 틱의 표준편차에 기간의 제곱근을 곱하는 방식. Prak et al. (2017) https://doi.org/10.1016/j.ejor.2016.06.035 |
| 입고 순서가 뒤바뀌면 전통적인 리드타임 수요 기반 안전재고가 과대할 수 있음 | 분석·시뮬레이션 | 재고포지션의 미입고 수량 전체를 동일 시각에 쓸 수 있다고 가정하거나, 반대로 순서 역전을 무조건 위험으로 처리하는 것. Bradley & Robinson (2005) https://doi.org/10.1287/msom.1050.0085 ; Bischak et al. (2014) https://doi.org/10.1111/poms.12072 |
| 일반적인 base-stock이 lost-sales에서는 열등할 수 있음 | 최적화 비교 | 미충족 수요가 남는지 사라지는지 혼용하는 것. Zipkin (2008) https://doi.org/10.1287/opre.1070.0471 |
| 예측 정확도가 높아도 재고운영 성과가 더 좋지 않을 수 있음 | 실제 판매 시계열을 이용한 모의 실험 | RMSE 개선을 구매량 규칙의 실효성으로 간주하는 것. Theodorou et al. (2025) https://doi.org/10.1016/j.ejor.2024.12.033 |

판정은 세 층으로 분리해야 한다. **확립:** 각 논문의 명시된 가정 아래 성립하는 수학적 결과와 실제 관측된 현상. **조건부:** 수치 실험이나 특정 현장의 추정치. **미입증:** 자동차 조립 BOM, 트럭·도크, 유한 기간 비용을 결합한 우리 판에서 동일한 효과가 난다는 주장. 해당 5개 지역 모델에서 주기 수락 정책의 독립적 재현 실패나 우월성을 검증한 공개 연구는 **not found**다. 이 문서의 소형 반례와 실험 계획은 연구 제안이지 TAKT 실행 결과가 아니다.

## 2. 현장 반례: 월별 재주문 규칙을 준수하고도 결품이 발생했다

### 2.1 잠비아 의약품 공급망 — 가장 직접적인 유사 사례

Ngai-Hang Z. Leung, Ana Chen, Prashant Yadav, Jérémie Gallien (2016), “The Impact of Inventory Management on Stock-Outs of Essential Drugs in Sub-Saharan Africa: Secondary Analysis of a Field Experiment in Zambia”, *PLoS ONE* 11(5), e0156026. 공개 전문: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0156026 ; DOI: https://doi.org/10.1371/journal.pone.0156026 .

해당 현장에서는 월별 보충 주문에서 과거 월평균 출고량에 정해진 배수를 곱하여 최대 재고를 정했다. 145개 의료시설의 2009–2010년 일별 기록을 조사한 결과, 2009년 4분기의 낮은 결품이 2010년 1분기에 다시 증가했다. 일부 품목은 조사시설의 약 30%까지 재고가 없었다. 당시 중앙 창고 공급이 부족한 상황은 아니었다. 저자들은 계절적 수요 변화와 배송 접근성 악화, 과거 출고량으로부터 수요를 계산한 방식이 함께 작용했다고 해석했다.

연구에서 사용된 기준형을 단순화하면 다음과 같다.

$$
S_k=m\bar I_k,\qquad q_k=[S_k-OH_k-OO_k]^+.
$$

여기서 \(m\)은 월 단위 커버 배수, \(\bar I_k\)는 월평균 출고량[단위/월], \(S_k,q_k,OH_k,OO_k\)는 각각 목표 재고, 주문량, 가용 실물재고, 미입고 주문량[단위]이다. 정책 구조는 고정 목표가 아닌 이동평균 기반 max-min이다. 표준 규칙 전체의 실패가 아니라 **이와 같은 목표량 산정법 및 현장의 운영 가정이 실패**한 것이다. 출처: 위 논문의 Introduction, Methods, Results.

| 결과 (논문 Figures 5, 7, 8) | 값·분모 | 증거 종류 |
|---|---|---|
| 기준 4개월 커버 | 연간 수요 수량 충족률 약 88% | 모의 실험 평균 |
| 5·6개월로 증가 | 충족률 95%, 97%; 최대 재고 6, 7.8개월분(기준 4.3개월분) | 모의 실험, 재고 비용의 반대급부 |
| 과거 6개월 출고량 사용 | 88% → 87.5% | 모의 실험, 부정적 결과 |
| 과거 1개월 출고량 사용 | 92%, 평균 재고 2 → 2.7개월분 | 모의 실험, 교환관계 |
| 평균 배송 리드타임 1주 증가 | 기준 충족률 88% → 83% | 모의 민감도 |
| 현장 결과 | 일부 AL 제형 최대 약 30% 시설 결품 | 시설-품목-날짜별 가용 표본 비율 |

표 전체 출처: https://doi.org/10.1371/journal.pone.0156026 . 실험의 충족률은 공급 즉시 충족한 수량/총수요 수량이며 현장 결품 시설 비율, 주문 단위 OTIF와 동일하지 않다. 연구는 주 단위 모형이며 일반 시나리오당 10만 반복, 2년 초기 안정화, 3년 수집이었다. 실제 자료에 기초한 보정 및 모형 검증이 있어도 이 수치를 우리 8.6일 판의 인과적 효과로 옮길 수 없다. 논문 자체의 사후 분석을 독립 연구팀에 의한 정확한 재현으로 간주하지 않는다.

### 2.2 반대 방향도 있다: 물류 구조를 바꾸면 실패 원인을 완화할 수 있다

Monique Vledder 외(2019), “Improving Supply Chain for Essential Drugs in Low-Income Countries: Results from a Large Scale Randomized Experiment in Zambia”, *Health Systems & Reform*. https://doi.org/10.1080/23288604.2019.1596050 . 439개 시설, 24개 지역의 현장 평가에서 더 직접적인 주문·cross-docking 구조가 비교 대상보다 결품을 감소시켰다. 저자가 제시한 소아 말라리아 의약품 예에서 결품 빈도 47.9%→13.3%, 분기 중 결품일수 27→5일이었다. 이는 발주 목표량만 바꾼 처치가 아니다. 따라서 앞 절의 실패는 주기 수락 자체가 나쁘다는 증거가 아니며, 정책 준수와 주문·운송·배분 구조의 개선을 분리해야 한다. 위 두 연구는 연관된 잠비아 실험을 다루므로 서로 독립적인 자동차 공급망 재현 두 건으로 집계하면 안 된다.

## 3. (a) 의사결정 정의부터 공격한다: 무엇을 알고 언제 주문할 수 있는가

기존 일반론 보고서는 plant × item × acceptance epoch를 의사결정 행으로 삼았다. 이번 검토에서는 공급처 및 물류 제약 단위를 추가하고 그 행의 정보 시점을 엄격하게 분리한다. 이하 수식·스키마는 문헌에서 확인한 가정을 우리 시스템에 맞춰 명시한 **제안 규약**이며, 관련 실증 근거와 수학적 반례를 덧붙인다.

### 3.1 실물재고·재고포지션·가용 재고가 일치한다는 숨은 가정

\[
IP_{pi}(a_k^-)=OH_{pi}(a_k^-)+\sum_{j\in\mathcal O_{pi}(a_k^-)}r_j-B_{pi}(a_k^-).
\]

\(p\)=수요 공장, \(i\)=부품, \(a_k^-\)=수락 직전 스냅숏, \(OH\)=물리적 재고, \(r_j\)=이미 수락되었으나 아직 입고되지 않은 발주 \(j\)의 미입고 잔량, \(B\)=해당 재고에서 충당해야 하는 유효 미충족 수요. 수량 단위는 모두 해당 부품의 기본 UOM이다. 이미 차감한 예약량을 \(B\)로 다시 차감하지 않는다. 공급처가 두 곳이면 동일한 공장·부품의 IP를 두 번 사용해 독립적으로 발주하지 않도록 공급처별 할당을 기록한다. 제약에 걸려 거절된 수량은 \(OO\)가 아니다.

실물과 장부가 정확하다는 가정은 실증적으로 안전하지 않다. Nicole DeHoratius & Ananth Raman (2008), *Management Science* 54(4), 627–641은 한 소매업체 37개 점포 약 37만 재고 기록 가운데 65%가 실물 수량과 불일치했다고 보고했다. 이는 기록 단위의 불일치 비율이지 물량 손실률이나 제조업의 오차율은 아니다. https://doi.org/10.1287/mnsc.1070.0789 .

TAKT는 실물 상태를 정확히 알고 있다고 가정할 수 있지만, 실제 현장 데이터로 이전하려면 \(IP^{obs}=IP^{true}+\epsilon\)을 분리한다. 시뮬레이션의 정확한 상태를 현실 운영자가 알 수 있는 상태로 간주하면 검증이 성립하지 않는다. 재고오차 분포, 허용 오차, 대사 주기는 우리 적용 공장별 공개자료 **not found**. 민감도 실험은 측정 오차를 임의로 가정하되 그 결과를 실증치로 제시하지 않는다.

### 3.2 결정과 실행 사건을 분리하는 계측 계약

| 관측 사건/키 | 결정 전에 읽을 수 있는 정보 | 사후에만 기록할 정보 |
|---|---|---|
| supplier × plant × item × calendar slot | 수락 가능 여부, 다음 슬롯, 주문배수, 계약상 최소량, 현재 알려진 할당 | 실제 수락·거절·부분 수락량 |
| 발주/PO ID | 발주 시각, 수락 잔량, 현재 ETA 및 ETA 산출 시각 | 상차·도착·검수·가용 전환 틱, 실제 도착량 |
| plant × item × demand ID | 공개된 작지/BOM, 예약, 과거 소비와 미충족량 | 실제 충족량과 최초 부족 시점 |
| plant × batch ID | 필요한 부품 수량과 라인 상태 | 실제 배치 시작, 부족 원인 집합, 정지 틱 |

정보집합 \(\mathcal F_k\)는 슬롯 시각까지 공개된 정보로 한정한다. 미래 실현값은 평가에만 사용한다. 알려진 생산계획과 실제 미래 소비는 별개다. 수락 시각에 입고와 소비가 겹치면 이벤트 우선순위를 고정한다. 정책 A/B가 같은 시각에 다른 순서로 재고를 관찰하면 보호기간 효과로 오인된다. 이는 설계 규약이다. 주문·충족·재고 기록을 구분해야 한다는 외부 실무 근거는 DHIS2의 물류 데이터 요구사항 https://docs.dhis2.org/pt/implement/logistics/data-quality-and-data-use.html 이다.

### 3.3 출고량만으로 잠재 수요를 관측한다는 오류

재고부족이 있으면 단일 품목·즉시충족 모형에서 관측 출고량 \(Y_t=\min(D_t,OH_t)\)이다. \(D_t\)는 잠재 수요, 단위는 부품 수량/기간. 따라서 \(Y_t\le D_t\). 자동차 조립에서는 더 심각하다. 한 배치가 A와 B를 같이 요구할 때 B가 없으면 A의 재고가 넉넉해도 A 소비는 0이 된다. 이때 A의 소비 시계열 감소를 독립 수요 감소로 학습하면 후속 결품을 스스로 유발할 수 있다.

Christopher T. Conlon & Julie Holland Mortimer (2013), *American Economic Journal: Microeconomics* 5(4), 1–30은 4시간 단위 제품 가용성 기록을 활용해 수요를 재추정했을 때 가용성 변화를 무시한 수요모형과 유의한 차이가 생기고 결품의 수익 영향도 더 크게 예측됨을 보고했다. https://doi.org/10.1257/mic.5.4.1 . 잠비아 연구 역시 과거 출고량을 사용하는 보충 규칙의 자기강화적 결품 가능성을 설명한다. https://doi.org/10.1371/journal.pone.0156026 .

**우리 판의 반증 시험:** 발주 정책에 제공하는 신호를 실제 소비 vs 정책과 독립적으로 공개된 요구량/BOM 수요로 나누어 비교한다. 두 정책이 서로 다른 미래 소비를 만들어내므로 소비 추정 오차만 비교하는 것은 부족하다. 작지 ID와 원래 요구량을 보존하여 정책으로 인한 소비 검열과 외생 수요 변화의 영향을 분리한다. 단, 계획된 작지가 모두 실제 요구량과 일치한다는 보장은 없다.

## 4. (b) 표준 공식이 깨지는 수학적 조건과 대안

### 4.1 보호기간의 분산: 독립 예측오차라는 가정이 자주 실패한다

일반론의 \(P=R+L\)에서 \(R\)은 수락 간격, \(L\)은 수락부터 가용 입고까지 리드타임이다. 여기서는 한 개의 수요 관측 기간을 day 또는 사전 고정한 집계 단위로 두고, \(P\)를 정수 기간 수 \(n\)으로 환산한다. 틱 30초를 수요 표본의 독립 단위로 간주하지 않는다.

\[
E_{k,n}=\sum_{h=1}^{n}e_{k,h},\quad
e_{k,h}=D_{k+h}-\hat D_{k+h\mid k}.
\]
\[
\operatorname{Var}(E_{k,n})
=\sum_{h=1}^{n}\operatorname{Var}(e_{k,h})
+2\sum_{h<j}\operatorname{Cov}(e_{k,h},e_{k,j}).
\]

\(D,\hat D,e,E\)는 수량[단위], 분산·공분산은 [단위²]. 각 \(e_{k,h}\)는 동일한 forecast origin \(k\)에서의 예측오차다. 공분산이 양이면 분산을 단순 합한 안전재고는 과소가 되고, 음이면 반대도 가능하다. 제곱근 스케일링은 오차 분산이 같고 공분산 합이 0인 경우에만 분산식에 일치한다.

더 직접적인 예로 실제 수요가 iid, 평균 \(\mu\), 분산 \(\sigma^2\)이고 과거 \(m\)개 독립 관측의 표본평균 \(\bar D\)를 모든 미래 기간의 예측으로 사용하는 경우를 생각한다. 과거와 미래가 독립이라면 아래 식을 직접 유도할 수 있다.

\[
\operatorname{Var}\left(\sum_{h=1}^{n}D_{k+h}-n\bar D\right)
=n\sigma^2+n^2\sigma^2/m.
\]

실제 평균이 알려진 경우에만 두 번째 항이 사라진다. \(n=m=4\)라는 합성 예에서는 순진한 분산의 2배, 표준편차의 \(\sqrt 2\)배이다. 이 비율은 관측치가 아니라 산술적 반례다.

Prak, Teunter & Syntetos (2017), *European Journal of Operational Research* 256(2), 454–461은 일정 리드타임과 정상적 수요 수준의 예측 모형에서도 안전재고가 최대 30% 낮아지고 서비스가 목표보다 최대 10% 낮아질 수 있다고 보고했다(저자 초록의 상대적 표현이며 10 percentage points로 임의 변환하지 않음). https://doi.org/10.1016/j.ejor.2016.06.035 ; 저자 기관 원문 안내 https://research.rug.nl/en/publications/on-the-calculation-of-safety-stocks-when-demand-is-forecasted/ .

후속 연구 Patrick Saoud, Nikolaos Kourentzes & John E. Boylan (2022), *Omega* 110, 102614는 세 가지 리드타임 분산 근사를 평가하여 누적예측오차 기반 방식이 서비스 목표에 더 잘 맞았다고 보고한다. https://doi.org/10.1016/j.omega.2022.102614 . M. Zied Babai, Dai Yong, Li Qinyun, Aris Syntetos & Wang Xun (2022), *EJOR* 296(3), 846–861은 확률적 리드타임과 ARMA(1,1) 수요에서 양의 자기상관일 때 전통적 전략의 열등성을 지적한다. https://doi.org/10.1016/j.ejor.2021.04.017 . 서로 유사한 방법론의 후속 검토이지 동일 데이터·동일 조건에서의 공식적인 독립 재현 실패로 부르지는 않는다.

**권고:** 학습 구간의 rolling-origin 누적오차 \(E_{k,n}\) 분포를 직접 사용하거나 일정한 수요·리드타임 조건에서 위 분산을 검산한다. 여러 \(n\) 및 캘린더 구간을 섞을 때 표본 수와 중첩을 기록한다. 8.6일 판 내부의 겹치는 관측들을 독립 표본으로 세지 않는다. 표본이 부족한 꼬리는 **not found**로 표시하고 합성 스트레스 테스트로만 취급한다.

### 4.2 임의 리드타임에 평균만 대입하면 방향조차 틀릴 수 있다

수요 \(D_h\)가 iid이고 랜덤한 기간 \(N=R+L\)이 수요 과정과 독립이라면, 총분산 법칙으로 다음이 성립한다.

\[
E[D_N]=\mu E[N],\qquad
\operatorname{Var}(D_N)=\sigma^2 E[N]+\mu^2\operatorname{Var}(N),
\quad D_N=\sum_{h=1}^{N}D_h .
\]

이는 독립 랜덤 합의 수학적 관계이다. \(N\)은 기간 수, \(\mu\)는 기간당 평균 수요, \(\sigma^2\)는 기간별 수요량 분산. 수요 피크가 공유 트럭/도크 혼잡을 동시에 증가시킬 경우 독립 가정은 성립하지 않는다. 그 경우 조건부 시나리오로 공동 표본을 구성하고 식을 기계적으로 쓰지 않는다. 계절 수요와 계절 배송 지연이 동시에 문제를 일으킨 현장 근거: Leung et al. (2016) https://doi.org/10.1371/journal.pone.0156026 . 예측·확률 리드타임 연구: Babai et al. (2022) https://doi.org/10.1016/j.ejor.2021.04.017 .

또 다른 방향의 오류는 **order crossover**다. 앞 발주가 늦어 후속 발주보다 뒤에 도착할 수 있다. \(\tau_j=a_j+L_j\)라 하면 \(j<k\)인데 \(\tau_k<\tau_j\)인 쌍이다. James R. Bradley & Lawrence W. Robinson (2005), *Manufacturing & Service Operations Management* 7(4), 319–329는 독립 확률 리드타임/주기 검토에서 단순 리드타임 수요가 아니라 재고 부족분(shortfall)의 분포로 목표를 정해야 한다고 분석했다. https://doi.org/10.1287/msom.1050.0085 . Diane P. Bischak, David J. Robb, Edward A. Silver & Joseph D. Blackburn (2014), *Production and Operations Management* 23(5), 762–772는 역전을 무시하면 실효 변동을 과대 추정하고 비용을 늘릴 수 있음을 분석·모의 실험으로 보였다. https://doi.org/10.1111/poms.12072 . Robinson & Bradley (2008), *MSOM* 10(2), 325–327의 개선 근사는 해당 수치 실험의 최적 비용 대비 평균 0.05% 초과였다. 이 값은 그 모형의 비교 비용이며 TAKT 오차 상한이 아니다. https://doi.org/10.1287/msom.1070.0160 .

Stephen M. Disney, Arnold Maltz, Xun Wang & Roger D.H. Warburton (2016), *EJOR* 248(2), 473–486은 실제 글로벌 물류 기록에서 정규 리드타임 수요 가정이 맞지 않는 사례를 연구의 출발점으로 삼았으며, 확률 리드타임 환경에서 최소 안전재고 또는 재고분산이 최소 비용을 뜻하지 않음을 보였다. https://doi.org/10.1016/j.ejor.2015.07.047 .

**우리 판에서의 정의:** 공급처가 엄격히 FIFO로만 순차 입고하는지, 트럭별 병렬 이동이나 부분 입고로 역전이 가능한지 먼저 측정한다. 관측된 역전 비율은 역전한 비교 가능 발주 쌍 수/비교 가능한 발주 쌍 수로 별도 집계한다. 실제 미래 도착시각을 알고 있는 것처럼 쓰지 않고, 현재 알려진 ETA와 예측 도착 시나리오를 구분한다. 5개 판의 실제 역전율 및 그 외부 실측 비교값 **not found**.

### 4.3 동일한 IP라도 가까운 미래의 결품 위험은 다르다

다음은 본 조사에서 만든 합성 반례다. 두 상태의 현재 가용 OH=0, 미입고 10, 미충족 0이어서 IP=10이다. 목표 S=10이면 표준 주문량은 두 경우 모두 0이다. 내일 수요 5, 다음 신규 발주 입고는 모레라고 하자. 상태 A는 기존 주문 10이 오늘 밤 입고, 상태 B는 사흘 후 입고한다. A는 내일 수요를 충족할 수 있으나 B는 아니다. 이는 같은 IP라도 pipeline의 시간 정보가 결품을 결정한다는 논리적 반례다. 현재 추가 발주도 내일 결품을 못 막을 수 있으므로 재주문 목표와 긴급 수송 가능성을 분리한다. 위 crossover 문헌(https://doi.org/10.1287/msom.1050.0085)과 같은 문제의식이나 이 숫자는 독자적 반례이다.

대안으로 시간별 projected net balance를 계산한다.

\[
X_k(u,\omega;q)=OH_k-B_k+
\sum_{j\in\mathcal O_k} r_j(u,\omega)
+A_k(u,\omega;q)-D_k(u,\omega)
\]

\(u\)는 수락 이후 시간[틱], \(\omega\)는 결정 시점 정보에 조건부인 미래 시나리오, \(r_j(u,\omega)\)는 발주별 그 시각까지의 누적 가용 입고량, \(A_k\)는 지금 주문의 누적 가용 입고량, \(D_k\)는 이후 누적 요구 수량이다. 전량 주문수락, backlog 보존, 수량 가산이 가능한 단일 품목의 단순 시간축 장부이며, 결합된 BOM·도크는 별도 모형을 거쳐야 한다. 취소 및 재고 손실은 별도 항목으로 기록한다. 같은 \(q\)에서도 중간 최솟값 \(\min_u X_k(u,\omega;q)\)의 음수 여부가 품절 위험을 나타낸다.

보호기간 후보 \(P_k=(a_{k+1}-a_k)+L_{k+1}\)를 포함하되 실제 주문 도착 역전, 컷오프 누락, 달력상 휴무를 시나리오에 명시한다. \(\Pr(\min_u X_k<0\mid \mathcal F_k)\le 1-\alpha\)라는 위험 제한을 도입할 수 있지만 물류 용량이 부족하면 이를 만족하는 주문량이 존재하지 않는다. 이 경우 infeasible로 기록하고 무한 증량을 하지 않는 것이 본 연구의 제안이다.

### 4.4 배수 올림이 경제적 최적해라는 주장은 반례가 있다

주문배수 \(Q>0\)과 최소 주문량 \(M\ge0\), 수락 가능 물량 상한 \(U\)가 독립적으로 존재할 수 있다. 모두 [부품 단위]이다. 가능한 주문 집합을
\[
\mathcal Q=\{0\}\cup\{nQ:n\in\mathbb Z_{>0},\ nQ\ge M,\ nQ\le U\}
\]
로 정의한다. 최소배수 올림은 목표량을 충족하는 가능한 가장 작은 주문일 뿐이다. 목표 미달 시 품질·비용 최적성이 자동으로 따라오지 않는다. \(U\)가 무한이고 \(M=0\)일 때 \(0\le IP+q-S<Q\)는 \(IP<S\)인 경우에 한해 성립한다. 최소량이 별도로 붙으면 이 overshoot 상한 자체가 달라진다.

G.P. Kiesmüller, A.G. de Kok & S. Dabia (2011), *International Journal of Production Economics* 133(1), 280–285는 단일품목·단일단계의 MOQ 제약에서도 최적정책 구조가 복잡하므로 사용하기 쉬운 근사정책을 비교했다. https://doi.org/10.1016/j.ijpe.2010.03.019 . Han Zhu, Xing Liu & Youhua Chen (2015), *IJPE* 168, 21–30은 MOQ와 배수 제약을 함께 고려한 2개 파라미터 정책과 단일 파라미터 정책을 장기 평균 비용으로 비교했다. 대부분의 실험에서 양쪽이 잘 작동했으나 수요 변동이 작은 일부에서는 두 파라미터 방식이 의미 있게 더 좋았다. https://doi.org/10.1016/j.ijpe.2015.06.008 . 그 격차의 정확한 범위와 자동차 부품 MOQ 값은 이번 접근 가능한 초록에서 **not found**.

우리의 반례: \(IP=9,S=10,Q=100,M=0\)이면 올림 주문량 100, 목표 초과 99다. 다음 기간까지 부족 1단위의 회피 가치가 99단위 추가 보유·운송비보다 작으면 주문하지 않는 것이 비용상 더 좋을 수 있다. 이는 제시한 가정 아래의 계산이지 현장 수치가 아니다. 또한 주문량이 이미 동일 배수로 올림되는 두 목표의 결과는 같을 수 있다. 목표 변화만 보고 레버 효과가 발생했다고 판정하지 않는다.

### 4.5 고정 목표의 최적성과 유한 기간의 최적성은 다르다

Ganesh Janakiraman & Robin O. Roundy (2004), *Operations Research* 52(5), 795–803은 주기 검토, 비역전 확률 리드타임, lost-sales 시스템에서 base-stock 수준에 대한 비용의 볼록성을 보였지만, 그 정책 계열이 일반적으로 최적은 아님을 명시했다. https://doi.org/10.1287/opre.1040.0130 . Paul Zipkin (2008), *Operations Research* 56(5), 1256–1263은 일정 리드타임·확률 수요의 lost-sales 문제에서 표준 base-stock 정책이 성과가 나쁘다고 보고했다. https://doi.org/10.1287/opre.1070.0471 . 정확한 최적 대비 격차 표는 이번 접근 가능한 초록에서 **not found**.

반면 Woonghee Tim Huh, Ganesh Janakiraman, John A. Muckstadt & Paat Rusmevichientong (2009), *Management Science* 55(3), 404–420은 lost-sales 비용/보유비 비율이 커질수록 최적 base-stock의 상대적 비용 격차가 0으로 가는 조건부 결과를 도출했다. 비율 100인 해당 수치 실험에서 최적 base-stock의 비용이 최적 비용의 1.5% 이내라고 보고했다. https://doi.org/10.1287/mnsc.1080.0945 . 두 연구가 단순 모순하는 것이 아니다. 상대 손실비, 기간, 수요와 정책 구조가 결과를 가른다.

TAKT에서는 미완료 작지가 남는 경우와 주문이 사라지는 경우가 다르며, 라인 정지비[비용/틱]를 lost-sales 손실비[비용/부품 단위]와 바로 비교할 수 없다. BOM 결합과 트럭비까지 더해지므로 위 100이라는 비율을 그대로 사용하지 않는다. 또한 Xiangyin Kong, Huihui Wang, Xi Chen & Gengzhong Feng (2020), *Operations Research Letters* 48(1), 9–17은 유한 계획기간·비정상 수요·총량 용량 약정·고정 발주비에서 상태 의존적인 \((s,S)\) 형태를 분석했다. https://doi.org/10.1016/j.orl.2019.10.006 . 이 특정 정리를 TAKT에 적용하는 것이 아니라 고정 파라미터의 최적성 가정을 의심하게 하는 근거로 사용한다.

### 4.6 공유 용량과 동시 BOM: 부품별 최적의 합이 공장 최적이 아니다

Gérard P. Cachon (1999), *Management Science* 45(6), 843–856은 고정 간격·고정 배수의 예정 발주에서 주문 시점의 균형 배치가 공급자 수요 변동을 줄일 수 있고 간격 또는 배수의 확대도 조건에 따라 공급망 비용을 줄일 수 있음을 보였다. https://doi.org/10.1287/mnsc.45.6.843 . 즉 단순히 짧고 빈번한 주문이 늘 낫다는 결론도 틀릴 수 있다. 반대로 많은 고객이 동일한 시각에 주문하고 공유 자원이 포화되는 우리 사례에 균형 배치의 결과를 그대로 이전해서는 안 된다.

Antoine Deza, Kai Huang, H. Liang & X.J. Wang (2020), *Discrete Applied Mathematics* 275, 29–41은 주기 검토 assemble-to-order 환경에서 공유 부품을 제품별로 분리하는 것이 특정 보상 최대화 상황에서 서비스율을 높일 수 있음을 분석한다. https://doi.org/10.1016/j.dam.2019.04.004 ; 저자 정보 https://experts.mcmaster.ca/scholarly-works/1702131 . 우리의 설계에 대한 직접적인 수치가 아니라 부품 공유, 배분과 서비스의 비단조성을 보여 주는 모형 근거다.

한 종류의 배치만 고려할 때 완성 가능한 최대 배치 수는
\[
b_{\max}(t)=\min_{i:b_i>0}\left\lfloor OH_i^{avail}(t)/b_i\right\rfloor
\]
이다. \(b_i\)는 배치당 부품 \(i\)의 요구 단위, \(OH_i^{avail}\)은 예약·품질 제한을 반영한 가용 단위. 모든 재고가 동일한 단위가 아니므로 부품별 부족률을 단순 합해 완성 가능 배치를 구할 수 없다. 다품종에서 배치 \(x_w\)의 동시 실행 제약은 \(\sum_w b_{wi}x_w\le OH_i^{avail}\)이며, 트럭 제약은 예를 들어 \(\sum_i v_i q_i^{load}\le K\)이다(\(v_i\): 부품 단위당 용적, \(K\): 가용 적재 용적). 무게나 운송 시간 제약은 별도로 추가한다. 이는 우리 모델의 단순한 물리적 제약식이다.

합성 반례: 내일 배치에 A=2, B=2가 필요하다. 현재 A=4, B=0, 주문배수 2, 한 트럭에서 내일 입고 가능한 총량은 2단위, A 우선 할당이다. 낮은 목표 \((S_A,S_B)=(2,2)\)는 A=0, B=2 주문으로 1배치를 시작한다. 높은 목표 \((6,6)\)는 A=2, B=6을 요청하고 먼저 A에 2단위를 배정하면 B의 입고가 0이어서 배치 시작이 불가능하다. 동일한 할당 순서와 동일 외생 용량에서도 재주문 목표를 높이는 것만으로 라인 성과가 악화될 수 있다. 수치는 직접 구성한 반례이며 TAKT에서 실제 A 우선 규칙이 작동한다는 주장이 아니다.

## 5. (c) 수치의 이전 범위와 서비스 지표 오용

아래 표는 일반론에 없던 부정적/경계적 수치를 구분한 것이다. 모두 해당 논문의 실험·현장 분모에만 적용한다.

| 문헌 | 보고한 수치/범위 | 조건 및 전이 금지 |
|---|---|---|
| Prak et al. (2017), EJOR | 안전재고 최대 30% 과소, 서비스 목표 대비 최대 10% 미달(원문 표현) | 일정 lead time, 수요 평균 추정오차. https://doi.org/10.1016/j.ejor.2016.06.035 |
| Prak & Teunter (2019), International Journal of Forecasting 35(1), 224–238 | 관측치 10개로 추정한 평균 정상 수요 예시에서 예측불확실성을 포함할 때 상대 절감 통상 10–30% | 비용 및 수요 모델에 의존; 우리 8.6일·30초 표본으로 대입 금지. https://doi.org/10.1016/j.ijforecast.2017.11.004 ; https://research.rug.nl/en/publications/a-general-method-for-addressing-forecasting-uncertainty-in-invent/ |
| Robinson & Bradley (2008), MSOM | 개선 근사의 비용 최적 대비 평균 +0.05% | 독립 stochastic lead time/역전; 전체 판 비용 아님. https://doi.org/10.1287/msom.1070.0160 |
| Huh et al. (2009), Management Science | lost-sales/holding 비용비 100일 때 1.5% 이내 | 높은 상대 부족 비용이 예외적으로 base-stock을 지지. https://doi.org/10.1287/mnsc.1080.0945 |
| Theodorou, Spiliotis & Assimakopoulos (2025), EJOR 322(2), 414–426 | M5의 7,500개 이상 시계열, 13개 예측법, 목표 90/95/99%, review 3/7/14/21일, lead time 3/9일 | 실제 소매 판매 이력과 시뮬레이션의 조합. 부족 비용이 보유비보다 높은 경우 특히 짧은 주기 및 간헐 수요에서 정확도 최상 예측이 비용 최상이라고 할 수 없다. https://doi.org/10.1016/j.ejor.2024.12.033 |
| Leung et al. (2016), PLoS ONE | 2.2–5.4주 평균 secondary lead time, 계절성 인자 1–3.4의 민감도 범위 | 의약품 월별 보충 연구의 실험 범위; 현장 자체는 주별 모형. https://doi.org/10.1371/journal.pone.0156026 |
| 우리 사례 | 자동차 부품별 안전재고 일수/배수, 주문수락 주기, 재고 오차율, 적재 및 리드타임 상관계수, 실제 fill rate 범위 | **not found**. 특정 공장 명칭을 사용한다고 실제 현장 값이 검증된 것은 아니다. |

### 5.1 서로 다른 분모를 같다고 부르는 오류

완전한 리뷰 주기 집합 \(C\)와 주기별 신규 요구량 \(d_c\), 그중 요구 즉시 충족한 양 \(f_c\)를 정의한다. \(0\le f_c\le d_c\), 동일 부품 단위이다.

\[
\beta_{\rm units}=\frac{\sum_c f_c}{\sum_c d_c},\quad
\beta_{\rm cyc}=\frac{1}{|\{c:d_c>0\}|}\sum_{c:d_c>0}\frac{f_c}{d_c}.
\]

수량 가중 fill rate와 수요가 있는 주기별 비율의 동일 가중 평균은 다른 통계다. 두 주기에 \(d=(1,100), f=(1,0)\)이라는 합성 예를 넣으면 각각 \(1/101\) (약 0.99%)와 50%다. 단순 평균에 무수요 주기를 100% 성공으로 더하는 것은 추가로 지표를 변화시킨다.

Ester Guijarro, Manuel Cardós & Eugenia Babiloni (2012), *EJOR* 218(2), 442–447은 정상적·비상관·이산 수요의 lost-sales 주기 검토에서 전통적 계산식의 fill rate 과소평가와 무수요 주기의 정의 문제를 지적했다. https://doi.org/10.1016/j.ejor.2011.11.025 . 이 논문의 비교 대상은 서로 다른 가중 및 기대값 처리이므로 ratio-of-sums를 모든 경우의 잘못된 지표라고 부르면 안 된다. 자동차 판에서 수량 가중 충족률을 쓰려면 그대로 정확하게 정의하고, 논문에서 제안한 주기 평균을 별도로 측정한다.

재고 부족이 실제 demand 발생 때 시작하는 episode인지, 단순 OH=0인 시점인지, 기존 backlog가 남아 있는 주기인지도 구분한다. 그리고 우리 OTIF는 due date가 판 안에 있는 작지가 정시 종료된 비율이지 부품 단위 fill rate가 아니다(프로젝트 입력 명세). 이 둘이 반대 방향이면 전체 물류의 판정에서 하나를 버리지 않는다.

## 6. (d) 공개 검증 자료: 새로 찾은 실물 재고·입고 기록과 그 한계

요구된 데이터는 날짜·수락 시각·부품별 장부, 실물 OH, outstanding, 미충족 수요, 주문량·수락량·입고량·즉시 충족량의 동일 키 연결이다. 특히 판매·출고 기록은 미충족 요청을 관측한 것과 같지 않다. 아래는 단순한 데이터 소개가 아니라 **무슨 반증에 사용할 수 없는가**까지 확인한 결과다.

### 6.1 잠비아 공개 재현 자료 — 우선 확보할 후보

Leung et al. (2016) 논문은 실제 데이터와 시뮬레이터를 공개한다고 명시한다. 저장소: https://github.com/zacharyleung/PLoSOne-Zambia-Medicine-Distribution-Data . GitHub 플러그인으로 디렉터리와 README를 직접 읽었다.

| 실제 확인한 경로 | 내용/한계 |
|---|---|
| https://github.com/zacharyleung/PLoSOne-Zambia-Medicine-Distribution-Data/blob/master/data/stock-cards-all.csv | 실물 보유량·재고 거래 이력을 기록한 stock-card 자료로 저자 논문에 기술됨; 디렉터리상 3,502,720 bytes. 커넥터의 부분 읽기가 빈 응답이어서 CSV 헤더/행별 값은 독립 확인하지 못함. |
| https://github.com/zacharyleung/PLoSOne-Zambia-Medicine-Distribution-Data/blob/master/data/deliveries-health-clinics.csv | 헤더 District,Health Facility,Date 직접 확인. 예: Chama,Chigoma,6/16/2009. 날짜는 확인되나 요청량·수락량·충족량은 없음. |
| https://github.com/zacharyleung/PLoSOne-Zambia-Medicine-Distribution-Data/blob/master/data/deliveries-districts.csv | 지역별 배송 날짜 배열 직접 확인. 부품별 주문/수락/수령 수량의 연결 키는 이 파일에서 확인되지 않음. |
| https://github.com/zacharyleung/PLoSOne-Zambia-Medicine-Distribution-Data/tree/master/simulator | 모의 실험 코드 디렉터리 존재 확인. 실행 재현은 아직 하지 않음. |

논문은 사진에서 전사한 stock card를 사용하며 시점별 표본 시설 수가 변한다. 따라서 데이터 공백을 재고 0으로 처리하면 안 된다. 현장 재고 이력과 배송 날짜를 이용한 보충 실패의 구조적 검증은 유망하나, 날짜별 전체 IP 및 미충족 요청량을 연결한 fill 기록의 공동 제공은 **not found**. 논문 자체의 CC BY 조건은 확인했다. 저장소 루트에는 별도 LICENSE 파일이 확인되지 않아 코드/원자료 재배포 조건까지 CC BY로 단정하지 않는다. 공개 다운로드 접근은 가능하되 재사용·재배포 시 권리 확인이 필요하다. 논문: https://doi.org/10.1371/journal.pone.0156026 ; 저장소 README: https://github.com/zacharyleung/PLoSOne-Zambia-Medicine-Distribution-Data/blob/master/README.md .

### 6.2 시에라리온 평가 자료 — 일별 재고·입고·소비 대사를 위한 후보

Angel Tsai-Hsuan Chung, Jatu Abdulai, Patrick Bayoh, Lawrence Sandi, Francis Smart, Hamsa Bastani & Osbert Bastani (2026), “Improving access to essential medicines via decision-aware machine learning”, *Nature* 653, 1178–1183, https://doi.org/10.1038/s41586-026-10433-7 . 논문에 명시된 익명 평가 데이터: https://doi.org/10.5061/dryad.h9w0vt4tw ; https://datadryad.org/dataset/doi%3A10.5061/dryad.h9w0vt4tw .

Dryad의 검색 결과에 노출된 저자 README에 따르면 S2.csv.zip에는 시설·품목·date 및 stockout, received, consumption, openBalance, closeBalance가 있으며 S4는 대조 품목을 포함한다. S3의 stock에는 개인정보 약정에 따라 임의 잡음이 더해졌다고 명시된다. 따라서 날짜별 재고 대사 및 결품/입고 관계의 시험 후보지만, stockout 동안 미충족 잠재 수요와 동일 PO별 요청량·수락량·입고량을 직접 연결한다는 것은 확인하지 못했다. 데이터 상세 페이지 재열람은 cache miss였고 실제 CSV를 다운로드하지 않았다. 공개 익명 데이터라는 논문 명시는 확인했으나 개별 데이터 파일의 구체적 라이선스 표기는 **not found**. 모델 연구 자료와 현장 평가 자료의 역할을 섞지 않는다. 재현 코드 안내: https://github.com/Angel-Chung/AllocMedSL_Eval ; https://github.com/Angel-Chung/AllocMedSL-DAwareML .

### 6.3 판매 검열·예측 목표 오용의 부분 검증 자료

| 공개 자료 | 확인된 관측 단위·필드 | 접근 조건 | 불가능한 검증 |
|---|---|---|---|
| Wang, Gu, Long, Li, Shen, Fu, Zhou & Jiang (2025), FreshRetailNet-50K, arXiv:2505.16319. https://arxiv.org/abs/2505.16319 | 50,000 매장-상품 90일 시계열, 시간별 판매(정규화됨) 및 결품 상태. 공개 뷰어에서 2024-03-28 이후 실제 스키마·예시 행 확인. https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K/viewer/default/train | 데이터 카드 CC BY 4.0, https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; https://creativecommons.org/licenses/by/4.0/legalcode | 정규화 판매는 물리적 부품 수량이 아니며 OH·OO·BO·PO별 fill이 없음. 절대 unit-days 또는 주문정책 실증 불가. |
| M5 Forecasting Accuracy, University of Nicosia/Kaggle. https://www.kaggle.com/c/m5-forecasting-accuracy/data | 일별 품목-점포 판매, 달력, 판매 가격. | 대회 규정 동의/로그인 필요, 라이선스는 대회 규정 종속. https://www.kaggle.com/c/m5-forecasting-accuracy/data?select=sales_train_validation.csv | 가용 재고·입고·미충족 수요·납품 기록 부족. 시계열 모의 실험만 가능. |
| Conlon & Mortimer (2013), AEJ Microeconomics. https://www.aeaweb.org/articles?id=10.1257%2Fmic.5.4.1 | 자판기 제품 가용성의 4시간 기록 연구; 출판사 replication package 링크 확인. | https://www.aeaweb.org/aej/mic/data/2010-0062_data.zip ; 압축 내부 및 개별 라이선스 미검증. | 정확한 발주 수량과 차량 입고 시각이 연결된 데이터라고 할 수 없음. |

FreshRetailNet의 관측 예로 동일 매장·상품에 2024-03-29에 판매량 0.1(정규화), 주간 결품시간 변수 1, 2024-03-31에 판매량 0.1, 주간 결품시간 변수 11인 행이 공개 뷰어에 있다. 같은 판매량에 다른 가용성 조건이 있을 수 있음을 보여 주지만 잠재 수요량이 동일하거나 다르다는 증거로는 충분하지 않다. 위 뷰어 URL이 출처다.

**최종 데이터 판정:** 일반론에서 못 찾은 공동 관측자료에 대해 의약품 자료라는 새로운 유력 후보를 발견했다. 다만 완전한 날짜별 inventory position와 발주별/수요별 실제 fill을 함께 갖는 공개 자동차 inbound 자료는 여전히 **not found**다. 위 자료는 부분 검증을 위한 것이며 서로 다른 산업·시설의 데이터를 조인해 하나의 실제 물류 흐름인 것처럼 만들지 않는다. 재현용 코드는 모형에서 계산한 fill과 현장에서 측정한 fill을 별도 열로 기록한다.

## 7. (e) 재현 가능한 반증 비교 — 약한 기준판만 이기는 착시 제거

### 7.1 기준판 및 실험 팔

기존 일반론의 lead-time-only 기준은 보호기간 누락이 얼마만큼 문제인지 보는 ablation으로 유효하다. 그러나 이미 유능한 정책보다 우월함을 입증하지 못한다. 아래 네 팔은 **제안**이며 현행 TAKT 레버가 어떤 식을 쓰는지는 이 문서에서 코드로 확인하지 않았다.

| 팔 | 정의 | 분리하려는 가설 |
|---|---|---|
| B0 | 현재 제품의 실제 켜진 정책을 동결 | 사용자에게 실효 개선이 있는가 |
| B1 | 일반론의 lead-time-only 목표, \(S_1=F^{-1}_{D_L}(\alpha)\) | 보호기간 누락의 음성 대조 |
| P1 | \(S_2=F^{-1}_{D_{R+L}}(\alpha)\); 동일 배수 및 제약 | 보호기간 추가만의 효과 |
| P2 | 시간별 미입고, 누적 예측오차, 제약·우선순위를 반영한 후보 | 추가 복잡성이 실제 성과를 내는가 |

B1/P1에서 동일 예측법·집계 단위·서비스 목표·주문배수·운송정책을 유지한다. 이후 보유량 매칭 비교에서는 **두 정책 모두** 학습 자료에서 목표를 조정해 동일한 보유량 또는 서비스 수준 근처의 Pareto 곡선을 만든다. 다른 팔이 더 많은 재고를 사들여 결품을 줄인 것을 순수한 정책 효율 증가로 해석하지 않는다. P2에는 최대 계산시간/후보 수와 실패시 fallback을 명시한다. 문헌 근거: Prak et al. (2017) https://doi.org/10.1016/j.ejor.2016.06.035 ; Theodorou et al. (2025) https://doi.org/10.1016/j.ejor.2024.12.033 .

### 7.2 최소 축소 반례 — 실제 계산한 결과

이 예제는 TAKT의 전체 시뮬레이션이 아니라 단일부품, 유한 8일, backorder 보존, 정수 주문량의 독립 테스트다. 작성자가 아래 JavaScript와 동일한 로직을 이 채팅에서 실행하였다. 입력 수치는 모두 직접 설정한 합성값이다. 하루 시작에 도착분 입고→기존 backlog 충당→해당하는 날 신규 주문→새 수요 충족 순서로 실행하며, 남은 실물재고가 하루 유지된다고 한다. 주문은 일 0,2,4,6에만 수락한다. 초기 OH=2, BO=0, R=2일, L=1일, Q=2단위, 공급 무제한, 취소 없음. 학습 수요 2단위/일에 맞추어 B1의 S=2, P1의 S=6을 고정한다. 독립 holdout fixture는 1,0의 반복이며 평가를 본 뒤 목표를 조정하지 않는다. 확률적 seed가 필요 없는 결정론적 테스트이고 외부 실증자료가 아니다.

~~~javascript
function toy(ds, S, R=2, L=1, Q=2, initial=2) {
  let oh=initial, bo=0, p={}, held=0, events=0;
  const cyc=new Set(), orders=[];
  for (let t=0; t<ds.length; t++) {
    oh+=p[t]??0;
    delete p[t];
    let f=Math.min(oh,bo);
    oh-=f; bo-=f;
    if (t%R===0) {
      let ip=oh+Object.values(p).reduce((a,b)=>a+b,0)-bo;
      let q=Q*Math.ceil(Math.max(0,S-ip)/Q);
      if (q) p[t+L]=(p[t+L]??0)+q;
      orders.push(q);
    }
    let old=bo;
    f=Math.min(oh,ds[t]);
    oh-=f; bo+=ds[t]-f;
    if (old===0 && bo>0) events++;
    if (bo>0) cyc.add(Math.floor(t/R));
    held+=oh;
  }
  return {events, cycles:cyc.size, held, oh, bo, orders};
}
for (const ds of [[2,2,2,2,2,2,2,2],[1,0,1,0,1,0,1,0]]) {
  for (const S of [2,6]) console.log(toy(ds,S));
}
~~~

| 수요 사례 | 팔 | 주문량(4회 수락 슬롯) | 결품 시작/완전 주기 | 부족 있는 주기 비율 | unit-days held | 종료 OH / BO |
|---|---|---|---:|---:|---:|---:|
| 학습 조건의 재현: 매일 2 | B1 | 0,4,4,4 | 4/4 = 1 | 4/4 | 0 | 0 / 2 |
| 동일 | P1 | 4,4,4,4 | 0/4 = 0 | 0/4 | 8 | 2 / 0 |
| held-out: 1,0 반복 | B1 | 0,2,0,2 | 0/4 = 0 | 0/4 | 8 | 2 / 0 |
| 동일 | P1 | 4,2,0,2 | 0/4 = 0 | 0/4 | 36 | 6 / 0 |

학습 조건에서 보호기간 추가는 결품 위험을 줄인다. 그러나 수요 체계가 낮아지는 held-out에서는 결품 감소가 0이고 보유량은 +28 unit-days이다. 양의 보유비와 추가 주문·운송비를 고려하고 종료 재고에 별도 가치를 부여하지 않으면 이 작은 사례에서 P1의 우월성은 기각된다. 즉 명시한 보호기간 규칙 자체를 부정하는 것이 아니라 학습에서 고정한 수준이 조건 밖으로 이전된다는 가설을 부정한다. 코드와 표가 출처인 독자적인 합성 계산이다.

### 7.3 TAKT 본시험: 관측 단위·분모·시간적분

수락 캘린더로부터 각 부품/공장-공급계약의 고정 리뷰 주기 \([a_k,a_{k+1})\)를 구하고, 공장·부품의 의사결정이 여러 공급처에서 공유되는 경우 하나의 측정 단위로 합치는 규칙을 먼저 결정한다. 주기 수가 달라지지 않도록 주문을 넣지 않은 슬롯, 공급자가 거절한 슬롯도 분모에 포함한다. 같은 캘린더를 모든 팔에 적용한다. 평가 가능한 완전 주기 집합 \(C\)와 최초/최종 불완전 주기는 따로 기록한다.

\[
SO/RC=\frac{\sum_{c\in C}N_c}{|C|},\quad
\alpha_{\rm no\,short}=1-\frac{\sum_{c\in C} Z_c}{|C|}.
\]

\(N_c\)는 실제 신규 요구를 제때 충족하지 못한 부족 episode의 시작 횟수, \(Z_c=1\)은 해당 주기에 신규 요구 부족 또는 이전부터의 실질 부족이 한 번이라도 지속된 경우, 그렇지 않으면 0이다. 정의에 따라 \(SO/RC\)는 1보다 클 수 있으며, 부족이 여러 주기 계속되는 경우 \(N_c\)만으로는 부족 지속기간을 놓친다. \(Z_c\)와 부족 틱 수를 보조 지표로 함께 사용한다. 부품 재고가 0이더라도 수요가 없는 경우에는 새로운 결품 episode가 아니다. 무수요 주기의 수를 추가로 보고한다. 위 수식은 본 연구의 조작적 정의이며 cycle fill에 관한 분모 주의 근거는 Guijarro et al. (2012) https://doi.org/10.1016/j.ejor.2011.11.025 이다.

\[
UDH_{pi}=\sum_{t=0}^{T-1}OH_{pi}(t^+)\frac{30}{86400}
=\frac{\sum_t OH_{pi}(t^+)}{2880}.
\]

\(T\)는 평가 틱 수, \(OH(t^+)\)는 해당 틱의 사건 처리 후 다음 틱까지 유지되는 물리적 수량. 1일=2,880틱이다(프로젝트의 30초 틱에서 계산). 실제 사건이 틱 내부에서 가변 시각에 일어나는 엔진이면 \(\int OH(t)\,dt\) 또는 이벤트 구간 적분을 사용한다. unit-days는 부품 UOM별로 보존하며 서로 다른 단위를 합산한 숫자를 물리량으로 취급하지 않는다. 전역 요약이 필요하면 공통 UOM 변환 또는 보유비 \(h_i\)[비용/(단위·일)]를 사전 고정하여 \(\sum_i h_i UDH_i\)를 사용한다. 네트워크 전체 보유비와 별도로 공장 측 재고만 측정하면 상류로 재고를 떠넘긴 것인지 확인할 수 있도록 허브·상류·운송 중 재고를 별도 기록한다.

추가 진단은 신규 요구 즉시충족률, 라인정지 틱, BOM별 부족 원인 집합, 실현 리드타임 분포, 주문 요청/수락/입고 수량, 운송비, 법규 위반, due-in-horizon 정시율 및 종료 미완료 작지이다. 장부 값은 프로젝트 명세 그대로 보존하고 진단값을 별도 표시한다.

### 7.4 유한 기간의 장부 허점은 독립 기각 사유다

작지 \(w\)의 due tick \(d_w\), close tick \(C_w\) (미종료는 \(+\infty\)), 수량 \(q_w\), 지각 단가 \(c_w\)[비용/(틱·작지 수량)]를 두면 기존 완료시 지각장부와 종료까지 발생한 지각노출을 다음처럼 구별할 수 있다.

\[
C_{\rm close}(T)=\sum_{w:C_w\le T} c_w q_w[C_w-d_w]^+,
\]
\[
C_{\rm exposure}(T)=\sum_{w:\text{in evaluation cohort}}
c_w q_w[\min(C_w,T)-d_w]^+.
\]

평가 cohort, 종료 경계의 포함 여부, 초기 open order 및 partial completion의 수량 기준을 동결한다. 두 합은 동일 cohort 및 기간 내 발생한 지각을 집계할 때 비교 가능하다. 종료 노출은 \(T\) 이후 실제 지각비를 예측한 값이 아니며, 지금 장부의 비용 함수를 몰래 변경하지 않는다. 프로젝트에서 지적한 미종료 작지 지각비 누락을 찾는 감사 지표이다(사용자가 제공한 비용 명세). 유한기간·상태의존 정책을 고려해야 하는 관련 문헌: Kong et al. (2020) https://doi.org/10.1016/j.orl.2019.10.006 .

또한 기간 끝에 남은 재고가 모두 무가치하다고 설정하거나 마지막 발주를 평가 밖으로 넘기면 단기 정책의 순위가 바뀔 수 있다. 기준 시험은 현행 종료 조건을 유지하되, 별도의 공통 연장 시나리오 또는 종료 상태의 재고·미수락/미입고·미충족을 모두 제시한다. 마감시점을 정책에게 알려주는 방식이 실제 운영에 해당하는지 사전에 명시한다. 종료 가치를 실제 화폐로 환산하는 파라미터는 **not found**이며 임의로 최적화하지 않는다.

### 7.5 시드·held-out·반증 조건

기존 보고서와 호환되게 Leipzig에서만 개발/보정하고 Spartanburg를 primary held-out으로 미리 지정한다. 나머지 Škoda/Mikawa/Asan 등 판은 잠긴 보조 전이 시험으로 사용한다. 각 판이 실제 공장 분포를 정확히 대표한다는 외부 증거는 없다. 개발·확증 시드 집합을 분리하고, 예시로 개발 101–130, 확증 1001–1030(각 30개)을 설정한다. 이는 문헌 표본 크기가 아니라 사전 등록용 임의 예시다. 현재 엔진의 실제 분산으로 검정력과 최소 중요 효과를 정한 뒤 확증 시드 개수를 동결한다. held-out을 확인한 후 고쳐 다시 시험하면 최초 확증이 아니라 새 개발 단계가 된다.

같은 숫자의 seed를 쓰는 것과 같은 외생 사건을 재생하는 것은 다르다. 정책에 따라 호출 순서가 바뀌는 전역 PRNG는 난수 정렬을 깨뜨릴 수 있다. 외생 작지 수요·날씨·차량 사건을 고정 키와 스트림으로 관리하고, 정책 의존 여행시간이나 큐 지연을 사전에 같은 실현값으로 강제하지 않는다. Paul Glasserman & David D. Yao (1992), *Management Science* 38(6), 884–908은 공통 난수의 효과가 사건 시점의 단조성 등 조건에 좌우됨을 분석했다. https://doi.org/10.1287/mnsc.38.6.884 .

판별량 \(Y\)에 대한 시드별 차이는
\[
d_s=Y_{P,s}-Y_{B,s},\quad
\bar d=\frac1n\sum_s d_s,\quad
SE(\bar d)=s_d/\sqrt n
\]
이며 \(s_d\)는 쌍별 차이의 표본표준편차이다. \( \operatorname{Var}(Y_P-Y_B)=\operatorname{Var}(Y_P)+\operatorname{Var}(Y_B)-2\operatorname{Cov}(Y_P,Y_B)\). 공분산이 음이면 CRN의 분산 감소는 보장되지 않는다. 평균 차이에 대한 paired CI를 계산하고 소표본·희귀 결품에는 시드 단위 재표집 및 개별 시드 표를 함께 사용한다. 판 내의 각 SKU·주기·틱을 독립 반복으로 세지 않는다. 여러 후보 중 최소값 선택에 따른 낙관 편향을 줄이기 위해 개발 시드에서 레버를 선택한 후 고정하여 확증 시드에서 평가한다.

사전 등록 스트레스 축:

| 축 | 반증하려는 가설 | 구체적 시험 제안(값은 합성/기획) |
|---|---|---|
| R/L/캘린더 | 보호기간 고정 길이가 충분하다 | 수락 슬롯 누락, 휴일, 비균등 간격; 알려진 다음 슬롯과 실제 누락 분리 |
| 수요 추정 | 평균·분산 및 iid 가정이 맞다 | 완전 BOM 요구 vs 검열 소비, 수요 급증·급감, 간헐 수요, 오차 상관 |
| order crossover | OO 합만으로 충분하다 | 기존 주문의 ETA 역전, 부분 입고 및 거절, 한 번에 여러 주문 도착 |
| 주문배수 및 MOQ | 목표 증가가 실질 발주 개선이다 | 목표가 같은 배수 구간에 위치하는 경우, 큰 최소량, 차종별 케이스 규격 |
| 공유 용량 | 국소 결품 감소가 전체 정지를 감소시킨다 | 도크/트럭 제약, 동시 수락 vs 시차 수락, BOM 병목과 배분 순서 |
| 경계 | 8.6일 장부가 성과 전체를 대표한다 | 공통 초기 snapshot, 마지막 슬롯, 종료 미입고·미완료 노출, 공통 연장 시험 |

**기각·미확증 판정 규약(제안):**

- Held-out에서 B0/B1 대비 P1이 SO/RC를 의미 있게 줄이지 못하면서 UDH가 증가하면 순효율 개선의 근거가 없다. 신뢰구간까지 결품 악화 또는 보유량 증가 방향을 뒷받침하면 반증 강도가 높다. 차이의 구간이 0을 포함하면 무효과가 입증된 것이 아니라 결과 미확정으로 표시한다.
- UDH를 맞춘 강한 baseline이 동일 또는 더 낮은 SO/RC를 달성하면 보호기간 규칙의 순효율 우월성을 기각한다. B1만 이기는 것은 ablation 성공이지 채택 성공이 아니다.
- 품목별 결품이 줄더라도 조립 정지·정시율·새로 막힌 작지·법규 지표가 사전 계약 허용 범위를 벗어나면 전역 개선 가설을 기각한다.
- 비용 장부가 개선돼도 종료 미완료 지각노출, 종료 재고/미입고가 악화되면 회계 경계 효과를 배제할 때까지 채택을 보류한다.
- 특정 스트레스 축에서만 실패한다면 적용 가능 범위를 좁혀 문서화한다. 표준 재고 공식 자체를 보편적으로 반증한 것으로 기록하지 않는다.

실제 TAKT의 판정 계약에 있는 상대 비용 한계, OTIF 허용 마진 및 최소 중요 효과의 확정값은 제공된 질문에서 **not found**다. 임의 숫자를 채택 문턱으로 확정하지 않는다. 이 문서의 계산 예 외 실제 엔진 실행, paired 결과, held-out 실제 판 성능은 **not found / 미실행**이다.

## 8. 무엇을 확인하지 못했는가: 증거 수준과 남은 검증

- 자동차 공급망의 명명된 Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg에서 주문수락 주기, 실물 IP와 fill을 동시에 공개한 재현 자료: **not found**.
- 그 지역 모델들과 동일한 조건에서 표준 정책이 실패했다는 독립적인 반복 연구, 동일 저자 결과의 정식 재현 실패: **not found**. 보고된 반례·부정적 결과·후속 개선 연구를 구별했다.
- 자동차 부품별 MOQ·배수 분포, 배송 lead time의 실제 공분산, 주문역전 빈도, 주기당 결품의 권장 절대 기준: **not found**. 다른 산업의 수치를 임의 환산하지 않는다.
- 웹 조사 중 ScienceDirect 및 Wiley의 일부 전문 재접근이 403이어서 확인 가능한 출판사 초록, 저자 소속기관 기록 및 공개 전문에 근거한 범위만 사용했다. 표·실험 상세를 직접 열지 못한 항목은 초록 수준으로 표시했다. Dryad 상세페이지와 잠비아 stock-card CSV의 완전한 행별 검증 및 외부 코드 실행은 완료하지 못했다.
- 공개 실물 관측값을 이용해 모의 실험을 보정하는 것과 실제 대안 정책의 효과를 검증하는 것은 다르다. 우리 판에서 baseline B0 및 재주문 레버가 어떻게 구현되어 있는지는 이번 요청에서 해당 코드 경로를 지정하지 않았으므로 단정하지 않는다.

## 9. 권고 — 이 반대 증거 시각이 실제로 바꾸는 것

| 우리 사례에서 바꿀 것 | 지지 출처 |
|---|---|
| 출고량만으로 수요 추정 금지; BOM 요구와 가용재고 및 검열을 분리 | Leung et al. (2016) https://doi.org/10.1371/journal.pone.0156026 ; Conlon & Mortimer (2013) https://doi.org/10.1257/mic.5.4.1 |
| IP를 대사하고 미입고 주문별 ETA/잔량을 저장; 역전과 부분입고 진단 | DeHoratius & Raman (2008) https://doi.org/10.1287/mnsc.1070.0789 ; Bradley & Robinson (2005) https://doi.org/10.1287/msom.1050.0085 ; Bischak et al. (2014) https://doi.org/10.1111/poms.12072 |
| 보호기간은 유지하되 누적 예측오차와 수요–배송 공동 변화 검증; 평균 lead time만 사용하지 않기 | Prak et al. (2017) https://doi.org/10.1016/j.ejor.2016.06.035 ; Saoud et al. (2022) https://doi.org/10.1016/j.omega.2022.102614 ; Babai et al. (2022) https://doi.org/10.1016/j.ejor.2021.04.017 |
| 배수 올림·MOQ는 가능 집합 제약으로 두고 무발주 포함 비교; 부품별 독립 최적성을 주장하지 않기 | Zhu et al. (2015) https://doi.org/10.1016/j.ijpe.2015.06.008 ; Deza et al. (2020) https://doi.org/10.1016/j.dam.2019.04.004 ; Cachon (1999) https://doi.org/10.1287/mnsc.45.6.843 |
| lost-sales/backorder 분리; base-stock 열등 또는 근최적 조건을 함께 검증 | Zipkin (2008) https://doi.org/10.1287/opre.1070.0471 ; Huh et al. (2009) https://doi.org/10.1287/mnsc.1080.0945 |
| 공개 검증 우선순위를 재고카드·배송일·결품 기록과 판매 검열 데이터로 확대하되 joint IP+fill 완전 자료로 간주하지 않기 | https://github.com/zacharyleung/PLoSOne-Zambia-Medicine-Distribution-Data ; https://doi.org/10.5061/dryad.h9w0vt4tw ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K |
| 현행 B0, lead-only B1, R+L P1, 제약 P2를 분리하고 held-out에서 동일 보유량·서비스 분모로 비교 | Theodorou et al. (2025) https://doi.org/10.1016/j.ejor.2024.12.033 ; Guijarro et al. (2012) https://doi.org/10.1016/j.ejor.2011.11.025 |
| 쌍별 난수 정렬을 감사하고, 미완료 지각노출·기말재고·라인정지를 기각 조건으로 추가 | Glasserman & Yao (1992) https://doi.org/10.1287/mnsc.38.6.884 ; Kong et al. (2020) https://doi.org/10.1016/j.orl.2019.10.006 ; 사용자 제공 장부 명세 |
