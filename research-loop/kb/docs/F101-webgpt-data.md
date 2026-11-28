---
id: F101-webgpt-data
question_id: F101
domain: factory-sim
source: webgpt-data
title: 유사 공정 파형의 정렬과 패턴 구별
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 상태별 패턴 분화 단계
---
# F101 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F101 연구 보고서 — 반복 공정 패턴과 신규 운전 패턴을 구별하기 위한 공개 검증 자산

- 조사일: 2026-11-29
- 관점: 공개 데이터, 벤치마크, 연구 재현 패키지, 오픈소스 구현, 공개 경진대회. 일반적인 알고리즘 문헌 종설을 반복하지 않는다.
- 기존 종설 확인: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F101/webgpt.md (master, 읽은 blob SHA: efabad9f7f2223416221a5a0688a23b7ccce1212). 기존 보고서의 식각 자료, PLC 압력·전류 자료, LoCoMotif 및 TSMD 등은 연결만 하고, 신규 자산을 우선한다.
- 조사 방식: 일반 채팅과 웹 검색으로 논문·공식 저장소·데이터 배포 기록·경진대회 규칙을 확인. Deep Research 미사용. 공개 CBF 생성식 기반의 독립 합성 실험을 실제 실행했다. 공개 실공정 원시 파일 전체 및 각 오픈소스 패키지를 직접 설치·실행한 것은 아니다.
- 표기: **확립** = 수학적 정의 또는 원출처에 명시된 사실; **사례** = 해당 논문·자료에서만 확인된 실증; **제안** = TAKT/AMS용 신규 검증 설계; **not found** = 조사 범위에서 확인되지 않은 정보. 공개 열람 가능성과 상업적 사용 허가는 별개다.

## 0. 결론: 데이터가 하나가 아니라 서로 다른 진실값을 가진 네 종류가 필요하다

가장 중요한 발견은 시간 차이가 있는 반복을 검증하는 자료와, 진짜 신규 운전 유형을 검증하는 자료, 실제 물리 고장을 검증하는 자료가 서로 다르다는 것이다. 하나의 분류 정확도로 세 문제를 모두 승인하면 안 된다.

| 우선순위 | 신규 공개 검증 자산 | 무엇을 판정할 수 있는가 | 제한 |
|---|---|---|---|
| P0 | CBF 저자 공개 생성식 | 의도적으로 위치·길이·진폭을 바꾼 반복 및 미등록 파형의 오분류 | 합성 신호; 공정 물리성 없음 |
| P1 | ME-AD 로봇 동작·열화 자료 | 실제 반복 동작, 실행 속도/궤적 변화, 실제 마모 조건의 구별 | 반도체가 아니고 독립적인 시간 왜곡 정답 함수가 없음 |
| P1 | ST-AWFD 웨이퍼 제조 데이터 | 레시피 단계가 다른 길이의 다변량 웨이퍼 시계열, 정상/이상 분류, 선택 단계의 존재 | 시간 및 센서 값 정규화, 비상업 라이선스; 실제 초·물리 진폭 검증 불가 |
| P1 | CNC 제품 전환 데이터 | 반복되는 제품 전환과 서로 다른 전환 유형, 실제 단계 경계, 작업자 학습으로 인한 변화 | 실험실 장비, 알려진 제품/프로그램 정보의 누출 통제 필요 |
| P2 | PHM 2023 기어박스 | 회전 속도 차이와 회전 기준 위상, 부하 및 손상 조건 분리 | 기어 신호; 배치 레시피 전체로 전이 불가 |
| P2 | TSSB / TSB-SEG | 구간 경계와 상태 수 추정의 벤치마크 | 반복 유형의 의미 또는 물리적 인과관계 보증 없음 |

원출처: https://www.math.ucdavis.edu/~saito/contrib/ ; https://zenodo.org/records/20817531 ; https://github.com/STMicroelectronics/ST-AWFD ; https://zenodo.org/records/15735480 ; https://data.phmsociety.org/phm2023-conference-data-challenge/ ; https://github.com/ermshaua/time-series-segmentation-benchmark ; https://github.com/fchavelli/TSB-SEG .

**AMS에 대한 제안:** 첫째, 기존 패턴 알고리즘(A0)을 그대로 기준으로 보존한다. 둘째, 공개 생성식으로 정렬의 이득과 과도한 정렬의 손실을 독립 확인한다. 셋째, 제조 데이터에서 배치/제품 전환 단위 홀드아웃으로 재검증한다. 넷째, TAKT의 기존 평가 표에 패턴 단계의 false split, missed repeat, missed novelty, missed physical fault, 보류율, 시간 비용을 추가한다. 이 마지막 실험 없이는 AMS 변경을 승인하지 않는다.

이번 대화에서 실제 실행한 CBF 비교에서는 고정 시간 템플릿 대비 위치·지속시간 탐색 템플릿 뱅크가 전체 정상 반복의 거절을 42/400에서 17/400으로 줄였고, 오분류까지 포함한 반복 누락을 170/400에서 17/400으로 줄였다. 그러나 신규 funnel 유형을 기존 유형으로 오인한 사례가 97/200 남았다. 이는 §6의 자체 생성·실행 결과이며, 출판된 산업 성능이 아니다. **반복 인식 개선만으로 신규 패턴 판정을 승인할 수 없다는 직접적인 반증 시험**이다.

## 1. 관측 단위, 라벨 및 판정 시점

### 1.1 우리 문제의 범위

TAKT/AMS의 현재 내부 측정은 검출 59/65, 정확 설비 14/71(복수 응답 허용 42/71), 정확 원인 8/71, 레버 연결 7/71, 실제 해결 0/81이다. 사용자 제공 기준으로 62 pinned moments, 81 scorable events이며 한 what-if 후보에 약 79초, 전체 예산 120초다. 진짜 설비 직접 정비 5/5와 최상위 설비 적중 16/92는 별도의 내부 시험이다. 서로 다른 분모를 같은 모집단의 연속 확률처럼 곱하지 않는다. 내부 근거: 사용자 제공 문제문과 01-FACTORY-SIM-BRIEF.md(공개 URL: not found), 기존 F101 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F101/webgpt.md .

F101의 목표는 세정부터 마킹·포장까지의 모든 공정에 같은 파형 템플릿을 부여하는 것이 아니다. 운전 상태 확인 및 정보 구간 추정 이후, 어떤 관측이 반복 유형에 속하는지 검증할 수 있는 자료와 실험 규약을 확보하는 것이다. 설비 조준 실패, 가용 레버 소진, 자발 종료 사건은 별도 실패 경로이므로 패턴 단계 개선만으로 실제 해결 0/81을 개선한다는 근거는 not found.

### 1.2 검증용 최소 스키마(제안)

| 필드 | 단위 / 정의 | 어떤 자산이 지원하는가 |
|---|---|---|
| source_id, dataset_version, file_sha | 출처, 버전, 파일 해시 | 모든 자산의 수집 원장 |
| group_id | 실제 독립 배치/lot/제품 전환 세션/실험 파일 | ST-AWFD ID, CNC session, ME-AD cycle file, PHM run |
| occurrence_id, type_id | 개별 발생 및 같은 의미의 유형 | CBF 생성 라벨, CNC 방향성 있는 전환 유형, 로봇 task |
| start, end | 반개구간 [start,end); 초 또는 샘플 | CBF 생성 정답, CNC 단계 라벨, ME-AD 개별 cycle |
| known_at | 정보가 운영 시점에 처음 사용 가능해진 시각 | TAKT에서 새로 계측해야 함 |
| physical_time, time_unit | 초/샘플 또는 정규화 진행도; 절대 혼용 금지 | CNC 1초, ME-AD 약 280 Hz, ST-AWFD 상대 진행도 |
| transform_kind, parameter, transform_parent | 이동·시간 척도·진폭 변환과 원본 ID | CBF 생성 시 명시; 실제 산업 자료는 대개 not found |
| context_id | 레시피·운전 상태·제품·장비·설정 | CNC, 로봇 task, TAKT |
| fault_label, severity, onset | 유형 라벨과 별도의 물리 고장 라벨 | ME-AD 열화, PHM 손상 단계, ST-AWFD 이진 target |
| fold, eligibility, exclusion_reason | 학습·보정·시험, 평가 가능성 및 제외 사유 | 본 검증 규약에서 부여 |

자료 근거는 각 자산의 원출처를 참조한다: https://github.com/STMicroelectronics/ST-AWFD ; https://zenodo.org/records/20817531 ; https://zenodo.org/records/15735480 ; https://data.phmsociety.org/phm2023-conference-data-challenge/ ; https://www.math.ucdavis.edu/~saito/contrib/ .

판정 단위는 (공정/설비, 운전 상태, 레시피, 관측 구간)이다. 반복 유형은 같은 물리적·운영상 의미가 있고 승인된 변환만 적용했을 때 기존 궤적으로 설명되는 발생들의 집합이다. 신규 유형은 기존 라이브러리로 설명되지 않지만 반드시 고장은 아닌 발생이다. 이상은 기존 유형과 파형이 유사해도 물리 조건을 위반할 수 있다. 보류는 당시 증거가 부족한 판정이다. 이 구별은 본 연구의 운영 정의이며 공개 자산의 target이 이 네 상태를 이미 라벨링했다는 의미가 아니다.

시각 t에 사용 가능한 정보는 다음으로 제한한다.

$$
I_t=\{(x_i,t_i,s_i,p_i,u_i): t_i\le t,\ \mathrm{known\_at}_i\le t\}\cup L_{<t}.
$$

여기서 x_i는 센서 벡터(센서 원단위 또는 출처가 정의한 무차원 값), t_i는 물리 시각, s_i는 당시 운전 상태, p_i는 당시 실제로 알려진 단계, u_i는 당시 관측 가능한 설정, L은 앞서 확정한 기준 라이브러리이다. 완료 구간과 진행 중 구간을 따로 시험한다. 종료시각을 이용한 상대 진행도, 사후 품질, 고장 주입 정답, 참값 단계 경계를 진행 중 운영 모델에 공급하지 않는다. 예컨대 ST-AWFD의 정규화된 완료 단계 시간은 실제 진행 중 시점의 미래 정보 문제를 검증하지 못한다(https://github.com/STMicroelectronics/ST-AWFD). CNC의 단계 라벨 역시 평가 정답과 당시 관측 가능 입력으로 분리한다(https://www.nature.com/articles/s41597-025-05294-0).

## 2. 실제 제조 및 기계 자료 — 신규 조사

### 2.1 ST-AWFD: 반도체 직접 자료이나 시간 단위 손실이 핵심 한계

원논문: Furnari, G.; Vattiato, F.; Allegra, D.; Milotta, F. L. M.; Orofino, A.; Rizzo, R.; De Palo, R. A.; Stanco, F. (2021), Sensors 21(16), 5465. https://doi.org/10.3390/s21165465 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8398345/ .

배포처: https://github.com/STMicroelectronics/ST-AWFD ; https://github.com/STMicroelectronics/ST-AWFD/tree/main/Datasets .

다운로드: Datasets 디렉터리의 D1.zip 및 D2.zip을 개별로 내려받아 해제한다. 배포 README의 변수 정의와 split을 함께 보존한다. 원본 재배포 대신 각 사용자가 허가 범위 안에서 직접 다운로드하도록 한다.

| 항목 | D1 | D2 |
|---|---:|---:|
| README 기준 고유 MaterialID 수 | 5,105 | 1,157 |
| 시계열 행 수 | 602,108 | 126,795 |
| CSV 열 수 | 20 | 25 |
| 센서 특성 수 | 15 | 20 |
| 단계 유형 | 7개(필수 5, 선택 2) | 필수 2개 |

출처: https://github.com/STMicroelectronics/ST-AWFD . 파일 압축 크기 및 SHA256은 이번 조사에서 not found.

중요한 세부사항:

- README의 StepID는 공정 단계, target은 정상/이상 이진 라벨, is_test는 제공자가 나눈 시험 집합 표시다. D1 필수 단계 ID는 2, 4, 5, 6, 7이며 선택 단계는 -1, -2다. 출처: https://github.com/STMicroelectronics/ST-AWFD .
- duration_ms라는 열 이름을 물리적 밀리초라고 간주하면 안 된다. README에 따르면 단계별 시간을 정규화하여 필수 공정은 상대 진행도 0~1로 제공하고, 선택 단계는 이 범위 밖 값을 가질 수 있다. 센서 특성 역시 z-score 정규화되어 제공된다. 따라서 원래 Pa, A, °C 또는 실제 소요 초로 복원하는 근거는 not found. 출처: https://github.com/STMicroelectronics/ST-AWFD .
- 원논문에는 Wafer-ID 예시 MAT0001.02 및 lot당 25 wafers가 나타나는 반면, README는 MaterialID를 생산 lot 식별자로 설명한다. 본 보고서는 두 표의 숫자를 정확히 **고유 ID 수**라고 부른다. 독립 lot 수나 실제 wafer 수가 이와 동일하다는 추가 가정은 하지 않는다. 출처: https://doi.org/10.3390/s21165465 ; https://github.com/STMicroelectronics/ST-AWFD .
- 이용 조건: CC BY-NC-SA 4.0. https://github.com/STMicroelectronics/ST-AWFD/blob/main/LICENSE ; https://creativecommons.org/licenses/by-nc-sa/4.0/ . 출처 표시, 비상업적 이용, 적용 가능한 동일조건변경허락을 확인해야 한다. 상업적 공장 제품의 연구·학습·배포에 사용 가능한지 별도 권리 확인이 필요하다. 라이선스만 보고 학습된 모델에 동일 조건이 항상 적용된다고 단정하지 않는다.

**할 수 있는 검증:** 동일한 필수 단계 집합을 가진 정상 ID들의 상대 진행도 정렬, 선택 단계가 추가/누락된 경우의 분리 판단, 서로 다른 수의 샘플이 있는 시계열 분류, 제공 split을 보존한 정상/이상 판정. 제공 target이 유형 ID가 아닌 이진 이상 라벨이므로 모든 정상 ID가 같은 운전 패턴이라는 가정은 검증이 필요하다.

**할 수 없는 검증:** 절대 지속시간 이상, 물리 진폭 이상, 고장 시작·종료와 원인/레버, 실제 레시피 변경과 단계 변동의 의미, 의도적으로 이동시킨 실제 사이클의 변환 파라미터 정답, 실제 온라인 지연. 정규화 fitting이 훈련만을 사용했는지, 동일 lot의 행이 split을 공유하는지, 식별자가 어느 수준에서 독립인지에 대한 독립 감사 결과도 not found.

**제안된 시험:** is_test는 봉인하고, 나머지 훈련 ID를 group 단위로 다시 train/calibration으로 나눈다. 원본 행들을 독립 표본으로 섞지 않는다. 사전에 정의한 단계 구조가 같은 target=0 ID에 한하여 조건부 반복 비교를 한다. 기존 정상 ID에서 합성 이동 사본을 만드는 시험은 알고리즘 스트레스 테스트로만 보고한다. 실제 신규 운전 유형의 ground truth는 이 자료에서 not found이므로 정상/이상 결과를 novelty 정확도로 바꿔 부르지 않는다. 원출처: https://github.com/STMicroelectronics/ST-AWFD .

### 2.2 ME-AD: 실제 속도 변화와 점진 열화의 분리 시험

Giacomuzzo, G.; Dalla Libera, A.; Arimizu, D.; Hachiya, Y.; Tsuruta, S.; Wakimoto, K.; Kuriyama, T.; Romeres, D. (2026 온라인 DOI, 2027년 배정 권호), Robotics and Computer-Integrated Manufacturing 104, 103453. https://doi.org/10.1016/j.rcim.2026.103453 ; https://www.sciencedirect.com/science/article/pii/S0736584526002735 . 현재 조사일에 2027년 권호가 이미 발행되었다고 간주하지 않는다.

공개 데이터: https://zenodo.org/records/20817531 ; https://doi.org/10.5281/zenodo.20817531 ; 연구기관 배포 안내 https://shadow.merl.com/research/downloads/ME-AD .

| 확인 항목 | 값 / 조건 |
|---|---|
| 규모 | 약 17,000 cycles; 3개 동작 계열에 속하는 7개 task |
| 샘플링 | 약 280 Hz, 즉 평균 약 3.57 ms/sample (주기 계산값; 실제 timestamp 확인 필요) |
| 센서 | 6축 위치 rad, 속도 rad/s, 가속도 rad/s², 토크 N·m, 총 24개 관측 채널 |
| 제공 형식 | cycle별 CSV, 원본 및 정제·필터링 pickle, 데이터 처리 스크립트 |
| 조건 | 훈련/정상/고장 실행 자료; 궤적과 실행 속도 변화 포함 |
| 열화 | 3번 관절의 그리스를 제거하여 실제 마모가 진행된 조건 |
| 배포 크기 | Zenodo v1, ZIP 10.8 GB (파일 목록 표시); MD5 c74dedb954931034d1870db8cd13e33b |
| 자료 라이선스 | CC BY-SA 4.0 |

출처: https://zenodo.org/records/20817531 ; https://www.sciencedirect.com/science/article/pii/S0736584526002735 ; https://creativecommons.org/licenses/by-sa/4.0/ .

다운로드는 Zenodo 파일 항목에서 ZIP을 받은 뒤 checksum을 확인한다. 파일 설명에 나오는 근사 용량보다 실제 배포 목록의 파일 크기를 우선한다. 보존된 원본과 처리된 파일을 서로 다른 증거 등급으로 관리한다. 데이터 라이선스와 달리 개별 스크립트의 별도 코드 라이선스는 not found.

**할 수 있는 검증:** task 조건이 같은 반복, 다른 실행 속도에서의 운동 궤적, task 변경과 장기 마모, 위치와 토크 등의 채널별 특징 유지. 실제 물리 신호와 원단위를 보존할 수 있는 점이 ST-AWFD와 상보적이다.

**알려진 제한:** 동일한 관절의 점진 열화 과정은 시간 순서와 고장 진행이 교란될 수 있다. 여러 파일의 cycle 수를 독립 로봇 수로 세면 안 된다. 정확한 속도 수치별 파일 매핑, 독립 기체 수, 마모 onset의 단일 기준, 단계별 경계 라벨, 특정 cycle을 의도적으로 변환한 원본-사본 대응 및 참 time-warp 함수는 이번 조사에서 not found. 논문 전체의 해당 수치 표를 확인하지 못했으므로 성능 수치를 만들어 쓰지 않는다.

**제안된 시험:** 한 task의 초기 정상 cycle만 기준 및 보정에 쓰고, 같은 task의 다른 실제 실행 속도를 별도 보정/시험 그룹으로 봉인한다. 알려진 속도 조건이 데이터에 존재함을 먼저 검사한다. 다른 task는 신규 패턴 후보, 동일 task의 마모 cycle은 물리 이상 후보로 평가한다. 위치만 맞춘 결과와 위치+속도+토크를 함께 보는 결과를 분리하고, 시간순으로 마지막 건강 구간 및 고장 진행 구간을 평가한다. 파일 간 원본 재사용 또는 정제본과 원본의 중복을 금지한다. 실제 시험 가능한 task 코드 및 정확 속도 범위는 다운로드 이후 확인할 항목이다. 근거: https://zenodo.org/records/20817531 .

### 2.3 voraus-AD: 공개 알고리즘 재현 및 샘플링 비용 비교

Brockmann, M.; Rudolph, M.; Rosenhahn, B.; Wandt, B. (2023 온라인, 2024 권호), IEEE Transactions on Robotics 40, 438–451, The voraus-AD Dataset for Anomaly Detection in Robot Applications. https://doi.org/10.1109/TRO.2023.3332224 ; https://arxiv.org/abs/2311.04765 ; https://research.uni-hannover.de/en/publications/the-voraus-ad-dataset-for-anomaly-detection-in-robot-applications/ .

다운로드 및 재현: https://github.com/vorausrobotik/voraus-ad-dataset . README의 데이터 링크를 따르고 Python 3.9, requirements 및 train.py, DATASET_PATH, tox 절차를 확인한다. 설치 및 실행은 이번 조사에서는 하지 않았다.

| 제공 해상도 | 데이터 저장 용량 | README 메모리 요구량 |
|---|---:|---:|
| 100 Hz (10 ms/sample) | 약 1.1 GB | 약 2.5 GB |
| 500 Hz (2 ms/sample) | 약 5.3 GB | 약 12.5 GB |

출처: https://github.com/vorausrobotik/voraus-ad-dataset . 코드 MIT, 데이터 CC BY-NC-SA 4.0으로 구별되어 제공된다. 라이선스 조건: https://creativecommons.org/licenses/by-nc-sa/4.0/ .

저자는 로봇 pick-and-place 동작 이상 탐지 과제를 제공한다. README의 AUROC 0.9 초과 기대치는 실행 확인용 기준이지 모든 로봇에 대한 보장 성능이 아니다. 논문의 요약은 비교 기준 대비 AUROC 6.2% 향상을 보고하지만, 이를 AMS false split 개선율 또는 6.2 percentage points로 환산하지 않는다. 출처: https://arxiv.org/abs/2311.04765 ; https://github.com/vorausrobotik/voraus-ad-dataset . 정확한 cycle 개수와 속도별 라벨 분포, 독립 시간 변환 정답, 특정 false split/missed novelty 분모는 not found.

**검증 가치:** 정보 구간 추정이 100 Hz와 500 Hz에서 어떻게 달라지는지, 동일 원본에서 해상도를 줄였을 때 고장 검출과 계산 시간이 어떻게 바뀌는지, 오픈소스 이상 탐지 baseline과 비교할 수 있다. 단, 두 해상도의 동일 원본 여부를 파일 ID로 확인하고 해상도 사본을 서로 다른 fold에 넣지 않는다. 물리 이상 탐지 AUROC는 반복 유형 판정과 다른 과제다. 비상업 라이선스 때문에 상업 제품에 직접 포함할 자산은 아니다. 근거: https://github.com/vorausrobotik/voraus-ad-dataset .

### 2.4 CNC 5축 가공: 반복되는 전환과 신규 전환을 평가하기 좋은 제조 자료

Martinez, A.; Schmitt, R. H.; Schiffler, A.; Engelmann, B. (2025), Scientific Data 12, 1067, Production data set for five-axis CNC milling with multiple changeovers. 저자 표기 및 세부 서지: https://doi.org/10.1038/s41597-025-05294-0 ; https://www.nature.com/articles/s41597-025-05294-0 .

데이터 최신 수정 기록: https://zenodo.org/records/15735480 (v1.0.1). 앞선 버전: https://zenodo.org/records/14094887 . 부속 데이터·코드: https://github.com/ElMoe/Production-Data-Set-for-Five-Axis-CNC-Milling-with-Multiple-Changeovers .

| 항목 | 확인 값 |
|---|---|
| 가공 환경 | Spinner U5-620, Siemens 840D-SL, 실험실, 2024년 3월 3일간 |
| 제품 | A, B, C 세 종류 |
| 반복 | 방향성 있는 6종 전환을 각 5회, 총 30회 전환; 5개 완전 반복 matrix |
| 데이터 | 52,026행, 170개 feature, 10개 label set |
| 주기 | 1 s/sample (1 Hz) |
| 단계 | 최대 73개 하위 단계로 라벨링 |
| 다운로드 | v1.0.1 CSV 78.7 MB, MD5 5a758c263562595416007d554ea824da |
| 권리 | 데이터 및 부속 자료 CC BY 4.0 (원논문·배포처 참조) |

출처: https://www.nature.com/articles/s41597-025-05294-0 ; https://zenodo.org/records/15735480 ; https://github.com/ElMoe/Production-Data-Set-for-Five-Axis-CNC-Milling-with-Multiple-Changeovers ; https://creativecommons.org/licenses/by/4.0/ .

이 자료의 강점은 단일 공정의 정상/비정상 이진 라벨이 아니라, A→B와 B→A를 포함한 방향성 있는 작업 유형 및 반복 수행과 단계 라벨을 갖는다는 점이다. 제공 순서 B,C,B,A,C,A(직전 제품 A로부터)로 여섯 전환을 구성한다. G-code, 공구 정보, feature 설명, 중단 및 라벨 설명과 notebook도 부속 저장소에 있다. 출처: https://www.nature.com/articles/s41597-025-05294-0 ; https://github.com/ElMoe/Production-Data-Set-for-Five-Axis-CNC-Milling-with-Multiple-Changeovers .

**실제 확인된 결함 및 주의:** 배포 v1.0.1에 smoothed_DC_voltage_Drive4 열이 실제로 Tool_number_Magazine_Place_49라는 정정이 명시되어 있다. 해당 이름을 전압 센서로 사용하면 의미가 잘못된다. 출처: https://zenodo.org/records/15735480 . 원논문은 최초 matrix에서 대체로 더 긴 전환과 학습 효과를 설명하며 B→C, A→C의 긴 중단 및 C→B, B→A의 수행시간 변화도 설명한다. 중단 라벨 Label_06/07을 제공한다. 지속시간 모델에서 최초 matrix(경우에 따라 두 번째도)를 제외하는 고려가 논의되어 있다. 출처: https://www.nature.com/articles/s41597-025-05294-0 .

우리 시험에서는 이런 어려운 사례를 전부 삭제하는 대신 독립 스트레스 그룹에 남긴다. 1초 이하의 매우 짧은 동작은 원시 샘플에서 구별 가능한지 검증해야 한다. 장비별로 의도적으로 지정한 시간 왜곡의 정확한 변환 파라미터, 독립 다수 공장 재현 결과는 not found. 실제 반도체 허용 지속시간으로 전이할 수 없다.

**권장 홀드아웃(제안):** matrix 2~3(전환 12회) 학습, matrix 4(6회) 보정, matrix 5(6회) 최종 시험. 별도의 matrix 1(6회)은 학습 효과가 있는 과거 데이터 스트레스 시험으로 취급한다. 이는 실제 온라인 순서의 미래 시험과 혼합하지 않고 별도 표로 보고한다. 신규 유형 시험은 사전에 선택한 한 방향의 전환(예: A→C)을 모든 학습/보정 matrix에서 제거한 독립 팔에서 실시한다. 해당 방향을 test에서 새 유형으로 보되, 모델이 당시 알 수 있는 제품/프로그램 ID를 이용한 경우와 센서만 이용한 경우를 분리한다. 단계 정답을 알고 평가한 결과와 단계 검출부터 시작한 결과 역시 별개다. 홀드아웃이 매우 작으므로 비율뿐 아니라 사건 ID와 원 개수를 모두 보고한다. 자료의 실제 제공 반복 수에 기반한 제안이다: https://www.nature.com/articles/s41597-025-05294-0 .

## 3. 실제 시간 기준이 제공되는 공개 경진대회 및 벤치마크

### 3.1 PHM Society 2023 Data Challenge: 의도된 속도 변화, 회전 위상 참조

공식 자료 및 규칙: https://data.phmsociety.org/phm2023-conference-data-challenge/ . 주최측이 참조한 관련 연구: Li, X.; Li, J.; Zhao, C.; Qu, Y.; He, D. (2020), Mechanical Systems and Signal Processing 142, 106740. https://doi.org/10.1016/j.ymssp.2020.106740 . 아래 수치는 경진대회 페이지에 근거한다.

2023년 8월 25일 종료된 대회로, 공식 페이지의 train/test/validation 자료 링크 및 규칙을 사용할 수 있다. 제출 마감이 지난 상태이며 현재 로그인 없이 공식 평가 서버에 재제출 가능한지는 not found. 자료를 공개 다운로드할 수 있다는 사실과 상업 재사용 라이선스는 동일하지 않다. 별도의 명시적인 데이터 라이선스와 압축 크기 및 SHA256은 not found.

| 조건 | 확인 값 |
|---|---|
| training | 2,016개 파일, 78 운전 조건에 걸친 7 health levels |
| 반복 수 | 실제 조건-건강 수준 조합당 평균 3.69회, 명목상 조합당 5회 |
| train 운전 수준 | 15개 입력 회전속도 및 6개 토크 수준; 모든 조합이 있는 것은 아님 |
| test/validation 수준 | 18개 속도 및 6개 토크 수준 |
| 건강 단계 | 전체 0~10, 훈련에는 5, 7, 9, 10이 없음 |
| 센서 | 3축 진동 및 동기화된 tachometer |
| 샘플링 | 20,480 Hz, 약 48.83 μs/sample |
| 길이 | 입력 100~200 rpm: 12 s, 300~1,000 rpm: 6 s, ≥1,200 rpm: 3 s |
| 파일명 예시 | V100_200N_2.txt: 입력 rpm, 출력 토크 N·m, 반복 번호 |
| tachometer | 출력 축 회전당 1 pulse, 출력 속도는 입력의 5/9 |

출처: https://data.phmsociety.org/phm2023-conference-data-challenge/ . 예를 들어 입력 2,100 rpm에서 이론 출력 주파수는 2,100×(5/9)/60 = 19.444… Hz이며 공식 예시의 실측은 약 19.46 Hz다. 물리적 위상을 기준으로 하는 검증에 유용하다. 다만 입력 rpm을 tach의 출력 rpm으로 간주하면 주기를 틀리게 계산한다.

연속된 tach pulse 시각을 t_k, t_{k+1}(초)라 하면, 시험용 선형 회전 진행도를

$$
u(t)=\frac{t-t_k}{t_{k+1}-t_k},\qquad
\theta(t)=2\pi u(t),\qquad
T_k=t_{k+1}-t_k
$$

로 정의할 수 있다. u는 무차원, θ는 rad, T_k는 초/회전이다. 주기 안의 각속도가 일정하지 않으면 선형 보간은 근사에 그치며, tach 누락 및 이중 pulse는 별도 품질 상태로 표시해야 한다. 식은 tach pulse 제공 조건에서 본 보고서가 도출한 비교용 정의다. 장치의 회전 조건: https://data.phmsociety.org/phm2023-conference-data-challenge/ .

**무엇을 검증하는가:** 같은 건강 상태에서 물리적으로 서로 다른 속도를 준 반복 회전의 위상 정렬, 다른 부하와 다른 건강 단계 구별, 알려진 tach 위상으로 정렬 결과 검사. 이 자료의 회전은 사람이 붙인 개별 motif 라벨이 아니라 tach로 관측한 회전 경계이며 전체 time-warp 참함수는 not found. 실제 반도체 배치 단계 정답은 아니다.

**경진대회와 AMS의 차이:** 공식 규칙은 건강 수준 예측 확률의 합을 1 이하로 제한하고 정확 예측에 1, 인접 오차에 0, 더 멀리 틀린 수준에 음의 점수를 주며 최저 -4까지 사용하고, 두 신뢰 가중치(0.2 또는 1)를 둔다. 규칙 예시에서 점수는 다음과 같이 표현할 수 있다.

$$
S=c\sum_l p_l s(|l-y|).
$$

c는 신뢰 가중치, p_l은 수준 l에 부여한 확률, y는 참 건강 수준, s는 대회 오차별 점수다. 이는 공식 예시를 수식화한 것이며 AMS의 신규 패턴 점수가 아니다. 각 오차에 대한 s의 상세표와 최종 정규화는 공식 규칙을 따른다: https://data.phmsociety.org/phm2023-conference-data-challenge/ .

**홀드아웃 제안:** 공식 training의 공개 건강 라벨만 사용한 독립 비교를 먼저 시행한다. 공개 학습 파일 목록을 검사하여 한 속도 조건 전체를 홀드아웃하고, 동일 파일의 회전을 train/test에 나누지 않는다. 같은 조건 안에서 전체 실험 파일을 그룹으로 나눈다. 속도와 부하를 동시에 바꾼 사례를 별도 스트레스 팔로 유지한다. 대회 hidden test/validation의 참 건강 값이 오프라인 공개되어 있는지 not found이므로 공개 라벨 없는 결과에 정확도를 계산하지 않는다. 장비 마모의 진폭 특성을 모두 정규화하면 고장을 놓칠 수 있다는 것은 이 과제에서 검증할 가설이며, 본 보고서에서 실측하지 않았다.

### 3.2 PHM 2016 CMP: 직접 반도체이지만 F101 직접 benchmark는 아님

공식 페이지: https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; 공개 자료 목록 https://data.phmsociety.org/phm-society-data-repository/ . 2016 PHM Data Challenge, chairs Propes/Rosca. 웨이퍼 CMP 공정 조건과 열화 과정에서 평균 material removal rate를 예측하는 과제다.

원본 파일 직접 접근 성공, 명시적 라이선스, 파일 크기, 반복 시작/종료 라벨, 의도적 시간 이동 라벨 및 신규 운전 유형 정답은 이번 조사에서 not found. 따라서 반도체라는 이유만으로 F101의 직접 재현 자료로 채택하지 않는다. 향후 물리 결과(제거율)가 정렬로 사라지는지를 시험할 수 있는지 별도 접근 확인이 필요하다. 원출처는 위 경진대회 페이지다.

## 4. 의도적 시간 교란 및 경계 라벨을 가진 공개 합성 자산

### 4.1 Cylinder–Bell–Funnel (CBF): 정확한 생성식으로 재현 가능한 핵심 자산

Saito, N. (1994), Yale University 박사학위 연구; Saito, N. & Coifman, R. R. (1995), Local discriminant bases and their applications, Journal of Mathematical Imaging and Vision 5, 337–358. https://doi.org/10.1007/BF01250288 ; 저자 원문 소개 https://www.math.ucdavis.edu/~saito/publications/ldb_jmiv.html ; 저자 공개 생성식 https://www.math.ucdavis.edu/~saito/contrib/ .

UCR/TSML 아카이브의 CBF: https://www.timeseriesclassification.com/description.php?Dataset=CBF .

**확립된 생성식:** 길이 128의 단변량 시계열에서 시작점 a는 정수 [16,32]의 균등 분포, 지속시간 d=b-a는 정수 [32,96]의 균등 분포, η와 ε(t)는 표준 정규분포의 진폭 및 표본 잡음이다. 지시 함수 χ_[a,b](t)는 a≤t≤b이면 1, 아니면 0이다. 저자 생성식은 다음 세 종류다.

$$
\begin{aligned}
C(t)&=(6+\eta)\chi_{[a,b]}(t)+\epsilon(t),\\
B(t)&=(6+\eta)\chi_{[a,b]}(t)\frac{t-a}{b-a}+\epsilon(t),\\
F(t)&=(6+\eta)\chi_{[a,b]}(t)\frac{b-t}{b-a}+\epsilon(t).
\end{aligned}
$$

t, a, b, d는 샘플 인덱스 또는 샘플 차이이며 신호는 무차원 합성 단위다. d=32~96이면 포함되는 격자 점은 d+1개라는 점에 주의한다. 저자 원출처: https://www.math.ucdavis.edu/~saito/contrib/ .

원래 저자 연구의 10개 시뮬레이션 평균 폐집합 분류 오류는 raw LDA 12.31%, raw classification tree 11.28%, top 10 local discriminant basis의 tree 5.54%, LDA 8.37%로 보고된다. 저자 설명의 실험은 클래스당 학습 100개, 시험 1,000개 설정이다. 출처: https://www.math.ucdavis.edu/~saito/contrib/ . 이것은 알려진 3개 클래스 사이의 분류 오류이지, 우리 신규 유형을 거절하는 시험이 아니다.

아카이브 버전은 train 30개, test 900개, 길이 128, 3개 클래스다. 원저자의 실험 생성 규모와 아카이브 split은 동일하지 않다. https://www.timeseriesclassification.com/description.php?Dataset=CBF . 아카이브를 다운로드하여 closed-set 비교할 수 있으나 각 행의 a,b 정답 또는 명시적 원시 파일 재배포 라이선스는 not found. 저자 공개 수학식에 기초해 독립 구현을 만들면 정확한 변환 정답을 생성 시점에 저장할 수 있다. §6은 이 독립 구현으로 실제 실험했다. 저자의 소스 코드를 복사하거나 아카이브 원시 데이터를 재배포하지 않는다.

**가능:** 같은 유형의 시작·길이·진폭 차이를 의도적으로 생성하며, 모양이 유사한 bell/funnel/cylinder 중 하나를 신규 유형으로 봉인할 수 있다. 변환의 참값과 당시 운영 입력을 분리하기 쉬우므로 단위 테스트에 적합하다.

**불가능:** 다변량 물리적 센서 결합, 실제 레시피 단계, 마모와 인과 레버, 실제 초 및 센서 단위, 불규칙 샘플링. 길이 변화 범위를 반도체 공정의 허용치로 사용하지 않는다. 합성 분포 밖에 있는 실제 장비의 감도는 not found.

### 4.2 Trace / TwoPatterns: 비슷한 부분 파형과 서로 다른 순서를 갖는 스트레스 사례

| 자산 | 규모, 제공 조건 | 이용 및 제한 |
|---|---|---|
| Trace | train 100, test 100, 길이 275, 4개 클래스, 단변량, D. Roverso가 제공한 원래 핵 계측 합성 데이터의 부분집합 | https://www.timeseriesclassification.com/description.php?Dataset=Trace ; 다운로드 제공. 원래 다변량 데이터 및 16개 클래스 중 선택된 자료이며 재표본화·정규화된 표현. 실제 물리 지속시간, 원단위, 의도적 이동별 정답, 명시 라이선스 not found |
| TwoPatterns | train 1,000, test 4,000, 길이 128, 4종(하강-하강, 상승-하강, 하강-상승, 상승-상승). 전체 각 1,306 / 1,248 / 1,245 / 1,201개 | https://www.timeseriesclassification.com/description.php?Dataset=TwoPatterns ; 다운로드 제공. 원천 연구 관련: Geurts, P. (2001), PKDD, https://orbi.uliege.be/handle/2268/25743 . 독립 위치·길이 참값 및 명시 라이선스 not found |

두 자료의 중요성은 비슷한 파형의 존재만으로 같은 패턴이라고 할 수 없다는 스트레스 시험을 설계하는 데 있다. 특히 TwoPatterns의 앞뒤 순서를 지키지 않는 비교 알고리즘을 반증하는 후보로 사용할 수 있다. 그러나 이러한 분류 자료를 온라인 구간 발견 정답으로 간주해서는 안 된다. 실제 장비의 오류율 또는 해당 자료에 대한 본 보고서의 실행 결과는 not found. 원출처: 각 아카이브 페이지.

### 4.3 Synthetic Control Chart Time Series: 진폭·추세·주기 이상 보조 시험

Alcock, R. J. & Manolopoulos, Y. (1999), 7th Hellenic Conference on Informatics, 관련 자료 UCI Synthetic Control Chart Time Series. https://doi.org/10.24432/C59G75 ; https://archive.ics.uci.edu/dataset/139/synthetic%2Bcontrol%2Bchart%2Btime%2Bseries .

자료 600개, 각각 60개 샘플. normal, cyclic, increasing trend, decreasing trend, upward shift, downward shift 6종, 각 100개. 데이터 파일 약 281.6 KB, 제공 ZIP 약 348.1 KB(배포 표시). CC BY 4.0: https://archive-beta.ics.uci.edu/dataset/139/synthetic%2Bcontrol%2Bchart%2Btime%2Bseries ; https://creativecommons.org/licenses/by/4.0/ .

행 순서로 클래스가 정의되는 원본 파일은 셔플 전에 라벨을 부여해야 한다. 주기, 추세, level shift에 대한 보조 판정에 유용하나 발생 구간 경계와 변환별 정확한 시간 이동 정답, 센서 물리 단위는 not found. 이번 조사 중 원시 파일 링크 및 ZIP 다운로드가 성공하지 않아 실제 실행하지 않았다. 원본에 대한 실험 수치 not found.

### 4.4 기존 보고서의 자산과 신규 자산의 관계

기존 보고서에서 이미 다룬 TSMD의 인위적 길이 변화·위치 이동 생성기, LoCoMotif 재현 자료, 실제 PLC 단계 로그, Eigenvector LAM 식각 자료는 중복 조사하지 않았다. 각각 https://github.com/grrvlr/TSMD ; https://github.com/ML-KULeuven/locomotif ; https://data.mendeley.com/datasets/ypzswhhzh9/2 ; https://eigenvector.com/resources/data-sets/ 참조. 이 보고서는 특히 CBF의 명시적 수학 생성식, ST-AWFD의 정규화로 소실된 물리 단위, CNC의 전환 방향과 학습 효과, ME-AD/PHM의 실제 속도 조건을 보완한다.

실제 반도체 동일 레시피 cycle을 의도적으로 시간 이동·속도 변화시키고, 원 센서 물리 단위 및 실제 초, 정확한 원본-변환 대응, 실제 단계 경계, 반복 유형 및 고장 진실값을 모두 제공하는 공개 원시 자료는 **not found**. 공개 생성식과 실제 공정 자료를 서로 다른 검증 층으로 사용해야 하는 이유다.

## 5. 공개 구현 및 벤치마크 패키지

### 5.1 방법의 수학적 정의와 구현 간 비교 규약

기존 보고서의 일반 이론을 반복하는 대신, 공개 자산에 실제로 적용할 최소 정의 및 수치의 호환성 문제를 정리한다.

**고정 길이 기준 및 위상 탐색.** 길이 L>1의 두 신호에 대해

$$
z_i(x)=\frac{x_i-\bar{x}}{s_x},\quad s_x^2=L^{-1}\sum_{i=1}^{L}(x_i-\bar{x})^2,\qquad
D(x,y)=L^{-1}\sum_{i=1}^{L}(z_i(x)-z_i(y))^2
=2-\frac{2}{L}\sum_{i=1}^{L}z_i(x)z_i(y).
$$

D는 무차원 제곱 오차이다. 두 표준편차가 양수일 때 마지막 등식이 성립한다. 상수 구간은 별도 처리해야 한다. 전체 z 정규화는 양의 진폭 변환 x'=ax+b(a>0)에 불변이다. 즉 모양 동일성과 진폭 정상성은 별개다. 이 식의 정규화 교차상관 관련 표준 참조: Paparrizos & Gravano (2015), ACM SIGMOD, k-Shape, https://doi.org/10.1145/2723372.2737793 . 본 보고서의 템플릿 뱅크 점수는 k-Shape 군집 자체를 구현한 것이 아니다.

시간 위치와 전체 지속시간만 바뀔 때, 템플릿 y_k(u), u∈[0,1]에 대하여

$$
y_{k,a,d}(t)=\mathbf{1}_{a\le t\le a+d}\,y_k((t-a)/d),\qquad
S(x)=\min_{k,a,d}D(x,y_{k,a,d}).
$$

a는 시작 샘플, d는 샘플 차이, k는 유형 ID, S는 무차원이다. 물리 Δt가 있다면 이동은 (a-a_ref)Δt 초, 지속시간은 dΔt 초다. 위치와 길이가 변한 CBF 형태를 직접 시험하기 위한 제안식이다. 구간 외부 배경을 0으로 두는 가정은 실제 공정과 다를 수 있다. 근거 생성식: https://www.math.ucdavis.edu/~saito/contrib/ .

**국소 속도 변화:** DTW의 표준 동적 계획은 예를 들어

$$
c_{ij}=\sum_{h=1}^{H}w_h(z_{ih}(x)-z_{jh}(y))^2,\quad
F_{ij}=c_{ij}+\min(F_{i-1,j},F_{i,j-1},F_{i-1,j-1}).
$$

H는 센서 수, w_h≥0, Σw_h=1은 무차원 고정 가중치이다. F_00=0, 나머지 0행·0열은 ∞. 경로 제약 밖 셀도 ∞로 둔다. 경로는 양쪽 인덱스에 대해 단조이며 허용 스텝을 정의해야 한다. 예를 들어 정렬 후의 길이가 n,m일 때 제한 |(i-1)/(n-1)-(j-1)/(m-1)|≤β(단 n,m≥2)를 쓸 수 있다. β는 무차원 연구용 매개변수로 물리적 허용값 not found. 표준: Sakoe & Chiba (1978), IEEE TASSP 26(1), https://doi.org/10.1109/TASSP.1978.1163055 ; Giorgino (2009), Journal of Statistical Software 31(7), https://www.jstatsoft.org/article/view/v031i07 .

구현마다 누적 비용, 제곱근, 정규화 분모, 밴드의 의미, 시계열 배열 방향, open-begin/open-end 동작이 다르다. 따라서 같은 'DTW' 명칭을 사용하더라도 기준 임계값을 공유하지 않는다. 원래 물리적 지속시간, sensor amplitude, 단계 순서는 별도로 보존한다. 구현 비교의 직접 출처는 아래 패키지 문서다.

### 5.2 aeon: 거리·데이터 로더 기준 구현

Middlehurst, M. et al. (2024), aeon: a Python toolkit for learning from time series, Journal of Machine Learning Research 25(289), 1–10. https://jmlr.org/papers/v25/23-1444.html .

코드: https://github.com/aeon-toolkit/aeon (BSD-3-Clause). 설치: pip install aeon. 버전은 프로젝트 재현 실험 시작 시 lockfile에 고정할 것. 설치 크기 및 이번 환경에서의 동작 시간은 not found.

- DTW API: https://www.aeon-toolkit.org/en/stable/api_reference/auto_generated/aeon.distances.dtw_distance.html . 단변량 (time,), 다변량 (channels,time) 배열을 받아 길이 차이를 처리하며 제곱 국소 거리의 누적 비용을 사용한다. window는 상대 폭을 뜻하고 문서의 10-point, 0.1 예는 ±1 index 제약을 설명한다. 구현의 정확한 제약 셀 집합을 단위 테스트로 고정한다.
- 공개 분류 자료 다운로드: https://www.aeon-toolkit.org/en/stable/api_reference/auto_generated/aeon.datasets.load_classification.html . 아카이브 split을 유지할 수 있다. 로더 코드 라이선스가 모든 개별 데이터의 이용조건을 대신하는 것은 아니다.
- **할 수 있는 검증:** 동일 reference와 정해진 window에 대한 Python 기준 거리, 길이 다른 신호, 데이터 로딩 재현.
- **하지 못하는 검증:** 운영 단계 의미, 신규 패턴의 물리 정의, 시간 단위 복원, 공정별 합격 임계값, 원인 및 레버 성능. 실제 AMS와의 속도 비교, 설치된 버전의 버그 및 결과 재현 여부는 not found.

### 5.3 DTAIDistance: 부분 시계열 정렬과 C 구현 비교

코드·문서: https://github.com/wannesm/dtaidistance ; https://dtaidistance.readthedocs.io/en/latest/modules/dtw.html ; https://dtaidistance.readthedocs.io/en/latest/modules/subsequence/subsequencealignment.html . 저자 프로젝트 Wannes Meert et al.; 코드 Apache-2.0, https://www.apache.org/licenses/LICENSE-2.0 . 정확한 최신 wheel 크기 및 이번 조사에서 설치된 버전은 not found. 설치: pip install dtaidistance.

subsequence alignment는 짧은 query를 긴 시계열 내 위치 후보와 맞추는 인터페이스를 제공하며 SAMatch의 value, path, segment를 얻을 수 있다. value는 문서 정의상 query 길이로 정규화하는 지표다. linearly_scale 등 변환 설정 및 비대각 이동 penalty, C 사용 옵션을 확인할 수 있다. 다변량 배열은 (time,channels) 방식이므로 aeon과 방향이 다르다. 출처: https://dtaidistance.readthedocs.io/en/latest/modules/subsequence/subsequencealignment.html ; https://dtaidistance.readthedocs.io/en/latest/modules/dtw.html .

**검증 가치:** 경계 미지 시계열에서 부분 반복의 위치, 일치 구간, 정렬 경로를 점검하고 Python과 C 구현을 비교할 후보. 단, 부분 정렬의 value와 aeon의 누적 제곱 비용을 같은 숫자로 해석하지 않는다. psi 등 끝점 완화가 누락된 단계를 정상으로 맞추는 사례는 별도 반증 시험을 해야 한다. 이 문제는 패키지 결함이 확정되었다는 것이 아니라 사용 설정의 위험이다. 실제 온라인 prefix 동작, AMS 120초 예산에서 후보당 속도 및 결과 등가성은 not found.

**최소 교차 구현 시험(제안):** x=[0,1,0], y=[0,2,0]의 국소 제곱 비용을 손계산하고 동일 길이, diagonal-only, no-normalization 설정을 확인한 뒤, 길이 불일치, 빈 신호, 상수, NaN, 단계 제약 위반, 정확히 window 경계에 있는 경로를 추가한다. 배열 transpose 오류를 먼저 걸러낸다. 이 제안은 실제 두 패키지를 실행한 결과가 아니다.

### 5.4 TSSB: 구간 분할이 맞았는지 별도 검정

Ermshaus, A.; Schäfer, P.; Leser, U. (2023), ClaSP: parameter-free time series segmentation, Data Mining and Knowledge Discovery 37, 1262–1300. https://doi.org/10.1007/s10618-023-00923-x .

공개 패키지: https://github.com/ermshaua/time-series-segmentation-benchmark . BSD-3-Clause 코드. 설치 예: pip install git+https://github.com/ermshaua/time-series-segmentation-benchmark .

75개 시계열, 시계열당 1~9개 구간, 원천 UCR/UEA 분류 시계열을 클래스 기준으로 연결한 benchmark. 이름, 추정 window, change points, 시계열이 제공된다. 데이터 재표본화 및 사람이 정한 근사 window 정보가 포함되어 있다. 개별 원천 아카이브의 재배포 허용조건은 별도 확인해야 한다. 전체 다운로드 바이트 수 및 모든 원천 데이터 라이선스 목록은 not found. 근거: https://github.com/ermshaua/time-series-segmentation-benchmark ; https://doi.org/10.1007/s10618-023-00923-x .

**알려진 제한:** 인위적으로 연결한 지점은 실제 설비 상태 전이와 다르고, 표준 row가 반복 상태 ID의 완전한 진실값을 제공하는 것은 아니다. window 정답 정보를 미리 준 조건과 실제 AMS 정보 구간 추정 조건을 분리한다. TSSB 성능이 높아도 반복 패턴 재인식 성능을 대신하지 않는다.

### 5.5 TSB-SEG 및 tsseg: 분할/상태 추정의 최근 통합 비교

Chavelli, F.; Ermshaus, A.; Yang, R.; Schäfer, P.; Paparrizos, J.; Boniol, P. (2026), 저자 공개 TSB-SEG benchmark(저장소는 NeurIPS 2026으로 표기, 최종 출판본 확인: not found). https://github.com/fchavelli/TSB-SEG .

공식 저장소의 benchmark 구성: 8개 데이터셋, 592개 시계열, 26개 알고리즘(21개 core). 시계열 길이 240~56,251 샘플, 최대 10채널, change points 0~78, 상태 수 1~43. 구성에 PUMP 120, SKAB 34, TSSB 75개 시계열이 포함된다. 코드 AGPL-3.0, 결과 CC BY 4.0, 원천 데이터는 개별 라이선스. 데이터 준비 스크립트 python scripts/download_data.py 또는 make data를 제공한다. 출처: https://github.com/fchavelli/TSB-SEG .

중요한 재현 규약은 default / tuned / worst 설정과, 실제 상태 수를 주는 guided 설정 / 주지 않는 설정을 구분한다는 것이다. AMS는 운영 시 미래의 실제 상태 수를 모른다는 가정하에 unguided 또는 당시 정보만 사용한 조건을 1차 기준으로 삼는다. test에서 최적 매개변수를 고른 결과는 성능 상한 참고일 뿐 배포 성능이 아니다. 패키지 전체 바이트 수, 이번 조사 중 각 알고리즘 실제 재실행 수치, F101 공정에서의 상태 수 추정 오류는 not found.

관련 도구 tsseg: Chavelli et al. (2026), ECML-PKDD demo, https://doi.org/10.1007/978-3-032-37685-5_41 ; https://fchavelli.github.io/tsseg/ . AGPL-3.0 및 포함된 제3자 라이선스 확인이 필요하다. 상업 제품의 실행 서비스나 코드에 그대로 통합하는 것은 라이선스 검토 전 보류한다.

**평가 지표 연구:** Chavelli, Boniol & Thomazo (2025), NeurIPS 2025, 시계열 segmentation 평가 연구. https://proceedings.neurips.cc/paper_files/paper/2025/hash/09425891e393e64b0535194a81ba15b7-Abstract-Conference.html ; 평가 패키지 https://github.com/fchavelli/tsseg-eval/ . 구간 분할의 오류를 구별해서 평가하는 근거로 사용한다. 구체 지표의 수학적 정의는 원논문을 따르며 §7의 AMS false split 식과 동일하다고 주장하지 않는다. 패키지 코드 라이선스 및 버전별 설치 크기 not found.

## 6. 실제 실행한 독립 재현 시험 — CBF 생성식, 신규 유형 봉인

### 6.1 목적 및 사전 설정

기존 종설의 2단계 2채널 임의 펄스 시험을 반복하지 않고 Saito가 공개한 CBF 수학식을 기반으로 별도의 재현 시험을 구성했다. https://www.math.ucdavis.edu/~saito/contrib/ . 실제 UCR CBF 원본은 내려받아 평가하지 않았으며, 아래는 저자 생성식의 자체 구현과 신규 판정 실험이다. 따라서 수치는 문헌 보고값이 아니다.

알려진 유형은 cylinder(class 0)와 bell(class 1)만 둔다. funnel(class 2)은 학습과 보정에 한 번도 등장하지 않는 신규 유형으로 한다. 유형별 80개(총 160개) 학습, 유형별 60개(총 120개) 정상 보정, 정상/스트레스 조건마다 각 100개씩 3개 유형(총 600개) 최종 시험을 생성한다. 난수 생성기의 seed는 101이다. RNG 스트림에서 각 신호를 새로 생성하며 원본을 여러 fold로 복제하지 않는다. 실제 독립 lot을 표본으로 한 것이 아니라 독립 합성 신호다.

- 정상 범위: a=16~32, d=32~96. η, ε는 N(0,1).
- 스트레스 범위: a=1~15 또는 33~49; d=32~min(96,128-a). 파형이 잘리지 않도록 조건부 길이 상한을 둔다. 따라서 스트레스의 시작·길이 결합분포는 표준 CBF와 다르다.
- 비교 B0: 유형당 학습용 구간 경계를 사용해 65개 진행도 점으로 평균 template을 만들고, a=24,d=64의 한 고정 위치·길이로 128점 참조를 구성한다. 총 2개.
- 비교 B1: 동일 평균 template을 사용하되 a∈{1,5,9,…,49}∪{16,24,32}, d∈{32,36,…,96}, a+d≤128인 모든 조합을 탐색한다. 총 514개 template. DTW가 아니라 전역 이동 및 선형 지속시간 변화만 허용하는 탐색 baseline이다.
- 두 방법 모두 전체 128점 z 표준화 제곱 오차 D를 사용한다. 학습 구간 경계 a,b는 참조 평균에만 사용하고, 보정/시험 신호에서 a,b 정답은 모델 입력에 공급하지 않는다. 완료 128점 판정이다.
- 두 방법 각각 같은 120개 보정 신호의 nearest-template score의 오름차순 115번째 값을 임계값 q로 사용한다. 115=ceil((120+1)×0.95). S>q이면 거절, 아니면 최저 비용 유형으로 분류한다. 이는 예시용 보정 규칙이며 분포 밖에서 5% false split을 보장하지 않는다.

$$
S(x)=\min_{r\in\mathcal{B}}D(x,r),\quad
\widehat{k}(x)=
\begin{cases}
-1&S(x)>q,\\
\mathrm{type}(\arg\min_r D(x,r))&S(x)\le q.
\end{cases}
$$

-1은 거절(신규 후보 또는 보류), B는 template 집합이다. 신호와 점수는 무차원, a,d는 샘플이다.

### 6.2 실행 결과

실행 환경 NumPy 2.3.5. 보정 임계값 B0=1.5126701968116216, B1=0.4186946228278825. 다음 값은 실행한 각 100개 신호의 개수이다.

| 시험 조건 / 참 유형 | B0 거절 | B0 cylinder | B0 bell | B1 거절 | B1 cylinder | B1 bell |
|---|---:|---:|---:|---:|---:|---:|
| 정상 범위 cylinder (100) | 0 | 94 | 6 | 0 | 100 | 0 |
| 정상 범위 bell (100) | 10 | 41 | 49 | 6 | 0 | 94 |
| 정상 범위 신규 funnel (100) | 6 | 94 | 0 | 54 | 46 | 0 |
| 스트레스 cylinder (100) | 14 | 39 | 47 | 0 | 100 | 0 |
| 스트레스 bell (100) | 18 | 34 | 48 | 11 | 0 | 89 |
| 스트레스 신규 funnel (100) | 41 | 42 | 17 | 49 | 51 | 0 |

이 결과로부터 다음 수치를 계산했다. 분모는 서로 다르므로 같은 오류율처럼 합치지 않는다.

| 오류 유형 | 정상 범위 B0 → B1 | 스트레스 B0 → B1 | 전체 B0 → B1 |
|---|---|---|---|
| false split: 알려진 반복을 거절 | 10/200 → 6/200 | 32/200 → 11/200 | 42/400 → 17/400 |
| 알려진 반복을 다른 기존 유형으로 오인 | 47/200 → 0/200 | 81/200 → 0/200 | 128/400 → 0/400 |
| missed repeat: 거절 또는 잘못된 기존 유형 | 57/200 → 6/200 | 113/200 → 11/200 | 170/400 → 17/400 |
| missed new pattern: 신규를 알려진 유형으로 수용 | 94/100 → 46/100 | 59/100 → 51/100 | 153/200 → 97/200 |

B1은 스트레스 반복에서 B0보다 false split과 다른 유형 오인을 줄였지만, 신규 funnel의 거의 절반(97/200)을 기존 유형으로 수용했다. 특히 스트레스군에서 신규 유형 누락 51/100은 매우 크다. 이 자료에서는 시간이동 허용이 반복 재인식에 기여했지만, 그것만으로 신규 패턴 판정을 자동 승인할 수 없다는 결과다. 실공정에서는 유형 의미, 단계 순서, 물리 진폭/지속시간 조건 및 독립 신규 유형 검정이 필요하다. B1이 모든 상황에서 B0보다 낫거나 DTW보다 낫다는 근거는 not found.

템플릿 수 2 대 514는 실제 계산량의 직접 차이다. 탐색 후보 수 증가가 성능 차이에 기여하므로 시간 정렬과 탐색 용량의 효과를 완전히 분리한 ablation은 이번 실험에 없다. 전역 z-score가 진폭 차이를 지우는 효과는 수식으로 확인되나, 별도 물리 고장 생성 실험은 하지 않았다. 연산 P50/P95 및 AMS 통합 실행시간은 not found. 소스는 아래 자체 실행 코드이며 원천 수학식은 https://www.math.ucdavis.edu/~saito/contrib/ 이다.

### 6.3 재현 코드 — 외부 원시 파일 불필요

Python, NumPy 2.3.5에서 아래 코드를 실행했다. 자체 구현이며 라이브러리 DTW를 사용하지 않는다. 독립 원시 파일 추가 없이 복사하여 실행할 수 있다. 생성기 seed와 순서, grid, 탐색 조합, 보정 순위, 분모를 바꾸면 출력이 달라진다.

~~~python
import numpy as np

rng = np.random.default_rng(101)
t = np.arange(1,129)

def batch(k,stress=False):
    a=int(rng.integers(16,33)) if not stress else int(rng.choice(np.r_[1:16,33:50]))
    d=int(rng.integers(32,min(96,128-a)+1))
    u=(t-a)/d; mask=(u>=0)&(u<=1)
    shape=np.choose(k,[np.ones_like(u),u,1-u])
    x=(6+rng.normal())*mask*shape+rng.normal(size=128)
    return x,a,d

def z(x):
    x=np.asarray(x)
    return (x-x.mean(axis=-1,keepdims=True))/np.maximum(x.std(axis=-1,keepdims=True),1e-12)

# Training-only boundary annotations; test boundaries never used.
grid=np.linspace(0,1,65)
proto=[]
for k in [0,1]:
    curves=[]
    for _ in range(80):
        x,a,d=batch(k)
        curves.append(np.interp(grid,np.linspace(0,1,d+1),x[a-1:a+d]))
    proto.append(np.mean(curves,axis=0))

def ref(k,a,d):
    u=(t-a)/d; mask=(u>=0)&(u<=1)
    return np.interp(u,grid,proto[k])*mask

fixed=z(np.array([ref(k,24,64) for k in [0,1]]))
ids0=np.array([0,1])
bank=[]; ids1=[]
for k in [0,1]:
    for a in sorted(set(range(1,50,4))|{16,24,32}):
        for d in range(32,97,4):
            if a+d<=128:
                bank.append(ref(k,a,d)); ids1.append(k)
bank=z(np.array(bank)); ids1=np.array(ids1)

def predict(X,B,ids,q=np.inf):
    D=2-2*z(X)@B.T/128
    ix=D.argmin(1); s=D[np.arange(len(X)),ix]
    return np.where(s>q,-1,ids[ix]),s

cal=np.array([batch(k)[0] for k in [0,1] for _ in range(60)])
methods=[(fixed,ids0),(bank,ids1)]
qs=[np.sort(predict(cal,B,ids)[1])[int(np.ceil((len(cal)+1)*.95))-1]
    for B,ids in methods]
print('numpy',np.__version__,'templates',len(bank),'q',qs)
for stress in [False,True]:
    for k in [0,1,2]:
        X=np.array([batch(k,stress)[0] for _ in range(100)])
        print('stress',stress,'class',k,
              [np.bincount(predict(X,B,ids,q)[0]+1,minlength=3).tolist()
               for (B,ids),q in zip(methods,qs)])
~~~

실행 출력에서 각 배열은 [거절, cylinder, bell] 순이다.

~~~text
numpy 2.3.5 templates 514 q [1.5126701968116216, 0.4186946228278825]
stress False class 0 [[0, 94, 6], [0, 100, 0]]
stress False class 1 [[10, 41, 49], [6, 0, 94]]
stress False class 2 [[6, 94, 0], [54, 46, 0]]
stress True class 0 [[14, 39, 47], [0, 100, 0]]
stress True class 1 [[18, 34, 48], [11, 0, 89]]
stress True class 2 [[41, 42, 17], [49, 51, 0]]
~~~

### 6.4 반증으로서의 해석

이 비교는 반복 오인 감소와 신규 오인 감소가 다른 목표임을 보여주는 소규모 unit benchmark이다. 신규 유형을 한 종류만 봉인했고, 공정 레시피 및 fault truth가 없으며, 완료 신호를 사용했다. 스트레스 a 범위는 연구자가 지정한 값이지 실제 공정 허용 기준이 아니다. 더 넓은 template bank를 사용한다는 선택과 q 보정 순위는 사용자 승인 운영값이 아닌 연구 설계다. 성능 결과를 본 뒤에 신규 승인 기준을 낮춰 이 시험을 통과했다고 주장하지 않는다.

이 설정을 자동 신규/반복 판정기로 바로 채택하는 것은 기각한다. 97/200 신규 오인은 숨겨진 실패가 아니라 독립적으로 보고할 실패이며, 새 운영 패턴이 잘못 기존 패턴에 통합될 때의 위험과 직접 연결된다. 다음 실험에서는 funnel 외 다른 유형도 독립 봉인하고, 데이터 경계가 주어지지 않은 경우, prefix, 상수/진폭 이상, 허용/비허용 시간 변화 및 다변량 구간을 추가한다. 다만 기존 시험을 튜닝에 사용한 후에는 같은 600개를 새 holdout으로 재사용하지 않는다.

## 7. AMS용 재현 비교 프로토콜 — 실제 데이터 시험은 아직 미실행

### 7.1 지표 계약

R=참 기존 반복의 집합, N=참 신규 유형의 집합, A=기존 유형이거나 아니더라도 물리 고장이 있는 발생 집합이다. 각 집합의 원소는 샘플이 아니라 occurrence 또는 완결 batch/작업 세션이다. 신규와 물리 고장은 서로 다른 축이라 겹칠 수 있다. 예측 유형을 k_hat, 실제 유형을 k, 거절을 -1, 미검출을 별도 표기한다.

$$
\begin{aligned}
FSR_{\mathrm{reject}}&=\frac{\#\{i\in R:\hat{k}_i=-1\}}{|R|},\\
MR_{\mathrm{repeat}}&=\frac{\#\{i\in R:\hat{k}_i\ne k_i\ \mathrm{or\ missed}\}}{|R|},\\
MNR_{\mathrm{new}}&=\frac{\#\{i\in N:\hat{k}_i\in L_{\mathrm{known}}\}}{|N|},\\
MAR_{\mathrm{fault}}&=\frac{\#\{i\in A:\mathrm{accepted\ as\ normal}\}}{|A|}.
\end{aligned}
$$

coverage=확정 판정 수/전체 판정 대상 수. 정상 반복을 거절한 값과 다른 기존 유형으로 분류한 값을 따로 보고하며, 보류와 미검출을 숨기지 않는다. 신규를 보류한 경우는 새 유형의 정확한 발견으로 세지 않고 신규 후보 검출과 유형 등록을 분리한다. 각 지표의 분모가 0이면 N/A(평가 불가)로 표기한다.

경계 탐색의 경우 참 구간 G_i와 예측 P_j의 일치도를 다음으로 정의한다.

$$
IoU(G_i,P_j)=\frac{|G_i\cap P_j|}{|G_i\cup P_j|}.
$$

길이는 둘 다 초 또는 샘플로 통일하고, 미리 정한 IoU 기준 및 유형 조건에 의해 일대일 대응을 만든다. 한 참 발생의 여러 예측을 중복 TP로 세지 않는다. TP, FP, FN과 precision=TP/(TP+FP), recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN)을 기록한다. IoU 기준 τ는 공정 사건 길이와 실제 개입 목적에 따라 사전 결정할 값이며 현재 TAKT 값 not found.

군집 자체를 비교할 경우 같은 참 유형 쌍 중 분리된 쌍의 비율, 다른 참 유형 쌍 중 병합된 쌍의 비율을 별도로 센다.

$$
FSR_{\mathrm{pair}}=\frac{\sum_{i<j}\mathbf{1}[k_i=k_j,\hat{k}_i\ne\hat{k}_j]}{\sum_{i<j}\mathbf{1}[k_i=k_j]},\qquad
FMR_{\mathrm{pair}}=\frac{\sum_{i<j}\mathbf{1}[k_i\ne k_j,\hat{k}_i=\hat{k}_j]}{\sum_{i<j}\mathbf{1}[k_i\ne k_j]}.
$$

보류 및 미검출을 제외하는 조건부 쌍 지표와 전체 occurrence 실패율을 함께 보고한다. 이러한 식은 본 보고서의 AMS 맞춤 정의이다. 공개 segmentation benchmark 및 motif 평가 관련 근거: https://github.com/fchavelli/TSB-SEG ; https://github.com/ermshaua/time-series-segmentation-benchmark ; https://github.com/grrvlr/TSMD ; https://proceedings.neurips.cc/paper_files/paper/2025/hash/09425891e393e64b0535194a81ba15b7-Abstract-Conference.html .

추가 지표: 판정 지연 first_valid_alert−true_onset(초), 정렬 후보 수(개/판정), 분석 wall-clock P50/P95(초/판정), 물리 진폭 검사 누락 수, 원래 단계 지속시간의 손실 여부, 새 기준 등록 수/전체 신규 후보 수. 온라인 지연에는 검출되지 않은 사건을 조용히 제외하지 말고 미검출 수를 함께 보고한다.

### 7.2 팔 구성 — 동일한 관측 및 보정 자료

| 팔 | 내용 | 주된 확인 항목 |
|---|---|---|
| A0 | 현재 실제로 켜져 있는 AMS 패턴 판정, 변경 없음 | 기존 제품 성능; 세부 구현 not found |
| A1 | 시간 고정 참조 + 고정된 훈련 센서 척도 | 가장 단순한 실공정 기준 |
| A2 | 이동/길이 탐색 또는 단계별 선형 정렬 + 동일 원단위 검사 | 전역 위상·지속시간의 이득 |
| A3 | A2의 단계 제약을 공유하는 multivariate DTW | 국소 시간 왜곡의 추가 이득 |
| A4 | 경계 모름: segmentation 또는 부분 정렬 후 A2/A3 | 분할 단계에서 생긴 손실 |
| A5 | A3에서 진폭·시간 guard 제거, 단계 제약 제거를 각각 독립 수행 | 과도한 불변성 및 false merge 반증 |

모든 팔의 신규 여부 threshold를 동일한 보정 그룹에서 각 거리 정의에 맞추어 결정한다. 원 단위 guard는 허용 조건과 독립 정상 자료를 사용하고 test 정답으로 보정하지 않는다. A2/A3는 같은 센서와 물리 검사, 같은 library를 사용하여 정렬 방식만 비교한다. 데이터가 원단위를 제공하지 않는 ST-AWFD에서는 진폭 guard 결과를 측정 불가로 표시하고 guard까지 통과한 것으로 처리하지 않는다. 자료 근거: https://github.com/STMicroelectronics/ST-AWFD ; 구현 근거: https://www.aeon-toolkit.org/en/stable/api_reference/auto_generated/aeon.distances.dtw_distance.html ; https://dtaidistance.readthedocs.io/en/latest/modules/subsequence/subsequencealignment.html .

### 7.3 홀드아웃 단위 및 실제 데이터에서의 반증 시험

| 독립 시험 | Train/calibration | 봉인 test | 기각 근거 |
|---|---|---|---|
| CBF | §6의 160/120 독립 생성 | 600개; 이후 튜닝 시 완전히 새 seed | 알려진 반복만 좋아지고 신규 유형을 수용하면 실패 |
| ST-AWFD | 제공 train 내 ID 단위 보정 | 제공 is_test ID; D1/D2 별도 | 선택 단계 및 이상을 모두 같은 반복으로 흡수하거나 행 누출 발견 |
| CNC | matrix 2~3 / 4 | matrix 5; matrix 1 별도 retrospective 스트레스; 한 전환 방향 별도 봉인 | 학습 효과나 중단이 과도한 split을 만들거나 미등록 방향을 기존으로 수용 |
| ME-AD | task별 초기 건강 cycle, 원본별 그룹 | 다른 속도의 건강 cycle, 미등록 task 및 열화 cycle | 건강 반복 분리, 또는 실제 마모를 정렬로 숨김 |
| PHM 2023 | 공개 train 파일 중 나머지 속도/조건 | 사전 선택한 전체 속도 그룹 및 독립 run | 회전 위치를 맞췄으나 건강 단계 변화를 놓침 |
| TAKT | 기존 seed·레시피·상태의 정상 및 승인 고장 | 별도 seed/설비-레시피 조합; 주입 정답 봉인 | A0보다 split이 낮아도 novelty/fault miss 악화, 원인 조준 악화, 예산 위반 |

자료 출처: https://github.com/STMicroelectronics/ST-AWFD ; https://zenodo.org/records/15735480 ; https://zenodo.org/records/20817531 ; https://data.phmsociety.org/phm2023-conference-data-challenge/ ; https://www.math.ucdavis.edu/~saito/contrib/ . TAKT 정확한 holdout seed/설비 및 평가 이력 공개 URL: not found.

실제 데이터 다운로드 후 원본 ID와 파일 해시의 동일 여부, 전처리 파생 사본이 다른 fold에 있는지, 원래 라벨의 의미, 레시피 변경 시점이 관측 시각에 알려져 있었는지 검사한다. test를 튜닝에 사용하지 않는다. 같은 group에 A0~A5를 적용한 짝 비교를 하며, 차이의 신뢰구간을 계산할 때 샘플 행이 아닌 배치/실험 파일/seed 그룹으로 재표본화한다. 독립 그룹 수가 너무 작으면 원 사건 개수와 그룹별 차이를 먼저 보여준다. 예를 들어 CNC matrix 5에 6개 전환이 있다는 사실을 52,026개의 독립 반복 판정으로 부풀리지 않는다. 비교 계획은 본 보고서의 제안이다.

### 7.4 수치가 전이되는 범위

| 공개 수치 | 사용할 수 있는 용도 | 사용하면 안 되는 용도 |
|---|---|---|
| CBF a=16~32, d=32~96 샘플 | 생성기 단위 테스트, 시간 탐색의 반증 | 실제 식각의 정상 초 허용폭 |
| ST-AWFD 필수 단계 상대 진행도 0~1 | 정규화된 shape 비교 | 실제 ms, Pa, 절대 지속시간 이상 |
| CNC 1 s/sample, 5회/전환 유형 | 물리 시각 기반 전환 반복 재현 | 고속 plasma/전기 검사 sampling 기준 |
| ME-AD 약 280 Hz | 물리 로봇 동작에서 속도/열화의 구별 | 반도체 공정의 진폭·시간 허용치 |
| voraus-AD 100/500 Hz | 동일 과제에서 정보량·리소스 비용 시험 | AMS에 무조건 적용할 해상도 |
| PHM 20,480 Hz, 출력 회전 tach | 회전 위상 검증 | 모든 제조 cycle의 진행도 정의 |
| TSB-SEG 0~78 CP, 1~43 states | 경계 및 상태 수 추정의 일반 스트레스 | 공정별 최소 상태 수 또는 허용 분할 횟수 |

출처: https://www.math.ucdavis.edu/~saito/contrib/ ; https://github.com/STMicroelectronics/ST-AWFD ; https://www.nature.com/articles/s41597-025-05294-0 ; https://zenodo.org/records/20817531 ; https://github.com/vorausrobotik/voraus-ad-dataset ; https://data.phmsociety.org/phm2023-conference-data-challenge/ ; https://github.com/fchavelli/TSB-SEG .

우리 설비의 허용 lag(초), 센서별 진폭 원단위 범위, 상태별 duration ratio, 단계별 최대 DTW 왜곡, 최소 반복 수, 신규 승인 threshold, 실제 false split/missed novelty와 온라인 지연은 모두 not found. 공정 명세 및 독립 정상·고장 배치 없이는 공개 benchmark 수치에서 이를 추정하지 않는다.

### 7.5 채택·기각 계약(제안)

F101은 현재 사용 중인 A0 대비 짝 비교로 판단한다. 사전에 적용 목적, 정상 false split 개선 방향, missed novelty 및 physical fault의 비열등 margin, 보류율 허용치, 처리시간 예산, 심각 고장에 대한 금지 조건을 합의한다. 구체적인 절대 합격률은 사용자가 지정하지 않았으므로 부여하지 않는다.

다음 결과 중 하나라도 발생하면 해당 설정을 그대로 채택하지 않는다.

1. 독립 그룹에서 A0 대비 false split 개선이 재현되지 않음.
2. 새 유형을 기존 반복으로 받아들이거나 물리 고장을 정상으로 받아들이는 오류가 사전 합의한 margin을 넘음.
3. 시간 또는 진폭 guard를 끄면 생기는 위험을 별도 결과로 공개하지 않음.
4. 동일 실제 lot, 원본 cycle의 파생 사본, 미래에 확인되는 단계 종료 정보를 fold 사이 또는 운영 시점에 누출.
5. 보류나 제외를 늘려 지표만 개선함.
6. 분석 추가 비용으로 후보 평가 시간을 잠식하거나, 기존 설비 순위·원인·레버 평가에서 개선을 입증하지 못한 채 실제 해결률 개선을 주장함.

실제 AMS의 시간 예산은 사용자 제공 내부 값이고, 각 공개 패키지가 그 예산을 만족한다는 증거는 not found. CBF B1은 후보 수가 늘어나는 점과 신규 누락 97/200 때문에 독립 단위 시험 이상으로 승격할 수 없다.

## 8. 도입 가능한 증거 패키지와 이용 권한

공개 자산을 게임 저장소에 그대로 포함하기 전에 데이터, 코드, 논문, 모델의 권리를 구분한다. 아래는 조사에서 확인된 이용조건이며 법적 최종 판단이 아니다.

| 자산 | 확인한 권리 / 접근 | 프로젝트 사용 권고 |
|---|---|---|
| CBF 수학 생성식 | 저자 공개 웹; 아카이브 파일 명시 라이선스 not found | 본 보고서의 독립 생성 코드를 우선 사용, 원시 파일 배포 보류 |
| ST-AWFD | CC BY-NC-SA 4.0 | 비상업 허용 범위 확인, 상업 제품 사용은 권리 별도 확인 |
| ME-AD | 데이터 CC BY-SA 4.0 | 외부 원본 링크, 출처 및 해당 변경 조건 검토 |
| voraus-AD | 코드 MIT / 데이터 CC BY-NC-SA 4.0 | 코드와 자료 사용 범위 분리 |
| CNC | CC BY 4.0 | 우선 제조 데이터 후보; 버전 1.0.1 및 출처 표시 |
| PHM 2023 | 공식 링크 공개, 명시 라이선스 not found | 내부 평가 접근 허용 범위 확인; 원본 재배포 금지 |
| Synthetic Control Chart | CC BY 4.0 | 접근 복구 후 연구 시험 |
| Trace/TwoPatterns | 명시 개별 원천 라이선스 not found | 링크 및 독립 실험에만 검토 |
| aeon | BSD-3-Clause | 소프트웨어 라이선스 고지 및 개별 데이터 권리 유지 |
| DTAIDistance | Apache-2.0 | 라이선스 및 NOTICE 조건 확인 |
| TSSB | 코드 BSD-3-Clause, 원천 데이터 별도 | 분할 실험만; 원천 재배포 권리 확인 |
| TSB-SEG/tsseg | AGPL-3.0 코드, TSB-SEG 결과 CC BY 4.0, 원천 자료 별도 | 별도 평가 환경; 상업 코드/서비스 통합 전 권리 검토 |

근거 URL: https://www.math.ucdavis.edu/~saito/contrib/ ; https://github.com/STMicroelectronics/ST-AWFD/blob/main/LICENSE ; https://zenodo.org/records/20817531 ; https://github.com/vorausrobotik/voraus-ad-dataset ; https://zenodo.org/records/15735480 ; https://data.phmsociety.org/phm2023-conference-data-challenge/ ; https://archive.ics.uci.edu/dataset/139/synthetic%2Bcontrol%2Bchart%2Btime%2Bseries ; https://www.timeseriesclassification.com/description.php?Dataset=Trace ; https://www.timeseriesclassification.com/description.php?Dataset=TwoPatterns ; https://github.com/aeon-toolkit/aeon ; https://github.com/wannesm/dtaidistance ; https://github.com/ermshaua/time-series-segmentation-benchmark ; https://github.com/fchavelli/TSB-SEG ; https://fchavelli.github.io/tsseg/ . 라이선스 전문: https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-sa/4.0/ ; https://creativecommons.org/licenses/by-nc-sa/4.0/ ; https://www.apache.org/licenses/LICENSE-2.0 ; https://www.gnu.org/licenses/agpl-3.0.html .

재현 원장(제안)은 자산 ID, 원출처 URL, 조회일, 버전, checksum, 다운로드 방법, 파일 크기, 데이터/코드 별도 라이선스, 원단위/시간 단위, 라벨 정의, known_at 여부, 그룹 분할 원장, 전처리 및 난수 seed, 실행 환경, 출력 지표 원 개수, 제외 사례 및 실패 사유를 저장한다. 원시 파일이 없거나 접근이 실패한 경우 숫자 결과 대신 not found를 기록한다. 결과 파일이나 코드 라이선스에 의거하여 외부 데이터까지 자동으로 저장소에 올리지 않는다.

## 9. 근거의 확립 수준과 조사 한계

**확립:** CBF 원저자의 생성식, 표준화 및 거리의 수학적 정의, ST-AWFD README의 열·정규화 정의, 공식 Zenodo 레코드의 파일 버전/크기/라이선스, CNC 논문의 반복 및 라벨 구성, PHM 공식 대회 조건, 공개 구현의 API 및 라이선스. 각 URL은 앞 절에 제시했다.

**사례 근거:** CNC 최초 반복의 학습 효과, 로봇 동작 중 실제 마모, 공개 로봇 연구의 이상 탐지 성능, 원 CBF 연구의 폐집합 분류 결과. 각 자료의 환경과 표본에 한정된다. 다른 공정에 수치를 전이하는 보편적 근거는 not found.

**실제 수행:** 기존 GitHub 일반 종설 읽기, 원논문·배포처·README·경진대회 공식 자료의 웹 확인, CBF 공개 생성식 기반 독립 합성 코드 작성 및 NumPy 실행. 실제 반복 400개와 신규 200개의 오류 개수 및 재현 코드를 본문에 제공했다.

**하지 못한 것:** 10 GB급 ME-AD, ST-AWFD, CNC, PHM 원시 파일 전체의 직접 다운로드 및 실행, 모든 원시 파일의 해시 및 라벨 무결성 검사, 최신 패키지 설치·교차 실행, UCI 다운로드 실패, 전체 논문 본문에 접근할 수 없었던 일부 출판사 자료의 세부 수치 확인. 공개 자료 실제 holdout 결과는 not found. 실제 TAKT 로그 및 현재 A0 코드의 판정식 확인 역시 하지 않았다. 실제 반도체에서 원단위, 초, 시간 왜곡 참값, 반복/신규 유형 및 물리 고장을 동시에 라벨링한 완전한 공개 자료는 not found.

**임의 연구 선택:** CBF seed, 학습/보정/시험 수, 신규 funnel 봉인, 스트레스 시작 범위, 템플릿 grid 및 보정 순위, CNC/ME-AD/PHM/TAKT의 분할 설계, 제안 평가 지표 및 우선순위는 본 보고서의 연구 설계다. 사용자가 승인한 운영 설정이 아니다. 공정 물리 허용치를 임의로 정하지 않았다. 이 보고서로 AMS의 실제 개선 또는 상용 배포 가능성을 승인하지 않는다.

## 10. 최종 권고 → 근거 URL

| 우리 사례에서 바뀌는 판단 또는 작업 | 지지하는 원출처 URL |
|---|---|
| 반복의 false split 감소와 신규 유형의 missed pattern을 독립 승인한다. 시간·길이 교란의 참값을 가진 CBF 생성기 시험을 추가한다. | https://www.math.ucdavis.edu/~saito/contrib/ ; 본 보고서 §6 실제 실행 코드 및 결과 |
| 반도체 데이터의 duration_ms 이름만 보고 물리적 시간으로 처리하지 않는다. ST-AWFD는 상대 진행도·선택 단계 검증으로 제한한다. | https://github.com/STMicroelectronics/ST-AWFD ; https://doi.org/10.3390/s21165465 |
| 실제 속도 변화와 물리 열화를 분리하는 평가를 로봇 반복 데이터에서 한다. | https://zenodo.org/records/20817531 ; https://doi.org/10.1016/j.rcim.2026.103453 |
| CNC 전환 방향과 세션을 독립 단위로 하고 작업자 학습·중단 사례를 별도 스트레스로 유지한다. 열 이름 정정 버전을 사용한다. | https://www.nature.com/articles/s41597-025-05294-0 ; https://zenodo.org/records/15735480 |
| 회전 공정에 한해 tach 기반 위상과 실제 시간을 함께 검사한다. 부하/건강 상태까지 정렬로 흡수하지 않는다. | https://data.phmsociety.org/phm2023-conference-data-challenge/ |
| 정보 구간 추정과 유형 재인식을 별도 채점하고 실제 상태 수를 알고 평가한 결과를 운영 성능으로 간주하지 않는다. | https://github.com/ermshaua/time-series-segmentation-benchmark ; https://github.com/fchavelli/TSB-SEG |
| DTW 구현별 배열 축, 비용 단위, 정규화 및 endpoint 조건을 재현 단위 테스트로 고정한다. | https://www.aeon-toolkit.org/en/stable/api_reference/auto_generated/aeon.distances.dtw_distance.html ; https://dtaidistance.readthedocs.io/en/latest/modules/dtw.html ; https://dtaidistance.readthedocs.io/en/latest/modules/subsequence/subsequencealignment.html |
| 공개 코드·데이터의 권리를 분리하며 비상업 자료와 AGPL 코드는 상업 제품 통합 전에 검토한다. | https://github.com/STMicroelectronics/ST-AWFD/blob/main/LICENSE ; https://github.com/vorausrobotik/voraus-ad-dataset ; https://github.com/fchavelli/TSB-SEG ; https://creativecommons.org/licenses/by-nc-sa/4.0/ ; https://www.gnu.org/licenses/agpl-3.0.html |
| 실제 TAKT에서는 A0와 짝 비교하여 패턴 단계 오류·조준 정확도·가용 레버 및 시간 비용을 각각 계측한다. 공개 합성 성공을 해결률 개선으로 주장하지 않는다. | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F101/webgpt.md ; https://github.com/fchavelli/TSB-SEG ; 본 보고서 §6~7 |
