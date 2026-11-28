---
id: Q118-webgpt-data
question_id: Q118
domain: logistics
source: webgpt-data
title: 도크와 트럭 중 무엇이 병목인지 가리는 법과 도크 예약
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q118 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q118 심화 조사 — 도크·하역 슬롯과 트럭 병목을 검증할 수 있는 재사용 가능 증거

조사일: 2026-11-29 (한국 시간). 기존 종합 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q118/webgpt.md (읽은 blob SHA: 4030c3bae19c4f92633ef9065d4b507694281bf3)을 GitHub 플러그인으로 먼저 읽었다. 그 보고서가 다룬 병목 이론, 일반적인 예약 효과, 자동차 사례 및 기존의 Emde/ITWS/Ojha 공개 인스턴스와 OR-Tools 소개를 다시 서술하지 않는다. 이번 보고서는 **실제로 받을 수 있는 데이터·소스·실행 결과·정답 검사기 및 그 검증 한계**를 중심으로 한다. 일반 웹 검색과 공개 원문/저자 저장소 확인만 사용했으며 Deep Research는 사용하지 않았다.

표기: **[확인]** 저장소/논문에서 확인된 사실, **[정의]** 수학적 정의 또는 가정을 명시한 계산식, **[연구 결과]** 특정 데이터에서의 연구 결과(외삽 금지), **[제안]** 이 프로젝트를 위한 실험 설계, **[not found]** 이번 검색에서 확인하지 못한 사항. 라이선스가 없는 공개 열람 자료를 오픈소스로 부르지 않는다. 데이터·논문·코드·솔버 각각의 이용 조건을 따로 관리한다.

## 0. 핵심 결론: 공개 자료로 검증 가능한 네 층

| 층 | 새로 찾은 대표 증거 | 직접 검증 가능 | 직접 검증 불가능 |
|---|---|---|---|
| V1: 스케줄의 정합성/해 품질 | Yang 등 SimHGS 및 LA-HM의 논문 연계 저장소 | 배정, 작업 순서, 실행 가능한 해, 목적함수, 반복 실험 | 실제 공장별 효과, 차량 수의 인과 효과 |
| V2: 하역 부하/변동/예약의 스트레스 | Torbali–Alpan 도크 부하 입력, TU Delft TAS 코드, KU Leuven tank terminal | 도착 군집화, 문/작업자/야드 제약, 예약 정책 비교 | 특정 자동차 공장의 처리시간과 주문 지각 분포 |
| V3: 공급망과 실제 운송 데이터 | Renault ROADEF/EURO, DTU VRPCD, 독일 DT-CARGO, Seattle 실측 | 적재·경로·차량 운행 시간과 체류 관측의 일부 | 도크 문별 실제 점유·하역 시작/종료·작지 연결 |
| V4: 우리 판의 병목 및 경제성 | 외부 정답으로 검사한 구현 + 내부 이벤트 로그 + 봉인된 개입 실험 | D/U/F 제약의 상대 민감도 및 생산 서비스 개선 | 실제 공장 현장 효과(외부 검증 자료 없이는 확정 불가) |

각 층의 자료 출처: https://github.com/INFORMSJoC/2025.1515 ; https://github.com/INFORMSJoC/2025.1233 ; https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; https://research.tudelft.nl/en/datasets/truck-appointment-systems-auction-based/ ; https://benchmark.gent.cs.kuleuven.be/sttt/ ; https://roadef.org/challenge/2022/en/instances.php ; https://orbit.dtu.dk/en/datasets/vehicle-routing-with-cross-docking/ ; https://zenodo.org/records/7599687 ; https://doi.org/10.7910/DVN/UHYGAW . V4는 프로젝트 제안이다.

권고 우선순위: 먼저 SimHGS 및 Torbali 자료로 독립 도크 모형의 정합성과 불확실성 평가를 검사하고, Renault의 checker로 적재 가능성과 차량 수 절감 주장의 전제를 검사한다. 실제 독일 트럭 자료는 주행/비주행 구간 보정에만 쓰며, 도크 처리 시간의 직접 측정치로 사용하지 않는다. 예약 연구 코드를 그대로 차량 배차기로 넣지 말고 별도 정책 비교기로 사용한다.

**가장 중요한 부정적 결과:** BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa Toyota, Hyundai Asan, BMW Spartanburg 각각에 대해 차량 ID, 입차, 배정 문, 하역 시작/종료, 작업자·지게차 가용, 출차, 부품별 생산 사용 가능 시각 및 주문 마감이 모두 조인된 공개 행 단위 실측 로그와 재사용 라이선스는 **not found**. 공개 자료만으로 실제 대상 공장의 병목이 트럭인지 도크인지 판정할 수 없다. 외부 데이터는 구현 검증 및 부분적 외부 타당화의 재료이지 전체 네트워크의 정답지가 아니다.

## 1. (a) 데이터가 식별해야 하는 의사결정

기존 Q118의 운영적 정의는 유지한다. 데이터의 관점에서는 다음 세 문제를 분리하는 것이 핵심이다.

| 대상 | 최소 입력 | 시점 t에 제공해야 하는 정보 | 정답 검증에 필요한 출력 |
|---|---|---|---|
| 도크 배정 | 방문, 문, 호환 집합, 방문별 작업시간 | 도착한 차량과 그때 알려진 ETA, 점유 및 팀 상태 | 문 ID, 시작/종료, 미처리 |
| 예약(TAS) | 방문 요청, 슬롯, 가용량, 예측 서비스시간 | 예약 당시 정보, 현재까지의 지연/ETA 갱신 | 예약 시각, 실제 도착, 입구 대기, 전체 지연 |
| 트럭 제약 | 화물 준비, 출발/도착지, 차량/운전자, 투어·휴식 | 현재 위치·자격·적재 가능성, 알려진 주문 | 출발·도착·복귀, 차량별 상태시간, 미배차 |

이 구별을 뒷받침하는 데이터 스키마: SimHGS의 명목 도착·작업시간·문 거리·물동량 https://github.com/INFORMSJoC/2025.1515/blob/main/instances/README.md ; 예약 최적화의 연구 코드 https://research.tudelft.nl/en/datasets/truck-appointment-systems-multi-objective-model/ ; 운송 요청과 하역/재적재 입력 https://orbit.dtu.dk/en/datasets/vehicle-routing-with-cross-docking/ .

[제안] 모든 자료는 다음의 중간 스키마로 가져오되 원 자료의 없는 열을 보간해서 실측인 것처럼 채우지 않는다.

| 표 | 필수 또는 선택 필드 | 단위/유의점 |
|---|---|---|
| visits | instance_id, visit_id, physical_truck_id?, facility_id, ready_time?, nominal_arrival?, actual_arrival?, due?, service_duration? | 원래 단위·시간 원점을 보존 |
| resource | door_id, compatible_visit_class, crew_id?, availability_calendar?, yard_capacity? | 물리적 문, 사람, 통로 별도 |
| flow | inbound_visit_id, outbound_visit_id 또는 item_id, qty, due? | 팔레트/개/중량의 단위 구분 |
| forecasts | issued_at, valid_for, predicted_arrival, predicted_service | actual과 분리; 미래 자료 누출 금지 |
| execution | gate_in?, door_acquired?, unload_start?, unload_end?, material_available?, door_released?, gate_out? | 모르는 값은 NULL; 모델이 생성한 값은 simulation 표시 |
| outcomes | objective_native, bound?, solver_status, runtime?, scenario_id, seed | 원 논문 목적함수와 우리 장부 별도 |

물리적 트럭 ID가 없는 합성 방문 데이터에서 방문마다 트럭 한 대를 새로 할당하는 것은 새로운 실험 가정이다. 동일 차량이 재순환하는 판의 실제 차량 수와 동일시하지 않는다. 재고와 생산 BOM이 없다면 그것은 도크 단위 시험이지 생산 정지 시험이 아니다.

[정의] 각 결정 시점에 쓸 정보는 데이터의 공개된 전체 행이 아니라 시간 필터를 거친 집합이다.

$$
\mathcal I_t=\{z:\operatorname{issued\_at}(z)\le t\}\cup S_t .
$$

$S_t$는 실제로 관측된 상태, $z$는 공개된 예측/예약/주문 정보이다. 전체 시나리오 실제 도착을 미리 알고 계산한 해는 오프라인 oracle로 별도 표시한다. 공개 벤치마크의 명목 계획을 실제 실현값으로 대체해서 정책에 보여주는 것은 금지한다. SimHGS의 확률 시나리오에 대한 별도 평가가 이 분리의 유용한 사례이다: https://github.com/INFORMSJoC/2025.1515/blob/main/README.md .

## 2. (d) 우선순위 A — 알고리즘과 원시 실험 결과가 함께 공개된 재현 패키지

### 2.1 SimHGS: 불확실한 도착시간을 가진 크로스도크 스케줄

[확인] Wei Yang, Yang Wang, Jin-Kao Hao, Ada Che, Abraham P. Punnen (2026, 저장소 인용연도), INFORMS Journal on Computing, *A Simheuristic for the Cross-Docking Scheduling Problem under Uncertain Truck Arrival Times*. 논문 DOI https://doi.org/10.1287/ijoc.2025.1515 , 소프트웨어 DOI https://doi.org/10.1287/ijoc.2025.1515.cd . 논문 번호의 2025를 출판연도로 오인하지 않는다. 아카이브 README의 BibTeX는 2026을 명시한다. 최종 권호 및 페이지는 not found.

**획득 및 재사용.** https://github.com/INFORMSJoC/2025.1515 에서 clone/ZIP. 개발판은 https://github.com/yangwei-nwpu/SCDSP . 연구 결과를 재현할 때는 개발판이 아니라 논문 연결 아카이브의 고정 커밋을 저장한다. MIT 라이선스; 배포 시 기존 저작권 및 Thibaut Vidal의 일부 소스에 포함된 MIT 고지도 보존한다. 근거: https://github.com/INFORMSJoC/2025.1515/blob/main/README.md 및 https://github.com/INFORMSJoC/2025.1515/blob/main/LICENSE .

**크기·입력.** 72개의 합성 인스턴스(세 집합에 각 24개 크기), 입차 및 출차 각각 10~100대, 양쪽 각각 3~15문이다. A는 희소 연결, B는 조밀 연결, C는 조밀 연결 및 집중 도착이다. 원 자료 형식은 다음을 포함한다.

| 항목 | 데이터 |
|---|---|
| 규모 | 입차/출차 수, 입차/출차 문 수 |
| 도크 | 문 간 거리 행렬, 최대 적재 용량 |
| 방문 | 명목 도착, 기대 출발, 최종 출발, 처리시간 |
| 화물 | 입차-출차 물동량 행렬과 페널티 행렬 |
| 연구 변동 | 집합 A의 연결 밀도 0.3, B/C의 1.0; C는 도착 집중 |

저장소 생성 규칙의 양의 물동량은 U[6,60], 페널티 U[15,25], 처리시간 U[5,10]이다. 이 숫자는 합성 인스턴스의 원 단위 범위로서 분/틱 또는 원화의 범위라고 추정하지 않는다. 저자 문서 및 파서: https://github.com/INFORMSJoC/2025.1515/blob/main/instances/README.md ; https://github.com/INFORMSJoC/2025.1515/blob/main/src/InstanceLib.cpp . 파일 총 바이트 수는 not found.

**실행 및 재현 자원.** C++14, 표준 라이브러리 중심으로 SimHGS 자체 실행에는 CPLEX가 필요하지 않는다. 비교 논문의 결정론 MILP에는 CPLEX 22.1.0이 별도로 사용된다. 아카이브의 실행 절차는 다음과 같다(README의 명령을 사용, 본 조사에서는 컴파일하지 않음).

    git clone https://github.com/INFORMSJoC/2025.1515
    cd 2025.1515
    git rev-parse HEAD
    g++ -O3 -std=c++14 src/*.cpp -o simhgs
    mkdir -p Instances/SCDSP result/SimHGS result/DetHGS
    cp instances/*.txt Instances/SCDSP/
    ./simhgs -Ins TDSP10_3_10_3_M -t 1800 -seed 1

실험 시간 제한 기본값 1800초는 저자 실험 설정이다. 우리의 온라인 결정 예산이나 30초 시뮬레이션 틱과 무관하다. 새 실행의 결과 경로와 아카이브 results/를 분리해야 한다. 원시 결과에는 배정/순서, 계획 시작, 목적함수, 실행시간, 시나리오 평가와 요약이 포함된다. 비교 정책은 결정론 DetHGS, 전통적 시뮬레이션 휴리스틱 TSim 및 탐색 변형 등이 있다. 저자 실험은 방법·문제당 독립 실행 10회, 후보 평가 1,000 시나리오, 최종 표본외 평가 20,000 시나리오를 사용했다. 근거: https://github.com/INFORMSJoC/2025.1515/blob/main/README.md ; https://github.com/INFORMSJoC/2025.1515/blob/main/results/README.md .

**검증 가능:** 우리 도크 배정기가 수용 가능한 해를 내는지, 불확실한 도착을 고려했을 때 표본외 목적함수와 분산이 어떻게 달라지는지, A/B/C 유형의 변동에 과적합하는지. 동일 비용식과 제약으로 다시 평가한 배정만 비교한다. 저장된 해는 알고리즘 결과이지 모든 인스턴스의 수학적 최적해를 보장하지 않는다.

**한계/확인된 재현 위험:** 문제는 고정 순서·release time을 탐색하는 국소 크로스도크이다. 공장별 부품 수요/트럭 재순환/실제 하역팀의 모든 상태를 포함한다고 가정할 수 없다. 원래 경로 문자열이 프로그램에 들어가 있으므로 입력·출력 폴더를 README대로 만들고, 일부 비교 변형은 main.cpp의 활성 호출을 바꾸고 다시 컴파일해야 한다. 버전별 옵션 오타(-tollerance)를 코드에 맞춰 처리한다. 실측 도착오차 분포, 특정 판에서의 이익률, 알려진 소프트웨어 결함 목록은 not found. 공개 결과값을 내려받아 대조하거나 코드를 실행한 것은 아직 아니다.

### 2.2 LA-HM: 정적 크로스도크 문 배정의 별도 독립 기준

[확인] Wei Yang, Yang Wang, Abraham P. Punnen, Rafael Martí (2026, 아카이브 인용연도), INFORMS Journal on Computing, *Landscape-Aware Hybrid Metaheuristic for Cross-Dock Door Assignment*. 논문 https://doi.org/10.1287/ijoc.2025.1233 , 소프트웨어 https://doi.org/10.1287/ijoc.2025.1233.cd .

- 받기: https://github.com/INFORMSJoC/2025.1233 ; 개발판 https://github.com/yangwei-nwpu/LandscapeAwareHybridMetaheuristicForCDAP .
- 라이선스: 아카이브 MIT. https://github.com/INFORMSJoC/2025.1233/blob/main/LICENSE
- 규모: Guignard et al.(2012) SetA와 Nassief et al.(2016) SetB, 문제별 10회 실행 원시 결과. 정확한 인스턴스 총 개수 및 파일 바이트는 not found(전체 파일 목록을 실제 집계하지 않았다). 제공 예제에는 SetB_75x20S5.txt가 포함된다.
- 내용: C++ 탐색 코드, 입력, 해와 실행시간, 결과 CSV, 통계 집계 노트북 및 R 그림 생성 코드.
- 제한: 초기 수리모형 P1/P2에 CPLEX 12.9 또는 호환판의 C++ API가 필요하다. MIT인 연구 코드 자체와 CPLEX 사용 권리는 별개다. 소스 전체를 오픈소스 솔버만으로 재현했다는 근거는 not found. 출처: https://github.com/INFORMSJoC/2025.1233 .

우리 적용 [제안]: 문 배정의 화물 흐름 거리 및 용량 제약을 독립 검사할 때 사용한다. 물동량을 f_ij [팔레트], 문 간 거리를 l_de [원 데이터 거리 단위], 입차·출차 배정을 x_id,y_je∈{0,1}이라고 할 때, 정적 거리 목적함수의 대표적 형태는

$$
Z_{\rm flow}=\sum_{i,j,d,e} f_{ij}l_{de}x_{id}y_{je},\quad
\sum_d x_{id}=1,\quad \sum_e y_{je}=1.
$$

예를 들어 입차 문의 용량이 팔레트 기준 K_d라면

$$
\sum_i\left(\sum_j f_{ij}\right)x_{id}\le K_d.
$$

출차도 대응식으로 검산한다. 이는 공개 CDAP 데이터의 흐름/거리/용량을 이용한 검산용 대표식이며 LA-HM의 세부 모델 전체가 아니다. 근거: https://data.mendeley.com/datasets/grr4c9wn2k/1 ; https://doi.org/10.1287/ijoc.2025.1233 . 정적 배정 결과만으로 문 이용 시간이나 대기 시간이 개선되었다고 판정할 수 없다. 동일 팔레트가 두 번 집계되거나 거리 단위가 바뀌는 파서 오류를 탐지하는 용도가 우선이다. 공식 결함 목록은 not found.

## 3. (b,c,d) 부하·문 수·작업자 제약을 바꾸는 공개 인스턴스

### 3.1 Torbali–Alpan: 7일 크로스도크 실시간 스케줄 입력

[확인] Bilge Torbali, Gülgün Alpan (2023), *A multi-agent-based real-time truck scheduling model for cross-docking problems with single inbound and outbound doors*, Supply Chain Analytics 3, 100028. 논문 https://doi.org/10.1016/j.sca.2023.100028 . 학위논문 *Real-time Truck Scheduling in Cross-Docking: A Hybrid Multi-Agent Simulation Framework*의 제4장(단일문)과 제5장(복수문) 데이터가 저자 명의로 공개되어 있다.

| 자료 | 획득·라이선스 | 규모 및 입력 |
|---|---|---|
| 단일 입차문/단일 출차문 | https://data.mendeley.com/datasets/bgbspn8bxm/1 (Download All, CC BY 4.0, DOI https://doi.org/10.17632/bgbspn8bxm.1) | 6개 유입/유출 교통량 조합 × 10개 Excel = 60개 입력 사례; 각 168시간 |
| 복수 입차·출차문 | https://data.mendeley.com/datasets/9dnrc6s3ck/1 (Download All, CC BY 4.0, DOI https://doi.org/10.17632/9dnrc6s3ck.1) | 5개 문 규모(2/5/10/15/20, 각 방향); Excel에 하나 또는 복수 인스턴스. 전체 행·사례 수는 not found |

양쪽 데이터는 inboundTrucks, outboundTrucks, pallets의 세 관계를 제공한다. 입차 시각, 출차 시각과 마감, 팔레트의 입차 트럭 ID, 마감, 목적지 및 유형으로 연결을 검사할 수 있다. 복수문 자료는 instance ID를 구분해야 한다. 원 시간은 시작 후 분으로 정의된다. 저자 설명의 폴더명 표기 DootSet과 DoorSet이 혼재하므로 실제 다운로드한 이름을 매니페스트에 기록하고 자동 파서는 이름을 단정하지 않는다. 이 표기 문제는 카탈로그에 확인되는 사소한 문서 불일치이며 데이터 자체에 결함이 있다는 증거는 아니다.

**보고된 부하 범위(합성 설계값, 현장 실측 아님)**:

| 각 방향 문 수 | H (팔레트/시간) | M | L |
|---:|---:|---:|---:|
| 1 | 156 | 78 | 39 |
| 2 | 280 | 140 | 70 |
| 5 | 680 | 340 | 170 |
| 10 | 1300 | not found | not found |
| 15 | 1900 | not found | not found |
| 20 | 2500 | not found | not found |

1문은 단일문 자료, 나머지는 복수문 자료의 저장소 기술에서 옮겼다. https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://data.mendeley.com/datasets/9dnrc6s3ck/1 . 복수문 10/15/20의 M,L 값을 H의 절반·4분의 1로 임의 보완하지 않았다. 원 처리율·문당 처리시간 및 고장 분포를 해당 페이지에서 모두 확인할 수 없었으므로 not found.

[제안] 우리 30초 틱으로 분 단위 원 시간을 변환할 때 $t_{\rm tick}=\lceil 2t_{\rm min}\rceil$로 예약/도착 이벤트를 미래 방향으로 이산화할 수 있다. 시작/종료를 모두 변환하는 것과 기간 자체를 반올림하는 방식은 다르므로 정책 결정 전에 하나를 고정한다. 168시간은 20,160틱이고 Leipzig 24,780틱보다 짧다. 7일 원 데이터 실험을 우선 독립 실행하고 8.6일로 복제/연장하면 새로운 합성 실험으로 표시한다. 주말/교대 등 원 패턴을 가정 없이 반복하지 않는다.

**가능한 검증:** 도착이 많은 경우와 출차가 많은 경우의 재고 및 큐, 동적 배정에 대한 팔레트 흐름, 입·출차 간 동기화. 원 데이터에 없는 작업자/운전자/재고 BOM은 별도 시나리오로 생성하고 source_kind=synthetic으로 표시한다. 주어진 트럭들의 실제 재운행 가능성 및 주문별 결품 원가 직접 검증은 불가. 저자 실행 모델의 공개 라이선스와 원본 실행 소스, 공식 결함 목록은 not found. 입력 공개만으로 AnyLogic 또는 다른 엔진의 코드까지 공개되었다고 간주하지 않는다.

### 3.2 La Laguna CDAP/CDSP: 흐름 밀도와 용량 여유를 조절하는 신규 자료

[확인] Universidad de La Laguna 연구진의 Mendeley Data 기록은 다음과 같다. 동일 연구 계열이므로 세 자료를 독립 현장 실측으로 세지 않는다.

| 이름/기탁자·연도 | 다운로드/라이선스 | 원 생성 규칙·크기 |
|---|---|---|
| CDAP, Belén Melián-Bastista, Francisco Ángel-Bello, Viren Dhanwani-Dhanwani, Christopher Expósito-Izquierdo, J. Marcos Moreno-Vega (2023) | https://data.mendeley.com/datasets/grr4c9wn2k/1 ; https://doi.org/10.17632/grr4c9wn2k.1 ; CC BY 4.0 | 입차/출차 각 8~50, 방향별 문 4~30; 양의 팔레트 흐름 U[10,50], 거리 행렬의 기본 거리 8 |
| CDSP, Melián-Bastista, Ángel-Bello, Moreno Vega (2024) | https://data.mendeley.com/datasets/xv55vgdh79/1 ; https://doi.org/10.17632/xv55vgdh79.1 ; CC BY 4.0 | 같은 규모 범위, 팔레트 흐름 U[1,5], 거리 기본값 1 |
| CDSP with Door Capacities, Melian-Batista, Moreno Vega, Ángel-Bello, Siverio-González (2025) | https://data.mendeley.com/datasets/jvjs9rs3t8/1 ; https://doi.org/10.17632/jvjs9rs3t8.1 ; CC BY 4.0 | 같은 규모·팔레트·거리 생성 방식, 문 용량 명시 |

각 자료의 총 인스턴스 수 및 바이트는 목록을 내려받아 집계하지 못했으므로 not found. 공통 생성 설명의 흐름 행렬 밀도는 25/35/50/75%, 용량 여유율은 5/10/15/20/30%이다. 입차와 출차가 각각 적어도 한 화물 흐름으로 연결되게 한다. 출처는 표의 각 데이터 DOI 및 다음 원 기관 기록이다: https://portalciencia.ull.es/documentos/688b604417bb6239d2d4a74a?lang=en .

[정의, 생성 규칙의 표현] 총 흐름 Q=Σ_iΣ_j f_ij, 문 수 D, 여유율 α이면 동질 문 용량 K의 실수 표현은

$$
K=(Q/D)(1+\alpha),\qquad
\delta=\frac{\#\{(i,j):f_{ij}>0\}}{|I||J|}.
$$

Q,K는 팔레트 등 물동량 단위, α와 δ는 무차원이다. 실제 파일의 정수화/반올림은 아직 확인하지 못했다. 위 δ 정의는 행렬의 비제로 비율이다. 용량 여유율은 **하역 설비의 시간 이용률이 아니므로** K를 문-틱으로 해석하지 않는다.

[제안] 같은 흐름 매트릭스에 α만 바꿔 용량 스트레스 실험을 하고, δ가 증가하면 우회/동기화 문제가 늘어날 수 있는지 검사한다. 다만 서로 다른 공개 파일의 흐름·거리·차량 조건이 완전히 같다는 보장은 not found. 엄밀한 paired stress를 만들려면 한 원본을 고정하고 단일 변수만 바꾼 파생 데이터를 별도 기록한다. 원 자료의 2023과 2024/25 사이 물동량·거리 수치가 다르므로 목적함수의 원 값을 비교하지 않는다. 합성 자료이며 자동차 도크의 시간당 처리량·실제 방문 분포·예약 준수 측정값은 아니다. 실제 파일 오류/중복의 확인된 사례는 not found.

### 3.3 물리 문과 인력의 독립 제약 — 기존 자료 보완

기존 보고서가 이미 제시한 Wirth/Emde 공장 내부 54 인스턴스(https://doi.org/10.5281/zenodo.5196634), Tadumadze 등 통합 인력 스케줄 500 인스턴스(https://doi.org/10.5281/zenodo.1487845)는 직접 관련성이 높으므로 교차검증 연결만 유지한다. 새로 확인한 Ojha(2024)의 원 저장소 ZIP은 9.7 MB이고 파일 MD5는 7e14ee530b86260a270b45e5dcfb7b82이다. 640개 인스턴스마다 마감/페널티, 트레일러-하역문별 처리, 도착/출고문별 화물을 세 파일로 나눈다. CC BY 4.0은 카탈로그에서 확인했다. https://zenodo.org/records/13999430 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0002175275 . 본 연구에서는 ZIP을 내려받아 MD5를 검증하지는 않았다.

세 파일의 join key를 확인하고 파생 테이블에서 트레일러 수가 세 배가 되지 않는지, 동일 문/트레일러에 두 처리시간이 존재하지 않는지 검사한다. 데이터에 인력 자원에 관한 원 논문 조건이 모두 포함되어 있는지 원 논문과 대조해야 한다. 상세 작업자 교대 실측 또는 실행 코드 라이선스는 not found. 기존 ITWS 데이터의 명시 라이선스 역시 현재 조사에서 독립 확인되지 않아 그대로 not found로 유지한다.

## 4. (b,c,d) 도크 예약 및 공간 막힘의 재현 가능 코드

### 4.1 TU Delft: 트럭 예약(TAS)의 배분 메커니즘 비교

[확인] Ilias Alexandros Parmaksizoglou, Alessandro Bombelli, Alexei Sharpanskykh의 두 논문 및 후속 자료는 예약 시스템 자체의 정책 비교를 가능하게 하는 공개 코드 후보이다.

| 연구 | 자료·접근 | 크기/라이선스 |
|---|---|---|
| Parmaksizoglou, Bombelli, Sharpanskykh (2024), Logistics 8(2), 40, *A Novel Auction-Based Truck Appointment System for Marine Terminals* | 논문 https://doi.org/10.3390/logistics8020040 ; TU Delft 코드 기록(2025-08-26) https://research.tudelft.nl/en/datasets/truck-appointment-systems-auction-based/ ; DOI https://doi.org/10.4121/BFDAB7C9-6BF0-4B36-BFDD-B0B87D6DDBFD | 공개 보충 코드로 기술. 코드 파일 수/바이트, 코드의 명시 라이선스 not found. 논문의 CC BY를 코드에 전이하지 않음 |
| 같은 저자 (2025), Logistics 9(3), 110, *A Multi-Agent Optimization Approach for Multimodal Collaboration in Marine Terminals* | 논문 https://doi.org/10.3390/logistics9030110 ; TU Delft https://research.tudelft.nl/en/datasets/truck-appointment-systems-multi-objective-model/ ; 코드 DOI https://doi.org/10.4121/9C2DF21C-6F39-4ACD-B7D7-A5ABE6DD394C | Research Software Directory에는 Python 100%, CC BY 4.0으로 표시: https://research-software-directory.org/software/4tu-mo-tas . 파일 수/바이트 not found |

[연구 결과] 2024 논문은 운송사와 터미널 사이의 슬롯 할당 및 가격/경매를 이용한 협력 방식을 제안한다. 중간 규모 항만의 수치 실험에서 비협력과 부분협력을 비교하여 만족도 및 운영 조건의 개선을 보고한다. 효과의 정확한 수치 범위 및 실제 현장 전후 평가 공개 원시 데이터는 이번 조사에서 not found. 출처 https://research.tudelft.nl/en/publications/a-novel-auction-based-truck-appointment-system-for-marine-termina/ . 기관 기록은 확인했지만 4TU의 DOI 직접 접근은 실패했고 MDPI 원문 접근 중 429가 발생했다. 실제 코드를 받아 실행하거나 라이선스 파일 자체를 확인하지 못했다. 따라서 두 자료는 도입 확정이 아닌 재현 후보이다.

[제안] 예약은 도착 시간을 할당하는 정책으로 검증한다. 방문 i가 슬롯 k를 선택하면 z_ik=1, 슬롯별 알려진 예상 문-틱은 p̂_ik, 가용 문-틱 K_k, 이전 구간에서 이월된 예약 작업량 R_k라고 하면,

$$
\sum_k z_{ik}=1,\qquad
R_k+\sum_i\widehat p_{ik}z_{ik}\le K_k
$$

는 한 슬롯 안에 서비스가 완결되는 단순화된 실험의 용량 조건이다. 실제 작업이 여러 슬롯에 걸치면 시간 인덱스 점유 또는 누적 구간 자원으로 고쳐야 한다. 팀 가용량 및 호환 문 제약은 별개. 이 식은 저자 경매 모형의 복제가 아니라 우리 판의 최소 독립 구현 제안이다.

항만의 복수 이해당사자, 선박/철도, 컨테이너 장치장과 우리 공장 배치 재고의 목적함수는 다르다. 운송사가 결정권을 가지는 경매 비용을 단일 기업의 내부 배차 비용으로 직접 수입하지 않는다. 우선 고정 슬롯·동적 슬롯·현행의 공정한 비교만 구현한다. 공식 버그 목록은 not found.

### 4.2 KU Leuven: 탱크 터미널의 좁은 통로, 작업자, 하역대 막힘

[확인] Thomas Van den Bossche, Hatice Çalık, Evert-Jan Jacobs, Túlio A. M. Toffolo, Greet Vanden Berghe (2020), EURO Journal on Transportation and Logistics 9(1), 100001, *Truck scheduling in tank terminals*. 논문 https://doi.org/10.1016/j.ejtl.2020.100001 ; 연구기관 벤치마크 https://benchmark.gent.cs.kuleuven.be/sttt/ .

실제 탱크 터미널에서 파생한 문제의 XML을 download 링크로 제공한다. 다섯 XML 종류는 작업, 파이프 연결, 시설 네트워크, 작업자, 교대이다. 좁은 통로에서 차량이 하역대에 접근하거나 떠나는 과정 자체가 막힐 수 있다는 문제가 명시되어 있다. 공개 벤치마크의 정확한 파일 수/바이트, 데이터 배포 라이선스, 휴리스틱 소스의 공개 여부는 not found. 논문 공개 이용과 XML 재배포 권리는 동일하지 않다. 기관 사이트에서 제공하는 자료를 내부 연구에 쓰기 전 이용 조건을 확인한다.

[검증 가치] 문을 늘려도 공통 진입 통로가 포화되면 실행 가능한 서비스가 증가하지 않는 예를 독립적으로 만들어 볼 수 있다. 우리 판에 야드/공통 통로가 물리적으로 구현되어 있지 않다면 먼저 모델의 가정을 표시해야 한다. 액체 적재 작업시간이나 파이프 조건을 자동차 팔레트 하역시간으로 전이하지 않는다. 저자들은 추정한 기존 규칙 대비 휴리스틱 개선을 보고하지만 실제 전후 현장 효과 및 정확한 효과 범위는 본 조사에서 not found. 출처 위 논문 초록 및 기관 벤치마크. 원 출판사 전체 열기에서 403이 발생하여 표의 수치를 인용하지 않았다.

## 5. (c,d) 실제 차량·운송망과 적재 데이터 — 도크 증설의 대조군을 만드는 증거

### 5.1 DT-CARGO — 독일 대형 트럭 실측(현장 운행 측정 자료)

[확인] Georg Balke, Lennart Adenaw (2023), Data in Brief 48, 109246, *Heavy commercial vehicles' mobility: Dataset of trucks' anonymized recorded driving and operation (DT-CARGO)*. https://doi.org/10.1016/j.dib.2023.109246 ; 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ .

- 54대 N3 트럭, 독일 4개 fleet, 약 126만 km. 논문은 2021년 가을~2022년 봄의 7개월 및 10 Hz 측정을 기술한다.
- 원본 버전 1.0: https://zenodo.org/records/7599687 (2023, dt_cargo.zip, 5.7 GB, MD5 6d04f09dd018e802b85f04e1b324959b).
- 별도 후속 기록: https://zenodo.org/records/16411298 (2025, dt-cargo.zip, 9.7 GB, 기탁자 Balke/Adenaw/Anna Paper, MD5 bc8899b026b2e2e427abbd635c4b173f). 새 버전의 내용 변화 전체는 not found. 논문을 재현할 경우 원본 DOI를 먼저 고정한다.
- 문서/분석 코드: https://github.com/TUMFTM/dt-cargo . fleet.csv, tracks.csv 및 10Hz 속도 자료의 스키마와 conda 환경이 안내되어 있다. GitHub에는 예제 track만 있고 전체 속도 자료는 Zenodo에서 받는다.
- 라이선스: 공개 다운로드 기록은 확인. 원본 데이터/후속 데이터 및 GitHub 코드 각각의 명시 라이선스는 웹에서 노출된 원문으로 확인되지 않아 not found. 재배포/상용 통합 전에 Zenodo의 Rights·DataCite metadata 및 저장소 LICENSE를 확인한다. 논문 라이선스를 데이터에 적용하지 않는다.

**문서 간 불일치/품질 위험:** Zenodo 설명에는 12개월이라 적혀 있고 2023 데이터 논문은 7개월이라고 적혀 있다. 공개 데이터의 실제 관측 시작·종료와 차량별 노출기간을 검증할 때까지 어느 쪽을 전체 표본의 정확한 기간으로 단정하지 않는다. 개인정보 보호를 위해 원 GPS 좌표 대신 계산된 track 요약과 의미론적 장소 분류(산업구역, 휴게소 등)를 공개했다. 따라서 BMW나 다른 특정 공장 주소와 트랙을 연결하는 것이 불가능하며 시도해서도 안 된다. GNSS 신호 품질·중단 구간을 확인하고 정차 원인을 직접 관측한 것으로 해석하지 않는다. 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; https://zenodo.org/records/7599687 ; https://github.com/TUMFTM/dt-cargo .

[제안] 실제 운행 시간 분포와 휴게/비운행 구간의 규모를 점검한다. 독립 차량별 또는 fleet별 표본 분리로 과적합을 줄인다. 속도 시계열의 시간 가중 주행비율:

$$
R_{\rm move}=\frac{\sum_{j\in V} \Delta t_j\,1(v_j>v_0)}
{\sum_{j\in V}\Delta t_j},
$$

여기서 V는 품질 기준을 만족하는 관측 구간, Δt_j는 초, v_j는 m/s, v_0는 사전 고정한 정지 구분 임계값이다. v_0의 검증된 값은 not found. 관측 간격이 비정상적으로 큰 구간은 결측으로 두고 분모·누락시간을 함께 표시한다. 이 값은 도크 이용률이 아니다. 차량 정차에서 대기, 하역, 휴식, 정비를 구분하는 독립 라벨은 not found. 실제 운행 사이클의 분포를 맞춰도 트럭 부족과 도크 부족은 여전히 식별되지 않는다.

### 5.2 Seattle Municipal Tower — 실제 하역장 체류, 단 외삽 금지

[확인] Anne Goodchild (2019), Harvard Dataverse V1, *Commercial Vehicle Delivery Activities in Seattle, WA*. https://doi.org/10.7910/DVN/UHYGAW . 제공 기록에는 original ZIP 909.6 KB, archival tab ZIP 921.3 KB, CC0 1.0 명시가 있다. 20일 동안 물품 보관함(locker) 도입 전후, 건물 하역장의 차량 수·체류시간·주차 위치 및 소화물 수/크기 등을 기록했다. 관측 조사 인력은 8시~16시 시간대에 배치되었다. 파일별 실제 행 수와 원시 사건별 문 배정 ID는 not found. DOI 검색에서 원 데이터 페이지의 상세 메타데이터는 확인됐지만 직접 열기는 cache miss가 발생했다. 다운로드 및 통계 계산은 하지 않았다.

[검증 가능] 도착 건수와 차량 체류시간의 경험분포 산출, 전후 정책에서 체류시간 분모가 같은지 점검. 자동차 부품 하역 및 생산 결품 비용으로 전이할 수 없다. 조사 시간대 밖의 방문·체류 검열 및 도시 택배/건물 내부 배송의 차이가 대표적인 표본 제약이다. locker 도입은 무작위 도크 증설 실험이 아니므로 원인 효과를 단정하지 않는다. 공식 오류/결함 목록은 not found. 근거 https://doi.org/10.7910/DVN/UHYGAW .

### 5.3 DTU VRPCD — 차량 경로와 하역/재적재 시간의 공개 결합 문제

[확인] Min Wen, Jesper Larsen, Jens Clausen, Jean-François Cordeau, Gilbert Laporte (2009), Journal of the Operational Research Society 60(12), 1708–1718, *Vehicle routing with cross-docking*. 2020 데이터 기탁자는 Larsen, Wen, Cordeau, Laporte이며 출판 논문 저자 목록과 기탁자 목록을 구분한다. 기관 데이터: https://orbit.dtu.dk/en/datasets/vehicle-routing-with-cross-docking/ ; https://doi.org/10.11583/dtu.11786763.v1 . 논문/기술 보고서 저자 정보: https://www.iaorifors.com/paper/65639 ; https://backend.orbit.dtu.dk/ws/portalfiles/portal/206144611/Wen_2009_Vehicle_routing_with_cross_docking.pdf .

접근: DTU 데이터 DOI를 사용, CC BY 4.0. 각 문제는 위치 파일 및 시간창 파일 두 개로 구성된다. 기관의 Data50_d 예시를 확인했다. 연구에서 최대 200쌍의 요청 노드를 다뤘다. 원 저장소의 정확한 총 파일 수와 바이트는 not found. 직접 DOI 열기에서 접근 오류가 있어 파일 해시나 모든 조합 목록은 미확인이다.

원 입력은 요청 수, 차량 용량과 운행 구간, 속도, 하역/재적재 준비 시간 및 팔레트당 작업시간, 픽업/배송 위치, 수요, 시간창을 제공한다. [제안] 이를 바탕으로 하역 작업시간의 선형 기준 fixture를 만든다.

$$
p(q)=a+bq
$$

q는 팔레트 수, a는 준비시간, b는 팔레트당 소요시간, p는 작업 총시간(원 단위 확인 후 틱 변환). 원 논문의 모든 재적재 조건과 정확한 적용 범위를 단순화한 식이며 실측 보정 결과가 아니다. 출처: DTU 스키마. 경로 및 적재 제약을 통과한 트럭 수 변화와 하역 부하를 연결할 수 있지만, 실제 각 문/팀 자원 및 예약 불이행까지 포함된 벤치마크라고 보지는 않는다. 원 연구의 목적은 총 주행시간 최소화이며 우리 생산 정지 장부와 다르다. 알려진 데이터 결함 및 공개 실행 코드 라이선스는 not found.

### 5.4 ROADEF/EURO Challenge 2022–2024 Renault — 자동차 인바운드의 산업 경쟁 문제

[확인] Renault Group과 ROADEF/EURO의 *Trucks Loading Problem*은 공개 도전 과제 가운데 이 질문의 자동차 인바운드 구조와 가장 가까운 적재 검증 후보이다. 2022년 제시된 3D 적재 최적화 문제이며, 공개 인스턴스와 solution checker 및 visualizer를 제공한다. 주관기관 https://roadef.org/challenge/2022/en/ ; 데이터와 checker https://roadef.org/challenge/2022/en/instances.php ; Renault 원 저장소 https://github.com/renault-iaa/challenge-roadef-2022 .

| 항목 | 확인 사항 |
|---|---|
| 접근 | A, B, C1/C2/C3, X1~X5의 10개 명명된 인스턴스 묶음; checker 및 시각화 ZIP 다운로드 |
| 크기 | 총 개별 인스턴스 수/압축 바이트는 not found. 10은 묶음 수이지 개별 문제 수가 아님 |
| 규칙/실행 | 입력 parameters/items/trucks CSV와 출력 items/stacks/trucks CSV. 결승은 C1~C3의 제출 해 및 프로그램 검증 |
| 재사용 권한 | 공개 저장소에 접근 가능하나 인스턴스와 checker 각각의 명시적 재배포/수정 라이선스는 not found. 상용 배포 전 권리 확인 |
| 결과 | 주관기관의 Sprint/Qualification/Final/Post Challenge 결과 메뉴 및 checker. 참가 프로그램 전체 공개는 not found |

실행 계약 원문 https://roadef.org/challenge/2022/en/finalphase.php . 대회용 VM은 8 CPU/32GB/CentOS7이고 실행 시간은 인스턴스별 규칙으로 제한한다. 이 환경은 온라인 도크 결정의 지연 허용치와 동일하지 않다.

이 문제는 부품의 적재, 스택과 차량의 수송 능력, 납기 관련 비용을 다루는 산업 문제이다. Tomáš Hromada (2023), Czech Technical University in Prague 학위논문 https://dspace.cvut.cz/entities/publication/e39d4dff-fc4f-4e50-a60e-a91a0e63525b 은 대회 제약과 휴리스틱을 설명한다. Renault의 대회 자료 원문은 위 원 저장소에 있으며 파일 자체를 내려받아 검사하지 못했다. 그러므로 상세 제품 치수 범위/정확한 제조사 물량/도크 하역 초 단위 처리시간은 not found.

**이 대회가 바꾸는 우리 판 검증:** 트럭 증차가 아닌 적재율 향상으로 운반 수요가 줄어든다고 주장할 때, 부품 합계 수량이나 단순 중량뿐 아니라 원래의 적재·공급 제약을 만족하는지 독립 checker로 검증하는 구조를 모방한다. 대회 checker의 통과는 적재해가 유효하다는 뜻이지, 도크 시각의 배타적 사용 또는 법정 운전자 휴식·생산 OTIF가 개선되었다는 뜻이 아니다. 대회가 제공하지 않는 도크 점유 이력, 실측 예약 지연, 생산 BOM과 라인 정지의 연결은 우리 별도 검사기가 필요하다. 공개 도크 병목 전용 자동차 산업 경쟁 문제는 not found. 공개 repo의 오류 보고/수정 이력을 전부 조사하거나 checker를 실행하지 않았으므로 알려진 버그 목록은 not found.

## 6. (b) 재사용할 독립 실행 도구 및 목적함수 분리

### 6.1 SimPy: 기존 엔진을 교체하지 않는 독립 이벤트 검사기

[확인] SimPy 4.x는 Python 프로세스 기반 이산사건 시뮬레이션 프레임워크이고 제한 용량의 공유 자원 모형을 제공한다. 공식 문서 https://simpy.readthedocs.io/en/stable/ ; 설치 https://pypi.org/project/simpy/ ; MIT 라이선스 https://simpy.readthedocs.io/en/stable/about/license.html . 고정 버전 다운로드 크기는 not found(실제 배포본을 선택하지 않았다). 자체 자동차 인바운드 데이터나 검증된 TAS 정책 패키지는 아니다. 공개 API가 있다는 사실은 우리 구현의 정확성을 보증하지 않는다. 특정 릴리스 결함 목록은 not found.

[제안] 기존 TS 엔진에서 선택된 방문의 도크·하역팀 타임라인만 내보내고 Python에서 작은 독립 모형을 실행한다. SimPy Resource의 용량으로 문/팀을 독립 표현하고 동일 우선순위, 반열린 시간 구간, 동시 사건 처리규칙을 명시한다. 사람과 문을 동시에 요구하는 작업에서 문만 먼저 잡아 계속 기다리는 구현과 두 자원이 동시에 확보될 때까지 대기하는 구현은 결과가 다르다. 둘 중 무엇이 실제 시설을 나타내는지는 현장 정보가 필요하며 외부 소스만으로 확정 불가.

### 6.2 검산 식 — 공개 문제 목적값과 우리 장부는 다르다

[정의] 방문 i가 문 d에서 처리되는 시각 s_i,c_i, 문 사용 여부 $x_{id}$, 가용 달력 A_d(t)∈{0,1}이라면 독립 검사기에서 다음을 확인한다.

$$
\sum_i x_{id}1(s_i\le t<c_i)\le A_d(t),\qquad
c_i-s_i=p_{id},\qquad
s_i\ge a_i .
$$

작업시간 p_id [틱], a_i는 실제 처리 가능 도착 [틱]이다. 호환성 E_id=0이면 x_id=0. 방문별 배정 합계가 1인 원 모형에 한해 Σ_d x_id=1. 복수문 방문은 방문을 하위 서비스 작업으로 나눈 후 precedence를 확인한다. 팀별 누적 작업량은 $\sum_i u_i(t)\le U(t)$; u_i(t)는 필요한 작업팀 수, U(t)는 가용 팀 수. 이 식은 원 데이터에서 표현하는 제약을 독립 검사하기 위한 정의이다. 참고: https://github.com/INFORMSJoC/2025.1515/blob/main/instances/README.md ; https://doi.org/10.5281/zenodo.1487845 ; https://benchmark.gent.cs.kuleuven.be/sttt/ .

공개 스케줄 비용 $Z$와 정답/하한 $Z_{\rm ref}$의 차이를 계산할 때(최소화, 분모 양수),

$$
g=100(Z-Z_{\rm ref})/Z_{\rm ref}\quad[\%].
$$

$Z_{\rm ref}$가 증명된 최적해이면 최적성 차이, 하한이면 하한 대비 차이, BKS이면 알려진 최고 해 대비 차이라고 부른다. 동일 원 목적함수와 제약 조건에서만 비교한다. $Z_{\rm ref}=0$이면 절대 차이를 사용한다. 근거: 연구 패키지가 제공하는 원시 목적값 https://github.com/INFORMSJoC/2025.1233 ; https://github.com/INFORMSJoC/2025.1515/blob/main/results/README.md .

[정의] 우리 판의 결품 정지와 지각은 프로젝트 제공 장부를 이용한다. H는 마감 틱, O_H={j: 0≤d_j<H}는 마감이 실행 구간 안인 주문(경계 규칙은 기존 계약 우선), c_j는 완료 틱이며 미완료면 +∞, q_j는 수량, w_j는 수량·틱당 비용 단가이다.

$$
\mathrm{OTIF}_H=100\,\frac{\sum_{j\in O_H}1(c_j\le d_j)}{|O_H|},
$$

$$
L_H^{\rm closed}=\sum_{j:c_j\le H}w_jq_j[c_j-d_j]_+,\qquad
L_H^{\rm accrued}=\sum_{j:d_j<H}w_jq_j[\min(c_j,H)-d_j]_+.
$$

기존 장부는 실제 엔진의 경계 조건과 일치하도록 유지하고 accrued는 병행 평가용이다. accrued는 종료 이후 지각을 예측한 비용이 아니라 마감까지 발생한 누적 지각이다. 관측 시작 전 이미 지각한 초기 주문에 대한 기간 발생 비용이 필요하면 시작 이전 누적분을 별도로 차감한다. $|O_H|=0$은 결측으로 표시한다. 생산 장부의 정확한 동일 외부 표준은 not found. 이 식의 근거는 사용자 제공 평가 정의 및 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q118/webgpt.md 이며 외부 크로스도크 비용과 동일하다고 주장하지 않는다.

## 7. (e) 공개 증거에서 우리 판으로 — 재현 가능한 시험 계획

다음은 실행을 제안하는 것이며 실제 실행 결과는 아니다. 사용자가 제공한 현행판, 시간 단위 및 짝지은 시드 계약을 존중한다. 기존 Q118 보고서의 D/U/F 요인 실험을 다시 작성하지 않고 **독립 데이터 및 checker를 이용한 사전 관문**을 추가한다.

### 7.1 증거의 봉인

수집 후 원본 경로 및 내려받은 날짜, DOI/릴리스/커밋, SHA-256, 라이선스 원문 또는 미확인 표시, 단위, 파서 버전과 행 수, 결측 및 중복 검사 결과를 저장한다. 저장소에 모든 원자료를 복제할 필요는 없다. 재배포 허용 여부가 불확실한 데이터는 링크·해시와 자체 코드/집계만 보존한다.

    data_manifest:
      source_url, doi_or_commit, retrieved_at, license_spdx_or_unknown
      archive_sha256, member_sha256, instance_id, source_kind
      schema_version, unit_map, original_time_origin, rounding_rule
      data_split, preprocessing_hash, validation_errors
    result_manifest:
      engine_commit, checker_commit, policy_id, config_hash
      seed, exogenous_scenario_hash, physical_resource_levels
      objective_id, bound_kind, runtime, solver_status
      violations, terminal_open_qty, otif_num, otif_den

권고는 재현 패키지의 입력/원 결과/분석 분리 방식(https://github.com/INFORMSJoC/2025.1515 ; https://github.com/INFORMSJoC/2025.1233) 및 대회 입력/출력 검사 계약(https://roadef.org/challenge/2022/en/finalphase.php)에 기초한다.

### 7.2 단계 A — 원 자료로 원 목적함수 재현

| 시험 | 기준 | 봉인 홀드아웃 | 기각 조건 |
|---|---|---|---|
| A1 SimHGS | 저자 예제 TDSP10_3_10_3_M의 원 목적값 및 해 검사, DetHGS 대조 | 크기가 같은 X 집합의 파일(실제 목록 확인 후 고정, 파일명 미확인 시 not found로 남김) | 같은 해의 계산 비용 불일치, 자원 중복, 원 자료 시나리오가 맞지 않음 |
| A2 LA-HM/CDAP | SetB 예제 SetB_75x20S5.txt 및 작은 문제의 정확해 | 별도 SetA 또는 크기/여유율 변화 사례 | 물동량·거리 보존 실패, 원 목적함수 해석 오류 |
| A3 Torbali 단일문 | HH/MH 등 훈련 사례의 동일 도착표로 FCFS 실행 | 훈련에서 보지 않은 저/고 유입·유출 조합 또는 원 데이터에서 선택한 10개 중 봉인 일부 | 동일 외생 입력 및 순서에서 독립 이벤트 실행기와 큐 면적/완료 순서 불일치 |
| A4 Torbali 복수문 | 문 2개 규모 및 실제 목록에서 확인한 LM_51-60 계열 | 문 10개 이상 별도 규모 | 문 번호/instance ID가 뒤섞임, 원 팔레트 흐름 보존 실패 |
| A5 Renault | A 묶음 및 공식 toy instance의 검사기 통과 | C 또는 X 중 훈련 미사용 묶음 | 원 checker 불합격, 적재 수량 손실, 잘못된 적재 허용 |

A1은 https://github.com/INFORMSJoC/2025.1515/blob/main/README.md 및 https://github.com/INFORMSJoC/2025.1515/blob/main/results/README.md ; A2 https://github.com/INFORMSJoC/2025.1233 ; A3/4 https://data.mendeley.com/datasets/bgbspn8bxm/1 및 https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; A5 https://roadef.org/challenge/2022/en/instances.php . 홀드아웃 선정은 본 연구 제안이며 저자의 공식 train/test split과 동일하다고 주장하지 않는다. 실제 이름/해시가 확정되기 전 결과 계산을 시작하지 않는다.

[제안] A1의 1차 통과 기준은 **동일한 해와 동일한 외생 시나리오의 비용 재계산**이다. 휴리스틱의 확률적 탐색을 같은 런타임으로 실행했을 때 모든 원 논문 비용과 완전히 같아야 한다고 강요하지 않는다. 해의 유효성, 동일 목적함수, 독립 반복, 품질 분포 및 시간 제한을 비교한다. 원 코드의 디폴트 1800초와 우리 허용시간은 별도 팔로 둔다. 후보 선택 시나리오와 최종 평가 시나리오가 겹치지 않게 한다.

### 7.3 단계 B — 데이터 재생에서 병목이 바뀌는지 확인

외생 도착을 고정한 실험은 도크 처리 검증이고, 차량을 재사용하여 도착이 내생적으로 바뀌는 실험은 네트워크 병목 검증이다. 두 실험을 분리한다.

1. Torbali 고정 도착 재생: 같은 팔레트표와 방문을 유지하며 문·작업팀·호환성 각각만 바꾼다. 고정 도착에서는 추가 트럭을 투입해도 원 도착이 변하지 않도록 하며, 이 팔은 트럭 부족을 검사하지 않는다.
2. SimHGS A/B/C: 공개 시나리오 정의와 독립 난수 테이프를 이용해 동일 문에서 출발지 대기와 도크 대기를 비교한다. 도착 군집화의 변화와 물동량 차이를 동시에 변경하지 않도록 통제 파생 데이터도 만든다.
3. VRPCD/Renault 기반 파생 네트워크: 실제 주어진 요청, 적재 가능성, 차량 재사용을 유지하면서 유한한 문/팀을 자체 합성한다. 차량 수를 바꿀 때 운전자 가용·운행시간을 보존한다. 원 데이터에 없는 도크/생산 수치는 합성으로 표시한다.
4. 야드 막힘 음성 대조: 탱크 터미널처럼 공통 진입 통로가 유효 서비스 수를 제한하는 작은 구성에서 문 수만 늘리는 정책의 효과가 없는지 확인한다.

각 단계의 데이터 구조 근거: https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; https://github.com/INFORMSJoC/2025.1515/blob/main/instances/README.md ; https://orbit.dtu.dk/en/datasets/vehicle-routing-with-cross-docking/ ; https://roadef.org/challenge/2022/en/instances.php ; https://benchmark.gent.cs.kuleuven.be/sttt/ .

정확한 회귀 테스트 예 [자체 인공 정답, 문헌 수치 아님]: 4개 작업이 모두 0틱 준비, 문 2개, 팀 1개, 서비스 4틱, 트럭 4대. 팀이 필수이며 충분한 야드에서는 완료 시각 4,8,12,16. 문을 3개로 늘려도 결과 불변. 팀을 2개로 늘리면 완료 4,4,8,8. 트럭 수를 줄여 도착이 내생적으로 변하는 시험은 별도로 구성한다. 예약에 의해 초기 도착을 0,0,4,4로 바꾸면서 팀도 2개일 때 도크 큐가 0일 수 있으나, 준비 시각 기준 두 번째 두 방문의 예약 대기 합은 8 방문·틱이다. 이를 숨기면 TAS의 효과가 과장된다. 이 사례는 V1 구현 관문이며 실제 공장 보정값이 아니다.

### 7.4 단계 C — 병목을 예측하고 실제 개입으로 틀릴 수 있게 만들기

[제안] 기준판 이벤트로 먼저 진단한 자원을 기록하고, 그 뒤에만 개입 결과를 공개한다. D=물리 문, U=실제 하역팀·장비, F=유효 트럭. D/U/F 요인 실험에서 기준판 B와 자원 r만 완화한 팔 B+r에 동일 외생 시드 s를 사용한다.

$$
\Delta_{r,s}=J_B(s)-J_{B+r}(s),\qquad
M_r=\frac{\overline{\Delta_r}}{\Delta K_r}.
$$

J는 경계 누적 지각을 병행한 서비스 비용 또는 전체 장부(어느 것인지 명시), ΔK_r는 추가 가용 문-틱/팀-틱/차량-틱이다. M_r의 단위는 각 자원별 비용/(자원·틱)이다. 서로 다른 자원 종류의 원 단위를 동등 가격으로 해석할 수 없으므로, 서비스 민감도와 실제 증설 비용 대비 편익을 별도 보고한다. 동일 비율 용량을 완화한 비용 차이는 그 비율과 실제 정수 증분을 기록한다. 단일 완화가 효과 없고 조합 완화가 효과 있는 경우 공동 제약을 점검한다.

트럭의 도크 대기를 측정하기 위한 샘플경로 항등식(자체 검산 정의)은 다음과 같다.

$$
A_q=\sum_{t=0}^{H-1}Q(t)
=\sum_i[\min(s_i,H)-\max(e_i,0)]_+,
$$

e_i는 큐에 진입한 시각, s_i는 큐에서 나간 시각(+∞ if open), Q(t)는 해당 큐의 방문 수이다. 트랙터가 실제로 묶이는 live-unload만의 큐를 별도 집계하고 trailer-only 대기와 구분한다. 예약이 현장 큐를 줄이는 대신 운송 준비 후 출발 대기를 증가시키면 전체 지연을 함께 센다.

시드별 비용 차이의 양측 95% 구간은 $ \bar\Delta_r \pm t_{0.975,n-1}s_{\Delta_r}/\sqrt n $ (독립 시드 짝, 차이 평균의 t 근사가 성립할 때)로 보고하고, 사용자가 정한 비용 상대 상한과 OTIF margin을 우선 적용한다. 임계값 실제 수치는 not found. 결정론 비교기의 반복 시나리오와 정책 학습을 분리하는 직접 재현 사례는 https://github.com/INFORMSJoC/2025.1515/blob/main/README.md 이고 공통 난수의 이론적 출처(기존 보고서 참조)는 Glasserman & Yao(1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 .

[제안] 내부 Leipzig판(24,780틱, 프로젝트 브리프)에 맞춘 훈련 시드로 지표·정책을 동결한다. Asan 또는 별도 봉인판을 외부 일반화 평가에 사용한다. 내부 판 설정이 실제 대상 공장과 동일하다고 보지 않는다. 시드 수는 사전 파일럿의 paired difference 분산과 판정 계약에 따라 동결한다. 공개 문제에서 쓰인 10회 실행과 20,000 시나리오를 우리 시뮬레이터에 무조건 복제하지 않는다.

| 결과 | 판정 |
|---|---|
| 예측 D 제약인데 D 완화가 실질적으로 무효이고 F 완화가 개선 | D 분류 기각 |
| 단일 D/F/U 모두 무효, 조합만 개선 | 단독 병목 가설 기각; 공동 제약 후보 |
| 예약으로 도크 대기만 감소하고 준비-투입 총 지연/경계보정 비용 악화 | 네트워크 개선 가설 기각 |
| 미래 실제 도착을 알고 평가할 때만 개선 | 운용 가능 정책 가설 기각 |
| 원 benchmark 결과만 좋고 봉인판의 경제·서비스 계약 실패 | 일반화 주장 기각 |
| 구간이 넓어 실질효과를 배제하지 못함 | 불충분, 병목 없음으로 판정하지 않음 |
| 자원 배타성·운행/적재 제약·재고 보존 위반 | 정책 성능과 무관하게 하드 실패 |

위 표는 본 연구가 제안하는 명시적 반증 조건이다.

## 8. 자료 결함, 증거 격차 및 전이 범위의 종합 판정

| 관측/수치 | 전이 가능한 것 | 전이하면 안 되는 것 |
|---|---|---|
| SimHGS 10~100대(입·출차 각각), 3~15문, 밀도 0.3/1, C 집중 도착 | 부하와 군집이 변할 때 스케줄 테스트 규모 | 실제 특정 공장의 차량 대수·처리율 |
| Torbali 168시간, 단일문 39/78/156 팔레트/시간, 복수문 H 280~2500 | 7일 부하 스트레스와 팔레트 추적 | 조립공장별 적정 문 수, 자동차 하역 실측 |
| La Laguna 5~30% 용량 여유, 25~75% 흐름 밀도 | 흐름/용량 제약 검사 | 물리적인 도크 점유율 임계값 |
| DT-CARGO 54대, 4 fleet, 126만 km, 10Hz | 독일 트럭 주행시간 및 비운행 관측 보조 | 도크 대기와 하역의 분해, BMW 도크 모델 보정 |
| Seattle 20일 관측 | 관측 체류시간 및 조사 경계 처리 | 자동차 공장 하역시간·생산 손실 |
| Renault A/B/C/X와 checker | 적재/운송 계획 유효성 검사와 봉인 테스트 구조 | 문 배정, TAS의 현장 성과 |
| TU Delft TAS 공개 코드 | 예약 배분 실험의 메커니즘 후보 | 실제 공장 예약의 인과적 절감률 |

각 수치 출처: https://github.com/INFORMSJoC/2025.1515/blob/main/instances/README.md ; https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; https://data.mendeley.com/datasets/jvjs9rs3t8/1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; https://doi.org/10.7910/DVN/UHYGAW ; https://roadef.org/challenge/2022/en/instances.php ; https://research.tudelft.nl/en/datasets/truck-appointment-systems-auction-based/ .

**실측 수치 공백 [not found]:** 공장별 하역 슬롯의 분포, 라이브/드롭 트레일러 비율, 작업팀별 생산성, 도크 시간과 라인 결품의 연결, 예약 준수율, 증설의 실제 자본/인건비 및 예약의 현장 인과 효과를 동일한 공개 원시자료에서 얻지 못했다. 논문의 합성 인스턴스 수치가 이런 물리적 파라미터의 범위가 될 수 없다. 이들 공백은 내부 계측 또는 현장 데이터 취득으로 메워야 한다. 적정 문 사용률의 보편적인 80%/90% 같은 기준도 이번 데이터 연구의 결과가 아니다.

**확인된 재현 위험과 알려진 결함의 구별:** SimHGS는 원 폴더 배치와 컴파일 선택에 의존하고 LA-HM은 CPLEX 의존성이 있다. Torbali 카탈로그는 폴더명 표기 혼재와 일부 부하 수준 미기재가 있다. DT-CARGO의 기록기간 설명은 논문과 저장소가 서로 다르며 위치가 비식별화되어 있다. 이들은 구체적인 접근/해석 위험이다. 실제 소스 버그, 잘못된 정답 파일, 원시 측정 오류에 대한 확정된 목록은 이번 조사에서 not found. 결함이 없다는 뜻이 아니다.

**이번 작업의 한계:** 문헌 검색과 원 데이터 카탈로그/공개 README 및 논문 연결 기록을 읽었고 SimHGS README, instances/README, results/README는 GitHub 플러그인으로 전문을 확인했다. 일부 DOI/출판사 접근 오류(403/429/cache miss)가 있어 파일 목록과 검색에 노출된 원 저자 기록으로 제한했다. 대용량 데이터 ZIP, Excel 행, XML, 대회 checker, 전체 코드를 다운로드·실행·해시 재검증하지 않았다. 원시 결과 수치의 재계산도 하지 않았다. 따라서 연구 패키지의 재현 절차를 설계한 보고서이지 재현 성공 보고서가 아니다. 라이선스 미확인 자료의 재배포는 권고하지 않는다. 공개 소스/자료가 없는 곳에는 not found를 표시했다.

## 9. 이 시각이 우리 판에서 바꾸는 것 → 근거 원문

| 우리 판에 대한 권고 | 지원 자료 URL |
|---|---|
| 새 스케줄러 채택 전 독립 해 검사·표본외 도착 변동 시험을 통과시킨다 | https://github.com/INFORMSJoC/2025.1515 ; https://doi.org/10.1287/ijoc.2025.1515.cd ; https://github.com/INFORMSJoC/2025.1233 |
| 동일 방문을 고정한 도크 실험과 차량 재사용으로 도착이 바뀌는 네트워크 실험을 분리한다 | https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; https://orbit.dtu.dk/en/datasets/vehicle-routing-with-cross-docking/ |
| 문 용량과 작업팀, 호환성, 야드 막힘을 따로 검사한다 | https://doi.org/10.5281/zenodo.1487845 ; https://zenodo.org/records/13999430 ; https://benchmark.gent.cs.kuleuven.be/sttt/ ; https://data.mendeley.com/datasets/jvjs9rs3t8/1 |
| TAS는 단순 도착 이동과 실제 서비스 개선을 구분하고 미래정보를 숨겨 비교한다 | https://doi.org/10.4121/BFDAB7C9-6BF0-4B36-BFDD-B0B87D6DDBFD ; https://doi.org/10.4121/9C2DF21C-6F39-4ACD-B7D7-A5ABE6DD394C ; https://github.com/INFORMSJoC/2025.1515/blob/main/results/README.md |
| 적재/트럭 효율 개선에는 자동차 산업 문제의 별도 정답 검사기 방식을 적용한다 | https://roadef.org/challenge/2022/en/instances.php ; https://roadef.org/challenge/2022/en/finalphase.php ; https://github.com/renault-iaa/challenge-roadef-2022 |
| 실제 차량 운행자료는 주행 분포에만 사용하고 하역/대기 실측으로 오인하지 않는다 | https://doi.org/10.1016/j.dib.2023.109246 ; https://zenodo.org/records/7599687 ; https://doi.org/10.7910/DVN/UHYGAW |
| 독립 DES checker, 원본 해시/라이선스/단위, 봉인 홀드아웃, 수정 장부를 재현 계약에 추가한다 | https://simpy.readthedocs.io/en/stable/ ; https://github.com/INFORMSJoC/2025.1515 ; https://roadef.org/challenge/2022/en/finalphase.php ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q118/webgpt.md |
| 실제 대상 공장의 결품-도크-트럭 병목 및 경제성은 내부 실측과 개입으로 검증한다 | 동일 공장별 완전한 공개 연결 로그와 원가 데이터: not found |
