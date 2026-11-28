---
id: X007-webgpt-practice
question_id: X007
domain: logistics
source: webgpt-practice
title: 공용·전용·혼합 차량군
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #7 — 증차 전에 상류와 조립이 차량을 완전히 공유하는 구조 자체가 서비스 악화를 일으키는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X007 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X007 현장 실무 보고서 — 정규 운송능력과 예외 대응능력을 분리해야 하는 조건

조사일: 2026-11-28. 조사 범위: 자동차 인바운드 도로운송, 공급사-부품공장-조립공장, 운송관리시스템(TMS), 표준화된 정보교환 및 공급 연속성, 운영 검증. Deep Research 미사용. 공개 웹 검색 및 원문 확인, 기존 X007 일반 조사와 중복되는 이론은 최소화하고 현장에서 검증 가능한 운영 설계로 변환하였다.

## 0. 결론 및 채택 판정

**판정: 소규모 공유 예비군을 실험할 근거는 충분하나, 29대 하드 분할의 운영 채택 근거는 아직 부족하다. 먼저 전체 공용 차량에 정규 노선 예약 및 예외 해제 권한을 부여한 소프트 분할을 대조군으로 추가한다.**

이번 관점의 핵심은 소유권이나 큐의 개수가 아니라 **운송능력의 사전 약속(commitment), 실행 자격(eligibility), 현재 위치, 적재·도크 예약, 그리고 예외 상황에서 약속을 재할당할 수 있는지**이다. 실제 자동차 물류에는 반복 운행·특정 부품 운송·JIT/JIS와 중앙 운송관리·화물 통합이 공존한다. BMW Leipzig의 특정 노선 트럭 사례와 Ford의 중앙 물류 통합 사례가 각각 그 예다. 두 사례를 동일한 29대 실험에서의 우월성으로 해석할 수는 없다. 출처: BMW Group/Barbara Haubner, 2024-10-18, PressClub Global, https://www.press.bmwgroup.com/global/article/detail/T0445733EN/lower-emissions-transport%3A-electric-trucks-for-electric-components?language=en ; Penske Logistics, Ford Motor Company case study, 발행연도 not found(문서에 표시되지 않음), https://www.penskelogistics.com/pdfs/01_ford_case_study_updated.pdf .

- **전용+공유가 유리할 가설:** 정규 루프의 운행시간·도크 슬롯·다음 자재 필요시각이 예측 가능하고, 클래스 변경으로 인한 공차 재배치와 예정 공급의 손실이 실제로 있으며, 초과수요 발생 시 공유 차량이 필요한 시각 내에 도착할 수 있다.
- **공용이 유리할 가설:** 공용 최적 제어가 동일 위치·운행·예약 정보를 사용하여 전용 정책을 그대로 모방할 수 있고, 타 풀의 유휴를 활용해 더 나은 실행 계획도 구성할 수 있다. 이때 하드 분할은 물리적 유연성을 더하지 않는다.
- **공유가 무력할 가설:** 공유 차량은 명목상 존재하나 도크 대기, 휴식, 이동, 적재, 예약 때문에 필요시점에 불가용하거나 두 클래스의 긴급부하가 동시에 몰린다. 외부 운송사 추가 계약으로만 해소 가능한 문제라면 고정 29대 실험에서 개선된 것으로 인정하지 않는다.

위 세 항목은 현장 증거에 기초한 본 보고서의 검증 가설이다. SAP의 운송 자원 및 배정량 관리, Oracle의 제약을 고려한 공급자·장비 할당은 이 가설을 구현할 실무 표현법을 제공한다. 출처: SAP Learning, Carrier Selection(발행일 not found), https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/carrier-selection ; Oracle Transportation Management 26B, https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm .

**현재 결정할 수 없는 수치:** Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg의 실제 U/A별 차량 점유율, 전용/예비차량 구성, 전환 비용, 실제 최소 서비스율, 동일 29대·동일 장부의 동시 개선 수치 = not found. 아래의 사례 수치와 시간창 계산은 이를 대신하는 실측값이 아니다.

### 증거 수준

| 표기 | 의미 |
|---|---|
| [법·표준·계약] | 법령, 공개 표준·권고 또는 OEM 구매조건에서 확인된 사항; 각 적용 범위 및 판본을 구분 |
| [현장 보고] | 기업/운송사/협회의 보고값 또는 실무자 인터뷰. 인과효과나 독립 검증과 동일시하지 않음 |
| [벤더 기능] | 문서화된 기능; 해당 회사가 실제로 사용하거나 일정한 성과를 얻는다는 증거와는 다름 |
| [프로젝트 내부] | 사용자 제공 맥락 또는 00-PROJECT-BRIEF.md의 잠정값; 공개 URL not found |
| [자체 유도/제안] | 실무 기능을 TAKT에 적용하기 위한 모델·시험·계측 설계. 인용처가 이 수식을 표준으로 규정했다는 뜻이 아님 |
| [not found] | 요청 증거를 확보하지 못함. 존재하지 않는다는 단정이 아님 |

## 1. 기존 보고서와의 관계, 조사 경계

기존 보고서를 GitHub master에서 직접 읽었다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md (열람 시 blob SHA 179b2509f06f8efe3d38921bfd276f094d84ebe4). 기존 보고서 §3–6은 M/M/c, M-model, 그래프, 학술 논문의 수치, 인간 서버 효과 및 29대 합성 DES를 이미 포함한다. 이를 재작성하지 않는다. 기존 보고서의 60틱 전환시간은 임의의 실험 가정이고 실측값이 아니며, 해당 toy 비용은 실제 공장 장부와 다르다. 이번 신규 기여는 표준의 운영 요구, OEM 및 운송사 사례, 벤더 데이터/제약, 실무 KPI 및 시간창별 예비용량 검산이다.

제시된 출발 자료는 서지 및 연구의 적용 범위만 재확인했다.

| 저자·연도·발행지 | 확인 및 현장으로 옮길 때의 제한 | 원문 URL |
|---|---|---|
| Ping Cao, Shuangchi He, Junfei Huang, Yunan Liu (2021; 온라인 2020), Operations Research 69(6), 1866–1885, To Pool or Not to Pool | 학술적 음성 풀링 결과는 대규모 과부하와 이탈 가능한 고객, 대기목표에서 도출됨. 출판사 검색 노출 초록 및 저자 소속기관 서지 확인. 직접 열기 cache miss. 트럭의 외생 작지 취소를 정당화하지 않음 | https://pubsonline.informs.org/doi/10.1287/opre.2019.1976 ; https://research.cuhk.edu.hk/en/publications/to-pool-or-not-to-pool-queueing-design-for-large-scale-service-sy-2/ |
| Jinsheng Chen, Jing Dong (2024), Queueing Systems 108, 415–474, Managing Flexibility | Columbia 저자 원문 열람. 비용 또는 효율 차이가 있는 유연 서버와 도착률 불확실성을 다룬다. 실제 운송 슬롯·도크·운전자 계약에 바로 대응하는 보편적 대수 비율은 아님 | https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf ; https://doi.org/10.1007/s11134-024-09926-x |
| Benjamin Legros, Oualid Jouini, Yves Dallery (2015), International Journal of Production Economics 159, 192–207, A flexible architecture for call centers with skill-based routing | 비대칭 서비스·워크로드·교차교육 비용의 중요성. 출판사 검색 노출 초록 확인, 직접 열기 403. 실제 자동차 운송의 정시목표·차량 자격표는 아님 | https://www.sciencedirect.com/science/article/pii/S092552731400303X ; https://doi.org/10.1016/j.ijpe.2014.09.025 |

이번에는 자동차 표준 발행기관의 공개 안내·FAQ, BMW 계약 원문, Volkswagen 운송 EDI 자료, SAP/Oracle/AnyLogic/Google 공식 문서, Eurostat/ATRI와 기업 사례를 중점 검색했다. 전체 표준 원문이 유료인 경우 공개 개요·FAQ 이상의 조문은 주장하지 않는다. 일부 사이트는 직접 열기가 차단되어 검색에 노출된 공식 문서 본문 범위만 사용했다. PDF의 경우 IATF FAQ, MMOG/LE 및 Penske의 페이지 이미지도 확인했으나 BMW, VW, Chen–Dong, Eurostat 페이지 이미지 조회는 cache miss였다. 해당 수치와 조항은 열람된 추출 원문 텍스트 기준이다.

## 2. 표준·권고·고객별 운송 요구사항

### 2.1 공급 연속성과 예외 대응: 무엇이 표준이고 무엇이 설계 선택인가

| 문서(발행기관/판본/발행지) | 확인한 내용 | TAKT의 구체적 적용 | 출처 URL |
|---|---|---|---|
| IATF 16949:2016, §6.1.2.3, IATF FAQ 29(2022-05 개정), p.27 | 고객 요구 및 생산 유지를 위한 리스크 분석, 비상계획, 필요한 통지, 대체수단, 정기적 시험 및 유효성 검토 | 예비군을 단지 숫자로 등록하지 말고 트리거, 실행가능성, 복구 시각, 시험 증거를 등록. 실제 고객별 요구도 유지 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf |
| AIAG & Odette, Global MMOG/LE v6, 2023-03, Introduction and Instructions | §3.2 용량계획, §4.4 및 §6.6 운송, §6.9 공급망 회복탄력성 등 평가 영역 | 정상 노선 능력/예외 능력/공급사와의 통신/검증 이력을 따로 기록. 인증규격과 자기평가 지침을 혼동하지 않음 | https://www.odette.org/mmognp/mmog_introduction_v6.pdf |
| AIAG & Odette, Compare V5/V6, 2023-03, 1.7.2 및 6.9.1.2 | 운송 등을 포함하는 공급 중단 리스크와 대체계획, 정기 시험·교훈·정상 복귀 및 공급사 대책 | 공유 예비군 투입 후 복귀 조건까지 실험. 통신 두절도 대체 운송과 별도 스트레스 항목 | https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf |
| VDI 3633 Blatt 1, 2014-12, VDI 지침 Fundamentals | 물류·자재흐름·생산 시뮬레이션 연구의 준비·실행·평가 기본 틀 | 실험 목적, 판, 입력, 유효 범위, 결과 판단을 명시 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| VDI 3633 Blatt 13, 2023-02 공개 초안, V&V | 데이터, 모델, 결과의 정확성과 의도한 목적 적합성에 대한 확인 방법의 범위를 설명 | 큐/차량 보존 단위시험과 실제 물류 목적에 대한 타당성 검증을 구분. 공개 초안을 최종 발효 규정으로 인용하지 않음 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| ISO 22400-1:2014, ISO, MOM KPI 개념 및 용어(2025 확인) | IEC 62264-1의 제조운영관리 맥락에서 KPI 정의·구성·교환·활용을 위한 틀 | 각 지표의 이벤트 경계, 단위, 분모를 명시하고 OTIF와 차량 가동률을 별개로 유지 | https://www.iso.org/standard/56847.html |

[법·표준·계약의 한계] 위 자료들은 임의의 차량 비율이나 목표 대기시간을 규정하지 않는다. 29대 중 3대 또는 10%를 예비차로 두라는 ISO/IATF/VDA/VDI/SAE/ASTM/SEMI 조문, U/A 분류의 공식 코드, 공장별 허용 공차율·라인 정지 비용표, 운송용 공유풀 최적화 표준: not found. ISO 22400-1의 공개 개요는 우리 작지 OTIF의 공식 인증 근거가 아니다. SAE·ASTM·SEMI의 범용적인 기술규격을 이 차량 풀 경제성의 근거로 억지 인용하지 않는다.

[현장 보고] AIAG 공식 안내는 MMOG/LE 시행 공급사의 개선 사례에서 재고 최대 60%, 긴급 고비용 운송(premium freight) 최대 85%, 진부화 자재 최대 80% 감소를 언급한다. 기간·기준선·표본수·통계적 통제조건은 해당 안내에서 not found. 이 수치는 평가·프로세스 개선의 복합 성과이지 차량 풀 분할만의 효과가 아니다. 출처: AIAG, MMOG/LE 안내, 발행일 not found, https://www-bonnie.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline .

### 2.2 OEM의 납품 일정과 실제 실행

[법·표준·계약] BMW Group, International Terms and Conditions for the Purchase of Production Materials and Automotive Components, 문서판 2022-12-01, §3.3–3.5, §4.1–4.3 및 p.6. 계약·발주·일정에서 지정되는 경우 적시 또는 지정 순서 납품을 요구하고, 납기/수량 불일치 가능성을 알면 시정 및 구매자 통지를 요구한다. 출하 준비 통지는 원칙적으로 VDA 4933을 사용하며, 특정 Incoterm 조건에서는 VDA 4945/IFTSTA도 언급한다. 손해배상 조항에는 별도의 적용 조건이 있다. TAKT 지각비용 요율의 근거로 직접 환산하지 않는다. 출처: https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf .

[자체 제안] 상류 U/A 조립만으로 서비스의 엄격도를 결정하지 않는다. U라도 조립 라인에 임박한 상류 부품이 중요할 수 있으며 A라도 창고 보충 작업일 수 있다. 두 클래스에 서비스모드(JIT, JIS, 정규 루프, 기타), 물류 필요시각, 제조 작지 납기와 도크 시간창을 별도 속성으로 둔다. 고객 계약은 법적 주행 가능성과 별개의 제약이며, 본 실험에서는 기존 조건을 보존한다.

### 2.3 운전시간과 안전

[법·표준·계약] EU Regulation (EC) No 561/2006, 통합본 2024-12-31, Art. 6–8: 원칙적인 일일 운전 9시간(예외 존재), 연속 4.5시간 운전 후 휴게 45분, 정규 일일 휴식 11시간 등 규정. 적용대상·예외 및 주간 제한은 별도 확인해야 한다. https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

[프로젝트 내부] 30초/틱, 540·1080·90·1320틱 모델 값은 위 원칙값 환산과 일치하나 전체 규정 구현을 입증하지 않는다. EU 이외 판은 기존 적용 법·규칙을 변경하지 않는다. 실제 국가별 운전자/차량 구분 및 규칙 구현의 완전성: not found. [제안] 풀 변경, 예외 배차, 차량 재배치가 운전자 이력을 초기화하거나 적재·주행·휴식을 강제 선점하지 못하게 한다. Oracle Driver Repositioning 문서는 특정 재배치 액션에 호환성 검사 생략이 있음을 명시하므로, 벤더 액션의 존재와 법적/물리적으로 안전한 실행을 동일시하면 안 된다. Oracle 26C, https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/driver/driver_repositioning.htm .

## 3. 현장 사례: 전용화와 공동화가 모두 나타나는 이유

### 3.1 자동차 공급망의 수치 및 반례

| 사례·기관·발행지/연도 | 공개 수치와 운영 방식 | X007에서 읽을 것 / 읽지 말 것 | 출처 URL |
|---|---|---|---|
| BMW Leipzig, Barbara Haubner, BMW Group PressClub, 2024-10-18 | 배터리 생산 자재를 물류 창고에서 생산동으로 운반하는 전기 트럭 2대; 왕복 8 km, 차량당 하루 최대 12왕복, 3교대 운영 | 반복 노선·특정 자재에 실제 차량이 배정되는 사례. 전용 2대가 공용 2대보다 저렴/정시라는 실험은 아님. 운행 횟수로 평균 서비스시간을 역산하지 않음 | https://www.press.bmwgroup.com/global/article/detail/T0445733EN/lower-emissions-transport%3A-electric-trucks-for-electric-components?language=en |
| BMW Regensburg–Leipzig / Elflein, MAN Truck & Bus, Legendary route – all-electric, 발행일 not found | 운송사 설명: 두 공장 사이 각 방향 하루 25회 운행, 시험차로 전기 트럭 실증 | 방향별 정규 노선 수요가 크다는 사례. 25회는 차량 25대가 아니고, 다른 운송사까지 포함한 총수요도 아님 | https://www.man.eu/corporate/en/newsroom/stories/legendary-route-all-electric-178304.html |
| Škoda, 물류 책임자 Jiří Cee 인터뷰, Automotive Logistics, 2015 | 고물량 체코 공급사 거리 5–10 km, 많은 공급사가 25 km 반경; Mladá Boleslav의 JIS 시트 공급사 중 하나는 약 5 km, 별도 전담 JIS 제공자; 한편 그룹 공동 집하 및 용량 시너지 활용; 루마니아 장거리 JIS 사례 약 970 km | 동일 조립 클래스 안에서도 거리·서비스 특성 이질적. 전담 서비스 계약과 그룹 공동운송이 공존. 2015년 상황이며 현재 차량 풀 규모·정시율은 not found | https://www.automotivelogistics.media/supply-chain/skoda-simply-clever-logistics/211927 |
| Toyota 북미/VASCOR, Glenn Uminger·Jim Brutsman 인터뷰, Inbound Logistics, Driving Efficiencies in Automotive Logistics, 발행일 not found | 두 8시간 교대 동안 24개 발주 기회; 한 번에 40분 분량이라는 운영 예; VASCOR 375 tractor, 580 drivers, 계획 시각 기준 15분 이내 운영 평가; 월 단위 밀크런 제공, 예외 즉시 통지 | 시간창·예외 제어의 실제 예. 일본 Mikawa 실측치가 아니며 현재 운영목표라고 단정하지 않음. driver와 tractor는 다른 자원 | https://www.inboundlogistics.com/articles/driving-efficiencies-in-automotive-logistics/ |
| Ford / Penske Logistics, 사례 PDF(발행연도 not found), p.1–2 | 공장별 운영에 중복·부분 적재 및 교차 노선 문제가 있었다고 보고. 10개 ODC를 통해 중앙화; 하루 약 1,200대분의 트레일러 이동, 대부분 적재용량 95%, 공장 재고 15% 감소 | 분산 전용화에 대한 실무적 음성 증거. 중앙화·집하·공급사 교육 등 동시 변경이며 U/A 차량 풀만의 인과효과 아님. 적재용량 95%는 차량 시간 가동률 아님 | https://www.penskelogistics.com/pdfs/01_ford_case_study_updated.pdf |
| General Motors / Ryder System, 2024-06-13 Investor Day, slide 47, SEC Exhibit 99.2 | 40개 초과 제조거점, 10억 달러 초과 관리 운임을 포함한 북미 인바운드 물류 서비스 소개; 전용운송, 운송관리, 노선설계, 크로스도킹 및 회수용기 관리가 함께 제공됨 | 전용운송과 중앙관리 서비스가 양립함. 외부 운송계약 규모와 TAKT 내부 차량 수를 혼용하지 않음. 동일 차량 수의 개선률 not found | https://www.sec.gov/Archives/edgar/data/85961/000008596124000125/ryder2024investorday_fin.htm |
| Jaguar Land Rover / DHL, MHL News, 2009, 업체 발표 인용 | FTL·밀크런·혼적을 중앙 control tower로 운영; 시행 후 공급망 효율 10% 초과 개선이라고 업체가 보고 | 통합 관제와 서로 다른 운송수단을 병행하는 사례. 효율 산식·대수·비교 기간·독립 검증 not found. 장부 비용 절감률로 대입 금지 | https://www.mhlnews.com/global-supply-chain/article/22045678/jaguar-pan-european-inbound-contract-to-dhl |

자료의 성격은 BMW 보도자료·SEC 공개 기업 발표·물류업체 자체 사례 및 업계 매체에 실린 책임자 인터뷰이다. 임의 배정이나 동일 조건의 짝 비교가 없으므로 수치는 해당 사례의 공개 보고값에 한정한다. 일부 사례의 발표 시기가 오래된 점도 명시한다. 위 Škoda의 70% 등 다른 수치는 완성차 출하에 관한 것이므로 인바운드 차량 비율로 사용하지 않았다.

### 3.2 특수 차량과 보편 차량의 차이

[현장 보고] BMW의 2026-07-24 기업 기사에는 Leipzig·Regensburg의 지역 내 전기 부품 운송과 더 길고 예측하기 어려운 노선에 대한 range extender 시험을 구분한다. 약 600 km Berlin–Munich 운송 시험은 장거리 시험이지 Leipzig 내 셔틀과 같지 않다. 출처: BMW Group, Production News, https://www.bmwgroup.com/en/news/general/2026/new-electric-trucks.html .

[제안] 차량을 전용이라고 부르는 사유를 다음 세 가지로 분류한다.

1. **물리/계약 전용:** 적재 장비·차종·화물·도크·노선계약 또는 운전자 법적 자격 때문에 다른 작업은 불가하다. 전체 공용 팔에도 이 제약을 유지한다.
2. **일정 전용:** 반복 루프의 예약을 보존하기 위해 다른 작업을 제한한다. 현재 위치·복귀가능시간이 맞으면 예외를 허용할 수 있다.
3. **정책 전용:** 물리적으로 모두 가능하나 배차 규칙이 U/A 소속을 부여한다. 이것이 주 실험에서 변경할 변수이다.

이 구분은 SAP TM의 resource/qualification/incompatibility와 현장 전용 노선 사례를 바탕으로 한 자체 용어이며 공인 U/A 분류가 아니다. 출처: https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/bad5555bf8d042069b1ed7927e6e59e7.html ; https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/using-conditions-and-incompatibilities_cdf2063c-0fde-4b65-a8d8-9285c1a94b8a .

### 3.3 긴급 운송의 범위를 혼동하지 말 것

[현장 보고, 서비스 소개] 루마니아의 Ryder Logistics(미국 Ryder System과 동일 기업이라고 전제하지 않음)는 정규 JIT/JIS 노선, 중요한 흐름의 예비 차량, 밀크런, 공장간 정기 노선, 라인 정지 위험의 긴급 운송을 별도 서비스로 소개한다. 실제 예비대수, 응답시간 분포, 실제 동일 fleet 비교는 not found. 직접 열기 실패로 공식 사이트의 검색 노출 본문만 사용했다. 출처: https://ryder-logistics.ro/en/industries/automotive-transport .

[자체 제안] F는 기존 29대 안의 공유 예비군이다. 외주 긴급차·스팟 운송·항공 대체·추가 운전자·증차·안전재고 증설은 실제로 검토할 수 있는 다른 레버이지만 이번 비교에서 모두 고정한다. 별도로 검증할 때만 ALT-EXT라는 실험명으로 구분하고 신규 외주 요율·용량·법규를 명시한다. 단일 정규 루프에 내부 예비차를 대입하는 것과 별도 시장에서 차를 사오는 것은 동일한 pooling이 아니다.

## 4. 운송관리 벤더를 통해 정의하는 현장 모델

### 4.1 벤더 기능 교차표

| 벤더 및 문서 | 확인된 기능 | TAKT 매핑 및 경계 |
|---|---|---|
| SAP S/4HANA TM, 2025 FPS02 문서, Incompatibilities: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/8ba9663c23fe4930b93e6e594069a754.html?locale=en-US&version=LATEST | 화물-자원, 화물-화물, 차량-도크/장소, 운전자 자격의 호환성을 계획에 반영 | physicalEligibility와 poolPolicyEligibility 분리. 제한 사유를 코드로 저장. 검색 노출 공식 본문 사용; 직접 페이지의 읽기 가능한 줄 없음 |
| SAP TM 9.6 FPS02 Vehicle Resource: https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/bad5555bf8d042069b1ed7927e6e59e7.html | 단일 차량 또는 동질 그룹, 적재능력 최대 8차원, 교대 기반 가용성, 고장/자격/장비 | 차량 ID·용량·교대·정비 속성. 8차원은 제품 기능이지 권장 차원 수가 아님 |
| SAP Learning Carrier Selection: https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/carrier-selection | 노선·기간·운송수단별 최소/최대 약정 용량과 소비된 용량; 예시로 매일 2대, 특정 요일 5대 등 가변 약정 | 시간 버킷별 정상 약정 및 예외 여유. 이 2/5대는 교육 예시이며 실무 기준 아님. 같은 차량을 복수 노선에 중복 약정하지 않음 |
| SAP S/4HANA TM, Using Conditions and Incompatibilities: https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/using-conditions-and-incompatibilities_cdf2063c-0fde-4b65-a8d8-9285c1a94b8a | 수동/자동 계획 등 적용 영역과 무시·경고·금지 수준 구분 | 운전자/도크/적재 금지는 hard, 홈 풀 선호는 soft, 예외 승인 정책은 별도 상태 |
| Oracle OTM 26B, Service Provider Assignment and Resource Management: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm | 장비 가용성과 계약 약정에 따른 할당; 운송비·시간·품목·여정 제약, 복수 shipment의 연관 고려. 선행 consolidation 결정을 유지한 채 배정 | 투어 묶음 생성과 차량 배정 단계를 분리. 고정 29대 실험에서 투어 묶음을 임의로 바꾸지 않음 |
| Google Route Optimization API, Route plan lifecycle: https://developers.google.com/maps/documentation/route-optimization/route-plan | allowedVehicleIndices, loadLimits, timeWindows, routeDurationLimit, breakRule | U/A/F eligibility와 별개 물리 자격, 적재, 시간창 및 휴식의 표현법. 공식 문서 검색 노출 본문 확인; 직접 열기 cache miss. 미배정/스킵 기능으로 수요 삭제 금지 |
| Google OR-Tools, Resource Constraints: https://developers.google.com/optimization/routing/cvrptw_resources | 차량 경로와 적재/하역 도크 2개 동시 사용 제약의 공개 코드 예제 | 공용차가 많아도 도크 병목이면 실제 처리량이 증가하지 않는 음성 검증. 예시의 2개 도크는 우리 실측값 아님 |
| AnyLogic, ResourcePool·Seize·Service 공식 도움말: https://anylogic.help/library-reference-guides/process-modeling-library/resourcepool.html ; https://anylogic.help/library-reference-guides/process-modeling-library/seize.html ; https://anylogic.help/library-reference-guides/process-modeling-library/service.html | 유한 이동 자원, 홈 위치, 속성 기반 선택, 거리·등급, 대기 및 비선점 등 제어 | 공용 차량 ID의 원자적 seize/release를 구현. 검색 노출 공식 도움말을 사용했으며 일부 직접 열기 403/cache miss. 자동 경로 충돌·도로 법규 검증까지 제공한다고 단정하지 않음 |

벤더 문서에 나온 운송약정은 트럭의 실제 동시 서비스 능력과 다른 단위(건수, 중량, 부피, 기간별 할당)일 수 있다. [자체 제안] 배차 시 두 계층을 함께 차감해야 한다. 약정 한도는 shipment 단위, 차량 점유는 고유 ID와 시간구간 단위로 검증한다. TMS에 외부 업체가 여러 개 등록되어 있어도 실제 차량이 같은 차량일 수 있으므로 동일 차량에 대한 중복 카운트는 허용하지 않는다.

### 4.2 실시간 초과수요 정보의 표준적 계보

[법·표준·계약] VDA 4984 v3.0(2022-03)은 OEM→공급사 및 공급사→하위 공급사 납품일정 EDI에 관한 권고이다. VDA 4987 및 4945의 공식 안내 제목은 v3.2 2026-10으로 표시되며 각각 출하 통지 및 운송 상태정보의 전송을 다룬다. 제목/공개 설명 이외 ZIP 전체 세그먼트 검토는 not found(두 페이지 직접 열기 cache miss). 출처: VDA, https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.2-2026-10--replaces-vda-4913- ; https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 .

Volkswagen Konzernlogistik의 2023 EDI 전환 안내 p.8에는 다음 메시지의 흐름이 제시된다. 출처: https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf .

| 원문에서 확인한 업무단계 | 권고 ID | 제안 이벤트 |
|---|---|---|
| 고객 수요 일정/전망 | 4984 | demand_schedule_versioned |
| 공급사 계획 운송 주문 | 4933 T1 | transport_requested |
| 운송 주문/확인 흐름 | 4933 T1–T4 | transport_confirmed / amended (세부 T2–T4 필드 직접 매핑 not found) |
| 출하 통지 | 4987 | shipment_dispatched |
| 운송사의 수송 중 이벤트 | 4945 | transport_status |
| 목적지 수령 | OEM 수령 처리 | goods_received |

[벤더/표준 기능] GS1 EPCIS 2.0은 사업 과정의 물체·시간·장소·맥락 및 조건을 기록하는 가시성 이벤트 표준이다. 공식 설명: GS1, 2025-05-30, https://support.gs1.org/support/solutions/articles/43000755325-what-is-electronic-product-code-information-services-epcis- ; GS1 EPCIS 표준 https://www.gs1.org/standards/epcis .

[제안] 위 업무 메시지를 시뮬레이터가 표준 전체를 구현해야 한다는 뜻으로 받아들이지 말고, 운송 요청/계획/출하/상태/입고를 혼동하지 않는 이벤트 계약으로 변환한다. 계획 정보는 사실과 구분하여 버전 및 시각을 보존한다. 내부 stock에 lot identity가 없다는 프로젝트 조건을 바꾸지 않는다. 운송의 requestId·tourId·truckId·품목 수량 참조는 계측 ID이지 생산 재고에 실물 로트 추적을 새로 부여한 것이 아니다.

필수 필드(자체 설계):

| 그룹 | 필드 |
|---|---|
| 주문·약정 | demandId, transportRequestId, tourId, dueTick, needAtTick, plannedPickup/DeliveryWindow, supplyMode, class(U/A/mixed), planVersion |
| 적격·위치 | truckId, driverId(별도 자원인 경우), homeGroup, hardEligibilityReason, policyEligibilityReason, location, load, confirmedTourId, legalAvailableAt |
| 상태 정보 | eventTick, observedTick, receivedTick, estimatedArrival, estimatedReadyAt, dockSlotId, confidence/status, ETA source |
| 예외 상태 | riskRaisedTick, overflowRequested, reservationOwner, accepted/rejected, rejectionReason, overflowReleased, returnPlan |
| 완료·검증 | actualPickup, actualArrival, unloadComplete, goodsReceiptTick, originalWorkOrderClose, legalViolation, blockedWorkOrder, inputHash |

시간의 단위는 tick(30초), 실제 외부 로그는 UTC 또는 오프셋이 있는 시각과 함께 변환 규칙을 기록한다. 정보 지연 A_v(t)=t-observedTick_v [틱], 전송 지연 L_v=receivedTick_v-eventTick_v [틱]으로 정의. 미래에 수신될 사건을 미리 사용하지 않으며, 동일 시점에 만료 상태를 일관되게 처리한다. 실제 자동차 현장 상태 갱신 SLA의 공통 표준값, 우리가 사용할 갱신 주기/최대 허용 정보나이의 최적값: not found. 30초 시뮬레이션 tick은 실제 관제 데이터가 30초마다 갱신됨을 보장하지 않는다.

## 5. 병렬 서버 모델의 실무 표현 및 초과수요 게이트

이 절은 본 보고서 자체 유도. 기존 X007의 정상상태 병렬서버 및 M-model 식의 반복 대신, 현장 일정·노선·도크를 갖는 유한 시간창 버전으로 일반화한다. 모델링 근거: SAP TM 약정 https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/carrier-selection ; OR-Tools 시간창/도크 https://developers.google.com/optimization/routing/cvrptw_resources ; Chen & Dong 2024 https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf .

### 5.1 자격 그래프와 시간 자원

U는 상류 부품공장 및 상류 공정 사이 자재 보급, A는 최종 조립 목적지 보급. 작업은 운송요청 또는 실제 투어이고 작지는 별도의 제조 주문이다. 혼합 투어는 기존 허용 규칙을 유지하고 필요 자격의 교집합을 요구하도록 사전 명시하되 임의로 제거/분절하지 않는다. 공급모드와 U/A는 독립 속성이다.

| 요청 | U 전용 | A 전용 | F 공유 |
|---|---:|---:|---:|
| U | 1 | 0 | 1 |
| A | 0 | 1 | 1 |

$$n_U+n_A+n_F=29,\quad n_g\in\mathbb Z_{\ge0}.$$

위 행렬은 정책 자격 P의 최대 가능성일 뿐, 실제 물리 자격 E_{vj}(t)는 장비·현재 위치·도크·적재·시간창·운행법·확정 일정의 조건에 따라 변한다. 기존 법규, 계약 및 자원 제약이 허용할 때만 E=1. E와 P를 AND 연산하여 배차한다.

각 후보 j의 배차 시작 틱 s 및 차량 v에 대해 x_{vjs}∈{0,1}, 점유 집합 I_{vjs}를 둔다. 이 점유에는 이동·정차·하역 등 다음 가용 시각까지의 실제 점유 구간을 넣으며 이미 휴식과 중첩된 시간을 두 번 더하지 않는다.

$$
\begin{aligned}
&\sum_{j,s:t\in I_{vjs}}x_{vjs}\le1 &&\forall v,t,\\
&x_{vjs}\le E_{vj}(s)P_{vj}(s),\\
&\sum_{v,j,s:r\in R_j}x_{vjs}\le1 &&\forall r .
\end{aligned}
$$

R_j는 후보 투어 j가 포함하는 상호 배타적 운송요청 집합. 여러 후보가 하나의 요청을 포함하면 중복 예약을 금지한다. 분할 배송이 기존 엔진에서 가능하다면 동일 요청의 수량 단위 또는 분할 ID로 위 제약을 대체하되 요청량 보존을 강제한다. 계획 시작 시 E=1이어도 미래 점유와 다른 예약이 충돌하면 불가하다.

도크 d의 동시 능력을 b_d(t)[슬롯]라 하고 해당 도크 사용구간 J_{vjds}를 두면

$$\sum_{v,j,s:t\in J_{vjds}} x_{vjs}\le b_d(t).$$

정확한 도크 제한은 기존 엔진 유지. 운전자·트레일러가 차량과 별도 자원이라면 같은 방식의 보존 제약을 추가한다. 사용 가능한 일감 자체가 부족하다고 안전 제약을 무시하지 않는다.

### 5.2 현장의 병렬 서버 용량 절단: 명목 대수에서 실가용 시간으로

시간창 B=[t,t+L), L[틱], 차량 v의 합법적으로 투입 가능한 시간 T_v(B)[차량-틱]. 알려진 확정 점유와 법적 불가시간을 제외한 가용 구간 길이로 계산한다. C_g(B)=Σ_{v∈g}T_v(B), 단위 차량-틱. 점유를 뺀 경우 남은 미약정 작업량만 분자에 넣는다.

각 클래스의 작업량 w_i(B)=Σ_{j∈Q_i(B)} S_j^0 [차량-틱]; S_j^0는 기준 물리 조건에서 예정된 소요시간. 같은 자재 요청에 대한 대체 투어의 합산 금지. 클래스별 처리시간 또는 차량 능력이 다르면 그룹별 S_{ig} 또는 개별 후보 점유로 계산한다. 동질 작업량이며 재배치·도크 추가 제한을 잠시 무시하는 유체 근사에서:

$$
\begin{aligned}
e_U&=(w_U-C_U)^+,\quad e_A=(w_A-C_A)^+,\\
e_U+e_A&\le C_F,\\
w_U+w_A&\le C_U+C_A+C_F.
\end{aligned}
$$

위 조건은 각각 부족분을 공유군 한 번으로 충당할 수 있는지와 전체 용량의 필요조건을 나타낸다. 공유가 U에도 C_F, A에도 C_F로 동시에 독립 할당된다고 계산하면 중복이다. 할당량 y_{UF},y_{AF}에 y_{UF}+y_{AF}≤C_F를 강제한다. 각 클래스 전용 우선 충당 후 부족분을 공유로 넘기면 동질 유체 모형에서는 충분조건도 된다. 실제 운송의 불가분 투어·지리·마감·도크·작지 의존에는 충분하지 않다.

한 예비차가 1시간 휴식으로 120틱 점유되면 다른 조건이 동일해도 해당 시간창의 T_v가 감소한다. 따라서 계획 시 n_F=3이어도 실제 투입 가능 대수는 0일 수 있다. (시간 단위 환산 및 자체 유도.)

단일 클래스에서 지수 도착/서비스, 동질 c대, FCFS, 무이탈, 안정 정상상태라는 특수 기준은 기존 보고서 §3.1의 Erlang C를 그대로 재사용한다. 이때 \rho=\lambda/(c\mu)<1이고 E[W_q]=C(c,\lambda/\mu)/(c\mu-\lambda), 단위 tick, λ[건/틱], μ[건/(대·틱)]. 목표 d[틱]의 대기 서비스 수준은 1−C exp(−(cμ−λ)d)이다. 출처(분석식): NPTEL https://archive.nptel.ac.in/content/storage2/courses/117103017/module3/lec2/1.html ; 기존 X007 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md . 실제 8.6일 판은 정상상태·지수 서비스 가정이 성립한다고 보지 않는다.

### 5.3 노선 재배치 비용 및 현장 KPI

[제안] 차량 v의 출발지 접근시간 τ_empty(v,j), 도크 대기 τ_dock(v,j), 적재/하역 τ_handling(v,j), 적재 운행 τ_loaded(v,j), 기타 독립 점유 τ_other. 이들이 중첩되지 않는 상태들로 분해되면 점유시간:

$$S_{vj}=\tau_{empty}+\tau_{dock}+\tau_{handling}+\tau_{loaded}+\tau_{other}.$$

새 운송 제안이 만들어내는 기존 장부 비용 변화는 재배치에 필요한 추가 거리/시간뿐 아니라 잃은 다음 정규 운송의 기회비용을 포함하는 비교로 판단한다.

$$
\Delta C_{vj}=C_{\text{do}(v,j)}-C_{\text{hold}(v,j)}
$$

동일 정보상태·비교 구간·외생 입력의 원래 장부 차이. 차량 비용 증분이 이미 이 값에 포함되었다면 별도의 재배치 요율을 또 더하지 않는다. 미래 작지 납기를 알고 있더라도 미래 난수 및 실제 미래 완료시각은 알 수 없다. 원칙 근거: Oracle 제약 기반 배정 https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm ; Google VRPTW https://developers.google.com/optimization/routing/cvrptw_resources .

### 5.4 운영형 임계값: 예약된 루프 보호와 초과수요 해제

[자체 제안] 각 요청 j의 유효 마감 d_j^eff는 기존 모델의 자재 필요시각과 도크 시간창 등 확인 가능한 운송 마감으로 구성한다. 불명확한 경우 무한 마감으로 만들어 위험을 감추지 말고 unknown으로 표기한다. 전용 차량만으로 예측한 입고 \widehat a_j^D, 공유 차량 v로 예측한 입고 \widehat a_{vj}^F. 입고 시각은 단순 도착이 아니라 기존 재고가 실제 증가하는 이벤트를 기준으로 한다.

$$
L_j^D=\widehat a_j^D-d_j^{eff},\quad L_{vj}^F=\widehat a_{vj}^F-d_j^{eff},\quad G_{vj}=E[C_{\rm hold}-C_{\rm do(v,j)}\mid I(t)].
$$

L>0은 예측 지연(틱), G는 원래 장부 순편익 예상(비용단위). 전용이 없으면 \widehat a_j^D=+\infty, 물리적으로 가능한 F가 없으면 해당 후보 제외. 후보 F는

$$E_{vj}=1\ \land\ [L_j^D\ge h_i\ \lor\ e_i>\eta_i\ \lor\ R_j^{stop}=1]\ \land\ G_{vj}>g_i.$$

h_i[틱], η_i[차량-틱], g_i[비용단위]는 미검증 레버. R_j^stop는 기존 생산 재료 부족 위험 예측의 표시. g=0, h=0 등은 시험 후보이며 실무 최적값 not found. 양쪽이 경쟁하면 기존 동일 점수 또는 동일 기회비용 점수로 순위를 정해 원자적 할당한다. \widehat a^F가 늦더라도 손실을 줄일 수 있다면 원래 장부 G로 판단한다.

정규 예약 보호: B 내 조립 F 예약량 r_A(B)≤C_F(B), 단위 차량-틱. U에 넘길 양 y_UF≤C_F−r_A, A가 쓰는 y_AF와 합도 C_F 이하. 예약 해제는 실제 A 부족 해소 및 미래 확정 점유와의 충돌 검사 후에만 한다. 예약은 추가 실물 차량이 아니며, 미사용 r_A도 가용성 제한의 원인으로 계측한다. F가 모두 점유되어 있고 현재 노선에 계속 운행할 법적 의무가 있으면 초과수요를 대기시킨다. 긴급성을 이유로 현재 투어를 중단하거나 운전시간을 초기화하지 않는다.

실행 상태 예: NORMAL → AT_RISK → OVERFLOW_REQUESTED → ASSIGNED / NO_FEASIBLE → DELIVERED → RETURN_TO_PLAN. 이 중 ASSIGNED는 고유 truckId, 시작·종료 예상, 예약 소비량을 확정하는 원자 사건이다. stale 정보가 임계치에 도달하면 마지막 알려진 상태만으로 무조건 재할당하지 않고 기존 계획을 유지하거나 검증된 안전한 대안을 선택한다. 임계치·실무 SLA not found. 비상계획의 시험·복귀 원칙: IATF FAQ https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; MMOG/LE https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf ; BMW 계약 https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf .

## 6. 산업 수치: 캘리브레이션 후보와 사용 금지 범위

### 6.1 공차·도크·비용

| 지표 / 기관, 연도, 발행지 | 수치 및 분모 | TAKT로 옮기는 방법 | 출처 URL |
|---|---|---|---|
| Eurostat, Road freight transport by journey characteristics, 2024 데이터, Statistics Explained(열람본 2026-06-29) | EU 전체 공차 vehicle-km 21.6%, 국내 운송 25.8%, 국제 운송 12.6%; 공차 거리/총 차량 거리 | 거리 지표를 별도 계산. 전체 도로화물의 조사값이며 자동차 inbound의 목표값이 아님 | https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=1340050819735328 |
| ATRI, New Research Documents Substantial Financial and Safety Impacts from Truck Driver Detention, 2024-09-10 | 2023년 고객 시설에서 2시간 초과 체류를 detention으로 보고; 조사 운전자 전체 정차의 39.3%, 업종에 따라 연 117–209시간; spot 시장 fleet 42.5% | 도크 대기시간·시설 체류시간을 기록. 2시간은 240틱 환산이지만 실제 도크 SLA가 아님. 미국 조사이며 실제 TAKT 도크 분포 not found | https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ |
| ATRI, 2026 Analysis of the Operational Costs of Trucking, 2026-07-15 발표(2025년 조사값) | $2.336/mile 전체 평균, 연료 제외 $1.854/mile | 실제 요율이 없을 때의 산업 범위 참고에 한정. 통화·비용 범위가 다르므로 기존 장부에 대입하지 않음 | https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ |
| Toyota 북미/VASCOR, Inbound Logistics, 발행일 not found | 계획 시간 기준 15분 이내 평가, 40분 분량 공급 예 | 15분=30틱, 40분=80틱은 단위 환산이며, 해당 목표는 운송 스케줄에 관한 사례; 작지 OTIF와 동일하지 않음 | https://www.inboundlogistics.com/articles/driving-efficiencies-in-automotive-logistics/ |

ATRI는 직접 원문 열기가 403으로 차단되어 기관의 검색 노출 보도자료 본문과 연구 주제 페이지 https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ 에서 확인한 범위만 인용했다. 세부 조사표, 표본별 신뢰구간, 자동차 부품 전용 노선별 분해: not found. Eurostat는 2024년을 명시적 비교연도로 채택했으며 최신 모든 연도를 전수 조사했다는 의미가 아니다.

공차율의 정확한 제안 정의:

$$R_{\rm empty,km}=\frac{\sum_v D^{empty}_v}{\sum_v (D^{empty}_v+D^{loaded}_v)}.$$

분모는 주행한 km이며 대기·휴식시간을 포함하지 않는다. 공차 회송/재배치 시간 비율은

$$R_{\rm empty,tick}=\frac{\sum_v T^{empty-drive}_v}{29H}.$$

분모는 전체 명목 차량-틱; 주행시간 분모로 한 비율도 별도 이름으로 계산할 수 있다. 두 수치의 단위와 분모를 섞지 않는다. 빈 회수용기를 실은 차가 통계상 공차에 해당하는지 정의를 고정하고, 실제 탑재 상태와 구별한다. 현장 기준 근거: Eurostat 위 문헌 및 Toyota 회수용기 인터뷰.

[프로젝트 내부] Leipzig의 빈 복귀 해제 실험에서 빈 복귀 시간 약 24.56%→거의 0%, 도크 대기 약 1.7배, OTIF +3.06%p, 총비용 +3.27%(구간은 0 포함), 15짝이라는 잠정 계측이 있다. 브리프의 공차시간 분모와 Eurostat 거리분모는 같지 않다. 이 결과는 풀 분할 효과가 아니며 차량 위치 전환을 줄여도 도크 병목이 악화할 수 있다는 별도 내부 신호이다. 출처: 제공 프로젝트 브리프 00-PROJECT-BRIEF.md(공개 URL not found), 기존 X007 §2.1 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md .

### 6.2 비대칭 및 음성 결과를 읽는 원칙

- Ford 사례에서 분산 운영의 중복과 낮은 적재 통합 문제가 보고되어 있으며, 이는 하드 분할의 위험 신호이다. 다만 동일 차량 수, 동일 업무 믹스, 동일 목표에서의 pooling 효과 추정값 not found. https://www.penskelogistics.com/pdfs/01_ford_case_study_updated.pdf .
- Škoda의 장거리 970 km JIS와 근거리 공급, BMW의 8 km 반복 왕복은 이질성을 실제로 보여 준다. 서로 다른 기업/노선 수치의 단순 평균으로 차량 서비스시간 분포를 만들지 않는다. https://www.automotivelogistics.media/supply-chain/skoda-simply-clever-logistics/211927 ; https://www.press.bmwgroup.com/global/article/detail/T0445733EN/lower-emissions-transport%3A-electric-trucks-for-electric-components?language=en .
- 공장별 두 클래스 도착률, 변동계수, 동시 피크의 상관, 지연목표별 정시율, 재배치 비용을 통제한 실증 및 동일 대수에서 부분 전용군이 완전 공용을 이긴 음성 pooling 실험: not found.
- 인간 서버에 대한 연구의 노력 선택·업무 소유감·이탈률을 자동 배차 코드에 이식할 근거: not found. 기존 X007의 인간 서버 연구 결과는 재인용하지 않고 구분만 유지한다. 실제 트럭은 운전자와 차량이 별도일 수 있다는 VASCOR 인터뷰 및 Oracle 재배치 기능에 근거하여, 작업자의 개별 재량 효과가 별도로 모델링/검증될 때만 추가한다. https://www.inboundlogistics.com/articles/driving-efficiencies-in-automotive-logistics/ ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/driver/driver_repositioning.htm .

## 7. 공개 구현 및 분석 벤치마크

| 공개 자료, 발행기관·연도 | 가능한 재현/검증 | URL |
|---|---|---|
| AnyLogic, Process Modeling Library, Using resources(발행일 not found) | 하나의 유한 자원 집합, 대체 자원 목록을 우선순위대로 조회, Seize/Delay/Release. U/A 각각 전용+F 대체 목록을 지정하여 F 객체 공유. 동시에 두 큐가 같은 F를 잡지 못해야 함 | https://anylogic.help/library-reference-guides/process-modeling-library/using-resources.html |
| AnyLogic Seize 및 ResourcePool(발행일 not found) | 조건식에 따른 자원 선택, 가장 가까운 자원 또는 등급 선택, 수락할 요청이 없으면 유휴. 큐 경쟁·예약·비선점 조건 실험 | https://anylogic.help/library-reference-guides/process-modeling-library/seize.html ; https://anylogic.help/library-reference-guides/process-modeling-library/resourcepool.html |
| AnyLogic Bank Office tutorial(발행일 not found) | Source→Queue→Delay→Sink의 공개 기본 모의 예. U/A 두 Source와 하나/세 ResourcePool로 확장 가능; 정확한 자동차 M-model 제공을 주장하지 않음 | https://www.anylogic.help/online/tutorials/bank-office/1-creating-simple-model.html |
| Google OR-Tools Resource Constraints(발행일 not found), 개발자 예제 | 두 도크에 대한 cumulative 제약과 VRPTW 공개 코드. 위치·시간창·도크 용량을 따로 검증 | https://developers.google.com/optimization/routing/cvrptw_resources |
| SAP Learning, Carrier Selection(발행일 not found) | 교육용 고정/변동 운송량 약정 예를 단위 테스트에 사용. 동일 차량 29대의 실시간 점유 검증은 자체 구현 | https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/carrier-selection |
| Chen & Dong (2024), Queueing Systems | 두 클래스/세 풀 수치표와 모델, 기존 X007 §4–5의 분석 벤치마크를 재사용 | https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf |

AnyLogic 일부 도움말·튜토리얼은 검색 노출 공식 텍스트만 확인했다. 데모 실행 파일과 정확히 일치하는 공개 two-class M-model 완성 코드, 현장 두 클래스 시계열 및 동일 fleet paired raw runs: not found. 위 예제 다운로드·벤더 프로그램 실행은 하지 않았다. 아래 수치는 별도로 손으로 검산 가능한 자체 결정론적 fixture이며 외부 프로그램 실행 결과가 아니다.

### 7.1 신규 실무형 정확 검산: 시간창별 약정과 최소 예비군

목적은 실제 현장에 흔한 시간창/약정 표현에서 고정 대수와 공유를 중복 세지 않는지 검증하는 것. 근거의 형식: SAP transportation allocation 및 OR-Tools 시간창 예제 위 URL. 모든 수치와 부하 믹스는 **자체 시험 가정**이다.

두 개의 서로 독립된 한 시간창 시험을 정의한다. 각 창 시작 시 29대가 모두 자유롭고 동일하게 물리 적격, 한 대가 창 안에 한 요청만 완료 가능, 이동·재배치 손실 0, 총 26건, 창 종료까지 완료한 운송요청을 성공으로 집계한다. 두 창은 별개의 동일 초기상태 fixture로, 첫 창의 미완료 요청을 두 번째 창에서 삭제하는 실제 운영이 아니다. 각 창의 미완료 요청은 남겨 두고 해당 창의 서비스 실패로 집계한다. 이 간소화는 실제 법적 운행·도크·위치·공장 장부가 없는 명시적 분석 대안이며, 실제 법이나 수요를 변경한 운영 제안이 아니다. 비용/작지 OTIF로 해석하지 않는다.

p는 U의 평균 비중 목표, q=round_half_up(26p), 실제 평균 비중 q/26. 두 창에서 U는 q−3, q+3이며 A는 각각 26−U이다. 비중 목표 p={.20,.35,.50,.65,.80}를 시험 전에 고정한다. p별로 D=(round_half_up(29p), 나머지,0), M=(round_half_up(26p), 나머지,3), MF=(13,13,3) 고정 및 P=(0,0,29)를 대조한다. M의 전용 대수 합 26, 총 대수 29. 여기서는 각 창의 실제 수요를 보고 M을 바꾸지 않는다.

창의 요청량 d_U,d_A(건), 동질 단위용량일 때 최대로 정시에 처리할 수 있는 건수:

$$
N_{\rm ok}=\min(d_U,n_U)+\min(d_A,n_A)+
\min[n_F,(d_U-n_U)^++(d_A-n_A)^+].
$$

이는 전용군으로 충당하고 남은 두 큐를 공유 차량 한 번으로 충당하는 계산으로 정확한 상한이며 적격·동질·한 창 한 작업 조건에서 달성 가능하다. 전체 미처리 M_{\rm miss}=26−N_{\rm ok}. 이 수치는 지각 비용이 아니다.

| p 목표 | 두 창 U/A 수요 | D 배분 | M 배분 | P 정시 처리(건/52) | D | M | MF 고정 |
|---:|---|---|---|---:|---:|---:|---:|
| .20 | 2/24, 8/18 | 6/23/0 | 5/21/3 | 52 | 49 | 52 | 42 |
| .35 | 6/20, 12/14 | 10/19/0 | 9/17/3 | 52 | 49 | 52 | 48 |
| .50 | 10/16, 16/10 | 15/14/0 | 13/13/3 | 52 | 49 | 52 | 52 |
| .65 | 14/12, 20/6 | 19/10/0 | 17/9/3 | 52 | 49 | 52 | 48 |
| .80 | 18/8, 24/2 | 23/6/0 | 21/5/3 | 52 | 49 | 52 | 42 |

D는 49/52=94.23%, P와 M은 100%, MF 극단은 80.77%, 중간 비대칭은 92.31%. 이 수치의 출처는 위 자체 산식. 100%는 정상 운송요청 마감이지 제조 작지 OTIF가 아니다. 공용은 모든 창에서 M의 배정을 모방할 수 있으므로 M이 공용보다 더 나은 서비스·비용을 달성한다는 증거가 아니다.

추가 정확한 결과: 주어진 p에서 양쪽 피크를 모두 충당하려면 n_U+n_F≥q+3 및 n_A+n_F≥29−q. 이를 더하면 29+n_F≥32, 따라서 n_F≥3이다. M에서 n_U=q, n_A=26−q, n_F=3은 이를 만족한다. 2대 공유로는 이 특정 시험의 양쪽 피크를 하나의 고정 분할로 모두 충당할 수 없다. 반면 p=.20~.80 전체를 단일 하드 분할로 커버하려면 n_U+n_F≥24, n_A+n_F≥24이므로 n_F≥19이다. 예를 들어 5/5/19는 동질 시험에서 양쪽 24건을 수용할 수 있다. **3대가 좋은 것이 아니라 수요 분할에 대한 사전 정보의 정확도가 예비대수의 필요조건을 바꾼다.** 우리 판에서 19대가 필요하다는 뜻도 아니다.

추가 음성 시험: 13/13/3에서 U=2, A=24인 창은 A에 최대 16대만 접근하므로 8건 실패. 총 정시 처리 18건이고 11대 유휴; 최소 8대의 다른 풀 유휴가 A 대기와 공존한다. 이는 불필요한 중복 배정 없이 8개의 가능한 추가 요청-차량 쌍으로 검산할 수 있다. 공용에서는 26건 처리 가능. 반대로 전체 29대 중 도크가 2개이며 각각 60틱 창에서 적재 10틱이 걸린다는 별도 가정을 두면 전체 적재 완료는 최대 2×floor(60/10)=12건이다(기초 부하경계, 주행·하역까지 포함하면 더 낮을 수 있음). 이때 풀 분할만으로 26건 전체 처리는 불가하다.

### 7.2 위치 전환과 비용의 공동 개선은 언제 가능한가

[자체 유도] 완전 공용에서 실행 가능한 부분 전용 배정이 모두 실행 가능하다면, 동일한 물리·외생조건 및 장부에서 공용 최적화의 가능해 집합은 부분 전용의 상위집합이다. 따라서 하드 분할이 이기는 대상은 현재 공용 탐욕 알고리즘일 가능성이 있으며 최적 공용에 대한 구조적 우월성이라고 해석하지 않는다. 공개 문서가 근거로 제공하는 것은 노선별 비용, 제약 및 동시 할당 기능이며 위 포함관계는 자체 논리 유도이다. Oracle 문서 https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm .

두 팔 P와 M에 대해 같은 시드에서 기존 장부 차이는 항목별로 정확히 분해한다.

$$
C_P-C_M=(C_{stop,P}-C_{stop,M})+(C_{late,P}-C_{late,M})
+(C_{truck,P}-C_{truck,M})+(C_{inv,P}-C_{inv,M})+(C_{other,P}-C_{other,M}).
$$

이 합이 양수이고 OTIF_M−OTIF_P>0인 경우 해당 짝에서 동시 개선이다. 전환 절약량과 예약 실패를 독립적으로 화폐로 더할 수 있다고 가정하지 않는다. 상호작용 및 기회비용은 원래 장부 반사실을 이용한다. 시간창 fixture에서는 동일한 노선·배정이면 공용과 M 비용도 같게 만들 수 있으므로 엄격 동시 개선은 입증되지 않는다. 실제 전환/비용/서비스의 수치적 손익분기: not found. 일반 조사의 60틱 toy 결과를 다시 제시하거나 실무 증거로 포장하지 않는다.

## 8. 실제 29대 실험: 변경할 것은 예약 정책뿐

### 8.1 사전 등록 팔

[제안] 기존 X007의 팔을 현장 개념으로 구체화한다. 비교 대상은 별도 정책만 바꾸며 저장소의 엔진을 실행/수정하지 않았다. 실험에 필요한 입력·비용 장부 및 도크/차량 계약 구성은 프로젝트 담당자가 확인해야 한다.

| arm | 29대 구성 | 제어 | 구분 목적 |
|---|---|---|---|
| P0 | 0/0/29 | 지금 사용 중인 배차·묶음·귀환 정책 | 원래 비교 기준 |
| P1 | 0/0/29 | 동일 물리 자격, 위치·도크·미래 약정 반영, 전체 경쟁 | 합리적 공용 대조 |
| S | 0/0/29, 가상 홈 및 예약 | 노선별 정상 약정, 잉여 해제, 하드 전용 없음 | 실무적으로 가장 중요한 대조; 예약 효과와 자원 제한 효과 분리 |
| D | n_U+n_A=29, F=0 | 전용, 동일 기존 점수/투어 생성 | 유연성 손실 대조 |
| M0 | n_F=1~6 초기 후보, 나머지 전용 | 가용 F의 즉시 overflow | 구조적 공유 효과 |
| M1 | M0와 같은 후보 | 임계값·예약 해제 및 도크/위치·시간창 반영 | 실무 예외 대응 |
| MF | 13/13/3 | 수요 비율에 맞추지 않은 고정 분할 | 예측 실패 음성 대조 |

후보 n_F=1~6, p 목표, 아래 시간창은 조사자가 사전 시험용으로 지정했으며 실제 권장 운영값이 아니다. n_F=0,29와 더 큰 F도 비교하여 작은 후보만으로 전체 가능해를 반증하지 않는다. 양 전용군을 포함해 전체 정수 분할은 465개(조합 C(31,2)). 모든 조건을 만족하는 실제 후보만 비교. 29대가 본래 동일 차량 집합이라는 전제는 실측 자격표로 확인한다.

불변: 총 차량 ID 29개, 초기 차량 위치 및 상태, 기존 운전자·휴식·법적 자격, 초기 재고·설비 상태, 생산 작업 지시·시드별 외생 입력, 도크·노선거리·이동시간 생성규칙, 투어 후보/묶음·빈 복귀 여부, H·틱 길이, 비용요율·비용 발생조건·종료규칙. 차량 홈의 실제 초기 위치를 바꾸는 비교는 별도 ALT-POS 팔. 실제 복구 용량에 외부차량을 추가하는 비교는 ALT-EXT. 원래 장부를 바꾸는 비교는 ALT-LEDGER로 분리.

### 8.2 수요 비대칭과 버킷

두 클래스의 비중은 건수보다 명목 offered workload에 근거한다.

$$p=\frac{\sum_{j\in U}S^0_j}{\sum_{j\in U\cup A}S^0_j}.$$

기준 물리 조건에서 요청한 작업의 예정 점유시간 기준. 실제 완료건을 분모로 쓰면 느린 정책에서 측정 비중이 바뀐다. 원래 외부 주문을 그대로 재생하면서 p의 관측 분포를 보고하고, 별도 합성 스트레스에서는 p=.20,.35,.50,.65,.80과 동시 피크/엇갈린 피크를 명시적으로 구성한다. 각 시나리오 안의 모든 팔은 외생 입력이 동일. 내부 생성 요청은 제조 흐름의 결과이므로 억지로 강제 일치하지 않는다. 시험 중 미래 실제 주문을 이용해 팔마다 분할을 재선정하지 않는다.

시간창 B는 예를 들어 기존 확정 루프·교대·도크 시간창 또는 사전 고정한 60/120/240틱(30/60/120분) 민감도 버킷으로 선택. 이 버킷 수치는 자체 실험 가정으로 BMW·Toyota 운용 기준이 아니다. 창 크기를 보고 유리한 하나만 골라 성과를 판정하지 않는다.

기준판에서 다음 측정치를 분포로 수집한다. 평균만 넣지 말고 표본수·중앙값·분위수·시간대·클래스를 표시한다: S_{vj} 분포, 시간창별 w_U,w_A, 양 클래스의 피크 동시 발생 비율, 전용의 여유와 반대편 미충족 작업량, F의 실제 출발 위치와 도착가능 시간, 상류 부족에 따른 조립 정지 지연, 도크 대기. 모든 판의 실측 분포: not found.

### 8.3 실제 원래 장부와 정시율

[프로젝트 내부] H=24,780틱(Leipzig), 1틱=30초 → 206.5시간. 판 전체 명목 29H=718,620 차량-틱. 원래 장부의 의미를 그대로 보존한다.

$$
C_{\rm orig}=\sum_{t=0}^{H-1}\sum_{p}c_p^{stop}I_p^{short}(t)
+\sum_{j:\,closed\ within\ H}q_jc_j^{late}(C_j-d_j)^+
+C_{\rm truck}+C_{\rm inv}+C_{\rm other}.
$$

I_p^{short}: 기존 엔진에서 수요가 있으나 재료 부족으로 배치를 시작하지 못해 정지 비용이 발생하는 조건. c_p^{stop}[비용/틱], q_j[작지 수량], c_j^{late}[비용/(수량·틱)], C_j와 d_j[틱]은 작지 완료·기한. 차량 임금·연료·감가·마모·기타 기존 항목을 유지한다. 시작/끝 경계는 기존 구현을 따라야 한다. 이 장부의 공개 외부 URL not found. 출처: 프로젝트 브리프 및 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md .

$$OTIF=\frac{\#\{j:d_j\text{ in run}, C_j\le d_j\}}{\#\{j:d_j\text{ in run}\}}.$$

프로젝트의 작지 정시율 정의이며 운송 납기 준수율과 섞지 않는다. 분모에 미완료 작지가 포함되며 주문이 없는 클래스의 분모=0이면 NA 처리. 운송 서비스 수준은 별도:

$$SL_{i}=\frac{\#\{r\in i:\text{약정 마감이 판 내이고 실제 입고가 약정 창 안에 완료}\}}{\#\{r\in i:\text{약정 마감이 판 내}\}}.$$

JIS 순서 오류는 기존 모델이 명시적으로 추적할 때 별도 순서 지표로 보고하고 현 정의를 몰래 수정하지 않는다. JIT/JIS 고객 조건 근거: BMW 계약 §3.3 https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf .

종료 편향 진단: 미완료 지각 작지의 기존 지각비용은 0이라는 프로젝트 조건. 독립 계측

$$C_{\rm open}(H)=\sum_{j:\,open\ at\ H}q_jc_j^{late}(H-d_j)^+.$$

C_alt=C_orig+C_open은 별도의 명시적 대안 장부/진단으로만 보고한다. C_orig의 기존 과금조건을 바꾸지 않는다. 이 계산은 종료까지 연체된 양이며 종료 이후 미래 비용 추정은 아니다. 원래 장부와 진단 장부가 반대 방향이면 판정 대기. 출처: 내부 브리프(공개 URL not found), 기존 X007 §7.3 위 GitHub URL.

### 8.4 교차 풀 유휴 손실: 실제로 기회가 있었는가

[자체 제안] 매 틱에 다음 지표를 수집한다.

- F availability = 실제 합법적이며 미예약 상태의 F 차량-틱 / (n_F H). F=0이면 NA.
- cross-idle matching X = Σ_t m(t)/(29H), m(t)는 자기 풀에서 가능한 일감이 없는 유휴차와 타 풀 실행 준비 요청 사이의 최대 일대일 매칭 크기. 물리적으로 적격하나 P 때문에 막힌 경우에만 연결. 같은 요청을 복수 후보 투어로 계산하지 않는다.
- overflow success = 공유 요청 중 중복 없는 원자 예약 후 실제 마감 내 입고한 수 / 공유 요청 수. 이 분모는 운송 요청 cohort로 고정. 재요청은 한 ID로 합친다.
- protected-miss = 정규 예약을 예외 때문에 해제한 이후 기존 약정의 실제 마감 실패 건수. 인과 여부는 반사실로 확인하고 단순 동시 발생을 손실 전체로 단정하지 않는다.
- detection lead time = d_j^eff−riskRaisedTick_j [틱]. 양수/음수 구분. unknown은 NA.

실무 근거: SAP capacity consumption https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/carrier-selection ; VDA/Volkswagen status https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; OR-Tools dock example https://developers.google.com/optimization/routing/cvrptw_resources . 위 KPI 공식은 TAKT 계측 제안으로 해당 자료가 표준화했다고 주장하지 않는다.

X가 높더라도 그 자체를 금액으로 바꾸지 않는다. 계측으로 정책 때문에 금지된 매칭이 확인되면 해당 시점의 스냅샷에서 제한만 해제하여 동일 물리 규칙의 반사실을 실행한다. 다른 배차가 영향을 주는 후속 생산·재고까지 비교한다. 전체 판에서도 S와 M1을 짝 비교하여 cross-idle에 의한 정지/지각 증분이 빈 이동·예약보존으로 절감한 비용보다 크고 서비스가 개선되지 않으면 해당 메커니즘을 기각한다. 두 비용효과의 교호작용은 잔차로 명시한다.

### 8.5 독립 검증 및 반증

VDI 3633 공개 V&V 초안은 데이터부터 모델·실험·결과까지 목적 적합성 검토 범위를 설명한다(https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation). 이에 맞춰 아래는 자체 검증 순서이다.

1. 29대 ID 보존, 차량 점유 및 운전자 이력 단일성, 요청/재고 수량 보존, 도크 용량 및 법 준수 확인. 계측만 켜도 기존 행동·장부·상태 hash는 동일해야 한다.
2. 공개 큐 기준, §7의 26건 시간창 exact fixture, 동시 두 큐의 공유차 1대 경쟁, 도크 상한, 잘못된 물리/정책 자격, 예약 해제, 정보 지연을 각각 단위 테스트.
3. 실제 판에서 P0/P1/S/D/M을 같은 시드와 외생 입력 hash로 비교. 탐색 시드와 검증 시드 분리. 정책에 따라 RNG 호출 횟수가 달라도 외생 스트림이 같도록 난수의 소유/키를 확인. 데이터로 충분한 짝 수를 결정; 기존 15짝이 자동으로 충분하다는 증거 not found.
4. 기존 프로젝트 판단 계약(비용 상대상한, OTIF 마진, 신규 법 위반 및 blocked work order 금지)을 그대로 봉인. 해당 계약 숫자: not found. 별도의 엄격 동시개선 가설은 아래로 판정.
5. 클래스별 서비스, 비용항목, 종료 미완료, 실제 사용가능 F 및 교차 풀 유휴를 함께 보고. 단순 평균 OTIF의 상승으로 한 클래스가 악화한 것을 감추지 않는다.

시드 쌍 s의 차이:

$$D_s^C=(C_{M,s}-C_{P,s})/C_{P,s},\quad D_s^O=OTIF_{M,s}-OTIF_{P,s}.$$

C_P>0일 때 상대 비용을 보고하며 그렇지 않으면 절대 차이. 독립 짝 n의 평균과 표준편차로 \bar D±t_{1−\alpha/2,n−1}s_D/\sqrt n을 계산한다. 탐색/선택 후 독립 확인과 복수 후보 검정 보정을 사전 명시. 엄격 동시개선은 비용 차이의 상측 신뢰한계<0, OTIF 차이의 하측>0 및 기존 가드레일 통과. 실제 신뢰구간은 엔진 미실행으로 not found. 짝 통계와 계산법은 기존 X007 §7.4 및 Law, 2015, Winter Simulation Conference https://informs-sim.org/wsc15papers/188.pdf 를 참조하며, 개별 운송 요청을 독립 시드 표본으로 대체하지 않는다.

반증 계약:
- 사전 등록 후보 중 적법한 어떤 분할도 실제 원래 장부 비용과 서비스의 동시 개선을 검증하지 못하면 운영 채택을 기각 또는 불충분으로 표시한다. 신뢰구간이 넓으면 효과 부존재로 단정하지 않는다.
- 교차 풀 유휴 손실이 재배치/약정 보호로 인한 편익을 지배하고 서비스도 개선되지 않으면 해당 분할을 기각한다.
- 소프트 약정 S가 하드 분할의 이득을 재현하거나 초과하면서 교차 유휴를 줄이면 하드 전용의 필요성에 대한 가설을 기각한다.
- 분할의 이득이 주문 이탈·외부 증차·불법 주행·신규 blocked 작지·종료 편향으로만 발생하면 주 비교의 성공으로 인정하지 않는다.
- 일부 작은 F 후보만 실패했다고 모든 465개 정수 분할 또는 모든 동적 정책의 부존재를 주장하지 않는다.

## 9. 현장과 학술 방법의 차이, 미확인 증거 및 결론

| 쟁점 | 기존 학술형 관점 | 신규 실무형 관점 |
|---|---|---|
| 서버 | 통계적 병렬 처리 능력 | 위치와 고유 ID가 있는 차량, 운전자·장비·확정 투어 및 도크 |
| 유연성 | 다른 클래스 간선 | 적격성 + 시간 안에 도달 + 실제 예약 가능 |
| 용량 | 평균률/대수 | 약정량·점유 차량-틱·도크·합법 가용시간 |
| 대기목표 | 큐 진입 후 서비스 개시까지 | 정규 노선 및 입고 약속, JIS 순서, 재료 부족, 제조 작지 OTIF |
| 의사결정 | 큐 길이·평균/정상상태 비용 | 예외 통지·도착 예측·예약 해제·실제 비용 및 복구 검토 |
| 비용 | 대기·고용·이탈 비용 | 원래 정지·지각·차량·재고 장부, 별도 장부편향 진단 |
| 운영 증거 | 논문 모델과 모의 사례 | OEM 계약/표준/실제 사례 + 독립 paired 검증, 업체 홍보 수치에 인과 해석 금지 |

근거: 기존 X007 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md ; AIAG/Odette https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; SAP https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/carrier-selection ; BMW https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf . 표의 대비는 조사자의 종합이며 모든 학술 모델이나 모든 현장 운영에 대한 일반 명제가 아니다.

| 미확인 항목 | 결론 |
|---|---|
| BMW Leipzig/Regensburg의 전체 U/A/F 운영대수·공유비율 | not found; 특정 2대 셔틀과 반복 노선만 공개 확인 |
| Škoda Mladá Boleslav, 일본 Mikawa, Hyundai Asan, BMW Spartanburg의 현재 내부 전용/공유 대수와 오버플로우 SLA | not found; Škoda 과거 인터뷰 및 Toyota 북미 사례로 대체 불가 |
| 동일 29대, 동일 외부수요·법·실제 장부에서 U/A/F가 동시 개선하는 실제 사례 또는 시드별 결과 | not found; 엔진 미실행 |
| 실제 거리별 공차와 도크/전환시간·예외 처리시간의 결합 분포 및 클래스별 서비스 목표 | not found; 산업 전반 통계는 참고만 |
| SAE/ASTM/SEMI/ISO/VDA/VDI에서 정한 보편적인 전용/공유 비율 또는 29대 최적 분할식 | not found |
| OEM·운송사 사례의 독립 검증·통제군·원시 로그 | not found |
| 현장 자동 배차 트럭에 대한 인간 서버의 노력수준 효과, 공개 완성형 M-model 실무 코드 | not found |
| 유료 VDI/ISO 본문 전체, VDA ZIP 세그먼트 전체, 일부 차단 사이트의 전문 | not found; 공개 설명/추출 텍스트에서 확인 가능한 범위만 이용 |

최종적으로 현장이 지지하는 것은 "정규 노선을 보호하고 실제 비상능력을 확인하면서 중앙에서 예외를 재할당한다"는 운영 설계이다. "정확히 3대의 하드 공유 예비군이 29대 공용보다 더 저렴하고 정시에 납품한다"는 주장은 확인되지 않았다. 이번 보고서에서 추가한 결정론적 수치, 상태머신, 시간창 레버, 소프트 예약 대조군은 연구자의 가정/제안이다. 실제 실험의 결과나 승인된 회사 정책이 아니다. Deep Research 미사용, 기존 보고서 열람, 신규 공개 근거의 직접 검토, 표준/사례 해석 및 검산은 완료했다. 원래 저장소 실행·현장 인터뷰·표준 전체 구매·벤더 제품 실행은 수행하지 않았다.

## 10. 우리 사례에 바뀌는 점 → 직접 근거 URL

| 권고 | 지지하는 출처 URL |
|---|---|
| U/A 클래스와 물리·계약 자격을 분리하고 같은 제약을 모든 팔에 유지 | https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/using-conditions-and-incompatibilities_cdf2063c-0fde-4b65-a8d8-9285c1a94b8a ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm |
| 공용 29대 안에서 정규 노선 약정+예외 해제(S)를 강한 대조군으로 추가 | https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/carrier-selection ; https://www.press.bmwgroup.com/global/article/detail/T0445733EN/lower-emissions-transport%3A-electric-trucks-for-electric-components?language=en ; https://www.penskelogistics.com/pdfs/01_ford_case_study_updated.pdf |
| 예비군을 비상계획으로 취급해 발동·거절·복구·정기 테스트 기록 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf |
| 수요 전망, 요청, 출하, 수송 상태, 실제 입고를 분리하여 정보 나이를 측정 | https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://support.gs1.org/support/solutions/articles/43000755325-what-is-electronic-product-code-information-services-epcis- |
| 시간창별 실제 가용 차량-틱과 도크 용량을 검산하고 공유를 한 번만 차감 | https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/carrier-selection ; https://developers.google.com/optimization/routing/cvrptw_resources ; https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf ; 본 보고서 §5·7 자체 유도 |
| 공차거리와 공차시간·도크대기를 별도 계측하고 산업 평균으로 기존 장부를 덮어쓰지 않음 | https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=1340050819735328 ; https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ |
| 원래 법적 운행 및 외생 수요·장부 보존, V&V 후 독립 시드로 채택/반증 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md |
