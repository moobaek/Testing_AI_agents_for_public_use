---
id: Q115-webgpt-data
question_id: Q115
domain: simulation-evaluation
source: webgpt-data
title: 정책이 사건 순서를 바꿀 때의 공통 난수 맞추기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q115 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q115 연구보고서 — 공통난수 동기화: 재사용 가능한 증거와 재현 벤치마크

- 조사일: 2026-11-29 (KST)
- 관점: 공개 데이터·벤치마크·오픈소스·재현 패키지·대회. 일반 이론의 재서술 대신 다운로드하여 검증할 수 있는 대상, 권리, 크기, 입증 범위, 결함 및 반증 시험을 중심으로 한다.
- 기존 보고서 확인: GitHub master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q115/webgpt.md (조회한 blob SHA 43955277da01672b975415433b0d22fa9481c35d). 기존 보고서의 Random123, SimOpt, Starsim 논문 패키지, 콜센터, 보건 미시 시뮬레이션, 일반 CRN 이론 등은 중복 조사하지 않고, 신규 자료의 비교 기준으로만 사용한다.
- 증거 수준: [확립] 수학적 정의·도출, [관행] 공개 구현 또는 실험 관례, [실증] 특정 공개 예제의 결과, [조건부] 전이 또는 일반화가 입증되지 않음, [제안] 본 보고서의 시험 설계, [자체실행] 이 채팅에서 실제 실행한 소형 합성 시험. not found = 조사 범위에서 확인되지 않은 증거이며 존재하지 않는다는 뜻이 아님.
- 전제: 내부 brief의 물류판, 30초 틱, 기준판 공유, 제조 고장 주입 및 AMS 사례는 내부 잠정 사양이다. 공개 원시 자료 URL: not found. TAKT 엔진을 직접 실행하거나 난수 호출부를 감사하지 않았다. 모든 판·시드·고장 층과 판정 문턱은 아래에서 예시 또는 제안으로 명시한다.

## 0. 결론: 공개 증거를 세 종류로 분리해야 한다

공개 난수 라이브러리가 정상이라는 사실은 정책 간 공통 사건이 같은 난수를 받는다는 증거가 아니다. 공개 시뮬레이터의 평균 성능이 좋다는 사실도 CRN 분산 감소의 증거가 아니다. 따라서 다음 세 관문을 별도 시험으로 운용한다.

| 관문 | 직접 재사용할 대상 | 실제로 입증하는 것 | 입증하지 않는 것 |
|---|---|---|---|
| A. 난수 주소와 변환 | RandomGen, SSJ, TestU01 | 고정된 난수 주소의 재현, 스트림 리셋, 통계적 난수 검사 | 공장 사건 의미의 올바른 대응, 정책 개선 |
| B. 짝 비교의 통계적 효율 | SSJ InventoryCRN, Anderson의 CTMC 예제, 자체 가중 이벤트 fixture | 동기화 구조에 따른 짝 차이의 분산, 실패 반례 | 실제 자동차 물류에 적용할 고정 감소율 |
| C. 동적 의사결정·외부 타당성 | EURO-NeurIPS VRP, SVRPBench, SMT2020/PySCFabSim | 주문 공개 시점, 경로/작업 재정렬, 다른 판·부하에 대한 시험 | 실제 배포 모집단의 확률, TAKT 비용/고장의 인과 모델 검증 |

근거: https://github.com/bashtage/randomgen ; https://umontreal-simul.github.io/ssj/docs/master/index.html ; https://simul.iro.umontreal.ca/testu01/tu01.html ; https://simul.iro.umontreal.ca/ssj-2/examples/examples.pdf ; https://people.math.wisc.edu/~dfanderson/papers/AndersonCFD_SIAM.pdf ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html ; https://github.com/prosysscience/PySCFabSim-release .

핵심 신규 증거는 SSJ 재고 예제이다. 5,000번의 200일 모의실험에서 원천별 두 스트림을 분리하고 서브스트림을 재사용했을 때, 저자가 보고한 독립 대비 분산 역비는 18.85(감소율 약 94.7%)이다. 주문일이 달라질 수 있는 모형에서 측정한 수치지만, 개체별 완전 동기화의 효과와 비교한 값은 아니다. 출처: Pierre L'Ecuyer, SSJ User's Guide, 2015, §3.3 Listing 7–8, https://simul.iro.umontreal.ca/ssj-2/examples/examples.pdf .

[자체실행] 본 보고서의 재정렬·삭제 합성 fixture에서는 IRN 대비 동일시드 순차 소비 31.44%, 사건별 잠재값 공유 89.52%의 분산 감소를 관측했다. 반면 동일 U가 두 출력에 반대 방향으로 작용하는 홀드아웃 반례에서는 분산이 약 99.89% 증가했다. 계산 절차와 코드, 이론적 정답은 §5에 수록했다. 외부 연구 수치가 아닌 자체 합성 실험이다.

실제 TAKT와 동일한 물류판·고장 유형·정책을 사용한 공개 라이선스의 원시 짝별 데이터, 정확한 전이 가능한 분산 감소 범위, 실제 배포 가중치: **not found**. 공개 자원은 검증 사다리이지 실제 TAKT 실험의 대체물이 아니다.

## 1. (a) 공개 벤치마크가 검증해야 하는 대상과 정보 경계

[제안] 실행 단위를 시나리오 s, 독립 확률 세계 r, 정책 a로 구성한다. Y(a,s,r) = 해당 실행의 KPI이며 비용은 비용 단위/실행, OTIF·해결률은 % 또는 비율로 기록한다. 세계 r은 해당 판의 외생 수요·외생 교통·초기상태·고장에 쓰일 잠재 확률변량을 정의한다. 기준 B, 후보 A를 비교할 때 비용 개선은 D = Y(B,s,r) − Y(A,s,r), 높은 값이 좋은 KPI는 부호를 반대로 한다. 이는 실험 정의이며 외부 표준의 특정 정책을 그대로 가져오는 것이 아니다. 수학 근거: Glasserman & Yao (1992), Management Science, https://doi.org/10.1287/mnsc.38.6.884 .

| 비교 대상 | 결정 시점에 허용되는 정보 | 공통으로 고정할 데이터 | 독립 표본 단위 |
|---|---|---|---|
| 동적 차량 배차 | 현재까지 공개된 주문, 차량 위치, 잔여 능력, 합법적 예측 | 동일 고객 기반·외생 요청 실현값 | 고객 기반 인스턴스 × 독립 환경 시드(인스턴스가 고정되면 시드 세계) |
| 장비 dispatch | 대기 lot, 현 상태, 알려진 납기와 가용 도구 | 동일 외생 release, 초기 장비 상태, 외생 충격 또는 공통 잠재 위험 | 팹 모델 × 독립 생산 세계 |
| AMS 정비·원인 대응 | 관측 센서, 승인된 정비와 실제 가용 레버 | 동일 외생 고장 기회 및 개입 전 상태 | 공유 초기 스냅샷·세계 클러스터 |
| RNG 적합성 | 결정 모듈과 분리된 시험기만 접근 | (key,counter,lane) 정수 입력, 분포 파라미터 | 입력 시험 벡터; 정책 KPI 추론의 독립 반복이 아님 |

외부 실행 프로토콜의 좋은 근거는 EURO-NeurIPS 대회의 환경/controller 분리이다. 평가 정책이 환경의 reset/step으로 받은 관측 및 허용 info 이외의 내부 정보를 사용해서는 안 된다고 명시한다. 같은 인스턴스 시드와 solver 시드를 서로 다른 인자로 운용한다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/solver.py .

[제안] TAKT의 실행기만 숨은 미래 세계를 읽고, 배차 및 AMS 정책에는 해당 시점에 공개된 데이터만 반환한다. 사전 생성한 trace 파일 전체를 에이전트에게 전달하지 않는다. 계획용 what-if 난수는 별도 영역에 둔다. 독립 검증에 쓰인 시드나 홀드아웃 결과는 정책 탐색·튜닝에 재사용하지 않는다. 대회 프로토콜과 독립 사후평가의 참고: https://ortec.github.io/euro-neurips-vrp-2022/ ; https://doi.org/10.1287/ijoc.2023.1273 .

배포 가중치 p_s가 알려져 있고 서로 배타적 층 s가 전체 모집단을 포괄할 때의 개선은

$$\Delta_{\rm deploy}=\sum_s p_s E[D\mid s],\qquad \sum_s p_s=1.$$

독립 층별 표본 n_s, 층 안의 차이 분산 추정량 S_s^2에 대해

$$\widehat{\Delta}_{\rm deploy}=\sum_s p_s \bar D_s,\qquad \widehat{\operatorname{Var}}(\widehat{\Delta})=\sum_s p_s^2 S_s^2/n_s.$$

층 독립 및 고정 가중치 가정이다. 희귀 고장 주입 비율을 p_s로 자동 해석할 수 없다. 공개 팹·배송 인스턴스의 크기 분포도 실제 TAKT의 배포 비중이 아니다. 독립 층이 아니라 같은 세계/스냅샷을 여러 고장에 사용하면 위 독립 분산합 대신 클러스터 단위로 전체 벡터를 재표본화한다. 층화 추정량의 근거: https://online.stat.psu.edu/stat506/Lesson06 . 실제 p_s: not found. 가중치가 없으면 층별 결과와 명시적 동일가중 벤치마크 점수만 발표한다.

## 2. (b, d) 재사용 가능한 난수 및 검증 구현

### 2.1 SSJ — 발생원별 스트림과 서브스트림을 비교할 수 있는 실행 가능한 재고 예제

- 자원/출처: Université de Montréal, Pierre L'Ecuyer 연구진, SSJ (Stochastic Simulation in Java). 최신 계열 소스 https://github.com/umontreal-simul/ssj ; API https://umontreal-simul.github.io/ssj/docs/master/index.html ; RNG 패키지 https://umontreal-simul.github.io/ssj/docs/master/namespaceumontreal_1_1ssj_1_1rng.html .
- 접근: Git clone 또는 프로젝트 배포본, 튜토리얼 Inventory 및 InventoryCRN 클래스를 실행. 구체적 실험의 원전은 2015-09-29 User's Guide §3.3 Listing 5–8, https://simul.iro.umontreal.ca/ssj-2/examples/examples.pdf . 현재 API에서도 InventoryCRN과 CompareOutputs 튜토리얼 및 RandomStreamManager, RandomStreamWithCache, RandomVariateGenWithCache가 확인된다. https://umontreal-simul.github.io/ssj/docs/master/annotated.html .
- 라이선스: SSJ 3.1.0부터 Apache-2.0; 패키지명도 변경됨. 오래된 2.x 문서와 코드에는 GPLv3 계열 고지가 있으므로 그대로 합치지 말고 해당 버전의 권리를 확인한다. https://github.com/umontreal-simul/ssj ; https://simul.iro.umontreal.ca/ssj-2/doc/pdf/overview.pdf . 2015 문서 안 예제의 독립 재배포 조건: not found.
- 크기: 재고 모형 2정책, 5,000 독립 짝/방법, 200일/팔; 반복당 하루 수요와 조건부 주문성공. 아래 §4의 결과표와 실행 파라미터가 공개됨. 원시 5,000쌍 CSV, 고정 실행환경 이미지, 정확한 현대 버전에서의 재측정: not found. 코드 기반 재현 가능성은 원시 데이터를 제공한다는 의미가 아니다.
- 무엇을 검증: 매 짝의 첫 팔 이후 resetStartSubstream, 다음 짝에서 resetNextSubstream이라는 호출 계약, 독립 실행·짝 비교, 발생원 분리와 조건부 호출이 있는 정책의 분산.
- 한계/결함: 한 품목 재고, 미충족 수요는 판매 손실, 밤에 주문이 도착하거나 영구적으로 미도착하는 단순 모형이다. 주문을 하는 날만 주문 성공 난수를 소비하므로 두 정책이 같은 날에 주문하지 않는다면 주문 스트림의 k번째 값이 같은 달력일에 대응한다는 보장은 없다. 즉 원천별 스트림이지 모든 사건의 완전 의미 동기화가 아니다. SSJ RNG 문서는 LFSR113이 선형복잡도 검사에서 결국 실패할 수 있음도 명시한다. https://simul.iro.umontreal.ca/ssj-2/examples/examples.pdf ; https://umontreal-simul.github.io/ssj/docs/master/namespaceumontreal_1_1ssj_1_1rng.html .

[확립/직접 식 정리] 재고 모델의 하루 j에 대해 D_j는 Poisson(lambda) 수요 [개/일], X_j는 시작 재고 [개], Y_j = max(0,X_j−D_j) 는 잔여 재고 [개], Q_j = S−Y_j if Y_j < s else 0은 주문량 [개], A_j는 주문 성공(0/1, 조건부 확률 p)이다.

$$X_{j+1}=Y_j+A_jQ_j,\quad
P_j=c\min(D_j,X_j)-hY_j-A_j(K\,1_{\{Q_j>0\}}+kQ_j).$$

P_j는 일별 이익 [화폐/일], c는 판매수익 [화폐/개], h는 일말 보유비 [화폐/개·일], K는 도착한 주문의 고정 비용 [화폐/건], k는 주문 단가 [화폐/개]. X_0=S. 하루 평균은 (1/m) sum P_j, 여기서 m=200일. 문서의 실험 파라미터는 lambda=100, c=2, h=0.1, K=10, k=1, p=0.95이다. 단위는 예제의 추상 재고·화폐 단위이고 실물 공장 보정값이 아니다. 출처: https://simul.iro.umontreal.ca/ssj-2/examples/examples.pdf .

[제안] 원전 그대로 재현한 뒤 order-stream kth를 calendar-day j의 잠재 Bernoulli U_j로 바꾼 별도 팔을 추가한다. 단, 주문 성공 위험이 특정 주문·공급자에 귀속되는 경우 달력일 고정이 물리적으로 맞는지 검토한다. 원전과 같은 평균 차이와 같은 주변분포를 보존하는지 확인하고, 추가 분산 감소가 실측될 때만 의미 주소 개선을 주장한다. 달력일 버전의 공개 결과: not found.

### 2.2 RandomGen — counter-based PRNG의 독립 참조 구현 후보

- 자원: Kevin Sheppard 및 contributors의 RandomGen. https://github.com/bashtage/randomgen ; https://bashtage.github.io/randomgen/bit_generators/philox.html .
- 접근: pip install randomgen 또는 저장소 clone. 공식 API에 Philox 및 ThreeFry, seed 또는 직접 key/counter, advance/jump 인터페이스가 있다.
- 권리: BSD 3-Clause와 NCSA 이중 라이선스이며 구성 요소마다 별도 고지가 있을 수 있다. https://github.com/bashtage/randomgen/blob/main/LICENSE.md .
- 크기/구조: Philox에서 폭 W=32 또는 64 bit, counter N×W bit, key N×W/2 bit. API의 number/width 설정과 생성기 이름, round, lane을 일치시켜 비교한다. 해당 릴리스의 정확한 배포 크기, 전체 test-vector 개수 및 실행별 성능은 not found. https://bashtage.github.io/randomgen/bit_generators/philox.html .
- 검증 가능: Random123와 별도로 Python oracle을 두고 같은 알고리즘/round/정수 카운터/키/출력 lane을 넣어 known-answer를 비교. NumPy와 호환되는 64bit 구성도 별도 시험. 
- 한계: 생성기 이름 Philox만 같아도 4×32와 4×64, seed→key 변환, 정수→double 변환 및 buffered output 때문에 결과를 혼동할 수 있다. RandomGen은 저수준 구현이며 사건 ID 매핑 또는 CRN 정책 효과를 대신 보장하지 않는다. 하드웨어 RNG RDRAND 같은 비재현 생성기는 이 목적의 oracle에서 배제한다. https://github.com/bashtage/randomgen ; https://bashtage.github.io/randomgen/bit_generators/philox.html .
- 알려진 구체적 결함 목록/TAKT TypeScript 구현과 비트 일치 실측: not found. 실제 교차 구현 실행은 이번 조사에서 하지 않았다.

[제안] 의미 주소는 (world, source, stable_entity_id, opportunity, variate, subdraw)로 정의하고 고정된 정수 encoding으로 key/counter/lane에 매핑한다.

$$u_{r,m,e,o,v,j}=G(K(r,m),C(e,o,v,j))_{\ell}.$$

G는 정해진 counter-based generator, K는 반복/발생원 key, C는 의미 주소의 충돌 없는 counter encoding, ell은 출력 word lane, u는 변환 전 정수 혹은 명시한 균등값이다. 충돌·정수 범위 초과 시 실패 처리. 정책 ID는 공유해야 할 외생 변량에는 넣지 않고, 독립 정책 내부 탐색 난수 영역 또는 IRN에서만 넣는다. 사건 처리 순번과 runtime 객체 생성순번을 stable ID로 쓰지 않는다. 모델이 동일 개체에서 불필요한 난수를 더 소비해도 다른 variate/opportunity의 값이 같아야 한다.

[확립] 분포의 역변환은 동일 잠재 U에 대해 X_a=F_a^{-1}(U)로 정의한다. F는 CDF, U는 무차원 균등(0,1), X는 분포의 물리 단위이다. 예를 들어 지수 시간 T=−log(1−U)/lambda (lambda [1/시간]), Poisson은 누적확률의 첫 교차 정수, Bernoulli는 1(U<p). SSJ 예제의 Poisson inversion 및 재고 스트림은 직접적인 구현 참고이다. https://simul.iro.umontreal.ca/ssj-2/examples/examples.pdf . 정확한 역변환만 사용하면 난수 소비량을 예측하기 쉬우나, 그 자체가 사건 주소 동기화를 보장하지는 않는다. 가변 횟수 거절법을 사용하면 사건 전용 subdraw 번호로 격리한다. 다변량 의존 구조가 있으면 개별 역 CDF만으로 공동분포를 보존한다고 간주하지 않는다. 이 부분의 일반적 한계와 정리는 https://doi.org/10.1287/mnsc.38.6.884 .

### 2.3 TestU01 — 난수의 품질과 정책 동기화 품질을 분리하는 검정 도구

- Pierre L'Ecuyer, Richard Simard (2007), TestU01: A C Library for Empirical Testing of Random Number Generators, ACM Transactions on Mathematical Software 33(4), Article 22. 저자 다운로드 페이지 https://simul.iro.umontreal.ca/testu01/tu01.html ; 권리 https://simul.iro.umontreal.ca/testu01/copyright.html .
- 접근: 공식 페이지의 ANSI C 1.2.3 배포본과 User's Guide. 자체 균등 난수 발생기를 연결해 통계 검사, bit sequence 검사, 점집합 검사 등을 운용. 정확한 압축 파일 크기와 이 환경의 검사 소요시간: not found.
- 라이선스: 공식 고지는 2020-11-09 변경된 Apache-2.0이며 이전 파일의 고지보다 우선한다고 명시한다. 변경을 표시하고 배포 고지 유지. https://simul.iro.umontreal.ca/testu01/copyright.html .
- 검증 가능: 한 스트림뿐 아니라 서로 다른 semantic key의 출력을 정해진 순서로 interleave하여 경험적 RNG 결함을 검사하는 독립 시험. 검사 가능한 bit/균등 sequence임을 공식 문서가 명시한다.
- 검증 불가: 같은 난수 품질을 가진 잘못된 키 매핑, 외생 변수 간 의존성의 물리적 타당성, KPI 분산 감소, 정책의 미래 정보 누출. 통계적 배터리 통과를 의미 충돌 없음의 증명으로 사용하지 않는다. TAKT 자체 구현의 검사 결과 및 제시된 주소 매핑 특화 공개 시험 자료: not found.

### 2.4 공개 재현 패키지에서 발견한 버전 드리프트 사례

기존 보고서의 Starsim을 다시 소개하는 대신, 신규로 확인한 3.5.0 (2026-07-05) 변경 기록만 활용한다. 슬롯별로 최대 slot까지 모두 발생시킨 뒤 gather하던 구현에서 필요한 수만 계산하는 방식으로 변경했고, agent-indexed 기본 난수값이 바뀌어 기존 기준 결과를 다시 생성할 필요가 있다고 릴리스 노트에 명시한다. 50,000 agents, 100년 SIS 예제의 RNG 변경만으로 약 1.4배(기본), CRN off에서 약 2배 속도를 보고했다. 이는 CRN 분산비가 아닌 처리속도 비교이고 TAKT에 그대로 적용할 수 없다. https://docs.starsim.org/whatsnew.html .

[제안] 난수 스키마가 바뀌면 결과가 통계적으로 동등하더라도 이전 baseline과 단순히 같은 seed라는 이유로 짝짓지 않는다. engine commit, RNG algorithm/version, schema version, baseline ID와 bit fixture를 함께 저장한다. 고정한 이전 버전을 기준으로 회귀 검증을 수행하고 새 결합에서 새 기준판을 생성한다. Starsim 전체 코드/논문은 기존 보고서에 있으므로 반복하지 않는다. 최신 릴리스 전체 라이선스 및 모든 외부 데이터 권리의 재검토는 이번 조사에서 하지 않았다.

## 3. (d) 동적 배차·반도체·최적화의 공개 인스턴스와 경쟁 환경

### 3.1 EURO Meets NeurIPS 2022 Vehicle Routing Competition — 환경/정책 RNG와 비선견 검증의 1순위

문헌: Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho (2022), Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220:35–49. https://proceedings.mlr.press/v220/kool23a.html . 대회 규정과 종료 결과: https://ortec.github.io/euro-neurips-vrp-2022/ ; https://euro-neurips-vrp-2022.challenges.ortec.com/ .

| 항목 | 확인된 내용 |
|---|---|
| 획득 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart 에 환경, controller, baseline, 공개 인스턴스 |
| 권리 | 코드 MIT; 인스턴스 CC BY-NC 4.0. 연구 목적으로 별도 검토 후 사용; 상업 제품에 데이터 탑재 권한으로 해석 금지 |
| 규모 | 정적 고객 기반 200–1,000 고객; 동적 요청은 1시간 epoch마다 공개. 최종 숨은 인스턴스 평가, 참가 50개 팀 초과(논문) |
| 실행 | Python 평가기 및 C++ HGS-VRPTW baseline. 설치 스크립트와 예시 실행 명령 제공 |
| 실제 제공된 비교 | greedy, lazy, random 등 dispatch strategy 및 대회 순위, 외부 controller |
| 미확인 | 모든 최종 숨은 테스트 파일/전체 시드 원장 공개 여부, 원시 정책별 짝 차이 분산 및 이벤트 키 로그, 정확한 전체 압축 용량: not found |

근거: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://proceedings.mlr.press/v220/kool23a.html .

[관행/코드 직접 확인] 환경 reset은 np.random.default_rng(self.seed)를 사용한다. 동적 epoch에서는 위치·시간창·수요·서비스시간의 후보 인덱스를 각각 샘플하고, depot에서 도달 및 복귀 가능한지를 기준으로 필터한 다음 request_id를 부여한다. 해당 코드에서 샘플링은 정책의 dispatch 선택 대신 epoch와 원래 인스턴스 자료에 의존한다. solver는 별도 solver_seed로 자신의 전략 RNG를 초기화한다. 이 구조는 주문 reveal의 독립성을 모사하는 실물 코드 사례이다. 동일 시드에서 매 epoch의 외생 trace가 동일한지는 직접 실행 검증할 과제다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/solver.py .

실행 예 (공식 README 기반, 이번 조사에서 미실행):

~~~bash
git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart.git
cd euro-neurips-vrp-2022-quickstart
python -m venv env
source env/bin/activate
./install.sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --instance_seed 1101 --epoch_tlim 5 -- python solver.py --strategy greedy --solver_seed 91
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --instance_seed 1101 --epoch_tlim 5 -- python solver.py --strategy lazy --solver_seed 91
~~~

seed 1101, 91은 본 보고서의 예시 값이다. 출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

[확립/벤치마크 정의] 목표는 순수 운전시간의 합을 최소화하며 대기시간을 목적함수에서 제외하고, 용량·시간창 제약을 충족한다. C = sum_(i,j) tau_ij x_ij, tau_ij는 주어진 이동시간 행렬 원소 [시간], x_ij는 선택한 arc의 이용 횟수. 실행 결과는 같은 데이터 및 시간 단위를 기준으로 비교한다. https://ortec.github.io/euro-neurips-vrp-2022/ .

[조건부/결함] 실제 도로 이동시간 행렬 기반이라도 동적 요청은 고객 기반에서 속성별로 별도 표본화한 합성 요청이다. 속성 간 실제 연관성, 자동차 JIT/JIS 부품 동시성, 작업장 자재·라인정지 비용, 물류 차량 휴식·도크 대기와 고장 위험을 재현하는 직접 증거는 아니다. 정책의 시간제한 위반·불완전한 경로로 조기 종료하는 세계를 정상 완료 세계만으로 대체하면 편향된 비교가 될 수 있다. 후견 oracle 전략은 실제 평가의 feasible policy가 아니라는 주의도 코드에 있다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/solver.py ; https://ortec.github.io/euro-neurips-vrp-2022/ .

검증 용도: controller 계약, 동일 환경 시드의 요청 불변, policy seed 분리, 경로와 사건 수 변화. 이동시간 확률 분포 자체의 CRN은 이 대회 모델만으로 충분하지 않다. 추가적으로 §3.2를 사용한다.

### 3.2 SVRPBench — 이동시간과 장애가 있는 합성 운송 스트레스 시험

문헌: Ahmed Heakl, Yahia Salaheldin Shaaban, Salem Lahlou, Martin Takáč, Zangir Iklassov (2025), SVRPBench: A Realistic Benchmark for Stochastic Vehicle Routing Problem, NeurIPS 38 Datasets and Benchmarks Track. https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html ; https://arxiv.org/abs/2505.21887 .

- 다운로드 데이터: https://huggingface.co/datasets/MBZUAI/svrp-bench ; 상세 데이터 카드 https://huggingface.co/datasets/MBZUAI/svrp-bench/blob/main/README.md . 코드 https://github.com/yehias21/svrpbench ; LICENSE https://github.com/yehias21/svrpbench/blob/main/LICENSE .
- 크기: 논문과 카드에 500개 초과 인스턴스, 고객 규모 10,20,50,100,200,500,1000, CVRP/TWCVRP, 단일/다중 depot 및 vehicle 구성. 데이터 카드에 parquet 및 test split 예제. 카드의 표시 size와 YAML size_categories가 일치하지 않으므로 정확한 행 수와 바이트 수는 다운로드 후 계산해야 한다(이번 조사: not found). 카드에 포함된 인스턴스 수를 실행 짝 수로 세지 않는다.
- 권리: 코드 README와 데이터 카드에 각각 MIT 표기. 외부 도로망·도시 원자료의 별도 재배포 권리/출처별 manifest는 not found. 파생 원자료를 제품에 복사하기 전 추가 확인.
- 획득 예시: pip install datasets 후 load_dataset("MBZUAI/svrp-bench", split="test"); 평가기는 repository clone 후 requirements.txt 설치, npz 인스턴스 및 CLI/API로 실행. 문서에는 evaluate(solver, instances, num_realizations=3) 예가 있다. 3은 API 예시이지 신뢰구간을 보장하는 반복 수가 아니다.
- 제공하는 환경: 시간대 혼잡, lognormal delay, 확률적 장애, 시간창, 용량, 합성 도시 인스턴스; 저자들은 Abu Dhabi, Michigan, Milan 도로망을 이용한 보정 사례와 OR-Tools, ACO, Tabu, NN+2opt 및 RL 비교를 기술한다. 출처: https://github.com/yehias21/svrpbench ; https://huggingface.co/datasets/MBZUAI/svrp-bench/blob/main/README.md ; 위 NeurIPS 논문.
- [실증] 논문 초록에 distribution shift에서 POMO 및 AM이 20% 초과 성능 하락을 보였다고 기록되어 있다. 이는 정책의 견고성 지표이지 CRN variance reduction이 아니다. 정확한 분산비 및 모든 정책에 공통으로 적용된 잠재 이동시간 난수의 의미 주소: not found. https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html .

[제안] 같은 OD, 방향, 물리적 시간대, 도로 구간의 외생 혼잡장을 공통으로 사용한다. 개별 차량의 방문 시각이나 경로가 바뀌면 결과 이동시간이 달라질 수 있는 것이 정상이다. 동일 경로의 k번째 방문 난수로 모든 도로를 결합하지 않는다. 이동시간을 예시적으로 T_a(e,t)=b(e,t) exp(mu_a+sigma_a Phi^{-1}(U(e,t)))로 표현할 수 있다. b는 기준 운전시간 [초], mu_a와 sigma_a는 로그 배율의 무차원 모수, Phi는 표준정규 CDF, U는 균등값; 공유해야 할 외생 충격과 정책 내생 상태를 나눠 모델링한다. 이 식은 카드가 설명한 lognormal 변동을 활용한 시험 설계로, SVRPBench 실제 구현식을 그대로 인용한 것이 아니다. 실제 도로장애의 공간·시간 공분산 및 Leipzig 물류에서 보정된 모수: not found.

[조건부] 데이터가 합성이라는 점, 테스트 분포와 실제 배포 분포 차이, 도시 소비자 배송과 공장 인바운드의 차이로 인하여 TAKT 비용의 외부 타당성을 주장하지 못한다. 공개 데이터 test split을 반복 학습하고 이를 독립 홀드아웃이라 부르는 것도 금지한다. 권리상 이용하기 쉬운 교통 스트레스 시험의 입력 후보이며, RNG coupling을 계측하는 adapter는 새로 작성할 필요가 있다.

### 3.3 SMT2020와 PySCFabSim — 생산순서 및 고장 시나리오 검증

원 논문: Denny Kopp, Michael Hassoun, Adar Kalir, Lars Mönch (2020), SMT2020—A Semiconductor Manufacturing Testbed, IEEE Transactions on Semiconductor Manufacturing 33(4):522–531. https://doi.org/10.1109/TSM.2020.3001933 ; 저자 논문 기록 https://www.researchgate.net/publication/342136212_SMT2020-A_Semiconductor_Manufacturing_Testbed .

- 공식 데이터 경로: https://p2schedgen.fernuni-hagen.de/index.php/downloads/simulation (이번 웹 열람에서 접근 실패). 원 논문 초록은 HVLM(고생산량·저다품종), LVHM(저생산량·고다품종), engineering lots를 반영한 추가 2개, 총 4모델을 소개한다.
- 공개 코드: https://github.com/prosysscience/PySCFabSim-release ; 포함 데이터 폴더 https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets 에서 SMT2020_HVLM, SMT2020_LVHM 두 폴더 확인.
- 라이선스: simulator repo MIT로 표기; SMT2020 자체 데이터의 별도 명시적 이용·상업 재배포 조건은 not found. 논문이 public use라고 서술하는 것과 MIT 권리 부여는 다른 문제다. 데이터 출처를 유지하고 확인 전 제3자 배포 금지.
- 크기: 재현 스크립트는 seed 0–9, 365×2=730일/실행, HVLM/FIFO와 LVHM/CR의 두 조합을 실행하도록 작성되어 있다. 즉 해당 스크립트가 계획한 조합은 20실행이다(10 seeds × 2 model-policy). 정확한 개별 lot/장비 레코드 수 및 모든 데이터셋 파일 크기: not found. 코드 실행 파라미터 근거 https://github.com/prosysscience/PySCFabSim-release/blob/master/greedy_runner.py .
- 획득: clone, pip install -r requirements.txt; README의 ./reproduce_dispatcher_experiments.sh는 greedy_runner.py와 eval_results.py를 호출한다. greedy_runner.py가 pypy3 명령을 직접 호출하므로 Python 패키지만 설치한 환경에서는 실행기가 추가로 필요할 수 있다. https://github.com/prosysscience/PySCFabSim-release ; https://raw.githubusercontent.com/prosysscience/PySCFabSim-release/master/reproduce_dispatcher_experiments.sh .
- 중요 결함/비교 범위: 원본 greedy_runner.py는 HVLM/FIFO와 LVHM/CR만 비교한다. 이를 FIFO 대 CR의 공정한 paired variance 결과로 해석할 수 없다. 모델이 서로 다르기 때문이다. 각 모델에서 FIFO와 CR 두 정책을 모두 돌리는 2×2 교차 설계로 수정한 별도 실험이 필요하다. 실제 RNG 스트림 호출 전수 감사, 두 정책의 event ID 대응, 원시 짝 데이터와 VRF: not found.

[외부 타당성의 독립 근거] Patrick Stöckermann, Henning Südfeld, Alessandro Immordino, Thomas Altenmüller, Marc Wegmann, Martin Gebser, Konstantin Schekotihin, Georg Seidel, Chew Wye Chan, Fei Fei Zhang (2025), International Journal of Advanced Manufacturing Technology, https://doi.org/10.1007/s00170-025-16117-2 ; https://arxiv.org/abs/2505.11135 . MiniFab/SMT2020과 실제 산업 데이터의 복잡도 차이를 다루고, 실제 산업 자료는 상업적 이유로 공개할 수 없다고 Data Availability에 명시한다. 따라서 공개 팹 벤치마크는 생산순서, 부하, 장비 고장의 시뮬레이션 시험에 유용하나 실측 제조 정확성의 대체물이 아니다. 실제 데이터의 획득권과 CRN 원시 짝 결과: not found.

[제안] HVLM을 개발용, LVHM을 독립 구조 검증용으로 둘 수 있다(사용자가 이미 양쪽을 튜닝했다면 새 모델 또는 부하 조건으로 대체). 모델별 공통 외생 lot release 및 고장 잠재세계로 FIFO/CR 등 정책을 비교하고, 동일 고장 강제를 피하기 위해 외생 incident와 사용량 의존 고장을 나눈다. KPI는 같은 모델 내 tardiness 및 throughput의 차이; 서로 다른 모델의 절대비용 비교를 정책 효과로 해석하지 않는다. 이때 공개 소스의 코드 경로와 실제 변경한 RNG 계약을 기록한다.

### 3.4 CRN을 사용하는 후보 탐색의 재현 패키지 — KG-CRN

Michael Arthur Leopold Pearce, Matthias Poloczek, Juergen Branke (2022), Bayesian Optimization Allowing for Common Random Numbers, Operations Research 70(6):3457–3472. https://doi.org/10.1287/opre.2021.2208 ; 저자 공개 원고 https://arxiv.org/abs/1910.09259 ; 연구기관 기록 https://wrap.warwick.ac.uk/id/eprint/157808/ .

- 소스 https://github.com/scrambledpie/CRN (open_src branch), 저자 링크 https://bayesianblog.com/BO-CRN/ . GPL-3.0 표시. 내부 도구로 분리 실행 가능성을 검토하되 제품 코드 직접 병합 전 라이선스 검토.
- R 기반 Experiment_runner.R, CRN_BO, TestFuns, Dockerfile 제공. R 패키지 FastGP/Rcpp/R6/testit을 설치하거나 Docker로 실행. 공식 README에 연구자가 초기 작성한 연구용 코드임을 명시. 의존 패키지 버전과 재현 Docker digest, 정확한 데이터/함수 수, 공개 원시 전 결과의 크기: not found.
- 논문의 목표는 여러 난수 seed의 상관된 noisy objective를 활용해 탐색 비용을 줄이는 것이다. 목적함수 theta(x,r), x는 의사결정/튜닝 후보, r은 seed로 표현한 세계. 목표 x*=argmax_x E_r[theta(x,r)]. 새로운 seed에 평가할지 이전 seed를 재사용할지를 모델링한다. 근거: https://pubsonline.informs.org/doi/10.1287/opre.2021.2208 .
- 이 구현이 검증하는 것: 불균형 seed 재사용, 서로 다른 후보가 같은 세계를 평가할 때 통계 모델이 이를 구별하는 실험. AMS의 제한된 what-if 평가 시간에서 탐색용 비교군을 만들 수 있다.
- 검증하지 못하는 것: 내부 함수가 동일 seed에서 올바르게 동기화되는지, 실제 장비 시뮬레이션의 원시 사건 대응, 고장별 배포 효과의 독립 신뢰구간. 논문의 성능 개선은 최적화 결과이며 본 질문의 paired variance 감소와 동일 지표가 아니다. 정확한 일반화 수치 및 현재 실행 가능성의 재검증은 not found.

[제안] 후보 탐색 seed 재사용 기록을 (policy_id, world_id, cluster_id, y)로 저장한다. 최종 효과는 동일한 탐색 데이터로 재평가하지 않고 새로운 세계를 사용한다. 최적화 실험의 재현성과 최종 정책 개선의 독립적 추론을 구별하는 참고 자원으로 채택한다.

## 4. (c) 신규 공개 수치: 어떤 분모인지 확인한 다음에 비교

### 4.1 SSJ 원전의 재고정책 실증

[실증] 앞서 기술한 200일 재고 모형에서 (s1,S1)=(80,198) 및 (s2,S2)=(80,200)을 비교. 출력 차이는 실행별 평균 일일 이익 차이(후보−기준)이다. 논문이 아니라 저자 User's Guide의 재현 예제 Listing 8을 직접 읽었다. https://simul.iro.umontreal.ca/ssj-2/examples/examples.pdf .

| 방법 | 짝 수 | 평균 개선 [화폐/일] | 짝 차이 표준편차 [화폐/일] | 90% 평균 CI | 보고 CPU 시간 [s] |
|---|---:|---:|---:|---|---:|
| IRN | 5,000 | 0.266 | 1.530 | [0.230,0.302] | 0.56 |
| 2-stream CRN | 5,000 | 0.315 | 0.352 | [0.307,0.324] | 0.44 |

원전 보고 VRF = 18.85. 직접 환산 R=1/18.85≈0.0531, VRR≈94.69%, SE 비율 sqrt(R)≈0.230. 표시된 표준편차의 반올림 때문에 재계산한 비율과 조금 다를 수 있다. IRN과 CRN의 추정 평균 차이가 다르다는 사실만으로 주변분포가 변했다고 결론 내리지 않는다. 두 방법이 같은 기대량을 추정할 수 있으며 Monte Carlo 오차가 있기 때문이다. 원전의 90% 구간은 각각의 평균 CI이고 VRF 자체의 CI는 not found. 현대 CPU의 실행시간/효율 전이는 불가. 코드의 두 발생원 분리 및 비교 계약의 검증 자료로 이용한다.

### 4.2 Anderson의 CTMC — 반응 기회 동기화와 shared-intensity 결합의 공개 수치

David F. Anderson (2012), An Efficient Finite Difference Method for Parameter Sensitivities of Continuous Time Markov Chains, SIAM Journal on Numerical Analysis 50(5):2237–2258. https://doi.org/10.1137/110849079 ; 저자 공개 본문 https://people.math.wisc.edu/~dfanderson/papers/AndersonCFD_SIAM.pdf .

공개 자원은 수학식, 반응 경로, 파라미터, 알고리즘 및 재현 수치이다. 원시 sample path 파일, 저자의 MATLAB 원본 저장소 및 독립 코드 라이선스: not found. 공개 PDF를 읽을 수 있는 것과 코드 배포권은 다르다. 따라서 원 식을 바탕으로 독자 구현할 합성 benchmark이며 오픈소스 소프트웨어로 분류하지 않는다.

[확립/모형] 반응 종류 k의 상태 변화 벡터 zeta_k [개체 수], 상태 x에서의 강도 lambda_k(x) [사건/시간], 독립 단위율 Poisson process Y_k로

$$X(t)=X(0)+\sum_k \zeta_k Y_k\left(\int_0^t \lambda_k(X(u))\,du\right).$$

CRP(common reaction path)는 같은 k의 Poisson 경로를 공유하고 각각 다른 누적 위험시간에서 조회한다. 반응 순서가 다르더라도 반응 종류의 내적 시간에서 결합한다. CFD(coupled finite difference)는 각 순간 두 강도 a,b에 대해 공통 사건 강도 m=min(a,b), A 전용 a−m, B 전용 b−m으로 나눈다. 각 팔의 전체 강도는 원래 a,b와 같다. 단순한 global RNG 소비순번과 다른 coupling이며 CFD는 CRP와 같은 방법이 아니다. 원전 §2–3, https://people.math.wisc.edu/~dfanderson/papers/AndersonCFD_SIAM.pdf .

재현 대상: mRNA 수 X_1, protein 수 X_2, 네 종류 반응의 강도 (2, 10X_1, theta X_1, X_2), 초기 (0,0), theta≈1/4, T=30. 모형의 시간 단위는 예제 단위이며 반도체 공정의 실제 단위로 해석하지 않는다. 목표 J(theta)=d E[X_2(T)]/dtheta; 중앙차분

$$\widehat J=\frac1R\sum_{r=1}^R\frac{X_{2,r}^{\theta+\epsilon/2}(T)-X_{2,r}^{\theta-\epsilon/2}(T)}{\epsilon}.$$

여기서 epsilon은 두 모수 간 간격, R은 독립 경로 짝 수, J의 단위는 단백질 개수/모수 단위. epsilon이 유한하면 실제 미분에 대한 근사 편향이 남는다. 저자는 정확한 J(1/4)≈−318.073을 제시한다. 원전 (19)–(20), Tables 1–3.

| 방법 | R | epsilon=1/20, 평균의 95% CI 반폭 | epsilon=1/100, 평균의 95% CI 반폭 |
|---|---:|---:|---:|
| CMC (독립) | 10,000 | 14.7 | 74.3 |
| CRP (공통 반응 경로) | 10,000 | 5.8 | 18.6 |
| CFD (공통/잔여 강도) | 10,000 | 2.8 | 8.9 |

출처: https://people.math.wisc.edu/~dfanderson/papers/AndersonCFD_SIAM.pdf Table 1. 동일 R 및 CI 산식 가정 아래 반폭 제곱비로 분산비를 근사한다.

| 방법 | epsilon=1/20, 독립 대비 감소 | epsilon=1/100, 독립 대비 감소 |
|---|---:|---:|
| CRP | 1−(5.8/14.7)^2≈84.4% | 1−(18.6/74.3)^2≈93.7% |
| CFD | 1−(2.8/14.7)^2≈96.4% | 1−(8.9/74.3)^2≈98.6% |

이는 공개 표의 반올림된 CI 반폭을 이용한 자체 환산이며 별도 VRF 추정 CI는 not found. Table 3에서는 epsilon=1/40, 95% 반폭 6이라는 같은 목표에서 CMC 246,000짝/2364.8초, CRP 25,980짝/270.9초, CFD 4,580짝/29.2초가 필요했다. CPU 시간은 당시 MATLAB 구현·하드웨어에 의존한다. 이 표로 일반 자동차 물류에서 84–99% 감소를 주장해서는 안 된다. 이 실험은 마코프 점프 프로세스의 작은 모수 변동에 대한 민감도이며, 차량 경로 정책의 불연속 변화 또는 임의의 fault injection에 대한 실증 결과가 아니다.

[제안] 사용량 의존 고장이 강도 과정으로 모델링되어 있다면, 절대 벽시계에 같은 고장 발생을 강제하는 대안과 누적 위험을 공유하는 대안을 분리해서 시험한다. 원전 CTMC 가정을 충족하지 않는 정해진 처리시간·경로·복잡한 repair state에는 그대로 적용하지 않는다. 일반 유한기간 TAKT에서 이러한 결합의 분산 감소: not found.

### 4.3 수치 해석 계약

기존 보고서의 콜센터·미시 시뮬레이션·Starsim 논문 결과에 더하여 위 두 공개 예제가 새로운 참고 수치이다. 서로 다른 KPI, 모형, perturbation 및 비교 방법의 수치를 하나의 평균이나 범위 추정으로 합치지 않는다. 보고할 표준 지표는 다음과 같다.

$$V_m=\operatorname{Var}(D_m)=\sigma_B^2+\sigma_A^2-2\operatorname{Cov}(Y_B,Y_A),\quad
\mathrm{VRR}_m=1-\frac{V_m}{V_0},\quad \mathrm{VRF}_m=\frac{V_0}{V_m}.$$

V_0는 동일 정책과 주변분포의 IRN 차이 분산 [KPI^2]; m은 CRN 방식; VRR과 VRF는 무차원. 음의 VRR은 분산 증가. n 독립 짝의 SE는 sqrt(V_m/n). V_0=0이면 비율 NA. V_m=0이고 V_0>0이면 이론 VRF가 무한이지만 표본 0만으로 이를 선언하지 않는다. 근거: https://doi.org/10.1287/mnsc.38.6.884 .

추가로 기존 same-seed를 M1, 의미 주소형을 M4라고 할 때

$$\mathrm{Retain}=\frac{V_0-V_{M1}}{V_0-V_{M4}}$$

을 M4가 V_0보다 작은 경우에만 보고한다. 이는 M4가 얻은 감소량을 기준으로 기존 방식이 남긴 감소의 비율이며, 보편적 효율 척도가 아닌 본 보고서의 진단값이다. 0–1 범위를 벗어날 수 있으므로 잘라내지 않는다. 직접 관련 자동차 물류에서의 Retain 수치: not found. 식은 위 분산 항등식에서 구성했다.

같은 시간 예산으로 비교할 때 짝당 실행시간 c_m [초]를 재고 Eff=(V_0 c_0)/(V_m c_m)를 사용한다. 큰 표본에서 같은 예산에 대한 평균 추정 분산 역비. 시간·variance reduction·policy improvement는 세 개의 다른 측정치다. 공개 원전의 예: https://people.math.wisc.edu/~dfanderson/papers/AndersonCFD_SIAM.pdf Table 3.

## 5. (e) 독립 oracle — 이벤트 순서/개수를 바꾸는 직접 실행 합성 벤치마크

기존 보고서의 처리시간 단순 합 fixture는 순서가 달라도 통계 효과가 우연히 동일할 수 있다고 주의했다. 여기서는 개체마다 다른 비용 가중치를 적용하여 실제 소비순서와 사건 대응의 차이가 분산에 나타나게 한다. 모든 수치와 데이터는 본 보고서에서 새로 구성한 합성 자료다. 외부 원시 데이터 URL: not found(재현에 필요한 모든 생성 규칙과 코드는 아래에 제공). 본 보고서 작성 시 NumPy 2.3.5에서 실행하였다. NumPy Philox의 direct key/counter API와 고정 integer stream 보장 설명: https://numpy.org/doc/stable/reference/random/bit_generators/philox.html .

### 5.1 이론 oracle

외생 이벤트 a,b,c의 잠재 U_a,U_b,U_c는 독립 Uniform(0,1). 비용 가중치 w=(1,2,4) [비용 단위], 정책 B는 a→b→c, 정책 A는 c→a 순으로 처리하고 b는 수행하지 않는다고 가정한다. 이벤트를 삭제하는 것이 실제 업무 성과 개선이라는 뜻은 아니며, 순전히 난수 호출 계약을 시험하는 모형이다. 분포 주변값은 동일하게 유지한다.

- 기준: X=U_a+2U_b+4U_c.
- IRN 후보: Z=4V_c+V_a, V는 U와 독립이고 각각 Uniform(0,1).
- 순차 동일 seed 후보: Z=4U_a+U_b. c에 a의 첫 draw가 쓰이고 a에 b의 둘째 draw가 쓰인다.
- 의미 주소 후보: Z=4U_c+U_a. 개체별 잠재값을 보존한다.

[확립/직접 도출] E[X−Z]=1, Var(U)=1/12. 기준 분산=21/12, 후보 분산=17/12.

$$V_{\rm IRN}=38/12,\qquad V_{\rm seq}=(-3)^2/12+1^2/12+4^2/12=26/12,\qquad V_{\rm key}=4/12.$$

| 방법 | 이론 V [비용²] | 이론 VRR | 이론 VRF |
|---|---:|---:|---:|
| IRN | 3.166667 | 0% | 1 |
| 순차 동일 seed | 2.166667 | 31.5789% | 1.4615 |
| 의미 주소 | 0.333333 | 89.4737% | 9.5 |

이론 Retain=(38−26)/(38−4)=12/34≈35.29%. 동기화가 깨져도 일부 분산 감소가 남지만, 순차 방식의 이득을 완전한 사건 대응으로 착각하면 안 된다. 위 수치는 직접 유도한 fixture 정답이며 실무 공장 결과가 아니다. 분산 항등식 근거 https://doi.org/10.1287/mnsc.38.6.884 .

별도 홀드아웃 반례: X=U, Z=1−U (같은 잠재값을 다른 방향의 결과 함수에 사용). IRN에서는 Z=1−V. 두 팔의 주변분포는 각각 동일 Uniform(0,1)이다. 기대 개선 0. V_IRN=1/6, V_key=1/3. VRR=−100%, VRF=0.5. 같은 난수 사용 자체가 완벽하여도 출력 반응이 음의 상관이면 이득을 잃는다.

### 5.2 실행 코드 및 실행 결과

Python + NumPy 2.3.5; root key는 테스트용 정수이며 운영 비밀 시드가 아니다. 배열의 열이 의미 ID에 해당하는 사전 생성 oracle이다. 실제 engine의 event-indexed counter encoding 또는 collision 안전성을 검증한 것은 아니다. 한 row를 독립 Monte Carlo 반복으로 취급한다(통상 PRNG의 독립 표본 근사). 같은 baseline 배열을 세 방법에서 재사용하므로 방법 간 추정치의 불확실성을 비교할 때 row 단위 공동 재표본이 필요하다.

~~~python
import numpy as np
from numpy.random import Generator, Philox

def fixture(n, root):
    u = Generator(Philox(key=root, counter=0)).random((n, 3))
    v = Generator(Philox(key=root+1, counter=0)).random((n, 3))
    x = u @ np.array([1., 2., 4.])
    a = {
        "IRN": 4*v[:, 2] + v[:, 0],
        "seed-only": 4*u[:, 0] + u[:, 1],
        "event-key": 4*u[:, 2] + u[:, 0],
    }
    hold = {"IRN": 1-v[:, 0], "event-key": 1-u[:, 0]}

    def stat(x, alternatives):
        var0 = np.var(x-alternatives["IRN"], ddof=1)
        for k, y in alternatives.items():
            d = x-y
            v_d = np.var(d, ddof=1)
            yield (k, float(np.mean(d)), float(v_d),
                   float(1-v_d/var0), float(np.corrcoef(x,y)[0,1]))
    return list(stat(x, a)), list(stat(u[:, 0], hold))

print(np.__version__)
print("development", fixture(100000, 20261129)[0])
# 새로운 key 두 개를 사용한, 방향이 반대인 반례.
print("holdout", fixture(100000, 20261131)[1])
~~~

[자체실행 결과; root=20261129 및 20261131, 각각 n=100,000]

| 시험 | 모드 | mean D | 표본 s_D² | VRR | 출력 rho |
|---|---|---:|---:|---:|---:|
| 재정렬·삭제 | IRN | 1.000701 | 3.169595 | 0% | −0.001008 |
| 재정렬·삭제 | seed-only | 0.999893 | 2.173227 | 31.4352% | 0.316996 |
| 재정렬·삭제 | event-key | 0.998675 | 0.332089 | 89.5227% | 0.900158 |
| 반대방향 홀드아웃 | IRN | −0.000746 | 0.166716 | 0% | −0.001809 |
| 반대방향 홀드아웃 | event-key | −0.000894 | 0.333245 | −99.8878% | −1.000000 |

위 값은 본 채팅의 실제 계산값이며 독립 연구팀이나 사용자 저장소에서 실행한 결과가 아니다. 라이브러리 참조: https://numpy.org/doc/stable/reference/random/bit_generators/philox.html . 이론과 표본값의 가까움은 합성 oracle에 한정한 확인이다. 실행시간, bootstrap CI 및 타 언어 비트 정답 비교는 측정하지 않았다. 100,000은 예제 반복 수이지 TAKT에 필요한 표본 수가 아니다.

[제안] 아래 반증 시험을 이 oracle에 추가한다. 고정 stable ID를 가진 개체 b가 삭제될 때 c의 원시 bit가 변하면 실패, 같은 개체 안에서 불필요한 rejection subdraw를 삽입했을 때 뒤 variate의 bit가 변하면 실패, event scheduler의 처리 순서를 섞거나 worker 수를 바꿨을 때 semantic key/value map이 달라지면 실패. 두 정책의 출력이 반대 방향일 때 VRR가 음이 될 수 있다는 반례를 harness가 정확히 보고하지 않으면 통계 평가기 실패. 잠재변량이 고정되었다고 미래 상태까지 고정하는 오류가 있는지 별도 검사한다.

## 6. (e) TAKT에 가져올 벤치마크 시험 계획 및 판정

### 6.1 자료/코드 권리 및 보존 계약

[제안] 공개 저장소의 버전은 다운로드 시 git SHA/tag, 데이터 파일 SHA-256, 라이선스 본문 및 획득일로 고정한다. 라이선스 미확인 데이터는 URL과 추출한 측정 정의만 저장하고 원자료 재배포를 보류한다. 아래는 재사용 승격 단계이다.

| ID | 자료 | 채택 목적 | 확인 필요 |
|---|---|---|---|
| E1 | SSJ 2015 예제 + 현행 SSJ | 발생원별 스트림/짝 반복 | 2015 소스 권리, 현대 버전의 재현 수치 |
| E2 | RandomGen, Random123 참조, TestU01 | bit·분포·주소 검사 | 알고리즘 버전, width, lane, 라이선스 고지 |
| E3 | EURO-NeurIPS | 환경/solver 분리 및 숨은 미래 차단 | CC BY-NC; 상업 이용 제외 또는 별도 허락 |
| E4 | SVRPBench | 동적 이동시간과 도로 장애 | 실제 독립 seed 목록, 도로 데이터 권리, 데이터 count |
| E5 | SMT2020/PySCFabSim | dispatch 교차실험과 부하·고장 스트레스 | 데이터 라이선스, 양 정책의 같은 모델 실행 |
| E6 | Anderson CTMC 모형 | 위험시간과 split coupling의 검증 | 자체 구현, 원시 코드/경로 not found |
| E7 | KG-CRN | 탐색에서 seed 재사용 로그와 별도 시험 | GPL-3.0 및 의존성, 최종 독립 검증 |

자료별 원문 URL은 §2–4에 기재. 이 표의 승격은 권고이지 이미 의존성을 추가했다는 뜻이 아니다.

### 6.2 baseline, 비교군, 홀드아웃을 갖춘 3층 시험

[제안] 1층은 합성·공개 oracle, 2층은 공개 응용 벤치마크, 3층은 내부 TAKT이다. 공개 시험의 baseline은 원본 프로그램/데이터 버전이며, 내부 baseline은 현재 사용 중인 정책과 장부를 봉인한 실행이다.

| 모드 | RNG 구조 | 기대하는 시험 |
|---|---|---|
| M0 IRN | 두 정책 독립 확률 세계 | 분산 비교 분모 |
| M1 기존 | 동일 seed, 현재 구현 소비순서 | 실제 현행 효과 |
| M2 source | 원천별 스트림과 독립 반복 서브스트림 | 사건 원천 간 어긋남 완화 |
| M3 entity | 개체별 스트림 및 잠재 draw의 사전 할당 | 삭제·재정렬 분리; 개체 내부 분기 검사 |
| M4 key | 사건 의미주소 + 역변환/전용 subdraw | 공통 의미 주소 비트 일치 |
| M0' | M4와 동일 구현이나 팔별 독립 key | 새로운 구현에서 주변분포와 IRN 분모 확인 |

M3에서 정책에 따라 신규 개체 ID가 순서대로 할당되면 M4와 동일한 의미 결합이 아니다. M4에서는 추가 사건을 위한 전역 발생 번호 대신 외생 원인이나 부모·기회 번호를 정의한다. 주소가 같으면 동일한 확률적 의미라는 계약을 선언한다. 출처/구현 비교 근거: https://umontreal-simul.github.io/ssj/docs/master/namespaceumontreal_1_1ssj_1_1rng.html ; https://bashtage.github.io/randomgen/bit_generators/philox.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py .

| split | 개발/비교 | 봉인 검증 | 반증 목표 |
|---|---|---|---|
| 합성 | §5 가중 이벤트 삭제·순서 변경 | §5 반대 방향 반례, 신규 key | 비트 동일과 분산 감소가 별개 |
| 재고 | SSJ 원전 M0/M2 | 다른 S, p 및 달력일 event key 대조 | 조건부 소비의 추가 동기화 |
| 운송 공개 | EURO-NeurIPS 공개 인스턴스 일부, greedy/lazy | 미사용 인스턴스·새 seed, SVRPBench 크기/도시 조건 | 환경 요청 불변, 미래 정보 차단, 이동시간 의존성 |
| 팹 공개 | HVLM FIFO/CR 두 정책 | LVHM 또는 사전 봉인한 부하/고장 패턴, 두 정책 | 동일 판 비교, 장비/lot의 기회 대응 |
| TAKT 물류 | Leipzig 현재 배차 B 및 후보 A | 미사용 seed + 예: Skoda 판(이미 튜닝에 사용했다면 다른 판) | 총비용/OTIF, 적법성, 분산효율 |
| TAKT 제조 | 현재 AMS 정책 대 후보 레버, 기기 고장 pilot | 미사용 snapshot/world 및 희귀 소모품/환경/사람 층 | 고장 조건부 개선, 분모 고정 |

Skoda, 층 분리, 시드 수는 설계 제안이며 실제 프로젝트의 비사용 여부는 not found. 실제 정책 선택 및 판단 문턱은 기존 계약과 담당자가 확정한다. 외부 벤치마크의 입력은 실제 배포 분포가 아니다. 내부 평가 기간과 종료 장부는 기존 브리프에 따르며 미완료 비용을 누락하는 문제는 CRN과 별도로 고친다.

### 6.3 실행 데이터 형태

[제안] 최소 재현 패키지는 별도 manifest.json, random-address.csv(또는 Parquet), observations.csv, runs.csv, pair-results.csv, test-report.json 및 README이다. 실제 GitHub 저장소에는 이번 보고서 파일만 커밋하고 이러한 파일을 만들거나 엔진을 변경하지 않는다.

~~~text
manifest: dataset_version, dataset_hash, license_url, engine_commit,
          policy_commit, rng_mode, algorithm, rng_schema, transform_version,
          split, scenario_id, population_definition, p_s, H, tick_seconds
runs:     experiment_id, world_id, independent_cluster_id, arm, baseline_id,
          scenario_id, fault_stratum, outcome_status, wall_seconds,
          C_stop, C_late, C_total, due_orders, ontime_orders,
          eligible_faults, resolved_faults
random:   world_id, source, stable_entity_id, opportunity_id, variate,
          subdraw, key_hex, counter_hex, lane, raw_bits, event_tick,
          expected_shared, observed_state_hash
pair:     cluster_id, world_id, baseline_id, candidate_id, rng_mode,
          D_cost, D_otif_pp, D_resolve_pp, mapping_mismatch, excluded_reason
~~~

정시율은 기간 내 납기인 외생 주문 집합 J에 대해 100×정시완료 수/|J| [%], 미완료는 실패; J=0은 NA. 고장 해결률은 사전 지정 외생 평가 기회 F를 분모로 100×해결 수/|F|, F=0은 NA. 시나리오별 모집단, 평균 실행 KPI와 pooled event rate의 차이를 명시한다. 공유 baseline에 여러 후보를 달았으면 원시 baseline을 복제하여 독립 관측으로 세지 않고 동일 world/cluster의 후보 전체 차이 벡터를 하나의 재표본화 단위로 보존한다. 공식 paired CI 참고: https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm .

### 6.4 정렬과 분산의 실측 지표

[제안] 독립 세계 r에서 두 팔의 공통 의미주소 집합 G_r를 구한다. G는 실제 발생 교집합 중 사전에 동기화가 요구된 공통 의미주소이며, 주소의 의미가 같은지 사전 정의한다. A-only/B-only 사건 및 잠재 공통 기회 중 한쪽에서 미사용한 수는 별도 집계한다.

$$M=\frac{\sum_r\sum_{g\in G_r}1\{u_{B,r,g}\ne u_{A,r,g}\}}{\sum_r |G_r|},\qquad
J=\frac{|G_B\cap G_A|}{|G_B\cup G_A|}.$$

M은 요구된 shared draw의 raw bit 불일치율, J는 실제 사용 주소 집합의 교집합 비율로 단위 없음. J가 작다고 반드시 동기화 실패는 아니다. 정책으로 한쪽에서만 발생하는 적법한 사건은 실제 divergence의 일부이다. 분모 0은 NA. 주소 충돌 및 의미상 같은 사건이 잘못 분리된 경우는 bit 비교 외에 독립 검사한다. 순차 seed, M2/M3/M4의 동일 사건 불일치와 시간별 R을 비용/OTIF/고장 KPI 각각 보고한다. RNG의 모드별 로그 버전을 고정해야 하는 구체적 사례: https://docs.starsim.org/whatsnew.html .

표본 분산 s_D²=(1/(n−1))sum(D_r−bar D)² 및 s_D/sqrt(n). 고정된 한 층에서 짝이 독립이고 정규성 또는 큰 표본 근사가 적절한 경우 CI = bar D ± t_(n−1,0.975) s_D/sqrt(n). 여러 후보와 baseline 공유, 시나리오와 고장 과표집이 있으면 cluster bootstrap에서 동일 세계의 모든 후보 벡터 및 필요 시 모든 층 결과를 함께 샘플링한다. 신뢰구간, VRF 및 Eff를 함께 산출하고, VRF 비율의 분모 0 및 음의 VRR을 보고한다. 참고 https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://online.stat.psu.edu/stat506/Lesson06 .

[제안] 개발 파일럿의 100개 독립 세계/층(예시)으로 s_D를 추정하고 원하는 평균 CI 반폭 w [KPI 단위]를 사전에 정한다. 정규 근사 n≈(1.96s_D/w)^2로 계획하되 희귀 고장·극단 비용·다중 비교 때문에 부족할 수 있다. 홀드아웃 n은 파일럿에서 계산 후 고정. 기존 연구나 100,000 합성 표본을 그대로 필요 표본 수로 쓰지 않는다. 실제 TAKT s_D, w, n: not found.

### 6.5 결과가 어떤 경우 방법을 무효화하는가

| 검증 항목 | 채택 조건(본 보고서 제안) | 반증 또는 보류 |
|---|---|---|
| 주소와 재생 | 고정된 기대 공유 주소에서 raw bits 불일치 0; 저장/복원 후 같은 주소, worker·정렬 변경에도 같음 | 불일치 1 이상, 의미 충돌, 비트/분포 버전 불명 |
| 주변분포 | M0'와 M0 및 모형 oracle의 사전 정의한 동등성 범위, 알려진 물리 의존구조 일치 | 난수 방식 변경이 정책 단독의 주변분포나 동작을 바꿈. 분산이 감소해도 무효 |
| 비선견 | 사전 정의 정보만 공개; 실행 세계의 미래, 주입 정답, 홀드아웃 결과 누출 0 | 미래 정보 이용 한 건이라도 발견 |
| 분산 효율 | 독립 홀드아웃의 주 KPI에서 VRF CI 하한 > 1 | CI 상한 < 1이면 해당 범위의 효율 주장은 반증; 1 포함 시 미확정 |
| 기존 방식 대비 | V_M1/V_M4의 CI 하한 > 1 | 추가 감소가 없으면 개선 효과 주장 보류; 디버깅 가치는 별도 |
| 동일 wall budget | Eff CI 하한 > 1 또는 별도로 확정된 재현성 요구 | 같은 시간에서 나쁘면 분산 감소 수단으로의 승격 보류 |
| 정책 성과 | 고정된 기존 judging contract 충족 | 분산 감소만으로 정책 성과 채택 금지 |
| 독립 외부 검증 | 미사용 판·고장 strata에서 각 주장 범위 내 통과 | 개발판에 한정된 효과를 일반 배포 효과로 외삽 금지 |

근거와 사례: https://doi.org/10.1287/mnsc.38.6.884 ; https://simul.iro.umontreal.ca/ssj-2/examples/examples.pdf ; https://people.math.wisc.edu/~dfanderson/papers/AndersonCFD_SIAM.pdf ; https://ortec.github.io/euro-neurips-vrp-2022/ . 여기서 0 불일치와 CI 하한 등의 채택 문턱은 이번 보고서가 정한 테스트 계약이며 공개 문헌에서 요구한 규격은 아니다.

## 7. 증거의 한계와 재사용 우선순위

| 구분 | 판정 |
|---|---|
| 확립 | CRN은 결합을 바꾸고 주변분포 보존 시 평균 차이 목표는 유지; 분산은 공분산에 의존. https://doi.org/10.1287/mnsc.38.6.884 |
| 관행 | 발생원별 스트림+서브스트림 리셋은 실행 코드와 예제가 있음. https://simul.iro.umontreal.ca/ssj-2/examples/examples.pdf |
| 관행 | 동적 경로 대회가 환경 seed와 solver seed, 관측 API, 숨은 인스턴스를 구별. https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| 실증 | SSJ VRF 18.85; CTMC CRP/CFD에서 조건부 큰 분산 감소; 모형과 비교 지표가 서로 다름. https://simul.iro.umontreal.ca/ssj-2/examples/examples.pdf ; https://people.math.wisc.edu/~dfanderson/papers/AndersonCFD_SIAM.pdf |
| 자체실행 | §5에서 가중 이벤트 정렬 89.52% 감소 및 반례에서 약 99.89% 증가. 자체 합성 oracle이고 실제 TAKT와 다름 |
| 조건부 | SVRPBench와 SMT2020의 현실성 및 배포 분포 전이; 실제 데이터가 아닌 합성/공개 테스트베드의 한계. https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html ; https://doi.org/10.1007/s00170-025-16117-2 |
| not found | 같은 실제 자동차 인바운드 및 제조 고장 세계에서 IRN·순차·원천·개체·의미주소를 모두 비교한 공개 원시 짝 결과 |
| not found | 공개 원시 paired CSV 및 원시 경로 데이터(SSJ와 Anderson), SMT2020 독립 데이터 라이선스, 정확한 전체 규모/바이트 수 일부, 실제 배포 가중치 |
| not found | 실제 TAKT의 RNG key map, 의미 정렬 불일치율, 실제 VRR/VRF 및 CI, 계산 효율, 독립 홀드아웃 성과 |

조사 한계와 무단 결정: 일반 채팅 웹 검색이며 체계적 전수 리뷰가 아니다. 위 원 논문·공식 문서·저자 저장소의 반환된 본문/코드를 확인하였으나 Anderson 및 SSJ PDF 페이지 스크린샷은 cache miss로 실패해 텍스트에 의존했다. SMT2020 공식 사이트는 열리지 않아 논문 및 PySCFabSim 저장소를 근거로 하였다. 개별 공개 패키지를 설치하거나 대회를 실제 재실행하지 않았다. 데이터 파일 다운로드·라이선스 전체 검증·정확한 크기 측정을 하지 못한 것은 not found로 표시하였다. 자체 실행은 NumPy 합성 fixture에 한정한다. 예제 key, 정책 조합, 홀드아웃 판, 표본 계획, 통과 기준은 사용자 승인된 규격이 아니라 연구 제안이다. 실제 엔진 코드나 기타 저장소 파일을 변경하지 않는다.

## 8. 최종 권고 — 이 관점이 우리 사례에서 바꾸는 것

| ID | 기존 설계에 추가할 구체적 변경 | 근거 원문 URL |
|---|---|---|
| Q115-D01 | SSJ InventoryCRN으로 stream/substream 반복 계약 및 실제 분산비 회귀 시험 추가 | https://simul.iro.umontreal.ca/ssj-2/examples/examples.pdf ; https://github.com/umontreal-simul/ssj |
| Q115-D02 | RandomGen 등과 key/counter/lane 비트 교차검증; TestU01 품질 검사와 의미 주소 검증 별도 | https://bashtage.github.io/randomgen/bit_generators/philox.html ; https://simul.iro.umontreal.ca/testu01/tu01.html |
| Q115-D03 | 역변환 및 사건 전용 subdraw를 source/entity/key 비교군으로 검증 | https://simul.iro.umontreal.ca/ssj-2/examples/examples.pdf ; https://doi.org/10.1287/mnsc.38.6.884 |
| Q115-D04 | EURO-NeurIPS의 관측/controller/환경 seed 분리를 가져와 미래 정보 차단과 주문 trace 대조 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py ; https://proceedings.mlr.press/v220/kool23a.html |
| Q115-D05 | SVRPBench로 이동시간의 외생 충격과 다른 경로/시간대 스트레스 시험, 실제 물류 검증은 별도 | https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://github.com/yehias21/svrpbench |
| Q115-D06 | SMT2020은 동일 모델 안에서 FIFO/CR 교차실험, 모델별 홀드아웃; 데이터 권리 확인 | https://doi.org/10.1109/TSM.2020.3001933 ; https://github.com/prosysscience/PySCFabSim-release/blob/master/greedy_runner.py ; https://doi.org/10.1007/s00170-025-16117-2 |
| Q115-D07 | 외생 사건과 사용량 의존 고장의 내적 위험시간을 구별하고 CTMC oracle에서 coupling 검증 | https://people.math.wisc.edu/~dfanderson/papers/AndersonCFD_SIAM.pdf |
| Q115-D08 | 후보 탐색의 seed 재사용 로그를 별도 저장하고 최종 독립 세계에서 재평가 | https://doi.org/10.1287/opre.2021.2208 ; https://github.com/scrambledpie/CRN |
| Q115-D09 | RNG 알고리즘·주소·변환 버전 변경을 baseline 재생성 사유로 관리 | https://docs.starsim.org/whatsnew.html |
| Q115-D10 | 가중 삭제 oracle 및 음의 상관 반례를 CI/variance harness의 필수 테스트로 추가 | 본 보고서 §5(코드 및 계산 결과); https://doi.org/10.1287/mnsc.38.6.884 |
| Q115-D11 | 실험별 배포 모집단, 독립 cluster, 공유 baseline ID, 짝 차이, strata 가중치, 불확실성 저장 | https://online.stat.psu.edu/stat506/Lesson06 ; https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm |
| Q115-D12 | 공개 자료 이용조건을 코드/데이터로 분리하고 실제 TAKT의 효과 수치가 없으면 not found 유지 | https://github.com/bashtage/randomgen/blob/main/LICENSE.md ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://simul.iro.umontreal.ca/testu01/copyright.html |
