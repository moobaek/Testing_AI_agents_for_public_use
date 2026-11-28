---
id: Q121-webgpt-data
question_id: Q121
domain: logistics
source: webgpt-data
title: 생산 · 물류 시뮬레이션에서 옮겨 다니는 병목을 찾는 법
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q121 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q121 연구 보고서 — 이동 병목 검출을 위한 재사용 가능한 증거와 독립 벤치마크

조사일: 2026-11-29. 대상: TAKT 자동차 인바운드 생산·물류 시뮬레이터. 관점: 공개 데이터, 벤치마크 인스턴스, 실행 가능한 연구 코드, 재현 패키지, 대회에 한정.

## 0. 핵심 결론과 기존 조사와의 차이

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q121/webgpt.md 를 GitHub에서 읽었다. 이미 다룬 Roser–Nakano 직렬선 비교, PrEPFlow/BottleNext, West의 시간 단계 샘플, Bilge–Ulusoy AGV 예제와 Aihong-Sun 변형, SimPy, SciPy, Bosch 기밀 데이터, GAROPS 및 항만 연구를 다시 조사 목록의 중심에 놓지 않는다. 방법의 정의는 자료와 시험을 연결하는 데 필요한 최소 범위만 인용한다.

이번 조사로 바뀌는 결론은 다음과 같다.

1. **산업적 물류 입력과 해답을 함께 갖춘 가장 직접적인 신규 자료는 Renault의 다품목 IRP**다. 71개 실험 인스턴스에 대한 공개 재현 스크립트, 별도 해답 압축 파일과 MIT 코드가 있다. 그러나 역물류이며 생산 정지와 조립의 AND 조건을 관측한 데이터는 아니다. 출처: https://doi.org/10.1287/trsc.2022.0342 ; https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl
2. **생산과 유한 운반 장비를 함께 모델링하는 구조적 검증에는 SMAT2022**가 유용하다. 반도체 공장의 운반망·차량·포트·공정을 별도로 기술하고, 운송시간을 독립 상수로 처리할 때와 운반망을 시뮬레이션할 때의 차이를 보고한다. 출처: https://informs-sim.org/wsc22papers/339.pdf ; https://github.com/kwoo-lee/SMAT2022
3. **차량·재고·운송능력의 계산 검증에는 DIMACS IRP**가 유용하다. 1,040개 중 알려진 불가능 인스턴스 2개, 용량 반올림 차이, 외부 해답표의 누락을 명시한 자료라 성공 사례뿐 아니라 실패 판정기도 만들 수 있다. 출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing
4. **실시간 정보 제약은 EURO Meets NeurIPS 2022의 컨트롤러로 독립 검증**할 수 있다. 다만 원 문제는 차량 수 무제한이므로 공유 차량군 병목 자체의 검증에는 사용할 수 없다. 교통 불확실성 및 다중 차량·거점 변형은 MIT 공개 SVRPBench로 보완한다. 출처: https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://github.com/yehias21/svrpbench
5. **원시 상태 로그와 재실행 모델을 구분**한다. 실험실 상태 CSV, 컨테이너 물류 OCEL, NIST SimPROCESD, FactorySimPy, RinSim을 이용하면 각각 상태 파싱, 다중 객체 연결, 직렬 흐름, 운반 모델을 별도로 검증할 수 있다. 그러나 동일 자료에서 다섯 탐지법의 틱별 경제 병목 정답까지 얻지는 못한다. 출처: https://zenodo.org/records/5078737 ; https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://github.com/usnistgov/simprocesd ; https://github.com/FactorySimPy/FactorySimPy ; https://rinsim.rinde.nl/

**직접 대응하는 자동차 인바운드 공유 트럭군의 공개 관측 데이터, 각 의사결정 시점의 병목 정답 및 독립 개입 결과를 함께 제공하는 표준 벤치마크: not found.** 해당 5개 자동차 지역의 실제 차량, 납기, 자재 수불 및 생산 정지의 시각 동기화 원시 로그: not found. 공개 연구의 수치로 TAKT의 정답을 대신하지 않는다.

근거 구분: [확인] 원 출판사·저자·대회·저장소의 설명/파일 목록/라이선스에서 확인; [제안] TAKT용 변환·판정 방법, 새 실험의 설계; [조건부] 원 자료의 모델 가정 아래 성립; [not found] 조사한 공개 원천에서 확인하지 못한 사항. 공개 열람과 상업 사용·재배포 권리를 혼동하지 않는다. 이번 조사는 다운로드 페이지, 저장소 문서, 논문 원문·초록을 검토했으나 대용량 자료 전체 다운로드, 코드 실행, 독립 정답 검산 및 TAKT 재시뮬레이션은 실시하지 않았다.

## 1. 무엇을 검증할 데이터인가: (a) 의사결정 시점과 정답의 계약

TAKT의 사용자 제공 조건: 공급사–부품 공장–조립 공장 네트워크, 공유 트럭, 1틱 30초, 유한 기간 약 8.6일. 내부 브리프 00-PROJECT-BRIEF.md의 Leipzig 기준 24,780틱, 배치 시작의 BOM 동시 충족, 운전·휴식 제약 및 기존 장부를 사용한다. 내부 브리프의 공개 URL은 not found. 이 숫자들은 실공장 자료가 아니다.

자료를 아래 네 가지 증거층으로 분리한다. 단일 출처가 모두 충족한다고 간주하지 않는다.

| 층 | 필요한 입력 | 검증할 대상 | 자료가 부족할 때 금지하는 결론 |
|---|---|---|---|
| E1: 로그 | 자원 ID, 상태 시작/종료, 시각, 차단·기아/대기 사유 | APM, Arrow, Turning Point 구현 | 활동기간 최장이 곧 경제적 개선의 정답이라는 주장 |
| E2: 재현 모형 | 공정, 연결, 버퍼, 운반 자원, 난수·정책 | 동일 사건에서 상태 탐지·병목 이동의 재현성 | 특정 산업의 실제 효과 크기 |
| E3: 최적화 인스턴스와 해답 | 수요, 재고, 용량, 거리/시간, 해답 및 검산기 | 재고·배차 제약, LP 완화, 정수 개입의 방향 | 최적 경로 또는 makespan 해답을 시점별 병목 라벨로 대체 |
| E4: 개입 실험 | 동일 초기 상태의 기준과 후보 팔, 동일 외생 사건 | 인과적·경제적 병목 정답 | 미실행 반사실의 효과를 관측 사실처럼 취급 |

이 분류는 본 보고서의 검증 설계다. E1의 구체 원천은 https://zenodo.org/records/5078737 ; E2는 https://informs-sim.org/wsc22papers/339.pdf ; E3은 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; E4의 공통난수 이론은 Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 이다.

의사결정 시점 $t$의 정보 집합 $\mathcal F_t$는 공개된 작지, 현재 재고, 현재까지 기록된 상태와 예약, 차량 위치·적재·운전자 잔여시간, 현재 도크 대기열, 당시 사용 가능했던 예측으로 제한한다. 미래 이벤트 및 완료된 활동기간의 미래 부분은 평가 전용이다. 원본 시드 전체는 탐지기에 넘기지 않는다. 이 제약을 코드 경계에서 강제하는 비교 사례는 EURO Meets NeurIPS의 environment/controller: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.mlr.press/v220/kool23a/kool23a.pdf 이다.

장부와 평가 정답은 데이터 어댑터가 바꾸면 안 된다. 기존 장부를 다음처럼 표현한다(사용자 명세로부터의 정의).

$$
J_{\rm old}(H)=\sum_{k=0}^{H-1}\sum_p c_p I_p(k)
+\sum_{j:C_j\le H}q_jr_j(C_j-d_j)_+
+J_{\rm truck}+J_{\rm inv}+J_{\rm other}.
$$

$H,k,d_j,C_j$는 틱, $I_p(k)$는 수요가 존재하지만 자재 부족으로 실제 정지비가 발생하는 플래그, $c_p$는 비용/틱, $q_j$는 작지 수량, $r_j$는 비용/(개·틱), $(x)_+=\max(0,x)$이다. 공통 경계 $H$까지 release된 고정 코호트 $R_H$에 대해 보조 장부를

$$
J_{\rm late,accrued}(H)=\sum_{j\in R_H}q_jr_j[\min(C_j,H)-d_j]_+
$$

로 둔다. 미완료 $C_j=\infty$. 기존 완료시점 부과 항을 이 항으로 대체한 보조 총비용을 $J_{\rm accrued}$라 한다. 완료 비용을 다시 더하지 않는다. 납기 이후 release되는 특례가 있으면 청구개시 규칙을 먼저 확정한다. 이는 프로젝트의 종료 경계 편향을 검증하는 제안이지 외부 벤치마크의 비용 정의가 아니다.

$$
\operatorname{OTIF}_H=\frac{\sum_{j\in D_H}\mathbf1(C_j\le d_j)}{|D_H|},
\quad D_H=\{j:0\le d_j\le H\}.
$$

분모 0은 NA, 미완료는 실패로 포함, 정책 간 동일한 납기 코호트 사용. 생산량, 미완료 수량, 법규 위반, 정지비 및 두 지각 장부를 따로 기록한다. 이는 내부 정의이며 외부 IRP/VRP의 목적값과 동치가 아니다.

## 2. 신규 공개 자원 목록과 우선순위 (d)

아래 P0/P1/P2는 우리 연구용 우선순위이고, 출판기관의 평가 등급이 아니다. 크기는 원천이 밝힌 인스턴스 수·행 수·다운로드 파일 크기이며 코드 LOC와 동일하지 않다. 도구의 검증된 용량·실제 실행 성공 여부를 확인하지 못하면 not found로 표기한다.

| ID | 자료 / 증거층 | 규모 | 라이선스·접근 | 권고 |
|---|---|---|---|---|
| D01 | Renault 산업 IRP, E3 | 71개 실험, 입력 83.2 MB, 해답 13.8 MB | 데이터 권리 명시 확인 not found; 공개 다운로드 | P0 산업 입력·해답 |
| D02 | InventoryRoutingLNS.jl, E3 | D01의 71개 재현, 단축 예제 | MIT 코드 | P0 해답 검산·완화 |
| D03 | DIMACS IRP, E3 | 800 소형 + 240 대형 | 공개 ZIP·검산기, 명시 라이선스 not found | P0 가능/불가능·경계 |
| D04 | SMAT2022, E2 | 4 XLSX 모델, 1,068 설비, 500 OHT | 공개 XLSX; 명시 라이선스 not found; Windows 데모 | P0 유한 차량군 구조 |
| D05 | FJCS-SDFSTs-ITTs, E3 | 43 인스턴스, 247 KB | CC BY 4.0 | P1 납기·공정 연결 |
| D06 | SDU I4.0 Lab state log, E1 | 2 CSV, 6.0 kB와 6.0 MB | CC BY 4.0 | P0 상태 파서 |
| D07 | Container Logistics OCEL, E1/E2 | v2 38.3 MB, 설명 페이지 35,761 이벤트 | 공개, v2 라이선스 확인 not found | P1 객체 연결 |
| D08 | NIST SimPROCESD, E2 | 예제·패키지, 정확한 예제 수 not found | public domain (프로젝트 명시) | P0 직렬선 독립 실행 |
| D09 | FactorySimPy, E2 | 예제·테스트·컴포넌트, 정확한 개수 not found | MIT | P0 AND 조립·유한 버퍼 |
| D10 | RinSim / RinLog, E2 | Java 모듈·시나리오 API, 인스턴스 총수 not found | Apache-2.0 | P1 배차·공유 차량 독립 실행 |
| D11 | EURO Meets NeurIPS 2022, E3 | 공개 250개 정적 인스턴스, 본선 숨김 100개 | 데이터 CC BY-NC 4.0, 코드 MIT | P0 정보 제한/비상업 시험 |
| D12 | SVRPBench, E3 | HF test 560행, 10–1,000 고객 | 데이터/코드 MIT | P1 교통 변동 |
| D13 | Skålnes 외 IRP 신세대, E3 | 270개, 10–200 고객, 최대 12기간 | 논문 확인; 정확한 다운로드·권리 not found | P2 획득 보류 |

각 행의 출처와 실패 요인은 §3–5에 상세히 둔다. D01–D13의 번호는 자체 증거 원장 ID이며 외부 데이터 식별자가 아니다.

## 3. 산업 데이터와 최적화 해답을 확보하는 방법

### D01/D02 — Renault 대륙 규모 재고·운송 연구: 산업 인스턴스 + 결과 + 코드

**출처:** Louis Bouvier, Guillaume Dalle, Axel Parmentier, Thibaut Vidal, Solving a Continent-Scale Inventory Routing Problem at Renault, Transportation Science 58(1), 131–151, 온라인 2023-10-31 / 권호 2024. https://doi.org/10.1287/trsc.2022.0342 ; 프리프린트 https://arxiv.org/abs/2209.00412

- 입력: https://zenodo.org/records/8177237 (2023-07-24, v1), instances.tar.gz, 83.2 MB, 저장소 표시 MD5 5a557a2edd50bb308bf955f754b22503.
- 해답: https://zenodo.org/records/8177271 (2023-07-24, v1), solutions.tar.gz, 13.8 MB, MD5 3c8c66e0a567c818b6f60443d0e9087f.
- 코드: https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; 저장소 MIT 라이선스. README는 71개 논문 실험을 재현할 수 있다고 설명한다. 두 Zenodo 레코드의 열람 결과에는 구체 라이선스 문구가 노출되지 않아 데이터와 해답의 상업 이용 및 재배포 권리 **not found**. 코드 MIT를 데이터에 자동 적용하지 않는다.
- 규모: 논문 초록 기준 평균 30 품목, 16 거점, 600 고객; 코드 및 데이터 설명에는 약 15 거점으로 표기된다. 계획 기간 21일, 수일에 걸친 운행 가능. 거점 평균 차이는 원본 파일을 검산하기 전 해결되지 않은 출처 간 표현 차이로 남긴다. 71개는 코드 README가 설명한 논문 실험 수이지 모든 압축 파일 내 행의 독립 실측 수가 아니다.

원저자 코드는 CSV 읽기, 흐름 완화 하한, 초기해 및 국소탐색, LNS를 각각 노출한다. README의 재현 절차:

    git clone https://github.com/LouisBouvier/InventoryRoutingLNS.jl.git
    cd InventoryRoutingLNS.jl
    # Julia REPL:
    using Pkg
    Pkg.activate(".")
    Pkg.instantiate()
    include("test/run_example.jl")
    # 전체 논문 재현(원저자가 매우 오래 걸린다고 명시):
    include("test/main.jl")

원본 인스턴스는 DataDeps를 통해 내려받고 공개 해답과 비교한다고 명시되어 있다. Julia 및 제3자 최적화 의존성의 버전/라이선스는 실제 설치 전에 Manifest.toml과 Project.toml을 검사해야 한다. 구체적인 재현 실행 시간, 이번 환경 실행 성공: not found. 출처: https://github.com/LouisBouvier/InventoryRoutingLNS.jl

**검증 가능 [조건부]:** 다품목 적재, 여러 거점, 다기간 재고, 경로/물량의 결합, 수량 보존 및 수송비 계산의 어댑터. 원 알고리즘의 흐름 완화 하한을 동일 목적과 제약으로 재현할 수 있는지 비교한다. 데이터 제공 해답은 비교 대상이지 전 인스턴스의 인증된 전역 최적해라는 주장이 아니다.

**검증 불가/알려진 구조 한계:** 연구 대상은 Renault 역물류이다. 수요가 있을 때 BOM 부족으로 발생하는 라인 정지, 30초 차량/도크 상태, 실제 적격 운전자 규칙, 생산능력 제약의 틱별 개입 정답, 정확한 실제 차량 증차 효과: not found. 물류 위치·품목 규모가 같다고 해서 Leipzig 장부 단위로 비용을 환산할 근거가 생기지 않는다. 연구 결과를 우리 비용의 실측 근거로 사용하지 않는다. 출처: https://doi.org/10.1287/trsc.2022.0342 ; https://zenodo.org/records/8177237

**우리 검증 [제안]:** 첫 단계에서는 모델의 생산 계층을 추가하지 않고 원 IRP 계약을 보존한다. 해답의 수량·재고·거리·적재 제약을 독립 검산한 뒤에만 생산 노드, 도크 및 차량 고정 수를 명시적으로 추가한 파생판을 만든다. 새 버전의 원본/파생 데이터와 해답은 다른 ID를 사용한다. 21일 원 조건을 먼저 보존하고, 8.6일 절단은 독립 실험으로 취급한다. 경제 병목 검증은 자체 개입 팔에서만 한다.

### D03 — DIMACS 제12회 Implementation Challenge: Inventory Routing

**출처:** Rutgers DIMACS, 12th Implementation Challenge (2020–2022), IRP track, 책임 조직자 Claudia Archetti. 원문 규정·ZIP·checker·BKS 링크: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; 행사 기록 https://dimacs.rutgers.edu/programs/implementation-challenges/

[확인] 소형 800, 대형 240, 모두 유클리드 거리. 소형 기간 3 또는 6, 대형 기간 6. 거점 공급과 고객 소비는 기간별 일정, 재고 보유비 저/고 두 유형. 입력에는 노드 수, 기간 수 $T$, 차량 용량 $Q$, 차량 수 $M$, 초기 재고, 소비·생산량, 재고 상·하한, 보유비가 포함된다. Stephan Beyer의 Python 해답 타당성 검사기가 링크되어 있다. 명시 데이터/검사기 라이선스와 정확한 ZIP 용량: not found. 파일은 해당 대회 페이지의 small/large instance와 checker 링크에서 획득한다.

원문에 설명된 비용·재고 관례를 기호 혼동 없이 다음처럼 재표현한다.

$$
d_{ij}=\left\lfloor\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}+0.5\right\rfloor,
$$

$$
I_{it}=I_{i,t-1}+q_{it}-r_{it},\quad
I_{it}\ge L_i,\quad I_{i,t-1}+q_{it}\le U_i,
$$

$$
J_{\rm IRP}=\sum_{t=1}^T\sum_{m=1}^M\sum_{i,j}d_{ij}x_{ijmt}
+\sum_{t=1}^T\sum_{i=0}^nh_iI_{it}.
$$

$q_{it}$는 기간 $t$에 고객 $i$가 받은 수량, $r_{it}$는 소비량, $I_{it}$는 종료 재고, $x_{ijmt}$는 차량 $m$이 구간 $i\to j$를 사용한 표시, $h_i$는 단위 기간 보유비, 노드 0은 거점이다. 거점 재고는 초기 재고+생산−출하. 기간 0의 보유비는 제외한다. 대회는 기간 안에서 배송이 소비보다 앞선다고 가정한다. 페이지의 수식 주변 산문에서 q/r 설명에 혼동 소지가 있으므로, 입력 포맷·checker와 대조해 배송/소비의 부호를 확정한다. 출처: 위 대회 원문.

**알려진 결함/주의 — 이 자료의 특별한 가치:**

| 공개 명시 사항 | TAKT 검증으로 변환 |
|---|---|
| Sabs5n5_5_L6, Sabs5n5_5_H6 두 인스턴스는 실행가능해 없음 | 단순히 트럭이 바쁘다는 탐지와 실행 불가능 판정을 분리 |
| 외부 BKS 표는 소형 800개 중 600개만 포함(대형은 모두 포함) | 누락 BKS는 NA; 미등록 해답을 0이나 실패로 간주하지 않음 |
| 관련 문헌 인스턴스와 차량 용량 반올림 방식 차이 | 이름이 유사해도 같은 최적값을 강제하지 않음 |
| 일정 소비·생산, 유클리드 거리, 기간 단위 | 비정상 수요 및 공장 간 실측 시간에 일반화 금지 |

모든 행의 근거는 위 공식 대회 페이지의 IRP Instances / Solution Values 섹션이다. 대회 페이지는 연결 PDF가 더 이상 관리되지 않을 수 있다고 안내한다. 따라서 자료의 동결본을 기록해야 한다.

관련 연구: Jørgen Skålnes, Simen T. Vadseth, Henrik Andersson, Magnus Stålhane (2023), A branch-and-cut embedded matheuristic for the inventory routing problem, Computers & Operations Research 159, 106353. https://doi.org/10.1016/j.cor.2023.106353 ; 저자 저장소 원문 https://ntnuopen.ntnu.no/ntnu-xmlui/bitstream/handle/11250/3109564/Sk%C3%A5lnes%2Bet%2Bal%2B-%2BA%2Bbranch-and-cut%2Bembedded%2Bmatheuristic.pdf?sequence=1 . 논문 초록은 다중차량 IRP 878개 중 741개에서 최선 알려진 해를 얻고 458개의 최적성을 증명했다고 보고한다. 이 실험 집합은 대회의 1,040개 파일과 동일하다고 가정하지 않는다. 알려진 최적해만 인증해로 취급한다.

**TAKT 사용 [제안]:** 2개 불가능 인스턴스는 parser/checker 음성 대조군으로 유지하고, 나머지 1,038개 역시 자동으로 모두 풀린다고 주장하지 말고 검사기를 실제 실행한다. 비용 회계와 재고 수불이 정확한지 검증한 후 차량 수를 ±1 변화시켜 정수해, LP 하한 및 재현 DES의 차이를 비교한다. 이로써 쌍대가격의 의미를 확인하되 대회 원 문제에 없는 생산라인 병목까지 인증하지 않는다.

### D13 — 비정상 수요와 실제 크기에 가까운 IRP 확장

Jørgen Skålnes, Mohamed Ben Ahmed, Lars Magnus Hvattum, Magnus Stålhane (2024), New benchmark instances for the inventory routing problem, European Journal of Operational Research 313(3), 992–1014. https://doi.org/10.1016/j.ejor.2023.08.010 ; 출판사 https://www.sciencedirect.com/science/article/pii/S037722172300615X

[확인] 논문 초록은 270개 인스턴스, 고객 10–200, 최대 12기간, 비정상 수요, 여러 차량·용량 및 지리 분포를 다루며 상·하한을 보고한다. 기존 벤치마크의 일정 수요 등으로 인한 대표성 한계를 보완하기 위한 설계다. 논문 전문 접근은 403, 대학 저장소 링크도 조회 실패하였다. 인스턴스 파일 직접 URL, 아카이브 크기, 데이터 라이선스, 독립 검산기: **not found**. 그러므로 이번 보고서에서 즉시 다운로드 가능한 P0와 같은 등급을 주지 않는다. 확보 후 D03의 일정 수요 가정을 제거하는 별도 외부 검증으로 사용한다.

## 4. 생산설비와 운반 능력을 결합하는 벤치마크

### D04 — SMAT2022: 반도체 AMHS의 구체 운반망

Kwanwoo Lee, Siyong Song, Daesoon Chang, Sangchul Park (2022), A New AMHS Testbed for Semiconductor Manufacturing, Proceedings of the 2022 Winter Simulation Conference, 3318–3325. 원문 https://informs-sim.org/wsc22papers/339.pdf ; 모델 https://github.com/kwoo-lee/SMAT2022 ; README https://github.com/kwoo-lee/SMAT2022/blob/main/README.md

[확인] 원 SMT2020의 생산 공정 모델을 확장한 HVLM/LVHM/HVLM_E/LVHM_E 네 XLSX. 장비 그룹 105, 설비 1,068, OHT 500, 제품별 공정 단계 242–583(논문 §3–4). 운반망 레일, 주소, bay, 설비 및 포트, 차량 유형·차량·구역 제어 정보를 담는다. README의 스키마 설명에는 여덟 추가 sheet라고 서술하면서 실제 열거는 Address, Rail, Bay, Equipment, PortType, Port, VehicleType, Vehicle, ZCU의 아홉 이름이다. 논문의 표 명칭도 다르다. 변환기에서는 실제 XLSX 헤더와 generic format을 우선 확인해야 한다. 논문의 500 OHT는 최적 차량 수가 아니라 모델 초기 설정이다.

README에 있는 PINOKIO Carlo 데모는 Windows에서만 실행된다고 설명한다. 공개 XLSX, 설명 파일, 데모 실행파일에 대한 개별 명시 라이선스·상업 사용권, 원 시뮬레이터 소스, 정확한 압축 용량, 원시 이벤트 로그 다운로드: not found. 공개 자료를 직접 읽는 것과 proprietary 데모를 자유롭게 재배포하는 것은 별개다.

논문 §4.2 Table 4(본문 및 페이지 이미지 확인)의 선택 행은 아래와 같다. 단위 초, 각 값은 해당 시뮬레이션 결과이다.

| BayCount | 총 운송시간 | 비차단 운송시간 | 다른 OHT로 인한 대기 |
|---:|---:|---:|---:|
| 0 | 42.61 | 35.71 | 6.90 |
| 2 | 110.41 | 99.85 | 10.56 |
| 5 | 141.44 | 127.94 | 13.50 |
| 10+ | 209.75 | 187.00 | 22.75 |

원문은 상세 AMHS를 모델링한 평균 운송시간 71.31초, SMT2020의 기존 운송 가정 5–10분 균등분포와 비교한다. Tool-to-tool ratio는 직접 설비→설비 이동 수/전체 이동 수로 정의되며, SMAT2022 시뮬레이션 평균 60%, 버퍼가 없는 비교 모형에서는 100%라고 기술한다. 원문에 일부 중복 문장이 존재하지만 수치와 표는 확인했다. 출처: https://informs-sim.org/wsc22papers/339.pdf

**무엇이 전이되는가:** [제안] 원시 운송시간과 다른 차량에 막힌 시간, 도크/포트 대기, 버퍼 경유 여부를 분리하는 로그 구조다. 30초 틱에서는 6.9초 수준의 대기가 양자화될 수 있으므로 이벤트 초 단위와 틱 집계의 오차를 독립 비교한다. 반도체 OHT 속도·거리·500대 및 71.31초 평균을 자동차 도로 트럭의 파라미터로 전이할 근거는 없다. 차량 증차·포트 증설에 대한 병목법별 정확도, 차량군 최적 크기 및 정지비 한계효과의 공개 정답은 not found.

**권장 검증:** 네 모델을 독립 simulator adapter로 연결하거나, 우선 공개 스키마의 작은 서브그래프를 별도로 추출한다(권리 확인 후). 운반 요청마다 실물 차량의 지정/미지정, 경로 점유, 다른 차량 대기, 입출력 포트 대기 및 생산 장비 상태를 동시에 기록한다. 동일 운반 차량으로 여러 설비가 경쟁하도록 만든 뒤 차량 수 증가와 포트 용량 증가를 분리한다. OHT 원문 재현에 성공하더라도 TAKT 자동차 운영에 대한 외적 타당성은 따로 검증한다.

### D05 — 공정 이동·납기가 포함된 Flexible Job Shop Cell 인스턴스

Derya Deliktaş, Ender Özcan, Ozden Ustun, Orhan Torkul (2024), A benchmark dataset for multi-objective flexible job shop cell scheduling, Data in Brief 52, 109946. https://doi.org/10.1016/j.dib.2023.109946 ; 공개 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10751839/ ; 데이터 2023-08-14 v1 https://data.mendeley.com/datasets/rtzby7pv7m/1 ; DOI https://doi.org/10.17632/rtzby7pv7m.1

[확인] Mendeley의 CC BY 4.0 자료. Instances.rar 247 KB, 43개 CSV 문제로 구성된다고 명시한다. 논문의 Table 1에는 1–12 소형, 13–21 중형, 22–43 대형. 마지막 43번은 터키 기관차·화차 제조 현장 문제에서 파생되었다고 논문에 설명한다. 작업, 장비, 공정 수, 셀, 부품군, 선후관계, 셀 간 이동시간, 납기, 순서 의존 셋업 등의 입력을 제공한다. 원 자료와 논문에서 RAR/ZIP 표기가 서로 달라 실제 다운로드 파일명을 기준으로 확인한다. 원 논문(최적화): Deliktaş 외 (2021), Applied Soft Computing 113(A), 107890, https://doi.org/10.1016/j.asoc.2021.107890

[조건부] 해당 데이터의 완료시간과 납기에서 스케줄링의 makespan 및 총 지각을 독립 계산할 수 있다. 우리 변환기에서는

$$
C_{\max}=\max_j C_j,\qquad TT=\sum_j(C_j-d_j)_+
$$

를 기본 단위시험으로 두고, 원 논문의 상세 목적 정의/단위를 확인한 뒤 비교한다. TAKT의 $q_jr_j$ 가중 지각과는 별개다. 원 논문은 기준 해답과 ideal/nadir 수치를 제공한다고 설명하지만 모든 해답의 전역 최적성이나 틱별 로그를 제공한다고 확인되지 않는다.

[한계] 셀 간 이동시간은 차량군의 개별 배차·회차·적격성을 완전하게 나타내는 데이터가 아니다. 동일한 공정 간 거리라도 이용 가능한 차량 대수가 다르면 이동 병목이 달라지는 것을 검증하려면 추가 모형이 필요하다. 공유 차량별 운전시간 제약, 실시간 공장 재고, 병목 정답 라벨 및 운송용량 개입 데이터: not found. 이 자료에서 납기 계산의 정확성과 교차 산업 전이를 확인하되 운송 정답은 자체 생성한다.

## 5. 로그와 독립 시뮬레이터

### D06 — SDU Industry 4.0 Lab 상태 로그

Jonas Friederich (2021), Dataset: Process Mining for Reliability Modeling of Smart Manufacturing Systems with Reduced Data Requirements, Zenodo v1, 지도 Sanja Lazarova-Molnar. https://zenodo.org/records/5078737 ; https://doi.org/10.5281/zenodo.5078737

[확인] CC BY 4.0. 두 파일은 I4.0Lab_state_log.csv (고장 없는 버전, 6.0 kB, MD5 d26f29746e4803deb9975c819b7a680c), I4.0Lab_state_log_failures.csv (고장 포함, 6.0 MB, MD5 b32419c564ce32cced188e9bc7ca1a91). 파일 행 수, 상태별 정확한 코드 목록, 타임스탬프 단위, 두 파일 간 같은 외생사건/초기 상태 여부: 원문 레코드만으로 확인하지 못함(not found). 다운로드 후 schema 확인이 우선이다. 실험실 자료이지 자동차 공장 실운영 기록은 아니다.

[제안] 두 버전 각각에서 이벤트 정렬, 중복, 결측, 음수 지속시간, 구간 겹침, 자원 상태 시간의 보존, 경계에서 검열된 활동기간을 검사한다. 고장 상태를 active에 포함/제외할 때 APM 순위가 어떻게 달라지는지 두 버전에서 비교하되 동일 시드의 통제 개입 쌍이라고 가정하지 않는다. 상태 코드에 blocked/starved와 사유가 없으면 Arrow/Turning Point 계산을 억지로 수행하지 않는다. 이 원천에 대한 다섯 병목법 정답·차량 배차 경제 라벨·알려진 오류 목록: not found.

### D07 — Container Logistics Object-Centric Event Log

Benedikt Knopp, Nina Graves (2023), Container Logistics Object-centric Event Log, RWTH Aachen / Zenodo, v2: https://zenodo.org/records/8428084 ; v1: https://zenodo.org/records/8289900 ; 모델 및 설명 https://www.ocel-standard.org/event-logs/simulations/logistics/ ; 교환 규격 https://www.ocel-standard.org/

[확인] CPN Tools로 생성된 합성 컨테이너 운송 로그. 설명 페이지는 14 이벤트 유형, 7 객체 유형, 35,761 이벤트, 14,013 객체를 보고한다. v2 레코드의 38.3 MB에는 JSON 10.2 MB, SQLite 16.1 MB, XML 12.0 MB, 변환 notebook 5.8 kB 및 CPN 모델 압축 30.6 kB가 포함된다. 설명 페이지 집계와 v2 파일 각각의 직접 검산은 하지 않았다. v1/v2 외 신규 버전 표시가 있어 이 보고서에서는 v2를 고정 후보로 둔다. v2 레코드 재접근이 429였고 상세 라이선스 확인은 **not found**. 배포 전에 원천에서 별도 권리를 확인한다.

[제안] 동일 이벤트에 주문, 운송 문서, 트럭, 컨테이너, 취급단위 등이 연결되는 구조를 사용해 다대다 배차 관계를 파싱·검산한다. 한 트럭이 여러 공급 주문을 묶어 운반할 때 상태를 중복 합산하는 결함을 검사한다. 같은 CPN을 실행해 합성 사건 생성의 재현성도 확인할 수 있다. 원 자료의 활동은 해외 배송·터미널 프로세스이므로 차량별 물리 busy 상태, 정확한 도크 점유, 결품 정지 및 실제 증차 효과는 not found. 객체별 흐름 관계가 있어도 그 자체가 causal bottleneck 정답은 아니다. 출처: 위 Zenodo 및 OCEL 공식 설명.

객체 연결의 시험용 스키마는 다음처럼 제한한다(자체 제안). TAKT의 재고는 품목·공장별 수량이고 개별 로트 ID가 보존되지 않는다는 내부 브리프 조건을 유지한다. 운송 이벤트에는 request, tour, truck, plant, item 및 quantity를 연결하되 재고 투입 뒤의 가상 수량 배분을 실제 물리 lot identity라고 부르지 않는다.

### D08 — NIST SimPROCESD: 직렬 제조 구간의 독립 실행 기준

미국 NIST, Simulated-Production Resource for Operations & Conditions Evaluations to Support Decision-making. https://github.com/usnistgov/simprocesd ; https://usnistgov.github.io/simprocesd/ ; 공식 데이터/소프트웨어 레코드 https://data.nist.gov/od/id/mds2-2733

[확인] Python DES, 비동기 생산라인·유한 버퍼·열화·보전 기능, 예제 디렉터리. README는 Python ≥3.7을 요구하며 공공 영역(public domain)이라고 명시한다. NIST의 공식 재사용 안내 https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications 참조. 제3자 패키지의 라이선스는 별도 검사. 예제 개수·압축 크기 및 특정 출판 논문의 연도/venue: 이번 조회에서는 not found.

획득:

    pip install simprocesd
    # 예제 추가 의존성:
    pip install 'simprocesd[examples]'

[검증 가능] 직렬 생산/유한 버퍼의 blocking·starvation 로그와 장비 처리시간/보전 변경을 독립 DES로 계산한다. APM, Arrow 및 Turning Point의 직렬선 후보를 TAKT의 결과와 비교한다. [한계/알려진 사항] 프로젝트 README는 개발 초기 단계로 하위 호환성이 보장되지 않을 수 있다고 명시한다. 직접 알고리즘 구현 및 공유 트럭, 다품목 BOM, 자동차 법규·납기 장부를 기본 지원한다는 근거는 not found. 버전 고정 후 사용자 코드로 계측·운반 모형을 추가하되 별도 모델임을 명시한다.

### D09 — FactorySimPy: 여러 입력을 결합하는 공정과 운반 풀

공개 저자 프로젝트, MIT 라이선스(저작권자 Lekshmi P, Neha Karanjkar). https://github.com/FactorySimPy/FactorySimPy ; https://github.com/FactorySimPy/FactorySimPy/blob/main/docs/license.md ; https://factorysimpy.github.io/FactorySimPy/

[확인] SimPy 기반 제조 컴포넌트 라이브러리. Machine, Buffer, Splitter, Combiner, Fleet 등 그래프 구성 요소, 예제 및 테스트. README의 Fleet은 AGV/로봇 풀을 나타내며 capacity, delay, transit_delay가 노출되고 Combiner는 입력 품목별 필요량을 지정한다. 코드/문서 MIT. 독립 예제 수·실제 최대 처리규모·프로젝트에 대응하는 학술 논문/venue: not found. 설치는 다음과 같다.

    pip install factorysimpy
    # 필요 시 원천 코드
    git clone https://github.com/FactorySimPy/FactorySimPy.git

[한계] 문서는 이산 품목·고정 모델 구조에 초점을 두고 있다. 하나의 Fleet 인스턴스가 복수 엣지에 걸쳐 공유 가능한지, 개별 차량 위치 및 적격성을 기본 구현이 추적하는지, 드라이버 휴식 제약, APM 또는 경제 정답 제공 여부: not found. Fleet 클래스 이름만 보고 네트워크 전역 공용 차량을 지원한다고 판정하지 않는다.

[제안] Combiner 두 입력이 모두 도착해야 생산하도록 구성하고 공용 운반 자원을 별도 wrapper 또는 하나의 명시적 글로벌 자원으로 모델링한다. 독립 상태 기계에서 참조하는 공용 객체 ID를 확인하며, 링크별 Fleet 복제로 차량이 몰래 증가하지 않는 불변식 검사를 추가한다. 직렬 NIST 예제와 별개로 BOM AND 합류의 작은 손계산 fixture를 재현하는 도구로 쓰는 것이 우선이다.

### D10 — RinSim / RinLog: 운송 쪽의 독립 이산시간 환경

Rinde R.S. van Lon, Tom Holvoet (2012), RinSim: a simulator for collective adaptive systems in transportation and logistics, IEEE SASO 2012, 231–232. 공식 인용·라이선스 https://rinsim.rinde.nl/about/ ; 도구 https://rinsim.rinde.nl/ ; 소스 https://github.com/rinde/RinSim ; 정책 구현 https://github.com/rinde/RinLog ; Maven https://central.sonatype.com/artifact/com.github.rinde/rinsim-core

[확인] Apache-2.0 코드, Java 기반의 이산시간 운송 시뮬레이터. 시나리오를 시간순 사건으로 저장하고 정적/동적 pickup-and-delivery, AGV 경로, 실험 프레임워크와 통계를 지원한다. 공식 페이지는 재현을 위해 버전 명시와 Zenodo 보관본 이용을 권고한다. RinLog README의 3.2.2에는 cheapest insertion, Opt2, auction/blackboard 등의 정책 구현이 있다. 라이브러리 및 시나리오 총 개수, 해당 버전의 현재 Java 환경 호환 여부, 다운로드 압축 크기: not found.

[제안] 교대하는 요청과 고정 차량 수, 같은 경로·운행시간의 요청 기록을 넣고 가장 가까운 차량/고정 순서 등 공통 정책에서 상태 로그를 비교한다. 차량군의 포화, 요청별 대기 시간, 빈차 이동에 대한 독립 구현을 얻는다. 생산 공정/재고/AND BOM/경제 장부 및 실제 EU 법정 운전시간을 모두 기본 지원한다고 확인되지 않았으므로 별도 연결한다. 알려진 구체 병목법 정확도나 결함 목록: not found. 오래된 Java 의존성은 현재 빌드를 직접 검증할 때까지 통합 리스크로 취급한다.

## 6. 공개 대회 및 확률적 운송 벤치마크: 미래 정보와 분포 이동

### D11 — EURO Meets NeurIPS 2022 VRP Competition

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho, The EURO Meets NeurIPS 2022 Vehicle Routing Competition, NeurIPS 2022 Competitions Track, PMLR 220, 35–49 (행사는 2022년, PDF 권두 2023년, PMLR 서지 2022년). https://proceedings.mlr.press/v220/kool23a.html ; 원문 https://proceedings.mlr.press/v220/kool23a/kool23a.pdf ; 코드 https://github.com/ortec/euro-neurips-vrp-2022-quickstart

[확인] 원문 §2–3은 미국 식료품 배송 익명 데이터 기반 정적 VRPTW 공개 250개(고객 200–900), 시간대별 동적 주문의 샘플링 100건/epoch(불가능 시간창은 제거), 5–9개의 1시간 epoch, 본선의 숨겨진 인스턴스 100개를 설명한다. 비유클리드·비대칭 실제 도로 이동시간 행렬(초), 고객 수요와 서비스시간, 시간창이 있다. 원 문제는 차량 수 무제한, 납기 시간창은 hard constraint, 목적함수는 운전시간 합계이며 대기·서비스시간·차량 수를 목적에 직접 넣지 않는다.

[접근] 저장소의 instances/, environment.py, controller.py, baselines/, solver.py, results/를 사용한다. README는 코드 MIT, instances 데이터 CC BY-NC 4.0을 명시한다. 따라서 비상업 연구용 데이터 사용은 저작자 표시 등 조건 준수, 상업적 TAKT 배포/활용에는 권리자 별도 허가 필요. 원본 데이터의 자동 파생물 권리도 별도 확인. 본선 100개 원시 숨김 인스턴스 전체 다운로드 URL 및 정확한 archive 크기: not found. 공개 250개를 본선 정답 세트라고 부르지 않는다.

README의 컨트롤러 예:

    python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh

정적 모형은 --static을 추가한다. 실제 코드 설치·컴파일은 수행하지 않았다. 경쟁 규약에 따르면 solver가 환경 reset/step 결과로 받은 정보만 이용해야 한다. Greedy는 현재 요청 전부, Lazy는 이번에 반드시 처리해야 하는 요청, Random은 선택 가능 요청의 50%를 독립 확률로 선택하는 원 대회 baseline이다. 정적 HGS를 경로 계산에 사용한다. 대회에 제시된 supervised/DQN 초기 baseline은 greedy를 능가하지 못했다고 원문 §3.1이 설명한다. 출처: 위 논문 원문 및 저장소.

**가장 중요한 구조적 결함(우리 질문에 대한):** 무제한 차량 가정 때문에 이 데이터로 공유 차량군 포화 시점이나 증차 효과를 검증할 수 없다. 따라서 D11은 정보 누출 방지와 동일 시간예산의 프로토콜, must-go/보류 비교에만 쓴다. 유한 차량 수, 도크, 재고, AND BOM을 추가할 경우 대회와 다른 파생 연구이며 순위·점수의 직접 비교는 무효다.

관련 재현 연구: Léo Baty, Kai Jungel, Patrick S. Klein, Axel Parmentier, Maximilian Schiffer (2024), Combinatorial Optimization-Enriched Machine Learning to Solve the Dynamic Vehicle Routing Problem with Time Windows, Transportation Science 58(4), 708–725. https://doi.org/10.1287/trsc.2023.0107 . 동적 대회 1위 및 미지 인스턴스의 강건성 검증을 보고하지만 이를 생산라인 병목 검출 성능으로 해석하지 않는다. 저자 알고리즘의 별도 재현 패키지 직접 확인: not found.

### D12 — SVRPBench: 확률적 이동시간과 분포 이동

Ahmed Heakl, Yahia Salaheldin Shaaban, Martin Takáč, Salem Lahlou, Zangir Iklassov (2025), SVRPBench: A Realistic Benchmark for Stochastic Vehicle Routing Problem, NeurIPS 38, Datasets and Benchmarks Track. https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html ; https://arxiv.org/abs/2505.21887 ; 데이터 https://huggingface.co/datasets/MBZUAI/svrp-bench ; 코드 https://github.com/yehias21/svrpbench

[확인] 500개 이상의 인스턴스, 고객 10–1,000, 다중 거점·차량 및 용량, 시간대별 혼잡·확률적 지연·사고 모델. Hugging Face 실제 표시 test 560 rows, data/의 parquet 495 kB. 데이터 카드와 코드 README 모두 MIT 표기. 데이터 카드 메타데이터에는 10K<n<100K 범주도 나타나는데 실제 viewer 행 수와 불일치하므로 이번에는 실제 560행 표시를 기록하고 다운로드 후 검산해야 한다. 과거 GitHub URL vrp-benchmarks는 svrpbench로 리디렉트된다. 원 논문 abstract는 분포 이동에서 POMO/AM 같은 RL 방법이 20% 이상 저하되었다고 보고한다. 이는 해당 routing benchmark의 결과이고 병목 분류 정확도 감소율이 아니다.

획득 예:

    from datasets import load_dataset
    ds = load_dataset("MBZUAI/svrp-bench", split="test")
    row = ds[0]

파일 구조·샘플링 절차·평가 스위트를 함께 고정한다. 전체 560행의 제약별 분포, 난수 스트림의 타당성, 확률분포와 실제 운송 관측치의 적합도 및 코드 실행 성공: not found. 원 자료는 확률적 라우팅 시험 데이터로, 유럽 운송법 준수 실제 트럭 운행 기록이나 생산물류 개입 실측은 아니다. 외부 교통 예시를 TAKT의 시드별 외생 사건으로 변환할 수는 있지만 원본 분포를 임의로 실제 산업 통계라고 주장하면 안 된다.

## 7. 방법별 수식과 재사용 증거의 연결 (b)

기존 webgpt.md에서 다룬 표준 논문을 다시 장황하게 요약하지 않고, 입력 스키마와 계산 가능 여부를 기준으로 구분한다. 본 절은 이미 확립된 정의의 최소 구현 계약이며 공유 트럭군에 대한 확장식은 별도 제안이다.

### 7.1 활동기간법(APM)

Roser, Nakano, Tanaka (2002), Shifting bottleneck detection, Winter Simulation Conference, 1079–1086. https://doi.org/10.1109/WSC.2002.1166360 ; 저자 원문 https://www.allaboutlean.com/wp-content/uploads/2015/02/2002_WSC-Shifting-Bottleneck-Detection-Preprint.pdf

자원 $i$가 다른 자원을 기다리지 않는 활동 상태이면 $a_i(k)=1$, 아니면 0. 연속 구간 $[s,e)$의 길이 $L=e-s$ [틱]. 완결 구간의 평균 $\overline L_i=\sum_\ell L_{i\ell}/m_i$는 구간 수 $m_i$를 분모로 사용한다. 실시간 현재 나이 $R_i(k)=a_i(k)(R_i(k-1)+1)$, 대표 후보 $\arg\max_iR_i(k)$ (활동 후보 없음은 미확정). 사후 APM은 시점에 속한 전체 연속 구간과 이동 구간의 중첩을 사용한다. 온라인 현재 나이는 완결 구간 길이를 모르는 근사다.

D06 상태 로그에서 매핑이 확인된 상태의 단위검증, D08 직렬 DES, D04 및 D09에서 자체 생성한 운반 로그를 사용한다. 병목 정답이 없는 D06에서 정답률을 계산하지 않는다. APM의 상태 분류를 원문에 맞추되 트럭 자체의 점검·휴식과 다른 자원 대기를 분리하고 어떤 상태를 active에 포함했는지 실험 설정에 기록한다.

**공유 차량군용 독립 확장 [제안]:** 시점 $k$에 대기 요청 $r$을 즉시 합법적으로 실행할 수 있는 유휴 차량 집합 $E_r(k)$, 준비된 요청 집합 $Q(k)$라 둔다.

$$
P_{\rm blocked}^{\rm fleet}(W)
=\frac{\sum_{k\in W}\sum_{r\in Q(k)}
\mathbf1[|E_r(k)|=0]}{\sum_{k\in W}|Q(k)|}.
$$

단위 없음, 분모는 요청-틱, 요청 없는 창은 NA. 이 값은 요청이 기다리는 이유가 적격 차량 부족인지 단순 도크/공급 부족인지 분리한 상태에서만 해석한다. $E_r$의 부재는 위치·적재·시간창·운전시간 등의 여러 제약이 결합한 결과일 수 있으며 곧 증차 효과라는 뜻은 아니다.

또한 복수 요청에 같은 한 대를 동시에 적격으로 셀 수 있어 단순 합은 경쟁을 숨길 수 있다. 요청–유휴 차량 이분 그래프 $G(k)$의 최대 매칭 크기 $M(k)$에 대해

$$
D_{\rm match}(k)=|Q(k)|-M(k)
$$

를 별도 후보 점수로 사용한다. 단일 차량이 한 즉시 요청만 맡고 요청이 한 차량을 요구한다는 단순 시험 가정이다. 묶음 투어, 적재 결합, 향후 도착은 이 매칭의 범위 밖이다. 투어 기반 확장에서는 실제 실행 가능한 묶음으로 변수 집합을 바꾼다. 이 두 식은 원 APM의 정립된 변형이 아니라 검증 대상인 자체 제안이다.

### 7.2 Arrow 및 Turning Point

Kuo, Lim, Meerkov (1996), Mathematical Problems in Engineering 2(3), 233–276, https://doi.org/10.1155/S1024123X96000348 ; Li, Chang, Ni (2009), International Journal of Production Research 47(18), 5019–5036, https://doi.org/10.1080/00207540701881860 ; Chang, Biller, Xiao, Liu (2010), Journal of Manufacturing Science and Engineering 132(5), https://doi.org/10.1115/1.4002562

직렬 인접 자원 $i,i+1$의 시간비율 $TB_i=\sum_k \mathbf1[\mathrm{blocked}]/|W|$, $TS_i=\sum_k\mathbf1[\mathrm{starved}]/|W|$를 공통 창 $W$에서 정의한다. Arrow 방향은 $TB_i-TS_{i+1}$의 부호, 양수는 하류, 음수는 상류, 0은 미확정. Turning Point는 직렬 구간에서 $z_i=TB_i-TS_i$, $v_i=TB_i+TS_i$를 사용한다. 내부 후보 $b$는 상류의 $z_i>0$, 하류의 $z_i<0$, $v_b<v_{b-1},v_b<v_{b+1}$인 조건을 대표 단일 직렬 시험으로 검사한다. 경계·복수 전환점의 정확한 구현 계약은 기존 일반 보고서와 위 문헌에 따른다.

D08 또는 D09의 명시적인 유한 버퍼 직렬선에서 계산한다. D06이 두 상태를 명확히 제공하지 않으면 계산 불가(NA). IRP·VRPTW의 경로 파일에서는 이 상태가 없으므로 화살표를 추정하지 않는다. 공유 차량군이 있는 그래프에서 같은 식의 전역 확장은 표준 직렬선 방법으로 검증된 것이 아니다. D04의 분기/합류 구조에 적용할 경우 실제 간선 및 대기원인을 기록하는 별도 확장 방법으로 이름을 붙이고 결과를 비교한다.

### 7.3 민감도 및 쌍대가격

Kuo 외 (1996)의 생산율 민감도 정의를 참고하되, 이산 차량은 한 대씩 변경한다. 경제 정답은 TAKT에서 직접 생성한다.

$$
G_a(t,h)=E[J^0_{[t,t+h)}-J^a_{[t,t+h)}\mid\mathcal F_t],\quad
\Delta Y_a=E[Y^a-Y^0\mid\mathcal F_t].
$$

$J$는 동일 장부 범위의 비용, $Y$는 기간 내 동일 품종 가중 생산량, $h$는 미래 평가 틱 수. $a$는 합법적인 차량+1, 도크 슬롯+1, 생산능력 변경 등으로 정의한다. $G_a$와 $\Delta Y_a$는 다른 목표이며 부호와 순위가 다를 수 있다. 비용 비교는 개입 비용 포함 또는 동일 예산으로 통일한다.

D03 원 IRP와 D02 흐름 완화에서 용량 제약 RHS 변화 및 실제 정수해 변화의 방향을 비교한다. 최소화 LP의 $Ax\le b$ 제약에 대해

$$
v_{\rm LP}(b)=\min\{c^\top x:Ax\le b,\ x\ge 0\},\qquad
\lambda_r=-\frac{\partial v_{\rm LP}}{\partial b_r}
$$

로 개선 방향의 쌍대가격을 정의한다(미분 존재 및 국소 안정 범위에서). 단위는 비용/용량 단위. 정수 차량에서의 증분

$$
\lambda_r^{\rm int}(\delta)=
\frac{v_{\rm int}(b)-v_{\rm int}(b+\delta e_r)}{\delta}
$$

는 별개다. $e_r$은 제약 $r$ 방향 단위벡터, $\delta$는 추가 차량·용량. 실제 배차 제약과 목적함수가 같은 경우만 비교하며 다른 정책의 DES 결과를 최적값이라고 부르지 않는다. LP solver의 RHS marginals 예시는 https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html (기존 조사와 연결용). Renault 코드의 lower_bound는 흐름 완화 하한을 제공하지만 모든 특정 차량 수 제약의 쌍대가격을 공개 API로 바로 읽을 수 있다고 확인되지 않았다. 해당 출력 필드 및 완화-정수 간 정확한 가격 오차: not found.

### 7.4 데이터별 적용 가능 여부

| 자료 | APM | Arrow/TP | 용량 민감도·dual | 주의 |
|---|---|---|---|---|
| D06 실험실 로그 | 상태 매핑 후 가능 | 차단/기아 확인 시만 | 불가: 개입 없음 | 알고리즘 파서 검증 |
| D08 직렬 DES | 계측 후 가능 | 직렬 조건에 적합 | 자체 변경 가능 | 상태/경계 동일화 |
| D09 AND/운반 DES | 계측 후 가능 | 직렬 소구간만 | 자체 변경 가능 | 전역 공유 여부를 코드로 검증 |
| D04 AMHS | 재실행·로그 확보 시 | 직렬 소구간만 | 차량·포트 변경 실험 | 500대 정답 아님 |
| D01/D02 Renault | 원 입력만으로 불가 | 불가 | 동일 IRP 계약에서 조건부 | 산업 역물류 |
| D03 DIMACS | 원 입력만으로 불가 | 불가 | 동일 IRP 계약에서 조건부 | 불가능 인스턴스 별도 |
| D05 FJCS | 재실행·계측 필요 | 직렬 소구간만 | 생산 변경 가능; 차량 제약 추가 필요 | 이동시간과 차량군을 구별 |
| D07 OCEL | 상태 수명주기 확인 시 | 직접 계산 불가 | CPN 변형 후 자체 검증 | 객체 연계 파서 |
| D10 RinSim | 차량 상태 추가 계측 | 생산 연결 추가 필요 | 차량 개입 가능 | 물류 측 검증 |
| D11 ORTEC | 원시 데이터만으로 불가 | 불가 | 유한 차량 제약 추가 후만 | 차량 수 무제한 |
| D12 SVRPBench | 재실행 후만 | 불가 | 동일 확률 시나리오에서 차량 변화 | 분포 이동 시험 |

각 행은 자료의 공개 계약(§3–6의 원천 URL)에 기반한 우리 검증 가능성 판정이지 원 저자가 다섯 방법의 정확도를 검증했다는 뜻은 아니다.

## 8. 수치 근거와 전이 한계 (c)

| 확인된 수치 | 조건·분모 | 전이할 수 있는 것 | 전이 불가 |
|---|---|---|---|
| Renault 71개, 평균 600 고객·30 품목·약 15–16 거점·21일 | 역물류 논문/재현 코드의 실험 규모 | 다품목·다기간·다거점 입력 스트레스 | TAKT의 차량 대수, 정지비, 실제 병목 정확도 |
| DIMACS 1,040개, 불가능 2개 | 소형 800, 대형 240; 일정 공급·수요 | 검산기의 음성 대조 및 규모 | 시간대별 비정상 수요 |
| SMAT2022 500 OHT; 1,068 설비 | 반도체 AMHS 시뮬레이션, 최적 크기 아님 | 운반 자원 독립 상태 모델 | 도로 트럭 수 |
| SMAT2022 평균 71.31초, Table 4 선택 행 대기 6.90–22.75초 | 논문 레이아웃 및 OHT 정책의 선택 행 | 원 이동/차단 대기 분리, 시간 해상도 검토 | 자동차 운송시간 범위 |
| SMAT2022 T2T 60% vs 비교 모델 100% | 전체 이동 중 직접 설비간 이동 비율 | 경유·버퍼의 별도 사건 기록 | 자동차 빈차 복귀 비율 |
| FJCS 43개, 소형 12·중형 9·대형 22 | 다목적 셀 스케줄링 입력 | 납기·연결 어댑터 | 차량 포화율 |
| ORTEC 250 공개 / 100 숨김, 200–900 고객 | 익명 식료품 배송, 1시간 epoch, 무제한 차량 | 정보 경계 및 홀드아웃 절차 | 유한 차량군 병목 |
| SVRPBench 560행, 10–1,000 고객 | 확률적 라우팅 데이터셋 | 교통 변동 홀드아웃 | 실제 자동차 생산 지연 통계 |

근거: Renault https://doi.org/10.1287/trsc.2022.0342 및 https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; DIMACS https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; SMAT https://informs-sim.org/wsc22papers/339.pdf ; FJCS https://pmc.ncbi.nlm.nih.gov/articles/PMC10751839/ ; ORTEC https://proceedings.mlr.press/v220/kool23a/kool23a.pdf ; SVRPBench https://huggingface.co/datasets/MBZUAI/svrp-bench

공유 트럭군을 대상으로 한 APM·Arrow·Turning Point·민감도·dual의 동일 정답 기준 정확도, 이동 지연, 최적 창 길이, 포화율 경계, 차량-틱당 보편 경제 효과, 30초 시간 양자화의 일반적인 허용 오차: **not found**. 아래 시험에서 선택하는 값은 모두 연구 설계이고 출판된 기준값이 아니다.

## 9. 우리 시뮬레이션용 재현 실험 및 반증 조건 (e)

기존 보고서의 Leipzig 개발/Mikawa 홀드아웃, 동일 시드 개입 계획을 그대로 참조하되 이번 관점의 추가 사항은 *외부 데이터의 독립적인 단계별 검산, 입력/실행/정답 분리 및 권리 원장*이다. 다음은 실행된 결과가 아닌 사전등록 제안.

### 9.1 단계 0 — 출처와 재현 자료 고정

원본 데이터를 저장소에 복사하기 전에 rights manifest 작성. 데이터 자체가 별도 권리인 경우, 우리 저장소에는 획득 스크립트·해시·정제 규칙만 우선 기록한다. CC BY는 저작자 표시와 변경 고지 등 적용 조건에 따라 이용; CC BY-NC는 상업적 이용 금지. 출처: https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc/4.0/ ; MIT/Apache 코드는 해당 프로젝트 LICENSE 적용.

| manifest 키 | 내용 |
|---|---|
| artifact_id, source_url | D01–D13, 원천 URL |
| authors, publication, version | 논문·데이터·코드를 별도 기록 |
| retrieved_at, archive_name, byte_size | 실제 다운로드 시점 및 실제 바이트 |
| upstream_checksum, sha256 | 제공 MD5 등과 자체 SHA-256, 원본/변환본 분리 |
| license_id, license_url, rights_status | 데이터/코드/해답/의존성 별도; 미확인 HOLD |
| schema_version, time_unit, quantity_unit | 필드·시간·수량 단위 |
| adapter_commit, simulator_commit | 어댑터와 독립/TAKT 엔진의 정확한 버전 |
| seeds, exogenous_events_hash | 난수스트림·외생 사건표 |
| expected_outputs, checker_version | 외부 해답/불가능 라벨/자체 개입 라벨 분리 |

원본 hash 확인, 단위 변환의 반올림·동시 이벤트 순서·시간 경계의 표준화 후만 실험한다. 파일을 아직 다운로드하지 않았으므로 실제 SHA-256과 실행 커밋은 not found. above MD5는 레코드 기재값이다.

### 9.2 단계 1 — 외부 자료의 원래 계약 그대로 검산

| ID | 기준 실행 | 잠금 검사 | 실패 조건 |
|---|---|---|---|
| D06 | 원 상태 로그 파싱 | 두 번째 파일을 별도 테스트 | 음수 구간, 동일 자원 중복 시간, 활동시간 합이 관측 길이 초과 |
| D03 | official checker에 원 입력/해답 전달 | 사전 선택한 정상 인스턴스 및 알려진 불가능 2개 | 불가능 팔을 feasible로 인정, 재고 상·하한/거리 비용 재계산 불일치 |
| D02 | 저자 단축 예제 후 동일 버전의 공개 해답 비교 | 별도 71개 중 잠근 subset | 공개 해답의 타당성 불일치, 동일 모델인데 검증 가능한 목적값/하한 오류 |
| D05 | 1–12번에 대한 parser·목적 검산 | 43번 산업 파생 케이스 | 재계산 makespan/지각 또는 선후 제약 불일치 |
| D08 | 직렬 고정 seed 예제 | 미사용 처리시간·버퍼 조합 | 직렬 생산량/상태 정의 불일치 |
| D04 | 원 XLSX의 필드 및 차량-포트 연결 검산 | 미사용 모델 하나 | 없는 차량/포트 참조, 차량 수 보존 실패 |
| D11 | greedy/lazy 컨트롤러 실행 | 공개 자료 중 잠근 ID 및 새 seed | 미래 주문 접근, 동일 관측/행동 계약 위반 |
| D12 | 제공 평가 코드의 파일 로딩 및 고정 seed | 다른 거점/용량 및 수요 범주 | 동일 seed 재현 실패, 학습/시험 인스턴스 중복 |

위 subset의 정확한 파일 ID는 다운로드·권리 확인 후 동결해야 하며 지금의 파일 내부 목록을 확인하지 않았으므로 not found. 이미 공개된 43번 FJCS 및 2개 DIMACS 불가능 ID는 명시했다. 동일 외부 solver 비용을 요구하는 것은 목적과 제약이 정말 동일한 경우뿐이다. 전역 최적성 증명이 없는 휴리스틱 해답에는 무조건 동일 목적값 요구를 하지 않고 타당성, 비용 계산, 하한 위반 여부 및 결과 분포를 비교한다.

### 9.3 단계 2 — 손계산 가능한 공유 차량 반례

아래 30초 틱 fixture는 저자들의 데이터 값을 복제하지 않고, D04의 개별 차량·포트, D09의 AND 결합, D03의 수량 보존 및 D10의 차량 자원 개념을 결합한 **자체 가정**이다. 실제 공장 값이 아니다. 원천: https://informs-sim.org/wsc22papers/339.pdf ; https://github.com/FactorySimPy/FactorySimPy ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://rinsim.rinde.nl/

S-A: 한 조립선은 A와 B를 각각 1개 소비하여 즉시 완성(시험용 0틱 가공, 이벤트 순서 명시), 초기 재고 0. 매 12틱마다 A/B 운송 요청이 각각 1개(총 2개), 같은 운반 풀의 각 차량은 운행 포함 12틱 동안 한 요청만 처리. 공급과 도크는 충분. 차량 1대의 이론 상한은 12틱당 한 요청(조립 2개 부품 필요), 2대는 12틱당 두 요청. A/B의 균형 배차를 가정한 경우에만 장기 상한의 조립 수량 해석이 성립하고 초기·종료 경계는 실제 이벤트로 검산한다. 1대와 2대의 차이 방향을 확인하는 작은 정답판이다.

S-B: 위와 같은 수요이나 차량 2대가 항상 적격인 경우와 특정 요청에 한 대만 적격인 경우를 구분. 동시에 대기하는 두 요청이 동일한 한 대만 사용할 수 있으면 $|E_r|=1$이어도 $D_{\rm match}=1$이 된다. 매칭 기준과 단순 idle 수 기준의 차이를 직접 검증한다.

S-C: 2대에서 3대로 증차하는 팔과, 도크 1슬롯(요청당 점유 12틱)에서 2슬롯으로 변경하는 팔. 도크 처리량 상한이 차량보다 낮고 대기 수요가 지속되는 조건을 만든다. 해당 조건에서 증차 효과가 0인데 도크 개선이 양의 효과이면 후보의 자원 귀속을 검증한다. 실제 해는 초기·대기·회차·AND 조건에 의존하므로 독립 DES로 검산한다.

S-D: S-A의 차량 부족에서 S-C의 도크 부족으로 변경하는 시점을 사전등록. 이전 투어 예약은 유지하고 새 요청은 새 제약에 따라 처리. 생산 완충의 시차를 구분한다. 전환 시점은 입력 제약이 바뀐 틱이며, 정답 병목이 바뀌는 시점과 같다고 강제하지 않는다. 후자는 개입 효과로 판단한다.

S-E: 공장 수요 0, 또는 도크/품목 결품으로 모든 차가 대기 중이지만 트럭 증차 효과 0인 판. 활동기간이 길거나 idle 비율이 낮다는 것만으로 병목을 만들지 않는 음성 대조.

S-F: 종료 직전 작지의 미완료/완료 반례. 납기 0, 종료 10틱, 수량 1, 단가 1이라는 시험용 가정 아래 기준 팔이 미완료라면 기존 지각 0, 경과 지각 10이다. 개선 팔에서 9틱에 완료하면 기존 지각 9, 경과 지각 9다. 다른 비용이 같다는 통제 조건 아래 기존 장부로는 +9 비용, 경과 장부로는 −1 비용. 기존 장부를 잘못 계산하는 것이 아니라 목적함수에 종료 경과분 누락이 있음을 확인한다.

### 9.4 단계 3 — 외부 규모 테스트와 내부 판 홀드아웃

독립 단위시험 이후에만 규모를 늘린다. Renault의 원 21일과 DIMACS 기간 단위는 처음부터 8.6일로 변환하지 않는다. SMAT2022도 초 단위 원 모형에서 먼저 실행한 뒤 30초 샘플링 손실을 검증한다. 자료의 원래 조건에서의 검산과 TAKT 파생판의 비교를 완전히 분리한다.

- 개발판: EU-LEIPZIG, 차량 수/도크 수/적격성/수요 파형 스트레스, 고정 기존 배차 정책. 초기 시드 1001–1030은 기존 조사에 제안된 값.
- 홀드아웃: Mikawa 및 시드 2001–2030은 기존 일반 보고서의 제안대로 잠근다. 개발에 사용하지 않으며, 외부 구조 홀드아웃으로 D05 #43 및 D04의 미사용 모델을 추가한다. D12에서 다른 거점·용량 범주와 독립 외생 시드를 별도로 잠근다.
- 추가 전이: Škoda, Asan, Spartanburg. 이 명칭은 실제 공장의 실측을 의미하지 않는다.
- 30쌍은 계획용 초기 수량이지 검정력 증명이 아니다. 비용·정시율 판정 계약의 목표 효과와 분산으로 표본 수를 결정한다. 시드와 창의 선정은 기존 보고서의 설계를 따르며 구체적 판정 마진은 내부 계약 확인 전 not found.

기준 팔은 현재 정책, 최대 이용률, 대기 요청-틱/작업량, 원 온라인 APM, 사후 APM(진단 전용), 직렬 Arrow/TP, 적격 매칭 보정 후보, LP 후보. 검증 정답은 같은 저장 상태를 기준/대안으로 분기하여 얻는다. 한 창에서 서로 다른 자원 단위를 직접 비교하지 말고 동일 예산 또는 별도 물리적 한계효과로 정렬한다. 외부 데이터를 변환하면서 추가된 수요·정지비·차량 제약은 입력 원천이 아니라 자체 파생 가정으로 명시한다.

### 9.5 분기·평가·반증

공통난수의 이론적 근거: Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 . 단순 같은 seed라도 정책별 난수 소비 순서가 달라질 수 있으므로 자원/외생 사건 ID별 스트림 또는 미리 생성된 공통 외생 사건표를 사용한다. 탐지기는 미래 이벤트에 접근하지 못한다. D11의 controller/solver 분리와 같은 원칙이다. 출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart

각 시점 $t$에 같은 예산의 실행 가능한 팔 집합 $\mathcal A_t$, 비용 절감 $G_a$, 최대 효과 $G^\star=\max_{a\in\mathcal A_t}G_a$를 구한다. $\epsilon$은 사전등록 무차별 한계(비용 단위). 정답 집합

$$
\mathcal B^\star_t=\{a:G^\star-G_a\le\epsilon,\ G_a>\epsilon,\
a\text{가 운영 판정 계약을 충족}\}
$$

을 사용한다. 모든 효과가 의미 있게 0이면 no actionable bottleneck, 표본·근거 부족은 unknown으로 따로 기록한다. 이는 시도한 개입 내의 정답이지 전역 최적성의 인증은 아니다. 경제/생산 병목은 별도 라벨로 보관한다.

$$
\mathrm{Top1}=\frac{\sum_{t\in\mathcal T_{\rm scorable}}\mathbf1(\hat a_t\in\mathcal B^\star_t)}
{|\mathcal T_{\rm scorable}|},\quad
\mathrm{Regret}_t=G^\star-G_{\hat a_t}.
$$

Top1의 분모는 사전에 정의한 평가 가능 시점 수, coverage는 전체 평가 가능 시점 중 응답한 비율로 별도 기록한다. 다중 후보는 precision/recall과 함께 후보 수를 보고한다. 이동 지연은 분기 정답의 전환 이후 처음 일치한 틱까지의 차이. 미탐은 검열/별도 실패로 처리. 각 시드의 여러 시점을 독립 시드로 부풀리지 않는다.

시드별 집계 비용 차이 $D_s=J_s^0-J_s^a$에 대한 짝 신뢰구간(독립 시드, 통상 t 근사):

$$
\bar D=\frac1N\sum_sD_s,\quad
s_D^2=\frac1{N-1}\sum_s(D_s-\bar D)^2,\quad
CI_{95}=\bar D\pm t_{0.975,N-1}\frac{s_D}{\sqrt N}.
$$

비용 외에 OTIF, 미완료, 운영 법규 위반, 후보 latency 및 실행 예산을 함께 비교한다. $\epsilon$, 허용 비용 차이 및 정시율 비열등 마진은 내부 계약에서 먼저 정한다. 공개 벤치마크의 성공 수치를 대신 사용할 수 없다.

| 판정 상황 | 무효화/보류할 결론 |
|---|---|
| D03의 알려진 불가능 2개를 feasible로 통과 | 재고/차량 제약 또는 checker 실패; 후속 최적화·dual 결과 보류 |
| D06에 상태 사유가 없는데 Arrow/TP 라벨을 출력 | 상태 의미 위조; 해당 결과 무효 |
| D11 동일 관측을 주어도 미래 난수만 바꾸면 탐지 결과 변경 | 정보 누출; 온라인 정확도 무효 |
| S-A/S-B에서 차량 팔이 개선 우위인데 풀 탐지기가 지속 배제 | 개별→공유 차량군 모델의 실패 |
| S-C에서 도크만 개선 효과가 있는데 차량만 지목 | 대기원인 귀속 오류 |
| S-E에서 모든 실행가능 팔 효과 0인데 지속 강한 병목 출력 | 음성 대조/보류 정책 실패 |
| S-F에서 장부 차이를 무시하고 성능 개선 판정 | 종료 지각 편향; 경제 판정 무효 |
| 작은 DIMACS LP의 높은 가격이 같은 계약의 정수 개선에서 반복 역순 | LP 가격의 단독 후보 순위 사용 보류 |
| Mikawa와 외부 홀드아웃에서 보정 APM regret이 이용률/대기 기준보다 낮지 않음 | 채택 근거 부족; 열등 방향 신뢰구간이면 반증, 불확실하면 미확정 |
| 원 데이터 해답 재현만 성공, 파생 TAKT에서 결과 불일치 | 외부 계약의 정확도만 인정; 생산물류 적용 성공으로 승격 금지 |

## 10. 실행·재배포 우선순위 및 조사 한계

P0부터 시작한다. CC BY 4.0인 D06, MIT D09, 공공 영역 D08로 상태·직렬·AND 시험을 먼저 수행할 수 있다. D03과 D04의 권리 미확인 자료는 원본 반입/배포 전에 별도 확인이 필요하고, D01/D02는 산업 규모와 목적함수 검산에 가장 유용하되 데이터 권리와 코드 권리를 분리해야 한다. D11 컨트롤러 코드는 MIT이나 데이터는 CC BY-NC이므로 상업용 판에 직접 넣지 않는다. D12 MIT 데이터/코드는 외부 변동에 대한 재현 시험 후보로 사용한다. D13의 획득 경로와 권리가 해결되지 않으면 P2 보류.

독립 검증 패키지의 산출물(자체 제안)은 원천 manifest, 변환기, 원 계약 검사 결과, 30초 fixture, 원시 자원·요청·재고 이벤트, 온라인 예측 및 사후 후보, 분기 해시, 비교 팔 장부, 홀드아웃 결과와 음성 대조 실패 기록이다. 이번 조사에서 해당 파일들을 생성하거나 프로젝트 코드에 통합하지는 않았다. 요청한 보고서 파일 하나만 작성 대상으로 삼았다.

자료별 알려진 오류는 명시된 사례만 기재했다(D03의 불가능 입력·용량 반올림/BKS 누락, SMAT README sheet 수 표현, FJCS 압축 형식 표현 차이, SVRPBench 카드 메타데이터와 viewer 행수 차이, SimPROCESD의 초기 개발/호환성 경고). 모든 코드의 미해결 issue와 실제 수치 결함을 독립 감사한 것은 아니다. 그 밖의 확인되지 않은 결함은 not found이며 무결함을 의미하지 않는다. Renault 데이터·해답 및 OCEL v2의 권리 표시는 현재 조회에서 완전히 확인하지 못했다. 일부 출판사/대학 저장소/메타데이터 API 접근 실패, Zenodo 429가 있었다. SMAT2022 및 EURO 대회 원문의 해당 페이지는 PDF 이미지까지 확인했다. 그 외 근거는 저자·출판사·공식 저장소의 텍스트/메타데이터 기반이며 코드나 대용량 아카이브 전체를 실행·다운로드하지 않았다.

## 11. 이 관점이 우리 사례에 바꾸는 것 → 근거

| 우리 사례의 변경 권고 | 직접 뒷받침하는 출처 URL |
|---|---|
| Renault 입력·해답·MIT 재현 코드로 다품목 운송/재고 장부를 독립 검산하되 역물류 정답과 생산 병목을 분리 | https://doi.org/10.1287/trsc.2022.0342 ; https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl |
| DIMACS의 명시된 불가능 입력, 반올림 차이, checker로 용량·dual·정수 개입 검산 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| 차량 수가 아니라 운반망·포트·대기 상태를 모델에 노출하고 30초 집계 손실 비교 | https://informs-sim.org/wsc22papers/339.pdf ; https://github.com/kwoo-lee/SMAT2022 |
| CC BY 상태 로그와 NIST 직렬 DES를 이용해 APM/Arrow/TP의 입력 및 구현을 먼저 검증 | https://zenodo.org/records/5078737 ; https://github.com/usnistgov/simprocesd |
| AND 조립 및 전역 공용 차량 자원 반례를 독립 모델에서 만들기 | https://github.com/FactorySimPy/FactorySimPy ; https://rinsim.rinde.nl/ ; https://data.mendeley.com/datasets/rtzby7pv7m/1 |
| 여러 요청/트럭/투어의 관계를 객체 단위로 보존하고 수량 배분을 실물 로트와 구별 | https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://www.ocel-standard.org/ |
| 관측/평가를 분리한 컨트롤러, 동일 시드의 확률적 도로 조건 및 홀드아웃 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.mlr.press/v220/kool23a.html ; https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://doi.org/10.1287/mnsc.38.6.884 |
| 최종 경제 병목 정답은 공개 경로 해답이 아니라 TAKT의 합법적 개입 분기에서 생성 | https://doi.org/10.1155/S1024123X96000348 ; https://doi.org/10.1109/WSC.2002.1166360 ; 경제 장부와 매칭 보정은 자체 검증 설계, 직접 대응하는 외부 정답은 not found |
