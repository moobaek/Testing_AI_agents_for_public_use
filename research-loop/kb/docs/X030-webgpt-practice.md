---
id: X030-webgpt-practice
question_id: X030
domain: dispatch-loading
source: webgpt-practice
title: 도크 안전 인터록과 조기 출발 방지
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #6 — 도크 체류시간을 줄이는 정책이 안전 확인 절차를 생략하지 못하게 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X030 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X030 심화 연구보고서 — 도크 안전 인터록을 실제 장비·작업절차·사고에 맞추는 방법

조사 기준일: 2026-11-28. 조사 관점: 현장 실무, 산업표준, 장비 공급자 문서, 감독기관 사고·집행 기록 및 운송업 조사. Deep Research 미사용.

## 0. 결론 및 기존 보고서와의 차이

**현장 관점의 핵심은 '작업 종료'나 '출차 승인'이라는 소프트웨어 플래그가 아니라 보호 장치의 실제 상태, 그 상태를 확인한 근거, 작업구역의 점유 및 현장 권한을 동시에 관리하는 것이다.** 차량 구속장치가 설치되어 정상 작동하는 현장에서도 작업자가 그 신호를 무시하도록 지시받고 운전자에게 의미가 전달되지 않은 상태에서 사고가 발생한 OSHA 기록이 있다. 반대로 제조사 매뉴얼은 특정 구속장치와 차량의 형상이 맞지 않을 때 대체 구속을 검증한 후 운영하는 절차를 제시한다. 따라서 단일 정상 시퀀스가 아닌 장비별 프로필과 예외·고장 상태를 도입한다. 근거: OSHA 사고 132816.015, 2021-01-27, https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=132816.015 ; Blue Giant, ML10 Owner's Manual, 2025-02-28, §11.3–11.4, https://www.bluegiant.com/Files/Manuals/Owner-s-Manuals/Vehicle-Restraints/038-538E_ML10_Owners_Rev-1-5_28-FEB-2025.aspx .

기존 일반 조사 원문은 GitHub 플러그인으로 먼저 읽었다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X030/webgpt.md . 기존 연구는 OSHA/HSE 및 일반 형식검증 원리, 단일 점유 플래그·원자적 동작을 가정한 45개 상태의 정상 모델을 이미 포함한다. 이번 보고서는 그 논문·방법론 조사를 재작성하지 않고, 다음 차이를 추가한다.

| 추가되는 관점 | 기존 일반 조사에 더하는 내용 | 채택 판단 |
|---|---|---|
| 실제 제어기 | 명령/작동 중/완료 피드백 분리, 레벨러와 도어, 양방향 인터록, 수동 대체 모드 | 채택 |
| 기계식 권한 전달 | 갇힘키(trapped key), 브레이크 공기라인 격리, 키 회수와 신호의 차이 | 장비 프로필별 채택 |
| 작업자·운전자 행동 | 작업자 둘의 독립 점유, 구속/신호 무시, 차량 식별 오류, 재조정, 고장 상태 정비 | 채택, 실제 고장·위반 빈도 미확인 |
| 실측 후보 | 독일 작업지침의 겹침 길이, 제조사별 정격·체결 범위, 운송업계 detention 요금 | 출처별 단위와 적용 범위 보존 |
| 검증 | 36개 사건, 2개 점유 주체, 명령-완료 피드백, 대체 구속, 권한 확인 및 결함 변형 | 자체 코드 실행 완료; 제품 통합은 미실시 |

확장 추상 모델을 실제 Python으로 탐색한 결과, 정상 모델은 157개 도달 상태, 5,652개 상태-사건 검사, 502개 상태변화 전이, 위험 출차 0, 절차 위반 출차 0, 중간 물리 불변식 위반 상태 0이다. 배차만으로 출차시키는 변형은 위험 출차 전이 72개(그중 점유 중 12개), 점유를 허위로 안전하다고 보는 변형은 위험 출차 전이 3개다. 코드 및 결과는 §7에 모두 포함한다. 이 수치는 특정 제조사의 사고율이나 인증 결과가 아니며 본 보고서의 자체 실행 결과이다.

### 0.1 근거 수준 및 가정

- [법]: 적용 관할의 규정 문언. [공식 지침/집행]: 감독기관 또는 산재보험기관 안내·해석·사고·집행 기록. 법의 독립적인 추가 의무라고 단정하지 않는다.
- [표준]: 합의표준 발행기관의 공개 범위. 전문이 유료이면 전문 조항의 세부 요구는 not found.
- [관행 사례]: 특정 제품 매뉴얼이나 도입 사례에서 확인되는 방식. 업계 보급률, 모든 현장의 관행, 독립 검증된 안전 효과를 의미하지 않는다.
- [산업 조사]: 운송업 표본과 조사방법을 갖춘 업계 보고서. 현장 안전 인터록 자체의 지연이나 사고율에 대한 연구와 구분한다.
- [제안/실행]: 게임용 수식, 상태, 가드, 시험 데이터 및 자체 코드의 실행값. 원출처의 규정을 직접 옮긴 것과 구분한다.
- [미확인/논쟁]: 일반화 또는 인과성이 입증되지 않은 주장. 근거를 찾지 못한 요청은 not found.

프로젝트 가정: 제공된 00-PROJECT-BRIEF.md(2026-11-28)는 30초/tick, Leipzig 기준 24,780 tick의 유한 시간, 도크 대기와 배차 정책 비교를 설명한다. 이를 내부 자료로 사용한다. 실제 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 도크의 장비 구성·SOP·설치 수량은 not found. 아래의 도크 프로필을 해당 공장의 사실로 입력하지 않는다. 기본 대상은 후면 도크, 트레일러와 도크 간 건넘판, 트랙터 분리 가능, 지게차/작업자 출입, 수거 및 납품 정류장이다. 안전 사건은 30초 tick 안에서도 순서가 보존되는 별도 마이크로 이벤트로 가정한다.

## 1. 법규와 표준: 장비 요구를 모델 변수로 변환

### 1.1 사용자가 지정한 OSHA 두 원문 및 추가 지침

| 발행 주체/문서 | 확인한 내용 | 게임에 미치는 영향 | 출처 URL |
|---|---|---|---|
| OSHA, 29 CFR 1910.178(k)(1), (m)(7), (n)(11), (o), 미국 연방 규정 | 차량 이동 방지·브레이크/고임, 분리 트레일러의 필요 시 지지, 바닥 검사, 판의 고정과 허용하중, 안전한 적재 관련 요구 | 물리적 구속, 트랙터 연결, 지지, 판 및 화물 확인 별도 필드 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 |
| OSHA, eTool Load Handling, 연도 not found, 시드 1 | 하역 전 준비, 트레일러 출입, 적재 중심·용량 등 운영 지침. 흔한 지게차 정격 기준의 예로 24 inch(609.6 mm) load center 제시 | 지게차 정격은 질량만이 아니라 제조사 하중중심 조건의 함수로 저장; 모든 지게차에 24 inch 강제 금지 | https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling |
| OSHA, STD 01-11-007, 1981-08-05, Office of Compliance Programming, 시드 2 | 기계 구속이 바퀴 고임에 상응하는 보호를 제공하고 제조사 지침대로 설치·유지·사용하며 손상 장비를 즉시 사용 중지할 경우 고임 조문의 기술적 미준수를 de minimis로 취급하는 집행 지침 | 구속의 종류가 아니라 실제 적합·체결·건전성 확인; 손상 장비 자동 사용 승인 금지 | https://www.osha.gov/enforcement/directives/std-01-11-007 |
| OSHA, 29 CFR 1910.26, 개정 2016-11-18 | 예정 최대 하중 지지, 휴대형 판 이동 방지(고정 불가능 시 충분한 접촉을 입증), 사람이 판 위에 있는 동안 차량 이동 방지. 2017-01-17 이후 처음 사용되는 판의 가장자리 이탈 보호 및 입증된 예외 | 판의 용량·접촉·수납·점유 및 가장자리 보호 상태 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 |
| OSHA, eTool Understanding the Workplace: Loading Docks, 연도 not found | 도크 가장자리 추락, 습윤·결빙 미끄러짐, 주변 작업자 확인, 바닥 청결 및 표시 | 출차 인터록 외에 가장자리·보행자 위험을 별도 기록 | https://www.osha.gov/etools/powered-industrial-trucks/workplace/loading-docks |
| OSHA, 2011-03-07 해석 및 2011-06-14 해석 | FMCSA 규제를 받는 CMV의 특정 고임조문 집행 선점과 제조업체 보호 의무, State Plan 차이 | 미국 보드도 FMCSA 적용 차량 및 주 관할을 분리. 고임 조문 집행 제한을 전체 도크 보호 면제로 해석 금지 | https://www.osha.gov/laws-regs/standardinterpretations/2011-03-07 ; https://www.osha.gov/laws-regs/standardinterpretations/2011-06-14 |

시드 두 URL을 직접 열어 확인했다. 특히 1981년 지침은 기계 구속 사용에 조건을 붙인 지침이지 모든 장비나 모든 대체절차의 포괄 허가가 아니다. 또한 규정이 문자 그대로 디지털 ACK, 특정 PLC 또는 외부 녹색등을 요구한다는 근거는 not found. 후술하는 ACK는 본 게임의 비동기 안전 계약이다. 실제 장치 선택은 관할·장비 지침·현장 위험평가를 따로 검토한다.

### 1.2 표준을 구분해 채택: 구조·시험, 구속, 제어 안전

| 기관 / 발행연도 / 규격 | 공개 범위에서 확인한 적용 대상 | 요구사항의 모델 매핑 | 출처 URL |
|---|---|---|---|
| MHI/ANSI, MH30.1-2022, Performance and Testing Requirements for Dock Leveling Devices | 도크 레벨러 설계·시험, 관련 공급자와 사용자 책임, 비교 가능한 요구 | builtInLeveler의 정격/설치/검사 상태; 명령 및 완료 피드백 | https://webstore.ansi.org/standards/mhia/ansimh302022 |
| MHI/ANSI, MH30.2-2022, Performance and Testing of Portable Dock Leveling Devices | 휴대형 도크 레벨링 장치 설계·사용·유지·시험 | portableBoard 별도 장치 종류; 고정·접촉·가용 여부 | https://webstore.ansi.org/standards/mhia/ansimh302022-2488393 |
| MHI/ANSI, MH30.3-2022, Performance and Testing of Vehicle Restraining Devices | 차량 구속 장치 설계·사용·유지 및 성능 시험 | RIG형, 바퀴형, 수동/동력형, 정격/체결 확인 | https://webstore.ansi.org/standards/mhia/ansimh302022-2488394 ; https://og.mhi.org/lodem |
| DIN EN 1398:2009-07, Dock levellers—Safety requirements, 독일판 | 도크 레벨러 안전 요구; DIN Media 카탈로그에서 현행 표기 확인 | 유럽 판의 레벨러 제품 프로필, ANSI와 동일 수치로 가정하지 않음 | https://www.dinmedia.de/en/standard/din-en-1398/112513492 |
| ISO 12100:2010, TC 199, Safety of machinery—General principles for design—Risk assessment and risk reduction | 기계 위험평가·저감 및 확인·문서화 원리 | hazard log, 보호 기능, 잔여 위험, 검증 기록 분리 | https://www.iso.org/standard/51528.html |
| ISO 13849-1:2023, Safety of machinery—Safety-related parts of control systems—Part 1 | 안전 관련 제어부의 설계 및 통합 방법; 응용별 안전 요구는 별도 | 안전기능 목록, 진단, 고장 및 공통원인 검증의 근거; 임의 PLr 금지 | https://www.iso.org/standard/73481.html |
| IEC 62061:2021 + AMD1:2024 + AMD2:2026, TC44, Safety of machinery—Functional safety of safety-related control systems | 기계 안전 관련 제어시스템의 설계·통합·검증/유효성 확인. 2026-03-20 AMD2 발행 확인 | 논리 검사와 실제 기능안전 검증 분리, 특정 SIL 임의 지정 금지 | https://webstore.iec.ch/en/publication/112847 ; https://webstore.iec.ch/en/publication/92835 |

ANSI의 Alexandra Schirn, 2022-12-15(페이지 수정 2025-05-21), ANSI Blog, ANSI MH30.1-2022 & ANSI MH30.2: Dock Leveling Devices, https://blog.ansi.org/ansi/ansi-mh30-1-2022-ansi-mh30-2-dock-leveling-devices/ 는 고정형/휴대형 장치, 시험과 사용 구분의 해설이다. 특히 휴대형 board와 가벼운 수작업용 plate를 혼동하지 않는다. 지게차 통행 허용은 명칭이 아니라 실제 제품 정격 및 제조사 조건에 따른다.

표준 전문에서 정격 시험 하중 배율, 반복 시험 수, 도크별 요구 PLr/SIL, 진단 커버리지, 검출시간 및 구속 강도를 일률적으로 정하는 상세 수치: not found. 표준 판매 페이지의 공개 초록에 없는 조항을 추정해 적지 않는다. ISO 12100의 개정 초안도 검색 결과에서 확인되지만 이 보고서는 공개 발행본을 기준으로 한다. 초안 URL https://www.iso.org/standard/88578.html . IEC 통합판 웹페이지 본문의 개정명 표기와 표제 사이 오기가 있어 별도 AMD2 발행 페이지로 확인했다.

### 1.3 독일 현장 지침과 한국 관할의 추가 자료

독일 법규 BetrSichV Anlage 1 §1.8 및 §1.9(d)는 연결 해제 및 하역 중 이동에 의한 위험 예방의 법적 배경이다. https://www.gesetze-im-internet.de/betrsichv_2015/anhang_1.html . 독일의 DGUV, 2021년 4월, DGUV Regel 114-615 *Branche Güterkraftverkehr – Gütertransport im Straßenverkehr*, p.108, https://publikationen.dguv.de/widgets/pdf/download/article/3696 에서 다음 작업 규칙을 확인했다.

| 항목 | DGUV 실무 조건 | 제안 검증 |
|---|---|---|
| 건넘판 | 손상되지 않고 충분한 치수와 하중능력을 보유; 명판 확인 | 상태·허용하중·용도 검사 |
| 겹침 | 램프와 적재면 양쪽에 최소 150 mm 겹치며 전폭에 걸쳐 지지 | 길이 단위 mm 입력, 실제 장비별 추가 제한 |
| 움직임 | 휴대형 판의 미끄러짐 방지, 사용 뒤 휴지 위치 | 고정 확인 및 실제 수납 완료 |
| 제3자 하역 | 운전자는 작업 위험구역 밖 지정 안전 대기 위치 또는 운전석; 필수적인 공동작업은 사전 조율 | 운전자 위치 및 하역 책임자 권한 별도 |

이 150 mm는 위 DGUV 문서의 특정 운용 조건이다. 모든 레벨러 및 모든 나라의 법적 최소치라고 주장하지 않는다. 적용 가능한 설비 매뉴얼과 현장 안전평가를 함께 적용한다. 독일 도크 가장자리 위험에 대한 DGUV FAQ도 실제 위험 높이·작업 상황을 확인하는 기준을 안내한다. https://www.dguv.de/fbhl/sachgebiete/bauliche-einrichtungen-handel/rampen-treppen/faq/index.jsp .

한국의 산업안전보건기준에 관한 규칙(고용노동부령 제450호, 2025-09-01 일부개정, 제공 페이지 시행 2026-03-02), 제171~173조의 전도·접촉 위험과 적재 편중·낙하·최대적재량 요구는 아산 보드의 위험·적재 체크 항목으로 적용할 후보이다. https://law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1029039669 . 한국에서 모든 도크에 특정 restraint 또는 신호/ACK를 의무화하는 조항: not found. 체코·일본의 해당 공장에 적용되는 구체적인 인터록 SOP 및 구속 정격: not found. 이미 기존 일반 조사에 포함된 EU 및 일본 공식 자료는 반복하지 않고 현장 확인 필요로 남긴다.

## 2. 공급자별 운영 시퀀스: 무엇을 실제로 확인하는가

### 2.1 제조사별 차이

공급자 자료는 장비가 어떻게 설계되고 운영되도록 의도되었는지를 보여준다. 옵션이 표준 장착인지, 실제로 현장에 사용 중인지, 독립적인 사고율 감소를 입증하는 것은 아니다.

| 장비·발행기관/연도 | 공개 문서에서 확인한 기능 | 게임 장비 프로필에 추가할 필드 | 출처 URL |
|---|---|---|---|
| ASSA ABLOY DE6190WC, 제품 설명, 연도 not found | 감지 기능이 있는 바퀴 고임. 바퀴에 위치하면 레벨러 조작 허용, 무부하 상태에서 레벨러를 통행 위치로 복귀 후 고임 제거. 안/밖 신호등은 선택 사양 | wheelChockPresent, wheelContact, sensorHealth, unloaded, plateHome, inside/outsideSignalInstalled | https://www.assaabloyentrance.com/global/en/solutions/products/loading-dock-equipment/vehicle-restraint-systems/assa-abloy-de6190wc |
| ASSA ABLOY DE6190MR, 제품 설명, 연도 not found | 수동 바퀴 구속 바와 도어의 양방향 인터록. 고정된 뒤 도어 개방, 도어 닫힌 뒤 해제 | restraintType, doorClosedFeedback, barSecuredFeedback, releaseCmd | https://www.assaabloyentrance.com/global/en/solutions/products/loading-dock-equipment/vehicle-restraint-systems/assa-abloy-de6190mr-manual-restraint-system |
| Blue Giant StrongArm ML10 + Blue Genius/TLC24, Owner's Manual 038-538E Rev.1.5, 2025-02-28 | 홈 위치, 구속 상태, 레벨러 상태와 내부/외부 신호; 특정 예외 상황의 감독자 권한 및 수동 대체 절차 | engagementPending, overrideRequested, alternativeProtectionVerified, parkedFeedback, designatedAuthority, indicatorMode | https://www.bluegiant.com/Files/Manuals/Owner-s-Manuals/Vehicle-Restraints/038-538E_ML10_Owners_Rev-1-5_28-FEB-2025.aspx |
| Kirk Key / Salvo SAMD Operating Procedure Rev.1, 발행일 not found | 도크 번호에 대응하는 코드의 키를 기계적으로 전달, 도어 개방 중 키를 제어반에 가둠, 도어 안전 확인 뒤 키 회수 및 차량 측 해제 | codedKeyId, keyLocation, doorLockState, airlineIsolation, driverRelease | https://www.sentricsafetygroup.com/wp-content/uploads/2023/11/salvo-samd-kit-operating-procedure.pdf |
| Castell, 2020 West Thurrock case study, Sentric Safety Group | 소비재 기업의 기존 키 전달 시스템을 현장 LOTO에 맞춰 업그레이드; 도어와 제어반, 차량 키 반환까지 시퀀스 제시 | siteProcedureId, vehicleKeyCustody, keyTransferEvents, loadingOwner | https://www.sentricsafetygroup.com/castell-application-case-study-west-thurrock/ |

### 2.2 신호와 권한은 장비별로 다르다

DE6190WC 제품 설명에서 실내 녹색은 하역 허용, 실외 적색은 차량 정지 지시를 나타낸다. 실내 신호와 실외 신호가 서로 다른 수신자에게 다른 권한을 부여하는 사례다. 이 제품은 신호등 자체도 옵션이다. 따라서 'green' 하나로 양쪽 권한을 공유하지 않는다. 출처 https://www.assaabloyentrance.com/global/en/solutions/products/loading-dock-equipment/vehicle-restraint-systems/assa-abloy-de6190wc .

SAMD Rev.1에서는 도어가 닫히고 잠김 상태가 확인되면 실외 녹색이 표시되는 단계가 차량 측 구속장치를 회수하는 단계보다 앞선다. 즉 실외 녹색을 관측했다는 사실이 모든 물리적인 출차 준비가 끝났다는 것과 동치가 아닌 구체적인 예이다. 키 회수, 차량 측 격리 해제 및 결합 확인을 거쳐야 실제 차량 움직임을 허용하는 게임 모델을 제안한다. 출처 https://www.sentricsafetygroup.com/wp-content/uploads/2023/11/salvo-samd-kit-operating-procedure.pdf .

Blue Giant ML10 §10.5는 TLC24-A의 지정 감독자 수동 제어 사례로 RIG 손상/부재 또는 인터록 센서의 고장을 든다. §11.4는 Blue Genius의 구속 불가 상황에서 승인된 대체 모드, 육안 확인, 수동 고임 사용을 제시하며 표시등이 녹색과 점멸 황색을 조합하여 기본 구속장치가 체결되지 않았음을 표시하는 경우가 있다. 제조사 지침과 관할 요건에 맞는 대체 구속 확인 없이 단순히 코드가 승인되었다는 이유로 작업을 허용하면 안 된다. 출처 https://www.bluegiant.com/Files/Manuals/Owner-s-Manuals/Vehicle-Restraints/038-538E_ML10_Owners_Rev-1-5_28-FEB-2025.aspx .

**설계 결정:** override는 안전을 무시하는 관리자 버튼이 아니라 다른 보호 모드에 대한 요청 상태로 모델링한다. 승인 자체와 실제 대체 보호 확인은 별개 이벤트다. 위험을 방치하는 장비 고장이나 권한 없는 우회는 일반 운영 모드가 아니라 fault/incident 시험으로만 모델링한다. 이 제안은 해당 제조사 제품을 직접 운전하거나 정비하는 절차가 아니다. 실제 설비 작업은 승인받은 인원 및 해당 장비의 전체 매뉴얼·SOP를 따라야 한다.

### 2.3 공개 현장 도입 사례와 재사용 예제

Castell/Sentric 2020 사례의 대상은 영국 West Thurrock의 소비재 업체이며, 기업명이 공개되지 않는다. 이전 현장 요구에 맞춘 키 전달 시스템의 교체 사례다. 공개 사례의 시퀀스는 차량 키를 보관하고 도어·키·격리 상태를 연동하며 마지막에 운전자에게 키를 돌려준다. 공급자가 밝힌 저전압 24 V DC, 새 인클로저/키 관리 방식은 이 제품의 설명이다. 작업시간 절감 수치는 공개된 독립 전후 시계열이 없으므로 not found. 사고 감소율·표본·대조군 역시 not found. 출처 https://www.sentricsafetygroup.com/castell-application-case-study-west-thurrock/ .

이 사례와 SAMD Rev.1을 재사용 가능한 제어 순서의 공개 원형으로 채택한다. PLC 소스, safety I/O 전체 회로와 설정, 현장 검증 원시 로그 및 인증에 필요한 증거: not found. 사례의 문서화된 순서를 상태기계에 옮길 수는 있지만 해당 제품의 안전 인증을 시뮬레이터로 대체할 수는 없다.

## 3. 수치: 실제로 쓰이는 값, 단위, 적용 조건

### 3.1 장비 정격 및 기하 조건

| 수치 | 출처에 기재된 적용 조건 | 게임 입력 시 주의 | URL |
|---|---|---|---|
| 최소 겹침 150 mm | DGUV Regel 114-615, 2021, p.108의 램프/판 운용 | 특정 적용 프로필의 확인값, 다른 설비/관할로 무조건 확장하지 않음 | https://publikationen.dguv.de/widgets/pdf/download/article/3696 |
| ML10 수직 체결 범위 11–26 inch(문서 표기 279–660 mm), 수평 reach 13 inch(330 mm) | Blue Giant ML10 매뉴얼 §1, 2025 | 설치 위치, 범퍼, RIG 형상과 실제 체결 피드백 별도. 사양 범위 안이라는 사실만으로 체결 성공 판정 금지 | https://www.bluegiant.com/Files/Manuals/Owner-s-Manuals/Vehicle-Restraints/038-538E_ML10_Owners_Rev-1-5_28-FEB-2025.aspx |
| ML10 30,000 lbf 상당(약 133.4 kN); TL85/HVR303 32,000 lbf 상당(약 142.3 kN); SVR303/RVR303/IVR303 35,000 lbf 상당(약 155.7 kN) | Blue Giant, Vehicle Restraints Overview, 2026, 발행 코드 OVERVW-06202026. 제조사의 restraining force 표기 | 제조사 표기는 lb 및 질량상당 kg; 힘은 N으로 정규화. 시험법/동적 하중/실제 설치 앵커 허용값 not found. 트레일러 허용 적재량과 무관 | https://www.bluegiant.com/getattachment/f8c18fa8-ccfb-491b-a14c-2c4efcbd3e0b/Vehicle_Restraints_Brochure_2026.pdf?ext=.pdf&lang=en-us |
| DE6190MR 100 kN | ASSA ABLOY 제품 사양(검색 인덱스 공개 텍스트; 직접 연 페이지에서 접힌 상세 사양은 미표시) | 제품별 비교 후보, 다른 방식과 동일 시험조건이라고 가정하지 않음 | https://www.assaabloyentrance.com/global/en/solutions/products/loading-dock-equipment/vehicle-restraint-systems/assa-abloy-de6190mr-manual-restraint-system |
| DE6190WC rubber형 감지부 IP65 및 8 m 케이블 | ASSA ABLOY 제품 사양 | 환경/장치 설정 참고. IP 등급은 무검출 고장률이나 안전 무결성 수치가 아님 | https://www.assaabloyentrance.com/global/en/solutions/products/loading-dock-equipment/vehicle-restraint-systems/assa-abloy-de6190wc |
| 24 inch 하중 중심 예시 | OSHA eTool, 많은 지게차 정격에 관한 설명 | 특정 지게차 명판과 첨부장치별 load chart를 우선 | https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling |

변환은 $F[\mathrm{kN}]=F[\mathrm{lbf}]\times4.448221615/1000$ (단위 환산 계산)으로 했으며 표의 원래 데이터는 제조사 자료이다. 정격 100–156 kN을 보편적인 안전하중 범위로 채택하지 않는다. 각각의 특정 제품 예시이며 비교 시험방법·충격 등가성은 not found. 모델은 실제 구속 적합성, 손상, 체결 피드백, 설치 프로필을 따로 받는다.

기하 가드의 예시(자체 제안):

$$
G_{geom}=\mathbf 1\{z_{min}\le z_{RIG}\le z_{max}\}
\land \mathbf 1\{x_{RIG}\in X_{cert}\}
\land \mathrm{compatibilityVerified}
$$

$z$는 지면 기준 체결부 높이(mm), $X_{cert}$는 해당 설치가 허용하는 수평 위치 집합(mm)이다. ML10의 reach 330 mm를 모든 설치의 $X_{cert}$와 동일시하지 않는다. 근거: 상기 ML10 매뉴얼의 제품 범위. 실제 정격 시험 또는 현장별 장비 도면이 없으면 적합 판정은 unknown이다.

독일 DGUV 프로필의 판 가드:

$$
G_{bridge}=\mathbf 1\{\min(\ell_{dock},\ell_{bed})\ge150\ {\rm mm}\}
\land fullWidthContact\land noSlip\land ratingOK\land undamaged
$$

$\ell_{dock}$ 및 $\ell_{bed}$는 실제 지지 겹침(mm); 불리언은 현장 확인. 150 mm 조건은 위 DGUV 운용 범위에서만 활성화. 판에 올라가는 총질량 $m_{cross}=\sum_{i\in crossing}(m_{fork,i}+m_{cargo,i})$ [kg]는 용량의 초기 배제 검사로만 사용한다. 동시 통행, 바퀴 집중하중, 동적 영향, 차량 바닥 및 판 정격 조건은 별도로 만족해야 한다. 정격이 질량이 아닌 힘으로 표시되면 단위부터 맞춘다. 근거: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://publikationen.dguv.de/widgets/pdf/download/article/3696 ; https://webstore.ansi.org/standards/mhia/ansimh302022 .

### 3.2 매 정류장 이후 적재 가능성과 트레일러·트랙터 분리

도크 안전 검사는 도로 운행 적합성 검사와 서로 대체할 수 없다. 예를 들어 미국 FMCSA의 주간 상거래 화물 고정 설명은 전방 0.8g, 후방 0.5g 및 횡방향 0.5g에 해당하는 조건을 각각 적용하는 성능 기준을 설명한다. https://www.fmcsa.dot.gov/regulations/cargo-securement/cargo-securement-rules . 이는 화물 고정 기준이며 도크 구속장치의 정격이나 유럽/한국의 법적 요구와 동일한 수치가 아니다. 자동차 부품 상자의 품목별 고정·포장 요구와 다른 관할의 상세 기준: not found.

자체 설계: 수거/인도 사건 후 화물 집합 $L_{k+1}=(L_k\setminus D_k)\cup P_k$; $D_k$는 이번에 인도한 화물 ID 집합, $P_k$는 수거한 ID 집합. 모든 중간 하역 상태에서도 구속과 판 하중 조건을 검증하고, 도로 출차 전에는 다음 화물·차량 적합성도 재판정한다.

$$
m_{trailer+load}=m_{tare}+\sum_{j\in L}m_j,\quad
F_{cargo,dir}^{req}=m_j\,a_{dir},\quad
G_{road}=G_{gross}\land G_{axles}\land G_{placement}\land G_{securement}\land G_{route}
$$

$m$은 kg, $a_{dir}$는 m/s², $F$는 N. 미국 적용 프로필 예에서 $a_{dir}$는 위 FMCSA 성능 기준에 대응하며, 단순 관성력 계산이 전체 고정장치 적합성 인증을 대신하지 않는다. $G_{gross}$는 허용 총중량, $G_{axles}$는 축하중, $G_{placement}$는 적재 가능 위치·접근성·안정성, $G_{securement}$는 화물 고정, $G_{route}$는 도로 제한 및 운행시간 제약 검증 결과이다. 실제 축 위치·공차 축하중·관할 축제한·화물별 고정 조건은 입력 자료가 필요하다. 미확인 값은 not found/unknown으로 처리한다.

| 시나리오 | 트레일러 | 트랙터/운전자 | 화물 원장·재검증 |
|---|---|---|---|
| live load | 도크에 구속, 판과 지지 확인 | 연결 상태 및 운전자 대기 | 수거·인도·재배치마다 판/지지 검사; 출차 직전 도로 적합성 |
| drop trailer | 도크 또는 지정 위치에 정차·독립 구속/지지 | 안전한 분리 후 다른 업무 가능 | 화물 위치는 트레일러에 남음. 트랙터 이동으로 화물 배달 완료 처리 금지 |
| hook | 동일 트레일러인지와 결합·지지 상태 확인 | 새 tractorId/driverId 및 새 허가 | 이전 허가 무효화. 결합 후 도로 적합성 재확인 |
| 동일 도크 재작업 | 구속 재확인, 작업구역 재개방 | 이전 승인 취소 및 대기 | cargoRevision 증가, 기존 cargoOK 무효 |
| 다른 도크로 단거리 이동 | 실제 도크 이탈/다음 방문 | 현재 허가와 결합 필요 | 짧은 이동도 일반 출차와 동일하게 안전 검사 |

물리·업무 구분은 제안이며 근거 사례는 잘못된 트레일러 결합 후 이동한 OSHA 202501581(2009), 작업 중 트레일러 높이 조정 후 격리를 복구하지 않은 OSHA 131323.015(2020), 분리 트레일러 지지의 1910.178 및 FMCSA 화물 고정 지침이다. https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=202501581 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=131323.015 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.fmcsa.dot.gov/regulations/cargo-securement/cargo-securement-rules .

## 4. 실무형 상태기계 및 인터록

### 4.1 권한과 관측

한 도크 방문의 상태를 $X=(v,R,P,D,F,C,G,H,B,Q,M,A)$ 로 정의한다. $v$는 visitId, 나머지는 다음 표의 변수. 모든 상태값은 무차원 열거/불리언/식별자이며 물리량은 §3의 단위를 사용한다.

| 상태 | 권장 값/내용 | 소유·관측 주체 |
|---|---|---|
| R 실제 차량 보호 | released, engaging, secured, releasing, alternatePending, alternateSecured, alternateReleasing, unknown | 장치/도크 제어기와 실제 물리 엔진 |
| P 판 | home, deploying, deployed, stowing, unknown; 별도 lip/하중/접촉 | 레벨러 제어기와 작업자 |
| D 도어/위험구역 접근 | locked/closed, open, moving, unknown; 실제 판과 접근 차단 별도 | 도크 제어기 |
| F 점유 집합 | actorId→trailer/bridge/gap/clear/unknown; 실제 점유와 관측 별도 | 지게차, 작업자, 접근감지 및 현장 책임자 |
| C 작업 종료 | open/closed, 작업 종료 확인자, revision | 하역 책임자 |
| G 화물 확인 | quantity, placement, load/securement, revision, OK/unknown/fail | 하역/화물 원장 |
| H 건전성 | 각 채널 valid/stale/fault/unknown, 검출시간, 점검, 승인된 대체 보호 | 도크 제어기/감독자 |
| B 결합/식별 | dockId, visitId, trailerId, tractorId, driverId, bindingRevision | 야드·차량 엔진, 업무 배차와 별도 |
| Q 배차의 출발 요청 | none/pending/cancelled | 배차원 |
| M/A 허가·확인 | issue, receive, ackSent, ackReceived, revoked; nonce, expiry, epoch | 제어기, 운전자 및 전달 채널 |

각 actor가 무엇을 아는지 명시한다. 배차원은 업무 계획과 보고된 완료/안전 대기 사유를 알 뿐 실제 지게차 위치를 추정하여 출차를 승인하지 않는다. 하역 책임자는 출입 및 화물 확인의 근거를 기록한다. 제어기는 신뢰 가능한 센서의 유효한 피드백과 담당자의 확인으로 권한을 발행한다. 운전자는 자기에게 전달된 현재 방문의 신호·허가와 결합 ID를 알며, 내부등이나 다른 도크의 승인으로 움직이지 않는다. 물리 엔진만 실제 위험 상태를 시험 오라클에 제공한다. 근거: 구속/도어/내외부 신호의 실무 사례 https://www.assaabloyentrance.com/global/en/solutions/products/loading-dock-equipment/vehicle-restraint-systems/assa-abloy-de6190wc ; https://www.sentricsafetygroup.com/wp-content/uploads/2023/11/salvo-samd-kit-operating-procedure.pdf ; 식별 사고 https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=202501581 .

관측 구조는 제안으로 $O_i=(\hat x_i,health_i,t_i,visit_i,revision_i,source_i)$, 신선도

$$
Valid_i(t)=\mathbf1\{health_i=valid\}\land
\mathbf1\{0\le t-t_i\le\tau_i\}\land
\mathbf1\{(visit_i,revision_i)=(v,e)\}.
$$

$t,t_i,\tau_i$는 초(s), $e$는 세대 식별자. $\tau_i$는 현장 안전기능 응답 요구에 따른 값이지 30초 tick이나 임의의 평균 메시지 지연이 아니다. 현장별 허용 응답시간·허용 데이터 나이·기계적 정지시간: not found. 시뮬레이터는 임의로 장비 안전 성능을 인증하지 않는다. 출처의 위험평가/안전관련 제어 설계 범위: https://www.iso.org/standard/51528.html ; https://webstore.iec.ch/en/publication/112847 .

### 4.2 가드와 시간 순서

$\mathrm{Prot}$는 적합성이 확인된 주 보호 또는 승인된 대체 보호가 실제 유효하고 필요한 피드백이 검증된 상태, $\mathrm{Empty}$는 모든 위험구역의 점유가 0이며 확인 근거가 유효한 상태, $\mathrm{Closed}$는 실제 도어/접근 차단 및 작업 종료 확인, $\mathrm{Fresh}$는 해당 안전 근거 모두 신선하고 유효, $\mathrm{Binding}$은 현재 방문·트레일러·트랙터·운전자 및 세대 일치이다. 보호 설계의 현실적 근거는 §1–2, 수식 자체는 제안이다.

| 사건 | 보수적인 게임 가드 | 완료·실패 처리 |
|---|---|---|
| secureCmd | 도착, 맞는 차량, 안전한 위치, 장치 건전, 위험구역 비점유 | engaging; 아직 통행 허용하지 않음 |
| secureFeedback | 현재 명령과 일치하는 실제 체결 근거 | secured; 불가/불확실이면 alternatePending 또는 fault |
| altConfirm | 현장 규칙·권한이 승인하고 대체 구속이 실제 확인됨; 위험구역 안전 | alternateSecured. 승인 버튼만으로는 실패 |
| doorOpen | Prot, Fresh, 현장 작업 개시 | 실제 개방 완료 뒤 판 조작 가능 |
| deployCmd/feedback | Prot, 도어 개방, 판 적합성, 바닥/지지 확인 | deploying→deployed; 완료 전 통행 금지 |
| enter(i) | Prot, Fresh, 판 deployed·하중/접촉 적합, 작업구역 열림 | 실제 점유 집합에 i 추가; 완료 이벤트는 F를 일괄 지우지 않음 |
| exit(i) | 보호·판이 유효한 안전 철수 경로 | i만 제거. fault 시 신규 진입 금지 및 안전한 철수 절차를 별도 적용 |
| closeWork | Empty 및 작업 책임자 확인 | 신규 진입 차단; 화물 검증은 별도 |
| stowCmd/feedback | Empty, 신규 진입 차단, Prot, 판 무부하 | stowing→home; home 피드백 없으면 해제 불가 |
| doorClose | 판 home, Empty, 작업 종료 | 도어/접근의 실제 폐쇄 확인 |
| releaseCmd/feedback | Empty, Closed, 판 home, cargoOK, Fresh, Prot | releasing→released; 실제 완료 신호를 요구 |
| issue/deliver/ACK | 아래 $G_{clear}$, 현재 방문 토큰 및 권한 | 발행→전달→운전자 ACK 발송→제어기 수신 분리 |
| depart | 아래 $G_{move}$를 실제 이동 커밋 직전 재확인 | 가드 통과 시에만 물리 출차; 아니면 거부 사유 계측 |
| reopen/cancel/fault/rebind/timeout | 사건 발생 시 해당 승인 무효화 | 새 세대와 새 확인 필요; 고장이 사라졌다고 기존 허가 복원 금지 |

벤더마다 도어와 레벨러의 구체 순서 및 신호등 전이 시점이 다르므로 위 표는 보수적 공통 프로필의 가정이다. 실제 제품별 흐름을 덮어쓰지 않고 어댑터에서 순서 정의. 근거: https://www.assaabloyentrance.com/global/en/solutions/products/loading-dock-equipment/vehicle-restraint-systems/assa-abloy-de6190mr-manual-restraint-system ; https://www.bluegiant.com/Files/Manuals/Owner-s-Manuals/Vehicle-Restraints/038-538E_ML10_Owners_Rev-1-5_28-FEB-2025.aspx ; https://www.sentricsafetygroup.com/wp-content/uploads/2023/11/salvo-samd-kit-operating-procedure.pdf .

$$
G_{clear} = Empty\land Closed\land(P=home)\land(R=released)
\land G_{road}\land Fresh\land Binding\land Q
$$
$$
G_{move}=G_{clear}\land Permit(v,e,B,nonce,t)\land ACK(v,e,B,nonce).
$$

Permit/ACK는 현재 방문·세대·결합·nonce 일치, 미만료, 발행 주체 권한을 확인하는 불리언. 장비가 안전해도 디지털 ACK가 없으면 본 게임에서는 출차 거부한다. 반대로 ACK가 있어도 실물 상태 또는 관측이 불확실하면 거부한다. 키 교환형 현장도 실제 도크 프로필의 권한 전달 수단을 adapter로 표현할 수 있다. 디지털 ACK를 그 제품의 원래 사양이라고 주장하지 않는다.

같은 tick에서 REQUEST, EXIT, ACK, FAULT가 동시에 들어오더라도 임의의 우선순위만으로 안전성을 가정하지 않는다. 독립 사건으로 모든 가능한 순서를 검사하며, 상태 snapshot/version 확인과 이동 자체를 원자화한다. 타임아웃은 허가 폐기 사건이지 자동 승인 사건이 아니다. 고장 시 기계적으로 구속이 계속 유지되는지 등은 장비 사양에 따라 다르므로 별도 실제 상태로 다루고, 감지된 제어 고장만으로 '안전'을 가정하지 않는다.

### 4.3 안전 불변식

다음 식들은 시뮬레이터 계약(자체 제안)이다. $\mathbf G$는 모든 상태/전이에서 항상, $\mathbf X$는 다음 상태, $\mathrm{Move}$는 실제 트레일러가 도크에서 떨어지는 사건(단거리 이동 포함). 실제 값을 오라클로 사용하고 아래 가드의 관측값과 독립적으로 판정한다.

$$
\begin{aligned}
I_1&=\mathbf G((|F_{actual}|>0)\Rightarrow Prot_{actual}\land P_{actual}=deployed\land D_{actual}=open)\\
I_2&=\mathbf G((P_{actual}\ne home\lor D_{actual}=open)\Rightarrow Prot_{actual})\\
I_3&=\mathbf G(Move\Rightarrow |F_{actual}|=0\land P_{actual}=home\land D_{actual}=closed\land R_{actual}=released)\\
I_4&=\mathbf G(Move\Rightarrow C\land G_{road}\land Binding\land Fresh\land Q\land ACK_{current})\\
I_5&=\mathbf G((Fault\lor Timeout\lor Rebind\lor Reopen\lor Cancel)\Rightarrow\mathbf X\neg PermitValid).
\end{aligned}
$$

$|F|$는 위험구역 점유 주체 수(명/대의 합계, 구현에서는 고유 actor 수); $I_2$는 본 게임의 후면 도크 보수적 운용 모드에 한정한다. 예를 들어 도어를 열고 독립적인 추락방지 장치를 사용하는 다른 설비 구조를 법적으로 금지한다고 주장하지 않는다. 근거: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://www.osha.gov/enforcement/directives/std-01-11-007 ; https://www.assaabloyentrance.com/global/en/solutions/products/loading-dock-equipment/vehicle-restraint-systems/assa-abloy-de6190mr-manual-restraint-system .

갇힘키 프로필의 추가 불변식 예시: $keyLocation\in\{vehicle,transfer,panel,custody\}$ 단 하나의 장소만 보유. $D=open\Rightarrow keyLocation=panel$; 차량 측 격리 해제를 허용하는 key가 panel에 가둬져 있는 동안은 출차 불가. 키/번호의 일치 여부 및 분실·중복·손상은 별도 실패 처리. 근거: https://www.sentricsafetygroup.com/wp-content/uploads/2023/11/salvo-samd-kit-operating-procedure.pdf . 이 키의 물리 강도/복제 가능성/고장확률: not found.

안전 위반은 비용으로 상쇄할 수 없는 강제 실패이다. 영구 센서 고장 또는 무한 ACK 유실에도 반드시 출차한다는 진행성은 요구하지 않는다. 안전한 복구 절차가 존재하는 경우에만 조건부 진행성을 별도 검증한다.

## 5. 현장 사고 자료: 새 회귀 케이스

기존 일반 조사에서 사용한 114345.015 등은 반복하지 않고, 아래 신규 공개 OSHA 기록을 선정했다. 개별 사고 기록은 발생과 보고 내용을 보여 주지만 모든 원인이나 특정 제품의 결함을 확정하지 않는다. 아래의 추상 시험 변환은 자체 제안이다.

| OSHA 사고/집행 ID, 일자 | 공개 기록 요지 | 신규 회귀 시험 | 출처 URL |
|---|---|---|---|
| 132816.015, 2021-01-27 | 구속 및 조명 장치가 정상 작동했다고 기록되지만 작업자들이 신호를 무시하도록 지시받았다고 보고, 운전자에게 신호 목적이 전달되지 않았고 하역 중 차량 이탈 사고 | 신호 정상이어도 교육/권한/확인 생략하는 변형 실패; 정책이 독단으로 이동 승인 불가 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=132816.015 |
| 131323.015, 2020-10-05 | 차량 높이를 조정하기 위한 작업 이후 차량 측 격리가 복구되지 않은 상태에서 하역 계속; 기록에 약 30–45분 하역 후 이동 사고 | 높이/결합/구속 상태 변화 시 보호 재검증; 판 위 점유와 트레일러 내부 점유 둘 다 추적; last pallet≠clear | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=131323.015 |
| 202501581, 2009-02-04 | 서류가 가리키는 트레일러와 현재 도크 차량 혼동, 잘못된 트레일러에 트랙터 연결 후 작업 중 이동 | trailerId/visitId/tractorId 바인딩 확인, 도크 번호만으로 권한 부여 금지 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=202501581 ; https://www.osha.gov/ords/imis/establishment.inspection_detail?id=312905599 |
| 201370251, 1999-02-03 | 출하서류 처리 후 운전자가 하역이 끝났다고 추정했으나 재배치 작업이 계속되던 상황 | manifest complete 후 reopen, cargoRevision/permit 무효화, 무진동/예정 시간은 철수 증거 아님 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=201370251 |
| Inspection 308147453, 2004-12-03 | 구속장치가 걸려 해제되지 않는 상황에서 차량 재조정과 작업자 위치 미인지로 사고; 기록에 시야와 언어 장벽 | jam 상태와 maintenance exclusion zone; 후진·nudge도 일반 배차로 허용 금지; 감독자 승인과 실제 인원 확인 | https://www.osha.gov/ords/imis/establishment.inspection_detail?id=308147453 |
| Citation 951353.015/01001, 발행 2014-05-01 | OSHA는 하역 중 이동 위험을 기록하고 해당 장비 매뉴얼에 따른 점검, 고장 장치 사용 중단 및 작업자 교육을 가능한 시정책으로 제시 | inspectionDue, outOfService, authorizedRepair 및 교육 확인; 고장 이후 정상 상태 자동 복원 금지 | https://www.osha.gov/ords/imis/establishment.violation_detail?citation_id=01001&id=951353.015 |

세부 사고 원시 PLC 로그, 신호 상태 시계열, 정확한 고장 원인과 사고별 모든 인적 요인: not found. 202501581 직접 열기 요청은 타임아웃이었지만 OSHA 검색 인덱스에 상세 본문이 표시되었고 inspection 기록 검색 결과로 보완했다. Citation 951353.015도 직접 열기는 캐시 미스였고 OSHA 검색 인덱스 원문을 사용했다. 확인되지 않은 정보는 보완하지 않았다.

사고별 분모가 없으므로 이 사례들로 조기 출차 발생 확률을 산출할 수 없다. 실제 모든 도크 방문 중 사고 발생률, 작업자/운전자별 위반률, 구속 실패의 검출/무검출 확률, 신호등 설치 전후 대조군, 장비 교체 후 감소율: not found. 모든 장비가 모든 위험을 제거한다는 주장은 채택하지 않는다. 특히 사고 132816.015는 장비 보유·정상 작동과 실무 보호 준수의 차이를 보여 주는 사례이지 해당 브랜드의 평균 안전 성능을 추정할 근거가 아니다.

## 6. 대기 및 지연 비용: 업계 조사와 게임의 차이

### 6.1 산업 실측/설문 근거

Alex Leslie 및 Dan Murray, 2024년 9월, *Costs and Consequences of Truck Driver Detention: A Comprehensive Analysis*, American Transportation Research Institute(ATRI), 산업 연구보고서. 발행기관 소개 https://truckingresearch.org/2024/09/costs-and-consequences-of-truck-driver-detention-a-comprehensive-analysis/ ; 발행기관 발표(2024-09-10) https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; 저자진 감사문에 명시된 기여 연구자 Yue Shan의 공개 PDF 사본 https://yue-shan-econ.github.io/assets/Costs%20and%20Consequences%20of%20Truck%20Driver%20Detention.pdf . 발표 페이지 직접 열기는 403이었으나 검색 인덱스와 공개 보고서 본문·Figure 1 및 Table 8–9의 페이지 이미지로 교차 확인했다.

| 2023년 자료 | 수치와 분모 | 해석/사용 범위 |
|---|---|---|
| 운전자 설문, Figure 1 | 평균 정류장 중 detention 39.3%; 2시간 초과 9.9% | 미국 for-hire 운전자 설문 비교; 사내 private fleet 및 일부 특수 운송 제외. 인터록 지연 발생률 아님 |
| Figure 2 | dry van 32.6%, 냉장 56.2%, flatbed 26.2%, specialized 19.3%, 각 업종 운전자 평균 정류장 대비 | 업종 차이 존재; automotive inbound의 추정값 아님 |
| Figure 8 | 대기료를 청구하는 응답 운송사 중 67%는 2시간부터, 12%는 1시간부터, 6%는 3시간부터 | 계약 문턱에 대한 설문, 안전 타임아웃이 아님 |
| Table 8 | truckload 중앙 청구료 USD 50/h; refrigerated USD 60/h; specialized USD 80/h | 요금은 청구 기준. 실제 내부 운행 비용·실제 수금액과 동일시 금지 |
| Table 9 | truckload 연간 운전자/트럭당 detention 173.0h, 보상 비율 43.5%; refrigerated 209.4h, specialized 117.5h | 해당 보고서 방법론의 산출; 개별 도크 대기시간 분포 아님 |

표의 수치 출처: Leslie & Murray (2024), pp.9–10, 18, 25, https://yue-shan-econ.github.io/assets/Costs%20and%20Consequences%20of%20Truck%20Driver%20Detention.pdf . 위에서 driver survey의 detention 응답과 경제 분석에서 2시간 초과로 정의한 detention을 구분한다. 39.3%가 2시간 초과라는 해석은 잘못이다. 보고서는 연구용 수치이며 현장 안전 인터록을 생략했을 때 줄어드는 대기시간이나 사고율을 입증하지 않는다.

### 6.2 대기 원인과 시간 귀속

현장 측정 권장 이벤트: gateArrival, checkIn, dockAssigned, backedIn, secureCommand, secureFeedback, startHandling, lastTransfer, lastExit, closeWork, stowCommand, stowFeedback, doorClosed, releaseCommand, releaseFeedback, permitIssued, permitReceived, ackReceived, actualDeparture, gateExit. 실제 원인·겹침 기록도 포함한다. 운영 단계의 근거는 §2의 매뉴얼 및 운송 지연 구분 근거인 ATRI (2024)이다. 자체 비용식은 다음과 같다.

정류장 $v$의 $a_v$는 현장 도착시각, $b_v$는 도크 점유 시작, $s_v$는 작업 시작, $l_v$는 마지막 예정 화물 이동 종료, $d_v$는 물리 출차, $e_v$는 현장 출구 시각, 단위 s.

$$
T_{site}=e_v-a_v,\quad T_{queue}=b_v-a_v,\quad
T_{dock}=d_v-b_v,\quad T_{handlingSpan}=l_v-s_v,\quad
T_{post}=d_v-l_v.
$$

$T_{post}$에는 안전 철수, 판/도어/구속 확인, 허가 전달 외에 업무·서류 대기도 섞일 수 있다. 그 전부를 인터록 비용이라 이름 붙이지 않는다. 실제 safety hold는 다른 출발 조건이 모두 만족된 상태에서 안전 조건이 거부하는 시간으로 별도 정의:

$$
T_{hold,v}=\int_{b_v}^{d_v}\mathbf1\{Q_v(t)\land ReadyOther_v(t)\land\neg G_{move,v}(t)\}\,dt .
$$

$ReadyOther$는 안전 가드를 제외한 다음 목적지, 운전자 운행 가능, 차량/화물 업무 준비 등 이미 정의된 비안전 출발 조건이다. 안전 근거 중 구속·판·점유·허가 등의 원인이 동시에 실패하면 원인 플래그를 복수 저장하지만 $T_{hold}$에 중복 합산하지 않는다. 이동 요청이 너무 일찍 발행된 경우 요청 시점부터 모두 안전장치 탓으로 돌리지 않는다. 추가적인 실제 안전절차 지연의 인과효과는 물리 위험을 허용하지 않는 두 안전한 정책을 같은 시드로 비교해 측정한다.

본 게임 30초/tick에서 $\Delta_h=30/3600=1/120$ h/tick. $c_{tractor},c_{trailer},c_{driver},c_{loader}$는 자원별 비용 단위/시간, $I_r(t)$는 해당 자원이 실제로 점유/비가용한지 나타내는 지표이다. $h_j$는 화물 $j$의 재고 시간당 단가(비용 단위/h), 화물이 트레일러에 존재하는 구간을 $\mathcal T_j$로 둔다.

$$
C_{dock,v}=\sum_{r\in\{tractor,trailer,driver,loader\}}c_r\int I_{r,v}(t)\frac{dt}{3600}
+\sum_{j\in L}h_j\int_{\mathcal T_j}\frac{dt}{3600}.
$$

이 식의 실제 적용은 기존 전체 시간 장부에 이미 반영된 자원/재고 비용의 배분인지, 새 추가 비용인지 먼저 결정한다. 이미 부과된 임금·감가상각·재고비를 또 더하지 않는다. 드롭된 트레일러의 체류 동안 다른 곳에서 일하는 트랙터/운전자의 비용을 그 도크에 자동 귀속하지 않는다. 연료/공회전은 실제 엔진 상태별 모델과 중복 방지. 대기열과 작업시간이 겹치는 여러 차량에는 각각 자원 시간 귀속, 도크 용량 이용률은 도크 점유시간을 분모로 별도 계산.

계약상 대기료는 별도 원장:

$$
Fee_v=f_v\max(0,(t_{billEnd,v}-t_{billStart,v})/3600-\theta_v),
\quad Received_v=\rho_v Fee_v.
$$

$f_v$는 계약 요율(USD/h 등 통화/h), $\theta_v$는 계약 무료시간(h), $\rho_v\in[0,1]$는 실제 수금 비율. 이 선형식은 시간 단위 올림, 상한, 면제, 귀책 요건이 없는 단순 계약 가정이다. ATRI 수치는 민감도 분석의 참고이며 게임 비용 단위로 자동 환산하지 않는다. 관행 근거: ATRI (2024) Figure 8 및 Table 8–9, https://yue-shan-econ.github.io/assets/Costs%20and%20Consequences%20of%20Truck%20Driver%20Detention.pdf .

예시(자체 산술, 실제 공장 계측 아님): 출차 요건을 제외한 업무 준비가 끝난 뒤 안전 처리 3분(6 tick)이 발생하고 계약 무료시간 2시간을 이미 소진했다는 단순 가정에서 USD 50/h 계약이면 추가 청구액 USD 2.50이다. 이는 운전자/트랙터·트레일러 실제 시간 비용도, 사고 비용도 아니다. 보호를 건너뛰는 인센티브로 사용해서는 안 된다.

유한 run 끝에 미출차 방문의 체류/안전 대기는 $H$에서 절단하여 현재까지 누적한다. 미완료 방문 수와 관측된 대기 시간을 따로 공개하고, 끝까지 완료된 방문만 평균을 산출하면 선택 편향이 발생할 수 있으므로 완료군/미완료군을 구분한다. 게임의 기존 장부 및 OTIF(내부 브리프)를 그대로 사용할 때도 안전 위반 0을 상위 판정 계약에 둔다.

### 6.3 계측 지표

| 지표 | 분자 / 분모 | 용도 |
|---|---|---|
| unsafeDepartureRate | 실제 위험 출차 건수 / 실제 출차 건수 | 0이 강제 조건; 분모 0이면 undefined, 정상 경로 별도 검증 |
| rejectedMoveRate | 거부된 출차 시도 / 전체 출차 시도 | 안전 제어 작동 지표, 사고율 아님 |
| holdPerVisit | 관측창 내 안전 대기 초 / 전체 방문(미완료 포함) | 처리량과 보호 비용의 변화 |
| falseClear | 실제 비안전인데 안전 허가 발행 수 / 허가 발행 수 | 독립 물리 오라클 검증 |
| modeRate | 대체 보호가 실제 검증된 방문 / 전체 방문 | 프로필별 운영; 현장 미측정 빈도 not found |
| equipmentFaultRate | 감지 고장 수 / 장치 사용 시간 또는 작동 사이클(둘 중 정의 명시) | 실제 신뢰성 자료 수집 |
| tractorTrailerTime | 트랙터 비가용 시간 / 트레일러 점유시간을 각각 보고 | live/drop-and-hook 차이 |
| ackLatency | 현재 허가 발행부터 현재 ACK 수신까지 초, 관측완료 분포 + 유실 수 | 타이머 검증, 비용 귀속 |

모두 제안 지표이며 표의 수치가 보편적 실측값이라고 주장하지 않는다. 근거: 장치 상태 및 통신의 구분 https://www.bluegiant.com/Files/Manuals/Owner-s-Manuals/Vehicle-Restraints/038-538E_ML10_Owners_Rev-1-5_28-FEB-2025.aspx ; 체류·요금 분리 https://yue-shan-econ.github.io/assets/Costs%20and%20Consequences%20of%20Truck%20Driver%20Detention.pdf .

## 7. 실제 실행한 실무 확장 상태기계 전수 검사

### 7.1 모델의 범위

기존 일반 조사에 있는 45-state 원자적 모델을 그대로 복사하지 않고, 이번 조사에서 확인한 벤더의 실무 차이와 사고 사례를 포함하도록 새 Python 모델을 작성해 실행했다. 외부 라이브러리 불필요. 이 모델은 안전 제어 로직의 유한 추상화이며 실제 제품의 PLC 구현 또는 전체 시뮬레이터 코드는 아니다.

상태 R: 0 released, 1 engaging, 2 primary secured, 3 primary releasing, 4 alternative pending(보호 미확인), 5 alternative secured, 6 alternative releasing. P: 0 home, 1 deploying, 2 deployed, 3 stowing. door: 0 closed, 1 open(이 코드에서는 도어 실제 완료 사건으로 추상화). occ: bit 0/1의 두 독립 점유 주체(예: 지게차와 다른 작업자), 0~3. done은 작업 종료·재진입 차단, cargo는 화물 검증, healthy는 검출된 제어 고장이 없는지, match는 현재 이동 바인딩과 권한의 일치 여부, req는 배차 요청, msg는 0 없음→1 발행→2 전달→3 ACK 발송→4 ACK 수신, out은 실제 출차 여부. 모든 상태는 무차원.

명령과 레벨러·구속 완료 피드백은 독립 사건. 대체 보호는 별도 검증 사건. 작업자 두 명을 독립 출입시킨다. 고장 감지 후 보호는 유지된다고 가정하되 신규 출입/허가를 금지하며 안전 철수는 가능하도록 보수적으로 제한한다. 정상 모델에서 검증된 피드백은 실제 상태와 일치한다고 가정한다. 무검출 허위 점유를 별도 mutation으로 검사한다. stale_ack는 현재 세대 불일치로 분류되어 거부되는 메시지이다. match는 현재 방문의 동일 트레일러에 대한 트랙터/권한 바인딩의 참/거짓 추상화이고, 실제 다중 트레일러 ID의 교체를 구현한 것이 아니다. 잘못된 실제 방문의 식별/검증 문제 전체를 증명하지 않는다.

전수 방법: 초기 상태에서 BFS를 실시, 도달 상태마다 36개 사건 모두 실행. 가드 거절·유실 후 대기·늦은 메시지 등 self-loop도 검사 수에 포함한다. 새 상태는 한 번만 큐에 넣는다. out 상태는 종단이다. 도달 상태 그래프가 포화되면 해당 상태공간의 모든 유한 사건 순서(짧은 순서를 포함)를 커버한다. 이는 임의의 실제 시간·연속적 힘이나 실제 멀티도크 시스템 전체에 대한 증명이 아니다. 정상 모델 최대 최단 거리 14는 14개보다 긴 사건을 제외한다는 뜻이 아니다. 상태가 같은 모든 경로의 이후 행동이 동일한 Markov 추상화라는 가정 하에, 그래프에 있는 반복·장시간 유실도 안전성에 관하여 검사된다. 공정성/무한 경로 진행성은 미검증.

현장 모델 근거: §2의 Blue Giant, ASSA ABLOY, Kirk/Salvo 사례, §5의 사고 기록. 코드와 숫자는 자체 작성·실행이며 기존 보고서의 일반 형식검증 이론을 반복하지 않는다.

### 7.2 재현 코드 (Python 3)

아래 코드로 보고서의 표를 재현할 수 있다. 예제는 실제 장비에 연결하지 않고 오직 상태 탐색을 실행한다.

~~~python
from dataclasses import dataclass, replace
from collections import deque, Counter

@dataclass(frozen=True)
class S:
    r:int=0; p:int=0; door:int=0; occ:int=0
    done:int=0; cargo:int=0; healthy:int=1; match:int=1
    req:int=0; msg:int=0; out:int=0

E=('secure_cmd secure_feedback engage_fail alt_confirm door_open deploy_cmd '
   'deploy_feedback enter1 enter2 exit1 exit2 close_work check_cargo '
   'stow_cmd stow_feedback door_close reopen release_cmd release_feedback '
   'wrong_binding correct_binding request cancel issue deliver ack_send '
   'ack_recv drop_permit drop_ack stale_ack timeout fault repair depart '
   'nudge wait').split()

def step(s,e,mode='normal'):
    if s.out: return s
    r,p,d,f,c,g,h,b,q,m,_=tuple(s.__dict__.values())
    secured=r in (2,5) or (mode=='code_only' and r==4)
    empty=(f==0 or mode=='blind')
    ident=(b==1 or mode=='wrong_id')
    ready=(r==p==d==0 and empty and c and g and h and ident and q)
    u=lambda **kw: replace(s,**kw)
    if e=='secure_cmd' and h and ident and r==p==d==0 and empty:
        return u(r=1,done=0,cargo=0,msg=0)
    if e=='secure_feedback' and h and r==1: return u(r=2)
    if e=='engage_fail' and r==1: return u(r=4,msg=0)
    if e=='alt_confirm' and h and r==4 and p==d==0 and empty: return u(r=5)
    if e=='door_open' and h and secured and not c and p==d==0: return u(door=1)
    if e=='deploy_cmd' and h and secured and d and not c and p==0: return u(p=1)
    if e=='deploy_feedback' and h and p==1: return u(p=2)
    if e in ('enter1','enter2') and h and secured and p==2 and d and not c:
        return u(occ=f | (1 if e=='enter1' else 2))
    if e in ('exit1','exit2') and p==2 and d and r in (2,5):
        return u(occ=f & ~(1 if e=='exit1' else 2))
    if e=='close_work' and h and secured and d and p in (0,2) and empty: return u(done=1,msg=0)
    if e=='check_cargo' and h and c and empty and secured: return u(cargo=1)
    if e=='stow_cmd' and h and secured and c and empty and p==2: return u(p=3)
    if e=='stow_feedback' and h and p==3: return u(p=0)
    if e=='door_close' and h and secured and c and empty and p==0: return u(door=0)
    if e=='reopen' and h and secured and c and empty and p in (0,2): return u(done=0,cargo=0,msg=0)
    if e=='release_cmd' and h and secured and c and g and empty and p==d==0:
        return u(r=3 if r==2 else 6,msg=0)
    if e=='release_feedback' and h and r in (3,6): return u(r=0)
    if e in ('wrong_binding','correct_binding') and r==p==d==0 and f==0:
        v=int(e=='correct_binding')
        return s if b==v else u(match=v,msg=0)
    if e=='request': return u(req=1)
    if e=='cancel': return u(req=0,msg=0)
    if e=='issue' and ready and m==0: return u(msg=1)
    if e=='deliver' and ready and m==1: return u(msg=2)
    if e=='ack_send' and ready and m==2: return u(msg=3)
    if e=='ack_recv' and ready and m==3: return u(msg=4)
    if e=='drop_ack' and m==3: return u(msg=2)
    if e in ('drop_permit','timeout'): return u(msg=0)
    if e=='fault': return u(healthy=0,msg=0)
    if e=='repair' and not h: return u(healthy=1,msg=0)
    if e=='depart' and ((ready and (m==4 or mode=='no_ack' and m>=2)) or (mode=='dispatch' and q)):
        return u(out=1)
    return s  # stale_ack, nudge, wait, rejected guards

def physical(s):
    return s.r==s.p==s.door==s.occ==0 and s.done==s.cargo==1

def violation(s):
    return ((s.p!=0 or s.door or s.occ) and s.r not in (2,5)) or (s.occ!=0 and (s.p!=2 or not s.door or s.done))

def check(mode):
    root=S(); todo=deque([root]); prev={root:()}; depth={root:0}; count=Counter(); first={}
    def trace(s):
        a=[]
        while prev[s]: s,e=prev[s]; a.append(e)
        return list(reversed(a))
    def hit(k,s,e):
        count[k]+=1
        if k not in first: first[k]=trace(s)+[e]
    while todo:
        s=todo.popleft()
        for e in E:
            t=step(s,e,mode); count['checks']+=1
            if t!=s: count['changes']+=1
            if not s.out and t.out:
                count['depart']+=1
                if not physical(s): hit('unsafe_depart',s,e)
                if not (s.healthy and s.match and s.req and s.msg==4): hit('permit_violation',s,e)
                if s.occ: hit('occupied_depart',s,e)
            if t not in prev:
                prev[t]=(s,e); depth[t]=depth[s]+1; todo.append(t)
                if violation(t): hit('unsafe_states',s,e)
    return len(prev),max(depth.values()),dict(count),first

if __name__=='__main__':
    print('events',len(E))
    for mode in ('normal','dispatch','code_only','blind','no_ack','wrong_id'):
        print(mode,check(mode))
    good='secure_cmd secure_feedback door_open deploy_cmd deploy_feedback enter1 enter2 exit1 exit2 close_work check_cargo stow_cmd stow_feedback door_close release_cmd release_feedback request issue deliver ack_send ack_recv depart'.split()
    def run(a):
        s=S()
        for e in a: s=step(s,e)
        return s
    for name,a in [
        ('good',good),
        ('missing_ack',good[:-3]+['depart']),
        ('lost_ack',good[:-2]+['drop_ack','ack_recv','depart']),
        ('stale',good[:-2]+['stale_ack','depart']),
        ('timeout',good[:-1]+['timeout','depart']),
        ('fault',good[:-1]+['fault','depart']),
        ('wrong_binding',good[:-1]+['wrong_binding','depart']),
        ('one_left', [e for e in good if e!='exit2']),
        ('missing_release_feedback',[e for e in good if e!='release_feedback']),
        ('alt',good[:1]+['engage_fail','alt_confirm']+good[2:]),
        ('alt_code_only',[e for e in good[:1]+['engage_fail']+good[2:]])
    ]:
        print(name,run(a))
~~~

### 7.3 실행 결과

| 모드 | 도달 상태 | 최대 최단 거리 | 상태-사건 검사 | 상태 변화 | 출차 전이 | 위험 출차 전이 | 점유 출차 전이 | 절차 위반 출차 전이 | 물리 불변식 위반 상태 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 157 | 14 | 5652 | 502 | 1 | 0 | 0 | 0 | 0 |
| dispatch | 236 | 14 | 8496 | 581 | 80 | 72 | 12 | 79 | 0 |
| code_only | 213 | 14 | 7668 | 670 | 1 | 0 | 0 | 0 | 48 |
| blind | 496 | 20 | 17856 | 1598 | 4 | 3 | 3 | 0 | 339 |
| no_ack | 159 | 14 | 5724 | 504 | 3 | 0 | 0 | 2 | 0 |
| wrong_id | 298 | 15 | 10728 | 956 | 2 | 0 | 0 | 1 | 0 |

표는 실제 코드 실행값. 출차 전이는 종단으로 향하는 고유 상태-사건 간선 수이고, 물리 불변식 위반 상태는 처음 발견된 고유 상태 수이다. 전이 수와 상태 수는 서로 다른 분모이며 실제 사고 발생 건수 또는 확률이 아니다. 출차 전이 1이라는 것은 도달 상태가 합쳐지는 추상 모델에서 출차 가능한 상태가 하나라는 뜻이지 정상 운영 경로가 하나라는 뜻이 아니다.

- normal: 안전한 실제 하역과 대체 구속 완료 후 각각 출차 성공 경로 존재. 위험 출차 및 중간 불변식 위반 0.
- dispatch: 요청만으로 이동 허용; 보호/작업 종료/화물 확인 없이 이동할 수 있어 실패. 위험 출차와 점유 출차를 각각 기록.
- code_only: 대체 구속 확인을 생략한 상태를 보호 상태로 간주. 정상적인 해제·허가 후 실제 출차만 보면 위험 출차가 0이어도 개방/작업 중 불변식 위반 48개로 실패.
- blind: 점유 확인의 무검출 오류를 극단적으로 모델링. 실제 작업자가 남아도 가드에 empty로 전달되는 변형. 실제 센서 고장률이나 복수 채널 공통원인 확률은 아님.
- no_ack: 운전자 ACK 수신 없이 출차. 물리적 위험이 꼭 발생하지 않아도 절차 위반으로 실패.
- wrong_id: 식별 불일치 무시. 현재 방문의 물리적 보호가 이미 해제된 상태에서도 잘못된 이동권한을 수용하므로 실패.

### 7.4 반례와 회귀 시험

의도적으로 결함을 주입한 시뮬레이터의 반례를 기록한다. 실제 장치 우회 절차가 아니며 모든 변형은 운영 모델 채택 금지.

| 시험 | 시퀀스/조작 | 실행 결과 |
|---|---|---|
| 정상, 두 주체 | good 전체 | out=1, occ=0, msg=4 |
| ACK 미발송 | good에서 deliver 뒤 depart | out=0, msg=2 |
| ACK 유실 | ACK 발송 뒤 drop_ack, ack_recv, depart | out=0, msg=2 |
| 이전 ACK | ACK 발송 뒤 stale_ack, depart | out=0, msg=3 |
| 만료 | 현재 ACK 수신 뒤 timeout, depart | out=0, msg=0 |
| 고장 | 현재 ACK 수신 뒤 fault, depart | out=0, healthy=0, msg=0 |
| 차량 식별 변경 | 현재 ACK 수신 뒤 wrong_binding, depart | out=0, match=0, msg=0 |
| 다른 사람 잔류 | good에서 exit2 누락 | out=0, occ=2 |
| 해제 완료 미수신 | good에서 release_feedback 누락 | out=0, r=3 |
| 대체 보호 정상 | engage_fail 뒤 alt_confirm 및 이후 정상 절차 | out=1 |
| 대체 승인만 있음 | alt_confirm 없이 진행 시도 | out=0, r=4 |
| dispatch 결함 | request, depart | 최단 위험 출차 반례 |
| code_only 결함 | secure_cmd, engage_fail, door_open | 최단 중간 안전 위반 |
| blind 결함 | 정상 체결·전개·enter1 뒤 close_work, 후속 전이 | 실제 점유 상태에서 종료 승인 및 위험 출차 가능 |
| no_ack 결함 | 안전한 빈 방문에서 허가 deliver 뒤 depart | ACK 누락 출차 |
| wrong_id 결함 | 안전한 빈 방문에서 release_feedback 뒤 wrong_binding, request, issue, deliver, ack_send, ack_recv, depart | 불일치 권한의 출차 |

반례의 구체 경로는 위 코드의 check(mode)가 출력한다. 수동 대체가 완전히 불가능하도록 만드는 것이 아니라 실제 보호 확인 후 정상적으로 출차하는 경로도 테스트했으므로 해당 안전 결과는 출차를 모두 금지하여 공허하게 만족하는 것이 아니다. 코드 실행은 정상 및 5개 결함 변형과 위 대표 경로들을 실제 검사하였다.

### 7.5 검증 한계 및 다음 실무 시험

- 두 점유 주체, 단일 방문, 단일 도크, 추상화된 현재 바인딩. 다수 도크/트레일러 재할당·다중 키·실제 ID/nonce 공간·유한 메시지 큐·이전 방문의 오래된 ACK 전체는 미검증.
- 레벨러·구속의 명령-완료는 분리했지만 도어 실제 이동과 명령은 하나의 사건으로 추상화했다. 기계 보호는 fault에도 유지되는 가정이다. 기계 파손/구속 풀림, 실제 힘과 크리프, 공통원인 고장, 전원 상태에 따른 장비 거동, 인명 감지 실패, 고장 진단 시간 및 안전 철수 방식은 실제 보호장치 자료 필요.
- 정상 모델에서 repair는 적합한 수리·재확인 완료로 추상화하고 이전 허가는 폐기한다. 복구 SOP가 현장에 실제로 존재하는지 및 시간은 별도 확인. nudge는 안전 모델에서 항상 거부되는 사건이다. jam 정비용 예외 경로는 미구현이며 안전한 실제 현장 절차를 얻은 후 별도 모델을 구성해야 한다.
- close_work와 cargo 검증은 실제 작업자 확인과 정확한 화물 물리 검사라는 가정. 화물 고정·축하중·판 용량의 계산, 별도 support 및 coupling 동역학은 §3 제안만 하였고 이 코드에서는 한 불리언으로 축약했다.
- 시간 논리 식 I1–I4에 대응하는 축약된 물리 및 절차 오라클을 검사했다. I5의 모든 실제 세대·메시지 추적을 구현한 것은 아니다. 별도 deadline, 지속시간, 동시 사건의 벽시계 시간, 무한 경로 진행성에 대한 검증도 하지 않았다.
- 30초 tick 기반 게임 실제 스케줄러와 제어기/운송 물리 엔진 연결, 현장 HIL 테스트, IEC/ISO 적합성 인증, 실제 장치 손상 시험, 현장 사고 감소 검증은 미실시.
- PDF 페이지 이미지 확인은 ATRI Figure 1 및 Table 8–9에 성공했다. Blue Giant ML10 매뉴얼, DGUV p.108, SAMD 절차, Blue Giant 2026 카탈로그에 대한 페이지 이미지 호출은 캐시 미스로 실패하여 PDF 추출 텍스트를 근거로 사용했다. 페이지 이미지까지 모두 검증했다고 주장하지 않는다.

## 8. 현장 관행과 이상화된 방법 사이의 간극 및 적용 계획

| 문제 | 현장 자료가 보여주는 간극 | 게임 대응 | 근거 URL |
|---|---|---|---|
| 장치 호환성 | 장비별 체결 형상·정격과 구속 불가 상황이 존재 | 제품 프로필 및 적합성 판정, 미확인 장비는 임의 허용 금지 | https://www.bluegiant.com/Files/Manuals/Owner-s-Manuals/Vehicle-Restraints/038-538E_ML10_Owners_Rev-1-5_28-FEB-2025.aspx |
| 공통 순서 | 수동 구속, 센서 고임, 키 교환의 권한 전달 방식이 다름 | 공통 안전 계약 + 장치 어댑터, 단일 불변식 | https://www.assaabloyentrance.com/global/en/solutions/products/loading-dock-equipment/vehicle-restraint-systems/assa-abloy-de6190wc ; https://www.sentricsafetygroup.com/wp-content/uploads/2023/11/salvo-samd-kit-operating-procedure.pdf |
| 자동화 신뢰 | 기능이 정상이어도 신호 무시 사례 존재 | 신호/인지/물리 보호 상태 분리; 위반은 명시적 fault 시험 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=132816.015 |
| 분리 차량 | 잘못된 트레일러로 결합할 수 있음 | 방문별 ID와 세대 확인, 다음 정류장 재검증 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=202501581 |
| 지연 최적화 | 계약 무료시간과 실제 지연·실제 수금이 다름 | 대기·하역·안전 확인·청구 원장 분리 | https://yue-shan-econ.github.io/assets/Costs%20and%20Consequences%20of%20Truck%20Driver%20Detention.pdf |
| 형식 안전성 | 표준의 안전 관련 제어 검증 범위와 추상 논리 검사만의 범위는 다름 | 실제 장치 적합성과 모델체크를 두 게이트로 분리 | https://www.iso.org/standard/51528.html ; https://webstore.iec.ch/en/publication/112847 |

논쟁/미확인 판정: 기계식 구속과 갇힘키, 전자 제어 중 어느 것이 모든 현장에서 항상 우수하다는 비교, 모든 운전자/작업자에게 디지털 ACK가 의무라는 주장, 특정 restraint가 특정 비율로 사고를 감소시킨다는 인과 주장은 not found. 현장 SOP와 물리 보호의 효과는 위험 조건 및 장비 구성에 따라 검증한다. 이 관점에서 학술적 형식검증 알고리즘 자체를 새로 조사하는 대신 현장 고장·사고·벤더 시퀀스로 추상화의 가정을 시험했다. 학계 전체가 장비·작업자를 무시한다는 주장은 하지 않는다.

### 8.1 단계별 작업·검증 계약

1. 도크 장비 인벤토리: restraintType, compatibleVehicles, rating, lipGeometry, powerFailureBehavior, controller/indicator, alternativeProcedure, inspection records, local rules를 저장. 현장 자료 없으면 unknown.
2. 정류장 도착, 구속/판 피드백, 개별 출입, 작업 종료, 화물 검사, 물리 해제, 방문/차량별 권한 및 출차를 사건으로 기록. 트랙터·트레일러·화물 위치와 권한을 각각 소유.
3. 상태기계 전수검사 + 독립 오라클 + mutation test를 CI에 둔다. 정상 출차 경로도 검사하고 거부 사유가 완전한지 확인한다. 실제 게임의 모든 출차 진입점(야드 이동·단거리 재배치 포함)을 보호 경로 하나로 통과시킨다.
4. 대표 사고를 회귀 시험으로 재현하되 사고 빈도를 임의 보정하지 않는다. 재방문·잘못된 차량·다중 작업자·이전 방문 메시지·통신 손실·구속/판/도어 명령 실패·센서 stuck-safe·전원 실패·강제 이동·정비 위험까지 확장한다. 강제 이동은 정당한 출차가 아니라 incident로 기록한다.
5. 안전한 두 정책만 동일 시드로 비교한다. 안전 위반 및 중간 위반 0을 선행 합격 조건으로 둔 뒤 OTIF, 자원별 체류, 안전 대기, 현장 계약 대기료, 정지 및 지각 장부를 비교한다. 실물 장치 시험의 목표 안전수준은 현장 위험평가 후 별도 검증.
6. 추가 자료 수집: 익명화된 방문 ID와 타임스탬프, 장치 모델 및 실제 설정, 작업 모드, 각 확인 주체·상태, 고장·수리·교육 기록, 대기료 계약 및 실제 수금. 모델 fit과 holdout 검증을 분리하고 기존 장부와 중복 합산 방지.

### 8.2 아직 확보하지 못한 자료

| 요구 사항 | 조사 결과 |
|---|---|
| 실제 공장별 설비/작업 절차/정격/인터록 PLC 또는 안전회로 | not found |
| 보편적 조기 출발 위험률(전체 도크 방문 또는 실제 출차 분모), 장치별 인과적 사고 감소율 | not found |
| 벤더별 현장 작동시간·해제시간 분포, 허용 검출 지연, ACK 재전송 지연, 고장 감지/무검출률, 고장 복구 시간 | not found |
| 국제표준 전문의 세부 시험 조건과 해당 도크 안전기능별 PLr/SIL 선정 근거 | not found |
| 사고별 원시 이벤트 및 실제 작업자/운전자 인지 로그 | not found |
| 공개된 현장 도크 전용 완전한 PLC/TLA+/Promela 검증 소스와 현장 실측을 결합한 사례 | not found; 공개 벤더 시퀀스는 있음 |
| 미국 업계 자료의 자동차 제조 전용·지역별 안전 인터록 지연 비용, 실제 게임 비용 단위 환산 | not found |
| 실제 TAKT 엔진 통합 후 전수검사 및 동일 시드 성능 비교 | 미실시; 독립 추상 모델만 검사 |

문헌·표준·사고의 확인 결과와 제안은 구분하였다. 사용자 요청에 따라 일반 조사에 없는 공급자 운영 매뉴얼, DIN/IEC/DGUV, 추가 OSHA 사고 및 ATRI 2024를 우선 사용했다. 법적 판단과 장비 운전·설치·정비 지침의 최종 판단을 시뮬레이터의 상태 검사로 대체하지 않는다.

## 9. 이 시각에서 우리 사례에 달라지는 것 → 출처

| ID | 채택/변경할 내용 | 직접 근거 URL |
|---|---|---|
| P01 | 구속·판의 명령/작동 중/완료 및 미확인 상태 분리. 도어 양방향 인터록과 장비별 프로필 | https://www.assaabloyentrance.com/global/en/solutions/products/loading-dock-equipment/vehicle-restraint-systems/assa-abloy-de6190mr-manual-restraint-system ; https://www.bluegiant.com/Files/Manuals/Owner-s-Manuals/Vehicle-Restraints/038-538E_ML10_Owners_Rev-1-5_28-FEB-2025.aspx |
| P02 | 관리자 대체 승인과 실제 대체 구속 확인 분리, 고장 장치 격리 | https://www.osha.gov/enforcement/directives/std-01-11-007 ; https://www.bluegiant.com/Files/Manuals/Owner-s-Manuals/Vehicle-Restraints/038-538E_ML10_Owners_Rev-1-5_28-FEB-2025.aspx |
| P03 | 내외부 신호·키·ACK 및 실제 차량 해제 구분, 키 교환 방식도 지원 | https://www.sentricsafetygroup.com/wp-content/uploads/2023/11/salvo-samd-kit-operating-procedure.pdf ; https://www.sentricsafetygroup.com/castell-application-case-study-west-thurrock/ ; https://www.assaabloyentrance.com/global/en/solutions/products/loading-dock-equipment/vehicle-restraint-systems/assa-abloy-de6190wc |
| P04 | 실제 판 정격, 겹침, RIG 호환성, 구속 정격을 출처별 수치·단위로 관리 | https://publikationen.dguv.de/widgets/pdf/download/article/3696 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://webstore.ansi.org/standards/mhia/ansimh302022 ; https://www.bluegiant.com/getattachment/f8c18fa8-ccfb-491b-a14c-2c4efcbd3e0b/Vehicle_Restraints_Brochure_2026.pdf?ext=.pdf&lang=en-us |
| P05 | 다중 주체 점유·높이 조정·재작업·신호 인지 실패를 별도 사건과 회귀 케이스로 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=131323.015 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=132816.015 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=201370251 |
| P06 | 트레일러/트랙터/화물 분리, 새 방문·차량 ID 확인, 매 하역·출차 적재 및 고정 재검증 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=202501581 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.fmcsa.dot.gov/regulations/cargo-securement/cargo-securement-rules |
| P07 | 재조정·정비 중 출차 금지, 고장 장치 사용 중단 및 안전 확인 기록 | https://www.osha.gov/ords/imis/establishment.inspection_detail?id=308147453 ; https://www.osha.gov/ords/imis/establishment.violation_detail?citation_id=01001&id=951353.015 |
| P08 | 추상 정상 모델 157 상태/5,652 검사, 결함 변형·ACK 유실·정상 성공 경로를 CI 계약으로; 실제 기능안전과 별도 | 자체 실행 §7; https://www.iso.org/standard/51528.html ; https://webstore.iec.ch/en/publication/112847 |
| P09 | 대기 원인별 시간과 트랙터·트레일러 비용, 실제 수금 및 계약 비용 분리; 안전 위반은 무조건 실패 | https://yue-shan-econ.github.io/assets/Costs%20and%20Consequences%20of%20Truck%20Driver%20Detention.pdf ; https://www.osha.gov/enforcement/directives/std-01-11-007 |
| P10 | 법적 요구와 현장 프로필 분리, 미확인 고장률·타이머·PLr/SIL·실제 공장 사양 임의 입력 금지 | https://www.dinmedia.de/en/standard/din-en-1398/112513492 ; https://law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1029039669 ; https://www.iso.org/standard/73481.html ; https://webstore.iec.ch/en/publication/112847 |
