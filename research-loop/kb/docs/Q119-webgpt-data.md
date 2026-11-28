---
id: Q119-webgpt-data
question_id: Q119
domain: dispatch-loading
source: webgpt-data
title: 운전 시간 규정(EU 561/2006)이 배차 최적화와 실효 용량에 주는 영향
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q119 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q119 보완 연구 — 운전자 운행시간(HOS) 검증에 재사용할 수 있는 증거

- 조사일: 2026-11-29.
- 기존 일반 조사 확인: master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q119/webgpt.md (조회한 blob SHA 363df94462239efb74c0a4b9bbcabe2fce950ec9). 그 문서의 법령 해설, Goel–Vidal 비교, OR-Tools 및 일반 상태기계 설명을 반복하지 않는다. 이번에는 신규 데이터·코드·재현 자료를 우선한다.
- 범위: EU 일반 화물 단독 기사, 지역 제조물류의 정차별 재판정 및 기사·트랙터·트레일러·화물 분리. 법령의 국가별 예외나 복수 기사 특례는 검증 프로필로 따로 관리한다. 법령 기준: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj .
- 내부 가정: 프로젝트 브리프 00-PROJECT-BRIEF.md L6–16에 명시된 30초/틱, Leipzig 24,780틱(206.5시간), 현행 상수 540/1080/90/1320틱을 비교 기준으로 사용한다. 내부 수치의 공개 URL: not found. 실제 소스 동작을 확인한 것은 아니다.
- 근거 표기: [법정] 법령, [실측] 공개 관측 데이터의 범위, [연구] 특정 실험 또는 증명, [구현] 문서·코드에서 확인한 기능, [제안] 이번 검증 설계, [미확인] not found. 공개 다운로드 가능, 재배포 허가, 실행 재현 완료, 법적 적합성은 모두 별개다.
- 조사 방법: 일반 웹 검색의 논문·배포 원문/원문 색인, 저자 페이지, GitHub 읽기 도구로 메타데이터·트리·선별 테스트 파일을 확인했다. 일부 원문 직접 열기는 cache miss, PMC 브라우저 검증 또는 Zenodo 429를 반환했다. ZIP/CSV 전량 다운로드, 체크섬 자체 계산, 외부 코드 실행, TAKT 재실행은 하지 않았다. 수치는 해당 출처의 발표 수치 또는 명시한 산술 결과다. 미확인 라이선스는 기본값을 추정하지 않았다.

## 0. 핵심 판단: 하나의 벤치마크로 세 가지를 증명할 수 없다

이번에 추가로 확인한 가장 중요한 신규 자료는 독일 화물 배차 실데이터 DT-DISPO(2026), 독일 중차량 실제 운행 DT-CARGO(2023), 유럽 트럭 휴게 위치 데이터, 기사 경로 상호의존 연구(TDSP-IR), 그리고 Apache-2.0 기사 활동 판정 코드 driver-hours의 골든 테스트다.

| 검증 문제 | 추천 증거 | 증거가 직접 보장하지 않는 것 |
|---|---|---|
| 기사 활동 로그의 HOS 위반 여부 | driver-hours의 공개 골든 케이스 + 법령 기반 자체 정답 | 전체 일일·주간휴식 판정, 실제 도로에서의 법적 인증. https://github.com/rucinpk/driver-hours ; https://github.com/rucinpk/driver-hours/blob/main/docs/REST_ANALYSIS.md |
| 고정 경로의 적법한 일정 존재 여부 | Goel VRTDSP 원본 + 작은 독립 완전탐색, TDSP-IR의 인계 제약 | 현대 EU 전 규칙과 실제 공장망. https://www.telematique.eu/research/downloads/ ; https://doi.org/10.1016/j.ejor.2021.06.019 |
| 물리적 분리와 정차별 수거/납품 | PDPTW-T 공개 데이터 + VROOM plan mode + 자체 트레일러 fixture | 축하중, 차체 형상, 법정 HOS 완전 판정. https://data.mendeley.com/datasets/pywzcgyzrv/2 ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md |
| 실제 시간창·배차·기사-차량 관계 | DT-DISPO | 실제 기사별 휴게 종류 및 법정 잔여량. https://doi.org/10.1016/j.dib.2026.113019 |
| 실제 운행시간/정차의 분포 | DT-CARGO | 정차=휴게라는 인과 판단, 화물 단위 완료량. https://doi.org/10.1016/j.dib.2023.109246 |
| 휴게를 취할 공간이 있는가 | 유럽 트럭 주차점 및 ETPA | 지금 빈 자리, 휴식 자격, 해당 기사의 실제 사용. https://doi.org/10.1016/j.dib.2024.110277 ; https://data.europa.eu/data/datasets/etpa |
| 동적 배차 시점의 정보 제한 | EURO Meets NeurIPS 2022 controller | HOS 효과 자체. https://ortec.github.io/euro-neurips-vrp-2022/ |

결론: 실제 자동차 공장 네트워크에서 HOS만 변경한 공개 쌍대 실측 자료, 기사·트랙터·트레일러·화물·휴게 활동을 동시에 연결한 공개 원시 로그, 해당 자료로부터 계산한 보편적 용량 감산율은 **not found**. 아래 자원은 서로 다른 검증 층으로 조합하며 서로 다른 데이터셋의 ID를 실제로 연결되는 ID처럼 합치지 않는다.

## 1. 신규 1순위: 독일 운송사의 공개 배차 데이터 DT-DISPO

### 1.1 출처와 입수

[실측] Tom Winkler, Marcel Brödel, Laura Heindl, Niclas Klein, Anna Paper (2026), Heavy commercial vehicles’ disposition: Anonymized dataset of German truck freight transport order trips (DT-DISPO), Data in Brief 67, 113019. 논문 https://doi.org/10.1016/j.dib.2026.113019 ; 본문 및 Table 1 https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; 서지 https://pubmed.ncbi.nlm.nih.gov/42404145/ .

배포: Tom Winkler, Laura Heindl, Zenodo, 2026-03-16, https://doi.org/10.5281/zenodo.19052657 ; https://zenodo.org/records/19052657 . 파일 dataset_hdv_order_data.csv, 2.5 MB, 배포자가 표시한 MD5 fd00233fe87b9f84cbac6245904b7bd8. 직접 다운로드할 때 기록값과 대조하고 SHA-256도 따로 저장한다. 파일 접근 가능 안내는 확인했으나 실제 다운로드/해시 대조는 미실시. 논문은 OA/Creative Commons 표기; CSV 자체의 구체적 라이선스는 직접 레코드 열기가 429로 실패하여 **not found**. OA 논문과 CSV의 사용권을 혼동하지 않는다. 확인 전 원본·변형 CSV의 재배포 및 상용 게임 내장 보류. Zenodo 권리 확인 절차: https://support.zenodo.org/help/en-gb/2-content/21-can-i-get-permission-to-use-a-specific-record .

### 1.2 규모·필드·결함

논문 본문에 제시된 범위: 31,352 trip records, 두 회사, 285개 고유 운영일, 120대 중차량. 각 회사는 37대 및 83대(2024년 자료), 관측기간 각각 5개월, 10개월. 초록에는 총 16개월로 기재되어 개별 기간의 단순 합 15개월과 차이가 있다. 정확한 전체 기간 산정 방식은 not found; 통계 작성 시 날짜 노출 기간을 가정으로 보정하지 않는다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://doi.org/10.1016/j.dib.2026.113019 .

| 필드/특징 | 단위 및 사용 | 중요한 결함 |
|---|---|---|
| forwarder_id, day_id, trip_id | 회사/운영일/일별 trip 식별자 | day_id는 익명 운영일 번호. 실제 연속 달력 날짜와 동일하다고 가정하지 않는다. |
| truck_id | 등록번호를 가명화한 차량 ID | 실제 트랙터·트레일러 쌍 또는 연결 이력으로 해석할 수 없다. 결측 가능. |
| driver_id | 가명 기사 ID | FF2에는 원래 기사 정보가 없어서 공란. 기사-차량 교대는 FF1에서만 분석 가능; FF1에도 결측 가능. |
| trip_window_start_time_hhmm 및 종료 시간창 | HH:MM, 계획상 시간 제약 | 타코그래프의 실제 운전 시작/종료 시간이 아니다. |
| 출발/도착 위치·거리 | 익명화 좌표, 거리 | 공간 변환과 이동이 적용되어 실제 도로·고객 위치, 휴게소와의 거리·인접 여부를 그대로 계산하면 안 된다. |
| 정차 활동·적재 내역 | 미제공 활동 코드 | 휴게/하역/연료 보급 등의 구별 불가; 실제 팔레트·형상·축하중·인계 로그 not found. |

표 전체 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ (Data Description/Table 1, Experimental Design, Limitations). 원자료는 시작/종료 위치·시간창 누락을 필터링했다. 따라서 공개 데이터는 전체 배차 실패나 누락의 무작위 표본으로 간주할 수 없다. FF1 직접운송과 FF2 허브-스포크의 혼합 평균도 피한다. 두 회사 원본 ID는 별개의 공간이므로 (forwarder_id, truck_id), (forwarder_id, driver_id) 복합 키로 사용한다.

### 1.3 실제 검증할 지표

[제안] 기사와 차량의 가명 ID가 모두 있는 FF1 행 집합 E를 사용한다. 각 기사 d와 차량 k가 하루 동안 배정된 기록 수 및 상대방의 고유 ID 수를 계산한다.

$$
N_{d,k,j}=\sum_{i\in E}\mathbf 1[d_i=d,\ k_i=k,\ day_i=j],\qquad
U_{k,j}=|\{d:N_{d,k,j}>0\}|.
$$

N은 건수, U는 차량-일당 배정 기사 수다. U>1인 차량-일의 분율은 분모를 기사 ID가 관측된 차량-일로 두고, 결측 행 수와 회사별 제외율을 별도 기재한다. 이는 교대 후보 탐색이지 실제 교대 순간/합법성은 아니다. 동일 기사에게 시간창이 겹치는 배정도 실제 중복 운전의 증거가 아니라 계획 검토 후보일 뿐이다.

시간창 폭(분), km/배차, 배차 건수/차량-일의 경험분포를 회사별로 작성하고 날짜 순서를 보존해 개발/보류 집합을 나눈다. 시간창이 자정을 넘는지 여부는 데이터 문서에 근거해 처리하고 모호한 행은 UNKNOWN으로 분리한다. 기사 휴게 손실률, 실제 차체 적재 가능성, 공개 자료에서의 완전한 일별 및 두 주 HOS 판정: not found. 지표 설계는 자체 제안이며 필드 근거는 https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ .

## 2. 신규 1순위: 실제 운전시간 분포 DT-CARGO

[실측] Georg Balke, Lennart Adenaw (2023), Heavy commercial vehicles' mobility: Dataset of trucks' anonymized recorded driving and operation (DT-CARGO), Data in Brief 48, 109246. https://doi.org/10.1016/j.dib.2023.109246 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ . 2021년 가을~2022년 봄, 7개월간 독일 4개 운영사의 N3 차량 54대, 약 126만 km, 10 Hz GNSS 수집. 원본 데이터 식별자 https://doi.org/10.5281/zenodo.7599687 ; 별도 확인한 2025년 버전 https://zenodo.org/records/16411298 은 dt-cargo.zip 9.7 GB, 표시 MD5 bc8899b026b2e2e427abbd635c4b173f. 소규모 파서 개발은 공개 GitHub 예제부터 시작: https://github.com/TUMFTM/dt-cargo . 해당 저장소의 LICENSE는 ODbL-1.0으로 확인: https://github.com/TUMFTM/dt-cargo/blob/main/LICENSE ; https://api.github.com/repos/TUMFTM/dt-cargo . ODbL은 데이터베이스 권리와 조건을 다룬다. 별도 Zenodo ZIP 권리, 개별 콘텐츠 및 노트북 소프트웨어의 별도 허용 라이선스: not found. 저장소 라이선스만으로 다른 배포본이나 코드를 모두 재사용 허용으로 간주하지 않는다.

| 공개 파일/필드 | 확인 가능한 것 | 결함 및 유의점 |
|---|---|---|
| fleet.csv: vehicle_id, fleet_test_id, gross_vehicle_weight, total_mass_with_trailer, axle_class | 차량 분류, 허용 총중량·연결 조합의 정격 | 실제 축별 하중·화물 중량·트레일러 ID 없음 |
| tracks.csv: start_time, stop_time, distance, tour_id, track_gap, n_signal_loss, r_signal_loss | 차량별 운행 구간과 공백, 신호 손실 | 기록 간 공백은 휴게·하역·장치 미기록을 구분하지 못함 |
| tracks.csv: rest_area, service_area_fuel, industrial_area, home_base, long_haul, cid | 기록 종료 지점의 분류 | 기사가 쉬었음을 입증하지 않음; long_haul은 운영사 기지와 150 km 거리 기준의 분류이지 법률상의 장거리 구분이 아님 |
| speed/{vehicle_id}/{track_id}.csv | epoch, speed(m/s), hdop, 10 Hz 관측 | 공개 GitHub에는 예제 track만 제공; 전체 데이터는 Zenodo. 정차·센서 단절·저속 경계를 구별해야 함 |

필드·단위·실행 조건의 원문: https://github.com/TUMFTM/dt-cargo/blob/main/README.md . 10 Hz 관측을 30초 틱으로 집계하는 자체 방법은 다음과 같다. 유효 관측 속도 v_m(m/s), 샘플 간격 Δt_m(s), 관측 유효 여부 I_m, 이동 임계값 ε(m/s, 계측 민감도 파라미터), 틱 k에 걸친 유효 관측집합 M_k에 대해:

$$
D_k=\sum_{m\in M_k} I_m v_m\Delta t_m,\quad
T_k^{obs}=\sum_{m\in M_k}I_m\Delta t_m,\quad
T_k^{move}=\sum_{m\in M_k}I_m\mathbf1[v_m>\varepsilon]\Delta t_m.
$$

D는 m, T는 초. 간격이 틱 경계를 넘으면 분할하고, 누락을 0속도나 휴게로 채우지 않는다. 관측 포괄률 = T_obs/30; 이동 비율 = T_move/T_obs(분모 0은 NA). ε를 0/0.5/1 m/s로 바꾸는 민감도 시험은 자체 제안이며 이 값의 표준 근거는 not found. 신호 손실 비율별 층화, 구간 거리 합과 track의 distance 차이, track 사이 시간 공백 분포를 검증한다. 원래 데이터의 기사 ID, 적격 활동 분류, 물량·완료 및 HOS OFF 반사실은 not found. 이동시간 분포를 TAKT 이동 모형 보정에 사용하되 속도=0인 시간을 휴게로 리셋하면 잘못이다. 법적 활동 정의: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

## 3. 휴게 장소를 검증하는 공개 지리 데이터

### 3.1 Fraunhofer ISI: 유럽 트럭 주차 위치

[실측/가공] Steffen Link, Patrick Plötz (2024), Geospatial truck parking locations data for Europe, Data in Brief 54, 110277. https://doi.org/10.1016/j.dib.2024.110277 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11220867/ . 공개 데이터 v02(2023): https://zenodo.org/records/10078027 ; Fraunhofer 배포 https://fordatis.fraunhofer.de/handle/fordatis/365?locale=en . 위치 19,713개(EU-27/EFTA/UK), v02 CSV 1.32 MB, 코드북 1.22 kB, 설명 문서 약 4.52 MB. 원천 OSM 및 상용 트럭 경로/지오코딩, 클러스터링과 필터링을 거친 후보 위치. 정확한 출입구 좌표 및 국가별 완전성을 보장하지 않는다. v02 배포권 상세: not found.

[실측/가공] v4(2025-01-24) Link, Plötz, Daniel Speth, Till Gnann, Zenodo, https://doi.org/10.5281/zenodo.14643147 ; https://zenodo.org/records/14643147 . TEN-T 인접으로 필터링된 13,323개, CC BY 4.0으로 NLM 데이터 카탈로그에서 확인: https://datasetcatalog.nlm.nih.gov/dataset?q=0001992030 . 이 버전은 충전 입지 계획에 초점을 둔다. 파일 크기: not found. v02와 v4의 단순 건수 감소를 주차 공급 감소로 해석하면 안 된다. 서로 다른 원천·필터를 사용했기 때문이다. 실제 빈 자리 및 운영시간·기사 휴식의 적법성은 직접 검증되지 않는다.

### 3.2 EU ETPA / DATEX II

[공식 데이터] DG MOVE의 정적 주차장 자료, https://data.europa.eu/data/datasets/etpa ; https://transport.ec.europa.eu/transport-themes/smart-mobility/road/its-directive-and-action-plan/safe-and-secure-truck-parking_en . 포털에는 30개 distribution과 4개 documentation 항목이 표시되며 체코 등 회원국의 DATEX II XML, 데이터 표준·국가별 라이선스 문서를 제공한다. 숫자 30은 주차장 수가 아니다. 국가별 원문 파일의 행 수·크기·상업사용 조건은 개별 확인 전 not found. 메타데이터 생성 2016-03-08, 수정 2018-08-07; 카탈로그 갱신일과 개별 주차 위치의 현황 시점을 구별한다. DG MOVE 안내는 정적 데이터만 지원하며 품질·갱신 책임이 회원국에 있다고 명시한다. 2026년 실시간 가용성 데이터의 해당 지역 완전성: not found.

[제안] 교통망에 휴게 후보를 추가할 때 위치까지 가는 운전시간을 포함한다. 현재 연속운전 누적 c(분), 법정 연속 한도 C=270분, 도로에서 후보 p까지의 경로시간 τ(x,p)(분), 유효 휴게가 가능한 상태 E_p(t), 주차 가용 여부 A_p(t)에 대해 후보조건은

$$
F_p=\mathbf1[c+\tau(x,p)\le C]\cdot E_p(t+\tau)\cdot A_p(t+\tau).
$$

각 항은 참/거짓, 가용 데이터가 없으면 UNKNOWN. 주차장 위치만으로 E=A=1을 확정하지 않고 낙관/보수/교통변동 시나리오를 별도로 저장한다. 실제 휴식 가능성은 일일·주간 및 근로 제약도 만족해야 한다. 이동시간은 좌표 직선거리가 아닌 별도 도로망 시간 행렬을 입력한다. 예를 들어 Leipzig/Regensburg와 체코 보류판의 후보망을 각 버전으로 생성하여 최근접 후보 도달 가능 여부를 비교한다. 현행 법령의 휴게/휴식 정의: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 실제 주차 수용량/점유 시간대별 Leipzig의 독립 관측은 not found.

## 4. HOS 코드 및 재현용 골든 테스트

### 4.1 driver-hours: 직접적인 공개 후보(신규)

[구현] rucinpk/driver-hours, https://github.com/rucinpk/driver-hours ; GitHub 메타데이터 https://api.github.com/repos/rucinpk/driver-hours . 2026-09-17 생성, 조사 조회 당시 0.1.0 pre-release, Apache-2.0, repo size 154( GitHub API size 필드), 순수 Python, 외부 라이브러리 의존 없음이라고 설명한다. main 트리 SHA d54b0a464e08db752ec175a5d5a0362f76e7ef90; 트리 조회 https://api.github.com/repos/rucinpk/driver-hours/git/trees/main?recursive=1 . 31개 src 파일, 27개 tests 파일(그 중 JSON 골든 14개) 및 docs 9개를 조회한 트리에서 집계했다. 이는 실행 테스트 통과 건수가 아니다.

입수: git clone https://github.com/rucinpk/driver-hours.git ; README와 pyproject에서 설치 환경 확인 후 버전을 고정한다. 문서가 제시하는 CLI: driver-hours scenario continuous_driving_5h30, driver-hours check timeline.json, driver-hours counters, driver-hours plan. https://github.com/rucinpk/driver-hours/blob/main/README.md .

| 공개 테스트 | TAKT에서 비교할 내용 |
|---|---|
| continuous_driving_4h45 / 5h30 | 초과 판정과 초과 분/틱, 조문 |
| split_break_15_then_30 / 30_then_15 | 분할 휴게 순서와 리셋 |
| daily_driving_10h_twice / 10h_three_times / 11h | 일일 연장 횟수 |
| weekly_driving_57h / biweekly_driving_91h_across_new_year | 주·연말 경계에서 이력 유지 |
| availability_is_not_a_break / working_time_without_break | 활동 종류 분류와 별도 근로 휴게 |
| clean_week / ferry_night_crossing / multi_manning_passenger_break | 범위별 정상 및 특례 입력(특례는 별도 프로필) |

테스트 원문 디렉터리: https://github.com/rucinpk/driver-hours/tree/main/tests/golden . 직접 확인한 split_break_30_then_15.json에서는 총 운전 360분, 법정 270분, 초과 90분으로 continuous_driving_exceeded 한 건을 기대하며 rules_version은 eu-561-2006-as-of-2020-08-20이다. 일일·주간휴식, 야간 시간창 및 불완전 참조기간의 근로 평균은 rules_not_evaluated에 포함돼 있다. https://github.com/rucinpk/driver-hours/blob/main/tests/golden/split_break_30_then_15.json . 30초 틱 변환 기대값: 720/540/180틱. JSON 자체는 기대 출력이므로 실제 입력을 scenario 생성기에서 받아야 하며, 골든 출력만 복사해 재실행한 것처럼 보고하지 않는다.

**알려진 핵심 결함/한계:** Article 8 일일·주간휴식, 축소 및 보상 배정은 구현에 내장되어 있지 않다. Intelit 계정의 별도 API 모듈/키가 필요하거나 FakeRestProvider를 사용한다. 외부 API의 요청당 휴식 창은 최대 31일이라고 문서에 기재되어 있다. 실제 활동 타임라인 전송에 대한 권한과 별도 이용조건 필요. 제공자 없음은 rules_not_evaluated로 표시된다. https://github.com/rucinpk/driver-hours/blob/main/docs/REST_ANALYSIS.md ; https://github.com/rucinpk/driver-hours/blob/main/tests/test_rests.py . 실제 provider를 검증한 코드는 not found. Art.12, Art.3 적용 제외 및 국내 예외도 README에서 미모형화로 표시. 최신 화물 규칙 전체, 법률 전문가 인증, 운영 대규모 검증 및 자체 재실행 결과: not found. 따라서 Apache 코드의 부분 재사용/차분 시험을 권장하나 전체 엔진으로 채택하지 않는다. 이 결과는 기존 일반 보고서에서 미확인이었던 공개 후보를 좁힌다. TAKT의 2024-12-31 통합 법령 버전과 골든의 2020 버전을 명시적으로 분리한다.

### 4.2 타코그래프 원시 데이터 파서

| 도구 | 입수·라이선스·규모 | 확인 가능한 기능 | 알려진 결함 또는 미확인 |
|---|---|---|---|
| traconiq/tachoparser | https://github.com/traconiq/tachoparser ; v0.2.0 AGPL-3.0 https://pkg.go.dev/github.com/traconiq/tachoparser@v0.2.0 ; 코드/원시 사례 총 크기 not found | Go dddparser, 카드/VU, 1세대·2세대·2세대 v2, JSON 및 인증서 기반 검증; go test | 공개키 준비 필요, 공개 대표 운행 정답셋 및 모든 기종 파싱 성공률 not found. AGPL 조건 확인 후 통합. |
| way-platform/tachograph-go | https://github.com/way-platform/tachograph-go ; MIT, v0.18.2(2026-08-03) https://pkg.go.dev/github.com/way-platform/tachograph-go ; 공개 .DDD 수·규모 not found | Go SDK 및 CLI, parse/authenticate/anonymize/marshal, golden_test.go | 이슈 #39 실제 Gen2 VU 서명 실패 보고, #36 길이 불일치, #43 control card 거부, #30/#38 익명 샘플 요청. 해당 이슈의 모든 릴리스 재현 여부 not found. https://github.com/way-platform/tachograph-go/issues |

코드와 데이터 라이선스 별도 확인. 파서 출력에는 실제 개인·차량 식별자가 포함될 수 있으므로 접근 권한과 익명화 검증 없이 원시 파일을 저장소에 올리지 않는다. 파서의 성공/서명 인증은 HOS 준수 판정과 독립이다. 두 파서의 차분 검증으로 같은 파일에 대한 활동 시작·종료·분류를 비교하되 두 파서가 같은 오류를 공유할 수 있으므로 자체 법령 정답도 필요하다. 관련 활동 기록 규격: https://eur-lex.europa.eu/eli/reg/2014/165/oj/eng . 적법하고 대표성 있는 유럽 기사 원시 .DDD 공개 데이터셋 및 그에 대한 독립 법적 판정 정답: not found.

### 4.3 VROOM 및 PyVRP — 기존 OR-Tools 외의 실용 후보

[구현] VROOM, BSD-2-Clause, C++20, https://github.com/VROOM-Project/vroom ; API https://github.com/VROOM-Project/vroom/blob/master/docs/API.md . 입수: 소스 clone/build 또는 배포 패키지, README에 따라 버전 고정. 제공 예제 example_1/2/3 JSON 및 솔루션, 전체 테스트 수·바이트: not found. 다차원 pickup/delivery, vehicle steps, max_travel_time, break time_windows/service/max_load 지원. -c(plan mode)는 고정 steps로 ETA를 구하고 load, precedence, missing_break, max_travel_time 등 위반을 보고한다. 예제 3은 과적 및 시간창 위반 경로용: https://github.com/VROOM-Project/vroom/blob/master/docs/example_3.json ; https://github.com/VROOM-Project/vroom/blob/master/docs/example_3_sol.json . 이 링크는 API 문서에 열거된 예제이며 내용 실행은 미실시.

장점: 정차별 용량/수거-납품 선후/시간창의 독립 비교 및 지정 휴게 검증. 한계: 지정된 vehicle break와 총 여행시간만으로 연속 운전 후 적격 휴게, 분할 순서, 기사 교대, 과거 주간 이력 및 일일·주간휴식 채무를 판정할 수 없다. VROOM 입력 time_windows는 서비스 시작 기준이므로 완료 기준인 TAKT 납기와 의미가 다를 수 있다. 변환 예: 완료기한 b, 서비스 s이면 서비스 시작 상한 b-s(서비스가 연속이고 setup을 포함한 경우). VROOM의 route-plan 결과가 위반 0이라도 HOS oracle을 별도로 호출한다.

[구현] PyVRP 0.14.0 문서 https://pyvrp.org/stable/ 는 EU/US HOS 자동 휴게를 Enterprise 기능으로 분류한다. 공개 core의 차량 용량·시간창·교대길이·다중회차 기능과 구분한다. 상용 HOS 구현 코드·이용가격·독립 검증 케이스/규모: not found. 이 기능을 오픈소스 무료 HOS 대체로 세지 않는다.

## 5. 신규 경로 상호의존 벤치마크와 물리 자원 검증

### 5.1 Sartori–Smet–Vanden Berghe: 실제 화물 인계와 HOS를 연결하는 연구

[연구] Carlo S. Sartori, Pieter Smet, Greet Vanden Berghe (2022), Scheduling truck drivers with interdependent routes under European Union regulations, European Journal of Operational Research 298(1), 76–88, https://doi.org/10.1016/j.ejor.2021.06.019 ; https://www.sciencedirect.com/science/article/pii/S0377221721005348 . 화물 환적이 다른 기사 경로의 일정에 영향을 주므로 라벨을 경로 간 전파하는 방법을 제안했다. 공개된 실험 설명상 기존 TDSP-IR 인스턴스 부재로 Sampaio et al. 인스턴스를 변경하고 PDPT 삽입 휴리스틱으로 생성했다. 4≤n≤300, 1≤m≤22, 0≤|A_P|≤34 (n 노드, m 경로, A_P 선후 의존 간선 집합). 정확한 인스턴스 개수/파일·Appendix E.1 전체 생성 절차·코드 공개 라이선스: not found. 논문 전체 접근에 제한이 있으므로 범위와 공개 실험 설명만 사용한다. 단일 근무일, 45분 휴게 중심이고 분할 및 일간 휴식 미고려: 주·두 주 검증용이 아니다.

[연구] 동일 저자 (2022), Truck driver scheduling with interdependent routes and working time constraints, EURO Journal on Transportation and Logistics 11, 100092, https://doi.org/10.1016/j.ejtl.2022.100092 . 여러 유형의 경로 시간 의존성을 두 단계 탐색으로 처리하며 단일일 완성시간을 최소화한다. 저자 설명에서는 최소 시차 외 동시·겹침·최소/최대 시차에 기존 라벨 전파가 한계가 있었음을 밝힌다. https://cssartori.github.io/projects/project-3/ . 논문 OA; 명시적 실행 패키지/소스·전체 인스턴스·그 라이선스·건수: not found. 방법 재현은 아래 실제로 배포된 부모 데이터에서 시작하되 연구의 정확한 동일 인스턴스라고 부르지 않는다.

[제안] 인계 i,j의 서비스 시작 t_i,t_j(분), 공급 작업시간 s_i(분), 이동/환적 준비 δ_ij(분), 최대 대기 u_ij(분)를 사용한다.

$$
t_j\ge t_i+s_i+\delta_{ij},\qquad
t_j-(t_i+s_i)\le u_{ij}\quad\text{(최대 대기 제약이 있는 경우)}
$$

동시 작업이면 t_i=t_j, 두 활동이 겹쳐야 한다면 max(t_i,t_j) < min(t_i+s_i,t_j+s_j) 등 명시적 가드(양의 겹침). 이는 본 보고서의 사건 기반 정규화이며 논문 기호를 복사한 것이 아니다. 동일 트랙터와 트레일러는 동시에 두 위치에 존재할 수 없으며, 실제 화물 인계 이벤트 전에는 j의 적재량에 해당 화물이 포함될 수 없다. 각 기사 경로의 HOS가 독립 참이더라도 인계가 거짓이면 전체 불가.

### 5.2 Sampaio 및 Lyu–Yu 공개 환적 자료

| 자료 | 입수/권리/규모 | 검증 가능 | 검증 불가 |
|---|---|---|---|
| Afonso Sampaio, Martin Savelsbergh, Lucas Veelenturf, Tom Van Woensel (2020), Networks 76(2), 232–255, https://doi.org/10.1002/net.21963 | Mendeley v2, https://data.mendeley.com/datasets/pywzcgyzrv/2 , CC BY 4.0, v1에는 50/75/100 요청군과 README 4.2 KB 명시 https://data.mendeley.com/datasets/pywzcgyzrv/1 ; v2 ZIP 크기·총 파일 수 not found | 수거/납품·중간 인계, 기사 가용시간 블록 및 동기화 | crowdshipping 모형이므로 EU 대형차 HOS, 축하중, 실제 트레일러 교환, 온라인 미래정보 제한 미검증 |
| Zefeng Lyu, Andrew J. Yu (2022), Data For: The Pickup and Delivery Problem with Transshipments, Mendeley v4 https://doi.org/10.17632/w925jygjct.4 | https://data.mendeley.com/datasets/w925jygjct/4 ; CC BY 4.0; Examples, PDPT, PDPT-vehicle, PDPTWT, Results 폴더. 총 크기 및 인스턴스 수 not found | 결과와 입력을 이용한 인계·선후 조건 오류 검증; PDPTW-T는 Sampaio 원본 변형 | HOS 자체, 차량 형상/트레일러 차체 모델, 실제 공장망은 미제공 |

[연구] Sampaio 논문의 §5.7, 9시간 지평·3시간 비중첩 기사 가용 블록, 혼합/장거리 클래스별 50/100 요청 각각 10개, 합계 40개 사례에서 환적 허용 시 기사로 처리할 수 있는 요청이 평균 22% 더 많았다고 보고한다. 겹치는 3시간 블록의 다른 실험에서는 양쪽 모두 전체 요청 처리 가능했고 필요 기사 수를 비교했다. https://doi.org/10.1002/net.21963 (Figure 8/9). 이 22%는 HOS 완화·휴게 손실의 추정치가 아니다. 기사 가용성이 제한되고 인계가 가능한 모형의 비교로서 TAKT에 새 인계 실험을 추가할 근거다. 원문 집계 수치와 우리 재실행 결과를 별도 열에 보관한다.

### 5.3 트럭-트레일러 분리 자료

[연구] Branch-and-price and adaptive large neighborhood search for the truck and trailer routing problem with time windows, Computers & Operations Research 83 (2017), 28–44, https://doi.org/10.1016/j.cor.2017.01.020 . 50/100 고객 벤치마크의 일부 최적해를 제공하고, 트럭 단독으로만 접근 가능한 고객 및 분리 가능한 트레일러를 다룬다. 이번 확인에서 저자 명단과 해당 논문의 원본 다운로드 위치·인스턴스 전체 크기·명시 라이선스: not found. 서지 제목/권·쪽/초록 확인: https://www.sciencedirect.com/science/article/pii/S0305054817300266 . 
[데이터] Ahmad Bassaleh (2026), The Electric Truck and Trailer Routing Problem with Time Windows, Zenodo v1, https://zenodo.org/records/20623639 , E-TTRPTWData-main.zip 135.3 kB, 표시 MD5 933e962c50fa793f73bd89a105959bf2. truck-only 고객/c2 차량 고객, 충전소, 시간창, 서비스, 트럭/트레일러 별도 용량·비용, 에너지 계수를 제공한다고 명시한다. Rights의 구체적인 라이선스 식별자와 인스턴스 총수: not found; Copyright AhmadBassaleh 표기. 재배포 보류. 일반 트럭+트레일러를 모델링하는 벤치마크이지 세미트레일러 트랙터 조합의 실제 연결 및 축중량을 보장하지 않는다. 따라서 입력 구조 참고 및 변환 시험만 하고, 에너지 제한을 제외한 조건을 별도 변형 ID로 기록한다.

[제안] 정차 이벤트별 화물 위치 보존은

$$
\sum_{h}x_{f,h}(t)+\sum_{p}x_{f,p}(t)+x_{f,delivered}(t)=1
$$

로 검사한다. x는 분할 불가능 화물 f의 트레일러/시설/납품완료 위치에 대한 0/1 값; 수량 분할은 합=원래 수량으로 일반화. 연결 행렬 z_kh(t)∈{0,1}에 대해 Σ_h z_kh≤1, Σ_k z_kh≤1(단일 트레일러 조합 가정). 화물의 질량 합·부피·허용 중간 상태를 매 수거/하역 이벤트 뒤 확인한다. 규격 출처가 아닌 자체 테스트 계약이다. 참고: https://doi.org/10.1016/j.cor.2017.01.020 ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md .

## 6. 동적 배차 재현 패키지와 HOS 전용 역사적 벤치마크

### 6.1 EURO Meets NeurIPS 2022 Vehicle Routing Competition

[구현/경진대회] https://ortec.github.io/euro-neurips-vrp-2022/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart . Wouter Kool, Danilo Numeroso, Abdo Abouelrous, Robbert Reijnen 등이 기여한 quickstart. Python controller/environment, C++ HGS-VRPTW 기준 solver, 정적·동적 인스턴스와 결과, final_results.ipynb. main 트리 SHA 77a1a24e6b30baf3aab8931c020302c3975ca77e에서 instances 디렉터리 465개 파일, results 디렉터리 3000개 파일(트리의 blob 수, 서로 다른 인스턴스/실험 회수라고 단정하지 않음). https://api.github.com/repos/ortec/euro-neurips-vrp-2022-quickstart/git/trees/main?recursive=1 . 전체 저장 용량 not found. 코드 MIT, 데이터 CC BY-NC 4.0, 원문 https://github.com/ortec/euro-neurips-vrp-2022-quickstart#license . 상용 게임 데이터 내장용으로는 사용하지 않는다.

입수 후 README의 예시: ./install.sh ; python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh . 실행 환경·버전 고정. 연구 경진대회는 2022년에 종료됐고 최종 리더보드/발표 자료는 https://euro-neurips-vrp-2022.challenges.ortec.com/ . 한 epoch의 알려진 주문 및 반드시 지금 배차해야 하는 must-go 주문을 제공한다. OptiML 공개 구현은 정적·동적 성능 비교 스크립트 제공: https://github.com/N-Wouda/Euro-NeurIPS-2022 ; 별도 코드 라이선스 not found(사용 전에 확인). 공개 결과를 재현할 때 전체 미래 실현 주문을 읽는 solver는 온라인 비교에서 제외한다. 알려진 결함/범위: 원래 VRPTW/dynamic VRPTW 대회이므로 HOS, 제조공장의 동시 BOM 수요, 트레일러 교체를 인증하지 않는다. 2022 원본 점수와 HOS를 추가한 변형 점수를 직접 비교하지 않는다.

### 6.2 직접 HOS 벤치마크: 증거 등급을 올리는 방법

기존 보고서의 Goel 배포 페이지를 기준으로만 유지한다: Asvin Goel (2009), Vehicle Routing and Scheduling with Drivers’ Working Hours, Transportation Science 43(1), 17–26, https://doi.org/10.1287/trsc.1070.0226 ; https://www.telematique.eu/research/downloads/ . VRTDSP_Instances.zip, Solomon 변형, 분 단위. 정확한 공개 ZIP 크기·재배포 라이선스 not found. Goel–Irnich (2017), Transportation Science 51(2), 737–754, https://doi.org/10.1287/trsc.2016.0678 ; 공개 기술 원고 https://aigaion.telematique.eu/index.php/attachments/single/223 은 미국 HOS 프로필의 정확 최적화 연구임에 유의한다. 논문 해와 전체 실행 코드는 별개다.

추가 비교 근거: Christian Tilk (2016), Branch-and-Price-and-Cut for the Vehicle Routing and Truck Driver Scheduling Problem, Mainz working paper 1616, https://ideas.repec.org/p/jgu/wpaper/1616.html ; 관련 학위 자료 https://openscience.ub.uni-mainz.de/server/api/core/bitstreams/91d9c70c-b51f-4edd-97a1-6f36c5c5cc07/content . 원문 색인에서 25고객 전체와 50고객 44/56건을 2시간 이내 최적으로 풀었다는 결과를 확인했다. 이는 HOS의 운송능력 감소율이 아니라 최적화 알고리즘의 성능 및 해의 확정성 기준이다. 미국 규칙을 EU 검증기로 오인하지 않는다. PDF 직접 판독/스크린샷 검증 및 실행 패키지/라이선스: not found. 이 결과는 원문 전체 표를 대체하지 않으므로 해 파일이나 논문 표의 정확한 값을 확인한 후에만 최적값 회귀를 확정한다.

[제안] 정답 z*의 최적성이 입증된 동일 인스턴스·동일 목표에서 minimization gap=100(z-z*)/|z*| (%). 최적값이 없고 하한 LB>0만 있으면 100(z-LB)/LB를 상한-하한 상대차로 별도 표시한다. 비용 단위가 다른 문제, 차량 수 우선 사전식 목적과 거리 합을 단순 합친 점수, HOS 변경판끼리의 gap 비교는 금지한다. 검증 단계: 원본 해 판정 → 변형 HOS 시간창 추가 → 작은 완전탐색 최적성 → 규모 확장. 원본 거리 변환은 배포 페이지 그대로 τ_min=floor(Euclidean coordinate distance), distance=τ_min/12, τ_tick=2τ_min. 거리 단위를 km로 재명명하지 않는다.

## 7. (a)–(c) 재사용 가능한 증거로 정의하는 결정·수치

### 7.1 정보 가용성과 표준 비교

[제안] 사건 시각 t에서 실제로 알고 있는 정보 I_t={현재 자원 위치, 적재 상태, 기사별 활동 이력, 공개된 주문, 예측 도로시간, 확인된 휴게지 상태}로 제한한다. 결정 a=(기사, 트랙터, 트레일러, 방문 순서, 휴게/휴식/인계 일정, 수거·납품 수량). 과거 실측 또는 계획 파일을 현재 의사결정 시점 이후에 실현된 정보로 읽지 않는다. DDD는 기사 활동 사후 감사, DT-DISPO는 계획 분포, DT-CARGO는 차량 이동 관측, 대회 controller는 온라인 접근권한 검증에 각각 사용한다. 출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://doi.org/10.1016/j.dib.2026.113019 ; https://doi.org/10.1016/j.dib.2023.109246 ; https://eur-lex.europa.eu/eli/reg/2014/165/oj/eng .

고정 경로 판정 표준의 최소 형태는 동적 계획법/라벨링 또는 작은 MILP/제약 탐색: 상태 S에는 기사 이력과 현재 활동, 차량·적재 위치, 고객 시각이 들어간다. 사건 a에 대해 S'=T(S,a), 경로 가능 집합 L_{i+1}={T(s,a):s∈L_i, a∈A_i, guards(s,a)=true}. 각 정차 이후 가능 집합이 비면 불가(탐색을 제한했으면 UNKNOWN). 인계 제약의 경로 간 시간 동기화가 필요하면 §5.1 형태로 추가한다. 독립 참조: Goel (2010), Transportation Science 44(4), 429–441, https://doi.org/10.1287/trsc.1100.0330 ; Sartori 외 (2022), https://doi.org/10.1016/j.ejor.2021.06.019 . 법적 시간 가드의 자세한 내용은 기존 Q119 원문을 유지한다.

### 7.2 용량 감소의 수치와 전이 조건

| 수치 및 종류 | 분모/조건 | 이전 가능 여부 |
|---|---|---|
| 14.29% [법정값으로 산술] | 반복적 270분 운전+45분 휴게의 315분 중 휴게 비중 | 연속 운전·휴게만 있는 가정, 24시간/주간휴식 및 도크 대기 제외. https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 6.6–9.1% [기존 조사에서 환산] | Goel–Vidal 2012 작업논문 Table 4의 무HOS 차량 수 411 대비 HOS 440/447/452, 동일수요 가정 1−411/N | 기존 원문의 공개 원고 기반 수치를 재사용하고, 새 독일 데이터에서 측정한 값으로 주장하지 않음. https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf ; 최종 출판 DOI https://doi.org/10.1287/trsc.2013.0477 . |
| 22% [인계 관련 별도 연구] | §5.2 Sampaio의 9h/3h 블록 모형에서 환적 허용 시 처리 요청 수 상대 개선 | HOS 감산율이 아니다. 기사 가용 제약+환적 상호작용에 대한 조건부 비교. https://doi.org/10.1002/net.21963 |
| 실측 차량 운전시간 분포 [재계산 대상] | DT-CARGO 관측 유효 시간 | 실제 기사 휴게 및 근로가 미표지여서 HOS 감산율로 환산 불가. https://doi.org/10.1016/j.dib.2023.109246 |
| 실제 공장 납품의 HOS 기인 용량 감소 [미확인] | 동일 차량·기사·트레일러·수요의 ON/OFF 쌍 | not found. TAKT 보류판에서 산출할 값. |

[제안] 각 시드 s에서 Q_{0,s}, Q_{1,s}는 동일 H 동안 실제 납품 완료 팔레트(또는 kg, 둘을 혼용하지 않음), 0은 HOS OFF 반사실, 1은 HOS ON. OFF는 오직 모형 실험용이며 운행 승인용이 아니다. 동일 자원 수에서 손실률:

$$
L_s=100\left(1-\frac{Q_{1,s}}{Q_{0,s}}\right),\quad Q_{0,s}>0.
$$

비율과 함께 절대 ΔQ_s=Q_{1,s}-Q_{0,s}를 보고한다. 분모 0은 NA, 쌍 수 및 제외 수 기록. 목표 서비스 수준을 동일하게 유지할 때 필요 자원 증가율 = 100(N_1/N_0−1). 운송능력 감소율과 필요 차량 증가율은 역수 관계를 가정할 때만 환산 가능하다. 목표 수준과 차량/기사/트레일러 조합 및 최적화 종료 조건을 공개한다.

휴게가 원래 도크 대기에 포개질 수 있으므로 [제안] 기사 d의 실제 적격 휴게/휴식 시간 집합 B_d와 HOS OFF의 동일 고정 경로에서 원래 휴게를 배치할 수 있는 정차 유휴시간 집합 W_d(모두 틱)에 대해 관측/대조 가능할 때 추가 점유시간 |B_d \ W_d|·30초. 고정 일정의 설명적 시간 분해에만 사용하고, 서로 다른 재배차 결과의 사건을 시각만으로 일치시켜 인과량으로 해석하지 않는다. 기사 휴식 중 교대 운전이 있으면 트랙터 정지와 다를 수 있다. 따라서 트랙터별 상태 분포, 트레일러의 실제 이동 및 화물의 납품 완료량으로 용량을 분리한다. 활동의 적격성 근거 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

## 8. (e) 재현 시험 계약 — 기존 합성 테스트에 추가하는 공개 자료 기반 검증

### 8.1 획득과 봉인

[제안] 각 데이터 항목의 manifest: datasetId, sourceURL, DOI, version/commit, downloadUTC, licenseURL, licenseStatus, byteCount, SHA256, schemaVersion, normalizationCodeSHA, ruleVersion, sampleCount, missingCounts, role(train/heldout), originalToDerivedMap. 원본 읽기 전용, 변형은 별개 ID, 접근권한 미확인 자료는 로컬 확인용 접근조차 권리 확인 절차를 따른다. 저장소에는 확인한 사용권 범위만 저장하고 원본 공개 다운로드 링크와 자체 fixture를 우선 공유한다. 규칙 버전별 적격성을 기록. 30초 틱에서 실제 초 단위 원시 로그를 판정할 때, 운전 상한 경계는 실제 시작/끝 초로 유지하거나 보수 반올림(운전 올림·휴게 내림)하고 손실된 초를 기록한다. 분 단위 합성 자료는 정확히 2틱/분. 기존 30초 HOS 상수와 완전한 규칙 지원 여부는 분리.

### 8.2 개발 기준판과 독립 보류군

| 실험층 | 개발/기준 | 보류 | 판정 |
|---|---|---|---|
| A 활동 로그 | driver-hours 연속 초과 및 정상 골든; 자체 법령 계산 | 역순 분할, 연말 두 주, availability, Art.8 미판정 | 같은 규칙 버전에서 기대 초과량/위반 종류 일치, 미평가 명시 |
| B 경로 계획 | Goel 25 고객 일부, VROOM 예제, 기존 TAKT 작은 경로 | 별도 50/100 고객 원본, 서로 다른 군; HOS 규칙이 일치하는 사례만 | 정답 일정 리플레이, 위반 0, 정확해에 대한 gap; 제한 시 UNKNOWN |
| C 기사-경로 인계 | Sampaio 50 요청군, 자체 두 기사 fixture | 100 요청군/다른 사례 및 §8.3 B 케이스 | 인계 선후/시간창/적재 일치, 차량과 기사 동시점유 금지 |
| D 관측 자료 | DT-DISPO FF1 시간순 앞 70% 관측 운영일, DT-CARGO 선정 일부 차량 | FF1 나머지 날짜 30%, FF2 별도 외삽, DT-CARGO 차량 ID 분리; 회사 전체 보류도 검토 | 시간창·운행시간 분포 및 결측률. HOS 실측 정확도라고 부르지 않음 |
| E 동적 배차 | 대회 quickstart 고정 공개 인스턴스의 기본 정책 | 별도 인스턴스/수요 시드. 이미 공개된 과거 대회 hidden test는 우리에게는 신규 봉인 집합으로만 지정 | epoch 이후 실현 주문 접근 금지, 동일 계산예산 |
| F 제조 판 | Leipzig, 기존 켜진 모델/동일 시드 | Regensburg 또는 Skoda 별도 보류, 30쌍 제안 | 법적 위반 0, 자원별 물량/OTIF/비용 별도 검증 |

개발/보류 비율, 30쌍은 자체 설계 결정이지 문헌상 표준 표본 수가 아니다. 실제 분할 파일 목록과 해시는 입수 후 고정해야 하므로 not found. 관련 직접 출처: https://github.com/rucinpk/driver-hours/tree/main/tests/golden ; https://www.telematique.eu/research/downloads/ ; https://data.mendeley.com/datasets/pywzcgyzrv/2 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://github.com/TUMFTM/dt-cargo ; https://ortec.github.io/euro-neurips-vrp-2022/ .

### 8.3 완전히 지정된 신규 합성 반증 사례: 선행 휴게가 다른 경로에 미치는 효과

[제안] 아래 입력은 공개 자료의 원본 행이 아니라 Sartori–Sampaio의 경로 의존성에 근거한 자체 축소 fixture. 법령: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 인계: https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1002/net.21963 .

시간 단위 분(런타임 2틱/분). A,B 두 기사, K1,K2 트랙터, H1,H2 트레일러, 하나의 화물 F(단위 4팔레트, H1/H2 각각 5팔레트 용량). 화물은 H1에 이미 적재. 시각 0의 운전자 A 연속운전 240분, 일일운전 240분, B는 0분; A 근로 누적 240분, 충분한 일일·주간휴식 기한과 근로 이력(다른 가드 여유) 가정. A는 P에 있고 P→X 운전 30분, X→Y 운전 60분. P는 적격 휴게 가능, X는 보안상의 이유로 적격 휴게 불가. B는 X에서 대기하며 법적으로 가용; 화물 인계에 두 기사 각각 15분 근로가 필요. X의 인계 시작 시간창 [0,90]분, Y의 배송 완료기한 165분; 인계 후 B의 X→Y 60분, Y 하역 15분. A가 X에서 더 운전해야 하는 별도 경로는 없음.

| 변형 | 일정 또는 불가능 증명 | 기대 결과 |
|---|---|---|
| A0 HOS OFF, 인계 허용 | A 0–30 운전, 30–45 인계, B 45–105 운전, 105–120 하역 | 4팔레트, 완료 120분. OFF는 시험만 |
| A1 HOS ON, P 선행 휴게 계획 및 인계 | A 0–45 휴게, 45–75 운전, 75–90 인계, B 90–150 운전, 150–165 하역 | 4팔레트, 완료 165분 |
| A2 HOS ON, P 휴게 없음, B 인계 허용 | A 0–30 운전으로 c=270, 30–45 인계 근로, B 45–105 운전, 하역까지 120분; A는 그 뒤 운전하지 않고 적법 휴게가 가능한 장소로의 합법적 후속 활동이 필요 | 운전 한도만으로 인계 작업을 불가 처리하지 않음; 전체 A 후속 휴식 가능 여부는 별도. X에서 운전 없이 휴게 가능한 장소로 이동할 수 없다는 조건을 추가하면 전체 일정은 불가/UNKNOWN |
| B1 보류: B가 X에서 추가 기사 근로로 75분부터 100분까지 인계 불가, A는 P에서 먼저 쉬고 와야 함(A2 대안 제외, A가 X에서 추가 운전 필요) | A1의 75분 인계 시작 불가, 100분 이후 시작은 90분 시간창 초과 | 불가 |
| B2 보류: A1과 동일, X에서 H2에 이미 2팔레트 있음 | 2+4=6>5; 다른 하역/차량 없음 | HOS 시간은 가능해도 물리적 불가 |
| B3 보류: A1 도중 저장/복원, X에서 K2로 교체하지만 기사 A의 활동 이력 유지 | 복원 전후 같은 운전·근로 상태, 새 트랙터로 인한 리셋 없음 | 완전 동일 로그; H1/H2 및 F의 실제 인계 이벤트 확인 |

A1은 최소시간 최적해라고 주장하지 않고 주어진 합법 일정의 증인으로 사용한다. A2는 HOS 연속운전 상한과 기타 작업의 구분을 시험하는 부분 경로이며 종료 시 전체 규칙 및 휴식 의무를 계속 평가한다. A1은 P에서 휴게 선행이 허용된다는 점을, B1은 두 경로의 국소 feasibility가 함께 성립해야 한다는 점을 검증한다. 전체 일정 종료 후 휴식 가능 장소가 없으면 단순 납품 완료를 완전 합법으로 승인하지 않는다.

### 8.4 쌍대 실험과 기여 분리

[제안] 동일 외생 난수 스트림 및 동일 H(24,780틱), 초기 기사 이력과 위치를 고정. HOS 반사실은 안전 규칙 해제의 운영 권고가 아니다.

| 팔 | 변화 | 목적 |
|---|---|---|
| P0 | 현재 코드 켜짐 | 실제 기준판 |
| P1 | HOS만 OFF, 다른 제약·배차 계산예산 동일 | 모형상의 제약 효과 기준 |
| P2 | HOS ON, 동일 자원 수, 독립 상태 oracle | 정확한 제약의 효과 |
| P3 | P2 + 기사 교대 허용, 기사 수 동일 | 재배치 효과 |
| P4/P5/P6 | P3 + 기사/트랙터/트레일러 각각 한 개만 추가 | 한계 기여 |
| P7 | P3 + 기사 및 트랙터 동시 추가 | 교호작용 |

각 시드 s의 완료량 Q_s(d,k,h), Δ_d=Q(d+1,k,h)−Q(d,k,h), Δ_k 및 Δ_h도 동일. 교호작용 J_dk=Q(d+1,k+1,h)−Q(d+1,k,h)−Q(d,k+1,h)+Q(d,k,h). 단위는 고정 지평당 팔레트(또는 kg); 서로 중복된 원인을 더해 전체 HOS 손실을 이중 계산하지 않는다. P1 대 P2는 HOS 효과, P0 대 P2는 현행 구현 교정 효과로 따로 읽는다.

쌍별 차이 x_s에 대해 표본 평균 x̄=Σx_s/n, 표본 SD=sqrt(Σ(x_s−x̄)^2/(n−1)), 95% paired t interval x̄±t_{0.975,n−1} SD/sqrt(n) (독립 시드 차이, n>1). 비대칭이면 짝 단위 bootstrap도 별도로 사전 정의. OTIF 분모는 내부 정의대로 run 안에 만기가 도래한 작지 전체, 분자는 만기까지 완료한 작지. 미완료를 제외하지 않는다. 총비용만으로 판단하지 않는 이유는 내부 지각비용의 종료 시 청구 문제(00-PROJECT-BRIEF.md L22, 공개 URL not found). 문헌의 HOS 비교 참고: https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf ; 실제 지역판 실험 결과 not found.

### 8.5 반증 및 채택 판정

| 대상 | 실패하면 무엇이 기각되는가 |
|---|---|
| 법령 경계 골든 | 단 한 건의 불법 경로 승인 → 해당 oracle 법적 건전성 기각; 미평가를 합법으로 표시해도 실패 |
| 작은 정확해 | 가능 증인 존재 시 완전 탐색이 INFEASIBLE → 완전성 기각. 제한 검색 UNKNOWN은 별도 보고 |
| 독립 파서/검증기 | 구간 분할·동일 주 경계·30초 반올림 오류 → 파이프라인 보정 전 판정 보류 |
| 경로 인계 | 인계 전 화물 도착, 동시 이중 배정, 중간 과적, 기사 이력 리셋 중 한 건이라도 있으면 결합 모델 기각 |
| 재현성 | 같은 manifest/입력의 해시 및 결정적 이벤트 로그 불일치 → 재현 주장 기각 |
| 외부 데이터 | 결측 ID를 기사 활동으로 임의 채움, GPS 정차를 휴게로 확정, 익명 좌표를 실제 공장으로 매칭 → 외적 타당도 주장 기각 |
| 고정 감산율 | 개발에서 맞춘 L이 보류 지역판에서 사전 설정한 오차 범위를 벗어나면 폐기; 예시 5%p는 연구 설계안이고 산업 표준/승인된 마진 not found |
| 용량 효과 | 같은 수요/자원/시드/정보 제약을 지키지 못하면 인과 비교 무효. HOS ON이 항상 일정 비율 감소한다는 가설은 대기 중 휴게 또는 교대로 손실이 없는 보류 케이스에서도 반증 가능 |
| 운영 | 프로젝트 소유자 승인 경제·정시율 판정 계약과 위반 0을 모두 충족하기 전 자동 배차 변경 보류. |

위 판정은 자체 제안. 법적 근거 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 외부 검증 방식 참고 https://doi.org/10.1016/j.ejor.2021.06.019 ; https://github.com/rucinpk/driver-hours/blob/main/docs/REST_ANALYSIS.md ; https://ortec.github.io/euro-neurips-vrp-2022/ .

## 9. 확정된 것, 조건부인 것, 미확인인 것

[확정/구현 확인] 명시된 라이선스의 데이터/코드 후보, DT-DISPO의 실제 배차 기록 규모, DT-CARGO의 이동 기록 규모, 위치 데이터의 버전별 수량 및 제한, driver-hours의 부분 골든 테스트와 외부 rest provider 계약은 해당 배포 원문/메타데이터에서 확인했다. 출처: https://zenodo.org/records/19052657 ; https://github.com/TUMFTM/dt-cargo ; https://zenodo.org/records/14643147 ; https://github.com/rucinpk/driver-hours/blob/main/docs/REST_ANALYSIS.md .

[관행/조건부 연구] 고정 경로 라벨 탐색, 환적 시간 동기화, 온라인 controller는 독립적으로 검증할 수 있다. 하나의 역사적 최적해와 단일일 벤치마크에서 현대 법령의 전체 이력을 증명할 수 없다. https://doi.org/10.1287/trsc.1100.0330 ; https://doi.org/10.1016/j.ejor.2021.06.019 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

[논쟁/불확실] 휴게와 도크대기가 중첩되거나 기사 교대와 차량 배정 방식이 달라지면 분모와 제약이 달라진다. 상기 벤치마크 차량 증가율, crowdshipping의 환적 개선율, 지역 제조망의 납품용량 손실률을 동일 추정량으로 보는 것은 근거가 없다. https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf ; https://doi.org/10.1002/net.21963 .

[not found] 완전 독립형 최신 EU Article 8까지 검증된 오픈소스 엔진, 실제 HOS ON/OFF 쌍대 자동차 부품 운송자료, 공개 기사별 활동·트랙터/트레일러·화물의 동시 연계 자료, DT-DISPO/DT-CARGO 별도 Zenodo 배포 권리의 정확한 식별자, Sartori 실험 전체 파일과 코드·권리, 실시간 주차 가용성의 지역 완전성, TAKT 현행 코드의 실제 회귀 결과. 일부 출처 직접 열기 제한이 있었으므로 부재의 증명이 아니라 이번 조사에서 확인하지 못했다는 의미다. 공개 자원으로 실제 실험을 재실행하지 않았으며, §8의 시험은 실행 계약과 수작업 기대값이다. 보류 분할·시간 한도·시험 수량·인계 조건은 이번 보고서의 제안이고 프로젝트 승인값은 아니다.

## 10. 이 시각이 우리 사례를 바꾸는 점 → 근거 URL

| 권고 | 우리 사례에서의 변경 | 출처 URL |
|---|---|---|
| Q119-D01 | 기존 HOS 단위시험에 공개 골든 및 미평가 상태를 추가. Article 8은 독립 구현 검증 전 완전 준수 표시 금지 | https://github.com/rucinpk/driver-hours/tree/main/tests/golden ; https://github.com/rucinpk/driver-hours/blob/main/docs/REST_ANALYSIS.md |
| Q119-D02 | 독일 실배차 시간창·기사/차량 분리 분포를 회사·일자별 보류 데이터로 사용; FF2 기사 정보는 결측 그대로 | https://doi.org/10.1016/j.dib.2026.113019 ; https://zenodo.org/records/19052657 |
| Q119-D03 | 실제 운행 시간과 정차 분포 보정; GPS 무이동을 적격 휴게로 변환하지 않음 | https://doi.org/10.1016/j.dib.2023.109246 ; https://github.com/TUMFTM/dt-cargo |
| Q119-D04 | 휴게 후보를 실제 위치 집합으로 추가하고 가용성 UNKNOWN을 유지 | https://doi.org/10.1016/j.dib.2024.110277 ; https://doi.org/10.5281/zenodo.14643147 ; https://data.europa.eu/data/datasets/etpa |
| Q119-D05 | 트레일러/트랙터/기사/화물 인계의 경로 간 시차와 중간 적재 검사 추가 | https://doi.org/10.1016/j.ejor.2021.06.019 ; https://data.mendeley.com/datasets/pywzcgyzrv/2 ; https://data.mendeley.com/datasets/w925jygjct/4 |
| Q119-D06 | VROOM 고정경로 위반 예제와 별도 HOS 감사기를 결합 | https://github.com/VROOM-Project/vroom/blob/master/docs/API.md ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| Q119-D07 | DDD 해석은 별도 adapter로 분리하고 두 파서와 골든으로 차분 검증 | https://github.com/traconiq/tachoparser ; https://github.com/way-platform/tachograph-go/issues |
| Q119-D08 | 공개 controller 방식으로 온라인 결정 정보·예산·보류 데이터를 봉인 | https://ortec.github.io/euro-neurips-vrp-2022/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| Q119-D09 | 실측 감산 상수를 수입하지 않고 HOS ON/OFF, 기사 교대, 자원 증설의 paired experiment 수행 | https://www.cirrelt.ca/documentstravail/cirrelt-2012-08.pdf ; https://doi.org/10.1002/net.21963 ; https://doi.org/10.1016/j.dib.2026.113019 |
| Q119-D10 | 데이터·코드별 라이선스 및 해시를 별도 저장; 권리 미확인 또는 NC 자료의 상용 배포 금지 | https://support.zenodo.org/help/en-gb/2-content/21-can-i-get-permission-to-use-a-specific-record ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart#license ; https://github.com/TUMFTM/dt-cargo/blob/main/LICENSE |
