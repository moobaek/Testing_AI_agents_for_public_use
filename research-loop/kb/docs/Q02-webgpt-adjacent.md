---
id: Q02-webgpt-adjacent
question_id: Q02
domain: logistics
source: webgpt-adjacent
title: 판 전체를 다시 돌리지 않고 확인하기 — 체크포인트 · 분기 · 갈라지는 지점 찾기
origin: 가상 A박스 확인 경로(O3 · O3a) — 이미 있는 상태 저장/복원 · 결정 차이 갈래 틀을 물류 레버에 어디까지 쓸 수 있나
---
# Q02 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 결합된 자동차 인바운드 물류 시뮬레이션의 정책 변경 평가 — 이웃 분야의 해법과 2021~2026년 동향

조사 기준일: 2026-11-29 (KST)

## 0. 조사 범위와 결론

이번 글은 Q02 일반 조사본을 대체하지 않는 보충 보고서다. GitHub master의 기존 원문(읽은 blob SHA: 910c737eef670185c7d89bce5f8287fcb4458705)을 확인하였다.
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q02/webgpt.md

기존 문서는 Hybinette–Fujimoto, Ferenci, Hanai의 DES 재사용 연구, Time Warp, IPA, CRN, IS/DR, ISO 23247과 2026년 순차 이분법 연구를 상세히 다룬다. 이 보고서에서는 그 논의를 다시 요약하는 대신 소프트웨어 증분 계산, 데이터베이스, 반도체 회로 분석, 전력망, 교통 시뮬레이션, 컴퓨터 아키텍처, 제어, 통계·강화학습, 운영 연구와 제조 디지털 트윈의 추가 자료를 우선한다. Deep Research를 사용하지 않았다. 웹 검색으로 원 논문·공식 문서·저자 기관의 연구 기록을 확인했고, 공개 초록까지만 확인할 수 있었던 경우 그 제한을 표시한다. 체계적 문헌고찰의 완전한 수집을 주장하지 않는다.

**결론: 기존 checkpoint/COW/decision-diff를 버릴 이유는 없다. 다만 55개 레버를 전부 동일한 '한 번 분기하고 끝까지 재실행' 문제로 취급하면 인접 분야의 중요한 기술을 놓친다.**

새로 가져올 핵심은 다음 다섯 가지다.

1. 소프트웨어 빌드·회로 분석처럼 **결정 전체가 아니라 결정의 하위 계산을 증분화**하고, 출력이 다시 같아지는 경계에서 전파를 멈춘다. 근거: Acar et al. (2009), Huang et al. (2021), Budiu et al. (2025). https://doi.org/10.1145/1596527.1596530 ; https://doi.org/10.1109/TCAD.2020.3007319 ; https://doi.org/10.1007/s00778-025-00922-y
2. 전력망의 SpecSims처럼 다수의 분기 실행을 **메모리 한도와 실행 시간으로 관리**한다. 전역 분기가 빨리 일어나는 문제는 없어지지 않지만 분기 집합 전체의 비용을 최적화할 수 있다. Yoginath et al. (2024, 2025). https://doi.org/10.23919/ANNSIM61499.2024.10732459 ; https://doi.org/10.1145/3708885
3. 교통 시뮬레이터의 상태 복원 명세와 2025년 PDES 역연산 검증처럼 **상태 복원의 계약 자체를 자동으로 시험**한다. SUMO 공식 문서; Cruz-Camacho & Carothers (2025). https://sumo.dlr.de/docs/Simulation/SaveAndLoad.html ; https://www.informs-sim.org/wsc25papers/inv140.pdf
4. 2026년 에이전트 기반 모델 연구가 제안한 **사건 키 기반 난수**를 검토한다. 같은 seed라는 말과 같은 외생 사건이라는 말을 구분한다. Buffalo, Pearson & Klein (2026, preprint). https://arxiv.org/abs/2603.11084
5. 조기 전역 분기는 정확 재사용의 실패가 아니라 **다중 충실도 실험 설계의 대상**으로 넘긴다. 짧은 실행이나 단순 모델의 결과를 실제 정답처럼 채택하지 않고, 고충실도 짝비교를 적게 사용하면서 기대값·랭킹의 정보량을 높인다. Peherstorfer et al. (2016), Farcaș et al. (2023), Li & Li (2026). https://doi.org/10.1137/15M1046472 ; https://doi.org/10.1016/j.cma.2023.115908 ; https://doi.org/10.1145/3801959

이 다섯 방향은 본 프로젝트에 대한 제안이지, 인바운드 물류에서 이미 검증된 속도 향상을 주장하는 것이 아니다. 프로젝트의 레버 전체 목록과 실제 계측값은 이번 조사에서 검사하지 않았으므로 55개 각각의 확정 분류와 절감률은 not found.

### 0.1. 평가 대상의 세 가지 구분

사용자 제공 조건: Leipzig 판은 30초 틱으로 약 8.6일(내부 프로젝트 브리프의 24,780틱) 실행하며, 다른 판도 동일 계열 물류 모델이다. 재고는 (공장, 품목) 집계량이고, 배치 생산은 복수 부품의 동시 충족을 요구한다. 트럭·도크·운전시간은 공유 제약이다. 현재 장부의 지각 비용은 작지 종료 시점에만 청구된다. 프로젝트 내부 측정값은 공개 실험값으로 취급하지 않는다.

다음 기호를 이 글에서 쓴다.

- H: 실행 종료 틱, t: 틱 또는 그 안의 사건 순서.
- θ: 정책 레버 값, θ₀: 기준값, θ₁: 변경값.
- ξ: 전체 외생 입력 및 난수의 실현값(시드뿐 아니라 배정 규칙 포함).
- Xₜ: 미래 실행을 결정하는 모든 상태, Aₜ: 정책이 반환한 효과(단순히 선택된 차량 ID만이 아님).
- J_H(θ,ξ): 현행 비용 장부, Q_H(θ,ξ): 현행 정시율, B_H: 막힌 작지 집합, V_H: 법규 위반 기록.
- Dᵢ = J_H(θ₁,ξᵢ) − J_H(θ₀,ξᵢ): i번째 짝의 비용 차이(비용 단위). 기대 효과 μ_D = E[Dᵢ].

| 결과 유형 | 실제 보장 | 적합한 용도 |
|---|---|---|
| 경로 동일성(exact) | 고충실도 cold run과 같은 사건 의미·상태·장부 및 제약 판정 | 회귀시험, 공식 판정 |
| 경로 경계(bound) | 특정 비용·제약에 대한 증명된 상한/하한 또는 검증된 안전 범위 | 보수적 조기 탈락, 가능한 경우 증명 |
| 통계적 추정(statistical) | 명시한 모집단에서의 기대값, 추정오차 | 비용 절감 후보 순위 |
| 탐색용 근사(screen) | 일부 입력과 KPI에서 확인된 예측 성능 | 실험 예산 배분 |

정확·통계 구분의 직접 출처(기존 조사에서 사용한 기준 문헌): Hanai et al. (2019), ACM TOMACS, https://doi.org/10.1145/3301499 ; Jiang & Li (2016), ICML, https://proceedings.mlr.press/v48/jiang16.html . 경계와 탐색 분리는 이 보고서의 설계 제안이다.

## 1. 소프트웨어 증분 계산, 데이터베이스, 반도체 설계: 분기 이후에도 동일한 하위 작업을 살린다

### 1.1. Self-adjusting computation: 동적 의존 그래프 + 메모이제이션

Acar, Blelloch, Blume, Harper, Tangwongsan (2009), “An Experimental Analysis of Self-Adjusting Computation”, ACM Transactions on Programming Languages and Systems 32(1), Article 3. https://doi.org/10.1145/1596527.1596530

Acar, Blume, Donham (2013), “A Consistent Semantics of Self-Adjusting Computation”, Journal of Functional Programming 23(3), 249–292. https://doi.org/10.1017/S0956796813000099

**확립된 결과:** 계산 중 만들어진 데이터·제어 의존성을 그래프로 기록하고, 입력이 바뀌면 영향을 받은 계산만 재수행하는 방식이 있다. 단순 함수 반환값 캐시와 달리 재사용된 실행의 내부 의존성도 갱신해야 한다. 위 2013년 논문은 정의된 언어 의미론에서 일관성과 정확성을 증명한다. 2009년 실험은 작은 입력 변경에서 수십~수백 배 규모를 포함한 여러 자릿수의 개선 가능성을 보여 주지만, 모든 계산에서 점근적 개선이 가능한 것은 아니라는 점도 명시한다. 개별 물류 레버와 같은 부하에서의 속도 수치: not found. 출처: 위 두 논문.

이웃 사례를 우리 엔진에 옮기면 한 틱을 거대한 불투명 함수로 보지 않고 다음처럼 분리한다(프로젝트 제안).

- 순수 계산: 후보 운송 경로, 특정 도로의 이동시간, 정적 거리, BOM 요구량, 점수의 개별 항.
- 상태 읽기: 차량별 남은 용량/운전 가능 시간, 도크 가용 구간, 공장별 품목 재고, 작지 대기열.
- 상태 쓰기: 배정 확정, 재고 차감, 예약, 이벤트 생성, 장부 청구.
- 조건부 읽기: 후보 추가/삭제, 빈 후보 집합을 검사하는 연산, 모든 부품 충족 여부, 정렬·최댓값.

이때 다음 조건은 우리 시스템에 대한 충분조건으로 제시한다.

$$
I_v=(\text{code/version},\ \text{arguments},\ \text{read versions},\ \text{ordered dependencies},\ \text{RNG keys})
$$

$$
I_v^{(1)}=I_v^{(0)} \implies F_v(I_v^{(1)})=F_v(I_v^{(0)})
$$

여기서 v는 계산 노드, F_v는 결정론적 순수 계산 또는 완전한 효과가 명세된 작업이다. 정확성은 I_v가 실제 읽는 모든 입력을 포함한다는 전제에 의존한다. 코드·캐시의 숨은 외부 효과가 있으면 조건이 깨진다.

중요한 추가점은 **변경된 입력을 재계산해도 반환된 의미론적 효과가 같으면 그 하류에는 변경을 전달할 필요가 없다는 것**이다. 예를 들어 재고 부족 점수 항의 가중치가 변해도 후보 순위와 예약 효과가 같다면 그 점수 항만 다시 계산하고 나머지 생산·운송 실행을 유지할 수 있다. 단, 해당 점수 자체가 향후 정책 메모리나 KPI에 저장된다면 그 출력은 동일하지 않다.

이 원칙은 동적 증분 계산 및 소프트웨어 빌드 시스템에 대응한다. Mokhov, Mitchell, Peyton Jones (2020), “Build systems à la carte: Theory and practice”, Journal of Functional Programming 30, e11. https://doi.org/10.1017/S0956796820000088 . 빌드에서 소스 변경이 있어도 산출물이 같으면 후속 빌드를 막는 개념을 물류의 의미론적 효과 경계로 전용하는 것은 우리 제안이다. 실제 물류 엔진에 대한 속도 검증: not found.

### 1.2. DBSP(2023~2025): 증분 뷰 유지와 현행 장부

Budiu, Chajed, McSherry, Ryzhyk, Tannen (2024), “DBSP: Incremental Computation on Streams and Its Applications to Databases”, ACM SIGMOD Record 53(1), 87–95. https://doi.org/10.1145/3665252.3665271

Budiu, Ryzhyk, Zellweger, Pfaff, Suresh, Kassing, Gyawali, Budiu, Chajed, McSherry, Tannen (2025), “DBSP: automatic incremental view maintenance for rich query languages”, The VLDB Journal 34, article 39. https://doi.org/10.1007/s00778-025-00922-y ; https://link.springer.com/article/10.1007/s00778-025-00922-y

2025년 논문은 스트림과 차분으로 SQL/Datalog 등의 계산을 증분화할 수 있는 체계를 제시한다. 공개 본문에서 저자들은 입력의 일부 변경만으로도 모든 출력 행이 바뀔 수 있음을 명시한다. 정확한 수학적 증분화와 항상 작은 증분 비용이라는 주장은 다르다. 범용 성능 배수 또는 TAKT에서의 배수: not found.

전용할 수 있는 것은 두 층이다.

(1) 파생 상태/집계: 재고 합계, 후보 차량들의 가용 수량, 도크 예약, 대기열의 집계, 작업 종료 집계. 스냅샷 S_t를 단순히 다시 질의하는 대신 변경분 ΔS_t에 따라 파생값을 갱신한다. 다음 식은 증분 뷰 원리의 표기이다.

$$
\Delta S_t=S_t-S_{t-1},\qquad
\Delta Q_t=Q(S_t)-Q(S_{t-1})
$$

Q는 순서와 삭제를 포함한 입력의 의미가 정의된 질의다. 변화가 있는 행만 전송하되 결과의 삽입/삭제도 표현한다. 증분 구현의 정답은 항상 전체 질의 재계산 결과다.

(2) 장부: 비용 계수가 정책에 전혀 피드백되지 않는 조건에서 충분통계만 보관하고 나중에 재계산한다. 예컨대 비용을

$$
J_H=r_{\rm stop}K_{\rm stop}+r_{\rm late}K_{\rm late}
 +r_{\rm wage}K_{\rm wage}+r_{\rm fuel}K_{\rm fuel}+\cdots
$$

로 쓴다면 K_stop은 재료 부족 정지 틱(필요시 공장별), K_late는 현행 종료 사건에서 수량×지각 틱을 합친 값, K_wage는 임금 대상 차량/운전자 틱, K_fuel은 연료량 등 계수와 곱해 비용이 되는 충분통계다. 개별 요율을 바꾸는 경우 각 계수에 맞는 그룹별 통계를 유지해야 한다. 이 식은 사용자 제시 장부를 선형인 부분에 한해 다시 쓴 제안이다. 운임이 배차 순위 계산에 들어가면 비용 전용 레버가 아니므로 이 shortcut은 적용할 수 없다. 종료하지 않은 작지를 지각 비용에 새로 넣는 것은 장부 정의 변경이지 증분 엔진의 검증이 아니다.

**전용 금지:** DBSP가 SQL을 증분화한다고 해서 피드백이 있는 DES가 그대로 증분화되는 것은 아니다. 현재 재고 변경으로 다음 배차가 바뀌어 미래에 들어올 입력 자체가 달라지는 것은 별도의 상태 전이 문제다. 이전 실행에 존재하지 않았던 신규·취소 사건은 DB의 기존 행 수정으로만 볼 수 없다.

### 1.3. EDA의 증분 정적 타이밍 분석(OpenTimer v2, 2021)

Huang, Guo, Lin, Wong (2021), “OpenTimer v2: A New Parallel Incremental Timing Analysis Engine”, IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems 40(4), 776–789 (2020 online). https://doi.org/10.1109/TCAD.2020.3007319 ; 저자 기관 기록 https://scholars.hkbu.edu.hk/en/publications/opentimer-v2-a-new-parallel-incremental-timing-analysis-engine/ ; 구현 설명 https://taskflow.github.io/taskflow/opentimer.html

회로의 설계 변경 후 타이밍을 반복 질의하는 환경에서 동적 작업 의존성 그래프로 분석을 병렬·증분화한다. 원 논문은 특정 사례에서 기존 증분 엔진 v1보다 v2가 최대 5.33배 빠르다고 보고한다. 이는 full rerun 대비 5.33배가 아니고, 회로 분석 내부 엔진 간 비교다. 해당 논문의 저자 초록과 구현 문서를 근거로 한 수치이며 우리 물류의 예상치가 아니다.

정적 최대 지연 전파의 단순화된 예:

$$
a_v=\max_{u\in pred(v)}(a_u+d_{uv})
$$

a_v: 노드 v의 도착 시간, d_uv: 간선 지연(시간 단위). 어떤 간선 지연이 바뀌어도 최대값이 바뀌지 않으면 그 최대값만 소비하는 다음 노드에는 영향이 없다. 회로의 실제 타이밍 모델은 이 단순 식보다 더 복잡하며 위 식은 본 보고서에서 개념 전용을 위한 예시다.

우리에게 대응되는 계산은 특정 작지의 모든 필수 부품 확보 시점, 생산라인 가용 시점, 도크 예약과 운송 시간이다. **단, 미래 부품 확보 시점을 기준 로그에서 그대로 가져오면 안 된다.** 트럭 재배치가 다른 공장의 확보 시점을 바꾸기 때문이다. 결정 노드의 산출물이 동일할 때만 차분 전파를 차단하고, 공유 자원 예약이 바뀌면 그 자원을 읽는 모든 후보의 의존성이 다시 열려야 한다.

| EDA의 특징 | 우리 쪽으로 옮길 것 | 그대로 옮기면 안 되는 것 |
|---|---|---|
| 타이밍 그래프 | 틱·단계별 의존 그래프 | 순환 피드백이 없는 정적 DAG라고 가정 |
| 증가된 최대값의 전파 | 배차 결정·재고 충분성의 의미 변화 전파 | 값이 같다고 부수 효과까지 같다고 판단 |
| 작업 단위 증분 병렬화 | 순수 점수 계산의 재사용, 여러 레버 계산 배치 | 5.33배를 우리 속도로 간주 |

출처: 위 OpenTimer 문헌. 물류 적용은 제안.

### 1.4. 실질적 우선순위: 전체 DES의 일반 증분화보다 병목 순수 함수

우리 모델에서 전역 레버로 첫 결정이 일찍 달라져도 도로 길이·정적 경로 정보·BOM 구조·기존 정책의 일부 점수 항 계산은 여전히 공통일 수 있다. 예컨대 점수 계산을 a·w 같은 벡터 연산으로 분해할 수 있으면 55개 레버의 같은 기준 입력을 읽는 비용을 공동화한다. 후보 순회 중 신규 후보를 동적으로 찾는 함수는 순수성·입력 완전성을 확인해야 한다.

기존의 Hanai et al. (2019) exact-differential 전체 사건 재처리는 이후 단계로 남겨 둔다. https://doi.org/10.1145/3301499 . EDA/DB/빌드 시스템의 추가 교훈은 전역 상태가 달라져도 순수한 하위 문제는 재사용할 수 있다는 점이다. 재사용의 범위를 줄여 개발 리스크를 낮추는 것을 우선한다.

## 2. 전력망·HPC의 분기 집합 관리: 2024~2025년 실제 새 연구

### 2.1. 2018년 CloneX와 2024년 전력망 DT

Yoginath & Perumalla (2018), “Scalable Cloning on Large-Scale GPU Platforms with Application to Time-Stepped Simulations on Grids”, ACM TOMACS 28(1), Article 5. https://doi.org/10.1145/3158669 ; https://www.ornl.gov/publications/scalable-cloning-on-large-scale-gpu-platforms-with-application-to-time-stepped-simulations-on-grids/

Yoginath, Shukla, Seal, Nutaro (2024), “Simulation Cloning for Digital Twins: A Scalable Approach”, ANNSIM 2024. https://doi.org/10.23919/ANNSIM61499.2024.10732459 ; 공개 논문 https://annsim.org/wp-content/uploads/2024/08/ANNSIM2024_93_Paper.pdf

2018년 CloneX는 동적 분기 트리를 물리적으로 중복 저장·계산하지 않는 GPU 프레임워크다. 1,024 GPU까지의 열확산·산불·전염 모델에서 복제 실행 대비 두 자릿수 자릿값, 즉 100배 초과 속도 향상을 보고한다. 이는 대규모 격자 계산과 많은 시나리오를 포함한 HPC 비교이지 단일 차량 정책 변경의 배수가 아니다. 2024년 연구에서는 실제로 관측된 사건에 맞는 전력망 분기만 새 루트로 삼고 나머지 분기의 자원을 회수하는 rebasing을 통해 제한된 자원으로 미래 분기를 지속한다. 2024년 실험은 6개 CPU 코어까지의 강한 스케일링에서 거의 선형의 병렬 성능을 보고하고, 시뮬레이션 전진 시간이 분기 재정렬·생성 합계보다 두 자릿수 자릿값 규모로 더 크다고 기술한다. 단일 분기 cold run 대비 재사용 속도 배수는 not found. 출처: 위 공개 논문의 §4, §6, 그림 5 및 ORNL 2018 원 논문 기록.

### 2.2. SpecSims(2025): 유한 메모리의 시나리오 트리

Yoginath, Shukla, Nutaro, Seal (2025), “SpecSims: A Scalable Speculative Tree-based Simulation Cloning Framework for Finite Memory Machines”, ACM TOMACS 35(3), Article 23, 1–21. https://doi.org/10.1145/3708885 ; https://impact.ornl.gov/en/publications/specsims-a-scalable-speculative-tree-based-simulation-cloning-fra-2/

2025년 확장 연구는 유한 메모리 제약에서 지수적으로 증가하는 분기 캠페인을 실행하는 방법을 이론 분석하고, 공유 메모리에서 열확산과 연쇄 변압기 장애 전력망 예제로 성능을 평가한다. 이는 최근의 직접적인 시뮬레이션 클로닝 발전이다. 이번 검색에서는 저자 기관의 논문 초록·서지와 2024년 선행 원문을 확인했으나 2025년 본문의 상세 수치에 접근하지 못했다. 따라서 2025년 구체적 speed-up, 최대 동시 clone 수, 우리 규모에서의 메모리 절감: not found.

**우리 적용:** 이번 문제는 단일 레버를 평가하는 것이 출발점이지만 실제로는 55개 레버 × 여러 후보값 × 여러 시드 × 여러 판을 평가하는 캠페인이다. 한 시드에서 후보의 정책 효과가 같을 때 한 그룹으로 유지하고, 달라질 때 분기하는 방식이 더 직접적인 전용이다. 여기서 정책 효과 동등성은 모든 미래 상태 변화·난수 소비·즉시 장부 효과에 대한 동등성을 말한다.

가령 K개 후보를 각 독립적으로 실행할 때와 그룹화할 때의 실행비용은 다음과 같이 회계할 수 있다(본 보고서의 제안).

$$
W_{\rm separate}=\sum_{j=1}^K W_j,\qquad
W_{\rm tree}=\sum_{e\in \mathcal T}c_e+W_{\rm manage}
$$

트리의 공유 간선 e에 대해 c_e는 실행 CPU 시간, W_manage는 그룹 검사·저장·회수 비용이다. 실제 비용 비교는 같은 작업·같은 자원에서 한다.

$$
M_{\rm base}+\sum_{b\in active}M_{{\rm dirty},b}+M_{\rm cache}\le M_{\rm cap}
$$

M은 bytes. 임계 메모리에 접근하면 덜 유망하거나 비용상 불리한 분기를 종료할 수 있지만, 종료한 분기의 H 시점 정책 평가는 미완료로 표시해야 한다. 다시 평가할 필요가 있으면 마지막 안전 체크포인트 또는 cold run으로 보낸다.

**전용 금지:** 전력망에서 실제로 관측된 장애와 다른 분기를 삭제하는 운영 DT와 달리, 우리의 반사실 실험에서는 다른 분기가 바로 평가 대상이다. 기준판과 다르다는 이유로 삭제할 수 없다. 안전·비용의 증명된 경계나 탐색 전용 중단 규칙이 필요하다. SpecSims도 모든 조기 전역 분기의 계산 공유를 보장하지 않는다.

### 2.3. 대표 구간 샘플링: CPU 아키텍처의 LoopPoint(2026)

Sabu, Qiu, Patil, Liu, Heirman, Lowe-Power, Carlson (2026), “Accelerating the Simulation of Parallel Workloads using Loop-Bounded Checkpoints”, ACM Transactions on Architecture and Code Optimization 23(1), Article 37. https://doi.org/10.1145/3799430

컴퓨터 아키텍처에서 전체 워크로드를 정밀 시뮬레이션하는 대신 반복 구간을 군집화하고 체크포인트에서 대표 구간만 상세 실행한 뒤 전체 성능을 복원한다. 논문이 제공하는 결과는 SPEC CPU2017 train 입력에서 최대 801배 병렬 속도 향상과 절대 기하평균 샘플링 오차 1.48%, ref 입력의 최대 31,253배는 추정치다. 동일 논문의 train 입력 기하평균 직렬 속도 향상 8.74배와 병렬 125.64배는 병렬성의 효과와 작업량 감소를 구별하는 데 유용하다. 출처: 논문 공개 검색 본문 §7.2 및 초록. 직접 DOI 재열기는 403으로 실패했으므로 그림별 추가 수치 검증은 하지 않았다.

**우리 적용:** 평상시/도크 혼잡/부품 고갈 직전/교대·휴식 경계/납기 직전 등의 대표 상태를 기준판에서 뽑아 레버를 먼저 시험할 수 있다. 다만 전체 작지 지각 비용은 종료 여부와 종료 시점에 의존하고 OTIF와 막힌 작지는 사건 순서에 따라 불연속적이다. 서로 떨어진 구간의 결과를 가중합한 값이 정확한 8.6일 결과라고 할 수 없다. 구간 샘플링은 후보 순위·위험 발견용으로만 쓰고, 최종 판정은 H까지 실행한다. 장기간 물류 trajectory의 유효한 대표구간 개수·허용 오차·속도: not found.

## 3. Time Warp의 상태 저장을 더 안전하게: 교통·운영체제·FMI·HPC 검증

### 3.1. Time Warp 원리 및 역연산

Jefferson (1985), “Virtual Time”, ACM TOPLAS 7(3), 404–425. https://doi.org/10.1145/3916.3988 (기존 조사 원전).

Schordan, Oppelstrup, Thomsen, Glück (2020), “Reversible Languages and Incremental State Saving in Optimistic Parallel Discrete Event Simulation”, Springer LNCS 장. https://doi.org/10.1007/978-3-030-47361-7_9

ROSS 공식 문서: https://ross-org.github.io/ROSS-docs/docs/html/

Time Warp의 낙관 실행에서는 과거 타임스탬프 메시지가 도착하면 뒤늦게 계산한 사건을 되돌리고, 잘못 보낸 효과를 취소하고 재실행한다. ROSS는 전체 상태 복사 대신 가능한 역연산(reverse computation)을 사용한다. 위 2020년 연구는 역연산과 증분 상태 저장을 비교하기 위해 산술 대 메모리 작업 비율을 조절할 수 있는 벤치마크를 설계했다.

우리에게 필요한 것은 Time Warp의 분산 스케줄러 전체가 아니라 reversible/undo의 상태 계약이다.

$$
U_e(F_e(x),\ell_e)=x
$$

F_e는 사건 e의 전진 함수, ℓ_e는 되돌림에 필요한 정보(삭제한 큐 원소, 이전 플래그, 원래 타임스탬프, 이전 RNG 상태 등), U_e는 역함수다. 완전한 전진 상태 x가 복원되어야 하며 event queue에서 생성한 사건 제거, 취소한 사건 부활도 포함된다. 부동소수점 덧셈을 단순 뺄셈으로 뒤집는 것은 원래 비트 패턴 복원을 보장하지 않으므로 정확 복원이 필요하면 이전 값을 저장하는 편이 안전하다(본 보고서의 설계 조건).

우리처럼 순차 30초 틱 경계에서 이미 상태를 저장하는 시스템에서 역연산으로 전면 전환해야 한다는 증거는 없다. 저장량이 크고 사건당 변경량이 작을 때 먼저 undo journal 또는 copy-on-write의 실제 dirty bytes를 측정한다. 현재 엔진에서의 reverse computation 대비 COW 배수: not found.

### 3.2. 2025년 검증 연구: 한 번의 사건으로 버그를 검출

Cruz-Camacho & Carothers (2025), “The Needle in the One-Billion Event-Haystack: A Deep-Copy Approach for Checking Reverse Handlers in Parallel Discrete Event Simulation”, Winter Simulation Conference 2025, pp. 2087 ff. https://www.informs-sim.org/wsc25papers/inv140.pdf

원문 §2의 방법은 사건 전후 LP 상태를 깊은 복사하고, 역연산이 원래 상태를 복원하는지, 다시 정방향 계산하면 원래 사후 상태로 돌아오는지를 각각 시험한다. ROSS 기반 CODES 네트워크 모델에서 약 10억 사건을 처리해야 드러났을 미세한 오류를 찾아냈다고 보고한다. 이는 검출 난이도의 수치이지 10억 배 성능 향상이 아니다. 우리에서의 검출율/속도: not found.

우리의 자동화 테스트 제안:

1. 실행 직전의 직렬화된 논리 상태 x와 난수·큐·순서 키·집계를 독립적으로 저장.
2. 사건/틱을 한 번 진행하여 y를 저장.
3. COW rollback 또는 restore로 x를 복원하고 정규화 상태를 필드 단위로 비교.
4. 동일 입력으로 다시 실행하여 y와 비교.
5. 기존 부모 상태의 불변성, 자식 분기의 누출 여부를 교차 비교.
6. 취소 사건, 트럭 재배정, 동시 도크 점유, 운전시간 경계, 끝 틱 작지 종료, 난수 소비 변화 등 고위험 사례를 생성.

$$
\operatorname{canon}(\operatorname{restore}(\operatorname{save}(x)))=
\operatorname{canon}(x)
$$

$$
\operatorname{canon}(F(\operatorname{restore}(\operatorname{save}(x)),\xi))=
\operatorname{canon}(F(x,\xi))
$$

canon은 프로세스 포인터 주소 등 비의미적 요소만 제거하고 실제 상태와 순서를 보존하는 정규화다. 해시는 빠른 불일치 검출용이고, 해시만 같다는 사실은 완전한 수학적 동등성 증명이 아니므로 엄격한 시험에서는 정규화 필드 비교를 수행한다.

### 3.3. SUMO 교통 시뮬레이터 공식 문서의 교훈

DLR/Eclipse SUMO, “SaveAndLoad” (문서 편집 2025-07-17) https://sumo.dlr.de/docs/Simulation/SaveAndLoad.html ; “Randomness” https://sumo.dlr.de/docs/Simulation/Randomness.html ; “Change Simulation State” https://sumo.sourceforge.net/docs/TraCI/Change_Simulation_State.html

SUMO는 상태 저장·복원, 일정 간격 자동 체크포인트, TraCI의 빠른 상태 로드를 지원한다. 그러나 공식 문서는 RNG 상태가 기본적으로 저장되지 않고, 명시적 옵션으로 저장해야 한다고 설명한다(추가 상태 약 500 KB, 플랫폼 의존). 일부 차선 변경/추종 모델의 내부 상태, 주차장 내 정확 위치, 흐름·아직 출발하지 않은 차량 등도 복원에 관련된 제한이 명시되어 있다. 네트워크를 다시 로딩하지 않는 TraCI의 빠른 로드가 더 빠를 수 있다는 정성 설명은 있으나 일반 수치 배수: not found.

따라서 '차량과 재고가 다 복원된다'라는 검증으로는 부족하다. 우리 엔진의 restore manifest를 아래처럼 작성할 것을 권한다.

| 경계 | 저장·복원 대상 예시 |
|---|---|
| 물류 | 차량 위치·노선·상차·운행/휴식 상태·예약, 운전자 누적시간 |
| 공장 | 모든 품목 재고, 배치 진행, 라인 상태, 작지와 마감 시간 |
| 시간 | 틱, 틱 내 단계와 동시 사건 순서, 예약된 미래 사건 |
| 정책 | 순위 캐시, 누적 점수, 재계획 타이머, 정책 기억 |
| 외생 입력 | 미발생 수요, 교통·고장 난수, 스트림 및 카운터 |
| 장부 | 정지 누적, 닫힌 작지 지각 청구, 정시율 분자/분모 및 법규·막힘 기록 |

이 표는 SUMO에서 확인한 누락의 종류를 우리 도메인에 맞게 확장한 제안이다. 프로젝트의 실제 필드 포함 여부는 not found.

### 3.4. OS 수준 COW와 FMI 상태 계약

Linux fork(2) 공식 매뉴얼: https://www.man7.org/linux/man-pages/man2/fork.2.html . Linux의 프로세스 복제는 COW 메모리 페이지를 사용하지만 파일 디스크립터가 가리키는 열린 파일의 오프셋 등은 부모와 공유되고, 다중 스레드 fork에는 별도의 제약이 있다. 메모리가 공유되지 않는다는 것과 모든 외부 효과가 격리된다는 것은 다른 주장이다. 특히 Node/JS 기반의 엔진에 POSIX fork의 안전성을 곧장 일반화할 수 없다. 애플리케이션 COW 구현을 유지하고 로그·외부 DB·I/O를 분기별 격리하는 것이 현실적인 첫 단계다. OS COW를 우리 엔진에 넣었을 때의 수치: not found.

Modelica Association Project FMI (2022-05-10), Functional Mock-up Interface 3.0, §2.2.7.4, §2.4.2, §4.1.3. https://fmi-standard.org/docs/3.0/

FMI 3.0은 모델 상태 get/set, 상태 직렬화, 해당 기능을 지원한다는 capability flag(canGetAndSetFMUState, canSerializeFMUState), event mode, early return 등을 구분한다. 모든 FMU가 상태 저장을 제공하는 것은 아니다. 이 명세가 주는 교훈은 각 모듈의 기능을 선언하고 지원하지 않으면 상위 엔진이 보수적 경로를 택하도록 하는 것이다.

우리 제안: 트럭/생산/장부/정책/난수 모듈별로 supportsSnapshot, supportsRestore, supportsDeterministicReplay, supportsDeltaUndo와 상태 버전을 선언한다. 이 플래그는 테스트 결과와 연결되어야 한다. 공통 물리 엔진과도 같은 계약 구조를 사용할 수 있지만 DES와 FMI의 수치적 상태 동일성 의미는 별도로 정의한다. FMI 명세는 특정 물류 레버에서의 speed-up을 보고하지 않는다(not found).

### 3.5. 체크포인트 저장 간격을 레버 분포에 맞추는 단순 모델

다음은 출처의 수치를 가져온 것이 아니라 위 상태 저장 기법에서 유도한 자체 비용모델이다.

H틱, 일정한 체크포인트 간격 k틱, 체크포인트당 저장 비용 c_s[초], 틱당 재생 c_t[초/틱], 동일 기준판으로 평가할 M개 분기, 최초 효과 위치가 k 구간 안에 균일하다고 가정한다. 분기점 바로 이전 체크포인트까지의 추가 재생 기대값은 근사적으로 k/2틱이다. 그러면 k에 따른 부가 비용은

$$
C(k)\approx (H/k)c_s+M c_t k/2,\qquad
k^*=\sqrt{\frac{2Hc_s}{M c_t}} .
$$

끝단·정수 틱·메모리 제한과 restore 비용은 따로 포함해야 한다. 최초 효과 위치가 균일하지 않다면 경험적 분포에 따라 체크포인트를 배치한다. 이 모델의 입력값은 내부 프로파일이 필요하다. 24,780틱 판의 최적 k 또는 보편 간격: not found. Time Warp 배경: https://doi.org/10.1145/3916.3988 ; https://doi.org/10.1007/978-3-030-47361-7_9

## 4. 제어·통계·에이전트 모델의 분기 감지와 경계

### 4.1. 제어의 guard margin을 레버별 무변경 증명에 활용

이 절의 다음 식과 알고리즘은 본 프로젝트의 수학적 제안이다. 인접한 하이브리드 시스템 문헌의 표준 참고: Kong, Payne, Zhu, Johnson (2024), “Saltation Matrices: The Essential Tool for Linearizing Hybrid Dynamical Systems”, Proceedings of the IEEE 112(6), 585–608. https://doi.org/10.1109/JPROC.2024.3440211

연속-이산 혼합 동역학에서는 이산 사건 전후의 변화가 중요하다. saltation matrix는 특정 횡단 조건에서 사건 직전의 작은 상태 편차가 사건 직후에 어떻게 전달되는지 선형화하는 도구다. 연속 모드의 선형화가 정확한 비선형 유한 변경 경로를 보장하지 않는다. 특히 우리의 정수 재고, 차량 배정과 동시 틱 사건에는 사건 순서가 고정된 매끄러운 연속 시스템 전제를 곧장 적용할 수 없다.

대신 결정 경계를 정밀하게 분석한다. 기준 상태 s에서 후보 j의 점수 S_j(θ;s)를 최대화하고, 기준 승자 i와 경쟁자 j 사이의 마진을

$$
m_{ij}(s)=S_i(\theta_0;s)-S_j(\theta_0;s)
$$

로 정의한다(점수 단위). 구간 |δ|≤ε에서 두 점수 차의 레버에 대한 Lipschitz 상한 L_ij가 증명되었다면

$$
m_{ij}(s)>L_{ij}\epsilon \quad\forall j\ne i
$$

일 때 승자가 유지된다. θ의 단위는 레버 자체 단위, L_ij는 점수/레버 단위다. 후보 집합과 feasibility, 동률 처리, 정책 내부 상태와 다른 직접 효과의 불변성을 별도로 확인해야 한다.

특히 점수가 레버에 선형인 경우

$$
S_j(\theta_0+\delta;s)=S_j(\theta_0;s)+b_j(s)\delta
$$

이므로 정확 조건은

$$
m_{ij}(s)+(b_i(s)-b_j(s))\delta>0
$$

이다(동점은 기존 tie-break 규칙에 따라 별도 처리). 각 j의 선형 부등식의 교집합을 모든 기준 의사결정에 걸쳐 구하면 여러 후보값을 반복 실행하지 않고 **기준 경로가 유효한 정책값 구간**을 계산할 수 있다. 첫 번째 기준 마진을 깨뜨리는 값을 그 상태에서 발견한다. 최종 no-diff 인증은 전 구간 동안 점수 이외의 모든 효과가 동일하다는 전제에서 틱별 귀납으로 성립한다.

예시: 보충 점수의 단일 가중치, 특정 후보의 정지 위험 점수 항, 순위 계산의 거리 항. 단, 가중치 변경으로 해당 점수 기록이 다음 정책의 적응 메모리를 바꾸거나 후보 생성 자체에 영향을 주면 이 구간 증명은 불충분하다.

임의 레버에서 L_ij를 관측된 기울기로 추정하는 것은 증명이 아니다. 관측 최대 기울기, 신경망의 예측 오차 등은 screen으로만 표시한다. 우리 실제 마진 분포·구간 너비·절약 배수: not found.

### 4.2. 근사적인 분기 크기 경계와 정확한 분리

다음은 조건부 경계의 자체 유도이며 일반 DES에 자동 적용되는 보장으로 오해하지 않는다. 동일 ξ를 쓰는 두 상태에 대해 검증된 비음수 상수 L_t, B_t가 있어

$$
d(X'_{t+1},X_{t+1})\le L_t d(X'_t,X_t)+B_t|\delta|
$$

라면 d(X'_0,X_0)=0에서

$$
d(X'_t,X_t)\le |\delta|\sum_{k=0}^{t-1} B_k\prod_{j=k+1}^{t-1}L_j
$$

가 된다. d는 정규화 상태 거리, B는 거리/레버 단위, L은 무차원이다. 이때 비용의 거리 Lipschitz 상수까지 증명되면 비용 상한으로 전파할 수 있다. 이 식은 귀납으로 성립한다. 그러나 트럭 배차가 바뀌는 argmax, 품목 부족 임계점, 종료시만 부과되는 지각 비용에는 유용한 작은 L이 존재한다는 증거가 없다. 혼합 시스템 참고: https://doi.org/10.1109/JPROC.2024.3440211 .

따라서 실제 적용 순서는 정확한 guard 판정, 위반 시 실제 분기, 이후 독립 계산에 한해 영향 범위 추적이다. 거리나 상태 해시 유사성만으로 재합류시키지 않는다. 재합류에 필요한 조건은 미래 상태의 의미론적 동일성 및 외생 입력 커서 동일성이다. 누적 비용은 두 팔에서 별도 유지한다.

### 4.3. 2021년 동시 사건 순서 연구

McGlohon & Carothers (2021), “Toward Unbiased Deterministic Total Orderings of Parallel Simulations with Simultaneous Events”, Winter Simulation Conference. https://www.informs-sim.org/wsc21papers/005.pdf

동일 시각에 발생하는 비가환 사건을 어떻게 재현 가능하게 처리할지 다루고, rollback-safe tie-break 난수 기반 순서법을 제안한다. 30초 틱 기반 모델에서는 같은 틱에 여러 차량 도착, 부품 입고, 도크 배정, 생산 소비가 겹칠 수 있다. 틱 번호만 같고 틱 내 순서가 달라지면 상태와 장부가 달라질 수 있다.

우리 권고: 기존 phase 순서와 tie-break를 먼저 명세하고 고정한다. 정책이 바뀌었을 때 신규 사건이 어느 순서로 삽입되는지까지 재현해야 한다. 공정성을 이유로 기존 tie-break를 바꾸는 것은 별도 모델 변경이며 현재 엔진의 정확 재사용 검증과 동시에 하지 않는다. 연구의 물류에 해당하는 speed-up: not found.

### 4.4. StochasticAD(2022): 확률적 불연속성의 기대값 미분

Arya, Schauer, Schäfer, Rackauckas (2022), “Automatic Differentiation of Programs with Discrete Randomness”, NeurIPS 35. https://papers.neurips.cc/paper_files/paper/2022/hash/43d8e5fc816c692f342493331d5e98fc-Abstract-Conference.html ; https://arxiv.org/abs/2210.08572 ; 구현 https://github.com/gaurav-arya/StochasticAD.jl

기존 AD가 동전 던지기처럼 이산 난수를 포함한 프로그램에서 매끄러운 경로 미분을 수행하기 어려운 점을 해결하기 위해 재매개화 기반의 불편 기대값 미분 추정 방법을 개발했다. 이산 Markov chain, 에이전트 기반 예제, particle filter에 적용했다. 이 접근은 표준 IPA의 적용 한계를 넘어설 수 있는 인접 연구이지만 모든 결정론적 물류 정책의 이산 argmax를 임의로 미분한다는 뜻은 아니다.

이 방법의 필요성을 설명하는 자체 예시: U~Uniform(0,1), Z(p)=1{U<p}이면 E[Z(p)]=p이고 dE[Z]/dp=1이다. 그러나 고정 U에서 Z(p)는 거의 모든 p에서 경로 미분이 0이다. 즉

$$
\frac{d}{dp}E[Z(p)]\ne E[\partial_p Z(p)]
$$

일 수 있다. 무변경으로 인증된 한 시드가 전체 확률적 정책의 무효성을 뜻하지 않는다는 점을 보여준다.

우리에게 적합한 후보는 외생 고장률, 임의 수요 확률, 탐색 확률처럼 확률 분포를 부드럽게 매개화하는 레버다. 배차 알고리즘이 어떤 트럭을 고르느냐는 불연속 결정이므로 무조건 StochasticAD로 바꾸지 않는다. 이 결과는 기대값 미분 추정이고 H 전체 경로의 동일성을 보장하지 않는다. TS 물류 엔진에 대한 성능·정확성 비교: not found.

### 4.5. CRN과 2026년 사건 키 기반 난수

Buffalo, Pearson, Klein (2026-03), “Realizing Common Random Numbers: Event-Keyed Hashing for Causally Valid Stochastic Models”, arXiv preprint. https://arxiv.org/abs/2603.11084

이는 2026년 사전 공개 연구로서 동료심사 확정 결과로 표시하지 않는다. 연구는 같은 master seed를 가진 stateful PRNG라도 분기 후 draw index가 변하면 다른 외생 사건에 난수가 배정되는 문제를 분석하고, counter-based RNG와 사건 식별자를 결합하는 방법을 제안한다. 저자들의 강한 인과적 해석은 해당 모델링 전제 안에서 읽어야 한다. 기존 CRN 이론과 구분한다. 기존 기준: Glasserman & Yao (1992), Management Science, https://doi.org/10.1287/mnsc.38.6.884 .

우리의 구체적 제안:

$$
u_e=\operatorname{U01}(\operatorname{CBRNG}(seed,\operatorname{encode}(source,entity,occurrence,draw)))
$$

U01은 균등분포 변환, source는 외생 원천, entity는 안정된 ID, occurrence는 물리적으로 정의된 사건 발생 식별자, draw는 그 사건 내부 추출 순번이다. 예를 들어 계획 수요의 작지 ID나 고정 시간대 교통 충격의 식별자는 정책 팔에 따라 변하지 않는 의미로 정의할 수 있다. 반면 '전체에서 n번째 트럭 출발'은 다른 배차에서 n의 의미가 달라질 수 있다.

- 키는 단순 호출 순서나 메모리 주소에 기대지 않는다.
- 새로 생긴 사건과 공통 사건을 구별한다. 정책이 다른 두 경로의 임의 사건을 억지로 같은 키로 묶지 않는다.
- 기존 RNG와 변경 RNG의 cold baseline은 서로 다른 실험 체계로 버전 관리한다.
- 정책이 바꾼 샘플 분포는 원래 의도한 주변분포를 유지하도록 분포 변환을 정의한다.
- 난수 키를 바꾼 뒤 독립 검증을 통해 난수 배정, 충돌, 주변분포, 재현성, 짝분산을 측정한다.

CRN 분산은

$$
\mathrm{Var}(D)=\mathrm{Var}(J_1)+\mathrm{Var}(J_0)-2\mathrm{Cov}(J_1,J_0)
$$

이므로 사건 의미를 맞췄다고 항상 분산이 작아진다는 보장은 없다. 실측해야 한다. 출처: Glasserman & Yao (1992), 위 2026 preprint 및 SUMO의 분리 스트림 구현 https://sumo.dlr.de/docs/Simulation/Randomness.html .

기존 순차 RNG 기준의 exact와 새 키 RNG 기준의 exact를 혼합해서는 안 된다. 사건 키 기반 RNG의 우리 판에서의 실행 시간·분산 감소 배수: not found.

### 4.6. 궤적 분할의 두 가지 목적

희귀 사건 trajectory splitting의 전형적인 목적은 낮은 확률의 목표 사건을 효율적으로 추정하는 것이다. 기존 보고서의 L'Ecuyer, Demers, Tuffin (2006), WSC 참고: https://doi.org/10.1109/WSC.2006.323046 . 이에 비해 2024~2025년 SpecSims의 분기 트리는 후보 시나리오 실행을 효율적으로 유지하는 목적이다. https://doi.org/10.1145/3708885 .

우리 시스템의 정확한 55개 레버 비교에서는 위험 이벤트를 발견한 seed를 임의 복제하여 일반 paired seed와 동일 가중치로 집계해서는 안 된다. 별도의 희귀 사건 실험에서는 가중치가 보존되어야 한다. 간단한 조건부 분할의 표기:

$$
P(E_L)=P(E_1)\prod_{\ell=2}^{L}P(E_\ell\mid E_{\ell-1}),\quad E_L\subseteq\cdots\subseteq E_1.
$$

이는 사건 확률의 항등식이며 독립 분기나 특정 알고리즘의 분산 보장을 뜻하지 않는다. 사고·법규·막힌 작지의 위험 경로 탐색에 별도 활용할 수 있으나 일반 비용/정시율 효과의 unbiased 추정과는 다른 추정량이다. 자동차 인바운드 판의 희귀 사건 분할 성능 수치: not found.

## 5. 경제학·강화학습의 반사실 정책 평가: 장기·지원집합·식별의 최근 진전

### 5.1. IS/DR의 한계에 대한 새 해법: Double Reinforcement Learning (2022)

Kallus & Uehara (2022), “Efficiently Breaking the Curse of Horizon in Off-Policy Evaluation with Double Reinforcement Learning”, Operations Research 70(6), 3282–3302. https://doi.org/10.1287/opre.2021.2249

Kallus & Uehara (2020), “Double Reinforcement Learning for Efficient Off-Policy Evaluation in Markov Decision Processes”, JMLR 21(167), 1–63. https://jmlr.org/papers/v21/19-827.html

일반 IS의 경로 가중치는 행동확률 비율의 곱이다. 기존 보고서에 이미 IS/DR 원식이 있으므로 이 절에서는 차이를 강조한다. 2022년 연구는 시간 불변 Markov 구조를 활용해 장기/무한 지평에서의 효율 한계를 분석하고 정상 상태 밀도비와 Q함수를 함께 추정하는 방법을 제시한다. 시간에 따라 달라지는 과정의 경우 목표 정책과 로그 정책이 가깝지 않으면 장기 OPE가 어려움을 보여준다. 2020년 연구는 Markov 조건을 이용한 교차적합 밀도비·Q 추정의 효율성과 이중 강건성을 분석한다.

우리 표기로 유한 지평 Markov 모형에서 시각 t의 주변 점유 밀도비는

$$
w_t(s,a)=\frac{d_t^\pi(s,a)}{d_t^\mu(s,a)}
$$

이고, d_t는 해당 시각 상태-행동 분포다. 환경 전이와 보상이 정책 외의 조건에서 동일하고, 분모 지원집합이 충분하고, 필요한 적분 가능성이 있다면

$$
E_\pi\left[\sum_{t=0}^{H-1}r_t\right]
=\sum_{t=0}^{H-1}E_\mu[w_t(S_t,A_t)r_t]
$$

이다. 이는 주변 밀도비에 대한 항등식으로 DRL 전체 추정식은 아니다. Q함수는 상태·행동에서 이후의 기대 누적 보상을 의미한다. 현행 비용을 평가하려면 r_t를 해당 비용 기여로 두고 종료 시 지각 청구도 보상에 포함한다.

**우리에서의 실패 조건:** 유한 지평, 날짜·수요·운전자 휴식·납기·종료 효과가 있는 시스템을 시간 불변 정상 과정으로 간주할 수 없다. 상태에 시간과 전체 정책 기억을 넣어 Markov 표현을 만들 수는 있으나 이것만으로 정상 상태의 효율 결과를 가져오는 것은 아니다. 결정론적 로그 정책이 택하지 않은 차량/투어의 밀도비는 데이터로 식별되지 않는다. 높은 차원의 전체 네트워크 상태에서 필요한 밀도비 학습 자체가 어려울 수 있다. 공개 자동차 인바운드 실험에서의 표본 효율 또는 실행 속도: not found.

### 5.2. No-overlap의 부분 식별(2024)

Khan, Saveski, Ugander (2024), “Off-policy Evaluation Beyond Overlap: Sharp Partial Identification Under Smoothness”, ICML 2024, PMLR 235, 23734–23757. https://proceedings.mlr.press/v235/khan24b.html

행동 정책과 목표 정책이 겹치지 않는 구간에서도 조건부 평균 결과에 Lipschitz 매끄러움을 가정하면 목표 가치의 날카로운 부분 식별 경계를 구하는 연구다. 즉 추정할 수 없었던 값을 '정확한 하나의 수'로 복원하는 것이 아니라 정당화 가능한 범위로 제한한다. 저자들은 선형계획과 준합성 사례를 제시한다. 동일한 경계가 전체 동적 물류 문제에서 유효하다고 증명된 것은 아니다.

단순화된 한 단계 예시(본 보고서의 유도): 특정 행동 a에 대한 평균 손실 m(x,a)의 Lipschitz 상수 L과 거리 d가 알려지고, 관측점 x_i에서 m_i=m(x_i,a)가 알려졌다면

$$
\max_i(m_i-Ld(x,x_i))\le m(x,a)\le\min_i(m_i+Ld(x,x_i)).
$$

손실 범위가 [l,u]라면 이 범위와 교집합을 취한다. 실제 데이터에서는 m_i 자체가 추정량이므로 표본 오차도 고려한다. L의 단위는 손실/거리, m은 비용 단위 또는 확률. 위 수식은 논문의 전체 OPE 경계 구현이 아니라 Lipschitz 아이디어의 간단한 예다.

우리의 정시율·재고 임계점·법규 같은 비연속성에 Lipschitz 조건을 손쉽게 부여할 수 없다. 지원이 완전히 없으면 기존 로그의 유사한 상태·행동을 찾았다는 이유만으로 그 이후 전체 결과를 확정하지 않는다. 해당 경계를 쓸 수 있는 도메인과 L의 독립 검증, 연쇄 행동으로의 확장 근거: not found.

### 5.3. 로그에서 추정할 수 있는지 진단하는 지표

다음은 실험 진단의 제안이며 유효 표본수만 높으면 정확하다는 규칙은 아니다.

$$
ESS=\frac{(\sum_i W_i)^2}{\sum_i W_i^2}
$$

W_i는 비음수 trajectory 또는 적절한 시각별 중요도 가중치다. ESS는 표본 단위의 근사적 가중치 집중 진단이다. 가중치가 모두 0이거나 분모가 정의되지 않으면 사용할 수 없다. 이 식을 여기서는 단순 가중치 집중 지표로 사용한다. OPE의 장기 구조 참고: https://doi.org/10.1287/opre.2021.2249 . 효과 추정 불확실성은 별도 추정하며 ESS 임계값을 문헌에서 그대로 정하지 않는다.

로그 필수 항목: 기준·목표 정책 버전, 상태와 후보 집합, 각 행동의 logging propensity, 실제 행동, 보상과 다음 상태, 장기 경로, 판 및 seed. 행동이 결정론적이면 선택한 후보 확률 1, 다른 후보는 0이다. DR 모델을 추가해도 관측되지 않은 대안 행동의 반사실이 비모수적으로 식별되는 것은 아니다. 출처: 위 DRL 및 Khan 연구와 기존 Jiang & Li https://proceedings.mlr.press/v48/jiang16.html .

탐색 로그를 만들 경우 현재 판정용 기준 정책을 임의로 랜덤화하지 않는다. 별도 실험에서 안전한 후보 집합 안에서 제한된 랜덤 정책으로 실행하고 확률을 기록할 수 있다. 판정 계약의 법규·막힘 조건은 고충실도 실행으로 직접 확인한다.

### 5.4. 소매·약국 재고: 정책 평가와 정책 학습을 혼동하지 않는다

Ren, Bidkhori, Shen (2024), “Data-driven inventory policy: Learning from sequentially observed non-stationary data”, Omega 123, 102942. https://doi.org/10.1016/j.omega.2023.102942

Schmidt & Pibernik (2025), “Data-driven inventory control for large product portfolios: A practical application of prescriptive analytics”, European Journal of Operational Research 322(1), 254–269. https://doi.org/10.1016/j.ejor.2024.10.012

소매의 시간 변화 수요를 학습해 정책을 구하는 연구와 약국의 대규모 품목에 대해 weighted SAA 및 품목 간 학습을 적용하는 연구다. 이는 수요 구조 또는 품목 간 정보 공유의 이점을 보여주는 관련 사례이지, 이미 실행된 물류 경로에서 임의 정책의 정확한 결과를 얻는 기술은 아니다. 외생 수요·공급의 예측 모델이 필요하면 참고하되 해당 모델의 오차를 고충실도 DES에서 별도 검증한다.

단일 단계 재고 회계 예를 들어 외생 수요 D_t와 확정된 입고 q_t가 독립적으로 주어지고 backorder를 음의 재고로 표현할 때 I_{t+1}=I_t+q_t-D_t로 계산할 수 있다. 이 식은 설명용 자체 모형이다. 하지만 우리 q_t는 공용 차량·도크와 정책에 의해 결정되고 D_t 중 실제 소비 또한 모든 부품의 가용성에 좌우된다. 기준판의 실제 입고·소비를 외생 자료로 재사용하면 반사실 정책의 효과를 차단해 버린다.

자동차 인바운드, 다중 자원 queueing, 물류 배차의 결정론적 로그만으로 모든 제약과 H 시점 결과를 정확히 대체한 OPE 사례: not found. 기존 보고서가 제시한 2026 배달 배차 연구를 이 보고서에서는 반복 인용하지 않는다. 위 자료들은 직접적인 OPE 사례가 아니라 인접 재고 정책 학습 사례라는 제한이 있다.

## 6. 운영 연구·다중 충실도: 전역 레버를 어떻게 경제적으로 탐색할까

### 6.1. 저충실도 결과를 편향 보정용 control variate로 쓰기

Peherstorfer, Willcox, Gunzburger (2016), “Optimal Model Management for Multifidelity Monte Carlo Estimation”, SIAM Journal on Scientific Computing 38(5), A3163–A3194. https://doi.org/10.1137/15M1046472

Farcaș, Peherstorfer, Neckel, Jenko, Bungartz (2023), “Context-aware learning of hierarchies of low-fidelity models for multi-fidelity uncertainty quantification”, Computer Methods in Applied Mechanics and Engineering 406, 115908. https://doi.org/10.1016/j.cma.2023.115908

2016년 원전은 저충실도 모델과 고충실도 모델의 비용·상관을 이용해 표본 배분을 최적화하며, 저충실도 모델을 실제 정답으로 교체하지 않고 고충실도 모델 평균의 불편 추정을 구성한다. 일부 수치 실험에서 여러 자릿수 규모의 가속을 보고한다. 2023년 연구는 저충실도 모델을 학습시키는 비용과 샘플링 비용을 함께 고려한다. 2023년 연구의 구체적 물류 전용 배수 및 우리 비용 장부의 상관: not found.

이 접근이 기존 단순 metamodel 선별보다 중요한 이유는 저충실도가 체계적으로 편향되어도 두 수준의 차이를 이용하여 기대값 추정에 기여할 수 있기 때문이다.

우리 제안: D_H(ξ)는 전체 현행 장부의 짝차이, D_L(ξ)는 단축 horizon 또는 경량화 모형의 짝차이. 독립 시드 두 집합을 두고, 첫 집합 n개에 D_H,D_L 모두, 두 번째 집합 m개에 D_L만 계산한다. 고정 계수 α일 때

$$
\widehat\mu_H=\overline D_{H,n}
+\alpha(\overline D_{L,m}^{ind}-\overline D_{L,n})
$$

는 양 집합의 D_L 모집단이 같으면 불편이다. 두 집합이 독립이고 분산이 유한하면

$$
\mathrm{Var}(\widehat\mu_H)=
\frac{\sigma_H^2}{n}+
\alpha^2\sigma_L^2\left(\frac1n+\frac1m\right)
-\frac{2\alpha\operatorname{Cov}(D_H,D_L)}{n}.
$$

미분하면 최적 계수는

$$
\alpha^*=\frac{m}{m+n}\frac{\operatorname{Cov}(D_H,D_L)}{\sigma_L^2}.
$$

식에서 σ는 비용 단위의 표준편차, α는 무차원, n,m은 시드 수. 이는 위 MFMC 원리의 두 독립 집합 버전을 직접 유도한 것이다. α나 surrogate 자체를 같은 평가 데이터에 과적합하면 불편성 보장을 그대로 적용하지 못하므로 별도 pilot로 계수를 고정하거나 적절한 교차적합을 사용한다. 전체 계산 예산은 n(c_H+c_L)+mc_L+훈련비용으로 측정한다. 상관이 낮으면 이득이 없거나 손해다.

경량 후보 모델 예시(아직 검증하지 않은 제안):

| 수준 | 구현 예 | 잠재적 실패 |
|---|---|---|
| LF1 | 처음 일부 틱만 동일 엔진으로 실행 | 뒤늦은 부품 공급·납기·운전자 휴식 효과 누락 |
| LF2 | 일부 도크/운송 제약을 집계한 단순 네트워크 | 공유 자원 경쟁 및 all-component gate를 왜곡 |
| LF3 | 기준 로그의 결정 마진·부족량을 특성으로 한 회귀 | 기준에서 멀어진 정책, 새 상태에 대한 외삽 |
| HF | 현재 전체 horizon의 정확 모델 | 비용이 비싸나 판정 기준 |

LF의 비용이 적다는 사실만으로 유용성을 확정하지 않는다. 판×레버 군별 짝차이 상관과 실제 학습/실행비, 제약 위반의 false negative를 기록한다. LF2가 본질적으로 제약을 삭제한다면 법규 및 막힘의 공식 판정에는 쓸 수 없다. 평균 비용의 불편 추정 역시 개별 시드 경로의 보장이 아니다.

### 6.2. 2023~2026년 다중 충실도 연구에서 얻는 추가점

“Multi-Fidelity Simulation Modeling for Discrete Event Simulation: An Optimization Perspective”, IEEE Transactions on Automation Science and Engineering 20(2), 1156–1169 (2023, online 2022). https://doi.org/10.1109/TASE.2022.3173296 . 이번 조사에서는 IEEE 공개 초록과 서지만 확인했고 저자명 전체 및 정량 표를 재확인하지 못했다: not found. 응급실 디지털 트윈에서 저충실도 DES 모델의 정확도-비용 절충을 자동화하려는 연구라는 점만 사용한다. 저충실도 모델 생성 비용도 예산 문제의 일부라는 점이 중요하다.

Ke Li & Fan Li (2026), “Multi-Fidelity Methods for Optimization: A Survey”, ACM Computing Surveys 58(12), Article 298, 1–38. https://doi.org/10.1145/3801959

2026년 조사 논문은 대리모형, 충실도 관리, 최적화 기법을 나누고, 정적/적응적 충실도 선택을 비교한다. 적응형도 저충실도를 지나치게 탐색하거나 자체 계산 비용이 커지면 효과가 낮을 수 있다. 해당 연구는 문헌 종합이며 우리 물류에서의 확정된 배수는 not found.

우리에게 필요한 판단은 'LF냐 HF냐'의 영구 구분보다 어떤 후보를 어떤 추가 실험에 보낼지가 핵심이다. 순위가 불확실한 후보, HF 제약이 나쁘게 예측된 후보, 현재 최고 후보 근처의 후보를 더 조사한다. 지금 켜져 있는 기준 정책과의 짝차이를 대상으로 하는 것이 절대 비용 모델보다 목적에 맞는다. 순위 예측 오차와 정책 채택 오류를 별도로 보고한다.

### 6.3. R&S(순위·선택)와 제한된 실험 예산

Zhou, Fu, Ryzhov (online 2023; Operations Research 72(6), 2024, 2526–2542), “Sequential Learning with a Similarity Selection Index”. https://doi.org/10.1287/opre.2023.2478

통계적 ranking and selection에서 설계 대안의 유사성 정보를 이용해 추가 시뮬레이션 표본의 배분을 결정하는 연구다. 저자들이 수립한 점근적 최적 배분과 순차 절차는 해당 통계 모델과 가정에서 성립한다. 우리 프로젝트에 대한 정확한 R&S 배수: not found.

실무적으로 55개 레버의 모든 변형을 모든 seed에서 즉시 끝까지 실행하는 대신, 먼저 정확한 no-change 증명 또는 저렴한 screen으로 순위를 좁히고, 차이가 작거나 분산이 큰 후보에 추가 paired HF seed를 배정한다. 다음은 우리 실험 지표다.

$$
\bar D_j=\frac1{n_j}\sum_{i=1}^{n_j}D_{ij},\quad
s_j^2=\frac1{n_j-1}\sum_i(D_{ij}-\bar D_j)^2.
$$

n_j≥2일 때 표준오차 s_j/√n_j. 독립 시드의 근사적 정규성, 고정 표본 계획 등이 성립하는 통상적인 t 구간은

$$
\bar D_j\pm t_{1-\alpha/2,n_j-1}s_j/\sqrt{n_j}.
$$

이는 한 후보의 고정 표본 구간이며 반복해서 살펴보다 중단하거나 여러 후보를 동시에 고를 때 동일한 명목 커버리지가 자동 보장되지 않는다. 선택 데이터와 최종 확인 seed를 분리하고, 기존 판정 계약에 맞는 다중 비교·중단 규칙을 사전 확정한다. 값이 같거나 근소한 후보를 반드시 승자라고 단정하지 않는다. 하드 제약은 비용 신뢰구간으로 대체하지 않는다.

## 7. 제조·물류 DT에서 부분 실행을 어떻게 결정하는가

### 7.1. 현재 상태 초기화가 다른 이유

Galka & Schmid (2024), “Initialization of Simulation-Based Digital Twins for Internal Transport Systems”, IFAC-PapersOnLine 58(19), 1084–1089, INCOM 2024. https://doi.org/10.1016/j.ifacol.2024.09.127

SAP EWM을 쓰는 물류센터 내부 운송 시스템의 실제 적재 상태를 반영하여 시뮬레이션을 초기화하고 빈 상태에서 출발하는 모델의 과도 구간을 단축하는 연구다. 공개 초록은 유의미한 과도 구간 단축을 보고하지만 정확한 단축 시간·속도 비율: not found.

“Building Discrete-Event Simulation for Digital Twin Applications in Production Systems”, ETFA 2021. https://doi.org/10.1109/ETFA45728.2021.9613425 . IEEE 공개 초록은 반도체 생산 시스템에서 재구성과 상태 초기화 통합 계층을 제안한다. 전체 저자명과 정량 단축 배수는 이번 검색에서 재확인하지 못했다: not found.

**우리 전용:** 실세계에서 지금 정책을 변경하는 문제라면 실제 현재 상태로 초기화한 뒤 정책 변경을 적용하는 것은 당연한 목표다. 그러나 과거부터 정책값 θ₁이 달랐을 경우의 H 전체 효과를 평가하는 문제에서는 θ₀로 형성된 중간 상태를 그대로 시작하면 다른 질문이 된다. 첫 효과 이전 상태만 재사용한다.

두 estimand를 별도 ID로 유지한다.

$$
\Delta_{\rm from0}=J_H(\theta_1;X_0,\xi)-J_H(\theta_0;X_0,\xi)
$$

$$
\Delta_{\rm switch}(\tau)=
J_{\tau:H}(\theta_1;X_\tau^{(0)},\xi_{\tau:H})-
J_{\tau:H}(\theta_0;X_\tau^{(0)},\xi_{\tau:H}).
$$

switch는 τ 시점에 정책을 적용하는 조건부 정책 효과다. θ₁ 정책 메모리의 초기화 방법을 명시해야 한다. from0와 같으려면 Xτ가 θ₁ 정책의 cold run 상태와 미래 의미론상 같아야 하며 prefix 비용·지표 차이도 처리해야 한다.

### 7.2. 실세계-가상세계 동기화 검증의 발전(2023~2026)

“Online validation of digital twins for manufacturing systems”, Computers in Industry 150 (2023), 103942. https://doi.org/10.1016/j.compind.2023.103942 . 이번 공개 초록에서 데이터 유형·사건 시퀀스의 유사성으로 온라인 검증을 제안함을 확인했다. 전체 저자명·정량 결과는 not found.

Lugaresi, Dhore, Matta (2026), “Joint online validation and parameter calibration within a digital twin framework: an approach based on bootstrap particle filtering”, Procedia CIRP 146, 786–791. https://doi.org/10.1016/j.procir.2026.03.284 ; https://www.sciencedirect.com/science/article/pii/S2212827126012163

후자는 DES 디지털 트윈의 이벤트 시퀀스·KPI를 실제 시스템과 지속 비교하고 drift의 진단·파라미터 보정을 연결하는 실험실 생산라인 proof-of-concept를 보고한다. 공개 초록에서 실시간 보정의 가능성을 확인했으나 대규모 자동차 물류, 정확 경로 재현 또는 처리속도 수치: not found.

우리는 물리 관측과 DT 일치 문제뿐 아니라 baseline/variant의 분기 시퀀스 비교를 진단 목적으로 활용할 수 있다. 처음 다른 효과, 영향을 받은 자원, 새로 생긴/취소된 사건 수, 기준 사건과 의미가 같은 사건 수를 기록한다. 시퀀스 유사성은 재합류의 정확성 증명이 아니므로 두 용도를 분리한다.

제조 디지털 트윈의 표준 배경은 기존 보고서가 사용한 ISO 23247-1:2021, https://www.iso.org/standard/75066.html 및 ISO 23247-2:2021, https://www.iso.org/standard/78743.html . 모든 파라미터에 대해 부분 시뮬레이션의 허용 여부를 확정하는 산업 공통 분류 규격은 not found. Walton 등의 2026년 순차 이분법/ feed-forward 연구는 기존 일반 조사본에서 이미 다루었으므로 이 글에서 중복 분석하지 않는다.

## 8. 속도 향상 근거를 같은 단위로 읽지 말 것

| 출처 | 실제 비교/대상 | 보고된 결과 | 우리로의 직접 전용 |
|---|---|---|---|
| Acar et al. 2009, TOPLAS https://doi.org/10.1145/1596527.1596530 | 증분 계산 vs 처음부터 계산 | 여러 자릿수 개선 사례, 보편 배수 없음 | 동적 의존성과 캐시 |
| Huang et al. 2021, IEEE TCAD https://doi.org/10.1109/TCAD.2020.3007319 | OpenTimer 증분 v2 vs v1 | 특정 예 최대 5.33× | 작업 단위의 재사용 |
| Budiu et al. 2025, VLDB J https://doi.org/10.1007/s00778-025-00922-y | 증분 질의 변환 | 물류 비교 배수 not found | 장부/파생 집계 |
| Yoginath & Perumalla 2018, TOMACS https://doi.org/10.1145/3158669 | 대규모 GPU 복제 실행 대비 클로닝 | 100× 초과, 최대 1,024 GPU | 분기 집합 관리 개념 |
| Yoginath et al. 2024, ANNSIM https://doi.org/10.23919/ANNSIM61499.2024.10732459 | 전력망 DT 분기의 강한 스케일링 | 6코어까지 거의 선형; cold 대비 배수 not found | 메모리·분기 관리 |
| Yoginath et al. 2025, TOMACS https://doi.org/10.1145/3708885 | 유한 메모리 열확산/전력망 분기 | 상세 속도표 not found | 분기 캠페인 |
| Cruz-Camacho & Carothers 2025, WSC https://www.informs-sim.org/wsc25papers/inv140.pdf | 역연산 검증, CODES | 약 10억 사건 후 드러날 버그 발견; speed-up 아님 | 복원 자동시험 |
| SUMO, 2025 문서 https://sumo.dlr.de/docs/Simulation/SaveAndLoad.html | 네트워크 재로딩 없는 restore | 더 빠를 수 있음; 정량 배수 not found | 상태 완전성 명세 |
| Arya et al. 2022, NeurIPS https://arxiv.org/abs/2210.08572 | 기대값 미분 추정 | 불편·낮은 분산 사례; 우리 배수 not found | 확률 레버 탐색 |
| Kallus & Uehara 2022, OR https://doi.org/10.1287/opre.2021.2249 | 장기 OPE 통계 효율 | 구조에 따른 효율 한계, wall-clock 배수 not found | Markov·지원집합 진단 |
| Khan et al. 2024, ICML https://proceedings.mlr.press/v235/khan24b.html | no-overlap 부분 식별 | 매끄러움 하의 경계, 속도 배수 not found | 미식별 구역 표시 |
| Peherstorfer et al. 2016, SISC https://doi.org/10.1137/15M1046472 | 기대 통계량 Monte Carlo | 수치 예제에서 여러 자릿수 개선 | HF 짝차이의 분산 감소 |
| Sabu et al. 2026, TACO https://doi.org/10.1145/3799430 | CPU 대표구간 샘플링+병렬화 | train 최대 801×, 오차 1.48%; ref 최대 31,253× 추정 | 근사 구간 선별 בלבד |
| Galka & Schmid 2024, IFAC https://doi.org/10.1016/j.ifacol.2024.09.127 | 빈 초기상태 대비 상태 초기화 | 과도 구간 단축, 수치 not found | switch 평가와 from0 구분 |

속도 향상 숫자를 서로 곱하거나 평균하지 않는다. 이 표에는 계산량 감소, 병렬 벽시계 시간, 검증 효과, 통계 효율, 물리적 과도 시간 단축이 서로 섞여 있다. 같은 분모로 비교할 수 있는 내부 계측을 아래에서 제안한다.

## 9. 약 55개 레버 분류 규칙: 기존 E0~E4에 인접 분야에서 추가할 항목

### 9.1. 이름이 아니라 평가 가능한 변경값 구간과 코드 효과로 분류

한 레버는 모든 값·시드에서 하나의 부류로 고정되지 않는다. 레버 l, 값 θ₁, 판 b, seed i, 엔진 버전 v를 분류키로 삼는다. 레버의 읽기·쓰기와 첫 효과가 완전히 증명되지 않은 경우 정확 재사용 판정을 보류한다. 기존 Q02의 정확/근사 분류를 유지하며 아래는 분류의 구체적인 추가 작업 계약이다.

| 분류/경로 | 판정 조건 | 실행 방법 | 예시(가정, 실제 레버 판정 아님) |
|---|---|---|---|
| R0 장부만 | 물리·정책·법규 상태의 입력이 아님, 충분통계 보유 | DBSP식 집계/재계산 | 순수 보고용 요율 |
| R1 구간 인증 | 후보·제약·효과가 동일하다는 guard/score margin 증명 | 여러 θ를 한 번의 기준 기록에서 인증 | 선형 순위 가중치의 작은 변경 |
| R2 부분 계산 | 실제 결정은 같거나 달라도 하위 순수 계산의 입력이 같음 | 계산 노드 캐시/증분, 실제 상태 전이는 필요시 실행 | 정적 거리·BOM·점수 항 |
| R3 늦은 분기 | 최초 직접 효과와 상태 완전성 확인 | 안전한 checkpoint에서 H까지 | 특정 날짜 후 활성화 레버 |
| R4 다중 분기 | 여러 θ가 동일 효과 그룹을 유지 | 공유 prefix 그룹을 분기 트리로 운영 | 같은 rank 결과를 보이는 인접 값 |
| R5 희소 파급 | 실제 읽기·쓰기·새 사건·취소 사건을 포함한 폐쇄된 영향 영역 | exact differential | 다른 공유 자원이 없는 국소 모듈 |
| R6 전역 파급 | 초기 divergence + 넓은 공유 자원 또는 계측 비용 불리 | 고충실도 전체 또는 안전 suffix; R2 순수 계산만 재사용 | 전 차량 투어·공유 도크·전역 생산 우선순위 |
| R7 확률 탐색 | 확률 분포 레버 및 미분 조건 | StochasticAD 등 sensitivity screen | 분포 매개변수 |
| R8 다중 충실도 | 저비용 짝차이와 HF 짝차이 관계 검증 | LF+HF control variate / R&S | 초기 전역 분기의 후보군 선별 |
| R9 OPE | 지원·확률·환경·상태 가정 확인 | IS/DR/부분 식별, 범위 표기 | 별도 랜덤 로그 실험 |
| RF 미확인 | 상태·경계·의존성·지원 불명 | cold run으로 복귀 | 미계측 레버 |

R0/R1/R3/R4/R5는 전제 충족 시 exact, R2는 해당 순수 노드의 계산만 exact, R6은 정상 고충실도 실행, R7~R9는 추정 또는 선별이다. exact 평가 도중 R8/R9로 바꾸고 결과를 exact로 표시하지 않는다. 근거: §1~§7의 출처. 이 분류는 문헌 표준이 아니라 프로젝트 제안.

### 9.2. 레버 조사 카드(권장 필드)

- lever_id, code/version, 변경 가능 범위/단위, θ₀/θ₁
- 최초 직접 참조(초기화/후속 계산), read/write/side-effect 목록, candidate set 변경 여부
- 비용 전용 여부, 점수 마진 분석 가능 여부, threshold·tie·동시 사건 가능성
- 공용 차량/도크/운전자/작지/공장 품목 경계를 건드리는지
- 난수 스트림 및 event key 규칙, 생성/취소 사건 의존성
- 판·seed·H·초기 상태 및 checkpoint 스키마 버전
- 최초 효과 틱, 분기 후 영향 노드 수·재처리 시간·메모리, 실제 비용
- 정확성 인증 종류, HF 확인 여부, 불확실성, 실패 조건, 추천 평가 방식

고정 55개 레버에 각각 적용하려면 코드/레버 목록이 필요하다. 이번 연구에서 실제 55개 이름과 결과는 확인하지 않았으므로 배정 숫자를 지어내지 않는다.

### 9.3. 다수 후보에 대해 안전한 실행 절차

1. 기준판을 봉인한다. seed, 코드, 입력, RNG schema, 정책 초기 상태, 시간/순서, 장부 정의를 버전 고정한다.
2. R0 여부를 먼저 확인한다. 정책에 읽히는 비용 계수는 제외한다.
3. 레버 구간을 기준 결정 마진으로 인증한다. 직접 효과 및 후보 집합·feasibility·동률 규칙에 변화가 없다는 조건을 같이 기록한다.
4. 첫 효과를 찾되, 전체 기준 replay가 cold run만큼 비싸다면 결정 입력 로그와 순수 함수 캐시가 실제 이득을 주는지 비교한다.
5. 동일한 의미론적 전이 그룹은 한 번 실행하고 최초 다름에서 분기한다. 같은 그룹의 다음 레버별 효과를 재검사한다.
6. 조기 전역 파급에서는 비싼 일반 증분 추적을 강제하지 않는다. cold/suffix 재실행과 LF/HF 탐색을 별도 운영한다. 정확한 판정을 요구하는 경우 HF 경로를 끝까지 계산한다.
7. 일부 seed에서 끝까지 같은 정책이더라도 다른 seed/판/변경 크기에 대해 같은 결론을 일반화하지 않는다.
8. 최종 채택은 사전 정의한 짝비교, 비용 장부 및 정시율, 법규 위반과 막힌 작지의 동일 계약에 따라 한다.

### 9.4. 속도·메모리·정확성의 실측식

기존 조사본의 첫 효과 위치 d=τ/H, 재처리율 r에 다음 비용 회계를 더한다.

$$
T_{\rm exact}=T_{\rm scan}+T_{\rm restore}+T_{\rm reprocess}+T_{\rm manage}
$$

$$
S_{\rm marginal}=T_{\rm cold}/T_{\rm exact}
$$

$$
S_{\rm campaign}=
\frac{T_{\rm baseline,cold}+\sum_{j=1}^{K}T_{{\rm cold},j}}
 {T_{\rm baseline,instrumented}+\sum_{j=1}^{K}T_{{\rm eval},j}+T_{\rm training}}
$$

모든 T는 동일 자원 조건의 초. 병렬 실행이면 합산 CPU 시간과 캠페인 wall-clock 시간을 각각 보고한다. 위 식은 합산 시간의 정의이며 병렬 makespan에는 별도의 실제 측정값을 쓴다. 체크포인트 파일 쓰기·읽기, 로그 저장, 캐시 메모리와 생성 시간을 분모에 포함한다. 단일 레버의 한계 평가 시간과 전체 캠페인 시간은 별도 보고한다.

이론적으로 최적화 방식의 고정 비용이 A, cold 전체 계산의 시간이 T, 영향받은 계산의 비율 r이 일정한 비용을 갖고 증분 처리 시간 비율이 λ라면

$$
T_{\rm exact}\approx A+\lambda rT
$$

이고 이득 조건은 A/T+λr<1. 실제 사건별 비용은 일정하지 않으므로 시간 가중 r, 저장 비용과 cache hit률도 측정한다. 일반 조사본의 Hanai 식에서 영감을 얻은 자체 모델이다. 근거: https://doi.org/10.1145/3301499 ; https://doi.org/10.1145/3708885 .

추가 계측: 기준 대비 계측 overhead, dirty bytes, peak RSS, restore 시간, 부분 계산별 캐시 적중, 기준과 신규/취소/갱신 사건 수, first-effect tick, 재합류 유무, 실제 HF 재처리 시간. LF는 HF 대비 순위 상관, 절대 오차, 법규/막힘 false negative, 최종 선택 후회(regret) 및 예상 비용 편향을 별도로 기록한다. 내부 컷오프 기준·예상 속도: not found.

### 9.5. 장부와 판정 계약에서의 유의사항

사용자 조건에 따라 현행 지각비용은 종료된 작지에만 청구된다. 시점 t에서 아직 열려 있고 늦은 작지의 비용은 종료에 따라 증가할 수 있으므로 짧은 실행의 비용 감소를 끝까지의 개선으로 등치하지 않는다. prefix 평가의 비용 순위는 일반적으로 full horizon의 순위를 보장하지 않는다.

정확 엔진 비교에서는 현행 장부와 horizon 규칙을 그대로 유지한다. 종료 시 열린 작지에 대한 미청구 지각 비용의 타당성은 Q01 등 별도 연구의 대상이다. 두 장부 정의를 섞지 않는다. 경량 screen 결과와 HF 판정에서는 정시율 분자/분모, 각 비용 항목, 미종료 작지 ID, 법규 위반, 막힌 작지 ID를 같은 팔에서 기록한다.

무변경 판정은 유한 판·시드의 무변경일 뿐 모집단 전체 효과 0의 결론이 아니다. 하드 제약에서 '이번 시험에서 위반이 없었다'는 것은 관측된 seed 집합의 결과이며 모든 가능한 seed에 대한 형식 증명과 구분한다.

## 10. 도입 순서 및 미확인 사항

다음은 인접 분야에서 가져온 것 중 개발비 대비 우선순위를 정한 제안이며 실제 프로파일에 따라 조정한다.

**1단계 — 정확성 인증 강화.** SUMO 상태 경계·FMI capability flag·2025 WSC reverse handler 검증을 참고하여 현재 checkpoint/COW/decision-diff에 상태 명세, restoration round-trip, no-op branch 검증을 넣는다. 기존 seed 및 tie-break는 유지한다.

**2단계 — 다수 값에 대한 마진 기반 선별.** 선형 점수·threshold 레버만 먼저 대상으로, 전체 경로를 다시 계산하지 않고 기준 결정 마진으로 구간을 인증한다. 해당 모듈에만 동적 의존·캐시를 적용한다. 실패 시 기존 full/suffix로 복귀한다.

**3단계 — 캠페인 비용과 전역 파급 레버.** SpecSims의 메모리 관리 방식에서 아이디어를 가져와 같은 기준 상태와 같은 의미론적 효과를 갖는 후보들을 묶는다. 전역 레버는 고충실도 짝비교와 control variate/R&S를 별도 검증한다.

**4단계 — 난수 리팩터링은 별도 실험.** 2026 preprint의 사건 키 기반 난수를 구현 후보로 검토한다. 원래 평가와 새 평가의 주변분포·짝분산·법규와 비용을 교차 확인하며, baseline 교체는 별도로 승인받는다.

**5단계 — 일반 exact-differential 투자 판정.** 위 단계에서 조기 분기하지만 계산상 희소한 레버가 실제로 충분한지 측정한 뒤 일반 사건 무효화 엔진의 개발비를 정한다.

이번 검색은 2021~2026년 발표의 관련 원 논문, 공식 도구 문서와 기관 자료를 중심으로 한 목적형 조사다. 전체 논문에 대한 본문 열람이 불가능한 경우 공개 초록·서지 이상을 주장하지 않았다. 2024 ANNSIM 및 2021 WSC는 PDF 텍스트를 확인했지만 페이지 이미지 재호출 실패가 있었고, 2025 WSC 검증 논문의 관련 페이지 이미지는 확인했다. DBSP 2025와 2026 CPU 연구 등은 공개 검색 자료의 범위로 결론을 한정했다. 실제 코드를 실행하거나 성능을 측정하지 않았다.

다음에 대한 공개 근거는 not found:

- 동일한 30초 틱, 8.6일, 55개 레버, 자동차 부품 동시 충족, 공유 트럭·도크, 법정 운전시간, 현행 장부에서 exact partial 실행의 확정 배수.
- 각 실제 레버의 분류 및 R1 인증 가능한 폭, R5에 속할 레버 개수와 임계 reprocess 비율.
- 조기 전역 분기 이후 임의의 정책 변경에 대해 전체 경로를 읽거나 계산하지 않고 정확 결과를 보장하는 범용 알고리즘.
- 기존 순차 RNG와 2026 event-keyed RNG를 그대로 교환해도 기존 시드별 경로가 동일하다는 근거.
- no-overlap OPE가 고충실도 물류 모델의 모든 하드 제약을 개별 seed 단위로 보장한다는 근거.
- 제조·물류 업종 전체에 통용되는 ISO 기반 partial re-simulation 레버 분류표.
- 공개 초록에 없는 실제 speed-up, 저자 목록, 도구 지원 범위에 대해서는 앞 절에서 각각 not found를 명시했다.

## 11. 이 관점이 우리 사례에서 바꾸는 것 → 출처

| 바꾸는 설계 결정 | 근거 URL |
|---|---|
| 첫 분기 이후에도 순수 계산 노드의 재사용과 동일 출력 경계에서의 전파 차단을 시도 | Acar 2009/2013 https://doi.org/10.1145/1596527.1596530 ; https://doi.org/10.1017/S0956796813000099 ; OpenTimer 2021 https://doi.org/10.1109/TCAD.2020.3007319 |
| 장부 전용 계수 및 파생 집계를 물리 전이와 분리하여 정확 증분 갱신 | DBSP 2025 https://doi.org/10.1007/s00778-025-00922-y |
| 개별 레버의 속도뿐 아니라 55개 레버 캠페인의 분기·메모리 한도·전체 계산비용을 관리 | SpecSims 2025 https://doi.org/10.1145/3708885 ; 전력망 DT 2024 https://doi.org/10.23919/ANNSIM61499.2024.10732459 |
| 체크포인트 지원 범위 명세, RNG 포함 및 왕복 복원 자동시험 우선 | SUMO https://sumo.dlr.de/docs/Simulation/SaveAndLoad.html ; FMI 3.0 https://fmi-standard.org/docs/3.0/ ; WSC 2025 https://www.informs-sim.org/wsc25papers/inv140.pdf |
| 동시 사건 순서를 고정하고, 의미 있는 사건별 난수 키 도입은 별도 버전으로 검증 | WSC 2021 https://www.informs-sim.org/wsc21papers/005.pdf ; 2026 preprint https://arxiv.org/abs/2603.11084 |
| 마진/guard의 정확 구간 증명을 우선하고 확률 레버의 기대값 미분을 별도 선별에 활용 | hybrid 2024 https://doi.org/10.1109/JPROC.2024.3440211 ; StochasticAD 2022 https://arxiv.org/abs/2210.08572 |
| 지원집합·정상성 검증 없이 로그 OPE 채택 금지; 부분 식별은 경계로 표시 | DRL 2022 https://doi.org/10.1287/opre.2021.2249 ; no-overlap ICML 2024 https://proceedings.mlr.press/v235/khan24b.html |
| 전역 레버는 LF를 HF 짝차이 추정과 후보 선별에 이용하되 최종 판정은 정확 실행 | MFMC https://doi.org/10.1137/15M1046472 ; context-aware MFMC 2023 https://doi.org/10.1016/j.cma.2023.115908 ; MFO 2026 https://doi.org/10.1145/3801959 ; R&S 2024 https://doi.org/10.1287/opre.2023.2478 |
| 대표 구간으로 위험을 먼저 찾되 전체 8.6일 비용/정시율을 대체하지 않음 | LoopPoint 2026 https://doi.org/10.1145/3799430 |
| 지금부터 정책을 바꾸는 switch 평가와 처음부터 바꾼 from0 평가를 분리 | 물류센터 초기화 2024 https://doi.org/10.1016/j.ifacol.2024.09.127 ; DT 검증/보정 2026 https://doi.org/10.1016/j.procir.2026.03.284 |
