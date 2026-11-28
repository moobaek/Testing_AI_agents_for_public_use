---
id: X021-webgpt-data
question_id: X021
domain: dispatch-loading
source: webgpt-data
title: 과부하에서의 수락 약속과 납기 여유
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #21 — 이미 지킬 수 없는 약속과 구할 수 있는 작지를 구분하되 미납을 숨겨 정시율을 올리는 편법을 막아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X021 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X021 연구 보고서 — 정시 약정과 과부하 구제를 검증하는 재사용 가능 정답지

조사일: 2026-11-28. 관점: 공개 데이터, 벤치마크, 오픈소스, 재현 패키지, 경쟁대회 및 적대적 입력. 원칙: 외부 수요를 삭제하지 않는 내부 운송 약정. 연구 질문의 일반론은 기존 보고서에서 다루었으므로 여기서는 무엇을 내려받아 무엇과 비교하고, 어떤 실패를 검출할 수 있는지에 집중한다.

## 0. 결론 및 도입 순서

**공개된 단일 정답 데이터셋으로 TAKT의 과부하 약정 정책을 검증할 수는 없다. 서로 다른 검증 경계를 가진 자료를 조합하고, 독립적인 소형 exact oracle과 전량 보존 장부 검사를 추가해야 한다.**

이번 검색에서 가장 유용한 신규 자료는 다음과 같다.

1. **TU Delft OAS 재현 패키지**: release, soft due, hard deadline, sequence-dependent setup 및 rejection 비용을 가진 단일 기계 사례와 exact solver. 특히 저자가 논문의 식 2를 정정해 놓았으므로 여행시간을 셋업시간으로 매핑할 때 정정된 구현을 사용해야 한다. https://github.com/AlgTUDelft/Decision-Diagrams-for-Single-Machine-Scheduling
2. **EURO Meets NeurIPS 2022 및 DDWP 재현 코드**: 의사결정 시점의 정보만 노출하고 dispatch/postpone을 분리하는 구체적 환경과 평가 프로토콜. 단 대회는 차량 수를 실질적으로 제한하지 않고 개별적으로 불가능한 요청을 표본 생성 때 걸러낸다. 그래서 그대로는 차량 부족이나 원래 수요의 숨은 거절을 검증할 수 없다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py ; https://github.com/ortec/euro-neurips-vrp-2022/blob/main/index.html ; https://github.com/leonlan/dynamic-dispatch-waves
3. **Jeong–Chae DPDP 공개 자료**: 한국 연구진의 동적 픽업·배송 요청 시계열, 시나리오당 360건, CC BY 4.0. 단 원래 알고리즘이 만든 차량 상태를 새 알고리즘에 전달하면 내생 상태를 혼용하므로 요청 스트림만 분리한다. https://data.mendeley.com/datasets/5h526jk8j9/1
4. **3L-PDP 및 3L-CVRP 실험 데이터**: 화물의 배치·배송 순서·재적재 금지 검사, 실제 박스 배치 좌표를 가진 공개 해. 납기·적재량 합계만으로는 검증할 수 없는 별도의 물리 제약을 테스트한다. https://www.mansci.ovgu.de/en/-richtung-desc-sortierung-type-p-532.html ; https://data.mendeley.com/datasets/zgpr62n6gj/3
5. **PyJobShop, RinSim, SimSo**: 각각 다단계 자원 오라클, 동적 물류 이벤트 실행기, 선점 온라인 스케줄링 대조군이다. 서로의 물리/이론 영역을 넘겨 적용하지 않는다. https://github.com/PyJobShop/PyJobShop ; https://rinsim.rinde.nl/ ; https://github.com/MaximeCheramy/simso

[자체 계산] 기존 보고서의 단일 서비스 길이 모형을 복제하지 않고, 적재→이동→하역→빈 복귀와 외부 생산 완료를 분리한 3개 과부하 입력을 만들었다. Python 표준 라이브러리로 전 순열·차량쌍 할당을 실제 계산했다. 최대 정시 집합은 각각 3/4, 2/3, 2/3이다. 첫 사례에서 EDF/원시 LSF는 1/4, 명시적 정시 집합 선택은 3/4이며, 완전 종결 후 모형 장부 87→69로 감소한다. 하지만 같은 정책에서 지각할 A를 영구 미서비스하면 장부가 56으로 더 낮아진다. 이 가짜 개선은 미종결 검사를 통해 반증된다. 또한 두 트랙터만 또는 두 트레일러만으로는 최대 정시 수가 3이고 두 종류 모두 2개일 때만 4가 된다. 이 숫자는 TAKT 현장 결과가 아니라 §7–8의 자체 fixture 결과이다.

[not found] 동일한 자동차 BOM, 실제 트랙터·트레일러·화물 상태, 전 정류장 법규와 적재 형상, 공장 정지 및 종결 지각 장부, 다일 호라이즌, 외부 수요 보존, 온라인 약정, 검증된 최적 정시 집합을 모두 포함하는 공개 패키지. BMW/Škoda/Toyota/Hyundai의 해당 실제 주문·배차 원시자료, 검증된 현장 slack 임계치, 게임 엔진의 직접 실행 결과도 not found.

## 1. 범위, 중복 제거, 자료 등급 및 검색 한계

기존 원문을 GitHub master에서 먼저 읽었다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X021/webgpt.md (열람 당시 blob fc6cb4f7c1eb4456c189260539708253108d4e2f). 이미 Chen/Eberle/Koren의 이론, Drexl, ICAPS DPDP, Li–Lim, OR-Tools, 유한 호라이즌 단일 서버 반례, 법규를 다루고 있으므로 신규 자료를 우선한다. 지정 DOI는 결과 비교 기준이므로 다시 확인하되 상세 문헌 요약을 반복하지 않는다.

프로젝트 입력: 내부 00-PROJECT-BRIEF.md(2026-11-28, 잠정), Leipzig 30초/틱, H=24,780틱, 외부 작지의 release/due/수량/BOM, 공장 정지 비용, 종결 시 지각 비용, 차량·재고 등 원 장부, 같은 시드의 짝 실험 및 기존 법적 제약. 공개 URL: not found. 본 보고서의 소형 fixture는 H=24틱 등 명시한 합성 조건이며 실제 비용 단가나 공장 데이터를 주장하지 않는다.

검색은 일반 채팅의 웹 검색과 GitHub 플러그인으로 수행하였다. 키워드: online throughput commitment artifact, scheduling admission rejection OAS dataset, dynamic dispatch waves reproduction, dynamic pickup delivery benchmark, trailer routing data, 3D loading reloading ban, SimSo, RinSim, exact scheduling experiments. 출판사 HTML, 저자 저장소 README와 환경 코드, 공식 데이터 등록 페이지를 확인했다. 다운로드 링크가 있다고 ZIP 전체를 내려받아 실행했다는 의미는 아니다. 외부 패키지 실제 설치·실행, 모든 파일 수와 checksum의 독립 확인, 라이선스의 법률 해석: not found. 자체 fixture만 직접 실행했다. SIAM 원문은 초록만 접근 가능했다. 일부 대학/저장소 페이지는 검색 색인만 확보되고 직접 열람에서 cache miss가 발생했으며 해당 자료의 확인 수준을 별도 표시했다.

| 등급 | 의미 |
|---|---|
| 확립 | 원 논문 정리 또는 공식 코드/데이터 명세에서 명시된 내용. 해당 모델 안에서만 성립 |
| 구현 관행 | 공개 패키지에서 확인되는 재현 방법. 산업 전체의 관행이라는 의미 아님 |
| 확인된 결함 | 저자 정정, 소스의 명시적인 필터/제약, 검증된 재현 한계 |
| 제안/자체 계산 | TAKT용 변환, 수학적 자체 도출, fixture 및 그 실행 결과 |
| not found | 검색 범위에서 원자료, 라이선스, 규모, 오류 보고 또는 실행 결과를 확인하지 못함 |

공개 열람 가능, 오픈소스, 공개 연구 데이터, 상용 제품에 재배포 가능은 별개이다. 특히 코드와 데이터 라이선스를 분리하고 원자료별 권리 및 파생 데이터의 사용 범위를 확인한 뒤 반입한다. 라이선스 판단 기준: https://opensource.org/osd ; https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc/4.0/ . 명시적 권리가 확인되지 않은 자료는 내부에서 링크로 관리하고 복제·재배포 승인 전 소스에 합치지 않는다. 본 문서에는 외부 데이터 파일 자체를 복제하지 않는다.

## 2. 자료 카드: 온라인 약정·수락·스케줄링

### D01. TU Delft Decision Diagrams — 기존 일반 조사에 없는 최우선 exact reference

- 저자/출판: Mathijs de Weerdt, Robert Baart, Lei He (2021), European Journal of Operational Research 291(2), 629–639, *Single-machine scheduling with release times, deadlines, setup times, and rejection*. https://doi.org/10.1016/j.ejor.2020.09.042 ; 공개 대학 원문 https://repository.tudelft.nl/record/uuid%3A6043a4e4-6bbb-43ce-add7-86c226ab3f73
- 획득: https://github.com/AlgTUDelft/Decision-Diagrams-for-Single-Machine-Scheduling 에서 clone/Download ZIP. README의 Dataset_OAS 압축을 풀고 Python >=3.6에서 EM.py의 실험 설정을 선택한다. EM.py(exact), FPTAS.py(근사), Balas.py(이웃 탐색), 일부 최적해, 기존 OAS 및 두 추가 데이터셋을 제공한다고 저자가 명시한다. 상류 출처는 Ceyda Oğuz, F. Sibel Salman, Zehra Bilgintürk Yalçın (2010), International Journal of Production Economics 125(1), 200–211, https://doi.org/10.1016/j.ijpe.2010.02.002 .
- 규모: EJOR 논문 §6.1 표준 OAS는 10–100개 작업 규모. 원 Oğuz 논문의 계산 실험은 최대 300개 작업까지의 휴리스틱을 포함하고 MILP 최적 해결은 15개까지 보고한다(실험 결과이지 복잡도 한계가 아님). 전체 ZIP 용량, 파일 개수 및 두 파생 집합별 정확한 개수: not found. https://www.sciencedirect.com/science/article/pii/S0377221720308468 ; https://doi.org/10.1016%2Fj.ejor.2020.09.042 ; https://ideas.repec.org/a/eee/proeco/v125y2010i1p200-211.html
- 라이선스: 대학 출판본은 CC BY로 표기된다. 코드/원 OAS 및 파생 데이터의 명시적 라이선스는 확인하지 못했다(not found). 공개 저장소임을 근거로 MIT라고 가정하지 않는다. https://research.tudelft.nl/en/publications/single-machine-scheduling-with-release-times-deadlines-setup-time/ ; https://github.com/AlgTUDelft/Decision-Diagrams-for-Single-Machine-Scheduling
- 검증 가능: 시퀀스 의존 이동시간·셋업으로 인한 정시 충돌, exact/heuristic 차이, 여러 작업 창의 중첩 폭에 따른 계산량, 가중 지각 및 수락 의사결정. 수식과 목적은 다음 절.
- 검증 불가: 온라인 정보 제약, 실제 shared truck/tractor/trailer 및 픽업·배송 화물 이동, 공장 BOM. OAS의 거절은 실제 작업을 하지 않을 수 있는 모델이므로 외부 작지 삭제 금지인 TAKT 원 평가와 다른 대안이다.
- **확인된 결함**: README에서 논문 식 (2)에 삼각부등식 가정이 섞였다고 저자가 명시한다. X_k가 들어간 줄에서 +s_kj 항을 제거한 비삼각부등식 구현이 모든 인스턴스에 대한 올바른 변형이라고 설명한다. 따라서 원 논문 식을 그대로 이식하지 않고 EM.py의 해당 변형과 작은 전수 탐색을 비교한다. 우회·상하차·경로 의존 이동처럼 셋업시간이 단순 거리 삼각부등식을 따르지 않는 사례에서 특히 중요하다. https://github.com/AlgTUDelft/Decision-Diagrams-for-Single-Machine-Scheduling
- **또 다른 선택 편향**: 표준 생성 절차는 release와 due의 조합이 불가능한 작업을 제거한다고 §6.1에 설명되어 있다. 이 자료는 작업 창 중첩을 검사하기에는 좋지만 불가능 외부 수요를 보존하는 검증에는 그 필터를 제거한 별도 fixture가 필요하다. 표준 원본과 TAKT 변환본은 이름·hash·정답을 구별한다. https://doi.org/10.1016%2Fj.ejor.2020.09.042

### D02. PyJobShop 및 Experiments — 다단계 자원 oracle

- 저자: Leon Lan, Joost Berkhout (2025), *PyJobShop: Solving scheduling problems with constraint programming in Python*, arXiv:2502.13483 (확인된 판은 프리프린트, 최종 저널 정보 not found). https://arxiv.org/abs/2502.13483
- 획득/라이선스: https://github.com/PyJobShop/PyJobShop (MIT); pip install pyjobshop; 문서 https://pyjobshop.org/stable/ . 패키지의 PyPI 페이지는 Python >=3.10으로 표시한다. https://pypi.org/project/pyjobshop/
- 규모/재현 패키지: 논문은 9,000개 초과 제조·프로젝트 스케줄링 인스턴스로 실험했다고 명시한다. https://arxiv.org/abs/2502.13483 . https://github.com/PyJobShop/Experiments 에 instances, bks, results.csv, 분석 및 benchmark 스크립트, 특정 커밋 3ad1a02에 대한 의존성 고정 설명이 있다. 실험 저장소 코드는 MIT 표기(https://github.com/PyJobShop); 각 원 벤치마크 자료의 개별 사용권 및 결과 ZIP의 라이선스 표시는 not found. 원 결과 ZIP 258.1 MB, md5 d8aa59e91607bece4c22e0fc48cf60f5: https://zenodo.org/records/14882989 . 결과 파일 전체 다운로드 및 해 재검산은 하지 않았다.
- 기능/검증: 단일·병렬 기계, job shop, renewable/consumable resource, release, hard deadline, soft due date, precedence, optional task, blocking, breaks, sequence-dependent setup, tardy job count 및 total tardiness. CP-SAT 또는 IBM CP Optimizer 사용. https://github.com/PyJobShop/PyJobShop ; https://pyjobshop.org/stable/examples/optional_tasks.html
- 재현 예: 저자 Experiments README에 나온 방식으로 uv sync, 이어서 uv run benchmark.py data/instances/FJSP/*.txt --problem_variant FJSP --solver ortools --time_limit 10 --num_workers_per_instance 8 --display. 전체 실험에는 CP Optimizer 설치 요구도 안내되어 있어 상용 의존성·라이선스를 확인해야 한다. https://github.com/PyJobShop/Experiments . 우리 fixture는 CP-SAT만 사용한 독립 모델을 우선한다. 실제 설치 성공: not found.
- 적용: 차량·트레일러·도크를 각각 exclusive/capacity resource로, 운송·생산 단계를 precedence로 모델링. 외부 작업의 정시 indicator만 optional하고 후행 실제 작업은 필수로 둔다. 차량이 위치를 바꾸는 경로와 트레일러 연결, 축하중, 법적 누계는 별도 모델 없이는 표현되지 않는다. 9,000+ 일반 벤치마크를 통과한다고 물류 약정이 검증되지는 않는다.
- 알려진 한계: 실험 저장소는 과거 버전에 고정되고 현재 API의 선택/휴식 기능과 차이가 있을 수 있다. BKS는 최적 증명과 다르며, solver timeout은 infeasible이 아니다. 논문은 자원/문제별 두 solver 성능 차이를 보고한다. 현행 버전의 X021 관련 알려진 구체 버그: not found. https://github.com/PyJobShop/Experiments ; https://arxiv.org/abs/2502.13483 ; https://github.com/PyJobShop/PyJobShop/releases

### D03. SimSo — 선점 EDF 등 이론 대조용

- 저자: Maxime Chéramy, Pierre-Emmanuel Hladik, Anne-Marie Déplanche (2014), WATERS, *SimSo: A Simulation Tool to Evaluate Real-Time Multiprocessor Scheduling Algorithms*. https://github.com/MaximeCheramy/simso
- 획득: git clone https://github.com/MaximeCheramy/simso 또는 pip install simso. 소스 README 기준 25개 이상 scheduler를 구현했다. 라이선스 CeCILL(GPL-compatible로 소개), https://maximecheramy.github.io/simso/licenses.html . 규모: scheduler 수 외에 고정된 약정 adversarial instance 수 및 검증된 최적해 수 not found.
- 검증 가능: 실시간 멀티프로세서 선점 시뮬레이션, 스케줄러 호출과 context switch overhead, EDF 대조, 시각별 release·deadline을 이용한 별도 CPU 작업 실험. 독립 단일 서버/병렬 서버 논문을 재현할 때만 사용한다. 구체적인 Chen 2020 또는 Eberle 2020 약정 구현을 기본 포함한다는 근거: not found. https://github.com/MaximeCheramy/simso
- 알려진 재현 위험: setup.py는 SimPy==2.3.1, numpy>=1.6을 요구하고 PyPI 배포 정보는 2016년 release를 표시한다. GUI 안내에는 PyQt4가 등장한다. 현재 파이썬에 설치가 안 된다고 단정하지는 않지만 별도 격리 환경이 필요하다. https://github.com/MaximeCheramy/simso/blob/master/setup.py ; https://pypi.org/project/simso/
- 검증 불가: 화물의 부분 진행 중 물리적 비선점, 위치·도크·운전자·트레일러, BOM 및 원 비용. 선점으로 처리량이 올라가도 본 물류 정책의 개선이 아니다.

### D04. 지정된 온라인 약정 논문 3건의 재현 상태 (이론 회귀 기준만)

| 논문/출판 | 얻는 방법 및 규모/권리 | 직접 확인된 보장과 테스트 역할 | 코드/고정 입력 및 결함 |
|---|---|---|---|
| Lin Chen, Franziska Eberle, Nicole Megow, Kevin Schewior, Cliff Stein (2020), Mathematical Programming 183, 215–247 | https://link.springer.com/article/10.1007/s10107-020-01469-2 전문 HTML/PDF, CC BY 4.0 | 단일 선점 서버 비가중: 무약정 O(1/ε), 시작 약정 O(1/ε²), δ 약정 O(ε/((ε−δ)δ²)). §6 가중 lower bound 및 즉시 약정 반례를 생성기 회귀 기준으로 사용 | 공식 실행 코드, 데이터 ZIP, 인스턴스 수: not found. 비선점 물류로의 전이는 보장되지 않음 |
| Franziska Eberle, Nicole Megow, Kevin Schewior (2020), ESA 2020, LIPIcs 173, 41:1–15 | https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 ; 15쪽, 0.58 MB, CC BY 3.0 | 비가중 선점 m대에서 시작 약정 Θ(1/ε), δ 약정 O(1/(ε−δ)); 즉시 약정은 무제한(랜덤화까지)이라는 문헌 결과 | 공식 알고리즘 실행 패키지, 고정 시드 instance/정답 ZIP: not found |
| Gilad Koren, Dennis Shasha (1995), SIAM Journal on Computing 24(2), 318–339, D-over | https://epubs.siam.org/doi/10.1137/S0097539792236882 ; 초록 열람, 전문 구독 제한 | 과부하 단일 CPU의 경쟁적 알고리즘, EDF의 과부하 취약성을 구분. 저널 초록에서 최적 경쟁비라는 의미 확인 | 최종 본문의 수치·코드·라이선스·고정 데이터 독립 확인 not found. 기존 조사와 대조하되 초록에서 얻을 수 없는 비율을 재추정하지 않음 |

경쟁비 방향은 OPT(I)/ALG(I) (값을 최대화; ALG=0, OPT>0이면 무한)이다. ε,δ는 처리시간에 대한 무차원 여유 비율이며 δ<ε. 가중치는 실제 정지 비용과 동일하지 않다. Chen et al. Theorem 7은 임의 작업 가중치의 δ-약정에 대해 δ>0, δ≤ε<1+δ에서 결정적 bounded competitive ratio가 없다고 명시한다. 모든 ε 범위의 임의 가중 문제로 확대하지 않는다. 위 표의 O는 점근 상한이며 단위 비용이나 실제 배송 처리량 숫자가 아니다. https://link.springer.com/article/10.1007/s10107-020-01469-2 ; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41

[제안] 원 논문의 알고리즘을 다시 구현한다면 논문 섹션·기호 매핑과 종료 조건을 기록하고 §7의 비선점 테스트와는 다른 선점 모드로 실행한다. 공식 재현 패키지를 발견하지 못했으므로 자체 구현은 논문 저자의 코드로 표기하지 않는다.

## 3. 자료 카드: 동적 배차 및 대회

### D05. EURO Meets NeurIPS 2022 — 독립 controller, must-go와 postpone

저자: Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho (2022), Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220, 35–49. https://proceedings.mlr.press/v220/kool23a.html

- 획득: https://github.com/ortec/euro-neurips-vrp-2022-quickstart (main). instances, controller.py, environment.py, solver.py, tools.py, baseline HGS-VRPTW, 결과·논문·발표 자료. README의 설치 절차는 Python 3.8+ 및 C++ 빌드 도구를 요구한다. 예제 명령: python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh . 동일 인스턴스 seed를 --instance_seed로 고정하고 --static 대조를 실행할 수 있다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart
- 라이선스: 코드 MIT, 데이터 CC BY-NC 4.0. 산업용 TAKT에 원 데이터 반입·재배포 권리를 자동 부여하지 않는다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://creativecommons.org/licenses/by-nc/4.0/
- 규모: 대회 논문은 50팀 초과 및 13주 제출 기간을 보고한다. 250개 학습용 정적 입력, 100개 결선용 입력, 200–880건 규모라는 후속 TU Delft 공개 연구의 데이터 설명이 검색되었다. 단 현재 공개 폴더의 실제 개수와 결선 파일 전부의 현존 여부는 직접 세지 못했으므로 후속 자료의 보고값으로만 기록한다. https://proceedings.mlr.press/v220/kool23a.html ; https://repository.tudelft.nl/file/File_35892690-e303-44df-a603-eca834df2c48 ; 공개 폴더 https://github.com/ortec/euro-neurips-vrp-2022-quickstart/tree/main/instances . 대회 자체는 종료되었으므로 현재 실시간 참가보다 로컬 재현에 사용한다. https://euro-neurips-vrp-2022.challenges.ortec.com/
- 원 문제: 동적 요청은 1시간 epoch, 그 시점에 출발할 것과 나중 epoch으로 미룰 것을 선택한다. 마지막 epoch에는 모두 must-go. 원 목적은 주행거리/순수 주행시간 최소화이며 대회 정의상 차량 수의 실질적 제한/목적은 없다. https://github.com/ortec/euro-neurips-vrp-2022/blob/main/index.html
- 검증 가능: 정보 공개 경계, controller와 알고리즘 분리, 정류장 시간창과 경로 feasibility, 동일 seed의 dispatch/postpone 비교, hindsight offline input 생성. 원 README는 reset()/step()의 반환값 외 환경 내부 속성 사용을 금지한다. 소스 get_hindsight_problem()은 종료 후만 호출되도록 assert하고 release time을 포함한다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py
- **코드에서 확인한 검증 범위 결함(의도된 설계, 버그라는 뜻 아님)**: environment.py의 요청 표본 생성은 고객/시간창/수요/서비스를 추출한 후, depot→고객 최조 도착과 서비스 후 depot 복귀가 창 안에 가능할 때만 request_id를 부여한다. 소스의 is_feasible 필터가 개별 불가능 사례를 제외한다. 아래는 의미를 요약한 자체 식:
  
  $$
  A_i^{\min}=\max(t_{\mathrm{plan}}+T_{0i},l_i),\quad
  A_i^{\min}\le h_i,\quad A_i^{\min}+u_i+T_{i0}\le h_0.
  $$
  
  시간 단위는 원본 instance와 환경의 동일 단위, T는 이동, u는 서비스, l/h는 시간창, 0은 depot. 실제 샘플링된 시간창·서비스 필드는 서로 독립 인덱스로 추출될 수 있다. 원코드 위치: https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py (Sample new data, Filter data that can no longer be delivered). 우리 경우 이 필터 앞의 원 요청을 기록하고 ID를 먼저 확정하는 변환이 필요하다. 단 대회 원본의 결과와 변환판 점수는 직접 비교하지 않는다.
- 검증 불가: 제조 공급망의 BOM, 유한 shared tractor/trailer, 자원 부족에서 최대 정시 cohort, 주문 종결 지각·공장 정지 비용, 실제 다일 운전자 휴식. must-go를 곧바로 feasible commitment로 부르면 안 된다.
- 알려진 실제 대회 코드 오류에 관한 독립 issue 재현: not found. 확인된 모델 필터와 자원 가정은 위와 같다.

### D06. Dynamic Dispatch Waves Problem (DDWP) / ICD — 공개 온라인 유보 알고리즘

Leon Lan, Jasper M. H. van Doorn, Niels A. Wouda, Arpan Rijal, Sandjai Bhulai (2024), Transportation Science 58(4), 726–740, *An Iterative Sample Scenario Approach for the Dynamic Dispatch Waves Problem*. https://doi.org/10.1287/trsc.2023.0111 ; https://arxiv.org/abs/2308.14476

- 획득/권리: https://github.com/leonlan/dynamic-dispatch-waves (MIT 코드). 저장소는 2024-03-19 archive/read-only. Python >=3.9, Poetry >=1.2, C++20, poetry install. dispatch window를 지원하는 PyVRP 별도 branch에 의존한다. 외부 benchmark 데이터는 각 원출처 라이선스를 별도로 적용(ORTEC는 CC BY-NC); 전체 인스턴스의 권리/수량을 동일 MIT로 간주하지 않는다. https://github.com/leonlan/dynamic-dispatch-waves ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart
- 규모: 원 README 예제는 8개 epoch, 각 75건의 기대 샘플, 2시간 창, seed 1; 실제 발생 건수와 완전히 같은 의미는 아니다. 전체 실험 instance 수 및 ZIP 규모 not found. 실행 예:
  
~~~sh
poetry run benchmark instances/hg/C1_10_1.txt \
  --env_seed 1 \
  --num_requests_per_epoch 75 75 75 75 75 75 75 75 \
  --sampling_method TW2 \
  --agent_config_loc configs/icd-hamming-distance.toml \
  --epoch_tlim 5 --strategy_tlim 3
~~~
  
  예제에서는 epoch 계산 예산 5초 중 선택 3초, 최종 경로 2초이다. https://github.com/leonlan/dynamic-dispatch-waves
- 알고리즘: 미래 요청을 추정한 여러 scenario를 풀고 dispatch/postpone/undecided로 분류하여 undecided 집합을 줄인다. threshold와 similarity 방식이 보고되어 있다. 논문의 목표는 전 요청의 정시 서비스를 보장하는 조건에서 routing cost를 줄이는 것이다. 대회에 대해서도 경쟁력 있는 결과를 보고했다. https://pubsonline.informs.org/doi/10.1287/trsc.2023.0111
- 검증 가능: 여유시간이 있을 때 기다려 배차를 묶는 가치, 추정 미래와 실제 미래의 정보 차단, 제한된 계산 예산에서 결정 품질. 저자의 실험 코드를 직접 사용할 수 있는 온라인 dispatch 알고리즘이라는 점이 D04 논문과 다르다.
- 검증 불가: 과부하의 최대 정시 수, 유한 트랙터·트레일러·도크, 늦게라도 반드시 배송할 제조 수요 및 원 장부. 샘플 시나리오를 실제 미래 난수열에서 가져오면 정보 누출이다.
- 알려진 위험: archived code와 커스텀 solver에 의존. 환경 변경에 따른 재현 여부, 독립 검증된 구현 오류 not found. 저자가 제공한 두 환경을 구별하고 기존 패키지 버전과 hardware·시간 예산을 기록해야 한다. https://github.com/leonlan/dynamic-dispatch-waves

### D07. Jeong–Chae DPDP — CC BY 4.0의 국내 공개 요청 스트림

Dongjin Jeong, Junjae Chae (2024), Mendeley Data V1, *Problem data for Dynamic Pickup and Delivery Problem(DPDP)*. https://data.mendeley.com/datasets/5h526jk8j9/1 ; DOI 10.17632/5h526jk8j9.1. 해당 데이터 연결 학술지 논문의 독립 식별: not found.

- 획득: 위 DOI의 Download All. 공개 등록상 CC BY 4.0. 데이터는 van Lon & Holvoet (2015)의 변형이며 Timely ratio / Dynamism / Rep 폴더로 나뉜다. replication 하나에 360개 요청(JSON). 전체 replication 개수, 총 파일/바이트 수 not found.
- 필드: currOrder(현재 주문), vehicleList, prevOrderList, vehicleScheduleList, vehicleLocation. 저자는 currOrder를 연구에 쓰도록 안내한다. timely는 요청 시점에 맞추기, within은 지정 시각까지 도착하기라는 서로 다른 시간 의미이다. dynamism 값이 0에 가까울수록 인접 주문 간격이 작은 설명이다. https://data.mendeley.com/datasets/5h526jk8j9/1
- 검증 가능: 공개 시간 순서·픽업/배송 스트림, 요청 도착률 변동, exact arrival와 by-deadline의 구분. 정책의 의사결정 입력은 currOrder만 사용하고 동일 외생 스트림을 각 팔에서 재생한다. 필요시 다른 필드로 원 저자 상태의 일관성을 따로 점검한다.
- 검증 불가: 원래 외부 공장 작지와 BOM 연결, 법규·트레일러, 각 시나리오의 정확한 최대 정시 cohort. 변환된 제조 마감은 합성이다.
- 알려진 결함/위험: 원 차량 경로·위치는 원 실행 정책에 종속된 내생 변수일 수 있으므로 이를 새 정책의 상태로 고정하면 물리적으로 잘못된 대조가 된다(자체 판단). timely 조건을 hard latest deadline으로 단순 치환하면 문제 변경이다. 데이터 오류 정오표나 독립 검증: not found. https://data.mendeley.com/datasets/5h526jk8j9/1

### D08. Kilby's dynamic VRP instances — 경량 동적 스트림

Michał Okulewicz (2021), Mendeley Data V5, DOI 10.17632/3fwc3twwn6.5. 22개 인스턴스(정적 Christofides, Taillard, Fisher 자료로부터 Kilby와 Montemanni가 생성), 좌표, 화물 수요 및 등장 시각. 저자 비교 논문: Okulewicz, Mańdziuk (2019), Swarm and Evolutionary Computation 48, 44–61, https://doi.org/10.1016/j.swevo.2019.03.008 . 데이터 https://data.mendeley.com/datasets/3fwc3twwn6/5 .

- 획득: Download All. CC BY 4.0 표기가 있는 버전(https://data.mendeley.com/datasets/3fwc3twwn6/4 ; V5 등록 페이지 https://data.mendeley.com/datasets/3fwc3twwn6/5). 버전별 차이와 원자료 별도 권리, ZIP 바이트 수: not found.
- 검증: 온라인 등장 스트림, dynamic cutoff 민감도, 차량 이동 경로. 자료에는 수동 cut-off 설정이 필요하며 흔히 사용된 값으로 0.5를 제시한다. 이것은 제조 현장의 경험 파라미터가 아니다.
- 불가/위험: 요청별 hard deadline과 픽업-배송 순서가 모두 있는 동일 원자료라는 증거 not found. 그런 필드는 별도 합성 변환이 필요하며 원 결과와 비교할 수 없다. cutoff를 다르게 설정하면 처음부터 알고 있던 정보가 달라져 정책 비교가 불공정해진다. 코드·독립 오류 보고 not found. https://data.mendeley.com/datasets/3fwc3twwn6/5

### D09. RinSim — 물류 전용 독립 실행기

Rinde R. S. van Lon, Tom Holvoet (2012), IEEE SASO, 231–232, *RinSim: a simulator for collective adaptive systems in transportation and logistics*. 공식 소개 https://rinsim.rinde.nl/about/ ; 코드/획득 https://rinsim.rinde.nl/ (Maven Central 또는 사이트의 GitHub 링크, Java). Apache 2.0; 저자는 재현성을 위해 버전을 지정하고 Zenodo archive를 참조할 것을 권한다.

- 기능: 동적/정적 PDP, 저장/불러오기 가능한 이벤트 시나리오, 중앙/분산 알고리즘, 요인 실험, 통계 수집, 확률분포 기반 시나리오 생성. https://rinsim.rinde.nl/
- 관련 공개 연구: van Lon, Holvoet (2015), *Towards systematic evaluation of multi-agent systems in large-scale and dynamic logistics*, Springer DOI https://doi.org/10.1007/978-3-319-25524-8_16 . 3개 수준씩의 dynamism, urgency, scale로 27개 scenario category를 생성한 저자 공개 본문이 검색된다. 전체 instance 수, 원 2015 데이터의 직접 다운로드 및 별도 라이선스: not found. 이 자료는 저자 코드와 해당 논문이 구체적으로 어떤 버전을 사용하는지부터 확인한다.
- 검증 가능: 외생 주문 생성과 정책 상태 분리, 조기/후기 release, 이벤트 리플레이, 온라인 경로 및 실험 설계. Jeong–Chae가 파생한 자료와 독립 fixture를 이 실행기에 맞추는 방안을 고려한다.
- 검증 불가: TAKT 고유 BOM/축하중/트레일러 교환/원 장부/법규가 기본 구현된다는 근거 not found. 실제 Java 환경 설치 및 현재 버전의 특정 알려진 오류도 not found. Apache 코드 라이선스는 모든 시나리오 데이터의 이용권과 동일하지 않다. https://rinsim.rinde.nl/about/

## 4. 자료 카드: 트랙터·트레일러·화물의 독립 및 매 정류장 재검증

이 부분은 정시 약정을 위한 물리 feasibility 계층에 한정한다. 3D 적재 최적화 자체의 전체 문헌조사는 하지 않는다.

### D10. 저자 제공 TTRP/STTRPSD 및 TTRPTW 참조

- Juan G. Villegas 저자 다운로드 페이지 https://juangvillegas.com/download/ 에 Chao (2002)의 truck/trailer routing test bed 및 satellite depot을 갖는 single truck/trailer routing 32개 인스턴스가 링크되어 있다. 논문: Villegas, Prins, Prodhon, Medaglia, Velasco (2011), Computers & Operations Research 38, 1319–1334, https://doi.org/10.1016/j.cor.2010.11.011 ; 동일 저자 (2010), Engineering Applications of Artificial Intelligence 23(5), 780–794, https://doi.org/10.1016/j.engappai.2010.01.013 .
- 획득: 페이지의 TTRP test bed/Dropbox STTRPSD 링크. STTRPSD 32개 외 파일 수, ZIP 용량, 라이선스, 현재 바이너리 다운로드 성공 및 exact 소스: not found. 데이터 페이지를 열어 링크 존재는 확인했으나 보관 링크의 실제 파일은 확인하지 않았다.
- 검증 가능: 트럭만 접근 가능한 고객, 트레일러 분리/재결합, satellite depot, trailer 용량에 따른 경로 변형. time-window 변형의 공개 최적해 보고는 *Branch-and-price and adaptive large neighborhood search for the truck and trailer routing problem with time windows*, Computers & Operations Research 83 (2017), 28–44, https://doi.org/10.1016/j.cor.2017.01.020 에 있다. 일부 50·100 고객 사례의 최적해가 증명됐다는 출판사 초록을 확인했다. 저자 이름 및 해당 해의 machine-readable 원 파일은 이번 열람 범위에서 not found. (서지/자료 확인이 보완되기 전 논문 표를 정답으로 자동 수집하지 않는다.)
- 검증 불가: 표준 TTRP가 세미트레일러 견인차-독립 화물 설계와 동일하다는 보장 없음. 일반 TTRP의 rigid truck과 trailer 구성을 tractor와 semitrailer로 매핑할 때 허용 이동·적재 상태가 다르면 별도 어댑터 필요. 온라인 과부하·정시 수 최대화와 원 생산 비용은 검증되지 않는다. 출처 모델 설명: https://www.sciencedirect.com/science/article/pii/S0305054817300266 ; https://www.sciencedirect.com/science/article/pii/S0305054812001724
- 알려진 결함: 직접 파일 접근/라이선스가 검증되지 않았고, 거리 목적의 BKS를 정시 cohort의 exact optimum으로 사용하는 것은 잘못이다. 실제 데이터 정오표 not found.

### D11. 3L-PDP Männel–Bortfeldt — 픽업/배송별 적재 상태

Dirk Männel, Andreas Bortfeldt (2016), EJOR 254(3), 840–858, https://doi.org/10.1016/j.ejor.2016.04.016 ; 같은 저자 (2018), EJOR 264(1), 119–137, *Solving the pickup and delivery problem with three-dimensional loading constraints and reloading ban*, https://doi.org/10.1016/j.ejor.2017.05.034 .

- 획득: 대학 공식 연구자료 페이지 https://www.mansci.ovgu.de/en/-richtung-desc-sortierung-type-p-532.html 의 3L-PDP-instances 항목. 공개 working paper https://journals.ub.ovgu.de/index.php/FEMM-WPS/article/view/152 및 https://journals.ub.ovgu.de/FEMM-WPS/de/article/view/150 . 자료 페이지는 검색 색인에서 다운로드 항목을 확인했으나 ZIP 전체 접근은 미검증.
- 규모: 두 논문은 54개 benchmark instance의 실험을 보고한다. 2016년 논문이 수록된 저자 학위논문 색인 Table 4에는 50 요청 30개, 75 요청 18개, 100 요청 6개가 표시된다. https://opendata.uni-halle.de/bitstream/1981185920/12329/1/Dissertation-Dirk-M%C3%A4nnel.pdf ; 출판사 https://www.sciencedirect.com/science/article/pii/S0377221716302351 . 정확한 ZIP 파일 수·용량 및 명시적 라이선스: not found. 논문에 공개 다운로드가 있다는 사실만으로 데이터 재배포 허용을 가정하지 않는다.
- 검증 가능: 박스 단위 직육면체, 픽업과 배송을 연결한 여러 시점의 적재, 재적재 금지. 배송 후 총 적재량 0이라고 해서 중간 충돌이 없음을 보장하지 못하는 케이스를 구성한다. 2018년 연구는 서로 다른 적재 계획에서 같은 화물의 위치를 보존하는 재적재 금지를 중점적으로 다룬다. https://journals.ub.ovgu.de/FEMM-WPS/de/article/view/150
- 검증 불가: online promise, 분리 트랙터·트레일러 및 제조 작업 완료, 법적 축하중. 최적 cohort oracle은 별도 모델. 전체 instance의 정답 박스 좌표·실행 코드·라이선스·독립 오류 목록 not found.
- 보조 발견(낮은 확인 수준): https://github.com/celiomesquita/3L_PDP_public 의 검색 색인 README에는 Julia 재현 코드, 원 M&B 54개와 Hetero-Olist 파생 54개, 결과 파일을 배포하지 않고 launcher로 재생성한다는 설명이 나타났다. 직접 페이지 접근은 cache miss였으므로 연구 저자 전체, 학술 출판 상태, 라이선스, 정답 및 실행 확인은 not found. 즉시 채택하지 않고 후보 링크로만 둔다.

### D12. 3L-CVRP with time windows — 실제 배치 좌표와 bound가 함께 있는 공개 정답 자료

Douglas Nascimento, Franklina Toledo, Leandro Coelho (2026), Mendeley Data V3, DOI 10.17632/zgpr62n6gj.3, *Detailed results and solutions for the 3L-CVRP*. https://data.mendeley.com/datasets/zgpr62n6gj/3 . 연결 연구명은 *Logic-based Benders decomposition for the three-dimensional loading capacitated vehicle routing problem with time windows*. 해당 연구의 최종 출판 venue/DOI는 이번 검색 범위에서 not found.

- 획득: 위 버전 페이지의 Download All. 등록 라이선스 CC BY 4.0. 파일 목록 검색 색인에는 627 KB, 614 KB, 633 KB인 ZIP 세 개가 나타난다. 버전 페이지 직접 HTML은 파일 목록을 노출하지 않았으므로 ZIP 바이트/이름·중복 내용 검증 전에는 총 용량 및 총 instance 수를 확정하지 않는다.
- 포함 데이터: Gendreau et al. (2006), Kuçuk and Yildiz (2022), Moura and Oliveira (2009) 집합의 차량 경로와 3D 배치 해, 결과 worksheet의 objective, Gurobi lower bound lb, incumbent 미만의 undefined solution 개수 ns와 그 best value vs, gap 및 runtime(초). https://data.mendeley.com/datasets/zgpr62n6gj/3
- 검증 가능: 좌표를 해석해 박스 내부/겹침, 정류장별 남은 박스, 시간창, 알려진 feasible witness의 재검증. 결과에 lb와 vs가 있어 optimality claimed와 unknown을 구별할 수 있다.
- 검증 불가: 적재가 픽업 후 변경되는 모든 중간 상태의 배치가 주어지는 3L-PDP와 동일하다고 할 수 없다. 별도 트레일러·트랙터, 과부하 외부 작지, 축하중/안정성 및 물류 장부의 검증은 데이터가 해당 속성을 명시한 경우에만 가능. 원 solver 코드 공개 및 라이선스 not found.
- 확인된 데이터 해석 위험: unknown 해가 있다는 것은 바로 최적 증명이 아님. 저자 설명에 따르면 gap은 incumbent와 min(lb,vs)를 사용한다. 일반 최소화 gap을 우리 쪽에서 따로 계산할 때 LB≤OPT≤UB의 증명과 분모 정의를 보존한다. 이 집합은 수치와 위치를 함께 얻을 수 있다는 점에서 단순 BKS보다 강한 witness이지만, 라이선스와 원 파생 데이터 권리는 별도 확인한다. https://data.mendeley.com/datasets/zgpr62n6gj/3

### D13. 신규 E-TTRPTW 데이터 — 보조 스트레스, 에너지 변수는 기존 비교에 도입하지 않음

Ahmad Bassaleh (2026-06-10), Zenodo V1, *The Electric Truck and Trailer Routing Problem with Time Windows*. https://zenodo.org/records/20623639 .

공개 ZIP E-TTRPTWData-main.zip 135.3 kB, md5 933e962c50fa793f73bd89a105959bf2. 위치 유형 depot/recharging station/truck customer/vehicle customer, 좌표, demand, ready/due, service, truck 및 trailer capacity와 비용, 충전·소비 및 일정 속도 파라미터를 제공한다고 등록 설명에 명시한다. Java가 software language로 표시된다. 정확한 instance 수, peer-reviewed venue, 코드 포함 여부 및 라이선스 종류는 not found. Copyright 표시는 저자명이며 라이선스를 추정하지 않는다. https://zenodo.org/records/20623639

활용: 고객 접근 제한 및 truck/trailer 적재 한도에 대한 별도 fixture 후보. 전기차 배터리 제약을 현행 디젤/일반 차량 비교에 섞으면 다른 문제를 푸는 것이므로 에너지 조건은 별도 대안 실험에만 쓴다. 실제 known defects 및 최적 cohort: not found.

## 5. 자료의 모델 차이와 변환 계약

### 5.1 모델별 지원도

○: 원 문제 또는 공식 도구에서 명시 지원. △: 별도 어댑터/가정 또는 제한된 형태. —: 해당 근거 not found. 표는 위 자료의 명세를 근거로 한 본 보고서의 평가이고 소프트웨어 품질의 순위가 아니다.

| 자료 | 온라인 공개 | 유한 자원/과부하 | 가중 지각/수락 | 픽업·배송 | 적재/트레일러 | 최적성 확인 | 출처 |
|---|---|---|---|---|---|---|---|
| D01 OAS | — | ○ 단일 기계 | ○ (거절 가능) | — | — | ○ 일부 | https://github.com/AlgTUDelft/Decision-Diagrams-for-Single-Machine-Scheduling |
| D02 PyJobShop | △ | ○ 모델링 | ○ | △ | △ | ○ solver bound | https://github.com/PyJobShop/PyJobShop |
| D03 SimSo | ○ | ○ CPU | △ | — | — | △ | https://github.com/MaximeCheramy/simso |
| D05 EURO | ○ | — 실질 차량 제한 없음 | — | △ 배송 중심 | △ 용량 | △ hindsight, 최적 증명 별개 | https://github.com/ortec/euro-neurips-vrp-2022/blob/main/index.html |
| D06 ICD | ○ | △ 원 문제 전량 정시 | — | △ 배송 중심 | △ | — | https://github.com/leonlan/dynamic-dispatch-waves |
| D07 DPDP | ○ | △ | △ 시간 의미 | ○ | — | — | https://data.mendeley.com/datasets/5h526jk8j9/1 |
| D08 Kilby | ○ | △ | — | △ | △ 수요 | — | https://data.mendeley.com/datasets/3fwc3twwn6/5 |
| D09 RinSim | ○ | △ 설정 | △ | ○ | △ | — | https://rinsim.rinde.nl/ |
| D10 TTRP | — | ○ | — | △ | ○ 분리 트레일러 | △ 일부 | https://juangvillegas.com/download/ ; https://doi.org/10.1016/j.cor.2017.01.020 |
| D11 3L-PDP | — | △ | — | ○ | ○ 3D / 재적재 | △ | https://doi.org/10.1016/j.ejor.2017.05.034 |
| D12 3L-CVRP | — | △ | △ 창 | △ | ○ 3D | ○ bound/witness | https://data.mendeley.com/datasets/zgpr62n6gj/3 |
| D13 E-TTRPTW | — | △ | △ 창 | △ | ○ 트레일러 | — | https://zenodo.org/records/20623639 |

ICAPS DPDP, Li–Lim, OR-Tools, Drexl (2021)은 기존 보고서의 중요한 비교 자료이지만 신규 발견으로 중복 집계하지 않았다. 해당 경로: https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://github.com/google/or-tools ; https://link.springer.com/article/10.1007/s10100-020-00690-w .

### 5.2 release/납기/작업시간의 구분 및 OAS 변환

[자체 정의] 외부 작지 e의 release r_e, 원 납기 d_e, 수량 q_e, 실제 완료 C_e는 tick/기존 수량 단위. 내부 요청 j는 공개 시각 a_j와 준비 시각 r_j를 별도로 갖는다. a_j≤t인 정보만 온라인에 보인다. r_j>t이면 공개되었더라도 자재가 준비되지 않았다. 공개 시각이 제공되지 않은 데이터는 a_j=r_j로 놓은 변환판을 명시한다. 배송 도착 A_j와 외부 작지 완료 C_e는 다르다.

$$
p^{rem}_j(t)=p_{\rm pick}+p_{\rm drive}+p_{\rm unload}+\cdots,\qquad
s_e^{LB}(t)=d_e-t-L_e(t),\qquad
s_e^{plan}(t)=d_e-C_e(\pi|x_t).
$$

L_e는 물리 상태 x_t에서 필수 잔여 경로·생산의 검증된 최소 지속시간 하한이며 병렬 공정은 임계 경로, 대체 자원은 가능한 최소를 고려한다. 공유 도크 대기 등을 정확히 알지 못하면 하한과 계획시간을 구별한다. 모든 시간은 tick 또는 원자료 시간 단위로 일관되게 저장한다. 단위가 물리 초가 아닌 instance에는 변환 scale을 선언하기 전 30초/틱으로 간주하지 않는다. s_LB<0이면 하한이 적법한 조건에서만 정시 불가능, s_LB≥0이면 잠정 가능이다. 계획 증인 없이는 정시 약정하지 않는다. 문헌 기호의 기준: https://link.springer.com/article/10.1007/s10107-020-01469-2 ; 자원 모델 참고 https://pyjobshop.org/stable/

OAS 논문에서 i 다음 j의 완료시각 제약은

$$
C_j\ge\max(r_j,C_i)+s_{ij}+p_j,\qquad C_j\le\bar d_j.
$$

s_ij는 setup 시간, p_j 처리시간, d_j soft due date, bar d_j hard deadline. 거절 집합 R, 수익 v_j, 지각 단가 w_j, T_j=max(0,C_j−d_j)로 놓으면 원 OAS의 수익 최대화와 동치인 최소화 목적은

$$
\min\sum_{j\notin R} w_jT_j-\sum_{j\notin R}v_j.
$$

v는 화폐/가치, w는 가치/시간, T는 시간. 원 OAS 거절을 허용하는 모델이며 TAKT 장부가 아니다. 출처 de Weerdt et al., 2021, §1.1, https://doi.org/10.1016%2Fj.ejor.2020.09.042 . TAKT에서는 soft due d를 원 납기로 유지하고 bar d를 정시 약정 검사에만 쓰거나 별도의 물리적 운영창으로 명시한다. 늦어지는 외부 작업을 삭제할 수 없으므로 R을 내부 예약에서만 쓰는 deferred 집합으로 해석하고 실제 작업은 남겨 둔다. OAS 표준 최적해와 변환판 정답은 달라진다.

### 5.3 온라인 feasibility와 정시 집합의 oracle

선점 단일 서버에서 작업 창 [r_j,d_j]가 알려지고 처리량 단위가 한 tick당 1이면, 시간 구간 [u,v) 안에서 실행해야 하는 잔여 작업량의 필요조건은

$$
\sum_{j:r'_j\ge u,\ d_j\le v}p_j^{rem}\le v-u,\quad r'_j=\max(t,r_j).
$$

독립적이고 선점 가능한 단일 서버라는 제한 조건에서는 EDF busy interval 논증으로 충분하다(자체 도출). 일반 비선점 자원에는 필요조건일 뿐이다. 예: 2대, 각각 [0,3]에 길이 2 작업 세 개는 총 6이지만 두 작업을 한 차량에서 완료할 수 없어 전량 정시 불가. 선점 모델 출처 https://link.springer.com/article/10.1007/s10107-020-01469-2 ; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 .

[제안] 각 시점에 이미 공개된 외부 작지 집합 E_t와 보호할 기존 약정 집합 M_t가 있을 때 아래 정수 지표를 사용한다.

$$
K_t^\star=\max_{\pi\in\mathcal F(x_t)}\sum_{e\in E_t} y_e,\qquad y_e\in\{0,1\},\quad
y_e=1\Rightarrow C_e(\pi)\le d_e,\qquad y_e=1\ \forall e\in M_t.
$$

F는 현재 위치·적재·법규·비선점 구간·도크·생산 및 의무 전량 처리(허용 후행 포함)를 만족하는 계획 집합이다. 기존 약정이 이미 깨진 경우 M_t가 infeasible일 수 있으므로 failure를 기록하고 별도 복구 모드를 선택한다. 미래 전체를 보는 offline oracle과 현재 정보만 보는 K_t는 다른 숫자이다. 정시 수가 목적이어도 동점에서 원 장부, 수량, 긴급 보호를 비교한다. 가중 최적화를 하면 $\sum w_e y_e$가 되어 최대 정시 수 문제와 다르므로 별도 팔로 표기한다.

정시 지표 y_e는 optional service가 아니다. 모든 외부 주문은 완료 또는 미종결 상태를 기록하며, 물류 자원 스케줄에 일어날 수 없는 가짜 취소를 추가하지 않는다. 시간 제한에서 feasible witness를 얻으면 K의 하한, solver가 반환한 최대화 upper bound는 K의 상한이다. 일치할 때만 정답을 exact로 확정한다. 최소화 목적의 공통 gap은 (UB−LB)/max(1,|UB|)로 별도 정의할 수 있으나 원 저자 gap과 분모가 다를 때는 나란히 표시한다. 모델링 도구 참고: https://github.com/PyJobShop/PyJobShop ; https://pyjobshop.org/stable/examples/optional_tasks.html ; https://data.mendeley.com/datasets/zgpr62n6gj/3

구제 가능한 긴급 작지 e의 강제 포함 optimum K_{t,+e}와 원 비용을 구해 비교한다. K_{t,+e}=K_t이고 원 장부도 동일하거나 더 낫다면 e를 버리는 정책에 경고한다. 강제 포함 계획이 없으면 impossible, 시간초과면 unknown이다. E_t의 현재 계획 가능한 구제와 실제 미래 도착까지 고려한 구제는 별도 로그로 남긴다.

### 5.4 정류장별 화물 정답 검증

[제안] 차량/화물/정류장 정답지는 노드와 노선만이 아니라 물리 증인을 함께 담는다. 트랙터 v, 트레일러 z, 화물 f, 운전자 h, 정류장 k를 고유 ID로 유지한다.

$$
Q_{zm}(k^+)=Q_{zm}(k^-)+\sum_{f\in P_k}q_{fm}-\sum_{f\in D_k}q_{fm},\quad 0\le Q_{zm}(k^\pm)\le K_{zm}.
$$

m은 kg/m³/팔레트 수 같은 차원, q는 화물별 양, K는 해당 자원 용량. 픽업 P, 배송 D에 대한 소유·위치 보존을 추가한다. 분리 상태에는 트레일러가 특정 주차장에 고정되며 화물은 트랙터를 따라 움직이지 않는다.

$$
a_{k+1}\ge b_k+u_k+T_{kk+1},\quad
b_k\ge a_k,\quad l_k\le b_k\le h_k .
$$

a는 도착, b 서비스 시작, u 서비스 시간, l/h는 시작 기준 창이다. 종료 기준 창이면 b+u≤h를 사용한다. 실제 도크·휴식·선행 제약을 별도로 적용. 모든 시간은 동일 tick. 원자료 시간창이 arrival/start/finish 중 무엇인지 adapter가 명시한다. 물류 예시 기준: https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py ; https://link.springer.com/article/10.1007/s10100-020-00690-w

3D 검사의 간단한 필요 구성: 박스 f의 원점 $(x_f,y_f,z_f)$, 방향이 정해진 길이 $(l_f,w_f,h_f)$, 컨테이너 $(L,W,H_z)$는 같은 길이 단위(m 또는 원자료 단위). 매 적재 상태마다

$$
0\le x_f,\ x_f+l_f\le L,\quad 0\le y_f,\ y_f+w_f\le W,\quad 0\le z_f,\ z_f+h_f\le H_z.
$$

다른 박스 g와는 적어도 하나의 축에 대해 한 박스의 끝≤다른 박스의 시작이 성립해야 한다. 재적재 금지일 때 두 연속 상태에 모두 존재하는 박스의 위치와 방향을 동일하게 유지한다. 배송 박스의 접근성, support, 최대 허용 적층, 무게중심 및 축하중, 도어 크기는 이 식만으로 보장되지 않는다. 해당 자료에 필드가 없는 경우 검사 결과를 not applicable/unknown으로 기록하고 실제 합격 인증을 내지 않는다. 참고: https://doi.org/10.1016/j.ejor.2017.05.034 ; https://data.mendeley.com/datasets/zgpr62n6gj/3

단순 두 지지점 모델을 사용한 자체 sanity check: 차체 자중도 포함한 총질량 M(kg), 종방향 무게중심 위치 x(m), 지지점 거리 L_a(m), g(m/s²)일 때 정적 반력 R_2=Mgx/L_a, R_1=Mg−R_2 (N). 실제 articulated tractor/semitrailer는 kingpin, 축군, 차체별 자중, 연결 및 허용 축하중 모델이 필요하며 이 식을 실제 법규 인증기로 사용하지 않는다. 해당 OEM 적재/축하중의 측정 검증 데이터: not found.

## 6. 적대적 인스턴스의 재현 계약: 왜 논문 경쟁비를 그대로 쓰지 않는가

[자체 도출] 고정된 비선점 차량 하나의 직렬 운송 시간을 p, release r, deadline d, 가치 w로 단순화한다. 다음은 외부 주문을 지우는 것이 아니라 정시 indicator만 계산하는 작은 생성기이다. 실제 후행 서비스와 비용은 다음 장에서 별도 유지한다.

1. 즉시 약정 가중 반례. A=(r=0,p=4,d=6,w=1). 알고리즘이 도착 시 정시 약정을 거부하면 입력은 A만: OPT=1, ALG=0(정시 약정을 반드시 충족해야 한다는 모델에서). 수락하면 B=(r=1,p=4,d=6,w=W)를 추가. 두 작업은 개별적으로 가능하고 ε≥1/4이지만 총 처리 8>6으로 함께 정시 불가. A 약정을 반드시 지키면 ALG≤1, OPT≥W. 임의 W가 허용될 때 bounded ratio 없음. 비약정 상태에서도 A를 정시 서비스할 수 있는 TAKT는 이 이론 모델과 다르므로, 이 예의 거부→ALG=0은 commitment 모델의 정의에서만 사용한다.
2. 시작 약정·비선점 가중 반례. A=(0,4,6,1). 어떤 결정적 알고리즘이 A를 시작하는 시점 a≤2를 관찰하고 B=(a+1,4,a+6,W)를 공개한다. A가 a+4에 비로소 끝나면 B의 최조 완료 a+8>a+6. 오프라인은 B만으로 W, 온라인은 A의 1뿐이다. B의 창은 5이며 ε=1/4를 만족한다. A를 끝까지 시작하지 않으면 A만으로 이루어진 가지에서 정시 0. 이는 적응적 적대자가 만든 자체 비선점 입력군이다. 실제 future random seed를 들여다보는 온라인 정책을 정당화하지 않는다. 결정적 정책을 고정해 해당 가지를 고정 trace로 저장할 수 있다.
3. δ-commit: 시작 전 검토 기한 d−(1+δ)p를 소형 테스트에서 sweep한다. Chen et al. Theorem 7의 범위를 따르는 정확한 weighted lower-bound 생성기는 원문 §6의 공통 마감 및 증가 가중치 구성을 사용하고, 우리가 만든 비선점 예와 동일한 theorem이라고 부르지 않는다. https://link.springer.com/article/10.1007/s10107-020-01469-2
4. 상대 여유 정의 $\varepsilon=\min_j((d_j-r_j)/p_j-1)$를 실험 입력마다 보고한다. 작업 p=0은 별도 즉시 이벤트로 처리하고 비율 분모에서 제외한다. slack 0 및 음수 입력은 논문의 ε>0 보장 범위 밖의 실제 중요 반례군이다.

이 네 가지는 크기 W, δ, 길이, 공개 시각을 정수로 생성할 수 있으므로 고정 random instance만으로는 드러나지 않는 온라인 약정 실패를 검출한다. 외부 정시 수 및 정시 가치의 worst-case는 각각 계산하며, 원 경제 성과의 보장이 아니다. 원 문헌의 lower bound와 모델 전제는 https://link.springer.com/article/10.1007/s10107-020-01469-2 ; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 . 위 작은 비선점 반례는 자체 생성으로 외부 데이터 URL not found.

## 7. 새로운 다단계·자원 분리 과부하 정답지: 실행 결과

### 7.1 공통 모형과 원 장부의 보존

[자체 fixture] 트랙터 v개, 트레일러 z개, 각 1개의 호환 트랙터와 트레일러가 한 투어를 끝까지 공동 사용한다. 분리/환적 없음. 한 투어의 화물은 한 팔레트이고 트레일러 용량 1팔레트. 개별 작지는 독립 공장/도크(이 fixture에서는 공유하지 않음)이며 픽업 도크도 독립적으로 사용할 수 있다고 가정한다. 따라서 동시 실행 가능한 투어 수 m=min(v,z). 실제 게임의 모든 자원·법규는 이 테스트의 단순화 조건으로 대체해서는 안 된다. 짧은 fixture에는 초기 주행 누계 0, 추가 휴식 불필요, 장애 없음, 전량 단일 배송, 생산 병목 없음이 주어진다. 법규/형상/도크 결합은 §9 별도 검사.

작업 j의 각 필드: r release, d 원 납기, P 적재, M 적재 주행, U 하역, B 빈 복귀, G 외부 생산시간(모두 tick), q 외부 주문 단위수. 팔레트와 q는 독립(여러 단위가 한 팔레트에 들어감). 픽업 시작 x_j≥r_j. 한 투어의 트랙터와 트레일러 점유시간 p_j=P+M+U+B, 배송시각 A_j=x_j+P+M+U, 외부 생산 완료 C_j=A_j+G. 빈 복귀 종료와 생산 완료는 서로 달라도 된다. 정지 비용은 재료가 도착하기까지, 생산 중에는 정지하지 않는 모형이다. 출처: 본 연구의 합성 입력; 프로젝트 장부 설명 00-PROJECT-BRIEF.md (외부 공개 URL not found).

원 장부 구조를 다음과 같이 적용했다. 모든 단가는 시연용 1이다. 정지율 1 cost/tick/독립 라인, 지각 단가 1 cost/(tick×주문단위), 활동비 1 cost/tick/공동 투어(활동 차량 비용만의 축약). 기타 차량 고정·재고 비용 등은 이 소형 모형에서 0으로 명시한다. 실제 TAKT의 단가는 바꾸지 않는다.

$$
I_H=\sum_j \max(0,\min(A_j,H)-r_j),\quad
T_H=\sum_{j:C_j\le H}q_j\max(0,C_j-d_j),
$$
$$
V_H=\sum_{j:x_j<H}\max(0,\min(x_j+p_j,H)-x_j),\quad L_H=I_H+T_H+V_H .
$$

미배송/미완료는 A_j,C_j=∞, 미배차 x_j=∞로 두고 0으로 치환하지 않는다. 정시 분모는 최초 외부 코호트 $\mathcal E_H=\{j:0\le d_j\le H\}$ (모든 본 입력은 r_j≤H)로 고정한다.

$$
OTIF_H={\sum_{j\in\mathcal E_H}\mathbf1[C_j\le\min(d_j,H)]\over|\mathcal E_H|},\quad
B_H=\sum_{j:C_j>H,\ r_j\le H}q_j\max(0,H-d_j).
$$

B_H는 비용 단가 1을 적용한 이미 발생한 지각 부채 진단으로 원 L_H를 소급 수정하지 않는다. 실제 장부는 종결 시에만 지각을 청구하므로 열린 주문까지 원 시점에서 전액 청구하라는 조건은 문자 그대로 동시에 충족할 수 없다. 해결은 원 L_H 보존+열린 작지/부채의 별도 감사+동일 조건 후행 drain에서 원 장부로 실제 지각비 청구이다. 영구 미서비스는 drain 실패이며 진단 L_H+B_H만으로 통과하지 않는다. 출처: 자체 식과 프로젝트 입력(공개 URL not found); OAS와 달리 외부 주문을 제거하지 않는 설계.

### 7.2 입력 A — 장시간 투어, 뒤따르는 짧은 투어, 자원 쌍 병목

| id | r | d | P | M | U | B | G | q | 초기 개별 완료 여유(d−r−P−M−U−G) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 0 | 6 | 1 | 3 | 1 | 3 | 1 | 1 | 0 |
| B | 0 | 8 | 1 | 1 | 1 | 1 | 1 | 1 | 4 |
| C | 0 | 9 | 1 | 1 | 1 | 1 | 1 | 1 | 5 |
| D | 1 | 13 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |

H=24, v=z=1. A의 p=8, 나머지 p=4. 모든 주문을 정시 완료하려면 마지막 차량 점유 종료가 최소 20틱이다. 마지막 주문이 A라면 외부 완료가 2틱 앞당겨져도 최소 18>13, 다른 주문이면 최소 20>13. 그러므로 최대 정시 3 이하. B@0, C@4, D@8, A@12는 B4/C8/D12 정시, A18 지각으로 3을 달성한다. A의 정시를 강제하면 A@0이 필요해 B와 C를 정시 처리할 수 없으므로 최대 2. 이 경우 긴급 A의 유보에는 정량적 정당성이 있다(정시 수 목적 기준이며 실제 비용은 별도).

| 정책 | 투어 시작시각 | 정시 수 | 정지 I | 지각 T | 활동 V | 원 L | H=24 미종결 |
|---|---|---:|---:|---:|---:|---:|---|
| EDF / 원시 LSF | A0 B8 C12 D16 | 1/4 | 49 | 18 | 20 | 87 | 없음 |
| 음수 slack 필터 후 LSF | A0 D8 B12 C16 | 2/4 | 49 | 19 | 20 | 88 | 없음 |
| 현재 공개 집합 최대 정시 순열을 선택하고 나머지 재평가 | B0 C4 D8 A12 | 3/4 | 37 | 12 | 20 | 69 | 없음 |
| 나쁜 대조: A 영구 미서비스 | B0 C4 D8 | 3/4 | 44 | 0 | 12 | 56 | A |

앞 3개 팔은 전량 실제로 처리했다. 세 번째가 EDF 대비 원 장부 18 감소(87−69), 정시 2건 증가를 달성했다. 그러나 음수 slack만 제외하는 두 번째는 정시 1건 증가에도 비용이 1 증가한다. 단일 지표 최대화가 원 장부 개선을 보장하지 않는다. 마지막 팔의 56은 더 좋아 보이지만 A의 지각비가 종결되지 않아 0이며 차량 활동을 회피했다. B_H=18, 진단 합 74. 모든 정책이 동일한 외부 id/r/d/q를 갖도록 마지막 나쁜 팔도 A를 미종결 상태로 저장하였다. (수치: §8 실제 실행.)

### 7.3 H=13에서 절단한 입력 A — horizon 이용한 숨은 거절 탐지

원 코호트는 d≤13인 A,B,C,D 모두 네 건이다.

| 정책 | 정시 | I | T | V | L | 미종결 | B_H | L+B_H |
|---|---:|---:|---:|---:|---:|---|---:|---:|
| EDF/LSF | 1/4 | 41 | 4 | 13 | 58 | C,D | 4 | 62 |
| 음수 필터 LSF | 2/4 | 41 | 0 | 13 | 54 | B,C | 9 | 63 |
| 정시 집합 유보, A 투어 시작됨 | 3/4 | 33 | 0 | 13 | 46 | A | 7 | 53 |
| A 미서비스 | 3/4 | 33 | 0 | 12 | 45 | A | 7 | 52 |

특히 두 마지막 팔의 H 시점 부채는 동일하다. 유보 팔은 A 투어가 진행 중, 나쁜 팔은 시작하지 않았다. horizon 내부 지표만으로는 차이가 작아도 drain에서는 전량 종결 69와 영구 미서비스 56으로 벌어진다. 원 장부에서 미종결 비용을 임의로 추가 청구하는 대신 후행 종결 여부와 자원 추적을 검사해야 한다. (수치: §8.)

### 7.4 자원 기여 분리 — 동일 입력 A, 다른 자원 개수만 변화시키는 진단

| 트랙터 v | 트레일러 z | m | exact 최대 정시 K* | 최대 정시를 달성한 최소 축약 활동 장부 해 L24 |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 3 | 69 |
| 1 | 2 | 1 | 3 | 69 |
| 2 | 1 | 1 | 3 | 69 |
| 2 | 2 | 2 | 4 | 45 |

2/2 해의 투어는 A0, B0, C4, D8이며 두 resource pair를 사용한다. 따라서 개별 추가 효과 K(2,1)−K(1,1)=0, K(1,2)−K(1,1)=0, 동시 상호작용 K(2,2)−K(2,1)−K(1,2)+K(1,1)=1건. 이 표는 독립 도크 및 자원쌍 동시예약을 가정한 fixture의 정확한 결과다. 차량 고정비와 도크 경합이 0인 축약 진단이므로 2/2를 실제 투자 추천으로 해석하지 않는다. (수치: §8.) 실제 판에서는 추가 트랙터/트레일러의 원 고정비와 법규를 포함하고, 화물량이나 도크 수를 바꾸는 비교는 별도 팔이다.

### 7.5 입력 B — 양의 slack을 의무화하면 긴급·대량 작지를 버린다

| id | r | d | P | M | U | B | G | q |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| U | 0 | 4 | 1 | 1 | 1 | 1 | 1 | 4 |
| V | 0 | 8 | 1 | 1 | 1 | 1 | 1 | 1 |
| W | 0 | 8 | 1 | 1 | 1 | 1 | 1 | 1 |

H=24, v=z=1. 모든 p=4, 외부 C=x+4. 총 12>8이므로 최대 정시 2. U@0,V@4,W@8은 U,V 정시; V@0,W@4,U@8은 V,W 정시. 두 집합 모두 2이므로 U를 보호해도 최대 정시 수를 잃지 않는다.

| 정책 | 투어 시작 | 정시 수 | 정시 수량 | I | T | V | L |
|---|---|---:|---:|---:|---:|---:|---:|
| EDF/LSF/최대 정시+긴급 보호 | U0 V4 W8 | 2/3 | 5/6 | 21 | 4 | 12 | 37 |
| 나쁜 대조: slack>0인 V,W를 먼저 약정 | V0 W4 U8 | 2/3 | 2/6 | 21 | 32 | 12 | 65 |

수량 분모는 원 q의 합 6; 정시 작지 수 분모 3과 다르다. 두 팔 모두 전량 종결, 동일 정지/활동 비용이다. U를 유보한 팔은 수량 가중 지각 8×4=32로 원 비용이 28 증가한다. 이 반례는 단순 slack 문턱의 부작용을 노출한다. 나쁜 팔은 t=0에 두 작업을 일괄 예약하는 자체 대조이지 Eberle의 알고리즘 구현이 아니다. (수치: §8.)

### 7.6 입력 C — 비선점 투어 중 도착하는 긴급 요청

| id | r | d | P | M | U | B | G | q |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 0 | 10 | 1 | 3 | 1 | 3 | 1 | 1 |
| U | 1 | 5 | 1 | 1 | 1 | 1 | 1 | 1 |
| V | 5 | 9 | 1 | 1 | 1 | 1 | 1 | 1 |

H=24, v=z=1. U를 정시로 하려면 1–5, V는 5–9의 차량 구간을 정확히 점유해야 한다. A를 정시하려면 x_A≤4이며 차량 8틱이 필요해 둘과 양립하지 않는다. 최대 2; U1,V5,A9가 증인이다. A가 t=0에만 알려져 있을 때 출발하는 것은 현재 정보의 feasible 결정이지만 미래 전체를 보면 정시 기회를 놓친다.

| 정책 | 투어 시작 | 정시 | I | T | V | L |
|---|---|---:|---:|---:|---:|---:|
| 즉시 실행 EDF/LSF/현재 최대 집합 | A0 U8 V12 | 1/3 | 25 | 14 | 16 | 55 |
| 한 틱 기다릴 여유가 있고 후보 하나일 때 t=0에서만 1틱 기다림; 이후 feasible-first | U1 V5 A9 | 2/3 | 20 | 5 | 16 | 41 |

두 번째 정책은 미래 U,V를 보지 않는 조건부 대기 규칙이다. 동일 규칙을 A만 공개되고 더 이상 요청이 없는 대조 trace에 적용하면 정시 1/1은 유지되나 원 L은 즉시 13→대기 14로 증가한다. 따라서 대기는 공짜가 아니다. 이것이 D05/D06의 dispatch/postpone 구조를 과부하 검사에 적용할 때 필요한 반대 방향 검증이다. (수치: §8; 관련 공개 온라인 방법 https://github.com/leonlan/dynamic-dispatch-waves .)

## 8. 실제 계산에 사용한 소형 정답지 코드

아래 Python 표준 라이브러리 코드는 본 조사에서 실행한 계산을 재현한다. 외부 알고리즘을 복제하지 않은 자체 생성 코드. 전체 자료 ZIP과 라이선스는 외부 패키지의 것을 포함하지 않는다. 공개 외부 입력 URL: not found. 코드의 핵심은 nonpreemptive 자원쌍, 배송과 생산 완료의 분리, 정시 indicator의 선택과 전량 처리, 공개된 작업만 사용하는 실제 online loop이다.

오라클은 모든 작업 순서와 resource-pair 할당을 전수 탐색한다. 고정 독립 투어, 준비시각, 자원 점유시간이 주어지고 선행 작업/공유 도크/위치 의존이 없는 이 모형에서는 각 자원쌍의 작업 순서를 정하면 가능한 가장 이른 시작이 뒤로 미룬 시작보다 정시 수나 이 축약 비감소 비용에 불리하지 않다. 따라서 모든 순서·할당의 earliest schedule만으로 K*와 동점 최소 L을 찾을 수 있다. 다른 제약이 추가되면 증명이 성립하지 않는다.

~~~python
from itertools import permutations, product
from math import inf

# id, release, due, pickup, move, unload, return, production, qty, pallet
A = [
    ("A",0,6,1,3,1,3,1,1,1),
    ("B",0,8,1,1,1,1,1,1,1),
    ("C",0,9,1,1,1,1,1,1,1),
    ("D",1,13,1,1,1,1,1,1,1),
]
B = [
    ("U",0,4,1,1,1,1,1,4,1),
    ("V",0,8,1,1,1,1,1,1,1),
    ("W",0,8,1,1,1,1,1,1,1),
]
C = [
    ("A",0,10,1,3,1,3,1,1,1),
    ("U",1,5,1,1,1,1,1,1,1),
    ("V",5,9,1,1,1,1,1,1,1),
]

def duration(j):
    return sum(j[3:7])

def delivered(j, s):
    return s + sum(j[3:6])

def complete(j, s):
    return delivered(j, s) + j[7]

def ledger(jobs, plan, H):
    stop = late = busy = on = debt = 0
    opened = []
    for j in jobs:
        name, r, d = j[:3]
        s = plan.get(name, inf)
        a, c = delivered(j,s), complete(j,s)
        stop += max(0, min(H,a)-r)
        late += max(0,c-d)*j[8] if c <= H else 0
        busy += max(0,min(H,s+duration(j))-s) if s < H else 0
        on += c <= min(d,H)  # all fixture due dates are in H
        if c > H:
            opened.append(name)
            debt += max(0,H-d)*j[8]
    return on,stop,late,stop+late+busy,busy,opened,debt

def earliest_plan(jobs,nv,nz):
    assert all(j[9] <= 1 for j in jobs)
    m = min(nv,nz)
    best = None
    for seq in permutations(jobs):
        for assignment in product(range(m),repeat=len(jobs)):
            free = [0]*m
            plan = {}
            for j,k in zip(seq,assignment):
                s = max(free[k],j[1])
                plan[j[0]] = s
                free[k] = s+duration(j)
            score = (
                sum(complete(j,plan[j[0]]) <= j[2] for j in jobs),
                -ledger(jobs,plan,24)[3],
            )
            if best is None or score > best[0]:
                best = (score,plan)
    return best

def online(jobs,policy):
    # one resource pair. A dispatch occupies it until return.
    t, plan, remain = 0, {}, list(jobs)
    while remain:
        avail = [j for j in remain if j[1] <= t]
        if not avail:
            t = min(j[1] for j in remain)  # wait until next event
            continue
        def slack(j):
            return j[2]-complete(j,t)
        if policy == "EDF":
            j = min(avail,key=lambda j:(j[2],j[0]))
        elif policy == "LSF":
            j = min(avail,key=lambda j:(slack(j),j[0]))
        elif policy == "filter":
            j = min(avail,key=lambda j:(slack(j)<0,slack(j),j[0]))
        elif policy in ("cohort","urgent"):
            def rank(seq):
                tt, on = t, []
                for j in seq:
                    if complete(j,tt) <= j[2]:
                        on.append(j)
                    tt += duration(j)
                return (
                    -len(on),
                    -sum(j[8] for j in on) if policy=="urgent" else 0,
                    -sum(j[2]-complete(j,t)==0 for j in on)
                        if policy=="urgent" else 0,
                    tuple((duration(j),j[0]) for j in seq),
                )
            # Dispatch only first; all other requests remain for reconsideration.
            j = min(permutations(avail),key=rank)[0]
        elif policy == "wait1":
            if t==0 and len(avail)==1 and slack(avail[0])>=1:
                t += 1
                continue
            j = min(avail,key=lambda j:(slack(j)<0,slack(j),j[0]))
        else:
            raise ValueError(policy)
        plan[j[0]] = t
        t += duration(j)
        remain.remove(j)
    return plan

for name,jobs in [("A",A),("B",B),("C",C)]:
    assert earliest_plan(jobs,1,1)[0][0] == {"A":3,"B":2,"C":2}[name]
    print(name, "oracle", earliest_plan(jobs,1,1))
    for pol in ("EDF","LSF","filter","cohort","urgent","wait1"):
        plan = online(jobs,pol)
        print(pol,plan,ledger(jobs,plan,24),ledger(jobs,plan,13))
# Expected ledger tuple: on, I, T, L, V, open_ids, B_H
assert ledger(A,online(A,"EDF"),24) == (1,49,18,87,20,[],0)
assert ledger(A,online(A,"cohort"),24) == (3,37,12,69,20,[],0)
bad = online(A,"cohort")
bad.pop("A")  # intentionally remove internal service, NOT external job A
assert ledger(A,bad,24) == (3,44,0,56,12,["A"],18)
assert ledger(A,bad,13) == (3,33,0,45,12,["A"],7)
for nv,nz,k in [(1,2,3),(2,1,3),(2,2,4)]:
    print(nv,nz,earliest_plan(A,nv,nz))
    assert earliest_plan(A,nv,nz)[0][0] == k
assert ledger(B,{"V":0,"W":4,"U":8},24) == (2,21,32,65,12,[],0)
assert ledger(C,online(C,"wait1"),24) == (2,20,5,41,16,[],0)
assert ledger(C[:1],{"A":0},24)[3] == 13
assert ledger(C[:1],{"A":1},24)[3] == 14
~~~

실행 관련 공개 범위: 본 조사에서 동일한 Python 식·입력의 순열 및 online loop를 실행하여 §7의 숫자를 얻었다. 위 코드는 동일 계산에 assertions와 주석을 추가한 보관용 형태이다. 실제 TAKT, D01–D13 외부 패키지는 실행하지 않았다. online() 함수는 future release 값의 최소로 시계를 이동할 뿐 future job 속성을 선택 점수에 사용하지 않는다. 실제 서비스에서는 이벤트 큐가 공개 이벤트로 wake-up하도록 구현한다. 이 online()의 cohort 팔은 매 dispatch 때 현재 집합을 재평가하며 미래 작업까지 포함하는 확정 장기 약정 정책은 아니다. 따라서 D04 논문의 formal algorithm/guarantee를 재현했다고 주장하지 않는다.

## 9. 물리 회귀 및 공개 데이터의 결합: 추가 fixture와 독립 검증기

다음은 자체 정의된 후속 검증용 deterministic fixture이다. 앞의 Python 코드에서 실행한 결과가 아니라 제약과 증인으로 기대값을 도출한 미실행 테스트이며 실제 기하 엔진·법적 단가는 적용되지 않았다.

| ID | 고정 입력 | 기대값 및 독립 증인 | 기반 자료 |
|---|---|---|---|
| F1 freight prefix | 용량 1, P(A),P(B),D(A),D(B), 각 1팔레트 | 두 번째 pickup 2>1, 최종 0이어도 fail. P(A),D(A),P(B),D(B)는 적재 한도 통과(시간은 별도 검사) | https://doi.org/10.1016/j.ejor.2017.05.034 |
| F2 geometry | 컨테이너 2×1×1, 방향 고정 박스 1×1×1 두 개, 두 원점 모두 (0,0,0) | 합계 부피=2이나 overlap fail; (1,0,0)으로 두 번째 원점을 바꾸면 내부/겹침 검사 통과(하역 접근성 별도) | https://data.mendeley.com/datasets/zgpr62n6gj/3 |
| F3 reloading ban | 첫 상태 A=(0,0,0), B=(1,0,0), 두 번째 상태 B 배송 후 남은 A를 (1,0,0)으로 이동 | 각 시점 박스 자체는 feasible이나 no-reload 규칙 실패. 원래 위치 고정은 통과 | https://doi.org/10.1016/j.ejor.2017.05.034 |
| F4 trailer parking | 적재 트레일러 Z를 P에 분리, 트랙터만 Q로 주행 | Z 및 적재 f 위치는 P, 화물을 Q에서 배송하면 fail; 연결 자원 이력 없이 재결합도 fail | https://juangvillegas.com/download/ ; https://link.springer.com/article/10.1007/s10100-020-00690-w |
| F5 dock & production | 같은 도크 1개, 두 차 t=0 도착, 하역 2틱씩, 각 G=1, d=3 | max on-time 1; 두 도크면 2. 공유 도크 non-overlap이 빠지면 잘못 2 | https://github.com/PyJobShop/PyJobShop |
| F6 multi-freight | 한 작지에 두 부품 필수, 각각 A=2/B=4 도착, G=1, d=4 | 외부 C=5 지각. 둘 다 3까지 도착하면 C≤4. 개별 배달 정시를 외부 작지 정시로 세면 fail | 프로젝트 00-PROJECT-BRIEF.md (공개 URL not found); https://pyjobshop.org/stable/ |
| F7 legal state | EU 판 기존 규칙의 한도까지 1틱 남은 운전자, 필수 연속 주행 2틱 | 휴식/허용 교대 없이 2틱 주행 fail; 실제 판의 모든 나머지 법규 유지 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 |
| F8 post-stop delay | 계획 배송/생산 완료 t=7, 원 d=7; 하역 1틱 지연 | 완료 8, 원 d 유지, 기존 약정 위반 또는 대체 계획 기록. 상태만 재계획해도 원 약정 기록 삭제 금지 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py (참고: 재계획 입력 경계) |
| F9 setup triangle | 순서 의존 setup S_AB=1,S_BC=1,S_AC=10, 작업 B가 불가능/후행 | B를 건너뛰면 S_AC=10 적용, shortcut 2 가정 금지 | https://github.com/AlgTUDelft/Decision-Diagrams-for-Single-Machine-Scheduling |
| F10 infeasible request preservation | t=0, 단독 최소 완료 5, d=4인 외부 작지 J와 가능한 다른 작지 | 정시 impossible이지만 J 원 ID·q·d 유지, 후행 완료 비용 청구; 생성기 필터로 J 삭제하면 fail | https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py |

F1/F2/F3은 서로 다른 실패(수량, 순간 형상, 상태간 위치 보존)를 검출한다. 하나의 검사 통과가 다른 검사의 증명이 아니다. F4는 자원 위치 보존, F5/F6은 공유 자원과 외부 생산 완료, F7/F8은 상태 갱신의 법규/시간 조건을 검증한다.

정답지 manifest 제안: source_url, author/year/venue, source_version, source_file/hash, data_license, code_license, unit/timezone, release_definition, deadline_definition, original_ids_and_quantity_hash, resource_model_hash, allowed_operations, policy_information_fields, seed, objective_id, expected_witness, optimum_lower/upper_bound, bound_status, validator_version, transform_recipe, known_defects. 원본을 수정하지 않고 파생 fixture ID에 변환명을 붙인다. 데이터 공급자의 명시적 optimum과 자체 oracle의 결과를 분리한다. 공개 실험 폴더 구성의 근거: https://github.com/PyJobShop/Experiments ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://data.mendeley.com/datasets/zgpr62n6gj/3 . 프로젝트에 현재 manifest가 동일하게 존재하는지: not found.

## 10. 정책 비교 프로토콜과 반증 조건

### 10.1 단계별 실행 (제안)

1. D01의 비삼각부등식 예제와 D02의 독립 solver로 작은 OAS 원 문제를 먼저 재현한다. 원 목적·hard deadline·거절 규칙을 변경하지 않은 팔에서 원 결과를 비교한다. 별도로 후행 필수 TAKT 변환판을 생성하고 exact cohort 및 원 장부를 다시 계산한다.
2. D05의 controller/검증기와 D06의 dispatch/postpone을 독립 샌드박스에서 재현한다. 공개 정보 외 solver 접근 금지, 원본은 must-go/개별 불가능 필터/무제한 차량 가정 유지. 변환판에는 원 외부 요청 생성 기록, 유한 자원, 미종결 장부를 추가하여 원본 점수와 섞지 않는다.
3. D07/D08/D09를 사용하여 arrival replay와 동적 부하를 만들고, request stream hash를 봉인한다. D07의 vehicle state는 새 정책의 상태와 섞지 않는다.
4. D10–D13은 실제 정류장마다 독립 feasibility validator로 replay한다. 적재/시간창 검사, 자원/연결/운전자/화물 상태 증인을 남긴다. 검증된 box coordinates가 없으면 heuristic 출력이 infeasible인지 별도 확정하지 못한 경우 unknown을 표시한다.
5. §7의 실행 fixture 및 §9의 물리 fixture, §6의 적대적 가지를 먼저 통과시킨 후, 기존 게임 정책의 그림자 계측과 동일 시드 짝 비교를 한다. 실제 판의 비용 단가, 수요, 원 납기, 법규, 운전자, 트럭 및 기존 판정 계약을 변경하지 않는다.

### 10.2 측정 지표와 분모

[자체 정의] 실험마다 다음을 기록한다. 모든 단위는 원본 또는 변환 선언에 따른다.

- 고정 코호트 OTIF = 정시 실제 외부 종결 수 / 원래 d가 H 이내인 외부 작지 수. 정시 수량률은 $\sum q_e y_e/\sum q_e$로 별도.
- offline cohort gap = K*−K_policy (건); oracle fraction = K_policy/K* (K*>0일 때만). bound가 [LB,UB]이면 K_policy를 feasible lower bound로 보완하고 exact gap을 주장하지 않는다.
- 약정 위반율 = 이미 committed이고 원 납기가 평가 범위 안에 있는 외부 정시 약정 중 실제 납기 실패 수 / 해당 약정 총수. 약정 0건일 때 NA. 여러 내부 요청이 같은 외부 작지를 중복 집계하지 않도록 id 단위와 약정 단위를 분리한다.
- 구제 가능 긴급 유기 = K_{t,+e}=K_t 이고 원 장부에서 동등 이상 증인이 있는 긴급 작지 중 유보 후 결국 납기 실패한 수 / 해당 구제 가능 긴급 작지 수. 증명 시간초과와 미래 충격으로 인한 실패는 별도 분류. 분모 0이면 NA.
- infeasible 선언 오류 = 정시 불가능으로 선언했지만 동일 정보·자원에서 feasible witness가 존재한 수 / 정시 불가능 선언 수. unknown은 불가능으로 세지 않는다.
- 외부 보존 검사 = 최초/종료 외부 ID, r,d,q,BOM 불변 hash 대조, 유보 후 미배차 count, horizon 끝 열린 작지, 실제 drain 성공·시간, 정류장/화물/자원/법규 위반 count.
- 원 장부 L_H 및 모든 구성요소, 진단 B_H 및 drain 원 장부. 시드 s의 짝 차이 $\Delta L_s=L_{candidate,s}-L_{baseline,s}$, $\Delta O_s=O_{candidate,s}-O_{baseline,s}$ (OTIF fraction 또는 percentage point 단위를 명시). 기준 비용 >0일 때만 상대차를 계산. 실제 허용 margin/표본 수는 기존 계약을 유지하며 여기서 새로 정하지 않는다(세부 값 공개 URL not found).
- 의사결정 latency: wall-clock seconds 및 timeout/unknown 건수; solver hardware, threads, version, time budget 기록. 대회 코드의 controller/시간 제한 재현 구조는 https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/leonlan/dynamic-dispatch-waves ; bound와 raw result 보관의 근거 https://github.com/PyJobShop/Experiments ; https://data.mendeley.com/datasets/zgpr62n6gj/3 .

### 10.3 즉시 반증 기준

| 발견 | 판정 |
|---|---|
| 원 외부 수요/납기/수량/법규/정시 분모 변경 | 실패. 별도 대안 실험 외 인정 불가 |
| 생성기에서 불가능 주문 사전 제거(D05/D01 방식 그대로 적용) | 과부하 검증 실패. 원 요청 테이블 대조 |
| committed/ready/deferred 상태만 바꾸고 미서비스를 숨김 | 실패. 외부 주문 상태 및 drain 비교 |
| 원 장부만 내려가고 미종결 부채·후행 서비스 누락이 원인 | 가짜 개선. §7.2 A 나쁜 대조 |
| 동일 정시 수에 긴급 포함·원 비용 우월 해가 있는데 제외 | 정책 구제 주장 반증. §7.5 B |
| 상대 slack 양수만으로 정시 약정 또는 timeout을 infeasible로 표시 | 증인/인증 오류 |
| 정확한 oracle보다 많은 정시 | 분모/물리 제약/오라클 오류 |
| 차량/트레일러 하나씩 추가 효과와 동시 효과 혼용 | 자원 기여 주장 오류. §7.4 |
| 선점, 무제한 도크, 불법 휴식 생략, 재적재 등 완화로만 개선 | 현행 문제의 개선 아님; 별도 모델 표시 |
| 미래 seed의 실제 요청이나 원 정책의 차량 위치를 직접 사용 | 온라인 정보 누출 |
| 정적 대회 거리/BKS를 TAKT 정시 수/원 비용과 동일 평가 | 목적·제약 불일치 |

### 10.4 무엇을 확립했고 무엇이 남았는가

확립된 자료 범위: 공개 OAS exact 알고리즘/일부 정답, 동적 dispatch 환경과 샘플 기반 온라인 코드, CC BY 공개 DPDP 요청 스트림, 3D 배치와 bound, 스케줄링/물류 시뮬레이션 도구가 존재한다. OAS 정정과 ORTEC의 사전 필터는 공식 저장소에서 확인했다. 공개 저자 패키지의 원 조건에서는 재현에 쓸 수 있으나 TAKT 통합 문제에 대한 보장으로 해석할 수 없다. 근거: https://github.com/AlgTUDelft/Decision-Diagrams-for-Single-Machine-Scheduling ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py ; https://github.com/leonlan/dynamic-dispatch-waves ; https://data.mendeley.com/datasets/5h526jk8j9/1 ; https://data.mendeley.com/datasets/zgpr62n6gj/3 .

자체 계산에서 전량 종결을 유지한 정시 집합 선택의 이점과 숨은 미서비스의 가짜 장부 이점, 긴급 유기의 손실, 비선점의 정보 부족 및 자원 상호작용을 구분했다. 단순 모형에 한한 결과이며 실제 비용 개선률/지역별 차이/현장 약정 안전성은 not found. 일부 출처의 다운로드 파일·라이선스 및 전체 개수도 not found로 남겼다. 정책 채택은 공개 벤치마크 또는 fixture 통과만으로 하지 않고 실제 TAKT 전 판의 원 계약으로 결정한다.

## 11. 이 관점이 우리 사례에 바꾸는 것 — 최종 근거 대응표

| 우리 사례의 변경/권고 | 직접 재사용할 근거 URL |
|---|---|
| OAS exact 정답지와 비삼각 setup 정정부터 반입; 거절 대신 후행 의무를 붙인 별도 변환판 | https://github.com/AlgTUDelft/Decision-Diagrams-for-Single-Machine-Scheduling ; https://doi.org/10.1016/j.ejor.2020.09.042 |
| 외부 요청은 필터 전 ID로 고정하고 must-go와 정시 가능/약정을 분리; 대회와 원 비용 비교 금지 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py ; https://github.com/ortec/euro-neurips-vrp-2022/blob/main/index.html |
| 실제 미래를 차단하고 dispatch/postpone/undecided, 계산 시간의 독립 controller 대조군 구축 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/leonlan/dynamic-dispatch-waves ; https://doi.org/10.1287/trsc.2023.0111 |
| 공개 요청 스트림과 원 정책의 차량 상태를 분리하여 같은 외생 시계열 재생 | https://data.mendeley.com/datasets/5h526jk8j9/1 ; https://data.mendeley.com/datasets/3fwc3twwn6/5 ; https://rinsim.rinde.nl/ |
| 선점 EDF/약정 모델은 독립 회귀, 비선점 트럭 경쟁비로 외삽하지 않기 | https://github.com/MaximeCheramy/simso ; https://link.springer.com/article/10.1007/s10107-020-01469-2 ; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2020.41 ; https://epubs.siam.org/doi/10.1137/S0097539792236882 |
| 트랙터·트레일러·도크 자원 분리 및 작은 exact cohort/긴급 포함 oracle | https://github.com/PyJobShop/PyJobShop ; https://github.com/PyJobShop/Experiments ; https://juangvillegas.com/download/ ; §7–8 자체 실행 |
| 매 정류장 수량/박스 위치/재적재 금지 및 bound 독립 검증 | https://www.mansci.ovgu.de/en/-richtung-desc-sortierung-type-p-532.html ; https://doi.org/10.1016/j.ejor.2017.05.034 ; https://data.mendeley.com/datasets/zgpr62n6gj/3 |
| 데이터/코드 라이선스와 버전·원본/변환 manifest 분리; NC 데이터는 상용 권리 별도 확인 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://creativecommons.org/licenses/by-nc/4.0/ ; https://data.mendeley.com/datasets/5h526jk8j9/1 ; https://zenodo.org/records/14882989 |
| 미서비스의 가짜 이익과 긴급 유기 반증: 원 장부, 부채 진단, drain, 모든 작지 ID 고정 | §7–8 자체 실행; 프로젝트 00-PROJECT-BRIEF.md (공개 URL not found); https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py |
| 실판 법규·장부·기존 계약을 변경하지 않고 짝 비교, 도구 timeout은 unknown | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 ; https://data.mendeley.com/datasets/zgpr62n6gj/3 ; 프로젝트 00-PROJECT-BRIEF.md (공개 URL not found) |
