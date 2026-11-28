---
id: Q01-webgpt-data
question_id: Q01
domain: logistics
source: webgpt-data
title: 차가 하차지에 머물 때 상하차 자리 혼잡 — 빈 복귀를 없애도 가용 차가 안 느는 이유
origin: 복귀 선택 실험(v1305) — 빈 복귀 점유 24.56%p 가 사라졌는데 가용 0대 틱은 90.35% → 90.16%, 상하차 자리 대기 약 1.7배
---
# Q01 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 빈 복귀 제거 이후 도크 혼잡: 공개 데이터·벤치마크·오픈소스 검증 보고서

조사 기준일: 2026-11-29 KST. 대상: TAKT 자동차 인바운드 물류판. 기존 일반 조사 webgpt.md를 GitHub master에서 읽었으며, 해당 보고서의 이론 및 산업 사례 서술을 되풀이하기보다 **다운로드 가능한 입력, 평가기, 재현 가능한 비교 정책, 공개 결과, 자료의 사용권 및 데이터 결함**을 중심으로 작성한다. 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q01/webgpt.md (읽은 blob SHA ce9cdfde0c37a792308dacacc843ec7043b3416f).

## 0. 요약 및 증거 수준

가장 큰 발견은 ICAPS 2021 Huawei Dynamic Pickup and Delivery Problem(DPDP) 벤치마크이다. 공장 간 동적 운송, 공장별 유한 도크, FCFS 대기, 주문의 공개 시각·납기, 차량 위치 및 적재 상태를 포함한 Python/SimPy 평가기가 있다. 더 중요한 것은 후속 연구 Horváth & Kis(2025)가 원래 6개 도크를 100개로 바꾸어 동일 공개 알고리즘을 재실행하고, 도크 제약을 누락한 선행 연구와 결과가 일치하는 것을 확인했다는 점이다. 원 논문에 따르면 silver/bronze 알고리즘의 목적값은 무제한 도크 조건에서 각각 95%, 88% 개선되었다. 이 수치는 그 벤치마크의 비용 지표 변화이고, TAKT에서 기대되는 개선률이 아니다. 출처: https://doi.org/10.1007/s12293-025-00462-6 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition .

이번 조사의 결론은 다음과 같다.

| 구분 | 확보된 재사용 근거 | 판단 |
|---|---|---|
| 동적 배차와 도크 결합 | ICAPS DPDP 입력·실행기·경진대회 정책·2025년 재현 반례 | 가장 먼저 채택할 외부 기능 검증 |
| 실제 공장 내 도크 스케줄 | Wirth–Emde 공개 인스턴스 54개 | 공장 도어 단위 스케줄 독립 시험 |
| 도크 혼잡의 불확실성 및 도착 군집 | Torbali–Alpan 입력, Yang 등 SimHGS 재현 패키지 | 방문 수 증가와 도착 집중 효과를 분리하는 통제 실험 |
| 공차와 주행·정차 | Eurostat 공식 통계, 독일 DT-CARGO, 미국 Fleet DNA, BTS | 거리·시간·현장 체류 분포 외부 비교, 원인 직접 식별은 불가 |
| nearest/greedy 대비 선견 | ICAPS 및 EURO Meets NeurIPS 2022 | 동적 정책의 정보 제한·비교 프로토콜 재사용 |
| 트레일러 분리 | 공개 열람 가능한 소규모 DISTRIMAX DES 예제, 중국 drop-and-pull 사례 | 자원 분리 불변식 및 실험 설계 검증; 라이선스와 실측 대표성 제한 |
| 로그로 병목 판별 | SimPy 계측 문서, OCEL 물류 합성 로그, Subramaniyan 등 MES 연구 | 다중 객체 로그·대기열 적분·상태 구분 시험 |

BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Hyundai Asan 및 BMW Spartanburg 각각에 대해 동일 운송 작업 집합을 사용하여 강제 복귀와 머무름을 비교하고, 적재 여부·공차 km·도크 대기·자재 준비·조립 작지 완료까지 연결한 공개 원시 이벤트 데이터: **not found**. 자동차 업체의 운영 소개가 있어도 그 소개는 그러한 원시 로그 또는 재현 패키지가 아니다. 따라서 공개 데이터로 TAKT의 +18%, 1.7배 등의 정확한 산업 실측 일치 여부를 입증할 수 없다.

증거 표기: **실측**은 관측 자료, **합성/벤치마크**는 제약·정답 또는 정책 비교용 인스턴스, **재현 코드**는 실행 가능한 공개 구현, **제안**은 우리 설계에 대한 가설·시험 계약이다. 라이선스는 코드, 데이터, 논문 각각 구별한다. 공개 열람 가능하다는 것만으로 상업적 재배포 권리가 생기지 않는다. 본 조사에서 실제 다운로드한 모든 바이너리를 해시 검사하거나 코드를 실행한 것은 아니며, 원문/README/평가기 및 라이선스와 데이터 카탈로그를 확인한 문헌·아티팩트 수준 감사이다. 확인 못 한 크기·권리는 not found로 표기한다.

## 1. 핵심 재현 패키지: ICAPS 2021 Huawei DPDP

### 1.1 자료·획득·라이선스

Hao, J.; Lu, J.; Li, X.; Tong, X.; Xiang, X.; Yuan, M.; Zhuo, H. H. (2022), *Introduction to The Dynamic Pickup and Delivery Problem Benchmark — ICAPS 2021 Competition*, arXiv:2202.01256 (경진대회 소개 프리프린트). 152개 팀이 참가한 경진대회의 문제와 평가기를 공개했다. 업무 시나리오 기반 벤치마크이지만 원시 공장 관측 로그와 동일한 것은 아니다.
- 논문: https://arxiv.org/abs/2202.01256
- 공식 저장소: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition
- 입력 디렉터리: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition/benchmark
- 상위 저장소 LICENSE: https://github.com/huawei-noah/xingtian/blob/master/LICENSE (GitHub 플러그인으로 내용 확인, MIT).
- 별도의 원자료 데이터베이스 권리 또는 경쟁 데이터 재배포 계약: not found. MIT 소프트웨어 고지는 확인했으나 데이터 상업적 재배포는 별도로 권리 확인할 것.
- 순위권 코드 출처: https://competition.huaweicloud.com/information/1000041411/Winning (2025년 재현 논문의 참조 링크; 이번 조사에서 각 우승팀 파일 다운로드 및 개별 라이선스 검증은 하지 않음).

규모: 공장 153곳, 64 인스턴스, 8개 규모군. 원본에는 공장당 도크 6개, 차량 수 최대 100대. 공장과 OD 거리·시간 파일이 있으며, 인스턴스별 차량과 주문 입력이 있다. 전체 다운로드 byte 수 not found. 출처: Horváth & Kis (2025), §2, §4, https://link.springer.com/article/10.1007/s12293-025-00462-6 .

획득 및 실행 예시(공식 README 기준, 이번 조사에서는 실행하지 않음):

    git clone https://github.com/huawei-noah/xingtian.git
    cd xingtian/simulator/dpdp_competition
    python -m pip install simpy
    python main.py

Python 3.6 이상, SimPy가 요구된다. 현재 Python/SimPy 버전에서 실행 가능 여부는 별도 확인. src/conf/configs.py에서 인스턴스를 선택한다. 알고리즘과 평가기는 JSON으로 교환하며, 평가기가 알고리즘을 모의 시간 10분마다 호출한다. 알고리즘의 회차별 wall-clock 제한은 600초. 주문을 사전에 몰래 읽는 정책과 정상 정책을 구분할 수 있는 인터페이스다. 10분은 TAKT의 20틱에 해당한다. 출처: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/src/conf/configs.py .

### 1.2 평가기와 설정 파일의 직접 확인 결과

다음은 문헌의 개략적인 표현이 아니라 GitHub 플러그인으로 원본 evaluator.py 및 configs.py를 읽어 확인한 실제 구현이다.

$$
J_{\mathrm{DPDP}}=\frac{D_{\rm total}}{N_v}
+\frac{10000}{3600}\sum_o\max(0,C_o-d_o)
$$

여기서 $D_{\rm total}$은 평가기 route map의 거리 단위(아래 메타데이터 대조 후 km로 해석할 것), $N_v$는 차량 수, $C_o=\max_{i\in o} C_i$는 주문에 속한 항목들의 평가기 완료 시각 중 마지막 값(s), $d_o$는 약속 시각(s)이다. 뒤의 3600으로 초를 시간으로 바꾼다. 10000은 벤치마크 가중치로, 화폐 단가라고 해석하면 안 된다. 미완료 이력이 있는 항목이 발견되면 계산 함수는 sys.maxsize를 반환한다. README의 평가 절차는 전 주문 완료까지 반복하도록 설계되었다. 거리/차량 수로 정규화하므로 차량 수를 바꾸는 경제성 비교에서 TAKT의 차량 총비용과 동일 목적이 아니다. 직접 출처:
https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/src/utils/evaluator.py
https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/src/conf/configs.py .

| 설정 | 공개 코드 값 | TAKT 30초 틱 대응 |
|---|---:|---:|
| 알고리즘 호출 간격 | 10 min | 20틱 |
| 표준 팔레트 적재 속도 | 0.25 pallet/min | 0.125 pallet/tick |
| 표준 팔레트 하역 속도 | 0.25 pallet/min | 0.125 pallet/tick |
| 도크 접근 시간 상수 | 30 min | 60틱 |
| 팔레트 환산량(standard, half, box) | 1, 0.5, 0.25 | 동일 무차원 환산량 |
| 지각 시간 가중치 | 10000 | 우리 작지 수량×단가와 별개 |

출처: https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/src/conf/configs.py . 상수의 실측 근거·분산·자동차 도크 적용 범위는 not found. 속도를 그대로 TAKT에 채택할 것이 아니라 동일 조건으로 독립 구현을 검증할 수 있는 숫자다. 도크 접근 시간이 어떤 사건 경계에서 가산되는지는 vehicle_simulator.py 실행과 대조할 것. 2025년 논문 §3은 경쟁의 납기 판정이 하역 완료가 아니라 목적 공장 도착을 기준으로 한다는 의미 차이도 지적했다. 우리 조립용 자재가 사용 가능해지는 시각은 별개다. 출처: https://doi.org/10.1007/s12293-025-00462-6 .

### 1.3 알려진 결함: 도크 제거는 결과를 비교 불가능하게 만든다

Horváth, M. & Kis, T. (2025), *On recent computational results for a dynamic pickup and delivery problem*, Memetic Computing 17, 27. DOI: https://doi.org/10.1007/s12293-025-00462-6 .

| 독립 재현 논문의 절차 | 보고된 결과 |
|---|---|
| 원본 64개, 공장당 6 ports | 본래 DPDP |
| 같은 입력의 ports를 일괄 100으로 변경 | 차량 최대 100이므로 도크 대기를 제거한 완화 문제 |
| Silver 정책 | 완화 문제에서 목적값 약 95% 개선 |
| Bronze 정책 | 완화 문제에서 목적값 약 88% 개선 |
| 차량 수가 도크 수 미만인 세트 1–2 | 도크 용량 확대 효과 없음 |
| Silver의 세트 2 | 8개 중 7개가 기술 제약에 걸려 저자들이 simulate_environment.py 128–130행 제거 |
| Gold | 9분 제한에 영향을 받는 비결정적 구현이라 정확 재현에서 제외 |

저자들은 Zhou et al.(2024)의 공개 비교치가 완화 조건과 일치하며 원 문제와 섞어 비교하면 오해를 일으킨다고 보고한다. 이 보고서에서 그 주장을 새로 실행하여 독립 재검증한 것은 아니다. 선행 연구 저자의 반론 또는 수정판은 not found. 그러나 원본과 변경 입력을 명시적으로 분리해 실험한 출처 자체는 매우 가치 있다.

TAKT가 배울 핵심: **도크가 유한하다는 사실을 평가기에서 제거하는 변경은 단순 구현 최적화가 아니라 문제 변경이다.** 우리도 빈 복귀 제거 효과, 무한 도크 효과, 자재 준비 완화 효과를 서로 다른 실험 팔로 기록하고, 모든 팔에서 물리 제약 검사기를 공통 사용해야 한다. 도크 대기가 늘었다는 현상을 실제 포화로 해석하려면 해당 제약의 제거/완화에 대한 paired marginal response가 필요하다.

### 1.4 도입 범위

- 검증 가능: 차량 위치 연속성, 재배차 정보 경계, pickup-before-delivery, LIFO, 도크 용량 및 FCFS, 운송 주문의 완료/지각과 평가기 정합성.
- 직접 검증 불가: TAKT의 조립 BOM 동시 충족, 작업 지시 생산 완료, 라인 정지 단가, 도크 작업자의 교대, EU 운전·휴식 법규 전부, 빈 복귀 제거의 OEM별 실측 효과. DPDP에 없는 제약의 정답은 not found.
- 먼저 원본 DPDP를 별도 평가 대상으로 수입하고, 동일 데이터로 우리 라우팅 어댑터와 참조 평가기를 대조한다. TAKT 장부에 DPDP 가중치 이식 금지. 원본·완화·TAKT 확장판을 각각 다른 dataset_id로 관리한다.

## 2. (a) Open tour, 연속 배차, 공차: 공개 통계 및 정적 비교 기반

### 2.1 Eurostat 도로화물 이동 — 외적 기준선

Eurostat, *Road freight transport vehicle movements by loading status, type of transport and territorial coverage (vehicle-km, journeys) — annual data*, road_go_ta_vm. https://doi.org/10.2908/ROAD_GO_TA_VM ; https://ec.europa.eu/eurostat/databrowser/view/road_go_ta_vm/default/table?lang=en ; https://data.europa.eu/data/datasets/oxv2zjvuhdqnmsqx8vsw?locale=en .

획득: Data Browser에서 국가·운송 유형·적재 상태·연도·단위를 선택하고 CSV/SDMX 내보내기. 카탈로그에서 1999–2024년 범위가 확인됨(통계 갱신 시 달라질 수 있음); 현재 파일 전체 행 수 not found. 통계 데이터·메타데이터는 출처를 명시하면 원칙적으로 상업적/비상업적 재사용 가능하며, 제3자 자료 등 예외 확인 필요. https://ec.europa.eu/eurostat/help/copyright-notice .

공차 KPI 정의(우리 계측 제안, Eurostat의 vehicle-km 구분과 대응):

$$
e_{\rm km}=\frac{\sum_{\ell\in\text{empty}}d_\ell}{\sum_{\ell\in\text{all}}d_\ell},\qquad
e_{\rm driving\ time}=\frac{\sum_{\ell\in\text{empty}}t_\ell}{\sum_{\ell\in\text{all}}t_\ell},\qquad
e_{\rm fleet\ time}=\frac{\sum_{\ell\in\text{empty}}t_\ell}{\sum_v H_v}.
$$

$d_\ell$ km, $t_\ell$ h, $H_v$는 동일 관측기간에 차량 v가 관측된 시간(h). 빈 복귀 시간 비율(24.6%p 감소)은 세 번째에 가까우며 첫 번째와 같지 않다. Eurostat는 화물·차량·journey의 집계로 접근한다. 메타데이터: https://ec.europa.eu/eurostat/cache/metadata/EN/road_go_esms_lu.htm . 빈 팔레트·컨테이너의 운송 상태 분류는 별도 규정이 있으므로 우리 시뮬레이터의 cargo=0과 일치하는지 대조해야 한다.

사용: 독일·체코의 국내/국제 적재상태별 거리 비율을 비교하되, 산업·운송 유형의 구성 차이를 표시. 국가 통계의 공차 비율을 Leipzig 차량의 정답으로 사용 금지. 차량별 연속 작업, 공장별 도크 방문 및 대기, JIS 부품, 강제 허브 귀환의 인과효과: not found. 통계 정의는 참고, 도크 인과는 DPDP에서 별도 검증한다.

### 2.2 DT-CARGO — 독일 실측 트럭 주행의 가장 유용한 보조 자료

Balke, G. & Adenaw, L. (2023), *Heavy commercial vehicles' mobility: Dataset of trucks' anonymized recorded driving and operation (DT-CARGO)*, Data in Brief 48, 109246. https://doi.org/10.1016/j.dib.2023.109246 ; 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ .
- 데이터: https://doi.org/10.5281/zenodo.7599687 (압축 CSV).
- 설명/노트북: https://github.com/TUMFTM/dt-cargo .
- 데이터베이스 ODbL 1.0, 개별 내용 DbCL 1.0(저장소 README 명시): https://opendatacommons.org/licenses/odbl/1-0/ ; https://opendatacommons.org/licenses/dbcl/1-0/ . 논문의 CC BY 4.0과 별개. 공유 동일 조건 등 DB 재배포 계약을 검토.
- 규모: 독일 운영사 4개 fleet에 54대 N3 트럭 로거 설치, 약 7개월, 10 Hz, 약 126만 km, 101,826개 track 기록. 그중 1 km 이하 82,024개를 논문의 주요 집계에서 제외(단거리 이동·주차 등이 대부분). 논문 내 집계표의 차량 수 합은 53이고 로거 설치 수는 54이므로 분석 대상과 로거 수를 혼동하지 말 것. 총 압축 파일 byte 수 not found. 저장소에는 전체 속도 시계열이 아니라 예시 track만 제공된다고 README가 명시하며, 전체는 Zenodo에서 받아야 한다.
- 필드: vehicle_id, track_id, tour_id, start_time, stop_time, distance(m), avg_speed(m/s), track_gap(m), GPS 신호 손실 지표, home_base, industrial_area 등. 속도는 10 Hz. 원 좌표는 익명화 과정에서 제거. 실제 적재 중량이나 하역 시작/종료, 대기 사유는 not found.

우리 적용: 개별 차량을 기준으로 track 사이 휴지시간을 계산한다.

$$
g_{v,k}=\max(0,t^{start}_{v,k+1}-t^{stop}_{v,k})\;[\mathrm{s}].
$$

산업지대 종료 track과 다음 track의 시간 간격 분포를 참고할 수 있다. 다만 $g$는 **도크 대기**가 아닌 관측 중단/정차 포함 proxy이며, 단거리 구내 이동 제외 여부와 신호 손실에 민감하다. home_base는 fleet operator의 기지로 TAKT의 중앙 허브와 반드시 같지 않고, 데이터 tour 정의 자체가 기지에서 시작하고 끝나는 연결이다. 이 자료의 왕복 tour 분포를 open-tour 불가능의 증거로 해석하지 않는다. 원문 데이터 사전 및 제한: https://github.com/TUMFTM/dt-cargo ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ .

권고: 30초 tick 검증에 원래 10 Hz 속도를 적분해서 30초 구간 거리로 변환한다. 단순 평균 속도로 장시간 정차를 도크에 배정하지 말고, 1 km 이하 track 포함/제외, GPS 손실 비율, fleet별 분포를 함께 보관한다.

### 2.3 정적 open/closed route 검증: OR-Tools 및 고전 인스턴스

Li, F.; Golden, B.; Wasil, E. (2007), *The open vehicle routing problem: Algorithms, large-scale test problems, and computational results*, Computers & Operations Research. 200–480 고객의 대형 8개 문제 및 기존 16개 테스트를 다룬다. https://www.sciencedirect.com/science/article/pii/S0305054805003515 . 해당 OVRP 원본 8개에 대한 검증 가능한 개별 다운로드 파일·데이터 라이선스: not found. 정적 CVRP 원본 인스턴스와 공개 best-known solution(BKS)은 CVRPLIB에서 내려받을 수 있다. https://galgos.inf.puc-rio.br/cvrplib/index.php/en/mission ; https://www.vrp-rep.org/ . 각 데이터셋의 권리는 개별 확인(통합 라이선스 not found). BKS는 증명된 최적해가 아닐 수 있다.

재사용 가능한 코드: Google OR-Tools, Apache-2.0 https://github.com/google/or-tools/blob/stable/LICENSE . 서로 다른 시작/종료 노드와 dummy depot 예제 https://developers.google.com/optimization/routing/routing_tasks . 도크 누적 용량 제약 예제 https://developers.google.com/optimization/routing/cvrptw_resources . 소프트웨어 라이브러리로 고정 데이터 행 수/인스턴스 크기는 해당 없음. 공식 문서의 두 도크 예제는 중앙 depot 사례이며 모든 공장의 실시간 queue를 제공하지 않는다. 대형 VRP에서 반환 해의 최적성 보장은 없음: https://developers.google.com/optimization/routing .

작은 고정 tour의 단위 시험(제안):

$$
D_{\rm closed}(R)-D_{\rm open}(R)=d_{n,0}
$$

동일 방문열 $R=(0,1,\ldots,n)$, 고정 방향 거리행렬, 마지막 노드에서 depot 0으로의 복귀만 제거할 때 성립한다. 머무름 정책에서는 다음 tour 시작 위치가 $n$이므로 실제 총 절감은 후속 deadhead, 시간창, 휴식에 따라 달라진다. dummy 끝 노드의 비용 0은 평가기상의 종료 기호이지 다음 물리 위치로 텔레포트시키는 것이 아니다. 정적 CVRP/OVRP는 이 항등식 및 라우팅 제약만 검증하고 도크·동적 준비·생산 KPI는 검증하지 않는다.

### 2.4 자동차 직접 원시 비교의 빈칸

Meyer & Amberg의 자동차 milk-run 사례는 기존 조사에 수록돼 있으며, 그 연구의 공개 원시 경로·트럭 상태·도크 대기 paired 패키지는 not found. 논문 DOI https://doi.org/10.1016/j.tre.2017.07.004 . 대신 ICAPS의 factory-to-factory 연속 위치, OR-Tools의 고정 경로 검산, DT-CARGO의 주행 분포, Eurostat 공차 km 통계를 서로 다른 검증으로 묶는다. 동일한 데이터로 네 가지를 한꺼번에 검증할 수 없다는 것이 결론이다.

## 3. (b) 도크·detention·appointment의 다운로드 가능한 근거

### 3.1 Wirth–Emde: 자동차 공장 구내 도어 스케줄 인스턴스

Wirth, M. & Emde, S. (2018), *Scheduling trucks on factory premises*, Computers & Industrial Engineering 126, 175–186. https://doi.org/10.1016/j.cie.2018.09.023 . 데이터 공개자 Emde, S. (2021), Zenodo v1: https://doi.org/10.5281/zenodo.5196634 ; https://zenodo.org/records/5196634 . 라이선스 CC BY 4.0(카탈로그 권리 필드 https://datasetcatalog.nlm.nih.gov/dataset?q=0002268040 ). 다운로드는 54개 txt(소·중·대 18개씩), 합계 721.5 kB. 데이터 페이지의 설명/파일 목록은 검색 색인에서 확인했으나 상세 직접 open은 캐시 실패했다.

입력은 차량 수, 도어 수, 차량당 최대 방문 도어, 공장 길이(m), 처리 및 이동시간 생성 분포, 차량×도어 필요 여부/처리시간, 도어 간 거리, release/due date, 목적함수 가중치를 포함한다. 처리시간 단위는 각 인스턴스 및 논문에서 확인한 후 변환; 카탈로그 단위 미표기 부분은 not found. 원본 실측 트럭 개별 타임스탬프라기보다 문제 인스턴스다. 참조 구현/최적해 전체 아카이브 not found.

TAKT 적용: 하나의 공장 내부에서 동일 도어 필요 작업을 서로 다른 도어 순서·호출 시각으로 스케줄하고, 도어 이동거리·납기·대기 변화와 용량 위반을 독립 계산. 이 세트만으로 공장 간 재배차, 공차 km, 자재 준비 변동, 조립 BOM 병목은 검증할 수 없다.

### 3.2 Torbali–Alpan: 기간 및 부하를 통제할 수 있는 Cross-dock DES 입력

Bilge Torbali & Gülgün Alpan (2023), Mendeley Data v1, 박사논문 *Real-time Truck Scheduling in Cross-Docking: A Hybrid Multi-Agent Simulation Framework*의 4·5장 입력 데이터.
- 단일 inbound/outbound 도어: https://doi.org/10.17632/bgbspn8bxm.1 ; https://data.mendeley.com/datasets/bgbspn8bxm/1
- 복수 inbound/outbound 도어: https://doi.org/10.17632/9dnrc6s3ck.1 ; https://data.mendeley.com/datasets/9dnrc6s3ck/1
- 모두 CC BY 4.0. Download All 또는 개별 Excel. 단일 도어 6폴더×10파일=60개 입력, 각각 168h(7일, 20,160 TAKT ticks). 복수 도어 5폴더이며 각각 여러 인스턴스를 포함한 Excel; 전체 인스턴스/파일 byte 수는 not found.

| inbound / outbound door 각각 | Low | Medium | High | 단위 |
|---:|---:|---:|---:|---|
| 1 | 39 | 78 | 156 | pallets/h |
| 2 | 70 | 140 | 280 | pallets/h |
| 5 | 170 | 340 | 680 | pallets/h |
| 10 | 325 | 650 | 1300 | pallets/h |
| 15 | not found | 950 | 1900 | pallets/h |
| 20 | not found | not found | 2500 | pallets/h |

직접 원문: 위 두 Mendeley 데이터 설명. 숫자는 도어당 처리율이 아니라 그 설정의 트래픽 수준이다. 실제 자동차 공장 처리용량으로 이식 금지. 필드: inbound truck id/도착(min), outbound truck id/도착/납기(min)/목적지, pallet id/원 inbound truck/납기/목적지/유형 A,B,C. 복수 도어에는 instance id도 있음. 

활용: 도착 파일을 그대로 고정해 기존 FCFS와 capacity-aware scheduling의 queue, outbound lateness를 비교한다. 차량 도착 증가와 품목 증가를 별개로 제어하고, inbound·outbound 동시 포화를 만들 수 있다. 논문 실험의 전체 모델 코드와 표별 출력 정답, 측정된 실제 서비스 시간 분포는 not found; 즉 동일 입력에 대한 TAKT 정책 스트레스 테스트에는 적합하지만, 이 데이터만으로 참조 출력과 bit-for-bit 대조할 수는 없다.

### 3.3 SimHGS: 불확실한 도착 및 집중 도착을 통제한 재현 패키지

Yang, W.; Wang, Y.; Hao, J.-K.; Che, A.; Punnen, A. P. (2026), *A Simheuristic for the Cross-Docking Scheduling Problem under Uncertain Truck Arrival Times*, INFORMS Journal on Computing. 논문 https://doi.org/10.1287/ijoc.2025.1515 ; 코드 및 재현 아카이브 https://doi.org/10.1287/ijoc.2025.1515.cd ; https://github.com/INFORMSJoC/2025.1515 . 공개 README를 GitHub 플러그인으로 직접 읽었다. MIT, Vidal 코드의 MIT 고지도 유지. 규모 72개 인스턴스(24개 크기×3세트), src C++14, raw results, notebooks, 분석 및 민감도 결과; 저장소 byte 수 not found.

| 세트 | 생성 특성 | TAKT에서 대응시키는 스트레스 |
|---|---|---|
| A(M) | 화물 흐름 행렬 밀도 0.3 | 희소 supplier→destination 연결 |
| B(MD) | 밀도 1.0 | 연결 밀집 |
| C(X) | 밀집 흐름 + 집중된 도착 | 빈 복귀 제거 후 차량 bunching |

재현 예시(README의 안내, 이번 조사에서 실행하지 않음):

    git clone https://github.com/INFORMSJoC/2025.1515.git
    cd 2025.1515
    g++ -O3 -std=c++14 src/*.cpp -o simhgs
    mkdir -p Instances/SCDSP result/SimHGS result/DetHGS
    cp instances/*.txt Instances/SCDSP/
    ./simhgs -Ins TDSP10_3_10_3_M -t 1800 -seed 1

논문 재현 절차: 인스턴스·방법당 10회 독립 실행, 후보 1,000 시나리오 재평가, 최종 별도 20,000 시나리오 평가. 수치는 원 논문 프로토콜이지 TAKT에 필요한 최소 시드 수가 아니다. CPLEX는 결정론적 MILP 비교에 따로 사용, SimHGS 빌드에는 불필요. 원래 하드코딩된 디렉터리 구조와 main.cpp에서 선택되는 실험 variant가 있어 그대로 복제하려면 README 주의 사항을 따라야 한다. 직접 출처 https://github.com/INFORMSJoC/2025.1515/blob/main/README.md .

검증 가능: 도착 불확실성, 도착 군집, 도크 할당과 스케줄 후보의 별도 out-of-sample 평가. 검증 불가: 자동차 공장 간 차량의 다음 위치, 법정 휴식, 실제 부품 조립의 정지 비용. 72개는 계산 벤치마크로 물리 실측이 아니다. TAKT에는 전체 C++ 최적화기를 무조건 통합하기보다 input/seed/scenario/score를 분리하는 재현 구조와 세트 A/B/C 대조를 먼저 이식한다.

### 3.4 추가 도어 배정 데이터: CDSP

Melián-Bastista, B.; Ángel-Bello, F.; Moreno Vega, J. M. (2024), *New benchmark instances for the Cross-Dock Door Assignment and Scheduling Problem*, Mendeley Data v1, https://doi.org/10.17632/xv55vgdh79.1 ; https://data.mendeley.com/datasets/xv55vgdh79/1 , CC BY 4.0. 8–50 inbound/outbound truck, 4–30 inbound/outbound door, 생성 화물 흐름 U[1,5] pallets, 행렬 밀도 25/35/50/75%, 문 용량 slack 5/10/15/20/30%. 거리행렬은 인접 문 간 단위거리 기반의 합성 값. 총 인스턴스 수 및 파일 byte 수 not found. 후속 2025 용량판: https://data.mendeley.com/datasets/jvjs9rs3t8/1 (해당 판 별도 라이선스 및 byte 수 not found, 확인 후 사용).

활용: 도어 수와 물량 용량 제약을 독립적으로 변경해 할당기의 feasibility checker를 시험. 이 데이터의 door capacity는 pallet flow와 연결된 모델 제약으로, 실제 dock occupied minutes와 같은 단위가 아니다. 실제 도착 프로세스나 운송 체류시간을 제공하지 않는 한 이를 queue 검증 데이터라고 부르지 않는다. 

### 3.5 Appointment 시스템의 소프트웨어 자료

Parmaksizoglou, I. A.; Bombelli, A.; Sharpanskykh, A. (2024), *A Novel Auction-Based Truck Appointment System for Marine Terminals*, Logistics 8(2), 40. https://doi.org/10.3390/logistics8020040 . 공개 보충 코드 데이터셋(2025-08-26): https://doi.org/10.4121/BFDAB7C9-6BF0-4B36-BFDD-B0B87D6DDBFD ; TU Delft 카탈로그 https://research.tudelft.nl/en/datasets/truck-appointment-systems-auction-based/ . 후속 다목적 모델(2025): https://doi.org/10.4121/9C2DF21C-6F39-4ACD-B7D7-A5ABE6DD394C ; https://research.tudelft.nl/en/datasets/truck-appointment-systems-multi-objective-model/ . 논문은 CC BY(https://research.tudelft.nl/en/publications/a-novel-auction-based-truck-appointment-system-for-marine-termina/ ), 그러나 코드·데이터 라이선스, 아카이브 크기, 정확한 설치 요구사항은 직접 DOI 접근 제한으로 not found. 공개 연구 보충물임은 카탈로그에서 확인했으나 라이선스 확인 전 코드 도입 보류.

항만의 주체 간 예약 협상과 슬롯 배분 문제이지 자동차 JIT 도크의 검증 완료 솔루션이 아니다. 슬롯별 quota, 예약 편차 및 자원 충돌을 실험 설계로 참고한다. TAKT에서 총 도크 수·서비스 시간은 동일하게 고정하고 예약 유무만 바꾸어 대기 이전(현장 밖 대기, 게이트 대기 포함)까지 계수해야 한다.

### 3.6 실측 detention의 자료 빈칸과 기준

Dunn, N. J.; Hickman, J. S.; Soccolich, S.; Hanowski, R. J. (2014), FMCSA *Driver Detention Times in Commercial Motor Vehicle Operations*, 연구 보고서/요약 https://rosap.ntl.bts.gov/view/dot/193 ; https://rosap.ntl.bts.gov/view/dot/194 . 두 민간 공급업체, 약 31개 carrier와 130만 건 이상 stop의 연구 요약을 공개. 원 stop 행 파일과 데이터 라이선스 not found. 2시간 초과를 detention으로 집계하며, 이는 계약·연구상 정의이지 순수 도크 대기시간은 아니다.

Leslie, A. & Murray, D. (2024), ATRI *Costs and Consequences of Truck Driver Detention: A Comprehensive Analysis*, 48p, 원 보고서 페이지 https://truckingresearch.org/2024/09/costs-and-consequences-of-truck-driver-detention-a-comprehensive-analysis/ ; TRB 공식 카탈로그 https://trid.trb.org/View/2427471 . 2023년 자료의 2시간 초과 stop 비율 39.3%를 보고. 원 보고서 직접 접근 403으로 이 수치는 TRB의 연구 초록을 확인한 것이다. FMCSA의 과거 약 10%와 차이가 큰데, 표본·업종·시기·계측 정의가 같지 않으므로 시대별 변화라고 단정하거나 평균을 취해 자동차 계수로 쓰면 안 된다. ATRI 원시 stop 파일 및 재배포 라이선스 not found.

FMCSA 자체도 기존 연구가 통상 적재·하역 소요와 실제 작업 시작 지연을 분리하지 못했다고 명시한다: https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations . 따라서 공개 detention 요약을 우리 Wq에 맞추기 위해 2시간을 빼거나 서비스 시간 분포로 역추정하지 않는다.

미국 실측 이동 보조: BTS Freight Mobility Initiative https://www.bts.gov/freight-mobility-initiative ; 2025 county-pair 데이터 https://data.bts.gov/Trucking-and-Motorcoaches/BTS-Freight-Mobility-Initiative-County-to-county-t/77a8-zryr/about_data . 약 30만 트랙터 GPS 표본 기반, 공개 county-to-county travel time 25/50/75 분위수. 예: 2024년 358만 county pairs, 100회 미만 관측 OD는 제외되고 표본 수는 범주화된다. 다운로드는 BTS 데이터 포털; 해당 원시 상업 GPS pings 공개 및 별도 라이선스 not found. 도크 이벤트가 아닌 지역간 통행시간 자료이므로 Spartanburg 판의 이동시간 보조 검사에 한정.

NLR(구 NREL) Fleet DNA 공식 자료 https://www.nlr.gov/transportation/fleettest-fleet-dna . tractor 70대, 1,150 vehicle-days 및 delivery truck 36대, 553 vehicle-days의 공개 composite 데이터·설명 제공. 운행/정차 집계 비교용이며 개별 도크 arrival/service 시작/완료를 직접 분리한 자료 및 명시적 재배포 라이선스 not found. 다운로드 후 데이터 사전과 운행 업종을 확인할 것.

### 3.7 큐를 검증하는 독립 실행기 및 정량 규칙

SimPy 공식 shared resource: https://simpy.readthedocs.io/en/latest/topical_guides/resources.html ; 모니터링: https://simpy.readthedocs.io/en/4.1.0/topical_guides/monitoring.html . Resource(한정된 처리 서버), Store(개별 객체), Container(동질 수량)를 분리할 수 있다. 획득 python -m pip install simpy; MIT 소프트웨어 라이선스는 공식 패키지/배포 LICENSE 확인 권장(이번 조사에서 라이선스 원문 직접 확인 not found). 자료 크기 해당 없음.

기존 이론 조사의 Kingman과 Little 법칙을 그대로 인용하는 대신, **유한기간 DES 이벤트 적분의 보존식**을 참조 검산으로 사용한다(아래는 본 보고서의 수학적 도출/시험 정의, 모니터링 구현은 SimPy 문서 참조). $a_i$는 queue 입장, $b_i$는 서비스 시작; 관측경계 $[0,H)$, 아직 서비스 미시작이면 $b_i=\infty$.

$$
\int_0^H Q_j(t)\,dt
=\sum_{i\in j}\max\{0,\min(b_i,H)-\max(a_i,0)\}.
$$

좌변의 단위는 truck·s, 우변은 관측 내 대기한 모든 방문의 초 합계다. $Q_j$가 변하는 시각마다 길이×다음 이벤트까지의 시간을 적분하면 30초 binning 오차를 검출할 수 있다. 미완료 방문을 제외하고 Little의 정상상태 등식을 적용하는 것은 유한 판에서 잘못된 검산이 될 수 있다.

$$
U_j=\frac{\int_0^H B_j(t)\,dt}{\int_0^H c_j(t)\,dt},\quad
0\le B_j(t)\le c_j(t).
$$

$B_j$는 실제 사용 도크 수, $c_j$는 시간대별 유효 도크 용량. 두 항 모두 dock·s. 교대나 자원 미가동 시간도 분모에 반영한다. 도크 이용률이 높다는 것 자체가 조립 기준 병목 판정은 아니다.

가장 작은 독립 입력(제안): 동일 시각 세 차량 도착, 도어 1, 각 서비스 60s, 순서 고정, 접근 0. 대기는 0/60/120s, 도크 서비스 180s, 대기 적분 180 truck·s, 마지막 출발 180s. 두 도어라면 대기 0/0/60s, 마지막 출발 120s. 세 도어면 대기 0. 구현의 동일 tick 사건 순서를 명시한 후 비교. 이 숫자는 외부 산업 수치가 아니라 시험 입력으로부터 계산된 정답이다.

## 4. (c) 차량 군집과 myopic assignment: 경쟁 정책과 검증 프로토콜

### 4.1 EURO Meets NeurIPS 2022: 동적 공개의 표준 비교 환경

Kool, W.; Bliek, L.; Numeroso, D.; Zhang, Y.; Catshoek, T.; Tierney, K.; Vidal, T.; Gromicho, J. (2022), *The EURO Meets NeurIPS 2022 Vehicle Routing Competition*, Proceedings of NeurIPS 2022 Competitions Track, PMLR 220:35–49. https://proceedings.mlr.press/v220/kool23a.html .

공식 quickstart https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; 코드 MIT, 데이터 CC BY-NC 4.0(README License 절). 비상업 조건 때문에 산업/판매용 TAKT 데이터 동봉 금지, 허용 범위 확인 후 연구 테스트에서만 사용. 인스턴스 전체 수와 byte 수 not found; README 실행 예제 ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt, 최종 순위 10개 팀. 실제 ORTEC 데이터 기반의 static/dynamic VRPTW이며 당일 동적 주문 공개를 controller/environment로 구현. Python 3.8+, C++ 컴파일러, make 요구.

    git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart.git
    cd euro-neurips-vrp-2022-quickstart
    python -m venv env
    source env/bin/activate
    ./install.sh
    python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh

README의 greedy는 각 epoch 모든 요청을 보내고, lazy는 그때 반드시 보내야 하는 요청만 보내고, random은 must-go 외 요청을 독립 50% 확률로 포함한다. 여기서 greedy는 TAKT의 nearest-ready 거리순과 동일 알고리즘이 아니다. oracle은 미래를 알고 재시작하여 푸는 비정상 정책으로 온라인 경쟁에서 무효이며, README는 계산 난이도 때문에 oracle 휴리스틱이 항상 더 좋지는 않다고 명시한다. DQN 예제는 충분히 훈련되지 않았고 greedy를 학습했다는 제한이 기재되어 있다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

후속 경쟁 상위 알고리즘 문헌:
- Baty et al., 2024, *Combinatorial Optimization-Enriched Machine Learning to Solve the Dynamic Vehicle Routing Problem with Time Windows*, Transportation Science, https://doi.org/10.1287/trsc.2023.0107 (경쟁 우승 접근). 별도 코드의 버전/라이선스/크기 not found.
- Lan, L.; van Doorn, J. M. H.; Wouda, N. A.; Rijal, A.; Bhulai, S. (2024), *An Iterative Sample Scenario Approach for the Dynamic Dispatch Waves Problem*, Transportation Science 58(4), 726–740, https://doi.org/10.1287/trsc.2023.0111 . 온라인 보충자료 존재. 별도 코드/라이선스/다운로드 크기 not found.

검증 가능한 것은 동적 주문 공개, dispatch now vs hold, 시간 제한 통제, 미래 정보 누수 검출이다. 도크 또는 물류 자원 연속 위치·BOM을 원 경쟁의 정답이라고 전제할 수 없다. 차량 위치의 미래가치 자체를 검증하려면 더 가까운 ICAPS의 rolling factory-to-factory 환경을 이용한다. DPDP의 우승팀 알고리즘을 읽고 사용자 정의 nearest와 같은 평가기에서 비교하는 것이 우선이다.

### 4.2 TAKT에 추가할 외부 기반 정책 대조

아래는 외부 정책의 복제와 우리 확장을 구별한 실험안이다. ICAPS 및 NeurIPS 공식 저장소의 정보 제한과 평가기 분리 방식을 근거로 제안한다.

| 정책 | 구체적인 의사결정 | 구분 |
|---|---|---|
| P0 | 강제 depot-return + 현 기존 배차 | TAKT 봉인 기준 |
| P1 | 현재 종료 위치에서 이어서 nearest ready | TAKT 현 머무름 |
| P2 | 동시 idle 차량-준비 작업 bipartite matching, 동일 비용 행렬 | 제안, myopic serial tie-break 분리 |
| P3 | must-go/hold, 예측 horizon 내 도크 잔여 부하 포함 | NeurIPS lazy/greedy 비교 개념 확장 |
| P4 | 위치 미래가치, 하류 부족 위험, 도크 예상 대기 포함 | 제안, ICAPS 동적 평가 |
| P5 | 미래 주문·준비 정보를 모두 알고 푸는 oracle | 비실행가능 진단; 온라인 성능과 분리 |

비용 단위 정규화한 one-step matching 예시(제안):

$$
\min_{x}\sum_{v,l} x_{vl}
\{c_t(\hat t_{vl}^{empty}+\hat W_{j(l)}+\hat S_l)
+\hat L_l-\hat V_{end(v,l)}\}
$$

$x_{vl}\in\{0,1\}$, 차량 및 작업당 최대 하나, 이미 고정된 작업은 제외, 준비 상태와 용량 및 법정 휴식은 hard constraints. $c_t$ cost unit/h, 각 시간 h, $\hat L_l$은 해당 할당 이후 예측 정지·지각 비용의 증가분(cost unit), $\hat V$는 미래 위치 가치(cost unit). no assignment도 선택지로 두되 deadline 위험 비용이 없으면 모두 hold하는 퇴화해가 가능하므로 hold 대비 절감으로 정의해야 한다. 가중치의 자동차 실측 표준 not found. 무한 도크를 가정한 거리 최적화와 유한 도크 정책을 동일 score로 비교하지 않는다. 공식 비교 환경: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

군집 계측(제안): 노드별 도착수 $A_{j,b}$, 15/30/60분 창 b, 평균과 분산이 정의된 창에서 $F_j=\operatorname{Var}_b(A_{j,b})/\operatorname{E}_b(A_{j,b})$를 계산. 평균 0이면 NA. Fano factor는 도착 집중의 설명 지표이지 차량끼리의 인과적 bunching 증명은 아니다. 노드별 처리 용량/작업 유형/교대별 분리. 총 방문수가 같은 재배열 입력의 도착 집중 효과를 SimHGS A/B/C 세트의 설계처럼 별도 검사한다: https://github.com/INFORMSJoC/2025.1515 .

## 5. (d) Drop-and-hook와 trailer pool: 재사용 가능한 소규모 DES와 부족한 산업 데이터

### 5.1 DISTRIMAX 공개 열람 예제

Gerardo Aboulafia의 *DISTRIMAX Logistics Simulator*, https://github.com/gerardoaboulafia/Truck_Simulator (README 직접 확인: https://github.com/gerardoaboulafia/Truck_Simulator/blob/main/README.md ). Python 3.11 + Salabim의 세 공장과 한 distribution center(DC) DES. 파일은 Python, CSVs, Notebooks, 문서. **명시적 LICENSE는 확인한 루트 파일 목록에서 발견되지 않음: not found**. 공개 열람과 코드 복제·배포 권리는 별개. 연도/학술 출판 venue 및 전체 크기 not found. 신뢰도는 peer-reviewed 패키지보다 낮다.

README에서 보고한 숫자(합성 모델의 자체 결과, 실측 아님):

| 설정 | dedicated 3 trucks | shared 4 trucks, beta=2 |
|---|---:|---:|
| 8 h shift당 trailer deliveries | 77.7 | 85.7 |
| DC empty trailer 대기 | 9.7 min | 1.4 min |
| truck utilization | 97.8% | 85.0% |

모형 입력: load U(8,16) min, unload U(4,8) min, hook/unhook U(0.5,1) min, 이동속도 N(40,3²) m/min에 >15 하한; 100회 반복, beta sweep 400회, 90% CI라는 README 설명. 위 속도는 구내 모델로 보이며 고속도로 트럭 속도값으로 부적절. 전용→공용과 3→4대를 동시에 변경한 행을 단독 정책의 인과 효과로 사용하면 안 된다. 실제 hook 시간의 자동차 전 공장 기준치 not found. README가 시험 및 raw CSV가 있다고 설명하지만 본 조사에서 코드와 CSV 출력의 정합성 실행 검증은 하지 않았다.

사용법: 파일을 읽어 tractor/trailer/dock/store 객체 구분, 작업이 끝나지 않아도 tractor가 떠나는 상태천이, beta sweep 실험 구조를 참고한다. 명시적 라이선스 확인 전 해당 코드의 TAKT 편입/재배포 금지. 수치 자체보다 구조를 별도 작성할 것.

### 5.2 중국 실제 운영 기반 사례와 다운로드 한계

*Optimal Method for Allocation of Tractors and Trailers in Daily Dispatches of Road Drops and Pull Transport* (2022), Journal of Advanced Transportation 계열 논문 DOI https://doi.org/10.1155/2022/3017196 . 검색 색인 원문 §6에는 중국 청두 Anji Logistics의 하루 73개 trailer 운송 작업, 1개 drop-and-pull center와 8개 고객 site가 제시된다. 원문 직접 open은 403, 따라서 저자명, 원본 CSV/코드, 데이터 재배포 권한, 전체 파일 크기는 not found. 원 데이터에 대한 paired yard dwell/도크 로그도 not found. 해당 논문의 최적 tractor:trailer 비율을 우리 상시 운영의 권고 비율로 사용하지 않는다. 실제 항만·물류업체 사례에서 tractoring과 trailer 작업을 분리하는 아이디어를 제공할 뿐이다.

### 5.3 독립 검증용 trailer model 계약

다음은 제안 및 물리 보존식(외부 실측 계수 없음). tractor $v$, trailer $r$, yard $j$, door $k$를 각각 자원으로 둔다. 트레일러를 취급하는 yard tractor가 별도라면 또 하나의 자원이다.

$$
N_{\rm trailer}=N_{\rm coupled}+N_{\rm yard,empty}+N_{\rm yard,loaded}
+N_{\rm dock}+N_{\rm other}.
$$

각 우변 상태는 중복 금지. 예를 들어 coupled trailer가 도크 작업 중이면 분류 우선순위를 정하거나 별도의 직교 상태 축으로 기록하고 위 합에서는 한 상태로만 넣는다. 트레일러 수를 고정한 실험에서 모든 tick에 성립. yard full이면 drop 불가, compatible empty trailer가 없으면 hook 불가, 도크 작업 완료 전 적재화물의 조립 입고 처리 불가. 자료의 상태 분리 아이디어 근거: https://github.com/gerardoaboulafia/Truck_Simulator ; https://simpy.readthedocs.io/en/latest/topical_guides/resources.html .

트레일러 pool의 관측 평균 점유량을 얻는 유한기간 식:
$$
\bar N_{yard}=\frac{1}{H}\sum_r\int_0^H I(r\in yard,t)\,dt.
$$
평균 필요 트레일러 수가 최대/분위수 용량을 보장하지 않으므로 p95, max, 부족시간, 거부 drop, 추가 야드 면적 및 구매비를 별도 보고. 공장별 적정 trailer/tractor 비율, 주차면적(m²/trailer) 및 hook/unhook 시간의 독립 공개 OEM 실측분포는 not found. 첫 시험은 동일 화물, 동일 tractor 수, 동일 도크 서버 시간에서 trailer 수를 변화시키는 모델 기능 검증이다.

## 6. (e) 로그에서 trucks/docks/readiness 구분: 공개 이벤트 자료와 상태기반 도구

### 6.1 다중 객체 로그: OCEL

Knopp, B.; Graves, N. (2026), *Container Logistics Object-centric Event Log*, RWTH Aachen, Zenodo v3: https://zenodo.org/records/18373888 ; https://www.ocel-standard.org/event-logs/simulations/logistics/ . 35,761 events, 14,013 objects, 14 event types, 7 object types; JSON/SQLite/XML 합 46.5 MB. CPN-Tools 합성 데이터. 카탈로그에서 다운로드; 해당 v3의 별도 라이선스 문구는 not found(확인 전 외부 재배포 금지). 해외 물류 terminal 흐름이지 자동차 공장 실측은 아니다. 주문·handling unit·컨테이너·운송·운송 문서의 연결을 처리하는 로그 변환 시험에 적합하다.

Knopp, B. & van der Aalst, W. M. P. (2026-11-18), *Order Management Object-centric Event Log in OCEL 2.0 Standard*, Zenodo v4: https://zenodo.org/records/18376622 , CC BY 4.0 (NLM 권리 필드 https://datasetcatalog.nlm.nih.gov/dataset?q=0003480975 ). 전체 파일 56.4 MB, JSON/SQLite/XML/CSV 및 bundled ZIP. 표준 설명 페이지의 합성 로그 일반 규모는 21,008 events, 10,840 objects, 11 event types, 6 object types(https://ocel-standard.org/event-logs/simulations/order-management/ ); v4의 정확한 행수는 파일을 다시 검사할 것. 생성 합성 로그이므로 공장 계수의 정답이 아니라 관계·작업 지시 연결과 통계 집계의 정답 시험.

OCEL 공식 카탈로그 https://www.ocel-standard.org/event-logs/overview/ ; 브라우저에서 탐색하는 Ocelot https://ocelot.pm/ . Ocelot은 도구이지 데이터셋이 아니며 정확한 도구 코드 라이선스 및 설치 크기 not found. OCEL 가져오기/내보내기를 먼저 별도 분석 경로에 구현하면 주문/차량/도크/자재가 서로 다른 개체임을 유지할 수 있다. 우리 내부 재고는 품목별 총량 모델이므로 실제 lot identity가 없는 경우 로그에 가짜 lot를 생성하지 말고 수량 귀속(회계적 추적)과 실제 물류 ID를 구분한다.

### 6.2 MES 실측 기반 active period 연구

Subramaniyan, M.; Skoogh, A.; Gopalakrishnan, M.; Hanna, A. (2016), *Real-time data-driven average active period for bottleneck detection*, International Journal of Design & Nature and Ecodynamics 11(3), 428–437. https://doi.org/10.2495/DNE-V11-N3-428-437 ; https://zenodo.org/records/168584 . Chalmers 및 Volvo Group Trucks Operations 참여, MES 상태·시각을 이용한 방법 검증. 공개 Zenodo는 495.7 kB 논문 PDF만 담고 있어 실제 MES 타임스탬프 데이터셋과 실행 코드, 데이터 라이선스는 not found. 문서 접근 가능성과 원자료 접근 가능성을 혼동하지 않는다.

따라서 active period는 우리 로그에 적용하되, 트럭이 도크 대기 중이면 truck은 unavailable이지만 active transport는 아닌 것으로 분리한다. 원래 논문의 기계 상태 정의가 우리 네트워크 전체의 경제 병목 정답은 아니다. 외부 MES 파일이 없으므로 먼저 독립 작성한 이벤트 fixtures로 분석 코드의 정확성을 검증한 후 개입으로 실제 조립 병목을 판정한다.

추가 공개 데이터 생성 후보: Özkul, F. (2023), *Discrete-event Simulation Model of a Two-stage Material Flow System for Generating Event Logs*, University of Kassel, Zenodo v1 https://zenodo.org/records/10216794 . 608.7 kB MF-Lab-ext3.zip, 실험실 conveyor 6개 discharger와 가공 단계, AGV를 통한 저장 단계의 DES 모델. 데이터 생성기이지 자동차 트럭 원시 로그가 아니다. 라이선스 및 실행 환경은 not found. 따라서 도입 후보로만 보류한다.

### 6.3 첫 계측의 데이터 계약 및 검산

TAKT에 추가하는 내용은 아래 표에 명시한 본 보고서의 제안이다. 외부 근거는 ICAPS의 객체 상태/평가기, SimPy resource monitoring, OCEL의 다중 객체 로그다. https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://simpy.readthedocs.io/en/4.1.0/topical_guides/monitoring.html ; https://www.ocel-standard.org/event-logs/overview/ .

| 로그 테이블 | 필수 필드 | 검증 대상 |
|---|---|---|
| vehicle_state_interval | run, seed, arm, vehicle, start_tick,end_tick,state, origin,destination, distance_m, payload_qty, reason | 시간 합 보존, 공차 원인 |
| dock_visit | visit_id, node, dock_group, arrival_tick, queue_enter_tick, service_start_tick, service_end_tick, depart_tick, quantity, direction, truck_id | queue/service/dwell 분리 |
| dock_capacity_interval | node, group, start/end, available_servers, occupied_servers, unavailable_reason | 서버 수 검산 |
| ready_order | transport_order_id, material,item,qty, release_tick, ready_tick, assign_tick,pickup_tick, delivered_tick, due_tick | 준비 전·후 대기 구분 |
| dispatch_decision | decision_id,tick,vehicle,current_node,candidate_id,feasible,reason,score,estimated_arrival, estimated_dock_wait, chosen | 차량 군집 및 대안의 가용성 |
| production_block_interval | work_order_id,plant,start/end,demand,line_free,missing_items,missing_qty, ledger_delta | 정지 비용·조립 동시 부족 |
| trailer_event(확장) | tractor_id,trailer_id,node,event,tick,capacity_group | drop/hook 및 yard 보존 |
| end_snapshot | run,open_orders,open_visits,open_intervals,inventory,vehicles | 경계 절단 보정 |

처음부터 각 event와 interval의 단위를 ticks/초/분 중 하나로 명시한다. 1틱=30초, 분=2틱, 시간=120틱. 24,780틱=206.5h=8.60417일(프로젝트 제공 Leipzig horizon). 이벤트가 동일 tick에 발생하는 경우 start/end 의미와 tie-break를 안정적으로 고정한다. 실험 팔마다 계측을 동일하게 두고 새 로그가 의사결정 난수에 영향을 미치지 않는지도 확인한다.

차량 상태 분해(제안):

$$
\sum_s T_{v,s}=H_v,\quad
Z=\frac{1}{H}\int_0^H I(N_{\mathrm{idle}}(t)=0)\,dt.
$$

$Z$는 zero-idle 지표로, loaded-driving ratio가 아니다. active driving, mandatory rest, dock queue, dock service, waiting ready, empty reposition, forced depot return, idle, 기타로 mutually exclusive하게 분해한다. 스냅샷 간격에 따른 누락 방지를 위해 상태천이 기반으로 합한다.

집계 대기가 1.7배이고 trip count가 1.18배인 경우, **두 집계가 총 도크 대기시간 및 동일 방문 분모이고 trip당 도크 방문수 불변이라고 가정할 때만** per-visit 대기비가 $1.7/1.18\approx1.441$이다. 1.7배가 이미 평균이거나 방문수 증가율이 trip 증가율과 다르면 성립하지 않는다. 이 가정은 현재 자료로 확인되지 않았다. 먼저 실제 $N_{visits}$, 관측경계 내 대기 적분, completed-visit 평균/분위수, open-visit exposure를 분리한다.

준비 후 운송 접근 지연:
$$
W_{\rm access}=\max(0,t_{\rm pickup}-t_{\rm ready}).
$$
이는 순수 truck 부족만 의미하지 않는다. assignment, deadhead, queue 및 다른 작업의 제약도 포함된다. 준비 전 대기, assignment까지, 이동, 도크 대기, 작업시간을 각각 분해하고, 투입 가능한 차량이 없었던 구간과 연결해야 한다.

병목 후보에 대한 가설·반증 계약:

| 가설 | 지지할 로그 | 반증/개입 |
|---|---|---|
| Truck 제한 | ready work backlog 높음 + 합법적으로 가용 차량 없음 + 도크 여유 | 동일 도크·ready에서 차량 추가의 조립 산출/정지 효과 없음 |
| Dock 제한 | 도착 집중, queue 적분 증가, 유효 서버 포화, 준비 작업 존재 | 동일 차량에서 특정 도크 capacity/service 개선의 효과 없음 |
| Material readiness 제한 | 후보 부족/입고 필요 품목의 미준비, dock/truck 여유가 있어도 조립 부족 | 물리 자재 흐름을 보존한 준비시간 개선이 효과 없음 |
| Dispatch 편향 | 상류 후보 반복 선택, 조립 병목 부품의 높은 대기, ending position 군집 | 동일 차량/도크·준비에서 matching/look-ahead가 효과 없음 |
| 혼합/이동 병목 | 시간대별 지지 가설이 달라짐 | 모든 집계를 전 기간 하나로 평균하지 말고 시계열 개입 효과 분리 |

이것은 외부 데이터에 우리 병목 정답이 기록돼 있다는 뜻이 아니다. 우리 사건 로그에서 독립 검사와 개입으로 확인해야 한다.

## 7. 재현 연구 계획: 공개 자료부터 우리 판까지

### 7.1 단계와 완료 판정

| 단계 | 독립 입력/출력 | 성공 조건 (제안) |
|---|---|---|
| V0 unit | 3 trucks/1,2,3 docks, 고정 방문열 | 정답 대기·거리·자원 보존과 정확히 일치 |
| V1 routing | CVRPLIB/OR-Tools 소형 인스턴스, 동일 방문열 open/closed | feasible, 거리 convention 일치, BKS와 최적 구별 |
| V2 finite dock | ICAPS 64 원본 및 6→100 ports 완화 | 원본 평가기와 동일 정답 정의, 불완료 오류 확인; 원본/완화 결과 별도 |
| V3 variability | Wirth–Emde, Torbali, SimHGS의 공통 입력·집중 도착 | 동일 입력에서 queue 적분, 제약 충족, raw score 및 반복 분포 비교 |
| V4 policy | ICAPS + NeurIPS quickstart | 동일 정보 공개·동일 시간 budget, greedy/lazy/rolling 비교, oracle 격리 |
| V5 resource separation | 자가 작성 drop/hook 작은 모델 + 공개 참고 구조 | 모든 tractor/trailer/yard 보존식, yard full 및 empty shortage 반례 통과 |
| V6 log | OCEL 합성 event log | 객체 관계·event count·중복·기간 절단 및 상태 분석 테스트 |
| V7 external plausibility | Eurostat/DT-CARGO/Fleet DNA/BTS/ATRI 요약 | 단위/분모 일치 확인, 외삽 표시 |
| V8 TAKT | 5개 실험판 paired replay | 봉인 판정 계약과 조립·비용·물류 KPI 동시 보고 |

출처: V1 https://galgos.inf.puc-rio.br/cvrplib/index.php/en/mission ; https://developers.google.com/optimization/routing/routing_tasks ; V2 https://doi.org/10.1007/s12293-025-00462-6 ; V3 https://doi.org/10.5281/zenodo.5196634 ; https://doi.org/10.17632/bgbspn8bxm.1 ; https://github.com/INFORMSJoC/2025.1515 ; V4 https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; V5 https://simpy.readthedocs.io/en/latest/topical_guides/resources.html ; V6 https://zenodo.org/records/18373888 ; V7 https://doi.org/10.2908/ROAD_GO_TA_VM ; https://doi.org/10.5281/zenodo.7599687 ; https://www.nlr.gov/transportation/fleettest-fleet-dna ; https://www.bts.gov/freight-mobility-initiative ; https://trid.trb.org/View/2427471 . V0과 V8은 자체 시험이다.

실험 재현 manifest 권장 필드: dataset_id, source_url, upstream_commit_or_DOI, retrieval_date, file_sha256, license_code, license_data, unit_map, transformations, original_or_relaxed, engine_commit, scenario_id, seed, RNG_stream_schema, decision_epoch_ticks, policy_version, wall_clock_limit, machine, horizon_ticks, status, raw_log_hash, metric_contract_version. 원본 license가 불명확하면 원본 파일 대신 URL·해시·합법적 로컬 다운로드 절차만 저장한다.

### 7.2 우리 사례 factorial paired experiments

봉인 기존 정책을 A, 머무름을 B로 두고 먼저 동일한 원본 자재 공급·작지·초기 재고/차량 위치·도크 스케줄을 고정한다. 각 팔에서 최소한 다음 네 축에 각각 개입하는 설계(크기는 우리 실험 목적에 맞춘 제안이지 산업 규칙이 아님).

| 요인 | 수준 예시 | 확인할 반응 |
|---|---|---|
| forced return | on / off | 공차 시간·km, visit 발생률 |
| docks | 원본 / hotspot +1 / 사실상 무제한(진단만) | 조립 산출, queue 면적, cost |
| truck | 원본 / +1 / +2 | 조립 산출, dock 혼잡 |
| readiness | 원본 / 정해진 물리 한계 내 준비 개선 | readiness 및 line-stop |
| dispatcher | nearest / simultaneous matching / look-ahead | 조립 도착 비중 및 차량 위치 |
| trailer | live-load / decoupled finite pool | tractor queue, trailer dwell, yard full |

교호작용의 핵심 예:
$$
I_{R,D}=(Y_{off,+dock}-Y_{on,+dock})
-(Y_{off,base}-Y_{on,base}).
$$
$Y$는 작지 정시율(pp), 조립 산출량(units), 또는 비용(cost units) 중 사전 지정한 결과 하나. positive/negative 의미는 Y 방향에 따라 해석. 다른 요인은 고정. 동일 seed label만 공유하는 것이 아니라 공통 외생 random draws를 안정적인 (order_id,event_type,replication) 등 키 또는 독립 stream으로 공유하도록 설계한다. 그렇지 않으면 정책 분기가 난수 호출 순서를 바꾸어 서로 다른 외생 입력을 만들 수 있다. 원본과 완화 환경을 분리한 외부 근거: https://doi.org/10.1007/s12293-025-00462-6 ; 별도 out-of-sample 평가 구조 https://github.com/INFORMSJoC/2025.1515 .

paired difference:
$$
\Delta_s=Y_{B,s}-Y_{A,s},\quad
\bar\Delta=\frac1n\sum_s\Delta_s.
$$
정시율은 percentage point, 시간은 truck-hours 또는 min/visit, 비용은 동일 ledger 단위. CI 계산 방법과 다중 비교/판정 계약은 사전 고정. 15짝은 사용자 프로젝트 결과의 표본 수이지 보편적으로 충분한 크기가 아니다. 추가 정책에 대한 표본 필요 수 not found(효과크기와 분산을 이용해 별도 설정).

### 7.3 장부와 경계의 다른 정의: 외부 평가기 검증에서 특히 중요

DPDP의 주문 전체 완료/미완료 오류 처리와 TAKT의 유한 horizon 장부를 별도 metric namespace로 둔다. 원본 근거 https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/src/utils/evaluator.py . TAKT 사용자 제공 정의로부터 유도되는 현 장부:
$$
C_{\mathrm{late,closed}}(H)=\sum_{i:C_i\le H}r_iq_i(C_i-d_i)_+
$$
$r_i$ cost/(unit·tick), $q_i$ units, $C_i,d_i,H$ ticks. 미완료 i의 지각 노출 진단:
$$
E_{\rm open}(H)=\sum_{i:\mathrm{released},\,C_i>H}r_iq_i(H-d_i)_+.
$$
이는 이미 경과한 지각에 대한 하한 진단일 뿐 미래 완료시각을 추정하지 않는다. 기존 장부의 자동 변경을 권고하는 것이 아니라 보조 출력·연장 horizon으로 판단 오류를 찾자는 뜻이다. OTIF(사용자 정의)는 관측 기간에 due가 속하는 주문 중 기한까지 닫힌 주문의 비율로 계산; 분모가 0이면 NA. 외부 운송 주문이 공장에 도착한 시각과 실제 생산 작지 완료는 다르다.

### 7.4 이번 수치의 판정 범위

사용자 제공 집계(빈 복귀 −24.6pp, zero-idle 약 90% 유지, trip +18%, dock wait 약 1.7배, upstream +26%~+172%, assembly +9%~+10%)를 외부 공개 자료와 직접 대조한 결론은 **정합 가능하나 인과 확정 불가**다.

- ICAPS의 알려진 도크 완화 반례는 도크 수가 목적값과 정책 우열을 결정적으로 바꿀 수 있다는 컴퓨터 실험의 강한 증거. 그러나 빈 복귀 정책의 직접 비교가 아니다.
- SimHGS/Torbali는 도착 수·집중·서비스 용량을 별도로 조작할 수 있는 재현 입력을 제공. 결과가 실제 차량 대기의 1.7배와 같다는 의미는 아니다.
- DT-CARGO/Eurostat는 시간/거리 분리와 공차 분류의 외부 검산. actual OEM 생산 물류/도크 상태 자료가 없다.
- upstream delivery 비율 증가에는 기존 물량 분모의 크기, 도크 방문수, 팔레트 수, component 생산이 가능한 시각, 조립 부족품을 연결해야 한다. 적재 작업 수와 부품 수를 별도로 계수. 원시 주문별 downstream causality 데이터가 공개되지 않아 not found.
- Drop-and-hook의 직접 사용 가능한 산업 규모 공개 검증 패키지는 not found. 소형 DES 상태검증을 먼저 수행하고 라이선스가 불명확한 구현을 복사하지 않는다.

결국 공개 증거가 바꾸는 핵심은 단순히 도크 대기를 설명하는 문헌이 하나 더 생긴 것이 아니다. **도크 자원 유한성 검증을 routing 성능 비교의 필수 전제조건으로 격상하고, 원본 평가기와 분리된 완화판·정적판·실측 분포판을 관리할 수 있게 된 것**이다.

## 8. 우리 연구에 바로 등록할 공개 자산 우선순위

| 순위 | 자산 | 권리/크기 | 즉시 판단 |
|---:|---|---|---|
| 1 | Huawei DPDP | 코드 MIT, 데이터 별도 권리 not found; 64 인스턴스/153 공장 | 참조 평가기 및 도크 제약 회귀시험, 데이터 권리 확인 |
| 2 | Wirth–Emde | CC BY 4.0; 54개/721.5 kB | 공장 내 도어 스케줄 입력 |
| 3 | Torbali–Alpan | CC BY 4.0; 단일 도어 60개, 복수 5 도어 설정 | 7일 부하/도착 반복 시험 |
| 4 | INFORMS JoC SimHGS | MIT; 72개 + 결과/코드 | 집중 도착과 불확실성, 시나리오 검증 |
| 5 | Eurostat | 출처표시 재사용; 연도·국가·운송유형 집계 | 공차 거리 분포 |
| 6 | DT-CARGO | ODbL/DbCL; 약 126만 km | 독일 주행·정차 분포; DB 공유 조건 확인 |
| 7 | NeurIPS ORTEC | 코드 MIT, 데이터 CC BY-NC 4.0 | 연구용 동적 정책 비교, 상업판 데이터 편입 금지 |
| 8 | OR-Tools | Apache-2.0; 라이브러리 | 별도 open/closed·capacity checker |
| 9 | OCEL logistics/order | logistics v3 권리 not found, order v4 CC BY 4.0; 각각 46.5/56.4 MB | 분석 로그 형식·검산 |
| 10 | DISTRIMAX | 라이선스 not found; 3 plants+DC | 읽고 상태 모델 독립 작성; 코드 도입 보류 |

위 규모·권리의 출처는 각 절의 원 URL 및 데이터 라이선스 항목에 상세히 기재하였다. 공식 다운로드·코드 읽기에서 접근 제한이 있었던 자료는 검증 가능 범위를 낮추었다. 이번 보고서에서는 데이터와 코드를 저장소에 복사하거나 기존 기준판/정책을 수정하지 않는다.

## 9. 최종 권고: 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경/권고 | 재사용 가능한 직접 근거 URL |
|---|---|
| 가장 먼저 독립 공장 간 동적 평가기를 붙이고, 유한 도크와 무한 도크를 서로 다른 문제로 등록 | https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://doi.org/10.1007/s12293-025-00462-6 |
| 도크 접근·서비스 상수를 외부 benchmark fixture로만 사용하고 자동차 실측 단가/시간으로 오인하지 않기 | https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/src/conf/configs.py |
| 도크별 visit/arrival/service/queue 및 finite-horizon 대기면적 검산, 단일/복수 도크 반복 | https://simpy.readthedocs.io/en/4.1.0/topical_guides/monitoring.html ; https://doi.org/10.17632/bgbspn8bxm.1 ; https://doi.org/10.17632/9dnrc6s3ck.1 |
| 도어 배정·집중 도착·예약 smoothing을 별개의 개입으로 시험 | https://doi.org/10.5281/zenodo.5196634 ; https://github.com/INFORMSJoC/2025.1515 ; https://doi.org/10.4121/BFDAB7C9-6BF0-4B36-BFDD-B0B87D6DDBFD |
| empty-km, empty driving time, empty fleet-time을 다른 KPI로 보고 | https://doi.org/10.2908/ROAD_GO_TA_VM ; https://doi.org/10.5281/zenodo.7599687 |
| greedy/hold/matching/look-ahead의 온라인 정보·시간 예산을 통제, oracle은 진단 격리 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition |
| drop/hook은 tractor/trailer/yard를 분리한 독립 보존시험부터, 코드 권리 미확인 시 편입 금지 | https://github.com/gerardoaboulafia/Truck_Simulator ; https://simpy.readthedocs.io/en/latest/topical_guides/resources.html |
| 차량/도크/준비/생산 작지의 관계형 이벤트 로그 및 상태 구간을 별도 계측 | https://zenodo.org/records/18373888 ; https://doi.org/10.2495/DNE-V11-N3-428-437 |
| detention 요약과 실제 queue time을 구분, 이름난 OEM의 정확한 원시 paired 실측은 not found로 유지 | https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations ; https://trid.trb.org/View/2427471 |
| 미완료 작지 지각 노출을 보조지표로 기록하고 외부 all-completed 점수와 직접 섞지 않기 | https://github.com/huawei-noah/xingtian/blob/master/simulator/dpdp_competition/src/utils/evaluator.py |
