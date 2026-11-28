---
id: Q02-webgpt-data
question_id: Q02
domain: logistics
source: webgpt-data
title: 판 전체를 다시 돌리지 않고 확인하기 — 체크포인트 · 분기 · 갈라지는 지점 찾기
origin: 가상 A박스 확인 경로(O3 · O3a) — 이미 있는 상태 저장/복원 · 결정 차이 갈래 틀을 물류 레버에 어디까지 쓸 수 있나
---
# Q02 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 물류 DES의 정책 변경 평가: 공개 재현 자산 조사

조사일: 2026-11-29 (KST)

## 0. 범위와 판정 요약

본 보고서는 같은 질문에 대한 기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q02/webgpt.md)를 GitHub에서 먼저 읽고 작성한 별도 시각의 보충 보고서다. 일반 이론 및 이미 수록된 논문의 성능 표를 되풀이하지 않고, **실제로 확보 가능한 코드, 인스턴스, 공개 관측 로그, 재현 패키지, 경쟁 대회 및 그 검증 한계**에 집중한다. 기존 논문은 공개 구현과 연결되는 경우 또는 직접 비교에 필요한 경우에만 인용한다. Deep Research는 사용하지 않았다.

프로젝트의 전제는 30초 틱, 유한 지평 약 8.6일(Leipzig 기준 24,780틱), 공장별 재료 동시 충족 조건, 트럭·도크 공유 자원, 운전자 규칙, 기준판과 같은 시드를 쓴 정책 비교다. 기존 체크포인트 복원, copy-on-write(COW) 분기 및 decision-diff를 유지한다. 비용 장부 및 정시율의 정의는 질문 및 프로젝트 자료를 따른다. 특히 미종료 작지의 지각 비용이 0으로 남는 현재 장부와 장부 개선 실험을 혼합하지 않는다.

**가장 중요한 신규 발견**: Hanai의 exact-differential simulation 저자 공개 구현인 ScaleSim이 있으며, MIT 라이선스로 PHOLD, 교통 모형, 상태 변경·이벤트 추가·삭제의 작은 예제 및 차분 실행 모드를 제공한다. 따라서 새 엔진을 처음부터 구현하기 전에 작은 공개 예제로 결과 동일성 및 전파율을 실험할 수 있다. 다만 테스트 코드 자체에 실패하는 자리표시자와 비어 있는 통합 테스트가 있어, 공개 저장소의 존재만으로 논문의 성능 및 정확성이 현재 환경에서 재현됐다고 볼 수 없다. 소스: https://github.com/masatoshihanai/ScaleSim ; https://doi.org/10.1145/3301499

결론적으로 공개 자산을 세 종류로 분리한다.

| 등급 | 재현 자산의 성격 | 우리에게 주는 증거 | 주면 안 되는 증거 |
|---|---|---|---|
| E | 정확한 차분 실행, 복원, 롤백의 구현과 작은 인스턴스 | 동일 입력에 대한 전체 재실행과 결과 대조 | 실측 없이 TAKT의 속도 향상 보장 |
| S | 민감도·메타모델·OPE·희귀사건 추정 구현 | 기대값, 기울기, 후보 순위의 통계적 검증 | 동일 시드의 개별 반사실 경로 및 법규 준수 보장 |
| W | 물류·공장·교통의 공개 워크로드 | 전파, 공유 자원, 불확실성, 경계 사례의 스트레스 시험 | BMW/Škoda/Toyota/Hyundai의 실제 내부 물류 데이터라는 주장 |

이 표의 구분과 아래 검증 절차는 프로젝트 적용을 위한 제안이다. 문헌 근거는 각 절에 명시한다. 데이터 크기는 원 출처가 밝힌 행·인스턴스·이벤트 수 또는 확인한 파일 규모로 표시한다. 소프트웨어 라이선스와 데이터 라이선스는 별개다. 공개 접근과 재배포·상용 사용 허가도 별개다. 확인하지 못한 수치·원시 입력·라이선스·실험 패키지는 "not found"로 표기한다. 웹 및 저장소 파일을 확인했으나 프로그램 설치·컴파일·실행, 전체 바이너리 데이터 다운로드 및 성능 재측정은 수행하지 않았다.

## 1. 공개 자산 A: 시뮬레이션 복제·차분 실행

### A1. ScaleSim — 최우선 도입 검토 대상

**표준 문헌.** Masatoshi Hanai, Toyotaro Suzumura, Elvis S. Liu, Georgios Theodoropoulos, Kalyan S. Perumalla (2019), “Exact-Differential Simulation: Differential Processing of Large-Scale Discrete Event Simulations,” ACM Transactions on Modeling and Computer Simulation, 29(3), Article 18. https://doi.org/10.1145/3301499 ; 저자 기관 페이지 https://research.ibm.com/publications/exact-differential-simulation-differential-processing-of-large-scale-discrete-event-simulations . 선행 교통 응용: Hanai, Suzumura, Theodoropoulos, Perumalla (2015), “Exact-Differential Large-Scale Traffic Simulation,” ACM SIGSIM-PADS. https://research.ibm.com/publications/exact-differential-large-scale-traffic-simulation

| 항목 | 확인 결과 |
|---|---|
| 코드 | https://github.com/masatoshihanai/ScaleSim |
| 고정 버전 | master에서 확인한 커밋 614869fe9ff2092e6c1f219cbcf44391118517d5 (2019-05-02 UTC). https://github.com/masatoshihanai/ScaleSim/commit/614869fe9ff2092e6c1f219cbcf44391118517d5 |
| 라이선스 | MIT. https://github.com/masatoshihanai/ScaleSim/blob/614869fe9ff2092e6c1f219cbcf44391118517d5/LICENSE |
| 확보 방법 | git clone 후 해당 커밋 checkout, CMake 빌드, MPI 실행. README의 검증 환경에 OpenMPI 1.8.8/1.10.0, Boost 1.57/1.58, LevelDB 1.18, Snappy 1.1.3 등이 기재되어 있어 별도 구버전 재현 환경을 만드는 편이 안전하다. https://github.com/masatoshihanai/ScaleSim/blob/614869fe9ff2092e6c1f219cbcf44391118517d5/README.md |
| 규모 | GitHub recursive tree 88개 엔트리(디렉터리 포함, 파일 수 아님). 작은 ring 입력은 10개 교차점, 10개 단방향 도로, 3개 기준 통행, 추가 통행 1개. https://github.com/masatoshihanai/ScaleSim/tree/614869fe9ff2092e6c1f219cbcf44391118517d5/traffic/ring |
| 대규모 데이터 | 2019 논문의 도쿄 실험 원래 그래프, 통행 목록, 원시 실행 로그 전체를 재현하는 패키지: not found. 공개 tree의 작은 입력과 동일시하지 않는다. https://github.com/masatoshihanai/ScaleSim/tree/614869fe9ff2092e6c1f219cbcf44391118517d5/traffic |
| 논문 성능 | 2015년 교통 응용에서 평균 7.26배, 최악 사례 2.26배 속도 향상 보고. 2019년에는 재처리량과 통신 조건에 따라 큰 향상부터 무향상·감속까지 관측(기존 Q02 일반 조사 참조). 본 보고서에서 재측정한 속도: not found. https://research.ibm.com/publications/exact-differential-large-scale-traffic-simulation ; https://doi.org/10.1145/3301499 |

**데이터 구조를 실제 파일에서 확인한 결과.**

| 경로 | 크기·내용 | 활용 |
|---|---|---|
| traffic/ring/rd.sim.csv | 170 B, 도로 10개, 각 길이 100 m, 제한속도 10 km/h, 1차로 | 고정 네트워크에서 국소 상태 변경 |
| traffic/ring/trip.csv | 106 B, 차량 ID 0,1,2, 출발 1,10,12초 | 기준 이벤트 입력 |
| traffic/ring/add_ev.csv | 33 B, ID 9990, 출발 20초 | 추가 이벤트 차분 검증 |
| traffic/ring/graph | 49 B, 10 정점, 10 간선 | LP 분할 구성 |
| traffic/ring/part/ | 2·4·5·9·10 분할 파일 | 분할과 통신 영향 |
| traffic/grid/rd.csv | 206 B | 작은 다른 토폴로지 |

원본: https://github.com/masatoshihanai/ScaleSim/tree/614869fe9ff2092e6c1f219cbcf44391118517d5/traffic/ring ; https://github.com/masatoshihanai/ScaleSim/tree/614869fe9ff2092e6c1f219cbcf44391118517d5/traffic/grid . 크기는 조회한 GitHub 파일 바이트 수다.

입력 포맷 문서 https://github.com/masatoshihanai/ScaleSim/blob/614869fe9ff2092e6c1f219cbcf44391118517d5/traffic/README.md 에 따르면 교차점이 LP(logical process)이고 도로 속도·길이·차로수, 차량 ID·출발 시각·경로를 입력한다. what-if는 SC(상태 변경), AE(이벤트 추가), DE(이벤트 삭제) 세 유형이다. 출력 RE는 이벤트 ID, 출발 LP, 전송 시각, 목적 LP, 수신 시각을 기록한다. 차량 ID 중복 시 결과 위반이 생긴다고 명시하며, 그래프 분할 인덱스의 1부터 시작하는 표현도 주의 사항이다.

**재현 절차 초안(실행하지 않았음).** 저자 README의 빌드 및 diff_init/diff_repeat 사용법을 바탕으로 고정 커밋에서 확인한다. 아래 명령은 재현 시작점이지 이 환경에서 성공 확인한 로그가 아니다.

    git clone https://github.com/masatoshihanai/ScaleSim
    cd ScaleSim
    git checkout 614869fe9ff2092e6c1f219cbcf44391118517d5
    mkdir build
    cd build
    cmake ..
    make
    cd ..
    mpirun -np 4 ./build/TrafficSim --sim_id=999 --store_dir=./tmp --diff_init ./traffic/ring/part/graph.part.4 ./traffic/ring/rd.sim.csv ./traffic/ring/trip.csv
    mpirun -np 4 ./build/TrafficSim --sim_id=999 --store_dir=./tmp --diff_repeat ./traffic/ring/part/graph.part.4 ./traffic/ring/rd.sim.csv ./traffic/ring/trip.csv ./traffic/ring/add_ev.csv

출처: https://github.com/masatoshihanai/ScaleSim/blob/614869fe9ff2092e6c1f219cbcf44391118517d5/README.md ; 실행 인자와 빌드 결과물은 해당 버전에서 재확인한다. 별도 cold 실행에는 AE 레코드를 TP 입력으로 변환해 동일 차량 ID, 경로, 시각을 보존하여 추가한다. SC/DE도 별도 시나리오로 시험하고, cold 실행과 차분 실행의 정규화한 전체 이벤트 결과 및 최종 상태를 대조한다. 이것은 우리 검증 절차 제안이며 저자 측의 공개 CI 실행 결과가 아니다.

**실제 코드에서 발견한 재현 장애.** 다음은 추측이 아니라 고정 버전 소스 검사 결과다.

- PHOLD의 ordering_check와 init_what_if 테스트에 무조건 실패하는 EXPECT_TRUE(false)가 들어 있다. 따라서 전체 테스트 green이라는 전제를 두지 않는다. https://github.com/masatoshihanai/ScaleSim/blob/614869fe9ff2092e6c1f219cbcf44391118517d5/test/large/phold/phold_test.cc
- 교통 ring_trip 통합 테스트 본문이 TODO 주석 처리되어 있다. 빈 테스트가 통과해도 전체 차분 정확성 검증으로 인정하지 않는다. https://github.com/masatoshihanai/ScaleSim/blob/614869fe9ff2092e6c1f219cbcf44391118517d5/test/large/trafficsim/trafficsim_app_test.cc
- PHOLD의 테스트는 이벤트 ID와 hop 수에 의해 난수 latency table 및 remote communication table 인덱스를 정하는 동작을 확인한다. 이는 호출 순서에만 의존하지 않는 키 기반 난수 대응의 참고 예이지만, 그 자체가 독립 난수 또는 모든 정책 분기의 적절한 coupling을 보장한다는 뜻은 아니다. https://github.com/masatoshihanai/ScaleSim/blob/614869fe9ff2092e6c1f219cbcf44391118517d5/test/large/phold/phold_test.cc

**정확성 조건(논문에 근거한 프로젝트 적용식).** 이벤트 함수가 모든 미래 관련 입력을 받고 결정적으로 실행되는 경우에 한하여,

$$
I_e^b=(s_e^b,m_e^b,t_e^b,o_e^b,u_e^b,\theta_e^b),\qquad
I_e^v=(s_e^v,m_e^v,t_e^v,o_e^v,u_e^v,\theta_e^v)
$$

$$
I_e^b=I_e^v \Longrightarrow F(I_e^b)=F(I_e^v).
$$

여기서 b는 기준판, v는 변경판, s는 읽은 모든 상태 및 자원 버전, m은 입력 메시지·이벤트 내용, t는 시각, o는 동시 이벤트의 순서 결정 키, u는 난수, θ는 읽은 파라미터다. F는 상태 갱신·발송 메시지·비용 증분 전체를 생성한다. 입력 동등성을 확인할 수 없으면 재처리한다. 해시 동등성만으로 수학적 동등성이라고 단정하지 않고 실제 값 비교와 충돌 처리 규약을 둔다. 숨은 전역 변수, 비결정적 정렬, 외부 I/O, 누락된 읽기 의존성, 새 이벤트·취소 이벤트를 무시하는 최적화는 검증에서 실패 처리한다. 근거: https://doi.org/10.1145/3301499

우리의 적용은 원본 C++/MPI 엔진으로의 대체가 아니라, **작은 원본 예제 → 참조 oracle 작성 → 현재 TypeScript 엔진에 같은 의미의 차분 처리 시험** 순으로 한다. 현재 엔진에서 트럭·운전자·도크·공장라인·작지·(공장, 품목) 재고를 LP에 대응시킬 수 있지만 다수 재고를 동시에 읽는 배치 시작과 전체 차량 후보 비교는 단순 단일 LP 모델이 아니다. 교통 예제에는 이 결합이 없으므로 다음 단계에 직접 만든 합성 인스턴스가 필수다. 데이터 원천: https://github.com/masatoshihanai/ScaleSim/tree/614869fe9ff2092e6c1f219cbcf44391118517d5/traffic

### A2. Georgia Tech Time Warp / simulation cloning / updateable simulation: 역사적 재현 한계

| 연구·자산 | 얻는 법 및 라이선스·크기 | 정확성·성능 및 부족한 증거 |
|---|---|---|
| Maria Hybinette, Richard M. Fujimoto (2001), ACM TOMACS 11(4), “Cloning Parallel Simulations” | Georgia Tech 프로젝트 페이지 https://sites.cc.gatech.edu/computing/pads/tech-interactive-cloning.html ; 논문 https://doi.org/10.1145/508366.508370 ; 클론 소스 및 DPAT 전체 입력 패키지·라이선스·크기: not found | 원래 가상 LP 공유 조건에서 정확한 분기; 원 보고의 특정 DPAT 비교 2.44배 및 PHOLD 비교 4.51배(기존 Q02 참조). 기준판→변경판 차분 결과 전체를 내려받아 재검산하는 파일: not found |
| S. L. Ferenci, R. M. Fujimoto, M. H. Ammar, K. S. Perumalla, G. F. Riley (2002), PADS, “Updateable Simulation of Communication Networks” | https://doi.org/10.1109/PADS.2002.1004206 ; ATM 원시 네트워크·이벤트 로그 및 구현 배포, 재사용 라이선스, 패키지 크기: not found | 응용별 재사용 판정이 완전해야 정확하다. 일부 실험 6–11배 수준, 기준 기록 비용도 발생(일반 보고서의 사례). 현재 배차 판에 적용한 수치: not found |
| S. Das, R. Fujimoto, K. Panesar, D. Allison, M. Hybinette (1994), Winter Simulation Conference, Georgia Tech Time Warp | https://sites.cc.gatech.edu/computing/pads/tech-parallel-gtw.html ; 역사적 코드 안내. 사이트의 무료 내부 R&D 이용 조건은 상용 이용 허가와 동일하지 않다. 현대 빌드 패키지 크기: not found | Time Warp 롤백 계열 역사적 기반. 오늘 공개 버전에서 cloning 논문을 그대로 재현한 결과 및 우리 판에 대한 speed-up: not found |

확립된 것은 논문 알고리즘 및 해당 실험이지, 모든 재현 자산의 영구 접근성과 재사용 허가가 아니다. Georgia Tech의 역사적 배포 안내를 MIT/Apache와 같은 허가로 분류하지 않는다. ScaleSim처럼 내려받을 수 있는 코드와 작은 데이터가 모두 있는 경우를 우선한다.

### A3. Staged Network Simulator(SNS): 전체 경로 재사용이 아니라 순수 계산의 재사용

K. Walsh, E. G. Sirer (2004), “Staged Simulation for Improving Scale and Performance of Wireless Network Simulations,” ACM TOMACS 14(2), pp.170–195. https://doi.org/10.1145/985793.985797 ; 연구자 사이트 https://www.cs.cornell.edu/people/egs/sns/

연구자 사이트의 공개 결과는 ns-2 대비 1,500 노드 사례 약 50배, 그중 staging 기법에 의한 약 30배를 구분하며 10,000 노드 사례도 보고한다. 이 수치는 무선 네트워크의 특정 실험이지, 정책 변경으로 인한 경로 차분 속도가 아니다. 확보 경로는 위 사이트와 배포 등록 페이지 https://www.cs.cornell.edu/people/egs/sns/snsregister.html 이나, 후자의 실제 배포 파일·정확한 라이선스·크기·현대 환경 재현: not found. 이는 접근 가능성을 확인하지 못한 것으로, 코드가 세상에 존재하지 않는다는 주장은 아니다.

우리에게 적용할 부분은 상태를 건드리지 않는 거리 계산, 정적 도로 제약, BOM 조회, 동일 입력의 경로 후보 계산 같은 순수 보조 계산의 캐시다. 시간 의존 혼잡, 도크 상태, 재고, 트럭 규칙 등의 변수가 누락되면 재사용 결과는 정확하지 않다. 기존 decision-diff가 모든 틱의 정책을 다시 평가한다면, 캐시 가능한 순수 계산을 먼저 분리해 검출 비용을 줄일 후보가 된다. 근거: https://doi.org/10.1145/985793.985797

### A4. Adapton: 의존성 무효화 알고리즘을 위한 참고 코드

M. A. Hammer, Y. P. Khoo, M. Hicks, J. S. Foster (2014), “Adapton: Composable, Demand-Driven Incremental Computation,” ACM PLDI; M. A. Hammer, J. Dunfield, K. Headley, N. Labich, J. S. Foster, M. Hicks, D. Van Horn (2015), “Incremental Computation with Names,” ACM OOPSLA. 논문 및 구현 연결: https://github.com/Adapton/adapton.rust/blob/master/README-Cruft.md

- 확보: https://github.com/Adapton/adapton.rust ; Rust 구현, tests/benches 참고.
- 라이선스: MPL-2.0(파일 단위의 의무에 유의). 위 저장소의 라이선스 파일을 고정 버전에서 확인한다.
- 크기: 설치 전체 크기 및 DES 입력 인스턴스 규모 not found.
- 코드의 참조 가치: 가변 입력, 이름 있는 계산 노드, 요구 기반 의존 그래프, 변경 시 무효화 및 재계산. 우리의 재고 읽기 버전과 의존 그래프 프로토타입에 이용할 수 있다.
- 정확성: incremental computation 프레임워크의 동등성은 지원하는 계산 의미 및 완전한 의존성 기록을 전제한다. DES 이벤트 큐, 동시 이벤트, 난수, 비용 부작용의 정확성을 이 라이브러리가 자동 보장하지 않는다.
- 알려진 위험: 저장소가 archived 상태로 표시되고, TAKT TypeScript 런타임에 그대로 결합할 수 있는 DES 구현·배포 성능은 not found. 실제 자동차 물류 부분 재시뮬레이션 속도: not found.

## 2. 공개 자산 B: Time Warp, 증분 저장, 복원 검증

### B1. ROSS와 ROSS-Models

Time Warp의 표준 문헌 David R. Jefferson (1985), “Virtual Time,” ACM TOPLAS 7(3), 404–425. https://doi.org/10.1145/3916.3988 . 공개 코드인 ROSS는 LP 기반 시뮬레이션에 순방향/역방향 이벤트 처리를 적용하는 별도 재현 대상이다. 출처: https://github.com/ROSS-org/ROSS ; https://ross-org.github.io/ROSS-docs/docs/html/

| 항목 | 내용 |
|---|---|
| 얻는 방법 | https://github.com/ROSS-org/ROSS 의 빌드 문서, https://github.com/ROSS-org/ROSS-Models 의 모델을 각각 clone하고 호환 버전 고정 |
| 라이선스 | ROSS BSD-3-Clause. ROSS-Models의 모든 모델 및 데이터에 동일 조건이 적용되는지: not found(개별 확인 필요) |
| 규모 | PHOLD처럼 설정으로 LP·이벤트 수를 생성하는 프로그램. 고정 원시 데이터셋이 아니므로 단일 크기 not found. 문서의 대규모 LP 사례를 작은 TAKT의 측정값으로 바꾸지 않는다. |
| 재현 실험 | LP 수, local/remote 확률, payload 크기, 동일 timestamp 이벤트, rollback 빈도를 변경. 순차 결과와 낙관적 병렬 결과의 동등성 확인 |
| 한계 | 역방향 함수가 모든 상태 변경과 필요한 난수 위치를 올바르게 되돌려야 한다. 모델 저장소는 archived 상태이며 현재 ROSS와 예전 모델의 빌드 호환성이 자동 보장되지 않는다. |
| speed-up | PHOLD 및 대규모 병렬 엔진의 성능은 연구별로 다르다. 같은 하드웨어·같은 모델에서 COW 체크포인트 대비 TAKT의 차분 실행 speed-up: not found. |

출처: https://github.com/ROSS-org/ROSS ; https://github.com/ROSS-org/ROSS-Models ; https://ross-org.github.io/ROSS-docs/docs/html/ . 역연산은 COW와 다른 기법이므로, 단순히 Time Warp를 채택하면 COW의 비용을 없앨 수 있다고 결론짓지 않는다.

### B2. ROOT-Sim: 상태 저장 정책과 실제 버그 기록을 함께 읽을 수 있는 엔진

공식 코드 https://github.com/ROOT-Sim/core , 문서 https://root-sim.github.io/usage/ , 릴리스 https://github.com/ROOT-Sim/core/releases . 예전 저장소 https://github.com/HPDCS/ROOT-Sim 및 이전 문서 https://root-sim.github.io/core/getting-started.html .

| 항목 | 확인 사항 |
|---|---|
| 라이선스 | GPL-3.0. 사내 실험과 배포 결합을 별도 검토한다. https://github.com/ROOT-Sim/core |
| 확보·규모 | 공개 소스와 사용 예의 pcs/PHOLD 모형; 설정형 모델이므로 고정 인스턴스 데이터 크기 not found. 버전 간 API 차이 때문에 릴리스 고정 권장. https://root-sim.github.io/usage/ |
| 증분 저장 | 예전 사용 안내는 checkpoint 간격 및 full/incremental/autonomic 저장 계열 옵션을 설명한다. 과거 CLI 옵션이 최신 버전에서도 동일하다고 가정하지 않는다. https://root-sim.github.io/core/getting-started.html |
| 알려진 결함 기록 | v3.0.0 릴리스의 SetState 및 silent processing 관련 수정(#84), 인과 오류 수정(#88), 롤백 계수 관련 수정(#92) 등. 이는 과거 결함·수정 기록이며 해당 버전이 반드시 잘못된다는 뜻은 아니다. https://github.com/ROOT-Sim/core/releases |
| exactness | 저장/복원 상태, 인과 순서, 취소 이벤트 처리, 복원된 난수 및 상태 소유권이 완전해야 한다. 원리 근거 https://doi.org/10.1145/3916.3988 |
| speed-up | 프로젝트의 현재 COW와 동일 조건을 비교한 공개 측정치: not found. |

1996 PADS의 incremental state saving 연구(Rönngren, Liljenstam, Ayani, Montagnat) 및 automatic incremental state saving 연구(West, Panesar)는 기존 Q02의 출발점이다. https://dblp.org/db/conf/pads/pads1996.html . 이제 구현 비교에는 ROOT-Sim의 변경 이력과 작은 복원 실패 fixture를 이용한다. 이러한 버그가 시사하는 것은 롤백 후 결과 값뿐 아니라 이벤트 발송, 롤백 횟수 계측, 시계·타이머도 검증해야 한다는 점이다(우리 적용 제안).

### B3. Ptolemy II backtracking: 언어 수준 증분 체크포인트

T. H. Feng, E. A. Lee (2006), “Incremental Checkpointing with Application to Distributed Simulation,” Winter Simulation Conference. https://ptolemy.berkeley.edu/publications/papers/06/incrementalCheckpointing_WSC06/index.htm . 구현 설명: https://ptolemy.berkeley.edu/ptolemyII/ptII11.0/ptII/doc/codeDoc/ptolemy/backtrack/package-summary.html

확보: https://ptolemy.berkeley.edu/ptolemyII/index.htm 에서 소스 배포와 문서 제공. 라이선스는 Berkeley 계열 BSD-like 조건이며 개별 파일 예외를 확인한다(https://ptolemy.berkeley.edu/ptolemyII/ptIIfaq.htm). 배포 전체 바이트 수, 원 논문 실험의 전체 실행 로그: not found. Java의 필드 및 배열 갱신을 추적하여 되돌리는 방식은 COW와 대비되는 write-log 계열이다. 문서는 배열 원소 대입 등을 자동으로 포착하는 문제가 있어 소스 변환을 사용한 접근을 설명한다. 누락된 대입과 별칭이 있는 객체 변경은 복원 정확성을 깨뜨릴 수 있다. 원 논문의 알고리즘 복잡도와 설명을 우리 24,780틱의 wall-clock 배수로 환산할 수 없다. 같은 DES 속도 비교: not found.

우리 TypeScript 엔진에서 state writes를 분리할 경우에는 배열 인덱스, Map/Set, 외부 객체 별칭, 이벤트 큐 취소 및 난수 내부 위치의 변경을 빠뜨리지 않는지를 테스트한다. 언어 및 런타임이 다르므로 Ptolemy를 직접 탑재하는 것보다 설계를 참고한다.

### B4. Immer: COW 및 inverse patch의 좁은 도구

확보: https://github.com/immerjs/immer (MIT); patch 문서 https://immerjs.github.io/immer/docs/patches/ ; 제약 https://immerjs.github.io/immer/docs/pitfalls/ ; 성능 https://immerjs.github.io/immer/docs/performance/ .

JavaScript/TypeScript 계열에 맞는 COW 도구 후보로, patch 및 inverse patch를 사용하면 기준 상태의 구조적 공유·변경 기록을 구현할 수 있다. 문서상 patch가 최적·최소 변경 기록이라는 보장은 없고, 단방향 트리 상태를 가정하므로 공유 참조·사이클과 외부 삽입 객체의 변경에 유의한다. 성능 문서의 예시는 50,000개 항목 중 5,000개 수정, 특정 Node 버전에서의 비교로, proxy 방식이 수기 불변 갱신보다 느릴 수 있음을 보여준다. 이 숫자는 DES speed-up이 아니다. 설치 크기·자동차 물류 benchmark: not found.

**판정:** COW는 상태 저장 비용을 줄이는 후보이지 미래 이벤트 실행을 생략하는 정확성 증명은 아니다. 이미 자체 COW가 있는 본 프로젝트에서는 교체보다 alias leak, inverse patch로 복구한 상태, 형상별 allocation 및 GC 시간을 비교하는 작은 실험이 유용하다.

### B5. Eclipse SUMO: 실용적인 save/load의 명시된 실패 조건

교통 시뮬레이터 SUMO의 상태 저장/복원 공식 문서는 이 보고서에서 특히 가치가 높다. 일반적인 restore API가 제공된다고 해서 모든 stochastic trajectory가 정확히 재현되는 것은 아니라는 구체적 사례이기 때문이다.

| 항목 | 내용 |
|---|---|
| 코드·라이선스 | https://github.com/eclipse-sumo/sumo ; Eclipse Public License 2.0, 저장소의 추가 라이선스 조건 확인 |
| 사용 방법 | https://eclipse.dev/sumo/docs/Simulation/SaveAndLoad.html ; state 저장·로드 및 TraCI state 명령 https://sumo.sourceforge.net/docs/TraCI/Change_Simulation_State.html |
| RNG | 기본 상태 파일은 RNG 상태를 저장하지 않는다. --save-state.rng가 필요하며 문서상 기본 thread RNG 설정에서 약 500 KB가 추가된다. 플랫폼 간 RNG state 호환에도 제약이 있다. |
| 누락 또는 제한 | 문서는 향후 출발 정보의 원래 입력 필요성, 차량 추종·차선 변경의 내부 상태와 정확한 주차 위치 등 일부 상태가 완전히 재현되지 않을 수 있음을 명시한다. |
| 속도 | 네트워크 전체 재로드 대신 loadState를 사용할 수 있다. 같은 조건의 보편적 배수: not found. |
| 크기 | 저장 크기는 시나리오 및 저장 옵션 의존. 위 약 500 KB는 RNG 추가분이지 전체 snapshot 크기가 아니다. |

근거: https://eclipse.dev/sumo/docs/Simulation/SaveAndLoad.html ; https://eclipse.dev/sumo/docs/sumo.html ; https://sumo.sourceforge.net/docs/TraCI/Change_Simulation_State.html .

정확성의 실무적인 반례를 그대로 가져온다. 동일 checkpoint 파일의 재개 결과가 같으려면 state serialization 범위, 아직 생성되지 않은 차량·주문 입력, 동시 이벤트 순서, 난수, 플랫폼 및 수치 저장 정밀도까지 확인해야 한다. 단순 API 호출 성공은 판정 기준이 아니다. (제안) 기준판을 복원하여 **아무 정책도 바꾸지 않은** suffix를 돌린 후 최초 불일치 위치와 필드를 출력하는 시험을 매 엔진 릴리스에 넣는다.

#### 공개 SUMO 입력: LuST (Luxembourg SUMO Traffic Scenario)

L. Codeca, R. Frank, T. Engel (2015), IEEE Vehicular Networking Conference, “Luxembourg SUMO Traffic (LuST) Scenario: 24 Hours of Mobility for Vehicular Networking Research.” https://hdl.handle.net/10993/23011 ; L. Codeca, R. Frank, S. Faye, T. Engel (2017), IEEE Intelligent Transportation Systems Magazine, https://doi.org/10.1109/MITS.2017.2666585 .

- 얻는 법: https://github.com/lcodeca/LuSTScenario ; 공식 데이터 소개 https://vehicularlab.uni.lu/software/lust/
- 라이선스: 저장소 MIT(외부 지리 데이터의 원천 조건 별도 점검).
- 규모: 24시간 합성 이동성, 소개 페이지에 네트워크 길이 931.11 km, 버스 정류장 563, 버스 경로 38, 영역 155.95 km², 감지 루프 3,161개로 기재. 저장소 전체 다운로드 크기: not found.
- 검증 가능: 도로에서 차량이 분기하는 시각, 혼잡 전파, 차량 투입·경로·속도 변화가 국소/전역 결과에 미치는 영향. 저장/복원의 반복성 및 RNG 저장 옵션 on/off 비교.
- 검증 불가: 자동차 공장 내부 작지, 부품별 BOM, 도크 서비스 시간, 운전자 법규 장부, 우리 OTIF. 실제 차량 개별 GPS 관측 자료와 합성 시나리오도 동일시하지 않는다.
- 알려진 한계: 오래된 SUMO 버전 기반의 검증. 최신 SUMO에서 네트워크를 바꾸지 않고 완전히 같은 결과가 나오는지는 not found. 직접 복원/차분 속도: not found.

## 3. 공개 자산 C: 난수 결합, perturbation/IPA 및 trajectory splitting

### C1. Random123 — 난수 호출 순서 의존성을 줄이는 구현

J. K. Salmon, M. A. Moraes, R. O. Dror, D. E. Shaw (2011), “Parallel Random Numbers: As Easy as 1, 2, 3,” SC11. 저자 공식 페이지 https://www.thesalmons.org/john/random123/ ; 소스 https://github.com/DEShawResearch/random123 ; 라이선스 https://github.com/DEShawResearch/random123/blob/main/LICENSE (BSD-3-Clause).

확보 및 규모: C/C++ 헤더 기반 코드, Philox/Threefry 등의 counter-based 생성기 및 검사 코드. 저자 페이지는 각 알고리즘의 큰 stream/period 및 RNG 자체의 처리량을 기술한다. 고정 데이터셋 행 수는 해당 없음, 설치 바이트 수 not found. 자체 검사(make check 등)는 해당 릴리스의 README를 따른다.

$$
U_{i,k}=g(F_K(C_{i,k})),
$$

F는 counter-based RNG, K는 seed와 스트림으로 구성한 키, C는 카운터, g는 필요한 분포 변환, i는 외생 입력 개체, k는 해당 개체의 의미적 난수 사용 위치다. 호출 순서에 의한 단일 전역 RNG와 달리 동일 키/카운터의 값은 결정적이다(구현 원리 근거: 위 저자 사이트).

**우리의 설계 제안:** (실험 시드, 난수 종류, 개체 ID, 외생 발생 ID, 시행 번호, 샘플 성분)을 구조화한 키로 저장한다. 기준과 변경에서 공유해야 할 외생 수요·장애의 키에 branch ID를 넣지 않는다. 새로 생성된 독립 이벤트는 별도 키 규약으로 만든다. 틱/함수 호출 순서만으로 키를 구성하지 않는다. 키 충돌, 잘못된 개체 식별, 정책에 따라 분포 자체가 달라진 상황의 coupling을 별도 검증한다. 키를 같게 한다고 서로 다른 분포 또는 인과 모델이 동일해지지는 않는다.

**성능:** 논문의 RNG 처리량은 난수 생성 성능이다. 전체 DES speed-up: not found. **알려진 제한:** 통계 검증을 거친 생성기이지만 암호학적 보안 용도 및 모든 시뮬레이션의 물리적 coupling 보장은 아니다. (저자 사이트 및 코드 README.)

CRN 비교 기준은 P. Glasserman, D. D. Yao (1992), Management Science 38(6), https://doi.org/10.1287/mnsc.38.6.884 및 P. L'Ecuyer et al. (2002), Operations Research 50(6), https://doi.org/10.1287/opre.50.6.1073.358 이다. 본 보고서는 수학적 보장보다 실제 키/stream 구현의 검사를 중시한다.

$$
\mathrm{Var}(Y_v-Y_b)=\mathrm{Var}(Y_v)+\mathrm{Var}(Y_b)-2\mathrm{Cov}(Y_v,Y_b).
$$

같은 시드의 짝을 쓰되 실제 covariance, 외생 이벤트별 RNG key match rate, 비교된 쌍의 수를 보고한다. 양의 covariance를 실측하지 않고 분산 감소를 보장하지 않는다.

### C2. SimOpt 재현 패키지 — IPA, CRN 및 작은 확률적 모형

D. J. Eckman, S. G. Henderson, S. Shashaani (2023), “SimOpt: A Testbed for Simulation-Optimization Algorithms,” INFORMS Journal on Computing. https://doi.org/10.1287/ijoc.2023.1273 . 논문과 연결된 코드 https://github.com/INFORMSJoC/2022.0011 및 보존 아카이브 https://doi.org/10.5281/zenodo.7468744 ; 현행 개발 https://github.com/simopt-admin/simopt

| 항목 | 평가 |
|---|---|
| 얻는 법 | 논문 재현에는 INFORMSJoC 아카이브 및 Zenodo DOI 고정 버전; 최신 기능은 현행 프로젝트. |
| 라이선스 | 위 논문 재현 코드 MIT. Zenodo의 개별 아카이브 데이터 및 파생물 재배포는 각 메타데이터 확인. |
| 규모 | 예: stochastic activity network(SAN) 기본 모델은 9 노드, 13 아크. 문제 문서의 기본 예산 10,000 replication은 데이터셋 행 수가 아니라 실행 예산. https://simopt.readthedocs.io/en/latest/models/san.html |
| 검증 가능 | 여러 확률 원천의 stream/substream 구성, CRN을 활용하는 설계, IPA 기울기와 유한 차분 대조, 통계적 optimization 실험 재현 |
| 검증 불가 | 자동차 물류의 정확한 이벤트 무효화 및 개별 시드 hard constraint |
| 알려진 한계 | 저장소·논문 버전에 따라 API 차이, 최신 개발 코드를 논문 고정 버전으로 착각하면 재현성 저하. SAN의 최적해가 알려져 있지 않은 문제도 있으므로 optimization 결과를 정확해 oracle로 쓰지 않는다. |
| speed-up | 최적화 예산/성능 비교와 우리 부분 경로 평가의 wall-clock 배수는 다르다. 해당 배수 not found. |

SAN의 작은 IPA 교육용 oracle을 다음처럼 만들 수 있다(프로젝트 적용식). 아크 j의 기간을 d_j=θ_j U_j, U_j를 평균 1인 지수 난수로 두고,

$$
T(\theta,U)=\max_{p\in\mathcal P}\sum_{j\in p}\theta_j U_j.
$$

유일한 최장 경로 p*가 존재하고 미소 근방에서 유지될 때,

$$
\frac{\partial T}{\partial\theta_j}=\mathbf 1\{j\in p^*\}U_j.
$$

동점에서 기울기의 불연속이 생길 수 있다. 이는 코드 기반 단순 민감도 대조용이며 일반 IPA의 기대값 미분 정당화에는 추가 적분·정칙성 조건이 필요하다. 이 식을 정시율과 배차 순위의 불연속점에 적용해 유한 정책 변경을 정확히 계산한다고 주장하지 않는다. 모형 참고: https://simopt.readthedocs.io/en/latest/models/san.html ; 기존 이론 Ho, Cao, Cassandras (1983), Automatica, https://doi.org/10.1016/0005-1098(83)90060-2 .

### C3. Trajectory splitting — Modest Toolset/FIG

C. E. Budde, P. R. D'Argenio, A. Hartmanns (2019), Science of Computer Programming, “An automated tool for the inference of importance functions in automated rare event simulation,” 관련 tool 연구 https://doi.org/10.1016/j.scico.2019.01.006 ; 도구 공식 사이트 https://www.modestchecker.net/ . 원리 참고 P. L'Ecuyer, V. Demers, B. Tuffin (2006), Winter Simulation Conference, https://doi.org/10.1109/WSC.2006.323046 .

공식 도구에서 확률 모델의 통계적 모델 검사 및 희귀사건 simulation 계열 기능을 확인할 수 있다. 다운로드는 공식 사이트의 배포 및 해당 FIG 관련 패키지 경로를 이용한다. 해당 특정 버전의 완전한 소스 라이선스·패키지 바이트·원시 benchmark 세트 및 우리 DES와 직접 비교 가능한 speed-up: not found. 라이선스를 확인하기 전 제품 코드로 편입하지 않는다.

splitting의 추정 목표는 예를 들어 위험 수준 A_0 ⊃ A_1 ⊃ ... ⊃ A_m을 정했을 때

$$
P(A_m\mid A_0)=\prod_{j=1}^{m}P(A_j\mid A_{j-1})
$$

이다. 중간 도달 상태의 복제와 조건부 독립 미래 난수 또는 설계에 맞는 가중치 처리가 필요하다. importance function이 나쁘면 효율이 떨어지고 복제된 표본을 독립 원본 경로처럼 세면 오차 추정이 잘못될 수 있다. 문헌의 희귀사건 추정 방식은 같은 시드에 대한 정책 변경 trajectory의 정확한 재사용을 보장하지 않는다. 따라서 우리에게는 희귀 법규 위반·부품 동시 고갈 시나리오를 발굴하는 보조 검증에만 사용하고, 최종 채택 판정에는 실제 변경판을 실행한다.

## 4. 공개 자산 D: surrogate, off-policy evaluation 및 반사실 비교

### D1. SALib — 55개 레버의 통계적 선별

J. Herman, W. Usher (2017), “SALib: An open-source Python library for Sensitivity Analysis,” JOSS, https://doi.org/10.21105/joss.00097 ; T. Iwanaga, W. Usher, J. Herman (2022), Socio-Environmental Systems Modelling, https://doi.org/10.18174/sesmo.18155 . 코드 https://github.com/SALib/SALib , MIT. 문서 https://salib.readthedocs.io/ .

확보: pip install SALib 또는 저장소 고정 버전 설치. Morris·Sobol 등 표본 생성 및 분석 알고리즘의 코드와 예제가 있으며, 고정 데이터 크기는 not found(설계에 따라 생성). 예제와 모델 실행 비용은 별개다.

Morris의 elementary effect를 우리 기호로 표현하면

$$
EE_j(x)=\frac{f(x+\Delta e_j)-f(x)}{\Delta},\qquad
\mu_j^*=\frac1R\sum_{r=1}^{R}|EE_{jr}|,
$$

$$
\sigma_j=\sqrt{\frac{\sum_r(EE_{jr}-\bar{EE}_j)^2}{R-1}}.
$$

f는 한 시드의 비용 또는 여러 시드 평균, j는 레버, e_j는 단위 벡터, Δ는 정규화된 파라미터 변화, R은 trajectory 수다. d=55일 때 일반적인 한 단계씩 움직이는 R개 trajectory의 후보점 수는 R(d+1)=56R(중복 제거 전, 각 후보에서 별도 시드 실행 필요). 근거: https://salib.readthedocs.io/ ; 위 JOSS 논문.

장점: 매 레버가 상호작용할 가능성, 비선형 응답 및 선별 후보를 작은 실험 설계로 조사한다. 한계: 레버 간 제약 또는 범주형 값의 실제 의미를 반영하지 않는 샘플링, seed noise, 희귀 위반, 단계 크기에 따라 순위가 달라지는 불연속 모델. 특히 한 지점의 작은 EE는 모든 범위에서 효과가 없다는 정확성 증명이 아니다. 상용 공장 DT의 실제 공개 작업지시 입력 및 원시 모든 결과: not found. 일반적인 실행 배수: not found.

**추천:** 레버 도메인과 합법 조합을 먼저 정의한 후, 동일한 seed block을 각 비교에 활용하여 평균 비용·정시율과 위반 건수를 분리한다. 상위 후보는 cold 또는 검증된 exact rerun으로 통과 여부를 판정한다. 효과가 작아 보이는 후보를 영구 제외하지 말고 신뢰 구간 및 적용 범위를 기록한다.

### D2. Open Bandit Dataset / Pipeline — IS 및 DR의 실제 공개 로그

Y. Saito, S. Aihara, M. Matsutani, Y. Narita (2021), “Open Bandit Dataset and Pipeline: Towards Realistic and Reproducible Off-Policy Evaluation,” NeurIPS Datasets and Benchmarks. https://arxiv.org/abs/2008.07146 ; 제공자 https://research.zozo.com/data.html ; 코드 https://github.com/st-tech/zr-obp .

| 항목 | 내용 |
|---|---|
| 확보 방법 | 공식 제공자 데이터 페이지 및 https://research.zozo.com/data_release/open_bandit_dataset.zip ; 소형 예제 https://github.com/st-tech/zr-obp/tree/master/obd ; 소스 clone/pip 설치(지원 Python 버전 고정). |
| 라이선스 | 코드 Apache-2.0. 대용량 원데이터의 코드와 동일한 자유 재배포 라이선스: not found. 제공자 이용 조건을 별도로 확인하며 상용 재배포를 가정하지 않는다. |
| 규모 | 약 2,600만 상호작용, 7일간 두 행동정책(무작위, Thompson sampling), 세 캠페인. 데이터는 광고/상품 추천의 문맥·행동·선택확률·클릭 중심. 출처: 논문 및 제공자. |
| 검증 가능 | propensity를 실제 저장한 로그에서 IPS, DM, DR의 추정 및 알려진 서로 다른 정책 성능 대조. 낮은 overlap, 분산과 bias–variance trade-off 시험. |
| 검증 불가 | 수천 틱의 물류 행동 시퀀스, 도크 재고 feedback, 정책 변경이 새로운 상태를 생성하는 동역학, 법규 pathwise 검증. 문맥적 bandit을 순차 MDP와 동일시하지 않는다. |
| 알려진 제약 | 로그가 두 정책·캠페인으로 제한되며, 저장소의 pyproject 버전 제약(https://github.com/st-tech/zr-obp/blob/master/pyproject.toml)을 설치 환경에 반영한다. 전체 zip 다운로드 및 실행: 미수행. |
| speed-up | 이 benchmark의 대상은 OPE 추정 성능이지 exact DES suffix의 wall-clock 속도. 우리 문제에서 배수: not found. |

실제 알고리즘 비교에 사용할 표준 식: 상태·행동·보상 (s,a,r), 행동정책 μ 및 목표정책 π, 로그 수 N에 대해

$$
\widehat V_{\rm IPS}=\frac1N\sum_i\frac{\pi(a_i\mid s_i)}{\mu(a_i\mid s_i)}r_i,
$$

$$
\widehat V_{\rm DR}=\frac1N\sum_i\left[
\sum_a\pi(a\mid s_i)\widehat q(s_i,a)
+\frac{\pi(a_i\mid s_i)}{\mu(a_i\mid s_i)}
(r_i-\widehat q(s_i,a_i))\right].
$$

q-hat은 조건부 평균 보상 모델이다. 무작위 로그와 별도 target 로그를 비교하여 추정 오류를 확인한다. 위 식의 전제는 propensity/overlap, 평가 대상 로그의 분포와 관측 조건 등이다. 소스: https://arxiv.org/abs/2008.07146 ; https://github.com/st-tech/zr-obp ; M. Dudík, J. Langford, L. Li (2011), ICML, https://arxiv.org/abs/1103.4601 .

### D3. Deep OPE — 순차 정책 평가의 공개 비교 코드

J. Fu, M. Norouzi, O. Nachum, G. Tucker et al. (2021), “Benchmarks for Deep Off-Policy Evaluation,” ICLR. https://arxiv.org/abs/2103.16596 ; 코드 및 제공 리소스 https://github.com/google-research/deep_ope .

- 코드 Apache-2.0. 다운로드는 저장소와 README의 gs://gresearch/deep-ope 경로. D4RL 및 RL Unplugged와 연결된 자산의 원 데이터 라이선스는 각 상위 데이터셋 약관에 따르며 일괄 허가: not found.
- 규모: 제공된 모델·체크포인트 및 평가 데이터는 benchmark task별로 다르다. 전체 원 데이터 행 수, 전체 다운로드 크기, 모든 정책 수를 독립 확인하지 못했으므로 not found.
- 검증 가능: 여러 순차 task에서 데이터 양·행동정책 차이·가치추정 방법에 따라 실제 policy value와의 오차 및 순위 오차를 평가하는 설계.
- 검증 불가: TAKT의 정확한 변경판 trajectory. 물류 자원의 hidden state, action support 부재, 잘못된 모델에서의 feedback을 공개 RL 데이터가 제거하지 않는다.
- 알려진 결함/제약: 저장소가 archived 상태로 표시되며 README에 ground truth 및 평가 metric 계산 예제 관련 TODO가 보인다. 재현 실험 전체를 실행한 결과: not found.
- exact suffix speed-up: not found. 이 논문은 정책 가치 추정 비교이지 deterministic replay 벤치마크가 아니다.

유한 순차 문제의 trajectory IS와 ESS 진단을 프로젝트에서 사용할 수 있다. N. Jiang, L. Li (2016), ICML, PMLR 48, https://proceedings.mlr.press/v48/jiang16.html .

$$
W_i=\prod_{t=0}^{H_i-1}\frac{\pi(a_{it}\mid s_{it})}{\mu(a_{it}\mid s_{it})},\quad
\widehat V_{\rm IS}=\frac1N\sum_i W_iG_i,\quad
ESS=\frac{(\sum_i W_i)^2}{\sum_i W_i^2}.
$$

H_i는 실제 정책 의사결정 횟수(틱 수와 동일할 필요 없음), G_i는 시뮬레이션 지평에서의 총 보상(예: 비용의 음수), W_i는 trajectory likelihood ratio, ESS는 가중치 집중도 진단이다. 모든 W_i가 0인 경우 ESS를 유효하다고 계산하지 않는다. ESS가 크다는 사실만으로 unbiasedness 또는 충분한 support가 증명되지 않는다. 특히 결정론적 기준 정책에서 선택하지 않은 행동의 propensity는 0이다. 같은 시드의 관측만으로 그 행동을 수행한 미래 상태를 비모수적으로 알아낼 수 없다. DR 모델도 실제로 없는 행동 support를 만들어 내지 못한다.

**우리의 정량 시험 제안:** 실제 비용을 아는 다수의 변경판 cold 결과를 holdout으로 확보한 다음 OPE 예측과 비교한다. 기록할 최소 데이터는 상태 또는 충분한 history, 합법 후보 행동 전체, 행동 선택 확률, 보상 증분, 다음 상태, 종료 이유, 정책 버전, seed, 난수 키 규약이다. 확률이 없는 결정론적 로그는 지원 범위 검사에서 탈락시킨다. 기대값 추정이므로 신규 법규 위반이나 막힌 작지 0을 보장하는 데 사용하지 않는다.

### D4. 명시적인 반사실 구조: Oberst–Sontag 공개 예제

M. Oberst, D. Sontag (2019), “Counterfactual Off-Policy Evaluation with Gumbel-Max Structural Causal Models,” ICML, PMLR 97. https://proceedings.mlr.press/v97/oberst19a.html . 저자 페이지의 Code 링크에서 예제 확보 가능. 원 배포 라이선스 및 데이터 크기: not found. 원 논문은 의료/합성 예제이지 물류 현장 실측 데이터가 아니다.

$$
S'=\arg\max_j(\log p_j(S,A)+G_j),\qquad G_j\sim\mathrm{Gumbel}(0,1).
$$

전이확률 p_j와 외생 noise를 연결하는 구조가 선택한 반사실 coupling을 정의한다. 동일한 전이 분포만으로 서로 다른 정책의 동일 개체 반사실 trajectory에 대한 결합분포가 식별된다는 뜻은 아니다. 우리 엔진처럼 생성 과정 자체를 통제할 수 있다면 명시적 외생 난수 대응 규칙이 더 유용하다. 실제 코드에서 동일 시드가 어떤 외생 변수를 의미하는지 확인한다. 정확한 물류 suffix speed-up: not found.

일반 Q02가 소개한 물류 dispatch cascading divergence 연구(Abdelbaky, Qin, Sakr, 2026, ECML PKDD, https://doi.org/10.1007/978-3-032-37679-4_11 )와 연결되지만, 해당 논문의 원시 로그·완전한 재현 코드·라이선스·크기: 본 조사에서 not found. 따라서 이번 보고서의 실제 재사용 자산은 D2/D3와 아래 동적 VRP 워크로드다.

## 5. 공개 자산 E: manufacturing/logistics digital twin에서 실험할 수 있는 예제

### E1. Fraunhofer OpenFactoryTwin

코드 https://github.com/OpenFactoryTwin/ofact ; 프로젝트 문서 https://openfactorytwin.github.io/ofact/ ; Fraunhofer 공식 소개 https://www.isst.fraunhofer.de/en/fields-of-application/industrial-manufacturing/technologies/openfactorytwin.html ; 릴리스 https://github.com/OpenFactoryTwin/ofact/releases .

- 라이선스: 소프트웨어 Apache-2.0, 문서는 CC BY 4.0로 안내. 각 예제 자료의 별도 표시를 확인한다.
- 얻는 법: 고정 릴리스 또는 commit, Python 3.12 계열 환경, README와 Excel 모델 예제를 확보한다.
- 규모: 저장소가 설명하는 조립 보드게임 예제(3 부품) 및 공급 방식이 다른 자전거 예제 등. 전부의 행 수·다운로드 바이트: not found.
- 검증 가능: 설비·조립·자재·지원 물류 객체, 계획·운영 제어의 연결, 물류 및 생산 이벤트를 모델로부터 생성하는 형태. 합성 다부품 배치 gate fixture의 구조 참고.
- 검증 불가: 자동 차분 재계산, 모든 lever의 정확 분류, 실제 자동차 내부 장부 및 현장 기록.
- 알려진 한계: README의 프로젝트 전체 목표와 초기 릴리스(데이터 모델 중심)의 제공 범위가 다르다. 최신 문서만 보고 고정 버전에 모든 기능이 들어 있다고 가정하지 않는다.
- 보고된 exact-replay speed-up: not found.

관련 논문은 저장소가 연결하는 산업 4.0 조립 물류 지원 프로세스 연구 등이다. Freiter, Schwede (2023), Winter Simulation Conference, “Integrating Scheduling of Logistic Support Processes in Agent-Based Industry 4.0 Assembly Simulation” (저장소의 publications 목록 참조). 이번 조사에서 그 논문의 모든 원시 산업 데이터와 결과 로그를 일괄 확보할 수 있는 패키지: not found. 프레임워크 소개 및 출처: 위 저장소와 Fraunhofer.

### E2. NIST SimPROCESD

공개 코드 https://github.com/usnistgov/simprocesd ; 공식 소개 https://usnistgov.github.io/simprocesd/about.html ; NIST 데이터 등록 https://data.nist.gov/od/id/mds2-2733 .

| 항목 | 내용 |
|---|---|
| 얻는 법·라이선스 | 저장소 README의 설치 절차(pip 또는 소스) 및 예제, NIST 등록. 미국 정부 작성 부분의 public-domain 고지 및 제3자 의존성 조건을 구분한다. |
| 규모 | 설정 가능한 생산 시스템 예제, buffer, 설비 고장·수리 등. 단일 실제 제조업 원시 로그 규모: not found. |
| 검증 가능 | 유한 버퍼에서 국소 설비 변경이 막힘과 부족을 통해 어떻게 전파되는지, 보전/성능 저하 및 생산흐름 시나리오의 영향 |
| 검증 불가 | 부품 운송, 실제 차량 운행 규칙, 동일한 BOM 조립 및 TAKT 장부를 자동 구현한 검증 |
| 알려진 제한 | 공식 소개는 초기 개발 단계에서 변경이 호환되지 않을 가능성을 안내한다. 해당 버전 고정과 모델 검증 필요. |
| exact speed-up | 공개된 동일 seed cold 대비 부분 실행 배수: not found. |

NIST 실측 및 DT 참조와도 구별한다. G. Shao (2021), NIST AMS 400-2, “Use Case Scenarios for Digital Twin Implementation Based on ISO 23247,” 3개 use case. https://www.nist.gov/publications/use-case-scenarios-digital-twin-implementation-based-iso-23247 . NIST Smart Manufacturing Systems Test Bed의 MTConnect 기반 장비 데이터 소개: https://www.nist.gov/laboratories/tools-instruments/smart-manufacturing-systems-sms-test-bed . 실제 설비의 관측 기록은 유용하지만, 모든 정책 행동의 propensity, checkpoint, 반사실 oracle 및 우리 트럭·작지의 동시 로그는 not found.

### E3. Digital twin의 screening 방법에 대한 재현성 판정

일반 보고서에서 검토한 Walton, Ciarallo, Champagne (2026), International Journal of Production Economics 292, 109912, https://doi.org/10.1016/j.ijpe.2026.109912 는 sequential bifurcation과 feed-forward simulation을 적용한 연구다. 기존 조사에서 8개 실험 설계의 처방 응답시간 개선을 보고했음을 확인했다. 그러나 이를 직접 반복할 완전한 공개 소스, 입력 원시 데이터, 변경점별 oracle, 재배포 라이선스 및 독립 재현 speed-up: not found. ISO 23247-1 및 -2는 구조/요구사항의 표준이지 특정 레버의 부분 재시뮬레이션 정확성을 보증하는 데이터셋이 아니다(https://www.iso.org/standard/75066.html ; https://www.iso.org/standard/78743.html).

이 시각에서의 실무 결론: E1/E2를 활용해 제조 및 물류 결합 시험을 만들고, D1으로 레버 후보를 선별하되 exactness는 A/B 계열의 cold oracle에서 증명한다. 공개 DT 구현의 이름이나 표준 준수만으로 무재실행 허가를 내리지 않는다.

## 6. 공개 자산 F: 물류 경쟁 대회 및 benchmark instances

### F1. EURO Meets NeurIPS 2022 Vehicle Routing Competition

W. Kool et al. (2023, 2022년 대회 논문집), “The EURO Meets NeurIPS 2022 Vehicle Routing Competition,” PMLR 220, 35–49. https://proceedings.mlr.press/v220/kool23a.html ; 공식 대회 https://euro-neurips-vrp-2022.challenges.ortec.com/ ; quickstart https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

| 항목 | 내용 |
|---|---|
| 데이터 및 코드 확보 | quickstart의 인스턴스·validator·동적 환경 코드와 공식 대회 자료. |
| 라이선스 | quickstart 코드 MIT, 대회 데이터 CC BY-NC 4.0 표시. 실제 상용 이용·파생 데이터 배포 시 조건을 확인하고 비상업 제한을 무시하지 않는다. |
| 규모 | 정적/동적 부문, 13주 대회에 50개 이상의 팀이 참여한 공개 보고. 데이터의 모든 training/test 파일 수·바이트를 독립 확인하지 못했으므로 not found. |
| 출처 성격 | ORTEC의 익명화된 배송 사례를 기반으로 하는 벤치마크. 동적 부문은 의사결정 epoch마다 새 주문이 제공되는 설정. |
| 검증 가능 | 일정 기간에 걸쳐 순차 배차, 차량 사용과 시간창, 수요 도착의 online feedback, 정책 변경에 따른 결정 불일치와 실행 분기. |
| 검증 불가 | 조립 BOM, 도크 공유 상태, EU 운전자 규정의 우리 구현, 틱별 생산 정지 및 작지 종료 비용. 원래 목적함수는 우리 총비용이 아니다. |
| 알려진 한계 | 대회 solver의 우수한 목적값이나 제한시간 준수는 차분 재사용의 정확성 증명이 아니다. validator로 경로 실행 가능성을 확인한 뒤 우리 모형에 새 평가기를 둔다. |
| speed-up | 동일 인스턴스에서 cold vs exact differential를 비교한 공식 대회 성적: not found. |

정적 모델의 목적값은 통상 주행 거리/시간 및 대회의 제약에 따라 정의되며 대회 문서의 원 정의를 유지한다. 우리의 장부를 추가할 때는 별도 derived benchmark 버전을 만든다. 논문·소스: https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

### F2. SVRPBench — 확률적 차량 경로의 대규모 공개 인스턴스

Y. Heakl et al. (2025), “SVRPBench: A Benchmark for Stochastic Vehicle Routing,” NeurIPS Datasets and Benchmarks 계열 논문. https://arxiv.org/abs/2505.21887 ; 실제 데이터 https://huggingface.co/datasets/MBZUAI/svrp-bench ; 코드 https://github.com/yehias21/svrpbench .

- 확보: Hugging Face dataset에서 데이터 파일 또는 datasets 라이브러리로 다운로드, 저장소의 평가 절차 및 requirements를 고정. 코드와 데이터 revision을 함께 기록.
- 라이선스: Hugging Face 데이터 MIT 표시. 코드 저장소의 고정 버전과 하위 외부 데이터 사용 조건은 개별 점검한다.
- 규모: 데이터 페이지 560행, 56 클래스 × 10개 인스턴스; 논문은 최대 고객 1,000개 규모를 포함한다. 전체 다운로드 바이트 수 not found.
- 검증 가능: 시간 의존 확률적 주행과 경로 결정, 혼잡 및 사고 등의 지연 실현, stochastic realization을 바꿨을 때 의사결정의 분기. 결정 변화량과 invalidation fraction의 관계를 스트레스 시험할 수 있다.
- 검증 불가: 실공장 부품 재고와 동시 소모, 도크·운전자 근무 이력, 장부의 terminal censoring. data viewer의 행만으로 평가기의 모든 경로/확률 입력이 갖춰진다고 가정하지 않는다.
- 알려진 제약: 생성된 불확실성과 실제 공장 inbound 물류의 확률 법칙은 별개다. solver 실행 시간 및 결과 feasibility를 cold/partial 성능과 혼동하지 않는다. 원 논문의 모든 실험을 독립 재실행: 미수행.
- exact speed-up: not found.

이 자산은 차량 공유 정책의 early divergence가 큰 경우에 가치가 있다. 기존 자체 판뿐 아니라 공개 인스턴스의 route dynamics에서 차분 실행이 손해인 조건을 보고할 수 있다.

### F3. 부품 공급·창고 재고 보충의 공개 instance

M. Çelik, C. Archetti, H. Süral (2021), 창고 재고 보충 및 경로 문제 연구 데이터. University of Bath Research Data Archive, https://researchdata.bath.ac.uk/976/ ; DOI https://doi.org/10.15125/BATH-00976 .

| 항목 | 내용 |
|---|---|
| 얻는 법 | DOI에서 원 zip과 설명을 내려받는다. |
| 라이선스 | CC BY 4.0 (저장소 표시). |
| 규모 | 약 13 MB zip, 두 종류 인스턴스 세트. 세부 모든 행 수: not found. |
| 검증 가능 | 재고 보충 후보 간 간섭, 보충 경로 및 자원 할당의 정적 비교; 시간 이벤트를 우리 쪽에서 생성하여 차분 확산 모형을 만들 수 있음 |
| 검증 불가 | 원본은 자동차 인바운드 전체 네트워크의 시뮬레이션 로그가 아니다. 동적 조립 결합이나 우리 작지 장부가 자동으로 포함되지 않음 |
| 알려진 결함/한계 | 정적 benchmark를 동적 경로에 적용하려면 도착·처리시간 및 규칙을 명시한 파생 입력 생성기가 필요. 원 데이터와 별도 버전으로 관리. |
| speed-up | 우리 exact-differential benchmark 결과 not found. |

출처: 위 대학 데이터 아카이브 및 DOI. 실제 산업 데이터인지 합성 데이터인지 및 생성 조건은 세트별 README를 확인하고 기재되지 않은 실제 공장 속성을 보충 추정하지 않는다.

### F4. 자동차 판에 직접 맞는 공개 데이터의 부재

BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Hyundai Asan, Spartanburg의 실 공장에 대해 다음 항목이 **동일한 지평, 동일한 주문·물류·설비 단위로 연결되고, 기준 정책 및 여러 변경 정책에 대한 결정 로그·난수 대응·완전한 상태 checkpoint가 포함된** 공개 패키지: not found.

- 부품별 시간대 재고와 다부품 조립 BOM, 작업지시 수량 및 납기, 미완료 주문 목록
- 트럭·도크 점유와 운전자 근무 이력, 전체 합법 후보 행동
- 동일 seed/외생 입력의 policy alternatives와 cold truth
- 원 장부의 component별 비용 및 OTIF numerator/denominator
- 차분 처리 raw trace와 비교 가능한 원래 실행 환경

이 결과는 전 세계에 그러한 데이터가 없다는 증명이 아니라 이번 공개 조사에서 확인하지 못했다는 뜻이다. 교통 공개 데이터, 정적 배차, 제조 모델, contextual bandit 로그를 합쳐 실제 자동차 공장 실측으로 부르면 안 된다. 결론의 출처 범위: A1, B5, D2, E1/E2, F1–F3의 위 공식 URL. 따라서 내부 판의 paired full run이 최종 oracle이며 외부 자산은 메커니즘 및 스트레스 시험의 독립 근거로만 사용한다.

## 7. 재현 자산의 비교 목록 및 우선순위

아래 순서는 본 프로젝트를 위한 조사자의 제안이다. 벤치마크에서 수치가 없는 경우 직접 측정 전까지 성능을 약속하지 않는다.

| 순서 | 자산 | 크기/허가의 핵심 | 도입 목적 | 알려진 결함 또는 한계 | 속도 근거 |
|---|---|---|---|---|---|
| 1 | ScaleSim | 10-node/3-trip 예제, MIT | exact-differential oracle | 실패 자리표시자 및 빈 통합 시험, 도쿄 전체 데이터 not found | 논문 평균 7.26배/최악 2.26배(2015); 자체 측정 없음 |
| 2 | Random123 + SimOpt | BSD3 / MIT, SAN 9노드13아크 | 동일 난수 의미·CRN·IPA | 키 충돌·support·미분 가정은 별도 | RNG/optimization 성능과 DES 속도 구별; DES not found |
| 3 | ROOT-Sim/ROSS/Ptolemy | GPL3 / BSD3 / Berkeley 조건 | 상태 쓰기·롤백·복원 불변식 | 버전·역연산·복원 누락 | 직접 비교 not found |
| 4 | SUMO + LuST | EPL2 / MIT, 24h 합성 | 실제적으로 복잡한 교통 저장/복원 | RNG 기본 미저장 및 일부 내부 상태 누락 | not found |
| 5 | EURO-NeurIPS / SVRPBench | MIT 코드·CC BY-NC 데이터 / MIT 데이터, 후자 560행 | 공유 차량 및 동적 배차 전파 | 공장 장부·BOM 없음 | not found |
| 6 | SimPROCESD / OpenFactoryTwin | NIST public-domain 고지 / Apache2 | 생산 결합·물류 객체 모델 | 개발 버전과 과거 릴리스 차이 | not found |
| 7 | SALib | MIT | 레버 선별 | 비연속·상호작용·seed noise | not found |
| 8 | Open Bandit / Deep OPE | Apache2 코드, 데이터 별도 | propensity 및 지원 범위 검증 | bandit의 시퀀스 부재, 순차 OPE 분산·support | not found |

URL: https://github.com/masatoshihanai/ScaleSim ; https://github.com/DEShawResearch/random123 ; https://github.com/INFORMSJoC/2022.0011 ; https://github.com/ROOT-Sim/core ; https://github.com/ROSS-org/ROSS ; https://ptolemy.berkeley.edu/ptolemyII/index.htm ; https://eclipse.dev/sumo/docs/Simulation/SaveAndLoad.html ; https://github.com/lcodeca/LuSTScenario ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://github.com/usnistgov/simprocesd ; https://github.com/OpenFactoryTwin/ofact ; https://github.com/SALib/SALib ; https://github.com/st-tech/zr-obp ; https://github.com/google-research/deep_ope .

## 8. 공개 자산을 우리 검증판으로 바꾸는 구체적인 실험 계약

이 절은 조사에 근거한 **신규 제안**이며, 실제 TAKT 성능 측정값이 아니다. 라이선스 조건 때문에 외부 데이터를 제품 레포에 그대로 복사하지 않고 우선 원본 참조·고정 revision·별도 접근 경로를 기록한다. 공개 예제와 내부 실험 입력은 구분한다.

### 8.1 Oracle 비교의 단위와 장부

H는 run의 총 틱 수(Leipzig 24,780), t=0,...,H-1. 주문 i에 대한 종료 틱 C_i, due D_i, 수량 q_i, 단위 지각 비용 c_i, 재료 부족 등 주어진 정지 비용 대상의 indicator B_pt, 비용률 b_p. 현재 장부 정의(프로젝트 제공):

$$
L_{\rm stop}=\sum_{p}\sum_{t=0}^{H-1}b_p B_{pt},
$$

$$
L_{\rm late}=\sum_{i:C_i<H}c_i q_i\max(0,C_i-D_i),
$$

$$
OTIF=\frac{\sum_{i:0\le D_i<H}\mathbf1\{C_i\le D_i,\ C_i<H\}}
{\#\{i:0\le D_i<H\}}.
$$

C_i는 미종료 시 +∞로 표현한다. 분모 0인 경우 정시율을 임의로 0 또는 1로 만들지 않고 N/A 또는 기존 엔진 계약을 명시한다. tick boundary에서 C_i=H인 이벤트의 포함 여부는 현재 엔진의 실제 horizon 구현을 확인하고 위 반개구간 정의와 맞춘다. truck wage/fuel/depreciation/inventory 등 다른 비용 항목의 개별 oracle도 기록한다. 정지 비용 indicator B_pt는 프로젝트가 정의한 수요 존재·자재 부족 조건 및 실제 배치/라인 상태 판정 그대로 구현한다. 단위는 b_p: 비용/틱, c_i: 비용/(틱·수량), q_i: 수량, 시간: 틱, OTIF: 무차원 비율.

현재 장부에서 미완료 주문의 지각 비용 0을 재현하는 것이 **코드 정확성 시험**이다. 별도 경제적 모델 개선 검증에서는 horizon까지 누적된 지각 또는 terminal cost를 따로 기록하며 기존 비용과 교체하지 않는다. 엔진 상태·이벤트 정확성의 근거: https://doi.org/10.1145/3301499 ; 장부 정의는 프로젝트 질문에서 제공되었다.

### 8.2 먼저 손으로 검산 가능한 최소 다부품 gate benchmark를 만든다

합성 설계: 4틱 t=0,1,2,3, 주문 1개 q=1, due=1, 재료 A와 B 각각 1개 필요. A는 처음부터 충분하고 B 도착 전까지 라인은 주문을 시작할 수 없다. 각 틱에서 먼저 배송을 반영한 뒤 배치가 즉시 시작 및 종료한다고 단순화한다. 이 순간 종료는 fixture를 위한 규칙이지 실제 공정 시간이 아니다. 정지 단가 b>0, 지각 단가 c>0, 다른 비용을 0으로 설정한다.

| fixture | B 도착 | 정지 틱 | 정지 비용 | 지각 비용 | OTIF |
|---|---:|---:|---:|---:|---:|
| 기준 | 2 | 2 (0,1) | 2b | c | 0/1 |
| 변경 | 1 | 1 (0) | b | 0 | 1/1 |
| 미도착 | 없음 | 4 (0,1,2,3) | 4b | 0(현재 장부) | 0/1 |
| no-op | 2 | 2 (0,1) | 2b | c | 0/1 |

이 자체 인스턴스는 다음 오류를 의도적으로 드러낸다: policy 결정이 같아도 도착 시간의 직접 변경으로 결과가 달라지는 경우; 두 재고 중 하나만 dependency에 연결한 경우; horizon 미종료 지각 비용의 차이를 놓치는 경우; due boundary와 event order가 달라지는 경우. 원리 및 공개 예제 출발점 https://github.com/masatoshihanai/ScaleSim/tree/614869fe9ff2092e6c1f219cbcf44391118517d5/traffic/ring ; 제조 상태 참고 https://github.com/usnistgov/simprocesd .

### 8.3 테스트 매트릭스

| ID | 합성 변경/시험 | cold 대비 반드시 확인할 것 | 재사용 참고 자산 |
|---|---|---|---|
| T00 | 아무 변경 없이 모든 checkpoint 재개 | 이벤트·RNG·pending queue·장부·종료 상태 | SUMO save/load |
| T01 | 장부 단가만 바꿈(정책·제약에 feedback 없음 확인) | 충분통계 재가격 책정과 cold 장부 동일 | 현재 장부 |
| T02 | 배차 weight가 바뀌나 전체 action·부작용은 동일 | 전체 경로 동일, 스캔의 모든 호출 범위 | ScaleSim |
| T03 | 한 배송 또는 주문을 뒤늦게 추가/삭제 | 메시지 생성·취소·시각·작지 목록 | ScaleSim ring SC/AE/DE |
| T04 | 순위가 바뀌지 않은 후보도 변경됨 | 승자뿐 아니라 전체 후보·읽기 의존성 | Adapton/ScaleSim |
| T05 | 초기에 변화하나 별도 공장/차량 집합에 제한 | 국소 재처리 및 분리된 다른 이벤트 재사용 | PHOLD local |
| T06 | 초기에 공유 도크 및 공용 트럭에 영향 | 전역 causal cone, full fallback 비용 | PHOLD remote/동적 VRP |
| T07 | 동시 도착·출발 및 동점 점수 | timestamp 외에 tie-order 및 RNG 키 | ROSS/ROOT-Sim |
| T08 | 미래 이벤트 취소 또는 신규 생성 | pending queue, anti/invalidated event 정합 | ScaleSim/Time Warp |
| T09 | branch A 객체 변경 후 B의 상태 재개 | mutable alias, 배열·Map/Set·외부 객체 누출 | Immer/Ptolemy |
| T10 | 추가 난수 소비·새 외생 이벤트·시드 재사용 | semantic RNG key, distribution, replay 동일성 | Random123/SimOpt |
| T11 | 정지·재료 부족과 종료가 horizon에서 교차 | 장부 및 OTIF 분자·분모, 열린 작지 ID | 자체 gate fixture |
| T12 | 두 경로가 다시 합쳐지는 것처럼 보임 | 미래 상태·parameter effect·이벤트 큐·RNG 일치, prefix 장부 분리 | ScaleSim |
| T13 | OPE 행동 support 0 또는 가중치 집중 | zero-support 감지, ESS·오차, 정확 평가 거부 | Open Bandit/Deep OPE |
| T14 | 다중 레버 및 불연속 threshold | holdout의 순위·거짓 탈락·위반 | SALib/SimOpt |

출처: https://eclipse.dev/sumo/docs/Simulation/SaveAndLoad.html ; https://github.com/masatoshihanai/ScaleSim ; https://github.com/Adapton/adapton.rust ; https://github.com/ROSS-org/ROSS ; https://github.com/ROOT-Sim/core ; https://immerjs.github.io/immer/docs/pitfalls/ ; https://ptolemy.berkeley.edu/publications/papers/06/incrementalCheckpointing_WSC06/index.htm ; https://github.com/DEShawResearch/random123 ; https://github.com/INFORMSJoC/2022.0011 ; https://github.com/st-tech/zr-obp ; https://github.com/google-research/deep_ope ; https://github.com/SALib/SALib . 위 테스트는 제안이며 실행 결과가 아니다.

### 8.4 추적 자료의 권장 스키마

한 개 실험 arm의 manifest:

    run_id, board_id, engine_commit, policy_version, parameter_id,
    parameter_old, parameter_new, seed, input_revision, horizon_ticks,
    tick_seconds, rng_mapping_version, tie_order_version,
    baseline_hash, checkpoint_tick, checkpoint_schema_version,
    reference_mode, host/runtime_version, resource_limit

이벤트 record:

    event_id, logical_tick, tie_order, event_kind,
    actor_id, parent_event_ids, rng_semantic_keys,
    reads(entity_id, field, version, value_or_hash),
    writes(entity_id, field, old_version, new_version),
    emitted_event_ids, cancelled_event_ids,
    action, legal_candidate_set, direct_parameter_reads,
    ledger_delta_by_component, output_digest

최종 비교 record:

    cold_run_id, optimized_run_id, first_effect_tick,
    equal_event_trace, equal_future_state, equal_ledger_components,
    equal_otif_numerator, equal_otif_denominator,
    equal_violation_ids, equal_blocked_order_ids,
    reprocessed_old_events, new_events, cancelled_events,
    cold_ms, baseline_recording_ms, detection_ms, restore_ms,
    differential_ms, comparison_ms, peak_memory_bytes,
    pass_or_fail, first_mismatch_field

권장사항: 전체 값/트레이스의 재검사가 가능한 작은 fixture와 실제 판의 hash+실제 불일치 확장 기록을 구분한다. 로그에 없는 읽기를 자동 검출할 수 있는 instrumented mode와 cold reference는 독립적으로 유지한다. 근거: ScaleSim 이벤트 입출력 https://github.com/masatoshihanai/ScaleSim/blob/614869fe9ff2092e6c1f219cbcf44391118517d5/traffic/README.md ; RNG의 키 기반 구현 https://github.com/DEShawResearch/random123 ; 상태 복원 위험 https://eclipse.dev/sumo/docs/Simulation/SaveAndLoad.html .

### 8.5 실제 speed-up의 측정 및 손익분기

이하 식은 프로젝트 적용을 위한 회계 정의다. 기존 논문의 reprocessing rate 논의 근거: https://doi.org/10.1145/3301499 .

기준 cold 실행 시간 T_0, 계측·체크포인트 기록을 포함한 기준 실행 T_rec, 변경안 k의 cold 시간 T_full,k, 차분 검출·복원·처리·검증 시간 T_det,k, T_restore,k, T_diff,k, T_verify,k. K개의 변경안 평가 전체의 비용:

$$
T_{\rm cold,total}=T_0+\sum_{k=1}^{K}T_{{\rm full},k},
$$

$$
T_{\rm reuse,total}=T_{\rm rec}+\sum_{k=1}^{K}(T_{{\rm det},k}+T_{{\rm restore},k}+T_{{\rm diff},k}+T_{{\rm verify},k}),
$$

$$
S_{\rm campaign}=T_{\rm cold,total}/T_{\rm reuse,total}.
$$

기준판을 이미 확보한 경우 incremental query latency와 캠페인 총 시간을 둘 다 보고한다. 추가 baseline 기록 비용을 숨기지 않고, baseline cold 시간과 다수 변경안의 cold 시간도 같은 하드웨어/런타임 조건에서 측정한다. 메모리 peak, checkpoint 저장 바이트, GC, 로그 입출력 및 병렬 처리 resource 수를 별도 표에 기록한다.

$$
d=\tau/H,\quad r_{\rm old}=N_{\rm invalidated\ old}/N_{\rm baseline},\quad
r_{\rm work}=(N_{\rm reexecuted}+N_{\rm new})/N_{\rm baseline}.
$$

τ는 최초 실제 효과 tick, N_baseline은 해당 기준판의 기준 이벤트 수, N_invalidated old는 무효화된 기존 이벤트 수, N_reexecuted는 실제 재실행한 이벤트 수(반복 재실행도 계산), N_new는 새 이벤트 실행 수다. r_work는 1을 넘을 수 있으며 취소, rollback 및 검사 비용을 별도 계측한다. local/global 분류를 event count 하나에 의존하지 않고, 예를 들어 참조한 도크·차량·재고 field 수, 강결합 자원, 실제 CPU/메모리 시간을 기록한다.

중도 full fallback 시간은 0으로 계산하지 않는다. 이미 실행한 탐지/차분 비용을 포함해 T_fallback과 합계로 보고한다. 정확성이 일치하지 않은 최적화 결과의 빠른 속도는 채택하지 않는다.

### 8.6 통계 판정 및 보고서

각 판·시드 s의 paired difference:

$$
\Delta_s=C_{v,s}-C_{b,s},\qquad \bar\Delta=\frac{1}{n}\sum_s\Delta_s,\qquad
SE(\bar\Delta)=\frac{s_\Delta}{\sqrt n}.
$$

s_Δ는 서로 독립인 seed pair의 sample standard deviation. 공통 난수는 각 pair 내부에서만 연결한다. 통계 구간과 상대비용·정시율 판정은 기존 판단 계약에 맞추며 exact partial 결과의 품질을 통계 허용오차로 대신하지 않는다. 구현 정확성은 각 run의 oracle과 동일한 상태·이벤트·장부를 요구하고, 정책의 우열은 별도 paired 통계 비교다. 근거: https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1145/3301499 .

속도·정확성·결정 품질은 별도의 열로 두어 섞지 않는다. 예컨대 approximate screen이 100배 빠르더라도 잘못된 최종 채택이 1건이면 hard constraint 판단에는 사용하지 않는다(프로젝트 판단 규칙 제안).

## 9. 약 55개 레버에 적용할 실증 기반 분류 규칙

기존 Q02의 이론적 분류를 반복하는 대신 **공개 자산을 활용한 테스트 통과 증거**를 분류의 입장권으로 사용한다. 분류는 레버 이름에 영구 부착하지 않고 (lever, old→new, board, seed, horizon, engine version)의 범위를 포함한다. 같은 레버라도 임계값을 넘거나 자원 풀이 달라지면 다른 class가 될 수 있다.

| 분류 | 필요한 재현 시험 및 증명 자료 | 허용 평가 | 미충족 시 |
|---|---|---|---|
| P0 재가격 | T01; 해당 단가가 future-driving state/정책/제약에 영향을 주지 않고 장부 충분통계가 있음 | 저장된 통계로 정확히 재계산 | P1 이상으로 |
| P1 전구간 무차이 | T00/T02/T04/T10; 직접 효과, 정책 상태, 전체 결정, 큐/RNG/장부 차이가 없음 | 해당 시드·지평에서 기준판 재사용 | 최초 실제 효과를 찾음 |
| P2 prefix 재사용 | T03/T07/T08/T09; τ 이전 상태 동등성 및 checkpoint 완전성 | τ 이전의 최근 checkpoint부터 변경 suffix 정확 실행 | P4 |
| P3 sparse differential | A1 ring/PHOLD 및 T05/T08/T11/T12 통과; 입력 의존성이 완전하고 생성·취소·동시 이벤트 처리 검증; 실제 비용상 이익 | 사건/자원 단위의 정확한 재처리 | P4 또는 P2 |
| P4 global / unknown | T06과 실제 판에서 넓은 전파, 불완전한 계측·지원되지 않는 직접효과 또는 손익분기 미충족 | 전체 paired rerun(또는 검증된 prefix) | 이 분류는 정상적인 fallback |
| S1 민감도/메타모델 | SAN IPA 비교 및 T14, 별도 holdout의 순위 오류·실패 사례 평가 | 우선순위 screen만; 채택에는 P0–P4 정확 평가 | screen 제거 |
| S2 로그 기반 추정 | Open Bandit/Deep OPE 및 T13; known propensity, target support, 적절한 상태/보상 정의, holdout | 정책 기대값 추정; hard constraint 채택에는 금지 | OPE 거부/추가 탐색 로그 |

근거: https://github.com/masatoshihanai/ScaleSim ; https://doi.org/10.1145/3301499 ; https://eclipse.dev/sumo/docs/Simulation/SaveAndLoad.html ; https://github.com/DEShawResearch/random123 ; https://simopt.readthedocs.io/en/latest/models/san.html ; https://github.com/SALib/SALib ; https://github.com/st-tech/zr-obp ; https://proceedings.mlr.press/v48/jiang16.html .

판정 순서:

1. 파라미터의 모든 read site와 영향 경로를 기록한다. 비용률도 배차 점수, 예산, 중단 규칙에 사용되면 P0에서 탈락한다.
2. 정해진 변화 범위에서 직접 state/timestamp/RNG/ledger effect와 실제 action 차이를 모두 탐색한다. 발견된 첫 효과를 τ로 기록한다. 차이가 없음을 증명한 범위는 해당 실행으로 한정한다.
3. τ 이전에 완전한 checkpoint가 있으면 P2가 기본 실행 경로다.
4. early divergence가 반복되면서도 국소 causal cone이 남는 레버군이 있는지 프로파일링한다. P3는 공개 원본 예제와 자체 gate에서 oracle 동일성을 통과한 경우에만 개발한다.
5. P3에 실제로 이익이 있는지 캠페인 총시간 및 중도 fallback 포함 비용을 비교한다. r 또는 d의 임의 임계값을 표준처럼 채택하지 않는다. 반복 측정한 실제 시간으로 선택한다.
6. 비결정성, 숨은 읽기, 불충분한 checkpoint 또는 미검증 경계가 있으면 P4로 보낸다. approximate 평가를 P4의 정확성 대체물로 사용하지 않는다.
7. S1/S2는 레버 후보 정렬 전용이다. hard constraint 및 최종 경제 판단에 필요한 원래 변경판 결과는 exact 경로를 통해 얻는다.

레버 55개 각각에 (read site 목록, 최초 직접효과, 관련 자원 유형, 외생 난수 종류, 분류 증거 run IDs, 실패 테스트 IDs, 분류 적용 범위, T_full, T_opt, peak bytes, exact oracle result) 열을 둔다. 사람에 의한 예상 분류와 실제 측정 분류를 구분한다. 전체 레버 목록 및 코드 read-site가 이번 조사에 제공되지 않았으므로 실제 몇 개가 P0–P4에 속하는지: not found. 숫자를 만들어 채우지 않는다.

## 10. 검증 성공 조건, 미확보 사항 및 다음 구현 범위

본 조사에서 확립된 것은 공개 패키지의 존재·문서·라이선스 표기·확인 가능한 데이터의 크기·코드에서 직접 읽은 제한과 원 논문의 특정 결과다. 통계적 추정으로 정확한 경로를 대체할 수 있다는 주장, 공개 DT가 자동으로 부분 재실행 가능 레버를 분류한다는 주장, PHOLD/교통의 큰 속도 배수가 자동차 공장에 그대로 적용된다는 주장은 확립되지 않았다.

재현 패키지의 가치는 우선 독립적인 실패 사례를 제공한다는 것이다. ScaleSim의 테스트 미완성, SUMO의 RNG 미저장, ROOT-Sim의 롤백 관련 수정 이력은 모두 실제 문서나 코드 근거가 있다. https://github.com/masatoshihanai/ScaleSim/blob/614869fe9ff2092e6c1f219cbcf44391118517d5/test/large/phold/phold_test.cc ; https://github.com/masatoshihanai/ScaleSim/blob/614869fe9ff2092e6c1f219cbcf44391118517d5/test/large/trafficsim/trafficsim_app_test.cc ; https://eclipse.dev/sumo/docs/Simulation/SaveAndLoad.html ; https://github.com/ROOT-Sim/core/releases .

미확보(not found): 도쿄 논문의 전체 원시 입력/출력 및 완전한 재현 VM; Hybinette DPAT 및 Ferenci ATM의 완전 공개 패키지; 공장별 실제 내부 paired dispatch logs; 전 55개 레버의 실제 분류; 자동차 물류 DES에 보편적인 차분 성능 손익분기; 실제 본 프로젝트 speed-up; 다수 연구의 원시 수행시간 및 정확한 라이선스/크기(각 항목 표 참조). 이 보고서에서 실행·측정은 하지 않았으므로 향상률을 새 결과로 제시하지 않는다.

구현 의사결정 제안은 두 단계다. 첫째, 기존 checkpoint/COW/decision-diff를 그대로 유지하고 replay correctness, direct effect, RNG key, event ordering, 기록 overhead 시험부터 한다. 둘째, 실제 판에서 early but sparse 레버가 충분히 발견될 때만 ScaleSim의 event-level 차분과 dependency invalidation을 이식할지 결정한다. 그렇지 않다면 P2/P4를 유지하고 SALib 선별을 보조적으로 사용한다. 논문 코드를 무조건 탑재하지 않는 것은 복원 의미·라이선스·버전과 현재 엔진의 차이를 고려한 조사자 제안이다.

## 11. 이 관점이 우리 사례의 결정을 바꾸는 점 → 출처

| 우리 사례의 결정 변화 | 직접 근거 URL |
|---|---|
| 차분 엔진을 새로 설계하기 전에 ScaleSim ring/PHOLD의 add/delete/change를 cold와 대조하고, 미완성 테스트를 자체 oracle로 보강한다. | https://github.com/masatoshihanai/ScaleSim ; https://github.com/masatoshihanai/ScaleSim/blob/614869fe9ff2092e6c1f219cbcf44391118517d5/test/large/phold/phold_test.cc ; https://doi.org/10.1145/3301499 |
| state save/restore의 정확성은 RNG, 미래 이벤트, 동시 순서, alias와 내부 상태까지 포함하여 시험한다. | https://eclipse.dev/sumo/docs/Simulation/SaveAndLoad.html ; https://github.com/ROOT-Sim/core/releases ; https://immerjs.github.io/immer/docs/pitfalls/ |
| 같은 master seed 대신 외생 발생의 의미를 유지하는 난수 키/stream 규약을 검증한다. | https://github.com/DEShawResearch/random123 ; https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.1287/mnsc.38.6.884 |
| local/global 전파를 공개 PHOLD와 동적 차량 경로 데이터로 시험하고 우리 다부품 gate·도크·법규 fixture를 추가한다. | https://github.com/ROSS-org/ROSS-Models ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://github.com/usnistgov/simprocesd |
| 제조 DT 예제를 공장/물류 결합 시험에 쓰되 공개 DT의 존재로 exactness를 인증하지 않는다. | https://github.com/OpenFactoryTwin/ofact ; https://www.nist.gov/publications/use-case-scenarios-digital-twin-implementation-based-iso-23247 ; https://doi.org/10.1016/j.ijpe.2026.109912 |
| 55개 레버는 SALib/SimOpt로 선별할 수 있으나 정확 평가와는 별도 열에 둔다. | https://github.com/SALib/SALib ; https://github.com/INFORMSJoC/2022.0011 |
| 결정론적 로그의 OPE는 지원 범위 실패를 먼저 판정하고 법규·작지의 pathwise 채택 근거로 쓰지 않는다. | https://github.com/st-tech/zr-obp ; https://github.com/google-research/deep_ope ; https://proceedings.mlr.press/v48/jiang16.html |
| 재사용 speed-up은 baseline 기록, 검출·복원, 차분, fallback, 검증을 모두 포함해 자체 paired cold oracle과 측정한다. 외부 속도 배수의 전용은 금지한다. | https://research.ibm.com/publications/exact-differential-large-scale-traffic-simulation ; https://doi.org/10.1145/3301499 |
