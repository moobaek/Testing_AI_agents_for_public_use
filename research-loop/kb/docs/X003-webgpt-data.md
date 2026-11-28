---
id: X003-webgpt-data
question_id: X003
domain: dispatch-loading
source: webgpt-data
title: 예약 보장형 백필 배차
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #3 — 상류 보충을 무조건 먼저 보내지 않고도 이미 약속한 운송 기회를 보존할 수 있는지 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X003 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X003 추가 연구보고서 — 재사용 가능한 증거로 검증하는 상류 투어 예약·백필 배차

- 조사 기준일: 2026-11-28 KST.
- 범위: 공개 원시 데이터, 벤치마크 인스턴스, 검증기, 재현 패키지, 공개 대회 및 독립적인 회귀시험. 기존 총론의 이론·문헌 리뷰를 다시 쓰지 않는다.
- 선행 보고서: master의 research-loop/results/X003/webgpt.md를 GitHub 플러그인으로 읽었다(파일 blob 9cc33b89c593ad308d11c5643d4936e74c9c21f4). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X003/webgpt.md
- 판: EU-LEIPZIG 우선, 29대, 1틱=30초, H=24,780틱, 기존 수요·물리·법적 제약·비용 장부·정시율 정의 고정. 내부 요약의 값은 잠정 계측이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md
- 표시: [확립]은 명시된 데이터/코드 및 수학적으로 조건부 성립하는 성질, [관행]은 구현/재현 방법, [실증]은 해당 실험에서 보고된 값, [쟁점]은 전이 또는 검증 한계, [제안]은 우리 판에 맞춘 설계, [합성]은 이 보고서의 인공 사례. not found는 확인하지 못했다는 뜻이지 존재하지 않는다는 뜻이 아니다.
- 접근 수준: 원 데이터의 웹 메타데이터와 공개 코드/README/라이선스, 연구자의 공개 논문·공식 문서를 열람했다. 대용량 바이너리 전량 다운로드·외부 스케줄러 빌드·실제 게임 엔진 실행은 하지 않았다. 별도 명시한 작은 합성 계산만 실행했다. 원본 데이터의 SHA256, 전 행 수 검증, 외부 재현 결과는 not found. GitHub 저장소에는 이 문서만 추가한다.

## 0. 요약: 하나의 데이터로 답하지 말 것

이번 시각에서 가장 중요한 발견은 세 가지 독립적인 증거층을 만들 수 있다는 것이다.

| 증거층 | 먼저 가져올 자료 | 무엇을 판정하는가 | 무엇을 판정할 수 없는가 |
|---|---|---|---|
| S: 예약 스케줄러 | LLNL LAST Lassen + DR_EVT; Kestrel Slurm 로그 | 계산된 시작 약속, 예약 깊이, 예측/실제 분리, 사건 순서, 과예약 반례 | 자동차 적재·운전시간·공장 생산 |
| F: 물리·경로 | Krebs의 3L-VRPTW/축하중 인스턴스 + SolutionValidator; VeRoLog swap-body; Renault 적재 대회 | 정차 뒤 적재 가능성, 트레일러 연결·분리 및 시간창, 체크커의 오판 | 실제 배차 정책의 생산 지연·OTIF |
| T: 실제 소요시간 | TUM DT-CARGO; 보조 BTS FMI | 주행/정지 구간, 오차 스트레스의 근거가 될 분포 | 사전 예측 시간·고객 약속·도크 서비스 원인·화물/운전자 이력 전부 |
| L: 현장 판정 | 내부 기준판·이벤트 로그, 동일 시드의 세 팔 | 기존 비용·OTIF·신규 막힘·안전 위반·상류 출발 보호 | 외부 데이터로 대체 불가 |

근거: https://github.com/LLNL/LAST ; https://github.com/LLNL/dr_evt ; https://data.openei.org/submissions/8643 ; https://doi.org/10.24352/UB.OVGU-2020-139 ; https://github.com/CorinnaKrebs/SolutionValidator ; https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://roadef.org/challenge/2022/en/instances.php ; https://doi.org/10.1016/j.dib.2023.109246 ; https://catalog.data.gov/dataset/bts-atri-freight-mobility-initiative-county-to-county-truck-travel-times-2024-experimental ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

[제안] S/F/T를 각각 재현해도 L의 합격으로 승격하지 않는다. 차량의 종료 장소·적재·휴식이 다르면 HPC에서의 동일한 자원 수가 물류에서 동일한 가용성을 뜻하지 않는다. 공개 데이터에서 전체 자동차 상류 운송 예약, 실제 출발, 트랙터·트레일러·운전자·화물의 동시 이력, 주문별 공장 정지/지각 장부까지 연결된 자료는 not found. 따라서 직접 관측할 수 없는 연결을 합성하면서 실제 데이터라고 부르지 않는다.

## 1. 조사 경계와 우선순위

기존 총론은 Lifka(1995), Feitelson & Mu'alem Weil(1998), Mu'alem & Feitelson(2001), Srinivasan 등(2002), Tsafrir 등(2007), Slurm, PWA/JSSPP/Batsim 및 Alibaba 자료, 합성 29대 반례를 다뤘다. 이번에는 이들과 중복되는 내용을 검증에 필요한 계약과 수치 대조에만 사용하고, Kestrel, LAST, DR_EVT, CQSim, UBCCR Slurm Simulator, HeliosArtifact, DT-CARGO, Magdeburg의 적재 자료와 대회 자료를 중심으로 한다. 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X003/webgpt.md .

자료별 우선순위 P0=당장 단위/차등시험에 유용, P1=확장 검증, P2=보조/제약 때문에 보류. 공개 다운로드 경로와 사용·재배포 권한은 다른 사항이다. 라이선스 없는 대회/저자 자료는 출처·버전만 등록하고 외부 반출/재배포는 권리 확인 후 진행한다. 저장소 전체 용량이나 코드 LOC를 데이터 관측량으로 오인하지 않는다.

## 2. HPC 원시 자료: 시간 예측 오차와 예약 계산

### 2.1 S01 — NLR Kestrel Jobs Data (P0)

Struan Clark, Matt Selensky, Kevin Menear (2026), National Laboratory of the Rockies, OEDI 데이터셋, 2026-03-17. 공식 원자료 https://data.nlr.gov/submissions/302 ; 공개 카탈로그 https://data.openei.org/submissions/8643 .

[확립] 2023년 8월~2025년 12월 제출 작업, 약 1,100만 행, 50개 변수라고 카탈로그에 명시되어 있다. Slurm sacct를 기반으로 하고 ZIP의 Hive 분할 Parquet 및 datacard.md를 제공한다. ZIP MD5 표기 8f1d3be1cbe6345ef45e658a783c2aa0. 정확한 바이트와 행 수는 다운로드 후 확인해야 한다. 공식 라이선스 링크는 CC BY 4.0: https://creativecommons.org/licenses/by/4.0/ .

| 원자료 변수 | 사용할 단위/처리 | 검증 |
|---|---|---|
| submit_time, start_time, end_time | 시간대 오프셋 포함 timestamp → UTC 초, 상대 틱 | release와 actual start/end 분리, 기존 대기는 입력 정책 결과로 사용하지 않음 |
| wallclock_req, wallclock_used | datacard의 단위 확인 후 초 변환; 단위 실측 미확인 | 요청 제한 대비 실제 길이 오차; 단순 요청 시간은 확률 예측이 아님 |
| nodes_req, nodes_used, processors_req/used, gpus_requested | 원 자원 개수 | 이질 파티션/요구·할당 차이; 29대에 직접 환산 금지 |
| partition, state_simple, QoS | 문자열/범주 | 파티션별 분포, 완료와 취소/실패 분리 |
| shared_job_count, nodes_shared | 동시 물리 노드 사용 관련 관측 | 자원 공유/용량 중복 처리의 반례 |

표 출처: 공식 datacard 다운로드가 연결된 https://data.openei.org/submissions/8643 . [쟁점/결함] 개인정보 관련 필드는 7자리 해시로 대체되고 job step 및 원 JSONB가 제외되며, 파생 queue_wait 및 상태 단순화가 존재한다. 노드 co-residency가 곧 공유 파티션은 아니다. DST 경계는 오프셋 처리 필요. 로그는 기존 운영 스케줄러의 선택 결과이므로 모든 미실행 후보·처음 공표한 예상 start·당시 미래 상태는 관측하지 못한다. time limit로 종료된 job은 무제한으로 실행했을 잠재 길이와 같지 않다. 라이선스는 재식별 허용이 아니며 재식별 시도 금지(카탈로그).

[관행/제안] datacard 확인 → ZIP 다운로드 및 공개 MD5 대조 → 파일별 SHA256/스키마 보존 → DuckDB 또는 PyArrow로 파티션별 읽기. 예비 파서는 wallclock_req/used의 결측, 비양수, 상태, time limit 종료를 각자 별도 집계한다. 전체 trace를 무작정 29대에 넣지 말고 S 시험은 원 스케일 또는 가용 자원 일치 부분집합에서, L 시험은 내부 demand tape에서 시행한다. 분포 피팅은 과거 월만, 검증은 미래 월로 분리한다. 현재 피팅/다운로드 검증 결과 not found.

### 2.2 S02 — LLNL LAST Lassen (P0)

Tapasya Patki, Adam Bertsch, Ian Karlin, Dong H. Ahn, Brian Van Essen, Barry Rountree, Bronis R. de Supinski, Nathan Besaw (2021), IEEE International Conference on Cluster Computing (CLUSTER), pp.468–480, “Monitoring Large Scale Supercomputers: A Case Study with the Lassen Supercomputer”. https://doi.org/10.1109/Cluster48925.2021.00057 ; 공개 저자 원고 https://www.osti.gov/servlets/purl/1820011 ; 기관 서지 https://computing.llnl.gov/casc/publications .

공개 자료: https://github.com/LLNL/LAST/tree/main/Lassen-Supercomputer-Job-Dataset ; README 직접 확인 https://github.com/LLNL/LAST/blob/main/Lassen-Supercomputer-Job-Dataset/README.md . [확립] 약 140만 job, 수년간 IBM Cluster System Management(CSM) 수집, job/node/step의 CSV 3개. CC BY 4.0, 공개 번호 LLNL-MI-861648. 파일 크기 not found. 필요하면 Git LFS 설치 후 clone하고 실제 CSV인지 LFS pointer인지 확인한다.

| 원 파일(README 명칭) | 핵심 내용 | 사용처 |
|---|---|---|
| final_csm_allocation_history_hashed.csv | allocation_id, job_submit_time, begin_time, end_time, num_nodes, exit_status, queue, requeue, time_limit | S01과 독립적인 실행·제출·요청시간 재생 |
| final_csm_allocation_node_history.csv | allocation_id/node_name, 공유/에너지/사용량 | 동일 자원의 점유 중복 확인 |
| final_csm_step_history.csv | allocation_id, step_id, 시작·종료, node/process/GPU, exit_status | 하위 작업의 이벤트 경계, 원인 분리 |

[확립된 결함] README에서 allocation table의 GPU 수가 IBM CSM에 의해 모두 0으로 보고되었다고 명시한다. GPU 정보는 step table을 확인해야 한다. 이 필드를 그대로 GPU 0 요구로 읽으면 자원 경쟁을 잘못 지운다. job 재큐잉·실패·동시점유도 별도 상태가 필요하다. 출처: 위 README. [쟁점] 노드·GPU 차원은 트랙터·트레일러 모델 자체가 아니며 step은 실제 적재 정차가 아니다.

**특별히 재현 가능한 2,000건 부분집합**: DR_EVT 개발자 문서는 Lassen 제출시각 2020-08-19 04:29:39~15:38:34 PDT(Unix 초 1597836579.000~1597876714.000, 양끝 포함)의 2,000건을 사용한다. 756개 교환 가능한 자원으로 제한하고 원 arrival, num_nodes, time_limit, duration을 입력한다. 파일 lassen-756-01.csv는 해당 저장소에 포함되지 않았다고 문서가 명시한다. 동시 제출은 안정 정렬과 원 순서를 유지한다. https://dr-evt.readthedocs.io/en/latest/user-guide/SCHEDULER_VALIDATION.html . 전체 데이터의 무작위 표본이 아니며, 코드/추출기·시간대·동시시각 규칙을 함께 봉인해야 동일한 사례가 된다. 직접 페이지 열기 cache miss로 검색에 표시된 작성자 문서의 내용을 확인했고, 실제 추출·비교는 not found.

### 2.3 S03 — HeliosData + HeliosArtifact (P1, seed 논문의 별도 trace 재현)

Qinghao Hu 등(2021), SC '21, “Characterization and Prediction of Deep Learning Workloads in Large-Scale GPU Datacenters”, https://doi.org/10.1145/3458817.3476223 . 데이터 https://github.com/S-Lab-System-Group/HeliosData ; 분석·실험 코드 https://github.com/S-Lab-System-Group/HeliosArtifact .

[확립] 공개 데이터는 Earth/Saturn/Uranus/Venus 네 클러스터, 2020년 4~9월, 8파일, 전체 3,362,981 jobs 중 GPU jobs 1,580,464건, 343MB(압축 36.4MB). 코드 저장소는 Python 3.8/Ubuntu 20.04에서 테스트되었다고 작성자가 기술한다. 데이터 CC BY 4.0(라이선스 파일 직접 확인 https://github.com/S-Lab-System-Group/HeliosData/blob/master/LICENSE.txt ), artifact MIT(https://github.com/S-Lab-System-Group/HeliosArtifact ). 데이터는 학술 이용을 권장한다. source SHA와 현재 재현 실행은 not found.

획득/재현(문서의 절차를 HTTPS clone으로 바꾼 제안, 실행하지 않음):

~~~sh
git clone https://github.com/S-Lab-System-Group/HeliosArtifact.git
cd HeliosArtifact
git clone https://github.com/S-Lab-System-Group/HeliosData.git
unzip HeliosData/data.zip -d ./
# 고정 Python 환경에서 requirements.txt를 확인·설치
cd analysis
python trace_parser.py
~~~

이후 analysis 노트북으로 원 trace 통계를 대조한다. framework에는 QSSF/CES 실험이 들어 있다. [쟁점] 네 클러스터별 CPU/GPU 업무와 작업 종류가 서로 다르다. 실제 예약 시작 약속과 요청 walltime의 완전한 쌍이 공개 필드에 있는지 not found. 따라서 확정적 상한의 데이터로 사용하지 않고 부하·작업길이·예측 일반화의 스트레스에 한정한다. 학습 자료에 미래 완료 상태를 노출하지 않는다. 연구팀 코드 MIT와 데이터 CC BY 권리를 분리한다.

### 2.4 S04 — 기존 자료의 데이터 결함: PWA/SWF (P1)

총론이 이미 제시한 PWA/JSSPP/Batsim은 중복이므로 라이브러리의 필수 메타데이터만 추가한다. PWA 공식 https://www.cs.huji.ac.il/labs/parallel/workload/ ; SWF 18열 설명 https://hpc-job-scheduling-repo.github.io/workloads/ ; Feitelson, Tsafrir & Krakov (2014), Journal of Parallel and Distributed Computing 74(10), 2967–2982, https://doi.org/10.1016/j.jpdc.2014.06.013 ; 저자 공개본 https://dants.github.io/papers/pwaexp-jpdc-2014.pdf . 원 trace별 권리·정확한 크기·직접 다운로드 체크섬 not found. JSSPP https://www.jsspp.org/workload/ 의 trace마다 별도 확인할 것.

[확립] SWF의 제출·대기·실행·요구자원·요청시간은 다른 열이다. [실증] 위 저자 공개본에서는 비정상 반복 제출(flurry)을 정제한 SDSC SP2 예시에서 이용률이 83.7%에서 83.5%로만 변했지만, 특정 10시간 flurry의 영향을 받은 모의 결과가 이후 5일간 달라지는 사례를 논의한다. [쟁점] 이 현상이 실제 물류의 발주 집중과 같지는 않다. 물류의 실제 생산 급증을 함부로 제거하면 안 된다. 원본·정제·bursty 별도 팔을 보존하고 원인/제거 목록을 제공한다. 이는 원 데이터가 곧 정답이라는 주장을 반증하는 근거이다.

## 3. 공개 스케줄러와 재현 코드: 구현 대조

### 3.1 S05 — DR_EVT (P0, 독립적인 스케줄러 차등시험)

LLNL, Discrete Resource Event Modeling and Multi-cluster Scheduling Simulator, 연구 소프트웨어(연도/동일 버전 peer-reviewed 논문 not found). 소스 https://github.com/LLNL/dr_evt ; 문서 https://dr-evt.readthedocs.io/en/latest/index.html ; MIT, LLNL-CODE-844050는 저장소 README 표기. 코드 총 LOC 및 release 파일 크기는 not found. CMake 빌드·Catch2 시험의 설명이 제공된다. 이 조사에서는 코드를 빌드하지 않았다.

[확립/구현 문서] 큐 순서와 보호 깊이를 독립적으로 설정할 수 있다. none은 막힌 선두를 건너뛰지 않는 순수 FCFS, easy는 선두 보호, conservative는 앞선 대기 작업의 연쇄 달력, hybrid는 R개의 예약을 보호. 별도 scan depth Q, horizon H_s, planning resolution이 있다. 시간 초과에 대해 실행시간 모드가 제한시간으로 cap될 수 있으므로 물류 비선점 초과 실험은 독립 실행부가 필요하다. 원문: https://dr-evt.readthedocs.io/en/latest/BACKFILLING_ALGORITHMS.html ; https://dr-evt.readthedocs.io/en/latest/user-guide/command-line.html ; https://dr-evt.readthedocs.io/en/latest/user-guide/SCHEDULER_LOOPS.html .

[관행] Lassen의 같은 입력 CSV로, 설치한 바이너리의 --help 및 정확한 source revision과 config를 확인한 뒤 다음 명령을 실행한다(설치 경로 예시, 실제 실행 안 함).

~~~sh
simulator lassen-756-01.csv --total_nodes 756 --priority_policy fcfs --backfill_policy none --outfile fifo.csv
simulator lassen-756-01.csv --total_nodes 756 --priority_policy fcfs --backfill_policy easy --outfile easy.csv
simulator lassen-756-01.csv --total_nodes 756 --priority_policy fcfs_conservative --backfill_policy conservative --outfile conservative.csv
simulator lassen-756-01.csv --total_nodes 756 --priority_policy fcfs --backfill_policy hybrid --reservation_depth 32 --outfile hybrid32.csv
~~~

R(보호 깊이)와 Q(검사 깊이)는 다르다. scan 수 제한, backfill 주기, 시간 격자, tie break, time_limit mode가 다르면 동일한 EASY라는 이름도 결과가 달라진다. 보수적 설정은 전 대기 작업을 원칙으로 보호하므로 우리 판에서는 이미 발행된 상류 약속 집합만을 대상으로 한다. DR_EVT의 none은 엄격 FIFO이고 우리 A팔은 기존 배차 순서라는 차이를 유지한다.

[실증/검증 결과, 작성자 문서이며 독립 재실행 아님]:

| 자료/조건 | 수치 | 재사용할 시험 및 한계 |
|---|---|---|
| Slurm 26.11.0-0rc2 native 비교, Lassen 2,000건, 756 용량, R=32/Q=64, 72시간 lookahead, 30초 backfill, 1초 계획 격자 | 공개 license-on 실행에서 2,000/2,000 시작·완료 일치; 다른 gated 실행은 2건의 시작 차이 | 동일 job ID의 시작/완료 비교; 교환 가능한 license 수량으로 모델링, 실 노드 식별 경쟁 제거. Slurm과 DR_EVT 일반 동치의 증거는 아님 |
| OpenPBS 23.06.06 native 라이브러리 비교 | 1초 예상 해제 그룹화 옵션에서는 2,000/2,000 일치, 기본 FCFS는 1,433건 차이 | 동일 시각/근접 시각 사건 처리를 독립 시험. 실제 물류 30초 그룹 규칙과 혼동 금지 |
| full conservative, huge_2000jobs.csv, 500 nodes, run_time_mode=limit, 10회 | deque 1.2346±0.0777초, circular 1.1845±0.0059초, Python reference 57.5219±0.3340초; 같은 일정 | 실행 속도와 정답 일치를 별도 평가. ±는 모집단 표준편차, 물류 예측 시간이 아님 |

각 행 출처: https://dr-evt.readthedocs.io/en/latest/user-guide/SLURM_VALIDATION.html ; https://dr-evt.readthedocs.io/en/latest/user-guide/OPENPBS_VALIDATION.html ; https://dr-evt.readthedocs.io/en/latest/dev/WAIT_QUEUES.html . 마지막 시험의 CPU/컴파일 조건은 원문을 함께 확인해야 한다. 이 수치는 예약 성공률이나 FIFO 대비 운송 경제성의 이득이 아니다.

[문서화된 실패/수정] Slurm과 비교하면서 (a) 작업 시작 후 다음 주기 tick을 건너뛰어 새롭게 검사 범위에 들어온 대기 작업이 늦게 시작하는 오류, (b) 실행 후보의 종료 경계와 보호 시점이 같을 때 수락 여부가 달라지는 오류를 보고·수정했다. main/backfill 사건 순서 차이도 남는다. OpenPBS에서는 예상 해제 시각의 그룹화가 실제 사건 시각과 분리된다는 점이 중요하다. 출처: 위 validation 및 https://dr-evt.readthedocs.io/en/latest/user-guide/REALISM_AND_GAPS.html . 이는 우리 엔진에서 완료→예약→배차 이벤트 순서, 종료 경계, 다음 30초 재검사를 고정해야 한다는 강한 테스트 근거이다.

[한계] 문서 검색 노출과 GitHub 공개 README를 확인했으나 일부 latest 페이지 직접 open은 cache miss였다. 문서와 public repo의 정확한 동일 SHA 및 native 비교 artifact 파일 전량은 not found. 이름만 같은 버전으로 실행하지 말고 실제 fixture/runner가 내려받아지는지 확인한다. DR_EVT의 Python 비교는 독립 구현 일치이지 독립 수학적 정답은 아니다. 공개 출력은 max_time 사용 시 지평 내 완료된 작업만 포함할 수 있다는 문서도 있으므로 원 submit tape와 left join하여 미시작/미완료를 보존할 것. 출력 문서의 원 repo 경로 https://github.com/LLNL/dr_evt/blob/main/docs/user-guide/output-traces.md (검색 노출 확인, 직접 파일 확인은 not found).

### 3.2 S06 — CQSim 및 Slurm 자체/포크 (P0~P1)

| 코드/저자·연도·venue | 획득·라이선스·규모 | 쓸 수 있는 것 | 결함/못 하는 것 |
|---|---|---|---|
| CQSim, Dongxu Ren, Wei Tang; Xu Yang, Yuping Fan, Zhiling Lan 지도, QSim 이후 2011~12 개발(저장소 README), 정식 해당 버전 논문 venue not found | https://github.com/SPEAR-UIC/CQSim ; MIT; src 및 data/InputFiles, example SWF; 파일 수/LOC not found | Python DES, SWF, 작업/노드/스케줄러 분리. README 예: python cqsim.py -j test.swf -n test.swf | 설치된 backfill 모드와 exact conservative 테스트 결과는 not found; trace 상태와 자원 수에 국한. 직접 실행 안 함 |
| SchedMD Slurm production source | https://github.com/SchedMD/slurm ; https://github.com/SchedMD/slurm/blob/master/README.md ; GNU GPL, COPYING 및 OpenSSL 예외 확인 필요; 고정 release 크기 not found | backfill.c, 예약 설정, 운영 구현과 비교; 공식 testsuite | node binding, preemption, gang, GRES, partition 등의 의미를 물류에서 그대로 가정 불가. 최신 master 고정 SHA not found |
| UBCCR Slurm Simulator, Simakov, DeLeon, Innus, Jones, White, Gallo, Patra & Furlani (2018), PMBS 2017, LNCS 10724 | https://ubccr-slurm-simulator.github.io/ ; https://github.com/ubccr-slurm-simulator/slurm_simulator (slurm-17-11_Sim); https://github.com/ubccr-slurm-simulator/slurm_sim_tools (v1.0); Slurm GPL, toolkit 권리/크기 not found | 실제 Slurm 수정판으로 historical/synthetic trace, parameter sweep. 논문에서 8,000코어 이질 클러스터 약 100배 가속(20일 약 5시간) 사례 | 공식 페이지가 오래된 17.11 버전임을 경고. 가속된 backfill 자체가 조기 시작을 바꿀 수 있어 논문에서 실제 시간 스케일 보정. 최신 Slurm 동치/물류 성능 아님 |

출처: 각 저장소 README, Simakov 등 논문 https://doi.org/10.1007/978-3-319-72971-8_10 및 저자 PDF https://www.dcs.warwick.ac.uk/pmbs/pmbs17/PMBS/papers/paper12.pdf (첫 페이지 screenshot 확인). Slurm 소스 위치 https://github.com/SchedMD/slurm/blob/master/src/plugins/sched/backfill/backfill.c ; 공식 동작 https://slurm.schedmd.com/sched_config.html ; 관리자 예약 https://slurm.schedmd.com/reservations.html . 두 공식 seed 페이지 직접 열람함. backfill은 높은 우선순위의 예상 시작을 고려하고, advance reservation은 사용자/계정 등에 특정 시간·자원을 할당한다. 예상 시작과 이미 발행한 상류 투어 약속은 구별해야 한다. Slurm 공식 테스트를 자동차 법규 검증으로 해석하지 않는다.

### 3.3 신규 수치가 의미하는 바: FIFO 이득·실패·제한

비교의 재현 최소 앵커로 총론에 이미 있던 seed 논문의 일부만 다시 확인했다. Don Harl C. Malabanan, “Backfilling explains most scheduling gains, while prediction benefits are Trace-Dependent”, Array, 101374, 2026년 12월 권호 표기(조사일보다 이후 권호이나 검색에 온라인 원고가 노출됨), https://doi.org/10.1016/j.array.2026.101374 ; https://www.sciencedirect.com/science/article/pii/S2590005626006971 . 직접 open은 cache miss; 아래는 검색에 노출된 표 일부이며 전체 재현/원본 코드/정확한 권리 조건은 not found. 원시 GPU 자료 https://github.com/alibaba/alibaba-lingjun-dataset-2023 ; 독립 Helios는 §2.3.

| Alibaba 축소 호스트 수 | FIFO 평균 JCT(분) | Backfill_FIFO 평균 JCT(분) | 단순 평균의 감소율(계산) |
|---:|---:|---:|---:|
| 615 | 133.75 | 133.75 | 0% |
| 100 | 276.37 | 177.76 | 약 35.68% |
| 64 | 5994.61 | 670.76 | 약 88.81% |

JCT_j=C_j-r_j [분], 평균 분모는 해당 실험의 job 수, 감소율 100(1-mean JCT_B/mean JCT_A). 보고된 64 host bootstrap 평균 대비는 -3134.5분, 95% CI [-5589.8,-484.1]로 단순 표 평균차(-5323.85분)와 다른 통계량이다. 출처: 동일 seed 논문. [실증/쟁점] 실제 scale에서는 차이 0, 인위적으로 심한 경쟁에서 효과가 큼. Backfill_FIFO가 발행된 모든 개별 약속을 지켰는지, 29대 자동차 효과 및 비용/OTIF 환산계수는 not found. 표 수치 재계산은 산술이며 raw trace 재생 아님.

실패에 관한 최소 재현 목표(총론에 있던 수치를 전부 다시 싣지 않고 해당 fixture의 원자료만 지시):

| 실험 | 이미 문서화된 실패 또는 쟁점 | 재현할 수 있는 자원 |
|---|---|---|
| 시간추정의 체계적 과대편향 | Tsafrir, Etsion & Feitelson (2007), IEEE TPDS 18(6), Table 10의 요청시간 2배 X2에서 SDSC stall time 91→137분 및 밀림 비율 7.2→11%. 미래 예상 시작이 밀린 지표이지 외부 계약 위반율이 아님. | https://dants.github.io/papers/Pred07TPDS.pdf ; https://doi.org/10.1109/TPDS.2007.70606 ; PWA 또는 S01/S02의 별도 유사 실험 |
| 과대 상한의 비단조 효과 | Feitelson & Mu'alem Weil (1998), IPPS/SPDP, KTH Table 3에서 EASY 평균 bounded slowdown: 완전 추정 62, 과대 허용계수 11에서 51, 실제 사용자 추정 81. 실제 사용자의 분포가 균일 합성과 다르다. | https://www.cs.umd.edu/~hollings/cs818z/s99/papers/feitelson.pdf |
| 보호 깊이 제한 및 상호간섭 | DR_EVT hybrid R=1과 R>1 및 Q의 독립 설정, R/H 밖에는 약속이 없음; Slurm 공식 설명의 여러 partition 예약 가능성; Srinivasan 등(2002), JSSPP selective reservation 실험 | https://dr-evt.readthedocs.io/en/latest/BACKFILLING_ALGORITHMS.html ; https://slurm.schedmd.com/sched_config.html ; https://www.mcs.anl.gov/~kettimut/publications/jsspp02.pdf |
| 비선점 실제 초과 | 공개 HPC 문서의 실행시간 cap은 실제 트럭에 적용 불가. 실제 트럭 예상시간을 넘겼을 때 위반율의 공개 공통 데이터 not found | S01/S02의 요청/실제 관계로 오차 변환 실험, 우리 내부 데이터로 직접 검증 |

[제안] FIFO gain을 평가하는 코드와 promise 보호를 평가하는 코드가 서로 독립이어야 한다. 보호를 안 하는 순서 최적화도 평균 JCT를 낮출 수 있다. 모든 약속을 지키면서 평균 경제성이 향상되었는지는 별개의 주장이다. 반대로 시간 상한을 부풀려 보호율을 좋게 보이는 정책도 생산 운행과 신규 막힘을 악화시킬 수 있다. 이 때문에 다음 장의 물리 검사와 L층 장부가 필요하다.

## 4. 물류의 독립적인 가능성 검사기 및 벤치마크

### 4.1 F01 — 3L-VRPTW + 축중 인스턴스 (P0)

Corinna Krebs, Jan Fabian Ehmke, Henriette Koch, 2020, Otto-von-Guericke Universität Magdeburg 데이터셋, “Instances for combined 3D Loading and Vehicle Routing Problems”: https://doi.org/10.24352/UB.OVGU-2020-139 ; https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0/full . CC BY-SA 4.0, Overview.zip 1.51MB, 고객 수 20/60/100, 품목 수 200/400, 품목 유형 3/10/100. 설명에 시간창, 적재 용량, 축중, 취약성, 적재 지지 강도 포함. 대응 논문 Krebs, Ehmke & Koch, “Advanced loading constraints for 3D vehicle routing problems”, OR Spectrum(온라인 2021), https://doi.org/10.1007/s00291-021-00645-w (600 인스턴스 보고). DOI의 정확한 권호와 raw 파일 전수 검사는 not found.

별도 축중 세트: Krebs & Ehmke (2021), “Instances for the Axle Weight Constraint in Combined Vehicle Routing and 3D Loading Problems”, Magdeburg, https://doi.org/10.24352/UB.OVGU-2021-023 ; https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474/full ; CC BY 4.0. Semi-Truck_Trailer_2021.zip 241.33KB, Gendreau_et_al_2006.zip 65.26KB(원 자료 페이지 https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474 ). 고객 30/60/90/120, 품목 200/400, 유형 10/100. 논문 Krebs & Ehmke (2021), EURO Journal on Transportation and Logistics 10, 100043, https://doi.org/10.1016/j.ejtl.2021.100043 . 기존 Gendreau 세트에 없던 축중 정보를 실차 파라미터에 근거하여 추가하였다. 논문 초록은 각 배치 단계에서 축중을 다시 확인할 필요를 명시한다.

[검증 가능] 박스별 치수·질량·위치·정차별 하차의 축하중·접근성·지지 안정성, 시간창. [제한/결함] 통상의 depot 출고형 정적 벤치마크이며 임의의 mixed pickup/delivery, 트랙터 교체/운전자 이력, 도크 장애, 지연 재계획 및 실제 물류 비용은 별도로 추가해야 한다. 원 데이터에 없는 실차 모델별 구동축·조향축 한계나 하중 안전계수는 not found. 서로 다른 CC BY와 CC BY-SA 파생 자료의 권리 표시를 유지한다. 다운로드 ZIP 단위 원본과 수정된 fixture를 분리하고 SHA256을 기록한다.

### 4.2 F02 — SolutionValidator / Visualizer (P0, 독립 검사기)

Corinna Krebs & Jan Fabian Ehmke (2023), “Solution validator and visualizer for (combined) vehicle routing and container loading problems”, Annals of Operations Research 326, 561–579, https://doi.org/10.1007/s10479-023-05238-0 . 소스 https://github.com/CorinnaKrebs/SolutionValidator (GPL-3.0 표시), https://github.com/CorinnaKrebs/Visualizer (별도 라이선스 상세 not found); 인스턴스 https://github.com/CorinnaKrebs/Instances ; 해 https://github.com/CorinnaKrebs/Results ; BKS https://github.com/CorinnaKrebs/BestKnownResults .

[확립] 독립적인 instance, constraint set, solution을 입력으로 받아 route/packing feasibility를 검사한다. 차량별 정차 순서와 각 박스 위치가 필요하며 논문 §4.2는 투어 각 단계의 제약 검사를 명시한다. Java 11/C++11 이상(README), 예제 Input/Instances/Krebs_Ehmke_Koch_2020/001_n020_m200_bt3.txt, Input/Constraint_Sets/P1.txt 및 Input/PackPlan/001_n020_m200_bt3_P1_1.txt. 코드 크기, Visualizer의 별도 라이선스, 전 example 실행 결과 not found. 출처 https://github.com/CorinnaKrebs/SolutionValidator 및 위 논문.

[관행] solver가 낸 해를 solver 자체로만 평가하지 말고 독립 검사기로 재확인한다. 예제부터 실행하고 결과 JSON/종료 코드/원인 위치를 보존한다. 기존 판과 연결할 때 기존 물리 판단을 바꾸지 않고 오프라인 비교부터 한다. GPL 코드를 제품에 통합하기 전에 라이선스 의무를 검토하고 별도 검증 프로세스로 평가한다(별도 프로세스 자체가 법적 의무를 자동 면제하는 것은 아님).

[한계] 논문 명시 범위는 주로 단일 depot, 동질 차량, 비분할 배송 및 선택적 시간창이다. 활성 constraint file에 포함된 항목만 검사한다. 따라서 constraint off로 만든 통과를 정답으로 쓰면 안 된다. 혼합 픽업, 독립 트랙터·트레일러, 운전자 duty, 비확정 도크는 별도 oracle이 필요. 예제 정답을 바탕으로 한 박스 위치만 옮기거나 하차 순서만 바꾸는 음성 fixture를 만들고 각 위반을 검사한다.

### 4.3 F03 — pickup and delivery with trailers (P1)

Michael Drexl (2020 온라인/2021 권호), Central European Journal of Operations Research 29, 1115–1162, “On the one-to-one pickup-and-delivery problem with time windows and trailers”, https://doi.org/10.1007/s10100-020-00690-w ; 직접 열람 https://link.springer.com/article/10.1007/s10100-020-00690-w .

[확립] 논문은 Li & Lim PDPTW를 기반으로 정차 접근 제한, 주차 가능한 트레일러, 픽업→배송의 비대체 화물 및 시간창을 포함한다. 원 Li & Lim은 100/200/400/600/800/1000 task location 규모(약 50~500 요청)이다. 원본 획득 경로는 논문에 인용된 https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ (현재 파일 직접 열람 not found). Drexl 수정 인스턴스의 다운로드 아카이브·크기·라이선스·solver source는 not found; 논문 공개만으로 데이터를 임의로 재배포하지 않는다.

[실증] 정차 삽입의 정확한 상각 상수시간 검사(전처리 조건 있음)가 선형 검사 대비 해당 논문 실험에서 9~142배, 평균 38배 빠르다고 보고(§5.2, Table 2). 이는 계산시간 비율이지 비용 또는 운행 개선이 아니다. [결함/제약] 트레일러 필요 없는 벤치마크가 존재한다는 저자 지적이 특히 중요하다. 저자의 생성법은 단독 lorry 고정비를 인위적으로 1000으로 두고 trailer capacity를 lorry의 150%로 설정하여 trailer 사용을 유도한다. Euclidean 시간/비용, trailer 연결 여부별 동일 주행비를 가정한다. 이 수치는 원 논문 인스턴스의 설정이지 TAKT 경제·차량 용량 보정값이 아니다. 대조 시험에 트레일러를 빼도 같은 답이 나오는 사례와 실제 필수인 사례를 모두 넣는다.

### 4.4 F04 — VeRoLog Solver Challenge 2014 / Swap-Body VRP (P0~P1)

EURO VeRoLog, PTV 협업 VSC 2014, https://verolog.euro-online.org/verolog-solver-challenge/ ; 2014 대회 결과 https://www.euro-online.org/websites/verolog/verolog-solver-challenge-2014/ ; KU Leuven CODeS benchmark https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ .

[확립] benchmark 제공 페이지에 대회 인스턴스 ZIP 38Mb, 새로운 세트 53Mb, compact 형식 0.3Mb(표기 단위 그대로), 대회 해 ZIP 70Kb, 새 해 350Kb가 있다. solution/instance format 문서 및 결과 랭킹도 제공된다. 검사기/visualizer는 benchmark 홈에서 Resources로 안내되며 실제 바이너리·소스·라이선스·실행 결과 not found. 대회 원 데이터·해·코드 재배포 명시 라이선스 not found. 다운로드 링크 존재만 확인했고 ZIP 검증하지 않았다.

[검증] swap-body를 쓰는 운행과 쓰지 않는 운행, 교환/주차 위치, 시간·이동 제약을 독립적으로 대조. 예로 결과 목록의 small_all_with, small_all_without, small_normal(각각 다른 인스턴스), final_random 등 https://benchmark.gent.cs.kuleuven.be/sbvrp/en/results/instance_group/1 . 이들은 자원 접근성과 단위 분리의 반례에 유용하지만 서로 다른 인스턴스 비용을 같은 외생 수요 정책 비교라고 부르지 않는다. [한계] swap-body는 우리 세미트레일러와 동일 형상이 아니고 benchmark의 cost/route 최적화는 동적 보호 약속/실제 duty 이력을 대체하지 않는다.

### 4.5 F05 — Renault ROADEF/EURO 2022 Trucks Loading (P0)

Alain Nguyen, Mohamed-Amine Khatouf, Christian Serrano(2022), Renault Group/ROADEF/EURO, Truck loading specification v1.6, 2022-08-29. 원 규칙 https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf ; 주최자 데이터/검사기 https://roadef.org/challenge/2022/en/instances.php ; 코드/문서 https://github.com/renault-iaa/challenge-roadef-2022 .

[확립] 문제 규칙은 부품 포장단위/stack/truck 제약과 사전 계획된 트럭 및 더 비싼 추가 트럭을 이용하여 납기창을 만족시키면서 사용 차량 비용 및 조기 입고 재고 비용을 줄이는 문제를 정의한다. 규칙 소개의 대형 사례 한도는 최대 260,000 items, 5,000 planned trucks, 7주 지평; 품목 납기창은 1~5일. 이는 게임 계수/표본 수가 아닌 문제 명세이다. 공식 A/B/C1~C3/X1~X5 ZIP, checker, visualizer 다운로드 제공. checker.sh/bat(Java 필요)로 실행하며 visualizer는 Windows 전용이라고 README가 명시한다. visualizer archive에는 toy instance/해가 있다는 공식 페이지 설명. ZIP 크기·전체 인스턴스 개수·checker 소스 권리·데이터 라이선스는 not found. checker 실행 및 PDF screenshot은 cache miss/미실행(규칙 PDF 본문 텍스트는 읽음). 재배포 전 주최자 권리 확인.

[관행] input_parameters.csv, input_items.csv, input_trucks.csv → output_items.csv, output_stacks.csv, output_trucks.csv 형태로 대회가 실행 파일 입출력을 고정한다(qualification 문서 https://roadef.org/challenge/2022/en/qualification.php ). TAKT에 옮길 것은 이 독립 검사 구조이지 비용 목적함수나 extra truck 허용이 아니다.

[검증 가능] 부품 포장 치수, 중량, stackability 및 배정된 planned truck의 납기창, 적재 실행 불가능 해의 판별. [한계] 대회의 계획된 운송편은 트럭의 동적 재배차·운전자 잔여시간과 다르다. 별도 트랙터/트레일러 실측 분리, 도크 예약, 비선점 초과, 공급→생산→조립 정지 및 실제 게임 비용/OTIF는 not found. 대회에서 extra trucks를 쓰는 해를 29대 게임에서 허용하면 비교가 깨진다. 시험 F에서는 원 대회 목적을 그대로 검증하고 L에서는 29대와 기존 장부를 동결한다.

## 5. 주행·정차 소요시간 실제 관측

### 5.1 T01 — DT-CARGO (P0)

Georg Balke & Lennart Adenaw (2023), Data in Brief 48, 109246, “Heavy commercial vehicles' mobility: Dataset of trucks' anonymized recorded driving and operation (DT-CARGO)”. https://doi.org/10.1016/j.dib.2023.109246 ; 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; 데이터 v1 https://doi.org/10.5281/zenodo.7599687 (dt_cargo.zip 5.7GB, MD5 6d04f09dd018e802b85f04e1b324959b); 2025-07-25 공개 기록(Anna Paper 공동 데이터 저자 추가) https://zenodo.org/records/16411298 (9.7GB, MD5 bc8899b026b2e2e427abbd635c4b173f). 후자 직접 open은 HTTP 429, 검색 메타데이터 확인. 데이터/시각화 https://github.com/TUMFTM/dt-cargo ; LICENSE 파일 GitHub로 읽음: ODC Open Database License(ODbL), https://github.com/TUMFTM/dt-cargo/blob/main/LICENSE . 논문 자체 CC BY 4.0; Zenodo 각 ZIP의 별도 rights 필드 확인은 not found. ODbL의 데이터베이스 관련 의무 및 코드/콘텐츠 권리 범위를 별도로 확인해야 한다.

[실증] 논문은 독일 4개 운송 fleet의 N3 차량 54대, 약 126만 km, 10Hz, 7개월 수집을 기술한다. Zenodo 설명은 12개월이라고 적혀 있어 기간 표현이 상충한다. 2023 원 논문의 수집 방법과 사용 버전의 실제 start/stop 범위를 기준으로 감사하며 둘을 임의로 맞추지 않는다. 위치 좌표는 익명화 과정에서 제거되며 의미적 장소 분류와 거리 등으로 대체된다. 출처 위 논문/데이터/README.

| 필드 | 단위 | 우리 판에 쓰는 방법 |
|---|---|---|
| fleet.csv vehicle_id, fleet_test_id, gross_vehicle_weight, total_mass_with_trailer, axle_class | ID, 질량은 kg(README에서 GVWR 단위 칸은 '-'로 표시되어 원자료 확인 필요) | 차량 유형별 분포·총중량 등급; 개별 trailer ID/실제 적재 질량 아님 |
| tracks.csv track_id, vehicle_id, tour_id, start_time, stop_time, distance | ID, timestamptz, m | 구간/투어 grouping, 관측 주행 구간 길이 및 다음 구간까지 공백 |
| track_gap, avg_speed, n_signal_loss, d_signal_loss, r_signal_loss, avg_hdop | m, m/s, 개수, m, 비율, m | 위치 신호 누락/품질 필터, 거리-시간 상관 |
| home_base, rest_area, service_area_fuel, industrial_area 등 | boolean | 정차 유형의 불완전한 proxy. 실제 상하차/법정휴식 ground truth 아님 |
| speed/{vehicle_id}/{track_id}.csv | 10Hz 속도 표본, m/s, epoch 초 | 틱 단위 주행 상태 변환; 실제 좌표/차선·도크 식별 불가 |

출처: https://github.com/TUMFTM/dt-cargo 의 데이터 사전. [제안] 먼저 repo input/public과 노트북/conda environment.yml을 확인해 메타데이터로 작은 표본을 만든 뒤 ZIP을 획득한다. 논문/README의 예제 속도 자료로 파서를 검증하고, 전체 표본 통계는 별도 실행으로 산출한다. raw를 다운받지 않아 실제 p50/p90/p95, 누락률, 차량별 유효 표본수는 not found.

[쟁점/결함] end point가 industrial_area라는 것만으로 픽업/하차 도크 여부를 알 수 없고 GPS off/신호 손실과 실제 장시간 정지를 혼동할 수 있다. 차량별 관측을 나누어 검증하고 알려진 동시 데이터 누락·track gap을 구분한다. 단순 총주행시간 분포를 상류 tour 전체 (준비·이동·대기·상하차·휴식·복구) 분포로 쓰지 않는다. 공개 독일 차량 자료라는 이유로 Leipzig 특정 공급업체의 도크 운영값이라 간주하지 않는다.

### 5.2 T02 — BTS FMI (P2)

미국 Bureau of Transportation Statistics / ATRI, Freight Mobility Initiative, https://www.bts.gov/freight-mobility-initiative ; 2024 County-to-county truck travel times experimental 데이터 https://catalog.data.gov/dataset/bts-atri-freight-mobility-initiative-county-to-county-truck-travel-times-2024-experimental . [확립] 약 30만 트랙터 표본의 GPS를 이용한 county pair별 25/50/75 분위수의 실험 통계, 2024년 연간 데이터의 CSV/JSON/XML 배포. 공개 aggregate 파일 크기와 명시 재배포 라이선스는 not found; 원 GPS의 공개 다운로드 역시 not found. [제안] 미국 Spartanburg 판에서 큰 이동 시간 분포/순위의 외부 감도 확인에만 쓴다. 95/99 분위수는 이 3개 분위수만으로 식별할 수 없다. 원 시간대/개별 투어·공장 서비스·운전자 상태·예측값이 없으므로 Leipzig tour 상한 보정에는 부적합. 실험 통계라는 표기를 유지한다.

## 6. 검증식과 벤치마크 입력 계약

이 장의 수식은 공개 자료를 우리 회귀시험으로 연결하는 [제안/유도]이다. 특정 논문의 공식이라고 주장하지 않는다. 설계 배경: Slurm scheduling/reservations https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/reservations.html ; 경로·물리 정답 검사 https://doi.org/10.1007/s10479-023-05238-0 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; trailer 삽입 검사 https://doi.org/10.1007/s10100-020-00690-w .

### 6.1 약속의 정답은 count가 아니라 달력의 witness

t: 현재 틱, r_j: 외생 요청 j의 release, P_j^0: 최초 공표한 최신 허용 시작 틱(고정), S_j: 실제 첫 투어 출발, X(t): 트랙터·트레일러·운전자·화물·도크의 현재 상태, C_r(u): 시각 u의 자원 r 용량(개수), I_{jr}(u): 계획 j의 자원 r 점유(개수). 예약, 운행은 종료 제외 구간 [start,end). 최소재고 가드는 품목 단위의 수량 조건, 도크 appointment는 도크 하나의 시간 조건이다. 보호 시작은 위치·연결·잔여 duty·화물 가용 및 이후 경로를 만족하는 공동 할당이다. 기존 개념 출처는 총론 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X003/webgpt.md .

동질 HPC 회귀시험에서 후보의 요구 n_j(노드 수), 상한 d_j(틱), 다른 점유량 L(u)(노드 수)일 때:

$$e_j=\min\{s\ge\max(t,r_j):\forall u\in[s,s+d_j),\ L(u)+n_j\le C(u)\}.$$

계획이 없는 경우 e_j=+∞. 물류 자원 r 및 허용 조합 a의 경로 상태 전이가 포함된 실행 가능 집합을 F_j(s,a;X)라 놓으면

$$e_j(X)=\min_{s,a}\{s\ge\max(t,r_j):F_j(s,a;X)=1\}.$$

동시 보호 집합 J_P에 대해서는 각각의 e_j가 P_j^0 이하라는 검사만으로 부족하다(동일 trailer를 여러 약속에 중복 할당할 수 있음). 하나의 공동 witness W가 있어야 한다.

$$G(X,J_P)=\mathbf1\{\exists W:\ s_j\le P_j^0,\ F_j(s_j,a_j;X,W)=1\ \forall j\in J_P,\ \sum_j I_{jr}(u)\le C_r(u)\ \forall r,u\}.$$

백필 삽입 이전 G=1이면 삽입 후에도 G=1인 경우에만 허용한다. G=0 상태에서 약속을 뒤로 덮어써서 G를 1로 만들지 않는다. 작은 경우 모든 틱/조합 열거 oracle과 빠른 달력 검사기를 비교한다. 두 구현에서 사용한 시간 경계와 제약 정의가 동일할 때만 결과를 비교할 수 있다.

### 6.2 정차별 적재와 법적 잔여

정차 k의 화물 i별 픽업 p_{ki}, 배송 d_{ki}, 정차 후 수량 q_{ki}:

$$q_{ki}=q_{k-1,i}+p_{ki}-d_{ki}\ge0,\quad M_k=\sum_i m_iq_{ki},\quad V_k=\sum_i v_iq_{ki}.$$

m_i[kg/단위], v_i[m³/단위], M_k[kg], V_k[m³]. 차량 최대 질량·부피 이내여도 실제 packing, 지지, 접근, 축중 검사를 통과해야 한다. 두 지지점 단순화의 독립 정적 oracle:

$$R_B/g=\frac{m_0x_0+\sum_{i\in L_k}m_ix_i}{\ell},\quad R_A/g=m_0+\sum_{i\in L_k}m_i-R_B/g.$$

m_0[kg]는 공차 trailer 질량, x_0,x_i,ℓ[m]는 앞 지지점 기준 중심과 지지 간격, R_A,R_B[N], g[m/s²]. R/g[kg]는 질량 환산 반력이다. 트랙터 자체 질량과 축군 분배는 별도 모델; 2지점 반력은 전체 실제 법정 축값이 아니다. 각 stop에서 실제 남은 L_k에 대해 다시 계산한다. 참고: Krebs & Ehmke 2021 https://doi.org/10.1016/j.ejtl.2021.100043 .

정차 도착 a_k, 서비스 시작 b_k, 종료 c_k [틱], 운행 τ, 법정 중단 z, 도크 가용 u, 시간창 [l_k,h_k], 서비스 길이 w_k:

$$a_k=c_{k-1}+\tau_k+z_k,\quad b_k=\max(a_k,l_k,u_k),\quad c_k=b_k+w_k.$$

서비스 시작 또는 종료 중 해당 벤치마크 정의에 맞춰 h_k와 비교한다. duty 검사: 현재 연속운전 d_c, 일 운전 d_d, 기존 판 한계 540/1080틱이라면 바로 다음 구간의 최대 운전가능 길이는 max(0,min(540-d_c,1080-d_d)). 법정 휴식·주간 규칙·기타 기존 제약은 원 상태기계에 위임한다. 휴식/상하차/대기를 동일 처리하지 않으며 예측 초과로 운전자 휴식 생략을 허용하지 않는다. 내부 판 설정 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 법령 https://eur-lex.europa.eu/eli/reg/2006/561/oj . 실제 판의 전체 법적 코드 범위·차량별 축중 기준 not found. 독립 trailer 풀을 새로 구현했는지도 확인하지 못했으므로 없는 기능에 대해 검증 완료라고 하지 않는다.

### 6.3 시간오차의 측정, 분위수와 예약 여유

S01/S02에서는 제출시점 requested 또는 과거 기반 예측 \hat D, 실제 D를 구별한다. T01은 주행 관측만으로 예측치가 없으므로 과거 데이터에서 만든 predictor의 평가 결과만 오차라 부른다. TUM 데이터 사전 https://github.com/TUMFTM/dt-cargo ; Kestrel 변수 https://data.openei.org/submissions/8643 .

$$e_i=D_i-\hat D_i,\quad B=\frac1N\sum_i e_i,\quad MAE=\frac1N\sum_i|e_i|,\quad RMSE=\sqrt{\frac1N\sum_i e_i^2}.$$

D,\hat D,e,B,MAE,RMSE 단위 틱 또는 초(한 실험 내 동일). N은 사전 정의된 예측·관측쌍 수, 취소/누락/종료 제한은 별도 수량. B>0은 과소예측. 상대오차는 D_i>0인 사례에 대해 (D_i-\hat D_i)/D_i, 분모를 명시한다. running 투어의 elapsed e에서 잔여시간은 D-e | D>e 및 현재 X(t)에 조건부로 산정하며 이미 지나간 예측 종료로 자원을 해제하지 않는다.

Calibration set의 일방향 잔차를 오름차순 e_(1)...e_(n)으로 정렬하고 다음을 후보 상한으로 사용한다.

$$k=\lceil(n+1)(1-\alpha)\rceil,\quad U(x)=\max(0,\hat D(x)+e_{(k)}).$$

k>n이면 유한 잔차 기반 상한이 없음(+∞)으로 처리. 이 구성의 교환가능성 아래 한계는 conformal 예측의 표준 순위 논리에 따른다(참고 Romano, Patterson & Candès, 2019, NeurIPS, https://proceedings.neurips.cc/paper_files/paper/2019/hash/5103c3584b063c431bd1268e9b5e76fb-Abstract.html ; 기존 총론의 통계 근거). 분포이동/공통 교통 정체/선택된 백필 후보만 관측하는 상황에서는 조건부 보장을 주장하지 않는다. 분포가 달라지면 block 단위 재보정 및 held-out 실측을 한다. 운송시간 변동 상한, 실제 α, 각 공장/시간대 충분 표본 수는 not found. 초기 α∈{0.10,0.05,0.01}는 설계 stress 값일 뿐 현실 관측값이 아니다.

점유 뒤 필요한 재배치·연결·법정 휴식·적재 준비시간 K(x) [틱]를 따로 모델링하면 같은 자원으로 다음 약속을 보호하는 충분조건은

$$t+U(x)+K(x)\le P_j^0.$$

여러 경쟁 자원에서는 G로 검사. K 자체도 불확실하면 joint duration U_total 또는 K의 상한을 사용한다. 여러 위험 사건에 개별 α_l을 할당할 경우 합집합 부등식:

$$\Pr(\exists l:\ D_l>U_l)\le\sum_l\Pr(D_l>U_l)\le\sum_l\alpha_l.$$

독립 가정은 필요 없지만 각 한계가 실제 적용 분포에서 성립해야 한다. 이것은 실행 지연의 모든 원인을 모델링한 경우에만 예약 위험의 상계로 사용할 수 있다. 계획상의 안정성은 실제 unbounded nonpreemptive 운행을 무조건 보장하지 못한다. 지연·고장·새 도크 불가 시 원약속과 위반 이유 유지, 미시작 보호 투어 우선 복구, 기존 legal route checker와 승인된 대체 자원만 이용, 새 발행은 별도 version; 기존 원마감은 불변.

검증 커버리지 $\widehat c=N^{-1}\sum \mathbf1(D_i\le U_i)$, 여유의 평균 $\overline{U-\hat D}$ [틱], 일방향 위반 초과량 평균 $\sum(D_i-U_i)_+/N$ [틱]. 오차/커버리지와 실제 약속 위반을 별개로 낸다. seed/차량/날짜 block별 분모 및 신뢰구간을 공개한다.

## 7. 새로운 29대 회귀 fixture: 데이터 라이브러리의 최소 반례

총론의 20개 합성 조합을 반복하지 않고, 별도 두 개의 상류 약속과 종료 후 준비시간을 갖는 작은 고정 사례를 만들었다. 아래 값은 외부 실측이나 실제 게임판 수치가 아닌 [합성]이다. 기준 논리는 S05 DR_EVT의 reservation depth 구분과 F01/F03의 분리 검증이다. https://dr-evt.readthedocs.io/en/latest/BACKFILLING_ALGORITHMS.html ; https://doi.org/10.1007/s10100-020-00690-w .

### 7.1 입력과 정답 정의

29개 tractor 중 T02~T28은 다른 기존 실행으로 [0,20) 동안 점유. T00/T01은 각각 자신의 driver와 보호 투어에 호환되는 trailer를 가지고 있다. 대체 조합 없음. 보호 투어 P0/P1는 각각 6/8틱에서 release되어 그 틱에 시작해야 한다. T00/T01은 서로 교환 불가. 백필 후보의 우선순위는 각 차량에서 X가 Y보다 높고 0틱에 1회만 검사한다. 백필 완료 후 다음 상류 준비에 1틱이 필요하다. 실제 D=예측 D+오차, 최저 1틱. 보호 투어 시작은 max(약속, 실제 백필 종료+준비); 유휴일 때 정확히 약속에서 시작. 일반 후보를 뒤에 재시도하는 완전한 DES가 아닌 한 번의 배차 결정의 oracle이다.

| truck | P^0(틱) | X 후보 예측 점유(틱) | Y 후보 예측 점유(틱) | 종료 뒤 준비(틱) |
|---|---:|---:|---:|---:|
| T00 | 6 | X0=7 | Y0=4 | 1 |
| T01 | 8 | X1=10 | Y1=6 | 1 |

A=무예약(각 차량 첫 후보), B=첫 약속 P0 보호, C=두 약속 보호. 보호 대상에서는 \hat D + margin + 1 ≤ P^0인 후보만 수락. 오차와 margin은 모든 팔에 동일하다. work는 min(P_i^0,D_i)의 합 [트럭-틱], 상류 마감까지 다른 후보가 점유한 시간의 제한된 proxy이며 비용·실제 생산·유용 운송량이 아니다. 미선택 후보의 지평 이후 실행 결과는 이 fixture 범위 밖이다. 이 합성 fixture에서는 물리 및 duty 적합성을 상수 true로 두었으므로 이에 대한 검증은 §7.3에서 별도 수행한다.

### 7.2 이번 채팅에서 계산 실행한 결과

| stress | 팔 | 수락 후보 | 실제 상류 시작(틱) | 공통 miss | 마감 이전 후보 점유 합(트럭-틱) |
|---|---|---|---|---:|---:|
| 정확 | A | X0, X1 | 8, 11 | 2/2 | 14 |
| 정확 | B | Y0, X1 | 6, 11 | 1/2 | 12 |
| 정확 | C | Y0, Y1 | 6, 8 | 0/2 | 10 |
| 과소추정 | A | X0, X1 | 11, 14 | 2/2 | 14 |
| 과소추정 | B | Y0, X1 | 8, 14 | 2/2 | 14 |
| 과소추정 | C | Y0, Y1 | 8, 10 | 2/2 | 14 |
| 보수 여유 | A | X0, X1 | 11, 14 | 2/2 | 14 |
| 보수 여유 | B | -, X1 | 6, 14 | 1/2 | 8 |
| 보수 여유 | C | -, - | 6, 8 | 0/2 | 0 |
| 과대추정 | A | X0, X1 | 8, 11 | 2/2 | 14 |
| 과대추정 | B | -, X1 | 6, 11 | 1/2 | 8 |
| 과대추정 | C | -, - | 6, 8 | 0/2 | 0 |
| 여유 초과 | A | X0, X1 | 13, 16 | 2/2 | 14 |
| 여유 초과 | B | -, X1 | 6, 16 | 1/2 | 8 |
| 여유 초과 | C | -, - | 6, 8 | 0/2 | 0 |

[해석] 정확 예측에서 B는 첫 약속만 지키고 C는 두 약속을 지킨다. margin=0인 +3 초과에서는 C도 실패한다. margin=3이면 실제 +3에서는 두 보호가 가능하나 아예 후보를 수락하지 않아 work가 0이 된다. margin=3 과대추정에서도 같은 유휴 효과가 나타난다. 여유가 실제 오차의 상한을 보장하지 못할 때는 다른 사례에서 수락 후보가 남아 있으면 여전히 지연 가능하며, 이번 fixture에서 C가 모든 후보를 거절한 것이 모든 오차에 대한 보장은 아니다. 이 결과만으로 실제 29대 경제성/OTIF를 판정할 수 없다.

같은 입력을 재현할 수 있는 표준 Python 코드(위 결과는 채팅의 동일 알고리즘 JavaScript 계산으로 생성, 이 Python 자체는 미실행):

~~~python
def trial(mode, err, margin):
    promises = [6, 8]
    options = [[("X0", 7), ("Y0", 4)], [("X1", 10), ("Y1", 6)]]
    starts, chosen, work = [], [], 0
    for i, (p, candidates) in enumerate(zip(promises, options)):
        protected = mode == "C" or (mode == "B" and i == 0)
        selected = next(((name, dur) for name, dur in candidates
                         if not protected or dur + margin + 1 <= p), None)
        actual = max(1, selected[1] + err) if selected else 0
        starts.append(max(p, actual + 1 if selected else 0))
        chosen.append(selected[0] if selected else "-")
        work += min(p, actual)
    return chosen, starts, sum(s > p for s, p in zip(starts, promises)), work

for tag, err, margin in [("exact",0,0),("under",3,0),
                         ("margin",3,3),("over",0,3),("beyond",5,3)]:
    for m in ["A","B","C"]:
        print(tag, m, trial(m, err, margin))
~~~

### 7.3 추가 필수 음성/양성 fixture (아직 미실행)

아래 테스트 수치는 본 연구가 지정한 합성 입력이며 원 데이터 수치가 아니다. 실제 제약 수치는 기존 엔진 또는 각 공개 인스턴스에서 읽는다. 자동 검증기를 도입할 때 이 표에 case_id, 정답, 실패 원인, 원본 source hash를 저장한다.

| fixture | 조작 | 기대 판정 | 독립 근거 |
|---|---|---|---|
| F-sequence | pickup하지 않은 화물을 delivery, 또는 잘못된 freight ID | 거절, 수량 음수/선행 위반 | https://doi.org/10.1007/s10100-020-00690-w |
| F-shared | T00·T01 모두 가능하지만 동일 trailer R00만 사용 가능; 같은 구간 약속 2건 | 개별 e 판정은 가능, G=0 | https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; 공동 자원 식 §6 |
| F-axle | 원 합격 packing 해에서 하차 순서 변경 또는 박스 중심 이동 | 매 stop 독립 검사와 일치; 한 stop이라도 위반이면 거절 | https://doi.org/10.24352/UB.OVGU-2021-023 ; https://github.com/CorinnaKrebs/SolutionValidator |
| F-reach | 뒤쪽 접근을 막는 박스를 삽입 | 체적 이하라도 거절 | https://doi.org/10.1007/s10479-023-05238-0 |
| F-duty | 연속 530틱, 다음 보호 운전 20틱, 휴식/대체 없음 | 540틱 초과, 출발 거절 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://eur-lex.europa.eu/eli/reg/2006/561/oj |
| F-position | 완료 틱은 충분하지만 다른 공장에 trailer가 남아 회송/연결 필요 | 준비 포함 e>P면 거절 | https://doi.org/10.1007/s10100-020-00690-w |
| S-boundary | 완료/해제=예약 시작 같은 틱, 정확히 한계에 걸친 후보 | 기존 틱 순서 기준으로 작은 열거 oracle과 같아야 함 | https://dr-evt.readthedocs.io/en/latest/user-guide/SLURM_VALIDATION.html |
| S-overrun | 상한+1틱 넘는 실행, 현재 상태는 RUNNING | 자원 해제 금지, 원약속 miss 기록, 법적 복구 | https://dants.github.io/papers/Pred07TPDS.pdf ; §6 |
| S-disjoint | 보호 자원과 무관한 후보가 보호 시작보다 오래 실행 | 위치·상태·다른 제약 모두 맞으면 허용; 무조건 종료-before-P barrier 아님 | https://dr-evt.readthedocs.io/en/latest/BACKFILLING_ALGORITHMS.html |
| S-depth | scan Q만 늘림 vs reservation R만 늘림 | scan과 약속 개수 변화 구분, 원약속 불변 | https://dr-evt.readthedocs.io/en/latest/user-guide/SCHEDULER_LOOPS.html |
| F-negative-check | 검사기 constraint file에서 축중 활성 여부 고정, toy 정상해에 단일 위반 주입 | 활성 검사 결과만 비교, 꺼서 통과 금지 | https://github.com/CorinnaKrebs/SolutionValidator ; https://roadef.org/challenge/2022/en/instances.php |

## 8. 실제 29대 판에서 세 팔 비교: 실행 사전등록

[제안] 기존 실험 결과(빈 복귀 제거 등)는 이번 예약 백필 결과가 아니다. 동일 29대, 동일 기준 초기 스냅샷, 같은 시드의 고정된 외생 주문/수요·공장 변화 tape를 사용한다. 실제 X003 세 팔 executable/이벤트 로그·정확한 비용 관문 수치 not found. 내부 참고: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q115-crn-under-reordered-events.md .

| 팔 | 차이 | 보호 범위 | 유지할 항목 |
|---|---|---|---|
| A | 현 기준 배차 + shadow promises(기록만) | 0 | 기존 후보 생성/점수/귀환 규칙·법·수요·장부 |
| B | 같은 순서에 G 검사 | 미실행 보호 상류 중 선두 하나 | A와 같음 |
| C | 같은 순서에 공동 달력 G 검사 | 이미 공표한 모든 보호 상류 | A와 같음 |

모든 팔에서 같은 외생 request ID와 동일 원약속 cohort를 발행 또는 shadow 기록한다. B에서 두 번째 이후 약속은 실보호하지 않더라도 common miss 분모에 포함. 현재 관측의 물리적 실행 가능성에 따라 발행이 달라지는 것은 추가 결과로 보고하고, 기준에서 실행 가능한 약속을 감소시키는 것으로 개선을 주장하지 않는다. 일단 동결한 P^0는 예측 갱신으로 늦추지 않는다. 전체 FCFS와 A의 기존 랭킹은 다르므로 S층에는 FIFO 실험을, L층에는 기존 A 실험을 각각 실시한다.

시간 stress 계획(모두 제안 레벨; 숫자는 현실 보정값이 아님):

| ID | 어떤 값만 변화 | 동일하게 남기는 것 | 판정 |
|---|---|---|---|
| E0 | 기존 predictor | 실제 외생 tape, 모든 법·물리·장부 | 실제 기준 재현 |
| E1 | 검사용 예측만 oracle exact(실제 배포 불가) | actual route execution 및 수요 | G 정답/구현 오류 탐지 |
| E2 | 예측 0.5/0.8/1.0/1.25/2.0배 | 동일 실제 운행시간 | 체계적 bias, 보호 유휴 |
| E3 | held-out 잔차를 구간·차량별 block 재표본; quantile α sweep | 공통 시드와 demand tape | 오차·coverage, miss의 강건성 |
| E4 | 동일한 도로/도크 충격을 세 팔 실제 상태에 공통 적용 | 변경은 명시된 외생 환경 시나리오 하나, 주문·법·장부 동일 | 동시 초과·회복; E0와 섞지 않음 |
| E5 | Q/R/horizon 및 동일 격자 30초의 시간경계 | predictor와 실제 tape 동일 | 과보호/scan 누락, promise 보존 |

실제 운행시간을 policy별로 같은 job에 억지로 배정할 수 없는 경우 공통 난수는 외생 원인별(road edge/time bucket/driver/stop/request) 키로 고정하고, 후보 선택·순서가 바뀌면서 생기는 상태 종속 소요시간 차이는 엔진이 계산하게 한다. 같은 시드 값만 같다고 난수 흐름의 대응이 성립하는 것은 아니다. 원시 자료·도구·계측 파일의 SHA를 기록한다.

### 8.1 측정식 및 합격 게이트

H=24,780틱, Δt=30초, 총 차량 관측시간 29H truck-ticks. 내부 기준판의 총 비용을 그대로 평가:

$$C_{\mathrm{total}}=C_{\mathrm{stop}}+C_{\mathrm{late}}+C_{\mathrm{truck}}+C_{\mathrm{holding}}+C_{\mathrm{other}}.$$

$$C_{\mathrm{stop}}=\sum_{p,t}k_{p,t}I^{idle}_{p,t},\qquad C_{\mathrm{late}}=\sum_{o:\,closed} \lambda_o Q_o\max(0,c_o-d_o).$$

k [게임 비용/틱], I 기존 정지 지시자, Q_o 주문 수량, λ [게임 비용/(수량·틱)], c_o,d_o 완료/납기 틱. C_truck는 기존 임금·연료·감가 등 항목의 합, C_other는 기존 통행료 등. 실제 장부 항목·부과 시점을 변경하지 않는다. OTIF는 지평 내 due work order 중 기한 내 완료 비율:

$$OTIF=\frac{\#\{o:d_o\in H,\ closed,\ c_o\le d_o\}}{\#\{o:d_o\in H\}}.$$

정확한 경계 포함 규칙은 기존 engine 정의를 따른다. 예약 위반 벌금은 기존 장부에 추가하지 않는다. 지평 끝 미완료 주문에 대한 지각 비용 누락 의심은 보조 진단(원 계약 유지). 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

| 계측 | 정의 / 분모 | 실패 조건 |
|---|---|---|
| common miss | Σ1{S>P^0 또는 미시작}/N, N=공통 적격 promise 중 P^0가 지평 안 | P를 바꾸거나 분모 축소 금지 |
| actual protected miss | 동일식, 실제 보호 대상으로 한정 | bound 성립하는 fixture에서 1건이라도 G가 깨지면 구현 불합격 |
| risk | 실제 점유 초과/예측 쌍 N_D 및 위반 사유 | 위험 예산 초과, 분포이동 |
| 유휴/생산 운행 | 예약 때문에 거절된 가용 truck-ticks/(29H), 유화물 운행 truck-ticks/(29H) | 과보호의 비용과 blocked를 함께 점검 |
| 일반 작업 대기 | 요청별 start-release 또는 미시작의 H-release 하한, 건수 분리 | 상류만 개선하며 일반 주문 새 막힘 금지 |
| 신규 blocked | 시드 i별 기존 정의의 B_P(i) \ B_A(i) | 한 건도 허용하지 않음(기존 계약) |
| legal/physical violation | 기존 검사 기준 신규 위반 건수 | 한 건도 허용하지 않음 |
| cost 및 OTIF | 기존 정의, 동일 시드 대비 | 원래 cost/OTIF 관문 위반이면 채택 기각 |

기존 계약 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md ; 구체 임계값은 not found. 비율 N=0은 not applicable. S/F/T층 검사는 실제 채택을 대체하지 못한다. 짝별 d_i^C=(C_{P,i}-C_{A,i})/C_{A,i}, d_i^O=100(OTIF_{P,i}-OTIF_{A,i}) [%p], d_i^M=M_{P,i}-M_{A,i}[건]. 신뢰구간은 사전등록한 seed 수준 paired 방식, 기존 판정식 및 다중 비교 처리 유지. 기존 비용 상한과 OTIF margin을 넘거나 신규 막힘/법 위반이 있으면 fewer missed upstream tours만으로 합격하지 않는다. 비용 방향 불확실 시 보류. 비교에 사용할 실제 paired n 및 판정 임계값을 임의로 정하지 않는다.

### 8.2 결과 공개 양식(빈 값은 실제 실행이 없다는 뜻)

| 실제 판 팔 | n짝 | common miss/분모 | protected miss/분모 | Δ비용 CI | ΔOTIF CI | 신규 blocked ID | 신규 법/물리 위반 | 판정 |
|---|---|---|---|---|---|---|---|---|
| A | not found | not found | 해당 없음 | 기준 | 기준 | 기준 | 기준 | 미실행 |
| B | not found | not found | not found | not found | not found | not found | not found | 미판정 |
| C | not found | not found | not found | not found | not found | not found | not found | 미판정 |

## 9. 연구 라이브러리의 재현 패키지 규격과 운영 판단

[제안] 실제 구현 저장소 변경 없이 다음의 자료 구조를 연구 라이브러리에 먼저 등록한다. 외부 데이터를 현재 public repo에 복사하지 않는다.

~~~text
evidence/X003/
  sources.json                 # DOI/url/version/retrieved/license/scope
  manifest.sha256              # 실제 다운로드 후 생성
  raw/                         # 읽기 전용, 원 권리 확인 후 저장
  normalize/                   # 원 필드/단위/누락/시간 변환, 변환 코드
  fixtures/S/                  # native/독립 스케줄러 비교, start/end 원약속
  fixtures/F/                  # packing + route + constraint set + expected
  fixtures/T/                  # 운행/정차 block, prediction calibration
  fixtures/L/                  # 내부 접근통제, 판 설정/seed/demand tape
  runners/                     # 버전 고정, 실행 명령, oracle + differential
  outputs/                     # 공통 ID별 상세·요약·불합격 witness
~~~

manifest 예시(제안): source_id, version, original_url, acquisition_path, retrieved_utc, license_code, license_url, bytes, sha256, row_count, schema_units, excluded_rows, expected_output_source, executable_sha, fixture_id, policy_config, seed, actual_runtime, estimate_runtime, test_scope, known_gap. raw 다운로드 전 모르는 필드는 not found. 소프트웨어 라이선스와 데이터 라이선스, 논문의 OA 조건, 배포된 해의 권리를 분리한다. GPL/ODbL/CC BY-SA는 제품으로 복사할지 오프라인 검증으로 사용할지 별도 검토. 공식 라이선스: https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-sa/4.0/ ; https://github.com/TUMFTM/dt-cargo/blob/main/LICENSE ; https://github.com/CorinnaKrebs/SolutionValidator ; https://github.com/LLNL/LAST/blob/main/Lassen-Supercomputer-Job-Dataset/README.md .

회귀 라이브러리 승격 조건: (1) 원 URL/버전/권리/해시 확인, (2) parser가 단위·시간대·결측·취소를 보존, (3) 최소 양성 해 및 단일 변형 음성 해, (4) 독립 oracle 비교, (5) 물리·법 위반의 원인 식별, (6) 실제 판 비교와 분리. 결과 수치뿐 아니라 실행 경계와 실패 fixture를 반드시 보존한다. 제안의 근거는 독립 검사기 논문 https://doi.org/10.1007/s10479-023-05238-0 및 DR_EVT의 native 차이 기록 https://dr-evt.readthedocs.io/en/latest/user-guide/SLURM_VALIDATION.html ; trace 품질 경고 https://doi.org/10.1016/j.jpdc.2014.06.013 .

## 10. 확인하지 못한 것과 연구 결정의 한계

| 항목 | 상태 |
|---|---|
| 기존 총론 | GitHub에서 읽었으며 해당 source 목록/정량 결과를 확인. 새 자료 중심으로 작성 |
| Slurm seed 두 문서 | 직접 열람 성공 |
| Array seed | 출판사 검색 노출 서지/표 확인, 직접 open cache miss; 전체 원문 및 재현 소스 not found |
| Kestrel, LAST, Helios | 공식 카탈로그/README/라이선스 확인; ZIP 전량, 원본 체크섬 직접 확인/추출 실행 not found |
| DR_EVT | 공식 README 및 문서 검색 노출 확인. 일부 직접 open cache miss. native 비교를 독립 실행하지 않음 |
| Drexl 수정 데이터 | 논문과 원 생성법 확인; 독립 ZIP/라이선스/코드 not found |
| 대회 | 공식 다운로드 목록/규칙 확인; 정확한 파일별 크기·라이선스·실행 결과 not found. Renault 규칙 PDF screenshot cache miss |
| DT-CARGO | 7개월 논문 vs 12개월 Zenodo 표기 상충, 후자 버전 직접 open 429. 원시 파일의 실제 기간·분포·별도 권리 not found |
| 실제 자동차 전체 투어 약속·트랙터/트레일러/화물/운전자·stop별 물리·장부 연결 공개 trace | not found |
| 실제 29대 A/B/C 비용·OTIF·신규 막힘 및 약속 개선 | not found; 엔진/로그 실행하지 않음 |
| 이번 독립 fixture | 합성 5 stress × 3팔 계산 실행. Python 재현 코드 첨부, 별도 물리 fixture는 미실행 |
| 연구자가 별도 선택한 사항 | P0/P1/P2 분류, 독립 S/F/T/L층, 29대 중 27대 점유의 최소 합성 fixture, quantile 및 stress grid, 원약속 불변/공통 분모, 외부 검증과 채택 분리. 모두 제안, 기존 기준 코드/장부/법/수요 수정하지 않음 |

결론: EASY 또는 conservative backfill은 이미 약속한 시작을 보호할 수 있는 조건부 feasibility mechanism으로 시험할 가치가 있다. 특히 공동 자원과 정차 후 상태를 검사할 수 있는 자료가 추가로 확인되었다. 그러나 공개 HPC 자료가 제공하는 것은 시작·점유·시간추정의 재현 근거이고, 실제 물류 경제성의 근거가 아니다. conservative가 EASY보다 무조건 우수하다는 증거도 없으며, 보호 깊이와 불확실 시간 상한 때문에 생산적 운행을 차단할 수 있다. 동일 실제 29대 판의 기존 비용·OTIF·신규 막힘·법/물리 계약을 동시에 통과하기 전에는 채택 보류.

## 11. 이 시각이 우리 판에 바꾸는 것 → 출처 (최종 권고 대응표)

| 권고 | 변화 | 지원하는 원자료 URL |
|---|---|---|
| R-D01 | 실제 requested/actual 쌍의 Kestrel·LAST로 시간오차 단위시험, 과거/미래 분리, 종료 제한/누락 분리 | https://data.openei.org/submissions/8643 ; https://github.com/LLNL/LAST/blob/main/Lassen-Supercomputer-Job-Dataset/README.md |
| R-D02 | Lassen 2,000건과 DR_EVT/Slurm에서 R·Q·사건 순서·끝점별 정답 대조 | https://dr-evt.readthedocs.io/en/latest/user-guide/SCHEDULER_VALIDATION.html ; https://dr-evt.readthedocs.io/en/latest/user-guide/SLURM_VALIDATION.html ; https://dr-evt.readthedocs.io/en/latest/user-guide/OPENPBS_VALIDATION.html ; https://github.com/LLNL/dr_evt ; https://slurm.schedmd.com/sched_config.html |
| R-D03 | Helios의 독립 trace와 artifact로 부하/예측 일반화 검증, FIFO 수치의 외삽 금지 | https://github.com/S-Lab-System-Group/HeliosData ; https://github.com/S-Lab-System-Group/HeliosArtifact ; https://doi.org/10.1016/j.array.2026.101374 |
| R-D04 | 모든 정차·적재변화의 독립 validation과 축중 음성 fixture | https://doi.org/10.24352/UB.OVGU-2020-139 ; https://doi.org/10.24352/UB.OVGU-2021-023 ; https://github.com/CorinnaKrebs/SolutionValidator ; https://doi.org/10.1007/s10479-023-05238-0 |
| R-D05 | trailer가 실제로 병목인 사례를 분리하고 pickup/delivery·연결/회송을 G에 포함 | https://doi.org/10.1007/s10100-020-00690-w ; https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://slurm.schedmd.com/reservations.html |
| R-D06 | Renault 대회 toy 및 checker의 입출력 구조 재사용; extra truck/대회 목적은 게임에 이식하지 않음 | https://roadef.org/challenge/2022/en/instances.php ; https://roadef.org/challenge/2022/en/qualification.php ; https://github.com/renault-iaa/challenge-roadef-2022 |
| R-D07 | DT-CARGO 운행구간과 공백 분포의 오차 스트레스만 보정, 도크·duty ground truth로 오인 금지 | https://doi.org/10.1016/j.dib.2023.109246 ; https://github.com/TUMFTM/dt-cargo ; https://zenodo.org/records/7599687 |
| R-D08 | 원본/정제/집중 발생 별도, 코드와 데이터 권리 분리, 체크섬과 재현 runner 보존 | https://doi.org/10.1016/j.jpdc.2014.06.013 ; https://github.com/LLNL/LAST ; https://github.com/S-Lab-System-Group/HeliosArtifact ; https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0/full |
| R-D09 | 실제 29대 세 팔에 공통 원약속·외생 tape·기존 비용/OTIF/신규 막힘/법 계약을 적용; 감소한 miss만으로 채택 금지 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X003/webgpt.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md |
