---
id: H3-webgpt-data
question_id: H3
domain: logistics
source: webgpt-data
title: 지각 비용 가설 · 시뮬레이션 — 판 끝 미완료 처리 · 강화학습 보상 설계 · 고칠 방법 다섯 가지 비교
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H3 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 유한지평 자동차 인바운드 물류에서 미완료 작지의 지각비용을 검증하는 공개 자산 조사

조사일: 2026-11-28. 시각: 공개 데이터, 실행 가능한 벤치마크 인스턴스, 오픈소스, 재현 패키지, 대회 검증 규칙.

## 0. 요약과 조사 범위

기존 종합 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H3/webgpt.md 를 master에서 실제로 읽었다(파일 blob SHA: 3d3357a4d5d7a93b3bc8aa0c1b04fadbcb52e642). 그 보고서가 이미 다룬 명칭, 교과서 원칙 및 수정안의 일반 논증을 반복하는 대신, 이번에는 독립적으로 내려받을 수 있는 검증 자산과 평가 계약에 집중한다. 기존 문헌과 중복하는 OR-Gym 및 상용 DES 예제는 코드 및 획득 가능성을 추가 확인하기 위해 제한적으로 재사용한다. Deep Research는 사용하지 않았다.

**핵심 결론:** 우리 문제의 검증에는 단일 공개 데이터셋보다 다음 세 종류의 자산을 조합하는 것이 좋다.

1. 수학적 정답지: OR-Library의 가중 총 지각 문제 375개, PyJobShop의 가중 지각 목적함수. 모든 주문의 완료 결과를 평가하는 작은 확정적 사례를 만든다.
2. 평가 규칙 및 실행 환경: SimPy의 종료 이벤트, TU/e 동적 job-shop, EURO–NeurIPS 2022 동적 VRPTW 검증기, SUMO의 미완료 운행 출력, OR-Gym·Stockpyl의 기간별 미충족 비용. 목적함수와 종료 방식의 결합을 시험한다.
3. 실제 데이터: 독일 화물 운송 DT-DISPO, BPI 2019 구매 주문 로그 및 합성 물류 OCEL 로그. 운송 현실성 및 관측 종료 기록의 데이터 구조를 검증한다. 실제 자동차 조립 작지의 지각비용까지 직접 검증할 수 있는 공개 로그는 **not found**.

출처: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; https://pyjobshop.org/latest/api/pyjobshop.html ; https://simpy.readthedocs.io/en/stable/topical_guides/environments.html ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://sumo.dlr.de/docs/Simulation/Output/index.html ; https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://zenodo.org/records/19052657 ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; https://zenodo.org/records/18373888

**판정 체계:** A = 공식 문서/원문 코드에서 목적함수 또는 종료 규칙을 직접 확인, B = 공개 논문·프로젝트 문서에서 확인하되 해당 세부 구현은 미검증, C = 운송/로그 구조를 위한 간접 자료. 'not found'는 이번 조사에서 확인하지 못했다는 뜻이지 존재하지 않는다는 증명이 아니다. 라이선스는 코드와 데이터 각각에 적용해야 한다. 공개 열람 가능, 실행 가능, 재배포 허용, 상업 이용 가능은 서로 다른 판정이다. 본 보고서는 웹 원문과 소스의 정적 검토이며 외부 패키지를 설치·실행하여 논문 수치를 재현한 보고서가 아니다. 바이트 수·전체 인스턴스 수·구체적 알려진 버그·개별 데이터 라이선스를 확인 못 하면 추정하지 않는다. 표에서 한계는 모델의 적용 범위이며, 확인된 버그와 별도로 표기한다.

프로젝트 조건은 질문과 내부 00-PROJECT-BRIEF.md에 따른다. EU-LEIPZIG는 H=24,780 tick, 1 tick=30초(8.60417일), 빈 복귀 제거 실험은 29대·15쌍 시드, 정시율 +3.06%p, 총비용 +3.27%[-2.31,+8.82]로 총비용 방향 불확실. 지각비용 증가의 구간도 0을 포함한다는 질문의 관측을 사용하되, 외부 연구의 결과로 인용하지 않는다. 프로젝트 측정은 잠정적이며 원시 주문별 로그는 이번 조사에서 받지 않았다. 아래의 수치 예시는 의도적으로 만든 시험 입력이다.

## 1. 어떤 외부 자산이 어떤 진실을 판정할 수 있는가

| 층 | 독립적으로 검증할 대상 | 적합한 공개 자산 | 이 자산만으로 검증하지 못하는 것 |
|---|---|---|---|
| 장부 수학 | 비용 합산, 경계 단조성, 이중계상 | OR-Library, PyJobShop, 자체 정답 사례 | 자동차 비용단가 |
| 실행 의미론 | 종료 시 이벤트 처리, WIP 보존, 종료 조건 | SimPy, jasima, TU/e | 실제 자동차 조립 지연 |
| 서비스 계약 | 수요 누락의 거부/벌금, 고정 모집단 | EURO–NeurIPS, OR-Tools, DVRPSR | 공급부품 결품의 연쇄 효과 |
| RL | 보상 누적, 종료/절단 분리, 행동 가능성 | OR-Gym, DeepBeerInventory-RL, Akkerman 등 | TAKT에서 실제로 보상 악용이 일어났는지 |
| 관측 계측 | 미완료 객체의 보존, 검열 변수 | SUMO, lifelines, OCEL | 미래 미완료 비용의 정확한 값 |
| 외적 타당성 | 운송 경로, 시간창, 규모, 거래 이벤트 | DT-DISPO, BPI 2019 | 특정 BMW/Škoda/Toyota/Hyundai 작지별 비용 장부 |

위 분류는 본 조사에서 제안한 검증 구조다. 자산별 원문 URL은 각 절에 적는다. 공개 도구가 목적함수에 포함하는 항목을 실차 운송의 실제 계약 조항으로 해석해서는 안 된다.

## 2. DES 도구 및 교과서: 재사용 가능한 실행 예제

### 2.1 상용 도구의 예제와 교재

종합 보고서가 확인한 종료 원칙을 실제 예제 획득의 관점으로 재정리했다. 아래에서 공개 교재의 열람권과 모델 파일의 재사용 라이선스를 동일시하지 않는다.

| 자산·출처 | 획득 방법·규모 | 확인 가능한 것 | 라이선스·한계·알려진 결함 |
|---|---|---|---|
| Arena; Kelton, Sadowski, Zupick, Simulation with Arena, 출판 교재. https://studylib.net/doc/28137400/simulation-with-arena | 교재의 terminating condition 예제를 읽고 동일 모형을 구축. 이 예제의 독립 공개 원본 모델 파일 및 정확한 크기: not found | 시간 종료와 시스템이 빈 시점의 종료를 구별 | 제3자 교재 사본이며 오픈소스 라이선스 근거 아님. 원본 모델 재배포 권한 및 버그 목록: not found |
| Simio Workbook 6, DMV 예제. https://textbook.simio.com/Workbook6/working-with-flow-and-capacity-the-dmv.html | 예제 절의 replication length 설정을 재현. 영업 7.5시간 이후 기존 고객을 끝까지 서비스하는 사례. 전체 모델 파일 크기: not found | 입장 중단, 남은 엔터티 소진 조건 | 공개 설명, 상용 실행 환경. 예제 코드/모델의 별도 자유 재배포 라이선스와 결함: not found |
| AnyLogic Model time 및 Time in system. https://anylogic.help/anylogic/experiments/model-time.html ; https://anylogic.help/library-reference-guides/process-modeling-library/time-in-system.html | 공식 예제대로 stop time과 TimeMeasureStart/End 사용. 자체 1개 큐 모델 제작 가능. 표준 데이터 규모: 해당 없음 | 완료 이벤트 관측과 고정 종료 분리 | 소프트웨어 전체는 이 도움말에서 자유 라이선스로 제공되지 않는다. 미완료 주문의 자동 지각비용 부과 및 해당 기능의 결함: not found |
| Siemens Plant Simulation, Step-by-Step, EventController. https://www.plm.automation.siemens.com/en_us/Images/PlantSimulation_Step-By-Step_ENU_tcm1023-143387.pdf | 공식 교육 문서의 End 및 Statistics 설정을 모델에 적용. 공개 주문 로그·예제 파일 크기: not found | run length와 warm-up 통계 초기화 | 상용 실행 환경, 공개 문서가 모델 재배포 허용을 의미하지 않음. 미완료 작지 terminal valuation 기본 제공: not found |
| FlexSim 5판 교재, Running Simulations. https://www.flexsim.com/wp-content/uploads/2025/07/Applied-Simulation-Modeling-and-Analysis-using-FlexSim_5th-ed.pdf ; https://docs.flexsim.com/en/20.0/FlexSimUI/RunningSimulations/RunningSimulations.html | 예제의 480분 도착 종료 후 empty까지 실행을 재현. 원본 모델 파일 규모: not found | 고정 시각과 drain의 비교, warm-up 설정 | 상용 실행 환경, 모델의 별도 오픈 라이선스 및 관련 결함: not found |
| Banks, Carson, Nelson, Nicol, Discrete-Event System Simulation, 5판; Law, Simulation Modeling and Analysis | 종합 보고서에서 확인한 교재 원칙을 재현 실험의 조건으로 사용. Banks 교재 공개 열람 사본: https://ferltz.github.io/inv_oper_2/documents/books/Discrete-Event%20System%20Simulation-Pearson%20Banks%20Carson%20%282013%29.pdf | 종료 사건, 초기조건, steady-state warm-up 구분 | 자유 재배포 가능한 미완료 주문 기준 코드·공개 데이터·Law 교재의 해당 실습 원본 및 라이선스: not found |

상용 도구들의 공통점에 대한 판정은 제한적이다. 엔터티가 End/Dispose에 도달하지 않은 상태에서 종료할 수 있다는 것과, 미완료 엔터티의 최종 납기 지각을 소프트웨어가 자동 산출한다는 것은 다른 명제다. 후자에 대한 비교 가능한 공개 시험 패키지는 not found. 따라서 상용 도구를 구매하는 것보다 동일 입력으로 실행할 수 있는 작은 공개 DES 모형을 우선 독립 검증기에 쓰는 것이 합리적이라는 것이 본 조사 제안이다.

### 2.2 SimPy: 정확한 종료 경계의 독립 오라클 (A)

- 획득: Python 환경에서 pip install simpy. 공식 문서 버전 4.1.2; MIT. 고정 인스턴스 묶음의 규모는 해당 없음. https://simpy.readthedocs.io/en/stable/topical_guides/environments.html ; https://simpy.readthedocs.io/en/stable/about/license.html
- 공식 실행 의미론: 인자 없는 Environment.run()은 예정된 이벤트가 없어질 때까지 실행한다. run(until=H)는 시각 H에 도달하지만 H에 예약된 이벤트를 처리하지 않는다. 이벤트 객체를 until 인자로 넘기면 해당 이벤트 처리 시 종료할 수 있다. 무한 반복 프로세스가 있다면 무인자 run은 끝나지 않을 수 있다. 이들은 문서에 명시된 동작이며 버그가 아니다.
- 우리 경우 경계가 C=H인 주문을 포함할지, [0,H) 구간과 H에서의 마지막 완료 사건을 어떻게 정합적으로 처리할지 명시해야 한다. SimPy의 숫자 until에 의존해 C=H까지 포함한다고 가정하면 오프바이원 검증에 실패할 수 있다. 이때 시간 구간은 [0,H), H에서 일어나는 완료 사건은 별도의 마지막 스냅샷 규칙으로 처리하도록 제안한다. 종료 이벤트 우선순위까지 시험할 것.
- 재사용 가능한 기본 시험: release 3개, 1개 서버, 납기, 서비스시간과 고정 H를 명시; legacy 완료 콜백과 개방 주문 비용 누적 및 H 스냅샷을 동시에 출력. drain의 종료는 단순히 이벤트큐 empty가 아니라 지정 cohort의 완료 카운터가 0인 사건으로 한다. 주기적 모니터 이벤트, 재고 보충 타이머가 있어도 종료 가능해야 한다.
- 검증 대상: 정확한 이벤트 경계, 완료 여부, 누적/스냅샷 등가성. 못 검증하는 것: 자동차 BOM과 정책 효과 및 실가격. 이 API와 관련된 프로젝트 문제와 동일한 알려진 결함: not found.

### 2.3 jasima: 제조·물류용 Java DES 및 반복 실험 (B)

공식 저장소 jasima-simulator/jasima-simcore는 Apache-2.0이며 Maven 좌표 net.jasima:jasima-main:3.0.0-RC3를 예시로 제공한다. Java 8 이상을 안내하고 소스 빌드는 ./mvnw clean package. 공식 문서는 DynamicShopExperiment에서 seed=23, 기계 10대, 이용률 0.85 설정과 10회 반복 실험, 통계 및 Excel 출력을 예시한다. 입력 규모는 이 예제에서 기계 10대, 반복 10회; 전체 testInstances 수는 not found. 출처: https://github.com/jasima-simulator/jasima-simcore ; https://jasima-simulator.github.io/documentation/runningExperiments.html

우리 경우 동일한 시드와 입력을 고정하고 여러 배차 규칙을 같은 조건으로 비교하는 harness의 구조를 참조할 수 있다. 다만 MultipleReplicationExperiment가 만드는 독립 반복을 그 자체로 정책 간 공통난수 짝이라고 해석하면 안 된다. BasicJobStatCollector 및 Shop.java의 정확한 현재 경로를 웹에서 열려 했으나 cache miss였으므로 해당 코드에서 warm-up cohort 및 종료 조건을 확인했다는 주장은 하지 않는다. 따라서 jasima의 기본 지각 통계가 미완료 주문까지 포함하는지, 관련 알려진 버그 및 완전한 인스턴스 수는 not found. 우선 공개 API와 반복 실험 방법만 참고하고 종료 의미론은 소스 checkout 후 시험할 것을 제안한다.

## 3. 생산·dispatching: 완료 cohort를 강제하거나 정답을 제공하는 공개 벤치마크

### 3.1 OR-Library single-machine total weighted tardiness (A; 가장 싼 정답지)

J. E. Beasley(1990), Journal of the Operational Research Society 41(11), 1069–1072, OR-Library. weighted tardiness 공식 페이지:
https://people.brunel.ac.uk/~mastjjb/jeb/info.html
https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html
https://people.brunel.ac.uk/~mastjjb/jeb/orlib/files/

획득: wt40, wt50, wt100 데이터와 wtopt40, wtopt50, wtbest100a/b 등 결과 파일을 공식 인덱스에서 받는다. 각각 125개, 총 375개 인스턴스. 입력은 모든 job이 시각 0에 사용 가능하고, 처리시간 p_j, 가중치 w_j, 납기 d_j를 갖는다. p_j는 1~100 정수, w_j는 1~10 정수, RDD와 TF는 각각 {0.2,0.4,0.6,0.8,1.0} 조합당 5회 생성. 총 처리시간 P=Σp_j이며 납기 범위는 [P(1−TF−RDD/2),P(1−TF+RDD/2)]에서 생성된다. 원문과 데이터 포맷: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html

정확한 목적함수(모든 job의 완료시간 C_j가 존재):

$$
Z=\sum_{j=1}^n w_j(C_j-d_j)^+,\qquad x^+=\max(x,0).
$$

우리 장부의 w_i=q_i k_i에 대응시킬 수 있다. p_j,d_j,C_j의 단위는 인스턴스의 시간 단위; w_j는 가중치. 화폐 단위라고 가정하지 않는다. 정답 비교는 동일 작업 순서에서 직접 누적한 값으로 하며, 전체 최적값을 주장할 때는 공식 optimum 또는 best-known 구분을 유지한다. best-known은 최적성 증명이 아닐 수 있다.

라이선스: 원 사이트의 이용 조건을 별도 확인해야 한다. 개별 데이터의 표준 SPDX 식별자 및 상업적 재배포 허용: not found. 공개 미러 https://github.com/cicirello/scheduling-benchmarks 는 MIT로 표시되나 원본 인스턴스의 권한은 별도 확인. 따라서 원본 URL 및 해시를 제공하는 downloader 방식부터 권장한다.

구조적 한계: 단일 기계, 정적 작업, 물류·결품 없음. 실제 운송 수요분포 및 비용단가를 검증하지 못한다. 알려진 결함: 정답 파일의 모든 값이 최신 최적값인지 확인하지 않았고, 개별 오류 목록은 not found. 원본에서 결과 파일이 optimal과 best-known으로 나뉘는 사실을 테스트에 반영한다.

**전환 방법:** 전체 스케줄을 먼저 결정한 후 H에서 결과를 가린다. 예컨대 H=⌊P/2⌋, H=P를 모두 적용한다(이 선택은 우리 시험설계이며 원 벤치마크 규칙이 아님). H=P에서 full tardiness와 기존 장부가 일치하고, H=P/2에서 legacy와 accrued의 차이가 H에서 미완료·지각인 작업의 합인지 검증한다. 375개 입력은 외부 정답 기반 회귀 묶음으로 활용하되 평가용 cutoff 변형 데이터는 원본과 분리한다.

### 3.2 PyJobShop: 확정적 CP 기준 해결기 (A)

획득: pip install pyjobshop; 코드 MIT. 기본 CP-SAT, 선택적 CP Optimizer 지원. 공식 문서는 release date, due date, breaks, 여러 자원, precedence, 선택 가능한 task 등과 여러 목적함수를 제공한다. 기본 예제에는 두 작업의 가중 지각 계산과 작은 최적해 출력이 포함된다. 전체 인스턴스 수는 도구 자체에는 해당 없음. https://github.com/PyJobShop/PyJobShop ; https://pyjobshop.org/latest/api/pyjobshop.html ; https://pyjobshop.org/stable/examples/objectives.html

$$
TT=\sum_{j\in J}w_j\max(C_j-d_j,0),\quad
NTJ=\sum_{j\in J}w_j\mathbf1(C_j>d_j),\quad
TFT=\sum_{j\in J}w_j(C_j-r_j).
$$

여기서 r_j는 release time, J는 대상 job 집합, TT는 가중 지각량, NTJ는 가중 지각 job 수, TFT는 가중 체류시간. OUR OTIF는 작업 수 기준이므로 가중 NTJ를 OTIF로 바꾸지 말아야 한다. 우리 단가 가중치 w_j=q_j k_j와 스케줄러에서 정수 목적함수 스케일을 일치시키고 모든 필수 task가 선택됐는지 확인한다. optional task를 허용하면 미선택 task의 불이익을 따로 설계해야 한다는 것은 여기서 제안하는 안전 조건이다.

검증: 작은 고정 cohort에 대한 full tardiness, due-date tie, release 및 자원 제약. 못 검증: 실제 다공장 재고 상호의존과 트럭 배차의 전역 효과. 보고된 특정 미완료 tardiness 결함: not found. CP Optimizer를 쓸 경우 그 솔버의 별도 이용권이 필요하므로 초기 검증은 CP-SAT을 추천한다. 출처: 위 API·저장소, https://github.com/google/or-tools

### 3.3 TU/e Job Shop Scheduling Benchmark: 동적 job-shop의 비교 기반 (A/B)

Reijnen, Smit, H. Zhang, Wu, Bukhsh, Y. Zhang (2026), Annals of Mathematics and Artificial Intelligence, 1–31, https://doi.org/10.1007/s10472-026-10007-3 ; 기관 공개 기록(2025): https://research.tue.nl/en/datasets/job-shop-scheduling-benchmark-environments-and-instances-for-lear/ ; 저장소:
https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances

획득: git clone, requirements 및 tutorial_benchmark_environment.ipynb·tutorial_custom_problem_instance.ipynb 참조. MIT 코드; data 폴더 인스턴스의 개별 원저작물 이용조건은 별도 확인 필요, 통합 데이터 재배포 라이선스 not found. 규모: JSP, FSP, FJSP, assembly, SDST, online 등 여섯 계열. 전체 인스턴스 수: not found. README의 지원표에서 dynamic JSP에는 dispatching rules와 FJSP-DRL 지원, MILP·CP-SAT은 미지원으로 표기한다. 원문: https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/blob/main/README.md

소스 직접 확인:
https://raw.githubusercontent.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/main/scheduling_environment/simulationEnv.py

SimulationEnv.generate_online_job_arrivals는 반복 생성 루프에서 expovariate(1/inter_arrival_time)로 도착 간격을 만들고 job_id를 증가시킨다. 각 작업의 operation 수와 기계별 처리시간은 설정된 범위에서 무작위 생성한다. perform_operation은 기계 리소스를 점유하고 작업 완료 시 processed_operations에 추가한다. 코드에 processing_time+setup_time에서 0.0001을 빼는 시간 보정도 존재한다. 이는 소스 관측 사실이며 오류로 단정하지 않는다.

이 자산이 주는 새 증거는 **온라인 생성기와 처리 완료를 분리하는 구체적 구현**이다. 우리처럼 끝나는 운영기간을 정의하려면 무한 생성기를 명시적으로 중단하거나 cohort 완료 이벤트를 만들어야 한다. 해당 단일 파일에서 납기·지각비용·전체 종료·warm-up을 완전하게 구현하는 방식은 not found. 소스 전체를 실행하지 않았으므로 코드에 다른 종료 처리가 없다고 주장하지 않는다. 기계 operation schedule의 시작·예정 완료를 기록했다고 실물 완료가 일어났다고 세면 안 되므로 processed_operations 및 실제 이벤트를 구별하는 시험을 추가할 것을 제안한다. 시간 보정 때문에 정수 tick 경계의 정답 오라클로는 그대로 사용하지 않고 별도 검증해야 한다.

### 3.4 동적 job-shop에서 cohort 프로토콜의 실행 가능성

기존 종합 보고서가 인용한 Park, Mei, Nguyen, Chen, Zhang(2017), ACALCI, https://homepages.ecs.vuw.ac.nz/~yimei/papers/acalci2017-john.pdf 와 Branke 등(2011), European Journal of Operational Research 212(1), 22–32, https://www.sciencedirect.com/science/article/pii/S0377221711000981 는 시작 transient 제외 및 고정된 job 집합의 완료를 확보하는 연구 프로토콜의 배경이다. 이번 조사에서 해당 논문 자체의 버전 고정된 공식 원본 코드와 동일 instance·seed 파일은 not found.

별도 구현 후보: https://github.com/pengzy-cosmo/AgenticEvolve/blob/main/examples/dynamic_job_shop/simulator.py . 공개 소스의 설명은 도착순 1~500번을 warm-up에서 제외하고 501~2500번이 모두 완료될 때까지 신규 도착을 이어가며 평균 지각을 계산한다고 명시한다. 이 방식은 다음의 두 종료 방식이 다름을 잘 드러낸다.

- 관측 cohort 501~2500을 고정하고 2500번 이후 도착도 허용하면서 대상 cohort가 전부 완료될 때까지 실행(계속 경쟁하는 정상 환경).
- 2500번 이후 도착 자체를 금지하고 대상 cohort를 완료(drain 환경).

전자는 계속되는 경쟁을 제거하지 않으며 후자는 마감 후 workload를 감소시킨다. 고정 completion count만 보고 종료하는 제3의 방식은 완료 순위가 다른 정책 사이에서 동일 job ID 집합을 보장하지 못한다. 이 비교는 위 프로토콜에서 직접 유도한 해석이다. AgenticEvolve 예제는 기존 논문의 공식 재현 패키지라는 근거가 없고 라이선스·정확한 코드 버전·실행 검증·알려진 결함은 not found. 그러므로 원본 코드를 이식하지 않고 평가 규칙의 예로만 사용한다.

### 3.5 추가 정적 인스턴스: JSPLib의 범위와 오류 경고 (B)

SchedulingLab 공개 모음은 abz 5, dmu 80, ft 3, la 40, orb 10, swv 20, ta 80, yn 4, gen 4,225 인스턴스를 README에 적고 있으며 데이터가 정확하지 않을 수 있으니 원 논문을 참조할 것을 경고한다. https://github.com/SchedulingLab/jsp-instances
ScheduleOpt의 별도 모음은 랜덤 322, 산업형 합성 44, stress-test 10을 구분하며 JSON/text 인스턴스, 표준 엔진 비교와 best-known bounds 이력을 제공한다. https://github.com/ScheduleOpt/benchmarks/blob/main/jobshop/README.md ; https://scheduleopt.github.io/benchmarks/jsplib

두 자산의 수량을 합쳐 하나의 독립 표본으로 세면 중복 위험이 있다. 원 인스턴스의 권리 및 개별 데이터 오류 목록은 not found. 이 자료는 작업 선후관계/스케줄 완전성·연산 규모를 검증하는 보조 수단이지 due-date 및 미완료 비용의 정답으로 무조건 사용할 수 없다. 가중 지각 검증에는 3.1이 더 직접적이다.

## 4. 동적 차량경로·당일 배송·dial-a-ride 대회 및 코드

### 4.1 EURO Meets NeurIPS 2022 VRPTW: 독립 검증기가 마지막 미서비스를 막는다 (A)

Kool, Bliek, Numeroso, Y. Zhang, Catshoek, Tierney, Vidal, Gromicho (2022), Proceedings of NeurIPS 2022 Competitions Track, PMLR 220:35–49, https://proceedings.mlr.press/v220/kool23a.html
공식 규칙/대회: https://ortec.github.io/euro-neurips-vrp-2022/ ; https://euro-neurips-vrp-2022.challenges.ortec.com/
코드/인스턴스: https://github.com/ortec/euro-neurips-vrp-2022-quickstart
환경: https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py

획득: quickstart clone, Python 3.8 이상 및 C++ 컴파일러/make로 install.sh 실행. 공개 baseline은 HGS-VRPTW 및 greedy/lazy/random dispatch 전략. README의 실행 명령은 다음과 같다.

~~~sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh
~~~

규모: 공식 문제 설명에서 고객 200~1,000명, 동적 요청은 1시간 epoch 단위, 50개 초과 팀 제출(대회 논문). 공개 인스턴스의 전체 수와 hidden final 인스턴스 전체 원본 접근은 not found. 라이선스: 코드는 MIT, 인스턴스 데이터는 CC BY-NC 4.0. 따라서 상업용 TAKT에 인스턴스를 그대로 내장할 권한은 이 라이선스로 확보되지 않는다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://creativecommons.org/licenses/by-nc/4.0/

목적함수는 순수 주행시간을 거리 비용처럼 최소화한다. 대기시간 제외; 차량용량, 고객 서비스 개시 time window가 hard constraints. 동적 설정에서는 현재 epoch에 처리해야 하는 must-go와 미래로 연기할 수 있는 요청을 구별하고 마지막 epoch에는 모든 요청이 must-go이다(공식 규칙). environment.py에 must_dispatch 및 종료 후 hindsight problem을 얻는 인터페이스가 있다. 원문:
https://ortec.github.io/euro-neurips-vrp-2022/
https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py

이를 수식으로 표현한 본 조사 해석:

$$
\min\sum_{(i,j)}c_{ij}x_{ij}\quad\text{s.t.}\quad
\sum_{v} y_{iv}=1\ \forall i\in M_e,\quad t_i\in[a_i,b_i].
$$

c_ij는 주행시간, x_ij는 해당 arc 운행 횟수, M_e는 epoch e의 must-go 요청 집합, y_iv는 차량 v가 i를 서비스하도록 배정됐는지 여부, t_i는 서비스 개시 시각. 마지막 epoch E에서 M_E는 남은 전체 요청이다. 실제 코드의 모든 제약을 나열한 완전 formulation은 아니고 누락을 방지하는 핵심 계약만 표현한 것이다.

우리에게 중요한 점: 필수 수요의 커버리지를 비용 절감과 분리한 외부 평가 규칙. 미배송을 허용하고 아무 비용도 부과하지 않는 구조와 다르다. 기존 ledger에 terminal estimator를 억지로 넣지 않더라도, 특정 의무 수요를 누락하면 benchmark 자체를 실패 처리할 수 있다. 다만 배송 경로의 배정과 조립 작지의 실제 완료는 다르므로 배차됨을 완료로 기록하지 않는다.

재현 자료 추가: 2위 OptiML의 https://github.com/N-Wouda/Euro-NeurIPS-2022 는 benchmark.py, benchmark_dynamic.py, 미래 요청 샘플을 이용한 postponement 코드와 튜닝 스크립트를 제공한다. 획득: poetry install 및 CMake 빌드, submodule 준비. 독립 코드 라이선스 및 전체 공개 데이터 수: not found(quickstart의 MIT/CC BY-NC를 이 repo에 무조건 전이하지 않음). 비교할 때 solver 시간제한과 미래 정보를 동일하게 유지할 것. 최종 비공개 데이터 미확보, 하드 time window 및 실제 작지 단가 없음은 적용 한계다. 평가 코드가 실제로 모든 누락·중복을 어떻게 거부하는지의 전 분기 실행 확인과 알려진 버그: not found.

### 4.2 OR-Tools Routing: 미서비스 허용 시 비용을 명시적으로 넣는 정답 사례 (A)

Google OR-Tools, Apache-2.0:
https://github.com/google/or-tools
https://developers.google.com/optimization/routing/penalties

공식 튜토리얼은 capacity가 부족하여 전부 방문할 수 없을 때 AddDisjunction으로 생략 비용을 부과한다. 설명의 작은 예: 용량 50, 세 고객 총수요 60, 고객당 생략비용 100. 실제 거리비용만 최소화하는 대신 누락 비용을 포함한다. 큰 Python 예제의 demands 배열은 depot 포함 17개 노드이며 차량 4대 용량 각 15. 설치 pip install ortools; 공식 예제 코드(Python/C++/Java/C#)를 그대로 재현 가능. 튜토리얼 데이터의 별도 라이선스 및 이 예제 관련 버그 목록: not found; 솔버 코드는 Apache-2.0.

$$
\min \left(\sum_{i,j}c_{ij}x_{ij}+\sum_i P_i(1-y_i)\right).
$$

P_i는 고객 i를 누락할 경우의 비용, y_i는 방문 여부. 이 방식은 미서비스에 비용을 부여하지만 모든 요청을 반드시 처리한다는 뜻은 아니다. 벌금보다 절감할 경로비가 크면 추가 누락을 선택할 수 있다. 문서도 큰 벌금은 방문 최대화를 우선하고 작은 벌금은 비용 절감 목적의 누락을 허용한다고 설명한다. 단위는 거리 또는 비용으로 일치시켜야 한다.

우리 경우 terminal의 미완료 작지를 합법적 취소/외주/서비스 실패로 분류하고 비용을 부과하는 별도 모델의 시험에 적합하다. 반대로 언젠가 완수할 주문을 영구 reject와 동일하게 취급하면 잔여 완료시간 의미가 사라진다. 수요 하나를 빼면 비용이 절감되는 사례를 만들고 penalty=0, 작은 P, 큰 P를 비교하라. 이 예제의 100 또는 1000을 실제 자동차 비용에 사용하라는 근거는 없다.

### 4.3 DVRPSR: 실제로 거절 카운터를 남기는 재현 패키지 (B)

Zhang, Luo, Florio, Van Woensel (2022 온라인 공개), Solving Large-Scale Dynamic Vehicle Routing Problems with Stochastic Requests, European Journal of Operational Research.
https://arxiv.org/abs/2202.12983
https://www.sciencedirect.com/science/article/pii/S0377221722005677
https://github.com/amflorio/dvrp-stochastic-requests

저장소에 in, reqs, offline_plans, results 및 C++ src가 있고 greedy, PFA, rollout, potential-based 정책을 제공한다. 목적은 수락 및 서비스된 동적 요청 수를 최대화하고 주어진 시각까지 차량을 depot에 복귀시키는 것이다. README 예시 출력의 static 42, dynamic accepted 135, rejected 93, acceptance ratio 0.592105는 실제 논문 전체 평균이 아닌 예제 결과다. 전체 인스턴스 수 및 LICENSE 본문의 구체적 식별자는 not found. LICENSE 파일은 존재하므로 사용 전 확인. Boost 및 CPLEX가 필요하고 공개 저장소가 CPLEX 바이너리의 권한까지 주지는 않는다. 공개 문서가 명시한 실행상의 제한은 대규모 인스턴스에서 잠재가치 정책과 rollout이 매우 느릴 수 있다는 것이다. 예: 최대 인스턴스에서 PbP(H=50)가 요청당 150초까지 걸릴 수 있음(하드웨어 의존, README 보고). 기타 버그: not found.

$$
AR=\frac{N_{\rm accepted}}{N_{\rm accepted}+N_{\rm rejected}}.
$$

이 비율은 해당 예제의 출력으로 검산할 수 있다. 우리 OTIF와 달리 승인/거절의 분모다. 우리 제안은 offered demand, accepted, physically completed, rejected/cancelled, open을 서로 다른 상태로 저장하고 다음 항등식을 강제하는 것이다.

$$
N_{\rm offered}=N_{\rm rejected}+N_{\rm cancelled}+N_{\rm completed}+N_{\rm open}
$$

(서로 배타적인 종료 상태와 중복 없는 ID라는 조건). 거절하면 정책 입장에서 작지가 사라지는 경우도 분모에 남도록 한다. 모든 요청을 의무 처리하는 자동차 계획과 선택적 수락 routing 문제를 동일시하지 않는다.

### 4.4 RL routing 비교 및 DARP 재현 패키지

| 자산 | 얻는 법·라이선스·규모 | 검증 가능/불가 및 결함 |
|---|---|---|
| Akkerman, Mes, van Jaarsveld (2024), Computers & Industrial Engineering, 110747. https://doi.org/10.1016/j.cie.2024.110747 ; https://github.com/frakkerman/dynamic_vrp_rl | git clone --recurse-submodules; C++20 DynaPlex, MIT. 전체 instance 수 not found | 동적 요청의 RL 정책 비교 및 상태/행동 변형. 실제 미서비스 의도적 악용 사례와 해당 terminal reward 전체 코드 확인: not found. 자동차 생산 원가 검증 불가. 의존 submodule 버전을 고정해야 함 |
| lab-core/dynamic-ips, Online Dial-a-Ride with Column Generation. https://github.com/lab-core/dynamic-ips ; https://doi.org/10.5281/zenodo.18745880 | README상 두 benchmark set, Riley_Benchmark Manhattan 1,718-cell grid. Git LFS 설치 후 clone/lfs pull. MIT 코드, 데이터 개별 라이선스 및 건수 not found. Gurobi/CPLEX 별도 필요 | 실제 요청 및 차량의 online 배정과 재현 파이프라인 후보. 직접 페이지 재열람은 cache miss여서 검색에 반환된 README 근거까지만 사용. 미서비스 terminal penalty의 정확한 구현 및 알려진 오류 not found |
| brenobeirigo/darp, Ho 등(2018) survey에 연결된 DARP 데이터 수집 도구. https://github.com/brenobeirigo/darp ; https://sites.google.com/site/darpsurvey/ | data/download_benchmark.py, data/benchmark_instances.csv. 전체 인스턴스 건수 및 라이선스 not found | pickup/drop-off 쌍, time window와 용량 제약 확인용. 승객 미서비스와 자동차 생산 지각은 별도. 다운로드 링크의 생존 및 모든 원본 라이선스, terminal 벌금 구현 not found |

이 자산들은 동적 정책의 독립 구현을 찾는 데 유용하지만 해당 시스템들에서 agent가 늦은 주문을 의도적으로 숨겼다는 문서화된 실패를 확인한 것은 아니다. 실제 reward gaming 사례와 재현용 agent checkpoint/trajectory가 함께 공개된 자료는 **not found**. 따라서 다음 절의 adversarial 정책 시험은 기존 연구의 재현이 아니라 우리 목적함수 결함을 검출하기 위한 신규 시험이다.

## 5. RL·재고·공급망: 완료 이벤트가 아니라 상태에 비용을 부과하는 코드

### 5.1 OR-Gym: 기간별 backlog 비용의 실제 수식과 코드 (A)

Hubbs, Perez Parra, Sarwar, Sahinidis, Grossmann, Wassick (2020), OR-Gym: A Reinforcement Learning Library for Operations Research Problems, preprint/프로젝트. 종합 보고서와 중복하나 이번에는 직접 코드와 실행 환경을 확인했다.
https://github.com/hubbs5/or-gym
https://github.com/hubbs5/or-gym/blob/master/setup.py
https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py

획득: GitHub clone 또는 원 패키지. MIT. setup.py는 gym<=0.21.0, Python>=3.7을 선언한다. 현대 Gymnasium과 API가 다르므로 가상환경·버전 고정 필요. 기본 코드 규모: 30기간, 4 stage(3개 finite inventory, 마지막 무한 원재료), 초기 재고 [100,100,200], 리드타임 [3,5,10], discount α=0.97; 이들은 기본 예시이지 실측치가 아니다. 전체 외부 인스턴스 수: 해당 없음/ not found.

소스의 상태 U(미충족 수요·발주)는 B(backlog) 또는 LS(lost sales)에 저장된다. backlog 모드에서는 이전 기간 미충족 주문을 다음 기간 수요 및 replenishment 요청에 추가한다. n 기간 이익 식은 소스에서 다음과 같은 의미다.

$$
P_n=\alpha^n\sum_m(p_mS_{m,n}-r_mRR_{m,n}-k_mU_{m,n}-h_mII_{m,n}).
$$

m=stage, n=period, S는 판매·출하량, RR은 보충 발주/생산량 배열, II는 보유 재고, p는 판매단가, r은 보충·생산 원가, k는 미충족량당 비용, h는 재고 단위 보유비. reward=P_n이며 마지막 period에 도달하면 done이다. 이 master 클래스의 해당 step 함수에 별도 terminal salvage나 미래 backlog 일괄 청산은 보이지 않는다. 전체 OR-Gym의 모든 환경에 terminal 가치가 없다는 주장은 아니다.

우리의 일회성 완료 지각비용과 다른 결정적 점은, 미충족 상태를 유지하는 동안 U가 다음 기간으로 이어져 반복 비용에 포함된다는 것이다. 단, OR-Gym의 backlog는 수량 기준이며 모든 미충족 수요가 즉시 비용이 된다. 우리 모델은 납기 이전 open에 지각비를 부과하면 안 된다. 이를 옮길 때 backlog age와 due-date ID를 추가해야 한다. discount를 그대로 사용하면 우리 비할인 총비용과 일치하지 않으므로 α=1로 설정하고 한 단계씩 대조하는 시험을 권고한다.

정적 검토에서 드러난 호환성/모델 한계: old Gym 4-tuple step API, 전역 NumPy seed 방식, 단일 제품/1:1 생산구조, 명시적 차량 라우팅 없음. 같은 seed라는 이유로 정책 간 난수 소비가 동일하다고 가정하지 말고 외부 user_D 배열을 고정하라. 관련 공개 bug ID와 재현 결과: not found. 현대 포팅 후보 https://github.com/r2barati/or-gym-inventory 는 backlog/lost sales 각각의 Gymnasium benchmark 스크립트를 안내하나 원본과의 수치 등가성, 코드 라이선스·전체 규모는 추가 확인이 필요하다.

### 5.2 DeepBeerInventory-RL: trajectory를 포함한 공급망 RL 실험 (B)

Oroojlooyjadid, Nazari, Snyder, Takáč (2022, 온라인 2021), A Deep Q-Network for the Beer Game: Deep Reinforcement Learning for Inventory Optimization, Manufacturing & Service Operations Management 24(1), 285–304.
https://doi.org/10.1287/msom.2020.0939
https://github.com/OptMLGroup/DeepBeerInventory-RL
https://raw.githubusercontent.com/OptMLGroup/DeepBeerInventory-RL/master/clBeergame.py

획득: clone 후 requirements.txt, main.py, config.py, data.zip 확인. BSD-3-Clause 코드. 일반 beer game의 4단계 구조와 cooperative 총비용 비교를 활용한다. data.zip의 데이터 세부 라이선스, 데이터 파일 개수 및 bytes: not found. README에는 config.ifsaveHistInterval을 이용한 각 에이전트의 받은 주문·출하·inventory·reward·action·open order 등 trajectory 저장이 명시된다. 공식 논문은 RL과 base-stock 등 행동 비교를 다루지만 TAKT의 지각가격이나 운송경로를 측정한 논문이 아니다. 소스는 TensorFlow를 import하고 기존 구현의 의존성 호환성 확인이 필요하다. 실제 실행 결과, 알려진 오류 및 terminal 별도 salvage의 정확한 함수: not found.

전형적인 기간 상태비용을 우리 시험용 식으로 쓰면

$$
g_t=\sum_m (h_m I^+_{m,t}+b_m B_{m,t})
$$

I^+는 on-hand 수량, B는 backorder 수량, h,b는 단위·기간당 비용. 이 식은 beer game 계열의 비용 구조에 해당하며 특정 학습 코드의 모든 reward shaping을 재현한 식은 아니다. 기존 MIT 설명 https://web.mit.edu/jsterman/www/SDG/beergame.html 과 위 논문이 배경. 이 자산이 유용한 이유는 단순 평균 reward뿐 아니라 매 기간의 backlog/order trajectory를 보존할 수 있다는 점이다. 우리도 평가자에게 실제 종료 open-order 상태를 제공해야 하며, agent가 관측한 상태와 외부 검증자의 계측 로그는 구별한다.

### 5.3 Stockpyl: 학습 없이 공급망 비용 검증 (A)

Lawrence V. Snyder(2023), Stockpyl, 공개 소프트웨어.
https://github.com/LarrySnyder/stockpyl
https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

획득: pip install stockpyl; MIT. 저장소에 datasets, notebooks, tests가 있으며 공식 튜토리얼은 1,000기간·rand_seed=42의 simulation 예와 기간당 평균비용, 공급망 node의 재고·backorder·in-transit holding/stockout 비용 출력을 제공한다. 전체 benchmark 데이터 수: not found. 튜토리얼의 1,000기간은 예제 설정일 뿐 실제 물류 보드의 적정 지평이라는 근거가 아니다.

기간 t, node m의 net inventory가 x라면 선형 비용 검증용 식은 h_m x^+ + b_m(-x)^+이다. 공식 튜토리얼은 비선형 비용 함수도 허용하며 BO, HC, SC, ITHC, TC 등 기간별 데이터가 출력된다. 따라서 단순 미충족 재고의 상태비용을 학습 정책과 분리하여 확인할 수 있다.

우리 경우: 조립의 모든 부품 동시 확보 제약과 작지 납기를 얹기 전에, 1개 부품 공급 지연이 backlog 비용으로 기간별 합산되는지 시험할 대조군으로 적합. 단순 Stockpyl 비용을 line-stoppage 및 주문 지각비용과 동일시하지 않는다. terminal의 별도 미완료 작지 지각·잔여 완료시간 모델, 이 기능의 알려진 오류 및 외부 산업 검증 비용 데이터는 not found.

### 5.4 RL 종료 semantics와 악용 검출의 실험 규칙

Pardo, Tavakoli, Levdik, Kormushev (2018), ICML, https://proceedings.mlr.press/v80/pardo18a.html 및 Gymnasium 공식 https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ 는 기존 보고서의 출처다. 이번 조사에서는 API를 테스트 대상으로만 사용한다. 종료(terminated)와 외부 계산 절단(truncated)을 분리하고, 후자에서 미래 가치 추정의 bootstrap을 유지하는 규칙이 이 코드 기반 benchmark의 독립 check가 된다.

비할인 cost ledger를 reward로 바꿀 때는

$$
R_t=-g_t,\quad G=\sum_{t=0}^{H-1}R_t-\Phi(S_H).
$$

g_t는 해당 구간의 물류비/지각비 등 화폐 비용이고 Φ는 채택한 terminal value(추가 미래 비용, 화폐). γ<1을 적용하면 기존 비할인 비용과 순위가 달라질 수 있으므로 훈련 목적함수와 평가 장부를 분리한다. 실제 finite operating day가 관심이면 horizon 자체가 종료이며, 연속 운영을 계산상 잘라놓은 경우에는 truncation이다. 어떤 것으로 정의할지는 사용자 사업 목적에 따라 결정해야 한다.

악용 검출 시험은 RL을 학습시키기 전 deterministic 정책으로 수행한다. 다음 정책에 대해 비용 및 서비스 계약을 대조한다: 모두 무시, 늦은 주문만 무시, 마지막 1 tick에 중지, 장부 갱신 직전 완료, 주문을 취소 후 다시 생성, 실제 배송 없이 배차 완료만 기록, 기계/차량 무한 대기. legacy의 zero-late loophole은 수식으로 검출 가능하다. 공개 연구에서 이와 정확히 동일한 agent가 악용한 실증 로그는 not found. 그러므로 우리 시험에서 발견되기 전까지 실제 학습 실패 사례라고 서술하지 않는다.

## 6. 교통 시뮬레이션과 검열 통계: 미완료 상태를 저장하는 공개 도구

### 6.1 Eclipse SUMO: 완료 편향을 설정으로 노출하는 사례 (A)

공식 문서:
https://sumo.dlr.de/docs/Simulation/Output/index.html
https://eclipse.dev/sumo/docs/Simulation/Output/TripInfo.html
https://sumo.dlr.de/docs/Simulation/Taxi.html
https://github.com/eclipse-sumo/sumo
https://sumo.dlr.de/doxygen/d1/dc9/_m_s_device___tripinfo_8cpp_source.html

공식 Output 문서에는 기본 운행 집계에 도착 완료 차량만 포함하고, --tripinfo-output.write-unfinished 옵션을 켜면 실행 중인 차량을 포함한다고 되어 있다. 해당 옵션 사용 시 종료 시점까지 삽입 못한 차량의 departure delay waiting도 별도로 제공한다. Taxi 문서는 dispatch 알고리즘·pending reservations·ride abort와 종료 설정을 설명한다. 코드 및 실행 도구는 공식 저장소에서 얻을 수 있다. SUMO 라이선스의 정확한 선택/버전 조건 및 예제 데이터 개별 라이선스는 이번 확인 범위에서 not found(사용 전 LICENSE 확인). 해당 옵션은 도구 설정이지 고정 데이터셋이 아니므로 정해진 인스턴스 크기 없음.

시험 예: 동일 입력으로 --end H와 --tripinfo-output out.xml을 사용한 run에 unfinished 옵션 유무를 비교한다. 누락된 이동 객체를 추출하고 실제로 도착한 차량 수, 운행 중인 차량 수, 출발 지연 차량을 별도 대조한다. 자동차 물류의 work order에 대한 직접 지각비용은 아니다. 부분 운행 duration을 전체 운행시간과 동일하게 평균 내면 다른 추정 대상이 된다. 공식 문서가 기본 제외 방식을 밝힌 사실은 '버그'가 아니라 출력 정의의 명시적 차이다. 이 옵션의 알려진 오작동 목록 및 자동차 라인 납기 연동 코드는 not found.

**TAKT에서 취할 점:** completion-only KPI를 기본값으로 유지하더라도, write-unfinished와 동등한 별도 snapshot과 행 단위 censor indicator를 표준 출력 계약으로 설정한다.

### 6.2 lifelines: 시간-사건 검열을 직접 계산하는 통계 도구 (A)

https://lifelines.readthedocs.io/en/latest/fitters/univariate/KaplanMeierFitter.html
https://lifelines.readthedocs.io/en/stable/lifelines.utils.html
https://github.com/CamDavidsonPilon/lifelines

획득: pip install lifelines. 공식 문서의 KaplanMeierFitter.fit(durations,event_observed,entry)와 restricted_mean_survival_time을 사용. 이 조사에서 패키지 라이선스 원문을 확인하지 못해 SPDX 표기는 not found. 도구 자체의 고정 인스턴스 수는 해당 없음; 문서 예제 데이터 waltons 사용 가능하나 제조 데이터는 아니다. 이 문제와 관련된 알려진 right-censoring 버그는 not found.

release a_i, 완료 C_i, cutoff H에 대해

$$
Y_i=\min(C_i,H)-a_i,\qquad \delta_i=\mathbf1(C_i\le H).
$$

$$
\widehat S(u)=\prod_{t_j\le u}(1-d_j^{(e)}/n_j),\qquad
\operatorname{RMST}(\tau)=\int_0^\tau\widehat S(u)\,du .
$$

여기서 시간은 tick 또는 시간 단위, S(u)=작지가 release 후 u까지 여전히 미완료일 확률, t_j는 관측 완료 사건 시점, d_j^(e)는 그 시점 완료 수, n_j는 직전 위험집합 수, τ는 모든 비교 정책에 공통으로 정한 추적 한도. RMST는 제한 평균 체류시간이며 통화 비용이 아니다. KM 및 RMST 함수 출처는 위 공식 문서다.

한계: 고정 날짜 H라도 늦게 release된 주문이 다른 제품·부하·우선순위를 갖는 경우 추적 길이와 완료시간이 관련될 수 있다. 따라서 정책별 단순 pooled KM을 무조건 비편향으로 해석하지 않는다. release 구간, 제품/공장/수량 strata, 동일 cohort와 common τ를 우선하고, 시드 단위의 군집/짝 비교를 유지한다. H 이후 모든 작업의 완전한 지각은 이 통계만으로 식별되지 않는다. H 이전 due date의 OTIF는 고정 분모와 상태가 있으면 이미 확정적 성공/실패이고 검열 보정할 필요가 없다. 이는 우리 지표 정의에서 유도되는 구별이다.

## 7. 자동차 물류 및 인접 분야의 공개 실측·합성 데이터

### 7.1 DT-DISPO: 독일 실제 heavy-duty freight 운송 배차 데이터 (C)

데이터 제공자 Winkler, Tom; Heindl, Laura (2026), Technical University of Munich, https://zenodo.org/records/19052657 ; DOI https://doi.org/10.5281/zenodo.19052657
데이터 논문: Heavy commercial vehicles’ disposition: Anonymized dataset of German truck freight transport order trips (DT-DISPO), Data in Brief 67 (2026), 113019, https://doi.org/10.1016/j.dib.2026.113019 ; https://www.sciencedirect.com/science/article/pii/S2352340926005573

획득: Zenodo의 dataset_hdv_order_data.csv, 2.5 MB, MD5 fd00233fe87b9f84cbac6245904b7bd8 (공개 레코드). 논문 메타데이터/초록에 31,352 disposition records, 2개 독일 freight forwarder, 차량 37대 및 83대, 2024년 각각 5개월 및 10개월 운영 구간이라고 명시된다. 초록은 총 16개월이라고도 기술한다. 두 구간의 월수를 단순 합하면 15개월이므로, 정확한 총 관측 기간은 원 CSV 및 저자 설명을 추가 확인하기 전 확정하지 않는다. 내연기관 차량이며 시작/종료 위치, 일정 time windows, 주행거리, 차량 및 운전자 할당 데이터가 제공된다고 보고된다.

라이선스: 논문 페이지는 Creative Commons로 표시되나 CSV의 정확한 license identifier는 not found. 이번 조사에서 Zenodo 재열람은 HTTP 429, 출판사 본문 재열람은 403이었다. 초기 검색에서 반환된 공개 레코드 및 초록의 메타데이터까지만 검증했다. 데이터 행 다운로드 및 MD5 대조는 하지 않았다. 알려진 데이터 오류/누락·실제로 거절되거나 운송되지 않은 주문의 포괄 범위·실제 완료 및 납기 지각 비용 컬럼의 의미는 not found.

가능한 것: 우리 29대 등 차량 규모와 비교 가능한 실제 fleet dispatch 입력의 구조, 운송거리 및 계획 시간창의 보조 보정. 불가능한 것: BMW Leipzig 혹은 특정 자동차 제조업체 공급망이라고 가정하기, 미완료 제조 작지의 비용이나 조립 line-stoppage, 외주가격 및 인과적 policy effect 추정. 계획 시간창의 끝과 실제 출고·도착·작지 완료를 구별하지 않으면 잘못된 OTIF가 생성될 수 있다. 따라서 실측 자료는 운송 입력 현실성 검증에만 사용하고 H3 장부 정확성은 독립 시험으로 판정한다.

### 7.2 BPI Challenge 2019: 구매 주문 이벤트의 검열/분모 시험 (C)

van Dongen, Boudewijn (2019), BPI Challenge 2019, 4TU.ResearchData, https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1
공식 대회: https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/
데이터 접근: https://data.4tu.nl/file/35ed7122-966a-484e-a0e1-749b64e3366d/864493d1-3a58-47f6-ad6f-27f95f995828 ; CSV 접근 안내 https://www.processmining.org/event-data.html

공식 대회 설명은 2018년 구매 주문에서 수집한 150만 개 초과 이벤트와 익명화된 거래 의미를 설명한다. 대회 제출 보고서에는 1,595,923 이벤트, 251,734 case, 42 activity가 명시되며 일부 timestamp가 설명된 날짜 범위 밖에 있다는 지적이 있다. https://icpmconference.org/2019/wp-content/uploads/sites/6/2019/07/BPI-Challenge-Submission-8.pdf (해당 제출 보고서의 서술을 검색에서 확인; PDF 전체에 대한 추가 페이지 판독은 하지 않았으며 수치를 독립 재계산하지 않았다.) 구매 문서 76,349건이라는 추가 메타데이터는 https://skpm.readthedocs.io/en/latest/autoapi/skpm/event_logs/bpi/index.html 에서 확인된다. 데이터는 paint/coatings 분야의 purchase-to-pay 사례이며 자동차 제조 작지가 아니다.

데이터 라이선스 정확한 식별자: not found. XES 형식 또는 CSV; 파일 bytes는 not found. 공식 설명에 익명화 및 금액 수치 반올림 가능성이 명시되며 승인 workflow는 포함되지 않는다. 날짜 범위 밖 이벤트가 있는 점은 위 참가 보고서의 관측이며 데이터셋 전체의 정확성 결함으로 일반화하지 않는다. 원 로그가 모든 offered order를 포함하는지, 종료일 당시 미완료 case가 얼마나 남았는지, 실제 납기 컬럼, 조립 완료·운송비·잔여 비용은 not found.

재사용 제안: 주문 header와 line-item을 구별하는 ID 설계, 다중 goods receipt 이벤트, 중복 제거, 임의 날짜 cutoff 이후를 가린 관측 데이터를 만들고 전체 로그의 해당 case 추적과 비교한다. 마지막 관측 이벤트를 무조건 completed로 처리하지 않는다. 폐기·취소·부분 입고는 별도 상태를 갖는다. 승인 프로세스 미포함 및 익명화 때문에 모델의 실제 원가 검증에는 부적합하다.

### 7.3 합성 물류 event log: 여러 객체를 잇는 구조와 재현 도구 (C)

Knopp, Graves (2026), RWTH Aachen, Container Logistics Object-centric Event Log v3. https://zenodo.org/records/18373888
공식 레코드는 CPN-Tools로 만든 합성 OCEL 2.0 로그와 CPN 및 SQLite를 내려받을 수 있다고 설명한다. 고객 주문에서 생산 사이트의 pickup, terminal 및 shipment로 이어지는 합성 사례다. 파일 건수·bytes·정확한 데이터 및 CPN 모델 라이선스: not found. 재열람 429로 공개 레코드 검색 메타데이터만 확인했으므로 실제 SQL 스키마·알려진 오류·종료 미완료 데이터 포함률 not found.

또 다른 후보: Fructuoso, Catarina Martins (2026), Logistics Flow from Customer Order to Container Shipment, https://doi.org/10.5281/zenodo.20112166 ; 공개 카탈로그 https://datasetcatalog.nlm.nih.gov/dataset?q=0002963736 . Simio에서 생성한 합성 운영 이벤트 및 KPI 테이블이라고 카탈로그에 명시되고 CC BY 4.0으로 표시된다. 파일 건수, 정확한 원 모델 포함 여부, 버그는 not found. 실제 기업 실측이 아니다.

적용 제안: 물류작지, 트럭 tour, 부품, 공장 및 batch의 다대다 연결을 기록하는 테스트 fixture로 사용한다. 프로젝트는 입고 후 로트 동일성이 없으므로 존재하지 않는 physical lot trace를 복원했다는 주장을 피하고 수량 장부의 allocation과 실제 물리적 동일성을 구분한다. 합성 데이터가 실제 자동차 공장을 대표한다는 검증은 불가능하다.

### 7.4 자동차 디지털 트윈: 공개 실측의 공백

기존 조사에서 확인한 Hwang 등(2024), KSII Transactions on Internet and Information Systems, 자동차 tier-1 물류 디지털 트윈 사례 https://koreascience.kr/article/JAKO202427443337359.do 및 shop-floor logistics WSC 사례 https://ieeexplore.ieee.org/document/9383936/ 에서 KPI 및 DES 적용은 확인되지만, 이번 시각에서 필요한 원시 work-order ID·release·due·close·미완료 snapshot·수량·단가·각 정책의 공통 시드가 결합된 재현 패키지와 사용권·크기는 **not found**. 논문 자체 공개 여부를 원시 로그 공개로 간주하지 않는다.

BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota-area Mikawa, Hyundai Asan 및 BMW Spartanburg의 공장별 납기/미완료·라인정지·운송 원시 비용을 함께 가진 공개 benchmark: **not found**. 따라서 자동차 디지털 트윈의 실무 타당성, 특히 line-stoppage와 tardiness의 가격 계수를 외부 코드에서 얻었다는 주장은 하지 않는다.

향후 현장 제공 데이터 최소 사양(본 조사 제안): 동일 time zone, order_id, release, due, promised quantity, actual completion 또는 H censor 상태, plant, BOM version, 물류 pickup/delivery, 재고 부족/라인정지 이벤트, 비용 계약 단위, 폐기·취소·미발행 식별. 이를 확보해야 외부 실측 기반의 full tardiness 및 double-counting 여부를 별도로 검증할 수 있다.

## 8. 후보 수정안: 공개 근거에서 실제 구현과 깨지는 조건으로 연결

기호: H는 tick 단위 종료시각, a_i release, d_i 납기, C_i 완료시각(미관측이면 ∞로 표기하되 미래 실제 완료시간이라는 주장은 아님), q_i 주문 수량, k_i 단위 수량·tick당 비용, w_i=q_i k_i(비용/tick). x^+=max(x,0). 현재 고정 주문수량과 선형 지각 비용을 가정한다. 모든 대상은 외생적으로 발행된 주문 집합 J_H이며 최초 상태에 이미 지각한 주문이 있다면 시작 전 비용을 당기 비용과 분리한다.

### 8.1 수정안 1 — 미완료 overdue를 매 tick 누적

기존 및 수정식(프로젝트 정의에서 직접 유도):

$$
L_0(H)=\sum_{i\in J_H}w_i(C_i-d_i)^+\mathbf1(C_i\le H),
$$

$$
L_1(H)=\sum_{i\in J_H}w_i[\min(C_i,H)-d_i]^+.
$$

위 표기는 a_i≤d_i, 시작 전 지각 없음, 취소로 사라지는 주문 없음이라는 조건에서 적용한다. 더 일반적인 운영기간 [0,H)의 추가 발생비용은

$$
L^{window}_1=\sum_i w_i[\min(C_i,H)-\max(0,a_i,d_i)]^+,
$$

즉 해당 주문이 실제로 open 및 overdue인 시간 길이다. 부분 완료를 비용에서 인정하는 계약이라면 q_i를 잔량 q_i(t)로 바꿔 적분해야 하며 완료 주문 기존식과의 등가성은 깨진다. 프로젝트 현재 계약은 전체 수량×작지 마감 지각이므로 잔량식은 별도 원장 버전으로 취급한다.

정수 tick에서는 [t,t+1) 동안 open이고 t≥d_i인 경우 비용 w_i를 부과한다. t>d_i로 구현하면서 interval 시작점을 사용하면 한 tick 누락된다. 완료가 H에서 발생하면 [H−1,H)의 지각은 비용에 포함되되 H 이후에는 부과하지 않는다.

$$
L_1-L_0=\sum_{i:C_i>H}w_i(H-d_i)^+\equiv A_H.
$$

이는 위 가정하의 항등식이다. 외부 근거: OR-Gym의 kU 상태비용 https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ; Stockpyl의 기간별 BO/SC https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; Yang, Xu, Wang (2021), Sensors 21(3), 1019, 미완료 job의 interval 지각 증가 보상 https://www.mdpi.com/1424-8220/21/3/1019 (기존 조사와 중복; 해당 RL 코드 재현 패키지 not found). OR-Library 완결 정답으로 H≥max C_i에서 검산 가능 https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html .

무엇을 고치는가: 이미 발생한 지각을 완료하지 않아 숨길 수 없게 한다. 동일 주문의 완료를 H 이후에서 H 이전으로 앞당기면 그 주문의 L_1은 증가하지 않는다. 무엇을 못 고치는가: H 이후 지각, 미래 납기만 가진 주문을 전혀 진행하지 않는 유인, 다른 비용/제약과의 tradeoff. 배차 score에 이 ledger를 연결하면 정책 자체도 바뀔 수 있어 계측 변경과 행동 변경은 별도 팔로 검증해야 한다.

### 8.2 수정안 2 — terminal 잔여 예상 완료 비용

추가 미래 비용을 Φ_H로 명시하고 already-accrued와 중복하지 않는다.

$$
L_2=L_1+\Phi_H,\qquad
\Phi_H=\sum_{i:C_i>H}w_i\left(E[(C_i-d_i)^+\mid S_H,\pi_c]-(H-d_i)^+\right).
$$

S_H는 종료 전체 상태(트럭, 운전/휴식 상태, 물류 재고, 예약된 생산, 외생 수요 등), π_c는 명시된 continuation policy, E는 해당 조건의 기대값. 예측기 대신 고정 continuation rollout을 사용할 수 있다. 기존식 L_0에 full 예상 tardiness를 직접 추가하는 것과 위 방식은 같은 조건에서 동등하지만, L_1에 full 예상 tardiness를 또 넣으면 이중계상이다. d_i>H에서 E[(C_i−d_i)^+]와 (E[C_i]−d_i)^+는 일반적으로 같지 않으므로 ETA 한 개만 넣으면 비선형 hinge 때문에 오차가 날 수 있다.

외부 자산의 대응: DVRPSR의 reward-to-go 근사 및 rollout https://github.com/amflorio/dvrp-stochastic-requests , Akkerman 등 RL 비교 코드 https://github.com/frakkerman/dynamic_vrp_rl , Pardo 등 truncation https://proceedings.mlr.press/v80/pardo18a.html . PyJobShop은 작은 고정 cohort에서 기계 제약하의 완결 스케줄 계산 가능 https://pyjobshop.org/latest/api/pyjobshop.html . 이는 terminal value 구조에 대한 근거이지 자동차 작지 ETA 예측의 공개 정답이나 보정 계수가 아니다.

검증 계획: H 스냅샷에서 이후 실제 continuation으로 얻은 full tardiness와 예측치를 비교; 독립 seed/holdout board로 오차, calibration, 순위 민감도를 기록. 선형 지각의 물리적 최소 잔여 처리시간이 있다면 lower-bound 예측을 만들되 자원 경쟁과 BOM 제약을 무시한 값을 평균 ETA로 사용하지 않는다. 같은 continuation 규칙으로 두 정책을 평가. 실제 잔여시간 estimator의 공개 보정 계수, 적정 penalty 크기, 자동차 공급망에서의 검증오차: not found.

깨지는 것: 순수 8.6일 실현비용이라는 해석, 예측기 편향이 정책 평가로 유입됨. terminal penalty가 공짜 미완료를 줄이는 것은 구조상 가능하지만 충분한 크기 및 상태 의존성을 보장하지 않으면 여전히 누락 유인이 남는다.

### 8.3 수정안 3 — 신규 release 중단 후 drain

H에서 외생 신규 수요 release만 차단하고 J_H의 모든 완료까지 진행한다.

$$
H_{\rm end}=\inf\{t\ge H:\forall i\in J_H,\ C_i\le t\},\qquad
L_3=\sum_{i\in J_H}w_i(C_i-d_i)^+.
$$

외부 독립 참고: SimPy 종료 event https://simpy.readthedocs.io/en/stable/topical_guides/environments.html ; Simio DMV https://textbook.simio.com/Workbook6/working-with-flow-and-capacity-the-dmv.html ; FlexSim 예 https://www.flexsim.com/wp-content/uploads/2025/07/Applied-Simulation-Modeling-and-Analysis-using-FlexSim_5th-ed.pdf ; OR-Library full workload 목적 https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html .

깨지는 것: 새 수요가 없으므로 H 이후의 경쟁과 재고 리듬이 정상 운영과 다르다. 트럭 휴식·연료·인건비·재고·정지 비용의 기간을 따로 명시해야 한다. backlog의 일부를 끝내는 데 필요한 upstream replenish까지 차단해서 교착되는 것을 방지한다. H 이후에 필요한 내부 생산지시·물류를 허용하고 외생 주문 cohort를 고정하는 것이 이 조사에서 채택한 정의다. 종료 불능이면 비용 0이 아닌 non-clearing 상태로 명시하고 cap을 두며, 남은 작업에 대한 정보도 출력한다. 실제 cap 길이나 자동차 정상 종료비용은 not found; 사전 등록해야 한다.

### 8.4 수정안 4 — 고정 release cohort의 평가

$$
J^*=\{i:a_i\in[W,H-c]\},\quad
OTIF^*=\frac{\sum_{i\in J^*}\mathbf1(C_i\le d_i)}{|J^*|}.
$$

W는 warm-up cutoff, c는 추적 여유 tick. 프로젝트가 초기상태까지 성과로 평가하는 terminating simulation이라면 W=0이 적절할 수 있다. 기존 판에서 W나 c를 임의 변경하지 않는다. due-window OTIF의 분모와 별도 표시해야 하고, d_i>H에서 C_i가 관측되지 않으면 그 주문의 eventual on-time을 아직 판정할 수 없으므로 충분히 추적하거나 검열 표기한다.

공개 비교 근거: 3.4의 arrival-index cohort 소스 https://github.com/pengzy-cosmo/AgenticEvolve/blob/main/examples/dynamic_job_shop/simulator.py ; 온라인 도착 생성 코드 https://raw.githubusercontent.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/main/scheduling_environment/simulationEnv.py ; Park 등 https://homepages.ecs.vuw.ac.nz/~yimei/papers/acalci2017-john.pdf .

장점: 누가 평가 대상인지 정책이 바꾸지 못한다. 깨지는 것: 후기 수요 또는 초기 transient를 빼므로 전체 운영기간의 비용/서비스와 다르다. cutoff만 두고 still-open cohort를 제외하는 것은 문제를 해결하지 않는다. 평가 대상은 offered/exogenous work order ID로 미리 고정하고 미완료를 포함하거나 끝까지 추적한다. 정책의 admission/release 자체가 다르면 사전 정의한 demand ID를 공통 모집단으로 삼아야 한다.

### 8.5 수정안 5 — 검열 통계와 미완료 상태를 동반 보고

SUMO unfinished 출력 https://sumo.dlr.de/docs/Simulation/Output/index.html 과 lifelines right-censored API https://lifelines.readthedocs.io/en/latest/fitters/univariate/KaplanMeierFitter.html ; RMST https://lifelines.readthedocs.io/en/stable/lifelines.utils.html 가 구현 참고. H 이후 실제 C_i를 추정하지 않고도 N_open, N_overdue, Q_overdue, A_H를 정확하게 산출할 수 있다. 완료시간의 비교는 동일 cohort와 common τ에서 KM/RMST, stratification과 censoring sensitivity를 추가.

장점: 기존 원장에 손대지 않고 문제를 진단하며 적은 비용으로 도입 가능. 깨지는 것: 완료 관측만을 대상으로 하던 flow time의 해석을 수정해야 하고, 검열가정 위반 가능성. ledger 자체는 고치지 않으므로 단독으로 reward hacking을 막지 못한다.

| 수정안 | 독립 검증 자산 | 현재 8.6일 계약에 대한 변화 | 권고 |
|---|---|---|---|
| 1 accrued | OR-Gym, Stockpyl, OR-Library, SimPy | 완료 비용 보존, 종료 미완료의 이미 발생한 지각 추가; 미래는 제외 | 기본 평가 원장 v2 |
| 2 terminal ETA | DVRPSR rollout, RL truncation, PyJobShop | continuation 및 미래모델 추가, 추정오차 | 선택적 실험 원장 |
| 3 drain | SimPy, Simio, FlexSim, OR-Library | 실행 지평 변경·후기 경쟁 감소 | 독립 정답 대조군 |
| 4 cohort | 동적 job-shop 생성기와 완료 cohort 사례 | 모집단 변경, 추적 조건 필수 | 보조 KPI |
| 5 검열 | SUMO, lifelines, 이벤트 로그 | 정보 투명성, 비용은 불변 | 항상 병행 |

## 9. 재현 가능한 자체 benchmark: 외부 데이터가 없어도 판정할 수 있는 부분

이 절은 공개 자료에서 배운 평가 계약을 적용해 설계한 자체 fixture 사양이며 기존 문헌에 있는 결과가 아니다. 출처가 필요한 배경은 OR-Library의 weighted tardiness https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html , SimPy의 종료 의미론 https://simpy.readthedocs.io/en/stable/topical_guides/environments.html , EURO–NeurIPS의 must-go https://ortec.github.io/euro-neurips-vrp-2022/ , SUMO unfinished https://sumo.dlr.de/docs/Simulation/Output/index.html 이다.

### 9.1 최소 정답 표: 같은 작지의 더 이른 완료가 비용을 증가시키는 결함

H=10 tick, release 0, 납기 4, q=2, k=3 비용/수량/tick, w=6. H 이전 지각만 계산. future close는 입력에서 알고 있는 오라클일 뿐 실제 운영에 미리 주어지는 값이 아니다.

| 실제 C 또는 종료 상태 | legacy L0 | accrued L1 | full 지각(오라클) | 설명 |
|---|---:|---:|---:|---|
| 3 | 0 | 0 | 0 | 정시 |
| 4 | 0 | 0 | 0 | due 동률 |
| 5 | 6 | 6 | 6 | 정확히 1 tick |
| 9 | 30 | 30 | 30 | 종료 직전 |
| 10 | 36 | 36 | 36 | 종료 시 완료 포함 계약 |
| 11 | 0 | 36 | 42 | H에서 검열됨 |
| 20 | 0 | 36 | 96 | 같은 관측 accrued, 다른 미래 |
| 영구 미완료 | 0 | 36 | not found (유한 full 값 없음) | non-clearing 별도 표시 |

오래 걸리는 정책 C=11을 C=9로 개선할 때 기존 비용은 0→30, accrued는 36→30. H에서 이미 발생한 지각 비용의 부호가 올바르게 복원된다. OTIF는 둘 다 실패이므로 이 예가 OTIF 상승의 전부를 설명하지는 않는다.

복수 작지에서 정시율과 legacy 지각 증가가 공존하는 예: H=10, d=(4,4), w=(1,6), baseline C=(5,11), new C=(4,9). 고정 분모 2건, OTIF 0→50%, legacy 1→30, accrued 37→30. 이는 가상의 두 작지 반례다. 프로젝트의 +3.06%p와 연결되는 구조적 가능성을 보여주지만 실제 관측값을 재현한 것이 아니다.

### 9.2 정답 검증기의 최소 독립 구현

다음은 외부 코드 복제 없이 수식으로 작성한 Python 예시다. 무한 완료시간 표기는 관측 종료 상태의 표현이다. 전제: release≤due, 비음수 due/weights, 취소 없음. 실제 코드에서는 상태 스냅샷을 독립적으로 파싱해야 한다.

~~~python
def ledger(orders, H):
    old = acc = terminal_open = 0
    n_due = n_ontime = n_open = n_open_late = q_open_late = 0
    for a, d, C, q, rate in orders:
        if a > H:
            continue
        assert 0 <= a <= d and q >= 0 and rate >= 0
        closed = C is not None and C <= H
        if C is not None:
            assert C >= a
        t = C if closed else H
        w = q * rate
        age = max(0, t-d)
        if closed:
            old += w*age
        else:
            n_open += 1
            terminal_open += w*age
            if d < H:
                n_open_late += 1
                q_open_late += q
        acc += w*age
        if 0 <= d <= H:
            n_due += 1
            n_ontime += int(closed and C <= d)
    assert abs(acc-old-terminal_open) < 1e-9
    return dict(old=old, acc=acc, A_H=terminal_open,
                n_open=n_open, n_open_late=n_open_late,
                q_open_late=q_open_late, n_due=n_due,
                n_ontime=n_ontime,
                otif=n_ontime/n_due if n_due else None)

assert ledger([(0,4,9,2,3)],10)["acc"] == 30
assert ledger([(0,4,None,2,3)],10)["old"] == 0
assert ledger([(0,4,None,2,3)],10)["acc"] == 36
assert ledger([(0,4,10,2,3)],10)["acc"] == 36
~~~

정수 비용이면 허용오차 없이 정확한 정수 비교를 권장. 이 코드 자체의 실제 실행 결과는 이번 조사에서 확인하지 않았으므로 제공한 assert는 실행할 acceptance criterion이지 실행 통과 주장 아님. 추가 fixture: d>H, d=H, release=H, C=H, zero weight, 수량 상이, 동일 ID의 재발행, 시작 전 WIP, 부분 완료, 취소, 작업이 진행되지 않는 교착, tick duration 변환. 특히 due=H에 아직 open은 정시 실패로 분모에 포함될 수 있지만 지각 경과량은 0이다. 두 개념을 혼동하지 않는다.

### 9.3 공개 자산을 결합한 단계별 검증

| 레벨 | 시험 입력과 기대값 | 합격 조건 |
|---|---|---|
| U0 | 위 1~2작지 인공 fixture | 독립 수식과 event accrual과 terminal snapshot 정확히 일치 |
| U1 | OR-Library 375개 원본, 순서를 고정해 전부 완료한 정답 및 cutoff 변형 | full 목적과 H≥max C의 legacy/accrued 일치; cutoff 누락 항등식 |
| U2 | SimPy event scheduler, TU/e online 생성기 패턴 | H−1,H,H+1 처리 경계 문서화; 모든 release ID와 종료 상태의 보존 |
| U3 | OR-Tools dropped visits 예제, EURO–NeurIPS must-go | 누락된 필수 작업을 성공/저비용 정책으로 채점하지 않음; 합법 reject는 비용·분모에 남김 |
| U4 | OR-Gym/Stockpyl 수요 배열, period별 상태 | 같은 입력에 누적 미충족 비용과 독립 계산 일치; lost sales/backlog 혼동 없음 |
| U5 | SUMO 종료 출력, BPI/OCEL cutoff 변형 | 완료/미완료 원시 로그 구분; censor flag 및 미관측 future close 보존 |
| U6 | TAKT 내부 15쌍 및 신규 holdout | 동일 외생 작지 및 시드, 새/옛 원장 양쪽의 차이 계산, 실제 장부 경계 현상 확인 |

U1~U5의 정확한 출처는 앞 절 자산별 URL. U6의 내부 로그가 아직 확보되지 않아 결과는 not found. 자산을 실제로 내려받아 실행하고 라이선스·버전·해시를 확인하는 작업은 별도 실행 단계이며 이 조사에서 수행하지 않았다.

## 10. 15개 짝 실험 감사 및 과거 원장 호환성

### 10.1 먼저 장부 변경이 아니라 계측 변경

원시 로그/종료 snapshot의 최소 컬럼(제안):

| 파일/레코드 | 필드 | 감사 의미 |
|---|---|---|
| run manifest | board_id, seed, arm, engine_commit, scenario_hash, release_stream_hash, H_tick, tick_seconds, ledger_version | 재현 조건 |
| order demand | stable_order_id, plant, release_tick, due_tick, quantity, rate, offered/accepted | 정책이 평가대상을 바꾸는지 |
| order state | order_id, close_tick nullable, close_event_id, cancelled/rejected reason, residual quantity, status_at_H | 완료와 미완료 및 폐기 분리 |
| cost components | line_idle, tardiness_legacy, overdue_accrued, open_overdue_liability, truck cost, inventory | 항목별 비용 교차 검산 |
| continuation manifest | snapshot_hash, continuation_policy, drain_cap, new_release_rule, estimator_version | 미래비용 실험 재현 |

외생 seed가 같더라도 정책마다 PRNG를 호출하는 순서가 변하면 동일 release stream이 아닐 수 있으므로 demand·service·travel 등 독립 stream 또는 ID 기반 keyed randomness를 고정하고 release hash를 검사한다. 이는 우리 짝 비교에 필요한 추가 통제 설계로 제안한다. 외부 참고: OR-Gym user_D 입력 https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ; jasima seed/반복 설정 https://jasima-simulator.github.io/documentation/runningExperiments.html ; EURO–NeurIPS hindsight problem https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py

### 10.2 완전한 주문 전이 분해

각 시드 s에서 동일 offered order의 상태를 아래 행렬로 구성한다. 기존 보고서의 A/B/C 분해를 보완하여 역방향 전이도 빠뜨리지 않는다.

| 기존 \ 새 | 정시 완료 | 지각 완료 | open at H |
|---|---|---|---|
| 정시 완료 | 유지 | 정시 악화 | 미완료 악화 |
| 지각 완료 | 정시 개선 | 지각량 변화 | 완료 손실 |
| open at H | 정시 개선 가능 | legacy 비용 새로 인식 | open age/수량 비교 |

여기에 reject/cancelled/미발행 상태가 발생하면 별도 행·열을 추가한다. 납기≤H인 동일 ID로 OTIF를 계산한다. d>H에 open인 주문은 이번 OTIF 모집단에는 없지만 비용과 workload의 별도 집계에서는 유지한다.

$$
OTIF_H=\frac{\sum_{i:0\le d_i\le H}\mathbf1(C_i\le d_i)}{\#\{i:0\le d_i\le H\}}.
$$

분모가 0이면 0%나 100%가 아니라 NA. 미래 release가 due 이전에 발생한다는 정상 계약, 초기 상태 cohort의 명시를 전제로 한다. 이 정시율은 사용자가 정의한 주문 수 비율이다; 실제 납품 수량의 in-full 검증까지 갖춘 일반 산업 OTIF라는 별도 주장은 하지 않는다.

각 s에 대해

$$
\Delta L_{1,s}=\Delta L_{0,s}+(A_{H,s}^{new}-A_{H,s}^{base}).
$$

만약 새 정책의 legacy 지각이 커진 seed에서 A_H가 충분히 감소하면 수정 원장에서는 비용 증가가 감소하거나 역전될 수 있다. 반대로 동일 주문의 완료 지연·수량·도크 대기가 큰 증가를 일으키면 문제의 전부가 경계효과는 아닐 것이다. 원시 주문별 로그로 전이 셀마다 비용 기여를 계산해야 한다. 실제 15쌍의 A_H와 변경 후 효과·신뢰구간: **not found**. 사용자 설명으로부터 해당 값을 추정하지 않는다.

15쌍의 paired difference D_s에 대해 독립 시드 짝을 가정한 평균 및 t interval의 일반 산식은

$$
\bar D=\frac1{15}\sum_{s=1}^{15}D_s,\quad
s_D^2=\frac1{14}\sum_s(D_s-\bar D)^2,\quad
CI=\bar D\pm t_{1-\alpha/2,14}\frac{s_D}{\sqrt{15}}.
$$

이는 제안하는 계산식이며 본 조사에서 새 신뢰구간을 실제 산출한 것은 아니다. 시드가 독립이고 차이의 평균에 대한 t 추론이 적합한지 점검할 것. 상대 비용차이(짝별 비율 평균인지 총평균의 비율인지)와 %p 차이를 사전 정의대로 유지하고, 필요하면 paired seed-level bootstrap과 원자료 15쌍을 함께 공개한다. 상관은 원인을 판정하는 검정이 아니며 여러 KPI를 보고 사후로 가장 유리한 지표를 선택하지 않는다.

### 10.3 과거 비교를 유지하는 장부 버전

제안하는 원장 버전명(사용자가 확정한 이름은 아님):

- ledger_v1_legacy_close: 기존 그대로, historical comparison.
- ledger_v2_accrued_H: legacy + A_H, 동일 8.6일에서 실제 발생한 지각 보정.
- ledger_v3_continuation: v2 + 추가 미래 Φ 또는 별도 drain full cost.
- cohort_v1 및 censored_report_v1: 경제 목적과 분리된 관측 지표.

우선 두 정책을 한 번씩 실행하며 v1/v2를 병렬 계측한다. 동일 event stream이라면 line-stoppage·truck·inventory 항목을 그대로 보존하고

$$
TC_2=TC_1+A_H,\quad
\Delta TC_2=\Delta TC_1+\Delta A_H
$$

로 비교한다. 이 등식은 다른 비용이 같다는 조건 아래에만 적용한다. 기존 event log와 종료 snapshot에 order ID, due, q, rate가 모두 있다면 과거 결과를 소급하여 v2 산출 가능. 완료 합계만 남은 과거 run의 A_H를 복원하는 것은 not found/식별 불가. 기존 benchmark의 판정 계약을 소급 수정하거나 이미 선별된 15쌍에서 새 기준이 좋게 보인다는 이유만으로 배차 규칙을 채택하지 않는다. 원장 버전 변경을 명시하고 독립 holdout seed로 새 판정 계약을 적용한다.

정지비는 이미 tick별 발생 비용이므로 이번 v2에서는 계측만 보존한다. 지각과 라인 정지가 동일 경제적 손실을 중복 표현하는지는 별도 원가 계약 문제다. 공개 실제 자동차 회계 원장에 두 계수가 독립적으로 확인된 사례는 not found. 수정안 2·3에서 연장된 지각만 더할지 연장된 운송/정지/재고도 더할지는 경제적 비교 질문을 먼저 구분한다.

## 11. 획득·라이선스·결함 요약 및 우선순위

| 우선 | 공개 자산 | 획득 | 확인한 권리/규모 | 확인된 결함 또는 제한 |
|---|---|---|---|---|
| P0 | OR-Library weighted tardiness | 원본 txt/정답 다운로드 | 375개; 데이터 SPDX not found | best-known과 optimal 구별, 정적 단일기계 |
| P0 | SimPy | pip | MIT; 도구 | until=H는 H 사건 처리 안 함(문서화된 동작) |
| P0 | PyJobShop | pip | MIT; 도구 | 모든 task의 필수성·정수 목적 단위 확인 필요 |
| P0 | OR-Tools | pip·예제 | Apache-2.0; 작은 공식 예제 | 낮은 벌금에서 추가 미서비스 가능(설계) |
| P1 | EURO–NeurIPS | clone·install.sh | MIT 코드, CC BY-NC 4.0 데이터; 200~1,000 고객 | hidden test 전체 미확보, 상업 이용 제한 |
| P1 | TU/e Job Shop | clone·notebooks | MIT 코드; 6계열, 총 건수 not found | 무한 도착 생성·시간 epsilon 관측, 종료 별도 검증 |
| P1 | jasima | Maven·clone | Apache-2.0, 예제 10기계 | 해당 통계 collector 소스 경로 열람 실패 |
| P1 | OR-Gym | clone·격리 환경 | MIT; 기본 30기간·4 stage | legacy Gym API, 별도 future terminal valuation not found |
| P1 | Stockpyl | pip | MIT; 1,000기간 예제 | backlog 비용과 주문 납기비용의 의미 차이 |
| P1 | SUMO / lifelines | 공식 저장소·pip | 이번 조사에서 라이선스 세부 원문 not found | 미완료 출력 설정 필요, KM 추정 가정 |
| P2 | DeepBeerInventory-RL | clone·data.zip | BSD-3-Clause 코드; 데이터 크기 not found | 의존성 호환성, 실제 궤적 미실행 |
| P2 | DVRPSR / Akkerman RL | clone·C++·submodule | 전자 license ID not found, 후자 MIT | CPLEX 의존 및 대규모 runtime; 후자 보상 코드 미검증 |
| P2 | DARP 패키지 | clone·Git LFS | dynamic-ips MIT; 1,718-cell grid | 데이터 권리, 실제 미서비스 벌금 코드 not found |
| P2 | DT-DISPO | Zenodo CSV | 2.5MB, 31,352 records; dataset license ID not found | 429/403 재열람 제한, 기간 표기 불일치 추가 확인 필요 |
| P2 | BPI 2019 / OCEL | 4TU/Zenodo | BPI 150만+ 이벤트; 개별 라이선스 not found | 구매/합성 물류이지 자동차 실측이 아님; 검열·마감 상태 의미 확인 필요 |

표의 각 행은 앞 절의 원문 URL 및 세부 근거를 참조한다. 알려진 결함이 not found인 경우 그것은 무결함 판정이 아니다. 실제 복제 시 저장할 manifest: origin_url, license_url, code_commit/tag, data_version, sha256, download_date, dependency_lock, command, seed_list, horizon, end_event_rule, objective_version, expected_result, observed_result, failure_reason. 다운로드나 라이선스 확인을 하지 않은 데이터는 배포 패키지에 넣지 않고 URL만 기록한다.

## 12. 확립된 사실, 통상적 방식, 미확인 주장

**확립(수학/직접 코드):** 우리 현 장부의 경계 불연속성과 L_1−L_0=A_H는 명시된 선형 계약으로부터 도출된다. OR-Library는 전체 작업 가중 지각을 목적함수로 사용하고, SimPy는 숫자 종료시각의 사건 포함 여부를 명시하며, OR-Gym은 매 기간 U를 비용에 반영한다. EURO–NeurIPS의 마지막 must-go 및 SUMO의 unfinished 출력은 공식 규칙이다. 근거: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; https://simpy.readthedocs.io/en/stable/topical_guides/environments.html ; https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://sumo.dlr.de/docs/Simulation/Output/index.html

**사례 기반 통상 방식이지 보편 의무는 아님:** warm-up 후 고정 cohort를 끝까지 추적하거나 신규 유입을 막고 drain하는 방법, 선택적 서비스의 reject penalty를 두는 방법. 이는 job-shop 예제·Simio·OR-Tools에서 직접 참고할 수 있지만 모든 시스템이 drain해야 한다는 결론은 아니다. 근거: https://homepages.ecs.vuw.ac.nz/~yimei/papers/acalci2017-john.pdf ; https://textbook.simio.com/Workbook6/working-with-flow-and-capacity-the-dmv.html ; https://developers.google.com/optimization/routing/penalties

**미확인/결정 필요:** 실제 15쌍 seed에서 경계 누락의 기여, 영구 미완료/취소의 계약상 비용, continuation estimator와 최적 penalty, 자동차 공장별 공개 원시 로그, 실제 RL reward gaming 사례의 재현 궤적, 일부 자산 라이선스·전체 인스턴스 수·알려진 버그. 전부 not found 또는 미실행. 수학 결함은 확정적이나 빈 복귀 제거 정책의 경제적 우열은 아직 판정하지 않는다.

## 13. 이 시각이 우리 경우에 바꾸는 것

| 우리 경우에 대한 권고 | 이를 지지하는 공개 근거 URL |
|---|---|
| 기본 원장 v2는 매 tick accrued 또는 수학적으로 동일한 H snapshot 보정으로 하고, 375개 가중 지각 인스턴스와 경계 fixture로 먼저 검산한다 | https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; https://pyjobshop.org/latest/api/pyjobshop.html ; https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| 종료 tick의 사건 처리, 도착 중단, cohort 완료를 서로 다른 검증 이벤트로 만든다 | https://simpy.readthedocs.io/en/stable/topical_guides/environments.html ; https://textbook.simio.com/Workbook6/working-with-flow-and-capacity-the-dmv.html ; https://raw.githubusercontent.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances/main/scheduling_environment/simulationEnv.py |
| 독립 채점기는 필수 수요 누락·중복·비정상 취소를 검사하고 허용된 거절만 명시적 벌금/분모에 남긴다 | https://ortec.github.io/euro-neurips-vrp-2022/ ; https://developers.google.com/optimization/routing/penalties ; https://github.com/amflorio/dvrp-stochastic-requests |
| 별도 terminal 추정은 continuation rollout에 대해 검증하고 기존 accrued와 이중계상하지 않는다 | https://github.com/amflorio/dvrp-stochastic-requests ; https://proceedings.mlr.press/v80/pardo18a.html ; https://pyjobshop.org/stable/examples/objectives.html |
| 종료 미완료 주문 snapshot을 의무화하고 OTIF와 검열 통계를 분리한다 | https://sumo.dlr.de/docs/Simulation/Output/index.html ; https://lifelines.readthedocs.io/en/latest/fitters/univariate/KaplanMeierFitter.html ; https://lifelines.readthedocs.io/en/stable/lifelines.utils.html |
| 실제 운송 현실성 검증은 독일 화물 데이터와 거래 이벤트를 활용하되 자동차 작지 원가 검증으로 승격하지 않는다 | https://zenodo.org/records/19052657 ; https://doi.org/10.1016/j.dib.2026.113019 ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; https://zenodo.org/records/18373888 |
| 15개 짝의 원래 장부를 보존하고 새 장부는 동일 release stream과 snapshot에서 병렬 산출하며 독립 holdout을 사용한다 | https://jasima-simulator.github.io/documentation/runningExperiments.html ; https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py ; 새/옛 장부 항등식은 본 보고서 8.1, 10절의 자체 수학적 도출 |
