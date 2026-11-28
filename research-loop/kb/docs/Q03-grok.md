---
id: Q03-grok
question_id: Q03
domain: logistics
source: grok
title: 섞이는 재고에서 흐름 잇기 — 어느 입고가 어느 완성으로 갔는지 배분하는 방법
origin: 계측(v1306) T1 — 공장 재고가 품목별 숫자 하나라 로트를 ID 로 못 잇고, 실제 증감 순서에 따른 수량 배분으로 잇기로 함
---
# Q03 · 그록 원문

- 질문: 섞이는 재고에서 흐름 잇기 — 어느 입고가 어느 완성으로 갔는지 배분하는 방법
- 그록 id: 20261128004842-zykz
- 저장: 2026-11-28 10:13 KST

---

재고를 수량만으로 다룰 때 납품을 하류 결과에 어떻게 귀속시키는지, 표준 정의와 일차 문헌을 웹에서 확인하겠습니다.일차 문헌의 정의와 수식을 확인하기 위해 핵심 페이지를 엽니다.익명 재고(공장·품목당 수량 하나)에 사후에 붙인 입고→배치→오더 연결은 장부 규칙이다. 어느 입고 물량이 어느 배치에 물리적으로 들어갔는지는, 입고 시점에 로트 식별을 남기지 않았다면 복원되지 않는다.

## (a) 페깅과 로트 계보

**확정 (SAP PP/DS 도움말).** 페깅은 같은 페깅 영역(같은 제품·로케이션·계정지정·계획버전)의 입고·재고 요소를 수요 요소에 수량으로 잇는 계획 연결이다.

- 동적 페깅: 계획이 바뀌면 기존 연결을 지우고 다시 만든다. 일반적으로 오래 유지되지 않는다. 저장위치·배치에 묶이지 않는다.
- 고정 페깅: 입고(또는 그 일부 수량)를 수요에 고정한다. 문서가 바뀌어도 유지되며, 수동 고정은 시스템이 바꾸지 못한다. 이렇게 묶인 구성품은 다른 경쟁 오더가 가져가지 못한다.
- 동적 페깅 전략은 수요를 이른 것부터 처리한다. 「가장 이른 입고(FIFO)」는 페깅 구간 안에서 가용시각이 이른 입고부터 소진한다. 「적시 입고」는 수요 시각에서 과거로 찾고, 없으면 미래로 찾는다.

이것은 계획 배정이다. 익명 재고의 물리 계보가 아니다.

**확정 (GS1 EPCIS/CBV 구현 지침 2.0, 2023-03 비준; EPCIS 2.0, 2022-06 비준).** TransformationEvent는 입력이 전부 또는 일부 소비되고 출력이 생기는 비가역 사건이다. 표준 문장: 어떤 입력이든 각 출력에 어떤 식으로든 기여했을 수 있다. 혼합·벌크는 입력 목록과 출력 목록(클래스+수량, 예: GTIN+로트, 리터)으로 적는다. 긴 가동은 같은 transformationID로 여러 이벤트를 잇는다. 표준은 “이 입고의 몇 %가 이 출력 로트에 들어갔다”를 정하지 않는다. 전진 추적은 “영향을 받았을 수 있는 출력”이다.

**확정 (OPC UA ISA-95 공통 객체 모델이 요약한 ANSI/ISA-95.00.02).** Material Lot·Sublot은 Material Definition의 고유 식별 인스턴스다. 로트는 다른 로트·서브로트로 조립될 수 있고 Quantity를 가진다. 목적에 품질 분석·리콜을 위한 사용 자재 추적이 있다. 재고를 수량 하나로 합치면 이 모델의 식별이 사라진다. 사후 배분은 그 식별의 복원이 아니다.

GE의 ISA-95 구현 문서: 부모 로트 수량은 자식 서브로트 수량의 합이 아니다. 이것은 그 제품의 구현 설명이지, 표준의 보존식은 아니다.

## (b) FIFO / LIFO / 비례

세 규칙은 같은 증감 로그에서 서로 다른 입고에 지연을 배분한다. 보존(들어간 수량 = 배분된 수량)은 규칙을 바꿔도 성립할 수 있다.

| 규칙 | 지위 | 정의 | 익명 재고에서 말할 수 있는 것 |
|---|---|---|---|
| FIFO | IAS 2 원가 공식 (가정) | IAS 2.27: 먼저 매입·생산된 재고가 먼저 판매된다고 가정. 기말 재고는 가장 최근 분 | 원가 흐름. 물리 흐름이라는 표준 주장은 없다 |
| 가중평균 | IAS 2 원가 공식 | IAS 2.27: 기초와 기간 중 유사 품목의 가중평균. 기간 단위 또는 입고 때마다 | 수량 비례의 원가 버전 |
| 개별법 | IAS 2.23–24 | 보통 교환 가능하지 않은 품목, 특정 프로젝트용에만. 대량으로 교환 가능하면 부적절 (이익을 고를 수 있음) | 로트 식별이 있을 때만 |
| LIFO | IFRS에서 금지 | IAS 2에서 허용되지 않음 (IAS 2.BC9–BC21). 미국 GAAP 본문은 이번 조사에서 열지 못함 | — |
| 비례 귀속 | ISO 22095-2 매스밸런스 | 크레딧을 수율 또는 출력 분포에 따라 출력에 배정 | 장부상의 특성 배분 |
| 비비례 귀속 | 같은 표준 | 개별 출력이 총출력에서 차지하는 비율과 무관하게 크레딧을 배정 | 한 출력에 특성을 몰아줄 수 있음 |

**확정 (ISO 22095:2020, 3.3.4).** 매스밸런스는 지정 특성이 있는 투입과 없는 투입을 정해진 기준으로 혼합하는 모델이다. 주 1: 지정 특성의 비율은 평균으로만 처음 비율과 맞고, 출력마다 달라지는 것이 보통이다. 도입부: 모델마다 출력 안에 그 특성이 물리적으로 있는 정도가 다르다. 매스밸런스 출력 주장은 그 배치 안의 물리 함량이 아니다.

**확정 (UNTP Chain of Custody, 초안·파일럿용).** 변환에 쓴 배분 규칙(FIFO, LIFO, 비례 혼합)은 수량만으로는 복원되지 않으며, 하류 매스밸런스 결과를 바꾼다. UNTP는 그 규칙을 아직 지정하지 않는다.

물리적 FIFO가 자동차 입고의 표준 귀속이라는 일차 문헌은 찾지 못했다.

## (c) OCEL 2.0과 수렴·발산

**확정.** van der Aalst, SEFM 2019 (LNCS 11724, pp. 3–25): 수렴은 한 이벤트가 여러 케이스에 해당하는 것, 발산은 한 케이스 안에 같은 액티비티의 인스턴스가 여러 번인 것이다. 전통 로그로 평탄화하면 이벤트가 복제된다.

OCEL 2.0 (Berti 외, 2023-10-16 명세, arXiv:2403.01975, 2024): 이벤트는 여러 객체와 관계(E2O)를 갖고, 한정자(qualifier)로 역할(입력/출력 등)을 적을 수 있다. 객체–객체 관계(O2O)와 시간에 따라 바뀌는 객체 속성도 있다. 한 소비 이벤트에 입고 여러 개와 배치·오더를 같이 매달 수 있어, 수렴을 이벤트 복제 없이 남긴다.

OCEL 2.0 안에 수량 보존이나 FIFO·비례 배분 규칙은 찾지 못했다. 병합·분할의 수량 몫은 속성을 따로 넣지 않으면 명세가 정하지 않는다.

## (d) 장부 귀속과 인과 귀속

장부 귀속(페깅, FIFO, 가중평균, 매스밸런스 크레딧)은 기록된 수량을 규칙으로 나눈 결과다. 그 입고를 빼면 라인스톱·지연이 얼마나 줄지를 주지 않는다.

**확정 (Shapley 1953, *Contributions to the Theory of Games* II; 식은 Wikipedia가 같은 출처로 수록).** 플레이어 \(i\)의 값은 모든 연합에 대한 한계공헌의 평균이다.

\[\varphi_i(v)=\sum_{S\subseteq N\setminus\{i\}}\frac{|S|!\,(n-|S|-1)!}{n!}\bigl(v(S\cup\{i\})-v(S)\bigr)\]

효율성: \(\sum_i\varphi_i(v)=v(N)\). 한 번의 「이 입고를 제거」는 전체 연합에서 뺀 한계 \(v(N)-v(N\setminus\{i\})\) 하나일 뿐, Shapley 값이 아니다.

장갑 게임(Wikipedia, Shapley 값 예): 오른손 장갑 2, 왼손 장갑 1, 쌍이 있어야 가치 1. Shapley는 왼손 \(2/3\), 오른손 각 \(1/6\). 전체가 모인 뒤 오른손 하나를 빼면 한계는 0(다른 오른손이 있음)이고, 왼손을 빼면 한계는 1이다.

조립 배치가 부품 여러 개를 동시에 요구하면 특성함수 \(v\)가 이와 같은 보완 구조가 될 수 있다. 그때 단일 제거의 합은 \(v(N)\)을 넘을 수 있고, Shapley는 넘지 않는다. 입고 납품의 라인스톱·OTIF에 Shapley 또는 단일 제거를 쓰라는 물류 표준은 찾지 못했다. \(v\)를 어떻게 정의할지도 표준에 없다. 짝 시드 재실행은 그 시나리오의 한계효과이고, 모든 연합의 평균은 아니다.

## (e) 감사 가능한 최소 로그

원시 로그와 배분 결과를 분리한다.

원시 이벤트마다: 시각(틱), 공장, 품목, 부호 있는 수량과 단위, 종류(입고·배치소비·스크랩·조정), 입고 ID 또는 배치·작업오더 ID. GS1의 what·when·where·why에 대응한다. 여러 부품을 한 배치가 쓰면 한 이벤트(또는 같은 ID로 묶인 이벤트)에 입력 전부를 남긴다.

**보존 (UNTP가 명시한 식).** 기초 + 입고 − 출고 ± 변환 = 기말. 품목·공장별로 성립해야 하고, 음수 잔량과 설명 없는 조정은 실패다. 이 검사는 배분 전에 원시 로그만으로 한다.

배분 층은 별도다. (원천 이벤트, 소비 이벤트, 수량, 규칙 이름)을 남긴다. 검사: 한 입고에서 나간 배분 합 ≤ 입고 수량(잔여 재고를 남기면 그 잔여까지 포함해 입고 수량과 일치), 한 소비로 들어온 배분 합 = 소비 수량. 규칙 이름은 필수다. UNTP: 수량이 규칙을 복원하지 못한다.

## 이 시뮬레이터에 대한 권고

| 권고 | 근거 |
|---|---|
| 사후 배분 결과를 물리 계보·원인으로 쓰지 않는다. 익명 풀에서는 소비 시점에 풀에 남아 있던 입고의 가능성 집합까지만 표준이 말한다. | GS1 EPCIS TransformationEvent; ISO 22095:2020 매스밸런스 3.3.4 |
| 정책 비교용 수량 분할은 로그와 분리된 하나의 고정 규칙으로만 한다. FIFO는 원가·페깅 관행, 비례는 매스밸런스 귀속이다. 규칙을 바꾸면 어느 입고가 지연을 맡는지만 바뀐다. | IAS 2.25–27; SAP PP/DS 페깅 전략; ISO 22095-2 비례/비비례; UNTP |
| 라인스톱 (a)와 오더 지연 (b)의 한계 가치는 같은 시드에서 그 입고를 뺀 재실행으로만 말한다. Shapley는 그 한 번과 다르고, 조립 시스템에 대한 표준 적용은 찾지 못했다. | Shapley 1953; 장갑 게임 예 |
| 감사는 원시 증감의 보존식, 배분표의 수량 합, 규칙 식별자. 배분으로 원시 로그를 덮어쓰지 않는다. | UNTP 보존식; GS1 이벤트 차원 |

자동차 입고 DES에서 FIFO·LIFO·비례 중 하나를 인과적으로 올바른 규칙이라고 정한 일차 문헌은 찾지 못했다.

출처:
SAP Help Portal, Pegging (PP/DS) — https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html
SAP Help Portal, Fixed Pegging — https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/a262af505f369e04e10000000a441470.html
SAP Help Portal, Dynamic Pegging — https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/862ac95360267614e10000000a174cb4.html
SAP Help Portal, Pegging Strategy — https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/892ac95360267614e10000000a174cb4.html
GS1, EPCIS and CBV Implementation Guideline, Release 2.0, Ratified Mar 2023 — https://ref.gs1.org/guidelines/epcis-cbv/
GS1, EPCIS Standard, Release 2.0, Ratified Jun 2022 — https://ref.gs1.org/standards/epcis/
OPC Foundation, ISA-95 Common Object Model, 4.2 ISA-95 Summary — https://reference.opcfoundation.org/specs/OPC-10030/4.2
OPC Foundation, 8.4.3.5 MaterialSublotType — https://reference.opcfoundation.org/ISA-95/v100/docs/8.4.3.5
GE Vernova, Material Lots and Sublots — https://www.gevernova.com/software/documentation/workflow/r_wf_material_lots_and_sublots.html
ISO 22095:2020, Chain of custody — General terminology and models (iteh 미리보기 본문) — https://standards.iteh.ai/catalog/standards/iso/34b88eb9-49a3-40a7-a59e-28edfe859580/iso-22095-2020
ISO 22095-2, Chain of custody — Mass balance (iteh에 실린 용어: attribution, non-proportional attribution) — https://standards.iteh.ai/catalog/standards/iso/2f658490-9eba-40e4-839f-b03804e1f95c/iso-22095-2
UNECE UNTP, Chain of Custody and Mass Balance — https://untp.unece.org/docs/design-patterns/ChainOfCustody
IFRS Community, Cost Formulas for Inventories (IAS 2.23–27, BC9–BC21 인용) — https://ifrscommunity.com/knowledge-base/fifo-lifo-weighted-average-cost/
Berti et al., OCEL 2.0 Specification, 16 Oct 2023 (arXiv:2403.01975, 2024) — https://ar5iv.labs.arxiv.org/html/2403.01975
van der Aalst, Object-Centric Process Mining: Dealing with Divergence and Convergence in Event Data, SEFM 2019, LNCS 11724, pp. 3–25 (PADS 요약) — https://www.pads.rwth-aachen.de/cms/pads/der-lehrstuhl/aktuelle-meldungen/~gehtw/sefm-keynote-on-object-centric-process-m/?lidx=1
Shapley value (식·장갑 게임·1953년 서지) — https://en.wikipedia.org/wiki/Shapley_value
