---
id: X030-webgpt
question_id: X030
domain: dispatch-loading
source: webgpt
title: 도크 안전 인터록과 조기 출발 방지
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #6 — 도크 체류시간을 줄이는 정책이 안전 확인 절차를 생략하지 못하게 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X030 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X030 연구보고서 — 비동기 배차·하역 환경의 도크 안전 상태기계, 인터록 및 전수검사

조사 기준일: 2026-11-28. 대상: 지역 제조 물류 게임의 트레일러·트랙터·화물·정류장 분리형 이산사건 엔진. 일반 웹 검색으로 OSHA 원문, 해석서, 집행 기록, 영국 HSE, EU·독일·한국 공개 법령, 장비 제조사 및 형식검증 원 논문을 조사했다. 딥리서치는 사용하지 않았다.

## 0. 결론 및 채택 판정

**배차 완료, 상하차 완료, 안전 출차 허가는 반드시 서로 다른 사건이어야 한다.** 배차원이 다음 목적지를 결정해도 도크 소유자가 안전 상태를 확인하고 물리적 구속을 안전하게 해제하며 운전자와 현재 방문에 대한 허가 확인을 교환할 때까지 도크를 떠날 수 없어야 한다. 출차 허가는 기존 예약·배차 점수와 무관한 강제 제약이다.

OSHA의 실제 사고 기록에는 지게차가 트레일러에 남아 있는 상태에서 차량이 움직인 사례 및 지게차의 진입과 차량의 이동이 겹친 사례가 있다. 영국 HSE는 의도치 않은 조기 출발(driveaway)과 작업 중 충격 등에 의한 미끄러짐(creep)을 구분한다. 이 때문에 단일 'loadingDone' 플래그는 실제 위험의 표현으로 부족하다고 판단한다. 근거: https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=114345.015 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=145143.015 ; https://www.hse.gov.uk/workplacetransport/sitebased.htm .

**본 연구의 실행 결과:** 자체 작성한 유한 상태 추상모델을 Python으로 실제 전수 검사했다. 정상 모델에서 도달 가능한 상태 45개, 상태-이벤트 검사 1,080개, 상태가 변하는 검사 161개, 위험 출발 0개, 허가 확인 위반 0개, 중간 안전 불변식 위반 0개. 반대로 배차만으로 출발하는 변형은 위험 출발 전이 17개, 무검출 허위 안전 센서 변형은 위험 출발 전이 1개가 있었다. 이 수는 사고 확률이 아니라 본 보고서 §7에 포함된 코드의 그래프 검사 결과다. 독립 문헌의 성능값이 아니며 실제 제품에 대한 인증도 아니다.

### 0.1 근거 분류 및 가정

- [법] 해당 관할에서 적용되는 법규 문언. 적용 주체, 적용 범위 및 예외 별도.
- [공식 지침/집행] 감독기관의 권고, 해석 또는 개별 집행 사례. 법규 그 자체와 구분.
- [관행 사례] 제조사 공개 제어 시퀀스 및 산업계 규격 설명. 모든 현장의 보급률 또는 동일 시퀀스를 입증하지 않음.
- [확립 방법] 형식검증 및 통신 프로토콜의 공개 원 논문·매뉴얼. 도크에 대한 실증 검증과 구분.
- [제안/실행] 아래 상태기계·비용식·시험은 본 프로젝트용 설계와 자체 실행 결과. 외부 출처가 해당 식을 그대로 규정한다고 주장하지 않음.
- [미확인] 검색하여 확인하지 못한 사항은 “not found”. 보편적 무사고·모든 위험 제거·사고율 감소 수치의 주장도 보류.

가정: 한 도크에는 한 번에 한 트레일러 방문이 있고, 일반적인 후면 적재 도크에서 지게차가 건넘판을 통과한다. 한 트레일러에 여러 화물, 한 번의 방문에 수거와 인도가 공존할 수 있다. 프로젝트 제공 브리프의 30초/tick을 비용계산에 사용하되 안전 이벤트는 tick 내부에서도 순서를 보존한다. 도크 전용 안전 모델은 시뮬레이터에 도입할 제안이며 현행 코드의 구현을 확인한 것은 아니다. 모델의 1차 검증은 단일 도크 방문, 단일 위험구역 점유 플래그, 감지된 고장, 신뢰 가능한 물리 구속, 구버전 메시지의 추상화, 원자적 전이로 한정한다. 모든 보드의 실제 시설 설치 상태·설비 사양·작업 지침·관할 적합성: not found.

## 1. 도크에서 무엇을 분리해야 하는가

### 1.1 물리 위험과 업무 이벤트

| 위험 | 조건과 구분 | 모델에서의 표현 | 근거 URL |
|---|---|---|---|
| 조기 출발(driveaway) | 지게차 진입 또는 작업 도중 차량이 출발 | MOVE 요청과 실제 MOVE 분리, 별도의 도크 출차 토큰 | https://www.hse.gov.uk/workplacetransport/sitebased.htm ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=145143.015 |
| 밀림(creep) | 작업 충격 등으로 트레일러와 도크 간 간격 발생 | 위치/간격과 구속 실제 상태 분리, fault 이벤트로 확장 | https://www.hse.gov.uk/workplacetransport/sitebased.htm |
| 건넘판 이동·이탈 | 차량 또는 판의 상대 위치, 판의 용량·고정 문제 | deployed/home/unknown, engagement와 하중 검사 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 |
| 분리된 세미트레일러 전도 | 트랙터 미연결 상태에서 안정성 부족 | coupling, landing gear, 보조 지지 상태와 작업 조건 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 |
| 화물 불안정·과적 | 편하중, 고정 불량, 용량 초과 | 위치별 적재물과 하중 판정, 출차 이전 화물 승인 | https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling ; https://www.hse.gov.uk/workplacetransport/factsheets/loading.htm |

물류 게임에서 작업 완료를 나타내는 수량 상태가 곧 사람·장비의 위험구역 철수를 의미하지 않으며, 예약된 도크를 떠나더라도 같은 트레일러가 다음 차량에 연결되지 않았다면 화물은 따라가지 않는다. 이는 제안하는 객체 모델의 정의이다. 배차원의 출발 의도와 작업자의 보호 상태가 별개여야 하는 근거는 위 사고 기록 및 https://www.osha.gov/laws-regs/standardinterpretations/2011-03-07 이다.

### 1.2 객체와 권한

| 객체 | 권장 상태 필드 | 변경 권한/의미 |
|---|---|---|
| Dock | dockId, occupiedTrailerId, visitId, epoch, barrier, plate, lights, controllerHealth | 도크 제어기; 구속·판·통행 제어 |
| Trailer | trailerId, position, couplingId, parkingBrake, restraintActual, support, doors, loadIds | 위치/연결은 물리 엔진, 물품은 하역 원장 |
| Tractor | tractorId, driverId, couplingId, location, dispatchIntent, permitSeen | 운전자/차량 엔진; 트레일러 고정 상태를 덮어쓰지 않음 |
| Freight | loadId, mass, dimensions, slot, origin, destination, secureStatus, transferStatus | 물품 이동 사건에 의해 한 위치만 보유 |
| StopVisit | routeId, stopIndex, dockId, visitId, pickup/delivery manifest, planned/actual times | 일정과 실제 진행 상황; 방문별 출차 허가 분리 |
| Forklift/Worker | actorId, zone, authorization, jobStatus | 현장 사건; 위험구역 포함 지게차와 작업자 점유 관리 |
| Message | issuer, recipient, trailerId, tractorId, dockId, visitId, epoch, messageId, type, expiry | 신호 전달·유실·중복·만료 모델 |

모두 본 연구의 설계 제안. 객체 분리와 권한의 현실적 배경은 OSHA의 트랙터 미연결 지지 조건, HSE의 사이트 측·차량 측 제어 구분 및 공급자-수령자 협력 지침이다. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.hse.gov.uk/workplacetransport/sitebased.htm ; https://www.hse.gov.uk/workplacetransport/factsheets/loading.htm .

트레일러가 도크에 남는 drop-and-hook 시나리오에서는 별도 작업장 규칙이 허용하는 트랙터 단독 이탈과 트레일러가 도크에서 떨어지는 것을 구별한다. 위험한 구역에 사람이 있으면 결합/분리 자체도 금지하고, 구속 및 지지가 적절히 확인되기 전에는 하역을 승인하지 않는다. 트랙터 단독 이탈 허용은 본 모델의 확장 가정이며 실제 현장의 허가 조건은 별도 확인해야 한다. 근거: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.gesetze-im-internet.de/betrsichv_2015/anhang_1.html .

### 1.3 각 행위자가 알고 있는 것

| 행위자 | 관측 또는 소유 정보 | 신뢰하면 안 되는 정보 | 발행할 사건 |
|---|---|---|---|
| 배차원 | 예정 방문, 화물 수량, 차량/일정, 도크가 공개한 진행 상태 | 예정 종료를 실제 철수로 간주, 지게차 실제 위치 추측 | REQUEST_MOVE, CANCEL |
| 하역 책임자 | 작업자·지게차 출입 확인, 처리 화물, 위험구역 점유, 판 상태 확인 | 배차 요청을 안전 허가로 사용 | ENTER, EXIT, CLOSE_LOADING, REOPEN, VERIFY_CARGO |
| 도크 제어기 | 구속/판의 피드백, 센서 건강, 하역 책임자의 확인, 현재 방문 | 명령이 곧 물리적 완료라는 가정, 오래된 ACK | ENGAGE, DEPLOY, STOW, RELEASE, ISSUE_CLEAR, REVOKE |
| 운전자/야드 트랙터 | 현재 차량·결합 상태, 외부 등화, 자기에게 전달된 방문별 허가 | 내부 녹색등이 출발 허가라는 해석, 일정만으로 이동 | ACK_CLEAR, ATTEMPT_MOVE |
| 물리·시험 엔진 | 실제 위치, 구속, 점유, 연결 상태, 이벤트 결과 | 정책 행위자에게 전지적 정보 누설 금지 | MOVE_COMMIT/REJECT, 진실 기준 오라클 |

제안: 제어기 내부 관측을 O, 실제 물리 상태를 X라고 할 때 O=X라고 전제하지 않고, O_i=(value_i, health_i, observedAt_i, visitId_i, epoch_i)로 저장한다. 정상 상태에서는 현재값이 참값을 보증한다는 추상 가정을 쓰지만 실제 장비 고장 시험에서는 이를 분리한다. 현장 구속·신호와 지정자 확인의 근거는 https://www.hse.gov.uk/workplacetransport/sitebased.htm ; https://www.osha.gov/ords/imis/generalsearch.citation_detail?cit_id=01001&id=1147571.015 ; 비동기 ACK 설계의 방법론은 https://lamport.azurewebsites.net/pubs/pluscal.pdf .

## 2. 규정, 지침, 실무 사례: 관할별 적용

### 2.1 미국 연방 OSHA — 두 시드 원문 검증

| 구분 | 조문/자료 | 확인한 사항 | 출처 URL |
|---|---|---|---|
| [법] | 29 CFR 1910.178(k)(1), (m)(7) | 브레이크 설정과 바퀴 구름방지; 트랙터에서 분리된 세미트레일러에는 필요 시 지지 잭; 진입 전 바닥 상태 검사. CMV 관련 집행 범위는 아래 해석서 참조 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 |
| [법] | 1910.178(n)(11), (o)(1)-(2) | 판 고정 및 정격 하중 준수, 안전한 화물 배치, 지게차 정격용량 준수 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 |
| [법] | 1910.26(a)-(e), Dockboards | 예정 최대하중 지지, 일정 조건의 이탈 방지, 휴대형 판의 안전한 고정, 사람이 판 위에 있을 때 차량 이동 방지, 안전 취급 수단 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 |
| [공식 지침] | OSHA eTool, Load Handling, Truck trailers and railroad cars | 차량 진입 전 구름방지·바닥/높이 검사, 판을 안전하게 통과하는 절차 등. 사용자가 준 첫 URL 확인 | https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling |
| [집행 지침] | OSHA STD 01-11-007(구 STD 1-11.7), 1981-08-05 | 기계식 구속장치가 바퀴 고임에 상응하는 보호를 제공하고, 제조사 지침대로 설치·유지·사용하며 손상 장비를 즉시 사용 중지하면 해당 바퀴 고임 조문의 기술적 위반을 de minimis로 취급해 인용하지 않는다는 지침. 사용자가 준 두 번째 URL 확인 | https://www.osha.gov/enforcement/directives/std-01-11-007 |
| [해석] | OSHA, 2011-03-07 | FMCSA 적용 상업용 차량(CMV)에 대한 바퀴 고임 요건의 OSHA 집행 선점 문제 및 비CMV, 제조사 등의 작업자 보호 의무 구분 | https://www.osha.gov/laws-regs/standardinterpretations/2011-03-07 |
| [해석] | OSHA, 2011-06-14 | State Plan 적용 범위는 별도로 검토할 사항 | https://www.osha.gov/laws-regs/standardinterpretations/2011-06-14 |

해석 주의: 1981년 지침은 규정 자체를 삭제하거나 모든 종류의 구속장치를 자동 승인한 것이 아니다. 상업용 차량에 관한 FMCSA의 주차브레이크 규정(2011년 해석서가 인용하는 49 CFR 393.41(a)) 때문에 특정 OSHA 고임 규정의 집행에 제한이 있다고 해도, 제조공장 작업자 보호를 불필요하게 만드는 것으로 해석하면 안 된다. OSHA 해석서는 해당 제조업체가 적용받는 규정을 따라 지게차 작업자가 트레일러 안에 있는 상태에서 차량이 이동하지 않도록 해야 한다고 설명한다. https://www.osha.gov/enforcement/directives/std-01-11-007 ; https://www.osha.gov/laws-regs/standardinterpretations/2011-03-07 .

첫 시드 eTool의 건넘판 관련 링크에는 개정 전 1910.30(a) 번호도 남아 있다. 현행 조문 판단에는 공개 1910.26을 우선한다. 1910.26(b)(1)의 신규 사용 개시 기준은 2017-01-17이며, (b)(2)는 가장자리 이탈 위험이 없음을 입증한 경우의 예외다. https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 .

OSHA 규정 전체가 도크마다 외부 녹색등, PLC, ACK 또는 특정 센서 개수를 의무화한다는 근거: not found. 그러므로 이 보고서의 ACK, 세션 토큰, 출입 차단, 안전 폐쇄 후 재확인은 기술적 설계 제안이다.

### 2.2 미국 외 비교

| 관할 | 구분 | 공개 근거에서 확인한 범위 | 적용 제한 / 출처 URL |
|---|---|---|---|
| 영국 | HSE 공식 지침 | 조기 출발·밀림 예방, 구속장치/신호/키 접근 관리/안전작업 절차; 사람의 행동에만 의존하는 방식보다 공학적 대책이 신뢰성 면에서 유리하다는 지침 | 영국 지침을 미국·독일 법으로 옮기지 않는다. https://www.hse.gov.uk/workplacetransport/sitebased.htm ; https://www.hse.gov.uk/workplacetransport/factsheets/loading.htm |
| EU | Council Directive 89/654/EEC(1989), Annex I §12, §14 | 교통로 및 도크/램프의 안전한 접근, 화물 치수 적합성, 추락 방지와 출구 관련 최소 요구 | EU 지침이며 개별 회원국의 이행법과 현장 규칙 확인 필요. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:31989L0654 |
| 독일 | BetrSichV, Anlage 1 §1.8, §1.9(d) | 연결부의 의도치 않은 풀림을 방지, 상하차 등에서 작업자를 위험에 빠뜨리는 의도치 않은 이동을 방지하도록 이동식 작업수단 고정 | Leipzig/Regensburg 모델 참고. 특정 후면 구속장치/ACK의 보편적 법적 의무 not found. https://www.gesetze-im-internet.de/betrsichv_2015/anhang_1.html |
| 체코 | EU 최소요건 참고 | Mlada Boleslav의 도크를 대상으로 한 국가 이행법·현장 구체 요구 | not found. EU 근거 https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:31989L0654 |
| 한국 | 산업안전보건기준에 관한 규칙 제171~173조, 공개 조문 | 전도 위험 예방, 접촉 위험 통제, 편하중·화물 붕괴/낙하 예방 및 최대적재량 준수 | 아산 보드 참고; 도크 PLC 인터록·ACK 직접 의무 근거 not found. https://law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1029039669 ; https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1029039607 |
| 일본 | 후생노동성 공개 하역 추락·전락 안전 매뉴얼 목록 | 하역 작업에서의 위험 예방을 다루는 공식 자료의 존재 확인 | Mikawa의 실제 구속·해제 법적 시퀀스, 특정 조문 not found. https://www.mhlw.go.jp/new-info/kobetu/roudou/gyousei/anzen/0909-1.html |
| 뉴질랜드 | WorkSafe 교통 관리 실무 지침 | 차량 구속·브레이크 격리·신호등·도크 잠금 등의 예 및 안전한 출차 통지 체계 | 관행 비교용. https://www.worksafe.govt.nz/topic-and-industry/vehicles-and-mobile-plant/site-traffic-management/managing-work-site-traffic-gpg/ |

### 2.3 산업 표준과 설비 사례의 적용 한계

| 자료 | 분류 | 확인 내용 | 출처 URL |
|---|---|---|---|
| MHI/LODEM, ANSI MH30.3-2022, Design, Testing, and Utilization of Vehicle Restraining Devices | 합의 표준의 공개 소개 | 구속장치의 설계·시험·사용·유지 요구를 다루며 후면 충돌 방지대(RIG)형 등 장치가 있음 | https://og.mhi.org/lodem |
| ISO 13849-1:2023, Safety of machinery — Safety-related parts of control systems — Part 1 | 국제 표준 공개 초록 | 안전 관련 제어부 설계·통합 방법론; 특정 응용에서 요구할 안전 기능이나 PLr을 이 표준 자체가 지정하는 것은 아님 | https://www.iso.org/standard/73481.html |
| Rite-Hite, Interlocked Sequence of Operations | 제조사 사례 | 도크 설비를 현장 절차에 맞춰 순차 인터록, 도어·레벨러·구속 연계 등 | https://www.ritehite.com/en/am/products/vehicle-restraints/loading-dock-controls/interlock-controls |
| Blue Giant, FAQ | 제조사 사례 | 구속과 레벨러·도어·등화 통합, 장치 체결 상태의 표시; 차량 후면 형상에 따른 장치 적합성 고려 | https://www.bluegiant.com/en/resources/faqs/ |

위 제조사 공개 페이지는 기능의 존재를 확인하는 용도로만 사용한다. 해당 제조사가 모든 사고를 막는다는 홍보 주장, 실제 고장률, 설치 보급률 및 동일한 제품에서 운전자 디지털 ACK까지 강제하는 실측 근거: not found. ANSI/ISO 전문의 조문별 상세 수치 및 시험 조건은 공개 소개 범위 밖이므로 not found. 실제 PLC 설계에 요구되는 성능수준(PLr), SIL, 진단 커버리지, 안전 통신 지연 허용치 역시 이 조사를 통해 특정하지 못했다. ISO 공개 초록: https://www.iso.org/standard/73481.html .

## 3. 형식 상태기계 설계

### 3.1 상태 정의: 실제, 관측, 권한

아래 식들은 본 연구의 제안이다. 배경: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://www.hse.gov.uk/workplacetransport/sitebased.htm ; https://www.ritehite.com/en/am/products/vehicle-restraints/loading-dock-controls/interlock-controls ; https://lamport.azurewebsites.net/pubs/pluscal.pdf .

시간 t에서 한 도크 방문의 실제 상태를

$$X(t)=(R,P,F,C,G,H,Q,M,A,D)$$

로 둔다. 유한 검증에서는 아래처럼 축약한다.

| 기호 | 코드 변수 | 값, 단위 및 의미 |
|---|---|---|
| R | r | 0=구속 해제, 1=유효한 물리적 구속 확인. 실무 확장에서는 commanded/engaging/secured/releasing/unknown 별도 |
| P | p | 0=판 완전 수납, 1=전개. 실무 확장에서는 moving/unknown 별도 |
| F | f | 0=위험구역 비점유, 1=지게차 또는 작업자 점유. 무차원 불리언; 실무에서는 점유 집합/개수 |
| C | closed | 0=작업 출입 가능(다른 조건 만족 시), 1=하역 종료 확인 및 재진입 차단 |
| G | cargo | 0=화물 및 해당 방문 검증 미완, 1=검증 완료. 무차원 |
| H | ok | 1=필수 상태 검출/제어 정상, 0=감지된 불확실/고장. 실무에서는 채널별 상태 |
| Q | req | 0=출발 요청 없음, 1=배차 요청 있음 |
| M | msg | 0=현재 허가 없음, 1=제어기 발행/전달 대기, 2=운전자 수신 |
| A | ack | 0=현재 ACK 없음, 1=운전자 발송/수신 대기, 2=제어기 수신, 3=구버전 ACK(오류 변형에서만 기록) |
| D | out | 0=도크 방문 진행, 1=출차 사건 커밋. 검증 모델에서 terminal |
| t | time | s 또는 tick. 상태 전이는 원자적 사건; 비용 계산 단위는 §6 |

현실 확장에서는 R을 주차 브레이크, 구속 장치 체결, 트레일러 지지, 장치 호환성, 위치와 속도, 장치 건강의 조합으로 계산하고 해제 확인은 R=0만이 아니라 구속부가 완전히 안전 위치에 있고 작업자도 물러났음을 포함한다. 판의 정격, 접촉 위치, 바닥과 화물 하중은 별도 판정한다. 전이식의 이진값은 장비의 정상 확인으로 축약한 것이지 실제 모터 명령이나 등화와 동일한 값은 아니다.

### 3.2 정상 시퀀스 및 전이 가드

권장 논리 단계:

~~~text
ARRIVED_UNSECURED
  -> SECURED
  -> PLATE_READY
  -> TRANSFERRING (enter / transfer / exit, 반복)
  -> LOADING_CLOSED (출입 차단, 최종 철수)
  -> CARGO_VERIFIED + PLATE_HOME (상호 순서가 가능한 경우)
  -> RESTRAINT_RELEASED
  -> CLEARANCE_ISSUED
  -> DRIVER_RECEIVED
  -> DRIVER_ACKED_BY_CONTROLLER
  -> DEPARTED
~~~

실제 제조사 공개 시퀀스는 설비를 순차적으로 연계하는 구성 사례이며, 위 이름과 ACK 단계는 자체 제안이다. 출처: https://www.ritehite.com/en/am/products/vehicle-restraints/loading-dock-controls/interlock-controls ; https://www.bluegiant.com/en/resources/faqs/ ; https://www.hse.gov.uk/workplacetransport/factsheets/loading.htm .

실무 엔진에서는 다음 표의 S는 해당 방문, 트레일러 및 도크가 맞고 이동하지 않는 조건, V는 신뢰할 수 있는 현재 관측의 확인이라고 가정한다. 모든 변경은 원자적으로 가드 재검사 후 수행하며, 실패는 상태 유지와 이유 로그만 남긴다. 표에서 R/P/F/C/G/H 등은 앞 표 정의와 동일하다. ACK는 현재 발행 세대에 대한 확인이다.

| 사건 | 주체 | 전이 가드(정상 모델) | 전이 결과 |
|---|---|---|---|
| ARRIVE | 차량/도크 | 빈 도크, 방문 ID 새로 할당, 위치 확인 | 초기화: R=P=F=C=G=Q=M=A=D=0, H=1은 정상 가정 |
| secure | 도크 | H ∧ ¬R ∧ ¬P ∧ ¬F (실무 S,V 및 브레이크/지지 조건) | R=1, M=A=0 |
| deploy | 도크 | H ∧ R ∧ ¬C ∧ ¬P (실무 용량·도어·판 검사) | P=1 |
| enter | 하역 | H ∧ R ∧ P ∧ ¬C ∧ ¬F (실무 점유 집합) | F=1 |
| transfer | 하역/화물 | 작업 중, 적재 판정 및 수량 원장 성공 | cargo 이동 원자 커밋; 추상 검사에는 화물 상태 변경 사건 미포함 |
| exit | 하역 | F | F=0 (감지 고장 중에도 안전한 철수는 가능한 절차로 처리) |
| close | 책임자 | H ∧ R ∧ ¬F ∧ ¬C | C=1 (추상에서는 재진입 금지) |
| check_cargo | 책임자 | H ∧ C ∧ R (실무 실제 적재/서류/고정 확인) | G=1 |
| stow | 도크 | H ∧ R ∧ C ∧ ¬F ∧ P | P=0, 판 완전 수납 확인 |
| release | 도크 | H ∧ R ∧ C ∧ G ∧ ¬P ∧ ¬F | R=0, 기존 허가/ACK 제거 |
| request | 배차원 | 현재 방문 중 | Q=1, 다른 플래그는 그대로 |
| cancel | 배차원 | 현재 방문 중 | Q=M=A=0 |
| issue | 도크 | H ∧ C ∧ G ∧ ¬P ∧ ¬R ∧ M=0 | M=1, A=0 |
| deliver | 통신 | M=1, 동일 방문/세대 | M=2 |
| send_ack | 운전자 | M=2 ∧ A=0 | A=1 |
| recv_ack | 통신/도크 | A=1 ∧ M=2, 동일 방문/세대 | A=2 |
| drop_msg/timeout | 통신/감시 | 현재 방문 중 | M=A=0 |
| drop_ack | 통신 | 현재 방문 중 | A=0 |
| stale_ack/stale_msg | 통신 | 현재 방문/세대 불일치 | 상태 불변, 실무 감사 로그 |
| fault | 진단 | 현재 방문 중 | H=0, M=A=0; R/P/F 실제 상태 유지 |
| repair | 정비 | ¬H ∧ ¬F; 실무에서는 현장 재검증까지 | H=1, M=A=0 |
| reopen | 책임자 | H ∧ R ∧ C ∧ ¬F | C=G=M=A=0; 필요 시 다시 secure 후 실행 |
| depart | 운전자/물리 엔진 | Q ∧ H ∧ ¬R ∧ M=2 ∧ A=2 (앞선 연쇄 가드 + 원자적 출발; 실무 직접 물리 조건도 재확인) | D=1, 토큰 소모; 추상 terminal |
| wait | 누구나 | 없음 | 상태 유지 |

위 축약에서 issue가 F를 직접 검사하지 않아도 안전한 close 및 release 불변식이 이를 보장하는지를 §7에서 별도 오라클로 검사한다. 실무에서는 동일한 물리 조건을 출발 직전 중복 검사하여 방어층을 둔다. 하역을 하지 않는 방문의 close를 허용하는 이유는 점검/수거 취소/빈 방문도 표현하기 위해서다. 정상 방문에 필요한 화물이 남아 있다면 check_cargo가 성공해서는 안 되므로 실제 엔진은 manifest 기반 완료 검증을 추가해야 한다.

도어 확장: 도어 개방 조건은 트레일러 도착 및 구속 확인 후, 판 전개 전이다. 시설별 open-door/closed-door 정책에 따른 순서는 다를 수 있고 트레일러 도어와 건물 오버헤드 도어의 상태를 따로 보유한다. 구속 해제 전 판 수납과 해당 현장 도어 조건을 만족시킨다. 제조사 시퀀스 예: https://www.ritehite.com/en/am/products/vehicle-restraints/loading-dock-controls/interlock-controls .

### 3.3 센서·등화·메시지 실패의 처리

권장 인식 조건:

$$Valid_i(t) = (health_i=OK)\land (visit_i=visit)\land(epoch_i=epoch)\land(0\le t-t_i\le \tau_i).$$

t,t_i,τ_i 단위는 초(s) 또는 같은 tick 단위이며 τ_i는 채널별 허용 관측 경과시간이다. τ_i의 보편 값 및 고장 검출 응답시간: not found. 이 식은 프로젝트의 TTL·세대 기반 제안이다. 반대되는 감지값, 미수신, 전원/통신 손실, 미확인, 타임아웃은 모두 UNKNOWN으로 보수적으로 처리한다. 고장 시 물리 구속을 자동 해제하지 않고, 신규 진입과 출차 허가를 막으며, 사람 철수 및 훈련된 절차에 따른 복구가 가능해야 한다. HSE는 신호 및 공학적 구속을 설명하며 OSHA는 손상된 구속 설비의 사용 중지를 지시한다. https://www.hse.gov.uk/workplacetransport/sitebased.htm ; https://www.osha.gov/enforcement/directives/std-01-11-007 .

| 실패 유형 | 권장 행동 | 검사 |
|---|---|---|
| 구속 명령 후 확인 없음 | 구속 성립으로 전이하지 않음, 판 전개·진입 금지 | engaged 명령과 실제 피드백 시간 분리 |
| 판 수납 확인 없음 / 중간 위치 | 구속 해제 금지 | home 센서와 판 실제 위치 분리 |
| 지게차/사람 존재 불명 | 작업 종료 확인 및 해제 금지 | 검출 신뢰성, 작업자 명시적 철수 확인 |
| 외부 등화 단선/신호 상충 | 출차 허가 취소, 운전자 정지 | dark/unknown=not clear |
| 메시지 유실·중복·늦은 ACK | 현 세대가 아니면 거부; 유실이면 대기/재요청 | 재발행 세대도 증가, 동일 허가 중복 실행 금지 |
| 센서 stuck-safe(무검출) | 단일 관측으로 안전 결론 금지, 독립 확인·고장 진단 검증 | §7 blind 오류 반례; 실물 성능은 별도 시험 |
| 강제 출발·구속 파손·크리프 | 통제된 출차와 외생 물리 이동 분리, 위험사건 기록 및 작업 중지 | 정상 제어 논리만으로 물리 파손이 없다는 보증 금지 |

위 표는 제안이다. 특히 HSE는 큰 차량이 구속장치의 고정부를 파손할 수 있는 사례도 언급하므로 구속장치가 있는 것과 물리적 절대 불가능을 구별해야 한다. https://www.hse.gov.uk/workplacetransport/sitebased.htm . 따라서 현실 안전 평가에서는 구속 파손·인간의 규정 위반을 환경 사건으로 주입하고, 이를 통제 가능한 출차가 아닌 incident로 분리하며 노출 위험을 기록한다. 실제 현장에서의 허용 우회·정비 해제 절차는 모델의 편의 기능과 혼동해서는 안 된다.

등화의 권장 의미(프로젝트 가정): 내부 loading permission과 외부 departure clearance를 독립 출력으로 표현한다. 내부 허용은 구속·판·도어·진입 권한의 확인이 필요한 것으로 정의하고 외부 허용은 안전 종료 후 해제와 현재 토큰 발행을 의미한다. 내부 신호가 작업자가 무엇을 해도 된다는 뜻은 아니며, 외부 신호가 켜졌다고 배차원이 물리 MOVE를 직접 실행해서도 안 된다. 설치 현장별 점멸색 의미 등은 제조사/현장 설정으로 관리한다. 근거 https://og.mhi.org/lodem ; https://www.bluegiant.com/en/resources/faqs/ .

### 3.4 방문 ID, 트레일러 ID 및 ACK

토큰 정의(제안):

$$K=(dockId,trailerId,tractorId,visitId,epoch,nonce,expiresAt).$$

$$Match(K,t)= (K.ids=current.ids)\land(K.epoch=current.epoch)\land(K.nonce=current.nonce)\land(t\le K.expiresAt).$$

출차 전이는 토큰이 현재 세대와 일치하고 일회용으로 소모되며, 실제 안전 상태가 유지되는 원자적 순간에만 허용한다. 이전 방문, 같은 차량의 다른 도크, 기존 방문에서 타임아웃 이전 발행한 토큰, 다른 트랙터의 ACK는 모두 거부한다. 재발행도 새로운 epoch/nonce를 사용한다. ACK는 운전자 수신의 증거이지 물리 상태의 증거가 아니다. 현재 모델은 적법한 토큰과 stale 사건이라는 동치류를 사용하며 실제 ID 충돌·다중 버퍼·정확한 메시지 만료 시간의 전수 검증은 수행하지 않았다. 방법론 근거: Leslie Lamport (2009), The PlusCal Algorithm Language, ICTAC 2009, LNCS 5684, pp. 36–60, §2.4, 유실 채널과 ACK를 갖는 예제; https://lamport.azurewebsites.net/pubs/pluscal.pdf . Gerard J. Holzmann (1997), The Model Checker SPIN, IEEE Transactions on Software Engineering, 23(5); https://www.spinroot.com/spin/Doc/ieee97.pdf ; https://spinroot.com/spin/Man/Manual.html .

## 4. 시간 논리 안전 불변식과 도달가능성

본 절의 수식은 도크 문제에 맞춘 자체 형식화이며, 문헌이 직접 이 식을 도크 규정으로 제시한 것은 아니다. 상태/전이 모델 검증의 방법론 출처: https://www.spinroot.com/spin/Doc/ieee97.pdf ; https://spinroot.com/spin/Man/Manual.html ; https://lamport.azurewebsites.net/pubs/pluscal.pdf . 물리적 요구의 출처: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://www.hse.gov.uk/workplacetransport/sitebased.htm .

전이 표기 s --e--> s' 에서 Init은 도크에 도착하여 아직 구속되지 않은 상태, Reach는 Init에서 유한 사건열로 도달 가능한 상태 집합. G_temporal 또는 □는 모든 상태에서 항상, ◇는 언젠가, X_next 또는 ○는 바로 다음 상태를 뜻한다. 불리언 1은 참, 0은 거짓, 물리적 위험 참값은 정책의 관측과 구분한다.

$$SafeRelease(s)=C\land G\land\neg P\land\neg F\land H.$$

$$SafePhysicalDeparture(s)=SafeRelease(s)\land\neg R.$$

$$ProtocolReady(s)=Q\land(M=2)\land(A=2).$$

실무 확장에서는 SafePhysicalDeparture에 위험구역 외 인원, 도어 및 결합 상태, 이동로 안전, 해당 방문 화물의 적재·수거·인도 조건을 추가하고, 해당 안전 증거를 현재 방문에 결속한다.

| ID | 검사 속성 | 해석 |
|---|---|---|
| I1 | □(F → R ∧ P ∧ ¬C) | 위험구역에 지게차/사람이 있으면 유효 구속·판 유지, 작업 종료로 표시 불가 |
| I2 | □(P → R) | 판이 전개되어 있는 동안 구속 해제 불가 |
| I3 | □(M≠0 → H ∧ C ∧ G ∧ ¬R ∧ ¬P ∧ ¬F) | 유효 허가가 남아 있을 때 실제 안전 상태 유지 |
| I4 | □(A≠0 → M=2) | 운전자에게 전달된 현재 허가에 대해서만 ACK 기록 |
| I5 | □(MOVE_COMMIT → SafePhysicalDeparture(prestate)) | 이동 전이의 출발 직전 안전 (코드 별도 오라클) |
| I6 | □(MOVE_COMMIT → ProtocolReady(prestate)) | 정상 제어기 출발에는 현재 허가/ACK 필요 |
| I7 | □(fault → ○(H=0 ∧ M=0 ∧ A=0)) | 고장 시 허가 취소; 검출된 고장에 한정 |
| I8 | □(reopen_success → ○(R ∧ ¬C ∧ ¬G ∧ M=0 ∧ A=0)) | 작업 재개 전 재구속 및 기존 허가 제거 |
| I9 | □(visit 변경 → ○(허가 없음 ∧ 이전 ID 거부)) | 실무 확장 속성, 단일 방문 추상에서는 stale 사건만 검사 |
| I10 | □(MOVE_COMMIT → cargoFeasible ∧ routeFeasible) | 실무 확장: 화물 적재/경로 제약을 별도 재평가 |

I1~I6은 §7 코드에서 직접 검사하며, I7~I8은 전이 정의 및 대표 사건열로 확인하는 구조다. I9~I10은 실무 확장 속성으로 실제 전수검사 완료라고 주장하지 않는다. I1은 고장이 발생해도 구속과 판이 물리적으로 유지되는 현재 가정에서 성립한다. 실제 구속 파손이나 이동, 센서 무검출이 포함되면 물리 안전 불변식이 깨질 수 있으므로 가정-보장 모델로 구분해야 한다.

좀 더 명시적인 전이 안전성은 아래와 같다.

$$\forall s\in Reach,\ \forall e\in E:\quad (D(s)=0\land D(Next(s,e))=1)\Rightarrow SafePhysicalDeparture(s)\land ProtocolReady(s).$$

단순히 정상 출발 가드와 똑같은 표현을 검사하면 결함을 못 찾을 수 있다. 따라서 §7 코드에서 depart 가드는 앞 단계의 허가를 믿고, 검사 오라클은 실제 F/P/C/G 등 별도의 조건으로 위험을 판정한다. 물리적으로 금지된 release도 독립 불변식으로 검사한다. 실무의 더 강한 구현에서는 출차 때 직접 검사까지 중복 수행한다.

### 4.1 안전(safety)과 진행성(liveness)의 분리

ACK가 영구 유실되거나 감지 고장이 복구되지 않으면 출차 금지 때문에 무기한 대기할 수 있다. 안전을 위해서는 이것이 허용되는 설계이며, 정상 진행 가능성을 별도 속성으로 검증한다.

$$\Box((Requested\land ServiceCompleted\land HealthyStable\land FairDelivery\land FairActors)\Rightarrow\Diamond Departed).$$

여기서 HealthyStable은 필요한 장치가 이후 정상 유지, FairDelivery는 재전송 메시지와 ACK가 결국 전달, FairActors는 계속 가능한 관련 작업이 결국 실행됨이라는 환경 가정이다. 요청 취소·재개·새 고장이 무한 반복되지 않는 것도 전제한다. 이 진행성은 §7에서 전체 SCC/공정성 검증하지 않았다. 정상 출차 가능 경로가 존재하는 것과 모든 공정 실행이 끝나는 것은 다르다. 형식검증 참고: https://lamport.azurewebsites.net/pubs/pluscal.pdf ; https://spinroot.com/spin/Man/Manual.html .

결론: timeout은 허가를 자동 생성하는 사건이 아니라 허가 취소/다시 확인/담당자 호출 사건이어야 한다. 지연을 줄이기 위해 위험 상태에서 자동 출차를 허용하면 hard constraint를 위반한다.

## 5. 트레일러, 트랙터, 화물과 정류장별 적재 판정

프로젝트 제안: 도크 안전이 충족되어도 화물의 적재와 일정이 불가능하면 해당 여행을 확정하지 않는다. 아래 식은 일반적인 질량 보존과 단순화된 정역학 및 자체 제약 정의이며 개별 법규의 한계값을 인용한 것이 아니다. 관련 보호 요구의 근거는 https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling ; https://www.hse.gov.uk/workplacetransport/factsheets/loading.htm ; https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1029039607 .

정류장 j 직후 트레일러 T의 화물 집합:

$$L_{T,j}^{+}=(L_{T,j}^{-}\setminus Delivery_j)\cup Pickup_j.$$

각 화물은 단일 소유 위치를 보유한다. Delivery_j는 현재 트레일러에 실제 있는 화물의 부분집합이어야 하고 Pickup_j는 실제 상차 완료한 화물만 포함한다. 각 하역 커밋 시점에도 하중 제약을 검사하므로 최종 상태만 정상인 중간 불안정 적재는 금지한다.

$$m_{\mathrm{cargo},j}=\sum_{\ell\in L_{T,j}^{+}}m_\ell,\qquad 0\le m_{\mathrm{cargo},j}\le C_T.$$

$$m_{\mathrm{gross},j}=m_{\mathrm{tractor}}+m_{\mathrm{trailer,tare}}+m_{\mathrm{cargo},j}\le C_{\mathrm{combo}}.$$

m_ℓ, m_tractor, m_trailer,tare, C_T, C_combo는 모두 kg; C_T는 유효 적재 용량, C_combo는 해당 조합의 허용 총중량 중 적용 가능한 최소값. 빈 트레일러 질량은 화물 적재량에 포함하지 않고, 법적 총중량·장비 정격 검사를 별도로 한다. 장비별·관할별 실제 한계값은 모델 입력이며 이 조사에서 제공하지 않는다.

축약 2지점 지지 정역학 모델(강체, 수평, 준정적, 단순 지지; 분포된 하중은 합성 가능):

$$R_B=\frac{g\sum_i m_i x_i}{b},\qquad R_A=g\sum_i m_i-R_B.$$

i는 트레일러 자체와 화물 등 트레일러가 지지하는 질량 구성요소; x_i는 지지 A(예: 킹핀)로부터의 종방향 좌표(m), b는 A-B 지지간 거리(m), g는 중력가속도(m/s²), R_A,R_B는 반력(N). 좌표는 차량의 실제 지지 구성에 맞춰야 한다. 부호가 음이거나 장치별 허용 하중을 초과하면 불가. 킹핀 하중이 트랙터 축으로 어떻게 배분되는지는 별도 트랙터 모델로 계산해야 하며 반력식을 차량 전체의 법적 축중 판정으로 대체하면 안 된다. 분리된 상태는 랜딩기어/보조 지지 등 다른 경계조건의 정역학으로 다시 계산한다. 실제 지지 위치·허용 하중·차량별 RIG 호환성의 공통 수치: not found. 현실적 근거는 분리 트레일러 지지 및 적재 안정성에 관한 https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.hse.gov.uk/workplacetransport/factsheets/loading.htm .

판 통과의 최소 정격 검사(축약):

$$g(m_{\mathrm{forklift}}+m_{\mathrm{carried}})\le W_{\mathrm{plate,allow}}.$$

W_plate,allow는 정격을 힘으로 표시한 N; 정격이 kg이면 좌변 질량합과 직접 비교한다. 실제 동적 충격, 바퀴 집중하중, 하중중심, 판 접촉/기울기, 트레일러 바닥과 지게차 정격은 별도 조건이며 총 질량만으로 적합성을 증명하지 않는다. 관련 출처 https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling .

부피만으로 모든 포장 형태와 정류장 순서에 대한 적재 가능성이 증명되지 않는 것은 본 설계의 판정 원칙이다. 각 load의 치수, 자세, 적재 슬롯, 접근 순서와 고정 상태를 기록하고 검증한다. 화물의 회수/인도 선후 조건을 아래로 둔다.

$$t_{\mathrm{delivery},\ell}\ge t_{\mathrm{pickup},\ell},\qquad t_{\mathrm{arrival},j+1}\ge t_{\mathrm{depart},j}+t_{\mathrm{travel},j,j+1}.$$

모든 시간은 초 또는 tick으로 일관되게 사용한다. 요구 정시율은 프로젝트 규칙에 따라 due date가 실행기간 안에 있는 작지 중 제때 종료한 비율이다. 배차 가능성은

$$Feasible_j=DockClear_j\land LoadFeasible_j\land ManifestOK_j\land Time/DriverFeasible_j.$$

여기서 Time/DriverFeasible는 시간창 및 운전/휴식/현장 규칙을 나타내는 이름으로, 나눗셈이 아니다. 허가를 받고 departure를 하더라도 이후 정류장에서 새로운 방문 ID와 적재 판정을 수행한다.

| 회귀 사례 | 예상 결과 |
|---|---|
| 하차 후 수거, 최종 중량만 정상이나 중간 편하중 발생 | 중간 화물 전이를 거부하거나 적재 순서 변경 |
| T1을 남기고 트랙터 H1만 이동 | T1의 화물 원장 유지, 실제 연결 없는 화물 이동 금지 |
| H2가 T1 회수, T1의 작업 계속 진행 중 | 결합/이동 별도 검사, 트레일러 출차 금지 |
| 다음 정류장에서 과거 ACK 재사용 | 방문 ID/epoch 불일치로 거부 |
| 빈 트레일러 또는 인도만 하는 방문 | 여전히 도크 안전 확인, 적재·목적지 조건 따로 검사 |

위 표는 자체 시험 설계이고 §7의 단일 방문 모델에서 이들 화물/차량 결합/복수 정류장 사건 전체를 실행한 것은 아니다.

## 6. 시간 지연과 비용 장부

### 6.1 시간의 구분

미국 DOT Office of Inspector General, 2018-01-31, 보고서 ST2018019(Estimates Show Commercial Driver Detention Increases Crash Risks and Costs, but Current Data Limit Further Analysis)는 계약 한도를 초과한 체류시간만 측정하는 업계 관행 때문에 당시 정확한 산업 전체 detention 자료가 부족하다고 지적한다. 따라서 총 도크 체류시간, 실제 작업시간, 출차 인터록에 의한 대기, 계약상 detention을 분리한다. https://www1.oig.dot.gov/library-item/36237 .

본 프로젝트의 제안 변수(초 또는 tick):

| 기호 | 의미 |
|---|---|
| t_a | 시설 도착 |
| t_b | 도크 점유/작업 시작 준비 |
| t_l | 첫 상하차 작업 시작 |
| t_f | 마지막 예정 화물 작업 완료 |
| t_s | 마지막 작업 후 실제 안전 조건 최초 충족 |
| t_c | 유효 출차 토큰과 ACK 준비 완료 |
| t_q | 배차의 유효한 출발 요청 시각 |
| t_d | 실제 도크 출차 |
| t_y | 시설 이탈 |
| δ | 한 tick의 시간, 프로젝트 기준 30 s |
| T_free | 계약상 무료 대기시간(계약 입력; 보편 수치 not found) |

$$T_{\mathrm{site}}=t_y-t_a,\qquad T_{\mathrm{queue}}=t_b-t_a,\qquad T_{\mathrm{dock}}=t_d-t_b.$$

$$T_{\mathrm{handle,span}}=t_f-t_l,\quad T_{\mathrm{clear,span}}=t_c-t_f,\quad T_{\mathrm{postclear}}=t_d-t_c.$$

마지막 작업 후 clearance까지는 점유 철수·판 수납·구속 해제·신호/ACK 지연 등이 중첩될 수 있으므로 단순 합으로 각 원인을 더하지 않는다. 상태가 되돌아가는 경우 최초 t_s는 진단용으로만 쓰고 t_c는 실제 최종 출차와 연결된 유효한 허가 준비 시각으로 기록한다. 서비스 종료 후의 비음수 지연을 안정적으로 측정하려면 사건별 상태 점유를 사용한다.

각 tick k에서 B_k=출발 요청이 유효하지만 인터록 때문에 출발 불가, L_k=하역 중, U_k=도크 점유, W_k=안전 상태에서 배차 대기라 정의(0/1). H_k는 fault로 인한 차단, M_k는 신호/ACK 차단 등 복수 이유일 수 있다. 총 인터록 차단시간:

$$T_{\mathrm{blocked}}=\delta\sum_{k=0}^{N-1}B_k\quad [s].$$

각 reason의 합이 총합보다 크면 중복 이유를 표시하고, 비용 원인별 합산용으로는 우선순위에 따라 mutually exclusive reason을 할당한다. 30초 격자에서 순서에 의한 오류를 피하기 위해 동일 tick 내부의 enter/depart 순서는 별도 micro-event 로그로 보존한다.

예: 자체 산술 예시로 6 tick의 인터록 차단은 180초=0.05시간이다. 단위 요율 r=60 cost units/hour라는 가상 입력이면 3 cost units이다. 이는 실측 요율·안전 타임아웃 권장값이 아니다.

계약상 detention 정의(예시 계약 가정):

$$T_{\mathrm{detention}}=\max(0,T_{\mathrm{eligible}}-T_{\mathrm{free}}),\qquad C_{\mathrm{detention}}=r_{\mathrm{det}}\frac{T_{\mathrm{detention}}}{3600}.$$

T_eligible은 계약에서 비용 대상으로 정한 체류시간(s), r_det은 cost units/hour. 실제 계약의 무료시간, 청구단위 및 인터록 지연이 청구대상인지 여부: not found. DOT OIG의 구분 취지에 부합하는 모델링 제안이며 해당 보고서가 이 프로젝트의 비용식을 정한 것은 아니다. https://www1.oig.dot.gov/library-item/36237 .

### 6.2 트랙터/트레일러/노동/화물의 비용 귀속

$$C_{\mathrm{resource}}=\sum_k\frac{\delta}{3600}\left[\sum_h c_h I^{\mathrm{tractor}}_{h,k}+\sum_T c_T I^{\mathrm{trailer}}_{T,k}+\sum_d c_d I^{\mathrm{driver}}_{d,k}+\sum_b c_b I^{\mathrm{dock}}_{b,k}+\sum_f c_f I^{\mathrm{forklift}}_{f,k}\right].$$

c_h,c_T,c_d,c_b,c_f는 각 자원별 시간당 비용(cost units/hour), I는 해당 비용을 발생시키는 점유/사용 여부(0/1). h,T,d,b,f는 트랙터, 트레일러, 운전자, 도크, 지게차 ID. 운전자 비용과 트랙터 요율이 이미 묶여 있다면 중복 산정하지 않는다. 자원 보유 비용과 한계·기회 비용은 별도 장부로 보고한다. 화물 보유 비용은 별도 재고 장부와 중복되지 않도록:

$$C_{\mathrm{cargo,hold}}=\frac{\delta}{3600}\sum_k\sum_\ell c_\ell I^{\mathrm{cargo}}_{\ell,k},$$

c_ℓ은 화물 단위별 시간 요율(cost units/hour), 또는 수량 단위당 요율에 실제 수량을 곱한 것. 현장 도크의 구속/판/ACK 추가 비용, 보편적 분포 및 차량·트레일러별 표준 단가: not found. 프로젝트 계측으로 추정한다. 비용 분리 근거(경제적 영향 및 자료 한계): https://www1.oig.dot.gov/library-item/36237 .

drop-and-hook에서는 T가 도크에 남아도 h가 적법하게 다른 업무를 수행하면 트레일러 점유 비용과 트랙터 기회비용이 달라진다. 실제 하역 중 트랙터 단독 이동이 허용되는지는 별도 안전 규칙을 통과해야 한다. 동일 비용을 차량 임금·도크 지연·지각에서 이중 가산하지 않도록 원장 키를 분리한다.

프로젝트 작지 지각 장부의 경계 보정 제안:

$$C_{\mathrm{late},H}=\sum_i w_i\max(0,\min(C_i,H)-d_i).$$

d_i는 due tick, C_i는 완료 tick(미완료면 +∞), H는 실행 종료 tick, w_i=q_i r_i(cost units/tick), q_i는 작지 수량, r_i는 수량 단위·tick당 지각 요율. i는 실행 중 평가하기로 정한 작지 모집단. 이 식은 종료까지 누적된 지각만 일관되게 회계 처리하는 자체 제안이고 실제 프로젝트 기존 장부를 바꾸었다는 뜻은 아니다. 미완료 작지의 종료 이후 미래 지각까지 예측하는 식도 아니다. 안전 인터록 대기 평가에서도 경계에서 미완료를 0으로 처리하여 위험 회피 정책을 유리/불리하게 왜곡하지 않도록 검토한다.

$$C_{\mathrm{total}}=C_{\mathrm{line\ stop}}+C_{\mathrm{late},H}+C_{\mathrm{resource}}+C_{\mathrm{inventory}}+C_{\mathrm{other}}.$$

프로젝트 계약 비용을 별도로 산정하면 경제적 비용과 이전지급(수수료)을 구별한다. 목적은 안전 제약 하에서 비용 최소화:

$$\min_\pi E[C_{\mathrm{total}}(\pi)] \quad \text{subject to}\quad N_{\mathrm{unsafe\ departure}}(\pi)=0,\ \text{모든 필수 제약 만족}.$$

시뮬레이터의 위험 출발을 벌금만 내고 허용하는 soft constraint로 바꾸지 않는다. 사고 발생 빈도 추정 모델을 별도로 운영하더라도 안전한 제어기의 실행 승인 기준과 혼합하지 않는다.

### 6.3 계측 지표와 분모

| 지표 | 정의 | 주의 |
|---|---|---|
| 안전하지 않은 출차 시도율 | unsafe attempts / all move attempts | 실제 움직임과 구분 |
| 위험 출차 실행율 | unsafe committed moves / all committed moves | 0이어야 함; 분모 0이면 NA |
| 방문당 위험사건 | unsafe incidents / completed or observed visits | 관찰 기준과 미완료 분모 공개 |
| 인터록 거부율 | rejected attempts / all attempts | 재시도 다수인 방문 영향 분리 |
| 인터록 차단 점유율 | ΣB_k / ΣU_k | 분모 도크 점유 tick, 0이면 NA |
| 평균·분위수 지연 | 방문별 T_blocked, 평균=ΣT_blocked/n_visits | p50/p95/p99 등은 자체 계측 |
| 출차 성공률 | 정상 완료 방문 / 시작 방문 | 실행 종료 미완료 별도 보고 |
| OTIF | 실행 중 due인 작지 중 기한 내 완료 수 / due인 작지 수 | 프로젝트 정의에 따른 수량이 아닌 작지 분모 |

이들은 제안 지표로 OSHA/DOT의 공표 통계 정의와 동일하다고 주장하지 않는다. 실제 공장 또는 사고 데이터의 방문·시도 분모: not found. 사고 기록을 분모 없는 확률로 변환하지 않는다. 근거 https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=145143.015 ; https://www1.oig.dot.gov/library-item/36237 .

## 7. 실제 실행한 유한 상태 전수검사

### 7.1 알고리즘과 검사 범위

본 보고서 작성 중 Python 표준 라이브러리로 실제 실행한 코드를 아래에 그대로 포함한다. 외부 모델체커를 실행한 것은 아니며 SPIN/TLC와 같은 도달가능성 검사의 기본 원리를 작은 유한 모델에 직접 구현한 것이다. 방법론 원문: Gerard J. Holzmann, 1997, IEEE Transactions on Software Engineering 23(5), The Model Checker SPIN, https://www.spinroot.com/spin/Doc/ieee97.pdf ; Leslie Lamport, 2009, ICTAC, The PlusCal Algorithm Language, https://lamport.azurewebsites.net/pubs/pluscal.pdf ; SPIN 공개 매뉴얼, https://spinroot.com/spin/Man/Manual.html .

사건 알파벳 E는 24개이고, 초기 상태는 이미 도크 위치에 정차한 트레일러에 대해 아직 아무 작업도 하지 않은 상태로 정의한다. 모든 이벤트가 매 순간 임의 순서로 들어올 수 있으며, 가드 불충족 이벤트는 자기 루프다. 임의 순서에 대한 모든 유한 사건열을 상태 동치로 축약하는 BFS를 수행한다.

$$Reach_0=\{s_0\},\quad Reach_{n+1}=Reach_n\cup\{Next(s,e):s\in Reach_n,e\in E\}.$$

$$Reach=Reach_n\quad\text{when }Reach_{n+1}=Reach_n.$$

단순히 길이 N 이하의 사건열만 샘플링하지 않았다. 상태가 동일하면 과거 이벤트열이 달라도 미래 행동이 동일하다는 이 추상모델의 Markov 가정 아래, 모든 도달가능 상태를 큐가 빌 때까지 확장하고 각 상태에서 모든 이벤트를 검사했다. 따라서 길이 제한 없이 해당 유한 모델의 모든 유한 실행 및 짧은 순서의 안전 속성을 검사한다. 깊이는 각 상태의 최단 도달 사건 수로, 가능한 실행의 최대 길이가 아니다. 메시지 stale의 실제 시퀀스 ID 계산과 다중 방문은 여기서는 추상화되어 있다.

검사 지표: event_checks는 |Reach|×24이며 막힌 전이와 terminal self-loop까지 포함. changed_edges는 Next(s,e)≠s인 상태-사건 수. depart_edges는 D가 0에서 1이 된 상태-사건 수. unsafe는 그중 SafePhysicalDeparture를 만족하지 않은 수. bad_ack는 ProtocolReady 위반 수. invariant_edges는 중간 불변식 I1~I4를 하나 이상 위반하는 후속 상태로 가는 상태-사건 수(자기 루프 포함), 고유 사고/고유 위반 상태 수 아님. first witness는 BFS 발견 기준 최단 반례다.

### 7.2 재현 코드 (Python 3, 외부 패키지 불필요)

~~~python
from collections import deque, Counter
from typing import NamedTuple

class S(NamedTuple):
    r:int=0; p:int=0; f:int=0; closed:int=0; cargo:int=0
    ok:int=1; req:int=0; msg:int=0; ack:int=0; out:int=0

E='secure deploy enter exit close check_cargo stow release request cancel issue deliver send_ack recv_ack drop_msg drop_ack stale_ack stale_msg timeout fault repair reopen depart wait'.split()

def step(s,e,mode='safe'):
    if s.out: return s
    r,p,f,c,g,h,q,m,a,_=s
    def u(**kw): return s._replace(**kw)
    empty = not f or mode=='blind'
    if e=='secure' and h and not r and not p and not f: return u(r=1,msg=0,ack=0)
    if e=='deploy' and h and r and not c and not p: return u(p=1)
    if e=='enter' and h and r and p and not c and not f: return u(f=1)
    if e=='exit' and f: return u(f=0)
    if e=='close' and h and r and empty and not c: return u(closed=1)
    if e=='check_cargo' and h and c and r: return u(cargo=1)
    if e=='stow' and h and r and c and empty and p: return u(p=0)
    if e=='release' and h and r and ((c and g and not p and empty) or mode=='early_release'): return u(r=0,msg=0,ack=0)
    if e=='request': return u(req=1)
    if e=='cancel': return u(req=0,msg=0,ack=0)
    if e=='issue' and h and c and g and not p and not r and m==0: return u(msg=1,ack=0)
    if e=='deliver' and m==1: return u(msg=2)
    if e=='send_ack' and m==2 and a==0: return u(ack=1)
    if e=='recv_ack' and a==1 and m==2: return u(ack=2)
    if e in ('drop_msg','timeout'): return u(msg=0,ack=0)
    if e=='drop_ack': return u(ack=0)
    if e=='stale_ack' and mode=='stale' and m==2: return u(ack=3)
    if e=='fault': return u(ok=0,msg=0,ack=0)
    if e=='repair' and not h and not f: return u(ok=1,msg=0,ack=0)
    if e=='reopen' and h and r and c and not f: return u(closed=0,cargo=0,msg=0,ack=0)
    if e=='depart' and q and ((h and not r and m==2 and (a==2 or mode=='no_ack' or (mode=='stale' and a==3))) or mode=='dispatch_only'): return u(out=1)
    return s

def check(mode):
    init=S(); paths={init:()}; todo=deque([init]); edges=changed=dep=bad=inv=bad_ack=0; first={}
    while todo:
        s=todo.popleft(); path=paths[s]
        for e in E:
            n=step(s,e,mode); edges+=1; changed+=n!=s; t=path+(e,)
            if n.out and not s.out:
                dep+=1
                if not (s.closed and s.cargo and not s.r and not s.p and not s.f and s.ok):
                    bad+=1; first.setdefault('unsafe_depart',t)
                    if s.f: first.setdefault('forklift_depart',t)
                if not (s.req and s.msg==2 and s.ack==2):
                    bad_ack+=1; first.setdefault('bad_ack',t)
            if (n.f and not(n.r and n.p and not n.closed)) or (n.p and not n.r) or (n.msg and not(n.ok and n.closed and n.cargo and not n.r and not n.p and not n.f)) or (n.ack and n.msg!=2):
                inv+=1; first.setdefault('invariant',t)
            if n not in paths: paths[n]=t; todo.append(n)
    print(mode, 'states',len(paths),'event_checks',edges,'changed_edges',changed,'max_depth',max(map(len,paths.values())), 'depart_edges',dep,'unsafe',bad,'bad_ack',bad_ack,'invariant_edges',inv)
    print('depths', sorted(Counter(map(len,paths.values())).items()));print('witnesses',first)
    if mode=='safe':
        print('shortest successful:',min((p for s,p in paths.items() if s.out),key=len))
        normal='secure deploy enter exit close check_cargo stow release request issue deliver send_ack recv_ack depart'.split()
        for seq in [normal,normal[:-3]+['depart'],normal[:-1]+['timeout','depart'],normal[:-2]+['drop_ack','recv_ack','depart'],normal[:-2]+['stale_ack','depart'],normal[:-1]+['fault','depart']]:
            s=init
            for e in seq:s=step(s,e,mode)
            print('test',seq,'->',s)
        assert bad==bad_ack==inv==0 and dep>0
for mode in ['safe','dispatch_only','early_release','no_ack','stale','blind']:check(mode)
~~~

### 7.3 실제 출력 요약 — 정상 및 결함 주입

| 모드 | 도달 상태 | 전체 상태-사건 검사 | 변경 전이 | 최대 최단 깊이 | 출차 전이 | 위험 출차 | ACK 위반 | 불변식 위반 전이 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| safe | 45 | 1080 | 161 | 10 | 1 | 0 | 0 | 0 |
| dispatch_only | 66 | 1584 | 182 | 10 | 22 | 17 | 21 | 0 |
| early_release | 65 | 1560 | 217 | 10 | 1 | 0 | 0 | 392 |
| no_ack | 47 | 1128 | 163 | 10 | 3 | 0 | 2 | 0 |
| stale | 48 | 1152 | 181 | 10 | 2 | 0 | 1 | 0 |
| blind | 74 | 1776 | 280 | 13 | 2 | 1 | 0 | 670 |

출처: 본 보고서 §7.2의 자체 실행. 이 수치에 대한 외부 출판 URL은 not found(새로 생성한 결과). 안전성 검증 방법론과 물리 위험 근거는 위 §7.1에 연결했다. 정상 모델 깊이별 최초 도달 상태 수: (0,1), (1,3), (2,5), (3,8), (4,10), (5,8), (6,4), (7,2), (8,2), (9,1), (10,1). 최대 최단 깊이 10에서 모든 45개 상태를 발견하고 모든 상태의 24개 사건을 확장했다. 따라서 짧은 순서뿐 아니라 이 상태 추상에서 무한 반복될 수 있는 임의 순서의 모든 유한 접두사도 검사 대상이다. 무한 실행의 liveness를 증명한 것은 아니다.

결함 주입의 의도:
- dispatch_only: 안전 허가와 별개로 Q만으로 출발. 물리적 구속을 무시한 강제 이동까지 추상화된 오류이며 정상 물리 엔진은 이를 금지해야 함.
- early_release: 해제 가드를 제거해 판 전개 중에도 물리적 해제가 가능. 후속 허가가 아직 막기 때문에 위험 출차 0개라도 중간 불변식 위반으로 실패.
- no_ack: 송수신 ACK 조건만 제거. 현 모델 물리 조건이 안전해도 절차 위반.
- stale: 구버전 ACK를 정상으로 허용. 절차 위반. 물리 안전 위반이 반드시 따라야 하는 것은 아님.
- blind: F가 실제 1이어도 제어 측 empty=true가 되어 종료·판 수납·해제를 허용하는 무검출 오류. 독립 확인 채널까지 없거나 모두 잘못된 상황의 극단 변형이다. 실물 장치의 단일 센서 고장 확률을 재현한 것이 아님.

### 7.4 반례 및 시험 벡터

| 모드/시험 | 실행 순서(좌→우) | 실제 실행 결과 / 판정 |
|---|---|---|
| 정상 실제 하역 | secure, deploy, enter, exit, close, check_cargo, stow, release, request, issue, deliver, send_ack, recv_ack, depart | D=1, 안전 출차 |
| ACK 전혀 발송되지 않음 | 정상 경로에서 deliver 이후 depart | D=0, A=0 |
| ACK 유실 | 정상 경로 send_ack 후 drop_ack, recv_ack, depart | D=0, A=0 |
| ACK 늦음/이전 세대 | 정상 경로 send_ack 후 stale_ack, depart | D=0, A=1(현재 ACK는 아직 제어기에 도착하지 않음) |
| 승인 후 타임아웃 | 정상 경로 recv_ack 후 timeout, depart | D=0, M=A=0 |
| 승인 후 센서/제어 고장 | 정상 경로 recv_ack 후 fault, depart | D=0, H=0, M=A=0 |
| dispatch_only 최단 위험 출차 | request, depart | D=1, C=G=0; 실패 |
| dispatch_only 지게차 점유 반례 | secure, deploy, enter, request, depart | F=1인 상태에서 위험 출차; 실패 |
| early_release 최단 불변식 반례 | secure, deploy, release | P=1, R=0; 실패 |
| no_ack 최단 절차 반례 | secure, close, check_cargo, release, request, issue, deliver, depart | A=0인 채 출차; 실패 |
| stale 최단 절차 반례 | secure, close, check_cargo, release, request, issue, deliver, stale_ack, depart | A=3인 채 출차; 실패 |
| blind 최단 중간 반례 | secure, deploy, enter, close | F=1, C=1; 실패 |
| blind 위험 출차 반례 | secure, deploy, enter, close, check_cargo, stow, release, request, issue, deliver, send_ack, recv_ack, depart | F=1인 실제 상태에서 출차; 실패 |

정상 최단 성공(하역 없는 방문): secure, close, check_cargo, release, request, issue, deliver, send_ack, recv_ack, depart. 출차 자체가 불가능하게 만들어 안전성을 공허하게 만족하는 오류는 이 정상 경로 및 실제 하역 경로로 배제했다. 모든 변형은 의도적으로 불안전한 모델의 검사 반례이며 실제 제어기에서 사용해서는 안 된다.

### 7.5 가정과 검증 한계

1. 구속·판·위험구역·화물 승인 모두 실제 확인과 일치한다는 정상 모델 가정, fault는 이를 감지하고 안전 허가를 취소한다는 가정. 센서 stuck-safe의 위험은 blind 반례가 보여준다. 센서 안전 무결성과 고장 진단 검증은 별도 필요.
2. 한 도크, 한 방문, 한 점유 플래그. 여러 지게차/작업자 및 서로 다른 도크 방문, 트랙터 교체, 화물 단위, 이동로 충돌, 도크 재사용이 포함된 전체 시스템에 대한 증명은 아니다. stale_ack/stale_msg는 현재 세대와 일치하지 않는 메시지로 분류된 경우만 나타낸다.
3. 원자적인 확인/명령/실제 완료를 단일 상태 전이로 축약한 부분이 있다. 실제 액추에이터의 명령 지연, feedback 지연, 전원 차단 시 상태, 기계적 파손, 물리적 크리프, 운전자 강제 출발 등은 별도 시간·고장 모델이 필요하다. 고장 이후 안전 철수 자체의 경로와 기구적 안정성도 현장별 검증 사항이다.
4. 실제 하역·화물 위치·가용 공간의 계산은 별도 모듈로 가정했고, cargo 플래그는 정확하게 검증되었음을 의미한다. 본 검사는 이 플래그가 거짓으로 설정되는 모든 물류 결함을 검증하지 않는다.
5. 무한 ACK 유실, 영구 fault 등을 포함한 진행성은 보장하지 않으며, 별도 공정성 가정 및 모델체커 SCC 검사를 후속 과제로 둔다.
6. 이 상태기계는 기존 엔진 TypeScript 코드에 통합하여 돌린 것이 아니다. 안전 실제 장비 인증, ISO/ANSI 적합성, 차량 동적 하중 한계를 평가한 것도 아니다. 실제 제품에 대해 정량 검증된 사고율 감소: not found.
7. 논문 원문 텍스트는 열람했으나 PlusCal 및 SPIN 원문 PDF의 페이지 스크린샷 호출은 캐시 미스로 실패했다. 텍스트에 근거해 방법론을 정리했고 화면 판독 검증이 성공했다고 주장하지 않는다. 일부 한국·제조사 페이지의 직접 열람 경로에도 캐시 미스가 있었으나 확인 가능한 공개 검색 본문 및 대체 공식 페이지를 사용했다.

## 8. 공개 사고 및 운영 지침을 회귀 시험에 재사용

### 8.1 OSHA 사고/집행 기록

| 기록 | 사고일 / 기관 | 공개 내용의 요지 | 테스트 변환 | URL |
|---|---|---|---|---|
| 114345.015 | 2019-02-27, OSHA | 하역 작업 중 지게차가 트레일러 안에 있을 때 트럭이 출발하여 지게차가 추락, 작업자 다리 골절 | F=1, REQUEST_MOVE와 DEPART 경합; 정상 모델은 거부 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=114345.015 |
| 145143.015 | 2021-10-08, OSHA | 지게차 진입과 다른 도크로 옮기려는 트럭 이동이 겹쳐 작업자가 입원 | ENTER와 ATTEMPT_MOVE의 두 순열을 모두 검증; '짧은 도크 이동'도 출차 보호에 포함 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=145143.015 |
| 116060.015 | 2019-05-02, OSHA | 트레일러 적재 중 차량 이동으로 지게차가 떨어지고 작업자 입원 | 작업 완료 전 출발 요청, 판/구속 상태 별도 시험 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=116060.015 |
| Citation 1147571.015/01001 | 2016-07-20 발행, OSHA | 두 작업 중 트레일러 이동 위험을 기록하고 구속, 권한 지정, 신호 및 작업절차 등의 대책 예시 제시 | 허가 발행자 제한, 지정 책임자가 아닌 주체의 해제 시도 차단 | https://www.osha.gov/ords/imis/generalsearch.citation_detail?cit_id=01001&id=1147571.015 |

사고 기록은 공개된 사건의 발생과 조사기관의 기술을 확인하는 자료이지 모든 원인이 센서 고장 또는 ACK 부재였다는 입증이 아니다. 각 사고의 실제 메시지 전송 로그·센서 기록·정확한 장치 설치 여부·PLC 코드: not found. 위 테스트 변환은 물리 위험을 추상화한 자체 제안이다.

NIOSH, 2001, Preventing Injuries and Deaths of Workers Who Operate or Work Near Forklifts, DHHS(NIOSH) Publication 2001-109, 공식 공개 자료: https://www.cdc.gov/niosh/docs/2001-109/default.html . 지게차 관련 복수 사고 사례를 다루며 전체 지게차 안전 문제에 대한 자료다. 본 질문의 premature departure 사고의 전체 도크 방문 분모와 예방장치별 비교 사고율은 not found. OSHA Powered Industrial Trucks — Loading and Unloading(https://www.osha.gov/powered-industrial-trucks/loading-unloading) 역시 지게차 전체 사고 범주의 통계를 다루므로 이를 도크 조기 출발의 조건부 위험률로 쓰면 안 된다.

### 8.2 재사용 가능한 상태기계 예제

| 원문 | 저자/연도/발표처 | 재사용 방법 | 한계 |
|---|---|---|---|
| The Model Checker SPIN | Gerard J. Holzmann, 1997, IEEE Transactions on Software Engineering 23(5) | 프로세스·채널·불변식 검증, 반례 기록 방식 | 도크 전용 코드는 아님. https://www.spinroot.com/spin/Doc/ieee97.pdf |
| The PlusCal Algorithm Language | Leslie Lamport, 2009, ICTAC 2009, LNCS 5684, 36–60 | §2.4의 송신자/수신자/유실자 및 ACK 모델을 허가 전달 시험에 적용 | 논문의 alternating bit 자체가 도크 안전 토큰 요구를 모두 충족하지는 않음. https://lamport.azurewebsites.net/pubs/pluscal.pdf |
| Basic Spin Manual | SPIN 공개 매뉴얼, 작성자·페이지 연도 not found | 유실 및 손상 메시지, ACK/NAK 예제와 진행 불능 반례 비교 | 단일 도크 논리로 변환 필요. https://spinroot.com/spin/Man/Manual.html |
| Interlocked Sequence of Operations | Rite-Hite, 공개 제품 설명, 발행일 not found | 구속·도어·레벨러의 제어 단계 참고 | 제품별 옵션; 공개 PLC 원본·안전 인증 범위 not found. https://www.ritehite.com/en/am/products/vehicle-restraints/loading-dock-controls/interlock-controls |
| Frequently Asked Questions | Blue Giant, 공개 FAQ, 발행일 not found | 구속 상태 표시 및 다른 설비와 통합 사례 참고 | 도크별 설정·실제 진단 성능 not found. https://www.bluegiant.com/en/resources/faqs/ |

공개 접근 가능한 사고 기반 도크 전용 완전한 TLA+/Promela/PLC 안전 상태기계와 독립 실측/형식 검증 자료의 조합: not found. 본 보고서는 기존 사례의 정확한 기능 범위 안에서 활용하되, 자체 코드와 테스트를 재현 가능한 시작점으로 제안한다. 논문 코드를 그대로 복제한 것은 아니므로 자체 검사 코드의 내용과 결과를 명시한다.

## 9. 게임 엔진 도입·시험 계획 및 합격 기준

### 9.1 변경 범위 및 실행 계층

권장 구현 구조(설계안, 파일/클래스 이름은 예시):

~~~text
DispatchPolicy.requestMove(visitId, tractorId, trailerId)
   -> DockController.reduce(event, state)     # pure guard/reducer
   -> SafetyEvidence.validate(currentSession, snapshot)
   -> TransportPhysics.commitMove(...)       # atomic guard+movement
   -> EventLedger.append(accepted/rejected + reasons)
   -> StopVisit.completeWhenCommitted(...)
~~~

도크 제어기와 차량 물리 상태를 하나의 트랜잭션으로 묶거나, version/CAS로 check-to-use 경쟁을 차단한다. 같은 tick의 입력을 단순히 고정 정렬하여 위험한 경합을 가리지 않도록 두 순서와 fault/timeout의 각 사이 삽입을 테스트한다. 출차 후 다음 방문에서는 별도 세션을 생성한다. 물리 출차 사건의 실제 상태를 오라클로 검증하고, 안전 가드의 rejected result를 배차 실패로 단정하지 않는다.

이 구조의 방법론 근거: https://lamport.azurewebsites.net/pubs/pluscal.pdf ; https://spinroot.com/spin/Man/Manual.html . 실제 보호 근거: https://www.osha.gov/laws-regs/standardinterpretations/2011-03-07 ; https://www.hse.gov.uk/workplacetransport/sitebased.htm .

### 9.2 회귀 계약

| ID | 시험 | 합격 조건 | 현재 상태 |
|---|---|---|---|
| T01 | 정상 전이 그래프 | 위험 출차 0, 중간 불변식 위반 0, 실제 하역 후 성공 경로 존재 | §7 실제 통과(추상) |
| T02 | missing ACK, drop ACK, stale ACK, timeout, detected fault | 출차 D=0 | §7 대표 경로 및 모든 추상 상태 검사 통과 |
| T03 | 배차 전용 / 조기 해제 / ACK 무시 / 구버전 ACK / 센서 허위 정상 mutation | 각각 최소 하나의 독립 위반 검출 | §7 실제 통과 |
| T04 | 동일 tick enter/depart, close/enter, reopen/depart 경합 | 모든 원자 순서에서 정상 제어기 안전 | §7 추상 순서 포함; 실제 스케줄러 통합 not found |
| T05 | 두 연속 방문, 동일 차량 재사용, 다른 도크 메시지, 구세대 재생 | 방문/세대/nonce 불일치 거부 | 구세대 추상만 검사, 실제 ID 공간 전수 검사 미실시 |
| T06 | 다수 지게차 중 하나만 퇴장, 작업자 잔류 | 마지막 인원 철수 전 release 거부 | 실제 다중 점유 모델 미실시 |
| T07 | 구속 실패, 판 미수납, 신호등 고장, 전원 중단, 무검출 고장 | 안전 승인 금지, 기계적 파손은 incident로 기록; 진단 검증 | 감지 고장/허위 정상 극단 변형만 수행 |
| T08 | drop-and-hook, 트랙터만 이동, 잔류 트레일러 재결합 | 화물과 트레일러 위치 일치, 위험 구역 안전 재검증 | 설계만 |
| T09 | 매 정류장과 적재 중간의 적재 제약 | 과적·위치·순서 불가 전이 0 | 설계만 |
| T10 | 영구 ACK 유실/반복 fault·복구, 공정성 | unsafe=0 및 가정하에 진행 가능; 복구 시 기존 토큰 무효 | 안전 추상 검사; liveness 증명 미실시 |
| T11 | 무결함·동일 시드 비교 | 안전 위반 없음, 대기·OTIF·비용 변화 별도 공개 | 실제 게임 실행 미실시 |
| T12 | 사건 로그 재생 | 안전 판정·화물 위치·권한·방문별 지연 정확 복원 | 설계만 |

실무 제품 적용 전 §7.2와 별개로 전체 게임 상태 기계의 전이를 추출하고 축약 모델과 대응시켜야 한다. 독립 검증기에는 안전 오라클을 정책 가드와 별도로 구현한다. 실패하면 최소 반례를 남기고 안전 제약부터 수정한 뒤 성능 최적화한다. 실제 측정값 없이 정상·고장률을 보정값으로 확정하지 않는다.

### 9.3 연구 공백 및 채택 보류 항목

| 요청/근거 | 결과 |
|---|---|
| 실제 도크의 조기 출차 사고율(출차 또는 도크 방문당 분모) | not found |
| 업종·국가별 restraint/신호/ACK 도입 전후 동질적 사고율 | not found |
| 실제 BMW/Skoda/Toyota/Hyundai 도크의 구속장치·PLC·센서·현장 작업 SOP | not found |
| 센서 무검출률, 중복 채널 공통 원인 고장, 장치 가용률/MTBF, 검출 지연, 해제 시간의 일반화된 수치 | not found |
| 실측 ACK 재전송 시간, 하역 지연 분포, 차량/트레일러 시간당 단가 | not found |
| 국가별 세부 안전 인증과 특정 도크별 PLr/SIL, ANSI 규격 전문에 따른 정량 시험 결과 | not found |
| 공개 사고의 원시 시계열 로그·PLC 상태·장비 진단값 | not found |
| 실제 다중 도크·다중 차량·화물 최적화 전체 검증 | 수행하지 않음 |
| 유한 상태 추상 모델 | 자체 실행 완료, §7 결과 재현 가능 |

특히 조기 출차의 가능성은 공식 사고 기록이 뒷받침하지만 구속장치가 사고를 얼마나 줄이는지에 대한 보편적 인과 효과는 확인하지 못했다. 인간에 의존하는 절차와 공학적 장치를 비교한 HSE 지침(https://www.hse.gov.uk/workplacetransport/sitebased.htm)은 방향을 제시하지만 이 프로젝트에 적용할 감소율을 제공하지 않는다. 특정 현장 법 적용과 장비 인증은 현지 전문가 검토 필요.

## 10. 최종 추천–출처 매핑

각 권고의 출처는 그 권고의 현실적 위험·운영 또는 형식검증 방법론을 뒷받침한다. 자체 설계 식과 자체 실행값은 출처 문헌의 직접 제안 또는 공표 결과가 아니다.

| ID | 채택 추천 | 근거 성격 | 직접 근거 URL(전체 주소) | 판정 |
|---|---|---|---|---|
| X030-R01 | 배차 의도와 물리 출차를 분리하여 도크의 안전 허가를 강제 제약화 | OSHA 사고, 공식 해석 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=145143.015 ; https://www.osha.gov/laws-regs/standardinterpretations/2011-03-07 | 채택 |
| X030-R02 | 유효 구속 확인 후 판 전개·진입, 철수·수납 후 해제 | 법규, 집행 지침, 제조사 사례 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.osha.gov/enforcement/directives/std-01-11-007 ; https://www.ritehite.com/en/am/products/vehicle-restraints/loading-dock-controls/interlock-controls | 채택 |
| X030-R03 | 도크판과 트레일러 바닥의 정격·상태, 구속 호환성, 분리 트레일러 지지 확인 | 법규, 운영 지침 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling ; https://www.bluegiant.com/en/resources/faqs/ | 채택, 실제 정격 입력 필요 |
| X030-R04 | 지게차/작업자 위험구역 점유와 출입 차단을 별도 모델링 | OSHA 사고, HSE, 독일 규정 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=114345.015 ; https://www.hse.gov.uk/workplacetransport/factsheets/loading.htm ; https://www.gesetze-im-internet.de/betrsichv_2015/anhang_1.html | 채택 |
| X030-R05 | 내부 작업 허용과 외부 출차 허용 분리, 담당자·운전자 확인 | 공식 지침·집행 및 제조사 | https://www.hse.gov.uk/workplacetransport/sitebased.htm ; https://www.osha.gov/ords/imis/generalsearch.citation_detail?cit_id=01001&id=1147571.015 ; https://og.mhi.org/lodem ; https://www.bluegiant.com/en/resources/faqs/ | 채택 |
| X030-R06 | 방문/세대별 허가 및 ACK, 유실·중복·오래된 신호 거부 | 형식검증/통신 원 논문 | https://lamport.azurewebsites.net/pubs/pluscal.pdf ; https://spinroot.com/spin/Man/Manual.html | 채택(자체 설계) |
| X030-R07 | 감지 고장 시 허가 취소, 무검출 고장 및 구속 파손 별도 위험 모델 | OSHA 지침, HSE, ISO 공개 초록 | https://www.osha.gov/enforcement/directives/std-01-11-007 ; https://www.hse.gov.uk/workplacetransport/sitebased.htm ; https://www.iso.org/standard/73481.html | 채택, 실제 진단 성능 미검증 |
| X030-R08 | 불변식, BFS 전수검사, 결함 주입 반례와 정상 경로를 CI에 포함 | 형식검증 원 논문 및 자체 실행 §7 | https://www.spinroot.com/spin/Doc/ieee97.pdf ; https://lamport.azurewebsites.net/pubs/pluscal.pdf ; https://spinroot.com/spin/Man/Manual.html | 추상 통과, 제품 통합 대기 |
| X030-R09 | 조기 출차와 creep 구분, 강제 이동/고장 물리사건 기록 | HSE 공식 지침, 사고 기록 | https://www.hse.gov.uk/workplacetransport/sitebased.htm ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=116060.015 | 채택 |
| X030-R10 | 트레일러·트랙터·화물·정류장 분리, 매 하역·방문 적재/지지 검사 | OSHA 법규 및 HSE·한국 규정 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.hse.gov.uk/workplacetransport/factsheets/loading.htm ; https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1029039607 | 채택, 상세 물리 검증 대기 |
| X030-R11 | 도크 총 체류, 인터록 차단, 화물 처리, 계약 detention 분리·비용 귀속 | DOT OIG 2018, 자체 비용식 | https://www1.oig.dot.gov/library-item/36237 | 채택, 실측 단가/시간 필요 |
| X030-R12 | 관할별 규칙 프로필, OSHA CMV 선점과 State Plan 구분 | 법규·공식 해석·외국 지침 | https://www.osha.gov/laws-regs/standardinterpretations/2011-03-07 ; https://www.osha.gov/laws-regs/standardinterpretations/2011-06-14 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:31989L0654 ; https://www.gesetze-im-internet.de/betrsichv_2015/anhang_1.html ; https://www.mhlw.go.jp/new-info/kobetu/roudou/gyousei/anzen/0909-1.html | 채택, 국가별 상세 검토 |
| X030-R13 | 근거 없는 사고율·안전타이머·PLr 수치 미기입, 현장 계측/위험 평가 후 확정 | DOT OIG 데이터 한계, ISO 표준 범위, 사고 기록 | https://www1.oig.dot.gov/library-item/36237 ; https://www.iso.org/standard/73481.html ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=145143.015 | 미확인 값 not found, 보정 보류 |
