# 그록 탐색 — 운송 용량이 모자랄 때 자동차 OEM 이 실제로 무엇을 먼저 옮기나 (2026-11-28 17:27)

- 쓰임: 웹 GPT 에 보낼 질문(Q125 – Q132)을 뽑는 데 썼다. 그록이 찾은 것 그대로다(검수 안 함).
- 질의: Scouting task, be quick (about one search per item, do not open PDFs). How do automotive OEMs and their logistics providers ACTUALLY decide which inbound truck or shipment to move first when transport capacity is short and several parts must arrive together for assembly? List 8 concrete industry practices or named systems with a source URL each (examples to check: VDA 4905/4915/4916 call-offs and JIS call-off, VDA 5010 or other VDA logistics recommendations, critical-parts or shortage lists and "line-stop risk" ranking, premium/expedited freight decision rules and their cost, yard and dock man

---

자동차 OEM이 운송 용량이 부족할 때 입고 순서를 정하는 실제 관행을 항목별로 확인하겠습니다. 각 항목은 검색 한 번과 열린 페이지만 근거로 쓰겠습니다.1차 검색에서 표준 번호와 시스템 이름은 보였습니다. 우선순위 결정에 실제로 쓰이는지만 페이지를 열어 확인하겠습니다.운송 용량이 부족할 때 어느 입고 트럭을 먼저 보낼지의 공개된 점수식은 찾지 못했습니다. 확인된 것은 수요를 알리는 메시지, 재고 한도, 특송 승인, 야드 순서 입력값입니다.

1. **VDA 4905 / 4915 / 4916 콜오프 연쇄 (후속 4984 / 4985 / 4986).** OEM이 공급자에 장기 납입계획(4905, 현행 EDIFACT 4984 DELFOR), 일자별 수량인 파인 콜오프(4915, JIT, 현행 4985 DELJIT), 라인 사용 시점·순서(4916 JIS, 1991년 플랫파일, 후속 4986)를 보냅니다. 용량이 부족할 때의 트럭 선택 규칙은 이 페이지에 없습니다.  
   출처: SEEBURGER, ECOM(목록 기준 2024년 8월).  
   연구 질문: 4916/4986의 사용 시각이 같은 차량에 묶인 여러 부품 중 하나라도 늦을 때, 시뮬레이션은 그 차량 전체를 한 슬롯으로 잠글 것인가, 부품 단위로 쪼갤 것인가.

2. **Odette 일정 메시지: DELFOR/DELJIT, CALDEL, SYNCRO, KANBAN.** 양산 부품은 기본계약 후, 당장의 확정 지시와 보통 6–12개월 예측을 EDI로 따로 보냅니다. JIT·JIS는 Call-Off, Kanban, Synchro로 보완합니다. 공개 명칭은 Joint DELJIT(JM02, 2025), CALDEL(OM04), SYNCRO(OM05), KANBAN(OM06)입니다. 부족 용량에서의 우선순위 필드는 이 페이지에 없습니다.  
   출처: Odette Ordering.  
   연구 질문: 확정 구간과 예측 구간이 한 메시지에 같이 있을 때, 용량 부족 시뮬레이션은 확정 수량만 차량에 태울 것인가.

3. **서플라이어 파크와 안전재고 창.** 중국 주요 OEM 한 곳의 동료심사 사례에서, 인접 공급자 단지에서 라인 옆 버퍼로 포장 단위 배송을 합니다. 버퍼는 하한(안전재고)과 상한(용량)을 갖고, 릴리스 지점의 실제 생산 순서로 소비 시각이 정해지며, 제조사는 2시간마다 배송을 다시 짭니다. 현행 그리디는 한 배송에 부품 종류를 하나만 싣습니다. 그리디의 세부 단계는 유료 본문(3.2절)이라 확인하지 못했습니다.  
   출처: Wang & Chen, *Computers & Operations Research* 101 (2019). Umbrex 설명은 시트·콕핏·범퍼처럼 순서에 민감한 모듈을 공장 옆에 두고, 공동 일정·납품 창·프리미엄 비용 부담·에스컬레이션을 둔다고 합니다. OEM 매뉴얼은 아닙니다.  
   연구 질문: 안전재고까지 남은 시간이 짧은 부품과, 같은 차량 BOM이라 같이 와야 하는 부품이 서로 다른 트럭을 요구할 때 어느 제약을 먼저 만족시킬 것인가.

4. **프리미엄 프레이트 승인(PFA)과 AETC.** Infor Supplier Exchange는 특송을 승인 번호로 엽니다. 상태 흐름은 Open, Published, 공급자 출하와 ASN, 실제 운임 입력, Closed입니다. 화면 필드는 AETC 번호(계약 운임을 넘는 비용의 허가), 필요 일시, 초과 비용 부담 회사, 예상 비용, 실제 비용, 사유 코드, 승인자, 도크입니다. 라인 정지 비용과 비교하는 금액 임계는 이 문서에 없습니다.  
   출처: Infor Supplier Exchange 도움말 두 페이지.  
   연구 질문: AETC가 없을 때 시뮬레이션은 그 부품을 일반 트럭 대기열에 남길 것인가, 아니면 승인이 날 때까지 출하 자체를 막을 것인가.

5. **INFORM SYNCROSUPPLY 야드 순서.** 타임 슬롯, 도착 시각, 램프 사용, 인원, 개별 화물의 우선순위를 입력으로 배송·트레일러 이동 순서를 계산하고, 상황이 바뀌면 계획을 다시 짭니다. 하역을 트럭 도착 시각과 분리합니다. 독일 OEM 요구로 만들어졌고 유럽 OEM 사업장에서 쓰인다는 것은 공급사 주장입니다. 우선순위의 가중치 식은 공개되어 있지 않습니다.  
   출처: INFORM 보도자료(2025-09-04).  
   연구 질문: 슬롯을 지켰지만 라인 커버가 긴 화물과, 슬롯을 어겼지만 커버가 짧은 화물 중 도크를 누가 먼저 받는가.

6. **4PL 컨트롤 타워.** CEVA는 운송사 위에서 주문부터 인도까지를 한 컨트롤 타워로 보고, 이탈을 찾아 관계자에게 수정 조치를 조율하며, 자동차 상품은 JIT/JIS 실행을 범위에 넣습니다. 어느 선적을 먼저 움직일지의 규칙은 이 페이지에 없습니다. 자동차 OEM 사례 본문은 열지 않았습니다.  
   출처: CEVA 4PL Solutions.  
   연구 질문: 타워가 보는 예외 중 생산 연속성 예외와 운임 예외가 동시에 뜨면, 시뮬레이션은 어느 예외에 차량을 먼저 배정할 것인가.

7. **AIAG/Odette MMOG/LE.** 2004년 도입된 공급망 자체평가입니다. OEM과 1·2차 공급자의 능력(최신판 안내에는 용량 계획, 위기 관리가 포함)을 봅니다. AIAG는 적용 후 재고 최대 60% 감소, 프리미엄 운임 85% 감소, 라인 정지 감소를 공급자 보고로 적습니다. 실시간 트럭 순위 알고리즘은 아닙니다.  
   출처: AIAG MMOG/LE.  
   연구 질문: MMOG/LE 용량 계획 점수와 실제 입고 우선순위 사이에 쓸 수 있는 대응 규칙이 있는지, 평가 문항 단위로 확인해야 합니다.

8. **Reichweite(커버 기간).** 독일어권 물류 지표로, 재고를 평균 수요로 나눈 값이며 입고 없이 수요를 얼마나 버티는지입니다. 하위 개념으로 보충 커버, 재고 커버, 안전재고 커버가 있습니다. 자동차 OEM이 이 값으로 입고 트럭 순서를 정한다는 문서는 찾지 못했습니다. SAP 도움말 페이지는 열리지 않았습니다.  
   출처: 독일어 위키백과 「Reichweite (Logistik)」.  
   연구 질문: 커버가 가장 짧은 부품을 항상 먼저 싣는 규칙이, 같이 와야 조립되는 세트 중 나머지를 늦출 때 라인 정지를 줄이는지 늘리는지.

**확인하지 못한 것.** VDA 5010 본문(Intertek 페이지가 열리지 않음). 공개된 line-stop risk 점수식과 critical-parts 리스트의 트럭 배정 규칙. milk-run 시각표가 용량 부족 때 순서를 바꾸는 규칙(해당 설명 페이지 접속 실패). 프리미엄 운임이 라인 정지 비용의 몇 배일 때 승인하는지의 업계 공통 수치.

출처:
What Is a VDA 4916 Message? | SEEBURGER https://www.seeburger.com/resources/good-to-know/edi-vda-4916-message
VDA EDI Messages: 4905, 4913, 4984, 4987 and More | ECOM https://www.ecom-specialist.com/resources/vda/
Ordering | Odette https://www.odette.org/process/ordering
Packed parts delivery problem of automotive inbound logistics with a supplier park | Computers & Operations Research https://www.sciencedirect.com/science/article/abs/pii/S0305054818302430
What is supplier park strategy? | Umbrex https://umbrex.com/resources/umbrex-explainers/automotive-mobility-explainers/supplier-park-strategy/
Premium freight | Infor Supplier Exchange https://docs.infor.com/se/2026.10/en-us/se/secuhelp/premiumfreightoverview.html
Creating the Premium Freight Authorization | Infor Supplier Exchange https://docs.infor.com/se/2026.10/en-us/se/secuhelp/ulw1576147446025.html
An automotive manufacturer in North America relies on INFORM’s Yard Management Software | INFORM https://www.inform-software.com/en/news/syncrosupply/SYNCROSUPPLY-at-automotive-manufacturer-in-North-America
CEVA 4PL Solutions | CEVA Logistics https://www.cevalogistics.com/en/what-we-do/ceva-4pl-solutions
MMOG/LE | AIAG https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/(mmog-le)-global-materials-management-operations-guideline
Reichweite (Logistik) | Wikipedia https://de.wikipedia.org/wiki/Reichweite_(Logistik)