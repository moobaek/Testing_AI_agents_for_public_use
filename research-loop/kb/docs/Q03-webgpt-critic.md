---
id: Q03-webgpt-critic
question_id: Q03
domain: logistics
source: webgpt-critic
title: 섞이는 재고에서 흐름 잇기 — 어느 입고가 어느 완성으로 갔는지 배분하는 방법
origin: 계측(v1306) T1 — 공장 재고가 품목별 숫자 하나라 로트를 ID 로 못 잇고, 실제 증감 순서에 따른 수량 배분으로 잇기로 함
---
# Q03 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q03 비판적 검토 — 합쳐진 재고의 배송별 귀속은 어디서 실패하는가

조사일: 2026-11-29. 관점: 반대 증거, 실패 사례, 영효과, 식별 불가능성, 숨은 가정 및 반증 가능한 검증.

## 0. 결론과 조사 범위

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q03/webgpt.md 를 master에서 읽었다(조회한 blob SHA: 530fa07077517f23231de32c6eebf2e5636f5a6d). 그 보고서의 표준 설명을 반복하기보다, 다음 질문에 집중한다. **수량이 정확히 맞고 그래프가 그럴듯하더라도 배송 하나의 효과를 잘못 판정할 수 있는가?** 답은 그렇다.

1. SAP의 고정 페깅조차 실행계의 실제 로트 할당이나 정확한 수량 배정을 보장하지 않는다. 특히 MRP 실행 뒤에 고정 관계를 재구성하는 과정의 불완전성을 SAP 스스로 명시한다. 계획 관계를 과거 사실로 동결하는 것만으로는 증거가 생기지 않는다. 근거: https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175143205/a262af505f369e04e10000000a441470.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/922ac95360267614e10000000a174cb4.html
2. FIFO, LIFO, 비례 배분은 같은 장부의 여러 해다. 세 방법을 비교하는 것은 유용하지만, 세 결과의 범위가 모든 가능한 해의 범위를 덮는 것은 아니다. 아래 §3에 반례와 선형계획법으로 구하는 정확한 경계를 제시한다.
3. OCEL은 다대다 관계를 기록하는 형식이지 누락된 관계를 복원하는 알고리즘이 아니다. 실제 데이터에서 잘못된 객체 연결이 관찰되었으며, 탐지 모델의 오탐 문제도 실증되었다. 근거: Sadeghianasl et al. (2026), Information Systems, https://doi.org/10.1016/j.is.2026.102766
4. 배송을 제거했을 때의 비용 변화와 배송에 배분된 관측 비용은 서로 다른 추정 대상이다. Shapley의 합계 보존 성질은 선택한 게임에 대해서만 성립하며, 배송의 정의·대체 가능성·시간 지평·개입 방식이 바뀌면 귀속값도 바뀐다. 특히 중복된 플레이어 정의에 대한 취약성이 수학적으로 알려져 있다. 근거: Kumar et al. (2020), ICML, https://proceedings.mlr.press/v119/kumar20e.html ; Han et al. (2023), IEEE Transactions on Artificial Intelligence, https://doi.org/10.1109/TAI.2022.3195686
5. 동일 시드와 정확한 장부 재생은 필요하지만 충분하지 않다. 지금의 종료 시점 미결 작지 지각 비용 누락은, 완결을 도운 배송을 오히려 불리하게 평가할 수 있다. 이는 제공된 장부 정의로부터 직접 도출되는 반례이며 외부 논문에서 측정한 우리 시스템의 효과가 아니다.

**권고:** 계측은 원래 엔진을 바꾸지 않는 그림자 원장(shadow ledger)으로 추가한다. 화면에서 '관측 사실', '배분 관례', '가능 범위', '반사실 효과'를 분리한다. FIFO가 기준 보기라 하더라도 원인 확정이나 기사·배송·배차 평가에는 사용하지 않는다.

### 범위와 근거 등급

- 대상은 TAKT 자동차 물류판의 (공장, 품목)별 단일 재고 수치, 30초 틱, 약 8.6일 유한 기간, 여러 부품이 동시에 필요한 배치다. Leipzig 판의 24,780틱 및 장부 구조는 프로젝트 제공 조건이다. 독일·체코·일본·한국·미국의 실제 해당 공장에 대한 실측 결과는 아니다.
- [확립] 표준의 명시 조항, 정리, 공식 문서의 기능 제약 또는 산술적으로 증명되는 반례.
- [실증] 공개 실험·조사에서 관찰된 결과. 다른 업종이면 유추의 범위를 명시한다.
- [관례] 계획이나 수량·가치의 배정 규칙. 물리적 사실로 해석하지 않는다.
- [논쟁] 공리나 설계 목적에 따라 결론이 바뀌거나 문헌 내 이견이 있는 주장.
- [제안/유도] 이 보고서가 프로젝트 전제에 적용하여 직접 설계·계산한 예시. 문헌의 실측치나 표준의 필수 항목으로 둔갑시키지 않는다.
- not found = 이번 공개 검색에서 요구한 근거를 확보하지 못함. 존재하지 않는다는 단정이 아니다.

조사 경로: SAP Help/Oracle 공식 계획 기능, OPC Foundation ISA-95 정보 모델, GS1 원문, FDA의 조사 원문과 규정, 곡물 혼합 연구, ISCC 공식 관리체계, OCEL 및 관련 학술 연구, 협력게임 비판과 시뮬레이션 통계 문헌을 검색했다. 주요 원문 또는 출판자 페이지의 제공 내용을 읽었으나 SAP 일부 페이지는 자바스크립트 때문에 직접 열기가 실패하여 공식 검색 인덱스에 제공된 조항에 의존했다. ASABE 실험은 공개 초록으로 확인했으며 원자료·독립 재현은 확인하지 못했다. 2026년 Information Systems 논문은 검색에서 제공된 본문과 표를 확인했으나 출판사 직접 열기는 403이었다. 이러한 자료의 접근 수준과 외삽 제한을 아래에 명시한다.

## 1. 페깅의 실패 — 계획의 정합성은 실행의 진실과 다르다

### 1.1 SAP가 직접 인정하는 예외

[확립: 공급업체 공식 기능 명세] SAP APO/PP-DS의 fixed pegging은 계획 변경에도 할당을 유지하고 dynamic pegging은 계획 상황에 맞춰 다시 계산한다. 그러나 고정 페깅 공식 문서의 Constraints 부분에는 다음 예외가 있다.

| 문서의 제약 | 우리 그래프에 나타날 잘못된 결론 |
|---|---|
| R/3 batch determination과 APO fixed pegging은 상호 자동 통합되지 않는 경우가 있다. | 계획상 A 로트에 붙은 작지를 실제 소비 A라고 판단 |
| 고정 관계를 만들 때 자재 흐름 자체의 최적화가 이뤄지지 않으며, 정확한 할당량을 보장하지 않는 경우가 있다. | 고정 간선이 있다는 이유로 수량까지 정확하다고 간주 |
| 구성품 요구 중 일부에만 고정 페깅하면 완제품 수량이 자동 조정되지 않는다. | 일부 자재만 보고 조립 가능량을 과대평가 |
| 문서가 설명하는 고정 페깅 휴리스틱은 유효기간, 컨테이너 자원 용량, 연속 흐름에 대한 제한을 가진다. | 실제로 쓸 수 없는 재고·시간·설비까지 소비에 기여한 것으로 판정 |
| Interactive backorder processing에서 고정 관계를 고려하지 않을 수 있고 APO production backflush는 지원되지 않는다. | 계획과 실행 관계가 항상 동일하고 불변이라고 오판 |

출처: SAP Supply Chain Management, Fixed Pegging, Constraints, https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175143205/a262af505f369e04e10000000a441470.html . 이 문서는 특정 APO 기능·통합 버전에 관한 설명이지 모든 S/4HANA 설정 또는 모든 고객 구현에 대한 보편 주장으로 확장하면 안 된다. 같은 문서가 동적 재계산이 상세 일정 계획에 예상치 못한 결과를 냈다고 설명하나 고객별 실패 빈도와 금액은 not found.

[확립] SAP의 Including Fixed Pegging in the MRP Run(2025 FPS02) 문서는 MRP 뒤에 고정 관계 생성 휴리스틱을 실행하면 이전 MRP가 만들었던 흐름을 정확히 재현·고정한다고 보장할 수 없다고 경고한다. 이는 이번 사후 귀속 구상에 특히 직접적인 반대 증거다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/922ac95360267614e10000000a174cb4.html

[확립] SAP의 Integration of Pegging에는 RPM의 집계된 구성품 요구에 대해 고정 페깅을 만들 수 없고, 계산된 페깅 수량을 영구 저장하지 못하며, 익명으로 집계된 구성품 요구에서 하위 방향으로 시작하는 주문 맥락 조회가 제한된다고 되어 있다. 즉 집계가 끝난 다음 원래 객체 수준의 연결을 반드시 제공하는 기능은 아니다. https://help.sap.com/docs/PRODUCT_ID/f899ce30af9044299d573ea30b533f1c/2d52c95360267614e10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=latest

### 1.2 FIFO라는 이름이 같아도 시간의 의미가 다르다

SAP의 MRP FIFO Procedure는 계획상 최초 요구를 최초 재고/확정 입고와 연결할 때 요구일과 가용일의 선후 관계가 뒤바뀌어도 처리할 수 있다. 이는 부족·지연을 발견하는 계획 계산에는 자연스럽지만, 실행 중 미래 도착 자재를 실제로 출고했다는 뜻은 아니다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/302fc95360267614e10000000a174cb4.html

Oracle의 Reservations in Supply Chain Planning(26c) 공식 문서는 계획이 로트 예약을 만료일에 관계없이 존중하는 예를 든다. 만료일이 day 6인 로트가 day 10 납기 수요에 예약되어 있을 수 있다는 것이다. 따라서 예약과 실행 가능성의 일치는 시스템 설정이나 추가 검증에 달려 있다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/faupc/reservations-in-supply-chain-planning.html

[제안/반례] 실제 엔진에서 틱 100에 B1이 자재를 소비했고 D2가 틱 101에 들어왔다고 가정한다. 계획 요구-입고 그래프가 B1-D2를 연결할 수 있더라도 실행 재구성에서는 반드시 금지한다. 같은 틱이어도 엔진의 실제 순번이 2인 소비와 순번 3인 입고는 서로 연결할 수 없다.

고정·동적 여부와 관측·추정 여부는 독립된 축이다. 고정된 추정 관계도 여전히 추정이다. 계획상 선점·예약을 실제 엔진의 제약으로 구현한다면 예약은 이후의 소비 순서를 바꾸므로, 이번 무개입 계측과는 별개의 정책 실험이다.

## 2. 로트 계보와 혼합 재료: 표준이 보장하지 않는 범위

### 2.1 EPCIS의 '가능 기여'는 확정 기여가 아니다

[확립] GS1 EPCIS 2.0 계열 공식 표준 §7.4.5(원문 p.93)는 TransformationEvent에서 입력과 출력 각각의 객체·클래스 수량을 기록한다. 동일 transformationID를 공유하는 여러 이벤트는 하나의 관련 변환으로 연결되고, 그 입력은 관련 출력에 기여했을 가능성을 나타낸다. 이것은 모든 입력이 모든 출력에 실제 양의 수량으로 기여했다는 명제가 아니다. 공식 URL: https://ref.gs1.org/standards/epcis/2.0.1/ (열람된 PDF 본문 표기는 Release 2.0, June 2022).

[제안/반례] 조립 공장이 하루 동안 같은 transformationID를 반복 사용하면 서로 별개인 B1과 B2의 입력·출력 후보가 섞인다. 이 상태로 역방향 탐색하면 실제로 소비보다 나중에 온 배송이 이전 출력의 조상 후보처럼 보일 수 있다. transformationID는 실제 변환 경계를 나타내고 장기간 진행되는 변환도 별도로 시간·인과 순서 제약을 검증해야 한다. 전부 연결하는 것은 안전한 후보 집합일 수 있어도 실제 기여량이나 원인 특정은 아니다.

[확립] EPCIS §7.4.1.2에는 오류 선언(ErrorDeclaration)과 정정 이벤트를 이용하여 이전 주장에 오류가 있었음을 기록하는 방법도 있다. §7.4.2의 ObjectEvent는 실제 관측뿐 아니라 관측이 일어나지 않았다는 주장 등도 표현할 수 있다. 그러므로 표준 형식에 맞는 기록이라는 사실은 그 기록의 내용이 참이라는 보증이 아니다. https://ref.gs1.org/standards/epcis/2.0.1/ (p.78)

### 2.2 ISA-95: 식별자가 존재해야 추적 해상도가 높아진다

[확립] OPC Foundation의 공개 ISA-95 companion specification OPC-10030 v1.00, §8.4 및 §9.6은 Material Definition, Material Lot, Material Sublot과 AssembledFromLot/Sublot 등의 관계를 설명한다. 로트·서브로트는 식별 가능한 객체이며, 서브로트는 같은 로트의 더 세밀한 추적 해상도를 제공한다. 예컨대 용기별로 이동과 환경 조건을 추적할 수 있다. https://reference.opcfoundation.org/specs/OPC-10030/full

실행 중 식별자가 없던 물량에 사후로 식별자를 붙이면 그 객체는 **가상 출처층**이다. 동일한 이름의 ISA-95 유형을 쓴다고 원래 관측된 로트가 되지 않는다. 물리적 식별이 필요하면 엔진에 실제 로트 소비 규칙을 넣거나, 현실에서는 용기·스캔·실제 출고 기록 등 독립 관측을 제공해야 한다. 최신 ISA-95 Part 2/4 유료 규범 전체 및 이 경우의 강제 혼합 배분 조항: not found (공개 companion으로 의미 확인, 전체 규범으로 적합성 인증을 했다는 뜻은 아님). ISA 공식 범위: https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard

### 2.3 실제 실패 사례: 식품 추적은 링크가 있어도 단일 출처를 못 찾았다

[실증: 공식 조사] FDA, 2019-02-13, Investigation Summary: Factors Potentially Contributing to the Contamination of Romaine Lettuce Implicated in the Fall 2018 Multi-State Outbreak of E. coli O157:H7. 2018년 11월 조사 초기에는 수확 장소·시기가 기록에서 불확실하여 광범위한 소비 중단 및 자발적 시장 철수를 권고했다. 여섯 판매·제공 지점에서 역추적하여 여러 잠재 공급망을 찾았고 특정 농장의 저수지 퇴적물에서 유행 균주를 확인했지만, FDA는 그 농장이 유일한 원천이라는 증거가 충분하지 않다고 결론 냈다. https://www.fda.gov/food/outbreaks-foodborne-illness/investigation-summary-factors-potentially-contributing-contamination-romaine-lettuce-implicated-fall

이 사례의 교훈은 추적 후보를 검증하기 위해 독립 관측과 역학 자료가 필요하다는 것이다. 모든 경로가 수렴하지 않았다고 해서 반드시 여러 오염원이라는 뜻도 아니다. 반대로 하나의 경로가 맞았다고 해서 그것만이 원인이라는 뜻도 아니다. 자동차 제조사의 납기 원인과 동일하다고 주장하지 않는다.

[확립] FDA Food Traceability Rule의 21 CFR §1.1350(a)는 해당 식품 변환에서 사용한 각 추적 로트별 코드와 사용 수량·단위를 신규 로트와 연결하여 보관하도록 요구한다. 혼합을 포함하는 변환에 대한 FAQ도 있다. 근거: https://www.govinfo.gov/content/pkg/CFR-2025-title21-vol1/xhtml/CFR-2025-title21-vol1-chapI.html ; https://www.fda.gov/food/food-safety-modernization-act-fsma/frequently-asked-questions-fsma-food-traceability-rule

이는 미국의 특정 식품에 대한 규정이며 자동차 물류 시뮬레이터의 법적 의무가 아니다. 다만 실제 사용 로트 수량을 요구한다는 점에서 단순한 총량 장부와 별도의 관측이 필요함을 보여 준다. 해당 5개 자동차 물류판에서 FIFO/LIFO 추적의 물리적 정확도를 검증한 공개 로트 원자료 및 실패율: not found.

## 3. FIFO/LIFO/비례 배분의 반증: 어느 관례도 자동으로 진실을 복원하지 못한다

### 3.1 혼합에 대한 직접 연구와 그 외삽 한계

[실증/문헌] Thakur, Martens, Hurburgh (2011), Data modeling to facilitate internal traceability at a grain elevator, Computers and Electronics in Agriculture, DOI 10.1016/j.compag.2010.12.010. 곡물 집하장에서 품질 조건을 맞추려고 입고를 혼합하며, 개별 로트 정체성이 유지되지 않아 여러 출처가 출하물에 포함될 가능성이 있음을 전제로 데이터 모델을 제안한다. 이 데이터 모델 자체가 각 출하물의 물리적 조성을 실측으로 입증했다는 근거는 아니다. https://www.sciencedirect.com/science/article/abs/pii/S0168169910002619

[실증: 공개 학회 초록] Heather H. Tenboer, Gretchen A. Mosher, Charles R. Hurburgh (2019), A model of factors influencing grain traceability characteristics: A quantification of grain layer mixing in storage facilities, ASABE Annual International Meeting, 1900594. 저장통 치수, 곡물의 종류와 수분, 입출고 위치 및 흐름률 등에 따라 층간 혼합이 달라질 수 있어 소형 모형 실험을 수행하는 접근을 제안한다. https://doi.org/10.13031/aim.201900594 ; https://elibrary.asabe.org/abstract.asp?aid=50402&redir=&redirType=&t=2

같은 저자들(2020), A quantitative model to characterize granular flow behavior – A measure of grain layer mixing in storage facilities, ASABE Annual International Virtual Meeting, 2000735는 전체 재료가 움직이는 mass flow의 대략 FIFO 성향과 정체 구역이 남는 core flow의 대략 LIFO 성향을 구별한다. 평평한 바닥의 소형 원통 저장통 실험에서 예상한 흐름 특성과 일관된 자료를 얻었다고 보고하지만, 정확한 배송별 혼합 비율 예측을 위한 추가 측정과 규모 확대를 과제로 둔다. https://doi.org/10.13031/aim.202000735 ; https://elibrary.asabe.org/abstract.asp?aid=51472

따라서 FIFO, LIFO는 물리 모델이 정당화할 때에는 반대 방향의 결론이 모두 가능하다. 곡물의 대략적인 FIFO/LIFO 흐름을 자동차 부품 상자나 창고의 실제 출고 방식으로 그대로 외삽할 수는 없다. 실험 원자료, 오차 분포의 수치, 독립적인 재현 결과, 실제 자동차 공장 적용의 정확도: not found.

[관례] 기존 일반 조사에서 인용한 Comba, Belforte, Dabbene, Gay (2013), Biosystems Engineering 116(1), 51–63은 FIFO와 균일 혼합 등 구획 모델을 사용하는 참고문헌이다. 여기서 강조할 것은 구획을 잘못 선택했을 때 계산이 정밀해도 물리적 결론이 틀릴 수 있다는 점이다. https://doi.org/10.1016/j.biosystemseng.2013.06.006

### 3.2 정확한 수량 원장으로도 해가 유일하지 않다는 증명

[확립: 프로젝트 전제에서의 수학적 유도, 새로운 논문 실측치 아님]

한 공장·품목에서 순서 번호를 e, 입고 d의 수량을 q_d, 출고 c의 수량을 x_c, 초기재고를 별도 입고 d=0으로 둔다. a_dc는 입고 d에서 출고 c로 장부상 배정된 수량, r_d는 종료 잔량이다. 단위는 동일 품목의 EA 등 기준 단위. t 대신 (tick, seq) 사전식 순서 \(\prec\)를 쓴다.

$$
a_{dc}\ge0,\quad r_d\ge0,\quad
\sum_d a_{dc}=x_c,\quad
\sum_c a_{dc}+r_d=q_d,\quad
a_{dc}=0\ \text{if}\ d\not\prec c.
$$

정상적이고 비음수인 실행 재고, 모든 변동이 기록됨, 동일 품목 내부에서 완전 대체 가능하다고 가정한다. 구분해야 할 예약·검사·격리·품질 조건이 있으면 해당 제약을 추가한다. 단순 사례에서는 이 제약을 만족하는 할당의 집합 \(\mathcal A\)가 바로 원장에 모순되지 않는 모든 수량 귀속이다.

| 이벤트 순번 | 내용 | 실행 총재고 |
|---:|---|---:|
| 1 | D1 +10 | 10 |
| 2 | D2 +10 | 20 |
| 3 | D3 +10 | 30 |
| 4 | B1 -10 | 20 |
| 5 | B2 -10 | 10 |
| 6 | B3 -10 | 0 |

B1은 지각한 작지에 들어갔고 B2·B3은 정시 작지에 들어갔다고 가정한다. 결과의 정시·지각 여부는 실행 관측값이며, 어떤 배송을 배정하든 변하지 않는다.

| 배분 관례 | B1에 귀속 D1 | D2 | D3 | B1 지각 비용의 D2 귀속 비율(이 품목만 기준) |
|---|---:|---:|---:|---:|
| FIFO | 10 | 0 | 0 | 0 |
| LIFO | 0 | 0 | 10 | 0 |
| 균일 혼합(비례) | 10/3 | 10/3 | 10/3 | 1/3 |
| D2 우선이라는 또 다른 적법한 해 | 0 | 10 | 0 | 1 |

D2 우선에서는 B2에 D1, B3에 D3를 배정한다. 모든 행의 출고량과 모든 입고 잔량이 정확하고 총재고 시계열도 같다. D2의 지각 작지 귀속이 0에서 100%까지 바뀌지만 어느 쪽도 실행 모델에 더 잘 맞지 않는다. 특히 FIFO·LIFO·비례를 비교한 최대값은 1/3에 불과하여 참 가능한 최대 1을 포함하지 않는다. 이는 세 방식의 민감도 결과를 불확실성 구간으로 제시하면 안 된다는 반례다.

비례 배분은 현재 출처 잔량 s_d와 전체 S로 정의한다.

$$
a_{dc}=x_c\,s_d/S,\qquad S=\sum_d s_d>0.
$$

이는 분수량을 허용하는 장부 규칙이며, 실제 불가분 자동차 부품의 1/3개가 어느 차량에 들어갔다는 뜻이 아니다. 균일 무작위 추출을 별도로 가정하면 기대 기여량으로 해석할 수 있다. 예컨대 S개의 개별 단위 중 s_d가 출처 d이고 단순 무작위 비복원으로 x개를 뽑는다면 출처 수량 X_d는 초기하분포이며

$$
E[X_d]=x s_d/S,\qquad
\operatorname{Var}(X_d)=x\,p(1-p)(S-x)/(S-1),\quad p=s_d/S
$$

(S>1, 정수 단위, 무작위 균일 추출 가정). 비례값은 분산을 제거한 기대량이지 실제 실현값이 아니다. 이 분포를 적용할 실제 창고 무작위 추출 가정의 검증: not found. 이 식은 정의된 추출 모형의 수학적 결과다.

### 3.3 보존 제약으로 상·하한을 계산하라

[제안/유도] FIFO/LIFO를 기준선으로 사용하더라도 중요한 배송·작지 쌍에 대해서는 다음 선형 목적함수를 풀어 식별 범위를 표시한다.

$$
L_{dc}=\min_{a\in\mathcal A} a_{dc},\qquad
U_{dc}=\max_{a\in\mathcal A} a_{dc}.
$$

- U=0이면 그 배송이 해당 출고를 물량으로 지원했을 가능성이 없다(해당 제약 모델 내).
- L>0이면 어떤 허용 배분에서도 일정 수량 이상은 그 출처에 귀속된다.
- L=U이면 그 수량은 주어진 실행과 제약으로 식별된다.
- L=0<U이면 가능하지만 필수적인 귀속은 아니다.

한 출고 직전 출처별 잔량 s_d를 **별도 관측으로 확정**했고 나머지 잔량이 S-s_d일 때에는 국소적인 경계가 다음과 같다.

$$
\max(0,x_c-(S-s_d))\le a_{dc}\le\min(x_c,s_d).
$$

출처별 잔량 자체가 미확정이라면 위 식에 임의 FIFO 잔량을 대입해서 전역 경계라고 발표하면 안 된다. 이전 출고, 이동, 이후 제약까지 함께 푸는 모형이 필요하다. 다단계 변환은 품목별 단위와 변환 행렬/실제 BOM을 보존하는 흐름 제약을 별도로 정의해야 한다. 일반 다품목 조립의 시간·용량·동시성 제약까지 포함하면 단순 단일 품목 흐름 문제가 아니다. 각 쌍별 최댓값을 동시에 달성할 수 있다는 보장도 없으므로 귀속비용 합계를 낼 때는 전체 목적함수를 직접 최적화한다.

장부상 지각 노출을 최적화하고 싶다면 사전에 한 품목/한 비용 항목으로 기준을 제한한다. 예를 들어 B1~B3 각 출고가 서로 다른 작지에 전량 연결되고 B1 지각 비용 C_1=100, B2·B3=0이면 D2의 비용노출은 100 a_D2,B1/10이고 범위는 [0,100]이다. 이것은 지각 비용을 배정한 수치이지 D2를 제거하면 비용이 100 줄거나 늘어난다는 뜻이 아니다.

FIFO와 LIFO는 대립하는 휴리스틱이고 LP 범위는 데이터가 허용하는 집합의 경계다. 이 범위를 통계적 신뢰구간이나 현실적 발생 확률이라고 부르지 않는다.

### 3.4 ISO/ISCC의 질량수지는 오히려 물리 함량 주장 금지의 근거다

[확립: 인증체계의 공식 설명] ISO 22095 및 mass-balance 관련 표준은 chain of custody의 특성 배정에 관한 표준이다. https://www.iso.org/standard/72532.html ; https://www.iso.org/standard/84427.html

ISCC 공식 설명 Mass Balance and Attribution in Chemical Recycling은 rolling average percentage 방식과 credit 방식이 출력 수준에서 서로 다름을 설명한다. 물리적으로 받은 입력량과 손실을 관리하되 크레딧은 허용된 규칙 안에서 특정 출력에 집중시킬 수 있다. https://iscc-system.org/mass-balance-and-attribution-understanding-the-difference/

[확립: 명시적 오용 방지] ISCC 208 Logos and Claims v2.2는 질량수지 체계의 배정 내용을 실제 제품 속 물리 함량이라고 표현하지 말도록 제한한다(물리 함량이 입증된 예외는 별도 평가). https://www.iscc-system.org/wp-content/uploads/2025/07/208-Logos-and-Claims-v2.2-1.pdf (공식 문서의 검색 제공 본문 확인).

ISCC PLUS의 free attribution도 무제한이 아니며 화학적 연결 가능성과 변환 계수 등 제약을 요구한다. https://iscc-system.org/wp-content/uploads/2026/02/Mass-Balance-Guidance-document.pdf (공식 검색 제공 본문 확인). 이 인증제도의 세부 규칙은 자동차 부품 귀속의 규범이 아니다.

[제안/반례] 입력 총 100 kg 중 특정 인증 속성이 20 kg이고 출력 P1, P2가 각 50 kg이라고 가정한다(손실·계수=1의 단순 예). 균일 혼합 가정이면 각각 속성 10 kg, 즉 20%이다. 허용된 속성 크레딧 배정 모형에서는 모든 20 kg을 P1에 배정하여 P1의 배정 속성 40%, P2의 배정 속성 0%로 만들 수도 있다. 양쪽 장부의 총량은 동일하지만 두 숫자는 각각 다른 질문에 답한다. 실제 인증 가능성은 각 체계의 별도 규칙을 만족해야 한다.

우리 시스템에서 단순 수량 배분을 '질량수지 기반 추정'이라고 쓸 수는 있지만, ISO 인증에 준한다거나 물리적 혼합률을 복원했다는 표현은 금지한다. 오히려 mass balance 체계의 과도한 주장 방지 원칙을 채택하는 것이 타당하다.

## 4. 객체 중심 로그의 실패: 다대다 그래프는 완전한 원인 그래프가 아니다

### 4.1 수렴·발산 문제의 해결이 새로운 모호성을 낳는다

[확립] OCEL 2.0은 다수 객체에 연결되는 이벤트와 qualifier를 가진 E2O/O2O 관계를 표현한다. 표준 공식 URL: https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; 기존 보고서의 형식 설명 참고: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q03/webgpt.md . 단일 case ID의 평탄화에서 발생하는 수렴(같은 이벤트 중복)·발산(한 case에 여러 활동 인스턴스 혼재)의 문제를 줄일 수 있다. 그러나 그래프상 연결을 물리 흐름으로 해석하는 것은 별도 규칙이다.

[실증/방법론] Jan Niklas Adams, Daniel Schuster, Seth Schmitz, Günther Schuh, Wil M.P. van der Aalst (2022), Defining Cases and Variants for Object-Centric Event Data, 4th International Conference on Process Mining (ICPM), pp.128–135. 이 논문은 연결성분으로 실행을 정의하면 전체 그래프가 단 하나의 거대 실행이 될 수 있다고 설명하며, leading type을 중심으로 부분 그래프를 선택하는 방법을 제안한다. 이는 일부 관계를 의도적으로 제외하며 선택된 객체 유형에 의존한다. https://doi.org/10.1109/ICPM57379.2022.9980730 ; https://publications.rwth-aachen.de/record/861590 ; https://arxiv.org/abs/2208.03235

[제안/반례] 모든 입고와 소비 이벤트에 plant=P, item=A라는 동일 객체를 함께 달면, 시간적으로 서로 무관한 모든 배송·작지가 그 객체를 통해 연결성분 하나에 속한다. truck=T가 반복 운행을 하면 다른 공장과 날짜까지 한 거대 성분에 들어갈 수 있다. 이때 '연결된 모든 작지는 해당 배송의 영향권'으로 표시하면 false positive가 대량 발생한다. 반대로 작지를 leading type으로 하고 너무 짧은 경로만 탐색하면 트럭 재배차·상류 부품 생산 등을 거치는 실제 간접 효과를 누락할 수 있다.

다음 두 그래프를 분리한다.

- 문맥 그래프: truck_served, at_plant, same_item, order_related 등의 관계. 검색·화면 문맥에는 유용하다.
- 수량·시간 제약 그래프: received_as, allocated_to, consumed_by, produced_by, fulfilled_by 등 방향·수량·유효 시점을 갖춘 관계. 기록과 관례를 구분하며 흐름 가능성만 보여 준다.

어느 그래프의 도달 가능성도 곧바로 반사실 인과 효과는 아니다.

### 4.2 실제 데이터의 잘못된 관계와 탐지 실패 — 2026년 신규 연구

[실증] Sareh Sadeghianasl, Moe Thandar Wynn, Robert Andrews, Wil M.P. van der Aalst, Jonghyeon Ko (2026), Object-centric event-data imperfection patterns, Information Systems 141, article 102766 (October–November). DOI: https://doi.org/10.1016/j.is.2026.102766 ; 출판사: https://www.sciencedirect.com/science/article/pii/S0306437926000803

저자들은 실제 데이터와 전문가 검토, 오류를 주입한 실험으로 객체 중심 이벤트 데이터의 8가지 결함 유형을 검토했다. 이번 조사에서는 검색에 노출된 논문 본문 §5, §6 및 표 2·4를 확인했다.

| 결함 유형 | 뜻 | TAKT의 대응 오류 |
|---|---|---|
| Object Clones | 동일 객체가 여러 ID | 한 입고를 정정·재시도 시 두 배송으로 기록 |
| Dissociative Object | 여러 객체가 한 ID | 여러 판에서 deliveryId 재사용 |
| Misinformed Object | 서로 모순된 속성 | 같은 객체의 수량이 두 테이블에서 다름 |
| Transmogrifying Object | 부당한 속성 변화 | 품목이나 확정 수량이 근거 없이 바뀜 |
| Lost Relative | 객체 간 링크 누락 | 작지-배치 연결 누락 |
| Cuckoo's Egg | 잘못된 객체 간 링크 | 다른 작지에 배치 할당 |
| Lost Memory | 이벤트-객체 링크 누락 | 입고 이벤트에 배송 ID 없음 |
| False Memory | 틀린 이벤트-객체 링크 | 다른 배송의 입고 이벤트에 연결 |

해당 논문의 물류 예시에는 이벤트를 다른 고객에게 연결하는 문제가 포함된다. 위 표의 TAKT 대응은 이 보고서가 설계한 오류 사례이지 저자들이 자동차판에서 관찰한 것이 아니다. 출처: 같은 논문 §5.

더 중요한 것은 탐지의 한계다. BPIC 2017 로그의 일부 trace에 합성 오류를 주입한 실험의 표 4에서 Object Clones 탐지는 recall 0.811, precision 0.130이었다. False Memory의 recall은 0.987이지만 precision은 0.627이었다. 이는 높은 검출률만 내세워 자동 교정하면 안 된다는 반대 증거다.

$$
\mathrm{precision}=\frac{TP}{TP+FP},\qquad
\mathrm{recall}=\frac{TP}{TP+FN}.
$$

분모는 각각 검출된 오류 수 및 실제(실험에서 라벨링된) 오류 수다. 이 숫자는 자동차 물류의 오차율이 아니다. 일부 결함에는 실제 정답 라벨이 없고 외부 근거를 참으로 간주하는 가정이 필요했다. 주입 오류에 대한 성능을 모든 실제 오류로 일반화하지 않는다. 출처: 같은 논문 §6.2, Table 4, https://doi.org/10.1016/j.is.2026.102766

[제안] 동일 유형의 이벤트가 있다고 임의의 객체 링크를 채워 넣지 말고, inferred/unresolved로 보관한다. 동일 재고 총량 검사를 통과하는 잘못된 객체 연결에 대한 별도 테스트를 만든다. 공개 OCEL 2.0 스키마 검증 성공만으로 이 객체 귀속이 맞는다고 발표하지 않는다.

## 5. 인과 귀속: 배송을 소비한 사실이 그 배송의 가치나 책임을 의미하지 않는다

### 5.1 원인 질문을 먼저 정해야 한다

[확립/논쟁] Kumar, Venkatasubramanian, Scheidegger, Friedler (2020), Problems with Shapley-value-based explanations as feature importance measures, ICML, PMLR 119:5491–5500은 Shapley의 수학적 성질이 설명의 실용적 요구를 자동으로 충족하지 않는다고 비판한다. https://proceedings.mlr.press/v119/kumar20e.html

Janzing, Minorics, Bloebaum (2020), Feature relevance quantification in explainable AI: A causal problem, AISTATS, PMLR 108:2907–2916은 특징을 제거할 때 관측 조건부 분포와 개입 분포를 구별해야 한다고 논하며 기존 SHAP 계열의 일부 해석에 반대한다. https://proceedings.mlr.press/v108/janzing20a.html . 이 두 연구의 직접 대상은 기계학습 특징 중요도이다. 배송 시뮬레이션의 인과 실험이 무효라는 주장이 아니라, 함수의 배분 공리만으로 causal estimand가 정해지지 않는다는 유추다.

[제안] 배송 d의 가치라고 부를 수 있는 여러 개입을 아래처럼 분리한다. C는 비용 단위, \(\omega\)는 동일한 외생 시나리오, \(\pi\)는 배차·생산 제어 정책이다.

$$
\Delta_d^{I}(\omega)=C(I_d,\pi,\omega)-C(\mathrm{base},\pi,\omega).
$$

양수는 선택한 개입 I_d로 배송의 혜택을 잃으면 비용이 증가함을 뜻한다. 부호는 일관되게 문서화한다.

| 개입 | 유지하는 것 | 변화 가능 대상 |
|---|---|---|
| receipt 제거 | 차량의 이동·비용을 유지하는 가상 손실 실험 | 공장 가용 수량, 그 뒤 생산·제어 |
| 입고 지연 \(\delta\) ticks | 배송량과 품목 | 자재 도착 시각과 대체 운송 |
| 발차 hold / 배송 취소 | 외생 수요와 가능한 동일 초기 상태 | 차량 위치·도크·후속 투어·재고·비용 |
| 정책 개입 | 수요·외생 난수 | 실현 배송의 개수·ID·경로 자체 |

receipt만 지우는 경우 화물이 여전히 트럭에 있는지, 가상 손실인지, 공급처에 복구되는지 명시해야 한다. 회계상 폐기·보류의 경계와 대응 이벤트를 남겨야 반사실 자체가 물량 모순을 만들지 않는다. 전체 경로에서 배송을 취소하는 실험은 차량·도크·후속 공급까지 바꾼다. 두 실험 결과의 차이는 오류가 아니라 다른 질문을 측정했다는 뜻일 수 있다.

'정책 고정'은 코드와 결정 규칙을 고정하는 closed-loop 실험과 실제 기준판 행동열을 강제로 고정하는 open-loop 실험을 구별한다. 기준판의 모든 생산 시작을 강제로 복사하면 개입 후 재고 부족으로 실행 불가능해질 수 있다. 이때 실제 실행의 고정은 반사실 검증이 아니다. 사건 ID가 달라지는 정책 팔 사이에서는 단순 deliveryId 동등성으로 매칭하지 말고 개입 시점·배송계획 ID 및 외생 주문 ID를 명시한다.

### 5.2 영효과 및 중복 원인의 반례: 소비했지만 없어도 된다

[확립: 자체 구성 예시] 배치 한 개는 A=1, B=1이 필요하고, 해당 조립을 완료하는 가치가 12 비용 단위라 하자. B는 초기재고로 확보되어 있고 A 배송 D1, D2는 모두 의사결정 시각 전에 도착해 둘 중 하나만 있어도 배치가 실행된다. FIFO는 D1=1, D2=0으로 귀속할 수 있다.

$$
v(\emptyset)=0,\quad v(\{D1\})=v(\{D2\})=v(\{D1,D2\})=12.
$$

두 배송을 모두 갖고 있는 상태에서 하나씩 제거하는 효과는 둘 다 0이다. 그러나 두 배송을 동시에 없애면 12가 사라진다. Shapley는 두 배송에 6씩 배정한다. 즉 FIFO=실제 장부 배정, leave-one-out=현재 상태에서 추가 제거 효과, Shapley=가능한 협력 조합 평균 기여의 서로 다른 답이다.

반대로 B가 부족하여 판이 끝날 때까지 배치가 불가능하면 A를 몇 번 배송했더라도 정지·지각 축약 장부에 대한 A의 개선 효과는 0일 수 있다. 충분한 A 재고에 추가로 도착한 A 역시 효과가 0일 수 있다(추가 보유비까지 평가하면 음수일 수 있음). 위는 통제된 산술 반례이며 실제 자동차판에서 관측된 영효과 비율: not found.

또 다른 경우 FIFO에서 특정 늦은 B1에 배정량 0인 배송이 이미 다른 배치의 생산, 도크 대기 및 트럭 선택을 바꿔 B1의 완료를 지연하거나 앞당길 수 있다. 반대로 모든 출고에서 제거할 배송의 배정량이 0이고, 정책이 재고 수준에 반응하지 않으며, 차량·도크·비용이 유지되고, 대체성 제약도 없으면 그 배송을 제거해도 기록된 소비 실행이 가능한 특수 경우가 있다. 반사실 효과가 있을 것이라고 무조건 가정하는 것도 오류다.

### 5.3 Shapley의 조립 상호작용과 배송 ID 분할 문제

Shapley의 기본 수식(Shapley, 1953, Contributions to the Theory of Games II): https://doi.org/10.1515/9781400881970-018

$$
\phi_i(v)=\sum_{S\subseteq N\setminus\{i\}}
\frac{|S|!(n-|S|-1)!}{n!}
\left[v(S\cup\{i\})-v(S)\right],\quad n=|N|.
$$

$$
\sum_{i\in N}\phi_i(v)=v(N)-v(\emptyset).
$$

n은 배송 플레이어 개수, v는 정해진 기준·개입 하의 성과 또는 비용절감 함수다. 합계 성질은 특정 v, N에 대한 배분의 효율성이지 인과 식별을 보증하는 정리가 아니다.

[확립: 반례, 직접 계산] A와 B가 모두 있어야 12의 가치가 생긴다면 v({A,B})=12, 나머지=0이고 \(\phi_A=\phi_B=6\). 그런데 A가 2개 부품 단위로 이루어진 배송이고 B도 여전히 필요하다고 하자. A의 물량은 같지만 기록 형식을 A1, A2의 별도 배송으로 분할하여 셋 모두 있어야 가치가 생기는 게임으로 계산하면 \(\phi_{A1}=\phi_{A2}=\phi_B=4\), 즉 A 쪽 총합=8, B=4가 된다.

| 플레이어 정의 | A계열 | B계열 | 총합 |
|---|---:|---:|---:|
| 배송 A, B | 6 | 6 | 12 |
| A의 두 필수 분할 A1, A2, B | 8 | 4 | 12 |

물리적으로 수행한 운송과 조립은 같아도 분할된 부분을 독립 제거하는 게임 자체가 바뀌었다. 따라서 개별 대시보드 점수나 보상은 객체 ID 세분화만으로 달라질 수 있다. 이는 단순 샘플 오차가 아니다.

[확립: 문헌의 별도 중복 문제] Dongge Han, Michael Wooldridge, Alex Rogers, Olga Ohrimenko, Sebastian Tschiatschek (2023), Replication robust payoff allocation in submodular cooperative games, IEEE Transactions on Artificial Intelligence 4(5):1114–1128 (early online 2022). 자원이 완전히 중복될 수 있는 부분모듈 게임에서 플레이어를 복제하여 귀속액을 바꿀 수 있는 문제와 강건성 조건을 분석했다. https://doi.org/10.1109/TAI.2022.3195686 ; https://www.research.ed.ac.uk/en/publications/replication-robust-payoff-allocation-in-submodular-cooperative-ga/

이 연구의 가정은 중복 자원이 추가 가치를 만들지 않는 특정 submodular 게임이다. 조립의 필수 보완재는 그 반대인 supermodular 성향을 보일 수 있으므로 이 정리를 모든 물류 조립 게임에 확대할 수 없다. 위의 필수 분할 반례는 별개의 직접 계산이다. redundant 자원의 경우에도 문제는 생긴다. 앞선 대체 예에서 동일한 D1의 가상 별칭 D1a, D1b와 D2를 서로 완전 대체 가능한 독립 플레이어로 잘못 넣으면 각 4로 D1 계열 합 8, D2 4가 된다. 실제 새 물량을 추가한 것은 아니므로 이 경우는 명백한 게임 정의·중복 계측 오류다.

[제안] player granularity를 배차 결정, 물리적 배송, 입고 행 등 중 하나로 사전 고정하고 별칭과 분할은 원래 ID에 묶는다. 실제로 함께 실행해야 하는 그룹은 묶인 개입을 사용한다. 동일 물량을 독립적인 플레이어로 중복 등록하는 금지 테스트를 추가한다.

### 5.4 서로 독립이 아닌 배송 조합과 계산 비용

[유도] 모든 가능한 부분집합 S를 평가하여 정확한 일반 Shapley를 얻으려면 최악의 경우 \(2^n\)개의 서로 다른 연합 가치가 필요하다(각 연합값 캐시를 공유하는 방식). n=20이면 1,048,576개, n=30이면 1,073,741,824개다. 이는 조합 수 계산이지 우리 엔진 실행 시간이 아니다. 장부 탐색만으로 이 값을 대체할 수 있다는 검증된 알고리즘은 not found.

더 큰 문제는 가능한 부분집합이 현실적으로 불가능할 수 있다는 것이다. 같은 트럭이 한 투어에서 함께 실은 두 배송 중 하나만 남기는 것은 입고 손실 개입으로는 정의되지만 동일한 원래 운송계획 개입으로는 성립하지 않을 수 있다. 후속 배송이 상류 생산 결과에 의존하면 원본 ID의 배송을 단순 삽입하여 그 후속 물량을 강제하는 것은 물량·시간 제약을 위반할 수 있다.

Shapley용 가치 함수는 예를 들어
$$
v(S;\omega)=C(\text{허용된 기준개입};\omega)-C(\text{S를 허용하는 개입};\omega).
$$
라고 정의하되, 모든 S의 물리적/논리적 실행 가능성을 명시한다. 발생하는 배송 집합이 달라지더라도 유효한 정책 개입을 이용하는 게임을 별도 정의할 수 있다. 계산 불가능한 S를 임의 0으로 치환하면 다른 게임의 값이 된다. 애매하면 Shapley는 미산출로 두고 명시 가능한 remove/hold/delay 및 상호작용 쌍을 먼저 보고한다.

순열 표본을 쓰는 경우 각 배송의 순열별 기여 \(M_{i,k}=v(P_{i,k}\cup\{i\})-v(P_{i,k})\) (P는 순열에서 i보다 앞선 배송 집합)에서
$$
\widehat\phi_i=K^{-1}\sum_{k=1}^K M_{i,k}
$$
를 계산한다. 독립 균일 순열 표본의 표준오차는 표본 표준편차/\(\sqrt K\). 고정 외생 시나리오에서의 순열 오차와 시드 간 변동은 서로 다른 불확실성이다. 동일 완전 순열들로 모든 플레이어를 평가하면 순열별 기여 합이 망원합으로 상쇄되어 총값을 보존할 수 있으나, 그것만으로 개별 추정의 정확도가 보장되지 않는다. 이 제안의 산출 비용은 실제 엔진과 개입 수로 측정해야 한다.

## 6. 동일 시드·유한 기간·장부가 만드는 인과 오판

### 6.1 같은 난수 seed가 같은 외생 사건은 아니다

[확립] Paul Glasserman, David D. Yao (1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38(6):884–908은 CRN의 효과가 비교 시스템의 단조성·연속성 등의 조건에 달려 있고 이론적 보장 범위가 제한적임을 보였다. https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers

짝별 비용을 \(C_-\), \(C_+\)라고 하면

$$
\mathrm{Var}(C_--C_+)=\mathrm{Var}(C_-)+\mathrm{Var}(C_+)-2\mathrm{Cov}(C_-,C_+).
$$

음의 공분산이면 같은 주변 분포를 독립 표본으로 비교하는 것보다 오히려 분산이 커진다. 같은 seed 사용 자체는 두 정책의 평균 비교를 무효화하지 않지만, 두 실행의 외생 충격을 동일하게 대응시켰다는 증거가 아니며 분산 감소를 보장하지 않는다.

[제안/반례] 기준판에서 첫 번째 난수값은 트럭 A의 서비스 시간, 두 번째는 외생 작지 Q의 발생을 위해 호출되는데, 대체판에서 트럭 A 배송이 삭제되어 첫 번째 값을 Q에 사용한다면 동일 시드 문자열이라도 Q가 받은 외생 충격은 다르다. 이 문제는 모형의 난수 소비 순서로부터 직접 도출된다. 외생 수요·고장·시간 조건을 안정된 사건 ID나 프로세스별 난수 스트림으로 관리하고, 분기 전 RNG 상태와 스케줄 큐를 저장한다. 정책에 따라 생긴 새로운 사건의 난수는 적절한 별도 규칙으로 부여한다. 글로벌 변화에 대한 짧은 국소 재실행 정확도와 동기화 개선량: not found.

짝별 결과는 D_s=C_{-,s}-C_{+,s}로 계산한다. 독립 시드 짝 n개에 대해

$$
\bar D=n^{-1}\sum_s D_s,\quad
s_D^2=(n-1)^{-1}\sum_s(D_s-\bar D)^2.
$$

평균 차이의 표준오차 \(s_D/\sqrt n\). t 구간의 해석은 독립적인 짝, 적절한 표본분포 조건 등에 의존한다. 같은 판의 여러 배송을 독립적인 시드 반복수로 세지 않는다. 신뢰구간이 0을 포함하는 경우 '효과 없음'으로 단정하지 말고, 사전에 정한 실질적 무효과 폭을 검토하거나 근거 부족으로 판정한다. 이 식은 짝별 표본 평균 정의와 표준오차 유도이며 우리 프로젝트에서 특정 배송에 대해 실제 측정한 값은 아니다.

### 6.2 지각 비용의 종료 선택편향: 배송이 완결을 도와도 악화로 표시

[확립: 제공된 장부 정의에서의 직접 유도] 작지 o의 종료 틱 c_o, due tick d_o, 작지 수량 Q_o, 단가 \(\rho_o\) [비용/(틱·EA)], 판 종료 H라 하자. 미완료는 \(c_o=+\infty\)로 표기한다. 현재 장부는

$$
C_{\mathrm{late}}^{\mathrm{recorded}}(H)
=\sum_{o:c_o\le H}Q_o\rho_o(c_o-d_o)_+.
$$

H=100, due=80, 수량=10, 단가=1, 배송이 있으면 tick 90에 완결, 없으면 종료까지 미완결이라 가정한다. 다른 비용은 동일한 예다.

| 팔 | 완료 | 현재 지각 비용 | 정시 여부 |
|---|---|---:|---|
| 배송 포함 | 90 | 100 | 지각 |
| 배송 없음 | 미완결 | 0 | 미완결(정시 아님) |

이 경우 \(\Delta_d=C_- - C_+=-100\), 즉 배송을 넣으면 장부가 100 악화된 것으로 나온다. 동일 작지에서 기간 내 누적 경과 지각 비용을 보면 반대다. 경과분만을 반영하는 별도의 비교 지표:

$$
C_{\mathrm{late}}^{\mathrm{accrued}}(H)
=\sum_{o:\,\mathrm{release}_o\le H}Q_o\rho_o\,(\min(c_o,H)-d_o)_+.
$$

이 식은 납기 도래 후 지각 비용률이 전체 작지 수량에 대해 일정하게 적용된다는 별도의 설계 가정이다(부분 완료량의 일별 비용이 아니다). 완결 팔은 100, 미완결 팔은 200, 제거 비용 차이는 +100으로 역전된다. 이 값은 미완료 주문의 H 이후 추가 지각 비용까지 추정한 값이 아니다. 정지 비용과 지각 비용을 합산할 경우 경제적으로 같은 피해를 중복 측정하는지는 다른 문제이며 평가 계약에서 결정해야 한다.

같은 배송에 대해 FIFO로 지각 비용을 배정한 결과를 기준으로 Shapley의 sign까지 비교하면 두 층의 오류가 합쳐진다. 먼저 장부 정의에 대한 민감도를 분리하라.

프로젝트 정의의 정시율:
$$
OTIF(H)=\frac{\#\{o:\ d_o\in[0,H],\ c_o\le d_o\}}{\#\{o:\ d_o\in[0,H]\}}.
$$

위 식은 본 프로젝트의 지표 명칭과 정의를 따른다. 현실 OTIF의 납기/완전 이행 기준을 검증한 것이 아니다. 종료 여부와 due cohort를 함께 기록하고 분모=0이면 N/A로 표기한다. 두 정책에 내생적으로 생성되는 작지가 서로 다를 수 있다면 외생 공통 코호트를 별도 정의하고 주문 누락·취소 상태를 같이 보고한다.

[제안] 기존 판정 계약을 조용히 바꾸지 않는다. current ledger와 accrued-late sensitivity 및 종료 미결 작지, 미결 연체량·시간을 나란히 기록해 새로운 계약을 별도 승인받는다. 원문 프로젝트 조건(일반 조사에도 동일 문제 명시): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q03/webgpt.md

### 6.3 자재 동시성: 마지막 도착 배송은 원인 후보지만 자동으로 책임자는 아니다

[유도] BOM 요구 \(m_{bk}\) [EA/batch], 가용 재고 \(S_k(t)\) [EA]에 대해 배치 b의 물량 기준 실행 가능성은
$$
F_b(t)=\prod_{k\in K_b}\mathbf1\{S_k(t)\ge m_{bk}\}.
$$
실행은 여기에 demand 존재, 라인 가용, 실제 엔진의 우선순위 등의 조건이 더해진다. A는 1개, B는 1개 필요하고 t=10에 A가, t=50에 B가 도착한다고 하자. 라인이 자유로웠다면 t=50에 최초 물량 조건이 충족될 수 있다. 그러나 라인이 t=70까지 가동 중이었다면 B가 마지막 도착이라는 사실이 정지 비용의 원인이라는 뜻은 아니다. 둘 다 t=70 이전에 도착하면 B의 작은 지연에 대해 효과가 0일 수 있다. 실제 지각은 이후 배치 처리·작지 마감·다른 병목에 따라 달라진다.

정지 틱에서 부족 품목이 3개면 각 품목에 동일 정지 비용 전액을 붙이는 방식은 합계가 3배가 된다. 겹치는 부족 사유(복수 원인 후보)를 기록할 수 있지만 중복 가능 책임지표라고 명시한다. 합계 귀속이 목적이면 별도 정규화/협력게임을 정의해야 한다. 부족 집합과 소비량은 동일한 객체가 아니다. 원인을 알고 싶으면 실제 엔진에서 준비 완료 플래그, 부족량, demand와 line-free 조건, 미시 순번을 기록해야 한다.

## 7. 감사를 통과하는 것과 거짓 귀속을 찾아내는 것은 다르다

### 7.1 최소 로그 — 원장에 추가로 필요한 실패 검출 증거

[제안: 표준에 영감을 받은 프로젝트 명세; 아래 필드 전체가 EPCIS 또는 OCEL의 의무라는 주장은 아님]

| 로그 단위 | 최소 필드 | 이를 누락하면 발생하는 실패 |
|---|---|---|
| 실행·분기 | runId, boardVersion, policyVersion, seed, horizon, tickDuration, branchId, checkpointId, RNG/state/queue 검증값 | 다른 판 혼합·동일 시드 착시 |
| 입출고 원자 이벤트 | eventId, tick, 실행 seq, transactionId, plantId, itemId, 실제 delta와 UOM, before/after, eventType | 누락 상쇄·동일 틱 순서 역전 |
| 출처 | deliveryId + lineId, 공급처·도착처, quantity, planned/actual time 분리, shipment/transportPlanId | 중복 배송·계획 입고를 실제 입고로 오인 |
| 재고 시작·끝 | opening stock, closing stock, in-transit 및 WIP 관련 경계 상태, unknown provenance 표시 | 보이지 않는 초기 자재 또는 종료 잔량 |
| 이송·손실·정정 | transferId 양측 이벤트, 운송 중 재고, 손실/scrap/return 이유, originalEventId 또는 supersedes | 이동 중복·원장 조작과 실제 손실 혼동 |
| 변환 | batchId, transformationId, BOM 버전, actual inputs/outputs, yield, scrap, atomic commit 또는 abort 표시 | 다른 품목 간 수량을 직접 합산, 미실행 배치 소비로 기록 |
| 작지 | orderId, release, due, quantity, 완료 시각/status, batch-to-order 수량, 취소 이유 | 소비 배치와 비용 간 잘못된 조인 |
| 정지 및 의사결정 | demand/lineFree, eligible batch·부족 품목/수량, 정지 costEntryId, action/planId, 후보와 선택 | 자재 부족과 설비 바쁨 혼동, 다른 정책 반응 누락 |
| 귀속 산출 | rawLogDigest, algorithm/version, 규칙, 단위, origin/target ID, 수량, feasible min/max 또는 미산출, evidenceKind | 관측·추론 관계 혼합, 재생 불가 |
| 반사실 산출 | interventionId, 플레이어 정의, baseline, 상대 정책, 비용 항목과 지평, 짝별 결과, 난수 대응 규칙 | 인과 추정 대상의 혼동 |

근거 방향: EPCIS의 변환 및 정정 관계 https://ref.gs1.org/standards/epcis/2.0.1/ ; ISA-95 객체 및 실제 재료 모델 https://reference.opcfoundation.org/specs/OPC-10030/full ; OCEL 관계 형식 https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; 실제 객체 관계 결함 연구 https://doi.org/10.1016/j.is.2026.102766 ; 공통 난수 조건 https://doi.org/10.1287/mnsc.38.6.884

같은 수량을 원장과 원본 상태에서 두 번 계산하는 것이 아니라, 가능한 한 독립적으로 관측한 before/after 체크포인트나 실행 상태 스냅샷과 대조한다. 30초 tick에 여러 이벤트가 발생해도 원자적 재고 변경의 순번을 기준으로 한다. 트럭 총 적재량이 아니라 배송별 실제 해당 공장 입고량을 사용한다. 한 배송에서 여러 품목이 들어오면 배송 행을 구분한다.

### 7.2 보존식과 음수·중복·순서 점검

[유도] 재고 버킷 p,k의 이벤트 e에 대해, signed delta \(\delta_e\)를 기준 단위로 저장한다.

$$
S^{\mathrm{replay}}_{p,k}(e)=S_{p,k}(0)+\sum_{j\le e,\,(p_j,k_j)=(p,k)}\delta_j.
$$
$$
\epsilon_{p,k,e}=S^{\mathrm{engine}}_{p,k}(e)-S^{\mathrm{replay}}_{p,k}(e).
$$

매 원자 이벤트(또는 엔진이 정의한 실제 커밋 경계)에서 \(\epsilon=0\), \(S\ge0\)를 검사한다. 수량이 정수 EA이면 정확 일치, 실수 단위면 계측/수치 오차 규칙을 사전에 명시한다. 임의 허용 오차 수치의 근거: not found.

각 출고에 대한 미배정량 및 출처별 잔차:
$$
e_c=x_c-\sum_d a_{dc},\qquad e_d=q_d-r_d-\sum_c a_{dc}.
$$

둘 다 0, \(a_{dc}\ge0\), \(r_d\ge0\), 시간 순서 제약을 만족해야 한다. 원래 존재하지 않는 출처를 생성하여 오차를 메우지 않는다. 진짜 출처 미상 초기재고·조정은 unknown 계정으로 표시하되 불명 상태를 감춘 정확성 주장 금지.

이동에서는 한 출처 출고와 목적지 입고가 시간차를 가질 수 있다. 둘을 독립 외부 입고로 더하지 말고 in-transit을 별도 버킷으로 두거나 연결된 경계 흐름으로 표현한다. 단일 품목이 외부로부터 입고되어 외부로 소비되는 변환 없는 예에서는
$$
S_{\mathrm{network}}(H)+S_{\mathrm{transit}}(H)
-S_{\mathrm{network}}(0)-S_{\mathrm{transit}}(0)
=R_{\mathrm{external}}-C_{\mathrm{external}}-L
$$
(L=문서화된 순손실, 필요한 순조정 포함)이며 내부 이송은 좌우 상쇄되어야 한다. 조립 등 변환은 품목별 실제 생산·소비를 기록하고 동일 단위/물리량으로 변환할 수 있는 경우에만 전역 물질 보존을 추가한다.

배치별 양품 생산량 y_b와 작지 완결 할당 z_bo의 검사:
$$
\sum_o z_{bo}\le y_b,\qquad
\sum_b z_{bo}=Q_o^{\mathrm{fulfilled}}.
$$
미할당·부분 이행·재작업·스크랩은 별도 상태로 기록한다. 비용 원장 ID마다 중복 합산을 검출한다. 예컨대 정지 비용 행 l의 비용 C_l를 배송별 분할한다고 별도 규칙을 정하면, 배정 비율 \(w_{dl}\)은 음이 아닌 값과 미귀속 \(w_{?l}\)을 포함하여 \(\sum_d w_{dl}+w_{?l}=1\)을 만족해야 한다. 이 규칙은 합계 보존만 검증하며 실제 비용 원인 분담률은 증명하지 못한다. 인과 제거 효과는 이러한 비음수 분할식과 다르다.

### 7.3 보존 검사의 영효과 반례: 틀린 그래프가 합계를 맞춘다

[유도] D1, D2가 각 5, B1과 B2가 각 5를 소비했다. 올바른 실제 로트가 D1→B1, D2→B2였다고 가상 시험의 정답을 정한다. 오류로 D2→B1, D1→B2를 넣으면 수량, 시작·종료 재고, 모든 합계가 일치한다. 두 입고가 모두 두 소비보다 앞이면 시간 순서도 위반하지 않는다. 따라서 conservation=PASS는 provenance accuracy=PASS가 아니다.

또한 +5 입고 이벤트 하나와 -5 소비 이벤트 하나를 함께 누락하면 종료 재고만 대조하는 검사는 통과한다. 전 이벤트 체크포인트 대조와 독립 원본 이벤트 개수/ID/순번 감사가 필요한 이유다. 실행 로그에 관측되지 않은 실제 물리 ID를 알아내는 것은 여전히 불가능하다.

실제 상태의 코드와 계측 코드가 동일 오류 경로를 공유할 수 있으므로, 독립 테스트 오라클로 작은 정답판을 만들고 mutation test를 시행한다. 관련 근거: 객체 오접속·누락의 실증 연구 https://doi.org/10.1016/j.is.2026.102766 ; EPCIS error declaration https://ref.gs1.org/standards/epcis/2.0.1/

## 8. 반증 시험 계획 — 도입의 성공 기준이 아니라 실패를 먼저 찾기

아래는 제안 시험이며 실행 결과가 아니다. 실제 엔진 소스·원시 이벤트와 재실행 권한을 통한 실측은 이번 조사에 포함되지 않았다.

| ID | 주입/시험 | 예상되는 반증 또는 판정 기준 |
|---|---|---|
| K01 | §3.2의 3입고, 3출고 | 동일 원장·동일 비용; FIFO/LIFO/비례 차이; LP의 D2-B1 범위 [0,10] |
| K02 | 입고량의 일부가 초기재고, 하나는 horizon 이후 입고 | 초기 출처 별도, 미래 입고의 이전 출고 배정 금지 |
| K03 | 동일 tick에서 입고와 소비의 seq를 뒤집음 | 실제 순서와 불일치하는 분석을 검출; 결과를 조용히 재정렬하지 않음 |
| K04 | 입고와 소비를 같은 양만큼 누락; 두 출처 ID를 교환 | 마지막 총량 검사만으로는 검출 실패를 재현; ID/원자 이벤트 검사 추가 |
| K05 | 한 배치가 여러 작지에 분할, 한 작지가 여러 배치에서 이행 | z 행렬 검증, 중복 비용 배정 없음 |
| K06 | 출처 전송·반송·스크랩 및 WIP | 내부 이송으로 자재 생성 금지; 변환 단위·시간 경계 검증 |
| K07 | A 대체 배송 2개, B 충족 | FIFO 할당과 remove-one 0, Shapley 6/6이 다름을 확인 |
| K08 | A·B 보완재, A의 ID 분할 및 가상 복제 | Shapley가 게임 정의에 민감함을 노출; 중복 플레이어 금지 |
| K09 | 만료 또는 격리 재고가 별도로 존재하는 확장 시험 | 그 재고를 정상 가용 stock으로 귀속하지 않음(현 모델이 미지원이면 미지원 표시) |
| K10 | 배송 제거로 종료 미결, 배송 포함은 지각 완료 | 현재/경과 장부의 sign 역전 재현 |
| K11 | 난수 호출 순서가 변하는 개입 및 checkpoint 복원 | 동일 외생 사건 매칭 검사, no-op 재실행 동일성 |
| K12 | 공장·품목·트럭 객체가 거대 연결성분 형성 | 문맥 도달과 시간/수량 흐름 그래프의 결과 분리 |
| K13 | 라인이 busy인 동안 마지막 부품 도착 지연 | 물량 조건은 바뀌어도 실행 지각 효과 0인 경우 재현 |
| K14 | 무계측 vs 계측, 동일 판·정책·외생 시나리오 | 엔진 실제 행동열·재고·비용·작지 완료 기록의 동일성. 계측이 배차를 변경하면 실패 |

초기 실험에서는 LP 범위가 단일 값인지, 세 관례 사이에 순위·부호·상위 후보가 달라지는지, 개입의 효과가 0과 구별되는지 각각 보고한다. 권고되는 판정 지표는 (a) 수량 보존 위반 수, (b) 미래 출처 연결 수, (c) 정확히 정답이 있는 시험에서 링크 precision/recall, (d) 귀속 구간 폭, (e) 짝별 개입 효과 및 불확실성, (f) 기존 장부와 대안 장부의 결론 변화다. 각 수치의 채택 임계값은 실제 판정 계약에서 사전 정의한다. 일반적으로 적용 가능한 자동차 인바운드의 실증 임계값: not found.

특히 전 판 전체를 일괄 인과 재실행할 수 없다면 관례에 따른 거꾸로 그래프를 후보 검색에만 사용한다. 후보가 많으면 비용 영향 가능 범위·재고 부족 사건·가용한 제어 행동을 근거로 후보를 추리고, 아직 평가하지 않은 배송은 causal value=unknown으로 둔다. 후보를 FIFO로만 골라낸 뒤 평가에서 빠진 배송은 가치 0으로 간주하는 방식은 금지한다.

## 9. 반대 방향의 결론이 정당화되는 조건과 조사 공백

| 주장 | 언제 성립할 수 있는가 | 언제 무너지는가 |
|---|---|---|
| FIFO는 실제로 맞다 | 엔진이 명시적인 FIFO 출고 규칙을 실행하고 ID를 기록, 또는 물리 출고 질서가 독립 관측됨 | 완전히 혼합된 단일 수치 재고, 선택 출고·격리·우선순위 존재 |
| LIFO가 맞다 | 관측된 역순 출고, 특정 core-flow와 같은 흐름 특성 | 일반 상자 창고 또는 완전 혼합이라고 가정할 뿐인 경우 |
| 비례가 맞다 | 균질 혼합을 실측 또는 가정, 목적이 기대량 | 개별 불가분 부품의 실현된 정체성, 편향된 출고 |
| 특정 귀속이 유일하다 | 실행·제약으로 min=max; 예: 가능한 입고가 단 하나 | 다른 배정 해가 보존·순서를 모두 만족 |
| 페깅이 실행을 설명한다 | 계획-실행 연계와 실제 소비 확인을 추가로 검증 | 재계산, 집계, 기간 및 통합 제약 |
| OCEL로 정확히 역추적 가능 | 객체 ID·관계가 실제로 완전하고 올바르며 양/시간 의미를 제공 | 잘못된 관계, 단일 거대 연결성분, 누락/추정 링크 |
| 제거 효과가 가치다 | 명시된 개입 및 타당한 실행 모형에 대해 | 다른 개입, 다른 정책 반응, 잘못된 장부 |
| Shapley가 유용한 단일 점수다 | 명확한 플레이어·실행 가능한 게임과 분배 목적 | ID 분할, 중복, 임의의 불가능 연합, 실제 원인이나 책임으로 확대 |

표의 표준·실증 근거: SAP constraints https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175143205/a262af505f369e04e10000000a441470.html ; 곡물 실험 https://doi.org/10.13031/aim.202000735 ; ISCC https://iscc-system.org/mass-balance-and-attribution-understanding-the-difference/ ; Adams et al. https://doi.org/10.1109/ICPM57379.2022.9980730 ; Sadeghianasl et al. https://doi.org/10.1016/j.is.2026.102766 ; Han et al. https://doi.org/10.1109/TAI.2022.3195686 ; 나머지 조건은 §3~§7의 명시 가정과 수학적 유도다.

**이번 조사에서 확보하지 못한 근거**

- Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg 실공장의 배송별 입고·배치 소비·작지 연결을 모두 포함한 공개 정답 원자료: not found.
- 동일한 물리적 정답 데이터에서 FIFO/LIFO/비례 세 방식을 비교한 자동차 인바운드 독립 재현 연구와 오류율: not found.
- 30초 틱, 8.6일 판에 대해 Shapley 또는 remove-delivery가 실제 납기 개선을 예측하지 못한 독립 복제 시험: not found. 이 보고서의 반례를 실제 재현 실패 논문이라고 부르지 않는다.
- 최신 ISA-95 Part 2/4와 ISO 22095-2 규범 전문을 공개 원문으로 조항 전수 검증: not found. 공식 companion/공개 설명과 기존 보고서를 활용했으며 해당 표준에 대한 인증 심사 수준의 검토는 하지 않았다.
- 물리적 창고 추적 실패를 특정 자동차 공급자나 해당 5개 판의 실제 사례로 직접 확인할 수 있는 공개 로트-배치 자료: not found.
- 모든 가능한 귀속을 포괄하는 범위 계산 및 Shapley 근사의 TAKT 실행시간·판별력: not found. 실제 시험 필요.
- 공개 검색과 출판자 페이지로 확인 가능한 내용을 사용했으며 검색 접근이 제한된 원문과 데이터의 독립 재현은 수행하지 못했다. 조사 기간이나 검색엔진에 따른 선택 편향을 배제할 수 없다.

## 10. 이 관점이 우리 설계에서 바꾸는 것

결론: 기존 일반 보고서의 FIFO 기준 보기·별도 인과 실험이라는 큰 방향은 유지할 수 있다. 다만 FIFO/LIFO/비례의 세 결과를 범위 보장으로 보는 해석, 정상 총량을 물리적 계보 증거로 보는 해석, Shapley를 절대적 배송 순위로 보는 해석은 반증된다. 다음은 새 판정 계약에 포함할 것을 권고하는 항목이다.

| 우리 경우에 바꿀 결정 | 근거 URL |
|---|---|
| 고정/동적 페깅을 계획 층으로 분리하고, 사후 수량 할당을 실제 실행 로트로 명명하지 않는다. | https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175143205/a262af505f369e04e10000000a441470.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/922ac95360267614e10000000a174cb4.html |
| FIFO 기준 보기는 유지 가능하나 불확실성은 별도 LP 가능 범위로 표시; 물리적 혼합으로 오인하지 않는다. | https://doi.org/10.13031/aim.202000735 ; https://iscc-system.org/mass-balance-and-attribution-understanding-the-difference/ ; 본 보고서 §3.2–3.3의 직접 반례 |
| EPCIS/ISA-95 변환 및 객체 ID는 증거 수준을 명시; 관측하지 않은 실제 로트는 주장하지 않는다. | https://ref.gs1.org/standards/epcis/2.0.1/ ; https://reference.opcfoundation.org/specs/OPC-10030/full ; https://www.fda.gov/food/outbreaks-foodborne-illness/investigation-summary-factors-potentially-contributing-contamination-romaine-lettuce-implicated-fall |
| OCEL 문맥 링크와 시간·수량 흐름 링크를 분리하고 잘못된 관계 주입 시험을 추가한다. | https://doi.org/10.1109/ICPM57379.2022.9980730 ; https://doi.org/10.1016/j.is.2026.102766 |
| 배송 제거·지연·hold를 다른 개입으로 정의; 영효과·대체재·공동효과를 명시한다. | https://proceedings.mlr.press/v108/janzing20a.html ; https://proceedings.mlr.press/v119/kumar20e.html ; 본 보고서 §5.1–5.2 |
| Shapley는 플레이어와 게임을 사전 고정한 분배용에 한정하고, 분할·별칭을 검사한다. | https://doi.org/10.1109/TAI.2022.3195686 ; https://doi.org/10.1515/9781400881970-018 ; 본 보고서 §5.3 |
| 동일 시드 외에 외생 사건 대응을 검증하고, 기존 지각 원장과 종료 미결·경과 지각의 결과를 분리한다. | https://doi.org/10.1287/mnsc.38.6.884 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q03/webgpt.md ; 본 보고서 §6의 반례 |
| 원장 보존 외에 링크 정답판·정정 기록·계측 무개입 검사·비용 중복 검사를 채택한다. | https://ref.gs1.org/standards/epcis/2.0.1/ ; https://doi.org/10.1016/j.is.2026.102766 ; 본 보고서 §7–8 |
