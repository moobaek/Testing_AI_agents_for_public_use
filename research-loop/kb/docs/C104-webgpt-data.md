---
id: C104-webgpt-data
question_id: C104
domain: environment-energy
source: webgpt-data
title: 청정실 평균값을 국소 온습도 대신 쓸 수 있는 조건
origin: platform_all/factory_automation_mvp_web/claude/jena-laya-integration-20261010.md — 같은 시점의 실제 국소 관측만 공정에 연결
---
# C104 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C104 · 클린룸 온습도 공간 대표성: 재사용 가능한 검증 데이터, 벤치마크 및 코드

조사 기준일: 2026-11-29. 대상: TAKT 제조 시뮬레이터, AMS 및 공통 물리 엔진. 조사 방식: 일반 채팅에서 웹 검색, 원 출판사·기관·데이터 저장소·GitHub 파일 직접 열람 및 공개 CSV 계산. Deep Research 미사용.

## 1. 이 시각의 결론

**실제 클린룸의 공개 온습도 로그는 발견했다. 그러나 가동 중인 반도체 클린룸에서 룸 제어 센서와 장비 작업점의 추적성 있는 독립 기준 온습도계를 동시에 측정한 공개 원자료는 not found이다.** 두 결론은 서로 모순되지 않는다.

이번 조사에서 가장 중요한 새 발견은 Noah Everett의 South Dakota Mines 저라돈 클린룸 모니터링 프로젝트다. 공개 CSV에서 두 종류의 온습도 센서가 한 로깅 행에 기록되어 있다. 직접 원자료를 가져와 분석한 결과, Data0.csv의 2,087개 관측 중 MS8607 상대습도 열의 2,002개가 음수였다. 온도는 시간순 보류 시험에서 학습 구간의 고정 보정량을 적용하면 평균오차는 줄어들지만 임계값 초과 검출은 전혀 개선되지 않았다. 즉, 공개 자료가 존재한다는 사실과 검증에 적합하다는 사실을 반드시 구별해야 한다. 원자료 및 코드: https://github.com/Noah-Everett/Cleanroom-Monitoring-System ; https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/Data/Run0001/Data0.csv ; 본 보고서 §5의 직접 계산.

실제 열원과 위치별 공기온도·기류·전력을 같이 검증하는 대체 자료로는 Aalborg University 서버실 데이터가 가장 유용하다. 온습도 다점 계측과 결측·사건 처리에는 냉장 저장실 및 Intel Lab 데이터가 유용하며, 구역과 공용 공조 서비스·에너지의 경계 검증에는 ORNL의 다구역 실험 자료가 유용하다. 어느 것도 반도체 공정 노출 전체를 입증하지는 않는다. 출처: https://zenodo.org/records/17395952 ; https://zenodo.org/records/15130001 ; https://db.csail.mit.edu/labdata/labdata.html ; https://doi.org/10.1038/s41597-022-01858-6 .

| 검증 질문 | 이번 조사에서 확보한 증거 | 결론 |
|---|---|---|
| 실제 클린룸 센서 기록이 있는가? | Everett 2021 공개 코드와 두 CSV | 있음. 단, 공간 배치 및 기준계 검증 불충분, RH 결함 |
| 다점 T/RH 보간·결측·센서 축소를 시험할 수 있는가? | Intel Lab, 냉장 저장실, Bristol 연구실 | 가능. 비클린룸 대체 시험 |
| 열원→공기 전달→장비 위치 T를 계측으로 비교할 수 있는가? | AAU 서버실 | 가능. RH와 반도체 설비는 검증하지 못함 |
| 공조 구역 T/RH와 전달량·전력의 경계를 시험할 수 있는가? | ORNL FRP-2 | 가능. 실제 공정 발열 없음 |
| 동일 룸의 위치/높이별 추적성 기준계 동시 기록과 공정 열·수분 배출 및 공조 전력까지 포함한 공개 반도체 실측인가? | not found | 별도 현장 계측 필수 |

이 보고서는 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C104/webgpt.md 를 GitHub 커넥터로 직접 읽은 후 작성했다. 기존 문서의 Botero-Valencia 데이터, ISO/IEST/EURAMET 일반 해설, Lin 등의 클린룸 연구, 합성 국소 열응답 시험을 그대로 되풀이하지 않고 신규 공개 데이터와 재현성에 집중한다. 일부 기본 표준·물리식은 신규 자료를 어떤 판정에 쓸 수 있는지 명확히 하기 위해서만 다시 참조한다.

### 1.1 근거 등급과 접근 감사

- [확립-직접] 본 조사에서 원 CSV/코드를 실제 읽고 계산한 결과 또는 확인된 문서 조항·물리적 정의. 실측이라고 해서 기준계가 추적성을 보장한다는 뜻은 아니다.
- [확립-보고] 논문 저자 또는 원 데이터 저장소가 명시한 실험 결과·크기·조건. 원 데이터를 본 채팅에서 재실행했다는 뜻이 아니다.
- [관행] 독립 기준계를 사용한 공간 매핑, 교정, 추정 오차 기록 및 사전 판정 계약.
- [제안] TAKT에서 채택할 비교 설계와 식, 입력 스키마, 검증 게이트, 데이터 선정.
- [불확실/논쟁적] 룸 센서 하나로 모든 장비를 대표한다는 주장, 일반 실내에서 얻은 편차를 클린룸에 이식하는 주장, 평균오차 개선이 안전한 임계 검출을 보장한다는 주장.
- not found: 해당 요구사항을 충족하고 확인할 수 있는 자료를 이번 조사에서 발견하지 못했거나 해당 항목의 확인이 불가능했다. 부재를 증명하지 않는다.

검색 범위: cleanroom temperature humidity spatial measurement dataset raw data; semiconductor cleanroom tool reference sensor; thermal stratification CFD experimental benchmark; data center thermal dataset rack inlet power; indoor calibration paired low-cost reference; HVAC multizone energy measurements; 관련 Zenodo, GitHub, Figshare, 학술기관, 출판사 페이지. Everett의 원자료와 기록 코드는 직접 읽었으며 실제 수치 산출에 사용했다. Intel 원 배포 페이지 및 Jung 등의 결과 표, AAU와 ORNL의 논문 본문, 데이터 저장소 파일 목록과 메타데이터를 확인했다. 일부 원문 접근은 403/429/502 또는 캐시 오류로 실패했다. 실행 환경에서는 외부 파일 다운로드 시 DNS 오류가 났다. 대형 ZIP/GZIP은 내려받거나 실행하지 않았고, 라이선스가 검색 결과에 명시되지 않은 경우 이를 추정하지 않았다. 공개 자료의 파일 크기는 저장소 표기값이며, MB가 십진/이진인지 불명확할 때 그대로 표기했다.

## 2. (a) 검증하고 싶은 의사결정과 자료의 최소 요건

[제안] 실제 의사결정은 특정 시각 t에 룸 센서 값만 사용하거나 추가로 이미 관측 가능한 장비 상태·공급 공기·인근 센서 값을 사용해, 장비 i의 공기 노출이 레시피 한계를 벗어났는지 판정하는 것이다. 관심량은 T_i(t) [°C], RH_i(t) [%RH], 알람 상태 및 노출 초과시간 [s]이다. 센서 설치 위치의 값이 관심량 자체인지, 단지 관심 위치를 예측하기 위한 입력인지 구별한다. 장비 내부 밀폐 공정 챔버, 웨이퍼 표면 및 외부 룸의 공기 측정은 다른 물리적 경계다. ISO 14644-3:2019의 설치 성능 시험 범위와 공정 자체 측정 제외: https://www.iso.org/standard/14644-3 .

| 필요한 필드 | 단위/분모 | 검증에서 맡는 역할 |
|---|---|---|
| room_id, tool_id, position_id, position_role | 식별자; 역할=룸 제어, 공기 흡입구, 작업점, 배기, 공급 | 공간 평균과 국소 위치를 혼동하지 않음 |
| x,y,z, sensor_orientation, shielding | m, 설치 방식 | 수평/수직 구배, 복사 영향, 설치 높이 |
| sample_time, received_time, clock_id | s 또는 UTC timestamp | 실제 사용 가능 시각과 계측 시각 분리 |
| T, RH, p, humidity_ratio 또는 dewpoint | °C, %RH, Pa, kg/kg dry air, °C | 습공기 관계 및 관측량 |
| calibration_id, reference_id, uncertainty, response_time | 교정 기록, K/pp, s | 계측 오차를 공간 오차와 분리 |
| tool_state, Q_air, moisture_source, flow | state, W, kg/s, kg/s 또는 m³/s | 국소 발열·수분·수송 모델 입력 |
| supply/return T,w, flow, HVAC electric power | °C, kg/kg, kg/s, W | 공조 서비스 전달량과 시설 전력 경계 |
| recipe_limits, exposure_window | °C, %RH, s | 알람의 합격 기준. 자료로부터 임의 추정하지 않음 |
| independent_local_reference | °C, %RH | 평가 시에만 공개하는 정답 위치 |

위 필드는 프로젝트 제안 계약이다. 근거가 되는 계측 범위는 ISO 14644-3 https://www.iso.org/standard/14644-3 , 열환경 계측기 특성은 ISO 7726 https://www.iso.org/standard/78238.html , 실제 좌표와 전력/기류 자료의 사례는 https://zenodo.org/records/17395952 , 구역 공조 계측의 사례는 https://doi.org/10.1038/s41597-022-01858-6 이다.

결정 시점의 정보집합을 다음처럼 명시한다.

$$\mathcal I_t=\{y_{r,k},q_{i,k},\dot m_{i,k},s_{i,k},\mathbf r_i,\theta: t^{receive}_k\le t\}.$$

y_r는 룸 센서 관측, q_i는 가용한 국소 발열량 [W], dot m_i는 가용한 공기 질량유량 [kg/s], s_i는 가동상태, r_i는 위치 [m], θ는 훈련 집합에서만 고정한 계수다. 독립 장비 기준계의 동시 관측 z_i(t)는 평가용이며 입력에서 제외한다. 지연된 패킷을 실제보다 먼저 사용하지 않는다. 수신 시각이 없는 자료에서는 데이터가 즉시 전달됐다고 가정하는 대체 벤치마크까지만 인정한다.

[제안] 관측 단위는 (case, position, height, state, time, variable)의 유효 동시 쌍이다. 통계적 일반화의 단위는 그 행 자체가 아니라 독립 사건/실험/장비/공간이다. 센서 100개 × 10,000행을 독립적인 공장 사례 100만 건이라고 계산하지 않는다.

## 3. (d) 신규 공개 자료 인벤토리 및 활용 한계

### 3.1 D01 — South Dakota Mines Cleanroom Monitoring System: 실제 클린룸 로그

Noah Everett (2021), South Dakota Mines, Richard Schnee의 저라돈 클린룸 모니터링 프로젝트. 학술 논문 venue/DOI: not found. 기관 연구실 학생 프로젝트로 공개된 코드와 데이터이며 반도체 생산설비 현장인지는 not found. 저자는 Raspberry Pi에 연결한 DHT22, MS8607, PMSA003I, SGP30 네 종류의 센서를 설명하고 있다. T/RH는 DHT22 및 MS8607에서 기록한다.

- 원 저장소 및 설명: https://github.com/Noah-Everett/Cleanroom-Monitoring-System
- 배포/설치: https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/SETUP.md
- 원자료: https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/Data/Run0001/Data0.csv ; https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/Data/Run0001/Data1.csv
- 디렉터리 API: https://api.github.com/repos/Noah-Everett/Cleanroom-Monitoring-System/contents/Data/Run0001?ref=main
- 코드: https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/Code/config.py ; https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/Code/masterCode_data.py ; https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/Code/dataCode_data.py .

[확립-직접] 파일 메타데이터: Data0.csv 309,289 bytes, Git blob SHA a21fb61de1b3e86316ff44dbd9a188e87c888431; Data1.csv 309,141 bytes, blob SHA 4d669d7aa342afe49c7cb217d4508c7a8ab69361. Data0은 2,087행(헤더 제외), Data1은 2,086행이다. Data1의 파일 내용 전체가 Data0 내용의 접두부와 일치했다. 독립된 두 실험이 아니다. 기록 코드에서 두 파일을 번갈아 저장하는 이유를 확인했다. 합쳐서 두 배의 N을 만들어서는 안 된다. 재현 코드는 §5 참조.

[확립-직접] 두 T/RH 센서는 같은 CSV 행에 기록되나, dataCode_data.py에서 로거가 각 열에 대해 순서대로 읽고 행의 시각을 기록한다. 따라서 완전한 동시 획득이나 두 센서의 개별 취득 시각을 증명하지 않는다. 배치 좌표, 높이, 작업점 역할, 독립 교정 이력, 동시 설비 전력/유량, 센서별 응답시험: not found. 로거와 코드의 용도는 수집 및 그래프 회귀, 자료 결함 및 상대 센서 비교에 한정한다.

라이선스: 공개 GitHub 저장소의 루트 목록에서 명시적 LICENSE를 확인하지 못했다. 코드·데이터의 재배포/상업적 사용 권한: not found. 공개 열람은 오픈소스 사용허가와 동일하지 않다. 원 파일을 TAKT 배포물에 복제하거나 제3자에게 재배포하기 전 권리자의 허가를 확보한다. 본 보고서는 분석 수치와 독립 작성한 재현 코드만 제공한다. 원 자료에서 발견한 RH 음수 결함을 임의로 0으로 보정하지 않는다.

**검증 가능한 것:** 현장 계측 로그 읽기, 중복 파일 판별, 불규칙 샘플링, 센서 간 불일치, 결측·범위 오류 차단, 고정 오프셋 모델의 보류 시계열 실패 사례.

**검증 불가능한 것:** 룸과 장비의 실제 공간 구배, 기준계 정확도, 습도 절대오차, 장비 위치 대표성, 클린룸 에너지 모델. 보류 구간이 같은 약 11분짜리 기록에 속하므로 독립된 장소·공정·날짜의 외부 검증도 아니다.

### 3.2 D02 — Intel Berkeley Research Lab: 공간 보간의 장기 공개 벤치마크

Bodik, Hong, Guestrin, Madden, Paskin, Thibaux (2004), Intel Lab Data, MIT CSAIL 원 배포 페이지. 학술 논문 형식이 아니라 원자료 공개 페이지다.

- 원자료와 좌표 다운로드: https://db.csail.mit.edu/labdata/labdata.html
- 크기: 54개 Mica2Dot 노드, 2004-02-28~04-05, 약 230만 기록, 31 s 간격, 34 MB gzip / 약 150 MB 압축해제. x,y [m] 좌표, 시각, epoch, node ID, T [°C], 보정 RH [%], 조도 [lux], 전압 [V].
- 권리: 원 페이지에서 사용/복제를 허락하고 출판 시 기여자 명시를 요청한다. 표준 SPDX 라이선스 식별자: not found. 정확도·품질에 대한 보증은 없다.
- 알려진 문제: 원 페이지에서 누락 epoch 및 일부 노드의 누락·잘린 기록을 경고한다. 후속 검증에서는 센서 5, 28을 결측이 많아 제외했다. 출처: https://db.csail.mit.edu/labdata/labdata.html ; https://doi.org/10.3390/ijgi12080347 .

활용: 시간 누락 처리, 센서 은닉, IDW/kriging/공간 그룹 기반 보간, 상대적 센서 배치 최적화 및 보류 날짜 검증. 센서 위치의 z, 작업점/룸 제어 역할, 열원 전력, 기류, 추적성 있는 기준계, 센서 응답 계단시험: not found. 따라서 여기서 말하는 target은 숨긴 센서 관측이며 물리학적 진실이 아니다.

**이미 존재하는 재현 비교:** Jung, Seungwoog; Han, Seungwan; Choi, Hoon (2023), Enhancing Indoor Air Quality Estimation: A Spatially Aware Interpolation Scheme, ISPRS International Journal of Geo-Information 12(8), 347. https://doi.org/10.3390/ijgi12080347 ; https://www.mdpi.com/2220-9964/12/8/347 . 논문은 2004-02-28을 모수 선택에 사용하고 02-29~03-03의 네 날짜를 평가하며, 1분 평균과 선형 결측 대체 후 비교한다. 52개 센서가 사용되었고, 최적 이웃 수를 선택해 평가했다. 원 논문의 별도 사무실 자료는 합리적 요청 시 제공이며 공개 다운로드 자료가 아니다. 해당 논문의 저자 코드 공개 여부: not found.

원 논문 표 7, 8의 보고값 일부(본 채팅의 재실행 결과가 아님):

| 방법 | 온도 RMSE [K] | 온도 MAE [K] | RH RMSE [pp] | RH MAE [pp] |
|---|---:|---:|---:|---:|
| IDW | 2.38 | 1.92 | 1.85 | 1.52 |
| ordinary kriging | 2.45 | 2.13 | 1.85 | 1.39 |
| natural neighbor | 2.44 | 2.11 | 1.77 | 1.43 |
| RBF | 5.90 | 4.66 | 7.57 | 5.57 |
| SSI (논문 제안) | 1.86 | 1.78 | 1.55 | 1.23 |
| SSK (논문 제안) | 2.90 | 2.43 | 1.60 | 1.26 |

출처: https://www.mdpi.com/2220-9964/12/8/347 (Tables 7–8, §5.2). 센서별·시각별 정확한 유효 N, 편향·교차오차·지연 결과: not found in the retrieved tables. 온도 RMSE에서 SSI가 IDW보다 낮지만 SSK는 높다. 하나의 방법이 모든 변수에서 우수하다는 일반화를 반박한다. 결측 선형 대체는 미래 시각의 값을 사용할 수 있으므로 온라인 경보 성능으로 전용하지 않는다. 결과는 해당 데이터, 센서 선택, 집계, 비교 방식에 한정된다. 저자들도 실내 구조가 변경되면 센서 그룹 기반 방법이 달라질 수 있음을 한계로 기술한다. 출처 동일.

### 3.3 D03 — 냉장 저장실 온습도 9개 센서: 사건과 샘플링

Henrichs, Elia; Stoll, Florian; Krupitzer, Christian (2025), Towards Self-Adaptive Monitoring of Storage Environments with Distributed Sensor Systems, Proceedings of IEEE ACSOS-C, pp. 85–90. https://doi.org/10.1109/ACSOS-C66519.2025.00033 . 원 데이터 DOI: https://doi.org/10.5281/zenodo.15130001 ; https://zenodo.org/records/15130001 .

[확립-보고] 9개 DHT22 센서의 냉장 저장실 시계열과 사건 기록, 원자료와 처리본, 노트북, Arduino 로거가 포함되어 있다. 로거 코드는 5 s 샘플링으로 설명된다. https://explore.openaire.eu/search/dataset?pid=10.5281%2Fzenodo.15130001 .

| 파일 | 저장소 표기 크기 | 용도 |
|---|---:|---|
| Raw.zip | 5.1 MB | 센서별 원 CSV, 반복 헤더 가능 |
| Preprocessed.zip | 5.8 MB | 반복 헤더 제거 및 결측 NaN 삽입/정렬 |
| DataPreprocessing.ipynb | 12.0 kB | 전처리 재현 |
| DataPreliminaryAnalysis.ipynb | 18.8 kB | 통계·피크 분석 재현 |
| experiment_actions.csv | 5.4 kB | 문 열림·센서 이동 등의 사건 |
| overview.csv | 73.9 kB | 자료 요약 |
| temphum_logger.ino | 4.7 kB | 계측 로거 |
| Arduino_setup_sketch_v1.png | 187.9 kB | 회로 |
| 전체 | 11.2 MB | 기록 보존 단위 |

원 배포 링크: https://zenodo.org/records/15130001 . Raw.zip 파일 MD5: 9af88d88cd9aba6f893e5e76eff2d3dd. Preprocessed.zip MD5: 952eb73cdbc03f5d6319aaf8607c98e6. 다운로드 페이지 재열람은 429, overview.csv 직접 읽기도 429로 실패했다. 라이선스 상세: not found(이번 접근에서 Rights 필드 확인 실패; Zenodo의 기본 라이선스를 개별 자료의 라이선스로 가정하지 않는다). 상업 재사용 전 확인. 전체 기록 수, 센서별 z 및 독립 기준계 여부: not found.

**할 수 있는 검증:** 비정상 사건 주변 시간 정합, 불균일 환경에서 대표 센서 선택, 5 s와 30 s 또는 60 s 집계의 검출 성능 차이, 움직인 센서의 위치 메타데이터 변경 처리, 센서 간 상대 편향. 현장 계측기 절대 정확도, 클린룸의 통상 온습도 범위, 반도체 설비의 열·수분 발생 계수 및 공용 공조 전력은 검증할 수 없다. 저장실의 문 열림 과도응답을 장비 열원 응답과 동일시하지 않는다.

### 3.4 D04 — Bristol 연구실 8개 IoT 노드: 장기 드리프트·데이터 품질

Multi-sensor, multi-device smart building indoor environmental dataset (2023), Data in Brief 49, 109392. https://doi.org/10.1016/j.dib.2023.109392 ; https://www.sciencedirect.com/science/article/pii/S2352340923005024 . 원 데이터: University of Bristol Data.Bris, https://data.bris.ac.uk/data/dataset/fwlmb11wni392kodtyljkw4n2 .

[확립-보고] 연구실의 여러 위치에 있는 8개 Nordic nRF52840 DK 장치의 10 s 주기 T/RH, 압력, 가스, 조도, 가속도, RSSI 및 측정 품질 지표. 2022년 2~9월 사이 약 6개월 측정. CSV를 생성일로 이름 붙이고 1 MB가 되면 압축하며 주별 폴더를 생성한다고 원 논문이 설명한다. 전체 크기, 센서 높이, 추적성 기준계, 개별 센서 교정: not found. 데이터 포털 접근은 502, 출판사 본문 재열람은 403. 데이터 라이선스 상세 및 논문의 전체 저자 목록은 이번 확인에서 not found(논문은 Creative Commons 공개라고 표시되지만 정확한 하위 라이선스와 데이터 권리는 별도 확인 필요).

검증: 장기간 드리프트·연결 장애·다중 센서의 품질 지표 처리. 좌표·높이의 실제 제공 여부를 README에서 다시 확인하기 전 공간 거리 기반 모델의 벤치마크로 확정하지 않는다. 클린룸·공정열 및 독립 기준계 검증은 불가.

### 3.5 D05 — 인하대 다위치 저가 센서 교정 데이터: 비교 실험 설계 자체의 재사용

Knowledge-based Data Discovery Lab @ Inha University (2026), Multi-location Indoor Calibration for Air Quality, 저자들의 공개 저장소 및 논문 후보 Low-Cost Sensor Calibration for Indoor Air Quality Monitoring: A Dataset, Evaluation Scenarios, and a Lightweight Model. 논문 최종 저자·확정 학술 venue·동료심사 결과: not found. OpenReview 링크는 저장소 README에 명시되나 이번 조사에서 논문 전문은 검토하지 않았다. https://openreview.net/forum?id=qFTs4Cqjl8 .

- 원 저장소: https://github.com/inhaKDD/Indoor-Sensor-Calibration-Dataset
- release: https://github.com/inhaKDD/Indoor-Sensor-Calibration-Dataset/releases/tag/Dataset_v1
- 직접 다운로드: https://github.com/inhaKDD/Indoor-Sensor-Calibration-Dataset/releases/download/Dataset_v1/AAAI27_sensors_calibration_datasets.zip
- 크기: 717,543,457 bytes, SHA-256 2327515344c9abf4cb8373ffbdc1e7fda6b11774d4bf25252eced334948c581a (release API에서 확인); https://api.github.com/repos/inhaKDD/Indoor-Sensor-Calibration-Dataset/releases
- 코드/문서 라이선스: MIT, https://github.com/inhaKDD/Indoor-Sensor-Calibration-Dataset/blob/main/LICENSE . 릴리스 ZIP 내 개별 데이터의 재배포 조건과 MIT 적용 범위: not found; 해당 파일의 별도 고지를 확인할 것.

[확립-보고] README는 연구실 동·서·남·북·중앙 5곳에서 2026-01-06~07-06 동안 동기화한 저가 센서 및 참조 센서 측정, CO₂, CO, PM1, T, RH, 문/창 개폐, 재실, 업무시간을 제공한다고 밝힌다. 원 획득 1 s, 1분 간격으로 리샘플링한다고 명시한다. 압축 파일 내부의 원 1 s 자료 포함 여부, 센서별 측정기 모델과 교정 추적성, 정확한 행 수 및 공간 높이는 not found. 아직 대형 압축본을 검사하지 않았으므로 모든 목표의 기준계 성능을 입증했다고 말할 수 없다. 출처: https://github.com/inhaKDD/Indoor-Sensor-Calibration-Dataset/blob/main/README.md .

가장 가치 있는 것은 네 가지 비교 설계다.

| 원 저장소 시나리오 | C104 대응 |
|---|---|
| S1 Reference-efficient | 기준계가 있는 일부 위치에서만 보정 추정 |
| S2 Location-transfer | 새 위치 전체를 보류하여 보정 이전 성능 검사 |
| S3 Long-term drift | 시간 순서를 유지한 장기 교정 안정성 시험 |
| S4 Event-conditioned | 문/창 등 환경 변화 시 보정의 안정성 검증 |

이는 센서 교정 연구의 비교 설계를 공간 대표성 문제에 적용하자는 제안이다. 저가 센서와 기준 센서가 동일 위치에 배치되었다면 그 차이는 우선 계측 차이이지 공간 편향이 아니다. 룸 대표 센서와 국소 기준계의 비교는 서로 다른 위치 쌍으로 재구성해야 한다. 1분 집계 자료에서 초 단위 응답 지연을 식별할 수 있다고 주장하지 않는다.

### 3.6 D06 — AAU 서버실의 실제 장비 열원·위치별 공기온도·전력

Melgaard, Simon Pommerencke; Juul, Thomas; Nielsen, Jesper Ellerbæk; Jensen, Rasmus Lund (2025), A Danish high-resolution dataset for a server room: airflow, air temperature and power measurements, Zenodo v1, https://doi.org/10.5281/zenodo.17395952 ; https://zenodo.org/records/17395952 . 후속 v5 공개 기록 https://zenodo.org/records/21262042 (2026-09-28, 저장소 표기 1.5 GB, idle/25/50/75/100% load의 별도 파일이 추가되었다고 설명). 이 보고서는 v1을 우선 동결 버전으로 권고한다.

관련 원 논문: Sarikaya, Onur Muhammed; Kuzay, Mustafa; Demirel, Ender; Melgaard, Simon Pommerencke; Nielsen, Jesper Ellerbaek; Jensen, Rasmus Lund; Oleksiak, Ariel; Szeliga, Wojciech (2025), Energy efficiency enhancement in two European data centers through CFD modeling, Scientific Reports 15, 24952. https://doi.org/10.1038/s41598-025-11048-0 ; https://www.nature.com/articles/s41598-025-11048-0 .

[확립-보고] v1 데이터는 3D 형상, 공기속도, 온도, 서버 전력을 1–10 s 간격으로 측정한 자료를 제공한다. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). 파일을 명시적으로 다운로드할 수 있는 저장소다. v1 전체 크기 753.9 MB.

| v1 파일 | 크기 |
|---|---:|
| AAU_temperature_and_power.csv | 706.2 MB |
| AAU_air_velocity.csv | 44.1 MB |
| AAU-layout-file.xlsx | 24.3 kB |
| AAU_DC_geometry_with_measurement_points.dwg | 186.7 kB |
| AAU_DC_geometry_with_measurement_points.log | 24.3 kB |
| 3D_model_files.zip | 6.5 kB |
| Measurement_visualization.zip | 3.3 MB |

출처: https://zenodo.org/records/17395952 . 온도/전력 파일 MD5 fdb84fef0733db5a0a9564e028725494, 공기속도 파일 MD5 bba56cf69543965ffe5d8c82e5eb96a9. 파일 내부 레코드 수와 실제 타임스탬프 간격은 미다운로드로 not found.

논문의 AAU 조건: 6개 랙, 21개 가동 서버, 2개 팬코일; 보정된 PT100이 서버 흡입/배출과 재순환을 관찰하는 실내 위치에 놓였다. 16개 Dantec 54R103 풍속계의 측정범위 0–5 m/s, 불확도 ±5%; 전체 온도 측정 설정 불확도 0.21 °C; 랙 전력계 최대 불확도 ±1.25%. 이 값은 논문의 해당 계측 설정에서 보고한 것이며 보편적 센서 성능이 아니다. 논문은 서버별 전력을 랙 전력을 균등하게 나눠 추정했다. 따라서 서버별 직접 전력 계측 정답지라고 해석하면 안 된다. 출처: https://www.nature.com/articles/s41598-025-11048-0 (Methodology, Fig. 2–3, Experimental studies).

[제안] D06은 C104에서 열원 주변 구배와 공용 냉각 서비스가 함께 나타나는 가장 강한 대체 벤치마크다. geometry와 측정점의 좌표계를 확인하여 룸 점→서버 흡입점의 추정을 비교한다. 배출구 센서가 관심점의 직접 측정이라면 해당 신호를 입력으로 넣지 않는다. 서버 부하를 훈련과 보류에서 분리하고 1–10 s 타임스탬프를 확인한다. 랙별 전력과 개별 서버 할당 추정량을 분리한다.

**전이 제한:** 서버 공랭 열원은 습식 반도체 공정, FFU 고환기, 국소 배기, 냉각수 분배, 웨이퍼 처리 위치와 다르다. D06에서 공개 RH 동시 원자료, 수분 발생·제거 및 공정 레시피 한계: not found. 따라서 온도·기류·열 전달 검증만 통과할 수 있고 RH나 반도체 공정을 통과시키지 않는다.

### 3.7 D07 — 두 데이터센터 현장 검증의 공용 냉각 에너지 및 부하 단계 자료

Dataset for Field Validation of KPI-Informed Energy Efficiency Improvements in Two Small Data Centers (2026), Zenodo, https://doi.org/10.5281/zenodo.22797095 ; https://zenodo.org/records/22797095 . 정확한 저자 목록, 학술 venue 및 라이선스: not found(검색으로 파일 설명과 목록을 확인했지만 직접 재열람 실패). 원 파일은 AAU.tar.xz 497.8 kB, PSNC.tar.xz 17.7 kB, 총 515.5 kB라고 표시된다. 저자 확정·권리 확인 후 사용한다.

[확립-보고] 파일 설명에 따르면 AAU에는 장비 IT 부하 25%, 50%, 75%, 100%에서 구성별 비교가 포함되며 서버 입·출구 평균 T, 냉각 공급·환류 평균 T, IT 전력 PIT, 전체 전력 PDC, RCI·RTI·RHI·RI·PUE·CoP 지표를 제공한다. PSNC 파일에는 전력 계측이 없으므로 전력 관련 지표가 빠져 있다. 출처 동일.

시설 경계 비교 정의(본 보고서에서 사용하는 동일 기간의 식):

$$PUE_{\mathcal T}=\frac{\int_{\mathcal T}P_{DC}(t)dt}{\int_{\mathcal T}P_{IT}(t)dt},\quad \int_{\mathcal T}P_{IT}(t)dt>0.$$

P_DC와 P_IT는 각각 시설 전체와 IT 장비의 전력 [W], T는 동일 기간 [s]. 비율은 무차원. 이 값이 공조기의 열역학적 COP나 반도체 공장 장비당 냉각 전력과 동일하지는 않다. D07의 실제 KPI 계산식과 전력 단위를 CSV 메타데이터에서 다시 확인해야 한다. 시간별 비율의 단순 평균은 일반적으로 위의 에너지 비와 같지 않다. 파일은 이미 평균된 서버 온도이므로 위치별 hot spot 및 공간 대표성의 정답으로 쓸 수 없다.

### 3.8 D08 — ORNL Flexible Research Platform: 공조 구역 및 시설 경계 계측

Yoon, Yeobeom; Jung, Sungkyun; Im, Piljae; Gehl, Anthony (2022), Datasets of a Multizone Office Building under Different HVAC System Operation Scenarios, Scientific Data 9, 775. https://doi.org/10.1038/s41597-022-01858-6 ; https://www.nature.com/articles/s41597-022-01858-6 .

데이터: Im, Jung, Yoon (2022), Figshare v3, https://doi.org/10.6084/m9.figshare.20520438.v3 ; https://figshare.com/articles/dataset/Scientific_Journal_Data_Empirical_HVAC_Operation/20520438/3 . 논문은 CC BY 4.0. 데이터 저장소를 직접 열려고 했으나 접근 실패, 데이터 라이선스 상세·총 MB: not found. 논문의 라이선스와 원자료 권리 필드를 혼동하지 않는다.

[확립-보고] ORNL FRP-2는 2층, 층당 5개 제어 구역으로 10개 구역이 있다. 4개 난방 시험과 3개 냉방 시험, 각각 대략 1주일, 500개 이상의 설치 센서. 배포 파일은 16개 CSV(설명 2개, 기상 7개, 건물 7개), 1분 데이터. 원 수집은 30 s, 공개 데이터는 1분으로 설명한다. 구역별 T/RH, 급기/환기 T/RH, 유량, RTU와 VAV, 컴프레서·콘덴서·팬·VAV 재열 등 에너지 계측 포함. 출처: https://www.nature.com/articles/s41597-022-01858-6 (Methods, Data Records, Tables 5–8).

조건: 창문·문 닫힘, 내부 발열원(인원·조명·장비)을 의도적으로 모사하지 않음, HVAC 외기 유입 없음, 정압 249 Pa로 고정. 공급 온도 설정은 난방 계절 13.9 °C 및 냉방 계절 12.8 °C(자유부유 시험 제외). 이는 해당 사무실 실험의 입력이지 클린룸 공급온도 표준이 아니다. 출처 동일.

[제안] 공통 물리 엔진에서 구역별 공조 서비스 전달량, 시설 장부, 기동/정지/야간 setback 상태 전환을 먼저 교차 검증한다. 동일 시험에서 구역 간 T/RH 차이와 룸 평균의 오차를 비교할 수 있지만 구역 내부의 특정 장비 작업점은 측정하지 않는다. 실제 공정 발열, 설비별 습기, 청정도, 실장 센서 응답은 검증 불가. 훈련과 보류를 실험 운영 모드 단위로 나누고 기상 차이를 조건으로 기록한다.

### 3.9 D09 — LBNL 클린룸 자체 벤치마킹 가이드: 실제 시설 집계의 사용 범위

Mathew, Paul A.; Sartor, Dale A.; Tschudi, William F. (2009), Self-benchmarking Guide for Cleanrooms: Metrics, Benchmarks, Actions, LBNL-3392E, Lawrence Berkeley National Laboratory. 기관 서지 및 PDF 1.54 MB: https://eta-publications.lbl.gov/publications/self-benchmarking-guide-cleanrooms ; https://eta.lbl.gov/publications/self-benchmarking-guide-cleanrooms .

검색으로 확인된 가이드의 온도/RH 그림(C1/C2)은 클린룸 ID별 설계 및 측정값, 최소/최대 비교를 보여 준다. 공개 PDF 원시 시계열, 위치별 센서 높이, 룸/장비 동시 기준계 및 시설별 원자료 전체: not found. 별도 데이터 사용 허가: not found. 이 자료는 집계 수준의 시설 비교를 설계하고 공조 조건과 에너지 지표의 분모를 구분하는 참고자료다. 그림의 개별 시설 집계 범위를 장비 주변의 동시 공간 편향 분포로 간주하지 않는다. PDF 원자료 표를 추출하지 않았으므로 이번 보고서에서 그림의 픽셀 근사값을 수치 데이터로 승격하지 않는다.

### 3.10 자료별 우선순위

| ID | 공개 형태 및 확인된 권리 | 우선 적용 | 검증 등급 |
|---|---|---|---|
| D01 | CSV와 코드, 명시적 라이선스 not found | 즉시 QA 재현(직접 실행) | 클린룸 로그이나 독립 국소 기준 없음 |
| D02 | 원자료 사용/복제 허락, 기여 인정 요청 | 공간 알고리즘 비교 | 비클린룸 다점 대체 실측 |
| D03 | 원·처리 ZIP+노트북, 라이선스 not found | 사건·5 s 표본/다운샘플링 | 비클린룸 다점 대체 실측 |
| D04 | 기관 배포 포털, 데이터 권리 not found | 장기 드리프트 | 원자료 재확인 필요 |
| D05 | release ZIP, 코드/문서 MIT; 데이터 권리 별도 확인 | 위치/시간 이전 비교 | 기준계 등급 확인 필요 |
| D06 | v1 CC BY 4.0, CAD+시계열 | 국소 열원·위치·기류 모델 | 서버실 대체 실측 |
| D07 | 집계 CSV 압축본, 라이선스 not found | IT 대 시설 전력 장부 | 공간 국소 검증 불가 |
| D08 | 논문 CC BY 4.0, 원자료 권리 not found | 구역과 공용 공조 검증 | 사무실 대체 실측 |
| D09 | 기관 가이드 PDF, 원자료 권리 not found | 시설 지표 정의 참고 | 집계 보고자료 |

각 행의 취득 링크와 알려진 결함은 위 해당 절에 기재하였다. 공개 접근/오픈소스/오픈 데이터/검증된 기준계를 서로 다른 속성으로 기록한다.

## 4. (b)(c) 공간 구배, 발열, 습도 관계 및 센서 응답을 검증할 도구

### 4.1 계산 및 실측의 연결

[제안] 기존 C104의 일반 물리 구조를 재사용하되 위의 공개 자료에서 독립적으로 얻을 수 있는 입력만 연결한다. 최소 모델의 공간 구배:

$$g_{X,z}(t)=\frac{X(x,y,z_2,t)-X(x,y,z_1,t)}{z_2-z_1}.$$

X=T 또는 RH, z는 바닥 기준 높이 [m], g_T [K/m], g_RH [pp/m]. D02는 x,y만 확인되어 수직 구배 시험에 부적합하다. D06의 형상·측정 위치를 해석하면 T의 높이 차를 평가할 수 있다. 공간 구배와 센서별 교정 편차의 합을 실제 구배로 단정하지 않는다. D02와 D06 원자료: https://db.csail.mit.edu/labdata/labdata.html ; https://zenodo.org/records/17395952 .

실내 공기의 기계적 열 및 수분 수지(비응축, 질량 균형을 만족하는 축약 모델):

$$C_i\frac{dT_i}{dt}=\sum_j(\dot m_{ji}c_p+G_{ij})(T_j-T_i)+Q_{i,air},$$
$$M_{da,i}\frac{dw_i}{dt}=\sum_j\dot m_{da,ji}(w_j-w_i)+S_{v,i}-R_{v,i}.$$

C_i [J/K], dot m [kg/s], c_p [J/(kg K)], G [W/K], Q_air [W], M_da [kg dry air], w [kg water/kg dry air], S_v/R_v [kg water/s]. 기류 교환열을 별도 G로 중복 산입하지 않는다. 장비 전력 전체를 Q_air로 놓지 않고 냉각수/배기/열저장을 분리한다. 습도비를 상태로 쓰고 상대습도를 계산한다.

$$p_v=\frac{pw}{0.62198+w},\qquad RH=100\frac{p_v}{p_{ws}(T)}.$$

p_v, p, p_ws [Pa]; RH [%RH]. 같은 수분량에서 온도 변화만으로도 RH가 달라질 수 있어 독립적인 RH 오프셋의 전이를 조심한다. 근거: ASHRAE Psychrometrics https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx ; Modelica Buildings MixingVolume https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Fluid_MixingVolumes.html ; 실제 서버실 입력의 근거 https://www.nature.com/articles/s41598-025-11048-0 . 정확한 함수와 계수는 재현 자료의 범위에 맞춰 검증한다.

센서 응답은 물리 상태와 분리한다.

$$\tau_s\frac{dy_s}{dt}=X(\mathbf r_s,t-d_s)+b_s-y_s,\qquad
y_{k+1}=a_sy_k+(1-a_s)[X(\mathbf r_s,t_k-d_s)+b_s],\quad a_s=e^{-\Delta t/\tau_s}.$$

τ_s [s], d_s [s], Δt [s], b_s [K 또는 pp], y_s는 계측값, X는 실제 국소 공기량. 마지막 이산식은 구간 내 입력이 일정한 경우의 정확한 1차 응답 업데이트다. 기본 계측기 응답 개념의 근거: https://www.iso.org/standard/78238.html . D01에서는 센서별 계단응답 시험·기록 시각이 없으므로 τ_s와 d_s를 실제로 구하지 못했다. D03의 문 개폐 응답에는 공간 수송과 센서 응답이 합쳐져 있을 수 있다. 공간 응답 시정수와 센서 응답 시정수를 동일한 수치로 가정하면 식별성이 없다.

### 4.2 B01 — EnergyPlus RoomAir 모델 및 공개 코드

DOE 지원 EnergyPlus 프로젝트, 버전 고정 문서 26.2 (2026). 공개 코드: https://github.com/NatLabRockies/EnergyPlus ; 문서: https://energyplus.readthedocs.io/en/v26.2.0/ ; 라이선스 BSD-3-like로 공식 문서에 표시되며 실제 조건은 https://github.com/NatLabRockies/EnergyPlus/blob/develop/LICENSE.txt . 다운로드는 저장소의 Releases 또는 공식 사이트 https://energyplus.net/ . 정확한 특정 릴리스 바이너리 MB 및 이 보고서에서 필요한 단일 입력 예제 이름: not found(릴리스 플랫폼별로 상이). 저장소에는 src, testfiles, tst와 datasets 디렉터리가 있다.

기본 Mixing과 비교 가능한 RoomAir:TemperaturePattern:ConstantGradient, TwoGradient, NondimensionalHeight 등의 입력을 제공한다. 온도 제어 센서 높이, 반환·배기 높이, 온도 패턴 등을 독립 지정할 수 있으며, 층상화 출력도 있다. https://energyplus.readthedocs.io/en/v26.2.0/schema.html ; https://energyplus.readthedocs.io/en/stable/guides/input-output-reference/1.13-group-room-air-models.html .

공식 문서의 UFAD 온도 층상화 지표:

$$\Phi=\frac{T_{occ}-T_{sup}}{T_{ret}-T_{sup}}.$$

T_occ, T_sup, T_ret는 각각 점유 소구역, 급기, 반환 공기 T [°C]; Φ는 무차원이며 분모가 0에 가까우면 수치상 불안정하다. 문서의 인간 점유 높이, 온도 차 보고 임계값 등은 해당 모델의 입력·출력 관행이며 제조공정 작업점 높이와 동일하지 않다. 일반적인 구현 비교로만 이용한다.

검증 범위: 같은 형상/경계조건에서 혼합 모델과 층상 온도 모델의 회귀 비교. 한 솔버를 다른 솔버와 대조하는 것은 코드 검증 또는 모델간 일관성이지 실측에 대한 검증이 아니다. 수평 열원 주변 3D 플룸, 국소 RH, 설치 센서 응답은 별도 해석이 필요하다. 독립 실험으로 검증된 해당 클린룸의 EnergyPlus 입력 파일: not found.

### 4.3 B02 — UFAD 열 층상화 재현 패키지

simvia (2026), Thermal stratification in an underfloor-ventilated room: code_saturne vs OpenFOAM against the Zhang & Chen (2006) experiment, Zenodo v1, https://doi.org/10.5281/zenodo.22702472 ; https://zenodo.org/records/22702472 . 패키지 안내: https://www.urbanfluidmechanics.org/data-portal/thermal-stratification-in-an-underfloor-ventilated-room-rans-validatio/ . CC BY 4.0, 저장소 안내 923 MB. 저자명은 배포자의 표시명 simvia이며, 원 실험 Zhang & Chen (2006)의 독립 공개 원자료 및 venue 전문 확인: not found.

[확립-보고] 패키지 설명: 정상상태 RANS, Boussinesq, standard k-ε, code_saturne v9.1 및 OpenFOAM v2406, 2,660,663-cell 공통 격자. 4.91×2.44×4.31 m 방, 4개 발열 인체 모형 각 100 W, 6개 천장등 각 64 W, 바닥 급기 2개/천장 배기, 7개 수직 측정 위치의 온도 및 속도 프로파일을 사용한다. 원 논문 그림에서 수치화한 실험 프로파일, 해석 입력, 3D 결과 및 후처리 코드가 포함된 것으로 안내된다. 두 코드의 무차원 온도 T* MAE는 각각 0.121/0.109, 풍속 크기 MAE는 0.024/0.022 m/s, 공통 점유 구역 저온 편향 약 0.6 K라고 배포자가 보고한다. T* 정규화 분모는 검색된 메타데이터에서 not found이므로 이 값을 K 단위 MAE로 변환하지 않는다. 저온 편향을 복사 모델 부재와 연결한 것은 배포자의 설명이지 독립적으로 재현 확인한 인과 결과가 아니다. 출처: https://zenodo.org/records/22702472 .

장점: 두 CFD 솔버가 일치하면서 동시에 실험과 어긋나는 경우를 연구 라이브러리에 등록할 수 있다. 소구역 모델이 수직 프로파일과 발열원 근처 온도차를 재현하는지 비교하는 대체 사례다. 제한: 정상상태, 그림 수치화 오차, 사람/조명 열원, RH 및 센서 응답 없음, 공장 전력 없음. 실제 반도체 클린룸의 검증이 아니다. 해당 패키지는 본 채팅에서 내려받거나 실행하지 않았다.

### 4.4 B03 — IEA Annex 20 실내 공기 유동 벤치마크

Nielsen, Peter V.; Rong, Li; Olmedo Cortes, Ines, The IEA Annex 20 Two-Dimensional Benchmark Test for CFD Predictions, Aalborg University 기관 서지. https://vbn.aau.dk/en/publications/the-iea-annex-20-two-dimensional-benchmark-test-for-cfd-predictio-2/ . 원 벤치마크는 1990년 Annex 20에서 개발되었고, 기관 초록은 슬롯 급기 상자형 실내에서 등온 및 비등온 유동을 LDV/hot-wire 측정과 비교하며 수치해법·난류 모델 등 여러 비교 사례를 설명한다. 정식 학술대회 연도/venue, 모든 기초 계측 파일 크기, 원자료 재사용 라이선스, 직접 온도·RH 시계열: not found in the inspected record.

이 벤치마크는 통풍 수송과 모델 격자·수치해법의 시험 설계에 유용하나, 룸 센서 대비 공정 위치 RH 또는 알람을 검증하지 못한다. 위 B02처럼 원 실험을 추적할 수 있는 자료를 우선 확보한다.

### 4.5 공개 대회 및 추가 후보의 판정

전용 클린룸 룸–장비 위치의 T/RH 동시 기준계 자료, 정해진 훈련/보류 분할, 공간 및 임계 사건 평가 지표, 라이선스와 공개 리더보드를 함께 갖춘 경진대회: not found. 일반 실내 보간 논문의 D02 비교와 D05 네 평가 시나리오를 작은 재현 벤치마크로 차용한다. 공조 에너지 예측 대회에서 에너지 예측 점수가 높다고 장비 작업점의 T/RH 대표성이 검증된 것은 아니다.

추가 직접 클린룸 후보로 University of Southampton의 portable cleanroom 자료는 기류 및 입자 분산 CFD 출력이며 저자 요청 기반, 라이선스 미표기, T/RH 독립 공간 원자료 아님: https://www.urbanfluidmechanics.org/data-portal/portable-clean-room/ . Whyte, W.; Hejab, M.; Whyte, W.M.; Green, G. (2010), Experimental and CFD airflow studies of a cleanroom with special respect to air supply inlets, International Journal of Ventilation 9(3), 197–209, https://doi.org/10.1080/14733315.2010.11683880 ; https://eprints.gla.ac.uk/48056/ . 기관에 716 kB 저자 수락 원고 공개(출판사 권리 고지). 급기 방식·풍속·청정도 비교의 근거이지만 다운로드 가능한 동시 룸/장비 기준 T/RH 원자료는 not found. 이러한 후보들은 온습도 정답 데이터 목록에서 제외한다.

## 5. (e) 실제 공개 클린룸 로그로 수행한 재현 비교

### 5.1 원자료 검수 및 분할

[확립-직접] D01의 Data0.csv 전체 2,087행을 GitHub 커넥터에서 가져와 코드로 직접 계산했다. Data1.csv도 읽어 접두부 중복을 확인했다. 원자료 URL과 SHA는 §3.1. 기록 시작 Date Time 2021-12-15 13:07:15.111531, 종료 13:18:08.382784; Run Time 0.0~653.2712275981903 s. Date Time의 시간대는 not found. 각 행은 센서 개별 동시 샘플이 아닌 로거 행으로 해석한다.

| 원 열 | 기록 N | 최소 | 최대 | 고유 값 수 | 음수 N |
|---|---:|---:|---:|---:|---:|
| Temperature_MS8607 [°C] | 2,087 | 18.79 | 19.52 | 62 | 0 |
| Temperature_DHT22 [°C] | 2,087 | 18.4 | 19.5 | 8 | 0 |
| Humidity_MS8607 [%RH] | 2,087 | -1.3804016113 | 4.0364685059 | 260 | 2,002 |
| Humidity_DHT22 [%RH] | 2,087 | 5.0 | 9.2 | 26 | 0 |

Run Time의 인접 차분 2,086개: 최소 0.2524471 s, 최대 0.8097332 s, 평균 0.3131693 s, 정렬 중앙 인덱스값 0.2688537 s. 불규칙 간격이며 로깅 행 개수가 센서의 유효 독립 갱신 횟수를 뜻하지 않는다. 원자료에서 RH가 음수인 2,002/2,087행(약 95.93%)은 물리적 RH 참값으로 부적합하다. 센서 자체 고장, 보정식, 초저습 환경, 소프트웨어 중 어느 것이 원인인지 확인된 근거: not found. 음수값을 삭제하거나 0으로 강제하면 품질 문제를 숨긴다. 출처: https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/Data/Run0001/Data0.csv ; 직접 계산.

[제안 및 실행] 같은 위치인지 확인되지 않은 두 기기의 상대 비교를 한다. MS8607을 의사 기준 z, DHT22를 입력 x로 지정하되, MS8607을 추적성 기준계 또는 진실이라고 부르지 않는다. 이 선택은 본 보고서의 임의 시험 역할이다. t=0,1,...,653 s의 정수 시각에서 해당 시각까지 기록된 마지막 행(나이 ≤1 s)만 사용한다. 미래 행 보간 없음. 0≤t<300 s를 훈련, 300≤t≤653 s를 보류로 지정했다. 실제 계측 지연·수신 지연은 not found이므로 로거 기록시각에 관측이 가용하다고 가정했다. 온도 N=300/354, 두 센서의 RH가 각각 [0,100] 범위 안인 유효 쌍 N=29/0. RH 보류에서는 결과가 없는 것이 올바른 결과다.

보류 구간과 임계값은 이번 탐색적 분석을 위해 정한 것으로 사전 등록된 외부 시험이 아니다. 아래는 보정의 실패 가능성과 계산 재현성을 보이는 자료다.

### 5.2 지표 정의와 비교 모델

[제안] 기준판 B0(t)=x(t), 보정판 B1(t)=x(t)+b, 여기서

$$b=\frac{1}{N_{train}}\sum_{k\in train}[z_k-x_k].$$

b 단위 K 또는 pp. 테스트 데이터에서는 b를 다시 추정하지 않는다. 공간 보간 후보는 새 다점 자료에서 별도로 시험하며 D01은 좌표·열원·공급 변수 부족으로 열물리 모델을 억지로 적합하지 않는다.

유효 평가 쌍 k에서 e_k=ŷ_k-z_k. N은 동일한 쌍 집합에 들어 있는 평가 행 수.

$$Bias=\frac{\sum_k e_k}{N},\quad MAE=\frac{\sum_k|e_k|}{N},\quad RMSE=\sqrt{\frac{\sum_k e_k^2}{N}}.$$

T 차이 [K], RH 차이 [pp]. RMSE와 MAE는 Jung et al. 2023의 공간 보간 지표와 같은 수학적 정의이며, 단 여기서는 부호 있는 편향을 추가하고 미래 대체를 하지 않는다. https://doi.org/10.3390/ijgi12080347 .

상한 U에 대해 A_k=1[z_k>U], P_k=1[ŷ_k>U]. 하한의 경우 부등호를 반대로 한다. TP, FN, FP, TN은 유효 쌍에서 계산한다.

$$FNR=\frac{FN}{TP+FN},\quad FPR=\frac{FP}{TN+FP},\quad TCE=\frac{FN+FP}{N}.$$

해당 분모가 0이면 NA(not applicable)로 기록한다. 연속 상태 초과 시작점은 이전 유효 시각이 정확히 1 s 이전이고 이전 값은 정상, 현재는 초과인 때에만 정의한다. 평가 시작 전부터 초과 중인 사건은 좌측 절단되어 시작 지연을 모른다. 결측을 가로지르는 교차는 관측되지 않은 것으로 표시한다. 서로 대응된 사건 m에 대해 L_m=t_pred,m−t_ref,m [s]; 미검출은 지연 0으로 채우지 않고 별도 miss로 센다. 사건 병합·최소 지속시간·허용 매칭창은 실제 공정 계약에서 사전에 정한다.

진단용 시차 상관:

$$\ell^*=\arg\max_{\ell\in[-L,L]}\operatorname{corr}(z(t),\hat y(t+\ell)).$$

ℓ은 s, L은 검색 범위 [s], 양의 ℓ은 추정 신호가 늦는 방향이다. 이 값은 사후 진단이며 미래의 값을 온라인 입력으로 쓰는 방법이 아니다. 변동이 없거나 최대 상관이 약하거나 부호가 음수이고 경계에서 최대인 경우는 유효 지연으로 해석하지 않는다. 표준 근거로 ISO 7726은 응답 특성을 구분하며, 이 구체적 이벤트/지연 지표는 C104의 제안이다. https://www.iso.org/standard/78238.html .

### 5.3 실측 로그 비교 결과

[확립-직접] 온도 훈련 오프셋 b=+0.3103000 K, 훈련 MS8607 평균 19.0786333 °C(18.79~19.27). 보류 MS8607 평균 19.3968362 °C(19.2~19.52). 보류 DHT22 범위 18.4~18.7 °C(고유 값 4개).

| 변수 | 모델 | 유효 보류 N | Bias | MAE | RMSE |
|---|---|---:|---:|---:|---:|
| T [K] | B0 | 354 | -0.889492 | 0.889492 | 0.897392 |
| T [K] | B1 | 354 | -0.579192 | 0.579192 | 0.591252 |
| RH [pp] | B0 | 0 | NA | NA | NA |
| RH [pp] | B1 | 0 | NA | NA | NA |

위 온도 수치는 공개 CSV를 이용한 직접 계산 결과이며 실내 기준점–장비 위치의 공간 편향을 측정한 결과가 아니다. 두 센서의 상대 불일치다. RH 훈련 유효 쌍 29개에서 b=-7.1641010 pp였으나 보류에서 유효 쌍이 0개이므로 적용·채택하지 않는다.

임계값 A: 훈련 의사 기준의 75% 정렬 분위수(0부터 세는 floor[0.75(N−1)] 인덱스) U=19.13 °C. 이는 실제 레시피 기준이 아니라 탐색적 벤치마크 수치다. 보류 전 구간이 의사 기준 초과이며 B0/B1 모두 전부 정상으로 판정했다. FNR=354/354, FPR=NA(정상 0개), TCE=354/354. 평가 시점부터 초과 중이라 시작 지연 NA.

임계값 B: 훈련 의사 기준 최댓값 +0.1 K = 19.37 °C. 실제 레시피 한계가 아닌 별도의 탐색적 민감도 조건이다. 이 임계값을 넘는 보류 행은 226개이며 정상 128개다.

| 판 | TP | FN | FP | TN | FNR | FPR | TCE |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0 | 0 | 226 | 0 | 128 | 226/226 | 0/128 | 226/354 |
| B1 | 0 | 226 | 0 | 128 | 226/226 | 0/128 | 226/354 |

보류 구간에서 의사 기준의 상승 교차 시각 [s]은 360, 362, 375, 387, 392, 394, 396, 398, 402, 419, 422, 435, 437, 440, 451, 453, 464, 467, 479, 492, 494, 502, 509, 513, 524(25회). B0/B1 교차는 0회, 미검출 25/25, 교차 지연 L_m은 모두 NA. 1 s 잡음성 반복 교차가 포함될 수 있고 사건 지속시간 필터를 적용하지 않았으므로 독립 공정 이상 25개로 해석하지 않는다.

±30 s 시차 탐색에서 보류 온도의 최대 Pearson 상관은 약 -0.534538, ℓ=-30 s(검색 경계)였다. B1은 일정 오프셋을 더하므로 같은 상관 결과다. 양의 유효한 지연을 식별할 수 없다. 실제 센서 시간상수: not found.

결론: 상대 온도 RMSE의 개선에도 임계값 판정은 실패했다. 습도는 보류 기준 자료의 품질 자체가 부족하다. 이 결과만으로 고정 보정이 항상 실패한다고 주장할 수는 없지만, 평균 오차 개선을 채택의 유일 기준으로 사용하는 규칙을 반박하는 실제 로그 사례다. 센서 배치 및 절대 기준이 없으므로 진짜 클린룸 공간 대표성은 미확정이다.

### 5.4 재현 코드 (Python 표준 라이브러리, 동일 계산)

본 채팅의 수치는 원 파일을 읽어 JavaScript 계산으로 실제 얻었다. 아래는 같은 규칙을 Python으로 독립 재작성한 재현 코드이며 본 채팅에서 Python으로 별도 실행하지 않았다. Data0.csv 한 개를 로컬에 저장하고 실행한다. 원 파일 URL: https://raw.githubusercontent.com/Noah-Everett/Cleanroom-Monitoring-System/main/Data/Run0001/Data0.csv . 코드 실행에 원자료 라이선스/권리 확인이 필요하면 권리자에게 문의하고, 자동으로 파일을 재배포하지 않는다.

~~~python
import csv, math, hashlib, statistics

path = "Data0.csv"
raw = open(path, "rb").read()
blob = hashlib.sha1(
    ("blob %d" % len(raw)).encode() + b"\0" + raw
).hexdigest()
assert blob == "a21fb61de1b3e86316ff44dbd9a188e87c888431", blob

with open(path, newline="", encoding="utf-8") as f:
    rows = [
        tuple(float(r[c]) for c in (
            "Run Time", "Temperature_MS8607", "Temperature_DHT22",
            "Humidity_MS8607", "Humidity_DHT22"
        ))
        for r in csv.DictReader(f)
    ]
assert len(rows) == 2087
assert all(rows[i][0] > rows[i-1][0] for i in range(1,len(rows)))

for j in range(1,5):
    a = [r[j] for r in rows]
    print(j, len(a), min(a), max(a), len(set(a)),
          sum(x < 0 for x in a))

dt = sorted(rows[i][0]-rows[i-1][0] for i in range(1,len(rows)))
print("dt", min(dt), max(dt), statistics.mean(dt), dt[len(dt)//2])

# Causal last observation on each integer second; never look ahead.
p = 0
grid = []
for t in range(654):
    while p+1 < len(rows) and rows[p+1][0] <= t:
        p += 1
    if 0 <= t-rows[p][0] <= 1:
        grid.append((t, *rows[p][1:]))

def onset(ts, mask):
    return [ts[k] for k in range(1,len(ts))
            if ts[k]-ts[k-1] == 1 and mask[k] and not mask[k-1]]

def report(test, off, u):
    t = [r[0] for r in test]
    z = [r[1] for r in test]
    y = [r[2]+off for r in test]
    err = [p-q for p,q in zip(y,z)]
    a = [q>u for q in z]
    b = [p>u for p in y]
    fn = sum(q and not p for q,p in zip(a,b))
    fp = sum(not q and p for q,p in zip(a,b))
    pos = sum(a)
    neg = len(a)-pos
    print("N,bias,MAE,RMSE",len(err),statistics.mean(err),
          statistics.mean(map(abs,err)),
          math.sqrt(statistics.mean(v*v for v in err)))
    print("pos,neg,FN,FP,TCE",pos,neg,fn,fp,(fn+fp)/len(a))
    print("FNR,FPR",fn/pos if pos else None, fp/neg if neg else None)
    print("starts",onset(t,a),onset(t,b),"left-censored",a[0])

for variable,i,j in (("T",1,2),("RH",3,4)):
    pairs = [(r[0],r[i],r[j]) for r in grid
             if math.isfinite(r[i]) and math.isfinite(r[j])
             and (variable == "T" or
                  (0 <= r[i] <= 100 and 0 <= r[j] <= 100))]
    train = [r for r in pairs if r[0] < 300]
    test = [r for r in pairs if r[0] >= 300]
    print(variable,len(train),len(test))
    if not train or not test:
        print("NA: insufficient valid pairs")
        if train:
            print("training-only offset", statistics.mean(z-x for _,z,x in train))
        continue
    off = statistics.mean(z-x for _,z,x in train)
    refs = sorted(z for _,z,_ in train)
    u75 = refs[math.floor(.75*(len(refs)-1))]
    umax = refs[-1] + .1
    print("train offset",off)
    for u in (u75,umax):
        for o in (0.0,off):
            print("threshold",u,"offset",o)
            report(test,o,u)

    def corr(x,y):
        a,b = statistics.mean(x),statistics.mean(y)
        num = sum((v-a)*(w-b) for v,w in zip(x,y))
        den = math.sqrt(sum((v-a)**2 for v in x)*sum((w-b)**2 for w in y))
        return num/den if den else float("-inf")
    by_time = {t:(z,x) for t,z,x in test}
    candidates = []
    for lag in range(-30,31):
        v = [(z,by_time[t+lag][1]) for t,z,x in test if t+lag in by_time]
        candidates.append((lag,corr([a for a,b in v],[b for a,b in v])))
    print("diagnostic best lag",max(candidates,key=lambda r:r[1]))
~~~

SHA 계산은 Git blob 헤더를 포함한다. 단순 SHA-1 파일 해시와 다르다. 소수점 출력 및 평균 합산 방법에 따른 마지막 자릿수 차이는 무시한다. 위 프로그램의 온도 결과와 RH 보류 0개가 일치하지 않으면 파일 버전, 분할, 결측 처리, 임계값 비교 연산자부터 점검한다.

## 6. 신규 자료를 이용한 실제 공간 모델의 재현 계획

### 6.1 시험군과 보류를 자료별로 고정

[제안] D01은 실제 실행한 QA, D02–D08은 다음 실험 계획이며 원자료 수치를 아직 산출하지 않았다. 기준판은 현재 운영 중인 룸 센서 방식 B0. 후보 B1은 훈련 오프셋; M2는 인근 센서 기반 IDW; M3는 물리 소구역+센서 응답이다. M3는 해당 자료에 열원·공급·기류·센서 응답을 식별할 수 있는 경우에만 참가시킨다.

$$\hat X_{IDW,i}(t)=\frac{\sum_{j\in S}d_{ij}^{-a}y_j(t)}{\sum_{j\in S}d_{ij}^{-a}},\quad d_{ij}=\|\mathbf r_i-\mathbf r_j\|>0.$$

거리 d [m], 지수 a>0 무차원, S는 사용 가능한 센서 목록이며 평가 센서는 제외한다. 입력 가능한 최신 관측의 시각을 제한한다. 같은 위치의 중복 센서가 있다면 공간 거리 0으로 계산하지 않고 교정 시험으로 분리한다. IDW/kriging 및 대체 자료의 검증 사례: https://doi.org/10.3390/ijgi12080347 . 단순 거리 보간이 차폐된 장비 뒤·벽 너머 또는 서로 다른 기류 경로에서 물리적 수송을 재현한다는 보장은 없다.

| 시험 | 학습/선택 | 보류 | 결과 및 반증 |
|---|---|---|---|
| D01 QA | 0–299 s | 300–653 s | 실제 실행. T 보정 후에도 FNR 100%; RH 기준 부적합 |
| D02 공간 T/RH | 2004-02-28, 학습 센서만 사용. 비교 지수/이웃 수 고정 | 02-29~03-03 및 사전에 숨긴 센서 전체 | 원 논문 보고 결과 있음; 새 bias/lag/threshold 실측 재실행 not found |
| D03 사건 | 초반 문 열림 사건/안정 구간 | 이후 문 열림 또는 센서 이동 사건 전체 | 원 데이터 재실행 not found; 센서 위치 변경 전이 실패 확인 |
| D04 장기 드리프트 | 초기 연속 기간 | 마지막 연속 기간 | 원 데이터 재실행 not found; 통신/결측 가용률 평가 |
| D05 위치·교정 | 동서남북 중 일부/초기 기간 | 중앙 등 지정 한 위치 전체 + 후반 기간 | 원 데이터 재실행 not found; 기준기 유형 검토 필요 |
| D06 열원 | 형상/계측 확인 후 idle 및 일부 부하 | 미사용 부하 단계 및 숨긴 서버 입구점 | 원 데이터 재실행 not found; 물리 T 모델 검증, RH 제외 |
| D08 시설 | 난방 또는 냉방 baseline 등 훈련 시나리오 | night set-back 또는 다른 운전 시나리오 전체 | 원 데이터 재실행 not found; 구역 서비스/전력 검증, 장비 국소 제외 |

D02의 날짜는 기존 논문 방식과 비교하기 위한 것이지만 센서 은닉, 온라인 결측 처리, 임계값 계약을 강화하는 별도 제안이다. D03/D04/D05/D06의 실제 사건·날짜·부하 분할은 파일 메타데이터 확인 후 사전 등록하고, 같은 훈련 사건을 보류로 재사용하지 않는다. 근거: 각 자료 §3의 URL 및 원 평가 설계 https://github.com/inhaKDD/Indoor-Sensor-Calibration-Dataset ; https://doi.org/10.3390/ijgi12080347 .

### 6.2 실제 국소 계측이 필요한 최종 게이트

[관행+제안] 보류 설비나 새 가동 상태에서 다음 자료를 독립적으로 획득한다. 룸 기준 위치와 관심 공정 작업점의 독립 기준계 T/RH, 실제 설치 높이, 센서별 공위치 시험, 열부하/기류, 가동 상태, 시계 동기. 필요하면 세로 계측봉을 배치하고 열원 전/후와 급기→반환 경로를 기록한다. 높이는 공정의 실제 노출 위치가 결정한다. 표준 계측 범위: https://www.iso.org/standard/14644-3 ; https://www.iso.org/standard/78238.html ; 열원/위치별 계측 사례: https://www.nature.com/articles/s41598-025-11048-0 .

설치 센서가 대표성을 잃는지 검증하기 위해 룸 센서가 정상 범위인 상태에서 독립 장비 기준점만 초과하는 사건을 포함해야 한다. 자료에서 이런 사건이 없으면 놓침 검출 능력은 not evaluated다. 센서 공위치 기준계의 불확도를 먼저 추정한다. 두 독립 기준계의 차이 불확도는, 불확도가 표준불확도로 주어진 경우,

$$u_{\Delta X}=\sqrt{u_i^2+u_r^2-2\operatorname{cov}(X_i,X_r)}.$$

u_i,u_r [K 또는 pp], 공분산 [(K 또는 pp)^2]. 독립이라고 검증할 수 있을 때만 공분산을 0으로 둔다. NIST TN 1297, https://www.nist.gov/pml/nist-technical-note-1297 . 논문에 보고된 ± 및 불확도가 표준 또는 확장인지 확인하지 않고 같은 식에 대입하지 않는다.

### 6.3 판정 계약

[제안] 대표성이 확인되는 상태의 범위를 고정한 후, Bias, MAE/RMSE, 임계 초과 놓침, 오경보, 지연, 초과시간 추정오차, 유효 측정 가용률을 모두 평가한다.

$$D=\sum_{k=0}^{n-2}\mathbf1[X_k\notin[L,U]]\Delta t_k,\quad E_D=\hat D-D.$$

D와 E_D [s], Δt_k [s]는 해당 실제 시간 간격. 마지막 점은 다음 시간 구간이 없으면 지속시간 분모에서 제외한다. 결측 구간에 정상/초과를 임의로 부여하지 않고 관측 불가 시간으로 분리한다.

$$Coverage=\frac{N_{\rm valid}}{N_{\rm scheduled}},\quad MissDuration=\sum_k\mathbf1[A_k=1,P_k=0]\Delta t_k.$$

Coverage는 유효한 쌍의 비율, MissDuration [s]. 모든 지표에서 실제 분모와 제외 사유를 보고한다. 시간 상관을 무시한 행 단위 표준오차 대신 독립 사건/일/설비 단위로 비교한다. 추정치 차이가 불확도보다 작거나 사건 수가 부족하면 판정 미확정으로 둔다.

| 상황 | 프로젝트 판정 |
|---|---|
| 공간 기준보다 MAE만 감소하지만 실제 초과를 놓침 | 불합격. D01이 직접 재현한 형태 |
| 새로운 장비/높이/부하에서 허용 편향을 넘음 | 해당 조건의 대표성 주장 반증 |
| 기준점의 RH가 음수 또는 교정 불명 | 비교용 정답 자격 보류/탈락 |
| reference가 관측한 이벤트가 0개 | FNR 및 지연 검증 미실시, 정상성 성공으로 계산 금지 |
| 단일 구역의 시간이 길지만 독립 공간 보류 없음 | 시간 범위까지만 검증 |
| 실제 시설 T/RH와 공조 전력은 맞으나 장비 위치 측정 없음 | 시설 모델만 검증 |
| 실제 가동 설비의 독립 공간 T/RH 및 알람 지표가 사전 한계 이내 | 해당 설비/상태에서만 공간 대표성 검증 |

허용 편향 B_max, 허용 MAE E_max, 허용 지연 L_max, 놓침 한계 FNR_max, 가용률 최솟값 C_min 등은 레시피·운영 위험·계측 불확도에 의해 사전 결정한다. 공정별 실제 값은 not found. 위 표는 공장별 검증 계약 제안이지 ISO나 연구 논문의 보편적 합격 규격이 아니다. 근거: D01 원자료 및 §5 결과, IEST 수용시험의 목적 https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC006 , ISO 설치 시험 범위 https://www.iso.org/standard/14644-3 .

## 7. 공정–시설의 에너지 서비스 연결에 대한 자료 사용 규칙

[제안] 질문의 제조 시뮬레이터 맥락상 T/RH 대표성은 공조 비용·공급 레버와도 연결되지만, 위치별 센서 오차의 교정과 에너지 모형의 교정은 별개다. 공개 AAU D06는 장비 전력/국소 T/풍속을, D07는 집계 냉각 조건/시설 전력을, D08은 구역 급기/환기/유량/에너지를 시험할 수 있다. 서로 다른 시설이므로 이를 하나의 동시 측정 세트처럼 결합하지 않는다.

공조 전달 열량과 전기 에너지의 회계 단위:

$$\dot Q_{\rm cool}=\dot m_{da}(h_{\rm return}-h_{\rm supply}),\quad
E_{\rm elec}[\mathrm{kWh}]=\frac{\sum_k P_{\rm elec,k}[\mathrm W]\Delta t_k[\mathrm s]}{3.6\times10^6}.$$

h [J/kg dry air], dot m_da [kg dry air/s], Q_cool [W]는 공기에서 제거되는 열이 양수, E_elec [kWh]는 계측 전기 에너지. 공조 열전달 서비스와 전력 소비량은 둘 다 기록하되 합산해 전기 비용이라고 하지 않는다. 근거: 습공기 정의 https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx ; 실측 공급·환류 유량/전력의 사례 https://doi.org/10.1038/s41597-022-01858-6 .

국소 sensible heat만 평가할 경우의 근사:

$$\dot Q_{\rm air,sensible}=\rho \dot V c_p(T_{\rm out}-T_{\rm in}).$$

ρ [kg/m³], dot V [m³/s], c_p [J/(kg K)], T_out−T_in [K]; 해당 장비를 지나는 공기 질량수지를 만족할 때 적용한다. AAU 자료에는 일부 측정 속도·입출구 T·전력이 있으나 단면 적분 유량을 실제 산출할 수 있는지는 파일과 형상 확인이 필요하다. 단일 속도에 임의 단면적을 곱해 전체 장비 유량으로 확정하지 않는다. D06의 랙 전력 균등 배분은 직접 서버 계량과 구분한다. 출처: https://www.nature.com/articles/s41598-025-11048-0 ; https://zenodo.org/records/17395952 .

반도체 개별 공정 demand와 delivered service, 국소 및 시설 에너지 소비, 동시 T/RH를 모두 담은 공개 실측: not found. 본 보고서에서 공정당 kWh 절감률을 제시하지 않는다.

## 8. 연구 라이브러리 등록 및 반복 검증 운영안

[제안] 각 자료를 하나의 외부 증거 자산으로 등록한다. 원 URL/DOI, 공개 버전, 파일 이름과 해시, 라이선스 적용 범위, 취득 시각, 센서 단위·좌표·교정·샘플링, 사건 메타데이터, 검증 목표 및 실패 조건을 저장한다. 원파일과 파생파일을 분리하고 원본을 수정하지 않는다. 원자료 이용 권한이 불명확하면 링크·메타데이터와 자체 계산 요약만 등록하며 저장소에 원 데이터를 재배포하지 않는다.

~~~yaml
evidence_id: C104-D01
source_url: https://github.com/Noah-Everett/Cleanroom-Monitoring-System
source_file: Data/Run0001/Data0.csv
git_blob_sha: a21fb61de1b3e86316ff44dbd9a188e87c888431
source_license: unknown
environment: low_radon_cleanroom
data_access: read_and_calculated
measurement_role: sensor_pair_proxy
local_reference_traceable: unknown
coordinate_xyz: unknown
time_unit: s
temperature_unit: degC
humidity_unit: percent_RH
raw_rows: 2087
raw_negative_rh_rows_MS8607: 2002
fit_interval_s: "[0,300)"
holdout_interval_s: "[300,653]"
holdout_T_pairs: 354
holdout_RH_pairs: 0
validates:
  - log_ingestion
  - duplicate_detection
  - sensor_pair_relative_error
  - threshold_miss_detection
does_not_validate:
  - semiconductor_tool_local_exposure
  - spatial_representativeness
  - traceable_absolute_humidity
  - facility_energy
verdict:
  temperature_offset: fails_threshold_proxy_test
  humidity: invalid_holdout_reference
  spatial: unverified
~~~

이 YAML은 공개 저장소의 스키마가 아니라 본 프로젝트의 제안 등록 예시다. raw_rows 등은 §5의 계산에서 가져왔다.

검증 상태는 최소한 다음을 분리한다: source_found, license_confirmed, bytes_verified, empirical_data_QA, code_regression, surrogate_spatial_validation, surrogate_thermal_validation, facility_boundary_validation, semiconductor_local_validation. D01에는 bytes_verified 및 empirical_data_QA를 부여할 수 있으나 license_confirmed나 semiconductor_local_validation은 부여하지 않는다. B02의 두 솔버 합의는 code_regression/solver_comparison이며 actual_factory_validation이 아니다. D06–D08은 파일 취득 및 계산 전까지 source_found 수준이다.

상태 저장/복원 시에는 국소 물리 T,w, 이전 입력 이력, 계측기 내부 응답 상태와 지연 큐, 샘플·수신 시각, 유효성 플래그까지 저장한다. 위치나 센서 배치가 바뀌면 이전 공간 모델의 적용 범위를 재검토한다. 이 구현 계약은 본 프로젝트 설계 제안이며 공개 자료가 동일 기능을 이미 검증했다는 뜻이 아니다.

## 9. 확립된 사실, 관행, 논쟁적 일반화 및 남은 공백

| 판정 | 근거와 적용 범위 |
|---|---|
| 확립-직접 | D01의 2,087행 원 로그에 음수 RH 2,002행, 두 파일 중복, T 보류에서 고정 보정 후에도 임계 놓침 100%. https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/Data/Run0001/Data0.csv ; §5 |
| 확립-보고 | Intel 실내 다점 T/RH 원자료 및 후속 공간 알고리즘 성능 표. https://db.csail.mit.edu/labdata/labdata.html ; https://doi.org/10.3390/ijgi12080347 |
| 확립-보고 | 서버실 위치별 온도·기류·전력과 계측 조건. https://zenodo.org/records/17395952 ; https://doi.org/10.1038/s41598-025-11048-0 |
| 확립-보고 | ORNL 구역별 T/RH·공조 유량과 전력 자료, 의도적으로 내부 발열 없음. https://doi.org/10.1038/s41597-022-01858-6 |
| 관행 | 위치·높이와 응답특성, 기준계·측정 불확도, 사전 합격 계약. https://www.iso.org/standard/78238.html ; https://www.iso.org/standard/14644-3 ; https://www.nist.gov/pml/nist-technical-note-1297 |
| 불확실/논쟁적 | 단일 룸 센서가 모든 장비를 대표한다는 보편적 주장, 저가 센서의 상대 보정으로 공정 알람이 보장된다는 주장, 서버실/사무실 오차의 반도체 이전. D01 및 Intel 비교는 이런 일반화를 뒷받침하지 않음 |

남은 공백:

- 가동 중 반도체 클린룸의 룸 제어 센서, 장비 위치의 독립 추적성 기준계, 높이/배치, 공정 상태 및 동시 T/RH, 원자료 공개 라이선스: not found.
- 공정별 T/RH 허용 편향, 높이별 수용 기준, 응답 시간 한계, 실제 알람의 손실 함수: not found.
- 실제 공정 열원/수분원, 유량, 급기·반환 상태, 시설 전력까지 동기화한 공개 패키지: not found.
- 전용 공개 클린룸 공간 대표성 경진대회: not found.
- 냉장 저장실 및 Bristol·ORNL·D07의 원자료 권리와 일부 파일 목록/크기 상세: 해당 절의 not found 참조.
- D02–D08 원파일을 다운받아 독립적으로 계산한 이 보고서의 추가 bias/lag/threshold 수치: not found. D01은 직접 계산했으며 D02 논문 수치는 저자 보고값이다.
- D01의 실제 센서 좌표·추적성·습도 결함 원인: not found. 두 센서를 임의로 입력/의사 기준 역할에 배정했고 300 s 분할과 두 임계값도 탐색적 분석을 위해 정했다. 따라서 §5는 센서 QA 및 반증 예시이지 실제 공간 보정 효과의 실증이 아니다.
- B02의 실험 원자료와 수치화된 결과의 정확한 일치, B03의 다운로드 조건, 각 솔버의 별도 실행: not found/미실행.
- 일반 보고서에서 확인했던 Botero-Valencia 데이터는 이번 시각의 독자적인 재계산 대상에서 제외했다. 기존 자료의 결론을 중복 검증했다고 주장하지 않는다.

## 10. 이번 시각이 TAKT에 바꾸는 것 — 권고와 출처 대응표

| ID | 바뀌는 설계/판정 | 근거 원문 URL |
|---|---|---|
| C104-D-R01 | 실제 클린룸 공개 로그를 먼저 QA 데이터로 등록하되 RH 음수 및 두 파일 중복을 명시적으로 거절 | https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/Data/Run0001/Data0.csv ; https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/Data/Run0001/Data1.csv ; https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/Code/dataCode_data.py |
| C104-D-R02 | 편향/RMSE 개선과 임계 교차 검출을 독립 게이트로 둔다. 참조 사건이 없거나 참조가 불량이면 NA | https://github.com/Noah-Everett/Cleanroom-Monitoring-System/blob/main/Data/Run0001/Data0.csv ; §5 직접 계산 |
| C104-D-R03 | 위치 은닉과 날짜 보류를 동시에 하는 공간 보간 벤치마크, 단순 IDW를 포함 | https://db.csail.mit.edu/labdata/labdata.html ; https://doi.org/10.3390/ijgi12080347 |
| C104-D-R04 | 센서 교정과 위치 이전을 별도 평가하고 초/분 집계 및 사건 손실을 검사 | https://github.com/inhaKDD/Indoor-Sensor-Calibration-Dataset ; https://zenodo.org/records/15130001 |
| C104-D-R05 | 열원–국소 공기온도–기류를 먼저 실제 서버실 자료에서 검증하되 반도체 및 RH 검증으로 승격하지 않는다 | https://zenodo.org/records/17395952 ; https://zenodo.org/records/21262042 ; https://doi.org/10.1038/s41598-025-11048-0 |
| C104-D-R06 | 혼합/층상화/수직 온도 프로파일 회귀 및 솔버 공통 편향 확인 | https://energyplus.readthedocs.io/en/v26.2.0/schema.html ; https://doi.org/10.5281/zenodo.22702472 |
| C104-D-R07 | 공용 공조 서비스 전달량과 전력 장부를 분리해 구역 데이터로 검증. 원자료 간 시설 혼합 금지 | https://doi.org/10.1038/s41597-022-01858-6 ; https://doi.org/10.6084/m9.figshare.20520438.v3 ; https://zenodo.org/records/22797095 ; https://eta.lbl.gov/publications/self-benchmarking-guide-cleanrooms |
| C104-D-R08 | 증거 등록 시 raw/processed, 권리, 버전, 해시, 원자료 검수 및 실측 등급을 별개로 보존 | https://db.csail.mit.edu/labdata/labdata.html ; https://zenodo.org/records/17395952 ; https://help.zenodo.org/docs/deposit/describe-records/licenses/ |
| C104-D-R09 | 실제 가동 공장의 추적성 있는 룸–장비 동시 T/RH와 작업점 높이·상태별 보류 시험 없이는 공간 대표성 verified 금지 | https://www.iso.org/standard/14644-3 ; https://www.iso.org/standard/78238.html ; https://www.nature.com/articles/s41598-025-11048-0 ; 해당 반도체 공개 원자료 not found |
