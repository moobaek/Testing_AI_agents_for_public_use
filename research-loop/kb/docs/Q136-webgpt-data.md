---
id: Q136-webgpt-data
question_id: Q136
domain: logistics
source: webgpt-data
title: 보완성이 있는 온라인 자원 배분 — 원쌍대 알고리즘과 공정성
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q136 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q136 연구 보고서 — 온라인 자원 배분의 상보성·공정성: 공개 데이터 · 벤치마크 · 오픈소스 관점

조사 기준일: 2026-11-29  
대상: 자동차 부품 inbound logistics 이산사건 시뮬레이터. 한 틱은 30초, Leipzig 기준 실행 길이는 약 24,780틱(약 8.6일)이다. 트럭은 공급사·부품공장·조립공장 사이에서 부품을 운송하고, 조립 배치는 수요·라인 가용성·필수 부품 전체의 재고가 충족될 때 시작한다. 이 보고서의 시뮬레이터 수치와 원장 정의는 프로젝트 내부 브리프에서 가져온 것이며, 공개 논문의 측정치가 아니다.

## 0. 결론 요약

이번 관점에서 확인한 가장 중요한 사실은 **온라인 배차, 다품목 BOM 상보성, 그룹 공정성을 동시에 검증하는 공개 벤치마크는 찾지 못했다**는 것이다. 공개 자원은 문제의 일부만 검증한다.

1. **조립 상보성·다단계 공급망의 가장 직접적인 공개 데이터**는 Quetschlich, Moetz, Otto의 자동차 공급망 데이터다. 28,049개 제품, 12개 노드, 11개 아크, 14일 수요를 포함하고 CC BY 4.0으로 공개되어 있다. BOM·재고·공급망 구조를 검증하기 좋지만, 개별 트럭의 GPS 궤적이나 30초 온라인 배차 기록은 아니다.  
   데이터: https://data.mendeley.com/datasets/pr3sdy5vp3/1  
   논문: https://doi.org/10.1016/j.ejor.2020.08.005

2. **30초 단위 실시간 트럭 재계획의 가장 가까운 역사적 근거**는 로테르담 드레이지(dr​ayage) 연구다. 실제 물류사업자 사례에서 약 40대 트럭과 하루 평균 65개 컨테이너 작업을 다루고, 온라인 MIP를 30초마다 다시 풀었다. 다만 작업 도착 불확실성과 서비스시간 불확실성에 따라 에이전트 방식과 온라인 최적화 방식의 상대 성능이 달라졌다. 즉 “온라인 최적화가 항상 우세”라는 결론은 성립하지 않는다.  
   논문: https://doi.org/10.1016/j.trc.2009.04.018  
   관련 MIPLIB 드레이지 인스턴스: https://miplib.zib.de/ 및 https://mic.optimatorlab.org/models/drayage.html

3. **동적 배차와 계산시간을 시험할 공개 패키지**로는 DIMACS 동적 라이드헤일링 챌린지의 pyhailing과 2026년 dynamic-ips 저장소가 있다. pyhailing은 60초 이상 간격의 동적 요청과 대규모 fleet를 시험하고, dynamic-ips는 고정 30초 배치 컬럼 생성과 anytime 방식을 제공한다. 둘 다 단일 승객 pickup-delivery에 가깝고, 여러 부품이 모두 모여야 생산이 시작되는 BOM 상보성은 검증하지 않는다.

4. **실제 배송 경로 순서 자료**로 Amazon Last Mile Routing Research Challenge가 있다. 총 9,184개 경로, 약 3.1GB, CC BY-NC 4.0이며, 경로·정류장·패키지·시간창 정보를 제공한다. 상업적 재사용에는 비상업 조건이 걸리고, inbound 공급망·pickup·공장 BOM·다중 트럭 전역 배분을 검증하지는 못한다.

5. **미국 트럭 이동시간 보정**에는 BTS Freight Mobility Initiative(FMI)의 2021년 county-to-county 집계 자료가 유용하다. 335만 개 OD 행과 11개 필드가 공개되지만, 원시 약 5,000억 GPS ping은 공개되지 않는다. 집계값은 연간 county 단위이며 정차시간도 포함한다. 단거리·드레이지가 과소대표되는 편향도 보고되어 있다.

6. **공정성 알고리즘의 데이터 근거**로는 Refugee Economies Cross-country Dataset을 이용한 2026년 Fair Online Resource Allocation 연구가 있다. 3,674개 가족 유형, 6개 시설, 50개 batch를 사용해 Lipschitz 공정성과 효율의 절충을 실험한다. 하지만 실제 공장 배차가 아니라 시설 배정 문제이며, 공개 코드도 찾지 못했다.

7. 따라서 실용적인 오픈소스 조합은 **PyVRP 또는 VROOM으로 경로 후보를 만들고, HiGHS/SCIP로 배분 master를 풀고, Valhalla로 트럭 제약이 반영된 경로시간을 계산하며, 별도 코드로 BOM all-of 제약과 공정성 dual price를 구현**하는 것이다. 단일 공개 패키지가 이 기능을 모두 제공하지는 않는다.

기존 파일 research-loop/results/Q136/webgpt.md에는 온라인 자원 배분의 일반 이론, primal-dual/bid-price 문헌, 일부 기존 도구·데이터 조사가 이미 들어 있다. 이 보고서는 이를 다시 설명하기보다, 그 이론을 실제로 검증할 수 있는 데이터·인스턴스·코드·대회와 그 한계에 집중한다.

## 1. (a) 우리 문제의 운영 정의와 의사결정 시점 정보

### 1.1 의사결정 단위

의사결정 시점 \(t\)에서 선택하는 단위는 개별 부품 배송 하나가 아니라, **한 대 이상의 트럭이 수행할 실행 가능한 운송 계획(bundle)**으로 정의하는 것이 맞다.

한 운송 계획 \(a\)에는 다음이 포함된다.

- 사용할 트럭과 현재 위치·적재량·남은 운행 가능 시간
- 방문할 공급사·부품공장·조립공장 순서
- 각 방문에서 pickup/drop할 품목 \(k\)와 수량 \(q_{a,k}\)
- 픽업·하역 서비스시간, 도크 시간창, 이동시간
- 운전자 연속운전·일일 운전·휴식 제약
- 계획에 포함된 작업지시와 그 작업지시가 충족하는 조립 배치

한 트럭의 한 tour만으로 조립 배치의 필수 품목을 모두 공급하지 못할 수 있다. 그 경우 여러 트럭의 계획을 함께 선택하는 **joint bundle**이 필요하다. 이 joint bundle이 단일 주문의 독립적 가치 합산을 깨뜨리는 핵심 원인이다.

### 1.2 상태와 관측 가능한 정보

한 시점의 상태를 다음처럼 둔다.

\[
s_t=(I_{p,k,t}, O_t, V_t, D_t, H_t, \hat{\tau}_t)
\]

- \(I_{p,k,t}\): 공장 \(p\)의 품목 \(k\) 재고량. 단위는 부품 수량.
- \(O_t\): 시점 \(t\)까지 공개·릴리스된 작업지시 집합. 작업지시 \(o\)는 release tick \(r_o\), due tick \(d_o\), 수량 \(q_o\)를 가진다.
- \(V_t\): 트럭 위치, 적재량, 가용 여부, 현재 tour, 남은 운전 가능 시간.
- \(D_t\): 도크·상하차·공장 라인 가용 상태.
- \(H_t\): 운전자 법정 운행·휴식 상태.
- \(\hat{\tau}_t\): 현재 사용할 수 있는 구간별 이동시간 추정치.

온라인 정책에 제공할 수 있는 것은 **그 시점에 실제로 알려진 정보**다. 릴리스되지 않은 미래 작업지시를 정책에 미리 보여주면 온라인 문제를 푸는 것이 아니라 offline look-ahead 문제를 푸는 셈이다. 미래 수요 예측을 사용한다면 예측값과 실제 미래 작업지시를 분리해 기록해야 한다. paired seed를 쓰더라도 미래 난수 실현값을 정책 입력에 노출해서는 안 된다.

프로젝트 내부 브리프에서는 공장 재고가 공장·품목별 단일 수량으로 관리되고 lot identity는 재고 진입 후 사라진다. 따라서 현재 모델의 BOM 충족 판정은 lot 추적이 아니라 품목별 가용 수량을 기준으로 해야 한다. 이 점은 lot-level traceability를 제공하는 공개 제조 데이터와 비교할 때 중요한 차이다.

### 1.3 BOM 상보성의 정확한 표현

조립 배치 \(b\)에 필요한 품목 집합을 \(K_b\), 품목별 요구량을 \(r_{b,k}\)라 하자. 배치 시작 시점에 품목별 가용재고가 요구량 이상이어야 한다.

\[
z_b =
\begin{cases}
1, & I_{p,k,t}\ge r_{b,k}\quad \forall k\in K_b\\
0, & \text{otherwise}
\end{cases}
\]

이 all-of 논리는 이진 변수 \(y_{b,k}\)로 표현할 수 있다.

\[
z_b\le y_{b,k}\quad \forall k\in K_b
\]

\[
z_b\ge \sum_{k\in K_b}y_{b,k}-|K_b|+1
\]

여기서 \(y_{b,k}=1\)은 품목 \(k\)의 요구량이 충족되었음을 뜻한다. 이 식은 모든 필수 품목이 충족되어야 \(z_b=1\)이 되게 한다. 두 품목이 필요한 배치에서 한 품목만 먼저 도착했다면, 그 배송의 생산개시 기여도는 0일 수 있다. 다만 그 품목은 다른 배치나 향후 수요에 쓰일 수 있으므로, 그 배송 전체의 가치가 항상 0이라는 뜻은 아니다.

따라서 개별 배송의 가치 \(v_i\)를 독립적으로 합산하는 대신, 선택한 운송 계획 집합 \(A\)의 결합 효과를 계산해야 한다.

### 1.4 평가 원장과 공정성 지표

프로젝트 원장의 핵심 비용은 다음과 같다.

\[
C_{\mathrm{idle}}=
\sum_{p,t}c^{\mathrm{idle}}_p
\mathbf{1}[\text{plant }p\text{ has demand but cannot start a batch at }t]
\]

\[
C_{\mathrm{late}}=
\sum_{o\in\mathrm{closed}}
\max(0,c_o-d_o)\,q_o\,u_o
\]

- \(c_o\): 작업지시 \(o\)의 종료 tick
- \(d_o\): due tick
- \(q_o\): 주문 수량
- \(u_o\): 단위당 지각 비용률

전체 원장은 정지 비용, 지각 비용, 트럭 임금·연료·감가상각·마모, 재고 보유 비용 등을 포함한다.

그룹 \(g\)의 정시율은 사용자 OTIF 정의를 그대로 그룹에 적용한다.

\[
OTIF_g=
\frac{
|\{o\in g:d_o\le T,\ c_o\le d_o\}|
}{
|\{o\in g:d_o\le T\}|
}
\]

공정성 정책은 모든 공장을 무조건 같은 수준으로 만드는 것이 아니라, 비교 가능한 공장 그룹에 대해 다음 중 하나를 사전 등록하는 방식이 적절하다.

\[
OTIF_g\ge \underline{s}_g
\]

또는

\[
|OTIF_g-OTIF_h|\le \epsilon_{gh}
\]

여기서 \(\underline{s}_g\)는 그룹별 최소 서비스 수준, \(\epsilon_{gh}\)는 비교 가능한 두 그룹 간 허용 격차다. 공급망 중요도와 수요 변동이 다른 공장을 동일 그룹으로 묶으면 공정성 제약 자체가 부당해질 수 있으므로, 그룹은 공장 중요도·계약 수준·지역·부품 임계도 등 정책상 근거로 사전에 정해야 한다.

### 1.5 Do-it 대 Hold의 가치

후보 운송 계획 \(a\)의 한계가치는 다음처럼 정의하는 편이 적절하다.

\[
V_t(a)=
\mathbb{E}[C_{t:T}\mid \mathrm{hold}]
-
\mathbb{E}[C_{t:T}\mid \mathrm{do}(a)]
\]

두 항은 같은 상태, 같은 미래 난수 테이프, 같은 종료시점을 사용해야 한다. \(C\)에는 정지·지각·트럭·재고 비용이 포함된다. 값이 양수면 해당 계획을 실행하는 편이 비용을 줄인다는 뜻이다.

이 값은 주문별 점수의 합과 다를 수 있다. 여러 부품을 함께 공급해 배치를 시작시키거나, 특정 공급사 방문이 다른 tour의 동선을 바꾸면 결합 효과가 발생하기 때문이다. 이 정의는 프로젝트 내부에서 제안한 do-it 대 hold 방식과 일치한다.

주의할 점은 프로젝트 원장에서 미종료 작업지시의 지각 비용이 0으로 남을 수 있다는 점이다. 종료시점까지 열려 있는 주문을 별도 기록하지 않으면, 늦은 주문을 끝내지 않고 남기는 정책이 비용상 유리해 보일 수 있다. 따라서 공식 원장을 유지하되, 미종료 주문의 종료시점 지각량 또는 잔여 백로그를 별도 진단 지표로 보고해야 한다.

## 2. (b) 방법의 최소 수학 인터페이스와 보장 이전 조건

기존 일반 조사에서 primal-dual 및 bid-price의 일반 이론은 다루었으므로, 여기서는 공개 구현·데이터를 연결하기 위한 최소 인터페이스만 제시한다.

### 2.1 Bundle master

시점 \(t\)의 실행 가능한 운송 계획 후보 집합을 \(\mathcal{A}_t\), 계획 선택 변수를 \(x_a\in\{0,1\}\), 계획의 기대 순가치를 \(v_a\), 자원 \(r\)의 소모량을 \(a_{r,a}\), 남은 자원량을 \(B_{r,t}\)라 하자.

\[
\max \sum_{a\in\mathcal{A}_t}v_a x_a
\]

\[
\sum_{a\in\mathcal{A}_t}a_{r,a}x_a\le B_{r,t}
\quad \forall r
\]

자원 \(r\)에는 트럭 가용시간, 적재용량, 도크 슬롯, 운전자 운전시간, 공급사 상하차 능력 등이 들어갈 수 있다. 한 트럭이 같은 시점에 여러 계획에 동시에 선택되지 않도록 하는 상호배타 제약도 필요하다.

### 2.2 Bid-price 인터페이스

자원 제약의 dual price를 \(\lambda_{r,t}\), 그룹 \(g\)의 공정성 부족에 대한 dual price를 \(\theta_{g,t}\), 계획 \(a\)가 그룹 서비스율에 주는 예상 변화를 \(\Delta S_g(a)\)라 하면 다음 점수를 사용할 수 있다.

\[
score_t(a)=
\hat V_t(a)
-\sum_r\lambda_{r,t}a_{r,a}
+\sum_g\theta_{g,t}\Delta S_g(a)
\]

- \(\hat V_t(a)\): do-it 대 hold로 계산한 예상 비용 절감액
- \(\lambda_{r,t}\): 자원 1단위의 기회비용
- \(a_{r,a}\): 계획이 소모하는 자원량
- \(\theta_{g,t}\): 그룹 \(g\)의 서비스 부족을 줄이는 가치
- \(\Delta S_g(a)\): 해당 계획이 그룹 서비스 지표에 미치는 변화

자원 가격은 다음과 같은 projected subgradient 형태로 갱신할 수 있다.

\[
\lambda_{r,t+1}=
[\lambda_{r,t}+\eta_r(a_{r,t}-b_{r,t})]_+
\]

공정성 가격은 다음과 같이 갱신할 수 있다.

\[
\theta_{g,t+1}=
[\theta_{g,t}+\eta_g(\underline{s}_g-\widehat{OTIF}_{g,t})]_+
\]

\(\eta_r,\eta_g\)는 step size이며, \([x]_+=\max(0,x)\)다. 실제 구현에서는 \(a_{r,t}\), \(b_{r,t}\)의 시간 단위와 서비스율의 집계창을 고정해야 한다. 그렇지 않으면 dual price의 크기와 의미가 실험마다 달라진다.

### 2.3 경쟁비율·후회(regret) 보장의 적용 범위

Balseiro, Lu, Mirrokni의 Dual Mirror Descent 연구는 온라인 자원배분의 primal-dual 가격 갱신을 뒷받침하는 주요 문헌이다. 논문은 Operations Research 70(2), 1038–1063 (2022)에 게재되었다. 재현 코드 저장소는 별도로 존재하지만, 저장소에 명시적인 소프트웨어 라이선스가 보이지 않는다.  
논문: https://doi.org/10.1287/opre.2021.2242  
코드: https://github.com/haihaolu/online_dual_mirror_descent

En, Faenza, Lodi, Muñoz의 2026년 Fair Online Resource Allocation 연구는 batch로 도착하는 유형별 에이전트와 시설별 자원 제약, ex-ante Lipschitz fairness를 다룬다. 논문은 고정된 batch 크기와 해당 온라인 확률모형에서 \(O(\sqrt{T})\) regret 유형의 보장을 제시한다. 그러나 이는 트럭 경로, 다품목 BOM, 생산 배치 all-of 제약을 포함하지 않는다. arXiv 공개본의 학회·저널 게재 정보는 조사 시점에 확인하지 못했다.  
논문: https://arxiv.org/abs/2606.18679

따라서 다음을 구분해야 한다.

- **확립된 것:** 자원 제약의 dual price를 이용해 온라인 배분을 조정하는 방법과 batch fairness를 다루는 온라인 알고리즘은 공개 문헌에 존재한다.
- **이전되지 않는 것:** 그 논문의 competitive ratio나 regret bound가 우리 트럭·BOM·정지비용 문제에 그대로 적용된다는 근거는 찾지 못했다.
- **우리 문제의 추가 난점:** 여러 부품을 함께 공급해야 생산이 시작되는 비선형 결합 가치, 여러 트럭의 joint bundle, 법정 운행 제약, 그룹별 누적 OTIF가 동시에 존재한다.
- **판정:** 우리 문제에 대한 이론적 경쟁비율은 not found. 공개 벤치마크 결과는 경험적 성능 근거이지 보장 정리가 아니다.

## 3. (c)(d) 재사용 가능한 공개 데이터와 벤치마크

### 3.1 자동차 BOM·다단계 공급망

| 자원 | 획득 방법·라이선스·크기 | 검증 가능한 것 | 검증 불가·알려진 결함 |
|---|---|---|---|
| Automotive multi-item, multi-echelon supply chain dataset | Mendeley Data 버전 1에서 다운로드. CC BY 4.0. XLSB 약 1.01 MB. 28,049개 제품, 12개 노드, 11개 아크, 14일 수요. 한 OEM, 4개 1차 공급사, 2개 2차 공급사 사례가 설명되어 있다. 논문은 Quetschlich, Moetz, Otto (2021), European Journal of Operational Research 290(1), 144–158. 데이터: https://data.mendeley.com/datasets/pr3sdy5vp3/1 논문: https://doi.org/10.1016/j.ejor.2020.08.005 | 다단계 BOM, 품목 간 종속성, 다품목 재고·수요, 공급망 용량·리드타임을 검증하는 데 가장 직접적이다. 한 품목만 도착한 상태와 모든 필수 품목이 도착한 상태의 생산개시 차이를 테스트할 수 있다. | 14일 계획 데이터이지 30초 트럭 위치·운행 로그가 아니다. 공개 설명에서 실제 개별 차량 GPS·운전자 근무기록은 not found. 실제 사례 기반이지만 논문 모델은 전술적 공급망 계획이며 온라인 dispatch benchmark가 아니다. |
| DIMACS Inventory Routing Problem challenge | DIMACS 챌린지 페이지의 small·large ZIP으로 다운로드. 파일 크기와 명시적 라이선스는 not found. 800개 small + 240개 large = 1,040개 인스턴스. 2개 small 인스턴스는 infeasible로 표시되어 있다. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing | 여러 기간에 걸친 재고·배송량·차량경로 결합, 재고 보유와 운송의 절충, inventory routing master를 검증할 수 있다. | 단일 commodity, 단일 depot/supplier, Euclidean 거리, 기간별 일정한 생산·소비라는 강한 단순화가 있다. small은 3 또는 6기간, large는 6기간이다. 시간의존 이동시간·온라인 도착·다품목 BOM·그룹 공정성은 검증하지 못한다. BKS spreadsheet는 800 small 중 600개만 포함하고 6기간·30노드 초과 일부를 제외한다. 관련 문헌과 차량 용량 정의가 다른 인스턴스도 있어 비교 주의가 필요하다. |
| New inventory-routing benchmark (Skålnes et al.) | 논문은 AXIOM 프로젝트 웹사이트에서 결과·인스턴스를 제공한다고 설명한다. 조사 시점에 직접 다운로드 가능한 아카이브와 라이선스는 not found. 270개 인스턴스, 고객 10–200명, 최대 12기간, 비정상 수요 및 현실 규모 차량을 다룬다. 논문: Skålnes et al. (2024), European Journal of Operational Research 313(3), 992–1014. https://doi.org/10.1016/j.ejor.2023.08.010 프로젝트: https://axiomresearchproject.com | 다기간 재고와 배송 경로의 상호작용, 비정상 수요, 고객 수 증가에 따른 확장성을 검증하기 좋다. | 다운로드·라이선스 확인이 안 되어 재현 패키지로 바로 채택하기 어렵다. online arrival, 다품목 BOM, 실시간 트럭 위치, fairness는 검증하지 않는다. |
| Port of Rotterdam drayage instance family | MIPLIB 2010 제출 자료와 MIC OptimatorLab drayage 페이지에서 확인한다. 관련 원본 집합은 165개 인스턴스로 설명되며, 전체 MIPLIB 2010 아카이브는 약 1.3 GB로 안내된다. 드레이지 부분집합 파일 크기와 개별 라이선스는 not found. https://miplib.zib.de/ https://mic.optimatorlab.org/models/drayage.html | full-truckload pickup-delivery, time window, job-to-truck 배정과 set-partitioning 구조를 검증할 수 있다. 실제 로테르담 드레이지 사례를 다룬 30초 온라인 재계획 연구와 같은 문제 영역이다. | 165개 인스턴스의 세부 원본 로그가 논문 실험자료와 완전히 동일한지는 not found. BOM·다품목 조립·그룹 fairness는 없다. 레거시 인스턴스의 라이선스도 not found. |

자동차 BOM 데이터는 상보성의 구조를 검증하는 데 우선순위가 가장 높다. 반면 DIMACS IRP는 다기간 재고·경로 문제를 제공하지만 단일 commodity라서 BOM all-of 테스트를 대체할 수 없다. 두 데이터는 서로 보완적으로 사용해야 한다.

MIPLIB 2017은 전체 collection 1,065개와 benchmark subset 240개를 구분한다. collection에는 drayage 계열 모델이 포함되고, benchmark subset에는 drayage-25-23과 drayage-100-23이 들어 있다. 대표 drayage 모델은 약 11,090개 column, 4,630개 row, 41,550 nonzero를 가지며 set-partitioning·precedence 구조를 갖는다. MIPLIB 2017의 새 기여분 기본 라이선스는 CC BY-SA 4.0이지만, legacy MIPLIB 2010 자료의 개별 파일 라이선스는 instance metadata에서 별도 확인해야 하며 이번 조사에서는 not found. 논문은 Gleixner et al. (2021), Mathematical Programming Computation 13, 443–490이다. https://miplib.zib.de/ https://doi.org/10.1007/s12532-020-00190-5


Mendeley Data는 저장소 플랫폼이지 데이터의 독립적인 진실성 인증기관은 아니다. 저자가 제공한 자료와 설명을 기준으로 재현하고, 데이터 품질·단위·누락은 별도로 검사해야 한다. Mendeley Data 안내: https://data.mendeley.com/faq

### 3.2 Pickup-delivery·시간창·시간의존 경로 벤치마크

| 자원 | 획득 방법·라이선스·크기 | 검증 가능한 것 | 검증 불가·알려진 결함 |
|---|---|---|---|
| Li & Lim PDPTW benchmark | SINTEF TOP 페이지에서 인스턴스와 best-known solutions 다운로드. 명시적 라이선스는 not found. 총 354개: 100, 200, 400, 600, 800, 1,000 작업 규모별로 각각 56, 60, 60, 60, 60, 58개. https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ | pickup과 delivery의 선후관계, 차량 용량, time window, route distance, 대규모 PDPTW 휴리스틱을 검증한다. | Solomon 계열 좌표를 사용한 정적 벤치마크이며 도로망·실제 교통·온라인 도착이 아니다. 1,000 작업 그룹에서 기대 수량 60개 중 58개만 있다. 표준 목적은 차량 수 최소화 후 거리 최소화의 계층 목적이다. 일부 논문은 거리만 최소화하거나 정밀도가 다른 값을 사용해 BKS와 직접 비교할 수 없다. |
| Sartori & Buriol PDPTW new instances | Mendeley Data 버전 2에서 다운로드. CC BY 4.0. 300개 인스턴스, 12개 크기 구간에 각 25개. 위치 규모는 100–5,000개. https://data.mendeley.com/datasets/wr2ct4r22f/2 논문: Sartori & Buriol (2020), Computers & Operations Research 124, 105065. https://doi.org/10.1016/j.cor.2020.105065 관련 코드·validator: https://github.com/cssartori/pdptw-instances | OpenAddresses 주소와 OpenStreetMap/OSRM 기반 이동시간을 사용한 도로망형 PDPTW, 시간창·픽업/배송·큰 인스턴스 규모를 시험한다. 300개 공개 인스턴스와 validator가 재현에 유용하다. | 주문·pickup/delivery 쌍은 실제 화물운송 로그가 아니라 인스턴스 생성 규칙으로 만든 것이다. travel-time matrix는 정적이며 시간대별 혼잡 변화가 없다. 공장 BOM·다중 SKU·online arrival·fairness는 없다. GitHub validator 저장소의 명시적 코드 라이선스는 not found. |
| Time-dependent PDPTW dataset | Mendeley Data에서 다운로드. CC0 1.0. 32개 인스턴스, 요청 10–45개(노드 20–90개), 5개 speed profile. https://data.mendeley.com/datasets/t2m8vny25k/1 논문: Sun, Veelenturf, Hewitt, Van Woensel (2018), Transportation Research Part B 116, 1–24. https://doi.org/10.1016/j.trb.2018.07.002 | 출발시각에 따라 이동시간이 달라지는 pickup-delivery, time window, branch-and-price 가격결정 문제를 검증한다. 논문은 90노드(45요청)까지 최적해를 보고한다. | 32개로 작고, 다섯 speed profile이 실제 지역의 30초 교통 관측치와 동일하다는 근거는 없다. 온라인 요청 도착·BOM·다중 트럭 간 공정성은 다루지 않는다. |
| SPIDER simultaneous pickup-delivery benchmark | 데이터 DOI와 GitHub generator 사용. 데이터 CC BY 4.0, 생성 코드 MIT. 1,152개 synthetic instance, 고객 50–1,000명. https://doi.org/10.5281/zenodo.20750078 https://github.com/virus251/spider-benchmark 논문: Irshad et al. (2026), Scientific Data. https://doi.org/10.1038/s41597-026-08343-4 | 동시 픽업·배송 수량, 차량 용량, time window, 공간분포와 배출량 지표를 통제된 factorial design으로 시험한다. | 합성 좌표·거리 기반이며 실제 도로망·GPS·시간대 교통이 아니다. 온라인 요청 도착, 조립 BOM, 공장 재고·생산, fairness는 포함하지 않는다. 데이터 압축파일 크기는 not found. |

Li & Lim은 pickup-delivery 선후관계와 차량 경로를 시험하는 기본 기준점이고, Sartori–Buriol은 도로망 기반 이동시간을 사용한 더 큰 정적 인스턴스다. Sun et al.은 시간의존 이동시간을 분리해서 시험할 수 있다. 이 세 가지를 하나의 점수로 합치지 말고, 각각 선후관계·규모·시간의존성이라는 별도 검증축으로 사용해야 한다.

### 3.3 실시간 dispatch·동적 요청·경진대회

| 자원 | 획득 방법·라이선스·크기 | 검증 가능한 것 | 검증 불가·알려진 결함 |
|---|---|---|---|
| Rotterdam drayage online dispatch study | 논문 원문과 MIPLIB/MIC의 관련 인스턴스 자료를 사용한다. 실제 물류사업자 원시 운영 로그의 공개 다운로드와 라이선스는 not found. 연구 사례는 약 40대 트럭, 하루 평균 65개 컨테이너 작업을 다루고 온라인 MIP를 30초마다 재계산한다. “Can agents measure up? A comparative study of an agent-based and an optimization approach for the drayage problem”, Transportation Research Part C 18(1), 99–119 (2010); 저자 목록은 접근 가능한 publisher metadata에서 not found. https://doi.org/10.1016/j.trc.2009.04.018 | 30초 단위 재계획이 실제 드레이지 운영문제에서 연구된 적이 있다는 직접 근거다. 작업 도착 불확실성과 서비스시간 불확실성의 상대 영향도 시험한다. | 이 연구는 primal-dual 알고리즘의 경쟁비율 증명이 아니라 경험적 비교다. 결과는 불확실성 유형에 따라 달라진다. 서비스시간 불확실성이 크면 agent-based 방식이 우세한 조건이 있었고, 작업 도착 불확실성에서는 online optimization이 더 나은 조건이 있었다. 이 문제는 다품목 BOM 조립이나 공장별 fairness를 포함하지 않는다. |
| 12th DIMACS Implementation Challenge — Dynamic Ride Hailing / pyhailing | DIMACS 공식 challenge 설명과 PyPI 패키지 사용. pyhailing 0.0.9는 11.9 MB, PyPI 분류상 Apache Software License, 2022-01-10 배포. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/ https://pypi.org/project/pyhailing/ | 4개 유형별 50개 인스턴스. 소형은 14대/약 1,400 요청, 중형은 100대/약 10,000 요청, 대형은 500대/약 50,000 요청. large-timed 유형은 10초 제한을 둔다. 요청은 동적으로 도착하고 이동시간은 stochastic이며 의사결정 epoch는 적어도 60초 간격이다. 30초 tick에 가까운 online assignment·repositioning·latency 테스트에 유용하다. | 승객 한 건과 차량 한 대의 matching이 중심이다. 다품목 화물, 한 배치에 필요한 모든 부품, supplier-to-plant 공급망, 공정성 제약은 없다. 0.0.9가 이전 버그를 고쳤다고 설명하지만 버그의 정확한 내용은 not found. 원시 데이터 라이선스와 package license는 별개이므로 생성 데이터의 재배포 조건은 별도 확인이 필요하다. |
| dynamic-ips online DARP package | 코드: https://github.com/lab-core/dynamic-ips (MIT). 데이터: https://doi.org/10.5281/zenodo.20452171. 공개 자료 설명에는 24일, 1,102개 가상 정류장, 500–3,000대 차량 규모가 나온다. ZIP 파일은 약 760.7 MB로 안내되어 있다. 데이터 라이선스는 Zenodo 기록에서 not found. | B-CG 고정 배치 컬럼 생성과 A-CG anytime 컬럼 생성을 제공한다. README의 B-CG 예시는 30초 고정 epoch를 사용한다. 동적 pickup-delivery, route column, rolling horizon, 제한시간 내 feasible solution을 평가하기 좋다. | NYC 택시 trip에서 파생된 DARP이지 자동차 부품 inbound가 아니다. 이동시간 행렬은 OSRM/OSM 기반 정적 행렬이며 Floyd–Warshall 후처리로 triangle inequality를 맞춘다. 시간대별 교통 변화는 포함하지 않는다. fairness·BOM은 없다. README는 Gurobi 또는 CPLEX를 요구하므로 코드가 MIT여도 완전한 무료 solver stack은 아니다. 관련 논문 제목·학회 게재 정보는 README에서 not found. |
| Amazon Last Mile Routing Research Challenge (LMRRC) | AWS Open Data Registry에서 다운로드. 데이터 CC BY-NC 4.0. 총 9,184개 경로, 6,112개 train + 3,072개 evaluation, 다섯 미국 대도시권의 2018년 데이터. 저장소가 안내하는 데이터 크기는 약 3.1 GB. https://registry.opendata.aws/amazon-last-mile-challenges/ https://github.com/amazon-science/amazon-last-mile-routing-research-challenge 논문: Merchán et al. (2022), Transportation Science. https://doi.org/10.1287/trsc.2022.1173 | 실제 배송 경로 순서, 정류장·패키지 수량, 시간창, 차량 경로의 대규모 특성을 검증한다. 경로 순서 예측과 route quality feature를 비교하기 좋다. 챌린지에는 45개 최종 제출이 참여했다. | 최종 배송(last mile)이며 supplier pickup·공장 입고가 아니다. BOM·다중 품목 all-of·여러 공장 간 전역 배분·온라인 요청 도착은 검증하지 못한다. 위치가 난독화되어 실제 도로망을 재구성할 수 없다. 경로 품질 라벨은 Amazon의 평가체계이며 우리 원장 비용과 동일하지 않다. CC BY-NC 4.0이므로 상업적 제품에 데이터 자체를 포함하거나 상업적으로 재사용할 수 없다. 챌린지 안내에는 별도 1,000경로 비공개 평가 세트도 설명되지만, 그것이 현재 공개 9,184개 자료에 포함되는지는 not found. |

동적 dispatch의 외부 검증은 다음처럼 역할을 나누는 것이 좋다.

- 로테르담 연구: 실제 트럭 운영과 30초 재계획에 대한 문헌 근거.
- pyhailing: 요청 도착과 fleet repositioning의 동적 실험.
- dynamic-ips: pickup-delivery route column과 30초 고정 epoch.
- Amazon LMRRC: 대규모 실제 배송 경로 순서와 정류장 특성.

이 네 가지 중 어느 것도 조립 배치 BOM의 all-of 상보성을 직접 검증하지 않는다. 자동차 BOM 데이터와 결합한 별도 composite test가 필요하다.

### 3.4 트럭 이동시간·화물 흐름 자료

| 자원 | 획득 방법·라이선스·크기 | 검증 가능한 것 | 검증 불가·알려진 결함 |
|---|---|---|---|
| BTS Freight Mobility Initiative (FMI), 2021 county-to-county truck travel times | BTS Data Portal에서 CSV/API로 다운로드. 2025 집계자료는 public domain으로 표시된다. 약 425만 OD 행, 11개 필드. 파일 크기는 not found. https://catalog.data.gov/dataset/bts-atri-freight-mobility-initiative-county-to-county-truck-travel-times-2021-experimental https://data.transportation.gov/d/mayv-2qfz | 미국 county 간 트럭 이동시간의 25·50·75 percentile과 이동 빈도 분포를 보정할 수 있다. 약 30만 대 트럭 트랙터의 1–5분 간격 ping 자료를 기반으로 만든 집계 제품이다. | 원시 약 5,000억 ping은 공개되지 않고 BTS 직원·지정 계약자 접근으로 제한된다. 이동시간은 origin의 마지막 ping부터 destination의 첫 ping까지 elapsed time이라 정차시간과 주행시간이 함께 들어간다. 100회 미만 이동 OD는 제외되고 횟수는 구간화된다. 장거리 Class 7/8 트럭은 과대표집, 단거리·drayage는 과소대표된다. 연간 county 집계라 30초·시간대별 경로는 아니다. |
| Freight Analysis Framework 6 (FAF6) | BTS FAF6 페이지의 2022 base-year 데이터 다운로드. 42개 commodity group, 약 190만 레코드. regional CSV 약 20 MB, state CSV 약 7 MB. 공식 페이지에서 명시적 데이터 라이선스는 not found. https://www.bts.gov/faf/versions https://rosap.ntl.bts.gov/view/dot/92758 | 미국 내 commodity별 OD 흐름, 톤수·가치와 지역 간 공급망 흐름의 거시적 prior를 제공한다. 미국 보드의 지역 물동량 가정과 수요 규모를 점검할 수 있다. | 실제 개별 shipment·truck·route trace가 아니라 추정된 freight flow다. 2022 base-year 자료이며, 공장별 BOM·실시간 dispatch·시간대별 도로 혼잡을 검증하지 못한다. FAF6 방법론 보고서와 세부 품질 메타데이터는 조사 시점에 완전히 공개된 것을 찾지 못했다. |
| OpenStreetMap + Valhalla truck costing | OSM 도로 데이터는 ODbL 1.0, Valhalla 코드는 MIT. OSM 데이터 추출 후 Valhalla를 자체 실행한다. https://www.openstreetmap.org/copyright https://github.com/valhalla/valhalla https://valhalla.github.io/valhalla/api/turn-by-turn/api-reference/ | 트럭 높이·중량·축하중 등 차량 프로파일을 사용해 도로 접근 제약이 반영된 경로 후보를 만들 수 있다. 지역별 road graph의 일관된 재현 기반으로 쓸 수 있다. | OSM은 실시간 교통 관측 데이터가 아니다. 차량 제한 태그의 국가·지역별 완전성은 보드별로 not found. Valhalla 경로시간을 실측값으로 간주하면 안 되며 BTS FMI·현장 로그 등으로 보정해야 한다. ODbL attribution 및 파생 데이터 의무를 검토해야 한다. |

BTS FMI는 미국 보드에 대한 외부 이동시간 분포 검증에 유용하다. 다만 우리 보드는 유럽·일본·한국·미국에 걸쳐 있으므로, 미국 county OD의 분포를 Leipzig·Mikawa·Asan에 그대로 적용하면 안 된다. 다른 지역은 OSM 기반 도로망과 해당 지역의 자체 이동시간 로그를 이용해야 한다. 공개된 비교 가능한 다국가 heavy-truck GPS 원시 데이터는 이번 조사에서 not found.

### 3.5 공정성·온라인 배분의 공개 데이터와 재현 코드

| 자원 | 획득 방법·라이선스·크기 | 검증 가능한 것 | 검증 불가·알려진 결함 |
|---|---|---|---|
| Refugee Economies Cross-country Dataset | Refugee Economies Programme 웹사이트에서 다운로드. 약 2.7 MB, 거의 9,000명 자료. 안내문은 무료 이용과 원자료 인용을 요청하지만 정식 SPDX/Creative Commons 라이선스는 not found. https://refugee-economies.org/dataset | En et al. (2026)의 Fair Online Resource Allocation 연구는 이 자료에서 3,674개 가족 유형, 6개 시설, 50개 batch를 구성해 시설별 자원 배분과 공정성-효율 절충을 시험한다. | 난민 가족·고용 가능성 데이터이며 공장·트럭·물류 자료가 아니다. 연구는 실제 과거 온라인 배정 기록이 아니라 예측된 outcome을 사용해 batch 실험을 만든다. 데이터 사이트는 자료를 cross-sectional로 설명하지만 다른 안내에는 panel 표현도 있어 자료 성격 설명이 일관되지 않는다. 개인 특성 데이터를 공장 그룹에 그대로 대응시키면 안 된다. |
| Fair Online Resource Allocation 연구 | En, Faenza, Lodi, Muñoz (2026), arXiv:2606.18679. 학회·저널 게재 정보는 조사 시점에 not found. https://arxiv.org/abs/2606.18679 | batch arrival, 시설별 자원, ex-ante Lipschitz fairness를 연결하는 공정성 제약의 실험 근거다. 논문 실험에서는 fairness parameter \(\gamma=1\)일 때 unfair baseline 대비 약 98%, \(\gamma=4\)일 때 약 73%의 offline fair welfare를 보고한다. online 알고리즘은 해당 실험에서 offline fair fluid value의 약 90–99% 수준을 보고한다. | 이 숫자는 논문 데이터와 batch·randomization·facility allocation 가정에만 해당한다. 공장 OTIF나 트럭 공정성에 대한 성능 보장이 아니다. 공개 코드 저장소는 not found. |
| Online-Resource-Allocation code | GitHub에서 다운로드. MIT License. https://github.com/seanrsinclair/Online-Resource-Allocation | waterfilling, linear utilities, nonlinear utilities, perishing 등 온라인 공정 배분 연구 코드가 한 저장소에 정리되어 있다. 공정성 dual update나 비선형 utility 실험의 출발점으로 사용할 수 있다. | 루트 README에서 고정 공개 데이터셋의 개수·크기·해시·완전한 실행 명령은 not found. 공장 route feasibility, 다중 SKU BOM, 트럭 시간창은 없다. 개별 하위 연구의 실험조건을 원 논문과 대조해야 한다. |
| Online Dual Mirror Descent code | GitHub에서 다운로드. 명시적 LICENSE 파일은 not found. README는 12개 advertiser, 100,000 impressions, adx-alloc-data-2014 계열 자료를 설명한다. https://github.com/haihaolu/online_dual_mirror_descent | 온라인 자원 가격 갱신, dual mirror descent, impression/advertiser 자원 배분의 재현 코드를 살펴볼 수 있다. Balseiro, Lu, Mirrokni (2023), Operations Research 71(1), 101–119의 이론과 실험을 잇는 코드다. 논문: https://doi.org/10.1287/opre.2021.2242 | 데이터는 광고 배분이며 자동차 물류가 아니다. README의 오래된 의존성 버전 때문에 현대 Python 환경에서 그대로 실행될지 보장되지 않는다. 명시적 코드 라이선스가 없으므로 복사·수정·제품 내 재사용은 권리 확인 전 금지하는 편이 안전하다. |

공정성에서 중요한 차이는 **개인 간 envy/Lipschitz fairness**, **그룹별 최소 서비스율**, **그룹 간 OTIF 격차 제한**이 서로 다른 정의라는 점이다. Refugee Economies 연구는 유사한 agent가 비슷한 기대 결과를 받도록 하는 ex-ante Lipschitz fairness다. 우리 문제는 공장·지역·중요도 그룹의 누적 정시율을 관리하는 정책이므로, 해당 논문의 수치를 그대로 이식하지 말고 그룹 OTIF 제약을 별도로 정의해야 한다.

## 4. 오픈소스 구현과 라이선스 판단

| 도구 | 라이선스·얻는 방법 | 유용한 기능 | 이 문제에서의 한계·주의 |
|---|---|---|---|
| PyVRP 0.14.x | MIT. GitHub/PyPI. https://github.com/PyVRP/PyVRP https://pypi.org/project/pyvrp/ | CVRP·VRPTW·pickup-delivery, 다중 depot, time window, release time, 여러 용량 차원 등 정적 route candidate 생성에 적합하다. 공개 벤치마크 인스턴스와 BKS 비교가 가능하다. | 온라인 arrival을 자체적으로 보장하지 않으므로 매 tick마다 현재 상태를 넣어 재호출하는 wrapper가 필요하다. 공개 core의 time-dependent travel duration은 제한적이며, HOS와 fairness 관련 고급 기능은 Enterprise 영역으로 안내되어 있다. 다품목 assembly all-of 제약은 외부 master에서 처리해야 한다. |
| VROOM | BSD 2-Clause. https://github.com/VROOM-Project/vroom | shipments, 다차원 capacity, time windows, skills, breaks, vehicle working hours, 여러 routing backend를 지원한다. route feasibility와 빠른 후보 생성 baseline으로 쓸 수 있다. | 하나의 shipment는 pickup-delivery pair이지, 여러 SKU가 모두 도착해야 하는 조립 배치가 아니다. group OTIF fairness·BOM all-of·온라인 경쟁비율은 제공하지 않는다. |
| VROOM Li & Lim benchmark report | VROOM 문서의 Li & Lim 실험 페이지. https://github.com/VROOM-Project/vroom/wiki/Benchmarks | v1.12.0 실험에서 56개 Li & Lim 인스턴스에 대해 평균 약 142 ms, 평균 gap 약 1.57%, median gap 약 1.2%, 최악 약 4.9%를 보고한다. 빠른 정적 PDPTW baseline의 참고값이다. | 이 값은 특정 버전·옵션·하드웨어·목적함수에서 나온 값이며 online dispatch 성능이나 competitive ratio가 아니다. Li & Lim의 계층 목적과 거리 목적의 차이 때문에 공식 BKS와 완전한 apples-to-apples 비교가 아니다. |
| HiGHS | MIT. https://github.com/ERGO-Code/HiGHS https://highs.dev/ | LP·MIP solver와 dual simplex를 제공한다. LP relaxation에서 resource shadow price를 추출하고, 배분 master를 풀기 위한 오픈소스 기반으로 쓸 수 있다. | HiGHS 자체는 vehicle routing solver가 아니다. MIP 정수해의 dual을 온라인 bid price처럼 해석하면 안 된다. dual price는 명시한 LP relaxation·스케일·정규화에 대한 값이다. |
| SCIP 10.x | Apache 2.0. https://scipopt.org/ https://github.com/scipopt/scip | MIP·constraint integer programming, branch-cut-and-price와 custom pricing 구조를 구현하는 데 적합하다. MIPLIB drayage 및 small exact oracle을 풀 수 있다. | route pricing과 BOM master는 직접 모델링해야 한다. solver 라이선스가 Apache 2.0이어도 연결하는 선택적 third-party component는 별도 라이선스를 가질 수 있으므로 빌드 구성을 고정해야 한다. |
| Valhalla | MIT. https://github.com/valhalla/valhalla | truck costing과 차량 제약이 반영된 경로 계산을 제공한다. OSM 도로망과 결합해 truck route 후보의 접근 가능성을 점검할 수 있다. | OSM restriction tag의 지역별 완전성과 실시간 교통은 보장되지 않는다. 이동시간은 현장 로그로 보정해야 한다. OSM 데이터 자체는 ODbL 1.0이다: https://www.openstreetmap.org/copyright |
| pyhailing | PyPI 분류상 Apache Software License. https://pypi.org/project/pyhailing/ | 동적 요청·차량 재배치·제한시간 기반 online dispatch simulator다. | 최신 유지보수 상태와 이전 버전 버그의 구체적 내용은 충분히 확인되지 않았다. 승객 배정 문제라 화물·BOM과 다르다. |
| dynamic-ips | 코드 MIT, 데이터 라이선스 not found. https://github.com/lab-core/dynamic-ips https://doi.org/10.5281/zenodo.20452171 | online DARP와 30초 고정 epoch의 컬럼 생성 비교에 유용하다. | 실행에는 Gurobi 또는 CPLEX가 요구된다. 완전한 FOSS solver stack이 아니며, 데이터 재배포 권리는 별도 확인해야 한다. |
| Online-Resource-Allocation | MIT. https://github.com/seanrsinclair/Online-Resource-Allocation | waterfilling·비선형 utility·perishing fairness의 공정성 레이어를 참고할 수 있다. | 트럭·BOM·route feasibility가 없고, 우리 그룹 OTIF 정의와 논문 fairness 정의가 다르다. |
| online_dual_mirror_descent | 명시적 LICENSE not found. https://github.com/haihaolu/online_dual_mirror_descent | primal-dual 가격 갱신의 코드 구조를 참고할 수 있다. | 라이선스 불명확, 오래된 Python 의존성, 광고 도메인 데이터. 제품 코드에 직접 포함하지 말고 논문 수준의 아이디어만 참고한다. |

### 4.1 권장 조합

- **경로 후보 생성:** PyVRP 또는 VROOM.
- **트럭 제약 경로시간:** Valhalla + OSM, 이후 BTS FMI 또는 내부 telemetry로 보정.
- **배분 master와 dual price:** HiGHS의 LP relaxation으로 dual price를 추출하고, SCIP로 small exact MIP/branch-price oracle을 구성.
- **BOM 상보성:** 자체 모델에서 assembly batch all-of constraint를 구현한다.
- **공정성:** 자체 그룹 OTIF 지표와 dual update를 구현한다. Online-Resource-Allocation 코드는 개념 참고용으로만 쓴다.
- **실시간 기준:** DIMACS pyhailing의 10초 large-timed 조건과 dynamic-ips의 30초 고정 epoch를 서로 다른 latency stress test로 사용한다.

PyVRP·VROOM은 route를 만들고, HiGHS·SCIP는 그 route 후보를 선택하는 역할이다. 경로 생성기 하나가 공급망 BOM과 공장 fairness까지 해결한다고 가정하지 않는 것이 중요하다.

## 5. 알려진 결함과 외삽 위험

### 5.1 공개 자료의 공통 결함

1. **정적 route benchmark가 많다.** Li & Lim, Mendeley PDPTW, SPIDER는 route feasibility와 pickup-delivery를 시험하지만 미래 요청이 시간에 따라 도착하는 online setting은 아니다.
2. **online benchmark는 passenger 중심이다.** pyhailing과 dynamic-ips는 동적 요청·차량 배정을 다루지만 화물의 SKU, 공급사, 조립 BOM을 포함하지 않는다.
3. **BOM 데이터는 운송 경로가 약하다.** 자동차 공급망 Mendeley 데이터는 28,049개 제품의 BOM·다단계 공급망을 제공하지만 실제 truck GPS·30초 dispatch는 제공하지 않는다.
4. **공정성 데이터는 물류가 아니다.** Refugee Economies는 시설 배정 fairness를 실험하지만 공장별 정시율·트럭 운행시간·법정 운전규정은 없다.
5. **실제 이동시간 자료는 지역·시간 해상도가 맞지 않는다.** BTS FMI는 미국 county 연간 percentile이며 정차시간도 포함한다. 우리 30초 tick에 바로 넣을 수 있는 route travel-time truth가 아니다.
6. **라이선스가 데이터와 코드에서 다를 수 있다.** dynamic-ips 코드는 MIT지만 Zenodo 데이터 라이선스는 not found. PyVRP/VROOM의 코드 라이선스가 그들이 읽는 모든 외부 benchmark 데이터의 권리를 자동으로 바꾸지 않는다.
7. **벤치마크 점수는 우리 원장과 다르다.** route distance, profit, passenger wait, route quality, inventory cost, plant idle cost, tardiness cost는 같은 목적함수가 아니다.
8. **공개 BKS는 최적성 증명이 아니다.** best-known solution은 그 시점까지 알려진 해다. exact optimality certificate와 구분해야 한다.

### 5.2 공개 수치의 이전 가능 범위

| 공개 결과 | 숫자 | 우리 문제로 이전 가능한 범위 | 이전하면 안 되는 주장 |
|---|---:|---|---|
| 로테르담 drayage online MIP | 40대 트럭, 하루 평균 65개 작업, 30초 재최적화 | 30초 재계획이 실제 트럭 배차 연구에서 사용된 적 있다는 운영 기준 | 우리 8–40대 fleet에서 같은 계산시간·비용 절감이 나온다는 주장 |
| DIMACS dynamic ride hailing | 500대 차량, 약 50,000 요청, 10초 제한, 50개 대형 timed 인스턴스 | 동적 요청·재배치·실행시간 스트레스의 상한 테스트 | 자동차 부품의 다품목 BOM·공장 정지비용에서 같은 성능이 나온다는 주장 |
| dynamic-ips | 1,102 정류장, 500–3,000대, 30초 B-CG epoch | 30초 batch route-column loop를 비교하는 코드 구조 | Gurobi/CPLEX 결과가 우리 환경의 FOSS solver에서도 재현된다는 주장 |
| VROOM Li & Lim | 평균 약 142 ms, 평균 gap 약 1.57% | 정적 PDPTW 후보 생성기의 빠른 baseline | online fairness 또는 assembly-aware 배차의 142ms 보장 |
| Fair Online Resource Allocation | \(\gamma=1\)에서 98%, \(\gamma=4\)에서 73%의 offline fair welfare | 공정성 강도가 커질 때 welfare가 감소할 수 있다는 정량 예시 | 우리 그룹 OTIF fairness의 비용이 2% 또는 27%라는 주장 |
| BTS FMI | 425만 county OD 행, 11개 필드 | 미국 트럭 이동시간의 거시적 분포 | 30초·개별 트럭·정차 제외 이동시간 ground truth |

### 5.3 established / contested / common practice 구분

- **Established:** BOM all-of가 존재하면 개별 품목 배송 가치의 단순 합이 생산개시 효과와 일치하지 않는다. 공개 자동차 공급망 데이터가 이 구조를 제공한다.
- **Established:** online dispatch는 시간에 따라 도착하는 요청, 제한된 fleet, 시간창, 운행 가능시간을 다룬 공개 benchmark에서 연구되어 왔다.
- **Established:** LP relaxation dual price, route-column generation, fairness-aware allocation을 구현할 공개 코드·solver가 각각 존재한다.
- **Contested / transfer not established:** 광고·승객·난민 시설 배정의 경쟁비율이나 welfare gap이 자동차 inbound logistics에 그대로 적용된다는 주장은 근거가 없다.
- **Common practice:** route 후보를 생성하고 LP/MIP master에서 선택하며 dual price로 자원 희소성을 가격화하는 것은 합리적인 구현 패턴이다. 그러나 이 구현 패턴이 우리 원장에서 우수하다는 것은 실험으로 확인해야 한다.
- **Not found:** BOM all-of + 다중 트럭 joint bundle + 그룹 OTIF fairness + 30초 online dispatch를 동시에 포함하는 공개 데이터셋, 통합 오픈소스 solver, 이 전체 문제에 대한 경쟁비율 보장.

## 6. (e) 우리 시뮬레이터를 위한 재현 가능한 시험

### 6.1 비교할 정책

다음 다섯 팔을 같은 baseline 상태·같은 seed pair로 비교한다.

| 팔 | 정책 | 검증 목적 |
|---|---|---|
| B0 | 현재 tour-bundle + replenishment ranking | 현행 기준선 |
| B1 | additive bid-price: 개별 배송 가치와 자원 가격을 합산 | 기존 value/time 또는 stop-score의 가격화 기준선 |
| B2 | bundle-aware bid-price: 실행 가능한 joint bundle의 do-it 대 hold 비용 차이를 가치로 사용 | BOM 상보성을 반영했을 때의 개선 |
| B3 | B2 + 그룹 OTIF fairness dual price 또는 최소 서비스율 제약 | 비용·정시율·공정성 절충 |
| B4 | 작은 인스턴스의 exact MIP/branch-price oracle | online heuristic이 놓친 최선의 실행 가능 계획과 optimality gap 측정 |

B4는 모든 전체 보드에서 풀 필요가 없다. 공개 drayage 작은 인스턴스, 자동차 BOM 데이터에서 축소한 소형 network, synthetic 2–5개 필수 품목 배치에서 oracle로 사용하면 된다.

### 6.2 시험 자료의 역할 분리

1. **BOM 단위 시험:** Mendeley 자동차 공급망 데이터로 2개 이상 필수 품목의 all-of 조건, 다단계 공급사·부품공장 흐름, 재고·리드타임을 검증한다.
2. **정적 pickup-delivery 시험:** Li & Lim과 Sartori–Buriol 인스턴스로 pickup-delivery 선후관계, 시간창, 용량, 경로거리 계산을 검증한다.
3. **시간의존 이동시간 시험:** Sun et al. 32개 인스턴스로 departure-time-dependent travel time을 별도로 검증한다.
4. **동적 dispatch 시험:** pyhailing과 dynamic-ips로 요청 도착, 재계획 빈도, route update latency, repositioning의 효과를 시험한다.
5. **현실 truck dispatch 외부 비교:** Rotterdam drayage 연구와 MIPLIB drayage 인스턴스를 이용해 30초 reoptimization과 route bundle의 구조를 비교한다.
6. **미국 이동시간 보정:** BTS FMI와 FAF6를 미국 보드의 거시적 OD prior로만 사용한다. county 연간 percentile을 30초 경로시간으로 직접 대체하지 않는다.
7. **공정성 레이어 시험:** Refugee Economies 데이터는 fairness algorithm의 동작·효율 손실을 재현하는 별도 도메인 테스트로만 사용한다. 공장 fairness의 실제 근거로 간주하지 않는다.

### 6.3 의사결정 시점과 동일 난수 테이프

각 tick \(t\)에서 정책은 현재 상태 \(s_t\)와 그 시점까지 공개된 작업지시만 받는다. 미래 주문·미래 교통 실현값은 숨긴다. B0–B4는 같은 초기 상태와 같은 seed pair를 사용한다. do-it 대 hold counterfactual은 같은 미래 난수 테이프를 사용하되, 실제 정책의 선택에는 미래 난수값이 노출되지 않도록 한다.

### 6.4 Bundle 값과 fairness 가격

계획 \(a\)의 값을 다음과 같이 계산한다.

\[
\hat V_t(a)=
\hat C^{\mathrm{hold}}_{t:T}
-
\hat C^{\mathrm{do}(a)}_{t:T}
\]

여기서 \(\hat C\)는 프로젝트 원장 기준 비용의 counterfactual 추정치다. B2는 이 값을 개별 주문 점수의 합으로 대체하지 않는다.

그룹 공정성은 최소한 다음 두 지표를 함께 보고한다.

\[
OTIF_g=
\frac{\#\text{on-time closed orders in }g}
{\#\text{orders in }g\text{ due within horizon}}
\]

\[
Gap_{\mathrm{OTIF}}=
\max_g OTIF_g-\min_g OTIF_g
\]

그룹별 최소 기준 \(\underline{s}_g\)와 허용 격차 \(\epsilon\)은 사전에 정하고, 실험 결과를 본 뒤 유리하게 바꾸지 않는다. 그룹의 크기가 작으면 표본오차가 커지므로 주문 수와 수량 가중 지표를 함께 보고한다.

### 6.5 Held-out case

**권장 held-out은 BMW Spartanburg 보드 전체**다. 다른 보드에서 정책 파라미터·가격 갱신률·fairness threshold를 조정하고, Spartanburg의 주문·수요·이동시간·seed 결과는 정책 선택에 사용하지 않는다. 미국 board이므로 BTS FMI를 거시 이동시간 분포 확인에 쓸 수 있지만, 그 집계값을 실제 경로시간으로 직접 대입하지 않는다.

만약 Spartanburg가 이미 정책 튜닝에 사용되었다면, held-out 보드는 아직 튜닝에 쓰지 않은 나머지 보드 중 하나로 바꾼다. 다섯 보드가 모두 튜닝에 사용되었다면 새로운 공급사·공장 연결 topology와 별도 seed family를 만들어 held-out으로 봉인한다. 핵심은 seed만 무작위로 나누는 것이 아니라, 하나의 네트워크 구조 또는 수요 패턴 전체를 튜닝에서 제외하는 것이다.

### 6.6 사전 등록할 결과와 무효화 조건

주요 결과는 다음 순서로 보고한다.

1. reduced ledger: \(C_{\mathrm{idle}}+C_{\mathrm{late}}\)
2. total cost: 정지·지각·트럭·재고 비용 전체
3. OTIF와 그룹별 \(OTIF_g\)
4. 그룹 간 \(Gap_{\mathrm{OTIF}}\)
5. 종료시점 미완료 작업지시 수와 잔여 지각량
6. 신규 blocked work order와 법정 운행 위반 수
7. truck utilization, empty travel, dock waiting
8. 정책 의사결정 wall-clock latency의 median·p95·max

현재 프로젝트의 판정 계약에 있는 상대 비용 bound와 OTIF margin을 그대로 사용한다. 공개 문헌의 welfare gap을 임의로 우리 비용 허용치로 바꾸지 않는다. 정책이 실제 운영에서 매 30초 안에 결정을 내야 하는 모드라면 p95 wall-clock latency가 30초보다 짧아야 한다. 시뮬레이션 시간이 wall-clock과 동기화되지 않는 모드라면 별도 wall-clock budget을 사전에 선언한다.

**다음 중 하나라도 발생하면 해당 방법을 채택하지 않는다.**

- B2가 held-out에서 B1/B0 대비 reduced ledger를 개선하지 못하거나, 개선이 paired-run 불확실성보다 작다.
- do-it 대 hold 점수의 양·음 부호가 실제 원장 차이를 반복적으로 잘못 예측한다.
- B3가 사전 등록한 그룹 OTIF 하한을 지키지 못하거나, 특정 그룹의 서비스율을 올리는 대신 다른 비교 가능 그룹의 정시율을 허용치 이상 악화시킨다.
- B2/B3가 신규 blocked work order 또는 법정 운행 위반을 만든다.
- 정책의 p95 계산시간이 사전에 선언한 wall-clock budget을 넘는다.
- 성능 개선이 종료시점 미완료 주문의 지각비용 누락에 의존한다. 미완료 주문의 잔여 지각량을 별도 보고했을 때 이점이 사라지면 방법의 이점으로 인정하지 않는다.
- B4 소형 oracle 대비 B2/B3의 gap이 사전 등록한 허용범위를 지속적으로 초과한다.

### 6.7 재현 패키지에 반드시 남길 것

- 데이터셋 DOI·버전·라이선스·다운로드 날짜·SHA-256
- 인스턴스 변환 스크립트와 원본 인스턴스 식별자
- 코드 commit SHA, solver 버전, Python 버전, OS, CPU, thread 수
- seed pair와 난수 테이프 생성 규칙
- 정책 파라미터, dual step size, fairness 그룹·하한·격차
- 후보 route bundle 생성 규칙과 feasibility checker
- B0–B4 각 실행의 raw event log, ledger breakdown, 종료시점 백로그
- 실행 wall-clock, timeout, fallback 사용 여부
- 라이선스가 불명확한 데이터·코드는 배포 패키지에 포함하지 않고 외부 획득 지침만 제공

## 7. 최종 권고 — 이 관점이 우리 사례에 바꾸는 것

| 우리 사례에 대한 권고 | 근거 자료 |
|---|---|
| 개별 부품의 value/time 합산을 정답으로 취급하지 말고, BOM all-of를 만족시키는 joint bundle의 do-it 대 hold 비용 차이를 점수화한다. | 자동차 공급망 데이터 28,049개 제품·12개 노드·11개 아크·14일: https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| 30초 온라인 재계획은 비현실적 가정이 아니다. 다만 uncertainty 유형에 따라 online MIP와 agent 방식의 우열이 바뀌므로 우리 seed·보드에서 검증한다. | Rotterdam drayage 40대 트럭·65개 작업/일·30초 재최적화: https://doi.org/10.1016/j.trc.2009.04.018 |
| online dispatch runtime은 pyhailing의 10초 timed stress와 dynamic-ips의 30초 epoch를 별도 축으로 시험한다. | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/ https://github.com/lab-core/dynamic-ips |
| 정적 pickup-delivery와 시간의존 이동시간을 다른 테스트로 분리한다. | Li & Lim 354개: https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; 시간의존 PDPTW 32개: https://data.mendeley.com/datasets/t2m8vny25k/1 |
| 미국 보드의 이동시간 prior에는 BTS FMI를 쓰되, 연간 county elapsed time을 30초 주행시간으로 간주하지 않는다. | https://catalog.data.gov/dataset/bts-atri-freight-mobility-initiative-county-to-county-truck-travel-times-2021-experimental https://data.transportation.gov/d/mayv-2qfz |
| fairness는 논문 속 envy/Lipschitz fairness를 그대로 복사하지 말고, 우리 공장 그룹의 OTIF 하한·허용 격차로 정의한다. | Refugee Economies 데이터: https://refugee-economies.org/dataset ; Fair Online Resource Allocation: https://arxiv.org/abs/2606.18679 |
| 오픈소스는 경로 생성·LP/MIP master·truck routing·fairness 레이어로 나누어 조합한다. 단일 solver가 BOM·온라인·공정성을 모두 해결한다고 가정하지 않는다. | PyVRP: https://github.com/PyVRP/PyVRP ; VROOM: https://github.com/VROOM-Project/vroom ; HiGHS: https://github.com/ERGO-Code/HiGHS ; SCIP: https://github.com/scipopt/scip ; Valhalla: https://github.com/valhalla/valhalla |
| 상업적 사용 전 데이터 라이선스를 먼저 확인한다. Amazon LMRRC는 CC BY-NC 4.0이며, 일부 legacy benchmark·DARP 자료는 라이선스 not found다. | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://miplib.zib.de/ ; https://doi.org/10.5281/zenodo.20452171 |
| 공개 데이터 하나로 전체 문제를 검증했다고 주장하지 않는다. 자동차 BOM, 드레이지, 동적 배차, 이동시간, 공정성 자료를 각각 검증한 뒤 우리 held-out board에서 통합시험한다. | 위 표의 자동차 BOM·Rotterdam drayage·DIMACS·BTS FMI·Refugee Economies 자료 |

**최종 판정:** 이 관점에서 얻는 것은 “정답 알고리즘 하나”가 아니라, BOM 상보성·동적 dispatch·트럭 이동시간·공정성·계산시간을 각각 검증할 수 있는 재사용 증거의 조합이다. 우리 사례에 대한 최종 채택 기준은 공개 벤치마크의 점수나 이론적 경쟁비율이 아니라, 같은 seed pair로 실행한 held-out 보드에서 reduced ledger·OTIF·그룹 fairness·법정 제약·계산시간을 동시에 통과하는지 여부다.
