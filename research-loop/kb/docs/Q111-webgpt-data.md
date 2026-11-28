---
id: Q111-webgpt-data
question_id: Q111
domain: logistics
source: webgpt-data
title: 공용 차량 물류 시뮬레이션의 교착 · 우선순위 기아 탐지와 예방
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q111 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q111 연구 보고서 — 재사용할 수 있는 증거로 공유 차량·도크의 교착, 활락, 우선순위 기아와 신규 차단을 검증하는 방법

- 조사일: 2026-11-29
- 연구 시각: 공개 데이터, 벤치마크 인스턴스, 오픈소스 구현, 재현 패키지, 검증 대회.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q111/webgpt.md (master에서 GitHub 플러그인으로 읽음; 당시 blob SHA 20facd8ced6209a0097f41ed0cdee43155088f14).
- 범위: 선행 보고서에서 설명한 자원 그래프/환원, Petri net 이론, SPIN, openTCS, SimPy, SUMO, Moving AI MAPF 및 RHCR를 다시 일반론으로 서술하지 않는다. 이들이 제시한 판정 계약을 독립적인 공개 시험 자료로 검증할 방법을 추가한다.
- 확인 수준: 공개 저장소의 설명·파일 목록·라이선스 표기, 저자/출판사 논문 페이지 및 대회 공식 결과를 조사하였다. 실제 ZIP 다운로드 후 전수 검증, 설치 및 시뮬레이션 실행은 하지 않았다. 공개 자료의 수치와 본 연구가 새로 제안한 시험 입력을 분리한다. Deep Research 미사용.

## 0. 핵심 결론 — 단일 벤치마크로는 검증할 수 없다

**가장 가치 있는 추가 발견은 (1) 실제 자동차 조립공장 구내의 트럭-도크 문제를 모델링한 공개 54개 인스턴스, (2) 168시간 크로스도크 수요 입력 60개 및 다중 도크 확장판, (3) MCC의 자원 할당·제조 Petri net과 재현용 결과 기록, (4) PRISM의 확률적 자원 경합 시험, (5) 객체 중심 컨테이너 물류 이벤트 로그와 그 생성 모델이다.** 각각 서로 다른 주장만 검증한다.

| 증거 계층 | 우선 채택할 자료 | 무엇을 독립 검증하는가 | 무엇을 검증하지 못하는가 |
|---|---|---|---|
| A. 논리 정답 | MCC ResAllocation, FMS, Kanban; VerifyPN | 주어진 유한 자원망의 도달 가능성, 순환 대기 및 생존성 속성 | 도크 처리시간 실측, 실제 수요, 비용 |
| B. 확률적 진행 | PRISM 식사하는 철학자 모델 | 일부 진행 vs 특정 주체 진행, 공정성 가정, 제한시간 내 진전 확률 | 실제 차량 고장·배차 확률의 보정 |
| C. 자동차 도크 입력 | Wirth–Emde 공장 구내 문제 | 도크 방문, 구내 이동, 도착·납기 및 가중 지각의 재현 | 여러 공장과 공급업체를 잇는 전체 생산·운송망 교착 |
| D. 흐름과 자원 압력 | Torbali–Alpan 크로스도크, Melián-Bastista 등 CDSP, Ojha–Erera | 비대칭 도착, 도크 용량, 상하차와 공급·출하 연결, 노동 자원·마감 제약 | 장시간 대기의 영구 교착 정답, BMW 등 현장의 발생률 |
| E. 계측·추적 | OCEL Container Logistics | 주문·트럭·지게차·컨테이너의 다대다 사건 연결 및 재예약 | 배정 당시 탈락 후보, 실제 공정별 서비스 기회 정답 |
| F. 동적 경로 경쟁 | Flatland, League of Robot Runners | 공간 자원 경합, 재계획, 온라인 새 작업, 무진행·완료율 테스트 | 도로를 자유롭게 공유하는 대형 트럭의 현장 정책 효과 |

근거: https://mcc.lip6.fr/2025/models.php ; https://mcc.lip6.fr/2025/results.php ; https://www.prismmodelchecker.org/casestudies/phil.php ; https://doi.org/10.5281/zenodo.5196634 ; https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; https://data.mendeley.com/datasets/jvjs9rs3t8/1 ; https://doi.org/10.5281/zenodo.13999430 ; https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://proceedings.mlr.press/v133/laurent21a.html ; https://github.com/MAPF-Competition/Benchmark-Archive .

**확립:** 명시된 모델의 정답과 입력 분포에 대한 벤치마크의 재현성은 평가할 수 있다. 그러나 논리 모델의 합격이 실제 공장망의 정확성을 증명하지는 않는다. 대회 자체도 계산 실패·미확정 결과를 구분한다(https://mcc.lip6.fr/2025/results.php).

**실무적 제안:** 실제 TAKT 상태에서 자동으로 작은 유한 모델을 추출하는 어댑터, 공개 물류 입력을 이식하는 어댑터, 온라인 정책과 독립된 정답기, 객체 중심 이벤트 내보내기를 각각 둔다. 외부 라이브러리를 메인 엔진에 통합하기 전에 오프라인 시험기로 먼저 사용한다.

**not found:** BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 실제 차량 위치·배차 후보·도크 점유·BOM 결품·작지별 차단/기아 라벨을 함께 제공하는 자료. 실제 차단의 보편적 시간 임계값, 기아 추월 횟수 한계, aging 계수, 자동차 다공장 망에서의 분류 정밀도/재현율 및 이번 엔진의 결과도 not found. 본 보고서의 수치는 공개 모델 입력 규모이지 그 임계값의 추정치가 아니다.

## 1. (a) 벤치마크가 답해야 하는 질문과 데이터 계약

### 1.1 관측 가능한 것과 정답 라벨을 구분

질문의 내부 전제는 한 판 약 8.6일, 1틱=30초, 같은 시드의 짝 비교, 공유 차량·도크와 부품 동시 요구, 비용 장부와 정시율이다. 구체적인 코드, 현장 자료와 원래 판정 계약의 허용 오차는 이 조사에서 실행·확인하지 않았으므로 not found. 내부 전제는 사용자 Q111 및 프로젝트 설명에 근거하며 외부 실측으로 취급하지 않는다.

공개 자료를 가져올 때 아래 세 질문을 별도로 통과시킨다.

1. **검출 타당성:** 주어진 자원 상태에서 진전 불가능, 진전 없는 반복, 계속 뒤로 밀림을 정확히 구별하는가?
2. **정책 타당성:** 안전한 행동이 있는 경우 예약·우선순위 보호가 자원 제약을 지키면서 그것을 선택하는가?
3. **경제 및 외적 타당성:** 실제 판과 같은 법적·물리적 모델 및 비용 구조에서 기준판보다 나은가?

A는 논리 모델, B는 확률 모델, C/D는 수요와 도크 압력, E는 추적, F는 공간 경쟁을 주로 시험한다. 여러 계층을 합쳐도 원래 자동차망의 독립 현장 데이터가 없는 한 3의 외적 타당성은 확정되지 않는다.

| 항목 | 의사결정 시 필요한 데이터 | 사후 정답 확인에만 필요한 데이터 |
|---|---|---|
| 작지/운송 의무 | 안정적인 ID, release/due, 수량·다음 단계 | 실제 완료·미완료, 종료 이후 정상 해제 가능성(정책에 미리 제공 금지) |
| 자원 | 차량·도크 용량, 점유/예약, 호환성, 요청 묶음 | 모델의 전체 도달 가능 경로 또는 반례 |
| 진행 | 실제 하역, 입고, 생산 시작/완료, 정상 이동의 잔여 시간 | 동일 작지의 기준판과 후보판 사건 이력 |
| 공정성 | 모든 실행 가능한 후보, 안전 필터 통과 여부, 경쟁 자원 및 선택 사유 | 특정 작지의 추월·재예약·서비스 기록 |
| 관측 불완전 | 현재 알려진 이벤트·조건, 누락 사유 | 별도 UNKNOWN/CENSORED 판정, 정답 coverage |

이 표는 TAKT의 어댑터 제안이다. OCEL의 객체·사건·관계 및 한 사건에 복수 객체가 연결되는 방식이 E의 구현 근거다(https://www.ocel-standard.org/). PRISM의 최소/최대 확률은 어떤 스케줄러 가정을 두었는지 명시해야 하는 근거다(https://www.prismmodelchecker.org/manual/all/).

### 1.2 정답기는 무엇을 판정할 것인가

정해진 모델에서 상태 s, 합법 전이 a, 전이 결과 s', 미완료 의무 집합 U(s)를 정의한다. 공개 시험을 위한 속성은 다음과 같다(본 연구의 정의; 구현 문법은 모델 검사기마다 다르다).

$$
D_{\rm global}(s)=1[U(s)\ne\varnothing \land \mathrm{Enabled}_{\rm legal}(s)=\varnothing].
$$

시간 경과만 가능한 경우 해당 시간 경과가 정상 해제를 유도하는지 상태 모델에 포함해야 한다. 완료 상태는 교착으로 세지 않는다. 국소 교착은 전역 교착보다 강한 판정 로직이 필요하다. 영향을 받은 주문 집합 S가 다른 공장의 진행 여부와 관계없이 합법적 외부 해제나 자원 교환을 거쳐도 진행할 수 없고, 그 이유가 자원 의존성인지 검증한다. 완전한 유한 상태공간일 때만 부재 증명을 한다. 제한 탐색에서는 unknown.

$$
\mathrm{CanAdvance}_i(s)=1[\exists s'\in\mathrm{Reach}_{legal}(s): m_i(s')>m_i(s)].
$$

여기서 m_i는 취소/재예약으로 증가하지 않는 실제 단계 마일스톤(완료 단계 수 또는 귀속된 실제 처리량)이다. CanAdvance=0만으로 교착이라 부르지 않는다. 영구 공급 단절이나 요청 불능일 수도 있기 때문이다. 자원 의존 코어와 별도 보관한다. 대기 상태인데 합법적 하역 종료가 가능하면 slow/wait이고, 새 차단이 아니라는 정답을 부여할 수 있다. MCC의 전역 도달 교착 및 생존성 속성은 이러한 작은 모델을 검사하는 도구의 기준이지 실제 다공장 전체 모델의 판정 정답은 아니다(https://mcc.lip6.fr/2026/registration.php ; https://mcc.lip6.fr/2025/results.php).

활락 시험의 정답 조건은 미완료 의무가 남아 있고 실제 전이가 계속 일어나는 비진전 경로가 존재하는가이다. 유한 결정론 모델에서 동일한 미래 관련 상태로 돌아오고 그 사이 m_i가 그대로라면 주기 반례를 구성할 수 있다. 확률 또는 비결정성이 남아 있으면 단순 반복 관측은 영구 활락의 증명이 아니다. PRISM의 확률 경로 검사와 루프 검출 설명을 참조한다(https://www.prismmodelchecker.org/manual/RunningPRISM/DebuggingModelsWithTheSimulator ; https://www.prismmodelchecker.org/casestudies/phil.php).

우선순위 기아는 단계가 필요하며 현재 가능한데 다른 경쟁 작업에 배정되는 경우를 따로 계수한다. 이것은 실제 결품으로 실행 불가능한 상태와 다르다.

$$
O_i=\sum_{e\in\mathcal E}1[i\in F_e^{safe}],\qquad
B_i=\sum_{e\in\mathcal E}1[i\in F_e^{safe}\land i\notin A_e\land \mathrm{conflict}(i,A_e)].
$$

e는 자원이 실제 배정되는 결정 사건, F_e^{safe}는 물리·법적 제약과 명시적 안전 조건을 통과한 실행 가능 집합, A_e는 선택된 실행 집합이다. conflict는 동일 자원 용량의 실제 경쟁이 있었다는 뜻이다. O와 B는 기회 횟수이며 B/O는 무차원 비율(O=0이면 NA). 별도로 연속 추월 횟수를 저장한다. 후보 생성기에서 사전 누락된 대안까지 감사해야 한다. 공정성 조건을 제거하거나 명시하는 PRISM의 사례(https://www.prismmodelchecker.org/casestudies/phil.php)가 개별 기회 판정의 비교 기반이며, B/O 자체는 외부 표준이 아니라 이 사례의 제안이다.

## 2. (b,d) 논리 정답을 제공하는 벤치마크와 오픈소스

### 2.1 MCC — Model Checking Contest, ResAllocation/FMS/Kanban

**자료의 출처:** Petri Nets 학술행사에서 수행하는 MCC. Kordon 등(2025), Complete Results for the 2025 Edition of the Model Checking Contest, Paris, 2025-06-24. 2025년 모델 페이지와 결과 페이지를 함께 사용한다.
- 모델: https://mcc.lip6.fr/2025/models.php
- 결과와 VM 이미지, CSV, 모델 및 수식 아카이브: https://mcc.lip6.fr/2025/results.php
- 2026 모델 목록: https://mcc.lip6.fr/2026/models.php
- 2026년 알려진 모델 및 신규 모델 안내: https://mcc.lip6.fr/2026/cfm.php

| 세부 모델 | 제안자/공개 시기 | 규모와 검증 의미 | 입수 |
|---|---|---|---|
| ResAllocation | Fernando Tricas Garcia, Joaquin Ezpeleta Mateo; MCC 2013부터 | 행 nR, 열 nC의 자원 예약 격자. 자원 자리를 점유하고 다음 위치와 인접 위치 예약을 요구하는 모델. 아래 스케일 식 참조 | https://mcc.lip6.fr/2026/pdf/ResAllocation-form.pdf 및 모델 목록의 PNML |
| FMS | Lom Messan Hillah, MCC 2011부터, SMART 모델에서 유래 | 장소 22, 전이 20, 간선 50; 토큰 스케일을 바꾸는 유연 생산망 | https://mcc.lip6.fr/2025/models.php ; https://mcc.lip6.fr/2026/pdf/FMS-form.pdf |
| Kanban | Lom Messan Hillah, MCC 2011부터 | 장소 16, 전이 16, 간선 40; 생산 흐름의 제한 토큰 시험 | https://mcc.lip6.fr/2025/models.php |
| SupplyChain | Eric Lubat, 2026 신규 모델 | 공식 목록의 최대 장소 130004, 전이 80003, 간선 360006; 분산 공급망 모델의 스케일 스트레스 | https://mcc.lip6.fr/2026/models.php |

ResAllocation은 공개된 P/T net의 구조만으로도 독립 시험을 만들 수 있다. nR≥1, nC≥2, 각 위치 용량 K≥1로 정의되지만 공식 설명의 해당 인스턴스는 K=1이다. 모델 문서의 식은 다음과 같다.

$$
|P|=2n_R n_C,\quad |T|=n_C(n_R+1),\quad |A|=4n_Rn_C+2n_R(n_C-1).
$$

P,T,A는 각각 장소, 전이, 간선의 개수이다. 예를 들어 (nR,nC)=(2,2)는 8/6/20, (3,5)는 30/20/84, (3,100)은 600/400/1794. 위치 용량 증가가 필요한 다중 도크는 이 고정 K=1 인스턴스 그대로로 검증할 수 없으므로 별도 변형에서 검증한다. 문서: https://mcc.lip6.fr/2026/pdf/ResAllocation-form.pdf .

우리 엔진의 작은 상태를 PNML로 내보낼 때 마킹 M(p)는 장소 p의 토큰 수이며, Pre(p,t), Post(p,t)는 전이 t가 소비/생성하는 토큰 수이다.

$$
\operatorname{enabled}(t,M)\iff \forall p:\ M(p)\ge Pre(p,t),
\qquad M'(p)=M(p)-Pre(p,t)+Post(p,t).
$$

이는 P/T net을 읽는 독립 정답기의 기본 전이 정의다. 자원 토큰은 해제되지만 부품 토큰은 물류와 생산을 통해 소비·생성된다. 차량이 도크에 접근할 수 있다는 관계와 이미 물리적으로 도크를 점유했다는 관계를 동일하게 토큰화하면 안 된다. P/T net 구조 및 PNML 제공 근거: https://mcc.lip6.fr/2025/models.php . 실제 엔진 매핑은 아래 제안이다.

**재현 자료 규모와 절차:** 2025년 공식 결과는 1,855 모델/인스턴스, 13가지 examination을 기술한다. 내려받을 수 있는 결과 아카이브는 압축 5.3 GB/해제 후 24 GB, 144,690건 실행 기록이며 GlobalSummary.csv(해제 34 MB), raw-result-analysis.csv(해제 39 MB)를 별도로 제공한다. VM의 제한은 16 GB 메모리와 1시간이다. 처음에는 전체 아카이브 대신 두 CSV와 필요한 PNML 및 수식만 확보한다. 결과 행에서 인스턴스 ID 및 속성, 기대값, confidence, 도구 이름, 실제 결과를 읽어 매핑한다. 특정 결과 행의 true/false 값을 이 조사에서 추출·확정하지 못했으므로 not found. 출처: https://mcc.lip6.fr/2025/results.php .

대회는 ReachabilityDeadlock, QuasiLiveness, Liveness, CTL/LTL 등 서로 다른 속성을 평가한다. 전체가 멈추지 않는다는 속성이 개별 주문의 공정성을 보증하지 않으므로 FMS의 생산 진행과 각 주문의 진행 속성을 별도로 추가한다. 도달 교착 결과 페이지: https://mcc.lip6.fr/2025/index.php?CONTENT=results%2FReachabilityDeadlock.html&TITLE=Results+for+ReachabilityDeadlock .

**접근·라이선스:** 결과 페이지는 결과 문서의 과학적 재사용에 CC BY-NC-SA 조건을 명시한다. 제출 도구 VM의 실행 가능성도 명시되어 있다. 모델 개별 저작권 및 PNML 전체 아카이브의 상업적 재배포 허가, 각 VM 안의 모든 종속물 라이선스는 not found. 결과 페이지의 CC 조건을 모든 코드에 확대 적용하지 않는다. 내부 연구용 비교를 우선하고 게임 배포 패키지에는 넣지 않는다. 출처: https://mcc.lip6.fr/2025/results.php .

**알려진 결함과 처리:** 대회 기대값은 도구 결과의 신뢰도 가중 합의에 근거한다. 2025년 도달 교착 페이지는 낮은 confidence의 기대값을 점수에서 제외한다. 한 제출 도구 설정 문제로 시간·메모리 비교 일부가 누락되었다. 2024년은 BlocksWorld 색깔 인스턴스의 문제 때문에 결과를 수정했고, 2026년 LastZero colored 모델 문제도 결과 재계산으로 이어졌다. 따라서 모델·수식·결과 버전과 해시를 고정하고 단일 도구의 결과나 불확실 행을 절대 정답으로 채택하지 않는다. ResAllocation/FMS 각 인스턴스에 특정된 버그는 이번 검색에서 not found(무결성 보장이 아님). 근거: https://mcc.lip6.fr/2025/results.php ; https://mcc.lip6.fr/2025/index.php?CONTENT=results%2FReachabilityDeadlock.html&TITLE=Results+for+ReachabilityDeadlock ; https://mcc.lip6.fr/2024/results.php ; https://mcc.lip6.fr/ .

**전이 가능성:** 차량·도크의 순환 대기/예약과 같은 부분을 검증하는 데 적합. 수요 도착, 운전자 휴식, 시간별 배차, BOM, 늦은 작지 장부는 원본 모델에 존재한다는 근거가 없다. 전체 도달 공간이 커질 때 timeout을 false로 치환하지 않는다.

### 2.2 VerifyPN — 독립 도달성 검사 실행기

- 저장소: https://github.com/TAPAAL/verifypn
- 접근: 공개 저장소 clone, README의 빌드 안내, test_models와 테스트 스크립트. 대회판 실행 이미지는 https://mcc.lip6.fr/2025/results.php 에서 취득. GPL-3.0-or-later(README). 상업적 이용 금지라는 뜻은 아니지만 배포 조건 검토 없이 소스에 정적으로 통합하지 않는다.
- 구현 범위: TAPAAL의 untimed Petri net 검증 엔진. XML 형태 모델 및 도달성 질의. 사용 목적은 TAKT 외부 실행기 또는 별도 테스트 러너.
- 크기: 저장소 파일 목록에서 테스트 모델과 코드가 확인된다. 특정 release의 압축 크기/테스트 수/TAKT 실행시간은 not found.
- 알려진 결함: 본 조사에서 특정 버전의 오답 결함 not found. README의 예전 빌드 예시와 현재 GitHub checkout 환경 차이는 실제 설치 시 점검한다. 시간 모델이 아닌 untimed 엔진이라는 제한은 확인된다.
- 검증/비검증: 유한 시간까지 전개한 상태의 구조적 도달성, 불변식, 의도적 교착 반례. 원래 트럭 이동시간이나 휴식 규칙을 자동 추론하지 않으므로 시간/예약 조건을 모델에 명시해야 한다.

권고: MCC의 확신도가 높은 소형 모델과 독자 생성 소형 열거기를 교차 실행한 뒤 TAKT의 snapshot adapter 검사를 추가한다. 모델 자체가 같은 오류를 공유하지 않도록 수동 최소 반례도 준비한다. 소프트웨어 정보 근거: https://github.com/TAPAAL/verifypn ; 대회 이미지 근거: https://mcc.lip6.fr/2025/results.php .

### 2.3 PRISM — 활락·기아와 느린 진전의 확률적 oracle

**원전:** D. Lehmann, M. Rabin (1981), On the Advantage of Free Choice: A Symmetric and Fully Distributed Solution to the Dining Philosophers Problem, POPL'81, pp.133–138, https://www.prismmodelchecker.org/bibitem.php?key=LR81 . PRISM의 도구 논문은 Marta Kwiatkowska, Gethin Norman, David Parker (2011), PRISM 4.0: Verification of Probabilistic Real-time Systems, CAV 2011, LNCS 6806, pp.585–591, https://www.prismmodelchecker.org/bibitem/KNP11/ .

- 공개 케이스: https://www.prismmodelchecker.org/casestudies/phil.php
- 실행기 및 라이선스: https://www.prismmodelchecker.org/download/ (GPL version 2).
- 획득: 사례 페이지의 원 모델, fairness 가정 없는 변형 모델 및 PCTL 파일을 다운로드한다. 3개 철학자 예의 파일명 phil-nofair3.nm, phil-nofair3.pctl 및 원형의 phil3.pctl이 확인된다. 추가로 튜토리얼 https://www.prismmodelchecker.org/tutorial/phil.php 에서 개별 hungry/eating 라벨 실습을 확인한다. 사례 파일들의 별도 라이선스·바이트 총량은 not found; 엔진 라이선스를 사례 데이터에 자동 적용하지 않는다.

모델은 인접 공유 자원 2개를 얻어 처리하는 주체를 다룬다. 두 자원을 동시에 필요한 트럭-도크·도크-야드 묶음의 축소 모델로는 유용하지만 실제 여러 트럭과 여러 도크의 임의 호환성 및 외생 도착은 별도 표현이 필요하다. 원형은 스케줄러 공정성 가정을 사용하고 변형은 일부 자기 루프 전이를 없애 공정성 가정 없이 검증하는 예이다(https://www.prismmodelchecker.org/casestudies/phil.php).

공개 사례의 hungry 라벨은 누군가 배고프다는 뜻, eat는 누군가 먹는다는 뜻이다. 사례의 속성은 hungry이면 결국 누군가가 먹을 확률이 1인지 검사한다. 바로 여기가 TAKT의 핵심 함정이다. 한 단계의 전체 물량이 진전하더라도 특정 상류 주문의 기아가 사라진 것은 아니다. 따라서 다음 두 질의를 분리한다.

$$
p^{sys}_{K}=\inf_{\pi\in\Pi}\Pr^\pi(\exists j:\ \tau_j\le K),\qquad
p^{i}_{K}=\inf_{\pi\in\Pi}\Pr^\pi(\tau_i\le K).
$$

τ_i는 해당 주체가 최초의 의미 있는 완료까지 걸린 전이 스텝 수, K는 사전에 정한 양의 정수 스텝, Π는 허용 스케줄러 집합. 확률은 [0,1]. 원 자료의 K는 전이 수이지 자동으로 30초가 아니다. PRISM의 Pmin/Pmax는 비결정적 전략에 대한 최소/최대 확률을 질의한다(https://www.prismmodelchecker.org/manual/all/).

예시 질의(새 TAKT 어댑터의 라벨, 실제 모델에 정의해야 함):

~~~text
Pmin=? [ F<=K "some_progress" ]
Pmin=? [ F<=K "order_i_progress" ]
Pmax=? [ F "unsafe_resource_state" ]
~~~

고정 배차 정책만 검증하려는 경우 허용 선택을 그 정책으로 제한한다. 모든 가능한 배차의 최악 확률과 특정 구현의 확률을 동일한 것으로 보고하면 안 된다. Rmax=? [ F "order_i_progress" ]처럼 단계당 1의 reward를 이용한 기대 진행시간 질의를 추가할 수 있으나, 목표 미도달 가능성이 있는 경우 무한값/도구 의미를 확인한다. PRISM 사례의 bounded waiting, expected time 예제 참조: https://www.prismmodelchecker.org/casestudies/phil.php .

**공개 수치(모델 규모):** fairness 없는 변형에서 N=8이면 상태 89,144,512, 전이 757,721,264; N=10이면 상태 8,662,001,936, 전이 92,032,909,540이라고 사례의 표에 보고되어 있다. 같은 사례의 생존성 계산에서 사전 계산 시간은 N=3에서 0.03초, N=10에서 1,673초로 증가한다. 원본 계산 환경 및 해당 시간이 현재 하드웨어에서 재현되는지 not found. 이 수치는 상태 폭발을 보여주는 참고자료이며 TAKT의 30초 틱이나 검출 지연으로 환산하지 않는다. 출처: https://www.prismmodelchecker.org/casestudies/phil.php .

**알려진 함정:** PRISM은 기본적으로 나가는 전이가 없는 도달 상태에 자기 루프를 추가하여 모델을 보정한다. 모델링 오류로 생긴 deadlock을 놓치지 않으려면 -nofixdl 옵션과 deadlock 라벨의 출력을 함께 점검한다. 종료 완료 상태의 자기 루프와 의무가 남은 교착의 자기 루프를 구분한다. 또한 simulator의 결정론 반복 자동 종료 때문에 trace가 짧아질 수 있다. 이는 문서화된 동작이며 소프트웨어 결함이라는 뜻은 아니다. 출처: https://www.prismmodelchecker.org/manual/RunningPRISM/LoadingAndBuildingAModel ; https://www.prismmodelchecker.org/manual/RunningPRISM/DebuggingModelsWithTheSimulator . 해당 사례의 알려진 특정 오답은 not found.

**TAKT 적용 제안:** 무진행 재예약을 반복하는 모델과 일정 시간 후 도크가 정상 해제되는 모델의 차이를 검증한다. PRISM과 실제 엔진의 미래 상태 공간이 동일하다는 증거를 작은 모델에서 확보한 뒤 운영 감시기에 적용한다. 실제 RNG 전이확률에 대한 독립 현장 자료는 not found. 무작위 백오프를 적용할 때도 검증된 확률이 아니라 민감도 실험으로 취급한다.

## 3. (c,d) 도크·트럭·작지 시간 분포의 공개 입력

### 3.1 Wirth–Emde: 자동차 공장 구내 트럭 스케줄링 — 최우선

**논문:** M. Wirth, S. Emde (2018), Scheduling trucks on factory premises, Computers & Industrial Engineering 126, pp.175–186, https://doi.org/10.1016/j.cie.2018.09.023 . 출판사: https://www.sciencedirect.com/science/article/abs/pii/S036083521830439X . 논문은 자동차 조립공장에서 여러 도크를 방문해야 하는 JIT 운송 트럭의 스케줄링을 다룬다. 저자 설명상 무작위 인스턴스이며 독일 대형 자동차 공장에서 관찰한 규모에 근접하도록 설계되었다. 실제 차량별 현장 로그는 아니다.

**데이터:** Simon Emde (2021), Instance data for Scheduling Trucks on Factory Premises, Zenodo v1.
- 입수: https://zenodo.org/records/5196634 또는 https://doi.org/10.5281/zenodo.5196634 의 54개 텍스트 파일.
- 라이선스: CC BY 4.0, 보조 공식 메타데이터 https://datasetcatalog.nlm.nih.gov/dataset?q=0002268040 .
- 크기: 54개, small/medium/large 각각 18개, 총 약 721.5 kB(저장소 표기).
- 논문 제시 시간 단위: 1분. TAKT의 30초 틱으로는 정수 1분 = 2틱. 실제 processing-time 필드의 단위와 소수 표현은 파일 확보 후 확인하며 확인 전에는 not found로 둔다.
- 파일 필드:

| 공개 필드 | 의미 | 어댑터 제안 |
|---|---|---|
| NumTrucks, NumDoors, MaxDoors | 차량 작업 수, 도크 수, 차량당 최대 방문 도크 수 | 차량/작업 초기화, 도크 슬롯 생성 |
| FactoryLength, DoorDistance | 공장 구내 크기[m]와 거리행렬(입출구 더미 포함) | 구내 이동 행렬, 외부 도로망은 별개 |
| Processing | 차량-도크 요구 이진 행렬 | 필수 방문 작업 |
| ProcessingTime | 차량-도크 처리시간 행렬 | 하역·도크 점유 시간 |
| ReleaseDate, DueDate | 도착과 납기 | 운송 의무의 release, due |
| Cost | 차량별 목적 가중치 | 동일 목적 비교용 가중치, 우리 부품 수량/비용률로 자동 해석 금지 |
| Distribution | 입력 시간 생성 분포의 종류 | 유형별 결과 분리 |

필드 정의의 출처: https://zenodo.org/records/5196634 .

목적은 가중 지각의 최소화이다. C_j는 차량 j의 마지막 필요 도크 처리 등을 포함한 문제 정의상의 완료 시각, d_j는 납기, w_j는 비용 가중치, T_j는 지각 시간이다.

$$
T_j=\max(0,C_j-d_j),\qquad Z=\sum_j w_jT_j.
$$

원 논문의 목적에 맞춰 모든 차량이 완료되도록 스케줄 평가해야 한다. TAKT의 8.6일 마감에서 닫힌 작지에만 지각을 붙이는 목적과 같지 않다. 단위: C,d,T는 분 또는 그 단위를 변환한 틱. w_j가 비용/분인 경우 변환 시 틱당 w_j/2로 해야 목적 단위가 보존된다. 공개 데이터의 가중치 실화폐 단위는 not found. 목적 근거: https://doi.org/10.1016/j.cie.2018.09.023 .

**검증할 것:** 다중 도크 방문 수요가 누락되지 않는지, release 이전 시작/중복 점유가 없는지, 구내 이동시간이 다른 정상 느린 작업을 교착으로 잘못 탐지하지 않는지, 전체 완료 후의 가중 지각 합이 독립 계산과 일치하는지. 정적 완전정보 작은 모델에서 별도 열거 또는 최적화로 목적의 하한·가능해를 계산한 뒤 비교한다. 미래 도착을 미리 주는 오프라인 최적화는 online 정책의 입력이 아니다.

**검증 불가:** 여러 공장·부품 생산, 도크와 차량이 서로 점유하는 교착 라벨, 재예약 livelock의 정답, 우선순위 기아 기회, 법정 운전시간의 현장분포. 원 논문은 구내 스케줄 연구이지 이 모든 속성의 표준은 아니다.

**알려진 결함:** 데이터 파일 자체의 알려진 오류/정답해 별도 공개 파일·공식 코드 라이선스·실제 각 인스턴스의 차량/도크 수 범위는 이번 열람에서 not found. 출판사 본문 직접 접근은 403이었으며 색인된 출판사 본문과 데이터 메타데이터로 확인했다. 따라서 미확인 Table 3 수치를 추정하지 않는다. 제안 홀드아웃은 large 18개 전부를 봉인하고 small/medium만 어댑터 개발에 쓰는 것. 이것은 연구자가 정한 분할이다.

### 3.2 Torbali–Alpan: 단일·다중 도크 크로스도크의 동적 입력

**논문:** Bilge Torbali, Gülgün Alpan (2023), A multi-agent-based real-time truck scheduling model for cross-docking problems with single inbound and outbound doors, Supply Chain Analytics 3, 100028. https://doi.org/10.1016/j.sca.2023.100028 . 논문은 동적으로 변화하는 입출고 트럭과 재고, 늦은 팔레트, 출고 트럭 적재율 등을 평가한 사례이다. 결과의 정책 우위는 원래 크로스도크의 실험 조건에 한정한다.

두 데이터는 독립 버전으로 고정해야 한다.

| 자료 | 접근·라이선스 | 규모 | 공개 수치 |
|---|---|---|---|
| Single inbound/outbound, Torbali & Alpan (2023), v1 | https://data.mendeley.com/datasets/bgbspn8bxm/1 ; Download All; CC BY 4.0 | 6개 폴더×10개 Excel 인스턴스=60개. 각각 168시간 | L/M/H 유량 39/78/156 pallets/hour, 목적지 3종 |
| Multiple-door, Torbali & Alpan (2023), v1 | https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; Download All; CC BY 4.0 | 5개 도크 구성의 폴더, Excel 인스턴스 묶음. 전체 정확한 인스턴스 수/압축 바이트 not found | 입고/출고 각각 2, 5, 10, 15, 20 도크 |

단일 자료 168시간은 7일이며, 30초 틱 기준 20,160틱이다. 8.6일과 유사한 시간 규모이나 같은 운영망이 아니다. 분 단위 arrival/due는 2를 곱해 틱으로 옮기고 정수 틱이 아닌 경우 동시성 순서와 반올림 원칙을 문서화한다. 단일·다중 자료의 공식 설명 및 필드 출처는 위 두 데이터 URL.

다중 도크의 H 유량과 공개된 M/L 설정:

| 입고/출고 도크 수(각각) | H [팔레트/h] | M | L |
|---:|---:|---:|---:|
| 2 | 280 | 140 | 70 |
| 5 | 680 | 340 | 170 |
| 10 | 1300 | not found | not found |
| 15 | 1900 | not found | not found |
| 20 | 2500 | not found | not found |

출처: https://data.mendeley.com/datasets/9dnrc6s3ck/1 . 실제 원 파일에 추가 유량 조건이 있을 수 있으나 공개 설명에서 확인되지 않은 값을 보간하지 않았다.

각 Excel의 inboundTrucks는 차량 ID와 도착 분, outboundTrucks는 ID·도착·납기·목적지, pallets는 팔레트 ID·입고 트럭 ID·납기·목적지·종류를 제공한다. 다중 도크 파일은 여러 인스턴스를 담을 수 있어 instance ID를 반드시 복합키로 붙인다. 미래 입력은 환경의 이벤트 생성기에만 제공하고 배차 정책에는 t까지 공개한 정보만 노출한다. 출처: 위 Mendeley 두 자료.

**검증할 것:** 한쪽 방향 유량이 높을 때 수용공간/도크 경쟁, 온라인 도착과 정상 큐 대기의 판별, 팔레트별 납기 집계, 공유 도크 공정성 보호의 영향. 예를 들어 입출고 유량을 각각 λ_in, λ_out [팔레트/h]로 하고 동등 처리조건에서 입력 부하비를 R=λ_in/λ_out(무차원)로 기록한다. 단일 자료 MH의 R=78/156=0.5이다. 반대 방향의 높은 부하는 물량 적체 가능성을 시험하되 도크 포화의 정답과 동일시하지 않는다. 작업시간 및 유효 처리용량이 있어야 실제 이용률을 계산할 수 있기 때문이다. 이 비율은 원 논문에서 보고된 별도 교착 기준이 아닌 본 연구의 시험 지표다.

**검증 불가/결함:** 이 자료의 원본은 시뮬레이션 입력으로 설명되므로 발생한 모든 배차·도크 점유·차단 정답을 담은 현장 사건 로그가 아니다. 코드 및 동일 난수 소비 순서, 완전한 논문 결과를 재생하는 실행 프로젝트의 공개 라이선스, 데이터 파일 오류, 교착·기아 라벨 및 결과 파일은 not found. 보고된 pallet delay를 TAKT의 작지 완료 후 지각 비용과 동일하게 계산하지 않는다. 원 모델의 배차 정책과 자료 재생이 완전히 일치하는지부터 시험한다.

### 3.3 Melián-Bastista 등: CDSP 용량과 연결성 스트레스

- Belen Melián-Bastista, Francisco Ángel-Bello, J. Marcos Moreno Vega (2024), New benchmark instances for the Cross-Dock Door Assignment and Scheduling Problem, Mendeley Data v1, https://data.mendeley.com/datasets/xv55vgdh79/1 ; CC BY 4.0.
- Belen Melián-Bastista, J. Marcos Moreno Vega, Francisco Ángel-Bello, Juan Aday Siverio-González (2025), New benchmark instances for the Cross-Dock Door Assignment and Scheduling Problem with Door Capacities, Mendeley Data v1, https://data.mendeley.com/datasets/jvjs9rs3t8/1 ; CC BY 4.0.

입수는 각 데이터 페이지의 Download All. 원래 데이터의 총 파일 수/바이트, 정확한 대응 논문의 최적해 및 코드 라이선스는 not found. 2024/2025 자료에 중복 인스턴스가 있을 가능성을 고려해 파일/행 해시를 확인한 뒤 독립 사례로 사용할지 결정한다.

2025년 설명에 따르면 원·목적지 및 양방향 트럭 각각의 규모는 8,9,10,11,12,15,20,50, 도크 수는 각각 4,5,6,7,10,30의 후보이며 모든 데카르트곱이 존재하는 것은 확인되지 않았다. 흐름밀도 25,35,50,75%, 용량 여유율 5,10,15,20,30%. 연결된 쌍의 팔레트량은 U[1,5]에서 생성되며 입고·출고 각각 최소 한 연결을 갖는다. 도크 거리는 정규화된 이산 거리로 생성된다(실제 미터 수라는 증거 없음). 출처: https://data.mendeley.com/datasets/jvjs9rs3t8/1 .

자료 생성의 개념을 다음처럼 이식한다.

$$
\rho_f=\frac{|\{(i,j): f_{ij}>0\}|}{n_{\rm in}n_{\rm out}},\qquad
\bar C_{\rm in}=(1+\delta)\frac{\sum_{ij}f_{ij}}{m_{\rm in}}.
$$

f_ij는 i→j 팔레트 수, n_in,n_out은 입·출고 트럭/원·목적지 수, m_in은 입고 도크 수, δ는 여유율(0.05 등). C는 할당되는 물량 용량의 개념이며 도크 슬롯 개수나 시간당 처리율이 아니다. 실제 용량 정수화 및 출력측 산식은 원 파일 검토 전 not found. 식은 자료 설명을 표준화한 본 연구 표현이다.

**검증할 것:** 연결밀도가 높아지면 서로 필요한 화물이 많아지는 입력의 변형, 여유 용량이 달라질 때 여러 요청의 동시 만족 가능성, 후보 제거의 과잉 제약. 소형 CDSP의 고정 수요 할당 가능성을 독립 완전 탐색으로 평가한다. **검증 불가:** 도로 주행·작지별 시계열, 공유 자원 교착, 불가능한 스케줄과 정책 활락의 구별. 정적 흐름 입력만으로 대기시간 임계값을 산출하지 않는다.

**알려진 결함:** 공개 설명에서 개별 인스턴스의 오류 보고 not found. 문제의 추상화 자체(생성 흐름과 거리, 용량) 때문에 실제 자동차공장 설비 용량이나 교착 발생률은 검증하지 못한다. 높은 밀도·낮은 여유율을 홀드아웃에 포함시키되 실제 파일 존재를 확인하고 고른다.

### 3.4 Ojha–Erera: 노동자·도크·마감의 결합

**논문:** Ritesh Ojha, Alan Erera, Cross-Dock Trailer Scheduling with Workforce Constraints: A Dynamic Discretization Discovery Approach, Transportation Science 59(1), pp.165–186, 온라인 2024-12-05, 권호 2025. https://doi.org/10.1287/trsc.2023.0406 ; 저자 출판목록 https://www2.isye.gatech.edu/faculty/Alan_Erera/publications/ .

**자료:** Ritesh Ojha (2024), Zenodo v1 https://zenodo.org/records/13999430 ; https://doi.org/10.5281/zenodo.13999430 . 라이선스 CC BY 4.0(공식 메타데이터 재확인: https://datasetcatalog.nlm.nih.gov/dataset?q=0002175275 ). ZIP XDTS_TS_2024_Data_RO.zip, 9.7 MB, 명시 MD5 7e14ee530b86260a270b45e5dcfb7b82. 640 인스턴스, 각 3개 CSV로 총 1,920개.

| CSV 접두사 | 확인된 내용 | 우리 시험 |
|---|---|---|
| LoadingDoor | 출고 도크 ID·마감·위반 벌점 | 도크별 출하 약속을 따로 기록 |
| Trailer_&_Processing | 트레일러 ID·하역 도크·서비스 시간 | 도크 독점 사용과 해제 |
| Trailer_&_Shipment | 트레일러 ID·도착·출고 도크·운반 화물 수 | 다중 후속 목적지 의존 |

논문에서 실용 사례로 설명한 규모는 트레일러 180개, 하역 도크 44개, 상차 도크 57개이다. 이러한 크기의 사례에서 동적 시간 격자 정제 방법의 계산시간과 해 품질을 비교하였다. 출처: https://pubsonline.informs.org/doi/abs/10.1287/trsc.2023.0406?af=R . 세 CSV의 필드만으로 노동 자원 제약의 모든 변수를 복원할 수 있는지는 not found; 논문의 수식/온라인 부록 및 입력을 먼저 대조해야 한다. 공개 자료에 실린 640개가 모두 위 규모라는 의미도 아니다.

**TAKT에서 재사용:** 도크뿐 아니라 공유 하역 작업자, 야드 슬롯 같은 보조 자원이 실제 엔진에 존재할 때 조합 경합 반례를 만든다. 두 종류의 예약을 별개로 허용하면 안전성 보장이 유지되는지 작은 인스턴스로 검사한다. 완전정보 해는 소형 문제의 비교 기준이고 실시간 배차의 oracle은 아니다. **검증 불가:** 작지별 우선순위 기아/교착 정답, 자동차 공장 전체 운영 또는 운전자 법정 휴식. 이 데이터의 처리시간·도착 단위를 파일/논문으로 확인하기 전 30초 틱으로 임의 변환하지 않는다.

**알려진 결함/한계:** 데이터 ZIP에 대한 알려진 오류와 해당 최적화 코드의 오픈소스 라이선스는 not found. Zenodo 직접 열기에서 429가 발생해 공식 검색 색인, NLM 메타데이터, 출판사 초록, 저자 사이트로 대조하였다. ZIP 바이트나 체크섬을 직접 검증한 것은 아니다. 공개 최적화 해를 재현하지 않은 상태에서 성능 주장을 TAKT 결과로 옮기지 않는다.

## 4. (d) 신규 차단과 느린 주문을 가르는 추적 데이터

### 4.1 OCEL Container Logistics: 원시 사건과 생성 모델이 함께 있는 사례

**자료:** Benedikt Knopp, Nina Graves (2023), Container Logistics Object-centric Event Log, RWTH Aachen, Zenodo.
- 설명 및 구조: https://www.ocel-standard.org/event-logs/simulations/logistics/
- 고정 v1: https://zenodo.org/records/8289900 (https://doi.org/10.5281/zenodo.8289900), SQLite 7.5 MB 및 logistics.zip 30.6 kB.
- 고정 v2: https://zenodo.org/records/8428084 (https://doi.org/10.5281/zenodo.8428084), JSON 10.2 MB, SQLite 16.1 MB, XML 12.0 MB, notebook 5.8 kB 및 CPN 자료 ZIP 30.6 kB. v2 페이지에는 더 새로운 버전 존재가 표시된다. 최신으로 묵시적으로 갱신하지 않는다.
- 라이선스: Open으로 접근할 수 있다는 표시는 확인되나 선택한 v2 데이터·CPN·노트북의 구체 권리 조건은 페이지 추출에서 확인되지 않았다(not found). 배포 및 수정 재배포 전 원 DOI의 Rights 확인 필요. 공식 OCEL 표준의 존재만으로 자료 파일을 무제한 재배포할 수 있다고 주장하지 않는다.
- 규모: 공식 설명의 사건 35,761건, 객체 14,013개, 사건 종류 14개, 객체 종류 7개. 버전별 행 수가 같은지 실제 파일 검사는 not found.

이 모델은 수출 고객 주문, 운송 문서, 컨테이너, 트럭, 지게차, 선적 차량, 취급 단위가 얽힌 가상 물류 공정이다. 제한된 운송 용량을 예약하고, 지게차로 컨테이너를 운반하며, 출발을 놓친 컨테이너는 다음 차량으로 재예약하는 흐름을 제공한다. CPN 생성 모델과 CSV→SQLite 노트북이 있어 로그 구조와 생성 전이를 비교할 수 있다. 현장 원시 데이터는 아니다. 출처: https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://zenodo.org/records/8428084 .

**왜 단순 작지별 CSV보다 중요한가:** 한 차량의 하역이 여러 물류 의무에 영향을 주고, 한 조립 작지는 여러 부품·차량과 얽힐 수 있다. 각 이벤트를 여러 객체 ID에 연결하고 관계의 역할을 구분하는 OCEL을 내보내기 형식으로 사용할 수 있다. OCEL 2.0은 시간에 따라 바뀌는 객체 속성, event-to-object와 object-to-object 관계 및 qualifier를 표현한다(https://www.ocel-standard.org/).

아래는 TAKT의 독자 확장 스키마(제안)다. 기존 재고 총량 모델을 물리적 로트 추적이라고 오해하지 않게 한다.

| 종류 | 필수 항목/관계 |
|---|---|
| object: order | 고정 작지 ID, plant_id, release_tick, due_tick, qty, status |
| object: stage obligation | order_id + stage_id + visit_id, 필요 입력, 미완료 |
| object: truck, dock_slot | 호환성, 용량, 점유/예약, 해제 조건 |
| object: stock_bucket | 공장×품목 수량; 물리 로트가 아닌 장부 객체 |
| event: request/assign/release | request ID, held/requested resource IDs, 목적, tick, event_seq |
| event: decision | candidate set hash와 별도 후보 관계, 적합/안전/선택 여부, 탈락 이유 |
| event: progress | 실제 수량/마일스톤 증가, 연결 객체와 수량 귀속 규칙 |
| event: replan/cancel | 기존 예약 ID 및 대체 예약 ID, 이유 |
| event: diagnose | suspected/confirmed/unknown, 증거 상태 hash, 최초 차단 및 마지막 진행 tick |

한 이벤트의 식별키는 (run_id, tick, event_seq)로 고정한다. 작지와 도크 사이의 인과적 의존과 단순 동시 발생을 동일 관계로 저장하지 않는다. 예를 들어 물량 귀속이 수량 배분 규칙에서 나왔으면 allocation qualifier를 붙인다. 내부 시스템의 로트 추적 지원 여부와 대조하여 실제 tracking으로 과장하지 않는다.

**검증:** 공개 로그에서 reschedule container 이후 실제 후속 선적을 찾고 동일 객체의 진전을 복원하는 기능을 먼저 확인한다. 이동/대기/재예약을 구별하고, 하나의 사건을 여러 객체로 연결하더라도 사건 수를 중복 집계하지 않는지 확인한다. 스냅샷과 로그를 역으로 대응할 수 있는지도 평가한다. 원 CPN 전이에 따라 정상 선적 또는 재예약이 의미하는 것을 검토한다. 논리적으로 발생할 수 있는 모든 동작의 정답이 아니라 관찰 경로이다.

**검증 불가/결함:** 공개 스키마만으로 배차 시점의 모든 탈락 후보나 자유 도크, 합법적 대체 경로, 특정 우선순위로 인한 피해를 복원할 수 없다. 사건이 없다는 사실만으로 교착이 입증되지는 않는다. 특정 데이터 오류·정답 교착 라벨·정답 기아 라벨은 not found. 추적 분석기에서 로그의 부재를 차단으로 판정하면 반증 사례가 된다. 원래 자료와 생성 CPN의 정확한 replay 일치는 아직 not found. 배포 버전별 파일 크기 차이는 파일 버전 고정의 이유가 된다.

### 4.2 독립 사건 추적기용 구별식

실제 진행 이벤트를 발생시킨 시각을 p_{i,k}라 하고, 단계 k의 대기 에피소드 시작을 b_{i,k}, 끝을 e_{i,k}라고 한다. 종료 H 이전에 해소되지 않았으면 관측 길이는 H-b이며 실제 전체 대기길이가 아니다.

$$
w_{ik}=\min(e_{ik},H)-b_{ik},\quad
\delta_{ik}=1[e_{ik}\le H].
$$

단위는 틱. e가 미정이면 min의 결과는 H로 두고 δ=0이다. 이 수식은 공개 자료의 원래 KPI가 아닌 새 계측 정의다. 로그에서 시간만 재구성 가능한 경우 구조적 정답 라벨은 unknown으로 둔다.

같은 작지 단계가 기준판에서만 느리거나 후보판에서 새로 막힌 경우를 구분한다. s는 시드, U_s는 사전에 일치시킨 외생 작지×단계 집합, J^{B}_{s},J^{P}_{s}는 같은 판정 규칙의 확정 차단 집합이다.

$$
N_{\rm new,s}=|J^P_s\setminus J^B_s|,\qquad
N_{\rm resolved,s}=|J^B_s\setminus J^P_s|.
$$

두 팔에서 단계 존재 자체가 달라진 경우는 빠진 작지/단계의 매핑 사유와 별도 집계한다. 예컨대 후보 정책이 작업을 아예 생성하지 않았다면 차단 0이라고 해서 통과시키지 않는다. 새 차단율 분모는 사전 고정한 |U_s|; |U_s|=0이면 NA. 신규 물리 차단, 신규 우선순위 보호 위반, 후보에서만 종료 미완료인 작지를 서로 다른 집합으로 출력한다. 원래 판정 계약에 포함할 정확한 범위는 사용자 결정 대상이다.

이 비교의 공개 직접 정답 데이터는 not found. OCEL 자료는 사건 관계를 검증하는 입력으로만 쓴다. 두 정책의 공통 외생 사건과 작지 매핑은 TAKT가 직접 생성해야 한다. 참고: https://www.ocel-standard.org/ ; https://www.ocel-standard.org/event-logs/simulations/logistics/ .

## 5. (d) 경로·동적 배정 대회: 진행률만 최적화하는 함정의 외부 시험

### 5.1 Flatland

**논문:** Florian Laurent et al. (2021), Flatland Competition 2020: MAPF and MARL for Efficient Train Coordination on a Grid World, Proceedings of the NeurIPS 2020 Competition and Demonstration Track, PMLR 133, pp.275–301. https://proceedings.mlr.press/v133/laurent21a.html .

- 코드: https://github.com/flatland-association/flatland-rl (MIT).
- 입수: 가상환경에서 python -m pip install flatland-rl, 또는 저장소 checkout. benchmarks, env_data, episodes, scenarios, tests 등 폴더가 있다. 현재 코드와 2020 논문의 환경 버전이 같다는 근거가 없으므로 논문 재현은 해당 대회의 tag/설정으로 분리한다.
- 규모: 2020년 논문은 다수 에이전트의 철도 재스케줄링을 다룬다. 현재 공개 저장소 전체의 바이트 수나 2020 시험 인스턴스 전수 개수는 not found. 2026 ECML challenge의 평가 문서는 7레벨×5 시나리오=35 시나리오 구조 및 레벨당 평균 완료율 25% 이상 조건을 설명한다. 시나리오당 시간 한도 30분, 제출당 5시간, 4코어/15 GB 메모리. 전체 평가셋을 내려받을 수 있는 정확한 파일·라이선스는 not found.
- 출처: https://flatland-association.github.io/flatland-book/challenges/ecml2026/eval.html ; https://github.com/flatland-association/flatland-rl .

2026 평가의 시나리오 정규화 보상은 공식 식을 아래와 같이 표현할 수 있다.

$$
S_{ls}=1+\frac{\sum_{a=1}^{n_{ls}}\max(r_a^{ls},-H_{ls})}{H_{ls}n_{ls}}.
$$

l,s는 레벨과 시나리오, n은 에이전트 수, H는 최대 에피소드 스텝, r은 누적 패널티/보상(공식 설명상 비양수), S는 [0,1]. 공식 문서는 모든 도착 또는 에피소드 한도에서 종료한다. 이 정규화는 비용과 지각을 함께 평가할 때 분모와 끝 처리를 먼저 고정하는 사례로서 유용하다. 그러나 25% 완료의 대회 문턱은 TAKT의 합격 기준이 아니다. 전체/일부 에이전트의 완료를 최적화해도 특정 작지 보호가 보장되지는 않는다. 별도의 개인별 완료/추월 지표를 함께 출력한다. 수식과 조건 출처: https://flatland-association.github.io/flatland-book/challenges/ecml2026/eval.html .

**이전 가능 범위:** 도크 진입로·야드·좁은 단일 통행 구역을 실제 모델링할 때, 예약 교환·우선순위 경합·재계획에서 멈추는 차량의 테스트. 교통망을 고정 이동시간 링크로만 모델링할 경우 공간 점유 모델을 그대로 이식할 이유는 없다.

**결함/한계:** 공식 README는 WSL 그래픽 문제 가능성을 명시한다. 버전·빌드에 따라 Cython 최적화가 있거나 순수 Python으로 대체될 수 있으므로 성능 비교는 빌드를 기록한다. 특정 버전의 교착 정답 오류는 not found. 철도 격자에서의 독점 위치 제약을 실제 자동차 도로의 차량·도크 공유 정책과 동일시하지 않는다.

### 5.2 League of Robot Runners — 온라인 작업·대회 제출의 재현 패키지

- 대회 조직의 공식 아카이브: https://github.com/MAPF-Competition/Benchmark-Archive .
- 공개 실행용 Start-Kit: https://github.com/MAPF-Competition/Start-Kit ; MIT.
- 공개 예제와 기본 planner, input/output 문서, tests, 평가 환경 및 시각화 문서가 있다. 결과 시각화 도구 링크: https://github.com/MAPF-Competition/PlanViz (별도 라이선스·크기 not found).
- 아카이브는 2023/2024 대회 인스턴스, best-known solutions, 메트릭 및 생성 스크립트의 공개를 표방한다. 전체 인스턴스 수, 파일 바이트, 아카이브 데이터 자체의 재배포 라이선스는 이번 열람에서 not found. Start-Kit MIT를 별도 아카이브에 자동 적용하지 않는다.
- 접근: 저장소 clone 또는 ZIP. 공식 대회 제출은 GitHub 계정 로그인 후 개인 제출 저장소가 만들어지는 방식이지만 로컬 실행 시험과 대회 등록은 구분한다. 근거: https://github.com/MAPF-Competition/Start-Kit/blob/main/README.md .

README가 제공하는 실행 예:

~~~sh
git clone https://github.com/MAPF-Competition/Start-Kit.git
cd Start-Kit
./compile.sh
./build/lifelong --inputFile ./example_problems/random.domain/random_32_32_20_100.json -o test.json
~~~

설치 요구에 CMake, Boost, Python, pybind11이 포함되며 버전은 선택한 tag의 README를 기준으로 한다. 이 명령은 공개 안내의 재현 절차이지 본 조사에서 실행한 것이 아니다. 홀드아웃은 개발할 때 열지 않은 별도 연도의 인스턴스 또는 생성 스크립트에서 고정한 seed/config로 한다. best-known은 최적성 증명과 동일하지 않으므로 검증에 필요한 합법성/충돌 검사와 성능 점수를 분리한다. 출처: https://github.com/MAPF-Competition/Benchmark-Archive ; https://github.com/MAPF-Competition/Start-Kit .

**검증할 것:** 온라인 배정, 제한 계산 예산, 공간적 갈등을 가진 상태에서 완료율·개별 차량 진행을 독립 계산하는 절차. 공개 출력과 독자적인 경로 재생 결과가 불일치하는 경우를 찾는 시험. **검증 불가:** 우리 망의 차량 적재, 팔레트·BOM, 법정 운전시간, 도크 물량과 지각 원가. 공식 점수에서 우선순위 기아 또는 각 단계의 차단을 직접 정답으로 제공한다는 근거는 not found.

**알려진 결함:** 해당 아카이브 또는 Start-Kit의 특정 교착 라벨 오답은 not found. README는 버전 업그레이드 도구와 관리 파일 차이를 명시한다. 따라서 신규 버전의 기본 동작 변경이 정책 효과로 오인되지 않도록 version.txt/commit과 실행 설정을 함께 보존한다.

## 6. (c) 숫자를 옮겨도 되는가 — 공개 수치의 해석표

| 수치 | 원 자료의 조건 | 이전 방식 | 이전 금지 |
|---|---|---|---|
| 54개 공장 구내 인스턴스, 18/18/18 | Wirth–Emde 생성 입력, 1분 시간 단위 | 도크 방문 및 release/due 회귀 테스트 | 실제 공장 교착률/기아율 |
| 60개×168시간, 39/78/156 팔레트/h | Torbali–Alpan 단일 입·출고 도크 | 시간 변환과 비대칭 수요 스트레스 | 트럭당 수량·BOM 결품 시간의 보편값 |
| 각 2–20 도크, H 280–2500 팔레트/h | Torbali–Alpan 다중 도크 | 공개 구성의 범위에서 입력 확장 | 모든 공장의 적정 도크 수 |
| 25–75% 흐름밀도, 5–30% 여유 | CDSP 생성 인스턴스 | 연결성/할당 가능성 변형 | 실측 도크 시간 이용률 |
| 640 사례, 180 트레일러/44·57 도크 예 | Ojha–Erera 노동 제약 포함 스케줄 문제 | 결합 자원 시험/작은 해와 비교 | 노동·도크·트럭의 최적 현장 비율 |
| 1,855 인스턴스, VM 16GB·1h | MCC 2025 논리 검증 대회 | 모델 검사 스케일과 제한 시험 | TAKT 검사 1틱의 계산시간 |
| 8.66×10^9 상태(N=10) | PRISM 특정 확률 모델 | 작은 모델부터 추출하는 이유 | 실제 공장 상태 수 또는 지연 |
| 35,761 이벤트, 14,013 객체 | OCEL 합성 컨테이너 물류 | 관계 추적 및 로그 회귀 테스트 | 실측 교착 라벨/원인 |
| 35 시나리오 및 25% 완료 문턱 | Flatland ECML 2026 | 미완료 포함 평가 구조 참고 | 우리 판정 계약의 통과 임계값 |

근거 URL 순서: https://doi.org/10.5281/zenodo.5196634 ; https://doi.org/10.1016/j.cie.2018.09.023 ; https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://data.mendeley.com/datasets/9dnrc6s3ck/1 ; https://data.mendeley.com/datasets/jvjs9rs3t8/1 ; https://doi.org/10.5281/zenodo.13999430 ; https://doi.org/10.1287/trsc.2023.0406 ; https://mcc.lip6.fr/2025/results.php ; https://www.prismmodelchecker.org/casestudies/phil.php ; https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://flatland-association.github.io/flatland-book/challenges/ecml2026/eval.html .

**필요하지만 not found인 수치:** 실제 5개 지역의 도크별 처리시간 조건부 분포 및 법적 휴식과의 상관, 차단이 해소되는 시간의 생존함수, 우선순위별 실제 기회 분포, 신규 차단에 대한 ground truth, 차단 판정 임계값의 외부 검증 성능. 따라서 공개 규모를 우리 판의 비용 레버나 경보 한계로 직접 설정하지 않는다.

## 7. (e) 우리 시뮬레이터에서 수행할 재현 시험

본 절의 모든 split, seed, 작은 반례의 입력 수치는 연구자 제안이다. 실행 결과는 not found. 기존 Q111 일반 보고서의 자원 그래프와 보호 큐 방법을 새로 설명하기보다, 아래처럼 외부 자료와 연결해 독립 시험한다.

### 7.1 다운로드·변환·봉인 manifest

각 자원마다 독립 manifest를 남긴다. 외부 파일을 허가 없이 저장소에 재배포하지 않는다.

~~~yaml
dataset_id: crossdock-single
source_url: https://data.mendeley.com/datasets/bgbspn8bxm/1
source_version: "1"
declared_license: CC-BY-4.0
downloaded_sha256: TO_COMPUTE
instance_key: [folder, instance_id]
time_unit_original: minute
time_unit_takt: tick_30_seconds
adapter_commit: TO_PIN
oracle_commit: TO_PIN
decision_time_information: arrivals_released_only
split: TO_FREEZE_BEFORE_TUNING
expected_output: independent_log_and_metrics
~~~

TO_COMPUTE/TO_PIN은 아직 실제 값을 얻지 않았다는 의미다. 데이터 원본, 변환 결과, 정상화 후 event input, simulator snapshot, trace output 각각에 해시를 남긴다. 라이선스가 not found이면 내부 접근 연구와 배포 허용을 분리하고 권리 확인 전 배포 목록에서 제외한다. Zenodo의 게시 체크섬은 SHA-256을 대신하는 것이 아니라 다운로드 확인용으로 병기한다.

시간 변환은 다음과 같이 한다. 원자료가 분 단위로 확인된 시간 t_min에 대해 t_tick=2t_min. 정수가 아니면 반올림/동시 이벤트 순서가 교착 결과를 바꿀 수 있으므로 원 정밀도 독립 모델과 틱 모델의 결과를 대조한다. 작업이 30초보다 짧다면 0틱 이벤트와 순서 규칙을 명시하거나 검증 범위 밖으로 표시한다. 사전에 확정된 input schedule의 미래는 테스트 러너의 관측 정답일 뿐 온라인 정책에는 숨긴다.

### 7.2 독립 시험 계층과 구체적인 baseline/held-out

| 시험 ID | 기준과 개발 자료 | 홀드아웃 | 독립 판정 및 실패 조건 |
|---|---|---|---|
| M1 구조 교착 | MCC ResAllocation의 작은 확인 인스턴스, FMS; 기존 detector off 또는 단순 순환 검사를 대조 | ResAllocation의 더 큰 nR/nC와 미사용 Kanban/FMS 마킹; 실제 아카이브 존재 확인 후 봉인 | MCC의 고신뢰 기대값 + 독자 완전 열거 + VerifyPN. 논리 범위에서 1건 확정 오탐/미탐도 실패 |
| M2 활락·기아 | PRISM 3주체 및 고정 우선순위 toy, 기본 진전 규칙 | PRISM N=4~5 중 미사용 사례, 공정성 가정 없는 변형, 새로운 보호 자원 묶음 | 개별 도달 확률/반례와 trace의 진전 비교; 전체 진행만 보고 특정 기아 미검출이면 실패 |
| M3 구내 도크 | Wirth–Emde small/medium 36개에서 FCFS 또는 현재 배차, 정확 목적 재계산 | large 18개 전부 | 1개 이상의 용량·시간 제약 위반, 목적 재계산 불일치, 정상 대기의 확정 교착 오판이면 실패 |
| M4 동적 흐름 | Torbali–Alpan single 6폴더, 폴더별 파일명 정렬 후 1~7번 훈련(실제 이름을 확인한 정렬 기준 고정) | 8~10번 + 다중 도크 구성 중 15/20 도크 미사용 묶음 | ID/수량 보존, 외생 도착 재생, 보호 위반과 종료 미완료 검사. 미래 도착 누출이면 실패 |
| M5 결합 용량 | Melián-Bastista 등 작은 밀도/여유 조합, Ojha 소형 자료 | 존재가 확인된 고밀도·저여유 조합 및 미사용 규모 인스턴스 | 작은 완전 탐색이나 정수계획의 가능해와 비교; 가능한 대안을 근거 없이 금지하거나 초과 배정하면 실패 |
| M6 로그 | OCEL v2 앞쪽의 완료 에피소드, 변환된 JSON/SQLite 상호 점검 | 뒤쪽에 시작하는 별도 객체 경로; 경계를 넘는 객체는 분리/검열 | 동일 이벤트·객체 관계, 재예약 후 실제 진전, 누락 시 unknown. 여러 객체 때문에 이벤트를 중복 계수하면 실패 |
| M7 경로 | Flatland 작은 생성 환경 또는 LoRR 예제 기본 planner | 미사용 구성/seed, LoRR 다른 공개 연도(호환 확인) | 합법 경로 재생, 충돌 없음, 개별 미완료 보고. 경로 평균만으로 기아 없음 선언 금지 |
| M8 실제 TAKT | EU-LEIPZIG 기준판, 기존 배차 on, 계측 only | 미사용 지역판 또는 미사용 부하/시드; 아래 규칙 | 신규 차단·경제·OTIF·법적/물리 계약. 외부 벤치마크 통과만으로 채택 금지 |

출처: M1 https://mcc.lip6.fr/2025/models.php ; https://mcc.lip6.fr/2025/results.php ; https://github.com/TAPAAL/verifypn . M2 https://www.prismmodelchecker.org/casestudies/phil.php . M3 https://doi.org/10.5281/zenodo.5196634 . M4 https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://data.mendeley.com/datasets/9dnrc6s3ck/1 . M5 https://data.mendeley.com/datasets/jvjs9rs3t8/1 ; https://doi.org/10.5281/zenodo.13999430 . M6 https://zenodo.org/records/8428084 . M7 https://github.com/flatland-association/flatland-rl ; https://github.com/MAPF-Competition/Start-Kit ; https://github.com/MAPF-Competition/Benchmark-Archive . M8 사용자 전제와 선행 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q111/webgpt.md . 파일의 존재와 분할은 실행 전에 확인한다.

M1의 구별력이 특히 중요하다. 다음 두 최소 시험은 전체 MCC를 그대로 복제한 것이 아니라 공개 자원 모델을 TAKT로 이식할 때 추가로 검사해야 할 합성 테스트다.

| 최소 반례 | 인위적인 고정 상태 | 기대 |
|---|---|---|
| R-closed | 차량 T와 도크 D 각각 1개, A는 T 점유/D 요청, B는 D 점유/T 요청. 독립 해제 없음 | A/B 코어 교착 |
| R-escape | R-closed에 두 번째 호환 D를 추가. C가 보유하고 3틱 후 정상 종료로 해제 | A가 다른 D를 얻어 정상 종료 가능한 경로 존재. 교착 확정 오탐 금지 |
| R-slow | T가 12틱 뒤 도착 예정, 모든 해제 조건 만족, 그동안 주문의 완료 마일스톤 변화 없음 | 정상 이동/대기. 시간 임계값만으로 신규 차단 판정하면 실패 |
| R-live | 두 작업이 예약 충돌 후 매틱 취소·재시도, 다른 사건 없음, 완료량 0 | 비진전 반복 증거. 재시도를 진행으로 세면 실패 |
| R-priority | 낮은 우선순위 L도 매 배정에서 실행 가능, 12회의 실제 자원 경합에서 고우선순위 H만 선택 | 12회 추월을 검출, 단 유한 trace로 무한 기아를 확정하지 않음 |
| R-unavailable | R-priority에서 L에 유일하게 호환되는 차량은 12틱까지 합법적 휴식 | 그 동안 L의 실제 배정 기회 0, 기아 계수 0, 물리 대기 사유 |
| R-transfer | 기준판 X만 차단, 후보판 Y만 차단; 공통 외생 작지 X,Y | 총 차단수는 동일하지만 신규 차단=1, 해소=1 |
| R-horizon | H=20, 납기 12, 미완료 작지의 독립 서비스 해제는 22틱 | 종료 미완료/우측 검열, 영구 교착 정답 아님 |

이 반례의 수치는 인공적이며 외부 평균·표준값이 아니다. R-closed/R-escape 근거의 모델 구조: https://mcc.lip6.fr/2026/pdf/ResAllocation-form.pdf ; R-live/R-priority의 검증 방식: https://www.prismmodelchecker.org/casestudies/phil.php ; R-transfer/R-horizon은 사용자 요구를 형식화한 자체 사례로 외부의 동일 정답 데이터는 not found.

### 7.3 최소 독립 정답기 의사코드

운영 detector를 자기 자신으로 채점하지 않는다. 작은 모델에서만 아래의 명시적 상태 열거를 사용한다. 외부 MCC 결과의 고신뢰 정답이나 독립 검사기의 결과와 맞춰본 후 내부 스냅샷을 판정한다.

~~~text
input: frozen_initial_state, independent_legal_transition_rules
queue = [initial]
seen = {canonical(initial)}
edges = []
while queue is not empty:
    s = pop(queue)
    for a in enumerate_all_legal_actions_and_time_events(s):
        u = independent_apply(s, a)
        edges.append((s, a, u))
        if canonical(u) not in seen:
            if state_limit_exceeded:
                return UNKNOWN_LIMIT
            seen.add(canonical(u))
            queue.append(u)

for each unfinished obligation i:
    reverse_reachable = states_that_can_reach_real_progress(i, edges)
    label_no_progress_possible = initial not in reverse_reachable
    label_deadlock = label_no_progress_possible AND closed_resource_dependency(i)
    # For livelock, preserve transitions and progress marks:
    # search a reachable non-progress cycle/component;
    # test whether it is an unavoidable closed class or only a possible cycle.
return labels, witness_paths, model_hash
~~~

canonical에서 tick을 단순히 삭제하면 예정된 도착/휴식 종료를 잃을 수 있다. 시간·남은 서비스·예약 만료·외생 이벤트 인덱스·재시도 상태 등 미래에 영향을 주는 변수를 보존한다. 유한 horizon 때문에 완료할 수 없는 것과 구조적으로 영원히 완료할 수 없는 것을 구별하기 위해 정상 미래 해제의 모델을 명시한다. 단순 반복은 가능 활락과 확정 활락을 구분한다. 확률 모델은 PRISM으로 이관한다. 독립 정답기가 표현하지 못한 실제 엔진 전이에서 나온 상태는 unknown으로 유지한다. 근거: https://github.com/TAPAAL/verifypn ; https://mcc.lip6.fr/2025/results.php ; https://www.prismmodelchecker.org/manual/all/ .

### 7.4 탐지 성능 및 실행 가능성

공개 정답과 일치 여부를 episode 또는 order-stage 단위로 기록한다. 동일 에피소드의 매틱 경보를 별개 정답으로 세지 않는다.

$$
Precision=\frac{TP}{TP+FP},\quad Recall=\frac{TP}{TP+FN},\quad
FPR=\frac{FP}{FP+TN},\quad Coverage=\frac{n_{\rm judged}}{n_{\rm all}}.
$$

분모가 0인 경우 NA, 미확정/timeout/censored는 별도 분류한다. 확정 교착 사례만 계산하고 나머지를 제외하면 coverage도 반드시 병기한다. 검출 지연은 alarm tick - onset tick, 처리시간 단위는 wall-clock ms/결정 사건으로 분리한다. 작은 논리 반례의 정답 불일치는 허용하지 않는다는 제안이며 표준 허용값이라는 뜻이 아니다.

추가 용량 검사는 자원 r의 capacity K_r, 시간 t의 실제 점유 x_r(t)에 대해

$$
0\le x_r(t)\le K_r,\qquad
u_r=\frac{\sum_{t=0}^{H-1}x_r(t)}{HK_r}.
$$

K_r>0일 때 u_r은 [0,1]의 시간평균 이용률이다. 차량 수량/팔레트 수량 등 서로 다른 자원 단위를 섞지 않는다. u가 높거나 1에 가깝다고 해서 교착 판정은 하지 않는다. 가용시간이 달라지는 도크는 분모를 \sum_t K_r(t)로 고정 정의하고, 가동률의 의미를 명시한다. 위 식은 본 보고서의 회귀 검사 정의이며 공개 자료에서 현장 임계값으로 제공된 것은 아니다. 도크 용량 입력 근거: https://data.mendeley.com/datasets/jvjs9rs3t8/1 .

### 7.5 TAKT에서 짝 비교와 종료 장부를 실제로 연결

기존 배차(B0), 계측만(B1), 계측+안전 예약(B2), B2+기아 보호(B3)를 같은 외생 주문과 시드에서 비교한다. 이 팔 구성은 제안이다. B0/B1의 결정, 사건, 재고, 비용 hash는 계측 전용 출력 제외 동일해야 한다. 다르면 감시기부터 고친다. B2/B3에 대해 일부러 부하를 올리는 스트레스 판과 정상 경제 평가를 섞지 않는다.

개발 시드 예시 0~14, 같은 지역의 새로운 홀드아웃 예시 200~214; 교차 지역 후보는 Mikawa 및 Spartanburg 중 실제 미사용 설정. 이미 개발에 사용된 지역/시드라면 미사용 부하 구성으로 바꾼다. 번호와 15쌍은 실험 입력 제안이며 통계적 충분성을 보장하지 않는다. 공통 난수는 (seed, 외생 사건 종류, entity ID, occurrence index)의 방식으로 대응시키거나 외생 입력을 미리 생성한다. 정책이 다른 양의 난수를 소비해도 외생 작지와 사건이 변하지 않아야 한다. 실제 TAKT 코드의 지원 여부는 not found. 선행 설계 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q111/webgpt.md .

M3/M4의 납기 입력을 적용할 때 원래 목적을 독립 검증하고, 우리 장부의 경계 효과를 명시한다. H는 종료 틱, C_i는 완료 틱(미완료 null), q_i는 수량, c_i는 수량 단위당 틱 지각 비용률, d_i는 납기, I는 외생 비교 작지 집합.

$$
L_{\rm closed}(H)=\sum_{i:C_i\le H}q_ic_i\max(0,C_i-d_i),
$$

$$
L_{\rm accrued}(H)=\sum_{i\in I}q_ic_i\max(0,\min(C_i,H)-d_i).
$$

두 번째 식의 C_i가 null인 경우 H로 대체하고, 실제로 release되었으며 평가 대상인 의무만 포함한다. 미래 납기에는 지각이 발생하지 않는다. L_accrued는 최종 지각 비용의 하한 성격인 누적 관측 지표이며 원 장부를 몰래 수정하지 않는다. 같은 외생 집합의 마감 평가:

$$
OTIF(H)=\frac{|\{i: d_i\le H,\ d_i\ge t_0,\ C_i\le d_i\}|}{|\{i:d_i\le H,\ d_i\ge t_0\}|}.
$$

t_0는 판 시작 시각. 요구 수량 전체를 완료했다는 엔진 의미가 일치해야 한다. 기한 내 완료율 정의는 사용자 제공 계약이며 외부 OTIF 표준을 동일하게 구현했다는 뜻은 아니다.

짝 s별 d_s=Y_{B3,s}-Y_{B0,s}를 계산한다. 평균만 보면 다른 공장으로 피해가 이동할 수 있으므로 공통 작지의 집합차와 공장별 추월을 함께 보고한다. 공장 구내 벤치마크의 가중 지각 기준은 https://doi.org/10.1016/j.cie.2018.09.023 ; 실제 마감 미완료 비교의 식은 사용자 장부에서 유도한 보조 진단식이다. 비용·정시율의 실제 합격 여유는 not found(사용자 판정 계약을 별도로 확인).

### 7.6 반증과 채택 게이트

| 게이트 | 반증하는 결과 | 조치 |
|---|---|---|
| G0 계측 | B0/B1의 실제 결정이나 장부가 다름; 같은 공개 이벤트가 중복 수량 집계 | 계측부터 수정, 정책 비교 중지 |
| G1 교착 | R-closed를 정상 대기로, R-escape/R-slow를 확정 교착으로 판정; 독립 모델 검사 불일치 | detector의 적용 범위에서 실패 |
| G2 활락·기아 | 다른 작지의 진행으로 피해 작지 경보가 사라짐; R-unavailable의 물리적 대기를 우선순위 기아로 세거나 R-priority를 놓침 | progress/가능 기회 모델 수정 |
| G3 예방 | 자원·재고 보존 위반, 합법적 독립 해제가 차단, 보호 예약이 새 영구 대기를 만듦 | 해당 안전/공정성 필터 기각 |
| G4 대외 재현 | 입력 버전 또는 단위가 불명, 미래 도착 누출, 공통 난수 매핑 불일치, 테스트 홀드아웃 재튜닝 | 시험 무효 |
| G5 내부 정책 | 신규 차단 금지 위반, 지각 보조 장부/미완료 악화가 기존 장부에서 가려짐, 법적 위반 또는 원래 경제 계약 실패 | 채택 보류 또는 기각 |
| G6 일반화 | 외부 벤치마크에서는 통과했으나 미사용 지역/부하에서 반복적인 보호 위반 | 범위를 축소하고 외적 타당성 주장 철회 |

게이트는 본 연구의 실험 제안이다. MCC의 오답/미확정 구분, PRISM의 스케줄러 가정과 OCEL의 관계형 사건, 도크 데이터의 공개 입력을 근거로 독립성을 확보한다. 관련 URL: https://mcc.lip6.fr/2025/results.php ; https://www.prismmodelchecker.org/casestudies/phil.php ; https://www.ocel-standard.org/ ; https://data.mendeley.com/datasets/9dnrc6s3ck/1 .

## 8. 증거 도입의 순서, 라이선스와 남은 결함

| 순위 | 도입 패키지 | 접근 조건 | 도입 판단 |
|---|---|---|---|
| P0 | Wirth–Emde 54개 | CC BY 4.0; Zenodo | 자동차 구내 도크 입력으로 즉시 어댑터 설계 |
| P0 | Torbali–Alpan 2세트 | CC BY 4.0; Mendeley Data | 7일 동적 재생 및 다중 도크 |
| P0 | MCC 모델/결과 및 VerifyPN | 결과 문서 CC BY-NC-SA; 개별 모델 권리 not found; 실행기 GPL-3.0-or-later | 독립 개발 시험 환경에 격리 |
| P0 | PRISM 사례 | 실행기 GPLv2; 개별 사례 데이터 권리 not found | 소형 확률적 교착/개별 기아 검증 |
| P1 | OCEL Logistics | 공개 다운로드, 선택 버전 라이선스 not found | 계측 포맷 검증에 우선, 배포 보류 |
| P1 | CDSP 2024/2025와 Ojha 2024 | CC BY 4.0 | 조합 용량, 연결밀도, 노동 제약 |
| P2 | Flatland, LoRR | 코드 MIT; LoRR archive의 데이터 라이선스 not found | 실제 공간 경합을 모델링할 때만 |

위 권리·규모의 출처는 각 자료 절에 명시했으며, CC BY의 재사용 조건은 https://creativecommons.org/licenses/by/4.0/ ; CC BY-NC-SA의 조건은 https://creativecommons.org/licenses/by-nc-sa/4.0/ (MCC 페이지는 결과 문서의 CC BY-NC-SA 버전 번호를 따로 명시하지 않으므로 4.0이 적용된다고 단정하지 않음). GPL 및 MIT 적용 범위는 각 원본 저장소/배포 페이지의 라이선스를 기준으로 한다. 정책 선택의 최종 배포 판단은 라이선스 검토 대상이다.

이번 조사에서 문서·저자 메타데이터의 확인은 했지만 실제 파일을 내려받아 해시 검증하거나 실행하지 않았다. Zenodo 일부 직접 접근 캐시 오류/429, ScienceDirect 직접 접근 403, MCC 개별 결과 표 열기 캐시 오류, MCC ResAllocation PDF 페이지 화면 확인 시 캐시 오류가 있었다. 따라서 해당 자료는 열람 가능한 원문 텍스트/공식 색인과 메타데이터로 확인한 범위까지만 썼다. 개별 기대값, 다운로드한 파일의 실제 행·바이트, 최신 버전 버그 전수 감사, 설치 호환성, 우리 시뮬레이터의 성능은 not found. 알려진 결함이 검색되지 않았다는 것은 결함이 없다는 뜻이 아니다.

실제 자동차 공장의 독립 로그가 확보될 때는 공개 시험으로 통과한 정책도 현장 입력에서 다시 검증해야 한다. 특히 원래 다공장 모형이 실제로 표현하지 않는 야드/노동자/도로 독점 자원까지 도입하는 결정은 사용자 확정사항이 아니다. 외부의 좋은 성과 수치만을 이유로 도크 모델이나 배차 점수를 교체하지 않는다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 지지 출처

| 변경 권고 | 직접 지지하는 재사용 자료 및 URL |
|---|---|
| 실험의 논리 정답과 물류 입력을 서로 분리하고, 검증된 작은 교착 반례를 CI에 추가 | MCC FMS/ResAllocation https://mcc.lip6.fr/2025/models.php ; https://mcc.lip6.fr/2026/pdf/ResAllocation-form.pdf ; https://github.com/TAPAAL/verifypn |
| 일부 작지 진전과 개별 작지 진전을 별도 속성으로 검사; 영구 활락/확률적 장기 대기를 구분 | PRISM https://www.prismmodelchecker.org/casestudies/phil.php ; https://www.prismmodelchecker.org/manual/RunningPRISM/LoadingAndBuildingAModel |
| 구내 트럭의 정상 대기·느린 진전과 가중 지각을 먼저 외부 54개 인스턴스로 재현 | Wirth & Emde (2018) https://doi.org/10.1016/j.cie.2018.09.023 ; 데이터 https://doi.org/10.5281/zenodo.5196634 |
| 7일 동적 수요, 입출고 비대칭과 다중 도크 부하를 홀드아웃 입력으로 사용 | Torbali & Alpan (2023) https://data.mendeley.com/datasets/bgbspn8bxm/1 ; https://data.mendeley.com/datasets/9dnrc6s3ck/1 |
| 연결밀도/용량 여유·결합 자원 스트레스를 실제 필드가 있는 범위에서 추가 | Melián-Bastista et al. (2025) https://data.mendeley.com/datasets/jvjs9rs3t8/1 ; Ojha & Erera (2025) https://doi.org/10.1287/trsc.2023.0406 ; https://doi.org/10.5281/zenodo.13999430 |
| 작지·트럭·도크의 다대다 이벤트와 탈락 후보를 계측; 부재는 unknown | Knopp & Graves (2023) https://zenodo.org/records/8428084 ; https://www.ocel-standard.org/ |
| 경로 경쟁의 재현기와 경기 성능을 검증하되 전체 완료율을 개별 기아 보장으로 사용 금지 | Flatland https://proceedings.mlr.press/v133/laurent21a.html ; https://flatland-association.github.io/flatland-book/challenges/ecml2026/eval.html ; LoRR https://github.com/MAPF-Competition/Benchmark-Archive ; https://github.com/MAPF-Competition/Start-Kit |
| 모든 외부 시험의 버전·입력·기대값 confidence를 봉인하고 미확정/실패를 따로 보고 | MCC https://mcc.lip6.fr/2025/results.php ; https://mcc.lip6.fr/2024/results.php ; https://mcc.lip6.fr/ |
| 신규 차단 작지의 집합차·종료 미완료·누적 지각 보조 지표를 동일 시드에서 검증; 임계값의 현장 보정은 별도 | 사용자 판정 계약 및 선행 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q111/webgpt.md ; 외부 동일 라벨·현장 보정값 not found |
