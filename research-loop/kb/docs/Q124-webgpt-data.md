---
id: Q124-webgpt-data
question_id: Q124
domain: simulation-evaluation
source: webgpt-data
title: 물류 시뮬레이션(디지털 트윈) 타당성 확인 — 현장이 받아들이는 오차
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q124 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q124 보완 연구 — 현실과 대조할 수 있는 물류 시뮬레이션 검증 자산

조사일: 2026-11-29. 조사 방식: 일반 채팅에서 직접 웹 검색, 발행기관·저자·공식 저장소의 공개 자료 확인. Deep Research 미사용.

## 0. 요약 및 총론과의 관계

이 보고서는 기존 Q124 총론(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q124/webgpt.md , 읽은 blob SHA 22480af6311442cb4b30552f69cd4286ba45bfa3)의 방법론·산업 사례를 반복하지 않고, **실제로 가져와서 다시 시험할 수 있는 증거**에 집중한다. 총론에서 다룬 4TU 생산 로그, NIST SMS, 음료 생산 데이터, SMT2020, MIMAC, SimPy, Fischertechnik St.Gallen은 이번 신규 자산 선정에서 제외하였다. 필요한 최소한의 표준·통계 원칙만 재인용한다.

핵심은 다음 다섯 가지다.

1. 실물 관측을 포함한 모바일 로봇 물류 데이터 MoRoOp, 실제 MES 주문·가동 로그, BPI 2019 구매 기록을 서로 다른 목적에 사용한다. MoRoOp는 특히 출고부터 로봇 운행까지의 이벤트 연결을 시험하기 좋지만 실험실 단일 AMR이며 일부 작업시간은 생성값이다. 공장 간 실제 자동차 물류의 대용품으로 부르면 안 된다. 근거: https://arxiv.org/abs/2610.02428 ; https://mdep.smdh.uk/en/dataset/ulster-university--manufacturing-operations-dataset ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/
2. Amazon·LaDe 운송 로그와 EURO–NeurIPS 경진대회는 운송 입력, 정보 시점, 배차 제약 및 블라인드 비교를 시험하는 데 유용하다. 그러나 실제 자동차 공장의 자재 부족이나 생산량까지 관측하지 않는다. 근거: https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://arxiv.org/abs/2306.10675 ; https://proceedings.mlr.press/v220/kool23a.html
3. SimOpt, Simantha, SIMOD/Prosimos, RAWSim-O를 독립 대조 실행기 또는 재현 도구 후보로 사용한다. 동일 가정에 대해 두 구현이 일치하더라도 그것은 현실 타당성의 증명이 아니라 계산·구현 검증이다. 근거: https://github.com/INFORMSJoC/2022.0011 ; https://github.com/usnistgov/simantha ; https://github.com/AutomatedProcessImprovement/Simod ; https://github.com/merschformann/RAWSim-O ; https://doi.org/10.1057/jos.2012.20
4. 공개 자료에서는 크고 반복 가능한 합성 벤치마크와 작지만 실제 관측된 자료를 혼동하기 쉽다. 실제 시험자료의 독립 단위를 주문행, 센서행, 시뮬레이션 반복행이 아닌 주문 문서·로봇-일·사업장-기간 등 발생 구조에 맞게 정한다. 고장 과대표집 및 공유 기준판은 별도의 표본 설계로 관리한다. 근거 및 적용안: https://simopt.readthedocs.io/en/latest/ ; https://online.stat.psu.edu/stat506/Lesson06
5. 해당 OEM의 실제 통합 원장, 외부 검증용 정책 개입 결과 및 일률적인 KPI 허용 오차를 재현할 공개 자료: **not found**. 공개 벤치마크 합격과 OEM 현장 배포 승인을 별개 상태로 기록한다.

### 0.1 적용 조건·증거 분류

프로젝트 내부 00-PROJECT-BRIEF.md(2026-11-28)는 TAKT가 허브, 상류 부품 공장, 조립 공장과 차량을 모의하며 틱이 30초, Leipzig 판이 24,780틱(206.5시간), 동일 시드 짝으로 배차 정책을 비교한다고 설명한다. 종료 미완료 작지의 지각 비용 누락 의심, 재고 내 lot 식별자가 없다는 제한도 기술한다. 01-FACTORY-SIM-BRIEF.md는 주입 고장·AMS 평가를 기술한다. 이러한 내용은 프로젝트 제공 요약이며 독립 검증된 공개 실측 자료가 아니다. 내부 문서의 공개 URL: not found. 판 이름이 실제 OEM을 참조한다는 사실은 그 OEM이 모델을 인증했다는 뜻이 아니다.

본 보고서의 증거 분류(제안):

| 등급 | 자료의 성격 | 허용하는 주장 |
|---|---|---|
| O | 현장에서 관측한 실제 업무 기록 | 기록 범위 내 실측 비교; 기록에 없는 물리량은 주장 불가 |
| L | 물리 실험실 또는 테스트베드 관측 | 해당 장비·실험 조건에서의 측정 비교 |
| H | 실제 자료 기반 가공·생성 입력, 혼합 벤치마크 | 공개 입력·제약에 대한 조건부 성능 |
| S | 합성 또는 다른 시뮬레이터에서 생성한 자료 | 구현·알고리즘·수치적 일관성 |
| R | 코드, 평가 도구, 재현 패키지 | 재현 가능성 및 통계 처리의 검증 |
| P | 이번 보고서가 제안한 설계 | 미실행·미승인. 검증 결과가 아님 |

O/L도 대표 표본인지, 어떤 변수가 실제로 계측됐는지, 결측과 검열이 어떠한지 확인해야 한다. 등급은 데이터 출처에 관한 분류이고 정확도 자체의 보증은 아니다. 여러 등급의 점수를 단순 합산하지 않는다. 방법론 근거: https://doi.org/10.1057/jos.2012.20

접근 상태 표기: 직접 열어 확인한 공식 레코드/문서, 검색에 노출된 공식 레코드의 발췌(직접 열기 실패), 실제 파일 다운로드·실행(이번 연구에서는 미수행)을 구분한다. 공개 페이지의 라이선스와 파일의 실제 라이선스를 혼동하지 않는다. not found는 본 조사 범위에서 확인하지 못했다는 뜻이다.

## 1. 표준을 재현 가능한 검증 계약으로 바꾸기

VDI 3633 Blatt 13의 공식 페이지는 2023-02, 독일어 14쪽의 초안(Draft)으로 표시하며 시뮬레이션 과정의 데이터·모델·결과의 정확성과 적합성 검증을 다룬다. 전문을 구입해 검토하지 않았으며 최종판 전체 문구·표준상의 일률적 수치 한계는 not found. 근거: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation

총론에 있는 절차를 여기서 되풀이하지 않고, 각각을 외부 사람이 실행할 수 있는 다음 산출물에 대응시킨다(P).

| 검증 목적 | 공개 자산 또는 제출 산출물 | 판정 범위 |
|---|---|---|
| 데이터 타당성 | 실제 MES·구매·로봇 로그, 데이터 사전, 원본 해시, 변환 코드 | 시간·분모·연결 키·누락·검열의 적합성 |
| 개념/실행 모델 검증 | 합성 물류 이벤트, 소형 독립 제조 시뮬레이터, 결정론 정답 | 물량 보존, 자원 충돌, 경계 시간, 이벤트 순서 |
| 운영 타당성 | 개발에 사용하지 않은 관측 시계열과 동결한 예측 | 지정 조건에서 처리량, 리드타임, 이용률 및 꼬리 오차 |
| 정책 비교 타당성 | 경진대회의 정보 제한 실행기, 공유 기준판·독립 반복 평가기 | 미래정보 누출과 모형 내 비교 오류를 억제 |
| 실제 정책 효과 | 실제 개입 로그 및 비교 가능한 대조 기간 | 배포 목적에 필요한 반사실 효과; 공개 통합 자료 not found |

절차 원칙의 출처: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://doi.org/10.1057/jos.2012.20 . 각 공개 자산의 구체적 매핑은 이하에서 제안한다.

## 2. 신규 실측·실험 데이터 인벤토리

### 2.1 제조 생산·입고 원장

| ID / 자료·발행 정보 | 규모·관측 내용 | 획득 및 라이선스 | 제한과 검증 가능 범위 |
|---|---|---|---|
| D01 Oladipupo (Dipo) Olaitan, Simulation Input Data, Mendeley Data v2, 2018 | 실제 다품종 제조의 4개월, 생산된 품목 18,782개, 도착·공정 단계·필요 처리시간·인원 및 근무시간 자료 | 공식 레코드 Download All; CC BY 4.0. https://data.mendeley.com/datasets/mfw36tn9xy/2 ; https://doi.org/10.17632/mfw36tn9xy.2 | 입력 모델과 근무 캘린더 재현에 적합. 완료된 품목 선택에 따른 미완료 누락 가능성, required processing time과 실제 실측 처리시간 구분 필요. 실제 큐·도크·트럭·완료시각의 독립 정답, 누락률, 파일 크기, 동반 검증 논문 not found. |
| D02 SMDH Data Science Team, Manufacturing Operations Dataset, 2026-02-20, Manufacturing Data Exchange Platform | 익명 MES 자료: 제품 cycle, unit-level cycle/downtime, 주문 및 stoppage 자료. 공개 설명상 주문의 81%가 open 상태 | 레코드에서 4 CSV 확인: product_cycle_anonymised.csv, df_unit_level_cycle_downtime_anonymised.csv, order_analysis_anonymised.csv, stoppage_all_anonymised.csv. 라이선스 표시 Other (Non-Commercial). https://mdep.smdh.uk/en/dataset/ulster-university--manufacturing-operations-dataset | 주문·정지·cycle·납기 분모 점검. 공개 설명에 음수 duration 등 시각 오류 및 downtime 결측 해석 주의가 있음. 직접 열기 502, 공식 검색 발췌 수준. 정확한 행 수·바이트·수집 기간·실제 이용률 분모·재배포 약관 전문 not found. |
| D03 Boudewijn van Dongen, BPI Challenge 2019, 4TU ResearchData/ICPM 2019 | 실제 구매 프로세스 2018년 기록, 76,349 구매 문서, 251,734 품목(case), 1,595,923 이벤트, 42 활동, 627 사용자. 60개 자회사로 구성된 그룹의 자료이며 모든 자회사 표본을 보장하지 않음 | CC BY 4.0. 주최자 페이지 기준 raw 694 MB, zip 17 MB, CSV 38 MB. https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; https://data.4tu.nl/articles/_/12715853/1 | 구매 주문행, 입고 기록, 송장 간 연결과 순서 검증. 물리적 도착시각·도크 대기·트럭 위치·라인 정지 정답 not found. 실제 데이터를 활용한 공개 프로세스 마이닝 경진대회이지 생산 시뮬레이터 정확도 대회는 아님. |

D01의 18,782는 실제 제품 기록 수이지 독립 공장 수나 독립 일 수가 아니다. 데이터에서 실제 완료 타임스탬프를 확인하기 전에는 그 수를 처리량이나 실측 리드타임 정답으로 쓰지 않는다. v1과 v2 또한 별개 모집단이라는 증거가 없다. 출처: https://data.mendeley.com/datasets/mfw36tn9xy/2

D02는 TAKT 종료 절단 문제와 특히 관련성이 높다. open 주문 81%라는 수치 자체는 공급망의 지각률이 아니다. 주문의 due와 관측 종료시점, release, 남은 수량이 필요하다. 실제 지각률은 자료를 내려받아 분모를 구성하기 전 not found이다. 비상업 라이선스 자료를 제품에 내장하거나 상업적 학습·검증에 이용하려면 약관 확인 또는 별도 허락을 받는다. 분석 코드의 라이선스는 원 데이터의 제한을 없애지 않는다. 출처: https://mdep.smdh.uk/en/dataset/ulster-university--manufacturing-operations-dataset

D03에서는 물품 입고와 송장의 일치 방식이 다른 네 가지 구매 처리 유형, 사용자 식별값의 공백/NONE, 익명화된 금액 및 자유 텍스트가 존재한다. 구매 문서 한 건의 여러 품목·여러 입고 활동을 독립 관측으로 세면 안 된다. CSV 변환에서 인용부호 및 구분자 처리, 사용자 ID 누락, 동일 품목의 여러 입고·송장 이벤트 연결을 먼저 검증한다. 금액은 익명화되어 있어 실제 비용 단가를 복원했다고 주장할 수 없다. 출처: https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/

**TAKT용 재현 과제(P):** D03에서 구매 문서 ID, 품목 ID, 활동, 기록시간의 다중 관계를 보존한 별도 어댑터를 만든다. 이벤트의 중복 제거는 동일 업무 이벤트의 실제 중복인지 확인한 뒤 적용한다. 단순 join으로 입고량이 여러 번 합산되는 경우를 의도적으로 만들어 실패하는지 확인한다. TAKT 재고가 lot identity를 보존하지 않는 현재 범위에서는 SKU/수량과 이벤트 원장 검증까지만 허용한다. BPI의 입고 기록 시각을 도크 도착 시각으로 매핑하는 것은 금지한다. 출처 및 데이터 구조: https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1

### 2.2 물리적 물류 실험과 실제 창고 계측

#### D04 — MoRoOp (Mobile Robot Operations)

Jan-Felix Klein, Yongkuk Jeong, 2026, MoRoOp, arXiv preprint(동료평가 완료 여부 not found). 논문 본문과 데이터 카드에서 실험 설계·구성·누락 조건을 확인했다. 출처: https://arxiv.org/abs/2610.02428 ; https://doi.org/10.71775/kth.vx0cq-w7h93 ; https://huggingface.co/datasets/Self-Organizing-Production-Logistics/MoRoOp

| 항목 | 공개 설명 |
|---|---|
| 대상 | 물류 실험 환경의 실제 AMR 한 대, 작업 생성 및 수행·dispatch·로봇 상태 관측 |
| 기간 | 2026-07-27~31, 5일에 걸친 9개 8시간 교대, 총 72시간 |
| 업무 | 1,382 jobs, 4,815 operations, 19,352 dispatch events |
| 계측 | 140,386 raw robot-state observations, 1 Hz 조회와 상태 변경 기록 방식 때문에 관측 간격이 일정하지 않음 |
| 교대별 업무량 | 포함된 교대에서 148~156 jobs |
| 데이터 | jobs, operations, dispatch events, raw 및 clean robot telemetry, kit 정의 등의 Parquet |
| 배포 | KTH 아카이브 v1.0.1; Hugging Face 카드 CC BY 4.0, 26.8 MB 표시. 카드의 행 수 303,450은 여러 테이블(원시·정제 포함) 합계이지 독립 관측 수가 아님 |
| 코드 | 논문에 그림 재현용 코드 아카이브 v1.0.0 언급. 코드의 독립 라이선스·전 파일 체크섬 not found |

모든 수치의 출처: https://arxiv.org/abs/2610.02428 ; https://huggingface.co/datasets/Self-Organizing-Production-Logistics/MoRoOp . KTH DOI 직접 열기는 캐시 오류가 있었으므로 버전과 실제 내려받은 파일은 실행 때 재확인해야 한다.

**알려진 문제(중요):** 2026-07-30 저녁 교대의 121개 job은 빈 상자 보충 작업의 타임아웃 이후 보충 작업이 더 생성되지 않은 오류로 논문의 분석 데이터에서 제외되었다. 정상적인 물리적 막힘은 남겼다고 저자가 설명한다. 위치 오류·비현실적 관측치를 제거한 clean 자료가 원본과 함께 제공된다. 일부 스테이션의 처리시간은 작업자가 실제 수행한 생산 공정의 시간 측정치가 아니라 생성된 대기시간이다. 따라서 AMR의 실제 운행·정지·업무 수행 시계열과 인공 처리·수요 생성을 구분한다. 근거: https://arxiv.org/abs/2610.02428

이 자산을 선정한 이유는 하나의 실험에서 주문→업무→배차→물리 장비 상태의 연결을 검증할 수 있기 때문이다. 검증 가능: 로봇 단일 자원 큐, 실제 job release 및 완료가 제공되는 구간의 리드타임, 배차 이벤트 대응, 상태 이용률, 결측 민감도. 검증 불가: 여러 AMR의 상호 혼잡, 외부 공장 간 화물차 법적 운행·하역, OEM의 공정 수율 및 결품 정지, 다른 배차 정책의 실제 반사실 효과. 실험실 한 대의 결과가 자동차 물류 전체를 대표한다는 근거: not found.

#### D05 — SPARL3 / 실제 물류 창고 팔레트 활동

Brandt, Kuhlmann, Krooß, Foot, Kandemir, Dieckhöfer, 2026, Zenodo v3. 공식 레코드 https://zenodo.org/records/16636916 ; https://doi.org/10.5281/zenodo.16636916 ; 연구 코드 후보 https://github.com/Herms-F/pal2sim_etfa_2026

- 규모: 5.4 GB, Rhenus 창고의 실제 기록 4개. 공개 레코드 설명상 가속도/각속도 센서는 1600/2000 Hz, 기압 센서 10 Hz, 시간 정렬 비디오를 사람이 라벨링. 단일·다중 활동 라벨이 있음.
- 획득: Zenodo 파일 목록과 코드 저장소. 표시된 데이터·코드 라이선스 전문은 이번 확인에서 not found. 사용·재배포 전에 확인 필요.
- 알려진 제한: 한 명의 영상 주석에 의존하는 자료이며 복수 독립 판독자 일치도, 실제 물류 흐름 전체 커버리지 및 검증용 신규 녹화분 not found. 센서 윈도 수를 독립 표본 수로 세지 않는다.
- TAKT 시험(P): 원래 시간 해상도의 이동·정지·활동 지속시간과 30초 틱 변환 결과를 대조한다. 틱 경계를 이동시켜 짧은 정지와 작업의 검출 민감도를 비교한다. 실제 네 기록은 현장 활동 인식의 작은 표본이지 전체 창고 운영 모집단이 아니다.

수치와 자료 설명의 출처는 위 공식 Zenodo 레코드. 파일 원본 실행·영상 수동 재판독은 하지 않았다.

#### D06 — 항만 반출 물류 후보(접근 미확정)

Wei Jia, Song RongJia, Ouyang Chun, Cui Weiping, 2026, 항만 cargo pickup IoT/object-centric event 자료, Zenodo https://zenodo.org/records/22019684 . 발행기관 검색 발췌상 18.9 MB; CargoPickup_IoT.sqlite 7.2 MB, TruckGPSRecord.csv 2.4 MB 및 강우·적외선·사일로·중량 관련 자료. 직접 열기는 캐시 오류. 실제 물류 트럭 GPS와 여러 센서 객체를 연결하는 후보로 기록하되 정확한 관측 기간, 표본 수, 라이선스, 결함, 실제 도크 진입/하역 완료 필드 및 시계 동기화는 not found. 현재 상태는 사용 가능 확정이 아니라 추가 확인 대상이다. 확인되지 않은 도크 지연이나 이용률을 이 데이터에서 읽을 수 있다고 주장하지 않는다.

## 3. 실제 기록 기반 외부 운송 벤치마크 및 경진대회

### D07 — Amazon Last Mile Routing Research Challenge

Daniel Merchán, Jatin Arora, Julian Pachon, Karthik C. Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek, 온라인 2022/권호 2024, Transportation Science 58(1), 논문 https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 ; 공개 데이터 https://registry.opendata.aws/amazon-last-mile-challenges/ ; 주최자 https://routingchallenge.mit.edu/about-the-challenge/ ; 데이터 구조 https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md

| 구분 | 확인 내용 |
|---|---|
| 실제 기반 입력 | 2018년 미국 5개 대도시권, 총 9,184개 배송 route |
| 대회 분할 | train 6,112 routes, evaluation 3,072 routes; 최종 제출 45건 |
| 논문의 P10~P90 | stop 수 105~186, package 수 197~278, 총 route 시간 7.1~9.1h(평균 8.1h) |
| 접근 | 공개 AWS S3. 계정 없이 목록 확인: aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/ |
| 약관 | 데이터 CC BY-NC 4.0, 비상업 제한. 주최자의 코드 제출 라이선스 요구와 데이터 라이선스는 별개; rc-cli 구체 버전의 라이선스는 not found |
| 알려진 제약 | 익명화 위치·ID, route quality 분류, 선택된 역사 route. travel-time matrix는 과거 정보를 이용한 추정이고 planned service time은 실제 stop별 GPS 체류시간의 정답과 다르다. |

수치의 원천은 위 Transportation Science 논문 및 공식 저장소. 명령 예시는 공개 데이터 목록을 확인하는 방법이며 실제 실행하지 않았다. 파일을 가져올 경우 별도 폴더에서 aws s3 sync --no-sign-request s3://amazon-last-mile-challenges/ ./almrrc/ 로 전체 다운로드를 검토하고, 크기·약관·선택 파일을 먼저 확인한다. 전체 바이트 수 not found.

검증 가능: route 입력 파싱, 시간행렬의 방향별 처리, stop 순서, 공개 점수 재현, 경로 품질에 대한 역사적 일치도. 검증 불가: 자동차 부품 운송의 정확한 하역시간, 법정 휴식·대형 트럭 운행, JIT/JIS 결품 효과, 연료 소비의 실제 인과적 절감. 논문의 7.1~9.1h는 **관측 대상 route 길이 분포**이지 시뮬레이터의 허용 예측 오차가 아니다.

D07은 공개 대회가 끝나 test label까지 알려진 경우라는 점도 중요하다. 기존 평가 집합을 반복 사용하면 더 이상 독립적인 신선한 평가가 아니다(P). 데이터 버전을 고정한 뒤 새로운 station/date/city 그룹으로 미사용 holdout을 마련한다. 실제 미사용 여부를 증명할 내부 개발 이력은 not found. 근거: https://routingchallenge.mit.edu/about-the-challenge/ ; https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173

### D08 — LaDe: 산업 규모 last-mile pickup/delivery

Lixia Wu 외, 2023 preprint, 2024 ACM KDD 공개 논문, https://arxiv.org/abs/2306.10675 ; https://doi.org/10.1145/3637528.3671548 ; 저자 코드 https://github.com/wenhaomin/LaDe

- 규모: 약 1,067.7만 package, 약 2.1만 courier, 6개월의 실제 pickup/delivery 관련 기록(논문 설명). 
- 획득: pickup과 delivery를 별도 카드에서 가져온다. https://huggingface.co/datasets/Cainiao-AI/LaDe-P ; https://huggingface.co/datasets/Cainiao-AI/LaDe-D . 카드의 라이선스 표시는 모두 Apache 2.0. 실제 이용 전 해당 revision의 라이선스 문구 및 제3자 제한을 확인한다.
- 알려진 문제: 통합 카드 https://huggingface.co/datasets/Cainiao-AI/LaDe 의 데이터 뷰어에서 DatasetGenerationCastError가 표시되며 서로 다른 스키마를 통째로 캐스팅하는 것은 신뢰할 수 없다. 두 테이블을 따로 처리한다. GPS/시간 필드 결측과 시간 형식·연도·시간대의 일관성은 파일 검증 단계에서 조사한다. 정확한 누락률·전 파일 바이트 수 not found.
- 검증 가능: 배송 요청·완료·courier 궤적 계열의 시간 차이, 지역/일별 수요 변동, 대규모 이벤트 추적의 처리 성능, 실제 이동 관련 특징의 외부 비교.
- 검증 불가: 공장 자재 수량·BOM·조립 시작 및 결품의 관계, 실제 대형 트럭 이용률과 정책 인과 효과. 약 1,067만 package가 독립 운전자·독립 공장을 뜻하지 않는다.

실행 제안(P): courier-day 전체를 독립 단위 후보로 하고 동일 도시·스테이션·날짜의 공통 충격을 고려한다. 다른 도시/미래 기간에 대한 홀드아웃은 업무 분포가 달라지는 전이 시험으로 별도 기록한다. 패키지별 무작위 분할은 동일 courier의 인접 업무가 양쪽에 섞일 수 있으므로 피한다. 근거(자료 구조): https://arxiv.org/abs/2306.10675

### B01 — EURO Meets NeurIPS 2022 Vehicle Routing Competition

Wouter Kool, Laurens Bliek, Diego Numeroso, Yingqian Zhang, Tim Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho, NeurIPS 2022 competition, PMLR 220(2023 공개), https://proceedings.mlr.press/v220/kool23a.html ; 실행 저장소 https://github.com/ortec/euro-neurips-vrp-2022-quickstart

ORTEC의 실제 자료 기반 정적 VRPTW 인스턴스와 동적으로 생성하는 주문을 사용한다. 50개 이상 팀 참여가 논문에 보고된다. 정적 실제 기반 인스턴스와 동적 합성 주문은 별도 근거 등급 H/S다. quickstart에는 controller, 동적 환경, HGS-VRPTW 기준 솔버, 예제 인스턴스가 있다. 코드 MIT, 데이터 CC BY-NC 4.0. 정확한 현재 전체 인스턴스 수·바이트 수는 not found. 출처: https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart

공식 저장소의 실행 방식을 참고한 예:

    git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart
    # README에 따라 의존성 및 기준 솔버 빌드
    python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh

동적 환경에는 instance_seed, 정적 모드에는 static 옵션이 제공된다. 정확한 인자 및 호스트 환경은 고정 revision의 README에서 확인한다. 5초는 예시 실행 예산이며 공장의 실제 판단시간 표준이 아니다. 실제로 위 코드를 빌드·실행하지 않았다.

TAKT에 직접 옮길 것은 최적화 알고리즘보다 **환경과 정책의 경계**이다. 정책은 reset/step으로 공개된 주문과 당시 상태만 받고, 미래 주문은 환경에 남긴다. 같은 관측 prefix를 가진 두 시나리오에 미래 주문만 다르게 설정하고, 정책의 난수를 고정했을 때 그 prefix까지 행동이 같아야 한다(P). 실제 대회 점수와 TAKT 비용은 각자 다른 목적함수이므로 수치 합산을 하지 않는다. 비교 솔버가 더 좋은 route를 구해도 그것은 합성 환경 내 정책 개선이며 실제 공장 정책 효과는 not found.

### B02 — 컨테이너 물류 및 공장 출하의 생성 데이터

| 자료 | 크기·획득·라이선스 | 정확히 검증 가능한 것 / 불가능한 것 |
|---|---|---|
| Knopp, Graves, 2023, Container Logistics OCEL, RWTH/Zenodo v2 | 공개 레코드 38.3 MB, JSON 10.2 MB, SQLite 16.1 MB, XML 12.0 MB, CPN zip 약 30.6 kB와 notebook. https://zenodo.org/records/8428084 . 라이선스 전문 및 객체/이벤트 정확한 개수 not found. | CPN으로 생성한 인공 자료. 주문·컨테이너·활동 다중 연결의 중복 join 검증. 실제 항만 처리시간·공장별 생산량 오차는 검증 불가. |
| Horodek, Grzesiak, Nadolny, 2026, RepOD v2 | FlexSim 2026에서 생성한 Schneider Electric Elda 현장 기반 완제품 출하 운송 로그. 공개 발행 메타데이터 CC BY 4.0. https://doi.org/10.18150/0OSXEQ ; https://repod.icm.edu.pl/dataset.xhtml?persistentId=doi%3A10.18150%2F0OSXEQ . 직접 열기 캐시 오류, 파일 크기·행 수·실행 가능한 원모델 not found. | 다른 모델의 로그 파싱, 출하구역 흐름 및 집계 테스트 후보. 실제 시설을 본떠 모의한 것이므로 실측 결과라는 주장 금지. 실제와의 비교 원장 및 오차 not found. 데이터 라이선스가 FlexSim 소프트웨어 사용권을 의미하지 않는다. |

두 자료는 프로젝트의 실제 공장 이름을 사용하는 판과 유사한 위험을 잘 보여준다. 산업 현장 기반이라는 설명과 실제 관측 결과라는 설명을 분리한다(P). 출처는 위 아카이브.

## 4. 재현 가능한 데이터 결함 벤치마크

### D09 — IoT 이벤트 로그 + 결함 주입 패키지

Lukas Malburg, Julian Grüger, Ralph Bergmann, 2022, An IoT-Enriched Event Log for Process Mining in Smart Factories, https://arxiv.org/abs/2209.02702 . 기존 Zenodo 아카이브 https://zenodo.org/records/7795547 은 이전 배포본으로 표시되며 약 1.9 GB(정제 자료 1.1 GB, 원래 데이터 품질 이슈 자료 845.5 MB 등), CC BY 4.0 표시를 확인했다. 이후 Figshare 주소 https://figshare.com/articles/dataset/Dataset_An_IoT-Enriched_Event_Log_for_Process_Mining_in_Smart_Factories/20130794 ; https://doi.org/10.6084/m9.figshare.20130794 직접 열기는 403으로 현재 버전의 파일과 라이선스 전문은 not found. 이전 라이선스를 새 버전에 자동 적용하지 않는다.

Grüger, Schultheis, Malburg, Bertrand, 2025, 데이터 품질 이슈 주입 패키지: https://zenodo.org/records/15487019 ; 코드 https://gitlab.rlp.net/procake/publications/procake-data-quality-issues . 약 82.8 MB, 센서값 누락, 센서 자체 누락, 시간 이동의 인공 결함 자료 세 종류와 변경 CSV가 제공된다고 레코드가 설명한다. 데이터 및 해당 코드 버전의 라이선스 전문 not found. 관련 데이터 품질 연구 Grüger, Malburg, Bergmann, 2023, it – Information Technology, https://www.dfki.de/en/web/research/projects-and-publications/publication/13307

**검증 가능한 것(P):** 정상 원장과 오염 원장의 차이를 원인 라벨과 짝지어 AMS의 입력 정합성 탐지, 이벤트 복원, 시계 정렬, 강건성을 시험한다. 실제 물리 고장 발생 비중, 실제 조치 성공률, 설비 정지 원인 정확도는 이 데이터로 검증할 수 없다. 이 데이터에서의 결함은 관측 계측층의 오류와 실제 설비 물리적 고장을 구별하기 위한 것이다.

- 원본–오염본은 같은 원장에 기반하므로 서로 독립 표본이 아니다.
- 변경 CSV는 평가용 정답으로만 사용한다.
- 데이터 품질 검증의 정상 동작 대조군과 실제 결함 탐지 대조군을 분리한다.
- 표본 분할은 동일 원본에 대한 모든 변형을 동일 fold에 둔다. 원본 로그 수가 부족하면 독립 일반화 결과는 not found로 남긴다.

정의(P): TP = 실제 주입된 결함 단위 중 검출된 수, FP = 정상 단위 중 잘못 검출된 수, FN = 실제 주입 단위 중 미검출 수. 각 결함의 단위를 사전에 sensor-time interval 또는 event로 고정한다.

$$
Precision=\frac{TP}{TP+FP},\quad Recall=\frac{TP}{TP+FN},\quad F_1=\frac{2TP}{2TP+FP+FN}.
$$

0 분모는 NA로 기록하고 포함된 정상 구간의 길이 및 건수를 함께 제공한다. 시간 이동 검출은 추정 이동량과 주입 정답의 절대차 [s]를 추가한다. 집계된 표본 단위는 원본 로그 또는 독립 실험 블록이다. 이 평가식은 제안한 벤치마크 채점 계약이며 해당 저자들의 물리 고장 검증 결과가 아니다. 자료 근거: https://zenodo.org/records/15487019

## 5. 오픈소스 대조 실행기와 통계 재현 패키지

### 5.1 가져올 자산과 범위

| ID / 도구·문헌 | 접근 및 라이선스 | 크기/구성 | 검증 가능 / 한계 |
|---|---|---|---|
| R01 Simantha, Mehdi Dadfarnia, Serghei Drozdov, Michael Hoffman, NIST software, 2022, v1.0.0 | https://www.nist.gov/services-resources/software/simantha-simulation-manufacturing ; https://github.com/usnistgov/simantha . NIST 미국 내 public domain; 안내된 무상 사용·복제·수정·배포 허용문 및 고지·면책 준수 | Source, Machine, Buffer, Sink, Maintainer의 5개 기본 객체; 유한 buffer 제조라인, degradation/maintenance, 병렬 반복. 정확한 파일 바이트/테스트 수 not found | 유한 버퍼·생산량·보전·정비 정책 대조. 공장 간 도로·트럭·실제 고객 주문 및 OEM 정확도 보증 불가. |
| R02 RAWSim-O, Merschformann, Xie, Li, 2018, Logistics Research 11(1), https://doi.org/10.23773/2018_8 | https://github.com/merschformann/RAWSim-O . GPLv3 또는 이후 버전. Visual Studio 솔루션 및 예제, 일부 도구 Gnuplot 등 별도 요구 | 로봇 창고·이동 경로·업무 할당의 모의 환경. 현 버전 인스턴스 수/바이트 not found | 복수 이동자원 충돌·창고 제약의 독립 모형 시험. 실제 창고·OEM 관측 정답 없음. 제품에 코드 결합 전 GPL 및 제3자 고지 검토. |
| R03 SimOpt, David J. Eckman, Shane G. Henderson, Sara Shashaani, 2023, INFORMS Journal on Computing 35(2), 495–508, https://doi.org/10.1287/ijoc.2023.1273 | MIT 코드: https://github.com/simopt-admin/simopt ; 논문 재현본 https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.5281/zenodo.7468744 | 문제/솔버 구분, 반복·난수 substream·후평가·bootstrap 등 평가 기반. 현재 문제 수/아카이브 바이트 not found | 비교 실험 재현과 통계 단위 검증. 솔버 간 내부 성능이지 현장 유효성 아님. |
| R04 SIMOD/Prosimos, Camargo, Dumas, González-Rojas, 2020, Decision Support Systems 134, 113284, https://doi.org/10.1016/j.dss.2020.113284 ; 2025 SoftwareX v5.1.5, https://doi.org/10.1016/j.softx.2025.102157 | Apache 2.0 코드 https://github.com/ElsevierSoftwareX/SOFTX-D-24-00535 ; https://github.com/AutomatedProcessImprovement/Simod ; https://simod.readthedocs.io/en/latest/ | 이벤트 로그에서 모델 생성·시뮬레이션, CSV 및 설정, BPMN 등. 정확한 코드 바이트·현 버전 지원 모든 필드 not found | 업무 trace와 리드타임 분포 생성 대조. 개별 물리 물류·재고 제약 검증 불가. |
| R05 2022 CAiSE 재현 패키지, Camargo, Dumas, González-Rojas | https://doi.org/10.1007/978-3-031-07472-1_4 ; https://zenodo.org/records/5734443 | v0.0.3 282.8 MB ZIP, MD5 b445b97d2274076b9a7d165da2b0e9a5; 분할·전체 로그, 모델 및 결과 | 실험 분할과 cycle-time·시간분포 거리 계산 재현. 아카이브 통일 라이선스 및 로그별 재배포 조건 not found. 코드 라이선스를 데이터에 전용 금지. |

표의 구성·라이선스는 공식 소프트웨어 및 저장소의 공개 설명 범위에 한한다. 정확한 릴리스 SHA를 기록하는 작업은 실제 내려받을 때 해야 한다. 버전을 고정하지 않고 최신 main에서 논문 재현을 했다고 쓰지 않는다.

### 5.2 R03 SimOpt — 공유 기준판과 독립 반복의 시험대

SimOpt 문서 https://simopt.readthedocs.io/en/latest/ 는 실험 문제와 솔버의 평가, MRG32k3a 난수 스트림·substream·subsubstream, 공통 난수와 postreplication, bootstrap 기반 비교를 다룬다. 논문 패키지의 재현본과 개발 저장소는 구별한다. 테스트 문서 https://simopt.readthedocs.io/en/latest/development/testing.html 의 회귀 테스트는 결과 변경을 발견하는 장치이며 변경이 항상 모델 결함이라는 뜻은 아니다.

TAKT 이식안(P):

- scenario/episode ID, seed, arm, 외생 process stream ID를 분리한다.
- 공통 난수는 같은 외생 환경을 구성하는 데 쓰고, 대안 정책이 조건 분기를 달리하면서 난수 호출 순서가 바뀌어도 별도 외생 스트림은 일치시킨다.
- 솔버/정책 선택 시 사용한 평가와 최종 별도 재평가를 구분한다. 하나의 기준판 A를 B/C 후보 모두에 재사용하면 A의 값을 두 번 관측한 것으로 취급하지 않는다.
- bootstrap에서 공유 A와 모든 후보 결과의 벡터를 통째로 재표집한다. 새 실제 episode가 없으면 CI는 시뮬레이션 조건부 오차일 뿐 현실 모집단 불확실성이 아니다.

독립 실제 episode i 및 같은 환경 내 난수 반복 r에 대한 비용을 $C_{air}$ [비용 단위/episode]로 정의한다. arm $a\in\{A,B,C\}$, 작을수록 좋다. 절감:

$$
D_{Bir}=C_{Air}-C_{Bir},\qquad D_{Cir}=C_{Air}-C_{Cir}.
$$

공유 기준판에 의한 공분산의 항등식:

$$
\operatorname{Cov}(D_B,D_C)=\operatorname{Var}(C_A)-\operatorname{Cov}(C_A,C_C)-\operatorname{Cov}(C_A,C_B)+\operatorname{Cov}(C_B,C_C).
$$

공분산 단위는 비용 단위의 제곱이다. 공유 A를 가졌다는 이유만으로 이 값이 항상 양수라는 주장은 하지 않는다. 후보 비교 $D_B-D_C=C_C-C_B$에서는 기준판이 대수적으로 소거된다. 여러 후보를 시도하고 최댓값만 발표하면 후보 선택과 최종 검증을 분리해야 한다(P).

단일 목표 조건에서 $R_i$회 시드 평균 $\bar D_i=\sum_{r=1}^{R_i}D_{Bir}/R_i$를 만든다. 독립 episode $n$개가 동일 가중의 목표 모집단 표본이면,

$$
\hat\Delta=\frac1n\sum_{i=1}^n\bar D_i,\quad
s_D^2=\frac{\sum_i(\bar D_i-\hat\Delta)^2}{n-1},\quad
CI_{1-\alpha}=\hat\Delta\pm t_{n-1,1-\alpha/2}\frac{s_D}{\sqrt n}.
$$

동일 분포·독립 블록 또는 적절한 근사 조건에서의 기본 식이다. $n$은 실제 독립 episode 수이며 센서행, 시드×주문, 비교 팔 수가 아니다. n=1의 경우 실제 모집단 평균 CI는 not found로 두고 해당 관측 조건의 시드 변동만 보고한다. 불균등 표본·시간 의존·공통 충격이 있으면 적절한 계층/블록 방법을 선택한다. 출처(평가 재현 및 공통 난수): https://doi.org/10.1287/ijoc.2023.1273 ; https://simopt.readthedocs.io/en/latest/ ; 반복 출력 통계: https://www.informs-sim.org/wsc23papers/124.pdf

#### 희귀 고장 층을 과대표집한 경우

고장 또는 운영 조건 층을 $h=1,\ldots,H$라 하고 실제 배포 확률 $p_h$, 층별 독립 episode 수 $n_h$, 평균 절감 $\bar D_h$, 표본분산 $s_h^2$를 사용한다. $p_h\ge0$, $\sum_h p_h=1$이다.

$$
\hat\Delta_{\mathrm{deployment}}=\sum_h p_h\bar D_h,\quad
\widehat{\operatorname{Var}}(\hat\Delta_{\mathrm{deployment}})=\sum_h p_h^2\frac{s_h^2}{n_h}.
$$

두 번째 식은 고정된 가중치와 층별 독립 표본일 때이다. 동일 실제 기준 episode에 여러 원인 변형을 적용하면 이 분산식을 그대로 쓸 수 없다. 원본 episode의 모든 변형을 통째로 묶어 재표집하며, 가중치 자체가 추정된 경우 그 불확실성도 반영한다. 출처: https://online.stat.psu.edu/stat506/Lesson06 ; https://simopt.readthedocs.io/en/latest/

예를 들어 정상과 희귀 고장에 동일 수의 합성 사례를 배정해 얻은 평균은 두 층 균등 벤치마크 평균이다. 실제 고장 빈도나 정상 상태 비중의 추정치가 없으면 배포 가중 평균은 not found이다. 가중치가 전혀 없을 때 고정된 층별 점 추정치가 만드는 혼합 평균은 $\min_h\bar D_h$와 $\max_h\bar D_h$ 사이에 있을 뿐이며 이 범위는 CI가 아니다. 실제 층 빈도는 독립적인 운영 원장에서 추정하고, 고장 주입 데이터에서 추정하지 않는다(P).

### 5.3 R05 — 공개 재현 패키지에서 배울 평가 설계

Camargo, Dumas, González-Rojas, 2022, CAiSE, LNCS 13295, 55–71, https://doi.org/10.1007/978-3-031-07472-1_4 ; Zenodo https://zenodo.org/records/5734443 . 원문은 여러 업무 시뮬레이션 모델의 평가를 위해 시간에 따른 데이터 분할, 예측 로그 생성 및 cycle-time·시간 분포 비교를 사용한다.

- 전체 로그의 앞 80%를 train-validation, 뒤 20%를 test로 배정하고 train-validation의 앞 80%를 training에 사용한다는 설계는 전체 기준 64/16/20의 시간 순서 분할이다.
- 9개 로그(공개·비공개·합성 포함), 4가지 모델(SIMOD, LSTM, GAN, DSIM), 모델당 5개 반복 예측 로그를 사용한다. 테스트 로그와 동일한 case 수를 생성한 비교다.
- DSIM은 cycle-time MAE 비교에서 큰 로그 4개 중 3개, 작은 로그 5개 중 3개에서 LSTM 및 Simod 대비 우수한 결과를 보였다고 논문이 보고한다. EMD에서 Simod보다 9개 중 6개에서 낮고 추가 2개에서 비슷한 결과라는 보고도 있다. 이는 우세한 로그 수이지 현장 허용 오차가 아니다.
- 논문 표의 개별 MAE 수치를 이번 접근 범위에서 완전히 확인하지 못했다. 처리량·자원 이용률의 보편 합격 범위 및 자동차 물류로의 수치 전이 근거 not found.

위 숫자의 원천은 CAiSE 논문. 이 패키지는 예측 로그의 시간적 유사성을 검사한다는 점에서 재사용할 가치가 있지만, 테스트와 동일 case 수를 생성하는 설계만으로 고정 기간 내 실제 처리량을 예측한 것으로 인정할 수는 없다(P).

같은 case ID에 대해 실제·예측 완료가 대응되는 경우:

$$
MAE_{LT}=\frac{1}{n}\sum_{j=1}^n |\hat L_j-L_j|.
$$

$L_j$는 실제 case j의 release→complete 시간 [h], $\hat L_j$는 예측, n은 대응 가능한 case 수이다. 독립 표본 수와 n은 다를 수 있다. 대응 ID가 없는 동수 로그의 경우 논문에서 최소 비용 매칭을 이용한다. 예를 들어 n개 대 n개의 소요시간 집합이면

$$
MAE_{\mathrm{match}}=\min_{\sigma\in S_n}\frac1n\sum_{j=1}^n |L_j-\hat L_{\sigma(j)}|.
$$

$\sigma$는 일대일 순열이다. 이 값이 작더라도 특정 주문의 정확성·총 완료 건수·개별 병목을 보장하지 않는다. 따라서 분포를 검증한 결과를 개별 작업 정확도로 승격하지 않는다.

독립 구현에서 사용할 수 있는 1차 Wasserstein 거리의 등간격 히스토그램 식(P, 논문의 정규화된 EMD와 동일하다고 가정하지 않음):

$$
W_1=\Delta x\sum_{k=1}^{K-1}\left|\sum_{j=1}^k(p_j-q_j)\right|.
$$

$\Delta x$는 bin 간격 [h], $p_j,q_j$는 각각 합이 1인 실측/예측 확률, K는 bin 수. $W_1$ 단위는 h이다. 양쪽 합을 정규화하기 전 실제 완료량도 별도 보고한다. 분포 거리와 고정 기간 완료량 오차를 동시에 평가하는 것이 TAKT 설계 제안이다. 근거(시간분포·매칭을 사용한 재현 패키지): https://doi.org/10.1007/978-3-031-07472-1_4

## 6. (a) 의사결정 시점과 (b) KPI 계산 계약

여기서는 외부 자료의 **검증 가능한 분모와 시점**을 명세한다. 표는 데이터 사용 범위를 넘어 실제 현장 정보가 존재한다고 가정하지 않는다. 아래 수식은 외부 원장에 적용할 본 보고서의 제안이며 VDI 문구를 복제한 것이 아니다. 출처(자료 구조 및 적용 목적): https://arxiv.org/abs/2610.02428 ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://doi.org/10.1057/jos.2012.20

### 6.1 정보 계약

시각 t에 정책이 볼 수 있는 정보는 $\mathcal I_t=\{e: t_{\mathrm{event}}(e)\le t,\ t_{\mathrm{available}}(e)\le t\}$로 정의한다. 실제로 예고된 계획은 해당 계획의 발행 시점과 버전을 사용하므로 미래 예정 시각을 포함할 수 있으나 사후 수정 또는 미래 실측은 제외한다. 행동 $a_t=\pi(\mathcal I_t,\xi_t)$, $\xi_t$는 정책 내부 난수이다. 공개 로그에 시스템 수신 시각이 없다면 $t_{\mathrm{available}}$은 not found; 발생시각에 즉시 관측된다는 가정은 별도 기록한다.

| 자료 | 결정 시 사용 가능한 정보 후보 | 금지/미확인 |
|---|---|---|
| MoRoOp | 해당 시점까지 release된 job, 장비의 마지막 유효 관측, 이전 배차 | 완료·사후 clean 수정·미래 refill 여부, 수신 지연 미확인 |
| EURO–NeurIPS | controller가 공개한 epoch 주문·현재 상태 | 전체 미래 동적 인스턴스, 정답 route 직접 읽기 |
| BPI 2019 | 기록된 구매/입고 이벤트의 prefix | 미래 송장, 품목 종결 상태, 발생시각과 실제 수신시각 혼동 |
| D09 결함 자료 | 현재까지 오염된 센서 관측 | 주입 정답 CSV 및 이후 복구 정보 |

관측된 모든 미래 입력을 재공급하는 재현은 retrospective replay로, 그 시점 이전에 알고 있던 입력 및 예측만 공급하는 것은 prospective 평가로 별도 라벨링한다. MoRoOp의 보충 작업처럼 이전 행동에 영향을 받는 job 생성은 모든 job이 순수 외생이라는 가정을 깨뜨릴 수 있다. 역사적 arrival replay로 새로운 정책의 인과 효과를 주장하지 않는다. 근거: https://arxiv.org/abs/2610.02428 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart

### 6.2 측정 정의

시간 구간 $[t_0,t_1)$, $T=t_1-t_0$ [h], 업무 j의 수량 $q_j$ [개], release $r_j$, due $d_j$, 완료 $c_j$ [h]. 미완료이면 $c_j=\infty$. 상태 a의 유효 관측시간 $T_{ra}$ [h] 및 자원 r의 eligible 시간 $T_{rE}$ [h]. 

| KPI | 제안한 계산식·분모 | 공개 자료에서의 주의 |
|---|---|---|
| 처리량 | $TH=\sum_{j:t_0\le c_j<t_1}q_j/T$ [개/h]; 건수 버전은 $q_j=1$ | job·operation·package·양품 수를 혼용하지 않음; 8h MoRoOp 교대와 TAKT 206.5h의 원시 건수를 직접 비교하지 않음 |
| LT | $L_j=c_j-r_j$ [h], 완료 cohort 평균·P50·P90 | 미완료 별도, 시작 전 open job과 신규 release cohort를 분리. 실제 arrival 없는 D01에서 가정 처리시간을 정답 LT로 사용 금지 |
| 이용률 | $U=100\sum_r T_{r,\mathrm{busy}}/\sum_r T_{rE}$ [%] | 장비 available/예정/관측 가능 시간 중 어느 분모인지 명시. 센서행 비율을 시간비율로 쓰지 않음 |
| 업무 정시율 | $100\sum_{j\in D}1(c_j\le d_j,\ c_j<t_1)/|D|$ [%], $D=\{j:t_0\le d_j<t_1\}$ | due가 존재하고 확정된 업무만 정의; 미완료는 분모에서 제거하지 않음; due 필드가 없으면 not found, 정량 조건 별도 |
| 이미 발생한 지각 노출 | $q_j([\min(c_j,t_1)-d_j]_+-[t_0-d_j]_+)$ [개·h], 관측 시작에 이미 완료된 주문 제외 | 구간 중 실제 누적 노출, 미완료의 이후 추가 지각은 미관측. $[x]_+=\max(x,0)$. 분할 납품이면 잔여량 시간적분으로 변경 |
| 잔여량 노출 | $\int_{t_0}^{t_1}Q_j^{\mathrm{open}}(t)1(t>d_j)\,dt$ [개·h] | 부분 완료·수량 변화를 갖는 원장에 적용; 관측되지 않은 잔여량은 추정/미확인으로 표기 |
| 이벤트 오차 | 일대일 매칭한 이벤트의 $\lvert t_{\mathrm{sim}}-t_{\mathrm{real}}\rvert$ [s] 및 누락·추가 건수 | 가까운 시각을 무조건 같은 업무로 연결하지 않음; ID 및 허용 매칭 창 사전 정의 |

$[x]_+$ 항의 노출 정의는 완전 일괄 완료·수량 고정의 경우다. 시작 이후 생성된 주문의 due가 release보다 앞서는 데이터 오류가 있으면 해당 주문의 노출 시작을 release 이후로 제한하고 원본 오류를 기록한다. $T$ 및 각 time duration은 원시 시간에서 변환하고, 모형에서는 30초 틱을 $1/120$ h로 변환한다. 종료 시 미완료 지각 비용이 0인 기존 정책에 대한 검증에서는 노출 장부를 병기하되 실제 정산 비용이라는 주장은 하지 않는다. 기존 구현의 정확한 원장 결과는 이번에 실행하지 않아 not found.

MoRoOp처럼 불규칙 상태 기록에서 단순 상태별 행수 비율 대신 상태가 유효한 시간 구간을 적분한다. 마지막 관측부터 다음 관측까지 상태 유지가 타당한 구간만 계산한다. unknown gap $T_{\mathrm{unk}}$가 있고 알려진 busy 시간이 $T_{\mathrm{busy}}$이며 해당 구간 전체의 eligibility가 T라면

$$
100T_{\mathrm{busy}}/T \le U \le 100(T_{\mathrm{busy}}+T_{\mathrm{unk}})/T.
$$

이는 상태가 알려지지 않은 시간을 전부 idle 또는 전부 busy로 놓은 결정론적 범위다. CI가 아니다. eligibility 자체가 불명확하면 분모 불확실성도 별도 처리한다(P). 근거(불규칙·오류가 포함된 계측 자료): https://arxiv.org/abs/2610.02428

### 6.3 오차 산식

각 독립 블록 i에 대해 실제 $y_i$와 해당 조건에서 $R_i$회 모의한 평균 $\hat y_i$를 같은 단위로 계산한다.

$$
e_i=\hat y_i-y_i,\quad
RE_i=100\frac{\hat y_i-y_i}{y_i},\quad
WAPE=100\frac{\sum_i|\hat y_i-y_i|}{\sum_i|y_i|}.
$$

$RE_i$는 실제 양이 0이면 NA로 둔다. WAPE도 전체 분모 0이면 NA이다. $e_i$ 단위는 KPI 원단위, RE와 WAPE는 %. 이용률의 절대 차이는 percentage point(pp)로 별도 표기한다. 가상 산술 예: 실제 TH 100개/h와 예측 96개/h는 −4%, 실제 이용률 80%와 예측 75%는 −5pp(상대오차 −6.25%). 이 수치는 문헌 사례 또는 합격 마진이 아니다.

정확한 양적 허용 범위가 필요한 경우 다음을 사전 승인한다. $\delta^-,\delta^+$는 해당 KPI의 실용적 동등성 한계, $\mu_e$는 독립 블록에서 정의한 평균 오차. TOST의 귀무가설:

$$
H_0:\mu_e\le-\delta^-\ \mathrm{or}\ \mu_e\ge\delta^+,\qquad
H_1:-\delta^-<\mu_e<\delta^+.
$$

유의수준 $\alpha=0.05$의 두 단측 검정에서는 90% 양측 CI가 동등성 범위에 완전히 들어오면 통과시키는 기본 형태를 사용한다(독립성 및 해당 CI 조건을 충족할 때). 프로젝트가 더 보수적 판정에 95% CI를 사용하려면 별도 사전 계약이다. 경계를 겹치면 미확정, 명백히 허용 범위를 벗어나면 해당 목적 실패로 기록한다. 이 절차의 출처: Daniël Lakens, 2017, Social Psychological and Personality Science, https://doi.org/10.1177/1948550617697177 . 기존 총론의 통계 원칙을 최소한으로 재사용하였다.

## 7. (c) 보고된 수치와 허용 오차 전이의 한계

이번 관점은 원자료/코드의 재사용성을 우선하므로 총론의 산업 연구 결과를 그대로 반복하지 않는다. 아래는 추가로 확인한 재현 자료의 실제 규모, 범위, 또는 평가 결과이며 **허용 오차의 표준값이 아니다**.

| 자료·조건 | 보고값 | 올바른 해석 | 출처 |
|---|---|---|---|
| MoRoOp 물리 실험 | 8h 교대 9개; 포함 교대 jobs 148~156; 한 교대 오류로 제외 | 실험 부하 규모와 관측 가능한 독립 블록의 상한을 알려줌. 실제 모델 오차 허용 밴드 not found | https://arxiv.org/abs/2610.02428 |
| SMDH 실제 MES | open 주문 81%(메타데이터 보고) | 검열과 분모의 중요성. 실제 지각률 또는 허용 LT 오차 아님 | https://mdep.smdh.uk/en/dataset/ulster-university--manufacturing-operations-dataset |
| Amazon 실제 route 자료 | P10~P90 7.1~9.1h, stop 105~186, packages 197~278 | 실제/가공 route 분포의 지원 영역. 공장 운송 오차 밴드 아님 | https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 |
| BPI 실제 구매 | 251,734품목이 76,349문서에 속함 | 표본 계층 구조. 실제 도크 LT의 오차 not found | https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ |
| CAiSE 로그 재현 | 9개 로그, 4모델×5반복, EMD 비교 중 6/9 우세 | 데이터 기반 시뮬레이션의 분포 평가 사례. throughput/utilisation의 검증 허용 밴드 not found | https://doi.org/10.1007/978-3-031-07472-1_4 |

별도로 총론에서 인용한 실제 가전 조립 비교의 throughput 오차 5% 미만 등의 수치(https://doi.org/10.1016/j.procir.2022.05.175)는 개별 산업 사례이지 표준 합격 기준이 아니며, 해당 현장의 전체 실측·모델 원시 짝과 공개 재현 실행본을 이번 조사에서 새로 확보하지 못했다. 총론 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q124/webgpt.md

**not found:** 동일한 자동차 인바운드 공장의 실제 throughput, mean/P90 lead time, 자원별 utilisation을 모두 포함하고, 개별 관측·모의 예측·독립 검증 기간·모델 코드·허용 오차 판정까지 공개한 자료. VDI 3633에 의해 강제되는 일률적인 수치 표도 not found.

**마진 적용 제안(P):** 이전 총론의 검토 시작값을 자동 승인하지 않는다. 먼저 실제 운영 결정의 최소 중요 변화, 관측 오차, 잘못된 정책 채택 비용을 수집한다. 예를 들어 모형의 처리량 예측 오차가 공장 의사결정 손실에 미치는 국소 민감도 $g$ [비용 단위/(개/h)]와 허용 손실 B [비용 단위]가 있다면 $\delta_{TH}\le B/g$라는 출발점은 계산 가능하지만, g와 B의 실제 값은 not found이다. 결품 임계와 nonlinear 효과는 별도 민감도 시나리오를 사용한다. 출처(목적별 허용 정확도의 원칙): https://doi.org/10.1057/jos.2012.20

### 증거 판정의 세 구분

- **확립된 계산·방법:** 동일 정의의 관측과 예측을 비교하고 독립 표본 단위에 따라 불확실성을 계산한다. 공통 기준판의 공분산 항등식 및 층화 평균은 조건을 명시한 통계식이다. 근거: https://doi.org/10.1287/ijoc.2023.1273 ; https://online.stat.psu.edu/stat506/Lesson06 ; https://doi.org/10.1177/1948550617697177
- **공개 사례의 관행:** train/test 시간 분할, 대회 기준 솔버, 실제 관측 로그와 반복 생성 로그, 버전별 재현 자료가 각각 존재한다. 그것이 모든 공장에서 채택됐다는 근거는 not found. 출처: https://doi.org/10.1007/978-3-031-07472-1_4 ; https://proceedings.mlr.press/v220/kool23a.html
- **쟁점 또는 잘못된 확대 해석:** 실제 route를 맞혔다는 이유로 실제 비용 절감·결품 감소까지 입증했다는 주장, 대규모 행 수를 독립 표본 수로 취급하는 주장, 시뮬레이터 간 일치가 현장 타당성을 대신한다는 주장, 표준의 일률적 오차 밴드. 이번 자료의 지원 범위를 넘는다. 출처(데이터 한계 및 목적별 타당성): https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 ; https://arxiv.org/abs/2610.02428 ; https://doi.org/10.1057/jos.2012.20

## 8. (e) TAKT 재현 시험 — 실행 가능한 프로토콜 제안

아래 시험은 아직 실행하지 않았으며 임시 설계다. 공개 자료의 이용 조건이 확인되지 않은 경우 실행/재배포를 보류한다. 목표는 원천 데이터가 허용하는 한계를 넘지 않는 증거 사슬을 만드는 것이다.

### T1 — 독립 실행기와 수작업 정답 (구현 검증)

출처: NIST Simantha https://www.nist.gov/services-resources/software/simantha-simulation-manufacturing ; https://github.com/usnistgov/simantha

A 기준: 무한 공급원, 초기 상태 빈 두 직렬 장비, 처리시간 각각 60초·90초, 충분한 중간 버퍼(예: 100개), 운송시간 0, 고장 없음, 설비가 처리 종료 즉시 다음 작업을 시작할 수 있음. 관측 [0,1800초), 동일 시각 이벤트 순서와 초기 시작 조건 명시. 첫 완료 150초, 그 뒤 90초 간격, 1770초까지 19개 완료, 0.5h에서 처리량 38개/h. 

홀드아웃 B: 같은 초기조건에서 장비2 처리시간만 120초. 첫 완료 180초, 이후 120초 간격, 1740초까지 14개, 처리량 28개/h. 위 값은 가정으로부터 계산한 수학적 정답이며 NIST 현장 실측값이 아니다. 30초 틱에서 모든 시각이 격자에 놓인다.

실행: 독립 수작업 oracle과 Simantha 구현, TAKT 미니판 세 가지를 비교한다. Simantha의 동시 이벤트 semantics가 다르면 일치하도록 계약을 명시하거나 그 차이를 실패 원인으로 분리한다. 이벤트별 생산 수량·현재 버퍼·진행 중·출력 수량의 보존을 검증한다. 폐기나 재작업이 없는 경우

$$
N_{\mathrm{initial}}+N_{\mathrm{released}}=N_{\mathrm{buffer}}+N_{\mathrm{processing}}+N_{\mathrm{finished}}.
$$

각 N은 해당 경계 내 누적 또는 시점 수량 [개]. 초기조건의 중복 합산을 피한다. 

반증: 첫/마지막 완료시각 또는 완료량이 다르거나 보존식 위반이 있으면 해당 모델 계약의 구현 검증 실패. 기계 간 handoff가 한 틱 추가되는 등 의도된 모델 차이면 계약을 바꾸어 별도 시험하고, 시험 결과에 맞추어 oracle을 사후 변경하지 않는다. T1 통과를 현실 적합성으로 기록하지 않는다.

### T2 — 공개 물리 물류 holdout (운영 타당성의 제한적 증거)

주 자산: MoRoOp https://doi.org/10.71775/kth.vx0cq-w7h93 ; https://arxiv.org/abs/2610.02428 ; https://huggingface.co/datasets/Self-Organizing-Production-Logistics/MoRoOp

가정한 시간 분할은 다음과 같다. 실제 job·shift 파일을 먼저 확인하고 분할 명세를 동결해야 한다.

| 세트 | 제안 구간 | 목적 |
|---|---|---|
| DEV | 2026-07-27~29, 6교대 | 이동·서비스 시간 및 큐 파라미터 적합 |
| CAL | 2026-07-30 오전, 1교대 | 상태 정의·오차 계약·분모·모델 확정 |
| HOLD | 2026-07-31, 2교대 | 실제 job 완료량, LT 및 상태의 봉인 비교 |
| BUG | 2026-07-30 저녁, 오류 제외 교대의 원본이 확보되는 경우 | data quality stress test; 정상 정확도 분석과 분리. 원본 확보 불가 시 not found |

이 분할은 신규 제안이며 전체 공개 자료를 이미 열람한 분석자가 holdout 결과에 맞춰 개발하지 않도록 관리해야 한다. HOLD가 한 날짜라는 점에서 독립 실제 day 표본은 최대 1개다. 두 교대나 300여 업무를 독립 day로 세지 않는다. 실제 shift 간 초기 상태가 독립인지도 확인이 필요하다. 따라서 이 테스트는 특정 관측일의 검증이지 일반 배포 모집단의 정확도 CI가 아니다.

기준 모델 A: 현재 TAKT에 켜져 있는 배차/큐 규칙을 단일 로봇 adapter로 구현하여 고정한다. 외부 비교 baseline A0: DEV에서 구한 경험적 서비스·이동시간 분포를 동일 FIFO 큐에 적용하는 최소 모형. 후보 B: 실제 MoRoOp 이벤트 계약에 맞는 상태 추정·이동/서비스 모델 또는 배차 로직 개선 중 하나를 명시하여 고정한다. 

두 종류의 평가:

1. 역사 replay: 실제 release·작업 요구를 시간순으로 공급하되 미래 완료/배차를 정책에 숨긴다. job 발생의 내생성이 있어 결과를 조건부 replay로 해석한다.
2. 사전 예측: HOLD 시작 이전에 알려진 초기 상태 및 계획·확률 모형만 사용해 미래 업무와 이동을 모의한다. 실제 생성 스케줄을 나중에 알려주지 않는다.

각 모델·실측에서 처리량 [job/h], 완료 및 미완료 job 수, LT [h], P90, 자원 이용률 [%], 시간 상태 및 unknown gap을 기록한다. 가정된 30초 틱과 원본 시간 단위의 차이를 함께 보고한다. 사용자 승인 전 실제 합격 마진 not found.

반증 및 미확정:

- 동결한 예측이 사전 승인한 오차 범위를 넘어가면 해당 목적 실패.
- baseline보다 후보가 일관되게 나쁘거나, 이전에는 없던 오류가 생기면 신규 모델 채택 실패.
- 미래 실제 입력으로 replay했을 때만 우수한 경우 사전 예측용으로는 불인정.
- 실제 이용률 분모가 불명확하거나 두 모델이 실측의 불확실성 범위 안에서 구분되지 않으면 해당 KPI 미확정.
- 물리 정책 변경에 관한 실제 대조 자료가 없으면 후보 B의 실제 효과는 not found.

### T3 — 구매·MES 로그의 검열과 물량 (원장 검증)

자산 D02(비상업 조건 확인 후) 및 D03(CC BY 4.0): https://mdep.smdh.uk/en/dataset/ulster-university--manufacturing-operations-dataset ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1

기준 A: 현재 완료 건 중심 KPI 변환기. 후보 B: due/release cohort와 미완료 수량·상태, 이미 발생한 지각 노출을 별도 계산하는 변환기. 시간 cutoff를 변경해 같은 원본 이벤트의 하위집합을 반복 평가한다. 문서 ID로 그룹을 유지하며 미사용 미래 기간을 holdout으로 봉인한다. 실제 날짜 경계는 파일의 관측기간 확인 후에 확정한다. 전처리와 excluded row 사유를 출력한다.

가상 단위 테스트: 관측 구간 종료 10h, 두 주문 각각 수량 1, due 3h와 4h, 하나는 7h 완료, 다른 하나 미완료. 정상 due 분모는 2건, 정시 0건, 누적 지각 노출은 $(7-3)+(10-4)=10$ 개·h. 완료 주문만 계산한 값 4 개·h는 구간 누적 지각 전체를 대표하지 않는다. 이는 설계 oracle이며 실제 D02의 두 주문이 아니다.

실패: 같은 due cohort를 사용했는데 미완료가 분모에서 사라짐, 종료 미완료의 관측 노출이 0으로 사라짐, 다중 조인으로 수량 증식, 실제 시간 오류가 자동 삭제되어 불편한 주문만 제거됨. 실제 비용과 모형 장부를 동일시하기 전에 원장 의미 및 정산 계약을 승인한다.

### T4 — 동적 배차 controller의 블라인드 시험

출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.mlr.press/v220/kool23a.html

기준 A: 고정된 기존 TAKT 배차 규칙 또는 해당 대회의 HGS 기준 솔버(각각 별도 baseline ID). 후보 B: 바뀐 배차 정책. 정적 문제와 동적 문제의 점수를 분리한다. 개발 seed 목록과 holdout seed 목록, instance group을 고정하고 동일 시간 예산을 제공한다. 어떤 테스트 instance가 이미 정책 조정에 쓰였는지 not found이므로 실제 등록부를 만든 뒤 사용한다. 예시 인스턴스는 smoke test로만 쓴다.

자체 평가기에서 route 이동시간 비용 $C=\sum_{(u,v)\in \mathrm{route}}t_{uv}$ [s] 및 미서비스, 시간창 위반, 용량 위반 건수를 분리한다. 공식 경진대회 점수도 공식 controller로 별도 재현하되 위 자체 비용식과 동일하다고 가정하지 않는다.

중요한 반증 실험: 관측 prefix가 같고 미래 주문이 다른 두 instance를 생성, 정책 난수도 동일하게 고정한다. prefix 구간 내 행동이 달라지면 정보 누출 또는 예측 계약의 불일치다. 기존 baseline 재사용 시 후보별 결과와 공통 원장을 연결해 보존한다. 시간 제한 위반이나 제약 위반의 개선은 우수한 비용으로 상쇄하지 않는다. 이 시험이 통과하더라도 실제 자동차 현장 정책 효과는 not found.

### T5 — 데이터 결함 주입과 AMS

출처: https://zenodo.org/records/15487019 ; https://gitlab.rlp.net/procake/publications/procake-data-quality-issues ; https://zenodo.org/records/16636916

기준 A: 현재 활성 AMS 입력 정합성 및 검출 처리. 후보 B: 결측·시각 이동·상태 추정의 한 가지 변경. D09의 원본-오염본 paired block을 보존한다. 원본 중 일부를 통째로 holdout하고 깨끗한 정상 자료도 평가한다. D05는 4개 원시 기록 단위로 나누어 짧은 활동이 30초 틱에서 사라지는지 비교한다. 구체적인 원본 수, 독립 원본 간 분리 가능 여부, 데이터 라이선스 승인 전 실행 가능성은 not found.

평가: 결함 검출 precision/recall/F1, 시간 이동 MAE [s], 활동 duration MAE [s], 정상 false alarm, 데이터 품질 문제가 큐·이용률 추정에 유발한 오차. 실제 물리적 원인 추론 성공률과 별도로 기록한다. 

실패: 후보의 이득이 결함 label을 입력에 넣을 때만 발생, 정상 false alarm 악화, 미래 보간에 의존한 실시간 성능 개선, 원본 중복으로 test leakage, 30초 변환으로 실제 중요 짧은 작업이 체계적으로 없어짐. 실제 고장 발생 빈도나 현장 해결률은 이 패키지로 추정 불가.

### T6 — 실제 OEM 운영 및 정책 효과 검증 (별도 미충족 관문)

T1~T5를 모두 통과해도 OEM의 실측 운영 및 실제 정책 효과 검증은 여전히 별도다. 최소 실측 계약(P):

| 필요 테이블 | 필수 키·시간·측정값 |
|---|---|
| 업무 | order/line/SKU, release/due, 초기·요구·완료·잔여 수량, 완료/취소/수정 시각 |
| 차량 | vehicle, route/trip, 실제 출발/도착·위치, 운행/적하역/대기/휴식 상태 |
| 도크 | dock, 차량 연결, gate-in, 접안, 작업 종료 및 실제 가용 시각 |
| 공장/라인 | plant/line, 설비 상태와 작업 시작/완료, 필요한 모든 자재, 결품 정지 사유 |
| 재고 | location/SKU, 입출고 수량, 재고 사용 가능 시각, 시작 스냅샷 |
| 관측 계약 | 수신 시각, 수정 이력, 시간대, 결측/중복 사유, 보관기간, 비용 계약 |
| 정책 개입 | 정책/설정 버전과 실제 적용 기간, 무작위 또는 비교가능 대조, 외생 변경 기록 |

공개로 연결된 자료: not found. 실측 자료는 기업 내부 승인 및 적절한 비식별·권한 관리가 필요하다. 이 표는 특정 OEM에서 이미 위 형식을 사용한다는 사실 주장이 아니라 프로젝트 데이터 요구안이다. 실제 배포 효과의 근거 범위에 관한 출처: https://doi.org/10.1057/jos.2012.20 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation

## 9. 공개 재현 라이브러리의 저장 구조 및 결과 판정

### 9.1 데이터·코드 provenance manifest (P)

권고 등록 필드:

| 레코드 | 필드 |
|---|---|
| asset | asset_id, source_url, authors, year, venue, original_version, revision, evidence_class, observational_boundary |
| access | licence_id, licence_url, commercial_use_status, redistribution_status, retrieval_status, accessed_date, raw_hash, file_size, original_file_name |
| schema | field_name, units, event_time, available_at, entity_keys, measurement_method, unknown_gap_rule, actual_vs_generated, exclusion_reason |
| evaluation | dataset_hash, adapter_commit, engine_commit, metric_version, baseline_run_id, candidate_id, independent_cluster_id, parent_log_id, seed_id, rng_stream_version, split_hash, target_population, weight_source |
| outcome | n_independent, n_runs, n_events, denominator, metric_value, CI_type, interval, margin, pass/fail/inconclusive/not_found, validity_scope, limitations, invalidation_rule |

원본 파일을 저장소에 재배포하기 전에 라이선스 확인을 완료한다. 비상업 또는 조건 미확인 원본은 승인된 별도 접근 위치에서 사용하고 연구 저장소에는 URL·해시·변환/실행 코드 및 허용된 결과만 남긴다. 코드가 Apache/MIT라고 해서 원본 데이터가 자동으로 동일 조건이 되는 것은 아니다. 구체적 라이선스 예: https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://huggingface.co/datasets/Cainiao-AI/LaDe-P ; https://github.com/merschformann/RAWSim-O

### 9.2 최소 재현 스크립트 개념

아래는 실행 절차의 의사코드이며 실제 패키지의 API가 아니다.

    register_asset(source_url, release, access_terms, checksum)
    assert allowed_use_for_this_experiment
    raw = load_immutable_files()
    canonical, audit = adapt_events(raw, frozen_schema)
    retain_unknown_and_open_cases(canonical, audit)
    freeze_group_splits(parent_log_id, episode_id, chronological_order)
    freeze_policies_and_metrics(baseline_A, candidate_B, margins)
    for episode in untouched_holdout:
        real = compute_kpis(episode.events, metric_contract)
        for seed in heldout_seed_plan:
            streams = freeze_exogenous_streams(episode, seed)
            A = simulate(baseline_A, episode.as_of_snapshot, streams)
            B = simulate(candidate_B, episode.as_of_snapshot, streams)
            assert_conservation_and_time_constraints(A, B)
            save_vector(episode.id, seed, A, B, real)
    resample_whole_independent_clusters_with_shared_baselines()
    estimate_strata_and_deployment_effect_only_if_weights_known()
    publish_missingness_and_all_failed_cases()
    record_claim_scope_and_invalidation_rule()

자료 검증 도구의 직접 모사보다 아카이브·평가 구조 재사용을 권고한다. 근거: https://github.com/INFORMSJoC/2022.0011 ; https://simopt.readthedocs.io/en/latest/ ; https://zenodo.org/records/5734443

### 9.3 진행 순서 및 합격의 종류

| 우선 | 실제 조치(P) | 성공 시 주장 가능한 범위 |
|---|---|---|
| 1 | Simantha + 수작업 T1 | 작은 제조 흐름 구현 검증 |
| 2 | MoRoOp T2 및 BPI T3 | 관측 자료를 연결해 제한된 물리 물류/원장에 대한 외부 비교 |
| 3 | SimOpt 평가 구조 및 공유 기준판 재표집 | 내부 개선 비교의 불확실성 및 실험 재현성 |
| 4 | 동적 VRP T4, 비상업 자료는 승인 후 | 정보 제한 배차 성능 및 제약 준수 |
| 5 | D09/D05 결함·틱 T5, 권한 확인 후 | 센서 데이터 품질과 활동 해상도 강건성 |
| 6 | 실제 운영 T6 | 특정 OEM·기간·정책·목적에 한정된 운영 및 정책 타당성 |

지식베이스는 verified_implementation, synthetic_benchmark_pass, limited_observational_match, actual_operational_validity, actual_policy_validity를 서로 다른 상태로 두는 것을 권고한다(P). 현재 이 보고서가 생성한 실제 테스트 결과: not found. 이 보고서 작성 자체는 어떠한 검증 상태도 자동 승격하지 않는다.

## 10. 제한 사항 및 승인 필요 결정

- 기존 Q124 총론의 일반 방법론과 그 데이터 목록을 읽고 신규 자료를 우선 선정했다. VDI 공식 공개 초안 페이지는 확인했으나 전문 및 최종판 수치 규정은 확보하지 못했다.
- 이번 조사는 논문 본문·공식 문서·저장소 메타데이터 중심이다. 모든 raw CSV/Parquet/ZIP·코드의 실제 다운로드, 파일별 라이선스/체크섬 독립 검산, 실제 컴파일, 모형 적합, 통계 재계산을 수행하지 않았다.
- SMDH, 일부 Zenodo/KTH/RepOD/Figshare 주소 및 출판사 전문은 캐시 오류, 502, 403 등으로 직접 확인이 제한되었다. 해당 자료는 발행기관 검색 발췌 또는 저자 논문 수준으로 근거를 제한하고 확인하지 못한 부분은 not found로 표기했다.
- MoRoOp 등 2026 신규 자료의 독립 재현 및 동료평가 상태, 장기 품질은 불확실하다. 자료 라이선스와 배포 권한이 미확인인 후보를 즉시 제품에 포함하지 않는다.
- T1 미니판의 처리시간, T2 날짜 분할, T3 가상 주문, 모델/솔버 선택, 분석 상태명, data manifest는 사용자 별도 승인 없이 만든 설계 제안이다. 사전 등록 후 수정 가능하다. 보편 허용 오차 숫자를 새로 승인한 것은 아니다.
- 해당 OEM 실제 자료, 배포 모집단 비율, 실제 외생 조건 분포, 실제 정책 개입 대조 및 공식 허용 오차는 not found. 전체 현장 정책 개선을 추정하지 않았다. 내부 프로젝트 요약을 독립 검증한 것도 아니다.
- 숫자와 라이선스는 위에 표시한 특정 자료 버전의 공개 설명에 대한 확인이다. 실제 적용 전 재확인하고 파일 revision을 봉인한다.

## 11. 최종 권고 — 이 관점이 우리 사례에서 바꾸는 것

| 권고 | TAKT 변경 사항 | 근거 URL |
|---|---|---|
| Q124-D-R01 | 관측·실험·합성·코드 증거를 별도 등록; VDI 합격 수치를 임의 지정 금지 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://doi.org/10.1057/jos.2012.20 |
| Q124-D-R02 | 공개 물리 AMR 로그를 첫 외부 물류 holdout으로 삼되 한 날짜의 실측이라는 범위를 기록 | https://arxiv.org/abs/2610.02428 ; https://doi.org/10.71775/kth.vx0cq-w7h93 |
| Q124-D-R03 | 실제 제조 입력·open 주문·다중 입고 기록으로 검열, 수량, due cohort 어댑터 검증 | https://data.mendeley.com/datasets/mfw36tn9xy/2 ; https://mdep.smdh.uk/en/dataset/ulster-university--manufacturing-operations-dataset ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 |
| Q124-D-R04 | 운송 로그를 대형 트럭 현실의 정답이 아닌 입력·전이 시험에 사용 | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://arxiv.org/abs/2306.10675 |
| Q124-D-R05 | 동적 경진대회 controller 방식으로 미래정보 누출 시험 및 기준 솔버 고정 | https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| Q124-D-R06 | Simantha 및 별도 창고 모델로 독립 계산 검증; 코드 라이선스 분리 | https://github.com/usnistgov/simantha ; https://github.com/merschformann/RAWSim-O |
| Q124-D-R07 | SimOpt 기반 반복·공통 기준판·층별 재표집, 실제 모집단 가중치 없으면 전체 효과 미확정 | https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/INFORMSJoC/2022.0011 ; https://online.stat.psu.edu/stat506/Lesson06 |
| Q124-D-R08 | 시간 분할 재현 패키지에서 분포 거리와 완료량을 분리해 채점 | https://doi.org/10.1007/978-3-031-07472-1_4 ; https://zenodo.org/records/5734443 |
| Q124-D-R09 | 계측 결함과 실제 물리 고장 평가를 분리하고 부모 로그 기준으로 split | https://zenodo.org/records/15487019 ; https://zenodo.org/records/16636916 |
| Q124-D-R10 | 원자료 사용권·버전·해시 및 결정 시점 계약을 명시하고 미확인 권리의 제품 사용 보류 | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://simopt.readthedocs.io/en/latest/ |
| Q124-D-R11 | 실제 OEM의 미사용 실측 기간과 정책 개입이 확보되기 전 배포 타당성 및 보편 오차 합격을 미확정으로 유지 | https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1177/1948550617697177 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
