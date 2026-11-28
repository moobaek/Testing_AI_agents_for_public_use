---
id: E104-webgpt-data
question_id: E104
domain: simulation-evaluation
source: webgpt-data
title: 완화된 용량 제약의 역효과를 검증하는 메타모픽 시험
origin: platform_all/factory_automation_mvp_web/claude/handoff-v813-real-board-fable-20261108.md — 야드 증가 뒤 정지 증가 원인을 검증할 필요
---
# E104 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E104 추가 연구보고서 — 확률적 생산·물류 메타모픽 테스트에 재사용할 공개 증거

조사일: 2026-11-29 (KST). 조사 관점: 공개 데이터, 벤치마크 인스턴스, 정답 오라클, 고정 규칙, 재현 패키지와 경쟁 대회. Deep Research 미사용. GitHub 플러그인으로 기존 총론 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E104/webgpt.md (읽은 blob SHA: 8b6d4e21c53c77d600504d5f1ce4855a56a545b2)를 확인했다. 총론에 이미 있는 FT06, CVRPLIB Set P, OR-Tools 3작업 예제, Graham 기반 6작업 합성 실험을 다시 보고하는 대신 새로운 공개 자료와 다른 종류의 실험을 구성한다.

## 0. 결론 — 하나의 공개 데이터셋으로 전부 입증하지 않는다

**권고:** 네 가지 증거 묶음을 분리해서 채택한다.

| 증거층 | 새로 확보한 자료 | 판정할 수 있는 것 | 판정하면 안 되는 것 |
|---|---|---|---|
| E1 작은 정답지 | PyVRP 재적재 예제 + 완전열거, PSPLIB j30 | 적재량/선행 제약/기존 해 유지 및 최적 목적값 | 실제 온라인 배차 성능의 보장 |
| E2 결정 시점과 정책 | EURO Meets NeurIPS 2022 동적 VRP, RinSim | 정보 공개 시점, 고정 기준규칙, 사건 재생 및 실행 가능성 | 사후 모든 정보로 만든 해의 온라인 실현 가능성 |
| E3 분포 변화와 생산 연계 | SVRPBench, SMT2020/SMAT2022 | 교통 불확실성, 배치·부하 변화, 공정과 운송의 상호작용 | 실제 BMW/Škoda/현대차의 모집단 효과 |
| E4 실험 및 결함 | SimOpt 재현 아카이브, PyVRP 버전별 수정 기록, Defect4MR | 반복실험 분리, 결함 분류, 독립 검증기와 검출력 평가 | 모든 결함의 검출력 또는 보편 오경보율 |

원 제공처:
- E1: https://pyvrp.org/stable/notebooks/reloading.html ; https://www.om-db.wi.tum.de/psplib/getdata.php?mode=sm
- E2: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://rinsim.rinde.nl/
- E3: https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html ; https://github.com/kwoo-lee/SMAT2022
- E4: https://github.com/INFORMSJoC/2022.0011 ; https://github.com/PyVRP/PyVRP/releases ; https://zenodo.org/records/21203425

이번 조사에서 공개 4고객 재적재 예제의 원래 적재량에서 완전열거 최적값 2,136을 독립 계산했다. 고정 최근접-적재가능 배차는 2,652였다. 적재량을 15에서 20으로 늘린 뒤, 새로운 합성 확률 모집단을 열거하면 정상 휴리스틱도 일부 실현에서 악화한다. 개발 분포 625개 및 별도 배치·수요 분포 1,296개의 전체 실현을 계산한 결과 정상 악화 비율은 각각 19/625=3.04%, 355/1296=27.39%이다. 이 수치는 공개 예제를 출발점으로 이번에 만든 **합성 실험의 계산 결과**이지 원 논문이나 실제 공장의 측정값이 아니다. 원 입력 출처와 실행 코드, 분모, 반증 조건은 5~7절에 있다.

특히 개발 분포의 정상 악화율로 보정한 검정을 새 분포에 그대로 적용하면 30짝에서 오경보가 약 98.03%가 된다. 따라서 정상 악화율을 학습해 넣는 것만으로도 외부 일반화가 되지 않는다. 독립 경로/적재/장부 검증은 이 실험에서 그런 정상 성능 변동을 결함으로 잘못 분류하지 않았다. 단 두 가지 명시적 결함에 한정한 결과다.

판정 표기: **확립**=명시 조건의 정리/정의; **공개 관측**=문헌 또는 제공자의 실험; **관행**=공개 도구가 구현한 절차; **제안/자체 계산**=이번 설계나 실행; **미확립**=실제 이전 가능성 등 확인되지 않은 주장; **not found**=요청한 정보의 공개 근거를 확인하지 못함(존재하지 않는다는 뜻 아님).

## 1. (a) 공개 자료를 평가 계약으로 바꾸는 방법

### 1.1 평가 대상 및 의사결정 시점

프로젝트의 내부 설명(제공된 프로젝트 브리프, 2026-11-28; 외부 공개 URL: not found)을 사전조건으로 사용한다. 자동차 입고물류는 차량·공장·재고·작지와 유한 평가기간을 가지며, 기존 정책과 변경 정책을 짝지은 시드로 평가한다. 브리프의 30초 틱 및 Leipzig 24,780틱은 내부 정의이며 외부 검증값이 아니다. 아래는 공개 벤치마크의 의미를 이 프로젝트에 연결하기 위한 연구 제안이다.

$$
a_t=\pi_\theta(H_t,u_t),\quad H_t=(x_0,a_0,x_1,\ldots,x_t,\mathcal I_t),\qquad a_t\in A(x_t,Q,m).
$$

t는 결정 시점(틱), x_t는 관측 상태, I_t는 시점 t까지 공개된 주문/고장/예보, u_t는 정책 자체의 난수, a_t는 출발·경로·적재·대기·재배차 등의 선택, Q는 차량 1대의 적재 상한(수량 단위), m은 사용 가능 차량 수(대), A는 현 시점의 실행 가능 행동 집합이다. 정책이 볼 수 있는 정보와 시뮬레이터가 생성한 미래 사건 원장은 별도 보관한다.

동적 VRP 대회 quickstart는 주문이 시차를 두고 공개되는 환경과 과거 정보를 사용하는 배차 기준규칙을 분리하고, 미래를 다시 읽는 사후 해를 참가 전략으로 인정하지 않는다. 그러므로 실제 코드로 이 정보 계약을 시험할 수 있다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/

| 자료 | 결정 직전 정보 | 관측 단위 | 금지하거나 분리할 것 |
|---|---|---|---|
| PyVRP 소형 정적 입력 | 모든 고객 좌표·수요가 이미 공개 | 한 인스턴스의 전체 경로 | 이를 온라인 고장·수요 예견성 검증이라고 부르는 것 |
| EURO 동적 VRP | 각 epoch에 공개된 주문과 그때 알려진 조건 | 독립 문제 인스턴스/사건 실현, 그 안의 epoch는 결정 기록 | 미래 주문을 읽어 정당한 온라인 기준규칙이라 주장 |
| SVRPBench | 해당 버전·문제 유형에서 허용하는 입력/샘플 | 독립 인스턴스와 외생 시드 블록 | 같은 인스턴스의 여러 해를 새로운 배포 시나리오로 세기 |
| SMAT2022 | 정책이 관측하는 현재 lot·차량·설비 상태 | 독립 fab 실행; lot/이동은 하위 단위 | 동일 실행 내 이동들을 독립 실행으로 간주 |
| SimOpt | 고정 문제 및 실행 예산, 솔버가 실제로 얻은 관측 | 독립 macroreplication, 최종 추정용 postreplication 분리 | 개발/선택에 쓴 반복을 독립 검증으로 다시 세기 |

출처(자료별 운영 의미): https://pyvrp.org/stable/notebooks/reloading.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/yehias21/svrpbench ; https://informs-sim.org/wsc22papers/339.pdf ; https://github.com/INFORMSJoC/2022.0011 . 관측 단위 및 금지 사항은 이들 자료를 이용하는 본 보고서의 평가 계약이다.

### 1.2 배포 모집단과 불확실성 — 자료 파일의 개수는 곧 표본수가 아니다

권고하는 두 추정량:

$$
D_{hr}=Y_{1,hr}-Y_{0,hr},\qquad \widehat{\Delta}_{P}=\sum_h w_h\overline D_h,\qquad
\widehat{SE}(\widehat\Delta_P)=\sqrt{\sum_h w_h^2s_h^2/n_h}.
$$

h는 사전에 고정한 공장/부하/고장 종류/심각도 층; r은 독립 외생 사건 실현에 해당하는 시드 짝; Y는 손실(비용단위/판 또는 틱/판); D는 후속-기준 차이; w_h는 실제 배포층 확률(합 1); n_h는 독립 시드 짝 수; s_h는 짝차이의 층내 표준편차. SE 식은 독립 층 및 고정 가중치 가정하의 분산 합성에서 유도된다. 층간 공통 시드·공유 기준이 있으면 공분산을 포함한다. 기준판이 공유되는 동일 블록에서 여러 정책을 동시에 재표집해야 한다. 예를 들어 D_j=Y_j-B, D_k=Y_k-B이면 Cov(D_j,D_k)=Cov(Y_j,Y_k)-Cov(Y_j,B)-Cov(Y_k,B)+Var(B)이다. 근거 및 구현 참조: Eckman, Henderson & Shashaani (2023), Diagnostic Tools for Evaluating and Comparing Simulation-Optimization Algorithms, INFORMS Journal on Computing 35(2), 350–367, https://doi.org/10.1287/ijoc.2022.1261 ; 같은 저자들의 SimOpt 아카이브 https://github.com/INFORMSJoC/2022.0011 ; 층 가중치 일반 원칙 https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx .

독립 단위는 질문별로 다르다. 특정 판의 개선 추정은 독립 시드 짝, 새로운 공장에의 일반화는 독립 공장/시나리오 클러스터 및 내부 반복, 검정의 오경보/검정력은 독립 테스트 스위트가 단위다. 희귀 고장을 과대표집한 자료는 스트레스 모집단이지 배포 분포가 아니다. 실제 w_h와 그 추정오차: not found. 이 경우 균등 가중 결과를 배포 개선율이라고 부르지 말고 각 층의 효과와 CI, 가중치 민감도를 저장한다.

OTIF의 분모는 내부 정의에 맞게 고정: J_T={평가기간 안에 납기가 도래한 작업지시}, O=Σ_(j∈J_T) 1(정시 완량 완료)/|J_T|. 빈 코호트는 NA로 둔다. 종료 미완료 주문 비용과 차량 의무 보유비가 원래 정의대로 비교되는지 별도 검사한다. 공개 경로 벤치마크가 이 프로젝트의 장부 정의를 인증한다는 자료는 not found. 프로젝트 장부의 출처는 내부 브리프이고 공개 URL은 not found.

## 2. (b,d) 정답을 얻는 공개 벤치마크와 경계

### 2.1 PSPLIB — 선행관계와 공유 용량

R. Kolisch & A. Sprecher (1996), PSPLIB — A project scheduling library, European Journal of Operational Research 96, 205–216. 공식 페이지 https://www.om-db.wi.tum.de/psplib/library.php ; 다운로드 https://www.om-db.wi.tum.de/psplib/getdata.php?mode=sm .

- 접근: Single Mode Data Sets에서 j30 TGZ/ZIP 및 OPT를 함께 받는다. HRS는 실행 가능한 휴리스틱 값, LB는 하한으로 분리되어 있다. ProGen 생성 사례이므로 현실 공장 실측 로그와 구분한다.
- 크기: j30 480/480 최적해 확인, j60 480 중 382, j90 480 중 375가 최적값 확인이라는 공식 표를 열었다. j120은 전체 600이며 열린 페이지 89, 별도 검색 시점 표 90으로 달랐다. 현재 스냅샷과 날짜를 고정하지 않은 숫자를 하나로 통일하지 않는다.
- 권리: 원 사이트는 연구자가 평가에 내려받아 사용할 수 있다고 설명한다. 데이터의 명시적 SPDX 또는 상업적 재배포 라이선스: not found. 출처/해당 허용 범위를 기록하고 원 압축자료의 재배포는 권리 확인 전 보류한다.
- 강점: 여러 공정이 병렬로 진행되고 자원을 공유하는 생산/도크 추상화. 원본 정답지와 독립 solver의 값 비교, 용량 Q 또는 자원 벡터만 변화한 후의 feasible-set 포함관계 검증에 적합.
- 제한: j30 정답지는 원 입력용이다. 용량 변경 인스턴스의 정답지가 자동으로 주어지지 않는다. 확률 고장/동적 주문/도로·재고·법규·비용 장부 전체 검증자료는 아니다. 변환 후 공개 정확해/고정 dispatch 결과 쌍: not found.
- 고정 규칙 참고: Kolisch의 serial schedule generation 관련 공개 핸드북 장 https://www.om-db.wi.tum.de/psplib/files/handbook1.pdf (서지/검색 공개 부분 확인, 전체 장과 예제 표를 재실행하지 않았으므로 본 장의 사례 수치 인용 없음). 독립 구현 시 ID로 동률을 결정하고 선행조건을 만족하는 활동을 가장 이른 자원 가능 시각에 배치하는 식으로 명세한다.

RCPSP의 재사용 가능 수학 모델(확립된 정적 제약의 표기, MiniZinc 공개 모델에서 확인): https://github.com/MiniZinc/minizinc-benchmarks/blob/master/rcpsp/rcpsp.mzn .

$$
\min C_{\max},\quad C_{\max}\ge s_i+d_i,\quad s_j\ge s_i+d_i\ (i\prec j),\quad
\sum_i a_{ir}\mathbf1(s_i\le t<s_i+d_i)\le Q_r.
$$

i,j는 활동 ID, r은 재생가능 자원 종류, s_i는 시작시간, d_i는 작업시간(정수 시간단위), a_ir는 활동이 자원 r에서 동시에 차지하는 단위, Q_r는 용량(자원 단위), C_max는 최대 종료시간. 실제 공장 공정·도크 모델의 일부를 이 제약으로 투영할 수 있으나 모델 전체와 동일하지 않다.

추가 자료: Ghent University OR&S는 여러 RCPSP 계열의 변형과 best-known solutions를 안내한다. 해당 페이지는 CV 623개(정확 절차에 어려운 사례), sD 390개(휴리스틱에 어려운 사례), MH 461개(매트휴리스틱에 어려운 사례) 등을 설명하며 원본 및 구조를 변화시킨 버전도 안내한다. 정확한 용량 변경 전후 쌍의 전체 optimum 검증은 not found. https://www.projectmanagement.ugent.be/research/data . 라이선스와 개별 파일 크기: not found. 개발 샘플 선택 편향을 줄이는 별도 후보이지 정답 보증 집합으로 일괄 승인하지 않는다.

### 2.2 PyVRP — 작지만 완전탐색 가능한 공개 운송 예제

N.A. Wouda, L. Lan & W. Kool (2024), PyVRP: A High-Performance VRP Solver Package, INFORMS Journal on Computing 36(4), 943–955. https://doi.org/10.1287/ijoc.2023.0055 ; 논문 당시 패키지 https://github.com/INFORMSJoC/2023.0055 ; 개발 코드/라이선스 https://github.com/PyVRP/PyVRP .

- 접근: pip install pyvrp 또는 버전 고정 저장소, 공개 reloading 튜토리얼 https://pyvrp.org/stable/notebooks/reloading.html . 튜토리얼 검색 결과의 입력 및 v0.14.0 출력 본문을 확인했으나 페이지 재열기 cache miss. 아래 정수 입력을 별도로 직접 계산했다.
- 크기: 원 예제 1 depot, 4 clients, 1 vehicle, 용량 15, 최대 reload 2회(최대 3 trips), Manhattan distance. 문서 출력은 2 trips, best-found cost 2136. 이는 휴리스틱 산출값이지 해당 문서만으로 최적성 인증은 아니다. 5절에서 완전열거로 별도 인증.
- 권리: 코드 MIT. 예제는 공개 공식 튜토리얼의 숫자이며 좌표와 수요의 독립 데이터 라이선스/상업적 원자료 출처: not found. 이 보고서는 출처를 표시한 소규모 예제 수치만 재현하며 원 코드 복제 없음.
- 활용: 소량 재적재와 용량 변화, 누락 주문, 같은 경로가 후속 용량에서도 실행되는지, 거리 장부 독립 검산.
- 한계: 정적 수요, 차량 한 대, 단일 depot의 인공 좌표. 실제 km/초/원으로 해석하면 안 된다. 원 예제에는 확률적 실시간 혼잡, BOM, 납기 지연 비용, 법정 휴식이 없다.
- 알려진 결함/변경: 공개 릴리스의 v0.12 계열 수정 항목에 빈 trip(#812), 초기 적재 평가(#813), 재적재 중 depot time window(#852), 빈 route 비용/성능(#853), 출발이 release time을 준수하지 않는 문제(#895)가 기록되어 있다. 예: #853 수정은 v0.11.3에도 역이식됨. v0.13 계열에서 탐색 방식이 hybrid genetic search에서 iterated local search로 바뀌었고 v0.14.0에서는 depot visit 및 route/activity 자료구조가 변경됐다. 그러므로 논문 당시 버전과 현재 구현을 같은 알고리즘이라 부르지 않는다. 출처 https://github.com/PyVRP/PyVRP/releases ; 관련 이슈 https://github.com/PyVRP/PyVRP/issues/853 ; https://github.com/PyVRP/PyVRP/pull/852 ; https://github.com/PyVRP/PyVRP/pull/895 . 릴리스 노트 기반 확인이며 해당 버그의 원본 재현 실행 및 TAKT 존재 여부는 not found.

중형 비교 자료: 공식 benchmark 표는 버전별 BKS 대비 평균 격차를 10개 시드에 대해 제공한다고 설명한다. https://pyvrp.readthedocs.io/en/stable/setup/benchmarks.html ; 인스턴스 제공처 https://github.com/PyVRP/Instances ; benchmark 도구 https://github.com/PyVRP/Bench . 저장소 표기의 MIT와 원 수집 인스턴스의 개별 권리/출처를 구분한다. BKS(best known solution)는 증명된 optimum과 동의어가 아니다. 정확해가 없는 항목은 BKS 대비 거리만 보고한다.

### 2.3 VRPSolverEasy — 작은 정적 정확 오라클을 확장하기 위한 도구

N. Errami, E. Queiroga, R. Sadykov & E. Uchoa, VRPSolverEasy: A Python Library for the Exact Solution of a Rich Vehicle Routing Problem, INFORMS Journal on Computing 36(4), 956–965 (2023 온라인, 2024 권호). https://doi.org/10.1287/ijoc.2023.0103 ; 논문 재현 코드 https://github.com/INFORMSJoC/2023.0103 ; 개발 저장소 https://github.com/inria-UFF/VRPSolverEasy .

- 접근/권리: MIT 스냅샷에는 코드, data, demos, results, scripts가 있다. 해당 README는 Python ≥3.6, pip install . 후 BaPCod 배포판을 별도로 요청하고 OS에 맞는 바이너리를 넣으라고 명시한다. https://bapcod.math.u-bordeaux.fr/ . 백엔드 이용조건/상업 사용권: not found(별도 확인 필요). MIT 프런트엔드만 보고 완전 무제한 오픈소스 스택이라고 결론 내리지 않는다.
- 크기: README의 7개 위치(1 depot+6 고객), 최대 6 차량, 용량 1100인 예제 확인. 전체 data 폴더 인스턴스 수 및 압축 크기: not found.
- 알고리즘: branch-cut-and-price 정확 해법의 인터페이스. 용량, 시간창, 여러 depot 등 지원; 하한을 개선하는 데 강점을 두며 시간 제한 내 feasible incumbent를 찾지 못할 수도 있음을 README에서 설명한다.
- 사용법: 각 원본/변환 후 입력에 대해 독립 경로 검증기와 함께 사용. 하한 L, 상한 U, 상태(OPTIMAL/시간제한/미해결), 제한시간 및 solver 버전 저장.
- 알려진 제한: 이 인터페이스만으로 확률적 다단계 공장 물류를 직접 모델링/최적화할 수 있다는 근거: not found. 이번 조사에서는 실제 바이너리 설치 및 실행을 하지 않았다.

정확성 계약(수학적 도출): 같은 목적 J(z)와 제약에서 Q1≥Q0이면 원 계획을 그대로 허용할 때 F(Q0)⊆F(Q1), 따라서 J*(Q1)≤J*(Q0). 실제 발견한 feasible 해의 값 U0,U1만으로 이 관계의 위반을 단정하지 않는다.

$$
L(Q)\le J^*(Q)\le U(Q),\qquad
L(Q_1)>U(Q_0)+\epsilon\ \Rightarrow\ \text{계약/오라클 불일치}.
$$

J*는 최소 목적값, L은 유효 하한, U는 독립 검증한 실행 가능 해의 값, ε은 수치 허용오차(목적 단위). 정수 거리의 아래 실험은 ε=0. 원 계획의 임베딩으로 U(Q1)≤U(Q0)인 후보를 만들 수 있어야 한다. 단 새 차량 구입비를 강제 추가하거나 작업/납기/법규/기간을 함께 바꾸면 동일 목적 또는 집합 가정이 깨진다. 방법론 근거: https://doi.org/10.1287/ijoc.2023.0103 ; RCPSP 공개 모델 https://github.com/MiniZinc/minizinc-benchmarks/blob/master/rcpsp/rcpsp.mzn . 정리는 집합 포함으로 직접 증명된다.

### 2.4 실제 확률 수요 VRP의 정확해 문헌 — 수치의 전이 제한

A.M. Florio, R.F. Hartl & S. Minner (2020), New Exact Algorithm for the Vehicle Routing Problem with Stochastic Demands, Transportation Science 54(4), 1073–1090. https://doi.org/10.1287/trsc.2020.0976 ; 공개 초록/연구자 기관 https://research.tue.nl/en/publications/new-exact-algorithm-for-the-vehicle-routing-problem-with-stochast/ ; 사전출판 https://arxiv.org/abs/1806.08549 .

출판사 초록은 76 nodes까지 5시간 미만, 장시간 실행에서 148 nodes까지 풀었으며, 해당 확률 수요 및 재적재 문제의 확률적 해가 결정론적 대용 문제 해보다 최대 10% 저렴했다고 보고한다. 최대값은 보편 평균이 아니며 노드 수는 논문의 nodes이지 차량 수/고객 수와 임의 동일시하지 않는다. 수요를 실제로 어떻게 관측/재적재하는지의 정보 계약이 동일할 때만 의미 있는 비교다. 비용 절감 분모는 결정론적 대용 해 비용을 기준으로 해석하는 문헌의 상대 개선이며, 세부 실험별 분모·전체 결과·원자료 접근권·별도 공개 코드/라이선스 및 작은 인스턴스별 정확값 파일: not found(이번 검색에서 확인되지 않음). 따라서 공개 오라클 우선순위는 실제 다운로드 및 검산이 가능한 위 자료가 앞선다.

## 3. (a,c,d) 동적·확률적·생산물류 실험에 재사용할 자료

### 3.1 EURO Meets NeurIPS 2022 Vehicle Routing Competition

대회 주최자 자료(2022, EURO/NeurIPS workshop): https://ortec.github.io/euro-neurips-vrp-2022/ ; quickstart https://github.com/ortec/euro-neurips-vrp-2022-quickstart . README의 quickstart 제작자는 Wouter Kool, Danilo Numeroso, Abdo Abouelrous, Robbert Reijnen으로 기록되어 있다.

| 항목 | 확인 사항 |
|---|---|
| 접근 | 공개 repository clone 후 install.sh, controller.py, solver.py; instances, baselines, papers, results 제공. Python과 C++ 컴파일 필요 |
| 이용 조건 | 데이터 CC BY-NC 4.0, 코드 MIT (README 명시). 상업적 TAKT 제품에 원 데이터를 포함하는 것은 별도 허가 검토 |
| 규모 | 공개 실행 예시 파일명 ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt; n458/k35는 파일명 표기이며 실제 행 수/차량 상한의 의미는 parser 검증 필요. 전체 공개·숨은 평가 인스턴스 수와 압축 크기: not found |
| 기준규칙 | greedy는 현재 epoch 주문 모두 dispatch, lazy는 지금 보내야 하는 요청만, random은 must-go 외 요청을 독립 확률 0.5로 선택. 이후 HGS-VRPTW로 정적 하위 문제 해결 |
| 정상/홀드아웃 | public leaderboard 뒤 상위 10팀이 새로운 숨은 입력으로 최종 평가되는 대회 구조. 현재 숨은 입력 전체 획득 가능성: not found |
| 한계 | 정적 HGS를 미래를 포함한 문제에 적용하는 사후 oracle은 온라인 전략이 아니며, 주최자가 항상 다른 기준보다 좋은 값을 찾는 것도 아니라고 경고. 따라서 hindsight HGS는 엄밀한 하한이 아님 |
| 알려진 결함/제한 | 주최자 설명에 DQN 기준이 실제로 greedy를 학습한 경우와 제한적인 훈련이 명시됨. 고정 규칙은 같아도 하위 HGS 시간 제한/난수로 경로는 달라질 수 있음. 일반 버그 실증·버전별 완전 정답표: not found |

출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ .

재현 실행 예시(공식 README의 명령 형태를 참고; 실제 이번 조사에서는 실행하지 않음):

~~~sh
git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart.git
cd euro-neurips-vrp-2022-quickstart
git rev-parse HEAD
# 가상환경과 C++ 빌드 도구를 준비한 뒤
./install.sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh
~~~

권고: controller/environment/검증기 버전을 해시로 동결하고, policy 입력에 제공된 주문 ID 목록을 각 epoch마다 기록한다. 이후 미공개 주문만 수정한 동일 이력에 대해 결정이 유지되는지 검사한다. 용량 변경 MR은 실제 대회 원 규칙이 아니라 여기에서 새로 설계하는 변환이며 원 입력과 변환 입력을 구분한다. 비공개 데이터의 복제/정답 유출을 하지 않는다.

### 3.2 SVRPBench — 확률적 이동시간과 분포 이동

A. Heakl, Y.S. Shaaban, S. Lahlou, M. Takac & Z. Iklassov (2025), SVRPBench: A Realistic Benchmark for Stochastic Vehicle Routing Problem, Advances in Neural Information Processing Systems 38, Datasets and Benchmarks Track. https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html ; https://arxiv.org/abs/2505.21887 . 제공처: https://github.com/yehias21/svrpbench ; https://huggingface.co/datasets/MBZUAI/svrp-bench .

- 규모/다운로드: 논문 초록의 500개 초과 인스턴스, 10~1,000 고객 범위는 repository 안내와 일치한다. Hugging Face data 폴더에서 495 kB test parquet 1개 및 MIT 표시 확인: https://huggingface.co/datasets/MBZUAI/svrp-bench/tree/main/data . 전체 생성기 자산 및 원 외부 데이터의 크기와 권리: not found.
- 접근: Python datasets.load_dataset("MBZUAI/svrp-bench", split="test")로 읽도록 카드에 명시. 실제 행 수, subset별 크기, 스키마, SHA256을 수집하는 아래 코드 예시는 실행하지 않았다.
- 권리: HF 카드 MIT, 코드 repo에 LICENSE 파일 및 MIT 안내. 제3자 원 지리/교통 데이터 및 생성기 입력의 재사용 조건은 별도 확인. 카드에 나오는 MIT가 다른 모든 원본의 권리를 보장한다고 가정하지 않는다.
- 내용: 시간대 교통, 로그정규 지연, 사고 발생 확률, 고객 시간창과 복수 depot/차량 조건을 합성·표현한 벤치마크. 데이터·평가 파이프라인에 최근접+2opt, Tabu, ACO, OR-Tools 및 RL 기준을 안내한다.
- 알려진 데이터 품질 확인사항: HF 카드 YAML의 size_categories 10K<n<100K와 파일 목록 UI의 <1K는 서로 일치하지 않는다. 카드 샘플에도 수요 85와 vehicle_capacities [40.0]가 같이 나타난다. 해당 subset의 수요 분할 허용/차량 용량 매핑을 확인하지 않고 이를 infeasible 또는 잘못된 데이터라고 단정할 수 없다. 우선 schema, 누락, 개수, 실제 용량 정책을 검사해야 한다. 카드 https://huggingface.co/datasets/MBZUAI/svrp-bench/blame/main/README.md ; 샘플 https://huggingface.co/datasets/MBZUAI/svrp-bench/blob/4a79ade38f663edaefa62e34e7c2ea330a2e15da/README.md .
- 한계: 실제 도시 교통이나 산업 출고 모집단의 원표본이라는 보증은 없다. 모든 인스턴스의 정확 optimum 및 동일 외생 시드에서 Q 증가 전후 고정 규칙 답지: not found. 논문 초록의 RL(POMO/AM) 분포 이동 시 20% 초과 성능 저하 보고는 해당 평가에 대한 관측이며, 여기서 원 표의 상세 분모까지 확인하지 못했으므로 이를 우리 비용 효과량에 대입하지 않는다. 출처 위 NeurIPS 초록과 GitHub.

제안 데이터 수집 전검사:

~~~python
from datasets import load_dataset
from collections import Counter
ds = load_dataset("MBZUAI/svrp-bench", split="test")
print(len(ds), ds.features)
print(Counter(ds["subset_name"]))
# 실제 split과 버전 해시를 고정하고 demand/capacity의 의미를 확인한 뒤,
# 전체 고객 서비스·시간창·용량 검증기를 적용한다.
~~~

이 자료의 적합한 역할은 작은 오라클을 통과한 테스트의 외부 분포 스트레스 시험이다. 평가 분모는 고객 수, 독립 인스턴스 수, 사건 실현 수, 기준규칙 별 실행 수를 별도 필드로 저장한다. 원 코드와 데이터의 전체 재실행 및 실제 결함 확인은 not found.

### 3.3 RinSim — 재생 가능한 사건 시나리오와 비교 실험

R.R.S. van Lon & T. Holvoet (2012), RinSim: a simulator for collective adaptive systems in transportation and logistics, 6th IEEE International Conference on Self-Adaptive and Self-Organizing Systems (SASO), 231–232. 추가 저자 논문 (2017), When do agents outperform centralized algorithms?, Autonomous Agents and Multi-Agent Systems. 공식 개발자 페이지 https://rinsim.rinde.nl/about/ ; 기능 https://rinsim.rinde.nl/ .

| 항목 | 내용 |
|---|---|
| 취득 | 공식 페이지 링크의 Java 소스 및 Maven Central; 저자는 사용 버전별 Zenodo 인용을 권고 |
| 라이선스 | Apache 2.0, https://rinsim.rinde.nl/about/ |
| 기능 | 이산시간 시뮬레이션, pickup/delivery·AGV, 사건열을 scenario로 저장/로드, 분포 기반 생성, 문제와 해법 분리, 요인실험 지원 |
| 규모 | 원 시나리오 집합의 전체 수·정확해 수·압축 크기: not found. 도구이므로 설치 버전별로 scenario 수를 정한다 |
| 적용 | 같은 scenario 이벤트 로그 재생, 차량 ID 변환, 외생 요청 변경의 영향, 한 독립 시드 블록에서 여러 배차 정책 비교 |
| 한계 및 결함 | 차량 경로/픽업·납품 수준의 검증 도구이지 TAKT 다단계 재고·생산 비용 오라클이 아니다. 특정 공개 버그-정상 시나리오 쌍과 검출력 실측: not found |

권고: 엔진 구현을 직접 이식하기보다 원본 이벤트 시나리오/결과의 인터페이스를 참고한다. 외생 입력을 먼저 봉인하고 상태복원 여부 및 정책별 난수 키를 분리한다. 같은 물리 사건을 두 엔진이 같은 의미로 모델링하지 않는다면 수치 동등성 MR은 성립하지 않는다.

### 3.4 SMT2020 + SMAT2022 + 재현 코드 — 공정·운송 결합

D. Kopp, M. Hassoun, A. Kalir & L. Mönch (2020), SMT2020—A Semiconductor Manufacturing Testbed, IEEE Transactions on Semiconductor Manufacturing 33(4), 522–531. https://doi.org/10.1109/TSM.2020.3001933 ; 원 제공처 https://p2schedgen.fernuni-hagen.de/index.php/downloads/simulation .

K. Lee, S. Song, D. Chang & S. Park (2022), A New AMHS Testbed for Semiconductor Manufacturing, Winter Simulation Conference, 3318–3325. https://informs-sim.org/wsc22papers/339.pdf ; 데이터 https://github.com/kwoo-lee/SMAT2022 ; 학회 공식 목록 https://informs-sim.org/wsc22papers/by_area.html .

| 항목 | 검증한 내용 및 활용 |
|---|---|
| 데이터 접근 | SMT2020 제공처 및 SMAT2022 repository의 XLSX 4개 모형(HVLM, LVHM, HVLM_E, LVHM_E), AMHS 속성 및 설명 문서. ZIP/clone 가능 |
| 권리 | 저자는 연구용 공개 이용을 명시; 데이터의 명시적 재배포/SPDX/상업 이용 조건 not found. 제공자가 안내한 PINOKIO는 상용 제품의 Windows demo이며 오픈소스라고 볼 근거 없음 |
| 규모 | SMAT 논문 dataset 4의 표 3: 105 toolgroups 및 1,068 tools, 500 OHT 배치, 242~583 process steps(제품별). 4모형 전체 용량 및 파일 바이트 수: not found |
| 원 논문 조건 | dataset 4 독립 5회, 2년 시뮬레이션 중 1년 warm-up 제외, 저자 환경(i9-12900K, 32GB DDR5, RTX3080Ti)에서 실행당 84시간 보고 |
| 검증 가능 | tool/port/buffer/rail/vehicle 역할과 공정 전후 이동 이벤트, 이동시간의 대기·주행 분리, 차량 부하와 공정 cycle time |
| 검증 불가 | 자동차 지역 간 트럭 밀크런, 운전시간 법규, 품목별 공급계층/부품 장부, 증차의 정확 최적값 |
| 알려진 모형 제한 | 원 SMT2020은 상세 AMHS 모델이 부족하고 운송시간을 단순 가정, SMAT2022가 레이아웃 및 차량을 명시적으로 추가한 목적이다. repo 설명은 추가 sheet 수를 8이라 쓰나 열거된 이름은 9개(Address, Rail, Bay, Equipment, PortType, Port, VehicleType, Vehicle, ZCU) — 파일 스키마 실제 검증 필요. 문서상의 불일치이지 원 데이터 결함으로 단정하지 않음 |

원문 4절 및 표 4의 수치(5회 반복, 위 모델·기간 조건; 단위 sec/운송건의 범주별 평균): 전체 평균 운송 71.31초, BayCount=0의 평균 42.61초(순수 이동 35.71, 대기 6.90), BayCount=10+의 평균 209.75초(순수 이동 187.00, 대기 22.75). 원문 Table 4의 3 bay 115.82초와 4 bay 114.48초처럼 범주별 평균이 엄격 단조가 아니기도 하다. T2T 비율 약 60%를 보고한다. T2T=직접 장비→장비 이동 건수/총 이동 건수, 본 연구에서 퍼센트로 표현할 때 100을 곱한다. 분모의 절대 건수 및 원 반복별 결과는 not found. 저자들은 SMT2020의 5~10분 균등 운송 가정과 비교하지만, 이는 서로 다른 모형의 결과 비교이지 실제 현장의 독립 측정치가 아니다. 출처 https://informs-sim.org/wsc22papers/339.pdf (p.3323 표 4 이미지 직접 확인; p.3322 표 3은 공개 텍스트 확인, 해당 페이지 이미지 가져오기는 실패). 전이 조건: 동일 layout/bay/차량/교통규칙/기간/단위 및 이동 정의일 때만 비교하고, 해당 조건이 달라지면 모형 차이 검증의 사례로만 사용한다.

재현 코드: PySCFabSim 공개 저장소 https://github.com/prosysscience/PySCFabSim-release 에 FIFO와 CR 규칙의 reproduce_dispatcher_experiments.sh가 명시되어 있으며 코드 LICENSE는 MIT로 표시되어 있다(https://github.com/prosysscience/PySCFabSim-release/blob/master/LICENSE). dataset은 별도 SMT2020 제공처에 연결한다. 전체 코드 LOC/원 시드 집합 수: not found. 이 코드가 모든 SMAT2022 철도/차량 기능을 그대로 제공한다고 주장하지 않는다.

추가 연결 후보: LogiFabSim은 PySCFabSim에 통합 fab 생산·물류와 동적 혼잡 계수를 연결하는 확장 코드라고 README가 설명한다. 접근 https://tlscm.mw.tu-dresden.de/scm/repo/git/LogiFabSim/code/sources/da2032c9bd0289fc8b9b8c7831cb81f8096439b4/README.md/ ; README는 main.py 실행과 SMT2020/SMAT2022 자료를 안내한다. 코드 라이선스, 인스턴스 수, 독립 검증 결과 및 실행 성공 여부: not found. 오픈소스라고 확정하기 전에 권리와 실제 의존성을 확인한다. 해당 자료는 이번에는 후보 판정만 한다.

## 4. (c,e) 재현 가능한 실험 및 결함 데이터

### 4.1 SimOpt — 외부 반복실험을 통해 결과 선택과 평가를 분리

D.J. Eckman, S.G. Henderson & S. Shashaani (2023), SimOpt: A Testbed for Simulation-Optimization Experiments, INFORMS Journal on Computing 35(2), 495–508. https://doi.org/10.1287/ijoc.2023.1273 ; 재현 아카이브 MIT https://github.com/INFORMSJoC/2022.0011 ; 소프트웨어 DOI https://doi.org/10.1287/ijoc.2023.1273.cd ; https://doi.org/10.5281/zenodo.7468744 ; 최신 개발 https://github.com/simopt-admin/simopt .

- 접근/크기: repo 스냅샷, experiments/results/data_farming_experiments/scripts; Python simoptlib 패키지. README의 예제는 Random Search를 Continuous Newsvendor에서 10 macroreplications, 추천 해마다 200 postreplications로 설명한다. 이는 도구 사용 예이지 물류에 권장되는 최소 표본수는 아니다. 아카이브 전체 문제 수 및 파일 총 바이트: not found. 현재 모델 목록에 stochastic activity network, (s,S) inventory, facility sizing, network queue 등 포함: https://simopt.readthedocs.io/en/latest/models.html .
- 재현 기능: 난수 stream/substream/subsubstream, 공통난수, bootstrap 불확실성 및 실험 요인 관리. 최적화 중 관측/최종 해 평가 반복을 구별하는 관행의 구현 예다.
- 알려진 제한: 최신 릴리스는 Python 3.11 이상 및 구성/API 변경을 명시한다. 논문 스냅샷과 최신 패키지를 섞지 말고 버전 고정. https://github.com/simopt-admin/simopt/releases . 특정 현장 자료나 오경보 정답지는 아니다.
- 권고: 프로젝트의 기준판 ID가 공유되는 정책 비교는 동일 macrorep 블록으로 분석하고, 선택에 쓰지 않은 난수로 최종 검증한다. 개발에서 표본 수를 골랐으면 홀드아웃에서 고정한다.

동일 시드 짝의 공분산 이득은 확정되지 않는다. Var(D)=Var(Y1)+Var(Y0)-2Cov(Y1,Y0). Cov가 양수이면 동일 분산의 독립 팔보다 짝차이 분산이 감소하지만, 음수이면 오히려 증가한다. 위 식은 분산의 항등식이다. 실제 TAKT의 효과크기, 시드 상관계수, 최적 반복 수는 not found.

### 4.2 공개 결함 패키지/수정 이력

| 자료 | 이용/라이선스/규모 | 실제 검증할 수 있는 것 | 한계 및 결함 |
|---|---|---|---|
| Defect4MR v1.0.0 (Meng Li, Xiaohua Yang, Jie Liu, Shiyu Yan, 2026; Zenodo dataset) | https://zenodo.org/records/21203425 ; ZIP 2.4 MB, 작성자 보고 18 scientific-computing libraries, 34 buggy/fixed pairs, DOI https://doi.org/10.5281/zenodo.21203425 ; 라이선스 상세 not found | 정상/버그 짝 및 대응 MR, 동등 변이 감사, 비교군 및 통계 기록 방식 | 저자 메타데이터의 주장이지 독립적으로 검증한 34건이 아님. 더 새 버전 존재 안내, 그 내용 not found. 특정 생산물류 결함과 동일하다는 근거 및 학술지 심사 여부 not found |
| PyVRP release fixes | https://github.com/PyVRP/PyVRP/releases ; 코드 MIT; 위 2.2절의 5종 관련 수정 항목 | 예제 경로 종료, 초기 적재, 시간창, 거리 원장 등의 실제 회귀검사 후보 | PR 전후의 재현 인스턴스 및 정답을 추출해 다시 실행하기 전에는 확정된 TAKT 결함 corpus가 아님 |
| SimOpt 논문 아카이브 | https://github.com/INFORMSJoC/2022.0011 ; MIT | 반복·postrep 분리와 재표집 단위 | MR에 대한 버그 주입/정상 라벨 자체는 제공한다고 확인되지 않음 |

Defect4MR은 2026년 특정 Zenodo 레코드의 설명을 열었고 ZIP을 검사하거나 34건의 코드를 재실행하지 않았다. 이 자료로 프로젝트 검정력이 입증되었다고 주장하지 않는다. 실제 도메인 결함군의 공개 정상/불량 쌍, 동등 결함 비율, 결함별 난수 노출 확률과 테스트 power: not found.

실무 적용 제안: 변이체 생성 코드와 독립 검증기 코드를 분리한다. 실제 회귀 원본/수정 commit, 적용 입력, 기대 증상, 동등 변이 여부 및 실패 원인을 추적한다. 비활성 자원 상태에서 드러나는 결함뿐 아니라 실제 활성 후속 팔에만 드러나는 오류도 포함한다. 다음 절은 이 중 거리 장부 과대계상과 고객 누락을 독립 검사한다.

## 5. (b,d) 공개 예제에 기반한 정확 오라클 및 고정 배차: 직접 계산

### 5.1 자료와 단위, 정보 계약

원 입력은 PyVRP 공식 reloading 예제 https://pyvrp.org/stable/notebooks/reloading.html (2.2절)이며, 논문은 https://doi.org/10.1287/ijoc.2023.0055 . 다음은 문서에서 확인한 수치다. 정수 좌표의 단위는 인공 거리단위이며 실제 km가 아니다. 수요도 인공 적재단위다.

| ID | x | y | 수요 |
|---|---:|---:|---:|
| 0 depot | 456 | 320 | 0 |
| 1 | 312 | 418 | 5 |
| 2 | 114 | 80 | 8 |
| 3 | 570 | 160 | 7 |
| 4 | 684 | 240 | 6 |

한 차량이 depot에서 시작·복귀하는 여행(trip)을 여러 번 할 수 있다. 모든 고객을 정확히 한 번 서비스하며 나눠 배송하지 않는다. 각 trip의 적재 상한 Q. 원 문서는 reload 최대 2회, 즉 trip 최대 3개다. 이 연구의 확률 확장에서는 4개 고객 각각을 단독 방문할 수 있도록 **trip 최대 4개를 두 팔 모두에 동일 적용**한다. 이 변경은 원본의 재현이 아니라 별도 실험 계약이다. 원 입력은 최적해가 2 trips로 얻어져 원 3 trips 제한에서도 아래 값이 동일하다.

$$
c_{ij}=|x_i-x_j|+|y_i-y_j|,\quad
J(R)=\sum_{r\in R}\left(c_{0,r_1}+\sum_{\ell=1}^{|r|-1}c_{r_\ell,r_{\ell+1}}+c_{r_{|r|},0}\right).
$$

$$
\sum_{i\in r}q_i\le Q,\quad\biguplus_{r\in R}r=\{1,2,3,4\},\quad 1\le |R|\le 4.
$$

c는 거리/edge, R은 trip 목록, q_i는 고객 i의 수요, Q는 적재단위, J는 총 거리단위/인스턴스. 최소화하며 고정 보유비는 없고 수요는 출발 전에 모두 공개되어 있다. 난수는 인스턴스 시작 전에 수요를 추출하는 데만 쓰인다. 시점별 새 요청이나 미래 고장을 알고 결정하는 온라인 정책은 아니다.

정확 오라클: 고객 순열 4!=24개 각각에 세 내부 경계의 cut/no-cut 2³=8가지를 부여해 모든 순서와 trip 분할을 열거한다(총 192 후보, 대칭/동일 비용 중복 허용). 이 중 모든 trip의 수요 합≤Q인 후보의 최소 거리값을 반환한다. 모든 유효한 순서·분할이 포함되므로 이 유한 정수 모형의 정확 최적값이다. 반복 가능한 해 인증은 실제 경로를 같이 출력한다.

고정 dispatch: depot에서 출발하여 아직 방문하지 않았고 남은 적재량으로 서비스 가능한 고객 중 현재 위치에서 Manhattan 거리가 가장 짧은 고객을 택한다. 동률은 ID 오름차순. 가능한 고객이 없으면 depot으로 복귀·재적재하고 다음 trip 시작. 미래 추가 수요를 보는 일은 없고, 고정 정책 내부 난수는 없다. 이는 이번에 구현한 순수 최근접-적재가능 규칙(NN-fit)이며 PyVRP 내부 최적화나 Clarke–Wright와 같다고 주장하지 않는다.

### 5.2 결정론적 정답과 정상 반례

| Q | 정확 최적 경로 | J* | NN-fit 경로 | J(π) | 최적 대비 격차 |
|---:|---|---:|---|---:|---:|
| 15 | (1,2) ; (3,4) | 2136 | (1,3) ; (4,2) | 2652 | 24.16% |
| 20 | (1,2) ; (3,4) | 2136 | (1,3,4) ; (2) | 2424 | 13.48% |

격차 g=100(J(π)-J*)/J* (%); J*>0일 때만 사용. 수치는 이번 Python 완전탐색/고정 정책의 실제 실행 결과이다. 원 문서의 Q=15 best-found 2136과 일치하지만, 원 문서의 수치는 휴리스틱 출력이고 여기서 독립적으로 최적성을 증명했다. Q=20은 이번 입력 변환이다.

반대 방향도 같은 좌표에서 일어난다. q=(8,4,8,4)로 바꾼 합성 실현의 Q=15→20에서 J*는 2136→2104로 감소하지만 NN-fit은 2136→2424로 증가한다(정상 휴리스틱 악화 +288 거리단위). 따라서 최적해의 비증가 MR과 정책 성능 비증가 MR은 다른 명제다. 이 반례는 실제 오류 주입이 없는 입력으로 산출했으며 외부 문헌의 측정치가 아니다.

경로별 검사: 모든 고객 서비스 및 중복 없음, 각 trip 적재량≤Q, depot 왕복, 거리 원장 재계산, 기준 경로의 확장 팔 임베딩. 엄격한 조건이 맞으면 활성 팔에 대한 검사도 가능하다. 단 현재 검증기는 물류 법규/재고/납기/동적 사건을 모델링하지 않는다.

## 6. (e) 검정력·오경보율 비교 — 동일 2팔, 개발/홀드아웃, 두 활성 결함

### 6.1 실험 설계와 모집단

아래는 공개 4고객 좌표를 이용한 자체 합성 실험이다. 실제 공장 표본 또는 공개 대회 결과가 아니다. 결정론적 원 입력을 base로 두고 두 확률 모집단을 설계했다.

| 사례 | 좌표 | 각 고객의 독립 수요 분포 | 전체 가능한 수요 벡터 | 용량 | 역할 |
|---|---|---|---:|---|---|
| base | 원 입력 5점 | (5,8,7,6) 고정 | 1 | 15→20 | 작은 공개 정답 검산 |
| A | 원 입력 5점 | discrete uniform {4,5,6,7,8} | 5⁴=625 | 15→20 | 정상 악화율 보정/개발 |
| B | 고객 2 좌표만 (170,150)으로 변경 | discrete uniform {5,6,7,8,9,10} | 6⁴=1296 | 15→20 | 별도 배치/수요 분포 홀드아웃 |

A와 B 각각의 모든 수요는 양수이고 각 고객의 수요≤15이므로 4 trip 한도에서 항상 실행 가능하다. 난수는 같은 수요 벡터를 양 팔에 공통 사용. 두 분포의 수요 지지는 일부 겹치지만 기하 및 분포가 달라진다. B는 독립 외부 연구기관의 블라인드 데이터가 아니라 본 조사자가 정한 합성 분포 이동 사례임을 명시한다. 실제 운영 분포/확률 q의 근거는 not found.

활성 후속 팔에만 다음 결함을 독립 노출 확률 ρ=0.10(가정값)로 주입한다. 한 스위트는 정상 엔진 또는 지정 결함 엔진 하나를 평가한다. 노출 사건은 매 시드 짝마다 독립이며 수요와 독립이다.

- F1(거리 장부): 정상 경로는 유지하되 보고 거리값에 +256 거리단위 추가. 실제 경로와 장부가 불일치한다.
- F2(누락): 마지막 trip의 마지막 고객을 제거하고 빈 trip은 제거한다. 거리값을 남은 경로에 맞게 다시 계산한다. 낮아진 총 거리 때문에 비용만 보면 좋을 수 있지만 고객 코호트가 훼손된다.

이 결함은 이전 총론의 비활성 자원 결함과 달리 **활성 후속 팔**에 직접 주입한 두 변이체다. 일반 물류 엔진의 결함 발생률 또는 변이체 분포를 추정하지 않는다. 결함의 현실적 동기(빈 route 비용 및 적재/시간창 관련 수정)는 https://github.com/PyVRP/PyVRP/releases 에 있으나 아래 두 주입 자체가 해당 오픈소스 버그를 재현한 것은 아니다.

### 6.2 비교 방법과 통계적 정의

| 방법 | 스위트 경보 조건 | 전제·비용 |
|---|---|---|
| T0 원시 단조성 | n짝 중 보고 거리 D>0이 한 번이라도 있으면 경보 | 정상 휴리스틱에 보편 단조성을 잘못 가정할 수 있음 |
| T1 보정 악화율 검정 | A의 정상 p_A=19/625를 기준으로 K≥k_n일 때 경보 | 개발 분포에서 p_A를 정확히 알고 있다고 가정; B로 임계값을 다시 맞추지 않음 |
| T2 독립 경로·장부 검증 | 양 팔 중 고객/적재/경로/보고 거리 검산을 한 번이라도 실패하면 경보 | 매 짝 동일 두 정책 실행 + 독립 checker; 작은 경우 exact optimum/기준 해 임베딩을 보조 감사. 독립 명세가 전제 |

T2의 경보 자체는 checker만으로 결정하며 exact optimum은 정상 실현과 임베딩을 별도 확인하는 역할이다. 따라서 두 결함의 탐지율이 정확해 계산 자체에서 나온 것은 아니다. 세 방법 모두 2n회 정책 실행에 같은 입력을 사용한다. T1의 개발 보정 및 T2의 검증기 개발·실행 비용이 추가되며 실제 벽시계/메모리 비교는 하지 않았다. 비용이 같다고 주장하지 않는다.

$$
D_r=C_{1r}^{reported}-C_{0r}^{reported},\qquad K=\sum_{r=1}^n\mathbf1(D_r>0),\qquad
k_n=\min\{k\in[0,n+1]:\sum_{j=k}^n {n\choose j}p_A^j(1-p_A)^{n-j}\le \alpha\}.
$$

n은 스위트 내 독립 시드 짝 수, C는 보고 거리단위/인스턴스, K는 악화 건수, p_A는 개발 정상 악화확률, α=0.05(설계 선택). T1의 H0:p≤p_A, H1:p>p_A. 악화량이 적절한 정책 평가 신호인지와 엔진 결함의 판정은 별개다. 정확 이항검정 근거 및 수치 처리 참고 https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; SimOpt의 독립 반복 실험 참고 https://github.com/INFORMSJoC/2022.0011 .

$$
FAR=\Pr(\text{alarm}\mid\text{normal}),\quad Power_f=\Pr(\text{alarm}\mid\text{mutant }f).
$$

FAR/Power의 분모는 독립 스위트이다. 이번 유한 분포에서 각 벡터의 확률이 균등하므로 정확 악화확률 p와 checker 실패확률 a를 열거할 수 있다. 노출 결함 f에서는 p_f=(1-ρ)p_0+ρp_{exposed,f}; a_f도 동일 혼합식. 이때 T0 경보율=1-(1-p)^n, T1=이항 꼬리, T2=1-(1-a)^n이다. 독립 추출 가정에서 정확하며 단순히 한 번의 실험에서 관측된 퍼센트가 아니다.

### 6.3 모든 실현의 열거 결과

| 분포 | 정상 악화 건수 / 전체 | 정상 D 평균 | 정상 D 범위 | 정확 최적차 평균 | 정확 최적차 범위 |
|---|---|---:|---|---:|---|
| A | 19/625 (3.04%) | -166.3552 | -388~+516 | -80.0320 | -676~0 |
| B | 355/1296 (27.39198%) | -295.0401 | -676~+228 | -273.7407 | -676~0 |

단위 모두 거리단위/실현; 양수는 악화. 아래 코드 실제 실행으로 얻은 수치. 정상 악화율이 B에서 증가했지만 평균 개선은 오히려 커졌다. 따라서 평균 차이와 악화 빈도를 동일 estimand로 대체할 수 없다.

| 사례 | 정상 p0 | F1 노출시 악화 비율 | F1 혼합 악화확률 | F2 노출시 악화 비율 | F2 혼합 악화확률 | 정상 checker 실패 |
|---|---:|---:|---:|---:|---:|---:|
| A | 19/625 | 604/625 | 0.124 | 0/625 | 0.02736 | 0/625 |
| B | 355/1296 | 480/1296 | 0.2835648 | 0/1296 | 0.2465278 | 0/1296 |

두 분포에서 F1·F2 모두 노출된 경우에는 checker가 모든 수요 실현을 검출했다(각각 625/625와 1296/1296). 이는 정해진 결함과 검증기의 명세가 맞기 때문이지 알려지지 않은 결함에 대한 보편 검출력은 아니다. F2가 정상보다 비용 악화율을 낮춰 T1 단측 검정의 방향에서 멀어지기도 한다.

### 6.4 스위트 수준의 정확 검정력 및 오경보

모든 행의 분모: 독립 스위트 한 번을 가상 반복할 때의 경보 확률(%). 아래 수치는 이항식으로 직접 계산했고, 표시상 100.00은 반올림일 수 있다.

| 사례 | n | T1 k_n | 방법 | 정상 FAR % | F1 Power % | F2 Power % |
|---|---:|---:|---|---:|---:|---:|
| A | 15 | 3 | T0 | 37.065 | 86.273 | 34.040 |
| A | 15 | 3 | T1 | 0.972 | 28.249 | 0.728 |
| A | 15 | 3 | T2 | 0 | 79.411 | 79.411 |
| A | 30 | 4 | T0 | 60.392 | 98.116 | 56.493 |
| A | 30 | 4 | T1 | 1.245 | 51.995 | 0.870 |
| A | 30 | 4 | T2 | 0 | 95.761 | 95.761 |
| A | 60 | 5 | T0 | 84.312 | 99.965 | 81.071 |
| A | 60 | 5 | T1 | 3.568 | 88.008 | 2.415 |
| A | 60 | 5 | T2 | 0 | 99.820 | 99.820 |
| B | 15 | 3 | T0 | 99.178 | 99.328 | 98.568 |
| B | 15 | 3 | T1 | 82.247 | 84.274 | 75.440 |
| B | 15 | 3 | T2 | 0 | 79.411 | 79.411 |
| B | 30 | 4 | T0 | 99.993 | 99.995 | 99.979 |
| B | 30 | 4 | T1 | 98.026 | 98.495 | 95.906 |
| B | 30 | 4 | T2 | 0 | 95.761 | 95.761 |
| B | 60 | 5 | T0 | 100.000 | 100.000 | 100.000 |
| B | 60 | 5 | T1 | 99.995 | 99.997 | 99.971 |
| B | 60 | 5 | T2 | 0 | 99.820 | 99.820 |

해석:
- T0는 n이 늘수록 정상 경보까지 거의 100%가 된다. 결함 경보가 100%에 가까워도 진단력이 있다고 볼 수 없다.
- T1은 A의 정상 가정하에 보수적 α를 지키지만, B에 그대로 쓰면 심각한 오경보다. 알려진 p_A를 사용한 유리한 가정에도 전이가 실패한다. F2는 개발 환경에서 사실상 못 잡는다.
- T2는 이 모형에서 정상 FAR=0이며 F1/F2 각각 ρ=0.1 노출 조건에서 n=30이면 Power=1-0.9³⁰≈0.9576088이다. n=15에서 약 79.41%이므로 최소 80% 기준에 미달. 일반 목표 1-β에 대해 n≥ceil(log β/log(1-ρ)). ρ가 실제로 얼마인지는 not found.
- 합성 분포를 전부 열거했으므로 본 표에는 Monte Carlo 표본오차가 없다. 실제 정상 스위트에서 0회 경보를 관찰하는 것과 수학적으로 FAR=0인 본 모형을 혼동하지 않는다.
- 통계적 비교는 T0/T1/T2의 경보 확률을 보여주는 것이고, T2의 시간·메모리 비용이나 미지 결함 검출력을 실험으로 평가한 것은 아니다.

## 7. 재현 Python 코드 — 외부 설치 없이 실행한 계산

Python 3.8+ 표준 라이브러리 사용. 아래 코드를 별도 파일에 저장해 실행하면 위 표의 기반 수치와 스위트별 확률을 재생산한다. 이번 채팅의 로컬 실행으로 전체 1,921개 수요 실현의 정확 해 및 고정 규칙, 검증기와 이항 꼬리확률을 계산했다. 외부 PyVRP 패키지 자체를 설치하거나 원 코드로 실행한 것은 아니다. 원 입력 수치 출처 https://pyvrp.org/stable/notebooks/reloading.html ; 코드 자체는 이번 연구 작성.

~~~python
from itertools import permutations, product
from math import comb

X0 = ((456, 320), (312, 418), (114, 80), (570, 160), (684, 240))
X1 = X0[:2] + ((170, 150),) + X0[3:]
Q0, Q1 = 15, 20
EX, ALPHA = .10, .05

# 24 permutations x 8 cut patterns, at most 4 trips.
ALL = []
for p in permutations(range(1, 5)):
    for mask in range(8):
        cuts = [0] + [i for i in range(1, 4) if mask & (1 << (i-1))] + [4]
        ALL.append(tuple(p[a:b] for a, b in zip(cuts, cuts[1:])))

def dist(x, i, j):
    return sum(abs(a-b) for a, b in zip(x[i], x[j]))

def cost(x, routes):
    return sum(sum(dist(x, i, j)
                   for i, j in zip((0,)+r, r+(0,)))
               for r in routes)

def greedy(x, q, Q):
    left = set(range(1, 5))
    routes = []
    while left:
        r, cap = [], Q
        while (fit := [i for i in left if q[i-1] <= cap]):
            j = min(fit, key=lambda i: (dist(x, r[-1] if r else 0, i), i))
            r.append(j)
            left.remove(j)
            cap -= q[j-1]
        if not r:
            raise ValueError("infeasible")
        routes.append(tuple(r))
    return tuple(routes)

def verify(x, q, Q, r, reported):
    # Checker does not call the cost function used by the policy.
    served = sorted(i for trip in r for i in trip)
    if served != list(range(1, 5)) or not 1 <= len(r) <= 4:
        return False
    if any(not trip or sum(q[i-1] for i in trip) > Q for trip in r):
        return False
    d = 0
    for trip in r:
        path = (0,) + trip + (0,)
        for k in (0, 1):
            d += sum(abs(x[a][k]-x[b][k]) for a, b in zip(path, path[1:]))
    return d == reported

def tail(n, k, p):
    return sum(comb(n, j)*p**j*(1-p)**(n-j) for j in range(k, n+1))

def run(x, values):
    ranked = sorted((cost(x, r), r) for r in ALL)

    def opt(q, Q):
        return next(c for c, r in ranked
                    if all(sum(q[i-1] for i in trip) <= Q for trip in r))

    counts, alarms = [0]*3, [0]*3
    gaps, diffs = [], []
    N = 0
    for q in product(values, repeat=4):
        N += 1
        r0, r1 = greedy(x, q, Q0), greedy(x, q, Q1)
        c0, c1 = cost(x, r0), cost(x, r1)
        o0, o1 = opt(q, Q0), opt(q, Q1)
        assert o1 <= o0 <= c0 and o1 <= c1
        assert verify(x, q, Q1, r0, c0)  # old plan embeds
        gaps.append((o0, o1))
        diffs.append(c1-c0)
        drop = r1[:-1] + ((r1[-1][:-1],) if len(r1[-1]) > 1 else ())
        for i, (r, c) in enumerate([
            (r1, c1),
            (r1, c1+256),              # F1: report overcharge
            (drop, cost(x, drop)),     # F2: omit a customer
        ]):
            counts[i] += c > c0
            alarms[i] += not (verify(x, q, Q0, r0, c0)
                              and verify(x, q, Q1, r, c))
    probs = [counts[0]/N] + [(1-EX)*counts[0]/N + EX*c/N for c in counts[1:]]
    ap = [alarms[0]/N] + [(1-EX)*alarms[0]/N + EX*c/N for c in alarms[1:]]
    print("N", N, "counts", counts, "alarms", alarms, "p", probs, "check", ap)
    print("diff range", min(diffs), max(diffs), "mean", sum(diffs)/N)
    print("opt range", min(b-a for a,b in gaps), max(b-a for a,b in gaps),
          "mean opt", sum(b-a for a,b in gaps)/N)
    return probs, ap

base = (5,8,7,6)
for Q in (15,20):
    r = greedy(X0, base, Q)
    o = min((cost(X0, r), r) for r in ALL
            if all(sum(base[i-1] for i in trip) <= Q for trip in r))
    print("BASE", Q, r, cost(X0, r), o)

P, A = run(X0, range(4,9))
P2, A2 = run(X1, range(5,11))
for name, ps, aps in [("dev", P, A), ("hold", P2, A2)]:
    for n in (15,30,60):
        k = next(k for k in range(n+2) if tail(n,k,P[0]) <= ALPHA)
        print(name, n, k,
              [[round(100*y,5) for y in
                (1-(1-p)**n, tail(n,k,p), 1-(1-a)**n)]
               for p,a in zip(ps,aps)])
~~~

재현 주의: 이 스크립트의 독립 검증기는 거리 계산을 축별로 별도 수행하며 동일 cost 함수를 호출하지 않는다. 그러나 동일 프로세스·공유 입력 자료구조 안에 있는 작은 검증기이다. 실제 제품에서는 원본 이벤트의 증거 원장 및 checker 구현 자체도 별도 테스트한다. 정확 오라클은 순열과 경계의 완전열거로 독립 최적 경로를 제공하나 대규모 문제의 일반 확장성은 보장하지 않는다. 정확 해와 시뮬레이터의 목적이 다르면 단순 수치 비교가 무효다.

## 8. 실제 프로젝트 실험 등록 및 반증 계약

### 8.1 데이터 수집/권리/실행 규약

공개 자료별로 원 제공 URL, 조회일, 파일명, commit/tag/DOI, SHA256, 데이터별 라이선스, 코드별 라이선스, 원 제공자/인용, 모델 적용영역, 원 입력과 변환 입력의 관계를 남긴다. 자료 크기는 원 파일 바이트와 파싱 후 인스턴스/고객/lot/사건 수를 따로 적는다. 위 공개 자료들에서 조사하지 못한 해시·실제 바이트 및 전체 행 수는 not found로 유지하고 다운로드 후 채운다.

제안 스키마(원 구현과 독립 checker가 공통 입력을 공유하되 같은 계산 코드를 공유하지 않도록 함):

~~~yaml
evidence_id: E104-data
source_url: https://pyvrp.org/stable/notebooks/reloading.html
source_version: version-to-pin
raw_sha256: not-found
code_license: MIT
data_license: not-found
scenario_id: public-reload-4
transform_id: increase-payload-only
capacity:
  baseline: 15
  followup: 20
  unit: synthetic-load-unit
objective:
  metric: closed-trip-manhattan-distance
  unit: synthetic-distance-unit
  cohort: four-required-customers
decision_info: all-four-demands-known-at-start
rng:
  independent_unit: scenario-replication-block
  exogenous_manifest_hash: to-be-recorded
  policy_rng_key: separate
baseline:
  reuse_group: scenario-and-seed-block
  policy_hash: to-be-recorded
oracle:
  kind: exhaustive-permutation-and-cut
  lower_bound: to-be-computed
  upper_bound: to-be-computed
  status: exact-or-unresolved
checker:
  version: to-be-recorded
  checks: coverage-load-cost-embedding
population:
  id: dev-or-holdout-or-deployment
  weight: not-found
fault:
  class: normal-or-F1-or-F2
  exposure_probability: test-design-not-field-rate
~~~

이 예는 자체 제안이다. 외부 근거는 version 고정과 연구 스냅샷의 분리를 권장하는 https://rinsim.rinde.nl/about/ ; https://github.com/INFORMSJoC/2022.0011 ; 코드/데이터 별도 권리를 명시한 https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

### 8.2 실제 TAKT 실험으로 이동하는 순서

| 단계 | 입력/기준판 | 출력 및 판단 |
|---|---|---|
| P0 작은 정답 | 공개 4고객 입력 및 원 Q, PSPLIB j30 원본 OPT | 동일 입력, 정확 비용, 제약 검증. 먼저 1개에서 전체 세트로 확대 |
| P0 변환 정답 | Q 증가만, 기존 계획 유지 허용 | 확장 전후 exact/LB/UB, 기존 계획의 실행 가능성 |
| P1 동적 입력 | 대회 controller 혹은 RinSim 사건열 | 비예견성, 공개된 주문 코호트, 난수 키, 새 차량 비활성 재현 |
| P1 결함 검출 | 정상이 검토된 구현과 실제 버그/별도 변이 클래스 | 활성/비활성 오류 각각 FAR·Power·실행비용 |
| P2 외부 스트레스 | SVRPBench 별도 topology/수요·교통, SMAT fab 별도 배치 | 분포 이동에서 정상 오경보, 정책 효과·병목 변화 |
| P2 실제 배포 | 별도 봉인 TAKT 공장/시드/원인층, 실제 사용 가중치 | 짝차이 평균/CI, OTIF 코호트, 위반 건수, 희귀층 보고 |

수치 추천(실증 이전에 변경할 수 있는 **설계 선택**): 정상 스위트 FAR 5% 이하 및 주요 결함군 Power 80% 이상 목표. 독립 평가 스위트에 대해 관측 경보 a/R, 결함별 검출 b/R_f 및 이항 정확 구간을 공개한다. 정상 스위트에서 0/R이면 단측 95% 상한 1-0.05^(1/R); R≥59이면 상한≤5% (수학적 계산). 이 기준은 실제 위험에 따라 더 엄격할 수 있고 여러 결함군에 대한 동시 승인에는 가족 단위 오류 조정이 필요하다. 출처 https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm . 실제 분산, 최소 검출 효과/업무 비용에 맞춘 최적 표본수, 실제 배포 비중은 not found.

검정력 비교의 공정성: 같은 독립 시드·같은 정책·같은 두 팔에서 T0/T1/T2 결과를 함께 산출하고 독립 스위트를 여러 번 생성한다. 공유 기준이나 난수에서 생기는 경보들의 상관은 유지한다. 세 방법의 벽시계/정확 오라클 계산/별도 검증기 구현 시간도 공개한다. 후보 정책 탐색이나 MR 선택에 썼던 시드·결함군은 개발 자료로 기록한다. 평가용 홀드아웃에는 기준과 수정 규칙, 비용 계약 및 표본수를 변경하지 않는다. 근거: https://doi.org/10.1287/ijoc.2022.1261 ; https://github.com/INFORMSJoC/2022.0011 .

### 8.3 제안 방법을 기각/범위 축소할 결과

1. 독립 검증된 정상 해에서 적재량 증가 전후의 경로·고객 코호트·거리 명세가 같고 모두 실행 가능한데 checker가 경보한다면, T2 checker/명세에 오류가 있거나 정상 라벨이 잘못된 것이다. 홀드아웃 FAR 상한 목표를 초과하면 강제 채택을 중단한다.
2. 원 계획이 확장 용량에도 유효해야 하고 목적 불변임에도, 독립 최적 오라클의 유효 하한이 기존 해 상한을 넘어가면 모델 변환/해 검증/정답지 일치를 재검토한다. solver 시간제한 상태에서 단순 incumbent 악화를 위반으로 처리하면 테스트를 반려한다.
3. 실제 결함 중 거리와 적재는 정상이지만 미래정보 누출, 도크 대기 원장 누락, 고장 후 상태복원 오류가 발생하고 T2가 통과한다면, 현재 checker를 범용 엔진 검증기로 쓰는 주장은 기각된다. 해당 유형의 새 독립 불변식과 검정력을 추가한다.
4. 독립 결함 스위트에서 주요 유형별 Power 하한이 사전 목표를 넘지 못하거나 같은 총 실행예산에서 기존 테스트보다 열등하다면 채택 근거가 약해진다. 결함/운영층별로 범위를 제한한다.
5. 개발에서 맞춘 정상 악화확률이 새 배치·부하에서 통하지 않는다면 T1을 엔진 결함 판정으로 쓰지 않는다. 이번 B가 바로 이 반증 예시다. 배포 성능 신호로 쓸 경우 각 모집단의 별도 보정/검증이 필요하다.
6. 공개 자료에서 결과가 좋아도 실제 고장층 배포 가중치, 고장별 심각도, 공장 유형에서 성능이 재현되지 않으면 실무 개선 주장을 철회하거나 범위를 제한한다.

## 9. 공개 수치와 전이 판정 요약

| 수치 | 단위·분모·조건 | 출처 | TAKT 전이 판단 |
|---|---|---|---|
| j30 480/480 | 원본 정적 RCPSP 인스턴스, 증명된 최적값 | https://www.om-db.wi.tum.de/psplib/getdata.php?mode=sm | 정답층 가능, Q 변환 후 별도 해 필요 |
| 2136 | 공개 4고객·용량15·재적재 예제 best-found 거리; 본 연구 독립 exact 일치 | https://pyvrp.org/stable/notebooks/reloading.html ; 본 보고서 5~7절 | 컴포넌트 검증 가능, 실제 km/비용 아님 |
| 10~1000 고객, 500+ 인스턴스 | SVRPBench 논문/코드 규모, HF 파일 495 kB | https://github.com/yehias21/svrpbench ; https://huggingface.co/datasets/MBZUAI/svrp-bench/tree/main/data | 분포 스트레스 자료, 정확한 배포 빈도 아님 |
| 최대 10% 저렴, 76 nodes <5h | Florio 등 확률 수요/재적재 문제, 특정 실험 최대 개선·해결 규모 | https://doi.org/10.1287/trsc.2020.0976 | 일반 증차 효과/반복 수로 이전 불가 |
| 42.61~209.75초 | SMAT Table 4 bay 범주별 평균, dataset 4·독립 5회·500 OHT | https://informs-sim.org/wsc22papers/339.pdf | 조건부 공장내 이동·대기 분해, 지역 트럭 운송 아님 |
| 10 macrorep/200 postrep | SimOpt README 사용 예의 반복 수 | https://github.com/INFORMSJoC/2022.0011 | 절차만 채택, 숫자 직접 전이 금지 |
| 34 pairs/18 libraries | Defect4MR v1 저자 설명, 2.4 MB | https://zenodo.org/records/21203425 | 결함 데이터 설계 후보, 독립 재현 전 미확립 |
| A 3.04%, B 27.39% | 정상 NN-fit 악화 / 각 수요 벡터 전체, 합성 | 본 보고서 5~7절; 원 입력 https://pyvrp.org/stable/notebooks/reloading.html | 보정 전이 실패 가능성의 구성 반례, 현장율 아님 |
| n=30, T2 Power 95.76% | 30 독립 짝/스위트, 두 결함 각각 노출률 10%, checker 실패=노출 | 본 보고서 6~7절 | 지정 결함에만 적용, 미지의 결함 Power not found |

## 10. 조사 한계와 채택 보류 항목

- 기존 총론을 읽고, 정적 FT06/CVRPLIB 및 기존 6작업 반례는 의도적으로 재조사하지 않았다. 공개 자료 제공처 및 논문 초록·README·데이터 카드·SMAT 논문 본문을 확인했다. 일부 페이지는 재열기 cache miss 또는 PDF 페이지 이미지 접근 실패가 있었으며 해당 지점을 명시했다. 출판사 유료 전문을 전부 읽었다고 주장하지 않는다.
- 공개 압축 원자료를 실제 전부 내려받고 해시를 계산하거나 third-party 코드/바이너리/대회 controller/SMAT/SimOpt를 설치 실행하지 않았다. 작고 공개된 PyVRP 수치에서 직접 작성한 독립 Python 계산만 실제 실행했다. 외부 패키지 전체 재현 성공 여부: not found.
- 정확해/온라인 배차/확률 고장/공장 BOM·재고/종료 장부/법규·현장 실측/정상과 결함의 원자료/라이선스를 한 번에 충족하는 공개 자료: not found.
- 공개 자료의 이용권은 본문에 확인된 범위만 기록했다. PSPLIB 및 SMT2020/SMAT2022 원 데이터의 재배포·상업권은 not found. EURO 대회 데이터는 비상업적 조건이므로 TAKT 배포 번들에 포함하지 않는 것을 우선한다. 권리의 최종 법적 판정은 이 연구의 범위가 아니다.
- 합성 실험의 설계자 선택: 원 좌표 기반 Q 15→20, 최대 trip 4, 수요 분포 A/B, B의 한 좌표 변경, F1의 +256, F2의 고객 한 명 누락, 노출 확률 0.10, α=0.05, n=15/30/60 및 목표 FAR/Power. 사용자 승인된 운영값이 아니다. B는 외부 독립 블라인드 증거가 아니며, 실제 TAKT 검정기의 일반 효과 추정은 not found.
- 코드나 실제 프로젝트 판을 변경하지 않았으며, 여기서 수행한 완전열거는 신규 공개 예제의 작은 모형에 한정된다. 확립된 관계, 공개 데이터의 관측, 이번 자체 계산, 실제 적용 제안을 구분한다.

## 11. 최종 권고 — 이 관점이 우리 경우에 바꾸는 것 → 출처 URL

| ID | 바꾸는 것 | 출처(전체 URL) |
|---|---|---|
| E104-D01 | 자원 제약·정답이 있는 작은 컴포넌트부터: PSPLIB j30 원 OPT, PyVRP 4고객 exact+고정 배차; 변환 후 정답은 재계산 | https://www.om-db.wi.tum.de/psplib/getdata.php?mode=sm ; https://pyvrp.org/stable/notebooks/reloading.html ; https://github.com/MiniZinc/minizinc-benchmarks/blob/master/rcpsp/rcpsp.mzn |
| E104-D02 | solver의 feasible/BKS/OPT/LB/UB 상태를 분리하고 백엔드 라이선스를 별도 관리 | https://github.com/INFORMSJoC/2023.0103 ; https://doi.org/10.1287/ijoc.2023.0103 ; https://pyvrp.readthedocs.io/en/stable/setup/benchmarks.html |
| E104-D03 | 결정 시점 공개 주문·미래 사건 분리; greedy/lazy/random을 고정 기준규칙으로 사용, 사후 HGS는 온라인 정답으로 사용 금지 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ |
| E104-D04 | 사건열 보존·재생과 독립 실험 블록을 자료 구조로 강제 | https://rinsim.rinde.nl/ ; https://rinsim.rinde.nl/about/ ; https://github.com/INFORMSJoC/2022.0011 |
| E104-D05 | SVRPBench로 분포 이동 별도 평가; 파일 수/스키마/용량 의미를 실제 파싱으로 검증 | https://github.com/yehias21/svrpbench ; https://huggingface.co/datasets/MBZUAI/svrp-bench/tree/main/data ; https://huggingface.co/datasets/MBZUAI/svrp-bench/blame/main/README.md |
| E104-D06 | 공정-운송 결합을 SMT2020/SMAT2022의 생산·AMHS 스키마 및 고정 FIFO/CR 재현 코드로 별도 검증 | https://doi.org/10.1109/TSM.2020.3001933 ; https://informs-sim.org/wsc22papers/339.pdf ; https://github.com/kwoo-lee/SMAT2022 ; https://github.com/prosysscience/PySCFabSim-release |
| E104-D07 | 공통 기준 재사용·층화·선택 후 postrep 평가의 계보/불확실성 관리 | https://doi.org/10.1287/ijoc.2023.1273 ; https://doi.org/10.1287/ijoc.2022.1261 ; https://github.com/INFORMSJoC/2022.0011 ; https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx |
| E104-D08 | 실제 수정 이력과 결함군을 축적하고 활성 팔에서 고객 누락/장부 오류도 독립 검사 | https://github.com/PyVRP/PyVRP/releases ; https://zenodo.org/records/21203425 ; 본 보고서 6~7절 자체 실험 |
| E104-D09 | T0/T1/T2의 동일 시드 스위트 FAR/Power/비용과 홀드아웃 성능을 판정 계약에 추가 | https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; https://github.com/INFORMSJoC/2022.0011 ; 본 보고서 6~7절 |
| E104-D10 | 공개 다운로드와 제품 내 재배포 권리를 별도 필드로 둠; NC 자료는 상업용 제품 번들 제외 검토 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://www.om-db.wi.tum.de/psplib/library.php ; https://github.com/kwoo-lee/SMAT2022 |

