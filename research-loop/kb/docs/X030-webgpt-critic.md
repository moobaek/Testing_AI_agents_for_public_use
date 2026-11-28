---
id: X030-webgpt-critic
question_id: X030
domain: dispatch-loading
source: webgpt-critic
title: 도크 안전 인터록과 조기 출발 방지
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #6 — 도크 체류시간을 줄이는 정책이 안전 확인 절차를 생략하지 못하게 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X030 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X030 반대 증거 연구보고서 — 안전 신호·구속장치·출차 허가가 모두 있어도 실패하는 도크

조사 기준일: 2026-11-28. 대상: 지역 제조 물류 게임의 트레일러·트랙터·화물·정류장 분리형 이산사건 엔진. 기존 일반 조사 webgpt.md(읽은 master blob SHA e9b23a45bff2fe9ec051ef70b56723b89b9cd698, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X030/webgpt.md)를 GitHub 플러그인으로 확인하였다. 기존 보고서의 정상 시퀀스, 법령 개관, 단일 방문 45개 상태 탐색을 다시 제시하는 대신 **그 모델의 성립 가정을 깨는 실제 사고, 상반되는 관찰, 구현 결함과 두 방문 확장 검사**를 조사한다. 딥리서치 미사용.

## 0. 결론: 기존 결론을 조건부로 채택해야 한다

안전 장치의 설치 여부, 정상 작동 여부, 출차 신호의 표시 여부, 운전자의 수신 확인 여부는 각각 다른 명제다. 네 가지가 전부 충족되어도 그 순간 실제 위험구역이 비어 있고, 차량이 이동하기 전까지 새 작업이 차단되고, 구속·건넘판의 물리 상태와 화물 적재 상태가 유지된다는 증거가 없다면 안전 출차를 보장하지 못한다.

특히 기존 보고서에 없던 세 가지 직접 근거가 중요하다.

- OSHA 132816.015(2021): 구속장치와 신호등 자체는 정상 작동했지만 작업자가 신호를 무시하라는 지시를 받았다는 진술이 있었고, 운전자에게는 신호의 목적을 알리지 않았으며, 하역 중 출차 사고가 발생했다. 장치 고장률을 0으로 놓아도 조직적 비사용이라는 별도 위험이 존재한다. https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=132816.015
- 캐나다 연방 산업안전 심판 결정 05-047(2005): 사고 이후 배차원 권한 제한과 작업자·현장 책임자·운전자의 확인 절차가 도입되었지만 이후에도 무단 조기 출차와 고임장치 사용 중 밀림이 기록되었다. 업체의 통제 성공 주장과 실제 사건 기록이 충돌한다. https://www.canada.ca/en/occupational-health-and-safety-tribunal-canada/programs/decisions/archived/2005/ohstc-2005-047.html
- Gauthier 등(2007), Journal of Safety Research: 도크 구속 수단의 안전성은 해당 설비와 현장 조직의 맥락에 의존한다. 연구기관 IRSST는 모든 구속 수단이 동일하게 효과적이거나 신뢰할 수 있는 것은 아니라고 명시한다. https://pubmed.ncbi.nlm.nih.gov/17300805/ ; https://www.irsst.qc.ca/en/ohs-research/research-projects/project/i/2547/n/development-of-systematic-evaluation-tools-for-truck-restraining-devices-at-loading-docks-0098-0230

자체 실행한 확장 유한 모델의 결과: 정상 378개 도달 상태, 11,340개 상태-사건 검사, 위험 출차 0, 허가 프로토콜 위반 0, 중간 불변식 위반 0. 그러나 다중 점유를 마지막 퇴장 한 번으로 판단하면 위험 출차 전이 36개, 감지되지 않은 허위 비점유 센서 변형 42개, 액추에이터 명령을 완료로 취급하면 18개, 허가 발행 후 뒤쪽 작업자 진입을 무시하면 6개, 거짓 녹색 신호만 믿는 변형 212개가 검출되었다. ACK 생략 또는 잘못된 방문/세대 ACK 수락은 이 모델에서 물리적 위험 출차가 0이어도 프로토콜 위반이 검출되었다. 이 숫자는 §7 코드의 유한 그래프 결과이며 현장 사고 확률이나 독립적인 실측 수치가 아니다.

**결론의 범위**: 통제되는 이동은 안전 가드가 충족되기 전 반드시 거부한다. 통제 밖의 물리 고장·밀림·규칙 위반은 현실 모사 시험에서 독립 위험사건으로 남긴다. 게임 규칙의 안전성을 입증하려고 환경 사건을 삭제하면 안 되며, 반대로 사고를 모사한다고 정상 운행 정책에 위험한 우회를 열어서는 안 된다.

### 0.1 증거 등급과 조사 제한

| 표기 | 의미 |
|---|---|
| [확립] | 법문, 공식 사고 기록의 존재·기재 사항, 형식 방법론의 정리·정의. 단일 기록은 인과 효과의 추정과 다름 |
| [관행] | 감독기관 권고, 제조사 특정 제품 또는 현장 절차. 보편적인 채택률이나 안전성 입증과 다름 |
| [논쟁/반증] | 특정 주장의 반대 사례 또는 증거 부족. 안전 보호 자체가 불필요하다는 의미 아님 |
| [제안/실행] | 프로젝트용 상태·수식·회귀시험 또는 이 조사 중 직접 실행한 결과. 외부 논문에 그대로 실린 값이 아님 |
| not found | 이번 검색으로 검증할 수 없는 근거·수치. 0 또는 부재의 입증이 아님 |

검색은 OSHA 사고/집행 원문, 캐나다 심판 원문과 연방법, IRSST 연구 프로젝트 및 공개 논문 서지, 영국 HSE 지침, 비동기 통신·형식검증 문헌을 우선했다. 기존 보고서와 중복되는 시드 OSHA 문서 및 최소 조문은 반증의 적용 범위를 정하는 경우에만 사용했다. IRSST 연구의 개별 정량 시험 전문 및 Journal of Safety Research 논문 전문은 접근을 완전히 확보하지 못했다(출판사 403, 일부 저장소 캐시 미스). 논문 초록·연구기관 원문 소개와 확인 가능한 서지까지만 사용한다. 정확한 계수·실험 결과를 추측하지 않는다. 제조사 PDF, 기타 논문 PDF는 공개 검색 텍스트를 통해 후보를 식별했으나 페이지 이미지 분석이나 전문 독해를 완료했다고 주장하지 않는다. 특정 공장이나 실제 게임 구현·PLC 소스는 열람하지 않았다.

가정: 프로젝트 브리프의 30초/tick을 비용 환산에 사용하며 안전 전이는 tick 내 순서가 있는 사건이다. 검증 대상은 이미 정차하고 구속·판 전개가 완료된 도크, 최대 두 연속 방문, 세 점유자, 별도 후면 접근구역, 방문당 최대 두 허가 발행, 원자적 사건이다. 방문마다 화물 작업 완료가 별도 검증되었다는 추상 가정을 둔다. 실제 물리 구속의 성능·센서 신뢰성·유한 응답시간은 보장하지 않는다. 실제 현장 작업 절차나 산업 안전 인증의 대체물이 아니다.

## 1. 직접적인 반대 증거: 안전장치와 안전절차는 설치만으로 효력을 보장하지 않는다

### 1.1 새로 확인한 공식 사고 기록과 반례의 형태

아래 기록은 사고의 발생 및 기관이 기재한 내용을 증명하는 자료다. 시스템 로그를 바탕으로 모든 원인을 독립적으로 재구성한 자료는 아니다. 마지막 열의 사건 시험은 기록에서 착안한 자체 추상화이며 당시 사건 순서나 장치의 실제 PLC 코드라는 뜻은 아니다.

| 기록·연도·기관 | 기록에서 확인되는 실패 | 반증되는 설계 가정 | 재사용할 회귀시험·원문 URL |
|---|---|---|---|
| 132816.015, 2021-01-27, 미국 OSHA | 구속·등화 설비가 정상 작동했으나 신호를 무시하라는 이전 지시와 운전자 대상 설명 부재가 보고됨; 하역 중 차량 이동 | 설비 설치 및 정상 = 실사용 및 보호 | 사용하지 않은 안전장치, 역할별 규칙 이해 실패, 운전자 이동 시도 차단. https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=132816.015 |
| 144527.015, 2022-02-11, 미국 OSHA | 외부 녹색등이 간헐적으로 깜박인다는 진술이 있었고, 구속 미체결을 직접 확인했지만 작업자가 트레일러 뒤쪽 화물 고정 작업 중에 이동 발생 | 구속이 풀려 있음 또는 표시등 = 모든 작업 완료 | 지게차뿐 아니라 고정끈 작업자 등 후면 점유를 검사. https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=144527.015 |
| 115441.015, 2019년, 미국 OSHA | 서류를 전달한 후 작업자가 추가 팔레트를 기억해 재진입; 물리 구속과 별도 통신 수단이 없었음 | 서류 전달 또는 한 번의 작업 완료 = 재진입 불가 | 승인 이후 추가 작업 요구, 이전 허가 취소 없이 재진입할 수 없는지. https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=115441.015 |
| 200822724, 2004-12-03, 미국 OSHA | 구속장치 고착을 해결하는 작업 중 야드 작업자와 운전자가 도크 작업자의 위치를 알지 못했고 가시성·언어 제약도 존재 | 정비 작업은 일반 하역 완료의 하위 상태이므로 안전 | 고착 시 정비 모드·위험구역 격리·차량 위치 변경 차단. https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=200822724 ; https://www.osha.gov/ords/imis/establishment.inspection_detail?id=308147453 |
| 118013.015, 2019-07-02, 미국 OSHA | 차량 자체는 도크에 구속되어 있었으나 움직이는 수직형 도크판 주변에서 사고 발생 | 차량이 출발하지 않으면 모든 도크 위험이 제거됨 | 판 구동의 스윕 영역 출입 방지와 구동 중 사람 확인. https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=118013.015 |
| 106208.015, 2018-06-05, 미국 OSHA | 도크 구속장치 정비 중 차량 접근을 물리적으로 막는 조치가 없었음 | 출차만 차단하면 정비 중 안전 | 도크 정비 상태에서 입차·후진·자리 이동 금지. https://www.osha.gov/ords/imis/establishment.inspection_detail?id=1320598.015 |
| 201350741, 1999-05-24, 미국 OSHA | 트레일러 브레이크가 설정되어 있었으나 차량 이동이 발생했고 트랙터 브레이크와 바퀴 고임은 미적용 | trailerBrake=true 만으로 immobilized=true | 트랙터·트레일러의 브레이크, 결합, 외부 구속을 따로 검사. https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=201350741 |
| 166926.015, 2024-05-25, 미국 OSHA | 트레일러 교체 업무 중 차량이 굴러가는 사고. 현장 구속·고임·지지 수단 부재가 기록됨 | drop-and-hook은 하역 작업이 아니므로 정지 안전 검증 생략 가능 | 결합 변경과 주차 상태 독립 검사. 검색 공개 기록으로 확인, 직접 열기 캐시 미스. https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=166926.015 |

원문에 없는 ACK 유실, 센서 모델명, PLC 결함, 특정 직원의 의도, 실제 잠금 강도는 단정하지 않는다. 예컨대 132816.015의 의미는 정상 작동하는 장치라도 관리 체계의 비사용 때문에 현장이 안전하지 않을 수 있다는 것이다. 구속장치가 체결된 채 실제 파단되었다는 뜻은 아니다. 144527.015 역시 신호 간헐 고장 진술과 점유자의 존재를 보여주지만 그것이 유일한 원인이라는 뜻은 아니다. 위 출처의 개별 공개 요약에는 방문 횟수·동일 설비 노출시간 분모가 없다. 사고율 비교에는 사용할 수 없다.

### 1.2 절차의 반복 개정과 무사고 주장에 대한 반대 관찰

Douglas Malanka(2005), 캐나다 Occupational Health and Safety Tribunal, 결정 05-047, Consolidated Fastfrate 사건. https://www.canada.ca/en/occupational-health-and-safety-tribunal-canada/programs/decisions/archived/2005/ohstc-2005-047.html

판정문 §§4–5, 47, 51, 57–66, 91–104를 중심으로 읽었다. 사고 이후 책임자를 거치도록 배차 권한을 바꾸고 서류·작업 중지 확인을 도입하였다. 사업주는 이후 사고가 없다는 점을 들어 위험이 관리되었다고 주장했다. 그러나 심리에는 지시되지 않은 트레일러 이동, 잘못 선택된 트레일러, 눈·얼음 조건에서 고임장치가 있었음에도 이동한 사례, 이후 개정된 절차를 모르는 외부 운전자 사례가 제출되었다. 2005년 11월 28일 조기 출차 위험 시정 및 우발 이동 방지에 관한 지시가 내려졌다.

[논쟁/반증] 사건 기록이 없다는 것과 위험이 제거되었다는 것은 동일하지 않다. 이 결정은 같은 사업장의 사후 운영 검증이 초기에 주장된 통제 성공과 불일치하는 사례다. 독립 무작위 대조시험이나 해당 절차가 사고율을 증가시킨다는 통계적 결과는 아니다. 반복 보고된 사건의 방문별 분모, 근무조별 노출 및 사고 보고 감도는 not found.

이 사건에서 우리 게임이 받아야 할 시험은 규칙을 잘 모르는 신규 운전자, 배차 책임자와 도크 책임자의 상충, 잘못 선택된 트레일러 ID, 규칙 전달 지연, 구속의 환경 의존성이다. 모든 방문 운전자에게 같은 지식이 있다고 가정하면 중요한 실패가 사라진다. 출처는 같은 결정문과 연방 규정 §14.37(2): https://laws-lois.justice.gc.ca/eng/regulations/SOR-86-304/section-14.37.html?wbdisable=true .

### 1.3 직접 연구에서 확인한 보편 성능 주장의 한계

| 연구·저자·발표처 | 확인한 사실과 확인하지 못한 사실 | URL |
|---|---|---|
| François Gauthier, Laurent Giraud, Sylvain Bournival, Réal Bourbonnière, Jean-Guy Richard, Renaud Daigle, Serge Massé (2007), Development of a loading dock safety evaluation tool, Journal of Safety Research 38(1), 35–51 | 기술적 고장과 환경, 인간과 보호수단의 상호작용을 연구하고 맥락별 평가 도구를 제시했다. 초록 및 서지 확인. 특정 장비별 사고율의 정량 우열·독립 재현 결과 not found | https://pubmed.ncbi.nlm.nih.gov/17300805/ ; https://doi.org/10.1016/j.jsr.2006.08.008 ; https://pharesst.irsst.qc.ca/etudes-primaires/940/ |
| IRSST 연구 0098-0230, 2004년 완료, R-381 및 13개 부록 | 현장별 보호수단 평가 도구 개발·검증 프로젝트. 부록 목록에는 FMEA(RA3), 고장수목(RA4), 미끄러짐(RA5), 전도(RA6), 후면 충돌방지대 강도(RA7), 고임장치 예비 시험(RA8), 도구 검증(RA13)이 포함됨. 공개 프로젝트 소개와 서지 확인, 정량 시험 전문 미확보 | https://www.irsst.qc.ca/en/ohs-research/research-projects/project/i/2547/n/development-of-systematic-evaluation-tools-for-truck-restraining-devices-at-loading-docks-0098-0230 |
| Gauthier 등(2004), IRSST RA5-381, semi-trailer slipping | 미끄러짐을 별도의 물리 모델로 연구한 보고서 서지. 마찰계수·시험별 수치 not found | https://pharesst.irsst.qc.ca/rapports-scientifique/581/ ; https://doi.org/10.70010/REYW3988 |
| Gauthier 등(2004), IRSST RA6-381, semi-trailer tipping | 세미트레일러 전도 연구 서지. 실제 조합별 안전 한계 not found | https://pharesst.irsst.qc.ca/rapports-scientifique/579/ ; https://doi.org/10.70010/QUHV9614 |
| Gauthier 등(2004), IRSST RA7-381, finite-element study of underride guard strength | 후면 충돌방지대의 강도를 별개로 연구. 모든 차량 후면 바가 구속장치에 적합하다는 결과 not found | https://pharesst.irsst.qc.ca/rapports-scientifique/580/ ; https://doi.org/10.70010/PQBR5825 |
| Réal Bourbonnière, Laurent Giraud, François Gauthier, Sylvain Bournival, Renaud Daigle (2006), Efficacité des cales de roue..., Travail et santé 22(1), S2–S6 | 바퀴 고임 효과에 관한 예비 연구의 출판 확인. 연구기관 목록에서 확인했으며 전문·원시 시험 데이터 not found | https://www.irsst.qc.ca/en/ohs-research/research-projects/project/i/2547/n/development-of-systematic-evaluation-tools-for-truck-restraining-devices-at-loading-docks-0098-0230 |

동일한 연구 프로젝트의 부록과 후속 논문을 서로 독립적인 복제 연구로 세지 않는다. 연구기관의 도구 검증과 사고율 감소 검증은 다르다. 도크 신호 또는 디지털 ACK 추가가 사고율을 얼마나 줄였는지, 구속장치 A/B의 동질 조건 통제 실험, 유의하지 않은 결과의 원자료, 정식 replication failure 논문: not found. 반대 관점에서 중요한 것은 이 미확인이 임의의 성공률이나 위험률을 부여할 근거가 되지 않는다는 점이다.

## 2. 실패 조건을 관할 법규와 혼동하지 않기

| 관할 / 지위 | 확인된 조건 | 잘못된 추론을 금지할 이유 / 출처 |
|---|---|---|
| 미국 연방 OSHA eTool, 공식 운영 지침 | 차량·판·바닥·하역 장비가 안전한지 확인하도록 안내 | 가이드에 예시된 방법 하나를 설치하면 전체 시스템 안전이 자동 인증된다는 의미가 아님. 시드 확인: https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling |
| 미국 OSHA STD 01-11-007, 1981-08-05, 집행 지침 | 바퀴 고임과 동등한 실효적 보호를 제공하는 기계 장치, 제조사 지침에 따른 설치·유지·사용, 손상 장비 즉시 사용 중단을 조건으로 기술적 위반을 de minimis로 취급 | 모든 구속장치 또는 모든 우회 상태를 인정한 것이 아님. 시드 확인: https://www.osha.gov/enforcement/directives/std-01-11-007 |
| 미국 29 CFR 1910.26, 1910.178 및 2011년 해석 | 판의 하중·고정·차량 이동 방지, 지게차 작업 보호. CMV 관련 OSHA 집행 선점 범위 별도 | 연방 OSHA 집행 예외를 공장 전체의 안전 보호 면제로 해석하지 말 것. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.osha.gov/laws-regs/standardinterpretations/2011-03-07 |
| 캐나다 연방 COHSR §14.37(2), 법문 | 철도 차량 이외 차량에 하역 장비가 진출입할 때 브레이크 이외의 수단도 이용한 고정 요구 | 2005년 심판의 해당 사업장 적용 사례와 연방 법문이며 캐나다 모든 주의 동일한 규정 또는 미국 규정이 아님. https://laws-lois.justice.gc.ca/eng/regulations/SOR-86-304/section-14.37.html?wbdisable=true |
| 영국 HSE, 공식 지침 | driveaway와 creep를 구별하며 인간 행동에 의존하는 대책이 공학적 해결책보다 덜 신뢰할 수 있다고 안내 | 어느 제품의 효과가 특정 비율이라는 실험값은 아님. https://www.hse.gov.uk/workplacetransport/sitebased.htm |
| 미국 29 CFR 1910.147(a), (c), (f), 법문 | 해당 범위의 설비 정비 중 예상하지 못한 에너지 투입·방출 제어, 그룹 잠금 및 인계 조건 | 일반 출차 ACK가 물리 에너지 격리와 같은 것이 아니다. 정비 작업에 해당 조항 적용 여부와 예외는 현장별 판정. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147 |
| EU/독일/한국/일본 보드 | 기존 일반 보고서의 관할별 검토를 재사용하되 안전 모델의 가정으로 구분 | 실제 BMW/Škoda/Toyota/Hyundai 현장의 설비·SOP·정비 규칙, 각 공장 특화 예외 및 실제 법적 적합성 not found. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X030/webgpt.md |

OSHA 지침에서 안전 시스템의 디지털 토큰, ACK 개수, 두 채널 센서, 구속 해제 타이머의 수치를 일률적으로 의무화한다는 근거: not found. 프로젝트의 추상 설계 제약은 법조문의 직접 번역이 아니다. 정비용 LOTO를 일상적 차량 구속 전부의 동일한 법적 의무로 확대 해석하지 않는다.

## 3. 반례를 만들 수 있는 지식·물리·권한 모델

### 3.1 상태가 다르다는 사실 자체가 모델의 핵심

[제안] 실제 상태 X, 센서/기록 관측 O, 행위자별 지식 K, 허가 A, 명령 U를 별도 보관한다.

$$X(t)=(x,v,R_{phys},P_{phys},Z,L,S,B_h,B_T,J),\quad O_i(t)=(\hat x_i,\text{status}_i,\text{time}_i,\text{session}_i).$$

x[m]는 도크와 트레일러 상대변위, v[m/s]는 상대속도, R_phys는 물리 구속(engaged/releasing/released/failed/unknown), P_phys는 판(bridged/moving/home/failed/unknown), Z는 위험구역 내 사람·장비 ID 집합, L은 트레일러 소유 화물 ID·위치·상태, S는 지지장치 상태, B_h와 B_T는 트랙터와 트레일러 브레이크 실제 상태, J는 결합 ID. 이산 기호는 무차원이며 UNKNOWN은 0과 동치가 아니다. 아래 규칙과 식은 본 보고서의 제안이다. 직접 사고 근거: https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=144527.015 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=118013.015 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=201350741 .

| 행위자/객체 | 실제로 보유하는 정보 | 잘못 아는 상태의 시험 |
|---|---|---|
| 배차원 | 운행 의도, 업무·예정 정류장, 수량, 공개된 작업 보고 | 예정 시각이 지났으므로 실제 빈 도크라고 믿음 |
| 하역 작업자 | 자신의 작업·진입·퇴장, 화물 처리 | 다른 작업자가 이미 철수했다고 오인; 마지막 물품 추가 |
| 도크 책임자/PLC | 센서 피드백·작업 종료 확인·허가 세션 | 센서 stuck-safe, 명령과 완료 혼동, 정비 작업자 미관측 |
| 운전자/야드 트랙터 | 자신에게 표시된 신호, 수신 토큰, 자신의 결합 정보 | 타 차량 또는 이전 방문 토큰을 현재 허가로 오해; 표시등 목적을 모름 |
| 트레일러 | 자체 물리 위치, 결합, 구속, 적재물과 안정성 | 트랙터 위치를 복사해 화물 위치가 순간 이동하는 버그 |
| 시험 오라클 | 진실 상태와 모든 사건의 시간순 원장 | 이 정보를 정책에 공급해 관측 결함을 없애는 오류 |

관측이 신뢰할 수 있는 조건을 모델의 별도 가정으로 명시한다. 단순한 집합 예로, 모든 가능한 실제 상태 중 관측 O와 모순되지 않는 집합을 B(O)라 하면

$$K_{\mathrm{safe}}(O)=\forall x'\in B(O):Safe(x').$$

이 조건을 만족할 때에만 안전하다고 추론할 수 있다. 센서가 동일한 안전값을 내는 두 실제 상태 중 하나라도 위험하다면 지식으로 안전을 결론 낼 수 없다. 이는 본 보고서의 보수적 정의이며 실제 센서의 관측가능성 측정값은 아니다. 위 2021년 OSHA 사고와 캐나다 05-047은 특히 역할별 정보와 운용의 차이를 뒷받침한다.

### 3.2 독립 확인이 실제로 독립적인지 반증하기

[제안] 센서 채널 A,B가 위험 상황에서 거짓 안전을 보고하는 사건을 F_A,F_B라 하자. AND 허가의 위험한 오인 확률은

$$P(F_A\cap F_B\mid U)=P(F_A\mid U)P(F_B\mid F_A,U),$$

U는 실제 위험 상태이고 확률은 무차원이다. 두 번째 조건부 확률이 첫 번째 채널과 독립이라는 가정이 검증된 경우에만 각 확률의 곱으로 간소화 가능하다.

공통 원인 C가 존재할 때:

$$P(F_A\cap F_B\mid U)=P(C\mid U)P(F_A\cap F_B\mid C,U)+P(\neg C\mid U)P(F_A\cap F_B\mid\neg C,U).$$

예컨대 가상 시험에서 동일한 제어기 값 하나를 화면 두 곳에 보여주는 방식은 독립 확인 두 개가 아니다. 이 식은 조건부 확률의 항등식이며 현장 측정값은 아니다. 운영·설비·환경을 함께 평가해야 한다는 직접 연구 근거: https://pubmed.ncbi.nlm.nih.gov/17300805/ . 실제 도크의 채널별 P(F_A|U), 공통 원인 비율, MTBF, 진단 커버리지, PLr 및 SIL의 현장 입력값은 not found.

### 3.3 구속이 체결되어도 움직이는 상황과 별도 물리 오라클

[확립된 위험 사례] 캐나다 05-047의 얼음 조건에서는 고임이 적용되어도 차량이 미끄러지는 사건이 보고되었다. HSE는 차량 이동과 하역 충격으로 인한 creep를 별개로 설명한다. https://www.canada.ca/en/occupational-health-and-safety-tribunal-canada/programs/decisions/archived/2005/ohstc-2005-047.html ; https://www.hse.gov.uk/workplacetransport/sitebased.htm .

[제안] 정지한 차체의 종방향 힘 여유를 매우 단순한 스크리닝 모델로 표현한다.

$$F_{\mathrm{demand}}(t)=M_{\mathrm{eff}}g\sin\theta+F_{\mathrm{disturb}}(t)+F_{\mathrm{drive}}(t),$$
$$F_{\mathrm{margin}}(t)=F_{\mathrm{resist,eff}}(t)-|F_{\mathrm{demand}}(t)|.$$

M_eff[kg]는 현재 결합 상태에서 유효하게 움직이는 질량, g[m/s²]는 중력가속도, theta[rad]는 도크 경사(부호는 이동방향 기준), F_disturb[N]는 하역 충격 등 외력, F_drive[N]는 구동력, F_resist,eff[N]는 실제로 확보한 정지 저항의 보수적 하한이다. 장치별 정격의 단순 합을 F_resist,eff로 놓지 않는다. 저항 경로의 공통 부품·접촉·바닥·파단 한계가 다르므로 현장 조합별로 확인한다. 단순 Coulomb 접촉 모형에서는 한 접촉의 미끄럼 한계가 mu*N이고 mu는 무차원, N은 해당 접촉 수직반력[N]이지만 이 식만으로 고임장치 기하학이나 충격에 따른 동적 거동을 설명할 수 없다.

$$GapSafe = (d(t)\le d_{\mathrm{allow}})\land (o_{\mathrm{lip}}(t)\ge o_{\min})\land SupportStable.$$

d는 실제 차량-도크 간격[m], o_lip는 건넘판 겹침 길이[m], d_allow와 o_min은 장비 및 현장에 의해 검증된 값[m]. SupportStable은 현재 연결·지지와 작업 하중에 대한 안정 판정이다. 수치 임의 지정 금지. F_margin<0은 위험 경고 조건이지 시간에 따른 미끄럼 속도나 실제 파단을 계산한 것이 아니다. 반대로 F_margin≥0도 동적 안전의 충분조건이 아니다.

실측 마찰계수, 반복 지게차 통행에 의한 변위 분포, 구속별 힘 허용값, 차량 후면 구조의 해당 작업 하중 성능: not found. 위 IRSST RA5/RA6/RA7 서지 및 05-047은 이 변수를 분리할 필요를 지지하지만 본 식의 계수를 제공하지는 않는다. 출처: https://pharesst.irsst.qc.ca/rapports-scientifique/581/ ; https://pharesst.irsst.qc.ca/rapports-scientifique/579/ ; https://pharesst.irsst.qc.ca/rapports-scientifique/580/ .

## 4. 수정해야 할 전이 가드 및 시간 논리

### 4.1 작업 완료가 안전 종료가 되는 조건

[제안] Z를 {지게차 내부, 판 위, 트레일러 내부 보행자, 화물 고정/도어 작업자, 후면 협착 구역, 정비 구역}의 사람·장비 집합으로 정의한다. 필요한 경우 각 위험 동작에 대해 구역 집합 Z_move, Z_plate, Z_couple을 다르게 설정한다. 완료 수량과 별도로 작업 출입권의 닫힘과 재개를 관리한다.

$$G_{\mathrm{stow}}=R_{\mathrm{confirmed}}\land Closed\land (Z_{\mathrm{plate}}=\varnothing)\land FeedbackValid\land \neg Maintenance.$$
$$G_{\mathrm{release}}=Closed\land (P_{\mathrm{phys}}=HOME)\land(Z_{\mathrm{move}}=\varnothing)\land FeedbackValid\land\neg Maintenance.$$
$$G_{\mathrm{move}}=DispatchIntent\land ValidPermit\land MatchAck\land Closed\land (Z_{\mathrm{move}}=\varnothing)\land(P_{\mathrm{phys}}=HOME)\land(R_{\mathrm{phys}}=RELEASED)\land CargoFeasible\land RouteFeasible\land\neg Maintenance\land EvidenceValid.$$

각 항은 불리언; 등화만으로 어느 항도 자동 충족되지 않는다. 실제 실행 코드는 아래 §7의 작은 추상 버전이며 현장 적용 시 위 가드 전체를 구현하고 독립 오라클로 검증한다. 물리 가드의 배경: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=144527.015 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=118013.015 .

| 사건 | 실패하는 단순 규칙 | 대체 전이 조건 |
|---|---|---|
| 종료 확인 | exit를 한 번 수신하면 empty=true | ID 기반 출입 집합 차감, 전체 비점유 확인, 재진입 차단 |
| 판 수납 | stow command를 home으로 기록 | MOVING으로 전이; 현재 명령 세대의 물리 home 확인만 HOME |
| 구속 해제 | release command를 released로 기록 | RELEASING으로 전이; 안전한 해제 피드백만 RELEASED |
| 허가 후 추가 작업 | 기존 허가 유지하고 작업 재개 | 허가 취소·이전 토큰 무효·필요 시 재구속 후 새 작업 세대 |
| 후면 정비·끈 고정 | 지게차가 없어 녹색등 유지 | 별도 위험구역 점유; 해당 움직임 차단 |
| 장치 고착 | 일반 출차/재배치로 정상 복구 간주 | 정비 상태 격리, 장치 및 작업자 상태 확인 후 새 방문 승인 |
| 센서/전원 이상 | 최근 안전값 유지 | UNKNOWN, 새 허가 금지, 기존 허가 폐기; 안전한 복구 절차 필요 |
| 다른 트랙터/트레일러/도크 방문 | 차 번호 또는 ACK 플래그만 확인 | 도크·트레일러·트랙터·방문·허가 세대·명령 ID가 모두 일치 |

이 표는 재설계 제안이다. 근거: https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=115441.015 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=200822724 ; https://www.osha.gov/enforcement/directives/std-01-11-007 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147 .

### 4.2 ACK를 믿을 수 없는 경우: 수신과 효과를 구별

Jerome H. Saltzer, David P. Reed, David D. Clark (1984), End-to-End Arguments in System Design, ACM Transactions on Computer Systems 2(4), 277–288, DOI https://doi.org/10.1145/357401.357402 . 저자 공개 원문 https://web.mit.edu/saltzer/www/publications/endtoend/endtoend.pdf ; 공개 텍스트 https://tamnd.github.io/papers-reader/p/saltzer-1984-endtoend/en/ . 전달 확인이 대상 응용의 실제 작업 완료를 보증하지 못한다는 논점은 도크에도 적용할 수 있다. 도크 안전에 대한 해당 논문의 실험은 없다.

[제안] ACK 종류를 분리한다.

- Transport ACK: 메시지 수신에 관한 확인.
- Application ACK: 운전자 또는 차량 제어기가 현재 출차 허가의 의미·대상을 받아들였다는 확인.
- Physical feedback: 실제 구속 해제 및 판 수납·위험구역 상태에 대한 증거.
- MOVE_COMMIT: 그 순간 가드를 다시 검사한 실제 이동 승인.

$$id=(dockId,trailerId,tractorId,visitId,epoch,nonce),\quad MatchAck=(id_{ack}=id_{permit}=id_{current}).$$

토큰 만료 시간은 같은 단위의 t와 expiry를 비교한다. 세대·nonce가 재시작 또는 숫자 래핑 때문에 재사용되면 안전 추론은 실패할 수 있다. 세대 식별의 완전성은 본 모델의 요구이지 특정 현장 장치에 이미 존재한다는 주장이 아니다. 영구 ACK 유실에서 자동 허가를 만들면 안전이 아니라 진행을 강제로 만족시키는 셈이다. 재시도는 동일 메시지의 중복 실행을 방지해야 한다.

조건부 반대 결론: 완전한 현장 물리 구속 및 직접 출입 차단이 독립적으로 모든 위험 이동을 막고, 운전자에게 적용할 별도 ACK 의무가 없다면 디지털 ACK를 추가하는 것만으로 물리 안전이 더 좋아진다는 결론은 성립하지 않는다. §7 no_ack와 stale에서 이러한 추상 조건을 보인다. 이것은 ACK를 현장에 임의로 생략하라는 권고가 아니라, ACK를 물리 안전의 대리 지표로 취급하면 안 된다는 증거다. 실제 비교 실험 not found.

### 4.3 안전과 진행성을 분리한 판정식

$$\Box(MOVE_{\mathrm{commit}}\Rightarrow Safe_{\mathrm{physical}}(X_{\mathrm{pre}})\land ProtocolValid),$$
$$\Box((P_{\mathrm{phys}}\ne HOME)\Rightarrow \neg Release_{\mathrm{commit}}),$$
$$\Box((Z_{\mathrm{plate}}\ne\varnothing)\Rightarrow\neg PlateMotion_{\mathrm{start}}),$$
$$\Box((Maintenance\lor Z_{\mathrm{rear}}\ne\varnothing)\Rightarrow\neg ControlledVehicleMotion),$$
$$\Box((FaultDetected\lor Reopen\lor VisitChange)\Rightarrow\bigcirc\neg ValidPermit).$$

□는 모든 상태/전이에 항상, ○는 다음 상태, X_pre는 이동 시작 직전 상태이다. 출차가 아닌 입차·후진·결합 변경은 해당 구역과 물리 조건에 대한 별도의 ControlledVehicleMotion으로 모델링한다. 본 §7에서는 출차 및 일부 중간 조건만 실제 검사했고 입차·후진·판 스윕의 전체 동역학은 검사하지 않았다.

[제안] 물리적 강제 움직임까지 통제할 수 있다는 전제는 별도 표기한다.

$$Assumptions_{mechanical}\land Assumptions_{observation}\land Assumptions_{atomicity}\ \Longrightarrow\ \Box\neg UnsafeControlledDeparture.$$

환경의 물리 고장으로 발생한 움직임은 별도 사건으로 기록하며 정상 제어기가 보낸 명령으로 분류하지 않는다. 외생 사고의 물리 가능성을 지우지 말 것. 사고 배경: https://www.hse.gov.uk/workplacetransport/sitebased.htm ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=200822724 .

[확립 방법] Ilan Beer, Shoham Ben-David, Cindy Eisner, Yoav Rodeh (2001), Efficient Detection of Vacuity in Temporal Model Checking, Formal Methods in System Design 18, 141–163, https://doi.org/10.1023/A:1008779610539 ; IBM 원문 초록 https://research.ibm.com/publications/efficient-detection-of-vacuity-in-temporal-model-checking . 함의의 전건이 한 번도 성립하지 않는 경우 참이 되는 공허성 문제와 비자명한 증인 경로를 형식화하였다. 우리 사례의 금지 전이만 검사할 경우 아예 출차가 불가능한 프로그램도 통과할 수 있다. 따라서 정상적인 여러 정류장 완료 경로와 실제 사고 형태의 결함을 검출하는 mutation을 함께 요구한다.

진행성의 예:

$$\Box((Requested\land StableSafe\land FairActors\land EventuallyDelivered)\Rightarrow\Diamond Departed).$$

◇는 언젠가, FairActors와 EventuallyDelivered는 관련 행동·메시지의 공정성 가정이다. 영구 고장이나 끝없는 재요청 아래 출차 보장을 할 수 없다. §7은 두 방문 성공 경로의 존재만 확인한다. 모든 공정 실행의 진행성 및 복구 가능성은 not found/미검증.

## 5. 정류장별 화물·트레일러·트랙터 분리: 최종 상태만 검사하면 실패

여기서는 기존 보고서의 적재 수식 전체를 반복하지 않고 반례만 추가한다. 도크 제어의 위험은 출발 승인뿐 아니라 적재 상태의 실시간 변화로도 발생한다. OSHA eTool은 지게차 하중중심과 정격, 차량 바닥 및 진입 조건을 별도 고려하도록 안내한다. https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling ; Gauthier 등 IRSST RA6-381 전도 연구 서지 https://pharesst.irsst.qc.ca/rapports-scientifique/579/ .

[제안] 임의 방문 j의 모든 부분 하역 사건 n에 대해

$$FeasibleTrip=\bigwedge_j\bigwedge_{n\in Events(j)}(LoadOK_{j,n}\land StabilityOK_{j,n}\land DockOK_{j,n})\land PrecedenceOK\land TimeWindowOK.$$

LoadOK는 총중량, 개별 위치·정격, 접근 순서를 포함한 판정, StabilityOK는 실제 지지조건에서의 반력 및 안정성, DockOK는 해당 동작의 도크 가드, PrecedenceOK는 각 물품 수거가 인도보다 앞선다는 조건, TimeWindowOK는 시간창·운행조건이다. 모두 불리언. 출발 한 번의 최종 화물 질량만 확인하는 것이 아니다.

가상 반례(실물 계수 아님): 강체·수평·준정적 트레일러, 지지점 x=0 및 x=4m. 트레일러 자체 질량 2,000kg을 x=2m, 화물 A 1,500kg을 x=0m, 화물 B 1,500kg을 x=8m에 둔다. B는 지지점 뒤쪽 오버행에 위치한다고 가정한다. 허용 지지 반력·차량 제원으로 해석하면 안 된다.

$$R_0/g=\sum_i m_i(4-x_i)/4,\qquad R_4/g=\sum_i m_i x_i/4.$$

반력 R[N]을 g[m/s²]로 나눈 값은 kg 상당 질량이다. 모두 적재할 때 R_0/g=1,000kg + 1,500kg - 1,500kg=1,000kg; R_4/g=1,000kg+0+3,000kg=4,000kg. A를 먼저 내리면 R_0/g=-500kg으로 무지지(들림) 위험을 나타낸다. 이후 B를 내리면 빈 트레일러는 다시 두 반력이 양수가 된다. 최종 공차 상태의 안정 판정만으로 중간 위험을 놓친다. 반대로 B를 먼저 내리면 이 단순 모형에서는 음의 반력이 생기지 않는다. 이는 순서에 따라 반대 결론이 가능한 자체 산술 예시이며 실제 허용 용량·도크 하중 동역학은 별도 입력이다.

다음은 독립 검증용 추가 벡터(§7 BFS에 화물 공간 전체는 포함하지 않음).

| 시험 | 거부/허용 조건 |
|---|---|
| A 우선 하차 → B 하차 | 중간 지지 반력이 음수이면 첫 하차 거부 |
| B 우선 하차 → A 하차 | 위 가상 모형에서 양의 반력; 기타 하중·접근 제약 추가 검사 |
| 트랙터 H1 분리, T1 적재 상태 유지 | H1만 이동하더라도 화물 L(T1)은 그대로. 분리와 지지 전이 자체가 안전해야 함 |
| H2로 T1 교체 연결 | 이전 H1 허가 무효; 실제 결합·화물·작업자 상태 재검사 |
| 같은 T1이 다음 도크를 방문 | 이전 방문 토큰 금지. 새 정류장별 현장 규칙과 상태 검사 |
| 회송·공차 | 무게가 작아도 도크판/사람/브레이크 문제는 별도 검사 |

분리와 운행 중 굴러감에 관한 반례 출처: https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=166926.015 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=201350741 . 실제 적재물/차량의 정량 지지 한계: not found.

## 6. 지연 비용의 반대 방향: 안전 장치 추가 = 비용 증가라는 결론도 보편적이지 않다

기존 보고서에 총 체류 및 자원별 비용식과 DOT OIG 2018 보고서가 있다. 여기서는 비용 귀속 실패와 잘못된 분모만 추가한다. DOT OIG, 2018-01-31, Estimates Show Commercial Driver Detention Increases Crash Risks and Costs, but Current Data Limit Further Analysis, https://www1.oig.dot.gov/library-item/36237 . 기존 근거의 자료 한계 때문에 총 체류와 계약 detention을 구분한다. 별도의 구속/ACK 지연이 일으킨 인과 효과 수치는 not found.

### 6.1 동시 대기를 합산하면 과다 계상

[제안] 사건 시각 t에서 요청이 있으며 도크가 계속 점유되고 물리·프로토콜 안전으로 차단된 상태를 B(t)=1이라 한다. 차단 이유 집합 R(t)에는 장치 완료 대기, 작업자 철수, ACK, 고장, 재검증이 포함된다. t[s].

$$T_{\mathrm{block}}=\int_0^H {\bf1}_{B(t)}dt,\quad T_r=\int_0^H{\bf1}_{B(t)\land r\in R(t)}dt.$$

H는 관찰기간[s]. T_block 및 T_r 단위 s. 동시 사유가 있으면 sum_r T_r≥T_block일 수 있으므로 모든 T_r에 같은 자원 단가를 곱해 합산하면 과다 계상한다. 독점 사유 또는 중첩 사유로 분류하며, 물리 사유를 없애는 반사실 평가 없이 단순 사유별 체류를 인과적 비용이라고 부르지 않는다.

$$\Delta C_{\mathrm{policy}}=\frac1n\sum_{i=1}^{n}[C_{\mathrm{new}}(\omega_i)-C_{\mathrm{ref}}(\omega_i)].$$

omega_i는 동일하게 대응한 외생 시나리오/시드, n은 짝의 수. C는 같은 평가기간과 동일 장부 정의에서 cost units. 안전을 위반한 팔은 경제 판정에 앞서 불합격으로 처리한다. 안전 위반을 유한 벌금으로 상쇄하는 방식은 이 프로젝트의 제안에서 제외한다.

### 6.2 반대 결론이 성립하는 자원별 경우

가상 예: 30초/tick, 6 tick=180s. 도크에서 추가 안전 확인에 6 tick 필요해도 트랙터와 트레일러가 반드시 같은 시간 동안 묶이는 것은 아니다. 시간요율 r_h=60, r_T=10 cost units/hour라고 임의 가정할 때, 둘 다 추가 점유하면 (60+10)*180/3600=3.5 cost units. 이미 적법하게 분리된 트랙터가 다른 작업에 종사하고 트레일러만 점유되면 10*180/3600=0.5 cost units. 후자의 경우에도 화물과 도크 비용 및 대체 업무 기회비용은 별도 계상한다. 가상 요율은 출처의 실측값이 아니다. 분리 트레일러의 안전한 작업 조건은 OSHA 1910.178 및 2024 OSHA 사고로 별도 확인해야 한다. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=166926.015 .

안전한 다른 업무와 겹치는 ACK 시간의 한계 자원 비용은 0일 수도 있다. 반대로 같은 지연이 교대 종료, 후속 조립 결품과 결합하면 선형 시간 단가보다 더 큰 전체 비용을 유발할 수 있다. 이는 일정과 장부 구조에 따른 조건부 수학적 결과이며 실제 Leipzig·Asan 보드에서 어느 방향인지 실측하지 않았다. 실제 요율, 작업 시간분포, 설비 가용률, 인터록 고장에 의한 추가 체류비: not found.

### 6.3 실패하는 안전 KPI

| 지표 | 분자/분모 | 실패 형태 |
|---|---|---|
| unsafe controlled departure rate | 위험 상태의 실제 통제 출차 수 / 전체 통제 출차 수 | 분모 0이면 NA, 아예 출차를 차단해 0이라고 보고하지 않음 |
| unauthorized attempt rate | 허가 없는 이동 시도 수 / 전체 이동 시도 수 | 시도가 차단되었는지와 실제 움직임을 별도 기록 |
| unsafe physical incident exposure | 위험 물리 움직임 또는 붕괴 사건 수 / 위험 작업 노출 시간(시간) | 사고 기록에 노출 분모가 없으면 계산 불가 |
| completed visit share | 종료까지 정상 출차한 방문 / 시작 방문 | 종료 미완료 방문 누락 금지 |
| censored blocked time | 종료까지 관찰된 차단시간 합 / 시작 방문 | 종료 이후 대기의 전체 지속시간은 미관측; 임의로 0 처리하지 않음 |
| valid ACK coverage | 현재 세션·세대 ACK가 있는 실제 출차 수 / 통제 출차 수 | 물리 안전과 독립 지표, ACK 유실이 실제 위험 출차와 일치하지 않을 수 있음 |
| mutation detection | 오라클이 검출한 의도적 결함 변형 수 / 주입한 결함 변형 수 | 현장 고장 검출률과 다른 분모 |

모두 프로젝트 제안 지표. 실제 도크의 방문·노출 분모, 독립 전후 비교·사고율의 신뢰구간: not found. 대표적 사고에서 안전 장치가 설치되었다는 사실은 위 지표들의 분자를 계산할 수 있는 원시 로그가 아니다. 출처 https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=132816.015 ; https://www1.oig.dot.gov/library-item/36237 .

## 7. 모델 검사: 두 방문·다중 점유·비동기 액추에이터와 오래된 ACK

### 7.1 추상 모델과 제한

기존 일반 조사에서는 1회 방문, 1개 점유 플래그 및 원자적 설비 상태의 정상 모델을 검사했다. 이번에는 독립적으로 Python으로 다음 모델을 작성하고 실제 실행했다. 기존 코드의 단순 반복 또는 제품 전체의 정식 재현은 아니다.

- v는 방문 번호 0 또는 1, prev는 이전 방문에서 사용한 마지막 발행 ID, gen은 이번 방문의 허가 발행 수(0..2). 허가 ID k=2v+gen. 발행 시 gen 증가; 0은 토큰 없음. 예전 방문의 실제 발행 ID 및 같은 방문의 이전 발행 ID를 검사한다.
- f는 세 점유자 ID 0,1,2의 비트 마스크(0..7); 두 지게차 및 보행 작업자 등으로 해석 가능. last는 last_exit 결함 변형에서 한 번 퇴장했다는 잘못된 전체 비점유 표시.
- c는 종료 및 진입 차단 여부; p는 1=전개, 2=수납 명령 후 미확인/이동 중, 0=수납 완료. r은 1=구속, 2=해제 명령 후 미확인/이동 중, 0=해제 완료.
- rear는 별도 후면 작업자 존재, h는 감지된 건강상태(1/0), bad는 숨은 센서 또는 신호 오류 주입, req는 배차 요청, active는 현재 토큰 존재, seen은 운전자 수신 ID, ack는 확인 ID, out은 출차 완료 상태.
- 모두 이산·무차원. 물리 거리·하중·시간은 이 검사에 들어가지 않는다. 시작은 이미 전개·구속 완료이고 화물 검증은 성립한 것으로 둔다. 새 방문은 정상 정차·전개·구속 상태로 초기화한다. 실제 도크의 입차, 초기 구속, 판 전개, 화물 처리 및 정비 동역학을 검증한 것이 아니다.
- 정상 모델은 점유·후면 접근이 정확히 관측되며 rear_in은 판/구속 동작 중 불가능하다는 환경 가정 아래 작동한다. 무단 진입, 물리 파손·creep·출발 강제는 환경 위반 또는 별도 사고 모형으로 넣어야 한다. 숨은 센서·신호 오류는 변형에서 실제 사건으로 주입한다. 고장과 복구는 요약 사건이다.
- 허가 이후의 상태 변화는 원자적으로 기존 허가를 취소한다. 운전자에게 취소 사실이 전달되기 전에 물리 이동 엔진이 최신 controller 상태를 재검사할 수 있다는 가정이 있다. 실제 차량의 원격 차단 기술을 보증하지 않는다.
- ACK는 독립 전달 사건이며 미발행, 유실, 타임아웃, 다른 세대/방문 신호가 모두 입력 가능하다. 통신 버퍼 자체의 용량/임의 지연/순서와 재시작 후 저장 매체 장애는 직접 모델링하지 않았다.
- 방문당 두 발행으로 제한하는 것은 유한 검사 결정을 위한 임의의 경계다. 반복 유실로 발행 한도를 소진하면 정상 모델도 더 진행하지 못할 수 있다. 실제 재시도 정책·세대 래핑의 검증이 필요하다.

방법론: Beer 등(2001)의 공허성/증인 문제(https://research.ibm.com/publications/efficient-detection-of-vacuity-in-temporal-model-checking), Saltzer 등(1984)의 종단 확인 논점(https://doi.org/10.1145/357401.357402). 이 보고서의 BFS는 기존 일반 보고서와 마찬가지로 자체 실행이며 SPIN/TLC 인증 결과가 아니다.

### 7.2 실행 코드

아래는 실제 실행한 코드(표준 라이브러리만 사용). 의도적으로 취약하게 만든 모드는 시뮬레이터의 결함 검출 시험용이며 실제 제어 로직으로 사용하지 않는다.

~~~python
from collections import namedtuple, deque
S=namedtuple("S","v prev f last c p r rear h bad req gen active seen ack out")
E=("in0","in1","in2","out0","out1","out2","close","reopen","stow_cmd","stow_fb",
   "release_cmd","release_fb","rear_in","rear_out","fault","repair","hidden_fault","request",
   "cancel","issue","deliver","ack","drop_msg","drop_ack","timeout",
   "old_same","old_visit","depart","next_visit","wait")
def init(v=0,prev=0): return S(v,prev,0,0,0,1,1,0,1,0,0,0,0,0,0,0)
def step(s,e,m="normal"):
    def u(**kw): return s._replace(**kw)
    def revoke(**kw): return u(active=0,seen=0,ack=0,**kw)
    k=2*s.v+s.gen
    if s.out:
        return init(1,k) if e=="next_visit" and s.v==0 else s
    empty=(s.f==0 or (m=="blind" and s.bad) or (m=="last_exit" and s.last))
    if e in ("in0","in1","in2"):
        b=1<<int(e[-1])
        if not s.c and s.p==1 and s.r==1 and s.h and not s.rear: return u(f=s.f|b,last=0)
    if e in ("out0","out1","out2"):
        b=1<<int(e[-1])
        if s.f&b: return u(f=s.f&~b,last=int(m=="last_exit"))
    if e=="close" and s.h and empty and not s.rear: return u(c=1)
    if e=="reopen" and s.c and s.p==1 and s.r==1 and s.h and not s.rear: return revoke(c=0)
    if e=="stow_cmd" and s.c and s.p==1 and s.r==1 and s.h and empty and not s.rear: return u(p=2)
    if e=="stow_fb" and s.p==2 and s.h and not s.rear: return u(p=0)
    if e=="release_cmd" and s.c and s.r==1 and s.h and empty and not s.rear and (s.p==0 or (m=="command" and s.p==2)): return u(r=2)
    if e=="release_fb" and s.r==2 and s.h and not s.rear: return u(r=0)
    if e=="rear_in" and s.p!=2 and s.r!=2:
        return u(rear=1) if m=="cached" else revoke(rear=1)
    if e=="rear_out": return u(rear=0)
    if e=="fault": return revoke(h=0)
    if e=="repair" and not s.h and not s.f and not s.rear: return revoke(h=1,bad=0)
    if e=="hidden_fault" and m in ("blind","signal"): return u(bad=1)
    if e=="request": return u(req=1)
    if e=="cancel": return revoke(req=0)
    if e=="issue" and s.h and s.c and empty and not s.rear and not s.active and s.gen<2 and (s.p==0 and s.r==0 or m=="command" and s.p in (0,2) and s.r in (0,2)):
        return u(gen=s.gen+1,active=1,seen=0,ack=0)
    if e=="deliver" and s.active: return u(seen=k)
    if e=="ack" and s.active and s.seen==k: return u(ack=k)
    if e in ("drop_msg","timeout"): return revoke()
    if e=="drop_ack": return u(ack=0)
    if e=="old_same" and s.active and s.gen==2 and m=="stale": return u(ack=k-1)
    if e=="old_visit" and s.active and s.prev and m=="stale": return u(ack=s.prev)
    if e=="depart" and s.req:
        if m=="dispatch" or (m=="signal" and s.bad): return u(out=1)
        if s.h and s.active and s.seen==k and (s.ack==k or m=="no_ack" or (m=="stale" and s.ack!=0)):
            return u(out=1)
    return s

def check(m):
    q=deque([init()]); paths={init():()}; changes=dep=unsafe=bad_ack=inter=0
    first={}; depth=0; both=None
    while q:
        s=q.popleft(); path=paths[s]; depth=max(depth,len(path))
        if s.out and s.v==1 and both is None: both=path
        for e in E:
            t=step(s,e,m)
            changes+=t!=s
            if not s.out and t.out:
                dep+=1
                if not(s.c and s.p==0 and s.r==0 and s.f==0 and not s.rear and s.h):
                    unsafe+=1; first.setdefault("unsafe",path+(e,))
                if not(s.active and s.seen==2*s.v+s.gen and s.ack==2*s.v+s.gen):
                    bad_ack+=1; first.setdefault("bad_ack",path+(e,))
            if not s.out and not t.out and ((t.p!=1 and t.f!=0) or (t.r!=1 and t.p!=0) or (t.c and t.f!=0) or (t.active and t.rear)):
                inter+=1; first.setdefault("inter",path+(e,))
            if t not in paths:
                paths[t]=path+(e,);q.append(t)
    return (len(paths),len(paths)*len(E),changes,dep,unsafe,bad_ack,inter,depth,first,both)

for m in ("normal","last_exit","blind","command","cached","stale","no_ack","dispatch","signal"):
    res=check(m)
    print(m,res[:8],res[8], "two-visits",res[9] if m=="normal" else bool(res[9]))

def run(m,ev):
    s=init()
    for e in ev.split(): s=step(s,e,m)
    return s
pre="in0 in1 out0 out1 close stow_cmd stow_fb release_cmd release_fb request issue deliver"
for extra in ["depart","ack drop_ack depart","ack timeout depart","ack fault depart","ack rear_in depart","ack depart"]:
    s=run("normal",pre+" "+extra); print(extra,s.out)
second=pre+" ack depart next_visit close stow_cmd stow_fb release_cmd release_fb request issue deliver old_visit depart"
for m in ("normal","stale"): print("old_visit",m,run(m,second))
~~~

검사 알고리즘은 각 도달 상태에서 30개 사건을 모두 적용하고 이전과 같은 상태는 재확장하지 않는다. 가드 실패는 자기 루프다.

$$R_0=\{s_0\},\quad R_{n+1}=R_n\cup\{step(s,e):s\in R_n,e\in E\}.$$

$$N_{\mathrm{unsafe}}=\sum_{s\in R}\sum_{e\in E}{\bf1}_{\neg out(s)\land out(step(s,e))\land\neg Safe_{\mathrm{oracle}}(s)}.$$

R은 큐가 비어 고정점이 된 도달 상태 집합, E는 사건 알파벳, 카운트 단위는 상태-사건 전이 수. Safe_oracle은 실제 점유 및 실제 피드백 상태를 바탕으로 한 독립 판정이다. 따라서 정상 변형의 출차 가드가 허가를 신뢰하는 구조에서도 중간 전이 버그로 위험 출차가 나오는지 검사할 수 있다. 검사에는 미래 행동이 상태에 의해 결정된다는 가정이 있다. 허용되는 모든 유한 사건 순서를 상태 동치로 축약하여 검사한 것이며 길이 25만 검사한 것이 아니다. 모델에 없는 사건을 검증했다는 의미는 아니다.

### 7.3 실제 결과

| 변형 | 도달 상태 | 상태-사건 검사 | 변화 전이 | 출차 전이 | 위험 출차 | ACK/허가 위반 | 중간 불변식 위반 전이 | 최대 최단 깊이 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 378 | 11,340 | 1,514 | 6 | 0 | 0 | 0 | 25 |
| last_exit | 1,848 | 55,440 | 8,326 | 48 | 36 | 0 | 31,824 | 29 |
| blind | 2,058 | 61,740 | 9,942 | 54 | 42 | 0 | 37,218 | 29 |
| command | 600 | 18,000 | 2,576 | 24 | 18 | 0 | 4,206 | 23 |
| cached | 420 | 12,600 | 1,756 | 12 | 6 | 0 | 930 | 26 |
| stale | 413 | 12,390 | 1,790 | 13 | 0 | 7 | 0 | 25 |
| no_ack | 384 | 11,520 | 1,522 | 12 | 0 | 6 | 0 | 24 |
| dispatch | 744 | 22,320 | 2,318 | 248 | 212 | 240 | 0 | 23 |
| signal | 1,248 | 37,440 | 4,832 | 256 | 212 | 240 | 0 | 25 |

도달 상태 수와 변화 전이 수에는 두 방문 및 정지 상태가 포함된다. 중간 불변식 위반 전이는 출차 전 상태에서 다른 비출차 상태로 이어지는 검사 중 위험 상태에 해당하는 전이로, 위반 상태의 자기 루프도 포함하므로 중복 전이가 많다. 깊이는 각 상태의 최단 도달 사건 수 중 최대값이다. 표의 값은 실제 실행 결과이고 출차 전이 수 분모에서 실제 확률을 추정할 수 없다. 상태 분포 및 행동 빈도에 대한 가중치가 없기 때문이다. 예컨대 36/48을 실제 사고율 75%로 읽으면 잘못이다.

변형의 정의:
- last_exit: 점유 중인 한 사람이 철수하면 전체 비점유로 오인한다. 기존 단일 점유 플래그의 다중 작업자 확장 실수를 모델링.
- blind: hidden_fault 뒤 실제 점유가 있어도 비점유로 읽는다. 무검출 고장 한 유형의 극단적 추상화.
- command: 판 또는 구속의 완료 대신 명령 처리 중 상태를 허용한다.
- cached: 허가 발행 뒤 후면 접근이 발생해도 토큰을 취소하지 않는다.
- stale: 다른 세대·다른 방문의 ACK도 유효한 것으로 받아들인다.
- no_ack: 현재 메시지 수신은 요구하지만 ACK를 확인하지 않는다.
- dispatch: 배차 요청만으로 이동할 수 있다는 잘못된 설계.
- signal: 숨은 허위 출차 신호를 배차 요청과 함께 승인으로 잘못 사용한다. 실제 PLC 신호 회로를 복제한 모델이 아니다.

이 결함들을 현장에 구현하라는 뜻은 아니다. 회귀시험 검출 성능 확인용이다.

### 7.4 실제 최단 반례와 누락 확인 시험

| 시험 | 최단 반례 또는 대표 경로 | 결과 |
|---|---|---|
| last_exit | in0,in1,out0,close | 점유자 1이 남아 있는데 종료; 이후 잘못된 수납·해제·허가를 거쳐 위험 출차 검출 |
| blind | in0,hidden_fault,close | 실제 점유에도 종료 가능; 후속 출차 위험 검출 |
| command | close,stow_cmd,release_cmd | 판 수납 미확인 상태에서 구속 해제 명령; 피드백 없는 허가 뒤 출차 가능 |
| cached | close,stow_cmd,stow_fb,release_cmd,release_fb,issue,rear_in | 후면 작업자 존재와 유효 허가가 공존; 이어서 수신·ACK·출차 시 위험 |
| stale | close,stow_cmd,stow_fb,release_cmd,release_fb,request,issue,drop_msg,issue,deliver,old_same,depart | 구세대 ACK 수락; 이 추상 모델에서는 물리 안전 위반은 아님 |
| no_ack | close,stow_cmd,stow_fb,release_cmd,release_fb,request,issue,deliver,depart | ACK 누락 프로토콜 위반, 물리 조건은 만족 |
| dispatch | request,depart | 판 전개·구속 상태에서도 출차, 독립 오라클 실패 |
| signal | hidden_fault,request,depart | 허위 신호를 물리 허가로 취급하여 위험 출차 |

정상 모델의 대표 하역 경로는 in0,in1,out0,out1,close,stow_cmd,stow_fb,release_cmd,release_fb,request,issue,deliver까지 진행한 상태에서 다음 후속 이벤트를 별도 실행했다.

| 후속 사건 | 정상 out |
|---|---:|
| depart (ACK 없음) | 0 |
| ack,drop_ack,depart | 0 |
| ack,timeout,depart | 0 |
| ack,fault,depart | 0 |
| ack,rear_in,depart | 0 |
| ack,depart | 1 |

위 정상 경로 이후 next_visit,close,stow_cmd,stow_fb,release_cmd,release_fb,request,issue,deliver,old_visit,depart의 실제 실행 결과: normal은 v=1, prev=1, 현재 seen=3, ack=0, out=0; stale 변형은 seen=3, ack=1, out=1. 이는 이전 방문에서 실제 발행한 허가를 다음 방문에서 재사용하는 오류를 검출한다. 양쪽 방문의 정상 성공 경로도 BFS에서 확인했다. 각 방문 close,stow_cmd,stow_fb,release_cmd,release_fb,request,issue,deliver,ack,depart를 수행하고 그 사이 next_visit을 수행하는 총 21개 사건의 경로다. 실제 두 점유자 출입을 포함한 단일 방문 정상 경로 역시 위 시험에서 성공했다.

### 7.5 무엇을 입증하지 못했는가

1. 정상 0은 신뢰 가능한 실제 점유 관측, 구속과 판의 물리 안정, 유효 토큰 취소 및 재검사가 원자적으로 가능하다는 조건부 결론이다. hidden_fault 입력은 정상 모델에서는 자기 루프다. 즉 감지되지 않은 하드웨어 고장 자체가 발생해도 안전하다는 증명이 아니라 그러한 실패의 존재를 변형으로 반증한 것이다.
2. 3개 점유자 ID 집합은 다수 사람의 위치 추적 전체를 모델링하지 않는다. 동일 ID 재사용, 센서 사각지대, 출입권 위조, 후면 복수 작업자·판 이동 중 무단 진입은 미검증.
3. 두 방문과 최대 두 세대에서 오래된 ACK를 검사했다. 무한 방문, 세대 래핑, 실제 메시지 큐/재부팅/네트워크 분할 및 여러 도크의 공유 트랙터 경쟁까지 증명하지 않았다.
4. release/stow의 명령과 완료를 분리했으나 실제 물리 actuator dynamics, 피드백 자체의 허위 상태, fail-open, 구조 파손, 외력에 따른 creep, 구속부 에너지 방출은 별도 고장/물리 모델 필요.
5. 실제 게임의 출차 코드·안전 PLC·장비·통신을 확인하거나 통합 실행하지 않았다. §4의 모든 설계 불변식이 코드에 들어간 것은 아니다. 실제 하역 중 화물 중량·안정성과 초기 구속, 입차/후진/결합 변경, 출차 후 문·보행 위험까지 포함한 전체 안전성 미검증.
6. 프로그램에 계속 wait를 입력하면 출차하지 않을 수 있다. 두 세대 발행을 소진한 뒤의 복구 경로도 보장하지 않는다. 전체 SCC·공정성 진행성 검사 미실시. 정상 성공 경로를 확인했으나 deadlock 자유를 입증하지 않는다.
7. ACK는 한 명의 운전자 응용 확인으로 축약했다. 허가를 받기 위한 현장 승인과 운전자 의미 이해가 동일하지 않다. 디지털 ACK를 실제 안전 교육이나 물리 제약 대신 사용할 수 없다.
8. 도크 사고 논문 및 사고 기록에 근거한 독립 재현 실험과 실제 구속/등화/센서 정확도·안전성 비교는 not found. 우리 자체 실행은 문헌 실측의 대체가 아니다.

## 8. 추가 시험 라이브러리: 부정 결과가 있어도 은폐하지 않기

[제안] 시험 계약을 정상 모델, 단일 변형, 복합 실패, 환경 물리 사건으로 나눈다. 사건 원인과 결과를 구별하고 위험 출차 가능성이 한 번이라도 있으면 해당 정상 정책을 실패로 판정한다. 실제 사고가 모델에 들어갈 때에는 안전한 정상 승인과 비정상 이동/고장을 구별한다.

| 시험 ID | 결함 가설/합격 조건 | 근거 |
|---|---|---|
| C01 | 정상 구속장치 및 신호가 있어도 사용하지 않는 운영. 도크 동작 가드에서 차단; 통제 밖 강제 이동은 사고 로그 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=132816.015 |
| C02 | 외부 녹색등 불량·오해, 구속 해제됐어도 후면 사람 잔류. ACK/표시등과 별도 실제 위험구역 검사 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=144527.015 |
| C03 | 서류 전달 이후 추가 작업/재진입 요구. 세대 갱신·재구속·출차 취소 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=115441.015 |
| C04 | 구속 고착 및 복구 정비. 트레일러 이동·입차·후진·판 동작 차단 및 작업자 격리. 별도 정비 모드 필요 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=200822724 ; https://www.osha.gov/ords/imis/establishment.inspection_detail?id=1320598.015 |
| C05 | 차량 정지 중에도 도크판 스윕 구역에 사람 있음. 판 구동 금지 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=118013.015 |
| C06 | 고임 적용 중 얼음·경사·크리프·부적합 지지. 물리 실패가 알려지면 작업 중지; 외생 이동을 위험사건으로 기록 | https://www.canada.ca/en/occupational-health-and-safety-tribunal-canada/programs/decisions/archived/2005/ohstc-2005-047.html ; https://www.hse.gov.uk/workplacetransport/sitebased.htm |
| C07 | 세 사람 중 한 명만 퇴장, 신호는 이미 종료. 실제 전체 점유 검사 | §7 last_exit 직접 실행; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=144527.015 |
| C08 | 판/구속 명령 수신과 피드백 유실 순열, 동시 fault. 완료 신호 전 안전 허가 불가 | §7 command 직접 실행; https://www.osha.gov/enforcement/directives/std-01-11-007 |
| C09 | ACK 누락·유실·이전 세대·이전 방문. 실제 현재 허가 외 출차 금지 | §7 직접 실행; https://doi.org/10.1145/357401.357402 |
| C10 | 정상 두 방문 진행, 두 지게차 실제 출입. 공허한 안전성을 배제 | §7 직접 실행; https://research.ibm.com/publications/efficient-detection-of-vacuity-in-temporal-model-checking |
| C11 | 트랙터 교체, 다른 도크 동시 처리, 같은 tick 재시작/late ACK, 만료 세대 래핑 | 설계만; https://doi.org/10.1145/357401.357402 |
| C12 | 중간 화물 편하중 및 트레일러 분리 지지 실패 | §5 가상 정역학 사례; https://pharesst.irsst.qc.ca/rapports-scientifique/579/ |

제품 CI에서는 현재 reducer·이벤트 스케줄러·물리 엔진의 실제 전이를 추출하고 본 보고서의 모델과 trace refinement/대응 관계를 점검한다. 정상 동작 테스트의 하나의 로그뿐 아니라 실패 경합의 여러 순서를 보존한다. tick 내부 고정 정렬이 실패 사례를 없애면 그것을 실제 시스템이 안전하다는 증거로 쓰지 않는다. 정비 상태에서의 도크 접근 거부와 판 자체 위험에 대한 검사는 §7에서 완성되지 않았으므로 후속 필수 항목으로 표시한다.

## 9. 조사에서 찾지 못한 근거와 채택 유보

| 요청 항목 | 판정 |
|---|---|
| 사고율 감소를 입증한 구속/신호/ACK의 무작위 또는 잘 통제된 비교시험과 동일 조건 재현 | not found |
| 도크 전용 ACK 프로토콜의 독립 공개 실패 재현 연구 | not found |
| 직접 논문 원문의 부록별 정량 값·원시 자료·장치별 계수 | not found (IRSST R-381/RA 계열의 서지 및 프로젝트 목록까지 확인) |
| 고임·브레이크·후면 구속 등의 공통 원인 고장 분포·안전 센서 진단률·반응 시간 | not found |
| 물리 plate gap / lip overlap / 지지·구속 한계의 보편적 수치 | not found |
| 운전자별 규칙 이해도 및 의도치 않은 우회/비사용 빈도 | not found |
| 공개 사고의 전체 제어/메시지 타임라인, 원시 PLC 로그 | not found |
| 실제 BMW·Škoda·Toyota·Hyundai의 현장 운영·관할별 구체 규칙/정비 복구 절차 및 적합성 | not found |
| 실제 제품의 모든 다중 도크·트랙터·화물·정류장 모델검사 | 미수행; §7은 두 방문 제한 추상 모델 |
| 사고/지연비용 효과가 음/0/양인지에 대한 프로젝트 실측 | not found |

검색에서 발견된 반대 사례는 보호 수단이 무의미하다는 주장을 지지하지 않는다. 오히려 실제 보호 능력과 운영 행태가 빠진 모델의 보편 안전 주장을 기각해야 함을 보여준다. 정량 재현 실패와 단일 현장의 반복된 운영 실패는 다른 증거 유형이다.

## 10. 최종 추천–출처 매핑: 이 관점이 우리 경우에 바꾸는 것

| ID | 이 관점이 우리 사례에 바꾸는 것 | 판정 / 출처(전체 URL) |
|---|---|---|
| X030-C01 | 장치의 설치·정상 상태·사용·실제 구속을 다른 변수로 분리 | 채택: https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=132816.015 ; https://pubmed.ncbi.nlm.nih.gov/17300805/ |
| X030-C02 | 안전 절차 전달 여부와 운전자/작업자별 지식, 잘못 선택한 트레일러를 시험 | 채택: https://www.canada.ca/en/occupational-health-and-safety-tribunal-canada/programs/decisions/archived/2005/ohstc-2005-047.html |
| X030-C03 | 지게차 수만이 아닌 사람·장비별 점유와 후면 구역, 재진입·세대 취소 | 채택: https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=144527.015 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=115441.015 ; 자체 §7 |
| X030-C04 | 판/구속 명령과 물리 피드백, 정비 및 입차·후진을 별도 상태로 | 채택, 실제 정비·구동 검증 대기: https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=118013.015 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=200822724 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147 |
| X030-C05 | 미끄러짐·전도·구조 강도·환경·공통 원인 고장을 논리 구속과 구분 | 채택, 계수 보정 보류: https://www.hse.gov.uk/workplacetransport/sitebased.htm ; https://pharesst.irsst.qc.ca/rapports-scientifique/581/ ; https://pharesst.irsst.qc.ca/rapports-scientifique/580/ |
| X030-C06 | 수신 ACK와 물리 안전 증거 분리, 현재 토큰 및 실제 이동 원자 재검사 | 채택, ACK 추가의 실측 사고율 감소 not found: https://doi.org/10.1145/357401.357402 ; 자체 §7 |
| X030-C07 | 모든 짧은 사건열을 탐색하고 결함 주입 및 정상 성공 증인도 CI에서 요구 | 제한적 추상 검사 통과, 제품 통합 대기: https://research.ibm.com/publications/efficient-detection-of-vacuity-in-temporal-model-checking ; 자체 §7 |
| X030-C08 | 정류장마다 뿐 아니라 개별 하역 시점의 적재·지지·결합을 재평가 | 채택: https://pharesst.irsst.qc.ca/rapports-scientifique/579/ ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=166926.015 |
| X030-C09 | 지연의 중첩·검열·트랙터와 트레일러 시간 귀속을 분리, 분모 없는 위험률 금지 | 채택: https://www1.oig.dot.gov/library-item/36237 ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=132816.015 |
| X030-C10 | 관할법과 설계 가정을 구분; 장치 손상 시 실제 사용중지, 안전 없는 복구 금지 | 채택: https://www.osha.gov/enforcement/directives/std-01-11-007 ; https://laws-lois.justice.gc.ca/eng/regulations/SOR-86-304/section-14.37.html?wbdisable=true |
