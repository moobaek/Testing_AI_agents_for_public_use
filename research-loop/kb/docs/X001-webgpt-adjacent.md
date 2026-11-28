---
id: X001-webgpt-adjacent
question_id: X001
domain: dispatch-loading
source: webgpt-adjacent
title: 다단계 코플로 배차
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #1 — 다음 키트 하나가 아니라 선행 생산과 후속 배송 전체의 완료 장벽을 배차 우선순위로 삼을 가치가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X001 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X001 — 의존 코플로의 이웃 분야 · 2021–2026년 연구와 이식 가능성

조사일: 2026-11-28. 범위: OR(운용연구), 제조·운송 통합 최적화, 재고 제어, 정수 자원 큐잉, 온라인 차량 경로, ML 및 시뮬레이션 실험설계. Deep Research는 사용하지 않았다. 일반 웹 검색과 학술 출판사·저자·기관·공개 코드 자료를 대조했다. 이 보고서는 같은 질문의 일반 조사와 별개로 새 근거와 새 반례를 추가하는 연구 메모이며, 정책 채택을 선언하지 않는다.

## 0. 결론: 코플로는 문제 표현에, 정수 스케줄링은 실행에

**조건부 유망 / 현장 적용 보류.** 데이터센터의 AND 배리어와 DAG는 자동차 조립의 입력 상호보완성을 표현할 수 있다. 그러나 성능 향상의 직접 근거는 데이터센터의 분할 가능한 네트워크에서 나온 것이고, 지역 물류의 트랙터·트레일러·화물·정차라는 정수 자원과 공간 제약에서 나온 것은 아니다. 가장 가까운 최근 이웃 분야는 오히려 제조 공정과 AGV 운송 및 최종 조립을 통합하는 FJSP-T-A, 부품 공용성을 다루는 assemble-to-order(ATO), 비선점 다중 서버 큐, 그리고 온라인 차량경로 최적화다. 출처: Yang et al. (2025), Chinese Journal of Mechanical Engineering, https://doi.org/10.1186/s10033-025-01281-z ; Fang & Elhafsi (2025), International Journal of Production Research, https://doi.org/10.1080/00207543.2024.2443496 ; Chen et al. (2026), Performance Evaluation, https://doi.org/10.1016/j.peva.2025.102525 ; Baty et al. (2024), Transportation Science, https://doi.org/10.1287/trsc.2023.0107 .

이번 시각에서 바뀌는 설계는 세 가지다.

1. **DAG와 실현가능성의 분리:** 작업의 목표 및 의존성은 coflow DAG에, 배차 가능성은 기존 적재·정차·운전·트랙터/트레일러 감사기에 둔다. 크기가 작은 문제는 제약계획/정수계획을 이용해 순위 휴리스틱의 최적성 격차를 측정한다.
2. **배리어와 공유재고를 함께 계산:** 단일 조립 작업의 임계경로가 아니라 다른 공개 작지의 부품 경쟁, 외부 상류 수요, 작업별 남은 자원을 고려한다. 독립적인 부품별 가치를 더하는 점수와 DAG의 조립 시각만 최소화하는 점수 모두 반례가 있다.
3. **제한 시간 온라인 제어 + 반증:** 당장 실행 가능한 투어만 고르고, 뒤의 투어는 조건부 계획으로 둔다. 근사해와 incumbent, 예측의 오차 및 기아 이전을 기록한다. 29대·기존 외생 입력·장부·법규를 봉인한 짝 실험이 통과하기 전에는 대체하지 않는다.

위 세 가지는 아래 문헌에서 유도한 TAKT 설계 제안이다. 5종 실제 지역 자동차 운송을 대상으로 동일한 정책을 검증한 독립 연구: **not found**. Leipzig 신규 정책 실행: **not found (미실행)**. 합성 사례는 본 보고서 §7에서 별도로 실행했다.

### 0.1 기존 원문과 중복 방지 및 증거 등급

GitHub master의 research-loop/results/X001/webgpt.md를 열람했다(조회한 blob SHA 0ef8f9462dcffbcc588fb842fac2557d913c4abc). 기존 원문은 코플로 기초, Smith 규칙, CP/LAS/PAS, Varys/Aalo/Parrot, POCO, Shafiee–Ghaderi의 DAG 정리, trace 및 한 대 차량의 기존 합성 예제를 이미 다룬다. 그것을 재서술하기보다 최근 연구와 정수 계획, 외부 수요 및 적재 물리 반례, 짝 난수의 동기화로 확장한다. 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md .

구분: [확립] 정의·조건부 정리·수학적 유도, [보고] 저자 실험 수치(독립 재현 아님), [실무] 공개 구현이나 기존 판 운영 방식, [내부] 프로젝트 자체의 잠정 기록, [제안] 이 보고서에서 설계한 모델·계측·실험, [논쟁/한계] 보편적 우월성이 증명되지 않은 비교, [미확인] not found. 논문에서 관찰한 상대 감소율, 근사비, 실제 wall-clock을 동일한 개선률로 취급하지 않는다.

### 0.2 고정해야 할 내부 조건

[내부] Leipzig는 한 틱 30초, H=24,780틱(8.6042일), 조립 A/B 각 5종 필수 입력, 상류 C/D/E/F도 자재 필요, 29대 자체 트럭, 다중 정차 후 허브 복귀 기준이다. 다음 배치의 send/hold 가치를 계산한 mode 1은 상류 가치 0, mode 2는 후속 트럭·도크 시각 미확정 때문에 213회 중 212회 폴백했다고 기록된다. mode 1은 기준 대비 평균 완료 작지 +4.6 [2.9, 6.3]이나 상류 하차 163.5→108.3, 새 막힘 발생 시드 6/15였다. 이는 신규 DAG의 결과가 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

기존 장부(정지 비용, 작지 종료 시 지각 비용, 운송·재고 등), 법규/적재 검사, 수요, 작지 소비 순서, fleet, 복귀 정책, 설비 규칙을 변경하지 않는다. 재고는 품목·공장 단위 숫자이므로 수량 배분이 로트 물리 추적을 대체하는 것으로 오해하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 1. 인접 분야 연구 지형: 무엇이 실제로 같은 문제인가

| 분야 / 2021–2026년 추가 자료 | 해결하는 유사 문제 | TAKT로 가져올 것 | 그대로 못 가져올 것 |
|---|---|---|---|
| 제조·운송 통합 OR: Hosseini, Otto, Pesch (2024), EJOR 315(3), 821–843 | 운반·설비·버퍼가 서로의 착수/종료를 제약하는 SchedPT 분류; 140편 이상 검토, 다항식 변형/성능 보장 결과 60건 이상 정리 | 생산과 운송을 하나의 제약계획으로 나타내고 실제 문제 유형을 분류 | 전체 문제에 다항식 정확해가 존재한다는 뜻 아님. https://doi.org/10.1016/j.ejor.2023.10.013 |
| 조립 job shop: Yang, Meng, Ullah, Zhang, Sang, Zhang (2025), CJME 38:115 | 유연 가공→유한 AGV→조립; MILP 및 NCEA | 배리어, 대체 차량 선택, 정확해 대조군, 생산과 투어의 겹침 | 고정 AGV 경로/공장 내 환경, makespan과 실제 비용·외부 수요 차이. https://doi.org/10.1186/s10033-025-01281-z |
| 조립·유한 운송·블로킹: Zhiqi Yang, Hao Zhang, Zhigang Xu, Shihong Ge (2026), Applied Sciences 16:5343 | 동시 조립, 버퍼 블로킹, 운반 자원 제한; makespan과 공차시간 동시 목표 | 공급 과잉으로 버퍼/도크가 막히는 경우도 계측 | 제조 현장의 실차 법규/교통 반영 여부 not found. https://doi.org/10.3390/app16115343 |
| ATO 재고·동적 제어: Fang, Elhafsi (2025), IJPR 63(13), 4800–4819 | 공유 부품을 여러 제품과 미결 수요에 배분하는 MDP | 희소 부품의 기회비용, 여러 공개 작지의 배분 | 무한지평, 지수 분포, 생산 중단 허용, W 구성의 최적 정책을 자동차 판의 정답으로 적용 불가. https://doi.org/10.1080/00207543.2024.2443496 |
| 비선점 정수 자원: Chen, Anggraito, Olliaro, Marin, Marsan, Berg, Grosof (2026), Performance Evaluation 171:102525 | 여러 서버를 동시에 요구하는 작업에서 활용률과 대기 분산 개선(Quickswap) | 현재 투어를 끊지 않고 다음 자원의 차례를 보장하는 대기열 교대, 클래스별 대기 측정 | GPU gang allocation은 비동시 도착의 5종 조립과 동일하지 않음. https://doi.org/10.1016/j.peva.2025.102525 |
| 온라인 경로·학습: Baty, Jungel, Klein, Parmentier, Schiffer (2024), Transportation Science 58(4), 708–725 | 동적 공개 주문과 시간창, ML 예측 + 조합 최적화 | 정보 공개 controller와 정책/실현가능성 분리, 숨은 검증 세트 | 운행 시간 최소화와 생산·정지·지각 장부는 다름. https://doi.org/10.1287/trsc.2023.0107 |
| 운송 적재: Krebs, Ehmke, Koch (2021), OR Spectrum 43, 835–875 | 3D packing, axle load, 안전/언로딩 제약과 경로 | 모든 정차와 개별 적하 변경 뒤 다시 물리 검증 | 허용 중량·치수·축거·차종은 실제 판 입력을 사용. https://doi.org/10.1007/s00291-021-00645-w |
| 동적 계획: Glomb, Liers, Rösel (2022), EJOR 300(1), 189–206 | 시간축 최적화의 rolling horizon 및 보장 부족 | 해를 매번 전부 실행하지 않고 현재 의사결정만 확정; 경계 효과 점검 | 짧은 지평이 항상 전체 계획보다 낫다는 주장 불가. https://doi.org/10.1016/j.ejor.2021.07.043 |

[보고] 2025년에도 지역 제조 물류와 더 가까운 모델이 등장한다. Wang, Peng, Li, He, Liu, Tang (2025), Computers & Industrial Engineering 110790은 균등 sublot, 이질적이며 수량 제한이 있는 운반 자원, agent simulation과 self-repair GA를 결합한다. 기존 판에 sublot 분할이 없으면 이 논문처럼 분할하면 비교 대상 자체가 바뀐다. 저자 초록에서 방법은 확인했으나 원 실험의 개선율·실행시간·코드: not found. https://doi.org/10.1016/j.cie.2024.110790 .

[보고] Yue, Huang, Ding, Cai, Sun, Zou (2025), Journal of Industrial Information Integration 48:100945는 자동차 부품의 병렬 혼류 생산 및 제한된 운송 자원과 lot-sizing을 통합한다. 본문·원시 수치·산업 현장 재현 여부: not found (출판사 초록 확인). 따라서 현재 게임에 배치 크기 최적화까지 허용하라는 근거로 사용하지 않는다. https://doi.org/10.1016/j.jii.2025.100945 .

## 2. OR 관점: DAG를 실행 가능한 정수 일정으로 바꾸는 방법

### 2.1 최소 공통 상태 및 재고 배분

[제안/유도] 원래 일반 원문의 코플로 표현을 유지하되 실행 제약을 독립시킨다. t에서 허용되는 정보 F_t는 공개 작지(r_j≤t), 관측 I_pi(t), 이미 귀속된 수량, 실행 중/확정 투어의 예정 입고, 공개 BOM·공정시간 및 실제 자원 상태다. 미래 작지, 미래 난수, 예약하지 않은 후속 차의 실제 도착 시각은 포함하지 않는다.

j 배치의 다섯 입력 i=1,…,5에 대해 a_ji[품목단위/배치]를 BOM에서 읽고 x_ji(s|t)[품목단위]는 시각 s까지 그 배치에 배분 가능한 수량으로 둔다. 각 공장 p 및 품목 i에서 모든 j에 배분한 합은 현재 재고+확정 입고+해당 계획에서 실제 선행 생산/입고된 수량−기존 소비를 넘을 수 없다. 계획 속 미래 생산량은 관측 재고와 구별한다. 미확정 입고를 예약 완료로 올리지 않는다. 이것은 ATO 재고 제어의 공유부품 경쟁을 물류 DAG에 가져온 제안이다(참조: https://doi.org/10.1080/00207543.2024.2443496 ).

$$
z_j(s)=\prod_{i=1}^5 {\bf1}\{x_{ji}(s)\ge a_{ji}\},\quad
C_j^{mat}=\inf\{s\ge r_j:z_j(s)=1\}.
$$

z는 0/1, C_mat은 틱, 집합이 비어 있으면 +∞다. 재고 배분이 안정적일 때만 C_mat은 개별 충족시각의 최댓값이다. 실제 착수 시 재고 및 설비를 다시 검사한다. C_j는 최종 작지 종료 이벤트 틱으로 별도 보존한다.

[유도] 상태의 보완성 반례. 5종 각 1개가 필요하며 네 종 중 세 종만 갖췄고 두 종 u,v가 부족하면, 나머지가 충분할 때 완성 지표 z의 한계 효과는 다음과 같다.

$$
\Delta_u z(\varnothing)=0,\quad
\Delta_u z(\{v\})=1,\quad
z(\{u,v\})-z(\{u\})-z(\{v\})+z(\varnothing)=1.
$$

개별 입고만 채점해 더하면 0이지만 두 입고를 묶으면 1이다. 반대로 두 제품이 공용 부품 하나를 공유하면 양쪽에 완성 1씩을 부여할 수 없다. 이 두 예는 본 정의에서 직접 유도되며 수치의 외부 실험 근거가 필요한 주장이 아니다. ATO 비교 근거: https://doi.org/10.1080/00207543.2024.2443496 . DAG 구조만으로 공용 재고의 최적 배분이 해결되는 것은 아니다.

### 2.2 통합 정수 모형: 작은 실험에서 oracle로 사용

[제안] 현재 공개된 작업 인스턴스를 노드 v∈V, 선행관계를 (u,v)∈E로 구성한다. 집계 공장 그래프가 순환해도 실제 생산 배치와 배송 이벤트를 시간 순으로 구분해 DAG를 유지한다. 생산 v의 처리시간 d_v[틱], 투어 v의 비선점 점유시간 d_v[틱]을 둔다. 정확한 후보 투어는 기존 생성기가 만든 실행 가능 정차 목록을 사용한다. 운송 종료(차량 자원 해제)와 개별 하차 완료는 다른 이벤트이므로 배송 선행관계는 하차 시각에 연결한다.

$$
s_v\ge r_v,\quad e_v=s_v+d_v,\quad s_v\ge e_u\ ((u,v)\in E).
$$

s,e,r는 틱. 트럭 투어 v에 대해 k를 트랙터/트레일러/운전자 조합 후보로 두고 y_vk∈{0,1}, Σ_k y_vk=1. 동일 자원 k의 두 투어 v,w의 동시 실행을 금지한다. 두 후보 모두 k를 점유할 때만 아래 OR를 활성화한다.

$$
(e_v\le s_w)\ \lor\ (e_w\le s_v).
$$

또는 시간색인으로 x_vks∈{0,1} (s에 시작), Σ_{k,s}x_vks=1, 각 자원 k와 시각 t에서 Σ_{v,s:s≤t<s+d_vk}x_vks≤1. 트레일러가 트랙터와 별도로 점유되면 각각의 자원 캘린더에 동일 투어 구간 또는 별도 구간을 걸어야 한다. 도크 p의 누적 서비스 제약은 아래와 같다.

$$
\sum_{v:s_v\le t<e_v} a_{vp}^{dock}\le K_p^{dock}(t).
$$

a_vp^dock는 그 구간에 필요한 도크 수, K는 관측·계획된 가용 도크 수. 실제 도크 점유 구간만 사용하며 운행 전체를 도크에 붙이지 않는다. 배송 수량 제약, 픽업 선행, 적재 검사와 실제 법정 운전시간은 별도로 활성화한다. 계획 구간 내 완료를 강제하면 불가능한 경우가 생기므로, 미완료를 명시하고 기존 주문을 제거하지 않는 진단 모형 또는 완료까지 충분한 설명용 지평을 사용한다.

목표는 두 층으로 분리한다. 작은 결정론적 사례에서는 다음 목적과 최적성 격차를 사용한다.

$$
F=\sum_j w_j(C_j-r_j),\qquad
Gap=100(UB-LB)/LB\quad (LB>0).
$$

w_j[무차원]는 사전 고정 가중치, F[가중 틱], UB는 실제 실행 가능한 일정 목적, LB는 증명된 완화 하한(동일 목적·집합·제약의 완화). LB=0이면 gap 대신 절대차를 보고한다. 완전한 코플로 c의 완료는 C_c=max_{f∈c} C_f, 가중 코플로 완료시간 Σ_c w_c(C_c-r_c)도 보조 계산한다. 최종 작업 JCT와 stage CCT를 합산하면 같은 대기를 중복 벌점화할 수 있으므로 분리한다. 원 이론: https://doi.org/10.1109/TNET.2021.3116133 ; 최신 제조 MILP: https://doi.org/10.1186/s10033-025-01281-z .

Leipzig 정식 비교의 목적·판정은 기존 장부와 기존 계약이다. F가 더 작다고 장부가 통과한 것으로 판단하지 않는다. 전 작업 JCT를 지평 내 닫힌 작업만으로 평균내지 않는다(§8).

### 2.3 최근 제조 연구가 제시하는 정확해–휴리스틱 분업

[보고] Shiming Yang et al. (2025), CJME 논문의 §5: i7-12700, RAM 16 GB, MILP는 OPL/branch-and-cut, 600초 제한; 휴리스틱은 작업 연산 수 N_oper에 대해 2N_oper초 제한, 인스턴스당 20회 반복. MFJSTA01–05 및 MKTA01–02는 MILP가 제한 안에 최적화했고, MKTA06·10은 제한 안에 feasible solution도 못 얻었다. 저자 NCEA는 두 인스턴스에서 근사 일정을 얻었으며 restart와 다중 crossover 제거 대조 실험의 paired t-test p는 각각 0.011, 0.001로 보고했다. 이 수치는 makespan 비교이며 지역 트럭 JCT·정지 비용 개선률이 아니다. 출처: https://link.springer.com/article/10.1186/s10033-025-01281-z .

논문의 RPI는 MC_best를 비교 알고리즘 중 가장 좋은 결과로 놓고 100(MC−MC_best)/MC_best이다. 따라서 RPI=0이 항상 수학적 최적해라는 뜻은 아니다. 기존 정책의 상대 개선을 말할 때도 증명 하한 대비 gap과 분리한다. 원문 Eq.(18), 위 URL.

[제안] 소형 판은 exact enumeration/CP-SAT/MILP로 oracle을 만든 후, CP·LAS·가중 잔량 및 기존 두 점수를 동일 후보에서 비교한다. 이는 정확해를 매 배차 실행하라는 뜻이 아니다. 현장 큰 판에서는 현재 best feasible incumbent를 반환하고 시간초과와 불가능을 구별한다. 실제 Leipzig에 필요한 ms 예산 및 최적성 격차: not found.

## 3. 큐잉/네트워크 최신 이론: 자원 분할을 정수화하면 무엇이 달라지는가

### 3.1 새로운 코플로 정리(2023–2025)

| 연구, 저자/연도/학술지 | 확인한 이론 또는 결과 | 적용 제한 |
|---|---|---|
| Chi-Yeh Chen (2023), Journal of Parallel and Distributed Computing, 104752, heterogeneous parallel networks | 이질적인 병렬 network core에 flow-level 및 coflow-level 배정의 다항식 근사 알고리즘, synthetic trace에서 비교 우위 보고. 정확한 실험 개선율/시간은 not found(초록 확인). https://doi.org/10.1016/j.jpdc.2023.104752 | 여러 core의 존재만 트랙터/트레일러에 비유 가능. 위치·공차·상하차·비선점은 추가 |
| Chi-Yeh Chen (2024), IEEE Transactions on Services Computing 17(5), 2349–2364 | 동일 병렬 네트워크에서 선행 제약의 가중 완료시간 근사. 특정 topology-dependent 입력에서 flow-level O(χ), coflow-level O(mχ); 무게비까지 있는 경우 O(Rχ), O(Rmχ). χ는 DAG 최장 경로의 coflow 개수, m은 network core 수, R=max weight/min positive weight. 다단계 작업 O(χ) 보고. https://doi.org/10.1109/TSC.2023.3344481 ; 기관 원문 서지 https://researchoutput.ncku.edu.tw/en/publications/efficient-approximation-algorithms-for-scheduling-coflows-with-pr/ | 정리의 제한된 입력 유형과 이웃의 모형 차이. 일반 운송 DAG 근사비로 인용 금지. 실험 개선율·wall-clock: not found |
| Lars Rohwedder, Leander Schnaars (2025), ICALP, LIPIcs 334, article 128 | 가중 coflow 완료시간에 대해 140/41(<3.415) 근사, 공개시각 포함 4.36 근사(종전 4, 5). 시간 슬롯에서 bipartite matching, LP와 iterated rounding. https://drops.dagstuhl.de/storage/00lipics/lipics-vol334-icalp2025/html/LIPIcs.ICALP.2025.128/LIPIcs.ICALP.2025.128.html | 한 슬롯에서 포트마다 최대 한 간선. DAG·연속된 여러 틱의 차량 투어·재고·법규를 동시에 포함한 보장 아님. 실제 wall-clock 개선: not found |
| Chi-Yeh Chen (2025), arXiv preprint 2501.09293 | 이질 core의 makespan에 기대 근사비 1.5(의사다항식), 1.5+ε(다항식 randomized) 제시. https://arxiv.org/abs/2501.09293 | preprint의 주장, 가중 JCT나 비용의 근사비와 다름; 물류 실험·peer-reviewed venue not found |

[확립/유도] 네트워크의 슬롯형 제약을 x_eτ∈{0,1}로 쓰면 각 port p에 대해 Σ_{e incident p}x_eτ≤1. 한 coflow의 모든 edge가 완료돼야 C_c를 얻는다. Rohwedder–Schnaars의 정수화는 이 간선 단위 매칭 문제다. 그러나 차량이 s에 투어 시작하면 s,…,s+d−1 모든 틱의 점유가 연결되어야 한다. 각 틱에 1대 이하라는 제약만으로는 투어의 연속성·위치 연결·정차 물리·휴식을 보장하지 못한다. 따라서 LP relaxation을 lower bound와 후보 우선순위 생성에 쓸 수 있어도 최종 스케줄이 되지는 않는다. 출처: 위 ICALP 원문과 https://doi.org/10.1186/s10033-025-01281-z .

### 3.2 비선점 다중서버 큐에서 배운 공정성

[보고/확립(조건부)] Chen et al. (2026), Performance Evaluation는 다중 서버를 동시에 요구하는 nonpreemptive 작업에서 FCFS가 남는 자원을 못 쓰는 상황, 큰 자원 수요를 우선하는 MSF의 긴 대기 변동을 다룬다. MSFQ는 우선순위 교대 방식으로 대기 변동을 줄이는 정책이다. 특정 1대/전체 서버 요청 모형의 안정성·평균 응답시간 분석과 실제 workload 기반 시뮬레이션이 제시됐다. 숫자로 된 개선율, ms 오버헤드, 물류에서의 tail latency: not found(출판사 초록 확인). https://doi.org/10.1016/j.peva.2025.102525 .

[제안] TAKT에서는 active tour는 절대 중단하지 않고 자원이 해제된 이벤트에서만 교대한다. 동시 gang 예약으로 5대 트럭을 묶지 않는다. 상류 원료, 조립 부품, 외부수요 등 각각의 클래스 q에 대해 ready이면서 배차되지 못한 연속 대기 A_q(t)[틱]를 측정하고, 특정 공개 작업의 기존 납기/장부 가치와 별도 guard를 비교한다. 단순 LAS는 이미 서비스 받은 정도를 세는 반면 aging은 아직 실행할 기회를 못 받은 대기를 센다. 둘은 같지 않다.

예를 들어 가중 잔량과 CP를 사용한 점수 S에 별도 사전등록 가드:

$$
S_b'(t)=S_b(t)+\gamma\max_{q\in Q(b)}[A_q(t)-\theta_q]_+ .
$$

γ의 단위는 S 단위/틱, θ는 공개된 클래스별 대기 한도[틱], Q(b)는 후보 b가 실질적으로 공급하는 클래스. 기존 판에서 적절한 γ, θ와 장기 안정성 보장: not found. 현재 실험에서는 이 값들을 훈련 seed에서 고정한 별도 팔에만 사용한다. 모든 클래스에 동일 수량을 공급하는 것이 목표는 아니다. 기존 외부 수요·업무 가중치 및 정지 비용을 보존한다. Quickswap의 발상만 이식하고 안정성 정리를 재사용하지 않는다.

### 3.3 단일 투어 점수의 유도와 비선점의 차이

[유도] 단일 차량, 동시 공개, 독립이며 완성에 한 투어만 필요한 j,k, 점유 p_j,p_k[틱], 가중 w_j,w_k>0인 제한 경우에서 교환 비용 F(jk)−F(kj)=w_k p_j−w_j p_k. 따라서 w_j/p_j≥w_k/p_k이면 j 먼저. 5종 코플로는 여러 투어·공정과 재고 경쟁으로 독립성 가정이 깨진다. 전체 작업을 하나의 투어처럼 간주한 w_j/W_j는 휴리스틱이다. 근거 Smith (1956), Naval Research Logistics Quarterly 3, 59–66, https://doi.org/10.1002/nav.3800030106 (기존 원문에 이미 수록되어 제한 조건만 재확인).

현재 미실행 투어의 중복 없는 점유 합 W_j[truck-tick], 가용 차량 m(t)[대]와 임계경로 꼬리 T_v[틱]를 사용한다.

$$
T_v=\widehat d_v+\max_{u:v\to u}T_u,\quad
LB_j=\max\{\max_{v\in roots(j)}T_v, W_j/m\}.
$$

빈 max는 0, m=0이면 신규 출발 불가. W/m은 독립된 동일 차량의 단순 용량 완화이며 구간별 차량 가용·위치·도크 제약을 넣지 않았다. 하나의 투어가 여러 작업을 공급하면 물리적으로 한 번만 점유한 것으로 기록한다. 지연을 포함한 추정 d_hat는 진짜 하한이라는 보장이 없으므로 LB 표기는 낙관적인 공정/운송값일 때에만 사용한다.

세 개의 비교 점수(제안):

| 순위 | 정의와 단위 | 실패 사례 |
|---|---|---|
| next-kit | 기존 mode 1 코드, 정지 비용률×절감 틱 + 지각 비용률×절감 단위틱 | 상류 가치 0, 새 막힘(내부 Q108) |
| 가중 잔량 | min W_j/w_j 또는 최대 w_j/W_j [1/truck-tick] | 긴 생산 tail, 공유재고, 긴 작업 기아 |
| CP | ready node의 T_v 최대 [틱] 또는 due slack d_j−t−T_v 최소 [틱] | 긴 임계경로를 먼저 해 짧은 작업/외부 주문을 해칠 수 있음 |
| LAS/PAS | A_j^svc=Σ 실행된 실제 귀속 점유 [truck-tick]; PAS=A_j^svc/max(1,n_j) [truck-tick/완료 stage]; n_j=해당 작업 완료 coflow 개수, n=0 별도 클래스 | 완료 stage 개수가 작으면 불안정; 여러 입력이 필수인 DAG의 한 노드 진행량이 잔량의 unbiased 추정량이 아님 |
| 제한 계획 | 현재 실행 후보 하나를 고정하고 후속 ready actions를 조건부 계획해 전체 공개 작지의 predicted objective 차이 비교 | ETA 분포 오류·지평 절단·시간초과 |

PAS 식은 Parrot의 byte/서비스 기반 LPCAS의 **트럭시간 변형**으로 이 보고서가 정의한 것이지 원 논문 구현과 동일하다고 하지 않는다. 남은 운송량을 실제로 아는 경우 A_j가 잔량을 이기는지 별도 검증한다. 출처: Li et al. (2022), https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf ; DAG 근거 https://doi.org/10.1109/TSC.2023.3344481 ; 내부 기준 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

## 4. 경제·재고 제어와 rolling horizon: 상류 가격을 미래 확정 없이 매기는 방법

### 4.1 ATO의 핵심: 공용 부품은 다른 작업의 기회비용이다

[확립(조건부)/보고] Jianxin Fang, Mohsen Elhafsi (2025; online 2024), IJPR 63(13), 4800–4819는 공용 부품 1종과 전용 부품 2종의 W-configured ATO를 연구했다. 생산 및 수요의 지수 분포, backorder, 무한지평 할인/평균비용 MDP라는 조건에서 비용이 큰 제품의 즉시 충족 및 재고 정책 구조를 유도했다. 저자 H2와 H3 휴리스틱의 최적 대비 평균 비용 손실은 약 2%, 1%라고 보고한다. 전 범위의 일반 ATO 최적 정책이 확립된 것은 아니며 가동률·비용비에 민감하다고 기술한다. 출처: https://www.tandfonline.com/doi/full/10.1080/00207543.2024.2443496 .

[제안] TAKT에는 생산 원료와 완제품의 다중 단계가 있으므로 위 정리의 우선순위나 비용을 이식하지 않는다. 다만 상태가 관측 재고와 공개 미결 수요를 함께 갖도록 한다. 유한지평 가치함수의 개념적 정의:

$$
V_t(s)=\min_{a\in A(s)}\mathbb E[\ell(s,a,\xi_t)+V_{t+1}(s')\mid\mathcal F_t],\quad V_H=0.
$$

s는 현 상태, a는 기존 실현 가능 action, ξ는 미래 불확실성(실측 예측분포가 없으면 알려진 미래처럼 취급 금지), ℓ은 해당 틱/이벤트에서 발생하는 기존 장부 비용[비용단위], V[비용단위]. 작지 종료 이벤트에만 기존 지각 비용이 붙는다. V_H=0은 기존 장부를 재현하는 경계이지 미결 지각 문제가 옳다는 뜻이 아니다. 진단 장부는 별도 팔/열에 둔다.

MDP 정확 계산이 현재 정보와 계산량으로 어려운 때는 아래 물량 완화로 단계의 희소 가격을 실험할 수 있다. 이것은 정책 점수를 위한 근사이지 실제 장부를 바꾸는 식이 아니다.

$$
\max_{0\le z_j\le1}\sum_j v_j z_j,\qquad
\sum_j a_{ji}z_j\le B_i\quad\forall i.
$$

z_j는 공개 배치 충족 비율(연속 완화), v_j는 기존 정지·지각 가치를 참조해 사전 고정한 잠재 가치[비용단위], a_ji는 품목별 BOM, B_i는 현재 확보량 및 별도 조건부 공급량[품목단위]. 이 LP의 capacity dual λ_i≥0[비용단위/품목단위]로 후보의 공급 변화 ΔB_i에 대한 국소 가치를 Σ_i λ_i ΔB_i로 근사한다. 자원 truck-tick/도크-tick에 대한 듀얼도 별도 계산 가능. 동일 화물을 다음 단계 가치와 현재 단계 가치에 중복 합산하지 않는다.

[한계] 완화의 z=0.8은 조립 0.8개 착수를 허용하지 않는다. AND barrier·재고·정수 투어에는 듀얼 가격이 불연속적일 수 있다. 두 재고가 모두 부족할 때 단일 품목의 λ가 0으로 선택되어 상호보완성이 누락되는 경우, 혹은 다수 최적 듀얼이 존재하는 경우가 있다. 따라서 공동 변경의 실제 integer Δ와 비교한다. λ를 실제 회계 금액으로 더하지 않는다. 이 식은 위 ATO 연구 및 제조 MILP의 응용 제안이며 Leipzig 추정값: not found.

### 4.2 온라인 동적 최적화: 일정 전체를 확정하지 않는다

Glomb, Liers, Rösel (2022), EJOR 300(1), 189–206은 일반 rolling horizon에 상대 해 품질 보장이 없다는 점과, 특정 상황에서 순차 분해보다 나쁠 수 있음을 다루고 변형 방식을 제시한다. 출처: https://doi.org/10.1016/j.ejor.2021.07.043 . 출판사 초록/하이라이트 확인, 본문 세부 정리 조건과 수치: not found.

[제안] t의 lookahead L[틱]에서 현재 공개된 작지만 포함해 후보의 조건부 예측 비용을 평가한다. t+L에서 의도적으로 신규 수요를 생성하거나 미래 RNG를 읽지 않는다. 끝단 미완료의 진단 위험을 표시하되 실제 장부와 섞지 않는다. 현재 출발 하나를 확정하고 나머지는 잠정, 다음 출발/입고/생산종료/확정 도착 지연에서 재계획한다.

$$
b^*=\arg\min_{b\in A_t}\{\widehat J_{t:t+L}(s_t,b)+\widehat V^{rank}_{t+L}(s_{t+L})\}.
$$

J_hat, V_rank는 정책 계산용 예측 비용[비용단위]이며 실제 ledger와 분리한다. V_rank=0/잔량근사 등의 선택은 별도 팔. 미래 일정은 예측/시나리오이며 관측 사실이 아니다. 순차 분해(차량→적재→생산)가 안정적일 때는 그 결과를 incumbent로 이용한다. 분기 상태가 아직 관측된 조건만으로 채워지지 않으면 unknown과 폴백을 기록한다.

### 4.3 2022–2024년 동적 경로 대회: 학습과 물리 제약을 분리

[실무/보고] EURO Meets NeurIPS 2022 VRP는 시간창 및 일중 주문 공개를 포함한 동적 VRP를 대상으로 숨은 테스트 인스턴스와 baseline controller를 공개했다. 평가 기준은 운행시간이며 생산 정지·장부가 아니다. 공식 quickstart의 최종 숨은 평가에서 Kléopatra의 dynamic 점수 348831.6(1위), OptiML 359270.1(3위); 각 인스턴스 집계 방식의 점수로서 TAKT 틱과 동일하지 않다. 출처: https://ortec.github.io/euro-neurips-vrp-2022/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

Baty, Jungel, Klein, Parmentier, Schiffer (2024), Transportation Science 58(4), 708–725는 combinatorial optimization layer와 ML을 결합했고 대회 우승 방법과 미관측 인스턴스 실험을 보고했다. https://doi.org/10.1287/trsc.2023.0107 . OptiML의 공개 구현은 수백 ms 규모로 여러 시나리오 정적 solver를 돌리고 dispatch/postpone 결정을 내리는 방식과 5초 epoch 예시를 README에서 제시한다. https://github.com/N-Wouda/Euro-NeurIPS-2022 . 이는 저자의 runtime 설명이고 동일 하드웨어에서 재측정하지 않았다.

[제안] 수요 공개 controller와 feasible tour generator를 분리한 구조, 고정 wall-clock, 숨은 테스트로의 검증을 가져온다. 대회 시나리오 방식이 미래 미공개 수요를 표본화하는 것과 달리 이 과제의 정책 입력 제한은 현재 공개 작지뿐이므로 그런 미래 요청 표본화를 그대로 이식하지 않는다. 지연 시나리오는 관측 ETA·현재 설비 및 확정된 입고의 불확실성 안에서만 비교한다. 학습은 후보 rank/prediction에 한정하고 실제 행동은 정수 제약 검사 후 확정한다.

## 5. 물리 적재와 자원 분해: 이 분야가 추가하는 필수 테스트

### 5.1 2021–2025년 정차·축하중 연구

[확립/실무] Krebs & Ehmke (2021), EURO Journal on Transportation and Logistics 10:100043은 트레일러 유무에 따른 정역학 축하중과 routing/packing 결합, 화물 배치 후마다 검사를 다룬다. https://doi.org/10.1016/j.ejtl.2021.100043 ; 저자 기관의 2020 기술보고서 https://doi.org/10.24352/UB.OVGU-2020-140 . Gimenez-Palacios, Alonso, Alvarez-Valdes, Parreño (2023), Computers & Industrial Engineering 175:108844는 다중 하차 경로에서 매 정차의 안정성·축중·multidrop 조건과 split delivery를 고려한 ILP/분해법을 제시했다. 출판사 초록·검색 색인상 CPLEX 단독은 작은 문제에 제한, 분해법은 실험 인스턴스 전체에서 최적해를 얻었다고 보고한다. 원시 파일과 해별 runtime: not found. https://doi.org/10.1016/j.cie.2022.108844 .

[보고] Krebs, Ehmke, Koch (2021), OR Spectrum 43, 835–875 §6은 600개 새 인스턴스, 10개 제약 집합, 각각 5회(30,000 결과)를 제공한다. 기존 Ceschia subset에서 차량 수 19.33%, 거리 11.87% 감소; Zhang subset에서 차량 수 23.24%, 거리 19.31% 감소, 비교 계산시간의 절반이라고 저자가 보고했다. 반대로 Moura–Oliveira 집합은 회전·지지 등 조건 차이가 있고 차량 수가 20.24% 늘면서 거리는 2.16% 줄었다. 비교는 모두 논문의 조건/기준에 한정된다. 원문 https://link.springer.com/article/10.1007/s00291-021-00645-w ; 인스턴스 https://doi.org/10.24352/UB.OVGU-2020-139 ; 상세 packing 계획 https://github.com/CorinnaKrebs/Results .

[보고] Leloup, Paquay, Pironet, Oliveira (2025), EJOR 323(1), 45–61은 3D loading, split pickup 및 시간창을 가진 실제 문제에서 도달성 제약과 3단계 휴리스틱을 연구한다. split pickup의 효과를 주장하나 세부 효과 크기 및 원시 코드: not found(초록 확인). https://doi.org/10.1016/j.ejor.2024.12.005 . 기존 게임에 split pickup 또는 재적재가 없는 경우 실험 팔에서 새로 허용하지 않는다.

### 5.2 정차 후 상태를 재계산하는 정역학 반례

[확립(정역학)/제안] 단순 종방향 2지지점 모델에서 전축 위치 0, 후축 L[m], 자중 반력 F_0,R_0[N], 화물 k의 질량 m_k[kg], 위치 x_k[m], 중력가속도 g[m/s²]를 두면:

$$
R=R_0+\sum_k m_k g x_k/L,\qquad
F=F_0+\sum_k m_k g(1-x_k/L).
$$

F+R은 차량 및 화물 총중량[N], 반력 한도는 N으로 검사하거나 F/g,R/g를 질량 환산 kg으로 비교한다. 이는 두 지지점 강체·수평·정적 근사. 동적 안전·횡중심·트레일러 지지점·kingpin/트랙터 추가 축군을 하나의 식으로 생략하지 않는다. 출처: https://doi.org/10.1016/j.ejtl.2021.100043 .

[제안/직접 계산] 축하중 반례(실차 법정 수치 아님): L=6m, F_0/g=R_0/g=3t, 화물 두 개가 각 3t이며 x=1m, 8m(후축 뒤 overhang). 허용 전축 5t, 후축 8t, 총질량 13t라고 가정한다. 1t=1000kg. 시작 시 F/g=4.5t, R/g=7.5t, 총 12t로 통과한다. 첫 정차에서 x=8m 화물만 내려 놓으면 F/g=5.5t, R/g=3.5t, 총 9t로 **전축 실패**한다. x=1m 화물을 먼저 내려 놓으면 F/g=2t, R/g=7t, 총 9t로 가정한 상한 및 반력 비음 조건을 만족한다. 실제 차량의 최소 조향축 하중·치수·고정 가능성을 검사하면 다른 제약에서 실패할 수 있으므로 이 표는 오직 정역학 회귀용이다. 모든 수치는 위 식에 대입한 합성 가정이며 외부 법정 한도가 아니다.

트랙터+세미트레일러의 경우 trailer kingpin 위치 x_K, trailer axle group 위치 x_A, L_T=x_A−x_K>0으로 두고 trailer 자체 무게 W_T와 중심 x_T를 포함한다.

$$
R_A=\{W_T(x_T-x_K)+\sum_k W_k(x_k-x_K)\}/L_T,\qquad
R_K=W_T+\sum_k W_k-R_A .
$$

트랙터 앞/뒤 축의 간격 L_C, 트랙터 앞축 기준 kingpin 결합 위치 x_c, 무화물 트랙터 자체 반력 F_C0,R_C0로 두면:

$$
R_C=R_{C0}+R_K x_c/L_C,\quad
F_C=F_{C0}+R_K(1-x_c/L_C).
$$

W와 R는 N, x와 L은 m. trailer axle group은 각 축의 정확한 하중 분담을 현가 모델/실측으로 검증해야 하며 이 식만으로 개별 축 법규를 인증할 수 없다. 차량 자체 무게를 trailer와 tractor에 두 번 더하지 않는다. 참고 이론: Krebs & Ehmke, 위 URL. 실제 Leipzig 차종별 치수, 현가, 제동 및 중량 파라미터: not found.

### 5.3 실행 가능성의 테스트 목록과 구별되는 자원

| 재검사 이벤트 / 테스트 | 상태 및 통과 기준(제안) | 근거 |
|---|---|---|
| 출발 전 | 트랙터·트레일러·운전자 실제 위치, 결합, 법정 시간, 화물 실재고, 정차 및 순서 | 기존 판; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 각 픽업/하차 직후 | 화물 집합 갱신, 총중량·축중·치수·무게중심, 지지/고정, 도달 가능성, 나머지 배송 순서; 위 반례 포함 | https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1007/s00291-021-00645-w ; https://doi.org/10.1016/j.cie.2022.108844 |
| 차량 결합/분리 | 트레일러의 자체 자중 및 화물은 유지, 트랙터 반력을 다시 계산; 실제 허용 시에만 drop/hook | https://doi.org/10.1016/j.ejtl.2021.100043 |
| 정차 완료/재계획 | 픽업 선행/실재고, 운전·휴식 잔여, 도크 가용 및 다음 정차 도달 가능 여부 | 기존 감사기; https://doi.org/10.1016/j.ejor.2024.12.005 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |

투어 비용 또는 시간은 다음과 같이 구분한다. h_b^tractor, h_b^trailer, h_b^driver는 각각 실제 자원 점유 틱, h_b^dock는 도크-틱. 각각의 자원과 상태 내에서 중복 시간 합산 금지. freight는 수량·kg·부피와 품목별 하차 완료를 기록하고 차량 점유 시간과 다른 단위를 가진다. 트레일러가 도크에 주차돼 트랙터가 다른 작업을 할 수 있는 경우 서로 다른 캘린더를 쓰지만, 기존 판이 이를 허용하지 않으면 모델만 변경하지 않는다. 이 구조는 **순위와 적재 검증의 분리**를 위한 설계다.

실제 법정 EU 축중·총중량을 새로운 값으로 바꾸지 않는다. 기존 적용 조건과 법령 근거 https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX%3A31996L0053 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 개별 차종·도로의 합법 한도 독립 감사: not found.

## 6. 실험 수치와 공개 자료: 동일 목적끼리 비교할 것

### 6.1 시작 자료 검증 및 수치의 해석

세 seed URL을 직접 열었다. HKUST repository는 timeout, ScienceDirect는 403, IEEE는 418로 열리지 않았다. 대체 기관 및 저자 공개 원문을 확인했다. 일반 원문에 있는 주요 수치를 최소한으로 다시 확인한다.

| 시작 자료 | 확인한 결과 / 제한 |
|---|---|
| https://repository.hkust.edu.hk/ir/Record/1783.1-109354 | Wenxin Li, Sheng Chen, Keqiu Li, Heng Qi, Renhai Xu, Song Zhang (2022; online 2020), IEEE TCC 10(4), 2564–2579, Parrot. Aalo 대비 총 JCT 최대 58.4% 감소; 반복적 DML, 미지 job size, LPCAS, LP weighted bandwidth. https://researchportal.hkust.edu.hk/en/publications/efficient-online-scheduling-for-coflow-aware-machine-learning-clu/ ; https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf ; https://doi.org/10.1109/TCC.2020.3040312 . 원 구현 공개 저장소 및 독립 재실행 wall-clock: not found |
| https://www.sciencedirect.com/science/article/abs/pii/S0167739X23001541 | Xin Wang, Hong Shen (2023), FGCS 146, 195–206. Facebook trace 평균 weighted JCT 최대 33.88% 감소, 정책망 규모 O(dn)→O(d), d=feature 차원, n=coflow 수. 매 의사결정 실제 시간 감소율로 해석 불가. https://research.mpu.edu.mo/en/publications/online-scheduling-of-coflows-by-attention-empowered-scalable-deep/ ; https://doi.org/10.1016/j.future.2023.04.020 . 전체 원문, 상세 runtime, 구현: not found |
| https://ieeexplore.ieee.org/abstract/document/9826834 | Shouxi Luo, Pingzhi Fan, Huanlai Xing, Hongfang Yu (2023; online 2022), IEEE/ACM ToN 31(1), 178–191, POCO. 일부 입력 누락을 견디는 application에 deadline/completeness 절충을 허용한다. 자동차 5종 모두 필수라는 조건에 반함. https://shouxi.name/publications/ton22-poco.pdf ; https://doi.org/10.1109/TNET.2022.3187821 . 자동차 비교·해당 wall-clock: not found |

Parrot의 대역폭 LP는 다른 작업에 일부 서비스를 주면서 우선 작업을 빠르게 할 수 있다. 한 대의 트럭을 0.4대+0.6대로 같은 시각에 두 독립 투어에 투입할 수는 없다. 여러 트럭이 서로 다른 작업을 할 수는 있지만, 각각의 투어 점유는 정수이며 중단 불가다. 정수화를 발전시킨 2025 ICALP 연구도 개별 슬롯 매칭이지 이 연속 구간 모델은 아니다. 따라서 58.4%, 33.88%, 3.415 근사비 중 어느 것도 Leipzig 예상 개선률이 아니다.

### 6.2 정량 근거의 추가 비교표

| 출처 | 결과 유형 | 숫자 및 분모 | TAKT에서 검증할 것 |
|---|---|---|---|
| Yang et al. 2025, CJME https://doi.org/10.1186/s10033-025-01281-z | 계산시간/정확해 | MILP 600s 제한, 휴리스틱 2N_oper s; 20회 반복/인스턴스. 대형 2개에서 제한 내 feasible incumbent 없음, 작은 7개 최적 | timeout과 no-solution 및 true infeasible 분리 |
| Fang & Elhafsi 2025, IJPR https://doi.org/10.1080/00207543.2024.2443496 | 비용 regret | H2 2%, H3 1% 평균 최적 대비 손실 | ATO 공용 재고의 배분 모형과 기존 장부의 차이 |
| Rohwedder & Schnaars 2025, ICALP https://drops.dagstuhl.de/storage/00lipics/lipics-vol334-icalp2025/html/LIPIcs.ICALP.2025.128/LIPIcs.ICALP.2025.128.html | 이론 근사비 | 140/41 및 release dates 4.36; 최적 목적 대비 최악 보장 | 우리의 정수 차량 문제에는 보장 없음 |
| Krebs et al. 2021, OR Spectrum https://doi.org/10.1007/s00291-021-00645-w | 차량 수/거리/실행시간 | Zhang subset 23.24%, 19.31% 감소, 계산시간 약 절반(각 benchmark 대비) | 동일 물리 제약과 적재 계획의 검증; 완료작지와 별개 |
| Chen et al. 2026, Performance Evaluation https://doi.org/10.1016/j.peva.2025.102525 | nonpreemptive 대기/안정성 | 상대 개선의 정량값 not found | 상류 starvation 완화/외부 납기, gang과 물류 구분 |
| Baty et al. 2024, Transportation Science https://doi.org/10.1287/trsc.2023.0107 | 동적 경로 대회 | 대회 1위; 공식 dynamic 점수 348831.6, 평가 대상 운행시간. https://ortec.github.io/euro-neurips-vrp-2022/ | 숨은 시드, 공개된 정보 제한, feasibility layer |

정의: 개선율 = 100(F_base−F_new)/F_base, F_base>0일 때만 감소율. 시간 speedup=T_base/T_new이며, 소프트웨어 실행시간과 모델 내 완료시간을 별도 열에 둔다. 근사비 UB/OPT는 최적 목적의 배수이며 감소율이 아니다. 위 연구 간 수치를 평균하거나 자동차에 적용할 예상 범위를 만드는 근거: not found.

### 6.3 공개 trace·generator·구현: 원문보다 확장된 시험 재료

| 공개 자료 / 기관 | 내용 | 용도 / 금지 사항 |
|---|---|---|
| Coflow benchmark https://github.com/coflow/coflow-benchmark ; simulator https://github.com/coflow/coflowsim | 기존 원문에 확인된 Facebook coflow 집계·합성 trace, custom/benchmark producer, 비학습 SCF/SEBF/DARK 등 | 네트워크 baselines 재현용. 물류 DAG·실차 trace 아님 |
| Varys https://github.com/coflow/varys ; Aalo https://github.com/coflow/aalo | 기존 일반 원문에 확인된 네트워크 구현 | 비학습 rank 비교의 참고. 차량 엔진에 직접 연결 금지 |
| Parrot 논문 https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf ; Philly trace https://github.com/msr-fiddle/philly-traces | 알고리즘 및 관련 DML workload 공개 | 정확히 같은 실험 trace 변환·공식 Parrot source·license not found. 독립 LPCAS 변형이라고 표시 |
| Alibaba Group https://github.com/alibaba/clusterdata ; 2018 schema https://github.com/alibaba/clusterdata/blob/master/cluster-trace-v2018/schema.txt | 공식 README: 2018 버전 약 4000대/8일의 batch workload DAG 및 공개 schema; 2021 이후 microservices/GPU 등 다른 trace 버전 존재 | fan-in/out, DAG depth·폭·작업 도착 패턴의 생성기 참고. network coflow matrix·트럭 경로가 아니다. 다운로드 조건·라이선스·직접 재생 not found |
| Krebs et al. (2021) https://doi.org/10.24352/UB.OVGU-2020-139 ; https://github.com/CorinnaKrebs/Results | 600개 3D routing/loading 인스턴스 및 packing 계획 | 정차 재검사와 실제 제약 기반 회귀시험. 5종 공급망 의존성은 별도 합성 |
| EURO/NeurIPS (2022) https://github.com/ortec/euro-neurips-vrp-2022-quickstart | 공개 dynamic/static VRPTW controller, HGS baseline. README상 코드 MIT, 데이터 CC BY-NC 4.0 | 공개 시점·action validator·시간 예산 참고. 상업 활용 데이터 라이선스 별도 검토 |
| OptiML (2022) https://github.com/N-Wouda/Euro-NeurIPS-2022 | README, controller.py, solver.py, instances, benchmark_dynamic.py; 2022-12-07 archived | rolling horizon baseline 구조 참고, 빌드 미검증 |
| Google OR-Tools https://developers.google.com/optimization/scheduling/job_shop ; https://github.com/google/or-tools | job-shop precedence/NoOverlap 제약 모델, 도구 공개 | 작은 합성 정확해 구현 후보. 전체 Leipzig 검증·실시간 성능 not found |

[제안] 생성기를 세 층으로 분리한다: (i) DAG 구조/공개 이벤트(Alibaba 등의 topology), (ii) 논리적 5개 AND 입력/공유재고와 수요(합성임을 기록), (iii) 실제 판 후보·차량·정차·ETA 및 법규. Byte를 그대로 kg 또는 truck-tick으로 치환하지 않는다. 알려진 generator seed로 replay하되 알고리즘에 미래 이벤트를 노출하지 않는다. Parrot 원 데이터와 동일하다고 표시하지 않는다.

## 7. 새 합성 재생 — 2단계·5입력 + 외부 상류 수요 + 비선점

이 장은 일반 원문의 예제와 다른 합성 실험이다. Python으로 가능한 순서를 직접 열거했다. 아래 수치는 모두 설계한 가정 및 재현 코드의 계산 결과이지 Leipzig 측정값이 아니다. 목적: (a) 생산과 배송 중첩으로 얻는 이득, (b) 상류 외부 수요를 잃는 반례, (c) 종료 장부와 JCT의 차이를 동시에 확인.

### 7.1 입력과 정책

조립 A·B는 각각 다섯 입력 중 네 종류를 수량 1씩 현재 보유하고 5번째가 1개씩 부족하다. A의 5번째는 상류 U가 원료 u를 받은 뒤 생산하고 투어 a로 도착해야 한다. B의 5번째는 b 투어로 직접 도착 가능. X는 별도 외부 수요를 가진 상류 공장으로 원료 x가 필요하다. U,X 역시 t=0 공개 작지, 외생 수요를 어느 팔에서도 삭제하지 않는다. 1대 차량, 매 투어 전체 왕복과 하차를 아래 단일 점유구간으로 축약한다(차량 위치·축중·휴게는 별도 정상이라고 가정). 실제 차량 점유 해제와 배송 완료가 같은 틱이라는 합성 단순화만 적용한다. 모든 투어 단일 품목 1개, 중간 취소 불가, 허브 복귀 포함; u 이전 a 실행 불가, u 종료 후 p틱 생산 완료까지 a blocked. A,B,X는 입고 뒤 각 1틱 생산. 지평 H=8틱, 모든 생산 설비 독립, 투어와 생산은 병렬 가능, 모든 주문 release=0. 수량 1, 납기 A=8,B=5,U=6,X=5틱. U의 공정시간 p=4 또는 1틱(서로 다른 합성 시나리오, 동일 시나리오 내 정책 간 p 고정).

| 투어 | 운송 점유(틱) | 재고·선행 |
|---|---:|---|
| u | 2 | U에 원료 공급, 생산 p틱 시작 |
| b | 2 | B의 다섯째 입력 |
| x | 2 | 외부 상류 X의 입력 |
| a | 1 | U 생산 완료 후 A에 공급 |

두 기준 순서는 설명용 proxy이다. 실제 mode 1/2 코드를 실행한 것이 아니며 정확한 대조군은 §8의 실제 엔진에서 그대로 유지해야 한다.

| 정책/고정 순서 | 해석 |
|---|---|
| K-proxy b,x,u,a | 당장 조립 kit 완성 가능 B 먼저, 상류 동점은 x 먼저라는 가정 |
| U-proxy b,u,x,a | 직접 kit B 뒤에 상류 후속 가치가 있다고 가정한 순서 |
| DAG overlap u,b,x,a | 긴 A 생산 꼬리를 먼저 시작하고 그 동안 다른 ready 투어 |
| DAG A-priority u,b,a,x | A의 준비를 극대화하려 a를 기다리더라도 X보다 먼저; non-work-conserving 의도적 반례 |
| X-guard x,u,b,a | 외부 X를 보호하는 진단 순서 |

이들은 미리 선언한 순위와 ready time을 사용한다. a가 막혀 있으면 지정 순서가 엄격한 팔에서 idle이 허용된다. 기존 실제 정책은 이런 고정 순서를 쓰지 않을 수 있다. 가용 후보에 다른 행동을 강제로 넣지 않는다. 비교 목적의 핵심은 모든 정책에서 외부 X의 수요가 동일하다는 점이다.

### 7.2 지표 및 실행 코드

C_j: 최종 생산 종료 틱, A/B 조립 완료 수 N_asm=Σ_{j∈{A,B}}1[C_j≤H], 전체 완료 N=Σ_{j∈{A,B,U,X}}1[C_j≤H]. 모든 납기≤H이므로 이 합성 OTIF의 분모는 4이며 분자는 Σ1[C_j≤d_j]; H에 끝난 것은 포함. 시작하기 전까지 수요와 설비 여유가 있다고 가정하여 정지 S_j=min(H, 첫 재료 충족 시각), 상류 정지 S_U+S_X, 전체 정지 ΣS_j [plant-tick]. 기존 지각형 진단 T=Σ_{j:C_j≤H}[C_j−d_j]_+ [unit-tick]. 단가는 예제에서 1 unit/order·tick이라는 가정, 실제 비용 장부 변경이 아니다. W_used는 H까지 점유된 truck-tick. F=Σ w_j C_j는 이 설명용 계산에서 H 뒤까지 일정을 완성해 얻은 JCT 합으로, 유한지평 장부에 추가하지 않는다.

실행한 열거 코드와 동등한 재현 코드(표준 Python; 모든 선행 가능한 12개 순서만 사용):

~~~python
from itertools import permutations

D = dict(u=2, b=2, x=2, a=1)
due = dict(A=8, B=5, U=6, X=5)
def replay(order, p=4, H=8, wx=1):
    t = 0
    d = {}
    occupied = 0
    for k in order:
        if k == "a":
            if "u" not in d:
                return None
            t = max(t, d["u"] + p)
        end = t + D[k]
        occupied += max(0, min(H, end) - t)
        d[k] = end
        t = end
    C = dict(A=d["a"]+1, B=d["b"]+1,
             U=d["u"]+p, X=d["x"]+1)
    S = dict(A=min(H,d["a"]), B=min(H,d["b"]),
             U=min(H,d["u"]), X=min(H,d["x"]))
    return dict(
        order="".join(order), C=C,
        asm=sum(C[j]<=H for j in ("A","B")),
        closed=sum(c<=H for c in C.values()),
        ontime=sum(C[j]<=min(H,due[j]) for j in C),
        upstream_stop=S["U"]+S["X"],
        stop=sum(S.values()),
        late=sum(max(0,C[j]-due[j]) for j in C if C[j]<=H),
        truck=occupied,
        F=sum((wx if j=="X" else 1)*C[j] for j in C))
for p in (4,1):
    for order in ("bxua","buxa","ubxa","ubax","xuba"):
        print(p,replay(order,p))
    for wx in (1,5):
        rows=[replay(o,p,wx=wx) for o in permutations("ubxa")]
        rows=[r for r in rows if r is not None]
        assert len(rows)==12
        best=min(r["F"] for r in rows)
        print("opt",p,wx,best,[r["order"] for r in rows if r["F"]==best])
~~~

고정 순서·결정론적 처리시간에서 각 투어를 가능한 일찍 시작하면 추가 대기보다 비음 가중 완료시간에 불리하지 않으므로 이 작은 모형의 열거가 oracle이 된다. 의도적으로 a를 기다리는 순서도 포함하지만 실제 다중 차량·다중 정차·가변 ETA 모형의 최적성을 증명하지 않는다.

### 7.3 결과 1: 상류 생산 p=4틱, 긴 꼬리

| 순서 | C_A,C_B,C_U,C_X (틱) | 조립 완료/2 | 전체 완료/4 | 정시/4 | 상류 정지 | 전체 정지 | 종료 지각 | 점유 | F(w=1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| bxua | 12,3,10,5 | 1 | 2 | 2 | 10 | 20 | 0 | 6 | 30 |
| buxa | 10,3,8,7 | 1 | 3 | 1 | 10 | 20 | 4 | 6 | 28 |
| ubxa | 8,5,6,7 | 2 | 4 | 3 | 8 | 19 | 2 | 7 | 26 |
| ubax | 8,5,6,10 | 2 | 3 | 3 | 10 | 21 | 0 | 6 | 29 |
| xuba | 10,7,8,3 | 1 | 3 | 1 | 6 | 20 | 4 | 6 | 28 |

출처: 위 Python 직접 계산. 정지 단위 plant-tick, 지각 unit-tick, 점유 truck-tick. 각 행은 기존 수요를 모두 동일하게 포함. ubxa의 타임라인 u[0,2), U 생산[2,6), b[2,4), x[4,6), a[6,7), A 조립[7,8). b→B[4,5), x→X[6,7). 생산과 운송이 겹치면서 K/U proxy 대비 조립 1→2, 전체 완료 2/3→4, 상류 합산 정지 10→8. 그러나 외부 X는 K-proxy 정시 5에서 7로 2틱 늦다. 즉 상류 합산만으로도 기아 이전을 숨길 수 있다.

반례 ubax는 A와 B가 완료되지만 X가 H 뒤에 남고, 총 정지 21은 K/U-proxy의 20보다 높다. 지각 비용 0은 X 미완료와 관계있다. 실제 장부가 종료 시에만 지각을 계산하는 문제를 합성에서 확인했다. DAG ordering이 조립을 개선해도 외부 수요 보호와 기존 장부 및 새 막힘 검사가 필요하다.

동일 12개 순서 열거: w=1의 최소 F=26, ubxa 및 uxba가 동률. 외부 X에만 w_X=5로 바꾼 **별도 목적 민감도**에서는 최소 F=40, xuba가 유일 최적. 이는 기존 실제 장부 가중치를 변경하자는 제안이 아니라 다른 외부 수요 가치가 주어진 경우 순위가 뒤집히는 수학적 반례다.

### 7.4 결과 2: 상류 생산 p=1틱, 짧은 꼬리

| 순서 | C_A,C_B,C_U,C_X (틱) | 조립 완료/2 | 전체 완료/4 | 정시/4 | 상류 정지 | 전체 정지 | 종료 지각 | 점유 | F(w=1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| bxua | 9,3,7,5 | 1 | 3 | 2 | 10 | 20 | 1 | 7 | 24 |
| buxa | 8,3,5,7 | 2 | 4 | 3 | 10 | 19 | 2 | 7 | 23 |
| ubxa | 8,5,3,7 | 2 | 4 | 3 | 8 | 19 | 2 | 7 | 23 |
| ubax | 6,5,3,8 | 2 | 4 | 3 | 9 | 18 | 3 | 7 | 22 |
| xuba | 8,7,5,3 | 2 | 4 | 3 | 6 | 19 | 2 | 7 | 23 |

출처: 위 코드 직접 계산. 12개 순서에서 w=1 최소 F=22, ubax와 uxab가 동률. w_X=5 별도 민감도에서는 최소 F=35, xuba가 유일 최적. 이 경우 overlap은 U-proxy와 완료수가 같아 DAG의 완료 개선 가설을 지지하지 못한다. A-priority는 F가 더 작아도 X가 늦고 종료 지각이 더 높다. **보편적 개선이라는 주장 반증; 실제 엔진 적용 효과는 아직 미확인.**

합성 실험의 시간 수치와 외부 수요 가중치, 한 대 차량, 네 종류 선충족, 도크/법규 간략화는 명시적으로 작성자가 선택했다. 실제 mode 1/2 값이나 Leipzig 환경으로부터 추정하지 않았다. 이 모형의 목적은 새 회귀 fixture이다.

## 8. 통계 관점과 29대 Leipzig 짝 실험

### 8.1 실제 실행 접근 점검

GitHub master의 root에서 platform_all은 별도 submodule(조회 SHA 575435617666f31971ed5068d7a68c403b0191ef)이며 contents 응답의 submodule_git_url, git_url 및 download_url은 null이었다. 따라서 실제 엔진 파일을 이 연결에서 읽을 수 없었다. 경로 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/tree/master ; 조회: https://api.github.com/repos/moobaek/Testing_AI_agents_for_public_use/contents/platform_all?ref=master . 연결 가능한 원격 실행 장치도 오프라인이었다(현재 연결 상태 확인). 신규 실행 결과: **not found / 실행하지 못함**. 기존 측정과 정확한 시드 목록을 새 결과로 재사용하지 않는다. 실제 엔진·동일 seed별 원시 결과·정확한 기존 모드 코드·판정 계약 수치 및 설정을 확보하지 못했다. 추가 파일을 수정하거나 PR을 만들지 않는다.

### 8.2 최신 시뮬레이션 방법이 요구하는 짝 난수 동기화

L'Ecuyer, Nadeau-Chamard, Yi-Fan Chen, Lebar (2021), Winter Simulation Conference, Multiple Streams with Recurrence-Based, Counter-Based, and Splittable Random Number Generators는 재현 가능한 독립 stream/substream, counter-based 및 splittable RNG의 장점과 주의점을 정리한다. https://www.informs-sim.org/wsc21papers/110.pdf . Zhou, Dorsman, Mandjes, Snelder (2023), Transportation Planning and Technology 46(3), 359–379는 활동 기반 교통수요 모델에서 공통 난수로 시나리오 비교의 반복 및 계산량을 줄이는 실험을 보고한다. 정확한 감소율/시스템 구성 상세: not found(학술 초록 확인). https://doi.org/10.1080/03081060.2023.2182784 .

[유도] 동일 시드 s의 관측 Y^D_s,Y^B_s와 차이 Δ_s=Y^D_s−Y^B_s를 정의한다. 독립 시드 n개일 때

$$
Var(\bar\Delta)=\{Var(Y^D)+Var(Y^B)-2Cov(Y^D,Y^B)\}/n.
$$

Cov>0이면 독립 난수 두 표본보다 분산이 작을 수 있고, 음수면 그 반대다. 동일 seed만 준다고 이벤트가 동기화되는 것은 아니다. 새 배차가 이벤트 순서를 바꾸면 동일한 RNG 소비 위치의 draw가 다른 주문이나 교통 상황에 매핑될 수 있다. 따라서 수요·설비 이벤트 등 외생 입력을 독립 스트림 또는 사전에 봉인된 사건별 key로 대응시켜야 한다(이 보고서의 적용 제안; 원 이론 위 WSC).

권장 audit key: (seed, external_event_type, stable_entity_id, occurrence_index). 정책에 따라 생성되는 투어 ID만을 외생 사건 key로 사용하면 짝 대응이 깨질 수 있다. 시간대/도로/설비의 동일 외생 상태는 동일하게 공급하고, 내생 선택 결과까지 강제로 동일하게 만들지 않는다. 기존 RNG를 변경하면 재현 설정 변화이므로 모든 기준 정책에 동일 변경을 적용하는 별도 감사 실험 후 기존 결과와 교차 비교한다. 기존 실행에서 이미 사건별 동기화가 구현됐는지: not found.

### 8.3 사전등록된 비교

기준 정책 B1=현재 kit mode 1, B2=현재 upstream-value mode 2는 해시를 봉인해 그대로 사용. B0=기존 release/distance도 별도 유지. 후보 정책은 다음과 같이 분리한다.

| 팔 | 달라지는 것 | 그대로인 것 |
|---|---|---|
| B0, B1, B2 | 없음, 기존 소스 그대로 | 29대, 동일 외부 수요, 재고 초기화, 장부·법규·복귀·소비순서 |
| D1 | DAG CP rank | 위와 동일, 후보 및 가용성 검사 동일 |
| D2 | 가중 잔여 truck-tick/CP, 공개 물량 배분 | 동일; D1 대비 효과 분리 |
| D3 | D2 + 대기/외부 수요 guard | 동일; guard가 원인인지 분리 |
| D4 | 제한된 정수 lookahead, 기존 후보 안에서 첫 투어만 결정 | 동일; 고정 시간 예산, timeout 폴백 |
| D5(선택적) | LAS 또는 LPCAS 유사 점수만 | 동일; 비학습 기준 |

[제안] 첫 검증은 실제 B1/B2에 사용한 시드 목록으로 한다. 이전 복귀 실험의 후보 시드 9256–9270은 일반 원문에서 확인했으나 Q108 모드1/2 목록과 동일하다는 원 로그: not found. 불일치하면 실제 기준 목록을 사용한다. 다수 팔을 시험한 후 가장 좋은 것만 보고하면 selection bias가 생기므로, 먼저 고정 팔/계약으로 확인 후 선택에 쓰지 않은 새 seed에서 재현한다. 2021–2026년 ranking and selection 관련 참고: Wang & Zhou (2025), Naval Research Logistics 72(8), 1170–1183, https://doi.org/10.1002/nav.22275 (streaming input data와 시뮬레이션 자원 배분; 이 과제의 고정 계약을 대체할 근거 아님).

### 8.4 장부·성과·진단의 분모

기존 장부 J_old는 기존 코드가 계산하고 다음은 개념 재표기만 한다.

$$
J_{\rm old}=\sum_{p,t<H}c_p^{idle}\mathbf1\{demand_p(t),\ material\ blocked_p(t)\}
+\sum_{j:C_j\le H}c_j^{late}Q_j[C_j-d_j]_+
+J_{truck}+J_{inventory}+J_{other}.
$$

c_idle[비용/plant-tick], c_late[비용/(unit-tick)], Q_j[품목/주문 수량], d_j와 C_j[틱]. 정확한 엔진의 상태 분류·이벤트 포함 규칙을 보존한다. 진단 지각(대체 장부 실험임을 표시):

$$
T_H=\sum_{j:r_j\le H}Q_j[\min(C_j,H)-d_j]_+,\quad C_j=\infty\ \text{if open}.
$$

T_H[unit-tick], 미결 작지의 지평까지 지각을 포함한다. 종료 시점까지 발생한 accrued lateness에 관한 진단이며, 기존 J_old에 임의 합산하지 않는다. 원 프로젝트의 장부·제한: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

| 지표 | 정확한 분모/단위 또는 정의 |
|---|---|
| OTIF | due가 [0,H]인 공개 작지 수 N_due 분모; 분자 C_j≤d_j로 실제 닫힌 작지. 비율과 %p 차이; 미결 due 주문은 실패 |
| 전체/조립/상류/외부 완료 | 각 집합 j의 C_j≤H 수; 수량 합도 별도. 동일 released cohort의 완료율 |
| 미결 흐름시간 | Σ_j[min(C_j,H)−r_j]_+ [order-tick]; 미결 건수와 함께, 실제 완결 JCT는 아니라고 표시 |
| 정지 및 기아 이전 | 공장별 자재 부족 plant-tick, 분모 demand-eligible plant-tick; 총합·각 공장·외부 수요 납기·최장 ready 대기 |
| fleet 점유 | 자원별 busy tick 합/해당 자원 총 가용 tick; 기준 29×24,780=718,620 truck-tick (명목 보유량 지평), 도크 및 trailer 별도 |
| 적재 및 법규 | 위반 종류/검사 건수, 신규 위반 수, stop별 infeasible 원인, 물량 보존 실패 수 |
| 정책 런타임 | wall-clock ms P50/P95/P99 및 max, 후보 수, 점수 산출/비교/변경/fallback 분모, 훈련시간 별도 |
| JCT/CCT | cohort와 right-censoring을 표시; complete-only 평균을 전체 완료시간으로 오해 금지 |

n쌍의 평균 차이 Δ_bar=ΣΔ_s/n, SE=sd(Δ_s)/√n. 기존 paired bootstrap 방식과 seed별 차이·승무패를 기록한다. 비용 및 정지 낮을수록 좋음, 완료 및 정시 높을수록 좋음. 비교별 부호를 미리 고정한다. 서로 다른 지표의 구간을 각각 보고, 결과를 하나의 가중 스코어로 숨기지 않는다. 다중 정책·지표의 탐색 결과는 확인검정과 분리한다.

### 8.5 기각 규칙과 실제 결과

[제안] 기존 판정 계약이 우선한다. DAG가 B1/B2 대비 완료 작지 수를 늘리지 않거나, 조립만 늘면서 상류 외부 주문이 새로 막히거나 총정지·기존 비용 제약을 어기면 적용을 기각/보류한다. 신뢰구간이 개선을 지지하지 못하는 경우는 증거 부족이지 항상 무효의 증명은 아니다. 새 막힘 발생 기준 및 허용 비용/OTIF 계약의 정확한 수치는 엔진의 봉인 파일을 읽어 적용하고 이 문서에서 새로 설정하지 않는다. CP가 가장 긴 노드만 우선하는 팔과 lookahead 및 guard를 분리한 이유는 §7의 반례다.

| 29대·기준 seed 짝 결과 | B1/B2 재실행 | D1/D2/D3/D4/D5 |
|---|---|---|
| 동일 수요 및 초기 상태 hash | not found | not found |
| 원시 seed별 완료·정시·장부 비용 | not found | not found |
| 상류·외부 수요·조립 정지 차이 | not found | not found |
| 새 막힘, stop별 적재 및 법규 | not found | not found |
| wall-clock·점수 성공/폴백 | not found | not found |

이는 숫자가 0이라는 뜻이 아니다. 현 시점 채택 판단은 **보류**. 원래 Q108 집계와 이번 합성 사례는 실제 비교의 대체물이 아니다.

## 9. 연구의 경계, 검색 근거, 남은 미확인

일반 원문과 달리 2021–2026년 SchedPT/FJSP-T-A, ATO 공용 재고, nonpreemptive multiserver, discrete coflow approximation, 3D loading, dynamic VRP competition, rolling horizon, CRN을 추가로 검색했다. Springer CJME 및 OR Spectrum 원문 HTML의 실험·제약 절, INFORMS/기관 기록, ICALP 공개 원문 HTML, Parrot·POCO·WSC 공개 PDF와 PDF 첫 페이지 확인을 우선했다. POCO PDF 스크린샷은 cache miss였으므로 텍스트로 확인한 범위만 사용했다. FGCS·일부 Elsevier·MDPI 논문은 원문 접근 제한으로 서지/초록/검색 색인에 근거한 내용만 작성했다. 직접 재현한 것은 §7의 소형 결정론적 Python 열거뿐이다.

- 2021–2026년 발표를 모두 망라한 systematic review: not found. 이 문서는 선별 연구 보고서다.
- 실제 5-input 자동차 공급망에서 Parrot/DAG의 동일 정책 현장 비교: not found.
- Parrot 및 attention DRL의 공식 코드, 동일 trace 변환, 소스 라이선스, hardware-matched runtime: not found.
- 새 Chen (2024) 정리의 전체 논문 수치, Quickswap의 자동차급 nonpreemptive 물류 성능: not found.
- Leipzig 실제 코드 접근, 29대 신규 시드 replay, paired raw logs, 판정 계약 수치: not found / 미실행.
- 실제 축별 차종 입력과 수치, 모든 정차의 독립 검증, 적합한 PAS/guard/LP 가격 계수: not found.
- 실제 기존 kit/upstream score의 합성 실행: not found. §7 K/U는 명시적 고정 순서 proxy이고 실제 코드를 변경하지 않았다.
- 자원 상태의 정확한 ETA 분포, 최적 lookahead horizon 및 latency 예산: not found.

## 10. 이 시각이 우리 사례에서 바꾸는 것 — 추천과 근거 대응표

| 변경 추천 | 출처 URL | 판정 |
|---|---|---|
| DAG는 작업/수량 의존만 표현하고 차량 실행은 기존 제약으로 정수화; 소형 exact oracle 추가 | https://doi.org/10.1186/s10033-025-01281-z ; https://doi.org/10.1016/j.ejor.2023.10.013 ; https://drops.dagstuhl.de/storage/00lipics/lipics-vol334-icalp2025/html/LIPIcs.ICALP.2025.128/LIPIcs.ICALP.2025.128.html | 회귀 시험부터 |
| 공유 재고·외부 수요 및 보완성, 현재 공개 주문에 대한 조건부 희소가격을 별도 팔로 | https://doi.org/10.1080/00207543.2024.2443496 ; https://doi.org/10.1016/j.cie.2024.110790 ; 본 보고서 §2·§4·§7 | 가격은 예측, 회계 장부 아님 |
| CP/잔량/LAS뿐 아니라 nonpreemptive 대기 교대 guard와 외부 클래스별 정지·미결 계측 | https://doi.org/10.1016/j.peva.2025.102525 ; https://doi.org/10.1109/TSC.2023.3344481 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md | 별도 검증 팔; 보장 없음 |
| 매 정차와 적하 후 트랙터/트레일러/화물·축하중 및 접근 가능성 재검사, 별도 자원 캘린더 | https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1016/j.cie.2022.108844 ; https://doi.org/10.1007/s00291-021-00645-w ; https://doi.org/10.24352/UB.OVGU-2020-139 | 필수 feasibility, 순위보다 우선 |
| 공개 정보 controller와 제한된 online lookahead, 최적화 층 밖에서 ML은 우선순위만 | https://doi.org/10.1016/j.ejor.2021.07.043 ; https://doi.org/10.1287/trsc.2023.0107 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart | 미공개 수요 사용 금지 |
| 공개 DAG 및 적재/VRP trace로 독립 fixture 확장 | https://github.com/alibaba/clusterdata ; https://github.com/coflow/coflowsim ; https://github.com/CorinnaKrebs/Results ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart | 각 데이터의 권리·단위 확인; 실제 Leipzig trace 아님 |
| 가중 완료·전체 장부와 외부 주문 기아를 따로 판단, POCO 부분완료 금지 | https://doi.org/10.1109/TNET.2022.3187821 ; https://doi.org/10.1080/00207543.2024.2443496 ; 본 보고서 §7 직접 열거 | 보편적 우위 반증; 조건부 가설만 |
| 29대 동일 기준 정책·장부·법규·수요 유지, 사건별 RNG audit 및 새 시드 확인 | https://www.informs-sim.org/wsc21papers/110.pdf ; https://doi.org/10.1080/03081060.2023.2182784 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md | 실판 미실행 / not found. 채택 보류 |
