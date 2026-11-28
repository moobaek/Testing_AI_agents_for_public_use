---
id: X007-webgpt-data
question_id: X007
domain: logistics
source: webgpt-data
title: 공용·전용·혼합 차량군
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #7 — 증차 전에 상류와 조립이 차량을 완전히 공유하는 구조 자체가 서비스 악화를 일으키는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X007 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X007 보완 연구 — 29대 차량의 부분 전용화 가설을 반증할 수 있는 공개 검증 자산

조사일: 2026-11-28. 조사 방식: 일반 채팅에서 웹 검색, 공개 원문·공식 저장소·데이터 설명·라이선스 확인, 소형 정답 인스턴스 자체 계산. Deep Research 미사용.

## 0. 결론: 공개 자산으로 검증할 것은 정책의 우월성이 아니라 우월성의 전제와 구현이다

**판정: 부분 전용+공유군은 비교할 가치가 있는 후보이나, 현재 공개 근거로 실제 TAKT 29대 운영을 변경할 수는 없다.** 가장 중요한 새 결과는 다음의 독립 검증 사다리다.

| 우선순위 | 자산 | 재사용 목적 | 기존 X007과의 차이 |
|---|---|---|---|
| 1 | 자체 유한 시점 매칭 정답 인스턴스, 29대 | 공유 용량 이중계수, 극단적 비대칭, 교차 풀 유휴의 음성 대조 | 기존 보고서의 확률적 축약 모의실험과 다른 결정론적 독립 정답 |
| 2 | Sleptchenko–Turan v4, QGym, ContactCenters | 호환 그래프, 계급별 대기와 서버 점유, 동적 배차 구현 | 기존 v1 자료를 갱신하고 새 코드·설정 확보 |
| 3 | Huawei DPDP, RinSim, Jeong–Chae | 실시간 공개 주문, 이동, 도크, 재배치, 정책 간 동일 입력 재생 | 추상적 대기행렬을 실제 운송형 이벤트로 확장 |
| 4 | DT-DISPO, DT-CARGO | 독일 실운행의 거리·시간·배차 및 차량 상태 분포 | 자동차 공장별 수치 대신 검증 가능한 외부 물류 관측 |
| 5 | DIMACS IRP, CLLIB | 재고–운송 상호작용, 2계층 자원 용량 및 경로 계산 | 공급망 재고 및 계층 문제의 독립 정답 |
| 6 | EURO-NeurIPS VRP, SVRPBench, OR-benchmark-experiments | 강한 공용 제어, 미래 정보 누출 검사, 수요·교통 분포 이동 | 경쟁 배차 정책 및 분포 외 일반화 테스트 |

직접 자료: https://data.mendeley.com/datasets/48fctynd77/4 ; https://github.com/namkoong-lab/QGym ; https://github.com/umontreal-simul/contactcenters ; https://arxiv.org/abs/2202.01256 ; https://github.com/rinde/RinSim ; https://data.mendeley.com/datasets/5h526jk8j9/1 ; https://zenodo.org/records/19052657 ; https://zenodo.org/records/7599687 ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://zenodo.org/records/17303876 ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://github.com/namkoong-lab/OR-benchmark-experiments .

**not found:** BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 실제 29대 상류–조립 전용/공용 배차를 동일 외생 수요, 동일 법규, 동일 생산 장부로 짝비교할 수 있는 공개 원시 로그·정답·실행 패키지. 실제 U/A 비중 및 전환시간 분포, 최적 공유대수, 실제 정시율·비용 개선폭도 not found. 접근할 수 있는 공개 자료가 없다는 조사 결과이지, 해당 기업의 내부 자료가 존재하지 않는다는 주장으로 읽어서는 안 된다.

이번 보고서는 **공개성, 재현성, 라이선스, 검증 범위**를 기준으로 자료를 평가한다. 공개 열람 가능, 공개 다운로드 가능, 오픈소스 라이선스, 실행 재현 성공은 서로 다른 등급이다. 공개된 논문의 표를 재현 목표로 정할 수는 있지만 그것만으로 독립 실측 검증이 되지는 않는다. 논문의 허용 범위를 벗어나 자동차 트럭에 인간 서버의 생산성 계수를 이식하지 않는다.

## 1. 범위 및 기존 보고서와의 중복 통제

GitHub 플러그인으로 master의 기존 파일을 열람했다.

- 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md
- 열람된 Git blob SHA: 179b2509f06f8efe3d38921bfd276f094d84ebe4
- 기존 보고서에는 Erlang C, M-model, 정적 용량 LP, 임계값 정책, pooling 반례, 사람의 전략적 행동, Ciw·SimPy·Mendeley v1, 29대의 가상 0/60틱 전환시간 실험과 실제 판의 실험 계약이 이미 있다. 기존 합성 결과를 다시 실측처럼 인용하거나 같은 실험을 반복하지 않는다. 아래 이론은 외부 자산의 입출력 및 단위검증을 정의하는 데 필요한 최소한의 관계만 남긴다.

검색 범위: skill-based routing queue benchmarks, limited flexibility queue simulation, cross-training JSON, queueing RL environments, pooling service-level replication data, automotive milk-run instances, dynamic pickup and delivery competition, German truck operation datasets, inventory routing implementation challenge, dynamic dispatch simulator, real-time vehicle routing challenge, stochastic VRP benchmark. 우선순위는 저자·학회·공식 저장소·공공 데이터 기탁소. 라이선스는 논문 라이선스와 코드 및 데이터 라이선스를 분리하고, 확인되지 않은 것은 not found로 표기했다.

근거 표시:

- [확립] 특정 가정 아래의 수학적 결과, 또는 원문에 정의된 데이터 형식·실험 조건.
- [논문 결과] 해당 저자들의 특정 모형·실험 결과. TAKT의 실증 결과가 아님.
- [공개 자산] 파일 또는 저장소·받는 방법을 확인. 이번 채팅에서 외부 ZIP을 내려받아 전체 실행하거나 검산했다는 뜻은 아님.
- [제안/계산] 조사자가 만든 테스트·수식·실험 규칙. 공개 문헌의 결과라고 주장하지 않음.
- [내부] 사용자 제공 맥락 및 00-PROJECT-BRIEF.md, 2026-11-28. 잠정 계측, 외부 공개 URL not found.
- [not found] 조사 범위 내 확인 불가. 특히 용량/라이선스 미확인, 파일 접근 실패, 공개 실행 코드 없음, 버그 기록 미확인, 실제 현장자료 없음은 각각 구분한다.

### 1.1 세 출발 문헌 재확인: 이번 보고서에서는 정답표로만 사용

| 문헌 | 재확인 출처 | 공개 재현성 판정 |
|---|---|---|
| Ping Cao, Shuangchi He, Junfei Huang, Yunan Liu (2021, Operations Research 69(6), 1866–1885), To Pool or Not to Pool: Queueing Design for Large-Scale Service Systems | https://pubsonline.informs.org/doi/10.1287/opre.2019.1976 ; https://yunanliu.wordpress.ncsu.edu/files/2020/12/opre.2019.1976.pdf ; https://research.cuhk.edu.hk/en/publications/to-pool-or-not-to-pool-queueing-design-for-large-scale-service-sy-2/ | 출판사 직접 접근 제한. 저자 공개 원문과 서지, 기존 보고서가 열람한 Table 1을 대조해 회귀검증의 수치 목표로만 사용. 독립 실행 코드, 원시 로그, 패키지 라이선스 not found. |
| Jinsheng Chen, Jing Dong (2024, Queueing Systems 108, 415–474), Flexibility in Queueing Systems | https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf ; https://doi.org/10.1007/s11134-024-09926-x | 공개 PDF 추출 텍스트에서 모델 및 표 확인. PDF 페이지 이미지 조회는 실패. 공개 실행 패키지, 라이선스, 독립 시드 로그 not found. |
| Benjamin Legros, Oualid Jouini, Yves Dallery (2015, International Journal of Production Economics 159, 192–207) | https://www.sciencedirect.com/science/article/pii/S092552731400303X ; https://doi.org/10.1016/j.ijpe.2014.09.025 | 출판사 직접 접근 403. 공개 초록·기존 열람 기록에서 비대칭 서비스 목표와 single pooling의 조건 확인. 수치표 전체, 인스턴스, 실행 코드, 재현 라이선스 not found. |

이 세 논문을 빼고 아래의 추가 데이터·소프트웨어를 우선한다. 표를 재현하더라도 원래 논문과 다른 서버 수·도착/이탈/전환 규칙의 결과를 원 논문의 복제라고 부르지 않는다.

## 2. 공개 자산을 TAKT의 판과 연결하는 최소 인터페이스

[내부] 29대, 한 틱 30초, Leipzig H=24,780틱(206.5시간, 약 8.604일). 다른 판의 길이 및 제약은 그 판의 기준 설정 유지. 목적지는 허브, 상류 부품공장, 조립공장. 조립은 모든 필수 자재가 있을 때 배치 시작. 외생 주문은 동일하게 유지하고 내부 운송 요청은 정책에 따라 달라질 수 있다. 출처: 사용자 요청 및 00-PROJECT-BRIEF.md, 공개 URL not found.

[제안] 외부 큐 모델의 고객은 작지가 아니라 운송 요청 또는 이미 정의된 합법 투어로 대응한다. 한 운송 요청과 생산 작지는 일대일이 아닐 수 있다. 아래 필드의 단위와 원천을 고정해야 외부 벤치마크와 실제 엔진 사이의 오차를 구분할 수 있다.

| 필드 | 뜻·단위 | 외부 검증 자산 |
|---|---|---|
| class(j) = U/A | 상류 생산 투입 목적/최종 조립 투입 목적. A 작업의 출발지는 상류일 수 있음 | 클래스별 큐: Sleptchenko–Turan, ContactCenters |
| mixed(j) | 양 클래스 정차지를 포함한 기존 투어. 양쪽 자격/정책을 명시하며 기존 투어를 몰래 분할하지 않음 | Huawei DPDP, RinSim은 다중 정차 경로를 시험하는 데만 사용 |
| E(v,j,t) | 물리·법적 적격 여부: 위치, 차종, 적재량, 예약, 도크, 운전/휴식, 투어 확정 상태 | DPDP, DT-DISPO, 기존 TAKT |
| P(v,j,t) | 정책상 적격 여부: 전용/공유, 예약·임계값 | QGym 호환 그래프 및 ContactCenters 라우터 |
| n_U,n_A,n_F | 명목 전용 U, 전용 A, 양쪽 공유 F 차량 수[대] | 29대 자체 fixture |
| S_vj | 배차부터 다음 실제 배차 가능까지 점유[틱] | DPDP route/time, DT-DISPO 시간, DT-CARGO 차량 상태. 휴식/주행 겹침 중복합산 금지 |
| R_vj | 위치 전환 때문에 생긴 빈 이동·대기·기존 일정 손실[틱], 기존 장부로 계산한 실제 증분[비용단위]은 별도 | DPDP 거리·시간 행렬, RinSim, DT-DISPO |
| I(t) | 현재 위치·적재, 합법 가용예정, 도크, 대기 요청, 재고·납기·예약 상태(시각 포함) | DPDP 공개 동적 입력, Jeong–Chae currOrder |
| C_j,d_j,q_j | 생산 작지 close tick/due tick/수량, transport delivery와 분리 | 원래 TAKT만 가능; 공개 동일 작지 원시 자료 not found |

모든 시각은 연속 시각 또는 이벤트 타임스탬프에서 30초 틱으로 변환할 때 보수적 예약 및 기존 엔진 반올림 규칙을 적용한다. 외부 대회 10분 간격을 TAKT 20틱 간격으로 변환할 수 있지만 기존 배차 빈도를 그 값으로 바꾸지 않는다. 같은 원리를 1시간 간격 자료에 적용한다. 외부 규칙과 기존 엔진 제약이 충돌하면 별도 단위시험 어댑터에서만 그 규칙을 적용한다.

### 2.1 독립 검증의 종류

| 검증층 | 질문 | 채택할 증거 | 그 증거로 판정할 수 없는 것 |
|---|---|---|---|
| L0 단위 | 공유 차량 하나가 두 큐를 동시에 서비스하는 버그가 있는가? | 수학적 정답, 작은 매칭 fixture | 경제성 |
| L1 대기행렬 | 클래스별 대기·점유·안정 조건을 재현하는가? | 공개 표, 큐 데이터, 별도 DES | 실제 도로/공장 |
| L2 운송 | 위치, 빈 이동, 비선점 배차, 시점별 주문 가시성을 올바르게 재현하는가? | DPDP, RinSim, 동적 대회 | BOM·생산 정지 비용 |
| L3 관측 | 차량 시간·거리의 실측 분포가 비현실적이지 않은가? | DT-DISPO/CARGO | 정책 변경의 인과효과 |
| L4 재고/네트워크 | 재고 및 수송의 경합, 계층 병목을 정확히 표현하는가? | IRP, CLLIB | 원래 작지 지각 장부 |
| L5 본 판 | 29대, 동일 외생 수요·장부·법적 제약에서 비용과 서비스가 함께 개선되는가? | TAKT 봉인 기준판과 독립 검증 시드 | 외부 모형 대용치로 판정 불가 |

이 구분 자체는 본 보고서의 설계이다. 특정 자료가 L5 증명이라는 주장은 하지 않는다.

## 3. 분석 정답과 수치 회귀 벤치마크

### 3.1 병렬 서버의 단위 정답

[확립/유도] 독립 Poisson 요청 도착률 λ [건/틱], 동일 지수 서비스율 μ [건/(대·틱)], 서버 c대, 무한 대기공간, 이탈 없음, FCFS, 정상상태. a=λ/μ [대에 해당하는 offered workload], ρ=a/c. ρ<1일 때 birth–death의 상태별 전이율 λ와 min(k,c)μ를 사용하면 다음이 성립한다.

$$
P_0=\left(\sum_{k=0}^{c-1}\frac{a^k}{k!}+\frac{a^c}{c!(1-\rho)}\right)^{-1},\quad
C(c,a)=P_0\frac{a^c}{c!(1-\rho)}.
$$

$$
\operatorname E[W_q]=\frac{C(c,a)}{c\mu-\lambda},\qquad
P(W_q\le d)=1-C(c,a)e^{-(c\mu-\lambda)d}.
$$

W_q는 서비스 시작까지의 대기[틱], d는 대기 목표[틱]. 공장 작지 정시율과 다르다. c≥1. 자료: ITU, Teletraffic Engineering Handbook, Erlang C 관계 https://www.itu.int/ITU-D/study_groups/SGP_1998-2002/SG2/StudyQuestions/Question_16/RapporteursGroupDocs/teletraffic.pdf ; NPTEL 공개 강의 https://archive.nptel.ac.in/content/storage2/courses/117103017/module3/lec2/1.html . 강의·핸드북은 분석식 검증 자산으로 사용하고, 데이터 파일 및 실행 코드 라이선스·크기는 not found.

[자체 계산, 회귀 테스트] 두 클래스 λ_U=λ_A=0.5, μ=1, 총 c=2. 공용의 a=1, P_0=1/3, C=1/3, E[W_q]=1/3틱. 1대씩 전용이면 각 M/M/1의 대기 평균은 1틱. 따라서 동질·전환비용 0의 작은 시험에서 완전 공용이 훨씬 불리하게 나오면 먼저 구현·정책 정의를 의심한다. 이 결과는 정상상태 계산이며 29대·유한 판의 정답은 아니다.

수치적으로 factorial 대신 Erlang B 재귀에서 C로 변환 가능:

$$
B_0(a)=1,\quad B_j(a)=\frac{aB_{j-1}(a)}{j+aB_{j-1}(a)},\quad
C(c,a)=\frac{cB_c(a)}{c-a+aB_c(a)}.
$$

c=29도 동일 방식. λ_U+λ_A≥29μ이면 정상상태 값 대신 유한 판의 잔여대기·미완료 수를 검사한다. 도착이 이질 서비스 분포와 섞일 경우 단일 μ로 만든 Erlang C를 정확값으로 취급하지 않는다.

[확립, 이질성의 정답 단위] M/G/1 FCFS에 한해서

$$
\operatorname E[W_q]=\frac{\sum_i\lambda_i\operatorname E[S_i^2]}{2(1-\sum_i\lambda_i\operatorname E[S_i])}.
$$

예를 들어 [자체 계산] λ_U=0.4, S_U=1틱(확정), λ_A=0.02, S_A=20틱(확정)이면 총 부하 0.8, 대기 평균 21틱이다. 아주 드문 장시간 작업의 2차 모멘트가 지연에 큰 영향을 줄 수 있다는 단위검증이다. 29대 결과로 외삽하지 않는다. 관계의 참고 강의: https://allabur.webs.upv.es/en/sheet-queueing.html . 이질 네트워크의 반대 사례: Avishai Mandelbaum, Martin I. Reiman (1998, Management Science 44(7), 971–981), https://doi.org/10.1287/mnsc.44.7.971 . 해당 논문은 이질 서비스의 일부 네트워크 풀링이 악화할 수도 있음을 보여주지만 실제 트럭 29대 원시 관측은 아니다. 독립 공개 인스턴스 not found.

### 3.2 두 클래스 M-model: 용량을 한 번만 세는 LP 및 매칭

[제안/유도, Chen–Dong 원문 구조 기반] A와 U, 각 전용군 및 유연군 F:

| 요청 | U전용 | A전용 | F공유 |
|---|---:|---:|---:|
| U | 1 | 0 | 1 |
| A | 0 | 1 | 1 |

$$
n_U+n_A+n_F=29,\quad n_g\in\mathbb Z_{\ge0}.
$$

x_ig는 평균 클래스 i에 실제로 할당되는 g군 차량 수[대], μ_ig는 차량당 유효 서비스율[건/(대·틱)].

$$
\min r\quad\text{s.t.}\quad
\sum_g\mu_{ig}x_{ig}=\lambda_i,\quad
\sum_i x_{ig}\le r n_g,\quad x_{ig}\ge0,\quad x_{ig}=0\ \text{if incompatible}.
$$

동일 μ인 정적 유체 가능성 검사에서 a_i=λ_i/μ,

$$
(a_U-n_U)^++(a_A-n_A)^+\le n_F,\quad
a_U+a_A\le29.
$$

엄격 여유를 원하는 경우 각 클래스의 호환 절단(a_U<n_U+n_F, a_A<n_A+n_F, 전체 a_U+a_A<29)을 검사한다. 이때 공유군은 x_UF+x_AF≤n_F로 단 한 번만 반영된다. μ가 다르면 유체 간이 부등식이 아니라 LP를 사용한다. r*<1은 실제 법적·도크·생산 제약의 충분조건이 아니다. 참고: Chen & Dong (2024, Queueing Systems), https://doi.org/10.1007/s11134-024-09926-x ; J. Michael Harrison, Marcel J. López (1999, Queueing Systems 33, 339–368), https://web.mit.edu/6.454/www/www_fall_2004/elif/HarrisonLopez99.pdf .

실시간 이산 매칭에서는 y_vj∈{0,1}, ∑_j y_vj≤1, ∑_v y_vj≤1, y_vj≤E(v,j,t)P(v,j,t). 한 투어가 다른 투어와 같은 요청을 공유하는 경우 요청별 추가 중복 제한이 필요하다. 작은 검사에서 U/A 대기 각각 2, U/A/F 각 1대, 모두 물리적으로 적격이면 최대 3건이지 4건이 아니다. 이 값은 분석 최적값으로 고정하여 회귀 테스트한다.

### 3.3 초과수요 임계값 정책을 외부 도구에서 실험할 때

[제안] 새 정책은 아래와 같이 하나의 F 자원을 원자적으로 배정하는 순서로 구현한다. 서버 모형에서 임계값을 정한 뒤 그대로 실제 차량에 가져오지 말고 위치/휴식 제약을 추가한다.

- 각 전용군의 합법 투어를 기존 후보 생성 및 동일 점수로 선택.
- 요청 j의 전용군 예상 시작 s_own(j,t) 및 공유 차량 시작 s_F(v,j,t)를 현재까지 공개된 정보로 계산. 전용군이 없으면 s_own=∞로 정의하고 대안 경로를 확인.
- 기다림 절약 Δw=s_own−s_F [틱]. 생산/납기 여유 slack_j [틱]은 현재 입력만으로 예측.
- 진단적 승인 조건 예: Δw≥h_i 또는 slack_j≤b_i, 그리고 G_vj>0. h_i,b_i는 사전 등록 또는 탐색 세트로 설정하는 파라미터이지 실제 공장 표준이 아님. G_vj는 같은 장부의 비교 지평에서 해당 운송을 시작하는 경우와 보류하는 경우의 예측 비용 차이. 전환·빈 이동이 이미 원래 장부에 포함되어 있으면 두 번 빼지 않는다.
- F 한 대를 한 요청에 할당한 즉시 다음 후보에서 제외. 상대 클래스 보호 예약은 별도 게이트로 구현하되 F가 빈 채 유효 요청을 거절한 횟수와 틱을 기록. 서비스 중 선점 금지.
- 동시 도착, 시각 동률, 임계값 바로 아래·같음·위, 양쪽 전용 모두 바쁨, F 모두 바쁨, 법적 부적격, 한 클래스의 장기간 폭증을 각각 fixture로 제공.

공용 차량이 동일 물리 자격·비용·정보를 갖고 같은 제어가 가능한 경우, 공용 정책집합은 하드 전용 정책을 포함한다. 따라서 최적의 무제한 공용 제어보다 하드 전용 자체가 본질적으로 우월하다고 할 수 없다. 실제 개선 가설은 현재 배차 탐욕규칙의 오류, 위치 유지에 따른 전환 절감, 클래스별 서비스 보호, 탐색 단순화에 있다. 공용에도 가상 홈·예약을 부여해 같은 동작을 재현할 수 있는 P2를 비교해야 한다. 이 문단은 정책집합 포함관계에 따른 자체 논리이다. M-model 및 threshold 라우팅 구현의 비교 자료: https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf ; https://simul.iro.umontreal.ca/contactcenters/doc/msk/guidemsk.pdf .

### 3.4 출발 논문의 정답표와 실패 조건: 재현 목표로만

기존 보고서가 이미 상세 설명한 수치를 반복 해석하지 않고 테스트 설정/기대값만 추린다. 라이선스 및 코드 not found인 경우 논문 수치를 참조하고 새 구현의 독립 재현 여부를 별도 판단한다.

| 모델·원 논문 | 설정과 수치 목표 | TAKT에 그대로 적용하면 잘못되는 것 |
|---|---|---|
| Cao et al. 2021, Operations Research, Table 1 | 100서버, λ=60/min, 서비스평균 2min, 인내평균 4min, ρ=1.2. 공용/개별큐(JSQ): 지연확률 99.6%/52.5%, 20초 서비스수준 37.0%/55.4%, 이탈 16.7%/17.2%, 평균 잠재대기 44/61초 | 짧은 지연 목표는 개선되어도 평균대기는 악화. 고객 이탈을 외생 작지 취소로 모형화하지 말 것. 100서버의 개별 큐는 두 전용군이 아님. https://yunanliu.wordpress.ncsu.edu/files/2020/12/opre.2019.1976.pdf |
| Chen & Dong 2024, Queueing Systems, Table 1 | μ=1, μ_F=.85, θ=.2. λ=(25,25),(25,100),(25,225), (n_U,n_A,n_F)=(25,25,2),(25,100,4),(20,210,28). ξ=0,.5,1의 평균 총대기: 7.87/7.76/7.89, 10.38/10.15/10.26, 12.16/11.98/11.98. 표준오차 .09,.13,.18 | 비대칭 도착률이 있어도 동일 클래스 서비스/이탈 조건. 합법 차량 이동·생산 장부 없음. 이 값으로 29대의 공유 비율을 정하지 말 것. https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf |
| Chen & Dong 2024, Table 2 | c=1,h=1,a=2,μ=1,μ_F=θ=.85; c_F=1,1.2,1.4,1.6,1.8에서 유연 여유 계수 β_F*=1.7,.7,.3,0,0 | 유연성에 비용을 부과하면 해당 모델에서 유연군 0이 가능하다는 음성 결과. 전체 대수가 변하는 staffing 문제이며 60% 할증을 TAKT 전환 손익분기점으로 쓰지 않음. https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf |
| Legros et al. 2015, IJPE | 비대칭 서비스 목표·도착·분포에서 single pooling과 chaining의 비교. 세부 수치·정답 파일 not found | easy/common class 전담 방식은 우리 U/A+F와 다름. https://doi.org/10.1016/j.ijpe.2014.09.025 |

[논문 결과] 사람의 전략적 노력에 대한 수치도 경계용이다. Hummy Song, Anita L. Tucker, Karen L. Murrell (2015, Management Science 61(12),3032–3053), 응급실 전용 큐에서 평균 체류 약 17%, 대기 9% 감소라는 논문 결과는 인간 업무흐름 및 소유감과 관련된다. https://doi.org/10.1287/mnsc.2014.2118 . Mor Armony, Guillaume Roels, Hummy Song (2021, Operations Research 69(1),13–29)은 노력/처리율을 선택하는 전략적 서버를 모형화한다. https://doi.org/10.1287/opre.2020.2004 . 이번 조사에서 이 두 논문의 공개 원시자료·실행 패키지 및 라이선스는 not found. 차량의 자동 처리율을 17%나 9% 바꾸는 테스트는 근거가 없다. 사람 행동 효과와 위치·법규·경로 때문에 실제로 생기는 차량 점유시간의 차이를 별도 변수로 둔다.

## 4. 공개 대기행렬 데이터 및 실행 코드 — 실제 재현 가능한 부분

### 4.1 Cross-training dataset: 기존 v1보다 v4를 검토

[공개 자산] Andrei Sleptchenko, Hasan Turan (2017), Mendeley Data v4, https://data.mendeley.com/datasets/48fctynd77/4 ; DOI https://doi.org/10.17632/48fctynd77.4 . 판본 비교: https://data.mendeley.com/datasets/compare/48fctynd77?new=4&old=2 .

- 받는 방법: 기탁 페이지에서 v4의 JSON 및 제공되는 Python 읽기 코드. 기존 X007의 v1(https://data.mendeley.com/datasets/48fctynd77/1)과 섞지 말고 v4의 다운로드 목록, 파일 hash, 버전을 남긴다.
- 라이선스: v4 MIT로 표기. 원문이나 다른 판본의 라이선스를 대신 적용하지 않는다.
- 크기: 최대 6서버/6클래스. 문서상 각 기록된 사례의 실현 가능한 서버–클래스 배치에 대한 결과를 포함. 전체 가능한 서비스율·도착률 조합의 완전한 격자가 아님. 정확한 전체 행 수, 압축 및 해제 바이트수, 실제 두 클래스 레코드 수 not found.
- 출력: 클래스별 시스템 내 고객 수의 주변분포, 서버의 이용률, 클래스별 서비스 흐름/라우팅 결과. 개별 도착·완료 원시 타임라인, 독립 시드 및 전체 복제 스크립트 not found.
- 가능: 작은 호환 그래프의 전용/유연 배치, 서버 용량을 한 번만 세는 구현, 주변분포와 이용률의 독립 회귀검사.
- 불가: 29대 수치 그대로 재현, 거리·법규·비선점 실제 투어·BOM·작지 납기·총비용 검증.
- 결함: 공개 결함 등록/수치 오류 not found. JSON 스키마 및 레코드 정규화 검사는 아직 미실행. 표본분포를 재현하려면 원래 정책·분포·조건을 먼저 맞춰야 한다.

[제안] v4의 실제 두 클래스 행을 내려받은 후 graph, arrival rates, service rates, policy, moments, source record ID를 fixture로 변환한다. P(N_i=k) 합이 1, 서버 이용률 합과 λ_i가 보존되는지 먼저 검사. 크기 확대는 새로운 실험으로 분리한다.

### 4.2 QGym — NeurIPS 공개 큐 제어 벤치마크

[공개 자산] Haozhe Chen, Ang Li, Ethan Che, Tianyi Peng, Jing Dong, Hongseok Namkoong (2024), QGym, NeurIPS 37, Datasets and Benchmarks Track. https://proceedings.nips.cc/paper_files/paper/2024/hash/a7f67788f7b4d77fa7cd6887de3dcbe7-Abstract-Datasets_and_Benchmarks_Track.html ; 소스 https://github.com/namkoong-lab/QGym ; API 메타데이터 https://api.github.com/repos/namkoong-lab/QGym .

- 받는 방법: 저장소 clone, README 의 환경 설치와 실험 설정 디렉터리 이용. README 예시 명령 python main/run_experiments.py -exp_dir=reentrant_5 . 큐 모델 자체를 29대 M-model로 바꾸는 것은 신규 어댑터이며 공식 예제를 그대로 복제한 것이 아님.
- 라이선스: GitHub 저장소 MIT. 외부 종속 라이브러리와 데이터는 별도.
- 크기: GitHub API size=114457 KB(저장소 메타데이터 단위, 실제 다운로드 ZIP 크기나 전체 데이터셋 레코드 수가 아님). 다양한 네트워크 설정 및 정책 실험. 정확한 M-model 29대 인스턴스 수 not found.
- 가능: N-model 및 복수 큐/서버의 호환 행렬, 시간변동 도착, max-weight·다른 라우팅 규칙과 학습 정책을 동일 목표로 비교. 강한 공용 dispatch 후보의 외부 sanity test.
- 불가: 차량이 이동 중 계속 점유되는 실제 도크/투어와 EU 휴식, BOM 및 유한 판 장부를 그대로 표현한다는 증거는 not found.
- 알려진 주의점: README에 step의 done/truncated가 항상 False라는 인터페이스 설명이 있다. 학습/시험 길이 설정 test_T를 실제 물리 초·틱으로 오인하지 않는다. 문서의 mu 설명과 실제 서비스율 의미가 어긋나는 부분은 코드를 대조해야 한다. 이번 조사에서는 실행하여 버그를 재현하지 않았다. 큐 길이 제한·서비스 선점/비선점 의미도 실제 코드와 맞춰야 한다.

[논문/저자 저장소 결과] README의 N-model 예시 출력: cμ 170.0, MaxWeight 40.2, MaxPressure 40.2, FP 790, vanilla PPO 8800±28.5, PPO BC 100.9±1.9, PPO WC 44.3±1.8. 같은 README의 5×5 시간변동 예시에서 MaxWeight 15.2, vanilla PPO 12000±15.3. https://github.com/namkoong-lab/QGym . 이 수치는 해당 설정의 큐 비용 보고값이며 ±가 어떤 반복 통계인지, 시간 정규화 및 정확한 비용 단위는 설정과 평가 코드에서 확인해야 한다. 원 단위를 확인하기 전 TAKT 비용단위/시간으로 환산하지 않는다. **부정적 결과의 의미:** 복잡한 학습 배차가 강한 간단한 제어보다 현저하게 나쁜 설정이 존재한다는 저자 벤치마크이지, 하드 전용화의 우월성을 나타내지 않는다.

### 4.3 동적 큐 제어 비교 패키지: OR-benchmark-experiments

[공개 자산, 출판 상태 제한] Jing Dong, Daksh Mittal, Hongseok Namkoong (2026), working paper, SSRN https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6974119 ; https://github.com/namkoong-lab/OR-benchmark-experiments ; API https://api.github.com/repos/namkoong-lab/OR-benchmark-experiments . 저장소는 심사 중인 연구로 설명하므로 게재 확정 학술지/권호 not found.

- 받기: clone 후 환경 파일, case-specific 예제 및 sweep 설정. 예: bash src/or_benchmark/cs2/examples/ppo_run.sh .
- 라이선스: 저장소 MIT. 번들 QueueTorch 등 제3자 의존 코드의 라이선스는 별도 확인.
- 크기: API size=4735 KB(저장소 메타데이터, 다운로드 크기 아님). 두 연구 설정, 2-class 단일 서버 slowdown과 비정상적 disruption N-model. 정확한 인스턴스 및 복제 수 not found.
- 검증 가능: 부하·제어·분포 이동에 따라 DP, PPO, REINFORCE, pathwise 등 다른 기법의 결과가 달라지는지. 작은 exact comparator를 갖는 실험 구성.
- 검증 불가: 원래 M-model의 29대 결과, 자동차 물류 이동, 법규, 비용. 수치의 실제 TAKT 적용 not found.
- 알려진 버그/실행 실패: not found. 이번 채팅에서 패키지를 실행하지 않았고 심사 중 연구임을 별도로 표시한다.

### 4.4 ContactCenters: 전문군–일반군과 overflow gate의 독립 구현

Eric Buist, Pierre L'Ecuyer (2005), Winter Simulation Conference, 556–565, https://doi.org/10.1109/WSC.2005.1574295 . 공식 저장소 https://github.com/umontreal-simul/contactcenters ; 라이선스 원문 https://raw.githubusercontent.com/umontreal-simul/contactcenters/master/LICENSE.md .

[공개 자산] Java 기반 콜센터 이산사건 도구. 라이선스 Apache-2.0(라이선스 파일에 명시). README 빌드 mvn package, 다기술 콜센터 시뮬레이터 bin/mskcallcentersim. 공개 예제: https://simul.iro.umontreal.ca/contactcenters/doc/examples/examples.pdf ; 사용자 안내서 https://simul.iro.umontreal.ca/contactcenters/doc/msk/guidemsk.pdf .

- 크기: 안내 예제에는 3고객 유형, 2서버군, 3개의 2시간 운영 구간, 공통 클래스 및 전용 우선 라우팅이 있다. README 전체 example 수·저장소 바이트수 not found. 최소 일반군 가용 수 등의 threshold 라우팅 설명은 가이드 참조.
- 검증: 전용 우선순위, 공유군의 자격과 예약, NHPP 시간대별 도착률, 공통 변동 요인, queue–agent 매칭. 상류/조립 2유형과 전용2+공유1군을 구성하는 데 유용하다.
- 불가: 움직이는 차량의 빈 이동과 도크 접근, 운전시간, 적재 제약. 상담원의 이탈 및 후처리 가정을 그대로 가져오지 않음.
- 알려진 결함/호환성: README에는 특수 TCode2 doclet 때문에 표준 Javadoc 생성에 제약이 있는 점이 설명된다. 기존 Java/Maven 의존성의 실제 빌드 성공 여부와 시뮬레이터 수치 버그 not found.
- 실험 제안: 원 가이드 예제로 먼저 실행을 고정하고, 2클래스 3군, 이탈 없음, 외생 주문 타임라인 고정, 상이한 서비스시간, 게이트를 차례로 도입한다. 이탈을 켜면 별도 논문 재현 arm으로 이름 붙인다.

기존 보고서의 Ciw(MIT; https://github.com/CiwPython/Ciw )와 SimPy(자원 API https://simpy.readthedocs.io/en/latest/api_reference/simpy.resources.html )는 대안으로 유지한다. 이미 조사된 두 라이브러리를 다시 상세 조사하지 않는다. ContactCenters는 스킬 기반 라우팅, QGym은 경쟁 제어, Ciw/SimPy는 경량 참조 DES를 맡기면 서로 다른 구현을 교차 검사할 수 있다. 외부 전체 패키지 실행 결과: not found(미실행).

### 4.5 실제 사람 서버의 공개 데이터: SEE 연구실

[공개 자산] Technion Service Enterprise Engineering Laboratory 공개 데이터 목록 https://seelab.net.technion.ac.il/data/ ; Bern 대학 배포 안내 https://www.math-stat.unibe.ch/studium/skripten_und_lehrmaterial/datensaetze_imsv/callcenter/index_ger.html . 1999년 이스라엘 은행 콜센터의 12개월 월별 ZIP이 안내된다.

Lawrence Brown, Noah Gans, Avishai Mandelbaum, Anat Sakov, Haipeng Shen, Sergey Zeltyn, Linda Zhao (2005, Journal of the American Statistical Association 100(469),36–50), Statistical Analysis of a Telephone Call Center: A Queueing-Science Perspective, https://doi.org/10.1198/016214504000001808 ; 공개 원문 https://www.columbia.edu/~ww2040/8100S12/Brown2005.pdf .

- 크기: 전체 약 120만 통, 그중 상담원 서비스가 필요한 약 45만 통, VRU로 향하는 약 75만 통; 소규모 약 15명 상담원 센터. 전체 ZIP 바이트 수 not found. 두 숫자는 근사치이고 실제 CSV 행의 직접 검산은 하지 않았다.
- 받기: SEE 목록 또는 Bern 월별 데이터 다운로드 안내. 학술 연구 사용 시 자료 출처 인정 및 연구실 안내에 따를 것. MIT/CC 상업적 재사용 허가 not found; 학술 접근 허용을 곧바로 상용 엔진 번들 재배포 권한으로 보지 않는다.
- 가능: 시변 도착률, 서비스시간 분포, 클래스 구분, 이탈·검열의 영향, 실제 서버 데이터의 품질 검사.
- 불가: 운전기사 또는 자동 트럭의 노력 변화 추정, 이동·작지·부품 공급, 같은 날 공용/전용 반사실 비교.
- 자료 제한: 강의 기록에는 8월 인터넷 관련 별도 풀 및 서비스시간 기록의 변화가 언급된다. https://aviman.technion.ac.il/files/References/CallCenterTalk.pdf . 전후 비교 시 기간·분류·기록방식의 변화를 별도 처리해야 하며, 무작위 전용화 효과라고 볼 수 없다. 실제 행의 결측·중복률 not found.

이 데이터는 인간 상담원의 행동을 **분리하여** 검증할 근거다. 사람 서버의 이탈/소유감 관련 결과를 자동 트럭에 이식할 근거가 아니다.

## 5. 운송·동적 배차에 직접 가까운 데이터와 경쟁 과제

### 5.1 Huawei Dynamic Pickup and Delivery Problem (DPDP) — 우선 적용

[공개 자산, 대회 보고서] Hao, Lu, Li, Tong, Xiang, Yuan, Zhuo (2022), A Dynamic Pickup and Delivery Problem for Real-time Manufacturing Logistics, arXiv:2202.01256, https://arxiv.org/abs/2202.01256 ; https://arxiv.org/pdf/2202.01256 . 2021 ICAPS 관련 대회 안내 https://videos.icaps-conference.org/Competitions/index.html . 저자 원문의 PDF 및 문제 구성 페이지 확인. arXiv 보고서를 동료 심사 학술지 게재로 과장하지 않음.

| 항목 | 확인 내용 |
|---|---|
| 취득 | 원문이 연결한 대회 https://competition.huaweicloud.com/information/1000041411/introduction 및 https://competition.huaweicloud.com/information/1000041601/introduction . 접근 당시 JS 기반 안내에서 파일 본체를 확인하지 못함. 원문 설명과 형식은 읽을 수 있으나 현재 직접 다운로드 가능 여부 not found. |
| 크기 | 원문 대회 범위: 주문 50–4,000, 차량 5–100, 참가 152팀. 특정 29대 인스턴스 존재, 원시 CSV 총 바이트 및 이번 다운로드 확인은 not found. |
| 라이선스 | 대회 데이터와 재현 코드의 명시적 상업적 사용/재배포 라이선스 not found. 공개 대회 설명만 보고 오픈소스라고 부르지 않음. |
| 구조 | factory ID/좌표/도크 수, vehicle 정보, order 정보, route distance/time 등 CSV와 동적 JSON 교환 규격. 주문 item의 크기, pickup/delivery 위치, 생성 및 약속 시간, 적하/하역 시간, 차량 용량. |
| 실시간 | 대회 의사결정 10분 간격, TAKT 시간 단위로는 20틱에 해당. vehicle_info, unallocated_order_items, ongoing_order_items 등을 통해 공개 상태를 전달. |
| 유용성 | 두 클래스 차량 자격 어댑터를 추가하고 기존 pickup/delivery의 목적지/빈 이동/도크 자원/비선점 이동을 검증. |
| 불일치 | LIFO 적재, 특정 주문 분할 및 도크 처리, 차량 가용 시각 등 대회 고유 규칙. 공장 내 부품 BOM, 배치 재료 부족 정지, 원래 작지 수량, 운전자 주간/일일 법규는 동일하지 않음. |
| 결함/주의 | 도크 시각 동률 처리에는 모의 난수가 개입할 수 있고, 대회 특화 규칙의 외부 일반화는 미보장. 저자 원문도 문제 특화 알고리즘을 비교하는 맥락이다. 공개 버그 목록 및 동일 환경 재현 성공 not found. |

직접 근거: 위 arXiv 원문과 대회 안내. 예를 들어 표준품 1, 소형품 .5, box .25의 용량 단위를 쓰는 사례는 DPDP 문제 정의를 위한 것이며 TAKT 부품 용량 계수로 교체하지 않는다.

[확립, 대회 목표의 차이] 목적함수는 도착/약속 시각의 초과 및 차량 거리의 결합으로 설명된다. f_1을 배송 도착 지각 합, f_2를 거리/K 형태의 평균 차량 거리로 쓴다(K는 평가의 차량 수 정의에 맞춰야 함).

$$
f_1=\sum_j (a_j-d_j)^+,\quad
f_2=\frac{1}{K}\sum_v L_v,\quad F=\lambda f_1+f_2.
$$

a_j는 대회 정의 도착/납품 시각, d_j 약속 시각, L_v는 주행거리. 대회 점수의 λ·동일 주문 아이템 집계 방식은 해당 인스턴스 평가기와 맞춘다. 근거: https://arxiv.org/pdf/2202.01256 . **원래 TAKT에서는 이 식을 사용하지 않는다.** 운송 납품 지각은 생산 작지 지각이 아니며, 원래 장부는 틱×작지 수량×요율, 정지·재고·트럭비를 함께 포함한다. 대회는 일 종료 후에도 모든 주문을 처리하는 제약을 갖는 반면 TAKT는 유한 판 종료의 미완료가 존재한다. DPD 대회 점수가 낮아도 TAKT 비용이 낮다는 보장은 없다.

[제안] 파일 접근이 다시 가능해지면 factory ID에 U/A 라벨을 붙이되 이는 자체 합성 라벨이며 실제 제조공장의 역할을 확인했다는 뜻이 아니다. 대회 원본 인스턴스의 점수 복제와 29대 스케일 변경 실험은 분리. 원본 주문을 지워 29대에 맞추거나 비현실적인 driver 규칙을 끄고 TAKT 결과라고 하지 않는다.

### 5.2 RinSim 및 동적 물류 재현 패키지

Rinde R. van Lon, Tom Holvoet (2012), IEEE SASO, 231–232, RinSim: A Simulator for Collective Adaptive Systems in Transportation and Logistics. 공식 서지/프로젝트 https://rinsim.rinde.nl/about/ ; https://rinsim.rinde.nl/ ; https://github.com/rinde/RinSim ; https://api.github.com/repos/rinde/RinSim .

[공개 자산] Apache-2.0 Java 이산사건 운송 시뮬레이터, Maven 빌드. API size=24372 KB(저장소 메타데이터; ZIP 용량 아님). 도로, 이동, parcel, depot, 차량, 이벤트 기반 시나리오와 중앙/분산 제어를 모형화한다. 현재 설치 및 테스트 성공 여부 not found.

더 중요한 자산은 같은 저자들의 2015 PRIMA 논문 Towards Systematic Evaluation of Multi-Agent Systems in Large-Scale and Dynamic Logistics, https://doi.org/10.1007/978-3-319-25524-8_16 ; 공개 원문 https://lirias.kuleuven.be/bitstream/123456789/512404/1/van-Lon%2C-Holvoet-2015-Towards-systematic-evaluation-of-multi-agent-systems-in-large-scale-and-dynamic-logistics.pdf .

원문에서 연결하는 고정 자산:

| 자산 | DOI | 사용 및 상태 |
|---|---|---|
| 시나리오 | https://doi.org/10.5281/zenodo.27364 | 원문 참조로 위치 확인. archive 직접 다운로드·checksum·라이선스 not found |
| 시나리오 생성기 | https://doi.org/10.5281/zenodo.27362 | 원문 참조. 정확한 실행환경 및 라이선스 not found |
| 결과·분석 패키지 | https://doi.org/10.5281/zenodo.27365 | 원문 참조. 실제 파일 다운로드·재실행 not found |
| 특정 시뮬레이터 판본 | https://doi.org/10.5281/zenodo.27360 | RinSim 고정 판본 참조. archive 라이선스 별도 확인. 일반 저장소 Apache-2.0과 구분 |

[논문 설정] 3×3×3×50=1,350개 시나리오. dynamism .2/.5/.8, urgency 5/20/35분, scale 1/5/10. 차량 10/50/100대 및 주문 240/1,200/2,400건, 8시간 지평, 10×10km 평면, 50km/h, 5분 적하/하역이라는 실험 조건. 원문은 depot 복귀 조건을 사용한다. URL: 위 PRIMA 공개 원문 및 DOI.

- 가능: 동일 동적 주문 타임라인에서 분산/중앙 정책의 이동·지연·처리율을 비교하고, 예측 불확실성과 긴급도의 상호작용을 검증하는 통제 실험.
- 불가: 29대 고정으로 발표된 정답은 not found. Euclidean 평면, 균일 속도, 8시간 등의 가정을 실제 지역 도로 또는 8.6일 판으로 동일시할 수 없다.
- 결함/주의: 실제 설치 이슈·시나리오 생성기 버그 not found. 오래된 Java 의존성과 고정 seed, 이벤트 순서, 버전은 재실행 전에 확인. 실험에 명시된 강제 복귀를 TAKT의 현재 켜진 정책에 강제로 적용하면 독립 변수를 섞는 오류.
- [제안] 시나리오 파일을 얻으면 원본 baseline을 먼저 재현하고, 같은 generator에서 29대를 지정한 신규 인스턴스를 별도 생성한다. 외부의 원래 생성기 라이선스가 미확인되면 원문 수학 조건만 참고해 독자 생성한다.

### 5.3 Jeong–Chae 동적 주문 데이터: 공개 정보 누출 방지 시험

[공개 자산] Dongjin Jeong, Junjae Chae (2024), Mendeley Data, https://data.mendeley.com/datasets/5h526jk8j9/1 ; DOI https://doi.org/10.17632/5h526jk8j9.1 .

- 취득: 기탁 페이지에서 JSON 및 설명 자료 다운로드. 라이선스 CC BY 4.0. 저자 및 DOI와 수정 여부 표시. 원래 결과와 분리하여 각 arm의 입력을 고정.
- 크기: 설명상 한 복제당 360 orders. 복제 총수, 정확한 바이트 수 not found.
- 내용: 동적 주문, 긴급도 및 정확한 예약 시각과 허용 납기 이내 서비스의 비교에 사용할 수 있는 데이터. JSON은 현재 주문뿐 아니라 기존 상태/이전 정책 결정과 관련된 필드를 포함.
- 검증 가능: 공개된 시점의 주문만 보고 처리하는 실시간 제어, 사전 약속 및 납기 목표의 차이.
- 불가: 실제 공장망·도로·29대 비용 및 법적 자격.
- 알려진 위험: 설명에서 재사용할 때 currOrder 중심으로 사용하도록 안내한다. 기존 정책이 생성한 상태와 결정 필드를 새로운 정책의 외생 수요처럼 재생하면 정보 누출 및 비교 편향이 생긴다. 데이터 결측이나 특정 버그의 실제 재현 not found.

[제안] 원본 주문 ID/release/due를 추출해 별도 immutable trace를 만들고 결정 이력은 정답/참고 출력으로 분리한다. 미래 release 이후의 주문은 그 이전의 dispatch API에 존재하지 않아야 한다. URL: https://data.mendeley.com/datasets/5h526jk8j9/1 .

### 5.4 EURO-NeurIPS 2022 VRP 대회: 강한 공용 배차 대조군

Wouter Kool, Christian Bliek, Daniele Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, J. Gromicho (2022 대회, PMLR 220에 게재된 2023 proceedings), The EURO Meets NeurIPS 2022 Vehicle Routing Competition, https://proceedings.mlr.press/v220/kool23a.html . 공식 규칙 https://ortec.github.io/euro-neurips-vrp-2022/ ; 공개 quickstart 코드 https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

- 취득: 공식 quickstart clone 후 controller 및 solver 인터페이스와 제공된 인스턴스 디렉터리, 문서의 정적/동적 평가 예시를 사용.
- 라이선스: quickstart 코드 MIT, 대회 문제 데이터 CC BY-NC 4.0. **비상업적 조건이 있어 상업용 TAKT 번들/서비스에 그대로 넣지 않는다.** 별도 허가 여부 not found.
- 크기: 200–1,000 고객 규모, 현실 도로 기반 비유클리드 거리/시간, 1시간 epochs의 동적 문제, 13주간 50팀 이상 참여라는 논문/대회 설명. 전체 ZIP 바이트와 현재 모든 인스턴스 수 not found.
- 검증 가능: 강한 공용 위치 기반 계획, 각 시점의 도착 공개, 미래정보 제한, held-out 인스턴스 평가, 스코어 재현.
- 불가: 원 대회는 동일 29대 강제 배정이 본질인 문제와 달리 차량 대수 제약/목표가 다르고, 출발 시간창은 hard constraint이며 시간 지각/대기/생산정지에 대한 원래 장부와 다르다. 이 대회 최적값을 TAKT 비용으로 비교하지 않음.
- 주의: 목적은 대회 정의 travel duration이며 대기시간/작지 비용을 같은 항목으로 집계하지 않는다. 대회 데이터의 비상업 제한, 제출 평가기와 현재 버전의 차이는 실험 계약에 명기. 공개 버그 목록·현재 controller 실행 여부 not found.

[제안] 경쟁 수준 공용 위치 기반 배차를 약한 탐욕 공용보다 우선 대조군으로 삼는 방법을 참고한다. 대회 코드의 solver interface는 참고하되 데이터 이용 권한을 확인한 연구 환경에서만 실행한다.

### 5.5 SVRPBench — 확률 교통 및 분포 밖 강건성

Ahmed Heakl, Yahia Salaheldin Shaaban, Salem Lahlou, Martin Takac, Zangir Iklassov (2025, NeurIPS Datasets and Benchmarks Track), SVRPBench, https://proceedings.neurips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html . 데이터 https://huggingface.co/datasets/MBZUAI/svrp-bench ; 코드 https://github.com/yehias21/svrpbench (기존 주소 https://github.com/yehias21/vrp-benchmarks ).

- 취득: HF dataset의 정식 판본 및 저장소 clone, 코드와 데이터의 commit/revision을 기록.
- 라이선스: 데이터 카드 MIT, 코드 저장소 MIT로 표시. 외부 교통 원자료의 재배포 조건은 별개.
- 크기: 데이터 카드상 560 rows. README의 문제 범위 10–1,000 규모, multi-depot/vehicle 설정 및 확률 교통. 실제 원본 교통 데이터의 다운로드 파일, 560행 각각의 물리적 관측 의미, 압축 바이트 수 not found.
- 설정: README는 Abu Dhabi, Michigan, Milan 환경에 대한 보정 및 lognormal delay/사고 등의 합성 교통 조건을 설명한다. 이것은 자동차 부품 공장의 실제 구간별 차량 관측 전체가 아니다.
- 가능: 전환·이동시간 분포와 평균/꼬리 지연 민감도, 동일 시드 분포 변화, 학습·휴리스틱 배차의 분포 밖 평가.
- 불가: TAKT BOM·정지비·운전자 휴식·공장별 전용 배차. 실제 29대 부분 pooling 우월성 not found.
- 부정적 결과: 논문 초록의 POMO/AM 등 학습 방법에 대한 분포 이동 상황에서 20% 초과 성능 악화 보고는 해당 벤치마크의 결과이다. 실제 경제성 감소 20%나 특정 pooling 손실로 해석하지 않는다. 정확한 지표·설정 및 ±는 원문 해당 표와 평가 코드에서 맞춘다.
- 버그: 개별 레코드 품질, 사고/교통 모형의 현실 오차, 알려진 코드 버그 not found. 현 채팅에서 실제 패키지 실행하지 않았다.

근거: 논문 및 데이터 카드/README URL 위와 같음.

## 6. 실제 독일 운송 데이터 — 위치 전환 및 점유시간의 실측 검증

### 6.1 DT-DISPO: 실제 차량 배차 이력의 우선 후보

Winkler, Brödel, Heindl, Klein, Paper (2026, Data in Brief 67, 113019), https://doi.org/10.1016/j.dib.2026.113019 ; 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ . 원시 데이터 https://zenodo.org/records/19052657 ; DOI https://doi.org/10.5281/zenodo.19052657 .

| 항목 | 관측 및 제약 |
|---|---|
| 크기 | 기탁 자료 설명: CSV 한 파일 약 2.5 MB, MD5 fd00233fe87b9f84cbac6245904b7bd8. 31,352 trips, 120 trucks(37+83), 285 unique days. 논문 및 저장소 기술이며 직접 다운로드/hash 검산은 미수행. |
| 데이터 기간 | 2024년 두 사업자 자료. 설명에 5개월 및 10개월과 전체 16개월이라는 표기가 함께 나타남. 불일치의 원인은 not found. 임의로 15/16 중 하나를 고쳐 쓰지 않는다. |
| 취득 | Zenodo 레코드의 CSV. 당시 접근 제한(429 등)으로 본체 및 라이선스 메타데이터를 직접 확정하지 못함. DOI와 공개 논문에서 자산 위치 및 기술을 확인. |
| 라이선스 | 기탁 CSV의 명시적 사용·재배포 라이선스 not found. Data in Brief 논문의 공개 열람 조건이 데이터 라이선스와 같다는 가정 금지. |
| 정보 | 실제 배정 차량/기사 ID, 운행·예정 시간창, 거리, 위치 관련 항목. 익명화되며 날짜와 좌표를 이동시킨 변환 존재. |
| 관측 제한 | 시작/종료/시간창 누락 등 일부 기록은 정제 단계에서 제외. 실제 수요의 미배정 요청, 적재량·부품 품목·수량·자세한 적하/하역 내용 등은 확인되지 않음. 해당 자료는 지역 화물 운송 운영이지 BMW 등 특정 판의 인바운드 운송 로그가 아님. |
| 가능 | 실제 차량별 연속 운행의 간격, 시간창 이질성, 가동/비가동 시점, 위치 전환의 후보 거리/시간 분포, 특정 노선의 과도한 합성 이동 가정 검사. |
| 불가 | 실제 반사실 배차의 효과, U/A 라벨 실측, 빈차 확정, BMW 등의 정확한 도로 매핑, 생산정지 및 법적 위반의 완전한 재현. |

원문과 DOI 위 참조. 관측된 운행 간격만으로 빈 이동시간이라고 확정하지 않는다. 차량 v의 정렬된 운행 i,i+1에서

$$
g_{v,i}=t^{start}_{v,i+1}-t^{end}_{v,i},
$$

g의 단위는 원 기록 시간단위를 정규화한 뒤 틱으로 변환. 휴식·대기·비기록 운행·시간창 등이 섞일 수 있으므로 g는 빈 복귀가 아니라 관측 간격이다. 거리나 시각이 겹치는 음수 g는 정제 대상 플래그이며 원자료가 잘못되었다고 단정할 수 없다. 같은 차량, 날짜별 시간 분할에 대해 quantile(g), quantile(distance), 연속 목적지 차이 등을 산출하는 것이 실제 TAKT 전환 비용 R의 약한 현실성 검사다. 특정 분위수 및 U/A 전환 평균: not found(미계산, 라벨 없음).

### 6.2 DT-CARGO: 중량 차량의 속도·정차 신호

Balke, Adenaw (2023, Data in Brief 48, 109246), https://doi.org/10.1016/j.dib.2023.109246 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ . 2023 자료 https://zenodo.org/records/7599687 ; 2025 별도 갱신 https://zenodo.org/records/16411298 .

- 취득: Zenodo 버전별 파일 다운로드. 2023 v1 설명 약 5.7 GB, 54대 N3 차량, 4개 차량군, 약 126만 km, 속도 10Hz. 2025 갱신 레코드(저자 Balke, Adenaw, Anna Paper) 약 9.7 GB. 두 판본을 단일 관측으로 합산하지 않는다.
- 라이선스: 기탁 자료 라이선스 직접 확인 not found(접근 제한). 논문의 공개 열람 및 자료 원본 권리는 구분한다.
- 기간 차이: 논문 및 레코드 설명에 7개월/12개월의 표현이 각각 나타난다. 동일 표본 정의인지 및 차이 해소 not found. 버전별 포함 범위를 확인한 뒤 분석.
- 가능: 차량 속도 이력, 정지·이동 시간 비중, 실제 속도 변화 및 이동 패턴. 10Hz 관측을 30초 단위로 집계하면 한 완전 틱당 300개 샘플에 해당(단순 환산; 불규칙·결측 관측은 실제 타임스탬프로 적분).
- 불가: 위치 익명화/제거 때문에 공장 간 실제 도로 기종점, U/A 전환, 빈차 여부, 부품 내용 및 작지 납기를 직접 구하지 못한다.
- 결함/주의: 개별 레코드 결측률, 센서 오류 정량값, 실제 버그 not found. 정지신호가 도크 대기인지 휴식인지 신호 대기인지 자동 분류했다고 주장하지 않는다.

직접 출처: 위 Data in Brief 논문 및 두 Zenodo 레코드. [제안] 속도 v_k를 m/s로 통일한 뒤 거리 적분 D≈∑ v_k Δt_k, 이동비율은 유효 관측시간 중 v>v_min인 시간의 비율로 정의한다. v_min은 센서 분해능을 고려한 사전 정의 임계값이며 실제 적재 구분이 아니다. 구간을 모형에 적용할 때 법적 운전/휴식의 판정을 데이터로 대신하지 않고 기존 엔진의 규칙을 사용한다.

### 6.3 두 데이터의 역할 분리 및 관측 편향

| 물류 검증 대상 | DT-DISPO | DT-CARGO | 보완 자료 |
|---|---|---|---|
| 차량별 순서 및 시간창 | 적합 | 제한 | Huawei DPDP 입력 형식 |
| 속도·정차의 분포 | 집계 수준 | 적합 | SVRPBench 합성 혼잡 스트레스 |
| 이동 경로의 제약 | 익명화된 관측 | 정확한 위치 not found | 대회 도로 행렬 또는 원래 판의 도로 |
| 실제 U/A 구분 | not found | not found | TAKT 자체 라벨 |
| 공용→전용 인과효과 | not found | not found | 동일 외생 수요 paired TAKT |
| 기존 장부 및 법규 | 불완전 | 불완전 | TAKT 봉인 기준판 |

이 데이터로 실제 전용 비율을 임의 추정하거나, 관측된 사업자 간 생산성 차이를 전용화 효과로 회귀해서는 안 된다. 현장과 지리적 대표성의 한계가 있는 관측 자료는 calibration 후보이고 효과 검증은 아니다.

## 7. 재고·계층 물류의 공개 벤치마크 및 자동차 사례의 재사용 가능성

### 7.1 DIMACS Inventory Routing Problem (IRP) challenge

[공개 자산] DIMACS Vehicle Routing Implementation Challenge의 Inventory Routing 페이지, https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing .

관련 원 논문 Claudia Archetti, Nicola Boland, Maria Grazia Speranza (2017, INFORMS Journal on Computing), A Matheuristic for the Inventory Routing Problem, https://doi.org/10.1287/ijoc.2016.0737 . 인스턴스 안내 https://www.leandro-coelho.com/instances/inventory-routing/ .

- 취득: DIMACS 문제 설명과 small/large 인스턴스 링크, 별도 IRP 공개 인스턴스 보관소. 어떤 라이선스인지 not found. 공개 파일을 상용 재배포하는 것은 별도 확인.
- 크기: 원 연구에서 small 640개, 그중 최적해를 알 수 있는 402개, large 240개(최적값 부재). 원 논문의 비교 집합이며 DIMACS 페이지 전체 파일 수와 동일하다고 가정하지 않는다. 전체 압축 바이트·최신 정답 파일의 동일 판본 여부 not found.
- 목적: 재고 보유와 운송 비용의 결합. 전형적으로 인스턴스에 공급자, 고객, 수요, 초기 재고, 적재 용량, 거리, 기간 등의 정보가 있다. 정확한 문제변형별 조건은 챌린지 설명과 인스턴스별 원문을 사용한다.
- 가능: 간단한 재고 balance, stockout 방지 제약, 경로·차량 적재 용량, 알려진 최적/상한/하한의 독립 검산.
- 불가: 유한 기간 작지 지각을 허용하며 그 비용을 청구하는 우리 장부와 같지 않음. 특히 재고 부족을 불허하는 외부 IRP에서 feasible하지 않은 정책이라도 TAKT는 정지비와 지각비를 집계하며 종료할 수 있다. 이 차이를 없애고 비교하면 안 된다.
- 결함/주의: large의 정답 불확실성(최적값 없음)을 명시. best known solution은 증명된 최적해가 아닐 수 있다. 파일별 버그·수치 오류 not found.

참고: Skålnes, Ben Ahmed, Hvattum, Stålhane (2024, European Journal of Operational Research 313, 992–1014), https://doi.org/10.1016/j.ejor.2023.08.010 . 해당 연구의 더 큰 변동 수요 실험 범위 270개, 10–200 고객 및 최대 12기간이라는 저자 설정은 검토할 가치가 있으나 정확한 원본 인스턴스 다운로드·라이선스·동일 판본 독립 실행 not found. 직접 가용한 고정 정답으로는 분류하지 않는다.

[제안] IRP의 stock balance 단위검증을 먼저 사용한다.

$$
I_{p,k,t+1}=I_{p,k,t}+A_{p,k,t}-B_{p,k,t},
$$

I는 품목 k의 공장 p 재고[수량], A는 실제 도착·검수 후 사용 가능해진 입고량, B는 배치에서 실제 소비한 양. 제품 생산·불량·회수 등이 있는 원래 엔진은 해당 항을 기존 규칙에 따라 추가한다. 이 식 자체는 보존 검사의 간이 형태이며 외부 IRP가 TAKT의 lot/BOM를 검증한다는 뜻이 아니다.

### 7.2 CLLIB: 독일 도시 2계층 물류 벤치마크와 명시적 정정 기록

Lange, Gückel, Fontaine, Gschwind (2025), CLLIB, Zenodo 기탁, https://zenodo.org/records/17303876 ; 관련 코드 https://doi.org/10.5281/zenodo.17307312 . 특정 journal/권호는 이번 확인 범위에서 not found.

- 취득: Zenodo 레코드의 인스턴스/설명 및 별도 코드 DOI. 전체 2.6 GB라는 레코드 안내, core ZIP 약 335.5 MB, 3개 독일 도시의 3,564 instances, 10–500 고객, 93,150개의 추가 analytics라는 기술. 이번 채팅의 실제 다운로드 및 파일 checksum 검산은 not found.
- 라이선스: 레코드의 학술 사용 안내와 코드/데이터의 구체적 SPDX/CC/상업 재배포 조건을 구분한다. 명확한 재배포 라이선스 not found.
- 가능: 2계층 운송·satellite·공간별 서비스, 차량과 중간 시설 용량, 계층 간 이동/자원 병목을 모델링하는 단위 시험.
- 불가: 도시 consolidation은 자동차 부품의 생산 상류–조립 관계와 다르며 생산 BOM, 생산 작지 정시율, 법적 운행 및 29대 공용/전용 정책을 직접 검증하지 않는다.
- **문서상 알려진 정정:** satellite의 기간별 최대 부피를 설명하는 값에 정정이 명시되어 있다. 해당 수정식은 600000 cm³ × log2(total maximum number of vehicles)이다. 출처: https://zenodo.org/records/17303876 . 이 정정이 모든 원 인스턴스의 값까지 잘못됐다는 뜻은 아니므로 실제 버전과 manual을 맞추고 검사한다. 용량 값은 TAKT 도크 또는 트럭의 물리적 용량 계수로 그대로 사용하지 않는다.

2계층 병목과 중간 시설을 분리해, 같은 차량 capacity를 두 계층에 동시에 배정하는 오류를 정적 정답으로 검출한다. 단, 해당 자산을 배포하거나 복제하기 전 라이선스 확인이 필요하다.

### 7.3 자동차 밀크런 직접 관련 공개 저장소 — 보류 대상

[탐색 후보] https://github.com/xyz20260707/ALNS-RFE ; API 메타데이터 https://api.github.com/repos/xyz20260707/ALNS-RFE . README에서 Milk run planning for automotive manufacturing with proportional part coordination and container unit pickup 관련 알고리즘, C++17, 경로 빈도/재고·부품 비례 조건을 설명. 연계 논문의 최종 저자, 출판연도, 게재 학술지 및 DOI not found. 저장소의 push 일시를 논문 출판일로 대신하지 않는다.

- 취득: 공개 저장소 열람. API size=7391 KB(메타데이터), 정확한 인스턴스 수 및 데이터 기원 not found.
- 라이선스: API license=null, 명시적 오픈소스 이용 권한 not found. **public repository이지만 오픈소스로 확정할 수 없다.** 코드를 그대로 통합하지 않는다.
- 가능: 명시적 권한과 논문/인스턴스 확인 후 용기 단위 픽업 및 비례 공급 가설의 후보 비교.
- 불가: 실제 29대 동적 부분 전용, 실시간 법규, 원래 생산 장부의 검증.
- 결함/재현: not found. 직접 컴파일하지 않았다.

자동차 제조 인바운드 밀크런의 사례 논문은 기존 보고서의 Anne Meyer, Boris Amberg (2018, Transportation Research Part E 113,147–169), https://doi.org/10.1016/j.tre.2017.07.004 . 실제 기업 로그나 공개 반복 실행 패키지를 이번 조사에서 확인하지 못했다. 사례 논문의 존재와 데이터 공개를 구분한다.

## 8. 29대 고정 독립 정답 테스트: 공유 용량 이중계수와 비대칭 음성 사례

기존 X007 원문이 이미 29대 확률적 축약 DES 및 가상의 전환시간 0/60틱 비교를 수행했다. 이번에는 다른 검증 도구인 **한 시점의 정확한 최대 매칭**을 작성하여, 복잡한 공장 DES 없이도 독립 검증 가능한 정답을 계산했다. 계산 데이터 및 코드 자체는 아래에 포함하며 외부 실측이 아니다.

### 8.1 설정과 정답식

[자체 시험 가정] 29대가 모두 법적/물리적으로 가능한 유휴 상태. 모든 요청은 한 틱짜리 동일 작업, t=0 도착, t=1 완료 목표. 비용 없는 전환, 위치·경로·BOM·도크 제약 없음. 각 파동은 독립적인 초기 상태에서 실행. 28개 요청만 주어 최소 1대가 남는 음성 대조를 만든다.

p∈{.20,.35,.50,.65,.80}는 사전 등록한 **명목 단위 workload U 비중**. 실제 공장 비중 아님. 중심 U 요청 수 b=floor(28p+0.5), 각 p에서 (q_U,q_A)=(b−4,28−b+4) 및 (b+4,28−b−4) 두 파동을 시험한다. 각 파동 요청 수는 동일 28, 전용/공유/공용 arm에 동일하게 재생. 가능한 대수:

- F: (0,0,29)
- D: (round-half-up(29p), 29−round-half-up(29p),0)
- M: (round-half-up(26p), 26−round-half-up(26p),3)
- MF: (13,13,3), p에 적응하지 않는 음성 대조

각 파동 최대 정시 처리건수의 정답:

$$
z=\min(q_U,n_U)+\min(q_A,n_A),\qquad
m=z+\min(n_F,q_U+q_A-z).
$$

증명: 전용군은 자신의 클래스 최대 min만큼 처리하고 그 나머지 요청만 F와 연결된다. 이 구성에서 F는 남은 두 클래스 모두에 적격이라 min(n_F,잔여수)만큼 처리할 수 있다. 더 많은 처리는 군별 용량 또는 요청 수를 넘으므로 불가능하다. 이 정답은 3군의 호환 그래프에 대한 정확한 상한이며 실제로 달성 가능하다. 물리 자격이 서로 다른 경우 일반 maximum matching/투어 중복 제한으로 바꾼다. 출처: 본 보고서 자체 유도, 그래프 구조 참고 https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf .

### 8.2 실제 자체 계산 결과

| p | 두 파동의 U/A 요청수 | F 정답(파동1,2) | D 배치 및 정답 | M 배치 및 정답 | MF 배치 고정 정답 |
|---:|---|---|---|---|---|
| .20 | (2,26),(10,18) | 28,28 | 6/23/0: 25,24 | 5/21/3: 26,26 | 18,26 |
| .35 | (6,22),(14,14) | 28,28 | 10/19/0: 25,24 | 9/17/3: 26,26 | 22,28 |
| .50 | (10,18),(18,10) | 28,28 | 15/14/0: 24,25 | 13/13/3: 26,26 | 26,26 |
| .65 | (14,14),(22,6) | 28,28 | 19/10/0: 24,25 | 17/9/3: 26,26 | 28,22 |
| .80 | (18,10),(26,2) | 28,28 | 23/6/0: 24,25 | 21/5/3: 26,26 | 26,18 |

| p | F 즉시 목표 달성 | D 즉시 목표 달성 | M 즉시 목표 달성 | MF 즉시 목표 달성 | F,D,M,MF 두 파동의 잃은 가능 매칭 수 |
|---:|---:|---:|---:|---:|---|
| .20 | 100% | 87.50% | 92.86% | 78.57% | 0,7,4,12 |
| .35 | 100% | 87.50% | 92.86% | 89.29% | 0,7,4,6 |
| .50 | 100% | 87.50% | 92.86% | 92.86% | 0,7,4,4 |
| .65 | 100% | 87.50% | 92.86% | 89.29% | 0,7,4,6 |
| .80 | 100% | 87.50% | 92.86% | 78.57% | 0,7,4,12 |

각 행의 분모 56(두 독립 파동의 28+28 요청). 잃은 가능 매칭 수는 (28−m_1)+(28−m_2). 유휴차량은 각 파동 29−m이며 그중 1대는 공용에서도 피할 수 없는 유휴이다. 해당 fixture에서는 모든 차가 물리 적격이므로 나머지 유휴의 수와 잃은 매칭이 같다. 일반 TAKT에서는 그렇지 않다. 정확한 계산이며 신뢰구간이 필요한 표본 추정이 아니다.

[자체 계산의 해석] 3대 overflow는 D보다 3건을 더 즉시 처리하지만 F의 56건에는 못 미친다. p 극단에서 고정 13/13/3의 즉시 처리 성과는 78.57%. **전환 손실이 없는 조건에서는 전용+공유가 완전 공용보다 나아야 할 이유가 없다는 음성 대조**다. 모든 미처리 요청은 유지되고 다음 틱에 각 클래스 자격으로 처리할 수 있다. 이 fixture의 다음 틱에 한 건을 처리할 때 지각 1틱×수량 1×요율 1이라는 장난감 대안 장부를 붙이면 지각비용 대용치는 표의 잃은 가능 매칭 수와 동일하다. 원래 TAKT 정지·작지·트럭·재고 장부가 아니며 표의 즉시 목표 달성은 원래 OTIF가 아니다. 실제 29대 비용 및 OTIF 비교: not found.

### 8.3 전체 재현 코드 (독립, 외부 패키지 불필요)

아래 Python 코드는 위 표를 재현한다. 외부 라이선스 미확인 데이터를 포함하지 않는다. 조사자가 작성한 수학 정답이며 실제 엔진 정책 실행 코드는 아니다.

~~~python
from fractions import Fraction

P = [Fraction(1, 5), Fraction(7, 20), Fraction(1, 2),
     Fraction(13, 20), Fraction(4, 5)]

def rhu(x):
    return (x + Fraction(1, 2)).numerator // (x + Fraction(1, 2)).denominator

def match(q, n):
    u, a = q
    nu, na, nf = n
    assert nu + na + nf == 29
    assert min(u, a, nu, na, nf) >= 0
    z = min(u, nu) + min(a, na)
    m = z + min(nf, u + a - z)
    assert 0 <= m <= min(29, u + a)
    return m

expected = [
    ((25,24),(26,26),(18,26)),
    ((25,24),(26,26),(22,28)),
    ((24,25),(26,26),(26,26)),
    ((24,25),(26,26),(28,22)),
    ((24,25),(26,26),(26,18))
]

for i, p in enumerate(P):
    b = rhu(28*p)
    q = [(b-4, 28-b+4), (b+4, 28-b-4)]
    d, m = rhu(29*p), rhu(26*p)
    arms = [(0,0,29), (d,29-d,0), (m,26-m,3), (13,13,3)]
    out = [tuple(match(w, n) for w in q) for n in arms]
    assert out[0] == (28,28)
    assert tuple(out[1:]) == expected[i]
    print(float(p), q, arms, out,
          [sum(x)/56 for x in out], [56-sum(x) for x in out])
~~~

[제안] 実装側 fixture에는 중복 배차를 검출할 truckId, requestId, tick별 할당 배열을 함께 보관한다. 단순 성능지표가 맞더라도 동일 차량 ID가 동시에 두 요청을 처리하면 실패. h=0으로 양쪽 overflow를 무조건 허용한 정책은 위 최대 매칭과 비교한다. h가 너무 높아 F를 놀게 만들면 그 손실을 따로 계측. 전환비용을 처음 추가하는 양성 스트레스는 이미 기존 보고서의 별도 합성 모형에 있으므로 본 계산에서는 전환 페널티를 억지로 조정하여 M을 승리시키지 않았다.

## 9. 실제 TAKT의 29대 비교 계약: 외부 자료가 바꾸는 검증 방법

### 9.1 고정 arm 및 비대칭 요구

[제안, 내부 실험 계약 보존] 원래 판 외생 작지/수요, 법적 적격, 지평 H, 생산 스케줄, 초기 상태, 차량 29대, 차량 종류·초기 위치, 도크, 요율, 기존 후보 투어 생성, 현재 복귀/머무름 스위치를 고정. 이번 조사에서 외부 대회 도착 시각과 기존 작지 시각을 혼합하여 baseline을 변경하지 않는다.

| arm | 배치 | 실제 검증 목적 |
|---|---|---|
| P0 | 0/0/29, 현 제어 | 봉인 기준 |
| P1 | 0/0/29, 동일 위치/납기/정지 고려 점수 | 강한 공용, QGym/VRP 등에서 구조 참고 |
| P2 | 0/0/29, 가상 홈·예약/overflow 논리 | 물리 전용의 필요성 반증 |
| D | n_U+n_A=29, F=0 | 완전 전용 |
| M0 | n_U+n_A+n_F=29, F=1,2,3,4,6 등 후보, 게이트 0 | 공유 자체 |
| M1 | M0와 같은 분할, h_i,b_i 및 보호 예약 | 임계값 효과 |
| MF | 13/13/3 고정 | 부하 구성 불일치 음성 대조 |

정수 배치의 전체 개수 C(31,2)=465(0도 포함), 조사자가 제안한 일부 후보를 탐색할 경우 미탐색 배치가 남는다. 전체에서 우월성이 없다고 주장하려면 해당 후보의 실행 불가능성 또는 독립 평가에 의한 열등성까지 입증해야 한다. 465개 모두가 실제 물리 자격/혼합투어 조건에서 실행 가능하다는 뜻은 아니다.

p는 원래 외생 작지 및 기준 운송 요청의 offered workload로 사전 산정한다. 정책별 완료량으로 계산하지 않는다.

$$
p=\frac{\sum_{j\in U}\widehat S_j^0}{\sum_{j\in U\cup A}\widehat S_j^0}.
$$

분자/분모의 단위 차량-틱; \widehat S^0는 봉인된 기준 시간 추정. 원래 외생 수요가 동일하더라도 내부 운송 요청 생성은 정책의 결과로 달라질 수 있다. p의 사전 목표와 실제 offered workload 관측값을 함께 보고. 자연 수요에서 목표 p를 찾지 못하면 원본과 별도로 외생 수요 구성만 통제한 스트레스 시나리오를 명명하여 만들고 각 시나리오 내 모든 arm에 동일 추적 자료를 적용한다.

| 사전 목표 U workload 비중 | D 첫 후보 | M 첫 후보 | 증거로 검토할 스트레스 |
|---:|---|---|---|
| .20 | 6/23/0 | 5/21/3 | A-heavy, 상류 기아 |
| .35 | 10/19/0 | 9/17/3 | A의 더 엄격한 지연 목표 |
| .50 | 15/14/0 | 13/13/3 | 대칭 동질 기준 |
| .65 | 19/10/0 | 17/9/3 | 상류 부족이 조립에 전파 |
| .80 | 23/6/0 | 21/5/3 | U-heavy, 조립 보호 |

위 비중·분할·공유 3대는 연구자의 사전 후보이며 실제 5개 공장 비율이 아니다. 공개 실측 p는 not found. 동시에 두 클래스가 폭증하는 날과 서로 엇갈리는 날, 짧은 투어와 긴 투어가 섞인 날, 같은 평균에서 꼬리 지연이 큰 날을 층화한다. 동질/비동질, 이동 손실 유/무, 정보를 현재만/제한적으로 예측하는 경우를 외부 벤치마크에서 먼저 단위 테스트한다. 출처: Chen & Dong 2024 https://doi.org/10.1007/s11134-024-09926-x ; QGym https://github.com/namkoong-lab/QGym ; RinSim PRIMA https://doi.org/10.1007/978-3-319-25524-8_16 ; SVRPBench https://huggingface.co/datasets/MBZUAI/svrp-bench .

### 9.2 원래 장부·법적 제약 보존

[내부/제안] 비용과 OTIF는 원래 정의를 그대로 사용한다.

$$
C_{\mathrm{orig}} =
\sum_{t=0}^{H-1}\sum_p c^{stop}_p I^{short}_p(t)
+\sum_{j:C_j\ \mathrm{closed\ in\ run}}q_j c^{late}_j(C_j-d_j)^+
+C_{\mathrm{truck}}+C_{\mathrm{inventory}}+C_{\mathrm{other}}.
$$

I^{short}_p는 기존 조건(수요가 있고 자재 부족으로 배치 시작이 불가능하며 실제 정지 비용 조건 충족)의 지시변수, c_stop[비용/틱], q_j[수량], c_late[비용/(수량·틱)], C_j,d_j[틱]. close 시점 H 포함 여부, 기타 항목의 집계 범위는 엔진 원문을 그대로 따른다.

$$
O=\mathrm{OTIF}=
\frac{\#\{j:d_j\ \mathrm{in\ run},C_j\le d_j\}}{\#\{j:d_j\ \mathrm{in\ run}\}}.
$$

분모가 0이면 NA를 정의. 외생 수요/생산 작지 집계 원칙 동일. 미완료는 정시 성공이 아니다. 유한 종료에서 아직 open인 연체 작지는 원래 장부의 지각비가 0이라는 잠정 문제를 진단한다.

$$
C_{\mathrm{open}}(H)=\sum_{j:\mathrm{open\ at}\ H}q_jc_j^{late}(H-d_j)^+,\qquad
C_{\mathrm{alt}}=C_{\mathrm{orig}}+C_{\mathrm{open}}.
$$

C_alt는 별도 보조 장부이며 본 판의 기존 비용으로 교체하지 않는다. H까지 누적된 연체량의 하한적 관측이지 H 이후 완료시점의 예측이 아니다. 원래 프로젝트 장부의 근거는 사용자 제공 맥락/내부 브리프, 외부 공개 URL not found.

현재 EU 판에 구현된 540틱 연속 운전, 1080틱 일일 운전, 90틱 휴게, 1320틱 일일 휴식 및 추가 제약은 모든 arm에 유지. 타 클래스 전환이 운전/휴식 카운터를 초기화하지 않음. 관련 법규 원문 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 이 보고서는 브리프에 제시된 네 숫자만으로 전체 법규 준수 인증을 하지 않는다. 비EU 판의 기존 법규 모델도 유지. 모든 제약의 실제 코드 완전성: not found.

### 9.3 교차 유휴 손실 계측과 반증

[제안] V_idle(t)={해당 틱에 실제 합법 배차 가능 차량}, Q_ready(t)={현재 실제 서비스 준비 완료 요청}. 물리 E=1, 정책 P=0인 호환 간선 중 차량이 자기 군에서 지금 실행 가능한 후보가 없는 경우를 추출. 중복 요청을 제한하여 최대 매칭 크기 m_cross(t)를 계산.

$$
X=\frac{\sum_{t=0}^{H-1}m_{\mathrm{cross}}(t)}{29H}.
$$

분모는 총 차량-틱. 전체 합법 유휴 차량-틱 대비 비율은 분모가 \sum_t |V_idle(t)|인 별도 지표. 분모 0은 NA. 단순 유휴 수는 적격 요청과의 실제 손실이 아니며 도크/적재/법적 휴식 제약을 제외하지 않으면 과장된다. 차량이 주행 중이나 휴식 중인데 유휴로 센 경우 실패.

위 fixture에서 잃은 매칭은 exact. 실제 판에서는 매칭이 가능하다는 것과 장부 비용 절약의 인과효과가 같지 않으므로, 정책 제한만 잠시 해제하는 snapshot 반사실 또는 전체 paired arm으로 추정한다. 장거리 투어, 후속 위치, 공장 재고 때문에 즉시 할당이 항상 유리한 것도 아니다.

원래 장부의 전환/운송 비용 절감 B_switch, 제한을 완화하는 반사실과 비교해 얻은 손실 L_cross를 별도 측정. L_cross>B_switch이고 서비스·비용 동시 개선 없음이면 해당 전용화 메커니즘 반증. B_switch와 L_cross에 동일 비용 사건을 두 번 넣지 않고 상호작용은 잔차로 보고. 차량-틱을 고정 화폐 요율로 바로 곱해 전체 비용과 동일시하지 않는다. 외부의 DT-DISPO/CARGO는 이동 분포 검사에, QGym/ContactCenters는 적격 큐를, RinSim/DPDP는 위치가 있는 반사실 구현에 참고한다.

### 9.4 독립 짝비교와 실제 채택/기각

비교 arm k와 baseline b, 독립 seed s에서

$$
D_s^C(k)=\frac{C_{k,s}-C_{b,s}}{C_{b,s}},\qquad
D_s^O(k)=O_{k,s}-O_{b,s}.
$$

기준 비용>0에서 상대비, 아니면 절대차를 보고한다. 비용은 %로, OTIF 차이는 %p로 변환. 동일 외생 주문 trace hash와 동일 초기 상태 hash 확인. 하나의 공유 난수열을 사건 순서에 따라 소비하면 정책이 다른 경로로 갈 때 난수가 달라질 수 있으므로 외생 생성기별 또는 불변 event ID별 난수 키를 사용. 탐색 seed와 독립 검증 seed를 분리.

$$
\bar D\ \pm\ t_{1-\alpha/2,n-1}s_D/\sqrt n.
$$

표본 단위는 독립 seed 짝이지 개별 작지가 아니다. 독립 짝 및 평균에 대한 표준적인 구간 조건에 따라 적용, 분포가 심하게 비대칭이면 짝 bootstrap 등 민감도도 보고. 참고 Averill M. Law (2015, Winter Simulation Conference), Statistical Analysis of Simulation Output Data: The Practical State of the Art, https://informs-sim.org/wsc15papers/188.pdf . 필요한 실제 표본수와 판정 마진: not found. 기존 프로젝트의 판정 계약을 그대로 사용하고, 엄격 동시 개선에 대한 별도 조건은 비용 상대차 상측 신뢰한계<0 및 OTIF 차 하측 신뢰한계>0. 다수 후보 확증 비교 시 사전 지정한 다중 비교 보정을 적용한다.

반증 조건:

1. 기존 법규 위반·blocked work order의 신규 발생, 원래 장부의 누락, 외생 trace 변경 등 불공정 조건이면 결과 무효.
2. 정의한 실행 가능 후보 어느 것도 비용·서비스 동시 개선과 기존 가드레일을 통과하지 못하면 운영 도입 기각. 통계적으로 개선 불가능을 확인한 것과 표본 불충분으로 미확증인 것을 구분.
3. P2가 M1의 효과를 재현하고 교차 유휴를 줄일 수 있다면 하드 분할 필요성 기각.
4. 비용 하락+서비스 악화 또는 서비스 향상+비용 증가이면 joint improvement 실패, 단 Pareto 대안으로는 기록.
5. 교차 풀 유휴의 반사실 비용이 전환 절감보다 크고 서비스 이점도 없으면 메커니즘 반증.
6. 종료 시점 미완료 증가로 원래 지각비가 낮아지는 경우 기존 장부 결과를 숨기지 말고 C_open 및 완료량을 함께 표시하여 판정 대기로 표시.
7. 탐색한 분할만으로 모든 가능한 정책의 부존재를 주장하지 않는다.

실제 TAKT 29대 비교 결과, 수치 신뢰구간, seed pair별 원시 장부: not found. 이번 조사는 외부 자산 조사 및 8절의 독립 정답 계산을 수행했으며 기존 엔진을 재실행하지 않았다.

## 10. 재현 패키지의 채택 및 데이터 권리 관리

### 10.1 자산 상태 대장

| 자산 | 라이선스 확인 | 크기/규모 | 실제 파일 실행 확인 | 채택 상태 |
|---|---|---|---|---|
| Sleptchenko–Turan v4 | MIT | 최대 6×6, 행 수 not found | 미실행 | 우선 |
| QGym | MIT | API 114457 KB | 미실행 | 우선 |
| OR-benchmark-experiments | MIT, 제3자 확인 별도 | API 4735 KB | 미실행 | 추가, 심사 중 |
| ContactCenters | Apache-2.0 | 3유형/2군 공개 예제, 전체 크기 not found | 미실행 | 우선 |
| SEE | 학술 이용 안내, 상업 권리 not found | 약 120만 calls | 미실행 | 사람/관측 분리 |
| Huawei DPDP | not found | 50–4,000 orders, 5–100 vehicles | 대회 파일 접근 미확인 | 조건부 |
| RinSim 코드 | Apache-2.0 | API 24372 KB | 미실행 | 우선 |
| RinSim 별도 아카이브 | not found | 1,350 시나리오, bytes not found | DOI 참조, 미다운로드 | 조건부 |
| Jeong–Chae | CC BY 4.0 | 360 orders/replication | 미실행 | 우선 |
| EURO-NeurIPS | 코드 MIT, 데이터 CC BY-NC 4.0 | 200–1,000 고객 | 미실행 | 비상업 연구 한정 |
| SVRPBench | MIT 표시 | 560 rows | 미실행 | 우선 |
| DT-DISPO | not found | 2.5 MB, 31,352 trips | 접근 제한 | 권리/파일 확인 후 |
| DT-CARGO | not found | 5.7 GB / 별도 9.7 GB | 접근 제한·미실행 | 권리/파일 확인 후 |
| DIMACS IRP | not found | 원 연구 640 small +240 large | 미실행 | 권리/정답 확인 후 |
| CLLIB | 명확한 재배포 권리 not found | 3,564 instances, 2.6 GB | 미실행 | 정정/권리 확인 후 |
| ALNS-RFE | API license=null | API 7391 KB | 미실행 | 보류 |
| 8절 자체 fixture | 신규 자체 계산 | 5×2×4 = 40 arm-wave 평가 | 정답 계산 완료 | 즉시 단위시험 |

각 행의 출처는 4–8절에 전체 URL로 표시했다. API size 값은 저장소 메타데이터를 읽은 것이며 archive 용량으로 변환하지 않는다. 크기가 not found인 것은 계산 불가가 아니라 실제 제공 파일/레코드 수를 이번에 확인하지 못했기 때문이다.

### 10.2 실험 산출물 스키마

[제안] 새 패키지에 최소 다음 manifest를 요구한다. 이번 조사에서는 본 문서 이외의 저장소 파일을 추가하거나 수정하지 않는다.

| 필드 | 요구 값 |
|---|---|
| asset_id, source_url, doi, authors, publication_year, venue | 실제 공개 출처 |
| dataset_version, code_commit, retrieval_date | 변경 불가능한 판본; unknown이면 not found |
| license_data, license_code, license_dependencies | 각각 분리 |
| hash_sha256, bytes, row_count, schema_version | 실제 다운로드 뒤 계산; 추정 금지 |
| model_scope, source_units, transform_rules | 고객/차량/운송/작지의 매핑 |
| instance_id, seed, exogenous_trace_hash, initial_state_hash | 짝비교 단위 |
| arm, n_U, n_A, n_F, legal_config_hash, ledger_config_hash | 29대 및 불변 조건 |
| tick, truck_id, driver_id, tour_id, request_id, work_order_id | 계측 ID; 없으면 NA, 임의 매핑 금지 |
| physical_eligibility, policy_eligibility, ineligible_reason | 법적·물리·정책 제한 분리 |
| release_tick, due_tick, dispatch_tick, arrival_tick, close_tick | 시각 의미 및 물리 시간 기록 |
| occupied_ticks, empty_ticks, dock_wait_ticks, rest_ticks | 중복 시간의 처리 규칙 명시 |
| pool, reservation, cross_idle_match_id, score, gate_reason | 임계값과 용량 검사 |
| cost_orig_by_term, OTIF_denominator, OTIF_numerator, C_open | 장부와 성과 분리 |
| validation_expected, validation_actual, tolerance, status | exact/통계적 검증 구분 |

권장 재현 단계: 원본 자료 보관→스키마 및 hash→라이선스 검사→정답표/작은 fixture→실행환경 고정→외부 원설정 재현→변환 어댑터 단위검증→29대 실제 paired run→독립 판정. 외부 패키지와 테스트 출력의 버전이 맞지 않으면 통과 처리하지 않는다. 공개 수치표를 hardcode하여 시뮬레이션 결과처럼 내보내는 것을 금지한다.

### 10.3 조사 한계 및 명시적으로 정한 사항

- 기존 general survey를 GitHub에서 열람하여 이론·기존 합성 실험을 반복하지 않는 쪽으로 범위를 결정했다. 새 수치 실험은 결정론적 29대 정답 fixture이다.
- 원문·저자 페이지·대회 규정·저장소·데이터 카드 확인을 우선했지만 일부 출판사와 Zenodo/대회 JS 페이지가 접근을 제한했다. PDF 스크린샷 확인에 실패한 자료는 추출 텍스트 또는 기존 열람 기록만 사용했고 페이지 이미지로 확인했다고 주장하지 않는다.
- 외부 데이터 ZIP/CSV와 외부 코드 전체를 내려받아 실행하지 않았다. 실행 코드의 존재와 실제 동일 환경 재현은 다르다. 확인되지 않은 라이선스·크기·결함 및 출판 상태는 not found로 남겼다.
- 알려진 결함으로는 CLLIB 문서의 용량 정정, QGym 인터페이스/문서상 주의점, ContactCenters doclet 빌드 제약, DT-DISPO/CARGO 기간 표기의 불일치, Jeong–Chae 정책 상태 누출 위험을 분리했다. 버그를 직접 재현한 것은 아니며 공개 결함 기록 not found인 자산을 무결함으로 선언하지 않는다.
- 독일 운송 자료는 익명화된 다른 운송사업의 관측으로, 특정 자동차 공장 물류의 실제 U/A 라벨·작지·BOM을 확인하지 못했다.
- 29대 golden fixture의 28 요청, ±4 파동, 비중, 분할, 한 틱 서비스, 무전환비용, toy 지각요율은 검증을 위한 조사자 가정. 실제 운용 설정이 아니다.
- 실제 29대 비용·정시율의 정책 비교는 원래 TAKT 엔진의 재실행 및 봉인 입력이 필요하다. 이번 조사에서 그런 실행을 했다는 주장은 하지 않는다.
- 원래 장부, 법적 규칙, 외생 수요에 대한 변경은 하지 않는다. 대안 장부 C_alt, 별도 수요 스트레스, 외부 경쟁 문제의 목적함수는 각각 명시적으로 분리했다.

## 11. 결론 — 이 시각이 우리 사례에서 바꾸는 것

| 우리 사례 권고 | 직접 지지하는 출처 |
|---|---|
| 공유군을 두 번 세지 않는 exact 29대 fixture를 먼저 통과시키고, 0 전환비용에서 전용화 열등성을 확인 | 본 보고서 §8 자체 정답; Chen & Dong 2024 https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf ; https://data.mendeley.com/datasets/48fctynd77/4 |
| M-model의 스킬 기반 큐/게이트와 강한 공용 배차를 독립 구현으로 비교 | https://github.com/umontreal-simul/contactcenters ; https://simul.iro.umontreal.ca/contactcenters/doc/msk/guidemsk.pdf ; https://github.com/namkoong-lab/QGym ; https://github.com/namkoong-lab/OR-benchmark-experiments |
| 실시간 공개 주문·이동·도크와 미래정보 누출을 독립 운송 fixture로 검증 | https://arxiv.org/abs/2202.01256 ; https://doi.org/10.5281/zenodo.27364 ; https://github.com/rinde/RinSim ; https://data.mendeley.com/datasets/5h526jk8j9/1 |
| 위치·시간 전환비용은 실제 관측과 비교하되 U/A 및 원인 관계를 추정하지 않음 | https://doi.org/10.1016/j.dib.2026.113019 ; https://zenodo.org/records/19052657 ; https://doi.org/10.1016/j.dib.2023.109246 ; https://zenodo.org/records/7599687 |
| 재고 보존·계층 시설 용량 및 정답을 분리 검증 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://doi.org/10.1287/ijoc.2016.0737 ; https://zenodo.org/records/17303876 |
| 공용 P1/P2를 약한 기준으로 만들지 말고 분포 이동·비대칭 목표·음성 결과까지 검사 | https://proceedings.mlr.press/v220/kool23a.html ; https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://doi.org/10.1287/opre.2019.1976 ; https://doi.org/10.1016/j.ijpe.2014.09.025 |
| 인간 노력·이탈 효과를 자동 트럭에 부여하지 않음 | https://doi.org/10.1198/016214504000001808 ; https://doi.org/10.1287/mnsc.2014.2118 ; https://doi.org/10.1287/opre.2020.2004 |
| 실제 정책 채택은 동일 29대·법규·외생 추적·기존 장부의 paired 실험에서 동시 개선 및 교차 유휴 반증 계약을 통과할 때만 | 사용자 제공 00-PROJECT-BRIEF.md(공개 URL not found); https://informs-sim.org/wsc15papers/188.pdf ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 기존 X007 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md |
