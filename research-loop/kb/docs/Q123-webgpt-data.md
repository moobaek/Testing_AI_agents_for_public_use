---
id: Q123-webgpt-data
question_id: Q123
domain: logistics
source: webgpt-data
title: 학습 기반 배차(강화학습)의 실제 근거 — 이기는 기준선과 실패 방식
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q123 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q123 연구 보고서 — 학습형 배차의 우월성을 재현하고 반증할 수 있는 공개 증거

- 조사 기준일: 2026-11-29.
- 범위: 자동차 인바운드에 직접 전이할 수 있는지를 검증할 공개 인스턴스, 시뮬레이터, 알고리즘 구현, 대회, 독립 재현 연구, 데이터 출처와 이용 조건. 알고리즘 일반론이나 RL 교과서 설명은 선행 보고서에 맡긴다.
- 선행 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q123/webgpt.md (열람 blob SHA: 6ed2c046781befd600e50ff82ad076fe296f22de). 본문 및 공개 자료 절을 확인했다. EURO Meets NeurIPS VRP, Baty의 ML-CO, Akkerman의 DynaPlex, Singh의 KMWE, Mining-Gym, rliable 등은 이미 다뤄졌으므로 본 보고서의 주요 신규 증거로 중복 계산하지 않는다.
- 내부 기준: 00-PROJECT-BRIEF.md (2026-11-28, 프로젝트 내부 자료, 공개 URL 없음). Leipzig의 24,780 tick, 30 s/tick, 정지·지각·차량·재고 장부, 동일 외생 시드, 신규 법규 위반/blocked 작지 금지 계약을 사용한다. 현장 실측 수치가 아니라 내부 잠정 계측이다.
- 조사 방법: Deep Research를 사용하지 않았다. 일반 웹 검색으로 저자 원문·공식 대회·공식 저장소·기관 데이터 아카이브·독립 재현 논문을 찾고 열람했다. 일부 PDF는 스크린샷도 확인했다. 파일 본체 다운로드, 전체 코드 빌드, GPU 훈련, 대회 제출, OEM 실측 재현은 하지 않았다. 따라서 아래 '입수 가능'은 공개 배포 경로와 설명 확인을 의미하며 실행 성공을 뜻하지 않는다. 일부 웹 원문은 접근 오류가 있어 검색에서 제공된 원문 발췌 또는 공식 메타데이터 범위로 제한했다.
- 표기: [확립] 정의 또는 문서에서 직접 확인한 사실, [조건부] 해당 연구의 관측 결과, [독립 재현] 별도 연구자의 재실행, [한계] 자료 또는 연구가 검증하지 못하는 영역, [제안] TAKT에 적용할 시험 설계, not found = 조사 중 확인되지 않은 값/권한/증거. 공개 열람과 오픈소스 라이선스, 상업용 데이터 사용권, 학습 가중치 재배포 권한을 구별한다.

## 0. 요약 — 공개 자산이 바꾸는 판정

이번 관점에서 가장 중요한 신규 근거는 Huawei의 **ICAPS 2021 Dynamic Pickup and Delivery Problem (DPDP)**이다. 실제 제조업의 공장 간 물자 운송을 토대로 동적 주문, 차량의 적재 및 방문 계획, 도크 용량, 하역 및 납기를 다루는 공개 시뮬레이터를 제공한다. 일반 소비자 배달의 VRP보다 우리 판과 공유하는 운영 제약이 많다. 그러나 BOM을 갖춘 생산라인의 정지 비용·작지 지각·다단계 재고까지 동일하게 모델링한 자산은 아니다. Hao et al. (2022), 대회 기술보고서: https://arxiv.org/abs/2202.01256 ; 구현: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition .

이 제조 물류 문제의 증거는 양방향이다.

- Ma et al. (2021), NeurIPS 34, 계층형 RL + 휴리스틱 개선 연구는 Huawei의 과거 자료를 이용한 시뮬레이터에서 고정주기 greedy 및 ALNS 등과 비교하여 더 나은 결과를 보고한다. 제조업 실제 배차 시스템의 교체 전후 비교도 있다. 그러나 후자는 동시 무작위 A/B 시험이 아니고, 동일 대회 수상 알고리즘을 모두 이겼다는 비교는 not found. https://proceedings.neurips.cc/paper_files/paper/2021/hash/c6a01432c8138d46ba39957a8250e027-Abstract.html .
- 정작 ICAPS 대회에서 참가자 843명, 152팀 중 상위 세 팀은 주로 휴리스틱을 사용했다. RL을 사용한 참가자가 있었다고 주최자가 기록한다. 이것은 그 대회에서 RL의 보편적 우위가 입증되지 않았다는 중요한 부정 근거다. 각 RL 참가자의 세부 코드, 학습 예산, 실패 원인은 not found. https://arxiv.org/pdf/2202.01256 (Section 4).
- Horváth & Kis (2025), Memetic Computing, 는 동일 이름의 벤치마크라도 도크 제한이 다른 실험을 비교하면 결론이 크게 왜곡됨을 독립 재현했다. 6개 도크에서 100개 도크로 늘린 것만으로 은상·동상 알고리즘의 점수가 각각 95%, 88% 더 좋아졌다고 보고한다. 저자들이 지적한 다른 연구의 점수와 완화 문제의 점수가 일치했다. https://doi.org/10.1007/s12293-025-00462-6 .

따라서 공개 근거가 지지하는 것은 **강한 비학습 최적화와 동일 환경에서 학습 정책을 평가할 수 있다**, 그리고 **일부 조건에서 학습이 유용하다는 사례가 있다**는 결론이다. 우리 자동차 판의 절감률을 외부 결과로 확정하거나 실공장 적용을 승인하는 근거는 not found. 실행 가능한 목표는 아래 순서다: 공개 DPDP를 원형대로 복원 → 도크 제약 반례를 회귀 시험으로 고정 → 생산/재고 구성요소를 별도 벤치마크로 검증 → 우리 판의 동일 관측·동일 후보·동일 장부에서 학습과 강한 비학습 기준 비교 → 보류판 및 현장 자료의 독립 검증.

| 우선순위 | 신규 자산 | 가장 먼저 검증할 주장 | 근거 |
|---|---|---|---|
| P0 | Huawei DPDP + 대회 수상 방법 | 도크·적재·동적 주문을 포함한 온라인 배차 | https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition |
| P0 | 도크 용량 재현 논문 | 정책 변화와 환경 완화 효과 분리 | https://doi.org/10.1007/s12293-025-00462-6 |
| P1 | 2단계 생산·재고 경로계획 | 상류 생산·재고·수송량 정합성 | https://www.leandro-coelho.com/two-echelon-production-routing-problem/ |
| P1 | CC BY 동적 PDP/DVRP 자료 | 미래 요청 누수, 도착 분포 변화 | https://data.mendeley.com/datasets/5h526jk8j9/1 ; https://data.mendeley.com/datasets/3fwc3twwn6/5 |
| P1 | PyVRP 및 Bench | 강한 비학습 라우팅 비교 및 계산 예산 | https://doi.org/10.1287/ijoc.2023.0055 ; https://github.com/PyVRP/Bench |
| P2 | TA-RWARE | 차량과 다른 공유자원 간 협업, 혼잡 | https://github.com/uoe-agents/task-assignment-robotic-warehouse |
| P2 | BonnTour, Amazon | 이동시간·서비스시간·실행 경로 검증의 경계 | https://doi.org/10.60507/FK2/X22BKR ; https://registry.opendata.aws/amazon-last-mile-challenges/ |

## 1. 공개 자산을 어떤 증거로 인정할 것인가

[제안] 성능 비교의 증거 단위를 논문 한 편이 아니라 다음 튜플로 기록한다.

$$E=(D,F,O,A,J,B,L,R,M).$$

- D: 인스턴스 또는 외생 이벤트 자료의 버전.
- F: 상태전이 엔진, 제약 및 단위.
- O: 결정 시점에 공개하는 관측과 예측.
- A: 허용 행동과 후보 생성기, 재계획 권한.
- J: 평가 목적함수 및 종료 처리.
- B: 비교군, 버전, 튜닝과 시간 제한.
- L: 코드·데이터·가중치의 이용 조건.
- R: 재현에 필요한 시드, 환경, 실행 명령과 로그.
- M: 결과에 대한 통계량 및 독립 재실행 여부.

하나의 원본에서 파생한 복수 파일, 같은 벤치마크의 변환본, 연구자가 제공한 시뮬레이션 결과와 그 README를 독립 증거 여러 건으로 세지 않는다. 예를 들어 Huawei 64개 공개 인스턴스와 그중 41개를 복사한 연구 저장소는 독립 현장 데이터 두 벌이 아니다. 변환본은 다른 실험 또는 다른 재현 수단일 수 있지만 원천 데이터는 같을 수 있다. 이 분류의 실질적 필요성을 보여주는 사례: Horváth & Kis (2025), https://doi.org/10.1007/s12293-025-00462-6 ; 파생 데이터 예: https://github.com/123zhangzq/TRE2023DPDPLIFO .

| 증거 형태 | 입증 가능한 것 | 입증하지 못하는 것 |
|---|---|---|
| 정적 인스턴스 + 기지해 | 목적함수 계산과 feasible route 품질, 작은 문제의 최적성 | 미래 수요를 모르는 온라인 의사결정 |
| 동적 이벤트 + 동일 평가기 | 정보 공개시점 및 온라인 정책 비용 비교 | 실제 OEM의 물리·경제적 정확성 |
| 공개 학습 코드 + 모델 | 해당 구성에서 실험 재현 시도 | 데이터 사용권 및 모든 환경에서의 우위 |
| 실측 운송 경로 | 과거 이동·방문·서비스 통계 및 관찰된 경로의 예측 | 실행되지 않은 대안 배차의 결과 |
| 독립 재현 논문 | 명시된 버전·조건에서 결론 재검토 | 다른 환경에서 자동으로 같은 효과 |
| 현장 동시 통제시험 | 해당 현장·기간·대상군의 비교 효과 | 다른 국가·공장·제약으로 무조건 전이 |

이는 본 보고서의 평가 규칙이다. 원전 사례: https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1007/s12293-025-00462-6 ; https://doi.org/10.1287/trsc.2022.1173 ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/c6a01432c8138d46ba39957a8250e027-Abstract.html .

## 2. 최우선 공개 벤치마크: Huawei ICAPS 2021 DPDP

### 2.1 출처·입수·라이선스·규모

Hao, Lu, Li, Tong, Xiang, Yuan & Zhuo (2022), *Introduction to The Dynamic Pickup and Delivery Problem Benchmark — ICAPS 2021 Competition*, arXiv:2202.01256. 기술보고서의 ACM 출판 식별자 부분은 placeholder이므로 이를 확정된 ACM 학회 DOI로 인용하지 않는다. 대회 개최는 ICAPS 2021이다.

- 기술 원문: https://arxiv.org/abs/2202.01256 ; https://arxiv.org/pdf/2202.01256 .
- 공식 대회: https://videos.icaps-conference.org/Competitions/index.html .
- 구현 및 인스턴스: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition .
- 대회 결과 및 수상 코드 접근 경로(독립 연구 각주 확인): https://competition.huaweicloud.com/information/1000041411/Winning . 현재 수상 코드 다운로드 링크의 동작과 개별 코드 라이선스는 not found. 독립 연구가 공개 코드에 접근해 재실행했다는 사실과 현재 접근 성공은 구별한다. https://link.springer.com/article/10.1007/s12293-025-00462-6 .
- 저장소 및 DPDP 하위 README에는 MIT가 명시되어 있다. 그러나 마스킹된 산업 원천 데이터 자체에 대한 별도의 상업 사용·재배포·훈련 모델 재배포 허가 문서는 not found. 저장소 MIT 표시만으로 기업의 원천 자료 권한까지 확정하지 않는다. https://github.com/huawei-noah/xingtian ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition .
- 입수 명령 예(README 기준, 이번에 실행하지 않음):

    git clone https://github.com/huawei-noah/xingtian.git
    cd xingtian/simulator/dpdp_competition
    python -m pip install simpy
    python main.py

  Python >=3.6 및 SimPy 요구가 README에 명시되어 있다. 실제 재현 시에는 commit SHA, Python/SimPy 버전과 OS를 고정한다. 알고리즘 진입점 main_algorithm.py, 설정 src/conf/configs.py, benchmark, checker/evaluator를 확인한다. 정확한 저장소 전체 byte 크기와 현재 테스트 성공률은 not found. https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition .

[확립] 기술보고서가 설명한 산업 과거 자료는 30일, 일별 주문 2,000–5,000건, 차량 100–200대 규모다. 공개 평가 인스턴스는 그 자료에서 구성한 별도 시험 묶음이며 전체 원천 자료와 동일하다고 해석하지 않는다. 아래는 공개 64개 인스턴스의 구분이다(Horváth & Kis 및 docking/LIFO 연구의 표 1). https://arxiv.org/pdf/2202.01256 ; https://doi.org/10.1007/s12293-025-00462-6 ; https://doi.org/10.1016/j.multra.2025.100194 .

| 인스턴스 그룹 | 수 | 주문 수/판 | 차량 수/판 |
|---|---:|---:|---:|
| 1 (1–8) | 8 | 50 | 5 |
| 2 (9–16) | 8 | 100 | 5 |
| 3 (17–24) | 8 | 300 | 20 |
| 4 (25–32) | 8 | 500 | 20 |
| 5 (33–40) | 8 | 1,000 | 50 |
| 6 (41–48) | 8 | 2,000 | 50 |
| 7 (49–56) | 8 | 3,000 | 100 |
| 8 (57–64) | 8 | 4,000 | 100 |

이 그룹 구성은 실제 TAKT 트럭 수의 적정범위를 뜻하지 않는다. 같은 차량 수라도 주문량, 평균 이동거리, 하역시간, 부품 보완성이 다르면 부하가 다르다.

### 2.2 결정·정보·행동의 정확한 경계 (a)

대회에서 공개하는 것은 현재 차량 상태, 아직 할당되지 않은 공개 주문 물품, 이미 운송 중인 물품이다. JSON 파일은 vehicle_info.json, unallocated_order_items.json, ongoing_order_items.json. 알고리즘은 차량별 배송/방문 계획을 반환하고 별도 검사기가 확인한 후 시뮬레이션을 진행한다. 10분마다 계획을 갱신하며 각 회차 계산 제한은 10분이다. 모든 주문이 완료될 때까지 평가한다. 출처: 공식 README 및 원문 §2.3, https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://arxiv.org/pdf/2202.01256 .

공장 노드 집합 F, 이동거리 d_ij [km], 이동시간 τ_ij [s], 차량 k의 가용 용량 Q_k [표준 팔레트 환산], 주문 i의 출발/도착 노드, 공표시간 r_i [s], 약정시간 l_i [s], 화물 단위 수량을 입력한다. 동일 트럭의 적재는 LIFO, 도크는 유한 용량 및 선착순 대기, 모든 주문 충족, 선적 이후 배송, 분할 가능한 경우라도 최소 단위 물품은 분할 불가를 제약으로 둔다. 실제 공개 세트의 차량 용량 15 표준 팔레트 단위, 주문별 약정시간은 발생 후 4시간, 상자/소형/표준 팔레트의 환산은 다음과 같다(후속 논문 §5.2 및 주최자 문서).

$$q_i=q_{i,\mathrm{standard}}+0.5q_{i,\mathrm{small}}+0.25q_{i,\mathrm{box}}.$$

기술보고서에 예시 용량 12가 나오므로 예시와 실제 시험 파일의 15를 혼용하면 안 된다. https://arxiv.org/pdf/2202.01256 ; https://doi.org/10.1016/j.multra.2025.100194 .

[검증 범위] TAKT에서 10분은 20 ticks다. 그러나 물리 해상도 30초를 배차 정책 결정 간격 10분과 강제로 동일시할 이유는 없다. 대회 재현은 먼저 원래 간격으로 실행하고, 우리 엔진의 이벤트 기반 의사결정은 별도 실험으로 유지한다. 실제 도크 배치·차량 주행/휴식 규정·적재 물리·BOM 보완성의 동일성은 not found.

### 2.3 목적함수와 공통 평가기 (b)

주최자 기술보고서 §2.2의 목적은 다음과 같다.

$$f_1=\sum_{i=1}^{N}[a_i^d-l_i]_+,\qquad f_2=\frac{1}{K}\sum_{k=1}^{K}\sum_{m=1}^{n_k-1}d_{v_{km},v_{k,m+1}},\qquad \min f=\lambda f_1+f_2.$$

N = 주문 수, K = 전체 차량 수, a_i^d = 주문 i의 목적지 도착 시각 [s], l_i = 약정시각 [s], [x]_+ = max(0,x), n_k = 차량 k의 방문 노드 수, v_km = m번째 노드, d = 이동거리 [km], λ = 지각 초를 거리 척도에 합치기 위한 양의 가중치. 수치 λ는 평가기 설정에서 고정해야 하며 이 보고서에서는 실제 코드의 확정 값 not found. 원문 식 및 제약: https://arxiv.org/pdf/2202.01256 .

이 함수는 우리 작지 지각의 수량·단가 가중합과 다르다. 목적지 도착이 곧 납품 완료인지, 하역 종료인지도 경계 차이가 있다. 독립 연구는 원형 ICAPS 평가에서 도착 시점을 배송 완료로 간주하지만 다른 논문의 수식은 하역 종료로 놓은 차이를 지적했다. 실제 하역과 생산재고 입고가 끝나야 자재 사용이 가능한 우리 판에서는 별도 이벤트로 보존해야 한다. https://doi.org/10.1007/s12293-025-00462-6 .

| 원시 이벤트 | DPDP에서 쓸 수 있는 값 | TAKT에서의 의미 |
|---|---|---|
| 주문 공개 | r_i 이후 주문 정보 | 운송요청 공개, 작지 발생과 구별 |
| 목적지 도착 | 차량 도착시각 | 도크 대기 시작 가능; 아직 자재 사용 불가 |
| 하역 완료 | 물품 배송 상태와 서비스 처리 | 실제 재고 입고, 재고 예약 해제 |
| 작지 종료 | 직접 대응 없음 | BOM 소비 및 생산 완료 |
| 평가 종료 | 모든 주문 처리 후 | 고정 H 및 별도 drain 시험 |

[제안] 두 목적함수는 동일하지 않으므로 원본 재현에서 DPDP 점수 f를 보존하고, 우리 엔진에서 별도 생산/경제 장부 J를 측정한다. 번역된 장부를 대회 점수라고 보고하지 않는다.

### 2.4 대회 성적 — 강한 기준을 찾는 법

주최자 원문에 따르면 상위 세 팀은 주로 다음 계열을 사용했다.

| 대회 기준 | 핵심 아이디어 | 우리가 검증할 요소 |
|---|---|---|
| 금상 | Variable Neighborhood Search (VNS), 경로 내/간 교환 | 이미 약정된 구간을 유지하며 여러 차량을 재배치 |
| 은상 | 납기·적재량 문턱 및 지나가는 차량 활용 | 대기/출발 타이밍, 빈차 복귀 없이 합배송 |
| 동상 | 도크 시간 항, 긴급 주문 순위 | 공유 도크 혼잡을 비용에 반영 |

출처: Hao et al. (2022), Section 4, https://arxiv.org/pdf/2202.01256 ; 결과·코드 경로 https://competition.huaweicloud.com/information/1000041411/Winning ; 독립 비교 https://doi.org/10.1007/s12293-025-00462-6 . 금상 구현은 Java, 은상 Python, 동상 C++라고 후속 논문이 기술한다(https://link.springer.com/article/10.1007/s12293-024-00407-5). 후속 논문 자체의 원형 벤치마크 비교는 아래 §3의 독립 비판 때문에 무비판적으로 사용하지 않는다.

대회 참가 RL 정책 전체의 상대 순위표와 가중치, 학습 시간, 시험 시드 및 hidden 원자료는 not found. 따라서 '모든 RL이 휴리스틱보다 열등했다'고 결론짓지 않는다. 대회 우승 비교가 필요한 반면 아직 해당 우승 코드 다운로드와 이용 조건이 확인되지 않았으므로, 원본 코드를 얻지 못하면 대회 수상 방식의 clean-room 재구현을 '수상 알고리즘의 정확한 재현'이 아닌 '독립 구현'으로 등록한다.

### 2.5 코드와 데이터의 문서 차이 및 확인할 결함

[확립] DPDP README의 영어 상태 설명에는 loaded=3, delivered=4가 적혀 있으나 중국어 설명은 loaded=2, delivered=3이고, 영어 예시 자체에도 2가 쓰인다. 기술 원문도 0 초기/1 공개/2 적재/3 배송으로 정의한다. 이는 문서 불일치로 확인된 것이고 실제 실행 코드가 어느 값인지 이번에는 실행 검증하지 않았다. README와 원문: https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://arxiv.org/pdf/2202.01256 .

[제안] 상태 enum은 원문 문자열을 믿고 이식하지 말고 실행 코드와 작은 1주문 이벤트 추적으로 확인한다. 출발/적재/도착/하역/작지 종료의 상태 매핑, 단위, 동률 도크 처리, 이미 약정된 경로와 미래 주문 누수를 계약으로 저장한다. 주최자 기술보고서는 같은 시각에 한 도크를 두 차량이 요청하면 무작위 선택할 수 있다고 설명한다. 동일 seed의 원형 실행이 일치하는지 확인하며, RNG 공유 방식은 이번 공개 자료에서 not found. https://arxiv.org/pdf/2202.01256 .

## 3. 독립 재현에서 이미 발생한 실패: 도크 용량을 바꾸면 성능 비교가 무너진다

Horváth & Kis (2025), *On recent computational results for a dynamic pickup and delivery problem*, Memetic Computing 17, article 27. https://doi.org/10.1007/s12293-025-00462-6 ; 공개 논문 https://link.springer.com/article/10.1007/s12293-025-00462-6 .

[독립 재현] 연구자들은 기존 Zhou et al.의 memetic algorithm 논문이 Huawei 원형 DPDP를 풀었다고 서술했지만 도크 수 제한이 빠져 있다는 문제를 제기했다. 같은 공개 인스턴스와 은상·동상 코드를 원래 조건(공장별 도크 6개)에서 실행하고, 다시 100개로 늘려 사실상 무한 도크 조건을 만들었다. 후자의 결과가 기존 논문이 보고한 비교군 점수와 일치했다. 독립 연구는 도크 제한을 없앤 문제 자체는 연구할 수 있으나 원형과 동일한 것으로 보고해서는 안 된다고 결론지었다.

| 구분 | 원형 재현 | 완화 문제 | 관측 결과/제약 |
|---|---|---|---|
| 도크 수 | 6/공장 | 100/공장 | 최대 차량 100이므로 사실상 무한 |
| 그룹 1–2 | 차량 5대 | 차량 5대 | 도크 제한이 성능에 영향을 주지 않는 조건 |
| 은상 | 원형 점수 | 완화 점수 | 전체 요약에서 95% 개선 |
| 동상 | 원형 점수 | 완화 점수 | 전체 요약에서 88% 개선 |
| 금상 | 9분 제한의 비결정적 실행 | 재현에서 제외 | 정확히 같은 평균 재생산을 보장할 수 없음 |
| 은상 그룹 2 | 8개 중 7개에서 기술 제약으로 실패 | 별도 수정 | simulate_environment.py 128–130행 제거 후 연구자가 실행 |

수치 및 조건: 위 논문 §§2–4 및 Remarks 1–2, https://link.springer.com/article/10.1007/s12293-025-00462-6 . 95%, 88%는 저자들이 보고한 요약 개선값으로 정책 개선율이 아니다. 개별 인스턴스 차이는 논문 표 3에 있다. 이 보고서에서 표 전체 수치를 독립 추출하여 재계산한 것은 아니다. 기존 memetic 구현의 공개 실행 패키지는 이 독립 연구에서 찾을 수 없었다고 기록되어 있다.

이는 simulator bug와 모델 정의 차이를 구별할 좋은 증거다. 기존 논문의 비교 환경이 완화되어 있었다는 독립 재현 주장과 은상 실행 실패에 사용한 패치는 확인된 문헌 사실이다. 원래 시뮬레이터 모든 버전에 결함이 있다고 단정하거나 의도적 조작이라고 추정하지 않는다.

[제안] 다음 식으로 환경 효과와 정책 효과를 분리한다. π는 정책, e는 환경, J는 낮을수록 좋은 점수라고 하자.

$$\Delta_{\rm policy}(e)=J(\pi_L,e)-J(\pi_B,e),\qquad \Delta_{\rm env}(\pi)=J(\pi,e_{\rm relaxed})-J(\pi,e_{\rm original}).$$

정책 비교는 반드시 같은 e에서 한다. 두 개의 Δ가 크거나 상호작용이 있으면, 환경을 바꾼 결과를 학습 효과로 부를 수 없다. 예를 들어 TAKT의 도크 수, 배치 시작 조건, 강제 빈 복귀, 운전자 법규, 작지 닫힘 정의를 정책 옵션으로 함께 바꾸어 비교했다면 그 팔은 복합 개입이며 단일 학습 효과의 증거가 아니다.

[제안] 도크 6/100 반례를 원본/완화 라벨이 붙은 두 시험으로 재현하고, 우리 판에는 실제 설정의 도크 용량 D_p와 스트레스 용량을 구분한다. 6/100을 우리 공장 실측 용량으로 수입하지 않는다. 원형 비교에서 예상치 못한 오류가 나면 실패 기록을 먼저 남기고 패치 전후 hash 및 결과를 따로 등록한다. 그 결과를 성공 사례의 평균에서 삭제하지 않는다.

## 4. 제조업 RL의 정량적 신규 근거: Ma et al. 2021 재현 가능성 심사

Ma, Hao, Hao, Lu, Liu, Tong, Yuan, Li, Tang & Meng (2021), *A Hierarchical Reinforcement Learning Based Optimization Framework for Large-scale Dynamic Pickup and Delivery Problems*, Advances in Neural Information Processing Systems 34. 공식 원문: https://proceedings.neurips.cc/paper_files/paper/2021/hash/c6a01432c8138d46ba39957a8250e027-Abstract.html ; PDF: https://proceedings.neurips.cc/paper_files/paper/2021/file/c6a01432c8138d46ba39957a8250e027-Paper.pdf .

### 4.1 논문의 알고리즘과 실험 자산

상위 에이전트는 주문을 지금 풀 것인지 모아 둘 것인지 판단하고, 하위 에이전트는 greedy 초기해를 만들고 휴리스틱 연산자를 학습하여 개선한다. 논문은 하위 정책의 GNN 및 REINFORCE 훈련을 설명한다. 즉 RL이 트럭의 모든 물리 행동을 직접 출력한 것이 아니라 조합최적화와 결합한 방식이다. 비교군은 10분 고정주기 greedy, 10분 ALNS, 주문 단위 DQN+greedy(E2ERL), 미래 주문을 예측하는 ST-DDGN, 작은 정적 문제의 사후 정보 MIP. §4.1–4.2, 위 PDF.

| 항목 | 저자가 명시한 조건 |
|---|---|
| 인스턴스 크기 | 15 주문/5대, 50/5대, 300/20대, 1,000/50대 |
| 분할 | 각 크기 10개 자료, train 7개/test 3개 |
| 결정 간격 | 10분 |
| 온라인 계산 | 비교군 및 하위 최적화 회차당 최대 10분 |
| 종료 | 모든 주문 배차 및 완료까지 |
| 반복 | 각 알고리즘 10회, 평균과 분산 |
| 사후 최적해 | 15 및 50 주문의 정적 문제에서 시도, 실제 온라인 비교가 아님 |

출처: 위 PDF §4.1–4.2. 상위 에이전트와 하위 에이전트의 정확한 wall-clock 총예산 정산, 현재 저장소 버전에서 저자 체크포인트와 학습 시드 전부의 공개 다운로드, 각 실험 파일의 해시 및 모델 라이선스: not found. 논문 학회 페이지에는 supplement 링크와 공개 원문이 있으며 공개 simulator를 언급하지만, 이 보고서에서는 논문의 정확한 실행 패키지를 직접 구동하거나 ICAPS 전체 64개 인스턴스와 바이트 단위 동일성을 확인하지 못했다. 시뮬레이터 공개가 모든 학습 자산 공개를 뜻하지 않는다.

### 4.2 표 1을 이용한 강한 비교의 최소 재현 목표 (c)

PDF 8쪽 표 1을 확인했다. 다음은 선택된 세 시험의 평균 목적값이다. 원문의 Obj Impro는 greedy 기준이므로, ALNS 또는 표 안의 가장 낮은 다른 정책을 기준으로 재계산한 열을 추가했다. 아래 세 인스턴스는 표 1의 모든 정책에 대해 overtime=0이어서 목적값은 차량 평균 이동거리와 같으며 km 척도다. 출처: 위 PDF Table 1.

| test | greedy | ALNS | E2ERL | ST-DDGN | 계층 RL | greedy 대비 논문 개선율 |
|---|---:|---:|---:|---:|---:|---:|
| 50-1 | 109.30 | 107.95 | 96.56 | 108.95 | 93.70 | 14.27% |
| 300-1 | 147.78 | 137.31 | 158.39 | 131.99 | 122.42 | 17.16% |
| 1000-1 | 183.04 | 174.68 | 180.36 | 171.09 | 159.18 | 13.04% |

$$g(B,L)=100\frac{J_B-J_L}{J_B}\ \%, \quad J_B>0.$$

| test | ALNS 대비 재계산 | 표 안의 최강 다른 정책 대비 재계산 |
|---|---:|---:|
| 50-1 | 약 13.20% | 약 2.96% (E2ERL) |
| 300-1 | 약 10.84% | 약 7.25% (ST-DDGN) |
| 1000-1 | 약 8.87% | 약 6.96% (ST-DDGN) |

이는 논문 표의 반올림 평균값에서 본 보고서가 계산한 값이다. ALNS 대비 8.87–13.20%, 표 안 최강 비교군 대비 2.96–7.25%는 이 세 인스턴스에서만 성립하는 범위이며 전체 테스트 세트의 CI가 아니다. 특히 300-1의 주문별 E2ERL은 greedy보다 7.18% 나빴다고 표가 보고한다. 이는 학습형 선택이 항상 유리하지 않다는 같은 논문 내부의 반대 사례다. 통계적으로 독립적인 CI, 대회 금상 대비 수치, 조립라인 정지 감소, TAKT 예상 비용 감소는 not found. PDF §4.3 및 Table 1: https://proceedings.neurips.cc/paper_files/paper/2021/file/c6a01432c8138d46ba39957a8250e027-Paper.pdf .

계산 예산 역시 주의해야 한다. 논문 표 2–3의 정적 최적화 실험은 시간/스텝 제한 없이 실행한다. 예를 들어 50주문 정적 사례의 하위 RL 실행은 1,459.23 s, 1,152.64 s, 1,998.09 s로 각각 10분보다 길다. 이를 온라인 회차 지연이라고 읽으면 안 된다. 정적 Gurobi 50주문 비교는 100시간 후에도 결과를 얻지 못했다고 저자들이 기록한다. 이 결과는 온라인 최적성 증명이 아니며 우리 판의 CPU/GPU 지연을 예측할 수도 없다. 출처: 같은 PDF §4.4.1, Table 2–3.

### 4.3 현장 전이: 실제 산업 적용이 있어도 반사실 데이터는 없다

[조건부] 논문 §5는 Huawei 공급망 배차 시스템에 적용한 결과를 제공한다. 2020년 11–12월은 이전 10분+greedy, 2021년 1–4월은 신규 정책이며 차량과 노드는 동일하게 통제했다고 저자들이 설명한다. 같은 기간의 두 무작위 집단으로 주문을 나누기 어렵다는 이유로 동시 A/B 시험 대신 교체했다. 평균 지각 및 차량 이동거리 감소를 보고하지만 계절·수요 믹스·다른 운영 변화의 영향을 배제하는 독립 동시 통제시험은 아니다. 그림 5의 원자료 및 정량 CI를 별도로 확인할 공개 운영 로그는 not found. https://proceedings.neurips.cc/paper_files/paper/2021/file/c6a01432c8138d46ba39957a8250e027-Paper.pdf .

이것은 일반론 원문에 추가해야 할 중요한 제조업 현장 사례이지만, 공개 replay의 관점에서는 원자료 부재로 독립적으로 완전 재현할 수 없다는 판정이다. 실행 정책이 바뀌기 전후의 결과만으로 개별 시점에서 이전 정책을 사용했을 경우의 비용을 직접 관찰한 것이 아니다. 따라서 TAKT의 시뮬레이션 우위와 OEM 현장 우위는 여전히 별개다.

## 5. 동적 요청 공개 및 분포 변화에 특화된 공개 데이터

### 5.1 Kilby DVRP — 작은 공개 회귀 시험

Michał Okulewicz (2021), *DVRP Kilby's instances for Dynamic Vehicle Routing Problem*, Mendeley Data V5, DOI 10.17632/3fwc3twwn6.5. https://data.mendeley.com/datasets/3fwc3twwn6/5 . 관련 최적화 연구: Okulewicz & Mańdziuk (2019), Swarm and Evolutionary Computation 48:44–61, https://doi.org/10.1016/j.swevo.2019.03.008 .

- 입수: 데이터 페이지의 Download All, V5 고정. CC BY 4.0 명시, https://creativecommons.org/licenses/by/4.0/ . 인용과 변경 표시 등 조건을 지킨다. 코드 라이선스는 데이터 라이선스와 별도.
- 규모: 22개 동적 VRP 인스턴스. Christofides/Taillard/Fisher 정적 사례를 Kilby와 Montemanni가 동적 사례로 변형한 자료다. 위치 좌표, 수요, 출현 시각을 제공한다. 파일 byte 및 원형 코드 전체 환경: not found.
- 알려진 재현 조건: 데이터 페이지는 cut-off time의 수동 설정이 필요하며 여러 연구에서 0.5를 썼다고 설명한다. 이 값은 시작부터 알려지는 요청의 경계를 결정한다. 물리 tick 변환과 경계에서의 요청 공개 순서를 명시할 것.
- 무엇을 검증: 미래 요청 누수, 동적 이벤트 입력, 재계획 제한, 비학습 메타휴리스틱과의 비교.
- 무엇을 못 검증: 실제 OEM 재고·도크·운전자·생산 정지, 실현 교통오차. 데이터의 독립 물리 실측이라는 근거 not found.
- 결함/주의: cut-off 설정이 다르면 다른 온라인 문제다. 전체 바이트 무결성과 코드 결함 목록은 not found. 데이터 설명 및 조건: https://data.mendeley.com/datasets/3fwc3twwn6/5 .

### 5.2 Jeong & Chae DPDP — 납기 유형과 주문 집중도 변화

Dongjin Jeong & Junjae Chae (2024), *Problem data for Dynamic Pickup and Delivery Problem (DPDP)*, Mendeley Data V1, https://data.mendeley.com/datasets/5h526jk8j9/1 ; DOI https://doi.org/10.17632/5h526jk8j9.1 .

- 입수: Download All, CC BY 4.0. 원천은 van Lon & Holvoet (2015) 자료를 수정한 형태라고 데이터 저자가 설명한다. 전체 디렉터리 수, zip byte, 함께 배포된 최적 정책 가중치 및 학술 논문 상세 성적표는 not found.
- 규모: Rep 폴더 하나가 하나의 시나리오이며 각 360개 주문. Timely ratio, Dynamism, Rep 세 축을 사용한다. within 주문은 지정시각까지 도착, timely 주문은 지정시각에 도착해 작업 수행을 목표로 한다. 저자 설명에서 dynamism이 낮으면 주문 간격이 짧게 집중되고 1에 가까우면 시간대 전체에 균등해진다. 다른 논문에서 쓰는 동적성 지표와 수치 의미가 동일하다고 가정하지 않는다.
- JSON에는 currOrder, vehicleList, prevOrderList, vehicleScheduleList, vehicleLocation가 들어 있다. **저자가 연구에 currOrder를 사용하라고 명시한다.** 나머지 차량 상태·경로는 특정 과거 정책이 만든 궤적일 수 있으므로 새 정책의 시뮬레이션 상태를 그 값으로 덮어쓰면 안 된다. 이는 본 보고서의 누수 방지 제안이다.
- 검증 가능: 동일 주문 스트림에 대해 주문 군집도·납기 유형 변화에 따른 정책 안정성. 검증 불가: 현장 JIS 납품 분포의 정확성, 조립 정지, 운행 법규, 물리적 AGV 충돌.
- 문서에서 검증된 데이터 자체의 알려진 오기/누락 목록은 not found. 데이터 및 라이선스: https://data.mendeley.com/datasets/5h526jk8j9/1 .

[제안] 요청 스트림은 시간 r_i 이전에는 정책에 숨기고, 이벤트 도착 시점에 currOrder만 제공한다. 학습 환경이 기록된 차량 상태가 아닌 자체 상태를 생성하도록 한다. 원본 데이터 고유의 납기 유형을 우리 작지 납기와 혼동하지 않는다.

### 5.3 RinSim — 동적 물류 실험 도구

Rinde R. S. van Lon & Tom Holvoet (2012), *RinSim: a simulator for collective adaptive systems in transportation and logistics*, IEEE SASO, 231–232; 공식 홈페이지 https://rinsim.rinde.nl/ ; 인용·라이선스 https://rinsim.rinde.nl/about/ .

- Apache-2.0 소프트웨어, Java 7 이상 및 Maven Central 배포를 공식 문서가 설명한다. 라이선스 원문 https://www.apache.org/licenses/LICENSE-2.0 .
- 동적/정적 pickup-and-delivery, VRP, AGV 경로, 중앙집중/분산 알고리즘, 시나리오 이벤트 저장/로드, 요인 실험과 통계 수집을 지원한다고 공식 문서에 명시되어 있다. 버전별 Zenodo 보존도 안내한다.
- 데이터 규모: 시나리오 생성 API의 문제 크기는 설정에 따라 다름. 전체 사전 생성 인스턴스 수, 현재 빌드 성공, 실운영 OEM 자료, 최신 의존성 호환성은 not found. 생성 환경이라는 특성상 훈련/시험 인스턴스를 별도로 생성할 수 있지만 그 분포의 실제 공장 적합성은 독립 검증해야 한다.
- 검증 가능: 고정 이벤트 스트림과 정책 분리, 중앙/분산 방식 비교, 실제 시간 예산과 모의 시간의 구분. 검증 불가: TAKT 재고·BOM·정지/지각·차량 경제 장부 그 자체.
- 확인된 특정 RinSim 버전 오류는 not found. 공식 문서가 오래된 Java 요구조건을 제시하므로 현대 개발 환경에서의 빌드 성공을 전제하지 않는다. https://rinsim.rinde.nl/ ; https://rinsim.rinde.nl/about/ .

## 6. 생산 및 재고가 연결된 문제에 대한 외부 참조 — 차량 거리만 이겨서는 안 된다

### 6.1 Multi-product multi-vehicle inventory-routing (MP-MV-IRP)

Leandro C. Coelho & Gilbert Laporte (2012), *A Branch-and-Cut Algorithm for the Multi-Product Multi-Vehicle Inventory-Routing Problem*, 저자 인스턴스 페이지: https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ .

해당 페이지에는 인스턴스, 기지해, XLS 결과, 인스턴스 README, C++ 로딩 코드가 연결되어 있다. 저자가 공급자 보유비용을 없애고 공급량이 무한한 변형의 해도 별도 제공한다. 원형과 이 변형의 답을 섞으면 안 된다. 다운로드 안내는 확인했으나 zip 내부와 전체 인스턴스 수, 세부 라이선스, 현재 빌드 성공은 not found. 공개 파일이지만 상업용 내장/재배포는 별도 허가를 확인해야 한다. 원 논문의 저널/권호 및 DOI는 이번 열람에서 확정하지 못했으므로 not found로 둔다.

[제안] 이 계열에서 먼저 우리 재고 원장의 물량 보존을 검증한다. 한 기간의 기본 재고식은 다음과 같다.

$$I_{pi,t+1}=I_{pi,t}+x^{\rm in}_{pi,t}-x^{\rm out}_{pi,t}+y^{\rm prod}_{pi,t}-u^{\rm consume}_{pi,t}.$$

I는 공장 p의 품목 i 재고 [개], x는 입출고 [개/기간에 발생한 수량], y는 생산, u는 소비. 기준 시점은 기간 시작/종료로 통일하며 도착 중 물량은 아직 I에 포함하지 않는다. 위 식은 우리 엔진을 위한 보존식이며 특정 IRP 논문의 식을 그대로 인용한 것이 아니다. 원형 MP-MV-IRP의 공급 재고 제한과 무한 공급 변형이 따로 제공된다는 점을 이용해 공급 유한성 및 창고 용량이 결정을 바꾸는지 검사한다. 이 자료의 해를 다단 BOM 작지 생산의 최적해로 쓰지는 않는다.

### 6.2 Two-echelon production-routing problem (2E-PRP)

Cleder M. Schenekemberg, Cassius T. Scarpin, José E. Pécora Jr., Thiago A. Guimarães & Leandro C. Coelho, *The two-echelon production-routing problem*, European Journal of Operational Research 288(2):436–449 (2021년 권호). 저자 배포 페이지: https://www.leandro-coelho.com/two-echelon-production-routing-problem/ .

- 입수: Instances of the two-echelon PRP, Results two-echelon PRP 링크. 이 페이지에는 비교용 multi-vehicle PRP의 50/100 고객 결과와 타 연구 인스턴스 결과 링크도 있다. 50/100은 해당 링크의 다른 multi-vehicle PRP 결과 규모이며 자체 2E-PRP 전체 인스턴스 수가 아니다.
- 파일 byte, 해당 신규 인스턴스의 정확한 수, 별도 데이터 라이선스, 원본 최적화 실행 코드와 라이선스: not found. 학술용 열람 및 사용 허가 확인 필요.
- 검증 가능: 생산·재고·수송을 함께 결정하는 작은 기간 집계 모형, 중간 단계의 재고 제약과 비용 산출, 알려진 해와 비교하는 oracle.
- 검증 불가: 실시간 확률적 사건, 자동차 조립 BOM의 동시 보완성, 도크 대기와 운전시간, RL의 일반화. 이러한 기능이 있다고 확인한 것은 아니다.

추가 공개 자산으로 Coelho의 two-echelon IRP with fleet management 페이지는 인스턴스 zip 및 2E-IRPFM/2E-MDIRP XLS 결과, 알고리즘 구성요소 성적을 연결한다. 공개 인스턴스 수·라이선스와 전체 논문의 수치는 not found. https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ .

### 6.3 새로운 현실형 IRP 및 온라인 비학습 비교

Skålnes, Ben Ahmed, Hvattum & Stålhane (2024), *New benchmark instances for the inventory routing problem*, EJOR 313(3):992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 . 기존 집합의 현실성 한계를 보완하기 위해 비정상 수요, 현실 크기의 차량, 여러 지리적 위치, 최대 12기간·200고객의 사례를 제시하며 최신 방법에도 어렵다고 저자들이 보고한다. 이번 접근에서 공식 논문 초록을 확인했으나 원본 인스턴스의 직접 다운로드 위치와 라이선스·전체 개수·byte는 not found. 그러므로 이 항목은 논문 기반 시험 설계 후보이지 입수 완료 자료가 아니다.

Coelho의 Online IRP algorithms 페이지는 Bertazzi, Chagas, Coelho, Laganà & Vocaturo의 *Online algorithms for the multi-vehicle inventory-routing problem with real-time demands* 연구의 Archetti 및 Skålnes 인스턴스별 상세 결과를 제공한다. https://www.leandro-coelho.com/online-irp-algorithms/ . 공개 결과는 온라인 재고 배차의 비학습 기준을 설계할 참고이고 원자료/코드 다운로드, 전체 문제 정의와 성능 수치, 라이선스 및 출판 권호는 not found. 결과만 배포된 경우 동일 엔진에서 재실행한 기준으로 인정하지 않는다.

### 6.4 보완성 oracle을 별도 추가해야 하는 이유

[내부 조건 및 제안] 우리 조립은 부품 전체가 있어야 배치를 시작하므로 수송 문제의 좋은 점수와 생산 장부의 좋은 점수가 일치하지 않을 수 있다. 외부 IRP 기지해에 없는 최소 반례를 독자적으로 생성한다.

$$B_p(t)=\min_{i:b_{pi}>0}\left\lfloor\frac{I_{pi}(t)}{b_{pi}}\right\rfloor.$$

b_pi [개/배치], I_pi [개], B_p [배치]. 부품 A/B가 모두 0이고 각각 1개가 필요한 경우 A만 1개 또는 B만 1개를 보내면 0배치, 두 부품을 함께 보내면 1배치다. 이를 외부 2E-PRP에 있는 생산·재고 구성요소의 검증과 병행한다. 실제 자동차 OEM 측정 사례로 주장하지 않는다. 내부 근거: 00-PROJECT-BRIEF.md 및 선행 Q123 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q123/webgpt.md ; 생산·재고·수송의 결합 시험 참고: https://www.leandro-coelho.com/two-echelon-production-routing-problem/ .

## 7. AGV 및 공유자원 학습 환경

### 7.1 TA-RWARE — 차량과 작업자 협업, 별도 경로 해법

Krnjaic, Steleac, Thomas, Papoudakis, Schäfer, To, Lao, Cubuktepe, Haley, Börsting & Albrecht (2024), *Scalable Multi-Agent Reinforcement Learning for Warehouse Logistics with Robotic and Human Co-Workers*, IEEE/RSJ IROS, 677–684, DOI https://doi.org/10.1109/IROS58592.2024.10802813 . 저자 공개 preprint https://arxiv.org/abs/2212.11498 ; 저자 그룹 서지 https://agents-lab.org/pub/ ; 공개 환경 https://github.com/uoe-agents/task-assignment-robotic-warehouse .

- 배포: Git clone 및 README 설치 안내; MIT LICENSE 표시. 데이터·학습 가중치 및 전체 훈련 알고리즘 구현의 별도 공개 조건/완전 재현 가능성은 not found. 환경 코드와 heuristic을 입수할 수 있다는 것과 논문 모든 정책의 checkpoint가 있다는 것을 구분한다.
- 규모: 환경은 배치 및 에이전트 수 가변. 공식 README의 예시는 240개 물품 위치, 12 AGV + 7 picker = 19 agents. 이 숫자는 전체 논문 시험 세트 크기가 아니다. 전체 훈련 및 시험 인스턴스 수/byte: not found.
- 관측: global 또는 partial 선택; 에이전트 현재 위치와 목표, AGV 적재·loading 상태, 선반 점유 및 요청 상태 등이 관측이다. picker의 목표 행동은 AGV의 배송 목표와 동일하지 않다. 선반/목표 위치를 선택하면 A* 경로 해법이 이동을 담당한다.
- 보상: 요청 선반을 배송하면 AGV reward 1, picker가 적재/하역에 협조하면 0.1, 완료한 요청은 균등 표본추출로 대체. 전체 성과는 order-lines per hour. 정확한 환산 tick 길이는 이번에 not found.

$$P=\frac{N_{\rm delivered\ order\ lines}}{T_{\rm simulated}\,[\mathrm{h}]}.$$

P 단위 order-lines/h. 분자는 픽된 주문 라인이지 차량 수나 생산작지 수가 아니다. 이 지표와 우리 OTIF는 다르다. 원천 환경/보상: https://github.com/uoe-agents/task-assignment-robotic-warehouse .

[조건부] 저자 연구는 계층형 MARL이 여러 창고 구성에서 기성 휴리스틱 두 가지보다 pick rate를 개선했다고 보고한다. 저자 원문 초록 및 기관 서지를 확인했다. 최종 IROS 버전의 정확한 모든 성능 수치·통계 CI·강한 전역 MIP/최적화 기준과의 차이는 not found. https://arxiv.org/abs/2212.11498 ; https://agents-lab.org/pub/ .

[알려진 제한] README에 A* 기반 이동의 재계획 중 교착이 발생할 수 있으며 일정 시간 재경로 계산을 시도하고 실패하면 에이전트를 다시 가용 상태로 두는 방식이 명시되어 있다. 이는 실제 충돌 안전성 보증이 아니라 시뮬레이터 모델의 처리 방식이다. 이 정의를 그대로 실제 AGV 제어기에 사용하지 않는다. 문서에 요청 재생성의 균등분포가 명시된 만큼 실제 피킹·생산 요청의 시간 상관성을 검증할 수 없다. https://github.com/uoe-agents/task-assignment-robotic-warehouse .

[제안] 우리 판의 트럭과 도크/상하차 설비가 각각 공유 자원임을 고려해, 차량마다 독립적으로 최선 후보를 선택하는 팔과 공유 도크를 고려하는 중앙 배차 팔을 비교한다. TA-RWARE에서 보듯 학습으로 목표를 할당하고 경로·제약을 전통 알고리즘이 담당하게 하는 분리 구조를 참고한다. 그러나 픽커 협업 환경을 공장 간 운전시간·생산 제약의 실측 데이터로 간주하지 않는다.

### 7.2 RHCR 및 RL-RH-PP — 경로 혼잡 완화의 강한 전통 비교군

Li, Tinka, Kiesel, Durham, Kumar & Koenig (2021), *Lifelong Multi-Agent Path Finding in Large-Scale Warehouses*, AAAI 35(13):11272–11281. https://doi.org/10.1609/aaai.v35i13.17344 . RHCR은 도착하는 목표를 처리하기 위해 windowed MAPF를 rolling horizon으로 푸는 비학습 방법이다. 논문은 simulated warehouse에서 최대 1,000 에이전트(빈 칸의 38.9%)까지 기존 방법 대비 좋은 결과를 보고한다. 해당 규모는 경로 충돌 문제의 수치이며 화물 주문/차량 배차 규모가 아니다.

Zheng, Ma, Araki, Chen & Wu (2026), *Learning-guided Prioritized Planning for Lifelong Multi-Agent Path Finding in Warehouse Automation*, Journal of Artificial Intelligence Research 85. https://doi.org/10.1613/jair.1.20611 ; https://arxiv.org/abs/2603.23838 ; 구현 https://github.com/MikeZheng777/RL-RH-PP .

- 입수: 공식 코드 저장소에 C++ MAPF solver, Python PPO agent, GNN/attention policy, Gym wrapper, 훈련 entry train.py, seed 및 map 설정을 제공한다. maps/symbotic.map과 maps/kiva.map 및 사전 계산 heuristic table이 명시되어 있다. 전체 인스턴스 수·파일 byte·최종 체크포인트 공개 여부 및 별도 라이선스는 not found.
- 라이선스: README에서 RHCR 유래 src/inc가 USC Research License 대상이라고 명시한다. https://github.com/MikeZheng777/RL-RH-PP/blob/main/license.md . 소프트웨어 전체가 MIT라는 근거 not found. 연구 라이선스의 조건을 확인하기 전 상업 제품에 통합하지 않는다.
- 방법: RL이 prioritized planning의 우선순위를 결정하고 실제 경로는 전통 경로 계획기가 구성한다. 저자들은 여러 에이전트 밀도·계획 horizon·레이아웃에서 throughput 개선과 일반화를 보고한다. 이번 열람은 논문 초록 및 공식 구현 문서를 확인한 수준이므로 정확한 수치 범위 및 현장 A/B, 독립 재현 결과는 not found.
- 검증 범위: 혼잡 시 우선순위 학습과 deterministic path planner 결합. 검증 불가: 어떤 물품을 어느 공장으로 보낼지, 부품 정지 비용, 운전자 운행 규칙 및 미완료 작지 지각.

[제안] 보드의 도로 혼잡이 물류 성능의 병목인지 먼저 계측한 후에만 MAPF/우선순위 연구를 적용한다. 혼잡이 주로 도크에서 발생하는 경우에는 RHCR 경로 우위가 그대로 배차 우위를 뜻하지 않는다. 참고: https://doi.org/10.1609/aaai.v35i13.17344 ; https://doi.org/10.1613/jair.1.20611 ; 도크 제한의 실제 반례 https://doi.org/10.1007/s12293-025-00462-6 .

### 7.3 신규 후보: Lay2Graph-MAPD 공개 인스턴스

Justus Knierim (2026-05-22), *Benchmark Instances for Multi-Agent Pickup and Delivery Problems in Intralogistic Systems*, Zenodo, https://doi.org/10.5281/zenodo.20159708 ; https://zenodo.org/records/20159708 .

- 파일 Benchmark_Data_Set_MAPD.zip 2.4 MB, 공개 메타데이터의 MD5 7d705cd8e97671cd1c2163e254869b76. warehouse, cross-docking, matrix layout, LIF 경로 그래프, 주문 빈도별 order files, fleet size/initial AMR position system state 파일. 전체 인스턴스 수와 구체 라이선스 값은 접근한 메타데이터에서 not found. zip을 내려받아 검증하지 않았다.
- 관련 논문 제목은 *Lay2Graph-MAPD: A Modular Framework with Layout-Aware Graph Generation for Multi-Agent Pickup and Delivery Problems*로 데이터 페이지에 명시되어 있으나 정식 venue, DOI 및 학습 정책 우위 수치는 not found.
- 검증 가능: 물류 레이아웃 유형 변화, 경로 그래프 변환, 차량 초기 상태와 주문 분리. 검증 불가: 실제 트럭의 도로·법규, 재고·생산 경제성과 학습 정책 우월성. 아직 초기 후보로만 등록한다.

## 8. 강한 기준 최적화 코드와 공통 학습 구현

### 8.1 PyVRP / Bench / Instances — 정적 routing 성능의 독립 기준

Wouda, Lan & Kool (2024), *PyVRP: A High-Performance VRP Solver Package*, INFORMS Journal on Computing, https://doi.org/10.1287/ijoc.2023.0055 ; 저자 공개 원문 https://arxiv.org/abs/2403.13795 .

- 코드 https://github.com/PyVRP/PyVRP ; Benchmark runner https://github.com/PyVRP/Bench ; 인스턴스와 best-known solutions https://github.com/PyVRP/Instances ; 공식 benchmark 결과 https://pyvrp.readthedocs.io/en/stable/setup/benchmarks.html .
- 논문은 Python + 성능 중요부 C++, MIT, HGS 기반 구현을 기술한다. 해당 알고리즘의 2021 DIMACS VRPTW 및 EURO 2022 정적 트랙 1위를 보고한다. Bench와 Instances 저장소도 공식 조직에 MIT로 표시된다(https://github.com/orgs/PyVRP/repositories). 외부 원천 인스턴스 개별 라이선스는 별도 확인. 데이터 세트의 전체 수/byte는 not found.
- 현재 조사에 이용한 벤치마크 문서(2026-08-19, v0.14.0 행)는 이후 버전에서 구현 알고리즘과 종료 기준이 변경될 수 있음을 설명한다. 논문의 HGS를 모든 최신 버전의 내부 구현과 동일하다고 가정하지 않는다.
- 설치 및 재현 예: Bench README는 Python >=3.10을 요구한다.

    pip install git+https://github.com/PyVRP/Bench.git
    bench solve path/to/instances/*.vrp --seed 1 --max_runtime 60

  버전 고정에는 bench install --revision COMMIT_SHA, 결과 비교에는 --solutions, --round_func를 사용한다. 이 명령은 공개 문서 사용례를 참고한 것으로 이번 실행은 하지 않았다. https://github.com/PyVRP/Bench .

기지해 gap은 다음과 같이 정의해서 비교한다.

$$G=100\frac{J_{\rm feasible}-J_{\rm BKS}}{J_{\rm BKS}}\%,\quad J_{\rm BKS}>0.$$

J_BKS는 같은 버전·목적·거리 반올림 규칙에 대한 best-known solution이다. BKS가 최적성 증명된 값은 아닐 수 있으며 음의 gap은 더 좋은 해일 수 있다. 기지해 버전과 solver 종료 조건을 같이 기록한다.

| PyVRP v0.14.0 공식 10 seed 평균 gap | 결과 |
|---|---:|
| CVRP | 0.31% |
| VRPTW | 0.65% |
| PCVRPTW | 0.18% |
| MDVRPTW | 0.81% |
| PDPTW | 0.45% |

출처: 공식 벤치마크 표, https://pyvrp.readthedocs.io/en/stable/setup/benchmarks.html . 이 수치들은 같은 표의 버전별 best-known 기준 상대 gap이다. 서로 다른 문제를 섞은 평균으로 우리 판의 비용 예상값을 산정할 수 없다.

[알려진 결함/비교 주의] PyVRP 문서가 직접 기록한 사항: prize-collecting의 v0.7.0 이전 결과에 parsing error가 있어 정정했고, MDVRPTW에서 v0.13.0에 종료 기준을 변경했다. Google OR-Tools v9.10.4067의 비교는 seed 지정 인터페이스 때문에 한 seed를 썼다고 별도 주석이 있다. 따라서 과거 표의 gap을 모든 버전에 같은 예산으로 측정한 독립 결과처럼 비교하지 않는다. https://pyvrp.org/stable/setup/benchmarks.html ; https://pyvrp.readthedocs.io/en/stable/setup/benchmarks.html .

[제안] PyVRP는 단일 rolling-horizon의 공개된 운송요청 라우팅 하위문제나 정적 참조해에 사용한다. TAKT의 공유 도크, 생산 보완성, 재고 reservation, 운전 법규는 별도의 후보 생성·제약 검사 및 평가 엔진에 남겨 둔다. 표준 VRPTW 풀이를 전체 자동차 인바운드의 최적화라고 부르지 않는다. 소규모에는 exact solver로 선택 후보를 열거하거나 MILP를 구성해 실제 최적성 인증을 별도 보관한다.

### 8.2 RL4CO — 학습 구현 비교의 공통 발판

Berto, Hua, Park et al. (2025), *RL4CO: An Extensive Reinforcement Learning for Combinatorial Optimization Benchmark*, ACM KDD '25, 5278–5289, https://doi.org/10.1145/3711896.3737433 ; 기관 공개 논문 https://hdl.handle.net/1721.1/162622 ; 코드 https://github.com/ai4co/rl4co ; 문서 https://rl4co.readthedocs.io/en/latest/ .

- 규모: 출판 논문 기준 27개 조합최적화 환경, 23개 기준 구현. 라이브러리 규모가 공개된 실제 공장 데이터의 크기와 같은 것은 아니다. 현재 버전의 전체 인스턴스/모델 크기 및 학습 시간은 not found.
- 라이선스: 코드 MIT, 논문 기관본 CC BY 표기. 서드파티 데이터 및 모델 권리는 별도 확인.
- 입수: 저장소 clone, 문서에 따라 TorchRL/PyTorch Lightning/Hydra 기반 환경 구성. 별도의 solver backend, 설치 버전, GPU 및 체크포인트를 고정한다. 설치 성공/최종 모델 재생성은 not found.
- 검증 가능: constructive policy와 기존 해 개선 policy의 공통 실험 설정, 정적 조합최적화 문제에서 모델 구조의 비교 및 자체 환경 어댑터. 검증 불가: 미래가 숨겨진 실제 공장 운영, OEM 경제 장부, 실제 운전법 준수. 라이브러리의 routing 환경이 자동으로 우리 SMDP와 동등한 것은 아니다.
- 알려진 특정 버전의 오류와 해당 오류 영향 수치는 not found. 지원 환경 수만 보고 정확성이나 우월성을 인정하지 않는다. 원문 및 공식 저장소/문서 참조.

[제안] TAKT의 1차 학습 팔은 공통 후보 집합 B(s)를 받고 점수/선택만 출력하게 한다. 기존 route builder가 생성한 경로를 개선하는 모델과 처음부터 생성하는 모델은 행동 권한이 다른 실험으로 구분한다. Berto et al. 라이브러리는 이 구조 실험에 활용할 수 있으나 최적화 비교군은 별도로 PyVRP·DPDP 수상 방식 등을 사용한다.

## 9. 현실적인 운송시간과 현장 경로 학습 자료

### 9.1 BonnTour — 시간의존 이동시간 검증

Blauth, Held, Müller, Schlomberg, Traub, Tröbst & Vygen (2024), *Vehicle routing with time-dependent travel times: Theory, practice, and benchmarks*, Discrete Optimization 53:100848, https://doi.org/10.1016/j.disopt.2024.100848 . 원본 아카이브 https://doi.org/10.60507/FK2/X22BKR ; 기관 메타데이터 https://bonndata.uni-bonn.de/catalog/datasets/10.60507/FK2/X22BKR/ ; upstream README https://gitlab.com/muelleratorunibonnde/vrptdt-benchmark/-/blob/main/README.md .

- 규모: 기관 공개 메타데이터의 V1.0 tar.bz2 = 5,452,745,131 bytes, MD5 8577cdadb01da914d879b89b536e3496; git revision 1306f4b22a5ecf3307ed에 해당한다. 배포된 해결 결과 포함.
- 라이선스: CC BY-NC 4.0. OSM 기반의 ODbL과 Uber Movement 속도 자료의 비상업 조건을 별도로 고려한다. OSM의 공개 권리 표기: https://www.openstreetmap.org/copyright ; CC BY-NC: https://creativecommons.org/licenses/by-nc/4.0/ .
- 별도 변환 자료 MAMUT-routing의 Blauth2024 가족은 10개 도시, 각 10/500/1000/2000 고객 크기의 delivery-only 자료를 제공하고 변환본 또한 CC BY-NC 4.0이라고 명시한다. 이는 전체 BonnTour 자료 수를 의미하지 않는다. https://github.com/ANR-MAMUT/MAMUT-routing-TDVRPTW-Blauth2024 ; https://mamut-routing.univ-ubs.fr/docs/benchmarks/families/tdvrptw/blauth2024/ .
- 알려진 재현 제약: 변환 프로젝트는 원천 Uber Movement가 종료되어 원래 속도 데이터를 다시 내려받아 구축할 수 없다고 문서화한다. 이번 조사에서 원천 사업자의 종료 공지 원문은 not found. 그러므로 공개 아카이브 스냅샷을 보존하는 접근이 적절하고, 원본 재구성 성공은 주장하지 않는다. 기관 아카이브의 재접속은 cache miss가 났으며 메타데이터 검색 결과 및 upstream/변환 README를 사용했다.

시간의존 도로 모델의 기본 검증량:

$$A_{ij}(t)=t+\tau_{ij}(t),\quad t_1\le t_2\Rightarrow A_{ij}(t_1)\le A_{ij}(t_2).$$

A_ij 도착시각, τ_ij(t) 출발시각 t의 이동시간(동일 시간 단위), 뒤의 조건은 FIFO arrival function이다. 시각별 실현 통행시간을 미래에 이미 아는 값으로 정책에 주지 않고 공표된 예측과 실현값을 분리한다. 원천 연구는 piecewise linear arrival functions 및 monotonicity를 유지하는 근사 방법을 다룬다. https://doi.org/10.1016/j.disopt.2024.100848 .

[제안] 이 자료는 이동시간 보간·시간대별 계획의 물리 일관성을 검증하는 데 적절하다. 실제 Leipzig/Regensburg/Mikawa/Asan/Spartanburg의 화물 트럭 속도, 전용 도로 제한, 주행/휴식 이력, 부품 도크 도착시간 분포는 확인한 자료에 없으며 not found. 도시 택시/도로 속도를 OEM 구내 트럭 물리의 정확성으로 수입하지 않는다.

### 9.2 Amazon Last Mile Routing Research Challenge — 관찰된 행동의 예측과 운영 정책 효과의 차이

Merchán, Arora, Pachon, Konduri, Winkenbach, Parks & Noszek (2022), *2021 Amazon Last Mile Routing Research Challenge: Data Set*, Transportation Science, https://doi.org/10.1287/trsc.2022.1173 ; 공식 저자 소개 https://www.amazon.science/publications/2021-amazon-last-mile-routing-research-challenge-data-set ; AWS 데이터 https://registry.opendata.aws/amazon-last-mile-challenges/ .

- 규모: 미국 5개 대도시권의 2018년 역사적 경로 9,184개, 학습 6,112 / 평가 3,072. 경로·정차지·소포 수준 특성, 이동시간 행렬, 실제 방문순서, 시간창과 서비스정보. 위치는 익명화를 위해 변형되었고 식별자는 재생성되었다.
- 라이선스: 자료 CC BY-NC 4.0, 상업용 사용을 자동 승인하지 않는다. 코드/학습모델은 각각 별도 라이선스. https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt .
- 입수: AWS 계정 없이 S3 공개 조회가 가능하다고 공식 페이지가 명시한다.

    aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/

  데이터 구조 설명 https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md ; 공개 자료 동기화 예 https://www.math.uwaterloo.ca/tsp/amz/data.html . 전체 파일 byte, 이번 다운로드 성공 여부 및 수상 코드의 개별 라이선스는 not found.
- 대회 과제: 과거 숙련 운전자의 방문순서에서 학습하여 새로운 route의 방문순서를 제안하는 것. 관측된 경로와 유사성을 평가하며 실제 배차 정책이 원인적으로 경제비용을 줄였는지 평가하는 동적 공급망 환경과 다르다. 논문 저자 원문 및 공식 설명: https://www.amazon.science/publications/2021-amazon-last-mile-routing-research-challenge-data-set ; https://doi.org/10.1287/trsc.2022.1173 .
- 알려진 한계: 지리 익명화, 특정 년도 및 배송 유형, 과거 실제 실행 경로만 관측, 다른 경로의 실현 결과는 직접 관측하지 않음. 데이터가 과거 경로를 제공한다는 사실에서 후자의 반사실 한계를 도출한다. 공개 데이터를 RL 환경으로 변환한 경우 새 모델의 전이 정확성은 별도로 검증해야 한다.

[제안] 사용한다면 배송/정차시간 분포 및 운전자 행동 모방의 오차를 평가하는 참조 자산으로만 사용한다. 정적 행동 모방에서 높은 성능을 얻었더라도 도크 대기·생산 정지·경제 장부가 좋은 정책임을 입증한 것은 아니다. 원본의 평가 경로를 테스트 전에 학습에 포함시키지 않으며 시공간 변형 자료에서 실제 위치의 거리 보정을 임의로 주장하지 않는다.

## 10. 공개 자료 이용권과 구현 입수 판정표 (d)

공개 자료는 상업 사용과 재배포가 가능한 것부터 내부 연구 전용, 권리 미확인 순으로 분류한다. 아래는 실무용 자산 목록이며 실제 의존 라이선스 감사나 법률 자문을 완료한 것은 아니다. 규모의 not found는 확인 못한 값을 말하고, 다운로드 경로는 파일을 직접 수령했다는 의미가 아니다.

| 자산 | 입수·버전·크기 | 라이선스 판정 | 주된 검증 / 검증 불가 및 문제 |
|---|---|---|---|
| Huawei DPDP | https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; 64 사례, 50–4000 주문, 5–100대 | repo/README MIT; 산업자료 별도 권리 not found | 온라인 공장 운송/도크/LIFO; BOM 불가; status 문서 차이, 기술 제약 오류 |
| Huawei 수상 코드 | https://competition.huaweicloud.com/information/1000041411/Winning ; 상위 3개 방법 | 개별 라이선스 not found | 강한 비학습 비교; 현재 다운로드 동작 not found |
| Ma 계층 RL | https://proceedings.neurips.cc/paper_files/paper/2021/hash/c6a01432c8138d46ba39957a8250e027-Abstract.html ; 4개 크기별 train7/test3 | 논문 및 supplement 공개, 가중치/코드 사용권 not found | 비교 수치 검토; 현장 원자료/강한 대회 기준 대비 not found |
| Kilby V5 | https://data.mendeley.com/datasets/3fwc3twwn6/5 ; 22개 | CC BY 4.0 | 요청 공개 및 cutoff; 현실 OEM 데이터 아님 |
| Jeong–Chae V1 | https://data.mendeley.com/datasets/5h526jk8j9/1 ; rep당 360주문 | CC BY 4.0 | 시간 분포 및 납기; 기존 궤적을 정책 상태로 재사용 금지 |
| RinSim | https://rinsim.rinde.nl/ ; 가변 시나리오 | Apache-2.0 | 독립 이벤트/실험 모듈; TAKT 생산 장부 없음 |
| MP-MV-IRP | https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; 인스턴스 수 not found | 데이터/C++ 로더 권리 not found | 다품목 재고·운송; 무한공급 변형과 혼용 금지 |
| 2E-PRP | https://www.leandro-coelho.com/two-echelon-production-routing-problem/ ; 수/byte not found | not found | 생산·수송 연계; 동적 RL 및 실제 BOM 정지 검증 불가 |
| 2E-IRPFM | https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ ; 수/byte not found | not found | 계층 재고·fleet 결과 대조; 전체 동적 엔진 불가 |
| Skålnes IRP | https://doi.org/10.1016/j.ejor.2023.08.010 ; 최대 12기간/200고객, 입수 직접 위치 not found | not found | 비정상 수요 설계 참고; 입수 미완료 |
| TA-RWARE | https://github.com/uoe-agents/task-assignment-robotic-warehouse ; 가변, 예시 19 agents/240 위치 | MIT 환경; 모델 권리 not found | 목표할당/혼잡 협업; 균등 재생성·교착 처리의 현실성 제한 |
| RL-RH-PP | https://github.com/MikeZheng777/RL-RH-PP ; 2개 명시 맵, 전체 수 not found | RHCR backend USC Research License; 기타 권리 확인 | 경로 우선순위; 생산 물량 배차 불가 |
| Lay2Graph-MAPD | https://zenodo.org/records/20159708 ; 2.4 MB | 구체 라이선스 not found | 그래프 및 주문 분리, 생성 인스턴스; RL 우위 증거 아님 |
| PyVRP/Bench | https://github.com/PyVRP/PyVRP ; https://github.com/PyVRP/Bench ; 인스턴스/해 https://github.com/PyVRP/Instances | MIT 코드; 원천 데이터 조건 별도 | 강한 라우팅 기준; parser 버전 및 계산 제한 주의 |
| RL4CO | https://github.com/ai4co/rl4co ; 논문 기준 27환경/23기준 | MIT 코드; 모델/자료 권리 별도 | 학습 구현 공통화; 우리 환경 미포함 |
| BonnTour V1.0 | https://doi.org/10.60507/FK2/X22BKR ; 5,452,745,131 bytes | CC BY-NC 4.0 + 원천 조건 | 시간의존 이동, 원천 재구축 제한; OEM 트럭 아님 |
| Amazon 2021 | https://registry.opendata.aws/amazon-last-mile-challenges/ ; 9,184 routes | CC BY-NC 4.0 | 행동 모방 및 배송 특성; 반사실 및 OEM 비용 없음 |

[제안] 제품에 바로 포함할 수 있다고 단정하는 자산은 없다. 우선 CC BY 4.0 및 MIT/Apache-2.0으로 명시된 구성요소를 별도 개발 환경에서 검증하고, 원천 데이터 권리가 불명확하거나 NC·research-only인 자산은 비상업 연구 사용이 실제 허용되는지 확인한 별도 연구 환경에 한정한다. 불명확하면 다운로드/재배포/훈련 모델 반출을 보류한다. 상용 TAKT에 NC 데이터로 훈련한 모델을 넣어도 된다는 권리는 not found. CC 라이선스 원문: https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc/4.0/ ; Apache: https://www.apache.org/licenses/LICENSE-2.0 .

## 11. TAKT에 재현 패키지를 만드는 방법 (e)

### 11.1 4단계 검증 사다리 및 보류 인스턴스

기존 일반론 원문의 정책·통계 시험안을 다시 쓰지 않고, 외부 자산이 추가하는 재현 계약을 정의한다. 아래의 seed/분할/예산은 본 보고서의 제안값이며 사용자 확정 계약이나 문헌 최적값이 아니다.

| 시험 | 자료 / 보류 조건 | 비교군 | 실패 시 무엇이 반증되는가 |
|---|---|---|---|
| T0 공개 원형 | Huawei 64개, 원래 도크 6, 원래 평가기; 사전 분할 | demo, 공개 은상/동상(입수 가능할 때), VNS 또는 ALNS | 동일 문제 재현 능력 |
| T1 공개 변형 | Huawei 도크 100 라벨, 크기 보류; Jeong–Chae 집중도/납기 조합 | T0과 같은 정책, 훈련하지 않은 경우 zero-shot | 정책 효과와 환경 효과의 분리, 분포 전이 |
| T2 작은 구성요소 | 2E-PRP/MP-IRP 기지해, 작은 BOM A+B, 2대/1도크 | 전수열거/정확해/강한 규칙 | 보존식·제약·생산장부 계산의 정확성 |
| T3 우리 판 | Leipzig 새로운 시드 및 사전 봉인 Mikawa 또는 신규 미사용 판 | 현행, 튜닝 규칙, 동일 예산 rolling horizon, 학습 후보 순위 | 전체 경제 장부의 정책 우위 및 다른 판 일반화 |

근거: https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1007/s12293-025-00462-6 ; https://data.mendeley.com/datasets/5h526jk8j9/1 ; https://www.leandro-coelho.com/two-echelon-production-routing-problem/ ; 선행 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q123/webgpt.md .

외부 인스턴스를 새로 훈련에 사용한다면 제안 분할은 Huawei 그룹별 파일 1–5 train, 6 validation, 7–8 test (파일명/실제 인덱스 매핑을 다운로드 후 확인), 별도 scale-transfer 트랙은 그룹 7–8 전체를 보류한다. 동일 과거 일자의 서로 다른 주문 수로 파생한 파일이 있는지 원천 일자/중복 주문을 먼저 확인하고 겹치면 그룹 단위 분할로 변경한다. 데이터의 실제 날짜별 파생 관계는 not found. 공개 시험 이미 노출된 모델의 경우 진정한 holdout이라 주장할 수 없으므로 fresh synthetic scenario 및 우리 미사용 판을 병행한다.

공개 보류 파일의 단순 재실행과 실제 새로운 공장 지형에 대한 전이는 다른 주장이다. 과거 자료를 바탕으로 한 대회 데이터는 이미 연구자가 수차례 시험해왔으므로 benchmark contamination을 배제하지 못한다. 시험 중 best model 선택은 validation에서만 수행한다. 테스트 접근 로그를 남기고 훈련 시드/평가 시드를 분리한다.

### 11.2 외부 패키지 adapter와 정보 장벽

[제안] 원본 Python/C++/Java 코드를 TAKT TypeScript에 전면 이식하기보다 처음에는 읽기 전용 data adapter와 분리 프로세스를 이용한다. 원본 evaluator를 golden reference로 보존하고 TAKT evaluator를 별도 만든다. 같은 입력에서 제약 및 장부의 결과 차이를 계산한다. Huawei의 JSON I/O 및 checker/evaluator 분리 구조가 직접 참고가 된다(https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition).

    public_event_stream(instance_hash)
    observe_at(t, published_only)
    candidate_generator(observation, fixed_constraints)
    policy_select(observation, candidates, time_budget)
    validate(selection, live_state)
    step_to_next_event(selection)
    score_original(events, horizon_contract)
    score_takt(events, horizon_contract)

반드시 제거할 관측: r_i>t 주문의 실제 위치·수량·납기, 미래 실제 이동/고장/도크 가용 시각, 외생 seed, 해답 파일, 원래 정책의 미래 운행 계획. 예측 분포는 train only. Jeong–Chae의 경우 currOrder만 새 요청으로 넣고, 나머지 차량 snapshot을 새 정책 상태에 혼합하지 않는다. DPDP에서 사용 가능한 공개 정보는 공식 JSON 사양을 따른다.

동일 후보·제약에서의 단순 score 정책 비교를 위해 g_b를 비학습 look-ahead 예상비용, h_θ(o,b)를 학습한 잔차 비용 [비용단위]라 두면

$$b^*(o)=\arg\min_{b\in B(o)}\{g_b+h_\theta(o,b)\}.$$

h_θ=0인 팔이 비학습 ablation이다. 동일 B(o), 예측, rollout 길이, CPU deadline을 유지하고 h_θ의 추가 기여만 시험한다. 후보 간 조합과 도크 경합은 별도 최적화에서 함께 선택한다. 이 식은 우리 판의 제안이며 위 논문의 구현을 그대로 옮겼다는 뜻이 아니다. 근거: 계층 RL과 초기해 개선 구조 https://proceedings.neurips.cc/paper_files/paper/2021/hash/c6a01432c8138d46ba39957a8250e027-Abstract.html ; 학습 기반 priority와 전통 planning 결합 https://doi.org/10.1613/jair.1.20611 .

### 11.3 각 점수를 한 파일에 저장하되 혼합하지 않는다

[내부 정의 및 수학적 유도] TAKT에서 H=24,780 ticks인 Leipzig의 기간 내 목적값은 line-stoppage, tardiness, truck, holding 등의 합이다. 종료 시점 미완료 작지가 0 지각비용인 원장부와, 같은 기간 실제 발생한 지각을 반영하는 장부를 동시에 재생성한다.

$$J_{\rm orig}=J_{\rm stop}+\sum_{j:C_j\le H}q_j u_j[C_j-d_j]_++J_{\rm truck}+J_{\rm hold}+J_{\rm other},$$

$$J_{\rm accrued}=J_{\rm stop}+\sum_{j:r_j\le H}q_j u_j[\min(C_j,H)-d_j]_++J_{\rm truck}+J_{\rm hold}+J_{\rm other}.$$

C_j 완료 tick, 미완료는 ∞; r_j 발생 tick; d_j 납기 tick, q_j 수량 [개], u_j [비용/(개·tick)], H 평가 종료 tick, [x]_+=max(0,x), 각 J 비용단위. 납기≥발생 및 원래 작지 수량 전체를 닫힘 시 완료로 간주하는 내부 정의를 가정한다. 종료 이후 비용은 accrued에도 포함되지 않으며 별도 동일 후속 정책 drain에서 검토한다. 시각 경계 처리 규약과 0분모 규약은 선행 원문을 따른다.

$$OTIF_H=\frac{\sum_{j:0\le d_j\le H} \mathbf{1}(C_j\le d_j)}{|\{j:0\le d_j\le H\}|}.$$

이것은 order-count 기반 내부 정시율이다. 분모가 0이면 N/A. 시간 끝점의 포함 여부는 엔진 실제 판정 계약에 일치하도록 검증한다. 내부 출처: 00-PROJECT-BRIEF.md 및 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q123/webgpt.md . 외부 대응: Huawei는 모든 주문을 종료할 때까지 실행하므로 유한 H에서 미완료 주문이 사라지는 우리의 허점을 그대로 갖는다고 주장하지 않는다. https://arxiv.org/pdf/2202.01256 .

[제안] 각 run result에 다음 목적값을 분리 저장한다. DPDP 원형이면 f1/f2/f만 공식 점수, TAKT이면 원장부/accrued/drain, stop ticks, OTIF, backlog 및 규정 위반. 공개 2E 자료라면 원형 재고·운송 비용을 별도로 저장한다. 서로 다른 목적함수의 percentage improvement를 평균내지 않는다.

### 11.4 재현 패키지 manifest

다음은 작성할 파일의 논리 스키마 예이며 이번 커밋에서 실제 데이터 또는 코드 파일을 만들지 않는다. 외부 출처의 DOI와 원문 URL, 파일 단위 라이선스를 함께 저장한다.

    manifest:
      upstream_url: ...
      dataset_doi_and_version: ...
      dataset_sha256: ...
      simulator_commit_sha: ...
      evaluator_sha256: ...
      source_license: ...
      data_license: ...
      weights_license: ...
      legal_use_review: pending|approved|research_only
      instance_id: ...
      parent_instance_id: ...
      source_day_or_group: ...
      split: train|validation|test
      config_sha256: ...
      dock_capacity_by_factory: ...
      horizon_ticks_and_end_rule: ...
      observation_schema_version: ...
      event_visibility_rule: ...
      route_rounding_and_time_units: ...
      train_seed: ...
      env_seed: ...
      solver_seed: ...
      algorithm_commit_or_model_hash: ...
      cpu_gpu_os_dependency_lock: ...
      tuning_and_training_budget: ...
      per_decision_deadline_ms: ...
      result_schema_version: ...
      timeout_and_error_reason: ...
      raw_event_log_sha256: ...
      metric_recompute_sha256: ...

각 비교에서 simulator_commit_sha, evaluator_sha256, dataset_sha256, config_sha256를 공통 고정한다. 파생 실험에서 다른 값이 필요하면 parent_instance_id, 변경 목록, 예상 효과를 남긴다. 기술적인 patch도 별도 commit과 patch hash를 기록한다. 외부 재현 논문이 도크 설정 변경과 simulator patch를 명시한 사례가 이 규칙의 근거다. https://doi.org/10.1007/s12293-025-00462-6 ; PyVRP runner의 --seed/--max_runtime/--round_func 및 revision 옵션도 참고한다. https://github.com/PyVRP/Bench .

### 11.5 계산 예산·반증 기준

[제안] T0에서는 공개 원본의 10분 결정 간격 및 제한을 복원한다. 별도 예산 트랙으로 1초/10초 등을 선택해 latency-cost curve를 만든다. 이 숫자는 예시이며 실제 운영 서비스 수준 목표가 not found라서 채택 문턱은 별도 사전 승인한다. 학습 예산은 GPU 시간, 환경 step, train seed와 튜닝 시도 수를 저장한다. 외부 코드가 실패하면 그 실패를 기록하고 수치가 없는 경우 not found를 남긴다.

T3는 paired 환경 seed i에서 동일 외생 이벤트를 공유한다. 비교군 B*는 validation에서 선택한 강한 비학습 기준이며 test에서 다시 고르지 않는다.

$$D_i=J^L_{{\rm accrued},i}-J^{B^*}_{{\rm accrued},i},\quad
R_i=\frac{D_i}{J^{B^*}_{{\rm accrued},i}},\quad
O_i=OTIF^L_i-OTIF^{B^*}_i.$$

R_i는 baseline 비용이 양수일 때만 정의, D_i 비용단위, O_i 비율 차이. 음의 비용 차이, 양의 OTIF 차이가 좋다. 독립 seed pair로 paired CI를 구하고, 여러 학습 초기화는 같은 환경 seed를 독립 표본처럼 중복 계산하지 않는다. 기존 판정 계약을 우선 사용하며 실제 사업상 비용/OTIF 문턱은 not found. 30쌍을 출발값으로 삼더라도 표본력 보장 아님. 외부 성적표의 목적값이나 seed 수를 우리 표본력의 근거로 바꾸지 않는다.

| 실험에서 나타나는 결과 | 반증/처리 |
|---|---|
| 원본 평가기와 adapter가 같은 경로에 다른 점수를 부과 | 이식 정확성 미입증, 학습 비교 중단 |
| 미래 주문이나 과거 정책 차량상태를 읽을 때만 우위 | 정보 누수로 무효 |
| 도크 100 또는 다른 완화 환경에서만 승리 | 실제 제한 환경 전이 주장 반증 |
| RL이 greedy를 이기지만 대회 강한 heuristic/ALNS 또는 같은 후보 최적화보다 열세 | 강한 기준 대비 우위 미입증 |
| 기존 장부만 개선되고 accrued/drain에서 악화 | 종료 편향을 이용한 가능성, 비용 우위 채택 금지 |
| 미사용 판에서 비용/OTIF 계약 실패 | topology 일반화 주장 반증 |
| 새로운 불법 행동 실행, blocked 작지, timeout/fallback 남발 | 안전·서비스 계약 실패; 평균 비용과 별개 |
| 비용 차이 CI가 0 포함 | 우위 불확실, 악화 확정도 아님 |
| 실제 OEM 현장 trace가 없어 물리/경제 모수 검증 불가 | 시뮬레이션 내부 우위로만 등급 부여 |

재현 설계의 주요 근거: https://doi.org/10.1007/s12293-025-00462-6 ; https://github.com/PyVRP/Bench ; https://proceedings.neurips.cc/paper_files/paper/2021/file/c6a01432c8138d46ba39957a8250e027-Paper.pdf ; 선행 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q123/webgpt.md .

## 12. 공개 자료가 해결하지 못하는 sim-to-real 격차

| 우리 판의 확인 대상 | 외부 자료가 제공하는 것 | 현장 검증에 필요한 자료 |
|---|---|---|
| 요청 발생 및 수요 집중 | Huawei의 제조 운송, Jeong–Chae의 인위적 분포 | OEM 작지 발생·계획 공개·실제 소요 시간 |
| 도크 대기 | Huawei 유한 도크 및 독립 재현 | 공장별 실제 예약, 도착·접안·하역·해제 타임스탬프 |
| 시간대 이동시간 | BonnTour의 도로 이동시간, Amazon 과거 경로 | 화물 트럭 전용 실제 GPS/이동 경로와 시간, 합법 휴식 |
| 다품목/다단계 재고 | MP-IRP/2E-PRP 기지해 | 품목별 재고/입출고 및 생산 계보, BOM·소요량 |
| 정지 및 지각 비용 | 외부 운송 거리/납기 점수 | OEM 정지 원인, 생산 배치·수량·단가 및 실제 경제 장부 |
| 정책 효과 | Ma의 연구 시뮬레이션 및 비동시 현장 전후 비교 | 동일 조건의 통제 현장 시험 또는 타당한 별도 인과 설계 |
| 법적·안전 제약 | 외부 환경의 제한적 적재·충돌 모델 | 실제 지역별 운행/휴식, 차량 적합성과 운영 예외 기록 |

근거 및 데이터 출처: https://arxiv.org/abs/2202.01256 ; https://data.mendeley.com/datasets/5h526jk8j9/1 ; https://doi.org/10.1007/s12293-025-00462-6 ; https://doi.org/10.60507/FK2/X22BKR ; https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://www.leandro-coelho.com/two-echelon-production-routing-problem/ ; https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/c6a01432c8138d46ba39957a8250e027-Abstract.html . 마지막 열은 필요 자료에 관한 제안이며 실제 입수 확인이 아니다.

[not found] BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota-area Mikawa, Hyundai Asan 및 BMW Spartanburg를 모두 포괄하는 공개 동기화된 실제 부품별 재고·생산 작지/BOM·트럭 배차 및 도크 로그; 우리의 30초 tick과 비용 원장에 직접 대응하는 공개 현장 데이터; 실제 미완료 작지에 대한 경제적 손해 단가; 각 OEM의 배차 RL 가중치와 비학습 최적화 기준을 동시에 포함하는 실행 패키지; 동일한 법규·도크·생산 제약 및 장부에서 강한 기준을 이긴 독립 공개 산업 비교의 효과 크기; 적정 훈련 규모와 실시간 의사결정 허용 시간. 검색 중 찾지 못한 것이 존재하지 않는다는 증명은 아니다.

현장 단계에서는 먼저 실제 관측으로 시뮬레이터의 각 전이(도착, 대기, 하역, 입고, 생산)를 검증한 다음 관측만 하는 shadow, 합법성 검증을 통과한 제한적 적용과 운영 평가를 계획한다. 관찰 로그의 다음 행동 예측이 잘 맞았다는 것만으로 대안 정책의 현장 손실을 추정할 수 없다는 점은 Amazon 과거 경로와 Ma의 전후 비교의 평가 경계가 보여준다. https://doi.org/10.1287/trsc.2022.1173 ; https://proceedings.neurips.cc/paper_files/paper/2021/file/c6a01432c8138d46ba39957a8250e027-Paper.pdf .

## 13. 확립된 것 / 조건부 / 관행 및 선택 / 조사 한계

- [확립] 제조업 공장 간 동적 운송 공개 벤치마크와 시뮬레이터가 존재한다. 주최자 대회 우승 방식은 휴리스틱 위주였다. https://arxiv.org/abs/2202.01256 .
- [조건부] Ma et al.의 계층 RL이 선택된 공개 논문 시험에서 greedy 및 ALNS를 이겼다. 그러나 같은 대회 우승 코드와 완전히 동일한 환경에서 독립 재현한 결과는 not found. https://proceedings.neurips.cc/paper_files/paper/2021/file/c6a01432c8138d46ba39957a8250e027-Paper.pdf .
- [독립 재현] 도크 제한 완화가 동일 비학습 정책의 점수도 크게 바꾼다. 은상 코드가 특정 사례에서 simulator 기술 제약에 걸려 연구자가 수정한 사실도 보고되었다. https://doi.org/10.1007/s12293-025-00462-6 .
- [조건부] AGV/창고에서 학습 목표 할당 및 우선순위와 전통 계획기의 결합 성과가 보고된다. 제조공장 간 재고 및 작지 비용의 직접 우위는 아니다. https://arxiv.org/abs/2212.11498 ; https://doi.org/10.1613/jair.1.20611 .
- [관행 및 제안] 공개 환경에서 원형과 수정형 분리, 라이선스 감사, 인스턴스 및 evaluator hash, 독립 baseline, held-out 자료를 먼저 등록한다. 동일 이름의 벤치마크라도 비교가능성이 보장되지 않는 사례 및 도구 문서가 근거다. https://doi.org/10.1007/s12293-025-00462-6 ; https://github.com/PyVRP/Bench .
- [조사 한계] 논문·공식 저장소·데이터 메타데이터를 조사했으나 모든 자산의 원본 압축파일·라이선스 전문·가중치·실행 환경·수상 코드까지 수령하고 독립 실행하지는 않았다. 일부 PDF screenshot은 cache miss, ScienceDirect/DOI 또는 기관 원문 접근은 403/cache miss였고 공식 페이지의 발췌에 의존한 항목을 명시했다. 이 결과를 정책 성능 검증 완료나 라이선스 승인으로 해석하지 않는다.
- [설계 선택] 본 보고서가 제안한 자료 우선순위, 실험 분할, latency track, manifest, 적용 보류 기준은 아직 프로젝트 소유자가 승인한 정책이 아니다. 현행 판정 계약과 사용자 승인에 따르며 not found인 사업 문턱을 외부 벤치마크 값으로 채우지 않는다.

## 14. 최종 권고 — 공개 데이터 관점이 우리 판에서 바꾸는 것

| 우선순위 | 우리 경우에 바뀌는 조치 | 근거 URL |
|---|---|---|
| P0 | Huawei 원형 DPDP의 공개 64개 사례 및 checker/evaluator부터 별도 재현. 강한 휴리스틱 기준을 필수로 둔다. | https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://competition.huaweicloud.com/information/1000041411/Winning |
| P0 | 도크 6/100 반례를 환경 변경 감사의 회귀 시험으로 만들고, 실제 도크·제약·종료 정의·패치 hash를 봉인한다. | https://doi.org/10.1007/s12293-025-00462-6 |
| P1 | 계층 RL과 ALNS/강한 규칙을 같은 시간 예산으로 비교하고 greedy 대비 성과만으로 채택하지 않는다. | https://proceedings.neurips.cc/paper_files/paper/2021/hash/c6a01432c8138d46ba39957a8250e027-Abstract.html ; https://doi.org/10.1287/ijoc.2023.0055 ; https://github.com/PyVRP/Bench |
| P1 | CC BY 동적 요청 자료에서 미래 정보 차단, cutoff 및 수요집중도 스트레스 시험을 추가한다. | https://data.mendeley.com/datasets/3fwc3twwn6/5 ; https://data.mendeley.com/datasets/5h526jk8j9/1 |
| P1 | 2E-PRP/MP-IRP를 물량·생산·재고 oracle로 추가하고 조립 보완성은 자체 작은 사례에서 검증한다. | https://www.leandro-coelho.com/two-echelon-production-routing-problem/ ; https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ |
| P2 | 차량 목표 선택은 학습 가능하되 물리 경로·도크·합법성은 독립 검증. AGV throughput을 작지 OTIF로 전용하지 않는다. | https://github.com/uoe-agents/task-assignment-robotic-warehouse ; https://doi.org/10.1613/jair.1.20611 |
| P2 | 이동시간·과거 운전자 행동 검증을 정책 비용의 인과 효과와 분리하며 NC 데이터의 제품 통합을 보류한다. | https://doi.org/10.60507/FK2/X22BKR ; https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://creativecommons.org/licenses/by-nc/4.0/ |
| P3 | 보류 판의 재현 패키지와 독립 현장 로그가 없으면 실제 OEM 우위 주장을 승인하지 않는다. | https://doi.org/10.1007/s12293-025-00462-6 ; https://proceedings.neurips.cc/paper_files/paper/2021/file/c6a01432c8138d46ba39957a8250e027-Paper.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q123/webgpt.md |
