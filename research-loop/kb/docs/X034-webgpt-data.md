---
id: X034-webgpt-data
question_id: X034
domain: factory-sim
source: webgpt-data
title: 재진입 팹의 공정 대기시간 제한
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #11 — 단순 생산량 최적화가 공정 사이 허용 대기시간 위반으로 수율을 떨어뜨리는 상황을 모델링해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X034 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 반도체 팹 공정 간 최대 대기시간: 재사용 가능한 공개 근거와 독립 검산 체계

조사일: 2026-11-28. 일반 웹 검색, 저자·학회·기관 원문, 공개 저장소의 파일 내용과 GitHub API 메타데이터 확인. Deep Research 미사용.

## 0. 요약 및 조사 범위

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X034/webgpt.md (조회 blob add4d8ad5572ec39f5e6f8ef738cf66afa95975f)의 시계·품질 처분 모형, SMT2020 CQT 표, PySCFabSim 경로 집계와 결함 후보를 반복하는 대신, 이번 보고서는 **어떤 공개 파일을 받아서 어떤 독립 검증을 할 수 있는가**에 초점을 맞춘다.

가장 중요한 신규 근거는 다음과 같다.

1. **실제 MES에서 추출한 공개 자료가 전혀 없는 것은 아니다.** Knopp, Dauzère-Pérès & Yugma의 STMicroelectronics 세정·확산 구역 익명화 인스턴스 15개, 합성 인스턴스 15개, 생성 코드 및 결과 CSV를 공개 저장소에서 확인했다. 그러나 이것은 전체 팹의 연속적인 로트 이력이나 Q-time-처분 짝 데이터가 아니다. 별도로 Knopp 박사논문 5장은 실제 최대시간 제약을 포함한 실험을 제시하지만 그 입력 파일의 공개 배포는 not found. https://github.com/sebastian-knopp/cjs-instances ; https://doi.org/10.1016/j.ejor.2017.04.050 ; https://www.sebastian-knopp.de/thesis-knopp.pdf
2. SMT2020 기반 2023년 학습형 디스패처는 두 팹의 시작 상태와 사전학습 가중치를 제공한다. 코드 정적 감사 결과 원 PySCFabSim에 지적된 기간/절대시각 비교 결함 후보가 이 패키지에도 남아 있다. 따라서 논문의 성능을 독립적인 Q-time 정확도 증명으로 간주할 수 없다. https://arxiv.org/abs/2302.07162 ; https://github.com/ingambe/RL4SemiconductorFabSched/blob/master/simulation/instance.py
3. MiniZinc RCPSP/max, job-shop with time lags 및 OR-Tools는 팹 모델과 독립적으로 max-lag·선행관계·용량 제약을 검산하는 데 유용하다. 단, 이들의 정적 최적해가 동적 방출 정책이나 실제 재작업의 최적해라는 뜻은 아니다. https://github.com/MiniZinc/minizinc-benchmarks/tree/master/rcpsp-max ; https://perso.isima.fr/~lacomme/site3/Job_Shop_TL.html ; https://github.com/google/or-tools/blob/stable/examples/python/rcpsp_sat.py
4. 산업 논문이 공개되어 있다는 것과 원시 MES 데이터·코드가 공개되어 있다는 것은 다르다. ST Catania의 실제 적용 사례와 최근 실측 기반 팹 모델 연구를 추가로 확보했으나, 제품별 승인된 Q-time, hold 해제 권한·조건, 재작업 성공률 및 실제 폐기 원가가 모두 포함된 공개 자료는 not found. https://re.public.polimi.it/handle/11311/1134170 ; https://link.springer.com/article/10.1007/s10845-025-02572-x
5. **권고:** 시험 입력을 공개 max-lag 오라클 → 실제 MES 유래 자원 스냅숏 → SMT2020 재진입 팹 → SMAT2022 이동 포함 → TAKT 고정 고장·보류 믹스 → 승인된 산업 데이터로 계층화하고, 마지막 단계 전에는 양산 Q-time 교정이나 경제적 해결의 주장을 금지한다.

구분 기준: A=공개 파일·코드 직접 확인(정적 검사 포함), B=논문이나 공식 문서에서 확인했으나 실행·원시자료 확인 안 됨, C=제안하거나 별도 검증할 합성 시험. 논문 결과는 해당 모형/조건에서의 결과로만 해석한다. 사용자가 제공한 12단계, AMS 검출 59/65, 설비 14/71, 원인 8/71, 레버 7/71, 해결 0/81 및 약 79초/120초 제약은 TAKT 내부의 잠정 관측값이며 공개 독립 검증 URL은 not found. 아래 실험 설계는 제안이고 실제 외부 시뮬레이터와 TAKT를 실행한 결과는 아니다.

## 1. 재사용 근거 인벤토리

| 자료 | 획득처 | 라이선스 확인 | 검증 역할 | 검증 불가 |
|---|---|---|---|---|
| SMT2020 | https://p2schedgen.fernuni-hagen.de/index.php/downloads/simulation ; https://doi.org/10.1109/TSM.2020.3001933 | 원 데이터 명시적 재배포·상업사용 조건 not found | 전체 전공정 재진입·부하·제품 믹스 | 승인된 실제 공정 사양·처분 이력 |
| PySCFabSim | https://github.com/prosysscience/PySCFabSim-release | MIT 소프트웨어; 원 데이터 별도 권리 확인 | 실행 가능한 DES·경로 입력·콜백 | 그대로 Q-time 오라클 사용 금지 |
| SMAT2022 | https://github.com/kwoo-lee/SMAT2022 | 저장소 라이선스 not found | 이동·포트·운반 설비 경쟁 | 실제 AMHS 이동 추적·품질 처분 |
| RL4SemiconductorFabSched | https://github.com/ingambe/RL4SemiconductorFabSched | MIT 소프트웨어; 데이터/가중치 원 권리 별도 확인 | 학습형 디스패치 비교·시작 상태 | 독립 Q-time 시계·보류 믹스 품질 검증 |
| CJS | https://github.com/sebastian-knopp/cjs-instances | 저장소 라이선스 not found | 실제 MES 유래 세정·확산 배치/자원 | max-lag 처분 라벨·연속 로그 |
| GSACO | https://github.com/prosysscience/GSACO | 명시적 라이선스 not found | 정적 FJSP/CP/ACO 성능 | CQT 처분·동적 실행 |
| Job-shop time lags | https://perso.isima.fr/~lacomme/site3/Job_Shop_TL.html | 명시적 데이터 라이선스 not found | 최소/최대 지연 수식 검산 | 산업 팹·확률적 고장 |
| RCPSP/max MiniZinc | https://github.com/MiniZinc/minizinc-benchmarks/tree/master/rcpsp-max | 모델 저작권·COPYING 참조 확인, 해당 파일 라이선스 본문 not found | 차분 제약 및 누적 자원·해 존재성 | MES hold/rework/scrap |
| OR-Tools | https://github.com/google/or-tools | Apache-2.0 소프트웨어 | 독립 CP-SAT 오라클 | 품질 사양 및 확률 계수 |
| SECOM | https://archive.ics.uci.edu/dataset/179/secom | CC BY 4.0 | 센서 분석 음성 대조군 | 로트 방문/활성 Q-time·조치 인과 |

표에서 'not found'는 이번 조사에서 확인하지 못했다는 뜻이다. 공개 읽기 가능성은 복제·수정·상용 게임 배포 허가가 아니다. 권리 불명 파일은 우선 링크와 스키마만 보존하고 재배포를 보류하는 것을 제안한다. GitHub API의 size는 저장소 메타데이터이며 내려받는 압축파일 크기와 동일하지 않다. 이하의 byte는 API tree의 개별 blob 크기이다.

## 2. 전체 팹 입력: 원본, 변환본, 물류 확장판

### 2.1 SMT2020 원본과 변환 차이

Denny Kopp, Michael Hassoun, Adar Kalir, Lars Mönch (2020), SMT2020—A Semiconductor Manufacturing Testbed, IEEE Transactions on Semiconductor Manufacturing 33(4), 522–531. https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ ; https://doi.org/10.1109/TSM.2020.3001933

원본의 네 모형(HVLM, LVHM, engineering lot을 포함한 두 변형)은 믹스와 부하가 다른 공개 테스트 입력이다. Engineering lot은 연구·실험용 로트 분류이지 engineering hold의 처분 상태가 아니다. 저자 배포 페이지 https://p2schedgen.fernuni-hagen.de/index.php/downloads/simulation 은 이전 보고서에서 확인한 경로이나 이번 재접근에서는 접근 실패. 아래 SMAT2022 저장소의 SMT2020 엑셀 사본 경로와 PySCFabSim 변환 텍스트는 확인했다. 원본 압축 크기·파일 해시·정확한 데이터 라이선스: not found.

원 연구 CQT 확장: Kopp et al. (2020), Integrating Critical Queue Time Constraints into SMT2020 Simulation Models, Winter Simulation Conference, 1813–1824. https://doi.org/10.1109/WSC48552.2020.9383889 ; https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf

기존 보고서의 비교 기준만 남긴다. LVHM의 기본 274개/확장 441개 CQT 구간은 논문의 설정이며, 공개 PySCFabSim LVHM 변환본에서 기존 보고서가 추출한 264개 행과 동일하지 않다. 행과 제약의 개수를 구별하고, 링크 시작·끝의 방문 ID, 기준 이벤트, 시간단위, 중첩 여부까지 정규화한 후 대조해야 한다. 차이가 변환 손실인지 서로 다른 인스턴스 버전인지 not found. 단순히 10개 차이를 복제해서 채우지 말 것. 출처: https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf ; https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_LVHM ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X034/webgpt.md

변환 검증 제안:

- 원본과 변환본의 각 product/route별 방문 수, 유일 step ID, 시작·끝 링크의 유효성, CQT duration/unit, 배치·가공시간·대체 설비군을 해시와 함께 대조한다.
- Q-time이 비어 있는 행과 0의 의미를 분리한다. 0을 무제한으로 해석하거나 결측을 실제 사양으로 채우지 않는다.
- 파일 내 route 순서와 실제 step ID가 같은지 검증한다. 순서 번호를 재진입 설비군 이름으로 치환하지 않는다.
- 링크 다중성은 (source visit, source event, target visit, target event, limit) 튜플로 대조한다. 하나의 source에 여러 target을 허용한다.
- 원 데이터·변환 코드·변환 산출물의 SHA-256을 따로 기록하고 데이터 파일의 버전 차이는 실패 또는 명시적 허용 목록으로 남긴다.

위 항목은 우리 검수 규격이며 실제 대조 완료가 아니다.

### 2.2 SMAT2022: 물류 시간을 뺀 모델의 오류를 시험할 입력

Kwanwoo Lee, Siyong Song, Daesoon Chang, Sangchul Park, SMAT2022 (저장소 README에는 WSC 2023 표기). https://github.com/kwoo-lee/SMAT2022/blob/main/README.md . 독립 학회 서지/DOI는 not found. README 조회 blob 081876bb07f0928295b861b6d3891501223e8450. 기존 보고서에서 언급한 AMHS 항목은 Address, Rail, Bay, Equipment, PortType, Port, VehicleType, Vehicle, ZCU이다. README는 8개 추가 시트라고 적으면서 9개를 열거하므로 실제 XLSX 시트로 확인해야 한다.

실제 파일 인벤토리(이번 GitHub API 메타데이터 확인; 엑셀 바이너리 내용과 실행 미검증): https://api.github.com/repos/kwoo-lee/SMAT2022/git/trees/main?recursive=1 ; https://github.com/kwoo-lee/SMAT2022/tree/main/General%20Data

| General Data 하위 경로 | SMAT_2022_Model_Data 파일 bytes | SMT_2020_Model_Data 사본 bytes |
|---|---:|---:|
| dataset 1 / HVLM | 922735 | 129003 |
| dataset 2 / LVHM | 904277 | 18062833 |
| dataset 3 / HVLM_E | 936613 | 769502 |
| dataset 4 / LVHM_E | 933479 | 28147129 |

파일 이름은 SMAT_2022_Model_Data_-_HVLM.xlsx 등이며 각 데이터셋 폴더에서 이름의 믹스 접미사를 바꾸면 된다. 저장소 API는 license=null 및 size=27187을 반환했다. https://api.github.com/repos/kwoo-lee/SMAT2022 . README의 SMT2020 폴더 설명과 현재 tree의 General Data 구조가 다르므로 이름을 가정한 import를 피한다.

이번에 추가 확인한 재사용 도구: README의 viewer.html은 브라우저에서 SMAT/SMT 두 엑셀을 읽어 배치도·rail·장비·포트·OHT 및 시트를 탐색하도록 제공된다. 설명에 따르면 파일을 브라우저 밖으로 전송하지 않는다(실제 네트워크 동작 감사 not found). PINOKIO(Carlo) 데모는 Windows 설치 파일로 제공한다고 적혀 있다. 이 데모의 오픈소스 라이선스나 소스 코드는 not found. https://github.com/kwoo-lee/SMAT2022/blob/main/README.md

검증 가능한 항목은 포트/운반/버퍼 대기까지 포함했을 때 같은 공정 간 경과시간이 증가하거나 달라지는지, 차량/경로 자원이 이중 점유되지 않는지, 재작업의 추가 이동이 경쟁을 유발하는지이다. 이를 위해 두 모형에서 생산 경로·수요·고장 난수를 고정하고 AMHS만 ideal/finite 두 조건으로 바꾼다. 원래 이동 시간이 포함된 기준에 추가 이동을 중복 계산하지 않는다. SMAT2022의 실제 운반 trace, 공정별 max-lag 사양, CQT 위반의 원인·처분 실측은 not found.

### 2.3 PySCFabSim: 원본 실행은 재현 기준이지 정답 엔진이 아니다

Kovács, Tassel, Ali, El-Kholany, Gebser & Seidel (2022), A Customizable Simulator for Artificial Intelligence Research to Schedule Semiconductor Fabs, ASMC, https://doi.org/10.1109/ASMC54647.2022.9792520 . 코드 https://github.com/prosysscience/PySCFabSim-release ; 문서 https://prosysscience.github.io/PySCFabSim-release/ .

이번 API 조회 size=20233, master, MIT. 라이선스 파일 자체도 확인했다(2026 Research Group Production Systems 명의). https://api.github.com/repos/prosysscience/PySCFabSim-release ; https://github.com/prosysscience/PySCFabSim-release/blob/master/LICENSE . 원 데이터의 별도 사용조건까지 이 소프트웨어 라이선스가 포괄한다는 확인은 not found.

획득 및 비교 방법: git clone 후 정확한 revision을 잠그고 README 의존성을 별도 환경에 설치하며 reproduce_dispatcher_experiments.sh로 기존 성능표의 재현을 먼저 시도한다. 기존 스크립트에서 HVLM/fifo, LVHM/cr로 믹스와 디스패처가 함께 바뀌는 문제는 이미 일반 보고서에 분석되어 있다. 같은 믹스의 FIFO와 queue-time-aware를 비교하려면 실험 매트릭스를 따로 작성한다. https://github.com/prosysscience/PySCFabSim-release/blob/master/README.md ; https://github.com/prosysscience/PySCFabSim-release/blob/master/reproduce_dispatcher_experiments.sh ; https://github.com/prosysscience/PySCFabSim-release/blob/master/greedy_runner.py

원 코드의 단일 활성 CQT 필드·절대시각 비교·처분 콜백 위험은 기존 조사에 상세히 있으므로 여기서는 그 결함을 재현하는 독립 시험(7절)과 학습형 파생 코드의 확인(3절)을 신규 작업으로 둔다. 원본과 수정본을 서로 다른 버전으로 잠그고 수정된 코드로 기존 논문의 숫자를 재현했다고 혼동하지 않는다.

## 3. 새 재현 패키지: 학습형·최적화형 디스패처

### 3.1 SMT2020 학습형 디스패처, 가중치·초기 상태까지 제공

Pierre Tassel, Benjamin Kovács, Martin Gebser, Konstantin Schekotihin, Patrick Stöckermann, Georg Seidel (2023), Semiconductor Fab Scheduling with Self-Supervised and Reinforcement Learning, WSC 2023. https://informs-sim.org/wsc23papers/160.pdf ; https://arxiv.org/abs/2302.07162

원문 모형 설명: 106 tool groups, 12 families, 500단계 이상의 경로, LVHM 1265 tools 및 초기 WIP 2700 lots, HVLM 1071 tools 및 초기 WIP 3635 lots. 이들은 실제 팹의 설비 개수가 아니라 저자 시뮬레이션 데이터의 설정이다. 코드와 연구 결과가 들어 있는 패키지의 목적은 디스패치 정책 학습·비교이다.

| 논문의 일반 생산 로트 지표, 6개월 모의 | HVLM 정시율 % | HVLM 평균 CT day | LVHM 정시율 % | LVHM 평균 CT day |
|---|---:|---:|---:|---:|
| 계층형 FIFO | 0 | 72.57 | 0.06 | 52.38 |
| 계층형 CR | 0 | 70.80 | 0 | 52.25 |
| 제안 학습 방법 | 44.91 | 52.24 | 56.47 | 44.15 |

출처: 논문 Table 1 https://informs-sim.org/wsc23papers/160.pdf . 표는 일부 지표만 발췌한 논문 수치이고 이번 작업의 재현 결과가 아니다. 논문의 비교는 CQT/priority/setup 등을 먼저 처리하는 계층형 규칙에 기반하므로 순수 FIFO 대 CQT release의 차이를 보여주지 않는다. Q-time 만료 후 실제 재작업·폐기 원장을 포함한 정책 간 위반율 비교는 not found. 논문이 보고한 계산 속도(평균 의사결정 약 1.02 ms)를 AMS의 79초 물리 what-if 속도로 직접 대체할 수 없다. 하드웨어·문제·행동 범위가 다르다.

재현 패키지: https://github.com/ingambe/RL4SemiconductorFabSched ; https://github.com/ingambe/RL4SemiconductorFabSched/blob/master/README.md ; https://api.github.com/repos/ingambe/RL4SemiconductorFabSched/git/trees/master?recursive=1

| 실제 배포 파일(경로 simulation/es/) | Git API bytes | 쓰임 |
|---|---:|---|
| 365days_HVLM.pkl.zip | 3806889 | HVLM 상태 복원 |
| 365days_LVHM.pkl.zip | 6536277 | LVHM 상태 복원 |
| pretrained_HVLM.pt | 8641 | HVLM 학습 가중치 |
| pretrained_LVHM.pt | 8641 | LVHM 학습 가중치 |

두 가중치는 서로 다른 blob이다. API 저장소 size=8578, MIT. https://api.github.com/repos/ingambe/RL4SemiconductorFabSched . 데이터와 가중치의 원 권리 및 라이선스 범위는 별도로 확인한다. README는 Python 3.9, Ubuntu 우선, macOS 작동, Windows 미시험, Weights & Biases 기록 계정을 안내한다. 명시된 재현 명령은 다음과 같다(실행하지 않음).

    conda create --name <env> --file requirements.txt
    conda activate <env>
    cd simulation/es
    python parallel_dispatch_greedy.py --dataset HVLM --days 365
    python parallel_greedy_es.py --dataset HVLM --days 365

LVHM은 dataset 값을 바꾼다. train_es.py를 이용한 원 학습은 README에 따라 여러 날이 소요될 수 있다. 사전학습 모델의 두 믹스별 가중치를 각각 이용한 성능을 하나의 동결 모델이 보류 믹스에서 일반화했다는 주장으로 해석하지 않는다. 365일 파일의 이름과 논문 6개월 실험 창의 관계는 warm-up·측정 구간·학습 절차를 실제 실행 전에 확인해야 한다. 이번 바이너리는 다운로드/역직렬화하지 않았다. 외부 pickle 및 PT는 신뢰된 원본·해시·권한을 확인하고 별도 격리 환경에서 처리하는 것을 권고한다.

### 3.2 신규 파생 코드 정적 결함 확인

기존 보고서는 PySCFabSim의 CQT deadline 계산에 결함 후보를 제시했다. 이번에는 학습 패키지의 동일 로직을 따로 읽었다.

| 파일(학습 패키지 master) | 직접 확인한 코드 | 판정 |
|---|---|---|
| simulation/classes.py, 122–123, 182–183, blob 57262e62be0895328051e3e56f80910ab35fb3ab | STEP_CQT와 get_interval(CQT,CQTUNITS)를 읽어 cqt_time을 만들고 단일 cqt_waiting/deadline 필드를 초기화 | 기간과 절대 마감의 타입 분리 필요 |
| simulation/instance.py, 129–137, blob 4a3f7e2bff523cfc2076ce564d30d8e8fcb9a109 | lot.cqt_deadline = lot.actual_step.cqt_time 이후 current_time과 비교; on_cqt_violated 콜백; 슬롯 초기화 | 앵커 시각을 더하지 않는 것으로 보이며, 단일 슬롯 덮어쓰기 가능성. 정적 결함 후보 |
| simulation/dispatching/dispatcher.py, 23–32, blob c5c42052ce135a77f38e3a1b3dff3b2c5350feff | FIFO류에서 CQT 활성 여부와 우선순위가 free_since보다 먼저 평가됨 | 순수 FIFO라고 부를 수 없음 |

원문: https://github.com/ingambe/RL4SemiconductorFabSched/blob/master/simulation/classes.py ; https://github.com/ingambe/RL4SemiconductorFabSched/blob/master/simulation/instance.py ; https://github.com/ingambe/RL4SemiconductorFabSched/blob/master/simulation/dispatching/dispatcher.py

이는 공개 master를 읽어 발견한 위험이지 논문에서 사용한 정확한 historical revision 또는 모든 성능지표가 잘못되었다는 증명은 아니다. 실제 실행 재현 및 별도 패치 검증: not found. 공통 코드 계통에 같은 계산식이 있는 두 엔진의 일치만으로 독립 검산이 성립하지 않는다.

따라서 오라클은 PySCFabSim의 포크가 아니라 별도 수식/코드로 구현하고, 원본과 파생 패키지 각각에 상대시간 이동 불변성·중첩 링크·만료 이벤트 시험을 실행한다. 테스트 이전에는 이 패키지를 AMS의 Q-time 성공률 기준판으로 채택하지 않는다.

### 3.3 GSACO: 대규모 FJSP의 CP/ACO 벤치마크는 별도 역할

Ramsha Ali, Qaiser, El-Kholany, Eftekhari, Gebser, Leitner, Friedrich (2024), SIMULTECH, pp.138–149, https://doi.org/10.5220/0012813100003758 ; https://www.scitepress.org/PublicationsDetail.aspx?ID=rMcceDRS4qo%3D&t=1 . 공개 코드 https://github.com/prosysscience/GSACO . 저자 연구는 SMT2020 기반 대규모(약 1만 operations 수준) flexible job-shop 스케줄링에서 ACO/CP 방식의 성능을 비교한다.

획득: 저장소에 HVLM, LVHM, LVHM-ex, benchmark_instances, aco_cpu, cp_SMT2020 디렉터리 및 requirements.txt가 있다. https://api.github.com/repos/prosysscience/GSACO/contents ; https://api.github.com/repos/prosysscience/GSACO (size 2327, license=null). 저자 설정의 정확한 solver 버전·실행 환경은 README 및 requirements를 고정한다. 별도 라이선스 부여 not found.

정적 감사: cp_SMT2020/cp_model.py, 조회 blob d98f154ece7ea9366d1a4498e1b3f7beedbf9530, 92–94행 선행관계 start >= previous_end, 132–138행 AddNoOverlap 및 makespan 최소화를 확인했다. https://github.com/prosysscience/GSACO/blob/master/cp_SMT2020/cp_model.py . 해당 파일에서 explicit CQT upper bound, hold, rework, scrap 분기를 확인하지 못했다. 일반적인 max-lag 추가 가능성과 현재 코드의 실제 기능은 구분한다.

검증 가능: reentrant 방문의 작업 할당, 자원 비중첩, makespan 비교, 고정 스냅숏에서의 자원 스케줄링 비용. 불가: 해당 코드 그대로의 시간 링크 준수 보장, 동적 release나 CQT 위반 품질비용, 실제 품질 보증. 우리에게는 수십 초짜리 what-if의 전체 대체재보다는 작은 고정 터널 스케줄의 비교 후보로 적합하다(제안).

## 4. 실제 산업 자료: 공개 입력과 문헌 보고만 있는 사례

### 4.1 핵심 신규 공개 자료 — STMicroelectronics CJS 인스턴스

Sebastian Knopp, Stéphane Dauzère-Pérès, Claude Yugma (2017), A batch-oblivious approach for Complex Job-Shop scheduling problems, European Journal of Operational Research 263(1), 50–61. https://doi.org/10.1016/j.ejor.2017.04.050 ; 저자 승인 원고 https://biopen.bi.no/bi-xmlui/bitstream/handle/11250/2450518/A%20batch-oblivious%20approach%202017.pdf?sequence=1

논문 §7.1은 STMicroelectronics MES에서 1년에 걸쳐 추출하고 기밀정보를 익명화한 세정·확산 구역 상태 15개를 제공한다. 15개 합성 문제도 제공한다. 산업 문제의 크기는 119–346 jobs, 각 1–7 operations이고 설비 수는 Table 1의 17–101대(본문은 약 25/100대 수준의 부분/전체 구역으로 설명). 일부 설비는 병렬 batch를 처리하고 일부 non-batch 설비에는 순서 의존 setup이 있다. 산업 입력에는 납기 데이터가 없으므로 weighted completion time을 최소화한다. 실제 MES 유래라는 출처는 이 논문의 설명에 근거하며 익명화 과정 자체는 독립 감사하지 않았다.

획득: https://github.com/sebastian-knopp/cjs-instances ; https://api.github.com/repos/sebastian-knopp/cjs-instances/git/trees/master?recursive=1 . 이 저장소는 industry01~15.cjs.input, random01~15.cjs.input, 각각의 results.csv, cjs-data-format.pdf, generateCJS.py를 제공한다. 입력 파일은 다음 범위로 확인했다.

| 파일 종류 | 수 | 개별 파일 bytes (API) | 근거 |
|---|---:|---:|---|
| industry*.cjs.input | 15 | 13106–102948 | https://github.com/sebastian-knopp/cjs-instances/tree/master/instances |
| random*.cjs.input | 15 | 542–13533 | https://github.com/sebastian-knopp/cjs-instances/tree/master/instances |
| industry-results.csv | 1 | 309 | https://github.com/sebastian-knopp/cjs-instances/blob/master/instances/industry-results.csv |
| random-results.csv | 1 | 257 | https://github.com/sebastian-knopp/cjs-instances/blob/master/instances/random-results.csv |
| generateCJS.py | 1 | 7057 | https://github.com/sebastian-knopp/cjs-instances/blob/master/generateCJS.py |
| cjs-data-format.pdf | 1 | 90029 | https://github.com/sebastian-knopp/cjs-instances/blob/master/cjs-data-format.pdf |

저장소의 API license=null, size=147이며 root에 LICENSE가 보이지 않았다. https://api.github.com/repos/sebastian-knopp/cjs-instances ; https://api.github.com/repos/sebastian-knopp/cjs-instances/contents . 승인 원고의 CC BY-NC-ND 4.0 조건은 원고에 관한 것이고 인스턴스·생성 코드의 라이선스를 대체하지 않는다. 상업적 사용 조건 not found.

직접 읽은 industry01.cjs.input의 첫 줄은 119 24 71, 다음 줄 TWC이다(조회 blob 1cfcc45822ceece6f296619cac8cc7379fbd44b0). 첫 작업 0 0 8 1 20은 생성 코드의 write 구조를 적용하면 release=0, due=0, weight=8, 방문 수=1, family=20으로 해석된다. 이 수치의 물리 시간단위·원래 설비 명칭은 단위 문서/저자 확인 없이 실시간 공정 사양으로 사용하지 않는다. 결과 CSV의 industry01 값은 92532, industry15 값은 698666이다. 이는 목적함수 기록이지 Q-time 위반율·폐기율이 아니며 최적성 인증도 아니다. https://github.com/sebastian-knopp/cjs-instances/blob/master/instances/industry01.cjs.input ; https://github.com/sebastian-knopp/cjs-instances/blob/master/instances/industry-results.csv

generateCJS.py는 합성 문제를 job 수 {20,40,60,100,200} × batch capacity {2,4,6}으로 만들고, Job.write에 releaseDate/dueDate/weight/operations, Family에 recipe·machine·processing duration, setupMatrix를 직렬화한다. 난수 seed 고정이 생성 코드에서 확인되지 않으므로 공식 비교에는 이미 저장된 입력을 먼저 사용한다. max-lag 링크, 시간 초과 후 처분, 실제 양품 수량은 이 포맷에 정의된 필드로 확인하지 못했다. https://github.com/sebastian-knopp/cjs-instances/blob/master/generateCJS.py

따라서 이 자료의 적절한 사용은 **산업적 자원 구조를 가진 독립 검산 입력**이다. CJS의 실제 배치/자격/셋업/방출 구조를 이용하여 CQT 링크를 명시적으로 합성한 별도 overlay를 생성한다. 원래 산업 파일의 속성과 합성 Q-time은 출처를 나누어 보존하고 실제 팹에 그 링크가 존재했다고 말하지 않는다.

### 4.2 Knopp 박사논문 5장 — 산업 max-lag 실험은 있으나 공개 파일은 별개

Sebastian Knopp (2016), Complex Job-Shop Scheduling with Batching in Semiconductor Manufacturing, doctoral thesis, École Nationale Supérieure des Mines de Saint-Étienne. https://www.sebastian-knopp.de/thesis-knopp.pdf

위 공개 CJS 자료는 thesis 3장/2017년 논문에 해당한다. Thesis §5.4.1은 별도로 약 두 달 동안 실제 MES에서 추출한 diffusion/cleaning 구역의 max-lag 상황을 사용한다. Table 5.1은 10개 인스턴스에서 weighted flow factor(WFF)와 time violation severity(TVS)를 비교한다. 예를 들어 instance 1에서 초기 WFF 16.80, TVS 10.73에 대해 O2는 15.85, 0.00; instance 8에서는 초기 16.91, 86.63에 대해 O2는 16.35, 25.52이다. 이 TVS는 가중된 위반 심각도이며 로트의 실제 위반 확률/폐기량이 아니다.

5장은 재작업 가능한 시간 초과에는 일정한 재작업 비용, 그렇지 않은 경우에는 지연에 따라 증가하는 손실 proxy를 쓰고 최대 scrap 비용으로 제한하는 모형을 제시한다. 여러 위반으로 같은 로트의 scrap 비용이 반복 계산될 수 있음을 저자가 명시하고, 예측된 폐기 로트를 제거하여 이후 설비 용량을 확보하는 효과를 고려하는 것이 합리적이라고 설명한다. 이는 TAKT의 장부를 설계할 중요한 반례이다. 원문 §5.1–5.2, §5.4.1. https://www.sebastian-knopp.de/thesis-knopp.pdf

우리 식으로 다시 표현한 비교용 proxy(정확한 계수는 논문에 맞춰 별도 확인):
$$v_l=\max(0,S_{b(l)}-C_{a(l)}-Q_l),\qquad c_l^{\rm proxy}=\begin{cases} k_l\,\mathbf1[v_l>0] & \text{reworkable}\\ \min(K_l,\alpha_l v_l^2) & \text{non-reworkable}.\end{cases}$$
여기서 시간단위는 일관되게 설정하고 k_l,K_l은 비용, alpha_l은 비용/시간². 이는 실제 불량 확률·원가 곡선이 아니라 모의 목적함수이다. 우리 최종 품질 모형에서는 동일 웨이퍼의 반복 scrap 비용이 아니라 처분 사건과 실제 작업·자원·수량을 추적한다.

5장의 max-lag 산업 10개 인스턴스 원 파일, 제약의 제품별 시간단위/허용 한계, 실제 폐기·재작업 결과 및 공개 라이선스: not found. 2017 CJS 자료 30개가 5장의 입력과 같다는 가정은 하지 않는다. 이 구분을 하지 않으면 공개 산업 Q-time 데이터가 있다는 잘못된 결론이 나온다.

### 4.3 실제 적용 성과와 비공개 데이터

| 산업 연구 | 확인된 실험·보고 규모 | 획득·공개성·한계 |
|---|---|---|
| Giovanni Pirovano, Federica Ciccullo, Margherita Pero, Tommaso Rossi (2020), International Journal of Operational Research 37(1),1–31 | STMicroelectronics Catania 세정/확산의 배치 제어를 DES로 비교하고 적용 후 평균 OEE 7% 증가를 보고. %p인지 상대 증가인지는 확인된 초록만으로 단정하지 않음 | 기관 저자 승인 원고(표시 1.94 MB) https://re.public.polimi.it/handle/11311/1134170 ; https://doi.org/10.1504/IJOR.2020.104222 . 원시 MES·제품별 max-lag·처분비·실행 패키지·데이터 라이선스 not found. OEE는 양품 처리량 및 CQT 위반율과 동일하지 않음 |
| Lima, Borodin, Dauzère-Pérès, Vialletelle (2020 online), International Journal of Production Research | 실제 TCT 방출 판단, 여러 제약·자원 경쟁 | https://doi.org/10.1080/00207543.2020.1711984 ; 원시 입력 재배포 not found(기존 보고서 참조) |
| May, Oberst, Lanza (2024), Journal of Intelligent Manufacturing 35,4259–4276 | 산업 팹 전이·시간 제약 데이터 기반 예측 | https://link.springer.com/article/10.1007/s10845-024-02472-6 ; 원시 event-disposition 자료 not found |
| Stöckermann, Südfeld, Immordino, Altenmüller, Wegmann, Gebser, Schekotihin, Seidel, Chan, Zhang (2025), International Journal of Advanced Manufacturing Technology 139,4395–4415 | 산업/공개 모형에서 학습형 디스패치의 적용, 실제 사례 최대 약 4% tardiness, 1% throughput 개선 보고 | https://link.springer.com/article/10.1007/s00170-025-16117-2 ; 실제 산업 자료는 상업상 이유로 제공되지 않는다고 명시. 원시 수와 재현용 처분 장부 not found |
| Behrendt, Altenmüller, May, Kuhnle, Lanza (2025 online, 2026 권호), Journal of Intelligent Manufacturing 37,829–848 | 실제 제조 사례 2개, 300일 이상 비교; throughput/uptime 정확도 비교를 보고 | https://link.springer.com/article/10.1007/s10845-025-02572-x ; Q-time은 드물다는 이유로 모형 범위에서 제외한다고 기술. 데이터 기밀. aggregate fit가 Q-time의 적합성 근거가 되지 않음 |
| Altenmüller, Stüker, Waschneck, Kuhnle, Lanza (2020), Production Engineering 14,319–328 | 실제 사례를 기반으로 한 5그룹 10대 설비, 그룹별 buffer 20, 약 30% 시간 연결 공정, 두 변형 제품의 균등 믹스. FIFO·시간 제약 휴리스틱·학습 정책 비교, WIP 보상항 | https://link.springer.com/article/10.1007/s11740-020-00967-8 ; 실행 소스·원시 trace·재작업/폐기 비용 공개 not found |

이 표는 모든 산업 현장이 동일 성과를 얻는다는 뜻이 아니다. 특히 Pirovano는 실제 적용의 방향성을 보여주나, 데이터 재사용 가능성은 CJS 공개 파일보다 낮다. 산업 학습 정책의 성능을 독립 표본으로 재검증할 파일이 없다면 산업 적용 성공의 서술과 우리의 실행 가능한 benchmark 점수를 분리한다.

### 4.4 AMS 센서 자료의 음성 대조군: SECOM

Michael McCann, Adrian Johnston (2008), SECOM, UCI Machine Learning Repository. https://archive.ics.uci.edu/dataset/179/secom ; https://doi.org/10.24432/C54305

공식 메타데이터: 1567 instances, 591 features, 104 failures, 결측치 존재, CC BY 4.0. 공식 다운로드는 약 1.9 MB ZIP, 개별 secom.data 약 5.1 MB, secom_labels.data 약 39.7 KB로 안내한다. 시험 시각과 pass/fail label 및 센서 측정은 있지만, 해당 웨이퍼의 전후 방문 시각, 공정간 승인 시간 한계, hold 및 재작업을 연결하는 추적 키가 없다. 원시 시계열의 운영상태·고장 주입 인과 정보도 not found.

활용: AMS 센서 탐지·결측·클래스 불균형 처리를 검토하는 별도 시험으로만 사용한다. 이 데이터로 Q-time 처분 확률이나 디스패치 action의 반사실적 결과를 학습할 수 있다는 주장에 대한 음성 대조군으로 삼는다. 팹 공개 센서 데이터 수가 늘어도 품질 시간 제약 trace가 추가된 것은 아니다.

## 5. 정적 시간 제약 오라클 및 경진대회 자료

### 5.1 Job-shop with time lags: 제약 검산의 독립 계통

A. Caumond, P. Lacomme, N. Tchernev (2008), A scheduling problem with time lags and a generalization of the job-shop problem, Computers & Operations Research 35(7), 2331–2356. 저자 데이터 배포/정오표: https://perso.isima.fr/~lacomme/site3/Job_Shop_TL.html ; 다운로드 https://perso.isima.fr/~lacomme/site3/doc/JSTL.zip .

Lawrence 계열 job-shop에 시간 지연을 부가한 합성 정적 scheduling 자료이다. 원 논문 최대 지연 정의에 맞춰 가공 순서·단일 설비 점유·허용 최대시간을 시험할 수 있다. 저자 웹사이트의 정오표는 la02_0_2=673, la03_0_2=630, la04_0_2=619로 Table 6의 값을 고친다. 공식 ZIP 다운로드 링크는 확인했으나 파일 내용/크기/정확한 인스턴스 총수/데이터 라이선스는 not found. 정오표 때문에 다른 논문에 인쇄된 값을 무조건 oracle로 복사하지 않는다.

보조 결과 자료: Soufiane Aallaoui (2024), Mendeley Data v2, https://data.mendeley.com/datasets/vf37hjtk2n/2 , CC BY 4.0. la01~la08 관련 알고리즘 결과 자료로서 원 job-shop 인스턴스의 대체물이 아니다. 인스턴스 동일성, 목적함수, 단위가 일치하는 경우에만 교차 비교하며 원 자료/정답 일치성 전체 검증은 not found.

### 5.2 MiniZinc RCPSP/max

RCPSP/max는 renewable resource capacity와 활동의 최소/최대 start-to-start 간격을 함께 제한하는 정적 문제이다. https://www.om-db.wi.tum.de/psplib/data.php ; https://github.com/MiniZinc/minizinc-benchmarks/blob/master/rcpsp-max/rcpsp_max.mzn . PSPLIB의 원 RCPSP/max 배포 경로 일부는 접근 실패했으나 MiniZinc의 공개 하위 폴더는 실제로 열렸다.

획득: https://github.com/MiniZinc/minizinc-benchmarks/tree/master/rcpsp-max ; https://api.github.com/repos/MiniZinc/minizinc-benchmarks/contents/rcpsp-max . 확인된 20개 .dzn 파일, 모델 rcpsp_max.mzn(5533 bytes), 일부 metadata. 파일 크기는 psp_j10_33.dzn 564 bytes에서 psp_ubo500_34.dzn 250656 bytes까지이다(파일명 속 숫자는 해당 파일의 직접 검산 없이 정확한 작업 수로 단정하지 않음). 모델 헤더는 2010 University of Melbourne 및 NICTA 저작권, COPYING 참조. 조회했으나 root COPYING은 404였다. 모델과 데이터의 명시적 라이선스 조건은 이번 조사에서 not found.

모델의 확인 사항(조회 blob 6c885319da46afce02e07847fbd6ebc441fc0f23):

- dcons의 행이 x+c<=y 차분 제약을 표현.
- 활동 start 배열과 고정 duration, resource별 요구량/용량을 입력.
- cumulative 제약과 일부 redundant disjunctive constraint.
- 모든 활동 종료시각을 objective 이하로 두고 makespan 최소화.

위 동작은 코드 직접 확인이다. https://github.com/MiniZinc/minizinc-benchmarks/blob/master/rcpsp-max/rcpsp_max.mzn

MiniZinc Challenge는 2008년 시작된 일반 CP 경진대회이다. Peter J. Stuckey, Thibaut Feydy, Andreas Schutt, Guido Tack, Julien Fischer (2014), The MiniZinc Challenge 2008–2013, AI Magazine 35(2),55–60. https://www.minizinc.org/challenge/ ; https://challenge.minizinc.org/ . 위 모델/인스턴스와 대회 결과는 solver 비교 자원이며 반도체 팹 Q-time 방출, 품질 처분, 재작업 비용을 함께 평가하는 공개 대회 leaderboard는 not found. 최신 대회의 성능을 우리 팹의 성능이라고 해석하지 않는다.

### 5.3 OR-Tools CP-SAT로 독립 구현

https://github.com/google/or-tools ; https://github.com/google/or-tools/blob/stable/LICENSE ; https://github.com/google/or-tools/blob/stable/examples/python/rcpsp_sat.py ; https://github.com/google/or-tools/blob/stable/ortools/scheduling/rcpsp.proto . Apache-2.0 소프트웨어. RCPSP example은 .sch 유형을 포함한 입력과 mode-dependent delay를 다룬다. 예제의 모든 납기/처분/확률 모델 구현 여부를 proto 필드의 존재만으로 단정할 수 없다. 별도 Q-time fab trace/benchmark download는 not found. pip install ortools 후 버전 잠금 및 예제 실행을 권고하지만 이번 설치·실행은 하지 않았다.

두 독립 모델의 공통 계약을 다음과 같이 작성한다(우리의 대수적 도출).

$$C_a=S_a+p_a,\qquad S_b\ge C_a+\tau_{ab}.$$
$$S_b-C_a\le Q_{ab}\iff S_a\ge S_b-(p_a+Q_{ab}).$$

S,C,p,tau,Q는 같은 시간단위. 첫 번째는 최소 순서/이동 간격, 두 번째는 완료→시작 최대 경과시간. RCPSP의 start-to-start 차분 제약으로 표현하려면 forward edge weight p_a+tau_ab, reverse edge weight -(p_a+Q_ab)를 둔다. 고정 p_a에서 정확하며 선택 설비에 따라 p_a가 달라지면 선택 모드에 종속되게 한다. 모든 차분 제약을 s_v>=s_u+d_uv로 표현할 경우 양의 가중치 합을 가진 방향 사이클은 불가능(합하면 0>=양수). 자원 제약까지 있는 경우 양의 사이클 부재만으로 충분하지 않으므로 cumulative/NoOverlap 등을 별도로 검증한다. 관련 코드: https://github.com/MiniZinc/minizinc-benchmarks/blob/master/rcpsp-max/rcpsp_max.mzn ; https://github.com/google/or-tools/blob/stable/examples/python/rcpsp_sat.py

$$\sum_{j:S_j\le t<C_j} r_{jg}\le R_g\quad \forall g,t.$$

r_jg는 활동 j가 요구하는 자원 g 단위, R_g는 용량. 병렬 batch는 로트를 각각 별도 설비로 모델링하지 말고 공동 batch interval과 호환/정원 규칙을 적용한다. 이 수식을 충족하는 스케줄은 고정 스냅숏의 가능성을 보여준다. solver 상태 FEASIBLE은 증명된 최적과 다르며, UNKNOWN은 불가능의 증명이 아니다. https://developers.google.com/optimization/cp/cp_solver

테스트 선택: 같은 인스턴스를 MiniZinc와 CP-SAT에 넣어 일정의 모든 edge와 자원 제약을 별도 checker로 검산한다. 가능한 작은 인스턴스는 완전열거를 추가한다. 미래 고장·랜덤 서비스가 이미 알려진 정적 최적해를 실제 온라인 정책의 정보 조건과 혼동하지 않는다. 이것은 offline oracle이며 120초 안의 AMS 온라인 what-if 후보 수를 증가시켰다는 주장이 아니다.

### 5.4 다른 오래된 팹 모형을 재사용할 때

Bauer, Umgelter, Schlereth, Bauernhansl, Sauer (2023), Applied Sciences 13(6),3615, https://doi.org/10.3390/app13063615 ; https://www.mdpi.com/2076-3417/13/6/3615 . CoJoSim 연구는 MIMAC 기반 반도체 모형의 유연한 모델링을 설명하고 Siemens Plant Simulation을 이용한다. 원 MIMAC1의 2 products 및 83 tool groups를 69개로 묶은 모형, 48 wafers/lot, 4000 starts/week, 2:1 mix 등의 모형 설정을 보고한다. 이러한 압축은 집계 부하 실험에 유용할 수 있지만 세부 Q-time 자원 경합은 달라질 수 있다. 실행 소스·전체 입력 파일·명시적 공개 데이터 라이선스 not found(논문의 data availability 문구 및 모형 설명 기준). 실제 공장 trace와 혼동하지 않는다.

Fowler & Robinson (1995), Measurement and Improvement of Manufacturing Capacities (MIMAC): Final Report, SEMATECH 95062861A-TR; NIST의 모듈형 wafer fab simulation 연구 https://www.nist.gov/publications/framework-standard-modular-simulation-application-semiconductor-wafer-fabrication . 원 MIMAC 데이터 배포판 전체의 현재 다운로드/정확한 라이선스는 not found. 이번 권고에서는 입수 가능성이 더 명확한 SMT2020/CJS를 먼저 사용한다.

## 6. 시간 사양·성과의 근거 등급 및 데이터 스키마

### 6.1 수치의 출처를 섞지 않는 규칙

| 수치 또는 결과 | 범주 | 출처/한계 |
|---|---|---|
| 1,2,4,5,6,8,10,16,24 hr | 공개 LVHM 경로 모형 입력 | 기존 보고서의 변환 텍스트 집계, https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_LVHM ; 실제 승인값 아님 |
| 200 min wet bench→furnace | 공개 단순화 논문의 설정 | Yedidsion et al. (2022), WSC https://www.informs-sim.org/wsc22papers/333.pdf ; 위반 로트도 계속 처리한 실험 |
| 기본 CQT BASE 17.5%, QTCR 9.4% | 특정 SMT2020 실험의 완료 구간 위반율 | https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf ; BASE는 순수 FIFO 아님, 처분/양품 장부 not found |
| ST Catania OEE 약 7% 증가 | 저자의 실제 적용 성과 보고 | https://doi.org/10.1504/IJOR.2020.104222 ; 공개 원시자료 및 정확한 효과 재현 not found |
| TAKT Clean/Coat/Exposure/Develop/Etch/Metrology 및 후공정별 공정 승인 max Q-time, 보존 모드, 실제 rework 성공률, scrap 원가 | 실제 제품/레시피 사양 | not found |

합의된 개념: max-lag는 납기와 구별되는 공정간 제약이다. 조건부 연구 성과: 특정 모형에서 우선순위·release가 유리하다. 산업 관행 자료: 제품·공정 조건에 따라 재작업 또는 폐기 가능. 논문/벤치마크 숫자만으로 물리적 열화의 허용시간과 원가를 정하는 일은 근거가 부족하다. https://doi.org/10.1080/00207543.2020.1711984 ; https://doi.org/10.1504/IJOR.2020.104222 ; https://www.sebastian-knopp.de/thesis-knopp.pdf

### 6.2 공개 자료에서 TAKT로 가져올 계약

다음은 데이터 manifest 설계 제안이며 외부 표준으로 확정된 내용이 아니다. 12단계 화면은 내부의 재진입 방문 및 하위 공정과 분리한다. 경로 방문은 같은 equipment family를 여러 번 방문해도 별도 ID이다. 특히 노광 후 실제 PEB 같은 별도 기준 이벤트가 데이터에 없다면 다른 공정을 대신 붙여 Q-time 사양을 검증했다고 주장하지 않는다.

| 데이터 테이블 | 필수 열 |
|---|---|
| manifest | source_url, revision, sha256, license_scope, file_size_bytes, access_date, original_or_overlay, unit_map, evidence_class |
| route_visit | product, route_revision, visit_id, sequence, equipment_family, qualifications, recipe_revision, duration_distribution |
| qtime_spec | link_id, source_visit/event, target_visit/event, max_elapsed_s, warning_s, clock_type, storage_condition, disposition_rule, evidence_class, spec_revision |
| initial_wip | lot_id, wafer_qty, route_visit, active_link_id, anchor_ts, deadline_ts, hold_state, attempt_id, lineage |
| event_log | event_id, sim_ts_s, lot_id, attempt, event_kind, visit, machine/vehicle, resource_start/end, hold_reason, authorization, before/after quantity |
| policy_decision | observation_ts, available_features, candidate_set, chosen_action, predicted_p, actual_action, reject_reason, runtime, policy_version |
| disposition | original_lot, violation_event_ids, decision, authorized_by, rework_route, inspection, scrap_qty, good_qty, cost_basis |

Engineering hold는 물리적으로 시간이 멈춘다는 뜻이 아니다. 안전 영역의 아직 시작하지 않은 링크와 이미 활성화된 링크의 hold를 구별한다. 보존 환경에서 시계 일시 정지를 허용할 수 있는 실제 승인 규칙은 not found; 기본 연구 모형은 경과시간이 계속되는 것으로 가정한다. 출처(개념 근거): https://doi.org/10.1080/00207543.2020.1711984 ; https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf

초기 WIP에 이미 진행 중인 링크의 anchor A가 있으면 release 의사결정 시 잔여시간 D-t를 계산할 수 있다. 신규 링크는 아직 실제 A가 없고 미래 설비 가동 상태·이동 시간도 알 수 없으므로 확률을 예측한다. 저장된 미래 DES 이벤트를 읽는 oracle을 실제 정책 입력으로 제공하지 않는다.

$$D_l=A_l+Q_l,\quad R_l(t)=D_l-t,\quad V_l=\mathbf1[E_l>D_l].$$

A,E,D,t는 절대시각[초], Q,R는 기간[초], V는 무차원. E가 아직 없고 t>D인 경우 이미 위반이 발생했음을 기록하며 만료 직후 hold 및 처분 규칙을 별도 이벤트로 처리한다. 정확한 한계 E=D는 준수로 보는 연구 규약(실제 사양의 포함/배제 규칙은 별도). rework는 승인 경로와 새로운 attempt ID를 만들며 물리적 복구 근거가 있는 링크만 다시 시작한다. 원본 위반 사건은 지우지 않는다.

## 7. 공개 입력을 활용한 실행 시험 사다리

아래 모든 수치 중 명시적으로 합성이라고 표시한 것은 공정 사양이나 관측된 TAKT 결과가 아니라 우리가 선택한 테스트 fixture이다.

| 단계 | 재사용 입력/도구 | 검사 | 완료 증거 |
|---|---|---|---|
| T0 | 합성 소형 로트 | 시계·경계·hold·재작업 | 손계산 예상 이벤트와 동일 |
| T1 | JSTL/MiniZinc/CP-SAT | 최소/최대 lag·자원·불가능성 | 독립 checker의 제약 검사, solver 상태 |
| T2 | 공개 CJS 15 산업+15 합성 | 실제 유래 batch·setup·자격 및 합성 max-lag overlay | 수량/자원 불변성, 원본 목적값 비교 |
| T3 | SMT2020/PySCFabSim | 전체 재진입·복수 믹스·고장·경로 변환 | 동일 믹스 정책 매트릭스 및 원본 대비 |
| T4 | SMAT2022 | 운반·포트 경쟁 및 이동시간 | 이동을 생략한 대조군과 비교 |
| T5 | 학습형 package, GSACO | 고정 snapshot 및 저비용 후보 순위 | CQT correctness 통과 후 정책 비용 |
| T6 | TAKT 내부 fault seed 및 보류 믹스 | AMS 조치 가능성·실제 해결 경제성 | 같은 판/시드 action-hold 비교 |
| T7 | 실제 품질/공정 승인 자료 | Q-time 물리·처분·계수 교정 | 독립 실측 trace; 현재 not found |

자료 출처: https://perso.isima.fr/~lacomme/site3/Job_Shop_TL.html ; https://github.com/MiniZinc/minizinc-benchmarks/tree/master/rcpsp-max ; https://github.com/sebastian-knopp/cjs-instances ; https://github.com/prosysscience/PySCFabSim-release ; https://github.com/kwoo-lee/SMAT2022 ; https://github.com/ingambe/RL4SemiconductorFabSched ; https://github.com/prosysscience/GSACO .

### 7.1 독립 검산 fixture: 새로운 합성 사례

| 시험 | 합성 입력 | 정답 또는 불변성 |
|---|---|---|
| 최대시간 경계 | anchor=100s, Q=60s, target=160s/161s | 0/1 위반, 뒤의 초과량 1s |
| 시간 원점 변경 | 위 모든 절대시각에 +10000s, Q 유지 | 동일 위반 및 지연; 파생 코드의 결함 후보 노출 |
| 두 링크 같은 출발 | A 종료 100s, B/C 마감 160/220s, B 시작 150s, C 시작 221s | B 성공, C 위반; B 처리 후 C가 사라지면 실패 |
| 재진입 | 장비 X를 visit 2와 visit 8에서 방문 | 링크 target=8은 visit 2에서 종료될 수 없음 |
| hold | 활성 링크 중 30s hold, 그 사이 deadline 경과 | 검증된 clock pause 규칙 없으면 위반 |
| 만료 후 미완료 | target가 없는 상태에서 deadline 경과 | 위반 타이머 기록, 완료 시점에만 계상하는 구현 실패 |
| 배치 | batch capacity 2, 세 로트 동시에 처리 요청 | 두 로트 이하 또는 실제 두 배치; 가공 시작 시점이 target |
| 추가 재작업 | 두 번의 10s 방문과 재검사 5s를 추가 | 원 설비 20s, 검사 자원 5s 추가; 방문 중복의 양품 산출 금지 |
| 폐기 | 동일 25-wafer lot에서 두 링크 위반 후 폐기 | scrap 수량 25, 50 아님; 양품 0; 이미 소비한 용량 유지 |
| feasibility | 두 작업 동일 단일 설비, 고정 p와 너무 작은 상한 | 불가능(완전열거/CP-SAT 교차검산) |
| safe wait | 미방출로 violation 0, 전체 수요 10로트, 양품 0 | 정책 채택 기각; 분모 삭제로 개선 금지 |
| 복원 | 활성 마감·hold·타이머·RNG 저장/복원 | 같은 이벤트 재생 시 동일 이력 |

이 fixture는 파생 코드와 독립 oracle 모두에 적용할 검증 계약이다. 실제 실행 결과 not found. 검산 시 로그에서 A/E를 직접 다시 추출하여 simulator 내부 violation flag와 대조한다. CSV에 시간대나 초/분/시간 변환이 들어 있다면 단위를 명시하며 반올림에 따른 경계 판정 변화를 별도 표시한다.

### 7.2 위반 확률과 양품 처리량 손실 — 데이터 측정 정의

동일 관측 snapshot X에서 후보 release a의 위반확률을 독립 시나리오 M개로 계산할 때:

$$\hat p_i(X,a)=\frac{1}{M}\sum_{m=1}^{M}\mathbf1[\exists l\in L_i: E_l^{(m)}>A_l^{(m)}+Q_l].$$

i는 로트, l은 링크, m은 시나리오, L_i는 해당 경로의 제약 집합. 중첩 제약의 상관을 독립으로 가정하지 않는다. 아직 진행하지 않은 이벤트의 deadline은 예측과 관측을 구별한다. sampling 기반 방출 근거: https://doi.org/10.1080/00207543.2020.1711984 . 이 식은 우리 측정 정의이다. 정책 입력의 위험 예측기는 독립 holdout에 calibration을 수행하고, 위반하지 않은 미방출 로트를 성공 라벨로 추가하지 않는다.

$$\hat P_{\rm resolved}=\frac{N_{\rm violated}}{N_{\rm resolved\ links}}.$$

분자는 해당 분모에 포함된 실제 판정 가능 링크의 위반수, 분모는 만료 또는 종료 등으로 판정이 난 링크 시도 수. 마감 전 아직 진행 중인 것은 censored, anchor 미발동은 not activated, 폐기 등으로 다른 링크가 종료된 것은 competing termination으로 구분한다. 완료 링크만 세는 기존 benchmark 지표와 같은 것은 별도로 출력한다. 동일 제공 수요 코호트의 양품/미방출/미판정도 함께 제공하여 정책별 분모 변화를 드러낸다.

$$TH_g=N_{\rm good\ wafers}/H,\qquad Loss_{TH}=(TH_{g,A}-TH_{g,B})/TH_{g,A}.$$

H는 측정 시간[hour 또는 day를 명시], TH_g는 wafers/time, Loss_TH는 무차원이며 기준 처리량이 0이면 not defined. 양품은 최종 승인되고 유일한 wafer identity로 센다. 단순 공정 처리 횟수, 모든 완료 lot, OEE와 구분한다.

재작업이 소모하는 공유 용량을 직접 검산할 식(우리 대수적 용량 상계):

$$A_g=\int_0^H m_g(t)\,dt,\quad W_g=E[B_g^{(0)}+\sum_{r=1}^{N_R}B_g^{(r)}],\quad \lambda W_g\le A_g/H.$$

g는 설비군, m_g(t)는 시각 t의 가용 설비 대수, A_g는 machine-hour, B_g는 신규 외부 로트 한 개가 소모하는 해당 군의 machine-hour, N_R은 실제 재작업 횟수, W_g는 기대 machine-hour/외부 lot, lambda는 외부 lot/hour. B_g에는 실제 사용한 검사·셋업 등도 배분하며 공동 batch의 동일 machine interval은 한 번만 센다. 안정적인 장기 유량과 유한 기대 작업량을 가정한다. 초기 WIP·미완료·동적 병목이 있는 유한기간의 정확한 처리량 예측식이 아니다.

웨이퍼 수가 동일한 로트, 장기 정상상태, 폐기 비율 s일 때 양품 로트 환산 상계:

$$TH_{\rm good\ lot}\le(1-s)\min_g\frac{A_g}{H W_g}.$$

양품 처리량의 실제 관측과 이 상계를 구별한다. 재작업이 항상 동일 방문 부담을 반복하고 실패 확률 r이 독립·상수이며 통과까지 무제한 재시도하는 합성 예에서는 E[N_attempt]=1/(1-r). r<1 조건이며 실제 재작업의 횟수 제한·비정상 복구·폐기 조건에 그대로 적용하지 않는다. 실제 재작업 때문에 방문률이 증가하는 근거: Robinson & Giglio (1999), WSC, https://informs-sim.org/wsc99papers/127.PDF ; Knopp thesis 5장 https://www.sebastian-knopp.de/thesis-knopp.pdf . 모든 r,s,원가를 실제 팹에서 측정할 자료는 not found.

### 7.3 품질 처분이 켜진 비용 장부

$$J=J_{\rm normal}+J_{\rm rework}+J_{\rm inspection}+J_{\rm hold}+J_{\rm scrap}+J_{\rm backlog}+J_{\rm delivery}.$$

항은 동일 비용단위이며 실제 공정·설비시간과 수량 기반으로 정의. 정상 가공비에 이미 포함된 자원시간을 기회비용으로 이중 계상하지 않는다. 재작업이 기존 생산을 밀어내는 효과는 공유 자원 점유를 통해 실제 양품·납기 지표에 반영한다. 유한 지평의 미방출/미완료 수요와 보류 재공은 정해진 terminal 처리 또는 별도 drain에서 회계적으로 남긴다. 동일 웨이퍼의 scrap은 한 번만 계산하고 손실가치 산정에 sunk cost가 중복되지 않도록 한다.

수량 보존:
$$N_{\rm initial}+N_{\rm offered}=N_{\rm unreleased}+N_{\rm WIP}+N_{\rm good}+N_{\rm scrap}.$$

측정 종료 시 고정 cohort에 대한 wafer count를 맞춘다. 재작업은 우변의 WIP 내부 이동이고 새로운 외부 투입이 아니다. split/merge는 lineage로 수량을 유지한다. 양품 수에 아직 검사 전인 로트를 포함하지 않는다. 근거 방향: Knopp thesis는 scrap proxy의 중복과 제거 시 용량 효과를 스스로 지적한다. https://www.sebastian-knopp.de/thesis-knopp.pdf . 위 식 및 비용 항 분리는 TAKT의 검수 제안이고 실제 계수는 not found.

## 8. FIFO 대 Q-time-aware release: 보류 믹스 재현 계약

### 8.1 비교군을 분리하고 같은 믹스에서 시험

| 팔 | 터널 진입 방출 | 터널 내부 선택 | 목적 |
|---|---|---|---|
| A | 기준 무제한 또는 기존 release(사전 명시) | 순수 FIFO, 공통 자격/안전 제약만 | 직접 기준 |
| B | Q-time-aware gate | A와 동일 FIFO | release 효과 분리 |
| C | A와 동일 release | 잔여시간/위험 aware priority | dispatch 효과 분리 |
| D | Q-time-aware gate | C와 동일 priority | 결합 효과 |

FIFO의 key는 eligible queue arrival time, 고정 tie breaker, 안전·자격 규칙이다. 논문의 hierarchical FIFO(우선순위·CQT 항 있음)는 별도 E arm으로 재현하고 A와 명칭을 섞지 않는다. 근거: https://github.com/ingambe/RL4SemiconductorFabSched/blob/master/simulation/dispatching/dispatcher.py ; https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf .

모든 팔에 공통인 두 평가 모드:
- M0: 위반 기록만 하는 논문 호환 및 알고리즘 sanity check.
- M1: 만료→engineering hold→권한 있는 처분→실제 재작업·검사·scrap·공유 용량·비용 반영. 진짜 채택 판정.

정책이 실제 hold를 해제하는 action을 포함하려면 승인된 레버와 규칙으로 제한한다. 승인 사양을 완화하거나 시계를 멈춰서 개선하는 행동은 비교 대상에서 배제한다. 재작업·폐기 확률/비용의 현실적 범위가 없을 때는 합성 민감도 실험으로만 표시하고 robust한 방향성을 검토한다.

### 8.2 제품 믹스와 시드의 분리

제안: 개발군은 LVHM route 및 사전 지정 product share, holdout은 미사용 믹스 벡터 및 HVLM/engineering 변형의 일부를 통째로 잠근다. 같은 제품의 다른 시드는 stochastic replication일 뿐 다른 product mix 검증이 아니다. 서로 다른 믹스가 설비 수·WIP까지 바꿀 경우 이를 cross-fab transfer로 분리하고, 동일 설비와 route에서 share만 변경한 시험도 별도로 만든다. SMAT 이동 유무는 동일 팔에서 통제한다. 공개 데이터: https://doi.org/10.1109/TSM.2020.3001933 ; https://github.com/kwoo-lee/SMAT2022 .

학습에 쓰지 않은 제품군, 신규 경로·부하·고장 패턴을 별도 OOD 시험으로 두고 threshold, 예측기, 정책 파라미터는 test 전 동결한다. 가중치나 Q-time 설정을 보류 결과에 맞추어 수정하면 그 묶음은 다시 개발군으로 간주하고 새 holdout을 사용한다.

쌍별 동일 initial WIP 및 deadline, 외부 주문, 예정 PM, 환경·외생 고장을 공유한다. 난수 호출 순서가 정책별로 달라질 수 있으므로 제품/로트/방문/시도/자원·이벤트 키를 사용해 common random numbers를 구성한다. 추가 재작업과 그로 인한 내생 부하 자체는 같게 강제하지 않는다. 시작 상태는 공개 package의 pickle을 검증한 뒤 별도 포맷으로 저장하며 이미 활성화된 Q-time의 실제 A를 누락하지 않는다. 이 프로토콜은 제안이다.

### 8.3 기각 계약 및 불확실성

fixed cohort 및 동일 믹스 m, seed pair k에 대해 A와 B의 차이를 계산한다.

$$d_{V,k}=v_{A,k}-v_{B,k},\quad d_{G,k}=TH_{g,B,k}-TH_{g,A,k},\quad d_{J,k}=J_{B,k}-J_{A,k}.$$
$$\bar d=\frac1n\sum_k d_k,\quad s_d^2=\frac{\sum_k(d_k-\bar d)^2}{n-1},\quad CI_{95}=\bar d\pm t_{0.975,n-1}\frac{s_d}{\sqrt n}.$$

v는 사전등록한 fixed cohort 위반지표와 링크 판정 분모를 함께 보고, g는 양품 산출, J는 전체 비용. 통계 단위 n은 독립 seed pair 수이고 같은 run의 여러 로트를 독립 실험으로 세지 않는다. 짝 차이의 t 근사가 부적절하면 짝 단위 재표본화 및 사전 정한 다중판정 절차를 사용한다. 반복 수는 pilot에서 짝 차이 분산·최소 효과로 정하고 논문의 반복 수를 무조건 답습하지 않는다.

| 판정 | 제안 조건 |
|---|---|
| 위반 감소 | LCB(d_V)>사전 지정 최소 개선; 미방출 증가만으로 발생한 감소 배제 |
| 양품·납기 | LCB(d_G)>=-사전 지정 양품 비열등 margin; CT·정시·backlog도 제한 |
| 비용 | UCB(d_J)<=사전 지정 비열등 margin(순비용 절감 목표면 UCB<0) |
| 처분 켜짐 | M1에서도 위반 감소와 양품·경제성 유지, M0만 개선이면 기각 |
| 보류 믹스 | 각 중요한 사전 등록 믹스에서 계약 만족. 표본 부족/CI 불충분이면 채택 보류 |
| 무결성 | 시간 원점/중첩/재작업/물량/자원 장부 테스트 실패 시 결과 무효 |

수치 margin, 비용 계수 및 실제 TAKT holdout 성과는 not found. 이 기준의 구조는 연구자 제안이며 프로젝트 소유자의 사전 승인이 필요하다. 특히 단순 위반 최소화가 지나친 gate 폐쇄를 유도하는 것은 기존 연구에서도 동기를 확인할 수 있다. https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf ; https://www.informs-sim.org/wsc22papers/333.pdf . 실제 처분 후 개선이 사라졌다는 증거와, 표본 부족 때문에 개선 여부를 알 수 없다는 상황을 분리한다.

### 8.4 AMS에 재사용 근거를 연결하는 방법

사용자 내부 수치(약 79초 per candidate, 120초 예산)상 여러 번의 전체 팹 rollout을 무조건 요구하는 대신, 공개 소형 인스턴스로 미리 정확성을 확인한 빠른 검산기와 작은 터널 risk estimator를 후보 사전선별에 사용한다(제안). 느린 물리 평가 전에 다음을 판단한다: 해당 로트의 활성 deadline·위반 이유가 실제 장비 고장인지, 배치 대기·자격·이동·기존 engineering hold인지, 가능한 action이 있는지. 공정 사양 변경은 운영 레버로 만들지 않는다. 승인된 유지보수의 중복 추천, 자연 종료된 사건의 허위 해결을 분리한다.

AMS 단계 연결: 상태 식별에는 로트 방문/hold와 설비상태를 직교하게 넣고, 정보 간격/PCA는 센서에 적용하되 시계는 이벤트에서 직접 계산한다. 순위와 fishbone에는 CQT 위반의 경쟁 자원·운반·hold의 구체적 이벤트 링크를 포함한다. 확률나무는 위반 위험과 처분 확률 및 불확실성을 분리한다. 관리 경로와 레버 추천은 실제 허용된 release/재스케줄/운반 우선순위/자격 대체설비만 사용한다. 신호만 있는 SECOM으로 조치의 인과 성공을 보증하지 않는다. 데이터 근거: https://archive.ics.uci.edu/dataset/179/secom ; https://github.com/sebastian-knopp/cjs-instances ; https://doi.org/10.1080/00207543.2020.1711984 .

실제 end-to-end 해결률 개선, AMS 후보 평가시간 단축, 제조 공정별 확률 보정은 모두 not found(이번 조사의 실행 범위 밖).

## 9. 재현 패키지의 최소 납품 규격과 조사 한계

TAKT 자체 공개/내부 benchmark 결과를 이후 재사용하려면 다음을 묶는다(제안).

| 납품 파일 | 요구 |
|---|---|
| sources.json | 원본 URL·파일 revision·byte·SHA256·권리 범위·조회일·사양/합성 구분 |
| conversion_report.csv | 원본/변환 경로 수·제약 수·단위·불일치·미해결 |
| immutable_inputs/ | 접근 허용된 데이터 또는 다운로드 스크립트, 별도 합성 overlay |
| oracle_cases/ | 손계산 fixture, CP/MiniZinc 독립 입력·해·제약 checker |
| frozen_experiment.yaml | 믹스·시드·warm-up·측정/drain·팔·품질 모드·비열등 margin·원가 |
| event_log.parquet 또는 CSV | 모든 로트의 시간·링크·hold·처분·자원·수량 이력 |
| paired_results.csv | 팔/믹스/시드별 분모·위반·양품·재작업·scrap·비용·runtime |
| verify.md | 성공/실패/불확실/미검증·소스 버전·known defects·하드웨어·재현 명령 |

재현 가능한 근거의 가장 큰 공백은 산업적 승인 시간과 품질 처분의 동시 관측이다. 공개 CJS는 실제 MES 유래지만 시계와 처분 라벨이 없다. SMT2020은 실행 가능한 설계 benchmark, SMAT2022는 물류 확장, RCPSP/max는 독립 제약 oracle, SECOM은 센서 데이터라는 역할 분리가 이번 조사에서 확인한 핵심이다.

조사상 제한: 원 보고서를 읽고 새로운 데이터·코드·산업 논문을 우선 선택했다. SMT2020 원 배포 페이지 일부 재접근 실패, JSTL ZIP 및 XLSX/PKL/PT 바이너리의 내용 실행 검증 미수행, 논문 PDF 일부 화면 조회는 cache miss로 실패하여 접근 가능한 전문 텍스트·표·공식 초록으로 확인했다. 라이선스 not found 항목에는 사용 허가를 부여하지 않았다. 실제 public raw trace(동일 로트의 승인 Q-time + 시간 이력 + hold + rework + scrap + 양품 + 비용), 실제 recipe qualification 및 disposition 계수, end-to-end Q-time fab 경진대회, TAKT 실행 성과는 not found. 공개 코드 결함은 정적 판독 단계이며 historical commit에서 실행 재현한 것이 아니다. 후보를 선택하고 시험 사다리·비교군·M0/M1·합성 fixture·기각 기준 구조를 구성한 것은 이 보고서의 판단이다.

## 10. 이번 시각이 TAKT에 바꾸는 것 — 최종 권고 및 출처

| 변경 권고 | 근거 URL |
|---|---|
| 원 SMT2020과 변환본을 별도 provenance로 관리하고 264/274 구간 차이를 검수 실패 후보로 유지 | https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf ; https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_LVHM |
| 실제 MES 유래 CJS 15개를 batch/setup/자원 시험에 추가하되 Q-time overlay를 합성으로 명시 | https://github.com/sebastian-knopp/cjs-instances ; https://doi.org/10.1016/j.ejor.2017.04.050 |
| 최대시간 차분 제약을 독립 oracle로 검산하고, 정오표·feasibility 상태를 확인 | https://perso.isima.fr/~lacomme/site3/Job_Shop_TL.html ; https://github.com/MiniZinc/minizinc-benchmarks/tree/master/rcpsp-max ; https://github.com/google/or-tools/blob/stable/examples/python/rcpsp_sat.py |
| RL 파생 코드도 기간/절대시각 혼용·단일 활성 링크를 시험한 뒤 사용 | https://github.com/ingambe/RL4SemiconductorFabSched/blob/master/simulation/classes.py ; https://github.com/ingambe/RL4SemiconductorFabSched/blob/master/simulation/instance.py |
| SMAT2022의 운반/포트 경쟁을 CQT 시계와 재작업 자원에 포함 | https://github.com/kwoo-lee/SMAT2022/blob/main/README.md |
| 복수 위반 로트의 scrap 중복 비용을 금지하고 실제 재작업·후속 용량을 점유시키는 M1 장부를 필수화 | https://www.sebastian-knopp.de/thesis-knopp.pdf ; https://doi.org/10.1504/IJOR.2020.104222 |
| 보류 product mix별 FIFO 대 release/dispatch 2×2 비교를 하며 M1에서 위반 감소가 사라지거나 양품/경제 조건이 깨지면 기각 | https://www.sce.carleton.ca/faculty/wainer/papers/inv166s1.pdf ; https://doi.org/10.1080/00207543.2020.1711984 |
| 승인된 실제 품질 자료 없이 벤치마크 Q-time을 제품 사양으로 채택하지 않음 | https://doi.org/10.1109/TSM.2020.3001933 ; https://link.springer.com/article/10.1007/s10845-025-02572-x |
