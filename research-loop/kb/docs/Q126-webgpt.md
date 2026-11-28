---
id: Q126-webgpt
question_id: Q126
domain: logistics
source: webgpt
title: 납입 계획의 확정 구간과 예측 구간 — 운송 용량은 어느 수량으로 잡나
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q126 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q126 연구보고서 — 자동차 인바운드 물류의 확정 납품계획·수요예측·운송능력 예약

**조사 기준일:** 2026년 11월 28일  
**조사 방식:** 일반 채팅 및 직접 웹 검색, 표준 규격·기업 원문·학술 연구 교차 검토  
**적용 대상:** TAKT 자동차 공급망 물류 시뮬레이터

## 0. 핵심 결론

자동차 인바운드 물류에서 **부품의 미래 수요, 확정 납품 수량, 실제 운송 예약 수량은 서로 다른 값이다.** 이 세 가지를 분리하는 것이 이번 연구의 핵심이다.

Odette의 자동차 산업 주문 프로세스와 UN/EDIFACT 규격은 장기 수요예측과 단기 확정 납품지시를 구분한다. Volkswagen의 물류 EDI 지침에서는 여기에 별도의 운송 주문과 실제 출하 통지까지 존재한다.

| 정보 | 주요 사용 목적 | 시뮬레이터 대응 |
|---|---|---|
| Forecast | 미래 생산·구매·운송능력 계획 | 예상 수요 |
| Firm schedule | 확정 납품 수량 및 기한 관리 | 확정 납품 요구 |
| JIT/JIS call-off | 세부 납품 시각·순서 지시 | 실행 대상 수요 |
| Transport order | 실제 화물의 운송 요청 | 차량·적재공간 예약 요청 |
| Transport confirmation | 운송 요청에 대한 확인 | 확정 운송능력 |
| ASN/DESADV | 실제 출하 정보 전달 | 출하·운송 중 재고 |

제안 흐름:

    장기 수요예측 · DELFOR (운송능력 확보 계획)
        ↓
    확정 납품 · JIT/JIS 지시 (수량·시각·납품지·순서)
        ↓
    운송 주문 · VDA 4933 T1 (화물량·포장·중량·픽업 시간)
        ↓
    운송사 확인 및 차량 배정 (예약 확정·경로·차량시간)
        ↓
    실제 출하 · ASN · 입고 (실행 결과 및 차이 기록)

표준 메시지 역할을 TAKT의 의사결정 단계에 대응시킨 제안 모델이다. 모든 OEM이 동일한 메시지 순서를 사용하는 것은 아니다. 운송능력은 확정 화물이 생기기 전에도 예상 화물을 근거로 예약할 수 있으므로 위 흐름의 예측 단계에서 별도의 용량 예약 분기가 가능해야 한다.

**예측량은 미래 트럭 능력을 확보하는 데 사용하고, 실제 차량 배정은 당시 확인 가능한 확정 화물 및 운송 요청을 중심으로 수행**한다. 예측만으로 확정 운송의 우선권을 무조건 빼앗지 않으며, 확정 납품량 역시 자동으로 확정 차량 예약량으로 간주하지 않는다.

근거 원문:
- Odette Ordering: https://www.odette.org/process/ordering
- UN/EDIFACT DELFOR: https://service.unece.org/trade/untdid/d24a/trmd/delfor_c.htm
- Volkswagen 운송 메시지 프로세스: https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf
- GS1 Logistics Interoperability Model, §3.4: https://ref.gs1.org/standards/logistics-interoperability/1.1.1/

## 1. 연구 범위 및 근거 판정

질문은 납품계획의 firm/frozen/forecast 구분과 희소한 운송능력을 예약하는 데 실제 쓰이는 수량 및 정보에 관한 것이다. 부품 구매계약, 생산계획, 운송 계약, 출하 및 입고를 동일한 '주문'으로 취급하지 않는다. 완성차 출하 물류(FVL)는 구조적 참고로만 쓰며 부품 인바운드 실측으로 전용하지 않는다.

판정 표기:
- **확립(규격):** 표준의 명시적 의미·메시지 필드.
- **확인(사례):** 특정 기업의 계약·지침, 특정 논문의 실험 결과. 적용 대상과 버전에 한정.
- **관행/예시:** 산업단체 설명이나 문서의 일반적 예시. 모집단의 통계적 범위와는 다르다.
- **제안(검증 전):** TAKT에 대한 수식, 설계 가정, 실험 설정, 판정 계약. 외부 문헌에서 그대로 인용한 값이 아니다.
- **not found:** 이번 조사에서 확인할 수 없었던 현장별 정보·자료·수치. 0 또는 존재하지 않음을 뜻하지 않는다.

프로젝트 전제(사용자 제시 및 00-PROJECT-BRIEF.md, 2026-11-28, 내부 잠정 계측): Leipzig 판 24,780틱, 1틱=30초, 약 8.6일. 1시간=120틱, 1일=2,880틱. 작지에는 release tick, quantity, due tick이 있다. 부품은 공급사→부품 공장→조립 공장으로 흐르며 조립은 필요한 모든 부품이 확보될 때 배치를 시작한다. 현재 장부는 정지비, 완료 시 지각비, 차량 비용, 재고 보유비 등으로 구성된다. 동일 시드 짝 비교를 유지한다. 내부 문서에는 공개 URL이 없으며, 위 내용은 외부 현장 사실이 아닌 연구 전제이다.

조사 한계: Odette Ordering, VDA 4901, BMW 계약 원문, VW EDI 문서, GS1 원문, HARMAN 및 OPmobility 지침, Crainic 등 논문의 공개 텍스트를 확인했다. 일부 PDF 페이지 이미지 요청은 cache miss로 실패하여 텍스트 추출본을 읽었다. UNECE 일부 직접 열기 및 Elsevier 본문 접근은 403으로 실패하여 표준의 검색 색인 원문, 공식 기관 서지 또는 출판사 초록 범위만 사용했다. 논문 전문을 읽지 못한 경우 전문 검증을 주장하지 않는다. 표준 예제 EDI의 첨부 파일, 특정 사업장 내부 포털 및 OEM 실제 운송사 계약은 확인하지 못했다. 딥리서치 도구는 사용하지 않았다.

## 2. (a) 의사결정 및 정보의 운영적 정의

### 2.1 무엇이 언제 확정되는가

Odette, Ordering, 2026년 확인: 생산부품은 먼저 포괄계약을 정하고 실제 납품 요구는 생산계획을 바탕으로 별도로 전달한다. 단기 확정지시와 통상 6~12개월의 장기 전망을 한 메시지에 결합하거나 별도로 전송하는 방식이 모두 존재한다. 출처: https://www.odette.org/process/ordering

UN/CEFACT DELFOR는 확정 수량·날짜 및 미래 생산 요구를 구별한다. 구속력은 구매계약 조건과 연결된다. DELJIT는 더 정확한 납품 시각 및 순서를 제공한다. 따라서 'DELFOR는 전부 미확정', 'DELJIT만 확정'으로 해석하면 안 된다. 출처: https://service.unece.org/trade/untdid/d24a/trmd/delfor_c.htm ; https://service.unece.org/trade/untdid/d18a/trmd/deljit_c.htm

| 층위 | 결정권자 | 수량 및 시점 | 약속의 성격 |
|---|---|---|---|
| 포괄 공급계약 | OEM·공급사 | 계약 기간 및 공급능력, 예정 연간량 | 계약별 가격·능력·유연성 |
| 예측 일정 | 고객 자재계획 | 품목별 예상 수량, 미래 일/주/월 구간 | 예상치, 계약상 별도 승인 없으면 납품 확약 아님 |
| 자재/제조 승인 | 고객·공급사 | 구매 또는 제조를 승인한 수량 | 승인 범위의 책임, 차량 예약이 아님 |
| 확정 납품 요구 | 고객 | 확정 품목·수량·날짜·장소 | 당사자 합의에 따른 납품 의무 |
| 세부 호출 | 고객 | JIT/JIS 수량·시각·순서 또는 PUS | 실제 호출 조건, 변경 예외 처리 |
| 용량 계획/예약 | 화주 또는 LSP | 노선·기간별 차량/공간 및 상세 운송단위 | 계획, 요청, 확인을 구별 |
| 운송 주문/확인 | 화주·운송사 | 예정 픽업·도착, 적재단위 및 제약 | 주문과 승인에 따라 실행 준비 |
| 출하/입고 | 공급사·수취자 | 실제 출하 및 입고량 | 실적 |

근거: https://www.odette.org/process/ordering ; https://ref.gs1.org/standards/logistics-interoperability/1.1.1/ ; https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; https://www.odette.org/process/delivery

Frozen horizon은 확정 구간의 변경을 막거나 합의로 제한하는 정책이고, firm은 해당 수량과 기한에 대한 확약 상태이다. 두 개념은 실무에서 동의어처럼 사용되기도 하나 데이터 모델에서는 분리할 것을 제안한다. 계약상 firm이어도 예외 합의로 수정될 수 있으며, frozen 생산순서와 운송 예약의 취소 마감시각은 같은 시간이 아니다. HARMAN은 확정구간의 수량 및 기한을 상호 합의로만 바꿀 수 있도록 한다. 출처: https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf

### 2.2 의사결정 시점의 정보집합

제안: 시각 t(틱), 품목 i, 공급/출하지 s, 납품지 d, 미래 버킷 k를 정의한다. k는 절대 달력 일자/시간 구간으로 저장하며 예측 갱신 시 기존 구간을 상대 인덱스로 밀어 중복시키지 않는다.

$$
\mathcal I_t=\sigma\{E_j: a_j\le t\}
$$

E_j는 메시지·입고·차량 상태 등의 이벤트, a_j는 정책에 실제 공개된 수신 틱이다. 미래 유효일과 수신일을 혼동하지 않는다.

$$
h_k(t)=\operatorname{start}(k)-t,\qquad
0\le H_F(t,s,d,i)\le H_P(t,s,d,i)
$$

H_F는 계약상 firm 구간 길이, H_P는 예측 공개 길이(틱). 버킷이 경계를 걸치는 경우 원자료에서 구간을 분할하거나 상태가 명확한 하위 단위만 firm 처리한다. 실제 메시지가 상태를 명시하면 그 상태를 기간 추정에 우선한다. 동결 대상이 픽업인지 입고인지도 저장한다.

$$
q_{isdk}^{(t)}=q_{isdk}^{F}(t)+q_{isdk}^{P}(t)
$$

이는 동일 버킷의 수량을 중복되지 않는 확정/미확정 부분으로 분리한 **제안 정의**이며 DELFOR와 DELJIT 수량을 합산하라는 뜻이 아니다. 자재승인·제조승인은 별도의 권한 속성으로 보관한다. 확정 요구는 실제 물리적 생산수요와도 분리한다.

| 의사결정 때 볼 수 있는 것 | 볼 수 없는 것 |
|---|---|
| 수신된 최신 일정과 버전, 지난 입출고 누계 | 이후 발행될 수정 일정 |
| 현재 관측 재고, 승인된 호출, 공개된 준비예정량 | 엔진의 미공개 미래 작지 및 미래 실제 생산순서 |
| 계약·운송시간 추정, 알려진 차량·기사·도크 상태 | 미래 교통·고장·돌발 변경 실현값 |
| 현재 승인·거절·미결 운송예약 | 미래 승인 여부를 사실로 가정한 값 |

근거 구조: VDA 4901 §3.1 및 §6, https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%204901%20DE%20-%20Datenaustausch%20in%20der%20Automobilindustrie%20-%20V1.0%20-%202019-12.pdf ; GS1 §3.4, https://ref.gs1.org/standards/logistics-interoperability/1.1.1/

## 3. (b) 메시지 규격 및 표준 처리법

### 3.1 UN/EDIFACT 및 Odette

| 항목 | 공식 의미/적용 |
|---|---|
| DELFOR | 중장기 예측·단기 확정 납품 일정; 승인 정보 포함 가능 |
| DELJIT | DELFOR를 보완하는 세부 JIT/JIS 일정 |
| SCC/4017 = 1 | firm |
| SCC/4017 = 2 | 제조 및 자재 승인 |
| SCC/4017 = 3 | 자재 승인 |
| SCC/4017 = 4 | 계획/예측 |
| QTY/DTM | 수량 및 일시/기간; qualifier와 단위를 같이 해석 |
| IFTMBP / IFTMBF / IFTMBC | 잠정 운송 예약 / 확정 예약 요청 / 예약 확인 |
| DESADV / RECADV | 출하 통지 / 입고 통지 |

4017의 전체 코드 목록에는 이 밖의 코드도 존재한다. 승인 코드 2, 3을 물품 납품 확정 또는 운송사 확정으로 자동 승격하지 않는다. 예약 요청은 운송서비스 구매자의 확약일 수 있지만 운송사가 차량을 확정했다는 증거와는 다르다. IFTMBC는 일반 표준에서 반드시 사용해야 하는 응답은 아니므로 양자 합의에 맞춰 해석한다.

원문:
- UN/EDIFACT DELFOR D.24A §1.3: https://service.unece.org/trade/untdid/d24a/trmd/delfor_c.htm
- 4017 D.01C: https://service.unece.org/trade/untdid/d01c/tred/tred4017.htm
- DELJIT D.18A: https://service.unece.org/trade/untdid/d18a/trmd/deljit_c.htm
- IFTMBF D.22A: https://service.unece.org/trade/untdid/d22a/trmd/iftmbf_c.htm
- IFTMBC D.06A: https://service.unece.org/trade/untdid/d06a/trmd/iftmbc_c.htm
- Odette Delivery: https://www.odette.org/process/delivery

Odette 공개 목록(2026-11-28 확인)에는 공동 자동차 가이드 JM01(DELFOR, EDIFACT D.04A), JM02(DELJIT, D.18A) Version 2025, 2026년 2월 발행이 표시된다. 별도로 OM02 DELINS, OM04 CALDEL, OM05 SYNCRO, OM06 KANBAN 가이드가 있다. 위 UN 표준과 자동차별 메시지 구현 가이드의 버전은 일치하지 않을 수 있으므로 실제 코드 작성 시 메시지 릴리스와 OEM MIG를 함께 지정해야 한다. 첨부 XSD/샘플 메시지 원문 일체는 not found(이번에 내려받아 검증하지 못함). 출처: https://www.odette.org/process/ordering

### 3.2 VDA 구형 및 현대 규격, 실무상 예외

| 구형 | 현대 대응 | 일반 의미 |
|---|---|---|
| VDA 4905 | VDA 4984 (DELFOR) | Lieferabruf(LAB), 납품 일정 |
| VDA 4915 | VDA 4985 (DELJIT) | Feinabruf(FAB), 세부 호출 |
| VDA 4916 | VDA 4986 (DELJIT) | 생산 동기화/JIS 호출 |
| VDA 4913 | VDA 4987 (DESADV) | 출하·납품 명세 |
| 별도 운송 주문 | VDA 4933 | 화물의 운송 주문 및 확인 |

이 표는 기능적 매핑이며 파일 포맷이 호환된다는 의미가 아니다. DRÄXLMAIER의 공급사 EDI 가이드가 구형/현대 규격 대응을 직접 명시한다. VDA 4901 §3.1.2는 FAB를 DELFOR/4984로 구현하는 방식도 소개하고 §6.3에서는 FAB 예고가 4984 또는 4985일 수 있음을 명시한다. 즉 4915→4985라는 대응만으로 확정 상태를 정하면 안 된다. JIT 호출은 고객과 협의하지 않은 수량/시각 변경을 허용하지 않는 것으로 VDA 4901 §6.2에서 다룬다. PUS(픽업 시트)의 경우 시간·수량이 상세하며 누계 대신 순수 요구를 사용한다.

출처: VDA, 2019, 4901 Version 1.0, §3.1, §6.1–6.4: https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%204901%20DE%20-%20Datenaustausch%20in%20der%20Automobilindustrie%20-%20V1.0%20-%202019-12.pdf ; DRÄXLMAIER Supplier EDI Guidelines: https://www.draexlmaier.com/fileadmin/Supplier/Dokumente/Datenaustausch/EDI_2520Guideline_2520EN.pdf

### 3.3 누계 정합 및 일정 갱신 — 제안 수식

VDA 4901 §3.1.1에서 고객 누적 입고 EFZ(Eingangsfortschrittszahl)와 공급사 누적 출하 LFZ(Lieferfortschrittszahl)를 비교해 순수 요구를 조정한다. §6.1에 따르면 새 호출은 기본적으로 이전 수량을 대체하고, 품목/납품지 등 키가 변경되면 기존 키의 제로 호출이 필요할 수 있다. 출처: https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%204901%20DE%20-%20Datenaustausch%20in%20der%20Automobilindustrie%20-%20V1.0%20-%202019-12.pdf

시뮬레이터에서는 동일 품목·고객·출하지·계약·납품점·누계 초기화 기준에서:

$$
I^{\mathrm{transit}}_{i}(t)=LFZ_i(t)-EFZ_i(t)
$$

단위: 개. 분실·반품·폐기·시점 차이·누계 정정이 없고 출하량이 입고량 이상일 때만 미입고 출하량으로 해석한다. 실제로는 미입고량의 ETA와 납품점을 별도로 확인한다.

$$
N_i(t,k)=\left[\sum_{j\le k}R_{ij}^{(t)}-
A_i(t,k)\right]_+
$$

R_ij는 고객이 제시한 기준시점 이후의 순수 납품 요구(개), A는 해당 요구 중 이미 충족됐거나 해당 기한 전에 유효하게 도착할 것으로 배분된 양(개), [x]_+=max(0,x). 버킷별 신규 부족분은 누계 N의 기한별 배분을 통해 구한다. 미래 ETA보다 빠른 기한의 수요에 같은 재고를 이중 배분하지 않는다. 이미 고객 재고와 입고를 반영한 순수 호출 R에 다시 고객 재고·입고를 차감하지 않는다. 총소요 입력일 때만 재고를 먼저 차감하는 별도 adapter를 사용한다. 식은 VDA 원문 수식이 아니라 TAKT의 순수량 정합 규칙이다.

예제(합성): 고객 EFZ=80, 공급사 LFZ=100, 향후 순수 호출 50개, 기존 20개가 그 기한 이전 도착하고 아직 호출에 반영되지 않았다면 추가 출하 30개이다. 기존 20개가 이미 호출에서 차감되었다면 추가 출하는 50개이다. 누계 기준 불일치 시 예약을 자동 생성하지 않고 오류로 표시한다.

갱신 규칙 제안:
1. 키=(고객, 납품점, 계약, 품목, 출하지), 시간 구간, 버전, 메시지 ID를 보존.
2. 전체 교체/부분 수정/취소/제로 호출의 의미를 고객 MIG에 맞춰 적용.
3. DELJIT/PUS가 기존 DELFOR 범위를 구체화하면 동일 요구량의 대체 또는 배분으로 연결. 서로 다른 범위라면 별도 유지.
4. 이미 픽업된 화물은 사라지지 않는다. 취소된 미래 호출과 예약 취소를 별도로 처리하고 운송 중 화물의 조정 비용을 계측.
5. 순수량이 음수가 되거나 누계가 역행할 때 원인을 검증. 음수를 무조건 0으로 숨기지 않는다.

### 3.4 운송능력 예약에 사용되는 실제 수량

**BMW Group, International Terms and Conditions for the Purchase of Production Materials and Automotive Components (IPC), 2022-12-01, §4.3–4.8, p.5–6.** FCA 또는 EXW 계약에서는 공급사가 BMW가 지정한 운송사에 픽업 전날 정오까지 출하준비 정보를 전달하도록 명시한다. 정보에는 상차 장소, 적재단위 종류·수량·ID, 적재단위별 총중량 및 치수, 적층 제약, 픽업일, 도착 일시와 납품 장소 등이 포함된다. 별도 합의가 없으면 VDA 4933 통지를 사용한다. BMW가 지정한 운송 리드타임을 반영해 픽업일을 계산한다. 따라서 BMW의 근거에서 예약 수량의 실체는 단순 부품 개수가 아니라 **물리적 적재단위·중량·공간·시간**이다. 이 계약이 Leipzig/Regensburg/Spartanburg의 모든 계약에 그대로 적용되는지는 not found.

원문: https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

**Volkswagen Group, 2022, VDA 4933 T1 Transport Order, VW3.0, p.3, p.58 및 세그먼트 표; 2023, Change Management LSP EDI.** 공급사가 일반적으로 픽업 전날 운송 주문을 보내고 하루 한 번의 마감시각은 별도 일반 출하 지침에서 정한다. 이 버전에서는 이후 변경을 운송사와 별도로 협의한다. 4984는 자재 요구, 4933 T1은 예정 화물과 적재단위 정보, 4987은 출하 실적이다. VW 온보딩 지침에서 자재운송 확인은 T3이다. T2/T3/T4의 역할은 버전·프로파일에 따라 다르게 쓰일 수 있으므로 VDA 4901의 2019 도식 번호를 VW의 후속 프로파일에 하드코딩하지 않는다. VW 공개 페이지에는 2025-01-10 버전 T1 3.1 및 기타 최신 프로파일도 제공되므로 실제 운영 인터페이스에는 그 버전을 다시 검토해야 한다.

원문: https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/other_edi_messages/vda_4933___standardisierte_transportavisierung__de_/Volkswagen_VDA_4933_t1_en.pdf ; https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://volkswagen-group-business.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf ; https://volkswagen-group-business.com/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_37.html

**GS1, Logistics Interoperability Model (2019, Release 1.1.1 ratified) §3.4.4–3.4.7 및 Transport Capacity Booking 3.6 Guide (2023).** 장기 능력계획은 운송수단 유형·수, 출발/도착 노선, 기간을 포함할 수 있다. 예약은 특정 예상 화물을 위한 공간 요청 및 확인으로서 물건이 실제 출하 준비되기 전에도 이루어진다. 예약 후 실제 운송지시가 예약된 능력을 사용한다. 2019년 3.4.1 초안은 더 상세한 수량(부피, 중량, 팔레트, 트럭 등)을 예로 명시한다. 초안의 지위는 별도로 표시한다. 2012 승인 Transport Instruction Guide는 희소 운송능력의 사전 예약 필요를 설명하되 예시로 항공과 페리를 든다. 이 예를 도로 운송의 법적 요구로 바꾸면 안 된다.

원문: https://ref.gs1.org/standards/logistics-interoperability/1.1.1/ ; https://edi-ecom-xml.gs1.org/functional-user-guide/3_6/TCB.pdf ; https://www.publikationen.gs1-germany.de/Complete/GS1_XML_Standard_Version_3.4.1/profiles_go/transportcapacitybookingresponse/BMS_Transport_Capacity_Booking_and_Response_r3p4p1_d1_7Nov_2019.pdf ; https://www.gs1.org/sites/default/files/docs/xml/GS1_XML_Transport_Instruction_and_Response_-_Implementation_Guide.pdf

| 자원 | 수량 | 예약/배차에 필요한 추가 정보 |
|---|---|---|
| 부품 | 개/품목 | 납기·납품지·준비시각·포장 규칙 |
| 적재단위 | 컨테이너, 팔레트, 운반용기 수 | 규격, 식별자, 적층 가능 여부 |
| 적재공간 | m³, 바닥 면적 m², 필요시 loading metre | 최대 높이, 적층·하역 순서 |
| 중량 | kg, 총중량 | 차량 허용중량, 분배 제약 |
| 운송능력 | 차량/투어 수, 차량·기사 시간 | 노선·운송시간·복귀/다음 투어·휴식 |
| 하역능력 | 도크 슬롯 및 시간 | 도크·상하차 시간·영업 달력 |
| 실제 출하/입고 | 개 및 적재단위 수 | 송장/운송 ID, ETA, 실제 수령 시각 |

처음 네 행의 자료는 BMW/GS1 지침에 근거하며 차량시간·도크 슬롯은 TAKT의 추가 제약으로 도입하는 제안이다. 실제 운송사별 loading metre 환산계수, 계약상 예측 대비 확보율, 노선별 가격·확약률은 not found. VDA의 TLU 식별자는 차량 번호판과 혼동하지 않는다. 차량 자체의 위치·시간을 예약에서 별도로 관리한다.

### 3.5 품목 수량에서 운송능력으로 환산 — TAKT 제안

한 출하 j의 품목 i 수량 q_ij [개], 포장당 수량 u_i [개/용기], 개당 순중량 m_i [kg/개], 포장 자체 중량 p_i [kg/용기], 외형 치수 l_i,w_i,h_i [m], 적층 수 s_i [정수]를 둔다. 전용 포장을 가정한 단순 모델:

$$
n_{ij}=\left\lceil q_{ij}/u_i\right\rceil,\quad
W_j=\sum_i(q_{ij}m_i+n_{ij}p_i)
$$
$$
V_j=\sum_i n_{ij}l_iw_ih_i,\qquad
A_j=\sum_i\left\lceil n_{ij}/s_i\right\rceil l_iw_i
$$

n은 용기 수, W는 총 kg, V는 포장 외형 기준 m³, A는 적층 후 바닥 점유면적의 단순 추정 m². 혼재 포장·부분 팔레트·빈 용기 회수·완충재·외부 팔레트는 각각의 실제 적재단위 트리에 맞게 보정한다. s_i는 차량 높이, 허용 적층, 취급 제약에서 정한다. 박스와 이를 담은 팔레트의 외형 부피를 중복 합산하지 않는다.

차량 v의 가용 kg, m³, m²를 각각 C_v^W,C_v^V,C_v^A라 하면 동일 차량으로 한 방향 화물을 동시에 싣는 단순 하한:

$$
N_{\mathrm{LB}}=\left\lceil\max\left\{W/C^W,V/C^V,A/C^A\right\}\right\rceil
$$

이 값은 동질 차량, 동일 시기, 동일 적재 구간이라는 조건에서의 차량 적재 회수 하한이지 실제 필요한 보유 차량 수나 실현 가능한 배차 해가 아니다. 실제 적재는 치수 배치·축중·하역순서, 밀크런에서 구간별 누적 적재와 빈 용기까지 검사한다.

$$
L_{v,a}^r=\sum_{j:\ a\in\mathrm{onboard}(j,v)}u_j^r\le C_v^r
\quad(r\in\{W,V,A\})
$$

a는 투어 구간, u_j^r는 운송단위 j의 해당 자원 사용량. 차량시간은 주행, 상차, 대기, 하차, 법정 휴식, 후속 위치 전환을 더해 계산한다. 고정된 차량 한 대를 여러 노선에 중복 예약하지 않도록 각각의 시간구간에서 차량 및 기사 점유 제약을 둔다.

합성 예제(수치 전부 시험용): 품목 100개/용기, 필요 750개, 용기당 tare 10kg, 개당 2kg, 외형 1×0.8×0.5m, 2단 적층이면 8용기, 1,580kg, 3.2m³, 바닥 3.2m²이다. 그 다음 예약은 이 화물의 픽업 창 및 목적지와 차량 제약을 함께 비교해야 한다. 자동차 OEM의 평균 포장 규격을 주장하는 예가 아니다.

방법 근거: BMW §4.5, https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; Google OR-Tools CVRP, https://developers.google.com/optimization/routing/cvrp ; VRPTW, https://developers.google.com/optimization/routing/vrptw ; Crainic 등(2024), https://doi.org/10.1016/j.ejor.2023.09.003

### 3.6 확정 요구와 예약 능력을 결합하는 최적화

다음 식은 표준의 의무 알고리즘이 아니고 논문들의 2단계 확률계획 접근을 TAKT에 축약한 것이다.

의사결정 t에 공개된 예측을 바탕으로 노선 l, 출발 버킷 k에 대한 미충족 실질 수요를 X_lk [표준화된 적재능력 단위]로 정의한다. 이미 확정/예약된 용량이 실제 가용할 경우 그만큼 차감한다. 이기종 용량은 벡터로 처리하며, 한 스칼라로 축약할 때는 한 병목 자원에 한정한다.

$$
X_{lk}=X_{lk}^{F}+X_{lk}^{P}
$$

X^F는 확정 순수 요구의 적재 환산량, X^P는 미확정 추가량의 확률변수. 확정과 예측 중복을 제거하고 공급사 출하 준비·재고·납기 관계를 확인한다. 미확정 예측에도 사전 용량을 할당할 수 있지만 아직 없는 실물 화물을 픽업한 것으로 처리하지 않는다.

간단한 경제적 예약량 모형:

$$
\min_{b\ge0}\ E[c_o(b-X)_+ + c_u(X-b)_+\mid\mathcal I_t]
$$
$$
F_{X\mid\mathcal I_t}(b^*)\ge\frac{c_u}{c_u+c_o}
$$

b는 신규 확보 용량, c_o는 과다 확보의 순증분 비용 [화폐/용량], c_u는 부족의 순증분 비용 [화폐/용량]. 두 값이 양수이고 선형 과부족 비용을 전제하면 최적 b는 위 비율의 최소 분위수(연속 분포에서는 등식). 예를 들어 c_u=4, c_o=1이라는 **합성** 가정에서는 0.8 분위수이다. 이는 공급망의 보편적 80% 예약 규칙이 아니다. 차량·투어 단위 정수라면 인접 실행가능 정수 후보를 평가한다. 고정 예약비, 자원 결합, 비용의 비선형성이 있으면 이 단순식이 정확하지 않다. c_u에는 우회·급송·정지의 기대 증분 비용을 포함할 수 있으나 동일 사건 비용을 중복 계상하지 않는다.

정확도를 높이는 2단계 구조:

$$
\min_{b\in\mathcal B_t}\ c^{\mathrm{book}}\cdot b+
\sum_{\omega\in\Omega_t}p_\omega\,Q(b,\omega)
$$
$$
Q(b,\omega)=\min_{x,e,z\in\mathcal X(b,\omega)}
\big[C_{\mathrm{idle}}+C_{\mathrm{late,H}}+C_{\mathrm{truck}}+
C_{\mathrm{holding}}+C_{\mathrm{extra}}+C_{\mathrm{cancel}}\big]_\omega
$$

b는 예약량(노선·구간·차량 유형별 정수 또는 공간 단위), c^book는 실제 예약에 드는 단위 비용, Ω_t는 시점 t에서 생성한 조건부 예측 시나리오, p_ω는 합이 1인 확률. x는 실제 배차, e는 추가 차량/급송, z는 지연·재예약·취소 등 후속 조치. X는 법규·차량·도크·재고·시간창 제약을 포함한다. 내부 자가차량의 고정비·기사 임금이 기존 장부에 이미 있는 경우 예약 자체의 추가 비용을 중복시키지 않고 다른 배차를 포기한 기회비용을 반영한다. 외부 운송의 경우 예약비·취소비는 실제 계약에 근거해야 한다.

$$
\sum_{j}a_{jv\tau}x_{jv}\le 1,\quad
L_{v,a}^r\le C_v^r,\quad
t_j^{\mathrm{pickup}}\ge t_j^{\mathrm{ready}}
$$

a_jvτ는 해당 투어가 차량 v를 시각 τ에 점유하는 지시자(1/0). 기사는 별도의 점유 및 운전시간 제약을 만족해야 한다. 공유 적재가 가능한 여러 화물은 하나의 투어 변수로 묶어 위 점유제약을 적용한다. 예약은 후속 단계에서 자원 손실·요청 거절이 일어날 수 있으며, 확정 예약이라도 실제 가용능력 A_lkω가 부족할 수 있도록 한다. 최초 b는 시나리오별로 달리 고를 수 없다(nonanticipativity). 후속 결정은 실제 그때 공개된 이벤트에만 의존해야 한다.

관련 일차 연구:
- Teodor Gabriel Crainic, Guido Perboli, Walter Rei, Mariangela Rosano, Veronica Lerma (2024), “Capacity planning with uncertainty on contract fulfillment,” European Journal of Operational Research 314(1), 152–175. 계약용량 손실과 임시 추가능력, 화물 수요의 불확실성을 함께 고려하는 2단계 확률 bin packing. 공개 전문: https://5g-loginnov.eu/wp-content/uploads/2024/01/Capacity-Planning-with-uncertainty-on-contract-fulfillment-1.pdf ; DOI: https://doi.org/10.1016/j.ejor.2023.09.003
- Julian Baals, Simon Emde, Ola Jabali (2026), “Optimal Assignment of Shipments to Milk Runs for Just-in-Time Part Supply Under Uncertain Due Dates,” Transportation Science 60(4), 652–674. 밀크런을 사전에 배정하고 생산순서가 변경된 후 도착시각 조정·급송을 허용하는 2단계 모델. 초록에서 70개 시험문제 중 62개 최적해를 보고. https://doi.org/10.1287/trsc.2025.0189 ; https://pubsonline.informs.org/doi/10.1287/trsc.2025.0189
- Reinhard Baller, Pirmin Fontaine, Stefan Minner, Zhen Lai (2022), “Optimizing automotive inbound logistics: A mixed-integer linear programming approach,” Transportation Research Part E 163, 102734. 수요 충족, 차량 적재율, 입고 처리, 저장장소, 회수용기 제약 등을 포함. 독일 자동차 공장 사례. 출판사 초록 및 TUM 서지 확인: https://doi.org/10.1016/j.tre.2022.102734 ; https://portal.fis.tum.de/en/publications/optimizing-automotive-inbound-logistics-a-mixed-integer-linear-pr/
- Anne Meyer, Boris Amberg (2018), “Transport concept selection considering supplier milk runs – An integrated model and a case study from the automotive industry,” Transportation Research Part E 113, 147–169. 유럽 인바운드의 직송·지역 집하·정기 밀크런 선택을 결합한 전술 계획 모델. 출판사 초록 확인: https://doi.org/10.1016/j.tre.2017.07.004 ; https://www.sciencedirect.com/science/article/pii/S136655451631002X

위 연구들은 예약을 위해 미래 수요를 쓰는 접근의 타당성 및 문제 구조를 지원하지만 TAKT에서 특정 분위수, 고정 예약 비율, 비용절감률의 최적성을 증명하지 않는다. 특히 2단계 모델의 완전 정보 recourse가 실제 온라인 정책에서 오라클이 되지 않도록 롤링 실행으로 제한해야 한다.

## 4. (c) 수치 근거 및 전용 조건

### 4.1 확인된 일정/예약 시간 범위

| 출처·버전 | 보고된 값 | 정확한 의미 | 전용 조건 |
|---|---|---|---|
| Odette Ordering | 6–12개월 | 통상 장기 요구 전망 | 단기 firm 길이가 아님 |
| VDA 4901, 2019 §3.1 | 6–12개월 예시, 주간 갱신 예시; FAB는 하루 여러 회 가능 | 공급계획과 정밀 호출 | 납품 방식·계약별 |
| BMW IPC 2022 §4.5 | 픽업 전날 12:00까지 | FCA/EXW 출하준비 통지 마감 | 당일 시간대 및 업무일 적용 |
| VW T1 2022 §2 | 일반적으로 픽업 전날, 일 1회 | 운송 주문 통지 | 지역 운송사/참여 사업장, 별도 cut-off |
| OPmobility Lighting rev.06 (2024), §2.5 | FCA 1일; DAP 1일+운송시간, 예시 3일(운송 2일) | 비 VMI·비 JIT firm 구간 | 계약·Incoterm 및 운송시간 의존 |
| OPmobility 같은 지침 | 해상 2주, 항공 1주 추가 예약 시간 수용 가능 | 대륙간 운송의 예외 | 도로에 전용 금지 |
| HARMAN Automotive 2024 pp.9–10 | MRP 주간 갱신, firm은 마지막 출하지의 운송시간에 연동 | forecast 및 firm zone | 사이트·프로그램·공급사별 |
| GS1 Booking 3.6, 2023 | 통상 출하 전 1주 미만 | 예상 화물 공간 예약 기간 | 전체 산업 예시, 자동차 표본 통계 아님 |
| GS1 Capacity Requirements 3.6, 2023 p.8 | 3–4개월 전 월별, 2개월 전 주별, 1개월 전 앞 2주 일별/뒤 2주 주별 | 수요가 가까워짐에 따라 세분하는 use case 예시 | 확정 horizon 아님 |

출처(표 행 순서):
- https://www.odette.org/process/ordering
- https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%204901%20DE%20-%20Datenaustausch%20in%20der%20Automobilindustrie%20-%20V1.0%20-%202019-12.pdf
- https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf
- https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/other_edi_messages/vda_4933___standardisierte_transportavisierung__de_/Volkswagen_VDA_4933_t1_en.pdf
- https://www.opmobility.com/wp-content/uploads/2024/07/lsm-scm-420-supplier-logistics-manual-20240521.pdf
- https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf
- https://edi-ecom-xml.gs1.org/functional-user-guide/3_6/TCB.pdf
- https://www.publikationen.gs1-germany.de/Complete/gs1_xml_3.6/profiles_go/transportcapacityrequirements/BMS_Transport_Capacity_Requirements_r3p6p0_r1.pdf

BMW 전날 정오 마감은 24시간 리드타임과 동치가 아니다. 합성 변환 예: 익일 06:00 픽업이면 18시간=2,160틱, 익일 18:00이면 30시간=3,600틱(달력상 연속일 가정). 1일=2,880틱, 3일=8,640틱, 7일=20,160틱. 실험에서는 영업일과 휴일, 시간대, 픽업/입고 기준을 설정하고 실제 cutoff 함수를 사용한다. 6–12개월 장기 수요 전체를 8.6일 판의 배차 정보로 펼칠 이유는 없지만 판 시작 전에 이미 계획된 계약·정기 노선·예약·운송 중 화물이 존재하는 초기 상태를 표현해야 한다. 이 변환은 프로젝트의 30초 틱에서 도출된 산술이다.

### 4.2 우리 판별 직접 확인 가능 여부

| 판 | 확인된 직접/간접 근거 | 실제 site-specific firm, forecast, 운송예약 파라미터 |
|---|---|---|
| BMW Leipzig/Regensburg | BMW Group IPC의 일반 절차 | not found |
| Škoda Mladá Boleslav | Škoda Auto 공식 EDI 사이트에 연속생산 DELFOR D04A/VDA4984, DESADV VDA4987 명시 | not found |
| Toyota-area Mikawa | 이번 검색에서 실제 해당 지역 공급계약/firm 구간과 차량 예약 자료 확인 못함 | not found |
| Hyundai Asan | 이번 검색에서 해당 공장의 일정·운송사 예약 자료 확인 못함 | not found |
| BMW Spartanburg | BMW Group IPC; Automotive Logistics의 2023 현장 취재 보조 사례 | 실제 전체 노선별 firm/예약은 not found |

Škoda 원문: https://edi.skoda-auto.cz/connection?panel=rad&tab=2 (검색 색인 본문 확인, 직접 재열기는 실패). BMW 계약: 위 §4.5 URL. Spartanburg 보조 사례: https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 — BMW 담당자 인터뷰를 포함한 산업매체 보도로, 인근 JIS 공급사 특정 부품의 호출이 라인 공급 3~8시간 전으로 달라질 수 있음을 보도한다. OEM 표준 계약 원문이나 전체 모집단의 확정/예약 기간이 아니므로 보조 민감도 시나리오만 허용한다.

완성차 outbound에 관한 ECG/Odette/VDA의 2024 FV13a는 연간·월간·주간 모델별 차량 운송 전망으로 LSP의 자산/인력 계획을 지원한다. 이는 예측을 수송 자원 계획에 활용한다는 별도 산업 사례이나 부품 인바운드에서 동일한 단위 및 수치를 쓴다는 근거가 아니다. 원문: https://www.odette.org/uploads/resources/document/FV13a_VehicleTransportForecast_V1R3.pdf

### 4.3 연구 결과의 정량적 범위와 한계

| 연구 | 확인된 정량 결과 | 해석 |
|---|---|---|
| Baller et al. 2022, TR-E 163 | 독일 자동차 공장, 공급사 570, SKU 3,927, 사례 비용 33.86% 절감, CO₂ 74.66% 절감 | 해당 모델 및 사례의 as-is 비교, 우리 장부/판의 기대 절감률 아님 |
| Baals et al. 2026, Transportation Science | 70개 realistic test instance 중 62개 최적해 도출 | 알고리즘 성능, 실공장 운영 성공률 아님 |
| Crainic et al. 2024, EJOR Table 6 | 표의 조합별 1단계 확보 비율 long-haul 26.49~69.03%, urban 61.24~86.78% (표 기재 셀의 최솟값·최댓값) | 서로 다른 가용성/비용 조건의 계산 실험 결과, 자동차 고정 예약률 아님 |

Crainic의 수치는 Table 6의 Cap_FS 열 값을 범위로 정리한 것이며 표본 전체의 최솟값·최댓값이나 OEM 실측 분포가 아니다. 분모와 상세 비용구조는 논문의 해당 정의에 따라야 하므로 TAKT의 차량대수 확보율과 직접 비교하지 않는다. 장거리/도심 설정, 가용성·추가 용량·손실을 고려한 모델에서 얻은 결과이다. 자료: https://5g-loginnov.eu/wp-content/uploads/2024/01/Capacity-Planning-with-uncertainty-on-contract-fulfillment-1.pdf ; https://doi.org/10.1016/j.ejor.2023.09.003 ; https://doi.org/10.1016/j.tre.2022.102734 ; https://doi.org/10.1287/trsc.2025.0189

**확인 실패(not found):** 다섯 대상 판 실제 DELFOR/DELJIT 버전별 forecast revision 원장, 부품별 확정/예측 비율의 실측 분포, OEM별 예약 전환율, 시간대별 운송 거절률, 실제 차량·도크 용량 예약 SLA, 취소·급송 비용, 공장별 예측 오차의 리드타임별 분포, 공급사별 적재율 및 포장 규격 데이터. 표준은 이런 값의 단일 권장치를 정하지 않는다(이번에 확인한 표준 범위에서). 이를 임의 숫자로 보정하지 않는다. 정량 실험을 위한 가상 입력은 아래에서 명시적으로 구별한다.

## 5. (d) 공개 자료, 벤치마크, 오픈소스 및 이용 조건

| 자료 | 사용 목적 | 접근 및 제한 |
|---|---|---|
| UN/EDIFACT DELFOR/DELJIT 및 4017 | 파싱·commitment 코드 의미의 단위시험 | 공개 HTML 명세. 재배포 라이선스 별도 확인, 실제 주문 데이터 아님 |
| VDA 4901 및 VW/BMW 가이드 | 예외·출하준비·운송 주문·누계 테스트 | 공개 열람 문서. VDA 4901은 출처 명시 조건의 복제 안내가 있으나 각 OEM 자료의 재배포 권리는 별도 확인 |
| Odette JM01/JM02 | 자동차별 적용 프로파일 | 공개 목록 확인, 첨부 및 등록·다운로드 조건 상세는 not found |
| GS1 3.6 guide 및 BMS | transport capacity request/booking/response 모델 | 공개 문서, GS1 저작권·IP 조건, 오픈 데이터로 간주하지 않음 |
| Crainic et al. 2024 실험 생성기 | 불확실 용량 예약 벤치마크 후보 | 논문에서 Bitbucket URL 명시; 이번 직접 접근 실패, 현행 접근 및 라이선스 not found |
| Baals et al. 2026 보충자료 | 불확실 납기 밀크런 테스트 후보 | DOI 페이지가 online appendix 안내. 데이터·코드 파일과 라이선스 직접 확인 not found |
| Baller et al. 2022 | 대규모 인바운드 제약 비교 | 실제 원자료 및 재현 코드 공개 위치 not found |
| Solomon VRPTW | 경로·용량·시간창 검증 | 공개 연구용 예제, 실거래 forecast/booking 아님. 원 인스턴스 재배포 라이선스 별도 확인 |
| VROOM scripts | Solomon 100-job 등 벤치마크 실행 | GitHub 공개 열람; 스크립트와 원데이터 권리 구분, 원 인스턴스 라이선스 not found |
| Google OR-Tools | CVRP/VRPTW 및 다차원 용량, 후보 경로 생성 | Apache-2.0; 외부 유료 Route Optimization API와 별도 |
| pydifact | Python UN/EDIFACT 구문 parser/serializer | MIT, README에 API 안정성 제한 명시. OEM 비즈니스 규칙 검증기는 별도 작성 |

각 자료 URL:
- https://service.unece.org/trade/untdid/d24a/trmd/delfor_c.htm
- https://service.unece.org/trade/untdid/d18a/trmd/deljit_c.htm
- https://service.unece.org/trade/untdid/d01c/tred/tred4017.htm
- https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%204901%20DE%20-%20Datenaustausch%20in%20der%20Automobilindustrie%20-%20V1.0%20-%202019-12.pdf
- https://www.odette.org/process/ordering
- https://edi-ecom-xml.gs1.org/functional-user-guide/3_6/TCB.pdf
- https://bitbucket.org/orgroup/capacity-planning-with-uncertainty-on-contract-fulfillment/
- https://doi.org/10.1287/trsc.2025.0189
- https://doi.org/10.1016/j.tre.2022.102734
- Marius M. Solomon (1987), “Algorithms for the Vehicle Routing and Scheduling Problems with Time Window Constraints,” Operations Research 35(2), 254–265, https://doi.org/10.1287/opre.35.2.254
- https://github.com/VROOM-Project/vroom/wiki/Benchmarks ; https://github.com/VROOM-Project/vroom-scripts/blob/master/benchmarks/VRPTW/README.md
- https://github.com/google/or-tools/blob/stable/LICENSE ; https://developers.google.com/optimization/routing/cvrp ; https://developers.google.com/optimization/routing/vrptw
- https://github.com/nerdocs/pydifact

자료 우선순위: (1) OEM 원문으로 메시지 의미와 기한 검증, (2) 인공 fixture로 revision/누계/예약 상태 전이 검증, (3) VRPTW 공개 인스턴스로 물리 경로 해법 검증, (4) 당사 판 paired runs로 정책 효과 검증, (5) 실제 기업의 익명화된 시계열이 확보될 경우 calibration 및 external validation. 공개 VRP 데이터가 통계적으로 자동차 현장과 같다고 주장하지 않는다.

권장 익명 데이터 스키마(제안): 메시지 발신/수신시각, schedule version, key, 버킷, 수량·단위·commitment, original/replace/cancel, EFZ/LFZ 및 초기화 기준, forecast/firm 이력, 준비시각, shipment ID, packing unit 수/치수/중량, 예약 요청/승인/거절/취소/실제 배차 시각, 출발/도착/하역시각, 적재능력, 미이행 원인 및 비용. 개인정보나 영업비밀 없이 해시 키와 상대 시간을 사용할 수 있다. 공개 원자료 not found이므로 실제 BMW/Škoda/Toyota/Hyundai의 trace라고 표시한 합성 데이터를 배포해서는 안 된다.

## 6. (e) TAKT에 적용할 재현 가능 검증안

### 6.1 최소 모듈, 정보권한 및 상태

정책 레이어를 네 가지로 분리한다.

| 객체 | 필수 데이터 |
|---|---|
| ScheduleSnapshot | receivedTick, effectiveDate, revision, source, customer, shipFrom, shipTo, item, bucket, quantity, unit, commitmentCode, eventType, timeBasis |
| ShipmentRequest | requestId, scheduleRefs, plannedQuantity, readyTick/ETA, pickupWindow, deliveryWindow, loadUnits, mass/volume/footprint |
| CapacityBooking | bookingId, route/vehicleType/resource, requestTick, slot interval, reservedCapacity, status, expiry, cost terms |
| ActualMovement | bookingId, shipmentId, loadedQuantity, actualLoadUnits, pickup/arrival/receipt, cancellation/rejection reason |

상태 전이 제안: forecasted capacity → requested → accepted/partially accepted/rejected → assigned → picked up → delivered, 또는 expired/cancelled. forecasted material과 이 상태는 별도 객체. 실물 작지/재고를 수정하는 것은 엔진만 수행하고 계획 메시지는 읽기 전용 정보 계층이다. accepted 예약은 다른 배차가 해당 자원을 쓸 수 있는지 확인한다. 필요하지 않은 예약은 규칙에 따라 풀되, 계약 비용이 있으면 부과한다. 예약 취소가 수요 취소를 의미하지 않고, 반대로 수요 취소가 물리적 트럭을 순간이동시키지도 않는다.

$$
t_{\mathrm{latest,pickup}}=d_{\mathrm{receipt}}-\widehat L_{\mathrm{pickup\to receipt}},
\quad
t_{\mathrm{request}}\le \mathrm{cutoff}(t_{\mathrm{pickup}})
$$

d는 수취 요구시각, L은 예상 운송 및 인수 처리시간(정의 일관), cutoff는 계약 및 달력 기반 함수. 운송사에 예상 리드타임을 실제 확정 완료시각으로 전달하지 않는다. 이 식은 BMW §4.5의 픽업일 역산을 TAKT로 표현한 것이다. 출처: https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

### 6.2 합성 메시지 fixture 및 시간창

실측 예측오차가 없어 다음은 **실험 설계 가정**으로만 설정한다. 사용자 지정 실험값이 아니다. 데이터 생성·버전·시드·파라미터를 고정하고 원장 및 정책 접근로그를 보존한다.

| 항목 | 1차 실험 | 민감도 |
|---|---|---|
| 확정 구간 H_F | 1일(2,880틱), 도착/픽업 기준 명시 | 3시간, 8시간(JIS 가상 시나리오), 3일 |
| 예측 가시 구간 H_P | 7일(20,160틱) | 3일, 판 길이 수준; 6–12개월 집계 계획은 별도 초기 조건 |
| 업데이트 | 1일 1회 | 6시간·1주, 예외 메시지 |
| 예약 마감 | 계획 픽업 전날 정오(BMW 조건을 흉내 낸 설정) | 즉시 예약 가능, 6/24/48시간 고정 lead time |
| 예측 변동 | 합성 mean-unbiased 변동(아래 정의) | 오차 수준 0/0.1/0.3/0.5, 공통 충격 포함 |
| 예약 가용성 | 자가차량의 실제 물리 능력 제약 | 추가 외부차량 모형에서만 0/0.1/0.3의 합성 손실 스트레스 |
| 동결 구간 | 임의 수정 금지 | 명시적 합의 예외·수량 수정 이벤트 |

일정 간격 근거의 출처: https://www.odette.org/process/ordering ; https://www.opmobility.com/wp-content/uploads/2024/07/lsm-scm-420-supplier-logistics-manual-20240521.pdf ; https://edi-ecom-xml.gs1.org/functional-user-guide/3_6/TCB.pdf ; https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf . 3·8시간은 Spartanburg 사례 보도에 대응시키는 스트레스 설정이며 그 자체를 모든 판 firm 값으로 보정하지 않는다. https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032

미래 수요 D_ik의 공개 예측 생성(합성, 실측 아님):

$$
D_{ik}=\mathrm{round}_{+}\big[\mu_{ik}\exp(Z_k+Z_{ik}-\tfrac12(\sigma_c^2+\sigma_i^2))\big]
$$

μ_ik는 그 시점까지 공개 가능한 계획량, Z_k∼N(0,σ_c²)는 공통 충격, Z_ik∼N(0,σ_i²)는 품목별 충격. 연속값의 기대는 μ이며 반올림 후 정확히 unbiased가 보장되지는 않는다. 공통 충격과 품목 충격은 독립으로 설계할 수 있다. 장기 μ 및 조건부 업데이트는 과거 관측 또는 먼저 생성된 공개 계획을 기반으로 계산한다. 실현 수요에서 미래 정보를 역산해 현재 예측으로 전달하지 않는다. 기존 판의 작지 생성기를 바꾸지 않는 1차 replay에서는 동일한 미래 작지 스트림으로부터 미리 정해진 정보 공개 시점의 확정 호출만 노출하고 예측은 별도 사전 계획/과거 학습 데이터에서 만든다. 위 합성식은 별도의 통제 실험에서만 사용하여 물리적 수요 변경의 효과를 분리한다. 시나리오의 seed와 환경 seed는 별도 스트림이다.

확정량의 공개 이벤트는 버킷이 firm 구간에 들어올 때 발생한다. 예측 오차를 평가하는 단계에서는 현재까지 받은 vintage별 예측에 대해:

$$
e_{ik}^{(t)}=D_{ik}-\hat D_{ik\mid t},
\quad
WAPE(h)=\frac{\sum_{(i,k,t)\in S_h}|e_{ik}^{(t)}|}{\sum_{S_h}D_{ik}}
$$

S_h는 예측 리드타임 h의 동일 대상 집합(예: 발행 시각 기준 24시간 이전 빈), D의 분모가 0이면 NA로 기록한다. Bias(h)=Σ(예측−실제)/Σ실제도 함께 기록한다. 확정시각 전후 revision 횟수, freeze 위반율, signed revision quantity, 예약 변경·취소량을 산출한다. 이는 프로젝트 metric 제안이며 업계 평균 수치가 아니다.

### 6.3 단위시험: 모델이 지켜야 할 일곱 가지 반례

| 테스트 | 입력(합성) | 정답 |
|---|---|---|
| 대체 갱신 | 동일 키·버킷 예측 100→120 | 현재 요구 120, 220 금지 |
| 예측→확정 | 예측 100 중 80을 확정 호출 | 같은 요구 범위이면 80 확정+20 미확정, 180 금지 |
| 주문·확인 구분 | 8개 적재단위 요청, 운송사 5개 확인 | confirmed=5, pending/rejected=3 |
| 픽업 전 취소 | 확정 80 중 20을 합의로 취소 | 수요 및 예약 참조 갱신, 취소비는 계약별 |
| 픽업 후 취소 | 80 출하 후 미래 호출 0 | 운송 중 80 보존, 재지정/반품 처리 별도 |
| 가용 능력 충돌 | 동일 시간에 차량 하나를 두 투어가 요청 | 최대 하나만 실제 확정, 추가투어 지연/다른 차 |
| 미래 누출 | t+1 수정 이벤트만 변경, t 이전 정보 동일 | 시각 t까지의 예약·배차 결정 해시 동일 |

8번째 시간기준 시험 권장: FCA 픽업 기준과 DAP 도착 기준을 동일 리드타임으로 변환하면 실제 납기 동일이어야 하고, tick floor/ceil 때문에 마감 이후에 발주하지 않아야 한다. 9번째 누계 시험: 기존 선적의 누계 반영 유무를 각각 주입하여 §3.3의 30개/50개 정답을 확인한다. 위 테스트 중 한 건이라도 실패하면 정책 효과와 무관하게 구현을 무효 판정한다.

### 6.4 짝 비교 실험 설계

목표: 예측을 이용한 사전 운송능력 계획이 현재 관측 가능한 확정 요구만을 사용한 배차보다 비용·정시율을 개선하는지, 또는 용량 선점으로 다른 공장의 정지가 증가하는지 확인한다.

| 팔 | 정보 및 정책 | 역할 |
|---|---|---|
| B0 | 현재 가동 기준 배차 규칙, 기존 가시성은 그대로 기록 | 현재 기준판 |
| B1 | B0와 동일한 배차 순위 + 확정 호출만 가시화, 미래 예약 없음 | 정보 통제 기준 |
| P1 | B1 + 확정 요구만으로 향후 차량/공간을 선예약 | 확정 예약 효과 |
| P2 | P1 + 예측 미확정량의 조건부 평균에 근거한 잠정 예약 | 평균 예측 효과 |
| P3 | P1 + 불확실성 시나리오/비용 분위수에 따른 잠정 예약 및 rolling 갱신 | 후보 정책 |
| Oracle | 실제 미래 작지·교통 등을 미리 알고 같은 제약 하에 계획 | 정보 상한 진단, 운영 후보 제외 |

모든 팔의 실행 배차 규칙과 재고 정책은 가능한 동일하게 유지한다. B0가 이미 미래를 아는 경우 B0 대 P3는 실사용 개선과 정보조건 변경이 섞이므로 P3 대 B1/P1도 반드시 기록한다. 단순 mean 예약 P2와 비교해야 불확실성 모형 자체의 가치가 드러난다. 외부차량은 모든 팔에서 동일한 공급 제한·가격·리드타임을 제공하거나 전 팔에서 금지한다. 예약이라는 이름만으로 추가 트럭을 생성하지 않는다.

훈련/잠금/검증 제안(실측 결과 아님):
- Leipzig 15개 훈련 시드 1001–1015: 정보 공개 구조·c_u/c_o 및 후보 파라미터 검토. 실제 기준판에서 지원되는 seed 범위 확인 필요.
- Leipzig 30개 신규 검증 시드 2001–2030: 파라미터·코드·판정 계약을 고정한 뒤 한 번 평가.
- Held-out: Škoda 판 30개 시드 3001–3030. 지리·노선·공장 수 등이 다른 판으로 외부형 검증. 이 판의 실제 회사 파라미터가 없으므로 합성 구조 일반화 검증으로만 해석한다.
- 보조 held-out: Mikawa, Asan, Spartanburg에서 동일 정책 및 별도 현장 파라미터가 확인될 경우 다시 적용. 실제 공장 자료 부재 시 모든 판에 동일한 합성 스트레스 조건을 사용하고 실제 기업 관행을 검증했다고 주장하지 않는다.
- 동일 짝의 잠재 수요, 고장, 도로 지연 등 외생 난수는 분리된 stream 또는 event-keyed RNG를 사용한다. 호출 횟수가 달라져 환경 난수 순서가 바뀌는 것을 방지한다.
- 저장 항목: 기준 git SHA, 판 설정 hash, seed 목록, 스케줄 fixture hash, 초기 재고·진행 중 출하·예약, 공개된 정보의 hash, 비용 계측 버전, 자원 예약 상태 로그, 각 팔 결과, paired diff, 실험 재현 명령 및 실행환경. 구현 코드는 이번 연구 범위에서 변경하거나 실행하지 않았다.

Leipzig 프로젝트 내부 잠정 기준에는 29→40대의 차이 및 높은 무유휴 차량 시간비율이 나타난다. 이를 실제 OEM 실측치로 사용하지 않는다. 29/40대 조건은 자원 희소성 민감도 후보로만 사용하고, 같은 차량대수 내에서 정책을 비교한다. 시작부터 유효한 예약과 운송 중 재고를 모든 팔에 동일하게 주거나 별도 시작 전 준비기간에서 만들어 판 시작 편향을 방지한다. 판 끝을 아는 특수 정책을 금지하고, 예약 결정의 lookahead와 통계 평가 구간을 분리한다.

### 6.5 지각 장부의 유한 수평선 편향 수정 및 결과지표

프로젝트의 완료 시 1회 부과 방식은 열린 지각 작지에 대해 종료 시점까지 쌓인 지각비를 0으로 기록한다. P3가 실제 지각 작지를 더 많이 완료하면 그 비용만 더 드러나는 역전 가능성이 있다. 이는 사용자가 제시한 장부 정의에서 수학적으로 도출된다.

H=종료 틱, r_o=release tick, d_o=due tick, C_o=완료 틱(미완료는 +∞), q_o=작지 전체 수량, k_o=단위 지각률 [비용/(개·틱)]이다. O_H는 판에서 유효하게 release된 작지 집합. 프로젝트 현행 방식이 전체 작지 수량에 대한 완료 지각비라는 전제에서:

$$
C_{\mathrm{late,old}}(H)=
\sum_{o\in O_H:C_o\le H} k_o q_o(C_o-d_o)_+
$$
$$
C_{\mathrm{late,H}}=
\sum_{o\in O_H}k_oq_o(\min(C_o,H)-d_o)_+
$$

두 번째 식은 종료 시점까지의 누적 지각 노출량으로서 완료 작업의 비용은 그대로, 미완료의 이미 발생한 지각을 함께 평가한다. H 이전 시작시점의 지각이 있으면 기간 내 증가분만 반영하거나 동일 초기 지각 원장을 사용한다. r_o≤d_o를 기본으로 하고 예외는 동일한 계약 해석을 적용한다. 부분 납품에 대한 지각 과금이 실제 정책이면 전체 q 대신 잔량 q_o(τ)를 사용하는 별도 식이 필요하다.

$$
C_{\mathrm{late,partial}}=
\sum_{o}\sum_{\tau=\max(0,r_o,d_o)}^{H-1} k_o\,q_o^{\mathrm{open}}(\tau)
$$

경계 convention을 맞춰 d에서 C까지의 차이 C−d를 정확히 재현한다. 기존 완료 장부에 누적식을 전부 다시 더하면 중복 과금이므로 종료 보정분(미완료 항목)만 추가하거나 누적 장부로 독립 산출한다. 현재 비용에 포함되지 않은 종료 이후 예상 지각을 실제로 발생한 비용인 것처럼 청구하지 않는다. 종료 후 drain 검증은 별도 민감도이며 동일 마감 코호트를 완료까지 추적한다.

$$
C_H=C_{\mathrm{idle}}+C_{\mathrm{late,H}}+C_{\mathrm{truck}}+
C_{\mathrm{holding}}+C_{\mathrm{other}}+C_{\mathrm{reservation,incremental}}
$$

정지 비용은 현재 정의에 따라 demand가 있으나 재료 부족으로 batch를 시작하지 못한 각 틱을 집계한다. 정지와 지각이 경제적으로 중복되는지는 별도 비용 감사 과제이며 이번 비교에서는 양쪽을 동일하게 유지하고 각각도 보고한다.

$$
\mathrm{OTIF}_{\mathrm{project}}=
\frac{\sum_{o:0\le d_o\le H} \mathbf 1(C_o\le d_o)}
{\#\{o:0\le d_o\le H\}}
$$

분모는 기한이 판 안에 든 코호트, 완료되지 않으면 성공 0, 분모 0이면 NA. 같은 실제 작지 세트·기한을 비교하며 forecast 메시지 갱신으로 평가 기한을 정책이 임의 변경하는 것을 금지한다. 이 지표는 사용자 프로젝트의 작지 정시율 정의이지 실물 수령 OTIF의 산업 표준과 동일하다고 주장하지 않는다. 별도로 실물 납품량 기준 정시 완납률도 수집할 수 있다.

| 보조지표 | 정의(제안) |
|---|---|
| 예약 이행률 | 시간창 안 실제 사용한 승인 예약 능력 / 해당 승인 예약 능력 |
| 예약 거절률 | 거절된 요청량 / 전체 요청량; 부분 승인도 수량 기준 반영 |
| 미사용 확정용량률 | 미사용·취소 승인 용량 / 승인 용량 |
| 과예약/미확보 | 각각 (b−X)_+, (X−b)_+; 동일 단위·노선·버킷에서 |
| 현물 급송 | 급송 비용·회수·수량 및 사유 |
| 자원 충돌 | 차량·기사·도크 중복 또는 제약 위반 수 |
| 정지 부담 전가 | 공장별 재료부족 틱 및 종료 시 지각 미완료 수/수량 |
| 예측 오류 | 리드타임별 WAPE, bias, revision, 확정구간 위반율 |
| 실제 예약시간 | 예약에서 실행까지, 승인에서 픽업까지의 분포 |
| 예약의 기회비용 | 보류된 다른 투어의 증분 비용 추정; 실물 원장과 분리 |

각 비율의 분모 0은 NA. 차량-시간·팔레트·kg를 섞어 한 비율로 산출하지 않는다. 같은 승인 예약의 수정 이력은 최종 유효량 또는 시각별 용량점유로 계산하고 여러 revision의 단순 합을 피한다. 정시 예약 이행과 실제 공장 정시율은 다른 지표다.

### 6.6 사전 판정 계약 및 무효화 조건

짝 s의 차이:

$$
D_s=C_{H,P3,s}-C_{H,B1,s},\quad
\bar D=\frac1n\sum_s D_s,\quad
s_D^2=\frac1{n-1}\sum_s(D_s-\bar D)^2
$$
$$
CI_{95\%}=\bar D\pm t_{0.975,n-1}s_D/\sqrt n
$$

n은 독립적인 시드 짝 수. 신뢰구간은 짝 차이의 t 근사에 기반한 제안 분석이며 큰 비대칭·heavy tail일 경우 시드 짝 단위 bootstrap 및 개별 결과도 표시한다. OTIF 차이는 비율 또는 퍼센트포인트로 명확히 구별한다. 상대 비용차이 (C_P−C_B)/C_B는 C_B>0인 짝에만 계산. 본 연구의 가설은 비용 절감과 정시율 비열등을 모두 만족한다는 것이다. 수학적으로 짝 차이의 통계량을 사용하며 연구 실적 수치는 아니다.

**권장 초기 판정 계약(사용자 승인 전 제안값):** P3 대 B1과 P1, P2의 비교에서 사전 지정한 주 비교(P3 대 B1)는 Leipzig 검증 및 Škoda held-out 모두에서 평균 상대 보정비용 차이 95% CI 상한 <0, 정시율 차이의 95% CI 하한 ≥−0.5%p, 새로운 법규 위반 0, 기준 대비 새로운 차단된 작지 0을 요구한다. 기존 프로젝트 판정 계약에 이미 다른 허용한계가 있으면 그 계약을 우선하고 수치는 시험 전 고정한다. 0.5%p는 문헌 추천치가 아닌 연구 설계 제안이다. 부차 비교는 메커니즘 설명용이며 별도 채택 주장을 할 경우 다중 비교를 사전 통제한다.

무효/미채택 구분:
1. 미래 정보 누출, 단위시험 실패, 이중 예약, 법규 위반, 미확정 수요를 실물로 생성, 예약 상태에 따른 비용 누락 → 구현 무효.
2. Held-out에서 비용의 95% CI 하한이 0 초과하거나 OTIF 차이 상한이 비열등 한계 미만 → 제안 정책이 개선한다는 가설 반증.
3. CI가 0을 포함하거나 OTIF 하한이 비열등 기준을 충족하지 못하지만 반대 효과도 확정되지 않음 → 증거 부족, 채택 보류. 반증과 구별.
4. 원래 완료시 비용에서는 개선되나 종료 보정 장부에서 반대 → 장부 편향 의심, 정책 채택 금지 후 원인 분석.
5. 확정 예약이 예측 예약에 밀려 신규 재료부족·차단이 증가하거나, P1/P2보다 P3 성능 열화가 일관됨 → 복잡한 예측 예약 모형의 추가 가치 없음. 승인된 확정 운송 보호 규칙을 재검토.
6. Forecast error가 실측으로 확인된 operating envelope에서 성능을 잃음 → 해당 범위 외에서는 적용 금지. 현재 실측 envelope not found이므로 합성 민감도 밖의 일반화는 주장하지 않는다.
7. 희소성이 없는 조건에서 P3 개선이 없더라도 모형 자체의 오류로 보지 않는다. 예약의 기대가치가 없는 조건을 별도 결과로 남긴다.

시험을 실행하기 전 판정 계약, 시드, 자원 설정, 비교 지표를 잠근다. 실패한 held-out 결과를 본 뒤 파라미터를 조정하면 해당 판은 훈련에 편입된 것이므로 새 held-out을 지정한다.

## 7. 확립된 것, 관행, 검증되지 않은 것

**확립(규격)**: DELFOR 내 확정·예측·제조/자재 승인 상태가 구분된다. DELJIT는 세부 호출을 보완한다. 운송 예약/주문과 운송사 확인, 실제 출하는 별개의 정보 이벤트다. GS1은 예상 화물 공간의 사전 예약도 명시한다. 출처: https://service.unece.org/trade/untdid/d24a/trmd/delfor_c.htm ; https://service.unece.org/trade/untdid/d18a/trmd/deljit_c.htm ; https://ref.gs1.org/standards/logistics-interoperability/1.1.1/ ; https://www.odette.org/process/delivery

**사례로 확인**: BMW FCA/EXW 픽업 전날 정오 통지 및 적재단위 자료, VW 픽업 전일 운송 주문, HARMAN 및 OPmobility의 운송시간 연동 확정구간. 이 정보는 firm과 booking horizon이 별도이며 계약·운송형태에 따라 달라진다는 근거이다. 출처: https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/other_edi_messages/vda_4933___standardisierte_transportavisierung__de_/Volkswagen_VDA_4933_t1_en.pdf ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://www.opmobility.com/wp-content/uploads/2024/07/lsm-scm-420-supplier-logistics-manual-20240521.pdf

**관행/예시**: 장기 6–12개월 전망, 단기 1주 미만 예약, 가까워질수록 상세한 수량·시각. 기간의 보편적 강제 규격으로 간주하지 않는다. 출처: https://www.odette.org/process/ordering ; https://edi-ecom-xml.gs1.org/functional-user-guide/3_6/TCB.pdf ; https://www.publikationen.gs1-germany.de/Complete/gs1_xml_3.6/profiles_go/transportcapacityrequirements/BMS_Transport_Capacity_Requirements_r3p6p0_r1.pdf

**검증 전 제안/조건 의존**: 확정량만 예약할지, 예측까지 예약할지, 어떤 분위수와 컷오프를 사용할지, 예약이 생산 정지와 지각을 얼마나 줄일지. 최적 용량 비율은 비용·불확실성 및 가용능력 제약에 의존한다. 근거 방법론: https://doi.org/10.1016/j.ejor.2023.09.003 ; https://doi.org/10.1287/trsc.2025.0189

**not found**: 대상 공장별 구체적 운영 수치 및 공개 실거래 원장. 본 보고서는 구현 및 검증계획을 제공했으나 실제 시뮬레이터 실험을 수행하지 않았고 적용 성과를 입증하지 않았다. 보고서의 시간 구간·시드·비열등 한계 등은 사전 검증을 위한 연구자 제안이다.

## 8. 최종 권고 → 직접 근거

| 우리 사례에 대한 권고 | 지원 원문 URL |
|---|---|
| DELFOR의 확정·예측·자재/제조 승인 상태 및 버전을 분리 | https://service.unece.org/trade/untdid/d24a/trmd/delfor_c.htm ; https://service.unece.org/trade/untdid/d01c/tred/tred4017.htm |
| DELJIT 및 VDA 호출을 기존 계획의 구체화로 처리하고 수량 이중계상을 막음 | https://service.unece.org/trade/untdid/d18a/trmd/deljit_c.htm ; https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%204901%20DE%20-%20Datenaustausch%20in%20der%20Automobilindustrie%20-%20V1.0%20-%202019-12.pdf |
| 적재단위 수·총중량·치수·적층 조건 및 픽업/도착 창으로 운송 요청을 생성 | https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| 예측 능력계획·예약 요청·확인·실제 출하를 별도 객체로 관리 | https://ref.gs1.org/standards/logistics-interoperability/1.1.1/ ; https://edi-ecom-xml.gs1.org/functional-user-guide/3_6/TCB.pdf ; https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf |
| firm 및 booking 기간은 노선·Incoterm·마감 달력별 조정, 전역 고정 금지 | https://www.opmobility.com/wp-content/uploads/2024/07/lsm-scm-420-supplier-logistics-manual-20240521.pdf ; https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf |
| 수요와 운송능력 손실의 불확실성을 2단계 계획으로 평가 | https://doi.org/10.1016/j.ejor.2023.09.003 ; https://doi.org/10.1287/trsc.2025.0189 |
| 적재율·도크·재고·회수용기 및 시간창을 함께 제약으로 관리 | https://doi.org/10.1016/j.tre.2022.102734 ; https://developers.google.com/optimization/routing/cvrp ; https://developers.google.com/optimization/routing/vrptw |
| 예측·실행의 시간 분리, 합성 fixture, paired hold-out 및 종료 지각비 보정 | 위 GS1/VDA와 확률계획 연구의 구조를 토대로 한 TAKT 자체 검증 제안. 지각비 보정과 판정한계의 직접 산업 표준 근거는 not found; 내부 장부 정의 및 §6 수학적 도출. https://ref.gs1.org/standards/logistics-interoperability/1.1.1/ ; https://doi.org/10.1287/trsc.2025.0189 |
