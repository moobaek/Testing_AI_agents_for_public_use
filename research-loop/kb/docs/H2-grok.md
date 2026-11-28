---
id: H2-grok
question_id: H2
domain: logistics
source: grok
title: 지각 비용 가설 · 실제 — 라인 정지 청구 · 지연 위약금 · 납품 지표의 기말 미납 처리 · 계획 소프트웨어 벌점
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H2 · 그록 원문

- 질문: 지각 비용 가설 · 실제 — 라인 정지 청구 · 지연 위약금 · 납품 지표의 기말 미납 처리 · 계획 소프트웨어 벌점
- 그록 id: 20261127234305-uxyl
- 저장: 2026-11-28 09:13 KST

---

웹에서 1차 자료와 공신력 있는 정의를 찾아, 미완 주문이 지연 완료보다 싸게 보이는 문제를 어떻게 비용화하고 측정하는지 확인하겠습니다.1차 자료(VDA, Siemens, IATF, 계획 소프트웨어, 계약상 지체상금)를 직접 열어 수치와 정의를 대조하겠습니다.미완 주문을 지연비 0으로 두는 방식은, 연 자료 어디에도 표준 원가로 나오지 않습니다. 표준 이름은 찾지 못했습니다. 확립된 처리만 보면, 납기 후 미납은 주문이 닫히기 전에 이미 시간이 쌓이고, 기간 말 백로그는 정시 실적에서 빠지지 않습니다.

## 확립된 것

**(a) 라인 정지.** Siemens Senseye, *The True Cost of Downtime 2024*는 대형 자동차 공장의 비계획 정지 비용을 시간당 230만 달러(초당 600달러 초과)로 적습니다. 같은 보고서는 이를 2019년의 약 2배, 대형 공장의 연간 유휴 라인 비용을 6억 9,500만 달러(5년 전의 1.5배)로 적습니다. 이것은 OEM 자신의 다운타임 추정치입니다. OEM이 공급사에 청구하는 분당·시간당 요율표는 1차 계약에서 찾지 못했습니다.

공급사 청구의 공개 예는 BERCO S.p.A. 작업지침(발행·개정 2023-05-15)입니다. 공급사 부적합 또는 미납이 라인 정지를 일으키면, 정지 시간과 투입 인원으로 비용을 공급사에 청구합니다. 노무 62 €/시간·FTE, 설비 정지 전액은 기계가공·조립·도장 333.00 €/기계·시간, 단조 1,056.00 €/기계·시간입니다. 시계는 부품이 없어 라인이 선 시간입니다.

**(b) 프리미엄 운임.** IATF 16949:2016 8.4.2.4(2020년 8월 Sanctioned Interpretations에 재수록)는 최소한 납품 일정 실적과 프리미엄 운임 발생 횟수를 감시하게 합니다. 금액 공식은 없습니다. SI 19의 변경 이유는, 프리미엄 운임은 이미 고객만족 9.1.2.1에 있고 공급사 프리미엄 운임 횟수는 조직 QMS 범위 밖인 내부 지표라고 적습니다. 표 추출이 흐려 조항 (d)가 삭제됐는지는 확인하지 못했습니다. Ford IATF CSR(IATF Global Oversight 게시 PDF, Ford 저작권 2026)은 100% 정시 납품을 기대하고, 하청에도 100%를 요구하며, 지연으로 인한 하청 프리미엄 운임을 감시·최소화하라고 합니다(should). 누가 내고 어떻게 부킹하는지는 그 문서에 없습니다. VDA 구매조건 권고(2023-03-17, 비구속)는 경과실 지체배상 한도 안에 추가 운임을 넣습니다.

**(c) 지체상금.** 법정 일률 요율은 찾지 못했습니다. 독일 BGB § 339는 채무자가 지체에 빠지면 약정 위약벌이 발생한다고 합니다. 인도 완료가 조건이 아닙니다. § 286(2)는 달력상 기일이 있으면 최고 없이 지체입니다. § 288은 금전채무의 지체이자(연 기준금리+5%p, 소비자 아닌 보수채권은 +9%p)이며, 부품 지연의 일당이 아닙니다. 미국 UCC § 2-718(1)은 예정 손해액이 예상 또는 실제 손해에 비추어 상당해야 하고, 과대하면 위약벌로 무효라고만 합니다. 일당인지 인도 시 일시 평가인지는 정하지 않습니다.

영국 대법원 *Triple Point Technology Inc v PTT Public Company Ltd* [2021] UKSC 29(선고 2021-07-16) 보도자료: 조항은 납기일부터 발주자가 작업을 인수하는 날까지 지연 일당입니다. 쟁점은 종료 전에 완료되지 않은 작업에도 이 일당이 발생하느냐였습니다. 대법원은 만장일치로, 문언에 따르되 일반적으로 지체상금은 계약 종료까지 발생하고 그 후 일반 손해로 넘어간다는 이해를 확인했습니다. 종료 전에 완료된 작업에만 발생한다는 항소심은 상업적 현실과 맞지 않는다고 했습니다. 일당은 미완인 채로 흐릅니다.

VDA 권고 구매조건 VII: 공급사는 지체 손해를 배상합니다. 다만 일실이익과 조업 중단 손해는 제외합니다. 경과실은 추가 운임, 재장착, 그리고 유예 후 또는 급부 이익이 없어진 뒤의 대체 구매 추가비용으로 제한됩니다. 전액 라인 정지비를 공급사에 넘기는 것은 이 권고의 기본이 아닙니다. 개별 계약이 이를 바꾸면 그 계약의 문제입니다.

**(d) KPI.** VDA 권고 5011(버전 1.0, 2020년 5월)과 Odette/AIAG LK03(v2.01, 2020년 5월)은 같습니다. 납품정확도는 수량과 시각입니다. 측정점은 인코텀즈상 위험 이전입니다.

구간이 정확(1)하려면 그 구간의 실적 수량 = 소요 수량이고, 이전 구간의 미납(Rückstand)이나 과납이 없어야 합니다. 하나라도 아니면 0입니다. 미납을 그 구간에 정확히 만회해도 0입니다. 소요도 납품도 없는 구간은 미납이 있어도 측정에서 뺍니다. 여러 납품은 구간 합으로만 봅니다.

\[
\text{Delivery accuracy \%}=\frac{\sum \text{정확한 구간}}{\sum \text{측정 대상 구간}}\times 100
\]

예시(LK03·VDA 5011): 월 100, 화 50(백로그 −50)이면 월=1, 화=0. 수요일은 소요 0·납품 0이라 제외(백로그 −50이어도). 목요일에 50을 넣어 백로그를 0으로 맞춰도 그 날은 0입니다. 주간은 (1+0+0+1)/4=50%입니다.

IATF는 이 비율의 공식을 주지 않습니다. 납품 일정 실적 감시만 요구합니다. Ford CSR은 100% 정시입니다. 얼리·레이트 허용 창은 그 문장에 없습니다. Walmart OTIF의 공식 문서와, 소매에서 기간 말 미입고를 분자·분모에 넣는 1차 정의는 찾지 못했습니다. MMOG/LE 평가서 본문의 채점식도 찾지 못했습니다. LK03이 MMOG/LE용 KPI 권고입니다.

**(e) 계획 소프트웨어.** SAP IBP 2002 샘플 모델 템플릿(SAP Help PDF): 기본은 고객 수요를 제때에 맞춥니다. 못 맞춘 수량은 다음 기간으로 넘기지 않고 lost sales입니다. `NONDELIVERYCOSTRATE`는 고객 수요 중 총 고객 입고로 못 맞춘 수량의, 단위·기간당 비용이고, 수요와 입고의 차이에 비례합니다. 지연 납품을 켜면 `CONSDEMLATEDELIVCOSTRATE`는 단위·기간당 지연 비용이고, 늦게 납품된 수량에 매 기간 발생합니다. 비용 = 이 단가 × 늦은 기간 수 × 늦은 수량입니다. `CONSDEMLATEDELIVMAX`는 늦어도 되는 최대 기간 수입니다.

Kinaxis, Blue Yonder, o9, OR-Tools의 미납·지연 페널티 공식은 찾지 못했습니다. OR-Library(Beasley)의 단일기계 총가중지연은 모든 작업에 완료시각 \(C(j)\)가 있고 \(T(j)=\max\{C(j)-d(j),0\}\), 목적 \(\sum w(j)T(j)\)입니다. 미완을 \(T=0\)으로 두는 목적이 아닙니다.

**(f) 회계.** IFRS 재단의 IAS 37 요약: 충당부채는 현재 의무이고 자원 유출이 개연적일 때 인식하며, 보고기간 말에 정산하거나 제3자에게 이전하기 위해 합리적으로 지급할 금액으로 측정합니다. 미래 영업손실은 기간 말 의무가 없어 인식하지 않습니다. 유출이 개연적이지 않거나 신뢰성 있게 측정할 수 없으면 우발부채로 주석만 합니다. 자동차 미결 수주의 지연비를 이 기준이 직접 적은 문장은 찾지 못했습니다. 미국 ASC 450 원문도 열지 못했습니다. 열린 수주 잔량 자체를 재고나 매출로 잡는 기준은 찾지 못했습니다.

## 다툼·관행

일당 0.1–0.5%, 주당 약 0.5%, 상한 5–10% 같은 숫자는 개별 계약 예이지 법이나 OEM 공통 요율이 아닙니다. 이번 조사에서 그 조항의 원계약을 열지는 못했습니다. VDA 권고는 조업 중단 손해를 지체배상에서 빼므로, Siemens의 시간당 230만 달러를 공급사 청구액으로 쓰면 권고 약관과 어긋납니다. OEM 내부 시뮬레이션의 자체 손실로는 그 보고가 쓰는 대상과 같습니다.

## 우리 장부

지금 구조는 닫히는 순간에만 (늦은 틱)×수량×단가를 넣고, 지평 말에 열린 주문은 0입니다. 그러면 늦은 주문을 지평 안에 끝내는 쪽이, 그대로 두는 쪽보다 지연비가 커집니다. 정시율은 납기가 지평 안에 있던 주문 중 납기까지 닫힌 비율이므로, 늦게라도 닫으면 분모에는 남고 분자에는 못 들어가며, 아예 안 닫으면 구현에 따라 비용만 0이 됩니다. VDA 예시처럼 백로그를 나중에 맞추면 그 구간은 0점인데 비용은 그때 처음 생깁니다.

| 권고 | 근거 |
| --- | --- |
| 납기 다음 틱부터 주문이 열려 있는 동안 매 틱 \(수량\times\text{단가}\)를 넣는다. 지평 말에 아직 열려 있으면 그 누적을 0으로 지우지 않는다. 최소치는 완료시각을 지평 말로 본 \(T=\max(H-d,0)\times수량\times\text{단가}\)이다. | [2021] UKSC 29 보도자료: 일당은 종료까지, 미완이어도 발생. SAP IBP 2002: 지연비 = 단가 × 늦은 기간 수 × 늦은 수량, 늦은 수량에 기간마다 발생. |
| 지평 말 미납 잔량에는 그 누적 지연비 이상의 미납 비용을 둔다. 기본은 미납을 다음 기간으로 넘기지 않고 그 기간의 lost sales로 비용화한다. | SAP IBP 2002 `NONDELIVERYCOSTRATE`: 단위·기간당, 수요−입고에 비례. 기본은 미납을 이월하지 않음. |
| OTIF 분모는 납기가 런 안에 있는 주문이다. 납기까지 미완료는 실패로 남긴다. 백로그를 정확히 만회한 구간도 실패다. 소요 0이고 출고 0인 구간만 제외한다. | VDA 5011, Odette/AIAG LK03 v2.01 |
| 라인 정지는 지금처럼 자재가 없어 배치를 못 여는 동안 매 스텝 부과한다. 230만 달러/시간은 공급사 청구 단가로 쓰지 않는다. | Siemens 2024. BERCO 2023은 정지 시간×요율의 공개 청구 예. VDA 구매조건(2023-03-17)은 조업 중단 손해를 지체배상 기본에서 제외. |

이렇게 바꾸면, 같은 시드에서 늦은 주문을 더 닫는 정책은 지연비가 줄거나 같아져야 합니다. 지금은 그 정책이 검열되어 있던 지연을 처음 장부에 올려 비용이 커집니다.

출처:
Siemens Senseye, The True Cost of Downtime 2024 — https://s3.amazonaws.com/worksafety247/pdfs/2026-10-27-Siemens-true-cost-of-downtime-WorkSafety247.pdf
BERCO S.p.A., PS_003 Sorting, reworking and repair / line stop / supplier’s charges (2023-05-15) — https://www.berco.com/wp-content/uploads/2023/09/PS_003_QAM_EN_SORTING-REWORKING-AND-REPAIR-ACTIVITIES_LINE-STOP_SUPPLIERS-CHARGES.pdf
IATF, IATF 16949:2016 Sanctioned Interpretations (August 2020), SI 19, 8.4.2.4 — https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf
Ford Motor Company, IATF Customer Specific Requirements (IATF Global Oversight PDF, 8.4.2.4) — https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/11/Ford-IATF-CSR_Nov-2026-SCCAF.pdf
VDA, Purchase Conditions, recommendation dated 17 March 2023, sections VI–VII — https://www.vda.de/dam/jcr:68a10251-abad-452f-ad34-f5588f3d4358/Purchase%20Conditions.pdf
BGB § 286 Verzug des Schuldners — https://www.gesetze-im-internet.de/bgb/__286.html
BGB § 288 Verzugszinsen und sonstiger Verzugsschaden — https://www.gesetze-im-internet.de/bgb/__288.html
BGB § 339 Verwirkung der Vertragsstrafe — https://www.gesetze-im-internet.de/bgb/__339.html
UCC § 2-718 Liquidation or Limitation of Damages — https://www.law.cornell.edu/ucc/2/2-718
UK Supreme Court, Triple Point Technology Inc v PTT Public Company Ltd, case UKSC/2019/0074 — https://www.supremecourt.uk/cases/uksc-2019-0074.html
UK Supreme Court, Press summary [2021] UKSC 29 (16 July 2021) — https://supremecourt.uk/uploads/uksc_2019_0074_press_summary_f760c304b7.pdf
VDA Empfehlung 5011, Bewertung von logistischer Lieferleistung (Version 1.0, Mai 2020) — https://www.vda.de/dam/jcr:5fc0cced-2e30-4c34-aa13-945cd04b99b5/VDA%20Empfehlung%205011%20V.pdf
Odette/AIAG, Key Performance Indicators for Automotive Supply Chain Management, LK03 v2.01 (May 2020) — https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf
SAP, IBP 2002 Sample Planning Model Template (SAPIBP1), non-delivery and late-delivery key figures — https://help.sap.com/doc/13d8ead8d99e478ba7644a9fc8f838e7/2002/en-US/IBP_2002_for_Cross_Topics_SAPIBP1_Planning_Model_Template.pdf
J. E. Beasley, OR-Library, Weighted tardiness — https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html
IFRS Foundation, IAS 37 Provisions, Contingent Liabilities and Contingent Assets — https://www.ifrs.org/issued-standards/list-of-standards/ias-37-provisions-contingent-liabilities-and-contingent-assets/
