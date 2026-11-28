---
id: X004-webgpt-data
question_id: X004
domain: dispatch-loading
source: webgpt-data
title: 트럭 가용시간의 파편화 비용
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #4 — 가용 트럭이 적다는 진단과 별개로 남은 운행시간·위치·적재능력이 잘게 쪼개져 실제 투어를 만들지 못하는 문제를 찾아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X004 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X004 연구보고서 — 운송 가능창의 파편화를 검증할 수 있는 공개 증거와 재현 패키지

조사일: 2026-11-28. 범위: 공개 데이터, 테스트 인스턴스, 정답·상하한, 검증 도구, 소스코드, 재현 패키지 및 대회. 딥리서치 미사용. 기존 일반 조사 원문을 GitHub 플러그인으로 읽었으며, 해당 문서의 이론·문헌 개관을 반복하는 대신 신규 공개 증거와 다운로드·라이선스·제약 커버리지·재현 실패 조건에 집중한다. 기존 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md (조회 blob d79c813c6e306774ecaa759bb774de9424c439bb).

## 0. 결론 — GPU 재현과 물류 검증을 분리하고, 정답지를 먼저 확보한다

**[조건부 권고]** GPU FGD는 재현할 수 있는 비교 원형이다. 물류 쪽에서는 단일 데이터셋을 찾기보다 다음의 상호 보완적인 검증층을 구성하는 것이 타당하다.

| 우선순위 | 신규 또는 추가 검증 자산 | 실제 검증 대상 | 결정 |
|---|---|---|---|
| P0 | Huawei ICAPS 2021 DPDP 공개 시뮬레이터·64 인스턴스 | 공장 간 집하·납품, 동적 주문, LIFO, 도크 경쟁, 기존 배차와 동점 해소 비교 | 동적 물류 외부 검증의 우선 후보 |
| P0 | Horváth & Kis (2025)의 DPDP 재현 비판 | 도크 용량·규칙이 달라진 실험을 동등 비교에서 제외하는지 | 판정 계약에 제약 manifest 및 음성 대조 추가 |
| P0 | OVGU 2021 축하중/세미트레일러 데이터 | 견인차/트레일러 제원과 화물 배치, 정차 이후 축하중 재검증 | 물리 검증기 단위시험 |
| P0 | Tamke 등 3L-CVRP 공개 코드·해 및 Nascimento 등 2026 V3 해 | 배치의 독립 검증, solver 상태·상하한, 단조성 오류 | 작은 정확 오라클 및 골든 케이스 |
| P0 | HKUST FGD 원 아티팩트의 캐시 결과·실행 설정 | GPU 지표의 원래 분모 및 baseline 성능 재현 | 비교 실험 프레임워크 참고, 트럭 효과 외삽 금지 |
| P1 | Goel VRTDSP, Li–Lim PDPTW, TTRP/STTRPSD | 법정 운전 시간, 집하·납품 순서, 분리 자산 모델의 개별 검증 | 독립 제약 회귀시험 |
| P1 | EURO Meets NeurIPS 2022, Jeong & Chae 2024 | 공개시각·동적 수요·교통 비대칭, 미래 정보 차단 | 시간창 분포와 동적 재현성 스트레스 테스트 |
| P0 자체 | 동일 총 자유시간·적재량의 합성 반례와 봉인된 TAKT 시드 | 실제 기회 보존 및 제조 서비스 개선 | 최종 채택의 유일한 직접 증거 |

표의 자산 근거: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://doi.org/10.1007/s12293-025-00462-6 ; https://doi.org/10.24352/UB.OVGU-2021-023 ; https://github.com/felicze/3l-cvrp ; https://doi.org/10.17632/zgpr62n6gj.3 ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md ; https://www.telematique.eu/research/downloads/ ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://juangvillegas.com/download/ ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://doi.org/10.17632/5h526jk8j9.1 .

[확립/보고된 결과] GPU FGD 연구는 특정 생산 트레이스 기반 에뮬레이션의 미할당 GPU 감소를 보고했다. [공통 연구 관행] 공개 인스턴스, checker, baseline, seed, 정답 또는 상하한을 분리해 보관한다. [미검증] 트럭의 창을 보존하면 TAKT의 정시율 또는 총비용이 개선되는지. [not found] 실제 BMW/Škoda/Toyota/Hyundai OEM 인바운드에서 견인차·운전자 법정 이력·트레일러·화물 치수와 배치·도크·작지 소비 및 비용을 동시에 제공하는 재현 데이터, 또는 GPU FGD 이식의 공개 paired-seed 결과. 이 보고서는 공개 자료의 존재 및 문서상 재현 방법을 확인했지만 외부 프로그램을 빌드하거나 전체 ZIP을 내려받아 모든 해를 검증한 결과는 아니다.

## 1. 조사 계약과 증거 등급

과제와 기존 원문에 따라 대상은 30초/틱, Leipzig의 24,780틱 유한 기간 제조 물류판이다. 실제 판의 운영 제약, 초기 상태, 외부 수요, 비용 원장 및 정시율을 동결한다. 트레일러 분리나 환적·재적재를 새로 허용하지 않는다. 프로젝트 내부 수치의 공개 URL은 not found; 기존 원문에 기술된 내부 가정 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md .

각 공개 자산은 다음 등급으로 관리할 것을 제안한다.

| 코드 | 뜻 | 채택 가능한 주장 |
|---|---|---|
| D0 | 출판사/공식 저장소 메타데이터와 README 확인 | 파일이 제공된다는 사실, 설명상 크기와 범위 |
| D1 | 기계 판독 입력과 LICENSE/권리 정보 및 정답지 확인, 다운로드 후 해시 기록 | 자료의 버전과 내용이 고정되었다 |
| D2 | 원 코드/체커를 고정 환경에서 실행하고 공개 정답과 대조 | 특정 재현 설정에서 결과가 일치했다 |
| D3 | 독립 구현의 오라클/체커, 음성 사례, 시간·물리 불변식 통과 | 특정 제약 모델에 대한 외부 교차검증 |
| D4 | 봉인된 TAKT 홀드아웃과 동일 장부·fleet·법규의 짝 실험 | 실제 게임 정책 채택에 필요한 직접 증거 |

이번 웹 조사 대부분은 D0이며 라이선스 문서와 일부 공개 결과표까지 확인했다. D1의 전체 데이터 파일 해시, D2의 실행 로그, D3의 독립 solver 검증 및 D4는 not found(미수행). 공개 다운로드와 상업적으로 이용 가능한 라이선스는 다른 문제다. 자료마다 코드 라이선스와 데이터 권리가 다르면 분리해서 판단한다. 라이선스 미발견 자료는 기본적으로 링크/출처 기록만 하고 게임 배포 번들 또는 사내 미러에 자동 복제하지 않는 보수적 정책을 제안한다.

## 2. GPU 원형 — 정확히 무엇을 재현할 것인가

### 2.1 입력 트레이스 인벤토리 G1

Alibaba, 2023, clusterdata GPU-sharing trace. 원 논문 Weng, Qizhen; Yang, Lingyun; Yu, Yinghao; Wang, Wei; Tang, Xiaochuan; Yang, Guodong; Zhang, Liping, 2023, USENIX Annual Technical Conference, pp. 995–1008, https://www.usenix.org/conference/atc23/presentation/weng .

| 자산 | 문서상 크기/형식 | 검증 가능한 항목 |
|---|---|---|
| openb_node_list_all_node.csv | 생산 이종 클러스터 노드 1,523개 | CPU milli, 메모리 MiB, GPU 개수·모델의 자원 타입 |
| openb_node_list_gpu_node.csv / YAML | GPU 없는 노드를 제외한 부분집합; 정확한 행 수 not found(이번 미계수) | 자원 필터와 노드 경계 보존 |
| openb_pod_list_default.csv | 8,152 작업; CPU/메모리/GPU 요청, 타입, QoS 및 상태, 시간 필드 | 요청 유형의 경험 분포·타입 호환 |
| openb_pod_list_* 변형 | 기본 자료에서 표본추출해 CPU-only/공유/다중 GPU 등을 강조; gpuspec 변형은 타입 요구 추가 | 하나의 자원 총량에서 요청 조성의 민감도 |
| prepare_input.sh | CSV→실험 YAML 생성 | 변환 과정 분리·검증 |

다운로드: https://github.com/alibaba/clusterdata/tree/master/cluster-trace-gpu-v2023/csv ; 전체 설명/명령: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md ; 저장소: https://github.com/alibaba/clusterdata . 원문 CSV와 YAML 준비 스크립트가 공개되어 있다. 전체 저장소/해당 폴더에서 v2023 데이터에 명시적으로 적용되는 재배포 라이선스는 이번에 확인하지 못했다(not found). GPU 시뮬레이터의 Apache-2.0을 데이터에 그대로 적용하지 않는다. 정확한 파일 byte 크기·hash·누락률·시간 순서 이상 여부는 다운로드 검증 전까지 not found.

필드 주의: num_gpu는 0–8의 정수 GPU 수, gpu_milli는 num_gpu=1인 공유 작업의 세부 요구(milli-GPU), cpu_milli는 1,000=1 CPU 단위, memory_mib는 MiB, creation_time/deletion_time/scheduled_time은 초. gpu_spec의 nan은 요구 타입 없음, G1/G2/G3는 비공개 내부 모델 코드다. 타입 제약 작업의 비중을 재구성할 때 작업 건수와 요청 GPU 총량을 혼동하면 안 된다. README의 기본 작업 데이터와 가공 workload를 별도 ID로 등록한다. 출처: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md .

한계: 공개 필드는 요청·배정 중심이지 실측 연산 busy time, 개별 작업 품질·완료 서비스 가치, 트럭 경로/법규를 표현하지 않는다. 내부 타입 코드의 대응 물리 제원과 독립 GPU 사용량 보정 자료: not found. 데이터 가공본의 타입 부여·표본추출 방법을 별도 기록한다. 트럭에서는 CPU를 운전시간, GPU를 적재량이라고 단순 매핑하지 않는다. 원 입력은 고정 노드의 배정 자원이고 운송은 위치와 활동의 시간적 연쇄다.

### 2.2 스케줄러 아티팩트 G2

저장소: https://github.com/hkust-adsl/kubernetes-scheduler-simulator ; 저작권: https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/LICENSE (Apache License 2.0). Go 스케줄러와 Python 실험·로그 분석, Random-fit/Best-fit/Dot-product/GPU Packing/GPU Clustering/FGD가 공개되어 있다. 코드 다운로드는 git clone, 또는 저자 제공 Docker 이미지 qzweng/kubernetes-scheduler-simulator:atc23. 이미지 문서상 Go 1.20.4, Python 3.10.11. 소스 빌드 명령: go mod vendor, make. Docker 이미지 digest/현재 실행 가능 여부: not found. 출처: https://github.com/hkust-adsl/kubernetes-scheduler-simulator ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/data/README.md .

문서상 재현 경로:

    git clone https://github.com/hkust-adsl/kubernetes-scheduler-simulator.git
    cd kubernetes-scheduler-simulator
    go mod vendor
    make
    bin/simon apply --extended-resources "gpu" -f example/test-cluster-config.yaml -s example/test-scheduler-config.yaml
    pip install -r requirements.txt
    # data/README에 따라 G1 CSV를 준비하고 YAML을 생성
    cd experiments
    python run_scripts/generate_run_scripts.py > run_scripts/run_scripts_0511.sh
    # experiments/README의 실행/분석/merge 절차에 따름

최초 smoke test는 2노드·6 pod 예제이고, 본실험 문서는 1,020회 실행용 캐시 스크립트(3,063줄), expected_results(9.8MB), 예제 단일 실험 약 10분/2 vCPU 및 로그 9.4MB, 전체 약 10시간/256 vCPU 및 로그 9.4GB를 보고한다. 이는 작성자 환경의 수치이며 TAKT 또는 현재 머신의 시간 예측값이 아니다. 소스 전체 byte 크기와 현 실행 성능: not found. Minikube 실클러스터 예제는 README TODO로 남아 있으며 공개 이슈에 해당 협업 제안이 있다. 확인 가능한 결과는 에뮬레이션이며 실서버 운영 A/B의 결과로 취급하지 않는다. 출처: https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator/issues .

### 2.3 원 아티팩트의 정답 표와 수치의 재계산

원 논문 §6.1은 트레이스에서 복원 추출한 요청을 늘려 누적 도착 GPU 요청량이 클러스터 GPU 용량의 100%인 시점의 미할당률을 주요 지표로 삼고 10회 반복한다. §6.2–6.5와 Fig. 9, 11–13의 원문 및 그림을 확인했다. https://www.usenix.org/system/files/atc23-weng.pdf .

| 원 저자 보고값 | 조건/분모 | 재현할 대상 |
|---|---|---|
| 미할당량 33–49% 상대 감소, 150–290 GPU 추가 할당 | 6.2천 GPU 규모 H, 기존 정책 대비 | Fig.9(a), 동일 workload·동일 seed별 미할당량 |
| 점유 노드 55–70% 감소 | GPU 할당률 20% | Fig.9(b), 적어도 한 작업이 실행 중인 노드 수 |
| 파편화율 24–44% 감소 | 누적 GPU 요청이 총 용량의 90% | Fig.7(a), 파편화율은 미할당 자원 대비 |
| 공유 작업만 있는 변형에서 125–290 GPU 미할당 감소 | 요청 조성을 조작한 실험 | Fig.11 |
| 미할당량 26–45% 감소 | 다중 GPU 작업이 GPU 요구 총량의 50% | Fig.12 |
| 파편화 GPU 32–40% 감소 | 타입 제약 작업이 GPU 요구 총량의 33% | Fig.13 |

위 표의 근거: Weng 등 2023 USENIX ATC, https://www.usenix.org/system/files/atc23-weng.pdf . 이것은 원 저자의 결과이며 본 조사에서 독립 실행한 값은 아니다. 특히 물류 정시율의 예상 개선율이 아니다.

아티팩트의 공개 expected_results와 예제는 추가적인 검산 자산이다. 예제의 workload openb_pod_list_cpu050, tune=1.3, seed=42, 총 GPU 6,212, 누적 요청 130%에서 Random 할당률 91.53%, FGD 95.34%를 제시한다. 출처: https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md .

직접 산술 검산(문서상 수치로 계산, 실험 미수행):

$$
a=\frac{G_{\mathrm{allocated}}}{G_{\mathrm{total}}},\quad
u=1-a,\quad
R=\frac{u_{\mathrm{base}}-u_{\mathrm{FGD}}}{u_{\mathrm{base}}}.
$$

a,u,R 무차원, G는 GPU 환산 개수. 예제의 할당률 차이는 3.81 퍼센트포인트, 미할당률은 8.47% 대 4.66%, 따라서 상대 감소 약 45.0%이다. 이 예제는 130% 부하의 한 seed·가공 workload이며 원 논문의 100% 주요 평가와 별개다. README 로그의 MilliGpu 5,919,410 / 6,212,000과 idle_gpu_milli 292.59×10³, frag_gpu_milli 291.36×10³를 사용하면:

$$
\phi_\mathrm{GPU}=\frac{291.36}{292.59}\simeq 0.9958.
$$

단위는 분자/분모 모두 천 milli-GPU, 결과 약 99.58%. 정수 GPU 개수를 세는 Gpu 행과 MilliGpu 행은 분모 해석이 다르므로 비교 대상이 공유 GPU라면 milli-GPU 기반 잔여량을 사용한다. 소수점 정밀도는 원 로그의 반올림에 따른다. 위 로그와 결과 근거: https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md .

재현시 분석 파일을 분리해서 고정한다.

| 공개 파일 | 체크할 의미 | 트럭 패키지 대응 |
|---|---|---|
| analysis_allo_discrete.csv | 누적 요청 부하에 따른 할당률 | 같은 외부 수요 시계에서 완료·점유·서비스율 |
| analysis_frag_ratio_discrete.csv | 잔여 중 파편화율 | F/U 및 unknown 범위 |
| analysis_frag_discrete.csv | 절대 파편화량 | 견인차·틱, kg·틱 등의 차원별 값 |
| analysis_fail.csv | 배정 실패 분포 | 거리/법규/시간창/적재/연결/도크 원인 마스크 |
| run_scripts/expected_run_scripts_0511.sh | 설정과 seed | 판·정책·seed·외부 입력 해시 고정 목록 |
| analysis/expected_results | 결과 캐시 | raw log, 독립 checker 및 기대 결과와 대조 |

위 파일과 의미는 https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md 에서 확인. 논문의 수치가 재현되지 않으면 먼저 입력 hash, workload 조성, 분모, 도착 부하, seed, 정책 매개변수 및 바이너리 차이를 점검한다. 실제 재현 결과 및 정확한 허용 오차 범위: not found. 논문이 지표의 단일 요청 분포 의존성과 포장 휴리스틱의 한계를 논의한다는 사실과, 우리의 이동 자원 문제에서 동일 가정이 성립하지 않는다는 추론을 구분한다.

## 3. 신규 우선 자료 — ICAPS 2021 공장 물류 DPDP

### 3.1 공식 공개 데이터/시뮬레이터 L1

Jianye Hao, Jiawen Lu, Xijun Li, Xialiang Tong, Xiang Xiang, Mingxuan Yuan, Hankz Hankui Zhuo (2022), Introduction to The Dynamic Pickup and Delivery Problem Benchmark — ICAPS 2021 Competition, arXiv:2202.01256 (대회 소개 프리프린트, 학술지 동료평가 여부 not found). https://arxiv.org/abs/2202.01256 . 대회 소개는 152팀 참가를 보고한다. 2025 후속 재현 논문 Horváth & Kis, Memetic Computing 17, Article 27, https://doi.org/10.1007/s12293-025-00462-6 는 공장 153개, 64 인스턴스(8개 집합), 공장별 도크 수·공장 간 이동거리와 시간·차량 및 주문 자료를 확인한다.

획득 경로: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; 입력: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition/benchmark . README의 MIT License 표기를 확인했다. 하위 benchmark 원자료에 별도 권리 조항이 있는지와 대회 수상팀 코드를 동일 조건으로 재배포 가능한지의 독립 확인은 not found. 따라서 코드 MIT는 명시하되, 원자료·수상팀 코드의 재배포 전에 추가 확인을 권한다. 파일 전체 크기: not found.

| 공개 구성 | 용도 | TAKT의 대응 |
|---|---|---|
| main.py / main_algorithm.py | 시뮬레이터와 배차 알고리즘 진입점 | 배차 함수 분리, 정책 팔만 교체 |
| src/common/{factory,order,node,vehicle,stack}.py | 별도 공장, 주문, 정차, 차량, 적재 스택 | load/vehicle/stop ID 참조 |
| src/simulator/{simulate_environment,vehicle_simulator,history}.py | 상태 전이와 실행 이력 | 독립 외부 환경 및 replay |
| src/utils/{checker,evaluator}.py | 경로 출력 검증·목적 평가 | 독립 checker와 평가기 분리 |
| vehicle_info.json, unallocated_order_items.json, ongoing_order_items.json | 배차에 현재 공개된 입력 | as_of_tick 기반 미래 정보 방지 |
| pickup_item_list, delivery_item_list | 정차별 작업 순서가 있는 화물 ID | 하역 후 적재 전이 검증 |
| benchmark | 공장, 경로, 주문·차량 인스턴스 | 외부 입력 고정·재현 |

출처: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition . README는 Python>=3.6, SimPy, main.py 실행, 10분마다 상태 제공 및 배차 호출, 실행시간 제한 10분, JSON 출력 검사 후 시뮬레이션 계속을 명시한다. 즉 10분 간격은 TAKT 기준 20틱이지만 TAKT 배차 주기를 바꾸는 근거가 아니다. 도로 이동시간·거리 행렬을 쓰며 좌표로 단순 유클리드 거리를 재산출하지 말라는 주의도 있다.

후속 원 논문의 문제 정의에 따르면 동질 차량, LIFO 하역, 차량 적재용량을 초과하는 주문만 분할 가능, 도크 FCFS, 주문 공개 전 정보 없음, 모든 주문의 서비스가 요구된다. 종료는 모든 주문 배송 후이며 목적은 거리와 지각의 가중합이다. https://doi.org/10.1007/s12293-025-00462-6 . 실제 제약 구현 및 모든 데이터의 독립 실행 검증: not found.

이 자료가 검증하는 것은 정차별 화물 순서, 시간 및 도크 자원 경쟁과 동적 정책이다. 검증하지 못하는 것은 TAKT의 제조 BOM·작지·정지 비용, 운전자별 주간/2주 운전 이력, 세미트레일러 연결/분리/축하중/3D 배치, 유한 8.6일 종료에서 열린 작지 비용, 해당 OEM 지역의 운영 현실성이다. 원 데이터가 이들을 함께 제공한다는 증거는 not found. 독립 외부 벤치마크 실행과 TAKT 데이터 포팅은 별도 실험으로 유지한다.

### 3.2 재현성 결함이 실제로 보고된 사례 L2 — 가장 중요한 음성 대조

Markó Horváth, Tamás Kis (2025), On recent computational results for a dynamic pickup and delivery problem, Memetic Computing 17, 27, https://doi.org/10.1007/s12293-025-00462-6 ; 기관 공개본 https://real.mtak.hu/223164/ . 원 연구는 Zhou 등(2024)의 비교 결과가 원 DPDP 제약을 완화한 결과라는 비판을 제기하고, 공개 알고리즘과 입력으로 재현했다. 본 보고서는 그 저자들의 재현 결과를 인용하는 것이며 연구의 모든 분쟁을 독립적으로 재판정한 것은 아니다.

| 재현에서 발견된 문제 | 저자 보고 내용 | 우리에게 필요한 회귀시험 |
|---|---|---|
| 도크 제약 변화 | 원 도크 6개를 공장별 100개로 변경하니 사실상 무제한(차량 최대 100개); 은/동상 알고리즘 목적값이 각각 95%, 88% 개선됐다고 보고 | 같은 fleet에서 도크 수/예약 규칙이 바뀌면 동등 비교 거부. 도크 무제한은 별도 대안 팔 |
| LIFO/분할 규칙 완화 | 원 문제를 완화한 결과를 원 문제 결과와 비교하는 문제 지적 | 화물 순서와 분할 허용 플래그를 hash에 포함 |
| 시뮬레이터 기술 제약 | 은상 알고리즘이 Set 2의 8개 중 7개에서 실패; 논문은 simulate_environment.py 128–130행 제거를 보고 | 오류를 feasible로 치환 금지. 패치 전·후 버전·사유를 분리 |
| 실행시간에 따른 비결정성 | 금상 방법은 의사결정 epoch당 9분 제한에 자주 도달한다고 보고 | 고정 seed뿐 아니라 solver 버전, wall-clock cap, 탐색 순서와 fallback 기록 |
| 공개되지 않은 비교 구현 | 비판 대상의 memetic algorithm 코드는 해당 저자들이 공개되지 않았다고 보고 | 외부 코드가 없으면 재현 주장 금지 |

전부 출처: Horváth & Kis 2025 §2–4 https://link.springer.com/article/10.1007/s12293-025-00462-6 . 상대 개선율은 그 논문의 목적함수에 관한 보고값이지 도크 수의 보편적 영향 또는 TAKT 비용 수치가 아니다. 자료는 원 64개 사례를 재사용하며 논문 CC BY 4.0. 별도 실행 스크립트/저자 재현 로그 번들의 크기와 라이선스는 not found. 수상팀 코드는 대회 페이지 https://competition.huaweicloud.com/information/1000041411/ 를 논문이 연결하지만 현재 다운로드·라이선스 직접 확인은 not found.

**설계 결론:** 도크 대기 자체가 창을 분절하는 게임에서 F가 좋아 보이는 이유가 실제 보존인지, 제약을 약화시켰기 때문인지 반드시 음성 대조로 가려야 한다. 이 결론은 외부 연구의 재현 결함에서 도출한 우리 측 권고이다.

## 4. 정차별 적재·축하중·분리 차량의 공개 증거

### 4.1 축하중과 3차원 적재 데이터 L3/L4

Krebs, Corinna; Ehmke, Jan Fabian (2021), Instances for the Axle Weight Constraint in Combined Vehicle Routing and 3D Loading Problems, Otto-von-Guericke Universität Magdeburg 연구 데이터. https://doi.org/10.24352/UB.OVGU-2021-023 . 실제 차량 데이터를 반영해 고전 Gendreau 2006 3L-CVRP의 축하중 정보 공백을 보완하고 세미트레일러 신규 인스턴스를 제공한다. 정확히 어떤 자료가 추가됐는지는 ZIP 스키마 확인 전 확정하지 않는다.

| 파일/자료 | 크기와 조건 | 라이선스 및 직접 획득 |
|---|---|---|
| Semi-Truck_Trailer_2021.zip | 241.33 KB; 고객 30/60/90/120, 물품 200/400, 유형 10/100 | CC BY 4.0; https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474 |
| Gendreau_et_al_2006.zip | 65.26 KB; 기존 자료에 축하중 정보 추가 | 동일 레코드 CC BY 4.0; https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474/full |
| Overview.zip | 1.51 MB; 고객 20/60/100, 물품 200/400, 유형 3/10/100; 시간창·차량용량·축하중·파손성·지지강도 정보 | CC BY-SA 4.0; https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0/full |

세 번째는 Krebs, Ehmke, Koch (2020) 연구 데이터 https://doi.org/10.24352/UB.OVGU-2020-139 및 동료평가 논문 2021 OR Spectrum 43, 835–875, https://link.springer.com/article/10.1007/s00291-021-00645-w . 출처의 전체 메타데이터와 라이선스 URI를 확인했다. 행 수/인스턴스 총수, 실제 차량 제조사·제원별 측정 인증서, 개별 정차 후 정답 축하중 로그: not found. 특히 데이터가 실제 차량 제원에 기반한다는 것과 실제 운송에서 측정된 축하중 트레이스라는 것은 다르다. 파생 데이터 배포시 BY-SA와 BY 조건 차이를 기록하고, 기존 Gendreau 자료의 권리도 확인한다.

원 일반 조사에서 관련 논문을 읽었으나 이번에는 데이터 DOI와 라이선스·파일 크기라는 새 증거가 추가되었다. L3는 견인차/트레일러 하중 전달, L4는 시간창 및 적재 제약 교차시험에 적합하다. 다만 CVRP 배송 인스턴스에서 집하·재적재·트레일러 스왑이 자동 검증되는 것은 아니다. 정차별 오라클을 별도로 만들어 상태 전이를 재생한다.

정역학 검산 제안(원 식의 물리 근거: Krebs & Ehmke, 2021, EURO Journal on Transportation and Logistics 10, 100043, https://doi.org/10.1016/j.ejtl.2021.100043 ):

$$
R_k+R_a=W_t,\qquad R_a L=\sum_i m_i g x_i+W_0x_0.
$$

R_k, R_a [N]는 킹핀 및 트레일러 축군 반력, L [m]은 두 지지점 사이 거리, W_0 [N]은 트레일러 공차 중량, x_0 및 x_i [m]는 킹핀 기준 공차/화물 중심, m_i [kg]는 질량, g [m/s²], W_t=W_0+Σm_i g [N]. 이어 킹핀 반력을 견인차 축 정역학으로 전달한다. 각 정차의 하역 직후, 적재 직후, 이동 전 축하중·부호·공차·허용 한도를 검사한다. kg 환산 시 R/g로 변환한다. 실제 복수 축/서스펜션/구조를 단순 지지점 식으로 모두 대표할 수 없다; 구성별 원 제원 및 제약식이 필요하다.

### 4.2 독립 적재 feasibility 도구 L5

Felix Tamke, Florian Linß, Leopold Kuttner, Udo Buscher, A branch-and-cut algorithm for vehicle routing problems with three-dimensional loading constraints, EJOR 331(3), 790–808, 2026 (온라인 2025), https://doi.org/10.1016/j.ejor.2025.10.010 . 코드 및 해 https://github.com/felicze/3l-cvrp ; MIT 표기. 고전 Gendreau 인스턴스 중 고객 50 이하를 사용하고 JSON 입력, 결과, solver 로그·시각화 도구를 제공한다. C++/CMake>=3.18; Gurobi>=12.0.1, OR-Tools>=9.8, Boost>=1.79가 README 요구사항이다. 저장소 전체 byte 수 및 원 인스턴스 데이터 라이선스의 독립 확인: not found. MIT 코드라고 상용 solver까지 무료 배포 가능한 것은 아니다.

코드가 노출한 적재 CP-SAT은 주어진 경로의 정확한 적재 feasibility 검사에 활용할 수 있지만 극점 패킹 휴리스틱은 공개 소스에 포함되지 않는다는 README 명시가 있다. 그러므로 완전한 논문 알고리즘·시간 결과를 그대로 재현한다고 보장할 수 없다. 코드의 상업 플랫폼 구현과 연구 코드도 다르다는 저자 주의가 있다. https://github.com/felicze/3l-cvrp .

특히 이 논문은 지지면 제약이 활성인 조건에서 화물을 추가했을 때 이전의 불가능한 적재가 가능해지는 경우(증분 실행가능성)를 연구했다. https://doi.org/10.1016/j.ejor.2025.10.010 . 이 결과는 TAKT에서 적재 상태의 부분집합/상위집합을 단순히 단조라고 가정해 cache/pruning하는 위험과 직결된다. 예컨대 지지 화물을 하역하면 상부 적재물이 지지율 한계 미달이 될 수 있다. 이는 테스트 가설이며 논문이 TAKT의 구체적 상태를 검증했다는 뜻은 아니다.

검산식(제안): 상자 i의 밑면 B_i [m²], 바닥 또는 해당 높이의 지지 면적 합집합 S_i [m²]에 대해

$$
r_i^\mathrm{sup}=\frac{\operatorname{area}(B_i\cap S_i)}{\operatorname{area}(B_i)},\qquad
r_i^\mathrm{sup}\ge r_{i,\min}.
$$

여기서 면적의 합집합을 사용해 중복 면적을 더하지 않는다. 임계값은 원 인스턴스 variant에서 읽으며 임의의 공통 수치로 대체하지 않는다. 겹침 금지, 허용 회전, 파손성, LIFO, 지지율의 활성 플래그가 달라진 해는 서로 다른 variant로 보관한다. 축하중, 실제 도크, 복합 PDP 및 운전자 법규까지 이 코드가 직접 검증한다는 증거는 not found.

### 4.3 별도 해와 불확실성 표 L6

Douglas Nascimento, Franklina Toledo, Leandro Coelho (2026), Detailed results and solutions for the 3L-CVRP, Mendeley Data V3, 2026-04-15, https://doi.org/10.17632/zgpr62n6gj.3 ; https://data.mendeley.com/datasets/zgpr62n6gj/3 . CC BY 4.0. 메타데이터에는 Gendreau 2006, Küçük & Yildiz 2022, Moura & Oliveira 2009 기반 결과, 경로와 3차원 상자 배치, 목적값, Gurobi 하한, 미판정 해 수 및 최선 미판정값, 최적성 gap, 초 단위 실행시간이 명시된다. 검색 색인 파일 크기는 627/614/633 KB의 ZIP 세 개를 표시하지만 열린 본문에서는 파일 목록을 확인하지 못했다. 실제 버전별 ZIP의 파일 수·byte/hash: not found. 관련 Benders 논문의 출판처/서지는 데이터 레코드에서 완전히 확인되지 않아 not found로 둔다.

이 자료는 또 하나의 배치 증명과 bounds 비교를 제공한다. 우리 측에서는 다음의 solver 표준 결과를 분리한다.

- FEASIBLE: 정차별 검사를 통과하는 witness를 제공.
- OPTIMAL: 동일 목적·variant·입력의 하한=상한(설정 tolerance 내).
- INFEASIBLE: 독립 모델로 해당 후보가 불가능하다는 증명.
- UNKNOWN: 시간 제한, 미판정, 입력 오류 등으로 증명 없음.

최소화의 LB/UB와 최대화의 LB/UB 방향을 섞지 않는다. 이 상태 정의는 본 연구 제안이며 자료가 제공하는 미판정 결과를 무시하지 않기 위한 것이다. 특히 heuristic이 못 찾은 적재를 불가능으로 판정하면 F가 부당하게 커진다.

### 4.4 실제 집하·배송 3L-PDP L7 및 추가 후보

Dirk Männel, Andreas Bortfeldt (2016), European Journal of Operational Research 254(3), 840–858, https://doi.org/10.1016/j.ejor.2016.04.016 ; 저자 기관의 다운로드 페이지 https://www.mansci.ovgu.de/en/-richtung-desc-sortierung-type-p-532.html . 공개 안내에 54개 인스턴스와 3L-PDP 데이터 파일, 재적재 금지에 대한 서로 다른 variant가 제시된다. 2018 후속 연구 https://doi.org/10.1016/j.ejor.2017.05.034 (EJOR 264(1),119–137) 역시 54개 인스턴스를 사용한다. 다운로드 링크는 저자 페이지의 3L-PDP-instances. 라이선스·압축 byte 크기·각 상태의 위치 해와 checker 전체: not found. ZIP의 실제 다운로드 및 내부 구조는 본 조사 미수행. 링크는 보존하되 재배포 전에 권리와 무결성을 확인한다.

추가로 https://github.com/celiomesquita/3L_PDP_public 의 공개 검색 색인 README에는 all-states sequential packing을 위한 Julia 재현 패키지, 원 M&B 54개 및 hetero 변형 54개, 통제 panel, solver/oracle, manifest와 실행 script가 소개된다. 다만 원 페이지 및 docs 재열기가 캐시 오류로 실패했다. 저자 정식 서지·논문 출판처·라이선스·내용의 실제 접근·실행 모두 not found. **미검증 후보**로만 등록하고 D0 확인 자산과 동일 등급으로 사용하지 않는다. 추후 실제로 확인된다면 원 상태와 매 정차 후 모든 상태를 검증하는 도구 후보로 평가한다.

추가 자료 Leloup, Paquay, Pironet, Oliveira (2024), Mendeley Data V1, 3L-SPVRP-TW: instances and results, https://doi.org/10.17632/y9rf4nj7rd.1 ; https://data.mendeley.com/datasets/y9rf4nj7rd/1 . 검색 색인에 따르면 Krebs 기반에 벨기에 사업자 설문 특성을 더한 240 인스턴스와 결과를 제공한다. 원 페이지 재열기 실패로 라이선스·파일 크기 및 전체 데이터 확인은 not found. 따라서 확보 대기 후보로 둔다. 설문 기반 합성 특징과 실제 운영 트레이스를 구별하며 split pickup은 기존 TAKT에서 허용될 때만 사용한다.

## 5. 시간·위치·운전자 및 분리 자산 벤치마크

| ID/자료 (저자·연도·발행처) | 획득/크기/라이선스 | 검증 가능 / 불가능 및 결함 |
|---|---|---|
| L8 Li & Lim (2001), IEEE ICTAI, https://doi.org/10.1109/ICTAI.2001.974461 ; SINTEF TOP(2008) | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ 에 ZIP과 best-known: 약 100/200/400/600/800/1000 task; 각각 56/60/60/60/60/58개, 총 354개(직접 합산). 데이터 라이선스 및 byte not found | 집하·배송 쌍, 차량 동일성, 시간창 및 순서. 알려진 결함: 원 1000-task의 LRC2_10_8·LRC2_10_9 누락. 100 task는 약 100개 pickup 또는 delivery 정차이지 100개 요청 쌍 아님. SINTEF의 차량수→거리 사전식 목적과 정수·거리 단일 목적 결과 직접 비교 불가. 3D/도크/운전자/트레일러 미검증 |
| L9 Asvin Goel (2009), Transportation Science 43(1),17–26, https://doi.org/10.1287/trsc.1070.0226 | 연구자 https://www.telematique.eu/research/downloads/ 의 VRTDSP_Instances.zip; Solomon 변형; 시간 분 단위, 이동시간은 유클리드 거리의 소수부 절삭, 거리는 시간/12. 인스턴스 수·byte·라이선스 not found | 운전·근무시간과 시간창. 2010 논문 Truck Driver Scheduling in the European Union, Transportation Science 44(4),429–441, https://doi.org/10.1287/trsc.1100.0330 의 Erratum.pdf도 같은 다운로드 페이지에 존재. 오류의 구체 내용은 not found(본문 미확인), 그대로 무시하지 않고 판본 고정. 실제 최신 법령·한국/미국/일본 규정 검증은 별도. 화물/트레일러 3D 불가 |
| L10 Chao(2002) 원 TTRP를 재사용한 Villegas, Prins, Prodhon, Medaglia, Velasco(2011), Computers & Operations Research 38, 1319–1334, https://doi.org/10.1016/j.cor.2010.11.011 | 연구자 https://juangvillegas.com/download/ 의 TTRP test bed 링크(외부 기관 dspace); 인스턴스 수·byte·라이선스, 실제 ZIP 접근 not found | 트럭/트레일러 결합, 분리 자원의 위치 및 접근성. 독립된 견인차가 트레일러 없이 화물을 운반할 수 있다고 해석 금지. 실제 세미트레일러, 운전시간 및 적재 내부 상태의 직접 검증 not found |
| L11 Villegas, Prins, Prodhon, Medaglia, Velasco (2010), Engineering Applications of Artificial Intelligence 23(5),780–794, https://doi.org/10.1016/j.engappai.2010.01.013 | https://juangvillegas.com/download/ 의 STTRPSD Dropbox 링크, 32개 인스턴스. byte·라이선스·ZIP 직접 확인 not found | 한 트럭과 트레일러 및 위성 거점의 분리/재결합, 잘못된 위치에서의 결합 금지 테스트 발상. 동적 fleet와 법적 잔여시간/화물 지지율·공장 BOM 검증 불가 |

위의 획득/결함 정보는 각 행의 연구자 또는 기관 페이지에서 확인. Rothenbächer, Drexl, Irnich (2018), Transportation Science 52(5),1174–1190, https://doi.org/10.1287/trsc.2017.0765 의 공개 부록 안내도 확인했으나 시간창 TTRPTW의 독립 ZIP·라이선스·전체 정답지는 not found. 같은 물류 모델이라도 차량이 자기 화물 적재함을 갖는 truck-trailer와 화물 적재함이 없는 tractor/semitrailer의 차이를 명시해야 한다.

법정 창의 변환 테스트 예(제안): Goel 벤치마크의 분을 TAKT 30초 틱으로 변환할 때 T_tick=2 T_min. 이동시간의 절삭을 원 데이터 규칙대로 먼저 수행한 뒤 변환한다. 모든 시험에서 원 자료의 시간축과 게임의 운전 법규 설정을 섞지 않는다. 기존 판의 법규를 바꾸지 않고 독립 시나리오에 원 벤치마크 법규 판본을 선언한다. 법령 원문 참조: https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en ; 원 논문과 저자 자료: https://www.telematique.eu/research/downloads/ . 예외 운전·휴식 조건까지 반영된 최신 각국용 테스트 인스턴스: not found.

## 6. 대회 및 동적 수요 공개 자료

### 6.1 EURO Meets NeurIPS 2022 VRP L12

Wouter Kool, Laurens Bliek, Danilo Numeroso, Robbert Reijnen, Reza Refaei Afshar, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Eduardo Uchoa, Thibaut Vidal, Joaquim Gromicho (2022), EURO Meets NeurIPS Vehicle Routing Competition, 공식 규칙/대회. https://ortec.github.io/euro-neurips-vrp-2022/ ; https://euro-neurips-vrp-2022.challenges.ortec.com/ . 실제 도로 시간 행렬을 쓰는 200–1,000 고객 규모, 시간창과 서비스시간, 동적 설정의 1시간 epoch. 목적은 대기시간을 제외한 순수 운전시간으로 표현한 거리 최소화이며 실질적으로 fleet 수 제약/목적은 없다고 설명한다. 따라서 고정 차량수 TAKT에 대회의 순위/점수를 직접 적용하지 않는다.

획득: https://github.com/ortec/euro-neurips-vrp-2022-quickstart 에 baseline, controller, 인스턴스 및 결과. 코드 MIT, 데이터 CC BY-NC 4.0으로 명시(영리 게임에 포함할 수 있다고 가정 금지). 인스턴스 총수·전체 byte·원 데이터의 공개 경계는 not found. 동적 실험 controller와 static HGS를 분리한다. 후속 팀 코드 예: van Doorn, Lan, Pentinga, Wouda 등 OptiML 대회 기여 https://github.com/N-Wouda/Euro-NeurIPS-2022 ; controller.py 및 benchmark_dynamic.py와 특정 458 고객 인스턴스 실행 예제가 공개. 팀 코드의 라이선스 및 크기 별도 확인 not found.

이 자산은 도로 방향성·비유클리드 이동시간과 온라인 공개/연기 의사결정의 재현 포맷을 검증할 수 있다. LIFO, 정차마다 3D 배치, 트레일러 결합, 운전자 법정 잔여시간, 실제 제조 장부를 제공하는 증거는 not found. 원 대회는 동적 주문을 모두 사전에 아는 정적 실행과 구별한다. 동적 arm에 미래 주문을 노출시키면 비교 실패라는 자체 음성 대조를 설계할 수 있다. https://ortec.github.io/euro-neurips-vrp-2022/ .

### 6.2 Jeong & Chae 2024 L13

Dongjin Jeong, Junjae Chae (2024), Problem data for Dynamic Pickup and Delivery Problem (DPDP), Mendeley Data V1, 2024-08-06, https://doi.org/10.17632/5h526jk8j9.1 ; https://data.mendeley.com/datasets/5h526jk8j9/1 . CC BY 4.0, van Lon & Holvoet(2015) 데이터를 변형, Timely ratio/Dynamism/Rep 폴더, replication마다 JSON 주문 360개. 각 JSON은 currOrder, vehicleList, prevOrderList, vehicleScheduleList, vehicleLocation 등의 필드를 설명하며 저자 안내는 currOrder를 연구에 사용하라고 한다. replication 수/총 byte/원자료 권리 및 검증 코드: not found.

공개 요청 시간 간격과 정확 도착(timely) 대 기한 이내(within) 수요 조성에 대한 스트레스 테스트 후보. 기존 차량 일정·위치를 대조/실험 양팔에 외부 고정하면 정책이 만들어야 할 내생 상태를 재사용하는 잘못된 비교가 될 수 있다. 원 주문만 재생하는 것이 이 목적의 권고이다. 실제 자동차 공급망에서 요청 유형의 발생 확률을 추정하는 자료로 일반화하지 않는다.

### 6.3 도구 L14 및 다른 대회

Google OR-Tools, 공식 소프트웨어 저장소 https://github.com/google/or-tools (Apache-2.0), 배차·CP-SAT, C++ 및 Python/C#/Java wrapper. pickup/delivery 예제 https://developers.google.com/optimization/routing/pickup_delivery 는 같은 차량 및 pickup 선행을 명시하는 모델을 제공한다. 코드/설치와 예제는 공개. 전체 소스 크기/현 바이너리 크기 및 특정 버전 버그: not found. 독립 오라클로 사용할 때 CP-SAT 또는 작은 완전 열거를 별도로 구현하며 Routing heuristic 결과 자체를 최적성 증명으로 보지 않는다. 3D, 법정시간 및 자산 동기화가 자동 적용된다는 증거도 not found.

DIMACS 12th Implementation Challenge 공식 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing 는 CVRP, VRPTW, Inventory Routing 등 여러 문제군을 열거한다. 이 사이트는 공개 benchmark 후보 목록과 대회 비교 규칙 참고처로 쓰되 이번 질문의 통합 3L-PDP+법정 운전+견인차/트레일러 데이터가 제공되는지, 특정 패키지의 byte/라이선스·checker의 범위: not found. 따라서 별도 실행 가능한 L15 자산으로 과대평가하지 않는다.

## 7. 공개 자산 조합과 제약 커버리지

다음 표는 자료의 명시 범위를 바탕으로 한 본 보고서의 커버리지 판정이다. ○=해당 측면을 직접 테스트할 후보, △=부분 또는 어댑터/별도 검증기 필요, —=자료에서 확인되지 않음. 통과를 주장하는 표가 아니다.

| 자료 | 동적 공개 | 집하→납품/정차 | 위치/시간창 | 도크 경쟁 | 운전·휴식 | 3D/축하중 | 견인/트레일러 분리 | 독립 결과·오라클 |
|---|---|---|---|---|---|---|---|---|
| G1/G2 GPU | △ | — | — | — | — | — | — | ○ 캐시 |
| L1 ICAPS | ○ | ○ | ○ 이동/납기 | ○ | — | △ 스택/용량 | — | ○ checker |
| L3 축하중 | — | △ 배송 | △ | — | — | ○ 축하중 | △ 제원 | △ |
| L4 OVGU | — | △ 배송 | ○ | — | — | ○ | △ | △ |
| L5 Tamke | — | △ 배송 | △ | — | — | ○ 3D | — | ○ CP-SAT/해 |
| L6 Nascimento | — | △ 배송 | △ | — | — | ○ 3D | — | ○ 해/상하한 |
| L7 3L-PDP | — | ○ | △ | — | — | ○ 3D | — | △ |
| L8 Li–Lim | — | ○ | ○ | — | — | — | — | ○ best-known |
| L9 VRTDSP | — | △ | ○ | — | ○ | — | — | △ |
| L10/L11 TTRP | — | △ | △ | — | — | △ 용량 | ○ 모델 범위 | △ |
| L12 EURO | ○ | △ 배송 | ○ | — | — | — | — | ○ controller |
| L13 DPDP | ○ | ○ | △ | — | — | — | — | △ 입력 |
| L14 OR-Tools | △ 사용자 모델 | ○ 예제 | ○ 모델링 | △ | △ | △ | △ | ○ 조건부 정확 오라클 |

출처 매핑: G1/G2 https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md ; L1 https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; L3/L4 https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.24352/UB.OVGU-2020-139 ; L5/L6 https://github.com/felicze/3l-cvrp ; https://doi.org/10.17632/zgpr62n6gj.3 ; L7 https://www.mansci.ovgu.de/en/-richtung-desc-sortierung-type-p-532.html ; L8/L9 https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://www.telematique.eu/research/downloads/ ; L10/L11 https://juangvillegas.com/download/ ; L12 https://ortec.github.io/euro-neurips-vrp-2022/ ; L13 https://doi.org/10.17632/5h526jk8j9.1 ; L14 https://github.com/google/or-tools .

어느 행도 모든 열을 만족하지 않는다. 공개 통합 정답지가 없다는 것은 제안한 F가 실패했다는 뜻이 아니며 검증 책임이 자체 엔진에 있다는 뜻이다. 데이터별 시간·거리·가중치·차량 모델을 통일한다는 명목으로 원본을 수정하지 않는다. 원본과 adapter 파생본을 각각 고정하고, 특정 제약 제거는 relaxation ID를 부여한다.

## 8. TAKT용 truck-window equivalent: 원본 보존과 정답 패키지

이 절은 신규 재현 설계 제안이다. 기본 수식·상태는 기존 X004 원문에 맞춘다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md . 형식의 근거는 GPU CSV/expected_results와 ICAPS JSON/checker/controller이다: https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

### 8.1 재현 디렉터리 계약

    X004-benchmark/
      source_manifest.json
      sources/                   # 라이선스 확인 후 원본, 아니면 URL+hash
      adapters/                  # 원 단위→내부 단위, variant 명시
      exogenous/
        orders.csv
        road_time.csv
        shocks.csv
      states/
        tractors.csv
        drivers.csv
        trailers.csv
        cargo.csv
        docks.csv
        events.csv
      decisions/
        windows.csv
        candidates.csv
        candidate_window_matrix.csv
      oracle/
        witness_stops.csv
        witness_load_poses.csv
        witness_assets.csv
        expected.jsonl
      runs/
        policy_config.json
        decisions.jsonl
        ledger.csv
        service.csv
      expected_results/
        cases.csv
        paired_seed_metrics.csv
      README.md

source_manifest는 URL, authors, publication_year, venue, license_code, license_data, retrieval_date, upstream_commit 또는 dataset_version, raw_sha256, parser_version, instance_id, units, constraints_enabled, objective_definition, rounding_rule, known_defects를 저장한다. 데이터 원본을 수정하지 않고 adapter에서 null/단위/범위를 명시한다. 권리 미확인 또는 NC 자료는 배포 디렉터리에 섞지 않는다. 자체 합성 사례는 별도의 명시된 라이선스를 운영자가 결정한다.

| 정규 테이블 | 핵심 필드(제안) | 제약/오라클 |
|---|---|---|
| tractors.csv | tractor_id, current_node, edge_remaining_ticks, ready_tick, driver_id, coupled_trailer_id, compatible_types | 동일 동력차의 중복 점유 금지 |
| drivers.csv | driver_id, activity_tick, drive_since_break, daily/weekly/fortnightly_drive, rest_due, rule_profile | 운전자 고유 원장, 휴식/근무의 전이 |
| trailers.csv | trailer_id, node, coupling, tare, payload_kg, volume_m3, slot_count, axle_geometry, limits, allowed_types | 자산 위치·결합 및 질량·형상 한계 |
| cargo.csv | load_id, order_id, part_id, release_tick, pickup, delivery, hard_windows, soft_due, mass_kg, box_dims_m, orientation, compatibility, splittable | 물리 단위와 작업 지시 분리 |
| events.csv | event_id, tick, order_within_tick, entity_id, event_type, before_hash, after_hash | 매 정차·하역·적재·결합·휴식 후 상태 재생 |
| windows.csv | as_of_tick, decision_id, window_id, tractor_id, a_tick, b_tick, initial_node, terminal_commitment, legal_state_hash | 최대 연속 자유구간의 합, 중복 없음 |
| candidate_window_matrix.csv | decision_id, arm, action_id, window_id, probe_id, p_m, I, fail_mask, solver_status, solver_ms | 0/1/unknown, 요청 ID 중복 없음 |
| witness_stops/load_poses/assets | oracle_id, stop_seq, arrival/start/end, unload/load IDs, box positions/orientation, axle_reaction, driver/activity, resource intervals | solver가 가능이라고 하면 재검증 가능한 증인 제공 |
| paired_seed_metrics.csv | board, seed, arm, input_hash, constraint_hash, ledger_hash, completed, OTIF, costs, blocked, violation, tie_exposure | 독립 외부 비교, 결과 분모 일치 |

공장 위치는 실제 고객의 신원을 드러내지 않도록 익명화할 수 있지만 위치 연결성과 화물/트레일러 참조는 보존해야 한다. 외부 주문 생성 시각과 엔진의 내부 이벤트 발생 시각은 구별하고, 정책에 따라 바뀌는 내생 도크 대기·생산 정지·차량 위치는 외부 입력으로 고정하지 않는다. GPU 데이터의 creation/scheduled/deletion은 단지 이벤트 스키마 참고이고 배송 완료와 동치가 아니다.

### 8.2 정차별 검증기의 독립 산출물

모든 경로에서 각 정차 j의 직전·하역 직후·적재 직후·출발 상태를 출력한다. 집하/납품 시간창이 hard service start인지 finish인지, 소프트 작지 납기인지 선언한다. 다음은 검증 규약이며 기존 엔진 정책의 재정의가 아니다.

$$
t_j^{\mathrm{arr}}=t_{j-1}^{\mathrm{end}}+\tau_{j-1,j}+\rho_j,\quad
t_j^{\mathrm{start}}\ge\max(t_j^{\mathrm{arr}},e_j),\quad
t_j^{\mathrm{end}}=t_j^{\mathrm{start}}+b_j.
$$

단위 모두 틱. τ 이동, ρ 이동·서비스와 중복되지 않는 휴식/기타 활동, b 서비스, e earliest, l latest. 해당 hard start 조건에서는 t_start≤l. 도크 가능성 및 법규 상태는 자원 상태 전이로 검사한다. 적재 화물 집합 L_j=(L_{j-1}\setminus D_j)∪P_j (D_j 하역, P_j 집하) 및 각 차원 q의 합이 제한 이하인지 검사하고 기하 배치/축하중/지원 면적을 별도로 검증한다. 같은 ID 이중 배송·순서 역전·동일 자산 이중 예약은 실패.

공개 자료로부터 추출할 witness는 Li–Lim의 경로, ICAPS의 ordered item 리스트, Tamke/Nascimento의 배치 위치와 상태, OVGU의 제원/한도다. 각각의 원 자료 범위 근거: https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://github.com/felicze/3l-cvrp ; https://doi.org/10.17632/zgpr62n6gj.3 ; https://doi.org/10.24352/UB.OVGU-2021-023 .

검증 상태는 PASS/FAIL/UNKNOWN이며 FAIL에는 가능한 한 가장 이른 정차 seq, 불변식 ID, 관측값·한도·단위 및 원본 witness를 연결한다. 정답이 best-known인 경우 경로 타당성과 목적 최적성을 분리한다. solver timeout은 실패가 아니다.

## 9. 파편화 수식의 재현 계약과 데이터 기반 반증

기존 X004 수식에 맞춰 1차 지표는 견인차 자유시간의 수요 가중 부적합량이다. 결정 시각 t와 동일 horizon H, 확정된 점유/휴식/정비를 제외한 비중첩 자유구간 집합 W(s), c_w=b_w−a_w [견인차·틱], 알려진 미서비스 probe 요청 m∈M_t, α_m≥0을 정한다. 구간 w는 시작 위치, 남은 법정 운전시간 및 휴식 가능성, 종료 약속, 적재량과 배치, 호환 자산·도크·정차를 가진다.

$$
p_m=\frac{\alpha_m}{\sum_{i\in M_t}\alpha_i},\quad
I_{wm}(s)=\mathbf 1[\text{현재 알려진 요청 m의 완결 투어가 창 w에서 실행 가능}].
$$
$$
U(s)=\sum_wc_w,\quad
F(s)=\sum_wc_w\sum_mp_m(1-I_{wm}),\quad
F_{\mathrm{abs}}(s)=\sum_wc_w\mathbf1[\forall m:I_{wm}=0].
$$
$$
A(s)=U(s)-F(s),\quad\phi(s)=F(s)/U(s),\quad
\Delta F_a=F(s^a;M_t,H)-F(s;M_t,H).
$$

F, F_abs, U, A, ΔF 단위 견인차·틱, φ 무차원. s^a는 현재 시각을 진행시키지 않고 행동의 예약만 반영한 상태 투영. M_t 비거나 α 합 0이면 F/φ NA, U=0이면 F=0 및 φ=NA. M_t와 H를 행동 사이에 고정한다. 하나의 창에서 요청 가능한 경로가 여러 개여도 I=1을 한 번만 세며, 현재 후보 전체에 대한 값인지 검증해야 한다. 자유시간이더라도 현재 요청이 하나도 맞지 않는 F_abs와 단순 비가용 시간을 구별한다. F는 전체 빈시간이 아니라 요청 분포 대비 부적합한 자유시간의 기대량이며 구간 단위 이진 근사다. 여러 구간에 걸친 휴식을 포함하는 가능 투어는 별도 확장 오라클로 검사하고 표준 지표의 범위 제한을 명시한다. 원 GPU 지표 근거 https://www.usenix.org/system/files/atc23-weng.pdf ; 운송식 자체는 기존 X004 제안 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md .

unknown 판정이면 I^- =0, I^+=1로 놓고 F^- =Σ c p(1−I^+), F^+ =Σ c p(1−I^-)의 범위를 산출한다. 가능 또는 불가능이 증명된 I는 양쪽 동일하다. ΔF의 구간은 [F_after^-−F_before^+, F_after^+−F_before^-]. 불확실한 후보를 강제로 열등하다고 판정하지 말고 구간이 겹치면 기존 tie-break로 돌아가는 규약을 제안한다.

독립적으로 가능한 공동 서비스량은 다음 최대화 문제(제안):

$$
V(s)=\max_{x}\sum_i u_i\sum_r A_{ir}x_r,\quad
\sum_r A_{ir}x_r\le1,\quad
\sum_r B_{kr}x_r\le C_k,\quad x_r\in\{0,1\}.
$$

r은 완결 feasible duty/경로, A_ir는 요청 i 포함 여부, B_kr는 자원-틱 k 사용량, C_k는 허용량, u_i=1이면 가중 건수=건. 위치 및 자산의 연쇄를 완전 duty에 포함한다. 최적성 증명 없는 제한 탐색이면 V_L≤V≤V_U 기록. 동일 총량에서 경계를 완화한 pooled 상계 V_pool은 독립 진단일 뿐 실제 운송 정책이 아니다. V_pool−V [건]은 경계로 놓친 공동 기회의 상계 차이, D−V_pool [건]은 해당 완화에서도 부족한 수요. F와 V는 단위·의미가 다르다. 독립 계산 도구 근거 https://github.com/google/or-tools ; 경로 기반 모형 근거 https://doi.org/10.1287/trsc.2017.0765 .

점수 비교는 기존 S_0를 교체하지 않는다.

| 기준 | 단위·분모 | benchmark에서 계산 |
|---|---|---|
| 이동 거리 | 추가 km | 원 행렬 거리/원 단위, adapter가 명시 |
| 점유시간 | 추가 견인차·틱 | 주행+취급+점유 대기 등 동일 정의 |
| pure packing | 잔여 kg 또는 m³/한도, 각각 무차원; 필요시 고정 가중치 합 | 적재량/차량 한도, 안전은 별도 필수 |
| ΔF | 견인차·틱 | 동일 시간·동일 probe, U 및 A와 함께 |
| V | 완료 가능한 요청 건수 | 독립 경로 완전 열거 또는 CP-SAT bound |

가동률 O/(N×T)는 점유 견인차·틱 O를 전체 N대×관측 T틱으로 나눈 무차원 값. 화물 활용률은 예를 들어 Σ 적재kg·km / Σ 가능kg·km. 공간과 시간은 합쳐 한 단위로 만들지 않는다. 트레일러별 적재 여유 c_hk^r=(C_h^r−Q_hk^r)_+, r은 kg/m³/슬롯, k 틱, 별도 F_load^r=Σ_hk c_hk^r Σ_m p_m(1−J_hkm), J는 전체 정차의 삽입 feasibility. 단위 kg·틱 등. 연결된 트레일러 수를 더해 견인차 총 시간을 중복 합산하지 않는다.

GPU 가정이 깨지는 조건은 실험 변수로 전환한다. 고정 노드→이동 위치, 분할 가능한 공유→불가분 동력차/운전자/화물, 순간 자원 할당→순서가 있는 전 구간 점유, 노드 내부 독립→도크·자산 경쟁, 고정 분포→시간에 따른 공개 수요, 배정량 증가→하역/휴식으로 회복되는 가용량. 각각의 실제 테스트 기반은 G1/G2의 가공 workload, L1의 동적 공개/도크/스택, L3–L7의 적재 및 L9–L11의 일정·동기화다. GPU 원 연구의 단일 요청 적합성으로 모든 공동 서비스를 보장하지 않는 이유는 기존 X004 제안의 독립 V를 별도로 계산해야 하기 때문이다.

### 9.1 동일 총량을 보존하는 정답 케이스

다음은 공개 데이터에서 보고된 값이 아니라 **자체 합성 테스트의 사전 명세 및 기대 정답**이다. 예제는 작은 완전 열거가 가능하도록 설계한다. 공개 자산에서 제약 유형·단위와 반례 설계 근거를 얻고, 원 자료의 수치로 오인하지 않도록 synthetic 플래그를 둔다.

| ID | 동일한 총량/고정 조건 | 상태 A와 B의 차이 | 기대 독립 결과 |
|---|---|---|---|
| C-TIME | 두 차량, 자유시간 합 120틱, 요청 1개에 90틱 연속 필요 | A=60+60, B=100+20; 동일 총 점유시간, 위치/하중 동일 | A V=0, F=120; B V=1, F=20 |
| C-LOC | 차량 2대 각 60틱 자유, 동일 적재 여유/요청/거리 행렬 | 두 적합 차량이 요청 집하 노드 도달 가능 vs 모두 시간창까지 도달 불가 | V 차이; 위치를 무시한 packing은 동일 |
| C-LEGAL | 자유 계획시간 동일, 적재/위치 동일 | 남은 연속·일일운전 예산 및 휴식 가능성의 분포만 다름 | 원 법규 적용 시 legal witness가 존재하는 쪽만 feasible |
| C-TRAILER | 동일 견인차 수·적재함 총량, 같은 화물 | 적합 트레일러가 견인차와 같은 노드/가용 시각 vs 분리된 노드·시간 | 결합 없는 허구 경로를 거부 |
| C-CARGO | 동일 kg/m³/차량, 같은 정차열 | 접근 가능한 화물 배열 vs LIFO/지지 위반 배열, 재적재 금지 | kg/m³ 점수 동일, 정차별 물리 witness 차이 |
| C-AXLE | 같은 총중량·치수의 차량과 화물 | 중심 위치를 바꿔 총중량 동일이나 하역 후 축 상한 초과 발생 | 초기와 모든 정차 상태 재검증, 위반 첫 정차 기록 |
| C-DOCK | 동일 차량·도크 수·서비스시간 | 동시에 점유되는 예약 vs 충돌 없는 시간 이동 | 각각 가능인 요청이 공동으로 불가능할 수 있어 V 차이 |
| C-TIE | 두 동등 길이/점수의 현재 운송 후보, 이후 요청 Y는 한 자산만 호환 | 유일 적합 자산을 현재 쓰거나 다른 자산 사용 | 유일 적합 자산 보존 시 Y feasible; F·V 순위 일치 |
| C-NONMONO | 고정 적재 규칙 | 지지 화물 추가/하역, 증분 가능성 변동 | 단조 prune 오류 검출, 모든 상태 검사 |
| C-UNKNOWN | 입력 동일, 일부 검증기 제한만 변경 | 시간 제한으로 증명이 없거나 독립 증인이 있음 | UNKNOWN≠FAIL, F 구간 포함 및 fallback |
| C-NODEMAND | 같은 자유시간, 현재 후보 없음 | F 계산 시 수요 분모=0 | NA, 빈시간을 파편화라고 잘못 분류 금지 |
| C-OVERLAP | 동일 창에 각각 가능인 요청 2개 | 한 자산-틱에 둘이 충돌 | 개별 I=1이어도 V=1; F와 공동 서비스의 차이 검증 |

C-TIME 수치는 정의로 직접 계산했다. 두 상태에서 총 fleet 용량과 현재 요청을 보존하지만 다른 이미 확정된 약속이 창 길이의 분포를 만들었다고 가정한다. 동일한 실제 운행 이력을 만들었다는 주장이 아니다. C-LOC/LEGAL/TRAILER 등 구체 좌표·제원·시간의 최종 숫자는 엔진 입력과 단위 고정 후 독립 witness를 만들어 확정할 항목으로, 아직 not found. 각 케이스의 독립 실행 결과 또한 not found. 단위시험의 근거: L1 https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; L3 https://doi.org/10.24352/UB.OVGU-2021-023 ; L5 https://doi.org/10.1016/j.ejor.2025.10.010 ; L7 https://doi.org/10.1016/j.ejor.2016.04.016 ; L9 https://www.telematique.eu/research/downloads/ ; L10 https://juangvillegas.com/download/ .

추가로 동일한 시작 상태에서 단일 제약 그룹(위치·운전자·견인 연결·트레일러 적재·화물 순서·도크)만 가상 완화해 ΔV_g=V_relax(g)−V_full를 측정한다. 이는 [가중 건수]이며 해당 원인의 조건부 기여, 원인 간 상호작용으로 합산 불가. 완화는 진단 전용으로 법규 위반 운송을 실제 실행하지 않는다. 이 분리 계측을 사용하면 트레일러가 남았는데 견인차가 부족한지, 견인차가 남았는데 적합한 화물이 없는지 구분할 수 있다.

## 10. 외부 공개 benchmark 및 실제 판에서의 쌍 비교 계획

기존 X004 원문이 제시한 같은 점수의 진정한 동점 조건을 상속한다. 새로운 비용, 강제 fleet 증설, 주문 삭제, 미래 공개, 도크 확장, 법규 완화, 화물 분할 허용 등은 변경하지 않는다.

| 팔 | 정의 | 검증 |
|---|---|---|
| A0 | 기존 점수 S_0, 기존 동점 해소 | 봉인 baseline |
| A1 | A0+계측만 | A0의 사건·장부 hash 일치 |
| B1 | 같은 현재 요청과 서비스에 대해 기존 S_0 동점에만 최소 ΔF, 나머지는 기존 | 핵심 가설 |
| C-D/C-T/C-P | 동일 tie group에서 각각 거리/점유시간/pure packing | 대안 기회비용 설명 |
| O | 소규모 완전 열거 또는 독립 V oracle | 운영 팔이 아닌 진단 |
| R-dock, R-law 등 | 하나의 제약 완화, 별도 ID, 실제 정책 채택 금지 | 재현 오류에 대한 음성 대조 |

A0/B1은 candidate generator, hard filter, 계산 budget, 서비스 요구, 법규·외부 주문을 동일하게 사용한다. S_0 차이가 없는 후보에만 적용한다; near-tie ε>0 또는 F 가중합 λ의 실험은 신규 대안으로 등록한다. 예측 수요가 필요하면 과거 공개 자료를 학습군에만 사용한다. 실제 미래 외부 수요는 benchmark controller 또는 시뮬레이터에서 결정 시각까지 공개된 것만 사용한다.

1단계 D2: GPU cache의 단일 seed 및 workload 재현 → 전체 10회 반복과 부하 변형. 2단계 D3: L8의 순서/시간, L9의 법규, L3/L4/L5/L6/L7의 정차/배치, L10/L11의 동기화, L1의 도크·동적 배차를 독립 확인. 원 자료의 목적과 제약을 보존한다. 3단계: 합성 C-case를 전수 검사하고 V에 대한 F의 순위 설명력을 비교. 4단계 D4: Leipzig 및 나머지 판의 봉인 paired seed 평가. GPU 및 외부 benchmark 실행 결과, TAKT 실제 팔의 수치: not found.

독립 진단에서 같은 총 U와 용량의 상태 쌍에 대해 V_B>V_A일 때 F_B<F_A의 적중 여부와 순위 상관, 홀드아웃 요청의 실행가능성 예측을 비교한다. 단순히 F 계산에 사용한 I를 정답으로 재사용하지 않고 독립 oracle 또는 뒤이어 공개되는 홀드아웃의 서비스 결과를 사용한다. 미래 정보를 배차 때 읽지 않는다. 일차 검증 지표 예:

$$
\mathrm{RankAcc}=\frac{\sum_{j\in P}\mathbf1[(F_{Aj}-F_{Bj})(V_{Bj}-V_{Aj})>0]}{|P|}.
$$

P는 V 차이가 0이 아닌 독립 통제 상태 쌍, 단위 비율. F 동점은 이 정의에서 적중이 아니다. F, U가 다를 때는 ΔU, A 및 거리/시간/패킹을 통제한다. P=∅이면 NA. 동률을 제외하는 방식으로 성능을 과대평가하지 않는다.

### 10.1 장부와 정시율 — 기존 계약을 바꾸지 않음

내부 기존 정의(공개 URL not found, 기존 원문 참조 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md ):

$$
C_{\mathrm{stop}}=\sum_{p,t<H_{\rm run}}c_p I_p(t),\quad
C_{\mathrm{late}}=\sum_{i:\mathrm{closed\ in\ run}} r_i q_i\max(0,c_i-d_i).
$$
$$
C_{\mathrm{total}}=C_{\mathrm{stop}}+C_{\mathrm{late}}+C_{\mathrm{truck}}+C_{\mathrm{inventory}}+C_{\mathrm{other}}.
$$

c_p [비용/틱], I_p(t) 기존 정지 조건 0/1, r_i [비용/(틱·수량)], q_i 수량, c_i 닫힌 틱, d_i 납기 틱. truck/other는 임금·연료·감가 등 기존 분류대로 합산. F는 비용 장부에 더하지 않는다.

$$
OTIF=\frac{\#\{i\in D:\mathrm{closed}_i\land c_i\le d_i\}}{|D|},\qquad D=\{i:d_i\ \mathrm{falls\ inside\ run}\}.
$$

분모는 판 내부 납기 작지, 분자 정시 닫힘 작지. 경계·빈 분모 처리 기존 계약 동결. 외부 DPDP 대회가 거리·지각의 가중합이나 모든 주문 완료까지를 사용해도 TAKT 장부와 혼합하지 않는다. 종료 시 열린 작지에 지각 비용이 없을 수 있는 내부 문제를 숨기지 않고 열린 due-cohort 건수 및 Σ_open q_i (H_run−d_i)_+ [수량·틱]를 보조계측한다. 기존 장부의 비용을 변경하지 않는다.

### 10.2 동일 seed와 재현성의 통계

seed별 외부 입력 로그/hash가 동일해야 한다. 단순히 seed 숫자가 같아도 사건 순서에 따라 RNG 호출이 달라질 수 있으므로 외부 주문·충격을 event ID별 재생하거나 독립 스트림을 동결한다. 근거: Glasserman, Yao (1992), Management Science 38(6),884–908, https://doi.org/10.1287/mnsc.38.6.884 . 정책이 만들어 내는 차량 이동·내생 도크 대기·공정 소비는 동일하게 강제하지 않는다.

$$
D_i=Y_{B1,i}-Y_{A0,i},\quad
\bar D=\frac1n\sum_i D_i,\quad
s_D^2=\frac1{n-1}\sum_i(D_i-\bar D)^2,\quad
CI_{95\%}=\bar D\pm t_{n-1,0.975}s_D/\sqrt n.
$$

독립 seed pair n, D_i 지표의 동일 단위(OTIF는 퍼센트포인트), t 임계값. 비용 상대 변화는 (C_B−C_A)/C_A(C_A>0). 단순 benchmark 내의 고객/결정 사건을 독립 시드로 세지 않는다. 원 GPU의 10회 반복이나 공개 ICAPS 인스턴스 수가 TAKT 통계 검정력을 보장하지 않는다. pilot 짝차이 분산과 운영자가 확정한 실질 최소 효과·판정 계약으로 홀드아웃 n을 정한다. 샘플 수/실질 한계의 프로젝트 공식 값은 not found. 전체 trial 및 후보 평가시간·동점 노출·fallback 비율을 보관한다.

### 10.3 반증·채택 판정

- F가 통제 상태/독립 V/홀드아웃 서비스에 대해 거리·점유시간·packing 대비 추가 예측력이 없거나 일관되게 역순이면 F 가설을 기각한다.
- ΔF가 낮아졌지만 ΔU가 감소하여 빈 창을 소비한 것뿐인지 확인한다(ΔF=ΔU−ΔA).
- 고정 fleet에서 충분한 동점 노출·충분한 검정력으로 실제 납품·작지 서비스 개선이 실질 한계에 미달한다는 정밀한 결과가 나오면 정책 가설을 기각한다. 넓은 구간은 보류, 동점 미발생은 무노출로 판정한다.
- 기존 비용·OTIF 판정 계약 미충족, 새 위반/새 차단 작지, 외부 수요·법규·도크·장부 hash 변경 시 채택 금지. 새 제약이 생기는 실험을 몰래 비교하지 않는다. L2 재현 비판이 그 위험의 구체적 외부 사례다: https://doi.org/10.1007/s12293-025-00462-6 .
- GPU 논문 성능 수치를 외삽하여 채택하거나 F 자체의 감소만으로 성공 판정하지 않는다.

## 11. 확보 순서 및 알려진 공백

이번 조사에서 권리·규모·README·공개 정답 확인을 우선했다. 아래 순서는 제안이다.

1. G1/G2 원본 커밋 및 expected_results를 고정하고 데이터 권리 확인. 원 아티팩트 2노드 smoke 및 단일 cached seed의 분모 재현.
2. L1 원 DPDP 64개에서 작은 사례 먼저 실행. L2의 도크 완화·기술 제한 patch는 분리된 음성 대조로 실행.
3. OVGU L3/L4 CC 데이터와 L6 V3 결과를 내려받아 해시·schema와 축하중/배치 witness를 고정. L5 정확 적재 CP-SAT 부분과 자체 verifier 교차시험. Gurobi 의존성이나 비공개 휴리스틱으로 완전 재현 불가하면 범위 축소.
4. L7/8/9/10/11의 권리 확인 및 원 인스턴스/해의 다운로드. 접근 불가 자료는 링크와 결함만 보관하고 자체 합성 정답으로 대체했음을 표시.
5. 동적 L12/L13의 라이선스 구분, train/holdout 시각 분리, 미래 공개 차단. TAKT에서 독립 동점 실험.

[not found 요약] 통합 OEM 트레이스, 공개 데이터로 검증된 TAKT 트럭 FGD 개선값, 원 trace/ZIP의 실측 byte/hash(기관 메타데이터에 나온 값 제외), 정차마다 모든 물리·법규·연결 상태를 포함하는 독립 gold truth, 최신 전 지역 법규 및 트레일러별 실차 인증 하중, 적정 λ/H/시간 제한, 실제 게임의 계산 성능, 실제 D2–D4 실행 결과. 일부 자료 원 페이지 캐시 오류 및 라이선스 불명은 해당 항목에 기록했다. 이 보고서는 자료의 존재와 테스트 설계를 제시하며 실제 배차·장부·물리 제약 코드의 수정이나 정책 채택을 요청하지 않는다.

## 12. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것

| 우리 사례에서 바꾸는 것 | 출처 URL |
|---|---|
| FGD는 원 trace와 캐시 결과를 재현할 때만 원 성능 주장; 트럭 기대 개선율로 사용 금지 | https://www.usenix.org/system/files/atc23-weng.pdf ; https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md |
| 동적 제조물류의 공개 기준판을 ICAPS DPDP로 추가하고 도크·LIFO·분할 규칙·공개시각을 동결 | https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://doi.org/10.1007/s12293-025-00462-6 |
| 실제 제원 기반 축하중과 3D 적재 입력을 독립 데이터로 확보, 각 정차 후 재검사 | https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.24352/UB.OVGU-2020-139 ; https://doi.org/10.1016/j.ejtl.2021.100043 |
| 해/배치 witness·상하한·unknown을 보관하고 지지율의 비단조성을 회귀시험 | https://github.com/felicze/3l-cvrp ; https://doi.org/10.1016/j.ejor.2025.10.010 ; https://doi.org/10.17632/zgpr62n6gj.3 ; https://www.mansci.ovgu.de/en/-richtung-desc-sortierung-type-p-532.html |
| 집하/배송·운전자·트레일러 분리 검증기를 각기 다른 데이터로 교차검증, 원 자료의 누락과 법규 판본 명시 | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://www.telematique.eu/research/downloads/ ; https://juangvillegas.com/download/ |
| 동적 요청의 재현 포맷·홀드아웃을 만들고 라이선스에 따른 데이터 재배포 통제 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://doi.org/10.17632/5h526jk8j9.1 |
| 독립 오라클 V로 같은 총량의 창 보존을 검증하고 기존 점수의 동점 해소만 비교; 기존 장부·법규·외부수요 유지, 서비스 개선 없으면 기각 | https://github.com/google/or-tools ; https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1007/s12293-025-00462-6 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md |

