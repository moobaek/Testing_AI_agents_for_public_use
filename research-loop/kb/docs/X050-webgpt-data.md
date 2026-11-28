---
id: X050-webgpt-data
question_id: X050
domain: quality-metrology-maintenance
source: webgpt-data
title: 예방정비로 절단된 고장 데이터의 평가
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #27 — 정비 때문에 고장이 관측되지 않는 설비를 정상 표본으로 간주해 예지 모델을 과대평가하지 않도록 해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X050 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X050 심화 연구 보고서 — 예방개입에 의해 고장이 사라지는 예후 평가를 재현할 공개 데이터와 코드

조사일: 2026-11-28. 조사 범위: 공개 데이터, 벤치마크, 대회 규격, 재현 패키지, 오픈소스 평가기와 독립 참조계측. 기존 총론 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X050/webgpt.md 를 GitHub 플러그인으로 열람했다. 기존 총론의 생존분석 일반 설명을 다시 전개하기보다, 실제로 무엇을 입수해 어떤 주장까지 검증할 수 있는지를 우선한다. Deep Research 미사용.

표기: **확립** = 원자료·공식 명세에 명시된 사실 또는 가정하의 통계적 결과; **통상** = 일반적인 평가·데이터 사용 방식; **조건부** = 검열 원인, 모형 가정, 데이터 버전에 의존하는 해석; **제안** = TAKT용 구현·실험 설계; **실행** = 이번 조사에서 직접 계산한 합성 단위시험. **not found** = 이번 조사에서 해당 근거·필드·권한·수치의 명시적 확인에 실패했다는 뜻이며, 존재하지 않는다고 단정하지 않는다. 공개 열람 가능성과 공개 재배포 라이선스를 구분한다.

## 0. 결론: 한 데이터셋이 아니라 서로 다른 세 종류의 증거가 필요하다

1. **완전 수명 정답**: C-MAPSS의 완전 학습 궤적, N-CMAPSS의 종료 조건을 확인한 궤적, XJTU-SY 실험실 베어링을 원장으로 봉인한다. 관측용 복제에만 정비 정책을 적용하고 정비 이후를 제거하면, 동일 자산의 숨겨진 완전 수명에 대하여 평가기 자체가 편향을 만드는지 시험할 수 있다. 실제 수명·현장 정비의 인과 효과까지 입증하는 것은 아니다. https://zenodo.org/records/15346912 ; https://www.mdpi.com/2306-5729/6/1/5 ; https://biaowang.tech/xjtu-sy-bearing-datasets/
2. **운영 이력과 라벨 감사**: PreDist의 예방·고장정비 기록, CARE to Compare의 정비 관련 이벤트 및 정정 이력, Backblaze의 예방적 제거와 고장 라벨 혼합을 활용한다. 특히 Backblaze는 2024년 3분기에 집계한 1,361건의 고장 라벨 중 721건이 예방적 제거라고 구분한다. 모든 고장 라벨을 자연 파손으로 해석하는 코드에 대한 실제 반례다. 자연 고장의 반사실 정답 또는 정비 결정 확률이 공개되어 있다고 보아서는 안 된다. https://zenodo.org/records/19496480 ; https://zenodo.org/records/15846963 ; https://www.backblaze.com/blog/?p=111726
3. **참조계측**: Oxford 배터리 운전 프로파일과 월별 용량 점검, XJTU-SY 시험 종료 후 손상 사진, Severson 외의 배터리 용량 기준으로 실제 열화와 간접 센서 신호의 구별을 시험한다. 센서 교정 효과 및 검사 빈도 변화의 인과 효과를 모두 식별할 수 있는 데이터셋은 not found. https://ora.ox.ac.uk/objects/uuid:9aae61af-2949-49f1-8ad5-6aea448979e5 ; https://github.com/WangBiaoXJTU/xjtu-sy-bearing-datasets ; https://doi.org/10.1038/s41560-019-0356-8

**새로운 핵심 결과**: 이번 조사에서 고위험층이 80개, 저위험층이 40개인 완전자료 단위시험을 구성하여 다섯 가지 관측 정책별로 1,000회 반복했다. 고위험의 관측확률 0.25, 저위험 0.90인 경우 complete-case Brier 순위가 69.8% 뒤집혔고, 참 정책확률을 쓰는 Horvitz–Thompson형 IPCW의 역전은 0%였다. 고위험 관측확률을 0.05로 낮추면 IPCW에서도 8.7% 역전되었다. 고위험 관측확률이 0이면 복구할 수 없다. 이는 본 보고서의 합성 계산 결과로 NASA나 운영 설비의 측정 결과가 아니다. 제6절에 모든 계산과 재현 코드를 제시한다. 방법론 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://pubmed.ncbi.nlm.nih.gov/17240660/ ; https://doi.org/10.1371/journal.pone.0318349

**구현 권고**: 정비가 없었을 때의 기능고장 예측 평가기, 현재 정책하의 다음 사건 예측기, 정비 자원과 양품 생산량을 포함한 정책 평가기를 분리한다. 공개 데이터만으로 예방교체된 개별 장비의 미개입 수명과 생산량 손실을 동시에 확인한 증거는 not found. 즉, 공개 벤치마크 통과는 현장 독립 검증의 대체물이 아니다.

## 1. 데이터 입수 계약: 어떤 사건을 관측한 것인가

### 1.1 재사용 증거의 등급

아래 등급은 본 보고서의 등록 규약이다. 데이터의 품질을 단일 점수로 환산하지 않는다.

| 등급 | 필요한 자료 | 허용하는 검증 | 허용하지 않는 주장 |
|---|---|---|---|
| A-S (합성 oracle) | 전 수명 궤적, 생성기의 사건·잠재상태·정답, 생성 버전 | 검열 전후 점수 차이, 알고리즘 순위, 누수 검사, 회귀시험 | 실제 장비 고장률 또는 독립 물리 정확도 |
| A-L (실험실 oracle) | 통제된 부하, 독립 종료 기준 또는 측정 수명 | 그 시험 범위의 수명·상태 예측, 인공 검열 실험 | 현장 fleet 전체에 대한 일반화 |
| B (운영 로그) | 장비별 관측, 사건 시점, 정비 유형·사유 | 실제 라벨 정의, 검열 원인, 운영 도메인 전이 감사 | 관측하지 않은 개별 무정비 수명 |
| C (독립 참조) | 센서와 구분한 시험·분해·검사 결과 및 측정 시점 | 관측기와 물리 상태의 구별, 종료 판정 | 정비 효과 식별을 위한 무작위 실험 |
| D (재현 도구) | 코드, 버전, 라이선스, 테스트 및 실행 환경 | 수학·수치·스키마 구현의 재현성 | 데이터의 독립성 및 인과 가정 자동 보장 |

이 구별의 자료 근거: N-CMAPSS https://doi.org/10.3390/data6010005 ; Oxford https://doi.org/10.5287/bodleian:gJPdDzvP4 ; PreDist https://zenodo.org/records/19496480 ; Backblaze https://www.backblaze.com/blog/?p=111726 ; 반사실 평가 재현 연구 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

### 1.2 사건과 예측 시점: 파일 단위 라벨 매핑

[제안] episode는 장비·부품·설치구간의 조합으로 정의한다. 물리 기능 고장 F와 작업지시 승인, 예방교체 M, 점검 I, 계측기 교정 K, 고장정비 R, 행정 종료 D, 미분류 U를 분리한다. 고장정비 완료일로 실제 고장 발생일을 대체하지 않는다. 독립 관측으로 마지막 정상과 최초 고장 사이만 알려진 경우 구간 검열로 보존한다. NIST의 정확·구간·우측 검열 우도 https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; 운영 고장 라벨 문제 https://www.backblaze.com/blog/?p=111726 ; 공개 정비 기록 https://zenodo.org/records/19496480 .

| 원자료의 명칭 | 우리 데이터 변환 규칙 |
|---|---|
| run-to-failure / EOL | 기능 종료 기준과 실제 종료 이유 확인; 둘이 같지 않으면 EOL 별도 사건 |
| maintenance / repair | 예방인지, 관측된 기능고장 이후인지 구분; 모르면 U |
| warning / alarm | 관측 증상, 고장 확정 사건 아님 |
| test truncation | 벤치마크 관측 종료 D; 실제 예방정비 M 아님 |
| component replacement | 이전 부품 episode 종료, 새 부품 episode 시작; 고장 라벨 자동 부여 금지 |
| missing record / last row | 추적 중단 후보; 고장 또는 생존 확정으로 자동 변환 금지 |
| inspection pass/fail | 독립 참조, 검출 한계, 판정 기준, 계측기 교정 이력과 함께 저장 |

예측 발행 시각 s의 이력 H(s)는 관측 발생 시각과 실제 정보 도착 시각이 모두 s 이하인 자료이다. 예측에 들어갈 수 있는 정비 정보는 그때까지 알려진 승인, 예정일, 부품·인력 가용성, 이전 수리, 점검 결과이다. 미래 승인·수명 종료·정비 후 분해 결과·전체 궤적을 보고 계산한 건강지표는 입력 금지. 평가용 검열모형은 그 뒤 실제 결정 직전까지의 이력을 사용할 수 있지만 이미 발행한 예측을 수정하지 않는다. 이 구분은 개입 전략별 예측 검증의 적용이다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://github.com/survival-lumc/Validation_Under_Interventions

## 2. 완전 수명·독립 참조를 확보할 벤치마크

### 2.1 NASA C-MAPSS: 가장 작은 첫 번째 회귀시험

Saxena, Goebel, Simon, Eklund(2008), IEEE International Conference on Prognostics and Health Management(PHM08), Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation. NASA 공식 메타데이터 https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data ; PHM 미러 https://data.phmsociety.org/nasa/ . 새 입수 경로로 NASA 데이터 기탁본 Zenodo v2 https://zenodo.org/records/15346912 를 우선한다. 해당 레코드에서 CMAPSSData.zip 12.4 MB, MD5 79a22f36e80606c69d0e9e4da5bb2b7a를 확인했다. 직접 다운로드 https://zenodo.org/records/15346912/files/CMAPSSData.zip?download=1 . NASA ProgPy 로더의 경로도 참고 가능하다. https://github.com/nasa/progpy/blob/master/src/progpy/datasets/nasa_cmapss.py

| 부분 | 완전 학습 엔진 | 기존 시험 엔진 | 운전 조건 | 고장 모드 |
|---|---:|---:|---:|---:|
| FD001 | 100 | 100 | 1 | 1 |
| FD002 | 260 | 259 | 6 | 1 |
| FD003 | 100 | 100 | 1 | 2 |
| FD004 | 248 | 249 | 6 | 2 |
| 합계 | 708 | 707 | — | — |

출처: NASA 위 메타데이터. 표본수는 엔진 수로서 시계열 행의 수가 아니다. 기존 시험 부분은 종료 전 절단되어 마지막 관측점의 RUL 정답은 있으나 이후 관측 센서는 제공되지 않는다. 따라서 미래 경보 정책까지 재생하려면 완전 학습 궤적을 엔진 단위로 다시 분할해 봉인 시험셋을 구성해야 한다. cycle은 원자료 시간 단위이며 제조 시뮬레이터의 초·tick으로 임의 변환하지 않는다. NASA 데이터 카탈로그의 license는 미지정(License not specified); Zenodo 레코드에서 재배포 조건의 명확한 본문을 확인하지 못했다: not found. 공개 다운로드와 상업 재배포 권한을 혼동하지 말고 출처 및 이용조건을 추가 확인한다.

이번 열람에서는 이전 NASA ZIP의 리다이렉트 오류, PHM ZIP 접근 제한, Zenodo 메타데이터와 별개인 실제 압축파일 접근 실패가 있었다. 위 체크섬은 기탁자가 제공한 값이며 로컬 파일의 검증 결과가 아니다. 실제 행수·파일 해시 검증 및 원자료 실험 실행: not found(미수행). 권장 대안은 접근 가능한 환경에서 위 Zenodo 버전을 내려받아 MD5 및 별도 SHA-256을 계산하는 것이다.

### 2.2 N-CMAPSS: 실제 비행조건과 모사 엔진의 구분, 대회판 차이

Manuel Arias Chao, Chetan Kulkarni, Kai Goebel, Olga Fink(2021), Data 6(1):5, Aircraft Engine Run-to-Failure Dataset under Real Flight Conditions for Prognostics and Diagnostics, https://www.mdpi.com/2306-5729/6/1/5 ; DOI https://doi.org/10.3390/data6010005 . 직접 MDPI 열람은 접근 제한이 있었으나 색인 본문과 공식 자료 목록을 대조했다. 원 논문 버전의 8개 부분집합, 128개 엔진, 7개 고장 모드 및 HDF5 구조는 기존 총론과 일치한다. 실제 비행조건을 이용한 합성 열화/센서이며 실제 현장 고장과 예방교체를 직접 기록한 fleet는 아니다. NASA/PHM 입수 https://data.phmsociety.org/nasa/ ; 공식 목록의 다운로드 https://phm-datasets.s3.amazonaws.com/NASA/17.+Turbofan+Engine+Degradation+Simulation+Data+Set+2.zip . 공식 압축파일의 바이트 수 및 버전별 체크섬: not found. 참고로 제3자 다운로드 안내에서 HTTP HEAD 기준 15.76 GB라고 보고하나 직접 검증하지 않았다. https://github.com/Say43/TurbofanRUL-NCMAPSS/blob/main/docs/data_download.md . 데이터 라이선스의 정확한 명시 조건: not found. 논문 공개 라이선스가 데이터의 라이선스를 자동 부여하지 않는다.

| HDF5 데이터 | 재현 평가에서의 권한 |
|---|---|
| W 운전조건 | 예측·정책에 허용된 시각까지만 제공 |
| X_s 모사된 측정 센서 | 허용된 입력; 실측 센서 정확도의 근거는 아님 |
| X_v 가상센서 | 실제 장비에서 동등하게 얻을 수 있는지 확인되기 전에는 oracle 전용 |
| T 열화·건강 매개변수 | 평가자 전용, 정책 입력 금지 |
| Y RUL | 학습 정답 또는 봉인 평가 전용 |
| A 보조 정보 | unit, cycle 등 식별자 및 당시 알려진 조건만 허용; 건강상태 라벨 봉인 |

출처: https://www.mdpi.com/2306-5729/6/1/5 . 논문 종료 조건에는 HI=0뿐 아니라 사이클 상한도 기술되어 있다. 각 자산의 마지막 기록이 기능고장인지 기준 EOL인지 확인하는 절차 없이 모든 종료를 F로 변환하지 않는다. 각 종료 유형별 확정 건수와 원자료 예방정비 정책의 사유·확률 필드: not found.

**대회판은 별도 manifest로 관리**한다. PHM Society 2021 Data Challenge https://data.phmsociety.org/2021-phm-conference-data-challenge/ 는 90개 개발용 엔진, 완전 RTF 개발용 궤적 및 별도 부분 관측 평가용 자료와 38개 RUL 제출값 형식을 기술한다. FAQ는 DS02-006 및 DS08d-010의 잘못 포함된 부분집합을 해당 대회에서 제외하도록 한다. 이는 대회 규격상의 제외이지 원 N-CMAPSS 전체의 오류로 일반화할 수 없다. 38개 제출 대상의 독립 정답 파일을 지금 내려받는 경로, 제출 서버의 재사용 가능성, 대회 데이터 라이선스·정확한 압축 크기: not found. 공식 PHM08 challenge 역시 시험 정답 비공개 및 평가 링크 이용 불가로 안내되어 있다. https://data.phmsociety.org/nasa/

**검증 가능**: 높은 차원의 센서 입력, 운전조건별 평가, 잠재상태 누수 탐지, 고위험 선택적 절단, 검열 보정과 완전 truth 비교. **검증 불가**: 실제 비행 설비 예방교체의 사유 및 교체 후 서비스 수명, 현장 정비 비용, 독립 실측 계측기 오차. 2021 대회의 RUL 점수는 검열 보정의 정당성을 검증하는 지표가 아니다.

### 2.3 XJTU-SY 베어링: 독립 실험실 수명 및 분해 손상 라벨

Wang, Lei, Li, Li(2020), IEEE Transactions on Reliability 69(1):401–412, A Hybrid Prognostics Approach for Estimating Remaining Useful Life of Rolling Element Bearings, https://doi.org/10.1109/TR.2018.2882682 . 저자 페이지 https://biaowang.tech/xjtu-sy-bearing-datasets/ ; 파일 안내 및 손상 부품 사진 https://github.com/WangBiaoXJTU/xjtu-sy-bearing-datasets ; 데이터 입수 https://drive.google.com/open?id=1_ycmG46PARiykt82ShfnFfyQsaXv3_VK .

- 15개 베어링의 가속 run-to-failure 시험, 두 방향 가속도, 25.6 kHz 표본률, 1회 기록당 32,768점(1.28초), 약 1분 간격 기록. 이 수치는 저자 데이터 페이지의 명세이다.
- 종점 손상 부품 및 사진으로 고장 형태를 감사할 수 있다. 다만 분해 사진은 사후 정보라 예측 발행 시점의 입력이 될 수 없다. 기능고장 임계값과 시험 종료시각의 일치성은 각 시험의 규격으로 확인한다.
- 공식 다운로드 용량·체크섬·표준 오픈 라이선스 식별자: not found. 저자는 사용 시 논문 인용을 요청한다. 제3자 다운로드 보고는 약 4.4 GB RAR 등으로 차이가 있으므로 정식 데이터 크기로 등록하지 않는다. https://github.com/VictorBauler/BearingDatasets
- 15개의 자산 독립 표본에 불과하므로 센서 기록 창 수천 개를 독립 표본처럼 계산하면 안 된다. 이것은 데이터 구조로부터 도출한 평가 설계 권고다.

검증 가능: 모사 궤적과 별도로 실제 가속열화 진동 신호에서 RUL·고장위험을 평가하고, 동일 궤적을 임의 예방교체로 마스킹한다. 검증 불가: 현장 위험 기반 교체정책의 실제 확률, 교체 이후의 인과 효과, 다른 부하에 대한 독립 현장 성능.

### 2.4 Oxford 배터리: 운전 센서와 정기 참조 측정

Reniers, Mulder, Howey(2020), Oxford University Research Archive, Oxford Battery Energy Trading Degradation Dataset. https://ora.ox.ac.uk/objects/uuid:9aae61af-2949-49f1-8ad5-6aea448979e5 ; https://doi.org/10.5287/bodleian:gJPdDzvP4 .

6개 셀의 약 1년간 실험실 운전 데이터, 에너지 거래를 모사한 충방전 프로파일, 전압·전류·온도, 월별 용량 확인 시험을 제공한다. 레코드의 6개 운전 프로파일 CSV 크기는 각각 2.5, 2.6, 7.8, 8.9, 2.9, 2.8 MB이며 표시값 합계 27.5 MB(프로파일·설명·스크립트 등을 포함한 전체 크기는 아님). 레코드에 MATLAB plotData.m 등도 제공된다. 데이터 라이선스 ODbL. 입수와 조건은 위 Oxford 레코드에서 확인한다.

**제안 참조량**: 표준화된 방전 시험 용량

$$Q_{\rm ref}=\frac{1}{3600}\int_{t_a}^{t_b}|I(t)|dt,\quad SOH_Q=\frac{Q_{\rm ref}}{Q_{\rm nominal}}.$$

$I$: 방전 전류(A), 시간 t: s, $Q_{\rm ref},Q_{\rm nominal}$: Ah, $SOH_Q$: 무차원. 용량 시험의 실제 절차·전류·전압 컷오프를 기록해야 서로 비교할 수 있다. 이 식은 전하 적산의 정의이며 위 데이터의 기준량에 적용한 것이다. 임계값을 처음 넘는 시각은 정기 점검 사이에 존재할 수 있어 구간 검열이다. 종료까지 임계값에 도달하지 않은 셀은 우측 검열로 처리한다. 월별 참조 측정이 운전 중 센서와 완전히 독립인 계측 오차를 가진다는 근거 및 각 측정 불확도: not found. 이 자료가 정비 정책을 무작위 배정한 연구라는 근거: not found.

검증 가능: 같은 대상의 간접 운전신호와 정기 참조 용량 비교, 검사 간격 변화에 따른 발견 지연 실험. 검증 불가: 모든 셀의 실제 고장까지 완전 관측되었다는 보장, 예방교체 효과 및 공장 생산능력.

### 2.5 Severson 배터리: 초기 예측과 기준 수명

Severson 외(2019), Nature Energy 4:383–391, Data-driven prediction of battery cycle life before capacity degradation, https://doi.org/10.1038/s41560-019-0356-8 ; 저자 공개 원문 https://escholarship.org/uc/item/9532z8t0 ; 자료 포털 https://data.matr.io/1/ ; 프로젝트 https://data.matr.io/1/projects/5c48dd2bc625d700019f3204 ; 전처리 코드 https://github.com/rdbraatz/data-driven-prediction-of-battery-cycle-life-before-capacity-degradation .

저자 논문은 124개 상용 리튬이온 셀, 72개 충전 조건, 약 150–2,300 cycle의 수명 범위를 기술한다. 수명은 정해진 용량 기준(명목 용량 80%)에 도달하는 cycle로 정의된다. 초기 수명 정보의 예측 가능성을 보여준다. 발표된 오차는 제4절에서 별도로 다룬다. 원본 파일 총 바이트 및 표준 데이터 라이선스 식별자: not found. 코드 README에서 모델링 코드에는 별도 학술용 라이선스 요청이 필요하다고 기술하므로 전처리 부분과 학습 코드의 사용권을 구분한다. 둘을 동일한 OSI 라이선스라고 주장할 수 없다.

검증 가능: 기준 용량과 초기 센서로 수명 예측, 초기 단계 위험 점수 기반 검열. 검증 불가: 운용 중 예방정비·교체 선택 메커니즘과 무정비 반사실 수명. 원자료의 수명 단위를 반도체 설비의 시간으로 이식하지 않는다.

### 2.6 기존 NASA 목록 중 보조 참조 자산

아래는 기존 총론에 포함된 후보를 새로 수집할 실험 유형에 연결한 것이다. 개별 ZIP 바이트·체크섬·정식 데이터 라이선스는 이번 조사에서 확인하지 못했다(not found). 원자료 전체를 읽지 않았으므로 필드 존재 여부도 파일별 검사 대상이다.

| NASA/PHM 자료 | 얻을 수 있는 참조 | 주의점 | 입수 |
|---|---|---|---|
| IMS Bearings | 베어링 시험 종료와 센서 궤적 | 동시 운전 베어링 전체가 같은 시각에 고장났다고 라벨링 금지 | https://phm-datasets.s3.amazonaws.com/NASA/4.+Bearings.zip |
| FEMTO/PRONOSTIA | 가속 진동 열화와 확인된 일부 시험 종점 | 시험용 절단과 기능고장을 분리 | https://phm-datasets.s3.amazonaws.com/NASA/10.+FEMTO+Bearing.zip |
| Milling | 공구 마모 VB와 운전 조건 | 마모 측정값과 실제 기능고장 구분 | https://phm-datasets.s3.amazonaws.com/NASA/3.+Milling.zip |
| CFRP | 피로 손상과 X-ray 검사 | 정기 검사 시점 사이 고장 발생 가능 | https://phm-datasets.s3.amazonaws.com/NASA/2.+Composites.zip |
| Randomized Battery Usage | 가변 부하 및 기준 충방전 시험 | 기준 용량과 현장 교체 사건 구별 | https://phm-datasets.s3.amazonaws.com/NASA/11.+Randomized+Battery+Usage+Data+Set.zip |

공식 설명: https://data.phmsociety.org/nasa/ . NASA 목록은 데이터가 연구용으로 제공되고 실제 정확성 보장은 별개라는 취지의 안내를 제공한다. 이용조건과 인용 지침을 원본별로 확인한다.

## 3. 실제 운영 fleet: 정비가 라벨을 바꾸는 사례와 공개 로그

### 3.1 Backblaze: 예방적 제거를 고장 라벨에 섞는 실제 데이터

Backblaze Drive Stats 공식 데이터 https://www.backblaze.com/cloud-storage/resources/hard-drive-test-data ; Andy Klein(2024-11-12), Backblaze Drive Stats for Q3 2024, 운영사의 사건 구분 https://www.backblaze.com/blog/?p=111726 . 날짜별 디스크 SMART 관측값, 모델·장치 식별자와 failure 필드를 제공하며 분기별 압축파일을 내려받을 수 있다. 예시로 공식 다운로드 페이지의 2025 Q1 표시값은 ZIP 약 1.02 GB, 펼친 크기 약 10.89 GB, 90개 파일이다. 이 값은 특정 분기의 명세로 모든 기간의 크기가 아니다. SMART 속성 및 스키마 변경을 기간·모델별로 확인한다.

2024년 Q3 공식 분석의 필터 후 대상 288,076개 드라이브(29개 모델), 사건 라벨 1,361건. 운영사는 다음과 같이 원인 범주를 구분한다.

| 운영사 분류 | 건수 | 사건 라벨 1,361건 중 비중 |
|---|---:|---:|
| Reactive | 640 | 47.02% |
| Proactive | 721 | 52.98% |
| 합계 | 1,361 | 100% |

비중은 본 보고서에서 건수/1,361로 계산하고 반올림했다. 출처 https://www.backblaze.com/blog/?p=111726 . 분모가 전체 장비 수나 전체 노출시간이 아니므로 52.98%를 fleet의 검열률이라고 말할 수 없다. proactive는 고장이 곧 발생할 것으로 판단하여 제거한 사례를 포함한다. 실제 failure=1이 반드시 완전히 기능을 잃은 드라이브라는 가정은 틀린다. 재장착 등으로 복구되어 오분류가 정정되는 사례도 운영사 설명에 나타난다. 특정 모델의 퇴역·이동으로 관측이 끝나는 일도 자연고장으로 간주하지 않는다.

**라이선스**: 공식 데이터 페이지의 자체 사용조건을 따른다. 출처 표시, 사용자의 결과 책임, 원자료 재판매 제한 및 가공물 활용 가능 등의 조건을 확인한다. 표준 OSI/SPDX 식별자: not found. 조건 원문 https://www.backblaze.com/cloud-storage/resources/hard-drive-test-data .

**가장 중요한 공백**: 각 공개 SMART 행에 reactive/proactive를 구분하는 확정 라벨, 실제 정비 티켓 전체, 경보별 제거 선택 확률, 제거된 드라이브의 이후 무정비 고장시간: not found. 분기 집계의 원인별 비율을 개별 드라이브에 무작위로 할당해 실제 정답이라고 쓰지 않는다. 예방적 제거를 검열로 바꾸는 민감도는 개별 유형 정보가 있을 때 또는 명시적 부분식별·가정 실험으로만 해석한다.

검증 가능: 라벨 혼합 경고, 종료와 사건의 분리, 시간 및 모델에 따른 분포 이동, 실제 운영 이력으로 다음 제거 사건 예측. 검증 불가: 개입하지 않았을 때의 물리적 수명 및 조건부 IPCW의 실제 진실 복원. 장비 ID와 날짜로 평가분할하며 마지막 행의 failure 또는 사후 정비기록을 예측 시점 입력에서 제거한다.

### 3.2 PreDist: 예방·고장 정비가 기록된 공개 운영 이력

Roelofs, Bastidas Guevara, Hugo, Faulstich, Cadenbach(2026), PreDist 공개 데이터 v2, Zenodo https://zenodo.org/records/19496480 ; 이전 v1 https://zenodo.org/records/17522255 . 관련 발표 Energy 355:141178, https://doi.org/10.1016/j.energy.2026.141178 ; 논문 서지/초록 https://www.sciencedirect.com/science/article/pii/S0360544226012843 .

두 제조사의 지역난방 하위 스테이션 93개, 기간이 서로 다른 시계열, 장애/고장 보고, 정비 및 정상 이벤트를 기술하는 데이터 테이블을 제공한다. 특히 예방정비와 고장정비를 모두 기술하는 기록이 있으므로 X050의 episode 및 사건 사전으로 변환할 가치가 있다. v2는 구성 유형 등 추가 정보를 제공한다. 기탁 메타데이터 기준 ZIP 266.8 MB, MD5 298b6425df12ee0d93c05bd67efa3b75. 정확한 데이터 라이선스 값은 열람된 레코드 본문에서 확인하지 못했다(not found). 실제 ZIP을 내려받아 이벤트 테이블의 사유 값·기간·결측을 전수 검사하지 않았다.

검증 가능: 정비 기록과 센서 장애의 정렬, 정비 유형별 사건 사전, 운영 데이터 기반 검출 및 계획 수립, 시간분할 검증. 검증 불가: 모든 보고 사건의 독립 물리 발생시각, 실제 예방개입 의사결정의 선택확률, 예방정비하지 않았을 때의 원래 기능고장 시점. 고객 보고 시각과 물리 고장 시각을 혼동하지 않는다. 각 사건 유형의 정확한 완전성 및 예방교체의 원래 고장 위험: not found.

저자 공개 코드 AEFDI EnergyFaultDetector https://github.com/AEFDI/EnergyFaultDetector (MIT)에서 PreDist 및 CARE 등 연계와 노트북을 제공한다. README에 Python 3.10–3.12 및 TensorFlow 2.15 이상 환경을 안내한다. 설치 명령 pip install energy-fault-detector. 코드 릴리스 파일 크기, 이번 환경에서의 실행 검증: not found. 검출 평가용으로 활용하되 예후 반사실 Brier 평가의 자동 구현으로 보지 않는다.

### 3.3 CARE to Compare: 운영 센서와 수정 가능한 라벨 버전

Gück, Roelofs, Faulstich(2024), Data 9(12):138, CARE to Compare: A Real-World Dataset for Anomaly Detection in Wind Turbine Data, https://www.mdpi.com/2306-5729/9/12/138 ; DOI https://doi.org/10.3390/data9120138 . 버전 고정 권장 Zenodo v6 https://zenodo.org/records/15846963 .

95개 시계열 구간, 36개 풍력터빈, 89 turbine-years의 관측량, 10분 간격의 SCADA 자료이다. 논문 당시 정상/이상 구간 51/44, 수정된 v6의 정상/이상은 50/45로 기록된다. v6 파일 크기 5.5 GB, MD5 2547b58c21ac8c242d13232860cf500c. 논문이 기술한 공개 라이선스는 CC BY-SA 4.0이며, 재배포 전에 사용하려는 v6 파일의 라이선스 조건을 레코드와 실제 첨부 LICENSE에서 재확인한다. 별도 코드 라이선스가 데이터로 이전된다고 가정하지 않는다.

**알려진 결함과 버전 민감도**(논문 및 Zenodo 변경이력):
- 일부 풍력단지의 이상 구간은 정비 이벤트 주변의 구성된 시간 창이다. 단지 A의 라벨은 기록된 고장 전 14일 및 서비스 이후 3일을 포함하는 규칙으로 기술되므로 각 10분 표본이 독립적으로 확인한 고장 발생시각이 아니다.
- 일부 B/C 데이터에서 결측값의 0 대체, 상태 코드와 시간 기록 불일치가 명세에 나타난다. 0을 실제 센서값으로 무조건 받아들여서는 안 된다.
- v4에서 윤년 중복 타임스탬프 정정, v5에서 이벤트 51 정상→이상 정정, v6에서 단지 C sensor_40/61 압력 단위 bar→hPa 변경 및 이벤트 설명/날짜 정정이 기술되어 있다.
- 따라서 train/test 분할, 라벨 및 물리 단위에 대해 버전과 해시가 없는 성능표는 재현할 수 없다.

출처: https://zenodo.org/records/15846963 ; https://www.mdpi.com/2306-5729/9/12/138 . 개입 선택 확률, 완전 수명 또는 제거 자산의 반사실 고장 정답: not found.

검증 가능: 실제 SCADA 운전 상태, 점검·정비 전후 알람, 데이터 단위 오류와 수정된 사건 라벨에 대한 모델 민감도. 검증 불가: 모든 이상창의 실제 기능고장, 교체 효과, 정책에 의해 사라진 수명. 대회나 공개 데이터 성능을 비교할 때는 동일 버전에서 재평가한다.

### 3.4 Scania Component X: 수리 라벨이 있는 fleet의 비교군

Kharazian, Lindgren, Magnússon, Steinert, Andersson Reyna(2025), Scientific Data 12:493, https://www.nature.com/articles/s41597-025-04802-6 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11933314/ ; 공식 데이터 https://researchdata.se/en/catalogue/dataset/2024-34/2 ; https://doi.org/10.5878/jvb5-d390 .

기존 총론에서 확인한 33,000대 이상 규모의 대형 트럭 자료, 23,550개 train_tte 행과 연구기간 수리 여부를 제공하는 운영 후보이다. 데이터 설명상 수리 또는 교체 사건을 고장 라벨로 취급한다. 따라서 실제 기능고장/예방교체 유형 구분이 없으면 다음 수리·교체 예측이라고 명시해야 한다. 제3자 데이터 요약은 훈련 사건 2,272건을 기재하나 원자료 전수 검증을 하지 않았으므로 등록 전 확인 필요(2,272/23,550 ≈ 9.65%). https://github.com/kokikwbt/predictive-maintenance/blob/main/pdmdata/datasets/scania_x/README.md . 공식 ZIP 바이트 및 라이선스 조건을 이번 열람에서 확정하지 못했다(not found). 원문과 데이터 레코드의 실제 조건을 확인해야 한다.

검증 가능: 수리 발생과 추적 종료, 익명화된 센서 입력, 비용 행렬을 쓰는 위험 모델의 산업 외부 비교. 검증 불가: 고위험 제거 이전 기능고장 정답과 실제 정책확률. 다음 사건을 예측하는 성능이 자연 수명 추정 성능과 동일하다는 근거: not found.

### 3.5 입수·라이선스·사용 우선순위 요약

| 자산 | 등급 | 크기/단위 | 데이터 이용권 확인 상태 | X050 첫 용도 |
|---|---|---|---|---|
| C-MAPSS Zenodo v2 | A-S | 12.4 MB, 708 완전 훈련 궤적 | 명시 조건 not found | 작은 CI 회귀시험 |
| N-CMAPSS | A-S | 원 논문 128 엔진, 공식 ZIP 크기 not found | not found | 고차원, 운전조건, oracle 누수 시험 |
| 2021 PHM 대회 | A-S 일부 | 개발 90개, 제출 38값, ZIP 크기 not found | not found | 대회 규격 분리, 부분 관측 평가 |
| XJTU-SY | A-L/C | 15 베어링, 공식 ZIP 크기 not found | 인용 요청, 정식 라이선스 not found | 실제 실험실 열화 교차검증 |
| Oxford | C/A-L 일부 | 6 셀, 운전 CSV 합계 약 27.5 MB | ODbL | 월별 참조 용량 |
| Severson | A-L/C | 124 셀, 바이트 not found | 데이터 조건 not found; 모델 코드 별도 학술 조건 | 초기 수명 예측 |
| Backblaze | B | 2025 Q1 ZIP 1.02 GB | 운영사 자체 조건 | 혼합 failure 라벨 감사 |
| PreDist v2 | B/C 후보 | 266.8 MB, 93 스테이션 | not found | 예방/고장 정비 기록 변환 |
| CARE v6 | B | 5.5 GB, 36 터빈, 95 구간 | 논문 CC BY-SA 4.0, v6 확인 필요 | 버전·단위·사후 라벨 감사 |
| Scania X | B | 33,000대 이상, 공식 바이트 not found | not found | 수리·추적 종료 및 비용 예측 |

위 각 행의 출처는 순서대로 https://zenodo.org/records/15346912 ; https://www.mdpi.com/2306-5729/6/1/5 ; https://data.phmsociety.org/2021-phm-conference-data-challenge/ ; https://biaowang.tech/xjtu-sy-bearing-datasets/ ; https://ora.ox.ac.uk/objects/uuid:9aae61af-2949-49f1-8ad5-6aea448979e5 ; https://doi.org/10.1038/s41560-019-0356-8 ; https://www.backblaze.com/cloud-storage/resources/hard-drive-test-data ; https://zenodo.org/records/19496480 ; https://zenodo.org/records/15846963 및 https://www.mdpi.com/2306-5729/9/12/138 ; https://www.nature.com/articles/s41597-025-04802-6 및 https://researchdata.se/en/catalogue/dataset/2024-34/2 . 라이선스 not found인 자료는 외부 공개 배포 대상이 아니라 권한 확인 대기 대상으로 표시한다.

## 4. 발표된 민감도와 재현 패키지: 서로 다른 실험의 숫자를 분리

| 연구(저자·연도·venue) | 평가의 종류 | 보고된 결과 및 단위 | 해석 한계 |
|---|---|---|---|
| Noot, Martin, Birmele(2025), IJPHM 16(2) | 합성 C-MAPSS 훈련/검증자료 무작위 절단 | FD001 DAST-ORE RMSE: 검열 50/70/90%에서 12.99/12.51/15.80 cycle; FD004 LSTM-MLP-ORE: 14.67/15.11/15.47 cycle | 평가용 완전 RUL 기반 성능; 위험 기반 예방정비 평가기의 편향 복원 아님 |
| Prince, Bommert, Rahnenführer, Schmid(2025), PLOS ONE 20(1):e0318349 | 합성 및 실제 생존자료의 IPCW Brier 추정 비교 | 합성 시나리오별 1,000회; 일부 작은 표본/적은 사건 조건에서 Brier 추정값이 완전자료 기대값과 약 0.2–0.3 차이 | 데이터 분할 및 검열모형에 민감; 실제 산업 설비 결과 아님 |
| Kvamme, Borgan(2023), JMLR 24(2):1–26 | 행정 검열의 Brier 평가; 시뮬레이션 및 고객 이탈 데이터 | 결정론적으로 예측 가능한 행정 검열에서는 통상 IPCW가 실제 생존분포보다 단순 이진 모형에 더 좋은 점수를 주는 예를 보임 | 행정 검열의 반례; 정비의 인과효과 연구 아님 |
| Severson 외(2019), Nature Energy 4:383–391 | 배터리 초기 수명 예측, 실험실 | 논문 초록의 초기 cycle 데이터 기반 테스트 예측 오차 15%, 추가 정보 조건 약 8% 수준 보고 | 데이터 분할·입력 정의를 논문에 맞춰야 함; 검열 민감도 수치 not found |
| Chen 외(2020), Advanced Engineering Informatics 44:101054 | 운영 차량 정비 이력에서 검열 TBF 보완 | 기존 one-hot LSTM RMSE 379.8일→최적 Cox 보완 조건 359.1일(기존 총론에서 확인) | Cox로 보완한 TBF는 독립 미개입 참값이 아님 |
| Roelofs 외(2026), Energy 355:141178 | 실제 지역난방 스테이션, 조기 장애 검출 | 논문 초록에서 정상 동작 정확도 0.98, eventwise F0.5 0.83, 고객 보고 전에 발견한 고장 약 60%, 평균 3–5일 선행을 보고 | 고장 보고의 시간 기준, 독립 실제 고장과 다름; 사건 매칭 상세 및 정비별 검열 보정 성능 not found |

행별 원문:
- Noot 외: https://doi.org/10.36001/ijphm.2025.v16i2.4260 ; https://papers.phmsociety.org/index.php/ijphm/article/download/4260/2619 . 수치는 기존 총론에서 확인한 Table 6 중 필요한 비교만 가져왔다. 이번 조사에서 N-CMAPSS 검열 민감도 전체 수치 및 해당 구현 패키지의 공개 코드·라이선스: not found.
- Prince 외: https://doi.org/10.1371/journal.pone.0318349 ; https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318349 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11785332/
- Kvamme, Borgan: https://jmlr.org/papers/v24/19-1030.html ; https://www.jmlr.org/papers/volume24/19-1030/19-1030.pdf
- Severson 외: https://doi.org/10.1038/s41560-019-0356-8 ; https://escholarship.org/uc/item/9532z8t0 . 위 오차는 초록에서 보고한 값의 요약이며 동일 RMSE 또는 MAPE라고 간주하지 않았다. 세부 분모와 조건은 원문 재현 시 확인한다.
- Chen 외: https://doi.org/10.1016/j.aei.2020.101054 ; https://centaur.reading.ac.uk/89373/1/ADVEI%20-%20accepted%20version.pdf
- Roelofs 외: https://doi.org/10.1016/j.energy.2026.141178 ; https://www.sciencedirect.com/science/article/pii/S0360544226012843 . 출판사 직접 열람에 제한이 있어 색인 초록으로 확인한 범위이다. 본문 상세 사건 분모는 not found.

RMSE의 일반 평가 정의는

$$ RMSE=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(\widehat R_i-R_i)^2}. $$

$R_i,\widehat R_i$는 참 및 예측 RUL 또는 고장 간격(원자료의 cycle, day 등), n은 점수에 포함한 독립 평가사례 수이다. 서로 다른 시간단위의 RMSE를 비교하지 않는다. 검열된 참 RUL에 대치한 모형값을 사용한 RMSE는 별도 명칭으로 보고한다. 출처: Noot 및 Chen 논문 위 URL.

이벤트 탐지 정밀도 $P=TP/(TP+FP)$, 재현율 $R=TP/(TP+FN)$, $F_{0.5}=(1+0.5^2)PR/(0.5^2P+R)$로 정의하면 무차원이고 낮은 FP를 더 중시한다. TP, FP, FN은 사전에 고정한 사건 대응 규칙에 따른 건수이다. PreDist 논문의 세부 eventwise 대응과 정확도 분모가 이 일반 정의의 특정 구현과 동일한지 독립 확인하지 못했다(not found). 예후 Brier와 이벤트 탐지 F값은 다른 목표다. 방법·벤치마크 참고 https://github.com/AEFDI/EnergyFaultDetector ; https://doi.org/10.1016/j.energy.2026.141178 .

### 4.1 특히 재현 가치가 높은 새로운 연구

Prince 외(2025)의 IPCW Brier 연구는 합성에서 서로 다른 표본 크기, 검열 의존성, 가중모형 추정 위치를 비교했다. 설정에는 한 팔의 25/50/100/250/500개와 다른 팔 500개, 큰 완전자료(100만 표본) 비교 및 가중치 제한 5 등의 실험 조건이 있다. 저자 연구의 관측된 공변량 의존 검열을 무시할 경우 점수에 문제가 생기고, 훈련/시험 중 어느 자료에서 검열 분포를 추정하는지가 단독으로 보편적 정답을 결정하지는 않는다는 결과는 TAKT의 교차적합·외부 검증에 중요하다. 수치들은 해당 합성 실험 설정이며 현장 표준 임계값이 아니다. 논문 https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318349 . 저자가 명시한 재현 저장소 https://github.com/PrinceTh0/IPCW_Brier_estimation 는 이번에 웹 및 GitHub 파일 요청으로 직접 확인을 시도했으나 열람 실패했다. 라이선스·파일 크기·실행 재현: not found. 논문의 CC BY 공개 여부로 코드의 라이선스를 추정하지 않는다.

Kvamme·Borgan(2023)은 달력상 관측 종료일이 알려져 있는 경우를 별도로 다룬다. 정해진 행정 종료 시각 D가 horizon 이전인 자산을 모두 제외하는 평가와, 고장한 사례만 포함하는 complete-case는 다르다. D가 고장한 사례에도 사전에 알려져 있고 다른 추적 손실이 없다면, D가 horizon 이후인 집단 안에서는 완전 상태를 비교할 수 있다. 단, 이는 해당 지지집단의 점수다. 위험 기반 예방정비 M은 고정 달력 종료와 같지 않다. 출처 https://jmlr.org/papers/v24/19-1030.html . 원문 PDF의 텍스트는 확인했으나 페이지 스크린샷 접근에 실패하였다. 이 논문의 방법이 TAKT의 고위험 강제개입에서 positivity 위반을 해결한다고 주장하지 않는다.

Keogh·van Geloven(2024), Epidemiology 35(3):329–339, 기존 총론의 반사실 예측 검증은 전략 위반 시 인공 검열 및 가중을 적용하여 별도 완전자료 시뮬레이션의 참값과 대조한다. 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; R 재현 저장소 https://github.com/survival-lumc/Validation_Under_Interventions . 실제 제조 설비 데이터는 아니므로 통계 평가기의 패턴만 재사용한다. 코드 라이선스·크기·실행 결과의 이번 독립 재검증: not found.

**종합 판정**: 무작위 절단 학습자료의 정확도, 실제 fleet의 다음 수리 예측, 반사실 Brier 추정량의 편향은 서로 다른 축이다. 공개 산업 fleet에서 위험 기반 예방정비 정책을 적용한 뒤 동일 장비의 무정비 자연고장을 완전 관측해 여러 알고리즘의 순위를 교정한 독립 실증은 not found.

## 5. 오픈소스 구현의 교차검증 계약

### 5.1 후보와 실제 사용 범위

패키지 크기는 라이브러리 소스 배포물의 크기이지 모델·데이터·런타임 의존성의 합이 아니다. 소스 URL은 변경 가능한 브랜치일 수 있어 실제 도입에서는 태그/커밋을 고정해야 한다. 아래 버전은 조사 시 열람한 공개 배포본이지 최신 또는 호환성 보장이 아니다.

| 도구 | 입수 및 라이선스/크기 | 활용 | 알려진 한계 및 검사 |
|---|---|---|---|
| scikit-survival | pip install scikit-survival; Pölsterl(2020), JMLR 21(212):1–6; GPL-3.0-or-later; 0.28.0 공개본, PyPI 소스 배포 약 4.7 MB. https://pypi.org/project/scikit-survival/0.28.0/ ; https://pypi.org/project/scikit-survival/ | 생존모형, KM, Brier/IBS 비교 기준 | 기본 censoring KM은 공변량 독립 가정; 학습자료의 검열분포 및 지원 시간범위 확인. 조건부 시변 정책확률을 자동 보정하지 않음. https://github.com/sebp/scikit-survival/blob/main/sksurv/metrics.py |
| pycox | pip install pycox; BSD-2-Clause; 0.3.0 sdist 59.3 kB, wheel 73.6 kB. https://pypi.org/project/pycox/0.3.0/ ; https://github.com/havakv/pycox | 이산 hazard, 생존확률, IPCW 및 행정 검열 Brier | 구현상 가중치 합 정규화, max_weight 등 존재. time grid 및 tie 의미를 일치시킬 것. https://github.com/havakv/pycox/blob/master/pycox/evaluation/ipcw.py |
| pec (R) | install.packages("pec"); GPL(>=2); 2023.04.12 공개판, 파일 바이트 not found. https://cran.r-project.org/package=pec | 예측 오차 곡선, 공변량을 포함하는 검열모형 | cens.model="cox"와 검열 formula 지정 필요; 기저 공변량 Cox만으로 시간가변 개입을 자동 해결하지 않음. 관련 기능의 riskRegression 이관 확인. https://search.r-project.org/CRAN/refmans/pec/html/pec.html |
| rul_datasets | pip install rul-datasets; Tilman Krokotsch, MIT; 0.18.0 sdist 42.4 kB, wheel 53.8 kB. https://pypi.org/project/rul_datasets/ ; https://github.com/tilman151/rul-datasets | C-MAPSS/N-CMAPSS 입수·분할·정규화 | C-MAPSS max_rul 기본 125, percent_broken 등 상대 수명 기반 절단; N-CMAPSS downsampling 및 feature 선택·truncate_degraded_only가 있음. oracle 참 수명에 cap 금지, 상대 수명을 운영 정책 입력으로 금지. https://krokotsch.eu/rul-datasets/api/rul_datasets/reader/cmapss/ ; https://krokotsch.eu/rul-datasets/api/rul_datasets/reader/ncmapss/ |
| NASA ProgPy | pip install progpy; NASA-1.3 코드 라이선스; https://github.com/nasa/progpy ; https://github.com/nasa/progpy/blob/master/pyproject.toml ; 코드 바이트 not found | 물리 기반 예후 모형, 상태·사건 시뮬레이션, 데이터 로더 | 물리 모형의 실행가능성과 독립 실제 정확성은 별개. 데이터 사용권 별도. https://github.com/nasa/progpy/blob/master/src/progpy/datasets/nasa_cmapss.py |
| AEFDI EnergyFaultDetector | pip install energy-fault-detector; MIT; 코드 크기 not found. https://github.com/AEFDI/EnergyFaultDetector | PreDist/CARE 연계, 실제 장애 탐지 비교 | 개입의 반사실 IPCW는 별도 구현 필요 |
| NASA Prognostics Metrics Library | https://github.com/nasa/PrognosticsMetricsLibrary ; 코드 크기 및 이번 라이선스 재확인 not found | RUL 지표 비교 참고 | PHM RUL 지표와 생존 확률 평가를 혼동하지 말 것 |
| Validation_Under_Interventions | https://github.com/survival-lumc/Validation_Under_Interventions ; 코드 크기/라이선스 not found | 정책 위반 인공 검열, 반사실 score 재현 패턴 | 의료자료 연구; 실제 산업 정비 지식·물리모형이 아님 |
| IPCW_Brier_estimation | https://github.com/PrinceTh0/IPCW_Brier_estimation ; 논문 링크만 확인, 저장소 읽기 실패; 크기/라이선스 not found | 검열모형 민감도 연구의 재현 후보 | 다운로드 확인 전 사용가능하다고 단정 금지 |

전 패키지를 설치·실행하여 동일 결과를 확인한 것은 아니다. 공개 명세 및 소스 검토에서 발견한 인터페이스 차이를 구현 규격으로 삼는다. 코드·논문·데이터 라이선스를 각각 manifest에 저장하고 GPL 코드를 배포 제품에 포함할 경우 별도 의무 검토를 수행한다.

### 5.2 최소 생존 우도와 로그 변환

[확립/가정하] F에 대한 무정비 고장시각을 $T_i^0$, 실제 예방개입 시작 $M_i$, 행정 종료 $D_i$라 하고 $C_i=\min(M_i,D_i)$, $Y_i=\min(T_i^0,C_i)$, $\delta_i=I(T_i^0\le C_i)$로 표기한다(동일 시각 사건 순서는 로그 명세로 확정). 예측 시점 s의 위험집합은 그때까지 관측되고 목표 부품이 살아 있는 episode, 크기 $n_s$이다. horizon h, 평가 마감 $u=s+h$. 위험 예측 $\widehat r_i(s,h)=P(T_i^0\le u\mid T_i^0>s,H_i(s))$ 및 생존 예측 $\widehat S_i=1-\widehat r_i$는 무차원이다. 원 논문 및 기본 우도: https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

조건부 비정보성 검열인 경우 생존우도:

$$L=\prod_i f(Y_i\mid x_i)^{\delta_i}S(Y_i\mid x_i)^{1-\delta_i}.$$

$f$: 시간 역수 단위의 밀도, S: 무차원 생존함수, x: 당시 사용 가능한 공변량. 구간 검열 $(l_i,r_i]$의 기여는 $S(l_i)-S(r_i)$; 지연 진입 e의 경우 조건부 기여를 $S(e)$로 나눈다. 정확한 우측 검열 행을 고장으로 만들지 않는다. 연속 시간밀도와 이산 확률을 혼용하지 않는다.

[제안 이산 구현] tick k의 위험 $q_{ik}=P(T_i^0=k\mid T_i^0\ge k,H_i(s))$, $d_{ik}$: 관측된 고장 지시자. 각 episode의 관측 가능 위험 tick 집합 $\mathcal R_i$:

$$-\ell=-\sum_i\sum_{k\in\mathcal R_i}\big[d_{ik}\log q_{ik}+(1-d_{ik})\log(1-q_{ik})\big],\qquad
\widehat S_i(s,h)=\prod_{k=s+1}^{u}(1-q_{ik}).$$

시간은 원자료 cycle 또는 simulator tick. q는 tick당 조건부 확률이며 연속 hazard의 시간 역수 단위가 아니다. 관측 이후 tick은 음성(정상) 라벨을 부여하지 않는다. 위 우도는 검열이 정보를 가지지 않는다는 가정 또는 적절한 조건부 설명을 필요로 하며, 그 자체로 위험 기반 예방정비의 선택편향을 제거하지 않는다. 출처 위 NIST 및 반사실 평가 연구.

### 5.3 IPCW 및 시간별 점수: 라이브러리 간 다른 분모를 고정

의사결정 직전 이력 $H_i(k^-)$에 조건화한 미개입·추적 유지 확률

$$a_{ik}=P(\text{관측을 유지}\mid\text{직전 위험집합},H_i(k^-)),\quad
G_i(v)=\prod_{k=s+1}^{v}a_{ik}.$$

a와 G는 무차원 확률. 실제 logged propensity는 시험용 정책이 생성한 값이고, 실운영의 알려지지 않은 확률은 별도 추정한다. 행정 종료 D와 정책상 개입 M을 원인별로 로그에 남긴다. 어떤 tick에 결정과 고장이 모두 가능한 경우 정책 결정이 먼저라면 사건을 볼 수 있기 위한 그 결정의 관측확률까지 포함해야 한다. 아래 연속시간 표기는 고장 직전까지의 관측확률 $G(Y_i^-)$를 뜻하며 실제 이산 구현에서는 명시한 순서에 맞춘다.

$$w_i^F=\frac{\delta_i I(s<Y_i\le u)}{G_i(Y_i^-)},\qquad
w_i^S=\frac{I(Y_i>u)}{G_i(u)}.$$

u까지 생존 상태가 판명된 동시 종료의 경계 처리는 사전 규약에 따르고 별도 테스트한다. 검열된 이후 상태는 두 가중 모두 0이며 원래 분모 $n_s$에는 남긴다. 가정과 근거: Graf 외(1999), Statistics in Medicine 18:2529–2545, https://pubmed.ncbi.nlm.nih.gov/10474158/ ; Gerds·Schumacher(2006), Biometrical Journal 48:1029–1040, https://pubmed.ncbi.nlm.nih.gov/17240660/ ; Keogh·van Geloven(2024), https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

세 가지 다른 점수의 이름을 고정한다. $L_i=w_i^F(1-\widehat r_i)^2+w_i^S\widehat r_i^2$, $w_i=w_i^F+w_i^S$, $O_i$는 마감 결과가 판명되었는지 여부, $z_i=I(T_i^0\le u)$.

$$ BS_{\rm full}=\frac{1}{n_s}\sum_i(z_i-\widehat r_i)^2,$$

$$ BS_{\rm CC}=\frac{\sum_i O_i(z_i-\widehat r_i)^2}{\sum_i O_i},\qquad
BS_{\rm HT}=\frac{\sum_i L_i}{n_s},\qquad
BS_{\rm HJ}=\frac{\sum_i L_i}{\sum_i w_i}.$$

모두 무차원. complete-case는 관측된 상태만의 분모이며 원래 위험집합의 점수라는 보장이 없다. HT는 비정규화 IPCW, HJ는 가중합 정규화(Hájek형), 유한표본 HT는 1을 넘을 수도 있다. 분모 0 또는 필요한 경로 G=0은 not estimable로 표시한다. 실제 scikit-survival 코드에서 n을 분모로 사용하는 Brier, pycox ipcw.py에서 가중합을 분모로 사용하는 구현을 각각 확인했다. https://github.com/sebp/scikit-survival/blob/main/sksurv/metrics.py ; https://github.com/havakv/pycox/blob/master/pycox/evaluation/ipcw.py . 두 패키지가 같은 이름으로 제공하는 Brier 값을 무조건 동등하게 합치면 안 된다. 동일 시간 그리드, 생존/고장 확률 방향, tie, 가중치 상한, 분모, KM 추정 대상 및 지원범위를 맞춘 경우에만 cross-check한다.

고위험 상태의 미개입 가능성이 0이면 positivity가 깨져 평가 대상 전체를 복구할 수 없다. 미측정 작업자 판단으로 검열과 무정비 고장이 같이 결정되면 관측 공변량만으로 충분하지 않다. 실제 미개입 관측은 목표 무정비 전략과 일치해야 하고, 정책으로 바뀌는 부하 등도 정의해야 한다. 조건부 교환가능성, 일관성, positivity, 검열모형 정합성은 공개 데이터나 패키지 이름으로 증명되지 않는다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://doi.org/10.1371/journal.pone.0318349 .

### 5.4 보정 및 가용성의 추가 지표

예측확률에 따라 미리 고정한 구간 $B_b$의 수를 $n_b$라 한다. 다음은 제안한 그룹별 calibration 계산이다.

$$\bar r_b=\frac{\sum_{i\in B_b}\widehat r_i}{n_b},\quad
\widehat F_b^{HT}(u)=\frac{\sum_{i\in B_b}w_i^F}{n_b},\quad
\widehat F_b^{HJ}(u)=\frac{\sum_{i\in B_b}w_i^F}{\sum_{i\in B_b}w_i}.$$

$b$는 고정 확률 bin, 분모는 전체 그룹 또는 그룹의 가중합이다. 비교 대상은 그 그룹의 숨겨진 완전자료 고장비율이다. HT의 유한표본값을 임의로 잘라 calibration이 좋아진 것처럼 만들지 않는다. HJ와 HT를 구별하여 보고한다. 그룹 내 지원 부족은 빈 값을 사용한다. 반사실 calibration의 근거 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

$$IBS(s;h_a,h_b)=\frac{\int_{h_a}^{h_b}BS(s,h)\,dh}{h_b-h_a},\qquad
ESS=\frac{(\sum_i w_i)^2}{\sum_i w_i^2}.$$

IBS는 사전 고정한 지원 구간에서 적분(이산 grid에서는 사다리꼴 등 고정 수치 적분), ESS는 가중치 불균형 진단을 위한 유효 표본수(episode 단위의 척도)이다. 실제 데이터 지원 밖의 horizon을 섞지 않는다. 최대·상위 분위수 가중, 검열 유형별 비율, ESS, 가중 절단 민감도를 동시 보고한다. 허용 ESS 또는 가중 절단의 범산업 공통 임계값: not found. https://doi.org/10.1371/journal.pone.0318349 ; https://jmlr.org/papers/v24/19-1030.html .

## 6. 완전 궤적 위에 개입을 덧씌우는 재현 실험

### 6.1 자료의 두 층 및 재현 패키지 manifest

[제안] 기존 총론의 인공 검열 설계를 실제 공개 데이터 파일의 계약으로 구체화한다.

| 파일/원장 | 필수 내용 | 접근 주체 |
|---|---|---|
| dataset_manifest.json | URL, 원본 버전, 다운로드 날짜, 원본 바이트, 원저자 체크섬, 로컬 SHA-256, 이용조건, 가공 코드 버전 | 전체 |
| split_manifest.csv | dataset/subset/unit/episode, train/censor-fit/calibration/test 구분 | 전체; 시험 미래 정보 제외 |
| oracle_endpoints.parquet | true T 또는 benchmark EOL, termination_reason, 참 상태, 참 RUL, 원본 전체 hash | 봉인 채점자만 |
| observed_trajectory.parquet | episode, tick, 실제 센서, observed_at, available_at, 계측 단위·결측·교정 | 모델 및 정책 |
| policy_decisions.parquet | decision time, 실제 실행 전 이력 요약, 조건부 선택확률, 난수 key, 행동·사유, 미개입 결정 포함 | 검열모형 및 채점자 |
| interventions.parquet | 승인·시작·완료·복귀, 부품, 예방/고장수리/점검 유형, 정비 자원 | 평가자, 발행 당시 가용 이력만 모델에 |
| frozen_predictions.parquet | 발행 s, horizon, model hash, risk 또는 survival, 대상 ID, feature cutoff | 채점자 |
| scores.parquet | estimand, F/M/D, G, n_s, ESS, complete/HT/HJ/기타 지표, paired seed와 불확실도 | 평가자 |

훈련·평가·검열모형 적합·calibration 사이 자산 누수를 막는다. 같은 엔진·베어링의 서로 다른 시계열 창을 분할 반대편에 넣지 않는다. C-MAPSS 원래 test의 RUL 벡터는 종료시간을 알 수 있지만 이후 센서 없이 동적 정책을 재생할 수 없다는 점에서 따로 둔다. 기존 학습 FD001의 완전 엔진, 다음으로 FD002–004, 이어서 N-CMAPSS, XJTU-SY 순으로 확대한다. N-CMAPSS benchmark EOL이 기능고장인지 불분명한 경우 별도 종점으로 등록한다. 자료 근거 https://zenodo.org/records/15346912 ; https://www.mdpi.com/2306-5729/6/1/5 ; https://biaowang.tech/xjtu-sy-bearing-datasets/ .

### 6.2 정책을 명시적으로 실행하는 방법

정책은 평가하려는 모델의 참 RUL이 아니라 당시 관측 가능한 rolling sensor, 사용시간, 운전상태 및 점검 기록을 사용한다. 예로 훈련셋에서 산출한 표준화 및 위험 점수 z를 고정한다. $p_{ik}$는 결정기회 k의 예방개입 확률, $U_{ik}$는 [0,1) 균등 난수이다. 아래 설정은 연구 설계이며 현장 빈도가 아니다.

| 정책 팔 | 규칙 | 검증 대상 |
|---|---|---|
| P0 | 개입 없음 | oracle |
| P1 | 모든 자산 동일 확률 p | 비정보성 검열 대조 |
| P2 | $p_{ik}=p_{\min}+(p_{\max}-p_{\min})/(1+\exp[-(a+bz_{ik})])$ | 관측 위험 의존 검열 |
| P3 | P2에 예정 점검·승인·정비 인력 가용성 추가 | 시변 의사결정; 실제 구현에는 자원 제약 반영 |
| P4 | $p_{ik}=I(z_{ik}>z_*)$ | 양의 확률 위반, 지원 없음 처리 |
| P5 | 기록하지 않은 latent 상태도 정책에 영향(고의적 가정 위반) | 미측정 교란 민감도 |
| P6 | 고정 달력 판 종료 | administrative Brier 비교 |

$p,p_{\min},p_{\max}$는 기회당 무차원 확률, a,b,z,z_*는 무차원. P2·P3의 양의 지지 영역에서는 $0<p_{\min}<p_{\max}<1$을 설정한다. 해당 범위와 목표 검열률은 훈련/파일럿에서 고정하며 시험 truth로 맞추지 않는다. P4·P5에서는 실패할 가능성을 검증하며 성공으로 포장하지 않는다. 정책은 $U_{ik}<p_{ik}$에서 M을 발생시켜 원 episode의 관측을 중단한다. 동일 tick의 처리 순서(예: 센서 도착→결정→실행→그 tick의 고장 관측)를 고정하고 그 순서에 맞춰 G를 기록한다. 이 설계 근거 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://doi.org/10.1371/journal.pone.0318349 .

실제 완전 궤적에 적용할 어댑터 의사코드(제안, NASA 자료 접근 실패로 실행하지 않았음):

~~~python
# loader는 파일별 독립 endpoint 사유 확인 후 full episode를 제공한다.
# 각 episode의 truth 및 post-stop rows는 sealed scorer에만 쓴다.
# landmark s에서 모든 비교모델의 예측을 먼저 고정한다.
def mask_episode(full, landmark, policy, keyed_uniform):
    visible = []
    decisions = []
    for row in full.rows_until(landmark):
        visible.append(row.public_features())
    for k in full.decision_ticks_after(landmark):
        # 정책은 아직 보지 않은 그 tick 이후 센서/endpoint/RUL에 접근 불가.
        history = history_as_of(visible, k, phase="before_decision")
        p = policy.probability(history)
        assert 0 <= p <= 1
        u = keyed_uniform(full.id, k, policy.seed)
        stop = (u < p)
        decisions.append((full.id, k, p, u, stop, history.digest()))
        if stop:
            return visible, decisions, (k, "preventive_intervention")
        if full.failure_confirmed_at(k):
            return visible, decisions, (k, "observed_failure")
        visible.append(full.public_row_at(k))
    return visible, decisions, (full.last_tick, "end_of_observation")
~~~

full.failure_confirmed_at은 마스킹 시뮬레이션 내부의 원자료 사건 확인 함수이며 예측기·정책에 제공하지 않는다. 실험에서는 landmark에 들어가기 전의 선정도 공통 규칙으로 처리한다. horizon 이전 추적 종료와 임계값 미도달을 구별하고 예측 이후 정비 정책이 바뀌더라도 이미 생성한 예측을 다시 계산하지 않는다.

평가 팔을 ① 봉인 완전 truth, ② complete-case, ③ 주변 KM IPCW, ④ 로그에 조건화한 추정 IPCW, ⑤ 기록된 참 정책확률 IPCW(oracle), ⑥ 가중 제한 및 라벨 불명 민감도로 나눈다. 모든 팔에서 동일한 모델·예측·landmark·horizon을 사용한다. 추가 연구로 학습자료 검열과 시험자료 검열을 2축으로 바꾸되, 평가기 편향 검증과 검열을 고려한 학습법 비교를 혼합하지 않는다.

### 6.3 이번에 직접 실행한 합성 단위시험: 순위 역전과 불안정성

[실행] 다음은 NASA에 대한 성능 결과가 아니라 평가기 자체의 동작을 확인하는 독립된 최소 시험이다. s=0, horizon=5, 고위험층 80개는 T=3에서 고장, 저위험층 40개는 T=9에서 고장인 완전 정답을 설정했다. k=1에 한 번만 예방적 제거 여부를 선택한다. 층 H/L은 관측 가능한 위험 표시자로 설정했고 정책에 숨겨진 실제 T를 입력하지 않았다. 이 단순 구조는 센서 변화가 없는 퇴화 사례이다. G_H,G_L은 각각 그 층의 관측 유지 확률, 검열확률은 1-G이다. A와 B의 예측은 비교 전 동결한다.

| 층 | n | horizon 고장 truth | A 고장예측 | B 고장예측 |
|---|---:|---:|---:|---:|
| H | 80 | 1 | 0.80 | 0.40 |
| L | 40 | 0 | 0.45 | 0.10 |

$$BS_{A,full}=(80(1-0.8)^2+40(0.45)^2)/120=0.0941666667,$$
$$BS_{B,full}=(80(1-0.4)^2+40(0.1)^2)/120=0.2433333333.$$

참값 A 우수. NumPy 난수 생성기 seed 5050, 정책별 1,000회, 회당 n=120, 다섯 정책에 순서대로 난수를 사용했다. 직접 계산한 결과:

| $G_H,G_L$ | 실제 검열 비율(반복 평균) | CC A | CC B | CC 역전율 | HT A | HT B | HT 역전율 | 평균 ESS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.00,1.00 | 0.0000 | .09417 | .24333 | 0.0% | .09417 | .24333 | 0.0% | 120.00 |
| .65,.65 | .3513 | .09420 | .24325 | 0.0% | .09402 | .24272 | 0.0% | 77.84 |
| .25,.90 | .5344 | .14544 | .13289 | 69.8% | .09405 | .24073 | 0.0% | 39.45 |
| .05,.90 | .6664 | .18661 | .04422 | 100% | .09415 | .24232 | 8.7% | 9.48 |
| .00,.90 | .7000 | .20250 | .01000 | 100% | not estimable | not estimable | not estimable | not estimable |

| $G_H,G_L$ | HT 복구 RMSE A | HT 복구 RMSE B | HJ 평균 A | HJ 평균 B |
|---|---:|---:|---:|---:|
| 1.00,1.00 | 0 | 0 | .09417 | .24333 |
| .65,.65 | .00820 | .01921 | .09420 | .24325 |
| .25,.90 | .00635 | .04792 | .09563 | .24018 |
| .05,.90 | .01310 | .11644 | .10111 | .22837 |
| .00,.90 | not estimable | not estimable | not estimable | not estimable |

반올림 전 실제 평균 검열 비율은 .3513416667, .5343583333, .6664000000, .6999500000이다. 역전율은 A 점수가 B보다 큰 반복 수 / 1,000으로 정의했다. 동일 반복에서 두 모델의 결과와 검열 마스크는 같다. 평균 ESS의 단위는 episode 수의 척도이며 독립적인 실제 장비를 추가한 것이 아니다. RMSE는 1,000회 점수와 위 full 점수 차이의 제곱평균제곱근이다. 수치는 이 보고서의 계산이며 외부 문헌의 결과로 인용하지 않는다. 방법 출처: https://pubmed.ncbi.nlm.nih.gov/17240660/ ; https://doi.org/10.1371/journal.pone.0318349 .

실행 코드(난수 생성 순서 및 공식 포함):

~~~python
import numpy as np

rng = np.random.default_rng(5050)
B, N = 1000, 120
# known stratum labels; outcome construction is separate from policy
y = np.r_[np.ones(80), np.zeros(40)]
a = np.r_[np.full(80, .8), np.full(40, .45)]
b = np.r_[np.full(80, .4), np.full(40, .1)]
loss = np.stack([(y-a)**2, (y-b)**2], axis=1)
truth = loss.mean(axis=0)
print("truth", truth)
for gH, gL in [(1.,1.), (.65,.65), (.25,.9), (.05,.9), (0.,.9)]:
    g = np.r_[np.full(80, gH), np.full(40, gL)]
    keep = rng.random((B, N)) < g
    k = keep.sum(axis=1)
    cc = (keep @ loss) / k[:, None]
    print("g", gH, gL, "censor", 1-k.mean()/N,
          "CC", cc.mean(axis=0),
          "reversal", np.mean(cc[:,0] > cc[:,1]))
    if gH > 0:
        w = keep / g
        ht = w @ loss / N
        haj = (w @ loss) / w.sum(axis=1)[:, None]
        ess = w.sum(axis=1)**2 / (w*w).sum(axis=1)
        print("HT", ht.mean(axis=0),
              "RMSE", np.sqrt(((ht-truth)**2).mean(axis=0)),
              "reversal", np.mean(ht[:,0] > ht[:,1]),
              "Hajek", haj.mean(axis=0), "ESS", ess.mean())
    else:
        print("HT/HJ: not estimable in target population")
~~~

원 실행에서는 위 else 문 대신 결과 출력을 생략했으며 수치 계산은 동일하다. 이 seed와 순서에서 분모 0인 반복은 발생하지 않았다. 일반 CI 구현에서는 분모 0을 감지하여 not estimable로 처리한다. 이 시험은 정책 선택확률을 정확히 알고 모든 위험층이 주어진 경우에만 HT 교정의 성질을 확인한다. 실제 정책에서 G를 추정하는 오차, 동적 부하, 경쟁위험, 센서 드리프트, 모델 훈련 등은 시험하지 않았다.

**왜 순위가 뒤집히는가**: 두 모형의 고위험층 loss 차이 A−B는 .04−.36=−.32, 저위험층 차이는 .2025−.01=.1925이다. 전체 위험집합에서 차이는 음수인데 고위험층 관측률이 낮으면 complete-case 분모와 구성 자체가 변한다. 기대 관측층 비중을 사용하는 극한적 조건은 $80G_H(-.32)+40G_L(.1925)>0$, 즉 $G_H/G_L<0.30078125$일 때 CC는 B를 선호한다. 이것은 기대 numerator의 부호 조건이며 유한표본 확률 자체는 아니다. .25/.90≈.2778의 조건에서 실제 반복 역전율 69.8%는 이를 보여준다. .05/.90 조건에서는 참 G를 알아도 큰 가중치가 소수의 남은 고위험 사례에 집중되어 불안정하다. 0/.90에서는 관측 없는 고위험층을 가중으로 복원할 수 없다.

**채택/기각**: 이 단위시험에서 complete-case를 공식 무정비 예후 채점으로 기각한다. 보정 IPCW 역시 지지 조건과 충분한 정밀도 없이 보편적으로 승인하지 않는다. 실제 NASA/실험실 원자료에서 같은 평가를 수행하고 순위 보존을 확인하는 작업은 아직 실행하지 않았다. 원자료의 실제 ZIP 접근이 이번 환경에서 실패했기 때문이다. 이 한계를 합성 시험 결과로 덮지 않는다.

### 6.4 실제 벤치마크 실험의 완료 기준(제안)

반복 b 및 동일 평가집합의 모델차 $\Delta_b^{m}=BS_{A,b}^{m}-BS_{B,b}^{m}$, 완전자료 기준 $\Delta_b^0$를 계산한다. m은 CC, KM, conditional HT, oracle HT, HJ 등으로 구분한다.

$$\text{Bias}_A^m=B^{-1}\sum_b(BS_{A,b}^m-BS_{A,b}^0),$$
$$\text{RecoveryRMSE}_A^m=\sqrt{B^{-1}\sum_b(BS_{A,b}^m-BS_{A,b}^0)^2},$$
$$\text{Reversal}^m=B^{-1}\sum_b I(\Delta_b^m\Delta_b^0<0).$$

B는 반복 정책 시드 수, 점수는 무차원, reversal의 분모는 estimable인 반복과 전체 반복을 구별하여 표기한다. tie 및 통계적 구별 불가도 별도로 집계한다. 모델 비교의 신뢰구간은 자산 단위 군집 재표집과 paired 차이로 계산하며 반복 창을 독립 장비로 세지 않는다. complete-case 순위가 신뢰 가능한 complete truth와 역전되면 공식 평가로 기각한다. 역전이 없었다고 불편성을 증명하지 않는다. IPCW 보정 결과가 full 점수와 순위를 사전 등록한 허용오차 내에 복구하지 못하면 검열보정 자체를 재검토한다. 허용차는 공장 목적과 시험 정밀도에 따라 사전 등록하며 보편적 값은 not found. 근거 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://doi.org/10.1371/journal.pone.0318349 .

## 7. 공장 시뮬레이터로 가져올 때: 독립 참조와 생산능력

[제안] X050의 평가 목표를 세 가지로 나눈다.

- 무정비 기능고장 예측: 예방개입 때문에 원 수명이 관측 불가능해지면 검열. 조건부 IPCW 및 봉인 truth로 평가.
- 현정책에서의 다음 사건 위험: 실제 예방정비를 경쟁사건으로 포함하거나 복합 사건을 명시. 운영 fleet에서 관측 가능한 목표를 평가.
- 정책 이익: 동일 초기 물리상태에서 정비 정책을 실행하고 양품, 고장, 가용시간, 소모품·인력·부품 비용을 비교. 예후 score만으로 대체 금지.

근거 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://www.backblaze.com/blog/?p=111726 ; https://zenodo.org/records/19496480 .

참조계측과 상태 전이를 다음처럼 분리한다. $x^*$는 참 물리 상태, z는 관측센서, y_ref는 별도 확인 계측값:

$$z(t)=a(t)x^*(t)+b(t)+\epsilon(t),\qquad y_{\rm ref}(t)=x^*(t)+\epsilon_{\rm ref}(t).$$

a는 무차원 감도, b·epsilon·x*·z·y_ref는 물리량의 단위, 예를 들어 용량 Ah 또는 공구 마모 mm. 계측 교정은 a,b 및 측정불확도를 바꾸는 개입이고 물리 정비는 $x^*$의 상태전이를 바꾸는 별도 개입이다. 독립적인 y_ref가 동일한 물리량을 측정할 경우 오차의 관계 및 참조값의 불확도를 기록한다. Oxford의 정기 용량 시험이나 베어링 분해 손상 확인은 참조 채널을 만드는 예시이지 모든 센서의 계측 불확도를 독립적으로 검증한 근거는 아니다. https://ora.ox.ac.uk/objects/uuid:9aae61af-2949-49f1-8ad5-6aea448979e5 ; https://github.com/WangBiaoXJTU/xjtu-sy-bearing-datasets ; https://zenodo.org/records/15846963 . 해당 반도체 장비의 a,b 및 독립 측정 불확도 숫자는 not found.

실제 정책효과의 별도 시험에서는 외생 조건을 같은 시드로 맞춘 분기 A(기존)와 B(변경)를 비교한다. 합성 궤적의 마스킹만으로 정비 후 물리 상태를 생성하지 않는다. 사전 검증한 정비 상태전이와 자원 사용 기록이 필요하다.

$$A_{\rm cap}=\frac{\int_0^H I_{\rm scheduled}(t)I_{\rm available}(t)dt}{\int_0^H I_{\rm scheduled}(t)dt},$$
$$J_\pi=C_{\rm PM}+C_{\rm CM}+C_{\rm quality}+C_{\rm inspection}+C_{\rm downtime}+C_{\rm other},\qquad
\Delta J=J_{\rm new}-J_{\rm base}.$$

H는 비교기간(시간, tick 또는 cycle 중 선언된 것), I는 지시함수, A_cap은 계획시간 중 가용시간 비율(분모 0이면 미정의), 비용항은 공통 원/게임 비용단위이다. 실제 양품수/시간 및 병목 자원 생산량은 A_cap과 별도로 집계한다. 정비가 가용 생산시간을 줄이고 동시에 고장을 줄일 수 있으므로 양쪽 결과가 필요하다. 원장에 지각과 정지 비용을 중복 합산하지 않는 계약도 별도 확정한다. 이 수식은 제안한 회계 정의이며 공개 운영 데이터에 특정 공장 비용계수가 있다는 의미가 아니다. 비용·정비 결과의 관련 운영 데이터 https://www.nature.com/articles/s41597-025-04802-6 ; 정비 유형 기록 https://zenodo.org/records/19496480 . TAKT 장비별 실측 정비시간·노동·부품비용·생산능력 변화 및 독립 검증 허용치는 not found.

## 8. 확인하지 못한 근거와 조사 한계

| 미확인 사항 | 결과 및 다음 조치 |
|---|---|
| 원자료 ZIP을 실제 획득하여 파일별 물리 종료 사건, 해시 확인 | not found/미수행. NASA·PHM·Zenodo 다운로드 제한; 버전·기탁 체크섬은 조회 |
| 원 N-CMAPSS의 자산별 예방정비 유형, 선택확률 및 자연고장 truth | not found. 해당 데이터는 합성 RTF로 사용 |
| 실운영 fleet의 예방제거된 전체 부품의 자연수명 독립 참값 | not found. 운영 이력은 관측 가능한 사건/라벨 감사로 한정 |
| Backblaze 공개 개별 이벤트의 예방/반응 제거 사유 | not found. 운영사 집계 비율로 개별 라벨 생성 금지 |
| PreDist 사유별 누락 여부 및 검사 발견과 실제 물리 발생의 구별 | not found. ZIP 접근 후 필드 전수 확인 필요 |
| PreDist/C-MAPSS/N-CMAPSS/Scania 등 일부 정식 데이터 이용 라이선스 | not found. 다운로드 가능과 사용·재배포 권리를 분리 |
| Prince 재현 패키지 파일·라이선스·실행 | not found. 논문의 링크는 확인했으나 저장소 직접 열람 실패 |
| 실제 NASA/베어링 궤적에 대해 인공 정비정책 실행 후 IPCW 성능 | not found/미수행. 이번 직접 실행은 고정 위험층 합성 시험뿐 |
| 모든 패키지 동일 release에서 설치 및 실행 | 미수행. 문서·소스 대조 및 직접 계산만 수행 |
| 모든 산업에 공통된 검열 보정 허용오차/ESS/가중 절단 임계값 | not found. 사전 판정 계약으로 선택 |
| 실제 계측기 교정·검사 계획·예방정비가 동시에 변하는 공개 무작위 fleet 및 독립 생산량 | not found. TAKT 내부 paired 실험 필요 |

검색은 기존 총론을 읽은 후 NASA/PHM 대회 공식 안내, 공개 기탁 레코드, 운영사 데이터 설명과 정비 기록, 오픈소스 릴리스/소스, 검열평가 재현 연구를 우선했다. MDPI 일부 직접 열람, 출판사 본문, 파일 다운로드 및 일부 PDF 스크린샷이 접근 제한 또는 캐시 미스로 실패했다. 실패한 경우 읽은 메타데이터·초록·색인 원문과 기존 총론의 확인 범위를 표시했고 없는 정보를 보완해 만들어내지 않았다. 일부 이용권은 라이선스 표시값을 직접 확인할 수 없어 보류했다. 원자료의 다운로드 및 대규모 데이터 모델 훈련을 수행하지 않았다. 보고서의 실제 수치 실행 결과는 제6.3절의 Python 합성 단위시험에만 해당한다.

## 9. 최종 권고: 이 시각에서 우리 사례에 바뀌는 것 ↔ 근거 URL

| 우선순위 | 이 시각이 바꾸는 구현·판정 | 근거 URL |
|---|---|---|
| P0 | 데이터 원본을 버전·해시·라이선스와 함께 봉인; FD001부터 완전 엔진 재분할, RUL cap 없이 truth 보관 | https://zenodo.org/records/15346912 ; https://krokotsch.eu/rul-datasets/api/rul_datasets/reader/cmapss/ |
| P0 | N-CMAPSS 원자료와 PHM 대회판 분리; 가상·잠재·미래 변수 봉인, 대회 제외 규칙 적용 | https://www.mdpi.com/2306-5729/6/1/5 ; https://data.phmsociety.org/2021-phm-conference-data-challenge/ |
| P0 | 예방정비·실제 기능고장·교체·행정 종료·미분류를 별개 라벨; 공개 운영 failure=1을 그대로 자연고장으로 쓰지 않음 | https://www.backblaze.com/blog/?p=111726 ; https://zenodo.org/records/19496480 ; https://www.nature.com/articles/s41597-025-04802-6 |
| P0 | 과거 발행 예측을 봉인하고 시변 결정확률·미개입 행동까지 기록; G=0이면 not estimable | https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://doi.org/10.1371/journal.pone.0318349 |
| P0 | HT/HJ/CC 분모 및 censoring model을 고정하고 교차검증; 고정 행정 종료는 별도 평가 | https://github.com/sebp/scikit-survival/blob/main/sksurv/metrics.py ; https://github.com/havakv/pycox/blob/master/pycox/evaluation/ipcw.py ; https://jmlr.org/papers/v24/19-1030.html |
| P0 | 완전 궤적에 관측 위험 정책을 마스킹; 숨은 정답과 비교, 순위가 역전하는 complete-case 기각; 고가중 불안정성 공개 | https://pubmed.ncbi.nlm.nih.gov/17240660/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://doi.org/10.1371/journal.pone.0318349 ; 본 보고서 제6.3절 재현 코드 |
| P1 | 실제 실험실 베어링·정기 용량검사로 센서와 독립 참조 라벨을 연결, 미래 분해 결과 입력 금지 | https://biaowang.tech/xjtu-sy-bearing-datasets/ ; https://ora.ox.ac.uk/objects/uuid:9aae61af-2949-49f1-8ad5-6aea448979e5 ; https://doi.org/10.1038/s41560-019-0356-8 |
| P1 | 운영 데이터 라벨 수정 및 단위 변경을 manifest에 포함하고 정비 사유 감사; 버전 간 점수 비교 전 재실행 | https://zenodo.org/records/15846963 ; https://zenodo.org/records/19496480 ; https://github.com/AEFDI/EnergyFaultDetector |
| P1 | 공개 코드/데이터/논문의 사용권 각각 확인, 재현 패키지 접근 실패 표시; GPL·MIT·NASA-1.3·ODbL을 한 라이선스로 취급하지 않음 | https://pypi.org/project/scikit-survival/0.28.0/ ; https://github.com/tilman151/rul-datasets ; https://github.com/nasa/progpy/blob/master/pyproject.toml ; https://ora.ox.ac.uk/objects/uuid:9aae61af-2949-49f1-8ad5-6aea448979e5 ; https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318349 |
| P1 | 예후 점수와 생산능력·정비 비용을 별도 게이트로 판정; 공개 마스킹 실험을 실제 정비의 인과 효과라고 말하지 않음 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://www.nature.com/articles/s41597-025-04802-6 ; https://zenodo.org/records/19496480 |
