---
id: Q103-webgpt-adjacent
question_id: Q103
domain: logistics
source: webgpt-adjacent
title: 이중 공급처의 리드타임과 주문 분할
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 속도가 다른 공급처 정책 없음
---
# Q103 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 단일 품목의 일반·긴급 공급 배분: 이웃 분야와 2021~2026년 연구가 바꾸는 판단

조사 기준일: 2026-11-29. 일반 채팅에서 공개 웹 검색과 GitHub 읽기를 수행했다. 기존 일반편 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q103/webgpt.md 를 master에서 읽었다(blob SHA 8d51eed222cd4f44077d21e0e8945fe8a63a01ce). 그 편의 고전 DIP/TBS 정의, 75/25 사례, Olist/BPI 자료 및 CRN 기본론은 반복하지 않고, 새 연구와 타 분야의 반례·방법·자료를 중심으로 검토한다. 범위는 단일 동등품목, 목적지 한 곳의 조달과 그 조달이 전체 판에 만드는 외부효과이다. 아래 수식 중 ‘제안’으로 표시된 것은 TAKT용 구성이지 원 논문의 정리나 실측치가 아니다. DOI는 원 논문, 공개 기관 페이지는 운영·자료의 출처이다. 일부 논문은 출판사 초록 또는 공개된 본문 발췌까지만 확인했으며, 원자료·코드 실행과 실제 TAKT 보드 실험은 수행하지 않았다.

## 0. 결론: 긴급 비율이 아니라 대응 가능한 시간·용량·정보를 구입하라

기존 일반편은 capacity-aware DIP를 주 후보, TBS를 단순 비교 대상으로 두었다. 이번 편의 결론은 그 우선순위를 **판의 비용 경계와 수요 변동의 종류에 따라 다시 검증해야 한다**는 것이다.

* 2023년 두 계층 연구는 구매자만의 비용과 공급사까지 포함한 비용에서 DIP/TBS 우열이 바뀔 수 있음을 수치적으로 보여 준다. 2025년 확장은 수요 급증과 급감의 방향, 네트워크 계층 수에 따라 선택이 달라짐을 보여 준다. 고정 비율보다 평상시 주문의 안정성, 수요 감소에 대응할 수 있는 가변성, 전체 네트워크 비용을 동시에 시험하라. https://doi.org/10.1007/s00291-023-00720-4 ; https://doi.org/10.1016/j.orp.2025.100333
* 병원 혈소판은 정기 보충과 짧은 중간주기 긴급구매를 별도 의사결정으로 운용한다. 전력 예비력은 사전에 용량을 확보하고 실제 발동은 나중에 하는 시장이다. Ford의 공급중단 연구는 공급사 사전 자격인증과 실제 가동에 필요한 지연을 명시한다. 즉 빠른 공급이란 주문 후 평균 시간이 짧은 것만이 아니라, 필요한 순간에 확보 가능한 자원이 존재하는 것이다. https://doi.org/10.2196/29978 ; https://doi.org/10.1111/poms.13662 ; https://www.neso.energy/industry-information/balancing-services/reserve-services/balancing-reserve ; https://doi.org/10.1080/00207543.2021.1975058
* 2022년 강건 rolling horizon, 2023년 신경 제어, 2026년 독립수요 모멘트 기반 분포강건 최적화는 서로 다른 데이터·계산량에서 쓸 수 있는 대안이다. 더 복잡한 방법이 반드시 더 좋다는 근거는 없다. https://www.sciencedirect.com/science/article/abs/pii/S1366554522000667 ; https://doi.org/10.1287/ijoc.2022.0136 ; https://doi.org/10.1287/opre.2024.1481
* 국제 보건 조달 공개 자료는 약속일과 실제 인도일을 분리하는 데 유용하다. 그러나 source별 일반/긴급 선택의 반사실, 미발주·미도착 수요, 긴급 가용 용량을 함께 갖춘 자동차 자료는 **not found**. 외부 데이터에서 직접 최적 배분율을 산출하거나 실제 정책 절감률을 주장하지 않는다. https://www.theglobalfund.org/en/sourcing-management/price-quality-reporting/ ; https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data

증거 수준: A = 공개된 원 논문에서 명시된 모형 결과 또는 공식 기관의 운영·스키마; B = 모형의 수치실험·회고적 분석·단일 기관 사례(실제 정책 실험 아님); C = 본 보고서의 전이 가설 및 설계 권고. A도 모형 가정 밖의 최적성이나 인과성을 보장하지 않는다.

## 1. 의사결정과 관측 단위를 타 분야처럼 다시 정의하기

### 1.1 공급망의 세 가지 빠름을 구분

| 문제의 실체 | 결정변수 | 관측 단위 | 전이 사례와 근거 |
|---|---|---|---|
| 동일 품목의 두 공급사 중 신규 발주 | q_r, q_e (개) | 품목×목적지×발주기회×공급사 | 두 계층 재고, Hamdouch et al. 2023, OR Spectrum, https://doi.org/10.1007/s00291-023-00720-4 |
| 동일 물리 공급사의 두 운송 서비스 또는 기존 주문의 가속 | 신규 q_r, q_e와 기존 PO/운송을 가속하는 a (개) | PO line×shipment×선택시점 | 운송과 재고의 통합 제어, Qian et al. 2022, Expert Systems with Applications, https://doi.org/10.1016/j.eswa.2022.117156 |
| 사전 확보된 백업 자원 활성화 | 예약 K, 발동 x (개/검토주기 또는 차량·틱) | 자원×예약창×발동시점 | 전력 BR와 Ford의 백업 금형/공급능력, https://www.neso.energy/industry-information/balancing-services/reserve-services/balancing-reserve ; https://doi.org/10.1080/00207543.2021.1975058 |

**TAKT 적용 정의(제안).** 정규·긴급의 표시는 주문/운송 결정 당시의 서비스 클래스이다. 사후에 빨리 도착했다고 긴급으로 분류하면 안 된다. 기존 regular 물량을 express로 가속할 때에는 regular outstanding을 a만큼 줄이고 해당 수량을 expedited outstanding으로 이전해야 한다. 신규 q_e와 중복 계수하지 않는다. 운송모드만 달라져도 upstream 제조가 끝나지 않았다면 실제 usable receipt가 빨라지지 않는다. 서로 다른 품목이나 미인증 대체품은 이 문제에서 제외한다.

의사결정 관측 단위는 (board, item, destination, epoch_id)이며, 가능한 조치별 공급사/서비스 클래스와 실제 선택 여부를 자식 행으로 기록한다. receipt 이벤트는 주문이 쪼개질 수 있으므로 (PO line, receipt event, source, qty)로 별도로 기록한다. 예약은 capacity_window_id로 별도 추적한다. 판 내부 재고에는 lot identity가 없는 조건이므로 receipt 이후 소비를 특정 source의 물리적 소비라고 주장하지 않는다. PO와 consignment의 분리 및 최종 인도 기록 사례: Global Fund, 2022 PQR Quick Guide, p.20 및 부분인도 FAQ, https://www.theglobalfund.org/media/5870/psm_pqr_quickguide_en.pdf

### 1.2 정보집합과 시간 순서

제안하는 정보집합은

$$
\mathcal F_t=\sigma(I_t,B_t,\mathcal P_t,\widehat D_{t:t+M},\widehat L_{s,t},K^{avail}_{s,t},Z_t,\text{released WO and due dates},\text{price quotes as-of }t).
$$

I_t는 사용가능 재고(개), B_t는 백오더/미충족 수량(개), P_t는 주문별 발주·약속·현재 위치·잔량·예상도착, D-hat은 t에서 얻은 수요예측(개/검토주기), L-hat은 조건부 잔여리드타임(틱), K^avail은 실제 여유용량, Z_t는 차/도크/운전시간/공급 상태이다. M은 전망 길이(검토주기). q_t와 K_t는 F_t-가측이어야 한다. 미래 실제 ETA, 최종 확정 운임, 미래 신규 작지와 고장을 읽지 않는다. 이미 공개된 작지와 납기 정보는 써도 된다. Ralfs & Kiesmüller(2022, OR Spectrum 44:1009–1044)의 선행수요정보와 유연한 운송 통합은 주문의 납기일을 알고 여유 예약운송능력이 있으면 납기 이전 운송을 허용하는 모형이다. https://doi.org/10.1007/s00291-022-00686-9

시계: 물리는 30초/틱, 발주와 예비용량 창은 별도. 한 검토주기가 Δ틱이면 모든 cost rate와 lead time을 같은 단위로 변환한다. Leipzig의 24,780틱은 프로젝트 정의상 약 8.6일이다. 문헌의 4 periods를 4틱=2분으로 가져오지 않는다. 모든 정책은 같은 실제 발주 기회에서 실행하고, 중간주기 긴급 기회를 추가하는 효과는 별도 실험 팔로 떼어 놓는다.

## 2. 이웃 OR: 구매자 최적과 네트워크 최적은 다르다

### 2.1 두 계층에서 주문 평활화의 가치 (2023)

Hamdouch, Boulaksil & Ghoudi (2023), “Dual sourcing inventory management with nonconsecutive lead times from a supply chain perspective: a numerical study,” OR Spectrum 45:1013–1041, https://doi.org/10.1007/s00291-023-00720-4 (공개 본문 https://link.springer.com/article/10.1007/s00291-023-00720-4).

이 연구의 새 관점은 구매자의 단일 재고점 대신 정규·긴급 공급사를 포함한 두 계층의 이익을 본 것이다. §4~5의 수치실험에서는 TBS가 유리해지는 리드타임 차이의 평균이 전체망 관점에서 3.84 검토기간이었다. 대표 그림의 전환점은 구매자만 볼 때 5기간, 전체망에서는 3기간이었다. UAE에 제조시설을 둔 51개 기업의 인터뷰에서 리드타임 차이는 평균 약 2주, 구매가격 차이는 평균 약 8%로 보고됐고, 논문의 period 환산으로 66%가 4기간 이상이었다. 조사 기업에 TBS를 실제 구현했다고 답한 관리자는 없었다. **따라서 이는 실측된 TBS 도입 절감액이 아니라 모형·인터뷰에 근거한 채택 가설**이다. (논문 Fig.1, Fig.6, §5~6.)

TAKT 전이: 조립 plant가 긴급 주문으로 자신의 결품을 피하는 데 성공해도 상류의 생산변경·대기·차량 재배치 때문에 다른 목적지의 비용이 증가할 수 있다. 우선 전체 판 장부를 그대로 읽고 별도 계측으로 supplier별 주문 변동을 계산한다. 다음은 본 보고서의 측정 정의이다.

$$
V_r=\frac{1}{n-1}\sum_{k=1}^n(q^r_k-\bar q^r)^2,\quad
BWR_r=\frac{\mathrm{Var}(q^r_k)}{\mathrm{Var}(D_k)}.
$$

q^r_k와 D_k는 동일 고정 시간창 k 내 수량(개/창), n은 창 수, V_r의 단위는 (개/창)^2, BWR은 무차원이며 분모가 0이면 not defined. 발주기회가 없었던 창도 0으로 넣어 주문 간격의 변동을 숨기지 않는다. 공급업체 실제 재계획 비용 자료가 없다면 V_r/BWR은 진단만 하고 장부에 임의 벌금을 더하지 않는다. 원 논문은 공급사 효과가 중요함을 보여 주지 이 특정 측정식의 최적성을 증명하지 않는다.

### 2.2 충격의 방향과 망 깊이 (2025)

Hamdan, Boulaksil, Ghoudi & Hamdouch (2025), “Simplicity or flexibility? Dual sourcing in multi-echelon systems under disruption,” Operations Research Perspectives 14:100333, https://doi.org/10.1016/j.orp.2025.100333 ; https://www.sciencedirect.com/science/article/pii/S2214716025000090 .

단일 품목, 여러 계층, 백오더, 정규·긴급 보충, 비정상 수요를 수치실험한 연구이다. 공개 본문/초록의 보고에 따르면 짧은 망의 급격한 수요 하락에서는 DIP, 수요 급증에서는 TBS가 유리한 경우가 나타났다. upstream 공급 의존도도 정책·변동성에 따라 달라졌다. 수치 원자료는 합리적인 요청 시 저자에게서 얻을 수 있다고 표시된다. 효과 크기나 원시 주문 로그 공개 다운로드는 이번 조사에서 not found. 모든 disruption에 한 가지 정책이 우월하다는 정리가 아니다.

TAKT 전이: training에서는 정상, 수요 증가, 수요 감소를 분리하고, 공급중단과 수요급증을 같은 shock로 취급하지 않는다. 정규 발주 고정형이 수요가 꺾인 후 불필요한 pipeline을 만들면 비용이 커질 수 있다. 반대로 모든 시점에 정규·긴급을 재배분하면 상류 계획의 불안정성이 커질 수 있다. 수요 급증 대 급감 및 upstream 깊이별 결과를 함께 보고한다. 실제 자동차망의 전환 임계치, 적정 증감폭, 8.6일 판에서의 효과: not found.

### 2.3 조립 BOM과 납기 정보

Dadaneh, Moradi & Alizadeh(2023), International Journal of Production Economics 265:109012, 구매·생산·재고를 함께 고려하는 강건 계획 모형, https://doi.org/10.1016/j.ijpe.2023.109012 . Ralfs & Kiesmüller(2022), OR Spectrum 44:1009–1044, 선행수요정보와 예약된 운송 여유를 활용하는 배송통합, https://doi.org/10.1007/s00291-022-00686-9 . 두 연구에서 전이할 핵심은 부품 구매/운송과 생산 요구를 독립으로 보지 않는 구조이며, 이 논문들의 목적함수·도착 규칙이 TAKT와 같다는 뜻은 아니다.

TAKT용 보완(제안): 배치에 품목 i가 a_i개 필요하면, 현재 다른 부품이 충분하고 line free이며 해당 품목만 부족한 경우에만 이 수량의 즉시 배치 가용성 가치가 발생한다. 가능한 배치 수 상한은

$$
m_t=\min_i\lfloor I_{i,t}/a_i\rfloor .
$$

이는 물질수지의 산술적 상한이다. 조립 예정시간, 다른 부품 ETA, line 상태까지 포함한 simulation rollout 없이 개별 SKU shortage penalty를 전체 라인 정지 절감과 등치하지 않는다. 다른 품목이 동시에 부족한 사례에서 단일 SKU 긴급 조달이 효과가 없을 수 있음을 보드에서 검증한다.

## 3. 제어 분야: 다시 푸는 계획, 확률적 잔여시간, 용량

### 3.1 Rolling horizon / economic MPC

Xiong, Li, Yang & Shen (2022), “Data-driven robust dual-sourcing inventory management under purchase price and demand uncertainties,” Transportation Research Part E 160:102671, https://www.sciencedirect.com/science/article/abs/pii/S1366554522000667 . 데이터 기반 uncertainty set과 rolling horizon을 사용하며, 초록/하이라이트는 더 긴 계획수평이 오히려 불리한 경우를 보고한다. Qian, Guo, Sun & Wang (2022), “Integrated inventory and transportation management with stochastic demands: A scenario-based economic model predictive control approach,” Expert Systems with Applications 202:117156, https://doi.org/10.1016/j.eswa.2022.117156 . 수요 시나리오를 활용해 재고와 운송을 같이 최적화한다. 양 논문의 세부 파라미터 및 제약의 정확한 형태는 공개 확인 범위에서 not found; 다음은 이 아이디어의 TAKT용 축약식이다.

의사결정에서 순재고 상태를 X=I-B(개)로 단순화한다. 시나리오 ω의 물질수지와 도착은

$$
X_{k+1}^{\omega}=X_k^\omega+R_{r,k}^\omega+R_{e,k}^\omega-D_k^\omega ,
$$

$$
R_{s,k}^\omega=R_{s,k}^{old,\omega}+\sum_{j=t}^{k} q_{s,j}^\omega \mathbf 1\{j+L_{s,j}^\omega=k\}.
$$

R과 q는 개, D는 기간 수요 개, L은 정수 검토기간(또는 모든 항을 틱으로 통일), s∈{r,e}. 위 식은 주문 하나가 통째로 입고하는 축약 표현이다. 부분입고가 있으면 q를 수량이 보존되는 분할 line으로 바꾼다. backlog를 순재고에서 이미 차감했다면 D에는 같은 미처리 backlog를 매 기간 중복 넣지 않는다. 실제 판은 이 식으로 공정과 트럭을 대체하지 않고 roll-out 엔진이 arrivals와 소비를 생성한다.

$$
\min_{q,K}\sum_\omega w_\omega
\left[\sum_{k=t}^{t+M-1}(c_{r,k}q_{r,k}^\omega+c_{e,k}q_{e,k}^\omega+
c_{res,k}K_k^\omega+g_k(X^\omega,Z^\omega))+\Phi(X_{t+M}^\omega,\mathcal P_{t+M}^\omega)\right].
$$

w는 합이 1인 시나리오 가중치, c_s는 비용/개, K는 창별 예약량(개/창에서 해당 창 길이 적용), c_res는 해당 예약창에서 개당 예약 비용, g는 나머지 보유·차량·정지·지각비용(기간 비용), Φ는 종료상태 가치(비용). 이미 장부에 들어간 구매/운송비를 중복 합산하지 않는다. 시나리오 간 같은 관측 이력을 가질 때 q와 K도 동일해야 한다(nonanticipativity). 첫 행동만 실행하고 다음 사건에서 재계산한다. 학습되지 않은 미래 시나리오의 realized arrival을 첫 행동이 참조하는 것을 금지한다.

실행 제약은 아래와 같이 시간창별로 정의한다.

$$
0\le q_{s,k}\le A_{s,k},\qquad
\sum_{j,s}b_{a,j,s,k}q_{s,j}\le K_{a,k}^{avail}\quad(\forall a,k).
$$

a는 공급설비·차량·도크 등 공유 자원, b는 자원 a를 시간창 k에 소모하는 단위당 자원량(예: truck-tick/개), K_a는 남은 자원량(예: truck-tick/창). 실제 차량·컨테이너 단위의 비선형 정수 제약은 DES에서 재검사한다. 긴급량은 사전 예약·spot 가용량·실제 물리 자원 중 가장 엄격한 제약을 적용한다. 독립적으로 추정한 mode별 리드타임을 고정해 두면 할당 변화로 도크/트럭 대기가 달라지는 feedback이 사라지므로 별도 queue-state 조건부 ETA 또는 실제 DES 재평가를 사용한다.

### 3.2 예비용량은 별도 상품: 전력 제어와 자동차 비상 대응

영국 NESO는 2024년 3월 14일에 day-ahead Balancing Reserve 시행을 발표했다. 규정/서비스 소개에는 실제 수요-공급 불균형을 교정하는 조정 예비력과 미리 확보된 용량을 구분하며 최소 계약능력 1 MW, positive reserve의 경우 예를 들어 MEL−PN≥contracted capacity를 명시한다(MEL 최대 수출한계, PN 통보한 출력, 모두 MW). https://www.neso.energy/news/new-balancing-reserve-service-goes-live-reduce-balancing-costs-and-improve-system-security ; https://www.neso.energy/industry-information/balancing-services/reserve-services/balancing-reserve . 핀란드 Fingrid는 시간별 capacity와 실제 필요시 발동되는 aFRR/mFRR energy market을 구분하며, 에너지 입찰 유효시간은 15분 단위이다. https://www.fingrid.fi/en/electricity-market/reserves/reserve-markets . 이들은 공식 운영규칙(A)이지 자동차 실적이 아니다.

자동차에서 옮길 것은 headroom, activation, 시간창별 예약, 기회비용의 구분이다. 전력 MW, 15분 또는 시장가격을 부품 개수나 truck-tick으로 복사하지 않는다.

Ford와 공동연구한 Sancı, Daskin, Hong, Roesch & Zhang (2022; online 2021), International Journal of Production Research 60(19):5956–5976, https://doi.org/10.1080/00207543.2021.1975058 . 이 연구는 차량 프로그램 출시 전 금형·backup capacity·자격인증·재고를 정하고, 공급 중단 후 주문량을 결정하는 다단계 확률계획을 제시했다. 사례에서 두 공급사 각각 수요 50%를 감당하는 용량 조합이 검토됐으며, 사전 인증만 해 둔 secondary의 가동에는 6주가 필요하다는 모형 조건이 사용되었다. 두 수치는 해당 사례의 전략/가정이지 Ford 전체 공급망의 실측 평균이 아니다. TAKT의 8.6일 동안 신규 금형이나 인증으로 6주 지연을 없앨 수 있다고 모델링하지 않는다. 미리 가용한 자원만 주문 의사결정에서 선택하고, 장기적 백업 구축은 별도 외생 시나리오로 둔다.

Joshi & Luong(2024; online 2023), Journal of Industrial and Production Engineering 41(1):60–80, https://doi.org/10.1080/21681015.2023.2264288 . 주공급사의 중단 가능성과 신뢰할 수 있는 backup 공급사를 둔 두 단계 예약계약 모형은 사전 예약과 공급사의 구축능력을 결정한다. 신뢰 가능한 backup 가정을 공유 허브/동일 도크가 있는 TAKT에 그대로 이식하지 않는다.

## 4. 경제학과 통계: 약속을 지키는 것, 빠른 것, 싼 것은 서로 다르다

### 4.1 가격·납기 신뢰성·절대 리드타임 분리

Wang & Zahur(2025), “Procurement institutions and essential drug supply in low and middle-income countries,” Journal of Health Economics 101:102996, https://doi.org/10.1016/j.jhealeco.2025.102996 . 106개 개발도상국의 2007–2017년 의약품 구매를 분석했다. 공개 working paper(CCHE No.250001, 2025.4) Table 2는 거래 39,289건을 대상으로, 직접 제조사 구매 대비 국제 pooled procurement(PPM)의 지연 여부 회귀계수 −0.28(이진 종속변수의 선형 회귀에서 28%p에 해당), 전체 리드타임 +113.8일, 로그가격 −0.20을 보고한다. https://www.canadiancentreforhealtheconomics.ca/wp-content/uploads/2025/05/Wang-and-Zahur-2025.pdf . 저자들의 본문과 출판 초록은 공통으로 집합구매가 가격·약속일 지연을 낮추면서 사전 계획 리드타임은 길어질 수 있다는 점을 제시한다. working paper 수치는 출판본 수치와 독립 대조하지 못했다. 연구는 고정효과·IV 등으로 견고성을 검토했지만 자동차의 긴급 운송 선택에 대한 무작위 실험은 아니다.

원 논문 Appendix A.2에 맞춘 분리:

$$
L=a-o,\qquad P=p-o,\qquad E=a-p,\qquad L=P+E ,
$$

o=발주일, p=당시 합의 납기일, a=실제 인도일, 모두 같은 시간축. L은 전체 lead time, P는 약속한 lead time, E는 약속오차(부호 있는 일 또는 틱). E>0의 사건 비율과 L의 상위분위수는 다른 지표다. PQR의 PO 일자는 최초 가격 확보일이며 a는 마지막 인도일, 따라서 우리 PO release·첫 receipt와 완전히 일치하지는 않는다. 출처: 위 CCHE 논문 Appendix A.2와 Global Fund Quick Guide p.20, https://www.theglobalfund.org/media/5870/psm_pqr_quickguide_en.pdf .

TAKT용 권고: 주문 후 실제 걸리는 시간과 약속 대비 지연을 모두 기록하고, 최초 약속과 이후 수정의 이력을 남긴다. 약속일 자체가 늘어나는 정책이 OTIF를 쉽게 높이지 못하게 고객/작지 요구일은 고정한다. p와 작지 due d를 분리한다. 주문의 p를 d로 바꿔 서비스율을 개선했다고 하지 않는다.

### 4.2 옵션 가치와 공유 재난

Merzifonluoglu (online 2024, 권호 2026), “Procurement portfolio management for resilient supply chains: value of information for risk averse decision making,” Annals of Operations Research 356:1059–1088, https://doi.org/10.1007/s10479-024-05918-5 . forward 계약, option 계약, spot market 및 공급중단과 연관된 spot 가격을 다단계 확률계획과 CVaR로 분석한다. 이는 정상 비용과 중단시 가용성/가격이 독립이라는 가정이 취약함을 보여 주는 모형 근거다. 실측 자동차 spot premium의 범위는 not found.

TAKT 축약식(제안): 각 창에 K개를 예약하는 비용을 fK, 실제 x개를 발동하는 비용을 c_e x, K를 넘는 spot 주문 y의 비용을 c_{spot}(Z)y라고 하면 0≤x≤K, 0≤y≤K_{spot}(Z). f는 비용/예약 개, c_e와 c_spot은 비용/발동 개, Z는 수요·중단·자원 상태이다. 예약 한 단위의 추가 비용 f보다 미래 발동에 의한 조건부 절감의 기대값이 큰지를 비교한다. 한 주문을 받아주는 backup이 여러 plant에게도 같은 슬롯을 약속했다면 전부 동시 발동할 수 있는 것으로 계산하지 않는다.

상위 손실 위험을 보고하는 보조 목적(정의):

$$
\mathrm{CVaR}_\alpha(C)=\min_{\eta}\{\eta+(1-\alpha)^{-1}\mathbb E[(C-\eta)^+]\},\quad 0<\alpha<1.
$$

C는 한 run의 비용, η는 비용 단위의 보조변수, α는 분위수 수준. 이는 above 논문의 risk-averse 구조에서 가져올 수 있는 표준 손실 꼬리 지표다. 평균 CPU와 서비스 제약을 대체하지 않으며 적은 시드로 높은 α의 꼬리를 확정하지 않는다.

### 4.3 수요·리드타임 불확실성의 분리와 결합

Jiang, Li, Bi, Teo & Huang(2026), “Dual Sourcing Made Easy: Distributionally Robust Optimization of Inventory Systems Under Independent Demand,” Operations Research 74(4):2212–2230, online 2026-04-09, https://doi.org/10.1287/opre.2024.1481 . 출판사 초록에서 확인한 조건은 기간간 독립 수요, 고정 리드타임, 백오더 단일 품목이며 mean/variance 기반 다기간 분포강건 모형에서 TBS 근사 닫힌 식을 얻는다. 다국적 식품 제조사 historical demand/sourcing 자료의 검증을 보고하고 supplement에 코드/자료가 있다고 명시한다. 공개 페이지에서 논문의 실제 닫힌 식, 식품사 개별 효과 수치, raw timestamp의 접근조건은 확인하지 못했다: not found. 따라서 임의로 식을 복원하지 않는다.

대신 TAKT에 사용할 수 있는 독립성과 랜덤시간의 진단식을 직접 유도한다. 한 기간의 iid 수요 D의 평균 μ(개/기간), 분산 σ²((개/기간 수량)^2), 리드타임 L(정수 기간)이 D 과정과 독립이면 리드타임 동안의 합계 S_L에 대해 조건부 기댓값과 전분산 법칙으로

$$
E[S_L]=\mu E[L],\qquad Var(S_L)=\sigma^2 E[L]+\mu^2 Var(L).
$$

첫 항은 수요변동, 둘째는 리드타임변동이다. 같은 고정 L=m에서도 기간간 수요 상관이 있으면

$$
Var(S_m)=\sum_{k=1}^m Var(D_k)+2\sum_{1\le i<j\le m}Cov(D_i,D_j).
$$

이는 분산의 대수적 항등식이며 2026 논문의 정리 인용이 아니다. 수요 급증 때문에 도크 congestion으로 L까지 늘어나는 경우 iid·독립 랜덤합식을 적용하지 않고 공동 시나리오로 수요와 ETA를 발생시킨다. regular와 expedite 리드타임 차이 ΔL=L_r−L_e의 평균뿐 아니라 Var(L_r)+Var(L_e)−2Cov(L_r,L_e) 및 P(ΔL>0)도 paired scenario에서 측정한다. 긴급 선택으로 congestion이 바뀌면 ΔL의 분포 자체가 정책마다 달라진다.

모멘트만 신뢰할 수 있으면 다음과 같은 비교 팔을 만들 수 있다(제안, Jiang 논문의 정확한 식이 아님).

$$
\min_\pi\sup_{P\in\mathcal A(\widehat\mu,\widehat\Sigma)}E_P[C(\pi,\xi)]
\quad\text{s.t.}\quad\inf_{P\in\mathcal A}FR_Q(\pi,P)\ge\beta.
$$

ξ는 수요·잔여시간·가용성의 공동 시나리오, A는 훈련자료와 물리제약에 맞는 분포집합, β는 목표 fill rate. 가장 보수적인 분포가 비현실적이면 비용이 증가할 수 있으므로 독립 모멘트 팔과 공동 경험시나리오 팔을 각각 시험한다. 2026 연구의 분포강건 출발값은 강건 팔의 비교 근거이지 자동차 파라미터가 아니다.

### 4.4 생존시간 분석·분위수 예측 및 분포 이동

실측에서 완료된 주문만 평균을 내면 진행 중인 주문이 빠진다. 제안: 개별 PO line j에 (o_j, a_j 또는 관찰 종료 u_j, δ_j)=(발주, 도착/종료, 도착 관측 여부)를 기록하고, 지연·취소·부분입고를 명시한다. 고정 관찰 종료의 우측 검열에 대한 Kaplan–Meier 정의는

$$
\widehat S_s(\ell)=\prod_{v\le \ell}\left(1-\frac{d_{s,v}}{n_{s,v}}\right),
$$

n_{s,v}=source s에서 경과시간 v 직전 위험집합의 주문 수, d_{s,v}=그 시간에 도착한 주문 수. 잔여시간 확률은 주문이 아직 오지 않았음을 조건으로 \(\Pr(L\le a+\tau\mid L>a)=1-S(a+\tau)/S(a)\) (a는 이미 경과한 시간, τ는 미래 전망 길이). 단순 KM은 조건부 비정보 검열과 적절한 위험집합을 요구한다. 취소·가속·정책변경은 검열과 원인 사건을 구분해야 하며 완료분만 있는 PQR/SCMS로 취소 포함 생존분포를 복원하지 않는다. 타 분야의 censored-data 적용 사례: Wang, Deng & Zhang(2025), European Journal of Operational Research 323(1):86–96, https://doi.org/10.1016/j.ejor.2024.10.045 (검열된 수요의 Kaplan–Meier 보정 연구이지 공급 lead time 실증은 아님).

Gibbs & Candès(2024), Journal of Machine Learning Research 25(162):1–36, https://jmlr.org/papers/v25/22-1218.html . 온라인 분포이동에서 prediction set의 국소 적응을 위한 방법을 제시하고 금융 변동성과 COVID 사례로 시험했다. 2021 adaptive conformal inference의 확장이다. TAKT에는 ETA 상한 또는 수요 상한을 조정하는 아이디어가 전이된다. 다만 자동차의 지연된 관측과 정책에 의해 수집되는 데이터에서 source별 조건부 보장이 그대로 성립한다는 근거는 없다.

간단한 1차 진단(제안): 예측 시점에 고정된 ETA upper quantile U_j와 실제 잔여시간 Y_j의 held-out coverage = \(\sum_j 1[Y_j\le U_j]/N\). N은 관측 가능한 평가 건수이며, 미완료율도 함께 공시한다. source×mode×정상/혼잡 별 coverage, MAE, interval width, p90/p95를 보고한다. 단순히 구간 폭을 무한히 늘려 높은 coverage를 얻는 경우를 실패로 판단한다. 동일 공장·날짜 묶음으로 검증하고 row 단위 무작위 분할로 시간 누출을 만들지 않는다. 예측 구간의 coverage 95%와 수량 fill rate 95%는 다른 개념이다. 실제 자동차 긴급 공급의 조건부 커버리지 수치는 not found.

## 5. 머신러닝: 정책을 학습하기보다 검증 가능한 후보 생성부터

Gijsbrechts, Boute, Van Mieghem & Zhang (2022), Manufacturing & Service Operations Management 24(3):1349–1368, https://doi.org/10.1287/msom.2021.1064 . A3C 강화학습을 lost-sales, dual sourcing, multi-echelon 문제에서 검증하여 기존 강력한 휴리스틱·근사동적계획과 경쟁 가능한 성능을 보고한다. 초기 학습·튜닝 비용이 크고 연구의 주된 조건은 정상(stationary) 재고문제이다. 우월성이 보편적인 정리는 아니며 자동차 긴급용량·유한 작지 장부 성능은 not found.

Böttcher, Asikis & Fragkos(2023), “Control of Dual-Sourcing Inventory Systems Using Recurrent Neural Networks,” INFORMS Journal on Computing 35(6):1308–1328, https://doi.org/10.1287/ijoc.2022.0136 . 신경망 제어를 재고의 상태전이에 연결하고 실제 비정상 수요에서도 계산실험했다. 공개 연구 코드 https://github.com/INFORMSJoC/2022.0136 (MIT, 소프트웨어 DOI https://doi.org/10.1287/ijoc.2022.0136.cd )에는 single/dual index, capped dual index, TBS, 동적계획과 PyTorch LSTM/transformer, 비용 및 실행시간 자료가 있다. 코드 실행은 하지 않았다. README의 재현 예시는 다음과 같다.

    cd code/sourcing_models
    python recursion_numba_state_output.py recursion_input_files/ds1_lr=2_b=95_h=5_u04.in

이는 공개 연구 모델 실행 명령이지 TAKT 명령이 아니다. 예시의 lr=2는 모형 기간, b=95·h=5는 모형 비용 파라미터이다. 자동차 실제 비용으로 가져오지 않는다. 원자료 중 Intel 수요 데이터는 별도 저작권/인용 조건을 확인해야 하며 MIT 코드 라이선스만으로 데이터 권리를 일반화하지 않는다.

신경 제어로 옮길 수 있는 식(제안):

$$
a_t=\Pi_{\mathcal U(\mathcal F_t)}f_\theta(\mathcal F_t),\qquad
J(\theta)=E_{\xi}\left[C_H(\pi_\theta,\xi)+\Phi(X_H,\mathcal P_H)\right].
$$

a_t=(q_r,q_e,K 또는 예약이 고정된 경우 q_r,q_e), f_θ는 학습 모델, Π는 정수·용량·법규 가능한 후보만 내는 projection/decoder, U는 가용행동 집합. 비용은 현 장부의 보정된 동일 정의로 계산한다. TAKT의 batch 시작, 차량 배차, 정수 lot, 도크와 휴식조건 때문에 상태전이가 매끄럽지 않을 수 있다. 신경망 미분으로 실제 DES의 정확한 gradient가 나온다고 전제하지 않는다. 최소 구현은 후보의 순위나 ETA를 예측하고 실제 DES에서 최종 검증하는 것이다. 동일 평가 횟수·튜닝 예산을 가진 단순 정책과 비교하고 예측 MAE가 낮아도 고정 fill rate 비용이 나쁘면 불채택한다.

2026년의 인접 확장: Sherzer & Barron(2026), “Supervised Learning for the (s,S) Inventory Model with General Interarrival Demands and General Lead Times,” arXiv preprint, https://arxiv.org/abs/2601.12900 . 시뮬레이션으로 label을 만들고 신경망으로 정상상태 성과를 근사하는 single-source lost-sales 연구이다. 빠른 surrogate라는 아이디어는 옮길 수 있으나 이 논문의 stationary 성과 근사가 유한 판의 정책별 물리적 유효성을 보장하지 않는다. 동료심사 최종 게재와 TAKT 적용 수치: not found.

## 6. 병원·식품·반도체의 실제 수치: 범위를 옮기지 말고 조건을 옮긴다

Schilling, Rickmann, Hutschenreuter & Spreckelsen(2022), JMIR Medical Informatics 10(2):e29978, https://doi.org/10.2196/29978 ; https://medinform.jmir.org/2022/2/e29978 . Aachen 대학병원의 혈소판 채집·준비·품질 확인에 2일, 지역 제공자/타 병원으로부터 긴급구매 약 2시간, 일요일과 월요일에는 신선 혈소판 입고 없음, 품질검사 후 잔여수명 4일이라는 해당 기관 프로세스가 명시된다. 따라서 날짜·요일별 주문 전망길이를 2일 또는 4일로 다르게 설정한다. 자동차에는 휴일·교대조·운전가능 창·입고 가능 창의 구조를 옮긴다. 혈소판의 유효기간과 임상 수급의 손실은 자동차 비용률에 전이하지 않는다.

Chen, Song, Shang & Xiao(2022), Production and Operations Management 31(5), https://doi.org/10.1111/poms.13662 . 유한수평, 3기간 유효수명, 주기 중간의 긴급 발주와 반품을 포함한다. 공개 초록에 따르면 정규 주문은 초기재고에 따라 고정 또는 상태의존 target이 되는 (s,S,S(x)) 정책구조가 나온다. 반품과 소멸이 있는 혈소판의 정리이므로 TAKT에 그대로 최적이라 부르지 않는다. 주기 중간의 실제 긴급 발주 기회 분리만 전이한다.

Mirjalili, Abouee-Mehrizi, Barty, Heddle & Sarhangian(2022), Transfusion 62(10):2048–2056, https://doi.org/10.1111/trf.17080 ; https://pubmed.ncbi.nlm.nih.gov/36062955/ . 두 캐나다 병원에서 2015–16년으로 학습하고 2017년을 평가했다. 2017년 수혈 1,915/4,305 units, 일평균(표준편차) 5.2(3.7)/11.8(4.4) units. 논문 초록이 보고한 기존 expiry/estimated shortage rate는 병원별 8.67%/13.86%, 2.28%/8.48%, 회고모형 적용 예상값은 2.54%/4.01%, 0.05%/0.44%이다. 이 비율의 세부 분모는 확인한 초록에서 not found이므로 TAKT fill rate와 등치하지 않는다. 외부 운영에서 실제 도입한 인과효과가 아니라 시계열 held-out 모형 평가이다. 우리에게 옮길 것은 예측 자체보다 폐기/결품이라는 의사결정 손실로 평가한 방식이다.

| 보고 수치 및 분모/단위 | 연구 조건 | 전이 판정 |
|---|---|---|
| 전환 3.84 periods 평균(수치실험); 인터뷰 51개사, 평균 약 2주·가격차 약 8% | 두 계층, UAE 제조사, Hamdouch et al. 2023 https://doi.org/10.1007/s00291-023-00720-4 | 전환점 탐색 구조만; 기간/가격차의 직접 대입 불가 |
| 50%+50% 예약 전략(각각 전체 수요 대비 용량), 인증된 backup 가동 지연 6주 | Ford 사례 모형, Sancı et al. 2022 https://doi.org/10.1080/00207543.2021.1975058 | 예약능력과 가동시간 분리, 8.6일에서 신규 가동 가정 금지 |
| 2일 정기 준비, 약 2시간 긴급 조달, 잔여수명 4일 | Aachen 혈소판 업무, Schilling et al. 2022 https://doi.org/10.2196/29978 | 달력/중간주기 긴급 기회, 자동차 리드타임 수치로는 불가 |
| 1 MW 이상 계약 가능, 15분 에너지 입찰 기간은 Fingrid | NESO, Fingrid의 서로 다른 시장 규칙 https://www.neso.energy/industry-information/balancing-services/reserve-services/balancing-reserve ; https://www.fingrid.fi/en/electricity-market/reserves/reserve-markets/ | headroom·예약·발동 분리, 단위 그대로 전이 금지 |
| 39,289 거래, −0.28 이진 지연 회귀계수, +113.8일 전체 lead time (working paper) | 2007–17 국제 의약품 조달, Wang & Zahur 2025 https://www.canadiancentreforhealtheconomics.ca/wp-content/uploads/2025/05/Wang-and-Zahur-2025.pdf | 가격·절대시간·약속오차 분리, 인과 및 수치 이전 금지 |
| 독립 기간 수요·고정 LT의 식품사 검증 | Jiang et al. 2026 https://doi.org/10.1287/opre.2024.1481 | 효과 크기·원계수 not found; 모멘트 강건 비교팔 |
| 자동차 실제 단일 SKU regular/expedite 비율·운임 premium·긴급 가용량·source별 분산 | 동일 판/산업 조건의 공개 관측 not found | 보드 계측 또는 자체 실측으로 추정 |

## 7. 새로운 공개 검증 자료: 주문, 약속, 실제 인도

기존 일반편의 Olist와 BPI 외에 다음 자료를 조사했다. 원자료 내려받기·row-level 통계를 이번 채팅에서 실제 실행한 것은 아니며 아래 공개 카탈로그/스키마와 연구 보고를 검증한 것이다.

### 7.1 가장 좋은 새로운 후보: 국제 보건 PQR

Global Fund, Price & Quality Reporting(PQR), 공식 공개 보고 페이지 https://www.theglobalfund.org/en/sourcing-management/price-quality-reporting/ . 공개 설명에서 supplier/manufacturer, 포장·dosage, 단가·배송비·총비용을 포함한다고 명시한다. Transaction Summary는 일반인 열람용이며 입력은 권한 있는 사업 담당자만 한다. 실제 링크를 열었으나 현재 조사환경에서는 Tableau 보고서 fetch 실패: https://insights.theglobalfund.org/t/Public/views/PriceQualityReportingTransactionSummary/TransactionSummary . 따라서 현 시점 일괄 다운로드 성공 및 세 날짜가 최신 공개 export에도 모두 포함되는지 독립 확인하지 못했다.

공식 Quick Guide(2022.12) p.20의 화면에서 PO number, purchase order date, scheduled delivery date, actual delivery date, intermediary, Incoterm, invoice date의 정의와 존재를 확인했다. FAQ는 같은 품목의 부분 인도들을 최종 invoice로 묶어 마지막 shipment 날짜를 actual delivery date로 기입하도록 안내한다. https://www.theglobalfund.org/media/5870/psm_pqr_quickguide_en.pdf . Wang & Zahur(2025, JHE; CCHE WP Appendix A.2)는 해당 원자료의 세 날짜를 실제 사용한 연구이다. https://doi.org/10.1016/j.jhealeco.2025.102996 ; https://www.canadiancentreforhealtheconomics.ca/wp-content/uploads/2025/05/Wang-and-Zahur-2025.pdf . 구매일은 첫 가격 확보, 약속일은 PO에서 합의한 날짜, 인도는 최종 인도 기준이라는 한계가 있다.

접근: 기관의 공개 보고 열람은 확인. raw export의 현재 다운로드, 재배포·상업적 재이용 라이선스의 정확한 문구는 not found. 공개 열람이 자동으로 재배포 허용을 뜻하지 않는다. 동일 계약의 미완료·취소·일부 입고·발주 당시 quote·용량 예약·긴급 모드 여부는 not found. 이 자료는 외부 공급 약속의 오차를 분석할 수 있는 후보이나 자동차 단일 품목 정책 반사실은 검증할 수 없다.

### 7.2 USAID SCMS shipment pricing data

공식 원래 식별자는 a3rc-nmf6, https://data.usaid.gov/d/a3rc-nmf6 (접근 실패). USAID 메타데이터를 보존한 AmeriGEOSS 카탈로그 https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data 에서 ARV/HIV lab 배송, 상품가격·운송비, public accessLevel을 확인했다. 공식 데이터 설명은 국가·품목별 개별 lead time·비용을 문맥 없이 정확히 해석할 수 없다고 경고한다.

공개 미러 README의 schema: PO / SO #, ASN/DN #, Vendor, Manufacturing Site, Item Description, Shipment Mode, PO Sent to Vendor Date, Scheduled Delivery Date, Delivered to Client Date, Delivery Recorded Date, Line Item Quantity, Pack Price, Freight Cost(USD). https://github.com/aarshg28/Supply-Chain-Analysis . 사용 가능한 공개 미러 CSV 경로 후보 https://raw.githubusercontent.com/ColbyRobinson/Supply-Chain-Shipment-Delay-Prediction/HEAD/data/SCMS_Delivery_History_Dataset_20150929.csv (다른 분석 저장소의 README에서 확인, 파일 bytes 및 해시 확인하지 않음: https://github.com/riya0920/bom-shortage-risk-analytics ). 10,324건/2006~2015년 등 미러 보고 수치가 있으나 공식 raw에서 검증하지 못했으므로 본 보고서의 측정치로 쓰지 않는다.

카탈로그의 license 값은 CC BY-ND 4.0 URL을 가리키지만 rights 설명은 CC-BY라고 되어 있고 isopen=false, other-license-specified도 표시된다. 따라서 다운로드/수정/재배포 조건은 서로 충돌하며 확정 라이선스 not found. 분석 실행 전 원 권리자를 확인해야 한다. https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data . shipment mode는 항공/선박/트럭 등이지 같은 source의 정상·긴급 주문 의사결정 label임이 확인된 것은 아니다. 날짜의 약속 확정/수정 시점, source별 실제 가용능력, 미완료주문, 동일 item의 반사실 비용은 not found.

### 7.3 Intel 주문 예측과 전력 예비력: 각각 입력 한 축만 검증

Manary & Willems (2022 권호, online 2021), Manufacturing & Service Operations Management 24(1):682–689, https://doi.org/10.1287/msom.2020.0933 . 187주 연속, 5개 distribution center, 86 SKU, 26,114 weekly SKU-location 기록의 실제 forecast·customer order 데이터. 정책과 무관하게 수요 입력의 bias·변동·제품수명주기 및 시간순 분할을 검증할 수 있다. 연구 코드의 data/MSOM_data 폴더도 참고 가능 https://github.com/INFORMSJoC/2022.0136 . 주별 자료이고 supplier promise/receipt·긴급 용량은 not found. 실제 데이터 별도 이용약관의 확정 문구도 not found; 연구 논문 인용 및 원자료 조건 확인 필요.

NESO의 공식 BR 요구량 예측 아카이브(매일, 반시간 창, MW) https://www.neso.energy/data-portal/balancing-reserve-auction-requirement-forecast 및 실제 경매 결과(매수·매도·unit 결과) https://www.neso.energy/data-portal/eac-br-auction-results . 두 자료는 NESO Open Data Licence가 표시된다. 이전 날짜의 예측이 보존되고 auction date와 service delivery date 및 창 시작/끝이 명시되어 있어 예약 결정을 당시 정보로 재현하는 자료로 적합하다. https://www.neso.energy/data-portal/balancing-reserve-auction-requirement-forecast/balancing_reserve_day_ahead_auction_requirement_forecast_archive . 경매 낙찰은 물리 부품 수령이 아니며 이 자료만으로 발동된 에너지의 실제 인도 및 공장 fill rate가 식별되지 않는다. 부품 주문/약속/receipt 3종 timestamp 자료로 분류하지 않는다.

### 7.4 이벤트 로그 검증과 현실 자료의 구분

Park & Tacke genannt Unterberg, OCEL 2.0 P2P simulation event log, https://www.ocel-standard.org/event-logs/simulations/p2p/ . 공식 설명상 event 14,671, object 9,543, event type 10, object type 7의 합성 P2P 로그로 SAP transaction을 참고했다. PO/품목/입고/검증/결제 객체를 복수 이벤트로 연결하는 코드의 단위시험에 쓸 수 있다. 실측 source lead time이나 allocation calibration에는 불가. 정확한 dataset 재배포 라이선스와 promise timestamp 유무는 not found. 실제 산업 자료로 혼동하지 않는다.

| 자료 | source | 주문일 | 약속일 | 실제 인도일 | 일반/긴급·용량 | 상태 |
|---|---|---|---|---|---|---|
| Global Fund PQR | supplier/manufacturer/intermediary | 가이드·연구 확인 | 가이드·연구 확인 | 최종 인도 | not found | 공식 보고 열람 공개, raw export 확인 실패 |
| USAID SCMS | vendor/manufacturing site | 미러 schema | scheduled date | delivered to client | shipment mode만 확인, capacity not found | 원 portal 접근 실패, 미러/권리 불명확 |
| Intel | DC, SKU(공급사 아님) | 주별 customer orders | not found | not found | not found | 수요 proxy, 이용약관 확인 필요 |
| NESO | auction unit | auction date | delivery window | 물리 부품 인도 아님 | 예약 capacity·입찰, 실제 부품 조달 아님 | Open Data Licence, CSV catalog |
| OCEL P2P | 합성 객체 | 합성 | not found | 합성 이벤트 | not found | 단위시험 |

### 7.5 입수 시 실행할 데이터 QA

(1) source×item×destination×mode를 동일 품질·포장단위·Incoterm·측정지점으로 정규화한다. pack과 piece 변환을 원자료 필드로 확인한다. (2) order→original promise→revised promise→shipment→first receipt→complete receipt 순서를 검사한다. 조기 도착 E<0은 정상일 수 있으나 a<o는 별도 감사한다. (3) duplicate PO/ASN, 분할입고, 결측, 취소, 미완료 상태의 개수와 비율을 공개한다. (4) 날짜 해상도가 일 단위이면 30초로 소수점 이하를 추정하지 않고 interval-censored 날짜로 기록한다. (5) same item의 양 source의 사례수가 부족하면 서로 다른 품목의 리드타임 차이를 mode 효과라고 하지 않는다. (6) 발주 당시 정보 snapshot이 없는 자료는 실제 ETA 예측의 인과적 replay에 쓰지 않는다. (7) 운임이 shipment 전체 비용이면 line별로 중복 가산하지 말고 할당 기준과 원가 미상 상태를 남긴다. 근거: PQR의 부분 인도 규칙·가격일 정의 및 SCMS 문맥 경고, https://www.theglobalfund.org/media/5870/psm_pqr_quickguide_en.pdf ; https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data .

## 8. TAKT 비교 설계: 고정 수량서비스와 실제 인도 단위당 비용

### 8.1 실험 단위·비용 경계·분모를 먼저 고정

하나의 item과 목적지의 공급배분 정책을 바꾸되 동일 판의 모든 작지·다른 item·dispatch 규칙은 동일하게 유지한다. 긴급 자원이 실제로 다른 품목과 공유되면 그 외부효과를 전체 장부에서 측정한다. 비용 per delivered unit이라는 질문의 표현을 엄밀하게 지키기 위해 물리적 입고량과 유효 소비량을 둘 다 분모로 제시한다(기존 일반편의 소비 분모와 구분). 제안:

$$
U^{rec}_s=\sum_{j\in \text{eligible PO}}\sum_{v\le H} r_{j,v},\qquad
U^{use}_s=I_0+U^{rec,all}_s-I_H-W_s+T^{in}_s-T^{out}_s .
$$

s는 seed, r은 실제 검수된 입고 개수, eligible PO cohort는 실험 전 지정된 품목·목적지·신규 발주 및 초기 pipeline(중복 제외), W는 폐기/손실, T^in/out은 별도 내부 이동(입고 집계와 중복되지 않게), I는 usable stock. 음수 물질수지나 무입고는 오류/분모 미정의로 보고한다. 필요시 전체 run physical receipt를 분모로 하고 cohort를 표에 명시한다. 외부 업종의 단위 비용 개념과 source별 날짜 구분은 PQR 근거이나 아래 CPU 계산은 TAKT 자체 산술이다.

$$
CPU_{rec}(\pi)=\frac{\sum_s C_s^*(\pi)}{\sum_s U_s^{rec}(\pi)},\quad
CPU_{use}(\pi)=\frac{\sum_s C_s^*(\pi)}{\sum_s U_s^{use}(\pi)}.
$$

통화 또는 cost unit/개. C*는 같은 원가경계와 terminal 규칙으로 계산한 비용이다. 구매비가 실제 장부에 없다면 구매비 포함 팔과 기존 장부 팔을 별도로 명시하고 가격 premium을 임의 추정하지 않는다. 전체 판 비용/특정 item 입고량은 순수 조달단가가 아니라 네트워크 비용효율 지표로 표기한다. 과잉배송이 CPU_rec 분모만 부풀리는 오류를 방지하려면 CPU_use, terminal stock, 작지 OTIF, 절대 전체 비용을 같이 통과시키고 소모된 재고 가치를 중복 차감하지 않는다.

$$
FR_Q=\frac{\sum_s\sum_{j:d_j\le H}\min(Q_j,Q_{j,\mathrm{on\ time}})}{\sum_s\sum_{j:d_j\le H}Q_j}.
$$

Q_j는 대상 item의 실수요 개, Q_on time은 요구시간까지 실제 충족된 수량(부분 충족 허용). 각 수요 j는 release와 due를 사전 확정하고 공급정책으로 분모를 바꾸지 않는다. 이미 backlog인 수요를 신규 수요와 구분한다. demand 시점 즉시 fill rate도 별도 보고 가능하며 위 정의는 프로젝트의 due-time quantity fill rate이다. 기존 작지 OTIF는 작지 건수 기준 전량·정시 완료를 그대로 사용한다.

지각의 종료편향은 기존 보고서의 보정을 최소한 유지한다. H까지 미완료 포함 발생분을

$$
C^{late}_{H}=\sum_j r_jQ_j[\min(C_j,H)-d_j]^+,\quad C_j=\infty\ \text{if still open}
$$

으로 보고한다. r_j는 비용/(개·틱), C_j는 작지 완료 tick, d_j는 due tick. line-stop 비용과 late 비용을 현 장부대로 별도 공개한다. accounting tail은 H 이후 새 수요를 넣지 않고 동일 정책으로 미처리 작지·pipeline을 결산하되, 이미 확보한 물량만으로 완료할 수 없는 경우의 고정 공통 recovery rule, tail 시간 상한과 실패 상태 비용/수량 처리도 미리 규정한다. 영원히 drain하지 않거나 미처리 비용을 0으로 숨기지 않는다. tail 분모와 H 분모는 혼용하지 않으며 tail 비용이 H 이후 인도를 포함할 경우 H만 분모인 CPU와 cohort 전체 결산 CPU 둘 다 보고한다. 이는 기존 판 장부의 직접적인 대수 보정이며 새로운 외부 실측 주장 아님.

### 8.2 팔·held-out·통계 계약

| 팔 | 정책 | 통제 |
|---|---|---|
| A0 | 현재 sealed baseline | 현재 스위치·작지·dispatch 고정 |
| A1 | regular-only, 주문 target 최적화 | 동일 결정 기회 및 목표 β |
| A2 | 기존 capacity-aware DIP | 정규/긴급 가용량의 현실 제약 |
| A3 | 안정 base + surge(TBS), 필요시 정규 주문 변화 상한 | A2와 동일 총 가용용량 |
| A4 | 사전 예약 + receding-horizon scenario 선택 | 예약비/기회비용 부과; 초과사용 불허 |
| A5 | A4의 후보 순위 surrogate(선택 사항) | 학습·탐색 budget 동등, 최종 DES 확인 |

근거: A2/A3의 두 계층 및 비정상 수요 비교 https://doi.org/10.1007/s00291-023-00720-4 ; https://doi.org/10.1016/j.orp.2025.100333 ; A4 rolling horizon https://doi.org/10.1016/j.eswa.2022.117156 및 예약 https://doi.org/10.1080/00207543.2021.1975058 ; A5 https://doi.org/10.1287/ijoc.2022.0136 . A0/A1은 프로젝트 대조 설계. 옵션계약 효과와 dispatch 효과를 구분하기 위해 추가 용량이 없는 A4 및 같은 유료 예약능력을 주는 A2/A3도 둔다.

1. 먼저 어떤 item·plant·board를 쓸지 훈련 전에 고정한다. 예: Leipzig를 개발판, Mikawa를 잠금된 외부판으로 제안한다. 후자는 프로젝트 보드 선택 가정이며 두 망이 독립 실측 자동차 데이터라는 뜻은 아니다. item이 두 보드에 동일하게 존재하지 않으면 동등 기능·단위로 정의된 별도 held-out SKU를 사전 지정한다.
2. 동일한 발주·수요·차량 난수 스트림과 초기 재고를 고정한다. source와 날짜로 외생 수요/중단을 묶되 대기시간은 정책의 결과로 계산한다. training seed에서 각 팔의 fill rate β 목표와 허용 band를 만족하도록 parameter grid 또는 동일 평가예산의 최적화를 적용한다. 수요 상관, lead-time tail, capacity가 공유되는 경우를 독립 요인으로 교차한다. 저·중·고, 급증/급감 등은 사전에 정의하고 보드의 실제 통계로 설정한다. 실측 근거가 없는 숫자는 sensitivity 가정으로 라벨링한다.
3. β는 사용자 지정 서비스 목표나 sealed baseline의 training fill rate로 먼저 결정한다. 예시 허용차 ε=0.005는 0.5%p의 **가정**일 뿐 채택 계약이 아니다. 검정에서 paired FR 차이의 신뢰구간이 [-ε,+ε] 안에 들어갈 때 동등서비스 비용 비교를 인정하고, baseline과의 동등성 외에 β 하한 충족도 확인한다. 목표를 통과하지 못한 팔은 비용 순위에서 제외하고 cost-service frontier로 표시한다.
4. held-out seed와 held-out board에서 조정 없이 재실행한다. 같은 seed pair의 전체 비용, physical receipt, useful consumption, FR_Q, OTIF, 법규 위반, blocked WO, terminal backlog, reserved/used capacity, 런타임을 저장한다. 전체 표본의 ratio of sums와 per-seed ratio 평균을 혼동하지 않는다. 각 seed pair를 단위로 bootstrap 재표본화하여 두 팔의 ratio of sums 차이와 service 차이의 신뢰구간을 얻는 방식을 제안한다. 작은 표본에서 tail 추정의 불확실성을 보고하며, CI가 0을 걸치면 우위 미확정이다.
5. 일정이 고정된 수요를 이용해 \(q_{e,t}\)가 feasible한 데도 주문을 하지 않은 판단과, expedited 요청이 있었으나 용량·시간제약으로 거절된 판단을 분리한다. 총 주문분모를 쓰는 expedited share, 긴급 요청당 accepted 비율, 예약개수 대비 실제 발동개수, 창별 unmet emergency request를 함께 보고한다.
6. 실제 실행에 필요한 simulator seed/config/commit, raw external data version·hash, 훈련/검증 날짜, solver/runtime 예산, policy parameters, judging contract를 하나의 실험 manifest로 기록한다. 여기서는 해당 엔진의 실행권한/보드 데이터 및 공개 외부 raw의 완전한 입수가 없어 실제 TAKT 비교는 not found(미실행).

### 8.3 손으로 재현 가능한 장난감 사례(합성, 실제 증거가 아님)

단위기간은 임의, 물리 lead time regular=2, expedited=1. t=0에 수요 상한 10개가 알려져 있지만 정확한 수요는 t=1에 공개되어 t=2에 요구된다. regular는 t=0에만 주문, expedited는 t=1에만 신규 주문 가능. 초기재고=0. 정규 비용 1/개, 긴급 1.25/개, 예약 K=10−r의 비용 0.125/예약개, 종료 잉여재고 비용 2/개, salvage=0으로 가정. reservation은 해당 기간 가용능력을 의미하며 실제 사용량이 아니다. 모든 팔의 실제 최대 입고와 수요 충족은 동일 상한 10개 내로 제한된다. 이는 외부 문헌에서 가져온 수치가 아니며 테스트 코드 단위시험 전용이다.

train 수요 [6,10], held-out 수요 [7,9] (정확 수요는 t=1에 공개되기 전까지 금지). A1은 r∈{0,…,10} 중 두 훈련 case 모두 FR=1을 만족하는 r=10. A4는 r∈{6,7,8,9,10}, K=10−r, x=min(K,max(0,D−r))이다. 총 입고 R=r+x, 충족 U=min(D,R), 비용 C=r+1.25x+0.125K+2max(0,R−D).

| 구분 | regular-only R,C | 예약+발동 r=6의 R,C | 두 팔 fill rate |
|---|---|---|---|
| train D=6 | 10,18 | 6,6.5 | 100% |
| train D=10 | 10,10 | 10,11.5 | 100% |
| held-out D=7 | 10,16 | 7,7.75 | 100% |
| held-out D=9 | 10,12 | 9,10.25 | 100% |
| held-out 합계 (입고/비용) | 20,28 | 16,18 | 16/16 양쪽 |

held-out CPU_rec = 28/20=1.4 대 18/16=1.125, CPU_use = 28/16=1.75 대 18/16=1.125. 예비용량 비중은 4/10(40%)이나 이것은 가정된 상한과 입력비용의 산물이다. 반례로 held-out이 D=10뿐이면 regular-only CPU_rec=1이고 r=6의 CPU_rec=1.15로 예약 정책이 더 비싸다. K가 2개만 가능하고 r=6인 상태에서 D=9라면 8/9만 충족되어 고정 FR 계약을 위반한다. 따라서 이 예제도 가용성·수요분포와 원가에 조건부다.

아래 Python(표의 산술을 재현하는 독립적 의사코드 겸 실행 가능한 최소 예제, TAKT 엔진 호출 아님):

~~~python
def run(d, r, k):
    x = min(k, max(0, d-r))
    rec = r+x
    use = min(d, rec)
    c = r + 1.25*x + 0.125*k + 2*max(0, rec-d)
    return c, rec, use, d

def score(ds, r, k):
    rows = [run(d,r,k) for d in ds]
    c, rec, use, dem = map(sum, zip(*rows))
    return (use/dem, c/rec if rec else float("inf"),
            c/use if use else float("inf"), c, rec, use)

train, test = [6,10], [7,9]
feasible = [(r,10-r) for r in range(6,11)
            if score(train,r,10-r)[0] == 1]
r,k = min(feasible, key=lambda p: score(train,*p)[1])
assert (r,k) == (6,4)
assert score(test,10,0) == (1.0,1.4,1.75,28.0,20,16)
assert score(test,r,k) == (1.0,1.125,1.125,18.0,16,16)
assert score([10],r,k)[1] > score([10],10,0)[1]
assert score([9],6,2)[0] < 1
~~~

의도: 사전 계획 주문과 중간주기 발동을 분리한 unit test, 두 분모와 fixed fill rate 판정, 가용량 위반의 반례를 자동화한다. 예약과 긴급 발동 구조의 원리 근거 https://doi.org/10.1080/00207543.2021.1975058 ; https://www.neso.energy/industry-information/balancing-services/reserve-services/balancing-reserve . 숫자의 외부 근거는 없다. 실험 코드 자체를 이번 조사에서 실행한 것이 아니라 수식으로 결과를 계산했으며, 실제 판 비용의 개선 추정으로 사용할 수 없다.

### 8.4 사전 반증 조건

* held-out에서 동일 fill rate band 및 β 하한을 못 맞추면 가격이 싸도 실패. CPU_rec가 줄어도 CPU_use, 전체 비용, 작지 OTIF/blocked/legal 조건이 사전 계약을 위반하면 실패.
* 긴급 용량 공유·활성화 지연·예약비 및 운전/도크 물리제약을 활성화하자 개선이 사라지면 이상적인 긴급 공급에 의존했다는 판정.
* terminal 보정을 적용하거나 H 직전 신규발주와 미완료 물량을 공정하게 결산하자 결과가 역전되면 유한수평 회계효과.
* 급증에만 유효하고 감소·공급중단·다른 보드에서 실패하면 전반적 정책이 아니라 특정 상태 한정 정책으로 분류한다. 강건·ML 정책도 단순 팔보다 동일 비용·서비스에 우위가 없으면 복잡성 추가의 근거가 없다.
* 로그가 실제 주문 당시 공급사의 promise와 receipt를 구분하지 못하거나 완료된 행만 가지고 추정했다면 실측 검증 주장 철회. ML의 예측 coverage가 약속 위험을 반영하지 못하면 ETA 모델을 재학습하되 잠긴 시험자료로 튜닝하지 않는다.
* source별 대응비율·실제 공급 용량·premium·리드타임 분포의 독립 측정, 외부 raw를 이용한 전체 cost-per-unit at fixed fill rate 실험, 자동차 보드 실행 결과: not found. 따라서 채택 여부는 보류하고 검증 대상 레버를 명시한다.

## 9. 이웃 분야가 실제로 바꾸는 점 → 출처

| 우리 사례에서 달라지는 권고 | 지원하는 새 출처 URL |
|---|---|
| 조립 한 곳 최적화가 아니라 공급사·트럭 포함 전체 판으로 DIP/TBS 순위 재평가, 주문 평활화 계측 | Hamdouch et al. 2023 https://doi.org/10.1007/s00291-023-00720-4 ; Hamdan et al. 2025 https://doi.org/10.1016/j.orp.2025.100333 |
| 긴급 주문·기존 PO 가속·예약 용량·활성화 지연을 각각 기록하고 공유 자원으로 제약 | Sancı et al. 2022 https://doi.org/10.1080/00207543.2021.1975058 ; Joshi & Luong 2024 https://doi.org/10.1080/21681015.2023.2264288 ; NESO https://www.neso.energy/industry-information/balancing-services/reserve-services/balancing-reserve |
| 발주·당시 합의 납기·실제 usable receipt·수정 약속을 분리하고 실제 수요 due를 고정 | Wang & Zahur 2025 https://doi.org/10.1016/j.jhealeco.2025.102996 ; Global Fund 2022 https://www.theglobalfund.org/media/5870/psm_pqr_quickguide_en.pdf |
| 사건별 짧은 rolling horizon과 현재 알려진 작지·운송 여유를 이용; 시나리오 공동분포 및 tail 진단 | Qian et al. 2022 https://doi.org/10.1016/j.eswa.2022.117156 ; Ralfs & Kiesmüller 2022 https://doi.org/10.1007/s00291-022-00686-9 ; Merzifonluoglu 2026 https://doi.org/10.1007/s10479-024-05918-5 |
| 독립수요 모멘트 기반 DRO를 별도 후보로 비교하되 고정 리드타임·독립성 전제 검증 | Jiang et al. 2026 https://doi.org/10.1287/opre.2024.1481 |
| 실제 서비스·비용으로 held-out 평가; 중간주기 긴급 기회와 달력 분리 | Schilling et al. 2022 https://doi.org/10.2196/29978 ; Mirjalili et al. 2022 https://doi.org/10.1111/trf.17080 |
| ML은 단순 정책·동적계획 대비 같은 계산예산에서 검증; 필요시 ETA 및 후보 평가만 담당 | Gijsbrechts et al. 2022 https://doi.org/10.1287/msom.2021.1064 ; Böttcher et al. 2023 https://github.com/INFORMSJoC/2022.0136 ; Gibbs & Candès 2024 https://jmlr.org/papers/v25/22-1218.html |
| PQR/SCMS로 외부 promise-error의 검증 가능성 검토; Intel은 수요·NESO는 예약 정보의 분리 검증, 완전한 자동차 인과검증 자료는 not found | https://www.theglobalfund.org/en/sourcing-management/price-quality-reporting/ ; https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data ; https://doi.org/10.1287/msom.2020.0933 ; https://www.neso.energy/data-portal/eac-br-auction-results |
