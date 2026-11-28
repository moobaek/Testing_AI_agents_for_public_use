---
id: H2-webgpt
question_id: H2
domain: logistics
source: webgpt
title: 지각 비용 가설 · 실제 — 라인 정지 청구 · 지연 위약금 · 납품 지표의 기말 미납 처리 · 계획 소프트웨어 벌점
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H2 · 웹 GPT 딥리서치 원문

- 채팅: https://chatgpt.com/c/6b0a15e1-9a04-83ee-abe1-01660034c600
- 내보내기: 2026-11-28 09:45 KST (마크다운)

---

# 자동차·제조 공급망에서 “늦었지만 미완료인 주문”을 비용·성과에 반영하는 실제 관행과 유한시계 시뮬레이션 보정

## 핵심 결론과 문제의 정확한 이름

질문의 시뮬레이션에는 서로 다른 두 문제가 겹쳐 있습니다. 첫째, 종료시점 \(H\)까지 완료되지 않은 주문의 실제 완료시각 \(C_j\)를 관측하지 못했다는 점은 통계적으로 **우측 검열(right-censoring)**, 더 구체적으로는 고정된 실험 종료 때문에 생기는 행정적 우측 검열과 유사합니다. 생존분석에서는 연구가 끝날 때 사건이 아직 발생하지 않은 관측치를 “0”으로 버리지 않고, 적어도 검열시점까지 사건이 발생하지 않았다는 정보를 유지합니다. Penn State와 Columbia의 시간-사건 분석 지침도 연구 종료 이후에 사건이 발생하는 경우를 right-censored로 정의하며, 검열 관측을 단순 폐기하면 시간-사건 분포가 왜곡될 수 있다고 설명합니다. citeturn139503search1turn139503search2

둘째, 의사결정·최적화 관점에서는 **finite-horizon/end-of-horizon effect와 terminal-value omission**, 즉 짧은 평가시계 끝에 남아 있는 상태의 미래 비용(cost-to-go)을 0으로 놓는 문제가 더 직접적인 명칭입니다. D. J. White의 1995년 *Operations Research* 논문은 유한시계 MDP에서 terminal payoff의 값이 정책의 최적성에 영향을 미침을 분석했고, Farahmand, Nikovski, Igarashi & Konaka의 2016년 AAAI 논문은 긴 문제를 짧은 \(H\)에서 자를 때 0 terminal value를 쓰면 나쁜 해가 생길 수 있어, 실제 최적 value function의 근사치를 terminal value로 두는 접근을 제시합니다. citeturn139503search0turn139503search5

따라서 현재 ledger의 핵심 결함은 “완료된 늦은 주문에만 \(r_jq_j(C_j-d_j)^+\)를 청구하고, \(H\)에서 미완료면 0”이라는 **비대칭적인 종료조건**입니다. 이것은 현실의 비용회계나 자동차 delivery KPI에서 일반적으로 쓰이는 규칙이 아니라, 유한시계 시뮬레이션에서 생긴 평가규칙입니다. 현실에서는 미납은 대체로 적어도 하나 이상의 채널에서 계속 보입니다. 납기 KPI의 past-due/backlog, 생산중단의 실제 지속시간, premium freight, 계약상 daily/weekly liquidated damages, 또는 계획 최적화의 non-delivery/backlog penalty가 그 채널입니다. citeturn444081view0turn444081view2turn542409search1turn542409search3

여기서 중요한 제한이 있습니다. **“미완료 주문에 양의 페널티를 주면 총비용이 반드시 OTIF에 대해 단조적으로 좋아진다”는 보장은 없습니다.** 비용 목적에는 운송비, 임금, 재고, line-down, 서로 다른 주문의 우선순위가 같이 들어 있으므로, 더 많은 주문을 완료하기 위해 매우 비싼 긴급운송을 하는 정책의 총비용이 더 높을 수 있습니다. 올바른 terminal/backlog charge가 보장하는 것은 더 좁습니다. 즉 **“이미 늦어진 주문을 단지 horizon 너머로 밀었다는 이유만으로 그 주문의 이미 발생한 지연비용이 0이 되는 인공적 이득”을 제거하는 것**입니다. SAP와 Oracle의 상용 계획모형도 late-delivery cost와 non-delivery/unmet-demand cost를 별도로 두어 바로 이 종류의 trade-off를 표현합니다. citeturn542409search1turn542409search3turn131305view3

질문에서 제시한 15개의 paired seed 결과—OTIF \(+3.06\) percentage points, 평균 tardiness cost 증가이나 구간이 0 포함, 큰 cost 증가 seed에서 OTIF 이득이 작았음—는 이 메커니즘과 **양립하는 기술적(descriptive) 패턴**입니다. 그러나 그 자체로 terminal-censoring flaw의 인과적 증명은 아닙니다. 같은 패턴은 주문 mix, 어떤 주문을 우선 완료했는지, line-stop 감소·증가, 운송비 trade-off로도 생길 수 있기 때문입니다. 이를 판별하려면 동일 trajectory에 대해 종료시점의 overdue remaining quantity에 아래의 accrued/terminal charge를 재계산하는 counterfactual ledger가 필요합니다.

## 자동차에서 실제로 부과되는 생산중단·긴급운송 비용

### Line-down chargeback은 “미납 주문이 존재하는 시간”과 “실제 라인이 멈춘 시간”을 구분한다

자동차 업계의 공개 자료에서 **보편적인 OEM 표준 $/분 또는 $/시간 요율은 찾지 못했습니다(not found)**. OEM·공장·계약마다 금액과 책임조건이 달라지고, 상당수 customer-specific terms가 비공개 supplier portal에 있기 때문입니다. 따라서 “자동차 업계의 typical rate는 $X–$Y/min”이라고 일반화하는 것은 공개 근거로 정당화하기 어렵습니다.

다만 공개된 **개별 실제 사례**는 상당히 큽니다. Navistar의 *Supplier Guidelines v1.7, January 2025*는 supplier delivery failure에 대한 line downtime chargeback으로 Springfield, CAS/Paint, San Antonio, Tulsa Bus, Huntsville Engine에 **USD 1,000 per minute**, Escobedo Line 1/2/Paint/Body에 **USD 325 per minute**를 명시합니다. 같은 표는 rework **USD 75/hour**, ASN unavailable **USD 500/occurrence**, EDI non-capable **USD 50/day until compliant**, supplier-caused accessorial charge는 carrier에 지급한 금액, expedite는 “full service” 비용에 연동되는 방식으로 제시합니다. 이는 2025년의 문서화된 한 회사의 요율이지 산업 평균이 아닙니다. citeturn444081view3turn256342view1

공급업체가 내는지 carrier가 내는지도 계약에 달려 있습니다. FCA US의 공개 *Motor Carrier Transportation Contract* (2020)는 운송인의 지연이 plant shutdown, schedule realignment, off-line repair 같은 “Plant Disruption”을 일으키면 carrier가 FCA가 실제 부담한 Plant Disruption cost를 부담하도록 하고, 해당 책임을 **occurrence당 USD 100,000**으로 제한합니다. 더 비싼 대체운송이 필요하면 그 대체운송 비용도 carrier 책임으로 둡니다. 즉 carrier도 계약에 따라 직접 line-down/expedite liability를 질 수 있지만, “모든 자동차 carrier가 OEM line-down을 분당 얼마씩 배상한다”는 보편 규칙은 없습니다. citeturn515839view0turn150929view0

Supplier 쪽 계약도 attribution이 중요합니다. Kongsberg Automotive의 supplier logistics manual은 late delivery나 wrong quantity 등으로 production line이 shut down되면 supplier compensation이 발생할 수 있다고 명시하지만, 실제 standard claim values는 각 공장에서 정한다고 합니다. 또한 supplier가 운송사를 선택하는 경우 그 shipment와 carrier에 대한 책임을 유지하도록 합니다. citeturn514506view4

따라서 “clock이 언제까지 도는가?”의 현실적인 답은 두 종류로 나뉩니다. **경제적 line-down clock**은 일반적으로 “부품이 늦어 있는 동안”이 아니라 **그 shortage 때문에 실제 생산능력을 잃은 시간**과 연결됩니다. 자동차 KPI 표준인 Odette/AIAG LK03도 disruption을 schedule modification, incomplete units, line stop 등으로 별도 구분합니다. 부품이 아직 없더라도 resequencing으로 생산을 계속한다면 실제 line-stop 비용은 0일 수 있지만, delivery backlog는 여전히 늦은 상태입니다. 반대로 라인이 실제 멈춰 있으면 분/시간 단위 비용이 계속 누적될 수 있습니다. 따라서 시뮬레이션의 “material shortage이면 매 tick line-stop cost”가 실제 라인 멈춤과 정확히 동치인지 확인해야 합니다. 그렇지 않으면 tardiness와 line-stop을 이중계상할 수 있습니다. citeturn739782view0turn444081view2

### Premium / expedited freight는 별도 실제 비용이며 원인 귀속에 따라 chargeback된다

IATF 16949의 공식 Sanctioned Interpretation 19는 supplier monitoring의 최소항목으로 **delivery schedule performance**, receiving plant의 customer disruptions, 그리고 **number of occurrences of premium freight**를 요구합니다. 즉 자동차 품질시스템에서 premium freight는 단순히 납기 KPI 속의 추상적 penalty가 아니라 따로 추적해야 하는 operational consequence입니다. citeturn739782view2turn256342view0

실제 계약은 원인 귀속을 더 구체화합니다. 예를 들어 Alstom Korea의 2023 General Purchase Conditions는 공급 지연이 예상되면 추가 인력, multiple shift/weekend work, airfreight 같은 premium transport를 acceleration measure로 요구할 수 있고, 지연이 supplier 책임이면 그 비용을 supplier가 부담한다고 명시합니다. citeturn907698view3 Navistar도 supplier-caused expedites와 accessorials를 supplier chargeback 항목으로 둡니다. citeturn444081view3 FCA의 carrier 계약은 carrier failure 때문에 higher-cost alternate transportation이 필요하면 carrier가 그 추가 비용을 부담하도록 합니다. citeturn515839view0

**경제적 비용**과 **회계 booking**은 또 다릅니다. IFRS IAS 2는 정상적으로 재고를 현재 위치·상태로 가져오는 transport/handling을 inventory cost에 포함시키지만, abnormal waste·abnormal production cost는 발생한 기간의 expense로 처리합니다. 낮은 생산량이나 idle plant 때문에 미배부된 fixed overhead도 당기비용입니다. 따라서 정상 inbound freight와 공급실패 때문에 생긴 비정상적 emergency freight를 회계상 동일하게 취급한다고 단정할 수 없습니다. 정확한 emergency-freight 분류는 사실관계와 회계정책에 따라 판단해야 하며, IFRS의 공개 원문에서 “모든 premium freight는 즉시 expense”라는 보편 문구는 **not found**입니다. citeturn739782view4

시뮬레이션 관점에서는 premium freight를 lateness penalty에 흡수시키기보다 실제 발생한 **운송 mode 비용**으로 따로 잡는 편이 현실과 가깝습니다. 그러면 “late order를 살리기 위해 airfreight를 썼더니 tardiness는 줄었지만 freight cost는 늘었다”는 실제 trade-off를 관찰할 수 있습니다. 이는 “늦은 주문을 닫으면 비용이 늘어나는 버그”와는 다른, 정상적인 경제적 trade-off입니다. SAP·o9 같은 계획도 holding, expedite, non-delivery/service penalty를 서로 다른 비용으로 균형화합니다. citeturn542409search6turn131305view5

## 계약상 지연손해와 실제 청구·회계 시점

### Liquidated damages는 흔히 완료 전부터 일/주 단위로 발생하지만 보편 규칙은 아니다

계약법적으로 가장 중요한 것은 “delivery 때만 계산한다”와 “delivery 때 지급/청구한다”를 구분하는 것입니다. 공개된 여러 공급계약에서 liability의 **측정 clock은 due date를 넘는 순간 시작하고 delivery까지 매일 또는 매주 누적**됩니다. 예를 들어 SEC에 공개된 GE Equipment Supply Agreement는 보증납기 이후 실제 delivery까지 **per day for each day of delay** 방식으로 liquidated damages가 누적되도록 합니다. 금액은 공개본에서 redacted이지만, 발생 구조는 명확합니다. citeturn907698view0

더 최근의 SEC 공개 계약은 supplier-caused delay에 대해 **지연된 주문금액의 0.05% per day**, 총 **15% cap**을 규정합니다. 즉 아직 납품되지 않은 날에도 계약상 산식의 누적액은 계속 증가합니다. citeturn907698view1 Alstom Korea의 2023 조건은 deadline 도달 시 **사전 통지 없이 liability가 시작**되고, 별도 합의가 없으면 **contract total price의 5% per week or part thereof**, goods가 실제 deliver될 때까지 계산하며 총 30% cap을 둡니다. citeturn907698view3

UNCITRAL의 국제 산업계약 법률가이드도 대표적인 delay clause를 “완료예정일 이후 completion까지 매일 정액”이라는 형태로 예시합니다. 이것은 특정 국가법에 강제되는 보편규칙이 아니라 계약 drafting의 대표적 구조입니다. citeturn907698view4

반대로 **back-to-back 구조**도 있습니다. SEC 공개 장비공급계약 중 하나는 supplier의 delay 때문에 buyer가 자기 고객에게 실제로 delay liquidated damages를 지급했을 때에만 supplier가 보전하도록 하고, supplier reimbursement를 지연 장비가격의 **0.5% per completed week**, cap 5% 구조로 제한합니다. 즉 경제적 delay는 계속되고 있어도 upstream supplier의 지급의무가 customer charge 발생과 연결될 수 있습니다. citeturn907698view2

따라서 다음 다섯 시점을 섞으면 안 됩니다.

| 개념 | 의미 |
|---|---|
| 경제적 비용 발생 | shortage, lost production, lost service, expedite 등 실제 손실이 생김 |
| 계약상 liability 발생 | 계약의 due date, grace period, attribution 조건 등을 충족하여 법적 의무가 생김 |
| 금액 누적 | per minute/day/week 산식에 따라 outstanding 동안 증가 |
| invoice/debit/settlement | 고객이 debit note를 발행하거나 payable에서 상계하고 실제 현금이 이동 |
| 재무회계 인식 | IFRS/GAAP의 liability/provision recognition 조건을 충족하는 시점 |

이 시점들은 서로 같지 않습니다. 예를 들어 계약상 daily LD는 금요일 delivery 전에도 월~목의 liability가 쌓일 수 있지만, debit note는 이후에 발행될 수 있습니다. 반대로 아직 법적으로 책임이 확정되지 않은 내부 “expected penalty”를 시뮬레이션 목적함수에 경제적 proxy로 넣을 수도 있습니다.

법적 enforceability 역시 governing law에 따라 달라집니다. liquidated damages가 유효한 사전손해추정인지, 집행불가능한 penalty인지에 대한 기준은 관할법마다 다르므로 “자동차 업계 LD는 언제나 집행된다”는 보편 규칙은 **not found**입니다. 위의 공개계약들은 실제 drafting 사례이지 어느 법역에서도 동일하게 적용되는 법칙이 아닙니다.

## OTIF·OTD와 past-due open orders의 측정

### 자동차의 가장 강한 공개 표준: Odette/AIAG LK03

Odette와 AIAG의 *Key Performance Indicators for Automotive Supply Chain Management*, LK03 v2.01, May 2020은 공개적으로 확인 가능한 자동차 공급망 KPI 정의 중 가장 직접적인 자료입니다. Delivery accuracy는 part number별로 **required quantity가 required date/time에 도착했는지**를 평가하고, 기본 계산은 다음과 같습니다. citeturn444081view0turn444081view1

\[
\text{Delivery Accuracy}(\%)=
\frac{\sum \text{accurate measurement periods}}
{\sum \text{measurement-relevant periods}}\times100
\]

정확한 기간으로 판정되려면 actual quantity가 target quantity와 맞고, actual time이 target time과 맞으며, 기간 시작 시 이전 backlog/overdelivery가 없어야 합니다. 이전 backlog를 해당 기간에 따라잡았다고 해서 그 기간이 “accurate”가 되는 것도 아닙니다. citeturn444081view0

더 중요한 것은 specific release/sequence reference를 쓰는 경우의 규칙입니다. LK03은 **미배송 또는 불완전 배송이면 “Not OK”이고 past due로 남으며, 배송될 때까지 매일 “Not OK”**라고 명시합니다. 부분배송의 remainder도 이후 날짜에 계속 Not OK로 남는 예시가 포함돼 있습니다. 즉 “아직 완료되지 않았기 때문에 KPI에서 사라진다”가 아니라 정반대입니다. citeturn444081view2

다만 LK03 내부에도 측정 방식별 차이가 있습니다. 일반 time-period delivery accuracy에서는 schedule quantity가 0이고 그날 delivery도 0인 기간 자체는 별도 measurement period로 잡지 않을 수 있지만, backlog의 존재는 다음 측정의 정확성에 영향을 줍니다. specific-reference 방식에서는 미납 release를 매일 Not OK로 이어갑니다. 따라서 “모든 자동차 OTD가 매일 backlog를 denominator에 반복 추가한다”는 보편명제는 과도합니다. 확립된 것은 **backlog가 측정에서 공짜로 없어지지 않는 구조**입니다. citeturn444081view0turn444081view2

### IATF 16949, MMOG/LE, OEM scorecards

IATF 16949는 표준 자체에서 하나의 OTD 산식을 지정하지 않습니다. 공식 sanctioned interpretation은 공급자 monitoring에서 최소한 delivery schedule performance, customer disruptions, premium freight occurrence를 보도록 요구하며, customer-specific requirements와 scorecards가 실제 산식을 채웁니다. 따라서 “IATF OTIF 공식 = X”는 **not found**이며, 그렇게 표현하면 부정확합니다. citeturn739782view2

MMOG/LE는 AIAG와 Odette가 공동 지원하는 automotive logistics assessment 체계지만, 공개적으로 검증 가능한 독립 MMOG/LE 본문에서 “open overdue PO를 period-end에 정확히 어떻게 denominator에 넣는지”에 관한 별도 무료 공식 정의는 **not found**입니다. 공개 KPI 기준으로는 Odette/AIAG LK03이 직접적인 근거입니다.

개별 제조사/공급망 scorecard는 “due in period”를 denominator로 삼는 예가 많습니다. General Dynamics Land Systems의 2025-12 supplier scorecard는:

\[
\text{On-Time to Need Date}
=
\frac{\#\text{ shipments due in month received in full and on time}}
{\#\text{ shipments due in month}}\times100
\]

로 정의합니다. denominator는 **Need-by Date가 그 달에 있는 shipments**이고, numerator는 full quantity가 on time으로 received된 것뿐입니다. 따라서 해당 월에 due였지만 아직 미수령인 shipment는 numerator에 들어갈 수 없으므로 성과를 낮춥니다. 같은 scorecard는 별도로 **Open Order Management**도 측정합니다. citeturn514506view6turn256342view3

Kongsberg Automotive는 OTIF를 “cases matching the criteria / total cases”로 정의하고, On Time은 delivery time과 confirmed delivery time의 일치, In Full은 delivered amount와 confirmed amount의 일치를 요구합니다. 다만 해당 공개 manual만으로 period cut-off에서 미완료 case가 정확히 어떤 데이터 extract rule로 denominator에 들어가는지는 **not found**입니다. citeturn514506view4

따라서 사용자의 시뮬레이션 OTIF에는 다음 정의가 가장 안전합니다.

\[
\text{OTIF}_H
=
\frac{
\#\{j:d_j\le H,\;\text{full quantity completed by }d_j\}
}{
\#\{j:d_j\le H\}
}.
\]

즉 due date가 horizon 안에 들어온 **모든 주문**이 denominator이고, horizon 종료 시 아직 open인 과거-due 주문은 자동으로 failure입니다. 부분배송이 있더라도 due date까지 전량이 아니면 “In Full”을 통과하지 않습니다. 이것이 LK03의 incomplete/past-due 처리와, due-in-period denominator를 사용하는 scorecard 구조에 가장 잘 맞습니다. citeturn444081view2turn514506view6

만약 현재 코드가 실제로는 “closed orders among orders due in the run”만 denominator에 넣고 있다면 KPI에도 censoring bias가 있습니다. 반대로 denominator가 이미 모든 due-in-run orders라면 OTIF 쪽은 크게 잘못되지 않았고, 문제는 주로 **cost ledger의 open-order tardiness가 0이라는 점**입니다.

### Walmart: retail OTIF은 자동차와 유사한 원리를 쓰지만 공개 1차 자료 한계가 있다

Walmart의 현행 supplier portal/Retail Link에 있는 상세 OTIF 계산 규칙을 Walmart가 공개 웹에서 완전하게 제시한 최신 1차 문서는 이번 조사에서 **not found**입니다. 따라서 현행 fine rate나 period-end open-PO 처리에 대해 비공개 portal 내용을 업계 표준처럼 단정해서는 안 됩니다.

공개적으로 접근 가능한 전문 supplier-compliance 자료인 SPS Commerce는 Walmart Scorecard의 OTIF가 On Time과 In Full을 별도로 보고, 2025 scorecard에서 collect-ready **98%**, prepaid on-time **90%**, in-full **95%** 기준을 설명합니다. 이 자료는 Walmart 자체 1차 문서가 아니라 전문 2차 자료입니다. citeturn514506view2

SupplyPike/SPS의 Walmart OTIF accountability 문서는 system-generated orders가 원래 MABD와 원래 order quantity를 기준으로 측정되고, 일부 canceled system orders도 OTIF에 불리하게 반영되며, “late or unfilled” PO가 명시적인 accountability category가 된다고 설명합니다. 역시 Walmart-controlled primary source가 아니므로 **문서화된 전문 2차 자료**로만 해석해야 합니다. citeturn514506view3

이 정도의 공개 근거로 말할 수 있는 것은 retail OTIF도 미납을 “아직 receipt가 없으니 성과계산에서 0비용/0영향”으로 처리하는 개념과는 맞지 않는다는 점입니다. 그러나 “Walmart가 매월 cutoff에서 모든 open past-due PO를 정확히 어떤 SQL/denominator rule로 처리한다”는 현행 공식 공개 정의는 **not found**입니다.

## 계획·최적화 소프트웨어는 미납을 어떻게 모델링하는가

이 영역에서는 상용 소프트웨어의 공개 문서가 사용자의 문제와 매우 직접적으로 대응합니다.

### SAP IBP

SAP IBP는 late delivery와 non-delivery를 명시적으로 분리합니다. SAP의 현재 Help는 customer demand 및 independent demand에 대해 **Late-Delivery Cost Rate**를 “unit of measure 및 period당” 비용으로 정의하며, late amount에 늦은 period 수를 곱해 비용을 계산한다고 설명합니다. Maximum Late-Delivery Periods를 별도로 둘 수도 있습니다. citeturn542409search2

또한 SAP key figures에는 다음이 별도로 존재합니다.

\[
\text{Late cost}\sim
(\text{late quantity})\times(\text{late periods})\times(\text{late cost rate}),
\]

그리고

\[
\text{Non-delivery cost}\sim
(\text{quantity not met by supply plan})\times
(\text{non-delivery cost rate per period 또는 모델별 단위}).
\]

Time-series planning 문서는 `INDEPDEMANDNONDELIVERYCOSTRATE`를 “supply plan이 충족하지 못한 independent demand quantity의 unit당 period별 비용”으로 설명하고, late-delivery cost는 amount delivered late in each late period에 적용합니다. citeturn542409search1 Order-based planning의 cost rule에서는 late delivery cost는 **per unit per day late**, non-delivery cost는 **per unit**으로 정의됩니다. 즉 두 SAP planning family에서 단위가 정확히 같지는 않지만 공통 원칙은 “늦었지만 결국 공급한 수량”과 “계획에서 공급되지 않은 수량”에 각각 비용을 둔다는 것입니다. citeturn542409search3

SAP는 delivery maximization mode에서 non-delivery cost를 매우 높게 만들어 가능한 모든 demand를 공급하도록 유도할 수도 있지만, hard capacity constraint가 있으면 여전히 일부 demand가 unmet일 수 있습니다. 이것이 중요한 이유는 **positive penalty는 hard feasibility를 없애지 않고, 비용 간 trade-off를 결정할 뿐**이기 때문입니다. citeturn542409search6

### Oracle ASCP

Oracle의 공개 ASCP 문서는 가장 명시적인 수식을 제공합니다.

\[
\begin{aligned}
\text{Penalty} ={}&
(\text{late-demand penalty}\;[\$/unit/day])\\
&\times(\text{days late})\times(\text{late quantity})\\
+{}&
(\text{unmet-demand penalty}\;[\$/unit/day])\\
&\times(\text{days late})\times(\text{unmet quantity}).
\end{aligned}
\]

Oracle은 allowable late window를 넘은 demand를 “very late”, 즉 unmet demand로 보고, unmet penalty factor를 late-demand factor보다 크게 둡니다. citeturn131305view3 이 구조는 사용자의 ledger와 대조적으로 **미완료 상태에 별도 비용이 있으므로 완료된 late order만 비용을 얻는 역선택이 생기지 않게** 설계된 예입니다.

Oracle 문서는 동시에 double-counting 위험도 명시적으로 경고합니다. 일부 cost가 여러 objective에 포함될 수 있어 함께 가중하면 같은 economic effect를 인위적으로 두 번 강조할 수 있다고 설명합니다. 사용자의 line-stop + tardiness 조합에도 같은 원리가 적용됩니다. citeturn131305view3

### Kinaxis, Blue Yonder, o9, OR-Tools

Kinaxis의 공개 자료는 supply가 부족할 때 demand priority와 total lateness를 함께 다루며, 특정 allocation이 high-priority demand를 살리는 대신 total lateness를 1일에서 3일로 늘릴 수 있다는 예를 보여줍니다. 그러나 현행 Kinaxis product optimizer의 **공식 수식 형태의 per-day late penalty + terminal non-delivery penalty 정의**는 공개 자료에서 **not found**입니다. citeturn542409search0

Blue Yonder의 공개 support 자료에서는 `MaxLateDur` 같은 최대 lateness parameter가 확인되지만, 현재 제품의 complete objective function과 horizon-end unmet-demand penalty의 정확한 공개 수식은 **not found**입니다. citeturn131305view6

o9의 공식 설명은 서비스 수준을 missed-delivery penalty와 holding, expedite, reallocation cost의 trade-off로 최적화한다고 명시합니다. 그러나 공개 제품문서에서 사용자 질문에 필요한 **exact per-day lateness formula와 terminal non-delivery formula**는 **not found**입니다. citeturn131305view5

Google OR-Tools는 일반 routing에서 delivery를 생략할 수 있는 경우 `AddDisjunction`의 drop penalty를 목적함수에 넣습니다. Solver는

\[
\text{route distance}+\sum \text{penalties of dropped visits}
\]

를 최소화하며, penalty가 크면 더 많은 deliveries를 유지합니다. OR-Tools 자체가 자동으로 “미완료 주문의 tardiness”를 계산해 주는 것은 아니지만, **서비스하지 않은 요구를 zero cost로 두지 않고 explicit drop/non-service penalty를 넣는 모델링 패턴**의 좋은 1차 자료입니다. citeturn131305view4

이들 상용계획 사례에서 공통으로 확립된 원칙은 “끝까지 미충족된 demand에 0을 주는 것이 표준”이 아니라는 것입니다. 반면 어떤 penalty 값이 진짜 경제비용과 동일해야 하는지는 정해진 산업표준이 아니며, 많은 optimizer penalty는 단지 priority를 구현하기 위한 **planning objective proxy**입니다. SAP조차 일부 cost values를 currency가 없는 abstract proportions라고 명시합니다. citeturn542409search3

## 회계상 period-end backlog는 왜 simulation cost와 다르게 보이는가

회계에서는 **open order backlog 자체가 자동으로 비용이나 liability가 되지 않습니다**. 이것은 simulation objective와 가장 혼동하기 쉬운 부분입니다.

SEC는 미국 GAAP에서 일부 purchase obligations가 **executory contracts**이므로 balance-sheet liability로 인식되지 않을 수 있다고 설명합니다. 그래도 liquidity에 중요하면 계약의무 disclosure 대상이 될 수 있습니다. citeturn514506view0 IFRS에서도 IAS 37은 cancellable routine purchase order처럼 보상 없이 취소 가능한 계약에는 obligation이 없을 수 있고, non-onerous executory contract는 IAS 37 밖에 있다고 명시합니다. 그러나 계약이 onerous가 되면 present obligation을 provision으로 인식하며, unavoidable cost는 “이행비용과 불이행으로 발생하는 compensation/penalty 중 더 낮은 순출구비용”을 기준으로 봅니다. citeturn160630view0

반면 **이미 지연 penalty가 계약상 발생해 present obligation이 된 경우**에는 다른 판단이 됩니다. IAS 37의 provision recognition 요건은 (a) 과거사건으로 인한 present legal/constructive obligation, (b) probable outflow, (c) reliable estimate입니다. 이 조건이 충족되면 아직 실제 invoice를 받지 않았더라도 provision recognition이 가능하며, best estimate는 reporting period end에서 obligation을 settle하는 데 필요한 금액입니다. citeturn739782view5turn160630view0

즉 회계상 다음 두 문장은 동시에 참일 수 있습니다.

“미배송 PO backlog가 있다” → **그 자체만으로 liability가 아닐 수 있음.** citeturn514506view0turn160630view0

“그 미배송 때문에 이미 per-day contractual LD가 발생했고 지급가능성이 높으며 합리적 추정이 가능하다” → **reporting date에 provision이 필요할 수 있음.** citeturn739782view5

고객계약 측에서도 IFRS 15는 unsatisfied performance obligations를 재무제표 공시에서 별도로 다룹니다. IASB의 2024 IFRS 15 PIR staff paper는 transaction price allocated to remaining unsatisfied performance obligations와 향후 revenue recognition 예상시기를 disclosure 대상으로 설명합니다. 이것 역시 “backlog는 0가치/0영향”이라는 의미가 아니라, 아직 revenue를 인식하지 않은 계약상 수행의무라는 뜻입니다. citeturn225914view1

따라서 **재무회계 recognition rule을 simulation objective로 그대로 가져오면 안 됩니다.** 회계는 외부재무보고의 liability/revenue recognition을 결정하고, dispatch simulation은 정책의 경제적·서비스적 결과를 비교합니다. 회계상 아직 liability가 없는 late backlog에도 simulation에서는 이미 서비스 실패와 미래 cost-to-go가 있습니다.

## 사용자의 ledger에 적용할 수학적 수정

현재 형태를 다음과 같이 두겠습니다. 주문 \(j\)의 due time을 \(d_j\), 수량을 \(q_j\), 단위·시간당 tardiness rate를 \(r_j\), 실제 완료시각을 \(C_j\), horizon을 \(H\)라 하면 현재 ledger는 사실상

\[
C_{\text{tard}}^{\text{old}}
=
\sum_{j:C_j\le H}
r_j q_j(C_j-d_j)^+
\]

입니다. 따라서 \(C_j>H\)이면 주문이 이미 며칠 늦었더라도 정확히 0입니다.

### 가장 작은 수정: horizon까지 이미 누적된 tardiness를 인정

all-or-nothing 주문이라면 다음이 가장 단순합니다.

\[
\boxed{
C_{\text{tard}}^{H}
=
\sum_j
r_jq_j
\bigl(\min(C_j,H)-d_j\bigr)^+
}
\]

여기서 완료가 \(H\) 이전이면 기존 tardiness와 동일하고, \(H\)에서 아직 미완료이면

\[
r_jq_j(H-d_j)^+
\]

가 들어갑니다. 즉 “실제 최종 tardiness”를 추정한 것이 아니라 **적어도 horizon까지 확실히 발생한 overdue exposure의 하한**을 인정한 것입니다. 이 접근의 이론적 근거는 truncated horizon에서 terminal state를 0으로 평가하지 말고 terminal value/cost를 부여해야 한다는 finite-horizon DP 원칙에 있습니다. citeturn139503search0turn139503search5 SAP의 per-unit-per-period lateness cost도 동일한 시간누적 구조를 사용합니다. citeturn542409search2

### 부분배송이 있다면 backlog-area가 더 정확하다

부분 fill이 가능한 경우에는 “주문 전체 수량을 최종 close 시각에 한 번 곱하는” 방식보다, 시간별 미배송수량을 적분하는 방식이 자연스럽습니다. \(B_j(t)\)를 시간 \(t\)에 남아 있는 past-due quantity라고 하면:

\[
\boxed{
C_{\text{late},H}
=
\sum_j
r_j\int_{d_j}^{H}B_j(t)\,dt
}
\]

discrete tick \(\Delta t\)에서는

\[
\boxed{
C_{\text{late},H}
=
\sum_t\sum_j
r_j B_j(t)\mathbf 1\{t>d_j\}\Delta t
}
\]

입니다. 한 주문이 due 이후 100개 미납으로 시작해 하루 뒤 40개가 도착하면, 첫날은 100 unit-days, 그 다음날부터는 60 unit-days만 계속 누적됩니다. 이는 SAP의 “amount delivered late × number of late periods”와 Oracle의 quantity × days-late penalty 구조와 같은 방향이며, 부분수량을 자연스럽게 취급합니다. citeturn542409search1turn542409search2turn131305view3

이 formulation에서는 order가 horizon 이후까지 open이어도 \(B_j(H)>0\)이면 이미 발생한 backlog area가 남습니다. 따라서 “닫으면 갑자기 과거 tardiness가 전부 ledger에 등장하지만 열어두면 0”이라는 discontinuity가 사라집니다.

### 미래 cost-to-go까지 비교하려면 terminal value를 추가

위의 accrued cost는 \(H\)까지 이미 생긴 비용만 넣습니다. \(H\) 이후의 미래 영향을 정책 비교에 포함하려면 terminal term을 별도로 둡니다.

\[
\boxed{
J_H
=
C_{\text{running},[0,H]}
+
C_{\text{late},H}
+
V_H(S_H)
}
\]

여기서 \(S_H\)에는 outstanding orders, 남은 수량, truck 위치·상태, plant inventory, in-transit loads 등이 들어가며, \(V_H(S_H)\)는 horizon 뒤의 예상 cost-to-go입니다. truncated DP에 terminal value를 쓰는 것이 Farahmand et al.의 핵심 원리이고, White는 terminal payoff의 오류가 finite-horizon policy 선택에 영향을 줄 수 있음을 분석합니다. citeturn139503search0turn139503search5

실무적으로 \(V_H\)를 구현하는 방법은 세 가지가 있습니다.

첫째, **warm-down/flush horizon**을 추가하여 \(H\)까지 발생한 신규 demand만 평가대상으로 고정한 뒤 시스템이 backlog를 처리하도록 더 오래 run하고, 그 completion cost를 원래 run에 귀속합니다. 이는 가장 해석하기 쉽지만 계산량이 늘고 policy가 horizon을 “알고” 행동하지 않도록 설계를 주의해야 합니다.

둘째, **terminal non-delivery penalty**를 둡니다.

\[
V_H(S_H)
=
\sum_j p_j B_j(H),
\]

여기서 \(p_j\)는 unmet quantity당 비용입니다. SAP의 non-delivery cost, Oracle의 unmet-demand penalty, OR-Tools의 dropped-visit penalty가 이 형태의 실무적 유사사례입니다. citeturn542409search1turn542409search3turn131305view3turn131305view4

셋째, 종료상태로부터 continuation simulation을 짧게 여러 번 돌려

\[
V_H(S_H)\approx
E[\text{future cost}\mid S_H]
\]

를 추정할 수 있습니다. 이것은 terminal value를 future value function의 근사로 보는 dynamic-programming 원칙과 일치하지만, 표본오차가 추가됩니다. citeturn139503search5

### double counting 방지

가장 중요한 것은 **line-stop cost와 tardiness cost의 경제적 의미를 분리하는 것**입니다. 예를 들어:

- line-stop: 실제 생산능력 상실, idle labor/overhead 또는 OEM disruption charge의 proxy;
- tardiness/backlog: 주문 단위의 service failure 또는 downstream lateness의 proxy;
- premium freight: 실제 추가 운송비;
- contractual LD/chargeback: 상대방에 대한 법적 지급의무;
- terminal non-delivery cost: horizon 밖의 future consequence를 근사하는 planning proxy.

같은 피해를 두 항목이 동시에 대리하면 double counting입니다. Oracle은 자체 optimization 문서에서도 같은 cost가 여러 objective에 중복될 수 있음을 경고합니다. citeturn131305view3

예를 들어 \(r_j\)가 이미 “OEM line-down dollar per minute”로 calibration되어 있는데 별도로 actual line-stop dollar/minute를 매 tick 더한다면 중복일 가능성이 큽니다. 반면 \(r_j\)가 customer service/late-order cost이고 line-stop cost는 생산손실이라면 둘은 구별 가능한 손해입니다. 자동차 LK03 역시 delivery accuracy와 production disruption을 별도 지표로 둡니다. citeturn444081view0turn739782view0

### 권장 평가세트

사용자의 경우에는 하나의 “total cost”만 보고 정책을 판단하기보다 최소한 다음을 동시에 보고하는 것이 식별에 유리합니다.

\[
\text{OTIF}_H,
\quad
\sum_j r_j\int_{d_j}^H B_j(t)dt,
\quad
\sum_j B_j(H),
\quad
\text{age distribution of past-due backlog},
\]

그리고 line-stop minutes/cost, premium freight, ordinary transport cost를 별도 열로 유지합니다. 이렇게 하면 “정책 B가 late backlog를 더 많이 실제로 해결했지만 운송비가 더 비싸다”와 “정책 A가 backlog를 horizon 밖으로 숨겨서 싸게 보인다”를 구별할 수 있습니다. 자동차 LK03의 backlog 지속평가, SAP의 late/non-delivery 분리, IATF의 premium freight 별도 monitoring이 이 분해와 일관됩니다. citeturn444081view2turn542409search1turn739782view2

## 확립된 것, 관행, 그리고 확인되지 않은 것

**확립된 공개 규칙**으로는 다음이 강합니다. Odette/AIAG LK03는 미배송·불완전한 reference delivery를 past due로 유지하고 delivery될 때까지 매일 Not OK로 평가합니다. citeturn444081view2 IATF 16949는 supplier performance에 delivery schedule, customer disruption, premium freight를 최소 monitoring 항목으로 요구합니다. citeturn739782view2 SAP와 Oracle은 late demand와 non-delivery/unmet demand를 명시적 별도 penalty로 모델링합니다. citeturn542409search1turn131305view3 IAS 37은 period-end에 이미 존재하는 probable, estimable obligation을 provision으로 인식하며, executory backlog 자체와 이미 발생한 obligation을 구별합니다. citeturn739782view5turn160630view0

**계약상 흔히 볼 수 있으나 보편적이지 않은 관행**은 per-minute line-down chargeback, supplier-caused expedite reimbursement, per-day/per-week liquidated damages입니다. Navistar의 2025 사례는 $1,000/min과 $325/min이고, Alstom 2023은 5%/week, 최근 SEC 공개 계약 한 건은 delayed amount의 0.05%/day입니다. 이 수치들은 개별 계약·회사 예시이며 “typical industry rate”로 일반화할 근거는 없습니다. citeturn444081view3turn907698view3turn907698view1

**이번 조사에서 공개적으로 검증하지 못한 것**은 다음입니다. 자동차 OEM 전체의 대표적인 $/minute line-down 산업 평균: **not found**. 현재 Walmart가 공개 1차 문서에서 규정하는 period-end open-PO OTIF SQL/denominator 세부 규칙: **not found**. MMOG/LE 자체 문서의 독립적인 open-past-due 계산식: **not found**. Kinaxis, Blue Yonder, o9 현행 제품의 공개된 완전한 objective formula로서의 exact terminal non-delivery penalty: **not found**. 이 항목들은 비공개 계약·고객 portal·제품설정에 존재할 수 있지만, 공개 검증자료 없이 추정해서는 안 됩니다.

### 사례별 공개 URL

주요 1차·권위 자료는 Odette/AIAG LK03: `https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf`, IATF sanctioned interpretations: `https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf`, Navistar Supplier Guidelines: `https://navistarsupplier.com/Documents/Supplier%20Guidelines/NavistarSupplierGuidelines_V1.7_January_2025_rev1.7.pdf`, FCA carrier terms: `https://fcagroup.esupplierconnect.com/irj/go/km/docs/SC_Suppliers/Anonymous%20Site/NAFTA_Reference_docs/Motor%20Carrier%20Transportation%20Contract%20%28Inbound%20and%20Outbound%29%20-%20Final.pdf`, SAP IBP Help: `https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/`, Oracle ASCP Guide: `https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm`, IFRS IAS 2: `https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards/english/2021/issued/part-a/ias-2-inventories.pdf`, IFRS IAS 37: `https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards/english/2022/issued/part-a/ias-37-provisions-contingent-liabilities-and-contingent-assets.pdf`, Google OR-Tools penalties: `https://developers.google.com/optimization/routing/penalties`, D. J. White (1995), *Operations Research* 43(5):862–869: `https://doi.org/10.1287/opre.43.5.862`, Farahmand et al. (2016), *Proceedings of AAAI-16*: `https://ojs.aaai.org/index.php/AAAI/article/download/10397/10256`. citeturn444081view2turn739782view2turn444081view3turn515839view0turn542409search2turn131305view3turn739782view4turn160630view0turn131305view4turn139503search0turn139503search5

## 귀사 시뮬레이션에 대한 권고

| 권고 | 근거 |
|---|---|
| 완료시에만 tardiness를 인식하는 현 ledger를 폐기하고, 최소한 \(r_jq_j(\min(C_j,H)-d_j)^+\)를 사용 | finite-horizon terminal-value 원칙: White (1995), Farahmand et al. (2016); SAP per-period late cost citeturn139503search0turn139503search5turn542409search2 |
| 부분 fill이 가능하면 \(\sum_j r_j\int_{d_j}^{H}B_j(t)\,dt\) 형태의 overdue-backlog area를 사용 | SAP late quantity × late periods, Oracle quantity × days late 구조 citeturn542409search1turn131305view3 |
| \(H\)의 remaining backlog에는 별도 \(V_H(S_H)\) 또는 non-delivery penalty를 둠 | SAP non-delivery cost, Oracle unmet-demand penalty, OR-Tools dropped-visit penalty citeturn542409search1turn542409search3turn131305view3turn131305view4 |
| OTIF denominator는 \(d_j\le H\)인 모든 주문, numerator는 due까지 **in full** 완료된 주문만 포함 | Odette/AIAG LK03; GDLS due-in-month denominator citeturn444081view2turn514506view6 |
| open past-due 주문은 KPI에서 삭제하지 말고 backlog age와 remaining qty를 별도 보고 | LK03: 미배송/불완전은 delivered될 때까지 past due·Not OK citeturn444081view2 |
| line-stop, tardiness, premium freight, contractual LD를 서로 다른 ledger component로 유지하고 동일 피해의 중복계상을 점검 | IATF 별도 monitoring; Oracle objective double-counting 경고 citeturn739782view2turn131305view3 |
| 실제 line-stop charge는 “부품이 늦은 시간”이 아니라 실제 lost-production/disruption 시간과 연결 | LK03 disruption 구분; Navistar 실제 $/minute chargeback 사례 citeturn739782view0turn444081view3 |
| 현재 15-pair 결과는 flaw의 증거로 단정하지 말고 corrected ledger로 동일 seed를 재평가 | right-censoring과 terminal payoff는 별도 평가가 필요하다는 통계·MDP 원리 citeturn139503search1turn139503search0 |