---
id: Q132-webgpt
question_id: Q132
domain: logistics
source: webgpt
title: 커버 기간(Reichweite)이 가장 짧은 부품 먼저 — 세트 완성과 부딪칠 때
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q132 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q132 연구 보고서 — 자동차 인바운드 물류의 재고 커버리지(Reichweite)와 키트 완성도 기반 배차

조사일: 2026-11-28 (KST). 일반 웹 검색으로 작성. Deep Research 미사용.

## 0. 요약 및 판정

**결론: 최소 재고 커버리지 우선(shortest-cover-first, 이하 SCF)은 유용한 부족 경보이지만, 보완재가 동시에 필요하고 트럭·도크·상류 생산 능력이 공유되는 시스템에서는 정지 비용을 최소화한다는 보장이 없다. 키트 완성도 기반 우선순위가 정지를 줄일 수 있는 명확한 구조적 조건이 있지만, 단순한 완성 키트 수의 탐욕적 극대화도 일반적으로 우월하지 않다. 따라서 TAKT에서는 SCF를 버리거나 무조건 채택하지 말고, 기존 배차 → SCF → ETA 보정 SCF → 키트 완성도 → 배차 묶음의 반사실적 정지·지각 감소 순으로 분리 검증한다.**

- **확립된 사실:** SAP의 Reichweite는 자재별 재고가 수요를 감당할 수 있는 기간이다. 재고만 포함하는 방식과 예상 입고를 포함하는 방식이 다르다. SAP 공식 문서: https://help.sap.com/docs/SAP_ERP/66326f67e0e1416d83c0fdfa4060189d/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US
- **확립된 모형 결과:** 여러 부품이 동시에 필요하면 조립 가능 수량은 각 부품의 BOM 환산 가용수량 중 최소값이다. 공유 부품을 완성 가능한 주문에 먼저 배정하는 ATO 연구는 특정 제품·비용 구조에서 기존 배정법보다 유리함을 보였다. 그러나 이는 동일한 운송 자원을 두고 경쟁하는 차량 배차에 관한 일반 정리가 아니다. Lu, Song & Zhao (2010), Operations Research 58(3), 691–705: https://doi.org/10.1287/opre.1090.0785 ; SAP ATO: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/cd90b853ff98b44ce10000000a174cb4.html
- **현장 관행·관련 연구:** 부품별 부족 위험, 생산 순서, 운송 주기, 입고·수용 능력을 함께 관리한다. Fathi & Ghobakhloo (2020), Sustainability 12(16), 6669는 부족·슬랙을 포함하는 사내 물류 우선순위 휴리스틱을 제안했다. Zhou & Zhao (2023), Knowledge-Based Systems 264, 110367은 조립 소요 비율을 고려하는 허브 밀크런을 연구했다. https://doi.org/10.3390/su12166669 ; https://doi.org/10.1016/j.knosys.2023.110367
- **직접 실증:** 질문과 정확히 같은 다단계 자동차 인바운드 네트워크에서 SCF와 키트 완성도 기반 트럭 배차를 같은 수요·시드로 비교하고 재료 부족 정지 시간을 보고한 공개 논문 또는 공개 원자료: **not found**. 정지 시간 감소율·증가율의 보편적 범위: **not found**. 아래 수치들은 관련 연구의 범위이지 Q132의 효과 크기가 아니다.
- **프로젝트 제안:** 완성도는 현재 상태를 나타내는 지표로, 배차의 가치는 배송했을 때 추가로 예방하는 정지 시간과 지각 비용으로 정의한다. 즉, 이미 부족한 자재를 찾아내는 문제와 희소한 트럭 시간을 어디에 쓸지 결정하는 문제를 분리한다.

### 조사 범위와 근거 등급

영어·독일어 검색어: range of coverage, Reichweite, Fehlteile, Materialversorgung, Priorisierung, shortest cover, least slack time first, automotive inbound logistics, assembly line feeding, parts ratio, supply hub, no-holdback, first-ready first-serve, assemble-to-order, component expediting, synchronized milk-run, common random numbers. 출판사·공식 기술 문서·저자 소속기관·공개 데이터 저장소를 우선했다. 접근된 원문으로는 Fathi & Ghobakhloo의 논문 PDF, Plambeck & Ward의 논문 PDF, Klug의 논문 PDF, Ehrlichman & Henderson의 WSC 논문 PDF, Duke의 NHB 논문 기록, Ghent의 데이터 등록 기록, Stockpyl 및 OR-Tools 공식 문서가 있다. 일부 출판사 URL 및 PDF 화면 조회는 403/429/cache miss가 발생했다. 접근 가능한 검색 색인에 노출된 저자 초록·논문 본문과 기관 기록을 구분하여 사용했고, 읽지 못한 표·정리의 수치를 보충하지 않았다. 모든 외부 근거는 아래 절에 URL을 함께 적었다.

근거 등급: A = 공식 정의 또는 명시된 가정 아래의 수학적 결과; B = 관련 문제의 원논문·실제 사례; C = 저자/업체 인터뷰 등 현장 보고 또는 초록 수준 근거; P = 본 보고서의 프로젝트 제안·수학적 예시(외부 실증 아님). 내부 프로젝트 조건은 질문 및 프로젝트 제공 00-PROJECT-BRIEF.md에 따른다. 내부 자료에는 공개 URL이 제공되지 않았으므로 외부 검증과 혼동하지 않는다.

## 1. (a) 운영 정의: 무엇을 언제 결정하는가

### 1.1 범위와 단위

대상은 허브/부품 공급사/부품 공장/조립 공장 사이를 이동하는 트럭의 배차와 적재 묶음 결정이다. 공장 내 작업자 피킹 방식 변경이나 물리적 키팅 설비 도입 자체는 대상이 아니다. 질문에서 주어진 1틱은 30초이고, Leipzig 기준판 길이는 내부 브리프상 24,780틱(약 8.604일)이다. 타 판은 해당 판의 확정 길이를 그대로 사용한다. 1시간 = 120틱, 1일 = 2,880틱이다. 물리적으로 같은 트럭에 모든 부품을 실을 필요는 없으며, 핵심은 해당 배치 시작 이전에 모든 필수 부품이 사용 가능한 장소에 함께 존재하는 것이다.

| 기호 | 정의 | 단위 |
|---|---|---|
| t, H | 현재 결정 틱, 시뮬레이션 종료 경계 | tick |
| p, i, j | 공장/수요 지점, 품목, 작업지시 또는 배치 | ID |
| I_{pi}(t) | 현재 공장 p에 사용 가능한 품목 i 실재고(확정 예약분 차감 여부는 기존 엔진과 일치) | 개 |
| b_{ji} | 작업지시 j의 한 배치를 시작하기 위한 품목 i 수량 | 개/배치 |
| Q_j, d_j, C_j | 작업지시 수량, 납기, 완료 틱 | 개, tick, tick |
| D_{pi}(t,u) | t부터 u까지 알려진 생산계획이 요구하는 품목 i 누적 수량 | 개 |
| R_{pi}(t,u) | t 시점에 확정/예측된 입고 중 u까지 사용 가능하다고 판단되는 누적 수량 | 개 |
| a, q_{pi}(a), A_{pi}(a) | 후보 운송 계획, 그 계획으로 전달되는 수량, 하역 완료 예상 시각 | ID, 개, tick |
| L_{pi}(a) | 후보 a 결정 이후 실제 사용 가능까지의 예상 지연 | tick |
| c_p | 공장 p의 재료 부족 정지 단가 | 비용단위/tick |
| r_j | 작업지시 j의 지각 단가 | 비용단위/(개·tick) |
| K | 완성 가능한 배치 수 또는 가상 키트 수 | 배치 |
| W | 배차 평가의 예측 구간 길이 | tick |

결정 시각은 기존 배차기가 다음 합법적 운송 계획을 선택하는 이벤트를 사용한다. 빈차 발생, 기존 투어 완료, 긴급 재계획 등 실제 엔진 트리거를 그대로 유지한다. 실험에 앞서 실제 코드에서 이벤트 순서를 확인해야 한다. 본 보고서는 코드 경로·함수명을 확인하지 않았으며 존재를 추정하지 않는다.

### 1.2 결정 시점의 정보 집합 F_t

| 정보 | 사용 범위 | 주의 |
|---|---|---|
| 공장별 현재 품목 재고·예약 | 허용 | 불량·잠금 재고를 가용으로 세지 않음 |
| 알려진 작업지시, BOM, 배치 수량, 납기, 생산 가능 시간 | 허용 | 미래 작업지시가 이미 발표됐을 때만 사용 |
| 트럭 위치, 잔여 운전시간, 적재량, 이미 배정된 배송, 도크 큐 | 허용 | 하역 완료 전 재고에 포함하지 않음 |
| 공급사 및 상류 공장의 알려진 출하 가능량·생산 예정 | 허용 | 미래 완료를 확정 재고로 잘못 합산하지 않음 |
| 확정 출하/ASN 및 ETA, ETA 불확실성 모형 | 허용 | 확정·예상·미확정 입고 구분 |
| 향후 난수에 따른 실제 교통, 아직 발표되지 않은 수요, 장애 종료시각 | 금지 | oracle 진단 실험 외에는 참값 미리 조회 금지 |

SAP PP/DS의 자재 가용기간은 재고, 필요량, 입고 범주 선택에 따라 계산되고, 경보 우선순위에 활용된다. 실제 배차가 이용 가능한 정보로 계산해야 한다는 설계 근거다. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/5632d7cbffa04b21be22106e9a212038/97484d507008937de10000000a44176d.html?locale=en-us

독일 제조사 실측 연구에서도 수요 호출, 운송 주기, 차량 추적 정보 지연이 구분된다. Klug (2023), Naval Research Logistics 70(2), 165–183: https://doi.org/10.1002/nav.22089 ; 공개 논문: https://www.econstor.eu/bitstream/10419/287872/1/NAV_NAV22089.pdf

### 1.3 혼동하지 말아야 할 세 가지 의사결정

1. 물리적 키팅: 여러 부품을 상자/용기에 묶어 라인에 공급하는 방식.
2. 재고 배정: 동일 품목을 어느 주문에 예약·소비할 것인지 선택하는 방식.
3. 본 연구의 키트 기반 배차: 물리적 키트 작업이나 예약 제도가 없어도, 어느 운송 행동이 조립 가능 상태를 만드는지 계산하는 순위 정책.

실제 조립라인의 line stocking, kitting, sequencing 비교는 주로 취급·피킹·운송·재고 비용의 문제이며 본 질문의 3번과 동일하지 않다. Sali, Sahin & Patchong (2015; online 2014), International Journal of Production Research, 1439–1459: https://doi.org/10.1080/00207543.2014.944630 ; 관련 line feeding 최적화 논문: https://www.sciencedirect.com/science/article/pii/S0925527316000104

내부 브리프에서 공장 재고는 (공장, 품목) 단위 집계이며 입고 이후 로트 정체성이 없다. 따라서 키트는 기존 재고를 실제로 특정 작업에 예약하는 새 물리 기능이 아니라, 현재 순서/BOM으로 중복 없이 계산한 가상 생산가능성으로 시작한다. 재고 배정 방식 변경은 별도 실험으로만 한다.

## 2. (b) 표준 방법과 수식

### 2.1 정적 재고 커버리지(SCF)

SAP LIS의 수량 기준 재고 커버리지 공식은 다음과 같다(공식 기술 정의, A).

$$
RC_i = \frac{\text{stock quantity}}{\text{average daily usage}}
$$

출처: https://help.sap.com/docs/SAP_ERP/0fdc23a7692c4198808a075443509bcb/1312c453f57eb44ce10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=6.18.latest

이를 TAKT의 틱 단위로 이식하면

$$
RC^{static}_{pi}(t)=\frac{I_{pi}(t)}{\widehat{\mu}_{pi}(t)}
$$

여기서 $\widehat{\mu}_{pi}$는 품목 i의 계획 또는 과거 일정 기반 소비율(개/tick)이다. 결과 단위는 tick. 양의 수요율에 대해서만 나누며, 알려진 미래 수요가 없는 경우 +∞ 또는 NO_KNOWN_DEMAND로 표현한다. 현재 미충족 필요량이 있으면 0으로 처리한다. 소비율이 없거나 정보가 누락된 경우 UNKNOWN으로 구분한다. 재료 부족으로 생산이 멈춘 동안 관찰된 실제 소비량이 0이 되더라도 수요가 사라진 것은 아니므로, 기아로 인한 소비 감소가 커버리지 증가로 오인되지 않게 한다(프로젝트 설계).

$$
a^{SCF}(t)=\arg\min_{a\in\mathcal A_t}\min_{(p,i):q_{pi}(a)>0}RC^{static}_{pi}(t).
$$

이 식은 후보 묶음 내 한 품목의 낮은 커버리지로 묶음 전체가 앞설 수 있는 단순 SCF 비교팔이다. 순위가 같으면 기존 배차 tie-break를 그대로 적용한다. 실제로 긴급 수요가 여러 품목이면 0점 동률이 집중되므로 순위 분포 및 tie-break 영향도 함께 기록한다.

SAP MRP 문서는 계획 커버리지와 실제 커버리지, 재고만 포함한 공급가능일수와 입고 포함 공급가능일수를 서로 구분한다. SAP가 SCF 배차의 전역 최적성을 보증하는 것은 아니다. https://help.sap.com/docs/SAP_ERP/85d3fce10e264972a0155c8b46ecf93b/87aace5314894208e10000000a174cb4.html?locale=en-US&version=LATEST

### 2.2 시간대별 계획 소비 및 ETA를 반영한 coverage/slack

다음은 SAP의 stock days' supply/receipt days' supply 개념을 틱 기반 배치 수요에 적용한 본 보고서의 정의다.

$$
B_{pi}^{0}(u\mid t)=I_{pi}(t)+R_{pi}(t,u)-D_{pi}(t,u)
$$

$$
\tau_{pi}(t)=\inf\{u\geq t: B_{pi}^{0}(u\mid t)<0\}
$$

$$
RC^{receipt}_{pi}(t)=\tau_{pi}(t)-t.
$$

- D는 현재 알려진 생산계획의 필요량을 누적한다. 이미 부족해 시작하지 못한 배치의 미충족 필요량도 포함한다. R은 확정·신뢰 가능 입고를 시간순으로 포함하고, 아직 선택되지 않은 현재 후보 a는 제외한다.
- B는 가상 계획 수지이며 음수가 될 수 있지만, 실제 창고 재고가 음수라는 뜻은 아니다. 같은 틱의 하역 완료와 생산 시작 순서는 기존 엔진과 같게 맞춘다.
- 예측 구간 끝까지 부족이 없으면 RC가 무한이라는 실증적 결론이 아니라 우측 검열(known coverage ≥ W)이다. 충분한 정보가 없으면 UNKNOWN.
- 현재 수요를 만족하지 못하면 RC=0. 입고가 뒤늦게 부족을 해결해도 최초 부족 시각은 지워지지 않는다.

후보 ETA를 $\widehat A_{pi}(a)=t+L_{pi}(a)$라 할 때,

$$
s_{pi}(a,t)=\tau_{pi}(t)-\widehat A_{pi}(a)=RC^{receipt}_{pi}(t)-L_{pi}(a)
$$

를 공급 슬랙(slack, tick)으로 둔다. 음수이면 최초 예상 부족 시각보다 늦고, 양수이면 그 시간만큼 여유가 있다. 가장 작은 슬랙은 긴급 경보로 쓸 수 있으나 이미 공급 불가능한 건, 부분 수량, 보완재, 다른 공장에 대한 기회비용은 이 값만으로 구별할 수 없다. 미래 ETA의 분포를 갖는 경우 $\Pr(A_{pi}(a)>\tau_{pi}\mid\mathcal F_t)$도 기록한다. 확률은 실제 오차 데이터로 보정할 때만 활용하고 임의 분포를 현장 실측처럼 취급하지 않는다.

공식 개념 출처: https://help.sap.com/docs/SAP_ERP/66326f67e0e1416d83c0fdfa4060189d/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US ; https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/5632d7cbffa04b21be22106e9a212038/97484d507008937de10000000a174cb4.html?locale=en-us

관련 원논문: Masood Fathi & Morteza Ghobakhloo (2020), Sustainability 12(16), 6669, 식 (9), (10). 논문은 주기별 사내 운송에서 네 우선순위(critical part first, least slack time first, greatest upper bound first, first-part first-served)를 사용했다.

$$
CN(i)=\frac{\sum_{c=1}^{C_{\max}}d_{ic}-\sum_{c=1}^{C_{\max}}P_{ic}}{\sum_{c=1}^{C_{\max}}d_{ic}+1},
\qquad
PV(i)=\frac{d_{ic}}{IL_{ic}}
$$

$d_{ic}$는 주기 c의 수요량, $P_{ic}$는 그 주기에 이미 공급된 수량, $IL_{ic}$는 가용 재고량, $C_{\max}$는 최대 주기 수이다. 논문에서 PV는 값이 클수록 우선한다. 수요를 고정 주기 동안 발생하는 소비량으로 보면 PV는 커버리지의 역수에 해당한다. 다만 이 논문의 알고리즘은 네 단계 우선순위와 적재·재고 제약을 묶은 것이고, SCF 단독 성능이나 키트 배차와의 비교가 아니다. 논문 식 (11)의 GUBF 해석은 본 실험에 사용하지 않는다. 출처: https://doi.org/10.3390/su12166669 ; 확인한 PDF: https://pdfs.semanticscholar.org/fd54/6854ae2025c1da6280624d098e3f9560b69f.pdf

### 2.3 BOM 완성도와 조립 가능한 배치 수

고정된 단일 제품의 배치 j가 요구하는 BOM을 $\mathbf b_j$라 하고, $b_{ji}>0$인 자재만 대상으로 한다. 조립이 즉시 가능하려면

$$
F_j(\mathbf I_p)=\mathbf 1\{I_{pi}\ge b_{ji}\quad\forall i:b_{ji}>0\}
$$

이다. 같은 종류의 배치를 반복해서 생산할 때 재고로 조립 가능한 최대 배치 수는

$$
K_j(\mathbf I_p)=\min_{i:b_{ji}>0}\left\lfloor\frac{I_{pi}}{b_{ji}}\right\rfloor.
$$

$K$의 단위는 배치이며, 이는 모든 부품이 동시에 필요하다는 제약에서 바로 도출된다. $K$는 설비 가용성·실제 생산 능력·수요량을 무시한 재고 상한이므로 실제 생산량과 동일하지 않다. SAP ATO에서 주문 확약량이 최소 가용 부품량, 확약일이 마지막 부품의 가용일에 의존한다는 공식 설명과 일치한다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/cd90b853ff98b44ce10000000a174cb4.html

정확한 부족 집합:

$$
M_j(t)=\{i:I_{pi}(t)<b_{ji}\},\qquad
e_{ji}(t)=[b_{ji}-I_{pi}(t)]^+.
$$

$[x]^+=\max(0,x)$. 결품 종류 수 $|M_j|$와 부족 수량 벡터 e를 별도로 계측한다. 90%의 품목이 갖춰졌더라도 남은 부품 하나가 필수라면 배치를 시작할 수 없다.

운송 a가 같은 시점까지 사용 가능하게 만드는 수량 벡터 $\mathbf q_a$에 대해

$$
\Delta K_j(a)=K_j(\mathbf I_p+\mathbf q_a)-K_j(\mathbf I_p)
$$

를 정의할 수 있다. 실제 우선순위 계산에는 현재 재고가 아니라 ETA 시점의 예측 잔여 가용량과 이미 확정된 입고를 사용한다.

단순 예: 재고 A=0, B=0, BOM=(1,1). A만 1개 운송해도 $\Delta K=0$, B만 1개도 0, 둘이 모두 도착하면 $\Delta K=1$. 즉 각각의 가치 합과 조합 가치가 일치하지 않는다. 다음 상호작용 항이 양수인 경우가 존재한다.

$$
\Gamma(a,b)=K(\mathbf I+\mathbf q_a+\mathbf q_b)-K(\mathbf I+\mathbf q_a)-K(\mathbf I+\mathbf q_b)+K(\mathbf I)>0.
$$

이는 출처의 효과 크기가 아니라 본 보고서의 산술적 반례다. 논리적 결과로, 단독 점수 0인 후보를 무조건 제거하면 실제 유효한 운송 묶음을 놓칠 수 있다.

### 2.4 다품종·공유 부품에서 이중 계상 금지

제품/배치 종류가 여러 개이면 각 작업의 $K_j$를 합산할 수 없다. 동일 부품을 두 작업에 동시에 써버리는 오류가 있기 때문이다. 일정 변경이 허용되는 별도의 근사 문제라면 가용량 $\widetilde I_i$, 남은 주문 배치 수 $n_j$에 대해

$$
\max_{\mathbf x}\sum_j w_j x_j,
\quad
\sum_j b_{ji}x_j\le\widetilde I_i\ \forall i,
\quad 0\le x_j\le n_j,\quad x_j\in\mathbb Z.
$$

여기서 $x_j$는 충족 가능한 배치 수, $w_j$는 배치당 평가 가중치이다. 비용단위/배치이면 목적함수는 비용단위이고, $w_j=1$이면 단순 배치 수다. 이는 시간과 공장 용량을 제외한 다차원 정수 배낭형 근사이다. 실제 고정 생산순서에서는 먼저 도착한 배치, 또는 엔진의 실제 선택 규칙에 따라 순차 차감해야 하며, 자유롭게 $x_j$를 최적화한 결과를 배차 효과로 착각하면 안 된다.

Yalçin Akçay & Susan H. Xu (2004), Management Science 50(1), 99–116. 다부품·다제품 ATO의 주문기반 배정 문제를 다차원 배낭 문제로 모델링했고 NP-hard임을 보였다. 두 단계 확률적 정수계획으로 재고 보충과 배정을 함께 다룬다. 본 보고서 수식은 그 구조를 설명하는 간략한 자체 모형이며 논문 식의 그대로 전재가 아니다. https://doi.org/10.1287/mnsc.1030.0167

### 2.5 ATO의 NHB/FRFS: 가장 가까운 이론적 근거와 한계

Yingdong Lu, Jing-Sheng Song & Yao Zhao (2010), Operations Research 58(3), 691–705, No-Holdback Allocation Rules for Continuous-Time Assemble-to-Order Systems. 양의 조달 리드타임, 부품별 독립 base-stock 보충 정책 아래에서 NHB는 해당 주문을 즉시 완성할 수 있을 때만 부품을 배정한다. FCFS는 수요 발생 순서대로 개별 부품을 배정하는 비교 정책이다. 논문은 특정 성과지표 및 비용·제품 구조에서 NHB의 우월 조건을 도출하고 일반 구조에 대해서는 경계·근사를 제시한다. 출판사 및 소속기관의 초록을 확인했으며, 본문 전체의 개별 정리 번호 및 정량표: not found(이 세션의 원문 접근 제한). https://doi.org/10.1287/opre.1090.0785 ; https://scholars.duke.edu/publication/799600 ; https://research.ibm.com/publications/no-holdback-allocation-rules-for-continuous-time-assemble-to-order-systems

Jim (Junmin) Shi & Yao Zhao (2014), Operations Research Letters 42(6–7), 409–413. FRFS(first-ready first-serve)는 모든 부품이 갖춰진 주문 중 오래된 주문을 먼저 충족하는 NHB의 특수한 방식으로 설명된다. 논문 초록에 따르면 해당 모형의 NHB 하에서 부품 공용화 정도가 커지면 전체 제품 백오더와 보유 부품 재고가 거의 확실하게 감소하지만, 비용 대칭 조건이 없으면 평균 비용의 감소는 보장되지 않는다. 이는 재고 배정의 결과이지 트럭 배차의 정리나 정지 시간의 정량 결과는 아니다. https://doi.org/10.1016/j.orl.2014.06.001 ; https://www.sciencedirect.com/science/article/abs/pii/S0167637714000790

반대 방향의 이론도 있다. Erica L. Plambeck & Amy R. Ward (2007), Operations Research 55(3), 603–609는 긴급조달이 있는 특정 ATO 계열에서 최적 조립순서를 전제로 부품별 생산·긴급조달 제어가 분리될 수 있음을 증명했다. 무한기간 할인비용, 제품별 약정 리드타임 충족, 해당 비용 및 생산/긴급조달 구조를 전제로 한다. 공통 트럭과 도크, 생산정지 틱당 비용, 유한기간을 갖는 TAKT로 이 분리 정리를 그대로 옮길 수는 없다. 보완재라는 사실 하나만으로 모든 독립 부품 정책을 배제하는 것도 옳지 않다. https://doi.org/10.1287/opre.1060.0372 ; https://pubsonline.informs.org/doi/pdf/10.1287/opre.1060.0372

종합 문헌: Zümbül Atan, Taher Ahmadi, Clara Stegehuis, Ton de Kok & Ivo Adan (2017), European Journal of Operational Research 261(3), 866–879, Assemble-to-order systems: A review. ATO는 보충 정책과 재고 배정 정책을 함께 다루는 문제로 정리된다. https://doi.org/10.1016/j.ejor.2017.02.029

### 2.6 실제 운송에 가까운 연구

Binghai Zhou & Zhe Zhao (2023), Knowledge-Based Systems 264, 110367. 자동차 공급 허브에서 조립 비율과 다른 순서로 부품을 가져오면 일부 부품이 먼저 도착해도 나머지가 올 때까지 생산에 쓰지 못하는 문제가 발생할 수 있음을 문제 설정에 반영했다. 조립 소요 비율을 고려한 픽업 경로를 전기차 에너지·조기/지연 공급 비용으로 최적화한다. 논문에서 비교한 방법은 탐색 알고리즘으로, SCF 대 완성도 배차의 정지 틱 비교와는 다르다. 출판사 검색 색인에 공개된 초록·본문 일부를 읽었으며 전체 정량표 및 독립 실행 코드: not found. https://doi.org/10.1016/j.knosys.2023.110367 ; https://www.sciencedirect.com/science/article/pii/S095070512300117X

Reinhard Baller, Pirmin Fontaine, Stefan Minner & Zhen Lai (2022), Transportation Research Part E 163, 102734. 실제 자동차 공장의 1차 협력사 인바운드 계획에 저장 공간, 입고 능력, 배송 패턴, 적재율, 수요 충족 및 빈 용기 회수를 고려한 MILP를 제시했다. 공장 사이 트럭 운송에서 차량 제약과 입고 제약을 무시한 재고 순위만으로는 실행 가능한 계획을 확정할 수 없다는 관련 근거다. https://doi.org/10.1016/j.tre.2022.102734 ; https://portal.fis.tum.de/en/publications/optimizing-automotive-inbound-logistics-a-mixed-integer-linear-pr/

Florian Klug (2023; online 2022), Naval Research Logistics 70(2), 165–183. 독일 자동차 제조사 자료에 기반해 milk-run과 JIS 운송의 동기화를 분석하였다. 운송 네트워크 토폴로지와 관측 지연이 동기화에 영향을 주는 연구로, ETA와 시간대별 입고를 정책에 넣을 이유를 제공한다. 그러나 위상 동기화 지표를 곧바로 TAKT 정지 틱으로 환산하지 않는다. https://doi.org/10.1002/nav.22089 ; https://www.econstor.eu/bitstream/10419/287872/1/NAV_NAV22089.pdf

## 3. SCF가 정지를 늘리는 경우와 줄이는 경우 — 자체 재현 반례

### 3.1 SCF가 정지를 증가시키는 명시적 사례 U1

가정: 독립된 공장 X와 Y, 공장마다 1틱당 최대 1배치, 부족 시 대기 수요가 계속 존재. 하역 완료가 같은 틱의 배치 시작보다 먼저 일어난다. 관측 구간은 틱 0~10(11틱)이다. X는 A와 B 각 1개가 있어야 배치 가능하며, Y는 C 1개와 충분한 다른 부품이 있어야 배치 가능하다. 트럭은 한 번에 A 또는 C 중 한 품목 묶음만 나를 수 있다. 첫 배송은 틱 1, 두 번째 배송은 틱 5에 완료된다. 두 운송의 비용·차량 점유시간은 동일하고 B는 별도로 틱 10에 확정 입고된다. t=0에 다음 정보를 모두 알 수 있다.

| 공장 | 재고/필요량 | 고정 입고 | SCF 입력 |
|---|---|---|---|
| X | A=0, B=0; 1개/배치씩 필요 | B가 틱 10에 충분히 입고 | A=0틱 |
| Y | C=1; 1개/배치 필요 | C는 선택 운송으로만 입고 | C=1틱 |

A, C 운송 수량은 각각 10개로 동일하다. A를 먼저 보내면 X의 B 부족 때문에 10틱 동안 아무 효과가 없다. Y는 틱 0의 재고를 소진하고 틱 1~4 동안 정지한다. C를 먼저 보내면 Y는 틱 1 이후에도 생산 가능하며, A를 틱 5에 보내도 X의 최초 배치 시작은 틱 10으로 동일하다.

| 팔 | X 정지 틱 | Y 정지 틱 | 총 공장-정지 틱 |
|---|---:|---:|---:|
| SCF: A→C | 10 | 4 | 14 |
| 키트·예방정지: C→A | 10 | 0 | 10 |

정지 단가가 동일하면 SCF에서 4 공장-틱, 즉 2 공장-분의 추가 정지가 발생한다. 동일 트럭 운송 수량·운송 순서를 바꿔 발생한 산술적 차이이며 현장 실측이 아니다. 이 반례는 'SCF가 항상 정지를 최소화한다'는 일반 명제를 반증한다. 같은 원인으로 상류에 일찍 공급했지만 상류 산출물이 downstream에서 다른 부품을 기다리는 경우에도 국소 재고의 긴급성과 최종 조립의 긴급성이 불일치할 수 있다.

### 3.2 단순 키트 수 우선이 SCF보다 나쁜 사례 U2

이번에는 X의 A=0, B는 충분, Y의 C=6 및 보완재 충분. 두 공장 모두 매 틱 1배치씩 수요가 존재한다. A를 보내는 운송은 4개, C 운송은 10개이며 각 계획은 같은 트럭 시간을 점유하고 각각 적재 가능하다. 첫 배송 틱 1, 두 번째 틱 5. 추가로 X의 A는 틱 5에 확정된 별도 입고가 충분히 있다. 구간 0~10.

| 정책 | 첫 선택 근거 | X 정지 틱 | Y 정지 틱 | 합계 |
|---|---|---:|---:|---:|
| SCF: A→C | A의 재고 커버리지 0, C는 6 | 1 | 0 | 1 |
| 정적 완성 키트 증가량: C→A | C 운송은 10개 배치분, A는 4개 배치분 | 5 | 0 | 5 |

A의 4개를 틱 1에 받으면 틱 1~4에 사용할 수 있다. A를 나중에 보내면 틱 0~4에 정지한다. Y는 C를 틱 5에 받아도 부족이 발생하지 않는다. 따라서 단순히 추가 가능한 키트 수가 많다고 긴급한 배송은 아니다. 모든 정지 단가를 동일하게 해도 이 결과가 성립한다. 시급성·수량·실제 예상 입고가 포함된 키트 기반 예방정지 모형은 U2에서 A를 선택해야 한다. 이 역시 자체 구성 사례이며 외부 효과 크기와 무관하다.

### 3.3 우열이 달라지는 조건

| 조건 | 예상 구조적 효과(P: 가설) |
|---|---|
| 단일 제품, 일정한 BOM과 소비율, 단일 최저 재고 부품만 부족, 충분한 배송량, ETA/차량 비용 유사 | SCF가 실제 병목과 일치하기 쉬움 |
| 두 종류 이상 동시 부족, 다른 결품의 ETA가 더 늦음 | 먼저 도착하는 비병목 결품의 정지 예방 기여가 0일 수 있음 |
| 품목·공장별 운송 시간 및 도크 대기 상이 | 커버리지와 도착 슬랙의 순위가 달라질 수 있음 |
| 상류 생산 및 하류 조립이 연쇄됨 | 상류 배송의 효과는 생산 리드타임과 후속 배송까지 평가해야 함 |
| 여러 제품이 같은 부품 사용, 납기·정지 단가 상이 | 즉시 완성 가능 주문만 탐욕적으로 선택하면 더 중요한 미래 수요를 해칠 수 있음 |
| 불확실한 수요 또는 ETA, 긴 평가 구간 | 키트 예측의 오차가 누적될 수 있으며 SCF의 단순성이 장점일 수 있음 |

이 표는 앞의 수식과 ATO 문헌의 한계에 따른 검증 가능한 가설이지 공장 간 효과가 측정됐다는 뜻이 아니다. 근거: https://doi.org/10.1287/opre.1090.0785 ; https://doi.org/10.1287/opre.1060.0372 ; https://doi.org/10.1016/j.knosys.2023.110367 ; https://doi.org/10.1002/nav.22089

## 4. (c) 공개된 정량값과 전이 조건

### 4.1 직접 비교와 관련 정량값을 분리한 표

| 연구·자료 | 보고된 값 | 측정/실험 조건 및 원래 분모 | TAKT 전이 가능성 | 원문 URL |
|---|---|---|---|---|
| SCF 대 키트 완성도, 동일 자동차 인바운드 배차 및 재료정지 시간 | not found | 직접 비교 데이터 없음 | 효과 크기 인용 불가 | 검색 범위는 0절; 해당 공개 원자료 not found |
| Fathi & Ghobakhloo, 2020, Sustainability 12(16), 6669 | 27개 인스턴스 중 총비용 동일 19개, CPLEX보다 낮은 해 4개; CPLEX 시간 제한 2시간 | 9개 크기별 문제 × 3개 최대 방문 횟수; 논문 §6 Table 2, 방문 비용+재고 보유비; CPLEX는 제한시간 내 찾은 해 | 다단계 우선순위·적재 제약의 구현성 참고. SCF 단독/정지 틱 개선 수치 아님 | https://doi.org/10.3390/su12166669 ; https://pdfs.semanticscholar.org/fd54/6854ae2025c1da6280624d098e3f9560b69f.pdf |
| 같은 Fathi & Ghobakhloo의 Table 2 | 표에서 휴리스틱 실행시간 0.44~1.23초 | MATLAB R2019b, Intel Core i5 2.4GHz, RAM 8GB, n=10~110인 표본, 27개 표 행의 최솟값·최댓값 | 단순 휴리스틱의 계산 비용 비교 참고만 가능; TS DES 성능 아님 | https://doi.org/10.3390/su12166669 |
| Klug, 2023, Naval Research Logistics 70(2), Table 2, §4.1 | 계획 밀크런 주기 7.85h; 실측 지역 공급사 평균 7.81h, 표준편차 0.80h | 독일 자동차 제조사의 4개 지역 공급사 밀크런, 12개 밀크런 중 한 경로 상세 분석; TMS 자료 기반 | 지역 공급사 반복 입고 간격 민감도 설계. 7.81h는 왕복/운송 주기이지 개별 편도 리드타임이나 권장 커버리지 아님 | https://doi.org/10.1002/nav.22089 ; https://www.econstor.eu/bitstream/10419/287872/1/NAV_NAV22089.pdf |
| 같은 Klug, Table 2 및 5 | 상류 C-supplier 운송 주기 평균 67.2~204.0h, 표준편차 18~177h; 지역 A-supplier JIS 운송 주기 평균 0.35h, 표준편차 0.07h | 밀크런 상류 지역·국내·국제 구분; JIS 별도 네트워크에서 12개 지역 JIS 공급사 | 공급 유형을 구분해야 함. 8.6일 판에서 장주기 공급은 초기 파이프라인과 종료 경계 민감도가 특히 크므로 실측을 복사하지 않음 | https://doi.org/10.1002/nav.22089 |
| 같은 Klug, Table 3 및 §4.1.2 | 추적 정보/제어 갱신 지연 33분(0.55h) | 해당 업체의 밀크런 추적 체계 | 관측 지연 stress test의 사례값. TAKT 센서 지연 실측 아님 | https://doi.org/10.1002/nav.22089 |
| Baller et al., 2022, Transportation Research Part E 163, 102734 | 기존 대비 비용 30% 초과 절감, CO₂ 2/3 초과 절감 | 공동 저자 Pirmin Fontaine의 소속 대학 발표, 실차 공장 사례의 전체 계획 MILP 대비 기존 상태 | 모델 전체의 개선 사례이며 SCF/키트의 차이도 아니고 라인 정지 감소율도 아님 | https://doi.org/10.1016/j.tre.2022.102734 ; https://www.ku.de/en/wfi/loa/news/news-reading-view/neue-publikation-1-1-1-1 |
| D. Müllerklein, P. Fontaine & F. Ostermeier, 2022, Computers & Industrial Engineering, 108288 | 균등화 생산순서 사용 시 동일 작업 그룹화 대비 라인 공급비용 최대 18% 증가 | 1차 협력사 혼류 조립라인 사례, 공급 방식 선택과 조립 순서의 통합 최적화; 제품 믹스에 따라 달라짐 | 작업 순서에 따라 부품별 소비 시점이 달라지는 근거. 정지 틱 효과는 not found | https://doi.org/10.1016/j.cie.2022.108288 ; https://www.sciencedirect.com/science/article/pii/S0360835222003527 |
| BMW Spartanburg 현장 인터뷰, Automotive Logistics, 2023 | 일부 지역 JIS 공급: 공장 재고 약 3h, 호출~라인 배송 3~8h, 트럭 내 재고 추가 1~2h, 전체 공급망 커버리지 평균 약 18h | 약 30mile 이내 JIS 공급사, BMW 물류 담당자 인터뷰; 품목군·호출별 차이 | C등급 실무 참고. 공장 재고와 운송중·공급사 재고를 구분. BMW 전체 판의 기본값으로 채택 금지 | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| BMW Spartanburg 공식 공장 소개 | 차량 조립에 약 20,000개의 부품, 600개 초과 공급사, 하루 약 1,300대 트럭 운송 | 공장 소개의 물류 규모(웹페이지 기재 시점의 지표) | 현실 규모의 참고만 가능; 내부 BOM, 시드별 수요, 차량 배차 원자료는 not found | https://www.bmwgroup-werke.com/spartanburg/en.html |

주의: Fathi 논문 §6은 27개 인스턴스를 명시하지만 후속 재고비용 설명 일부에는 29개라는 다른 분모가 등장한다. 원문의 27개 총비용 비교와 Table 2를 사용하고 그 불일치가 있는 재고비용 일치율은 인용하지 않았다. 또한 위 표에서 수치가 다른 목적함수(정지, 운송비, 재고비, CO₂, 위상 동기화)에 관한 경우를 하나의 개선율로 합치지 않는다.

Müllerklein 논문의 저자는 확인한 서지 레코드의 이니셜 표기(D. Müllerklein, P. Fontaine, F. Ostermeier)를 사용하였다.

### 4.2 30초 틱으로의 환산(산술값)

| 관측/인터뷰값 | 환산값 |
|---|---:|
| 7.85h 계획 운송 주기 | 942틱 |
| 7.81h 실측 평균 운송 주기 | 937.2틱 |
| 0.80h 표준편차 | 96틱 |
| 0.35h 지역 JIS 주기 | 42틱 |
| 0.07h 표준편차 | 8.4틱 |
| 33분 관측 지연 | 66틱 |
| 3h 현장 재고 커버리지 | 360틱 |
| 3~8h 호출 구간 | 360~960틱 |
| 18h 전체 공급망 커버리지 | 2,160틱 |

출처는 위 Klug(https://doi.org/10.1002/nav.22089) 및 BMW 담당자 인터뷰(https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032). 평균과 표준편차는 실수 틱으로 나타낸 통계량이며 실제 엔진 이벤트 시각을 정수화할 때는 기존 반올림 규칙을 사용한다. 표준편차를 상하한으로 해석하지 않는다. BMW JIS의 18h를 공장 내부 재고 18h로 입력하지 않는다.

Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Asan 및 Spartanburg 각 공장의 품목별 최소·목표 커버리지, 공급 순위 규칙, 정지 원인과 배차의 연결 데이터, 동일 조건 SCF 대 키트 실측 효과: **not found**. 따라서 판별로 이미 정의된 실제 배차와 재고 조건을 기준으로 실험하며, 부족 빈도와 운송 리드타임은 엔진 자체 측정 자료를 먼저 사용한다.

## 5. (d) 공개 데이터, 벤치마크 및 코드

| 자원 | 공개 범위/라이선스 | 재사용 방향 | 한계 |
|---|---|---|---|
| E. O. Adenipekun, V. Limère, N. Schmid (2026), Mendeley Data v1, Jointly optimizing assembly line feeding and supermarket layouts. https://doi.org/10.17632/tjfdttxvd5.1 ; https://data.mendeley.com/datasets/tjfdttxvd5/1 ; 기관 등록 https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY | Ghent University 기록상 CC BY 4.0, CSV, 36개 합성 인스턴스; 7개 작업장, 49~74 부품, 19~35 품목군. Input 및 최적화/휴리스틱 Output | BOM·부품군·공급 빈도·운송거리·비용 구조의 별도 검증판 생성에 후보 | 실제 OEM 공급 트럭 이벤트 로그 아님. 다운로드 파일의 개별 필드/실제 수요 순서까지 검증하지 못함 |
| Lawrence V. Snyder, Stockpyl (2023), https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/ ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html | PyPI 표기 MIT. 공식 튜토리얼의 BOM 및 다단계 재고 모형·기간별 상태 기록 | 4노드, 복수 선행 노드의 조립 BOM 예제로 재고 차감 및 입고 순서 단위검증 | 트럭 경로, 도크, 운전자 휴식과 우리 정지 장부는 직접 구현해야 함 |
| Google OR-Tools, https://github.com/google/or-tools ; https://github.com/google/or-tools/blob/stable/LICENSE ; https://developers.google.com/optimization/routing/cvrp ; https://developers.google.com/optimization/routing/vrptw | Apache-2.0 코드, 공개 CVRP/VRPTW 예제 | 적재·용량·도착 시간창이 들어간 소규모 후보 계획 최적화 및 검증 oracle | 조립 보완성, 재고 동역학, 운전자 법규의 별도 모델 필요 |
| Fathi & Ghobakhloo (2020) 알고리즘 1·2 및 Table 2, https://doi.org/10.3390/su12166669 | 논문 및 의사코드 접근 가능. MATLAB 원코드 및 모든 원인스턴스 재배포 조건: not found | CPF/LSTF를 독립적으로 재구현해 SCF 비교팔과 대조 | 논문 접근과 원코드 재사용 허락은 별개 |
| Klug (2023), https://www.econstor.eu/bitstream/10419/287872/1/NAV_NAV22089.pdf | 공개 논문 CC BY-NC 4.0, 표 2·3·5의 집계 통계 | ETA 지연·공급 유형별 주기 스트레스 테스트 | TMS 원시 이벤트 로그 및 해당 데이터의 상업적 사용 허락: not found |
| Zhou & Zhao (2023), https://doi.org/10.1016/j.knosys.2023.110367 | 논문은 적절한 기존 벤치마크 부족으로 자체 무작위 사례를 만들었다고 설명. 사례 파일·코드 공개 라이선스: not found | 공급 비율 연계 문제를 재현할 자체 합성판 설계 | 직접 SCF 비교 재현 불가 |
| 질문의 다섯 실제 공장 지리·운송·BOM·재고·실제 정지 로그를 결합한 공개 벤치마크 | not found | 내부 판·합성 검증판 사용 | 실제 공장에 대한 외적 타당성은 별도 검증 필요 |

공개 논문을 읽을 수 있다는 사실이 원자료나 코드의 복사·상업적 재사용 허락을 뜻하지 않는다. 재사용은 명시된 라이선스에 따라 저자 표시, 고지 및 조건을 충족해야 한다. 위 자료의 원본 파일을 이 보고서와 함께 복제하지 않았다.

### 5.1 Stockpyl에서 시작할 최소 독립 대조

공식 문서의 4노드 예제는 (3→2), (3→1), (4→1)이며 노드 1은 노드 3 및 4의 부품을 각각 1개 필요로 한다. 외부 수요 평균이 10인 Poisson 수요 예제로 소개된다. 공식 튜토리얼 설명과 코드의 일부 수치가 일치하지 않을 수 있으므로, 실험에는 실행할 스니펫 버전과 정확한 파라미터를 고정해야 한다. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

TAKT에서는 같은 네트워크로 일정한 수요와 결정론적 입고를 먼저 넣어, BOM 차감과 기아 시 실제 소비량이 0이라는 사실이 계획 수요를 제거하지 않는지를 확인한다. Stockpyl 결과를 TAKT 정지 비용의 독립 실측으로 취급하지 않는다.

## 6. 권고 정책 — 키트 완성도는 중간 지표, 목적은 예방 정지

### 6.1 비교 가능한 가벼운 점수

기존 엔진의 물류 적법성·적재 가능성 검사를 통과한 후보 집합을 $\mathcal A_t$라 한다. 트럭은 후보가 점유하는 총 시간 $T_a$ 동안 다른 운송을 할 수 없다. $T_a$에는 계획에 필요한 주행, 적재, 하역, 도크 대기, 필수 휴식 및 기존 시스템이 포함하는 점유 시간을 반영한다.

가벼운 키트 근사에서는 확정 입고와 계획 수요를 시간순으로 재생하여, 기존 생산순서 하에서 후보 a가 추가로 시작 가능하게 만드는 배치 수를 구한다.

$$
\Delta N_{\mathrm{start}}(a)=N_{\mathrm{start}}(a;t,t+W)-N_{\mathrm{start}}(0;t,t+W).
$$

$N_{\mathrm{start}}$는 예측 구간에 시작 가능한 배치 수(실재고를 순차 차감, 공유 부품 중복 금지)이다. 0은 현재 운송을 하지 않고 기존 확정 계획만 수행하는 비교 조건이다. 후보의 점수에 순수 키트 증가를 사용할 때도 시작 가능 시각과 납기를 같이 기록한다. 같은 배치가 양쪽 구간에 포함될 수 있으므로 순수 시작 건수 차이만으로 정지 시간 차이를 대신하지 않는다.

공장 p의 수요 존재, 설비가 자유로움, 자재 부족을 모두 충족할 때의 정지 지시함수:

$$
Z_p^a(u)=\mathbf1\{\text{수요 존재}\land\text{생산 시작 가능한 설비 상태}\land\text{필수 자재 부족}\}.
$$

$$
\Delta S(a)=\sum_{p}\sum_{u=t}^{t+W-1}\bigl(Z_p^0(u)-Z_p^a(u)\bigr).
$$

이 값의 단위는 공장-틱이다. 비용 가중값은

$$
V_S(a)=\sum_p c_p\sum_{u=t}^{t+W-1}(Z_p^0(u)-Z_p^a(u)).
$$

이는 현재 공장뿐 아니라 상류의 산출 및 하류에 도착하는 자재까지 예측할 수 있는 범위에서 함께 고려하는, 본 프로젝트에 제안하는 반사실적 점수이다. 단일 품목의 RC나 물량을 가치로 해석하지 않는다.

### 6.2 묶음·다중 행동 후보

선택 단위를 단일 품목이 아니라 합법적인 기존 tour bundle 또는 필요한 여러 배송의 작은 조합으로 유지한다. 2개 이상 결품이고 개별 운송의 $\Delta K$가 모두 0이면 다음을 확인한다.

- 기존 확정 입고만으로 완성 가능한 시점과, 현재 후보 및 추가 후보를 함께 반영할 때의 최초 완성 가능 시점.
- 누락 부품을 공급하는 후보의 실제 가능성(공급사 재고, 상류 생산 완료, 도크, 차량 및 운전시간 제약).
- 두 후보의 물량을 합산하되 같은 재고, 트럭, 시간 자원을 중복 사용하지 않음.
- 기한 내 완성이 불가능한 후보에는 별도 불가능 상태를 기록하되, 미래에 필요한 보충을 무조건 영구 제외하지 않음.

마지막 부품 도착 시각은 동일 배치에 필요한 수량이 모두 확보됐을 때

$$
T^{kit}_j(a)=\max_{i:b_{ji}>0} T_{ji}^{available}(a)
$$

로 나타낼 수 있다. 여기서 $T_{ji}^{available}$는 단순 차량 도착이 아니라 앞선 배치 소비를 반영한 충분 수량의 가용 시각이다. 공유 재고·가변 생산순서에서는 하나의 고정 max 식으로 전체 스케줄을 대체할 수 없으므로 상태 재생을 사용한다. SAP ATO의 마지막 부품 가용일 개념: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/cd90b853ff98b44ce10000000a174cb4.html

### 6.3 축약 장부 및 전체 장부

시간 t의 상태를 저장한 후, 동일한 예측 입력으로 후보 계획 a와 비교 계획 b를 동일 구간만 실행한다. b는 'hold' 또는 기존 배차기가 선택할 다음 행동이다. 두 기준은 혼동하지 않고 둘 다 계측한다.

$$
V(a;b)=\mathbb E\left[C_{red}(b)-C_{red}(a)\mid\mathcal F_t\right],
\qquad C_{red}=C_{stop}+C_{late,accrued}.
$$

$$
C_{stop}=\sum_{p}c_p\sum_{u=0}^{H-1}Z_p(u).
$$

장부 개선을 직접 목적에 포함하는 후보 순위는

$$
Score(a;b)=V(a;b)-\mathbb E[C_{own}(a)-C_{own}(b)+C_{inv}(a)-C_{inv}(b)\mid\mathcal F_t].
$$

$C_{own}$은 트럭 임금·유류·감가·기타 기존 운송비, $C_{inv}$는 재고 보유비이다. 단위는 비용단위. 운송 자원이 강하게 부족하면 단위 점유시간당 $V_S(a)/T_a$ 같은 비교 점수도 별도 팔에서 검증할 수 있다. 하지만 임의의 일정한 트럭 시간 가치를 더하거나 기존 임금 비용과 이중 차감하지 않는다. 후보가 점유하는 자원은 다른 운송의 기회비용을 야기하므로 공유 트럭·도크가 여러 개인 상황에서 단순 비율은 전역 최적해가 아니다.

비교 b를 hold로 둘 때에는 점수 계산용 국소 반사실과 실제 장기 미배차 정책을 혼동하지 않는다. 동일 구간, 동일 시각 상태, 동일 정보 및 이후의 동일한 대응 정책으로 평가한다. 평가 과정에서 실제 런의 미래 난수 참값을 미리 읽지 않는다. 예측용 난수는 실제 미래 시드와 분리한다.

### 6.4 유한기간 지각 장부의 편향 제거

질문의 원장 그대로라면

$$
C_{late,close}(H)=\sum_{j:C_j\le H}r_j Q_j[C_j-d_j]^+.
$$

종료시각 H에 아직 열려 있는 주문의 이미 경과한 지각 비용이 0인 문제가 있다. 예를 들어 동일한 10틱 지각을 가진 열린 주문과 완료 주문이 비용상 다르게 취급된다. 이를 고치지 않으면 키트 완성도가 높아져 지각 주문을 더 많이 마친 정책이 오히려 비용에서 손해를 보는 현상이 가능하다.

신규 평가용 누적 지각은 (종료 경계까지 경과한 비용만)

$$
C_{late,accrued}(H)=\sum_{j\in\mathcal J}r_jQ_j[\min(C_j,H)-d_j]^+.
$$

미완료이면 $C_j=+\infty$로 두고, $\mathcal J$는 동일한 외생 주문 코호트를 사용한다. 시작 전 이미 지각한 주문의 기초 부채가 비교 대상이면 기준시각 t0의 기초 발생분 $r_jQ_j[t_0-d_j]^+$를 각 정책에서 같은 방식으로 차감하고, 실행 전 완료 주문은 제외한다. 원 주문 전체 수량 기준을 유지하므로 부분 출고분을 비용에서 빼는 새로운 정책은 여기 포함하지 않는다. 틱 경계 규칙은 엔진의 닫힘 정의에 맞추고 d=H 및 C=H 경계 사례를 단위검증한다.

이는 우리 비용 정의로부터 도출한 회계 제안이다. 출처가 이를 자동차 업계 표준 요금으로 제시한 것은 아니다. 원 장부와 누적 장부를 동시에 기록하되 순위 정책은 현 시점 이후 예방 가능한 비용을 사용한다. 종료 후 미래에 더 발생할 지각까지 알 수 있는 것은 아니므로 terminal value의 추가 추정과도 구분한다.

정시율은 질문의 운영 정의를 유지한다.

$$
OTIF(H)=\frac{\#\{j:t_0\le d_j\le H,\ C_j\le d_j\}}{\#\{j:t_0\le d_j\le H\}}.
$$

분모가 0이면 NA, 미완료는 분자에 넣지 않는다. 실제 산업의 납품 단위 OTIF 또는 수량 가중 fill rate와 구분한다. 시드별 동일 외생 주문 집합인지 검증하며, 엔진 내부 생성 작업지시가 정책 때문에 달라진다면 외생 고객 주문 코호트를 별도로 고정한다. 기존 엔진의 OTIF는 그대로 저장한다.

## 7. (e) 재현 가능한 검증 계획

### 7.1 핵심 가설 및 팔

주가설 H1: 공유 운송자원이 제한되고 복수 결품이 존재할 때, 도착 및 보완성을 반영한 키트 기반 배차가 단순 SCF보다 재료 부족 정지 틱을 줄인다.

부가가설 H2: 확정 입고를 반영한 슬랙 방식은 정적 SCF보다 실현 가능한 긴급 수요를 더 잘 찾는다.

H3: 상류→하류 효과와 전체 장부를 반영한 제한된 재생 점수가 단순 키트 점수보다 정책 목표에 더 잘 부합한다.

| 팔 | 선택 점수 | 공통 통제 및 비고 |
|---|---|---|
| P0 | 현재 제품의 실제 배차 | sealed baseline, 어떤 정책인지 코드·설정으로 명시 |
| P1 | 정적 SCF | 현재 재고/계획 평균 소비량, 낮을수록 우선 |
| P2 | receipt coverage 및 도착 슬랙 | 확정 입고 및 후보의 ETA 사용, 가장 작은 슬랙 우선 |
| P3 | 시간대별 키트 완성도 | 동일 후보 묶음, 알려진 BOM·재고·입고 및 기존 생산순서, 추가 시작 가능 배치 및 완성 시각 사용 |
| P4 | 보완성 고려 예방정지/누적 지각 | 동일 구간의 반사실적 정지·지각 감소와 직접 비용으로 평가 |
| D1(진단만) | 복수 결품에서 2개 행동 조합 가치 | 개별 점수 0 후보 소거 문제를 확인 |
| D2(진단만) | 완전한 미래정보 oracle | 실제 배차 금지, 선택의 정보 손실 상한을 탐색 |

P3의 구현을 고정하려면 우선 $\Delta N_{\mathrm{start}}$가 큰 후보를 선택하고 동률은 다음 완성 가능 시각이 빠른 순, 그 다음 기존 tie-break로 한다. 수요가 없는 키트는 세지 않는다. P4에서 명확한 개선값이 없는 경우 hold가 실제 허용되는지 기존 엔진 계약을 먼저 확인한다. 기존 P0의 묶음 생성기, 배차 이벤트 시점, 후보 적법성, 생산 순서, 초기 상태, 비용단가, 도크 및 운전자 규칙은 모든 주요 팔에서 동일하게 유지한다. P4가 더 많은 후보를 생성하는 D1과는 구별한다.

### 7.2 3단계 실험 및 홀드아웃

| 단계 | 실행 내용 | 통과 기준 |
|---|---|---|
| 0. 계측/단위검증 | U1, U2 및 아래 7.3 사례; 현재 기준판에 계측만 켠 상태 | 산술 기대값 일치, 정책 변경 없는 P0의 비용·정시율·정지·상태 해시 일치 |
| 1. 개발/보정 | EU-LEIPZIG; 개발 시드 1001~1015 (제안) | W, ETA 추정, 계산 예산, 후보 조합 방식을 여기서만 선택. 기존 판정 계약 확정 |
| 2. 동결 비교 | EU-LEIPZIG 미사용 시드 2001~2030; 각 팔 30짝(제안) | P3-P1 주 비교, P4-P0 제품 도입 비교; 사전등록 기준 적용 |
| 3. 홀드아웃 | Mikawa 판, 시드 3001~3030 (제안); 별도 외삽 판 Škoda, Asan, Spartanburg | 정책/점수/파라미터 동결. 각 판의 기존 수요, 초기 재고, 차량 수·규칙 유지. 필요 시 모든 판의 실제 지원 여부 확인 |

Mikawa를 주 외부 홀드아웃으로 선정한 것은 조사자가 제안한 결정이며 실제 미사용 여부는 확인하지 못했다. 이미 Mikawa를 학습/튜닝에 썼다면 아직 쓰지 않은 판 또는 동결 시나리오를 기록하고 대체한다. 시드 숫자는 기존 사용 여부를 로그에서 확인할 수 있을 때만 채택한다. 30짝은 시작 설계이지 외부 연구에서 보장한 검정력이나 유의성 수치가 아니다.

상태 저장/복구 및 branch 실행을 지원한다는 내부 브리프를 전제로 하지만 실제 구현 및 스냅샷 동일성을 여기서 검증하지 않았다. 모든 정책의 실행은 향후 제품 실험으로 남겨둔다.

### 7.3 반드시 통과할 결정론적 단위시험

| ID | 입력/시나리오 | 기대값 또는 불변식 |
|---|---|---|
| U1 | 3.1의 동시 결품과 두 공장 경쟁 | SCF 14, kit-aware C→A 10 공장-틱 |
| U2 | 3.2의 긴급 소량 vs 비긴급 다량 | SCF 1, 단순 정적 키트수 5 공장-틱 |
| U3 | 단일 제품 BOM=(2,3), 재고=(7,8) | 완성 가능 배치 수 min(3,2)=2 |
| U4 | 두 제품이 A 1개씩 공유, A=1, 각자의 다른 부품 충분 | 동시에 완성 가능한 배치는 최대 1 |
| U5 | 동일 틱 하역 및 배치 시작 | 입고 우선이면 즉시 시작, 반대면 다음 틱; P0과 모든 팔 이벤트 순서 동일 |
| U6 | 수요가 계속 있으나 실제 소비=0 | 계획 수요 기준 RC=0 또는 최초 결품 시각, 무수요 상태로 분류 금지 |
| U7 | 고정 생산 순서의 다음 배치에 필요 없는 부품 | 후속 수요까지 명시하지 않는 한 당장 정지 해제 점수 없음 |
| U8 | 2개 결품 각각 단독 운송 시 완성 0, 합동 운송 시 완성 1 | 조합 가치 양수; D1에서 후보 소거하지 않음 |
| U9 | 상류 배송→부품 공장 처리→하류 배송 | 최종 조립 투입 가능 시점보다 앞선 해제 가치가 부여되지 않음 |
| U10 | 종료시각까지 지각한 열린 주문 및 같은 시각에 닫힌 주문 | 누적 지각 정의의 경과 비용 동일, 기존 장부의 차이는 별도 로그 |
| U11 | 후보가 운전시간/도크/적재 제약을 위반 | 높은 점수와 관계없이 후보 배제 |
| U12 | 미발표 수요 및 미래 교통 난수 바꾸기 | 결정 시점 정보가 같으면 실제 정책의 결정은 같아야 함 |

위 수치와 불변식은 본 보고서의 재현용 자체 테스트로 현장 측정치가 아니다. 실제 코드의 생산정지 정의가 달라 U1/U2와 다르게 나오는 경우에는 먼저 테스트 fixture와 이벤트 경계를 대조하며, 점수를 사후에 수정해 맞추지 않는다.

### 7.4 예측 창과 민감도

W를 모든 판에 고정된 한 시간값으로 단정하지 않는다. 개발 판에서 이미 예정된 다음 합법적 운송 기회, 도크/운전 제약을 포함한 후보 도착 시간, 첫 하류 완성 가능 시각을 조사하여 충분히 도달하는 창을 정의한다. 처음 비교할 후보 창은 기준판의 확정 입고/운송 주기 경험 분포의 중위수 및 상위 분위수(예: Q50, Q90), 또는 다음 적법한 두 운송 완료 시점까지를 제안한다. 실제 분위수는 내부 로그 없이는 not found. 창 길이 선택은 보정 시드만 사용하고 동결한다. 종료시각 H보다 이후까지 평가할 때는 정책 선택용 예측과 실제 유한기간 채점의 범위를 분리한다.

스트레스 테스트는 P0의 BOM, 수요, 초기 재고, 배송/도크 변동성에 대해 사전에 정의한 축으로 수행한다.

| 축 | 제안하는 조작(연구 설계값, 현장 실측 아님) | 기록할 값 |
|---|---|---|
| 보완재 개수 및 동시 결품 | 단일 결품/복수 결품 사례 구분; U1/U8 포함 | 결품 종류 수, 완성도 분포 |
| 운송 제약 | 판의 원래 트럭 수, 제한된 차량, 완화된 차량(가능한 범위) | 빈차 가용 시간, 적재율, 도크 대기 |
| 초기 재고 | 원래 상태 유지 및 별도 저재고/균형불량 상태 | 품목별 RC, 완성 가능 배치 수 |
| ETA 정보 | 완전한 관측과 실제 로그 기반 관측 지연, Klug의 33분을 선택적 스트레스 값으로 적용 | ETA 오차·실제 하역 완료 차이 |
| 예측 가능성 | 확정 계획만/신뢰 가능한 발표 수요를 포함 | 정보집합 해시, 예측 오차 |
| 순서·BOM 공유 | 실제 판의 순서 유지, 별도 공용부품 합성 케이스 | 순서 변경 없이 재고 배분 정확성 |
| 상류 연쇄 | 직접 배송/다단계 생산·배송 지연 | 최초 하류 투입까지의 지연 |

Klug 관측 지연의 출처는 https://doi.org/10.1002/nav.22089 이고, 나머지 조작 수준은 사전등록이 필요한 연구 설계값이다. 주 실험은 기존 판을 그대로 비교하며 스트레스 테스트에서 변경하는 구조는 별도로 기록한다.

### 7.5 시드 짝 비교 및 통계

Samuel M. T. Ehrlichman & Shane G. Henderson (2008), Proceedings of the Winter Simulation Conference, 245–251은 CRN의 짝차 비교와 공분산으로 인한 분산 감소를 설명한다. https://informs-sim.org/wsc08papers/027.pdf

시드 k에서 기준 P1과 새 팔 P3의 정지 틱을 각각 $S_{1,k}, S_{3,k}$라고 할 때

$$
D_k=S_{3,k}-S_{1,k},\quad
\bar D=\frac{1}{n}\sum_{k=1}^nD_k,\quad
s_D=\sqrt{\frac{\sum_k(D_k-\bar D)^2}{n-1}}.
$$

짝들이 독립이고 평균 차이의 t 근사가 적절하다면 95% 양측 신뢰구간은

$$
\bar D\ \pm\ t_{n-1,0.975}\frac{s_D}{\sqrt n}.
$$

음수는 P3의 정지 감소. 시드별 상대 변화율은 $S_{1,k}>0$일 때만 정의하고, 기준이 0인 시드는 절대차를 별도로 명시한다. 전체 대비 변화율 $\sum_k D_k/\sum_k S_{1,k}$와 시드별 변화율 평균은 서로 다른 지표이므로 혼용하지 않는다. 시드별 실제 정지 분포, median, paired bootstrap 보조구간(독립 시드 쌍 재표집)도 제시할 수 있다. 시간 틱을 독립 표본 n으로 세지 않는다.

$$
\operatorname{Var}(S_3-S_1)=\operatorname{Var}(S_3)+\operatorname{Var}(S_1)-2\operatorname{Cov}(S_3,S_1).
$$

CRN이 반드시 분산을 감소시키지는 않는다. 공분산이 양수일 때 이점이 발생한다. 단순히 시작 시드가 같아도 분기 이후 난수 호출 순서가 달라질 수 있으므로 외생 사건 종류·공장·작업/차량·발생 식별자별 스트림을 고정하거나 시드별 외생 사건 테이프를 사전에 생성한다. 정책 결정용 난수는 별도 스트림으로 분리한다. 비교 팔에 공통인 사건만 매칭하며, 정책 때문에 실제로 발생 여부가 달라지는 내생 사건을 강제로 동일하게 만들지 않는다.

CRN 보조 근거: Paul Glasserman & David D. Yao (1992), Management Science 38(6), 884–908, Some Guidelines and Guarantees for Common Random Numbers: https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf

여러 팔/판에서 동시에 효과를 주장할 경우 주 비교를 미리 고정하고, 나머지 비교는 탐색적이라고 표시하거나 다중 비교 보정을 한다. 관련 원논문: Wei-Ning Yang & Barry L. Nelson (1991), Operations Research 39(4), 583–591. https://doi.org/10.1287/opre.39.4.583

시드 수 결정에 필요한 기준판 차이의 표준편차 $s_D$와 최소 의미 있는 절대 정지 감소량 $\delta_S$는 내부 검증으로 정해야 한다. 현 상태에서 확정 수치: not found. 30짝으로 시작한다고 95% 검정력이 보장되는 것은 아니다. 효과 크기·분산은 개발 시드에서 추정하고, 홀드아웃 결과를 확인한 뒤 유리해질 때까지 표본을 추가하지 않는다.

### 7.6 판정 계약과 무효화 기준

주평가 변수 S는 재료 부족으로 시작 불가능한 공장-틱 합계이며 동시에 원래 정지비용을 기록한다. 비용 가중과 비가중 결과가 다를 수 있으므로 둘을 모두 제시한다.

| 결과 | 판정 |
|---|---|
| P3-P1 정지 틱 차이 95% CI 상한 < 0, 홀드아웃에서도 동일 방향 및 사전등록 실용 기준 충족 | 키트 기반 정책의 정지 감소 가설 지지 |
| P3-P1 차이 95% CI 하한 > 0인 사전등록 홀드아웃 | 해당 환경에서 키트 방식의 정지 감소 주장 반증 |
| 신뢰구간이 0을 포함 | 방향 미확정; 성공도 실패도 단정하지 않음 |
| P3/P4가 정지를 줄였으나 전체 누적 비용 또는 OTIF가 판정 계약 위반 | 운영 개선은 인정할 수 있어도 제품 기본값 승격 실패 |
| 새 운전법규 위반, 새로 막힌 작업지시, 재고 음수·중복 소비, 미래 정보 누출 | 정책 도입 또는 실험 무효 |
| U1에서 키트-aware가 C 우선으로 10틱을 달성 못하거나 U2에서 예방정지 평가가 A를 선택하지 못함 | 구현/예측 모형의 핵심 작동 가설 실패 |
| 복수 결품 진단에서 후보가 0점으로 제거되어 조합을 고려하지 못함 | 단독 키트 탐욕법의 구조적 한계 확인; 해당 구현은 일반화하지 않음 |

실용적인 비용/OTIF 허용폭 및 새로 막힌 작업지시의 세부 정의는 기존 프로젝트 판정 계약에서 가져와야 한다. 숫자가 질문에 제공되지 않았으므로 not found. 이를 임의로 1%, 2% 등의 고정 허용치로 정하지 않는다. P4의 채택 여부에는 P4-P0 비교를 사용한다. P3가 P1보다 낫더라도 P0보다 낫다는 결론은 별도의 비교가 필요하다.

### 7.7 결과 장부와 계측 스키마(제안)

시드-팔별 최종 집계:

- stop_ticks_all, stop_ticks_by_plant, stop_cost, stoppage_episode_count(연속 정지 구간 수).
- order_count_due, order_count_on_time, closed_late, open_overdue_count, open_overdue_qty, accrued_tardiness, legacy_close_tardiness, OTIF.
- truck_wages, fuel, depreciation, holding, total_cost_legacy, total_cost_accrued.
- delivered_qty_by_item, unserved_known_demand, truck_ticks_by_activity, dock_wait_ticks, legal_violation_count.
- elapsed_wall_time, candidate_count, fallback_count, forecast_window_ticks, evaluation_budget, snapshot_hash.

결정별 기록 필드:

    run_id, board_id, seed, arm, decision_tick, state_hash, info_hash,
    candidate_id, truck_id, route_bundle_id, feasibility, rejection_reason,
    item_id, origin, destination, qty, stock_on_hand,
    planned_demand_rate, stock_cover, receipt_cover, cover_status,
    eta_tick, eta_slack_ticks, missing_component_count,
    next_batch_id, missing_qty_vector, kit_delta, predicted_first_start,
    predicted_stop_ticks_delta, predicted_accrued_late_delta,
    predicted_own_cost_delta, score, rank, tie_break_reason,
    selected, actual_unload_tick, observed_stop_ticks_next_window

의사코드(프로젝트 자체 제안, 엔진의 실제 API 아님):

    on_dispatch_event(state):
        info = visible_information(state, t)
        actions = existing_legal_tour_bundles(info)
        baseline = existing_dispatch_choice(actions)
        for action in actions:
            cover = projected_coverage(info, action)
            kit = forecast_with_shared_inventory(info, action, W)
            record(cover, kit)
            if arm == P1:
                score = negative_min_static_cover(cover)
            elif arm == P2:
                score = negative_min_receipt_slack(cover)
            elif arm == P3:
                score = lexicographic(kit.extra_batch_starts,
                                      -kit.first_complete_tick,
                                      existing_tiebreak)
            elif arm == P4:
                score = paired_forecast_cost(info, baseline, action, W)
        return best_feasible_or_existing_fallback(actions)

반사실적 예측 비용이 너무 커지면 전체 엔진 재생의 호출 수를 개발판에서 계측하고, cheap score 기반 선별 후 제한된 재생 또는 동일 계산 예산 비교를 한다. 후보 제한 기준을 동결하고, 실제 최선 후보가 잘리는지를 작은 전수검색 판에서 기록한다. 실시간 처리 한도 및 후보 수의 정확한 값은 내부 계측 전에는 not found.

재현 자료에는 코드 커밋 SHA, 판 데이터 해시, 시드 목록, 난수 스트림 규칙, 후보 생성기 버전, 예측 창, 비용 단가/단위, 종료 경계, 정지 정의, 판정 계약, 정책별 전체 결과 CSV를 포함한다. 이 보고서 단계에서는 시뮬레이터 실행이나 코드 변경을 수행하지 않았다.

## 8. 최종 근거의 한계와 판단

질문에 대한 방향성은 조건부다. SCF는 부족을 예방하는 지표로 타당하지만, 혼류·다단계·공유 자원 아래에서 특정 결품을 해소해도 다른 결품이 남아 있다면 생산이 재개되지 않는다. 이 부분은 주어진 BOM 제약으로 논리적으로 확립되며 U1에서 재현된다. 반대로 키트 수의 단독 극대화는 재고 과잉과 운송 기회비용을 반영하지 못하며 U2에서 반증된다. NHB는 특정 ATO 배정 구조의 이론 근거이므로, 트럭 배차 전체의 우월성을 주장할 때 인용해서는 안 된다.

직접 SCF 대 키트 배차의 공개 실증 효과 크기, 공장별 실제 우선순위 가중치, 공개 동일시드 물류 데이터: not found. 일부 원문 조회 제한 및 논문 표/설명 분모 불일치는 0절과 4절에 기록했다. 선정한 검증 판, 시드, 비교팔, 예측 점수는 프로젝트 적용 제안이지 이미 합의된 사용자 결정이 아니다. 공개 자료로부터 우리 판의 정지 비용 감소율이나 보장 개선율을 만들지 않았다.

## 9. 우리 사례 권고 → 근거 URL(최종 매핑)

| 우리 사례 권고 | 근거 및 성격 | 지원 출처 URL |
|---|---|---|
| 재고 커버리지를 독립적인 경보로 유지하고, 계획 소비량과 확정 입고 커버리지를 따로 계측 | SAP 공식 정의 | https://help.sap.com/docs/SAP_ERP/66326f67e0e1416d83c0fdfa4060189d/2f53ba53422bb54ce10000000a174cb4.html?locale=en-US ; https://help.sap.com/docs/SAP_ERP/0fdc23a7692c4198808a075443509bcb/1312c453f57eb44ce10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=6.18.latest |
| SCF 및 ETA 보정 슬랙을 별도 비교팔로 둠 | 자동차 사내 공급 휴리스틱 및 실제 운송 동기화 연구(직접 효과 아님) | https://doi.org/10.3390/su12166669 ; https://doi.org/10.1002/nav.22089 |
| BOM 최소값, 마지막 가용 부품, 공유 재고의 중복 차감 방지를 계산 | 공식 ATO 설명, 주문기반 배정 연구 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/cd90b853ff98b44ce10000000a174cb4.html ; https://doi.org/10.1287/mnsc.1030.0167 |
| 키트 완성 가능성의 근거로 NHB를 활용하되 무조건적인 우월성 주장 금지 | 제한된 ATO 정리와 분리 가능 조건 | https://doi.org/10.1287/opre.1090.0785 ; https://doi.org/10.1016/j.orl.2014.06.001 ; https://doi.org/10.1287/opre.1060.0372 |
| 다품목 운송 묶음·상류 연쇄 및 트럭/도크 제약 포함 | 조립 비율 허브 및 실차 인바운드 계획 연구 | https://doi.org/10.1016/j.knosys.2023.110367 ; https://doi.org/10.1016/j.tre.2022.102734 |
| 키트 수뿐 아니라 추가 예방정지·누적 지각·운송 비용을 비교 | 질문의 비용 원장 및 자체 반례 U1/U2; 관련 ATO 최적화 근거, 정확한 정책 비교는 not found | https://doi.org/10.1287/mnsc.1030.0167 ; https://doi.org/10.1016/j.ejor.2017.02.029 |
| 공개 검증판에 BOM·운송 제약을 분리 재현 | Stockpyl MIT, OR-Tools Apache-2.0, Mendeley CC BY 4.0 | https://pypi.org/project/stockpyl/ ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://github.com/google/or-tools/blob/stable/LICENSE ; https://developers.google.com/optimization/routing/vrptw ; https://doi.org/10.17632/tjfdttxvd5.1 ; https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY |
| 동일 외생 난수 스트림의 시드짝, 독립 홀드아웃, 신뢰구간·반증조건으로 검증 | CRN의 근거, 다중비교 연구; 홀드아웃 설계 자체는 프로젝트 제안 | https://informs-sim.org/wsc08papers/027.pdf ; https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; https://doi.org/10.1287/opre.39.4.583 |
