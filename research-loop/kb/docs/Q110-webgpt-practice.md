---
id: Q110-webgpt-practice
question_id: Q110
domain: logistics
source: webgpt-practice
title: 트럭 시간 · 단계별 재고의 쌍대가격(유량 LP)으로 배차 점수 만들기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q110 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q110 — 현장 실무 · 표준 · 벤더: 트럭시간과 다단계 재고의 그림자가격을 운영 의사결정으로 연결하는 방법

조사일: 2026-11-29  
대상: TAKT 자동차 인바운드 물류 시뮬레이션  
조사 성격: 업계 표준·실행 인터페이스·계획 솔버 문서·운영 사례에 대한 독립 보완 조사와 재현 실험 설계. 실제 TAKT 실행 결과는 포함하지 않는다.

## 0. 결론 및 기존 조사와의 차이

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q110/webgpt.md 를 GitHub 플러그인으로 읽고 출처 목록과 조사 범위를 확인했다. 기존 보고서는 Powell 계열의 차량 가치함수, ATO(assemble-to-order) 재고 이론, bid-price, LP 정준형, IRP 벤치마크, 연속 LP 및 반사실 검증을 포괄한다. 이 보고서는 해당 이론을 다시 해설하기보다, **그림자가격을 실제로 어디에 표시하고 누가 어떤 운영 대안을 선택할 때 사용하는가**를 중심으로 새 근거를 수집한다.

**판정: 그림자가격을 운임 또는 재고 평가액으로 바로 적용하기보다는, 유한용량 공급계획의 병목 진단 및 합법적인 추가 용량 구매·납품 계획 변경 후보의 선별에 우선 사용하라. 차량 위치·시각·적재·도크와 모든 BOM 필수 부품의 동시 가용성은 실행 단계에서 다시 검증한다.**

| 근거의 종류 | 확인한 내용 | 판정 |
|---|---|---|
| 자동차 업계 권고 | 납품 요청·출하 통지·수령 확인·재고 보고와 납품 정확도를 구분 | 확립된 업계 인터페이스, 가격 공식은 아님. https://www.odette.org/process/delivery ; https://www.odette.org/resources/digital-messaging |
| ERP/APS | SAP IBP는 운송·생산·조달·미납·지각·재고 관련 비용과 유한 자원을 사용하고 계획 동결 및 결과 설명을 지원 | 벤더 문서로 확인. https://learning.sap.com/courses/mastering-sap-ibp-for-response-and-supply-order-based-planning/overview-of-order-based-supply-optimizer_f58c618f-93a8-4bed-98ef-e6a80d894334 ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/26775be7e03540af88ab8830a108c744.html |
| 산업 적용에 가까운 직접 사례 | J.B. Hunt 실운영 데이터의 트럭 경로 문제에서 연속 master LP의 쌍대값을 경로 생성에 사용 | 실제 데이터 기반 프로토타입, 생산 운영 상시 배포 및 자동차 재고 통합 사례는 아님. Li, Miao & Wang (2018), Pesquisa Operacional 38(2), 173–193, https://doi.org/10.1590/0101-7438.2018.038.02.0173 |
| 자동차 인바운드 현장 | 4flow의 ERP call-off 기반 조기 출하·혼재·운송 통합과 Magna의 운송관리 도입 | 벤더 자체 사례 보고, 내부 그림자가격 계산은 미공개. https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl ; https://www.4flow.com/success-stories/magna |
| 실제 돈으로 표시되는 단가 | CNR의 거리·서비스시간·차량일수 기준 비용식, ATRI 운송원가 조사 | 직접 운송비 보정 근거이며 쌍대가격이 아님. https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf ; https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ |
| 자동차 조립 네트워크에서 운영 중인 시간대별 truck-hour dual 및 단계별 SKU dual의 공개 실측 범위 | not found | 수치 이식 금지. 직접 계측과 반사실 평가 필요 |

### 0.1 증거 등급 및 조사 한계

- [표준/권고] 표준 발행기관이 공개한 범위 또는 원문에서 직접 확인. 법규와 업계 권고는 구분한다.
- [벤더 문서] 제품이 제공한다고 문서화한 기능. 해당 고객이 반드시 사용하거나 최적성이 실증되었다는 뜻이 아니다.
- [산업 사례] OEM 자료, 업계 인터뷰, 운송협회 조사, 산업 데이터 기반 논문의 보고 결과. 벤더 자체 사례는 독립적인 인과 실험과 구별한다.
- [도출] 주어진 수학 정의에서 유도한 식.
- [제안] TAKT 구현 및 검증 계획. 실측이나 업계 평균으로 오인하면 안 된다.
- [미확인] 요청된 공개 근거를 이번 조사에서 찾지 못했음: not found.

검색은 자동차 JIT/JIS EDI, AIAG/Odette MMOG/LE, VDA delivery instructions, 공급계획 optimizer cost rules, SAP freeze horizon 및 explanation, Oracle material/resource constraints, CPLEX RHS sensitivity, truck routing column generation, 자동차 인바운드 TMS 사례, CNR 및 ATRI 운송원가, 공개 계획 소프트웨어에 집중했다. 검색 결과의 공식 기관·벤더 원문과 공개 논문을 우선 열람했다. Odette LK03의 관련 페이지 이미지도 확인했다. SAP 일부 Help Portal 페이지는 직접 열면 본문이 비어 있어 검색에서 제공된 해당 공식 문서의 추출 텍스트를 근거로 삼았다. ATRI 일부 직접 페이지는 403, CNR·4flow·SciELO의 일부 PDF 페이지 이미지 조회는 cache miss가 발생하여 해당 PDF의 추출 텍스트를 이용했다. VDA ZIP의 세부 메시지 스키마 및 MMOG/LE 전체 유료/라이선스 평가 문항을 검토했다고 주장하지 않는다. 실무 사례에 한정한 목적 지향 조사이며 전수 조사 또는 체계적 메타 분석이 아니다.

## 1. (a) 실제 현장의 의사결정과 정보 경계

### 1.1 가격을 발행할 의사결정 단위

[과제 조건] 공급사, 부품공장, 조립공장 및 트럭의 다단계 네트워크에서 30초 단위로 약 8.6일간 이산사건을 실행한다. 배치 개시에는 모든 필수 부품이 있어야 한다. 비용은 재료 부족 정지, 작지 종료 시 지각, 운송 직접비 및 재고 보유비를 포함한다. 정시율은 실험창 안에 납기가 있는 작지의 납기 내 완료 비율이다. BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, 현대 Asan, BMW Spartanburg를 모사한 판이라는 점은 사용자 제공 조건이지 실제 공장 운영 자료의 일치가 검증된 것은 아니다.

[제안] 그림자가격을 다음 세 수준으로 나눈다. 현장의 구매·생산·운송 계획과 실행 확정이 구별되는 근거는 SAP의 order-based planning 및 freeze horizon 문서다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/a0d30fa3b23945bc9e6955abb8861c6a.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/26775be7e03540af88ab8830a108c744.html

| 수준 | 결정 | 사람이 읽을 출력 | 단위 |
|---|---|---|---|
| 네트워크·구매 계획 | 운송 서비스 추가 계약, 근무조·도크 추가, 안전재고 위치 변경 | 추가 가능한 실제 서비스 패키지의 순편익 및 민감도 구간 | CU/패키지, CU/truck-hour, CU/dock-hour |
| 자재 계획 | call-off 조기화, 공급원 변경, 단계별 재고 배분 | 어느 공장·품목·시각의 추가 가용량이 필요한지 | CU/개, CU/포장단위 |
| 배차 실행 | 투어 선택, 혼재, 빈 차 이동, 허용된 우회, 대기/출발 | 실행 가능 후보의 절감 추정, 도크/트럭 점유, ETA, 대체 후보 | CU/투어, 시간, 수량 |

CU는 통화가 정해지지 않은 시뮬레이션 비용단위다. 각 수준은 동일 시간당 숫자 하나로 환원하지 않는다. 예를 들어 차량 한 대의 재배치, 운전자가 있는 한 시간의 추가 서비스, 도크 한 시간의 추가 가동은 서로 다른 개입이다.

### 1.2 업계에서 실제로 교환하는 정보: VDA와 Odette

[표준/권고] VDA 4984 v3.0(2022-03-30)은 고객에서 공급사 및 공급사에서 상류 공급사로 납품 일정 자료를 EDIFACT로 전달하는 권고다. VDA 4985 v3.1(2023-04-18)은 JIT 납품 지시 전송을 다룬다. 두 표준의 공개 페이지에서 확인한 것은 메시지 전송 목적과 버전이지 세부 필드의 전수 검토나 그림자가격 사용 의무가 아니다. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04

[표준/권고] Odette의 디지털 메시지 목록에는 call-off·동기화 납품·KANBAN, 출하 및 수령 통지, 재고 및 운송 상태 보고가 있다. 2026년 2월 공개된 목록에서 JM03(Despatch Advice), JM05(Receiving Advice), JM08(Inventory Report)는 version 2025, OM41(Transport Status Report)은 v2.2로 표시된다. 표준 자료 다운로드는 다수 항목에서 로그인 또는 무료 회원등록을 요구한다. https://www.odette.org/resources/digital-messaging ; https://www.odette.org/resources/technologies

| 현장 신호 | 표준/문서 | TAKT 의사결정 시점에 매핑할 정보 [제안] |
|---|---|---|
| 수요 일정 | VDA 4984, DELFOR 계열 | 발행 시각, 적용 버전, 품목/납품 장소, 요청 수량·기간 |
| 단기 납품 지시 | VDA 4985, Odette CALDEL OM04 | 확정/변경 가능 납품 지시, 허용 납품창 |
| 순서 지정/칸반 | Odette SYNCRO OM05, KANBAN OM06 | 순서 제약, 자재 보충 신호, 작업에 필요한 묶음 |
| 출하 통지 | DESADV/ASN, JM03 | 확정 적재·출하 수량, 통지 시각, 운송 중 재고 |
| 수령 통지 | RECADV JM05 | 실제 수령 수량·시각, 차이, 가용화 상태 |
| 재고 보고 | INVRPT JM08 | 노드·품목·재고 상태 및 관측 시각 |
| 운송 상태 | IFTSTA OM41 | 위치/상태·예정 도착의 최신 관측 |
| 자원계획 | Odette LA01 Demand Capacity Planning v1.1 (2004-04) | 공급능력·요구량·유효 기간을 나누어 관리 |

위 매핑은 TAKT 내부 스키마에 대한 설계이지 EDI 필드명을 그대로 옮긴 것이 아니다. 출처: https://www.odette.org/resources/technologies ; https://www.odette.org/resources/digital-messaging ; https://www.odette.org/process/delivery ; https://www.odette.org/resources/planning-and-performance

ASN을 보았다고 목적지의 조립 가능 재고가 증가한 것으로 처리하지 않는다. 출하·예정 도착·실제 수령·라인 가용화는 다른 시점이다. Odette는 ASN이 수령 준비와 cross-dock을 지원하고 수령 차이는 RECADV로 회신할 수 있다고 명시한다. https://www.odette.org/process/delivery

[제안] 이벤트에 다음 필드를 붙인다: observed_at, effective_at, source, revision, location, item, quantity, unit, status, commitment_id. 예측치는 forecast_asof, ETA 범위, 확정 여부를 갖는다. 정책 입력은 observed_at ≤ 현재 시각인 데이터로 한정한다. 물리 엔진 내부 미래 난수는 미공개 신호다. 이미 출발한 차량, 시작된 배치, 확정 도크 예약은 원칙적으로 고정한다. 변경 가능한 약속의 범위는 별도 플래그로 관리한다.

### 1.3 MMOG/LE와 ISO: 의무화하는 것은 무엇인가?

[표준/권고] AIAG와 Odette의 MMOG/LE는 자동차 제조·공급사 물류관리 능력을 평가하고 개선하는 자체 평가 도구다. 2004년 도입 후 용량 계획, 위험관리 등 공급망 능력을 평가하며, Odette는 IATF 16949의 목표에 맞추고 있다고 설명한다. 공개 안내에서 MMOG/LE v6 다운로드 및 라이선스 선택을 제공한다. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/mmog

[표준/권고] ISO 22400-1:2014는 제조운영관리(MOM) KPI를 정의·구성·교환·활용하기 위한 산업 중립적 틀을 제공한다. ISO의 카탈로그는 2025년에 해당 판을 확인했다고 표시한다. ISO 22400-2의 개정안은 조사 시점에 개발 단계로 표시된다. 제조 KPI와 네트워크 물류 최적화의 경제적 가격을 동일 개념으로 취급하지 않는다. https://www.iso.org/standard/56847.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/75/87563.html

[미확인] ISO·IEC·SEMI·VDA·VDI·ASTM·SAE 등 발행기관 자료에서 다단계 자동차 조립 물류의 LP 그림자가격 자체 또는 CU/truck-hour·CU/part의 보편적 표준 계수를 강제하는 조항: not found. 이는 모든 유료 규격을 전수 검토하여 존재하지 않는다고 증명한 결과는 아니다. 관련성이 높은 VDA·Odette·AIAG를 중심으로 검토했으며, 반도체 전용 SEMI 규격이나 소재시험 ASTM 규격을 단지 이름 때문에 억지로 연결하지 않는다.

### 1.4 정시율은 동일 이름이라도 분모가 다르다

[표준/권고] Odette/AIAG, Key Performance Indicators for Automotive Supply Chain Management, LK03 v2.01, 2020-05, §2.1.4–2.1.5 및 Appendix A, pp.11, 21의 예시는 납품 스케줄이 지정하는 시간구간에서 해당 품목의 납품 시각과 수량이 맞고 시작 시 미납 또는 과납이 없을 때 정확한 납품으로 본다. 요청량과 실제 납품이 모두 없는 기간은 평가하지 않으며, 유효한 계약상 일정이 기준이다. 순서 식별자가 요구되면 순서도 평가에 들어갈 수 있다. 공개 PDF: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

[도출/표기] 측정 가능한 품목-기간 조합 집합을 \(E\), 목표량을 \(D_{kb}\), 실제량을 \(A_{kb}\), 해당 시간창 준수를 \(W_{kb}\in\{0,1\}\), 직전까지의 수량차를 \(B_{k,b-1}\)라 하면 단순화한 LK03 예시의 표기는 다음과 같다.

$$
B_{kb}=B_{k,b-1}+A_{kb}-D_{kb},\qquad
DA=100\frac{\sum_{(k,b)\in E}1\{A_{kb}=D_{kb},\ W_{kb}=1,\ B_{k,b-1}=0\}}{|E|}.
$$

\(D,A,B\)는 개, \(DA\)는 %, \(E\)에서 요청도 실적도 없는 기간은 제외한다. 계약상 허용오차나 JIS/VMI의 별도 규칙은 따로 적용한다. 원문의 Figure 6 예제는 두 품목의 평가 가능 7개 기간-품목 중 3개를 정확하다고 집계하여 43%(반올림)로 표시한다. 이 예시는 원문 페이지 이미지를 확인했다. VMI에서는 계약상 재고 하한·상한 준수가 중심이므로 동일한 납품 시각/수량 평가를 그대로 사용하지 않는다. 출처: 위 LK03 §2.1 및 Appendix A.

[과제 정의] 우리 작지 정시율은 다르다.

$$
OTIF_T=100\frac{\sum_{o:d_o\in[0,T]}1\{c_o\le d_o\}}{|\{o:d_o\in[0,T]\}|}.
$$

\(d_o\)는 납기 틱, \(c_o\)는 완결 틱(미결이면 무한대), 분모는 납기가 실험창 안인 동일 외생 작지 cohort이다. 빈 분모는 NA. 수량 완결이 작지 종료 조건이라는 가정이다. LK03 방식 납품 정확도와 이 정시율은 별개 KPI로 출력한다. 부품을 선출하해 트럭 적재율을 높이는 전략이 계약상 과납 또는 도착 순서 오류를 일으키지 않는지도 함께 검증할 필요가 있다.

## 2. (b) 계획 솔버의 실제 기능과 쌍대가격의 운영 방법

### 2.1 SAP IBP: 입력 비용과 출력 가격은 다른 물건

[벤더 문서] SAP IBP Order-Based Supply Optimizer는 공급모형을 MILP로 변환해 운송·조달·생산 및 재고·서비스 목표를 함께 평가하며, 자원용량·lot size·lead time 등을 고려하고 계획 작지와 pegging(수요-공급 연결) 결과를 기록한다. 계획에서 쓰는 비용은 실제 회계비용일 수도 있고 운영 목표의 상대 우선순위를 나타내는 제어 비용(control cost)일 수도 있다. https://learning.sap.com/courses/mastering-sap-ibp-for-response-and-supply-order-based-planning/overview-of-order-based-supply-optimizer_f58c618f-93a8-4bed-98ef-e6a80d894334

SAP Help의 Cost Rules(버전 2611 표기)는 입력값을 통화가 아닌 상대적인 비율을 나타내는 추상적 숫자로 설명하고 다음 단위를 지정한다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html

| 입력 항목 | SAP 문서상 단위 | TAKT 적용 [제안] |
|---|---|---|
| 재고 보유 | 개당·일당 | 실제 보유비를 같은 시간단위로 변환 |
| 안전재고 하한 위반 | 부족 1개당·일당 | 필요할 경우 제어 비용으로 별도 설정 |
| 최대재고 상한 위반 | 초과 1개당·일당 | 물리 한도는 hard constraint와 구별 |
| 운송 | 운송 1개당 및 고정 비용 | 트럭시간·거리·투어 고정비의 중복 확인 |
| 생산·조달 | 단위당 및 고정 비용 | 평가 장부에 실제로 포함된 항만 사용 |
| 지각 납품 | 늦은 1개당·일당 | 원 작지 종료형 단가와 발생형 단가를 구분 |
| 미납 | 미납 1개당 | 계획창 말단 미충족의 제어 항; 실제 장부와 별도 |

[도출] 한 틱은 1/120시간 = 1/2880일이다. 개당·일당 입력 \(h^{day}\) 및 \(\ell^{day}\)를 개당·틱당 단가로 쓰면 \(h^{tick}=h^{day}/2880\), \(\ell^{tick}=\ell^{day}/2880\). 이 식은 시간단위 변환이며 SAP 제어 단가를 TAKT의 화폐와 등치하는 것이 아니다.

[제안] 다음 세 열을 서로 다른 데이터 필드에 유지한다.

1. 실제 장부 비용 \(c_a\): 지금 후보 a에 드는 임금, 연료, 실제로 증가하는 감가상각 등.
2. 계획 제어 계수 \(p_o\): 미납 방지, 안전재고, 고객 중요도 같은 목적함수 입력.
3. LP 출력 \(\lambda\), \(\pi\): 현재 계획의 RHS를 완화할 때의 모델상 비용 절감.

그림자가격이 실제 지급액이 아니라는 점은 SAP 제어 비용 문서와 CPLEX 민감도 정의로 뒷받침된다. https://www.ibm.com/docs/en/cofz/12.9.0?topic=tutorial-performing-sensitivity-analysis ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html

### 2.2 SAP의 미충족 설명과 Oracle의 대안 공급: 자동 가격 하나보다 실제 조치가 중요하다

[벤더 문서] SAP IBP time-series optimizer의 설명 기능은 수요 미충족, 재고 목표 미달, 조정값 불충족을 대상으로 한다. 집계 용량의 어느 한도를 얼마 늘려야 충족되는지, 어떤 품목이 저장 불가인지, 또는 다른 선호 수요를 위해 재고가 사용되어 있는지 설명할 수 있다. 설명을 위해 제약을 순차적으로 끄는 내부 최적화를 여러 번 하며, 그 순서가 표시 원인에 영향을 주고 복잡한 다단계에서는 원인을 못 찾거나 시간이 부족할 수 있다고 자체 문서가 명시한다. 따라서 단일 원인 또는 single dual을 절대적 병목으로 간주하지 않는다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html

[벤더 문서] Oracle Fusion Cloud Supply Planning 26b는 constrained planning에서 구매 리드타임을 압축 불가한 제약으로 다루며, 해당 기능에선 공급사·생산 자원용량을 soft constraint로 취급할 수 있다. 대체 구성품, 공급원 또는 자원 사용과 선행 생산을 추천하고 대안이 없을 때 과부하를 허용할 수 있다. 이는 공급계획 상 예외 표시와 현실의 물리적 실행 가능성을 구분해야 함을 보여 준다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/overview-of-how-you-plan-considering-material-constraints.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/plan-considering-resource-constraints-in-a-constrained-supply.html

[벤더 문서] SAP IBP의 freeze horizon은 단기 실행 계획의 안정성을 위해 배포 및 생산 주문을 임의 수정하지 못하게 한다. 실행 시스템의 변경은 fixed for planning으로 취급할 수 있다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/26775be7e03540af88ab8830a108c744.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/a3e81090a6fe4fad9a47297f41e40584.html

[제안] TAKT에서도 계획 생성기와 실행기를 구분한다. LP가 추가 트럭시간이 필요하다고 표시해도 존재하지 않는 차량을 생성하지 않는다. 도크 초과 사용, 미확인 대체부품, 안전·법규 위반은 운영 정책에서 허용하지 않는다. 추가 계약차량 또는 예약 변경 등 실제 이용 가능한 조치를 별도 변수로 두고 가능 여부를 확인한다. 이미 진행 중인 작업을 고정한 rolling-horizon LP를 먼저 진단용으로 돌리고 그 첫 실행가능 행동만 적용한다. 계획 변경에는 출하 예약·고객 약속 등 변경 비용을 별도 계산할 수 있으나 실측 단가가 없는 경우 not found로 기록하고 실제 장부에 임의 추가하지 않는다.

### 2.3 CPLEX 민감도 범위: 가격에 유효기간과 변화량을 붙여라

[벤더 문서/확립] IBM ILOG CPLEX의 Interactive Optimizer는 RHS 민감도와 목적함수 계수·변수 bound 민감도 분석을 제공한다. RHS의 down/current/up은 다른 조건을 고정했을 때 현재 최적 basis가 유지될 수 있는 범위이며, dual price와 함께 출력한다. .NET API GetRHSSA는 LP 행의 민감도 구간을 제공한다. 출처: https://www.ibm.com/docs/en/cofz/12.9.0?topic=tutorial-performing-sensitivity-analysis ; https://www.ibm.com/docs/en/icos/22.2.0?topic=method-getrhssa-double-double-ilpmatrix

[도출] 비용 최소화 \(V(B)\)에서 자원 상한 \(B_r\)를 변화시키면 solver RHS dual을 \(y_r\)라고 할 때 비용절감 부호로 바꾼 \(\lambda_r=-y_r\)를 사용한다.

$$
V(B+\epsilon e_r)-V(B)=-\lambda_r\epsilon
$$

현재 basis와 타 입력이 동일한 RHS 유효구간 내의 변화라는 조건이다. 부호 및 대상 행은 solver 모델에서 확인한다. 한 제약씩 얻은 범위를 여러 제약 동시 변경의 보장 구간으로 간주하지 않는다. 범위를 넘거나 상태·예측·목적이 바뀌면 재계산한다. MILP의 정수행동 변화에는 연속 LP 가격을 직접 미분값으로 사용하지 않는다(이 부분의 기존 일반 조사 참고: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q110/webgpt.md).

IBM 공식 교육 예의 c1은 dual 2.75, RHS 현재 20, down -36.6667, up 무한대이며 c2는 dual 0.25, RHS 현재 30, down -140, up 100이다. **이는 교육용 LP의 숫자이며 운송업의 가격 범위가 아니다.** 출처: https://www.ibm.com/docs/en/cofz/12.9.0?topic=tutorial-performing-sensitivity-analysis

[제안] 표시 레코드에는 constraint_id, resource_type, location, bucket_start/end, capacity, slack, raw_dual, signed_value, unit, rhs_low/high(제공되는 경우), forecast_version, solution_status, objective_version, price_age, action_id를 둔다. 민감도 범위를 제공하지 않는 솔버에서는 단위가 의미 있는 작은 RHS 교란 및 실제 계약 패키지 교란으로 대체한다. solver status가 최적이 아니거나 수치 품질을 충족하지 못하면 신규 가격 발행을 보류한다. OR-Tools 공식 가이드도 수치 스케일, 허용오차, 종료상태 및 알고리즘 차이를 설명한다. https://developers.google.com/optimization/lp/lp_advanced

### 2.4 현장 데이터에 기반한 직접 쌍대값 사례: J.B. Hunt

[산업 사례, 직접 관련] Yihua Li, Qing Miao, Xiubin Bruce Wang (2018), “A Generalized Decomposition Algorithm for Real-Time Truck Routing Problems”, Pesquisa Operacional, 38(2), 173–193. DOI: https://doi.org/10.1590/0101-7438.2018.038.02.0173 ; 공개 원문: https://www.scielo.br/j/pope/a/4FHJjJKJ3xdyjyCgzTV8JrH/?format=pdf&lang=en

논문 §4–5의 master는 알려진 운송 화물의 커버를 정하고, 경로 생성 단계에서 LP 완화의 화물 커버 등식 쌍대값을 constrained shortest-path subproblem에 제공한다. 본 보고서의 요약식은 다음과 같다.

$$
\min\sum_{r\in R}c_rx_r,\quad \sum_{r\in R}a_{ir}x_r=1\quad(i\in L),\quad x_r\in\{0,1\}.
$$

\(L\)은 화물 집합, \(R\)은 생성된 운송경로 집합, \(a_{ir}\)은 경로 r이 화물 i를 커버하면 1, \(x_r\)은 경로 선택, \(c_r\)은 경로 운영비에서 운송수익을 차감한 비용이다. 연속 완화 \(0\le x_r\le1\)를 풀어 화물 커버행의 쌍대값 \(\pi_i\)를 얻는다. 새로운 경로의 기본 reduced cost는

$$
\bar c_r=c_r-\sum_{i\in L}a_{ir}\pi_i.
$$

기타 master 행이 존재하면 해당 쌍대항도 포함한다. 이 가격은 배차 가능한 경로를 찾기 위한 계산 신호이지 운전자 임금 또는 트럭시간 직접 단가가 아니다. 논문은 운전자 수 제한 등 일부 조건을 별도 방식으로 처리하고, 경로의 시간창 및 거리 등 제약을 subproblem에서 관리한다.

논문 §7의 산업 시험은 3,500명 외부 계약 운전자, 1,500명 회사 소속 운전자, 약 15,000개 화물의 프로토타입을 대상으로 당시 사내 메인프레임에서 약 20분 이내 해를 구했으며 기존 운영계획 대비 10% 초과 비용 절감을 보고한다. 같은 논문의 100개 무작위 생성 자료 시험은 10개 도시, 45개 화물 조건에서 운전자 감소 및 적재 주행비율 개선을 보고한다. 표 5의 개선율 분모/표기 차이가 있으므로 여기서는 원 수치로 읽을 때 운전자 평균 17.3→14.9, LF 65→70.9라고만 기록한다. LF는 적재 주행거리/전체 주행거리이다. 실제 운행의 사후 비용이 아니라 프로토타입 계획의 비교이며, 상시 운영 배포 및 원자료 라이선스는 not found. 근거: 위 공개 논문 §7, pp.187–191.

[제안] TAKT에는 운송 후보 생성과 점수 평가를 연결하는 방식을 이식한다. 화물 한 개별 쌍대값을 그대로 복사하지 말고 완결 조립 수요와 BOM 자재수지를 추가한다. 기존 tour bundle 생성기를 그대로 둔 채 dual/reduced-cost를 탐색 순서에만 사용하고, 실제 첫 행동은 정수 차량·실행 가능 경로 및 포장단위로 복원한다. 위 논문은 자동차 다단계 재고의 가격을 검증하지 않았고, 20분 runtime도 30초 틱 시뮬레이터의 운영 지연 예산으로 이식할 수 없다.

### 2.5 유사 산업의 직접 capacity shadow price: Amazon SCOT 연구

[산업 연구, 인접 분야] Feng Liu, Ying (Bellevue) Liu, Carson Eisenach (2025), “Deep inventory management with supply and capacity risk awareness”, Amazon Science의 ICML 2025 등록 페이지는 재고 네트워크 용량 제약에서 shadow price를 예측하는 모듈, 복수 조달 리드타임 및 실소매 데이터를 이용한 연구를 소개한다. https://www.amazon.science/publications/deep-inventory-management-with-supply-and-capacity-risk-awareness

이 사례는 기업 연구조직에서 재고 용량 그림자가격을 다룬다는 직접 근거다. 자동차 조립용 배차 시스템에서 실시간 운영에 채택됐다는 증거, truck-hour 계수, BMW/Škoda/Toyota/Hyundai에서의 성과, 해당 연구의 공개 실측 가격 분포 및 소매 원자료 접근 조건은 not found. 이번 보고서는 이 연구를 알고리즘 일반론으로 확대하지 않는다.

## 3. TAKT에 실제로 붙이는 가격표와 계산 절차

### 3.1 운영계획의 최소 LP와 실행 단계의 구분

[제안] 기존 일반 보고서의 다단계 LP를 다시 전개하지 않고, 실무 입력·운영 조치에 필요한 최소 요소만 정의한다. 모델의 뼈대는 SAP의 공급 계획 비용·유한용량 및 frePPLe의 운영별 자재 소모·생성 모델을 참고한다. https://learning.sap.com/courses/mastering-sap-ibp-for-response-and-supply-order-based-planning/overview-of-order-based-supply-optimizer_f58c618f-93a8-4bed-98ef-e6a80d894334 ; https://frepple.com/docs/current/model-reference/operations.html ; https://frepple.com/docs/current/model-reference/operation-materials.html

계획창 \(H\)에 대해 기존 투어 후보를 \(a\), 버킷을 \(b\), 노드·품목을 \(i,k\)라고 한다. \(x_a\)는 연속 완화된 투어 사용량, \(q_{ob}\)는 작지 o의 계획 완결 수량, \(I_{ikb}\)는 가용 재고, \(u_o\)는 계획창에서 미충족 수량이다. \(g_{rab}\)는 투어가 버킷 b에서 사용하는 자원 r의 시간, \(B_{rb}\)는 이용 가능 시간, \(h_{ikb}\)는 버킷당 보유 단가이다. 정지 근사 \(s_{ib}\)는 정지 상당 시간이고 \(p_{ib}\)는 CU/시간이다. \(p^{late}_{ob}\)는 계획 완결 시점의 개당 지각 비용, \(p^{end}_o\)는 개당 말단 미납 제어 비용이다.

$$
\min Z=\sum_a c_ax_a+\sum_{i,k,b}h_{ikb}I_{ikb}+
\sum_{i,b}p_{ib}s_{ib}+
\sum_{o,b}p^{late}_{ob}q_{ob}+\sum_o p^{end}_ou_o.
$$

$$
\sum_a g_{rab}x_a\le B_{rb},\qquad \sum_b q_{ob}+u_o=Q_o.
$$

\(Q_o\)는 작지 계획 대상 수량(개). 자재수지에는 초기 가용량, 이전 단계 생산의 실제 완료시각, 출하·도착·수령에 따른 입출고, 그리고 BOM 소비가 포함된다. 배치별 정수 완료와 물리적 정지 상태는 LP에서 근사할 수밖에 있으므로 \(s\), \(q\)의 근사는 반드시 실제 엔진과 검증한다. 유체 생산량의 미충족과 material-starved tick은 동일 단위가 아니다.

자원 상한은 운전시간, 트럭 점유시간, 도크시간, 저장공간 등 독립 병목별로 둔다. 자원 정의가 겹치면 각 dual을 별개의 추가 이득처럼 더하지 않는다. 예컨대 실제 차량 공급의 시공간 보존이 이미 제한을 완전히 설명한다면 같은 제한을 중복 집계한 시간 예산을 추가하여 가격이 왜곡되지 않도록 한다.

[도출] 동일 모델·동일 기준 상태에서 별도 자원 상한 완화의 국소 절감가격 \(\lambda_{rb}\) [CU/시간], 초기 또는 미래 추가 가용 재고의 가격 \(\pi_{ikb}\) [CU/개]를 정의한다.

$$
\lambda_{rb}=-\frac{\partial Z^*}{\partial B_{rb}},\qquad
\pi_{ikb}=-\frac{\partial Z^*}{\partial S_{ikb}},
$$

\(S\)는 외생적으로 추가 공급 가능한 개수의 RHS이다. 추가 공급을 선택할 수 있는 상한인지, 반드시 수령해야 하는 등식인지 구분한다. CPLEX의 RHS sensitivity 정의 참조: https://www.ibm.com/docs/en/cofz/12.9.0?topic=tutorial-performing-sensitivity-analysis

한 투어가 여러 버킷에 걸쳐 있으면 \(\sum_{r,b}g_{rab}\lambda_{rb}\)는 선택된 독립 자원 상한의 근사 기회비용이다. 이는 별도 회계비가 아니다. 가용 차량이 도착지에서 미래의 다른 일을 할 수 있다면 그 차량의 위치·시간 상태 변화도 보존해야 한다.

### 3.2 실무적으로 구매 가능한 용량의 가격: 패키지 민감도

[제안] 다음 운영 대안만 별도 가격화한다: 합법적인 한 시간 서비스 연장, 계약차량 1대의 정의된 근무창, 도크 추가 근무, 수량이 확정된 선출하, 승인된 긴급운송, 또는 승인된 보충 재고 1포장. 각 대안 j가 여러 자원/시간의 RHS를 변화시키는 벡터를 \(M_j\), 실제 계약 또는 증가 비용을 \(K_j\) [CU/패키지]라고 둔다.

$$
G^{LP}_j=Z^*(b)-Z^*(b+M_j),\qquad
N_j=G^{LP}_j-K_j.
$$

여기서 \(b\)는 통합 RHS 벡터이며 \(K_j\)가 이미 LP의 증가 직접비에 포함되어 있으면 다시 빼지 않는다. 작은 변화에서는 해당 행의 signed dual 벡터 \(v\)로 \(G^{lin}_j=v^\top M_j\)를 얻을 수 있다. 실제 계약 단위가 크거나 복수 자원이 변하거나 민감도 구간을 벗어나면 위 재최적화 결과를 사용한다.

예를 들어 운전자가 다른 위치에서 시작하는 추가 계약 트럭의 1근무창은 여러 시간구간의 위치별 차량공급, 운전시간, 주차·도크 사용에 영향을 준다. 단순 평균 truck-hour 값을 곱하기보다 패키지 자체를 평가한다. 현장 근거는 SAP의 운송용량 증설 비용을 고려하는 공급계획 및 결과 설명 기능, CPLEX RHS 범위 문서다. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/cd9e0c364e1e41e19ea633db7862222e/813ec95360267614e10000000a174cb4.html?q=MASSD&version=7.0.3 ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html ; https://www.ibm.com/docs/en/cofz/12.9.0?topic=tutorial-performing-sensitivity-analysis

### 3.3 상보 부품: SKU 가치가 아니라 조립 가능한 묶음을 같이 표시

[벤더 문서] frePPLe의 operation materials는 한 공정이 여러 부품을 시작시 소비하고 다른 품목을 종료시 생성하는 것을 기록한다. 예제에서는 A 2개, B 1개를 소비해 C 3개를 만든다. operation resources는 시간 또는 수량 단위의 자원 사용을 기록한다. https://frepple.com/docs/current/model-reference/operation-materials.html ; https://frepple.com/docs/current/model-reference/operation-resources.html

[도출] 배치당 필수 부품량을 \(a_{ik}>0\) [개/배치], 즉시 사용 가능한 재고를 \(I_{ik}\) [개]라 하면 단일 제품에 대해 재고만으로 시작 가능한 배치 상한은

$$
K_i=\min_{k:a_{ik}>0}\left\lfloor I_{ik}/a_{ik}\right\rfloor.
$$

설비가 사용 중이거나 수요가 없으면 실제 시작은 더 적다. 공용 부품을 여러 작지가 경쟁하거나 품목 변형·순서 제약이 있으면 단일 제품식의 배치 수를 합해서는 안 된다.

[합성 검증 예, 산업 수치 아님] A와 B 각각 1개로 한 배치를 생산하며 배치 미완결 비용이 100 CU, 재고가 모두 0인 상황을 가정한다. \(Z(A,B)=100[1-\min(1,A,B)]\)이다. A만 하나 추가하거나 B만 하나 추가하면 실제 개선은 0이지만 둘을 함께 추가하면 100 CU 개선이다. 국소 dual이 한 부품에만 배정되거나 양분될 수 있어 개별 가격만으로 배송을 삭제하면 안 된다.

[제안] 가격 표시 카드에 다음을 같이 출력한다: 실제 부족 BOM 벡터, 현재 조립 가능 배치, 확정 도착 후 조립 가능 배치, 추가 공급 후보의 공장·품목·도착 시각, 재고가격, 물량 범위, 공동 묶음 강제 후 do/hold 비용차, 대체 운송과 조달 비용. 상류 공급의 가치가 조립 완료에 연결되는 근거는 다단계 수지와 pegging이다. 실제 물리 lot 추적을 하지 않는 모형에서 pegging은 수량 배분 설명이며 실물 lot 추적이라는 주장을 하지 않는다. SAP 문서: https://learning.sap.com/courses/mastering-sap-ibp-for-response-and-supply-order-based-planning/overview-of-order-based-supply-optimizer_f58c618f-93a8-4bed-98ef-e6a80d894334

### 3.4 법적 근무시간·도크 점유·대기시간을 분리

[법규] 미국 FMCSA의 property-carrying driver 기본 HOS 요약은 연속 10시간 휴식 후 최대 11시간 운전, 출근 후 14시간 창 내 운전, 연속 8시간 누적 운전 이후 적어도 30분 비운전 중단 등을 명시한다. 예외와 상세 조건은 원문을 확인해야 한다. https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations

[법규] 유럽 도로 운송에는 Regulation (EC) No 561/2006의 적용 범위·운전·휴식 제한을 준수해야 한다. 기존 조사에서 다룬 법규 원문은 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ 이며, 여기서는 같은 자료를 반복 요약하지 않는다.

[제안] Spartanburg 판과 유럽 판에 같은 운전 제약을 적용하지 말고 지역별 실제 계약과 법규 프로필을 사용한다. 일본·한국의 정확한 근무창 및 해당 차종·운송 계약에 따른 예외 조항은 이 보고서에서 not found. 법규 프로필 확인 전에는 특정 지역 현실을 재현한다는 주장을 하지 않는다. 운전, 상하차, 도크 대기, 비운전 근무, 휴식, 차량 점유, 운전자 가용성을 별도 시계로 계측한다. 트레일러를 야드에 두고 트랙터가 출발할 수 있으면 차량과 트레일러 재고도 분리한다. 그림자가격은 법정 휴식을 생략할 수 있는 권리가 아니다.

## 4. (c) 실제 수치와 이식 조건

### 4.1 운송원가의 공개 계수: CNR와 ATRI

[산업 보고] Comité National Routier(CNR), Enquête longue distance 2025, 2026-06, 프랑스 영업용 장거리 트랙터-트레일러의 운송비용 조사. 2025년 12월 경제조건을 반영한 세 항 원가식은 거리·서비스시간·차량 할당일수를 각각 곱해 합한다. https://www.cnr.fr/espace-standard/2?base_route_name=cnr-espace-standard.indicateur.view&overridden_route_name=cnr-espace-standard.indicateur.view&page_manager_page=espace_standard&page_manager_page_variant=variant_id_9d0535df9ba528b3&page_manager_page_variant_weight=-10 ; 보고서 https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf

$$
C=CK\cdot d+CC\cdot h+ C_J\cdot j+\text{별도비용}.
$$

\(d\)는 적재·빈 이동을 포함한 총 km, \(h\)는 운전 및 기타 서비스시간(h), \(j\)는 차량 할당일수(day). \(CK\)는 €/km, \(CC\)는 €/서비스시간, \(C_J\)는 €/차량일이다. 통행료가 거리 단가에 포함되면 별도비용에 다시 넣지 않는다.

| CNR 2025-12 기준 항목 | 수치 | 의미 |
|---|---:|---|
| 거리비, 통행료 포함 | 0.572 €/km | 직접 운송 원가의 일부 |
| 거리비, 통행료 제외(보고서 예) | 0.474 €/km | 실제 통행료 별도 |
| 서비스시간비 | 28.23 €/h | 전체 차량시간 그림자가격이 아님 |
| 일수비 | 216.07 €/day | 차량 및 구조 비용 |
| 연간 원가 | 170,802 €/year | 해당 운행 프로필 |
| 연간 거리 | 106,080 km/year | 해당 조사 기준 |
| 연간 원가/거리 | 1.6101 €/km | 평균 분모, 한계가격 아님 |

출처: CNR 위 두 자료, 특히 보고서 pp.29, 39 및 공식 세 항 계산기. 아래 두 사례는 p.39의 원가 계산 예제이며 실제 공장 배차 관측치가 아니다.

| 같은 300 km 운송거리 | 유리한 조건 | 불리한 조건 |
|---|---:|---:|
| 빈 주행 포함 거리 | 350 km | 360 km |
| 서비스시간 | 7.70 h | 10.20 h |
| 차량 할당 | 0.77 day | 1.00 day |
| 통행료 | 12 € | 12 € |
| 원가 | 561.64 € | 686.66 € |
| 원가/총 주행거리 | 1.605 €/km | 1.907 €/km |

출처: https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf (p.39, 사례 1a/1b). PDF 페이지 이미지 조회 실패로 추출된 표 텍스트를 사용했다. 거리 단가만으로 대기·차량 점유에 따른 차이를 설명할 수 없다는 계산 예다.

[산업 보고] ATRI, Analysis of the Operational Costs of Trucking: 2026 Update, 2026-07-15, 2025년 미국 운송사 비용의 집계 결과는 전체 $2.336/mile, 연료 제외 $1.854/mile이다. 이는 미국 영업용 트랙터-트레일러 비용 조사로, 원자료는 비식별 집계만 공개하며 개별 응답은 비공개라고 수집 안내에서 설명한다. https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ ; https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ ; https://truckingresearch.org/2026/02/ops-costs-data-collection/

[산업 보고] ATRI의 2024-09-10 detention 보고 발표는 2023년 응답자의 정차 중 39.3%에서 2시간 초과 detention을 보고하고, 운송 부문에 따라 운전자당 연 117–209시간의 detention을 추정했다. 미국 영업용 화물 운송 맥락의 조사치이며 자동차 공장 도크시간 평균이 아니다. https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/

[제안] CNR 및 ATRI는 직접 비용 항과 단위 검토에만 쓴다. 프랑스 비용을 독일·체코·일본·한국·미국 공장에 일괄 입력하지 않는다. 임금계약·연료·차종·서비스시간의 정의·조사 연도·환율·거리와 평균 가동일수가 동일하지 않으면 직접 이식하지 않는다. 특히 시간당 기회비용과 직접 서비스시간비를 비교할 때 통화, 추가 가능한 자원, 현재 지급 여부를 동일하게 맞춘다. TAKT의 CU→실화폐 환산은 not found.

### 4.2 Toyota와 BMW의 단계별 재고 운영

[OEM 원자료] Toyota Motor Corporation의 75 Years of Toyota, Production Parts Logistics는 생산 부품 물류를 JIT·pull로 설명하며, 실제 연혁에 고정 수량 세트 전달, 공장 간 pull 및 multi-stop/junction station 납품 등이 포함된다. https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html

[산업 인터뷰, 2차 기록] Automotive Logistics의 2023년 기사 “Material mission impossible: digital control of BMW’s inbound logistics”는 BMW Manufacturing 물류 담당자 설명을 인용해 Spartanburg의 인바운드 재고가 공급사·운송 중·공장에 걸쳐 추적된다고 보도한다. https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032

| 기사에 보고된 조건 | 수치 |
|---|---:|
| 근거리 JIS 공급사 범위 예 | 최대 약 30 mile (50 km) |
| 해당 JIS 공장 내 보유량 | 약 3시간 분량 |
| 라인 납품 전 특정 부품 call-off | 3–8시간 |
| 운송 중 부품 분량 | 약 1–2시간 |
| 순서부품 end-to-end 커버리지 기대 | 평균 약 18시간 |
| JIT 공급사 거리 | 최대 500 mile |
| JIT 부품 일일 반입량 | 최대 하루 분량 |

출처: 위 기사 본문, BMW 물류팀 인터뷰. 해당 시간은 기사에 제시된 유형 및 조건별 재고 분량 또는 call-off 시차이며, 모든 SKU의 표준 안전재고나 실제 차량 운행시간으로 해석하지 않는다. 이 기사에서는 트레일러를 야드에 보관하고 공급을 추적하는 운영, 공용부품의 공장간 재할당 시 생산·재고 효과를 시뮬레이션하는 SCA 도구도 설명한다. BMW의 내부 최적화 목적함수와 dual 값은 not found. 다른 BMW 공장 및 Škoda·Hyundai·Toyota Mikawa에 이 수치를 그대로 이식할 근거는 not found.

[제안] 실제 3시간의 부품 커버리지와 3시간 주행가능성은 별개의 변수다. 일정한 소모율 \(r_{ik}>0\) [개/h]의 단순한 재고 커버리지는 \(I_{ik}/r_{ik}\) [h]로 계산할 수 있지만, 순서 지정 수요나 배치 소비에서는 다음 필수 사용 시각을 이벤트 목록에서 산출한다. 상류 재고, 운송 중 재고, 도착지 야드, 수령 완료 재고를 합산하면 end-to-end 위험을 설명할 수 있으나, 이 합을 지금 조립 가능한 재고로 사용해서는 안 된다.

### 4.3 실제 자동차 벤더 도입: 운송 최적화가 재고·발주 변경으로 연결된다

[산업 사례, 벤더 자기 보고] 4flow의 TORO는 ERP의 call-off 및 자재계획과 운송을 연동해 앞당길 수 있는 운송을 통합한다. 다음은 벤더가 공개한 서로 다른 사례이며, 익명 사례의 고객명을 BMW나 다른 특정 OEM으로 추정하지 않는다.

| 출처 및 사례 | 보고된 결과 | 조건과 한계 |
|---|---|---|
| 4flow TORO LTL 사례, 날짜 명시 not found | 운송비 약 17% 절감, 평균 shipment volume 74% 증가 | 약 3,000 pickup locations, 700개 초과 공급사, 기존 주 5회 배송; 출하를 며칠 앞당겨 통합. https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl |
| 4flow TORO FTL 사례, PDF, 문서 발행일 not found | 운송비 12% 절감, 배출 13% 감소, 평균 선출하 1.3일 | Tier 1 유럽 네트워크 15개 제조 사이트, 약 2,000 공급사, 2곳 pilot. https://www.4flow.com/media/user_upload/software/t_m/4flow-toro-case-study-automotive-ftl-optimization.pdf |
| 4flow 통합 자재·운송계획 제품 페이지의 다른 사례, 발행일 not found | 운송비 14% 감소, FTL 건수 9% 감소, 트럭 이용률 7% 개선 | 자동차·전동화 부품 공급사, ERP/MRP call-off 자동 조정. https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software |
| Magna 고객 사례, 발행일 not found | 운송관리 도입 및 단계적 공급사·운송사 연동, 운송비·운송 건수 감소(절대 수치 not found) | 실제 수요 변화에 대응하는 통합 TMS; 단일 공장 단계적 도입. https://www.4flow.com/success-stories/magna |

공개된 4flow의 결과에서 비용이 총원가가 아니라 운송비라는 점에 주의한다. 표본 분포, 실험 대조군, OTIF나 정지 비용 효과, 실제 dual 단가 및 보유비 증가의 완전한 회계 검증은 not found. 위 12%·14%·17%를 그림자가격 방법의 효과 범위로 합치거나 평균내지 않는다. FTL 사례의 PDF 페이지 이미지 조회는 실패했으며 본문 추출 수치를 사용했다.

[산업 보고, 표준 발행기관의 홍보적 요약] AIAG MMOG/LE 공개 소개는 도입 공급사의 재고 감소 최대 60%, premium freight 비용 감소 최대 85%, 진부화 자재 감소 최대 80%를 언급한다. 업체별 표본·기간·대조군과 원자료는 해당 공개 페이지에서 not found. 최대 개선 사례의 홍보적 요약이며 TAKT가 얻을 효과의 목표치나 dual 성능으로 쓰면 안 된다. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline

### 4.4 확인된 수치와 끝까지 확인되지 않은 수치

| 요청된 수치 | 판정 |
|---|---|
| 실제 서비스시간 직접비 | 프랑스 CNR 2025-12 기준 28.23 €/h. 정의와 조건은 §4.1. |
| 실제 운송거리 비용 | ATRI 미국 2025년 $2.336/mile 집계, CNR 프랑스 해당 프로필은 별도 원가 구조. |
| 공장 내/운송 중/상류 단계별 재고시간 | BMW Spartanburg 일부 JIS 유형의 업계 인터뷰 수치 §4.2. |
| 해당 자동차 공장의 실제 재고 그림자가격 [€/part] 분포 | not found |
| 위치·시간별 트럭시간 그림자가격 [€/truck-hour] 공개 운영 분포 | not found |
| 상보적 BOM 공동 부족 상태의 실제 그림자가격 오차 | not found |
| 조립 정지 1시간의 보편적 비용 및 작지 지각 단가 | not found |
| 조립 네트워크 rolling LP의 보편적 계획창·갱신 간격 | not found |
| 공개된 실제 OEM의 동일 seed paired cost/OTIF 개선율 | not found |
| vendor MILP/LP 완화와 실배차 간 실시간 오차 분포 | not found |

수치가 없는 것은 확인되지 않았다는 뜻이지 0이라는 뜻이 아니다. 실제 외부 기준값을 만들기보다 TAKT 상태 스냅샷의 가격과 반사실 결과를 측정해야 한다.

## 5. (d) 공개 자료 및 구현 경로

| 자료·제품 | 접근 조건 | 사용 범위 / 제한 |
|---|---|---|
| Odette/AIAG LK03 v2.01 PDF | 직접 공개 PDF, 문서 저작권 적용 | 납품 정확도 분모와 예제 회귀 테스트; 가격 자료 아님. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| Odette EDI 메시지 가이드 | 많은 항목 로그인/무료 등록 다운로드 | 계획·ASN·수령·상태 이벤트 정의; 실제 거래 로그 아님. https://www.odette.org/resources/digital-messaging |
| MMOG/LE v6 | 다운로드·라이선스 옵션, 전체 문항 자유 재배포 불가 | 현장 준비·용량·성과 평가 기준. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| CNR Enquête longue distance 2025 | 공개 보고서 및 원가 기준표/계산기; 원시 기업 응답 재배포 조건 not found | 직접 운송원가 모델 단위 비교. https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf |
| ATRI 2026 운송원가 보고 | 무료 전자본 신청 양식, 개별 응답 비공개 | 미국 집계 원가 및 운영 조건. https://truckingresearch.org/2026/07/analysis-of-the-operational-costs-of-trucking-2026-update/ |
| US BTS FAF6 | 공개 CSV 및 Access 다운로드, 원산지-목적지/운송모드/상품군의 집계 | Spartanburg 등 미국 광역 화물 OD 구조의 개연성 확인; 개별 공장 BOM, 납품 ETA, 작지, 차량 제약은 없음. https://www.bts.gov/faf |
| J.B. Hunt 기반 Li et al. 2018 | 공개 논문, 원자료 공개·라이선스 not found | 경로 생성 및 소형 시험 재구성 가능; 실제 5,000대 입력 데이터 획득으로 오인하지 않는다. https://doi.org/10.1590/0101-7438.2018.038.02.0173 |
| Google OR-Tools | Apache-2.0 오픈소스, GLOP·MathOpt 및 정수/라우팅 도구 | LP 가격 검증과 실제 후보 실행 제약을 서로 다른 솔버로 비교. https://github.com/google/or-tools ; https://developers.google.com/optimization/math_opt |
| frePPLe Community | MIT 라이선스, Enterprise 및 Cloud 별도 상용 | BOM·자원·유한 및 무한용량 계획의 데이터 모델을 비교; 해당 제품의 자동차 통합 dual 정책은 not found. https://github.com/frePPLe/frepple |
| IBM CPLEX | 공개 API 문서, 상용 솔버 라이선스 조건 별도 확인 | RHS 민감도 범위 및 basis 검증; 무료 무제한 상업 사용으로 가정하지 않는다. https://www.ibm.com/docs/en/cofz/12.9.0?topic=tutorial-performing-sensitivity-analysis |
| SAP IBP 및 Oracle Fusion | 공개 제품 문서, 실제 서비스는 별도 상용 계약 | 계획 비용, 동결, 예외 및 대안의 참조 설계. https://learning.sap.com/courses/mastering-sap-ibp-for-response-and-supply-order-based-planning/overview-of-order-based-supply-optimizer_f58c618f-93a8-4bed-98ef-e6a80d894334 ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/plan-considering-resource-constraints-in-a-constrained-supply.html |

공개 원자료 중 자동차 공급사–부품공장–조립공장 BOM, 납품 시각, 정지/지각 비용 및 자원별 dual을 함께 담는 완전한 벤치마크: not found. 기존 일반 보고서에 있는 IRP 연구 벤치마크·HiGHS·Stockpyl의 목록을 반복하지 않았다. 본 조사에서 새로 확인한 소프트웨어는 frePPLe, Google OR-Tools, IBM CPLEX 민감도 문서다.

### 5.1 별도 구매 없이 재현할 수 있는 최소 테스트

[벤더 문서] Google MathOpt는 연속·정수 변수 및 duality, solver 교체, warm start와 incremental solve를 지원한다고 명시한다. GLOP 시작 예와 LP 수치 품질 가이드가 있다. https://developers.google.com/optimization/math_opt ; https://developers.google.com/optimization/math_opt/basic_example ; https://developers.google.com/optimization/lp/lp_advanced

[제안] OR-Tools/GLOP로 먼저 같은 계획 LP를 재구성하여 차량시간 상한과 물량수지 dual을 추출한다. 별도 solver 또는 기존 HiGHS 구현으로 목적값·RHS perturbation 결과를 대조한다. 퇴화점에서 solver별 dual 분배가 다른 것은 자동 실패가 아니라 실제 방향미분과 후보 순위 안정성을 검사해야 할 신호다. 정수 후보는 기존 배차 실행기로 검사한다.

[벤더 문서] frePPLe는 유한 자원을 고려해 수요를 지연 또는 미충족 상태로 계획하는 constrained plan과, 수요를 정시에 충족시키면서 부족 자원을 드러내는 unconstrained plan을 구별한다. 시간버킷 자원은 해당 버킷의 시간 총량을 관리하므로 버킷 내부 상세 스케줄까지 보장하지 않는다. https://frepple.com/docs/current/command-reference.html ; https://frepple.com/docs/current/model-reference/resources.html

[제안] 같은 합성 BOM 및 자원 캘린더를 frePPLe에 넣어 공급 계획이 어떤 부족/지연을 드러내는지 비교할 수 있다. 양쪽의 목적함수와 solver가 동일하다는 가정을 하지 않으므로 정확한 가격 일치가 아닌 가용량·BOM·확정 계획 처리의 비교 기준으로 사용한다.

## 6. (e) 실무 배포에 맞춘 재현 실험

기존 일반 조사의 통계적 paired test를 바탕으로, 이번 관점은 특히 **제어 단가와 회계비의 구분, 유한/무한용량 대조, 계약 패키지 평가, 실행 동결 및 공급신호의 시점 정확성**을 추가한다. 아래 수치와 테스트 설계는 연구자가 제안한 사전등록 예이며 이미 실험한 결과가 아니다.

### 6.1 선행 조건과 KPI 장부 수정

[과제 조건에서 도출] 현재 지각비가 종료 때만 발생하므로 종료 시 미결 작지의 지각이 0으로 남을 수 있다. SAP의 늦은 1개당·일당 비용과 별도의 미납 비용 구분이 이 위험을 점검할 실무적 근거다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html

원 장부의 작지별 수량 \(Q_o\) [개], 납기 \(d_o\), 완결 \(c_o\), 단가 \(\ell_o\) [CU/(개·tick)]를 이용하면 원 식과 비교 가능한 발생 비용은

$$
L_{\rm close}(T)=\sum_{o:c_o\le T}\ell_oQ_o[c_o-d_o]_+,
$$
$$
L_{\rm accrued}(T)=\sum_{o:d_o\le T}\ell_oQ_o[\min(c_o,T)-d_o]_+.
$$

미결은 \(c_o=\infty\). 이는 작지 전체 수량이 종료까지 지각 산정 대상이라는 원 장부의 규약을 그대로 확장한 식이다. 부분납품 시 잔량에만 부과하는 계약이라면 별도의 잔량 적분을 사용하되 원 규약을 몰래 바꾸지 않는다. 실험 시작 이전부터 이미 지각한 작지가 있으면 시작 시 누적분을 빼거나 동일 cohort 시작 기준을 명시한다.

실제 비용 보고에는 원 장부와 수정 장부를 동시에 제공한다. LP 계획창의 미납 penalty는 장부와 별개로 기록하며, 실제 종료 미납 비용의 보편적 현장 계수는 not found. 실제 평가에서는 무리하게 선출하하거나 미결을 남겨 가격 정책이 유리해지지 않도록 LK03 납품 정확도, 공통 작지 정시율, 종료 미결·지각량, 정지시간을 함께 보고한다. 근거: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

### 6.2 테스트 단계와 대조팔

| 단계/팔 | 실행 | 무엇을 판정하는가 |
|---|---|---|
| P0 | 현재 정책·현재 설정을 그대로 동결, 로그만 추가 | 실제 baseline |
| P1 | P0 행동과 동일, 계획 LP·가격·민감도만 기록 | 계측 부작용 없음, 가격의 사전예측 유효성 |
| P2 | 유한용량 LP 가격 대신 유한/무한용량 what-if 차이와 부족량으로 후보 순위 | 업체 실무형 병목 진단 대조군 |
| P3 | LP의 시간·위치·품목 dual만으로 기존 후보 순위를 변경 | 단순 가격의 기여 |
| P4 | P3 + BOM 묶음 + 실제 용량 패키지 do/hold 재최적화 + 동결·실행 가능성 검증 | 제안한 실무 배포안 |
| P5 (작은 케이스에 한함) | 모든 실행가능 후보를 실제 엔진에서 강제 실행 후 공통 외생 난수로 대조 | 가격이 놓친 공동 부족·정수 효과 확인 |

모든 정책은 동일 후보 생성기, 동일 외생 수요/교통/고장 입력, 동일 공개 정보와 평가 장부를 사용한다. P4의 추가 묶음 후보 효과를 분리할 필요가 있으므로 공통 후보 집합 비교 및 묶음 확장 후 비교를 각각 기록한다. 가격 계측이 느려질 때 P0 fallback을 공통 규칙으로 사용한다. P2의 무한용량 계획은 진단일 뿐 실행 허용이 아니다. 근거: https://frepple.com/docs/current/command-reference.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html

### 6.3 합성 fixture와 실제 변화량 검증

고정 합성 fixture를 생성한다. 숫자는 산업 평균이 아니라 결함 검출을 위한 의도적 입력이다.

| Fixture | 입력 | 기대 결과 |
|---|---|---|
| S1 공동 결핍 | §3.3 A/B 각 0, 필요량 1씩, 미완결 손실 100 CU | 개별 추가의 실제 이득 0, 동시 이득 100 CU. 가격만으로 묶음 탈락시키면 실패. |
| S2 여유와 병목 | 자원 상한 1, 운송 후보가 자원 1시간을 소모하고 100 CU 회피, 추가 직접비 20 CU | 단순 LP에서 잔여 수요가 있을 때 추가 시간의 절감은 최대 80 CU/h. 수요가 모두 충족되는 경계의 증가 방향 가격은 0일 수 있음. |
| S3 도크 전이 | 동일 재고와 수요에서 트럭 여유, 도크만 부족 | 도크 추가 개입의 이득과 차량 추가 이득이 구별되어야 함. |
| S4 계획 동결 | 이미 출발한 트럭과 미확정 투어가 공존 | LP 가격이 높아져도 확정 출하를 임의 변경하지 않음. |
| S5 신호 지연 | 동일 운송에 ASN, 늦은 실제 수령, RECADV 불일치 삽입 | ASN 시점에 조립 가용량 증가 금지, 해당 시점 이후 공개 정보만 반영. |
| S6 과납 | 동일 작지 완료에 조기 출하 정책이 일부 납품창을 벗어남 | 작지 OTIF와 LK03식 납품 정확도 차이를 검출. |
| S7 말단 | 종료 직전 납기가 지난 미결 작지와 종료된 지각 작지 비교 | 원 장부만 유리하고 발생 지각비가 나빠지는 정책 검출. |

S2는 예컨대 추가 운송 수요 2개, 각 서비스 1시간·직접비 20 CU·미충족비 100 CU인 연속 모델에서 B=1 부근의 민감도 확인용이다. B≥2이면 증가 방향의 절감은 0이다. 이 수치는 합성 테스트 설계다.

[제안] 민감도 로그는 solver가 보고한 가격과 다음 값을 비교한다.

$$
v^{FD}_j(\epsilon)=\frac{Z^*(b)-Z^*(b+\epsilon M_j)}{\epsilon}.
$$

\(M_j\)는 한 계약 패키지의 변화 벡터, \(\epsilon\)은 패키지 단위의 크기. 작은 분수 변화는 LP 내부 검증, \(\epsilon=1\)은 실제 패키지 평가에 쓴다. 시간 1틱, 15분, 1시간과 부품 1개, 실제 포장단위는 제안한 perturbation이다. 포장 크기 및 계약 가능 단위가 없는 경우 실제 패키지 수치는 not found로 두고 합성 시험과 분리한다. 단위·기저·물량수지·동결 위반의 검증이 먼저다. 근거: https://www.ibm.com/docs/en/cofz/12.9.0?topic=tutorial-performing-sensitivity-analysis

### 6.4 실험 창과 지도 홀드아웃

[제안] 기존 보고서와 충돌하지 않도록 그 개발/검증 분리 원칙을 유지하되, 이번 연구는 Spartanburg의 차량/트레일러 및 재고 시점 차이와 유럽 제약을 다른 사례로 분리한다.

| 구분 | 지도 / 시드 제안 | 용도 |
|---|---|---|
| 개발 | Leipzig/Regensburg 모사판, 미사용 15개 시드 | 제어 비용 설정, 계획 갱신, 시간버킷, 후보예산 선택 |
| 동일 지도 검증 | Leipzig 모사판, 독립 미사용 30개 | baseline 대비 내부 재현 |
| 구조 홀드아웃 | Asan 모사판, 미사용 30개 | 네트워크 및 BOM 구조 변화 |
| 실무 스트레스 홀드아웃 | Spartanburg 모사판, 미사용 30개, 해당 지역의 검증된 HOS 및 차량/트레일러 모델 사용 | 출하·도착 시차, 도크·트레일러 분리 |
| 별도 계약 대안 | 작은 지도에서 시각·위치·자원 증가 패키지를 하나씩 주입 | 순편익과 실행 가능성 |

실험 전 기존 시드 이력을 대조하고 미사용 목록을 동결한다. 위 숫자는 최소 비용 추정의 정밀도를 보장하는 표본 수가 아니다. 기존 판정 계약과 사전등록을 우선한다. 홀드아웃 결과를 보고 파라미터를 다시 조정하면 해당 판은 더 이상 홀드아웃이 아니다.

계획창은 상류 부품 생산→운송→조립까지 효과가 도달하는 누적 리드타임을 기준으로 정한다. 5분/15분/30분 버킷 비교, 사건 발생 갱신과 일정 주기 갱신 비교는 제안이다. 30초가 시뮬레이션 시간이며 실제 의사결정의 wall-clock 예산이 아니라는 점에 주의한다. 계획 수립의 실무 근거는 SAP의 freeze horizon과 실행 시스템 연계: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/26775be7e03540af88ab8830a108c744.html

### 6.5 결과 지표 및 반증 계약

정확히 동일 상태와 외생 사건 스트림에서 합법적 행동/패키지 j를 실행한 비용과 기준 행동의 비용차를 \(G_j^{sim}\) [CU]로 측정한다. 가격의 근사값 \(G_j^{LP}\)와 비교하여

$$
MAE=\frac{1}{n}\sum_j|G_j^{LP}-G_j^{sim}|,\qquad
Regret(s)=\max_{a\in A(s)}G_a^{sim}-G_{\hat a}^{sim}.
$$

\(n\)은 동일한 의미로 비교한 후보 수, \(A(s)\)는 동일 상태의 실행가능 후보 집합(hold 포함), \(\hat a\)는 선택한 후보. 값은 CU이다. 희소 자원의 상태별 가격을 집계할 때 자원 단위와 시점이 동일한 경우에만 비교한다.

실무 품질에는 아래 지표도 추가한다.

| 지표 | 정의 / 단위 |
|---|---|
| 동결 위반 | 계획 고정 범위 안에서 비승인 수정된 주문 수 / run |
| ASN 불일치 | 발행된 ASN 대비 수령 불일치 건수 / 발행 ASN 수 |
| 납품 정확도 | LK03의 평가 가능 품목-기간 기준 %, 기존 작지 OTIF와 별도 |
| 운송 패키지 구매 효율 | 실제 절감 CU/패키지 순증가 직접비 CU, 분모 0인 경우 별도 보고 |
| 도크 대기 | 차량별 waiting hours 및 대기시간 분포, 분모 정차 건수 |
| 운송 자원 | 적재·빈 이동·대기·휴식·차량 점유 및 운전자 서비스시간 분리 |
| 가격 수명 | 마지막 성공 최적화 이후 경과 틱, 계획 데이터 버전 |
| 실행 실패 | 불가능 후보 또는 fallback 횟수 / 의사결정 수 |
| 계산 부담 | 계획 LP와 후보 재평가의 wall time p50/p95, 후보 수 |
| 실제 전체 효과 | corrected total cost, 원 장부 비용, OTIF pp, 미결·차단 작지, 정지시간 |

ASN 및 납품 정의 근거: https://www.odette.org/process/delivery ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; 도크 대기 측정의 산업 중요성: https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/

전체 판에서는 시드별 기준비용 \(C^0_s>0\)와 시험비용 \(C^j_s\)로 \(d_s=100(C^j_s-C^0_s)/C^0_s\) [%]를 계산하고 paired 평균과 95% 신뢰구간을 보고한다. 작지 OTIF 차이는 pp로 표시한다. 기존 Q110 일반 보고서의 paired t 또는 pair 단위 bootstrap 계획을 유지하며, 원인별·판별 결과를 숨기거나 유리한 판만 선택하지 않는다. P0 대비 P4를 주 비교로 고정하고 P2 대비 P4는 가격 추가의 실무적 가치를 확인하는 보조 비교로 정한다.

| 반증 또는 실패 관측 | 판정 |
|---|---|
| 같은 basis의 작은 교란에서 단위가 일치하지 않거나 수지가 틀림 | 구현 무효 |
| ASN을 재고로 바로 쓰거나 미래 공개 신호를 미리 사용 | 실험 무효 |
| 확정 출하 취소, 불법 운행, 가용하지 않은 트럭·대체부품 사용 | 정책 채택 기각 |
| 공동 결핍의 참 이득을 놓쳐 P3의 regret가 P0보다 반복적으로 커짐 | raw dual 단독 순위 기각 |
| 실제 패키지의 순편익 방향이 LP 예측과 홀드아웃에서 계속 불일치 | 가격은 구매 승인에 사용하지 않고 진단용으로 제한 |
| P4가 단순 부족량/what-if인 P2보다 비용·서비스·연산량 측면의 유의미한 이점을 보이지 않음 | 가격 계층의 추가 복잡도 정당화 미입증 |
| 원 장부만 개선, 발생 지각 장부 또는 미결·차단 악화 | 장부상의 개선 주장 기각 |
| 개발 지도만 개선하고 잠금 홀드아웃에서 정지·비용·OTIF 악화 | 일반화 주장 기각 |
| 계획창 변경과 데이터 갱신 때 불필요한 계획 진동 또는 실행 예산 초과 | 자동 배차 배포 기각, 동결/갱신 조건 보정 |

기존 공식 판정 계약의 숫자(허용 상대비용, OTIF 비열등성, wall-time 한도): not found. 이를 임의로 사실처럼 제시하지 않는다. 연구용 보수적 예로 corrected paired 비용 차이 95% 구간 상한이 0 미만, OTIF 차이 구간 하한이 사전등록한 비열등성 한계 이상, 신규 법규 위반·불가능 행동 0건을 사용할 수 있다. 실제 계약이 따로 있으면 그것을 우선한다. 개선 미입증과 악화 입증을 구별한다. 실제 실행 결과 및 개선율: not found.

## 7. 실무와 학술 방법의 간극 및 최종 판정

| 학술적 용어/방법 | 조사한 현장 근거 | 남는 간극 |
|---|---|---|
| 최적 RHS의 국소 가격 | CPLEX는 가격과 기저 유지 범위를 반환 | 정수 계약·시각 변경·복수 제약 완화의 효과는 재최적화 필요. https://www.ibm.com/docs/en/cofz/12.9.0?topic=tutorial-performing-sensitivity-analysis |
| LP dual로 경로 생성 | J.B. Hunt 실운영 데이터의 프로토타입은 화물 커버 dual로 경로 탐색 | 조립 BOM·재고 가격 및 실제 운영 지속성은 공개 근거 부족. https://doi.org/10.1590/0101-7438.2018.038.02.0173 |
| 롤링 최적화 | SAP는 동결 범위 및 실행 고정 주문을 관리 | 매 틱 전면 재최적화는 현실 약속을 위반할 수 있음. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/26775be7e03540af88ab8830a108c744.html |
| 모든 자원을 하나의 유체모형에 포함 | frePPLe 시간버킷은 총 시간을 관리하고 세부 일정은 별개 | 이산 차량, 도크 예약, 운전시간, 포장단위를 실행 시 복원. https://frepple.com/docs/current/model-reference/resources.html |
| 재고가치 합산 | JIT/pull 및 BMW 단계별 재고 추적 | 운송 중/공장 내 가용화 및 상보 부품의 공동 충족을 별도 처리. https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html ; https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 최적 비용이면 최적 운영 | SAP는 제어 비용 및 미납 비용을 설정, 설명용 제약 완화를 수행 | 회계비와 계획 가중치, 원인 진단과 실행 가능성은 다름. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html |

[최종 제안] TAKT는 우선 계획기 가격을 계측만 하고, 현장 관리자가 조치할 수 있는 병목별 가격·위치·시간·민감도·대안·BOM 부족을 출력해야 한다. 다음에 실제 계약 가능한 시간·차량·도크·포장단위 패키지의 비용차를 재최적화한다. 마지막으로 실제 배차 선택과 paired 평가를 연결한다. 회사별 절대 그림자가격을 가져오는 방식보다 현행 상태에 조건부인 값을 직접 산출하는 방식이 본 조사에서 확보한 근거와 일치한다.

본 보고서는 실제 TAKT 소스의 변경·실행이나 OEM 계약 원자료의 입수가 이루어지지 않은 조사 및 실험 설계다. 공개 자료에서 직접 확인할 수 없었던 보편적 dual 단가, 운영 주기, 실측 오차, 구체적인 업체별 배차 알고리즘은 not found로 남겼다. 공급계획 가격과 실제 총원가의 구분, 용량 패키지 단위, 계획 동결, 신규 비교팔 및 Spartanburg 스트레스 시험은 이 관점에서 추가한 연구 설계이며 사용자 승인으로 확정된 구현 사양은 아니다.

## 8. 이 관점이 우리 사례에서 바꾸는 것 → 근거

| 우리 사례 권고 | 직접 근거 URL |
|---|---|
| 수요 버전, call-off, ASN, 수령, 운송 상태, 재고 관측 시각을 분리하여 미래정보 없이 가격 계산 | https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://www.odette.org/process/delivery |
| 실제 장부, 제어 비용, LP 출력 가격을 별도 열로 관리하고 미결 지각을 교정 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html |
| dual 가격에 RHS 유효구간과 상태 버전을 붙이고 계약 가능한 패키지 단위로 재최적화 | https://www.ibm.com/docs/en/cofz/12.9.0?topic=tutorial-performing-sensitivity-analysis ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html |
| 경로 생성의 쌍대값은 탐색 신호로 쓰고 정수 투어와 법규는 실제 실행기가 검증 | Li, Miao & Wang (2018) https://doi.org/10.1590/0101-7438.2018.038.02.0173 ; https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations |
| BOM 묶음·단계별 실제 가용화·공용부품 경쟁을 계측하고 조립 가능 배치로 검증 | https://frepple.com/docs/current/model-reference/operation-materials.html ; https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html |
| 출하 약속 동결, 도크 대기/서비스시간/빈 이동 분리, 선출하를 후보화 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/26775be7e03540af88ab8830a108c744.html ; https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf ; https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl |
| 작지 OTIF 외에 납품 수량·시간·과납/미납·시퀀스 KPI 분리 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 단순 유한/무한용량 진단을 가격 정책의 추가 대조군으로 두고 홀드아웃에서 실패 시 기각 | https://frepple.com/docs/current/command-reference.html ; https://developers.google.com/optimization/lp/lp_advanced |
