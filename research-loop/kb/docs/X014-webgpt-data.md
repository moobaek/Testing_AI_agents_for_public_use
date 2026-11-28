---
id: X014-webgpt-data
question_id: X014
domain: dispatch-loading
source: webgpt-data
title: 배차 계획 변경 비용과 동결 구간
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #14 — 계획을 자주 바꾸는 숨은 비용과 공급 약속의 불안정성이 다음 배차의 품질을 낮추는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X014 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X014 연구보고서 — 항공 복구의 반복 계획 변경 문제를 공개 증거로 검증하는 방법

- 조사일: 2026-11-28
- 조사 범위: 공개 데이터, 문제 인스턴스, 실행 가능한 소프트웨어, 평가기, 재현 패키지, 대회, 그리고 그 증거의 한계.
- 기존 일반 조사서(먼저 GitHub에서 master의 원문을 읽음): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md
- 원 질문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/prompts/X014.md
- 내부 조건: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md
- 일반 채팅에서 웹 검색으로 조사하였다. Deep Research 미사용. 공개 웹 문서·논문 초록·저장소 안내·데이터 기탁 메타데이터의 확인과 실제 파일 다운로드 및 실행 검증을 구분한다. 이 보고서를 작성하면서 외부 프로그램이나 TAKT 엔진을 실제로 실행한 것은 아니다.

## 0. 결론 — 무엇을 가져와야 하는가

**항공 복구 알고리즘을 그대로 이식하는 것보다, 공개 원계획·교란·가능성 검증기·결과 평가기를 분리하는 재현 구조를 먼저 도입하는 것이 유망하다.** 다만 공개 벤치마크가 원래 일정 대비 최종 복구 비용을 측정한다고 해서 반복 공지 변경을 측정한 것은 아니다. 반복 변경의 저감 효과는 별도 시간순 사건 로그와 공지 버전으로 검증해야 한다.

일반 조사서에 이미 정리된 ROADEF 2009, Delft의 항공기 복구 자료, INFORMS JoC 코드 및 항공 운항 정시성 자료를 반복 정리하지 않고 다음 증거를 추가하거나 깊게 검토한다.

| 증거의 층 | 우선 자료 | 검증 가능한 주장 | 검증하지 못하는 주장 |
|---|---|---|---|
| 항공 교란 입력 | Huang의 공개 교란 시나리오 | 동일 원계획에 대한 교란별 복구 가능성 | 실제 공지 변경 빈도 |
| 항공 복구 대회 | 샤먼항공·알리바바 Tianchi | 기재·항공편·여객 연결에 대한 복구 비교 | 29대 트럭의 비용·OTIF |
| 항공 현장 근거 | Shan 등의 항공사 과거 조치 기록 논문 | 실제 복구 조치와 의사결정 방식의 비교 | 비공개 원자료의 완전 독립 재현 |
| 제조 물류 실행 환경 | Huawei/ICAPS DPDP | 동적 주문, 공장 도크, 적재 순서, 실행 중 약속의 보호 | 트랙터·트레일러 독립 결합, 생산 BOM |
| 공개 평가 결함 사례 | Horváth & Kis의 재현 연구 | 도크 제약 변경에 따른 벤치마크 왜곡 | 모든 구현의 성능 순위에 대한 보편 결론 |
| 온라인 실험 계약 | EURO meets NeurIPS VRP | 시간순 수요 공개, 동일 환경·시드 비교 | 고정 29대 생산 공급망 |
| 정차별 물리 | Çalık 등의 다정차 적재 데이터 | 하차 순서와 축하중 재검사 | 결합차량 전 운행의 동역학·법규 |
| 분리형 자원 | VeRoLog swap-body; Hasse & Irnich | 차체 분리 및 적재량의 별도 모델링을 위한 자료 후보 | TAKT와 완전히 일치하는 트랙터/트레일러/화물 상태 |
| 생산 배정 | Reijnen 등의 Job Shop 환경 | 설비 자원·선후행·동적 주문 배정 | 공장간 부품망 장부 및 공지 변경 |

출처: https://data.mendeley.com/datasets/g5d94jsbdh/1 ; https://tianchi.aliyun.com/competition/entrance/231609 ; https://doi.org/10.1016/j.rtbm.2020.100501 ; https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://doi.org/10.1007/s12293-025-00462-6 ; https://proceedings.mlr.press/v220/kool23a.html ; https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://www.euro-online.org/websites/verolog/verolog-solver-challenge-2014/ ; https://github.com/carolinhasse/VRPSDPTW-LDC ; https://doi.org/10.1007/s10472-026-10007-3 .

판정: **실험 후보, 채택 보류.** 항공에서 보고한 지연 감소나 계산시간 단축을 우리 판의 안정성 효과라고 해석할 수 없다. 실제 29대의 3팔 비교 결과, 최적 동결 시간, 최적 변경 벌점, 모든 실물 제약을 포함한 공개 원자료는 not found.

### 0.1 근거 판정 규칙

- [확립/정의] 명시된 문제 정의, 수학적 포함관계, 데이터 기탁의 명시적 라이선스, 공식 평가기 계약. 논문이 특정 시험에서 보고한 결과는 그 시험 범위에서 확인된 보고 결과이다.
- [관행/방법] 연구 및 공개 소프트웨어에서 실제 사용되는 접근. 업계 전체의 보급률을 뜻하지 않는다.
- [논쟁/제약] 제약을 달리한 결과의 비교, 한 도메인에서 다른 도메인으로의 이전, 자료의 대표성, 실험의 외적 타당성.
- [제안/가정] 아래 자체 스키마·수식·합성 사례·실험 계약. 문헌에서 직접 측정한 수치와 구별한다.
- not found: 이번 검색과 접근 가능한 자료에서 찾거나 확인하지 못했음. 존재하지 않는다는 의미가 아니며, 공개 메타데이터가 있는 경우와 실제 데이터 바이트를 열어 검증한 경우도 구별한다.

라이선스는 다운로드가 가능하다는 사실과 다르다. CC BY 4.0과 CC BY-NC 4.0은 다른 이용조건이고, 코드의 MIT 표시를 원래 회사 데이터의 모든 권리에 자동 확대하지 않는다. 공식 설명: https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc/4.0/ ; https://opensource.org/license/mit .

## 1. 기존 조사와의 중복 제거 및 세 시드 검증

기존 원문은 S1–S11 문헌과 D1–D8 자료를 이미 검토했다. 이번에는 그 결과를 원래 맥락에서 재사용하며, 새 증거에 집중한다. 특히 아래 기존 자료의 공개 링크는 여전히 유용하나, 동일 사례를 새로운 독립 증거로 중복 집계하지 않는다.

| 기존 증거 | 재사용 목적 | 기존 원자료/공식 출처 |
|---|---|---|
| ROADEF/Amadeus Challenge 2009 | 기준 일정, 복구 교란, 종료 자원 위치, 독립 해 검증기 | https://roadef.org/challenge/2009/en/instances.php ; https://roadef.org/challenge/2009/en/verif.php ; https://roadef.org/challenge/2009/en/resultats.php |
| Hassan, Santos, Vink (2020), 4TU.ResearchData | 교란 입력 묶음 | https://doi.org/10.4121/UUID:3F38F494-E9A5-447F-AF2C-500544999294 ; https://research.tudelft.nl/en/datasets/aircraft-disruption-management-case-studies/ |
| Santos, Hassan (2019), 4TU.ResearchData | 방법별 결과 및 KPI 묶음 | https://doi.org/10.4121/UUID:AEC54216-EF2F-4F08-978D-29A9CB3C3C46 |
| Huang, Jiang, Luo, Zheng, Pardalos, INFORMS Journal on Computing 코드 스냅샷 | 열 생성/복사 시간-공간 네트워크와 결과 비교 | https://github.com/INFORMSJoC/2025.1669 ; https://doi.org/10.1287/ijoc.2025.1669 |
| U.S. DOT BTS | 운항 지연의 역사적 분포 | https://transtats.bts.gov/DL_SelectFields.aspx?QO_fu146_anzr=&gnoyr_VQ=FGJ |

위 자료의 상세 인스턴스 수, 코드 실행 안내, 원 논문 결과는 기존 일반 조사서에 있다. 이 보고서에서 기존 자료의 라이선스 원문·ZIP 바이트·실행 결과를 새로 독립 확인한 것은 아니다. 해당 항목 not found. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md .

### 1.1 요청된 세 시드의 공개 재현 가능성

| 서지 및 검증 범위 | 이미 보고된 결과 중 재현상 중요한 것 | 공개 입력/코드/라이선스·규모 | 출처 |
|---|---|---|---|
| Jan Evler, Ehsan Asadi, Henning Preis, Hartmut Fricke (2021), Airline ground operations: Optimal schedule recovery with uncertain arrival times, Journal of Air Transport Management 92, 102021 | FRA의 20대 동시 턴어라운드 사례. 최초 반복의 최빈 결정과 사후 결정 비교 215개 중 1개 차이라는 기존 조사 결과. 이것은 개정 이벤트 비율이 아니다. ETA 갱신과 고정 결정을 함께 시험할 동기 | 공개 원시 ETA 시계열, 사건별 공지 이력, 실행 코드, 라이선스 및 원시 파일 크기 not found | https://www.sciencedirect.com/science/article/pii/S0969699721000041 ; https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://www.researchgate.net/publication/349198582_Airline_ground_operations_Optimal_schedule_recovery_with_uncertain_arrival_times |
| Felipe Delgado, Cristóbal Sirhan, Mathias Katscher, Homero Larrain (2020), Recovering from demand disruptions on an air cargo network, Journal of Air Transport Management 85, 101799 | 기존 조사에서 최초 24계획×4교란=96사례, 주문 최대 30·공항 8, 화물만 다시 경로 설정하는 기준 대비 약 10% 복구비 절감. 이미 투입된 승무원·기재·경로의 변경 가능 범위가 다른 정책 | 동일 96개 입력, 원시 표, 해, 라이선스 및 코드 not found. 10%는 동결만의 인과효과가 아님 | https://www.sciencedirect.com/science/article/pii/S0969699719302479 ; https://doi.org/10.1016/j.jairtraman.2020.101799 ; https://www.ing.uc.cl/publicaciones/recovering-from-demand-disruptions-on-an-air-cargo-network/ |
| Luis Cadarso, Vikrant Vaze (온라인 2022, 권호 2023), Passenger-Centric Integrated Airline Schedule and Aircraft Recovery, Transportation Science 57(3), 813–837 | 두 유럽 항공사의 인스턴스에 대해 통합 복구와 고객 반응 불확실성의 강건성 보고. 일정 편차 벌점은 최적화 가속 접근으로도 제시됨 | 최종판 수치표, 정확한 계수, 공개 원시 인스턴스 및 코드, 라이선스 not found. 출판사 PDF URL의 공개 본문 접근 제한을 원문의 부재로 해석하지 않음 | https://pubsonline.informs.org/doi/pdf/10.1287/trsc.2022.1174 ; https://doi.org/10.1287/trsc.2022.1174 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3814705 |

이 세 시드에 대한 상세 논의는 기존 일반 조사서의 4.1–4.3을 따른다. 이번 보고서는 시드의 공개 재현 패키지를 독립적으로 발견하지 못했다는 음성 결과를 보존한다. 출판사 초록/서지와 접근 가능한 저자 자료를 대조했으나 접근 불가능한 최종 원문을 읽었다고 주장하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md .

## 2. 항공 복구: 새 공개 증거의 인벤토리

### 2.1 A1 — Airline Schedule Disruption Scenarios

**Zhouchun Huang (2021), Airline Schedule Disruption Scenarios, Mendeley Data, V1, 2021-09-06.** DOI: https://doi.org/10.17632/g5d94jsbdh.1 ; 공식 기탁: https://data.mendeley.com/datasets/g5d94jsbdh/1 .

| 항목 | 확인 |
|---|---|
| 취득 | 기탁 페이지의 Download All, 버전 1 DOI를 기록. 개별 파일 목록 및 실제 다운로드는 이번에 확인하지 못함 |
| 권리 | CC BY 4.0으로 명시. 코드 라이선스는 별도 not found |
| 출처 | 항공사의 실제 운항 데이터에 기반한다고 기탁자가 설명 |
| 규모 | 공항 폐쇄, 항공기 정비로 운항 불가(AOG), 항공편 지연, 흐름 제어의 네 교란 유형; 소·중·대 규모에 각 9개씩이라는 설명을 합하면 36개 시나리오로 계산된다. 실제 파일 수·정확한 항공편/기재 수·압축 크기는 not found |
| 정답/코드 | 원시 해, 독립 검증기, 스크립트의 공개 여부 not found |
| 결함 | 공개 메타데이터에서 확인되는 구체적 데이터 오류 not found; 비식별화 방식 및 누락률 not found |
| 검증 대상 | 교란 종류 및 크기가 다른 동일 복구 알고리즘의 가능성·계산량·복구 비용 민감도 |
| 검증 불가 | 공지가 반복 변경된 시각, 현장 수신자, ETA 예측 버전, 트럭 운전시간, 생산 물질 흐름 |

근거: https://data.mendeley.com/datasets/g5d94jsbdh/1 ; https://creativecommons.org/licenses/by/4.0/ .

관련 연구: Zhouchun Huang, Xiaodong Luo, Xianfei Jin, Sureshan Karichery (2022), European Journal of Operational Research 301(1), 334–348. 시간-공간 네트워크의 후보 시간 복사와 비용에 따른 점진적 생성·필터링을 다루는 논문. 실운항 자료를 사용하는 연구로, 개별 복구 시점에 후보를 제한하는 방법의 근거가 된다. 이 기탁본이 해당 논문의 모든 표를 정확히 재실행하는 버전인지는 not found; 논문별 전체 성능 표와 실행 환경은 이번에 확보하지 못했다. 출처: https://doi.org/10.1016/j.ejor.2021.10.055 ; https://www.sciencedirect.com/science/article/abs/pii/S0377221721009048 .

[제안] A1의 변환기는 원본 ID를 바꾸지 말고 disruption_id, type, affected_resource, effective_time과 observed_time을 분리한다. 원본에 observed_time이 없다면 원시 교란을 조기/정시/지연 인지하는 세 가지 별도 합성 trace를 만들어 provenance를 synthetic으로 적는다. 원본 파일을 편집해 미래 사실을 알고 있는 계획을 온라인 성능이라고 주장하지 않는다. 원래 데이터의 크기 등급별 전역 복구와 국소 복구의 간격을 측정하되, 이 간격을 X014의 공지 안정성으로 대체하지 않는다.

### 2.2 A2 — 샤먼항공·알리바바 Tianchi 항공 복구 경진대회

샤먼항공과 알리바바 클라우드의 2017년 스마트 항공 AI 대회는 ROADEF와 별도의 항공 복구 벤치마크 후보이다. 공식 대회/문제: https://tianchi.aliyun.com/competition/entrance/231609 ; https://tianchi.aliyun.com/competition/entrance/231609/information?from=oldUrl ; 데이터 링크: https://tianchi.aliyun.com/dataset/dataDetail?dataId=1078 .

| 항목 | 확인 |
|---|---|
| 취득 | 대회 페이지 및 데이터 ID 1078. 자료 다운로드 링크가 명시되어 있지만 이번 접근에서 실제 데이터 파일을 회수하지 못함. 계정 등록/접근 자격의 현행 조건 not found |
| 권리 | 데이터·평가기·제출 코드의 공개 재배포 라이선스 not found. 공용 웹 열람을 오픈소스 라이선스로 간주하지 않음 |
| 규모 | 공식 발표의 참가 규모 1,644팀. 정확한 원시 데이터 파일 수·항공편 수·기재 수·바이트 not found |
| 문제 | 교란에 대해 기재 및 항공기 유형 교체, 시간 수정, 빈 기재 이동 및 여객 연결 등의 복구를 고려하는 문제 명세 |
| 평가 | 공식 발표의 최상위 점수 581730.928. 절대 점수이며, 비용 절감률이나 OTIF가 아님. 완전한 점수식의 재구현 검증과 세부 항의 단위는 not found |
| 결함 | 공개 판정기의 원본 소스·버전별 문제점·정확한 재현 실행 not found |
| 가능한 검증 | 복구 규칙/자원 교체가 연결 의무에 영향을 주는 구조, 운영상 허용된 조치의 범위 |
| 불가능한 검증 | 미착수 공지의 반복 변경 이벤트와 수신자의 준비 비용, 실물 적재와 축하중, 폐쇄 루프의 공장 정지 비용 |

대회 공식 결과: https://tianchi.aliyun.com/forum/post/2599 ; 공식 문제: https://tianchi.aliyun.com/competition/entrance/231609/information?from=oldUrl .

[제안] A2는 접근권과 파일 버전 확인 후에만 데이터 라이브러리로 승격한다. 당장은 대회 문제의 자원 교체 및 여객 연결 개념을 이용한 자체 소형 정답 사례에 한정한다. 항공편 취소가 허용된다고 하여 우리 외부 수요를 삭제하는 규칙을 가져오지 않는다.

### 2.3 A3 — 실제 항공 복구 조치 기록: 공개 패키지가 없는 사례도 기록해야 한다

Pei Shan, Yuehuan He, Zheng Fan, Boyu Zhang (2021), Research in Transportation Business & Management 38, 100501. 출판사: https://doi.org/10.1016/j.rtbm.2020.100501 ; https://www.sciencedirect.com/science/article/pii/S2210539519303864 ; 저자 페이지: https://www.heyuehuan.com/publication/irregular-flight-recovery/ .

이 연구는 과거 복구 조치 306건(2017–2018년)을 사용한 경험적 근거를 제공한다. 논문에서 날짜·운항편·기재·조치·결과·원인 및 스케줄에 관련된 기록을 이용한다. 저자들이 비교한 기재 대체의 77%, 기재 교환의 87%가 제안된 점수 논리와 일치하는 것으로 보고되지만, 각 하위 집단의 정확한 건수와 가중 방식은 이번 자료에서 not found이다. 따라서 306을 각 비율의 분모로 사용하면 안 된다.

| 보고 결과 | 올바른 분모·해석 | X014의 용도 |
|---|---|---|
| 과거 조치 306건 | 2017–2018년의 기록 건수, 전체 항공 운항편 수 아님 | 실제 조치 유형을 로그에 분리하는 근거 |
| 77%, 87% | 대체와 교환 각각에 대해 논문이 보고한 일치율; 하위 분모 not found | 사람의 선택을 그대로 최적해로 보지 않기 |
| 하루 92편, 두 종류의 계산으로 184개 반복/검사 | 연구의 사례 및 계산 범위. 저자가 실시간(<1초) 처리 가능하다고 보고한 문맥이며 TAKT 1회 결정 시간 보장 아님 | 빠른 후보 필터의 후보 기준 |
| 역사적 사례 7건 중 6건 일치, 1건 개선 가능 | 선택된 사례 7건; 전체 306건에 일반화 금지 | 개별 역사 재현 시 사람의 실제 선택과 비교 |

출처: https://doi.org/10.1016/j.rtbm.2020.100501 ; https://www.sciencedirect.com/science/article/pii/S2210539519303864 ; https://www.heyuehuan.com/publication/irregular-flight-recovery/ .

취득 가능한 것은 논문과 저자 소개이다. 실제 306건 기록 파일, 재현 코드·권리, 파일 크기, 수정 전후 발표 시각·수신자, 변경 횟수, 결측 패턴, 원시 데이터의 오류는 not found. 이 자료는 A1과 같은 다운로드 가능한 데이터가 아니므로 별도 evidence_class=reported_only로 저장한다. 연구의 하루 계획 범위와 실제 사람의 복구 조치 비교는 연속 다일 회복 및 공개 계획의 반복 변경 감소를 입증하지 않는다.

### 2.4 A4 — 기존 공개 항공 코드의 재현 감사

기존 조사서에서 발견한 코드에 대해 필요한 것은 새로운 알고리즘 소개가 아니라 독립 평가의 범위를 정하는 일이다.

| 코드 | 취득·권리 | 규모·실행성 | 알려진 한계 |
|---|---|---|---|
| INFORMSJoC/2025.1669, Huang 등, Solving aircraft recovery with copy and column generation | https://github.com/INFORMSJoC/2025.1669 ; https://github.com/INFORMSJoC/2025.1669/blob/main/README.md ; README의 MIT 표기 | 기존 조사에서 data/1–30, C++20, 결과·설정·빌드 설명 확인. Gurobi 필요. 코드 전체 바이트 및 실행 검증 not found | 비교 솔버 일부 제외에 관한 기존 보고. 코드 MIT와 Gurobi 사용권 분리. 원 데이터 이용권 별도 명시 여부 not found. 기존 결과를 새 X014 지표로 자동 해석 불가 |
| lucalaiolo/AircraftRecovery, 개인 개발 저장소 | https://github.com/lucalaiolo/AircraftRecovery ; https://github.com/lucalaiolo/AircraftRecovery/blob/main/README.md ; 정확한 라이선스 확인 not found | README가 기술하는 예제·생성 인스턴스·Gurobi 기반 모델. 전체 바이트·실제 실행 검증 not found | 동료심사 성능으로 인정하지 않음. 단일 계획일의 항공기 복구를 반복 발표 변경의 실험으로 사용하려면 사건 및 버전 계층이 별도 필요 |

기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md . 코드 출처: 위 저장소 README. 이 보고서는 새 독립 코드 재현을 수행한 것이 아니다.

[제안] 최적화 도구에는 해의 가능성 검사와 해 품질의 두 별도 관문을 둔다. 최소화 문제의 실행 가능한 해 비용 U, 타당한 하한 L에 대해 L≤z*≤U가 성립한다. 자체 gap 정의는 다음과 같다.

$$
g_{\rm rel}=\frac{U-L}{\max(|U|,\epsilon)}
$$

U,L은 같은 목적 함수 단위, ε>0은 같은 단위의 사전 지정 분모 보호값, g는 무차원이다. 원 논문의 gap 정의가 다르면 원 정의를 별도 보존한다. 하한이 없다면 gap은 not found이며 최적해라고 표시하지 않는다. 작은 정답 사례의 완전탐색은 점수와 제약 검증기에 대한 별도의 근거로 사용한다.

### 2.5 A5 — 항공 운항 실측은 계획 버전 로그가 아니다

EUROCONTROL Demand Data Repository(DDR)는 접근 조건을 가진 자료원이다. 공식 페이지: https://www.eurocontrol.int/ddr . BTS의 Reporting Carrier On-Time Performance는 기존 일반 보고서에서 확인한 운항 예정/실적 자료이다. 공식 다운로드: https://transtats.bts.gov/DL_SelectFields.aspx?QO_fu146_anzr=&gnoyr_VQ=FGJ .

DDR은 등록·이용 약정 등이 필요한 접근 자원이지, 아무 제한 없이 재배포 가능한 오픈소스 자료로 분류할 수 없다. 정확한 원시 파일 크기·우리 프로젝트의 이용 자격·공지 개정 전체 이력·재배포 권리 not found. BTS 역시 원 일정과 실제 실행 사이의 차이를 분석할 수 있지만 기재 배정이 몇 번 통지되고 다시 수정되었는지를 직접 알 수 있는 자료라고 확인되지 않았다. BTS/DDR은 관측 가능한 지연의 예시를 구성하는 보조자료로만 두고 계획 개정의 정답 로그로 사용하지 않는다.

### 2.6 항공 실험 성능: 재현 대상과 주장 수준

이미 일반 조사서에서 Vink, Santos, Verhagen, Medeiros, Filho (2020), Computers & Operations Research 117, 104892의 Table 3을 확인했다. 370개 교란에 대해 전역 DG를 1로 정규화하면 피해 기재만 바꾼 TR은 평균 계산시간 0.39·비용 5.36, 선택형 SA는 0.42·1.19이며 SA의 비용이 DG와 같았던 사례가 저자 보고 96%, 비용이 2배를 넘은 경우 5/370이다. 이 숫자는 원문/기존 일반 조사에서 확인된 항공 실험 보고치이며, 이번 별도 실행의 측정값이 아니다. 370은 개별 교란 사례의 분모이며, 계속 수정되는 370회의 동일 운항일 실험이 아니다. 출처: https://doi.org/10.1016/j.cor.2020.104892 ; https://pure.tudelft.nl/ws/portalfiles/portal/102968269/1_s2.0_S0305054820300095_main.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md .

[확립/수학] 동일한 현재 상태 S, 동일 목적 함수 J0와 동일 물리·법적 제약을 두고, 동결 제약을 추가한 가능해 집합 F_freeze가 자유 집합 F_free의 부분집합이면,

$$
\min_{P\in F_{\rm free}}J_0(P)\le
\min_{P\in F_{\rm freeze}}J_0(P).
$$

단, 두 집합의 가능해가 존재하고 동일 최적화 문제의 최적값을 비교할 때이다. 소프트 벌점이 추가된 다른 목적 함수 또는 서로 다른 미래 상태에서 실현된 장부에는 이 부등식을 직접 적용할 수 없다. 이는 동결이 현재 복구의 자유를 제한한다는 수학적 설명이며, 폐쇄 루프에서 실제 총비용이 반드시 증가한다는 뜻은 아니다. 동일 제약·동일 비용에서 지역 후보 집합의 축소도 같은 관계를 가진다. Vink의 공개 사례는 그 차이가 작을 때와 큰 반례가 함께 있음을 보여주는 재현 근거이다.

[논쟁/미확인] 실제 항공사의 반복 공지 변경 비용, 근접 동결과 소프트 벌점의 완전한 동일조건 3팔 공개 결과, 공개 버전·수신자 로그 및 변화량 분포는 not found. 따라서 위 성능은 정책별 X014 검정의 목표값으로 사용하지 않는다.

## 3. B1 — 공장 물류에 가장 가까운 공개 환경: Huawei/ICAPS 2021 DPDP

### 3.1 자료와 취득

Jianye Hao, Jiawen Lu, Xijun Li, Xialiang Tong, Xiang Xiang, Mingxuan Yuan, Hankz Hankui Zhuo (2022), Dynamic Pickup and Delivery Problem with Time Windows and LIFO Loading: The ICAPS 2021 Competition, arXiv:2202.01256(대회 2021). 원 논문: https://arxiv.org/abs/2202.01256 ; 공식 대회: https://icaps21.icaps-conference.org/Competitions/ ; 코드·인스턴스: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; 상위 저장소: https://github.com/huawei-noah/xingtian .

| 항목 | 확인 및 한계 |
|---|---|
| 취득 | 저장소의 simulator/dpdp_competition 하위 디렉터리, 인스턴스와 기본 알고리즘·평가기·시뮬레이터. 특정 commit SHA를 고정해 다운로드하도록 권고. 이번 실제 clone/run not found |
| 라이선스 | 저장소 안내의 MIT. 원래 제조기업의 비공개 실물 데이터·다른 외부 자료에 대한 권리까지 자동 확장하지 않음. 배포 데이터에 별도 조건이 있는지 설치 시 확인 |
| 원 자료 설명 | 30일간 비식별화한 자료, 일별 주문 2,000–5,000 및 차량 100–200이라는 연구 설명. 이 숫자와 공개 인스턴스의 크기를 구별 |
| 공개 문제 규모 | 153개 공장, 64개 인스턴스, 아래 8개 규모 계층. 전체 압축 크기 및 원본 체크섬 not found |
| 모델 | 실시간 운송 주문, 수거/배송, 시간창, LIFO 적재, 도크 용량과 서비스 시간 |
| 도구 | Python/SimPy 기반; README에서 Python 3.6 이상 안내. 설정·예제 알고리즘·입출력 JSON과 검사기 |
| 미확인 | 전체 코드의 실제 실행, 난수별 결과 동일성, 데이터 파일 전수 해시, 현장 수신자의 공지 이력, 트레일러 독립 분리/재결합, 실제 축하중, 기사 법정 휴게, 생산 작지/BOM/장부 |

근거: https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://doi.org/10.1016/j.multra.2025.100194 ; https://doi.org/10.1007/s12293-025-00462-6 .

공개 인스턴스 규모 계층(각 8개, 총 64개):

| 계층 | 주문 수 | 차량 수 |
|---|---:|---:|
| 1 | 50 | 5 |
| 2 | 100 | 5 |
| 3 | 300 | 20 |
| 4 | 500 | 20 |
| 5 | 1,000 | 50 |
| 6 | 2,000 | 50 |
| 7 | 3,000 | 100 |
| 8 | 4,000 | 100 |

출처: https://doi.org/10.1016/j.multra.2025.100194 ; https://doi.org/10.1007/s12293-025-00462-6 . 29대의 공개 공식 인스턴스라는 뜻은 아니다. 20대를 29대로 늘리거나 50대에서 제거하면 새 파생 사례로 기록해야 하며 공식 순위에 넣으면 안 된다.

### 3.2 실행기 계약 — 이미 운행 중인 약속과 미착수 약속은 다르다

DPDP의 문제 설명에는 이동 중인 차량의 현재 목적지를 도착 전 바꾸지 않는 규칙과, 도착한 공장에서 정해진 수거·배송 행동을 보호하는 규칙이 있다. 아직 배정되지 않았거나 보호 대상에 들지 않는 작업은 동적으로 계획한다. 운송 상태와 ETA, 주문 생성시각 및 약속 완료시간, 수거·배송지, 적재 순서 등의 정보를 처리한다. 연구에서 주기적인 의사결정 간격은 10분이다. 출처: https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition .

따라서 DPDP는 중도 목적지 변경 금지와 현재 상태의 갱신을 확인할 수 있는 테스트이다. 그러나 미착수 차량에 이미 통지된 다단계 경로의 변경 빈도를 측정하는 것은 별도 계층이다. X014에서 현재 여행 중인 다음 정차지 보호와 아직 출발하지 않은 계획을 정책적으로 동결하는 조치를 혼동하지 않는다.

공개 자료의 표준화 적재량은 소형 박스 등의 단위 0.25, 중간 단위 0.5, 표준 팔레트 1, 차량 용량 15 단위이다. 이는 부피 또는 주문의 정규화 적재량이지 질량 kg 또는 실제 m³로 치환 가능한 보편 계수가 아니다. 4시간 미배정 제한과 주문 분할 조건 등은 대회 모델 규칙이다. 실제 TAKT의 제조 부품·차량 규칙으로 복사할 이유가 없다. 출처: https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition .

DPDP에서는 도크 FCFS 및 동시 도착의 처리, 수거·배송 서비스 시간이 일정에 영향을 준다. LIFO는 뒤에서 접근하는 적재의 순서 제약으로 작동한다. 화물 규격, 실제 축별 하중, 결합 장치의 구조까지 검증하지는 않는다. 출처: https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1007/s12293-025-00462-6 .

### 3.3 재현용 실행 방법과 목적값

공식 안내 기준의 재현 시작점(실행하지 않았음):

~~~sh
git clone https://github.com/huawei-noah/xingtian.git
cd xingtian/simulator/dpdp_competition
# 저장소 SHA 및 의존성을 고정하고 README대로 설치한 뒤
python main.py
~~~

설정은 src/conf/configs.py, 기본 알고리즘/예제와 입출력 처리, src/utils/checker.py 및 evaluator 관련 코드를 확인하는 방식이다. 정확한 모듈 구조는 선택한 commit에서 재확인한다. 입출력 계약의 unallocated_order_items.json, ongoing_order_items.json, output_destination.json, output_route.json 등의 상태를 독립 로그로 복사하여 원본과 파생본을 구분한다. 출처: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition .

대회 목적은 주문 지각과 차량 평균 이동량을 결합한다. 다음은 그 구조를 비교하기 위한 일반화된 표현이며, 원 프로그램의 상수·시간 단위·이벤트 귀속을 대체하는 공식은 아니다.

$$
f_{\rm late}=\sum_{i\in I}(a_i-d_i)_+,\qquad
f_{\rm move}=\frac{1}{|V|}\sum_{v\in V}\sum_{(u,w)\in R_v} \ell_{uw},
\qquad J_{\rm DPDP}=\lambda f_{\rm late}+f_{\rm move}.
$$

I는 대회 규칙으로 평가되는 주문 집합, a_i는 해당 채점기가 지각에 사용하는 배송 도착/완료 사건의 시간, d_i는 기한, (x)_+=max(0,x), 시간은 동일 단위(초 등), V는 대회 차량 집합, R_v는 차량별 실제 이동 호, ℓ_uw는 해당 데이터의 거리 단위, λ의 단위는 거리/시간이다. 실제 코드의 상수 및 이벤트 귀속은 버전 고정 후 원 평가기로 확인해야 하며, 이번에 모든 소스 상수의 전수 확인은 not found. 특히 후속 연구에서 지적된 배송 공장 도착시각 기준과 하역 끝 시각 기준을 동일하게 가정하면 안 된다. 근거: https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1007/s12293-025-00462-6 .

TAKT의 평가 장부는 주문 지각 합계+평균 이동량이 아니다. 이 환경에서의 점수는 DPDP 고유 점수로만 보존하고, TAKT 모의 실행을 DPDP 점수로 평가하거나 그 역을 하지 않는다.

## 4. B2 — 벤치마크 결함의 직접 증거: 도크 제한을 완화하면 결과가 달라진다

Markó Horváth, Tamás Kis (2025), Memetic Computing 17, article 27. 원문: https://doi.org/10.1007/s12293-025-00462-6 ; https://link.springer.com/article/10.1007/s12293-025-00462-6 .

이 논문은 Huawei/ICAPS 자료의 알고리즘과 도크 제약을 재검토한 자료다. X014에서는 알고리즘 수치 자체보다 **벤치마크 계약 변경이 공정한 비교를 깨뜨릴 수 있다는 보고 사례**로 우선 채택할 가치가 있다.

| 비교 항목 | 후속 논문이 보고한 것 | 해석·검증 한계 |
|---|---|---|
| 원 제약 vs 완화 제약 | 공장 도크 6개 설정과 100개 설정으로 비교. 최대 공개 인스턴스 차량 100대에서 100개 도크는 사실상 제한 제거에 해당 | 우리가 실제 29대에서 도크를 29개 또는 100개로 바꾸는 실험의 면책이 아니다 |
| 은메달·동메달 해법 | 완화된 도크 조건에서 각각 95%, 88% 더 좋은 결과라는 저자 보고 | 논문 자체 표현. 각 인스턴스의 평균/집계 가중 방식 전수 검증 not found. TAKT 비용 감소율이 아님 |
| 작은 규모 1·2 | 각 5대 차량이므로 6도크 제약을 동시에 넘기지 않는 조건 | 제약 검증을 위해 작은 사례만 쓰면 병목을 놓칠 수 있음 |
| 앞선 연구 비교 | 재현 논문은 일부 앞선 결과가 완화된 도크 조건과 일치하며 이 차이가 명시되지 않았다고 지적 | 저자의 문제 제기와 재현 결과. 반론/독립 제3자 재현 not found. 연구자의 의도나 위법성에 대한 판단 아님 |
| 실행 결함 | 은메달 해법은 두 번째 규모의 8개 중 7개에서 기술적 시뮬레이터 제한 문제가 발생했다고 보고, 연구자는 simulate_environment.py의 특정 검사 부분(128–130행)을 제거해 재현 | 기존 검사기를 그대로 수정하라는 권고가 아님. 정확한 적용 버전·패치·원인·영향을 함께 분리 기록 |
| 금메달 해법 | 비결정적 결과 및 논문에서 적용한 9분 제한의 재현상 어려움 | 알고리즘·난수·제한 시간 모두 봉인 필요 |

출처: https://doi.org/10.1007/s12293-025-00462-6 ; https://link.springer.com/article/10.1007/s12293-025-00462-6 .

저자들이 논의하는 수상작 접근 링크: https://competition.huaweicloud.com/information/1000041411/Winning . 현재 실제 다운로드·수상작별 소스 라이선스·바이너리 크기 not found. 공개 시뮬레이터와 경쟁 제출물의 권리를 구분한다.

[제안] 독립 재현에서는 다음 두 시험을 서로 다른 레벨로 둔다.

- 원본 strict: 고정된 원 도크 용량, 동일 제한시간, 동일 검사기. 비교할 정책만 변경한다.
- 명시적 mutant: 도크 용량을 의도적으로 매우 크게 하거나 도크 점유 검사 한 개를 고의로 잘못 처리한 변이. 평가기가 이 변경을 적발하는지 확인하기 위한 **음성 대조군**이다. 알고리즘 성능 개선으로 인정하지 않는다.

예컨대 비용 최소화에서 원본과 변이의 상대 변화량을 자체 정의하면,

$$
G_i^{\rm mutant}=
100\frac{J_i^{\rm strict}-J_i^{\rm mutant}}{J_i^{\rm strict}},
\quad J_i^{\rm strict}>0 .
$$

J는 같은 벤치마크 점수 단위이고 G는 %. 원본 비용이 0이면 비율은 NA이고 절대 차이만 기록한다. 이 식은 재현 논문의 집계치를 전재한 것이 아니라 우리가 명시한 비교용 정의이다. 변이가 더 좋게 보이는 것은 제약 차이의 경고이며 정책의 성과가 아니다.

우리 프로젝트의 도크 대기, 기사 휴게, 트레일러 점유, 지평 종료의 미완료 지각도 동일하게 검사해야 한다. 기존 엔진 기준과 달라진 검사기 또는 장부를 사용하면 다른 실험이다. 근거: https://doi.org/10.1007/s12293-025-00462-6 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 5. B3 — 온라인 수요 공개의 재현 계약: EURO meets NeurIPS VRP

Wouter Kool, Christian Bliek, Daniele Numeroso, Yaoxin Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho (2022 대회; PMLR 220, 35–49), The EURO Meets NeurIPS 2022 Vehicle Routing Competition. 논문: https://proceedings.mlr.press/v220/kool23a.html ; 대회: https://ortec.github.io/euro-neurips-vrp-2022/ ; 코드: https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

| 항목 | 확인 |
|---|---|
| 취득 | Quickstart 저장소의 인스턴스·controller·baseline. 대회 사이트에서 정적·동적 트랙의 형식 확인 |
| 라이선스 | README의 코드 MIT, 인스턴스 CC BY-NC 4.0. 상업 목적 게임으로 인스턴스를 재배포하려면 별도 권리 확인 |
| 규모 | 현실적인 비대칭 이동시간 행렬을 사용하는 200–1,000 고객 규모. 논문은 13주 동안 50팀 이상 참여했다고 보고. 숨겨진 최종 시험 입력의 현재 공개 여부 및 총 바이트 not found |
| 동적 계약 | 시간에 따라 새 요청 공개, 한 시간 단위 의사결정 epoch, 제출 경로와 제한시간, 동일 인스턴스·시드 재현 |
| 평가 | 용량과 시간창을 만족하는 경로의 이동비용 최소화. 차량 수는 TAKT 고정 29대와 같은 목적 제약이 아님 |
| 실행 코드 | controller.py, baseline 및 run 스크립트. 설치 및 실행 예제 공개 |
| 알려진 제한 | 미래 수요 전체를 미리 보는 hindsight는 온라인 제출과 동등하지 않음. heuristic hindsight가 진정한 최적해 보장을 뜻하지 않음. 원시 오류 목록 및 현재 재현 성공률 not found |

출처: https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://creativecommons.org/licenses/by-nc/4.0/ .

README 예제 형식:

~~~sh
git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart.git
cd euro-neurips-vrp-2022-quickstart
./install.sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh
~~~

instance_seed 등의 옵션을 고정하고 실제 파일명과 인자를 선택 commit의 README에서 확인한다. 설치·실행은 이번 조사에서 하지 않았으며, 정확한 OS/패키지 잠금 파일과 재현 성공 여부 not found. 출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

[제안] X014의 공통 이벤트 제공기에 다음 계약을 추가한다.

$$
\mathcal I_k = \{e:\operatorname{observedTick}(e)\le t_k\}.
$$

t_k는 현재 의사결정 tick, e는 외생 사건, I_k는 이용 가능한 사건 집합. 발생 시각과 관측 시각은 다를 수 있다. 정책은 I_k와 실제 현재 상태만 사용한다. 실행 시드, 수요의 공개 시점, 고장·도크 장애의 관측 시점 등을 팔별 정책의 난수 호출 순서와 분리하여 재생한다. 사후 전체 사건을 제공한 해는 별도의 hindsight 참고해로 기록한다.

공개 대회 controller의 가치가 여기에 있다. X014에서는 후보 점수 산출기를 바꾸지 않고 정책만 비교하므로, 동일 상태 재생 시 후보 ID와 원점수 목록의 해시가 같아야 한다. 폐쇄 루프에서 과거 선택 결과로 상태가 달라졌으면 실제 후보 목록이 달라질 수 있는데 이를 억지로 동일하게 만들지 않는다. **동일 점수 함수·설정·외생 정보와 동일 상태에서 동일 점수**가 공정성의 의미다.

## 6. C1 — 다정차 적재 및 축하중: 공개 소형 정답 사례

### 6.1 Çalık 등의 데이터

Hüseyin Çalık, Marc Juwet, Hande Yaman, Greet Vanden Berghe (2022), Mendeley Data V1. 데이터: https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; DOI: https://doi.org/10.17632/4zhjc3sj8d.1 . 관련 논문(2023), European Journal of Operational Research 307, 157–176: https://doi.org/10.1016/j.ejor.2022.08.031 ; https://www.sciencedirect.com/science/article/pii/S0377221722006749 .

| 항목 | 확인 |
|---|---|
| 취득 | 데이터 기탁 Download All 및 개별 소형 인스턴스 파일 목록 |
| 권리 | CC BY 4.0 |
| 규모 | 공개 페이지에 보인 파일명 기준 팔레트 7–22개, 고객 2–10개 사례. 예: NII-P7C3M, 122 B로 표시된 파일. 이 범위는 표시된 파일명에서 읽은 범위이지 전체 논문의 모든 실험 규모가 아님. ZIP 총 크기·해시 not found |
| 내용 | 주어진 고객 순서, 바닥 평면 배치, 하차 접근성, 팔레트 치수·무게, 축하중 및 적재 고정에 관한 모델 |
| 방법 | 논문은 수리모형을 사용한 사례로, Java/CPLEX 기반 실험을 보고. 재현용 전체 코드 및 독립 검사기 not found |
| 가능 | 정차마다 남은 화물에 대해 하차·배치·축하중을 다시 평가할 필요성을 검사 |
| 불가능 | 독립 트랙터와 트레일러의 결합 이력, 여러 정차지에서 새 화물을 싣는 동적 교란, 시간창·기사 근무 규칙·공장 정지 비용의 통합 검증 |
| 결함/한계 | 공개 데이터의 확인된 원시 오류 not found. 평면 및 주어진 배송 순서 중심의 모델을 실제 전 운행 안정성, 제동·동적 하중이나 모든 차종에 확대할 수 없음 |

출처: https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://doi.org/10.1016/j.ejor.2022.08.031 ; https://creativecommons.org/licenses/by/4.0/ .

이 자료는 항공 복구에서 빠진 실물 제약을 채우는 **별도 가능성 oracle 후보**이지 항공 안정성의 독립 성능 근거는 아니다. 논문에서 다룬 차량 유형과 실제 프로젝트 차량의 축 구성·인허가 한계를 섞지 않는다.

### 6.2 정차 후 상태를 재계산하는 독립 물리 검사기(자체 설계)

항공편 복구의 기재 자원·여정 검증과 DPDP의 수거·배송/순서 제약은 다음의 별도 실물 검사를 없애지 못한다. 출처: https://roadef.org/challenge/2009/en/sujet.php ; https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1016/j.ejor.2022.08.031 .

[제안] 트랙터 v, 트레일러 r, 화물 i, 방문 정차 j를 구분한다. 각 정차의 하차→상차→결합/분리 사건 후에 재계산한다. 동시간대 여러 사건이면 원자적 순서나 동시 거래의 계약을 먼저 고정한다.

$$
M_{r,j}^{+}=M_{r,j}^{-}
-\sum_{i\in U_j} m_i+\sum_{i\in P_j}m_i ,
\quad
0\le M_{r,j}^{+}\le M_r^{\max}.
$$

M은 트레일러에 실린 화물 질량 kg, U_j는 하차 집합, P_j는 상차 집합, m_i는 화물 질량 kg. U_j⊆현재 적재 집합, 동일 i 중복 상차 금지. 수량 단위가 다른 품목은 수량 보존과 질량 보존을 각각 검사한다. 용적, 길이·폭·높이, 팔레트 접근성 및 축하중은 별도 제약이다.

아래는 실제 법적 다축 차량 모델이 아닌 강체 정적 종방향 단순 모델이다. 킹핀을 x=0, 트레일러 축군 중심을 x=L>0(m)라 하고 트레일러 공차 질량 m_T(kg), 공차 중심 x_T(m), 화물 i의 중심 x_i(m)를 사용한다.

$$
R_A=\frac{m_Tx_T+\sum_{i\in C_r}m_ix_i}{L},\qquad
R_K=m_T+\sum_{i\in C_r}m_i-R_A.
$$

R_A,R_K는 축군 및 킹핀 반력의 질량 환산값 kg이다. 실제 힘 N은 각각 g를 곱한다. 트랙터의 전후 축군 사이 거리 B(m), 전축 기준 제5륜 위치 y(m), 트랙터 공차 전후 반력 F_0,D_0(kg)에 대해 단순 정적 하중은

$$
R_F=F_0+R_K(1-y/B),\qquad
R_D=D_0+R_Ky/B.
$$

가정: 평탄 지면, 직선·정지, 종방향 강체, 축군 중심으로 대표, 하중 전달을 이상화, 실제 추가 축·서스펜션·동적 하중·좌우 불균형·차체 변형 미포함. 기존 차량 속성·법적 한계와의 직접 매핑은 not found. 위 식을 실제 EU 차량의 법적 승인이나 3D 안정성 인증에 사용하지 않는다. 프로젝트의 현행 법규와 실제 차량 사양으로 추가 제약이 필요하다.

### 6.3 정차 후 재검사가 반드시 필요한 합성 반례

[합성 fixture, 외부 측정치 아님] 단순 2지지점 차량을 전축 x=0, 후축 x=4 m로 두고, 공차 반력을 전 4 t·후 3 t로 가정한다. 화물 A=2 t, x=1 m; 화물 B=2 t, x=5 m(후축 뒤 오버행). 두 화물을 실은 최초 상태의 정적 반력:

$$
R_{\rm rear}=3+(2\cdot1+2\cdot5)/4=6\ {\rm t},\quad
R_{\rm front}=11-6=5\ {\rm t}.
$$

정차 1에서 B를 먼저 하차:

$$
R_{\rm rear}=3+2\cdot1/4=3.5\ {\rm t},\quad
R_{\rm front}=9-3.5=5.5\ {\rm t}.
$$

| 상태 | 총질량 t | 전축 t | 후축 t | 합성 기준 |
|---|---:|---:|---:|---|
| 출발 | 11 | 5 | 6 | 통과 |
| B 하차 직후 | 9 | 5.5 | 3.5 | 전축 초과 |
| A도 하차 후 | 7 | 4 | 3 | 통과 |

합성 기준은 전축 5.2 t, 후축 7 t 이하로 임의 지정한 단위시험 임계값이다. 실제 법정 제한값이 아니다. 적재 총질량은 11→9 t로 감소했지만 국소 축하중은 증가했다. 이 단위 시험은 총중량 검사만으로는 다정차 실행 가능성을 보장할 수 없음을 수학적으로 보여준다. 같은 원리로 실제 결합차량 fixture에서는 트레일러→킹핀→트랙터 전후 축군의 반력을 계산해 모든 정차 직후 비교한다. 정차별 축하중 검사에 관한 연구 맥락: https://doi.org/10.1016/j.ejor.2022.08.031 ; 공개 입력: https://data.mendeley.com/datasets/4zhjc3sj8d/1 .

## 7. C2–C3 — 차체 분리, 혼합 수거·배송, 운송 비용

### 7.1 VeRoLog Solver Challenge 2014: swap-body vehicle routing

VeRoLog/PTV (2014), VeRoLog Solver Challenge 2014. 공식 안내: https://www.euro-online.org/websites/verolog/verolog-solver-challenge-2014/ ; 대학 벤치마크: https://benchmark.gent.cs.kuleuven.be/sbvrp/ ; 문제 및 파일: https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; 결과 예: https://benchmark.gent.cs.kuleuven.be/sbvrp/en/results/instance_group/1 .

| 항목 | 확인 |
|---|---|
| 취득 | 문제 페이지의 원 인스턴스, 추가 인스턴스, compact 묶음 및 해 파일. visualizer/validator 안내 존재 |
| 크기 | 사이트의 표기 그대로 원 인스턴스 38Mb, 추가 53Mb, compact 0.3Mb, 해 파일 묶음 70Kb/350Kb. 실제 byte 수·Mb의 단위 해석·인스턴스 수의 전수 확인 not found |
| 권리 | 데이터 및 도구의 명시적인 재배포 라이선스 not found |
| 가능 | 교환형 차체를 별도 자원으로 고려하는 문제를 검사할 자료 후보 |
| 불가능 | 공개 파일을 직접 파싱하기 전 트랙터/트레일러/차체 결합 사건을 모두 표현한다고 단정할 수 없음. 반복 공지 버전, 현행 EU 운전시간, 실제 다축 질량, TAKT 공장 BOM/장부는 검증되지 않음 |
| 결함 | 검사기 다운로드/현재 OS의 실행, 구체적인 데이터 오류 및 최종 해의 독립 재검증 not found |

근거: https://www.euro-online.org/websites/verolog/verolog-solver-challenge-2014/ ; https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ .

이 자료는 공개 경로 문제에서 차체의 독립 자원을 생각하도록 하는 참고자료다. 다만 명세의 필드·동작을 확보하기 전 바로 TAKT의 결합 검증기 정답으로 채택하지 않는다. 아래 독립 자원 검사는 자체 스키마에서 먼저 단위시험을 제공한다.

### 7.2 Hasse & Irnich: load-dependent costs

Carolin Hasse, Stefan Irnich (2025), working paper LM-2025-03, Mainz. 공개 자료 저장소: https://github.com/carolinhasse/VRPSDPTW-LDC .

| 항목 | 확인 |
|---|---|
| 취득 | GitHub 저장소의 인스턴스·fleet 및 결과 파일 안내. 해당 README와 commit 고정 |
| 권리 | 저장소 MIT 표시. 파생한 원 데이터의 별도 권리와 재배포 조건은 추가 확인 |
| 크기 | Solomon의 100고객 기반 자료를 변형한 동시 수거·배송 시간창 문제 및 부분집합을 사용. 총 인스턴스 수·바이트 not found |
| 가능 | 정차에서 하차와 상차가 함께 발생할 때 후속 구간의 적재량과 운송 비용이 변하는 경우 |
| 불가능 | 개별 화물 형상 배치, 실제 축별 질량, 독립 트랙터/트레일러의 결합, 반복 동적 공지 및 생산 장부 |
| 결함 | 실제 전체 솔버 코드·동일 환경에서 재현한 결과 및 알려진 원자료 오류 not found |

출처: https://github.com/carolinhasse/VRPSDPTW-LDC .

[제안] 이 자료에서 검사할 핵심은 최종 적재량만 맞으면 되는 것이 아니라 매 구간의 질량/용량과 구간별 비용이 달라진다는 것이다. 같은 경로의 단순 비교용 자체 식:

$$
C_{\rm leg}=\sum_{e\in E}d_e(c_0+c_m M_e).
$$

E는 구간 집합, d_e[km], M_e[kg]는 해당 구간의 실제 적재질량, c_0[G/km], c_m[G/(km·kg)], G는 비용 단위. 이것은 테스트용 선형 예이며 실제 연비식도, 기존 TAKT 비용식을 바꾸는 제안도 아니다. 프로젝트에서는 기존 연료/차량 장부를 그대로 사용하며 별도 물리/단위검사만 한다.

### 7.3 독립 자원·화물·정차의 불변식(자체 설계)

실제 트럭을 하나의 객체로만 두면 차량과 차체, 화물의 점유 귀속을 구분할 수 없는 오류가 생길 수 있다. 다음은 그 오류를 적발할 계약이다. 참고 구조: https://www.euro-online.org/websites/verolog/verolog-solver-challenge-2014/ ; https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1016/j.ejor.2022.08.031 .

$$
\sum_r x_{vr}(t)\le1,\quad
\sum_v x_{vr}(t)\le1,\quad
\sum_o y_{io}(t)=1 .
$$

x_vr∈{0,1}은 트랙터 v와 트레일러 r의 실제 결합 관계(단일 트레일러를 견인하는 시험 모델 가정), y_io∈{0,1}은 indivisible 화물/운송 단위 i의 실제 소유 위치 o에 대한 관계다. o에는 공장·도크·트레일러·이동 중·인도 완료 등의 실제 위치 상태를 포함하되 이중 소유를 금지한다. 연결차량 구성이 다른 경우 실제 허용 제약을 사용한다.

수량 단위로만 기록되는 공장 재고는 가상 로트 ID를 실제 물리 로트인 것처럼 만들지 않는다. 동일 품목 재고, 운송 중 물량, 생산 소비·산출량을 각 합계로 대조하고 분할 운송은 분할 전후 수량 보존을 검사한다. 내부 상태 설명: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

시간 제약은 방문 s의 시작 a_s, 서비스 시간 h_s, 다음 방문까지 이동시간 τ_ss'를 tick으로 두면,

$$
a_{s'}\ge a_s+h_s+\tau_{ss'},\qquad
a_{\rm delivery(i)}\ge a_{\rm pickup(i)}+h_{\rm pickup(i)}.
$$

하역 후 수거의 실제 순서, 부품 도착→생산 시작 선후행, 기존 시간창, 도크 자원 수, 기사 법적 휴게, 실제 연결/해제 소요시간을 더한다. 동일 도크 d의 동시간 작업 수는 기존 C_d 이하여야 한다.

$$
\sum_s {\bf1}[d_s=d\land a_s\le t<a_s+h_s]\le C_d .
$$

a_s,h_s,t 단위 tick, C_d 단위 동시 서비스 슬롯. 시간창의 경우 기존 계약이 완료시각 제한이면 완료를 사용하고, 시작 제한이면 시작을 사용한다. 둘을 혼합하지 않는다.

[합성 테스트] 트랙터 A/B가 같은 트레일러 R을 요구하고, R에는 주문 u가 남아 있는데 A→B 인계가 아직 실행되지 않았다면 양쪽에 R을 동시에 배정할 수 없다. 현재 물리적 결합과 계획상의 미래 예약을 구별한다. 인계가 끝난 사건부터 B의 이후 경로가 가능하다. 매 정차 후에 이 검사와 질량·도크·선후행·운전시간 검사를 호출한다. 데이터에서 자동으로 실제 트랙터–트레일러–화물의 전체 궤적을 제공하는 공개 종합 정답은 not found.

## 8. D1 — 생산 배정을 위한 공개 Job Shop 재현 환경

Reijnen, Smit, Zhang, Wu, Bukhsh, Zhang (2026), Annals of Mathematics and Artificial Intelligence. 논문: https://doi.org/10.1007/s10472-026-10007-3 ; 공개 저장소: https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances .

| 항목 | 확인 |
|---|---|
| 취득 | GitHub의 scheduling 환경, 인스턴스, 생성기, 설정과 알고리즘 코드 |
| 라이선스 | MIT 표시. 원래 외부 인스턴스 파일의 개별 권리를 점검할 것 |
| 규모 | 여러 job-shop 변형의 공개 벤치마크 및 생성 인스턴스. 총 파일 수와 바이트의 정확한 합 not found |
| 실행 | README에서 정적 MILP·CP-SAT 계열 및 배정 휴리스틱, 동적 문제에 적용 가능한 dispatching 및 FJSP-DRL 관련 기능을 구별. 모든 정적 솔버가 동적 문제를 지원하는 것은 아님 |
| 가능 | 설비의 점유·공정 선후행·동적 작업 도착에서 실행 가능한 배정과 대기 |
| 불가능 | 공급업체→부품공장→조립공장 BOM 및 재고의 실시간 운송, 기사·적재·도크·동결 공지, 기존 TAKT 장부 |
| 결함 | 전체 패키지 로컬 실행 성공, 동적 인스턴스별 golden output, 구체적인 오류 목록 및 전체 재현 환경 not found |

출처: https://doi.org/10.1007/s10472-026-10007-3 ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances .

[제안] 생산 측 소형 oracle에 설비 점유의 비중첩, 선후행, 현재 실제 착수 상태를 각각 적용한다.

$$
s_{j,o+1}\ge s_{j,o}+p_{j,o},\qquad
\sum_{j,o} {\bf1}[m_{j,o}=m \land s_{j,o}\le t<s_{j,o}+p_{j,o}]\le 1.
$$

j는 작지, o는 공정 순서, m은 단일 용량 설비, s,p는 시작 및 처리시간 tick이다. 병렬 슬롯이 있다면 현행 용량으로 대체한다. 착수된 실제 배치는 배정 변경 벌점으로 풀 수 있는 변수가 아니다. 물류 재고와 생산 시작의 연결은 별도 테스트로 추가한다. 따라서 실제 부품 가용성 없이 Job Shop의 makespan만 개선한 해를 TAKT의 OTIF 개선으로 보지 않는다.

## 9. 데이터 라이브러리의 명세 — 원본/파생본/증거 수준

[제안] 여러 분야의 데이터에 공통 포맷을 만들되, 원본의 의미가 사라지지 않도록 아래 세 레이어로 관리한다.

1. raw: 원본 그대로, DOI·URL·라이선스·버전·취득시각·해시 기록. 이용조건이 확인되지 않으면 파일 재배포를 하지 않고 링크·메타데이터만 보존한다.
2. normalized: 원본 단위, 원 ID, 상대시간/시간대 및 변환 이력을 명시한 공통 읽기 어댑터. 실제 원본에 없는 observedTick, trailerId, mass 등을 채워 넣어 실측값처럼 만들지 않는다.
3. fixtures: 새로운 합성 사건이나 기존 프로젝트에서 추출한 시나리오. 원본 정답 사례와 별도 이름·버전·해시. 예를 들어 strict-dock, mutant-dock, late-revelation, terminal-shortage, detachable-trailer.

각 자료별 manifest의 최소 필드:

| 필드 | 기록 사항 |
|---|---|
| identity | source_id, citation, venue, year, DOI, source_url, upstream_commit/version |
| access | public/restricted/not found, retrieve_date, actual_download_verified, access_condition |
| legal | data_license, code_license, solver_license, permission_status |
| bytes | file_name, sha256, byte_count, original archive 여부 |
| semantics | row/instance_count, scale, units, time_zone, event definition, missing data |
| coverage | published_plan, observation_time, ETA, execution, resource, coupling, freight geometry, production, legal, objective |
| runtime | language, dependency_lock, OS, solver/version, time_limit, threads, seeds, random tie policy |
| result | native checker, independent checker, native objective, expected output/hash, feasible flag |
| known_issue | published bug/critique URL, affected version, strict vs patched, reproduction status |
| transform | derived_source_hash, adapter_version, added_synthetic_fields, unresolved_mapping |
| evidence | metadata_only / paper_reported / downloaded / parsed / replayed / independently_validated |

이 구조의 근거는 공개 DOI와 버전, 코드/데이터 라이선스의 분리 및 대회 controller, 독립 검증기, 그리고 도크 제약 재현 문제다. 출처: https://data.mendeley.com/datasets/g5d94jsbdh/1 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://roadef.org/challenge/2009/en/verif.php ; https://doi.org/10.1007/s12293-025-00462-6 .

### 9.1 취득 및 재현 우선순위

| 순서 | 자료 | 다음 검증 | 실패 시 |
|---:|---|---|---|
| 1 | DPDP | 고정 버전으로 원본 작은 사례 실행 → 실제 도크 병목 있는 규모 실행 → strict/의도적 mutant 검증 | 원본 해를 통과시키지 못하면 정책 비교 중단 |
| 2 | EURO meets NeurIPS | 공개 controller의 동일 시드 및 미래 수요 차단 재현 | 데이터 권리 미확인 시 코드만 참고, 인스턴스 재배포 금지 |
| 3 | Huang Mendeley | 실제 다운로드/파일 파싱/교란 시각 확인, native/derived 분리 | 접근 불가하면 metadata_only |
| 4 | Çalık Mendeley | 실제 팔레트 파일의 단위·크기 확인, 정차별 축하중 oracle | 원본 솔버 없으면 독립 소형 검사, 논문 전체 재현이라고 표시 금지 |
| 5 | ROADEF와 Delft, 기존 항공 코드 | 원본 검사기와 원래 목적값 일치, 시간순 확장 | 기존 연구 수치만 남기고 재현 불가로 표시 |
| 6 | swap-body, load-dependent, Job Shop | 개별 자원/물량/생산 검증 | 권리·지원 제약 불명확하면 합성 사례와 분리 |

원 자료: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://data.mendeley.com/datasets/g5d94jsbdh/1 ; https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://roadef.org/challenge/2009/en/verif.php ; https://doi.org/10.4121/UUID:3F38F494-E9A5-447F-AF2C-500544999294 ; https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://github.com/carolinhasse/VRPSDPTW-LDC ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances .

## 10. X014를 검증하는 데이터 계약

기존 보고서의 수학 모형을 다시 길게 반복하지 않고, **어떤 로그와 fixture를 갖추면 그 모형을 반증할 수 있는지**를 명세한다. 개념 근거: https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://doi.org/10.1016/j.cor.2020.104892 ; https://doi.org/10.1287/trsc.2022.1174 ; https://arxiv.org/abs/2202.01256 ; https://proceedings.mlr.press/v220/kool23a.html .

### 10.1 공개 계획과 ETA가 서로 다른 자료여야 한다

[제안] published plan은 실제 수신자에게 미착수 작업의 지시를 전달한 버전이다. 후보 목록 갱신과 구분한다. soft commitment는 실제 실행이 아직 되돌릴 수 있으나 수신자 준비가 있는 공지, hard commitment는 이미 실행되었거나 실제 물리·법적 제약상 소급 변경할 수 없는 상태이다. freeze window는 소프트 약속 중 근접한 일을 정책상 보호하는 범위이며 물리·법적 강제 상태와 다른 필드이다.

| 이벤트 | 원본 필드 | 변경을 세는 방식 |
|---|---|---|
| publication | stable_job_id, version, first/published_tick, recipient, resource IDs, promised window, route/order, freight quantity | 최초 공지는 개정이 아님 |
| revision | same_job_id, from/to version, changed fields, reason, policy exception | 공지된 미착수 의무가 바뀌면 1건. 필드별 수도 별도 |
| ETA update | observation_tick, prediction_tick, eta, forecast_version | 실제 도착 예측만 바뀌면 개정 0 |
| execution | actual start/stop/end, physical coupling, load delta, rest clock, machine occupation | 이미 실행된 역사는 변경 불가 |
| diversion | trip_id, old/new destination/route, after-start flag | 중도 경로 변경으로 별도 측정; 기존 규칙을 모든 팔에서 유지 |
| unassigned/deferred | original job ID, quantity, original due date, explicit reason | 의무 삭제 금지; 기존 수요 및 평가 분모 보존 |

현재 TAKT에 실제 공지된 미착수 계획과 수신자/공개 이력이 있는지는 not found. 기존 내부 기록은 할 일 목록 소진 후 새로운 계획을 받는 구조를 설명한다. 따라서 우선 동작 변경 없이 계측하고, 공지 계층이 없다면 새 기능 자체를 별도의 구조변경 실험으로 분리한다. 후보 점수 변동만 측정해서 실제 계획 개정이라고 하지 않는다. 내부 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 10.2 Rolling-horizon 복구 및 변경 예산의 검증식

[제안] k번째 시각 t_k에서 알려진 상태 S_k와 기존의 후보 P를 사용한다. 기존 최소화 후보 점수 J0(P|S_k)가 크고 작음의 방향·단위·분모까지 동일하다고 가정한다. 이 점수가 최대화 가치라면 아래 벌점을 차감하는 최대화 문제로 바꿀 뿐 원점수 자체를 바꾸지 않는다.

U_k는 이전에 공지되었고 아직 착수하지 않은 의무의 집합, a_j^-는 직전 공지된 자원·순서·수량/목적지 등 복합 배정, s_j^-는 직전 공지된 시작 약속 tick이다. a_j,s_j는 후보 값이다. z_j는 실제 공지 변경 여부이고, u_j는 약속시각 절대 편차이다.

$$
z_j={\bf1}[a_j\ne a_j^-\ \lor\ |s_j-s_j^-|>\varepsilon],
\quad u_j=|s_j-s_j^-|.
$$

ε≥0은 공통 사전 지정 시간 허용치[tick]. 미배정·이월은 상태 변경으로 명시해 의무를 유지하며, 시간이 정의되지 않는 경우 u_j를 임의 0으로 처리해 벌점을 회피하지 않도록 별도 항으로 보고한다. 시간 이외의 중요한 공지 필드는 a_j에 포함한다.

$$
\min_{P\in\mathcal F_{\rm physical,legal}(S_k)}
J_0(P|S_k)
+\lambda\sum_{j\in U_k} w_jz_j
+\mu\sum_{j\in U_k}w_ju_j .
$$

w_j는 사전 지정 무차원 가중치, λ는 J0 단위/건, μ는 J0 단위/tick. J0가 비율 점수라면 비용 G의 단가를 바로 더하지 않는다. 이 추가항은 의사결정 목적용이며 기존 평가 장부에 편입하지 않는다.

근접 동결 창 F_j≥0[tick]의 대상은 직전 공지의 시작을 기준으로 정한다.

$$
j\in U_k,\ 0\le s_j^--t_k\le F_j,\ e_j=0
\ \Longrightarrow\ a_j=a_j^-,\quad s_j=s_j^- .
$$

e_j∈{0,1}은 정책 동결 해제 예외. 이미 착수했거나 법적·물리적으로 확정된 일은 \mathcal F에 보호 제약으로 넣어 e_j로 풀 수 없게 한다. 예외는 고장·새 장애로 기존 공지가 불가능해지거나, 사전 승인된 부족/안전 관문을 만족하기 위해 가능한 대안이 필요한 경우 등에만 별도 승인 사유·대안·영향을 기록한다. 기존 약속을 수정할 수 없더라도 실행 불가능한 출발을 강제하지 않는다. 가능한 대기가 필요하면 실제 외부 의무와 기한을 남긴다.

정상 변경 예산:

$$
\sum_{j\in U_k}z_j(1-e_j)\le B_k,\qquad
N^{\rm exception}_k=\sum_{j\in U_k}z_je_j.
$$

B_k는 정상 개정 건수, 예외는 별도로 집계해 총개정에서 빼지 않는다. MILP 구현 시 곱 z_j e_j를 이진 보조변수의 AND 제약으로 선형화할 수 있다. 고정되지 않은 임의의 예외를 모두 승인하면 예산을 우회할 수 있으므로 검증기가 승인 조건을 확인한다.

예측 창 H 및 의사결정 간격 Δ는 공통 tick 단위로 고정하고, 외생 관측 사건의 추가 결정 규칙도 모든 팔 동일하게 둔다. 항공 사례의 근접 고정 시간이나 지연 벌점 수치를 그대로 복사하지 않는다. 우리 프로젝트의 적정 F,λ,μ,B,H,Δ는 not found이며 준비시간·점수 민감도를 개발 시드에서 확인한 뒤 검증 시드 전에 봉인해야 한다.

개념 근거: https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://doi.org/10.1016/j.jairtraman.2020.101799 ; https://doi.org/10.1287/trsc.2022.1174 ; https://doi.org/10.1016/j.cor.2020.104892 . 수식 및 예외 절차는 이 보고서의 제안이다.

### 10.3 지표와 분모

$$
N_{\rm rev}=\sum_k\sum_{j\in U_k}z_{jk},\qquad
r_{\rm job}=\frac{N_{\rm rev}}{|J_{\rm pub}|},\qquad
r_{\rm opp}=\frac{N_{\rm rev}}{\sum_k |U_k|}.
$$

J_pub는 고유 공지 작업 ID 집합, N_rev는 개정 건, r_job은 공지 작업당 개정 건, r_opp는 작업×결정기회당 개정 건. 팔마다 공지 리드타임이나 미착수 시간 때문에 분모가 달라질 수 있으므로 고정 외부 의무 코호트의 공지율과 리드타임, 분자·분모를 함께 보고한다. 분모 0은 NA이지 개선 100%가 아니다.

$$
D_{\rm step}=\sum_{k,j\in U_k}|s_{jk}-s_{j,k-1}|,
\quad
D_{\rm first}=\sum_j|s^{\rm last}_j-s^0_j|.
$$

단위 tick. 동일한 최초 및 최종 공지라 하더라도 중간에 A→B→A로 바뀌면 N_rev는 2건, 최초 대비 배정 차이는 0이다. 약속시각이 정의되지 않은 개정은 별도 상태 사건으로 보존한다.

$$
{\rm MAE}_{\rm ETA}=
\frac{\sum_{n=1}^{N_{\rm valid}}|\hat t_n-t_n|}{N_{\rm valid}}.
$$

예측과 실제 사건 시각은 tick, 분모는 동일한 고정 리드타임 층에서 실제 관측된 유효 예측 수이다. 아직 미완료한 예측·실패한 방문을 제외한 분모와 건수도 함께 공개한다. ETA 갱신 건 및 mid-route diversion 건은 N_rev에 섞지 않는다.

출처의 개념: https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://doi.org/10.1016/j.cor.2020.104892 ; https://proceedings.mlr.press/v220/kool23a.html . 위 정확한 계측식은 자체 계약이다.

## 11. 29대 비교: 사전등록과 독립 소형 정답 사례

### 11.1 세 팔의 차이는 정책뿐이다

내부 프로젝트 요약: Leipzig 실행 24,780 tick, tick당 30초(=743,400초, 약 8.604일), 현재 비교 대상은 29대. 기존 비용·OTIF 및 법적 규칙을 유지한다. 내부 수치는 잠정 자료이며 외부 논문의 실측이 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

| 팔 | 유일한 정책 변화 | 모든 팔 공통 |
|---|---|---|
| A 자유 | 정책 동결 없음, 변경 벌점 0, 정책 예산 무제한 | 같은 29대, 외부 수요·기한, 후보 점수 함수, 물리 및 법적 보호, ETA, 중도전환 규칙, 시간 제한 |
| B 근접 동결 | 사전 봉인한 F_j, 명시적 예외 | 동일 |
| C 소프트 | λ,μ를 적용하되 정책 동결 없이 정상적인 변경을 허용 | 동일 |

변경 건수 예산 B는 세 팔의 독립 효과를 분리한 후 C+예산 등의 별도 실험으로 한다. 첫 시험에서 F와 λ와 B를 동시에 바꿔 어느 것이 효과인지 모르게 하지 않는다. 동일 최초 공지와 공통 공개 범위가 전제이다. 개발 시드에서 실제 준비 시간과 점수의 변화 분포를 조사하고 검증 시드에는 파라미터를 고정한다.

DPDP 엄격 제약의 유지, EURO controller의 관측 시각 규칙과 Vink의 동일 교란 비교를 가져온 실험 설계이다. 출처: https://doi.org/10.1007/s12293-025-00462-6 ; https://proceedings.mlr.press/v220/kool23a.html ; https://doi.org/10.1016/j.cor.2020.104892 .

### 11.2 양성·음성 대조군: 29대 중 2대만 아직 변경 가능

[자체 계산 fixture, 실제 TAKT 실행이 아님.] 기존 일반 보고서의 28대 확약+1대 자유 예시를 반복하지 않고, 이번에는 27대의 실제 확약을 고정하고 2대의 상호 교환 가능한 미착수 공지를 사용한다. 트럭 T28·T29와 작업 p·q가 있으며, 계획 P=(T28→p,T29→q), Q=(T28→q,T29→p). 두 후보는 해당 재생 상태에서 기존 법적·물리적 제약을 모두 통과한다고 가정한다. 두 작업의 최초 공지는 P, 시작 약속 50 tick이다. B는 F=40 tick, C는 λ=2 점수 단위/변경 작업, μ=0, 두 작업의 w=1. 변경하면 두 개 작업의 공지를 고쳐야 하므로 C의 교환 비용은 4점이다. 동점에서는 이전 공지를 유지한다.

| 의사결정 tick | J0(P) 낮을수록 좋음 | J0(Q) | A | B | C |
|---:|---:|---:|---|---|---|
| 최초 | — | — | P | P | P |
| 10 | 100 | 98 | Q | P | P |
| 20 | 98 | 100 | P | P | P |
| 30 | 100 | 99 | Q | P | P |
| 40 | 100 | 90 | Q | P | Q |
| 작업별 개정 총건 | — | — | 6 | 0 | 2 |

분모는 공통 공개 작업 2개×4번=8기회이다. 기회당 개정 A=6/8=0.75, B=0, C=2/8=0.25. 고유 작업당 개정은 3,0,1이다. 이는 합성 입력으로 산술 계산한 기대값이며 외부 경험적 성능도 실제 시뮬레이터 성능도 아니다. 마지막 순간 P→Q의 기존 원점수 이득 10은 벌점 4보다 크므로 C는 변경해야 한다. 앞서 작은 점수 교차는 벌점에 못 미치므로 유지해야 한다.

**음성 대조군:** 마지막 P의 운송이 결정적 부품의 도착을 늦추며, 다른 요인은 같고, 조립 공장이 6 tick 추가로 멈추고 기한 도래 작지 j가 6 tick 더 늦게 T 안에 닫힌다는 별도 합성 입력을 준다. 실제 부과 조건이 충족되고 기존 비용 항목이 그 외에 모두 같다면 P 유지에 따른 차이는

$$
\Delta L=6c^{\rm idle}_p+6q_jc_j,
$$

c_idle_p[G/tick], q_j[개], c_j[G/(개·tick)]. 이때 원래 기한 안에 닫힐 작지가 단 하나 늦어진다면 OTIF 차이는 -1/|J_due|이다(비율). 이러한 차이가 승인 계약을 위반하면 B는 개정 0이어도 실패한다. 사전에 승인된 부족 예외가 있는 B는 Q로 변경할 수 있어야 하고 변경 두 건을 계측한다. 모든 점수의 합을 실제 비용이라고 주장하지 않는다.

**법·물리 반례:** 같은 Q가 마지막에 하드 제약을 위반하면 원점수 90이어도 모든 팔에서 제외한다. 예외는 불법 결합, 기사 의무 위반, 이미 시작된 생산의 소급 취소를 허용하지 않는다.

**양성 대조군:** 마지막 Q의 점수만 98로 바꾸고 양쪽의 외부 의무가 동일하게 충족되는 실제 충분한 재고 fixture를 별도로 구성한다. A는 P↔Q를 계속 선택할 수 있으나 B,C는 유지한다. 기존 장부와 OTIF의 동일성은 계산 가정이 아니라 실행기에서 확인해야 한다.

이 시험의 수치는 자체 생성한 것이며, 항공 후보 선택의 국소/전역 차이와 DPDP의 독립 물리 검사 방식을 참고한다. 출처: https://doi.org/10.1016/j.cor.2020.104892 ; https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1007/s12293-025-00462-6 .

### 11.3 공개 자료에서 추가해야 할 순서형 사건 묶음

| ID | 고정 입력/이벤트 순서 | 기대 결과 | 참고 증거 |
|---|---|---|---|
| F01 | 공지 P, ETA 3회 갱신, 실제 지시 동일 | 개정 0, ETA 갱신 3. 숫자는 합성 입력 | https://doi.org/10.1016/j.jairtraman.2021.102021 |
| F02 | 두 자원·두 작업·위 4회의 원점수 교차 | A 6, B 0, C 2개정 | https://doi.org/10.1016/j.cor.2020.104892 |
| F03 | 출발 전 트랙터 고장 관측 → 동결 해제 필요 → 실제 인계 | 물리·법적 가능 대안만, 예외와 개정 기록 | https://data.mendeley.com/datasets/g5d94jsbdh/1 ; https://tianchi.aliyun.com/competition/entrance/231609 |
| F04 | 출발 후 새 요청 공개, 진행 중인 목적지 보호 | 공지 미착수 변경과 주행 중 변경 분리 | https://arxiv.org/abs/2202.01256 |
| F05 | 미래 수요는 t2에만 공개, t1의 선택을 재생 | t1에서 미래 정보 사용 불가 | https://proceedings.mlr.press/v220/kool23a.html |
| F06 | 여러 차량이 같은 도크에 도착, 원 용량 vs 명시적 mutant | strict 점유·대기 검사, mutant는 별도 결과 | https://doi.org/10.1007/s12293-025-00462-6 |
| F07 | 하차 후 총질량 감소, 전축 반력 증가 | 위 합성 반례의 불가능 상태 적발 | https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://doi.org/10.1016/j.ejor.2022.08.031 |
| F08 | 같은 트레일러 두 예약, 실제 인계 전/후, 수거·배송 | 자원 독점과 수량 보존, 인계 사건 이후만 가능 | https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://github.com/carolinhasse/VRPSDPTW-LDC |
| F09 | 생산 작업 착수 이후의 재배정 후보 | 실제 진행 중 배치 소급 수정 금지 | https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances |
| F10 | 지평 끝 직전 부족을 지평 후로 미루는 후보 | 기존 장부와 별개로 잔존 부족·미완료 적발 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| F11 | 공지 취소 후 동일 의무를 새 ID로 등록 | 원 의무와 기한 남김, 개정 계수 리셋 금지 | https://roadef.org/challenge/2009/en/sujet.php |
| F12 | 지역 복구 비용 낮음, 하류 공장의 부품 하나 미도착 | 전체 연결과 정지·지각 비용 검사, 지역해만 보고하지 않음 | https://doi.org/10.1016/j.cor.2020.104892 |

F01–F12는 공개 원자료의 이미 배포된 정답 목록이 아니라 우리가 작성해야 할 파생 테스트 명세이다. 실제 실행 결과와 golden hash는 not found.

## 12. 장부 보존, 지평 은닉 반증 및 최종 판정

### 12.1 기존 평가와 별도 진단

기존 프로젝트 장부:

$$
L=L_{\rm idle}+L_{\rm late,close}+L_{\rm truck}+L_{\rm inv}+L_{\rm other}.
$$

$$
L_{\rm idle}=\sum_{p,t}c_p^{\rm idle}{\bf1}[\text{기존 재료 부족 정지 부과 조건}],
\quad
L_{\rm late,close}=\sum_{j:C_j\le T}q_jc_j(C_j-d_j)_+ .
$$

p는 공장, t,C_j,d_j,T는 tick, c_idle_p는 G/tick, q_j는 기존 부과 수량, c_j는 G/(개·tick), 나머지 항은 기존 트럭 임금·연료·감가·마모·자본·재고·기타 비용. 실제 코드의 단가 및 경계 처리 그대로. 이 수식은 내부 문서 요약이며 외부 실측이 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

$$
J_{\rm due}=\{j:d_j\in \text{기존 실행 평가 구간}\},
\qquad
OTIF=\frac{\sum_{j\in J_{\rm due}}{\bf1}[C_j\le d_j\land\text{기존 완료 조건}]}{|J_{\rm due}|}.
$$

분모는 공통 기한도래 작지이며 미완료는 분자에 들어가지 않는다. 기존 프로젝트 OTIF 정의를 그대로 사용하며 항공 정시 운항률로 대체하지 않는다.

지평 말까지 미완료 작지는 현재 부과 방식에서 지각 비용이 아직 청구되지 않는다는 내부 문제 제기가 있다. 확인해야 할 별도 진단량(기존 장부에는 더하지 않음):

$$
A_{\rm open}(T)=\sum_{j:C_j>T\ {\rm or\ open}}q_jc_j(T-d_j)_+,
\quad
N_{\rm open,due}(T)=\sum_{j\in J_{\rm due}}{\bf1}[C_j>T\ {\rm or\ open}].
$$

A_open은 기존 부과 수량과 단가가 동일할 때 이미 누적된 지각의 진단값 G; 실제 미래 최종 장부가 아니다. N은 작지 건수. 부분 완료 수량은 원 장부 부과 수량과 실제 잔량을 따로 기록한다. 종료 재고와 위험 BOM 부족량을 품목별 단위로 기록한다. 이 진단값 및 동일 코호트의 별도 연장 추적은 지평 이후로 부족을 숨기지 않았음을 확인하는 보조 근거다. 원래 T의 비용·OTIF는 다시 쓰지 않는다.

내부 문제 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 12.2 동일 시드 짝 비교와 재현 가능성

제안한 실행 절차:

- 먼저 기존 동작만 계측해 기준판과 원래 장부·물리 상태가 일치하는지 확인. 새로운 로그는 기존 판 해시의 입력에 섞어 다른 판을 만들지 않는다.
- 같은 상태를 복제한 의사결정 리플레이에서 후보 ID, 원점수, 자원/법적 가능 여부, 관측된 외부 사건 해시가 A/B/C에서 동일한지 검증.
- 이어서 전체 29대 폐쇄 루프. 팔의 상태가 실제로 다르게 진화하는 것은 허용하며 동일 상태만을 강요하지 않는다. 독립 외생 사건 스트림을 사용.
- 개발 시드와 검증 시드를 분리. 난수 소비 순서, 동일 시각 도착 tie-break, 계산시간·타임아웃·오래된 계획 재사용을 기록. 기존 15짝 경험을 예비 시험의 출발점으로 삼을 수 있지만 검정력 충분 여부는 not found.
- 승인된 계약이 정한 비교 단위 및 비용 상한과 OTIF 허용폭을 원문에서 가져온다. 해당 수치 not found이므로 임의 값을 채워 채택하지 않는다.

개념 근거: https://proceedings.mlr.press/v220/kool23a.html ; https://doi.org/10.1007/s12293-025-00462-6 ; https://doi.org/10.1016/j.cor.2020.104892 ; 내부 기준 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

짝 i의 정책 b∈{B,C}에 대해 다음을 보고한다.

$$
d^R_{bi}=N_{{\rm rev},bi}-N_{{\rm rev},Ai},\quad
d^C_{bi}=L_{bi}-L_{Ai},\quad
d^{C,\rm rel}_{bi}=\frac{L_{bi}-L_{Ai}}{L_{Ai}}\ (L_{Ai}>0),\quad
d^O_{bi}=100(OTIF_{bi}-OTIF_{Ai}).
$$

단위 각각 개정 건, G, 무차원 상대비, %p. 원비용 0인 시드는 상대비 NA. 동일 시드 짝을 독립 표본으로 간주할 수 있는 경우 평균 차이 및 표본 표준편차로 근사 구간을 구한다.

$$
\bar d=\frac{1}{n}\sum_i d_i,\qquad
s_d=\sqrt{\frac{\sum_i(d_i-\bar d)^2}{n-1}},
\qquad
CI_{95}=\bar d\pm t_{n-1,0.975}s_d/\sqrt n.
$$

n은 독립 시드 짝 수, d의 단위 유지, t는 t분포 분위수. 95% 및 이 근사식은 자체 제안이며 기존 판정 계약에 다른 규칙이 있으면 기존 규칙 우선. 소표본·비대칭·꼬리값에서는 짝 단위 재표집 민감도와 최악 시드를 함께 보고한다. 사건 수나 tick 수를 독립 시드 수로 부풀리지 않는다. 공개 항공 대회 점수와 TAKT 장부, 원본/변이 결과를 하나의 표본 분포로 합치지 않는다.

### 12.3 반증 계약

| 관문 | 요구하는 증거 | 실패 조건 |
|---|---|---|
| 안정성 | 동일 공지 범위와 리드타임에서 개정 수 및 누적 편차 감소 | 아예 공지하지 않거나 늦게 공지하여 개정만 감소 |
| 기존 비용 | 승인 계약의 비용 상한 | 원 장부 비용 악화가 승인 한계를 넘음 |
| 기존 OTIF | 동일 기한 코호트 및 승인 계약의 비열등 조건 | 기한 변경·수요 삭제·허용폭 밖 악화 |
| 지평 은닉 | A_open, N_open,due, 종료 부족 및 별도 연장 진단 | 정지/완료/부족을 T 밖으로 밀어 얻은 개선 |
| 물리 및 법적 제약 | 매 정차·인계·생산 시작·기사 상태의 원 제약 검사 | 새로운 불가능 상태 또는 법 위반, 실제 역사 소급 변경 |
| 자원 국소/하류 파급 | 공장별 부족/정지, 도크 대기, 작지 지각 및 잔여 의무 | 한 자원만 개선하며 하류 피해가 승인 조건을 위반 |
| 재현성 | 원본·파생본·설정·점수·관측·checker 해시와 결과 | 도크 용량, 후보 점수, 수요, 평가기 등 다른 조건으로 비교 |
| 계산 예산 | 동일 제한 및 실패/시간 초과 기록 | 느린 정책이 더 많은 미래 정보를 얻거나 평가 실패 숨김 |

수치 계약을 확보하지 못했거나 신뢰구간이 허용 경계를 가로지르면 채택 보류이다. 안정성이 줄었더라도 기존 장부·OTIF의 허용 악화 또는 지평 은닉에 의존하면 X014의 채택 가설은 반증된다. 기존 장부가 문제 있다는 가설은 별도 연구이며 X014 비교 안에서 임의 수정하지 않는다.

근거: https://doi.org/10.1007/s12293-025-00462-6 ; https://doi.org/10.1016/j.cor.2020.104892 ; https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 12.4 실제 29대 검증 결과 — 정직한 결손표

| 지표 | A 자유 | B 동결 | C 소프트 |
|---|---|---|---|
| 실제 비용 및 비용 차이 | not found | not found | not found |
| 실제 OTIF 및 차이 | not found | not found | not found |
| 실제 개정 건 및 비율 | not found | not found | not found |
| 실제 ETA 오차·변경 | not found | not found | not found |
| 실제 정차별 적재·자원·법적 검사 결과 | not found | not found | not found |
| 실제 예외 및 하류 파급 | not found | not found | not found |
| 실제 종료 지각 및 부족 진단 | not found | not found | not found |
| 실제 전체 실행시간·계산 실패 | not found | not found | not found |

11.2의 합성 결과는 원점수와 개정 계산에 대한 독립 산술 기대값이며 이 표를 채우는 실제 측정이 아니다. 공개 데이터의 다운로드·솔버 실행·프로젝트 엔진 재생을 아직 하지 않았다.

## 13. 조사 결손과 최종 활용 판정

| 필요한 증거 | 판정 |
|---|---|
| 세 시드 논문의 동일 원자료·원 실행 패키지 | not found |
| Huang 항공 교란 자료의 다운로드 주소·라이선스 | 확인; 실제 원시 파일 파싱·해시·재생 not found |
| Tianchi 대회의 원시 데이터 및 전체 실행 평가기 | 공식 링크 확인; 현재 파일·권리·검증 실행 not found |
| 항공사 과거 실제 복구 사건 원 로그 | 논문 보고 306건; 원 자료 not found |
| 실제 공지 전후 버전과 수신자 이력, repeated churn의 정답 | not found |
| 공개 제조 물류 시뮬레이터/검사기 | Huawei DPDP 공개 안내 확인; 독립 실행 not found |
| 벤치마크 제약 변경의 성능 왜곡에 관한 연구 | Horváth & Kis 보고 확인; 우리 자체 재현 not found |
| 동적 공개 시드/평가기 | EURO meets NeurIPS 공개 코드·권리 안내 확인; 로컬 실행 not found |
| 정차별 적재와 축하중 사례 | Çalık 등의 기탁 확인; 실제 파일 파싱 및 해 검증 not found |
| 모든 실제 트랙터·트레일러·화물·운전법·생산·공지 이력을 아우르는 하나의 오픈 벤치마크 | not found |
| 동일 29대 실제 성능, 승인 계약의 정확한 허용폭, 최적 F·λ | not found |
| 공개 자료의 알려진 오류 전수 목록 및 모든 라이선스 | not found; 개별 확인된 사항만 위 표에 표시 |

조사자가 선택한 설계: 원본과 파생본의 분리, strict/mutant 음성 대조, 27대 확약+2대 변경 가능 합성 사례, 원점수-평가 장부 분리, 실제 준비시간에 기반한 동결 파라미터 선택, 추가 자료의 우선순위. 이들은 사용자 승인이나 문헌의 권장 수치가 아니다. 실제 원시 자료를 확보하면 버전·크기·라이선스·재현 결과를 보강해야 한다. 본 보고서의 결론은 공개 증거 라이브러리 구축과 반증 시험 명세의 제안이며, X014 정책을 기본 활성화했다는 판정이 아니다.

## 14. 최종 표 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 권고 | 우리 사례에서 바뀌는 것 | 근거 URL |
|---|---|---|
| 1. 교란 원본을 시간순으로 재생 | Huang의 교란 사례를 원본 고정 후 관측 시점 별도 기록. 항공의 복구 비용과 공지 개정을 분리 | https://data.mendeley.com/datasets/g5d94jsbdh/1 ; https://doi.org/10.1016/j.ejor.2021.10.055 |
| 2. 실제 공개 버전이 있는지부터 검사 | 운항 조치와 ETA를 공지 개정과 구별. 미착수 공지 로그가 없으면 먼저 계측 | https://doi.org/10.1016/j.rtbm.2020.100501 ; https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md |
| 3. 공개 공장 물류 실행기를 1차 시험대 사용 | DPDP의 수거·배송·도크·LIFO·현재 목적지 보호와 독립 검사기를 검토 | https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition |
| 4. 제약 완화로 얻은 가짜 개선을 적발 | strict와 명시적 mutant 분리, 도크·법규·장부를 세 팔에서 고정 | https://doi.org/10.1007/s12293-025-00462-6 |
| 5. 미래 정보 차단 및 공통 시드 | 온라인 controller 방식의 관측 시점·난수·시간 제한 봉인 | https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| 6. 정차 후 실물 가능성을 독립 검증 | 트랙터·트레일러·화물·결합·축하중을 분리하고 매 수거/하차/인계마다 재검사 | https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://doi.org/10.1016/j.ejor.2022.08.031 ; https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://github.com/carolinhasse/VRPSDPTW-LDC |
| 7. 생산 착수와 운송 연결의 별도 검증 | 설비 독점 및 선후행 oracle을 이용하되 BOM·공급망을 별도 추가 | https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 8. 국소 복구가 하류 피해를 숨기지 못하도록 | A/B/C 동일 29대에서 고정 계약, 종료 잔존 부족·지각, 원 비용 및 OTIF 비교. 실제 결과 not found | https://doi.org/10.1016/j.cor.2020.104892 ; https://doi.org/10.1287/trsc.2022.1174 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 9. 소스별 권리와 재현 단계 표시 | 공개 URL·실제 취득·라이선스·실행·독립 검증을 다른 상태로 관리하고, 코드 MIT와 데이터 CC BY-NC 및 비공개 원자료를 구분 | https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc/4.0/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://roadef.org/challenge/2009/en/verif.php |
