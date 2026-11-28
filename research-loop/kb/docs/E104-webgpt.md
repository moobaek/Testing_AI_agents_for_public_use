---
id: E104-webgpt
question_id: E104
domain: simulation-evaluation
source: webgpt
title: 완화된 용량 제약의 역효과를 검증하는 메타모픽 시험
origin: platform_all/factory_automation_mvp_web/claude/handoff-v813-real-board-fable-20261108.md — 야드 증가 뒤 정지 증가 원인을 검증할 필요
---
# E104 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E104 연구보고서 — 확률적 생산·물류 시뮬레이션의 메타모픽 테스트 설계

조사일: 2026-11-28. 연구 대상: 생산·물류의 이산사건 시뮬레이터, 고정 배차 휴리스틱, 자원 용량 변경, 확률적 반복실험 및 결함 검출. 연구 방식: 일반 채팅의 웹 검색으로 원 논문, 출판사 공개 초록, 연구기관 공개 원문, 벤치마크 원 제공처 및 공식 기술 문서를 확인했다. Deep Research는 사용하지 않았다.

## 0. 요약 및 연구 판정

**채택 권고: 용량 증가에 대한 하나의 단조성 테스트를 세 층으로 분리한다.**

1. **필수 검증층(HARD)**: 같은 외생 사건, 같은 목적함수, 같은 제약에서 추가 자원을 사용하지 않는 기존 계획의 재현 가능성, 자원·재고·시간 보존, 합법성 및 의사결정의 비예견성을 확인한다.
2. **최적화 검증층(OPT)**: 소규모 정확 최적해 또는 엄밀한 상·하한에 대해 실행 가능 집합의 포함관계가 목적값의 단조성을 보장하는지 검증한다.
3. **통계적 정책평가층(SOFT)**: 실제 배차 규칙을 그대로 실행한 성능의 평균 차이, 악화 빈도, 분산 및 불확실성을 별도로 추정한다. 이 층의 악화는 정책 개선 과제일 수 있으나 그 자체가 시뮬레이터 결함이라는 증거는 아니다.

위 구분은 메타모픽 관계의 정답·검증·타당성 평가를 나누는 Raunak & Olsen(2021)의 접근, 자원 증가 시 리스트 스케줄링 역설을 증명한 Graham(1966), 확률적 시뮬레이션 반복실험에 관한 Law(2015)를 생산물류에 적용한 연구 제안이다.

근거:
- https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931851
- https://doi.org/10.1002/j.1538-7305.1966.tb01709.x
- https://www.informs-sim.org/wsc15papers/188.pdf

**핵심 경고:** 용량 확대가 최적화 문제의 선택지를 늘린다는 사실과, 특정 배차 정책이 더 나은 선택을 한다는 주장은 전혀 다르다. 또한 차량 증차에 따른 의무 인건비·감가상각까지 비교 목적함수에 포함시키면 최적 총비용의 단조성조차 자동으로 성립하지 않는다. 이는 아래 3절의 수학적 도출 및 반례에 따른 결론이다.

본 보고서는 다음 표지를 구분한다.

| 표지 | 의미 |
|---|---|
| 확립 | 수학적 명제 또는 적용 조건이 명시된 문헌 결과 |
| 문헌 사례 | 특정 모형 및 실험의 관측 결과; 다른 모집단에 그대로 옮길 수 없음 |
| 관행 | 연구·실무에서 사용되는 평가 절차; 절대적인 요구사항은 아님 |
| 제안 | 이번 조사에서 설계한 TAKT 적용 규칙 또는 합성 실험 |
| 논쟁·미확립 | 경험적 방향성, 외삽 또는 원인이 확정되지 않은 주장 |
| not found | 조사에서 요청된 공개 자료·측정값·조건을 확인하지 못함 |

## 1. 조사 범위, 출처의 성격과 가정

### 1.1 조사 질문

(a) 의사결정 및 평가량의 운영적 정의, 관측 단위 및 그 시점에 사용할 수 있는 정보, (b) 실행 가능 집합 단조성과 휴리스틱의 실현 성능을 구분하는 공식 및 방법, (c) 수치·조건·전이 한계, (d) 정확 최적해와 고정 규칙으로 검증 가능한 공개 자료 및 접근 조건, (e) 용량 증가에서 오경보 및 검정력을 비교하는 재현 가능한 실험과 반증 조건.

검색 범위: simulation validation, metamorphic testing, statistical metamorphic testing, multiprocessing anomaly, nonanticipativity, common random numbers, comparisons with a standard, CVRPLIB, job-shop benchmark, stratified oversampling, multiple testing, test power. 핵심 자료를 직접 열었고, NIST 2021 MET 논문의 그림 2도 확인했다. 일부 PDF의 페이지 이미지 가져오기와 출판사 DOI 원문 접근은 실패하여 공개 본문 텍스트, 출판사 초록 또는 서지로만 확인한 부분을 표시했다. 전수 체계적 문헌고찰은 아니다.

### 1.2 적용 가정

프로젝트 제공 설명을 연구의 사전조건으로 삼는다. 공장·허브·차량의 유한기간 이산사건 모형에서 부품 재고와 작업지시가 연결되며, 확률 시드를 맞춘 기준판과 변경판을 비교한다. 내부 프로젝트 설명은 공개 논문이나 외부 검증 데이터가 아니므로 공개 URL은 not found이며, 내부 측정치를 외부 사실로 주장하지 않는다.

- 본 연구의 용량 m은 우선 동종 차량 또는 병렬 처리 자원의 최대 사용 가능 개수(대/개)로 정의한다. 적재량 Q, 도크 수, 재고 상한은 별도 개입 변수다.
- 자원 추가는 선택 사항이다. 기존 차량의 가용시간, 도로, 운전 규칙, 주문과 초기 상태는 불변이라는 가정을 둔다. 실제 구현에서 성립하지 않으면 해당 MR은 적용 불가다.
- 목적함수의 낮은 값이 좋다고 통일한다. OTIF처럼 높은 값이 좋으면 부호를 반전하거나 별도 제약으로 관리한다.
- 합성 실험에서 시간은 정수 틱, 작업은 비선점이며 자원은 동종이다. 실제 공장·차량 데이터와 동일하다고 가정하지 않는다.
- 아래 유의수준, 표본 수, 결함 발생률, 허용치와 기준판/홀드아웃 구성은 이번 연구의 명시적 설계 선택이다. 실제 배포 가중치 및 정책 효과에 대한 자료는 not found.

## 2. (a) 운영적 정의: 결정, 시간, 관측 단위, 모집단

### 2.1 배차 시점의 정보 계약

확립: 확률적 다단계 최적화에서는 현재까지 관측한 정보에만 의사결정이 의존해야 한다. Shapiro, Dentcheva & Ruszczyński, 2009, *Lectures on Stochastic Programming: Modeling and Theory*, MOS-SIAM Series on Optimization, 3장(온라인 공개 2012), pp.63–85의 공개 발췌문은 비예견성(nonanticipativity)을 명시한다. https://epubs.siam.org/doi/10.1137/1.9780898718751.ch3

제안 정의:

$$
X_t=(I_t,W_t,V_t,R_t,D_t,E_t),\quad
a_t=\pi_\theta(\mathcal H_t),\quad a_t\in A(X_t,m).
$$

$$
\mathcal H_t=\sigma(X_0,\ldots,X_t,\text{시점 }t\text{까지 공개된 외생 정보},\text{허용된 예측}).
$$

$$
X_{t+1}=f(X_t,a_t,\xi_{t+1}).
$$

| 기호 | 뜻 및 단위 |
|---|---|
| t, T | 결정 틱과 실행 종료 틱, 시뮬레이션 시간 |
| I_t | 공장·품목별 현재 재고, 개/팔레트 등 품목 단위 |
| W_t | 공개된 작업지시 목록: ID, 출시·납기 틱, 수량 |
| V_t | 차량 위치, 적재량, 잔여 주행 가능 시간, 상태 |
| R_t | 경로·도크·예약 등 현재 가용 정보 |
| D_t | 지금까지 알려진 수요 및 유효한 예측 정보 |
| E_t | 현재 관측된 고장·환경 상태 |
| a_t | 출발, 대기, 운송 경로, 적재 품목·수량 등의 결정 |
| A(X_t,m) | 현 상태에서 허용되는 행동 집합 |
| ξ | 외생 수요·고장·이동시간 등의 난수 입력 |
| π_θ | 정책 코드 및 고정 파라미터 θ |
| m | 최대 사용 가능 차량/서버 수 |
| H_t | 결정 직전의 정보집합; 미래 실제값은 제외 |

제안 테스트 MR-INFO: 두 실행의 관측 이력이 시점 t까지 동일하고, 고정 정책 난수도 같으며, 미래 사건만 달라졌다면 동일한 정책은 t에서 동일 행동을 내야 한다. 난수 정책은 난수 키까지 맞추거나 행동의 조건부 분포를 비교한다. 미래의 실제 지연·숨은 고장 시각·미래 최적 경로가 정책 입력에 들어가면 실패다. 단, 미리 공개된 주문계획/예보를 사용하는 것은 금지하지 않는다. 위 비예견성 문헌에 근거한 명세 검사다.

### 2.2 평가량 및 단위

아래는 이번 연구의 계약 예시다. 구현과 일치하도록 버전 관리해야 한다.

| 평가량 | 정의 | 단위/분모 |
|---|---|---|
| 완료시간 C_max | max_j C_j | 틱; 시작 0, 모든 작업 완료까지 |
| 정지시간 S | Σ_(p,t) 1{수요 있음 ∧ 재료 부족 때문에 시작 불가} | 공장-틱; 여러 공장 동시 정지는 합산 |
| 종료시점까지 누적 지각량 L_T | Σ_(j:r_j≤T) q_j max(0,min(C_j,T)-d_j) | 수량×틱; 미완료 C_j=∞ |
| 정시율 O_T | Σ_(j∈J_T) 1{C_j≤d_j ∧ 완량 완료}/abs(J_T) | 주문 기준 비율; J_T는 평가기간 내 납기 도래 작업지시 고정 코호트 |
| 운송 산출량 | 평가기간 완료된 납품 수량 합계 | 개/판/틱 등; 품목 합산 시 단위 통일 |
| 총비용 C | 정지·지각·차량·재고·기타 비용의 합 | 공통 비용단위/판 |
| 위반 건수 | 독립 검증기가 판정한 법규·재고·물리 제약 위반 | 건/판 및 판별 1건 이상 여부 |

C_j: 작업지시 완료 틱, d_j: 납기 틱, r_j: 출시 틱, q_j: 주문 수량, p: 공장. L_T는 전체 주문을 하나의 완료 사건으로 보는 누적 비용 대용량이다. 부분납품 단위별 지각을 계약에 반영한다면 잔량-시간 적분으로 별도 정의해야 한다. O_T는 사용자 프로젝트에서 정시율(OTIF)이라 부르는 주문 코호트 지표이지, 외부 산업 OTIF의 보편 표준을 주장하지 않는다. J_T가 비어 있으면 0 또는 100%로 치환하지 않고 NA로 남긴다.

**유한기간 비용 경계:** 종료 시점에 열려 있는 지각 주문의 비용을 누락하면 단조성 판단이 실제 정책 성능이 아닌 장부 정의에 반응할 수 있다. 아래 식은 제안한 제한기간 누적 비용이다.

$$
C_T^{late}=\sum_{j:r_j\le T}b_jq_j[\min(C_j,T)-d_j]_+.
$$

b_j: 수량·틱당 비용, [z]_+=max(z,0). 이는 T 이후의 추가 지각에 대한 예측이 아니다. 종료 이후까지 비용을 평가하려면 신규 주문 중단 후 동일 코호트를 모두 완료시키거나, 명시적으로 잔여가치/말기 패널티를 별도 설계한다. Law(2015)는 종료형 시뮬레이션에서 종료 사건을 사전에 정하고 대표적인 초기조건을 사용해야 한다고 설명한다. 프로젝트 현 장부의 미완료 처리 정확성을 공개 실측으로 확인한 자료는 not found. https://www.informs-sim.org/wsc15papers/188.pdf

### 2.3 독립 관측 단위

확립/관행: Law, A.M. (2015), *Statistical Analysis of Simulation Output Data: The Practical State of the Art*, Winter Simulation Conference, pp.1810–1819의 §1–4는 한 번의 실행에서 발생하는 사건 관측치들이 일반적으로 IID가 아니며, 독립 반복의 집계치를 사용해야 한다고 설명한다. https://www.informs-sim.org/wsc15papers/188.pdf

| 질문 | 독립 단위 | 독립으로 세면 안 되는 것 |
|---|---|---|
| 특정 판에서 정책 변경의 효과 | 독립 외생 난수 시드 짝 1개 | 한 판 안의 트럭, 틱, 주문, 후보 행동 |
| 여러 시나리오 고정 목록의 평균 | 시나리오별 독립 시드 짝; 시나리오는 고정 층 | 동일 판을 복제한 기록 |
| 새로운 공장군에 대한 일반화 | 독립 추출된 공장/시나리오 클러스터와 내부 반복 | 동일 공장의 많은 시드를 서로 다른 공장처럼 취급 |
| 고장 원인별 해결율 | 독립 고장 주입 실험 클러스터/시드, 계약상 정의한 고장 코호트 | 한 고장의 센서 이벤트나 중복 의사결정 |
| 테스트 오경보/검정력 | 독립적으로 생성한 전체 테스트 스위트 1회 | 한 스위트 내 개별 시드·관계 여러 개를 스위트 반복처럼 세기 |

실험이 한 기준판 결과를 여러 정책 팔에 재사용하는 경우 블록(판·시드)을 명시한다. 동일 외생 사건 궤적의 반복 저장은 새로운 표본이 아니다. 이는 공통난수 및 다중비교 절차를 연구한 Yang & Nelson(1991), *Operations Research* 39(4), 583–591, Nelson & Goldsman(2001), *Management Science* 47(3), 449–463의 적용이다.
https://doi.org/10.1287/opre.39.4.583
https://doi.org/10.1287/mnsc.47.3.449.9778

### 2.4 배포 모집단과 희귀 고장 과대표집

제안: 배포 모집단 P는 실제 사용을 예상하는 (공장/판, 부하, 교대, 주문 분포, 고장 종류, 심각도, 초기 상태)의 결합분포다. 층 h를 이 중 사전 정의한 상호배타 범주로 나눈다. 같은 고장 종류가 여러 번 나타나는 실행을 단일 원인 층으로 분류하기 어렵다면 주입 대상 사건을 고정하거나 복합 고장 층을 따로 둔다.

$$
\mu_{\rm deploy}=\sum_{h=1}^H w_h E[D\mid h],\quad w_h=P(h),\quad\sum_h w_h=1.
$$

$$
\hat\mu_{\rm deploy}=\sum_h w_h\bar D_h,\qquad
\widehat{\operatorname{Var}}(\hat\mu_{\rm deploy})=\sum_h w_h^2s_h^2/n_h.
$$

D: 후속판-기준판 손실 차이(비용/판 또는 틱/판), w_h: 배포 비중(무차원), n_h: 층 내 독립 시드 짝 수, s_h: 짝차이 표준편차. 분산 식은 층간 독립 및 고정 가중치에서 성립한다. 층간 공통 시드를 쓰면 공분산 항이 추가된다. 배포 가중치도 추정한 경우 그 불확실성을 전파해야 한다.

예시(가정값, 실측 아님): 일반 고장 효과가 -10 비용단위, 희귀 고장이 +20이고 배포 비중이 99% 대 1%라면 배포 평균은 -9.7이다. 양쪽을 50%씩 의도적으로 시험하면 표본 단순 평균은 +5로 반전된다. 이 결과는 위 식에서 직접 계산된다. 위험이 큰 희귀 고장은 평균으로 상쇄하지 않고 별도 안전 게이트도 둔다. 배포 비중을 모르면 층별 추정치 및 가중치 민감도만 공개하고, 보편적인 배포 개선율은 not found로 기록한다.

CDC/NCHS의 NHANES 공식 가중치 지침은 과대표집과 모집단 대표성의 구분을 실제 표본설계에서 설명한다. 이 자료는 물류의 실제 고장률을 제공하는 것이 아니라 방법론 근거다.
https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx
https://wwwn.cdc.gov/Nchs/Nhanes/tutorials/SampleDesign.aspx

## 3. (b) 실행 가능 집합 단조성과 휴리스틱 역설

### 3.1 메타모픽 관계의 정의 및 근거

메타모픽 테스트(MT)는 한 입력의 정답이 없더라도 입력 변환 전후 결과의 명시된 관계를 검사한다. 이 조사에서 채택하는 형식은 다음과 같다.

$$
x'=g(x),\qquad B(x,x')\Longrightarrow R(Y(x),Y(x')).
$$

x: 기준 입력, g: 변환, B: 적용 사전조건, R: 출력 관계, Y: 평가량/추적 기록. 확률적 모형에서는 난수 ω를 추가하고, R을 경로별 보장인지 기댓값·분포 관계인지 구분한다.

핵심 원문:

| 문헌 | 확인한 내용 | 원문/출판 URL |
|---|---|---|
| M.S. Raunak & M. Olsen, 2021, IEEE/ACM 6th International Workshop on Metamorphic Testing, 47–52 | 그림 2와 §III: 정답이 알려진 검사는 일반 오라클 검사로, 모델/코드 근거 관계와 실제 세계 근거 관계를 구분. 실패 시 관계 자체의 타당성도 조사 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931851 ; https://doi.org/10.1109/MET52542.2021.00015 |
| M. Olsen & M.S. Raunak, 2019(2018 온라인), IEEE Transactions on Reliability 68(1), 91–108 | DES와 ABM의 모형 검증에 MT를 제안; 공개 초록 및 위 2021 원문의 인용을 확인. 전문 접근은 not found | https://doi.org/10.1109/TR.2018.2850315 ; https://www.researchgate.net/publication/326638485_Increasing_Validity_of_Simulation_Models_Through_Metamorphic_Testing |
| R. Guderlei & J. Mayer, 2007, Seventh International Conference on Quality Software(QSIC), 404–409 | 확률적 출력에 통계 검정을 결합한 초기 SMT 문헌. 전문은 not found; 학회 목차·서지 및 조사 논문의 요약으로 확인. 본 보고서는 논문 속 성능 수치를 인용하지 않음 | https://doi.org/10.1109/QSIC.2007.4385527 ; https://www.computer.org/csdl/proceedings/2007/qsic/12OmNzDvSnY ; https://www.isa.us.es/sites/default/files/segura16-tr.pdf |
| M. Farhan, C. Krejci, M. Olsen & M.S. Raunak, 2021, ANNSIM | 식당 서빙 모형으로 DES/ABM 결합 시스템의 입력 변환과 출력 방향을 실험적으로 비교; §5–6 원문 확인 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=932547 ; https://doi.org/10.23919/ANNSIM52504.2021.9552058 |

확립된 것은 관계의 전제가 맞으면 관계의 위반이 반증 증거가 될 수 있다는 논리다. 경험적 MR이 모든 생산물류 시스템에서 보편적으로 맞는다거나, 테스트 통과가 전체 프로그램의 정확성을 증명한다는 것은 미확립이다. 특히 타당성 검증과 구현 검증을 구분해야 한다(2021 MET, §III 및 그림 2).

### 3.2 정적/경로별 최적해의 단조성 정리

시나리오 x, 고정 외생 사건 ω, 용량 m에서 허용되는 일정/운송계획의 집합을 F_m(x,ω)라 두자. J(z;x,ω)는 용량과 무관하게 동일하게 계산되는 손실이며 최소화한다.

$$
J^*(m;x,\omega)=\inf_{z\in F_m(x,\omega)}J(z;x,\omega).
$$

$$
m'\ge m,\quad F_m(x,\omega)\subseteq F_{m'}(x,\omega)
\quad\Longrightarrow\quad
J^*(m';x,\omega)\le J^*(m;x,\omega).
$$

증명: 후속 집합에서 기준 집합의 모든 계획을 선택할 수 있으므로 최소값 또는 하한(infimum)은 더 커질 수 없다. 최대화는 부등호 반대. 이는 정의에 의한 수학적 도출이며 실측 수치가 아니다. 병렬 기계 스케줄링/차량 경로의 실행 가능성 제약에 대한 참고: Graham(1966), https://doi.org/10.1002/j.1538-7305.1966.tb01709.x ; Google OR-Tools 공식 예제 https://developers.google.com/optimization/scheduling/job_shop ; Clarke & Wright(1964), https://doi.org/10.1287/opre.12.4.568

실행 가능 집합 포함관계의 충분조건(제안 체크리스트):

- m은 최소가 아니라 최대 사용 가능 수량이다. 추가 자원은 대기·비활성화 가능하다.
- 기존 차량의 ID, 가용성, 운전 제한, 출발 위치, 도크 우선권 및 처리능력이 바뀌지 않는다.
- 주문·납기·품목·기간·도로·기초 재고의 의미가 같다.
- 기존 계획의 실행 비용, 보유비용 및 종료 장부가 용량 확대만으로 달라지지 않는다. 또는 비교 목적을 공통 변동비/서비스 손실로 제한한다.
- 외생 난수의 의미가 같으며 재현에 필요한 상태가 포함된다. 내생적 혼잡은 동일 모형으로 다시 계산한다.
- 정책 자체에 추가 자원 강제 사용, 라운드로빈 대상 변경, 예약 자원 의무 사용 등의 제약이 새로 들어가지 않는다(최적화 계약의 정책 집합 포함관계를 검사).

예컨대 차량의 의무 보유비용 f(m)이 달라지는 경우

$$
J^*_{\rm total}(m)=f(m)+\min_{z\in F_m}J_{\rm variable}(z).
$$

$$
J^*_{\rm total}(m')-J^*_{\rm total}(m)
=f(m')-f(m)+J^*_{\rm variable}(m')-J^*_{\rm variable}(m).
$$

f: 비용/판. 변동비 절감보다 보유비가 더 크면 총비용 최적값이 증가한다. 이는 반례가 아니라 해당 총비용 문제에서는 목적함수 불변이라는 전제가 성립하지 않는 것이다. TAKT에서는 증차를 서비스 용량 시험과 실제 경제적 투자 시험으로 분리해야 한다.

다목적에서도 모든 지표가 동시에 개선되는 것은 아니다. 정지비용 최소화 최적해가 OTIF를 악화시킬 수 있다. OTIF 최소 기준이나 비용 상한을 동일하게 유지한 단일 목적 최적값, 또는 기준 계획의 지배관계 여부를 따로 검사한다. 이는 집합 포함 정리의 직접적인 귀결이다.

### 3.3 온라인 확률 정책의 단조성은 별도의 명제

실행 가능 일정은 모든 미래를 아는 오프라인 최적화일 수 있다. 배포 의사결정에서 허용되는 정책 집합을 Π_m으로 정의한다. 고정된 정보구조에서 모든 기준 정책을 추가 차량을 무시하는 정책으로 임베딩할 수 있는 경우:

$$
V^*(m)=\inf_{\pi\in\Pi_m}E_{(x,\omega)\sim P}[J(\pi,m,x,\omega)].
$$

$$
\Pi_m\subseteq\Pi_{m'}\Longrightarrow V^*(m')\le V^*(m).
$$

여기서 포함은 정책의 동일 행동·동일 비용 재현을 의미한다. 오프라인 전지적 최적해 E[min_z J(z;x,ω)]는 온라인 정책 성능의 하한으로 사용할 수 있으나, 온라인에서 달성 가능하다고 가정하면 안 된다. 모든 미래를 아는 정책과 현재 정보만 쓰는 정책을 동일 기준으로 순위 매기지 않는다. 증명은 최소화 집합의 포함관계 및 비예견성 제약에서 나온다. 참고: Shapiro, Dentcheva & Ruszczyński(2009), https://epubs.siam.org/doi/10.1137/1.9780898718751.ch3

### 3.4 고정 휴리스틱의 성능은 왜 역전되는가

확립: R.L. Graham(1966), *Bell System Technical Journal* 45(9), 1563–1581, *Bounds for Certain Multiprocessing Anomalies*, 동종 프로세서, 선행 제약, 고정 작업 우선순위의 리스트 스케줄링에서 자원 증대 등이 완료시간을 악화시킬 수 있음을 보였다. 원문의 공개 아카이브 텍스트와 출판사 초록을 확인했다.
https://www.nokia.com/bell-labs/publications-and-media/publications/bounds-for-certain-multiprocessing-anomalies/
https://doi.org/10.1002/j.1538-7305.1966.tb01709.x
https://ia801900.us.archive.org/27/items/bstj45-9-1563/bstj45-9-1563_text.pdf

Graham의 모델에서 동일 작업 집합의 원래 자원 수 m, 새 자원 수 m', 작업시간 감소·선행 제약 완화·우선순위 변경을 허용하는 비교에 대해 원문 §I 말미/§II의 상한은 다음과 같다.

$$
C'_{\rm list}/C_{\rm list}\le 1+(m-1)/m'.
$$

이는 무차원 완료시간 비율이며, 해당 논문 모형과 비교조건에서의 최악 상한이지 실제 물류 증차 효과 범위가 아니다. 후속 논문 R.L. Graham(1969), *SIAM Journal on Applied Mathematics* 17(2), 416–429, https://doi.org/10.1137/0117039 는 관련 스케줄링 분석의 표준 문헌이다. 실제 공장의 도크·운전시간·복합 BOM·고장·재고·비용이 결합된 모델에 이 상한을 적용하는 근거는 not found.

휴리스틱 격차를 다음처럼 분해한다.

$$
G(m,\omega)=J_\pi(m,\omega)-J^*(m,\omega)\ge0
$$

$$
D_\pi=J_\pi(m',\omega)-J_\pi(m,\omega)
=[J^*(m',\omega)-J^*(m,\omega)]+[G(m',\omega)-G(m,\omega)].
$$

G: 동일 목적 및 제약, 실행 가능한 정책에 대한 최적성 격차(비용 또는 틱). 앞 항은 비양수지만 뒤 항은 부호 제한이 없다. 따라서 D_π>0은 정상 휴리스틱에도 가능하다. 제안: 오라클과 휴리스틱의 결과를 같은 테이블에서 보고하되 최적성, 실행 가능성, 구현 충실성 세 열을 분리한다.

### 3.5 오라클이 완전하지 않을 때

최소화 문제에서 신뢰 가능한 솔버 하한 L_m과 실행 가능한 일정의 상한 U_m을 보관한다.

$$
L_m\le J^*(m)\le U_m.
$$

- L_(m')>U_m이면 포함관계와 목적 불변 전제가 함께 맞다는 가정에 모순이므로 변환, 모델, 솔버 증명, 독립 검증기 중 무엇이 틀렸는지 조사한다.
- U_(m')>U_m만으로는 위반이 아니다. 시간 제한으로 새 솔버가 더 나쁜 incumbent를 찾았을 수 있다.
- 기준 실행 가능 계획을 확장 문제의 초기 해로 주입하고 독립 검증기로 확인한다. 시간 제한 내에서도 기준 해를 유지하는 설계는 보고되는 incumbent의 역전을 방지할 수 있다. 이는 임베딩이 가능한 문제에 대한 제안이다.
- 상대 격차는 J*>0일 때 (J_π-J*)/J*, 미확정 최적해는 (U-L)/max(abs(U),ε) 등 분모를 명시하고 정확 최적해와 구별한다. ε는 0 분모 회피용 사전등록 수치이며 단위는 목적값과 같다.

CP-SAT의 공개 예시와 참고: https://developers.google.com/optimization/scheduling/job_shop ; CVRPLIB의 UB 및 Opt 구분: https://galgos.inf.puc-rio.br/cvrplib/en/cvrp/instances

## 4. TAKT 메타모픽 관계 등록부(제안)

| ID | 변환과 사전조건 | 판정 관계 | 검증 실패의 의미 |
|---|---|---|---|
| MR-CAP-01 HARD | 자원 m→m+1, 신규 자원 비활성화, 외생 사건 및 목적 고정 | 기준 일정의 실행 가능성 및 투영된 이벤트·재고·변동비 동일 | 구현/변환/오라클 불일치. 원인 추적 필요 |
| MR-CAP-02 OPT | 동종 자원 추가, 기존 해 임베딩 및 동일 목적 | 정확 J*(m+1)≤J*(m); 미확정은 L,U로 검사 | 제약 또는 목적이 달라졌거나 검증 오류 |
| MR-CAP-03 SOFT | m→m+1, 실제 정책 양 팔 모두 실행 | 평균 및 악화 확률 추정; 사전등록한 허용치와 비교 | 정책 성능 저하 또는 모형 문제 가능, 자동 버그 판정 금지 |
| MR-INFO HARD | 시점 t 이후 외생 실제 사건만 변경 | 동일 관측 이력과 정책 난수에서 행동 동일 | 미래 정보 누출 가능 |
| MR-REPLAY HARD | 체크포인트 복구 및 같은 행동/외생 난수 의미 | 재현 가능한 사건 추적·장부 동일 | 복구 또는 난수/숨은 상태 누락 가능 |
| MR-MASS HARD | 닫힌 재고 이동, 지정된 생산·폐기 포함 | 초기+유입+생산-유출-소비-폐기=현재 | 누락·중복·단위 변환 오류 가능 |
| MR-ID HARD(조건부) | 자원/품목 ID 치환; 순서·우선순위 키도 대응시키고 ID에 의미 없음 | 결과 및 결정의 대응 관계 유지 | ID 의존성이 명세에 없다면 오류; tie-break가 바뀌면 적용 불가 |
| MR-Q OPT | 차량 적재량 Q만 증가, 다른 특성 및 비용 동일 | 기존 경로 실행 가능; 최적 목적 비증가 | Q 변화의 부수효과 또는 제약 오류 |
| MR-RELEASE SOFT | 수요부하 감소 또는 납기 완화, 정책 유지 | 성능 방향은 가설로만 추정 | 병목 이동·혼합 배차 때문에 반전 가능; 일반 보장 없음 |

재고식은 품목 i·위치 p 단위로 다음처럼 구체화한다.

$$
I_{p,i,t+1}=I_{p,i,t}+In_{p,i,t}+Prod_{p,i,t}-Out_{p,i,t}-Use_{p,i,t}-Scrap_{p,i,t}.
$$

모든 양은 동일 품목 단위/해당 틱, 재고 I는 품목 단위. 운송 중 재고도 위치로 정의해 출발과 도착 사이에서 사라지지 않도록 한다. 해당 수지식은 이 연구의 보존 계약 정의이다. 물리적 변환 BOM은 품목별 생산/소비 항에 반영한다. MR의 유형·전제 및 실패 조사 방식은 Raunak & Olsen(2021) 원문을 바탕으로 설계했다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931851

추가 제안: MR마다 source_id, source_version, model_version, transformation_hash, preconditions, projected_fields, tolerance, oracle_kind, unit, population_id, independent_unit, fault_class, alpha_family, seed_manifest 및 판정 근거를 지식베이스에 저장한다. 현재 이 스키마의 TAKT 구현 검증 결과는 not found.

## 5. (c) 수치 및 전이 한계

### 5.1 문헌에서 확인한 수치

| 수치 | 분모/단위 및 조건 | 전이 한계 | 출처 |
|---|---|---|---|
| 30회 반복/각 MR의 각 케이스; 13시간/기준 모형 실행 | Farhan 등의 식당 혼합 DES/ABM, 반복당 산출량·대기 등; §5–6 | 식당 서버 모델의 실험 설계 사례일 뿐, 30이 물류의 필수 반복 수라는 근거 아님 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=932547 |
| 평균 대기 1.24–2.86분, 평균 대기열 1.23–2.83명 수준의 개별 반복 결과(5회) | Law(2015) Table 1의 은행 예제, 창구 5개, 도착 간 평균 1분 및 서비스 평균 4분의 지수분포 | 표는 독립 반복 간 변동 예시, 생산물류의 예상 효과량이 아님 | https://www.informs-sim.org/wsc15papers/188.pdf |
| 1+(m-1)/m' | Graham(1966)의 원·후속 리스트 스케줄 완료시간 비율 최악 상한 | 동종 비선점 작업, 선행 제약 및 해당 논문의 비교조건에서만 적용 | https://doi.org/10.1002/j.1538-7305.1966.tb01709.x ; https://ia801900.us.archive.org/27/items/bstj45-9-1563/bstj45-9-1563_text.pdf |
| 25, 7, 3 독립 관측 | NIST 표의 단측 α=0.05, β=0.20, 검출차이 δ/σ=0.5,1,1.5, 알려진 분산의 정규 근사 | 작고 비정규인 표본, 여러 검정, 클러스터, 희귀 사건에는 그대로 적용하지 않음 | https://www.itl.nist.gov/div898/handbook/prc/section2/prc222.htm |
| 최적 완료시간 11 | Google의 정적 JSSP 3작업(8개 공정), 3기계; 예제 시간 단위 | 실제 차량 네트워크/고장 시뮬레이션이 아닌 컴포넌트 오라클 | https://developers.google.com/optimization/scheduling/job_shop |
| FT06 최적값 55 | 6×6 JSSP의 makespan, 문서가 제공하는 상·하한도 55 | 정적 기계 지정 스케줄링; 증차나 확률 고장 근거 아님 | https://job-shop-lib.readthedocs.io/en/v1.0.0-alpha.3/api/job_shop_lib.benchmarking.html |
| CVRPLIB P-n16-k8: 15 고객, 8 차량, Q=35, optimum 450; P-n19-k2: 18 고객, 2 차량, Q=160, optimum 212 | CVRPLIB 제공 표의 Q는 인스턴스 수요 단위, 목적값은 인스턴스 거리/비용 단위(실제 km로 해석하지 않음) | 서로 다른 인스턴스 간 비교가 아니며, 용량 변환 후 새 최적값을 별도 계산해야 함 | https://galgos.inf.puc-rio.br/cvrplib/en/cvrp/instances |

위 은행 예제의 대기열 단위는 동시 대기 고객 수(시간평균)이며, 1회 실행 내 분모와 반복 수를 혼동하지 않는다. 실제 TAKT의 비용 단위, 무효 MR 빈도, 고장 주입 결함 검출력, 생산물류 증차의 보편적 효과 범위, 공장별 배포 가중치 및 시드 짝 차이 분산: **not found**. 따라서 문헌의 반복 수나 도메인별 효과를 차용해 개선율을 단정하지 않는다.

### 5.2 시드 짝 통계 추정 및 검정

기준 B와 후속 F의 동일 시드 r 결과를 Y_Br, Y_Fr이라 한다. 손실형 D_r=Y_Fr-Y_Br, 양수는 악화다.

$$
\bar D=n^{-1}\sum_rD_r,\quad
s_D^2=(n-1)^{-1}\sum_r(D_r-\bar D)^2.
$$

$$
CI_{1-\alpha}=\bar D\pm t_{1-\alpha/2,n-1}s_D/\sqrt n.
$$

$$
\operatorname{Var}(\bar D)=\frac{\sigma_F^2+\sigma_B^2-2\operatorname{Cov}(Y_F,Y_B)}{n}.
$$

n: 독립 시드 짝 수, σ: 판 성능의 표준편차, t: Student t 분위수. 독립 짝 및 정규 차이에서 t 구간이 정확하고 큰 표본에서 적절한 근사가 될 수 있다. 공통난수(CRN)는 양의 공분산에서 차이 분산을 줄이지만 항상 그런 것은 아니다. 같은 시드 번호만 지정하고 사건 발생 순서대로 하나의 RNG를 소비하면 두 팔에서 서로 다른 사건에 난수가 대응될 수 있다. 제안: 외생 난수 키를 (scenario, replication, event_type, entity_id, occurrence)로 분리하고 독립 시드 블록을 보장한다. 공통난수 사용 여부는 결과 상관에 맞춰 사후 변경하지 않는다.

출처: Law(2015), https://www.informs-sim.org/wsc15papers/188.pdf ; NIST/SEMATECH paired CI, https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; Nelson & Goldsman(2001), https://doi.org/10.1287/mnsc.47.3.449.9778

통계적 판정(제안): 허용 악화 Δ≥0을 사전등록한다. Δ는 비용/판, 틱/판 또는 OTIF 반전값의 비율/퍼센트포인트 단위다.

$$
H_{0,\rm alarm}:\mu_D\le\Delta,\quad H_{1,\rm alarm}:\mu_D>\Delta.
$$

단측 하한 L=bar D-t_(1-α,n-1)s_D/√n이 Δ보다 크면 악화 신호. 반대로 비열등성 승인에는 H_0:μ_D≥Δ, H_1:μ_D<Δ를 사용하여 단측 상한 U<Δ일 때 승인한다. 두 검정 사이에는 미결정 구간이 있다. 개선 주장(Δ=0 기준)은 U<0이고, 실무 최소 개선 η>0을 요구하면 U<-η이다. 신뢰구간에 0이 포함된다고 동등하다고 결론 내리지 않는다. 비열등성과 단순 미검출은 다르다. 위 공식은 paired t 절차에서 도출한 이 연구의 판정 규칙이다.

별도 통계량:

$$
p_{\rm harm}=P(D>\Delta),\quad\hat p_{\rm harm}=\#\{r:D_r>\Delta\}/n.
$$

경로별 악화 확률은 평균 차이와 다른 모수다. 예를 들어 평균 개선이 있어도 희귀한 큰 악화가 있을 수 있다. 이항 신뢰구간은 독립 사건에서 Clopper–Pearson 또는 적절한 점수 구간을 사용한다. 군집 의존이 있으면 독립 클러스터로 분석한다. NIST 정확 이항 구간: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm

상대 개선율도 분모를 고정한다. 기준 비용이 양수일 때 판별 (Y_B-Y_F)/Y_B의 평균과 총비용의 기대값 비율 (E[Y_B]-E[Y_F])/E[Y_B]는 서로 다른 estimand다. OTIF는 주문 코호트의 비율 차이를 보고하고 100을 곱하면 퍼센트포인트다. 본 연구는 절대 차이를 주 판정량으로 제안한다.

### 5.3 기준판 재사용, 다중 비교, 표본 수

공유 기준 B와 두 정책 F_j,F_k에서 같은 블록 내 차이의 공분산은

$$
\operatorname{Cov}(D_j,D_k)=\operatorname{Cov}(F_j,F_k)-\operatorname{Cov}(F_j,B)-\operatorname{Cov}(F_k,B)+\operatorname{Var}(B).
$$

별도 팔을 모두 독립으로 분석할 수 없다는 것은 이 식의 직접적인 결과다. 동일 기준의 불확실성이 모든 차이에 반영된다. 이미 저장된 단일 기준 결과를 여러 새로운 시드와 비교하면 기준 시드 자체의 불확실성도 무시하게 된다. 고정된 기준 상태에 조건부인 분석이라면 그 조건부 모집단을 명시한다.

사전등록한 k개 주 검정의 가족 오류율(FWER)을 α로 제어하려면 보수적인 Bonferroni α/k 또는 Holm 절차를 쓴다. Holm은 p값 오름차순 p_(i)를 α/(k-i+1)와 순차 비교해 첫 비기각에서 멈춘다. 공유 기준 구조에 특화된 방법도 있다. Nelson & Matejcik(1995), *Management Science* 41(12), 1935–1945, CRN과 indifference-zone/다중비교; Nelson & Goldsman(2001), *Management Science* 47(3), 449–463, standard와 비교; Holm(1979), *Scandinavian Journal of Statistics* 6(2), 65–70.
https://doi.org/10.1287/mnsc.41.12.1935
https://doi.org/10.1287/mnsc.47.3.449.9778
https://www.jstor.org/stable/4615733
https://www.ime.usp.br/~abe/lista/pdf4R8xPVzCnX.pdf

정규·알려진 분산 근사에서 단측 검정의 표본수 계획:

$$
n\ge\left[(z_{1-\alpha}+z_{1-\beta})\frac{\sigma_D}{\delta}\right]^2.
$$

δ>0: 귀무가설 경계에서 검출할 최소 효과(평가량 단위), σ_D: 독립 짝 차이의 표준편차, 1-β: 검정력. NIST §7.2.2.2가 제공하는 공식 및 수치에 근거한다. https://www.itl.nist.gov/div898/handbook/prc/section2/prc222.htm

제안: 개발 시드로 σ_D 및 사건 희소성을 추정하고, 평가 시드에서는 사전에 정한 표본 수만큼 실행한다. 표본이 부족하면 결론 보류로 분류한다. 여러 시나리오 또는 고장층의 가중 평균 검정은 위 층별 분산 또는 독립 블록 리샘플링을 사용하고, 정책 선택을 한 개발판과 최종 검증판을 분리한다. 희귀 결함에 대해서는 검정력이 필요한 결함 조건을 정의하고, 단순 물류 평균에 묻히지 않도록 별도 스위트를 둔다.

## 6. (d) 공개 검증 자료

### 6.1 자료 비교 및 접근 조건

| 자료 및 원 제공자 | 정답/작은 사례 | 고정 규칙으로 활용 | 접근 및 라이선스 | 한계 |
|---|---|---|---|---|
| Google OR-Tools, 공식 Job Shop Problem (페이지 2024-08-28 갱신) | 3작업, 3기계, 8공정, 최적 makespan 11; 12인 실행 가능 예시도 제공 | 아래 6.2의 SPT 규칙을 독립 구현하여 12와 비교 | 공개 웹 문서 CC BY 4.0, 예제 코드 Apache 2.0(페이지 하단 명시) | 정적 지정기계 사례. 공개 페이지가 SPT 12를 보고한 것은 아님; 이번 계산 |
| JobShopLib, Pablo Ariño Fernández(2025), 공식 문서/레포 | FT06 optimum=LB=UB=55, Fisher & Thompson(1963) 계열 | SPT, LPT, 남은 작업량 등의 구현 공개; 규칙 및 동률 처리 고정 | 라이브러리 MIT, 원 벤치마크 데이터 재배포 조건 별도 확인 필요(not found) | 정적 JSSP; 코드와 데이터 권리 분리; FT06 규칙별 고정 출력값은 not found |
| CVRPLIB, PUC-Rio 제공 인스턴스 표; Augerat et al.(1995) Set P | P-n16-k8 450, P-n19-k2 212, Opt=yes | Clarke–Wright savings 또는 독립 결정적 경로 구성기를 적용 가능 | 공개 표 및 제공 인스턴스 경로; 이 조사에서는 표의 검색 결과가 열렸으나 상세 페이지 재접근은 cache miss. 원 데이터 일괄 재배포 허용 라이선스 not found | 정적 수요와 단일 depot CVRP; 실시간 공장, 도크, 다단계 BOM·고장 없음. 용량 변경 쌍의 정확 최적해 및 동일 고정 규칙 실행 결과 원자료 not found |
| 본 보고서 7절 합성 6작업 | 4개 작은 결정론적 실현, 용량별 정확 최적값 | ID 순서 리스트 스케줄, 추가 자원 비활성 재현, 의도적 결함 | 아래 입력 및 자체 작성 Python 재현 코드 공개; 외부 데이터 복제 없음 | 합성 모형, 외부 산업 검증이 아님; 홀드아웃은 매개변수 변화만 |

출처:
- OR-Tools: https://developers.google.com/optimization/scheduling/job_shop
- JobShopLib 벤치마크: https://job-shop-lib.readthedocs.io/en/v1.0.0-alpha.3/api/job_shop_lib.benchmarking.html
- JobShopLib 규칙 API: https://job-shop-lib.readthedocs.io/en/latest/api/job_shop_lib.dispatching.rules.html
- JobShopLib 코드 및 MIT 안내: https://github.com/Pabloo22/job_shop_lib ; 저자 사전출판 논문(2025, arXiv): https://arxiv.org/abs/2506.13781
- CVRPLIB 표: https://galgos.inf.puc-rio.br/cvrplib/en/cvrp/instances ; 대체 공식 경로 https://galgos.inf.puc-rio.br/cvrplib/index.php/en/cvrp/instances
- G. Clarke & J.W. Wright, 1964, *Operations Research* 12(4), 568–581, *Scheduling of Vehicles from a Central Depot to a Number of Delivery Points*: https://doi.org/10.1287/opre.12.4.568 ; 원문 공개 복사본 https://fenix.iseg.ulisboa.pt/downloadFile/563083097441875/Clarke_Wright%20OR%281962%29%20Scheduling%20of%20vehicles%20from%20a%20central%20depot%20to%20a%20number%20of%20delivery%20points.pdf

CVRP의 고정 규칙 제안: 대칭 거리 c_ij에서 절약량 s_ij=c_0i+c_0j-c_ij(거리 단위)를 내림차순 정렬하고 동률은 (i,j)로 정렬한다. 단독 고객 경로에서 시작하여 서로 다른 두 경로의 끝점이면서 적재량 합≤Q인 경우만 병합한다. 필요 차량 수 제한 K는 독립 검증한다. K가 초과하면 이 간단한 휴리스틱이 실행 가능한 해를 찾지 못했다는 뜻이지 인스턴스가 infeasible하다는 뜻은 아니다. 알고리즘은 Clarke–Wright의 절약량 아이디어에 기반한 본 연구의 고정 변형이며 원 논문의 모든 구현 세부를 재현한다고 주장하지 않는다.

**자료 공백:** 실제 확률적 자동차 입고물류에서 동일 초기조건·동일 외생 난수, 정확 최적해 인증서, 용량 증가 전후, 고정 배차 규칙 실행 추적, 결함 라벨, 테스트 오경보율·검정력, 재배포 권리를 하나로 제공하는 자료는 이번 조사에서 not found. 따라서 공개 정적 벤치마크와 합성 확률 실험을 결합하되 실제 현장 성능 검증은 별도로 수행한다.

### 6.2 독립적으로 계산한 공개 JSSP 예제

Google OR-Tools 입력은 다음과 같다. (기계 번호, 소요시간) 순서이며, 각 작업 안에서 순서를 지켜야 한다. 출처: https://developers.google.com/optimization/scheduling/job_shop

| 작업 | 공정 |
|---|---|
| J0 | (0,3) → (1,2) → (2,2) |
| J1 | (0,2) → (2,1) → (1,4) |
| J2 | (1,4) → (2,3) |

고정 SPT(제안)는 시점별 완료 이벤트를 먼저 모두 처리하고, 빈 기계마다 지금 시작 가능한 공정 중 소요시간 최소, 동률이면 작업 ID 최소를 시작한다. 공정 중단은 없다. 이 규칙을 현재 채팅에서 Python으로 계산한 결과는 다음과 같다.

| 기계 | SPT 실행 일정 [시작,종료) |
|---|---|
| 0 | J1.0 [0,2), J0.0 [2,5) |
| 1 | J2.0 [0,4), J1.2 [4,8), J0.1 [8,10) |
| 2 | J1.1 [2,3), J2.1 [4,7), J0.2 [10,12) |

SPT makespan=12, 공개 최적값=11, 격차=(12-11)/11=9.09%. 공개 최적값을 검증 기준으로 사용했으며 SPT 값과 격차는 본 연구 계산이다. 이는 단일 사례에서 고정 규칙이 실행 가능하지만 최적이 아닐 수 있음을 보여준다. 실제 배차 규칙의 평균 최적성 격차라고 해석하지 않는다.

## 7. (e) 재현 실험: 용량 증가의 오경보율과 검정력 비교

### 7.1 설계 목적 및 범위

다음은 Graham의 리스트 스케줄링 반례 계열을 참고해 자체 구성한 작은 생산물류 추상화다. 작업은 운송/공정 실행을 추상화한 선행 제약 있는 작업이며, m개의 동종 서버가 처리한다. 실제 TAKT 코드 실행이 아니고, 논문에 보고된 실험 결과도 아니다. 수치는 입력, DP 및 정확 이항확률에서 계산했으며 원 계산을 재현할 코드를 제공한다. Graham 원문: https://doi.org/10.1002/j.1538-7305.1966.tb01709.x

독립 단위는 한 번의 작업 소요시간 실현과 결함 노출을 가진 시드 짝이다. 스위트 수준에서는 n개의 독립 짝으로 한 번의 경보 결정을 내린다.

- 개발/기준 사례 A: 작업시간 (1,2,1,1,d,1), d=1(확률 0.25) 또는 d=5(0.75).
- 홀드아웃 B: 작업시간 (2,3,2,2,d,2), d=3 또는 d=7(각 0.5). 홀드아웃은 규칙·판정 조건을 동일하게 적용하는 별도의 입력 분포다. 본 연구 중 지정한 합성 홀드아웃이며 독립 제3자가 봉인한 블라인드 세트는 아니다. 같은 선행 구조를 공유하므로 구조 전이 검증도 아니다.
- 작업 ID 0–5, 선행 제약 5→0, 5→3, 2→4, 나머지 없음. 모두 출시 t=0. 동종 자원 수 m=2에서 3으로 증가. 작업은 비선점, 유한 소요시간, 비용 없이 유휴 허용.
- 고정 리스트 정책: 현재 완료 사건을 먼저 반영하고, 시작 가능하고 아직 시작하지 않은 작업을 ID 오름차순으로 빈 자원에 배정. 소요시간의 미래 실현값을 정책이 순위 결정에 사용하지 않는다.
- 정확 오라클: 모든 정수 틱에서 시작 가능한 작업의 모든 부분집합(고의 유휴 포함)을 완전탐색하는 메모화 DP. 정확 오라클은 전체 작업시간 실현을 아는 오프라인 기준이다.
- 정상 모형과 결함 모형을 비교한다. 의도적 결함 M: 설치 자원 수가 3일 때 작업 4의 실제 소요시간에 2틱이 잘못 추가되는 용량 의존 오류. 독립 Bernoulli(q=0.10) 조건에서 발생하며, 추가 자원을 비활성화해도 설치 수에 의해 발생한다. 정상 입력의 작업시간 자체는 변하지 않는 계약이다. q 및 +2틱은 가정값이다.
- 신규 자원을 비활성화한 대조 재현에서는 설치 용량=3, 활성 용량=2로 실행하여 기존 작업을 같은 정보·외생 사건으로 비교한다. 소요시간뿐 아니라 추적 기록도 확인한다. 의도적 결함이 현재 MR로 검출되도록 설계된 것임을 밝힌다; 이를 모든 결함에 대한 높은 검정력으로 해석하지 않는다.

### 7.2 정답과 고정 배차 규칙의 결과

DP 상태 r_i=-1(미시작), 0(완료), 양의 정수(남은 처리 틱)로 정의한다. R(r)은 모든 선행 작업이 완료된 미시작 작업의 집합, b(r)은 진행 중 작업 수이다.

$$
V_m(r)=1+\min_{S\subseteq R(r),\,|S|\le m-b(r)}V_m(\operatorname{step}(r,S)).
$$

모든 작업 완료 상태 V_m(0)=0. 아무 작업도 진행하지 않고 새 시작도 하지 않는 자기루프는 배제한다. 이 예제에는 미래 출시 이벤트가 없으므로 이 배제는 정확해를 잃지 않는다. step은 선택 작업의 남은 시간을 지정 처리시간으로 초기화한 후 진행 중 시간을 한 틱 감소시키는 연산이다. 정수 시작시점·정수 소요시간이라는 명시적 문제에서 모든 가능한 시작 집합을 열거하므로 완전탐색 오라클이다.

아래 수치는 이번 채팅에서 계산한 값이다. D=3자원 리스트 완료시간-2자원 리스트 완료시간.

| 사례 | d | 확률 | 정확 최적 2 | 정확 최적 3 | 고정 규칙 2 | 고정 규칙 3 | 정상 D | 결함 발현 D |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 1 | 0.25 | 4 | 3 | 4 | 3 | -1 | +1 |
| A | 5 | 0.75 | 6 | 6 | 6 | 7 | +1 | +3 |
| B | 3 | 0.50 | 7 | 5 | 7 | 6 | -1 | +1 |
| B | 7 | 0.50 | 9 | 9 | 9 | 10 | +1 | +3 |

시간 단위: 틱, 확률의 분모: 해당 사례 독립 실현. 네 행 모두 정확 최적값은 증가하지 않지만, 두 행은 정상 휴리스틱이 악화한다. A에서 정상 E[D]=0.5틱, B에서 정상 E[D]=0틱이다. 따라서 평균이 증가하는 경우까지 정상 휴리스틱에서 발생함을 이 합성 모형이 직접 입증한다.

A(d=5)의 2자원 규칙은 작업 1,2를 시점 0에서 시작, 4를 시점 1, 5를 시점 2, 0을 시점 3, 3을 시점 4에 시작한다. 3자원 규칙은 작업 1,2,5를 시점 0에서 시작하고, 0,3을 시점 1, 작업 4를 시점 2에 시작한다. 따라서 중요한 긴 작업 4의 완료가 6에서 7로 늦어진다. 이 행의 최적값 6은 작업 2→4 임계경로 1+5=6이라는 하한과 2자원의 실제 실행 가능 일정으로도 증명된다. 추가 자원에서 기존 2자원 계획을 유지하면 6이다.

### 7.3 세 가지 테스트 판정 방식

M0(기준 방식): 짝 하나라도 D>0이면 시뮬레이터 버그 경보. 이 방식은 흔히 생각할 수 있는 단조성 가정을 대조군으로 만든 것이며 실제 현장 채택률은 not found.

M1(통계 기준 방식): D>0인 짝의 수 K에 대해 H0:p≤0.5, H1:p>0.5를 단측 정확 이항 검정한다. 이 합성 사례에는 D=0이 없다. 일반 모형에서는 D>Δ라는 사건 정의로 0과 작은 차이를 비위반으로 처리하고 귀무 확률을 별도 지정한다. 이 검정은 악화 방향의 빈도를 테스트할 뿐 구현 결함을 직접 검정하지 못한다.

M2(제안): 추가 자원을 비활성화한 재현에서 기존 계획의 투영 이벤트·입력 대비 작업 소요시간을 독립 검사하고, 정확 최적값 및 실행 가능성 검사를 별도로 수행한다. 고정 규칙의 D는 성능 지표로만 기록한다. M2는 경로별로 엄밀한 결정론적 계약인 경우 한 건의 재현 가능한 위반을 HARD 경보로 삼는다. 이 합성 모형에서는 정수 시간과 동일 외생 사건으로 완전일치가 타당하므로 허용치 0이다. 실제 부동소수점/병렬 이벤트 순서가 달라질 때는 정규화된 추적 기록과 사전등록 허용치를 사용하고, 그 차이가 실제 계약 위반인지를 검증한다.

오경보율과 검정력은 결함 없음/있음이 알려진 실험에서 다음처럼 정의한다.

$$
FAR=P(\text{스위트 경보}\mid\text{정상}),\qquad
Power=P(\text{스위트 경보}\mid\text{결함 모형}).
$$

β=1-Power. 이 사례의 결함 모형은 각 짝에서 독립적으로 q 확률로 결함이 노출된다. 결함 모형에서 경보가 났더라도 실제 결함과 무관한 정상 악화일 수 있으므로 M0/M1의 높은 수치가 진짜 결함 위치 식별 능력을 의미하지 않는다. 별도 진단 지표로 경보의 실제 결함 추적 일치율을 기록한다.

정상 D 양수 확률 p0(A)=0.75, p0(B)=0.50; 의도적 결함 모형에서는 원래 음수인 경우가 노출 시 양수로 바뀌므로

$$
p_1=p_0+(1-p_0)q.
$$

M0 경보확률=1-(1-p)^n. M1의 임계값 k_n=min{k:P(Bin(n,0.5)≥k)≤α}, 경보확률은

$$
B(n,k_n,p)=\sum_{j=k_n}^n{n\choose j}p^j(1-p)^{n-j}.
$$

M2의 정상 FAR=0(합성 모형의 완전재현 가정), 검정력=1-(1-q)^n. 이항 확률 및 표본수 논리의 통계 참고: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc222.htm

### 7.4 정확 확률 비교 결과

아래는 확률 분포를 열거하고 Python으로 이항 꼬리확률을 계산한 이 연구의 **해석적 수치**다. 실제 물류 엔진에서 계측한 빈도가 아니다. n=15,30,50을 비교하고, 단측 α=0.05, q=0.10을 고정했다. 퍼센트는 독립 테스트 스위트당 경보 확률이다. 100.00은 반올림일 수 있다.

| 사례 | n 짝/스위트 | M1 임계 k | M0 FAR | M0 Power | M1 FAR | M1 Power | M2 FAR | M2 Power |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 15 | 12 | 100.00% | 100.00% | 46.13% | 55.38% | 0% | 79.41% |
| A | 30 | 20 | 100.00% | 100.00% | 89.43% | 94.40% | 0% | 95.76% |
| A | 50 | 32 | 100.00% | 100.00% | 97.13% | 99.03% | 0% | 99.48% |
| B | 15 | 12 | 100.00% | 100.00% | 1.76% | 4.24% | 0% | 79.41% |
| B | 30 | 20 | 100.00% | 100.00% | 4.94% | 13.50% | 0% | 95.76% |
| B | 50 | 32 | 100.00% | 100.00% | 3.25% | 12.73% | 0% | 99.48% |

B n=15의 M0 정상 값은 정확히 1-0.5^15=0.99996948(99.996948%)이다. A는 p0=0.75이므로 스위트 규모가 증가하면 M1도 정상 모형을 더욱 확실하게 잘못 경보한다. 이는 검정 그 자체가 수학적으로 오작동하는 것이 아니라, 정상 휴리스틱이 p≤0.5라는 잘못된 귀무관계를 위반하는 것이다. B에서 M1의 검정력이 n에 대해 일부 비단조인 것은 정확 이항 검정의 정수 임계값 때문이다. M2는 해당 결함 계약에서만 유효하며, 추가 자원 활성 상태에서만 발현되는 결함이라면 비활성 대조만으로 검출을 보장할 수 없다.

검정력 목표 0.80과 0.95에서, 이 특정 결함 노출 모형의 M2 반복 수를 역산하면

$$
n\ge\lceil\log(1-\text{목표 검정력})/\log(1-q)\rceil.
$$

q=0.10이면 각각 16,29 짝이다(이번 가정값에 대한 계산). 예를 들어 q가 0.01이라면 훨씬 많은 짝이 필요하다. 실제 q=0.10을 주장하는 현장 근거는 not found. M2는 기준+활성 확장+비활성 확장 세 실행이 필요하고 M0/M1은 두 실행이므로, 실험 비용은 같은 n에서 각각 3n 대 2n이다(정확 오라클 계산 비용 제외). 같은 시뮬레이션 실행 예산으로 비교하면 예를 들어 90회 예산에서 M0/M1은 45짝, M2는 30짝을 비교할 수 있다. 성능 우열을 실시간 처리 비용까지 포함해 별도 판단한다.

### 7.5 재현 Python 코드 (표준 라이브러리만)

다음 코드는 위 표의 정확 DP, 고정 정책, 의도적 결함 및 확률 계산을 재현하도록 작성했다. 원리 검증 중 DP·리스트 정책 및 이항 꼬리확률을 실제 계산했다. 아래 통합 코드는 이를 하나로 모은 재현용이며, TAKT 저장소에 적용하거나 CI를 실행한 것은 아니다.

~~~python
from itertools import combinations
from functools import lru_cache
from math import comb, ceil, log
from random import Random

PRE = (frozenset({5}), frozenset(), frozenset(),
       frozenset({5}), frozenset({2}), frozenset())
CASES = {
    "A": [((1, 2, 1, 1, 1, 1), .25),
          ((1, 2, 1, 1, 5, 1), .75)],
    "B": [((2, 3, 2, 2, 3, 2), .50),
          ((2, 3, 2, 2, 7, 2), .50)]
}
Q, ALPHA = .10, .05

def dispatch(p, active, installed=None, fault=False):
    # Installed and active resource counts are deliberately distinct.
    installed = active if installed is None else installed
    actual = list(p)
    if installed == 3 and fault:
        actual[4] += 2
    t, done, running, trace = 0, set(), [], {}
    while len(done) < len(p):
        for j in range(len(p)):
            if len(running) == active:
                break
            if j not in trace and PRE[j] <= done:
                end = t + actual[j]
                trace[j] = (t, end)
                running.append((end, j))
        assert running
        t = min(e for e, _ in running)
        done.update(j for e, j in running if e == t)
        running = [(e, j) for e, j in running if e != t]
    return t, trace

def check_trace(p, trace, m):
    assert set(trace) == set(range(len(p)))
    for j, (s, e) in trace.items():
        assert s >= 0 and e - s == p[j]
        assert all(trace[i][1] <= s for i in PRE[j])
    end = max(e for s, e in trace.values())
    for t in range(end):
        assert sum(s <= t < e for s, e in trace.values()) <= m

def optimum(p, m):
    @lru_cache(None)
    def dp(rem):
        if all(x == 0 for x in rem):
            return 0
        busy = sum(x > 0 for x in rem)
        ready = [j for j, x in enumerate(rem) if x == -1
                 and all(rem[i] == 0 for i in PRE[j])]
        best = sum(p) + 1
        for k in range(min(m-busy, len(ready)) + 1):
            if busy == 0 and k == 0:
                continue
            for S in combinations(ready, k):
                a = list(rem)
                for j in S:
                    a[j] = p[j]
                a = tuple(max(0, x-1) if x >= 0 else x for x in a)
                best = min(best, 1 + dp(a))
        return best
    return dp((-1,) * len(p))

def tail(n, k, p):
    return sum(comb(n, j)*p**j*(1-p)**(n-j)
               for j in range(k, n+1))

def critical(n):
    return next(k for k in range(n+2)
                if tail(n, k, .5) <= ALPHA)

def replay_alarm(p, fault):
    c0, tr0 = dispatch(p, 2)
    c1, tr1 = dispatch(p, 2, installed=3, fault=fault)
    # Durations, precedence and active capacity are checked independently.
    # Trace equality is valid because this model's tie-break is frozen.
    try:
        check_trace(p, tr0, 2)
        check_trace(p, tr1, 2)
    except AssertionError:
        return True
    return c0 != c1 or tr0 != tr1

for name, cases in CASES.items():
    p0 = p1 = a0 = a1 = 0.0
    for p, w in cases:
        c2, tr2 = dispatch(p, 2)
        c3, tr3 = dispatch(p, 3)
        cf, _ = dispatch(p, 3, fault=True)
        check_trace(p, tr2, 2)
        check_trace(p, tr3, 3)
        o2, o3 = optimum(p, 2), optimum(p, 3)
        assert o3 <= o2 and o2 <= c2 and o3 <= c3
        d, df = c3-c2, cf-c2
        print(name, p[4], o2, o3, c2, c3, d, df)
        p0 += w*(d > 0)
        p1 += w*((1-Q)*(d > 0) + Q*(df > 0))
        a0 += w*replay_alarm(p, False)
        a1 += w*((1-Q)*replay_alarm(p, False)
                 + Q*replay_alarm(p, True))
    for n in (15, 30, 50):
        k = critical(n)
        row = (1-(1-p0)**n, 1-(1-p1)**n,
               tail(n, k, p0), tail(n, k, p1),
               1-(1-a0)**n, 1-(1-a1)**n)
        print(name, n, k, [round(x*100, 4) for x in row])

# Optional independent test-suite Monte Carlo check of exact results.
# The same underlying draws are used for M0/M1/M2 within each suite.
# No external packages; 10000 suites per cell; not necessary for exact table.
def monte_carlo(name, n, mutant, suites=10000, seed=1042026):
    rng = Random(seed)
    a, b = CASES[name]
    k = critical(n)
    alarms = [0, 0, 0]
    for _ in range(suites):
        positives, replay = 0, False
        for _ in range(n):
            p = a[0] if rng.random() < a[1] else b[0]
            exposure = rng.random() < Q
            fault = mutant and exposure
            c0, _ = dispatch(p, 2)
            c1, _ = dispatch(p, 3, fault=fault)
            positives += c1 > c0
            replay |= replay_alarm(p, fault)
        alarms[0] += positives > 0
        alarms[1] += positives >= k
        alarms[2] += replay
    return [x/suites for x in alarms]

print("M2 sample sizes", [ceil(log(1-a)/log(1-Q))
                          for a in (.80, .95)])
~~~

몬테카를로 함수는 독립 스위트 수준의 확률 확인을 위해 제공했다. 본문 결과 표는 이 함수를 실행한 추정값이 아니라 정확 확률 계산 결과이므로 몬테카를로 표본오차가 없다. 실제 프로젝트에서 같은 계산을 하면 실행된 스위트 수와 경보 수를 공개하고 이항 신뢰구간을 함께 산출해야 한다.

### 7.6 실제 TAKT에서 재현할 실험 계획 및 반증

제안: 세 테스트 방식(M0, M1, M2)을 동일한 테스트 예산과 동일한 기준판·변경판 데이터에서 비교한다. 정상 대조와 결함 주입 대조를 명시하고, 결함이 없다는 라벨은 검토된 기준 구현이라는 조작적 라벨로 한정한다. M2가 추가로 쓰는 비활성 팔 및 독립 오라클 실행 시간은 별도 집계한다.

| 구간 | 사전 고정 조건 | 비교 및 기록 |
|---|---|---|
| 개발 | 소규모 정확 오라클, 정상/결함 주입 클래스, 예비 시드 | 테스트 전제·효과 크기·분산·오류 종류·허용치 확정 |
| 기준판 | 실제 사용 중인 정책 및 동결한 버전, 초기상태·난수 manifest | 공통 기준 재사용 시 블록 유지 |
| 확장판 | 차량 수/적재량/도크 중 단일 변수 증가; 나머지는 동결 | 능동 후속 실행, 비활성 재현, 오라클 검사 |
| 홀드아웃 | 개발에 사용하지 않은 판/고장 유형/부하/새 시드; 판 선정 규칙 먼저 고정 | 정상 오경보율, 결함별 검정력, 실행시간 및 실제 정책 효과 |
| 배포 추정 | 실제 배포층 비중 또는 가중치 민감도 | 평균 절대 효과, 비용/OTIF 별 CI, 악화 확률, 층별 수치 |

시험 자료의 독립 단위는 스위트, 정책 개선 추정의 독립 단위는 시드 짝/클러스터다. 예를 들어 R개의 독립 정상 스위트 중 a회 경보라면 FAR=a/R, 결함 스위트 중 b회 경보라면 Power=b/R_fault. 각각 이항 신뢰구간을 사용한다. 정상 스위트에서 0/R 경보라고 해서 진짜 FAR=0은 아니다. 단측 95% 정확 상한은 1-0.05^(1/R)이고, 상한을 0.05 이하로 만들려면 R≥59 정상 독립 스위트가 필요하다(이항식의 계산). 여러 스위트가 한 번의 결함 주입 원장/시드를 공유하면 독립 스위트 수를 부풀리지 않는다. https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm

실제 결함 클래스(제안): 자원 ID/용량 조회 오류, 처리시간 변경, 도크 예약 누락, 재고 이중 차감, 난수 스트림 엇갈림, 종료 비용 미반영, 스냅숏 복원 오류, 새로운 자원이 실제 활성 상태일 때만 발생하는 오류, 후보 점수 회귀. 비활성 대조가 검출할 수 없는 결함은 직접 불변식·정확 오라클·활성 후속팔의 독립 검증기를 조합한다. 동일 원인 반복 변이만으로 총 검정력을 주장하지 않는다.

판정 계약의 예시(이번 연구가 제안하는 시작점이며 프로젝트 소유자가 승인해야 함): 정상 홀드아웃의 FAR 단측 95% 상한≤0.05, 최소 검출 효과 및 결함군에 대한 Power 단측 95% 하한≥0.80, 계약상 강제 불변식의 재현 가능한 위반은 0 허용. 복수 결함군을 동시에 통과한다고 주장할 경우 가족 오류율과 검정력 조정 필요. 비용 우위 및 OTIF 비열등성의 허용 한계는 실제 운영 가치와 위험에 따라 별도 사전등록한다. 수치 선택의 현장 타당성은 not found.

반증 및 중단 조건:

1. 독립적으로 검증한 정상 입력에서, 활성·비활성 자원 분리를 정확히 했고 외생 정보/목적/투영 의미도 동일한데 M2가 반복적으로 경보하여 FAR 목표를 초과한다면, 제안한 MR 또는 검증기의 명세가 잘못되었거나 기준 구현이 정상이라는 가정이 틀렸으므로 승인 보류.
2. 독립 홀드아웃의 알려진 결함에 대해 검정력 하한이 목표에 미달하거나, 일반 비용/시간 예산에서 기존 방식보다 오류 검출 성능이 떨어진다면 채택 근거가 약화된다. 결함 유형별로 결과를 분리하고 M2의 범위를 축소한다.
3. 정확 최적해 또는 검증 가능한 기존 일정 임베딩에서 단조성이 성립하지 않으면 먼저 사전조건과 동일 목적을 확인한다. 전제가 충족된 상태에서 엄밀한 반례가 확인되면 모델/오라클/테스트 구현이 일치하지 않는다.
4. 비활성 재현은 통과하지만 활성 팔에서만 결함이 발생한다면, 비활성 검사 단독으로는 불충분하다는 반증이다. 활성 팔의 별도 오라클/불변식 필요.
5. 새로운 공장군이나 원인 분포에 대해 가중치를 바꾸면 정책 효과 방향이 바뀌거나 CI가 허용치를 넘는 경우 전체 배포 개선 주장을 철회하거나 대상 범위를 제한한다.
6. 홀드아웃 평가 후 규칙이나 허용치를 조정하면 해당 홀드아웃은 개발 자료가 된 것으로 취급하고 새 검증 자료로 확인한다.

위 반증 절차는 MT 관계의 실패 원인 조사(Raunak & Olsen 2021), 독립 반복실험(Law 2015), 기준과의 다중비교(Nelson & Goldsman 2001), 이항 불확실성(NIST)에 근거한 적용 제안이다.
https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931851
https://www.informs-sim.org/wsc15papers/188.pdf
https://doi.org/10.1287/mnsc.47.3.449.9778
https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm

## 8. 적용 판단, 우선순위, 한계

| 우선순위 | 채택 판단 | 작업 및 성공 조건 |
|---|---|---|
| P0 | 채택 권고 | 용량 MR을 HARD/OPT/SOFT로 나누고 기존 해 임베딩 여부를 계약 필드로 강제 |
| P0 | 채택 권고 | 시드 의미와 결정 시점 정보 계약, 동일 목적함수/종료 코호트, 독립 시드 짝 명세 |
| P0 | 채택 권고 | 기준판 재사용 계보 기록, 독립 단위 식별, 공통난수의 공분산 및 가족 오류율 처리 |
| P1 | 조건부 채택 | 소규모 정확 DP, OR-Tools, FT06, CVRPLIB로 컴포넌트 오라클 구성; 원자료 권리 확인 후 사용 |
| P1 | 조건부 채택 | 테스트별 정상/결함 라벨, 별도 홀드아웃, FAR/Power 및 실행 예산 비교 |
| P1 | 조건부 채택 | 실제 배포층 가중치 또는 범위 민감도; 희귀 고장별 안전 게이트 |
| P2 | 연구 보류 | 생산물류 증차의 보편 성능 범위나 모든 결함에 대한 보편 검정력 주장 |

결론: 실행 가능 집합을 넓히는 실험에서 고정 배차 휴리스틱의 성능 악화는 자동 버그 판정의 근거가 아니다. 반대로 기존 계획을 유지할 수 있어야 한다는 계약의 위반, 정확 오라클의 포함관계 모순, 비예견성 위반은 훨씬 구체적인 반증 후보가 된다. 실제 경제적 개선은 정확 오라클이 아니라 배포 모집단의 짝차이, 불확실성 및 사전등록한 운영 계약에 의해 별도로 판정한다.

이번 작업의 한계: 실제 TAKT 코드를 수정하거나 시뮬레이터를 실행하지 않았다. 논문의 모든 전문을 획득한 것이 아니며 Guderlei & Mayer(2007), Olsen & Raunak(2019)의 전문은 not found로 기록했다. 공개 CVRPLIB 세부 재접근은 실패했고 공식 검색 결과의 표만 확인했다. 일부 PDF 스크린샷 접근도 실패했으나 해당 PDF의 공개 텍스트는 읽었다. 원 데이터의 통합 재배포 라이선스, 실제 산업별 효과 크기, 외부 블라인드 정답 집합, 운영 고장 분포 및 결함별 FAR/Power 실측은 not found. 합성 실험의 홀드아웃은 사후 독립 인증 자료가 아니라 이 조사에서 고정한 별도 입력 분포다. 실제 프로젝트에서 효력이 입증되었다고 주장하지 않는다.

## 9. 최종 권고-근거 URL 매핑

| ID | 최종 권고 | 근거 수준 및 범위 | 근거 URL(전체 주소) |
|---|---|---|---|
| E104-R01 | MR마다 사전조건, 입력 변환, 출력 관계, 정답 여부와 검증/타당성 평가를 기록 | 확립된 방법론, 적용 제안 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931851 ; https://doi.org/10.1109/MET52542.2021.00015 |
| E104-R02 | 최적해 단조성과 고정 휴리스틱 역설을 분리 | 수학적 도출 및 원 논문 반례 | https://doi.org/10.1002/j.1538-7305.1966.tb01709.x ; https://www.nokia.com/bell-labs/publications-and-media/publications/bounds-for-certain-multiprocessing-anomalies/ ; https://doi.org/10.1137/0117039 |
| E104-R03 | 용량 증가 전 기존 해 임베딩, 목적함수와 제약 고정; 보유비는 별도 경제 판정 | 포함관계 정리의 적용, 비용 분해는 본 보고서 도출 | https://doi.org/10.1002/j.1538-7305.1966.tb01709.x ; https://developers.google.com/optimization/scheduling/job_shop ; https://doi.org/10.1287/opre.12.4.568 |
| E104-R04 | 오프라인 최적해를 온라인 목표와 혼동하지 말고 결정 시점 비예견성 검사 | 확립된 확률계획 원칙 | https://epubs.siam.org/doi/10.1137/1.9780898718751.ch3 |
| E104-R05 | 종료 코호트 및 미완료 비용 처리를 고정 | 유한기간 분석 원칙; 비용식은 적용 제안 | https://www.informs-sim.org/wsc15papers/188.pdf |
| E104-R06 | 독립 시드 짝/클러스터를 추론 단위로 기록하고 짝 차이 CI 사용 | 독립 반복 및 통계적 추론 | https://www.informs-sim.org/wsc15papers/188.pdf ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm |
| E104-R07 | 공통 기준판 재사용의 공분산·공통난수 키를 보존 | 확립된 CRN/다중비교 연구; 키 스키마 제안 | https://doi.org/10.1287/opre.39.4.583 ; https://doi.org/10.1287/mnsc.41.12.1935 ; https://doi.org/10.1287/mnsc.47.3.449.9778 |
| E104-R08 | 희귀 원인 과대표집과 배포 가중치 분리; 가중치 미확인 시 층별 보고 | 표본설계 일반 원칙의 적용 | https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx ; https://wwwn.cdc.gov/Nchs/Nhanes/tutorials/SampleDesign.aspx |
| E104-R09 | 허용 악화·최소 효과·검정력·표본 수·다중 검정 가족을 사전 정의 | 통계학 방법론; 프로젝트 임계값은 제안 | https://www.itl.nist.gov/div898/handbook/prc/section2/prc222.htm ; https://www.jstor.org/stable/4615733 ; https://doi.org/10.1287/mnsc.47.3.449.9778 |
| E104-R10 | 정확 최적해 작은 JSSP 및 공개 고정 규칙으로 컴포넌트 검증 | 직접 공개 자료; SPT 12는 본 연구 계산 | https://developers.google.com/optimization/scheduling/job_shop ; https://job-shop-lib.readthedocs.io/en/v1.0.0-alpha.3/api/job_shop_lib.benchmarking.html ; https://job-shop-lib.readthedocs.io/en/latest/api/job_shop_lib.dispatching.rules.html ; https://github.com/Pabloo22/job_shop_lib |
| E104-R11 | 작은 CVRP 및 절약량 휴리스틱 검증; 원 데이터 재배포 허용 여부 별도 확인 | 공식 인스턴스 표·원 휴리스틱; 산업 전이는 미확립 | https://galgos.inf.puc-rio.br/cvrplib/en/cvrp/instances ; https://doi.org/10.1287/opre.12.4.568 |
| E104-R12 | 정상/결함 주입, 홀드아웃, 오경보 및 검정력과 테스트 비용 비교 | 본 보고서 합성 실험 및 통계 근거; 실제 성능은 not found | https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc222.htm ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931851 |
| E104-R13 | 실제 배포 조건에서 경험적 MR 방향 및 적용범위 재확인; 미확인 범위 일반화 금지 | 문헌 사례 및 V&V 원칙 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=932547 ; https://doi.org/10.23919/ANNSIM52504.2021.9552058 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931851 |
