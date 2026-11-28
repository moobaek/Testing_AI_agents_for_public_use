---
id: F106-webgpt-data
question_id: F106
domain: factory-sim
source: webgpt-data
title: 간접 정비 레버가 영향을 주기까지의 시차
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 인력 상한·주기 조정이 시험 구간에서 효과 0
---
# F106 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 정비 인력·예방정비 주기 변경의 효과 발현시간: 공개 자료로 어디까지 검증할 수 있는가

조사일: 2026-11-29. 대상: TAKT / AMS 반도체 12공정 및 공장 공통 정비 레버. 조사 관점: 공개 데이터, 벤치마크, 재현 패키지, 오픈소스. 딥리서치 미사용.

## 0. 결론 및 기존 F106과의 차이

기존 F106 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md (GitHub 플러그인으로 master에서 직접 읽은 blob b401c073648810eafc2932ec991515556889bd23)는 표준·대기행렬·검열·쌍 비교 및 NYC AMPS와 SMT2020을 다뤘다. 이 보고서는 그 내용을 반복하기보다 새로 확보한 공개 재사용 자료와 실제 검사 절차에 집중한다.

**결론: 정비 인력/PM 주기 변경에 따른 최초 영향시간을 검증하려면 한 개의 데이터셋이 아니라 역할이 다른 증거들을 계층화해야 한다.** 실제 정비 작업·노동시간의 부분 보정에는 FMUCD, 기술자별 일일 근무창과 작업 릴리스에는 TDC-NET, 계산 성능과 작업 제약에는 FM-DispatchBench 및 ROADEF, 정책 활성·정비 주기·종료 검열에는 WOMBAT, 생산 파급에는 PySCFabSim을 권고한다. 이들 자료는 동일 공장의 서로 연결된 실측 자료가 아니므로 합쳐서 현실의 정책 인과효과를 주장할 수 없다.

특히 이번에 새로 확인한 FM-DispatchBench는 4,986개 공개 인스턴스와 독립 검사기, 실험 프로토콜, 결함 및 수정 기록을 제공한다. 다만 원자료가 실제 CMMS라는 사실과 인력 배정·개입 결과가 실제로 관측됐다는 사실은 다르다. 연구진도 용량을 노동량으로 추정하고 작업 시작일 의미를 수정하였다. 출처 https://github.com/NTUZZH/FM-Scheduling 및 https://github.com/NTUZZH/FM-Scheduling/blob/main/docs/protocol.md.

동일 반도체 공장에 대한 시간별 작업지시·전체 실제 교대(유휴 포함)·자격·정책 승인 및 활성 버전·설비 복구·생산 정지 이력이 모두 결합된 공개 데이터: **not found**. 인력 또는 주기 변경 결정에서 최초 영향 작업까지의 범용 실측 p50/p90: **not found**.

프로젝트 제공 수치(01-FACTORY-SIM-BRIEF.md, F106 질문; 외부 원본 검증 URL not found): 검출 59/65, 정확 설비 14/71(복수 42/71), 정확 원인 8/71, 연결 레버 7/71, 실제 해결 0/81. 실제 고장 설비 직접 정비 5/5 해소, 최상위 의심 설비 적중 16/92. 후보 평가 약 79초, 의사결정 계산예산 120초. 서로 다른 분모를 한 표본으로 합치지 않는다. 정비 정책 지연, 정확 장비 선택, 변경 가능한 레버, 물리 해소, 경제적 성공을 구분한다. 79초는 벽시계 계산시간이지 공장 정책 발현시간이 아니다.

## 1. (a) 공개자료를 연결하기 위한 관측 계약

### 1.1 관측 단위와 결정 당시 정보

아래 정의는 기존 F106의 목표량을 실제 공개 파일 열에 매핑하기 위한 본 연구의 제안이다. 근무일 및 작업창을 가진 실제 문제 인스턴스의 예: https://doi.org/10.11583/DTU.25886707. 정책의 달력/가동시간 기준 분리 구현: https://nlrwindsystems.github.io/WOMBAT/changelog.html.

| 단위 | 결정 시점에 허용할 정보 | 평가용 결과 |
|---|---|---|
| 정책 결정 1건 | 결정 시각 $t_d$, 대상, old/new, 예정 활성, 잠금 및 취소 조건 | 실제 활성 $t_e$, 미발현/취소 사유 |
| 작업지시 j | 등록 $r_j$, 예상 노동량, 기술, 계획 시작, due/window, 알려진 부품·승인 조건 | 실제 적격 $g_j$, 착수 $s_j$, 종료 $b_j$, 복구 $u_j$ |
| 기술자 m × 근무일 | 식별자, 자격, 계획 근무창, 휴게, 이미 예약된 업무 | 실제 근태, 유휴, 초과근무, 자원 이탈 |
| 설비 i × 상태구간 | 현재 상태, 현재 사용량/나이, 예정 작업, 과거 이력 | 미래 고장, 실제 정지/복구, 후속 생산량 |
| 정책 실험 i | 기준 정책, 초기 상태, 시드 및 사전 추적기간 H | 최초 영향, 누적 정지, 경제성 |

시간은 공통 timestamp 또는 명시된 분/시간. 공장판 tick 길이는 not found이며 물류판 30초를 임의 적용하지 않는다. 노동량은 person-hour, 정지시간은 equipment-hour, 인원은 명으로 별개이다. 작업지시 열 이름만으로 실제 시각의 의미가 확정되지 않는다. FM-DispatchBench의 R4.1 정정 사례에서 WOStartDate는 요청·등록·예정 시작·실착수 중 무엇인지 구별하지 못한다. https://github.com/NTUZZH/FM-Scheduling/blob/main/docs/protocol.md.

### 1.2 증거 등급(본 보고서의 분류)

| 등급 | 확인할 질문 | 적합한 재사용 자료 | 인정하지 않는 결론 |
|---|---|---|---|
| V0 | 시간·단위·식별자·장부가 정확한가 | SimPy, 합성 trace, MetroPT-3 | 실제 정비효과 입증 |
| V1 | 자격·교대·예약·선행·팀 제약을 지키는가 | TDC-NET, ROADEF | 실제 지연 예측 입증 |
| V2 | 작업별 노동 및 기록 경과분포를 보정하는가 | FMUCD | 인력 가용성, 다운타임 실측 추정 |
| V3 | 동일 상태의 두 팔에서 변경이 어떻게 작동하는가 | FM-DispatchBench 응용, WOMBAT, TAKT | 현실의 정책 인과효과 |
| V4 | 실제 정책 전후 예측과 현장 로그가 일치하는가 | 연결된 현장 자료 필요 | 공개자료만으로 12공정 승인 |

이 분류는 표준의 공식 단계가 아니다. 시뮬레이션 검증과 타당성 확인에 관한 기존 F106의 참고 R. G. Sargent (2013), Journal of Simulation 7(1), 12–24, https://doi.org/10.1057/jos.2012.20 ; 독립 검사기의 실제 예: https://github.com/NTUZZH/FM-Scheduling 및 https://roadef.org/challenge/2007/en/instances.php.

## 2. (d) 실제 이력 데이터: 노동량·요청·교대 입력

### 2.1 D1 — FMUCD: 북미 12개 대학의 실제 유지보수 이력

Ashish Kumar Pampana, JungHo Jeon, Soojin Yoon, Theodore J. Weidner (2024), “Comprehensive maintenance dataset of building facilities for planned preventive and unplanned maintenance in North American universities”, Data in Brief 57, 110845. https://doi.org/10.1016/j.dib.2024.110845 ; 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11465139/ ; 데이터 v1 https://data.mendeley.com/datasets/cb8d2nsjss/1 ; https://doi.org/10.17632/cb8d2nsjss.1 ; 라이선스 정부 카탈로그 https://datasetcatalog.nlm.nih.gov/dataset?q=0001353336.

- 취득: Mendeley Data의 FMUCD.csv 다운로드(공식 표기 1.34 GB). 2024-03-28 버전 1, CC BY 4.0. 데이터와 원 논문의 라이선스를 구분한다.
- 규모: 2002~2021년 미국·캐나다 12개 대학 CMMS, 38변수. 원 논문 PPM 2,224,663개 및 UPM 1,469,204개 자료, 합 3,693,867개. 원시 행을 고유 작지 수와 같다고 가정하지 않는다. Table 4의 WOID 고유값은 2,662,066개로 보고되며 대학별 식별자 충돌 가능성도 있다.
- 주요 열: UniversityID, BuildingID, WOID, WOPriority, WOStartDate, WOEndDate, WODuration, PPM/UPM, LaborHours, LaborCost, MaterialCost 및 자산 분류. 날짜는 원 논문 정의상 일 단위이며 PPM/UPM 분류는 우선순위 등 기록을 이용했다.
- 검증 가능: 업무 유형별 노동량·기록 경과시간, 긴 꼬리, 데이터 정제, 대학 및 시간별 분포 변화.
- 검증 불가: 요청→실제 착수, 분 단위 교대 전환, 정비공 가용성, 실제 설비 다운 및 복구, 정책 변경 전후 발현. 실제 기술자 ID 및 전체 교대·정책 변경 기록: not found.

**수치와 알려진 자료 결함** (원 논문 Table 5, https://pmc.ncbi.nlm.nih.gov/articles/PMC11465139/):

| 보고 변수 | 25백분위 | 중앙값 | 75백분위 | 평균 | 최소~최대 |
|---|---:|---:|---:|---:|---:|
| WODuration [day/관측] | 5 | 15 | 41 | 42.58 | 0~32,892 |
| LaborHours [노동시간/관측] | 0.28 | 1 | 2 | 3.37 | -199~34,292.25 |

원 저자들이 지적한 기관별 수집·정의·오류·누락의 이질성 및 단위 통합 문제가 있다. 노동비 자료는 12개 중 9개 대학에서 이용 가능하다고 설명한다. 음수 노동시간 및 비정상적으로 긴 기간의 실제 의미는 not found. 변수별 유효 행 분모와 개별 이상치 정정사유도 not found. 위 값은 원 논문 보고값이지 CSV를 직접 재계산한 것이 아니다. 일 단위 경과는 실제 설비정지 또는 순수 수리시간이 아니다.

**재현 및 정제 권고:** 다운로드 날짜, 원시 SHA-256, 열 정의를 고정한다. (UniversityID, WOID)를 후보 복합키로 두고 중복과 구성품/노동 행 반복을 검사한다. 작업별 노동량 $w_j=\sum_{\ell\in j}h_\ell$ [person-hour]를 계산할 때는 해당 행이 실제로 합산 가능한지 검증한다. 합산 모델, 최대 노동 행, 단일 행만 사용한 모델을 민감도로 분리한다. 날짜 차이 $d$ [일]가 두 실제 사건의 날짜만을 기록한 값임이 입증되면 경과시간은 대략 $[\max(0,d-1),d+1]$일로 제한할 수 있다. 시각의 의미 자체가 불명확하면 그 구간도 실착수 지연의 근거가 아니다. 같은 날짜를 0분 수리로 보지 않는다. 대학·시간 holdout을 각각 만들고 정제 전후 분모 및 누락률을 보고한다. 실제 노동량을 경과시간으로 나눈 값을 관측 인력으로 취급하지 않는다.

복수 노동 행·용량 추정의 실제 민감도 비교는 FM-DispatchBench R4.7~R4.9가 좋은 출발점이다. https://github.com/NTUZZH/FM-Scheduling/blob/main/docs/protocol.md. 팹의 PM/CM별 서비스시간 계수를 위 건물 데이터에서 직접 가져오는 근거는 not found.

### 2.2 D2 — TDC-NET 기술자·작업 주간 인스턴스

Clara Chini Nielsen, David Pisinger (2024), “Technician and Task instances for a Dynamic Technician Routing and Scheduling problem”, Technical University of Denmark Figshare, 2024-06-12, https://doi.org/10.11583/DTU.25886707.

| 항목 | 기탁기관 레코드 |
|---|---|
| 취득·용량 | Download all, 1.59 MB |
| 라이선스 | CC BY 4.0 |
| 규모 | 덴마크 통신사 TDC-NET 실제 기반 11개 주간 인스턴스, 작업 CSV와 기술자 CSV |
| 작업 열 | id, priority, skills, duration, start_tw, end_tw, created, relevant_technician_ids, latitude, longitude |
| 기술자 열 | id, master_id, skills, start_tw, end_tw, home_latitude, home_longitude |
| 관측 단위 | 작업은 주간에 한 번, 기술자는 근무시간 변동을 반영하여 일별 기록 |
| 익명화 | 위치 간 근사 거리 보존을 고려하여 익명화 |

출처 https://doi.org/10.11583/DTU.25886707 (기탁기관 색인 원문 확인, DOI 직접 열기는 캐시 실패). 파일 자체 다운로드는 하지 않았다. 개별 인스턴스 행 수, 정확 시간 단위와 시간대, 실제 수행시간인지 계획 duration인지, 결측/중복률: not found.

기존 일반보고서의 AMPS는 실제 노동투입을 제공하지만 전체 가용 인력의 근무표가 아니었다. D2는 계획 근무창과 작업 생성정보의 결합을 시험할 수 있다. 실제 출근/유휴·실제 착수 및 완료·정비 정책 변경·생산 다운 로그의 제공 여부: not found. 계획 입력을 실제 실행 이력으로 부르지 않는다.

**적용식(제안):** 기술자 m의 보유 기술 집합 $K_m$, 계획 근무창 $W_m$, 기술 k의 계획 인원 $c_k(t)=\sum_m\mathbf 1(k\in K_m,\ t\in W_m)$ [명]. 기술이 여러 개인 한 사람이 여러 풀에 포함되더라도 실제 동시 작업 배정에는 한 번만 사용한다. 작업 created를 release 후보로, start_tw/end_tw를 실제 가능한 작업창 후보로, technician.start_tw/end_tw를 계획 근무창으로 대응한다. master_id의 의미 확인 후 중복 제거. 근무 중 휴게 및 확정 예약은 별도 조건이다. 연도/instance 단위 분할(예: 가장 늦은 주간 인스턴스를 holdout으로, 연도 동률은 파일명 사전순 마지막)로 검증하며 이는 제안이지 실제 분할 실행 결과가 아니다.

관련 연구 Clara Chini Nielsen, David Pisinger (2023), “Tactical planning for dynamic technician routing and scheduling problems”, Transportation Research Part E 177, 103225. https://doi.org/10.1016/j.tre.2023.103225 ; https://orbit.dtu.dk/en/publications/tactical-planning-for-dynamic-technician-routing-and-scheduling-p/. 알려진 업무와 동적 요청의 동시 고려 근거다. 2023년 연구가 위 2024년 기탁판을 그대로 사용했다고 단정하지 않는다.

### 2.3 D3 — MetroPT-3: 센서 시각과 정비 사건 정답 품질 검사

Narjes Davari, Bruno Veloso, Rita Ribeiro, João Gama, MetroPT-3 Dataset, UCI Machine Learning Repository, 2023 기탁. https://doi.org/10.24432/C5VW3R ; https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset. 관련 N. Davari, B. Veloso, R. P. Ribeiro, P. M. Pereira, J. Gama (2021), “Predictive maintenance based on anomaly detection using deep learning for air production unit in the railway industry”, IEEE DSAA 2021, UCI 레코드의 논문 링크 참조.

취득: UCI Download, 표시 208.3 MB, 1,516,948점, 15신호, 2020년 2~8월, 실제 지하철 공기 생산장치. CC BY 4.0. https://archive-beta.ics.uci.edu/dataset/791/metropt%2B3%2Bdataset. 회사 보고의 네 건 공기 누설 시작/끝과 일부 정비 메모를 제공한다. 작업요청·근무표·실착수·정책 로그는 not found.

**공식 설명 자체의 불일치:** UCI는 장치 로깅 1 Hz와 제공 데이터 설명 0.1 Hz를 함께 명시한다. 사건 번호 #1이 두 번 나오고 5월 29~30일 사건에 4월 30일 정비 메모가 붙어 있다. 임의로 날짜를 수정하지 않는다. 공식 정정 근거 not found. 행 간격과 누락률은 직접 검사 전 not found. 센서의 시간 정렬 및 사건 label의 불확실성, 사후 정답 격리 검증 후보로 사용한다. 사건 구간 길이를 정비 정책에 의해 단축된 시간으로 해석할 수 없다. 출처 https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset.

## 3. 공개 계산 벤치마크·경진대회

### 3.1 B1 — FM-DispatchBench (FM-Scheduling): CMMS 파생 정비 스케줄러 벤치마크

Ziheng Zhang, Tzu Pei Ku Chia, J. Tang (2026), 현행 저장소의 제목 “An Open CMMS-Derived Benchmark for Building-Maintenance Work-Order Dispatching with a Decision Map Keyed on Crew Utilization”, 심사 중. 확정 저널/동료심사 통과 not found. 앞선 버전의 Z. Zhang, T. P. Ku Chia (2026년 7월), SSRN preprint https://ssrn.com/abstract=7095162 ; https://doi.org/10.2139/ssrn.7095162. 최신 코드 https://github.com/NTUZZH/FM-Scheduling ; README https://github.com/NTUZZH/FM-Scheduling/blob/main/README.md ; 사전규약 https://github.com/NTUZZH/FM-Scheduling/blob/main/docs/protocol.md.

| 제공 파일·구성 | 규모/기능 |
|---|---|
| data/instances.tar.zst | 날짜 순서 경험 인스턴스 3,186개 + 보정 생성 인스턴스 1,800개 = 4,986개 |
| src/fmwos/generator.py | 대학별 추정 모수 기반 생성 |
| src/fmwos/validator.py | 스케줄러와 독립된 실행가능성 검사기 |
| scripts, results | EDD, pFIFO, WSPT, ATC, WMDD, LPT, random, exact/rolling CP-SAT, GA, PPO 및 평가 산출물 |
| docs/protocol.md | 사전 판정, 수정 이력, 누수·용량 추정 민감도 |
| 원료 | FMUCD v1, 명시 SHA-256 4464648252c4bdca2a6deba9d467e94aec7568d675f51e06d6d343b3c09f006a |

압축 파일 전체 바이트 수: not found. 라이선스: 오래된 웹 캐시의 README는 전체 CC BY-NC 4.0을 표기했지만 GitHub 플러그인으로 main의 최신 README(blob 1ad179f2f5f958408bb9bfe7e2a5ca14817cc56f), LICENSE(blob da6ab6cc8f333d7e89a99812866df8f24374d47c), LICENSE-CODE(blob 06715100c91c3a3e18750173ceffc77f6bad9980)를 읽은 결과 **데이터 및 파생 산출물 CC BY 4.0, 코드 MIT**로 확인했다. 특정 버전의 라이선스와 코드 출처를 고정해야 한다. https://github.com/NTUZZH/FM-Scheduling/blob/main/LICENSE ; https://github.com/NTUZZH/FM-Scheduling/blob/main/LICENSE-CODE. SSRN 논문 자체의 이용조건과는 구별한다.

공식 README를 바탕으로 한 재현 절차:

~~~bash
git clone https://github.com/NTUZZH/FM-Scheduling.git
cd FM-Scheduling
git rev-parse HEAD
conda env create -f environment.yml
conda activate fmwos
mkdir -p data/processed
tar -C data/processed --zstd -xf data/instances.tar.zst
# 원료 재생성 시 FMUCD를 data/raw/FMUCD.csv로 확보하고 해시 확인
python scripts/p0_profile.py
python scripts/p1_instances.py
python scripts/p2_generator.py
PYTHONPATH=src python scripts/r4_final_instances.py
PYTHONPATH=src python scripts/r4_final_eval.py
PYTHONPATH=src python scripts/r4_analysis.py
~~~

공식 세부 명령 및 의존성 https://github.com/NTUZZH/FM-Scheduling/blob/main/README.md. 전체 설치 및 실행 재현은 이번에 하지 않았다. 파일 구조와 프로토콜 확인을 독립 재현 성공과 혼동하지 않는다.

**문제와 수치의 단위:** 작업 j 완료시각 $C_j$ [business-hour], due $d_j$ [business-hour], 우선순위 가중치 $w_j$ [무차원], $T_j=\max(0,C_j-d_j)$, $TWT=\sum_jw_jT_j$ [weighted business-hour]. 현재 문제는 한 기술을 가진 기술자와 단일 기술 작업, 인력 독립적 처리시간, 가산 목적을 사용하여 기술별 동일 병렬기계로 분해 가능하다고 R4.1에 정정했다. 다기술·동시 인원 제약이 있는 TAKT에서 이 분해를 무조건 적용하지 않는다. TWT를 다운타임으로 간주하지 않는다.

| 저자 프로토콜의 설계 수치 | 단위/분모 | 가능한 전이 |
|---|---|---|
| 업무 8h × 5일, 주당 40h | 계획 시간축 | 교대표 변환 |
| crew sizing = 주별 기술 노동시간 p95 / 40h | 모형 참조 인원 | 인력 가용 실측 아닌 용량 민감도 |
| SLA P1~P4 = 8/24/80/171.4 | business-hour | 우선순위 기한 |
| crew multiplier 1.0/0.8/0.6 | 참조 인력 비율 | 과부하 스트레스 |
| PM 사전 가시성 0/8/40/∞ | business-hour, release 전 정보 | 예정 작업 가시성 시험, PM 주기 아님 |
| 목표 이용률 0.7/0.9/1.0/1.1/1.3 | 모형 부하/용량 | 포화 시험 |
| CP-SAT static 60/300s, rolling 2s | 벽시계 계산예산 | 계산예산 시험 |

출처 https://github.com/NTUZZH/FM-Scheduling/blob/main/docs/protocol.md (Locked defaults 및 R4.4~R4.9). 설계 수치는 현장 관측값이 아니다.

**알려진 결함/수정 및 의미:**

- R4.1: WOStartDate의 의미가 불명확하여 실제 replay가 아니라 timestamp-ordered empirical track으로 명칭을 수정했다. 관측된 인력 대신 노동량에서 계산한 참조 용량임을 명확히 했다.
- R4.2: 우선순위 매핑을 훈련연도(2017-12-31까지)만 이용해 적합하고 코퍼스를 v1.1로 변경. 전 자료를 미리 이용한 분류 규칙을 held-out 검증에 쓰지 않는다.
- R4.11: 크기 클래스가 다른 창에서 원작지가 중복된다. 41쌍, 227개 중 81개 인스턴스가 다른 인스턴스와 작업을 공유하고 49,050 슬롯이 43,023 고유 작업에 대응한다고 저자들이 보고했다. 중복 연결성 기준 군집 재표집을 사후 수행하여 비교 60셀의 판정이 바뀌지 않았다고 보고했으나 TAKT의 독립성을 보장하는 결론은 아니다.
- 대규모 생성 인스턴스에서 결정당 rolling CP-SAT 2초 예산의 누적으로 전체 계산이 길어져 최소 규모 사례도 900초에 완료하지 못한 기록이 있다. 그 조건에서는 해당 비교기를 제외하였다. 단일 결정시간과 전체 처리시간을 함께 측정할 필요가 있다.
- 초기 Gate B는 과부하 조건에서 학습 정책의 통과 실패를 기록했다. 저자 프로토콜과 변경 이력은 활용하되 동료심사 완료된 보편적 성능 결론처럼 쓰지 않는다.

출처 https://github.com/NTUZZH/FM-Scheduling/blob/main/docs/protocol.md (Gate B, R4.1~R4.11). 확인된 것은 연구진이 공개한 규약·기록이며 독립 재실행한 성능 수치가 아니다.

검증 역할: 공개 작업 입력·제약·검사기·부하/가시성 실험을 사용하여 정비 레버 후보의 빠른 디스패처를 검증한다. 가동상태·물리 복구를 별도 모의 또는 현장 로그로 연결해야 하며 정책 변경에 따른 실제 최초 영향시간은 not found.

### 3.2 B2 — ROADEF 2007: 팀·자격·선행조건 및 독립 검사기

Pierre-François Dutot, Alexandre Laugier, Anne-Marie Bustos, France Télécom R&D, “Technicians and Interventions Scheduling for Telecommunications”, ROADEF Challenge 2007. 공식 명세 https://roadef.org/challenge/2007/en/sujet.php ; 인스턴스 https://roadef.org/challenge/2007/en/instances.php ; FAQ https://roadef.org/challenge/2007/en/faq.php ; 대회 진행 https://roadef.org/challenge/2007/fr/inscription.php.

Jean-François Cordeau, Gilbert Laporte, Federico Pasin, Stefan Røpke (2010), “Scheduling technicians and tasks in a telecommunications company”, Journal of Scheduling 13(4), 393–409, https://doi.org/10.1007/s10951-010-0188-7 ; 저자 연구기관 https://www.gerad.ca/en/papers/G-2008-45 ; 공개 초고 Table 2 색인 https://citeseerx.ist.psu.edu/document?doi=470403923041049db342a963c8c95eb3b51c2974&repid=rep1&type=pdf.

| 항목 | 내용 |
|---|---|
| 취득 | A/B 수정판 2006-11-17 ZIP/TAR, X ZIP/TAR, checker.jar, A/B 참조값 |
| 규모 | A/B/X 각 10개, A 최대 100작업/20기술자, B 최대 800작업/150기술자(연구 Table 2); 압축 용량 not found |
| 접근조건 | 공식 자료 페이지는 대회 및 연구 목적이라고 명시. 상업 재배포 허용 표준 라이선스 not found |
| 가능한 검증 | 기술 등급, 팀 인원, 가용 근무일, 선행 작업, 우선순위, 외주 처리 및 독립 검사기 |
| 불가능 | 실제 동적 고장 요청·실제 근태·정비 시작/복구·정책 전후 효과 |

알려진 주의: A/B 파일 및 문제 명세 v2 정정 기록이 있다. FAQ는 A의 두 인스턴스가 동일한 작업 목록과 다른 인력 목록을 공유한다고 밝힌다. 원작지 해시 기반으로 분할하여 누수를 예방한다. FAQ는 높은 기술 등급의 한 명을 낮은 등급 여러 명으로 치환할 수 없다는 규칙도 명시한다. X는 당시 대회 최종 평가까지 비공개였지만 현재 공개되어 새 블라인드 자료가 아니다. 출처 위 공식 명세·FAQ·인스턴스 페이지.

TAKT에 적용할 제안: 각 작업 j의 기술·등급별 인력 요건 $n_{jk\ell}$ [명]을 충족하는 서로 다른 기술자 집합을 배정한다. 개인별 근무창, 이미 승인된 작업, 동시 인력, 선행 완료, 작업창을 모두 만족해야 한다. A/B로 구현을 맞추고 X는 시험팀이 별도로 봉인하며, 기존 공개 해법이 학습에 사용됐다면 완전 신규 holdout은 별도 생성한다. 원 점수의 시간 단위는 실제 명세/검사기 확보 시 확인하며 응답시간으로 바꾸어 추정하지 않는다.

### 3.3 B3 — Gamst–Pisinger: 인력/자격 투자 what-if 자료

Mette Gamst, David Pisinger (온라인 2023), “Decision support for the technician routing and scheduling problem”, Networks 83(1), 169–196, https://doi.org/10.1002/net.22188 ; 기관 서지 https://orbit.dtu.dk/en/publications/decision-support-for-the-technician-routing-and-scheduling-proble/. 저자 데이터 및 결과, Zenodo v1(2023), https://zenodo.org/records/7904015 ; https://doi.org/10.5281/zenodo.7904015.

| 파일 | 용량 | 용도 |
|---|---:|---|
| mathlouthi_instances.zip | 199.1 MB | 기존 문헌 문제 |
| TDCData_instance.zip | 60.2 MB | TDC 통신사 기반 인스턴스 |
| raw_results.xlsx | 1.3 MB | 결과 대조 |
| 전체 | 260.6 MB | CC BY 4.0 |

취득은 Zenodo 파일별 Download와 MD5 확인. 저자 솔버 소스 및 별도 코드 라이선스 not found. 직접 ZIP/XLSX 실행은 하지 않았다. D2와 동일 회사 관련 자료이므로 독립 데이터로 이중 계산하지 않는다.

논문 §6.2 사례: 5일, 720 technician-workdays(사람 720명으로 해석하지 않음), 2,677 작업, 31기술. 근무창 07:30~15:30, 작업창 30분~5일. 작업 duration 비중 약 25% 30분 미만, 33% 30~60분, 30% 60~120분, 12% 120분 초과(분모 이 사례 작업 수). https://onlinelibrary.wiley.com/doi/full/10.1002/net.22188 (원문 색인 추출로 확인, 직접 열기 403). 이는 계획문제의 작업 소요시간 입력이며 반도체 수리 실측 분포가 아니다. 기관 초록의 이동시간 약 16% 감소도 기준 이동시간 대비이며 정비 발현시간 감소가 아니다. https://orbit.dtu.dk/en/publications/decision-support-for-the-technician-routing-and-scheduling-proble/.

가능한 검증: 인력 추가와 자격 업그레이드를 서로 다른 변수로 두고 처리 작업수·CAPEX/OPEX, 경로·스케줄 비용을 재현. 공장 정비 지연으로 전이하려면 기술 분포, 이동, 예약/근무 규칙, 실제 상태, 서비스시간을 보정한다. 실제 수행·근태·정책 활성·복구 이력 not found.

## 4. 오픈소스 정비 및 팹 시뮬레이션

### 4.1 T1 — WOMBAT: 실제 코드로 정책 활성과 PM 트리거를 분리

Rob Hammond, Aubryn Cooperman (2022), “Windfarm Operations and Maintenance cost-Benefit Analysis Tool (WOMBAT)”, NREL Technical Report NREL/TP-5000-83712, https://doi.org/10.2172/1894867 ; https://research-hub.nlr.gov/en/publications/windfarm-operations-and-maintenance-cost-benefit-analysis-tool-wo/. 소스 https://github.com/NLRWindSystems/WOMBAT ; 공식 문서 https://nlrwindsystems.github.io/WOMBAT/ ; Apache-2.0. 코드·예제·라이브러리·테스트가 공개되며 전체 바이트 및 개별 외부 데이터 라이선스의 범위 not found. 특정 release를 고정하고 공식 설치 절차를 따른다. 보고서에서는 가용률·운영비를 다른 공개 모형과 비교했다. 실측 반도체 정책 효과 검증은 아니다.

| 구조 | 공식 문서 | TAKT 테스트 |
|---|---|---|
| RepairManager 및 서비스 자원, 근무시작/끝 | https://nlrwindsystems.github.io/WOMBAT/API/core.html | 요청 backlog, 자격/자원 및 활성 |
| 실제 service_equipment 로직 | https://nlrwindsystems.github.io/WOMBAT/_modules/wombat/core/service_equipment.html | 교대, 이동, 작업 가능 창 |
| 출동 정책 | https://nlrwindsystems.github.io/WOMBAT/examples/strategy_demonstration.html | 요청 수 또는 운영상태가 조건을 만족할 때 실행 |
| 달력/가동시간 PM 기준 | https://nlrwindsystems.github.io/WOMBAT/changelog.html | downtime 중 가동연령을 증가시키지 않음, PM phase |
| 요청 및 종료 집계 | https://nlrwindsystems.github.io/WOMBAT/changelog.html | 완료/취소/미완 구분 |

예제의 요청 10건 또는 풍력단지 운영 수준 90% 이하 트리거는 사례 설정이다. TAKT의 보편 임계값이 아니다. 풍력·날씨·선박의 비용이나 작업시간을 팹에 복사하지 않는다. 예제 문서는 일부 항구비용 미반영을 밝힌다. https://nlrwindsystems.github.io/WOMBAT/examples/strategy_demonstration.html.

**공식 changelog의 과거 결함과 회귀 시험 근거** https://nlrwindsystems.github.io/WOMBAT/changelog.html:

- v0.10.1(2025-04-04): 부품 교체 후 날짜 기반 PM 설정 오류 수정.
- v0.8.1(2023-08-28): 시뮬레이션 끝에서 다음 작업기간을 기다리며 무한 대기하는 서비스 자원 문제 수정.
- 취소 요청이 process_times 시간/개수에 포함되던 오류와 종료 이후 사건 로그의 문제 수정 기록; 미완료 요약 기능 추가.
- 출동 때부터 정지로 처리하던 구조에서 실제 작업 직전 정지 처리로 바꾼 기록.
- frequency_basis에서 운전시간 방식과 달력 방식이 분리된다. 운전시간 방식은 정지 중의 시간을 다음 PM까지 경과하는 가동시간으로 세지 않는다.

이는 현재 버전에 같은 버그가 남아 있다는 주장이 아니다. TAKT에서 검열·활성·회복 장부를 독립 검증하는 사례로 가져온다. 버전 변경에 따른 계산 정의의 변경과 정책 효과를 구별한다. 최신 미해결 결함 및 TAKT 이식 시 성능계수 not found.

### 4.2 T2 — PySCFabSim: 공개 팹 실행기와 생산 파급

Benjamin Kovács, Pierre Tassel, Ramsha Ali, Mohammed El-Kholany, Martin Gebser, Georg Seidel (2022), “A Customizable Simulator for Artificial Intelligence Research to Schedule Semiconductor Fabs”, 33rd ASMC, IEEE, https://doi.org/10.1109/ASMC54647.2022.9792520 ; https://tugraz.elsevierpure.com/en/publications/a-customizable-simulator-for-artificial-intelligence-research-to/. Benjamin Kovács, Pierre Tassel, Martin Gebser, Georg Seidel (2022), “A Customizable Reinforcement Learning Environment for Semiconductor Fab Simulation”, Winter Simulation Conference, 2663–2674, https://doi.org/10.1109/WSC57314.2022.10015524.

취득 https://github.com/prosysscience/PySCFabSim-release ; 프로젝트 문서 https://prosysscience.github.io/PySCFabSim-release/. GitHub 플러그인으로 master README(blob 2d864c5980c5710bb8361b5504ded6b2b92adc78) 및 LICENSE(blob 54131b91f2acd415b6c2f6e0382f156efab538f8)를 읽었다. 코드 MIT(2026 저작권 표기), https://github.com/prosysscience/PySCFabSim-release/blob/master/LICENSE. 프로젝트 페이지는 번들 데이터셋 5개를 소개하며 README는 SMT2020 사용을 명시한다. 별도 데이터 라이선스 및 파일별 용량, technician roster의 상세 기능: not found. 코드 MIT를 다른 원료 데이터의 권리로 확대하지 않는다.

~~~bash
git clone https://github.com/prosysscience/PySCFabSim-release.git
cd PySCFabSim-release
git rev-parse HEAD
python -m pip install -r requirements.txt
./reproduce_dispatcher_experiments.sh
~~~

공식 README https://github.com/prosysscience/PySCFabSim-release/blob/master/README.md. 기존 보고서가 SMT2020 자체를 이미 다뤘으므로 추가 실행기만 중점 검토했다. 재진입 생산·배치·고장·PM·재작업의 통합 환경에 고정 다운 이벤트를 입력하여 WIP 및 생산 파급 비교를 할 수 있다. 본 프로젝트와 동일한 12공정 물리, 전체 기술자 근무표 및 변경 이력, 동적 PM 주기 레버 기능의 검증은 not found. 확인된 개별 코드 버그 목록 not found. 이번 조사에서 프로그램을 실행하지 않았으며 프로젝트 홍보 성능을 TAKT 79초의 개선 보장으로 쓰지 않는다.

### 4.3 T3 — SimPy Machine Shop: 자원 경쟁의 최소 공개 예제

SimPy 프로젝트(Ontje Lünsdorf, Stefan Scherfke 등), MIT. 공식 예제 https://simpy.readthedocs.io/en/latest/examples/machine_shop.html ; 라이선스 https://simpy.readthedocs.io/en/latest/about/license.html ; 소스 https://gitlab.com/team-simpy/simpy. 설치 python -m pip install simpy, 재현 버전 고정. 별도 실측 데이터 없음. 예제 코드 규모: 해당 문서의 단일 실행 스크립트, 정확 파일 크기 not found.

예제 설계 입력: 기계 10대, 수리공 1명, MTTF 300분, 고정 정비 30분, 기타 작업 30분, 4주 및 seed 42. 예제의 우선순위 선점 자원은 낮은 우선순위 기타 작업을 고장 정비가 중단할 수 있게 한다. 위 수치는 합성 입력이다. 장비 동질성, 지수 고장시계, 일정 수리시간, 충분한 생산요청, 별도 자격·교대·부품 없음이 한계다. 동일 전역 seed만으로 두 정책의 개별 사건 난수가 대응한다고 보장하지 않는다(코드 구조에 대한 본 연구의 주의). 미해결 버그 목록 not found.

권고: 상태 초기화 큐의 첫 영향 및 다운 적분을 별도 소형 SimPy 구현과 비교한다. 실제 장비 정비가 선점 가능하다는 근거로 예제를 쓰지 않는다. 가동시간 PM과 예약·취소 및 종료 경계는 WOMBAT와 함께 시험한다. 출처 https://simpy.readthedocs.io/en/latest/examples/machine_shop.html ; https://nlrwindsystems.github.io/WOMBAT/changelog.html.

## 5. (b)(c) 수치와 모델의 전이 범위

다음 수치는 독립 산업 표준이 아닌 공개 기록/모델의 해당 조건에만 적용한다.

| 공개 자료 | 보고 수치/단위 | 전이 조건과 금지되는 해석 |
|---|---|---|
| FMUCD | 노동량 IQR 0.28~2h, 기록 경과 5~41일 | 실제 정의·업무 분류가 일치해야 비교 가능. 수리/정지/응답시간 분포 아님. https://doi.org/10.1016/j.dib.2024.110845 |
| DTU | 11개 주간 작업·근무일별 기술자 입력 | 근무창·기술·작업 생성 파싱; 실제 근태 및 지연분포 not found. https://doi.org/10.11583/DTU.25886707 |
| Gamst–Pisinger | 2,677작업, 720 기술자-근무일, 30분~5일 창 | 계획 문제와 자격/이동 조건; 팹 수리시간이 아님. https://doi.org/10.1002/net.22188 |
| FM-DispatchBench | 4,986 인스턴스, PM 가시성 0~∞, 참조 용량 배율 | 추정 및 합성 설계, 실제 정책 활성시간 아님. https://github.com/NTUZZH/FM-Scheduling/blob/main/docs/protocol.md |
| WOMBAT | 요청/다운 트리거와 달력/운전 기준 PM | 정비 활성 구조, 날씨·선박 계수 전이 금지. https://nlrwindsystems.github.io/WOMBAT/changelog.html |
| SimPy | 300분 MTTF 및 30분 수리 | 합성 구조 검사만. https://simpy.readthedocs.io/en/latest/examples/machine_shop.html |

**공개 자료에 대응하는 수학적 검증 목표(제안):**

기술자 m이 시간 t에 자격 k를 갖고 근무 중이면서 예약/진행작업이 없다면 $x_{m,k}(t)=1$로 둔다. 작업 j의 적격성 $E_j(t)$는 부품·안전·선행·시간창·활성 조건의 논리곱이다. 작업 착수시각은 $s_j=\inf\{t\ge r_j:E_j(t)=1,\ \text{서로 다른 적격 인력의 동시 배정 가능 및 정책 선택}\}$. 현재 backlog와 미래 확정 업무를 동시에 포함한다. $c_k(t)$는 계획 가능 인원이지 현장 실제 인원이나 처리율이 아니다. D2와 B2의 인력 입력 및 B1의 validator로 검증할 수 있는 것은 제약 및 계산값이다.

가동시간 기준 PM의 나이 $A_j(t)=A_j(t_d)+\int_{t_d}^{t}v_j(s)ds$, $v_j$는 가동시간 기준이면 가동 중 1/정지 중 0 [h/h], 사용량 기준이면 [wafer/h] 등의 처리율. 달력 기준은 시간 자체를 누적한다. 새 주기 $I'$와 활성시각 $t_e$ 이후 아직 잠기지 않은 작업에 새 규칙을 적용할지 등은 정책 버전의 명시적 함수로 둔다. 임계 도달이 실제 착수는 아니다. 비교 구현 https://nlrwindsystems.github.io/WOMBAT/changelog.html ; https://github.com/NTUZZH/FM-Scheduling/blob/main/docs/protocol.md.

실제 팹의 인력 증원/PM 주기 개입 전후의 paired 원자료, 채용·훈련·교대 변경의 활성 분포, 범용 최초 영향 p50/p90, 12공정별 서비스시간과 다인 작업 생산성 계수: 모두 not found. 위 자료로 전체 실측 분포를 추정하지 않는다.

## 6. (e) 재현 비교와 반증 계약

### 6.1 평가량

결정 1회 × 동일 초기 상태 × seed를 관측단위 i로 한다. 현재 활성 정책 a=0, 변경 정책 a=1. 공통 외생 입력을 같은 ID에 대응시키며 난수 호출 순서에 의존하지 않도록 한다. 두 팔에서 해당 시각 실제로 착수한 작업의 ID·투입 인력 등의 집합을 $J_a(t)$로 둔다.

$$
T_i=\inf\{t-t_d:t\ge t_d,\ J_0(t)\ne J_1(t)\}.
$$

예정 변경만으로 영향이 발생한 것으로 세지 않는다. 취소/회피는 별도 이유코드이며 실제 착수 차이는 어느 팔에서든 먼저 발생한 실행으로 판단한다. $[t_d,t_d+H)$에서 차이가 없으면 $Y_i=H,\delta_i=0$ 우측 검열; 관측 시 $Y_i=T_i,\delta_i=1$. 동일 H 완전관측 n건의 발생확률 $\hat p_H=\sum_i\delta_i/n$, 제한평균 $\widehat{RMST}_H=\sum_iY_i/n$ [시간/결정]. 조기 추적손실이 있으면 이 단순식의 가정이 깨진다.

$$
D^a(H)=\sum_{m\in M}\int_{t_d}^{t_d+H}I_m^a(t)\,dt,\qquad
\Delta D=D^0-D^1.
$$

$I_m^a=1$은 설비 m이 정비 또는 고장으로 기능 상실 상태인 구간. 단위 equipment-minute/hour. 동일 설비의 겹치는 상태는 합집합으로 집계하고 다른 설비는 합산한다. 미완료 고장은 H까지 정지를 부담한다. PM 등록 시점부터 다운이라고 가정하지 않는다. 양의 절감이 경제적 성공을 보장하지 않으므로 생산량·비용·인시·부품·종단 잔량을 별도 보존한다. 이 정의는 기존 F106 및 본 연구의 계약이며, 공개 도구의 종료·취소 관련 비교 근거 https://nlrwindsystems.github.io/WOMBAT/changelog.html ; 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md.

### 6.2 공개 인스턴스 적용 순서

| 단계 | 기준/변경과 holdout | 결과 및 제한 |
|---|---|---|
| D1 | 대학별 노동모형 vs 전역 중앙값, 대학·시간 분할 | 노동량/날짜 경과 오차. 실제 다운 없음 |
| D2 | 기존 근무창 vs 같은 기술 추가, 가장 늦은 주간 봉인 | 작업 가능성·모의 착수·최초 영향. 실제 착수로 간주 금지 |
| B1 | EDD/pFIFO 기준, 참조 인원 vs 변경, 최신 프로토콜의 최종 인스턴스 | TWT, 최초 영향, H 내 잔량. 실제 다운을 합성으로 붙이면 V3로 표시 |
| B2 | A/B에서 구현, X 보존, 동일 원작지 그룹 유지 | checker 제약 통과. 현재 X는 공개라 진정한 새 블라인드 아님 |
| T1/T2/T3 | 동일 외생 입력, 현재 정책과 한 개 변경 | 독립 trace·PM trigger·정지 적분 |
| TAKT | 별도 주입 사건·장비 유형·시드 holdout | 최초 영향과 정지 절감 예측·물리·경제 결과 |

이 순서는 연구 제안이다. 관련 자료 https://data.mendeley.com/datasets/cb8d2nsjss/1 ; https://doi.org/10.11583/DTU.25886707 ; https://github.com/NTUZZH/FM-Scheduling/blob/main/docs/protocol.md ; https://roadef.org/challenge/2007/en/instances.php ; https://nlrwindsystems.github.io/WOMBAT/ ; https://github.com/prosysscience/PySCFabSim-release. D2 및 B1/B2에는 실제 설비 다운 상태가 없으므로 다운타임은 관측 불가(not found) 또는 명시적으로 합성이라고 표시한다. H와 허용오차의 현장 합의값 not found.

### 6.3 독립 실행한 최소 회귀 벤치마크

새로 작성한 합성 시험이다. 기존 F106 합성 A/B를 그대로 옮기지 않고 기술 불일치와 PM 앞당김의 무편익 사례를 포함한다. 정수분 단위, 비선점, 한 작업에 한 기술자, 작업마다 서로 다른 설비, CM은 release부터 기능상실, PM은 실제 작업 중만 정지, 완료 즉시 복구. 기술 E/M. 기술자 e/m은 각각 E/M으로 0~40분 근무. 예약은 변경 불가.

| 개발 A (H=30분) | 종류 | release/ready [min] | duration [min] | 기술/우선순위 |
|---|---|---|---:|---|
| A | 고정 진행 | 0 | 12 | E, 고정 |
| P | 고정 예약 | 12 | 6 | E, 고정 |
| B | CM | 0/0 | 10 | E/0 |
| C | CM | 3/10 | 4 | E/1 |
| D | CM | 0/0 | 5 | M/0 |

변경은 z(E)를 8분에 활성. B holdout H=20: A [0,9), P [9,14) 예약, B CM release=0 ready=12 duration=4 기술 E 우선 0, C CM release=2 ready=2 duration=8 E 우선 1. z(E)는 6분에 활성. 음성 대조는 z가 M 기술만 갖는다. PM H=24: 기존 인력 e는 [0,12) 다른 업무로 잠김(설비정지 없음), 기존 due=16, 변경 due=8, 활성=10, 작업 3분. 기존 작업이 활성 전 이미 생성된 경우 취소하지 않으며 본 입력에서는 해당하지 않는다. 고장 없음. 다음 코드는 표준 라이브러리만 사용한다.

~~~python
from math import inf

# job = (id, kind, release, ready, duration, skill, priority)
# booking = (id, worker, start, end, machine_down)
# crew = (worker, skill, activation, off)
def simulate(jobs, bookings, crew, H, pm_rule=None):
    todo = {j[0]: j for j in jobs}
    runs = {j:(s,e,w) for j,w,s,e,_ in bookings}
    assert len(todo) == len(jobs)
    for t in range(H):
        if pm_rule:
            activation, old_due, new_due, locked = pm_rule
            due = old_due if t < activation or locked else new_due
            if t >= due and 'PM' not in runs and 'PM' not in todo:
                todo['PM'] = ('PM','PM',t,t,3,'E',0)
        for w,skill,on,off in sorted(crew):
            if not on <= t < off:
                continue
            busy = any(w == v and s <= t < e
                       for s,e,v in runs.values())
            if busy:
                continue
            candidates = [
                j for j in todo.values()
                if j[2] <= t and j[3] <= t and j[5] == skill
                and t+j[4] <= off
                and not any(v==w and t<e and t+j[4]>s
                            for _,v,s,e,_ in bookings)
            ]
            if candidates:
                j=min(candidates,key=lambda j:(j[6],j[2],j[0]))
                runs[j[0]]=(t,t+j[4],w)
                del todo[j[0]]
    def span(s,e):
        return max(0,min(H,e)-max(0,s))
    down = sum(span(s,e) for _,_,s,e,d in bookings if d)
    down += sum(span(j[2],runs.get(j[0],(0,inf,''))[1])
                for j in jobs if j[1]=='CM')
    down += sum(span(s,e) for k,(s,e,_) in runs.items() if k=='PM')
    return runs,down

def pair(jobs,bookings,crew,extra,H,pm0=None,pm1=None):
    a,da=simulate(jobs,bookings,crew,H,pm0)
    b,db=simulate(jobs,bookings,crew+extra,H,pm1)
    def started(r,k):
        x=r.get(k)
        return x if x and x[0]<H else None
    diffs=[]
    for k in a.keys()|b.keys():
        x,y=started(a,k),started(b,k)
        if x!=y:
            diffs.append(min(z[0] for z in (x,y) if z is not None))
    first=min(diffs,default=inf)
    return (first,da,db,da-db),a,b

jobs=[('B','CM',0,0,10,'E',0),('C','CM',3,10,4,'E',1),
      ('D','CM',0,0,5,'M',0)]
bookings=[('A','e',0,12,True),('P','e',12,18,True)]
crew=[('e','E',0,40),('m','M',0,40)]
A=pair(jobs,bookings,crew,[('z','E',8,40)],30)
assert A[0]==(8,78,60,18),A
jobs2=[('B','CM',0,12,4,'E',0),('C','CM',2,2,8,'E',1)]
book2=[('A','e',0,9,True),('P','e',9,14,True)]
B=pair(jobs2,book2,crew,[('z','E',6,40)],20)
assert B[0]==(6,50,44,6),B
N=pair(jobs2,book2,crew,[('z','M',6,40)],20)
assert N[0]==(inf,50,50,0),N
P=pair([], [('OTHER','e',0,12,False)],crew,[],24,
       (10,16,16,False),(10,16,8,False))
assert P[0]==(12,3,3,0),P
for name,result in [('dev',A),('holdout',B),('negative',N),('PM',P)]:
    print(name,result)
~~~

위 로직과 입력을 이번 채팅에서 Python으로 실제 실행하여 네 assert가 모두 통과했다. 외부 패키지 및 TAKT의 실행 결과가 아니다. 작성자가 고정 B 정답을 알고 있으므로 진정한 블라인드 holdout이 아닌 독립 시나리오 단위시험이다.

| 사례 | 기준 실행 [min, 반개구간) | 변경 실행 [min, 반개구간) | 최초 영향 [min] | D0/D1/절감 [equipment-min] |
|---|---|---|---:|---|
| A | B[18,28), C[28,32), D[0,5) | B[8,18), C[18,22), D[0,5) | 8 | 78/60/18 |
| B | B[14,18), C[18,26) | C[6,14), B[14,18) | 6 | 50/44/6 |
| 음성 | B[14,18), C[18,26) | 동일 | H=20까지 검열 | 50/50/0 |
| PM | PM[16,19) | PM[12,15) | 12 | 3/3/0 |

고정 예약을 D에 포함한다. B에서 기준 C의 완료는 H 뒤이지만 H 전 정지시간을 포함한다. 높은 우선순위 B의 부품이 6분에는 없으므로 C가 먼저 수행된다. M 인력 추가는 E 작업을 돕지 못한다. PM의 첫 영향은 12분인데 누적 정지는 불변이다. 즉 정책 활성, 최초 실행, 다운 절감은 다른 결과 변수다.

코드 한계: 한 작업 한 기술자, 정수분, 고정 작업시간, 서로 다른 설비, 한 번의 PM, 재작업/중첩 고장/동시 인력 변경 없음. 실제 새 고장 위험이나 불완전 갱신을 추정하지 않는다. 실제 작업 종료시간의 사전 지식은 합성 시험에서만 허용하고 운영 입력으로 넣지 않는다. 독립 비교 근거: https://simpy.readthedocs.io/en/latest/examples/machine_shop.html ; https://nlrwindsystems.github.io/WOMBAT/changelog.html.

### 6.4 실무 검증 산출물과 기각 기준

제안 계측: manifest에는 DOI·버전·SHA-256·라이선스·스키마·시간단위·분할 키를 보존한다. inputs에는 결정 당시 backlog, 예약, 근무·자격, 정책 활성, 초기 PM age, 예측 분포, 외생 난수 ID를 기록한다. traces에는 decision, activate, request, eligible, start, pause, complete, restored, cancel, down_begin/end와 run_id, job_id, worker_id, equipment_id, sim_time, policy_version을 포함한다. paired_results에는 $Y_i,\delta_i,D_i^0,D_i^1,\Delta D_i$, 종단 잔량, 비용 및 계산시간, 매칭 오류를 남긴다. validator는 예약, 작업창, 자격, 인력 중복 배정, 비활성 시 변화 금지 및 H 경계를 독립적으로 점검한다.

동일 H 완전추적에서 발생확률 예측 $\hat p_i(H)$의 Brier score $BS(H)=n^{-1}\sum_i(\hat p_i(H)-\delta_i)^2$; 제한시간 $\hat Y_i=\min(\hat T_i,H)$의 $MAE_T=n^{-1}\sum_i|\hat Y_i-Y_i|$ [시간]; 누적 정지 예측 $MAE_D=n^{-1}\sum_i|\widehat{\Delta D_i}-\Delta D_i^{full}|$ [equipment-hour]. 모든 모형에 같은 시점 정보만 제공한다. 기준선은 0 고정 지연, 개발자료 중앙값, 단순 우선순위 규칙과 현재 활성 정책. 작업·시드·설비·시간창의 중첩은 군집 단위로 처리한다. H 이전 관측 손실이 있으면 별도 검열 처리 필요. 독립 표본 크기 및 허용오차 합의값 not found.

**기각:** 하드 제약 또는 위 회귀 기대값 하나라도 위반하면 구현을 기각. 정책이 비활성/적격 작업 없음에도 영향이 있거나 종료 이후 시간 장부가 부정확하면 기각. 새로운 봉인 holdout에서 단순 기준선보다 Brier·제한시간·정지절감 예측이 개선되지 않거나 사전 허용오차를 벗어나면 채택 보류. 특정 기술·부하·교대에서 예측 방향이 뒤집히면 모수 분리 또는 기각. 물리 결과가 좋아도 경제규칙에 실패하면 최적 레버가 아니다. 계산시간만 줄어든 것을 해결률 향상으로 세지 않는다.

공개 프로토콜 및 검사기 참고 https://github.com/NTUZZH/FM-Scheduling/blob/main/docs/protocol.md ; https://roadef.org/challenge/2007/en/instances.php ; https://roadef.org/challenge/2007/fr/inscription.php ; 종료 및 취소 회귀 근거 https://nlrwindsystems.github.io/WOMBAT/changelog.html.

## 7. 증거 상태, 조사 및 전이 한계

확인된 것은 공개기관·저자의 데이터 정의, 수치, 라이선스, 파일 및 코드 설명, 공개 결함/수정 기록이다. 공개 데이터의 성능 보고와 독립 재현은 다르다. FM-DispatchBench preprint는 심사 중이며 해당 설계의 성능을 확립된 산업 지식으로 제시하지 않는다.

정비 연구의 전체 결합자료는 not found. 실제 작업이 있었음을 보여 주는 노동 기록과 근무 가능한 전체 인력은 다른 분모이다. 12공정의 실제 개입을 검증하려면 동일 시각·설비·작지 ID로 정책 승인/활성, 자격·실제 근태, 부품 준비, 착수·복구, 설비 상태·생산 장부가 연결돼야 한다. 현장 비교는 외부 공개 자료의 부분 검증을 대체하지 않으며 그 역도 성립하지 않는다. 정확 설비 선정 오류, 이미 승인된 소모품 정비, 자연 종료 사건은 인력 정책 지연과 분리한다.

조사에서 기존 F106 파일을 GitHub 플러그인으로 읽고, 일반 웹에서 공식 데이터 기탁기관, 연구기관, 대회, 오픈소스 문서를 확인했다. FMUCD 레코드와 Zenodo, ROADEF, WOMBAT, SimPy, UCI는 직접 열었다. FMUCD 논문의 원문 색인 표 및 한계는 확인했으나 직접 열기는 재인증에 막혔다. DTU DOI 직접 열기는 캐시 실패, Gamst–Pisinger 출판사 본문 직접 열기는 403으로 원문 색인과 기관 서지에 한정했다. ROADEF 연구의 Table 2는 검색 추출 및 연구기관 서지로 확인했으며 PDF 전체를 직접 분석하지 않았다. 최신 FM-DispatchBench README·LICENSE·LICENSE-CODE·protocol 및 PySCFabSim README/LICENSE를 GitHub로 재확인했다. 원시 CSV/ZIP 전체 다운로드, 통계 재계산, 공개 프로그램 전체 실행, TAKT 구현 실행은 하지 않았다. 합성 회귀 네 건만 직접 실행했다. 공개 자료의 실제 결측률 및 미확인 파일 크기·권리·현장 분포는 not found.

본 보고서가 선택한 증거등급, 분할법, 합성 사례, 비교기 및 판정 계약은 프로젝트 소유자의 명시적 채택이 필요한 설계 제안이며 문헌이 보장하는 운영시간 숫자가 아니다. 외부 원자료가 없더라도 V0~V3 검증을 진행할 수 있으나 V4로 승격하지 않는다.

## 8. 이번 관점이 우리 사례에서 바꾸는 것 → 출처

| TAKT/AMS 권고 | 지원 출처 URL |
|---|---|
| 작업 노동량과 날짜 경과는 FMUCD로 부분 검증하고 실제 정지·인력 공급을 역산하지 않는다 | https://data.mendeley.com/datasets/cb8d2nsjss/1 ; https://doi.org/10.1016/j.dib.2024.110845 |
| 기술자-근무일·작업 생성·작업창의 결합을 TDC-NET 입력으로 검증 | https://doi.org/10.11583/DTU.25886707 ; https://doi.org/10.1016/j.tre.2023.103225 |
| PM 가시성, 용량, 과부하 및 단순 디스패처 기준선과 독립 검사기 사용 | https://github.com/NTUZZH/FM-Scheduling ; https://github.com/NTUZZH/FM-Scheduling/blob/main/docs/protocol.md |
| 기술등급·다인팀·선행 및 예약 조건을 외부 검사기로 비교 | https://roadef.org/challenge/2007/en/instances.php ; https://roadef.org/challenge/2007/en/faq.php |
| 인력 수와 자격 변경을 별도 what-if 변수로 둔다 | https://zenodo.org/records/7904015 ; https://doi.org/10.1002/net.22188 |
| 활성시각·달력/가동시간 PM·종료 검열·취소/미완료를 별도 장부로 검증 | https://nlrwindsystems.github.io/WOMBAT/changelog.html ; https://nlrwindsystems.github.io/WOMBAT/API/core.html |
| 정비 큐와 생산 파급을 독립 구현/공개 팹 시뮬레이터로 분리 대조 | https://simpy.readthedocs.io/en/latest/examples/machine_shop.html ; https://github.com/prosysscience/PySCFabSim-release ; https://doi.org/10.1109/ASMC54647.2022.9792520 |
| 센서 라벨의 시각·샘플 간격을 원시 데이터와 대조하고 사후 정답을 입력에서 격리 | https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset |
| 내부 작업·근태·활성·복구 이력과 독립 holdout 없이는 실제 정책 효과로 승인하지 않음 | https://github.com/NTUZZH/FM-Scheduling/blob/main/docs/protocol.md ; https://doi.org/10.11583/DTU.25886707 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F106/webgpt.md |
