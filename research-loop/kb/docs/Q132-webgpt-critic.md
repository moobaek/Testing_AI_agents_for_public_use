---
id: Q132-webgpt-critic
question_id: Q132
domain: logistics
source: webgpt-critic
title: 커버 기간(Reichweite)이 가장 짧은 부품 먼저 — 세트 완성과 부딪칠 때
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q132 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q132 · Reichweite 우선순위의 반대 증거 · 실패 사례

- 조사 기준일: 2026-11-29
- 관점: 회의론자. 표준 방법이 실패하는 조건, 음성·무효 결과, 복제·전이 실패, 숨은 가정, 반대 결론이 성립하는 조건만 다룬다.
- 범위: 자동차 부품 입고·공장 간 운송·조립 라인의 보완재(BOM) 동시 가용성. 기존 일반 조사 파일인 `research-loop/results/Q132/webgpt.md`의 U1/U2 예시, 일반 방법론 설명, 기존 출처 목록은 반복하지 않는다. 여기서는 새로 확인한 반대 증거와 그 적용 한계를 추가한다.

## 0. 판정 요약

**결론: shortest-cover-first(SCF)가 kit-completeness-first(KCF)보다 라인 정지를 일반적으로 줄인다는 공개 증거는 찾지 못했다. 반대 방향의 보편적 우위도 입증되지 않았다. 직접적인 자동차 inbound 물류 head-to-head 실험은 not found.**

현재 근거가 지지하는 더 좁은 결론은 다음과 같다.

1. **SCF가 유효할 수 있는 조건**은 품목별 수요가 안정적이고, 단일 SKU의 재고 부족이 실제 보충 우선순위를 결정하며, 가까운 미래 수요를 알고, 보충 리드타임이 비교적 예측 가능한 경우다. de Vries et al.의 Stock-Needs Ratio(SNR)는 화장품 창고의 forward-picking 영역에서 0-pick을 줄였다. 하지만 이는 단일 품목 피킹창고의 보충 문제이지, 여러 부품이 동시에 있어야 배치가 시작되는 자동차 조립 라인의 정지 시간 실험이 아니다. https://doi.org/10.1016/j.ejor.2013.12.045

2. **SCF가 실패할 수 있는 조건**은 과거 평균 소비량이 향후 생산 순서와 다르거나, 수요가 계절·제품 믹스에 따라 바뀌거나, ETA가 불확실하거나, 여러 SKU가 하나의 작업지시를 공동으로 구성하는 경우다. forward-coverage 목표가 계절 전환에서 서비스 수준을 평균 약 10%p 낮추는 ‘landslide effect’를 만들 수 있다는 연구가 있다. 다만 그 연구는 coverage 기반 재고 목표를 검증한 것이지, inbound 트럭의 SCF 순위 규칙을 직접 검증한 것은 아니다. https://doi.org/10.1111/poms.12283

3. **KCF가 유효할 수 있는 조건**은 생산 오더와 BOM이 미리 알려지고, 해당 오더의 모든 부품이 함께 있어야만 생산을 시작할 수 있으며, 도착 시점까지의 부품 배분을 정확히 계산할 수 있는 경우다. BMW Group의 산업 실무를 다룬 Ostermeier et al.은 sequencing·kitting·batch supply와 line stocking·JIT·JIS를 서로 다른 공급 전략으로 구분한다. 모든 부품에 하나의 규칙을 적용하는 것은 산업 실무와 맞지 않는다. https://doi.org/10.1080/21693277.2023.2200808

4. **KCF가 실패할 수 있는 조건**은 공유 부품을 여러 오더에 중복 배정하거나, 키트 준비·피킹·운송에서 누락이 발생하거나, 완성 키트 수만 세고 납기·정지 비용·수량을 무시하는 경우다. 실제 자동차 공장의 키트 품질 연구는 준비 오류와 공통 원인에 의한 여러 키트의 동시 누락을 보고한다. 반면 일부 in-line kitting 최적화 연구는 모든 컨테이너에 충분한 부품이 있다고 가정하여 보충 문제 자체를 제외한다. https://doi.org/10.1080/00207543.2020.1785035 ; https://doi.org/10.1007/s00291-022-00680-z

5. **공개 근거의 가장 큰 공백**은 바로 이 프로젝트의 평가량인 ‘부품 부족으로 인한 plant line-stop ticks’다. 공개 연구는 0-pick, 서비스 수준, 키트 오류, 피커 이동거리, 재고비용 등을 측정하지만, 같은 자동차 BOM·트럭 ETA·생산 오더 조건에서 SCF와 KCF를 비교한 정지 틱 수는 not found.

따라서 현재의 가장 방어 가능한 선택은 SCF 또는 KCF 하나를 표준으로 채택하는 것이 아니다. 공급 흐름을 line-stock/JIT와 order-dependent JIS/kitting으로 먼저 나누고, SCF·단기 수요비율·BOM 기반 KCF를 경쟁 기준선으로 두어 **정지 틱과 정지 비용을 held-out 케이스에서 직접 비교**해야 한다.

## 1. 조사 범위와 최소 운영 정의

### 1.1 이번 질문에서 비교하는 결정

의사결정 시각을 \(t\), 후보 운송 행동을 \(a\)라고 둔다. \(a\)는 특정 트럭·적재량·경로·도착 시각을 포함하는 실행 가능한 운송 계획이다. 부품 \(i\)의 도착 예상 시각은 \(\eta_i(a)\)로 표시한다.

결정 시점에 사용할 수 있는 정보 집합은 \(\mathcal F_t\)다. 여기에 들어갈 수 있는 것은 다음과 같다.

- 사용 가능한 현재 재고, 예약·할당 수량, 품질 보류·불량 수량
- 생산 오더의 생성 여부, 수량, release tick, due tick, BOM과 제품 변형 정보
- 이미 확정된 입고·운송 일정과 계획 ETA
- 현재 트럭 위치, 적재 가능량, 운전·휴식 규칙, 경로별 계획 이동시간
- 공장·라인의 현재 상태와 알려진 생산 순서

반대로 아직 실현되지 않은 실제 교통 지연, 미래 고장, 미래 수요 오차, 향후 실제 도착 시각을 정책 입력에 넣으면 안 된다. 이 값들은 시뮬레이션 결과를 채점할 때만 사용한다. 계획 ETA와 실제 ETA를 혼동하면 미래 정보 누출이 발생한다.

Ostermeier, Jaehnert & Deuse (2023)는 자동차 산업에서 생산 오더가 물리적 생산 시작보다 며칠 먼저 생성될 수 있고, 오더가 생성되면 BOM 기반 부품 요청을 산출할 수 있다고 설명한다. 동시에 생산 순서 위치는 바뀔 수 있으며, 공급 전략에 따라 부품 요청과 실행 과정이 다르다. 따라서 ‘오더가 존재한다’는 사실과 ‘실제 생산 순서·소비 시각이 확정되었다’는 사실은 구분해야 한다. https://doi.org/10.1080/21693277.2023.2200808

### 1.2 Reichweite와 SCF의 최소 정의

품목 \(i\)의 사용 가능 재고를 \(I_i^{usable}(t)\), 추정 평균 소비율을 \(\bar d_i(t)\)라고 두면 단순 coverage는

\[
RC_i(t)=\frac{I_i^{usable}(t)}{\bar d_i(t)}
\]

이다. \(I_i^{usable}\)의 단위가 개, \(\bar d_i\)의 단위가 개/틱이면 \(RC_i\)는 틱이다. 가장 작은 \(RC_i\)를 먼저 보충하는 것이 SCF다.

이 정의에서 중요한 취약점은 분모다. \(\bar d_i\)가 과거 평균인지, 현재 생산계획에서 계산한 미래 평균인지, 제품 믹스를 반영한 예측인지에 따라 우선순위가 달라진다. \(\bar d_i=0\)이면 값은 정의되지 않고, 간헐 수요에서는 작은 표본의 평균이 매우 불안정하다. 예약·품질 보류·입고 예정량을 무시한 on-hand만 쓰면 실제 사용 가능 재고와 다른 순위를 낸다.

단순 평균 대신 계획 입고와 시변 수요를 포함한 단일 SKU의 예상 stockout 시각을 계산할 수 있다.

\[
T_i^{SO}(t)=\inf\left\{h\geq0:
I_i^{usable}(t)+
\sum_{r:\eta_r\leq t+h}q_{ir}
-
\sum_{\tau=t}^{t+h}\hat d_i(\tau)<0
\right\}
\]

여기서 \(q_{ir}\)는 입고 \(r\)의 품목 \(i\) 수량, \(\hat d_i(\tau)\)는 시각 \(\tau\)의 예측 소비량이다. 이 값은 단순 \(I/\bar d\)보다 미래 수요와 예정 입고를 반영하지만, 여전히 단일 SKU의 위험이다. 여러 품목이 동시에 있어야 하는 작업 오더의 완성 가능성을 직접 계산하지 않는다.

### 1.3 KCF의 최소 정의와 ‘물리적 키트’의 차이

작업 오더 \(j\)의 BOM에서 품목 \(i\)가 단위 제품당 필요한 수량을 \(b_{ij}\), 오더 수량을 \(q_j\), 오더에 필요한 품목 집합을 \(B_j\)라고 둔다. 오더에 배정 가능한 재고를 \(A_i(t)\)라 하면, 다른 오더에 같은 재고를 중복 배정하지 않는다는 조건 아래 가상으로 완성할 수 있는 단위 수는

\[
K_j(t)=
\min_{i\in B_j,\ b_{ij}>0}
\left\lfloor \frac{A_i(t)}{b_{ij}}\right\rfloor
\]

로 쓸 수 있다. \(K_j(t)\ge q_j\)이면 해당 오더 수량 전체에 필요한 부품이 준비된 것이다. 이 식은 **가상 BOM 가용성**의 정의이지, 물리적으로 피킹·검수·포장된 키트가 존재한다는 뜻은 아니다.

KCF 점수는 예를 들어 후보 행동 \(a\)가 도착한 뒤 새로 완성되는 오더 수량을 세어

\[
S_{KCF}(a)=
\sum_j w_j
\left[K_j(t\mid a)-K_j(t\mid hold)\right]
\]

로 만들 수 있다. \(w_j\)는 오더 우선순위 가중치다. 완성 키트 수만 세는 무가중 KCF와, release/due/정지 비용을 반영한 가중 KCF는 서로 다른 정책이다. 공개 문헌에서 모든 산업에 통용되는 단일 ‘kit-completeness priority’ 공식은 not found. 위 식은 재현 실험을 위한 명시적 운영화다.

공유 부품이 있는 여러 오더를 다룰 때는 재고를 중복 계산하면 안 된다. 오더별 완성 수량 \(y_j\)를 다음 제약으로 동시에 결정해야 한다.

\[
\max_{y_j\in\mathbb Z_{\geq0}}\sum_jw_jy_j
\quad\text{subject to}\quad
\sum_jb_{ij}y_j\leq A_i\quad \forall i,\qquad
0\leq y_j\leq q_j
\]

이 문제는 단순히 각 오더의 완성률을 독립 계산하는 것과 다르다. 공유 부품을 어느 오더에 배정할지 결정해야 한다.

### 1.4 실제 비교 대상은 line stop ticks

이 프로젝트에서 정책의 1차 결과는 0-pick 수나 완성 키트 수가 아니라, 수요가 있고 라인이 배치를 시작할 수 있지만 하나 이상의 필수 부품이 부족한 tick 수다. 한 공장의 한 tick에서 여러 부품이 동시에 부족해도 stop tick은 한 번만 세고, 누락된 품목 집합은 별도 계측해야 한다. 그렇지 않으면 같은 정지 시간을 여러 부품에 중복 귀속한다.

\[
S_{stop}=\sum_p\sum_t
\mathbf 1\{\text{plant }p\text{ has demand, line is start-eligible, and a required component is missing}\}
\]

정지 비용은 프로젝트 장부의 tick당 비용을 곱한다. 0-pick은 창고 피킹 작업이 한 줄을 충족하지 못한 횟수이고, 키트 오류는 키트 준비 과정의 품질 사건이며, walking distance는 작업자 이동량이다. 이 세 값은 라인 정지 tick과 동치가 아니다.

프로젝트 내부 brief 기준으로 현재 공장 재고는 (plant,item)별 단일 수량이며, 재고가 들어온 뒤 lot/kit identity는 유지하지 않는다. 따라서 현 상태에서 KCF를 계산하더라도 그것은 **재고 수량을 오더에 가상 배정한 결과**다. 물리적 키트의 누락·오피킹·품질 보류·키트 간 부품 전용(cannibalization)을 모델링했다고 주장할 수 없다.

## 2. 표준 방법이 실패하는 지점

### 2.1 Reichweite는 위험 확률이 아니라 비율이다

coverage는 재고를 소비율로 나눈 시간 척도다. 수요와 리드타임이 고정되고 소비가 균일하면 직관적인 지표가 된다. 하지만 coverage 자체에는 다음 정보가 없다.

- 다음 생산 오더가 해당 품목을 실제로 필요로 하는 시각
- 다른 필수 부품이 같은 시각까지 준비되는지
- 공급업체·운송 리드타임의 분산과 꼬리 위험
- 품질 보류, 예약, 대체품, 공통 부품 배분
- 평균 수요 예측의 오차와 제품 믹스 전환

Neale & Willems (2015)는 forward-coverage inventory target이 계절 수요 전환에서 ‘landslide effect’를 만들 수 있음을 보고했다. 낮은 수요에서 높은 수요로 넘어갈 때 재고가 과도하게 쌓이고, 높은 수요에서 낮은 수요로 넘어갈 때 서비스 수준이 크게 떨어지는 현상이다. 연구 사례의 평균 서비스 수준 손실은 약 10%p였다. 계절성, 리드타임, 수요 불확실성이 커질수록 효과가 악화될 수 있다고 보고했다. 이 결과는 coverage 목표의 취약성을 보여주지만, SCF 트럭 dispatch의 직접 비교 실험은 아니다. https://doi.org/10.1111/poms.12283

독일 자동차 부품 생산의 실무 사례에서는 최소 생산 Reichweite를 milk-run의 Taktanzeiger로 활용한 예가 있다. Porsche Consulting의 Graf & Baller (2016)는 Schaeffler Hirschaid의 동적 자재 공급 사례에서 사용 지점 재고를 몇 시간 수준으로 줄이고 약 5시간 간격으로 공급하는 접근을 소개했다. 1년 뒤 재고가 절반 미만으로 감소하고 부족 상황이 줄며 생산량이 늘었다는 사례 수치도 제시한다. 그러나 이는 line-back, 슈퍼마켓, 공급 경로·주기 재설계 등을 포함한 전체 개선 패키지다. 가장 낮은 Reichweite 규칙만의 인과 효과로 해석할 수 없다. 또한 해당 사례는 공급 주기/Takt를 조정하는 것이지, 서로 보완적인 모든 SKU의 트럭 적재 순위를 SCF로 정한 직접 실험은 아니다. https://newsroom.porsche.com/de/unternehmen/porsche-consulting/porsche-consulting-logistikprozesse-verbessern-12243.html

따라서 ‘자동차 업계에서 Reichweite를 쓴다’는 사실은 ‘최단 Reichweite SKU를 먼저 운송하면 라인 정지가 줄어든다’는 증거가 아니다. Reichweite는 목표·경보·공급 주기 설정에 쓰일 수 있고, dispatch 우선순위는 별도 문제다.

### 2.2 안전재고·재주문점도 가정을 잘못 쓰면 부족하게 계산된다

표준적인 재주문점은

\[
ROP_i=\mu_{L,i}+SS_i,\qquad
SS_i=z_\alpha\sigma_{L,i}
\]

로 쓴다. \(\mu_{L,i}\)는 리드타임 동안의 평균 수요, \(\sigma_{L,i}\)는 리드타임 수요의 표준편차, \(z_\alpha\)는 목표 cycle-service level \(\alpha\)의 표준정규 분위수다. 리드타임이 고정이고 기간별 수요가 독립·동일분포라면 \(\mu_L=L\mu_d\), \(\sigma_L=\sigma_d\sqrt L\)로 단순화할 수 있다.

문제는 이 단순화가 예측 오차를 독립으로 취급한다는 점이다. Prak, Teunter & Syntetos (2017)는 예측된 수요에서 리드타임 수요 분산을 계산할 때 기간별 예측 오차가 양의 상관을 가질 수 있음을 보였다. 단순히 한 기간 분산에 리드타임을 곱하는 전통적 절차는 안전재고를 최대 30% 낮게 계산하고 목표 서비스 수준보다 최대 10%p 낮은 결과를 낼 수 있었다. 이 논문은 일정 리드타임·정상 수준 주위의 stationary i.i.d. 수요를 다루므로, 자동차 수요에 그대로 적용할 수 있는 수치는 아니다. 다만 ‘평균 소비율로 계산한 coverage가 충분하다’는 주장을 약화시키는 근거다. https://doi.org/10.1016/j.ejor.2016.06.035

Babai et al. (2022)는 리드타임 수요 분산을 추정하는 방법을 수요 자기상관과 stochastic lead time 조건에서 비교했다. 개별 기간의 예측오차 분산을 단순 합산하는 방식은 높은 양의 자기상관과 확률적 리드타임에서 가장 부정확할 수 있었고, 재고 비용과 서비스 수준을 악화시켰다. 높은 음의 자기상관에서는 상대적 순위가 달라지는 예외도 보고했다. 즉, 분산 추정 방법의 우열도 수요의 상관 구조에 따라 바뀐다. https://doi.org/10.1016/j.ejor.2021.04.017

일반식으로 보면

\[
\operatorname{Var}\left(\sum_{t=1}^{L}e_t\right)
=
\sum_{t=1}^{L}\operatorname{Var}(e_t)
+
2\sum_{1\le t<u\le L}\operatorname{Cov}(e_t,e_u)
\]

이다. 기간별 예측 오차 \(e_t\)의 공분산 항을 버리면 양의 상관이 있는 경우 리드타임 수요 변동을 과소평가한다. 평균 소비량만 분모로 쓰는 SCF는 이 불확실성 정보를 더 많이 잃는다.

### 2.3 간헐 수요에서는 coverage 분모가 특히 불안정하다

간헐 수요 품목은 0 수요 기간 사이에 불규칙한 양의 수요가 나타난다. 이 경우 평균 소비율이 낮다고 해서 가까운 미래에 소비가 없다는 뜻은 아니다. 한 번의 대형 오더가 도착하면 재고 coverage가 급격히 바뀐다.

Zhou & Viswanathan (2011)은 service-parts 재고에서 bootstrap 방식이 긴 수요 이력의 생성 데이터에서 parametric 방식보다 나은 결과를 보일 수 있다고 보고했다. 그러나 Hasni et al. (2019)은 앞선 실증 비교가 50 SKU의 작은 표본에 의존했다고 지적하고, 더 넓은 수요 분포·리드타임·파라미터 조건과 7,000 SKU의 경험 자료로 비교를 확장했다. 높은 간헐성과 짧은 리드타임에서는 SBA(parametric)가 VZ bootstrap보다 나은 결과를 보였다. 앞선 결과의 우위가 제한된 통제 변수·분포 가정에 의존할 수 있다는 복제·확장 결과다. 이것은 SCF 자체의 직접 복제 실패는 아니지만, SCF 분모에 넣는 수요 예측 방법도 데이터 조건에 따라 우열이 바뀐다는 뜻이다. https://doi.org/10.1016/j.ijpe.2010.12.020 ; https://doi.org/10.1016/j.ijpe.2018.03.001

Gonçalves, Carvalho & Cortez (2020)의 안전재고 문헌 리뷰는 1977~2019년 95개 연구를 검토했다. 그중 62개(65%)는 실제 사례나 산업 적용을 보고하지 않았고, 방법론의 88%는 분석/최적화, 6%는 시뮬레이션, 6%는 하이브리드였다. 자동차 산업의 실증 연구는 6편이었으며, 그중 60%가 다제품 모델을 사용했다. 이 리뷰는 안전재고 방법의 검토이지 SCF와 KCF의 비교는 아니다. 그러나 수식이 있는 재고 정책을 자동차 현장에 그대로 옮기기 전에 다제품 실제 데이터와 시뮬레이션으로 검증해야 한다는 근거다. https://doi.org/10.1016/j.orp.2020.100164

### 2.4 단기 수요를 쓰는 SCF 유사 규칙은 성공했지만, 문제 구조가 다르다

de Vries, Carrasco-Gallego, Farenhorst-Yuan & Dekker (2014)의 Stock-Needs Ratio(SNR)는 단순 평균 일일 소비량 대신 **현재 picking wave의 알려진 단기 수요**를 분모로 사용한다.

\[
SNR_h=\frac{S_h}{\sum_{k=1}^{N_h}Q_h(k)}
\]

- \(S_h\): 품목 \(h\)의 forward-picking 영역 재고
- \(N_h\): 현재 wave에서 품목 \(h\)를 포함하는 주문행 수
- \(Q_h(k)\): 해당 주문행의 품목 \(h\) 수요량
- 작은 SNR일수록 보충 우선순위가 높다.

실제 화장품 물류창고의 forward-picking 영역에 적용한 뒤 1,000개 주문행당 0-pick은 13.8에서 2.9로 줄었다. 다만 이 결과는 현장 전후 비교이며, 무작위 통제 실험이나 자동차 조립 라인의 stop-tick 비교가 아니다. https://doi.org/10.1016/j.ejor.2013.12.045

같은 연구의 시뮬레이션에서 평균 0-pick은 Random 53.59, SNR 12.56, OBR 9.61, OQBR 9.29 per wave였다. 따라서 그 실험에서는 OQBR이 SNR보다 약 26% 적은 0-pick을 만들었다. 하지만 저자들은 수치 실험의 입력 설정이 상당 부분 임의적이며, 정량 효과 크기를 일반화하기보다 정책 간 정성적 차이를 보려는 목적이라고 경고한다. 또한 OQBR은 알려진 wave duration, picking time 분포, 보충 실행시간, 충분한 총 재고 등의 가정을 둔다. 자동차 inbound 트럭의 도로 지연·휴식 규칙·복수 부품 동시 필요·다중 공장 배분을 그대로 포함한 모델이 아니다. https://repub.eur.nl/pub/31014/

이 연구에서 가져올 수 있는 결론은 ‘평균 일일 소비율보다 현재 오더의 단기 수요를 분모에 넣는 편이 단일 SKU 보충에는 더 적합할 수 있다’는 정도다. ‘SNR이 자동차 라인 정지를 80% 줄인다’고 옮기면 잘못된 전이다.

### 2.5 키트 완성도는 재고 수량 외의 문제를 포함한다

자동차 산업의 공급 전략은 line stocking, sequencing, kitting, batch supply, JIT, JIS, JIS-kit 등으로 나뉜다. Ostermeier et al. (2023)은 창고 부품과 공급업체 직송 부품을 구분한다. JIT는 SKU별 박스의 order-independent 보충에 가깝고, JIS·JIS-kit는 생산 오더/순서에 의존한다. 창고 부품에서도 line stocking은 order-independent인 반면 kitting·sequencing·batch supply는 order-dependent다. 이 전략들은 실제로 혼합 사용된다. https://doi.org/10.1080/21693277.2023.2200808

같은 논문은 생산 오더와 BOM만 비교하는 단순 매칭으로 부품 요청을 산출하기에 충분하지 않은 사례를 설명한다. 하나의 part number가 제품 모델에 따라 서로 다른 작업장에 공급될 수 있고, 나사처럼 BOM 수량 전체가 하나의 공급 스트림에서 오지 않을 수도 있다. 따라서 부품의 part family, 공급 스트림, 작업장, 오더 속성까지 연결해야 한다. KCF가 BOM 목록과 재고 SKU만 비교한다면 이 부분을 놓친다. https://doi.org/10.1080/21693277.2023.2200808

Hanson (2012)의 자동차 조립 공장 연구는 kitting과 continuous supply를 비교하지만, 범위는 공장 내부(in-plant) 자재 공급이며 외부 공급업체에서 공장으로 들어오는 inbound delivery는 포함하지 않는다. 저자는 제품 믹스, 물량, 키트 준비 방식, 라인 구성에 따라 결과가 달라진다고 정리한다. 따라서 이 연구를 근거로 supplier-to-plant 트럭의 KCF를 정당화할 수 없다. https://publications.lib.chalmers.se/records/fulltext/155418.pdf

키트 준비 오류도 별도 문제다. Fager, Johansson & Medbo (2021)는 세 자동차 제조 사례를 조사했다. 한 사례의 약 20개 공정이 속한 부문에서 보고된 오류율은 백만 개 피킹 부품당 22건이었다. 다른 사례에서는 부품 부족이 같은 batch의 여러 키트에 영향을 주어 여러 키트 오류를 만들 수 있었고, 일부 사례의 오류 기록은 신뢰할 만한 수치로 남아 있지 않았다. 이 22ppm은 한 부문에서 보고된 값이지, 자동차 산업 전체의 표준 오류율도 아니고 라인 정지 확률도 아니다. https://doi.org/10.1080/00207543.2020.1785035

Caputo, Pelagagge & Salini (2017)는 키트 준비·취급·운송 단계의 인적 오류와 품질 문제를 event-tree 방식으로 모델링했다. 논문은 당시 공급 전략별 품질 비용과 오류율을 직접 비교한 연구가 부족하다고 지적하고, 설명용 수치 사례를 제시한다. 이 모델은 키트 오류를 무시하면 안 된다는 근거이지, KCF가 SCF보다 정지를 줄인다는 실측 결과는 아니다. https://doi.org/10.1016/j.cie.2017.04.004

반대 방향의 숨은 가정도 있다. Fedtke & Boysen (2023)의 in-line kitting 최적화 연구는 피커의 이동거리를 줄이는 문제를 다루며, 컨테이너마다 충분한 부품이 항상 있다고 가정해 계획 기간 중 재보충을 고려하지 않는다. 라인 정지가 비싸므로 그 전제가 성립한다고 두는 것이다. 이런 모델의 walking-distance 개선을 ‘키트 우선순위가 inbound 라인 정지를 줄인다’는 증거로 인용하면 종속변수를 바꿔치기한 셈이다. https://doi.org/10.1007/s00291-022-00680-z

### 2.6 보완재가 있는 ATO에서는 품목 순위보다 배분 문제가 중요해진다

여러 제품이 같은 부품을 공유하는 assemble-to-order(ATO) 구조에서는 각 품목의 재고를 오더별로 독립 계산할 수 없다. ElHafsi, Fang & Hamouda (2020)는 일반 제품 구조 ATO에서 여러 부품의 동시 가용성, 여러 제품 사이의 공통 부품 배분, 부품별 조달 리드타임 차이가 문제를 어렵게 만든다고 설명한다. 일반 구조의 최적 정책은 상태 차원이 커져 계산상 다루기 어렵고, 연구는 분해 휴리스틱(DHP)을 제안했다. 5개 부품·6개 제품까지는 평균 비용 차이가 4% 미만이었지만, 9개 부품·10개 제품의 결과는 두 특수 제품 구조에 대한 평균 suboptimality gap 9% 이내라는 제한된 범위다. 이것은 SCF/KCF 비교가 아니라, 단순 kit score로 일반 다품목·다제품 배분 문제를 대체하기 어렵다는 근거다. https://doi.org/10.1016/j.ejor.2020.03.016

Huang (2014)은 다제품·다부품 periodic-review ATO에서 FCFS 이외의 부품 배분 규칙을 비교했다. 기간 내 LCFS와 시간창 내 제품 우선순위 규칙은 서비스 지표를 크게 개선하고 benchmark를 이기는 경우가 있었지만 운영 비용은 다소 증가했다. 효과는 고객 서비스 차별화가 중요한 경우에 가장 컸다. 즉, 모든 키트의 완성 개수를 동일하게 세는 KCF보다 오더별 서비스·비용 우선순위가 더 중요할 수 있다. https://doi.org/10.1007/s10479-014-1629-z

반대로 Huang & de Kok (2015)는 선형 보유·백로그 비용과 periodic review 조건에서 FCFS component allocation 아래의 최적 multi-matching을 분석했다. 한 부품이 부족해 주문이 백로그될 때 다른 부품 재고가 남는 remnant stock을 별도 비용으로 고려해야 한다고 보였다. 이는 FCFS가 모든 상황에서 최선이라는 뜻이 아니라, 비용 함수·리뷰 주기·배분 정책이 달라지면 비교 기준도 달라진다는 뜻이다. https://doi.org/10.1002/nav.21620

## 3. 반대 증거의 수치와 전이 가능 범위

| 연구·방법 | 보고된 수치 또는 결과 | 연구 조건 | 우리 케이스로 옮길 수 없는 이유 |
|---|---|---|---|
| de Vries et al. (2014), SNR | 현장 1,000 주문행당 0-pick 13.8 → 2.9. 시뮬레이션 wave당 SNR 12.56, OQBR 9.29, OBR 9.61, Random 53.59 | 화장품 창고 forward-picking, 단기 wave 수요, SKU 보충 | 0-pick은 line-stop tick이 아님. BOM 동시 가용성·트럭 운송·공장별 정지 비용을 측정하지 않음. 시뮬레이션 수치는 저자들이 일반 정량 결론으로 사용하지 말라고 경고 |
| Neale & Willems (2015), forward coverage target | 사례에서 평균 서비스 수준 약 10%p 하락 | 계절 수요 전환, forward-coverage 목표, 리드타임·수요 불확실성 | 재고 목표 정책의 결과이며 트럭 SCF의 직접 비교는 아님. 단, 평균 coverage가 시간에 따른 수요 구조 변화를 숨길 수 있음을 보여줌 |
| Prak et al. (2017), forecast-based safety stock | 전통적 분산 계산이 안전재고를 최대 30% 낮게, 서비스 수준을 최대 10%p 낮게 산정 | 일정 리드타임, stationary i.i.d. 수요 주변에서 평균·분산 추정 오차 고려 | 단순 coverage가 수요 예측의 불확실성을 무시하면 위험을 과소평가할 수 있음. 수치는 이 논문의 조건에 한정 |
| Babai et al. (2022), lead-time variance | 양의 수요 자기상관과 stochastic lead time에서 단순 분산 합산 방식이 부정확; 높은 음의 자기상관에서는 순위가 달라지는 예외 | 수요 자기상관·확률적 리드타임을 바꾼 수치 분석 | SCF 직접 비교가 아니며, 품목별 리드타임 수요분산 추정의 취약성 근거 |
| Hasni et al. (2019), intermittent forecast 복제·확장 | 7,000 SKU 자료. 높은 간헐성과 짧은 리드타임에서는 SBA가 VZ bootstrap보다 우수 | 간헐 수요 예측 방법의 확장 실험 | RC의 분모를 만드는 forecast 선택이 데이터 패턴에 따라 뒤집힘. SCF 자체의 독립 복제는 아님 |
| Fager et al. (2021), 키트 품질 | 한 부문에서 백만 개 부품당 22건 오류 보고. 다른 사례는 기록이 불완전하고 부품 부족이 여러 키트에 전파 | 자동차 공장 세 사례, 사례별 기록 수준 차이 | 키트 오류율이지 stop-tick 확률이 아님. 22ppm을 전체 공장·산업의 상수로 쓰면 안 됨 |
| ElHafsi et al. (2020), ATO 배분 휴리스틱 | 5부품·6제품에서 평균 비용 gap 4% 미만, 두 특수 구조의 9부품·10제품 실험에서 평균 gap 9% 이내 | 일반 제품 구조 ATO, 분해 휴리스틱과 수치 실험 | SCF/KCF 성능 수치가 아님. 보완재·공통부품 배분의 계산 난도를 보여줌 |
| Porsche Consulting (2016), Reichweite 기반 Taktanzeiger | Schaeffler 사례에서 사용점 재고가 몇 시간 수준, 약 5시간 공급 간격, 재고 절반 미만 등 개선 패키지 결과 | 공장 내부 동적 공급, line-back·슈퍼마켓·경로 주기 개선 | SCF만의 효과를 분리하지 못함. 공급 주기 조정과 개별 SKU 운송 순위는 다른 결정 |
| Schmid et al. (2024), 통합 line feeding·layout | line balancing·feeding·facility sizing을 통합한 경우 비용 최대 20% 개선을 보고 | 자동차 OEM의 실데이터와 재설계 데이터, 시설·공급 전략 공동 설계 | 정지 비용이나 SCF/KCF를 직접 비교한 값이 아님. 공급 방식의 효과가 layout·공간·시설 결정과 상호작용함을 보여줌 |

### 3.1 확립된 사실과 논쟁·미확인 사항

**확립된 사실(각 연구 범위 내)**

- 재고/단기 수요 비율을 사용하는 SNR은 한 창고 현장에서 0-pick을 낮췄다. https://doi.org/10.1016/j.ejor.2013.12.045
- forward-coverage target은 비정상·계절 수요 전환에서 서비스 수준을 악화시킬 수 있다. https://doi.org/10.1111/poms.12283
- forecast parameter uncertainty와 lead-time demand variance를 무시하면 안전재고·서비스 수준이 과소 산정될 수 있다. https://doi.org/10.1016/j.ejor.2016.06.035 ; https://doi.org/10.1016/j.ejor.2021.04.017
- 자동차 현장에서는 order-independent와 order-dependent 부품 공급 전략이 함께 쓰이며, 하나의 공급 규칙만으로 모든 부품을 처리하지 않는다. https://doi.org/10.1080/21693277.2023.2200808
- 키트 준비 오류와 부품 부족은 실제 사례에서 발생하며, 공통 부족이 여러 키트에 영향을 줄 수 있다. https://doi.org/10.1080/00207543.2020.1785035

**논쟁 중이거나 이 프로젝트에 대해 미확인**

- SCF가 KCF보다 자동차 조립 라인 정지 tick을 더 줄이는지: not found.
- KCF가 SCF보다 자동차 조립 라인 정지 tick을 더 줄이는지: not found.
- 두 정책의 독립적인 자동차 현장 replication: not found.
- 키트 오류율 22ppm을 이 프로젝트의 공장·공급업체에 적용할 수 있는지: not found.
- Reichweite를 최단 순으로 정렬하는 것이 트럭 운송비·정지 비용·OTIF를 동시에 개선하는지: not found.
- 현재 공개 자료에서 8.6일 horizon·30초 tick·복수 공장·복수 트럭·운전 휴식 규칙을 함께 포함한 공개 benchmark: not found.

## 4. 알려진 오용과 숨은 가정

### 4.1 SCF 쪽

1. **평균 소비율을 미래 수요로 간주**: 생산 오더가 바뀌거나 변형 제품 믹스가 바뀌면 과거 평균은 다음 배치의 소비를 설명하지 못한다. Neale & Willems의 landslide effect가 coverage 목표의 이 문제를 보여준다. https://doi.org/10.1111/poms.12283

2. **품목별 stockout과 라인 정지를 동일시**: 한 품목의 coverage가 낮아도 당장 예정된 오더가 그 품목을 쓰지 않으면 stop이 발생하지 않을 수 있다. 반대로 coverage가 높은 품목도 임박한 특정 오더의 마지막 누락 부품일 수 있다. 실제 stop은 BOM 전체의 동시 가용성으로 결정된다.

3. **예정 입고를 무시하거나 실제 미래 입고를 누출**: 예정 ETA를 무시하면 불필요한 긴급 운송을 유발할 수 있고, 미래의 실제 ETA를 정책 입력에 넣으면 정보 누출이다. 계획 ETA의 오차 분포를 따로 평가해야 한다.

4. **재고의 사용 가능성을 과대평가**: 예약, 품질 보류, 손상, 이미 다른 오더에 배정된 수량을 on-hand에 포함하면 coverage가 부풀려진다.

5. **간헐 수요를 단일 평균으로 축약**: 0 수요가 길게 이어지다가 한 번의 대량 오더가 들어오는 품목은 평균 coverage가 가까운 미래 위험을 감춘다. Hasni et al.의 7,000 SKU 연구는 예측법의 우위가 간헐성·리드타임 조건에 따라 바뀜을 보였다. https://doi.org/10.1016/j.ijpe.2018.03.001

### 4.2 KCF 쪽

1. **완성 키트 수를 정지 감소로 오인**: 완성 키트가 많아져도 그 오더가 아직 release되지 않았거나 라인이 다른 작업 중이면 현재 정지 tick은 줄지 않는다. due tick·release tick·라인 가용 시각이 필요하다.

2. **공유 부품을 여러 오더에 중복 배정**: 같은 공통 부품 수량을 각 오더의 K_j 계산에 모두 포함하면 가상 키트 수가 실제보다 커진다. 실제 배분 문제는 모든 오더가 같은 재고를 경쟁하는 제약 문제다. https://doi.org/10.1016/j.ejor.2020.03.016

3. **탐욕적 1단계 완성 점수의 교착**: 각 후보 운송이 개별적으로는 키트를 완성하지 못하지만 두 운송을 함께 수행하면 키트가 완성되는 상황에서, 단일 행동의 ΔK가 모두 0이면 단순 greedy KCF는 첫 번째 부분 보충을 선택하지 못할 수 있다. 이는 문헌의 실측 결과가 아니라 점수 정의에서 발생하는 구조적 반례다. 후보 행동을 트럭 1대의 적재·경로 전체로 평가하거나 여러 의사결정 단계의 조합을 고려해야 한다.

4. **수량보다 키트 개수만 세기**: 1개짜리 저우선순위 오더를 완성하는 행동과 다수의 긴급 오더를 준비시키는 행동을 동일하게 취급할 수 있다. Huang (2014)은 제품별 서비스 우선순위가 ATO 배분 결과를 바꿀 수 있음을 보였다. https://doi.org/10.1007/s10479-014-1629-z

5. **물리적 키트 오류를 무시**: 재고 합계가 충분해도 피킹 누락·오품·품질 보류·운송 중 손상으로 실제 키트가 불완전할 수 있다. Fager et al.은 공통 부품 부족이 같은 batch의 여러 키트에 영향을 줄 수 있다고 보고했다. https://doi.org/10.1080/00207543.2020.1785035

6. **in-plant kitting을 supplier inbound에 그대로 전이**: Hanson (2012)의 연구 범위는 공장 내부 자재 공급이다. Fedtke & Boysen (2023)은 충분한 재고가 항상 있다고 가정한다. 이들 결과를 공급업체에서 공장까지의 트럭 우선순위에 직접 적용하면 운송 리드타임과 공급 장애가 빠진다. https://publications.lib.chalmers.se/records/fulltext/155418.pdf ; https://doi.org/10.1007/s00291-022-00680-z

### 4.3 두 방법 모두에서 발생하는 오용

- 0-pick, kit error, worker walking distance, inventory fill rate, line-stop ticks를 같은 성과 지표로 취급하지 않는다.
- 키트 완성률만 좋아지고 실제 정지 tick이 줄지 않으면 KCF의 점수는 대리 지표에 불과하다.
- coverage가 개선되어도 실제 정지 비용이 줄지 않으면 SCF의 점수는 대리 지표에 불과하다.
- 모든 부품을 같은 정책으로 취급하지 않는다. line-stock/JIT 보충과 order-dependent JIS/kitting은 입력 정보·운송 단위·오더 의존성이 다르다. https://doi.org/10.1080/21693277.2023.2200808
- 한 정책의 효과를 비용 전체로 판단하면서 정지 비용, tardiness, 트럭 비용, 재고 비용을 합산하면 어떤 항목이 좋아지고 나빠졌는지 감춰질 수 있다. 각 항목을 별도로 보고 총비용과 OTIF는 최종 제약으로 함께 판정한다.

## 5. 공개 데이터·벤치마크·오픈소스와 접근 조건

| 자원 | 공개 범위·접근 조건 | 이 질문에 쓸 수 있는 범위 | 사용할 때의 제한 |
|---|---|---|---|
| de Vries et al. (2012) working paper / 2014 EJOR | 기관 저장소에서 PDF 공개: https://repub.eur.nl/pub/31014/ ; 저널 DOI: https://doi.org/10.1016/j.ejor.2013.12.045 | SNR, OBR, OQBR의 수식·시뮬레이션 조건·창고 현장 결과 재현 | 원시 주문행 데이터·완전한 실행 코드·seed는 not found. 공개 PDF의 재사용 라이선스는 not found |
| Fager et al. (2021) | 논문 공개 PDF/DOI: https://doi.org/10.1080/00207543.2020.1785035 ; CC BY-NC-ND 4.0 조건 | 자동차 공장의 키트 오류 유형과 기록 품질 확인 | 원시 오류 로그·공개 데이터셋은 not found. 22ppm은 한 사례 부문 값 |
| Hanson (2012) 박사학위 논문 | 공개 PDF: https://publications.lib.chalmers.se/records/fulltext/155418.pdf | 공장 내부 kitting과 continuous supply의 맥락별 trade-off | 외부 공급업체 inbound 제외. 원시 event data와 실행 코드는 not found. PDF의 별도 재사용 라이선스는 not found |
| Ostermeier, Jaehnert & Deuse (2023) | 오픈 액세스, CC BY-NC 4.0: https://doi.org/10.1080/21693277.2023.2200808 ; 저장소 PDF: https://opus.lib.uts.edu.au/bitstream/10453/173020/2/Joint%20modelling%20of%20the%20order-dependent%20parts%20supply%20strategies%20sequencing%20%20kitting%20and%20batch%20supply%20for%20assembly%20lines%20%20insights%20from%20industrial%20pract.pdf | 자동차 산업의 order-dependent/order-independent 공급 전략과 part-request 처리 흐름 | BMW 시스템의 정확한 소스 코드·원시 데이터는 공개되지 않음 |
| Schmid, Montreuil & Limère (2024) 및 Mendeley 데이터 | 논문 DOI: https://doi.org/10.1016/j.ijpe.2024.109354 ; 자동차 OEM precedence graph 데이터: https://data.mendeley.com/datasets/tsp5gfd559/1 ; 데이터 라이선스 CC BY 4.0 | 생산 순서·작업 선후관계의 입력 데이터, line feeding과 layout의 상호작용을 실험할 때 보조 자료 | precedence graph는 BOM 재고·트럭 ETA·공급업체 장애·line-stop 로그가 아님 |
| Simulatte | https://github.com/dmezzogori/simulatte ; MIT License: https://github.com/dmezzogori/simulatte/blob/main/LICENSE | SimPy 기반 DES, SKU 재고·reorder-point 정책·AGV/창고 실험의 참고 코드. Runner의 다중 seed 기능을 테스트 harness에 참고 가능 | 현재 코드에 자동차 BOM 기반 KCF, order-complementarity, supplier-to-plant 트럭, line-stop ledger가 구현됐다는 증거는 not found. 저장소의 release-policy 예제는 정책별 단일 seed 실행을 보여주므로 통계 검증으로 복사하면 안 됨: https://github.com/dmezzogori/simulatte/blob/main/examples/comparing_release_policies.py |
| 자동차 OEM precedence graph 데이터 | https://data.mendeley.com/datasets/tsp5gfd559/1 ; CC BY 4.0 | 생산 작업 순서·선후관계의 held-out 입력 | BOM 수량, SKU 재고, 공급 리드타임, truck routing, 키트 품질, stop ticks는 포함하지 않음 |

**직접 필요한 데이터·코드의 상태**

- SCF 대 KCF 자동차 inbound head-to-head 원시 데이터: not found.
- 공개 자동차 공장의 BOM + 작업오더 release/due + SKU별 재고 + truck ETA + line-stop tick을 연결한 데이터셋: not found.
- SCF를 자동차 inbound truck priority로 구현한 공개 코드: not found.
- KCF를 공유 BOM·복수 공장·트럭 경로까지 포함해 구현한 공개 코드: not found.
- de Vries SNR 전체 원시 데이터·재현 코드: not found.
- 공개된 자동차 키트 오류 원시 로그: not found.

따라서 공개 자료는 알고리즘을 그대로 실행하는 benchmark라기보다, 수식·가정·오류 유형을 확인하고 우리 시뮬레이터의 테스트 조건을 설계하는 용도다.

## 6. 우리 시뮬레이터에서 반증 가능한 재현 실험

기존 일반 조사 파일의 정책 비교 틀을 반복하지 않고, 이번 반대 증거에서 드러난 **비정상 수요·ETA 불확실성·공유 BOM·키트 품질**을 독립적으로 검증하는 held-out 실험을 제안한다.

### 6.1 실험군

동일한 초기 재고, 작업오더, 트럭, 경로, 운전·휴식 제약, 외생 이벤트 스트림을 사용한다.

- **B0 — 현재 정책**: 현재 master의 기본 dispatch/replenishment 정책. 기준선.
- **B1 — Static SCF**: 현재 사용 가능한 재고 / 과거 평균 소비율. 최단 coverage 순으로 후보 품목을 선택한다.
- **B2 — Wave/Order SNR**: 다음 확정 생산 오더·계획 구간의 알려진 부품 수요를 분모로 사용한다. de Vries SNR과 유사한 단기 수요 대조군이다. 평균 소비율 자체의 문제와 단기 오더 수요의 효과를 분리한다.
- **B3 — Virtual KCF**: 생성된 생산 오더의 BOM별 가용 수량을 계산하고, 공유 부품은 오더 전체에서 한 번만 배정한다. 후보 운송의 도착 예상 시각까지 실제로 완성 가능한 오더 수량을 우선한다. 동점은 release tick, due tick 순으로 푼다.
- **B4 — KCF with quality/ETA stress**: B3와 같은 우선순위지만, 입고 지연·품질 보류·키트 누락 사건을 별도 상태로 반영한다. B3와 B4 차이는 물리적 공급 품질을 무시했을 때의 과대평가를 드러낸다.

B1과 B3만 비교하면 coverage 분모의 예측 오류와 키트 완성도의 효과가 뒤섞일 수 있다. B2를 두는 이유는 단기 오더 수요를 반영한 coverage 유사 규칙이 얼마나 개선되는지 분리하기 위해서다.

### 6.2 의사결정 입력 고정

각 정책은 dispatch tick에서 실제로 관측 가능한 정보만 받는다. 예정 ETA는 계획값 또는 그 시점까지 알려진 ETA 분포를 사용하고, 미래 실제 도착 시각은 숨긴다. 생산 오더가 아직 생성되지 않았다면 그 오더의 정확한 BOM을 미리 알려주지 않는다. 오더가 생성된 후에는 BOM·수량·release/due를 제공하되, 실제 생산 순서가 바뀔 수 있는 경우 계획 순서의 불확실성을 보존한다.

프로젝트의 현재 stock model은 (plant,item) 수량만 보유하므로 B3는 물리적 kit ID를 가진 키트가 아니라 오더별 가상 할당을 사용한다. B4에서 실제 키트 오류를 평가하려면 최소한 kit/order ID, component ID, 요구 수량, 피킹 수량, 품질 상태, 출고·도착 tick, 누락·오품·대체·전용 이벤트를 별도로 계측해야 한다.

### 6.3 Held-out 케이스

정책 가중치·threshold·tie-break를 조정하는 데 사용하지 않은 **완전한 board 또는 제품/BOM family 하나**를 held-out으로 봉인한다. 예를 들어 학습·튜닝에 쓰지 않은 BMW Spartanburg board 또는 다른 board의 미사용 mixed-model family를 선택한다. 이 선택은 보드가 실제로 가진 데이터와 구조에 따라 고정하며, 결과를 본 뒤 바꾸지 않는다.

held-out 케이스는 다음 특성을 모두 갖게 한다.

1. 서로 다른 두 제품 변형이 공통 부품 하나 이상을 공유하고, 변형별 전용 부품도 갖는다.
2. 한 교대 또는 계획 구간 경계에서 제품 믹스가 바뀌어 과거 평균 소비율과 다음 구간 수요가 달라진다.
3. 공급업체·경로별 ETA 변동이 존재한다. 계획 ETA와 실제 ETA를 구분하고 실제 지연은 결과 산출에만 쓴다.
4. 하나의 입고 또는 키트 준비에 품질 보류/누락 사건을 주입한다. 이 사건은 사전 등록된 tick과 부품에 적용하고 모든 정책에 동일하게 적용한다.
5. 적어도 한 작업 오더는 여러 보완 부품 중 하나가 마지막으로 도착해야만 시작할 수 있도록 한다. 이 조건으로 부품 하나의 재고 부족과 실제 kit-ready 시각을 분리한다.

이 holdout은 SCF가 잘 작동하는 안정적인 단일 SKU 사례를 다시 학습시키는 시험이 아니다. 계절성·제품 믹스 전환·ETA 불확실성·공통 부품·키트 오류가 동시에 나타날 때 규칙의 순위가 유지되는지 확인하는 반증 케이스다.

### 6.4 1차·2차 결과

**1차 결과**

- plant별 line-stop ticks
- 프로젝트 장부의 line-stoppage cost
- stop episode 수와 평균·최대 지속시간

**2차 결과**

- OTIF, 마감 전 완료 작업오더 수
- tardiness cost, 총비용
- 트럭 운행·연료·감가·대기 비용
- 재고 보유 비용과 운송 후 남은 부분 키트/공통 부품 수량
- 키트 누락·오품·품질 보류·부품 전용 횟수
- stop tick마다 누락된 BOM 품목 집합

한 tick에 여러 품목이 부족하더라도 plant stop tick은 한 번만 센다. 0-pick과 키트 오류는 보조 진단 지표로만 둔다. 이 값들이 line-stop tick을 대신하지 않는다.

### 6.5 paired 비교와 판정

seed별로 정책 간 차이를 계산한다. 예를 들어

\[
d_s=C_{stop}(B1,s)-C_{stop}(B3,s)
\]

라고 두면 \(d_s>0\)일 때 해당 seed에서 KCF(B3)의 정지 비용이 SCF(B1)보다 낮다. 평균 paired 차이와 95% 신뢰구간을 보고한다. 차이 분포가 심하게 비대칭이면 seed pair 단위 bootstrap을 사용한다. 외생 교통·고장·수요 이벤트는 seed만 같게 두는 것으로 끝내지 말고, 이벤트별로 사전 생성하거나 entity/time key 기반 난수 스트림을 사용해 정책 분기 때문에 난수 소비 순서가 바뀌는 문제를 막는다.

실험 전에 실질적으로 의미 있는 정지 비용 차이 \(\delta_{stop}\), 총비용 허용 범위, OTIF 허용 마진을 기존 judging contract에서 고정한다. 이 보고서가 임의의 성과 임계값을 새로 만들지는 않는다.

**KCF 우위 주장을 지지하는 조건**

- held-out에서 \(C_{stop}(SCF)-C_{stop}(KCF)\)의 95% CI 하한이 사전 등록된 \(\delta_{stop}\)보다 크다.
- KCF의 총비용과 OTIF가 기존 판정 계약을 위반하지 않는다.
- 이 효과가 키트 오류·ETA 변동을 포함한 B4에서도 유지된다.

**KCF 우위 주장을 무효화하는 결과**

- held-out에서 95% CI 상한이 0 이하이면 SCF가 KCF보다 정지 비용 면에서 같거나 우수하다는 반대 증거다.
- CI가 0을 포함하거나 \(\delta_{stop}\)보다 작으면 KCF 우위는 입증되지 않은 것으로 판정한다.
- KCF가 키트 완성 수만 높이고 line-stop ticks를 줄이지 못하면 KCF 점수는 목적함수의 대리 지표로 무효화한다.
- KCF가 정지 비용을 줄이지만 트럭 비용·재고 비용을 포함한 총비용이나 OTIF 판정 계약을 위반하면 운영 정책으로 채택하지 않는다.
- KCF가 완벽한 ETA·오류 없는 키트 조건에서만 이기고 B4에서 우위가 사라지면, 결론을 ‘완벽한 내부 공급 조건에서만 유효’로 축소한다.

**SCF 우위 주장을 무효화하는 결과**

- held-out에서 KCF의 정지 비용이 사전 등록된 실질 차이 이상으로 낮고 paired CI가 0을 넘으면 SCF의 보편적 우위는 반증된다.
- Static SCF(B1)는 실패하지만 Order-SNR(B2)가 성공한다면, 문제는 ‘coverage 우선’ 자체보다 평균 소비율 분모일 수 있다.
- B1과 B2 모두 실패하고 KCF가 성공한다면, 보완재의 동시 가용성과 오더 시점이 핵심인 구조다.
- B1이 안정 수요 조건에서는 이기고 믹스 전환·ETA 변동 조건에서는 지면, 단일 정책이 아니라 공급 흐름/품목군별 조건부 정책이 필요하다.

### 6.6 작은 정확성 단위시험

공통 부품 중복 배정을 잡는 작은 결정론적 테스트를 별도로 둔다. 제품 P1은 A+C, P2는 B+C를 필요로 하고, 현재 재고가 A=1, B=1, C=1이라고 하자. 독립적인 오더별 K_j 계산은 P1과 P2가 모두 1개 완성 가능하다고 잘못 표시할 수 있다. 전체 배분 제약을 적용하면 C가 한 개뿐이므로 두 오더를 동시에 완성할 수 없다. 이 테스트에서 KCF가 같은 C를 두 오더에 중복 배정하면 정책 비교 전에 구현을 실패 처리한다.

## 7. 최종 판정

- 공개 문헌은 SCF가 단일 SKU·단기 wave 수요의 보충 우선순위에서 유효할 수 있음을 보여준다. 하지만 그것을 자동차의 보완재 BOM과 트럭 운송이 포함된 line-stop cost로 직접 일반화할 수 없다.
- 공개 문헌은 KCF/키팅이 order-dependent 공급에서 유용할 수 있음을 보여주지만, 키트 품질 오류·공통 부품 배분·물리적 준비·운송 리드타임을 제외한 연구가 많다. 키트 준비 성과나 피커 이동거리 개선을 line-stop 개선으로 해석하면 안 된다.
- 따라서 “최단 Reichweite가 정지를 줄인다”와 “완성 키트 우선이 정지를 줄인다”는 두 명제 모두 현재는 프로젝트에서 검증해야 할 가설이다. 직접 비교 근거와 독립 복제는 not found.
- 실무적으로는 line-stock/JIT처럼 SKU 보충이 자연스러운 공급 흐름과, JIS/kitting처럼 생산 오더에 의존하는 공급 흐름을 먼저 구분하고, 같은 흐름 안에서만 SCF·SNR·KCF를 비교하는 편이 타당하다.

## 8. 참고문헌과 원문 URL

1. de Vries, H., Carrasco-Gallego, R., Farenhorst-Yuan, T., & Dekker, R. (2014). “Prioritizing replenishments of the piece picking area.” *European Journal of Operational Research*, 236(1), 126–134. https://doi.org/10.1016/j.ejor.2013.12.045  
   공개 working paper: https://repub.eur.nl/pub/31014/

2. Neale, J. J., & Willems, S. P. (2015). “The Failure of Practical Intuition: How Forward-Coverage Inventory Targets Cause the Landslide Effect.” *Production and Operations Management*, 24(4), 535–546. https://doi.org/10.1111/poms.12283

3. Prak, D., Teunter, R., & Syntetos, A. A. (2017). “On the calculation of safety stocks when demand is forecasted.” *European Journal of Operational Research*, 256(2), 454–461. https://doi.org/10.1016/j.ejor.2016.06.035  
   공개 accepted manuscript: https://orca.cardiff.ac.uk/id/eprint/92130/

4. Babai, M. Z., Dai, Y., Li, Q., Syntetos, A. A., & Wang, X. (2022). “Forecasting of lead-time demand variance: Implications for safety stock calculations.” *European Journal of Operational Research*, 296(3), 846–861. https://doi.org/10.1016/j.ejor.2021.04.017

5. Zhou, C., & Viswanathan, S. (2011). “Comparison of a new bootstrapping method with parametric approaches for safety stock determination in service parts inventory systems.” *International Journal of Production Economics*, 133(1), 481–485. https://doi.org/10.1016/j.ijpe.2010.12.020

6. Hasni, M., Babai, M. Z., Aguir, M. S., & Jemai, Z. (2019). “An investigation on bootstrapping forecasting methods for intermittent demands.” *International Journal of Production Economics*, 209, 20–29. https://doi.org/10.1016/j.ijpe.2018.03.001

7. Gonçalves, J. N. C., Carvalho, M. S., & Cortez, P. (2020). “Operations research models and methods for safety stock determination: A review.” *Operations Research Perspectives*, 7, 100164. https://doi.org/10.1016/j.orp.2020.100164

8. Ostermeier, F. F., Jaehnert, J., & Deuse, J. (2023). “Joint modelling of the order-dependent parts supply strategies sequencing, kitting and batch supply for assembly lines: insights from industrial practice.” *Production & Manufacturing Research*, 11(1), Article 2200808. https://doi.org/10.1080/21693277.2023.2200808  
   공개 저장소 PDF: https://opus.lib.uts.edu.au/bitstream/10453/173020/2/Joint%20modelling%20of%20the%20order-dependent%20parts%20supply%20strategies%20sequencing%20%20kitting%20and%20batch%20supply%20for%20assembly%20lines%20%20insights%20from%20industrial%20pract.pdf

9. Hanson, R. (2012). “In-plant materials supply: Supporting the choice between kitting and continuous supply.” PhD thesis, Chalmers University of Technology. https://publications.lib.chalmers.se/records/fulltext/155418.pdf

10. Fager, P., Johansson, M. I., & Medbo, L. (2021). “Links between kit quality and kit preparation design.” *International Journal of Production Research*, 59(18), 5525–5539. https://doi.org/10.1080/00207543.2020.1785035

11. Caputo, A. C., Pelagagge, P. M., & Salini, P. (2017). “Modelling human errors and quality issues in kitting processes for assembly lines feeding.” *Computers & Industrial Engineering*, 111, 492–506. https://doi.org/10.1016/j.cie.2017.04.004

12. Fedtke, S., & Boysen, N. (2023). “In-line kitting for part feeding of assembly lines: workload balancing and storage assignment to reduce the workers’ walking effort.” *OR Spectrum*, 45, 923–952. https://doi.org/10.1007/s00291-022-00680-z

13. ElHafsi, M., Fang, J., & Hamouda, E. (2020). “A novel decomposition-based method for solving general-product structure assemble-to-order systems.” *European Journal of Operational Research*, 286(1), 233–249. https://doi.org/10.1016/j.ejor.2020.03.016

14. Huang, K. (2014). “Benchmarking non-first-come-first-served component allocation in an assemble-to-order system.” *Annals of Operations Research*, 223(1), 217–237. https://doi.org/10.1007/s10479-014-1629-z

15. Huang, K., & de Kok, A. G. (2015). “Optimal FCFS allocation rules for periodic-review assemble-to-order systems.” *Naval Research Logistics*, 62(2), 158–169. https://doi.org/10.1002/nav.21620

16. Graf, F., & Baller, R. (2016). Porsche Consulting practice case on dynamic material supply in component manufacturing, *Logistik für Unternehmen*, 1–2/2016. Online case article: https://newsroom.porsche.com/de/unternehmen/porsche-consulting/porsche-consulting-logistikprozesse-verbessern-12243.html

17. Schmid, J., Montreuil, B., & Limère, V. (2024). “Modeling and solving integrated assembly line balancing, assembly line feeding, and facility sizing problems.” *International Journal of Production Economics*, 277, 109354. https://doi.org/10.1016/j.ijpe.2024.109354

18. Schmid et al. (2024). “Generated assembly line balancing precedence graphs from automotive OEM.” *Mendeley Data*. CC BY 4.0. https://data.mendeley.com/datasets/tsp5gfd559/1

19. dmezzogori. (2026). “Simulatte.” Open-source discrete-event simulation framework, MIT License. Repository: https://github.com/dmezzogori/simulatte ; license: https://github.com/dmezzogori/simulatte/blob/main/LICENSE ; release-policy example: https://github.com/dmezzogori/simulatte/blob/main/examples/comparing_release_policies.py

## 9. 우리 케이스에 바뀌는 점 → 근거

| 우리 케이스에 대한 권고 | 왜 바꾸는가 | 근거 URL |
|---|---|---|
| 모든 SKU에 SCF를 일괄 적용하지 말고 line-stock/JIT와 order-dependent JIS/kitting을 구분 | 자동차 산업에서 공급 전략별로 부품 요청·운송·생산 오더 의존성이 다름 | https://doi.org/10.1080/21693277.2023.2200808 |
| 단순 \(I/\bar d\)를 확정적인 stockout 시각으로 취급하지 말고 시변 수요·ETA·예측 오차를 별도 검증 | 계절 전환, 예측 오차 상관, 확률적 리드타임이 coverage·안전재고 추정을 왜곡 | https://doi.org/10.1111/poms.12283 ; https://doi.org/10.1016/j.ejor.2016.06.035 ; https://doi.org/10.1016/j.ejor.2021.04.017 |
| SCF 대조군에 단기 order/wave 수요를 분모로 쓰는 SNR을 추가 | 단일 SKU 창고에서는 단기 수요 기반 보충 규칙이 실제 0-pick을 낮춘 사례가 있음. 다만 line-stop으로 일반화하지 않음 | https://doi.org/10.1016/j.ejor.2013.12.045 |
| KCF는 공유 부품을 전체 오더 사이에서 한 번만 배정하고 release/due·도착 시각을 반영 | 일반 제품 ATO는 동시 부품 가용성·공통 부품 배분·리드타임 차이 때문에 계산이 어려움 | https://doi.org/10.1016/j.ejor.2020.03.016 ; https://doi.org/10.1007/s10479-014-1629-z |
| 키트 오류·품질 보류·공통 원인 부족을 별도 상태로 계측 | 실제 키트 오류가 보고되며, 한 부품 부족이 여러 키트에 전파될 수 있음 | https://doi.org/10.1080/00207543.2020.1785035 ; https://doi.org/10.1016/j.cie.2017.04.004 |
| KCF의 ‘완성 키트 수’나 SNR의 ‘0-pick 수’를 1차 성과로 쓰지 말고 line-stop ticks/cost를 직접 채점 | 관련 연구의 종속변수는 창고 0-pick, 키트 오류, 피커 이동거리 등으로 서로 다름 | https://doi.org/10.1016/j.ejor.2013.12.045 ; https://doi.org/10.1007/s00291-022-00680-z |
| 미사용 board/BOM family에서 수요 믹스 전환·ETA 변동·키트 오류를 함께 주입해 paired holdout 실행 | 기존의 안정 수요·오류 없는 조건에서 얻은 순위가 실제 복합 조건에서도 유지되는지 반증해야 함 | https://doi.org/10.1111/poms.12283 ; https://doi.org/10.1080/00207543.2020.1785035 ; https://doi.org/10.1016/j.ijpe.2018.03.001 |
| 직접 비교 결과가 나오기 전까지 SCF와 KCF 중 하나를 보편 규칙으로 채택하지 않음 | 직접적인 자동차 inbound SCF 대 KCF line-stop 비교와 독립 복제는 not found | 직접 head-to-head: not found |
