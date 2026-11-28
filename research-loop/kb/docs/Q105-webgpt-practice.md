---
id: Q105-webgpt-practice
question_id: Q105
domain: logistics
source: webgpt-practice
title: 공용기 회수 실패와 순환 재고
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 귀로 화물과 회수 용기
---
# Q105 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 폐루프 운반용기의 필요 보유량: 현장 산정식, 운영 계약, 포장재 계정 및 실측 검증

조사일: 2026-11-29 (한국 시간). 대상: 공급업체–부품공장–조립공장 간의 재사용 운반용기(RTI, returnable transport item), 특히 자동차 부품용 KLT/토트/대형 접이식 용기/전용 랙. 항만 해상 컨테이너의 선사별 장비 재배치는 직접적인 교정 대상으로 삼지 않는다.

## 0. 조사 범위와 판정 요약

기존 일반 조사 원문을 master에서 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q105/webgpt.md (조회 시 blob SHA eb138c2503f94c7f16c8e9da923975379d72f141). 그 원문의 Little, Cobb, Na, Lakhmi, Vanga, Kaplan–Meier 중심의 학술 방법론 및 Odette RFID LR01 설명을 반복하지 않는다. 이번 보고서는 VDA의 포장재 관리 프로세스, AIAG의 현장 지침, 실제 자동차 부품 공급계약/포장 매뉴얼, SAP 계정 관리, GS1 운반자산 관리 예제, 실제 공장의 RFID 실측 및 벤더 운영 사례로 보완한다. Deep Research는 사용하지 않았다.

**핵심 판정:** 자동차 현장의 필요 용기 수는 단순 운송거리나 왕복 주행시간에서 산출하는 값이 아니다. 실제로는 제품별 포장수량, 합의된 생산량, 양쪽 사업장의 보유일수, 배송·회수 빈도, 세척/수리, 예비재고, 멸실 보충 및 포장 사용권에 따라 정해지는 **순환재고 계약량**이다. VDA 5007 §3, Tenneco Europe 매뉴얼 §6.2, thyssenkrupp Automotive Technology 물류 사양 §3.4에서 이 구조를 직접 확인했다. 출처: https://www.vda.de/dam/jcr%3A0db512d6-aa90-4936-924a-0517fb58f9a4/VDA-5007-EN-Guideline-Package-Management-V3p0-2017-09.pdf ; https://tspinfo.tenneco.com/suppliermanual/ten_eu_suppackgmanual_2012february.pdf ; https://d2zo35mdb530wx.cloudfront.net/_binary/UCPthyssenkruppBAAT/1c0ef02a-953b-492a-8a86-1586802c28dc/Logistics-Specification-Serial-Business.pdf

TAKT에서는 (1) 실제 현장식으로 기준 용기 수를 계산하고, (2) 포장재 계정과 물리적 재고를 구분하고, (3) 공급계약의 대체 포장 조건과 정상/비정상 회수 경로를 구현한 뒤, (4) 실제 이벤트에 근거한 분포와 보충 정책의 가치를 비교하는 것이 우선이다. 아래에서 이를 프로젝트 제안으로 표시한다.

| 증거 층 | 확인 결과 | 한계 |
|---|---|---|
| 표준/산업협회 | 순환재고 산정 요소, 유지관리, 계정과 빈 용기 공급 책임이 명시됨 | 보편적인 손실률·수리기간·서비스 수준 숫자를 규정하지 않음 |
| OEM/Tier 1 매뉴얼 | 업체별 산정식·공급업체 보유일수·대체 포장 책임을 확인 | 해당 계약과 품목에 국한됨 |
| 실제 태그 계측 | 영국 자동차 공장의 6개월 파일럿에서 공장 체류·정/역방향 운송의 시간구간별 비율 확인 | 원시 개별 이벤트 공개 다운로드는 not found |
| 벤더 사례 | 포장재 미이동, 가시성, 분실 및 예외운송 관리의 실무 중요성을 확인 | 선정된 고객 사례이고 독립 대조실험이 아님 |

근거: 아래 §1~6의 원문. 판단 등급은 [표준], [계약/현장 지침], [현장 실측], [벤더 보고], [프로젝트 제안], [not found]로 구분한다. ISO/IEC와 VDA/AIAG 문서는 적용 성격이 서로 다르며, OEM의 계약 요구를 국제표준의 의무로 혼동하지 않는다.

## 1. 무엇을 세는가: 순환재고의 운영 단위와 책임 경계

### 1.1 용기와 포장시스템

[표준] ISO 21067-2:2015 §2.3은 적재부터 하역까지의 trip과 적재부터 다음 적재까지의 rotation을 구별한다. ISO 18603:2013은 재사용 포장과 관련 시스템의 적합성 평가 범위를 다룬다. ISO 공개 페이지에서 18603의 현행 상태(2024년 확인)와 범위를 확인했다. 전체 유료 본문에 없는 숫자를 추정하지 않는다. 출처: https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A21067%3A-2%3Aed-1%3Av1%3Aen ; https://www.iso.org/standard/55871.html

[법규] EU Regulation (EU) 2025/40, Annex VI는 소유권 변동 없는 재사용 시스템을 폐루프로 구분하고 회수, 재정비, 재분배 및 보고를 요구한다. 보고 대상에는 회전 횟수, 회수율, 제외품, 시스템에 추가된 용기, 수명 종료 처리량 등이 포함된다. 이는 EU 보드의 데이터 설계 참고 근거이며 이 보고서는 해당 법의 적용대상·예외·시행 유예에 관한 법률 판정은 하지 않는다. 회전 횟수와 재사용 목표가 곧 필요 보유량이라는 해석도 하지 않는다. 출처: 유럽의회·이사회(2024), Official Journal L, 22 Jan 2025, https://eur-lex.europa.eu/eli/reg/2025/40/oj?eliuri=eli%3Areg%3A2025%3A40%3Aoj&locale=en

[프로젝트 제안] 다음 네 가지 수를 별도 변수로 둔다.

| 기호 | 의미 | 단위/관측 단위 |
|---|---|---|
| F_target(g,r) | 계획·계약으로 승인된 순환재고 목표량 | pool g × 용기 규격 r당 개 |
| F_live(g,r,t) | 실제 존재하는 물리적 용기 총수(사용 중, 운송 중, 수리 중, 가용 모두 포함) | 개, 시점 t |
| A(i,r,t) | i에서 즉시 적재 가능한 정상 빈 용기 수 | 개, 사업장 × 규격 × 틱 |
| B(i,j,r,t) | i와 j 사이의 거래/포장재 계정 잔액 | 개, 거래 관계 × 규격 × 시점 |

여기서 g는 공유 풀 또는 특정 lane에 전용인 풀이다. 규격 r에는 적재 가능한 품목, 승인 포장수량, 빈 용기 접이 여부와 적재 형상, 소유자, 전용성 등을 연결한다. 전용 랙과 범용 토트는 같은 단위 '개'라 하더라도 서로 대체하지 않는다. 적재 단위가 랙+트레이 조립체인지, 개별 KLT인지 명시한다. 랙 1개에 트레이 10개를 넣을 경우 랙·트레이의 두 자원과 용량을 별도 정의해야 하며 같은 재고 수를 두 번 집계하지 않는다. 이 관계의 물리적 근거는 실제 엔진 공장 랙·separator 사례(§5.1)이다: https://doi.org/10.1016/j.cirpj.2020.07.002

### 1.2 현장은 누가 빈 용기를 보내는지도 계약한다

[산업 지침] Verband der Automobilindustrie(VDA), 2017, VDA 5007, v3.0, *Guideline to Package Management*, §1.3.3, §3–6. 빈 포장재 공급의 push와 pull은 단순한 알고리즘 차이가 아니라 공급 확보 의무가 누구에게 있는지의 차이다. pull은 수취 측의 발주, push는 pool manager의 자체 수요 계산에 따른 보충이다. 관련 프로세스에는 포장 협약, 계정, 빈 포장재 공급, 운송 추적이 포함된다. 이 문서는 자발적으로 채택하는 권고서다. 출처: https://www.vda.de/dam/jcr%3A0db512d6-aa90-4936-924a-0517fb58f9a4/VDA-5007-EN-Guideline-Package-Management-V3p0-2017-09.pdf

[산업 지침] Odette International, 2017, LG14 v1.0, *Packaging Management Guidelines*는 거래처간 일관된 관리 프로세스를 다룬다. 2026년 2월 공개 목록의 OM30–33(발주), OM35–39(운송 발주), OM34/40(발송), OM41/42(운송 상태/인도) 묶음은 실무에서 사용 가능한 정보의 구획을 제공한다. 다운로드는 무료 로그인/등록 조건으로 표시된다. LG19는 포장재 기준정보 및 품목별 포장 협약의 디지털화 지침을 제공한다. 출처: https://www.odette.org/resources/packaging-management-guidelines ; https://www.odette.org/resources/digital-messaging ; https://www.odette.org/news/story/the-next-step-in-digitalising-the-automotive-supply-chain-the-part-packaging-agreement

[프로젝트 제안] 계약에 필요한 최소 필드는 다음과 같다.

| 데이터 | 계획/실행에서의 의미 |
|---|---|
| pool_id, owner, packaging_type, allowed_partner | 누가 소유하고 어떤 lane/공급업체가 사용할 수 있는가 |
| part_no, pack_qty, alternative_pack_id | 승인 부품수량 및 대체 포장 허용 여부 |
| push_or_pull, liable_partner | 재주문을 누가 시작하고 공급 실패를 누가 책임지는가 |
| outbound_calendar, empty_pickup_calendar | 평일/교대/휴일, 발송 및 빈 용기 회수 주기 |
| buffer_days_supplier, buffer_days_customer | 사업장별 합의 보유량 |
| turnaround_target, repair_provider, replacement_lead | 계획 회전기간, 유지보수 및 보충 경로 |
| allowed_storage, max_stack, folded_capacity | 보관 및 실제 차량 수용 제약 |

결정 시점 정보는 event_time(물리 발생시점)뿐 아니라 available_at/record_time(결정자에게 알려진 시점)을 함께 보관한다. 시점 t의 정책은 available_at ≤ t인 관측, 당시 공개된 생산계획 및 운송 확정/예정 정보만 이용한다. 미래에 실제 도착할 컨테이너, 실제 수리 종료 시각 등은 시뮬레이터의 비공개 진실 상태에 남겨야 한다. 이 분리는 §1.2의 계획/발송/인도 메시지 구획에서 착안한 TAKT 제안이며 특정 Odette 필드명을 그대로 옮긴 것은 아니다.

### 1.3 계정 잔액은 물리적 가용 재고가 아니다

[벤더 운영 문서] SAP Returnable Packaging Management User Guide(웹판, 개별 문서 발행연도 not found), *Returnable Packaging Account – Account Balance and Account Status*에 따르면 계정 잔액은 두 거래 파트너 사이의 수량 교환 잔액이다. 초기 잔액은 0이고, 상대에게 더 많이 보냈으면 음수일 수 있다. 재주문점 미만이면 보충을 시작할 수 있다. SAP의 기존 ERP 문서도 입·출고 posting, EDI 계정 조정, 개별/공동 계정을 설명한다. 출처: https://help.sap.com/docs/SAP%20RETURN%20PACK%20MGMT%20OD/a1d606cd0d5740aaba0b9c17052ee478/42f09cd437f34dbaaa259461a2a876ad.html ; https://help.sap.com/docs/SAP_ERP/15f6005df5a343d096f63b554e47e14a/97e8c353b677b44ce10000000a174cb4.html

[프로젝트 제안] i 기준 거래계정의 재구성식은 다음과 같다(양수=받은 쪽 초과라는 SAP 부호를 채택).

$$ B_{ijr}(t)=B_{ijr}(0)+Q^{posted,in}_{ijr}(0,t]-Q^{posted,out}_{ijr}(0,t]+J_{ijr}(0,t] $$

Q는 누적 posting 수량[개], J는 서명 있는 조정량[개]. 물리적 자산 이동과 서류 조정을 분리하여 조정 이벤트로 새 용기가 생성되지 않게 한다. 상대방 잔액은 합의된 동일 범위에서 상호 반대 부호여야 하나 전송 중의 미일치가 가능하다. 음수 잔액을 곧 음수 실물 재고로 해석하지 않는다.

[벤더 운영 문서] SAP의 *Plan Returnable Packaging Materials*와 *Viewing Planning Data*는 과거 자료를 이용한 잔액 예측, 보충 후 전망량, 미처리 주문, 수동 보충계획과 수요 예측을 제공한다. 내부 예측 알고리즘의 손실률 추정식·정확한 모형 계수·재현 가능한 학습자료는 not found. 출처: https://help.sap.com/docs/SAP%20RETURN%20PACK%20MGMT%20OD/a1d606cd0d5740aaba0b9c17052ee478/0c48159b9c714857979613986205eebf.html ; https://help.sap.com/docs/SAP%20RETURN%20PACK%20MGMT%20OD/a1d606cd0d5740aaba0b9c17052ee478/08ceca3860434e40a49410e023c236a0.html?version=SHIP ; https://help.sap.com/docs/SAP%20RETURN%20PACK%20MGMT%20OD/a1d606cd0d5740aaba0b9c17052ee478/d7e3da24d4c54cd6814b6fbdebacbdd9.html

## 2. 산업 현장의 산정식: 기준판을 무엇으로 만들 것인가

### 2.1 VDA 5007: 순환재고의 1차 계산

[산업 지침] VDA 5007 §3.1은 생산계획, 출하/회수 빈도, 왕복 운송을 포함한 평균 순환기간, 안전재고, JIS/위탁재고, 협력업체 체류, 포장용량 및 청소·수리·손실 이력을 산정에 고려하도록 한다. §3.2는 세척·수리에 따른 비가용 재고와 회전기간 연장 및 폐기 후 대체를 구분한다. 출처: https://www.vda.de/dam/jcr%3A0db512d6-aa90-4936-924a-0517fb58f9a4/VDA-5007-EN-Guideline-Package-Management-V3p0-2017-09.pdf

영문판의 간이식에 있는 일일수량/포장용량을 부품 단위로 해석하여 차원을 맞추면 다음과 같다. 같은 차원은 §2.2~2.3의 현장 매뉴얼로 독립 확인된다.

$$ F_{\mathrm{rough}}=\left\lceil \frac{P_{\mathrm{day}}}{q}\,d_{\mathrm{loop}}\right\rceil $$

P_day: 부품[개/작업일], q: 부품[개/용기], d_loop: 순환일[작업일], F_rough: 용기[개]. 올림은 정수 개수로 변환하기 위한 프로젝트 선택이다. d_loop에 이미 포함된 합의 버퍼를 다시 더하지 않는다. 일별/발송별 소량 배치에서 마지막 미충전 용기도 필요하면 Q_load = sum_b ceil(P_b/q)로 실제 포장수요를 계산한다. 이는 단위 변환이며 배치별 올림은 TAKT의 권고다.

### 2.2 Tenneco: 프로젝트 전용 포장과 작업일 기준

[계약/현장 지침] Tenneco Europe, *Supplier Packaging Manual*, P06_40, revision 7, 2019-07-01, §6.2.2(본문 p.30; URL 파일명과 본문 날짜가 다르므로 본문 날짜 사용). 전용 포장의 명시적 산정식:

$$ L=\frac{(AyP/wd)t}{q} $$

| 변수 | 원문의 정의 |
|---|---|
| L | 공급망 순환에 필요한 포장 단위 수[개] |
| AyP | 프로젝트 수명 기준 연간 평균 생산 부품 수[개/년] |
| wd | 연간 작업일[일/년]; 일반적으로 240, 국가에 따라 조정 |
| q | 포장 지시서의 용기당 부품 수[개/용기] |
| t | 합의된 작업일 단위 turnover time |

t에는 공급업체측 보유/안전재고, 정방향 배송 간격 및 운송시간, 고객측 버퍼, 빈 용기 배송 간격 및 운송시간을 반영한다. §6.1~6.2에서 세척이 하루를 초과할 경우 초과시간을 회전 계산에 넣는 규칙과 월별 계정 조정을 확인했다. 출처: https://tspinfo.tenneco.com/suppliermanual/ten_eu_suppackgmanual_2012february.pdf

TAKT에서는 240일이라는 숫자 자체를 유럽판의 달력으로 채택하지 말고 시뮬레이터의 실제 교대/작업 달력을 사용한다. 위 식은 평균 수요율을 기반으로 한 현장 기준식이며 확률적 서비스 수준의 보장은 아니다.

### 2.3 thyssenkrupp와 포장계획 시스템: 평균 대신 피크를 사용할 수 있다

[계약/현장 지침] thyssenkrupp Automotive Technology, *Logistics Specification – Serial Business*, V08(2025-07-02, 개정표), p.21, §3.4에서는 연간 계획량에 피크 및 정의된 변동 여유를 고려하거나 작업일의 기술적 최대 생산량을 사용해 일수요를 정한다. 이를 load unit당 부품 수로 나눈 뒤 순환일수와 곱한다. 대체 포장도 정의한다. 출처: https://d2zo35mdb530wx.cloudfront.net/_binary/UCPthyssenkruppBAAT/1c0ef02a-953b-492a-8a86-1586802c28dc/Logistics-Specification-Serial-Business.pdf

$$ F_{\mathrm{tk}} = D_{\mathrm{plan,LU/WD}}\ d_{\mathrm{loop,WD}} $$

[벤더 운영 문서] 공개된 *Returnable Containers Calculation* 제품 도움말(배포 경로 180510, 업체명 및 문서 발행일 not found)은 피크 일수요, 공급업체 버퍼, 고객 보유일수, 정·역방향 배송 빈도/운송일, 교차도크 및 수동 조정을 사용하고 안전재고를 추가 승인할 수 있다고 설명한다. 정확한 내부 합산식과 조정 알고리즘은 not found. 출처: https://s3.amazonaws.com/b2bmrp/UserGuide/180510/ReturnableContainersCalculation.html

[프로젝트 제안] 실무 비교의 기준을 하나만 두지 않는다. A_avg는 Tenneco형 연간/기간 평균 계획수요, A_plan은 thyssenkrupp형 사전 승인 피크·버퍼 기준이다. 두 기준 모두 전체 순환일과 동일 달력을 사용한다. 새 방법을 안전재고 없는 평균식에만 비교하면 기존 현장의 대비책을 무시하게 된다. 실제 해당 보드의 피크 계약량을 확인하지 못하면 calibration 구간에서 산출하고 그 규칙과 기간을 미리 동결한다.

### 2.4 포장경제성: 용기 가격과 운송비를 구분한다

[산업 지침] Suppliers Partnership for the Environment(SP), Sustainable Packaging Work Group(공동의장 Magna의 Bridget Grewal, Toyota Motor North America의 Matt Marshall), 2024, *Sustainable Packaging Specification Recommendations for Automotive Manufacturing Operations*, v3, p.9. 제품 수명 동안 용기가 유지된다는 가정하에 일 생산량/포장량 × 전체 시스템 소요일 × 포장 구매단가를 반환 포장의 초기 가치 평가에 이용하며 반환 운송비, 적재 공간 활용, 재포장 등을 고려할 것을 권고한다. 출처: https://www.supplierspartnership.org/wp-content/uploads/2025/06/SP-Sustainable-Packaging-Mfg-Guidance-Finalv3.1-Feb-2024.pdf

$$ C_{\mathrm{initial}}=F_0 c_{\mathrm{buy}} $$

이는 포장 초기 자본비[통화]이며 현장 지침의 경제성 비교를 차원 일관성 있게 분해한 제안이다. 원문의 운송비 항은 전체 수명비용의 정확한 분모를 충분히 규정하지 않으므로 TAKT의 일일 비용으로 그대로 옮기지 않는다. 비용 장부는 §7.4를 참조한다.

## 3. 실제 계약 숫자: 적용 조건과 반례

아래 숫자는 OEM/공급업체 지침에 명시된 값이지 업계 표준 분포나 실제 평균 측정값이 아니다. 특히 보유일수는 완전한 왕복 회전시간과 다르다.

| 발행자·문서 | 확인 수치 | 분모·범위·전이 조건 | 원문 URL |
|---|---|---|---|
| GM, 2019, *GM 1738NA*, rev 4.0, §4.1.2–3 | 공급업체 2일분(빈 것+적재된 것); 초기 전용용기 400 차량 세트 + MCR 생산율 1일분; 초기 표준용기 전체 fleet의 20% | GM 북미 조립 공장 양산 포장 할당 및 초기 검증/가동 준비. 2일은 공급업체 할당량이지 전체 루프가 아니며, 20%는 가동 준비 물량이지 안전재고 비율이 아님. 공급업체 호스팅 GM 문서, 2019년판의 최신성은 별도 확인 필요 | https://www.hennigesautomotive.com/wp-content/uploads/2020/10/GM1738NA-4.0.pdf |
| Teijin Automotive Technologies, Brian Lloyd 작성, PUR-M0010-00-01 v01, 2022, §7.3 | 공급업체 최소 3일, Teijin 시설 통상 최소 2일 | 해당 양산 운송용 포장 계약의 양 끝 재고; 운송·회수 빈도를 추가 고려; 접이식 포장은 반환 적재비율도 고려. 정확한 작업일/달력일 정의 not found | https://content.teijinautomotive.com/magnoliaPublic/dam/jcr%3A911e87ff-f798-4838-89e3-7dd10b28d480/TAT-%20PUR-M0010-00%20-%20Supplier%20Manual%20for%20Packaging%20%26%20Freight%20-%2011-1-22.pdf |
| Tenneco, 2019, P06_40 rev7 | 240 작업일/년; 세척 1일 초과분 반영 | 유럽 매뉴얼의 산정 및 계약 규칙, 손실률이나 수리기간을 의미하지 않음 | https://tspinfo.tenneco.com/suppliermanual/ten_eu_suppackgmanual_2012february.pdf |
| Detroit Diesel Corporation, 2025-02, *Doing Business with Detroit Diesel Corporation*, §6.5, p.56 | 대체 포장 사전 제안, 부족 사건별 승인 요구; 전체 루프 일수 not found | JIT·운송 목적 한정, WIP/장기보관용이 아님. 포장 부족을 이유로 무조건 대체 포장을 허용하는 모델과 다름 | https://docmaster.supplier.daimlertruck.com/DMPublic/de/doc/ALD00001496.2025-02.EN.pdf |
| BMW Group, 2016-05-09, *Leitfaden für Lieferanten – Aftersales*, §3 | 포장 협의·포장재 계정·승인 충전율; 정확한 순환일수 not found | 공식 BMW 공개본이나 애프터세일즈용. Leipzig 양산라인의 직접 파라미터로 사용 불가 | https://b2b-int.bmw.com/documents/14402/0/2016-05-09_Leitfaden_Lieferanten_ger.pdf/6100961d-fdef-e404-8b93-c727e35784bf?download=true&t=1508257512180 |

[계약/현장 지침] Teijin §7.1~7.8에는 용기의 청소·유지·보충 책임과 포장재 부족시에도 부품 공급을 지속할 책임이 있으며, Teijin 제공 용기를 내부 WIP에 사용하는 것은 금지된다. Detroit Diesel §6.5는 부족 시 승인받은 대체 포장 사용과 담당자 통보를 요구한다. 출처: 위 표 Teijin 및 Detroit Diesel 원문.

[프로젝트 제안] 따라서 실제 계약을 반영할 때 용기 부족은 다음과 같은 분기를 거친다: 정상 용기 사용 → (가능한 경우) 합의된 대체 포장 승인/조달 → 출하 또는 지연/중단. 대체 포장 비용과 긴급 빈 용기 운송을 반드시 기록한다. 대체 포장이 허용되지 않는 전용 랙의 경우에는 packing block이 실제 부품 공급 중단으로 이어지도록 한다. 대체 포장 비용은 자료 없이 임의 설정하지 않는다. 승인 여부에 따른 시나리오를 분리한다.

[not found] Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg의 실제 lane별 합의 포장수량·루프 일수·용기 수리 SLA·연간 확정 손실률을 담은 공개 양산계약 원문. 위 다른 OEM/Tier 1 규칙을 해당 공장의 관측치로 간주하지 않는다. 2일과 3일을 보고 업계 전체의 범위라고 주장하지 않는다.

## 4. 손실·수리·대기 분포를 산업 지침에 맞게 구현하는 방법

### 4.1 상태 모델의 근거가 되는 표준과 업계 지침

| 표준/지침 | 확인한 범위 | 접근 및 한계 |
|---|---|---|
| AIAG, RC-5-2, *Returnable Containers Management Guideline*, 2판(2019-09) | 포장재 재고, 용기 선택·식별·배정·추적·유지관리 | 공식 판매 페이지와 개요만 확인, 본문 유료. 손실/수리 산정식과 계수 not found. https://www.aiag.org/training-and-resources/manuals/details/RC-5 ; https://www.aiag.org/expertise-areas/supply-chain-management/packaging---labeling |
| ISO/IEC 17360:2023, 1판 | RTI/RPI와 기타 공급망 대상의 RFID 식별, 의미·구문, 인터페이스 및 성능 범위 | 공개 초록/카탈로그 확인, 본문 유료. 17364:2013은 폐지되고 17360:2023으로 대체됨. 2026년 WD 개정은 발행 표준 아님. https://webstore.iec.ch/en/publication/85881 ; https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/55/55554.html ; https://www.iso.org/standard/93710.html |
| GS1 AISBL, *EPCIS and CBV Implementation Guideline*, release 2.0, 2023-03, returnable asset management example, Tables 5-15–5-17 | 신규 자산, 빈 자산 수취, 검사, 수리, 폐기, 세척, 보관, 피킹, 출고의 이벤트 예시 | 공개 지침이며 사례는 표준 활용 예시이지 산업 실측 자료가 아님. https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ |
| GS1, *System Architecture*, Table 4-3 및 General Specifications v24, 2024 | GRAI의 기업/자산형식/선택적 개별 시리얼 구분. 제품 ID와 운반자산 ID 구분 | 개별 시리얼을 사용해야 개체별 순환시간 추적 가능. https://ref.gs1.org/architecture/system-architecture/ ; https://ref.gs1.org/standards/genspecs/24.0.0/ |
| VDA 5007, 2017 §3 | 청소, 수리, 비가용, 폐기, 교체 및 재고계획 | 업체별 통계 사용; 보편적인 확률분포 또는 정량 보충식을 제시하지 않음. https://www.vda.de/dam/jcr%3A0db512d6-aa90-4936-924a-0517fb58f9a4/VDA-5007-EN-Guideline-Package-Management-V3p0-2017-09.pdf |

본 조사의 추가 수정점: 기존 일반 조사에서 인용한 ISO 17364:2009/2013을 역사적 참고로만 유지하고 새로운 인터페이스 설계에는 ISO/IEC 17360:2023과 EPCIS 2.0을 명시한다. 산업지침이 부품 lot identity를 생성하도록 요구한다고 해석하지 않는다. IEC, VDI, SEMI, ASTM, SAE의 자동차 인바운드 RTI fleet size 손실/수리 보편계수 규격은 이번 공개 검색에서 not found. 규격의 시험방법이나 기하치수를 fleet-sizing 공식과 혼동하지 않는다.

### 4.2 물리 상태와 관측 상태의 분리

[프로젝트 제안] GS1의 이벤트 흐름과 VDA의 비가용 관리에 근거해 다음 상태 전이를 구현한다. 상태 및 전이 명칭 자체는 TAKT 설계다.

    READY_EMPTY_SUPPLIER
       -> RESERVED / LOADING -> FULL_WAIT -> FULL_TRANSIT
       -> FULL_AT_CUSTOMER -> EMPTY_AT_CUSTOMER
       -> EMPTY_WAIT_PICKUP -> EMPTY_TRANSIT
       -> INSPECT -> CLEAN / REPAIR -> READY_EMPTY_SUPPLIER
                               \-> SCRAPPED
    any applicable state -> LOST_CONFIRMED (확정 사건으로만)
    any live state -> UNKNOWN_OBSERVATION (관측 표시, 물리 상태 아님)

물리적 중복 없는 상태 k를 정해 다음 보존식을 강제한다.

$$ F^{live}_{gr}(t)=\sum_i\sum_k N_{igrk}(t)+\sum_{\ell}N^{transit}_{\ell gr}(t) $$

$$ F^{live}_{gr}(t+1)=F^{live}_{gr}(t)+P_{gr}(t)-L_{gr}(t)-X_{gr}(t)+I^{ext}_{gr}(t)-O^{ext}_{gr}(t) $$

N: 상태별 용기 수[개], P: 신규/교체 실물 입고[개/틱], L: 확정 멸실[개/틱], X: 폐기[개/틱], I_ext/O_ext: 외부 풀에서의 실제 이동[개/틱]. 정의한 풀 경계 내부의 이동은 상쇄되고 수리 완료는 신규 구매가 아니다. 발견된 멸실품을 복구하면 기존 이벤트를 정정하거나 명시적인 복구 입고를 기록한다. 수리 중인 실물을 총수에서 빼지는 않지만 A에서는 제외한다. 상기 공식은 VDA/GS1에서 그대로 인용한 식이 아니라 그 업무 정의의 수량 보존 구현이다. 출처: https://www.vda.de/dam/jcr%3A0db512d6-aa90-4936-924a-0517fb58f9a4/VDA-5007-EN-Guideline-Package-Management-V3p0-2017-09.pdf ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/

### 4.3 수리·손실의 측정 분모와 dwell 추정

[프로젝트 제안] 분포는 노선, 용기 종류, 사업장, 운송 일정, 요일, 교대, 품목 및 관측 방식별로 분리할 수 있게 한다. 개별 rotation은 두 적재 시작 이벤트의 시간차 T_rot[시간]으로 정의하되, 즉시 재사용 가능성의 모델에는 READY_EMPTY가 된 시점부터 적재에 실제로 투입되기 전 대기까지 구별해 저장한다.

$$ T_{\mathrm{unavailable}}=T_{\mathrm{load/wait}}+T_{\mathrm{forward}}+T_{\mathrm{customer}}+T_{\mathrm{emptywait}}+T_{\mathrm{reverse}}+T_{\mathrm{inspect/clean/repair}} $$

구간은 서로 중복되지 않는 상태 체류시간으로 정의한다. 필요한 경우 고객 내 적재품/빈 용기 대기를 별도 분해한다. 시간 단위는 모두 실제 경과시간[시간]; 운영일수와 혼합하지 않는다.

| 추정량 | 정확한 분모/정의 | 활용 |
|---|---|---|
| p_damage | 검사된 용기 중 파손 판정 수 / 검사된 용기 수 | 검사 후 수리/폐기 분기 |
| p_repairable | 파손 판정된 용기 중 수리가능 수 / 파손 판정 수 | 수리 대 폐기 |
| p_loss,cycle | 성숙한 관측 코호트에서 확정 멸실로 종료된 rotation 수 / 해당 시작 rotation 수(미결 별도) | 회전당 멸실 |
| h_loss | 확정 멸실 발생 수 / 살아 있는 자산의 총 위험노출 용기·일 | 시간당 모델을 선택할 경우 |
| T_repair | 수리 접수부터 합격 후 사용가능까지의 경과시간 | 대기+수리+검사, 시간 |
| T_dwell | 해당 상태 진입부터 다음 물리 상태 진입까지의 경과시간 | 위치별 분포, 시간 |
| M(w) | 기간 w 안에 정상 이동 이벤트가 하나 이상 관측된 고유 자산 수 / 기간 시작 또는 사전 명시한 적격 fleet 수 | 움직임 관측률, 확정 손실률 아님 |
| C_return(w) | 시작 cohort 중 w 이내 정상 귀환 수 / 시작 cohort 수 | 경과기간 w별 회수율, 잔여 미결/멸실/폐기 분리 |

이 수식과 지표들은 프로젝트 정의이다. 확정 멸실과 미관측을 분리하는 운영 근거는 Neal 등(2021)의 태그 검출오류 관찰과 VDA의 계정 조정/폐기 관리이며, 개별 데이터의 공개 여부는 §6 참조. https://doi.org/10.1016/j.cirpj.2020.07.002 ; https://www.vda.de/dam/jcr%3A0db512d6-aa90-4936-924a-0517fb58f9a4/VDA-5007-EN-Guideline-Package-Management-V3p0-2017-09.pdf

[프로젝트 제안] 경험적 시간분포는 완료 이벤트에 한해서만 단순 표본을 만들지 않는다. 종료 시각까지 끝나지 않은 체류는 최소 경과시간과 censor 표시를 함께 저장하고 관측 기간의 시작 이전부터 있던 용기도 구별한다. 개별 구간의 완료 관측과 하한 제약을 재현할 수 있는 경험분포 또는 조건부 시나리오를 준비한다. 손실은 경쟁 종료 사건이고 태그 누락은 관측 과정이다. 원시 로그가 부족하면 미결을 전부 분실로 처리하는 단일 추정 대신 미결 포함/제외 조건을 명시한 범위를 보고한다. 보편적인 분포형(정규, 로그정규, 지수) 또는 해당 공장 데이터로 적합된 매개변수는 not found. 기존 일반 조사의 통계 추정법을 재논증하지 않는다.

수리 또는 보충에 대해 다음은 정상 운영 상태에서의 1차 근사(프로젝트 유도식)이다.

$$ E[N_{\mathrm{repair}}]\simeq \lambda p_{\mathrm{damage}}p_{\mathrm{repairable}} E[T_{\mathrm{repair}}] $$

$$ E[N_{\mathrm{replacement\ pipeline}}]\simeq \lambda p_{\mathrm{terminal}} E[T_{\mathrm{procure}}] $$

λ: 시작 회전/일, p: 각 해당 조건의 회전당 확률, 시간: 일, 결과: 개. 검사 기회가 회전당 1회라는 가정을 둔다. p_terminal에는 확정 멸실 및 비수리 폐기를 서로 배타적으로 합산한다. 정상적인 흐름이 있고 대기까지 포함한 평균시간을 알고 있을 때만 적용한다. 두 번째 식은 발주 파이프라인 규모이지 현존 물리 용기 수가 아니다. 보충품이 도착 전이라면 사용불가이므로 그 변동을 별도 reserve로 견딜 수 있어야 한다. 이미 실측 d_loop에 들어 있는 수리시간은 첫 식으로 다시 더하지 않는다. 실측 데이터가 없으면 위 식에 임의 숫자를 넣어 외부 보정값이라고 표기하지 않는다.

### 4.4 실무적인 재주문과 회수 우선순위

[프로젝트 제안] SAP의 재주문점과 공급계획에 착안하여, 주기적으로 회수하는 현장 규칙과 실측 기반 보충 규칙을 비교한다.

$$ \widehat A_{ir}(t,u)=A_{ir}(t)+R^{confirmed}_{ir}(t,u)+\widehat R^{other}_{ir}(t,u)-D^{known}_{ir}(t,u)-\widehat D^{other}_{ir}(t,u) $$

u≥t, R: 시점 u까지 예정된 정상 빈 용기 반환/수리 완료량[개], D: 시점 u까지의 포장 요구량[개]. 확정과 추정의 중복을 배제하며 현재 정보로 조건부 추정한다. 이미 예약된 용기를 A에 포함한 경우 D에서 그 예약을 차감한다(또는 A에서 예약분을 먼저 빼고 D에서 제외). 회수 차량이 도착할 수 있는 시각까지 예상 부족량을 계산하여 빈 용기 회수 후보를 만든다.

$$ G_{ir}(t)=\max_{u\in[t,t+H]}[s_{ir}(u)-\widehat A_{ir}(t,u)]_+ $$

s: 합의된 최소 가용량[개], H: 결정 시점의 주문/운송 전망창[틱]. G가 양수라도 물리적으로 존재하지 않거나 사용 권한이 없는 용기를 발주했다고 즉시 생성하지 않는다. 확정 도착량과 신뢰 낮은 전망량의 혼합은 분포/오차구간으로 나타낸다. 빈 용기를 반환할 트럭의 접이형 용적·중량·도크·운전규칙·기존 적재물 제약을 동시에 만족시킨다.

근거가 되는 것은 SAP의 재주문점과 forecasted account balance 기능, Odette의 빈 포장 공급 메시지이며 위 전망식과 우선순위는 독자 제안이다. https://help.sap.com/docs/SAP%20RETURN%20PACK%20MGMT%20OD/a1d606cd0d5740aaba0b9c17052ee478/42f09cd437f34dbaaa259461a2a876ad.html ; https://help.sap.com/docs/SAP%20RETURN%20PACK%20MGMT%20OD/a1d606cd0d5740aaba0b9c17052ee478/0c48159b9c714857979613986205eebf.html ; https://www.odette.org/resources/digital-messaging

## 5. 보고된 실측 수치: 현장 분포와 벤더 보고의 차이

### 5.1 중요한 신규 근거: 실제 자동차 엔진공장 6개월 RFID 시험

[현장 실측] Aaron D. Neal, Richard G. Sharpe, Katherine van Lopik, James Tribe, Paul Goodall, Heinz Lugo, Diana Segura-Velandia, Paul Conway, Lisa M. Jackson, Thomas W. Jackson, Andrew A. West(2021), *The potential of industry 4.0 Cyber Physical System to improve quality assurance: An automotive case study for wash monitoring of returnable transit items*, CIRP Journal of Manufacturing Science and Technology 32, 461–475. DOI https://doi.org/10.1016/j.cirpj.2020.07.002 ; 공개 원문 https://pstorage-loughborough-53465.s3.amazonaws.com/26691899/Goodall_1s2.0S1755581720300791main.pdf

영국의 익명 자동차 제조/엔진 조립공장 간 랙 및 플라스틱 separator 순환에 실제 배치한 시스템이다. 총 1,000개 초과 규모 중 RFID 포털 4개, 랙 10개와 separator 100개(110개 태그 대상, 랙 fleet 약 1%)로 파일럿을 수행했다. 논문의 case study analysis에 다음 시간 분포가 공개된다. 이는 이론 최적화가 아니라 관측 집계이며 조사한 실무 문헌 가운데 가장 직접적인 시간 검증 자료다.

| 측정 구간 | 공개 시간구간과 비율 |
|---|---|
| 제조공장 체류 | 약 50%가 18h 미만; 21.3%가 80h 이상 |
| 조립공장 체류 | 54.8%가 6h 미만; 12.7%가 40h 초과 |
| 제조→조립 트럭 운송 | 88.2%가 5h 이하; 12.9%가 20h 초과라고 본문에 기재(아래 주의) |
| 조립→제조 복귀 | 71.3%가 5h 이하; 5.3%가 20h 초과 |
| 조립까지 소요시간 | 58.2%가 10h 이하; 36.2%가 12h 요구를 미충족 |
| 세척 준수 | separator의 최대 10회 순환마다 세척 요구; 시험 중 관측된 세척 3건(1회 순환 뒤 2건, 21회 뒤 1건) |

단위·분모: 구간별 시간[h], 비율은 논문이 해당 RTI 이동/체류 관측에 대해 보고한 %. 원시 이벤트 수와 구간별 정확한 분모는 not found. 특히 정방향 88.2%+12.9%=101.1%로, 서로 배타적인 시간 범주가 동일 분모라고 가정하면 모순된다. 논문의 문장에 나온 수치를 그대로 표시하되 이 쌍을 동시에 만족하는 CDF로 교정하지 않는다. 분모 차이, 방향 표기/집계 오류 여부 not found. 저자에게 확인하기 전에는 두 값 가운데 임의로 하나를 보정해 채택하지 않는다. 12h는 현장 품질 관련 운영 요구이지 모든 자동차 lane의 목표가 아니다. 출처: 동일 DOI, section *Case study analysis*.

**우리 시뮬레이터에 주는 직접적인 교훈:** 평균 왕복거리만으로 부족량을 보정하면 양단 체류의 긴 꼬리를 놓칠 수 있다. 정방향과 역방향 구간을 분리하고 제조·조립 사업장별 체류 히스토그램을 보고한다. 이 사례의 80h/40h 관측은 8.6일 판 안에서 충분히 의미 있는 장기 체류다. 세척 횟수 기준의 위반은 수리가 늦어진다는 뜻과 다르므로 세척, 검사 및 수리의 상태를 분리한다. 이것은 사례를 근거로 한 프로젝트 권고이지 한국·미국·독일 공장으로 수치가 그대로 이전된다는 결론이 아니다.

### 5.2 벤더·현장 보도: 현장에서 실제 사용하는 KPI와 데이터 스케일

| 출처·사례 | 공개 수치와 분모 | 해석 제한 |
|---|---|---|
| Surgere 인터뷰, *Automotive Logistics*, *How to ensure many happy returns for packaging* (2013), 고객 예시 | 1,100개 fleet, USD 1,200/개; 30일간 이동 47%, 60일간 59%; 별도 예시 평균 14일 turn 중 고객 체류 13.5일 | 기간 내 이동 여부이지 확정 손실률 아님. 평균 사례가 단일 품목/고객 조건인지 상세 자료 not found. 14일 루프는 TAKT 한 판보다 길다. https://www.automotivelogistics.media/packaging/how-to-ensure-many-happy-returns-for-packaging/201795 |
| Surgere, *Solving the Missing Container Mystery through Surgere’s Advanced Technology*, 공개 PDF(파일 경로 2024-01, 프로젝트 go-live 2015) | 익명 글로벌 Tier 1 고객의 기존 연간 손실 추정 최대 40%; 31개 시설, 442개 도크 문, 50만+ RFID 직렬화 용기 | 40%는 고객의 추정치, 검증된 cohort별 회전당 손실률이 아님. 도입 후 확정 감소율 not found. https://surgere.com/wp-content/uploads/2024/01/Surgere-Cast-Study-Missing-Container.pdf |
| Impinj, *Adient Automates Asset Management with RAIN RFID*, 고객 사례(정확 발행일 not found) | 태그 대상 판독 정확도 99% 보고 | 검출 성공률의 상세 시험 분모 not found. 회수 성공률과 별개. https://www.impinj.com/library/customer-stories/adient-automates-asset-management |
| Claire Swedberg, 2016-05-17, *RFID Journal*, Johnson Controls 사례 | 876,000개 재사용 용기, 37시설, 600개 도크 문 | 실제 구축 규모 보도. 원시 반환 이벤트 not found; Adient 계열 사례와 중복 가능하므로 독립 표본으로 합산하지 않음. https://www.rfidjournal.com/news/rfid-prevents-johnson-controls-containers-from-being-lost/71620/ |
| CHEP, *Case Study: Automotive OEM*, 공개 웹 사례(발행일 not found) | 북미 OEM 자체 fleet 약 50만 개 | 일회용 포장·분실을 줄였다는 벤더 보고. 대조군·노선별 거리·소요일수·정량 절감율 not found. https://www.chep.com/ca/en/case-study-automotive-oem |
| HID/RFID.com, *Driving Supply Chain Transparency in European Automobile Engine Tracking Pilot*, 공개 웹 사례(발행일 not found) | 엔진가치 EUR 50,000 이상인 사례; RFID를 통해 순환시간 측정 및 단축 보고 | 엔진 가치이지 운반용기 가격 아님. 단축 시간 숫자와 원시 데이터 not found. https://www.rfid.com/case_studies/driving-supply-chain-transparency-in-european-automobile-engine-tracking-pilot/ |

[해석] 실무에서 미관측·미이동·정체가 멸실과 혼동되기 쉽다는 사실은 위의 이동 관측률과 판독률, 현장 계측 실패 사례를 함께 보면 드러난다. 본 보고서는 산업 평균 shrinkage를 산출하지 않았다. 최대 40% 연간 추정값을 40%/cycle로 사용하거나 99% 판독 정확도를 99% 반환율로 변환하면 안 된다. 벤더 사례의 비용 절감 및 수명 관련 주장은 독립적인 효과 크기로 채택하지 않는다.

### 5.3 수치의 전이 규칙

| 필요한 파라미터 | 이번 조사 결과 | 보드에 사용하는 방법 |
|---|---|---|
| 승인 pack_qty[부품/용기] | 실제 5개 지역 공장 lane별 값 not found | 품목/포장 협약에서 독립 입력; 없으면 게임용 명시적 가정 |
| 사업장별 버퍼[작업일 또는 달력일] | 계약 예 2일, 3일 (§3) | 해당 계약과 동형일 때만. otherwise 민감도 시나리오 |
| 구간별 dwell·운송 CDF | Neal 실제 시간구간 비율 및 Surgere 사례 (§5.1–2) | 외부 plausibility check; 해당 판의 모집단 추정치가 아님 |
| 검사 후 파손 확률, 수리가능 비율 | 자동차 lane별 공개 정량값 not found | 계측 전에는 정량 보정 완료로 판정하지 않음 |
| 실제 수리 T 분포/수리용량 | not found | 수리 입고/출고·대기 기록 필요 |
| 확정 손실률[회전당 또는 용기·일당] | 비교 가능한 직접 실측 not found | 감사·폐기 확정 후 추정 |
| 보충 리드타임 및 비용 | 해당 lane별 공개 분포 not found | 별도 구매/렌탈 계약으로 입력 |
| EKM[빈 용기·km] 감소의 현장 효과 크기 | 같은 fleet·수요 하의 공개 paired 데이터 not found | 독립 실험 필요 |

여기서 not found는 이번 웹 조사에서 확인할 수 없었다는 의미이지 업계에 자료가 존재하지 않는다는 증명이 아니다.

## 6. 공개 검증 자료: 무엇을 재현할 수 있고 무엇을 할 수 없는가

### 6.1 공개 자료 등급

| 자료 | 접근 조건 | 실제 내용과 가능한 검증 | 한계 |
|---|---|---|---|
| Neal et al., 2021, CIRP J. Manuf. Sci. Technol. | 공개 논문(저널 페이지 Creative Commons 표기), DOI https://doi.org/10.1016/j.cirpj.2020.07.002 ; PDF https://pstorage-loughborough-53465.s3.amazonaws.com/26691899/Goodall_1s2.0S1755581720300791main.pdf | 실제 태그 기반 구간별 소요시간 및 세척 준수, 공정 흐름 집계 | 개별 ID/시각/이동거리 CSV, 원시 데이터 라이선스 not found. 정방향 집계 불일치 및 부분 태깅. |
| GS1 EPCIS/CBV 2.0 implementation guide | 공개 지침 https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ | 회수 자산의 신규 등록/수취/검사/수리/세척/출고 흐름 검증 | 예시이며 실제 관측 아님 |
| GS1 EPCIS/CBV 2.0 example data | 공개 XML/JSON-LD 예시 목록 https://ref.gs1.org/docs/epcis/examples | 이벤트 parser, 형식·의미 단위 테스트 | 비규범적 예시, 자동차 왕복 원시자료 아님; 자료 재배포에 대한 별도 라이선스는 이번 확인 범위에서 not found |
| Odette OM30–42 | 계정 로그인/무료 등록 후 다운로드 https://www.odette.org/resources/digital-messaging | 발주/발송/상태/인도의 업무 메시지 매핑 | 원시 계측이 아닌 메시지 사양 |
| Impinj, Surgere, CHEP 사례 | 공개 사례 페이지/PDF(§5.2) | 운영 규모, 가시성 및 현장 KPI 확인 | raw RFID event 다운로드/라이선스 not found |
| 비자동차 실제 반환 관측의 후보: Hong 등(2026), *Journal of Consumer Research*, DOI https://doi.org/10.1093/jcr/ucag007 | 논문은 자료·코드를 OSF view-only 링크 https://osf.io/mbt9q/?view_only=4d680b5e31ce4b2fade25a9ce085f274 에 보관한다고 명시 | 대학 식당 재사용 용기의 바코드 반납, checkout/return 시간과 사용자 ID가 포함된 22,904회 루프(710명)라고 보고 | OSF 파일 목록/다운로드 실제 확인 실패, 자산별 고유 ID 및 원시 데이터 라이선스 not found. 자동차 운송·수리·빈 용기 거리 자료가 아님. 따라서 교정 자료로 채택하지 않음. |

[not found] 자동차 인바운드 전용 또는 공유 RTI의 고유 ID, full/empty 상태, 모든 출·도착 시각, repair/loss, 실제 이동거리, 품목별 포장 요구량을 함께 제공하며 공개적으로 독립 다운로드 가능한 원시 데이터셋. 검색한 자동차 실측 논문 및 저자/기관 자료, RFID 벤더 사례, Zenodo/Mendeley/OSF 등의 검색 결과에서 확인하지 못했다. 원문 논문 접근 가능성, 데이터 저장소 링크, 원시 이벤트 다운로드, 개방 라이선스는 서로 다른 주장이다.

### 6.2 최소 검증용 이벤트 계약

[프로젝트 제안] EPCIS와 Odette의 업무 정의를 참고하여 다음의 정규화 레코드를 사용한다(특정 메시지 포맷에 완전히 부합한다고 주장하지 않음).

    asset_master: asset_id, packaging_type, owner, pool_id, capacity,
                  allowed_lanes, commissioned_at
    asset_event: event_id, asset_id, event_time, available_at,
                 event_kind, location_id, from_location, to_location,
                 trip_id, fill_state, condition, event_source,
                 observation_quality, source_message_id
    pack_request: request_id, part_no, packaging_type, location_id,
                  release_tick, due_tick, required_parts, required_containers,
                  approved_alternative, allocated_assets
    movement: segment_id, trip_id, truck_id, start_tick, end_tick,
              distance_km, empty_asset_ids, full_asset_ids
    reconciliation: account_id, event_id, quantity, reason, approved_at
    terminal_status: asset_id, last_observed_at, physical_state_if_sim,
                     elapsed_dwell, right_censored, confirmed_loss, scrapped

asset_id를 부품 lot ID와 분리하고, 한 랙에 속한 separator는 parent-child 관계를 둔다. raw RFID read와 방향·중복 제거 후 업무 이벤트를 별도 보존한다. 인접 포털에서 중복 판독되거나 실제 이동이 읽히지 않아도 실물이 새로 생성·소멸하지 않아야 한다. Neal et al.의 실제 파일럿에서 태그 미검출 및 주변 정지 자산의 재검출 문제가 관찰되었다. 출처: https://doi.org/10.1016/j.cirpj.2020.07.002 ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://ref.gs1.org/standards/genspecs/24.0.0/

[프로젝트 제안] 외부 자료가 부족한 현 단계에서 검증을 세 층으로 표시한다.

- V0: 공개 GS1 예제와 자체 소형 trace로 형식·상태·수량 보존 검증.
- V1: Neal 사례의 공개 시간구간 비율과 독립적으로 생성한 보드 출력 비교. 모집단이 다른 경우 직접 정량 합격판정이 아니라 외부 개연성 검토; 불일치하는 정방향 비율 쌍은 교정 대상에서 보류.
- V2: 실제 자동차 파트너에게 익명화한 tagged loop data를 받아 사전 동결된 보드로 shortage·시간·EKM까지 검증. 데이터 공유 협약, 재배포 허용, ID 재식별 방지, 위치/시각 변환 방법 및 누락 데이터 설명 필요. 현재 V2 not found.

## 7. TAKT 재현 실험: 현장형 기준과 관측 기반 보충의 비교

이 절 전체는 이번 보고서의 **제안 실험 계약**이다. 기존 TAKT 내부 문맥(30초 틱, 약 8.6일, 동일 시드 짝 비교, 정지/지각비용 및 정시율)은 사용자 제공 조건과 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q105/webgpt.md 를 따른다. 내부 프로젝트 브리프 00-PROJECT-BRIEF.md의 Leipzig 예시 H=24,780틱, 물질 재고 집계 구조, 판정계약 및 종료 장부 문제는 잠정 내부 자료이며 외부 실측 사실로 취급하지 않는다.

### 7.1 먼저 실무 기준과 후보를 분리한다

| 팔 | fleet 결정 | 빈 용기 회수/보충 |
|---|---|---|
| A0 | Tenneco형 평균 계획량×합의 루프 일수 | 고정 배송/회수 일정 |
| A1 (주 기준판) | thyssenkrupp형 피크 계획량과 승인 버퍼, 비가용·보충 계획 반영 | 계약된 push 또는 pull, 재주문점, 정기 회수 및 승인 대체 포장 |
| B0 | A1과 동일 F_target 및 초기 물리 상태 | 남은 체류/반환시간 및 예정 수요를 이용한 재주문/회수 |
| B1 | B0 정책을 고정하고 사전에 정의한 F 후보를 탐색 | B0과 동일 |

A0는 참고용이며 A1을 이겨야 실무 가치가 있다고 판정한다. 현재 simulator에서 A1과 동일한 실제 정책이 없으면 새 모듈의 현장형 baseline을 먼저 구현하고 seal한다. 현재 기능이 이미 구현되었다는 주장이나 이번 조사에서 엔진을 실행했다는 주장은 하지 않는다. B0의 용기 할당 및 회수 개선과 B1의 fleet 감소 효과를 구분한다.

근거: https://tspinfo.tenneco.com/suppliermanual/ten_eu_suppackgmanual_2012february.pdf ; https://d2zo35mdb530wx.cloudfront.net/_binary/UCPthyssenkruppBAAT/1c0ef02a-953b-492a-8a86-1586802c28dc/Logistics-Specification-Serial-Business.pdf ; https://help.sap.com/docs/SAP%20RETURN%20PACK%20MGMT%20OD/a1d606cd0d5740aaba0b9c17052ee478/42f09cd437f34dbaaa259461a2a876ad.html

### 7.2 표본 분할, 초기화 및 재현 절차

1. Calibration: Leipzig의 기존 고정 시드/별도 계측 구간에서 포장수요·반환·수리·멸실·관측 누락을 계측한다. 정해진 공급계약, 외부 공급 조건 및 포장 용량을 파일로 고정한다. 용기 모듈이 없다면 상태 보존 테스트를 먼저 통과시킨다.
2. Development: Mlada Boleslav 및 Mikawa 등 허용된 별도 판에서 코드의 동일 실행 여부, 시간분포 오차 및 계정 불일치 처리 규칙을 확인한다. 특정 판의 파라미터를 전체 공장 공통값이라고 부르지 않는다.
3. Held-out: **Spartanburg 판 전체**를 최종 검증으로 격리한다(연구자 선택; 사용자가 보류 판을 특정하지 않았음). 현장 계약·정적 노선과 예정 수요 등 실행 시 합법적으로 알려진 입력은 받을 수 있으나 결과 관측/시드에 기반한 규칙 재학습은 금지한다. Asan/Regensburg 등은 추가 독립 검증으로 남길 수 있다.
4. 초기 상태를 모두 공급업체의 빈 용기로 채우면 첫날이 편향된다. 독립 warm-up 또는 기록된 스냅샷으로 초기의 운송 중·고객 체류·수리 중·가용 재고와 남은 시간을 구성한다. A1/B0는 같은 초기 상태, B1은 fleet에 맞는 초기 분포 생성 규칙을 사용한다.
5. 8.6일 판의 종료는 멸실 사건이 아니다. 여러 판에 걸친 warm-up/장기 검증으로 회전시간보다 관측창이 짧은 문제를 확인하고 동일 고정 H에서 점수를 보고한다. 미래 판 데이터를 현재 정책에 제공하지 않는다.
6. 동일 demand stream, 외부 장애, 관측 누락, 운송조건에 대해 paired seed를 사용하되, 정책별로 무작위 호출 횟수가 달라져 외부 조건까지 바뀌지 않도록 stream을 분리한다. 로그에는 시드, commit hash, 보드 입력 hash, 초기상태 hash, 정책 버전, event_order를 기록한다.
7. 결과를 보기 전에 표본 수 및 판정계약의 비용 상한·OTIF 비열등성·shortage 개선 목표·EKM 허용한계·법 위반·새로 막힌 작지 조건을 확정한다. 외부 표준이 정한 숫자는 not found이므로 임의의 95/99% 목표를 업계 기준이라고 명명하지 않는다.

재현용 결과 레코드:

    board, split, seed, arm, config_hash, initial_state_hash, engine_commit,
    F_target, F_live_end, F_ready_end, purchase_qty, rented_qty,
    loss_confirmed, scrapped, unknown_observation, outstanding_at_H,
    pack_demand_qty, unmet_at_first_need_qty, blocked_request_count,
    backlog_container_ticks, substitute_pack_qty, emergency_trips,
    empty_container_km, full_container_km, vehicle_km, empty_only_vehicle_km,
    material_delivered, line_stop_ticks, orders_due, orders_ontime,
    tardiness_closed, tardiness_open_diagnostic, total_cost, legal_violations

### 7.3 지표의 정확한 분모와 거리

수요 사건 a마다 포장 필요량 d_a와 정상 반환용기로 즉시 충족한 수량 x_a를 기록한다. 동일 요청이 매 틱 재시도되더라도 first_need 지표에 중복 추가하지 않는다.

$$ U=\sum_{a\in\mathrm{first\ needs}}(d_a-x_a),\qquad SR=\frac{U}{\sum_a d_a} $$

U[용기 개-요청], SR[비율]. 전체 요구량이 0이면 비율 NA. 승인 일회용 포장으로 출하했더라도 정상 RTI shortage에는 포함한다. 실제 공급 실패는 별도 지표로 기록한다. 대기량 b_r(t)[개]를 사용하여

$$ BCT=\sum_{t=0}^{H-1}\sum_{i,r}b_{ir}(t)\quad [\mathrm{container\cdot tick}] $$

틱 30초이므로 BCT/120은 용기·시간이다. 한편 물리 포장 부족으로 발생한 부품 출하 지연, 그리고 다운스트림 정지 틱을 연결해 관찰하되 같은 정지 손실을 원인별로 중복 과금하지 않는다.

빈 용기 이동거리는 실제 이동 segment의 빈 용기 수를 적산한다.

$$ EKM=\sum_{m}\sum_r n^{empty}_{mr}\,d_m\quad [\mathrm{container\cdot km}] $$

여기서 d_m은 segment 실제 이동거리[km]이고 n은 해당 segment 중 빈 상태인 용기 수[개]. 중간 하역 시 segment를 나눈다. 접이식이어도 물리 용기 수는 그대로이며 부피·차량 점유비는 별도 metric으로 나타낸다.

$$ VKM=\sum_m d_m,\qquad EKM_{\mathrm{norm}}=EKM/N_{\mathrm{fulfilled\ pack}} $$

VKM[차량·km], EKM_norm[km·빈용기/충족 포장수요], 분모 0이면 NA. 빈 트럭의 빈 복귀는 EKM=0일 수도 있다. 반대로 빈 용기 100개를 실어 10 km를 이동하면 EKM=1,000 용기·km, VKM=10 차량·km이다(산술 예시). 용기를 전혀 반환하지 않으면 EKM이 낮아질 수 있으므로 shortage, 부품 납품량, 종료 시점의 노드별 미회수/비가용 재고를 반드시 함께 보고한다.

### 7.4 비용 장부와 종료 조건

프로젝트에서 기존 트럭·물질 재고 장부를 그대로 보존한 비교와 용기 비용을 더한 확장 비교를 따로 표시한다.

$$ C_{\mathrm{extended}}=C_{\mathrm{base}}+C_{\mathrm{RTI\,capital}}+C_{\mathrm{rent}}+C_{\mathrm{clean/repair}}+C_{\mathrm{loss/replacement}}+C_{\mathrm{alternative}}+C_{\mathrm{extra\,handling}} $$

각 항은 동일 시간범위의 통화 단위. 초기 구매를 모두 단기판 비용으로 과금할지 수명비용을 시간 배분할지 실험 전 고정한다. 자산 구매비와 같은 자산의 감가/폐기대체 비용을 이중 반영하지 않는다. 트럭의 긴급 회수 운송비가 기존 임금·연료·감가 항에 이미 들어갔다면 추가 과금하지 않는다. 정확한 용기 구매/렌탈/수리 원가율은 계약별로 받아야 한다.

기존 on-time 분모인 horizon 안 납기가 도래한 주문 수는 두 팔에서 동일해야 한다. 종료시 열린 지각작지의 현시점 최소 누적 지각을 별도 진단한다.

$$ C_{\mathrm{open,diagnostic}}(H)=\sum_{\substack{o:\mathrm{open\,at}\ H\\d_o\le H}}q_o c_o (H-d_o)_+ $$

q_o[부품/주문], c_o[통화/(부품·틱)], d_o[틱]. 이는 기존 정식 비용을 임의 변경하지 않고 종료 시점까지의 최소 지각을 확인하기 위한 **프로젝트 제안**이다. 실제 이후 종료시까지 비용 예측은 아니다. 일부만 완료한 주문에서 수량 적용 방식은 기존 장부 계약에 맞춰 동결한다. B가 단순히 작업을 끝내지 않아 비용이 작아지는 결과는 우수 판정에서 제외한다.

### 7.5 작은 회귀시험: 수작업으로 검산 가능한 고정 trace

이 예제는 완전 합성 단위 테스트이다. 현장 측정이나 실제 보드 실행 결과가 아니다. 목적은 EKM 단위와 shortage 분모 및 정기 회수/예측 보충의 차이를 검증할 수 있는 독립 fixture를 제공하는 것이다.

가정: 단일 전용 lane S→C, F=4, t=0에 S 정상 빈 2개/C 정상 빈 2개. 정방향 출하에 쓴 용기는 정확히 2틱 뒤 C의 빈 상태가 된다. 역방향 운송은 1틱, 거리 10 km, 회수 차량당 용기 2개까지 가능. t=0,1,2,3의 4틱 관측. 매 틱 시작에 도착/상태변환 후 포장수요를 처리하고, 마지막에 빈 용기를 발송한다. 두 팔 모두 t=1,2에 같은 회수 기회가 존재한다. 부족 요청은 다음 틱 재시도하되 첫 부족량은 단 한 번 기록한다. 다른 수요/상태 변화/손실/수리는 0. 포장수요는 양팔에 같은 사전 계획으로 공개된다.

A(정기 회수)는 t=2에만 2개 회수한다. B(재주문)는 t=1에 다음 2틱 동안의 공개 수요 합이 S 잔여 가용량보다 크면 C의 빈 용기 중 2개까지 t=1에 회수하고, 이미 발송했다면 이 fixture에서는 t=2 추가 회수를 하지 않는다.

| 입력 | calibration fixture | held-out fixture |
|---|---|---|
| t별 신규 요구 | [1,1,0,1] | [1,1,1,1] |
| F | 4 | 4 |
| 발송 가능 시점 | t=1 또는 2 | t=1 또는 2 |
| A 회수 시점 | t=2 | t=2 |
| B 회수 시점 | t=1 | t=1 |

Held-out의 t별 검산(시작 도착 반영 후, 해당 틱 포장 처리 결과):

| t | 신규 요구 | A: S 가용 전→후; 부족/회수 | B: S 가용 전→후; 부족/회수 |
|---|---:|---|---|
| 0 | 1 | 2→1; 0/0 | 2→1; 0/0 |
| 1 | 1 | 1→0; 0/0 | 1→0; 0/2개 발송 |
| 2 | 1 | 0→0; 첫 부족 1/2개 발송 | 2→1; 0/0 |
| 3 | 1 | 2→0(신규1+재시도1); 0/0 | 1→0; 0/0 |

| 검산 결과 | A calibration | B calibration | A held-out | B held-out |
|---|---:|---:|---:|---:|
| 최초 포장 부족 U[개-요청] | 0 | 0 | 1 | 0 |
| 신규 수요 총량[개] | 3 | 3 | 4 | 4 |
| SR | 0 | 0 | 25% | 0 |
| EKM[용기·km] | 20 | 20 | 20 | 20 |
| 빈 용기 운송 차량거리[km] | 10 | 10 | 10 | 10 |
| H까지 충족량[개] | 3 | 3 | 4 | 4 |

이 숫자는 입력 trace에서 직접 손으로 검산한 예상 assertion이다. 엔진에서 실제 실행한 결과라고 해석하지 않는다. Calibration에서는 둘 다 부족이 없고 hold-out fixture에서는 같은 F와 EKM에서 B가 첫 부족을 회피한다. 반대로 B가 t=1 회수 가능 여부를 미래에서 읽거나 C에 존재하지 않는 용기를 생성하면 테스트는 무효이다. 이 작은 예제의 시간 단위는 엔진의 30초 틱 물리 이동시간을 대표하지 않는 논리 틱이며, 실제 자동차 노선에 수치 전이하지 않는다. 추가 회귀 테스트로 t=1 회수 불가, 수리 중인 빈 용기, 태그 누락, t=2 이후 전량 고객 체류, 접이형 차량 용량 한계를 넣어 B가 무조건 승리하지 않도록 한다.

### 7.6 통계적 비교 및 기각 조건

A1과 B0의 동일 fleet 비교:

$$ \Delta U_s=U_{B0,s}-U_{A1,s},\qquad \Delta EKM_s=EKM_{B0,s}-EKM_{A1,s} $$

$$ \Delta F_s=F_{B1,s}-F_{A1,s} $$

s는 대응 시드. 사전 동결된 표본 수로 시드별 차이, 평균·중앙값, 불확실성 구간을 보고한다. 무차이 결과를 개선으로 간주하지 않으며 비열등성 한계도 사전에 고정한다. 비용과 OTIF는 기존 judging contract를 적용한다. fleet 감소를 주장할 때는 B1이 A1과 같은 서비스·외부 대체 포장 조건에서 물리 보유량을 줄였는지 확인한다. 단지 외부 렌탈 용기를 추가하면서 내부 소유량만 줄이는 결과는 총 사용 용기 수를 별도 표시한다.

채택하지 않는 조건:

- 물리적 보존식, 시점 정보 제약, 도크·트럭 제약, 승인 포장 계약 위반이 하나라도 발생한다.
- 같은 F의 B0가 사전 부족 개선 조건을 충족하지 못하거나, EKM 및 총비용의 허용한계를 넘는다. EKM 감소만 있고 납품량/OTIF 하락이나 종료 backlog 증가가 생기면 실패다.
- B1의 F 감소가 대체 포장·렌탈·긴급 운송으로 비용을 이전해 기존 판정계약을 위반한다.
- Calibration에서는 개선되지만 동결된 Spartanburg에서 조건을 충족하지 못한다. 이 경우 지역간 전이 가설을 채택하지 않는다.
- 외부 관측자료와 비교 가능한 구간에서 예측된 dwell/return 수량이 사전 동결 오차한계를 벗어나면, 설령 비용 점수가 좋아도 외부 정확성 판정을 보류한다.
- 신뢰구간이 성공·실패 양쪽을 가로지르면 증거 불충분으로 분류한다. 불충분과 명백한 기각을 구분한다.

실제 held-out TAKT 실행 및 실제 외부 raw event replay 결과: not found / 이번 보고서에서 실행하지 않음. 위 protocol과 합성 회귀 fixture만 제공한다.

## 8. 실무와 학술 방법 사이의 차이, 한계 및 구현 순서

| 학술적 관심 | 산업 현장의 추가 제약 | 이번 조사로 바뀐 설계 |
|---|---|---|
| 평균 순환량 또는 최소 fleet | 생산량, 포장 협약, 피크 계획, 양끝 버퍼, 달력 | VDA/Tenneco/thyssenkrupp형 현장 기준판을 먼저 구축 |
| 확률적 귀환 | push/pull 계약, 계정상 책임, 예약·발송·수취 상태 | 정보 시점과 책임 필드 추가 |
| 손실·수리 모형 | 검사, 세척, 수리, 폐기, 공급자 교체 책임, 태그 오독 | 물리 상태와 관측/계정 상태 분리 |
| shortage penalty | 실제 승인 대체 포장 및 비용, 공급 책임 | shortage, 대체 포장, 실제 공급 지연을 각각 측정 |
| 거리 최적화 | 용기·차량의 단위가 다르고 접이/재포장/공차 이동 존재 | EKM와 VKM 병기, 자산 용적과 수송단위 제약 |
| 모델 검증 | 원시 데이터는 기업 내부에 있고 공개는 주로 집계 또는 성공 사례 | GS1 schema→Neal 집계→실제 lane raw log의 3단 검증 |

근거 URL은 각 대응 권고의 아래 표 참조. 확립된 사실은 발행된 규격의 범위·현장 계약에 명시된 내용·공개 실측 집계의 존재다. 보편적인 손실률/수리시간/서비스 목표 및 특정 벤더의 독립적 효과는 확립되지 않았다. 정해진 안전재고 배율이나 특정 통계분포가 산업표준이라는 근거는 not found.

**구현 순서 제안:** 첫째 포장 협약 및 상태/계정 기록을 추가하고 행위 변경 없이 검증한다. 둘째 현장 기준 A1의 고정량/정기 회수와 승인 대체 포장을 구현한다. 셋째 실제 계측이 있는 부분에서만 분포를 추정하고 나머지를 명시적 민감도 축으로 남긴다. 넷째 B0와 B1을 분리한 paired 비교를 수행한다. 다섯째 실제 파트너 데이터를 확보할 때까지 외부 재현 정확성 판정을 보류한다.

조사의 제한: ISO/IEC 및 AIAG 유료 전문은 열람하지 못하고 공식 공개 개요만 사용했다. 공개 PDF에서 웹 도구의 페이지 스크린샷 요청은 cache miss로 실패하여 열람된 본문 텍스트와 발행자 자료로 확인했다. OEM 매뉴얼의 판별 날짜는 각 문서 본문을 우선 사용했다. Neal 사례의 정방향 시간 비율 불일치를 숨기거나 수정하지 않았다. OSF의 비자동차 데이터 후보는 파일 목록을 검증하지 못했다. 실제 보드 입력/코드/태그 로그를 실행하지 않았으므로 합성 fixture 외에 shortage 감소량이나 fleet 정답을 제시하지 않는다.

## 9. 최종 권고 → 출처

| 이번 시각이 TAKT에 추가하거나 바꾸는 것 | 직접 근거 원문 URL |
|---|---|
| 평균식뿐 아니라 피크 생산율·승인 포장량·순환일수·양끝 버퍼를 포함한 현장 기준판 A1 채택 | VDA 5007: https://www.vda.de/dam/jcr%3A0db512d6-aa90-4936-924a-0517fb58f9a4/VDA-5007-EN-Guideline-Package-Management-V3p0-2017-09.pdf ; Tenneco: https://tspinfo.tenneco.com/suppliermanual/ten_eu_suppackgmanual_2012february.pdf ; thyssenkrupp: https://d2zo35mdb530wx.cloudfront.net/_binary/UCPthyssenkruppBAAT/1c0ef02a-953b-492a-8a86-1586802c28dc/Logistics-Specification-Serial-Business.pdf |
| 업체별 보유일수는 전체 루프가 아니며 부족 시 승인 대체 포장·책임 분기를 둠 | GM: https://www.hennigesautomotive.com/wp-content/uploads/2020/10/GM1738NA-4.0.pdf ; Detroit Diesel: https://docmaster.supplier.daimlertruck.com/DMPublic/de/doc/ALD00001496.2025-02.EN.pdf |
| 포장재 계정과 물리 가용량 분리, push/pull·재주문점·정보 공개시점 구현 | SAP: https://help.sap.com/docs/SAP%20RETURN%20PACK%20MGMT%20OD/a1d606cd0d5740aaba0b9c17052ee478/42f09cd437f34dbaaa259461a2a876ad.html ; Odette: https://www.odette.org/resources/digital-messaging |
| 구 RFID 표준 갱신, 개별 자산 ID와 검사·수리·세척·폐기 이벤트 도입 | https://webstore.iec.ch/en/publication/85881 ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ |
| 정·역방향 및 양 사업장의 체류시간 분포 분리, 태그 오류와 실제 멸실 구별 | Neal et al. 2021: https://doi.org/10.1016/j.cirpj.2020.07.002 ; Surgere 인터뷰: https://www.automotivelogistics.media/packaging/how-to-ensure-many-happy-returns-for-packaging/201795 |
| 공개 예제 기반 인터페이스 시험과 실제 현장 집계 검증을 분리; 원시 태그 데이터는 확보 전까지 미검증 | https://ref.gs1.org/docs/epcis/examples ; https://pstorage-loughborough-53465.s3.amazonaws.com/26691899/Goodall_1s2.0S1755581720300791main.pdf |
| shortage·EKM·차량거리·종료 재고·대체 포장과 비용을 동일 서비스 조건에서 공동 판정 (실험식은 프로젝트 제안) | SP 산업 지침: https://www.supplierspartnership.org/wp-content/uploads/2025/06/SP-Sustainable-Packaging-Mfg-Guidance-Finalv3.1-Feb-2024.pdf ; VDA 5007: https://www.vda.de/dam/jcr%3A0db512d6-aa90-4936-924a-0517fb58f9a4/VDA-5007-EN-Guideline-Package-Management-V3p0-2017-09.pdf |
